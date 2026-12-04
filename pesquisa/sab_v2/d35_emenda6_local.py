# EMENDA 6 DO D35, ITENS M6 E U6 (sem Earth Engine; regras fixadas antes em pesquisa/PROTOCOLO_D35_EVIDENCIAS.md).
# Pedido do responsável (04/12/2026, 07h11 e 07h13): "Daria para aceitar as correções e tentar ajustar os pontos que
# pioraram ou não melhoraram?" e "Faça todos os testes possíveis e vamos analisar os resultados".
#   M6: M2g = M2 limitado à precipitação do mês + recuo para o M0 no pixel inteiro (> 20% dos meses no limite ou cortado),
#       nos 922 pixels de 2026 do m2_pixels; conferências (a)–(d) em cada metade dos pixels.
#   U6: U0Tn (teto na porosidade só no Norte), U0b (viés SAB − SMAP L3 por região × mês tirado), U0Tnb (os dois),
#       contra o SMAP L3; escolha = metade dos pontos, 2025 (viés de 2024); conferência = outra metade, 2026 (viés de 2024–2025).
# Saídas: pesquisa/resultados_sab_v2/E6_M2G.md, E6_U.md e os CSV E6_M2G_*.csv, E6_U_*.csv. Nada é gravado em asset.
#     python pesquisa/sab_v2/d35_emenda6_local.py [M|U]        (E6_SINTETICO=1: só os testes sintéticos)
import glob
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(PESQ, 'cascata'))
import d35_sab_v2 as D  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
PIX = os.path.join(SAIDA, 'm2_pixels')
R13 = os.path.join(PESQ, 'resultados_d13')
SEMENTE_DIV = 20261204
LIM_LN = np.log(4)
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
BRT = timezone(timedelta(hours=-3))
UF_REG = {'ACRE': 'Norte', 'AMAPA': 'Norte', 'AMAZONAS': 'Norte', 'PARA': 'Norte', 'RONDONIA': 'Norte',
          'RORAIMA': 'Norte', 'TOCANTINS': 'Norte', 'ALAGOAS': 'Nordeste', 'BAHIA': 'Nordeste', 'CEARA': 'Nordeste',
          'MARANHAO': 'Nordeste', 'PARAIBA': 'Nordeste', 'PERNAMBUCO': 'Nordeste', 'PIAUI': 'Nordeste',
          'RIO GRANDE DO NORTE': 'Nordeste', 'SERGIPE': 'Nordeste', 'DISTRITO FEDERAL': 'Centro-Oeste',
          'GOIAS': 'Centro-Oeste', 'MATO GROSSO': 'Centro-Oeste', 'MATO GROSSO DO SUL': 'Centro-Oeste',
          'ESPIRITO SANTO': 'Sudeste', 'MINAS GERAIS': 'Sudeste', 'RIO DE JANEIRO': 'Sudeste', 'SAO PAULO': 'Sudeste',
          'PARANA': 'Sul', 'RIO GRANDE DO SUL': 'Sul', 'SANTA CATARINA': 'Sul'}


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


