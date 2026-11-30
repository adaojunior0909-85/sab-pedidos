# D13, Etapa B (pesquisa/PROTOCOLO_D13_UMIDADE_SOLO.md, seções 3–4 e emendas 1, 2 e 4): métodos de correção da
# umidade do solo nos 2.000 pixels, calibrados em 2015–2020 (SMAP L4) e testados em 2021–2025 contra o SMAP L3.
#   U0 atual (entregue) | U1 CDF por pixel e mês | U2 média e desvio | U3 ERA5-Land bruto | UF fator sem teto
#   (todos, menos o U0, com limite físico = porosidade). A 0–100 cm segue o método da 0–5 cm (referência: SMAP L4 raiz).
# Dados: grandes/d13/dias (2015–2023, artefato) + pesquisa/resultados_d13/dias (2024–2026). Nada no Earth Engine.
#     python pesquisa/solo/d13_etapaB.py
import glob
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import d13_analise as A  # noqa: E402  (porosidade, pontos, regiões)

R13 = os.environ.get('D13_SAIDA') or A.R13
GRANDES = os.environ.get('D13_GRANDES') or os.path.join(RAIZ, 'grandes', 'd13', 'dias')
METODOS = ['U0', 'U1', 'U2', 'U3', 'UF']
NQ = np.linspace(0, 1, 51)


def restaurar():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = os.path.dirname(GRANDES)
        d17_pixels.restaurar()


def carregar():
    rec = os.environ.get('D13_DIAS_RECENTES') or os.path.join(A.R13, 'dias')
    arqs = sorted(glob.glob(os.path.join(GRANDES, '*.csv.gz'))) + \
        [a for a in sorted(glob.glob(os.path.join(rec, '*.csv.gz'))) if int(os.path.basename(a)[:4]) >= 2024]
    d = pd.concat([pd.read_csv(a) for a in arqs], ignore_index=True)
    d['data'] = pd.to_datetime(d.data)
    anos = set(d.data.dt.year)
    falta = [a for a in range(2015, 2026) if a not in anos or d[d.data.dt.year == a].data.nunique() < 360]
    if falta and not os.environ.get('D13_SINTETICO'):
        print(f'Faltam dias diários de {falta}; a extração (d13_diario) ainda não terminou.')
        raise SystemExit(3)
    d = d[~d.versao.astype(str).str.startswith('provisoria_gfs')]
    return d, None


def pontos():
    import json
    p = pd.DataFrame(json.load(open(os.path.join(RAIZ, 'pesquisa', 'resultados_d9b', 'pontos.json'))))
    p['regiao'] = p.uf.str.upper().map(A.D.REGIAO_UF)
    s = pd.read_csv(os.path.join(A.R13, 'solo_pontos.csv'))
    s['porosidade'] = A.porosidade(s.areia_0 / 100, s.argila_0 / 100)
    return p.merge(s[['ponto', 'porosidade']], on='ponto', how='left')[['ponto', 'regiao', 'porosidade']]


def calibrar(cal, x, ref):
    """Parâmetros por pixel e mês (2015–2020): quantis do ERA5 e da referência, médias e desvios."""
    g = cal.dropna(subset=[x, ref]).groupby(['ponto', 'mes'])
    q = g.apply(lambda v: pd.Series({'qx': np.quantile(v[x], NQ), 'qr': np.quantile(v[ref], NQ),
                                     'mx': v[x].mean(), 'sx': v[x].std(), 'mr': v[ref].mean(), 'sr': v[ref].std(),
                                     'n': len(v)}))
    return q[q.n >= 30]


def aplicar(df, par, x, por):
    out = {m: np.full(len(df), np.nan) for m in ('U1', 'U2', 'U3', 'UF')}
    pos = np.arange(len(df))
    for k, idx in df.groupby(['ponto', 'mes']).indices.items():
        if k not in par.index:
            continue
        p, v, i = par.loc[k], df[x].to_numpy()[idx], pos[idx]
        out['U1'][i] = np.where(np.isnan(v), np.nan, np.interp(v, p.qx, p.qr))
        out['U2'][i] = (v - p.mx) * (p.sr / max(p.sx, 1e-6)) + p.mr
        out['U3'][i] = v
        out['UF'][i] = v * p.mr / max(p.mx, 1e-6)
    for m in out:
        out[m] = np.clip(out[m], 0, por)
    return out


def medir(t, col, reg_col='regiao'):
    """Contra o SMAP L3 (0–5 cm): viés, ubRMSE, r das anomalias (climatologia do próprio período, por pixel e mês),
    |p95 − p95 do L3| por pixel; e as condições físicas (teto/parado/resposta/porosidade)."""
    L = {}
    x = t[t.smap3.notna() & t[col].notna()].copy()
    cl = x.groupby(['ponto', 'mes'])[[col, 'smap3']].transform('mean')
    x['a'], x['b'] = x[col] - cl[col], x.smap3 - cl.smap3
    for reg, g in list(x.groupby(reg_col)) + [('Brasil', x)]:
        e = g[col] - g.smap3
        p = g.groupby('ponto').agg(a=(col, lambda v: v.quantile(.95)), b=('smap3', lambda v: v.quantile(.95)), n=(col, 'size'))
        p = p[p.n >= 30]
        L[reg] = {'vies': e.mean(), 'ubrmse': np.sqrt(((e - e.mean()) ** 2).mean()), 'r_anom': g.a.corr(g.b),
                  'p95_erro': (p.a - p.b).abs().median()}
    # condições físicas nos dias seguidos
    t = t.sort_values(['ponto', 'data'])
    seg = t.groupby('ponto').data.diff().dt.days.eq(1)
    dlt = t.groupby('ponto')[col].diff().where(seg)
    lim = t.teto5 if col == 'U0_5' else t.porosidade
    no_lim = (t[col] >= lim - 0.001)
    for reg, idx in list(t.groupby(reg_col).groups.items()) + [('Brasil', t.index)]:
        tt, dd = t.loc[idx], dlt.loc[idx]
        c10, c30 = tt.chuva >= 10, tt.chuva >= 30
        L.setdefault(reg, {}).update({'no_limite_%': 100 * no_lim.loc[idx].mean(),
                                      'parado_%': 100 * (dd[c10].abs() < 0.001).mean(), 'resposta30': dd[c30].mean(),
                                      'acima_por_%': 100 * (tt[col] > tt.porosidade + 1e-6).mean()})
    return L


