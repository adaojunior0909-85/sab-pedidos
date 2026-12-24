"""Teste do concorrente com ajuste pela altitude (gradiente_d39.py, GR-1), escrito ANTES do código (regra 5). Dados
sintéticos; os erros são conferidos contra uma conta feita à parte com o limites_d39.interpolar.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_gradiente_d39.py"""
import copy
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as CP            # noqa: E402
import cv_volume_d39 as CV           # noqa: E402
import gradiente_d39 as GD           # noqa: E402
import grade_d39 as GR               # noqa: E402
import limites_d39 as LIM            # noqa: E402
import regras_producao_d39 as RG     # noqa: E402

P, TX, UR, VT = 'precipitação', 'temperatura máxima do ar', 'umidade relativa do ar', 'velocidade do vento a 2 m'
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


DIAS = [date(2001, 1, 1).toordinal() + k for k in range(0, 360, 6)]        # o ano todo, as quatro estações do ano
REG = ('Sul', 'Sudeste')
MES = [date.fromordinal(d).month for d in DIAS]


def estacao_do_ano(m):
    return {12: 'DJF', 1: 'DJF', 2: 'DJF', 3: 'MAM', 4: 'MAM', 5: 'MAM', 6: 'JJA', 7: 'JJA', 8: 'JJA'}.get(m, 'SON')


def verdade(regiao, m):
    base = -0.004 if regiao == 'Sul' else -0.008
    return base - (0.002 if estacao_do_ano(m) == 'JJA' else 0.0)


def rede(semente=1, n=40, var=TX, ruido=0.05, faltas=0.1):
    rng = np.random.default_rng(semente)
    cad, series, grupo, sitios = [], {}, {}, []
    for k in range(n):
        regiao = REG[k % 2]
        lat = float(rng.uniform(-30, -26) if regiao == 'Sul' else rng.uniform(-24, -20))
        lon = float(rng.uniform(-54, -46))
        alt = float(rng.uniform(0, 1500))
        st = f'E{k:02d}'
        cad.append({'estação': st, 'latitude': lat, 'longitude': lon, 'altitude': alt, 'região': regiao})
        val = []
        for d, m in zip(DIAS, MES):
            val.append(25 + 0.3 * lat + 0.1 * lon + verdade(regiao, m) * alt + 3 * math.sin(d / 9)
                       + float(rng.normal(0, ruido)))
        fica = rng.random(len(DIAS)) > faltas
        dd = np.array(DIAS)[fica]
        series[('R', st, var)] = serie(dd, np.array(val)[fica])
        grupo[st] = k % 5
    # um sítio com duas estações em blocos diferentes: GD-1 tira as duas do treino
    cad[1]['latitude'], cad[1]['longitude'] = cad[0]['latitude'] + 0.001, cad[0]['longitude']
    cad[1]['região'] = cad[0]['região']
    sitios = [['E00', 'E01']]
    return series, cad, {'grupo': grupo, 'sítios': sitios}


def beta_a_parte(series, cad, ests, var, estrato, regiao=None, estacao=None):
    """A regressão da GR-1 montada linha a linha (mínimos quadrados do numpy)."""
    linhas, y = [], []
    por_st = {c['estação']: c for c in cad}
    grupos = [s for s in ests if estrato == 'Brasil' or por_st[s]['região'] == regiao]
    for d, m in zip(DIAS, MES):
        if estrato == 'região × estação do ano' and estacao_do_ano(m) != estacao:
            continue
        com = []
        for st in grupos:
            s = series[('R', st, var)]
            i = np.flatnonzero(s.dia == d)
            if len(i):
                c = por_st[st]
                com.append((c['altitude'], c['latitude'], c['longitude'], float(s.valor[i[0]])))
        if com:
            a = np.array(com)
            a = a - a.mean(axis=0)
            linhas += a[:, :3].tolist()
            y += a[:, 3].tolist()
    return float(np.linalg.lstsq(np.array(linhas), np.array(y), rcond=None)[0][0])


def t_candidatos():
    rg = RG.regras()
    c = GD.candidatos(rg, TX)
    confere('três candidatos, na ordem da LC-1 (ii)', [x['estrato'] for x in c]
            == ['Brasil', 'região', 'região × estação do ano'], c)
    confere('todos com a variável', all(x['variável'] == TX for x in c))
    erro('a precipitação não tem este concorrente (GR-1)', lambda: GD.candidatos(rg, P), 'precipitação')


