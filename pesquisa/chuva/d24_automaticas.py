# D24, itens A (D17 X2c) e B (D21 F1/F2) nas estações AUTOMÁTICAS do INMET, 2000–2026 (dados nunca vistos pelo D17 e
# pelo D21, que usaram a ANA). Regras: pesquisa/PROTOCOLO_D24_SEGUNDA_CHANCE.md, itens A e B e emenda 1 (fixadas antes).
# Só leitura no Earth Engine; o Drive do responsável é só lido. Três etapas na fila (retomáveis, código 3):
#     python pesquisa/chuva/d24_automaticas.py dados     (ZIPs do INMET → dia de 12 a 12 UTC por estação)
#     python pesquisa/chuva/d24_automaticas.py pixels    (ERA5-Land 2000–2025, SAB 2026, fator e teto nos pixels)
#     python pesquisa/chuva/d24_automaticas.py analise   (X1 × X2 × X2c; F0 × F1 × F2; decisões)
#     D24_SINTETICO=1 ...: só o teste sintético
import glob
import os
import shutil
import subprocess
import sys
import time
import zipfile

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
GRANDES = os.path.join(RAIZ, 'grandes', 'd24')
DADOS = os.path.join(RAIZ, 'pesquisa', 'dados', 'd24')
SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d24')
IDS = {2000: '1RhPrmTnUrCiYbIOuCGpP_qFASd71pt2y', 2001: '1qSsugvmMc8ZYv2Dkaq95k28KjMyChvzZ',
       2002: '1GpfxKDQEoxJEBwUsZkgae9iJTRwGCc1B', 2003: '1idCPsp0RNf8Jr_IagbkPKZ4tcJhRARww',
       2004: '1f01ftnBb_hWmXuD3SqlN5uFUxBYJALey', 2005: '1jDe-L0XghvBYk1K1lijSp4sApG32jUNq',
       2006: '1UctBlJQ9vGrgM4kvoQ_u_rQXWxN9R5_M', 2007: '1Zi7SwKc1iPp1urOpbaAsH5jf93aWTb-K',
       2008: '1T59G4R5IJkXzM_PyEkcnlrtGAMFOOviS', 2009: '18pNcwP87HIC-qy9mBLfZ9A5Fu6sh98L4',
       2025: '1_X1Lg9TBORH1yRPJd5M3CPRgffbIKIXG', 2026: '1BmvnWwAGwUpa3qxbsp1KRdK9X25R4TZi'}
DIAS = pd.date_range('2000-01-01', '2026-12-31')
ESTACAO_DO_MES = {12: 'DJF', 1: 'DJF', 2: 'DJF', 3: 'MAM', 4: 'MAM', 5: 'MAM', 6: 'JJA', 7: 'JJA', 8: 'JJA'}
NIVEIS = [90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 99.5, 99.9]
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


# ---------------------------------------------------------------- 1. estações (ZIPs do INMET)
def dia_12_12(d):
    """d: horário com data, h (hora UTC) e chuva. Dia D = 12 UTC de D até 11 UTC de D+1; vale com ≥ 22 horas."""
    t = d.data + pd.to_timedelta(d.h, unit='h') - pd.Timedelta(hours=12)
    x = pd.DataFrame({'dia': t.dt.normalize(), 'chuva': d.chuva})
    g = x.groupby('dia').chuva
    out = g.sum(min_count=1).where(g.count() >= 22)
    return out.dropna()


