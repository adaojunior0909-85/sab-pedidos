"""Teste dos mapas e das séries do R2A (mapas_r2a_d39.py), só com dados inventados e um Earth Engine de mentira.
Rodar: python3 -I -B pesquisa/sab_v2/teste_mapas_r2a_d39.py"""
import gzip
import os
import sys
import tempfile

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'solo'))

import agua_solo_v2 as AS  # noqa: E402
import mapas_r2a_d39 as R  # noqa: E402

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


# grade inventada de 4 × 5 pixels de 0,1°, com o canto noroeste em (-50, -10)
RG = {'pixel': {'linhas': 4, 'colunas': 5, 'passo': 0.1, 'origem_norte': -10.0, 'origem_oeste': -50.0}}


def caixa(o, s, l, n):
    return [[o, s], [l, s], [l, n], [o, n], [o, s]]


def t_porosidade():
    from d13_analise import porosidade as d13
    rng = np.random.default_rng(1)
    S, C = rng.random(50), rng.random(50) * 0.5
    confere('a mesma fórmula do D13', np.allclose(R.porosidade(S, C), d13(S, C), rtol=0, atol=1e-12))

    class L:
        def textura(self, lats, lons):
            self.pontos = list(zip(np.round(lats, 4), np.round(lons, 4)))
            a = np.full(len(lats), 40.0)
            a[-1] = np.nan
            return a, np.full(len(lats), 20.0)
    m = np.zeros((4, 5), bool)
    m[0, 0] = m[1, 2] = m[3, 4] = True
    leitor = L()
    p, c = R.mapa_porosidade(leitor, m, RG)
    confere('pontos no centro de cada pixel da máscara', leitor.pontos == [(-10.05, -49.95), (-10.15, -49.75), (-10.35, -49.55)], leitor.pontos)
    confere('valor dentro, vazio fora, e o sem textura contado', abs(p[0, 0] - float(d13(0.4, 0.2))) < 1e-12 and np.isnan(p[0, 1])
            and np.isnan(p[3, 4]) and c['sem_textura'] == 1, (p, c))


def t_regiao():
    guarda = R.M.regiao_dos_pixels, R.M.regiao_pela_malha
    m = np.array([[True, False], [True, True]])
    est = np.array([['Sul', None], ['Norte', 'Sul']], object)
    R.M.regiao_dos_pixels = lambda mascara, cadastro, regras: est
    R.M.regiao_pela_malha = lambda mascara, arq, sha, pela, regras: (pela, {'pixels_fora_de_todos_os_estados': 0})
    try:
        r, _c = R.mapa_regiao(m, [], {}, 'uf.zip', 'x')
    finally:
        R.M.regiao_dos_pixels, R.M.regiao_pela_malha = guarda
    confere("fora da máscara a região é '' (como o agua_solo_v2 pede), e não None", r.tolist() == [['Sul', ''], ['Norte', 'Sul']], r)


def t_fracao():
    p, f = R.fracao_dos_pixels({'type': 'Polygon', 'coordinates': [caixa(-50.0, -10.1, -49.75, -10.0)]}, RG)
    confere('dois pixels inteiros e meio terceiro', p.tolist() == [0, 1, 2] and np.allclose(f, [1, 1, 0.5]), (p, f))
    p, f = R.fracao_dos_pixels({'type': 'Polygon', 'coordinates': [caixa(-50.0, -10.2, -49.8, -10.0), caixa(-49.9, -10.1, -49.8, -10.0)]}, RG)
    confere('buraco fica de fora', p.tolist() == [0, 5, 6] and np.allclose(f, 1), (p, f))
    p, f = R.fracao_dos_pixels({'type': 'MultiPolygon', 'coordinates': [[caixa(-50.0, -10.1, -49.9, -10.0)],
                                                                        [caixa(-49.6, -10.4, -49.5, -10.3)]]}, RG)
    confere('duas partes', p.tolist() == [0, 19] and np.allclose(f, 1), (p, f))
    p, _f = R.fracao_dos_pixels({'type': 'Polygon', 'coordinates': [caixa(0, 0, 1, 1)]}, RG)
    confere('fora da grade: nenhum pixel', len(p) == 0, p)


def entradas(anos, falta=None):
    rng = np.random.default_rng(2)
    base = {(a, m): 10 + 90 * rng.random((4, 5)) for a in anos for m in range(1, 13)}
    if falta:
        a, m, lin, col = falta
        base[(a, m)][lin, col] = np.nan

    class L:
        def ssro_mes(self, a, m):
            return base[(a, m)]

        def fator(self, m):
            return np.full((4, 5), 0.2 + 0.2 * m)                  # de 0,4 a 2,6: o R2 corta em [0,5; 2]
    return L(), base


