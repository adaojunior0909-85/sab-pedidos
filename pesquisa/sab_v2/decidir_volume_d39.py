"""Versão de volume da decisão da troca da referência (IN-2, IN-4, HF-1 e IH-1): a mesma saída do limites_d39.decidir, com os
erros em arranjos.

[22/12/2026] Item (25) do "pode" do responsável de 22/12/2026 10:13:33 UTC (R-1 (a)): "quatro versões de volume (duplicatas,
QC, validação cruzada e decisão), aceitas só com a mesma saída das funções de hoje". Escrita depois do teste
pesquisa/sab_v2/teste_decidir_volume_d39.py (rodado antes contra a função vazia).

Nenhuma regra está neste arquivo. O decidir() só usa os erros de cada dia para uma conta: o RMSE de dois métodos em cada
estação, nos dias que os dois têm. Aqui essa conta é feita em arranjos, e o limites_d39._nucleo, o mesmo do decidir() em
listas, faz todo o resto (diferença, blocos de 2°, sorteios, IC, p, Holm, veredito e a regra do satélite, MS-1).

[23/12/2026] IN-4 (4-A): a conta é a do limites_d39._nucleo, que já escolhe uma só troca por variável; teste
pesquisa/sab_v2/teste_in4_d39.py (listas e volume).

[22/12/2026] MS-1: `marcados` (estação × mês da VZ-1) saem das linhas do satélite antes da conta. Teste:
pesquisa/sab_v2/teste_satelite_ms1_d39.py.

Entrada: lista de Erros do cv_volume_d39 (um para cada variável e método; a referência tem o nome 'referência'). Saída: a do
limites_d39.decidir.
Leituras declaradas (⚠): a mesma (variável, método) em dois Erros é ValueError; os erros de cada estação vêm em ordem de data,
sem data repetida, como o cv_volume_d39 os devolve; a soma dos quadrados é a do sum() do Python, nessa ordem.
Só numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import math
from datetime import date

import numpy as np

import limites_d39 as LIM

REFERENCIA = 'referência'


def _rmse(e):
    return math.sqrt(sum((e * e).tolist()) / len(e))


def _presentes(dias, erros):
    ha = ~np.isnan(erros)
    return (dias, erros) if ha.all() else (dias[ha], erros[ha])


def _sem_marcados(dias, erros, marcados_da_estacao):
    """Tira os dias dos meses marcados pela VZ-1 (o mesmo que satelite_d39.tira_marcados, em arranjos)."""
    if not marcados_da_estacao:
        return dias, erros
    meses = (dias - date(1970, 1, 1).toordinal()).astype('datetime64[D]').astype('datetime64[M]').astype(np.int64)
    fica = ~np.isin(meses, [(a - 1970) * 12 + m - 1 for a, m in marcados_da_estacao])
    return dias[fica], erros[fica]


def decidir(erros, regras, marcados=None):
    """A mesma saída de limites_d39.decidir(erros em lista, regras, marcados)."""
    por = {}
    for o in erros:
        if (o.variavel, o.nome) in por:
            raise ValueError(f'dois conjuntos de erros para {o.variavel}, {o.nome}')
        por[(o.variavel, o.nome)] = o
    conc_por_var, pos = {}, {}
    for (var, metodo), o in por.items():
        for st, (dias, es) in o.por_estacao.items():
            if not len(_presentes(dias, es)[1]):
                continue
            conc = conc_por_var.setdefault(var, set())
            if metodo != REFERENCIA:
                conc.add(metodo)
            p = o.cad[st]
            pos[(var, st)] = (p['latitude'], p['longitude'])
    sat = regras['decisão'].get('satélite')
    marcas = {}
    for st, (ano, mes) in marcados or []:
        marcas.setdefault(st, set()).add((ano, mes))

    def dif(var, a, b):
        oa, ob = por.get((var, a)), por.get((var, b))
        if oa is None or ob is None:
            return {}
        do_sat = sat is not None and var == sat['variável'] and a == sat['método']
        out = {}
        for st, (dias, es) in oa.por_estacao.items():
            if st not in ob.por_estacao:
                continue
            dias, es = _presentes(dias, es)
            if do_sat:
                dias, es = _sem_marcados(dias, es, marcas.get(st))
            dias_b, es_b = _presentes(*ob.por_estacao[st])
            _d, i, j = np.intersect1d(dias, dias_b, assume_unique=True, return_indices=True)
            if len(i):
                out[st] = _rmse(es[i]) - _rmse(es_b[j])
        return out

    return LIM._nucleo(conc_por_var, dif, lambda var, st: pos[(var, st)], regras, marcados)
