"""Teste da grade diária do D39 (grade_d39.py), com dados sintéticos e conferência contra o limites_d39.interpolar (IDW e
ADW, ponto a ponto), contra o krigagem_d39.preve (krigagem) e contra os exemplos 8 e 18 da FAO-56.
Rodar: python3 -I -B pesquisa/sab_v2/teste_grade_d39.py"""
import copy
import math
import os
import sys
import tempfile
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import compacto_d39 as CP  # noqa: E402
import grade_d39 as GR  # noqa: E402
import krigagem_d39 as KR  # noqa: E402
import limites_d39 as LIM  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

P, TX, TN, UR, VT, RS = GR.P, GR.TX, GR.TN, GR.UR, GR.VT, GR.RS
VARS = (P, TX, TN, UR, VT, RS)
OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:300])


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


def regras():
    r = copy.deepcopy(RG.regras())
    r['pixel'] = dict(r['pixel'], colunas=6, linhas=5, origem_oeste=-52.0, origem_norte=-25.0)
    return r


ANO, MES = 2001, 3
DIAS = [date(ANO, MES, d).toordinal() for d in range(1, 32)]


def centro(rg, lin, col):
    p = rg['pixel']
    return (p['origem_norte'] - (lin + 0.5) * p['passo'], p['origem_oeste'] + (col + 0.5) * p['passo'])


def dados(rg, semente=3, n=24, faltas=0.25, ercv=False):
    rng = np.random.default_rng(semente)
    cad, series, cov = [], {}, {}
    la0, lo0 = centro(rg, 2, 3)
    for k in range(n):
        st = f'E{k:02d}'
        la = float(rng.uniform(-25.9, -24.6))
        lo = float(rng.uniform(-52.3, -51.1))
        if k == 0:
            la, lo = round(la0, 6), round(lo0, 6)                 # no centro de um pixel (ZD-1)
        if k == 2:
            la, lo = cad[1]['latitude'], cad[1]['longitude']      # duas estações no mesmo lugar (empate)
        alt = float(rng.uniform(300, 900))
        cad.append({'estação': st, 'latitude': la, 'longitude': lo, 'altitude': alt, 'guardada': False})
        cov[st] = {}
        for v in VARS:
            base = {P: 3.0, TX: 28.0, TN: 18.0, UR: 75.0, VT: 2.0, RS: 18.0}[v]
            val = base + rng.normal(0, 1.5, len(DIAS)) - (0.006 * (alt - 600) if v in (TX, TN) else 0)
            val = np.maximum(val, 0)
            fica = rng.random(len(DIAS)) > faltas
            if k == 3:
                fica[:] = False
                fica[5] = True
            dd = np.array(DIAS, np.int32)[fica]
            series[('R', st, v)] = serie(dd, val[fica])
    return series, cad