def dados():
    import decisiva_d6 as D6
    import decisiva_d6h_dados as D6H
    ids = {**D6H.IDS, **IDS}
    os.makedirs(os.path.join(GRANDES, 'estacoes'), exist_ok=True)
    os.makedirs(DADOS, exist_ok=True)
    arq_m = os.path.join(DADOS, 'estacoes.csv')
    meta = pd.read_csv(arq_m, dtype={'codigo': str}).set_index('codigo').to_dict('index') if os.path.exists(arq_m) else {}
    fim, tmp = limite(), os.path.join(RAIZ, 'grandes', 'tmp_d24')
    for a in sorted(ids):
        saida = os.path.join(GRANDES, 'estacoes', f'{a}.csv.gz')
        if os.path.exists(saida):
            continue
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            raise SystemExit(3)
        os.makedirs(tmp, exist_ok=True)
        z = os.path.join(tmp, f'{a}.zip')
        subprocess.run(['curl', '-sL', '--retry', '4', '--max-time', '900', '-o', z,
                        f'https://drive.usercontent.google.com/download?id={ids[a]}&export=download&confirm=t'], check=True)
        pasta = os.path.join(tmp, str(a))
        with zipfile.ZipFile(z) as f:
            f.extractall(pasta)
        partes = []
        for c in sorted(glob.glob(os.path.join(pasta, '**', '*.[Cc][Ss][Vv]'), recursive=True)):
            try:
                est, d = D6.ler_estacao(c)
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {os.path.basename(c)}: {str(e)[:80]}', flush=True)
                continue
            if est['uf'] not in D6.REG_UF or not est['codigo']:
                continue
            meta.setdefault(est['codigo'], {k: est[k] for k in ('nome', 'uf', 'lat', 'lon', 'alt')})
            s = dia_12_12(d)
            partes.append(pd.DataFrame({'codigo': est['codigo'], 'data': s.index, 'chuva': s.round(1).to_numpy()}))
        x = pd.concat(partes) if partes else pd.DataFrame(columns=['codigo', 'data', 'chuva'])
        x.to_csv(saida, index=False)
        m = pd.DataFrame.from_dict(meta, orient='index').rename_axis('codigo').reset_index()
        m['regiao'] = m.uf.map(D6.REG_UF)
        m.to_csv(arq_m, index=False)
        shutil.rmtree(pasta)
        os.remove(z)
        print(f'   {a}: {x.codigo.nunique()} estações, {len(x)} dias', flush=True)
    print('✅ D24: estações prontas', flush=True)


# ---------------------------------------------------------------- 2. grade nos pixels das estações (Earth Engine)
def pixels_das_estacoes():
    import sab_pedido as sp
    DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
    m = pd.read_csv(os.path.join(DADOS, 'estacoes.csv'), dtype={'codigo': str})
    m['lin'] = ((Y0 - m.lat) / DX).astype(int)
    m['col'] = ((m.lon - X0) / DX).astype(int)
    m['pid'] = m.lin.astype(str) + '_' + m.col.astype(str)
    px = m.drop_duplicates('pid')[['pid', 'lin', 'col']].copy()
    px['lon'] = X0 + (px.col + 0.5) * DX
    px['lat'] = Y0 - (px.lin + 0.5) * DX
    return m, px.reset_index(drop=True)


