"""Teste do concorrente "interpolação da anomalia sobre a normal" (anomalia_d39.py e grade_d39), escrito ANTES do código
(regra 5). Dados sintéticos; o candidato do autor é conferido contra uma conta feita à parte com o limites_d39.interpolar.
Rodar: python3 -B pesquisa/sab_v2/teste_anomalia_d39.py"""
import copy
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anomalia_d39 as AN            # noqa: E402
import compacto_d39 as CP            # noqa: E402
import cv_volume_d39 as CV           # noqa: E402
import gradiente_d39 as GD           # noqa: E402
import grade_d39 as GR               # noqa: E402
import krigagem_d39 as KR            # noqa: E402
import limites_d39 as LIM            # noqa: E402
import normais_d39 as NA             # noqa: E402
import regras_producao_d39 as RG     # noqa: E402

P, TX, UR = 'precipitação', 'temperatura máxima do ar', 'umidade relativa do ar'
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


REGRAS = NA.com_a_normal(copy.deepcopy(RG.regras()))
REGRAS['normais'] = dict(REGRAS['normais'], ano_inicial=2001, ano_final=2002, anos_válidos_mínimos=2,
                         dias_chuvosos_mínimos=3)
DIAS = np.arange(date(2001, 1, 1).toordinal(), date(2002, 12, 31).toordinal() + 1, dtype=np.int32)
MES = KR._meses(DIAS)


