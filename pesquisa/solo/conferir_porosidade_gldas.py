# CONFERÊNCIA DA UMIDADE DO SOLO ANTES DO SAB_V2 (ficha 5; emenda 1 do D13). Só LÊ o Earth Engine.
# Pedido do responsável (04/12/2026 ~01h04): "pode por na fila a umidade".
# Desempate do U0T (teto na porosidade): o teste V4 (pontos do SMAP, porosidade do ponto a 250 m) diz que melhora; a
# cascata de 2026 (E5, porosidade média do pixel de 0,1° da grade) diz que piora. Esta conferência mede:
#   1. POROSIDADE: a do ponto (OpenLandMap 250 m, `resultados_d13/solo_pontos.csv`) × a da grade do SAB (média do pixel
#      de 0,1°, a mesma conta da E5, `sim.porosidade`), nos 2.000 pontos do SMAP, por região. Se forem diferentes, os
#      dois testes do U0T não mediram o mesmo teto, e o resultado diz qual teto usar.
#   2. GLDAS POR DÉCADA (1961–2025): dia 15 de cada mês nos mesmos pontos, umidade 0–5 cm do SAB entregue (U0,
#      `resultados_d13/dias/`) e com o teto (U0T, com cada porosidade) × GLDAS Noah 0–10 cm (2.0 até 2014; 2.1 de 2000
#      em diante; nos anos em comum, a 2.1). Por década: viés, correlação das anomalias mensais e % acima da porosidade.
#   3. DEGRAU DE 2015 (D10): diferença SAB − GLDAS em 2010–2014 × 2015–2019, com IC 95% (bootstrap dos pontos,
#      1.000 sorteios, semente 20261201).
# Saída: pesquisa/resultados_d13/CONFERENCIA_POROSIDADE_GLDAS.md e os CSV ao lado. Retomável (GLDAS por ano em cache).
#     python pesquisa/solo/conferir_porosidade_gldas.py
import glob
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'cascata')):
    sys.path.insert(0, p)
R13 = os.path.join(PESQ, 'resultados_d13')
CACHE = os.path.join(R13, 'gldas_dia15')
BRT = timezone(timedelta(hours=-3))
N_BOOT, SEMENTE = 1000, 20261201
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']


def porosidade_ponto(areia, argila, om=2.5):
    """Saxton e Rawls (2006), igual a d13_analise.porosidade (areia e argila em fração)."""
    S, C = areia, argila
    t33 = -0.251 * S + 0.195 * C + 0.011 * om + 0.006 * S * om - 0.027 * C * om + 0.452 * S * C + 0.299
    th33 = t33 + (1.283 * t33 ** 2 - 0.374 * t33 - 0.015)
    ts = 0.278 * S + 0.034 * C + 0.022 * om - 0.018 * S * om - 0.027 * C * om - 0.584 * S * C + 0.078
    ths33 = ts + (0.636 * ts - 0.107)
    return th33 + ths33 - 0.097 * S + 0.043


def pontos():
    import validar_metodo_2026 as vm  # noqa: F401  (inicia o Earth Engine)
    p = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    try:
        import d13_analise as A
        p['regiao'] = p.uf.str.upper().map(A.D.REGIAO_UF)
    except Exception:  # noqa: BLE001
        p['regiao'] = None
    s = pd.read_csv(os.path.join(R13, 'solo_pontos.csv'))
    s['por_ponto'] = porosidade_ponto(s.areia_0 / 100, s.argila_0 / 100)
    return p.merge(s[['ponto', 'por_ponto']], on='ponto', how='left')


def fc_pontos(ee, p):
    return ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(r.lon), float(r.lat)]), {'ponto': int(r.ponto)})
                                 for r in p.itertuples()])


