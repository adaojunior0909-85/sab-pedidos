# D15 (pesquisa/PROTOCOLO_D15_TEMPERATURA_SOLO_FOLHA.md, emendas 1–2): séries diárias nos 2.000 pixels do D9-B.
# Só LÊ o Earth Engine. Roda na fila; retomável (código 3); dados grandes em grandes/d15/ (artefato do GitHub, como o D17).
#   sab:   tsolo, tfolha, tmax, tmin, rs, sm5 (gravadas), 1981–2026 (2026: só dias ERA5)
#   myd/mod: MODIS LST dia e noite (Aqua 2002–2025; Terra 2000–2025), média do pixel de 0,1° com QC bom e ≥ 50% coberto
#   gldas: temperatura da superfície e do solo 0–10 cm, média do dia, 2020–2026
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'escoamento'))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'chuva'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar)
import d17_pixels as P17  # noqa: E402  (restaurar o artefato)

GRANDES = os.path.join(RAIZ, 'grandes', 'd15')
LOTE = 250
DX = sp.TRANSFORM[0]
VARS_SAB = {'tsolo_C': 'tsolo', 'tfolha_C': 'tfolha', 'tmax_C': 'tmax', 'tmin_C': 'tmin', 'rs': 'rs',
            'soil_moisture_0_5cm_m3_m3': 'sm5'}


