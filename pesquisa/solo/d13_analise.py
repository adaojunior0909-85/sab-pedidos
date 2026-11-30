# D13, Etapa A (pesquisa/PROTOCOLO_D13_UMIDADE_SOLO.md, seção 2 e emenda 2): auditoria da umidade do solo ENTREGUE
# nos 2.000 pixels do D9-B (todos os dias de 2024–2026; dia 15 de cada mês de 1961–2023). Tabelas fixadas no
# protocolo, por rota (histórico, ERA5, GFS) e região; e as 3 condições físicas obrigatórias da emenda 2 para o
# método atual (U0). Lê pesquisa/resultados_d13/; nada no Earth Engine.
#     python pesquisa/solo/d13_analise.py
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import decisiva_d1 as D  # noqa: E402  (REGIAO_UF)

R13 = os.path.join(RAIZ, 'pesquisa', 'resultados_d13')
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
ROTA = {'definitiva': 'histórico', 'provisoria_era5': 'ERA5 2026'}


def porosidade(areia, argila, om=2.5):
    """Saxton e Rawls (2006), como em d13_censo.py (areia e argila em fração)."""
    S, C = areia, argila
    t33 = -0.251 * S + 0.195 * C + 0.011 * om + 0.006 * S * om - 0.027 * C * om + 0.452 * S * C + 0.299
    th33 = t33 + (1.283 * t33 ** 2 - 0.374 * t33 - 0.015)
    ts = 0.278 * S + 0.034 * C + 0.022 * om - 0.018 * S * om - 0.027 * C * om - 0.584 * S * C + 0.078
    ths33 = ts + (0.636 * ts - 0.107)
    return th33 + ths33 - 0.097 * S + 0.043


def carregar():
    pts = pd.DataFrame(json.load(open(os.path.join(RAIZ, 'pesquisa', 'resultados_d9b', 'pontos.json'))))
    pts['regiao'] = pts.uf.str.upper().map(D.REGIAO_UF)
    solo = pd.read_csv(os.path.join(R13, 'solo_pontos.csv'))
    solo['porosidade'] = porosidade(solo.areia_0 / 100, solo.argila_0 / 100)
    pts = pts.merge(solo[['ponto', 'porosidade']], on='ponto', how='left')
    d = pd.concat([pd.read_csv(a) for a in sorted(glob.glob(os.path.join(R13, 'dias', '*.csv.gz')))], ignore_index=True)
    d = d.merge(pts[['ponto', 'regiao', 'porosidade']], on='ponto', how='left')
    d['data'] = pd.to_datetime(d.data)
    d['rota'] = d.versao.map(ROTA).fillna(pd.Series(np.where(d.versao.str.startswith('provisoria_gfs'), 'previsão GFS', d.versao), index=d.index))
    d = d.sort_values(['ponto', 'data'])
    # mudança de um dia para o outro (só dias seguidos)
    seg = d.groupby('ponto').data.diff().dt.days.eq(1)
    for c in ('sm5', 'sm100'):
        d[f'd_{c}'] = d.groupby('ponto')[c].diff().where(seg)
    return d


def tabela_auditoria(d):
    x = d[d.data >= '2024-01-01'].copy()
    x['teto5'] = x.sm5 >= x.teto5 - 0.001
    x['teto100'] = x.sm100 >= x.teto100 - 0.001
    x['acima_por'] = x.sm5 > x.porosidade
    L = []
    for (rota, reg), g in list(x.groupby(['rota', 'regiao'])) + [((r, 'Brasil'), gg) for r, gg in x.groupby('rota')]:
        c10, c30, c50 = g[g.chuva >= 10], g[g.chuva >= 30], g[g.chuva >= 50]
        L.append({'rota': rota, 'regiao': reg, 'pixel_dias': len(g),
                  'no_teto_5cm_%': 100 * g.teto5.mean(), 'no_teto_100cm_%': 100 * g.teto100.mean(),
                  'parado_chuva10_5cm_%': 100 * (c10.d_sm5.abs() < 0.001).mean() if len(c10) else np.nan,
                  'parado_chuva10_100cm_%': 100 * (c10.d_sm100.abs() < 0.001).mean() if len(c10) else np.nan,
                  'mudanca_5cm_chuva10': c10.d_sm5.mean(), 'mudanca_5cm_chuva30': c30.d_sm5.mean(),
                  'mudanca_5cm_chuva50': c50.d_sm5.mean(), 'mudanca_100cm_chuva30': c30.d_sm100.mean(),
                  'acima_porosidade_%': 100 * g.acima_por.mean(),
                  'acima_porosidade_mais_005_%': 100 * (g.sm5 > g.porosidade + 0.05).mean(), 'corr_5_x_100': g.sm5.corr(g.sm100),
                  'umidade5_sobre_porosidade_mediana': (g.sm5 / g.porosidade).median()})
    return pd.DataFrame(L)


