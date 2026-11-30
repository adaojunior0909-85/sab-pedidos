# Dados do mapa da capa da página de pedido: média anual de 1991–2020 do SAB (precipitação, temperatura máxima e
# mínima do ar) em células de 0,5°, para desenhar o Brasil em mosaico. Só leitura. Saída: pesquisa/dados/capa_mapa.csv
#     python pesquisa/capa_mapa.py
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar)

col = ee.ImageCollection(sp.SAB).filterDate('1991-01-01', '2021-01-01').map(
    lambda i: ec.padronizar(i).select(['pr_mm', 'tmax_C', 'tmin_C']))
pr = col.select('pr_mm').sum().divide(30).rename('precipitacao_mm_ano')
tt = col.select(['tmax_C', 'tmin_C']).mean().rename(['tmax_C', 'tmin_C'])
img = pr.addBands(tt).toFloat().setDefaultProjection(crs=sp.CRS, crsTransform=sp.TRANSFORM)   # a soma perde a projeção
grade = ee.Projection('EPSG:4326').scale(0.5, 0.5)
media = img.reduceResolution(ee.Reducer.mean(), maxPixels=1024).reproject(grade)
pts = media.addBands(ee.Image.pixelLonLat()).sample(region=ee.Geometry.Rectangle([-74.5, -34.5, -28.5, 5.5]),
                                                    projection=grade, geometries=False, dropNulls=True)
d = pd.DataFrame([f['properties'] for f in pts.getInfo()['features']])
d = d.rename(columns={'longitude': 'lon', 'latitude': 'lat'}).round(2)
os.makedirs(os.path.join(AQUI, 'dados'), exist_ok=True)
d.to_csv(os.path.join(AQUI, 'dados', 'capa_mapa.csv'), index=False)
print(f'✅ {len(d)} células; precipitação {d.precipitacao_mm_ano.min():.0f}–{d.precipitacao_mm_ano.max():.0f} mm/ano')