def pixels():
    import d17_pixels as P17
    P17.GRANDES, P17.DADOS = GRANDES, DADOS
    P17.restaurar()
    m, px = pixels_das_estacoes()
    P17.estatico(px)
    fim = limite()
    tarefas = [('era5', a) for a in range(2000, 2026)] + [('sab', 2026)]
    for fonte, a in tarefas:
        os.makedirs(os.path.join(GRANDES, fonte), exist_ok=True)
        for k in range(0, len(px), P17.LOTE):
            if time.time() > fim:
                print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
                raise SystemExit(3)
            P17.um_lote(fonte, a, k // P17.LOTE, px.iloc[k:k + P17.LOTE])
        print(f'   {fonte} {a}: pronto', flush=True)
    print(f'✅ D24: grade pronta ({len(px)} pixels de {len(m)} estações)', flush=True)


# ---------------------------------------------------------------- 3. métodos
def x2_de(x1, reg, est, mapa):
    """X2 = X1 × r(X1) (emenda 3 do D17), r = 1 até o p90 do X1; x1, reg, est: vetores do mesmo tamanho."""
    out = x1.copy()
    for (rg, e), (q, r) in mapa.items():
        sel = (reg == rg) & (est == e) & (x1 > q[0])
        out[sel] = x1[sel] * np.interp(x1[sel], q, r)
    return out


def x2c_de(x1, x2, chave_mes):
    """X2c: em cada mês do pixel, X2 × (Σ X1 ÷ Σ X2): o total do mês volta ao do X1."""
    df = pd.DataFrame({'k': chave_mes, 'x1': x1, 'x2': x2})
    s = df.groupby('k')[['x1', 'x2']].transform('sum')
    f = np.where(s.x2 > 0, s.x1 / s.x2.where(s.x2 > 0, 1), 1.0)
    return np.where(np.isnan(x2), np.nan, x2 * f)


def ler_mapa():
    t = pd.read_csv(os.path.join(RAIZ, 'pesquisa', 'resultados_d17', 'x2_calibracao_1981_2010.csv'))
    return {(r.regiao, r.estacao): (np.array([r[f'q{n}_x1'] for n in NIVEIS], float), np.array([r[f'r{n}'] for n in NIVEIS], float))
            for _, r in t.iterrows()}


def fundir_no_ponto(G_t, P, Gp, W, B):
    """F1 (razão) e F2 (diferença) no ponto da estação, a partir dos postos da ANA (P, Gp: postos × dias) até 50 km."""
    F1, F2 = np.full_like(G_t, np.nan), np.full_like(G_t, np.nan)
    for t in range(P.shape[1]):
        p, g = P[:, t].astype(float), Gp[:, t].astype(float)
        a = ~np.isnan(p) & ~np.isnan(g)
        pa, ga = np.where(a, p, 0), np.where(a, g, 0)
        cnt = B @ a.astype(float)
        den = W @ a.astype(float)
        r = W @ np.where(a, (pa + 0.1) / (ga + 0.1), 0) / np.maximum(den, 1e-12)
        dd = W @ np.where(a, pa - ga, 0) / np.maximum(den, 1e-12)
        molhados = B @ (a & (pa >= 1)).astype(float)
        gt = G_t[:, t]
        usa = cnt >= 3
        f1 = np.where(usa, np.maximum((gt + 0.1) * r - 0.1, 0), gt)
        f2 = np.where(usa, np.maximum(gt + dd, 0), gt)
        seco = usa & (gt < 0.1) & (molhados < 2)
        F1[:, t] = np.where(seco, 0, f1)
        F2[:, t] = np.where(seco, 0, f2)
    return F1, F2


def pesos(alvo, postos, raio=50.0):
    def xyz(df):
        la, lo = np.radians(df.lat.to_numpy()), np.radians(df.lon.to_numpy())
        return np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)] * 6371.0
    a, p = xyz(alvo), xyz(postos)
    viz = cKDTree(p).query_ball_point(a, raio)
    i = np.concatenate([[k] * len(v) for k, v in enumerate(viz)]).astype(int) if any(len(v) for v in viz) else np.array([], int)
    j = np.concatenate([v for v in viz if len(v)]).astype(int) if len(i) else np.array([], int)
    d = np.maximum(np.linalg.norm(a[i] - p[j], axis=1), 1.0)
    W = csr_matrix((1.0 / d ** 2, (i, j)), shape=(len(alvo), len(postos)))
    B = csr_matrix((np.ones(len(i)), (i, j)), shape=(len(alvo), len(postos)))
    return W, B


# ---------------------------------------------------------------- 4. medidas
def r_por_estacao(E, X, minimo=365):
    ok = ~np.isnan(E) & ~np.isnan(X)
    n = ok.sum(1)
    em = np.where(ok, E, 0).sum(1) / np.maximum(n, 1)
    xm = np.where(ok, X, 0).sum(1) / np.maximum(n, 1)
    de, dx = np.where(ok, E - em[:, None], 0), np.where(ok, X - xm[:, None], 0)
    r = (de * dx).sum(1) / np.sqrt((de ** 2).sum(1) * (dx ** 2).sum(1) + 1e-12)
    return np.where(n >= minimo, r, np.nan)


def erro_p99(E, X, minimo=100):
    out = np.full(len(E), np.nan)
    for k in range(len(E)):
        ok = ~np.isnan(E[k]) & ~np.isnan(X[k])
        e, x = E[k][ok], X[k][ok]
        if (e >= 1).sum() < minimo or (x >= 1).sum() < minimo:
            continue
        out[k] = abs(np.percentile(x[x >= 1], 99) / np.percentile(e[e >= 1], 99) - 1)
    return out


def vies_mensal(E, X, mes_idx, regs, regiao):
    """|Σ X ÷ Σ E − 1| (%) dos meses com ≥ 28 dias com os dois, nas estações da região."""
    sel = regs == regiao if regiao != 'Brasil' else np.ones(len(regs), bool)
    se = sx = 0.0
    for m in np.unique(mes_idx):
        dm = mes_idx == m
        ok = ~np.isnan(E[sel][:, dm]) & ~np.isnan(X[sel][:, dm])
        cheio = ok.sum(1) >= 28
        if cheio.any():
            se += np.where(ok, E[sel][:, dm], 0)[cheio].sum()
            sx += np.where(ok, X[sel][:, dm], 0)[cheio].sum()
    return abs(100 * (sx / se - 1)) if se > 0 else np.nan


