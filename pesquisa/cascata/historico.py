# D34/D35, cascata do HISTÓRICO (1961–2025), nas bacias e nos pontos (sem asset): só as correções que valem para o
# histórico (o BR-DWGD não recebe os fatores da V1.8). Etapas, cumulativas, no quadro de evidências (sem régua):
#   H0 escoamento como entregue hoje (superficial + subsuperficial do SAB_V1)
#   H1 escoamento E3 + R2 (D9, D11), contra a vazão da ANA (CAMELS-BR até 2018 e ANA 2019–2025)
#   H2 evapotranspiração real T2 (D14) contra o balanço das bacias (2019–2025, o teste V4)
#   H3 umidade do solo U0T (D13): dias acima da porosidade e ubRMSE contra o SMAP L3 (2015–2025)
# Estratos: região, bacia hidrográfica, clima (aridez), década, estação do ano, área da bacia, regularização.
#     python pesquisa/cascata/historico.py        (HIST_SINTETICO=1: só o teste sintético)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import estratos as X  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_cascata')


def kge(s, o):
    if len(o) < 12 or np.std(o) == 0 or np.std(s) == 0:
        return np.nan
    r = np.corrcoef(s, o)[0, 1]
    return 1 - np.sqrt((r - 1) ** 2 + (np.std(s) / np.std(o) - 1) ** 2 + (np.mean(s) / np.mean(o) - 1) ** 2)


def por_bacia(d, cols):
    """d: bacia-mês com q (observada) e as colunas simuladas. KGE mensal e |viés| (%) por bacia."""
    L = []
    for i, g in d.groupby('id'):
        if len(g) < 24:
            continue
        o = g.q.to_numpy()
        r = {'id': i, 'meses': len(g)}
        for c in cols:
            s = g[c].to_numpy()
            r[f'kge_{c}'] = kge(s, o)
            r[f'vies_{c}'] = 100 * (s.sum() / max(o.sum(), 1e-9) - 1)
        L.append(r)
    return pd.DataFrame(L)


def quadro(b, attrs, cols, nomes):
    """Por estrato: bacias, KGE mediano e |viés| mediano de cada etapa, e quantas bacias melhoram (KGE) de H0 para H1."""
    b = b.merge(attrs, on='id', how='left')
    L = []
    grupos = [('Brasil', 'Brasil', b)] + [(c, v, h) for c in ('regiao', 'bacia', 'clima', 'area', 'regularizacao')
                                         for v, h in b.groupby(c) if len(h) >= 3]
    for tipo, valor, h in grupos:
        r = {'estrato': tipo, 'valor': str(valor), 'bacias': len(h)}
        for c in cols:
            r[f'KGE {nomes[c]}'] = h[f'kge_{c}'].median()
            r[f'|viés| {nomes[c]}'] = h[f'vies_{c}'].abs().median()
        if len(cols) >= 2:
            r['melhoram'] = int((h[f'kge_{cols[1]}'] > h[f'kge_{cols[0]}'] + 0.02).sum())
            r['pioram'] = int((h[f'kge_{cols[1]}'] < h[f'kge_{cols[0]}'] - 0.02).sum())
        L.append(r)
    return pd.DataFrame(L)


def tabela_md(q):
    cols = list(q.columns)
    L = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
    for r in q.itertuples(index=False):
        L.append('| ' + ' | '.join(f'{x:.2f}' if isinstance(x, float) else str(x) for x in r) + ' |')
    return L


