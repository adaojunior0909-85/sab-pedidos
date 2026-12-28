"""Teste do agua_solo_v2.py (as 8 bandas de solo, água e superfície do SAB_V2, 1961–2025), escrito ANTES do código (regra 5). Dados inventados; sem Earth
Engine, sem rede, sem dado real. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_agua_solo_v2.py"""
import os
import shutil
import sys
import tempfile
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np                                                                    # noqa: E402

import agua_solo_v2 as A                                                              # noqa: E402
import montagem_v2 as M                                                               # noqa: E402

FALHAS, OK = [], []
FORMA = (2, 3)
REG = np.array([['Norte', 'Norte', 'Sul'], ['Sul', 'Sul', '']], object)


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:700])


def erro(f, *a, **k):
    try:
        f(*a, **k)
    except A.ErroAguaSolo as e:
        return str(e)
    return ''


def g(x):
    return np.full(FORMA, float(x))


class Fonte:
    """Dois dias de precipitação do ERA5-Land por mês; o resto seco."""
    def __init__(self, **v1):
        self.v1_ = dict({'evspsbl': 3.0, 'tran': 2.0, 'mrros': 1.0, 'mrrob': 0.05, 'tsl': 25.0, 'ts': 28.0, 'sm05': 0.30, 'sm100': 0.35}, **v1)
        self.lidos = []

    def v1(self, d):
        self.lidos.append(d)
        out = {k: g(x) if np.isscalar(x) else np.array(x, float) for k, x in self.v1_.items()}
        out['mrros'] = g(4.0 if d.day <= 2 else 0.0)
        return out

    def era5(self, d):
        return {'pr': g(10.0 if d.day <= 2 else 0.0), 'mrrob': g(2.0)}

    def fator(self, mes):
        return np.array([[0.1, 1.0, 5.0], [0.6, 0.1, 0.1]])


def grade(d):
    return {'pr': g(5.0 if d.day <= 3 else 0.0), 'eto': np.array([[2.0, 4.0, 4.0], [4.0, 4.0, 4.0]]), 'tasmax': g(30), 'tasmin': g(20), 'hurs': g(70), 'u2': g(2),
            'rsds': g(20), 'vpd': g((0.6108 * np.exp(17.27 * 30 / 267.3) + 0.6108 * np.exp(17.27 * 20 / 257.3)) / 2 * 0.3)}        # o da FAO-56 (27/12/2026)


POROSIDADE = np.array([[0.25, 0.4, 0.4], [0.4, 0.4, 0.4]])


def novo(fonte=None, **k):
    return A.Campos(grade, fonte or Fonte(), POROSIDADE, REG, **k)


def t_bandas():
    f = Fonte()
    c = novo(f)
    e = c(date(1999, 5, 2))
    confere('as 8 bandas, com os nomes da montagem', set(e) == set(M.BANDAS_ERA5), set(e))
    confere('E-1: a evapotranspiração real nunca passa da de referência', e['evspsbl'][0, 0] == 2.0 and (e['evspsbl'][0, 1:] == 3.0).all(), e['evspsbl'])
    confere('E-1: a transpiração nunca passa da real', (e['tran'] == 2.0).all(), e['tran'])
    confere('U-1 e T-1: a umidade do solo de 0 a 5 cm fica como está, mesmo acima da porosidade', (e['sm05'] == 0.30).all())
    confere('sem correção: temperaturas e umidade de 0 a 100 cm', (e['tsl'] == 25).all() and (e['ts'] == 28).all() and (e['sm100'] == 0.35).all())
    # E3: k = soma do superficial (8 mm) ÷ soma da precipitação do ERA5-Land (20 mm) = 0,4, vezes a precipitação entregue
    confere('E3: coeficiente do mês vezes a precipitação entregue', np.allclose(e['mrros'], 2.0) and np.allclose(c(date(1999, 5, 9))['mrros'], 0.0), e['mrros'])
    confere('R2: subsuperficial do ERA5-Land vezes o fator entre 0,5 e 2', np.allclose(e['mrrob'], [[1.0, 2.0, 4.0], [1.2, 1.0, 1.0]]), e['mrrob'])
    confere('o mês inteiro é lido uma vez para o coeficiente', f.lidos.count(date(1999, 5, 20)) == 1 and not any(d.month != 5 for d in f.lidos), len(f.lidos))
    muito = Fonte()
    muito.era5 = lambda d: {'pr': g(0.0), 'mrrob': g(np.nan)}
    e = novo(muito)(date(1999, 5, 2))
    confere('E3: nunca acima da precipitação', (e['mrros'] == 5.0).all(), e['mrros'])
    x = Fonte()
    x.v1 = lambda d: dict(Fonte.v1(x, d), mrros=np.array([[np.nan, 1.0, 1.0], [1.0, 1.0, 1.0]]))
    q = novo(x)(date(1999, 5, 2))['mrros']
    confere('E3: sem nenhum dado do SAB_V1 no mês, sem dado, e não 0 mm', np.isnan(q[0, 0]) and not np.isnan(q[0, 1]), q)
    x = Fonte()
    x.era5 = lambda d: {'pr': g(np.nan), 'mrrob': g(2.0)}
    confere('E3: sem a precipitação do ERA5-Land no mês, sem dado', np.isnan(novo(x)(date(1999, 5, 2))['mrros']).all())
    y = A.Campos(lambda d: dict(grade(d), eto=g(2.996)), Fonte(evspsbl=2.9999), POROSIDADE, REG)(date(1999, 5, 2))['evspsbl']
    y2 = A.Campos(lambda d: dict(grade(d), eto=g(2.994)), Fonte(), POROSIDADE, REG)(date(1999, 5, 2))['evspsbl']
    confere('E-1: o corte é no valor gravado, com passo de 0,01 mm', np.allclose(y, 2.9999) and np.allclose(y2, 2.99, atol=1e-9), (y, y2))
    confere('sem o ERA5-Land do dia, o subsuperficial é o do SAB_V1', np.allclose(e['mrrob'], 0.05), e['mrrob'])


