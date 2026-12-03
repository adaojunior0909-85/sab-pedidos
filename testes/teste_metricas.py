# Testes das métricas completas (pesquisa/cascata/metricas.py): valores conhecidos, sem rede e sem Earth Engine.
# Rodar: python testes/teste_metricas.py
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pesquisa', 'cascata'))
import metricas as M  # noqa: E402

falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


o = np.array([1.0, 2, 3, 4, 5])
m = M.metricas(o, o)
confere(m['rmse'] == 0 and m['mae'] == 0 and abs(m['kge'] - 1) < 1e-12 and abs(m['nse'] - 1) < 1e-12, 'perfeito: erro 0, KGE 1, NSE 1')
m = M.metricas(o, o + 1)                        # desvio constante
confere(abs(m['rmse'] - 1) < 1e-12 and abs(m['mae'] - 1) < 1e-12 and m['ubrmse'] < 1e-9, 'desvio constante: RMSE 1, ubRMSE 0')
confere(abs(m['vies_pct'] - 100 * (20 / 15 - 1)) < 1e-9 and abs(m['beta'] - 4 / 3) < 1e-12, 'viés da soma e β')
confere(abs(m['nse'] - (1 - 5 / 10)) < 1e-12, 'NSE = 1 − Σd²/Σ(o−ō)²')
m = M.metricas(o, 2 * o)                        # escala: r 1, β 2, γ 1
confere(abs(m['r'] - 1) < 1e-12 and abs(m['beta'] - 2) < 1e-12 and abs(m['gama'] - 1) < 1e-12 and abs(m['kge']) < 1e-12,
        'dobro: r 1, β 2, γ 1, KGE 0')
m = M.metricas([1, np.nan, 3], [1, 5, np.nan])
confere(m['n_pares'] == 1, 'pares com NaN ficam de fora')
x = pd.DataFrame({'codigo': ['a'] * 5 + ['b'] * 5, 'e': np.r_[o, o], 's': np.r_[o, 1.1 * o]})
g = M.grupo(x, 3)
confere(g['n_est'] == 2 and g['n_est_med'] == 2 and abs(g['abs_vies_med'] - 5) < 1e-9, 'grupo: estações e |viés| mediano')
confere(abs(g['r_med'] - 1) < 1e-12, 'grupo: r mediano por estação')
confere(M.grupo(x, 6)['n_est_med'] == 0, 'grupo: estação com poucos pares fica fora da mediana')
print(f'\n{"TUDO OK" if not falhas else f"{falhas} FALHA(S)"}')
sys.exit(1 if falhas else 0)