def main():
    restaurar()
    d, _ = carregar()
    d = d.merge(pontos(), on='ponto', how='left')
    d['mes'] = d.data.dt.month
    cal = d[d.data.dt.year.between(2015, 2020)]
    tes = d[d.data.dt.year.between(2021, 2025)].copy()
    tab = []
    for camada, x, ref, u0 in (('0-5', 'era5_sm5', 'smap4_sm5', 'sm5'), ('0-100', 'era5_sm100', 'smap4_raiz', 'sm100')):
        par = calibrar(cal, x, ref)
        out = aplicar(tes, par, x, tes.porosidade.to_numpy())
        tes[f'U0_{camada}'] = tes[u0]
        for m, v in out.items():
            tes[f'{m}_{camada}'] = v
    tes = tes.rename(columns={'U0_0-5': 'U0_5'})
    linhas = []
    for m in METODOS:
        col = 'U0_5' if m == 'U0' else f'{m}_0-5'
        for reg, v in medir(tes, col).items():
            linhas.append({'metodo': m, 'regiao': reg, **v})
    T = pd.DataFrame(linhas)
    T.round(4).to_csv(os.path.join(R13, 'etapaB_metodos.csv'), index=False)
    u0 = T[T.metodo == 'U0'].set_index('regiao')
    res = {}
    for m in METODOS[1:]:
        t = T[T.metodo == m].set_index('regiao')
        regs = [r for r in A.REGIOES if r in t.index and r in u0.index]
        c1 = all(t.r_anom[r] >= u0.r_anom[r] - 0.02 for r in regs)
        c2 = t.ubrmse['Brasil'] <= u0.ubrmse['Brasil'] and all(t.ubrmse[r] <= u0.ubrmse[r] + 0.005 for r in regs)
        c3 = (u0.p95_erro['Brasil'] - t.p95_erro['Brasil'] >= 0.01) or \
            (t['no_limite_%']['Brasil'] <= 0.5 * u0['no_limite_%']['Brasil'])
        c4 = t['acima_por_%']['Brasil'] <= 1
        f1 = t['no_limite_%']['Brasil'] <= 1 and t['parado_%']['Brasil'] <= 5
        f2 = all(t.resposta30[r] > 0 for r in regs)
        res[m] = {'secao4': c1 and c2 and c3 and c4, 'fisicas': f1 and f2 and c4,
                  'c': (c1, c2, c3, c4, f1, f2), 'ubrmse': t.ubrmse['Brasil']}
    ok = [m for m in ('U1', 'U2', 'U3') if res[m]['secao4'] and res[m]['fisicas']]
    if ok:
        esc = min(ok, key=lambda m: res[m]['ubrmse'])
        dec = f'**Sai o U0, entra o {esc}** (passa a seção 4 e as condições físicas, menor ubRMSE no Brasil).'
    elif res['UF']['fisicas']:
        dec = '**Nenhum método de calibração passou a seção 4: fica o fator atual SEM o teto (UF), limite = porosidade** (emenda 2), que cumpre as condições físicas.'
    else:
        dec = '**Nenhum método cumpre tudo**: o caso vai ao responsável com a tabela (a emenda 2 exige corrigir).'
    sim = lambda b: '✅' if b else '❌'  # noqa: E731
    L = ['# D13, Etapa B: métodos de correção da umidade do solo (0–5 cm)', '',
         'Calibração 2015–2020 (SMAP L4, por pixel e mês do calendário); teste 2021–2025 contra o SMAP L3 (satélite, independente).', '',
         '| Método | Viés | ubRMSE | r anomalias | |p95 − SMAP| | No limite (%) | Parado c/ chuva ≥ 10 (%) | Resposta a ≥ 30 mm | Acima da porosidade (%) |',
         '|---|---|---|---|---|---|---|---|---|']
    for _, r in T[T.regiao == 'Brasil'].iterrows():
        L.append(f"| {r.metodo} | {r.vies:+.3f} | {r.ubrmse:.3f} | {r.r_anom:.2f} | {r.p95_erro:.3f} | {r['no_limite_%']:.1f} | "
                 f"{r['parado_%']:.1f} | {r.resposta30:+.4f} | {r['acima_por_%']:.1f} |")
    L += ['', '| Método | r anom. (≤ −0,02 em nenhuma região) | ubRMSE | extremos | porosidade | não travar | reage à chuva |',
          '|---|---|---|---|---|---|---|']
    for m in METODOS[1:]:
        L.append(f'| {m} | ' + ' | '.join(sim(b) for b in res[m]['c']) + ' |')
    L += ['', '## Decisão (regra fixada antes)', '', dec, '',
          'Falta (emenda 1): conferir o método escolhido contra o GLDAS por década (1961–2025) e o degrau em 2015 (D10), '
          'antes de entrar no SAB_V2. Por região: `etapaB_metodos.csv`.']
    with open(os.path.join(R13, 'ETAPA_B.md'), 'w', encoding='utf-8') as fo:
        fo.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
