# D37, emenda 2, A0: auditoria do alinhamento (pixel, posição, preenchimento do litoral, altitude, estações por
# pixel, tamanho das bacias) de todos os conjuntos de verdade usados nas conferências do SAB_V2.
# Regras: pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md, emenda 2, seção A (fixada antes, commit ab9e2a3).
# SÓ LEITURA no Earth Engine (máscara do SAB_V1 e altitude SRTM 90 m na grade do SAB). Saídas:
# pesquisa/resultados_d37/A0_ALINHAMENTO.md e A0_pontos.csv (uma linha por estação/posto/ponto, para os outros testes).
#     python pesquisa/sab_v2/d37_a0.py            (D37A0_LOCAL=1: só a parte sem o Earth Engine)
import json
import os
import time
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

    def consulta(lote):
        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon_c, r.lat_c]), {'lin': int(r.lin), 'col': int(r.col)})
                                   for r in lote.itertuples()])
        fs = img.reduceRegions(collection=fc, reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                               tileScale=16).getInfo()['features']
        return [f['properties'] for f in fs]

    linhas = em_pedacos(px, consulta)
    e = conferir_pedacos(px, linhas)
    return d.merge(e[['lin', 'col', 'proprio', 'alt_pixel']], on=['lin', 'col'], how='left')


# [07/12, pedido do responsável: "já faça a divisão para que os dados sejam baixados com segurança e precisão"]
# A 1ª tentativa (2.000 pixels por consulta) estourou a memória do Earth Engine. Agora: lotes de 250 pixels; se um lote
# estourar a memória ou o tempo, ele é partido ao meio até 10 pixels; erro que não é de tamanho para tudo. O cálculo de
# cada pixel não muda (mesma imagem, mesmo redutor, mesma grade), só o tamanho do pedido. No fim, cada pixel tem de voltar
# exatamente uma vez: nenhum a menos, nenhum repetido.
LOTE, LOTE_MIN = 250, 10
ERROS_DE_TAMANHO = ('memory', 'timed out', 'timeout', 'too many', 'computation time', 'aborted', 'capacity')


def em_pedacos(px, consulta, lote=LOTE, eco=True):
    linhas, feitos = [], 0

    def pedir(parte):
        for k in range(3):
            try:
                return consulta(parte)
            except Exception as x:  # noqa: BLE001
                msg = str(x).lower()
                if any(t in msg for t in ERROS_DE_TAMANHO) and len(parte) > LOTE_MIN:
                    meio = len(parte) // 2
                    if eco:
                        print(f'   lote de {len(parte)} pixels grande demais ({str(x)[:60]}): partido em 2', flush=True)
                    return pedir(parte.iloc[:meio]) + pedir(parte.iloc[meio:])
                if any(t in msg for t in ERROS_DE_TAMANHO + ('503', '500', 'unavailable', 'quota')) and k < 2:
                    time.sleep(30 * (k + 1))
                    continue
                raise
        raise RuntimeError('lote sem resposta')

    for k in range(0, len(px), lote):
        linhas += pedir(px.iloc[k:k + lote])
        feitos = min(k + lote, len(px))
        if eco and (feitos % 2000 < lote or feitos == len(px)):
            print(f'   Earth Engine: {feitos} de {len(px)} pixels', flush=True)
    return linhas


def conferir_pedacos(px, linhas):
    e = pd.DataFrame(linhas)
    for c in ('proprio', 'alt_pixel'):
        if c not in e:
            e[c] = np.nan
    chave = set(zip(px.lin.astype(int), px.col.astype(int)))
    volta = list(zip(e.lin.astype(int), e.col.astype(int)))
    rep = len(volta) - len(set(volta))
    falta = chave - set(volta)
    sobra = set(volta) - chave
    if rep or falta or sobra:
        raise RuntimeError(f'pedaços não conferem: {len(falta)} pixels faltando, {rep} repetidos, {len(sobra)} a mais')
    print(f'   conferência dos pedaços: {len(e)} pixels, cada um exatamente uma vez', flush=True)
    return e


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
    # pedaços: um lote acima de 37 pixels "estoura a memória"; tem de voltar tudo, uma vez só, na mesma ordem
    px = pd.DataFrame({'lin': np.arange(1000) // 40, 'col': np.arange(1000) % 40})
    chamadas = []

    def falsa(lote):
        chamadas.append(len(lote))
        if len(lote) > 37:
            raise Exception('User memory limit exceeded.')
        return [{'lin': int(r.lin), 'col': int(r.col), 'proprio': 1, 'alt_pixel': float(r.lin * 7 + r.col)} for r in lote.itertuples()]
    e = conferir_pedacos(px, em_pedacos(px, falsa, eco=False))
    assert len(e) == 1000 and max(c for c in chamadas if c <= 37) <= 37
    assert (e.alt_pixel.values == (px.lin * 7 + px.col).values).all()
    try:
        conferir_pedacos(px, em_pedacos(px.iloc[:500], falsa, eco=False))
        raise AssertionError('faltando pixels e passou')
    except RuntimeError:
        pass

    def quebrada(lote):
        raise Exception('Asset not found')
    try:
        em_pedacos(px, quebrada, eco=False)
        raise AssertionError('erro de verdade e passou')
    except Exception as x:  # noqa: BLE001
        assert 'Asset not found' in str(x)
    print('A0 sintético: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    d, b = conjuntos(), bacias()
    ee_ok = os.environ.get('D37A0_LOCAL') != '1'
    if ee_ok:
        d = com_ee(d)
    relatorio(d, b, ee_ok)
