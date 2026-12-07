# D37: TESTE DE APROVAÇÃO DO SAB_V2 (versão atual × SAB_V2), com todas as métricas.
# Regras fixadas antes de rodar em pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md (06/12/2026 16h25, commit 3e44e39).
# Pedido do responsável (06/12/2026 ~16h20): "faça todos os testes antes para aprovar a versão 2 do sab ... o resumo
# final de como está a última versão e como ficará a versão 2, com todas as métricas". SÓ LEITURA: nada é gravado no
# Earth Engine.
#     python pesquisa/sab_v2/d37_aprovacao.py local     B1, B2, T1, U1, O1 (dados do repositório; minutos)
#     python pesquisa/sab_v2/d37_aprovacao.py hist      emenda 1: B3, B4, T2, T3, U2 (dados do repositório)
#     python pesquisa/sab_v2/d37_aprovacao.py P1        precipitação × automáticas do INMET 2000–2026 (artefatos D24/D17)
#     python pesquisa/sab_v2/d37_aprovacao.py P2        precipitação (BR-DWGD) × pluviômetros da ANA 1961–2025 (D17)
#     python pesquisa/sab_v2/d37_aprovacao.py resumo    RESUMO_SAB_V2.md com o que já existe
#     D37_SINTETICO=1 ...                               só o teste sintético
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'cascata'), os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'escoamento'),
          os.path.join(PESQ, 'solo')):
    if p not in sys.path:
        sys.path.insert(0, p)

SAIDA = os.path.join(PESQ, 'resultados_d37')
BRT = timezone(timedelta(hours=-3))
SEMENTE = 20261206
N_BOOT = 2000                     # emenda 4: 2.000 sorteios por blocos de 2° × 2°
BLOCO_GRAUS = 2.0
LIMIARES = (1, 10, 20, 50)        # emenda 4, item 4 (mm/dia)
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']
ESTACAO_DO_MES = {12: 'DJF', 1: 'DJF', 2: 'DJF', 3: 'MAM', 4: 'MAM', 5: 'MAM', 6: 'JJA', 7: 'JJA', 8: 'JJA',
                  9: 'SON', 10: 'SON', 11: 'SON'}
X7REG = {'Norte': 'QMfc90', 'Nordeste': 'QMfc95', 'Centro-Oeste': 'QMc95', 'Sudeste': 'QMfc95', 'Sul': 'QMc95'}
# métricas por unidade que entram no quadro do D35: (nome, coluna, margem, menor é melhor, margem relativa?)
QUADRO = {'abs_vies_pct': ('|viés| %', 3.0, True, False), 'kge': ('KGE', 0.05, False, False),
          'nse': ('NSE', 0.05, False, False), 'r': ('r', 0.02, False, False), 'mae': ('MAE', 0.05, True, True),
          'rmse': ('RMSE', 0.05, True, True), 'abs_vies': ('|viés| (unidade)', 0.005, True, False),
          'ubrmse': ('ubRMSE', 0.005, True, False), 'p99': ('erro do p99 %', 3.0, True, False),
          'pod': ('detecção ≥ 1 mm %', 3.0, False, False), 'far': ('alarme falso ≥ 1 mm %', 3.0, True, False),
          'ets': ('ETS ≥ 1 mm', 0.02, False, False), 'ets10': ('ETS ≥ 10 mm', 0.02, False, False),
          'ets20': ('ETS ≥ 20 mm', 0.02, False, False), 'ets50': ('ETS ≥ 50 mm', 0.02, False, False),
          'rx1day': ('erro do Rx1day %', 3.0, True, False), 'r95p': ('erro do R95p %', 3.0, True, False)}
COLS = ['n', 'media_obs', 'media_sab', 'vies', 'vies_pct', 'mae', 'rmse', 'ubrmse', 'r', 'r2', 'beta', 'gama', 'kge', 'nse']


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


# ================================================================ métricas a partir de somas (exatas, sem guardar pares)
SOMAS = ['n', 'se', 'sx', 'see', 'sxx', 'sex', 'sad', 'eo', 'xo', 'ex'] + [f'{k}{t}' for t in LIMIARES[1:] for k in ('eo', 'xo', 'ex')]


def somas(E, X, lote=400):
    """Somas por linha (unidade × tempo): n, Σo, Σs, Σo², Σs², Σo·s, Σ|s−o| e contagens de dias ≥ 1 mm."""
    out = {k: np.zeros(len(E)) for k in SOMAS}
    for i in range(0, len(E), lote):
        e = np.asarray(E[i:i + lote], float)
        x = np.asarray(X[i:i + lote], float)
        ok = np.isfinite(e) & np.isfinite(x)
        e, x = np.where(ok, e, 0.0), np.where(ok, x, 0.0)
        s = slice(i, i + lote)
        out['n'][s] = ok.sum(1)
        out['se'][s], out['sx'][s] = e.sum(1), x.sum(1)
        out['see'][s], out['sxx'][s], out['sex'][s] = (e * e).sum(1), (x * x).sum(1), (e * x).sum(1)
        out['sad'][s] = np.abs(x - e).sum(1)
        for t in LIMIARES:
            eo, xo = ok & (e >= t), ok & (x >= t)
            k = '' if t == 1 else str(t)
            out['eo' + k][s], out['xo' + k][s], out['ex' + k][s] = eo.sum(1), xo.sum(1), (eo & xo).sum(1)
    return pd.DataFrame(out)


def metricas_de_somas(S, minimo=1):
    """Métricas de um conjunto de somas (DataFrame com uma linha por unidade, ou uma Series somada)."""
    S = S.to_frame().T if isinstance(S, pd.Series) else S
    n = S.n.to_numpy(float)
    with np.errstate(all='ignore'):
        mo, ms = S.se / n, S.sx / n
        vo = S.see / n - mo ** 2
        vs = S.sxx / n - ms ** 2
        cov = S.sex / n - mo * ms
        mse = (S.see + S.sxx - 2 * S.sex) / n
        r = cov / np.sqrt(vo * vs)
        beta = ms / mo
        gama = (np.sqrt(vs) / ms) / (np.sqrt(vo) / mo)
        out = pd.DataFrame({
            'n': n, 'media_obs': mo, 'media_sab': ms, 'vies': ms - mo, 'vies_pct': 100 * (S.sx / S.se - 1),
            'mae': S.sad / n, 'rmse': np.sqrt(np.maximum(mse, 0)),
            'ubrmse': np.sqrt(np.maximum(mse - (ms - mo) ** 2, 0)), 'r': r, 'r2': r ** 2, 'beta': beta, 'gama': gama,
            'kge': 1 - np.sqrt((r - 1) ** 2 + (beta - 1) ** 2 + (gama - 1) ** 2),
            'nse': 1 - mse / vo,
            'pod': 100 * S.ex / S.eo, 'far': 100 * (S.xo - S.ex) / S.xo})
        for t in LIMIARES:                      # ETS (Gilbert): acerto descontado o acaso, Wilks (2011)
            k = '' if t == 1 else str(t)
            if 'eo' + k not in S:
                continue
            h, m_, fa = S['ex' + k], S['eo' + k] - S['ex' + k], S['xo' + k] - S['ex' + k]
            hr = S['eo' + k] * S['xo' + k] / n
            out['ets' + k] = ((h - hr) / (h + m_ + fa - hr)).to_numpy(float)
    out['abs_vies_pct'] = out.vies_pct.abs()
    out['abs_vies'] = out.vies.abs()
    out = out.replace([np.inf, -np.inf], np.nan)
    out.loc[n < minimo, [c for c in out.columns if c != 'n']] = np.nan
    return out.reset_index(drop=True)


def metricas_pares(o, s):
    """As mesmas métricas direto dos pares (para tabelas longas)."""
    o, s = np.asarray(o, float)[None, :], np.asarray(s, float)[None, :]
    return metricas_de_somas(somas(o, s)).iloc[0]


def por_unidade(df, unidade, col_o, col_s, minimo=3):
    linhas = []
    for u, g in df.groupby(unidade):
        m = metricas_pares(g[col_o], g[col_s])
        if m.n >= minimo:
            linhas.append({unidade: u, **m.to_dict()})
    return pd.DataFrame(linhas)


def mensal_matriz(M, mes_idx):
    """Total mensal por linha, só nos meses completos (NaN no resto)."""
    ok = np.isfinite(M)
    ini = np.r_[0, np.flatnonzero(np.diff(mes_idx)) + 1]
    tot = np.add.reduceat(np.where(ok, M, 0.0), ini, axis=1)
    cnt = np.add.reduceat(ok.astype(np.int32), ini, axis=1)
    dias = np.diff(np.r_[ini, M.shape[1]])
    return np.where(cnt == dias[None, :], tot, np.nan).astype(np.float32)


# Emenda 11 (07/12/2026), revista pela emenda 12: regra do mês válido. Principal: ≥ 90% dos dias com estação e SAB e
# nenhuma falha de 4 ou mais dias seguidos (no máximo 3 seguidos), mais exigente que as duas regras da OMM: a "3/5" do
# WMO-No. 341 (1989; até 5 faltando e até 3 seguidos) e a do WMO-No. 1203 (2017; descarta com 11 ou mais faltando).
# Sensibilidade: 100% (a regra antiga) e ≥ 80% (mesma falha máxima). Total do mês somado só nos dias pareados.
REGRAS_MES = {'mensal': (0.9, 4), 'mensal (100%)': (1.0, 1), 'mensal (≥ 80%)': (0.8, 4)}
# margens do D38 §1 para dizer se a conclusão muda com a regra do mês
MARGEM_SENS = {'r': 0.02, 'kge': 0.05, 'abs_vies_pct': 3.0, 'mae_rel': 0.05}


def mensal_pares(E, X, mes_idx, regras=REGRAS_MES, lote=1000):
    """Totais mensais por linha, somando estação e SAB só nos dias em que os dois existem. O mês vale com fração de
    dias pareados ≥ f e maior falha (dias seguidos sem par, dentro do mês) < g. Devolve {regra: (Em, Xm)} (NaN = não vale)."""
    mes_idx = np.asarray(mes_idx)
    ini = np.r_[0, np.flatnonzero(np.diff(mes_idx)) + 1]
    dias = np.diff(np.r_[ini, len(mes_idx)])
    nm = len(ini)
    mes_do_dia = np.repeat(np.arange(nm), dias)
    comeco = np.zeros(len(mes_idx), bool)
    comeco[ini] = True
    out = {k: (np.full((len(E), nm), np.nan, np.float32), np.full((len(E), nm), np.nan, np.float32)) for k in regras}
    for i in range(0, len(E), lote):
        e = np.asarray(E[i:i + lote], np.float32)
        x = np.asarray(X[i:i + lote], np.float32)
        ok = np.isfinite(e) & np.isfinite(x)
        te = np.add.reduceat(np.where(ok, e, 0), ini, axis=1, dtype=np.float64)
        tx = np.add.reduceat(np.where(ok, x, 0), ini, axis=1, dtype=np.float64)
        cnt = np.add.reduceat(ok.astype(np.int32), ini, axis=1)
        gap = np.zeros((len(e), nm), np.int32)
        run = np.zeros(len(e), np.int32)
        for j in range(len(mes_idx)):
            if comeco[j]:
                run[:] = 0
            run = np.where(ok[:, j], 0, run + 1)
            np.maximum(gap[:, mes_do_dia[j]], run, out=gap[:, mes_do_dia[j]])
        frac = cnt / dias[None, :]
        for k, (fmin, gmax) in regras.items():
            vale = (frac >= fmin - 1e-9) & (gap < gmax) & (cnt > 0)
            out[k][0][i:i + lote] = np.where(vale, te, np.nan)
            out[k][1][i:i + lote] = np.where(vale, tx, np.nan)
    return out


