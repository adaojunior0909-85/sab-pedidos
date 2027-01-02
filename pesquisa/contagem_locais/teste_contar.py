"""Teste sintético do contar.py, só com dados inventados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contar as C


def t_locais():
    assert C.locais([(-10, -50), (-10.005, -50), (-11, -50)]) == 2
    assert C.locais([(-10, -50), (-10.008, -50), (-10.016, -50)]) == 1          # em cadeia


def t_acrescimo():
    base = [(-10, -50)]
    novas = {('T', '1'): (-10.001, -50), ('T', '2'): (-20, -50), ('C', '3'): (-20.001, -50), ('C', '4'): (-25, -50)}
    r = C.acrescimo(base, novas, perto={('C', '4')})
    assert r == {'estações': 4, 'a até 1 km da base': 1, 'locais a mais': 2, 'locais a mais, fora também do Cemaden': 1}, r


for nome, f in list(globals().items()):
    if nome.startswith('t_'):
        f()
        print('ok', nome)
print('RESULTADO: PASSOU')
