"""Teste sintético da escolha por mês do ano: igual, sem tolerância, à da krigagem_d39. Só valores inventados.
Rodar: python3 -B pesquisa/sab_v2/teste_krigagem_por_mes_d39.py"""
import math
import os
import random
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import krigagem_d39 as KR                                                              # noqa: E402
import krigagem_por_mes_d39 as KM                                                      # noqa: E402
import teste_krigagem_volume_d39 as T                                                  # noqa: E402  (só a rede inventada)

falhas = 0


def confere(cond, nome):
    global falhas
    falhas += not cond
    print(('  ok   ' if cond else '  FALHA ') + nome, flush=True)


rnd = random.Random(5)
for _ in range(200):
    xs = [rnd.uniform(0, 1) ** 9 * 10 ** rnd.randint(-8, 8) for _ in range(300)]
    if math.fsum([p for a in range(0, 300, 37) for p in KM.soma_exata(xs[a:a + 37])]) != math.fsum(xs):
        confere(False, 'a soma por partes é a soma de tudo')
        break
else:
    confere(True, 'a soma por partes é a soma de tudo, em 200 listas')

for var, sat, nd, semente in ((T.P, False, 230, 11), (T.P, True, 800, 3), (T.TX, False, 420, 7), (T.UR, False, 230, 5)):
    series, cad, dob, cov = T.rede(var, nd=nd, semente=semente)
    cands = KR.candidatos(T.REGRAS, var, satélite=sat)
    ests = [c['estação'] for c in cad]
    for alvos in (ests, [e for e in ests if dob['grupo'][e] == 2], ['E09']):           # a E09 não tem a variável
        a = KR.validacao_cruzada(series, cad, dob, var, 'k', cands, T.REGRAS, cov, 'blocos', so_dentro=True, alvos=alvos)
        for processos in (1, 2):
            b = KM.validacao_cruzada(series, cad, dob, var, 'k', cands, T.REGRAS, cov, 'blocos', processos, alvos=alvos, so_dentro=True)
            confere(a == b and [list(x) for x in a['dentro'].values()] == [list(x) for x in b['dentro'].values()] and list(a['dentro']) == list(b['dentro']),
                    f'{var}{" com satélite" if sat else ""}, {nd} dias, {len(alvos)} estações, {processos} processo(s): igual, bit a bit')
    confere(any(v is not None for x in a['dentro'].values() for r in x.values() for v in r) is False, 'estação sem a variável: sem RMSE nos dois')
    x, y = (f(series, cad, dob, var, 'k', cands[::3], T.REGRAS, cov, 'uma estação') for f in (KR.validacao_cruzada, KM.validacao_cruzada))
    confere(T.iguais(x, y), f'{var}: fora do pedaço da escolha, a conta é a de sempre')
# [29/12/2026] diagnóstico: a escolha diz em que mês está (só contagens) e o número de processos pode ser dado pelo ambiente
import contextlib  # noqa: E402
import io  # noqa: E402
import os  # noqa: E402

series, cad, dob, cov = T.rede(T.P, nd=230, semente=11)
cands = KR.candidatos(T.REGRAS, T.P)
ests = [c['estação'] for c in cad]
vistos, original_roda = [], KM.CV._roda
KM.CV._roda = lambda f, t, p: (vistos.append(p), original_roda(f, t, 1))[1]
os.environ['D39_PROCESSOS_ESCOLHA'] = '1'
saida = io.StringIO()
try:
    with contextlib.redirect_stdout(saida):
        KM.validacao_cruzada(series, cad, dob, T.P, 'k', cands, T.REGRAS, cov, 'blocos', 2, alvos=ests, so_dentro=True)
finally:
    KM.CV._roda = original_roda
    del os.environ['D39_PROCESSOS_ESCOLHA']