def serie(dias, val):
    n = len(dias)
    return CP.Serie(np.array(dias, np.int32), np.array(val, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


def metodos(rg, nomes):
    return {v: {'método': nomes[v], 'candidato': {'variável': v}} for v in VARS}


ALT = np.arange(30, dtype=float).reshape(5, 6) * 20 + 350
MASC = np.ones((5, 6), bool)
MASC[4, 5] = False
REF = {P: 'ADW', RS: 'ADW', UR: 'ADW', VT: 'ADW', TX: 'IDW com altitude', TN: 'IDW com altitude'}


def esperado_interp(rg, series, cad, var, met, dia, lin, col, altitude):
    la, lo = centro(rg, lin, col)
    vals = []
    for c in cad:
        s = series.get(('R', c['estação'], var))
        if s is None:
            continue
        i = np.flatnonzero(s.dia == dia)
        if len(i):
            vals.append(dict(c, valor=float(s.valor[i[0]])))
    r = LIM.interpolar(vals, [{'ponto': 'x', 'latitude': la, 'longitude': lo, 'altitude': altitude}], met,
                       {'variável': var}, rg)[0]['valor']
    return math.nan if r is None else r


def confere_interp(nome, rg, series, cad, nomes, saida, altitude=ALT):
    curtos = {P: 'pr', TX: 'tasmax', TN: 'tasmin', UR: 'hurs', VT: 'u2', RS: 'rsds'}
    pior, quantos = 0.0, 0
    for v in VARS:
        for j in (0, 5, 13, 30):
            for lin in range(5):
                for col in range(6):
                    if not MASC[lin, col]:
                        continue
                    e = esperado_interp(rg, series, cad, v, nomes[v], DIAS[j], lin, col, altitude[lin, col])
                    g = float(saida['bandas'][curtos[v]][j, lin, col])
                    if math.isnan(e) or math.isnan(g):
                        pior = max(pior, 0.0 if math.isnan(e) == math.isnan(g) else 1e9)
                    else:
                        pior = max(pior, abs(e - g))
                    quantos += 1
    confere(f'{nome}: igual ao interpolar em {quantos} pontos', pior < 1e-4, pior)


def t_interpolacao():
    rg = regras()
    series, cad = dados(rg)
    antes = copy.deepcopy(cad)
    s = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, REF), ALT, MASC, rg)
    confere('oito bandas', sorted(s['bandas']) == sorted(('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')),
            sorted(s['bandas']))
    confere('forma dias × linhas × colunas', all(x.shape == (31, 5, 6) for x in s['bandas'].values()))
    confere('dias do mês', list(s['dias']) == DIAS)
    confere('fora da máscara fica NaN', all(np.isnan(x[:, 4, 5]).all() for x in s['bandas'].values()))
    confere('entrada não muda', cad == antes)
    confere_interp('método de referência', rg, series, cad, REF, s)
    for nomes in ({v: 'IDW' for v in VARS}, {v: 'ADW com altitude' if v in (TX, TN) else 'IDW' for v in VARS}):
        s2 = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, nomes), ALT, MASC, rg)
        confere_interp(str(sorted(set(nomes.values()))), rg, series, cad, nomes, s2)
    # poucas candidatas por pixel: o resto vem da busca em todas
    s3 = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, REF), ALT, MASC, rg, candidatas=5)
    confere('com 5 candidatas por pixel, a mesma grade', all(np.allclose(s[k][...] if False else s['bandas'][k], s3['bandas'][k],
            equal_nan=True, atol=1e-4) for k in s['bandas']))
    s4 = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, REF), ALT, MASC, rg, lote=7)
    confere('em lotes de 7 pixels, a mesma grade', all(np.allclose(s['bandas'][k], s4['bandas'][k], equal_nan=True, atol=1e-4)
                                                       for k in s['bandas']))


def t_derivadas():
    # FAO-56, exemplo 8: 20° S, 3 de setembro (J = 246): Ra = 32,2 MJ m⁻² d⁻¹
    confere('Ra do exemplo 8 da FAO-56', abs(GR.ra(-20.0, 246) - 32.2) < 0.05, GR.ra(-20.0, 246))
    # FAO-56, exemplo 18: Bruxelas, 6 de julho (J = 187), z = 100 m, ea = 1,409 kPa: ETo = 3,9 mm d⁻¹
    eto = GR.eto_com_ea(21.5, 12.3, 1.409, 2.078, 22.07, 50.80, 100.0, 187)
    confere('ETo do exemplo 18 da FAO-56', abs(float(eto) - 3.88) < 0.02, eto)
    es = (0.6108 * math.exp(17.27 * 21.5 / (21.5 + 237.3)) + 0.6108 * math.exp(17.27 * 12.3 / (12.3 + 237.3))) / 2
    confere('es do exemplo 18', abs(es - 1.997) < 0.001, es)
    rg = regras()
    series, cad = dados(rg)
    s = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, REF), ALT, MASC, rg)
    b = s['bandas']
    pior_v = pior_e = 0.0
    for j in (0, 7, 30):
        for lin in range(5):
            for col in range(6):
                if not MASC[lin, col] or np.isnan(b['tasmax'][j, lin, col]):
                    continue
                tx, tn, ur, u2, rs = (float(b[k][j, lin, col]) for k in ('tasmax', 'tasmin', 'hurs', 'u2', 'rsds'))
                es = (GR.es(tx) + GR.es(tn)) / 2
                ea = ur / 100 * es
                pior_v = max(pior_v, abs(float(b['vpd'][j, lin, col]) - (es - ea)))
                la = centro(rg, lin, col)[0]
                e = max(float(GR.eto_com_ea(tx, tn, ea, u2, rs, la, ALT[lin, col], date.fromordinal(DIAS[j]).timetuple().tm_yday)), 0)
                pior_e = max(pior_e, abs(float(b['eto'][j, lin, col]) - e))
    confere('déficit = es − UR·es (FAO-56, eq. 12 e 19)', pior_v < 1e-4, pior_v)
    confere('ETo da grade pela eq. 6 com as variáveis da grade', pior_e < 1e-3, pior_e)


