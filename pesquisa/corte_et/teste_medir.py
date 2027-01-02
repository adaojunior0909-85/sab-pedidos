"""Teste do medir.py só com números inventados, sem Earth Engine."""
import math
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import medir as M  # noqa: E402


class Im:
    """As poucas operações de ee.Image usadas em medidas(), sobre um vetor (NaN = sem dado)."""
    def __init__(self, v):
        self.v = np.asarray(v, float)

    def _o(self, o):
        return o.v if isinstance(o, Im) else o

    def _n(self, f, o):
        o = self._o(o)
        return Im(np.where(np.isnan(self.v) | np.isnan(o), np.nan, f(self.v, o)))

    def add(self, o): return self._n(np.add, o)
    def subtract(self, o): return self._n(np.subtract, o)
    def multiply(self, o): return self._n(np.multiply, o)
    def max(self, o): return self._n(np.maximum, o)
    def min(self, o): return self._n(np.minimum, o)
    def gt(self, o): return self._n(np.greater, o)
    def abs(self): return Im(np.abs(self.v))


def soma(d):
    junto = np.sum([x.v for x in d.values()], axis=0)           # como no Earth Engine: só o pixel com as três bandas
    return {k: float(np.nansum(np.where(np.isnan(junto), np.nan, x.v))) for k, x in d.items()}


def t_medidas():
    # quatro pixels-dia: sem corte; cortado em 1 mm; cortado e acima de 1,2 vez; orvalho (era negativa vira 0); e um sem referência
    era, ref = [2, 5, 8, -0.5, 3], [4, 4, 5, 3, math.nan]
    real = [2, 4, 5, 0, 3]
    s = soma(M.medidas(Im(era), Im(ref), Im(real)))
    assert s['n'] == 4 and s['n_corte'] == 2 and s['n_12'] == 2, s
    assert abs(s['era'] - 15) < 1e-9 and abs(s['cortada'] - 11) < 1e-9 and abs(s['gravada'] - 11) < 1e-9, s
    assert abs(s['corte'] - 4) < 1e-9 and abs(s['corte_12'] - (0.2 + 2)) < 1e-9, s
    assert abs(s['dif_conta']) < 1e-9
    # diferença até 0,01 mm não conta como corte
    assert soma(M.medidas(Im([4.005]), Im([4.0]), Im([4.0])))['n_corte'] == 0


def t_quadro():
    L = []
    for ano in range(1961, 2026):
        for r in M.REGIOES:
            L.append({'ano': ano, 'reg': r, 'n': 365, 'n_corte': 73 * r, 'n_12': 0, 'era': 3.0 * 365, 'cortada': 2.7 * 365,
                      'gravada': 2.7 * 365, 'corte': 0.3 * 365, 'corte_12': 0.1 * 365, 'dif_conta': 0.0})
    q = M.quadro(pd.DataFrame(L))
    assert list(dict.fromkeys(q.periodo)) == ['1961–1980', '1981–2000', '2001–2025', '1961–2025']
    x = q[(q.periodo == '2001–2025') & (q.regiao == M.REGIOES[1])].iloc[0]
    assert abs(x.dias_cortados_pct - 20) < 1e-9 and abs(x.sem_corte - 3 * 365.25) < 1e-6 and abs(x.com_corte - 2.7 * 365.25) < 1e-6
    assert abs(x.dif_mm - 0.3 * 365.25) < 1e-6 and abs(x.dif_pct - 100 * 0.3 / 2.7) < 1e-9
    b = q[(q.periodo == '1961–2025') & (q.regiao == 'Brasil')].iloc[0]
    assert abs(b.dias_cortados_pct - 60) < 1e-9
    assert M.conferencia(pd.DataFrame(L)).startswith('✅')
    ruim = pd.DataFrame(L)
    ruim.loc[0, 'dif_conta'] = 1000.0
    assert M.conferencia(ruim).startswith('❌') and '1961' in M.conferencia(ruim)
    vazio = pd.DataFrame(L)
    vazio.loc[0, M.COLUNAS] = 0
    assert M.conferencia(vazio).startswith('❌')
    txt = '\n'.join(M.relatorio(pd.DataFrame(L)))
    assert 'de 1 825 a 1 825' in txt, txt[-300:]
    assert '| Brasil |' in txt and 'mm/ano' in txt


def t_falta_ano():
    d = pd.DataFrame([{'ano': 1961, 'reg': 1, 'n': 1, 'n_corte': 0, 'n_12': 0, 'era': 1, 'cortada': 1, 'gravada': 1, 'corte': 0,
                       'corte_12': 0, 'dif_conta': 0}])
    try:
        M.relatorio(d)
    except ValueError as e:
        assert 'faltam' in str(e)
    else:
        raise AssertionError('aceitou com ano faltando')


def t_regioes():
    assert len(M.UF_REGIAO) == 27 and set(M.UF_REGIAO.values()) == set(M.REGIOES)
    assert M.sem('São Paulo') == 'sao paulo' and M.UF_REGIAO['sao paulo'] == 4


for nome, f in list(globals().items()):
    if nome.startswith('t_'):
        f()
        print('ok', nome)
print('RESULTADO: PASSOU')
