"""Teste da ligação da radiação solar das convencionais (radiacao_d39.py; OQ-1, AN-6, BI-1) e dela no encadeamento, escrito ANTES
do código (regra 5). Dados sintéticos; sementes e tamanhos SÓ DESTE TESTE. Sem Earth Engine, sem rede.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_radiacao_d39.py"""
import copy
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import angstrom_d39 as AG                                                             # noqa: E402
import compacto_d39 as K                                                              # noqa: E402
import encadeamento_volume_d39 as V                                                   # noqa: E402
import grade_d39 as GR                                                                # noqa: E402
import insolacao_d39 as IN                                                            # noqa: E402
import leitura_volume_d39 as LV                                                       # noqa: E402
import qc_rs_estimada_d39 as QR                                                       # noqa: E402
import radiacao_d39 as RA                                                             # noqa: E402
import regras_producao_d39 as REG                                                     # noqa: E402
import saidas_d39 as SA                                                               # noqa: E402
import teste_etapas_fase1_d39 as TF                                                   # noqa: E402

OK, FALHAS = [0], [0]
C, A, RS = 'INMET convencional', 'INMET automática', 'radiação solar'
RG = REG.regras()
REGIÃO = RG['regiões'][0]
D0 = date(2001, 1, 1).toordinal()
ND = 800


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:600])


def serie(dias, v):
    n = len(dias)
    return K.Serie(np.asarray(dias, np.int32), np.asarray(v, float), np.full(n, K.AUSENTE, np.int16), np.full(n, K.AUSENTE, np.int16))


def rede(atraso=None, n=4, nd=ND, d0=D0):
    """n pares a ~0,5 km, perto uns dos outros. O sol de cada dia é o mesmo na rede, com ruído. atraso {par: k}: a insolação de um
    dia é lançada na data k dias depois."""
    rng = np.random.default_rng(5)
    cad, insol, series = [], {}, {}
    f = np.clip(rng.uniform(0, 1, nd + 10), 0.02, 0.98)
    for i in range(n):
        lat = -10.0 - 0.2 * i
        for cod, r, la in ((f'C{i}', C, lat), (f'A{i}', A, lat + 0.005)):
            cad.append({'estação': cod, 'rede': r, 'latitude': la, 'longitude': -50.0, 'altitude': 300.0, 'região': REGIÃO,
                        'guardada': False, 'trocas_de_metadado': []})
        dias = np.arange(d0, d0 + nd)
        fi = np.clip(f[5:nd + 5] + rng.normal(0, 0.03, nd), 0.01, 0.99)
        ra = np.array([GR.ra(lat, date.fromordinal(int(d)).timetuple().tm_yday) for d in dias])
        k = (atraso or {}).get(i, 0)
        lanca = dias + k
        insol[(C, f'C{i}')] = LV.Insolacao(lanca.astype(np.int32), np.minimum(np.round(fi * IN._duracoes(lat, dias), 3),
                                                                             IN._duracoes(lat, lanca) - 1e-6))
        series[(A, f'A{i}', RS)] = serie(dias, (0.22 + 0.52 * fi) * ra + rng.normal(0, 0.2, nd))
    return cad, insol, series


