"""Teste sintético das etapas da fase 1 ligadas no encadeamento de volume (completa=True), escrito ANTES do código (regra 5).

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Etapas do encadeamento da fase 1"): "ligar no encadeamento
de volume a altitude (SRTM) e as ilhas, a conferência da conversão do vento, as normais, os meses marcados do satélite
(VZ-1) e a validação "uma estação de fora", usando as funções que já existem e as regras já gravadas. O Angström, o
controle da radiação solar das convencionais e a validação das séries curtas (5-1) ficam de fora até eu decidir os pontos
deles." A rede sintética é a do teste_encadeamento_volume_d39.py, com uma ilha, um par de vento e valores próprios.
Sem Earth Engine, sem rede, sem dado real, sem gravar nada.

Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_etapas_fase1_d39.py   (saída 0 só se tudo passar)
"""
import copy
import os
import sys
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import admissao_d39 as ADM                                                            # noqa: E402
import cv_volume_d39 as CV                                                            # noqa: E402
import decidir_volume_d39 as DEC                                                      # noqa: E402
import encadeamento_volume_d39 as V                                                   # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import normais_d39 as NA                                                              # noqa: E402
import qc_volume_d39 as QC                                                            # noqa: E402
import marcas_chirps_d39 as MC  # noqa: E402
import satelite_d39 as SAT                                                            # noqa: E402
import teste_encadeamento_volume_d39 as TE                                            # noqa: E402

P, TX, VT, ANA_C = TE.P, TE.TX, 'velocidade do vento a 2 m', 'ANA convencional'
D0 = date(2002, 11, 1)
FALHAS, OK = [], []
NOVAS = ('altitude', 'ilhas', 'vento', 'normais', 'satélite', 'validação_uma_estação')

REGRAS = copy.deepcopy(TE.REGRAS)
REGRAS['normais'] = {'ano_inicial': 2003, 'ano_final': 2004, 'anos_válidos_mínimos': 1, 'dia_chuvoso_acima_de_mm': 0.5,
                     'dias_chuvosos_mínimos': 1}                                      # valores só do teste


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:600])


def base():
    """A rede do teste de volume, mais a ilha A302 (perto da E01), a W2 a 2 m junto da E00 e o vento medido."""
    ent = TE.rede(7, dias=500)
    cad, di, co = ent['cadastro'], ent['diario'], ent['coordenadas']
    e00 = next(c for c in cad if c['estação'] == 'E00')
    e01 = next(c for c in cad if c['estação'] == 'E01')

    def acrescenta(cod, modelo, **mais):
        cad.append(dict(modelo, estação=cod, trocas_de_metadado=[], **mais))
        co.append({'estação': cod, 'rede': modelo['rede'], 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})

    acrescenta('A302', e01, latitude=e01['latitude'] + 0.05)
    di.extend([dict(l, estação='A302', valor=None if l['valor'] is None else round(l['valor'] * 0.7 + 0.3, 1))
               for l in di if l['estação'] == 'E01' and l['variável'] == P])
    acrescenta('W2', e00, latitude=e00['latitude'] + 0.004, altura_do_vento_m=2.0)
    rng = np.random.default_rng(3)
    vento = []
    for i in range(420):
        d = D0 + timedelta(days=i)
        for est, z in (('E00', 10.0), ('W2', 2.0)):
            v = round(float(rng.uniform(1.0, 4.0)), 2)
            if est == 'W2' and i == 100:
                v = 999.0                                                             # o QC reprova: fora do par
            u2 = v if z == 2.0 else round(v * 0.748, 2)
            di.append({'estação': est, 'rede': e00['rede'], 'data': d, 'variável': VT, 'valor': u2, 'status_ana': None,
                       'horas_com_dado': None})
            vento.append({'estação': est, 'rede': e00['rede'], 'data': d, 'velocidade_medida': v, 'altura_m': z})
    ent['vento_medido'] = vento
    di.sort(key=lambda l: (l['rede'].encode(), l['estação'].encode(), l['variável'].encode(), l['data']))
    ent['srtm'] = {(c['rede'], c['estação']): c['altitude'] for c in cad}
    return ent


