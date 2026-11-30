# D21 (pesquisa/PROTOCOLO_D21_FUSAO_CHUVA_PLUVIOMETROS.md, emendas 1–2): a chuva da grade (F0 = X1 do D17, V1.8
# revista de 1981 a 2026) juntada aos pluviômetros da ANA dia a dia (F1 pela razão, F2 pela diferença), testada
# deixando grupos de postos de fora. Usa os mesmos dados do D17 (nada no Earth Engine).
#     D17_LOCAL=/home/user/d17 python pesquisa/chuva/d21_fusao.py
import os
import sys

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d17_analise as A  # noqa: E402  (calendário, pixels, razão da V1.8)

SAIDA = os.environ.get('D21_SAIDA') or os.path.join(A.RAIZ, 'pesquisa', 'resultados_d21')
RAIO, SEMENTE = 50.0, 20261130
PERIODOS = [('1981-90', 1981, 1990), ('1991-00', 1991, 2000), ('2001-10', 2001, 2010), ('2011-20', 2011, 2020),
            ('2021-25', 2021, 2025), ('2026', 2026, 2026)]
D81 = int(np.flatnonzero(A.ANO == 1981)[0])


def montar():
    inv = pd.read_csv(os.path.join(A.DADOS, 'inventario.csv'))
    inv = inv[inv.candidato].copy()
    inv['pid'] = inv.lin.astype(str) + '_' + inv.col.astype(str)
    px = pd.read_csv(os.path.join(A.DADOS, 'pixels.csv'))
    pid_idx = {p: i for i, p in enumerate(px.pid)}
    sab, era = A.carregar_pixels('sab', pid_idx), A.carregar_pixels('era5', pid_idx)
    e = pd.read_csv(os.path.join(A.DADOS, 'estatico.csv.gz')).set_index('pid').reindex(px.pid)
    fat = e[[f'fator_{m:02d}' for m in range(1, 13)]].to_numpy(float)
    tet = e[[f'teto_{m:02d}' for m in range(1, 13)]].to_numpy(float)
    nd = A.NDIAS - D81
    P, G, linhas = [], [], []
    m = A.MES[D81:] - 1
    for r in inv.itertuples():
        arq = os.path.join(A.LOCAL, 'postos', f'{r.codigo}.npz')
        if not os.path.exists(arq) or r.pid not in pid_idx:
            continue
        z = np.load(arq)
        ok = (z['st'][D81:] == 1) & (z['val'][D81:] >= 0)
        if ok.sum() < 365:
            continue
        p = pid_idx[r.pid]
        s = np.where(sab[p, D81:] >= 0, sab[p, D81:] / 10.0, np.nan)
        ev = np.where(era[p, D81:] >= 0, era[p, D81:] / 10.0, np.nan)
        x0 = np.where(np.isnan(tet[p][m]), ev * fat[p][m], np.minimum(ev * fat[p][m], np.maximum(ev, tet[p][m])))
        x0 = np.where(A.ANO[D81:] == 2026, s, x0)
        P.append(np.where(ok, z['val'][D81:] / 10.0, np.nan).astype(np.float32))
        G.append((x0 * A.razao_dia(r.regiao)[D81:]).astype(np.float32))
        linhas.append({'codigo': r.codigo, 'regiao': r.regiao, 'lat': r.lat, 'lon': r.lon})
    assert all(len(x) == nd for x in P)
    return pd.DataFrame(linhas), np.vstack(P), np.vstack(G)


def lag_escolhido(P, G):
    """Correlação diária mediana entre postos, 1981–2010, posto no mesmo dia (0) ou lido no dia seguinte (−1)."""
    fim = int(np.flatnonzero(A.ANO[D81:] == 2010)[-1]) + 1
    res = {}
    for lag in (0, -1):
        p = P[:, 1:fim] if lag == -1 else P[:, :fim - 1]     # lag −1: a leitura do dia d+1 vai para o dia d
        g = G[:, :fim - 1]
        ok = ~np.isnan(p) & ~np.isnan(g)
        cs = []
        for i in range(0, len(P), 500):
            pp, gg, oo = p[i:i + 500], g[i:i + 500], ok[i:i + 500]
            n = oo.sum(1)
            pm = np.where(oo, pp, 0).sum(1) / np.maximum(n, 1)
            gm = np.where(oo, gg, 0).sum(1) / np.maximum(n, 1)
            dp, dg = np.where(oo, pp - pm[:, None], 0), np.where(oo, gg - gm[:, None], 0)
            c = (dp * dg).sum(1) / np.sqrt((dp ** 2).sum(1) * (dg ** 2).sum(1) + 1e-12)
            cs += list(c[n >= 365])
        res[lag] = float(np.median(cs))
    return max(res, key=res.get), res


