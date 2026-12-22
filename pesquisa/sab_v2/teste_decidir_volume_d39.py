# [22/12/2026] Teste da versão de volume da decisão do D39 (decidir_volume_d39.py), escrito ANTES dela (regra 5), pelo "pode" do
# responsável de 22/12/2026 10:13:33 UTC, item (25). Critério (R-1 (a)): a saída tem de ser IGUAL à do limites_d39.decidir (as
# mesmas linhas, na mesma ordem, com os mesmos números, bit a bit). O limites_d39.py é o gabarito e não muda.
#
# Casos: redes sintéticas com um a quatro concorrentes, variáveis juntas, dias que só um método tem, estação que só um método
# tem, concorrente sem nenhum dia em comum (p = 1), sem referência, um bloco só, erros zero, empates e datas fora de ordem; a
# saída do cv_volume_d39 ligada direto na decisão; e a escala (3 mil estações × 20 anos × 2 métodos). Sementes SÓ DE TESTE.
# Sem Earth Engine, sem rede, sem dado real, sem gravar nada.
#
# [22/12/2026, nota datada] Na 1ª rodada com o código, 1 dos 12 casos falhou por erro do teste, achado na revisão do decisor-sab: o
# cadastro montado em em_objetos() era um só para as duas variáveis, e as coordenadas de uma trocavam as da outra (os blocos de
# 2° mudavam). Passou a ser um por variável. Entrou um caso com erro sem número (NaN) em alguns dias. O código não mudou.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_decidir_volume_d39.py   (saída 0 só se tudo passar)
import copy
import os
import random
import sys
import time
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import cv_volume_d39 as CV                                                            # noqa: E402
import decidir_volume_d39 as V                                                        # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import teste_cv_volume_d39 as TC                                                      # noqa: E402
import teste_limites_d39 as TL                                                        # noqa: E402

SEMENTE = 161803398                                   # só de teste
REGRAS = copy.deepcopy(TL.REGRAS)
REGRAS['decisão']['sorteios'] = 200                   # menos sorteios que a regra, só para o teste ser rápido
P, TN = TC.P, TC.TN
RUINS = []


def diz(ident, p):
    print(f'{"FALHOU" if p else "PASSOU"}  [{ident}]' + (f'\n        {str(p)[:500]}' if p else ''), flush=True)
    if p:
        RUINS.append(ident)


def em_objetos(linhas):
    """As linhas de erro no formato que o cv_volume_d39 devolve: um Erros por (variável, método)."""
    por, cad = {}, {}
    for l in linhas:
        por.setdefault((l['variável'], l['método']), {}).setdefault(l['estação'], []).append((l['data'].toordinal(), l['erro']))
        cad.setdefault(l['variável'], {})[l['estação']] = {'latitude': l['latitude'], 'longitude': l['longitude'], 'região': l['região']}
    return [CV.Erros(v, m, cad[v], {st: tuple(np.array(c, t) for c, t in zip(zip(*sorted(x)), (np.int32, float)))
                                 for st, x in ests.items()}) for (v, m), ests in por.items()]


def confere(ident, linhas, regras=REGRAS, exige=None):
    try:
        esp = LIM.decidir(linhas, regras)
        objs = em_objetos(linhas)
        antes = [{st: (d.tobytes(), e.tobytes()) for st, (d, e) in o.por_estacao.items()} for o in objs]
        r0 = copy.deepcopy(regras)
        obt = V.decidir(objs, regras)
        p = None if repr(obt) == repr(esp) else f'{obt} x {esp}'
        if regras != r0 or antes != [{st: (d.tobytes(), e.tobytes()) for st, (d, e) in o.por_estacao.items()} for o in objs]:
            p = 'a entrada mudou'
        if not p and exige and not exige(esp):
            p = f'o caso não exerce o que diz: {esp}'
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    diz(ident, p)


def erros(semente, n, dias, metodos, var=P, lado=12.0, falta=0.2, desvio=None):
    """desvio = {método: fator do erro}; o mesmo dia tem o mesmo erro de base em todos os métodos."""
    rng = random.Random(semente)
    out = []
    for i in range(n):
        la, lo = -20 + rng.uniform(0, lado), -50 + rng.uniform(0, lado)
        base = [rng.gauss(0, 3) for _ in range(dias)]
        for m in metodos:
            if rng.random() < 0.1 and n > 3:
                continue
            for d in range(dias):
                if rng.random() < falta:
                    continue
                out.append({'variável': var, 'método': m, 'estação': f'E{i:03d}', 'latitude': la, 'longitude': lo, 'região': None,
                            'data': date(2001, 1, 1) + timedelta(days=d),
                            'erro': base[d] * (desvio or {}).get(m, 1.0) + rng.gauss(0, 0.3)})
    rng.shuffle(out)
    return out