def volume(ent):
    ev = TE.para_volume(ent)
    if 'srtm' in ent:
        ev['srtm'] = dict(ent['srtm'])
    return ev


def limpas(out, regras):
    """{(estação, variável): {dia: valor}} das séries depois da DS-1, sem os dias que o QC tira (contas do próprio teste)."""
    tiram = set(regras['tamanho_mínimo']['ações_que_tiram_o_dia'])
    fora = V._dias_fora(out['etapas']['qc'], tiram)
    res = {}
    for (_r, est, var), s in out['etapas']['deslocamento']['séries'].items():
        d = {}
        for dia, v in zip(s.dia.tolist(), s.valor.tolist()):
            d[dia] = v
        res[(est, var)] = {a: v for a, v in d.items() if v == v and a not in set(fora.get((est, var), np.array([])).tolist())}
    return res


# ---------------------------------------------------------------------------------------------- sem completa: como hoje
def t_padrao():
    ent = base()
    ev = volume(ent)
    a = V.fase1(ev, REGRAS)
    confere('padrão: completa a rodada', a['estado'] == 'completo', a['parada'])
    confere('padrão: nenhuma etapa nova', not any(k in a['etapas'] for k in NOVAS), sorted(a['etapas']))
    confere('padrão: a ilha segue (como o encadeamento_d39)', 'A302' in a['etapas']['dobras']['grupo'])


# ---------------------------------------------------------------------------------------------- altitude
def t_altitude():
    ent = base()
    cad = {c['estação']: c for c in ent['cadastro']}
    k = lambda e: (cad[e]['rede'], e)                                                  # noqa: E731
    cad['E02']['altitude'] = None
    ent['srtm'][k('E02')] = 777.0
    ent['srtm'][k('E01')] = cad['E01']['altitude'] + 500.0
    ent['srtm'][k('E03')] = None
    visto = {}
    real = QC.qc

    def espia(series, cadastro, regras, *a, **kw):
        visto.update({c['estação']: c.get('altitude') for c in cadastro})
        return real(series, cadastro, regras, *a, **kw)
    QC.qc = espia
    try:
        out = V.fase1(volume(ent), REGRAS, completa=True)
    finally:
        QC.qc = real
    confere('altitude: completa a rodada', out['estado'] == 'completo', out['parada'])
    alt = {x['estação']: x for x in out['etapas'].get('altitude', [])}
    confere('altitude: E02 sem cadastro usa o SRTM, "altitude do modelo"',
            alt.get('E02', {}).get('altitude') == 777.0 and alt['E02']['aviso'] == 'altitude do modelo', alt.get('E02'))
    confere('altitude: E01 com mais de 100 m vai para verificação e segue com o cadastro',
            alt.get('E01', {}).get('altitude') == cad['E01']['altitude'] and alt['E01']['verificação'] is True, alt.get('E01'))
    confere('altitude: E03 sem SRTM no ponto, "altitude não verificada" (ALT-1A)',
            alt.get('E03', {}).get('aviso') == 'altitude não verificada', alt.get('E03'))
    confere('altitude: o QC recebe a altitude decidida', visto.get('E02') == 777.0, visto.get('E02'))
    confere('altitude: a entrada não muda', cad['E02']['altitude'] is None)
    cru = [c for c in ent['cadastro']]
    confere('altitude: uma linha por estação que fica', {x['estação'] for x in out['etapas'].get('altitude', [])}
            >= {'E00', 'E01', 'E02', 'E03', 'W2', 'A302'} and len(cru) > len(alt) - 1)
    # o mesmo que a função de hoje
    confere('altitude: E01 igual ao admissao_d39.altitude', alt.get('E01', {}).get('aviso') == ADM.altitude(
        [{'estação': 'x', 'altitude': cad['E01']['altitude']}], {'x': cad['E01']['altitude'] + 500.0}, REGRAS)[0]['aviso'])

    sem = base()
    del sem['srtm']
    o = V.fase1(volume(sem), REGRAS, completa=True)
    confere('altitude: sem srtm, para', o['estado'] == 'parado' and 'altitude' in (o['parada'] or ''), o['parada'])
    falta = base()
    del falta['srtm'][(next(c for c in falta['cadastro'] if c['estação'] == 'E04')['rede'], 'E04')]
    o = V.fase1(volume(falta), REGRAS, completa=True)
    confere('altitude: estação sem linha no srtm, para', o['estado'] == 'parado' and 'E04' in (o['parada'] or ''), o['parada'])


