"""Teste sintético da escolha dos candidatos feita uma vez só na P7 (23/12/2026, decidido pela recomendação (rever)): a validação de dentro não usa
o modo da validação de fora, e a escolha pronta dá a mesma saída, número por número, sem tolerância. A rede é a do teste_krigagem_volume_d39.py.
Rodar: python3 -I -B pesquisa/sab_v2/teste_p7_escolha_d39.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import anomalia_d39 as AN  # noqa: E402
import cv_volume_d39 as CV  # noqa: E402
import krigagem_d39 as KR  # noqa: E402
from teste_krigagem_volume_d39 import P, REGRAS, TX, UR, iguais, rede  # noqa: E402

OK, FALHAS = [], []
MODOS = ('blocos', 'uma estação')


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:500])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    confere(nome, False, 'sem erro')


def casos():
    """(nome, função (modo, **mais) -> saída, dobras, número de candidatos)."""
    for var, sat in ((TX, False), (P, True), (UR, False)):
        series, cad, dob, cov = rede(var)
        cands = KR.candidatos(REGRAS, var, satélite=sat)[1 if var == P else 0::3]
        yield (f'krigagem, {var}', lambda modo, s=series, c=cad, d=dob, v=var, k=cands, x=cov, **m:
               KR.validacao_cruzada(s, c, d, v, 'k', k, REGRAS, x, modo, **m), dob, len(cands))
    for var in (TX, P):
        series, cad, dob, cov = rede(var, n=12, anos=True)
        ks = KR.candidatos(REGRAS, var)
        extra = {'limiar': 0.5} if var == P else {'estrato': 'Brasil'}
        # as covariáveis da grade (0) e as das dobras são diferentes
        params = {g: dict(extra, krigagem=ks[k]) for g, k in ((None, 0), (0, 1), (1, 2), (2, 5), (3, 7))}
        cands = AN.candidatos(REGRAS, var)
        yield (f'anomalia, {var}', lambda modo, s=series, c=cad, d=dob, v=var, k=cands, p=params, x=cov, **m:
               AN.validacao_cruzada(s, c, d, v, 'a', k, REGRAS, p, x, modo, **m), dob, len(cands))


def de_dentro(modulo, f):
    """A saída de `f` e o que a validação de dentro devolveu nela."""
    visto, real, roda = [], modulo._de_dentro, CV._roda

    def espia(funcao, tarefas, processos):
        r = roda(funcao, tarefas, 1)
        if funcao is real:
            visto.append(r)
        return r
    CV._roda = espia
    try:
        return f(), visto
    finally:
        CV._roda = roda


def t_escolha(nome, f, dob, n_cand):
    modulo = AN if nome.startswith('anomalia') else KR
    pronta, dentro = de_dentro(modulo, lambda: f('blocos', so_dentro=True))
    confere(f'{nome}: só a escolha, sem os erros', set(pronta) == {'escolhas', 'candidato_da_grade'} and len(dentro) == 1 and n_cand > 1, pronta)
    for modo in MODOS:
        inteira, d = de_dentro(modulo, lambda: f(modo))
        confere(f'{nome}, {modo}: a validação de dentro é a mesma, número por número', d == dentro)
        confere(f'{nome}, {modo}: a escolha é a mesma', all(inteira[k] == pronta[k] for k in pronta), (pronta, inteira['escolhas']))
        com, d = de_dentro(modulo, lambda: f(modo, escolha=pronta))
        confere(f'{nome}, {modo}: com a escolha pronta, a mesma saída e nenhuma validação de dentro', iguais(inteira, com) and not d and len(com['erros']) > 1000)
    # troca o candidato de uma dobra: tem de aparecer nos erros dela, e só nos dela
    outra = {'escolhas': [dict(x, candidato=(x['candidato'] + 1) % n_cand) if x['dobra'] == 2 else x for x in pronta['escolhas']],
             'candidato_da_grade': (pronta['candidato_da_grade'] + 1) % n_cand}
    x, y = f('blocos', escolha=outra), f('blocos', escolha=pronta)
    mudou = {st for st, (_d, e) in x['erros'].por_estacao.items() if e.tolist() != y['erros'].por_estacao[st][1].tolist()}
    confere(f'{nome}: a escolha dada é a usada, dobra a dobra, e volta na saída', mudou and {dob['grupo'][s] for s in mudou} == {2} and
            x['escolhas'] == outra['escolhas'] and x['candidato_da_grade'] == outra['candidato_da_grade'], mudou)
    erro(f'{nome}: escolha de outras dobras para', lambda: f('blocos', escolha=dict(pronta, escolhas=pronta['escolhas'][1:])), 'dobras')
    erro(f'{nome}: candidato que não existe para', lambda: f('blocos', escolha=dict(pronta, candidato_da_grade=n_cand)), 'candidato')


def t_processos():
    nome, f, _dob, _n = next(casos())
    inteira = f('uma estação', processos=2)
    confere(f'{nome}: com 2 processos, igual', iguais(inteira, f('uma estação', escolha=f('blocos', so_dentro=True, processos=2), processos=2)))


if __name__ == '__main__':
    quais = sys.argv[1:]
    for c in casos():
        if not quais or any(q in c[0] for q in quais):
            t_escolha(*c)
    if not quais:
        t_processos()
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
