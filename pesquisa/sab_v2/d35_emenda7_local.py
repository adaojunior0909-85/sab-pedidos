# EMENDA 7 DO D35, ITENS M7, U7, S7, W7 E Q7 (sem Earth Engine; regras fixadas antes em pesquisa/PROTOCOLO_D35_EVIDENCIAS.md,
# commit 67fec45). Pedido do responsável (04/12/2026, 10h27): "Vamos manter a regra e tratar onde piora de forma
# individual da melhor forma possível com o maior número de tratamentos possíveis e verificar o que fica melhor".
#   M7: M2gNS, M2pm, M2s, M7reg na grade (922 pixels de 2026), metades de pixels da emenda 6.
#   U7: U0bc, U0b50 e U0b contra o SMAP L3 (metades de pontos e anos da emenda 6).
#   S7: precipitação do Sul na V1.8, efeito do fator encolhido (λ), escolha nas automáticas, conferência nas
#       automáticas da outra metade e na ANA (independente).
#   W7: velocidade do vento a 2 m na V1.8 (Wa, Wr, Wra) nas convencionais do D25 (2026).
#   Q7: controle de qualidade das estações que mais pioram (vizinhas da mesma rede).
# Saídas: pesquisa/resultados_sab_v2/E7_LOCAL.md e E7_*.csv. Nada é gravado em asset.
#     python pesquisa/sab_v2/d35_emenda7_local.py [MUSWQ]        (E7_SINTETICO=1: só os testes sintéticos)
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
sys.path.insert(0, PESQ)
sys.path.insert(0, os.path.join(PESQ, 'cascata'))
import d35_sab_v2 as D  # noqa: E402
import d35_emenda6_local as E6  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
CASC = os.path.join(PESQ, 'resultados_cascata')
SEMENTE_DIV = 20261204
REG = E6.REG
BRT = timezone(timedelta(hours=-3))


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


def f(x, nd=1, sinal=False):
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return '—'
    return f'{x:+.{nd}f}' if sinal else f'{x:.{nd}f}'


# ================================================================ M7
def preparar_m(d):
    d = d.copy()
    d['p'] = d.chuva.clip(lower=0)
    d['m2u'] = d.m0_total * np.exp(d.ln_fator)
    d['no_lim'] = np.abs(d.ln_fator) >= E6.LIM_LN - 1e-9
    d['precisou'] = d.m2u > d.p
    frac = (d.precisou | d.no_lim).groupby(d.id).mean()
    d['recuo_px'] = d.id.map(frac > 0.20)
    # candidatos: (valor, valor antes do corte, recuado?, no limite usado?)
    d['M2g'] = np.where(d.recuo_px, d.m0_total, np.minimum(d.m2u, d.p))
    d['M2g_u'] = np.where(d.recuo_px, d.m0_total, d.m2u)
    d['M2g_rec'] = d.recuo_px
    d['M2g_lim'] = d.no_lim & ~d.recuo_px
    ok_pm = (d.m2u <= d.p) & ~d.no_lim
    d['M2pm'] = np.where(ok_pm, d.m2u, d.m0_total)
    d['M2pm_u'] = d.M2pm
    d['M2pm_rec'] = ~ok_pm
    d['M2pm_lim'] = False
    m2s_u = d.m0_total * np.exp(0.5 * d.ln_fator)
    d['M2s'] = np.minimum(m2s_u, d.p)
    d['M2s_u'] = m2s_u
    d['M2s_rec'] = False
    d['M2s_lim'] = np.abs(0.5 * d.ln_fator) >= E6.LIM_LN - 1e-9
    d['M0'] = d.m0_total
    d['M0_u'] = d.m0_total
    d['M0_rec'] = False
    d['M0_lim'] = False
    return d


