# D13, Etapa A (../PROTOCOLO_D13_UMIDADE_SOLO.md): a umidade do solo nos 2.000 pixels do D9-B, todos os dias de
# 01/2024 até o último dia gravado (rotas ERA5 e GFS) e o dia 15 de cada mês de 1961–2023. Só LÊ o Earth Engine.
# Por pixel-dia: umidade 0–5 e 0–100 cm ENTREGUE (a leitura dos pedidos), o teto do mês, a chuva do SAB, a versão do dia
# (definitiva, provisoria_era5, provisoria_gfs...), o ERA5-Land bruto do dia, o SMAP L3 (manhã) e o SMAP L4 (média do
# dia). Uma vez: argila e areia (OpenLandMap) para a porosidade. Saída: pesquisa/resultados_d13/dias/<ano>.csv.gz e
# solo_pontos.csv (retoma; TEMPO_MAX_MIN; código 3 se faltar).
#     python pesquisa/solo/d13_extrair.py
import datetime as dt
import glob
import json
import os
import sys
import time

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'escoamento'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar)

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d13')
DIAS = os.path.join(RAIZ, 'grandes', 'd13', 'dias') if os.environ.get('D13_DIARIO_2015') else os.path.join(SAIDA, 'dias')
PONTOS = os.path.join(RAIZ, 'pesquisa', 'resultados_d9b', 'pontos.json')
ERA5D = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR')
SMAP3 = ee.ImageCollection('NASA/SMAP/SPL3SMP_E/006')
SMAP4 = ee.ImageCollection('NASA/SMAP/SPL4SMGP/008')


def pontos():
    p = json.load(open(PONTOS))
    return ee.FeatureCollection([ee.Feature(ee.Geometry.Point([x['lon'], x['lat']]), {'ponto': x['ponto']}) for x in p])


def datas():
    ultimo = ee.Date(ee.ImageCollection(sp.SAB).sort('system:time_start', False).first().get('system:time_start'))
    ultimo = dt.date.fromisoformat(ultimo.format('YYYY-MM-dd').getInfo())
    if os.environ.get('D13_DIARIO_2015'):     # [emenda 4] todos os dias de 2015–2023 (etapa B), no artefato
        d, x = [], dt.date(2015, 1, 1)
        while x <= dt.date(2023, 12, 31):
            d.append(x)
            x += dt.timedelta(days=1)
        return d
    d = [dt.date(a, m, 15) for a in range(1961, 2024) for m in range(1, 13)]
    x = dt.date(2024, 1, 1)
    while x <= ultimo:
        d.append(x)
        x += dt.timedelta(days=1)
    return d


def vazio(nomes):
    return ee.Image.constant([-9999.0] * len(nomes)).rename(nomes)


def imagem(dia):
    d = ee.Date(dia.isoformat())
    d1 = d.advance(1, 'day')
    sab = ee.ImageCollection(sp.SAB).filterDate(d, d1)
    i = ec.padronizar(sab.first())
    versao = ee.String(ee.Algorithms.If(sab.first().propertyNames().contains('versao'), sab.first().get('versao'), 'definitiva'))
    alg = ee.String(ee.Algorithms.If(sab.first().propertyNames().contains('versao_algoritmo'),
                                     sab.first().get('versao_algoritmo'), 'V1.0'))
    c = sp._correcao_mes(dia.month)
    v10 = alg.equals('V1.0')
    s5 = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_5cm_m3_m3').multiply(c.select('c_ssur'))
                                   .min(c.select('teto_ssur')), i.select('soil_moisture_0_5cm_m3_m3')))
    s100 = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_100cm_m3_m3').multiply(c.select('c_swat'))
                                     .min(c.select('teto_swat')), i.select('soil_moisture_0_100cm_m3_m3')))
    era = ERA5D.filterDate(d, d1)
    e = ee.Image(ee.Algorithms.If(era.size().gt(0), era.first(), ee.Image(ERA5D.first()).multiply(0).selfMask()))
    e100 = e.expression('(l1*7 + l2*21 + l3*72) / 100', {'l1': e.select('volumetric_soil_water_layer_1'),
                                                         'l2': e.select('volumetric_soil_water_layer_2'),
                                                         'l3': e.select('volumetric_soil_water_layer_3')})
    s3 = SMAP3.filterDate(d, d1).select('soil_moisture_am')
    s4 = SMAP4.filterDate(d, d1).select(['sm_surface', 'sm_rootzone'])
    img = ee.Image.cat([
        s5.rename('sm5'), s100.rename('sm100'), c.select('teto_ssur').rename('teto5'), c.select('teto_swat').rename('teto100'),
        i.select('pr_mm').rename('chuva'),
        e.select('volumetric_soil_water_layer_1').rename('era5_sm5'), e100.rename('era5_sm100'),
        ee.Image(ee.Algorithms.If(s3.size().gt(0), s3.mean(), vazio(['soil_moisture_am']))).rename('smap3'),
        ee.Image(ee.Algorithms.If(s4.size().gt(0), s4.mean(), vazio(['sm_surface', 'sm_rootzone']))).rename(['smap4_sm5', 'smap4_raiz'])
    ]).toFloat()
    return img, versao


