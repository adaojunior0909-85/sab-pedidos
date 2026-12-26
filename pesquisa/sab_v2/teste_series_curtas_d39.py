"""Teste da previsão da grade final no ponto (ponto_d39.py), das métricas do autor (metricas_autor_d39.py) e dos erros das séries
curtas (series_curtas_d39.py; CT-1), escrito ANTES do código (regra 5). Dados sintéticos; sementes e tamanhos SÓ DESTE TESTE. Sem
Earth Engine, sem rede. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_series_curtas_d39.py"""
import copy
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import encadeamento_volume_d39 as V                                                   # noqa: E402
import gradiente_d39 as GD                                                            # noqa: E402
import grade_d39 as GR                                                                # noqa: E402
import krigagem_d39 as KR                                                             # noqa: E402
import metricas_autor_d39 as MA                                                       # noqa: E402
import ponto_d39 as PO                                                                # noqa: E402
import regras_producao_d39 as RG                                                      # noqa: E402
import series_curtas_d39 as SC                                                        # noqa: E402
import teste_etapas_fase1_d39 as TF                                                   # noqa: E402

P, TX = GR.P, GR.TX
VARS = tuple(GR.CURTOS)
OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:600])


def serie(dias, v):
    n = len(dias)
    return K.Serie(np.asarray(dias, np.int32), np.asarray(v, float), np.full(n, K.AUSENTE, np.int16), np.full(n, K.AUSENTE, np.int16))


# ------------------------------------------------------------------------------------------ a mesma previsão da grade
DIAS = np.array([date(a, 1, d).toordinal() for a in range(1991, 2021) for d in range(1, 32)])
ALT = np.arange(30, dtype=float).reshape(5, 6) * 20 + 350


def regras():
    r = copy.deepcopy(RG.regras())
    r['pixel'] = dict(r['pixel'], colunas=6, linhas=5, origem_oeste=-52.0, origem_norte=-25.0)
    return r


def rede(rg):
    """14 estações da grade, um alvo no centro do pixel (1, 4) com a altitude dele, e as covariáveis nas estações e no pixel."""
    rng = np.random.default_rng(8)
    n = 14
    pos = [(float(rng.uniform(-26.2, -24.2)), float(rng.uniform(-52.8, -50.8)), round(float(rng.uniform(300, 900)), 1))
           for _ in range(n)]
    pos.append((-25.0 - 1.5 * rg['pixel']['passo'], -52.0 + 4.5 * rg['pixel']['passo'], float(ALT[1, 4])))
    cad = [{'estação': f'E{i:02d}' if i < n else 'ALVO', 'rede': 'R', 'latitude': a, 'longitude': b, 'altitude': z, 'região': 'Sul',
            'guardada': False} for i, (a, b, z) in enumerate(pos)]
    comum = rng.normal(0, 2, len(DIAS))
    grade, alvo, era = {}, {}, {}
    for i, c in enumerate(cad):
        sinal = comum + rng.normal(0, 1, len(DIAS))
        era[c['estação']] = serie(DIAS, sinal)
        for var in VARS:
            v = {P: np.maximum(0, 3 * sinal), TX: 28 - 0.006 * c['altitude'] + sinal}.get(var, np.maximum(0, 20 + sinal))
            fica = rng.random(len(DIAS)) > ((0.0 if var == P or i % 3 else 0.1) if i < n else 0.5)
            (grade if i < n else alvo)[('R', c['estação'], var)] = serie(DIAS[fica], np.round(v[fica], 1))
    return cad, grade, alvo, era