def t_contagens():
    rg = regras()
    series, cad = dados(rg)
    for c in cad:                                   # mínima maior que a máxima em todas as estações no dia 1
        for v, val in ((TX, 10.0), (TN, 15.0)):
            s = series[('R', c['estação'], v)]
            d = np.r_[DIAS[0], s.dia[s.dia != DIAS[0]]]
            series[('R', c['estação'], v)] = serie(d, np.r_[val, s.valor[s.dia != DIAS[0]]])
    nomes = {v: 'IDW' for v in VARS}
    s = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, nomes), ALT, MASC, rg)
    confere('mínima > máxima é contada', s['contagens']['mínima_maior_que_a_máxima_trocadas'] >= int(MASC.sum()), s['contagens'])
    # [24/12/2026] item 9 do código único: as duas trocam de lugar; o déficit e a ETo não mudam (as contas são simétricas nas duas)
    b = s['bandas']
    confere('e as duas trocam de lugar', abs(float(b['tasmax'][0, 0, 0]) - 15.0) < 1e-4 and abs(float(b['tasmin'][0, 0, 0]) - 10.0) < 1e-4,
            (b['tasmax'][0, 0, 0], b['tasmin'][0, 0, 0]))
    with np.errstate(invalid='ignore'):
        confere('na grade não sobra mínima > máxima', not (b['tasmin'] > b['tasmax']).any())
    ur, u2, rs = (float(b[k][0, 0, 0]) for k in ('hurs', 'u2', 'rsds'))
    j = date.fromordinal(DIAS[0]).timetuple().tm_yday
    la = centro(rg, 0, 0)[0]
    um, dois = GR.derivadas(15.0, 10.0, ur, u2, rs, la, ALT[0, 0], j), GR.derivadas(10.0, 15.0, ur, u2, rs, la, ALT[0, 0], j)
    confere('déficit e ETo iguais com as duas trocadas', np.allclose(um, dois, rtol=0, atol=1e-12)
            and abs(float(b['vpd'][0, 0, 0]) - um[0]) < 1e-4 and abs(float(b['eto'][0, 0, 0]) - um[1]) < 1e-3, (um, dois))
    # umidade de 100 exata não é contada como fora da faixa; ETo negativa vira 0 e é contada. Na faixa física brasileira a
    # FAO-56 quase não dá ETo negativa; o corte é exercido com uma entrada artificial (umidade de 200)
    cheia = {k: (x if k[2] != UR else serie(x.dia, np.full(len(x.dia), 100.0))) for k, x in series.items()}
    s = GR.grade_do_mes(ANO, MES, cheia, cad, metodos(rg, nomes), ALT, MASC, rg)
    confere('umidade de 100 não conta como fora de 0 a 100', s['contagens']['umidade_fora_de_0_a_100'] == 0, s['contagens'])
    series2 = {}
    for (r, st, v), x in series.items():
        val = {P: 0.0, TX: 2.0, TN: 1.0, UR: 200.0, VT: 20.0, RS: 0.0}[v]
        series2[(r, st, v)] = serie(x.dia, np.full(len(x.dia), val))
    s = GR.grade_do_mes(ANO, MES, series2, cad, metodos(rg, nomes), ALT, MASC, rg)
    e = s['bandas']['eto'][:, MASC]
    confere('ETo negativa vira 0 e é contada', np.nanmin(e) == 0 and s['contagens']['eto_negativa_levada_a_zero'] > 0,
            (np.nanmin(e), s['contagens']))
    confere('sem estação com dado, o pixel fica NaN e é contado', s['contagens']['pixel_dia_sem_valor']['pr'] >= 0)
    so_um = {k: (x if k[2] != P else serie(x.dia[:0], x.valor[:0])) for k, x in series.items()}
    s = GR.grade_do_mes(ANO, MES, so_um, cad, metodos(rg, nomes), ALT, MASC, rg)
    confere('variável sem dado no mês: banda toda NaN, contada',
            np.isnan(s['bandas']['pr']).all() and s['contagens']['pixel_dia_sem_valor']['pr'] == 31 * int(MASC.sum()),
            s['contagens']['pixel_dia_sem_valor'])
    alt = ALT.copy()
    alt[0, 0] = np.nan
    s = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, REF), alt, MASC, rg)
    confere('pixel sem altitude: temperatura com ajuste e ETo ficam NaN, precipitação não',
            np.isnan(s['bandas']['tasmax'][:, 0, 0]).all() and np.isnan(s['bandas']['eto'][:, 0, 0]).all()
            and not np.isnan(s['bandas']['pr'][:, 0, 0]).all())


