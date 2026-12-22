"""Versão de volume da decisão da troca da referência (IN-2, IN-4, HF-1 e IH-1): a mesma saída do limites_d39.decidir, com os
erros em arranjos.

[22/12/2026] Item (25) do "pode" do responsável de 22/12/2026 10:13:33 UTC (R-1 (a)): "quatro versões de volume (duplicatas,
QC, validação cruzada e decisão), aceitas só com a mesma saída das funções de hoje". Escrita depois do teste
pesquisa/sab_v2/teste_decidir_volume_d39.py (rodado antes contra a função vazia).

Nenhuma regra está neste arquivo. O decidir() de hoje só usa os erros de cada dia para uma conta: o RMSE do concorrente e o da
referência em cada estação, nos dias que os dois têm. Aqui essa conta é feita em arranjos, e o próprio limites_d39.decidir faz
todo o resto (diferença, blocos de 2°, sorteios, IC, p, Holm e veredito): cada par (concorrente, estação) vai para ele como um
dia só, em que o erro do concorrente é o RMSE dele e o da referência é o dela. O RMSE de um valor só é o próprio valor (a raiz
quadrada do quadrado de um número de ponto flutuante positivo é exata), e a diferença sai a mesma.

Entrada: lista de Erros do cv_volume_d39 (um para cada variável e método; a referência tem o nome 'referência'). Saída: a do
limites_d39.decidir.
Leituras declaradas (⚠): a mesma (variável, método) em dois Erros é ValueError; os erros de cada estação vêm em ordem de data,
sem data repetida, como o cv_volume_d39 os devolve; a soma dos quadrados é a do sum() do Python, nessa ordem.
Só numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import math

import numpy as np

import limites_d39 as LIM

REFERENCIA = 'referência'


def _rmse(e):
    return math.sqrt(sum((e * e).tolist()) / len(e))


def _presentes(dias, erros):
    ha = ~np.isnan(erros)
    return (dias, erros) if ha.all() else (dias[ha], erros[ha])


def decidir(erros, regras):
    """A mesma saída de limites_d39.decidir(erros em lista, regras)."""
    por = {}
    for o in erros:
        if (o.variavel, o.nome) in por:
            raise ValueError(f'dois conjuntos de erros para {o.variavel}, {o.nome}')
        por[(o.variavel, o.nome)] = o
    linhas = []
    for var in sorted({v for v, _m in por}):
        ref = por.get((var, REFERENCIA))
        conc = sorted(m for v, m in por if v == var and m != REFERENCIA)
        for c, metodo in enumerate(conc):
            o, algum, com_erro = por[(var, metodo)], False, None

            def linha(m, st, dia, erro, o=o, var=var):
                p = o.cad[st]
                linhas.append({'variável': var, 'método': m, 'estação': st, 'latitude': p['latitude'],
                               'longitude': p['longitude'], 'data': dia, 'erro': erro})
            for st, (dias, es) in o.por_estacao.items():
                dias, es = _presentes(dias, es)
                if not len(es):
                    continue
                com_erro = st
                if ref is None or st not in ref.por_estacao:
                    continue
                dias_r, es_r = _presentes(*ref.por_estacao[st])
                _d, a, b = np.intersect1d(dias, dias_r, assume_unique=True, return_indices=True)
                if not len(a):
                    continue
                algum = True
                linha(metodo, st, c, _rmse(es[a]))
                linha(REFERENCIA, st, c, _rmse(es_r[b]))
            if not algum and com_erro is not None:           # sem nenhum dia em comum: o decidir de hoje dá p = 1 e o aviso
                linha(metodo, com_erro, -1 - c, 0.0)
    return LIM.decidir(linhas, regras)
