"""Teste do quadro final do D39 (quadro_d39.py), com dados sintéticos.
Rodar: python3 -I -B pesquisa/sab_v2/teste_quadro_d39.py"""
import contextlib
import copy
import csv
import io
import math
import os
import shutil
import sys
import tempfile
from datetime import date

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import compacto_d39 as CP  # noqa: E402
import camadas_d39 as CAM  # noqa: E402
import grade_d39 as GR  # noqa: E402
import grade_meses_d39 as GM  # noqa: E402
import quadro_d39 as Q  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402
sys.path.insert(0, os.path.join(AQUI, '..', 'cascata'))
from metricas import metricas  # noqa: E402

OK, FALHAS = [0], [0]
P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
R = copy.deepcopy(RG.regras())
D = lambda a, m=1, d=1: date(a, m, d).toordinal()                                                              # noqa: E731


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:600])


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


def serie(dias, v):
    n = len(dias)
    return CP.Serie(np.array(dias, np.int32), np.array(v, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


def quase(a, b, t=1e-9):
    return (a is None and b is None) or (a is not None and b is not None and (abs(a - b) <= t * max(1, abs(b)) or math.isnan(a) and math.isnan(b)))


GRAUS = '|viés| (°C)'                                                                     # [24/12/2026] nas temperaturas, decide
NOMES_M = {GRAUS: lambda m: abs(m['s'] - m['o']) if 's' in m else None, '|viés| %': lambda m: abs(m['vies_pct']), 'r': lambda m: m['r'], 'KGE': lambda m: m['kge'], 'NSE': lambda m: m['nse'], 'MAE': lambda m: m['mae'],
           'RMSE': lambda m: m['rmse']}


# ------------------------------------------------------------------------------------------------
def t_metricas():
    rng = np.random.default_rng(1)
    for caso, (mu, sd) in enumerate(((5, 8), (28, 3), (0.2, 0.1))):
        o = np.maximum(0, rng.normal(mu, sd, 900))
        s = np.maximum(0, o + rng.normal(0.1 * sd, 0.4 * sd, 900))
        anos = np.repeat([2001, 2002, 2003], 300)
        c = float(o.mean())
        a, S = Q.somas(anos, o, s, c)
        m, quer = Q.das_somas(S.sum(axis=0), c), metricas(o, s)
        confere(f'as 6 métricas das somas são as do metricas.py ({caso})', set(m) == {*Q.METRICAS, GRAUS} and quase(float(m[GRAUS]), abs(float(s.mean() - o.mean())), 1e-8) and all(
            quase(float(m[k]), float(f(quer)), 1e-8) for k, f in NOMES_M.items() if k != GRAUS), (m, quer))
        um = Q.das_somas(np.array([0, 2, 1]) @ S, c)                                # o ano 2002 duas vezes e o 2003 uma
        i = np.concatenate([np.arange(300, 600)] * 2 + [np.arange(600, 900)])
        quer = metricas(o[i], s[i])
        confere(f'também com anos repetidos ({caso})', a.tolist() == [2001, 2002, 2003] and
                all(quase(float(um[k]), float(f(quer)), 1e-8) for k, f in NOMES_M.items() if k != GRAUS) and
                quase(float(um[GRAUS]), abs(float(s[i].mean() - o[i].mean())), 1e-8), (um, quer))
    zero = Q.das_somas(Q.somas(np.array([2001] * 3), np.zeros(3), np.ones(3), 0.0)[1].sum(axis=0), 0.0)
    c7 = Q.das_somas(Q.somas(np.repeat([1, 2], 50), rng.normal(5, 1, 100), np.full(100, 7.3), 5.0)[1].sum(axis=0), 5.0)
    confere('previsto constante: sem r nem KGE, e o NSE sai', np.isnan(c7['r']) and np.isnan(c7['KGE']) and c7['NSE'] < 0, c7)
    confere('medido todo zero: sem viés em %, r, KGE nem NSE; MAE e RMSE saem', all(np.isnan(zero[k]) for k in ('|viés| %', 'r', 'KGE', 'NSE'))
            and zero['MAE'] == zero['RMSE'] == 1, zero)


CAD = [{'rede': 'R', 'estação': 'A', 'latitude': -25.03, 'longitude': -51.71, 'altitude': 800.0, 'guardada': False},
       {'rede': 'R', 'estação': 'B', 'latitude': -25.05, 'longitude': -51.72, 'altitude': None, 'guardada': True}]


def t_pares():
    dias = np.arange(D(1999, 12, 30), D(2000, 1, 5))
    n = len(dias)
    v = {P: 5.0, TX: 28.0, TN: 15.0, UR: 60.0, VT: 2.0, RS: 18.0}
    med = {('R', st, var): serie(dias, np.arange(n) * 0.1 + x) for st in 'AB' for var, x in v.items()}
    e = {P: 1.0, TX: 0.5, TN: -0.5, UR: 2.0, VT: 0.3, RS: -1.0}
    err = {var: {st: (dias[1:], np.full(n - 1, x)) for st in 'AB'} for var, x in e.items()}
    err[UR]['A'] = (dias[3:], np.full(n - 3, 2.0))                                  # um dia a menos na umidade
    r = Q.pares(med, err, CAD)
    confere('medido e previsto, dia a dia', r['pr']['A'][0].tolist() == dias[1:].tolist() and np.allclose(r['pr']['A'][1], 5 + 0.1 * np.arange(1, n))
            and np.allclose(r['pr']['A'][2], 6 + 0.1 * np.arange(1, n)))
    confere('as 8 variáveis; ETo só com a altitude da estação', set(r) == set(Q.VARIAVEIS) and set(r['vpd']) == {'A', 'B'} and set(r['eto']) == {'A'})
    d, o, s = r['eto']['A']
    confere('os derivados só nos dias em que todas existem', d.tolist() == dias[3:].tolist() and r['vpd']['A'][0].tolist() == dias[3:].tolist()
            and len(r['vpd']['B'][0]) == n - 1)
    pior = 0
    for i, dia in enumerate(d.tolist()):
        x = 0.1 * (i + 3)
        j = date.fromordinal(dia).timetuple().tm_yday
        for vem, soma in ((o, 0), (s, 1)):
            q = [np.array([v[k] + x + soma * e[k]]) for k in (TX, TN, UR, VT, RS)]
            quer = GR.derivadas(*q, np.array([-25.03]), np.array([800.0]), j)
            pior = max(pior, abs(vem[i] - float(quer[1][0])), abs(r['vpd']['A'][1 + soma][i] - float(quer[0][0])))
    confere('déficit de pressão de vapor e ETo pela FAO-56, do medido e do previsto', pior < 1e-12, pior)
    real = GR.derivadas
    try:
        GR.derivadas = lambda *x: (real(*x)[0], np.full(len(x[0]), -1.0))
        confere('ETo negativa vai a 0', (Q.pares(med, err, CAD)['eto']['A'][1] == 0).all())
    finally:
        GR.derivadas = real
    sem = dict(med)
    sem[('R', 'A', P)] = serie(dias[2:], np.ones(n - 2))
    erro('erro num dia sem medida: para', lambda: Q.pares(sem, err, CAD), 'sem medida')
    erro('a mesma estação em duas redes: para', lambda: Q.pares({**med, ('S', 'A', P): med[('R', 'A', P)]}, err, CAD), 'duas redes')
    fora = np.array([D(1960, 12, 31), D(1961), D(2025, 12, 31), D(2026)])
    r = Q.pares({('R', 'A', P): serie(fora, [1, 2, 3, 4])}, {P: {'A': (fora, np.zeros(4))}}, CAD)
    confere('só 1961–2025', r['pr']['A'][1].tolist() == [2, 3] and r['vpd'] == {} and r['eto'] == {}, r['pr'])


def t_marcados():
    dias = np.arange(D(2003, 1, 1), D(2003, 4, 1))
    pr = {'A': (dias, np.ones(90), np.ones(90)), 'B': (dias, np.ones(90), np.ones(90))}
    r, n = Q.sem_marcados(pr, [('A', (2003, 2)), ('A', (2004, 1)), ('Z', (2003, 1))])
    confere('VZ-1(b): sai só o mês marcado da estação, contado', len(r['A'][0]) == 62 and not np.isin(np.arange(D(2003, 2), D(2003, 3)), r['A'][0]).any()
            and len(r['B'][0]) == 90 and n == {'estação_mês': 1, 'pares': 28}, n)
    r, n = Q.sem_marcados({'A': pr['A']}, [('A', (2003, m)) for m in (1, 2, 3)])
    confere('estação toda marcada: sai', r == {} and n == {'estação_mês': 3, 'pares': 90}, n)


def t_unidades():
    d1, d2 = np.arange(D(1990, 12, 30), D(1991, 1, 3)), np.arange(D(1991, 1, 1), D(1991, 1, 4))
    x = {'A': (d1, np.full(4, 1.0), np.full(4, 2.0)), 'B': (d2, np.full(3, 3.0), np.full(3, 4.0)), 'C': (d2, np.zeros(3), np.zeros(3)),
         'F': (d2, np.zeros(3), np.zeros(3))}
    br = np.full(Q.D1 - Q.D0 + 1, np.nan)
    br[d1 - Q.D0] = 5
    u = Q.unidades(x, {(1, 1): br, (2, 2): np.full(len(br), np.nan)}, {'A': (1, 1), 'B': (1, 1), 'C': (2, 2)})
    confere('as estações do mesmo pixel juntas, só nos dias em que os três têm valor; pixel sem BR-DWGD e estação fora da grade saem',
            set(u) == {(1, 1)} and u[(1, 1)]['estações'] == ['A', 'B'] and len(u[(1, 1)]['dias']) == 6
            and u[(1, 1)]['medido'].tolist() == [1, 1, 1, 1, 3, 3] and u[(1, 1)]['própria'].tolist() == [2, 2, 2, 2, 4, 4]
            and (u[(1, 1)]['BR'] == 5).all(), u)
    p = [Q.do_periodo(u[(1, 1)], a, b) for _n, a, b in Q.PERIODOS]
    confere('PER-A: 1961–1990 e 1991–2025', [y['pares'] for y in p] == [2, 4] and [y['dias'] for y in p] == [2, 2] and Q.do_periodo(u[(1, 1)], 2000, 2005) is None, p)
    confere('os períodos', Q.PERIODOS == (('1961–1990', 1961, 1990), ('1991–2025', 1991, 2025)))

    def anos_validos(n, ano):
        dias = np.arange(D(ano), D(ano) + n)
        y = {'dias': np.concatenate([dias, dias]), 'anos': np.full(2 * n, ano), **{k: np.ones(2 * n) for k in ('medido', 'própria', 'BR')}}
        return Q.do_periodo(y, ano, ano)['anos_válidos']
    confere('PP-10: 80% dos dias do ano civil, cada dia uma vez só (292 de 365; 293 de 366)', [anos_validos(292, 2001), anos_validos(291, 2001),
            anos_validos(293, 2000), anos_validos(292, 2000)] == [1, 0, 1, 0])


def cenario(n=40, dif=0.0, seed=2, anos=range(1991, 2003), ruim_em=None):
    """`n` pixels espalhados; a grade própria com erro `dif` menor que o do BR-DWGD (negativo: maior)."""
    rng = np.random.default_rng(seed)
    dias = np.concatenate([np.arange(D(a), D(a, 7, 1)) for a in anos])
    por, onde = {}, {}
    climas, regs = R['climas'], R['regiões']
    for i in range(n):
        p = (i, i % 7)
        onde[p] = {'latitude': -5.0 - 0.6 * i, 'longitude': -45.0 - 1.1 * (i % 9), 'região': regs[i % 2], 'clima': climas[i % 2 if i > 4 else 2]}
        o = 10 + rng.normal(0, 3, len(dias))
        pior = -dif if ruim_em is not None and onde[p]['região'] == ruim_em else dif
        s, b = o + rng.normal(0.5, 1.5, len(dias)) + max(-pior, 0), o + rng.normal(0.5, 1.5, len(dias)) + max(pior, 0)
        por[p] = Q.do_periodo({'dias': dias, 'anos': Q.ANO[dias - Q.D0], 'medido': o, 'própria': s, 'BR': b}, 1991, 2025)
    return por, onde


def t_celulas():
    por, onde = cenario(dif=1.0)
    por[(99, 0)], onde[(99, 0)] = None, onde[(0, 0)]
    poucos = dict(por[(1, 1)], dias=364, pares=5000)
    L = Q.celulas({**por, (98, 0): poucos}, {**onde, (98, 0): onde[(1, 1)]}, R, 2.0, {})
    confere('66 linhas: 6 métricas nos 11 estratos', len(L) == 66 and [x['métrica'] for x in L[::11]] == list(Q.METRICAS) and L[0]['estrato'] == 'Brasil')
    br = L[0]
    confere('unidade só com 365 dias distintos ou mais, e a mediana das unidades', br['unidades'] == 40 and Q.MIN_DIAS == 365 and quase(br['BR-DWGD'], float(np.median(
        [Q.das_somas(x['BR'].sum(axis=0), x['centro'])['|viés| %'] for x in por.values() if x is not None]))), br)
    confere('diferença = grade própria − BR-DWGD', br['diferença'] < -9 and quase(br['diferença'], br['grade_própria'] - br['BR-DWGD']) and br['classe'] == 'melhora'
            and br['ic_superior'] < 0, br)
    nada = [x for x in L if x['unidades'] == 0]
    confere('estrato sem unidade: "sem dado", com p = 1 na família', len(nada) == 6 * 5 and all((x['classe'], x['p'], x['p_holm']) == ('sem dado', 1.0, 1.0) for x in nada),
            len(nada))
    fam = L[:11]
    confere('HOLM-1: a família é de 11, por métrica', quase(min(x['p_holm'] for x in fam), min(1, 11 * min(x['p'] for x in fam))), [x['p_holm'] for x in fam])
    confere('Holm', [round(x, 9) for x in Q._holm([0.01, 0.04, 0.03, 1.0])] == [0.04, 0.09, 0.09, 1.0], Q._holm([0.01, 0.04, 0.03, 1.0]))
    confere('estrato com menos de 10 unidades', next(x for x in L if x['estrato'] == R['climas'][2])['classe'] == 'pequeno')
    # o sorteio: igual a uma conta à parte, com blocos de 2° e a semente do protocolo
    d = R['decisão']
    confere('2.000 sorteios, semente 20261217, blocos de 2° (1° e 4° só leitura)', (d['sorteios'], d['semente'], d['bloco_graus'], d['blocos_de_leitura_graus'])
            == (2000, 20261217, 2.0, [1.0, 4.0]))
    outro = Q.celulas(por, onde, R, 4.0, {})[0]
    confere('outro bloco muda o IC, e não a estimativa', outro['diferença'] == br['diferença'] and outro['ic_inferior'] != br['ic_inferior'])
    pior = Q.celulas(cenario(dif=-1.0)[0], onde, R, 2.0, {})
    confere('grade pior acima da margem: veto no Brasil', pior[0]['classe'] == 'veto' and pior[0]['diferença'] > 9, pior[0])
    # margens × 0,5 e × 2 (D38 §1.2), só informação: +2 pontos de viés
    leve = {p: Q.do_periodo({'dias': np.arange(D(1991), D(1991) + 400), 'anos': np.full(400, 1991), 'medido': np.full(400, 10.0), 'BR': np.full(400, 10.0),
                             'própria': np.full(400, 10.2)}, 1991, 1991) for p in onde}
    x = Q.celulas(leve, onde, R, 2.0, {})[0]
    confere('margens × 0,5 e × 2 ao lado, com a classe que muda marcada', (x['classe'], x['classe_com_metade_da_margem'], x['classe_com_o_dobro_da_margem'],
            x['muda_com_a_margem']) == ('neutro_pior', 'veto', 'neutro_pior', 'sim'), x)
    igual = {p: dict(x, própria=x['BR']) for p, x in por.items() if x is not None}
    L = Q.celulas(igual, onde, R, 2.0, {})
    confere('grades iguais: não inferior, p = 1', all(x['classe'] == 'nao_inferior' and x['p'] == 1 for x in L if x['estrato'] == 'Brasil'), L[0])


def t_dez_anos():
    """[24/12/2026] item 11 do código único: ao lado, a mesma conta só com os pixels de 10 anos ou mais; não decide nada."""
    por, onde = cenario(dif=1.0)
    com = {p: dict(x, anos_válidos=10 if i % 2 else 9) for i, (p, x) in enumerate(sorted(por.items()))}
    base = Q.celulas(com, onde, R, 2.0, {})
    L = Q.com_dez_anos(com, onde, R, {}, base)
    so = Q.celulas({p: x for p, x in com.items() if x['anos_válidos'] >= 10}, onde, R, 2.0, {})
    confere('só os pixels de 10 anos ou mais, com as mesmas contas', [{k: v for k, v in x.items() if k != 'muda_com_10_anos'} for x in L] == so and L[0]['unidades'] == 20, L[0])
    confere('a classe que muda sai marcada', [x['muda_com_10_anos'] for x in L] == ['sim' if x['classe'] != y['classe'] else 'não' for x, y in zip(so, base)]
            and {x['muda_com_10_anos'] for x in L} == {'sim', 'não'})
    L = Q.com_dez_anos({p: dict(x, anos_válidos=9) for p, x in por.items()}, onde, R, {}, base)
    confere('sem nenhum pixel de 10 anos: "sem dado" em tudo, e não some', len(L) == 66 and all(x['classe'] == 'sem dado' for x in L))


def t_julgar():
    def faz(classes, n=50):
        return [{'tipo_de_estrato': t, 'estrato': e, 'métrica': m, 'unidades': n if e == 'Brasil' else 3, 'classe': classes.get(m, 'nao_inferior')}
                for m in Q.METRICAS for t, e in CAM._estratos(R)]
    s = {x['estrato']: x for x in Q.julgar(faz({'|viés| %': 'melhora'}), R)}
    confere('§4: melhora entra; menos de 10 unidades seguem o clima, e o clima segue o Brasil', s['Brasil']['situação'] == 'entra'
            and 'segue o clima' in s['Sul']['situação'] and 'segue o Brasil' in s['úmido']['situação'], s)
    f = lambda c, n=50: Q.julgar(faz(c, n), R)[0]                                                            # noqa: E731
    confere('não piorar além da margem entra com aviso', f({})['situação'] == f({'|viés| %': 'neutro_pior'})['situação'] == 'entra com aviso')
    for m in Q.METRICAS:
        x = f({'|viés| %': 'melhora', m: 'veto'})
        confere(f'veto em {m}: tratamento individual', x['situação'].startswith('veto') and x['métricas_com_veto'] == [m], x)
    x = f({'|viés| %': 'aviso'})
    confere('QF-4: |viés| pior acima da margem, com o IC cruzando o zero, vai ao tratamento individual', 'tratamento individual' in x['situação'] and
            not x['métricas_com_veto'] and Q.com_veto([x])['Brasil'], x)
    x = f({'|viés| %': 'melhora', 'MAE': 'aviso'})
    confere('nas outras cinco métricas, piora acima da margem com o IC cruzando o zero: aviso', x['situação'] == 'entra' and 'MAE' in x['avisos'][0], x)
    # [24/12/2026] item 12 (QF-4): o aviso diz qual é o caso; a situação não muda
    def um(m, classe, dif, lo, hi, br=5.0):
        L = faz({'|viés| %': 'neutro_pior' if m != '|viés| %' else classe, m: classe})
        for y in L:
            y.update({'BR-DWGD': 10.0, 'diferença': 0.0, 'ic_inferior': 0.0, 'ic_superior': 0.0})
            if y['métrica'] == m:
                y.update({'BR-DWGD': br, 'diferença': dif, 'ic_inferior': lo, 'ic_superior': hi})
        return Q.julgar(L, R)[0]
    casos = [um('|viés| %', 'neutro_pior', *x) for x in ((2.5, 1.8, 2.9), (2.5, -1.0, 9.0), (-0.5, -3.0, 8.0), (1.0, -1.0, 2.9), (2.5, 1.8, 3.5))]
    confere('QF-4: piora certa, dentro da margem', casos[0]['avisos'] == ['|viés| %: piora certa (o IC não cruza o zero), dentro da margem'], casos[0])
    confere('QF-4: não inferioridade não provada, com piora ou com melhora estimada', all(c['avisos'] == ['|viés| %: não inferioridade não provada: o IC passa da margem']
            for c in casos[1:3]), casos[1:3])
    confere('QF-4: piora estimada dentro da margem, com o IC também dentro: sem aviso próprio', casos[3]['avisos'] == [], casos[3])
    confere('QF-4: piora certa, com o IC passando da margem: os dois', len(casos[4]['avisos']) == 2, casos[4])
    confere('QF-4: a regra não muda', all(c['situação'] == 'entra com aviso' for c in casos))
    a, b = um('|viés| %', 'aviso', 4.0, -1.0, 9.0), um('|viés| %', 'aviso', 4.0, 1.0, 9.0)
    confere('QF-4: acima da margem, sem significância, dizendo se o IC cruza o zero', a['avisos'] == ['|viés| %: piora estimada acima da margem, sem significância (o IC cruza o zero)']
            and b['avisos'] == ['|viés| %: piora estimada acima da margem, sem significância (o p de Holm não é menor que 0,05)'], (a, b))
    c = um('KGE', 'aviso', -0.08, -0.2, -0.01, 0.8)
    confere('QF-4: nas métricas em que maior é melhor, o mesmo', c['avisos'][-1] == 'KGE: piora estimada acima da margem, sem significância (o p de Holm não é menor que 0,05)', c)
    confere('Brasil com menos de 10 unidades: sem veredito', 'sem veredito' in f({}, 9)['situação'] and Q.N_MIN == 10)
    v = Q.com_veto(Q.julgar(faz({'NSE': 'veto'}), R))
    confere('os estratos com veto', v == {'Brasil': True, 'região': set(), 'clima': set()}, v)


def t_graus():
    """[24/12/2026] item 5 do código único: nas temperaturas máxima e mínima do ar o |viés| decide em °C, com margem de 0,2 °C; a % é só leitura."""
    confere('métricas que decidem, por variável', all(Q.metricas_de(c) == ((GRAUS,) + Q.METRICAS[1:] if c in ('tasmax', 'tasmin') else Q.METRICAS) for c in Q.VARIAVEIS))
    onde = cenario(dif=1.0)[1]

    def casos(medio, bom, ruim, n=400):                                            # valores constantes: só o viés muda
        return {p: Q.do_periodo({'dias': np.arange(D(1991), D(1991) + n), 'anos': np.full(n, 1991), 'medido': np.full(n, medio), 'BR': np.full(n, medio + bom),
                                 'própria': np.full(n, medio + ruim)}, 1991, 1991) for p in onde}
    for medio, dif, classe in ((30.0, 0.25, 'veto'), (30.0, 0.15, 'neutro_pior'), (5.0, 0.19, 'neutro_pior'), (-0.5, 0.19, 'neutro_pior')):
        L = Q.celulas(casos(medio, 0.0, dif), onde, R, 2.0, {}, *Q.das_temperaturas('tasmin'))
        x = next(y for y in L if y['métrica'] == GRAUS and y['estrato'] == 'Brasil')
        z = next(y for y in L if y['métrica'] == '|viés| %' and y['estrato'] == 'Brasil')
        confere(f'média {medio} °C, {dif} °C pior: {classe}', x['classe'] == classe and quase(x['diferença'], dif, 1e-9), x)
        confere('a % ao lado, só como leitura', z['classe'] == 'só leitura' and z['p_holm'] is None and z['classe_com_metade_da_margem'] == '' == z['muda_com_a_margem'] and
                quase(z['diferença'], abs(100 * dif / medio), 1e-6) and len(L) == 77, (z, len(L)))
        s = Q.julgar(L, R, Q.metricas_de('tasmin'))[0]
        confere('a célula é julgada pelo °C', (GRAUS in s['métricas_com_veto']) == (classe == 'veto') and '|viés| %' not in s['métricas_com_veto'] and
                not any('%' in a for a in s['avisos']), s)
    por, onde = cenario(n=1, dif=-1.0)
    r = {y['métrica']: y for y in Q.testar_pixel(por[(0, 0)], R, {}, *Q.das_temperaturas('tasmax'))}
    confere('teste do pixel em °C, com a % só como leitura', r[GRAUS]['classe'] == 'veto' and r['|viés| %']['classe'] == 'só leitura' and len(r) == 7, r)


def t_pixel():
    por, onde = cenario(n=1, dif=-1.0)
    x = por[(0, 0)]
    r = {y['métrica']: y for y in Q.testar_pixel(x, R, {})}
    # a mesma conta, juntando os anos sorteados um a um
    d = R['decisão']
    rng = np.random.default_rng(d['semente'])
    n = len(x['anos'])
    s = rng.integers(0, n, (d['sorteios'], n))
    dif = {m: [] for m in Q.METRICAS}
    for linha in s:
        a, b = Q.das_somas(sum(x['BR'][i] for i in linha), x['centro']), Q.das_somas(sum(x['própria'][i] for i in linha), x['centro'])
        for m in Q.METRICAS:
            dif[m].append(float(b[m] - a[m]))
    for m in Q.METRICAS:
        v = np.array(dif[m])
        p = min(1, 2 * (min((v <= 0).sum(), (v >= 0).sum()) + 1) / 2001)
        confere(f'PP1, {m}: IC e p por ano civil, 2.000 sorteios, a mesma semente', quase(r[m]['ic_inferior'], np.quantile(v, 0.025)) and
                quase(r[m]['ic_superior'], np.quantile(v, 0.975)) and quase(r[m]['p'], p), (r[m], p))
    confere('H2: família de um pixel só; piora acima da margem é veto', r['|viés| %']['classe'] == 'veto' and r['|viés| %']['p'] < 0.05, r['|viés| %'])
    por, onde = cenario(n=12, dif=-1.0, anos=range(1991, 2003))
    dias_validos = {p: dict(y, anos_válidos=12) for p, y in por.items()}
    dias_validos[(1, 1)]['anos_válidos'] = 9
    dias_validos[(2, 2)]['anos_válidos'] = 10
    dias_validos[(3, 3)] = None
    ests = {p: ['A', 'B'] for p in por}
    veto = {'Brasil': False, 'região': {R['regiões'][0]}, 'clima': set()}
    L, fonte, estado = Q.pixels(dias_validos, onde, veto, ests, R)
    confere('só o pixel em veto, numa célula com veto, vai ao BR-DWGD', {p for p, f in fonte.items() if f == 'BR-DWGD'} ==
            {p for p in por if onde[p]['região'] == R['regiões'][0]}, fonte)
    confere('PP-10: menos de 10 anos não tem veredito e fica com a grade própria; 10 bastam', estado[(1, 1)] == 'menos de 10 anos' and fonte[(1, 1)] == 'própria'
            and estado[(2, 2)] == 'avaliado' and (3, 3) not in fonte and Q.MIN_ANOS == 10, estado)
    confere('sem linha do pixel fora da célula com veto', {x['linha'] for x in L} == {0, 2, 4, 6, 8, 10} and len(L) == 36, len(L))
    tudo, fonte, _e = Q.pixels(dias_validos, onde, {'Brasil': True, 'região': set(), 'clima': set()}, ests, R)
    confere('veto no Brasil: todos os pixels testados', len(tudo) == 60 and fonte[(5, 5)] == 'BR-DWGD' and fonte[(1, 1)] == 'própria', len(tudo))
    clima, fonte, _e = Q.pixels(dias_validos, onde, {'Brasil': False, 'região': set(), 'clima': {R['climas'][2]}}, ests, R)
    confere('veto no clima', {x['linha'] for x in clima} == {0, 2, 4}, {x['linha'] for x in clima})
    confere('o p de Benjamini e Hochberg ao lado', all(x['p_bh'] >= x['p'] for x in L) and Q._bh([0.01, 0.02, 0.5]).round(9).tolist() == [0.03, 0.03, 0.5],
            Q._bh([0.01, 0.02, 0.5]))
    bons = {p: dict(y, anos_válidos=12) for p, y in cenario(n=12, dif=1.0)[0].items()}
    _L, fonte, _e = Q.pixels(bons, onde, {'Brasil': True, 'região': set(), 'clima': set()}, ests, R)
    confere('célula com veto e pixel sem veto: fica a grade própria', set(fonte.values()) == {'própria'})


def t_contagens():
    reg = np.array([['Sul', 'Sul', 'Norte', None], ['Sul', 'Sul', None, 'Norte']], object)
    cl = np.where(reg == 'Sul', 'úmido', None)
    estado = {(0, 0): 'avaliado', (0, 1): 'menos de 10 anos', (0, 2): 'avaliado'}
    r = {x['estrato']: x for x in Q.contar(estado, {(0, 0): 'BR-DWGD', (0, 1): 'própria', (0, 2): 'própria'}, reg, cl, R)}
    b, s = r['Brasil'], r['Sul']
    confere('as três contagens, com % do total de pixels da grade', len(r) == 11 and (b['pixels'], b['ficam_no_BR-DWGD'], b['avaliados'], b['sem_verificação_própria'])
            == (6, 1, 2, 4) and (b['ficam_no_BR-DWGD_%'], b['avaliados_%'], b['sem_verificação_própria_%']) == (16.67, 33.33, 66.67), b)
    confere('por região e clima; estrato sem pixel, sem %', (s['pixels'], s['avaliados'], s['sem_verificação_própria'], s['com_estação_e_menos_de_10_anos']) ==
            (4, 1, 3, 1) and r['úmido']['pixels'] == 4 and r['Nordeste']['avaliados_%'] is None, (s, r['Nordeste']))


def t_degrau():
    n = Q.D1 - Q.D0 + 1
    reg = np.array([['Sul', 'Sul', 'Norte', 'Norte', None]], object)
    f = {'1961–1990': {(0, 0): 'BR-DWGD', (0, 1): 'BR-DWGD', (0, 2): 'própria', (0, 3): 'BR-DWGD'},
         '1991–2025': {(0, 0): 'própria', (0, 2): 'BR-DWGD', (0, 3): 'BR-DWGD'}}
    pr = {(0, i): np.full(n, 6.0 + i) for i in range(4)}
    br = {(0, i): np.full(n, 5.0) for i in range(4)}
    br[(0, 1)][:100] = np.nan
    pr[(0, 1)][:50] = 1000.0
    corte = D(1991) - Q.D0
    pr[(0, 2)][:corte], pr[(0, 2)][corte:] = 8.0 + (n - corte) / corte, 7.0               # a média de 1961–2025 é 8 dos dois lados juntos
    L = {(x['região'], x['de']): x for x in Q.degrau_1990(f, pr, br, reg, 'pr', R)}
    s = L[('Sul', 'BR-DWGD')]
    confere('DG-2: os pixels em que a fonte muda, por sentido, com % (sem estação depois: grade própria)', len(L) == 12 and s['pixels'] == 2 and s['pixels_%'] == 100
            and s['para'] == 'própria' and L[('Sul', 'própria')]['pixels'] == 0 and L[('Brasil', 'BR-DWGD')]['pixels'] == 2
            and L[('Brasil', 'BR-DWGD')]['pixels_%'] == 50 and L[('Norte', 'própria')]['pixels'] == 1, L)
    confere('fonte de 1991–2025 menos a de 1961–1990, só nos dias comuns, com mediana e 5% a 95%', quase(s['mediana'], 1.5) and quase(s['p5'], 1.05) and
            quase(s['p95'], 1.95) and quase(s['mediana_%'], 30.0) and quase(L[('Norte', 'própria')]['mediana'], -3.0) and
            quase(L[('Norte', 'própria')]['mediana_%'], -37.5) and s['aviso'], s)
    t = Q.degrau_1990(f, pr, br, reg, 'tasmax', R)
    confere('nas temperaturas, só em °C', all(x['mediana_%'] is None for x in t) and any(x['mediana'] is not None for x in t) and t[0]['unidade'] == '°C')


def t_satelite():
    d = np.array([D(1980, 12, 31), D(1981), D(1981, 1, 2)])
    r = Q._com_satelite({'A': (d, np.zeros(3)), 'B': (d, np.zeros(3))}, {'A': (d[[0, 1]], np.ones(2))})
    confere('PS-1: o satélite desde 1981, e nos outros dias o método sem satélite', r['A'][0].tolist() == d.tolist() and r['A'][1].tolist() == [0, 1, 0]
            and r['B'][1].tolist() == [0, 0, 0], r)


def t_homogeneidade():
    cad = [{'estação': f'E{i}', 'região': 'Sul' if i < 3 else 'Norte', 'guardada': i == 2} for i in range(5)] + [{'estação': 'C1', 'região': 'Norte'}]
    marca = lambda st, var, cod: {'estação': st, 'variável': var, 'código': cod}                                 # noqa: E731
    fase = {'cadastro': cad, 'limpo': {('R', f'E{i}', P): serie([D(2000)], [1.0]) for i in range(4)},
            'séries_da_grade': {('R', f'E{i}', P): serie([D(2000)], [1.0]) for i in (0, 1, 3)}, 'séries_curtas': {('R', st, P): serie([D(2000)], [1.0]) for st in ('E4', 'C1')}, 'etapas': {'qc': [marca('E0', P, 'homogeneidade não concluída'), marca('E1', P, 'homogeneidade'), marca('E4', P, 'homogeneidade não concluída')]}}
    r = {(x['variável'], x['região']): x for x in Q.homogeneidade(fase)}
    confere('LA-3: as estações com o aviso, por variável e região, com a % só das da grade (nº 383, item 12)', [tuple(r[(P, g)].values())[2:] for g in
            ('Brasil', 'Sul', 'Norte')] == [(6, 2, 3, 1, 33.33), (3, 1, 2, 1, 50.0), (3, 1, 1, 0, 0.0)] and r[(TX, 'Brasil')]['estações'] == 0
            and r[(TX, 'Brasil')]['da_grade_não_concluída_%'] is None, r)
    import qc_volume_d39 as V
    m = V.Marcas()
    for x in fase['etapas']['qc']:
        m.append(dict(x, teste='homogeneidade', ação='aviso', marcado_por='', data_inicial=date(2000, 1, 1), data_final=date(2000, 1, 1)))
    confere('também com as marcas em colunas do encadeamento', Q.homogeneidade(dict(fase, etapas={'qc': m})) == list(r.values()))


def t_autor():
    n = 400
    dias = np.arange(D(1990, 6, 1), D(1990, 6, 1) + n)
    rng = np.random.default_rng(4)
    o = np.maximum(0, rng.normal(2, 5, n))
    b, s = np.full(Q.D1 - Q.D0 + 1, np.nan), o + rng.normal(0, 1, n)
    b[dias - Q.D0] = o * 1.2
    b[dias[0] - Q.D0] = np.nan                                                               # um dia sem BR-DWGD: sai das duas
    conj = {Q.DECIDE: {'pr': {'A': (dias, o, s), 'FORA': (dias, o, s)}, 'tasmax': {'A': (dias, o, s)}}, Q.GUARDADA: {'pr': {'A': (dias, o, s)}}}
    todas = Q.metricas_do_autor(conj, {c: {(0, 0): b + (1.0 if c == 'tasmax' else 0.0)} for c in Q.VARIAVEIS}, {'A': (0, 0)}, np.array([['Sul']], object))
    r = {(x['período'], x['região'], x['grade']): x for x in todas if x['variável'] == P and x['conjunto'] == Q.DECIDE}
    t = {(x['período'], x['região'], x['grade']): x for x in todas if x['variável'] == TX}
    confere('todos os conjuntos e variáveis; o BR-DWGD é o da variável; PC e CSI só na precipitação', len(todas) == 24 and {x['conjunto'] for x in todas} == set(conj)
            and quase(t[('1961–1990', 'Sul', 'BR-DWGD')]['viés'] - r[('1961–1990', 'Sul', 'BR-DWGD')]['viés'], 1.0) and all(x['PC'] is None and x['CSI'] is None for x in t.values())
            and r[('1961–1990', 'Sul', 'BR-DWGD')]['PC'] is not None and set(todas[0]) == set(Q.COLUNAS_AUTOR), len(todas))
    q = Q.ANO[dias - Q.D0] <= 1990
    q[0] = False
    quer = Q.MA.metricas(o[q], s[q], P)
    x = r[('1961–1990', 'Sul', 'grade própria')]
    confere('§3, passo 6: as métricas do autor das duas grades, nos mesmos dias, por período e região', len(r) == 8 and all(quase(x[k], quer[k]) for k in quer if quer[k] is not None)
            and x['dias'] == q.sum() == r[('1961–1990', 'Brasil', 'BR-DWGD')]['dias'] and quase(r[('1961–1990', 'Sul', 'BR-DWGD')]['viés %'], 20.0) and x['estações'] == 1, x)
    t = 20.0 + rng.normal(0, 5, n)                                                            # [26/12/2026, nº 492] CSIL: abaixo do percentil 5
    e = t + rng.normal(0, 1, n)
    x = next(y for y in Q.metricas_do_autor({Q.DECIDE: {'tasmax': {'A': (dias, t, e)}}}, {c: {(0, 0): b + 20.0} for c in Q.VARIAVEIS}, {'A': (0, 0)},
                                            np.array([['Sul']], object)) if (y['período'], y['região'], y['grade']) == ('1961–1990', 'Sul', 'grade própria'))
    q = (Q.ANO[dias - Q.D0] <= 1990) & np.isfinite(b[dias - Q.D0])
    lim = np.percentile(t[q], 5)
    baixo, previsto = t[q] < lim, e[q] < lim
    confere('CSIL: o CSI dos dias abaixo do percentil 5 do medido, sem o aviso antigo',
            quase(x['CSIL'], (baixo & previsto).sum() / (baixo | previsto).sum()) and x['aviso'] == '', (x['CSIL'], x['aviso']))


def t_so_a_guardada():
    """[24/12/2026] Item 7 do código único: aviso onde só a rede guardada dá veto; não muda quem decide."""
    d = np.arange(D(1965), D(1977))
    rng = np.random.default_rng(8)
    boa, ruim, br = {}, {}, {}
    pix, onde = {}, {}
    for i in range(24):
        o = 25 + rng.normal(0, 3, len(d))
        p = (i, 0)
        pix[f'E{i:02d}'], onde[p] = p, {'latitude': -20 - i / 3, 'longitude': -50.0, 'região': 'Sul', 'clima': 'Cfa'}
        br[p] = np.full(Q.D1 - Q.D0 + 1, np.nan)
        br[p][d - Q.D0] = o + rng.normal(0.5, 1, len(d))
        (boa if i < 12 else ruim)[f'E{i:02d}'] = (d, o, o + rng.normal(0.4 if i < 12 else 1.5, 1, len(d)))
    conj = {Q.DECIDE: {'tasmax': {**boa, **ruim}}, 'cruzada por blocos': {'tasmax': boa}, Q.GUARDADA: {'tasmax': ruim}}
    vazio = {c: {} for c in Q.VARIAVEIS}
    reg = np.full((24, 1), 'Sul', object)
    faz = lambda c: Q.quadro(c, {**vazio, 'tasmax': br}, pix, onde, reg, np.full((24, 1), 'Cfa', object), R)                        # noqa: E731
    r = faz(conj)
    x = {y['estrato']: y for y in r['células'] if y['variável'] == TX and y['período'] == '1961–1990'}
    confere('só a rede guardada dá veto: aviso na célula, com as métricas', 'só a rede guardada dá veto' in x['Sul']['avisos'] and GRAUS in x['Sul']['avisos'].split('só a rede guardada')[1]
            and 'só a rede guardada' not in x['Norte']['avisos'], x['Sul'])
    igual = faz({**conj, 'cruzada por blocos': {'tasmax': ruim}})
    y = next(y for y in igual['células'] if y['variável'] == TX and y['período'] == '1961–1990' and y['estrato'] == 'Sul')
    confere('as duas dão veto: sem o aviso, e a mesma situação', 'só a rede guardada' not in y['avisos'] and y['situação'] == x['Sul']['situação'], y)


def t_referencia():
    """[24/12/2026] Item 7: a referência sem a estação contra a grade própria, por célula, com as mesmas classes e só como leitura."""
    d = np.arange(D(1965), D(1977))
    rng = np.random.default_rng(9)
    propria, ref, pix, onde = {}, {}, {}, {}
    for i in range(12):
        o = 25 + rng.normal(0, 3, len(d))
        pix[f'E{i:02d}'], onde[(i, 0)] = (i, 0), {'latitude': -20 - i / 3, 'longitude': -50.0, 'região': 'Sul', 'clima': 'Cfa'}
        propria[f'E{i:02d}'] = (d, o, o + rng.normal(0.1, 1, len(d)))
        ref[f'E{i:02d}'] = (d[100:], o[100:], (o + rng.normal(1.0, 1, len(d)))[100:])
    L = Q.contra_a_referencia({'tasmax': propria}, {'tasmax': ref}, pix, onde, R)
    x = next(y for y in L if y['estrato'] == 'Sul' and y['métrica'] == GRAUS and y['período'] == '1961–1990')
    confere('a grade própria melhor que a referência: melhora, com os dois valores e a diferença', x['classe'] == 'melhora' and abs(x['referência'] - 1.0) < 0.05 and
            abs(x['grade_própria'] - 0.1) < 0.05 and abs(x['diferença'] - (x['grade_própria'] - x['referência'])) < 1e-9 and x['unidades'] == 12, x)
    confere('só leitura, com as colunas do quadro', {y['papel'] for y in L} == {'leitura'} and set(x) <= set(Q.COLUNAS_REFERENCIA) and 'BR-DWGD' not in x and
            {y['variável'] for y in L} == {TX}, set(x) ^ set(Q.COLUNAS_REFERENCIA))


def t_do_autor():
    """[24/12/2026] Item 7: a % das estações de teste que o autor do BR-DWGD usou, por coordenada a até 1 km."""
    cad = [{'estação': f'E{i}', 'latitude': -20.0 - i, 'longitude': -50.0, 'região': 'Sul' if i < 3 else 'Norte'} for i in range(4)]
    s = (np.arange(3), np.zeros(3), np.zeros(3))
    conj = {'x': {'tasmax': {f'E{i}': s for i in range(4)}, 'pr': {'E0': s}, 'vpd': {'E0': s}}}
    r = Q.estacoes_do_autor(conj, cad, {'tasmax': [(-20.005, -50.0), (-23.0, -50.0), (-21.02, -50.0)], 'pr': []}, R)
    v = {(x['variável'], x['região']): (x['estações_de_teste'], x['usadas_pelo_autor'], x['usadas_pelo_autor_%']) for x in r}
    confere('por variável e região, em número e em %', v == {(P, 'Brasil'): (1, 0, 0.0), (P, 'Sul'): (1, 0, 0.0), (TX, 'Brasil'): (4, 2, 50.0), (TX, 'Norte'): (1, 1, 100.0),
            (TX, 'Sul'): (3, 1, round(100 / 3, 2))}, v)


# ------------------------------------------------------------------------------------------------ de ponta a ponta
def t_rodar():
    rg = copy.deepcopy(R)
    p = rg['pixel']
    rg['pixel'] = dict(p, colunas=8, linhas=6, origem_oeste=p['origem_oeste'] + 220 * p['passo'], origem_norte=p['origem_norte'] - 303 * p['passo'])
    rg['satélite'] = dict(rg['satélite'], fim=date(2025, 12, 31))
    o_, n_, s_ = rg['pixel']['origem_oeste'], rg['pixel']['origem_norte'], p['passo']
    rng = np.random.default_rng(3)
    dias = np.concatenate([np.arange(D(a), D(a + 1)) for a in (*range(1979, 1991), *range(1992, 2003))]).astype(np.int32)
    cad, med, erros, guard = [], {}, {v: {} for v in GR.CURTOS}, {}
    base = {P: 5.0, TX: 28.0, TN: 15.0, UR: 60.0, VT: 2.0, RS: 18.0}
    verdade = {v: np.maximum(0, x + rng.normal(0, 0.15 * x, len(dias))) for v, x in base.items()}
    for i in range(14):
        c = {'rede': 'R', 'estação': f'E{i:02d}', 'latitude': float(n_ - s_ * (i % 5 + 0.5)), 'longitude': float(o_ + s_ * (i // 5 * 2 + 0.5)), 'altitude': 700.0,
             'guardada': i >= 11, 'região': 'Sul', 'UF': 'PR'}
        cad.append(c)
        for v in GR.CURTOS:
            med[('R', c['estação'], v)] = serie(dias, verdade[v])
            e = (dias, rng.normal(0.02, 0.05, len(dias)) * base[v])
            (guard if c['guardada'] else erros)[v if not c['guardada'] else (v, c['estação'])] = e if c['guardada'] else {**erros[v], c['estação']: e}
    cad.append(dict(cad[0], estação='FORA', latitude=n_ + 3.0))
    med[('R', 'FORA', P)] = med[('R', 'E00', P)]
    erros[P]['FORA'] = erros[P]['E00']
    um = lambda n: {'nome': n, 'método': 'IDW com altitude', 'candidato': {}}                                 # noqa: E731
    esc = {v: {'sem_satélite': um('referência'), 'satélite': None} for v in GR.CURTOS}
    esc[P]['satélite'] = um('satélite')
    vezes = lambda x, k: {st: (d, k * e) for st, (d, e) in x.items()}                                      # noqa: E731
    cv = {m: {v: {'referência': vezes(erros[v], k)} for v in GR.CURTOS} for m, k in (('blocos', 1.0), ('uma estação', 0.25))}
    for m in cv:
        cv[m][P]['satélite'] = vezes(erros[P], 0.5)
    corr = ('R', 'E11', P)
    fase = {'séries_da_grade': {k: s for k, s in med.items() if k[1] < 'E11' or k[1] == 'FORA'}, 'limpo': med, 'cadastro': cad,
            'guardadas_sem_correção': {corr: serie(dias, np.roll(med[corr].valor, 1))},
            'etapas': {'guardadas_na_data': {'guardadas': 3, 'corrigidas_ou_com_trecho_perdido': ['E11']}}}
    pedidos = []

    def prever(grade, alvos, cadastro, escolhidos, var, regras, cov, processos):
        pedidos.append((var, sorted({k[1] for k in alvos if k[2] == var}), escolhidos, cov))
        return {'erros': {k[1]: guard[(var, k[1])] for k in alvos if k[2] == var}, 'da_referência': {TX: 7}.get(var, 0)}
    cur = {v: c for v, c in GR.CURTOS.items()}
    ruido = rng.normal(0, 0.6, len(dias))

    def br(pix, fonte, altitude, regiao, regras, pasta, parte, chave):
        pedidos.append(('BR', pix, fonte))
        v = {c: np.full((Q.D1 - Q.D0 + 1, len(pix)), np.nan, np.float32) for c in Q.VARIAVEIS}
        for var, c in cur.items():
            v[c][dias - Q.D0] = (verdade[var] * (1.0 if var == TX else 1.3) + (ruido if var == P else 0))[:, None]
        v['vpd'][dias - Q.D0], v['eto'][dias - Q.D0] = 2.0, 4.0
        return {'valores': v, 'leitura': {c: v[c] * 0.5 for c in ('u2', 'eto')}, 'conferência': ['c'], 'dias_sem_imagem': {'SAB_V1': 0, 'BR-DWGD': 0}}
    masc = np.ones((6, 8), bool)
    masc[0, 0] = False                                                       # E00 e os outros do pixel ficam fora da máscara
    reg = np.where(masc, 'Sul', None)
    pasta = tempfile.mkdtemp(prefix='quadro_')
    guarda = Q.PO.prever, Q.BR.rodar, Q.GM.series_nos_pixels, Q.quadro
    vistos = []
    chamadas = []
    parte = lambda pasta, nome, k, fazer, refazer=None: (chamadas.append((nome, k)), fazer())[1]             # noqa: E731
    try:
        Q.PO.prever, Q.BR.rodar = prever, br
        Q.quadro = lambda *x: (vistos.append(x), guarda[3](*x))[1]
        nas_listas = {**{f'{a}-{m:02d}': [] for a in range(1981, 2026) for m in range(1, 13)},
                      '2000-01': [{'latitude': cad[1]['latitude'], 'longitude': cad[1]['longitude']}]}
        faz = lambda e=esc, f='fonte', meses=None, c=cv, listas=nas_listas, sem=None, inmet=None, lidas=None: Q.rodar(fase, e, c, (masc, reg, np.full((6, 8), 700.0)), f, listas, rg, {'v': 1}, pasta, parte, lambda *x: repr(x[0]), 'k1', meses, 1, sem, postos_do_inmet=inmet, séries_lidas=lidas)   # noqa: E731
        r = faz()
        conjs, onde = vistos[0][0], vistos[0][3]
        d, o, prev = conjs[Q.DECIDE]['tasmax']['E03']
        confere('decidem os erros da cruzada por blocos', np.allclose(prev - o, erros[TX]['E03'][1]) and
                np.allclose(np.subtract(*conjs['cruzada, uma estação de fora']['tasmax']['E03'][:0:-1]), 0.25 * erros[TX]['E03'][1]))
        d, o, prev = conjs[Q.DECIDE]['pr']['E03']
        confere('na precipitação, os do satélite desde 1981 e os do método sem satélite antes', np.allclose(prev - o, erros[P]['E03'][1] * np.where(d >= D(1981), 0.5, 1.0)))
        confere('e os da rede guardada, com o método da grade', np.allclose(np.subtract(*conjs[Q.DECIDE]['tasmax']['E12'][:0:-1]), guard[(TX, 'E12')][1])
                and 'E12' not in conjs['cruzada por blocos']['tasmax'] and set(conjs[Q.GUARDADA]['tasmax']) == {'E11', 'E12', 'E13'})
        x = onde[(1, 0)]                                                              # a E01 está no centro deste pixel
        confere('a coordenada, a região e o clima de cada pixel', abs(x['latitude'] - cad[1]['latitude']) < 1e-6 and abs(x['longitude'] - cad[1]['longitude']) < 1e-6
                and x['região'] == 'Sul' and all(y['clima'] in R['climas'] for y in onde.values()), x)
        confere('a guardada é prevista pelo método escolhido, em cada variável; a sem correção, à parte', [x[:2] for x in pedidos if x[0] != 'BR'] ==
                [(v, ['E11', 'E12', 'E13']) for v in GR.CURTOS] + [(P, ['E11'])] and pedidos[0][2] is esc[P], [x[:2] for x in pedidos])
        lidos = [x for x in pedidos if x[0] == 'BR']
        confere('o BR-DWGD só nos pixels com estação de teste, de dentro da máscara', len(lidos) == 1 and lidos[0][2] == 'fonte' and (0, 0) not in lidos[0][1]
                and len(lidos[0][1]) == 13 and lidos[0][1][0] == (0, 2), lidos)
        ao_lado = [x for x in r['linhas'] if x['conjunto'] == Q.COM_AJUSTES]
        confere('item 8: o vento do BR-DWGD com os ajustes do Sul sai ao lado, só como leitura, no vento e na evapotranspiração de referência', {x['variável'] for x in ao_lado} ==
                {VT, Q.NOME['eto']} and {x['papel'] for x in ao_lado} == {'leitura'} and set(ao_lado[0]) == set(r['linhas'][0]), len(ao_lado))
        um_ = lambda conj, m: next(x['BR-DWGD'] for x in r['linhas'] if (x['conjunto'], x['variável'], x['métrica'], x['estrato'], x['período'], x['bloco_graus']) ==      # noqa: E731
                                   (conj, VT, m, 'Brasil', '1991–2025', 2.0))
        confere('item 8: com os números da versão ajustada', um_(Q.COM_AJUSTES, '|viés| %') != um_(Q.DECIDE, '|viés| %'))
        confere('item 8: o aviso dos degraus de 1969 e 2006', any('1969' in x['valor'] and '2006' in x['valor'] for x in r['avisos'] if x['assunto'] == 'aviso'))
        rel = r['relatório']
        confere('estação fora da grade: na lista', rel['estações_fora_da_grade'] == ['E00', 'FORA'], rel)
        conj = {x['conjunto'] for x in r['linhas']}
        confere('decide a cruzada por blocos com a guardada; as outras, só leitura', conj == {Q.DECIDE, 'cruzada por blocos', 'rede guardada', 'cruzada, uma estação de fora', Q.COM_AJUSTES, Q.DEZ_ANOS,
                'rede guardada, sem a correção da data (17-A)'} and all((x['papel'] == 'leitura') == (x['conjunto'] != Q.DECIDE or x['classe'] == 'só leitura' and x['bloco_graus'] == 2.0) for x in r['linhas']), conj)
        q = [x for x in r['linhas'] if x['conjunto'] == Q.DECIDE and x['estrato'] == 'Brasil' and x['métrica'] == Q.metricas_de({v: c for c, v in Q.NOME.items()}[x['variável']])[0] and x['bloco_graus'] == 2.0]
        confere('8 variáveis × 2 períodos, com as unidades', [(x['variável'], x['período']) for x in q] == [(Q.NOME[c], n) for c in Q.VARIAVEIS for n, _a, _b in Q.PERIODOS]
                and all(x['unidades'] == 13 for x in q), [(x['variável'], x['unidades']) for x in q])
        cl = {(x['variável'], x['período']): x['classe'] for x in q}
        confere('melhor na precipitação; na temperatura máxima, 0,56 °C pior (2%, dentro dos 3 pontos de antes) passa a margem de 0,2 °C', cl[(P, '1961–1990')] == 'melhora' and
                cl[(TX, '1991–2025')] == 'veto', cl)
        veto = [x for x in r['células'] if x['variável'] == TX and x['estrato'] == 'Brasil']
        confere('na temperatura máxima, veto pelo |viés| em °C e pelo RMSE', all('RMSE' in x['métricas_com_veto'] and GRAUS in x['métricas_com_veto'] for x in veto) and len(veto) == 2, veto)
        c = {(x['variável'], x['período'], x['estrato']): x for x in r['contagens']}
        a, b = c[(TX, '1961–1990', 'Brasil')], c[(TX, '1991–2025', 'Brasil')]
        confere('contagens na grade: 47 pixels, 13 avaliados', (a['pixels'], a['avaliados'], a['sem_verificação_própria'], a['ficam_no_BR-DWGD']) == (47, 13, 34, 13)
                == (b['pixels'], b['avaliados'], b['sem_verificação_própria'], b['ficam_no_BR-DWGD']) and c[(P, '1961–1990', 'Brasil')]['ficam_no_BR-DWGD'] == 0, (a, b))
        # [27/12/2026] nº 496, item (6): as três listas saem em arquivos próprios, e o quadro só leva contagens
        confere('sem as séries da leitura, nenhuma das três listas do nº 496', not [x for x in os.listdir(pasta) if x.startswith(('LISTA_MESES', 'LISTA_GRAUS', 'LISTA_POSTOS'))])
        confere('as duas listas do nº 525 saem sempre', {'LISTA_COORDENADA_EM_DUVIDA.csv', 'LISTA_COPIA_UM_DIA.csv'} <= set(os.listdir(pasta)))
        do_525 = [x for x in r['avisos'] if 'nº 525' in x['assunto']]
        confere('e os avisos do nº 525 levam os nove postos e, sem a etapa das duplicatas, dizem que não contaram',
                sum(x['contagem'] for x in do_525 if 'coordenada' in x['assunto']) == 9 and any('não contado' in x['valor'] for x in do_525), do_525)
        longe = {'rede': 'R', 'posto': 'E02', 'rede_do_par': 'X', 'convencional': '9', 'distância_km': 20.0, 'faixa': 'mais de 10 km', 'dias_retirados': 0, 'dias_que_ficam': 5}
        lidas = {k: s._replace(horas=np.full(len(s.dia), CP.AUSENTE, np.int16)) for k, s in med.items() if k[1] in ('E02', 'E12') and k[2] == TX}      # como na leitura
        com = faz(lidas=lidas, inmet=[longe])
        da = [(x['conjunto'], x['contagem']) for x in com['avisos'] if 'copiados' in x['assunto'] or x['assunto'].endswith('(AI-1)') and x['conjunto'] == 'fica']
        confere('as listas do item (6): contagens nos avisos', da == [(f'{TX}, mais de 10 km', 276), (f'{TX}, com uma da rede guardada', 276), ('fica', 1)], da)
        confere('e o resto do quadro não muda', repr(com['linhas']) == repr(r['linhas']) and repr(com['pixels']) == repr(r['pixels']))
        with open(os.path.join(pasta, 'LISTA_MESES_COPIADOS.csv'), encoding='utf-8') as f:
            confere('com as estações só no arquivo da lista', 'E12' in f.read() and not any('E12' in str(x) for x in com['avisos'] if 'copiados' in x['assunto']))
        # [24/12/2026] item 3 do código único: as estações e os locais guardados sem dado pela data final, contados no quadro
        com = faz(sem={'data_final': '2025-12-31', 'estações': [('ANA telemétrica', 'T1'), ('ANA telemétrica', 'T2'), ('B', '7')], 'locais_guardados': [('T1',), ('T2', 'V')],
                       'locais_guardados_no_total': 986})['avisos']
        da = [(x['conjunto'], x['contagem'], x['valor']) for x in com if x['assunto'] == 'sem dado de estação até 2025-12-31']
        confere('sem dado pela data final: estações por rede e locais guardados, no quadro', da == [('estações, ANA telemétrica', 2, ''), ('estações, B', 1, ''),
                ('locais guardados, de 986', 2, 'T1 T2|V')], da)
        # [24/12/2026] item 12 (AI-1): os postos da ANA operados pelo INMET, por faixa de distância, contados no quadro
        post = lambda n, faixa, dias=0: [{'posto': f'{faixa}{i}', 'faixa': faixa, 'dias_retirados': dias} for i in range(n)]      # noqa: E731
        com2 = faz(inmet=post(3, 'até 1 km') + post(2, 'de 1 a 10 km', 10) + post(4, 'mais de 10 km') + post(1, 'empate'))['avisos']
        da = [(x['conjunto'], x['contagem']) for x in com2 if x['assunto'] == Q.POSTOS_DO_INMET]
        confere('AI-1: as contagens por faixa no quadro', da == [('até 1 km', 3), ('de 1 a 10 km', 2), ('mais de 10 km', 4), ('empate', 1)] and len(com2) == len(r['avisos']) + 4
                and any('20 dias' in x['valor'] for x in com2 if x['assunto'] == Q.POSTOS_DO_INMET), da)
        confere('sem a contagem, o quadro é o mesmo de antes', not any('sem dado' in x['assunto'] for x in r['avisos']) and len(com) == len(r['avisos']) + 3)
        v = rel['VZ-1(b)']
        confere('VZ-1(b): o mês marcado sai das duas grades, em cada conjunto, com a contagem', v[Q.DECIDE] == v['cruzada por blocos'] ==
                {'estação_mês': 1, 'pares': 31} and v['rede guardada'] == {'estação_mês': 0, 'pares': 0}, v)
        fase['marcas_chirps'] = {('E01', (2000, 1)), ('E01', (1979, 5)), ('OUTRA', (2000, 1))}
        r2 = faz(listas=None)
        confere('VZ-1(b), LP-N: com as marcas prontas no lugar das listas, o mesmo quadro', r2['relatório']['VZ-1(b)'][Q.DECIDE] ==
                {'estação_mês': 2, 'pares': 62} and r2['relatório']['VZ-1(b)']['rede guardada'] == v['rede guardada'], r2['relatório']['VZ-1(b)'])
        fase['marcas_chirps'] = {('E01', (2000, 1))}
        r2 = faz(listas=None)
        confere('VZ-1(b), LP-N: as mesmas marcas, as mesmas linhas', r2['linhas'] == r['linhas'] and r2['relatório']['VZ-1(b)'] == v)
        del fase['marcas_chirps']
        g = [x for x in r['células'] if 'sem rede guardada' in x['avisos']]
        confere('EG-1: estrato sem pixel com estação guardada, com aviso', {x['estrato'] for x in g} >= {'Norte', 'Nordeste'} and not {'Brasil', 'Sul'} & {x['estrato'] for x in g})
        u = {(x['variável'], x['métrica']): x['unidade'] for x in r['linhas']}
        confere('a unidade é a do número da linha', (u[(TX, 'MAE')], u[(TX, '|viés| %')], u[(TX, 'r')], u[(TX, GRAUS)]) == ('°C', '%', '', '°C') and (P, GRAUS) not in u, u[(TX, 'MAE')])
        av = {(x['assunto'], x['conjunto'], x['contagem']): x['valor'] for x in r['avisos']}
        s1 = [(x['conjunto'], x['contagem'], x['valor']) for x in r['avisos'] if x['assunto'].startswith('S-1')]             # [24/12/2026]
        confere('S-1: os dias da referência na rede guardada, por variável, no quadro', s1 == [(Q.GUARDADA, TX, 7)], s1)
        confere('17-A, VZ-1(b) e avisos num CSV', av[('17-A', '', 'guardadas')] == 3 and av[('VZ-1(b)', Q.DECIDE, 'pares')] == 31 and
                av[('estações fora da grade', '', 2)] == 'E00 FORA', av)
        confere('17-A: a contagem e o aviso de que não há verdade independente', rel['guardadas_na_data']['guardadas'] == 3 and 'verdade independente' in rel['avisos'][0])
        confere('sem a grade inteira, a DG-2 só conta, com aviso', any('DG-2' in x for x in rel['avisos']) and len(r['degrau_1990']) == 8 * 12, rel['avisos'])
        arq = {f: list(csv.DictReader(open(os.path.join(pasta, f), encoding='utf-8'))) for f in sorted(os.listdir(pasta)) if not f.startswith('LISTA_')}
        confere('os 8 CSV, com as colunas', sorted(arq) == ['QUADRO_AVISOS.csv', 'QUADRO_CELULAS.csv', 'QUADRO_CONTAGENS.csv', 'QUADRO_DEGRAU_1990.csv', 'QUADRO_FINAL.csv', 'QUADRO_HOMOGENEIDADE.csv', 'QUADRO_METRICAS_AUTOR.csv',
                'QUADRO_PIXELS.csv'] and
                tuple(arq['QUADRO_FINAL.csv'][0]) == Q.COLUNAS and len(arq['QUADRO_FINAL.csv']) == len(r['linhas']) and len(arq['QUADRO_CONTAGENS.csv']) == 8 * 2 * 11
                and len(arq['QUADRO_CELULAS.csv']) == 8 * 2 * 11 and arq['QUADRO_PIXELS.csv'], {k: len(x) for k, x in arq.items()})
        sens = [x for x in r['linhas'] if x['papel'] == 'sensibilidade']
        confere('blocos de 1° e 4° ao lado, com a decisão que muda marcada', {x['bloco_graus'] for x in sens} == {1.0, 4.0} and {x['muda_com_o_bloco'] for x in sens if x['classe'] != 'só leitura'} <= {'sim', 'não'}
                and len(sens) == 2 * (66 * 16 + 11 * 4), len(sens))
        # fontes diferentes entre os períodos e a grade inteira
        Q.GM.series_nos_pixels = lambda pasta, meses, pix, curtos, a, b, vistos: (chamadas.append(('DG', pix, curtos)), {curtos[0]: {p: np.full(b - a + 1, 1.0) for p in pix}})[1]
        so = copy.deepcopy(cv)
        for m in so:
            so[m][TX] = {'referência': {st: (d, np.where(d < D(1991), e, 0.0)) for st, (d, e) in cv[m][TX]['referência'].items()}}
        real = dict(guard)
        for k in list(guard):
            if k[0] == TX:
                guard[k] = (guard[k][0], np.where(guard[k][0] < D(1991), guard[k][1], 0.0))
        r2 = faz(c=so, meses=[{'mês': f'{a_}-{m:02d}'} for a_, m in GM.MESES])
        guard.update(real)
        t = next(x for x in r2['degrau_1990'] if x['variável'] == TX and x['região'] == 'Brasil' and x['de'] == 'BR-DWGD')
        confere('DG-2 com a grade inteira: os pixels que mudam e a diferença', t['pixels'] == 13 and t['mediana'] is not None and
                [x for x in chamadas if x[0] == 'DG'][0][2] == ('tasmax',) and not any('DG-2' in x for x in r2['relatório']['avisos']), t)
        sem = {**esc, P: {**esc[P], 'satélite': None}}
        confere('sem satélite na grade, nada sai pela VZ-1(b)', faz(e=sem)['relatório']['VZ-1(b)'] is None)
        # [24/12/2026] item 6 do código único (F-1 e P-0): o tratamento individual
        fase['etapas']['dobras'] = {'grupo': {f'E{i:02d}': i % 10 for i in range(11)} | {'FORA': 0}}
        cand = {v: {n: um(n) for n in ('referência', 'krigagem')} for v in GR.CURTOS}
        pedidos_de = []

        def erros_de(modo, var, n):
            pedidos_de.append((modo, var, n))
            if n == 'satélite' or n == 'referência':
                return cv[modo][var][n]
            return vezes(cv[modo][var]['referência'], 0.1 if var == TX else 3.0)
        real_g = dict(guard)

        def prever2(grade, alvos, cadastro, escolhidos, var, regras, cov, processos):
            x = prever(grade, alvos, cadastro, escolhidos, var, regras, cov, processos)
            f = 0.1 if escolhidos['sem_satélite']['nome'] == 'krigagem' else 1.0
            return dict(x, erros=vezes(x['erros'], f))
        Q.PO.prever = prever2
        graus = []
        Q.GM.degraus, tira = lambda pasta, meses, t, m: (graus.append((meses, t)), [dict.fromkeys(Q.GM.COLUNAS_DEGRAU, 1)])[1], Q.GM.degraus
        com = lambda grade=None, causas=None, e=esc, c=cand: Q.rodar(fase, e, cv, (masc, reg, np.full((6, 8), 700.0)), 'fonte', nas_listas, rg, {'v': 1}, pasta, parte,       # noqa: E731
                                                                 lambda *x: repr(x[0]), 'k1', grade, 1, None, c, erros_de, causas)
        try:
            r1 = r
            trocas_vistas = []
            r = com(lambda t: (trocas_vistas.append(t), [{'mês': '1961-01'}])[1], {(TX, '1961–1990', 'região', 'Sul'): 'serra'})
            t = {(x['variável'], x['período'], x['estrato']): x for x in r['tratamento']}
            x = t[(TX, '1961–1990', 'Sul')]
            confere('F-1: a célula com veto escolhe o método de menor |viés|, e a regra do §4 roda de novo', x['método_nacional'] == 'referência' and x['método_da_célula'] == 'krigagem'
                    and x['situação_antes'].startswith('veto') and GRAUS in x['métricas_com_veto_antes'] and GRAUS not in x['métricas_com_veto_depois'] and x['unidade_do_|viés|'] == '°C'
                    and x['causa'] == 'serra' and t[(TX, '1991–2025', 'Sul')]['causa'] == 'a anotar', x)
            confere('F-1: cada dobra tem o seu método', x['métodos_por_dobra'].split('; ') == [f'{g}: krigagem' for g in range(10)], x['métodos_por_dobra'])
            confere('F-1: só as células com veto, e só elas na tabela', set(t) >= {(TX, p, e) for p in ('1961–1990', '1991–2025') for e in ('Brasil', 'Sul')} and
                    not any(k[0] == P for k in t) and not any(p == ('blocos', P, 'krigagem') for p in pedidos_de), (sorted(t), pedidos_de))
            conjs = vistos[-1][0]
            d, o, prev = conjs[Q.DECIDE]['tasmax']['E03']
            confere('F-1: o quadro novo usa os erros do método da célula, na cruzada, na de uma estação de fora e na guardada', np.allclose(prev - o, 0.1 * erros[TX]['E03'][1])
                    and np.allclose(np.subtract(*conjs['cruzada, uma estação de fora']['tasmax']['E03'][:0:-1]), 0.025 * erros[TX]['E03'][1])
                    and np.allclose(np.subtract(*conjs[Q.GUARDADA]['tasmax']['E12'][:0:-1]), 0.1 * guard[(TX, 'E12')][1]))
            confere('o resto do quadro não muda', all(np.array_equal(conjs[Q.DECIDE]['pr'][st][2], vistos[0][0][Q.DECIDE]['pr'][st][2]) for st in ('E03', 'E12')))
            confere('a derivada na célula com veto segue as variáveis dela', all(x['método_da_célula'] == 'o das variáveis de que é calculada' for x in r['tratamento']
                    if x['variável'] in (Q.NOME['vpd'], Q.NOME['eto'])))
            tv = [x for x in trocas_vistas[0] if x['variável'] == TX]
            confere('a grade recebe o método de cada pixel, por período', len(trocas_vistas) == 1 and [(x['nome'], x['anos'], int(x['máscara'].sum())) for x in tv] ==
                    [('krigagem', (1961, 1990), 47), ('krigagem', (1991, 2025), 47)] and graus[0][1] is trocas_vistas[0], tv)
            av = {(x['assunto'], x['valor']): x['contagem'] for x in r['avisos']}
            confere('o método que muda entre 1990 e 1991 é contado', av[('pixels em que o método da grade própria muda entre 1990 e 1991', TX)] == 0, av)
            arq = {f: list(csv.DictReader(open(os.path.join(pasta, f), encoding='utf-8'))) for f in ('QUADRO_TRATAMENTO.csv', 'QUADRO_ANTES_DO_TRATAMENTO.csv', 'QUADRO_DEGRAU_ENTRE_METODOS.csv')}
            antes = [x for x in arq['QUADRO_ANTES_DO_TRATAMENTO.csv'] if x['variável'] == TX and x['estrato'] == 'Brasil' and x['métrica'] == GRAUS]
            confere('os 3 CSV do tratamento, com o quadro de antes', len(arq['QUADRO_TRATAMENTO.csv']) == len(r['tratamento']) and [x['classe'] for x in antes] == ['veto'] * 2 and
                    len(arq['QUADRO_DEGRAU_ENTRE_METODOS.csv']) == 1, antes)
            # [24/12/2026] item 7: as leituras a mais
            ref = [x for x in r['contra_a_referência'] if x['variável'] == TX and x['métrica'] == GRAUS and x['estrato'] == 'Brasil']
            confere('item 7: a grade própria contra a referência, com a guardada, depois do tratamento', [x['unidades'] for x in ref] == [13, 13] and
                    all(x['classe'] == 'melhora' and abs(x['grade_própria'] - 0.1 * x['referência']) < 1e-6 for x in ref), ref)
            confere('item 7: sem a lista do autor, aviso no lugar da porcentagem', any('lista de estações do autor' in x['valor'] for x in r['avisos']) and r['estações_do_autor'] == [])
            confere('item 7: o CSV da referência', os.path.exists(os.path.join(pasta, 'QUADRO_CONTRA_A_REFERENCIA.csv')))
            # sem método melhor: continua o nacional e vai ao passo 5, uma volta só
            n = len(vistos)
            r = com(c={v: {'referência': um('referência')} for v in GR.CURTOS})
            x = next(x for x in r['tratamento'] if x['variável'] == TX and x['estrato'] == 'Sul')
            confere('sem outro método: o nacional, e o passo 5', x['método_da_célula'] == 'referência' and x['situação_depois'].endswith(Q.PASSO_5) and len(vistos) == n + 1 and
                    r['linhas'] == r1['linhas'] and r['trocas'] == [], x)
            c = next(x for x in r['contagens'] if x['variável'] == TX and x['período'] == '1961–1990' and x['estrato'] == 'Brasil')
            z = next(x for x in r['contagens'] if x['variável'] == P and x['período'] == '1961–1990' and x['estrato'] == 'Brasil')
            confere('P-0: os pixels sem estação da célula com veto ficam com a grade própria, contados', (c['sem_estação_em_célula_com_veto'], c['sem_estação_em_célula_com_veto_%']) ==
                    (34, round(100 * 34 / 47, 2)) and c['ficam_no_BR-DWGD'] == 13 and z['sem_estação_em_célula_com_veto'] is None, c)
            # o satélite na grade: a célula pode ficar com ele ou com outro método calculado
            ruim = copy.deepcopy(cv)
            for m in cv:
                cv[m][P]['satélite'] = vezes(cv[m][P]['referência'], 80.0)
            r = com()
            x = next(x for x in r['tratamento'] if x['variável'] == P and x['período'] == '1991–2025' and x['estrato'] == 'Sul')
            confere('com o satélite na grade, ele é o nacional, e a célula pode trocar por um sem satélite', x['método_nacional'] == 'satélite' and x['método_da_célula'] == 'referência'
                    and [t['nome'] for t in r['trocas'] if t['variável'] == P and t['anos'] == (1991, 2025)] == ['referência'], x)
            cv.update(ruim)
            r = com(causas={(P, '1961–1990', 'região', 'Norte'): 'serra'})
            confere('causa de célula que não foi ao tratamento: aviso; e a situação final diz o passo 5', any('causa anotada' in x['valor'] for x in r['avisos'] if x['assunto'] == 'aviso') and
                    not any(Q.TRATAR in x['situação'] for x in r['células']) and any(Q.PASSO_5 in x['situação'] for x in r['células']))
            erro('causa fora da lista: para', lambda: com(causas={(TX, '1961–1990', 'região', 'Sul'): 'azar'}), 'azar')
        finally:
            Q.PO.prever, Q.GM.degraus = prever, tira
        erro('faltando variável: para', lambda: faz(e={P: esc[P]}), 'seis variáveis')
        erro('sem a fonte do BR-DWGD: para', lambda: faz(f=None), 'fonte do BR-DWGD')
    finally:
        Q.PO.prever, Q.BR.rodar, Q.GM.series_nos_pixels, Q.quadro = guarda
        shutil.rmtree(pasta)


for t in (t_metricas, t_pares, t_marcados, t_unidades, t_celulas, t_dez_anos, t_julgar, t_graus, t_pixel, t_contagens, t_degrau, t_satelite, t_homogeneidade, t_autor, t_so_a_guardada, t_referencia, t_do_autor, t_rodar):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU:', t.__name__, traceback.format_exc()[-900:])
print(f'{OK[0]} ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