def vizinhos(inv):
    lat, lon = np.radians(inv.lat.to_numpy()), np.radians(inv.lon.to_numpy())
    xyz = np.c_[np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)] * 6371.0
    pares = cKDTree(xyz).query_pairs(RAIO, output_type='ndarray')
    i, j = np.r_[pares[:, 0], pares[:, 1]], np.r_[pares[:, 1], pares[:, 0]]
    d = np.maximum(np.linalg.norm(xyz[i] - xyz[j], axis=1), 1.0)
    rng = np.random.default_rng(SEMENTE)
    bloco = (np.floor(inv.lat).astype(int).astype(str) + '_' + np.floor(inv.lon).astype(int).astype(str)).to_numpy()
    ub = np.unique(bloco)
    grupo = dict(zip(ub, rng.integers(0, 10, len(ub))))
    g = np.array([grupo[b] for b in bloco])
    k = g[i] != g[j]                                   # vizinho do mesmo grupo fica de fora
    n = len(inv)
    W = csr_matrix((1.0 / d[k] ** 2, (i[k], j[k])), shape=(n, n))
    B = csr_matrix((np.ones(k.sum()), (i[k], j[k])), shape=(n, n))
    return W, B, g


def fundir(P, G, W, B):
    """F1 (razão) e F2 (diferença), dia a dia, no posto a partir dos vizinhos de outros grupos."""
    F1, F2 = np.full_like(G, np.nan), np.full_like(G, np.nan)
    for t in range(P.shape[1]):
        p, g = P[:, t].astype(float), G[:, t].astype(float)
        a = ~np.isnan(p) & ~np.isnan(g)
        pa, ga = np.where(a, p, 0), np.where(a, g, 0)
        cnt = B @ a.astype(float)
        den = W @ a.astype(float)
        r = W @ np.where(a, (pa + 0.1) / (ga + 0.1), 0) / np.maximum(den, 1e-12)
        dd = W @ np.where(a, pa - ga, 0) / np.maximum(den, 1e-12)
        molhados = B @ (a & (pa >= 1)).astype(float)
        usa = cnt >= 3
        f1 = np.where(usa, np.maximum((g + 0.1) * r - 0.1, 0), g)
        f2 = np.where(usa, np.maximum(g + dd, 0), g)
        seco = usa & (g < 0.1) & (molhados < 2)
        F1[:, t] = np.where(seco, 0, f1)
        F2[:, t] = np.where(seco, 0, f2)
    return F1, F2


def metricas(inv, P, X, sel_dias):
    out = {}
    anos = A.ANO[D81:][sel_dias]
    mi = A.MI[D81:][sel_dias]
    for reg in A.REGIOES:
        lin = (inv.regiao == reg).to_numpy()
        p, x = P[lin][:, sel_dias], X[lin][:, sel_dias]
        ok = ~np.isnan(p) & ~np.isnan(x)
        n_postos = int((ok.sum(1) >= 30).sum())
        e = np.abs(np.where(ok, p - x, 0)).sum() / max(ok.sum(), 1)
        po, xo = (p >= 10) & ok, (x >= 10) & ok
        pod = (po & xo).sum() / max(po.sum(), 1)
        far = (xo & ~po).sum() / max(xo.sum(), 1)
        # meses completos do posto
        tp, tx, rp, rx = 0.0, 0.0, [], []
        for m in np.unique(mi):
            dm = mi == m
            okm = ok[:, dm].all(1) & (dm.sum() == A.DIAS_M[m])
            if okm.any():
                tp += p[okm][:, dm].sum()
                tx += x[okm][:, dm].sum()
                rp += list(p[okm][:, dm].max(1))
                rx += list(x[okm][:, dm].max(1))
        out[reg] = {'postos': n_postos, 'mae': e, 'pod10': pod, 'far10': far,
                    'tot': tx / max(tp, 1e-9) - 1, 'rx1': (np.mean(rx) / np.mean(rp) - 1) if rp else np.nan}
    del anos
    return out