def t_igual_a_grade():
    rg = regras()
    cad, grade, alvo, era = rede(rg)
    # outro alvo, a ~1 km do primeiro, com a série inteira (tem normal própria) e valores absurdos: não muda nada
    outro = dict(cad[-1], estação='OUTRO', latitude=cad[-1]['latitude'] + 0.01)
    cad = cad + [outro]
    era['OUTRO'] = era['ALVO']
    for var in (P, TX):
        alvo[('R', 'OUTRO', var)] = serie(DIAS, np.linspace(50, 90, len(DIAS)))
    kr = {v: KR.candidatos(rg, v) for v in (P, TX)}
    ref = {v: {'método': 'ADW' if v != GR.TN else 'IDW com altitude', 'candidato': {'variável': v}} for v in VARS}
    casos = [(P, 'ADW', {'variável': P}), (TX, 'IDW com altitude', {'variável': TX}),
             (TX, 'ADW com altitude', {'variável': TX}), (TX, 'IDW', {'variável': TX}),
             (P, 'duas etapas', {'variável': P, 'limiar': 0.5}), (TX, 'gradiente', {'variável': TX, 'estrato': 'região'}),
             (TX, 'krigagem', kr[TX][1]), (P, 'krigagem', kr[P][6]),
             (P, 'anomalia', {'variável': P, 'interpolador': 'autor', 'krigagem': kr[P][1], 'limiar': 0.5}),
             (TX, 'anomalia', {'variável': TX, 'interpolador': 'krigagem', 'krigagem': kr[TX][1], 'estrato': 'Brasil'})]
    for var, met, cand in casos:
        nome = f'{var}, {met}' + (f' ({cand["interpolador"]})' if met == 'anomalia' else '')
        escolhido = {'nome': met, 'método': met, 'candidato': cand}
        cov = {'ERA5-Land': era}
        r = PO.prever(grade, alvo, cad, {'sem_satélite': escolhido, 'satélite': None}, var, rg, cov)
        s = alvo[('R', 'ALVO', var)]
        prev = dict(zip(r['erros']['ALVO'][0].tolist(), (r['erros']['ALVO'][1] + s.valor[np.isin(s.dia, r['erros']['ALVO'][0])])
                        .tolist()))
        metodos = dict(ref, **{var: {'método': met, 'candidato': cand}})
        so_krig = met == 'krigagem' or cand.get('interpolador') == 'krigagem'
        kc = cand if met == 'krigagem' else cand.get('krigagem')
        vg = {}
        if so_krig:
            faz = GR.variogramas_da_grade if met == 'krigagem' else GR.variogramas_da_anomalia
            vg = {var: faz(grade, cad, var, kc, rg, cov)}
        coef = {var: GD.coeficientes_da_grade(grade, cad, var, {'estrato': cand['estrato']}, rg)} if 'estrato' in cand else None
        pior, faltam, quantos = 0.0, 0, 0
        for ano in (1993, 2010):
            d0 = date(ano, 1, 1).toordinal()
            campo = np.repeat(era['ALVO'].valor[np.searchsorted(DIAS, np.arange(d0, d0 + 31))][:, None, None], 30, 1).reshape(
                31, 5, 6)
            masc = np.zeros((5, 6), bool)
            masc[1, 4] = True
            g = GR.grade_do_mes(ano, 1, grade, cad, metodos, ALT, masc, rg, variogramas=vg,
                                covariaveis_estacao={var: cov}, covariaveis_pixel={var: {'ERA5-Land': campo}}, coeficientes=coef,
                                regiao_pixel=np.full((5, 6), 'Sul'))
            b = g['bandas'][GR.CURTOS[var]][:, 1, 4]
            faltam += sum(1 for d in s.dia.tolist() if d0 <= d < d0 + 31 and d not in prev and not math.isnan(b[d - d0]))
            quantos += sum(1 for d in prev if d0 <= d < d0 + 31)
            pior = max([pior] + [abs(float(b[d - d0]) - v) for d, v in prev.items() if d0 <= d < d0 + 31])
        confere(f'{nome}: o valor no ponto é o da grade no mesmo lugar, e só falta onde a grade também não tem', pior < 2e-3
                and faltam == 0 and quantos > 15 and list(r['erros']) == ['ALVO', 'OUTRO'] and
                (var != P or max(prev.values()) > 1), (pior, faltam, quantos))


