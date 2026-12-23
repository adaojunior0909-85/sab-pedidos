# [22/12/2026] Teste da versão de volume do QC do D39 (qc_volume_d39.py), escrito ANTES dela (regra 5), pelo "pode" do
# responsável de 22/12/2026 10:13:33 UTC, item (25). Critério (R-1 (a)): as marcas têm de ser as MESMAS do qc_d39.qc, na mesma
# ordem, campo a campo (sem tolerância). O teste_qc_d39.py (52 casos, SHA-256 f3519d13…917a) e o teste_qc_d39_escala.py (que
# compara o qc_d39.py com a referência 213de8e) não mudam e continuam valendo para o qc_d39.py.
#
# Partes (sem argumento, todas; com argumentos, só as pedidas):
#   a      os 52 casos do teste_qc_d39.py: a saída esperada deles, e a igualdade com o qc_d39.qc;
#   b1 b2 b3   os três conjuntos sintéticos do teste_qc_d39_escala.py (gera), com todos os testes do QC exercidos;
#   c      as séries em arranjos: ocupam até 20 bytes por linha, e se comportam como os dicionários que substituem;
#   d      densidade real da precipitação (1 estação por 390 km², 150 estações, 12 anos): igualdade e tempo por linha.
# Sementes SÓ DE TESTE. Sem Earth Engine, sem rede, sem dado real, sem gravar nada.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_qc_volume_d39.py [a b1 b2 b3 c d]   (saída 0 só se tudo passar)
import copy
import os
import random
import sys
import time
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import qc_d39 as REF                                                                  # noqa: E402
import qc_volume_d39 as V                                                             # noqa: E402
import teste_qc_d39 as T                                                              # noqa: E402
import teste_qc_d39_escala as E                                                       # noqa: E402

RUINS = []


def diz(ident, p):
    print(f'{"FALHOU" if p else "PASSOU"}  [{ident}]' + (f'\n        {str(p)[:500]}' if p else ''), flush=True)
    if p:
        RUINS.append(ident)


def iguais(diario, cadastro, regras):
    """(problema ou None, marcas do qc_d39, segundos do qc_d39, segundos da versão de volume)."""
    t = time.time()
    esp = REF.qc(copy.deepcopy(diario), cadastro, regras)
    t1 = time.time()
    s = K.compactar(diario)
    antes = {k: [x.copy() for x in v] for k, v in s.items()}
    c0, r0 = copy.deepcopy(cadastro), copy.deepcopy(regras)
    t2 = time.time()
    m = V.qc(s, cadastro, regras)
    t3 = time.time()
    obt = list(m.linhas())
    if len(m) != len(obt):
        return 'len() diferente das linhas', esp, 0, 0
    if obt != esp:
        i = next((j for j, (a, b) in enumerate(zip(esp, obt)) if a != b), min(len(esp), len(obt)))
        return (f'{len(obt)} marcas em vez de {len(esp)}; a primeira diferença é a {i}: {esp[i:i + 1]} x {obt[i:i + 1]}', esp, 0, 0)
    if cadastro != c0 or regras != r0 or any(a.tobytes() != b.tobytes() for k, v in s.items() for a, b in zip(v, antes[k])):
        return 'a entrada mudou', esp, 0, 0
    return None, esp, t1 - t, t3 - t2


def tenta(ident, f):
    try:
        p = f()
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    diz(ident, p)


def parte_a():
    for c in T.CASOS:
        def f(c=c):
            p, esp, _a, _b = iguais(c['diario'], c['cadastro'], T.REGRAS)
            return p or T.compara(c, esp)
        tenta(c['id'], f)


CONJUNTOS = {'b1': dict(n_est=300, ano0=2001, anos=2, n_ar=60, semente=E.SEMENTE_DADOS + 20),
             'b2': dict(n_est=1200, ano0=2010, anos=1, n_ar=80, semente=E.SEMENTE_DADOS + 21, picos=12),
             'b3': dict(n_est=30, ano0=1990, anos=13, n_ar=30, semente=E.SEMENTE_DADOS + 22, km2_por_estacao=700.0, degraus=True,
                        zeros=True)}


def parte_b(nome):
    def f():
        diario, cad = E.gera(**CONJUNTOS[nome])
        p, esp, a, b = iguais(diario, cad, T.REGRAS)
        print(f'        {nome}: {len(diario)} linhas; qc_d39 {a:.1f} s, volume {b:.1f} s; {E.resumo(esp)}')
        return p
    tenta(nome.upper(), f)


