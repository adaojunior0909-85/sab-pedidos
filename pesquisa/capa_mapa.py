# Mapas da capa da página de pedido: médias de TODA a série do SAB (1961–2025; pedido do responsável: o período mais
# longo) na resolução nativa (0,1°): precipitação média anual e médias da temperatura máxima e da mínima do ar.
# Só leitura. A soma de 65 anos numa chamada passa do tempo do Earth Engine: soma-se por década (computePixels, grade
# do SAB) e junta-se aqui. Saídas: pesquisa/dados/capa_mapa_<precipitacao|tmax|tmin>.png e capa_mapa.csv (0,5°).
#     python pesquisa/capa_mapa.py
import os
import sys

import numpy as np
import pandas as pd
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar)

DX = sp.TRANSFORM[0]
X0, Y0 = sp.TRANSFORM[2], sp.TRANSFORM[5]
W, H = 394, 394                                   # de −73,9 a ~−34,5 e de 5,4 a ~−34,0
CHUVA = ['e8d9a8', 'c9dcae', '9fd0c9', '6db3d1', '3f93c6', '1b6fac', '0b4f8a', '062d57']
TEMP = ['313695', '4575b4', '74add1', 'abd9e9', 'fee090', 'fdae61', 'f46d43', 'd73027', 'a50026']
DECADAS = [(1961, 1970), (1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020), (2021, 2025)]


def somas(a0, a1):
    col = ee.ImageCollection(sp.SAB).filterDate(f'{a0}-01-01', f'{a1 + 1}-01-01').map(
        lambda i: ec.padronizar(i).select(['pr_mm', 'tmax_C', 'tmin_C']))
    img = col.sum().addBands(col.select('pr_mm').count().rename('n')).toFloat()
    for t in range(4):
        try:
            a = ee.data.computePixels({'expression': img, 'fileFormat': 'NUMPY_NDARRAY', 'grid': {
                'dimensions': {'width': W, 'height': H}, 'crsCode': 'EPSG:4326',
                'affineTransform': {'scaleX': DX, 'shearX': 0, 'translateX': X0, 'shearY': 0, 'scaleY': -DX, 'translateY': Y0}}})
            return {k: np.array(a[k], float) for k in a.dtype.names}
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {a0}–{a1}: {str(e)[:150]}', flush=True)
    raise RuntimeError(f'{a0}–{a1}: não deu')


def png(v, vmin, vmax, paleta, arq):
    cores = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in paleta], float)
    x = np.clip((v - vmin) / (vmax - vmin), 0, 1) * (len(cores) - 1)
    k = np.clip(np.floor(np.nan_to_num(x)).astype(int), 0, len(cores) - 2)
    f = (np.nan_to_num(x) - k)[..., None]
    rgb = cores[k] * (1 - f) + cores[k + 1] * f
    rgba = np.dstack([rgb, np.where(np.isfinite(v), 255, 0)]).astype(np.uint8)
    Image.fromarray(rgba, 'RGBA').resize((W * 2, H * 2), Image.NEAREST).save(arq, optimize=True)
    print(f'✅ {os.path.basename(arq)}: {os.path.getsize(arq) // 1024} KB ({vmin}–{vmax})', flush=True)


def main():
    tot = None
    for a0, a1 in DECADAS:
        s = somas(a0, a1)
        tot = s if tot is None else {k: tot[k] + s[k] for k in s}
        print(f'   {a0}–{a1}: ok', flush=True)
    n = np.where(tot['n'] > 0, tot['n'], np.nan)
    anos = n / 365.25
    pr = tot['pr_mm'] / anos
    tmax, tmin = tot['tmax_C'] / n, tot['tmin_C'] / n
    pr[n < 365 * 50] = np.nan                     # pixel sem a série quase toda fica de fora
    os.makedirs(os.path.join(AQUI, 'dados'), exist_ok=True)
    for nome, v, vmin, vmax, pal in (('precipitacao', pr, 400, 3800, CHUVA), ('tmax', tmax, 20, 34, TEMP),
                                     ('tmin', tmin, 8, 24, TEMP)):
        png(np.where(np.isfinite(pr), v, np.nan), vmin, vmax, pal, os.path.join(AQUI, 'dados', f'capa_mapa_{nome}.png'))
    # tabela de 0,5° (blocos de 5 × 5 pixels)
    L = []
    for i in range(0, H - 4, 5):
        for j in range(0, W - 4, 5):
            b = pr[i:i + 5, j:j + 5]
            if np.isfinite(b).sum() >= 5:
                L.append({'lon': round(X0 + (j + 2.5) * DX, 2), 'lat': round(Y0 - (i + 2.5) * DX, 2),
                          'precipitacao_mm_ano': round(float(np.nanmean(b)), 1),
                          'tmax_C': round(float(np.nanmean(tmax[i:i + 5, j:j + 5])), 2),
                          'tmin_C': round(float(np.nanmean(tmin[i:i + 5, j:j + 5])), 2)})
    d = pd.DataFrame(L)
    d.to_csv(os.path.join(AQUI, 'dados', 'capa_mapa.csv'), index=False)
    print(f'✅ {len(d)} células de 0,5°; precipitação {np.nanmin(pr):.0f}–{np.nanmax(pr):.0f} mm/ano; '
          f'Tmax {np.nanmin(tmax):.1f}–{np.nanmax(tmax):.1f} °C; Tmin {np.nanmin(tmin):.1f}–{np.nanmax(tmin):.1f} °C')


if __name__ == '__main__':
    main()