def serie(dias, val):
    n = len(dias)
    return CP.Serie(np.array(dias, np.int32), np.array(val, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


def rede(var, n=16, semente=3):
    rng = np.random.default_rng(semente)
    cad, series, grupo = [], {}, {}
    comum = rng.normal(0, 1, len(DIAS))
    molha = rng.random(len(DIAS)) < 0.45
    for k in range(n):
        st = f'E{k:02d}'
        lat, lon, alt = float(rng.uniform(-28, -23)), float(rng.uniform(-53, -48)), float(rng.uniform(0, 1200))
        cad.append({'estação': st, 'latitude': lat, 'longitude': lon, 'altitude': alt, 'região': 'Sul' if k % 2 else 'Sudeste'})
        if var == P:
            val = np.where(molha & (rng.random(len(DIAS)) < 0.85), rng.gamma(2.0, 4.0 + k % 3, len(DIAS)), 0.0)
        elif var == UR:
            val = np.clip(88 + 8 * np.sin(DIAS / 58) + 9 * comum + rng.normal(0, 4, len(DIAS)), 0, 100)
        else:
            val = 30 + 0.3 * lat - 0.006 * alt + 5 * np.sin(DIAS / 58) + comum + rng.normal(0, 0.7, len(DIAS))
        val = np.where(rng.random(len(DIAS)) < (0.0 if var == P else 0.05), np.nan, val)
        series[('r', st, var)] = serie(DIAS, val)
        grupo[st] = k % 4
    return cad, series, {'grupo': grupo, 'sítios': []}


def a_parte(var, cad, series, i_st, fora, params, regras, usou=None):
    """A previsão do candidato do autor, feita estação por estação com o limites_d39.interpolar. {dia: erro}."""
    c = {x['estação']: x for x in cad}
    vals = {st: dict(zip(s.dia.tolist(), s.valor.tolist())) for (_r, st, _v), s in series.items()}
    normal = {}
    for st in vals:
        linhas = [{'estação': st, 'variável': var, 'data': date.fromordinal(d), 'valor': v} for d, v in vals[st].items()]
        normal[st] = {r['mês']: r['normal'] for r in NA.normais(linhas, var, regras)['normais']}
    grupos, estrato = params['grupo'], params.get('estrato')
    treino = [st for st in sorted(vals) if grupos[st] not in fora and st != i_st]
    metodo = GD.método_do_autor(regras, var)
    ponto = {'ponto': i_st, 'latitude': c[i_st]['latitude'], 'longitude': c[i_st]['longitude'], 'altitude': c[i_st]['altitude']}

    def interp(tabela, metodo=metodo):
        if not tabela:
            return math.nan
        v = [{'estação': st, 'latitude': c[st]['latitude'], 'longitude': c[st]['longitude'], 'altitude': c[st]['altitude'],
              'valor': x} for st, x in tabela]
        return LIM.interpolar(v, [ponto], metodo, {'variável': var}, regras)[0]['valor']
    beta = {}
    if var != P:
        st_all = sorted(vals)
        x, reg = GD._covariaveis(st_all, c)
        y = np.array([[vals[s].get(d, math.nan) for d in DIAS.tolist()] for s in st_all])
        r = GD._Regressao(y, ~np.isnan(y), x, reg, DIAS, np.array([grupos[s] for s in st_all]))
        co = r.coeficientes(tuple(fora), [st_all.index(i_st)], estrato)
        beta = {m: co[GD.chave_do_estrato(estrato, c[i_st]['região'], date(2001, m, 1))] for m in range(1, 13)}
    nm = {}
    for m in range(1, 13):
        nm[m] = interp([(st, normal[st][m] + (beta[m] * (c[i_st]['altitude'] - c[st]['altitude']) if beta else 0.0))
                        for st in treino if m in normal[st]])
    out = {}
    for d, obs in vals[i_st].items():
        if math.isnan(obs):
            continue
        m = date.fromordinal(d).month
        com = [st for st in treino if not math.isnan(vals[st].get(d, math.nan))]
        if var == P:
            prob = interp([(st, 1.0 if vals[st][d] > 0.5 else 0.0) for st in com])
            razao = interp([(st, vals[st][d] / normal[st][m]) for st in com if vals[st][d] > 0.5 and m in normal[st]])
            pred = math.nan if math.isnan(prob) else (nm[m] * razao if prob >= params['limiar'] - 1e-12 else 0.0)
        else:
            pred = nm[m] + interp([(st, vals[st][d] - normal[st][m]) for st in com if m in normal[st]])
        if math.isnan(pred):                                       # [24/12/2026] S-1: o valor da referência
            pred = interp([(st, vals[st][d]) for st in com], regras['interpolação']['método_da_referência'][var])
            if math.isnan(pred):
                continue
            if usou is not None:
                usou.append(d)
        if var in (P,):
            pred = max(pred, 0.0)
        if var == UR:
            pred = min(max(pred, 0.0), 100.0)
        out[d] = pred - obs
    return out


def um_par(var, estrato='Brasil', limiar=0.5, modelo='exponencial'):
    par = {'krigagem': {'variável': var, 'modelo': modelo, 'vizinhas': 8, 'covariáveis': ('altitude',)}}
    if var == P:
        par['limiar'] = limiar
    else:
        par['estrato'] = estrato
    return par


def t_autor():
    for var, estrato in ((TX, 'Brasil'), (TX, 'região × estação do ano'), (UR, 'região'), (P, None)):
        cad, series, dobras = rede(var)
        par = um_par(var, estrato)
        params = {g: par for g in [None, 0, 1, 2, 3]}
        so_autor = AN.candidatos(REGRAS, var)[:1]
        for modo in ('blocos', 'uma estação'):
            r = AN.validacao_cruzada(series, cad, dobras, var, 'anomalia', so_autor, REGRAS, params, modo=modo)
            for st in ('E00', 'E05', 'E10'):
                fora = [dobras['grupo'][st]] if modo == 'blocos' else []
                esp = a_parte(var, cad, series, st, fora, dict(par, grupo=dobras['grupo']), REGRAS)
                dias, e = r['erros'].por_estacao[st]
                veio = dict(zip(dias.tolist(), e.tolist()))
                confere(f'{var} {estrato} {modo} {st}: os mesmos dias', set(veio) == set(esp), (len(veio), len(esp)))
                dif = max((abs(veio[d] - esp[d]) for d in set(veio) & set(esp)), default=math.inf)
                confere(f'{var} {estrato} {modo} {st}: os mesmos erros', dif < 1e-7, dif)
            if var == UR:
                confere('LF-1: a umidade fica de 0 a 100 e os casos são contados', r['contagens']['limitados'] > 0, r['contagens'])


def t_normal_propria_e_sem_normal():
    """AL-1 e NG-1: a normal do alvo não entra; estação sem normal é prevista e não é vizinha."""
    cad, series, dobras = rede(TX)
    par = um_par(TX)
    params = {g: par for g in [None, 0, 1, 2, 3]}
    c1 = AN.candidatos(REGRAS, TX)[:1]
    base = AN.validacao_cruzada(series, cad, dobras, TX, 'anomalia', c1, REGRAS, params)
    s2 = dict(series)
    s = s2[('r', 'E00', TX)]
    s2[('r', 'E00', TX)] = s._replace(valor=s.valor + 7.0)
    r = AN.validacao_cruzada(s2, cad, dobras, TX, 'anomalia', c1, REGRAS, params)
    dif = base['erros'].por_estacao['E00'][1] - r['erros'].por_estacao['E00'][1]
    confere('a previsão da estação não muda com a própria medição (só o erro, em −7)',
            np.allclose(dif, 7.0, atol=0.2) and np.ptp(dif) < 0.2, (dif.min(), dif.max()))
    curta = s2[('r', 'E01', TX)] = series[('r', 'E01', TX)]
    so2001 = curta.dia < date(2002, 1, 1).toordinal()
    s2 = dict(series)
    s2[('r', 'E01', TX)] = serie(curta.dia[so2001], curta.valor[so2001])
    r = AN.validacao_cruzada(s2, cad, dobras, TX, 'anomalia', c1, REGRAS, params)
    confere('estação sem normal é prevista (AL-1)', len(r['erros'].por_estacao['E01'][0]) > 300)
    sem = {k: v for k, v in s2.items() if k[1] != 'E01'}
    d2 = {'grupo': {k: v for k, v in dobras['grupo'].items() if k != 'E01'}, 'sítios': []}
    r2 = AN.validacao_cruzada(sem, cad, d2, TX, 'anomalia', c1, REGRAS, params)
    a, b = r['erros'].por_estacao['E02'], r2['erros'].por_estacao['E02']
    confere('estação sem normal não é vizinha (AL-1), no gradiente Brasil muda só o coeficiente',
            len(a[0]) == len(b[0]) and np.abs(a[1] - b[1]).max() < 0.5, np.abs(a[1] - b[1]).max())


def t_krigagem_e_escolha():
    for var in (TX, P):
        cad, series, dobras = rede(var, n=20)
        par = um_par(var)
        params = {g: par for g in [None, 0, 1, 2, 3]}
        cands = AN.candidatos(REGRAS, var)
        k = AN.validacao_cruzada(series, cad, dobras, var, 'anomalia', cands[1:], REGRAS, params)
        a = AN.validacao_cruzada(series, cad, dobras, var, 'anomalia', cands[:1], REGRAS, params)
        confere(f'{var}: a krigagem prevê', len(k['erros']) > 0.9 * len(a['erros']), (len(k['erros']), len(a['erros'])))
        rmse = [math.sqrt(np.mean(np.concatenate([e for _d, e in x['erros'].por_estacao.values()]) ** 2)) for x in (a, k)]
        confere(f'{var}: erros plausíveis', all(x < (12 if var == P else 2.5) for x in rmse), rmse)
        r = AN.validacao_cruzada(series, cad, dobras, var, 'anomalia', cands, REGRAS, params)
        confere(f'{var}: escolha de dentro em cada dobra e na grade', [x['dobra'] for x in r['escolhas']] == [0, 1, 2, 3]
                and r['candidato_da_grade'] in (0, 1), r['escolhas'])
        for st, (dias, e) in r['erros'].por_estacao.items():
            fonte = [a, k][r['escolhas'][dobras['grupo'][st]]['candidato']]
            if not np.array_equal(e, fonte['erros'].por_estacao[st][1]):
                confere(f'{var} {st}: o erro de fora é o do candidato escolhido na dobra', False)
                break
        else:
            confere(f'{var}: o erro de fora é o do candidato escolhido na dobra', True)
        r2 = AN.validacao_cruzada(series, cad, dobras, var, 'anomalia', cands, REGRAS, params, processos=2)
        confere(f'{var}: com 2 processos, o mesmo', r2['escolhas'] == r['escolhas'] and r2['contagens'] == r['contagens']
                and all(np.array_equal(r2['erros'].por_estacao[s][1], e) for s, (_d, e) in r['erros'].por_estacao.items()))


def t_krigagem_a_parte(estrato='Brasil'):
    """A krigagem da anomalia e a da normal (KN-1) refeitas com as funções da krigagem_d39, uma estação e alguns dias."""
    cad, series, dobras = rede(TX, n=20)
    c = {x['estação']: x for x in cad}
    par = um_par(TX)
    cand = par['krigagem']
    par = dict(par, estrato=estrato)
    rd = AN._Rede(series, c, dobras, TX, REGRAS, {}, None)
    i = rd.ests.index('E00')
    dias, e, _conta = rd.erros(i, [0], [0], par, 'krigagem')
    vals = {st: dict(zip(s.dia.tolist(), s.valor.tolist())) for (_r, st, _v), s in series.items()}
    normal = {}
    for st in vals:
        linhas = [{'estação': st, 'variável': TX, 'data': date.fromordinal(d), 'valor': v} for d, v in vals[st].items()]
        normal[st] = {r['mês']: r['normal'] for r in NA.normais(linhas, TX, REGRAS)['normais']}
    treino = sorted(st for st in vals if dobras['grupo'][st] != 0)
    st_all = sorted(vals)
    x, reg = GD._covariaveis(st_all, c)
    y = np.array([[vals[s][d] for d in DIAS.tolist()] for s in st_all])
    rg = GD._Regressao(y, ~np.isnan(y), x, reg, DIAS, np.array([dobras['grupo'][s] for s in st_all]))
    betas = rg.coeficientes((0,), [st_all.index('E00')], estrato)
    brasil = rg.coeficientes((0,), [], 'Brasil')[GD.BRASIL]                  # VN-1: o do variograma
    pos = {st: (c[st]['latitude'], c[st]['longitude']) for st in vals}
    alts = {st: c[st]['altitude'] for st in vals}
    anom = {st: np.array([vals[st][d] - normal[st].get(date.fromordinal(d).month, math.nan) for d in DIAS.tolist()]) for st in treino}
    emp = KR.variograma_empirico(anom, pos, alts, {}, ('altitude',), DIAS, TX, REGRAS)
    perto = sorted(treino, key=lambda st: (LIM._haversine(pos['E00'], pos[st], REGRAS['raio_da_terra_km']), st))
    for k in (3, 40, 200, 500):
        d = int(dias[k])
        m = date.fromordinal(d).month
        tem_n = [st for st in treino if m in normal[st]]
        beta = betas[GD.chave_do_estrato(estrato, c['E00']['região'], date(2001, m, 1))]
        niv = np.array([normal[st][m] - brasil * alts[st] for st in tem_n])
        vn = AN.variograma_da_normal([pos[st] for st in tem_n], niv, TX, 'exponencial', REGRAS)
        viz = [st for st in perto if st in tem_n][:8]
        w = KR._pesos([pos[st] for st in viz], pos['E00'], vn, REGRAS['raio_da_terra_km'])
        nm = float(w @ [normal[st][m] - beta * alts[st] for st in viz]) + beta * alts['E00']
        dia = {st: anom[st][d - DIAS[0]] for st in treino}
        com = [st for st in treino if not math.isnan(dia[st])]
        b = KR.regressao(np.array([dia[st] for st in com]), np.array([[alts[st]] for st in com]))
        h, g, n = emp[m]
        vg = ('exponencial',) + KR.ajusta(h, g, n, 'exponencial', h[0], h[-1])
        viz = [st for st in perto if st in com][:8]
        a = KR.preve([(pos[st], dia[st], [alts[st]]) for st in viz], pos['E00'], [alts['E00']], b, vg, REGRAS)
        esp = nm + a - vals['E00'][d]
        confere(f'krigagem à parte ({estrato}), dia {k}', abs(esp - e[k]) < 1e-6, (esp, e[k]))


def t_um_variograma_por_dobra():
    """KN-1 e VN-1: um variograma da normal por mês, modelo e dobra, qualquer que seja a estação prevista."""
    cad, series, dobras = rede(TX, n=20)
    dobras = {'grupo': dobras['grupo'], 'sítios': [['E00', 'E01']]}              # o sítio cruza as dobras 0 e 1
    par = um_par(TX, 'região × estação do ano')
    params = {g: par for g in [None, 0, 1, 2, 3]}
    so_k = AN.candidatos(REGRAS, TX)[1:]
    for modo in ('blocos', 'uma estação'):
        rd = AN._Rede(series, {x['estação']: x for x in cad}, dobras, TX, REGRAS, params, None)
        for i, st in enumerate(rd.ests):
            g = dobras['grupo'][st]
            rd.erros(i, [g] if modo == 'blocos' else [], [g], par, 'krigagem')
        confere(f'{modo}: 12 meses × 4 dobras = 48 variogramas da normal', len(rd._vgn) == 48, len(rd._vgn))
        vals = {x: s for (_r, x, _v), s in series.items()}                      # VN-1: o coeficiente é o do Brasil da dobra
        st_all = sorted(vals)
        c = {x['estação']: x for x in cad}
        x, reg = GD._covariaveis(st_all, c)
        y = np.array([vals[a].valor for a in st_all])
        rg = GD._Regressao(y, ~np.isnan(y), x, reg, DIAS, np.array([dobras['grupo'][a] for a in st_all]))
        for g in (0, 2):
            br = rg.coeficientes((g,), [], 'Brasil')[GD.BRASIL]
            quem = [k for k, a in enumerate(rd.ests) if dobras['grupo'][a] != g and not math.isnan(rd.normal[k, 0])]
            esp = AN.variograma_da_normal([rd.ponto[k] for k in quem], rd.normal[quem, 0] - br * rd.alt[quem], TX,
                                          'exponencial', REGRAS)
            veio = rd._vgn[((g,), 1, 'exponencial')]
            confere(f'{modo}: variograma da dobra {g} com o coeficiente do Brasil', np.allclose(veio[1:], esp[1:], rtol=1e-12),
                    (veio, esp))


def t_ocorrencia_sem_normal():
    """OA-1: a estação sem normal entra na ocorrência."""
    cad, series, dobras = rede(P)
    s = series[('r', 'E01', P)]
    so = s.dia < date(2002, 1, 1).toordinal()
    series = dict(series)
    series[('r', 'E01', P)] = serie(s.dia[so], s.valor[so])
    par = um_par(P)
    params = {g: par for g in [None, 0, 1, 2, 3]}
    r = AN.validacao_cruzada(series, cad, dobras, P, 'anomalia', AN.candidatos(REGRAS, P)[:1], REGRAS, params)
    for st in ('E06', 'E14'):                          # a E01, sem normal, é a 2ª e a 1ª vizinha destas
        esp = a_parte(P, cad, series, st, [dobras['grupo'][st]], dict(par, grupo=dobras['grupo']), REGRAS)
        dias, e = r['erros'].por_estacao[st]
        veio = dict(zip(dias.tolist(), e.tolist()))
        confere(f'OA-1 {st}: igual à conta à parte', set(veio) == set(esp)
                and max(abs(veio[d] - esp[d]) for d in veio) < 1e-7)


def t_da_referencia():
    """[24/12/2026] S-1: onde falta a normal ou a razão, entra o valor da referência, contado, e nenhum dia sai da validação."""
    for var, quantos in ((P, 14), (TX, 14), (P, 16), (TX, 16)):
        cad, series, dobras = rede(var)
        series = dict(series)
        # `quantos` estações só têm normal de janeiro a junho; com 14, sobram 2 com a normal de julho a dezembro
        for k in sorted(series)[:quantos]:
            s = series[k]
            fica = (KR._meses(s.dia) <= 6) | (s.dia >= date(2002, 1, 1).toordinal())
            series[k] = serie(s.dia[fica], s.valor[fica])
        par = um_par(var)
        params = {g: par for g in [None, 0, 1, 2, 3]}
        ref = CV.validacao_cruzada(series, cad, dobras, var, 'referência', REGRAS['interpolação']['método_da_referência'][var],
                                   [{'variável': var}], REGRAS)['erros'].por_estacao
        for modo in ('blocos', 'uma estação'):
            c = AN.candidatos(REGRAS, var)[:1]
            r = AN.validacao_cruzada(series, cad, dobras, var, 'anomalia', c, REGRAS, params, modo=modo)
            total = 0
            for st in sorted(dobras['grupo']):
                usou = []
                esp = a_parte(var, cad, series, st, [dobras['grupo'][st]] if modo == 'blocos' else [], dict(par, grupo=dobras['grupo']),
                              REGRAS, usou)
                dias, e = r['erros'].por_estacao[st]
                veio = dict(zip(dias.tolist(), e.tolist()))
                total += len(usou)
                igual = set(veio) == set(esp) and max(abs(veio[d] - esp[d]) for d in veio) < 1e-7
                if modo == 'blocos' and st in ('E00', 'E15'):
                    dr, er = ref[st]
                    confere(f'S-1 {var} {quantos} {st}: prevê os mesmos dias da referência', np.array_equal(dr, dias), (len(dr), len(dias)))
                    dela = dict(zip(dr.tolist(), er.tolist()))
                    igual &= all(abs(veio[d] - dela[d]) < 1e-9 for d in usou)
                confere(f'S-1 {var} {quantos} {modo} {st}: igual à conta à parte e, nos dias da S-1, à referência', igual)
            confere(f'S-1 {var} {quantos} {modo}: os dias da referência são contados', r['contagens']['da_referência'] == total
                    and (total > 0 or quantos == 14), (r['contagens'], total))
            medidos = sum(int((~np.isnan(s.valor)).sum()) for s in series.values())
            confere(f'S-1 {var} {quantos} {modo}: só fica sem previsão o dia que a referência também não prevê',
                    r['contagens']['sem_previsão'] == medidos - len(r['erros'])
                    and (modo != 'blocos' or len(r['erros']) == sum(len(d) for d, _e in ref.values())), r['contagens'])
    cad, series, dobras = rede(TX)
    par = um_par(TX)
    r = AN.validacao_cruzada(series, cad, dobras, TX, 'anomalia', AN.candidatos(REGRAS, TX)[:1], REGRAS, {g: par for g in [None, 0, 1, 2, 3]})
    confere('S-1: com todas as normais, nenhum dia é da referência', r['contagens']['da_referência'] == 0, r['contagens'])


def t_da_referencia_na_grade():
    """[24/12/2026] S-1 na grade: sem normal em julho em nenhuma estação, o pixel é o da referência, contado; com normal, nada muda."""
    for var, curto in ((TX, 'tasmax'), (P, 'pr')):
        for interp in ('autor', 'krigagem'):
            cad, series, dobras = rede(var)
            sem = {}
            for k, s in series.items():
                fica = (KR._meses(s.dia) != 7) | (s.dia >= date(2002, 1, 1).toordinal())
                sem[k] = serie(s.dia[fica], s.valor[fica])
            rp = REGRAS['pixel']
            forma = (int(rp['linhas']), int(rp['colunas']))
            mascara, altitude = np.zeros(forma, bool), np.full(forma, np.nan)
            for i, j in ((320, 240), (300, 250), (310, 235)):
                mascara[i, j], altitude[i, j] = True, 500.0
            cand = dict(um_par(var), interpolador=interp)
            regiao_pixel = np.full(forma, 'Sul', dtype=object)
            campos = {}
            for nome, ss in (('com', series), ('sem', sem)):
                coef = None if var == P else {var: GD.coeficientes_da_grade(ss, cad, var, cand, REGRAS)}
                metodos = {v: {'método': REGRAS['interpolação']['método_da_referência'][v]} for v in GR.CURTOS}
                ref = GR.grade_do_mes(2002, 7, ss, cad, metodos, altitude, mascara, REGRAS)
                metodos[var] = {'método': 'anomalia', 'candidato': cand}
                vg = {var: GR.variogramas_da_anomalia(series, cad, var, cand['krigagem'], REGRAS, None)}
                g = GR.grade_do_mes(2002, 7, ss, cad, metodos, altitude, mascara, REGRAS, variogramas=vg, coeficientes=coef,
                                    regiao_pixel=regiao_pixel)
                campos[nome] = (g['bandas'][curto][:, mascara], ref['bandas'][curto][:, mascara],
                                g['contagens']['anomalia_da_referência'][curto])
            v, rf, n = campos['com']
            confere(f'S-1 na grade, {var} {interp}: com normal, nenhum pixel é da referência', n == 0 and not np.allclose(v, rf), n)
            v, rf, n = campos['sem']
            if var == P:                                              # o dia seco não precisa da normal: 0 mm
                usou = v != 0
                confere(f'S-1 na grade, {var} {interp}: o dia chuvoso sem normal é o da referência', np.array_equal(v[usou], rf[usou])
                        and usou.sum() > 10 and int(usou.sum()) == n, (n, int(usou.sum())))
            else:
                confere(f'S-1 na grade, {var} {interp}: sem normal, tudo é da referência', np.array_equal(v, rf) and n == v.size, (n, v.size))
            confere(f'S-1 na grade, {var} {interp}: nenhum buraco', not np.isnan(v).any())


def t_grade_normal_sem_dado_no_mes():
    """A normal do pixel usa as estações com normal no mês do calendário, mesmo sem dado naquele mês e ano; e é calculada
    uma vez só quando quem chama a passa."""
    dias3 = np.arange(date(2001, 1, 1).toordinal(), date(2003, 12, 31).toordinal() + 1, dtype=np.int32)
    regras = copy.deepcopy(REGRAS)
    regras['normais'] = dict(regras['normais'], ano_final=2003)
    rp = regras['pixel']
    forma = (int(rp['linhas']), int(rp['colunas']))
    i, j = 320, 240
    lat = float(rp['origem_norte']) - (i + 0.5) * float(rp['passo'])
    lon = float(rp['origem_oeste']) + (j + 0.5) * float(rp['passo'])
    ini, fim = date(2003, 7, 1).toordinal(), date(2003, 7, 31).toordinal()
    for var, curto in ((TX, 'tasmax'), (P, 'pr')):
        rng = np.random.default_rng(5)
        cad, series, dobras = rede(var, n=20)
        for k, v in list(series.items()):                                      # três anos
            vals = np.concatenate([v.valor, v.valor[:365] + (rng.normal(0, 0.5, 365) if var == TX else 0.0)])
            series[k] = serie(dias3, vals)
        perto = min((x for x in cad), key=lambda x: (x['latitude'] - lat) ** 2 + (x['longitude'] - lon) ** 2)['estação']
        s = series[('r', perto, var)]
        fica = (s.dia < ini) | (s.dia > fim)
        series[('r', perto, var)] = serie(s.dia[fica], s.valor[fica])
        mascara, altitude = np.zeros(forma, bool), np.full(forma, np.nan)
        mascara[i, j], altitude[i, j] = True, 500.0
        regiao_pixel = np.full(forma, 'Sul', dtype=object)
        cad2 = cad + [{'estação': 'PIXEL', 'latitude': lat, 'longitude': lon, 'altitude': 500.0, 'região': 'Sul'}]
        s2 = dict(series)
        s2[('r', 'PIXEL', var)] = serie(dias3, np.where((dias3 >= ini) & (dias3 <= fim), 0.0, np.nan))
        d9 = {'grupo': dict(dobras['grupo'], PIXEL=9), 'sítios': []}
        for interp, estrato in (('autor', 'região × estação do ano'), ('krigagem', 'Brasil'),
                                ('krigagem', 'região × estação do ano')):
            cand = dict(um_par(var, estrato), interpolador=interp)
            coef = None if var == P else {var: GD.coeficientes_da_grade(series, cad, var, cand, regras)}
            metodos = {v: {'método': 'ADW'} for v in GR.CURTOS}
            metodos[var] = {'método': 'anomalia', 'candidato': cand}
            vg = {var: GR.variogramas_da_anomalia(series, cad, var, cand['krigagem'], regras, None)}
            kw = dict(variogramas=vg, coeficientes=coef, regiao_pixel=regiao_pixel)
            g = GR.grade_do_mes(2003, 7, series, cad, metodos, altitude, mascara, regras, **kw)
            rd = AN._Rede(s2, {c['estação']: c for c in cad2}, d9, var, regras, {}, None)
            dd, ee, _c = rd.erros(rd.ests.index('PIXEL'), [9], [9], cand, interp)
            esp = dict(zip(dd.tolist(), ee.tolist()))
            v = g['bandas'][curto][:, i, j]
            dif = max(abs(float(v[k]) - esp[d]) for k, d in enumerate(g['dias'].tolist()) if d in esp)
            confere(f'{var} {interp} {estrato}: a grade é a conta da validação cruzada', dif < 1e-4, dif)
        prontas = GR.normais_da_grade(series, cad, metodos, regras)
        real = NA.normais

        def proibida(*a, **k):
            raise AssertionError('normais recalculadas')
        NA.normais = proibida
        try:
            g2 = GR.grade_do_mes(2003, 7, series, cad, metodos, altitude, mascara, regras, normais=prontas, **kw)
        finally:
            NA.normais = real
        confere(f'{var}: com as normais prontas, o mesmo e sem recalcular',
                np.array_equal(g2['bandas'][curto], g['bandas'][curto], equal_nan=True))


def t_parametros():
    dobras = {'grupo': {'A': 0, 'B': 1}}
    kr = ([{'x': 0}, {'x': 1}], {'escolhas': [{'dobra': 0, 'candidato': 1}, {'dobra': 1, 'candidato': 0}],
                                  'candidato_da_grade': 1})
    gd = ([{'estrato': 'Brasil'}, {'estrato': 'região'}],
          {'escolhas': [{'dobra': 0, 'candidato': 0}, {'dobra': 1, 'candidato': 1}], 'candidato_da_grade': 0})
    p = AN.parametros(dobras, TX, kr, gradiente=gd)
    confere('ES-1: cada dobra com a escolha dela', p[0] == {'krigagem': {'x': 1}, 'estrato': 'Brasil'}
            and p[1] == {'krigagem': {'x': 0}, 'estrato': 'região'} and p[None] == {'krigagem': {'x': 1}, 'estrato': 'Brasil'}, p)
    erro('ES-1: sem as duas etapas na precipitação', lambda: AN.parametros(dobras, P, kr), 'duas etapas')


def t_grade():
    """O pixel numa estação sem as outras: a grade dá o mesmo que a conta à parte (candidato do autor)."""
    for var, curto in ((TX, 'tasmax'), (P, 'pr'), (UR, 'hurs')):
        cad, series, dobras = rede(var)
        rp = REGRAS['pixel']
        forma = (int(rp['linhas']), int(rp['colunas']))
        mascara, altitude = np.zeros(forma, bool), np.full(forma, np.nan)
        i, j = 320, 240
        mascara[i, j] = True
        altitude[i, j] = 500.0
        lat = float(rp['origem_norte']) - (i + 0.5) * float(rp['passo'])
        lon = float(rp['origem_oeste']) + (j + 0.5) * float(rp['passo'])
        cad2 = cad + [{'estação': 'PIXEL', 'latitude': lat, 'longitude': lon, 'altitude': 500.0, 'região': 'Sul'}]
        cand = {'interpolador': 'autor'}
        cand.update({'limiar': 0.5} if var == P else {'estrato': 'região × estação do ano'})
        coef = None if var == P else {var: GD.coeficientes_da_grade(series, cad, var, cand, REGRAS)}
        regiao_pixel = np.full(forma, 'Sul', dtype=object)
        metodos = {v: {'método': 'ADW'} for v in GR.CURTOS}
        metodos[var] = {'método': 'anomalia', 'candidato': cand}
        g = GR.grade_do_mes(2001, 7, series, cad, metodos, altitude, mascara, REGRAS, coeficientes=coef,
                            regiao_pixel=regiao_pixel)
        s2 = dict(series)
        dias = g['dias'].tolist()
        s2[('r', 'PIXEL', var)] = serie(DIAS, np.where(MES == 7, 0.0, np.nan))
        grupos = dict(dobras['grupo'], PIXEL=9)
        par = dict(cand, grupo=grupos)
        esp = a_parte(var, cad2, s2, 'PIXEL', [9], par, REGRAS)
        veio = g['bandas'][curto][:, i, j]
        dif = max(abs(float(veio[k]) - esp[d]) for k, d in enumerate(dias) if d in esp)
        confere(f'{var}: a grade dá a conta à parte', dif < 1e-4, dif)
        cand_k = dict(cand, interpolador='krigagem',
                      krigagem={'variável': var, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude',)})
        if var != P:
            cand_k['estrato'] = 'Brasil'
            coef = {var: GD.coeficientes_da_grade(series, cad, var, cand_k, REGRAS)}
        metodos[var] = {'método': 'anomalia', 'candidato': cand_k}
        vg = {var: GR.variogramas_da_anomalia(series, cad, var, cand_k['krigagem'], REGRAS, None)}
        g = GR.grade_do_mes(2001, 7, series, cad, metodos, altitude, mascara, REGRAS, variogramas=vg, coeficientes=coef)
        v = g['bandas'][curto][:, i, j]
        limite = (0, 200) if var == P else ((0, 100) if var == UR else (5, 40))
        d3 = {'grupo': grupos, 'sítios': []}
        rd = AN._Rede(s2, {c['estação']: c for c in cad2}, d3, var, REGRAS, {}, None)
        ip = rd.ests.index('PIXEL')
        dd, ee, _c = rd.erros(ip, [9], [9], dict(cand_k), 'krigagem')       # a mesma conta da validação cruzada
        esp_k = dict(zip(dd.tolist(), ee.tolist()))
        dif = max(abs(float(v[k]) - esp_k[d]) for k, d in enumerate(dias) if d in esp_k)
        confere(f'{var}: a krigagem da grade é a da validação cruzada', dif < 1e-4, dif)
        confere(f'{var}: a krigagem na grade dá valores dentro do plausível', np.isfinite(v).all()
                and v.min() >= limite[0] and v.max() <= limite[1], (np.nanmin(v), np.nanmax(v)))


if __name__ == '__main__':
    for t in (t_autor, t_normal_propria_e_sem_normal, t_krigagem_e_escolha, t_krigagem_a_parte, lambda: t_krigagem_a_parte('região'), t_um_variograma_por_dobra,
              t_ocorrencia_sem_normal, t_da_referencia, t_da_referencia_na_grade, t_grade_normal_sem_dado_no_mes, t_parametros, t_grade):
        t()
    print(f'anomalia_d39: {OK[0]} conferências ok, {FALHAS[0]} falhas')
    sys.exit(1 if FALHAS[0] else 0)