def t_series():
    anos = (1961, 1962)
    leitor, base = entradas(anos)
    bacias = [('A', {'type': 'Polygon', 'coordinates': [caixa(-50.0, -10.1, -49.75, -10.0)]})]
    reg, ia = {'A': 'parnaiba'}, np.full((4, 5), 0.8)
    ssro = np.array([base[(a, m)][0, :3] for a in anos for m in range(1, 13)])
    fat = np.clip(0.2 + 0.2 * np.arange(1, 13), 0.5, 2.0)
    r2 = ssro @ [0.4, 0.4, 0.2] * np.tile(fat, 2)
    d11 = {('A', a, m): (5.0, 3.0, float(r2[12 * i + m - 1])) for i, a in enumerate(anos) for m in range(1, 13)}
    vazao = {('A', 1961, m): 7.0 for m in range(1, 13)}
    s = R.series_das_bacias(bacias, reg, leitor, ia, RG, d11, vazao, anos=anos)
    b = s[0]
    confere('pesos pela fração da área', np.allclose(b['peso'], [0.4, 0.4, 0.2]) and b['peso_fora'] == 0, b['peso'])
    confere('formas do contrato', b['ssro'].shape == (24, 3) and b['fator'].shape == (12, 3) and b['ia'].shape == (3,)
            and b['região'] == 'parnaiba' and b['mês'].tolist()[:2] == [1, 2] and b['ano'].tolist()[12] == 1962)
    confere('vazão que falta fica vazia', b['q'][0] == 7.0 and np.isnan(b['q'][12]) and b['sup'][0] == 5.0 and b['r0'][0] == 3.0)
    confere('o R2 do agua_solo_v2 sai das séries', np.allclose(AS.subsuperficial(b, None), r2))
    c = R.confere_r2(s)[0]
    confere('conferência do R2: diferença zero', c['meses'] == 24 and c['maior_diferença_mm'] < 1e-9, c)
    d11[('A', 1961, 1)] = (5.0, 3.0, float(r2[0]) + 2.4)
    c = R.confere_r2(R.series_das_bacias(bacias, reg, leitor, ia, RG, d11, vazao, anos=anos))[0]
    confere('conferência do R2: diferença plantada em mm e %', abs(c['maior_diferença_mm'] - 2.4) < 1e-9 and c['diferença_média_mm'] < 0
            and c['diferença_média_%'] < 0, c)
    leitor2, _b = entradas(anos, falta=(1962, 3, 0, 2))
    b = R.series_das_bacias(bacias, reg, leitor2, ia, RG, d11, vazao, anos=anos)[0]
    confere('pixel sem dado num mês sai de todos, e os pesos são refeitos', b['ssro'].shape == (24, 2) and np.allclose(b['peso'], [0.5, 0.5])
            and abs(b['peso_fora'] - 0.2) < 1e-12, b)
    erro('sem o mapa da aridez não sai', lambda: R.series_das_bacias(bacias, reg, leitor, None, RG, d11, vazao, anos=anos), 'passe o mapa')
    erro('pixel sem aridez', lambda: R.series_das_bacias(bacias, reg, leitor, np.zeros((4, 5)), RG, d11, vazao, anos=anos), 'sem a aridez')


def t_contrato_do_teste_do_r2a():
    anos = tuple(range(1961, 1980)) + tuple(range(1981, 1991))
    leitor, _base = entradas(anos)
    bacias = [(f'B{i}', {'type': 'Polygon', 'coordinates': [caixa(-50.0 + 0.1 * i, -10.2, -49.9 + 0.1 * i, -10.0)]}) for i in range(4)]
    reg = {i: 'parana' for i, _g in bacias}
    rng = np.random.default_rng(3)
    d11 = {(i, a, m): (float(5 + 5 * rng.random()), float(3 + 3 * rng.random()), 10.0) for i, _g in bacias for a in anos for m in range(1, 13)}
    vazao = {(i, a, m): float(20 + 60 * rng.random()) for i, _g in bacias for a in anos for m in range(1, 13)}
    s = R.series_das_bacias(bacias, reg, leitor, np.full((4, 5), 1.2), RG, d11, vazao, anos=anos)
    r = AS.testar_r2a(s)
    confere('o testar_r2a aceita as séries', r is not None and len(s) == 4, r)


def t_aridez():
    pr = {a: np.array([[1000.0 + a - 1991, 1.0], [np.nan, 500.0]]) for a in range(1991, 2021)}
    eto = {a: np.array([[2000.0, 0.5], [1000.0, 250.0]]) for a in range(1991, 2021)}
    pedidos = []

    class L:
        def pr_eto_do_ano(self, a):
            pedidos.append(a)
            return pr[a], eto[a]
    ia = R.mapa_aridez(L())
    confere('1991 a 2020, um pedido por ano', pedidos == list(range(1991, 2021)))
    confere('média anual da precipitação ÷ média anual da ETo', abs(ia[0, 0] - 1014.5 / 2000) < 1e-12 and ia[1, 1] == 2.0, ia)
    confere('ETo média anual de no mínimo 1 mm (como no D12)', ia[0, 1] == 1.0, ia)
    confere('pixel sem dado fica vazio', np.isnan(ia[1, 0]), ia)