def solo_pontos(pts):
    arq = os.path.join(SAIDA, 'solo_pontos.csv')
    if os.path.exists(arq):
        return
    cl = ee.Image('OpenLandMap/SOL/SOL_CLAY-WFRACTION_USDA-3A1A1A_M/v02').select(['b0', 'b60'], ['argila_0', 'argila_60'])
    sa = ee.Image('OpenLandMap/SOL/SOL_SAND-WFRACTION_USDA-3A1A1A_M/v02').select(['b0', 'b60'], ['areia_0', 'areia_60'])
    fs = ee.Image.cat([cl, sa]).reduceRegions(collection=pts, reducer=ee.Reducer.first(), scale=250).getInfo()['features']
    pd.DataFrame([f['properties'] for f in fs]).to_csv(arq, index=False)


def main():
    if os.environ.get('D13_DIARIO_2015'):     # junta o que rodadas anteriores guardaram no artefato
        sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = os.path.dirname(DIAS)
        d17_pixels.restaurar()
    os.makedirs(DIAS, exist_ok=True)
    pts = pontos()
    solo_pontos(pts)
    todas = datas()
    feitos = set()
    for a in glob.glob(os.path.join(DIAS, '*.csv.gz')):
        feitos |= set(pd.read_csv(a, usecols=['data']).data)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    por_ano = {}
    for dia in [x for x in todas if x.isoformat() not in feitos]:
        if time.time() > limite:
            break
        img, versao = imagem(dia)
        for tentativa in range(4):
            try:
                fs = img.reduceRegions(collection=pts, reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                                       tileScale=4).getInfo()['features']
                v = versao.getInfo()
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {dia}: {str(e)[:120]}', flush=True)
                time.sleep(20 * (tentativa + 1))
        else:
            raise RuntimeError(f'{dia}: não deu')
        por_ano.setdefault(dia.year, []).append(pd.DataFrame([{'data': dia.isoformat(), 'versao': v, **f['properties']}
                                                              for f in fs]))
        if sum(len(x) for x in por_ano.values()) >= 30:
            gravar(por_ano)
            por_ano = {}
    gravar(por_ano)
    restantes = [x for x in datas() if x.isoformat() not in lidos()]
    print(f'Dias que faltam: {len(restantes)}')
    if restantes:
        raise SystemExit(3)


def lidos():
    s = set()
    for a in glob.glob(os.path.join(DIAS, '*.csv.gz')):
        s |= set(pd.read_csv(a, usecols=['data']).data)
    return s


def gravar(por_ano):
    for ano, partes in por_ano.items():
        arq = os.path.join(DIAS, f'{ano}.csv.gz')
        novo = pd.concat(partes).replace(-9999.0, float('nan'))
        if os.path.exists(arq):
            novo = pd.concat([pd.read_csv(arq), novo])
        novo.round(4).to_csv(arq, index=False)
        print(f'   {ano}: {novo.data.nunique()} dias', flush=True)


if __name__ == '__main__':
    main()