def pod_far(E, X, sel):
    ok = ~np.isnan(E[sel]) & ~np.isnan(X[sel])
    eo, xo = (E[sel] >= 1) & ok, (X[sel] >= 1) & ok
    return 100 * (eo & xo).sum() / max(eo.sum(), 1), 100 * (xo & ~eo).sum() / max(xo.sum(), 1)


def alinhar(E, X, lag):
    """lag k: a estação do dia D é comparada com a grade do dia D+k."""
    if lag == 0:
        return E
    out = np.full_like(E, np.nan)
    if lag > 0:
        out[:, lag:] = E[:, :-lag]
    else:
        out[:, :lag] = E[:, -lag:]
    return out


# ---------------------------------------------------------------- 5. análise
def carregar_grade(m, px):
    import d17_analise as A
    pid_idx = {p: i for i, p in enumerate(px.pid)}
    nd = len(DIAS)
    era = np.full((len(px), nd), np.nan, np.float32)
    sab = np.full((len(px), nd), np.nan, np.float32)
    pos = {d.strftime('%Y%m%d'): i for i, d in enumerate(DIAS)}
    for fonte, M in (('era5', era), ('sab', sab)):
        for arq in sorted(glob.glob(os.path.join(GRANDES, fonte, '*.npz'))):
            z = np.load(arq)
            linhas = [pid_idx[p] for p in z['pid']]
            cols = [pos[d] for d in z['data']]
            v = np.where(z['val'] >= 0, z['val'] / 10.0, np.nan).astype(np.float32)
            M[np.ix_(linhas, cols)] = v
    e = pd.read_csv(os.path.join(DADOS, 'estatico.csv.gz')).set_index('pid').reindex(px.pid)
    fat = e[[f'fator_{k:02d}' for k in range(1, 13)]].to_numpy(float)
    tet = e[[f'teto_{k:02d}' for k in range(1, 13)]].to_numpy(float)
    mes = DIAS.month.to_numpy() - 1
    f, t = fat[:, mes], tet[:, mes]
    x0c = np.where(np.isnan(t), era * f, np.minimum(era * f, np.maximum(era, t)))
    x0 = np.where((DIAS.year == 2026)[None, :], sab, x0c)
    reg_px = m.drop_duplicates('pid').set_index('pid').regiao.reindex(px.pid).to_numpy()
    raz = np.array([[1.0] + [A.RAZAO[k].get(r, 1.0) for k in range(1, 13)] for r in reg_px])
    x1 = x0 * raz[:, DIAS.month.to_numpy()]
    return x1[[pid_idx[p] for p in m.pid]].astype(np.float32)


def matriz_estacoes(m):
    pos = {c: i for i, c in enumerate(m.codigo)}
    E = np.full((len(m), len(DIAS)), np.nan, np.float32)
    for arq in sorted(glob.glob(os.path.join(GRANDES, 'estacoes', '*.csv.gz'))):
        x = pd.read_csv(arq, dtype={'codigo': str}, parse_dates=['data'])
        x = x[x.codigo.isin(pos) & x.data.between(DIAS[0], DIAS[-1])]
        E[x.codigo.map(pos).to_numpy(), (x.data - DIAS[0]).dt.days.to_numpy()] = x.chuva.to_numpy()
    return E


