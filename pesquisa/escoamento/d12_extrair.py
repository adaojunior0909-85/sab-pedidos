# D12, Etapa A2 (../PROTOCOLO_D12_ESCOAMENTO_TREINADO.md, seção 3 e emendas): entradas MÊS A MÊS, média em cada uma das
# 897 bacias, 1980–2025 (1980 para a memória de 12 meses). Só LÊ o Earth Engine. Por bacia-mês:
#   as 19 variáveis do SAB (a mesma leitura dos pedidos: fator de leitura dos dias V1.0 no escoamento e no solo);
#   como a chuva caiu: dias com chuva >= 1, 10, 30 e 50 mm; maior chuva de 1 e de 3 dias; maior sequência de dias
#     chuvosos (>= 1 mm); fração da chuva em dias >= 30 mm (contas no pixel, depois a média na bacia);
#   ERA5-Land do mês (MONTHLY_AGGR): chuva, escoamento superficial e subsuperficial, água do solo nas 4 camadas, evaporação;
#   M0 (a referência a vencer): superficial E3 (D9) e subsuperficial R2 (D11).
# Um CSV por ano em pesquisa/resultados_d12/mensal/ (retoma; TEMPO_MAX_MIN; código 3 se faltar).
#     python pesquisa/escoamento/d12_extrair.py [ano_ini ano_fim]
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
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar, ERA5M)
import d11_extrair as d11  # noqa: E402  (fator do subsuperficial)

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d12', 'mensal')
BACIAS = os.path.join(RAIZ, 'pesquisa', 'dados', 'camels_d12', 'bacias.geojson')


def bacias():
    g = json.load(open(BACIAS))['features']
    return [ee.Feature(ee.Geometry(f['geometry']), {'id': f['properties']['id']}) for f in g]