# ------------------------------------------------------------------------------------ o dia da insolação (AN-6)
def t_dia():
    cad, insol, series = rede()
    pir = {(k[0], k[1]): s for k, s in series.items()}
    r = RA.confere_dia(insol, pir, cad, RG)
    confere('data nominal: a insolação e a radiação solar no mesmo dia', r['dia'] == 'data nominal', r)
    confere('uma linha por par e a de todos juntos', [x['convencional'] for x in r['tabela']]
            == [f'{C}|C{i}' for i in range(4)] + ['todos'], r['tabela'])
    x = r['tabela'][0]
    confere('os mesmos dias nos três deslocamentos', x['dias'] == ND - 2 and x['r_0'] > 0.95 and abs(x['r_-1']) < 0.2
            and abs(x['r_+1']) < 0.2, x)
    # conta à mão do r do primeiro par
    s, a = insol[(C, 'C0')], pir[(A, 'A0')]
    ra = np.array([GR.ra(-10.0, date.fromordinal(int(d)).timetuple().tm_yday) for d in a.dia])
    y, z = a.valor / ra, s.valor / IN._duracoes(-10.0, s.dia)
    confere('r à mão', abs(np.corrcoef(z[1:-1], y[1:-1])[0, 1] - x['r_0']) < 1e-9
            and abs(np.corrcoef(z[1:-1], y[2:])[0, 1] - x['r_+1']) < 1e-9
            and abs(np.corrcoef(z[1:-1], y[:-2])[0, 1] - x['r_-1']) < 1e-9, x)

    _c, um, _s = rede({i: 1 for i in range(4)})
    r = RA.confere_dia(um, pir, cad, RG)
    confere('insolação lançada um dia depois: a melhor é a radiação solar do dia anterior', r['dia'] != 'data nominal'
            and all(x['melhor'] == -1 for x in r['tabela']), r)
    _c, so1, _s = rede({2: 1})
    r = RA.confere_dia(so1, pir, cad, RG)
    confere('um par só fora da data nominal: não é data nominal, e diz qual', r['dia'] != 'data nominal' and 'C2' in r['dia']
            and 'C1' not in r['dia'], r['dia'])
    r = RA.confere_dia({}, pir, cad, RG)
    confere('sem par: não dá para conferir, e não é data nominal', r['dia'] != 'data nominal' and 'sem par' in r['dia'], r)
    curta = {k: LV.Insolacao(s.dia[:300], s.valor[:300]) for k, s in insol.items()}
    confere('par com menos de 365 dias não conta (AN-4)', 'sem par' in RA.confere_dia(curta, pir, cad, RG)['dia'])
    g = [dict(c, guardada=c['estação'] == 'C1') for c in cad]
    confere('a guardada não entra em par (RG-11)', f'{C}|C1' not in [x['convencional'] for x in
            RA.confere_dia(insol, pir, g, RG)['tabela']])


# ------------------------------------------------------------------------------------ a ligação inteira (OQ-1)
def t_liga():
    cad, insol, series = rede()
    insol[(C, 'C0')].valor[10] = 30.0                                                  # maior que N: BI-1
    antes = copy.deepcopy((cad, insol, series))
    r = RA.liga(insol, series, cad, RG)
    confere('a entrada não muda', repr(antes) == repr((cad, insol, series)))
    confere('não para', r['parada'] is None, r['parada'])
    confere('uma série estimada por convencional', sorted(r['séries']) == [(C, f'C{i}', RS) for i in range(4)], list(r['séries']))
    s = r['séries'][(C, 'C0', RS)]
    confere('o dia reprovado na insolação não é estimado', D0 + 10 not in s.dia.tolist() and len(s.dia) > ND - 60, len(s.dia))
    confere('REPROVADOS: o dia, com o código faixa', [(x['estação'], x['código'], x['dias']) for x in r['reprovados']]
            == [('C0', 'faixa', 1)], r['reprovados'])
    # as mesmas contas, etapa por etapa
    pir = {(k[0], k[1]): x for k, x in series.items()}
    ap, _l, _r = IN.controla(insol, cad, RG)
    est = AG.calibra_e_estima(ap, pir, cad, RG, 'data nominal')
    qc = QR.controla(est['estimada'], pir, cad, RG)
    confere('a mesma saída das etapas, uma a uma', r['células'] == est['células'] and r['conferência'] == est['conferência']
            and r['marcas'] == qc['marcas'] and all(np.array_equal(r['séries'][k + (RS,)].dia, x.dia)
                                                    and np.array_equal(r['séries'][k + (RS,)].valor, x.valor)
                                                    for k, x in qc['aprovada'].items()))
    d = dict(zip(series[(A, 'A0', RS)].dia.tolist(), series[(A, 'A0', RS)].valor.tolist()))
    e = [v - d[x] for x, v in zip(s.dia.tolist(), s.valor.tolist())]
    confere('a estimada segue o piranômetro ao lado', np.sqrt(np.mean(np.square(e))) < 1.0, np.sqrt(np.mean(np.square(e))))

    _c, um, _s = rede({i: 1 for i in range(4)})
    r = RA.liga(um, series, cad, RG)
    confere('fora da data nominal: a rodada para e mostra a tabela (BI-1)', r['parada'] and 'AN-6' in r['parada']
            and not r['séries'] and len(r['dia_da_insolação']) == 5, r['parada'])
    r = RA.liga({}, series, cad, RG)
    confere('sem insolação nenhuma: nada a estimar, sem parada', r['parada'] is None and r['séries'] == {}, r)
    try:
        RA.liga(insol, {**series, (C, 'C0', RS): series[(A, 'A0', RS)]}, cad, RG)
        confere('convencional que já tem radiação solar: erro', False)
    except ValueError as e:
        confere('convencional que já tem radiação solar: erro', 'C0' in str(e), e)


