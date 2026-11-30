# Protocolo D9-B, Etapa A (../PROTOCOLO_D9B_SATURACAO.md): série mensal de 2.000 pixels entregues sorteados (semente
# 2026), 1961 a 10/2026. Só LÊ o Earth Engine. Por pixel-mês: P (chuva do SAB), S0 (escoamento superficial entregue),
# SUB (subsuperficial entregue), SM (umidade 0–100 cm entregue, média), TP, SRO e SME (chuva, escoamento superficial e
# umidade 0–100 cm do ERA5-Land, MONTHLY_AGGR). Um CSV por ano em pesquisa/resultados_d9b/anos/ (retoma;
# TEMPO_MAX_MIN; código 3 se faltarem anos). Análise: d9b_analise.py.
#     python pesquisa/escoamento/d9b_extrair.py
import glob
import json
import os
import sys
import time

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'auditoria_v2'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar, ERA5M)
import auditoria_geral as A  # noqa: E402  (o mesmo sorteio de pontos, com outro tamanho)

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d9b')
ANOS = os.path.join(SAIDA, 'anos')
ARQ_PONTOS = os.path.join(SAIDA, 'pontos.json')
CAMPOS = ('P', 'S0', 'SUB', 'SM', 'TP', 'SRO', 'SME')


def pontos():
    if not os.path.exists(ARQ_PONTOS):
        A.N_PONTOS = 2000
        fc = A.pontos().getInfo()['features']
        json.dump([{'ponto': f['properties']['ponto'], 'lon': f['properties']['lon'], 'lat': f['properties']['lat'],
                    'uf': f['properties']['uf']} for f in fc], open(ARQ_PONTOS, 'w'), ensure_ascii=False)
    p = json.load(open(ARQ_PONTOS))
    return ee.FeatureCollection([ee.Feature(ee.Geometry.Point([x['lon'], x['lat']]), {'ponto': x['ponto']}) for x in p])


def pilha_do_ano(ano):
    bandas = []
    for m in range(1, 13):
        ini = ee.Date.fromYMD(ano, m, 1)
        fim = ini.advance(1, 'month')
        c = sp._correcao_mes(m)

        def ler(i):
            i = ec.padronizar(i)
            v10 = ee.String(ee.Algorithms.If(i.propertyNames().contains('versao_algoritmo'), i.get('versao_algoritmo'),
                                             'V1.0')).equals('V1.0')
            sup = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sup_mm').multiply(c.select('c_rsup')),
                                            i.select('runoff_sup_mm')))
            sub = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sub_mm').multiply(c.select('c_rsub')),
                                            i.select('runoff_sub_mm')))
            sm = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_100cm_m3_m3').multiply(c.select('c_swat'))
                                           .min(c.select('teto_swat')), i.select('soil_moisture_0_100cm_m3_m3')))
            return ee.Image.cat([i.select('pr_mm').rename('P'), sup.rename('S0'), sub.rename('SUB'), sm.rename('SM')]).toFloat()

        col = ee.ImageCollection(sp.SAB).filterDate(ini, fim).map(ler)
        soma = col.select(['P', 'S0', 'SUB']).sum()
        sm = col.select('SM').mean()
        era = ee.ImageCollection(ec.ERA5M).filterDate(ini, fim)
        e = ee.Image(ee.Algorithms.If(era.size().gt(0), era.first(), ee.Image(ec.ERA5M.first()).multiply(0).selfMask()))
        sme = e.expression('(l1*7 + l2*21 + l3*72) / 100', {'l1': e.select('volumetric_soil_water_layer_1'),
                                                            'l2': e.select('volumetric_soil_water_layer_2'),
                                                            'l3': e.select('volumetric_soil_water_layer_3')})
        bandas += [soma.select('P').rename(f'P_{m:02d}'), soma.select('S0').rename(f'S0_{m:02d}'),
                   soma.select('SUB').rename(f'SUB_{m:02d}'), sm.rename(f'SM_{m:02d}'),
                   e.select('total_precipitation_sum').multiply(1000).rename(f'TP_{m:02d}'),
                   e.select('surface_runoff_sum').multiply(1000).rename(f'SRO_{m:02d}'), sme.rename(f'SME_{m:02d}')]
    return ee.Image.cat(bandas).toFloat()


def main():
    os.makedirs(ANOS, exist_ok=True)
    pts = pontos()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for ano in range(1961, 2027):
        arq = os.path.join(ANOS, f'{ano}.csv.gz')
        if os.path.exists(arq):
            continue
        if time.time() > limite:
            print('Tempo desta vez acabou; a próxima retoma daqui.')
            raise SystemExit(3)
        t0 = time.time()
        img = pilha_do_ano(ano)
        for tentativa in range(4):
            try:
                fs = img.reduceRegions(collection=pts, reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                                       tileScale=8).getInfo()['features']
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {ano}: {str(e)[:150]} | nova tentativa em {30 * (tentativa + 1)} s', flush=True)
                time.sleep(30 * (tentativa + 1))
        else:
            raise RuntimeError(f'{ano}: não deu depois de 4 tentativas')
        df = pd.DataFrame([{'ponto': f['properties']['ponto'], 'ano': ano, 'mes': m,
                            **{k: f['properties'].get(f'{k}_{m:02d}') for k in CAMPOS}}
                           for f in fs for m in range(1, 13)])
        df = df[~((df.ano == 2026) & (df.mes > 10))]
        df.round(4).to_csv(arq, index=False)
        print(f'   {ano}: {df.ponto.nunique()} pixels em {time.time() - t0:.0f} s', flush=True)
    print(f'Anos prontos: {len(glob.glob(os.path.join(ANOS, "*.csv.gz")))}')


if __name__ == '__main__':
    main()