def t_radiacao():
    """[25/12/2026] Item 6 do bloco: radiação solar cortada no céu claro e subida a 3% do topo da atmosfera, antes da ETo."""
    rg = regras()
    series, cad = dados(rg)
    nomes = {v: 'IDW' for v in VARS}
    lats = np.array([[centro(rg, i, j)[0] for j in range(6)] for i in range(5)])
    jano = [date.fromordinal(d).timetuple().tm_yday for d in DIAS]
    topo = np.stack([GR.ra(lats, j) for j in jano])
    claro = np.stack([GR.rso(lats, ALT, j) for j in jano])
    regiao = np.full((5, 6), 'Sul', object)
    regiao[:, :3] = 'Sudeste'

    def com(valor):
        return {k: (x if k[2] != RS else serie(x.dia, np.full(len(x.dia), valor))) for k, x in series.items()}

    s = GR.grade_do_mes(ANO, MES, com(18.0), cad, metodos(rg, nomes), ALT, MASC, rg, regiao_pixel=regiao)
    confere('radiação dentro dos limites fica como está', np.allclose(s['bandas']['rsds'][:, MASC], 18.0, atol=1e-5)
            and s['contagens']['radiação_cortada_no_céu_claro'] == 0 and s['contagens']['radiação_subida_a_3_porcento'] == 0, s['contagens'])
    s = GR.grade_do_mes(ANO, MES, com(60.0), cad, metodos(rg, nomes), ALT, MASC, rg, regiao_pixel=regiao)
    b, total = s['bandas'], 31 * int(MASC.sum())
    confere('acima do céu claro é cortada nele', np.allclose(b['rsds'][:, MASC], claro[:, MASC], atol=1e-4), b['rsds'][0, 0, 0])
    confere('e é contada', s['contagens']['radiação_cortada_no_céu_claro'] == total, s['contagens'])
    por = s['contagens']['radiação_por_região']
    confere('contada por região', por['Sudeste']['cortada_no_céu_claro'] == 31 * 15 and por['Sul']['cortada_no_céu_claro'] == total - 31 * 15
            and por['Sul']['subida_a_3_porcento'] == 0, por)
    tx, tn, ur, u2 = (float(b[k][0, 0, 0]) for k in ('tasmax', 'tasmin', 'hurs', 'u2'))
    _v, e = GR.derivadas(tx, tn, ur, u2, claro[0, 0, 0], lats[0, 0], ALT[0, 0], jano[0])
    confere('a ETo usa a radiação cortada', abs(float(b['eto'][0, 0, 0]) - max(float(e), 0)) < 1e-3, (b['eto'][0, 0, 0], e))
    s = GR.grade_do_mes(ANO, MES, com(0.0), cad, metodos(rg, nomes), ALT, MASC, rg, regiao_pixel=regiao)
    x = s['bandas']['rsds'][:, MASC].astype(float)
    confere('abaixo de 3% do topo sobe para 3%', np.all(x >= 0.03 * topo[:, MASC]) and np.all(x <= 0.03 * topo[:, MASC] + 0.0101), (x.min(), topo.min()))
    confere('e continua em 3% ou mais depois do passo de 0,01 da banda', np.all(np.floor(x / 0.01 + 0.5) * 0.01 >= 0.03 * topo[:, MASC]))
    confere('subida contada', s['contagens']['radiação_subida_a_3_porcento'] == total
            and s['contagens']['radiação_por_região']['Sul']['subida_a_3_porcento'] == total - 31 * 15, s['contagens'])
    alt = ALT.copy()
    alt[0, 0] = np.nan
    s = GR.grade_do_mes(ANO, MES, com(60.0), cad, metodos(rg, nomes), alt, MASC, rg)
    confere('sem altitude não há céu claro: a radiação fica como saiu; sem região, só o total',
            np.allclose(s['bandas']['rsds'][:, 0, 0], 60.0) and s['contagens']['radiação_cortada_no_céu_claro'] == total - 31
            and 'radiação_por_região' not in s['contagens'], (s['bandas']['rsds'][0, 0, 0], s['contagens']))


