# D13 Etapa B: teste sintético (resposta conhecida). Verdade com memória da chuva; ERA5 = 0,6 × verdade + 0,12 (achatado);
# SMAP L4 = verdade; SMAP L3 = verdade + ruído; U0 = ERA5 × fator cortado num teto (p85). Esperado: U1/U2 tiram o
# achatamento e destravam; a regra escolhe U1 ou U2. Uso: python pesquisa/solo/d13_teste_sintetico.py <pasta vazia>
import os
import subprocess
import sys

import numpy as np
import pandas as pd

S = sys.argv[1]
for x in ('g', 'r', 'out'):
    os.makedirs(os.path.join(S, x), exist_ok=True)
r = np.random.default_rng(3)
dias = pd.date_range('2015-01-01', '2026-06-30')
n, doy, L = len(dias), np.asarray(dias.dayofyear), []
for p in range(60):
    ch = np.where(r.random(n) < 0.3, r.gamma(0.8, 15, n), 0)
    v, s = np.zeros(n), 0.2
    for i in range(n):
        s = s * 0.9 + 0.18 * 0.1 + 0.003 * ch[i]
        v[i] = min(s, 0.36)
    v = v + 0.03 * np.sin(2 * np.pi * doy / 365)
    era = 0.6 * v + 0.12 + 0.01 * r.standard_normal(n)
    sm3 = np.where(r.random(n) < 0.4, v + 0.02 * r.standard_normal(n), np.nan)
    teto = np.full(n, np.quantile(era * (v.mean() / era.mean()), 0.85))
    u0 = np.minimum(era * (v.mean() / era.mean()), teto)
    L.append(pd.DataFrame({'data': dias.strftime('%Y-%m-%d'), 'versao': 'definitiva', 'chuva': ch, 'era5_sm100': era,
                           'era5_sm5': era, 'ponto': p, 'sm100': u0, 'sm5': u0, 'smap3': sm3, 'smap4_raiz': v,
                           'smap4_sm5': v, 'teto100': teto, 'teto5': teto}))
d = pd.concat(L)
for a, g in d.groupby(d.data.str[:4]):
    g.to_csv(os.path.join(S, 'g' if int(a) < 2024 else 'r', f'{a}.csv.gz'), index=False)
env = dict(os.environ, D13_SINTETICO='1', D13_GRANDES=f'{S}/g', D13_DIAS_RECENTES=f'{S}/r', D13_SAIDA=f'{S}/out')
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd13_etapaB.py')], env=env,
               check=True, capture_output=True)
txt = open(f'{S}/out/ETAPA_B.md').read()
assert 'entra o U1' in txt or 'entra o U2' in txt, txt
print('✅ teste sintético da Etapa B do D13 ok')
