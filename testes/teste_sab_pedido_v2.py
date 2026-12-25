# [2026.12.25b] Dados inventados e um Earth Engine de mentira: que correcoes de leitura colecao() aplica a cada dia.
# O SAB_V2 grava a versao em `versao` ("V2.0", VR-1) e nao tem versao_algoritmo; a transpiracao dele fica como gravada (E-1).
# Rodar: python3 testes/teste_sab_pedido_v2.py
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import sab_pedido as sp  # noqa: E402


class Q:
    """aceita qualquer chamada e devolve a si mesmo"""
    def __getattr__(self, n): return lambda *a, **k: self


class B(float):
    """uma banda de um pixel"""
    def __new__(cls, v, nome=''):
        x = float.__new__(cls, v)
        x.nome = nome
        return x
    def rename(self, n): return B(self, n)
    def toFloat(self): return self
    def multiply(self, o): return B(float(self) * float(o), self.nome)
    def subtract(self, o): return B(float(self) - float(o), self.nome)
    def min(self, o): return B(min(float(self), float(o)), self.nome)
    def max(self, o): return B(max(float(self), float(o)), self.nome)


class Cat:
    def __init__(self, lista): self.lista = lista
    def toFloat(self): return self


class Lista:
    def __init__(self, itens): self.itens = itens
    def contains(self, x): return x in self.itens


class Img:
    def __init__(self, bandas, props): self.bandas, self.props = bandas, props
    def bandNames(self): return Lista([])
    def propertyNames(self): return Lista(list(self.props))
    def get(self, n): return self.props.get(n)   # como no Earth Engine: falta = nulo
    def date(self): return Q()
    def select(self, *a):
        return B(self.bandas[a[0]], a[0]) if len(a) == 1 and isinstance(a[0], str) else self
    def addBands(self, outra, *a):
        novas = outra.lista if isinstance(outra, Cat) else [outra]
        return Img(dict(self.bandas, **{x.nome: float(x) for x in novas}), self.props)


class Fatores:
    """as correcoes da V1.0: fator 2 e teto alto, para aparecerem na conta"""
    def select(self, n): return B(1e9 if n.startswith('teto') else 2.0, n)


class Texto(str):
    def equals(self, o): return self == o
    def slice(self, a, b): return Texto(self[a:b])


class Col(Q):
    def __init__(self, imgs): self.imgs = imgs
    def map(self, f): return Col([f(i) for i in self.imgs])


DIA = {'runoff_sup_mm': 1.0, 'runoff_sub_mm': 1.0, 'soil_moisture_0_5cm_m3_m3': 0.2, 'soil_moisture_0_100cm_m3_m3': 0.2,
       'et_potencial': 3.0, 'et_real': -0.2, 'transpiracao_mm': 0.0, 'tmax_C': 30.0, 'tmin_C': 20.0, 'pr_mm': 5.0}


def roda(props, com_b=True):
    img = Img(dict(DIA), props)

    class EE:
        ImageCollection = staticmethod(lambda c: c if isinstance(c, Col) else Col([img]))
        List = staticmethod(lambda *a: type('F', (), {'get': lambda s, i: Fatores()})())
        String = staticmethod(Texto)

        class Image:
            def __new__(cls, o=None): return o
            cat = staticmethod(Cat)

        class Algorithms:
            If = staticmethod(lambda c, a, b: a if c else b)
    sp._ee = lambda: EE()
    sp._correcao_mes = lambda m: 0
    sp.area_tem_pixels_bc = lambda g: com_b
    sp.corrigir_pixels_b = lambda im: im.addBands(Cat([B(99.0, 'pr_mm')]))
    sp.vazio_rs_impossivel = lambda im: im
    return sp.colecao(Q(), '2000-01-01', '2000-01-02').imgs[0].bandas


falhas = 0


def confere(c, t, extra=''):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + t + ('' if c else f': {extra}'))
    falhas += not c


def marcas(b):
    return b['runoff_sup_mm'] == 2.0 and b['soil_moisture_0_5cm_m3_m3'] == 0.4, b['pr_mm'] == 99.0, b['transpiracao_mm']


x = roda({})
confere(marcas(x) == (True, True, -0.2), 'sem versao_algoritmo (V1.0 do SAB_V1): como hoje, as correcoes e o grampo', x)
x = roda({'versao': 'definitiva', 'versao_algoritmo': 'V1.7'})
confere(marcas(x) == (False, True, -0.2), 'V1.7 do SAB_V1: como hoje, so os pixels B e o grampo', x)
x = roda({'versao': 'provisoria_gfs', 'versao_algoritmo': 'V1.9'})
confere(marcas(x) == (False, True, -0.2), 'o campo versao do SAB_V1 (origem do dia) nao e confundido com o V2', x)
x = roda({'versao': 'V2.0'})
confere(marcas(x) == (False, False, 0.0), 'V2.0 (so o campo versao): sem correcao de solo, escoamento e pixels B', x)
confere(x['transpiracao_mm'] == 0.0 and x['et_real'] == -0.2, 'V2.0: no orvalho a transpiracao gravada (0) fica (E-1)', x)
confere(sp.VERSAO_ROTINA == '2026.12.25b', 'versao da rotina', sp.VERSAO_ROTINA)
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