# ------------------------------------------------------------------------------- guardada com série curta (CT-1)
def t_guardada_curta():
    ent = base()
    dias = sorted({l['data'] for l in ent['diario'] if l['estação'] == 'G1'})[:200]
    ent['diario'] = [l for l in ent['diario'] if l['estação'] != 'G1' or l['data'] in dias]
    out = V.fase1(volume(ent), REGRAS, completa=True, até_dobras=True)
    confere('CT-1: a guardada curta continua no limpo, para a validação', any(k[1] == 'G1' for k in out['limpo']),
            (out['estado'], out.get('parada')))
    confere('CT-1: e não vai para a grade', not any(k[1] == 'G1' for k in out['séries_da_grade']))


# ------------------------------------------------------------------------------- guardadas sem a correção (17-A)
def t_guardadas_sem_correcao():
    real = V.deslocamento

    def muda(series, *a, **kw):                                    # a DS-1 "corrige" a guardada G1, um dia de cada série
        des = real(series, *a, **kw)
        for k, s in des['séries'].items():
            if k[1] == 'G1':
                des['séries'][k] = s._replace(dia=s.dia + 1)
        return des
    V.deslocamento = muda
    try:
        out = V.fase1(volume(base()), REGRAS, completa=True)
    finally:
        V.deslocamento = real
    n = out['etapas'].get('guardadas_na_data', {})
    confere('17-A: conta as guardadas corrigidas', n.get('corrigidas_ou_com_trecho_perdido') == ['G1'] and n.get('guardadas'), n)
    sem = out.get('guardadas_sem_correção') or {}
    com = out['séries_da_grade'] if 'séries_da_grade' in out else {}
    confere('17-A: sai a série sem a correção, um dia antes da corrigida', sem and {k[1] for k in sem} == {'G1'}, list(sem))
    limpa = V.fase1(volume(base()), REGRAS, completa=True)
    confere('17-A: sem correção nenhuma, não há leitura ao lado', 'guardadas_sem_correção' not in limpa)


# ------------------------------------------------------------------------------- dias da ANA sem status (SB-1)
def t_sem_status():
    ent = base()
    um = 'E06'                                                              # posto da ANA convencional que chega à grade
    dias = sorted(l['data'] for l in ent['diario'] if l['rede'] == ANA_C and l['estação'] == um and l['variável'] == P and l['valor'] is not None)[5:12]
    for l in ent['diario']:
        if l['rede'] == ANA_C and l['estação'] == um and l['data'] in dias:
            l['status_ana'] = 0
    com = dict(REGRAS, status_ana_aceitos_no_principal=[0, 1], status_ana_sem_status=0)
    a, b = V.fase1(volume(ent), com, completa=True), V.fase1(volume(ent), dict(com, status_ana_aceitos_no_principal=[1]), completa=True)
    n = a['etapas'].get('dias_sem_status')
    confere('SB-1: a contagem do aviso, por estação e ano, no encadeamento', a['estado'] == 'completo' and sum(x['dias'] for x in n) == len(dias)
            and {(x['rede'], x['estação'], x['aviso']) for x in n} == {(ANA_C, um, 'sem status da ANA')}, n)
    confere('SB-1: e um aviso com o total', any('sem status da ANA' in x and f'{len(dias)} dia' in x for x in a['avisos']), a['avisos'])
    chave = (ANA_C, um, P)
    na = [set(o['séries_da_grade'][chave].dia.tolist()) for o in (a, b)]
    foram = {d.toordinal() for d in dias}
    confere('SB-1: os dias sem status entram no principal, e na comparação não', foram <= na[0] and not foram & na[1], (len(na[0]), len(na[1])))
    confere('SB-1: na comparação, sem aviso', b['etapas'].get('dias_sem_status') == [] and not any('sem status da ANA' in x for x in b['avisos']))
    outra = next(c for c in ent['cadastro'] if c['rede'] not in (ANA_C, 'ANA telemétrica') and c['estação'].startswith('E'))['estação']      # o mesmo código em outra rede

    def troca(o):
        if isinstance(o, dict):
            novo = {((ANA_C, outra) + k[2:] if isinstance(k, tuple) and k[:2] == (ANA_C, um) else k): troca(v) for k, v in o.items()}
            return dict(novo, estação=outra) if novo.get('rede') == ANA_C and novo.get('estação') == um else novo
        return [troca(x) for x in o] if isinstance(o, list) else o
    d = V.fase1(volume(troca(ent)), com, completa=True)
    confere('SB-1: a contagem sai com o código da rede, também quando ele se repete em outra rede',
            {(x['rede'], x['estação']) for x in d['etapas'].get('dias_sem_status') or []} == {(ANA_C, outra)}, d['etapas'].get('dias_sem_status'))
    c = V.fase1(volume(ent), REGRAS, completa=True)
    confere('SB-1: regras sem o código do dia sem status: aviso, e não silêncio', 'dias_sem_status' not in c['etapas'] and
            any('status_ana_sem_status' in x for x in c['avisos']), c['avisos'])