def sensibilidade_mensal(C, per, versoes):
    """Emenda 11: a conclusão (SAB_V2 − atual) muda com a regra do mês? Brasil e regiões; margens do D38 §1."""
    v0, v1 = versoes[0], versoes[-1]
    L = ['| Estrato | Regra do mês | Meses (pares) | Viés % atual → SAB_V2 | MAE atual → SAB_V2 | r atual → SAB_V2 | '
         'KGE atual → SAB_V2 | A conclusão muda? |', '|---|---|---|---|---|---|---|---|']
    c = C[(C.periodo == per) & C.escala.str.startswith('mensal') & C.estrato.isin(['Brasil', 'região'])]
    for valor, g in c.groupby('valor', sort=False):
        def dif(regra):
            a = g[(g.escala == regra) & (g.versao == v0)]
            b = g[(g.escala == regra) & (g.versao == v1)]
            if a.empty or b.empty:
                return None
            a, b = a.iloc[0], b.iloc[0]
            return a, b, {'abs_vies_pct': abs(b.vies_pct) - abs(a.vies_pct), 'r': b.r - a.r, 'kge': b.kge - a.kge,
                          'mae_rel': (b.mae - a.mae) / a.mae if a.mae else np.nan}
        base = dif('mensal')
        for regra in REGRAS_MES:
            d = dif(regra)
            if d is None:
                continue
            a, b, dd = d
            muda = '—'
            if base is not None and regra != 'mensal':
                ruins = [k for k, m in MARGEM_SENS.items() if np.isfinite(dd[k]) and np.isfinite(base[2][k]) and
                         (abs(dd[k] - base[2][k]) > m or (np.sign(dd[k]) != np.sign(base[2][k]) and
                                                           max(abs(dd[k]), abs(base[2][k])) > m))]
                muda = ('sim: ' + ', '.join(ruins)) if ruins else 'não'
            L.append(f'| {valor} | {regra} | {int(a.n)} | {f(a.vies_pct, 1)} → {f(b.vies_pct, 1)} | {f(a.mae)} → {f(b.mae)} | '
                     f'{f(a.r, 3)} → {f(b.r, 3)} | {f(a.kge, 3)} → {f(b.kge, 3)} | {muda} |')
    return L


def erro_p99(E, X, minimo=100):
    out = np.full(len(E), np.nan)
    for k in range(len(E)):
        ok = np.isfinite(E[k]) & np.isfinite(X[k])
        e, x = E[k][ok], X[k][ok]
        if (e >= 1).sum() < minimo or (x >= 1).sum() < minimo:
            continue
        out[k] = 100 * abs(np.percentile(x[x >= 1], 99) / np.percentile(e[e >= 1], 99) - 1)
    return out


def qc_precipitacao(E):
    """Emenda 4, item 9: tira valores < 0 ou > 500 mm/dia e o mesmo valor ≠ 0 repetido ≥ 10 dias seguidos.
    Muda a matriz no lugar quando ela já é float32 (as do P2 são grandes)."""
    E = np.asarray(E, dtype=np.float32)
    n_fora = n_rep = 0
    for k in range(len(E)):
        v = E[k]
        fora = np.isfinite(v) & ((v < 0) | (v > 500))
        if fora.any():
            n_fora += int(fora.sum())
            v[fora] = np.nan
        ok = np.isfinite(v) & (v != 0)
        if ok.sum() < 10:
            continue
        mud = np.r_[True, (v[1:] != v[:-1]) | ~ok[1:] | ~ok[:-1]]
        ini = np.flatnonzero(mud)
        tam = np.diff(np.r_[ini, len(v)])
        for a, t in zip(ini[(tam >= 10) & ok[ini]], tam[(tam >= 10) & ok[ini]]):
            v[a:a + t] = np.nan
            n_rep += int(t)
    return E, f'{n_fora} valores fora de 0–500 mm/dia e {n_rep} em sequências de ≥ 10 dias iguais e ≠ 0 retirados'


def extremos_etccdi(E, X, anos, min_dias=300, lote=400):
    """Emenda 4, item 4: erro % do Rx1day (média das máximas anuais) e do R95p (total anual acima do p95 dos dias
    ≥ 1 mm de cada série no período, como no ETCCDI), por linha. Só anos com ≥ min_dias pares válidos."""
    anos = np.asarray(anos)
    ini = np.r_[0, np.flatnonzero(np.diff(anos)) + 1]          # dias em ordem: um segmento por ano
    rx, r95 = np.full(len(E), np.nan), np.full(len(E), np.nan)
    for i in range(0, len(E), lote):
        e = np.asarray(E[i:i + lote], float)
        x = np.asarray(X[i:i + lote], float)
        ok = np.isfinite(e) & np.isfinite(x)
        e, x = np.where(ok, e, np.nan), np.where(ok, x, np.nan)
        cnt = np.add.reduceat(ok.astype(np.int32), ini, axis=1)
        ano_ok = cnt >= min_dias
        with np.errstate(all='ignore'):
            p95e = np.nanpercentile(np.where(e >= 1, e, np.nan), 95, axis=1)
            p95x = np.nanpercentile(np.where(x >= 1, x, np.nan), 95, axis=1)
            mo = np.maximum.reduceat(np.where(ok, e, -np.inf), ini, axis=1)
            ms = np.maximum.reduceat(np.where(ok, x, -np.inf), ini, axis=1)
            to = np.add.reduceat(np.where(ok & (e > p95e[:, None]), e, 0.0), ini, axis=1)
            ts = np.add.reduceat(np.where(ok & (x > p95x[:, None]), x, 0.0), ini, axis=1)
            na = ano_ok.sum(1)
            m_o = np.where(ano_ok, mo, 0).sum(1) / na
            m_s = np.where(ano_ok, ms, 0).sum(1) / na
            t_o = np.where(ano_ok, to, 0).sum(1) / na
            t_s = np.where(ano_ok, ts, 0).sum(1) / na
            molhado = ((e >= 1).sum(1) >= 50) & ((x >= 1).sum(1) >= 50) & (na > 0)
            rx[i:i + lote] = np.where(molhado & (m_o > 0), 100 * np.abs(m_s / m_o - 1), np.nan)
            r95[i:i + lote] = np.where(molhado & (t_o > 0), 100 * np.abs(t_s / t_o - 1), np.nan)
    return rx, r95


# ================================================================ quadro do D35 (emendas 1 e 2) com a semente do D37
def blocos_de(U, graus=None):
    """Bloco de 2° × 2° de cada unidade (emenda 4, item 1); None quando não há coordenada. graus: outro tamanho
    (emenda 12: sensibilidade com 1° e 4°)."""
    g = graus or BLOCO_GRAUS
    for la, lo in (('lat', 'lon'), ('gauge_lat', 'gauge_lon')):
        if la in U and lo in U and np.isfinite(U[la].to_numpy(float)).all():
            return (np.floor(U[la].to_numpy(float) / g) * 1000 + np.floor(U[lo].to_numpy(float) / g)).astype(int)
    return None


def bh(p):
    """p ajustado por Benjamini e Hochberg (1995), taxa de falsas descobertas (emenda 12: só leitura, ao lado do Holm)."""
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    if not len(ok):
        return out
    o = ok[np.argsort(p[ok])]
    m = len(o)
    adj = [p[j] * m / (i + 1) for i, j in enumerate(o)]
    out[o] = np.minimum(np.minimum.accumulate(adj[::-1])[::-1], 1.0)
    return out


def mediana_ponderada(v, W):
    """Mediana de v com pesos inteiros W (sorteios × unidades), vetorizada."""
    o = np.argsort(v)
    vs, Ws = v[o], W[:, o].astype(np.float64)
    c = np.cumsum(Ws, axis=1)
    tot = c[:, -1:]
    lo = (c >= tot / 2).argmax(axis=1)
    hi = (c > tot / 2).argmax(axis=1)
    return 0.5 * (vs[lo] + vs[hi])


