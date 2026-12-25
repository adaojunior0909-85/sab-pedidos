# [22/12/2026] Teste do encadeamento da fase 1 do D39 com as versões de volume (encadeamento_volume_d39.py), escrito ANTES do
# código (regra 5), pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item (29): "ligar as quatro versões de volume no
# encadeamento, com a leitura por partes, aceito só com a mesma saída do encadeamento de hoje em dados sintéticos". O
# encadeamento_d39.fase1 de hoje, com as etapas de hoje, é o gabarito: o mesmo estado, a mesma parada, os mesmos avisos na mesma
# ordem e a mesma saída de cada etapa, com os mesmos números (sem tolerância). Só o 'diario' do deslocamento é comparado sem olhar
# a ordem das linhas, porque a versão nova o guarda por série.
#
# Contrato (leitura declarada, ⚠): fase1(entradas, regras, processos=1, estações_por_grupo=50), com as entradas do fase1 de hoje,
#   menos 'séries' (compacto_d39.compactar) no lugar de 'diario', 'vento' (compactar_vento) no de 'vento_medido' e
#   'janela_das_automáticas' também em séries; é o que a leitura_volume_d39.ler entrega. Na saída, etapas['deslocamento']['séries']
#   no lugar de ['diario'], etapas['qc'] é um qc_volume_d39.Marcas e os 'erros' da validação são cv_volume_d39.Erros.
#
# Partes (sem argumento, todas): a (redes sintéticas com tudo o que o encadeamento trata, 4 sementes); b (a rede do
# teste_qc_d39_escala.py, com as anomalias do QC); p (paradas); l (da leitura por partes até a decisão); d (datas que colidem
# depois do deslocamento, à mão); e (tempo e memória). Sementes SÓ DE TESTE. Sem Earth Engine, sem rede, sem dado real.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_encadeamento_volume_d39.py [a b p l d e]  (0 só se tudo passar)
#
# [22/12/2026, nota datada] Mudado pelo "pode" do responsável de 22/12/2026 23:14:11 UTC ("Código da 18-A (duas leituras de
# precipitação na mesma data depois da DS-1)"), ANTES do código (regra 5): "mudar, com nota datada, os pontos do
# teste_encadeamento_volume_d39.py que cobram o comportamento antigo (o caso D1 e a exigência "datas que colidem") e incluir a tabela
# nova na comparação dele". Antes, o D1 cobrava as duas linhas na série (7,0 e 9,0 em 01/01/2003), o QC com a última e a validação
# com a última com valor, e a parte a cobrava alguma data com duas linhas no diário. Agora, pela 18-A (nota datada no fim do
# PROTOCOLO_D39), o D1 cobra a data sem valor, com o aviso e a contagem; a parte a, alguma data tirada e nenhuma repetida; e a
# diferenca() compara também 'datas_repetidas'. Caso novo: D2, os casos da 18-A do teste_deslocamento_d39.py (DS-16 a DS-24 e
# DS-26 a DS-28) nas duas versões. A data sem valor fica numa linha só, vazia, e não como dia ausente (l.448; ver o DS-26).
import copy
import math
import os
import random
import resource
import shutil
import sys
import time
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import deslocamento_d39 as DS                                                         # noqa: E402
import encadeamento_d39 as REF                                                        # noqa: E402
import teste_admissao_d39 as TA                                                       # noqa: E402
import teste_duplicatas_d39_precipitacao as TD                                        # noqa: E402
import teste_limites_d39 as TL                                                        # noqa: E402
import teste_qc_d39 as TQ                                                             # noqa: E402

SEMENTE = 141421356                                   # só de teste
P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
INMET_C, INMET_A, ANA_C, ANA_T, GHCN_D = 'INMET convencional', 'INMET automática', 'ANA convencional', 'ANA telemétrica', 'GHCN-Daily'
UM = timedelta(days=1)
RUINS = []

REGRAS = {**copy.deepcopy(TQ.REGRAS), **copy.deepcopy(TL.REGRAS), **copy.deepcopy(TA.REGRAS),
          'duplicatas': copy.deepcopy(TD.REGRAS['duplicatas']),
          'deslocamento': dict(DS.regras_deslocamento_registradas(), sorteios=100),
          'estações_de_teste': {'códigos': [(ANA_T, '01547112')], 'operadoras': {ANA_T: ['Entidade_Teste']}},
          'concorrentes': [
              {'variável': P, 'nome': 'referência', 'método': 'ADW', 'candidatos': [{'variável': P}]},
              {'variável': P, 'nome': 'IDW', 'método': 'IDW', 'candidatos': [{'variável': P}]},
              {'variável': TN, 'nome': 'referência', 'método': 'IDW com altitude', 'candidatos': [{'variável': TN}]},
              {'variável': TN, 'nome': 'ADW com altitude', 'método': 'ADW com altitude', 'candidatos': [{'variável': TN}]}]}


def diz(ident, p):
    print(f'{"FALHOU" if p else "PASSOU"}  [{ident}]' + (f'\n        {str(p)[:700]}' if p else ''), flush=True)
    if p:
        RUINS.append(ident)


