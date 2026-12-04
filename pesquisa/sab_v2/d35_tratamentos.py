# D35, EMENDA 5 (pesquisa/PROTOCOLO_D35_EVIDENCIAS.md): TRATAMENTO INDIVIDUAL DO QUE PIORA, COM ESCOLHA E CONFERÊNCIA
# SEPARADAS. Pedido do responsável (04/12/2026 01h27/01h29): "os pontos onde pioraram vamos tratar de forma individual"
# e "Pode, salve tudo, colocar rodar tudo no GitHub". Só leitura: nada é gravado no Earth Engine.
#   parte M  (sem Earth Engine, segundos): M2r = M2 com recuo para o M0 nas regiões hidrográficas que pioram no V4
#            (2019–2025), conferido em 2026 (D33 parte D).
#   parte FX (dados grandes do D24/D17 nos artefatos do GitHub, ~30 min): F2 / F2o / F2r e extremos QM / QMc / LOCI,
#            escolhidos numa metade das automáticas do INMET e conferidos na outra (extremos: escolha 2000–2012,
#            conferência 2013–2026).
# Saídas em pesquisa/resultados_sab_v2/: TRATAMENTO_M2.md (+ .csv) e TRATAMENTO_F2_EXTREMOS.md (+ .csv).
#     python pesquisa/sab_v2/d35_tratamentos.py M | FX        (TRAT_SINTETICO=1: só os testes sintéticos)
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'cascata'), os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'escoamento')):
    sys.path.insert(0, p)
import d35_sab_v2 as D  # noqa: E402  (ic_dif_medianas, julgar, quadro, veredito, tabela_md, dados_m2)

SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
BRT = timezone(timedelta(hours=-3))
SEMENTE_DIV = 20261204
NIV_QM = np.r_[0.5, np.arange(1, 100), 99.5, 99.9]


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


# ================================================================ parte M
def recuo_regioes(b):
    """Regiões hidrográficas (≥ 5 bacias) onde o M2 piora no V4: mediana do |viés| + 3 pontos ou KGE − 0,05."""
    out = []
    for r, g in b.groupby('gauge_region'):
        if len(g) < 5:
            continue
        dv = g.vies_M2.abs().median() - g.vies_M0.abs().median()
        dk = g.kge_M2.median() - g.kge_M0.median()
        if dv > 3 or dk < -0.05:
            out.append((r, len(g), dv, dk))
    return out


