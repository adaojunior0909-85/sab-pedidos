"""Homogeneidade da precipitação com o satélite antes de ele entrar na grade (IN-8; SH-1), D39.

[23/12/2026] Escolha SH-1 do responsável (23/12/2026, 04:33:25 UTC): "se o satélite (CHIRPS) passar pela MS-1, a mudança de
método em 1981 é testada antes de ele entrar na grade. Em cada estação da grade, de 1961 a 2025, a série é a mensal do logaritmo
da razão entre a precipitação prevista na validação cruzada de fora e a medida. Ela é feita duas vezes: (a) com o método sem
satélite até 31/12/1980 e o método com CHIRPS de 01/01/1981 em diante; (b) com o método sem satélite no período inteiro. [...]
As duas contas usam os mesmos meses: válidos, sem 0 mm na medida nem nas duas previsões e sem os marcados pela VZ-1. Entram as
estações com pelo menos 72 desses meses até dezembro de 1980 e pelo menos 72 de janeiro de 1981 em diante. Os testes são os do
item 9 (Pettitt e SNHT, α = 0,01, n efetivo, segmentação binária). [...] há quebra em 1981 quando os dois testes concordam a até
12 meses e a data média fica a até 12 meses de janeiro de 1981. O satélite não entra se as estações com quebra em 1981 forem
significativamente mais numerosas em (a) do que em (b) (teste exato de McNemar nas mesmas estações, unilateral, p < 0,05, no
Brasil, fora da família de Holm da HF-1). Se nenhuma estação puder ser testada, ele também não entra. [...] As contagens são
publicadas por região, com o número de estações testadas." Código pela exceção de 23/12/2026 04:55:37 UTC. Escrito depois do
teste pesquisa/sab_v2/teste_satelite_hom_d39.py (rodado antes contra o módulo vazio).
⚠ Quem chama tira a guardada, não repete código de estação entre redes e confere que a e b são iguais até 12/1980.

Entrada de `decide`: medida, prevista_a, prevista_b = {estação: {mês: total em mm}}, mês = ano × 12 + mês do ano − 1, só os
meses válidos; vz1 = {(estação, mês)} marcados; cadastro com 'estação' e 'região'. As estações são as da grade (quem chama tira a
guardada).

Leituras declaradas (⚠), "decidido pela recomendação" (exceção de 23/12), para o responsável rever:
  (1) os testes são os do item 9 como o qc_d39 os roda (qc_d39._quebras, com a semente do regras); a data da quebra é o primeiro
      mês com valor a partir da data média;
  (2) entre os meses usados, "sem 0 mm" tira o mês em que a medida ou uma das duas previsões é 0 (ou sem valor);
  (3) [24/12/2026] substituída por decisão do responsável (item 10 do código único): a série do ln da razão perde o ciclo do
      ano antes dos testes, como no item 9 do qc_d39: sai a média de cada mês do calendário, contada só nos meses usados e em
      cada uma das duas contas. Antes, a série entrava sem tirar essa média.
⚠ Fica para o código do concorrente com satélite (ainda sem código): o que o método com CHIRPS faz em 01/01/1981 (sem CHIRPS
pela JD-1) e nos dias sem o produto; a escolha do "método sem satélite" (4-A ou referência) e o total mensal das previsões.
Só numpy e módulos do D39. Não lê arquivo, não grava nada; a entrada não muda.
"""
import math

import qc_d39 as QC

JANEIRO_1981 = 1981 * 12
ALFA_MCNEMAR = 0.05                                                          # SH-1 (o único número novo)


def quebras(serie, regras, cache=None):
    """Os meses das quebras do item 9 numa série {mês: valor}."""
    return QC._quebras(serie, regras['homogeneidade'], regras['semente'], {} if cache is None else cache)


def sem_ciclo(serie):
    """A série {mês: valor} menos a média de cada mês do calendário (o mesmo cálculo da serie_ref do qc_d39)."""
    por_mes = {}
    for t, x in serie.items():
        por_mes.setdefault(t % 12, []).append(x)
    media = {m: sum(xs) / len(xs) for m, xs in por_mes.items()}
    return {t: x - media[t % 12] for t, x in serie.items()}


def quebra_em_1981(meses, regras):
    janela = regras['homogeneidade']['confirmação_meses']
    return any(abs(t - JANEIRO_1981) <= janela for t in meses)


def mcnemar_unilateral(b, c):
    """p exato de haver tantas ou mais só em (a): P(X ≥ b), X ~ binomial(b + c, 0,5)."""
    n = b + c
    return sum(math.comb(n, k) for k in range(b, n + 1)) / 2 ** n


def meses_das_duas(medida, a, b, marcados, regras):
    """Os meses usados nas duas contas de uma estação, só de 1961 a 2025 (regras['saídas'])."""
    primeiro, depois = regras['saídas']['ano_inicial'] * 12, (regras['saídas']['ano_final'] + 1) * 12
    def bom(x):
        return x is not None and x == x and x > 0
    return [t for t in sorted(medida) if primeiro <= t < depois and t not in marcados and bom(medida[t])
            and bom(a.get(t)) and bom(b.get(t))]


def decide(medida, prevista_a, prevista_b, vz1, cadastro, regras):
    """{'entra', 'p', 'só_em_a', 'só_em_b', 'testadas', 'por_região': {região: {testadas, quebras_a, quebras_b}}}."""
    hr = regras['homogeneidade']
    mínimo = hr['meses_válidos_mínimos_de_cada_lado']
    região = {str(c['estação']): c.get('região') for c in cadastro}
    marcados = {}
    for e, t in vz1:
        marcados.setdefault(str(e), set()).add(t)
    por_região, só_a, só_b, testadas, cache = {}, 0, 0, 0, {}
    for e in sorted(medida, key=str):
        med, a, b = medida[e], prevista_a.get(e, {}), prevista_b.get(e, {})
        meses = meses_das_duas(med, a, b, marcados.get(str(e), set()), regras)
        if sum(t < JANEIRO_1981 for t in meses) < mínimo or sum(t >= JANEIRO_1981 for t in meses) < mínimo:
            continue
        testadas += 1
        qa, qb = (quebra_em_1981(quebras(sem_ciclo({t: math.log(p[t] / med[t]) for t in meses}), regras, cache), regras)
                  for p in (a, b))
        só_a += qa and not qb
        só_b += qb and not qa
        r = por_região.setdefault(região.get(str(e)), {'testadas': 0, 'quebras_a': 0, 'quebras_b': 0})
        r['testadas'] += 1
        r['quebras_a'] += qa
        r['quebras_b'] += qb
    p = mcnemar_unilateral(só_a, só_b)
    return {'entra': testadas > 0 and not p < ALFA_MCNEMAR, 'p': p, 'só_em_a': só_a, 'só_em_b': só_b, 'testadas': testadas,
            'por_região': por_região}