def escoamento():
    import d12_tabela as T
    d = T.montar()
    v4 = pd.read_csv(os.path.join(T.CAM, 'vazao_ana_2019_2025.csv.gz'))
    d = d.merge(v4[['id', 'ano', 'mes', 'q_v4_mm']], on=['id', 'ano', 'mes'], how='left')
    d['q'] = d.q_obs_mm.fillna(d.q_v4_mm)
    d = d[(d.avaliacao == 1) & d.q.notna()].copy()
    d['H0'] = d.esc_sup + d.esc_sub
    d['H1'] = d.m0_total
    bac = pd.read_csv(os.path.join(T.CAM, 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    e = X.estratos(bac.gauge_lat, bac.gauge_lon)
    attrs = bac.assign(clima=e['clima'], bacia=bac.gauge_region, regiao=T.regiao_ibge(bac.rename(columns={'id': 'gauge_id'})),
                       area=pd.cut(bac.area_gsim, [0, 1000, 10000, 100000, 1e9], labels=['< 1 mil km²', '1–10 mil km²',
                                                                                          '10–100 mil km²', '≥ 100 mil km²']).astype(str),
                       regularizacao=np.where(bac.regulation_degree.fillna(0) > 0.1, 'regularizada', 'natural'))[
        ['id', 'clima', 'bacia', 'regiao', 'area', 'regularizacao']]
    nomes = {'H0': 'H0 (hoje)', 'H1': 'H1 (E3 + R2)'}
    L = ['## H1. Escoamento (E3 + R2) × vazão da ANA, 1961–2025', '']
    tudo = por_bacia(d, ['H0', 'H1'])
    L += tabela_md(quadro(tudo, attrs, ['H0', 'H1'], nomes).round(2))
    L += ['', '### Por década', '']
    dd = d.assign(decada=(d.ano // 10 * 10).astype(str) + 's')
    LD = []
    for dec, g in dd.groupby('decada'):
        b = por_bacia(g, ['H0', 'H1'])
        if len(b):
            LD.append({'década': dec, 'bacias': len(b), 'KGE H0': b.kge_H0.median(), 'KGE H1': b.kge_H1.median(),
                       '|viés| H0': b.vies_H0.abs().median(), '|viés| H1': b.vies_H1.abs().median()})
    L += tabela_md(pd.DataFrame(LD).round(2))
    L += ['', '### Por estação do ano (|viés| mediano por bacia)', '']
    LS = []
    for est, g in d.assign(estacao=d.mes.map(X.ESTACAO)).groupby('estacao'):
        gg = g.groupby('id')[['q', 'H0', 'H1']].sum()
        gg = gg[gg.q > 0]
        LS.append({'estação': est, 'bacias': len(gg), '|viés| H0': (100 * (gg.H0 / gg.q - 1)).abs().median(),
                   '|viés| H1': (100 * (gg.H1 / gg.q - 1)).abs().median()})
    L += tabela_md(pd.DataFrame(LS).round(2))
    acima0 = float(100 * (d.H0 > d.chuva + 0.01).mean())
    acima1 = float(100 * (d.H1 > d.chuva + 0.01).mean())
    L += ['', f'Bacia-meses com escoamento acima da precipitação: H0 {acima0:.2f}% → H1 {acima1:.2f}%.', '']
    return L, attrs


def et_real(attrs):
    v = pd.read_csv(os.path.join(PESQ, 'resultados_d14', 'v4_bacias.csv'))
    v = v.merge(attrs, on='id', how='left')
    L = ['## H2. Evapotranspiração real (T2) × balanço das bacias, 2019–2025 (teste V4)', '',
         '| Estrato | Valor | Bacias | Balanço (mm/ano) | T0 (mm/ano) | T2 (mm/ano) | |viés| T0 | |viés| T2 | Melhoram | Pioram |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for tipo, valor, h in [('Brasil', 'Brasil', v)] + [(c, x, h) for c in ('regiao', 'bacia', 'clima') for x, h in v.groupby(c) if len(h) >= 3]:
        L.append(f'| {tipo} | {valor} | {len(h)} | {h.et_bal.median():.0f} | {h.T0.median():.0f} | {h.T2.median():.0f} | '
                 f'{h.vies_T0.abs().median():.1f}% | {h.vies_T2.abs().median():.1f}% | '
                 f'{int((h.vies_T2.abs() < h.vies_T0.abs() - 0.5).sum())} | {int((h.vies_T2.abs() > h.vies_T0.abs() + 0.5).sum())} |')
    return L + ['']


def solo():
    import d13_etapaB as B
    import testes as TT
    TT.restaurar({os.path.relpath(B.GRANDES, os.path.join(RAIZ, 'grandes')).split('/')[0]})
    d, _ = B.carregar()
    d = d.merge(B.pontos(), on='ponto', how='left')
    pts = pd.DataFrame(__import__('json').load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    e = X.estratos(pts.lat, pts.lon)
    d = d.merge(pts.assign(clima=e['clima'], costa=e['costa'])[['ponto', 'clima', 'costa']], on='ponto', how='left')
    d['U0T'] = np.minimum(d.sm5, d.porosidade)
    d['acima'] = d.sm5 > d.porosidade + 1e-6
    L = ['## H3. Umidade do solo (U0T, teto na porosidade)', '',
         '| Estrato | Valor | Pontos | Dias acima da porosidade: H2 → H3 | ubRMSE contra o SMAP L3 (2015–2025): H2 → H3 |', '|---|---|---|---|---|']
    s = d[d.data.dt.year.between(2015, 2025)].dropna(subset=['smap3'])

    def ub(h, c):
        g = h.groupby('ponto').apply(lambda x: ((x[c] - x[c].mean()) - (x.smap3 - x.smap3.mean())).std() if len(x) >= 20 else np.nan)
        return float(g.median())
    for tipo, valor, h in [('Brasil', 'Brasil', d)] + [(c, x, h) for c in ('regiao', 'clima', 'costa') for x, h in d.groupby(c)]:
        hs = s if tipo == 'Brasil' else s[s[tipo] == valor]
        L.append(f'| {tipo} | {valor} | {h.ponto.nunique()} | {100 * h.acima.mean():.2f}% → 0,00% | '
                 f'{ub(hs, "sm5"):.4f} → {ub(hs, "U0T"):.4f} m³/m³ |')
    dec = d.assign(decada=(d.data.dt.year // 10 * 10).astype(str) + 's').groupby('decada').acima.mean() * 100
    L += ['', 'Dias acima da porosidade por década (H2): ' + ', '.join(f'{k} {v:.2f}%' for k, v in dec.items()) + '.', '']
    return L


def sintetico():
    rng = np.random.default_rng(1961)
    L = []
    for i in range(30):
        q = rng.gamma(2, 20, 120)
        L.append(pd.DataFrame({'id': i, 'q': q, 'H0': q * 1.5 + rng.normal(0, 5, 120), 'H1': q * 1.05 + rng.normal(0, 5, 120)}))
    b = por_bacia(pd.concat(L), ['H0', 'H1'])
    attrs = pd.DataFrame({'id': range(30), 'regiao': ['Sul', 'Norte'] * 15, 'bacia': 'x', 'clima': 'úmido', 'area': 'a',
                          'regularizacao': 'natural'})
    q = quadro(b, attrs, ['H0', 'H1'], {'H0': 'H0', 'H1': 'H1'})
    br = q[q.estrato == 'Brasil'].iloc[0]
    assert br['KGE H1'] > br['KGE H0'] and br['|viés| H1'] < br['|viés| H0'] and br.melhoram > 25, br
    print('✅ teste sintético da cascata do histórico: ok (KGE, viés, quadro por estrato)', flush=True)


def main():
    os.makedirs(SAIDA, exist_ok=True)
    L = ['# D34/D35: cascata do histórico (1961–2025), nas bacias e nos pontos', '',
         'Só as correções que valem para o histórico (o BR-DWGD não recebe os fatores da V1.8). Sem régua: quadro para a '
         'decisão do responsável. KGE mensal e |viés| (%) por bacia, medianas por estrato; "melhoram/pioram" = KGE ± 0,02.', '']
    attrs = None
    for nome, f in (('escoamento', escoamento), ('et_real', None), ('solo', solo)):
        try:
            if nome == 'escoamento':
                parte, attrs = f()
            elif nome == 'et_real':
                parte = et_real(attrs) if attrs is not None else ['## H2: sem os atributos das bacias.', '']
            else:
                parte = f()
        except SystemExit:
            parte = [f'## {nome}: os dados ainda não estão completos (a extração não terminou).', '']
        except Exception as e:  # noqa: BLE001
            parte = [f'## {nome}: não deu ({str(e)[:200]})', '']
        L += parte
    open(os.path.join(SAIDA, 'HISTORICO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('HIST_SINTETICO') != '1':
        main()