def tabela_smap(d):
    x = d[d.smap3.notna() & d.sm5.notna()].copy()
    x['mes'] = x.data.dt.month
    clim = x.groupby(['ponto', 'mes'])[['sm5', 'smap3']].transform('mean')
    x['a_sab'], x['a_smap'] = x.sm5 - clim.sm5, x.smap3 - clim.smap3
    L = []
    for reg, g in list(x.groupby('regiao')) + [('Brasil', x)]:
        e = g.sm5 - g.smap3
        p = g.groupby('ponto').agg(p95s=('sm5', lambda v: v.quantile(.95)), p95m=('smap3', lambda v: v.quantile(.95)),
                                   p5s=('sm5', lambda v: v.quantile(.05)), p5m=('smap3', lambda v: v.quantile(.05)),
                                   n=('sm5', 'size'))
        p = p[p.n >= 30]
        L.append({'regiao': reg, 'pares': len(g), 'vies': e.mean(), 'ubrmse': np.sqrt(((e - e.mean()) ** 2).mean()),
                  'corr_dias': g.sm5.corr(g.smap3), 'corr_anomalias': g.a_sab.corr(g.a_smap),
                  'p95_sab_menos_smap': (p.p95s - p.p95m).median(), 'p5_sab_menos_smap': (p.p5s - p.p5m).median()})
    return pd.DataFrame(L)