def imagem_do_mes(ano, m):
    ini = ee.Date.fromYMD(ano, m, 1)
    fim = ini.advance(1, 'month')
    c = sp._correcao_mes(m)

    def ler(i):
        i = ec.padronizar(i)
        v10 = ee.String(ee.Algorithms.If(i.propertyNames().contains('versao_algoritmo'), i.get('versao_algoritmo'),
                                         'V1.0')).equals('V1.0')
        sup = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sup_mm').multiply(c.select('c_rsup')), i.select('runoff_sup_mm')))
        sub = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sub_mm').multiply(c.select('c_rsub')), i.select('runoff_sub_mm')))
        s5 = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_5cm_m3_m3').multiply(c.select('c_ssur'))
                                       .min(c.select('teto_ssur')), i.select('soil_moisture_0_5cm_m3_m3')))
        s100 = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_100cm_m3_m3').multiply(c.select('c_swat'))
                                         .min(c.select('teto_swat')), i.select('soil_moisture_0_100cm_m3_m3')))
        pr = i.select('pr_mm')
        eto = i.select('et_potencial')
        etr = i.select('et_real').min(eto)
        return ee.Image.cat([
            pr.rename('chuva'), i.select('tmax_C').rename('tmax'), i.select('tmin_C').rename('tmin'),
            i.select('tmax_C').subtract(i.select('tmin_C')).rename('amplitude'), i.select('RH').rename('ur'),
            i.select('vpd').rename('vpd'), i.select('rs').rename('radiacao'), i.select('u2').rename('vento'),
            eto.rename('eto'), etr.rename('et_real'), i.select('transpiracao_mm').min(etr).rename('transpiracao'),
            eto.subtract(etr).max(0).rename('deficit'), s5.rename('solo_0_5'), s100.rename('solo_0_100'),
            i.select('tsolo_C').rename('temp_solo'), i.select('tfolha_C').rename('temp_folha'), sup.rename('esc_sup'),
            sub.rename('esc_sub'), pr.subtract(sup).max(0).rename('chuva_efetiva'),
            pr.gte(1).rename('dias_1mm'), pr.gte(10).rename('dias_10mm'), pr.gte(30).rename('dias_30mm'),
            pr.gte(50).rename('dias_50mm'), pr.multiply(pr.gte(30)).rename('chuva_em_dias_30mm')]).toFloat()

    col = ee.ImageCollection(sp.SAB).filterDate(ini, fim).sort('system:time_start').map(ler)
    somas = col.select(['chuva', 'eto', 'et_real', 'transpiracao', 'deficit', 'esc_sup', 'esc_sub', 'chuva_efetiva',
                        'dias_1mm', 'dias_10mm', 'dias_30mm', 'dias_50mm', 'chuva_em_dias_30mm']).sum()
    medias = col.select(['tmax', 'tmin', 'amplitude', 'ur', 'vpd', 'radiacao', 'vento', 'solo_0_5', 'solo_0_100',
                         'temp_solo', 'temp_folha']).mean()
    # maior chuva de 1 dia, de 3 dias seguidos (com os 2 últimos dias do mês anterior) e maior sequência chuvosa
    ext = ee.ImageCollection(sp.SAB).filterDate(ini.advance(-2, 'day'), fim).sort('system:time_start') \
        .map(lambda i: ec.padronizar(i).select('pr_mm'))
    lst = ext.toList(40)
    n = lst.size()
    tres = ee.ImageCollection(ee.List.sequence(2, n.subtract(1)).map(
        lambda k: ee.Image(lst.get(ee.Number(k))).add(ee.Image(lst.get(ee.Number(k).subtract(1))))
        .add(ee.Image(lst.get(ee.Number(k).subtract(2))))))
    zero = ee.Image.constant([0, 0]).rename(['atual', 'maior']).toFloat()

    def passo(img, acc):
        acc = ee.Image(acc)
        atual = acc.select('atual').add(1).multiply(ee.Image(img).gte(1))
        return ee.Image.cat([atual.rename('atual'), acc.select('maior').max(atual).rename('maior')])
    seq = ee.Image(col.select('chuva').iterate(passo, zero)).select('maior')
    era = ee.ImageCollection(ec.ERA5M).filterDate(ini, fim)
    e = ee.Image(ee.Algorithms.If(era.size().gt(0), era.first(), ee.Image(ec.ERA5M.first()).multiply(0).selfMask()))
    tp = e.select('total_precipitation_sum').multiply(1000)
    ssro = e.select('sub_surface_runoff_sum').multiply(1000).max(0)
    chuva = somas.select('chuva')
    m0_sup = somas.select('esc_sup').divide(tp.max(1)).clamp(0, 1).multiply(chuva)
    m0_sub = ssro.multiply(d11.fator_rsub(m).clamp(0.5, 2))
    return ee.Image.cat([
        somas, medias, col.select('chuva').max().rename('maior_chuva_1dia'), tres.max().rename('maior_chuva_3dias'),
        seq.rename('maior_sequencia_chuvosa'),
        somas.select('chuva_em_dias_30mm').divide(chuva.max(0.1)).rename('fracao_chuva_dias_30mm'),
        tp.rename('era5_chuva'), e.select('surface_runoff_sum').multiply(1000).rename('era5_esc_sup'),
        ssro.rename('era5_esc_sub'), e.select('volumetric_soil_water_layer_1').rename('era5_solo_c1'),
        e.select('volumetric_soil_water_layer_2').rename('era5_solo_c2'),
        e.select('volumetric_soil_water_layer_3').rename('era5_solo_c3'),
        e.select('volumetric_soil_water_layer_4').rename('era5_solo_c4'),
        e.select('total_evaporation_sum').multiply(-1000).rename('era5_evaporacao'),
        m0_sup.rename('m0_sup'), m0_sub.rename('m0_sub'), m0_sup.add(m0_sub).rename('m0_total')]).toFloat()


def extrair(ano, m, feats):
    img = imagem_do_mes(ano, m)
    for partes in (4, 16, 64, 256):
        try:
            n = -(-len(feats) // partes)
            out = []
            for i in range(0, len(feats), n):
                out += img.reduceRegions(collection=ee.FeatureCollection(feats[i:i + n]), reducer=ee.Reducer.mean(),
                                         crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=8).getInfo()['features']
            return pd.DataFrame([{'id': f['properties']['id'], 'ano': ano, 'mes': m,
                                  **{k: v for k, v in f['properties'].items() if k != 'id'}} for f in out])
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {ano}-{m:02d} em {partes} partes: {str(e)[:120]}', flush=True)
            time.sleep(20)
    raise RuntimeError(f'{ano}-{m:02d}: não deu')


def main(a0=1961, a1=2025):   # o SAB começa em 1961 (1960 não existe; a memória de 1961 fica sem os meses de antes)
    os.makedirs(SAIDA, exist_ok=True)
    feats = bacias()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for ano in range(a0, a1 + 1):
        arq = os.path.join(SAIDA, f'{ano}.csv.gz')
        if os.path.exists(arq):
            continue
        t0, partes = time.time(), []
        for m in range(1, 13):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (o ano incompleto é refeito).')
                raise SystemExit(3)
            partes.append(extrair(ano, m, feats))
        pd.concat(partes).round(4).to_csv(arq, index=False)
        print(f'   {ano}: {len(feats)} bacias em {time.time() - t0:.0f} s', flush=True)
    print(f'Anos prontos: {len(glob.glob(os.path.join(SAIDA, "*.csv.gz")))}')


if __name__ == '__main__':
    main(*map(int, sys.argv[1:3])) if len(sys.argv) >= 3 else main()