def t_negativo_e_vazio():
    x = Fonte(evspsbl=[[-0.2, np.nan, 3.0], [3.0, 3.0, 3.0]], tran=[[0.1, 1.0, np.nan], [1.0, 1.0, 1.0]])
    e = novo(x)(date(1999, 5, 2))
    confere('evapotranspiração real negativa (orvalho) fica, e a transpiração vai a zero, não a negativo', e['evspsbl'][0, 0] == -0.2 and e['tran'][0, 0] == 0.0, e['tran'])
    confere('sem dado continua sem dado', np.isnan(e['evspsbl'][0, 1]) and np.isnan(e['tran'][0, 2]) and e['tran'][0, 1] == 1.0, e['tran'])


def t_contagens():
    c = novo()
    for k in (1, 2, 1):                                                                # o mesmo dia pedido de novo não conta duas vezes
        c(date(1999, 5, k))
    q = {(x['banda'], x['região']): x for x in c.linhas()}
    n = q[('evspsbl', 'Norte')]
    confere('E-1: contagem e viés por região', n['pixels_dia'] == 4 and n['afetados'] == 2 and abs(n['média_antes'] - 3.0) < 1e-9 and abs(n['média_depois'] - 2.5) < 1e-9
            and abs(n['viés'] + 0.5) < 1e-9 and abs(n['viés_%'] + 100 / 6) < 0.06 and n['unidade'] == 'mm/dia', n)
    confere('E-1: onde não corta, zero', q[('evspsbl', 'Sul')]['afetados'] == 0 and q[('evspsbl', 'Sul')]['viés'] == 0, q[('evspsbl', 'Sul')])
    b = q[('evspsbl', 'Brasil')]
    confere('Brasil é a soma das regiões, sem o pixel sem região', b['pixels_dia'] == 10 and b['afetados'] == 2 and q[('evspsbl', 'sem região')]['pixels_dia'] == 2, b)
    t = q[('sm05', 'Norte')]
    confere('T-1: dias acima da porosidade contados, sem mudar o valor', t['afetados'] == 2 and t['viés'] == 0 and 'U0b' in t['aviso'], t)
    confere('transpiração na contagem', ('tran', 'Norte') in q)
    pasta = tempfile.mkdtemp()
    try:
        c.grava(os.path.join(pasta, 'C.csv'))
        confere('contagem em CSV', open(os.path.join(pasta, 'C.csv'), encoding='utf-8').readline().startswith('banda,região,'))
    finally:
        shutil.rmtree(pasta)


def t_erros():
    confere('ano fora de 1961–2025 é erro', '2026' in erro(novo(), date(2026, 1, 1)))
    confere('forma diferente é erro', 'forma' in erro(A.Campos(lambda d: dict(grade(d), pr=np.zeros((3, 3))), Fonte(), POROSIDADE, REG), date(1999, 5, 2)))
    confere('R2A sem a aridez é erro', 'aridez' in erro(novo, r2a=(0.5, 0.2)))
    ia = np.ones(FORMA)
    ia[0, 0] = np.nan
    confere('R2A com pixel sem aridez é erro, e não um piso inventado', 'aridez' in erro(novo(r2a=(0.5, 0.2), aridez=ia), date(1999, 5, 2)))


