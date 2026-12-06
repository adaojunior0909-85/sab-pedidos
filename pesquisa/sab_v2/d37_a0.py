# D37, emenda 2, A0: auditoria do alinhamento (pixel, posição, preenchimento do litoral, altitude, estações por
# pixel, tamanho das bacias) de todos os conjuntos de verdade usados nas conferências do SAB_V2.
# Regras: pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md, emenda 2, seção A (fixada antes, commit ab9e2a3).
# SÓ LEITURA no Earth Engine (máscara do SAB_V1 e altitude SRTM 90 m na grade do SAB). Saídas:
# pesquisa/resultados_d37/A0_ALINHAMENTO.md e A0_pontos.csv (uma linha por estação/posto/ponto, para os outros testes).
#     python pesquisa/sab_v2/d37_a0.py            (D37A0_LOCAL=1: só a parte sem o Earth Engine)
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
sys.path.insert(0, RAIZ)
import sab_pedido as sp  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_d37')
DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
BRT = timezone(timedelta(hours=-3))


def pixel(lat, lon):
    lin = np.floor((Y0 - np.asarray(lat, float)) / DX).astype(int)
    col = np.floor((np.asarray(lon, float) - X0) / DX).astype(int)
    return lin, col


def conjuntos():
    """Todos os conjuntos de verdade com coordenada no repositório."""
    out = []
    i = pd.read_csv(os.path.join(PESQ, 'dados', 'd17', 'inventario.csv'))
    i = i[i.candidato]
    out.append(pd.DataFrame({'conjunto': 'ANA pluviômetros (D17, P2)', 'codigo': i.codigo.astype(str), 'lat': i.lat, 'lon': i.lon,
                             'alt': np.nan, 'lin_usado': i.lin, 'col_usado': i.col}))
    a = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    la, ca = pixel(a.lat, a.lon)            # o D24 calcula com int(), que é o piso para os índices positivos
    la_u, ca_u = ((Y0 - a.lat) / DX).astype(int), ((a.lon - X0) / DX).astype(int)
    out.append(pd.DataFrame({'conjunto': 'INMET automáticas (D24, P1, M1)', 'codigo': a.codigo, 'lat': a.lat, 'lon': a.lon,
                             'alt': a.alt, 'lin_usado': la_u, 'col_usado': ca_u}))
    p = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    lp, cp = pixel(p.lat, p.lon)
    out.append(pd.DataFrame({'conjunto': 'pontos do SMAP (D13, U1–U4)', 'codigo': p.ponto.astype(str), 'lat': p.lat,
                             'lon': p.lon, 'alt': np.nan, 'lin_usado': lp, 'col_usado': cp}))
    d = pd.concat(out, ignore_index=True)
    d['lin'], d['col'] = pixel(d.lat, d.lon)
    d['mesmo_pixel'] = (d.lin == d.lin_usado) & (d.col == d.col_usado)
    d['dist_centro_km'] = np.hypot(((Y0 - d.lat) / DX - d.lin - 0.5) * DX * 111.2,
                                   ((d.lon - X0) / DX - d.col - 0.5) * DX * 111.2 * np.cos(np.radians(d.lat)))
    # fora da grade do SAB (ex.: C891 "CRIOSFERA", automática na Antártida, cadastrada como SP): sai de todo teste
    d['fora_grade'] = (d.lat > Y0) | (d.lat < -34.0) | (d.lon < X0) | (d.lon > -28.5)
    d['no_pixel'] = d.groupby(['conjunto', 'lin', 'col']).codigo.transform('size')
    return d


def bacias():
    b = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv'))
    area_px = (DX * 111.2) ** 2 * np.cos(np.radians(b.gauge_lat))
    b['pixels'] = b.area_gsim / area_px
    return b


def com_ee(d):
    import ee
    ee.Initialize(project=sp.PROJETO)
    img0 = ee.Image(ee.ImageCollection(sp.SAB).filterDate('2025-06-01', '2025-06-02').first()).select('pr_mm')
    proprio = img0.mask().rename('proprio')
    alt = ee.Image('CGIAR/SRTM90_V4').select('elevation').reduceResolution(ee.Reducer.mean(), maxPixels=65535) \
        .reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM).rename('alt_pixel')
    img = ee.Image.cat([proprio, alt])
    px = d[~d.fora_grade].drop_duplicates(['lin', 'col'])[['lin', 'col']].reset_index(drop=True)
    px['lat_c'] = Y0 - (px.lin + 0.5) * DX
    px['lon_c'] = X0 + (px.col + 0.5) * DX
    linhas = []
    for k in range(0, len(px), 2000):
        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon_c, r.lat_c]), {'lin': int(r.lin), 'col': int(r.col)})
                                   for r in px.iloc[k:k + 2000].itertuples()])
        fs = img.reduceRegions(collection=fc, reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                               tileScale=4).getInfo()['features']
        linhas += [f['properties'] for f in fs]
        print(f'   Earth Engine: {min(k + 2000, len(px))} de {len(px)} pixels', flush=True)
    e = pd.DataFrame(linhas)
    return d.merge(e[['lin', 'col', 'proprio', 'alt_pixel']], on=['lin', 'col'], how='left')