# ------------------------------------------------------------------------------------ no encadeamento
def entrada():
    """A rede do teste das etapas, mais 4 pares convencional × automática com insolação e radiação solar."""
    ev = TF.volume(TF.base())
    cad, insol, series = rede(d0=TF.D0.toordinal(), nd=480)
    cad = [{k: v for k, v in c.items() if k != 'guardada'} for c in cad]
    for c in cad:
        ev['cadastro'].append(dict({k: None for k in ev['cadastro'][0]}, **c))
        ev['coordenadas'].append({'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
        ev['srtm'][(c['rede'], c['estação'])] = 300.0
    janela = dict(ev.get('janela_das_automáticas') or {})
    for k, s in series.items():
        janela[k] = s._replace(horas=np.full(len(s.dia), 24, np.int16))
        ev['séries'][k] = s
    ev['janela_das_automáticas'] = janela
    ev['insolação'] = insol
    regras = copy.deepcopy(TF.REGRAS)
    for k in ('angstrom',):
        regras[k] = RG[k]
    return ev, regras


def t_encadeamento():
    ev, regras = entrada()
    sem = {k: v for k, v in ev.items() if k != 'insolação'}
    a = V.fase1(sem, regras, completa=True, até_dobras=True)
    confere('sem insolação: como antes, só os piranômetros', a['estado'] == 'dobras' and 'radiação_estimada' not in a['etapas']
            and not any(k[0] == C and k[2] == RS for k in a['limpo']), (a['parada'], [k for k in a['limpo'] if k[2] == RS]))
    guarda = RA.liga
    visto = {}
    RA.liga = lambda i, s, c, r: visto.update(insol=i, series=s) or guarda(i, s, c, r)
    try:
        b = V.fase1(ev, regras, completa=True, até_dobras=True)
    finally:
        RA.liga = guarda
    confere('com insolação: vai até as dobras', b['estado'] == 'dobras', b['parada'])
    et = b['etapas'].get('radiação_estimada') or {}
    confere('as estimadas entram no limpo e nas dobras', sum(k[0] == C and k[2] == RS for k in b['limpo']) == 4
            and all(k[1] in b['etapas']['dobras']['grupo'] for k in b['limpo'] if k[2] == RS), [k for k in b['limpo'] if k[2] == RS])
    confere('o tamanho mínimo é contado depois da estimada (OQ-1)', sum(t['variável'] == RS and t['estação'].endswith(
            ('C0', 'C1', 'C2', 'C3')) for t in b['etapas']['tamanho_mínimo']) == 4)
    confere('o resto não muda', all(k in b['limpo'] and np.array_equal(s.valor, b['limpo'][k].valor) for k, s in a['limpo'].items()))
    confere('entram só os piranômetros aprovados: sem os dias que o QC tirou', visto and all(
        not np.isin(s.dia, V._dias_fora(a['etapas']['qc'], {'reprovado', 'verificação'}).get((k[1], RS), [])).any()
        for k, s in visto['series'].items() if k[2] == RS))
    # um dia impossível no piranômetro, um absurdo na estimada (sol o dia todo num dia nublado) e uma insolação curta
    ruim = copy.deepcopy(ev)
    nublado = int(np.flatnonzero(ruim['insolação'][(C, 'C0')].valor < 0.8)[0])
    d0 = int(ruim['insolação'][(C, 'C1')].dia[0])
    ruim['insolação'][(C, 'C1')].valor[nublado] = IN._duracoes(-10.2, [d0 + nublado])[0] - 0.05
    ruim['janela_das_automáticas'][(A, 'A2', RS)].valor[100] = 90.0
    curta = (C, 'C9')
    x = next(c for c in ruim['cadastro'] if c['estação'] == 'C3')
    ruim['cadastro'].append(dict(x, estação='C9', latitude=x['latitude'] - 0.1))
    ruim['coordenadas'].append({'estação': 'C9', 'rede': C, 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
    ruim['srtm'][curta] = 300.0
    s = ruim['insolação'][(C, 'C3')]
    ruim['insolação'][curta] = LV.Insolacao(s.dia[:100].copy(), s.valor[:100].copy())
    visto.clear()
    RA.liga = lambda i, s, c, r: visto.update(insol=i, series=s) or guarda(i, s, c, r)
    try:
        c = V.fase1(ruim, regras, completa=True, até_dobras=True)
    finally:
        RA.liga = guarda
    p = next(s for k, s in visto['series'].items() if k[2] == RS and k[1].endswith('A2'))
    confere('o dia que o QC tirou do piranômetro não entra na calibração', c['estado'] == 'dobras' and d0 + 100 not in p.dia.tolist()
            and d0 + 101 in p.dia.tolist(), c['parada'])
    e = next(s for k, s in c['limpo'].items() if k[2] == RS and k[1].endswith('C1'))
    confere('o dia absurdo da estimada cai no controle dela (passo 4)', d0 + nublado not in e.dia.tolist(), nublado)
    linhas = SA.reprovados(dict(ruim, repetidas_do_ghcnd=[]), c, ruim['coordenadas'], regras)
    achou = {(x['estação'], x['etapa'], x['data_inicial']) for x in linhas if x['variável'] == RS}
    confere('os dois dias vão ao REPROVADOS.csv pelo QC', {('A2', 'QC', date.fromordinal(d0 + 100).isoformat()),
            ('C1', 'QC', date.fromordinal(d0 + nublado).isoformat())} <= achou, sorted(achou)[:8])
    dela = [x for x in linhas if x['estação'] == 'C9' and x['variável'] == RS and x['etapa'] == 'tamanho mínimo']
    confere('a estimada curta sai pelo tamanho mínimo, com os dias dela', len(dela) == 1 and 0 < dela[0]['dias'] <= 100, dela)
    linhas = SA.reprovados(dict(ev, repetidas_do_ghcnd=[]), b, ev['coordenadas'], regras)
    confere('REPROVADOS.csv sem linha a mais quando nada foi reprovado', not [x for x in linhas if x['etapa'] == 'insolação'])
    confere('o aviso do Angström genérico', any('Angström genérico' in x for x in b['avisos']) ==
            any(c['aviso'] for c in et['células']), b['avisos'])

    ficha = SA.fichas(dict(ev, repetidas_do_ghcnd=[]), b, linhas, regras)
    confere('AN-8: o Angström genérico vai na ficha das convencionais, só nela', ficha.count('Angström genérico (0,25 e 0,50)') == 1
            and 'Angström genérico' in ficha.split(f'## {C}')[1].split('\n## ')[0], ficha[:300])

    ruim = copy.deepcopy(ev)
    ruim['insolação'][(C, 'C1')].valor[3] = -1.0
    c = V.fase1(ruim, regras, completa=True, até_dobras=True)
    linhas = SA.reprovados(dict(ruim, repetidas_do_ghcnd=[]), c, ruim['coordenadas'], regras)
    confere('o dia reprovado da insolação vai ao REPROVADOS.csv', [(x['rede'], x['estação'], x['código'], x['dias']) for x in linhas
            if x['etapa'] == 'insolação'] == [(C, 'C1', 'faixa', 1)], [x for x in linhas if x['etapa'] == 'insolação'])

    _x, um, _s = rede({i: 1 for i in range(4)}, d0=TF.D0.toordinal(), nd=480)
    c = V.fase1(dict(ev, insolação=um), regras, completa=True, até_dobras=True)
    confere('fora da data nominal: a rodada para', c['estado'] == 'parado' and 'AN-6' in (c['parada'] or '')
            and len(c['etapas']['radiação_estimada']['dia_da_insolação']) == 5, c['parada'])
    fica = {k: LV.Insolacao(s.dia, s.valor) for k, s in ev['insolação'].items()}
    fica[(C, 'fora do cadastro')] = fica[(C, 'C0')]
    c = V.fase1(dict(ev, insolação=fica), regras, completa=True, até_dobras=True)
    confere('a insolação de estação que saiu não entra', c['estado'] == 'dobras' and not any('fora' in k[1] for k in c['limpo']))


def main():
    for t in (t_dia, t_liga, t_encadeamento):
        try:
            t()
        except Exception as e:                                                        # noqa: BLE001
            import traceback
            FALHAS[0] += 1
            print('ERRO:', t.__name__, type(e).__name__, str(e)[:300])
            traceback.print_exc(limit=5)
    print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
    sys.exit(1 if FALHAS[0] else 0)


if __name__ == '__main__':
    main()
