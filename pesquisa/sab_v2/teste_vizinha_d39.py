# -*- coding: utf-8 -*-
# Marca "não é vizinha" (E4-A, nota datada de 22/12/2026), chave 'não_é_vizinha' no cadastro, pelo comando do responsável de
# 23/12/2026 10:33:19 UTC: a marcada não é vizinha de ninguém no controle de qualidade nem na homogeneidade, continua sendo
# julgada e homogeneizada como as outras e não vira guardada. Sem a marca (ou vazia), nada muda. Casos escritos antes do
# código. Arquivo à parte para não mudar o teste_qc_d39.py (SHA-256 f3519d13…917a fixado no PROTOCOLO_D39, l.672). Os dados
# vêm das funções do teste_qc_d39.py; cada caso roda no qc_d39.qc e no qc_volume_d39.qc (as mesmas marcas). Na DS-1, o caso
# DS-29 do teste_deslocamento_d39.py.
import copy
import sys

import compacto_d39 as K
import qc_d39 as QC
import qc_volume_d39 as V
import teste_qc_d39 as T

CASOS = []


def _fecha(esperado=None):
    """Tira do T.CASOS o caso que a função de apoio acabou de pôr lá."""
    CASOS.append(T.CASOS.pop())
    if esperado is not None:
        CASOS[-1]['esperado'] = list(esperado)


def _caso_nv(ident, pontos, marcadas, esperado, valor=True, n=0):
    """Os dados do G-1 (alvo de 300 mm e 3 vizinhas), sem guardada; `marcadas` recebem 'não_é_vizinha' = valor."""
    ests = [(f'NV{n}T', -20.0, [5.0, 300.0, 5.0])] + [(f'NV{n}{x}', -20.1 - 0.1 * i, T._peq[i])
                                                      for i, x in enumerate('ABC')]
    diario, cad = [], []
    for cod, lat, vals in ests:
        diario += T._trio(cod, T.INMET_C, vals, None)
        cad.append(T.estacao(cod, T.INMET_C, lat))
        if cod[len(f'NV{n}'):] in marcadas:
            cad[-1]['não_é_vizinha'] = valor
    T.caso(ident, pontos, diario, cad, esperado)
    _fecha()


def _reprovado(n):
    return T.M(f'NV{n}T', T.P, '2002-03-10', T.REPROVADO, 'vizinhas')


# NV-a: a vizinha C marcada: só 2 vizinhas, o alvo não é testado (no G-1, reprovado)
_caso_nv('NV-a', 'E4-A: a marcada não é vizinha no controle de qualidade', 'C', [], n=1)
# NV-b: o alvo marcado é julgado como os outros
_caso_nv('NV-b', 'E4-A: a própria marcada é julgada', 'T', _reprovado(2), n=2)
# NV-c: marca vazia ou falsa = sem marca
for _i, _v in enumerate((float('nan'), '', 'nan', None, False)):
    _caso_nv(f'NV-c{_i}', 'E4-A: marca vazia ou falsa = sem marca', 'C', _reprovado(3 + _i), valor=_v, n=3 + _i)


def _caso_homog_nv(ident, alvo_marcado, n_livres, n_marcadas, pontos, esperado):
    """Os dados do HG-1 (degrau no alvo), com as vizinhas n_livres+1.. marcadas e, se alvo_marcado, o alvo também."""
    T._caso_homog_g(ident, 1991, 20, 120, False, n_livres + n_marcadas, 0, pontos, esperado)
    _fecha()
    cad = CASOS[-1]['cadastro']
    for c in cad[1 + n_livres:] + ([cad[0]] if alvo_marcado else []):
        c['não_é_vizinha'] = True
    CASOS[-1]['ignorar'] = [(f'{ident}T', T.D('2000-01-01'), T.D('2001-12-31'))]


# NV-d: o alvo marcado é homogeneizado como no HG-1 (a guardada, no GQ1-d, não é)
_caso_homog_nv('NV-d', True, 4, 0, 'E4-A: a marcada é homogeneizada como as outras',
               T.M('NV-dT', T.P, ('1991-01-01', '1999-12-31'), T.REPROVADO, 'homogeneidade'))
# NV-e: os dados do GQ1-e com 3 marcadas no lugar das guardadas: o alvo, com 2 vizinhas, não é julgado
_caso_homog_nv('NV-e', False, 2, 3, 'E4-A: a marcada não é vizinha na homogeneidade', [])


def main():
    falhas = []
    for c in CASOS:
        diario, cad, regras = copy.deepcopy(c['diario']), copy.deepcopy(c['cadastro']), copy.deepcopy(T.REGRAS)
        saída = QC.qc(diario, cad, regras)
        probs = T.compara(c, saída)
        volume = list(V.qc(K.compactar(diario), cad, regras).linhas())
        if volume != list(saída):
            probs.append(f'o qc de volume dá {len(volume)} marcas em vez de {len(saída)}')
        if diario != c['diario'] or cad != c['cadastro'] or regras != T.REGRAS:
            probs.append('a entrada mudou')
        print(f'{"PASSOU" if not probs else "FALHOU"}  [{c["id"]}] {c["pontos"]}' + ''.join(f'\n        {p}' for p in probs))
        if probs:
            falhas.append(c['id'])
    print(f'\nCasos: {len(CASOS)}; passaram: {len(CASOS) - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
