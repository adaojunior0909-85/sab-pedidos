# D17 (pesquisa/PROTOCOLO_D17_EXTREMOS_CHUVA.md, emendas 1–3): extremos de chuva, pluviômetros da ANA × SAB, 1961–2026.
# Lê as séries dos postos (d17_postos.py) e a chuva diária nos pixels (d17_pixels.py; artefato do GitHub). Nada no
# Earth Engine. Parte H (BR-DWGD × posto, 1961–2025, e o fator de redução por área) e parte M (X0, X1 e X2 de
# 1981–2025 e 2026 contra a régua do BR-DWGD), com a regra fixada antes.
#     D17_LOCAL=/home/user/d17 D17_GRANDES=/home/user/d17/grandes/d17 python pesquisa/chuva/d17_analise.py
import glob
import os
import sys
from datetime import date

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
NO_GITHUB = os.environ.get('GITHUB_ACTIONS') == 'true'
LOCAL = os.environ.get('D17_LOCAL') or (os.path.join(RAIZ, 'grandes', 'd17') if NO_GITHUB else '/home/user/d17')
GRANDES = os.environ.get('D17_GRANDES') or (LOCAL if NO_GITHUB else os.path.join(LOCAL, 'grandes', 'd17'))
DADOS = os.environ.get('D17_DADOS') or os.path.join(RAIZ, 'pesquisa', 'dados', 'd17')
SAIDA = os.environ.get('D17_SAIDA') or os.path.join(RAIZ, 'pesquisa', 'resultados_d17')
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
ESTACOES = ['DJF', 'MAM', 'JJA', 'SON']
PERIODOS = ['1961-70', '1971-80', '1981-90', '1991-00', '2001-10', '2011-20', '2021-25', '2026']
NIVEIS = [90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 99.5, 99.9]
NB = 6001                      # histograma em décimos de mm até 600 mm (acima vai para o último)
FONTES = ['posto', 'br', 'x0', 'x1', 'x2']
# Razão da V1.8 revista (05a_motor_sab_v1_8_SIMULACAO.py, sab-motor PR #4, commit 1d1e675): tabela C3 com 1 no N e SE
RAZAO = {
    1: {'Nordeste': 1.1414, 'Centro-Oeste': 1.0964, 'Sul': 1.0527}, 2: {'Nordeste': 1.1541, 'Centro-Oeste': 1.0973, 'Sul': 1.0432},
    3: {'Nordeste': 1.1159, 'Centro-Oeste': 1.0943, 'Sul': 1.0625}, 4: {'Nordeste': 1.1638, 'Centro-Oeste': 1.1666, 'Sul': 1.0134},
    5: {'Nordeste': 1.2155, 'Centro-Oeste': 1.4366, 'Sul': 1.1449}, 6: {'Nordeste': 1.1012, 'Centro-Oeste': 1.1543, 'Sul': 1.1795},
    7: {'Nordeste': 1.0291, 'Centro-Oeste': 1.5000, 'Sul': 1.1388}, 8: {'Nordeste': 1.0548, 'Centro-Oeste': 1.4241, 'Sul': 1.1314},
    9: {'Nordeste': 1.0708, 'Centro-Oeste': 1.5000, 'Sul': 1.1278}, 10: {'Nordeste': 1.1368, 'Centro-Oeste': 1.2988, 'Sul': 1.0502},
    11: {'Nordeste': 1.1470, 'Centro-Oeste': 1.1340, 'Sul': 1.0535}, 12: {'Nordeste': 1.1635, 'Centro-Oeste': 1.0477, 'Sul': 1.0212}}