def t_montagem():
    pasta = tempfile.mkdtemp()
    try:
        c, pend = novo(), os.path.join(pasta, 'PONTOS_PENDENTES_1999.csv')
        open(pend, 'w').close()
        img = M.montar_mes(1999, 5, c.grade, c, lambda d: 'definitiva', 'V2.0', pend, FORMA, u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=np.ones(FORMA, bool),
                           propria=lambda _d: {b: np.ones(FORMA, bool) for b in ('tasmax', 'tasmin', 'hurs', 'vpd')},
                           caminho_contagens=os.path.join(pasta, 'c.csv'))
        confere('entra na montagem do mês, com as 16 bandas', len(img.bandas) == 16 * 31, len(img.bandas))
        confere('a contagem do mês inteiro', {(x['banda'], x['região']): x for x in c.linhas()}[('evspsbl', 'Brasil')]['pixels_dia'] == 5 * 31)
    finally:
        shutil.rmtree(pasta)


def t_montagem_referencia_fora_do_passo():
    """[25/12/2026] Ponta a ponta: a evapotranspiração real cortada pelo E-1 (na referência arredondada a 0,01 mm) passa na conferência final
    da montagem, qualquer que seja a referência."""
    rng = np.random.default_rng(7)
    eto = {d: rng.uniform(0.0, 9.0, FORMA) for d in range(1, 32)}

    def fora_do_passo(d):
        return dict(grade(d), eto=eto[d.day])
    pasta = tempfile.mkdtemp()
    try:
        pend = os.path.join(pasta, 'PONTOS_PENDENTES_1999.csv')
        open(pend, 'w').close()
        c = A.Campos(fora_do_passo, Fonte(evspsbl=12.0, tran=11.0), POROSIDADE, REG)
        img = M.montar_mes(1999, 5, c.grade, c, lambda d: 'definitiva', 'V2.0', pend, FORMA, u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=np.ones(FORMA, bool),
                           propria=lambda _d: {b: np.ones(FORMA, bool) for b in ('tasmax', 'tasmin', 'hurs', 'vpd')},
                           caminho_contagens=os.path.join(pasta, 'c.csv'))
        n = {(x['banda'], x['região']): x for x in c.linhas()}[('evspsbl', 'Brasil')]
        confere('referência fora do passo, toda a real cortada: o mês monta', len(img.bandas) == 16 * 31 and n['afetados'] == n['pixels_dia'] > 0, n)
    except M.ErroMontagem as e:
        confere('referência fora do passo, toda a real cortada: o mês monta', False, str(e)[:300])
    finally:
        shutil.rmtree(pasta)


# ------------------------------------------------------------------------------------------------ R2A (D11, emenda 3)
def t_piso():
    p = A.piso(np.array([0.1, 1.0, np.e, 50.0]), 0.3, 0.2)
    confere('piso = mín(1; máx(0; a + b ln IA))', np.allclose(p, [0.0, 0.3, 0.5, 1.0]), p)
    f = A.fator_limitado(np.array([0.1, 0.4, 5.0]), np.array([1.0, 1.0, 1.0]), (0.3, 0.2))
    confere('fator entre o piso e 2', np.allclose(f, [0.3, 0.4, 2.0]), f)
    confere('sem o R2A, os limites do R2', np.allclose(A.fator_limitado(np.array([0.1, 0.7, 5.0])), [0.5, 0.7, 2.0]))


def bacias(verdade, n=6, semiarido=True, semente=1):
    """Bacias inventadas: 3 pixels, 1961–2018, vazão feita com o piso `verdade` (a, b)."""
    rng, out = np.random.default_rng(semente), []
    anos = np.repeat(np.arange(1961, 2019), 12)
    meses = np.tile(np.arange(1, 13), 58)
    for r in ('parana', 's_atlantic') + (('parnaiba', 'sao_francisco') if semiarido else ()):
        for k in range(n):
            ia = rng.uniform(0.25, 0.6, 3) if r in A.SEMIARIDO else rng.uniform(1.0, 2.5, 3)
            fator = rng.uniform(0.02, 0.15, (12, 3))
            ssro = rng.gamma(2.0, 20.0, (len(anos), 3)) * (1 + np.sin(2 * np.pi * meses / 12))[:, None]
            sup = rng.gamma(2.0, 3.0, len(anos))
            b = {'id': f'{r}{k}', 'região': r, 'ano': anos, 'mês': meses, 'peso': np.array([0.5, 0.3, 0.2]), 'ia': ia, 'fator': fator, 'ssro': ssro,
                 'sup': sup, 'r0': (ssro * fator[meses - 1]) @ np.array([0.5, 0.3, 0.2])}
            b['q'] = sup + A.subsuperficial(b, verdade) if verdade else sup + A.subsuperficial(b, None)
            out.append(b)
    return out