def main():
    ref = 'referência'
    confere('troca: o concorrente é bem melhor', erros(SEMENTE, 40, 60, [ref, 'ADW'], desvio={'ADW': 0.6}),
            exige=lambda s: [x['veredito'] for x in s] == ['troca'])
    confere('quatro concorrentes e duas variáveis (Holm)', erros(SEMENTE + 1, 30, 40, [ref, 'A', 'B', 'C', 'D'], desvio={'B': 0.8})
            + erros(SEMENTE + 2, 25, 40, [ref, 'A', 'É'], var=TN, desvio={'É': 1.3}), exige=lambda s: len(s) == 6)
    x = erros(SEMENTE + 3, 20, 30, [ref, 'A', 'B'])
    confere('concorrente sem nenhum dia em comum com a referência',
            [l for l in x if l['método'] != 'B' or l['data'] > date(2001, 1, 20)][:] and
            [l for l in x if (l['método'] == ref and l['data'] < date(2001, 1, 10)) or (l['método'] == 'A')
             or (l['método'] == 'B' and l['data'] > date(2001, 1, 20))], exige=lambda s: s[1]['p'] == 1.0 and 'aviso' in s[1])
    confere('sem a referência', [l for l in x if l['método'] != ref], exige=lambda s: all(l['diferença'] is None for l in s))
    confere('só a referência', [l for l in x if l['método'] == ref], exige=lambda s: s == [])
    confere('nada', [])
    confere('um bloco de 2° só', erros(SEMENTE + 4, 12, 30, [ref, 'A'], lado=0.5))
    confere('uma estação e um dia', erros(SEMENTE + 5, 1, 1, [ref, 'A'], falta=0.0), exige=lambda s: s[0]['diferença'] is not None)
    y = erros(SEMENTE + 6, 15, 20, [ref, 'A'])
    confere('erros iguais e zero (empate)', [{**l, 'erro': 0.0 if l['estação'] < 'E008' else 1.5} for l in y])
    confere('erro sem número (NaN) em alguns dias de cada método',
            [{**l, 'erro': float('nan')} if (l['data'].day + len(l['método'])) % 7 == 0 else l for l in x],
            exige=lambda s: all(l['diferença'] is not None for l in s))
    r = copy.deepcopy(REGRAS)
    r['decisão']['sorteios'] = TL.REGRAS['decisão']['sorteios']
    confere(f"com os {r['decisão']['sorteios']} sorteios da regra", erros(SEMENTE + 7, 40, 20, [ref, 'A', 'B']), regras=r)

    # a validação cruzada de volume ligada na decisão, contra os módulos de hoje
    try:
        di, cad, dob = TC.rede(SEMENTE, 20, 15, 2.5)
        o = [CV.validacao_cruzada(K.compactar(di), cad, dob, P, n, m, [{'variável': P}], REGRAS)['erros']
             for n, m in ((ref, 'IDW'), ('ADW', 'ADW'))]
        import cv_d39
        e = [l for n, m in ((ref, 'IDW'), ('ADW', 'ADW'))
             for l in cv_d39.validacao_cruzada(di, cad, dob, P, n, m, [{'variável': P}], REGRAS)['erros']]
        p = None if repr(V.decidir(o, REGRAS)) == repr(LIM.decidir(e, REGRAS)) else 'diferente'
    except Exception as ex:                                                           # noqa: BLE001
        p = f'{type(ex).__name__}: {ex}'
    diz('CV DE VOLUME → DECISÃO DE VOLUME', p)

    try:
        rng = np.random.default_rng(SEMENTE)
        n, dias = 3000, 20 * 365
        cad = {f'{i:05d}': {'latitude': float(rng.uniform(-33, 4)), 'longitude': float(rng.uniform(-73, -35))} for i in range(n)}
        dia = np.arange(730000, 730000 + dias, dtype=np.int32)
        o = [CV.Erros(P, m, cad, {st: (dia[a:], rng.normal(0, 5, dias)[a:]) for a, st in enumerate(cad)}) for m in (ref, 'ADW')]
        t = time.time()
        V.decidir(o, TL.REGRAS)
        dt = time.time() - t
        print(f'        {len(o[0]) + len(o[1])} erros em {dt:.1f} s')
        p = None if dt < 90 else f'{dt:.0f} s'
    except Exception as ex:                                                           # noqa: BLE001
        p = f'{type(ex).__name__}: {ex}'
    diz('ESCALA', p)
    print(f'RESULTADO: {"PASSOU" if not RUINS else f"NÃO PASSOU: {len(RUINS)} caso(s)"}')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