def tenta(ident, f):
    try:
        p = f()
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    diz(ident, p)


def para_volume(ent):
    out = {k: v for k, v in ent.items() if k not in ('diario', 'vento_medido', 'janela_das_automáticas')}
    out['séries'], out['vento'] = K.compactar(ent['diario']), K.compactar_vento(ent.get('vento_medido') or [])
    if ent.get('janela_das_automáticas') is not None:
        out['janela_das_automáticas'] = K.compactar(ent['janela_das_automáticas'])
    return out


def em_linhas(s):
    s = dict(s, etapas=dict(s['etapas']))
    e = s['etapas']
    if 'deslocamento' in e:
        d = dict(e['deslocamento'])
        d['diario'] = [l for k, x in d.pop('séries').items() for l in K.linhas_da_serie(k, x)]
        e['deslocamento'] = d
    if 'qc' in e:
        e['qc'] = list(e['qc'].linhas())
    if 'validação' in e:
        e['validação'] = [dict(v, saída=dict(v['saída'], erros=list(v['saída']['erros'].linhas()))) for v in e['validação']]
    return s


def _ordem(l):
    return (l['rede'], l['estação'], l['variável'], l['data'].toordinal(), repr(l['valor']), repr(l['horas_com_dado']))


def _pela_ordem_dos_grupos(marcas):
    """[25/12/2026] Com mais de um processo o QC sai um grupo de variáveis depois do outro; dentro do grupo, a ordem é a de antes."""
    return sorted(marcas, key=lambda m: 'temperatura' if m['variável'].startswith('temperatura') else m['variável'])


def diferenca(esp, obt, processos=1):
    for k in ('estado', 'parada', 'avisos', 'dependências'):
        if esp[k] != obt[k]:
            return f'{k}: {esp[k]} x {obt[k]}'
    if set(esp['etapas']) != set(obt['etapas']):
        return f"etapas: {sorted(esp['etapas'])} x {sorted(obt['etapas'])}"
    for k, a in esp['etapas'].items():
        b = obt['etapas'][k]
        if k == 'deslocamento':
            for t in ('trechos', 'marcas', 'avisos', 'datas_repetidas', 'diario'):       # [22/12/2026] a tabela da 18-A
                x, y = a[t], b[t]
                if t == 'diario':                      # o do gabarito já vem com o nome "rede|código" (a etapa seguinte o muda)
                    x, y = sorted(x, key=_ordem), sorted(y, key=_ordem)
                if x != y:
                    i = next((i for i, (u, v) in enumerate(zip(x, y)) if u != v), min(len(x), len(y)))
                    return f'deslocamento, {t}: {len(y)} em vez de {len(x)}; o {i}: {x[i:i + 1]} x {y[i:i + 1]}'
        elif k == 'qc' and processos > 1 and _pela_ordem_dos_grupos(a) == _pela_ordem_dos_grupos(b):
            continue
        elif a != b:
            if isinstance(a, list):
                i = next((i for i, (u, v) in enumerate(zip(a, b)) if u != v), min(len(a), len(b)))
                return f'{k}: {len(b)} em vez de {len(a)}; o {i}: {str(a[i:i + 1])[:250]} x {str(b[i:i + 1])[:250]}'
            return f'{k}: {str(a)[:250]} x {str(b)[:250]}'
    return None


def confere(ident, ent, regras, exige=None, variantes=((1, 50),)):
    def f():
        import encadeamento_volume_d39 as V
        t = time.time()
        esp = REF.fase1(ent, regras)
        t_ref = time.time() - t
        ev = para_volume(ent)
        antes = copy.deepcopy(({k: v for k, v in ev.items() if k not in ('séries', 'vento', 'janela_das_automáticas')}, regras))
        crus = [[a.tobytes() for x in (ev.get(c) or {}).values() for a in x] for c in ('séries', 'vento', 'janela_das_automáticas')]
        for proc, por in variantes:
            t = time.time()
            obt = V.fase1(ev, regras, processos=proc, **{'estações_por_grupo': por})
            t_vol = time.time() - t
            p = diferenca(esp, em_linhas(obt), proc)
            if p:
                return f'{proc} processo(s), {por} estação(ões) por grupo: {p}'
        if ({k: v for k, v in ev.items() if k not in ('séries', 'vento', 'janela_das_automáticas')}, regras) != antes or crus != \
                [[a.tobytes() for x in (ev.get(c) or {}).values() for a in x] for c in ('séries', 'vento', 'janela_das_automáticas')]:
            return 'a entrada mudou'
        print(f'        {len(ent["diario"])} linhas; hoje {t_ref:.1f} s, volume {t_vol:.1f} s; {esp["estado"]}')
        return exige(esp) if exige else None
    tenta(ident, f)


