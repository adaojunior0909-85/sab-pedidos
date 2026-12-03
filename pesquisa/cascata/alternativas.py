# D35, emenda 3 (fase A): modelos alternativos de correção nos estratos que pioram, comparados nos PONTOS de estação.
# Lê a E0 do SAB_SIM (sem correção) nos pontos (cache da cascata; só leitura, NADA é exportado no Earth Engine) e as
# verdades de chão (INMET convencionais e automáticas, ANA no Sul). Para cada variável (precipitação, radiação solar,
# velocidade do vento a 2 m) e fonte, compara a lista FIXA de candidatos da emenda 3 (F0, FR, FK, FRK, FS, QM, LOCI, RK)
# com validação cruzada espacial ANINHADA por blocos de 5°: o bloco de fora testa; dentro do treino, deixando um bloco
# de fora, escolhe-se por estrato (região; clima) o candidato de menor mediana do |viés| por estação. Holm na família de
# cada variável e fonte. Resultado é PROPOSTA para a fase B (não muda a cascata, o SAB_SIM nem o SAB_V1).
#     python pesquisa/cascata/alternativas.py          (ALT_SINTETICO=1: só o teste sintético, sem Earth Engine)
import json
import math
import os
import sys
from collections import Counter

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import estratos as X  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_alternativas')
SEMENTE, NB, MIN_N, BLOCO, MARGEM = 20261201, 1000, 10, 5.0, 3.0
REF = 'FR'
ORDEM = ['FR', 'F0', 'FK', 'FRK', 'FS', 'QM', 'LOCI', 'RK']          # empate fica com o que vem antes (a referência)
CANDS = {'pr': ORDEM, 'rs': [c for c in ORDEM if c != 'LOCI'], 'u2': [c for c in ORDEM if c != 'LOCI']}
SOMA = {'pr': True, 'rs': False, 'u2': False}
NOME = {'pr': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m'}
ETAPA_CASC = {'pr': 'E1', 'rs': 'E2', 'u2': 'E3'}
BANDA = {'pr': 'pr_mm', 'rs': 'rs', 'u2': 'u2'}
ESTS = ['DJF', 'MAM', 'JJA', 'SON']
CLIMA_ORD = {c: i for i, c in enumerate(X.CLIMAS)}


# ---------------------------------------------------------------- preparação (pura)
def preparar(x, soma):
    """x: codigo, data, e, s + atributos. Só meses completos (soma: ≥ 28 dias; média: ≥ 25), peso w (média mensal: 1/n)
    para Σ w·s = soma das médias mensais, como em testes.por_estacao. Devolve (dias, estações)."""
    x = x.dropna(subset=['e', 's']).copy()
    x['mes'] = x.data.dt.month
    n = x.groupby(['codigo', 'mes']).e.transform('size')
    x = x[n >= (28 if soma else 25)].copy()
    x['w'] = 1.0 if soma else 1.0 / x.groupby(['codigo', 'mes']).e.transform('size')
    x['est'] = x.mes.map(X.ESTACAO)
    x['we'], x['ws'] = x.w * x.e, x.w * x.s
    A = x.groupby('codigo').agg(E=('we', 'sum'), S=('ws', 'sum'), meses=('mes', 'nunique'), regiao=('regiao', 'first'),
                                clima=('clima', 'first'), costa=('costa', 'first'), lat=('lat', 'first'),
                                lon=('lon', 'first'), alt=('alt', 'first'))
    for e_ in ESTS:
        h = x[x.est == e_].groupby('codigo')[['we', 'ws']].sum()
        A[f'E_{e_}'] = h.we.reindex(A.index).fillna(0.0)
        A[f'S_{e_}'] = h.ws.reindex(A.index).fillna(0.0)
    A['bloco'] = [f'{int(np.floor(a / BLOCO))}:{int(np.floor(o / BLOCO))}' for a, o in zip(A.lat, A.lon)]
    A['regiao'] = A.regiao.where(A.regiao.notna(), None)
    A['clima'] = A.clima.where(A.clima.notna(), None)
    return x.reset_index(drop=True), A


def _razao(E, S):
    return float(E / S) if S > 0 and E >= 0 else 1.0


# ---------------------------------------------------------------- candidatos: ajustar no treino, aplicar no teste
class Modelos:
    """Ajusta todos os candidatos com as estações 'tr' (índices de A) e devolve Σ w·s corrigido por estação de 'te'."""

    def __init__(self, var, x, A, tr):
        self.var, self.x, self.A = var, x, A
        self.tr = A.loc[tr]
        T = self.tr
        self.fB = _razao(T.E.sum(), T.S.sum())
        self.fR = {r: _razao(h.E.sum(), h.S.sum()) for r, h in T.groupby('regiao')}
        self.fK = {k: _razao(h.E.sum(), h.S.sum()) for k, h in T.groupby('clima')}
        self.fRK = {rk: _razao(h.E.sum(), h.S.sum()) for rk, h in T.groupby(['regiao', 'clima']) if len(h) >= MIN_N}
        self.fRS = {}
        for r, h in T.groupby('regiao'):
            for e_ in ESTS:
                n = int((h[f'S_{e_}'] > 0).sum())
                f_ = _razao(h[f'E_{e_}'].sum(), h[f'S_{e_}'].sum())
                w = n / (n + MIN_N)
                self.fRS[(r, e_)] = w * f_ + (1 - w) * self.fR.get(r, self.fB)
        self._dias = None
        self._qm, self._loci = {}, {}
        self._rk = None

    # --- dias do treino por região (QM e LOCI)
    def _dias_regiao(self, r):
        if self._dias is None:
            xt = self.x[self.x.codigo.isin(self.tr.index)]
            self._dias = {k: (h.e.to_numpy(), h.s.to_numpy()) for k, h in xt.groupby(xt.codigo.map(self.A.regiao))}
            self._dias['__BR__'] = (xt.e.to_numpy(), xt.s.to_numpy())
        n_r = int((self.tr.regiao == r).sum())
        return self._dias[r] if (r in self._dias and n_r >= MIN_N) else self._dias['__BR__']

    def _ajuste_qm(self, r):
        if r not in self._qm:
            e, s = self._dias_regiao(r)
            q = np.linspace(0.01, 0.99, 99)
            if self.var == 'pr':
                p0 = float(np.mean(e < 0.1))
                s_thr = float(np.quantile(s, p0)) if 0 < p0 < 1 else 0.0
                ew, sw = e[e >= 0.1], s[s > s_thr]
                if len(ew) < 50 or len(sw) < 50:
                    self._qm[r] = None
                else:
                    self._qm[r] = (s_thr, np.quantile(sw, q), np.quantile(ew, q))
            else:
                self._qm[r] = (None, np.quantile(s, q), np.quantile(e, q))
        return self._qm[r]

    def _aplicar_qm(self, r, s):
        a = self._ajuste_qm(r)
        if a is None:
            return s * self.fR.get(r, self.fB)
        s_thr, qs, qe = a
        out = np.interp(s, qs, qe)
        topo = s > qs[-1]
        out[topo] = s[topo] * (qe[-1] / qs[-1] if qs[-1] > 0 else 1.0)
        if s_thr is not None:
            out = np.where(s > s_thr, np.maximum(out, 0.1), 0.0)
        return np.maximum(out, 0.0)

    def _aplicar_loci(self, r, s):
        if r not in self._loci:
            e, s_ = self._dias_regiao(r)
            f_wet = float(np.mean(e >= 1))
            s_thr = float(np.quantile(s_, 1 - f_wet)) if 0 < f_wet < 1 else 0.0
            me, ms = e[e >= 1], s_[s_ > s_thr]
            g = (me.mean() - 1) / (ms.mean() - s_thr) if len(me) and len(ms) and ms.mean() > s_thr else np.nan
            self._loci[r] = (s_thr, g) if np.isfinite(g) and g > 0 else None
        a = self._loci[r]
        if a is None:
            return s * self.fR.get(r, self.fB)
        s_thr, g = a
        return np.where(s > s_thr, g * (s - s_thr) + 1.0, 0.0)

    def _feat(self, h, alt_med):
        return np.c_[np.ones(len(h)), h.lat.to_numpy(float), h.lon.to_numpy(float),
                     h.alt.fillna(alt_med).to_numpy(float), (h.costa == 'litoral').to_numpy(float),
                     h.clima.map(CLIMA_ORD).fillna(2).to_numpy(float)]

    def _fator_rk(self, te):
        if self._rk is None:
            T = self.tr[(self.tr.E > 0) & (self.tr.S > 0)]
            alt_med = float(T.alt.median()) if T.alt.notna().any() else 0.0
            y = np.log(T.E / T.S).to_numpy()
            F = self._feat(T, alt_med)
            b = np.linalg.lstsq(F, y, rcond=None)[0] if len(T) > F.shape[1] + 2 else np.r_[np.log(self.fB), np.zeros(F.shape[1] - 1)]
            self._rk = (b, alt_med, y - F @ b, T.lat.to_numpy(float), T.lon.to_numpy(float))
        b, alt_med, res, la, lo = self._rk
        h = self.A.loc[te]
        pred = self._feat(h, alt_med) @ b
        out = []
        for p_, a_, o_ in zip(pred, h.lat.to_numpy(float), h.lon.to_numpy(float)):
            d = np.hypot((la - a_) * 111.0, (lo - o_) * 111.0 * np.cos(np.radians(a_)))
            v = (d <= 500) & (d > 0)
            if v.sum() >= 3:
                w = 1 / np.maximum(d[v], 1.0) ** 2
                p_ = p_ + float((w * res[v]).sum() / w.sum())
            out.append(float(np.clip(np.exp(p_), 0.5, 2.0)))
        return pd.Series(out, index=te)

    def prever_dia(self, cand, te):
        """Valor diário corrigido nas linhas de x das estações de 'te' (série com o índice de x)."""
        xt = self.x[self.x.codigo.isin(te)]
        s = xt.s.astype(float)
        reg = xt.codigo.map(self.A.regiao)
        if cand == 'F0':
            return s.copy()
        if cand == 'FR':
            return s * reg.map(lambda r: self.fR.get(r, self.fB)).astype(float)
        if cand == 'FK':
            return s * xt.codigo.map(self.A.clima).map(lambda k: self.fK.get(k, self.fB)).astype(float)
        if cand == 'FRK':
            cl = xt.codigo.map(self.A.clima)
            return s * np.array([self.fRK.get((r, k), self.fR.get(r, self.fB)) for r, k in zip(reg, cl)], float)
        if cand == 'FS':
            return s * np.array([self.fRS.get((r, e_), self.fR.get(r, self.fB)) for r, e_ in zip(reg, xt.est)], float)
        if cand == 'RK':
            return s * xt.codigo.map(self._fator_rk(pd.Index(te))).astype(float)
        if cand in ('QM', 'LOCI'):
            out = pd.Series(0.0, index=xt.index)
            for r, g in xt.groupby(reg.fillna('__BR__')):
                v = g.s.to_numpy(float)
                out.loc[g.index] = self._aplicar_qm(r, v) if cand == 'QM' else self._aplicar_loci(r, v)
            return out
        raise ValueError(cand)

    def prever(self, cand, te, dia=None):
        """Σ w·s corrigido por estação de 'te' (nos meses completos)."""
        d = self.prever_dia(cand, te) if dia is None else dia
        xt = self.x.loc[d.index]
        return (xt.w * d).groupby(xt.codigo).sum().reindex(te).fillna(0.0)


# ---------------------------------------------------------------- medidas
def vies_conj(E, S):
    return float(100 * (S.sum() / E.sum() - 1)) if E.sum() > 0 else np.nan


def vies_est(E, S):
    return (100 * (S / E.where(E > 0) - 1)).abs()


def boot_dif(E, Sa, Sb, n=NB, semente=SEMENTE):
    """Mudança no |viés| do conjunto de a para b (pontos), IC 95% e p unilateral de 'b melhor que a'."""
    E, Sa, Sb = (np.asarray(v, float) for v in (E, Sa, Sb))
    if len(E) < 5 or E.sum() <= 0:
        return np.nan, np.nan, np.nan, np.nan
    f = lambda e, a, b: np.abs(100 * (b / e - 1)) - np.abs(100 * (a / e - 1))  # noqa: E731
    d0 = float(f(E.sum(), Sa.sum(), Sb.sum()))
    rng = np.random.default_rng(semente)
    idx = rng.integers(0, len(E), (n, len(E)))
    d = f(E[idx].sum(1), Sa[idx].sum(1), Sb[idx].sum(1))
    d = d[np.isfinite(d)]
    p = float((1 + (d >= 0).sum()) / (len(d) + 1))
    lo, hi = np.percentile(d, [2.5, 97.5])
    return d0, float(lo), float(hi), p


def boot_med(E, Sa, Sb, n=NB, semente=SEMENTE):
    """Mudança na mediana do |viés| por estação de a para b (pontos), IC 95% e p unilateral de 'b melhor que a'."""
    E, Sa, Sb = (np.asarray(v, float) for v in (E, Sa, Sb))
    ok = E > 0
    va, vb = np.abs(100 * (Sa[ok] / E[ok] - 1)), np.abs(100 * (Sb[ok] / E[ok] - 1))
    if len(va) < 5:
        return np.nan, np.nan, np.nan, np.nan
    d0 = float(np.median(vb) - np.median(va))
    rng = np.random.default_rng(semente)
    idx = rng.integers(0, len(va), (n, len(va)))
    d = np.median(vb[idx], 1) - np.median(va[idx], 1)
    sd = float(d.std(ddof=1))
    # p unilateral pela aproximação normal do bootstrap: com 1.000 sorteios o p por contagem não passa de 1/1001, e o
    # Holm de uma família de ~70 testes nunca chegaria a 0,05 (achado no teste sintético, antes de qualquer dado real)
    p = float(0.5 * (1 + math.erf(d0 / sd / math.sqrt(2)))) if sd > 0 else (0.0 if d0 < 0 else 1.0)
    lo, hi = np.percentile(d, [2.5, 97.5])
    return d0, float(lo), float(hi), p


def holm(ps):
    ps = np.asarray(ps, float)
    out = np.full(len(ps), np.nan)
    ok = np.where(np.isfinite(ps))[0]
    m = len(ok)
    run = 0.0
    for k, i in enumerate(ok[np.argsort(ps[ok])]):
        run = max(run, min(1.0, (m - k) * ps[i]))
        out[i] = run
    return out


# ---------------------------------------------------------------- validação aninhada
def escolher(A, preds, cands, tr_idx, tipo):
    """Por estrato do tipo (regiao/clima), o candidato de menor mediana do |viés| por estação entre as estações do
    treino (previsões de dentro). Estrato com menos de MIN_N estações no treino: a referência."""
    T = A.loc[tr_idx]
    esc = {}
    for v, h in T.groupby(tipo):
        if len(h) < MIN_N:
            esc[v] = REF
            continue
        melhor, val = REF, np.inf
        for c in cands:
            m = float(np.nanmedian(vies_est(h.E, preds[c].reindex(h.index)))) if len(h) else np.nan
            if np.isfinite(m) and m < val - 1e-9:
                melhor, val = c, m
        esc[v] = melhor
    return esc


def validar(var, x, A, log=print):
    """Previsões fora da amostra de cada candidato e das escolhas aninhadas SEL_R e SEL_K; escolhas por bloco."""
    cands = CANDS[var]
    blocos = sorted(A.bloco.unique())
    OUT = {c: pd.Series(np.nan, index=A.index) for c in cands + ['SEL_R', 'SEL_K']}
    DIA = {c: pd.Series(np.nan, index=x.index) for c in cands} if var == 'pr' else None
    ESC = {'regiao': [], 'clima': []}
    for nb, b in enumerate(blocos):
        te = A.index[A.bloco == b]
        tr = A.index[A.bloco != b]
        if len(tr) < MIN_N:
            continue
        dentro = {c: pd.Series(np.nan, index=tr) for c in cands}
        for c_ in sorted(A.loc[tr].bloco.unique()):
            te2 = tr[A.loc[tr].bloco == c_]
            tr2 = tr[A.loc[tr].bloco != c_]
            M2 = Modelos(var, x, A, tr2)
            for c in cands:
                dentro[c].loc[te2] = M2.prever(c, te2).to_numpy()
        M = Modelos(var, x, A, tr)
        for c in cands:
            d = M.prever_dia(c, te)
            OUT[c].loc[te] = M.prever(c, te, d).to_numpy()
            if DIA is not None:
                DIA[c].loc[d.index] = d.to_numpy()
        for tipo, sel in (('regiao', 'SEL_R'), ('clima', 'SEL_K')):
            esc = escolher(A, dentro, cands, tr, tipo)
            ESC[tipo].append(esc)
            OUT[sel].loc[te] = [OUT[esc.get(v, REF)].loc[i] for i, v in zip(te, A.loc[te, tipo])]
        if (nb + 1) % 10 == 0:
            log(f'      {var}: bloco {nb + 1}/{len(blocos)}')
    moda = {tipo: {v: Counter(e[v] for e in L if v in e).most_common(1)[0][0]
                   for v in {k for e in L for k in e}} for tipo, L in ESC.items()}
    return pd.DataFrame(OUT), moda, (pd.DataFrame(DIA) if DIA is not None else None)


def intensidade(fonte, x, A, D):
    """Só relatado (emenda 3): na precipitação, erro na frequência de dias ≥ 1 mm (pontos percentuais) e viés nos dias
    com ≥ 30 mm na estação (%), fora da amostra, por candidato."""
    L = []
    reg = x.codigo.map(A.regiao)
    for valor, idx in [('Brasil', x.index)] + [(r, h.index) for r, h in x.groupby(reg)]:
        xx, dd = x.loc[idx], D.loc[idx]
        ok = dd.notna().all(1)
        xx, dd = xx[ok], dd[ok]
        forte = xx.e >= 30
        for c in dd.columns:
            L.append({'fonte': fonte, 'valor': str(valor), 'cand': c,
                      'freq ≥ 1 mm (pp)': float(100 * ((dd[c] >= 1).mean() - (xx.e >= 1).mean())),
                      'viés dias ≥ 30 mm (%)': vies_conj(xx.e[forte], dd[c][forte]) if forte.sum() >= 30 else np.nan})
    return pd.DataFrame(L)


def tabela(var, fonte, A, P, moda, casc=None):
    """Uma linha por estrato que decide (Brasil, regiões, climas): |viés| do conjunto e mediana do |viés| por estação de
    cada candidato, e a regra da emenda 3. Melhora = mediana do |viés| por estação (o fator por estrato já zera o viés do
    conjunto no treino; o que um modelo alternativo pode ganhar é dentro do estrato). Veto = |viés| do conjunto."""
    cands = CANDS[var]
    L, fam = [], []
    grupos = [('Brasil', 'Brasil', A.index)] + [(t, v, h.index) for t in ('regiao', 'clima') for v, h in A.groupby(t)]
    for tipo, valor, idx in grupos:
        h = A.loc[idx]
        ok = P.loc[idx].notna().all(1)
        h, PP = h[ok], P.loc[idx][ok]
        lin = {'var': var, 'fonte': fonte, 'estrato': tipo, 'valor': str(valor), 'n': int(len(h))}
        for c in cands + ['SEL_R', 'SEL_K']:
            lin[f'|vies| {c}'] = abs(vies_conj(h.E, PP[c]))
            lin[f'med {c}'] = float(np.nanmedian(vies_est(h.E, PP[c]))) if len(h) else np.nan
        if casc is not None:
            cc = casc.reindex(h.index)
            ok_ = cc.notna()
            lin['|vies| CASC'] = abs(vies_conj(h.E[ok_], cc[ok_])) if ok_.any() else np.nan
            lin['med CASC'] = float(np.nanmedian(vies_est(h.E[ok_], cc[ok_]))) if ok_.any() else np.nan
        sel = 'SEL_K' if tipo == 'clima' else 'SEL_R'
        esc = moda.get(tipo, {}).get(valor, REF) if tipo != 'Brasil' else '—'
        lin['escolhido'] = esc
        lin['SEL'] = sel
        for nome, ref in (('FR', REF), ('F0', 'F0')):
            d, lo, hi, _ = boot_med(h.E, PP[ref], PP[sel])
            lin.update({f'med SEL−{nome}': d, f'med SEL−{nome} lo': lo, f'med SEL−{nome} hi': hi})
            d, lo, hi, _ = boot_dif(h.E, PP[ref], PP[sel])
            lin.update({f'conj SEL−{nome}': d, f'conj SEL−{nome} lo': lo, f'conj SEL−{nome} hi': hi})
        if tipo != 'Brasil' and len(h) >= MIN_N:
            for c in cands:
                if c != REF:
                    fam.append((len(L), c, boot_med(h.E, PP[REF], PP[c])[3]))
        L.append(lin)
    T = pd.DataFrame(L)
    ph = holm([p for _, _, p in fam])
    for c in cands:
        if c != REF:
            T[f'p Holm {c}'] = np.nan
    for (i, c, _), p in zip(fam, ph):
        T.loc[i, f'p Holm {c}'] = p
    T['proposta'], T['por quê'] = zip(*[regra(r) for _, r in T.iterrows()])
    return T


def regra(r):
    """Itens 1 a 3 da emenda 3 (o 4, da ANA, é aplicado em rodar())."""
    if r.estrato == 'Brasil':
        return '—', 'Brasil: só informação'
    esc, m = r.escolhido, []
    if r.n < MIN_N:
        m.append(f'menos de {MIN_N} estações')
    if esc == REF:
        m.append('a escolha aninhada ficou com o FR')
    else:
        if not (r['med SEL−FR hi'] < 0):
            m.append('mediana do |viés| por estação não melhora com IC inteiro abaixo de zero')
        if not (r.get(f'p Holm {esc}', np.nan) < 0.05):
            m.append(f'p de Holm do {esc} contra o FR ≥ 0,05')
    if r['conj SEL−FR'] > MARGEM and r['conj SEL−FR lo'] > 0:
        m.append('|viés| do conjunto piora contra o FR (emenda 2)')
    if r['conj SEL−F0'] > MARGEM and r['conj SEL−F0 lo'] > 0:
        m.append('|viés| do conjunto piora contra o F0 (emenda 2)')
    return ('não', '; '.join(m)) if m else (f'sim: {esc}', 'cumpre os itens 1 a 3 da emenda 3')


# ---------------------------------------------------------------- dados reais
def carregar(log=print):
    import testes as TT
    import sim as S
    ee = S._ee()
    import d13_etapaB as B13
    TT.restaurar({'d23', 'd24', 'd32', 'cascata', os.path.relpath(B13.GRANDES, os.path.join(RAIZ, 'grandes')).split('/')[0]},
                 exigidos=('d24/estacoes/2026.csv.gz', 'd32/estacoes.csv', 'd32/ana/*.json'))
    import d23_validacao_diaria as D
    import glob
    pts = TT.pontos()
    pts = pts[~pts.codigo.str.startswith('s:')]
    meses = [(2026, m, 1, [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]) for m in range(1, 13)]
    grupos = {'c': ['pr_mm', 'rs', 'u2'], 'a': ['pr_mm'], 'n': ['pr_mm']}
    u = TT.ultimo_era5()

    def ler(etapa, grupos_):
        ver = TT.versao_asset(ee, f'{S.SIM}/{etapa}')
        log(f'   {etapa}: versão {ver}; dias ERA5 até {u:%d/%m}')
        v = TT.extrair(ee, f'{S.SIM}/{etapa}', os.path.join(TT.CACHE, etapa, ver), pts, grupos_, meses)
        return v[v.data <= u].merge(pts, on='codigo', how='left')

    v = ler('E0', grupos)
    lags = json.load(open(os.path.join(S.SAIDA, 'E0', 'outros.json'))).get('extra', {})
    lag_a = int(lags.get('defasagem auto (dias somados à data da estação)', 0))
    lag_n = int(lags.get('defasagem ana (dias somados à data da estação)', 0))
    _, est = D.estacoes_diario()
    est = est[est.data.dt.year == 2026].assign(codigo='c:' + est.codigo.astype(str))
    P = {}
    for var, (x_, soma) in TT.pares_conv(v[v.codigo.str.startswith('c:')], est).items():
        if var in SOMA:
            P[('conv', var)] = x_
    au = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd24', 'estacoes', '2026.csv.gz'), dtype={'codigo': str}, parse_dates=['data'])
    au = au.assign(codigo='a:' + au.codigo).rename(columns={'chuva': 'e'})[['codigo', 'data', 'e']]
    _, j_, _ = TT.escolher_defasagem(v[v.codigo.str.startswith('a:')], au, lag_a)
    P[('auto', 'pr')] = j_.rename(columns={'pr_mm': 's'})
    L = []
    for arq in glob.glob(os.path.join(RAIZ, 'grandes', 'd32', 'ana', '*.json')):
        L += [('n:' + os.path.basename(arq).split('_')[0], d, x) for d, x in json.load(open(arq)).items()]
    an = pd.DataFrame(L, columns=['codigo', 'data', 'e']).assign(data=lambda d: pd.to_datetime(d.data))
    _, j_, _ = TT.escolher_defasagem(v[v.codigo.str.startswith('n:')], an, lag_n)
    P[('ana', 'pr')] = j_.rename(columns={'pr_mm': 's'})
    for k in list(P):                                  # precipitação sem os meses marcados pelo controle de qualidade
        if k[1] == 'pr':
            x = P[k].dropna(subset=['e', 's'])
            flag = TT.marcar_qualidade(x)
            P[k] = x[[(c, d.month) not in flag for c, d in zip(x.codigo, x.data)]]
            log(f'   {k[0]} precipitação: {len(flag)} estação-meses marcados pelo controle de qualidade (fora)')
    # referência CASC: a etapa que corrige a variável, só se os testes dela já terminaram (asset completo)
    CASC = {}
    for var, etapa in ETAPA_CASC.items():
        if not os.path.exists(os.path.join(S.SAIDA, f'{etapa}.md')):
            log(f'   CASC {var}: {etapa} ainda sem testes; sem referência da cascata')
            continue
        try:
            g_ = {'c': [BANDA[var]]} if var != 'pr' else {'c': ['pr_mm'], 'a': ['pr_mm'], 'n': ['pr_mm']}
            CASC[var] = ler(etapa, g_)[['codigo', 'data', BANDA[var]]].rename(columns={BANDA[var]: 's_casc'})
        except Exception as e:  # noqa: BLE001
            log(f'   CASC {var}: não deu ({str(e)[:120]})')
    return P, CASC, {'último dia ERA5': f'{u:%d/%m/%Y}', 'defasagem auto': lag_a, 'defasagem ana': lag_n}


def casc_por_estacao(x, casc, soma):
    """Σ w·s da etapa da cascata nos mesmos dias e pesos da E0 (referência)."""
    if casc is None:
        return None
    j = x[['codigo', 'data', 'w']].merge(casc, on=['codigo', 'data'], how='left')
    if j.s_casc.isna().mean() > 0.01:
        return None
    return (j.w * j.s_casc).groupby(j.codigo).sum()


# ---------------------------------------------------------------- rodada
def rodar(P, CASC, info, log=print, saida=SAIDA):
    os.makedirs(saida, exist_ok=True)
    TABS, CHO, INT = [], {}, []
    prep = {k: preparar(v, SOMA[k[1]]) for k, v in P.items()}
    for (fonte, var), (x, A) in prep.items():
        if fonte == 'ana':
            continue
        log(f'   {fonte} · {NOME[var]}: {len(A)} estações, {A.bloco.nunique()} blocos de 5°')
        Pp, moda, Dd = validar(var, x, A, log)
        CHO[f'{fonte}:{var}'] = moda
        if Dd is not None:
            INT.append(intensidade(fonte, x, A, Dd))
        TABS.append(tabela(var, fonte, A, Pp, moda, casc=casc_por_estacao(x, CASC.get(var), SOMA[var])))
    if ('ana', 'pr') in prep and any(k[1] == 'pr' and k[0] != 'ana' for k in prep):
        # externa: modelos treinados nas INMET (convencionais + automáticas) aplicados na ANA; escolha pela CV do INMET
        xs = [prep[k][0] for k in prep if k[1] == 'pr' and k[0] != 'ana']
        As = [prep[k][1] for k in prep if k[1] == 'pr' and k[0] != 'ana']
        xa, Aa = prep[('ana', 'pr')]
        xi, Ai = pd.concat(xs, ignore_index=True), pd.concat(As)
        xall, Aall = pd.concat([xi, xa], ignore_index=True), pd.concat([Ai, Aa])
        M = Modelos('pr', xall, Aall, Ai.index)
        Pa, Da = {}, {}
        for c in CANDS['pr']:
            Da[c] = M.prever_dia(c, Aa.index)
            Pa[c] = M.prever(c, Aa.index, Da[c])
        Pa = pd.DataFrame(Pa)
        INT.append(intensidade('ana (treino INMET)', xall.loc[pd.DataFrame(Da).index], Aall, pd.DataFrame(Da)))
        log(f'   ANA (externa): {len(Aa)} estações; escolha por estrato pela CV do INMET junto')
        _, moda_i, _ = validar('pr', xi, Ai, log)
        CHO['inmet:pr (escolha usada na ANA)'] = moda_i
        Pa['SEL_R'] = [Pa.loc[i, moda_i['regiao'].get(r, REF)] for i, r in zip(Aa.index, Aa.regiao)]
        Pa['SEL_K'] = [Pa.loc[i, moda_i['clima'].get(k, REF)] for i, k in zip(Aa.index, Aa.clima)]
        TABS.append(tabela('pr', 'ana (treino INMET)', Aa, Pa, moda_i))
        for T in TABS:                                  # item 4: a ANA (independente) não pode piorar no estrato
            if T['var'].iloc[0] != 'pr' or T['fonte'].iloc[0] not in ('conv', 'auto'):
                continue
            for i, r in T.iterrows():
                if r.estrato == 'Brasil' or r.escolhido in ('—', REF):
                    continue
                ha = Aa[Aa[r.estrato] == r.valor]
                if len(ha) < MIN_N:
                    continue
                d, lo, hi, _ = boot_med(ha.E, Pa.loc[ha.index, REF], Pa.loc[ha.index, r.escolhido])
                T.loc[i, ['ANA n', 'ANA med escolhido−FR', 'ANA lo', 'ANA hi']] = [len(ha), d, lo, hi]
                if lo > 0 and str(r.proposta).startswith('sim'):
                    T.loc[i, 'proposta'] = 'não'
                    T.loc[i, 'por quê'] = 'a ANA (independente) piora a mediana do |viés| por estação'
    TOT = pd.concat(TABS, ignore_index=True)
    TOT.to_csv(os.path.join(saida, 'fase_a.csv'), index=False)
    json.dump({'info': info, 'escolhas': CHO}, open(os.path.join(saida, 'fase_a.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1, default=str)
    INTT = pd.concat(INT, ignore_index=True) if INT else pd.DataFrame()
    if len(INTT):
        INTT.to_csv(os.path.join(saida, 'fase_a_intensidade.csv'), index=False)
    relatorio(TOT, info, saida, INTT)
    return TOT, INTT


def _f(v, d=1):
    return '—' if v is None or (isinstance(v, float) and not np.isfinite(v)) else f'{v:.{d}f}'.replace('.', ',')


def relatorio(T, info, saida, INTT=None):
    sims = T[T.proposta.astype(str).str.startswith('sim')]
    L = ['# D35, emenda 3, fase A: modelos alternativos nos estratos que pioram (só nos pontos de estação)', '',
         'Gerado por `pesquisa/cascata/alternativas.py` com a regra fixada antes na emenda 3 de '
         '`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`. Nada foi exportado no Earth Engine; a cascata, o SAB_SIM e o SAB_V1 '
         'não mudaram. É proposta para a fase B (depois da E5, com novo "pode" do responsável).', '',
         '## Decisão', '',
         (('Propostas pela regra da emenda 3: ' + '; '.join(f'{NOME[r["var"]]} ({r.fonte}) · {r.valor}: '
                                                             f'{r.proposta[5:]} (mediana do |viés| por estação '
                                                             f'{_f(r["med SEL−FR"])} pontos contra o FR)'
                                                             for _, r in sims.iterrows()) + '.')
          if len(sims) else 'Nenhum modelo alternativo cumpre a regra da emenda 3 em nenhum estrato que decide. '
                            'Os estratos ficam com o que o passo 3 decidir (fator encolhido ou sem correção).'), '',
         f'Dados: E0 nos pontos, 2026 até {info.get("último dia ERA5", "?")}; defasagem das automáticas '
         f'{info.get("defasagem auto", "?")} e da ANA {info.get("defasagem ana", "?")} dia(s), as da E0.', '',
         '## Como ler', '',
         '- Cada célula: mediana do |viés| por estação (%) e, entre parênteses, o |viés| do conjunto (%), fora da amostra '
         '(bloco de 5° previsto sem as próprias estações).',
         '- SEL: escolha aninhada por estrato (região: SEL_R; clima: SEL_K). As diferenças são em pontos, com IC 95% '
         '(negativo = melhora). Melhora conta pela mediana por estação; veto pelo conjunto (emenda 2).',
         '- CASC: etapa da cascata, só referência, dentro da amostra no INMET.', '']
    for (var, fonte), h in T.groupby(['var', 'fonte'], sort=False):
        cands = list(CANDS[var])
        tem_casc = 'med CASC' in h and h['med CASC'].notna().any()
        L += [f'## {NOME[var]} · {fonte}', '',
              'Mediana do |viés| por estação (%) fora da amostra; entre parênteses, o |viés| do conjunto.', '',
              '| Estrato | n | ' + ' | '.join(cands) + ' | SEL | ' + ('CASC | ' if tem_casc else '') +
              'Escolhido | SEL − FR, mediana (IC 95%) | SEL − FR, conjunto (IC 95%) | SEL − F0, conjunto (IC 95%) | '
              'Proposta | Por quê |',
              '|---|---|' + '---|' * (len(cands) + 1 + (1 if tem_casc else 0)) + '---|---|---|---|---|---|']
        for _, r in h.iterrows():
            cel = lambda c: f'{_f(r[f"med {c}"])} ({_f(r[f"|vies| {c}"])})'  # noqa: E731
            ana = (f' ANA: {_f(r["ANA med escolhido−FR"])} ({_f(r["ANA lo"])} a {_f(r["ANA hi"])}).'
                   if 'ANA n' in r and pd.notna(r.get('ANA n')) else '')
            L.append(f'| {r.valor} | {r.n} | ' + ' | '.join(cel(c) for c in cands) + f' | {cel(r.SEL)} | '
                     + (f'{cel("CASC")} | ' if tem_casc else '')
                     + f'{r.escolhido} | {_f(r["med SEL−FR"])} ({_f(r["med SEL−FR lo"])} a {_f(r["med SEL−FR hi"])}) | '
                     f'{_f(r["conj SEL−FR"])} ({_f(r["conj SEL−FR lo"])} a {_f(r["conj SEL−FR hi"])}) | '
                     f'{_f(r["conj SEL−F0"])} ({_f(r["conj SEL−F0 lo"])} a {_f(r["conj SEL−F0 hi"])}) | '
                     f'{r.proposta} | {r["por quê"]}.{ana} |')
        L.append('')
    if INTT is not None and len(INTT):
        L += ['## Precipitação: frequência e dias fortes (só relatado, não decide)', '',
              'Erro na frequência de dias ≥ 1 mm (pontos percentuais; SAB corrigido − estação) e viés nos dias em que a '
              'estação teve ≥ 30 mm (%), fora da amostra. Fatores multiplicativos quase não mudam a frequência; o QM e o '
              'LOCI mexem nela.', '']
        for (fonte, valor), h in INTT.groupby(['fonte', 'valor'], sort=False):
            L.append(f'- **{fonte} · {valor}:** ' + '; '.join(
                f'{r.cand} {_f(r["freq ≥ 1 mm (pp)"])} pp e {_f(r["viés dias ≥ 30 mm (%)"])}%' for _, r in h.iterrows()))
        L.append('')
    open(os.path.join(saida, 'FASE_A.md'), 'w', encoding='utf-8').write('\n'.join(L))


# ---------------------------------------------------------------- teste sintético
def sintetico():
    """Estações falsas no Brasil: viés multiplicativo por região, e no Nordeste um viés que depende da intensidade
    (o QM deve ganhar lá). Confere: FR no treino zera o viés do conjunto; QM ganha no Nordeste; a regra roda."""
    rng = np.random.default_rng(1)
    regs = {'Norte': (-3, -60, 1.10), 'Nordeste': (-8, -40, None), 'Centro-Oeste': (-15, -52, 0.90),
            'Sudeste': (-21, -45, 'grad'), 'Sul': (-27, -52, 0.85)}
    L = []
    dias = pd.date_range('2026-01-01', '2026-10-31')
    for ri, (r, (la, lo, f)) in enumerate(regs.items()):
        for k in range(40):
            c = f'c:{ri}_{k}'
            lat, lon = la + rng.uniform(-6, 6), lo + rng.uniform(-6, 6)
            clima = X.CLIMAS[k % 5]
            e = np.where(rng.random(len(dias)) < 0.4, rng.gamma(0.8, 12, len(dias)), 0.0)
            if f == 'grad':                                  # fator muda com a latitude: o RK deve ganhar
                s = e / (1 + 0.06 * (lat - la)) * rng.lognormal(0, 0.3, len(dias))
            elif f is None:
                s = np.where(e > 0, 3 + 0.5 * e, np.where(rng.random(len(dias)) < 0.3, 2.0, 0.0))  # dilui os fortes
            else:
                s = e / f * rng.lognormal(0, 0.3, len(dias))
            L.append(pd.DataFrame({'codigo': c, 'data': dias, 'e': e, 's': s, 'regiao': r, 'clima': clima,
                                   'costa': 'interior', 'lat': lat, 'lon': lon, 'alt': 300.0}))
    x = pd.concat(L, ignore_index=True)
    xx, A = preparar(x, True)
    M = Modelos('pr', xx, A, A.index)
    for r, h in A.groupby('regiao'):
        v = vies_conj(h.E, M.prever('FR', h.index))
        assert abs(v) < 1e-6, (r, v)
    assert abs(holm([0.01, 0.04, 0.03])[0] - 0.03) < 1e-12
    import tempfile
    T, I = rodar({('conv', 'pr'): x}, {}, {'último dia ERA5': '31/10/2026'}, log=lambda *_: None, saida=tempfile.mkdtemp())
    ne = I[(I.valor == 'Nordeste')].set_index('cand')['viés dias ≥ 30 mm (%)'].abs()
    assert ne['QM'] < ne['FR'], ne
    R = T[T.estrato == 'regiao'].set_index('valor')
    assert R.loc['Sudeste', 'escolhido'] in ('RK', 'FK', 'FRK') and R.loc['Sudeste', 'proposta'].startswith('sim'), R.loc['Sudeste']
    for r in ('Norte', 'Centro-Oeste', 'Sul'):                   # fator constante: nada deve ser proposto
        assert R.loc[r, 'proposta'] == 'não', R.loc[r]
    print(I[I.valor == 'Nordeste'].to_string())
    print(T[['estrato', 'valor', 'n', 'med F0', 'med FR', 'med RK', 'escolhido', 'med SEL−FR', 'med SEL−FR hi',
             'conj SEL−FR', 'proposta']].to_string())
    print('sintético ok')


if __name__ == '__main__':
    if os.environ.get('ALT_SINTETICO') == '1':
        sintetico()
    else:
        sintetico()
        P, CASC, info = carregar()
        rodar(P, CASC, info, log=lambda m: print(m, flush=True))
        print('fase A ok: pesquisa/resultados_alternativas/FASE_A.md', flush=True)
