"""Dados inventados: as unidades da parte B da comparação SAB_V1 × SAB_V2 (medidas_b_d39.py). Lê do repositório só as listas de bacias, de células e a vazão guardada; nenhum
valor do SAB_V2. Sem rede e sem Earth Engine. Rodar: python3 -B pesquisa/sab_v2/teste_medidas_b_d39.py"""
import calendar
import copy
import csv
import os
import sys
import tempfile
import types
from datetime import date

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import comparacao_v1_v2_d39 as C  # noqa: E402
import medidas_b_d39 as B  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

OK, FALHAS = [0], [0]
REGRAS = copy.deepcopy(RG.regras())
N, O, P = (float(REGRAS['pixel'][k]) for k in ('origem_norte', 'origem_oeste', 'passo'))
PEQ = copy.deepcopy(REGRAS)
PEQ['pixel'].update(linhas=4, colunas=5)
NOME = 'umidade volumétrica do solo 0–5 cm'


def confere(nome, cond, extra=''):
    OK[0] += bool(cond)
    if not cond:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:500])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        return confere(nome, trecho in str(e), e)
    confere(nome, False, 'sem erro')


def caixa(l0, l1, c0, c1):
    a = [[O + c0 * P, N - l0 * P], [O + c1 * P, N - l0 * P], [O + c1 * P, N - l1 * P], [O + c0 * P, N - l1 * P]]
    return {'type': 'Polygon', 'coordinates': [a + a[:1]]}


def totais(meses, mascara, **valores):
    """O npz da montagem, inventado: {v1_pr: mm no mês...}; todos os dias com valor."""
    n = int(mascara.sum())
    dias = np.array([calendar.monthrange(*x)[1] for x in meses])
    t = {'meses': np.array(meses), 'pixels': np.argwhere(mascara)}
    for v in ('v1', 'v2'):
        for b in ('pr', 'mrros', 'mrrob', 'evspsbl'):
            t[f'{v}_{b}'] = np.full((len(meses), n), float(valores.get(f'{v}_{b}', valores.get(b, 0.0))))
            t[f'n_{v}_{b}'] = np.repeat(dias[:, None], n, 1).astype(np.int8)
    return t


def meses_de(a0, a1):
    return [(a, m) for a in range(a0, a1 + 1) for m in range(1, 13)]


def t_bacias():
    m = np.ones((4, 5), bool)
    m[3] = False
    meses = [(2000, 1), (2000, 2)]
    t = totais(meses, m, v1_mrros=10, v1_mrrob=20, v2_mrros=11, v2_mrrob=22, evspsbl=50, v1_pr=90, v2_pr=95)
    t['v1_mrros'][:, 1] = 40                                                           # pixel (0, 1)
    r = B.bacias_por_mes(t, [('A', caixa(0, 1, 0, 1.5))], PEQ)['A']
    confere('média pela fração do pixel dentro da bacia', np.allclose(r['q_v1'], (30 * 1 + 60 * 0.5) / 1.5) and np.allclose(r['q_v2'], 33), r)
    confere('precipitação e evapotranspiração', np.allclose(r['pr_v1'], 90) and np.allclose(r['pr_v2'], 95) and np.allclose(r['et_v1'], 50))
    t['n_v2_mrrob'][1, 0] -= 1                                                         # falta 1 dia no SAB_V2, em 1 dos 10 pixels
    r = B.bacias_por_mes(t, [('A', caixa(0, 2, 0, 5)), ('B', caixa(0, 1, 0, 5))], PEQ)
    confere('pixel sem um dia sai dos dois; 90% da bacia ainda vale', np.allclose(r['A']['q_v1'][1], (8 * 30 + 60) / 9) and np.allclose(r['A']['q_v2'], 33), r['A'])
    confere('com menos de 90%, o mês sai dos dois', np.isnan(r['B']['q_v1'][1]) and np.isnan(r['B']['q_v2'][1]) and np.isfinite(r['B']['q_v1'][0]) and np.isfinite(r['B']['et_v1'][1]))
    t['n_v2_mrrob'][1, 0] += 1
    t['n_v1_mrros'][0, 0] -= 1
    t['n_v1_pr'][1, 0] -= 1
    r = B.bacias_por_mes(t, [('B', caixa(0, 1, 0, 5))], PEQ)
    confere('dia que falta no V1: idem; e a evapotranspiração pede também a precipitação', np.isnan(r['B']['q_v2'][0]) and np.isfinite(r['B']['q_v2'][1]) and np.isnan(r['B']['et_v2'][1])
            and np.isfinite(r['B']['et_v2'][0]))
    r = B.bacias_por_mes(t, [('D', caixa(1, 3.3, 0, 5)), ('E', caixa(1, 3.2, 0, 5))], PEQ)
    confere('cobertura de 87% não vale; de 91% vale', np.isnan(r['D']['q_v1'][1]) and np.isfinite(r['E']['q_v1'][1]), r)
    r = B.bacias_por_mes(t, [('A', caixa(2, 4, 0, 5))], PEQ)['A']
    confere('o que está fora da máscara conta como falta', np.isnan(r['q_v1']).all())
    erro('bacia fora da grade: para', lambda: B.bacias_por_mes(t, [('Z', caixa(50, 51, 0, 1))], PEQ), 'fora da grade')