# ---------------------------------------------------------------------------------------------- rede sintética
def rede(semente, repete=False, dias=800):
    """Uma rede com o que o encadeamento trata: cópias, séries deslocadas (inteiras e só num trecho), estação com as vizinhas em
    desacordo, gêmeas da guardada, estação de teste, fora do Brasil, série curta, sem valor, automáticas com a janela."""
    rng = random.Random(semente)
    d0 = date(2002, 11, 1)
    base = [round(rng.gammavariate(0.7, 12.0), 1) if rng.random() < 0.5 else 0.0 for _ in range(dias + 8)]
    temp = [18 + 3 * math.cos(i / 58) + rng.gauss(0, 1.5) for i in range(dias + 8)]
    cad, di, jan, co = [], [], [], []

    def lin(est, r, var, d, v, h=None, onde=None):
        (di if onde is None else onde).append({'estação': est, 'rede': r, 'data': d, 'variável': var, 'valor': v,
                                               'status_ana': (1 if rng.random() > 0.004 else 2) if r == ANA_C else None, 'horas_com_dado': h})

    def nova(est, r, la, lo, desl=0, corte=None, ar=False, quantos=dias, operadora='', dentro=True, dist=0.0, copia=None, troca=None, ruido=0.15):
        cad.append({'estação': est, 'rede': r, 'latitude': la, 'longitude': lo, 'altitude': round(rng.uniform(0, 900), 1), 'UF': 'MG',
                    'região': 'Sudeste', 'trocas_de_metadado': [(d0 + timedelta(days=troca), 'troca')] if troca else [],
                    'operadora': operadora, 'código_OMM': '', 'código_ICAO': '', 'altura_do_vento_m': None, 'guardada': None})
        co.append({'estação': est, 'rede': r, 'dentro_do_brasil': dentro, 'distância_à_divisa_km': dist})
        for i in range(min(quantos, dias)):
            if rng.random() < 0.03:
                continue
            k = i + 3 + (desl if corte is None or i >= corte else 0)
            v = None if rng.random() < 0.003 else round(max(0.0, base[k] * (1 if copia else rng.uniform(1 - ruido, 1 + ruido))), 1)
            if v is not None and rng.random() < 0.002:
                v = rng.choice([2500.0, -3.0, 400.0])                                 # para as faixas do QC
            h = (24 if rng.random() > 0.01 else 20) if r == INMET_A else None
            lin(est, r, P, d0 + timedelta(days=i), v, h)
            if r == INMET_A and rng.random() > 0.002:
                lin(est, r, P, d0 + timedelta(days=i), None if v is None else round(v + 0.1, 1), rng.choice([24, 24, 23, 22, 21]), jan)
            if ar:
                t = temp[i + 3] + rng.gauss(0, 0.4) + (9 if rng.random() < 0.003 else 0)
                for var, x in ((TX, t + 10), (TN, t)):
                    lin(est, r, var, d0 + timedelta(days=i), round(x, 1), h)
                    if r == INMET_A:
                        lin(est, r, var, d0 + timedelta(days=i), round(x + 0.2, 1), h, jan)
    redes = [INMET_C, ANA_C, ANA_T, GHCN_D, INMET_A]
    for i in range(16):
        r = redes[i % 5]
        nova(f'{"É" if i == 7 else "E"}{i:02d}', r, round(-20 + (i // 4) * 0.45 + rng.uniform(0, .1), 4),
             round(-46 + (i % 4) * 0.45 + rng.uniform(0, .1), 4), ar=r in (INMET_C, INMET_A))
    nova('D1', ANA_C, -19.9, -46.2, desl=1)                                           # deslocada inteira
    nova('D2', GHCN_D, -19.9, -44.4, desl=-1, corte=380, troca=380)                    # só depois da troca: as datas colidem
    nova('D3', ANA_C, -18.6, -46.2, desl=1, corte=380, troca=380)                     # idem, para o outro lado
    nova('C1', GHCN_D, cad[1]['latitude'] + 0.004, cad[1]['longitude'], copia=True)   # a até 1 km da E01
    d1 = [dict(l, **{'estação': 'C2', 'rede': GHCN_D, 'status_ana': None}) for l in di if l['estação'] == 'E05' and l['variável'] == P]
    di.extend(d1)                                                                     # cópia exata da E05 (INMET), sai nas duplicatas
    cad.append(dict(next(c for c in cad if c['estação'] == 'E05'), **{'estação': 'C2', 'rede': GHCN_D, 'trocas_de_metadado': []}))
    co.append({'estação': 'C2', 'rede': GHCN_D, 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
    for t in (di, jan):                                                               # AA: cópia da automática E04, com menos dias
        t.extend([dict(l, **{'estação': 'AA'}) for l in t if l['estação'] == 'E04' and l['data'] >= d0 + timedelta(days=60)])
    cad.append(dict(next(c for c in cad if c['estação'] == 'E04'), **{'estação': 'AA', 'trocas_de_metadado': []}))
    co.append({'estação': 'AA', 'rede': INMET_A, 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
    nova('01547112', ANA_T, -19.7, -45.1)
    nova('T9', ANA_T, -19.6, -45.6, operadora='Entidade_Teste')
    nova('F1', ANA_C, -18.0, -44.0, dentro=False, dist=80.0)
    nova('F2', INMET_C, -18.9, -44.6, dentro=False, dist=20.0, ar=True)
    nova('K1', ANA_C, -19.3, -44.8, quantos=200)                                      # não atinge o tamanho mínimo
    nova('G1', INMET_C, -19.5, -44.5, ar=True)                                        # guardada
    nova('G2', ANA_C, -19.505, -44.5, ruido=0.5)                                            # gêmea dela
    nova('V1', ANA_C, -18.7, -45.4, quantos=0)                                        # no cadastro, sem série
    cad.append(dict(cad[-1], **{'estação': 'V2', 'rede': ANA_T}))                       # série só com valores ausentes
    co.append({'estação': 'V2', 'rede': ANA_T, 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})
    di.extend({'estação': 'V2', 'rede': ANA_T, 'data': d0 + timedelta(days=i), 'variável': P, 'valor': None, 'status_ana': None,
               'horas_com_dado': None} for i in range(9))
    di.append({'estação': 'SEM', 'rede': ANA_C, 'data': d0, 'variável': P, 'valor': 1.0, 'status_ana': 1, 'horas_com_dado': None})
    guardada = 'G1'
    if repete:                                                                        # o mesmo código em duas redes
        troca = {'E06': 'E00', 'G2': 'E03'}
        for t in (cad, di, jan, co):
            for x in t:
                x['estação'] = troca.get(x['estação'], x['estação'])
        guardada = f'{INMET_C}|G1'
    vento = [{'estação': 'E00', 'rede': INMET_C, 'data': d0, 'velocidade_medida': 2.0, 'altura_m': 10.0}]
    di.sort(key=lambda l: (l['rede'].encode(), l['estação'].encode(), l['variável'].encode(), l['data']))     # como a leitura entrega
    return {'diario': di, 'cadastro': cad, 'fichas': TD.T.FICHAS, 'vento_medido': vento, 'janela_das_automáticas': jan,
            'coordenadas': co, 'guardada': {'guardados': [{'estações': [guardada]}]}}


def parte_a():
    def tem(s):
        e, falta = s['etapas'], []
        res = {t['resultado'] for t in e['deslocamento']['trechos']}
        datas = {}
        for l in e['deslocamento']['diario']:
            k = (l['rede'], l['estação'], l['variável'], l['data'])
            datas[k] = datas.get(k, 0) + 1
        for nome, ok in (('completo', s['estado'] == 'completo'), ('corrigido', 'corrigido' in res),
                         ('datas que colidem, sem valor (18-A)', e['deslocamento']['datas_repetidas'] and max(datas.values()) == 1),
                         ('duplicata', len(e['duplicatas']['séries_retiradas']) >= 1),
                         ('automática retirada', any(r['rede'] == INMET_A and r['variável'] == P
                                                     for r in e['duplicatas']['séries_retiradas'])),
                         ('gêmea', len(e['gêmeas_da_guardada']) == 1), ('teste', len(e['estações_de_teste']) == 2),
                         ('fora do tamanho', any(not t['entra_na_grade'] for t in e['tamanho_mínimo'])),
                         ('MH-1', any('MH-1' in a for a in s['avisos'])), ('marcas', len({m['teste'] for m in e['qc']}) >= 3),
                         ('erros', all(v['saída']['erros'] for v in e['validação']))):
            if not ok:
                falta.append(nome)
        return f'o caso não exerce: {falta}' if falta else None
    for i in range(3):
        confere(f'A{i + 1} rede sintética, semente {i}' + (', códigos repetidos entre redes' if i == 1 else ''),
                rede(SEMENTE + i, repete=i == 1), REGRAS, tem, ((1, 50), (1, 1), (3, 4)) if i == 0 else ((2, 7),))
    r = copy.deepcopy(REGRAS)
    r['concorrentes'][1].update({'candidatos': [{'variável': 'velocidade do vento a 2 m'}, {'variável': P}], 'método': 'ADW'})
    r['concorrentes'].append({'variável': 'umidade relativa do ar', 'nome': 'referência', 'método': 'ADW',
                              'candidatos': [{'variável': 'umidade relativa do ar'}]})   # variável sem nenhum dado
    r['deslocamento']['tabela'] = {ANA_C: -1, GHCN_D: {'deslocamento': 1, 'aviso': 'x'}}
    r['tamanho_mínimo']['dias_mínimos_no_ano'] = {365: 60, 366: 60}
    ent = rede(SEMENTE + 9, dias=420)
    confere('A4 dois candidatos, variável sem dado, tabela de deslocamento com ±1 e redes sem linha', ent, r,
            lambda s: None if s['estado'] == 'completo' and any('sem linha na tabela' in a for a in s['avisos']) else 'não exerce')
    # [23/12/2026] AI-1: a tabela da leitura tira da rede guardada o posto sem nenhum dia (V1), e não o que ficou com dia (E01)
    ent = rede(SEMENTE + 3, dias=420)
    ent['guardada'] = {'guardados': [{'estações': ['G1', 'V1', 'E01']}]}
    ent['postos_da_ANA_do_INMET'] = [{'rede': ANA_C, 'posto': c, 'convencional': 'E00', 'distância_km': 5.0,
                                      'faixa': 'de 1 a 10 km', 'dias_retirados_por_ano': {2003: 5}, 'dias_retirados': 5,
                                      'dias_que_ficam': n} for c, n in (('V1', 0), ('E01', 3))]
    confere('A5 AI-1: a mesma saída, com o posto guardado sem nenhum dia fora da rede guardada', ent, REGRAS,
            lambda s: None if s['estado'] == 'completo' and s['etapas'].get('guardadas_sem_dia_pela_AI-1') == [(ANA_C, 'V1')]
            else f'{s["estado"]} {s["etapas"].get("guardadas_sem_dia_pela_AI-1")}')


def parte_b():
    import teste_qc_d39_escala as E
    di, cad = E.gera(n_est=60, ano0=2003, anos=2, n_ar=14, semente=E.SEMENTE_DADOS + 40, picos=6)
    guard = [c['estação'] for c in cad if c['guardada']]
    pos = {(c['latitude'], c['longitude']) for c in cad if c['guardada']}
    assert guard and pos
    jan = [dict(l) for l in di if l['rede'] == INMET_A]
    ent = {'diario': di, 'cadastro': cad, 'fichas': [], 'vento_medido': [], 'janela_das_automáticas': jan,
           'coordenadas': [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0}
                           for c in cad], 'guardada': {'guardados': [{'estações': guard}]}}
    confere('B1 rede do teste de escala do QC, 60 estações, 2 anos', ent, REGRAS,
            lambda s: None if s['estado'] == 'completo' and len({m['teste'] for m in s['etapas']['qc']}) >= 6 else s['parada'] or 'não exerce',
            ((3, 9),))


def parte_p():
    base = rede(SEMENTE, dias=60)
    sem = {k: v for k, v in REGRAS.items() if k != 'estações_de_teste'}

    def com(**mais):
        e = {k: v for k, v in base.items() if mais.get(k, 0) != 'ausente'}
        e.update({k: v for k, v in mais.items() if v != 'ausente'})
        return e
    parou = lambda texto: lambda s: None if s['estado'] == 'parado' and texto in s['parada'] else s['parada']        # noqa: E731
    for i, g in enumerate(('ausente', None, {}, {'guardados': []}, {'guardados': [{'estações': []}]})):
        confere(f'P1.{i} rede guardada {g!r}', com(guardada=g), REGRAS, parou('rede guardada'))
    confere('P2 guardada sem linha no cadastro', com(guardada={'guardados': [{'estações': ['G1', 'NAO']}]}), REGRAS, parou('NAO'))
    confere('P3 sem a lista das estações de teste', base, sem, parou('estações de teste'))
    confere('P4 guardada que é de teste', com(guardada={'guardados': [{'estações': ['01547112']}]}), REGRAS, parou('teste'))
    confere('P5 estação sem coordenada conferida', com(coordenadas=base['coordenadas'][:-3]), REGRAS, parou('coordenada'))
    for i, j in enumerate(('ausente', None, [])):
        confere(f'P6.{i} automáticas sem a janela ({j!r})', com(**{'janela_das_automáticas': j}), REGRAS, parou('automáticas'))
    r = copy.deepcopy(REGRAS)
    r['duplicatas']['redes_de_cópia_na_precipitação'] = []
    r['duplicatas']['redes_do_INMET'], r['duplicatas']['redes_do_GHCN'] = [], []
    confere('P7 OD-2: par "A_DECIDIR"', rede(SEMENTE), r, parou('OD-2'))

    def ambigua():
        import encadeamento_volume_d39 as V
        e = rede(SEMENTE, repete=True, dias=40)
        e['guardada'] = {'guardados': [{'estações': ['E00']}]}
        for f, x in ((REF.fase1, e), (V.fase1, para_volume(e))):
            try:
                f(x, REGRAS)
                return 'não parou'
            except ValueError:
                pass
    tenta('P8 guardada com código repetido entre redes, sem a rede: ValueError nas duas', ambigua)
    sem_auto = com(diario=[l for l in base['diario'] if l['rede'] != INMET_A], **{'janela_das_automáticas': 'ausente'})
    r2 = copy.deepcopy(REGRAS)
    r2['tamanho_mínimo']['dias_mínimos_no_ano'] = {365: 20, 366: 20}
    confere('P9 sem automáticas no diário: não precisa da janela; séries curtas', sem_auto, r2,
            lambda s: None if s['estado'] == 'completo' else s['parada'])


def parte_d():
    """X (ANA) com o deslocamento da rede no 1º trecho e +1... à mão: 2 vizinhas de outra rede; a 1ª metade de X está lançada um dia
    antes (certo é +1) e a 2ª, certa (0): o último dia do 1º trecho, movido, cai na mesma data do primeiro do 2º."""
    import encadeamento_volume_d39 as V
    import teste_deslocamento_d39 as TDS

    def f():
        ini, meio, fim = date(2001, 1, 1), date(2003, 1, 1), date(2004, 12, 31)
        x = [dict(l, valor=TDS.padrao(l['data'] + UM) if l['data'] < meio else TDS.padrao(l['data']))
             for l in TDS.serie('X', ANA_C, ini, fim, TDS.padrao)]
        x[730 - 1]['valor'], x[730]['valor'] = 7.0, 9.0                                # 31/12/2002 (vai a 01/01/2003) e 01/01/2003
        di = x + TDS.serie('N1', INMET_C, ini, fim, TDS.padrao) + TDS.serie('N2', GHCN_D, ini, fim, TDS.padrao)
        di = [dict(l, status_ana=None, horas_com_dado=None) for l in di]
        cad = [TDS.cad('X', ANA_C, -10.0, trocas=[(meio, 'troca')]), TDS.cad('N1', INMET_C, -10.1), TDS.cad('N2', GHCN_D, -10.2)]
        o = V.deslocamento(K.compactar(di), cad, REGRAS)
        s = o['séries'][(ANA_C, 'X', P)]
        if len(s.dia) != len(x) - 1 or (np.diff(s.dia) <= 0).any() or s.dia[np.isnan(s.valor)].tolist() != [meio.toordinal()]:
            return f'01/01/2003 numa linha só, sem valor, e as outras datas como estavam: {len(s.dia)} linhas'
        if o['datas_repetidas'] != [{'estação': 'X', 'rede': ANA_C, 'datas_sem_valor': 1, 'leituras_retiradas': 2}] or \
                not any('18-A' in a and a.startswith(f'{ANA_C}:X') for a in o['avisos']):
            return f'{o["datas_repetidas"]} {o["avisos"]}'
        # a linha de 01/01/2003 sem valor não é leitura: fica a do dia movido (7,0), numa linha só, para o QC e para a validação
        cad = cad + [TDS.cad('Z', ANA_C, -10.3), TDS.cad('G', ANA_C, -13.0)]
        di = di + [dict(l, status_ana=None, horas_com_dado=None) for l in TDS.serie('Z', ANA_C, ini, fim, TDS.padrao)
                   + TDS.serie('G', ANA_C, ini, fim, TDS.padrao)]
        for l in di:
            if l['estação'] == 'X' and l['data'] == meio:
                l['valor'] = None
        cad = [dict(c, **{'altitude': 100.0, 'UF': 'MG', 'região': 'Sudeste', 'operadora': ''}) for c in cad]
        ent = {'diario': di, 'cadastro': cad, 'fichas': [], 'vento_medido': [], 'guardada': {'guardados': [{'estações': ['G']}]},
               'coordenadas': [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0}
                               for c in cad]}
        r = dict(REGRAS, concorrentes=REGRAS['concorrentes'][:2],
                 tamanho_mínimo=dict(REGRAS['tamanho_mínimo'], dias_mínimos_no_ano={365: 1, 366: 1}, ações_que_tiram_o_dia=[]))
        lido = {}
        qc, cv = V.QC.qc, V.CV.validacao_cruzada

        def ve(nome, f):
            def g(series, *a, **k):
                s = series[(ANA_C, 'X', P)]
                lido[nome] = [v for d, v in zip(s.dia.tolist(), s.valor.tolist()) if d == meio.toordinal()]
                return f(series, *a, **k)
            return g
        V.QC.qc, V.CV.validacao_cruzada = ve('qc', qc), ve('cv', cv)
        try:
            obt = V.fase1(para_volume(ent), r)
        finally:
            V.QC.qc, V.CV.validacao_cruzada = qc, cv
        if lido != {'qc': [7.0], 'cv': [7.0]}:
            return f'o que cada etapa leu em 01/01/2003: {lido}'
        return diferenca(REF.fase1(ent, r), em_linhas(obt))
    tenta('D1 duas leituras na mesma data depois do deslocamento: a data fica sem valor, com aviso e contagem (18-A)', f)

    def g():
        n = 0
        for ident in ('ds16', 'ds17', 'ds18', 'ds19', 'ds20', 'ds21', 'ds22', 'ds23', 'ds24', 'ds26', 'ds27', 'ds28'):
            casos = []

            class Grava:
                @staticmethod
                def deslocamento(di, ca, r, alvos=None):
                    casos.append((di, ca, r))
                    return DS.deslocamento(di, ca, r, alvos)
            getattr(TDS, ident)(Grava)
            for di, ca, r in casos:
                di = [dict(l, status_ana=None, horas_com_dado=None) for l in di]
                esp = DS.deslocamento(di, ca, r)
                for por, proc in ((50, 1), (1, 3)):
                    o = V.deslocamento(K.compactar(di), ca, r, proc, por)
                    o['diario'] = [l for k, s in o.pop('séries').items() for l in K.linhas_da_serie(k, s)]
                    for t in ('trechos', 'marcas', 'avisos', 'datas_repetidas', 'diario'):
                        x, y = (sorted(q[t], key=_ordem) if t == 'diario' else q[t] for q in (esp, o))
                        if x != y:
                            return f'{ident}, {t}: {len(y)} em vez de {len(x)}: {str(y)[:200]} x {str(x)[:200]}'
                    n += bool(o['datas_repetidas'])
        return None if n >= 10 else f'só {n} rodadas com data repetida'
    tenta('D2 os casos da 18-A à mão: a mesma saída do deslocamento_d39, em grupos e com mais processos', g)


def parte_l():
    import leitura_volume_d39 as LV
    import teste_leitura_d39 as T
    import teste_leitura_volume_d39 as TLV

    def f():
        import encadeamento_volume_d39 as V
        import leitura_d39 as L
        raiz, lista, inv = T.preparar()
        try:
            TLV.grande(raiz, lista, inv)
            rl = TLV.com_ghcnd(raiz, inv, **{'tolerância_da_troca_de_metadado': {'distância_km': 1.0, 'altitude_m': 10.0}})
            r = copy.deepcopy(REGRAS)
            r['tamanho_mínimo']['dias_mínimos_no_ano'] = {365: 3, 366: 3}
            r['concorrentes'][2]['método'], r['concorrentes'][3]['método'] = 'IDW', 'ADW'          # há estação sem altitude
            a, b = L.montar(lista, raiz, rl, regras=r), LV.ler(lista, raiz, rl, regras=r, arquivos_por_parte=3, processos=2)
            for x in (a, b):
                x['coordenadas'] = [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True,
                                     'distância_à_divisa_km': 0.0} for c in x['cadastro']]
                x['guardada'] = {'guardados': [{'estações': ['2000002']}]}
            esp, obt = REF.fase1(a, r), V.fase1(b, r, processos=2)
            n = [len(v['saída']['erros']) for v in esp['etapas'].get('validação', [])]
            print(f'        {len(a["diario"])} linhas lidas; {n} erros')
            return diferenca(esp, em_linhas(obt), 2) or (None if esp['estado'] == 'completo' and n[0] else f'não exerce: {esp["parada"]}')
        finally:
            shutil.rmtree(raiz)
    tenta('L1 da leitura por partes até a decisão, com os arquivos sintéticos do teste da leitura', f)


def parte_e():
    def f():
        import numpy as np
        import encadeamento_volume_d39 as V
        rng = np.random.default_rng(SEMENTE)
        n, dias = 160, 10 * 365
        cad, s = [], {}
        dia = np.arange(dias, dtype=np.int32) + date(2001, 1, 1).toordinal()
        base = np.where(rng.random(dias) < 0.4, rng.gamma(0.7, 12, dias), 0)
        for i in range(n):
            r = (ANA_C, ANA_C, ANA_C, INMET_C)[i % 4]
            cad.append({'estação': f'{i:05d}', 'rede': r, 'latitude': float(rng.uniform(-22, -17)), 'longitude': float(rng.uniform(-48, -43)),
                        'altitude': 300.0, 'UF': 'MG', 'região': 'Sudeste', 'trocas_de_metadado': [], 'operadora': ''})
            s[(r, f'{i:05d}', P)] = K.Serie(dia.copy(), (base * rng.uniform(0.8, 1.2, dias)).round(1),
                                            np.full(dias, 1 if r == ANA_C else K.AUSENTE, np.int16), np.full(dias, K.AUSENTE, np.int16))
        ent = {'séries': s, 'cadastro': cad, 'fichas': [], 'vento': {}, 'guardada': {'guardados': [{'estações': ['00003']}]},
               'coordenadas': [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0}
                               for c in cad]}
        r = dict(REGRAS, concorrentes=REGRAS['concorrentes'][:2], deslocamento=dict(REGRAS['deslocamento'], sorteios=20))
        t = time.time()
        o = V.fase1(ent, r, processos=os.cpu_count() or 1)
        dt, linhas = time.time() - t, n * dias
        pico = max(resource.getrusage(q).ru_maxrss for q in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)) / 1024
        print(f'        {linhas} linhas, {n} estações, em {dt:.0f} s ({1e6 * dt / linhas:.1f} microssegundos por linha, com 20 sorteios na '
              f'DS-1); maior processo: {pico:.0f} MB (com as partes anteriores do teste)')
        return None if o['estado'] == 'completo' and len(o['etapas']['validação'][0]['saída']['erros']) > 0.8 * linhas else o['parada'] or 'poucos erros'
    tenta('E1 escala', f)


# ------------------------------------------------------------------------------------------------ parte Q: o QC dividido por variável
def parte_q():
    """[25/12/2026] O QC com 1 processo (de uma vez) e com 4 (um grupo de variáveis em cada): as mesmas marcas, com as 6 variáveis,
    erros injetados em todas, séries sem a correção da data (17-A) e a quebra da homogeneidade."""
    import numpy as np
    import encadeamento_volume_d39 as V
    rng = np.random.default_rng(SEMENTE)
    dias = 14 * 365
    dia = np.arange(dias, dtype=np.int32) + date(2008, 1, 1).toordinal()
    ano = np.cos(2 * np.pi * np.arange(dias) / 365.25)
    onda = rng.normal(0, 1, dias)
    chove = np.where(rng.random(dias) < 0.4, rng.gamma(0.7, 12, dias), 0)
    base = {P: chove, V.QC.REF.TMAX: 27 + 4 * ano + onda, TN: 16 + 4 * ano + onda, V.QC.REF.UMIDADE: 70 - 5 * onda,
            V.VT: 2.5 + 0.4 * onda, V.QC.REF.RADIACAO: 18 + 4 * ano - onda}
    ruido = {P: 0, V.QC.REF.TMAX: .3, TN: .3, V.QC.REF.UMIDADE: 1, V.VT: .05, V.QC.REF.RADIACAO: .4}
    erro = {P: 150, V.QC.REF.TMAX: -9, TN: 14, V.QC.REF.UMIDADE: -25, V.VT: 3, V.QC.REF.RADIACAO: -9}
    cad, s = [], {}
    for i in range(18):
        r, e = (ANA_C, INMET_C, INMET_A)[i % 3], f'{i:05d}'
        cad.append({'estação': e, 'rede': r, 'latitude': -20 + 0.12 * (i // 4), 'longitude': -46 + 0.12 * (i % 4), 'altitude': 500.0, 'UF': 'MG',
                    'região': 'Sudeste', 'trocas_de_metadado': [], 'operadora': '', 'guardada': i == 3})
        for var, b in base.items():
            if r == ANA_C and var != P:
                continue
            v = b * rng.uniform(.85, 1.15, dias) if var == P else b + rng.normal(0, ruido[var], dias)
            v = np.where(rng.random(dias) < .001, v + erro[var], v)
            v[rng.integers(0, dias, 2)] = 900.0                                                       # fora da faixa física
            if i == 6:
                v[:dias // 2] = v[:dias // 2] * (0.6 if var == P else 0.85)                       # quebra
            if i == 7:
                v[300:330] = v[300]                                                               # linha reta
            v[rng.random(dias) < .0005] = np.nan
            nada = np.full(dias, K.AUSENTE, np.int16)
            s[(r, e, var)] = K.Serie(dia, v.round(1), np.where(rng.random(dias) < .0005, 2, 1).astype(np.int16) if r == ANA_C else nada, nada)
    k = (ANA_C, '00003', P)
    muda = {k: s[k]._replace(dia=(s[k].dia + 1).astype(np.int32))}

    def f():
        um, um_sem = V._controle_de_qualidade(s, muda, cad, REGRAS, 1)
        ref = list(V.QC.qc(s, cad, REGRAS).linhas())
        if list(um.linhas()) != ref:
            return 'com 1 processo, não é o QC de antes'
        testes = {(m['variável'], m['teste']) for m in ref}
        if {v for v, _t in testes} != set(base) or not {'faixa', 'consistência interna', 'linha reta', 'vizinhas', 'homogeneidade'} <= {t for _v, t in testes}:
            return f'o caso não exercita tudo: {sorted(testes)}'
        for n in (2, 4):
            var, var_sem = V._controle_de_qualidade(s, muda, cad, REGRAS, n)
            a, b = list(var.linhas()), ref
            if a == b:
                return 'a ordem devia mudar (o caso não prova que o trabalho foi dividido)'
            if _pela_ordem_dos_grupos(a) != _pela_ordem_dos_grupos(b):
                return f'{n} processos: {len(a)} marcas em vez de {len(b)}, ou outras'
            so = lambda ms: [m for m in ms.linhas() if m['variável'] == P]                                            # noqa: E731
            if so(var_sem) != so(um_sem) or not so(um_sem) or {m['estação'] for m in var_sem.linhas()} != {'00003'}:
                return f'{n} processos: as marcas sem a correção da data mudaram'
            tiram = set(REGRAS['tamanho_mínimo']['ações_que_tiram_o_dia'])
            x, y = V._dias_fora(um, tiram), V._dias_fora(var, tiram)
            if set(x) != set(y) or any(not np.array_equal(x[c], y[c]) for c in x):
                return f'{n} processos: os dias que saem mudaram'
        vazio, nada = V._controle_de_qualidade({}, {}, [], REGRAS, 4)
        if len(vazio) or nada is not None:
            return 'sem série nenhuma devia sair vazio'
        print(f'        {len(ref)} marcas, {len(testes)} pares variável × teste')
        return None
    tenta('Q1 QC por variável, 1 x 2 e 4 processos', f)


def main():
    pedidas = sys.argv[1:] or ['a', 'b', 'p', 'l', 'd', 'q', 'e']
    for x in pedidas:
        try:
            {'a': parte_a, 'b': parte_b, 'p': parte_p, 'l': parte_l, 'd': parte_d, 'q': parte_q, 'e': parte_e}[x]()
        except Exception as e:                                                        # noqa: BLE001
            diz(f'parte {x}', f'{type(e).__name__}: {e}')
    print(f'RESULTADO ({" ".join(pedidas)}): {"PASSOU" if not RUINS else f"NÃO PASSOU: {len(RUINS)} caso(s)"}')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