def t_coeficientes():
    rg = RG.regras()
    series, cad, dob = rede(ruido=0.5)
    ests = sorted(dob['grupo'])
    for estrato in ('Brasil', 'região', 'região × estação do ano'):
        co = GD.coeficientes_da_grade(series, cad, TX, {'variável': TX, 'estrato': estrato}, rg)
        chaves = {'Brasil': [('Brasil', None, None)], 'região': [('região', r, None) for r in REG],
                  'região × estação do ano': [('região × estação do ano', r, e) for r in REG
                                              for e in ('DJF', 'MAM', 'JJA', 'SON')]}[estrato]
        for tipo, r, e in chaves:
            esp = beta_a_parte(series, cad, ests, TX, tipo, r, e)
            chave = GD.chave_do_estrato(estrato, r, date(2001, {None: 1, 'DJF': 1, 'MAM': 4, 'JJA': 7, 'SON': 10}[e], 1))
            confere(f'{estrato} {r} {e}: o coeficiente da conta à parte', abs(co[chave] - esp) < 1e-10, (co.get(chave), esp))
    series, cad, dob = rede(ruido=0.01)
    co = GD.coeficientes_da_grade(series, cad, TX, {'variável': TX, 'estrato': 'região × estação do ano'}, rg)
    for r in REG:
        for m in (1, 7):
            chave = GD.chave_do_estrato('região × estação do ano', r, date(2001, m, 1))
            confere(f'recupera o gradiente simulado {r} mês {m}', abs(co[chave] - verdade(r, m)) < 2e-4,
                    (co[chave], verdade(r, m)))


def t_sem_solucao():
    rg = RG.regras()
    series, cad, dob = rede()
    for c in cad:
        if c['região'] == 'Sul':
            c['altitude'] = 500.0                       # altitude igual em toda a região: a regressão do estrato não tem solução
    co = GD.coeficientes_da_grade(series, cad, TX, {'variável': TX, 'estrato': 'região'}, rg)
    br = GD.coeficientes_da_grade(series, cad, TX, {'variável': TX, 'estrato': 'Brasil'}, rg)
    k = GD.chave_do_estrato('região', 'Sul', date(2001, 1, 1))
    confere('estrato sem solução usa o coeficiente do Brasil', abs(co[k] - br[('Brasil',)]) < 1e-12, (co[k], br))


def esperado_erros(series, cad, dob, var, estrato, i_st, rg, fora_blocos=True):
    """Os erros da estação, à parte: coeficiente do treino (sem o bloco e sem o sítio) e interpolar sem altitude."""
    por_st = {c['estação']: c for c in cad}
    h = dob['grupo'][i_st]
    sitio = {i_st}
    for s in dob['sítios']:
        if i_st in s:
            sitio |= set(s)
    treino = [s for s in sorted(dob['grupo']) if dob['grupo'][s] != h and s not in sitio]
    met = rg['interpolação']['método_da_referência'][var].replace(' com altitude', '')
    alvo = por_st[i_st]
    betas = {}
    s = series[('R', i_st, var)]
    out = {}
    for d, v in zip(s.dia.tolist(), s.valor.tolist()):
        m = date.fromordinal(d).month
        chave = (alvo['região'], estacao_do_ano(m))
        if chave not in betas:
            betas[chave] = beta_a_parte(series, cad, treino, var, estrato, alvo['região'], estacao_do_ano(m))
        b = betas[chave]
        vals = []
        for st in treino:
            x = series[('R', st, var)]
            j = np.flatnonzero(x.dia == d)
            if len(j):
                c = por_st[st]
                vals.append(dict(c, valor=float(x.valor[j[0]]) + b * (alvo['altitude'] - c['altitude'])))
        r = LIM.interpolar(vals, [{'ponto': i_st, 'latitude': alvo['latitude'], 'longitude': alvo['longitude'],
                                   'altitude': alvo['altitude']}], met, {'variável': var}, rg)[0]['valor']
        if r is None:
            continue
        if var == UR:
            r = min(max(r, 0.0), 100.0)
        if var == VT:
            r = max(r, 0.0)
        out[d] = r - v
    return out


