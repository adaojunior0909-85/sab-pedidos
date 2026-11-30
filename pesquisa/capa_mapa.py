# Dados do mapa da capa da página de pedido: média anual de 1961–2025 do SAB (pedido do responsável: o período mais longo) (precipitação, temperatura máxima e
# mínima do ar) em células de 0,5° (tabela) e o mapa da precipitação em PNG na resolução nativa (0,1°). Só leitura. Saída: pesquisa/dados/capa_mapa.csv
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

col = ee.ImageCollection(sp.SAB).filterDate('1961-01-01', '2026-01-01').map(   # série inteira (1961–2025)
    lambda i: ec.padronizar(i).select(['pr_mm', 'tmax_C', 'tmin_C']))
pr = col.select('pr_mm').sum().divide(65).rename('precipitacao_mm_ano')
tt = col.select(['tmax_C', 'tmin_C']).mean().rename(['tmax_C', 'tmin_C'])
img = pr.addBands(tt).toFloat().setDefaultProjection(crs=sp.CRS, crsTransform=sp.TRANSFORM)   # a soma perde a projeção
grade = ee.Projection('EPSG:4326').scale(0.5, 0.5)
media = img.reduceResolution(ee.Reducer.mean(), maxPixels=1024).reproject(grade)
pts = media.addBands(ee.Image.pixelLonLat()).sample(region=ee.Geometry.Rectangle([-74.5, -34.5, -28.5, 5.5]),
                                                    projection=grade, geometries=False, dropNulls=True)
# [pedido do responsável] o mapa na resolução NATIVA (0,1°): imagem PNG gerada no Earth Engine, leve para a página
import urllib.request  # noqa: E402
PALETA = ['e8d9a8', 'c9dcae', '9fd0c9', '6db3d1', '3f93c6', '1b6fac', '0b4f8a', '062d57']
url = pr.updateMask(ee.Image(ee.ImageCollection(sp.SAB).first()).select(0).mask()).getThumbURL({
    'min': 400, 'max': 3800, 'palette': PALETA, 'region': ee.Geometry.Rectangle([-74.0, -34.0, -34.6, 5.4], None, False),
    'dimensions': 800, 'format': 'png', 'crs': 'EPSG:4326'})
with urllib.request.urlopen(url, timeout=300) as r, open(os.path.join(AQUI, 'dados', 'capa_mapa_01.png'), 'wb') as f:
    f.write(r.read())
print('✅ mapa 0,1° em PNG:', os.path.getsize(os.path.join(AQUI, 'dados', 'capa_mapa_01.png')) // 1024, 'KB')
d = pd.DataFrame([f['properties'] for f in pts.getInfo()['features']])
d = d.rename(columns={'longitude': 'lon', 'latitude': 'lat'}).round(2)
os.makedirs(os.path.join(AQUI, 'dados'), exist_ok=True)
d.to_csv(os.path.join(AQUI, 'dados', 'capa_mapa.csv'), index=False)
print(f'✅ {len(d)} células; precipitação {d.precipitacao_mm_ano.min():.0f}–{d.precipitacao_mm_ano.max():.0f} mm/ano')