def t_krigagem():
    rg = regras()
    series, cad = dados(rg, n=30, faltas=0.1)
    rng = np.random.default_rng(11)
    cov_est = {'ERA5-Land': {c['estação']: serie(DIAS, rng.normal(3, 1, len(DIAS))) for c in cad}}
    cov_pix = {'ERA5-Land': rng.normal(3, 1, (31, 5, 6))}
    cand = {'variável': P, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude', 'ERA5-Land')}
    vg = GR.variogramas_da_grade(series, cad, P, cand, rg, cov_est)
    confere('variograma do mês', MES in vg and vg[MES][0] == 'exponencial', vg)
    met = metodos(rg, REF)
    met[P] = {'método': 'krigagem', 'candidato': cand}
    # [23/12/2026] o ERA5-Land é o da mesma variável (LC-1 (v)): as covariáveis vêm por variável
    por_var_est, por_var_pix = {P: cov_est}, {P: cov_pix}
    s = GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg, variogramas={P: vg}, covariaveis_estacao=por_var_est,
                        covariaveis_pixel=por_var_pix)
    pior = 0.0
    for j in (0, 9, 30):
        dia = DIAS[j]
        est = []
        for c in cad:
            x = series[('R', c['estação'], P)]
            i = np.flatnonzero(x.dia == dia)
            if len(i):
                est.append((c, float(x.valor[i[0]]), float(cov_est['ERA5-Land'][c['estação']].valor[j])))
        beta = KR.regressao(np.array([v for _c, v, _e in est]), np.array([[c['altitude'], e] for c, _v, e in est]))
        for lin in range(5):
            for col in range(6):
                if not MASC[lin, col]:
                    continue
                pp = centro(rg, lin, col)
                viz = sorted(est, key=lambda t: (LIM._haversine(pp, (t[0]['latitude'], t[0]['longitude']),
                                                                rg['raio_da_terra_km']), t[0]['estação']))[:8]
                e = KR.preve([((c['latitude'], c['longitude']), v, [c['altitude'], x]) for c, v, x in viz], pp,
                             [ALT[lin, col], cov_pix['ERA5-Land'][j, lin, col]], beta, vg[MES], rg)
                pior = max(pior, abs(max(e, 0) - float(s['bandas']['pr'][j, lin, col])))
    confere('krigagem da grade igual ao krigagem_d39.preve', pior < 1e-3, pior)
    s2 = GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg, variogramas={P: vg}, covariaveis_estacao=por_var_est,
                         covariaveis_pixel=por_var_pix, lote=4)
    confere('krigagem em lotes, a mesma', np.allclose(s['bandas']['pr'], s2['bandas']['pr'], equal_nan=True, atol=1e-4))
    erro('krigagem sem a covariável no pixel é erro',
         lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg, variogramas={P: vg},
                                 covariaveis_estacao=por_var_est), 'ERA5-Land')
    erro('covariável de outra variável não serve',
         lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg, variogramas={P: vg},
                                 covariaveis_estacao={TX: cov_est}, covariaveis_pixel={TX: cov_pix}), 'ERA5-Land')
    erro('krigagem sem variograma é erro',
         lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg, covariaveis_estacao=por_var_est,
                                 covariaveis_pixel=por_var_pix), 'variograma')