def t_satelite_no_ponto():
    rg = regras()
    cad, _g, _a, _e = rede(rg)
    rng = np.random.default_rng(1)
    dias = np.arange(date(1980, 12, 1).toordinal(), date(1981, 2, 28).toordinal() + 1)
    grade, alvo, sat = {}, {}, {}
    for i, c in enumerate(cad):
        v = np.maximum(0, rng.normal(2, 3, len(dias)))
        (alvo if c['estação'] == 'ALVO' else grade)[('R', c['estação'], P)] = serie(dias, v)
        tem = dias > date(1981, 1, 1).toordinal()
        tem[-3:] = False                                                      # depois da última imagem (PS-1)
        sat[c['estação']] = serie(dias[tem], (v * 0.8 + rng.normal(0.5, 0.5, len(dias)))[tem])
    com, sem = (KR.candidatos(rg, P, satélite=x)[0] for x in (True, False))
    e_sem, e_sat = ({'nome': n, 'método': 'krigagem', 'candidato': c} for n, c in (('krigagem', sem), ('satélite', com)))
    r0 = PO.prever(grade, alvo, cad, {'sem_satélite': e_sem, 'satélite': None}, P, rg, {'CHIRPS': sat})
    r1 = PO.prever(grade, alvo, cad, {'sem_satélite': e_sem, 'satélite': e_sat}, P, rg, {'CHIRPS': sat})
    iguais = np.isclose(r0['erros']['ALVO'][1], r1['erros']['ALVO'][1], rtol=0, atol=1e-12)
    esperado = (dias <= date(1981, 1, 1).toordinal()) | (dias > dias[-4])
    confere('PS-1: o método sem satélite até 01/01/1981 e depois da última imagem; o satélite nos outros dias',
            np.array_equal(iguais, esperado) and len(r1['dias_sem_satélite']['ALVO']) == 4, (iguais.sum(), esperado.sum(), r1['dias_sem_satélite']))


def t_bordas():
    rg = regras()
    cad, grade, alvo, _e = rede(rg)
    esc = {'sem_satélite': {'nome': 'referência', 'método': 'ADW', 'candidato': {'variável': P}}, 'satélite': None}
    r = PO.prever(grade, {}, cad, esc, P, rg, None)
    confere('sem alvo: nada', r['erros'] == {} and r['da_referência'] == 0 and r['dias_sem_satélite'] == {}, r)
    perto = dict(cad[0], estação='VIZ', latitude=cad[0]['latitude'] + 0.002)
    k = ('R', 'VIZ', P)
    s = grade[('R', 'E00', P)]
    idw = {'sem_satélite': dict(esc['sem_satélite'], método='IDW'), 'satélite': None}
    r = PO.prever(grade, {k: s, ('R', 'ALVO', P): alvo[('R', 'ALVO', P)]}, cad + [perto], idw, P, rg, None)
    confere('a estação da grade a menos de 1 km do ponto é usada, como na grade', np.abs(r['erros']['VIZ'][1]).max() < 0.5,
            np.abs(r['erros']['VIZ'][1]).max())
    so = PO.prever(grade, {('R', 'ALVO', P): alvo[('R', 'ALVO', P)]}, cad, idw, P, rg, None)
    confere('um alvo não é vizinho do outro', np.array_equal(so['erros']['ALVO'][1], r['erros']['ALVO'][1]))
    try:
        PO.prever(grade, {('R', 'E00', P): s}, cad, esc, P, rg, None)
        confere('alvo que está na grade: erro', False)
    except ValueError as e:
        confere('alvo que está na grade: erro', 'E00' in str(e), e)


