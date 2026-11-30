# D20: teste sintético (chuva hora a hora conhecida; umidade sobe com a chuva e decai; o BR-DWGD soma 12–12, o ERA5
# fecha 0–24). Esperado (emenda 2): o J1 (estado no fim da janela) aumenta a correlação chuva × aumento da umidade, a
# média na janela (J1m) piora, o escoamento > chuva some e as médias não mudam além de ±1%.
# Uso: python pesquisa/solo/d20_teste_sintetico.py <pasta vazia>
import os
import subprocess
import sys

import numpy as np
import pandas as pd

S = sys.argv[1]
for f in ('sab', 'j0', 'j1', 'j1f', 'out'):
    os.makedirs(os.path.join(S, f), exist_ok=True)
r = np.random.default_rng(2)
P = 40
for a in (2024, 2025):
    ds = pd.date_range(f'{a}-01-01', f'{a}-12-31')
    n = len(ds)
    H = (n + 1) * 24
    chu = np.where(r.random((P, H)) < 0.03, r.gamma(1.5, 4, (P, H)), 0)
    sm = np.zeros((P, H))
    x = np.full(P, 0.25)
    for h in range(H):
        x = x * 0.995 + 0.25 * 0.005 + 0.004 * chu[:, h]
        sm[:, h] = x
    esc = 0.3 * chu

    def win(arr, ini, red):
        out = np.zeros((P, n))
        for i in range(n):
            s0 = i * 24 + ini - 12
            seg = arr[:, max(s0, 0):s0 + 24]
            out[:, i] = seg.sum(1) if red == 's' else seg.mean(1)
        return out
    br = win(chu, 0, 's')
    c0, s0, e0 = win(chu, 12, 's'), win(sm, 12, 'm'), win(esc, 12, 's')
    s1, e1 = win(sm, 0, 'm'), win(esc, 0, 's')
    sf = sm[:, [i * 24 + 12 for i in range(n)]]
    t = np.full((P, n), 25.0)

    def sv(f, vs):
        nomes = [f'{v}_{d:%Y%m%d}' for v in vs for d in ds]
        val = np.concatenate([vs[v] for v in vs], axis=1).astype(np.float32)
        np.savez_compressed(f'{S}/{f}/{a}_00.npz', ponto=np.arange(P), banda=np.array(nomes), val=val)
    um = np.full((P, n), 3.0)
    sv('sab', {'chuva': br, 'sm5': 0.8 * s0, 'etreal': um, 'transp': um - 1, 'escsup': e0, 'escsub': 0.1 * e0 + 0.01,
               'tsolo': t, 'tfolha': t})
    sv('j0', {'chuva': c0, 'escsup': e0, 'escsub': 0.1 * e0 + 0.01, 'evap': um, 'transp': um - 1, 'sm1': s0, 'tsolo': t, 'tpele': t})
    sv('j1', {'chuva': br, 'escsup': e1, 'escsub': 0.1 * e1 + 0.01, 'evap': um, 'transp': um - 1, 'sm1': s1, 'tsolo': t, 'tpele': t})
    sv('j1f', {'sm1': sf, 'tsolo': t, 'tpele': t})
env = dict(os.environ, D20_GRANDES=S, D20_SAIDA=f'{S}/out')
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd20_analise.py')], env=env,
               check=True, capture_output=True)
m = pd.read_csv(f'{S}/out/medidas.csv').set_index('regiao').loc['Brasil']
print(f"chuva × aumento da umidade: J0 {m.corr_chuva_dsm_J0:.2f}, J1 {m.corr_chuva_dsm_J1:.2f}, J1m {m.corr_chuva_dsm_J1m:.2f}; "
      f"escoamento > chuva J0 {m.esc_maior_chuva_J0_pct:.1f}% → J1 {m.esc_maior_chuva_J1_pct:.1f}%; "
      f"médias {[round(100 * m[c], 2) for c in m.index if c.endswith('_rel')]}")
assert m.corr_chuva_dsm_J1 > m.corr_chuva_dsm_J1m
assert m.esc_maior_chuva_J1_pct < 0.2 * m.esc_maior_chuva_J0_pct
assert all(abs(m[c]) <= 0.01 for c in m.index if c.endswith('_rel'))
print('✅ teste sintético do D20 ok')