def analise():
    import d17_pixels as P17
    P17.GRANDES = GRANDES
    P17.restaurar()
    m, px = pixels_das_estacoes()
    m = m[m.regiao.isin(REGIOES)].reset_index(drop=True)
    E0 = matriz_estacoes(m)
    X1 = carregar_grade(m, px)
    regs = m.regiao.to_numpy()
    cal = (DIAS.year <= 2010)
    cor = {lag: float(np.nanmedian(r_por_estacao(alinhar(E0, X1, lag)[:, cal], X1[:, cal]))) for lag in (-1, 0, 1)}
    lag = max(cor, key=cor.get)
    E = alinhar(E0, X1, lag)
    est_d = np.array([ESTACAO_DO_MES.get(k, 'SON') for k in DIAS.month])
    mapa = ler_mapa()
    REG = np.repeat(regs[:, None], len(DIAS), 1)
    EST = np.repeat(est_d[None, :], len(m), 0)
    X2 = x2_de(X1.ravel(), REG.ravel(), EST.ravel(), mapa).reshape(X1.shape)
    chave = (np.arange(len(m))[:, None] * 1000 + ((DIAS.year - 2000) * 12 + DIAS.month - 1).to_numpy()[None, :])
    X2c = x2c_de(X1.ravel(), X2.ravel(), chave.ravel()).reshape(X1.shape)
    tot1 = pd.Series(np.nan_to_num(X1).ravel()).groupby(chave.ravel()).sum()
    tot2c = pd.Series(np.nan_to_num(X2c).ravel()).groupby(chave.ravel()).sum()
    dif_total = float((tot2c - tot1).abs().max())
    os.makedirs(SAIDA, exist_ok=True)
    L = ['# D24, itens A e B: estações automáticas do INMET, 2000–2026 (dados nunca vistos pelo D17 e pelo D21)', '',
         f'{len(m)} estações; dia da estação de 12 a 12 UTC (≥ 22 horas). Alinhamento: estação D ↔ grade D{lag:+d} '
         f'(correlação mediana 2000–2010: ' + ', '.join(f'D{k:+d} {v:.3f}' for k, v in cor.items()) + ').', '']

    # ---- item A
    L += ['## A. D17 X2c (extremos com o total do mês conservado)', '',
          '| Período | Lugar | Estações | Erro mediano do p99: X1 | X2 | X2c | Correlação diária: X1 | X2 | X2c |',
          '|---|---|---|---|---|---|---|---|---|']
    resA = {}
    for nome, sel_d in (('2000–2026', np.ones(len(DIAS), bool)), ('2011–2026', DIAS.year >= 2011)):
        for lugar in ['Brasil'] + REGIOES:
            s = np.ones(len(m), bool) if lugar == 'Brasil' else regs == lugar
            e = E[s][:, sel_d]
            v = {k: X[s][:, sel_d] for k, X in (('X1', X1), ('X2', X2), ('X2c', X2c))}
            ep = {k: float(np.nanmedian(erro_p99(e, x))) for k, x in v.items()}
            rr = {k: float(np.nanmedian(r_por_estacao(e, x))) for k, x in v.items()}
            resA[(nome, lugar)] = (ep, rr)
            L.append(f"| {nome} | {lugar} | {s.sum()} | {100 * ep['X1']:.1f}% | {100 * ep['X2']:.1f}% | {100 * ep['X2c']:.1f}% | "
                     f"{rr['X1']:.3f} | {rr['X2']:.3f} | {rr['X2c']:.3f} |")
    ep, rr = resA[('2000–2026', 'Brasil')]
    motA = []
    if not ep['X2c'] <= 0.9 * ep['X1']:
        motA.append(f"erro do p99 {100 * ep['X1']:.1f}% → {100 * ep['X2c']:.1f}% (precisa cair 10%)")
    if rr['X2c'] < rr['X1'] - 0.02:
        motA.append(f"correlação do Brasil {rr['X1']:.3f} → {rr['X2c']:.3f}")
    for reg in REGIOES:
        _, r2 = resA[('2000–2026', reg)]
        if r2['X2c'] < r2['X1'] - 0.05:
            motA.append(f"correlação {reg} {r2['X1']:.3f} → {r2['X2c']:.3f}")
    if dif_total > 0.5:
        motA.append(f'total do mês diferente do X1 (até {dif_total:.1f} mm)')
    L += ['', f'Total do mês do X2c × X1: maior diferença {dif_total:.2f} mm (por construção, deve ser ~0).', '']

    # ---- item B
    import d21_fusao as F
    import d17_analise as A
    P17.GRANDES = os.path.join(RAIZ, 'grandes', 'd17')          # agora os postos da ANA (artefato do D17)
    A.restaurar()
    inv, P, Gp = F.montar()
    lagF, _ = F.lag_escolhido(P, Gp)
    if lagF == -1:
        P = np.c_[P[:, 1:], np.full((len(P), 1), np.nan, np.float32)]
    i0 = int(np.flatnonzero(A.ANO[F.D81:] == 2000)[0])
    P, Gp = P[:, i0:i0 + len(DIAS)], Gp[:, i0:i0 + len(DIAS)]
    W, Bm = pesos(m, inv)
    F1, F2 = fundir_no_ponto(X1, P, Gp, W, Bm)
    com_posto = np.asarray(Bm.sum(1)).ravel() >= 3
    mes_idx = ((DIAS.year - 2000) * 12 + DIAS.month - 1).to_numpy()
    L += ['## B. D21 F1/F2 (fusão com os pluviômetros da ANA; automáticas do INMET como verdade independente)', '',
          f'{len(inv)} postos da ANA (alinhamento do D21: lag {lagF}); {int(com_posto.sum())} das {len(m)} estações têm ≥ 3 '
          'postos a até 50 km (nas outras, F1 = F2 = F0). Medidas em todas as estações.', '',
          '| Lugar | Correlação diária: F0 | F1 | F2 | |viés| mensal: F0 | F1 | F2 | Detecção ≥ 1 mm: F0 / F1 / F2 | Alarme falso: F0 / F1 / F2 |',
          '|---|---|---|---|---|---|---|---|---|']
    resB = {}
    for lugar in ['Brasil'] + REGIOES:
        s = np.ones(len(m), bool) if lugar == 'Brasil' else regs == lugar
        v = {'F0': X1, 'F1': F1, 'F2': F2}
        rr = {k: float(np.nanmedian(r_por_estacao(E[s], x[s]))) for k, x in v.items()}
        vb = {k: vies_mensal(E, x, mes_idx, regs, lugar) for k, x in v.items()}
        pf = {k: pod_far(E, x, s) for k, x in v.items()}
        resB[lugar] = (rr, vb, pf)
        L.append(f"| {lugar} | {rr['F0']:.3f} | {rr['F1']:.3f} | {rr['F2']:.3f} | {vb['F0']:.1f}% | {vb['F1']:.1f}% | {vb['F2']:.1f}% | "
                 f"{pf['F0'][0]:.1f} / {pf['F1'][0]:.1f} / {pf['F2'][0]:.1f}% | {pf['F0'][1]:.1f} / {pf['F1'][1]:.1f} / {pf['F2'][1]:.1f}% |")
    motB = {}
    for f in ('F1', 'F2'):
        mot = []
        rr, vb, pf = resB['Brasil']
        if rr[f] < rr['F0'] + 0.03:
            mot.append(f"correlação do Brasil {rr['F0']:.3f} → {rr[f]:.3f} (precisa subir 0,03)")
        for lugar in ['Brasil'] + REGIOES:
            rr, vb, pf = resB[lugar]
            if vb[f] > vb['F0'] + 3:
                mot.append(f"{lugar}: |viés| mensal {vb['F0']:.1f}% → {vb[f]:.1f}%")
            if pf[f][0] < pf['F0'][0] or pf[f][1] > pf['F0'][1] + 3:
                mot.append(f"{lugar}: detecção {pf['F0'][0]:.1f} → {pf[f][0]:.1f}%, alarme falso {pf['F0'][1]:.1f} → {pf[f][1]:.1f}%")
        motB[f] = mot
    okB = [f for f in ('F1', 'F2') if not motB[f]]
    L += ['', 'As telemétricas da ANA de 2026 não entram nesta rodada (a série diária delas não está guardada).', '',
          '## Decisão (regras fixadas antes: D24, itens A e B, e emenda 1)', '',
          ('- **A (D17): o X2c entra** (extremos com o total do mês conservado).' if not motA else
           '- **A (D17): o X2c não passa; fica o X1 com aviso:** ' + '; '.join(motA) + '.'),
          (f"- **B (D21): entra o {max(okB, key=lambda f: resB['Brasil'][0][f])}.**" if okB else
           '- **B (D21): fica o F0 (sem fusão):** ' + ' | '.join(f'{f}: ' + '; '.join(motB[f][:4]) for f in ('F1', 'F2')) + '.'), '']
    open(os.path.join(SAIDA, 'V4.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    # [04/12, pedido do responsável "pode seguir": D35 do SAB_V2] tabela POR ESTAÇÃO, que não era guardada, para o
    # quadro do D35 (pesquisa/sab_v2/d35_sab_v2.py) poder estratificar o F2 e os extremos por região e clima
    def vies_estacao(X):
        ok = ~np.isnan(E) & ~np.isnan(X)
        se, sx = np.where(ok, E, 0).sum(1), np.where(ok, X, 0).sum(1)
        return np.where(se > 0, 100 * np.abs(sx / np.where(se > 0, se, 1) - 1), np.nan)

    def pod_estacao(X):
        ok = ~np.isnan(E) & ~np.isnan(X)
        eo, xo = (E >= 1) & ok, (X >= 1) & ok
        return 100 * (eo & xo).sum(1) / np.maximum(eo.sum(1), 1)
    pd.DataFrame({'codigo': m.codigo, 'regiao': m.regiao, 'lat': m.lat, 'lon': m.lon,
                  'p99_X1': 100 * erro_p99(E, X1), 'p99_X2c': 100 * erro_p99(E, X2c),
                  'r_X1': r_por_estacao(E, X1), 'r_X2c': r_por_estacao(E, X2c),
                  'r_F0': r_por_estacao(E, X1), 'r_F2': r_por_estacao(E, F2),
                  'vies_F0': vies_estacao(X1), 'vies_F2': vies_estacao(F2),
                  'pod_F0': pod_estacao(X1), 'pod_F2': pod_estacao(F2),
                  'com_posto': com_posto}).to_csv(os.path.join(SAIDA, 'por_estacao.csv'), index=False)
    print('\n'.join(L), flush=True)


# ---------------------------------------------------------------- teste sintético
def sintetico():
    rng = np.random.default_rng(24)
    # dia de 12 a 12 UTC: horas 12..23 de D e 0..11 de D+1, ≥ 22 horas
    h = pd.DataFrame({'data': pd.to_datetime(['2026-01-01'] * 24 + ['2026-01-02'] * 24), 'h': list(range(24)) * 2, 'chuva': 1.0})
    s = dia_12_12(h)
    assert s.loc['2026-01-01'] == 24.0 and '2026-01-02' not in s.index.strftime('%Y-%m-%d'), s
    # X2c: total do mês igual ao X1, extremos maiores que no X1
    n = 600
    x1 = rng.gamma(0.4, 10, n)
    chave = np.repeat(np.arange(20), 30)
    q = np.percentile(x1[x1 > 0], NIVEIS)
    mapa = {('Sul', 'DJF'): (q, np.r_[1.0, np.full(11, 1.4)])}
    x2 = x2_de(x1, np.full(n, 'Sul'), np.full(n, 'DJF'), mapa)
    x2c = x2c_de(x1, x2, chave)
    t1, t2c = pd.Series(x1).groupby(chave).sum(), pd.Series(x2c).groupby(chave).sum()
    assert np.allclose(t1, t2c), 'X2c mudou o total do mês'
    assert np.percentile(x2c, 99.5) > np.percentile(x1, 99.5), 'X2c não aumentou os extremos'
    # alinhamento: recupera a defasagem plantada
    G = rng.gamma(0.5, 8, (30, 800)).astype(np.float32)
    E = np.full_like(G, np.nan)
    E[:, :-1] = G[:, 1:] * rng.uniform(0.8, 1.2, (30, 799))          # estação do dia D = grade do dia D+1
    cor = {lag: np.nanmedian(r_por_estacao(alinhar(E, G, lag), G)) for lag in (-1, 0, 1)}
    assert max(cor, key=cor.get) == 1, cor
    # fusão no ponto: com postos perfeitos, F1 e F2 acertam a verdade melhor que a grade
    verdade = rng.gamma(0.5, 8, (1, 200))
    Pp = np.repeat(verdade, 4, 0) * rng.uniform(0.95, 1.05, (4, 200))
    Gp = Pp * 0.6
    alvo = pd.DataFrame({'lat': [-25.0], 'lon': [-50.0]})
    postos = pd.DataFrame({'lat': [-25.1, -24.9, -25.0, -25.05], 'lon': [-50.0, -50.0, -50.1, -49.9]})
    W, Bm = pesos(alvo, postos)
    G_t = verdade * 0.6
    F1, F2 = fundir_no_ponto(G_t, Pp, Gp, W, Bm)
    e0, e1, e2 = (np.abs(x - verdade).mean() for x in (G_t, F1, F2))
    assert e1 < e0 and e2 < e0, (e0, e1, e2)
    E2 = np.vstack([verdade, verdade])
    assert abs(vies_mensal(E2, E2 * 1.1, np.repeat(np.arange(4), 50)[:200], np.array(['Sul', 'Sul']), 'Sul') - 10) < 1e-6
    print('✅ teste sintético do D24 (automáticas): ok (dia 12–12, X2c conserva o total, alinhamento, fusão no ponto)',
          flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D24_SINTETICO') != '1':
        {'dados': dados, 'pixels': pixels, 'analise': analise}[sys.argv[1]]()