def t_validacao():
    rg = RG.regras()
    for var in (TX, UR):
        series, cad, dob = rede(ruido=0.5, var=var)
        for estrato in ('Brasil', 'região × estação do ano'):
            cand = {'variável': var, 'estrato': estrato}
            r = GD.validacao_cruzada(series, cad, dob, var, 'gradiente', [cand], rg)
            pior = 0.0
            for st in ('E00', 'E01', 'E07', 'E12'):
                esp = esperado_erros(series, cad, dob, var, estrato, st, rg)
                dias, es = r['erros'].por_estacao[st]
                if sorted(esp) != dias.tolist():
                    pior = 1e9
                else:
                    pior = max(pior, max(abs(esp[d] - e) for d, e in zip(dias.tolist(), es.tolist())))
            confere(f'{var} {estrato}: erros iguais à conta à parte (com sítio e bloco fora)', pior < 1e-9, pior)
    series, cad, dob = rede(ruido=0.3)
    r = GD.validacao_cruzada(series, cad, dob, TX, 'gradiente', GD.candidatos(rg, TX), rg)
    confere('com três candidatos, escolhe por dentro e devolve o da grade', len(r['escolhas']) == 5
            and r['candidato_da_grade'] == 2, (r['escolhas'], r['candidato_da_grade']))
    c2 = copy.deepcopy(cad)
    del c2[3]['região']
    erro('estação sem região é erro', lambda: GD.validacao_cruzada(series, c2, dob, TX, 'gradiente', GD.candidatos(rg, TX), rg),
         'região')


def t_cv_sem_mudar():
    rg = RG.regras()
    series, cad, dob = rede(ruido=0.5)
    a = CV.validacao_cruzada(series, cad, dob, TX, 'IDW', 'IDW com altitude', [{'variável': TX}], rg)
    b = CV.validacao_cruzada(series, cad, dob, TX, 'IDW', 'IDW com altitude', [{'variável': TX}], rg, ajuste=None)
    confere('sem ajuste, a cv_volume como antes', list(a['erros'].linhas()) == list(b['erros'].linhas()))


def t_grade():
    rg = copy.deepcopy(RG.regras())
    rg['pixel'] = dict(rg['pixel'], colunas=4, linhas=3, origem_oeste=-50.0, origem_norte=-23.0)
    series, cad, dob = rede(ruido=0.5)
    cand = {'variável': TX, 'estrato': 'região × estação do ano'}
    co = GD.coeficientes_da_grade(series, cad, TX, cand, rg)
    outras = {}
    for var in (P, 'temperatura mínima do ar', UR, VT, 'radiação solar'):
        for (r, st, _v), s in series.items():
            outras[(r, st, var)] = serie(s.dia, np.full(len(s.dia), {P: 1.0, UR: 70.0, VT: 2.0, 'temperatura mínima do ar': -40.0}.get(var, 15.0)))
    tudo = {**series, **outras}
    alt = np.arange(12, dtype=float).reshape(3, 4) * 50 + 200
    masc = np.ones((3, 4), bool)
    reg = np.array([['Sul'] * 4, ['Sudeste'] * 4, ['Sul'] * 4])
    met = {v: {'método': 'IDW', 'candidato': {'variável': v}} for v in GR.CURTOS}
    met[TX] = {'método': 'gradiente', 'candidato': cand}
    s = GR.grade_do_mes(2001, 7, tudo, cad, met, alt, masc, rg, coeficientes={TX: co}, regiao_pixel=reg)
    p = rg['pixel']
    pior = 0.0
    for j, dia in enumerate(s['dias'].tolist()):
        if dia not in DIAS:
            continue
        for lin in range(3):
            for col in range(4):
                la = p['origem_norte'] - (lin + 0.5) * p['passo']
                lo = p['origem_oeste'] + (col + 0.5) * p['passo']
                b = co[GD.chave_do_estrato(cand['estrato'], str(reg[lin, col]), date.fromordinal(dia))]
                vals = []
                for c in cad:
                    x = series[('R', c['estação'], TX)]
                    i = np.flatnonzero(x.dia == dia)
                    if len(i):
                        vals.append(dict(c, valor=float(x.valor[i[0]]) + b * (alt[lin, col] - c['altitude'])))
                e = LIM.interpolar(vals, [{'ponto': 'x', 'latitude': la, 'longitude': lo, 'altitude': alt[lin, col]}], 'IDW',
                                   {'variável': TX}, rg)[0]['valor']
                pior = max(pior, abs(e - float(s['bandas']['tasmax'][j, lin, col])))
    confere('grade com o ajuste pela altitude igual à conta à parte', pior < 1e-4, pior)
    erro('grade com gradiente sem a região dos pixels é erro',
         lambda: GR.grade_do_mes(2001, 7, tudo, cad, met, alt, masc, rg, coeficientes={TX: co}), 'regiao_pixel')


for t in (t_candidatos, t_coeficientes, t_sem_solucao, t_validacao, t_cv_sem_mudar, t_grade):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