def t_sorteio():
    b = bacias((0.5, 0.3))
    a, t = A.metades(b)
    confere('metades: disjuntas, por região, e o ajuste com a metade de cada uma', set(a) | set(t) == {x['id'] for x in b} and not set(a) & set(t) and
            all(sum(i.startswith(r) for i in a) == 3 for r in ('parana', 's_atlantic', 'parnaiba')), (a, t))
    confere('metades: sempre as mesmas, em qualquer ordem de entrada', A.metades(b[::-1]) == (a, t) and A.SEMENTE == 20261130)


def t_ajuste_e_regra():
    b = bacias((0.5, 0.3))
    r = A.testar_r2a(b)
    confere('R2A: acha o piso que fez a vazão', abs(r['a'] - 0.5) < 0.03 and abs(r['b'] - 0.3) < 0.03, (r['a'], r['b']))
    confere('R2A: diz se o piso caiu na borda da busca', r['na_borda_da_busca'] is False)
    confere('R2A: entra quando ganha onde o R2 erra', r['entra'] is True and all(x['passa'] for x in r['linhas']), r['linhas'])
    confere('R2A: as três regras nos dois períodos', {(x['período'], x['regra']) for x in r['linhas']} == {(p, i) for p in ('1981–2018', '1961–1979') for i in ('i', 'ii', 'iii')},
            r['linhas'])
    ii = next(x for x in r['linhas'] if x['regra'] == 'ii')
    confere('regra (ii): semiárido contra o R0, com folga de 0,02', ii['região'] in A.SEMIARIDO and ii['contra'] == 'R0' and abs(ii['limite'] - (ii['KGE_contra'] - 0.02)) < 1e-12, ii)
    ajuste, _t = A.metades(b)
    x = [dict(y, q=np.full(len(y['q']), np.nan)) if y['id'] not in ajuste else y for y in b]
    confere('R2A: o ajuste só usa a metade do ajuste e só 1981–2018', A.ajustar_piso([y for y in x if y['id'] in ajuste]) == (r['a'], r['b']) and
            A.ajustar_piso([dict(y, q=np.where(y['ano'] < 1981, 0.0, y['q'])) for y in b if y['id'] in ajuste]) == (r['a'], r['b']))
    # um teste que não passa: no semiárido, a vazão é a do R0 no período antigo
    ruim = [dict(y, q=np.where(y['ano'] <= 1979, y['sup'] + y['r0'], y['q'])) if y['região'] in A.SEMIARIDO else y for y in b]
    r = A.testar_r2a(ruim)
    confere('R2A: se perder no semiárido em 1961–1979, não entra (degrau 3: R2)', r['entra'] is False and any(not z['passa'] and z['período'] == '1961–1979' and
            z['regra'] == 'ii' for z in r['linhas']), r['linhas'])
    sem = [dict(y, q=np.where(y['ano'] <= 1979, np.nan, y['q'])) for y in b]
    confere('R2A: sem vazão num dos períodos, para', '1961–1979' in erro(A.testar_r2a, sem))


# ------------------------------------------------------------------------------------------------ leitor
class Img:
    def __init__(self, nome):
        self.nome = nome

    def __getattr__(self, m):
        if m.startswith('__'):
            raise AttributeError(m)

        def f(*a, **k):
            return Img(f'{self.nome}.{m}({",".join(str(getattr(x, "nome", x)) for x in a)})')
        return f


class EE:
    def __init__(self):
        self.pedidos, self.data, self.Algorithms = [], self, self

    def If(self, c, a, b):
        return Img(f'If({c.nome},{a.nome},{b.nome})')

    def ImageCollection(self, n):
        return Img(n)

    def Image(self, n):
        return n if isinstance(n, Img) else Img(str(n))

    def computePixels(self, p):
        self.pedidos.append(p)
        d = p['grid']['dimensions']
        a = np.zeros((d['height'], d['width']), dtype=[(b, float) for b in self.bandas(p["expression"].nome)])
        for i, b in enumerate(a.dtype.names):
            a[b] = i + 1
            a[b][0, 0] = A.SEM_VALOR
        return a

    def bandas(self, nome):
        ult = nome[nome.rindex('.rename(') + 8:].split(')')[0]
        return [x.strip(" '[]") for x in ult.split(',')]