def ic_dif_medianas(a, b, semente=SEMENTE, blocos=None):
    """Mudança da mediana (b − a), IC 95% e p bicaudal do bootstrap. Com blocos: sorteia blocos inteiros (2.000
    sorteios), e cada unidade pesa quantas vezes o bloco dela saiu (emenda 4, itens 1 e 3)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    if len(a) == 0:
        return np.nan, np.nan, np.nan, 0, np.nan, 0
    rng = np.random.default_rng(semente)
    if blocos is not None:
        bl = np.asarray(blocos)[ok]
        ub, inv = np.unique(bl, return_inverse=True)
        nb = len(ub)
        bs = []
        for i in range(0, N_BOOT, 250):
            k = min(250, N_BOOT - i)
            cont = np.zeros((k, nb), np.int32)
            sorteio = rng.integers(0, nb, (k, nb))
            np.add.at(cont, (np.repeat(np.arange(k), nb), sorteio.ravel()), 1)
            W = cont[:, inv]
            bs.append(mediana_ponderada(b, W) - mediana_ponderada(a, W))
        bs = np.concatenate(bs)
    else:
        nb = 0
        idx = rng.integers(0, len(a), (N_BOOT, len(a)))
        bs = np.median(b[idx], axis=1) - np.median(a[idx], axis=1)
    p = min(1.0, 2 * (min((bs <= 0).sum(), (bs >= 0).sum()) + 1) / (N_BOOT + 1))
    return (float(np.median(b) - np.median(a)), float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975)), len(a),
            p, nb)


def holm(p):
    """p ajustado por Holm (1979)."""
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    if not len(ok):
        return out
    o = ok[np.argsort(p[ok])]
    m = len(o)
    adj = np.maximum.accumulate([(m - i) * p[j] for i, j in enumerate(o)])
    out[o] = np.minimum(adj, 1.0)
    return out


def julgar(mud, lo, hi, margem, menor, n, p_holm=0.0):
    """Emenda 4, item 3: "melhora" e "veto" exigem também o p ajustado por Holm < 0,05."""
    if n < 10:
        return 'pequeno'
    if not np.isfinite(mud):
        return 'sem dados'
    piora = mud if menor else -mud
    sig = np.isfinite(p_holm) and p_holm < 0.05
    ic_ruim = ((lo > 0) if menor else (hi < 0)) and sig
    ic_bom = ((hi < 0) if menor else (lo > 0)) and sig
    if piora > margem and ic_ruim:
        return 'veto'
    if piora > margem:
        return 'aviso'
    return 'melhora' if ic_bom else 'neutro'


def estratos_de(U):
    g = [('Brasil', 'Brasil', np.ones(len(U), bool))]
    if 'regiao' in U:
        g += [('região', r, (U.regiao == r).to_numpy()) for r in REG if (U.regiao == r).any()]
    if 'clima' in U:
        g += [('clima', c, (U.clima == c).to_numpy()) for c in CLIMAS if (U.clima == c).any()]
    return g


def quadro(A, B, metricas):
    """A, B: métricas por unidade (mesma ordem; colunas regiao/clima em A) da versão atual e do SAB_V2."""
    L = []
    bl_all = blocos_de(A)
    bl_sens = {g: blocos_de(A, g) for g in (1.0, 4.0)}          # emenda 12: sensibilidade ao tamanho do bloco
    for tipo, valor, sel in estratos_de(A):
        for col in metricas:
            if col not in A or col not in B:
                continue
            nome, margem, menor, rel = QUADRO[col]
            a, b = A[col].to_numpy(float)[sel], B[col].to_numpy(float)[sel]
            mud, lo, hi, n, p, nb = ic_dif_medianas(a, b, blocos=None if bl_all is None else bl_all[sel])
            mg = margem * abs(np.nanmedian(a)) if rel and np.isfinite(a).any() else margem
            sens = {}
            for g, blg in bl_sens.items():
                if blg is None:
                    continue
                _, lo_g, hi_g, _, p_g, _ = ic_dif_medianas(a, b, blocos=blg[sel])
                sens[f'ic_lo_b{int(g)}'], sens[f'ic_hi_b{int(g)}'], sens[f'p_b{int(g)}'] = lo_g, hi_g, p_g
            L.append({'estrato': tipo, 'valor': valor, 'n': n, 'blocos': nb if bl_all is not None else 'sem coordenada',
                      'metrica': nome, 'col': col, 'atual': float(np.nanmedian(a)) if n else np.nan,
                      'v2': float(np.nanmedian(b)) if n else np.nan, 'mudanca': mud, 'ic_lo': lo, 'ic_hi': hi, 'p': p,
                      'margem': mg, 'menor': menor, **sens})
    q = pd.DataFrame(L)
    if not len(q):
        return q
    q['p_holm'] = np.nan
    q['p_bh'] = np.nan
    for col, g in q.groupby('col'):            # família de Holm: os estratos de uma métrica (emenda 4, item 3)
        q.loc[g.index, 'p_holm'] = holm(g.p.to_numpy())
        q.loc[g.index, 'p_bh'] = bh(g.p.to_numpy())             # emenda 12: só leitura
    q['situacao'] = [julgar(r.mudanca, r.ic_lo, r.ic_hi, r.margem, r.menor, r.n, r.p_holm) for r in q.itertuples()]
    # emenda 12: a situação muda com o bloco de 1° ou 4°, com o BH no lugar do Holm, ou com a margem × 0,5 ou × 2?
    sens = []
    for r in q.itertuples():
        muda = []
        for g in (1, 4):
            if f'ic_lo_b{g}' in q and np.isfinite(getattr(r, f'ic_lo_b{g}')):
                ph = holm(q.loc[q.col == r.col, f'p_b{g}'].to_numpy())[list(q.index[q.col == r.col]).index(r.Index)]
                if julgar(r.mudanca, getattr(r, f'ic_lo_b{g}'), getattr(r, f'ic_hi_b{g}'), r.margem, r.menor, r.n, ph) != r.situacao:
                    muda.append(f'bloco {g}°')
        if julgar(r.mudanca, r.ic_lo, r.ic_hi, r.margem, r.menor, r.n, r.p_bh) != r.situacao:
            muda.append('BH')
        for fm in (0.5, 2.0):
            if julgar(r.mudanca, r.ic_lo, r.ic_hi, r.margem * fm, r.menor, r.n, r.p_holm) != r.situacao:
                muda.append(f'margem × {fm:g}'.replace('.', ','))
        sens.append(', '.join(muda) if muda else 'estável')
    q['sensibilidade'] = sens
    return q.drop(columns=['col', 'margem', 'menor'])


def recomendar(q, principal):
    br = q[(q.estrato == 'Brasil') & (q.metrica == principal)]
    if not len(br):
        return 'sem dados'
    br = br.iloc[0]
    resto = q[(q.estrato != 'Brasil') & (q.metrica == principal)]
    vetos = q[(q.estrato != 'Brasil') & (q.situacao == 'veto')]
    avisos = resto[resto.situacao.isin(['aviso', 'pequeno'])]
    if br.situacao != 'melhora':
        return f'não aprovada (o Brasil não melhora no {principal}: {br.situacao})'
    if len(vetos):
        return 'volta ao atual onde há veto: ' + ', '.join(sorted({f'{r.valor} ({r.metrica})' for r in vetos.itertuples()}))
    if len(avisos):
        return 'pronta com aviso em ' + ', '.join(sorted({str(r.valor) for r in avisos.itertuples()}))
    return 'pronta'


# ================================================================ tabelas de saída
def conjunto(U_som, info, teste, escala, periodo, versao, minimo):
    """Linhas do conjunto (somas juntas) e das medianas por unidade, por estrato."""
    L = []
    pu = metricas_de_somas(U_som, minimo)
    for tipo, valor, sel in estratos_de(info):
        if not sel.any():
            continue
        tot = metricas_de_somas(U_som[sel].sum(), 1).iloc[0].to_dict()
        med = pu[sel]
        L.append({'teste': teste, 'escala': escala, 'periodo': periodo, 'versao': versao, 'estrato': tipo, 'valor': valor,
                  'unidades': int(med.n.notna().sum() and (med.r.notna() | med.mae.notna()).sum()), **tot,
                  **{f'{k}_med': float(med[k].median()) for k in ('abs_vies_pct', 'mae', 'rmse', 'r', 'kge', 'nse')}})
    return L


def conjunto_longo(df, unidade, col_o, cols_s, teste, escala, periodo, minimo=3):
    """Para tabelas longas (bacias, pontos): devolve (linhas do conjunto, métricas por unidade de cada versão)."""
    info = df.drop_duplicates(unidade).set_index(unidade)[[c for c in ('regiao', 'clima', 'lat', 'lon', 'gauge_lat', 'gauge_lon')
                                                           if c in df]]
    us = sorted(df[unidade].unique())
    info = info.reindex(us).reset_index()
    L, PU = [], {}
    for versao, cs in cols_s.items():
        S = pd.concat([somas(g[col_o].to_numpy()[None, :], g[cs].to_numpy()[None, :])
                       for _, g in df.groupby(unidade)], ignore_index=True)
        L += conjunto(S, info, teste, escala, periodo, versao, minimo)
        PU[versao] = metricas_de_somas(S, minimo).assign(**{c: info[c].to_numpy() for c in info.columns if c != unidade})
    return L, PU


def f(x, nd=2):
    return '—' if x is None or not np.isfinite(x) else f'{x:.{nd}f}'


def tabela_conjunto(C, unidade_txt, nd=2):
    """Atual × SAB_V2 lado a lado: valor e diferença."""
    L = [f'| Estrato | Versão | Unidades | n pares | Média obs. ({unidade_txt}) | Média SAB | Viés ({unidade_txt}) | Viés % | MAE | '
         'RMSE | ubRMSE | r | r² | KGE | NSE | \\|viés\\| % mediano | r mediano | KGE mediano |',
         '|' + '---|' * 18]
    for (_, valor), g in C.groupby(['estrato', 'valor'], sort=False):
        for r in g.itertuples():
            L.append(f'| {valor} | {r.versao} | {r.unidades} | {int(r.n)} | {f(r.media_obs, nd)} | {f(r.media_sab, nd)} | '
                     f'{f(r.vies, nd)} | {f(r.vies_pct, 1)} | {f(r.mae, nd)} | {f(r.rmse, nd)} | {f(r.ubrmse, nd)} | '
                     f'{f(r.r, 3)} | {f(r.r2, 3)} | {f(r.kge, 3)} | {f(r.nse, 3)} | {f(r.abs_vies_pct_med, 1)} | '
                     f'{f(r.r_med, 3)} | {f(r.kge_med, 3)} |')
    return L


def tabela_quadro(q, nd=3):
    L = ['| Estrato | Valor | n (blocos de 2°) | Métrica | Atual | SAB_V2 | Diferença (IC 95% por blocos) | p (Holm) | Situação | '
         'Muda com (emenda 12) |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for r in q.itertuples():
        L.append(f'| {r.estrato} | {r.valor} | {r.n} ({r.blocos}) | {r.metrica} | {f(r.atual, nd)} | {f(r.v2, nd)} | '
                 f'{r.mudanca:+.{nd}f} ({r.ic_lo:+.{nd}f} a {r.ic_hi:+.{nd}f}) | {r.p_holm:.3f} | {r.situacao} | '
                 f'{getattr(r, "sensibilidade", "—")} |')
    return L


def salvar(nome, C, Q, L):
    os.makedirs(SAIDA, exist_ok=True)
    pd.DataFrame(C).to_csv(os.path.join(SAIDA, f'{nome}_conjunto.csv'), index=False)
    if Q is not None and len(Q):
        Q.to_csv(os.path.join(SAIDA, f'{nome}_quadro.csv'), index=False)
    open(os.path.join(SAIDA, f'{nome}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:30]), flush=True)


# ================================================================ B1, B2: escoamento × vazão
def parte_b():
    import d12_tabela as T
    import d12_treino as TR
    import estratos as X
    b = pd.read_csv(os.path.join(T.CAM, 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    v4 = pd.read_csv(os.path.join(T.CAM, 'vazao_ana_2019_2025.csv.gz'))
    d = T.montar()
    Xc = T.entradas(d, 'nucleo')
    d = d.merge(v4[['id', 'ano', 'mes', 'q_v4_mm']], on=['id', 'ano', 'mes'], how='left')
    d = d.merge(b[['id', 'gauge_lat', 'gauge_lon']], on='id', how='left')
    d['clima'] = X.estratos(d.gauge_lat.values, d.gauge_lon.values)['clima']
    d['regiao'] = d.regiao_ibge
    d['atual'] = d.esc_sup + d.esc_sub                       # o que o SAB_V1 entrega hoje
    saidas, CC, QQ = [], [], []
    for nome, treino, teste, obs, txt in (
            ('B1', d.alvo.notna() & (d.ano <= 2018), d.ano.between(2019, 2025), 'q_v4_mm',
             'vazão da ANA 2019–2025 (nunca vista; M2 treinado em 1961–2018)'),
            ('B2', d.alvo.notna() & d.ano.between(1981, 2018), d.ano.between(1961, 1979), 'q_obs_mm',
             'vazão do CAMELS-BR 1961–1979 (nunca vista; M2 treinado em 1981–2018)')):
        tr = d[treino]
        m = TR.m2().fit(tr[Xc].to_numpy(float), tr.alvo.to_numpy())
        te = d[teste & (d.avaliacao == 1) & d[obs].notna() & (d.m0_total > 0)].copy()
        te['obs'] = te[obs]
        te['M0'] = te.m0_total
        te['M2'] = np.minimum(te.m0_total * np.exp(np.clip(m.predict(te[Xc].to_numpy(float)), -T.LIM, T.LIM)),
                              te.chuva.clip(lower=0))
        te['v2'] = np.where(te.gauge_region == 'parnaiba', te.M0, te.M2)       # M2r (recuo no Parnaíba)
        n_mes = te.groupby('id').size()
        te = te[te.id.isin(n_mes[n_mes >= 36].index)]
        C, PU = conjunto_longo(te, 'id', 'obs', {'atual (SAB_V1)': 'atual', 'M0 (E3+R2, V1.8)': 'M0', 'SAB_V2 (M2r)': 'v2'},
                               nome, 'mensal', txt, minimo=36)
        q = quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (M2r)'], ['kge', 'abs_vies_pct', 'nse', 'r', 'rmse'])
        q.insert(0, 'teste', nome)
        CC += C
        QQ.append(q)
        rec = recomendar(q, 'KGE')
        saidas.append((nome, txt, pd.DataFrame(C), q, rec, te.id.nunique()))
    return saidas, CC, pd.concat(QQ, ignore_index=True)


# ================================================================ T1: evapotranspiração real × balanço
def parte_t():
    import d12_tabela as T
    import d12_treino as TR
    import d14_d22 as D14
    import estratos as X
    b = pd.read_csv(os.path.join(T.CAM, 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    v4 = pd.read_csv(os.path.join(T.CAM, 'vazao_ana_2019_2025.csv.gz'))
    d = T.montar().merge(v4[['id', 'ano', 'mes', 'q_v4_mm']], on=['id', 'ano', 'mes'], how='left')
    novo = d.ano.between(2019, 2025)
    d.loc[novo, 'q_obs_mm'] = d.loc[novo, 'q_v4_mm']
    a, Xa = D14.anual(d)
    tr = a[a.ano_h <= 2018]
    tt = a[a.ano_h.between(2020, 2025) & (a.avaliacao == 1)].copy()
    mt = TR.m2().fit(tr[Xa].to_numpy(float), tr.alvo.to_numpy())
    tt['T2'] = np.minimum(tt.et * np.exp(mt.predict(tt[Xa].to_numpy(float))), tt.eto)
    tt = tt.merge(b[['id', 'gauge_lat', 'gauge_lon']], on='id', how='left')
    tt['clima'] = X.estratos(tt.gauge_lat.values, tt.gauge_lon.values)['clima']
    tt['regiao'] = tt.regiao_ibge
    C, PU = conjunto_longo(tt, 'id', 'et_bal', {'atual (SAB_V1)': 'et', 'SAB_V2 (T2)': 'T2'}, 'T1', 'anual',
                           'anos hidrológicos 2019/20–2024/25', minimo=1)
    q = quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (T2)'], ['abs_vies_pct', 'mae'])
    q.insert(0, 'teste', 'T1')
    return C, q, recomendar(q, '|viés| %'), tt.id.nunique()


# ================================================================ U1: umidade do solo × SMAP
def parte_u():
    import d35_emenda6_local as E6
    t = E6.carregar_u()
    p = t.drop_duplicates('ponto')[['ponto', 'regiao', 'clima', 'porosidade']]
    esc_p = dict(zip(p.ponto, E6.dividir(p.regiao.to_numpy())))
    t['esc'] = t.ponto.map(esc_p)
    t['U0'] = t.sm5
    cal = t[t.esc & t.ano.isin([2024, 2025])]
    tt = t[~t.esc & (t.ano == 2026) & t.smap3.notna() & t.U0.notna()].copy()
    tt['U0b'] = E6.aplicar_vies(tt, 'U0', E6.vies_regiao_mes(cal, 'U0'))
    n = tt.groupby('ponto').size()
    tt = tt[tt.ponto.isin(n[n >= 30].index)]
    C, PU = conjunto_longo(tt, 'ponto', 'smap3', {'atual (SAB_V1)': 'U0', 'SAB_V2 (U0b)': 'U0b'}, 'U1', 'diária',
                           '2026 (viés ajustado em 2024–2025 na outra metade dos pontos)', minimo=30)
    q = quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (U0b)'], ['abs_vies', 'ubrmse', 'r', 'rmse'])
    q.insert(0, 'teste', 'U1')
    return C, q, recomendar(q, '|viés| (unidade)'), tt.ponto.nunique()


# ================================================================ O1: as variáveis que não mudam
NOMES_D23 = {'chuva': 'precipitação', 'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar',
             'ur': 'umidade relativa do ar', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
             'eto': 'evapotranspiração de referência', 'vpd': 'déficit de pressão de vapor'}
NOMES_CASC = {'pr': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
              'eto': 'evapotranspiração de referência', 'esc': 'escoamento', 'solo': 'umidade do solo 0–5 cm'}


def parte_o():
    L = ['## O1. Como estão as variáveis (SAB_V1 atual; no SAB_V2 as sem correção ficam iguais)', '',
         '### 1961–2026 × 626 estações convencionais do INMET (D23; 1961–2025 não é independente: o BR-DWGD usa essas '
         'estações; 2026 é independente)', '',
         '| Variável | Escala | Período | Estações | n | Viés (unidade) | Viés % | MAE | RMSE | r | r anomalias | POD ≥ 1 mm | FAR ≥ 1 mm |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    m = pd.read_csv(os.path.join(PESQ, 'resultados_d23', 'medidas.csv'))
    m = m[(m.regiao == 'Brasil') & m.periodo.isin(['todos', '2026'])]
    for r in m.sort_values(['variavel', 'escala', 'periodo']).itertuples():
        L.append(f'| {NOMES_D23.get(r.variavel, r.variavel)} | {r.escala} | {"1961–2026" if r.periodo == "todos" else r.periodo} | '
                 f'{r.estacoes} | {r.n} | {f(r.vies, 3)} | {f(r.vies_pct, 1)} | {f(r.ema, 3)} | {f(r.rmse, 3)} | '
                 f'{f(r.r, 3)} | {f(r.r_anom, 3)} | {f(r.pod1, 3)} | {f(r.far1, 3)} |')
    c = pd.read_csv(os.path.join(PESQ, 'resultados_cascata', 'METRICAS_COMPLETAS.csv'))
    c = c[(c.lugar == 'Brasil') & c.versao.isin(['E0', 'V18S'])]
    L += ['', '### 2026: V1.7 (E0) × V1.8 gravada (V18S), contra as estações e referências independentes (cascata)', '',
          '| Variável | Fonte | Escala | Versão | n pares | Viés % | MAE | RMSE | ubRMSE | r | KGE | NSE | \\|viés\\| % mediano |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in c.itertuples():
        L.append(f'| {NOMES_CASC.get(r.var, r.var)} | {r.fonte} | {r.escala} | {"V1.7" if r.versao == "E0" else "V1.8"} | '
                 f'{r.n_pares} | {f(r.vies_pct, 1)} | {f(r.mae, 3)} | {f(r.rmse, 3)} | {f(r.ubrmse, 3)} | {f(r.r, 3)} | '
                 f'{f(r.kge, 3)} | {f(r.nse, 3)} | {f(r.abs_vies_med, 1)} |')
    return L


def parte_local():
    L = [f'# D37: teste de aprovação do SAB_V2, parte local ({agora()}, Brasília)', '',
         'Regras fixadas antes em `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`. Só leitura (dados do repositório). '
         '"Atual" = o que o SAB_V1 entrega hoje; "SAB_V2" = com a correção do pacote. Bootstrap das unidades, 1.000 '
         'sorteios, semente 20261206.', '']
    CC, QQ, REC = [], [], {}
    saidas, Cb, Qb = parte_b()
    CC += Cb
    QQ.append(Qb)
    for nome, txt, C, q, rec, nb in saidas:
        REC[nome] = rec
        L += [f'## {nome}. Escoamento total (superficial + subsuperficial) × {txt}', '', f'{nb} bacias de avaliação com ≥ 36 meses. '
              'Atual = escoamento gravado no SAB_V1; M0 = E3 + R2 (o da V1.8); SAB_V2 = M2r (M2 com recuo para o M0 no '
              'Parnaíba). Escala mensal (mm/mês).', '', f'**Recomendação (regra fixada): {rec}.**', '',
              '### Conjunto e medianas por bacia', ''] + tabela_conjunto(C, 'mm/mês', 1) + \
             ['', '### Quadro do D35 (atual → SAB_V2)', ''] + tabela_quadro(q) + ['']
    C, q, rec, nb = parte_t()
    CC += C
    QQ.append(q)
    REC['T1'] = rec
    L += ['## T1. Evapotranspiração real × balanço das bacias (precipitação − vazão)', '',
          f'{nb} bacias de avaliação, anos hidrológicos 2019/20–2024/25 (vazão da ANA nunca vista). Atual = evapotranspiração '
          'real do SAB_V1; SAB_V2 = T2. Escala anual (mm/ano).', '', f'**Recomendação (regra fixada): {rec}.**', '',
          '### Conjunto e medianas por bacia', ''] + tabela_conjunto(pd.DataFrame(C), 'mm/ano', 0) + \
         ['', '### Quadro do D35', ''] + tabela_quadro(q) + ['']
    C, q, rec, npt = parte_u()
    CC += C
    QQ.append(q)
    REC['U1'] = rec
    L += ['## U1. Umidade volumétrica do solo 0–5 cm × SMAP L3', '',
          f'{npt} pontos da metade de conferência, dias de 2026 (o viés do U0b foi ajustado em 2024–2025 na outra metade). '
          'Escala diária (m³/m³).', '', f'**Recomendação (regra fixada): {rec}.**', '',
          '### Conjunto e medianas por ponto', ''] + tabela_conjunto(pd.DataFrame(C), 'm³/m³', 3) + \
         ['', '### Quadro do D35', ''] + tabela_quadro(q, 4) + ['']
    L += parte_o()
    pd.DataFrame([{'teste': k, 'recomendacao': v} for k, v in REC.items()]).to_csv(
        os.path.join(SAIDA, 'LOCAL_recomendacoes.csv'), index=False) if os.makedirs(SAIDA, exist_ok=True) is None else None
    salvar('LOCAL', CC, pd.concat(QQ, ignore_index=True), L)
    return 0


# ================================================================ emenda 1: os outros períodos (B3, B4, T2, T3, U2)
def grupos_d12(d):
    """Os 10 grupos de bacias do V1 do D12 (mesmo sorteio: semente 20261130, por região do IBGE)."""
    import d12_treino as TR
    rng = np.random.default_rng(TR.SEMENTE)
    ids = d[['id', 'regiao_ibge']].drop_duplicates('id')
    g = {}
    for _, h in ids.groupby('regiao_ibge'):
        v = h.id.to_numpy().copy()
        rng.shuffle(v)
        g.update({x: k % 10 for k, x in enumerate(v)})
    return g


def com_estratos(t):
    import estratos as X
    b = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    t = t.merge(b[['id', 'gauge_lat', 'gauge_lon']], on='id', how='left')
    t['clima'] = X.estratos(t.gauge_lat.values, t.gauge_lon.values)['clima']
    t['regiao'] = t.regiao_ibge
    return t


def bloco_esc(te, nome, periodo, minimo):
    n_mes = te.groupby('id').size()
    te = te[te.id.isin(n_mes[n_mes >= minimo].index)]
    C, PU = conjunto_longo(te, 'id', 'obs', {'atual (SAB_V1)': 'atual', 'SAB_V2 (M2r)': 'v2'}, nome, 'mensal', periodo,
                           minimo=minimo)
    q = quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (M2r)'], ['kge', 'abs_vies_pct', 'nse', 'r', 'rmse'])
    q.insert(0, 'periodo', periodo)
    q.insert(0, 'teste', nome)
    return C, q, te.id.nunique()


def parte_hist():
    import d12_tabela as T
    import d12_treino as TR
    import d14_d22 as D14
    L = [f'# D37 emenda 1: os outros períodos, parte local ({agora()}, Brasília)', '',
         'Regras fixadas antes (emenda 1 de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`, commit 8a30339). Só leitura.', '']
    CC, QQ, REC = [], [], {}
    d = com_estratos(T.montar())
    Xc = T.entradas(d, 'nucleo')
    d['atual'] = d.esc_sup + d.esc_sub
    d['grupo'] = d.id.map(grupos_d12(d))
    # ---- B3: bacias novas 1981–2018
    partes = []
    for k in range(10):
        tr = d[(d.grupo != k) & d.ano.between(1981, 2018) & d.alvo.notna()]
        te = d[(d.grupo == k) & d.ano.between(1981, 2018) & (d.avaliacao == 1) & d.q_obs_mm.notna() & (d.m0_total > 0)].copy()
        if te.empty:
            continue
        m = TR.m2().fit(tr[Xc].to_numpy(float), tr.alvo.to_numpy())
        m2 = np.minimum(te.m0_total * np.exp(np.clip(m.predict(te[Xc].to_numpy(float)), -T.LIM, T.LIM)), te.chuva.clip(lower=0))
        te['v2'] = np.where(te.gauge_region == 'parnaiba', te.m0_total, m2)
        te['obs'] = te.q_obs_mm
        partes.append(te)
        print(f'   B3: grupo {k} pronto', flush=True)
    b3 = pd.concat(partes, ignore_index=True)
    for per, sel in (('1981–2000', b3.ano <= 2000), ('2001–2018', b3.ano >= 2001)):
        C, q, nb = bloco_esc(b3[sel], 'B3', per, 36)
        CC += C
        QQ.append(q)
        REC[f'B3 {per}'] = recomendar(q, 'KGE')
        L += [f'## B3. Escoamento total × vazão, bacias novas, {per} ({nb} bacias)', '',
              f'**Recomendação: {REC[f"B3 {per}"]}.**', ''] + tabela_conjunto(pd.DataFrame(C), 'mm/mês', 1) + [''] + tabela_quadro(q) + ['']
    # ---- B4: 2026 (D33; o SAB_V1 de 2026 já é a V1.8 = M0)
    # emenda 4: refeito por bacia com blocos de 2° e Holm (antes vinha pronto do TRATAMENTO_M2r.csv)
    b4 = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'd33_bacias_2026.csv'))
    cb = pd.read_csv(os.path.join(PESQ, 'dados', 'camels', 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    b4 = com_estratos(b4.drop(columns=[c for c in ('gauge_lat', 'gauge_lon') if c in b4]))
    if b4.gauge_lat.isna().any():
        b4 = b4.drop(columns=['gauge_lat', 'gauge_lon']).merge(cb[['id', 'gauge_lat', 'gauge_lon']], on='id', how='left')
    A4 = pd.DataFrame({'abs_vies_pct': b4.vies_M0.abs(), 'regiao': b4.regiao, 'clima': b4.clima,
                       'gauge_lat': b4.gauge_lat, 'gauge_lon': b4.gauge_lon})
    B4 = A4.assign(abs_vies_pct=np.where(b4.gauge_region == 'parnaiba', b4.vies_M0.abs(), b4.vies_M2.abs()))
    q4 = quadro(A4, B4, ['abs_vies_pct'])
    q4.insert(0, 'periodo', '2026')
    q4.insert(0, 'teste', 'B4')
    QQ.append(q4)
    REC['B4 2026'] = recomendar(q4, '|viés| %')
    L += ['## B4. Escoamento total em 2026 (240 bacias, total do período; D33/TRATAMENTO_M2r)', '',
          'Em 2026 o SAB_V1 já é a V1.8 (E3 + R2 = M0). Só há o |viés| do total (sem série mensal completa).', '',
          f'**Recomendação: {REC["B4 2026"]}.**', ''] + tabela_quadro(q4) + ['']
    # ---- T2 (1961–1979) e T3 (bacias novas 1981–2018)
    a, Xa = D14.anual(d)
    a['grupo'] = a.id.map(grupos_d12(d))
    cortes = [('T2', '1961–1979', a.ano_h.between(1981, 2018), a.ano_h.between(1961, 1979))]
    cortes += [('T3', None, (a.grupo != k) & a.ano_h.between(1981, 2018), (a.grupo == k) & a.ano_h.between(1981, 2018))
               for k in range(10)]
    res = {'T2': [], 'T3': []}
    for nome, _, i_tr, i_te in cortes:
        tr, tt = a[i_tr], a[i_te & (a.avaliacao == 1)].copy()
        if tt.empty:
            continue
        mt = TR.m2().fit(tr[Xa].to_numpy(float), tr.alvo.to_numpy())
        tt['T2'] = np.minimum(tt.et * np.exp(mt.predict(tt[Xa].to_numpy(float))), tt.eto)
        res[nome].append(tt)
    tt_all = {'T2': {'1961–1979': pd.concat(res['T2'])}}
    t3 = pd.concat(res['T3'])
    tt_all['T3'] = {'1981–2000': t3[t3.ano_h <= 2000], '2001–2018': t3[t3.ano_h >= 2001]}
    for nome, pers in tt_all.items():
        for per, tt in pers.items():
            tt = com_estratos(tt)
            C, PU = conjunto_longo(tt, 'id', 'et_bal', {'atual (SAB_V1)': 'et', 'SAB_V2 (T2)': 'T2'}, nome, 'anual', per, minimo=3)
            q = quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (T2)'], ['abs_vies_pct', 'mae', 'r', 'kge'])
            q.insert(0, 'periodo', per)
            q.insert(0, 'teste', nome)
            CC += C
            QQ.append(q)
            REC[f'{nome} {per}'] = recomendar(q, '|viés| %')
            L += [f'## {nome}. Evapotranspiração real × balanço das bacias, {per} ({tt.id.nunique()} bacias)', '',
                  f'**Recomendação: {REC[f"{nome} {per}"]}.**', ''] + tabela_conjunto(pd.DataFrame(C), 'mm/ano', 0) + \
                 [''] + tabela_quadro(q) + ['']
    # ---- U2: SMAP 2015–2023
    import d35_emenda6_local as E6
    arqs = [os.path.join(PESQ, 'resultados_d13', 'dias', f'{y}.csv.gz') for y in range(2015, 2026)]
    t = pd.concat([pd.read_csv(x, usecols=['data', 'versao', 'ponto', 'sm5', 'smap3']) for x in arqs], ignore_index=True)
    t['data'] = pd.to_datetime(t.data)
    t['ano'], t['mes'] = t.data.dt.year, t.data.dt.month
    t = t.merge(E6.pontos(), on='ponto', how='left')
    p = t.drop_duplicates('ponto')[['ponto', 'regiao']]
    t['esc'] = t.ponto.map(dict(zip(p.ponto, E6.dividir(p.regiao.to_numpy()))))
    t['U0'] = t.sm5
    b2 = E6.vies_regiao_mes(t[t.esc & t.ano.isin([2024, 2025])], 'U0')
    tt = t[~t.esc & t.ano.between(2015, 2023) & t.smap3.notna() & t.U0.notna()].copy()
    tt['U0b'] = E6.aplicar_vies(tt, 'U0', b2)
    # antes de 2024 o arquivo guarda só o dia 15 de cada mês (~4 dias com SMAP por ponto e ano): um período só, ≥ 20 dias
    for per, sel in (('2015–2023', tt.ano <= 2023),):
        x = tt[sel]
        n = x.groupby('ponto').size()
        x = x[x.ponto.isin(n[n >= 20].index)]
        C, PU = conjunto_longo(x, 'ponto', 'smap3', {'atual (SAB_V1)': 'U0', 'SAB_V2 (U0b)': 'U0b'}, 'U2', 'diária', per, minimo=20)
        q = quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (U0b)'], ['abs_vies', 'ubrmse', 'r', 'rmse'])
        q.insert(0, 'periodo', per)
        q.insert(0, 'teste', 'U2')
        CC += C
        QQ.append(q)
        REC[f'U2 {per}'] = recomendar(q, '|viés| (unidade)')
        L += [f'## U2. Umidade do solo 0–5 cm × SMAP L3, {per} ({x.ponto.nunique()} pontos)', '',
              'Amostra: dia 15 de cada mês (o que o D13 guardou antes de 2024); pontos com ≥ 20 dias. Um período só, '
              'porque ano a ano seriam ~4 dias por ponto.', '',
              f'**Recomendação: {REC[f"U2 {per}"]}.**', ''] + tabela_conjunto(pd.DataFrame(C), 'm³/m³', 3) + \
             [''] + tabela_quadro(q, 4) + ['']
    os.makedirs(SAIDA, exist_ok=True)
    pd.DataFrame([{'teste': k, 'recomendacao': v} for k, v in REC.items()]).to_csv(
        os.path.join(SAIDA, 'HIST_recomendacoes.csv'), index=False)
    salvar('HIST', CC, pd.concat(QQ, ignore_index=True), L)
    return 0


# ================================================================ precipitação: X7reg sobre uma base qualquer
def x7reg(E, B, regs, est_d, mes_idx, esc, tr_d):
    """X7reg (mesmo método por região da emenda 7) ajustado de novo sobre a base B, na metade de escolha e nos dias tr_d.
    Feito região por região (só o método daquela região), o que dá o mesmo resultado do composto da emenda 7 com menos
    memória."""
    import d35_tratamentos as TR
    Y = B.copy()
    for r, k in X7REG.items():
        li = np.flatnonzero(regs == r)
        if not len(li):
            continue
        Er, Br, rr = E[li], B[li], regs[li]
        ch = {(r, s): (np.flatnonzero(esc[li]), np.flatnonzero(tr_d & (est_d == s))) for s in ('DJF', 'MAM', 'JJA', 'SON')}
        lim = TR.limiar_umido(Br, ch, 90 if k.endswith('90') else 95)
        if k.startswith('QMf'):
            Z = TR.aplicar_cauda(Br, rr, est_d, TR.ajustar_qmf(Er, Br, ch), lim, True)
        else:
            Z = TR.aplicar_cauda(Br, rr, est_d, TR.ajustar_qm(Er, Br, None, None, ch), lim, False)
        Y[li] = TR.conservar_mes(Br, Z, mes_idx)
        del Z
    return Y


def fundir_f2(P, G, W, B):
    """F2 do D21 (diferença, dia a dia, vizinhos de outros blocos), só o F2 e em float32 (menos memória)."""
    F2 = np.empty_like(G)
    for t in range(P.shape[1]):
        p, g = P[:, t].astype(float), G[:, t].astype(float)
        a = ~np.isnan(p) & ~np.isnan(g)
        pa, ga = np.where(a, p, 0), np.where(a, g, 0)
        cnt = B @ a.astype(float)
        den = W @ a.astype(float)
        dd = W @ np.where(a, pa - ga, 0) / np.maximum(den, 1e-12)
        molhados = B @ (a & (pa >= 1)).astype(float)
        usa = cnt >= 3
        f2 = np.where(usa, np.maximum(g + dd, 0), g)
        F2[:, t] = np.where(usa & (g < 0.1) & (molhados < 2), 0, f2)
    return F2


def avaliar_chuva(nome, info, E, versoes, periodos, mes_idx, txt):
    """info: regiao/clima por linha (só as linhas de conferência). versoes: {nome: matriz}. periodos: {nome: máscara}."""
    C, QQ, recs = [], [], {}
    nomes = list(versoes)
    E, qc = qc_precipitacao(E)
    anos = np.asarray(mes_idx) // 12
    coords = {c: info[c].to_numpy() for c in ('lat', 'lon') if c in info}
    for per, sel in periodos.items():
        mi = mes_idx[sel]
        PU = {}
        for v, Xv in versoes.items():
            Sd = somas(E[:, sel], Xv[:, sel])
            pu = metricas_de_somas(Sd, 365 if per != '2026' else 150)
            pu['p99'] = erro_p99(E[:, sel], Xv[:, sel])
            if v in (nomes[0], nomes[-1]):
                pu['rx1day'], pu['r95p'] = extremos_etccdi(E[:, sel], Xv[:, sel], anos[sel])
            PU[v] = pu.assign(regiao=info.regiao.to_numpy(), clima=info.clima.to_numpy(), **coords)
            C += conjunto(Sd, info, nome, 'diária', per, v, 365 if per != '2026' else 150)
            for regra, (Em, Xm) in mensal_pares(E[:, sel], Xv[:, sel], mi).items():   # emenda 11
                C += conjunto(somas(Em, Xm), info, nome, regra, per, v, 12 if per != '2026' else 5)
        q = quadro(PU[nomes[0]], PU[nomes[-1]], ['abs_vies_pct', 'p99', 'rx1day', 'r95p', 'r', 'kge', 'nse', 'mae', 'pod',
                                                 'far', 'ets', 'ets10', 'ets20', 'ets50'])
        q.insert(0, 'periodo', per)
        # emenda 4, item 5: estações do ano (só leitura; um veto numa estação do ano vira aviso)
        est_d = np.array([ESTACAO_DO_MES[(int(k) % 12) + 1] for k in mes_idx])
        for est in ('DJF', 'MAM', 'JJA', 'SON'):
            se = sel & (est_d == est)
            if se.sum() < 60:
                continue
            Pe = {v: metricas_de_somas(somas(E[:, se], versoes[v][:, se]), 90 if per != '2026' else 30).assign(
                regiao=info.regiao.to_numpy(), clima=info.clima.to_numpy(), **coords) for v in (nomes[0], nomes[-1])}
            qe = quadro(Pe[nomes[0]], Pe[nomes[-1]], ['abs_vies_pct', 'r', 'ets'])
            qe['situacao'] = qe.situacao.replace({'veto': 'aviso (estação do ano)'})
            qe['estrato'] = qe.estrato + ' · ' + est
            qe.insert(0, 'periodo', per + ' · ' + est)
            qe.insert(0, 'teste', nome)
            QQ.append(qe)
        q.insert(0, 'teste', nome)
        QQ.append(q)
        recs[per] = recomendar(q, '|viés| %')
    Q = pd.concat(QQ, ignore_index=True)
    C = pd.DataFrame(C)
    L = [f'# D37 {nome}: precipitação, {txt} ({agora()}, Brasília)', '',
         'Regras fixadas antes em `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emendas 1 a 5). Só leitura. Métricas por '
         'estação ou posto (metade de conferência) e no conjunto, diárias e mensais (emenda 11: mês com ≥ 90% dos dias '
         'pareados e sem falha de 5 ou mais dias seguidos, total somado nos dias pareados; sensibilidade com 100% e ≥ 80%). '
         'A recomendação usa as métricas diárias por estação. IC 95% por blocos de '
         '2° × 2°, p ajustado por Holm entre os estratos; ETS = acerto descontado o acaso; Rx1day e R95p como no ETCCDI.', '',
         f'Controle de qualidade da verdade (emenda 4, item 9): {qc}.', '']
    for per in periodos:
        L += [f'## {per}', '', f'**Recomendação (regra fixada; principal |viés| %): {recs[per]}.**', '']
        for esc in ('diária', 'mensal'):
            L += [f'### Conjunto, escala {esc} (mm/{"dia" if esc == "diária" else "mês"})', '']
            L += tabela_conjunto(C[(C.periodo == per) & (C.escala == esc)], 'mm', 2) + ['']
        L += ['### Sensibilidade da escala mensal à regra do mês (emenda 11; Brasil e regiões)', '']
        L += sensibilidade_mensal(C, per, nomes) + ['']
        L += ['### Quadro do D35 (por estação; atual → SAB_V2)', ''] + tabela_quadro(Q[Q.periodo == per]) + ['']
        Qe = Q[Q.periodo.str.startswith(per + ' · ')]
        if len(Qe):
            L += ['### Por estação do ano (só leitura; não muda a recomendação)', ''] + tabela_quadro(Qe) + ['']
    pd.DataFrame([{'teste': nome, 'periodo': k, 'recomendacao': v} for k, v in recs.items()]).to_csv(
        os.path.join(SAIDA, f'{nome}_recomendacoes.csv'), index=False) if os.makedirs(SAIDA, exist_ok=True) is None else None
    salvar(nome, C, Q, L)
    return 0


def parte_p1(so_mensal=False):
    """Automáticas do INMET 2000–2026: base = grade ERA5-Land calibrada (X1 do D24; a de 2026 e da previsão)."""
    import d24_automaticas as A24
    import d35_tratamentos as TR
    m, E, X1, F2 = TR.carregar()
    regs = m.regiao.to_numpy()
    esc = TR.dividir(regs, TR.SEMENTE_DIV)
    DIAS = A24.DIAS
    est_d = np.array([ESTACAO_DO_MES[k] for k in DIAS.month])
    mes_idx = ((DIAS.year - 2000) * 12 + DIAS.month - 1).to_numpy()
    F2w = (0.5 * X1 + 0.5 * F2).astype(np.float32)
    V2 = x7reg(E, F2w, regs, est_d, mes_idx, esc, np.asarray(DIAS.year <= 2012)).astype(np.float32)
    conf = ~esc
    info = m[conf].reset_index(drop=True)
    anos = DIAS.year.to_numpy()
    periodos = {'2000–2012': anos <= 2012, '2013–2025': (anos >= 2013) & (anos <= 2025), '2026': anos == 2026,
                '2000–2026': np.ones(len(anos), bool)}
    versoes = {'atual (X1)': X1[conf], 'só F2w': F2w[conf], 'SAB_V2 (F2w + X7reg)': V2[conf]}
    if so_mensal:
        return mensal_depois('P1', info, E[conf], versoes, periodos, mes_idx, '07/12, 07h59')
    return avaliar_chuva('P1', info, E[conf], versoes, periodos, mes_idx,
                         'automáticas do INMET 2000–2026, base ERA5-Land calibrada (a de 2026)')


def mensal_depois(nome, info, E, versoes, periodos, mes_idx, quando):
    """Emenda 11: sensibilidade da escala mensal de um teste que JÁ TINHA SAÍDO com a regra de 100% (P1, P2, P2A).
    FEITA DEPOIS DO RESULTADO: não muda a recomendação (métricas diárias por unidade) e não substitui o <nome>.md."""
    E, qc = qc_precipitacao(E)
    C = []
    for per, sel in periodos.items():
        mi = mes_idx[sel]
        for v, Xv in versoes.items():
            for regra, (Em, Xm) in mensal_pares(E[:, sel], Xv[:, sel], mi).items():
                C += conjunto(somas(Em, Xm), info, nome, regra, per, v, 12 if per != '2026' else 5)
    C = pd.DataFrame(C)
    nomes = list(versoes)
    L = [f'# D37 {nome}: sensibilidade da escala mensal à regra do mês ({agora()}, Brasília)', '',
         f'**Feita depois do resultado do {nome} ({quando}), a pedido do responsável (emenda 11).** Não muda a recomendação '
         f'do {nome}, que usa as métricas diárias por unidade, e não substitui o `{nome}.md` (que usou só meses 100% completos).',
         'Regras: principal = mês com ≥ 90% dos dias pareados e sem falha de 5 ou mais dias seguidos; sensibilidade = 100% '
         '(a do P1.md) e ≥ 80%. Total somado só nos dias com estação e SAB. "A conclusão muda?" compara a diferença '
         'SAB_V2 − atual de cada regra com a da principal, pelas margens do D38 §1 (r 0,02; KGE 0,05; |viés| 3 pontos; '
         'MAE 5%).', '', f'Controle de qualidade da verdade: {qc}.', '']
    for per in periodos:
        L += [f'## {per}', ''] + sensibilidade_mensal(C, per, nomes) + ['']
        for regra in REGRAS_MES:
            L += [f'### Conjunto, {regra} (mm/mês)', ''] + tabela_conjunto(C[(C.periodo == per) & (C.escala == regra)], 'mm', 2) + ['']
    os.makedirs(SAIDA, exist_ok=True)
    C.to_csv(os.path.join(SAIDA, f'{nome}_mensal_sensibilidade.csv'), index=False)
    open(os.path.join(SAIDA, f'{nome}_MENSAL_SENSIBILIDADE.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]), flush=True)
    return 0


def parte_p2(so_mensal=False):
    """Pluviômetros da ANA 1961–2025: base = SAB_V1 histórico (BR-DWGD) no pixel do posto."""
    import d17_analise as A
    import d21_fusao as F
    import estratos as X
    A.restaurar()
    inv = pd.read_csv(os.path.join(A.DADOS, 'inventario.csv'))
    inv = inv[inv.candidato].copy()
    inv['pid'] = inv.lin.astype(str) + '_' + inv.col.astype(str)
    px = pd.read_csv(os.path.join(A.DADOS, 'pixels.csv'))
    pid_idx = {p: i for i, p in enumerate(px.pid)}
    sab = A.carregar_pixels('sab', pid_idx)
    fim = A.NDIAS                                       # emenda 1: até 2026
    P, S, linhas = [], [], []
    for r in inv.itertuples():
        arq = os.path.join(A.LOCAL, 'postos', f'{r.codigo}.npz')
        if not os.path.exists(arq) or r.pid not in pid_idx:
            continue
        z = np.load(arq)
        ok = (z['st'][:fim] == 1) & (z['val'][:fim] >= 0)
        if ok.sum() < 3 * 365:
            continue
        s = sab[pid_idx[r.pid], :fim]
        P.append(np.where(ok, z['val'][:fim] / 10.0, np.nan).astype(np.float32))
        S.append(np.where(s >= 0, s / 10.0, np.nan).astype(np.float32))
        linhas.append({'codigo': r.codigo, 'regiao': r.regiao, 'lat': r.lat, 'lon': r.lon, 'pid': r.pid})
    del sab
    inv = pd.DataFrame(linhas)
    P, S = np.vstack(P), np.vstack(S)
    print(f'   {len(inv)} postos da ANA com ≥ 3 anos em 1961–2026', flush=True)
    # dia do posto (leitura às 7h/9h) × dia do BR-DWGD: o deslocamento com maior correlação mediana em 1961–1990
    ate90 = int(np.flatnonzero(A.ANO == 1990)[-1]) + 1
    amostra = np.random.default_rng(SEMENTE).choice(len(P), min(800, len(P)), replace=False)

    def r_med(lag):
        p = P[amostra, 1:ate90] if lag == -1 else P[amostra, :ate90 - 1]
        g = S[amostra, :ate90 - 1]
        return float(np.nanmedian(r_linhas(p, g)))
    cor = {lag: r_med(lag) for lag in (0, -1)}
    lag = max(cor, key=cor.get)
    if lag == -1:
        P = np.c_[P[:, 1:], np.full((len(P), 1), np.nan, np.float32)]
    print(f'   deslocamento do posto: {lag} (r mediana {cor})', flush=True)
    # emenda 2, regra 7: 2026 é ERA5-Land (0–24 UTC), não BR-DWGD: o deslocamento de 2026 é escolhido à parte
    i26 = np.flatnonzero(A.ANO[:fim] == 2026)
    lag26, cor26 = 0, {}
    if len(i26):
        P26 = P[:, i26]
        boas = np.flatnonzero(np.isfinite(P26).sum(1) >= 150)
        am26 = boas[:800]

        def desloca(M, k):
            out = np.full_like(M, np.nan)
            if k == 0:
                return M.copy()
            if k > 0:
                out[:, k:] = M[:, :-k]
            else:
                out[:, :k] = M[:, -k:]
            return out
        r26 = lambda k: r_linhas(desloca(P26[am26], k), S[am26][:, i26], minimo=150)  # noqa: E731
        cor26 = {k: float(np.nanmedian(r26(k))) for k in (-1, 0, 1)} if len(am26) else {}
        if cor26:
            lag26 = max(cor26, key=cor26.get)
            P[:, i26] = desloca(P26, lag26)
        del P26
    print(f'   deslocamento em 2026 (à parte): {lag26} (r mediana {cor26})', flush=True)
    inv['clima'] = X.estratos(inv.lat.values, inv.lon.values)['clima']
    regs = inv.regiao.to_numpy()
    esc = np.zeros(len(inv), bool)
    rng = np.random.default_rng(SEMENTE)
    for rg in np.unique(regs):
        i = np.flatnonzero(regs == rg)
        rng.shuffle(i)
        esc[i[:len(i) // 2]] = True
    W, B, _ = F.vizinhos(inv)                          # vizinhos até 50 km, de outro bloco de 1° (D21)
    F2w = fundir_f2(P, S, W, B)
    F2w *= 0.5
    F2w += 0.5 * S
    ano, mes = A.ANO[:fim], A.MES[:fim]
    est_d = np.array([ESTACAO_DO_MES[k] for k in mes])
    mes_idx = ((ano - 1961) * 12 + mes - 1).astype(int)
    V2 = x7reg(P, F2w, regs, est_d, mes_idx, esc, ano <= 1990).astype(np.float32)
    # emenda 2, regra 3: P2-área = média dos postos do mesmo pixel (≥ 3 postos no dia) × o pixel
    pix = {p: i for p, i in inv.groupby('pid').indices.items() if len(i) >= 3}
    if pix:
        nd = P.shape[1]
        Aa, Sa, Fa, Va = (np.full((len(pix), nd), np.nan, np.float32) for _ in range(4))
        lin = []
        for k, (p_, idx) in enumerate(pix.items()):
            n_ok = np.isfinite(P[idx]).sum(0)
            with np.errstate(all='ignore'):
                Aa[k] = np.where(n_ok >= 3, np.nanmean(P[idx], 0), np.nan)
                Fa[k], Va[k] = np.nanmean(F2w[idx], 0), np.nanmean(V2[idx], 0)
            Sa[k] = S[idx[0]]
            lin.append(inv.iloc[idx[0]][['regiao', 'clima', 'lat', 'lon']].to_dict() | {'pid': p_, 'postos': len(idx)})
        print(f'   P2-área: {len(pix)} pixels com ≥ 3 postos', flush=True)
        per_a = {'1961–2025': ano <= 2025, '2026': ano == 2026}
        if so_mensal:
            mensal_depois('P2A', pd.DataFrame(lin), Aa, {'atual (BR-DWGD)': Sa, 'só F2w': Fa, 'SAB_V2 (F2w + X7reg)': Va},
                          per_a, mes_idx, '07/12, 09h03')
        else:
            avaliar_chuva('P2A', pd.DataFrame(lin), Aa, {'atual (BR-DWGD)': Sa, 'só F2w': Fa, 'SAB_V2 (F2w + X7reg)': Va},
                          per_a, mes_idx, 'média dos postos da ANA no mesmo pixel (≥ 3 no dia) × o pixel (regra 3 da emenda 2)')
        del Aa, Sa, Fa, Va
    conf = ~esc
    periodos = {'1961–1980': ano <= 1980, '1981–2000': (ano >= 1981) & (ano <= 2000), '2001–2025': (ano >= 2001) & (ano <= 2025),
                '2026': ano == 2026, '1961–2025': ano <= 2025}
    Pc, Sc, Fc, Vc = P[conf], S[conf], F2w[conf], V2[conf]
    del P, S, F2w, V2
    if so_mensal:
        return mensal_depois('P2', inv[conf].reset_index(drop=True), Pc,
                             {'atual (BR-DWGD)': Sc, 'só F2w': Fc, 'SAB_V2 (F2w + X7reg)': Vc}, periodos, mes_idx, '07/12, 09h03')
    return avaliar_chuva('P2', inv[conf].reset_index(drop=True), Pc,
                         {'atual (BR-DWGD)': Sc, 'só F2w': Fc, 'SAB_V2 (F2w + X7reg)': Vc},
                         periodos, mes_idx, f'pluviômetros da ANA 1961–2026, base BR-DWGD no histórico e o SAB_V1 de 2026 (deslocamento {lag}; em 2026, {lag26})')


def r_linhas(E, X, minimo=365):
    ok = np.isfinite(E) & np.isfinite(X)
    n = ok.sum(1)
    em = np.where(ok, E, 0).sum(1) / np.maximum(n, 1)
    xm = np.where(ok, X, 0).sum(1) / np.maximum(n, 1)
    de, dx = np.where(ok, E - em[:, None], 0), np.where(ok, X - xm[:, None], 0)
    r = (de * dx).sum(1) / np.sqrt((de ** 2).sum(1) * (dx ** 2).sum(1) + 1e-12)
    return np.where(n >= minimo, r, np.nan)


# ================================================================ resumo final (emenda 1: matriz variável × período)
PERIODOS_RESUMO = ['1961–1980', '1981–2000', '2001–2025', '2026', 'previsão']
CELULAS = [  # (variável, período da matriz, arquivo, teste, período no arquivo ou None, métrica principal, verdade)
    ('precipitação', '1961–1980', 'P2', 'P2', '1961–1980', '|viés| %', 'ANA'),
    ('precipitação', '1981–2000', 'P2', 'P2', '1981–2000', '|viés| %', 'ANA'),
    ('precipitação', '2001–2025', 'P2', 'P2', '2001–2025', '|viés| %', 'ANA'),
    ('precipitação', '2001–2025', 'P1', 'P1', '2013–2025', '|viés| %', 'automáticas'),
    ('precipitação', '2026', 'P2', 'P2', '2026', '|viés| %', 'ANA'),
    ('precipitação', '2026', 'P1', 'P1', '2026', '|viés| %', 'automáticas'),
    ('precipitação (cauda)', '1961–1980', 'P2', 'P2', '1961–1980', 'erro do p99 %', 'ANA'),
    ('precipitação (cauda)', '1981–2000', 'P2', 'P2', '1981–2000', 'erro do p99 %', 'ANA'),
    ('precipitação (cauda)', '2001–2025', 'P2', 'P2', '2001–2025', 'erro do p99 %', 'ANA'),
    ('precipitação (cauda)', '2001–2025', 'P1', 'P1', '2013–2025', 'erro do p99 %', 'automáticas'),
    ('precipitação (cauda, área)', '2001–2025', 'P2A', 'P2A', '1961–2025', 'erro do p99 %', 'média dos postos no pixel 1961–2025'),
    ('precipitação (cauda, área)', '2026', 'P2A', 'P2A', '2026', 'erro do p99 %', 'média dos postos no pixel'),
    ('precipitação (cauda)', '2026', 'P1', 'P1', '2026', 'erro do p99 %', 'automáticas'),
    ('escoamento total', '1961–1980', 'LOCAL', 'B2', None, 'KGE', 'vazão 1961–1979'),
    ('escoamento total', '1981–2000', 'HIST', 'B3', '1981–2000', 'KGE', 'bacias novas'),
    ('escoamento total', '2001–2025', 'HIST', 'B3', '2001–2018', 'KGE', 'bacias novas'),
    ('escoamento total', '2001–2025', 'LOCAL', 'B1', None, 'KGE', 'ANA 2019–2025'),
    ('escoamento total', '2026', 'HIST', 'B4', '2026', '|viés| %', '240 bacias'),
    ('evapotranspiração real', '1961–1980', 'HIST', 'T2', '1961–1979', '|viés| %', 'balanço 1961–1979'),
    ('evapotranspiração real', '1981–2000', 'HIST', 'T3', '1981–2000', '|viés| %', 'bacias novas'),
    ('evapotranspiração real', '2001–2025', 'HIST', 'T3', '2001–2018', '|viés| %', 'bacias novas'),
    ('evapotranspiração real', '2001–2025', 'LOCAL', 'T1', None, '|viés| %', 'balanço 2020–2025'),
    ('umidade do solo 0–5 cm', '2001–2025', 'HIST', 'U2', '2015–2023', '|viés| (unidade)', 'SMAP 2015–2023'),
    ('umidade do solo 0–5 cm', '2026', 'LOCAL', 'U1', None, '|viés| (unidade)', 'SMAP 2026')]
SEM_VERDADE = {('evapotranspiração real', '2026'): 'sem verdade até set/2027',
               ('evapotranspiração real', 'previsão'): 'sem verdade',
               ('umidade do solo 0–5 cm', '1961–1980'): 'U3 (GLDAS) a fazer',
               ('umidade do solo 0–5 cm', '1981–2000'): 'U3 (GLDAS) a fazer'}


def esc(x):
    return x.replace('|viés|', '\\|viés\\|')


def celula(arq, teste, per, met):
    caminho = os.path.join(SAIDA, f'{arq}_quadro.csv')
    if not os.path.exists(caminho):
        return None, None
    q = pd.read_csv(caminho)
    q = q[q.teste == teste]
    if per is not None and 'periodo' in q:
        q = q[q.periodo.astype(str) == per]
    br = q[(q.estrato == 'Brasil') & (q.metrica == met)]
    if not len(br):
        return None, None
    r = br.iloc[0]
    nd = 3 if 'unidade' in met else (2 if met == 'KGE' else 1)
    txt = f'{f(r.atual, nd)} → {f(r.v2, nd)} ({r.mudanca:+.{nd}f}; {r.situacao})'
    return txt, recomendar(q, met)


def resumo():
    L = [f'# Resumo do teste de aprovação do SAB_V2 (D37) ({agora()}, Brasília)', '',
         'Protocolo: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (regras e emenda 1 fixadas antes de rodar). "Atual" = '
         'SAB_V1 como é entregue hoje; "SAB_V2" = com o pacote de correções. Em cada célula: atual → SAB_V2 (diferença; '
         'situação no Brasil pelo quadro do D35), mediana por estação, posto, bacia ou ponto, sempre fora da amostra de '
         'ajuste. Só leitura: nada foi gravado no Earth Engine. Todas as métricas (viés na unidade e %, MAE, RMSE, ubRMSE, '
         'r, r², KGE, NSE, detecção, alarme falso, erro do p99), por região e clima: `pesquisa/resultados_d37/`.', '',
         '## Matriz: métrica principal de cada variável, do histórico até a previsão', '',
         '| Variável | Métrica | ' + ' | '.join(PERIODOS_RESUMO) + ' |', '|---|---|' + '---|' * len(PERIODOS_RESUMO)]
    recs, faltam = [], set()
    variaveis = list(dict.fromkeys(c[0] for c in CELULAS))
    for var in variaveis:
        cs = [c for c in CELULAS if c[0] == var]
        met = cs[0][5]
        linha = []
        for per in PERIODOS_RESUMO:
            partes = []
            for _, p, arq, teste, pa, m, verdade in [c for c in cs if c[1] == per]:
                txt, rec = celula(arq, teste, pa, m)
                if txt is None:
                    partes.append(f'⏳ {teste} ({verdade})')
                    faltam.add(teste)
                else:
                    partes.append(f'{teste} {verdade}{" [" + m + "]" if m != met else ""}: {txt}')
                    recs.append((var, per, teste, verdade, rec))
            if not partes:
                partes = [SEM_VERDADE.get((var, per), 'coleta da previsão a fazer (F1–F3)' if per == 'previsão' else '—')]
            linha.append('<br>'.join(partes))
        L.append(esc(f'| {var} | {met} | ') + esc(' | '.join(linha)) + ' |')
    L += ['', '## Recomendação por teste e período (regra fixada; o responsável decide)', '',
          '| Variável | Período | Teste | Verdade | Recomendação |', '|---|---|---|---|---|']
    L += [esc(f'| {v} | {p} | {t} | {ver} | {r} |') for v, p, t, ver, r in recs]
    L += ['', '## Leitura pela regra da emenda 1 (item 6)', '',
          'Uma correção é "pronta" no SAB_V2 só se for "pronta" (ou "com aviso") em **todos** os períodos que têm verdade; '
          'onde há veto, ela fica sem efeito naquele estrato e período e o motivo fica escrito.', '',
          '- **Demais variáveis** (temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, '
          'radiação solar, velocidade do vento a 2 m, evapotranspiração de referência): sem mudança no SAB_V2 até o D10; '
          'como estão hoje, por período: seção O1 de `pesquisa/resultados_d37/LOCAL.md`.',
          '- **Previsão (F1–F3):** precisa da coleta diária da previsão nos pontos de verdade (≥ 30 emissões).',
          '- **Não coberto** (depende da grade montada): integridade (K17, K19, K26), degraus nas divisas e no tempo '
          '(D26, D28), D10 e as passagens 2025 → 2026 → previsão (`registro/FALTA_SAB_V2.md`).']
    if faltam:
        L += ['', f'Ainda rodando na fila: {", ".join(sorted(faltam))}. Este resumo se refaz sozinho quando terminarem.']
    txt = '\n'.join(L) + '\n'
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, 'RESUMO_SAB_V2.md'), 'w', encoding='utf-8').write(txt)
    open(os.path.join(RAIZ, 'registro', 'RESUMO_SAB_V2.md'), 'w', encoding='utf-8').write(txt)
    print(txt, flush=True)
    return 0


# ================================================================ teste sintético
def sintetico():
    rng = np.random.default_rng(1)
    # 1. métricas por somas = métricas dos pares (contra a função da cascata, já testada)
    import metricas as MC
    o = rng.gamma(0.6, 8, 3000)
    s = 1.2 * o + rng.normal(0, 2, 3000)
    a = metricas_pares(o, s)
    b = MC.metricas(o, s)
    for k in ('vies_pct', 'mae', 'rmse', 'ubrmse', 'r', 'beta', 'gama', 'kge', 'nse'):
        assert abs(a[k] - b[k]) < 1e-6 * max(1, abs(b[k])), (k, a[k], b[k])
    assert abs(a.vies - (s.mean() - o.mean())) < 1e-9 and abs(a.r2 - b['r'] ** 2) < 1e-9
    # 2. somas de várias linhas juntas = métricas do conjunto; NaN fica de fora
    E = rng.gamma(0.5, 10, (6, 400))
    Xs = E * 0.9 + rng.normal(0, 1, E.shape)
    E[0, :50] = np.nan
    S = somas(E, Xs)
    ok = np.isfinite(E)
    c = MC.metricas(E[ok], Xs[ok])
    t = metricas_de_somas(S.sum()).iloc[0]
    assert abs(t.rmse - c['rmse']) < 1e-9 and abs(t.kge - c['kge']) < 1e-9 and int(t.n) == ok.sum()
    # 3. total mensal só nos meses completos
    mi = np.repeat([0, 1], [3, 4])
    M = np.array([[1, 2, 3, 1, 1, np.nan, 1.0]])
    assert np.allclose(mensal_matriz(M, mi)[0, 0], 6) and np.isnan(mensal_matriz(M, mi)[0, 1])
    # 3a. emenda 12: BH ≤ Holm e igual ao exemplo clássico
    pb = bh(np.array([0.01, 0.04, 0.03, 0.2]))
    assert np.allclose(pb, [0.04, 0.0533333, 0.0533333, 0.2]) and (pb <= holm(np.array([0.01, 0.04, 0.03, 0.2])) + 1e-12).all(), pb
    # 3b. emenda 11: mês de 30 dias com 27 pareados (90%) e falhas curtas vale na principal, não na 100%; com falha de 5
    # dias seguidos não vale; ≥ 80% aceita 24 dias; total somado só nos dias pareados
    mi3 = np.repeat([0, 1, 2], 30)
    Ee = np.ones((1, 90), np.float32)
    Xx = np.full((1, 90), 2.0, np.float32)
    Ee[0, [3, 10, 20]] = np.nan                              # mês 0: 27 dias, falhas de 1 dia
    Ee[0, 35:40] = np.nan                                    # mês 1: 25 dias, falha de 5 seguidos
    Xx[0, [61, 63, 65, 67, 69, 71]] = np.nan                 # mês 2: 24 dias (80%), falhas de 1 dia
    mp = mensal_pares(Ee, Xx, mi3)
    assert np.allclose(mp['mensal'][0][0], [27, np.nan, np.nan], equal_nan=True), mp['mensal']
    assert np.allclose(mp['mensal'][1][0, 0], 54)
    assert np.isnan(mp['mensal (100%)'][0][0]).all()
    assert np.allclose(mp['mensal (≥ 80%)'][0][0], [27, np.nan, 24], equal_nan=True), mp['mensal (≥ 80%)']
    # 4. quadro: versão mais perto da verdade = melhora; mais longe e com IC inteiro do lado ruim = veto
    n = 60
    info = pd.DataFrame({'regiao': np.repeat(REG, 12), 'clima': 'úmido'})
    A = pd.DataFrame({'abs_vies_pct': rng.uniform(10, 20, n), 'kge': rng.uniform(0.3, 0.5, n)}).join(info)
    Bm = A.assign(abs_vies_pct=A.abs_vies_pct - 5, kge=A.kge + 0.1)
    q = quadro(A, Bm, ['abs_vies_pct', 'kge'])
    assert (q[q.estrato == 'Brasil'].situacao == 'melhora').all(), q
    assert recomendar(q, '|viés| %') == 'pronta'
    Bp = A.assign(abs_vies_pct=A.abs_vies_pct + 8)
    qp = quadro(A, Bp, ['abs_vies_pct'])
    assert (qp.situacao.isin(['veto'])).all() and recomendar(qp, '|viés| %').startswith('não aprovada')
    Bs = Bm.copy()
    Bs.loc[Bs.regiao == 'Sul', 'abs_vies_pct'] += 20
    assert 'Sul' in recomendar(quadro(A, Bs, ['abs_vies_pct']), '|viés| %')
    # 5. composição F2w → X7reg: conserva o total do mês da base e só mexe na cauda
    import d35_tratamentos as TR  # noqa: F401  (as funções de quantis usadas pelo x7reg)
    dias = pd.date_range('2000-01-01', '2003-12-31')
    regs = np.repeat(REG, 8)
    Eh = rng.gamma(0.4, 12, (40, len(dias))).astype(np.float32)
    Eh[rng.random(Eh.shape) < 0.4] = 0
    Bb = (Eh * rng.uniform(0.6, 0.9, Eh.shape)).astype(np.float32)
    est_d = np.array([ESTACAO_DO_MES[k] for k in dias.month])
    mi = ((dias.year - 2000) * 12 + dias.month - 1).to_numpy()
    esc = np.tile([True, False], 20)
    V = x7reg(Eh, Bb, regs, est_d, mi, esc, np.asarray(dias.year <= 2001))
    assert np.allclose(mensal_matriz(V, mi), mensal_matriz(Bb, mi), rtol=1e-4, atol=1e-3)
    p99b = np.nanmedian(erro_p99(Eh[~esc], Bb[~esc], 20))
    p99v = np.nanmedian(erro_p99(Eh[~esc], V[~esc], 20))
    assert p99v < p99b, (p99b, p99v)
    import d21_fusao as F21
    from scipy.sparse import csr_matrix
    Pq = rng.gamma(0.5, 8, (6, 50)); Pq[rng.random(Pq.shape) < 0.1] = np.nan
    Gq = (Pq * 0.8 + 0.5).astype(np.float32)
    Wq = csr_matrix(np.ones((6, 6)) - np.eye(6)); Bq = Wq.copy()
    assert np.allclose(fundir_f2(Pq, Gq, Wq, Bq), F21.fundir(Pq, Gq, Wq, Bq)[1], equal_nan=True)
    # 6. emenda 4: Holm, ETS, Rx1day/R95p, controle de qualidade e bootstrap por blocos
    assert np.allclose(holm([0.01, 0.04, 0.03]), [0.03, 0.06, 0.06])
    Ep = rng.gamma(0.4, 12, (3, 2000)); Ep[Ep < 2] = 0
    perf = metricas_de_somas(somas(Ep, Ep)).iloc[0]
    assert abs(perf.ets - 1) < 1e-9 and abs(perf.ets10 - 1) < 1e-9
    aleat = metricas_de_somas(somas(Ep, rng.permutation(Ep.T).T).sum()).iloc[0]
    assert abs(aleat.ets) < 0.05, aleat.ets
    anos_s = np.repeat(np.arange(5), 400)
    rx, r95 = extremos_etccdi(Ep, 1.1 * Ep, anos_s, min_dias=300)
    assert np.allclose(rx, 10, atol=1e-6) and np.allclose(r95, 10, atol=1e-6), (rx, r95)
    Eq = np.ones((1, 40), np.float32); Eq[0, :12] = 5.0; Eq[0, 20] = 600; Eq[0, 13::2] = 0
    Eq, txt = qc_precipitacao(Eq)
    assert np.isnan(Eq[0, :12]).all() and np.isnan(Eq[0, 20]) and np.isfinite(Eq[0, 12]), (Eq, txt)
    nb, por = 20, 10                      # 20 blocos, 10 unidades iguais em cada: os blocos alargam o IC
    base = np.repeat(rng.normal(10, 3, nb), por)
    mud_b = np.repeat(rng.normal(-0.5, 2, nb), por)
    U = pd.DataFrame({'lat': np.repeat(np.arange(nb) * 2.5 - 30, por), 'lon': -50.0})
    _, lo_b, hi_b, _, _, nbl = ic_dif_medianas(base, base + mud_b, blocos=blocos_de(U))
    _, lo_u, hi_u, _, _, _ = ic_dif_medianas(base, base + mud_b)
    assert nbl == nb and (hi_b - lo_b) > 1.5 * (hi_u - lo_u), (hi_b - lo_b, hi_u - lo_u)
    print(f'D37 sintético: ok (erro do p99 {p99b:.1f}% → {p99v:.1f}% com o X7reg; total do mês conservado; Holm, ETS, '
          f'Rx1day/R95p, controle de qualidade; IC por blocos {hi_b - lo_b:.2f} × por unidade {hi_u - lo_u:.2f})', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D37_SINTETICO') == '1':
        sys.exit(0)
    modo = sys.argv[1] if len(sys.argv) > 1 else 'local'
    r = {'local': parte_local, 'hist': parte_hist, 'P1': parte_p1, 'P1m': lambda: parte_p1(True), 'P2': parte_p2,
         'P2m': lambda: parte_p2(True),
         'resumo': resumo}[modo]()
    if modo not in ('resumo', 'P1m', 'P2m'):
        resumo()
    sys.exit(r or 0)