def parte_c():
    def f():
        rng = random.Random(E.SEMENTE_DADOS + 30)
        d0 = date(1999, 12, 20)
        vals = {d0 + timedelta(days=i): round(rng.uniform(0, 30), 1) for i in range(500) if rng.random() > 0.2}
        di = [{'estação': 'X', 'rede': 'R', 'data': d, 'variável': 'v', 'valor': v, 'status_ana': rng.choice([None, 1, 2]),
               'horas_com_dado': None} for d, v in vals.items()]
        di.append({'estação': 'X', 'rede': 'R', 'data': d0 + timedelta(days=600), 'variável': 'v', 'valor': None,
                   'status_ana': 1, 'horas_com_dado': None})
        s = K.compactar(di)[('R', 'X', 'v')]
        a, li = V.Valores(s), V.Linhas(s)
        ref = dict(sorted(vals.items()))
        dias = [d0 + timedelta(days=i) for i in range(-40, 700)]
        for volta in range(2):
            assert len(a) == len(ref) and list(a) == list(ref) and list(a.items()) == list(ref.items())
            assert list(a.values()) == list(ref.values()) and all(type(v) is float for v in a.values())
            assert all((d in a) == (d in ref) for d in dias) and all(a[d] == ref[d] for d in ref)
            for d in list(ref)[volta::7]:
                del ref[d]
                del a[d]
        for d in (dias[0], dias[-1], next(d for d in dias[40:] if d not in ref)):
            for g in (lambda: a[d], lambda: a.__delitem__(d)):                        # noqa: B023
                try:
                    g()
                    return f'{d}: faltou KeyError'
                except KeyError:
                    pass
        assert [d in li for d in dias] == [d in vals or d == d0 + timedelta(days=600) for d in dias]
        assert sorted(li) == sorted(list(vals) + [d0 + timedelta(days=600)])
        assert {d: l['status_ana'] for d, l in li.items()} == {l['data']: l['status_ana'] for l in di if l['status_ana']}
        t = V.Testados()
        t.define(('R', 'X', 'v'), s)
        t.add((('R', 'X', 'v'), d0))
        t.add((('R', 'X', 'v'), dias[-1]))                                            # fora da série: ninguém pergunta por ele
        assert (('R', 'X', 'v'), d0) in t and (('R', 'X', 'v'), dias[60]) not in t
        cheia = [{'estação': 'X', 'rede': 'R', 'data': d0 + timedelta(days=i), 'variável': 'v', 'valor': 1.5, 'status_ana': 1,
                  'horas_com_dado': None} for i in range(20000)]
        s = K.compactar(cheia)[('R', 'X', 'v')]
        por_linha = (V.Valores(s).bytes() + V.Linhas(s).bytes()) / 20000
        t.define(('R', 'X', 'v'), s)
        print(f'        {por_linha + 1:.1f} bytes por linha')
        return None if por_linha + 1 <= 20 else f'{por_linha + 1:.1f} bytes por linha'
    tenta('ARRANJOS', f)


def parte_d():
    def f():
        diario, cad = E.gera(n_est=150, ano0=2001, anos=12, n_ar=0, semente=E.SEMENTE_DADOS + 40, km2_por_estacao=390.0)
        diario = [l for l in diario if l['variável'] == T.P]
        p, _esp, a, b = iguais(diario, cad, T.REGRAS)
        print(f'        {len(diario)} linhas: qc_d39 {1e6 * a / len(diario):.0f} microssegundos por linha, volume '
              f'{1e6 * b / len(diario):.0f}')
        return p
    tenta('DENSIDADE REAL', f)


# [23/12/2026] LA-3: dois grupos longe um do outro em que a lista das quebras alterna; mesmas marcas nas duas versões, com o
# aviso "homogeneidade não concluída" em LA0..LA3 dos dois e nenhum dia tirado pela homogeneidade
def parte_e():
    def f():
        c = next(c for c in T.CASOS if c['id'] == 'LA-1')
        diario = c['diario'] + [dict(l, estação='M' + l['estação']) for l in c['diario']]
        cad = c['cadastro'] + [dict(x, estação='M' + x['estação'], latitude=x['latitude'] - 8.0) for x in c['cadastro']]
        p, esp, _a, _b = iguais(diario, cad, T.REGRAS)
        hom = sorted((m['estação'], m['ação'], m['código']) for m in esp if m['teste'] == 'homogeneidade')
        esperado = sorted((f'{g}LA{i}', T.AVISO, 'homogeneidade não concluída') for g in ('', 'M') for i in range(4))
        return p or (None if hom == esperado else f'{hom[:6]}')
    tenta('LA-3 ALTERNA', f)


def main():
    pedidas = sys.argv[1:] or ['a', 'b1', 'b2', 'b3', 'c', 'd', 'e']
    for x in pedidas:
        {'a': parte_a, 'c': parte_c, 'd': parte_d, 'e': parte_e}.get(x, lambda: parte_b(x))()
    print(f'RESULTADO ({" ".join(pedidas)}): {"PASSOU" if not RUINS else f"NÃO PASSOU: {len(RUINS)} caso(s)"}')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