confere(vistos and set(vistos) == {1}, 'D39_PROCESSOS_ESCOLHA=1 vale no lugar dos 2 processos')
confere('plano B: mês 1: variogramas' in saida.getvalue() and 'plano B: mês 1: estações' in saida.getvalue(), 'o LOG diz o mês e a etapa')
confere(all(e not in saida.getvalue() for e in ests), 'o LOG não traz nome de estação')
# estações que começam depois do primeiro dia da série, com falhas: o calendário de cada mês tem dias sem ninguém
for var, sat, semente in ((T.P, False, 1), (T.P, True, 2), (T.TX, False, 3)):
    series, cad, dob, cov = T.rede(var, nd=800, semente=semente)
    rng = np.random.default_rng(semente)
    cortadas = {}
    for k, s in series.items():
        fica = s.dia >= T.D0 + int(rng.integers(0, 90))
        if k[1] == 'E00':
            fica = rng.random(len(s.dia)) > 0.3
        else:
            fica &= s.dia < T.D0 + 800 - int(rng.integers(0, 90))
        cortadas[k] = s._replace(dia=s.dia[fica], valor=s.valor[fica], status=s.status[fica], horas=s.horas[fica])
    ests = [c['estação'] for c in cad]
    cands = KR.candidatos(T.REGRAS, var, satélite=sat)
    a = KR.validacao_cruzada(cortadas, cad, dob, var, 'k', cands, T.REGRAS, cov, 'blocos', so_dentro=True, alvos=ests)
    b = KM.validacao_cruzada(cortadas, cad, dob, var, 'k', cands, T.REGRAS, cov, 'blocos', 2, so_dentro=True, alvos=ests)
    confere(a == b, f'{var}{" com satélite" if sat else ""}: começos e falhas diferentes, igual, bit a bit')

# o começo de um mês do ano sem nenhuma estação: sem o calendário inteiro, os lotes do variograma mudam de lugar e a soma arredonda diferente
series, cad, dob, cov = T.rede(T.P, nd=800, semente=1)
d0 = min(int(s.dia[0]) for s in series.values())
mes2 = int(KR._meses([d0])[0]) % 12 + 1


def sem_comeco(s):
    f = ~((KR._meses(s.dia) == mes2) & (s.dia < d0 + 34))
    return s._replace(dia=s.dia[f], valor=s.valor[f], status=s.status[f], horas=s.horas[f])


cortadas = {k: sem_comeco(s) for k, s in series.items()}
cands = KR.candidatos(T.REGRAS, T.P)
a, b = (f(cortadas, cad, dob, T.P, 'k', cands, T.REGRAS, cov, 'blocos', so_dentro=True, alvos=['E02', 'E05', 'E06'])
        for f in (KR.validacao_cruzada, KM.validacao_cruzada))
confere(a == b, 'mês do ano que começa sem nenhuma estação: igual, bit a bit')

series, cad, dob, cov = T.rede(T.TX)
(k, s), = list(series.items())[:1]
meio = KR._meses(s.dia)
partidas = dict(series)
partidas[k] = s._replace(dia=s.dia[meio == 11], valor=s.valor[meio == 11], status=s.status[meio == 11], horas=s.horas[meio == 11])
partidas[('R2',) + k[1:]] = s._replace(dia=s.dia[meio != 11], valor=s.valor[meio != 11], status=s.status[meio != 11], horas=s.horas[meio != 11])
for nome, f in (('hoje', KR.validacao_cruzada), ('por mês', KM.validacao_cruzada)):
    try:
        f(partidas, cad, dob, T.TX, 'k', KR.candidatos(T.REGRAS, T.TX), T.REGRAS, cov, 'blocos', so_dentro=True, alvos=[k[1]])
        confere(False, f'{nome}: a mesma estação em duas redes para')
    except ValueError as e:
        confere('em duas redes' in str(e), f'{nome}: a mesma estação em duas redes para')

confere(KR._REDE is None, 'nada fica guardado no módulo')
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(bool(falhas))
