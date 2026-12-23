"""Teste sintético da leitura da altitude do pixel (RP-1), escrito ANTES do código (regra 5). O Earth Engine é de mentira:
nenhuma chamada real, sem rede, sem gravar nada.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Altitude do pixel"): "escrever a leitura da altitude de cada
pixel da grade de 452 × 391 pela RP-1 (média da banda mea do USGS/GMTED2010_FULL na célula), sem chamar o Earth Engine nos
testes. Nas estações segue a altitude já decidida (cadastro ou SRTM). Rodar a leitura de verdade pede outro "pode" meu."

Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_altitude_pixel_d39.py   (saída 0 só se tudo passar)
"""
import copy
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import altitude_pixel_d39 as A                                                         # noqa: E402
import regras_producao_d39 as RP                                                       # noqa: E402

PASSO, OESTE, NORTE = 0.09999847412109375, -74.0, 5.300001621246338                    # D39 l.327-328 (TESTE_B9.md)
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:400])


class Imagem:
    """Guarda a cadeia de operações pedida."""
    def __init__(self, ops):
        self.ops = ops

    def select(self, *a):
        return Imagem(self.ops + [('select', a)])

    def reduceResolution(self, reducer, maxPixels=None):
        return Imagem(self.ops + [('reduceResolution', (reducer, maxPixels))])

    def reproject(self, crs=None, crsTransform=None):
        return Imagem(self.ops + [('reproject', (crs, list(crsTransform)))])

    def unmask(self, v, sameFootprint=True):
        return Imagem(self.ops + [('unmask', (v, sameFootprint))])


class Ee:
    """Earth Engine de mentira: computePixels devolve linha*1000 + coluna (na grade inteira), com o canto mascarado."""
    def __init__(self, forma=None):
        self.pedidos, self.forma = [], forma

        class Reducer:
            @staticmethod
            def mean():
                return 'média'

        class Data:
            @staticmethod
            def computePixels(p):
                self.pedidos.append(p)
                w, h = p['grid']['dimensions']['width'], p['grid']['dimensions']['height']
                if self.forma:
                    w, h = self.forma
                l0 = int(round((NORTE - p['grid']['affineTransform']['translateY']) / PASSO))
                v = np.array([[(l0 + i) * 1000 + j for j in range(w)] for i in range(h)], np.float64)
                sem = dict(p['expression'].ops)['unmask'][0]
                if l0 == 0:
                    v[0, 0] = sem
                out = np.zeros((h, w), dtype=[('mea', np.float64)])
                out['mea'] = v
                return out
        self.Reducer, self.data = Reducer, Data

    def Image(self, asset):                                                            # noqa: N802
        return Imagem([('Image', asset)])


def t_leitura():
    ee = Ee()
    a = A.altitude_dos_pixels(ee, RP.regras())
    confere('forma (linhas, colunas) = (391, 452)', a.shape == (391, 452), a.shape)
    esperado = np.arange(391)[:, None] * 1000 + np.arange(452)[None, :]
    confere('sem dado vira NaN', np.isnan(a[0, 0]), a[0, 0])
    m = ~np.isnan(a)
    confere('valores na ordem: linha 0 ao norte, coluna 0 a oeste, sem falta nem repetição',
            m.sum() == a.size - 1 and (a[m] == esperado[m]).all())
    linhas = 0
    for p in ee.pedidos:
        g, t = p['grid'], p['grid']['affineTransform']
        confere('pedido: EPSG:4326, NUMPY, 452 colunas', g['crsCode'] == 'EPSG:4326' and p['fileFormat'] == 'NUMPY_NDARRAY'
                and g['dimensions']['width'] == 452, g)
        confere('pedido: a grade do SAB (afim do D39 l.327-328)', t['scaleX'] == PASSO and t['scaleY'] == -PASSO
                and t['shearX'] == 0 and t['shearY'] == 0 and t['translateX'] == OESTE
                and abs(t['translateY'] - (NORTE - linhas * PASSO)) < 1e-9, t)
        linhas += g['dimensions']['height']
        ops = dict(p['expression'].ops)
        confere('imagem: banda mea do USGS/GMTED2010_FULL', ops['Image'] == 'USGS/GMTED2010_FULL' and ops['select'] == ('mea',),
                p['expression'].ops)
        confere('imagem: média na célula (reduceResolution) na afim da grade', ops['reduceResolution'][0] == 'média'
                and ops['reproject'] == ('EPSG:4326', [PASSO, 0, OESTE, 0, -PASSO, NORTE]), p['expression'].ops)
        confere('imagem: mascarado não volta como 0', ops['unmask'] == (A.SEM_DADO, False), ops.get('unmask'))
        confere('imagem: unmask por último', p['expression'].ops[-1][0] == 'unmask')
        confere('imagem: ordem das operações', [o[0] for o in p['expression'].ops]
                == ['Image', 'select', 'reduceResolution', 'reproject', 'unmask'], p['expression'].ops)
    confere('os pedidos somam as 391 linhas', linhas == 391, linhas)


def t_regras():
    r = copy.deepcopy(RP.regras())
    r['pixel']['colunas'], r['pixel']['linhas'] = 10, 7
    ee = Ee()
    a = A.altitude_dos_pixels(ee, r)
    confere('o tamanho vem das regras', a.shape == (7, 10), a.shape)


def t_forma_errada():
    try:
        A.altitude_dos_pixels(Ee(forma=(451, 50)), RP.regras())
        confere('forma diferente da pedida: ValueError', False, 'não levantou')
    except ValueError:
        confere('forma diferente da pedida: ValueError', True)


def t_sem_ee():
    confere('o módulo não importa o Earth Engine', 'ee' not in sys.modules)
    confere('a afim das regras é a do D39 l.327-328', A.afim(RP.regras()) == [PASSO, 0, OESTE, 0, -PASSO, NORTE], A.afim(RP.regras()))


def main():
    for t in (t_leitura, t_regras, t_forma_errada, t_sem_ee):
        try:
            t()
        except Exception as e:                                                        # noqa: BLE001
            FALHAS.append(t.__name__)
            print('ERRO:', t.__name__, type(e).__name__, str(e)[:300])
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