def tabela_historico(d):
    """Dia 15 de cada mês: fração no teto e acima da porosidade por década (o histórico não tem dias seguidos)."""
    x = d[d.data.dt.day == 15].copy()
    x['decada'] = (x.data.dt.year // 10 * 10).astype(str) + 's'
    x['teto5'] = x.sm5 >= x.teto5 - 0.001
    x['teto100'] = x.sm100 >= x.teto100 - 0.001
    return x.groupby('decada').agg(pixel_dias=('sm5', 'size'), no_teto_5cm_pct=('teto5', lambda v: 100 * v.mean()),
                                   no_teto_100cm_pct=('teto100', lambda v: 100 * v.mean()),
                                   acima_porosidade_pct=('sm5', lambda v: np.nan)).reset_index()


def main():
    d = carregar()
    A = tabela_auditoria(d)
    S = tabela_smap(d)
    H = tabela_historico(d)
    x15 = d[d.data.dt.day == 15]
    H['acima_porosidade_pct'] = x15.assign(dec=(x15.data.dt.year // 10 * 10).astype(str) + 's').groupby('dec').apply(
        lambda g: 100 * (g.sm5 > g.porosidade).mean()).reindex(H.decada).to_numpy()
    for nome, t in (('etapaA_auditoria.csv', A), ('etapaA_smap3.csv', S), ('etapaA_historico_dia15.csv', H)):
        t.round(4).to_csv(os.path.join(R13, nome), index=False)
    # condições físicas obrigatórias (emenda 2) para o U0, por rota
    cond = []
    for rota, g in A[A.regiao != 'Brasil'].groupby('rota'):
        b = A[(A.rota == rota) & (A.regiao == 'Brasil')].iloc[0]
        c1 = b['no_teto_5cm_%'] <= 1 and b['no_teto_100cm_%'] <= 1 and b['parado_chuva10_5cm_%'] <= 5
        c2 = bool((g.mudanca_5cm_chuva30 > 0).all())
        c3 = b['acima_porosidade_%'] <= 1
        cond.append((rota, c1, c2, c3))
    f = lambda v, n=1: '—' if pd.isna(v) else f'{v:.{n}f}'  # noqa: E731
    L = ['# D13, Etapa A: auditoria da umidade do solo entregue (2.000 pixels)', '',
         'Todos os dias de 2024–2026 (histórico = BR-DWGD/ERA5 gravado até 2025; ERA5 2026 = V1.7; previsão GFS = balde '
         'do motor) e o dia 15 de cada mês de 1961–2023. Limite físico = porosidade (Saxton e Rawls, 2006).', '',
         '## 1–3, 5: teto, dias parados, resposta à chuva e porosidade (Brasil)', '',
         '| Rota | Pixel-dias | No teto 0–5 (%) | No teto 0–100 (%) | Parado c/ chuva ≥ 10 mm, 0–5 (%) | idem 0–100 (%) | '
         'Mudança 0–5 c/ chuva ≥ 30 mm | idem ≥ 50 mm | Mudança 0–100 c/ ≥ 30 mm | Acima da porosidade (%) | Umidade ÷ porosidade |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    for _, v in A[A.regiao == 'Brasil'].iterrows():
        L.append(f"| {v.rota} | {v.pixel_dias:,} | {f(v['no_teto_5cm_%'])} | {f(v['no_teto_100cm_%'])} | "
                 f"{f(v['parado_chuva10_5cm_%'])} | {f(v['parado_chuva10_100cm_%'])} | "
                 f"{f(v.mudanca_5cm_chuva30, 4)} | {f(v.mudanca_5cm_chuva50, 4)} | {f(v.mudanca_100cm_chuva30, 4)} | "
                 f"{f(v['acima_porosidade_%'])} | {f(v.umidade5_sobre_porosidade_mediana, 2)} |")
    L += ['', 'Com a porosidade + 0,05 m³/m³ (ressalva da emenda 4, só relato): ' + ', '.join(
        f"{v.rota} {v['acima_porosidade_mais_005_%']:.1f}%" for _, v in A[A.regiao == 'Brasil'].iterrows()) + '.']
    L += ['', 'Por região: `etapaA_auditoria.csv`.', '', '## 4: contra o SMAP L3 (satélite, 2015–2026, dias com dado)', '',
          '| Região | Pares | Viés | ubRMSE | r dias | r anomalias | p95 SAB − SMAP | p5 SAB − SMAP |', '|---|---|---|---|---|---|---|---|']
    for r in S.itertuples():
        L.append(f'| {r.regiao} | {r.pares:,} | {r.vies:+.3f} | {r.ubrmse:.3f} | {r.corr_dias:.2f} | {r.corr_anomalias:.2f} | '
                 f'{r.p95_sab_menos_smap:+.3f} | {r.p5_sab_menos_smap:+.3f} |')
    L += ['', '## Histórico (dia 15 de cada mês)', '', '| Década | No teto 0–5 (%) | No teto 0–100 (%) | Acima da porosidade (%) |',
          '|---|---|---|---|']
    for r in H.itertuples():
        L.append(f'| {r.decada} | {f(r.no_teto_5cm_pct)} | {f(r.no_teto_100cm_pct)} | {f(r.acima_porosidade_pct)} |')
    L += ['', '## Condições físicas obrigatórias (emenda 2) para o método atual (U0)', '',
          '| Rota | 1. não travar (≤ 1% no teto; ≤ 5% parado) | 2. reage à chuva ≥ 30 mm em todas as regiões | 3. ≤ 1% acima da porosidade |',
          '|---|---|---|---|']
    for rota, c1, c2, c3 in cond:
        L.append(f'| {rota} | {"✅" if c1 else "❌"} | {"✅" if c2 else "❌"} | {"✅" if c3 else "❌"} |')
    L += ['', 'Onde há ❌, a correção é obrigatória (emenda 2): Etapa B (calibração) e Etapa C (balde da previsão).']
    with open(os.path.join(R13, 'ETAPA_A.md'), 'w', encoding='utf-8') as fo:
        fo.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
