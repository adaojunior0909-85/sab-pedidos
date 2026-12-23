"""Teste sintético da IN-4 (uma só troca por variável, opção 4-A), escrito ANTES do código (regra 5).

[23/12/2026] "pode" do responsável de 23/12/2026 04:44:35 UTC ("Código da IN-4"): se mais de um concorrente sem satélite
passar pela IN-2, entra o de maior queda do RMSE no Brasil pela conta da IH-1, e no empate a ordem do §3, passo 5, como
na nota datada de 22/12/2026 no fim do PROTOCOLO_D39 ("uma só troca por variável (IN-4, 4-A)"); o satélite segue a MS-1.
A ordem do empate é a de regras['concorrentes'] (§3, passo 5). Quem passa e não entra sai com veredito 'sem troca' e um
aviso; a família de Holm da HF-1 não muda. Erros constantes por método: o RMSE de cada estação é o próprio número.
Sementes SÓ DE TESTE. Sem Earth Engine, sem rede, sem dado real, sem gravar nada.

Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_in4_d39.py   (saída 0 só se tudo passar)
"""
import copy
import os
import sys
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv_volume_d39 as CV                                                            # noqa: E402
import decidir_volume_d39 as V                                                        # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import teste_limites_d39 as TL                                                        # noqa: E402

PREC, TX = 'precipitação', 'temperatura máxima do ar'
REGRAS = copy.deepcopy(TL.REGRAS)
REGRAS['decisão']['sorteios'] = 200                                                   # só para o teste ser rápido
DIAS = [date(2001, 1, 1) + timedelta(days=i) for i in range(20)]
ESTACOES = [f'E{i:02d}' for i in range(12)]
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:600])


def linhas(erros, var=PREC):
    out = []
    for i, st in enumerate(ESTACOES):
        for m, e in erros.items():
            for d in DIAS:
                out.append({'variável': var, 'método': m, 'estação': st, 'latitude': -1.0 - 2 * i, 'longitude': -50.0,
                            'região': None, 'data': d, 'erro': float(e)})
    return out


def objetos(ls):
    por, cad = {}, {}
    for l in ls:
        por.setdefault((l['variável'], l['método']), {}).setdefault(l['estação'], []).append((l['data'].toordinal(), l['erro']))
        cad.setdefault(l['variável'], {})[l['estação']] = {'latitude': l['latitude'], 'longitude': l['longitude'],
                                                           'região': None}
    return [CV.Erros(v, m, cad[v], {st: tuple(np.array(c, t) for c, t in zip(zip(*sorted(x)), (np.int32, float)))
                                    for st, x in ests.items()}) for (v, m), ests in por.items()]


def com_ordem(nomes, var=PREC, base=REGRAS):
    r = copy.deepcopy(base)
    r['concorrentes'] = [{'variável': var, 'nome': n} for n in nomes]
    return r


def decide(nome, ls, regras, marcados=None):
    """A decisão em listas; a de volume tem de dar a mesma saída (repr) e nada da entrada muda."""
    l0, r0 = copy.deepcopy(ls), copy.deepcopy(regras)
    a = LIM.decidir(ls, regras, marcados=marcados)
    b = V.decidir(objetos(ls), regras, marcados=marcados)
    confere(nome + ': volume = listas', repr(a) == repr(b), f'{a}\n x {b}')
    confere(nome + ': entrada intacta', ls == l0 and regras == r0)
    return {(x['variável'], x['concorrente']): x for x in a if not x.get('leitura')}


def vereditos(d, var=PREC):
    return {c: x['veredito'] for (v, c), x in d.items() if v == var}


def c1():                                            # dois passam: entra o de maior queda (A, −2 contra −1)
    ls = linhas({'referência': 4, 'A': 2, 'C': 3})
    d = decide('IN4-1', ls, com_ordem(['referência', 'C', 'A']))
    confere('IN4-1 entra só A', vereditos(d) == {'A': 'troca', 'C': 'sem troca'}, d)
    confere('IN4-1 C com aviso da IN-4', 'IN-4' in d[(PREC, 'C')].get('aviso', '') and 'aviso' not in d[(PREC, 'A')], d)
    confere('IN4-1 as duas passaram (IC e Holm)', all(d[(PREC, c)]['ic_superior'] < 0 and d[(PREC, c)]['p_holm'] < 0.05
                                                     for c in 'AC'), d)
    so_a = LIM.decidir(linhas({'referência': 4, 'A': 2}), REGRAS)[0]
    confere('IN4-1 a família da HF-1 não muda (2 comparações)', abs(d[(PREC, 'A')]['p_holm'] - 2 * so_a['p']) < 1e-15,
            (d[(PREC, 'A')], so_a))