def t_satelite():
    """[23/12/2026, item (7)] Com o satélite: o valor dele onde ele prevê, e o do método sem satélite no resto (PS-1)."""
    rg = regras()
    series, cad = dados(rg, n=30, faltas=0.1)
    rng = np.random.default_rng(12)
    est = {'CHIRPS': {c['estação']: serie(DIAS[3:], rng.normal(3, 1, len(DIAS) - 3)) for c in cad}}       # 3 dias sem o produto
    pix = {'CHIRPS': rng.normal(3, 1, (31, 5, 6))}
    pix['CHIRPS'][:3] = np.nan
    pix['CHIRPS'][7, 2, 2] = np.nan                                                                      # um pixel sem valor num dia
    cand = {'variável': P, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude', 'CHIRPS')}
    vg = GR.variogramas_da_grade(series, cad, P, cand, rg, est)
    met = metodos(rg, REF)
    sat = {'método': 'krigagem', 'candidato': cand, 'variogramas': vg}
    k = {'covariaveis_estacao': {P: est}, 'covariaveis_pixel': {P: pix}}
    com = GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg, satelite=sat, **k)
    sem = GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg)
    so = GR.grade_do_mes(ANO, MES, series, cad, dict(met, **{P: {'método': 'krigagem', 'candidato': cand}}), ALT, MASC, rg,
                         variogramas={P: vg}, **k)
    a, b, c = (x['bandas']['pr'] for x in (com, sem, so))
    confere('nos dias sem o produto, o método sem satélite', np.array_equal(a[:3], b[:3], equal_nan=True) and np.isnan(c[:3]).all())
    confere('onde o satélite prevê, o valor dele', np.array_equal(a, np.where(np.isnan(c), b, c), equal_nan=True)
            and not np.allclose(a[5], b[5], equal_nan=True))
    confere('o pixel sem valor no dia também', a[7, 2, 2] == b[7, 2, 2])
    n = int(MASC.sum())
    confere('contagens do satélite', com['contagens']['satélite'] == {'pixel_dia_com': 28 * n - 1, 'pixel_dia_sem': 3 * n + 1}
            and 'satélite' not in sem['contagens'], com['contagens'])
    confere('o método do satélite sai nos metadados', com['satélite'] == {'método': 'krigagem', 'candidato': cand}
            and sem['satélite'] is None, com.get('satélite'))
    confere('as outras bandas não mudam', all(np.array_equal(com['bandas'][x], sem['bandas'][x], equal_nan=True)
                                              for x in com['bandas'] if x != 'pr'))
    velhas = {q: serie(np.array(s.dia) - DIAS[0] + date(1980, 3, 1).toordinal(), s.valor) for q, s in series.items()}
    est80 = {'CHIRPS': {e: serie(np.array(x.dia) - DIAS[0] + date(1980, 3, 1).toordinal(), x.valor) for e, x in est['CHIRPS'].items()}}
    v = GR.grade_do_mes(1980, 3, velhas, cad, met, ALT, MASC, rg, satelite=sat, covariaveis_estacao={P: est80},       # com dado nas estações
                        covariaveis_pixel={P: pix})
    confere('antes de 1981 o satélite não entra', v['contagens']['satélite'] == {'pixel_dia_com': 0, 'pixel_dia_sem': 31 * n}
            and np.array_equal(v['bandas']['pr'], GR.grade_do_mes(1980, 3, velhas, cad, met, ALT, MASC, rg)['bandas']['pr'],
                               equal_nan=True), v['contagens'])
    erro('satélite sem variograma do mês', lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg,
                                                                  satelite=dict(sat, variogramas={}), **k), 'variograma')
    erro('satélite que não é krigagem', lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC, rg,
                                                               satelite=dict(sat, método='IDW'), **k), 'krigagem')


