"""Altitude do pixel de 0,1° (RP-1): média da banda mea do USGS/GMTED2010_FULL na célula, na grade de 452 × 391 do SAB_V2.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Altitude do pixel"): "escrever a leitura da altitude de cada
pixel da grade de 452 × 391 pela RP-1 (média da banda mea do USGS/GMTED2010_FULL na célula), sem chamar o Earth Engine nos
testes. Nas estações segue a altitude já decidida (cadastro ou SRTM). Rodar a leitura de verdade pede outro "pode" meu."
Teste pesquisa/sab_v2/teste_altitude_pixel_d39.py, escrito antes, com o Earth Engine de mentira.

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - RP-1 (l.664-665): a altitude do pixel de 0,1° é a média da banda mea do USGS/GMTED2010_FULL (7,5″) na célula;
  - grade do SAB_V2 (l.327-328): 452 × 391 pixels, afim [0,09999847412109375; 0; −74,0; 0; −0,09999847412109375;
    5,300001621246338] (a mesma da BP-1, regras['pixel']). Não é a afim do sab_pedido.TRANSFORM, usada nas medidas do D37.

O módulo não importa o Earth Engine: quem chama passa o `ee` já iniciado. Só leitura (computePixels); nada é gravado.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ "média na célula" = reduceResolution(mean) do Earth Engine, que pesa cada pixel de 7,5″ pela fração dele dentro da célula;
  ⚠ célula sem nenhum dado sai NaN (o computePixels devolveria 0 no mascarado: por isso o unmask com o marcador);
  ⚠ a leitura vai em pedaços de LINHAS_POR_PEDIDO linhas, só para o pedido não estourar o tempo ou a memória.
"""
import numpy as np

BANDA, ATIVO = 'mea', 'USGS/GMTED2010_FULL'
CRS = 'EPSG:4326'
SEM_DADO = -32768.0                      # marcador de implementação: nenhuma altitude chega a ele
LINHAS_POR_PEDIDO = 50


def afim(regras):
    """[passo, 0, oeste, 0, −passo, norte] da grade do SAB_V2 (regras['pixel'])."""
    rp = regras['pixel']
    p = float(rp['passo'])
    return [p, 0, float(rp['origem_oeste']), 0, -p, float(rp['origem_norte'])]


def altitude_dos_pixels(ee, regras):
    """Arranjo (linhas, colunas), linha 0 ao norte e coluna 0 a oeste, com a altitude da RP-1 em metros (NaN sem dado)."""
    rp = regras['pixel']
    colunas, linhas = int(rp['colunas']), int(rp['linhas'])
    a = afim(regras)
    img = (ee.Image(ATIVO).select(BANDA)
           .reduceResolution(ee.Reducer.mean(), maxPixels=65535)
           .reproject(crs=CRS, crsTransform=a)
           .unmask(SEM_DADO, False))
    out = np.empty((linhas, colunas), np.float64)
    for l0 in range(0, linhas, LINHAS_POR_PEDIDO):
        n = min(LINHAS_POR_PEDIDO, linhas - l0)
        r = ee.data.computePixels({'expression': img, 'fileFormat': 'NUMPY_NDARRAY', 'grid': {
            'dimensions': {'width': colunas, 'height': n}, 'crsCode': CRS,
            'affineTransform': {'scaleX': a[0], 'shearX': 0, 'translateX': a[2], 'shearY': 0, 'scaleY': a[4],
                                'translateY': a[5] + l0 * a[4]}}})
        v = np.asarray(r[BANDA], np.float64)
        if v.shape != (n, colunas):
            raise ValueError(f'leitura da altitude: veio {v.shape} em vez de {(n, colunas)}')
        out[l0:l0 + n] = v
    out[out == SEM_DADO] = np.nan
    return out
