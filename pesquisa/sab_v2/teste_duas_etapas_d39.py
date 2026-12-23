"""Teste da precipitação em duas etapas (duas_etapas_d39.py, PO-1), escrito ANTES do código (regra 5). Dados sintéticos; os erros
são conferidos contra uma conta feita à parte com o limites_d39.interpolar.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_duas_etapas_d39.py"""
import copy
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as CP            # noqa: E402
import cv_volume_d39 as CV           # noqa: E402
import duas_etapas_d39 as DE         # noqa: E402
import grade_d39 as GR               # noqa: E402
import limites_d39 as LIM            # noqa: E402
import regras_producao_d39 as RG     # noqa: E402

P = 'precipitação'
OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:400])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    except Exception as e:  # noqa: BLE001
        confere(nome, False, repr(e))
        return
    confere(nome, False, 'sem erro')


def serie(dias, val):
    n = len(dias)
    return CP.Serie(np.array(dias, np.int32), np.array(val, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


DIAS = [date(2001, 7, 1).toordinal() + k for k in range(31)]


def rede(semente=2, n=30, faltas=0.2):
    rng = np.random.default_rng(semente)
    cad, series, grupo = [], {}, {}
    for k in range(n):
        st = f'E{k:02d}'
        cad.append({'estação': st, 'latitude': float(rng.uniform(-27, -24)), 'longitude': float(rng.uniform(-53, -50)),
                    'altitude': 500.0, 'região': 'Sul'})
        chove = rng.random(31) < 0.45
        val = np.where(chove, np.round(rng.gamma(0.8, 10, 31), 1), 0.0)
        val[rng.random(31) < 0.05] = 0.5                   # 0,5 mm não passa de 0,5
        fica = rng.random(31) > faltas
        series[('R', st, P)] = serie(np.array(DIAS)[fica], val[fica])
        grupo[st] = k % 5
    cad[2]['latitude'], cad[2]['longitude'] = cad[0]['latitude'], cad[0]['longitude']       # mesmo lugar (ZD-1 no sítio)
    return series, cad, {'grupo': grupo, 'sítios': [['E00', 'E02']]}


def por_dia(series, cad, ests, d):
    por_st = {c['estação']: c for c in cad}
    out = []
    for st in ests:
        s = series[('R', st, P)]
        i = np.flatnonzero(s.dia == d)
        if len(i):
            out.append(dict(por_st[st], valor=float(s.valor[i[0]])))
    return out


def previsto(vals, ponto, limiar, rg):
    """PO-1 à parte: probabilidade = interpolar de 0 e 1; quantidade = interpolar só das que passaram de 0,5 mm."""
    if not vals:
        return None
    ind = [dict(v, valor=1.0 if v['valor'] > 0.5 else 0.0) for v in vals]
    p = LIM.interpolar(ind, [ponto], 'ADW', {'variável': P}, rg)[0]['valor']
    if p < limiar - 1e-12:
        return 0.0
    molhadas = [v for v in vals if v['valor'] > 0.5]
    return LIM.interpolar(molhadas, [ponto], 'ADW', {'variável': P}, rg)[0]['valor']


def erros_a_parte(series, cad, dob, st, limiar, rg):
    h = dob['grupo'][st]
    sitio = {st}
    for s in dob['sítios']:
        if st in s:
            sitio |= set(s)
    treino = [s for s in sorted(dob['grupo']) if dob['grupo'][s] != h and s not in sitio]
    c = next(x for x in cad if x['estação'] == st)
    ponto = {'ponto': st, 'latitude': c['latitude'], 'longitude': c['longitude'], 'altitude': c['altitude']}
    s = series[('R', st, P)]
    out = {}
    for d, v in zip(s.dia.tolist(), s.valor.tolist()):
        r = previsto(por_dia(series, cad, treino, d), ponto, limiar, rg)
        if r is not None:
            out[d] = r - v
    return out


def t_candidatos():
    rg = RG.regras()
    c = DE.candidatos(rg, P)
    confere('três limiares na ordem da LC-1 (iv)', [x['limiar'] for x in c] == [0.4, 0.5, 0.6], c)
    erro('só a precipitação (PO-1)', lambda: DE.candidatos(rg, 'temperatura máxima do ar'), 'precipitação')


def t_validacao():
    rg = RG.regras()
    series, cad, dob = rede()
    for limiar in (0.4, 0.5, 0.6):
        r = DE.validacao_cruzada(series, cad, dob, P, 'duas etapas', [{'variável': P, 'limiar': limiar}], rg)
        pior, quantos = 0.0, 0
        for st in sorted(dob['grupo']):
            esp = erros_a_parte(series, cad, dob, st, limiar, rg)
            dias, es = r['erros'].por_estacao.get(st, (np.zeros(0, int), np.zeros(0)))
            if sorted(esp) != dias.tolist():
                pior = 1e9
                continue
            quantos += len(dias)
            pior = max([pior] + [abs(esp[d] - e) for d, e in zip(dias.tolist(), es.tolist())])
        confere(f'limiar {limiar}: erros iguais à conta à parte em {quantos} dias', pior < 1e-9, pior)
    r = DE.validacao_cruzada(series, cad, dob, P, 'duas etapas', DE.candidatos(rg, P), rg)
    confere('com três limiares, escolhe por dentro', len(r['escolhas']) == 5 and r['candidato_da_grade'] in (0, 1, 2),
            r['escolhas'])
    # a probabilidade exatamente no limiar chove
    cad2 = [{'estação': s, 'latitude': -25.0, 'longitude': -51.0 + 0.1 * k, 'altitude': 0.0, 'região': 'Sul'}
            for k, s in enumerate(['A', 'B'])]
    cad2.append({'estação': 'C', 'latitude': -25.0, 'longitude': -50.95, 'altitude': 0.0, 'região': 'Sul'})
    ser2 = {('R', 'A', P): serie(DIAS[:1], [10.0]), ('R', 'B', P): serie(DIAS[:1], [0.0]), ('R', 'C', P): serie(DIAS[:1], [3.0])}
    r = DE.validacao_cruzada(ser2, cad2, {'grupo': {'A': 0, 'B': 0, 'C': 1}}, P, 'duas etapas',
                             [{'variável': P, 'limiar': 0.5}], rg)
    confere('probabilidade igual ao limiar conta como precipitação', abs(r['erros'].por_estacao['C'][1][0] - 7.0) < 1e-9,
            r['erros'].por_estacao['C'][1])


def t_cv_sem_mudar():
    rg = RG.regras()
    series, cad, dob = rede()
    a = CV.validacao_cruzada(series, cad, dob, P, 'ADW', 'ADW', [{'variável': P}], rg)
    b = CV.validacao_cruzada(series, cad, dob, P, 'ADW', 'ADW', [{'variável': P}], rg, classe=None)
    confere('sem classe nova, a cv_volume como antes', list(a['erros'].linhas()) == list(b['erros'].linhas()))


def t_grade():
    rg = copy.deepcopy(RG.regras())
    rg['pixel'] = dict(rg['pixel'], colunas=5, linhas=4, origem_oeste=-52.0, origem_norte=-25.0)
    series, cad, _dob = rede()
    tudo = dict(series)
    for var in ('temperatura máxima do ar', 'temperatura mínima do ar', 'umidade relativa do ar',
                'velocidade do vento a 2 m', 'radiação solar'):
        for (r, st, _v), s in series.items():
            tudo[(r, st, var)] = serie(s.dia, np.full(len(s.dia), 10.0))
    alt = np.full((4, 5), 500.0)
    masc = np.ones((4, 5), bool)
    met = {v: {'método': 'ADW', 'candidato': {'variável': v}} for v in GR.CURTOS}
    met[P] = {'método': 'duas etapas', 'candidato': {'variável': P, 'limiar': 0.5}}
    s = GR.grade_do_mes(2001, 7, tudo, cad, met, alt, masc, rg)
    p = rg['pixel']
    pior, zeros = 0.0, 0
    for j, d in enumerate(DIAS):
        vals = por_dia(series, cad, sorted(c['estação'] for c in cad), d)
        for lin in range(4):
            for col in range(5):
                ponto = {'ponto': 'x', 'latitude': p['origem_norte'] - (lin + 0.5) * p['passo'],
                         'longitude': p['origem_oeste'] + (col + 0.5) * p['passo'], 'altitude': 500.0}
                e = previsto(vals, ponto, 0.5, rg)
                g = float(s['bandas']['pr'][j, lin, col])
                zeros += g == 0
                pior = max(pior, abs(e - g))
    confere('grade em duas etapas igual à conta à parte', pior < 1e-4, pior)
    confere('há pixels sem precipitação', zeros > 0)


for t in (t_candidatos, t_validacao, t_cv_sem_mudar, t_grade):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