# ---------------------------------------------------------------------------------------------- ilhas
def t_ilhas():
    out = V.fase1(volume(base()), REGRAS, completa=True)
    il = out['etapas'].get('ilhas', {})
    confere('ilhas: A302 listada', il.get('estações') == ['A302'], il.get('estações'))
    confere('ilhas: fora das dobras, do QC e das séries', 'A302' not in out['etapas']['dobras']['grupo']
            and not any(k[1] == 'A302' for k in out['etapas']['deslocamento']['séries']))
    confere('ilhas: a série fica guardada para conferência', any(k[1] == 'A302' and k[2] == P for k in il.get('séries', {})))
    confere('ilhas: aviso com a contagem', any('ilha' in a for a in out['avisos']), out['avisos'])


# ---------------------------------------------------------------------------------------------- vento
def t_vento():
    ent = base()
    out = V.fase1(volume(ent), REGRAS, completa=True)
    obtido = out['etapas'].get('vento')
    lat = {c['estação']: (c['latitude'], c['longitude']) for c in ent['cadastro']}
    dist = LIM._haversine(lat['W2'], lat['E00'], REGRAS['raio_da_terra_km'])
    por = {}
    for l in ent['vento_medido']:
        por.setdefault(l['estação'], {})[l['data']] = l['velocidade_medida']
    pares = [{'estação_2m': 'W2', 'estação_z': 'E00', 'distância_km': dist, 'data': d, 'velocidade_2m': por['W2'][d],
              'velocidade_z': por['E00'][d]} for d in sorted(por['W2']) if d != D0 + timedelta(days=100)]
    cad = copy.deepcopy([c for c in ent['cadastro'] if c['estação'] in ('E00', 'W2')])
    esperado = LIM.vento(pares, cad, ent['guardada'], REGRAS)
    confere('vento: há região com razão medida', any(r['razão_medida'] is not None for r in esperado['regiões']))
    confere('vento: razão, fator e IC iguais à conta à mão (sem o dia reprovado)',
            obtido is not None and obtido['regiões'] == esperado['regiões'],
            (obtido and obtido['regiões'], esperado['regiões']))