# ------------------------------------------------------------------------------------------ métricas do autor
def t_metricas():
    o = np.array([0.0, 0.0, 1.0, 5.0, 20.0, 0.5, 0.6, 0.0])
    s = np.array([0.0, 0.6, 2.0, 4.0, 12.0, 0.7, 0.4, 0.0])
    m = MA.metricas(o, s, P)
    d = s - o
    confere('viés, RMSE, MAE e R', np.allclose([m['viés'], m['RMSE'], m['MAE'], m['R']],
            [d.mean(), math.sqrt((d ** 2).mean()), np.abs(d).mean(), np.corrcoef(o, s)[0, 1]]), m)
    confere('viés em %', math.isclose(m['viés %'], 100 * d.sum() / o.sum()), m)
    confere('CRE = Σ(o − s)² / Σ(o − média de o)²', math.isclose(m['CRE'], (d ** 2).sum() / ((o - o.mean()) ** 2).sum()), m)
    # chuvoso > 0,5 mm: medido em 1, 5, 20 e 0,6; previsto em 0,6; 2; 4; 12 e 0,7: 3 acertos, 2 alarmes, 1 perda, 2 secos
    confere('PC e CSI, com dia chuvoso acima de 0,5 mm', math.isclose(m['PC'], 5 / 8) and math.isclose(m['CSI'], 3 / 6), m)
    lim = np.percentile(o, 95)
    a, b, c = ((o > lim) & (s > lim)).sum(), ((o <= lim) & (s > lim)).sum(), ((o > lim) & (s <= lim)).sum()
    confere('CSIH: acima do percentil 95 do medido', math.isclose(m['CSIH'], a / (a + b + c)), m)
    seco = np.r_[np.zeros(90), np.arange(1.0, 11.0)]                       # p95 de todos os dias = 5,05; só dos chuvosos, 9,55
    confere('CSIH: o percentil é de todos os dias', math.isclose(MA.metricas(seco, np.where(seco == 6, 5.0, seco), P)['CSIH'], 4 / 5))
    t = np.arange(100.0)
    confere('CSIL: o percentil 5 é o padrão (Xavier et al. 2016, eq. 15; nº 492)', MA.PERCENTIL_BAIXO == 5.0
            and math.isclose(MA.metricas(t, t + 1, TX)['CSIL'], 4 / 5))
    confere('CSIL: abaixo do percentil baixo do medido', math.isclose(MA.metricas(t, t, TX, percentil_baixo=5)['CSIL'], 1.0)
            and math.isclose(MA.metricas(t, t + 1, TX, percentil_baixo=5)['CSIL'], 4 / 5))
    confere('PC e CSI só na precipitação', MA.metricas(t, t, TX)['PC'] is None and MA.metricas(t, t, TX)['CSI'] is None)
    m = MA.metricas(np.zeros(5), np.zeros(5), P)
    confere('sem variação: R, CRE, CSI e viés em % ficam vazios, sem erro', m['R'] is None and m['CRE'] is None and m['CSI'] is None
            and m['viés %'] is None and m['PC'] == 1.0 and m['RMSE'] == 0.0, m)


# ------------------------------------------------------------------------------------------ séries curtas (CT-1)
def t_tabela():
    d = lambda a, m, x: date(a, m, x).toordinal()                                      # noqa: E731
    dias = np.array([d(1990, 12, 30), d(1990, 12, 31), d(1991, 1, 1), d(1991, 1, 2), d(2025, 12, 31), d(2026, 1, 1)], np.int32)
    curtas = {('R', 'A', P): serie(dias, [0, 2, 4, 6, 8, 99]), ('R', 'B', P): serie(dias[2:4], [1, 3]),
              ('R', 'C', P): serie(dias[:1], [5])}
    cad = [{'estação': 'A', 'região': 'Sul'}, {'estação': 'B', 'região': 'Sul'}, {'estação': 'C', 'região': 'Norte'}]
    erros = {'A': (dias, np.array([1, 1, -1, 0, 2, 50.0])), 'B': (dias[2:4], np.array([0.5, 0.5]))}
    t = SC.tabela(curtas, erros, cad, P, {'A': np.array([d(1991, 1, 1), d(2026, 1, 1)])})
    x = {(r['região'], r['período']): r for r in t}
    confere('uma linha por região e período com dado', sorted(x) == [('Norte', '1961–1990'), ('Sul', '1961–1990'), ('Sul', '1991–2025')],
            sorted(x))
    a, b = x[('Sul', '1991–2025')], x[('Sul', '1961–1990')]
    confere('estações e dias; 2026 fica fora', (a['estações'], a['dias']) == (2, 5) and (b['estações'], b['dias']) == (1, 2)
            and (a['dias_sem_satélite'], b['dias_sem_satélite']) == (1, 0), (a, b))
    confere('todos os dias juntos', math.isclose(a['viés'], (-1 + 0 + 2 + 0.5 + 0.5) / 5), a)
    n = x[('Norte', '1961–1990')]
    confere('estação sem previsão: contada, sem métrica', n['estações'] == 0 and n['dias'] == 0 and n['dias_sem_previsão'] == 1
            and n['RMSE'] is None, n)


