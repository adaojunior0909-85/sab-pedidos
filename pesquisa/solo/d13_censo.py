# D13, emenda 3: CENSO da umidade do solo em TODOS os pixels entregues (~70 mil). Só LÊ o Earth Engine (nada é gravado
# nem exportado): ano a ano, as medidas são calculadas pixel a pixel no servidor e só os resumos descem, por estado
# (GAUL 2025) e numa grade de 0,5° (mapas). Medidas por pixel e ano:
#   SMAP L3 (2015–2025, dias com dado nos dois): n, correlação, viés e ubRMSE da umidade 0–5 cm ENTREGUE;
#   2024–2026, por rota (historico = definitiva, era5 = provisoria_era5, gfs = provisoria_gfs*): fração de dias no
#   limite superior (0–5 e 0–100 cm), fração "parada" (|mudança| < 0,001) em dia com chuva >= 10 mm, mudança média em
#   dia com chuva >= 30 mm, fração acima da porosidade (Saxton e Rawls, 2006; argila e areia do OpenLandMap, matéria
#   orgânica 2,5%).
# A comparação com o GLDAS por década (método atual) já está em pesquisa/resultados_multifonte; a dos métodos novos
# entra na Etapa B. Saída: pesquisa/resultados_d13/censo/<ano>_estados.csv e <ano>_grade.csv (retoma; código 3).
#     python pesquisa/solo/d13_censo.py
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

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d13', 'censo')
SMAP3 = ee.ImageCollection('NASA/SMAP/SPL3SMP_E/006').select('soil_moisture_am')
CORR = ee.List([sp._correcao_mes(m) for m in range(1, 13)])
MASCARA = ee.Image(ee.ImageCollection(sp.SAB).filterDate('2001-01-15', '2001-01-16').first()).select(0).mask()


def porosidade():
    S = ee.Image('OpenLandMap/SOL/SOL_SAND-WFRACTION_USDA-3A1A1A_M/v02').select('b0').divide(100)
    C = ee.Image('OpenLandMap/SOL/SOL_CLAY-WFRACTION_USDA-3A1A1A_M/v02').select('b0').divide(100)
    OM = 2.5
    t33 = S.multiply(-0.251).add(C.multiply(0.195)).add(0.011 * OM).add(S.multiply(0.006 * OM)) \
        .subtract(C.multiply(0.027 * OM)).add(S.multiply(C).multiply(0.452)).add(0.299)
    th33 = t33.add(t33.pow(2).multiply(1.283).subtract(t33.multiply(0.374)).subtract(0.015))
    ts = S.multiply(0.278).add(C.multiply(0.034)).add(0.022 * OM).subtract(S.multiply(0.018 * OM)) \
        .subtract(C.multiply(0.027 * OM)).subtract(S.multiply(C).multiply(0.584)).add(0.078)
    ths33 = ts.add(ts.multiply(0.636).subtract(0.107))
    return th33.add(ths33).subtract(S.multiply(0.097)).add(0.043).rename('porosidade')


POR = porosidade()


def ler(img):
    """A umidade ENTREGUE (a leitura dos pedidos) e a chuva do dia."""
    i = ec.padronizar(img)
    mes = ee.Date(img.get('system:time_start')).get('month')
    c = ee.Image(CORR.get(ee.Number(mes).subtract(1)))
    v10 = ee.String(ee.Algorithms.If(img.propertyNames().contains('versao_algoritmo'), img.get('versao_algoritmo'),
                                     'V1.0')).equals('V1.0')
    s5 = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_5cm_m3_m3').multiply(c.select('c_ssur'))
                                   .min(c.select('teto_ssur')), i.select('soil_moisture_0_5cm_m3_m3')))
    s100 = ee.Image(ee.Algorithms.If(v10, i.select('soil_moisture_0_100cm_m3_m3').multiply(c.select('c_swat'))
                                     .min(c.select('teto_swat')), i.select('soil_moisture_0_100cm_m3_m3')))
    return ee.Image.cat([s5.rename('sm5'), s100.rename('sm100'), c.select('teto_ssur').rename('teto5'),
                         c.select('teto_swat').rename('teto100'), i.select('pr_mm').rename('chuva')]) \
        .toFloat().copyProperties(img, ['system:time_start'])


def colecao(ano):
    return ee.ImageCollection(sp.SAB).filterDate(f'{ano}-01-01', f'{ano + 1}-01-01')


def smap(ano):
    sab = colecao(ano).map(lambda i: ler(i).set('d0', ee.Date(i.get('system:time_start')).format('YYYY-MM-dd')))
    filtro = ee.Filter.equals(leftField='d0', rightField='t0')
    s3 = SMAP3.filterDate(f'{ano}-01-01', f'{ano + 1}-01-01').map(
        lambda i: i.set('t0', ee.Date(i.get('system:time_start')).format('YYYY-MM-dd')))
    pares = ee.ImageCollection(ee.Join.saveFirst('smap').apply(sab, s3, filtro)).map(
        lambda i: ee.Image.cat([ee.Image(i).select('sm5').rename('x'),
                                ee.Image(ee.Image(i).get('smap')).rename('y')]).toFloat())

    def momentos(i):
        x, y = i.select('x'), i.select('y')
        ok = x.mask().And(y.mask())
        return ee.Image.cat([ok.rename('n'), x.rename('sx'), y.rename('sy'), x.multiply(x).rename('sxx'),
                             y.multiply(y).rename('syy'), x.multiply(y).rename('sxy')]).updateMask(ok).unmask(0)
    m = pares.map(momentos).sum()
    n = m.select('n').max(1)
    mx, my = m.select('sx').divide(n), m.select('sy').divide(n)
    vx = m.select('sxx').divide(n).subtract(mx.pow(2))
    vy = m.select('syy').divide(n).subtract(my.pow(2))
    cov = m.select('sxy').divide(n).subtract(mx.multiply(my))
    r = cov.divide(vx.multiply(vy).sqrt().max(1e-9))
    ub = vx.add(vy).subtract(cov.multiply(2)).max(0).sqrt()
    ok = m.select('n').gte(30)
    return ee.Image.cat([m.select('n').rename('smap_n'), r.rename('smap_r'), mx.subtract(my).rename('smap_vies'),
                         ub.rename('smap_ubrmse')]).updateMask(ok)