def pontos():
    p = json.load(open(os.path.join(RAIZ, 'pesquisa', 'resultados_d9b', 'pontos.json')))
    for x in p:          # centro do pixel de 0,1° da grade do SAB
        c = int((x['lon'] - sp.TRANSFORM[2]) // DX)
        r = int((sp.TRANSFORM[5] - x['lat']) // DX)
        x['lon0'], x['lat0'] = sp.TRANSFORM[2] + c * DX, sp.TRANSFORM[5] - r * DX
    return p


def fc(p, quadrado):
    if quadrado:
        g = [ee.Geometry.Rectangle([x['lon0'], x['lat0'] - DX, x['lon0'] + DX, x['lat0']]) for x in p]
    else:
        g = [ee.Geometry.Point([x['lon0'] + DX / 2, x['lat0'] - DX / 2]) for x in p]
    return ee.FeatureCollection([ee.Feature(gg, {'ponto': x['ponto']}) for gg, x in zip(g, p)])


def data_nome(i, b):
    return ee.String(b).cat('_').cat(ee.Date(i.get('system:time_start')).format('YYYYMMdd'))


def colecao(fonte, ano):
    ini, fim = f'{ano}-01-01', f'{ano + 1}-01-01'
    if fonte == 'sab':
        col = ee.ImageCollection(sp.SAB).filterDate(ini, fim) \
            .filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
        nomes = list(VARS_SAB.values())
        return col.map(lambda i: ec.padronizar(i).select(list(VARS_SAB), nomes).toFloat())
    if fonte in ('myd', 'mod'):
        cid = 'MODIS/061/MYD11A1' if fonte == 'myd' else 'MODIS/061/MOD11A1'

        def lst(i):
            d = i.select('LST_Day_1km').updateMask(i.select('QC_Day').bitwiseAnd(3).eq(0))
            n = i.select('LST_Night_1km').updateMask(i.select('QC_Night').bitwiseAnd(3).eq(0))
            return ee.Image.cat([d, n]).multiply(0.02).subtract(273.15).rename(['dia', 'noite']).toFloat() \
                .copyProperties(i, ['system:time_start'])
        return ee.ImageCollection(cid).filterDate(ini, fim).map(lst)
    g = ee.ImageCollection('NASA/GLDAS/V021/NOAH/G025/T3H').filterDate(ini, fim).select(
        ['AvgSurfT_inst', 'SoilTMP0_10cm_inst'], ['tsup', 'tsolo10'])
    # só até o último dia com dado (o GLDAS-2.1 sai com ~2 meses de atraso; dia sem imagem quebrava a média)
    ultimo = ee.Date(g.aggregate_max('system:time_start'))
    dias = ee.List.sequence(0, ultimo.difference(ee.Date(ini), 'day').floor())
    return ee.ImageCollection(dias.map(lambda k: g.filterDate(ee.Date(ini).advance(k, 'day'),
                                                              ee.Date(ini).advance(ee.Number(k).add(1), 'day'))
                                       .mean().subtract(273.15).toFloat()
                                       .set('system:time_start', ee.Date(ini).advance(k, 'day').millis())))


def um_lote(fonte, ano, k, p):
    arq = os.path.join(GRANDES, fonte, f'{ano}_{k:02d}.npz')
    if os.path.exists(arq):
        return 0
    col = colecao(fonte, ano)
    img = col.map(lambda i: i.rename(i.bandNames().map(lambda b: data_nome(i, b)))).toBands()
    modis = fonte in ('myd', 'mod')
    if modis:
        red = ee.Reducer.mean().combine(ee.Reducer.count(), sharedInputs=True)
        kw = dict(reducer=red, scale=1000, tileScale=4)
    else:
        kw = dict(reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=4)
    if os.environ.get('UM_POR_VEZ') == '1':
        # [05/12, regra do responsável: "1 por vez fazendo o download"] um pedido por ponto do lote (pede, baixa, só
        # então o próximo); o arquivo do lote é o mesmo e as contas não mudam
        r = []
        for x in p:
            for tentativa in range(4):
                try:
                    r += img.reduceRegions(collection=fc([x], modis), **kw).getInfo()['features']
                    break
                except Exception as e:  # noqa: BLE001
                    print(f'   ⚠️ {fonte} {ano} lote {k} ponto {x["ponto"]}: {str(e)[:120]}', flush=True)
                    time.sleep(20 * (tentativa + 1))
            else:
                raise RuntimeError(f'{fonte} {ano} lote {k} ponto {x["ponto"]}: não deu')
    else:
        for tentativa in range(4):
            try:
                r = img.reduceRegions(collection=fc(p, modis), **kw).getInfo()['features']
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {fonte} {ano} lote {k}: {str(e)[:150]}', flush=True)
                time.sleep(20 * (tentativa + 1))
        else:
            raise RuntimeError(f'{fonte} {ano} lote {k}: não deu')
    linhas = {f['properties']['ponto']: f['properties'] for f in r}
    pts = [x['ponto'] for x in p]
    chaves = sorted({b for v in linhas.values() for b in v if b != 'ponto'})
    if modis:       # média só com ≥ 50% do pixel de 0,1° coberto (~120 pixels de 1 km)
        base = sorted({b[:-5] for b in chaves if b.endswith('_mean')})
        val = np.full((len(pts), len(base)), np.nan, np.float32)
        for i, pt in enumerate(pts):
            v = linhas.get(pt, {})
            for j, b in enumerate(base):
                if v.get(b + '_mean') is not None and (v.get(b + '_count') or 0) >= 60:
                    val[i, j] = v[b + '_mean']
        chaves = base
    else:
        val = np.full((len(pts), len(chaves)), np.nan, np.float32)
        for i, pt in enumerate(pts):
            v = linhas.get(pt, {})
            for j, b in enumerate(chaves):
                if v.get(b) is not None:
                    val[i, j] = v[b]
    # nome da banda: <índice>_<variável>_<AAAAMMDD> -> guarda '<variável>_<AAAAMMDD>'
    nomes = ['_'.join(b.split('_')[-2:]) for b in chaves]
    np.savez_compressed(arq, ponto=np.array(pts), banda=np.array(nomes), val=val)
    return 1


def main():
    P17.GRANDES = GRANDES
    P17.restaurar()
    p = pontos()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    tarefas = [(f, a, k) for f, anos in [('gldas', range(2020, 2027)), ('myd', range(2002, 2027)),
                                         ('sab', range(1981, 2027)), ('mod', range(2000, 2026))]
               for a in anos for k in range(0, len(p), LOTE)]
    for f in ('sab', 'myd', 'mod', 'gldas'):
        os.makedirs(os.path.join(GRANDES, f), exist_ok=True)
    falta = [t for t in tarefas if not os.path.exists(os.path.join(GRANDES, t[0], f'{t[1]}_{t[2] // LOTE:02d}.npz'))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    t0, feitos = time.time(), 0
    with ThreadPoolExecutor(int(os.environ.get('D15_THREADS') or 6)) as ex:
        for i in range(0, len(falta), 12):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
                raise SystemExit(3)
            feitos += sum(ex.map(lambda t: um_lote(t[0], t[1], t[2] // LOTE, p[t[2]:t[2] + LOTE]), falta[i:i + 12]))
            print(f'   lotes: {feitos} de {len(falta)} ({(time.time() - t0) / 60:.0f} min)', flush=True)
    print('✅ D15: extração pronta', flush=True)


if __name__ == '__main__':
    main()