class SP:
    SOLO, CRS, TRANSFORM = 'solo', 'EPSG:4326', [0.1, 0, -73.9, 0, -0.1, 5.4]
    SAB = 'assets/SAB_V1'
    BANDAS_SAB = ['pr_mm', 'et_real', 'transpiracao_mm']                  # as do sab_pedido, em menor número
    BANDAS_ANTIGAS = ['precipitation_mm', 'et_actual_mm', 'transpiration_mm']

    def colecao(self, geom, ini, fim):
        return Img(f'colecao[{geom},{ini},{fim}]')

    def _expandir(self, i):
        return Img(f'expandir[{i.nome}]')


def t_leitor():
    ee = EE()
    f = A.FonteEE(ee, SP(), 'brasil')
    v = f.v1(date(1999, 5, 2))
    n = ee.pedidos[0]['expression'].nome
    confere('leitor: o SAB_V1 como é entregue (sab_pedido.colecao), do dia certo', 'colecao[brasil,1999-05-02,1999-05-03]' in n and 'tsolo_C' in n and 'runoff_sup_mm' in n, n)
    # [25/12/2026] a rotina dos pedidos corta as duas na referência do SAB_V1; o V2 lê as do banco e corta só na própria (E-1)
    b = ee.pedidos[1]['expression'].nome
    confere('leitor: da rotina dos pedidos não vêm a evapotranspiração real nem a transpiração', 'et_real' not in n and 'transpiracao_mm' not in n, n)
    confere('leitor: as duas vêm do SAB_V1 do banco, do mesmo dia, sem corte', 'assets/SAB_V1.filterDate(1999-05-02,1999-05-03)' in b and "select(['et_real', 'transpiracao_mm'])" in b
            and 'colecao[' not in b and '.min(' not in b, b)
    confere('leitor: o banco com os nomes antigos é renomeado como na rotina', "contains(precipitation_mm)" in b and 'et_actual_mm' in b and 'transpiration_mm' in b, b)
    confere('leitor: as 8 bandas, na forma pedida, sem dado = NaN', set(v) == set(M.BANDAS_ERA5) and v['ts'].shape == (391, 452) and np.isnan(v['ts'][0, 0]), v)
    t = ee.pedidos[0]['grid']['affineTransform']
    confere('leitor: a grade do V2, e não a do sab_pedido, que começa 1 pixel a leste e 1 ao norte', (t['scaleX'], t['translateX'], t['scaleY'], t['translateY']) == (0.09999847412109375, -74.0, -0.09999847412109375, 5.300001621246338) and ee.pedidos[0]['grid']['crsCode'] == 'EPSG:4326')
    e = f.era5(date(1999, 5, 2))
    n = ee.pedidos[2]['expression'].nome
    confere('leitor: ERA5-Land do dia, em mm', set(e) == {'pr', 'mrrob'} and 'ECMWF/ERA5_LAND/DAILY_AGGR' in n and 'multiply(1000)' in n and 'sub_surface_runoff_sum' in n, n)
    x = f.fator(5)
    n = ee.pedidos[3]['expression'].nome
    confere('leitor: o fator SMAP ÷ ERA5-Land do mês, como no D11', x.shape == (391, 452) and 'Matriz_Solo_05' in n and 'rsub_m_smap' in n and 'rsub_m_era5' in n and 'max(0.001)' in n, n)
    confere('leitor: outra forma é erro', '391' in erro(A.FonteEE, ee, SP(), 'brasil', FORMA))
    confere('leitor: fora da imagem é sem dado, e não 0', all('unmask(-9999.0,False)' in p['expression'].nome for p in ee.pedidos))
    confere('leitor: nenhum pedido de gravação', not any(p in str(A.__dict__.get('FonteEE').__dict__) for p in ('Export', 'createAsset')))


if __name__ == '__main__':
    for t in (t_bandas, t_negativo_e_vazio, t_contagens, t_erros, t_montagem, t_montagem_referencia_fora_do_passo, t_piso, t_sorteio, t_ajuste_e_regra, t_leitor):
        try:
            t()
        except Exception as e:  # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('FALHOU (exceção) em', t.__name__, repr(e))
            traceback.print_exc()
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
