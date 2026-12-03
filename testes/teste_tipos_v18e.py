# Teste de TIPOS do caminho V18E com um Earth Engine falso que imita os tipos do cliente Python real:
# Element.copyProperties devolve Element (sem .select); Element.set devolve o mesmo tipo; Image/Collection têm os métodos.
# Pega o erro de 03/12 05h37 (AttributeError: 'Element' object has no attribute 'select'), que o sintético do sim.py
# não via por não usar o Earth Engine. Sem rede e sem credencial. Rodar: python testes/teste_tipos_v18e.py
import os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(RAIZ, 'pesquisa', 'cascata'), os.path.join(RAIZ, 'pesquisa'),
                os.path.join(RAIZ, 'pesquisa', 'escoamento'), RAIZ]
class Element:
    def copyProperties(self, *a, **k): return Element()
    def set(self, *a, **k): return type(self)() if type(self) is not Element else Element()
    def get(self, *a): return Obj()
class Obj:
    def __init__(self, *a, **k): pass
    def __call__(self, *a, **k): return Obj()
    def __getattr__(self, n): return lambda *a, **k: Obj()
class Image(Element):
    def __init__(self, *a, **k): pass
    def __getattr__(self, n):
        if n in ('copyProperties', 'set', 'get'): raise AttributeError
        return lambda *a, **k: Image()
    @staticmethod
    def cat(*a): return Image()
    @staticmethod
    def constant(*a): return Image()
    @staticmethod
    def pixelLonLat(): return Image()
class Coll(Element):
    def __init__(self, *a, **k): pass
    def first(self): return Element()          # como no real: first() devolve Element; o código usa ee.Image(...)
    def __getattr__(self, n): return lambda *a, **k: (Image() if n in ('sum', 'mean', 'max', 'min', 'mosaic') else Coll())
class EE:
    Image, ImageCollection, FeatureCollection = Image, Coll, Coll
    def __getattr__(self, n): return Obj()
ee = EE()
import sim as S
info = {'id': '26_11_20', 'versao': 'provisoria_era5', 'data': '2026-11-20'}
d = S.ymd(info)
aux = {'fpr': {r: {d: 1.1} for r in S.REG}, 'elev': Image(), 'f_rs': Image(), 'f_u2': Image(),
       'k3': {11: Image()}, 'f_rsub': {11: Image()}, 'poro': Image(),
       'lam': {v: S.lam_img(ee, S.decisao_v18()[v], S.clima_img(ee)) for v in ('pr', 'rs', 'u2', 'esc', 'solo')}}
out = S.aplicar(ee, Image(), 'V18E', info, aux)
assert isinstance(out, Image), type(out)
# [03/12] V18S: transição suave nas divisas (D26)
aux_s = dict(aux, terra=S.terra_img(ee))
aux_s['f_rs'], aux_s['f_u2'] = S.suavizar(ee, aux['f_rs'], aux_s['terra']), S.suavizar(ee, aux['f_u2'], aux_s['terra'])
assert all(isinstance(aux_s[k], Image) for k in ('terra', 'f_rs', 'f_u2'))
out = S.aplicar(ee, Image(), 'V18S', info, aux_s)
assert isinstance(out, Image), type(out)
for e in ('E1', 'E2', 'E3', 'E4', 'E5'):
    S.aplicar(ee, Image(), e, info, aux)
print('teste de tipos do caminho V18E, V18S e E1–E5: ok')