def dividir(regs, semente=SEMENTE_DIV):
    """True = metade de escolha; sorteio dentro de cada região (o mesmo da emenda 5)."""
    rng = np.random.default_rng(semente)
    esc = np.zeros(len(regs), bool)
    for r in np.unique(regs):
        i = np.flatnonzero(regs == r)
        rng.shuffle(i)
        esc[i[:len(i) // 2]] = True
    return esc


# ================================================================ M6
def m2g(d, lim_frac=0.20):
    """d: pixel-mês com chuva, m0_total, ln_fator. Devolve d com m2u (sem corte), m2g, precisou, recuo (do pixel)."""
    d = d.copy()
    d['m2u'] = d.m0_total * np.exp(d.ln_fator)
    p = d.chuva.clip(lower=0)
    d['precisou'] = d.m2u > p
    d['no_lim'] = np.abs(d.ln_fator) >= LIM_LN - 1e-9
    frac = (d.precisou | d.no_lim).groupby(d.id).mean()
    d['recuo'] = d.id.map(frac > lim_frac)
    d['m2g'] = np.where(d.recuo, d.m0_total, np.minimum(d.m2u, p))
    return d


def conferir_m6(d, bac):
    """Conferências (a)–(d) da emenda 6 numa metade. Devolve (ok, linhas, regiões no M0)."""
    ok, L, reg_m0 = True, [], []
    for r in REG:
        g = d[d.regiao == r]
        if not len(g):
            continue
        prec = 100 * g.groupby('id').recuo.first().mean()
        if prec > 30:
            reg_m0.append(r)
            L.append({'regiao': r, 'pixels': g.id.nunique(), 'recuados_%': prec, 'decisao': 'região no M0 (d)'})
            continue
        k = g[~g.recuo]
        corte = 100 * (k.m2u - k.m2g).sum() / max(k.m2u.sum(), 1e-9)
        lim = 100 * k.no_lim.mean()
        dpx = float((g.m2g - g.m0_total).median())
        b = bac[bac.regiao_ibge == r]
        dbac = float((b.vies_M2 - b.vies_M0).median()) if len(b) else np.nan
        mesma = (abs(dpx) < 0.5 and abs(dbac) < 1) or not np.isfinite(dbac) or np.sign(dpx) == np.sign(dbac)
        okr = corte <= 5 and lim <= 5 and bool(mesma)
        ok &= okr
        L.append({'regiao': r, 'pixels': g.id.nunique(), 'recuados_%': prec, 'corte_volume_%': corte, 'no_limite_%': lim,
                  'm0_mediana': float(g.m0_total.median()), 'm2g_mediana': float(g.m2g.median()),
                  'mudanca_px': dpx, 'bacias_2026': dbac, 'mesma_direcao': bool(mesma),
                  'decisao': 'passa' if okr else 'não passa'})
    return ok, pd.DataFrame(L), reg_m0


def parte_m():
    d = pd.read_csv(os.path.join(PIX, 'pixel_mes_2026.csv'))
    a = pd.read_csv(os.path.join(PIX, 'amostra.csv'))[['id', 'regiao']]
    d = m2g(d.merge(a, on='id', how='left'))
    bac = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'd33_bacias_2026.csv'))
    px = a.drop_duplicates('id')
    esc = dict(zip(px.id, dividir(px.regiao.to_numpy())))
    d['metade'] = np.where(d.id.map(esc), 'escolha', 'conferência')
    L = [f'# Emenda 6 do D35, item M6: M2g nos pixels da grade, 2026 ({agora()}, Brasília)', '',
         f'{d.id.nunique()} pixels, {len(d)} pixel-meses (`m2_pixels/pixel_mes_2026.csv`, sem Earth Engine). M2g = M2 '
         'limitado à precipitação do mês; recuo para o M0 no pixel inteiro quando o M2 precisou do limite ou ficou no '
         'limite do modelo em mais de 20% dos meses. Regras fixadas antes (emenda 6).', '',
         '## Antes (o que o m2_pixels mediu) e a física do próprio M0', '',
         f'- M2 sem limite > precipitação: {100 * d.precisou.mean():.1f}% dos pixel-meses; no limite do modelo: '
         f'{100 * d.no_lim.mean():.1f}%.',
         f'- **M0 (atual) > precipitação: {100 * (d.m0_total > d.chuva.clip(lower=0)).mean():.1f}% dos pixel-meses** '
         '(o escoamento atual também passa da precipitação do mês em parte dos casos; o mês pode receber água do anterior).', '']
    okt = True
    regs_m0 = set()
    for nome in ('escolha', 'conferência'):
        ok, q, rm = conferir_m6(d[d.metade == nome], bac)
        okt &= ok
        regs_m0 |= set(rm)
        q.to_csv(os.path.join(SAIDA, f'E6_M2G_{nome[:4]}.csv'), index=False)
        L += [f'## Metade de {nome}: {"passa" if ok else "não passa"}', '',
              '| Região | Pixels | Recuados | Volume cortado | No limite | M0 (mediana) | M2g (mediana) | M2g − M0 | Bacias 2026 (M2 − M0, viés %) | Mesma direção? | Decisão |',
              '|---|---|---|---|---|---|---|---|---|---|---|']
        for r in q.itertuples():
            if 'corte_volume_%' in q.columns and pd.notna(getattr(r, '_4', np.nan)):
                pass
            g = r._asdict()
            if g.get('corte_volume_%') is None or pd.isna(g.get('corte_volume_%')):
                L.append(f"| {g['regiao']} | {g['pixels']} | {g['recuados_%']:.0f}% | - | - | - | - | - | - | - | {g['decisao']} |")
            else:
                L.append(f"| {g['regiao']} | {g['pixels']} | {g['recuados_%']:.0f}% | {g['corte_volume_%']:.1f}% | "
                         f"{g['no_limite_%']:.1f}% | {g['m0_mediana']:.1f} | {g['m2g_mediana']:.1f} | {g['mudanca_px']:+.1f} | "
                         f"{g['bacias_2026']:+.1f} | {'sim' if g['mesma_direcao'] else 'não'} | {g['decisao']} |")
        L.append('')
    # visão por região na amostra inteira (só leitura)
    pr = d.groupby('regiao').agg(pixels=('id', 'nunique'), recuados=('recuo', 'mean'))
    L += ['## Amostra inteira (só leitura)', '', '| Região | Pixels | Pixels recuados |', '|---|---|---|']
    for r in REG:
        if r in pr.index:
            px_r = d[d.regiao == r].groupby('id').recuo.first()
            L.append(f'| {r} | {px_r.size} | {100 * px_r.mean():.0f}% |')
    dec = ('**Passa nas duas metades: o M2g pode ir ao SAB_SIM numa rodada própria** (área de teste)' if okt and not regs_m0
           else ('**Passa fora de ' + ', '.join(sorted(regs_m0)) + ' (essas regiões ficam no M0)**' if okt
                 else '**Não passa: na grade fica o M0.**'))
    L += ['', f'**Decisão M6 (regra fixada antes):** {dec}', '']
    d[['id', 'regiao', 'metade', 'ano', 'mes', 'chuva', 'm0_total', 'm2u', 'm2g', 'precisou', 'no_lim', 'recuo']] \
        .round(4).to_csv(os.path.join(SAIDA, 'E6_M2G_pixel_mes.csv'), index=False)
    open(os.path.join(SAIDA, 'E6_M2G.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


# ================================================================ U6
def pontos():
    import unicodedata
    p = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    p['regiao'] = [UF_REG.get(unicodedata.normalize('NFKD', u).encode('ascii', 'ignore').decode().upper().strip())
                   for u in p.uf]
    s = pd.read_csv(os.path.join(R13, 'solo_pontos.csv'))
    sys.path.insert(0, os.path.join(PESQ, 'solo'))
    import d13_analise as A
    s['porosidade'] = A.porosidade(s.areia_0 / 100, s.argila_0 / 100)
    p = p.merge(s[['ponto', 'porosidade']], on='ponto', how='left')
    import estratos as X
    p['clima'] = X.estratos(p.lat.values, p.lon.values)['clima']
    return p[['ponto', 'regiao', 'clima', 'lat', 'lon', 'porosidade']]


def carregar_u():
    arqs = [os.path.join(R13, 'dias', f'{a}.csv.gz') for a in (2024, 2025, 2026)]
    d = pd.concat([pd.read_csv(a, usecols=['data', 'versao', 'ponto', 'sm5', 'smap3']) for a in arqs], ignore_index=True)
    d = d[~d.versao.astype(str).str.startswith('provisoria_gfs')]
    d['data'] = pd.to_datetime(d.data)
    d['ano'], d['mes'] = d.data.dt.year, d.data.dt.month
    return d.merge(pontos(), on='ponto', how='left')


def vies_regiao_mes(t, col):
    x = t[t.smap3.notna() & t[col].notna()]
    return (x[col] - x.smap3).groupby([x.regiao, x.mes]).mean()


def aplicar_vies(t, col, b):
    k = pd.MultiIndex.from_arrays([t.regiao, t.mes])
    v = t[col].to_numpy() - b.reindex(k).fillna(0).to_numpy()
    return np.clip(v, 0.02, t.porosidade.to_numpy())


def metricas_ponto(t, col):
    x = t[t.smap3.notna() & t[col].notna()].copy()
    cl = x.groupby(['ponto', 'mes'])[[col, 'smap3']].transform('mean')
    x['a'], x['b'], x['e'] = x[col] - cl[col], x.smap3 - cl.smap3, x[col] - x.smap3
    g = x.groupby('ponto')
    m = pd.DataFrame({'n': g.size(), 'vies': g.e.mean(), 'ub': g.e.std(ddof=0),
                      'r': g.apply(lambda h: h.a.corr(h.b), include_groups=False)})
    return m[m.n >= 30]


def avaliar(t, cand, p):
    """Quadro do D35 do candidato contra o U0 nos pontos de t."""
    b, c = metricas_ponto(t, 'U0'), metricas_ponto(t, cand)
    w = b.join(c, lsuffix='_a', rsuffix='_d', how='inner').join(p.set_index('ponto')[['regiao', 'clima']])
    w['av_a'], w['av_d'] = w.vies_a.abs(), w.vies_d.abs()
    q = D.quadro(w.reset_index(), [('|viés| m³/m³', 'av_a', 'av_d', 0.01, True),
                                   ('ubRMSE m³/m³', 'ub_a', 'ub_d', 0.005, True)], ['regiao', 'clima'])
    r0, r1 = float(np.nanmedian(w.r_a)), float(np.nanmedian(w.r_d))
    return q, r0, r1, w


def parte_u():
    t = carregar_u()
    p = t.drop_duplicates('ponto')[['ponto', 'regiao', 'clima', 'porosidade']]
    esc_p = dict(zip(p.ponto, dividir(p.regiao.to_numpy())))
    t['esc'] = t.ponto.map(esc_p)
    t['U0'] = t.sm5
    t['U0T'] = np.minimum(t.sm5, t.porosidade)
    t['U0Tn'] = np.where(t.regiao == 'Norte', t.U0T, t.U0)
    fases = {'escolha': (t.esc & (t.ano == 2024), t.esc & (t.ano == 2025)),
             'conferência': (t.esc & t.ano.isin([2024, 2025]), ~t.esc & (t.ano == 2026))}
    L = [f'# Emenda 6 do D35, item U6: umidade do solo contra o SMAP L3 ({agora()}, Brasília)', '',
         f'{p.ponto.nunique()} pontos do SMAP (metades por região, semente {SEMENTE_DIV}); escolha = metade de escolha em '
         '2025 (viés tirado com 2024); conferência = a outra metade em 2026 (viés de 2024–2025 da metade de escolha). '
         'SAB 0–5 cm × SMAP L3. Regras fixadas antes (emenda 6). Sem Earth Engine.', '']
    # leitura: viés SAB − SMAP por região, 2024–2026, todos os pontos
    x = t[t.smap3.notna()]
    vr = (x.U0 - x.smap3).groupby(x.regiao).mean()
    L += ['## Leitura: viés SAB − SMAP L3 por região (2024–2026, todos os pontos)', '',
          '| Região | Viés SAB − SMAP (m³/m³) | Viés SAB − GLDAS (emenda 5, 1961–2025) |', '|---|---|---|']
    gl = {'Norte': '+0,008', 'Nordeste': '−0,071', 'Centro-Oeste': '−0,070', 'Sudeste': '−0,073', 'Sul': '+0,002'}
    L += [f'| {r} | {vr.get(r, np.nan):+.3f} | {gl[r]} |' for r in REG]
    L += [f'| Brasil | {(x.U0 - x.smap3).mean():+.3f} | −0,037 |', '']
    res = {}
    for fase, (cal, tes) in fases.items():
        tc = t[cal]
        tt = t[tes].copy()
        tt['U0b'] = aplicar_vies(tt, 'U0', vies_regiao_mes(tc, 'U0'))
        tt['U0Tnb'] = aplicar_vies(tt, 'U0Tn', vies_regiao_mes(tc, 'U0Tn'))
        L += [f'## Metade de {fase}', '', '| Candidato | Métrica principal | Veredito D35 | r anomalias (Brasil) | Passa? |',
              '|---|---|---|---|---|']
        quad = []
        for cand, princ in (('U0Tn', 'ubRMSE m³/m³'), ('U0b', '|viés| m³/m³'), ('U0Tnb', '|viés| m³/m³')):
            q, r0, r1, w = avaliar(tt, cand, p)
            a, vetos, _, txt = D.veredito(q, princ)
            ok = bool(a and not len(vetos) and r1 >= r0 - 0.02)
            ub = float(np.nanmedian(w.ub_d))
            res.setdefault(cand, {})[fase] = (ok, ub)
            q.assign(teste=cand, metade=fase).to_csv(os.path.join(SAIDA, f'E6_U_{cand}_{fase[:4]}.csv'), index=False)
            quad.append((cand, txt, q))
            L.append(f'| {cand} | {princ} | {txt} | {r0:.3f} → {r1:.3f} | {"sim" if ok else "não"} |')
        L.append('')
        for cand, txt, q in quad:
            L += [f'### {cand} ({fase})', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    passam = [(res[c]['conferência'][1], c) for c in ('U0Tn', 'U0b', 'U0Tnb')
              if res[c]['escolha'][0] and res[c]['conferência'][0]]
    if passam:
        melhor = min(passam)[0]
        esc_c = next(c for c in ('U0Tn', 'U0b', 'U0Tnb') if c in [k for _, k in passam]
                     and res[c]['conferência'][1] <= melhor + 0.002)
        dec = f'**Entra o {esc_c}.**'
    else:
        dec = '**Nenhum candidato passa nas duas metades: fica o U0.**'
    L += [f'**Decisão U6 (regra fixada antes):** {dec}', '']
    open(os.path.join(SAIDA, 'E6_U.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


# ================================================================ testes sintéticos
def sintetico():
    d = pd.DataFrame({'id': [1] * 10 + [2] * 10, 'chuva': [100.0] * 20, 'm0_total': [10.0] * 20,
                      'ln_fator': [0.1] * 10 + [np.log(4)] * 3 + [0.1] * 7})
    g = m2g(d)
    assert not g[g.id == 1].recuo.any() and g[g.id == 2].recuo.all(), 'recuo do pixel com > 20% no limite'
    assert np.allclose(g[g.id == 2].m2g, 10.0) and np.allclose(g[g.id == 1].m2g, 10 * np.exp(0.1))
    d2 = pd.DataFrame({'id': [3] * 10, 'chuva': [5.0] + [100.0] * 9, 'm0_total': [10.0] * 10, 'ln_fator': [0.0] * 10})
    g2 = m2g(d2)
    assert g2.m2g.iloc[0] == 5.0 and not g2.recuo.any(), 'limite na precipitação sem recuo (10% dos meses)'
    t = pd.DataFrame({'regiao': ['Sul'] * 4, 'mes': [1, 1, 2, 2], 'U0': [0.30, 0.32, 0.25, 0.27],
                      'smap3': [0.25, 0.27, 0.25, 0.27], 'porosidade': [0.45] * 4})
    b = vies_regiao_mes(t, 'U0')
    v = aplicar_vies(t, 'U0', b)
    assert np.allclose(v, [0.25, 0.27, 0.25, 0.27]), v
    print('sintético da emenda 6 local (M2g, U0b): ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('E6_SINTETICO') != '1':
        parte = (sys.argv[1] if len(sys.argv) > 1 else 'MU').upper()
        rc = 0
        if 'M' in parte:
            rc |= parte_m()
        if 'U' in parte:
            rc |= parte_u()
        sys.exit(rc)