def conferir_regiao(g, k, dbac):
    """Conferências (a)–(d) da emenda 7 para o candidato k numa região. M0 = sem mudança (passa, sem afirmação)."""
    if k == 'M0':
        return {'cand': 'M0', 'ok': True, 'corte': 0.0, 'lim': 0.0, 'rec': 0.0, 'dpx': 0.0, 'dbac': dbac, 'mesma': None}
    if k == 'M2g':
        px = g.groupby('id')[f'{k}_rec'].first()
        rec = 100 * px.mean()
        usa = ~g[f'{k}_rec']
    else:
        rec = 100 * g[f'{k}_rec'].mean()
        usa = ~g[f'{k}_rec']
    gu = g[usa]
    corte = 100 * (gu[f'{k}_u'] - gu[k]).sum() / max(gu[f'{k}_u'].sum(), 1e-9)
    lim = 100 * gu[f'{k}_lim'].mean() if len(gu) else 0.0
    dpx = float((g[k] - g.M0).median())
    mesma = (abs(dpx) < 0.5 and abs(dbac) < 1) or not np.isfinite(dbac) or np.sign(dpx) == np.sign(dbac)
    ok = corte <= 5 and lim <= 5 and bool(mesma) and rec <= 30
    return {'cand': k, 'ok': bool(ok), 'corte': corte, 'lim': lim, 'rec': rec, 'dpx': dpx, 'dbac': dbac, 'mesma': bool(mesma)}