def parte_m():
    import estratos as X
    v4 = D.dados_m2()
    rec = recuo_regioes(v4)
    nomes = {r for r, *_ in rec}
    b = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'd33_bacias_2026.csv'))
    c = pd.read_csv(os.path.join(PESQ, 'dados', 'camels', 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    b = b.merge(c[['id', 'gauge_lat', 'gauge_lon']], on='id', how='left')
    b['clima'] = X.estratos(b.gauge_lat.values, b.gauge_lon.values)['clima']
    b['regiao'] = b.regiao_ibge
    b['avies_M0'], b['avies_M2'] = b.vies_M0.abs(), b.vies_M2.abs()
    b['avies_M2r'] = np.where(b.gauge_region.isin(nomes), b.avies_M0, b.avies_M2)
    res = {}
    for k in ('M2', 'M2r'):
        q = D.quadro(b, [('|viés| %', 'avies_M0', f'avies_{k}', 3.0, True)], ['regiao', 'clima'])
        L = []
        for r, g in b.groupby('gauge_region'):
            if len(g) >= 5:
                mud, lo, hi = D.ic_dif_medianas(g.avies_M0, g[f'avies_{k}'])
                L.append({'estrato': 'regiao_hidro', 'valor': r, 'n': len(g), 'metrica': '|viés| %',
                          'antes': g.avies_M0.median(), 'depois': g[f'avies_{k}'].median(), 'mudanca': mud,
                          'ic_lo': lo, 'ic_hi': hi, 'situacao': D.julgar(mud, lo, hi, 3.0, True, len(g))})
        q = pd.concat([q, pd.DataFrame(L)], ignore_index=True)
        res[k] = (q, D.veredito(q, '|viés| %'))
    ok = {k: res[k][1][0] and not len(res[k][1][1]) for k in res}
    if ok['M2r']:
        dec = '**Entra o M2r** (M2 com recuo para o M0 em: ' + (', '.join(sorted(nomes)) or 'nenhuma região') + ').'
    elif ok['M2']:
        dec = '**O M2r não passa; fica o M2** (sem recuo).'
    else:
        dec = '**Nem o M2 nem o M2r passam na conferência de 2026: vai ao responsável.**'
    L = [f'# Tratamento individual do M2 (D35, emenda 5, item M) ({agora()}, Brasília)', '',
         '**D35 adotado depois de ver os resultados** (emenda 4): pela régua antiga (D12, emenda 7) ficaria o M0.', '',
         '## Escolha do recuo no teste V4 (vazão da ANA 2019–2025)', '',
         '| Região hidrográfica | Bacias | Mudança do |viés| (pontos) | Mudança do KGE | Recuo |', '|---|---|---|---|---|']
    for r, g in v4.groupby('gauge_region'):
        dv = g.vies_M2.abs().median() - g.vies_M0.abs().median()
        dk = g.kge_M2.median() - g.kge_M0.median()
        L.append(f'| {r} | {len(g)} | {dv:+.1f} | {dk:+.3f} | {"sim" if r in nomes else ("< 5 bacias" if len(g) < 5 else "não")} |')
    for k in ('M2', 'M2r'):
        q, (a, vetos, avisos, txt) = res[k]
        L += ['', f'## Conferência em 2026 (D33 parte D, {len(b)} bacias): {k} × M0', '', f'Veredito: {txt}.', '']
        L += D.tabela_md(q)
        q.assign(teste=k).to_csv(os.path.join(SAIDA, f'TRATAMENTO_{k}.csv'), index=False)
    L += ['', '## Decisão (regra fixada antes, emenda 5)', '', dec, '',
          'Ressalva: o D33 de 2026 já tinha sido lido no agregado; o recuo foi escolhido só no V4.', '']
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, 'TRATAMENTO_M2.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


# ================================================================ parte FX: métodos
def dividir(regs, semente=SEMENTE_DIV):
    """True = metade de escolha; sorteio dentro de cada região."""
    rng = np.random.default_rng(semente)
    esc = np.zeros(len(regs), bool)
    for r in np.unique(regs):
        i = np.flatnonzero(regs == r)
        rng.shuffle(i)
        esc[i[:len(i) // 2]] = True
    return esc


def f2o(F0, F2):
    return np.where((F0 >= 1) & (F2 < 1), F0, F2)


def ajustar_qm(E, X, grupos_est, dias_sel, chaves):
    """Quantis dos dias ≥ 1 mm (grade e estação) por chave (região, estação do ano)."""
    out = {}
    for ch, (ie, idias) in chaves.items():
        e = E[np.ix_(ie, idias)].ravel()
        x = X[np.ix_(ie, idias)].ravel()
        ok = ~np.isnan(e) & ~np.isnan(x)
        e, x = e[ok], x[ok]
        if (e >= 1).sum() < 200 or (x >= 1).sum() < 200:
            continue
        out[ch] = (np.percentile(x[x >= 1], NIV_QM), np.percentile(e[e >= 1], NIV_QM))
    return out


def aplicar_qm(X, regs, est_d, mapa):
    Y = X.copy()
    for (rg, es), (qx, qe) in mapa.items():
        li, co = np.flatnonzero(regs == rg), np.flatnonzero(est_d == es)
        bloco = X[np.ix_(li, co)]
        y = bloco.copy()
        sel = bloco >= 1
        v = bloco[sel]
        yy = np.interp(v, qx, qe)
        acima = v > qx[-1]
        yy[acima] = v[acima] * qe[-1] / max(qx[-1], 1e-6)
        y[sel] = yy
        Y[np.ix_(li, co)] = y
    return Y


def conservar_mes(X1, Y, mes_idx):
    """Em cada estação-mês, Y × (Σ X1 ÷ Σ Y) (como o X2c)."""
    Z = Y.copy()
    for m in np.unique(mes_idx):
        c = mes_idx == m
        s1 = np.nansum(X1[:, c], 1)
        s2 = np.nansum(Y[:, c], 1)
        f = np.where(s2 > 0, s1 / np.where(s2 > 0, s2, 1), 1.0)
        Z[:, c] = Y[:, c] * f[:, None]
    return Z


def ajustar_loci(E, X, chaves):
    """Por (região, mês): limiar t da grade com a mesma frequência de dias ≥ 1 mm da estação e escala s."""
    out = {}
    for ch, (ie, idias) in chaves.items():
        e = E[np.ix_(ie, idias)].ravel()
        x = X[np.ix_(ie, idias)].ravel()
        ok = ~np.isnan(e) & ~np.isnan(x)
        e, x = e[ok], x[ok]
        if len(e) < 500 or (e >= 1).sum() < 50:
            continue
        fe = (e >= 1).mean()
        t = float(np.quantile(x, 1 - fe))
        t = max(t, 0.1)
        xw = x[x >= t]
        if len(xw) < 50 or xw.mean() - t <= 0:
            continue
        s = (e[e >= 1].mean() - 1.0) / (xw.mean() - t)
        out[ch] = (t, s)
    return out


def aplicar_loci(X, regs, mes_d, par):
    Y = X.copy()
    for (rg, ms), (t, s) in par.items():
        li, co = np.flatnonzero(regs == rg), np.flatnonzero(mes_d == ms)
        b = X[np.ix_(li, co)]
        Y[np.ix_(li, co)] = np.where(np.isnan(b), np.nan, np.where(b >= t, 1.0 + s * (b - t), 0.0))
    return Y


def por_estacao(E, X, minimo_r=365):
    import d24_automaticas as A24
    ok = ~np.isnan(E) & ~np.isnan(X)
    se, sx = np.where(ok, E, 0).sum(1), np.where(ok, X, 0).sum(1)
    eo, xo = (E >= 1) & ok, (X >= 1) & ok
    return pd.DataFrame({'vies': np.where(se > 0, 100 * np.abs(sx / np.where(se > 0, se, 1) - 1), np.nan),
                         'pod': np.where(eo.sum(1) > 0, 100 * (eo & xo).sum(1) / np.maximum(eo.sum(1), 1), np.nan),
                         'r': A24.r_por_estacao(E, X, minimo_r), 'p99': 100 * A24.erro_p99(E, X),
                         'far': np.where(xo.sum(1) > 0, 100 * (xo & ~eo).sum(1) / np.maximum(xo.sum(1), 1), np.nan)})


def tabela_cand(base, cand, nome_base, met):
    """met: [(nome, coluna, margem, menor_é_melhor)] -> quadro do D35 do candidato contra a base."""
    df = base[['regiao', 'clima']].copy()
    ms = []
    for nome, col, margem, menor in met:
        df[f'{col}_a'], df[f'{col}_d'] = base[col].to_numpy(), cand[col].to_numpy()
        ms.append((nome, f'{col}_a', f'{col}_d', margem, menor))
    return D.quadro(df, ms, ['regiao', 'clima'])


def passa(q, principal):
    a, vetos, avisos, txt = D.veredito(q, principal)
    return bool(a and not len(vetos)), txt


# ================================================================ parte FX: dados e rodada
def carregar():
    import d17_analise as A
    import d17_pixels as P17
    import d21_fusao as F
    import d24_automaticas as A24
    import estratos as X
    P17.GRANDES = A24.GRANDES
    P17.restaurar()
    m, px = A24.pixels_das_estacoes()
    m = m[m.regiao.isin(A24.REGIOES)].reset_index(drop=True)
    E0 = A24.matriz_estacoes(m)
    X1 = A24.carregar_grade(m, px)
    cal = (A24.DIAS.year <= 2010)
    cor = {lag: float(np.nanmedian(A24.r_por_estacao(A24.alinhar(E0, X1, lag)[:, cal], X1[:, cal]))) for lag in (-1, 0, 1)}
    E = A24.alinhar(E0, X1, max(cor, key=cor.get))
    P17.GRANDES = os.path.join(RAIZ, 'grandes', 'd17')
    A.restaurar()
    inv, P, Gp = F.montar()
    lagF, _ = F.lag_escolhido(P, Gp)
    if lagF == -1:
        P = np.c_[P[:, 1:], np.full((len(P), 1), np.nan, np.float32)]
    i0 = int(np.flatnonzero(A.ANO[F.D81:] == 2000)[0])
    P, Gp = P[:, i0:i0 + len(A24.DIAS)], Gp[:, i0:i0 + len(A24.DIAS)]
    W, Bm = A24.pesos(m, inv)
    _, F2 = A24.fundir_no_ponto(X1, P, Gp, W, Bm)
    m['clima'] = X.estratos(m.lat.values, m.lon.values)['clima']
    return m, E, X1, F2


def parte_fx(so_f=False):
    import d24_automaticas as A24
    m, E, X1, F2 = carregar()
    regs = m.regiao.to_numpy()
    esc = dividir(regs)
    conf = ~esc
    DIAS = A24.DIAS
    est_d = np.array([A24.ESTACAO_DO_MES.get(k, 'SON') for k in DIAS.month])
    mes_d = DIAS.month.to_numpy()
    mes_idx = ((DIAS.year - 2000) * 12 + DIAS.month - 1).to_numpy()
    L = [f'# Tratamento individual do F2 e dos extremos (D35, emenda 5, itens F e X) ({agora()}, Brasília)', '',
         f'{len(m)} automáticas do INMET; metade de escolha {int(esc.sum())}, de conferência {int(conf.sum())} '
         f'(sorteio por região, semente {SEMENTE_DIV}). **D35 adotado depois de ver os resultados** (emenda 4): pela '
         'régua antiga (D24) ficariam o F0 e o X1. Nada foi gravado no Earth Engine.', '']
    # ---------------- F
    met_f = [('|viés| %', 'vies', 3.0, True), ('detecção %', 'pod', 3.0, False)]
    b_esc = por_estacao(E[esc], X1[esc]).assign(regiao=regs[esc], clima=m.clima.to_numpy()[esc])
    c2 = por_estacao(E[esc], F2[esc])
    qdet = tabela_cand(b_esc, c2, 'F0', [('detecção %', 'pod', 3.0, False)])
    recuo = sorted(qdet[(qdet.estrato == 'regiao') & (qdet.situacao == 'veto')].valor)
    cands = {'F2': F2, 'F2o': f2o(X1, F2),
             'F2r': np.where(np.isin(regs, recuo)[:, None], X1, F2)}
    L += ['## F. Fusão com a ANA', '', f'F2r: recuo para o F0 em {", ".join(recuo) or "nenhuma região"} (veto na detecção, '
          'metade de escolha).', '', '### Escolha', '', '| Candidato | Passa? | Veredito | Correlação mediana |', '|---|---|---|---|']
    escolhidos, detalhe = [], []
    qdet.assign(teste='F2_deteccao').to_csv(os.path.join(SAIDA, 'TRATAMENTO_F2_escolha_deteccao.csv'), index=False)
    for k, Xc in cands.items():
        pe = por_estacao(E[esc], Xc[esc])
        q = tabela_cand(b_esc, pe, 'F0', met_f)
        ok, txt = passa(q, '|viés| %')
        rmed = float(np.nanmedian(pe.r))
        L.append(f'| {k} | {"sim" if ok else "não"} | {txt} | {rmed:.3f} |')
        # [04/12 ~07h00] guarda o quadro da escolha por estrato (só saída; as regras não mudam)
        q.assign(teste=k).to_csv(os.path.join(SAIDA, f'TRATAMENTO_F2_escolha_{k}.csv'), index=False)
        detalhe.append((k, txt, q))
        if ok:
            escolhidos.append((rmed, k))
    if escolhidos:
        kf = max(escolhidos)[1]
        b_c = por_estacao(E[conf], X1[conf]).assign(regiao=regs[conf], clima=m.clima.to_numpy()[conf])
        pc = por_estacao(E[conf], cands[kf][conf])
        qc = tabela_cand(b_c, pc, 'F0', met_f)
        okc, txtc = passa(qc, '|viés| %')
        qc.assign(teste=kf).to_csv(os.path.join(SAIDA, 'TRATAMENTO_F2_conferencia.csv'), index=False)
        L += ['', f'### Conferência ({kf}, metade que não serviu à escolha)', '', f'Veredito: {txtc}.', ''] + D.tabela_md(qc)
        decf = f'**Entra o {kf}.**' if okc else f'**O {kf} não se confirma na conferência: fica o F0 com aviso.**'
    else:
        decf = '**Nenhum candidato passa na escolha: fica o F0 com aviso.**'
    L += ['', f'**Decisão F (regra fixada antes):** {decf}', '']
    if so_f:
        L += ['## Quadros da escolha por estrato (metade de escolha, contra o F0)', '']
        for k, txt, q in detalhe:
            L += [f'### {k}', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
        open(os.path.join(SAIDA, 'TRATAMENTO_F2_ESCOLHA.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        print('\n'.join(L), flush=True)
        return 0
    # ---------------- X
    tr_d = DIAS.year <= 2012
    te_d = DIAS.year >= 2013
    ch_qm = {(r, s): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(tr_d & (est_d == s)))
             for r in A24.REGIOES for s in ('DJF', 'MAM', 'JJA', 'SON')}
    ch_lo = {(r, k): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(tr_d & (mes_d == k)))
             for r in A24.REGIOES for k in range(1, 13)}
    mapa = ajustar_qm(E, X1, None, None, ch_qm)
    par = ajustar_loci(E, X1, ch_lo)
    QM = aplicar_qm(X1, regs, est_d, mapa)
    cx = {'QM': QM, 'QMc': conservar_mes(X1, QM, mes_idx), 'LOCI': aplicar_loci(X1, regs, mes_d, par)}
    Ec, X1c = E[conf][:, te_d], X1[conf][:, te_d]
    base = por_estacao(Ec, X1c).assign(regiao=regs[conf], clima=m.clima.to_numpy()[conf])
    met_x = [('erro do p99 %', 'p99', 3.0, True), ('|viés| %', 'vies', 3.0, True)]
    L += ['## X. Extremos (ajuste: metade de escolha, 2000–2012; medida: metade de conferência, 2013–2026)', '',
          '| Candidato | Erro do p99: X1 → candidato | Queda relativa | Correlação: X1 → candidato | Veredito D35 | Passa? |',
          '|---|---|---|---|---|---|']
    passam = []
    for k, Xc in cx.items():
        pc = por_estacao(Ec, Xc[conf][:, te_d])
        q = tabela_cand(base, pc, 'X1', met_x)
        ok, txt = passa(q, 'erro do p99 %')
        p0, p1 = float(np.nanmedian(base.p99)), float(np.nanmedian(pc.p99))
        r0, r1 = float(np.nanmedian(base.r)), float(np.nanmedian(pc.r))
        ok = ok and p1 <= 0.9 * p0 and r1 >= r0 - 0.02
        L.append(f'| {k} | {p0:.1f}% → {p1:.1f}% | {100 * (1 - p1 / p0):.1f}% | {r0:.3f} → {r1:.3f} | {txt} | {"sim" if ok else "não"} |')
        q.assign(teste=k).to_csv(os.path.join(SAIDA, f'TRATAMENTO_X_{k}.csv'), index=False)
        if ok:
            passam.append((p1, k))
    decx = f'**Entra o {min(passam)[1]}.**' if passam else '**Nenhum candidato passa: fica o X1 com aviso.**'
    L += ['', f'**Decisão X (regra fixada antes):** {decx}', '',
          'Quadros completos por estrato: `TRATAMENTO_X_<candidato>.csv` e `TRATAMENTO_F2_conferencia.csv`.', '']
    open(os.path.join(SAIDA, 'TRATAMENTO_F2_EXTREMOS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


# ================================================================ emenda 6 (04/12, regras fixadas antes no protocolo)
def f2h(F0, F2):
    """Ocorrência do F0, quantidade do F2: F2 só nos dias em que os dois têm ≥ 1 mm; F0 no resto."""
    return np.where((F0 >= 1) & (F2 >= 1), F2, F0)


def ajustar_qmf(E, X, chaves):
    """QM com correção da frequência: limiar t da grade com a frequência de dias ≥ 1 mm das estações."""
    out = {}
    for ch, (ie, idias) in chaves.items():
        e = E[np.ix_(ie, idias)].ravel()
        x = X[np.ix_(ie, idias)].ravel()
        ok = ~np.isnan(e) & ~np.isnan(x)
        e, x = e[ok], x[ok]
        if (e >= 1).sum() < 200 or (x >= 1).sum() < 200:
            continue
        fe, fx = (e >= 1).mean(), (x >= 1).mean()
        t = max(float(np.quantile(x, 1 - fe)), 1.0) if fx > fe else 1.0
        if (x >= t).sum() < 200:
            continue
        out[ch] = (t, np.percentile(x[x >= t], NIV_QM), np.percentile(e[e >= 1], NIV_QM))
    return out


def aplicar_qmf(X, regs, est_d, mapa):
    Y = X.copy()
    for (rg, es), (t, qx, qe) in mapa.items():
        li, co = np.flatnonzero(regs == rg), np.flatnonzero(est_d == es)
        b = X[np.ix_(li, co)]
        y = np.where(np.isnan(b), np.nan, np.where(b >= t, b, 0.0))
        sel = b >= t
        v = b[sel]
        yy = np.interp(v, qx, qe)
        acima = v > qx[-1]
        yy[acima] = v[acima] * qe[-1] / max(qx[-1], 1e-6)
        y[sel] = yy
        Y[np.ix_(li, co)] = y
    return Y


def ajustar_p95(X, chaves):
    """p95 dos dias ≥ 1 mm da grade por chave (região, mês), na metade de escolha."""
    out = {}
    for ch, (ie, idias) in chaves.items():
        x = X[np.ix_(ie, idias)].ravel()
        x = x[~np.isnan(x) & (x >= 1)]
        if len(x) >= 100:
            out[ch] = float(np.percentile(x, 95))
    return out


def aplicar_loci95(X, regs, mes_d, par, p95):
    """Escala do LOCI só nos dias acima do p95 (região × mês); os outros dias sem mudança."""
    Y = X.copy()
    for (rg, ms), (t, s) in par.items():
        if (rg, ms) not in p95:
            continue
        li, co = np.flatnonzero(regs == rg), np.flatnonzero(mes_d == ms)
        b = X[np.ix_(li, co)]
        Y[np.ix_(li, co)] = np.where(b >= p95[(rg, ms)], np.maximum(1.0 + s * (b - t), b * 0), b)
    return Y


def parte_e6():
    import d24_automaticas as A24
    m, E, X1, F2 = carregar()
    regs = m.regiao.to_numpy()
    clim = m.clima.to_numpy()
    esc = dividir(regs)
    conf = ~esc
    DIAS = A24.DIAS
    est_d = np.array([A24.ESTACAO_DO_MES.get(k, 'SON') for k in DIAS.month])
    mes_d = DIAS.month.to_numpy()
    mes_idx = ((DIAS.year - 2000) * 12 + DIAS.month - 1).to_numpy()
    L = [f'# Emenda 6 do D35: F2h, F2reg, QMf, QMfc, LOCI95c ({agora()}, Brasília)', '',
         f'{len(m)} automáticas do INMET; metade de escolha {int(esc.sum())}, de conferência {int(conf.sum())} '
         f'(semente {SEMENTE_DIV}). Regras fixadas antes de rodar (emenda 6, `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`). '
         'Nada foi gravado no Earth Engine.', '']
    # ---------------- F6
    met_f = [('|viés| %', 'vies', 3.0, True), ('detecção %', 'pod', 3.0, False)]

    def base_de(idx):
        return por_estacao(E[idx], X1[idx]).assign(regiao=regs[idx], clima=clim[idx])
    b_esc, b_conf = base_de(esc), base_de(conf)
    q2 = tabela_cand(b_esc, por_estacao(E[esc], F2[esc]), 'F0', met_f)
    rv = q2[(q2.estrato == 'regiao') & (q2.metrica == '|viés| %') & (q2.mudanca < 0)].valor
    rd = q2[(q2.estrato == 'regiao') & (q2.metrica == 'detecção %') & (q2.situacao == 'veto')].valor
    regs_f2 = sorted(set(rv) - set(rd))
    cands = {'F2h': f2h(X1, F2), 'F2reg': np.where(np.isin(regs, regs_f2)[:, None], F2, X1)}
    L += ['## F6. Precipitação: F2h e F2reg', '', f'F2reg: F2 em {", ".join(regs_f2) or "nenhuma região"}; F0 nas outras.', '',
          '| Candidato | Metade | Passa? | Veredito | Correlação mediana | Alarme falso mediano |', '|---|---|---|---|---|---|']
    escolhidos = []
    quadros = []
    for k, Xc in cands.items():
        for nome_m, idx, b in (('escolha', esc, b_esc), ('conferência', conf, b_conf)):
            pe = por_estacao(E[idx], Xc[idx])
            q = tabela_cand(b, pe, 'F0', met_f)
            ok, txt = passa(q, '|viés| %')
            q.assign(teste=k, metade=nome_m).to_csv(os.path.join(SAIDA, f'E6_{k}_{nome_m[:4]}.csv'), index=False)
            quadros.append((k, nome_m, txt, q))
            L.append(f'| {k} | {nome_m} | {"sim" if ok else "não"} | {txt} | {np.nanmedian(pe.r):.3f} | '
                     f'{np.nanmedian(pe.far):.1f}% |')
            if ok and nome_m == 'escolha':
                escolhidos.append((float(np.nanmedian(pe.r)), k))
    far0 = np.nanmedian(b_conf.far)
    L.append(f'| F0 (base) | conferência | - | - | {np.nanmedian(b_conf.r):.3f} | {far0:.1f}% |')
    if escolhidos:
        kf = max(escolhidos)[1]
        okc = next(passa(q, '|viés| %')[0] for k, nm, _, q in quadros if k == kf and nm == 'conferência')
        decf = f'**Entra o {kf}.**' if okc else f'**O {kf} não se confirma na conferência: fica o F0 com aviso.**'
    else:
        decf = '**Nenhum candidato passa na escolha: fica o F0 com aviso.**'
    L += ['', f'**Decisão F6 (regra fixada antes):** {decf}', '']
    for k, nm, txt, q in quadros:
        L += [f'### {k}, metade de {nm}', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    # ---------------- X6
    tr_d = DIAS.year <= 2012
    te_d = DIAS.year >= 2013
    ch_es = {(r, s_): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(tr_d & (est_d == s_)))
             for r in A24.REGIOES for s_ in ('DJF', 'MAM', 'JJA', 'SON')}
    ch_ms = {(r, k): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(tr_d & (mes_d == k)))
             for r in A24.REGIOES for k in range(1, 13)}
    QM = aplicar_qm(X1, regs, est_d, ajustar_qm(E, X1, None, None, ch_es))
    QMf = aplicar_qmf(X1, regs, est_d, ajustar_qmf(E, X1, ch_es))
    L95 = aplicar_loci95(X1, regs, mes_d, ajustar_loci(E, X1, ch_ms), ajustar_p95(X1, ch_ms))
    cx = {'QMc': conservar_mes(X1, QM, mes_idx), 'QMf': QMf, 'QMfc': conservar_mes(X1, QMf, mes_idx),
          'LOCI95c': conservar_mes(X1, L95, mes_idx)}
    Ec, X1c = E[conf][:, te_d], X1[conf][:, te_d]
    base = por_estacao(Ec, X1c).assign(regiao=regs[conf], clima=clim[conf])
    met_x = [('erro do p99 %', 'p99', 3.0, True), ('|viés| %', 'vies', 3.0, True)]
    L += ['## X6. Extremos (ajuste: escolha, 2000–2012; medida: conferência, 2013–2026)', '',
          '| Candidato | Erro do p99: X1 → candidato | Queda relativa | \\|viés\\| mensal | Correlação | Alarme falso | Veredito D35 | Passa? |',
          '|---|---|---|---|---|---|---|---|']
    passam, qx = [], []
    for k, Xc in cx.items():
        pc = por_estacao(Ec, Xc[conf][:, te_d])
        q = tabela_cand(base, pc, 'X1', met_x)
        ok, txt = passa(q, 'erro do p99 %')
        p0, p1 = float(np.nanmedian(base.p99)), float(np.nanmedian(pc.p99))
        r0, r1 = float(np.nanmedian(base.r)), float(np.nanmedian(pc.r))
        v0, v1 = float(np.nanmedian(base.vies)), float(np.nanmedian(pc.vies))
        ok = ok and p1 <= 0.9 * p0 and r1 >= r0 - 0.02
        L.append(f'| {k} | {p0:.1f}% → {p1:.1f}% | {100 * (1 - p1 / p0):.1f}% | {v0:.1f}% → {v1:.1f}% | {r0:.3f} → {r1:.3f} | '
                 f'{np.nanmedian(base.far):.1f}% → {np.nanmedian(pc.far):.1f}% | {txt} | {"sim" if ok else "não"} |')
        q.assign(teste=k).to_csv(os.path.join(SAIDA, f'E6_X_{k}.csv'), index=False)
        qx.append((k, txt, q))
        if ok:
            passam.append((p1, k))
    decx = f'**Entra o {min(passam)[1]}.**' if passam else '**Nenhum candidato passa: fica o X1 com aviso.**'
    L += ['', f'**Decisão X6 (regra fixada antes; o QMc conta):** {decx}', '']
    for k, txt, q in qx:
        L += [f'### {k}', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    open(os.path.join(SAIDA, 'E6_F_X.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


# ================================================================ emenda 7 (04/12 ~10h45, regras fixadas antes no protocolo)
def f2t_ajustar(E, F2, chaves):
    """Limiar t ≤ 1 mm da F2 por (região, estação do ano) com a frequência de dias ≥ 1 mm das estações."""
    out = {}
    for ch, (ie, idias) in chaves.items():
        e = E[np.ix_(ie, idias)].ravel()
        x = F2[np.ix_(ie, idias)].ravel()
        ok = ~np.isnan(e) & ~np.isnan(x)
        e, x = e[ok], x[ok]
        if len(e) < 500:
            continue
        fe, fx = (e >= 1).mean(), (x >= 1).mean()
        t = 1.0 if fx >= fe else float(np.clip(np.quantile(x, 1 - fe), 0.1, 1.0))
        out[ch] = t
    return out


def f2t_aplicar(F2, regs, est_d, par):
    Y = F2.copy()
    for (rg, es), t in par.items():
        li, co = np.flatnonzero(regs == rg), np.flatnonzero(est_d == es)
        b = F2[np.ix_(li, co)]
        Y[np.ix_(li, co)] = np.where((b >= t) & (b < 1), 1.0, b)
    return Y


def limiar_umido(X, chaves, pct):
    """Percentil pct dos dias ≥ 1 mm da grade por chave (metade de escolha)."""
    out = {}
    for ch, (ie, idias) in chaves.items():
        x = X[np.ix_(ie, idias)].ravel()
        x = x[~np.isnan(x) & (x >= 1)]
        if len(x) >= 100:
            out[ch] = float(np.percentile(x, pct))
    return out


def aplicar_cauda(X, regs, est_d, mapa, lim, com_t):
    """Mapeamento de quantis (QM ou QMf) só nos dias acima do limiar da cauda; outros dias sem mudança."""
    Y = X.copy()
    for ch, par in mapa.items():
        if ch not in lim:
            continue
        rg, es = ch
        qx, qe = (par[1], par[2]) if com_t else par
        li, co = np.flatnonzero(regs == rg), np.flatnonzero(est_d == es)
        b = X[np.ix_(li, co)]
        y = b.copy()
        sel = b >= lim[ch]
        v = b[sel]
        yy = np.interp(v, qx, qe)
        acima = v > qx[-1]
        yy[acima] = v[acima] * qe[-1] / max(qx[-1], 1e-6)
        y[sel] = np.maximum(yy, 0)
        Y[np.ix_(li, co)] = y
    return Y


def composto(regs, escolha_por_regiao, cands, base):
    """Matriz composta: em cada região, as linhas do candidato escolhido (base = None → candidato de referência)."""
    Y = base.copy()
    for r, k in escolha_por_regiao.items():
        i = regs == r
        Y[i] = cands[k][i]
    return Y


def rodada_e7(m, E, X1, F2, semente):
    import d24_automaticas as A24
    regs = m.regiao.to_numpy()
    clim = m.clima.to_numpy()
    esc = dividir(regs, semente)
    conf = ~esc
    DIAS = A24.DIAS
    est_d = np.array([A24.ESTACAO_DO_MES.get(k, 'SON') for k in DIAS.month])
    mes_d = DIAS.month.to_numpy()
    mes_idx = ((DIAS.year - 2000) * 12 + DIAS.month - 1).to_numpy()
    L, res = [], {}
    # ---------------- F7
    met_f = [('|viés| %', 'vies', 3.0, True), ('detecção %', 'pod', 3.0, False)]

    def base_de(idx, Xb, sub=None):
        d = Xb if sub is None else Xb[:, sub]
        e = E if sub is None else E[:, sub]
        return por_estacao(e[idx], d[idx]).assign(regiao=regs[idx], clima=clim[idx])
    b_esc, b_conf = base_de(esc, X1), base_de(conf, X1)
    ch_es_all = {(r, s_): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(est_d == s_))
                 for r in A24.REGIOES for s_ in ('DJF', 'MAM', 'JJA', 'SON')}
    F2T = conservar_mes(F2, f2t_aplicar(F2, regs, est_d, f2t_ajustar(E, F2, ch_es_all)), mes_idx)
    cf = {'F0': X1, 'F2': F2, 'F2hc': conservar_mes(F2, f2h(X1, F2), mes_idx),
          'F2oc': conservar_mes(F2, f2o(X1, F2), mes_idx), 'F2w': 0.5 * X1 + 0.5 * F2, 'F2t': F2T, 'F2h': f2h(X1, F2)}
    stats_esc = {}
    for k, Xc in cf.items():
        pe = por_estacao(E[esc], Xc[esc])
        stats_esc[k] = (pe, tabela_cand(b_esc, pe, 'F0', met_f))
    # composto por região (princípio iii)
    ordem = list(cf)
    escolha_reg = {}
    for r in A24.REGIOES:
        melhores = []
        for i, k in enumerate(ordem):
            q = stats_esc[k][1]
            qr = q[(q.estrato == 'regiao') & (q.valor == r)]
            if not len(qr) or (qr.situacao == 'veto').any():
                continue
            v = float(qr[qr.metrica == '|viés| %'].depois.iloc[0])
            melhores.append((v, i, k))
        if not melhores:
            escolha_reg[r] = 'F0'
            continue
        vmin = min(v for v, _, _ in melhores)
        escolha_reg[r] = min((i, k) for v, i, k in melhores if v <= vmin + 0.5)[1]
    cf['F7reg'] = composto(regs, escolha_reg, cf, X1)
    pe = por_estacao(E[esc], cf['F7reg'][esc])
    stats_esc['F7reg'] = (pe, tabela_cand(b_esc, pe, 'F0', met_f))
    L += [f'### F7: candidatos (semente {semente})', '',
          'F7reg (melhor por região na metade de escolha): ' + ', '.join(f'{r}: {k}' for r, k in escolha_reg.items()) + '.', '',
          '| Candidato | Escolha: passa? | Veredito na escolha | r mediana (escolha) | Conferência: passa? | Veredito na conferência | r mediana (conferência) | Alarme falso (conf.) |',
          '|---|---|---|---|---|---|---|---|']
    passa_esc, quadros = [], []
    for k in [c for c in cf if c != 'F0']:
        pe, q = stats_esc[k]
        ok, txt = passa(q, '|viés| %')
        r_e = float(np.nanmedian(pe.r))
        q.assign(teste=k, metade='escolha', semente=semente).to_csv(os.path.join(SAIDA, f'E7_F_{k}_esc_{semente}.csv'), index=False)
        pc = por_estacao(E[conf], cf[k][conf])
        qc = tabela_cand(b_conf, pc, 'F0', met_f)
        okc, txtc = passa(qc, '|viés| %')
        qc.assign(teste=k, metade='conferência', semente=semente).to_csv(os.path.join(SAIDA, f'E7_F_{k}_conf_{semente}.csv'), index=False)
        quadros.append((k, txt, q, txtc, qc))
        L.append(f'| {k} | {"sim" if ok else "não"} | {txt} | {r_e:.3f} | {"sim" if okc else "não"} | {txtc} | '
                 f'{np.nanmedian(pc.r):.3f} | {np.nanmedian(pc.far):.1f}% |')
        if ok:
            passa_esc.append((r_e, k, okc))
    L.append(f'| F0 (base) | - | - | {np.nanmedian(stats_esc["F0"][0].r):.3f} | - | - | {np.nanmedian(b_conf.r):.3f} | '
             f'{np.nanmedian(b_conf.far):.1f}% |')
    ok_ambas = [(r, k) for r, k, okc in passa_esc if okc]
    res['F'] = max(ok_ambas)[1] if ok_ambas else 'F0'
    res['F_quadros'] = quadros
    res['F_reg'] = escolha_reg
    # ---------------- X7
    tr_d = DIAS.year <= 2012
    te_d = DIAS.year >= 2013
    ch_es = {(r, s_): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(tr_d & (est_d == s_)))
             for r in A24.REGIOES for s_ in ('DJF', 'MAM', 'JJA', 'SON')}
    ch_ms = {(r, k): (np.flatnonzero(esc & (regs == r)), np.flatnonzero(tr_d & (mes_d == k)))
             for r in A24.REGIOES for k in range(1, 13)}
    mqm = ajustar_qm(E, X1, None, None, ch_es)
    mqf = ajustar_qmf(E, X1, ch_es)
    ploc = ajustar_loci(E, X1, ch_ms)
    p90s, p95s = limiar_umido(X1, ch_es, 90), limiar_umido(X1, ch_es, 95)
    QMf = aplicar_qmf(X1, regs, est_d, mqf)
    cx = {'LOCI95c': conservar_mes(X1, aplicar_loci95(X1, regs, mes_d, ploc, limiar_umido(X1, ch_ms, 95)), mes_idx),
          'QMfc': conservar_mes(X1, QMf, mes_idx),
          'QMfc90': conservar_mes(X1, aplicar_cauda(X1, regs, est_d, mqf, p90s, True), mes_idx),
          'QMfc95': conservar_mes(X1, aplicar_cauda(X1, regs, est_d, mqf, p95s, True), mes_idx),
          'QMc95': conservar_mes(X1, aplicar_cauda(X1, regs, est_d, mqm, p95s, False), mes_idx),
          'LOCI90c': conservar_mes(X1, aplicar_loci95(X1, regs, mes_d, ploc, limiar_umido(X1, ch_ms, 90)), mes_idx)}
    met_x = [('erro do p99 %', 'p99', 3.0, True), ('|viés| %', 'vies', 3.0, True)]
    # composto por região: escolha medida na metade de escolha, 2013–2026
    be = por_estacao(E[esc][:, te_d], X1[esc][:, te_d]).assign(regiao=regs[esc], clima=clim[esc])
    escx = {}
    st_e = {k: por_estacao(E[esc][:, te_d], Xc[esc][:, te_d]) for k, Xc in cx.items()}
    for r in A24.REGIOES:
        best = []
        ir = regs[esc] == r
        r0 = float(np.nanmedian(be.r[ir]))
        for i, (k, pe) in enumerate(st_e.items()):
            q = tabela_cand(be, pe, 'X1', met_x)
            qr = q[(q.estrato == 'regiao') & (q.valor == r)]
            if not len(qr) or (qr.situacao == 'veto').any() or float(np.nanmedian(pe.r[ir])) < r0 - 0.02:
                continue
            best.append((float(np.nanmedian(pe.p99[ir])), i, k))
        escx[r] = min(best)[2] if best else 'X1'
    cx_all = dict(cx, X1=X1)
    cx['X7reg'] = composto(regs, escx, cx_all, X1)
    Ec = E[conf][:, te_d]
    base = por_estacao(Ec, X1[conf][:, te_d]).assign(regiao=regs[conf], clima=clim[conf])
    L += ['', f'### X7: extremos (semente {semente}; ajuste na escolha 2000–2012, medida na conferência 2013–2026)', '',
          'X7reg (melhor por região na metade de escolha, 2013–2026): ' + ', '.join(f'{r}: {k}' for r, k in escx.items()) + '.', '',
          '| Candidato | Erro do p99: X1 → candidato | Queda relativa | \\|viés\\| mensal | Correlação | Alarme falso | Veredito D35 | Passa? |',
          '|---|---|---|---|---|---|---|---|']
    passam, qx = [], []
    for k, Xc in cx.items():
        pc = por_estacao(Ec, Xc[conf][:, te_d])
        q = tabela_cand(base, pc, 'X1', met_x)
        ok, txt = passa(q, 'erro do p99 %')
        p0, p1 = float(np.nanmedian(base.p99)), float(np.nanmedian(pc.p99))
        r0, r1 = float(np.nanmedian(base.r)), float(np.nanmedian(pc.r))
        v0, v1 = float(np.nanmedian(base.vies)), float(np.nanmedian(pc.vies))
        ok = ok and p1 <= 0.9 * p0 and r1 >= r0 - 0.02
        L.append(f'| {k} | {p0:.1f}% → {p1:.1f}% | {100 * (1 - p1 / p0):.1f}% | {v0:.1f}% → {v1:.1f}% | {r0:.3f} → {r1:.3f} | '
                 f'{np.nanmedian(base.far):.1f}% → {np.nanmedian(pc.far):.1f}% | {txt} | {"sim" if ok else "não"} |')
        q.assign(teste=k, semente=semente).to_csv(os.path.join(SAIDA, f'E7_X_{k}_{semente}.csv'), index=False)
        qx.append((k, txt, q))
        if ok:
            passam.append((p1, k))
    res['X'] = min(passam)[1] if passam else 'X1'
    res['X_quadros'] = qx
    res['X_reg'] = escx
    return L, res


def parte_e7():
    m, E, X1, F2 = carregar()
    L = [f'# Emenda 7 do D35: F7 e X7, o maior número de tratamentos individuais ({agora()}, Brasília)', '',
         f'{len(m)} automáticas do INMET. Regras fixadas antes de rodar (emenda 7, `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`). '
         'Divisão principal: semente 20261204 (a mesma das emendas 5 e 6); sensibilidade: semente 20261205 (só leitura; '
         'veto do vencedor nela → entra com aviso). Nada foi gravado no Earth Engine.', '']
    L1, r1 = rodada_e7(m, E, X1, F2, SEMENTE_DIV)
    L2, r2 = rodada_e7(m, E, X1, F2, SEMENTE_DIV + 1)

    def veto_sens(k, quadros, idx_q):
        for item in quadros:
            if item[0] == k:
                q = item[idx_q]
                return bool((q[q.estrato != 'Brasil'].situacao == 'veto').any())
        return None
    vf = veto_sens(r1['F'], r2['F_quadros'], 4) if r1['F'] != 'F0' else None
    vx = veto_sens(r1['X'], r2['X_quadros'], 2) if r1['X'] != 'X1' else None
    decf = ('**Nenhum candidato passa na escolha e na conferência: fica o F0 com aviso.**' if r1['F'] == 'F0' else
            f'**Entra o {r1["F"]}**' + (' com aviso (veto na divisão de sensibilidade).' if vf else '.'))
    decx = ('**Nenhum candidato passa: fica o X1 com aviso.**' if r1['X'] == 'X1' else
            f'**Entra o {r1["X"]}**' + (' com aviso (veto na divisão de sensibilidade).' if vx else '.'))
    L += ['## Decisões (regras fixadas antes)', '', f'- **F7:** {decf} Na sensibilidade (semente 20261205) o vencedor seria: {r2["F"]}.',
          f'- **X7:** {decx} Na sensibilidade o vencedor seria: {r2["X"]}.', '',
          '## Divisão principal (semente 20261204)', ''] + L1 + ['', '## Sensibilidade (semente 20261205)', ''] + L2 + ['']
    L += ['## Quadros por estrato (divisão principal)', '']
    for k, txt, q, txtc, qc in r1['F_quadros']:
        L += [f'### {k}, escolha', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['', f'### {k}, conferência', '',
                                                                                    f'Veredito: {txtc}.', ''] + D.tabela_md(qc) + ['']
    for k, txt, q in r1['X_quadros']:
        L += [f'### {k} (extremos, conferência)', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    open(os.path.join(SAIDA, 'E7_F_X.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]), flush=True)
    return 0


# ================================================================ testes sintéticos
def sintetico():
    regs = np.array(['Norte'] * 10 + ['Sul'] * 10)
    e = dividir(regs)
    assert e.sum() == 10 and e[:10].sum() == 5
    F0 = np.array([[0.0, 2.0, 5.0]])
    F2 = np.array([[0.5, 0.4, 6.0]])
    assert np.allclose(f2o(F0, F2), [[0.5, 2.0, 6.0]])
    rng = np.random.default_rng(1)
    n, nd = 40, 4000
    E = rng.gamma(0.5, 12, (n, nd)) * (rng.random((n, nd)) < 0.4)
    X = 0.6 * E + 0.3 * (rng.random((n, nd)) < 0.3)
    rg = np.array(['Sul'] * n)
    es = np.array(['DJF'] * nd)
    mapa = ajustar_qm(E, X, None, None, {('Sul', 'DJF'): (np.arange(20), np.arange(nd))})
    Y = aplicar_qm(X, rg, es, mapa)
    import d24_automaticas as A24
    assert np.nanmedian(A24.erro_p99(E[20:], Y[20:])) < np.nanmedian(A24.erro_p99(E[20:], X[20:])), 'QM tem de reduzir o erro'
    par = ajustar_loci(E, X, {('Sul', 1): (np.arange(20), np.arange(nd))})
    Z = aplicar_loci(X, rg, np.ones(nd, int), par)
    assert abs((Z[20:] >= 1).mean() - (E[20:] >= 1).mean()) < 0.05, 'LOCI acerta a frequência de dias chuvosos'
    mi = np.repeat(np.arange(nd // 30 + 1), 30)[:nd]
    C = conservar_mes(X, Y, mi)
    assert np.allclose(np.nansum(C[:, mi == 0], 1), np.nansum(X[:, mi == 0], 1), atol=1e-3)
    b = pd.DataFrame({'gauge_region': ['a'] * 6 + ['b'] * 6, 'vies_M0': [10] * 12, 'vies_M2': [20] * 6 + [5] * 6,
                      'kge_M0': [0.5] * 12, 'kge_M2': [0.6] * 12})
    assert [r for r, *_ in recuo_regioes(b)] == ['a']
    # emenda 6
    assert np.allclose(f2h(np.array([[0.0, 2.0, 5.0, 3.0]]), np.array([[4.0, 0.5, 6.0, 2.0]])), [[0.0, 2.0, 6.0, 2.0]])
    Xg = X + 0.8 * (rng.random((n, nd)) < 0.5)                      # grade com dias chuvosos demais
    mf = aplicar_qmf(Xg, rg, es, ajustar_qmf(E, Xg, {('Sul', 'DJF'): (np.arange(20), np.arange(nd))}))
    fe, ff, fg = (E[20:] >= 1).mean(), (mf[20:] >= 1).mean(), (Xg[20:] >= 1).mean()
    assert abs(ff - fe) < abs(fg - fe) and abs(ff - fe) < 0.05, ('QMf acerta a frequência', fe, ff, fg)
    vq = abs(np.nansum(Y[20:]) / np.nansum(E[20:]) - 1)
    Yg = aplicar_qm(Xg, rg, es, ajustar_qm(E, Xg, None, None, {('Sul', 'DJF'): (np.arange(20), np.arange(nd))}))
    assert abs(np.nansum(mf[20:]) / np.nansum(E[20:]) - 1) < abs(np.nansum(Yg[20:]) / np.nansum(E[20:]) - 1), 'QMf tem menos viés que o QM'
    p95 = ajustar_p95(X, {('Sul', 1): (np.arange(20), np.arange(nd))})
    Z95 = aplicar_loci95(X, rg, np.ones(nd, int), par, p95)
    baixo = X < p95[('Sul', 1)]
    assert np.allclose(Z95[baixo], X[baixo], equal_nan=True), 'LOCI95 não mexe abaixo do p95'
    # emenda 7
    F2s = np.where(E > 0, E * 0.9, 0.0) + 0.6 * (rng.random((n, nd)) < 0.05)
    tpar = f2t_ajustar(E, F2s, {('Sul', 'DJF'): (np.arange(20), np.arange(nd))})
    FT = f2t_aplicar(F2s, rg, es, tpar)
    assert ((FT >= 1).mean() >= (F2s >= 1).mean()) and np.all(FT >= F2s - 1e-9), 'F2t só sobe dias abaixo de 1 mm'
    mqf = ajustar_qmf(E, Xg, {('Sul', 'DJF'): (np.arange(20), np.arange(nd))})
    lim = limiar_umido(Xg, {('Sul', 'DJF'): (np.arange(20), np.arange(nd))}, 95)
    Zc = aplicar_cauda(Xg, rg, es, mqf, lim, True)
    bx = Xg < lim[('Sul', 'DJF')]
    assert np.allclose(Zc[bx], Xg[bx]), 'cauda não mexe abaixo do limiar'
    cm = composto(np.array(['Sul', 'Norte']), {'Sul': 'b'}, {'b': np.ones((2, 3))}, np.zeros((2, 3)))
    assert cm[0].sum() == 3 and cm[1].sum() == 0
    print('sintético dos tratamentos (F2o, QM, QMc, LOCI, recuo do M2, F2h, QMf, LOCI95, F2t, cauda, composto): ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('TRAT_SINTETICO') != '1':
        parte = (sys.argv[1] if len(sys.argv) > 1 else 'M').upper()
        sys.exit(parte_m() if parte == 'M' else parte_e6() if parte == 'E6' else parte_e7() if parte == 'E7'
                 else parte_fx(so_f=(parte == 'F')))