def c2():                                            # a maior queda vence mesmo vindo depois na ordem
    d = decide('IN4-2', linhas({'referência': 5, 'A': 4, 'Z': 2}), com_ordem(['referência', 'A', 'Z']))
    confere('IN4-2 entra Z', vereditos(d) == {'A': 'sem troca', 'Z': 'troca'}, d)


def c3():                                            # empate exato: a primeira da ordem do §3, passo 5
    ls = linhas({'referência': 4, 'A': 2, 'C': 2})
    d = decide('IN4-3', ls, com_ordem(['referência', 'C', 'A']))
    confere('IN4-3 no empate entra C (ordem C, A)', vereditos(d) == {'A': 'sem troca', 'C': 'troca'}, d)
    d = decide('IN4-3b', ls, com_ordem(['referência', 'A', 'C']))
    confere('IN4-3 no empate entra A (ordem A, C)', vereditos(d) == {'A': 'troca', 'C': 'sem troca'}, d)


def c4():                                            # empate sem ordem, ou concorrente fora da lista: para
    ls = linhas({'referência': 4, 'A': 2, 'C': 2})
    r = copy.deepcopy(REGRAS)
    r.pop('concorrentes', None)
    for nome, regras, erro in (('sem a chave concorrentes', r, KeyError),
                               ('C fora da lista', com_ordem(['referência', 'A']), ValueError)):
        for f in (lambda: LIM.decidir(ls, regras), lambda: V.decidir(objetos(ls), regras)):
            try:
                f()
                confere(f'IN4-4 {nome}: levanta {erro.__name__}', False, 'não levantou')
            except erro:
                confere(f'IN4-4 {nome}: levanta {erro.__name__}', True)
    d = decide('IN4-4b', linhas({'referência': 4, 'A': 2, 'C': 3}), r)
    confere('IN4-4 sem empate, não precisa da ordem', vereditos(d) == {'A': 'troca', 'C': 'sem troca'}, d)


def c5():                                            # só um passa: como hoje
    d = decide('IN4-5', linhas({'referência': 4, 'A': 2, 'B': 6}), com_ordem(['referência', 'B', 'A']))
    confere('IN4-5 A troca, B referência, sem aviso', vereditos(d) == {'A': 'troca', 'B': 'referência'}
            and not any('aviso' in x for x in d.values()), d)


def c6():                                            # MS-1: o satélite segue a regra dele
    r = com_ordem(['referência', 'IDW', 'ADW', 'CHIRPS'])
    r['decisão']['satélite'] = {'variável': PREC, 'método': 'CHIRPS'}
    d = decide('IN4-6', linhas({'referência': 5, 'IDW': 4, 'ADW': 3, 'CHIRPS': 1}), r, marcados=[])
    confere('IN4-6 ADW entra entre os sem satélite, IDW não, e o satélite entra contra a ADW',
            vereditos(d) == {'IDW': 'sem troca', 'ADW': 'troca', 'CHIRPS': 'troca'}
            and d[(PREC, 'CHIRPS')]['adversário'] == 'ADW', d)


def c7():                                            # uma variável por vez
    ls = linhas({'referência': 4, 'A': 2, 'C': 3}) + linhas({'referência': 4, 'A': 3, 'C': 1}, var=TX)
    r = com_ordem(['referência', 'A', 'C'])
    r['concorrentes'] += [{'variável': TX, 'nome': n} for n in ('referência', 'A', 'C')]
    d = decide('IN4-7', ls, r)
    confere('IN4-7 na precipitação entra A e na temperatura máxima do ar, C',
            vereditos(d) == {'A': 'troca', 'C': 'sem troca'} and vereditos(d, TX) == {'A': 'sem troca', 'C': 'troca'}, d)


def main():
    for c in (c1, c2, c3, c4, c5, c6, c7):
        try:
            c()
        except Exception as e:                                                        # noqa: BLE001
            FALHAS.append(c.__name__)
            print('ERRO:', c.__name__, type(e).__name__, e)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