def info(*ids):
    return {i: {'lat': -10.0 - 3 * k, 'lon': -50.0, 'região': 'Norte', 'clima': 'úmido'} for k, i in enumerate(ids)}


def linha(L, periodo, analise='decide', recorte='Brasil', metrica='|viés| %'):
    return next(x for x in L if (x['período'], x['análise'], x['recorte'], x['métrica']) == (periodo, analise, recorte, metrica))


def t_escoamento():
    meses = meses_de(1961, 2025)
    n, ids = len(meses), [f'b{i}' for i in range(12)]
    por = {i: {'q_v1': np.full(n, 80.0), 'q_v2': np.full(n, 95.0)} for i in ids}
    vazao = {(i, a, m): 100.0 for i in ids for a, m in meses if a <= 1979 or 1981 <= a <= 2018}
    vazao.update({(i, 2020 + k // 12, k % 12 + 1): 100.0 for i in ids[:11] for k in range(35 if i == 'b0' else 36)})
    us = B.unidades_escoamento(por, meses, vazao, info(*ids), {'b11'})
    L = C.parte_b('escoamento total', us)
    x = linha(L, '1981–2018')
    confere('viés plantado: 20% no V1, 5% no V2', abs(x['valor_v1'] - 20) < 1e-9 and abs(x['valor_v2'] - 5) < 1e-9 and x['n'] == 11, x)
    confere('a bacia de ajuste do R2A sai só como leitura', linha(L, '1981–2018', 'só leitura (bacias de ajuste do R2A)')['n'] == 1)
    confere('mínimo de 36 meses: 35 não entram, 36 entram', linha(L, '2019–2025')['n'] == 10, linha(L, '2019–2025'))
    confere('e a mesma bacia segue nos outros períodos', linha(L, '1961–1979')['n'] == 11)
    por['b1']['q_v2'][12] = np.nan
    s = B.unidades_escoamento(por, meses, {('b1', 1961, m): 1.0 for m in range(1, 13)} | {('b1', 1962 + k // 12, k % 12 + 1): 1.0 for k in range(24)}, info(*ids), set())[1]
    confere('o mês sem um dos dois não conta para o mínimo', np.isnan(s['obs']).all())


def t_evapotranspiracao():
    meses = meses_de(1961, 2025)
    h = B.anos_hidrologicos(meses, np.arange(len(meses)))
    confere('ano hidrológico: outubro a setembro, pelo ano em que termina, só com 12 meses', min(h) == 1962 and max(h) == 2025 and h[1962] == sum(range(9, 21)), (min(h), max(h)))
    v = np.arange(len(meses), dtype=float)
    v[15] = np.nan
    confere('sem um mês, o ano sai', 1962 not in B.anos_hidrologicos(meses, v) and 1963 in B.anos_hidrologicos(meses, v))
    n, ids = len(meses), [f'b{i}' for i in range(12)]
    por = {i: {'et_v1': np.full(n, 60.0), 'et_v2': np.full(n, 75.0), 'pr_v1': np.full(n, 130.0), 'pr_v2': np.full(n, 125.0)} for i in ids}
    vazao = {(i, a, m): 50.0 for i in ids for a, m in meses if (a, m) != (2018, 12)}
    vazao.update({('b2', a, m): 200.0 for a, m in meses if (2000, 10) <= (a, m) <= (2001, 9)})          # um ano só; os outros ficam
    vazao.update({('b0', a, m): 200.0 for a, m in meses})                              # vazão maior que a precipitação
    vazao = {k: q for k, q in vazao.items() if not (k[0] == 'b1' and k[1] >= 2021 and k[1:] > (2021, 9))}
    gleam = {(i, a, m): 60.0 for i in ids for a, m in meses if 1980 <= a <= 2018 and (i != 'b3' or a <= 1982)}
    L = C.parte_b('evapotranspiração real', B.unidades_evapotranspiracao(por, meses, vazao, gleam, info(*ids)))
    x = linha(L, '1981–2018')
    confere('balanço com a precipitação do V1: 80 mm por mês', abs(x['valor_v1'] - 25) < 1e-9 and abs(x['valor_v2'] - 6.25) < 1e-9 and x['n'] == 11, x)
    confere('o ano com balanço de 0 ou menos sai, e os outros da bacia ficam', x['n'] == 11)
    u = next(u for u in B.unidades_evapotranspiracao(por, meses, vazao, gleam, info(*ids)) if u['id'] == 'b2')
    confere('só o ano negativo fica vazio', [date.fromordinal(int(d)).year for d, o in zip(u['datas'], u['obs']) if np.isnan(o)] == [2001, 2019], u['obs'])
    y = linha(L, '1981–2018', 'só leitura (balanço com a precipitação do SAB_V2)')
    confere('com a precipitação do V2, só leitura: 75 mm por mês', abs(y['valor_v1'] - 20) < 1e-9 and abs(y['valor_v2']) < 1e-9, y)
    confere('o mínimo vale também na leitura ao lado', linha(L, '1981–2018', 'só leitura (GLEAM)')['n'] == 11, linha(L, '1981–2018', 'só leitura (GLEAM)'))
    confere('GLEAM só até 2018', linha(L, '1981–2018', 'só leitura (GLEAM)')['valor_v1'] == 0 and linha(L, '2020–2025', 'só leitura (GLEAM)')['classe'] == 'sem dado')
    confere('mínimo de 3 anos hidrológicos: 2 não entram', linha(L, '2020–2025')['n'] == 10, linha(L, '2020–2025'))


def t_solo():
    m = np.ones((391, 452), bool)
    m[:, :40] = False
    inf, idx = B.celulas(m, REGRAS)
    confere('7.841 células, com região e clima do D37', len(inf) == 7841 and idx.shape == (7841, 9) and {c['região'] for c in inf} == set(C.REGIOES) and {c['clima'] for c in inf} <= set(C.CLIMAS))
    pix = np.argwhere(m)
    k = next(i for i in range(7841) if (idx[i] >= 0).all())
    la, lo = N - (pix[idx[k]][:, 0] + 0.5) * P, O + (pix[idx[k]][:, 1] + 0.5) * P
    confere('os 9 pixels são os da célula: o centro bate', abs(la.mean() - inf[k]['lat']) < 0.003 and abs(lo.mean() - inf[k]['lon']) < 0.003 and np.ptp(la) < 0.21, (la.mean(), inf[k]))
    confere('nenhum pixel em duas células', len(np.unique(idx[idx >= 0])) == (idx >= 0).sum())
    desl = copy.deepcopy(REGRAS)
    desl['pixel']['origem_oeste'] += 0.03
    erro('grade que não casa com as células: para', lambda: B.celulas(m, desl), 'não cai nos pixels')
    ix = np.array([np.arange(9), [*range(9, 13), *[-1] * 5]])
    v1, v2 = np.full(13, 0.30), np.full(13, 0.26)
    med = {'smap3': np.full(13, 0.25), 'smap4': np.full(13, 0.2), 'era5': np.full(13, 0.4)}
    med['smap3'][:4] = np.nan
    v1[:4], med['smap4'][8] = 0.9, np.nan                                              # os 4 primeiros não podem entrar
    d = B.solo_do_dia(v1, v2, med, ix)
    confere('só os pixels com os três; 5 bastam; a outra medida com 4 fica vazia', d.dtype == np.int16 and d[0].tolist() == [3000, 2600, 2500, B.SEM, 4000], d)
    confere('célula com 4 pixels: vazia', (d[1] == B.SEM).all())
    med['era5'][:5] = 7.0
    confere('valor de modelo fora da faixa sai, sem parar', B.solo_do_dia(v1, v2, med, ix)[0].tolist() == [3000, 2600, 2500, B.SEM, B.SEM])
    erro('SAB fora da faixa: para', lambda: B.solo_do_dia(v1 + 1, v2, med, ix), 'fora de 0 a 1')
    med['smap3'][4] = np.nan
    confere('4 pixels com o SMAP: vazia', (B.solo_do_dia(v1, v2, med, ix)[0] == B.SEM).all())
    dias = [B.INICIO_SMAP.toordinal() + k for k in range(120)]
    s = np.full((120, 12, 5), B.SEM, np.int16)
    s[:, :] = [3000, 2600, 2500, 2000, 4000]
    s[99:, 0] = B.SEM
    s[100:, 1] = B.SEM
    s[99:, 2, 3] = B.SEM
    us = B.unidades_solo(dias, s, [{'id': i, 'lat': -10.0 - 3 * i, 'lon': -50.0, 'região': 'Norte', 'clima': 'úmido'} for i in range(12)])
    x = linha(C.parte_b(NOME, us), '2015–2025', metrica='|viés| (unidade)')
    confere('viés plantado e mínimo de 100 dias', abs(x['valor_v1'] - 0.05) < 1e-9 and abs(x['valor_v2'] - 0.01) < 1e-9 and x['n'] == 11, x)
    L = C.parte_b(NOME, us)
    a, b = (linha(L, '2015–2025', f'só leitura ({q})', metrica='|viés| (unidade)') for q in ('SMAP L4', 'ERA5-Land'))
    confere('SMAP L4 e ERA5-Land, cada um no seu, e o mínimo vale neles', abs(a['valor_v1'] - 0.10) < 1e-9 and abs(b['valor_v1'] - 0.10) < 1e-9 and abs(a['valor_v2'] - 0.06) < 1e-9
            and abs(b['valor_v2'] - 0.14) < 1e-9 and a['n'] == 10 and b['n'] == 11, (a, b))

    class Img:
        def __getattr__(self, n):
            return lambda *a, **k: pedidos.append((n, a)) or self
    pedidos, i = [], Img()
    ee = types.SimpleNamespace(ImageCollection=lambda c: pedidos.append(('coleção', c)) or i, Image=type('I', (), {'__new__': lambda c, *a: i, 'cat': staticmethod(lambda x: i),
                               'constant': staticmethod(lambda x: i)}), Algorithms=types.SimpleNamespace(If=lambda *a: i))
    le = B.leitor_do_solo(types.SimpleNamespace(ee=ee, _pixels=lambda img, nomes: {n: np.zeros(2) for n in nomes}))
    confere('antes de 31/03/2015 e depois de 2025, não lê', le(date(2015, 3, 30)) is None and le(date(2026, 1, 1)) is None and not pedidos)
    confere('o último dia é 31/12/2025', B.FIM_SMAP == date(2025, 12, 31) and le(date(2025, 12, 31)) is not None)
    pedidos.clear()
    r = le(date(2015, 3, 31))
    confere('lê as três medidas do dia', set(r) == {'smap3', 'smap4', 'era5'} and ('filterDate', ('2015-03-31', '2015-04-01')) in pedidos
            and [p[1] for p in pedidos if p[0] == 'coleção'] == ['NASA/SMAP/SPL3SMP_E/006', 'NASA/SMAP/SPL4SMGP/008', 'ECMWF/ERA5_LAND/DAILY_AGGR'])
    confere('as bandas: a passagem da manhã, a superfície do L4 e a 1ª camada', [p[1][0] for p in pedidos if p[0] == 'select']
            == [['soil_moisture_am'], ['sm_surface'], ['volumetric_soil_water_layer_1']], [p for p in pedidos if p[0] == 'select'])


def t_arquivos():
    """Os arquivos do repositório que a conta vai ler: só o formato e os anos, nenhum resultado."""
    v = B.ler_vazao()
    anos = {k[1] for k in v}
    confere('vazão guardada: 1960 a 2025, sem mês repetido', anos == set(range(1960, 2026)), sorted(anos))
    m = np.ones((391, 452), bool)
    regiao, clima = np.full(m.shape, 'Norte', object), np.full(m.shape, 'úmido', object)
    regiao[200:] = 'Sul'
    tabela = os.path.join(B.PESQ, 'dados', 'camels', 'bacias.csv')
    p = B.postos(tabela, m, regiao, clima, REGRAS)
    confere('512 bacias, cada uma com posto, região e clima', len(p) == 512 and all(x['região'] == ('Sul' if (N - x['lat']) / P > 200 else 'Norte') for x in p.values()))
    so_um = np.zeros(m.shape, bool)
    so_um[300, 300] = True
    dois = np.zeros(m.shape, bool)
    dois[300, 200] = dois[291, 209] = True                                            # a 24°S, 1° de longitude é menor: o cosseno decide
    r2 = np.full(m.shape, 'Norte', object)
    r2[291, 209] = 'Sul'
    with tempfile.TemporaryDirectory() as d:
        cam = os.path.join(d, 'p.csv')
        with open(cam, 'w', encoding='utf-8') as f:
            f.write(f'gauge_id,gauge_lat,gauge_lon\nX,{N - 300.5 * P},{O + 209.9 * P}\n')
        q = B.postos(cam, dois, r2, clima, REGRAS)['X']
    confere('o mais perto em distância, com o cosseno', q['região'] == 'Norte', q)
    confere('posto fora da máscara: o pixel mais perto', {x['região'] for x in B.postos(tabela, so_um, regiao, clima, REGRAS).values()} == {'Sul'})
    with tempfile.TemporaryDirectory() as d:
        cam = os.path.join(d, 'x.csv')
        with open(cam, 'w', encoding='utf-8') as f:
            csv.writer(f).writerows([['id', 'ano', 'mes', 'q'], ['1', 2000, 1, 3], ['1', 2000, 1, 4]])
        erro('mês repetido na vazão: para', lambda: B.ler_mensal(cam, 'q'), 'duas vezes')


def t_tudo():
    """As três variáveis juntas, com uma bacia só."""
    m = np.ones((4, 5), bool)
    meses = meses_de(1961, 2025)
    t = totais(meses, m, v1_mrros=20, v1_mrrob=20, v2_mrros=25, v2_mrrob=25, v1_evspsbl=60, v2_evspsbl=50, pr=100)
    with tempfile.TemporaryDirectory() as d:
        tab = os.path.join(d, 'b.csv')
        with open(tab, 'w', encoding='utf-8') as f:
            f.write(f'gauge_id,gauge_lat,gauge_lon\nA,{N - P},{O + P}\n')
        L, k = B.comparacao_b(t, [('A', caixa(0, 2, 0, 2))], tab, [], m, np.full(m.shape, 'Sul', object), np.full(m.shape, 'úmido', object), PEQ,
                              vazao={('A', a, x): 50.0 for a, x in meses}, gleam={})
    confere('V2 plantado certo: viés 0', linha(L, '1961–1979')['valor_v2'] == 0 and linha(L, '1961–1979')['valor_v1'] == 20)
    confere('contagem de unidades por período', [(x['variável'], x['com o mínimo, decidem']) for x in k] == [('escoamento total', 1)] * 3 + [('evapotranspiração real', 1)] * 3, k)


if __name__ == '__main__':
    for f in (t_bacias, t_escoamento, t_evapotranspiracao, t_solo, t_arquivos, t_tudo):
        f()
    print(f'RESULTADO: {OK[0]} OK, {FALHAS[0]} falhas')
    sys.exit(bool(FALHAS[0]))