DIA0 = date(1961, 1, 1).toordinal()
NDIAS = date(2026, 12, 31).toordinal() - DIA0 + 1
_d = [date.fromordinal(DIA0 + i) for i in range(NDIAS)]
ANO = np.array([d.year for d in _d], np.int16)
MES = np.array([d.month for d in _d], np.int8)
MI = (ANO - 1961) * 12 + MES - 1                       # índice do mês
INI = np.r_[0, np.flatnonzero(np.diff(MI)) + 1]        # 1º dia de cada mês (792 meses)
NMESES = len(INI)
ANO_M = ANO[INI]
MES_M = MES[INI]
DIAS_M = np.diff(np.r_[INI, NDIAS])
EST_M = np.array([{12: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2}.get(m, 3) for m in MES_M])
PER_M = np.where(ANO_M == 2026, 7, np.where(ANO_M >= 2021, 6, (ANO_M - 1961) // 10))
EST_D = EST_M[MI]
MULTI = set()
PER_D = PER_M[MI]


def carregar_pixels(fonte, pid_idx):
    arr = np.full((len(pid_idx), NDIAS), -1, np.int16)
    for f in sorted(glob.glob(os.path.join(GRANDES, fonte, '*.npz'))):
        z = np.load(f)
        dias = np.array([date(int(d[:4]), int(d[4:6]), int(d[6:])).toordinal() - DIA0 for d in z['data']])
        lin = np.array([pid_idx[p] for p in z['pid']])
        arr[np.ix_(lin, dias)] = z['val']
    return arr


def medidas(y):
    """Por mês: ok (sem falta), total, Rx1day, Rx3day, nº ≥ 30 e ≥ 50 mm. y em mm com NaN onde falta."""
    falta = np.add.reduceat(np.isnan(y).astype(np.int16), INI)
    z = np.nan_to_num(y, nan=0.0)
    tot = np.add.reduceat(z, INI)
    rx1 = np.maximum.reduceat(z, INI)
    s3 = np.full(NDIAS, -1.0)
    s3[:-2] = z[:-2] + z[1:-1] + z[2:]
    s3[:-2][MI[:-2] != MI[2:]] = -1.0
    s3[-2:] = -1.0
    rx3 = np.maximum.reduceat(s3, INI)
    n30 = np.add.reduceat((z >= 30).astype(np.int16), INI)
    n50 = np.add.reduceat((z >= 50).astype(np.int16), INI)
    return falta == 0, tot, rx1, rx3, n30, n50


def razao_dia(reg):
    return np.array([1.0] + [RAZAO[m].get(reg, 1.0) for m in range(1, 13)])[MES]


def x2_de(x1, reg, mapa):
    """X2 = X1 × r(X1) (emenda 3), por estação; r = 1 até o p90 do X1."""
    out = x1.copy()
    for e in range(4):
        q, r = mapa.get((reg, e), (None, None))
        if q is None:
            continue
        sel = (EST_D == e) & (x1 > q[0])
        out[sel] = x1[sel] * np.interp(x1[sel], q, r)
    return out


def quantis(h, niveis):
    c = np.cumsum(h)
    if c[-1] == 0:
        return np.full(len(niveis), np.nan)
    return np.array([np.searchsorted(c, c[-1] * n / 100.0) / 10.0 for n in niveis])


def processar(inv, sab, era, est, pid_idx, mapa, status_validos=(1,), com_arf=False):
    """Linhas posto-mês e histogramas dos dias com chuva. mapa = calibração do X2 (None no 1º passe)."""
    linhas, H = [], {}
    erro26 = np.zeros(NB, np.int64)
    arf_series = {}
    for r in inv.itertuples():
        arq = os.path.join(LOCAL, 'postos', f'{r.codigo}.npz')
        if not os.path.exists(arq) or r.pid not in pid_idx:
            continue
        z = np.load(arq)
        ok_d = np.isin(z['st'], status_validos) & (z['val'] >= 0)
        posto = np.where(ok_d, z['val'] / 10.0, np.nan)
        okp, *mp = medidas(posto)
        if okp.sum() < 120:
            continue
        p = pid_idx[r.pid]
        s = np.where(sab[p] >= 0, sab[p] / 10.0, np.nan)
        br = np.where(ANO <= 2025, s, np.nan)
        e = np.where((era[p] >= 0) & (ANO >= 1981), era[p] / 10.0, np.nan)
        m = MES - 1
        fat, tet = est['fator'][p][m], est['teto'][p][m]
        x0c = np.where(np.isnan(tet), e * fat, np.minimum(e * fat, np.maximum(e, tet)))
        x0 = np.where(ANO == 2026, s, x0c)                  # 2026: a chuva gravada pela V1.7
        x1 = x0 * razao_dia(r.regiao)
        x2 = x2_de(x1, r.regiao, mapa) if mapa is not None else np.full(NDIAS, np.nan)
        ser = {'posto': posto, 'br': br, 'x0': x0, 'x1': x1, 'x2': x2}
        med = {'posto': (okp, *mp)}
        for f in FONTES[1:]:
            med[f] = medidas(ser[f])
        h_ok = okp & med['br'][0]
        m_ok = h_ok & med['x0'][0] & (ANO_M >= 1981)
        a26 = okp & med['x0'][0] & (ANO_M == 2026)
        # conferência: X0 calculado × gravado em 2026, por dia
        d26 = (ANO == 2026) & ~np.isnan(x0c) & ~np.isnan(s)
        if d26.any():
            erro26 += np.bincount(np.minimum(np.round(np.abs(x0c[d26] - s[d26]) * 10).astype(int), NB - 1), minlength=NB)
        sel = h_ok | a26
        if not sel.any():
            continue
        df = {'codigo': r.codigo, 'pid': r.pid, 'regiao': r.regiao, 'ano': ANO_M[sel], 'mes': MES_M[sel],
              'h': h_ok[sel], 'm': m_ok[sel], 'a26': a26[sel]}
        for f in FONTES:
            for k, nome in enumerate(['tot', 'rx1', 'rx3', 'n30', 'n50']):
                # mês sem todos os dias daquela fonte fica vazio (antes virava 0, ex.: o histórico em 2026)
                df[f'{f}_{nome}'] = np.where(med[f][0][sel], med[f][k + 1][sel], np.nan).astype(np.float32)
        linhas.append(pd.DataFrame(df))
        # histogramas dos dias com chuva (décimos de mm), por tipo de pareamento × estação × período
        for tipo, mk in (('h', h_ok), ('m', m_ok), ('a26', a26)):
            dias = mk[MI]
            if not dias.any():
                continue
            for f in FONTES:
                v = ser[f][dias]
                g = EST_D[dias].astype(int) * 8 + PER_D[dias]
                w = ~np.isnan(v) & (v >= 1)
                b = np.minimum(np.round(v[w] * 10).astype(int), NB - 1)
                h = np.bincount(g[w] * NB + b, minlength=32 * NB).reshape(32, NB)
                k = (tipo, f, r.regiao)
                H[k] = H.get(k, 0) + h
        if com_arf and r.pid in MULTI:
            arf_series.setdefault(r.pid, []).append((r.regiao, np.where(okp[MI], posto, np.nan).astype(np.float32)))
        # [pedido do responsável, 30/11] medidas DIÁRIAS (todos os dias válidos do posto, não só meses completos)
        if com_arf:
            for f in ('br', 'x0', 'x1', 'x2'):
                v = ser[f]
                ok = ~np.isnan(posto) & ~np.isnan(v)
                for p_ in np.unique(PER_D[ok]):
                    k = ok & (PER_D == p_)
                    o, x = posto[k], v[k]
                    acc = DIARIO.setdefault((f, r.regiao, int(p_)), np.zeros(14))
                    acc += [len(o), (x - o).sum(), np.abs(x - o).sum(), ((x - o) ** 2).sum(), o.sum(), x.sum(),
                            (o * o).sum(), (x * x).sum(), (o * x).sum(),
                            ((o >= 1) & (x >= 1)).sum(), (o >= 1).sum(), (x >= 1).sum(),
                            ((o >= 10) & (x >= 10)).sum(), (o >= 10).sum() + 1e-12 * (x >= 10).sum()]
                    acc2 = DIARIO.setdefault((f, r.regiao, int(p_), 'x10'), np.zeros(1))
                    acc2 += [(x >= 10).sum()]
    return pd.concat(linhas, ignore_index=True), H, erro26, arf_series


DIARIO = {}


def tabela_diaria():
    """Viés (mm/dia e %), EMA, RMSE, r, detecção e alarme falso (≥ 1 e ≥ 10 mm), por fonte × região × período."""
    L = []
    chaves = [k for k in DIARIO if len(k) == 3]
    for f in ('br', 'x0', 'x1', 'x2'):
        for reg in REGIOES + ['Brasil']:
            for p_ in list(range(8)) + ['todos']:
                ks = [k for k in chaves if k[0] == f and (reg == 'Brasil' or k[1] == reg) and (p_ == 'todos' or k[2] == p_)]
                if not ks:
                    continue
                a = sum(DIARIO[k] for k in ks)
                x10 = sum(DIARIO[k + ('x10',)][0] for k in ks)
                n = a[0]
                if n < 100:
                    continue
                mo, mx = a[4] / n, a[5] / n
                vo, vx = a[6] / n - mo ** 2, a[7] / n - mx ** 2
                cov = a[8] / n - mo * mx
                L.append({'fonte': f, 'regiao': reg, 'periodo': PERIODOS[p_] if p_ != 'todos' else '1961-2026',
                          'pares_dia': int(n), 'vies_mm': a[1] / n, 'vies_pct': 100 * (a[5] / max(a[4], 1e-9) - 1),
                          'ema_mm': a[2] / n, 'rmse_mm': np.sqrt(a[3] / n), 'r': cov / np.sqrt(max(vo * vx, 1e-12)),
                          'pod1': a[9] / max(a[10], 1), 'far1': (a[11] - a[9]) / max(a[11], 1),
                          'pod10': a[12] / max(np.floor(a[13]), 1), 'far10': (x10 - a[12]) / max(x10, 1)})
    return pd.DataFrame(L)


def tabela_mensal(t):
    """Total do mês (meses completos do posto): viés %, EMA (mm/mês), r, por fonte × região × período."""
    L = []
    mi = (t.ano.to_numpy(int) - 1961) * 12 + t.mes.to_numpy(int) - 1
    per = PER_M[mi]
    for f in ('br', 'x0', 'x1', 'x2'):
        for reg in REGIOES + ['Brasil']:
            for p_ in list(range(8)) + ['todos']:
                k = t[f'{f}_tot'].notna().to_numpy() & (t.h | t.a26).to_numpy()
                if reg != 'Brasil':
                    k &= (t.regiao == reg).to_numpy()
                if p_ != 'todos':
                    k &= per == p_
                if k.sum() < 30:
                    continue
                o, x = t.posto_tot.to_numpy(float)[k], t[f'{f}_tot'].to_numpy(float)[k]
                L.append({'fonte': f, 'regiao': reg, 'periodo': PERIODOS[p_] if p_ != 'todos' else '1961-2026',
                          'pares_mes': int(k.sum()), 'vies_pct': 100 * (x.sum() / max(o.sum(), 1e-9) - 1),
                          'ema_mm': float(np.abs(x - o).mean()), 'r': float(np.corrcoef(o, x)[0, 1])})
    return pd.DataFrame(L)


def hist(H, tipo, f, regs, ests, pers):
    t = np.zeros(NB, np.int64)
    for reg in regs:
        h = H.get((tipo, f, reg))
        if h is None:
            continue
        for e in ests:
            for p in pers:
                t += h[e * 8 + p]
    return t


def calibrar_x2(H):
    mapa = []
    out = {}
    for reg in REGIOES:
        for e in range(4):
            qx = quantis(hist(H, 'm', 'x1', [reg], [e], [2, 3, 4]), NIVEIS)
            qb = quantis(hist(H, 'm', 'br', [reg], [e], [2, 3, 4]), NIVEIS)
            if np.isnan(qx).any() or np.isnan(qb).any() or (np.diff(qx) <= 0).any():
                continue
            r = np.r_[1.0, qb[1:] / qx[1:]]
            out[(reg, e)] = (qx, r)
            mapa.append({'regiao': reg, 'estacao': ESTACOES[e], **{f'q{n}_x1': a for n, a in zip(NIVEIS, qx)},
                         **{f'r{n}': b for n, b in zip(NIVEIS, r)}})
    return out, pd.DataFrame(mapa)


def arf(arf_series):
    L = []
    for pid, lst in arf_series.items():
        if len(lst) < 2:
            continue
        M = np.vstack([s for _, s in lst])
        todos = ~np.isnan(M).any(axis=0)
        mes_ok = np.add.reduceat((~todos).astype(np.int16), INI) == 0
        if mes_ok.sum() < 12:
            continue
        dias = mes_ok[MI]
        media = np.where(dias, M.mean(axis=0), 0.0)
        rx_media = np.maximum.reduceat(media, INI)[mes_ok]
        rx_ind = np.vstack([np.maximum.reduceat(np.where(dias, s, 0.0), INI)[mes_ok] for s in M])
        L.append({'pid': pid, 'regiao': lst[0][0], 'postos': len(lst), 'meses': int(mes_ok.sum()),
                  'rx1_media_postos': rx_media.mean(), 'rx1_posto_isolado': rx_ind.mean()})
    d = pd.DataFrame(L)
    if not d.empty:
        d['fator_area'] = d.rx1_media_postos / d.rx1_posto_isolado
    return d


def razoes(t, H, tipo, f, regs, ests, pers):
    """X ÷ posto: Rx1day médio, Rx3day médio, p95, p99, dias ≥ 50 mm."""
    mi = (t.ano.to_numpy(int) - 1961) * 12 + t.mes.to_numpy(int) - 1
    ok = t[tipo].to_numpy() & t.regiao.isin(regs).to_numpy() & np.isin(EST_M[mi], list(ests)) & \
        np.isin(PER_M[mi], list(pers)) & t[f'{f}_rx1'].notna().to_numpy()
    s = t[ok]
    qx = quantis(hist(H, tipo, f, regs, ests, pers), [95, 99])
    qp = quantis(hist(H, tipo, 'posto', regs, ests, pers), [95, 99])
    return {'postos': s.codigo.nunique(), 'meses': len(s),
            'rx1': s[f'{f}_rx1'].mean() / s.posto_rx1.mean() if len(s) else np.nan,
            'rx3': s[f'{f}_rx3'].mean() / s.posto_rx3.mean() if len(s) else np.nan,
            'p95': qx[0] / qp[0], 'p99': qx[1] / qp[1],
            'n50': s[f'{f}_n50'].sum() / max(s.posto_n50.sum(), 1),
            'tot': s[f'{f}_tot'].sum() / max(s.posto_tot.sum(), 1e-9)}


def restaurar():
    if NO_GITHUB:
        import d17_pixels
        d17_pixels.restaurar()


def main():
    restaurar()
    os.makedirs(SAIDA, exist_ok=True)
    inv = pd.read_csv(os.path.join(DADOS, 'inventario.csv'))
    inv = inv[inv.candidato].copy()
    inv['pid'] = inv.lin.astype(str) + '_' + inv.col.astype(str)
    px = pd.read_csv(os.path.join(DADOS, 'pixels.csv'))
    pid_idx = {p: i for i, p in enumerate(px.pid)}
    print('carregando pixels...', flush=True)
    sab, era = carregar_pixels('sab', pid_idx), carregar_pixels('era5', pid_idx)
    e = pd.read_csv(os.path.join(DADOS, 'estatico.csv.gz')).set_index('pid').reindex(px.pid)
    est = {'fator': e[[f'fator_{m:02d}' for m in range(1, 13)]].to_numpy(float),
           'teto': e[[f'teto_{m:02d}' for m in range(1, 13)]].to_numpy(float)}
    print('passe 1 (sem X2)...', flush=True)
    _, H1, _, _ = processar(inv, sab, era, est, pid_idx, None)
    mapa, mapa_df = calibrar_x2(H1)
    mapa_df.round(4).to_csv(os.path.join(SAIDA, 'x2_calibracao_1981_2010.csv'), index=False)
    print('passe 2 (com X2)...', flush=True)
    global MULTI
    MULTI = set(inv.pid[inv.pid.duplicated(keep=False)])
    t, H, erro26, arfs = processar(inv, sab, era, est, pid_idx, mapa, com_arf=True)
    t.to_pickle(os.path.join(LOCAL, 'd17_posto_mes.pkl'))
    # ---------------- parte H
    H_rel = []
    for reg in REGIOES + ['Brasil']:
        regs = REGIOES if reg == 'Brasil' else [reg]
        for p, nome in list(enumerate(PERIODOS[:7])) + [(None, '1961-2025')]:
            pers = list(range(7)) if p is None else [p]
            H_rel.append({'regiao': reg, 'periodo': nome, **razoes(t, H, 'h', 'br', regs, range(4), pers)})
    H_rel = pd.DataFrame(H_rel)
    H_rel.round(3).to_csv(os.path.join(SAIDA, 'h_br_sobre_posto.csv'), index=False)
    TD, TM = tabela_diaria(), tabela_mensal(t)
    TD.round(4).to_csv(os.path.join(SAIDA, 'estatisticas_diarias.csv'), index=False)
    TM.round(4).to_csv(os.path.join(SAIDA, 'estatisticas_mensais.csv'), index=False)
    A = arf(arfs)
    A.round(4).to_csv(os.path.join(SAIDA, 'fator_area_pixels.csv'), index=False)
    # ---------------- parte M: células região × estação × período
    cel = []
    janelas = [('2011-2025', [5, 6])] + [(PERIODOS[p], [p]) for p in range(2, 7)]
    for reg in REGIOES:
        for e_ in range(4):
            for nome, pers in janelas:
                rb = razoes(t, H, 'm', 'br', [reg], [e_], pers)
                for f in ('x0', 'x1', 'x2'):
                    rx = razoes(t, H, 'm', f, [reg], [e_], pers)
                    cel.append({'regiao': reg, 'estacao': ESTACOES[e_], 'periodo': nome, 'metodo': f,
                                'postos': rx['postos'], 'rx1_rel': rx['rx1'] / rb['rx1'] - 1,
                                'p99_rel': rx['p99'] / rb['p99'] - 1, 'tot_rel': rx['tot'] / rb['tot'] - 1})
            rb = razoes(t, H, 'm', 'br', [reg], [e_], [6])               # régua 2021–2025
            for f in ('x0', 'x1', 'x2'):
                rx = razoes(t, H, 'a26', f, [reg], [e_], [7])
                cel.append({'regiao': reg, 'estacao': ESTACOES[e_], 'periodo': '2026', 'metodo': f,
                            'postos': rx['postos'], 'rx1_rel': rx['rx1'] / rb['rx1'] - 1,
                            'p99_rel': rx['p99'] / rb['p99'] - 1, 'tot_rel': rx['tot'] / rb['tot'] - 1})
    C = pd.DataFrame(cel)
    C['conta'] = C.postos >= 15
    C['passa'] = (C.rx1_rel.abs() <= 0.10) & (C.p99_rel.abs() <= 0.10)
    C.round(4).to_csv(os.path.join(SAIDA, 'm_celulas.csv'), index=False)
    # X2: total mensal no máximo ±2% do X1, por região, em 2011–2025
    tot2 = {}
    for reg in REGIOES:
        s = t[t.m & (t.regiao == reg) & (t.ano.between(2011, 2025))]
        tot2[reg] = s.x2_tot.sum() / max(s.x1_tot.sum(), 1e-9) - 1
    x2_eleg = all(abs(v) <= 0.02 for v in tot2.values())
    passa = {f: bool(C[(C.metodo == f) & C.conta].passa.all()) for f in ('x0', 'x1', 'x2')}
    if passa['x1']:
        dec = '**Fica o X1** (a V1.8 revista, sem ajuste da cauda): passa em todas as células.'
    elif passa['x2'] and x2_eleg:
        dec = '**Entra o X2** (V1.8 revista + ajuste da cauda): o X1 não passa em todas as células e o X2 passa.'
    else:
        dec = '**Fica o X1 com aviso nos extremos**: nenhum método passa em todas as células.'
    mediana26 = quantis(erro26, [50])[0]
    # ---------------- relatório
    pct = lambda v: f'{100 * v:+.0f}%' if pd.notna(v) else '—'  # noqa: E731
    L = ['# D17: extremos de chuva, pluviômetros da ANA × SAB, 1961–2026 (resultado)', '',
         f'Postos usados: **{t.codigo.nunique()}** (≥ 120 meses completos com status 1), {len(t):,} postos-mês. '
         f'Conferência do X0 calculado × gravado em 2026: mediana do |erro| = {mediana26:.1f} mm/dia '
         f'({"ok" if mediana26 <= 0.1 else "ACIMA de 0,1: ver relato"}).', '',
         '## Parte H: o histórico (BR-DWGD) ÷ posto, Brasil e regiões', '',
         '| Região | Período | Postos | Rx1day | Rx3day | p95 | p99 | Dias ≥ 50 mm | Total |', '|---|---|---|---|---|---|---|---|---|']
    for x in H_rel.itertuples():
        L.append(f'| {x.regiao} | {x.periodo} | {x.postos} | {pct(x.rx1 - 1)} | {pct(x.rx3 - 1)} | {pct(x.p95 - 1)} | '
                 f'{pct(x.p99 - 1)} | {pct(x.n50 - 1)} | {pct(x.tot - 1)} |')
    L += ['', '**Fator de redução por área** (Rx1day da média dos postos do mesmo pixel ÷ Rx1day do posto isolado; o que '
          'uma grade de ~11 km "deveria" mostrar abaixo do ponto):', '']
    if not A.empty:
        for reg in REGIOES:
            a = A[A.regiao == reg]
            if len(a):
                L.append(f'- {reg}: {a.fator_area.median():.2f} (mediana de {len(a)} pixels com ≥ 2 postos)')
        L.append(f'- Brasil: {A.fator_area.median():.2f} ({len(A)} pixels)')
    L += ['', '## Diário × mensal (todos os postos; SAB = BR-DWGD até 2025, X1 = V1.8 revista)', '',
          '| Fonte | Escala | Pares | Viés | EMA | r | Detecção ≥ 1 mm / alarme falso | Detecção ≥ 10 mm / alarme falso |',
          '|---|---|---|---|---|---|---|---|']
    for f, nome in (('br', 'SAB histórico (BR-DWGD)'), ('x1', 'V1.8 revista (ERA5 calibrado)')):
        d_ = TD[(TD.fonte == f) & (TD.regiao == 'Brasil') & (TD.periodo == '1961-2026')]
        m_ = TM[(TM.fonte == f) & (TM.regiao == 'Brasil') & (TM.periodo == '1961-2026')]
        if len(d_):
            d_ = d_.iloc[0]
            L.append(f'| {nome} | diário | {d_.pares_dia:,} | {d_.vies_pct:+.1f}% | {d_.ema_mm:.1f} mm | {d_.r:.2f} | '
                     f'{100 * d_.pod1:.0f}% / {100 * d_.far1:.0f}% | {100 * d_.pod10:.0f}% / {100 * d_.far10:.0f}% |')
        if len(m_):
            m_ = m_.iloc[0]
            L.append(f'| {nome} | mensal | {m_.pares_mes:,} | {m_.vies_pct:+.1f}% | {m_.ema_mm:.0f} mm | {m_.r:.2f} | — | — |')
    L += ['', 'Por região e década: `estatisticas_diarias.csv` e `estatisticas_mensais.csv`.']
    L += ['', '## Parte M: o método de 2026 refeito de 1981 a 2025 (e 2026), contra a régua do BR-DWGD', '',
          'Diferença relativa (X ÷ posto) ÷ (BR ÷ posto) − 1; passa se Rx1day e p99 ficarem a ±10%. Células com ≥ 15 postos.', '',
          '| Método | Células que contam | Passam | Pior Rx1day | Pior p99 |', '|---|---|---|---|---|']
    for f in ('x0', 'x1', 'x2'):
        c = C[(C.metodo == f) & C.conta]
        L.append(f'| {f.upper()} | {len(c)} | {int(c.passa.sum())} | {pct(c.rx1_rel.iloc[c.rx1_rel.abs().argmax()]) if len(c) else "—"} | '
                 f'{pct(c.p99_rel.iloc[c.p99_rel.abs().argmax()]) if len(c) else "—"} |')
    L += ['', '2011–2025 por região (média das estações):', '', '| Região | X0 Rx1day | X1 Rx1day | X2 Rx1day | X0 p99 | X1 p99 | X2 p99 |',
          '|---|---|---|---|---|---|---|']
    for reg in REGIOES:
        c = C[(C.regiao == reg) & (C.periodo == '2011-2025')].groupby('metodo')[['rx1_rel', 'p99_rel']].mean()
        L.append(f'| {reg} | ' + ' | '.join(pct(c.rx1_rel.get(f)) for f in ('x0', 'x1', 'x2')) + ' | ' +
                 ' | '.join(pct(c.p99_rel.get(f)) for f in ('x0', 'x1', 'x2')) + ' |')
    L += ['', f'X2 muda o total mensal (2011–2025): ' + ', '.join(f'{k} {100 * v:+.1f}%' for k, v in tot2.items()) +
          f' → {"elegível" if x2_eleg else "NÃO elegível (> ±2%)"}.', '', '## Decisão (regra fixada antes)', '', dec, '',
          'Tabelas: `m_celulas.csv`, `h_br_sobre_posto.csv`, `fator_area_pixels.csv`, `x2_calibracao_1981_2010.csv`.']
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as fo:
        fo.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    # sensibilidade: status 1 e 2 (só a parte H, Brasil e regiões, 1961–2025)
    t2, H2, _, _ = processar(inv, sab, era, est, pid_idx, None, status_validos=(1, 2))
    S = [{'regiao': reg, **razoes(t2, H2, 'h', 'br', REGIOES if reg == 'Brasil' else [reg], range(4), range(7))}
         for reg in REGIOES + ['Brasil']]
    pd.DataFrame(S).round(3).to_csv(os.path.join(SAIDA, 'h_sensibilidade_status12.csv'), index=False)


if __name__ == '__main__':
    main()