# ---------------------------------------------------------------------------------------------- normais
def t_normais():
    out = V.fase1(volume(base()), REGRAS, completa=True)
    n = out['etapas'].get('normais')
    confere('normais: existe', n is not None)
    if n is None:
        return
    grade = set(out['etapas']['dobras']['grupo'])
    esperado = {'normais': [], 'fora': []}
    lim = limpas(out, REGRAS)
    entra = {(t['estação'], t['variável']) for t in out['etapas']['tamanho_mínimo'] if t['entra_na_grade']}
    for var in sorted({k[1] for k in entra}):
        linhas = [{'estação': e, 'variável': var, 'data': date.fromordinal(d), 'valor': v}
                  for (e, vv), ds in sorted(lim.items(), key=lambda x: str(x[0][0]).encode())
                  if vv == var and (e, var) in entra and e in grade for d, v in sorted(ds.items())]
        r = NA.normais(linhas, var, REGRAS)
        esperado['normais'] += r['normais']
        esperado['fora'] += r['fora']
    chave = lambda x: (x['variável'], str(x['estação']).encode(), x['mês'])             # noqa: E731
    for c in ('normais', 'fora'):
        confere(f'normais: {c} iguais à conta com as séries limpas da grade', sorted(n[c], key=chave) == sorted(esperado[c], key=chave),
                (len(n[c]), len(esperado[c])))
    confere('normais: há normal calculada', len(n['normais']) > 0)
    confere('normais: a guardada não entra', not any(x['estação'] == 'G1' for x in n['normais'] + n['fora']))