def relatorio(d, b, ee_ok):
    L = [f'# D37 A0: alinhamento das conferências com a grade do SAB ({datetime.now(BRT):%d/%m/%Y %H:%M}, Brasília)', '',
         'Regras: emenda 2, seção A, de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`. Grade do SAB: 0,1° (Δ = 0,0999985°), '
         'origem 73,9° O / 5,4° N; o pixel de um ponto é o que o contém. Só leitura.', '',
         '| Conjunto | Pontos | Pixel usado = recalculado | Distância ao centro do pixel (mediana / p95 / máx.) | '
         'Fora da grade | Pixels com ≥ 2 pontos | Pontos em pixel preenchido (litoral) | Δ altitude ponto − pixel (mediana / p95 de \\|Δ\\|) | \\|Δ\\| > 300 m |',
         '|---|---|---|---|---|---|---|---|---|']
    for c, g in d.groupby('conjunto', sort=False):
        fora = g[g.fora_grade]
        g = g[~g.fora_grade]
        dd = g.dist_centro_km
        npx = g.drop_duplicates(['lin', 'col'])
        if ee_ok and g.alt.notna().any():
            da = (g.alt - g.alt_pixel)
            alt_txt = f'{da.median():+.0f} m / {da.abs().quantile(0.95):.0f} m'
            alt300 = f'{100 * (da.abs() > 300).mean():.1f}%'
        else:
            alt_txt, alt300 = ('sem altitude do ponto' if ee_ok else 'falta o Earth Engine'), '—'
        prop = f'{100 * (g.proprio == 0).mean():.1f}%' if ee_ok else 'falta o Earth Engine'
        L.append(f'| {c} | {len(g)} | {100 * g.mesmo_pixel.mean():.1f}% | {dd.median():.1f} / {dd.quantile(0.95):.1f} / '
                 f'{dd.max():.1f} km | {len(fora)}' + (f' ({", ".join(fora.codigo)})' if len(fora) else '') + f' | {(npx.no_pixel >= 2).sum()} de {len(npx)} | {prop} | {alt_txt} | {alt300} |')
    L += ['', '## Bacias (escoamento, evapotranspiração real)', '',
          f'{len(b)} bacias do CAMELS-BR. Média ponderada pela área do pixel dentro do polígono (reduceRegions com a '
          'grade do SAB). Tamanho em pixels de 0,1°:', '',
          '| Faixa | Bacias |', '|---|---|']
    for lo, hi, nome in ((0, 5, '< 5 pixels (a média pesa poucos pixels: aviso)'), (5, 50, '5–50'), (50, 500, '50–500'),
                         (500, 1e9, '> 500')):
        L.append(f'| {nome} | {int(((b.pixels >= lo) & (b.pixels < hi)).sum())} |')
    L += ['', '## Leitura', '',
          '- "Pixel usado = recalculado" abaixo de 100% é defeito: o teste daquele conjunto é refeito.',
          '- A distância ao centro vai até ~7,8 km (meia diagonal do pixel); é a escala do que o SAB representa.',
          '- Pontos em pixel preenchido e com |Δ altitude| > 300 m saem marcados em `A0_pontos.csv` e os testes M1, P1 e P2 '
          'mostram as medidas com e sem eles (regras 4 e 5).']
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, 'A0_ALINHAMENTO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    d.to_csv(os.path.join(SAIDA, 'A0_pontos.csv'), index=False)
    print('\n'.join(L), flush=True)


def sintetico():
    lin, col = pixel([5.4 - 0.05, 5.4 - 0.15, -33.0], [-73.9 + 0.05, -73.9 + 0.25, -53.0])
    assert list(lin) == [0, 1, int((5.4 + 33.0) / DX)] and list(col) == [0, 2, int((73.9 - 53.0) / DX)]
    print('A0 sintético: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    d, b = conjuntos(), bacias()
    ee_ok = os.environ.get('D37A0_LOCAL') != '1'
    if ee_ok:
        d = com_ee(d)
    relatorio(d, b, ee_ok)