def t_arquivos():
    d = tempfile.mkdtemp()
    with gzip.open(os.path.join(d, '1961.csv.gz'), 'wt', encoding='utf-8') as f:
        f.write('id,ano,mes,SUP,R0,R1,R2,R3,P\nA,1961,1,1.5,2,3,4,5,6\nA,1961,2,,2,3,4,5,6\n')
    t = R.ler_d11(d)
    confere('CSV do D11', t[('A', 1961, 1)] == (1.5, 2.0, 4.0) and np.isnan(t[('A', 1961, 2)][0]), t)
    v1, v2 = os.path.join(d, 'v1.csv'), os.path.join(d, 'v2.csv')
    with open(v1, 'w', encoding='utf-8') as f:
        f.write('id,ano,mes,q_obs_mm,dias_obs\nA,1981,1,10,31\n')
    with open(v2, 'w', encoding='utf-8') as f:
        f.write('id,ano,mes,q_obs_mm\nA,1961,1,8\n')
    q = R.ler_vazao([v1, v2])
    confere('vazão dos dois períodos', q == {('A', 1981, 1): 10.0, ('A', 1961, 1): 8.0}, q)
    with open(v2, 'w', encoding='utf-8') as f:
        f.write('id,ano,mes,q_obs_mm\nA,1981,1,9\n')
    erro('o mesmo mês com dois valores', lambda: R.ler_vazao([v1, v2]), 'dois valores')
    cam = os.path.join(d, 'x.npz')
    R.grava(cam, a=np.arange(3))
    erro('não regrava', lambda: R.grava(cam, a=np.arange(3)), 'não regravo')


def t_fonte_ee():
    pedidos = []

    class Img:
        def __init__(self, nome=''):
            self.nome = nome

        def __getattr__(self, n):
            return lambda *a, **k: self

    class Pontos:
        def __init__(self, fs):
            self.fs = fs

    class Reducao:
        def __init__(self, fs):
            self.fs = fs

        def getInfo(self):
            return {'features': [{'properties': dict({'i': f['i'], 'argila': 20}, **({} if f['i'] == 2 else {'areia': 40}))} for f in self.fs]}

    class Textura(Img):
        def reduceRegions(self, collection, reducer, scale):
            pedidos.append((len(collection.fs), scale))
            return Reducao(collection.fs)

    class EE:
        Image = type('I', (), {'__new__': lambda cls, o=None: o if isinstance(o, Img) else Img(o), 'cat': staticmethod(lambda x: Textura())})
        FeatureCollection = Pontos
        Feature = staticmethod(lambda g, p: p)
        Geometry = type('G', (), {'Point': staticmethod(lambda x: x)})
        Reducer = type('Rd', (), {'first': staticmethod(lambda: 'first')})
        ImageCollection = staticmethod(lambda nome: type('C', (), {'filterDate': lambda s, a, b: pedidos.append((nome, a, b)) or s,
                                                                   'first': lambda s: Img()})())

        class data:
            @staticmethod
            def computePixels(q):
                pedidos.append(q['grid']['affineTransform']['translateX'])
                z = np.zeros((391, 452), dtype=[('ssro', float)])
                z['ssro'] = 3.0
                z['ssro'][0, 0] = AS.SEM_VALOR
                return z
    sp = type('SP', (), {'CRS': 'EPSG:4326', 'SOLO': 'x'})
    f = R.FonteR2A(EE(), sp)
    a, c = f.textura(np.zeros(5), np.zeros(5), parte=2)
    confere('textura em partes, a 250 m', pedidos == [(2, 250), (2, 250), (1, 250)], pedidos)
    confere('areia e argila em %, vazio onde não há', a[0] == 40 and np.isnan(a[2]) and c[2] == 20, (a, c))
    del pedidos[:]
    x = f.ssro_mes(1970, 12)
    confere('ERA5-Land do mês, na grade do V2', pedidos[0] == (R.ERA5_MES, '1970-12-01', '1971-01-01') and pedidos[1] == AS.TRANSFORM[2], pedidos)
    confere('sem valor vira vazio', np.isnan(x[0, 0]) and x[1, 1] == 3.0)
    erro('aridez sem a área', lambda: f.pr_eto_do_ano(1991), 'passe a área')
    bandas = []

    class Colecao:
        def select(self, b):
            bandas.append(tuple(b))
            return self

        def sum(self):
            return Img()

    def colecao(area, ini, fim):
        bandas.append((area, ini, fim))
        return Colecao()
    sp.colecao = staticmethod(colecao)

    class Dados:
        @staticmethod
        def computePixels(q):
            z = np.zeros((391, 452), dtype=[('pr', float), ('eto', float)])
            z['pr'], z['eto'] = 1500.0, 1200.0
            return z
    ee2 = EE()
    ee2.data = Dados
    pr, eto = R.FonteR2A(ee2, sp, area='BR').pr_eto_do_ano(1991)
    confere('aridez: o ano do SAB_V1 como é entregue (sab_pedido.colecao), precipitação e ETo somadas',
            bandas == [('BR', '1991-01-01', '1992-01-01'), ('pr_mm', 'et_potencial')] and pr[0, 0] == 1500 and eto[0, 0] == 1200, bandas)


for t in (t_porosidade, t_regiao, t_fracao, t_series, t_contrato_do_teste_do_r2a, t_aridez, t_arquivos, t_fonte_ee):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        import traceback
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