def t_trocas():
    """[24/12/2026] CT-1 com o tratamento individual (F-1): a série curta em pixel trocado é prevista pelo método dele, naquele período."""
    rg = regras()
    cad, grade, alvo, _era = rede(rg)
    fase = {'séries_da_grade': grade, 'séries_curtas': alvo, 'cadastro': cad}
    um = lambda m: {'sem_satélite': {'nome': m, 'método': m, 'candidato': {'variável': TX}}, 'satélite': None}                   # noqa: E731
    a, b = um('IDW com altitude'), um('IDW')
    col, lin = SC.PX.pixel(cad[-1]['latitude'], cad[-1]['longitude'], rg)
    dentro = np.zeros((int(rg['pixel']['linhas']), int(rg['pixel']['colunas'])), bool)
    dentro[lin, col] = True
    troca = lambda m, var=TX, anos=(1991, 2025): {**b['sem_satélite'], 'variável': var, 'anos': anos, 'máscara': m}                              # noqa: E731
    faz = lambda e, t=(): {x['período']: x for x in SC.calcular(fase, e, TX, rg, trocas=t)}                                       # noqa: E731
    na, nb, com = faz(a), faz(b), faz(a, [troca(dentro)])
    confere('F-1: no período da troca, o método do pixel; no outro, o nacional', set(na) == {'1991–2025'} and com == nb != na and
            faz(a, [troca(dentro, anos=(1961, 1990))]) == na, (na, nb, com))
    confere('F-1: troca noutro pixel ou noutra variável não muda nada', faz(a, [troca(~dentro)]) == na == faz(a, [troca(dentro, P)]))


def t_encadeamento():
    ent = TF.base()
    dias = sorted({l['data'] for l in ent['diario'] if l['estação'] == 'E03' and l['variável'] == P})[:200]
    ent['diario'] = [l for l in ent['diario'] if l['estação'] != 'E03' or l['variável'] != P or l['data'] in dias]
    out = V.fase1(TF.volume(ent), TF.REGRAS, completa=True, até_dobras=True)
    c = out.get('séries_curtas')
    confere('a curta sai à parte, com os dias aprovados', c is not None and {k[1:] for k in c} <= {
            (x['estação'], x['variável']) for x in out['etapas']['tamanho_mínimo'] if not x['entra_na_grade']
            and x['estação'] != 'G1'} and [0 < len(s.dia) <= 200 for k, s in c.items() if k[1:] == ('E03', P)] == [True], c and list(c))
    confere('e não está na grade nem no limpo', not any(k[1:] == ('E03', P) for k in out['limpo']))
    ent2 = TF.base()
    dias = sorted({l['data'] for l in ent2['diario'] if l['estação'] == 'G1'})[:200]
    ent2['diario'] = [l for l in ent2['diario'] if l['estação'] != 'G1' or l['data'] in dias]
    out = V.fase1(TF.volume(ent2), TF.REGRAS, completa=True, até_dobras=True)
    confere('a guardada curta continua na rede guardada, e não aqui', not any(k[1] == 'G1' for k in out['séries_curtas'])
            and any(k[1] == 'G1' for k in out['limpo']))


def main():
    for t in (t_metricas, t_tabela, t_bordas, t_satelite_no_ponto, t_trocas, t_encadeamento, t_igual_a_grade):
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