def main():
    A.restaurar()
    os.makedirs(SAIDA, exist_ok=True)
    inv, P, G = montar()
    print(f'{len(inv)} postos com ≥ 1 ano válido em 1981–2026', flush=True)
    lag, cor = lag_escolhido(P, G)
    if lag == -1:
        P = np.c_[P[:, 1:], np.full((len(P), 1), np.nan, np.float32)]
    W, B, grupo = vizinhos(inv)
    print(f'lag {lag} (correlação mediana: {cor}); vizinhos: {W.nnz} pares', flush=True)
    F1, F2 = fundir(P, G, W, B)
    linhas = []
    for nome, a0, a1 in PERIODOS:
        sel = (A.ANO[D81:] >= a0) & (A.ANO[D81:] <= a1)
        for metodo, X in (('F0', G), ('F1', F1), ('F2', F2)):
            for reg, v in metricas(inv, P, X, sel).items():
                linhas.append({'periodo': nome, 'regiao': reg, 'metodo': metodo, **v})
        print(f'   {nome} pronto', flush=True)
    T = pd.DataFrame(linhas)
    base = T[T.metodo == 'F0'].set_index(['periodo', 'regiao'])
    T = T.join(base[['mae', 'pod10', 'far10', 'tot', 'rx1']].add_suffix('_f0'), on=['periodo', 'regiao'])
    T['conta'] = T.postos >= 15
    T['c1'] = T.mae <= 0.9 * T.mae_f0
    T['c2'] = (T.pod10 >= T.pod10_f0 - 0.005) & (T.far10 <= T.far10_f0 + 0.02)
    T['c3'] = T.tot.abs() <= T.tot_f0.abs() + 0.04
    T['c4'] = T.rx1.abs() <= T.rx1_f0.abs() + 0.02
    T['passa'] = T.c1 & T.c2 & T.c3 & T.c4
    T.round(4).to_csv(os.path.join(SAIDA, 'celulas.csv'), index=False)
    passa = {f: bool(T[(T.metodo == f) & T.conta].passa.all()) for f in ('F1', 'F2')}
    mae25 = {f: T[(T.metodo == f) & T.periodo.isin(['2011-20', '2021-25'])].mae.mean() for f in ('F1', 'F2')}
    ok = [f for f in ('F1', 'F2') if passa[f]]
    if ok:
        dec = f'**Entra o {min(ok, key=mae25.get)}**: passa em todas as células (região × período).'
    else:
        dec = '**Fica o F0** (V1.8 revista sem pluviômetro): nenhuma fusão passou em todas as células.'
    pct = lambda v: f'{100 * v:+.0f}%'  # noqa: E731
    L = ['# D21: chuva da grade juntada aos pluviômetros, dia a dia (resultado)', '',
         f'{len(inv)} postos; alinhamento do dia: lag {lag} (correlação mediana {cor[0]:.3f} no mesmo dia × {cor[-1]:.3f} '
         'com a leitura das 7h atribuída ao dia anterior). Validação cruzada: 10 grupos de blocos de 1°.', '',
         '| Período | Região | Postos | EMA F0 (mm/dia) | F1 | F2 | POD10 F0 / F1 / F2 | FAR10 F0 / F1 / F2 | Passa F1 | Passa F2 |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for (per, reg), b in base.iterrows():
        f1 = T[(T.metodo == 'F1') & (T.periodo == per) & (T.regiao == reg)].iloc[0]
        f2 = T[(T.metodo == 'F2') & (T.periodo == per) & (T.regiao == reg)].iloc[0]
        L.append(f'| {per} | {reg} | {b.postos} | {b.mae:.2f} | {pct(f1.mae / b.mae - 1)} | {pct(f2.mae / b.mae - 1)} | '
                 f'{b.pod10:.2f} / {f1.pod10:.2f} / {f2.pod10:.2f} | {b.far10:.2f} / {f1.far10:.2f} / {f2.far10:.2f} | '
                 f'{"✅" if f1.passa else "❌"} | {"✅" if f2.passa else "❌"} |')
    L += ['', '## Decisão (regra fixada antes)', '', dec, '', 'Tabela completa: `celulas.csv`.']
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