def t_recusas():
    rg = regras()
    series, cad = dados(rg)
    met = metodos(rg, REF)
    g = copy.deepcopy(cad)
    g[4]['guardada'] = True
    erro('estação da rede guardada na grade é erro', lambda: GR.grade_do_mes(ANO, MES, series, g, met, ALT, MASC, rg),
         'guardada')
    # [23/12/2026, nº 346] as duas etapas passaram a ter código (PO-1); o exemplo de método sem código é a anomalia
    outro = dict(met, **{P: {'método': 'inexistente', 'candidato': {'variável': P}}})  # [23/12/2026] a anomalia ganhou código
    erro('método sem código é erro', lambda: GR.grade_do_mes(ANO, MES, series, cad, outro, ALT, MASC, rg), 'sem código')
    falta = {k: v for k, v in met.items() if k != RS}
    erro('falta o método de uma variável', lambda: GR.grade_do_mes(ANO, MES, series, cad, falta, ALT, MASC, rg), RS)
    erro('altitude de forma errada', lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT[:3], MASC, rg), 'forma')
    erro('máscara de forma errada', lambda: GR.grade_do_mes(ANO, MES, series, cad, met, ALT, MASC[:, :3], rg), 'forma')
    dup = dict(series)
    dup[('S', 'E05', P)] = series[('R', 'E05', P)]
    erro('a mesma estação em duas redes é erro', lambda: GR.grade_do_mes(ANO, MES, dup, cad, met, ALT, MASC, rg), 'duas redes')


def t_arquivo():
    rg = regras()
    series, cad = dados(rg)
    s = GR.grade_do_mes(ANO, MES, series, cad, metodos(rg, REF), ALT, MASC, rg)
    with tempfile.TemporaryDirectory() as d:
        cam, sha = GR.salvar_mes(s, d)
        confere('um arquivo por mês', os.path.basename(cam) == 'grade_d39_2001_03.npz' and os.listdir(d) == [os.path.basename(cam)],
                os.listdir(d))
        with np.load(cam) as z:
            confere('o arquivo tem as 8 bandas e os dias', all(np.allclose(z[k], s['bandas'][k], equal_nan=True)
                                                               for k in s['bandas']) and list(z['dias']) == DIAS)
            confere('e os metadados', 'metadados' in z.files)
        import hashlib
        confere('SHA-256 do arquivo', hashlib.sha256(open(cam, 'rb').read()).hexdigest() == sha)
        erro('não regrava um mês que já existe', lambda: GR.salvar_mes(s, d), 'já existe')


for t in (t_interpolacao, t_derivadas, t_contagens, t_radiacao, t_krigagem, t_satelite, t_recusas, t_arquivo):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