# ---------------------------------------------------------------------------------------------- satélite (VZ-1)
def t_satelite():
    ent = base()
    r = copy.deepcopy(REGRAS)
    r['concorrentes'].append({'variável': P, 'nome': 'CHIRPS', 'método': 'IDW', 'candidatos': [{'variável': P}]})
    r['decisão']['satélite'] = {'variável': P, 'método': 'CHIRPS'}
    r['satélite'] = {'início': date(2002, 1, 1), 'fim': date(2005, 12, 31), 'distância_máxima_km': 1.0,
                     'casas_do_arredondamento_da_lista': 4, 'casas_sem_minuto': 1, 'folga_do_minuto_grau': 0.0001}   # nº 352
    e02 = next(c for c in ent['cadastro'] if c['estação'] == 'E02')
    listas = {f'{a}-{m:02d}': [{'latitude': e02['latitude'], 'longitude': e02['longitude']}]
              for a in range(2002, 2006) for m in range(1, 13)}
    listas['2003-03'] = None
    ent['listas_chirps'] = listas
    visto = {}
    real = DEC.decidir

    def espia(erros, regras, marcados=None):
        visto['marcados'] = marcados
        return real(erros, regras, marcados=marcados)
    DEC.decidir = espia
    try:
        ev = volume(ent)
        ev['listas_chirps'] = listas
        out = V.fase1(ev, r, completa=True)
    finally:
        DEC.decidir = real
    confere('satélite: completa a rodada', out['estado'] == 'completo', out['parada'])
    m = out['etapas'].get('satélite', {}).get('marcados')
    confere('satélite: decidir recebe os marcados', m is not None and visto.get('marcados') == m, (m and m[:5]))
    if m is None:
        return
    lim = limpas(out, r)
    grade = set(out['etapas']['dobras']['grupo'])
    entra = {(t['estação'], t['variável']) for t in out['etapas']['tamanho_mínimo'] if t['entra_na_grade']}
    ems = sorted({(e, (date.fromordinal(d).year, date.fromordinal(d).month)) for (e, v), ds in lim.items()
                  if v == P and (e, v) in entra and e in grade for d in ds})
    cad = [c for c in ent['cadastro']]
    esperado = SAT.marcados_chirps([{'estação': e, 'mês': am} for e, am in ems], cad, listas, r)
    confere('satélite: os marcados do satelite_d39', m == esperado, (len(m), len(esperado)))
    confere('satélite: E02 sempre marcada e 2003-03 marca todas', all((e, am) in set(m) for e, am in ems
                                                                     if e == 'E02' or am == (2003, 3))
            and not any(e == 'E00' and am == (2003, 4) for e, am in m))
    # [23/12/2026] LP-N: com as marcas prontas, de toda estação com precipitação e em todos os meses, a mesma decisão
    leit = volume(ent)
    todas = MC.marcas([c for c in leit['cadastro'] if any(k[:2] == (c['rede'], c['estação']) and k[2] == P for k in leit['séries'])], listas, r)
    o = V.fase1(volume(ent) | {'marcas_chirps': todas}, r, completa=True)
    confere('satélite: as marcas prontas dão os mesmos marcados e a mesma decisão', o['etapas']['satélite']['marcados'] == m and
            repr(o['etapas']['decidir']) == repr(out['etapas']['decidir']) and len(todas) > len(m), (o['parada'], len(todas), len(m)))
    confere('e seguem todas para o quadro, também as das guardadas', o.get('marcas_chirps') == {(k[1], am) for k, am in todas} and
            {k[1] for k, _am in todas} - set(o['etapas']['dobras']['grupo']), len(todas))
    fora = [(('GHCN-Daily', 'E00'), (2003, 4))]                              # o mesmo código, numa rede que as camadas já tiraram do cadastro
    o = V.fase1(volume(ent) | {'marcas_chirps': todas + fora}, r, completa=True, até_dobras=True)
    confere('LP-N: a marca de estação de fora do cadastro não cai na de mesmo código de outra rede', o['marcados'] == m and
            ('E00', (2003, 4)) not in o['marcas_chirps'], len(o['marcados']))
    dois = volume(ent)
    dois['cadastro'].append(dict(next(c for c in dois['cadastro'] if c['estação'] == 'E00'), rede='ANA telemétrica', latitude=-9.0, longitude=-60.0))
    dois['coordenadas'].append({'estação': 'E00', 'rede': 'ANA telemétrica', 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
    dois['srtm'][('ANA telemétrica', 'E00')] = 100.0
    a = V.fase1(copy.deepcopy(dois) | {'listas_chirps': listas}, r, completa=True, até_dobras=True)
    b = V.fase1(copy.deepcopy(dois) | {'marcas_chirps': todas + fora}, r, completa=True, até_dobras=True)
    confere('LP-N: com código repetido entre redes ("rede|código"), os mesmos marcados', a['marcados'] and a['marcados'] == b['marcados'] and
            all('|' in e for e, _am in a['marcados']), (a['parada'], b['parada']))
    r2 = copy.deepcopy(r)
    del r2['satélite']['fim']
    o = V.fase1(volume(ent) | {'listas_chirps': listas}, r2, completa=True)
    confere("satélite: sem regras['satélite']['fim'] (PS-1), para antes das contas", o['estado'] == 'parado'
            and "'fim'" in (o['parada'] or '') and 'deslocamento' not in o['etapas'], o['parada'])
    ev = volume(ent)
    ev.pop('listas_chirps', None)
    o = V.fase1(ev, r, completa=True)
    confere('satélite: sem as listas do CHIRPS, para', o['estado'] == 'parado' and 'CHIRPS' in (o['parada'] or ''), o['parada'])


# ---------------------------------------------------------------------------------------------- uma estação de fora
def t_uma_estacao():
    modos = []
    real = CV.validacao_cruzada

    def espia(*a, **kw):
        modos.append((a[3], a[4], kw.get('modo', a[8] if len(a) > 8 else 'blocos')))
        return real(*a, **kw)
    CV.validacao_cruzada = espia
    try:
        out = V.fase1(volume(base()), REGRAS, completa=True)
    finally:
        CV.validacao_cruzada = real
    conc = [(c['variável'], c['nome']) for c in REGRAS['concorrentes']]
    u = out['etapas'].get('validação_uma_estação', [])
    confere('uma estação: uma saída por concorrente', [(x['variável'], x['nome']) for x in u] == conc, u and len(u))
    confere('uma estação: cada concorrente nos dois modos', sorted(modos) == sorted([(v, n, m) for v, n in conc
                                                                                   for m in ('blocos', 'uma estação')]), modos)
    confere('uma estação: erros em arranjos, e a decisão segue só com os blocos', all(isinstance(x['saída']['erros'], CV.Erros)
                                                                                 for x in u) and len(u) > 0)


# ---------------------------------------------------------------------------------------------- cópias a mais de 1 km (nº 496)
def t_copias():
    out = V.fase1(volume(base()), REGRAS, completa=True)
    confere('cópias: a etapa sai na rodada completa', set(out['etapas'].get('cópias', {})) >= {'pares', 'séries_retiradas', 'entre_camadas'},
            sorted(out['etapas']))

    def com_copia(so_2003):
        """A E04 (automática, com janela) e uma convencional a 5 km com a mesma precipitação nominal e mais dias com dado."""
        ent = base()
        cad = {c['estação']: c for c in ent['cadastro']}
        e04 = cad['E04']
        ent['cadastro'].append(dict(e04, estação='CP', rede='INMET convencional', latitude=e04['latitude'] + 0.045, trocas_de_metadado=[],
                                    altura_do_vento_m=None))
        ent['coordenadas'].append({'estação': 'CP', 'rede': 'INMET convencional', 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
        ent['srtm'][('INMET convencional', 'CP')] = e04['altitude']
        rng = np.random.default_rng(11)
        novas = [dict(l, estação='CP', rede='INMET convencional', horas_com_dado=None, status_ana=None) for l in ent['diario']
                 if l['estação'] == 'E04' and l['variável'] == P and (not so_2003 or l['data'].year == 2003)]
        for i in range(700):                                                           # dias só da convencional: ela tem mais dias
            d = date(2000, 1, 1) + timedelta(days=i)
            novas.append({'estação': 'CP', 'rede': 'INMET convencional', 'data': d, 'variável': P, 'status_ana': None, 'horas_com_dado': None,
                          'valor': round(float(rng.gamma(0.7, 12.0)), 1) if rng.random() < 0.5 else 0.0})
        ent['diario'].extend(novas)
        ent['diario'].sort(key=lambda l: (l['rede'].encode(), l['estação'].encode(), l['variável'].encode(), l['data']))
        com_dado = {l['data'] for l in ent['diario'] if l['estação'] == 'E04' and l['variável'] == P and l['valor'] is not None
                    and (l['horas_com_dado'] is None or l['horas_com_dado'] >= REGRAS['horas_mínimas_do_dia'])}
        return V.fase1(volume(ent), REGRAS, completa=True), com_dado

    def dias_da_e04(out):
        return [d for (_r, est, var), x in out['etapas']['deslocamento']['séries'].items() if est == 'E04' and var == P
                for d in x.dia.tolist()]
    ent = base()
    visto, real = {}, V.CP.copias

    def espia(series, vento, cadastro, fichas, regras, grade, *a, **kw):
        visto['grade'] = set(grade)
        return real(series, vento, cadastro, fichas, regras, grade, *a, **kw)
    regras = copy.deepcopy(REGRAS)
    regras['dobras']['redes_fora_da_grade'] = ['GHCN-Daily']                         # como SONDA, LABREN e BSRN na rodada
    V.CP.copias = espia
    try:
        V.fase1(volume(ent), regras, completa=True)
    finally:
        V.CP.copias = real
    redes = {r for r, _e in visto.get('grade', set())}
    confere('cópias: rede fora da grade não serve de vizinha', bool(redes) and 'GHCN-Daily' not in redes, sorted(redes))

    o, _ = com_copia(False)
    confere('cópias: a rodada completa com a cópia', o['estado'] == 'completo', o['parada'])
    confere('cópias: a série toda que sai não volta pela janela das automáticas', not dias_da_e04(o) and
            any(p['sai'] == 'INMET automática:E04' for p in o['etapas']['cópias']['pares']), (len(dias_da_e04(o)), o['etapas']['cópias']['pares']))
    confere('cópias: aviso sem código de estação', any('cópias a mais de 1 km' in a and 'E04' not in a for a in o['avisos']), o['avisos'])
    o, com_dado = com_copia(True)
    ficou = [date.fromordinal(d) for d in dias_da_e04(o)]
    voltou = [d for d in ficou if d.year == 2003 and d in com_dado]                      # saem só os dias em comum do ano copiado
    confere('cópias: os dias em comum do ano copiado não voltam pela janela das automáticas; os outros anos ficam',
            not voltou and {2002, 2004} <= {d.year for d in ficou}, (voltou[:8], o['etapas']['cópias']['pares']))


def main():
    for t in (t_padrao, t_altitude, t_guardada_curta, t_guardadas_sem_correcao, t_sem_status, t_ilhas, t_vento, t_normais, t_satelite, t_uma_estacao, t_copias):
        try:
            t()
        except Exception as e:                                                        # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('ERRO:', t.__name__, type(e).__name__, str(e)[:300])
            traceback.print_exc(limit=3)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