def rotas(ano):
    sab = colecao(ano).map(lambda i: ler(i).set(
        'rota', ee.Algorithms.If(i.propertyNames().contains('versao'), i.get('versao'), 'definitiva'),
        't1', ee.Date(i.get('system:time_start')).advance(1, 'day').millis()))
    ant = ee.Join.saveFirst('ant').apply(sab, sab, ee.Filter.equals(leftField='system:time_start', rightField='t1'))
    saida = []
    for nome, filtro in [('historico', ee.Filter.eq('rota', 'definitiva')), ('era5', ee.Filter.eq('rota', 'provisoria_era5')),
                         ('gfs', ee.Filter.stringStartsWith('rota', 'provisoria_gfs'))]:
        col = ee.ImageCollection(ant).filter(filtro)

        def medir(i):
            i = ee.Image(i)
            a = ee.Image(i.get('ant'))
            d5 = i.select('sm5').subtract(a.select('sm5'))
            c10, c30 = i.select('chuva').gte(10), i.select('chuva').gte(30)
            return ee.Image.cat([
                ee.Image(1).rename('dias'), i.select('sm5').gte(i.select('teto5').subtract(0.001)).rename('teto5'),
                i.select('sm100').gte(i.select('teto100').subtract(0.001)).rename('teto100'),
                c10.rename('c10'), d5.abs().lt(0.001).And(c10).rename('parado'),
                c30.rename('c30'), d5.multiply(c30).rename('resp30'),
                i.select('sm5').gt(POR).rename('acima_por')]).toFloat()
        nomes = ['dias', 'teto5', 'teto100', 'c10', 'parado', 'c30', 'resp30', 'acima_por']
        s = ee.Image(ee.Algorithms.If(col.size().gt(0), col.map(medir).sum(),
                                      ee.Image.constant([0] * len(nomes)).rename(nomes).toFloat().selfMask()))
        dias = s.select('dias').max(1)
        img = ee.Image.cat([
            s.select('dias').rename(f'{nome}_dias'), s.select('teto5').divide(dias).rename(f'{nome}_teto5'),
            s.select('teto100').divide(dias).rename(f'{nome}_teto100'),
            s.select('parado').divide(s.select('c10').max(1)).rename(f'{nome}_parado10'),
            s.select('resp30').divide(s.select('c30').max(1)).rename(f'{nome}_resposta30'),
            s.select('c30').rename(f'{nome}_dias30'), s.select('acima_por').divide(dias).rename(f'{nome}_acima_porosidade')])
        saida.append((nome, col.size(), img))
    return saida


def unidades():
    est = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    est = est.map(lambda f: ee.Feature(f.geometry(), {'uf': f.get(sp.GAUL_UF)}))
    brasil = est.geometry()
    cel = []
    for i in range(80):
        for j in range(80):
            lon, lat = -74 + 0.5 * i, -34 + 0.5 * j
            cel.append(ee.Feature(ee.Geometry.Rectangle([lon, lat, lon + 0.5, lat + 0.5]),
                                  {'lon': lon + 0.25, 'lat': lat + 0.25}))
    grade = ee.FeatureCollection(cel).filterBounds(brasil)
    return est, grade


def resumir(img, fc, chave, lote):
    red = ee.Reducer.mean().combine(ee.Reducer.percentile([10, 50, 90]), sharedInputs=True) \
        .combine(ee.Reducer.count(), sharedInputs=True)
    out = []
    lst = fc.toList(5000)
    n = lst.size().getInfo()
    for k in range(0, n, lote):
        parte = ee.FeatureCollection(lst.slice(k, k + lote))
        out += img.updateMask(MASCARA).reduceRegions(collection=parte, reducer=red, crs=sp.CRS, crsTransform=sp.TRANSFORM,
                                                      tileScale=16).getInfo()['features']
    return pd.DataFrame([f['properties'] for f in out])


def main():
    os.makedirs(SAIDA, exist_ok=True)
    est, grade = unidades()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for ano in range(2015, 2027):
        for tipo, fc in [('estados', est), ('grade', grade)]:
            arq = os.path.join(SAIDA, f'{ano}_{tipo}.csv')
            if os.path.exists(arq):
                continue
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui.')
                raise SystemExit(3)
            t0 = time.time()
            imgs = []
            if ano <= 2025:
                imgs.append(smap(ano))
            if ano >= 2024:
                imgs += [img for _, _, img in rotas(ano)]
            img = ee.Image.cat(imgs)
            for tentativa in range(3):
                try:
                    df = resumir(img, fc, tipo, 1 if tipo == 'estados' else 150)
                    break
                except Exception as e:  # noqa: BLE001
                    print(f'   ⚠️ {ano} {tipo}: {str(e)[:150]}', flush=True)
                    time.sleep(30)
            else:
                raise RuntimeError(f'{ano} {tipo}: não deu')
            df['ano'] = ano
            df.round(5).to_csv(arq, index=False)
            print(f'   {ano} {tipo}: {len(df)} unidades em {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