def porosidade_grade(ee, p):
    """Porosidade da grade do SAB lida no ponto, de dois jeitos: 'por_grade' = exatamente como a E5 a aplicou (a conta
    feita direto na grade de 0,1° na exportação) e 'por_grade_media' = média dos pixels de 250 m dentro do pixel de 0,1°
    do ponto (em lotes de 200 pontos; o pedido único estourava a memória do Earth Engine)."""
    arq = os.path.join(R13, 'porosidade_grade_pontos.csv')
    if os.path.exists(arq):
        c = pd.read_csv(arq)
        if c.por_grade.notna().any() and c.por_grade_media.notna().any():
            return c
    import sim as S
    import sab_pedido as sp
    por = S.porosidade(ee)
    dx, x0, y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
    L = []
    for i in range(0, len(p), 200):
        q = p.iloc[i:i + 200]
        fs = por.rename('por_grade').reduceRegions(collection=fc_pontos(ee, q), reducer=ee.Reducer.first(), crs=sp.CRS,
                                                   crsTransform=sp.TRANSFORM).getInfo()['features']
        # imagem de uma banda: o reduceRegions grava o valor com o nome do redutor ('first'), não o da banda
        a = {f['properties']['ponto']: f['properties'].get('first', f['properties'].get('por_grade')) for f in fs}
        cel = []
        for r in q.itertuples():
            c, l = int((r.lon - x0) // dx), int((y0 - r.lat) // dx)
            cel.append(ee.Feature(ee.Geometry.Rectangle([x0 + c * dx, y0 - (l + 1) * dx, x0 + (c + 1) * dx, y0 - l * dx]),
                                  {'ponto': int(r.ponto)}))
        fs = por.rename('m').reduceRegions(collection=ee.FeatureCollection(cel), reducer=ee.Reducer.mean(), scale=250,
                                           tileScale=4).getInfo()['features']
        b = {f['properties']['ponto']: f['properties'].get('mean') for f in fs}
        L += [{'ponto': k, 'por_grade': a.get(k), 'por_grade_media': b.get(k)} for k in q.ponto]
        print(f'   porosidade da grade: {min(i + 200, len(p))} de {len(p)} pontos', flush=True)
    d = pd.DataFrame(L)
    d.to_csv(arq, index=False)
    return d


def gldas_ano(ee, p, ano):
    """GLDAS Noah 0–10 cm (kg/m² ÷ 100 = m³/m³), média dos 8 horários do dia 15 de cada mês, nos pontos."""
    os.makedirs(CACHE, exist_ok=True)
    arq = os.path.join(CACHE, f'{ano}.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq, parse_dates=['data'])
    col = ee.ImageCollection('NASA/GLDAS/V021/NOAH/G025/T3H' if ano >= 2000 else 'NASA/GLDAS/V20/NOAH/G025/T3H')
    bandas = []
    for m in range(1, 13):
        d = ee.Date(f'{ano}-{m:02d}-15')
        bandas.append(col.filterDate(d, d.advance(1, 'day')).select('SoilMoi0_10cm_inst').mean().divide(100).rename(f'm{m:02d}'))
    fs = ee.Image.cat(bandas).reduceRegions(collection=fc_pontos(ee, p), reducer=ee.Reducer.first(), scale=27830).getInfo()['features']
    L = [{'ponto': f['properties']['ponto'], 'data': pd.Timestamp(ano, m, 15), 'gldas': f['properties'].get(f'm{m:02d}')}
         for f in fs for m in range(1, 13)]
    d = pd.DataFrame(L)
    d.to_csv(arq, index=False)
    print(f'   GLDAS {ano}: {d.gldas.notna().sum()} valores', flush=True)
    return d


def sab_dia15():
    partes = []
    for a in sorted(glob.glob(os.path.join(R13, 'dias', '*.csv.gz'))):
        x = pd.read_csv(a, usecols=['data', 'ponto', 'sm5'], parse_dates=['data'])
        partes.append(x[x.data.dt.day == 15])
    return pd.concat(partes, ignore_index=True)


def anom(df, col):
    return df[col] - df.groupby(['ponto', df.data.dt.month])[col].transform('mean')


def por_decada(d):
    L = []
    d = d.assign(dec=(d.data.dt.year // 10 * 10).astype(str) + 's')
    for c in ('U0', 'U0T_ponto', 'U0T_grade'):
        d[f'a_{c}'] = anom(d, c)
    d['a_g'] = anom(d, 'gldas')
    for dec, g in d.groupby('dec'):
        r = {'decada': dec, 'pontos_dia': len(g)}
        for c in ('U0', 'U0T_ponto', 'U0T_grade'):
            ok = g[[c, 'gldas']].dropna()
            r[f'vies_{c}'] = float((ok[c] - ok.gldas).mean()) if len(ok) else np.nan
            a = g[[f'a_{c}', 'a_g']].dropna()
            r[f'r_anom_{c}'] = float(a[f'a_{c}'].corr(a.a_g)) if len(a) > 30 else np.nan
        r['acima_por_ponto_%'] = float(100 * (g.U0 > g.por_ponto).mean())
        r['acima_por_grade_%'] = float(100 * (g.U0 > g.por_grade).mean())
        L.append(r)
    return pd.DataFrame(L)


def degrau(d, a0=(2010, 2014), a1=(2015, 2019)):
    """Mudança da diferença SAB − GLDAS (média por ponto) entre os dois períodos, IC 95% por bootstrap dos pontos."""
    out = {}
    for c in ('U0', 'U0T_grade'):
        x = d.assign(dif=d[c] - d.gldas).dropna(subset=['dif'])
        m0 = x[x.data.dt.year.between(*a0)].groupby('ponto').dif.mean()
        m1 = x[x.data.dt.year.between(*a1)].groupby('ponto').dif.mean()
        dd = (m1 - m0).dropna().to_numpy()
        if len(dd) == 0:
            out[c] = (np.nan, np.nan, np.nan, 0)
            continue
        rng = np.random.default_rng(SEMENTE)
        b = dd[rng.integers(0, len(dd), (N_BOOT, len(dd)))].mean(1)
        out[c] = (float(dd.mean()), float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975)), len(dd))
    return out


def main():
    import ee
    p = pontos()
    p = p.merge(porosidade_grade(ee, p), on='ponto', how='left')
    for c in ('por_grade', 'por_grade_media'):
        p[c] = pd.to_numeric(p[c], errors='coerce')
    p['dif_por'] = p.por_grade - p.por_ponto
    p['dif_por_media'] = p.por_grade_media - p.por_ponto
    s = sab_dia15().merge(p[['ponto', 'regiao', 'por_ponto', 'por_grade']], on='ponto', how='left')
    g = pd.concat([gldas_ano(ee, p, a) for a in range(1961, 2026)], ignore_index=True)
    d = s.merge(g, on=['ponto', 'data'], how='left').rename(columns={'sm5': 'U0'})
    d['U0T_ponto'] = np.minimum(d.U0, d.por_ponto)
    d['U0T_grade'] = np.minimum(d.U0, d.por_grade)
    dec = por_decada(d)
    dec.round(4).to_csv(os.path.join(R13, 'conferencia_gldas_decadas.csv'), index=False)
    p.round(4).to_csv(os.path.join(R13, 'conferencia_porosidade_pontos.csv'), index=False)
    dg = degrau(d)
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    L = [f'# Conferência da umidade do solo antes do SAB_V2: porosidade e GLDAS por década ({agora}, Brasília)', '',
         'Ficha 5 e emenda 1 do D13. Só leitura do Earth Engine. Pontos: os 2.000 do SMAP (`resultados_d9b/pontos.json`); '
         'SAB 0–5 cm entregue no dia 15 de cada mês de 1961–2025; GLDAS Noah 0–10 cm (2.0 até 1999, 2.1 de 2000 em diante).', '',
         '## 1. Porosidade do ponto (250 m) × da grade do SAB (pixel de 0,1°, a da E5)', '',
         '"Grade" = como a E5 aplicou (conta direto na grade de 0,1°); "média" = média dos pixels de 250 m do pixel.', '',
         '| Lugar | Pontos | Ponto (mediana) | Grade (mediana) | Grade − ponto (mediana) | |Grade − ponto| > 0,05 | Média − ponto (mediana) |',
         '|---|---|---|---|---|---|---|']
    for lugar in ['Brasil'] + REG:
        h = p if lugar == 'Brasil' else p[p.regiao == lugar]
        h = h.dropna(subset=['por_ponto', 'por_grade'])
        if len(h):
            L.append(f'| {lugar} | {len(h)} | {h.por_ponto.median():.3f} | {h.por_grade.median():.3f} | '
                     f'{h.dif_por.median():+.3f} | {100 * (h.dif_por.abs() > 0.05).mean():.1f}% | {h.dif_por_media.median():+.3f} |')
    L += ['', '## 2. Por década: SAB (U0 e U0T) × GLDAS', '',
          '| Década | Pontos-dia | Viés U0 | Viés U0T (ponto) | Viés U0T (grade) | r anom. U0 | r anom. U0T (grade) | Acima da porosidade: ponto | grade |',
          '|---|---|---|---|---|---|---|---|---|']
    for _, r in dec.iterrows():
        L.append(f'| {r.decada} | {r.pontos_dia} | {r.vies_U0:+.3f} | {r.vies_U0T_ponto:+.3f} | {r.vies_U0T_grade:+.3f} | '
                 f'{r.r_anom_U0:.2f} | {r.r_anom_U0T_grade:.2f} | {r["acima_por_ponto_%"]:.1f}% | {r["acima_por_grade_%"]:.1f}% |')
    L += ['', '## 3. Degrau de 2015 (SAB − GLDAS, 2015–2019 menos 2010–2014; m³/m³)', '']
    for c, (m, lo, hi, n) in dg.items():
        L.append(f'- {c}: {m:+.4f} (IC 95% {lo:+.4f} a {hi:+.4f}; {n} pontos)')
    L += ['', '## Como ler (fixado antes de rodar)', '',
          '- Se a porosidade da grade e a do ponto diferem pouco (mediana |dif| ≤ 0,02), os dois testes do U0T mediram o '
          'mesmo teto e a discordância vem de outra coisa (período, calibração). Se diferem mais, o teto a usar no SAB_V2 '
          'é o que for físico no pixel entregue: a da grade, e o V4 precisa ser refeito com ela.',
          '- O U0T não deve piorar a correlação das anomalias com o GLDAS em nenhuma década (queda > 0,02 = aviso).',
          '- Degrau de 2015 com IC inteiro fora de zero = mudança de série nesse ano; o SAB_V2 precisa tratá-la antes do U0T.',
          '', 'Detalhe: `conferencia_porosidade_pontos.csv`, `conferencia_gldas_decadas.csv`, cache do GLDAS em `gldas_dia15/`.']
    open(os.path.join(R13, 'CONFERENCIA_POROSIDADE_GLDAS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


def sintetico():
    assert abs(porosidade_ponto(0.4, 0.3) - 0.45) < 0.1
    rng = np.random.default_rng(0)
    dd = pd.DataFrame({'ponto': np.repeat(np.arange(50), 120),
                       'data': np.tile(pd.date_range('2010-01-15', periods=120, freq='MS') + pd.Timedelta(days=14), 50)})
    dd['gldas'] = 0.3 + rng.normal(0, 0.02, len(dd))
    dd['U0'] = dd.gldas + np.where(dd.data.dt.year >= 2015, 0.05, 0.0)
    dd['U0T_grade'] = dd.U0
    m, lo, hi, n = degrau(dd)['U0']
    assert abs(m - 0.05) < 0.01 and lo > 0, (m, lo, hi)
    print('sintético da conferência da porosidade e do GLDAS: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('POR_SINTETICO') != '1':
        sys.exit(main())