def parte_m():
    d = pd.read_csv(os.path.join(E6.PIX, 'pixel_mes_2026.csv'))
    a = pd.read_csv(os.path.join(E6.PIX, 'amostra.csv'))[['id', 'regiao']].drop_duplicates('id')
    d = preparar_m(d.merge(a, on='id', how='left'))
    bac = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'd33_bacias_2026.csv'))
    dbac = {r: float((bac[bac.regiao_ibge == r].vies_M2 - bac[bac.regiao_ibge == r].vies_M0).median()) for r in REG}
    esc = dict(zip(a.id, E6.dividir(a.regiao.to_numpy())))
    d['metade'] = np.where(d.id.map(esc), 'escolha', 'conferência')
    cands = {'M2gNS': {r: ('M2g' if r in ('Norte', 'Sul') else 'M0') for r in REG},
             'M2pm': {r: 'M2pm' for r in REG}, 'M2s': {r: 'M2s' for r in REG}, 'M2g (emenda 6)': {r: 'M2g' for r in REG}}
    # composto por região na metade de escolha
    ge = d[d.metade == 'escolha']
    reg7 = {}
    for r in REG:
        for k in ('M2g', 'M2s', 'M2pm', 'M0'):
            if conferir_regiao(ge[ge.regiao == r], k, dbac[r])['ok']:
                reg7[r] = k
                break
    cands['M7reg'] = reg7
    L = ['## M7. Escoamento na grade (922 pixels de 2026, metades da emenda 6)', '',
         'Conferências por região: (a) volume cortado ≤ 5%; (b) pixel-meses no limite do modelo ≤ 5%; (c) direção da '
         'mudança igual à das bacias de 2026 (M2 − M0); (d) recuados ≤ 30% (pixels no M2g; pixel-meses no M2pm). Região no '
         'M0 = sem mudança. M7reg (melhor por região na escolha, ordem M2g, M2s, M2pm, M0): '
         + ', '.join(f'{r}: {k}' for r, k in reg7.items()) + '.', '',
         '| Candidato | Metade | Região | Usa | Recuados | Volume cortado | No limite | Mudança mediana (mm/mês) | Bacias 2026 (pontos de viés) | Mesma direção? | Passa? |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    linhas, resumo = [], []
    for nome, mapa in cands.items():
        ok_c = True
        for metade in ('escolha', 'conferência'):
            gm = d[d.metade == metade]
            for r in REG:
                c = conferir_regiao(gm[gm.regiao == r], mapa[r], dbac[r])
                ok_c &= c['ok']
                linhas.append({'candidato': nome, 'metade': metade, 'regiao': r, **c})
                L.append(f"| {nome} | {metade} | {r} | {c['cand']} | {f(c['rec'], 0)}% | {f(c['corte'])}% | {f(c['lim'])}% | "
                         f"{f(c['dpx'], 1, True)} | {f(c['dbac'], 1, True)} | "
                         f"{'—' if c['mesma'] is None else ('sim' if c['mesma'] else 'não')} | {'sim' if c['ok'] else 'não'} |")
        n_m2 = sum(1 for r in REG if mapa[r] != 'M0')
        vol = sum(x['corte'] for x in linhas if x['candidato'] == nome)
        resumo.append((nome, ok_c, n_m2, vol, mapa))
    pd.DataFrame(linhas).to_csv(os.path.join(SAIDA, 'E7_M.csv'), index=False)
    passam = [x for x in resumo if x[1] and x[2] > 0]
    L += ['', '| Candidato | Passa nas duas metades? | Regiões com M2 (alguma forma) |', '|---|---|---|']
    L += [f'| {n} | {"sim" if ok else "não"} | {k} ({", ".join(r + ": " + mp[r] for r in REG if mp[r] != "M0") or "nenhuma"}) |'
          for n, ok, k, _, mp in resumo]
    if passam:
        best = sorted(passam, key=lambda x: (-x[2], x[3]))[0]
        dec = f'**Passa: {best[0]}** (' + ', '.join(f'{r}: {best[4][r]}' for r in REG) + '). Pode ir ao SAB_SIM numa rodada própria.'
    else:
        dec = '**Nenhum candidato passa nas duas metades: na grade fica o M0.**'
    L += ['', f'**Decisão M7 (regra fixada antes):** {dec}', '',
          'Ressalva: a grade só confere a física e a direção; a melhora contra a vazão vem das bacias (M2r, emenda 5).', '']
    return L, dec


# ================================================================ U7
def vies_rcm(t, col):
    x = t[t.smap3.notna() & t[col].notna()]
    e = x[col] - x.smap3
    g = e.groupby([x.regiao, x.clima, x.mes])
    b = g.mean()[g.size() >= 30]
    return b, E6.vies_regiao_mes(t, col)


def aplicar_rcm(t, col, b3, b2):
    k3 = pd.MultiIndex.from_arrays([t.regiao, t.clima, t.mes])
    k2 = pd.MultiIndex.from_arrays([t.regiao, t.mes])
    v3 = b3.reindex(k3).to_numpy()
    v2 = b2.reindex(k2).fillna(0).to_numpy()
    v = np.where(np.isfinite(v3), v3, v2)
    return np.clip(t[col].to_numpy() - v, 0.02, t.porosidade.to_numpy())


def parte_u():
    t = E6.carregar_u()
    p = t.drop_duplicates('ponto')[['ponto', 'regiao', 'clima', 'porosidade']]
    esc_p = dict(zip(p.ponto, E6.dividir(p.regiao.to_numpy())))
    t['esc'] = t.ponto.map(esc_p)
    t['U0'] = t.sm5
    fases = {'escolha': (t.esc & (t.ano == 2024), t.esc & (t.ano == 2025)),
             'conferência': (t.esc & t.ano.isin([2024, 2025]), ~t.esc & (t.ano == 2026))}
    L = ['## U7. Umidade do solo 0–5 cm contra o SMAP L3 (metades e anos da emenda 6)', '',
         '| Candidato | Metade | Veredito D35 (|viés|) | |viés| mediano U0 → cand. | ubRMSE mediano U0 → cand. | r anomalias | Passa? |',
         '|---|---|---|---|---|---|---|']
    res, quad = {}, []
    for fase, (cal, tes) in fases.items():
        tc, tt = t[cal], t[tes].copy()
        b2 = E6.vies_regiao_mes(tc, 'U0')
        tt['U0b'] = E6.aplicar_vies(tt, 'U0', b2)
        tt['U0b50'] = E6.aplicar_vies(tt, 'U0', b2 * 0.5)
        b3, _ = vies_rcm(tc, 'U0')
        tt['U0bc'] = aplicar_rcm(tt, 'U0', b3, b2)
        for cand in ('U0b', 'U0b50', 'U0bc'):
            q, r0, r1, w = E6.avaliar(tt, cand, p)
            a, vetos, _, txt = D.veredito(q, '|viés| m³/m³')
            ok = bool(a and not len(vetos) and r1 >= r0 - 0.02)
            res.setdefault(cand, {})[fase] = (ok, float(np.nanmedian(w.ub_d)))
            q.assign(teste=cand, metade=fase).to_csv(os.path.join(SAIDA, f'E7_U_{cand}_{fase[:4]}.csv'), index=False)
            quad.append((cand, fase, txt, q))
            L.append(f'| {cand} | {fase} | {txt} | {np.nanmedian(w.av_a):.3f} → {np.nanmedian(w.av_d):.3f} | '
                     f'{np.nanmedian(w.ub_a):.3f} → {np.nanmedian(w.ub_d):.3f} | {r0:.3f} → {r1:.3f} | {"sim" if ok else "não"} |')
    ordem = ('U0b', 'U0b50', 'U0bc')
    passam = [(res[c]['conferência'][1], c) for c in ordem if res[c]['escolha'][0] and res[c]['conferência'][0]]
    if passam:
        mel = min(passam)[0]
        dec = f'**Entra o {next(c for c in ordem if c in [k for _, k in passam] and res[c]["conferência"][1] <= mel + 0.002)}.**'
    else:
        dec = '**Nenhum candidato passa nas duas metades: fica o U0.**'
    L += ['', f'**Decisão U7 (regra fixada antes; empate ≤ 0,002 → o mais simples, U0b, U0b50, U0bc):** {dec}', '']
    for cand, fase, txt, q in quad:
        if fase == 'conferência':
            L += [f'### {cand} (conferência)', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    return L, dec


# ================================================================ S7
def totais(etapa, fonte):
    x = pd.read_csv(os.path.join(CASC, etapa, f'estacoes_{fonte}_pr.csv'))
    return x.set_index('codigo')


def regioes_auto():
    a = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    return a.assign(codigo='a:' + a.codigo).set_index('codigo')


def abs_vies(e, s):
    return 100 * np.abs(s / e - 1)


def parte_s():
    ra = regioes_auto()
    out = {}
    for fonte in ('auto', 'ana'):
        e0, v8 = totais('E0', fonte), totais('V18S', fonte)
        x = e0[['e', 's', 'meses']].rename(columns={'s': 's17'}).join(v8[['s']].rename(columns={'s': 's18'}), how='inner')
        x = x[(x.e > 0) & (x.s17 > 0) & (x.s18 > 0)]
        x['regiao'] = 'Sul' if fonte == 'ana' else ra.regiao.reindex(x.index).to_numpy()
        out[fonte] = x[x.regiao == 'Sul'].copy()
    au = out['auto'].sort_index()
    esc = E6.dividir(au.regiao.to_numpy())
    lams = [0.0, 0.25, 0.5, 0.75, 1.0]

    def sl(x, lam):
        return x.s17 * (x.s18 / x.s17) ** lam
    L = ['## S7. Precipitação do Sul na V1.8: efeito do fator encolhido (λ)', '',
         f'Automáticas do Sul: {len(au)} (escolha {int(esc.sum())}, conferência {int((~esc).sum())}; sorteio da emenda 5 '
         f'aplicado à lista do Sul); ANA no Sul (independente): {len(out["ana"])}. s_λ = s_V1.7 × (s_V1.8 ÷ s_V1.7)^λ por '
         'estação (aproximação pelo total do período; λ = 1 é a V1.8, λ = 0 a V1.7).', '',
         '| λ | Escolha: |viés| mediano | Escolha: viés do total | Conferência (automáticas): |viés| mediano | ANA: |viés| mediano | ANA: viés do total |',
         '|---|---|---|---|---|---|']
    ae, ac, an = au[esc], au[~esc], out['ana']
    tab = []
    for lam in lams:
        row = {'lambda': lam,
               'esc_abs': float(np.median(abs_vies(ae.e, sl(ae, lam)))), 'esc_vies': float(100 * (sl(ae, lam).sum() / ae.e.sum() - 1)),
               'conf_abs': float(np.median(abs_vies(ac.e, sl(ac, lam)))), 'conf_vies': float(100 * (sl(ac, lam).sum() / ac.e.sum() - 1)),
               'ana_abs': float(np.median(abs_vies(an.e, sl(an, lam)))), 'ana_vies': float(100 * (sl(an, lam).sum() / an.e.sum() - 1)),
               'esc_mm': float(sl(ae, lam).sum() / ae.meses.sum()), 'esc_obs_mm': float(ae.e.sum() / ae.meses.sum())}
        tab.append(row)
        L.append(f"| {lam:.2f} | {row['esc_abs']:.1f}% | {row['esc_vies']:+.1f}% | {row['conf_abs']:.1f}% | "
                 f"{row['ana_abs']:.1f}% | {row['ana_vies']:+.1f}% |")
    T = pd.DataFrame(tab)
    T.to_csv(os.path.join(SAIDA, 'E7_S_lambda.csv'), index=False)
    lam_e = float(T.sort_values(['esc_abs', 'lambda'], ascending=[True, False]).iloc[0]['lambda'])
    # conferência contra a V1.8 (λ = 1)
    L += ['', f'λ escolhido na metade de escolha (menor |viés| mediano): **{lam_e:.2f}**.', '',
          '| Conferência | n | |viés| mediano V1.8 → λ escolhido (pontos) | Mudança (IC 95%) | Situação |', '|---|---|---|---|---|']
    sits = []
    for nome, x in (('automáticas (outra metade)', ac), ('ANA no Sul (independente)', an)):
        a0, a1 = abs_vies(x.e, x.s18).to_numpy(), abs_vies(x.e, sl(x, lam_e)).to_numpy()
        mud, lo, hi = D.ic_dif_medianas(a0, a1)
        sit = D.julgar(mud, lo, hi, 3.0, True, len(x))
        sits.append(sit)
        L.append(f'| {nome} | {len(x)} | {np.median(a0):.1f}% → {np.median(a1):.1f}% | {mud:+.1f} ({lo:+.1f} a {hi:+.1f}) | {sit} |')
    # leitura: convencionais do Sul (D25, diário, não independentes)
    d = pd.read_csv(os.path.join(PESQ, 'resultados_d25', 'estacao_dia.csv.gz'))
    c = d[(d.variavel == 'chuva') & (d.regiao == 'Sul')].dropna(subset=['estacao'])
    lin = []
    for lam in lams:
        s = c.V17 * np.where(c.V17 > 0, (c.V18S / c.V17.where(c.V17 > 0, 1)) ** lam, 1.0)
        g = c.assign(s=s).groupby('codigo')[['estacao', 's']].sum()
        g = g[g.estacao > 0]
        lin.append(f'{lam:.2f}: {np.median(abs_vies(g.estacao, g.s)):.1f}% (viés do total {100 * (g.s.sum() / g.estacao.sum() - 1):+.1f}%)')
    L += ['', f'Leitura (convencionais do Sul, D25, {c.codigo.nunique()} estações, diário exato, não independentes): |viés| mediano por λ: '
          + '; '.join(lin) + '.', '']
    if lam_e < 1 and 'veto' not in sits and 'melhora' in sits:
        dec = f'**Entra λ = {lam_e:.2f} no Sul** (o fator da V1.8 no Sul com o efeito encolhido).'
    elif lam_e == 1:
        dec = '**A escolha fica na própria V1.8 (λ = 1): fica a V1.8 com aviso no Sul.**'
    else:
        dec = f'**λ = {lam_e:.2f} não se confirma (situações: {", ".join(sits)}): fica a V1.8 com aviso no Sul.**'
    L += [f'**Decisão S7 (regra fixada antes):** {dec}', '']
    return L, dec


# ================================================================ W7
def kge_cv(o, s):
    o, s = np.asarray(o, float), np.asarray(s, float)
    ok = np.isfinite(o) & np.isfinite(s)
    o, s = o[ok], s[ok]
    if len(o) < 6 or o.std() == 0 or s.std() == 0 or o.mean() == 0 or s.mean() == 0:
        return np.nan
    r = np.corrcoef(o, s)[0, 1]
    b = s.mean() / o.mean()
    g = (s.std() / s.mean()) / (o.std() / o.mean())
    return 1 - np.sqrt((r - 1) ** 2 + (b - 1) ** 2 + (g - 1) ** 2)


def metr_w(x, col):
    """x: codigo, data, regiao, estacao, col (diário). Métricas mensais por estação (≥ 20 dias no mês, ≥ 6 meses)."""
    y = x.dropna(subset=['estacao', col])
    g = y.groupby(['codigo', y.data.dt.month])
    m = g[['estacao', col]].mean()[(g.size() >= 20).to_numpy()].reset_index()
    rows = []
    for k, h in m.groupby('codigo'):
        if len(h) < 6:
            continue
        rows.append({'codigo': k, 'vies': 100 * abs(h[col].sum() / h.estacao.sum() - 1), 'kge': kge_cv(h.estacao, h[col])})
    pm = pd.DataFrame(rows).set_index('codigo')
    return pm, kge_cv(m.estacao, m[col]), kge_cv(y.estacao, y[col])


def parte_w():
    d = pd.read_csv(os.path.join(PESQ, 'resultados_d25', 'estacao_dia.csv.gz'), parse_dates=['data'])
    w = d[d.variavel == 'u2'].copy()
    est = w.drop_duplicates('codigo').sort_values('codigo')[['codigo', 'regiao']]
    esc = dict(zip(est.codigo, E6.dividir(est.regiao.to_numpy())))
    w['esc'] = w.codigo.map(esc)
    w['mes'] = w.data.dt.month
    # Wa: Nordeste, mesma mudança média por estação-mês da V1.8, variabilidade da V1.7 (não usa a estação)
    dlt = (w.V17 - w.V18S).groupby([w.codigo, w.mes]).transform('mean')
    w['Wa'] = np.where(w.regiao == 'Nordeste', (w.V17 - dlt).clip(lower=0), w.V18S)

    def ajustar(sub):
        fat, adi = {}, {}
        for r in REG:
            if r == 'Nordeste':
                continue
            h = sub[(sub.regiao == r)].dropna(subset=['estacao', 'V18S'])
            if not len(h):
                continue
            b = h.V18S.sum() / h.estacao.sum() - 1
            if abs(b) > 0.10:
                fat[r] = h.estacao.sum() / h.V18S.sum()
                adi[r] = (h.V18S - h.estacao).mean()
        return fat, adi
    fat, adi = ajustar(w[w.esc])
    w['Wr'] = w.V18S * w.regiao.map(fat).fillna(1.0)
    w['Wra'] = (w.V18S - w.regiao.map(adi).fillna(0.0)).clip(lower=0)
    wc = w[~w.esc]
    p0, k0c, k0d = metr_w(wc, 'V18S')
    p17, k17c, k17d = metr_w(wc, 'V17')
    L = ['## W7. Velocidade do vento a 2 m na V1.8 (convencionais do D25, 2026, metades por região)', '',
         'Fatores da metade de escolha (Σ estação ÷ Σ SAB, regiões fora do Nordeste com viés > 10%): '
         + (', '.join(f'{r} × {v:.3f} (aditivo {-adi[r]:+.2f} m/s)' for r, v in fat.items()) or 'nenhum') + '.', '',
         f'Leitura do achado (conferência): KGE mensal do conjunto V1.7 {k17c:.2f} → V1.8 {k0c:.2f}; KGE mensal mediano por '
         f'estação V1.7 {p17.kge.median():.2f} → V1.8 {p0.kge.median():.2f}.', '',
         '| Candidato | |viés| mediano W0 → cand. | KGE mensal mediano W0 → cand. | KGE do conjunto mensal (W0 → cand.) | KGE do conjunto diário | Veredito D35 | Passa? |',
         '|---|---|---|---|---|---|---|']
    res = []
    quad = []
    for k in ('Wa', 'Wr', 'Wra'):
        pk, kc, kd = metr_w(wc, k)
        b = p0.join(pk, lsuffix='_a', rsuffix='_d', how='inner').join(est.set_index('codigo'))
        b['clima'] = 'todos'
        q = D.quadro(b.reset_index(), [('|viés| %', 'vies_a', 'vies_d', 3.0, True), ('KGE', 'kge_a', 'kge_d', 0.05, False)], ['regiao'])
        a, vetos, _, txt = D.veredito(q, '|viés| %')
        ok = bool(a and not len(vetos))
        res.append((ok, float(np.nanmedian(pk.kge)), k))
        quad.append((k, txt, q))
        q.assign(teste=k).to_csv(os.path.join(SAIDA, f'E7_W_{k}.csv'), index=False)
        L.append(f'| {k} | {p0.vies.median():.1f}% → {pk.vies.median():.1f}% | {p0.kge.median():.2f} → {pk.kge.median():.2f} | '
                 f'{k0c:.2f} → {kc:.2f} | {k0d:.2f} → {kd:.2f} | {txt} | {"sim" if ok else "não"} |')
    # sensibilidade temporal: fator de jan–jun da escolha aplicado a jul–nov da conferência
    fat_t, _ = ajustar(w[w.esc & (w.mes <= 6)])
    wt = wc[wc.mes >= 7].copy()
    wt['Wr_t'] = wt.V18S * wt.regiao.map(fat_t).fillna(1.0)
    sens = []
    for r in fat_t:
        h = wt[wt.regiao == r].dropna(subset=['estacao'])
        sens.append(f'{r}: viés V1.8 {100 * (h.V18S.sum() / h.estacao.sum() - 1):+.1f}% → Wr {100 * (h.Wr_t.sum() / h.estacao.sum() - 1):+.1f}%')
    L += ['', 'Sensibilidade temporal (fator de jan–jun na escolha, medido em jul–nov na conferência): ' + ('; '.join(sens) or '—') + '.', '']
    passam = [(kg, k) for ok, kg, k in res if ok]
    dec = (f'**Passa: {max(passam)[1]}** (mudança do motor fora do Nordeste em 2026+: pede "pode" próprio).' if passam
           else '**Nenhum candidato passa: fica a V1.8 (W0).**')
    L += [f'**Decisão W7 (regra fixada antes):** {dec}', '']
    for k, txt, q in quad:
        L += [f'### {k} (conferência)', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    return L, dec


# ================================================================ Q7
def dist_km(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dl = np.radians(lon2 - lon1)
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def marcar(x):
    """x: codigo (índice), lat, lon, r (ln SAB ÷ estação). Marca |r − mediana das 5 vizinhas ≤ 150 km| > ln 2."""
    lat, lon, r = x.lat.to_numpy(), x.lon.to_numpy(), x.r.to_numpy()
    mk, dv, nv = [], [], []
    for i in range(len(x)):
        dd = dist_km(lat[i], lon[i], lat, lon)
        dd[i] = np.inf
        viz = np.argsort(dd)[:5]
        viz = viz[dd[viz] <= 150]
        nv.append(len(viz))
        if len(viz) < 3:
            mk.append(None)
            dv.append(np.nan)
            continue
        dlt = r[i] - np.median(r[viz])
        dv.append(dlt)
        mk.append(bool(abs(dlt) > np.log(2)))
    return x.assign(marcada=mk, desvio=dv, vizinhas=nv)


def parte_q():
    ra = regioes_auto()
    inv = pd.read_csv(os.path.join(PESQ, 'resultados_decisiva', 'd5', 'inventario.csv'), dtype={'codigo': str})
    inv = inv.assign(codigo='n:' + inv.codigo).drop_duplicates('codigo').set_index('codigo')
    L = ['## Q7. Controle de qualidade das estações (vizinhas da mesma rede, V1.7)', '',
         'Marcada: |ln(SAB ÷ estação) − mediana das 5 vizinhas a ≤ 150 km| > ln 2. Com < 3 vizinhas, não julgada. '
         'Convencionais sem coordenadas no repositório: não julgadas.', '']
    tops, todas = [], []
    for fonte, coord, nome in (('auto', ra, 'automáticas'), ('ana', inv, 'ANA no Sul')):
        e0, v8 = totais('E0', fonte), totais('V18S', fonte)
        x = e0[['e', 's', 'meses']].rename(columns={'s': 's17'}).join(v8[['s']].rename(columns={'s': 's18'}), how='inner')
        x = x[(x.e > 0) & (x.s17 > 0)].join(coord[['lat', 'lon']], how='inner')
        x['regiao'] = 'Sul' if fonte == 'ana' else ra.regiao.reindex(x.index).to_numpy()
        x['r'] = np.log(x.s17 / x.e)
        x = marcar(x)
        x['a17'], x['a18'] = abs_vies(x.e, x.s17), abs_vies(x.e, x.s18)
        x['piora'] = x.a18 - x.a17
        x['fonte'] = nome
        todas.append(x)
        nm = int((x.marcada == True).sum())  # noqa: E712
        nj = int(x.marcada.notna().sum())
        L += [f'### {nome}: {len(x)} estações, {nj} julgadas, **{nm} marcadas**', '',
              '| Estação | Região | Estação (mm) | V1.7 (mm) | V1.8 (mm) | Piora do |viés| (pontos) | Vizinhas | Desvio (ln) | Marcada? | Recuo no pixel? |',
              '|---|---|---|---|---|---|---|---|---|---|']
        top = x.sort_values('piora', ascending=False).head(10)
        for cod, g in top.iterrows():
            ok_nm = x[(x.marcada != True) & (x.piora > 3)]  # noqa: E712
            dd = dist_km(g.lat, g.lon, ok_nm.lat.to_numpy(), ok_nm.lon.to_numpy())
            rec = (g.marcada is not True) and g.piora > 3 and (dd <= 50).sum() >= 2
            L.append(f'| {cod} | {g.regiao} | {g.e:.0f} | {g.s17:.0f} | {g.s18:.0f} | {g.piora:+.1f} | {g.vizinhas} | '
                     f'{f(g.desvio, 2, True)} | {"—" if g.marcada is None else ("sim" if g.marcada else "não")} | {"sim" if rec else "não"} |')
            tops.append(cod)
        L.append('')
    T = pd.concat(todas)
    T.drop(columns=['r']).to_csv(os.path.join(SAIDA, 'E7_Q_estacoes.csv'))
    # quadros V1.7 → V1.8 sem as marcadas
    L += ['### V1.7 → V1.8 por região, com e sem as estações marcadas (|viés| mediano por estação)', '',
          '| Rede | Região | n (todas) | V1.7 → V1.8 (todas) | n (sem marcadas) | V1.7 → V1.8 (sem marcadas) |', '|---|---|---|---|---|---|']
    for nome, x in T.groupby('fonte'):
        for r in ['Brasil'] + REG:
            g = x if r == 'Brasil' else x[x.regiao == r]
            if not len(g):
                continue
            h = g[g.marcada != True]  # noqa: E712
            L.append(f'| {nome} | {r} | {len(g)} | {g.a17.median():.1f}% → {g.a18.median():.1f}% | {len(h)} | '
                     f'{h.a17.median():.1f}% → {h.a18.median():.1f}% |')
    nm = int((T.marcada == True).sum())  # noqa: E712
    dec = (f'**{nm} estações marcadas saem das medidas (não da grade).** Nenhum recuo de pixel fica indicado onde a coluna '
           '"Recuo no pixel?" diz "não".')
    L += ['', f'**Decisão Q7 (regra fixada antes):** {dec}', '']
    return L, dec


# ================================================================ testes sintéticos
def sintetico():
    d = pd.DataFrame({'id': [1] * 10 + [2] * 10, 'chuva': [100.0] * 20, 'm0_total': [10.0] * 20,
                      'ln_fator': [0.1] * 10 + [np.log(4)] * 3 + [0.1] * 7, 'regiao': ['Sul'] * 20})
    g = preparar_m(d)
    assert g[g.id == 2].M2g_rec.all() and not g[g.id == 1].M2g_rec.any()
    assert g[g.id == 2].M2pm_rec.sum() == 3 and np.allclose(g[g.id == 2].M2pm.iloc[:3], 10.0)
    assert np.allclose(g.M2s.iloc[0], 10 * np.exp(0.05))
    c = conferir_regiao(g[g.id == 1], 'M2pm', 5.0)
    assert c['ok'] and c['rec'] == 0
    x = pd.DataFrame({'lat': [0, 0.1, 0.2, 0.3, 0.4], 'lon': [0] * 5, 'r': [0, 0.05, -0.05, 0.02, 1.5]})
    mk = marcar(x)
    assert mk.marcada.iloc[4] and not mk.marcada.iloc[0]
    assert abs(kge_cv([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6]) - 1) < 1e-9
    print('sintético da emenda 7 local (M2pm, M2s, M2g, marcação, KGE): ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('E7_SINTETICO') != '1':
        partes = (sys.argv[1] if len(sys.argv) > 1 else 'MUSWQ').upper()
        L = [f'# Emenda 7 do D35, itens locais (M7, U7, S7, W7, Q7) ({agora()}, Brasília)', '',
             'Regras fixadas antes de rodar (emenda 7, commit 67fec45). Sem Earth Engine; nada gravado em asset.', '']
        decs = []
        for k, fn in (('M', parte_m), ('U', parte_u), ('S', parte_s), ('W', parte_w), ('Q', parte_q)):
            if k in partes:
                Lk, dk = fn()
                L += Lk
                decs.append((k, dk))
        L[4:4] = ['## Decisões', ''] + [f'- **{k}7:** {dk}' for k, dk in decs] + ['']
        open(os.path.join(SAIDA, 'E7_LOCAL.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        print('\n'.join(L), flush=True)
