"""Teste da homogeneidade da precipitação com o satélite (satelite_hom_d39.py; SH-1), escrito ANTES do código (regra 5).
Dados sintéticos. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_satelite_hom_d39.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qc_d39 as QC                   # noqa: E402
import regras_producao_d39 as REG     # noqa: E402
import satelite_hom_d39 as SH         # noqa: E402

OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:400])


RG = REG.regras()
HR = RG['homogeneidade']


def m(ano, mes=1):
    return ano * 12 + mes - 1


MESES = list(range(m(1961), m(2026)))


def estacao(rng, degrau=0.0, meses=MESES):
    med = {t: float(v) for t, v in zip(meses, rng.gamma(4.0, 30.0, len(meses)) + 1)}
    ruido = rng.normal(0, 0.1, (2, len(meses)))
    a = {t: med[t] * math.exp(ruido[0, i] + (degrau if t >= m(1981) else 0.0)) for i, t in enumerate(meses)}
    b = {t: med[t] * math.exp(ruido[1, i]) for i, t in enumerate(meses)}
    return med, a, b


def monta(n_degrau, n_limpa, degrau=0.8):
    rng = np.random.default_rng(5)
    med, a, b, cad = {}, {}, {}, []
    for i in range(n_degrau + n_limpa):
        e = f'E{i:02d}'
        med[e], a[e], b[e] = estacao(rng, degrau if i < n_degrau else 0.0)
        cad.append({'estação': e, 'rede': 'INMET convencional', 'região': RG['regiões'][i % 2]})
    return med, a, b, cad


def t_mcnemar():
    confere('5 só em (a): p = 1/32', abs(SH.mcnemar_unilateral(5, 0) - 1 / 32) < 1e-12)
    confere('4 só em (a): p = 1/16, não barra', abs(SH.mcnemar_unilateral(4, 0) - 1 / 16) < 1e-12)
    confere('sem discordantes: p = 1', SH.mcnemar_unilateral(0, 0) == 1.0)
    esp = sum(math.comb(10, k) for k in range(7, 11)) / 2 ** 10
    confere('7 contra 3', abs(SH.mcnemar_unilateral(7, 3) - esp) < 1e-12)


def t_quebra():
    rng = np.random.default_rng(1)
    y = rng.normal(0, 0.1, len(MESES)) + np.where(np.array(MESES) >= m(1981), 0.8, 0.0)
    s = dict(zip(MESES, y))
    q = SH.quebras(s, RG)
    confere('degrau em 1981 achado', any(abs(x - m(1981)) <= HR['concordância_pettitt_snht_meses'] for x in q), q)
    confere('o mesmo que o item 9 do qc_d39', q == QC._quebras(s, HR, RG['semente'], {}), q)
    plano = dict(zip(MESES, np.random.default_rng(2).normal(0, 0.1, len(MESES))))
    confere('sem degrau, sem quebra em 1981', not any(abs(x - m(1981)) <= HR['concordância_pettitt_snht_meses']
                                                     for x in SH.quebras(plano, RG)))
    confere('quebra em 1981: a até 12 meses de jan/1981', SH.quebra_em_1981([m(1982, 1)], RG)
            and SH.quebra_em_1981([m(1980, 1)], RG) and not SH.quebra_em_1981([m(1982, 2), m(1979, 12)], RG))


def t_ciclo():
    # [24/12/2026] item 10 do código único: a série perde a média de cada mês do calendário, como na homogeneidade
    rng = np.random.default_rng(3)
    ciclo = {k: 0.9 * math.sin(2 * math.pi * k / 12) for k in range(12)}
    y = {t: float(rng.normal(0, 0.1)) for t in MESES if t % 5}                            # com furos
    limpa = SH.sem_ciclo(y)
    confere('os mesmos meses', set(limpa) == set(y))
    confere('média zero em cada mês do calendário', all(abs(sum(v for t, v in limpa.items() if t % 12 == k)) < 1e-9 for k in range(12)))
    com = SH.sem_ciclo({t: v + ciclo[t % 12] for t, v in y.items()})
    confere('o ciclo some por inteiro', all(abs(com[t] - limpa[t]) < 1e-9 for t in y))
    confere('a entrada não muda', abs(sum(y.values()) - sum(limpa.values())) > 1e-9)
    # com um ciclo forte na previsão (igual em (a) e (b)), o resultado é o mesmo que sem ele
    med, a, b, cad = monta(8, 4, degrau=0.25)
    sem = SH.decide(med, a, b, set(), cad, RG)
    a2, b2 = ({e: {t: v * math.exp(ciclo[t % 12]) for t, v in s.items()} for e, s in x.items()} for x in (a, b))
    r = SH.decide(med, a2, b2, set(), cad, RG)
    confere('degrau pequeno achado com o ciclo na série', sem['só_em_a'] == 8 and r == sem, (sem, r))


def t_decide():
    med, a, b, cad = monta(8, 4)
    r = SH.decide(med, a, b, set(), cad, RG)
    confere('8 degraus só com o satélite: não entra', r['entra'] is False and r['só_em_a'] == 8 and r['só_em_b'] == 0
            and r['p'] == SH.mcnemar_unilateral(8, 0) and r['testadas'] == 12, r)
    reg = r['por_região']
    confere('contagens por região', sum(x['testadas'] for x in reg.values()) == 12
            and sum(x['quebras_a'] for x in reg.values()) == 8 and sum(x['quebras_b'] for x in reg.values()) == 0, reg)
    med, a, b, cad = monta(3, 6)
    r = SH.decide(med, a, b, set(), cad, RG)
    confere('3 degraus não bastam: entra', r['entra'] is True and r['só_em_a'] == 3, r)


def t_meses():
    med, a, b, cad = monta(8, 0)
    # 0 mm na medida ou numa previsão e o marcado pela VZ-1 saem das duas contas
    for e in med:
        med[e][m(1965)] = 0.0
        a[e][m(1966)] = 0.0
        b[e][m(1967)] = 0.0
        a[e][m(1968)] = float('nan')
    for t in (m(1960, 3), m(2026, 3)):                                        # fora de 1961–2025
        med['E00'][t], a['E00'][t], b['E00'][t] = 100.0, 100.0, 100.0
    usados = SH.meses_das_duas(med['E00'], a['E00'], b['E00'], {m(1969)}, RG)
    confere('só 1961–2025', min(usados) >= m(1961) and max(usados) <= m(2025, 12), (min(usados), max(usados)))
    confere('meses que saem', all(t not in usados for t in (m(1965), m(1966), m(1967), m(1968), m(1969)))
            and len(usados) == len(MESES) - 5, len(usados))
    # menos de 72 meses de um lado: a estação não é testada
    curta = {t: v for t, v in med['E01'].items() if t >= m(1975, 2)}          # 71 meses até dez/1980
    med2 = dict(med)
    med2['E01'] = curta
    r = SH.decide(med2, a, b, set(), cad, RG)
    confere('71 meses antes: fora', r['testadas'] == 7, r['testadas'])
    curta = {t: v for t, v in med['E01'].items() if t >= m(1975)}             # 72 meses
    med2['E01'] = curta
    confere('72 meses antes: dentro', SH.decide(med2, a, b, set(), cad, RG)['testadas'] == 8)
    r = SH.decide(med, a, b, {(e, t) for e in med for t in MESES}, cad, RG)
    confere('nenhuma estação testável: não entra', r['entra'] is False and r['testadas'] == 0, r)


for t in (t_mcnemar, t_quebra, t_ciclo, t_decide, t_meses):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
