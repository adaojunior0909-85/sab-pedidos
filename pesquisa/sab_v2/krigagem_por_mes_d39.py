"""A escolha dos candidatos da krigagem (e do satélite) feita um mês do ano por vez, para caber em menos memória.

[28/12/2026] RASCUNHO, plano B do piloto da validação cruzada (nº 538): o responsável pediu para deixar pronto, sem disparar (28/12/2026, 14:16 UTC).
Só muda a execução: nenhuma regra, margem, candidato ou número do protocolo está aqui. O variograma da krigagem_d39 já é ajustado por mês do ano
(VG-1), e a regressão, as vizinhas e a previsão são de cada dia; então um mês do ano não usa nada dos outros. O RMSE de cada estação é de todos os
dias: aqui a soma dos quadrados passa de um mês para o outro sem arredondar (soma_exata), e o resultado é o mesmo, bit a bit.
Só faz a validação de dentro de um pedaço de estações (so_dentro com alvos, do pedacos_d39). A conta é toda da krigagem_d39."""
import math
import os

import numpy as np

import cv_volume_d39 as CV
import krigagem_d39 as KR


def soma_exata(xs):
    """Poucos números cuja soma exata é a de `xs`: juntar as listas de vários meses num fsum dá o fsum de tudo."""
    xs, partes = list(xs), []
    while True:
        s = math.fsum(xs)
        if s == 0.0:
            return partes
        partes.append(s)
        xs.append(-s)


def _do_mes(s, calendario):
    """A série só com os dias do mês, numerados pelo lugar deles em `calendario`. Dia fora do calendário (antes ou depois das estações) sai."""
    fica = np.isin(s.dia, calendario)
    return s._replace(dia=np.searchsorted(calendario, s.dia[fica]).astype(np.int32), valor=s.valor[fica], status=s.status[fica], horas=s.horas[fica])


def _de_dentro(i):
    """Como o krigagem_d39._de_dentro, com (dias previstos, soma exata dos quadrados) no lugar do RMSE."""
    r = KR._REDE
    h = int(r.grupo[i])
    out = {}
    for g in [None] + [g for g in sorted(set(r.grupo.tolist())) if g != h]:
        fora = [h] if g is None else [h, g]
        out[g] = []
        for _d, e in r.erros(i, fora, fora, r.cands):
            e = e[~np.isnan(e)]
            out[g].append((len(e), soma_exata((e * e).tolist())))
    return out


def escolha_por_mes(series, cadastro, dobras, variavel, candidatos, regras, covariaveis, processos, alvos):
    """{'dentro': ...}, igual ao krigagem_d39.validacao_cruzada(..., so_dentro=True, alvos=alvos)."""
    grupo = dobras['grupo']
    cad = {c['estação']: c for c in cadastro if c['estação'] in grupo}
    faltam = sorted(set(grupo) - set(cad), key=CV._oc1)
    if faltam:
        raise ValueError(f'estações de dobras sem cadastro: {faltam}')
    minhas = {k: s for k, s in series.items() if k[2] == variavel and k[1] in grupo and len(s.dia)}
    usadas = {c for cand in candidatos for c in cand['covariáveis'] if c != 'altitude'}
    com = {k[1] for k in minhas}
    cov = {c: {st: s for st, s in (covariaveis or {}).get(c, {}).items() if st in com} for c in usadas}
    ests = sorted(grupo, key=CV._oc1)
    vistas = set()
    for _r, st, var in series:                                             # como a krigagem_d39._Rede, antes de separar os meses
        if var == variavel and st in grupo:
            if st in vistas:
                raise ValueError(f'a estação {st} tem {var} em duas redes')
            vistas.add(st)
    processos = int(os.environ.get('D39_PROCESSOS_ESCOLHA') or processos)         # [29/12/2026] diagnóstico da memória: só muda a execução
    quem = [i for i, st in enumerate(ests) if st in alvos]
    grupos = sorted(set(grupo.values()))
    meus = sorted({grupo[ests[i]] for i in quem})
    total = {i: {} for i in quem}
    todos = np.arange(min(int(s.dia[0]) for s in minhas.values()), max(int(s.dia[-1]) for s in minhas.values()) + 1) if minhas else np.zeros(0, int)
    meses = KR._meses(todos) if len(todos) else todos
    for mes in np.unique(meses).tolist() or [None]:
        calendario = todos[meses == mes]
        do_mes = {k: _do_mes(s, calendario) for k, s in minhas.items()}
        KR._REDE = rede = KR._Rede({k: s for k, s in do_mes.items() if len(s.dia)}, cad, dobras, variavel, candidatos,
                                   {c: {st: _do_mes(s, calendario) for st, s in x.items()} for c, x in cov.items()}, regras)
        # o calendário inteiro do mês, mesmo nos dias sem nenhuma estação: os lotes de 200 dias do variograma caem nos mesmos lugares de hoje
        rede.ini, rede.fim, rede.base = rede.ini + rede.d0, rede.fim + rede.d0, rede.base - rede.d0
        rede.d0, rede.dias, rede.mes = 0, np.arange(len(calendario)), np.full(len(calendario), mes)
        try:
            print(f'plano B: mês {mes}: variogramas ({len(meus)} grupos, {processos} processo(s))', flush=True)
            rede.prepara([(frozenset([h]), covs) for h in meus for covs in rede._valido]
                         + [(frozenset([h, g]), covs) for h in meus for g in grupos if g != h for covs in rede._valido], processos)
            print(f'plano B: mês {mes}: estações ({len(quem)})', flush=True)
            for i, x in zip(quem, CV._roda(_de_dentro, quem, processos)):
                for g, cands in x.items():
                    antes = total[i].setdefault(g, [(0, [])] * len(cands))
                    total[i][g] = [(n + m, a + b) for (n, a), (m, b) in zip(antes, cands)]
        finally:
            KR._REDE = rede = None
    return {'dentro': {ests[i]: {g: [math.sqrt(math.fsum(p) / n) if n else None for n, p in x] for g, x in total[i].items()} for i in quem}}


def validacao_cruzada(series, cadastro, dobras, variavel, nome, candidatos, regras, covariaveis=None, modo='blocos', processos=1, alvos=None,
                      so_dentro=False, escolha=None, original=KR.validacao_cruzada):
    """No lugar da krigagem_d39.validacao_cruzada: só o pedaço da escolha é feito por mês; o resto segue na de sempre."""
    if so_dentro and alvos is not None and escolha is None and len(candidatos) > 1 and modo in ('blocos', 'uma estação'):
        print('plano B: esta escolha é feita um mês do ano por vez', flush=True)
        return escolha_por_mes(series, cadastro, dobras, variavel, candidatos, regras, covariaveis, processos, alvos)
    return original(series, cadastro, dobras, variavel, nome, candidatos, regras, covariaveis, modo, processos, alvos, so_dentro, escolha)
