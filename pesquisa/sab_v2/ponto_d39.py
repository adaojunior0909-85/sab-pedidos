"""A grade final no ponto de uma estação que não está na grade: a previsão do método escolhido, nos dias medidos dela (D39).

[23/12/2026] Item (6) da fila de código do responsável; serve às séries curtas (CT-1: "a grade final prevê o valor dela no ponto da
estação, nos dias aprovados dela, do mesmo modo que na rede guardada") e à rede guardada (§3, passo 6). Escrito depois do teste
pesquisa/sab_v2/teste_series_curtas_d39.py, que confere o valor contra o do grade_d39 no mesmo lugar.

Como: nenhuma conta nova. É a validacao_cruzada de cada concorrente com duas dobras, a grade e os alvos, em que só os alvos são
previstos, sem eles no treino. O variograma, o coeficiente da altitude e as normais saem, então, de todas as estações da grade.

Leituras declaradas (⚠, para a revisão):
  ⚠ a coordenada, a altitude e as covariáveis são as da própria estação ("no ponto"), e não as do centro do pixel;
  ⚠ a estação da grade a até 1 km do alvo é usada, porque a grade final a usa (na rede guardada não há: as gêmeas já saíram, RG-6);
  ⚠ um alvo nunca é vizinho de outro;
  ⚠ com o satélite escolhido: desde 01/01/1981, no dia em que ele não prevê vale o método sem satélite (PS-1), e o dia é contado,
    como no satelite_1981_d39.
Só numpy e módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import numpy as np

import anomalia_d39 as AN
import cv_volume_d39 as CV
import duas_etapas_d39 as DE
import gradiente_d39 as GD
import krigagem_d39 as KR
import satelite_1981_d39 as S8


def _um(series, cadastro, dobras, variavel, escolhido, regras, cov, processos, alvos):
    met, cand, nome = escolhido['método'], escolhido['candidato'], escolhido['nome']
    k = {'modo': 'blocos', 'processos': processos, 'alvos': alvos}
    if met == 'anomalia':
        params = {g: cand for g in (None, 0, 1)}
        so = [{'variável': variavel, 'interpolador': cand['interpolador']}]
        r = AN.validacao_cruzada(series, cadastro, dobras, variavel, nome, so, regras, params, cov, **k)
    elif met == 'krigagem':
        r = KR.validacao_cruzada(series, cadastro, dobras, variavel, nome, [cand], regras, cov, **k)
    elif met == 'gradiente':
        r = GD.validacao_cruzada(series, cadastro, dobras, variavel, nome, [cand], regras, **k)
    elif met == 'duas etapas':
        r = DE.validacao_cruzada(series, cadastro, dobras, variavel, nome, [cand], regras, **k)
    else:
        r = CV.validacao_cruzada(series, cadastro, dobras, variavel, nome, met, [cand], regras, **k)
    return r['erros'].por_estacao, (r.get('contagens') or {}).get('da_referência', 0)


def prever(grade, alvos, cadastro, escolhidos, variavel, regras, covariaveis=None, processos=1):
    """{'erros': {estação: (dias, previsto − medido)}, 'dias_sem_satélite': {estação: dias}, 'da_referência': estação × dia da S-1 (o método sem
    satélite, antes da troca pelo satélite)}. `grade` e `alvos`: {(rede, estação, variável):
    Serie} limpas; `escolhidos`: {'sem_satélite': {'nome', 'método', 'candidato'}, 'satélite': o mesmo, ou None}, a saída
    r['escolhidos'][variável] do programa; `covariaveis`: {nome: {estação: Serie}} nas estações da grade e nos alvos."""
    g = {k: s for k, s in grade.items() if k[2] == variavel}
    a = {k: s for k, s in alvos.items() if k[2] == variavel and len(s.dia)}
    nomes, quem = {k[1] for k in g}, {k[1] for k in a}
    if nomes & quem:
        raise ValueError(f'{variavel}: alvo que está na grade: {sorted(nomes & quem, key=str)[:5]}')
    if not quem or not nomes:
        return {'erros': {}, 'dias_sem_satélite': {}, 'da_referência': 0}
    dobras = {'grupo': {**{st: 0 for st in nomes}, **{st: 1 for st in quem}}, 'sítios': []}
    series = {**g, **a}
    sem, da_ref = _um(series, cadastro, dobras, variavel, escolhidos['sem_satélite'], regras, covariaveis, processos, quem)
    if escolhidos.get('satélite') is None:
        return {'erros': sem, 'dias_sem_satélite': {}, 'da_referência': da_ref}
    sat, _da_ref = _um(series, cadastro, dobras, variavel, escolhidos['satélite'], regras, covariaveis, processos, quem)
    out, n = {}, {}
    nada = (np.zeros(0, np.int32), np.zeros(0))
    for st in quem:
        d0, e0 = sem.get(st, nada)
        d1, e1 = sat.get(st, nada)
        vale = d1 >= S8.INICIO_DO_SATELITE
        d1, e1 = d1[vale], e1[vale]
        fica = ~np.isin(d0, d1)
        n[st] = d0[fica & (d0 >= S8.INICIO_DO_SATELITE)]
        d, e = np.concatenate([d0[fica], d1]), np.concatenate([e0[fica], e1])
        o = np.argsort(d, kind='stable')
        if len(d):
            out[st] = (d[o].astype(np.int32), e[o])
    return {'erros': {st: out[st] for st in sorted(out, key=CV._oc1)}, 'dias_sem_satélite': n, 'da_referência': da_ref}
