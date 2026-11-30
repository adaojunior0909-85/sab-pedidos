# AUDITORIA GERAL antes do SAB_V2 (pedido do responsável, 30/11/2026): "as correções devem ser analisadas em todas as
# variáveis e a auditoria também". Para as 16 bandas gravadas e as 3 derivadas (chuva efetiva, amplitude, déficit):
#   bruto    = a fonte sem calibração: BR-DWGD decodificado (núcleo, 1961-2025) e ERA5-Land DAILY_AGGR (todas);
#   gravado  = o asset SAB_V1, sem correção;
#   entregue = sab_pedido.colecao() (a mesma leitura do painel: fator SMAP dos dias V1.0, pixels B, radiação
#              impossível, grampo, derivadas).
# Pergunta 1: cada etapa reproduz a anterior? (gravado = bruto onde deveria; quanto a calibração/leitura muda)
# Pergunta 2: o entregue respeita a física? (os 22 invariantes da K26 e os das derivadas)
# Amostra: 300 pontos sorteados nos pixels entregues (semente 2026), dia 15 de TODOS os meses de 1961 a 11/2026.
# Só LÊ o Earth Engine. Retoma de onde parou (TEMPO_MAX_MIN; código 3 = falta). Saída: pesquisa/auditoria_v2/
# (amostra.csv.gz, AUDITORIA_GERAL.md).
#     python pesquisa/auditoria_v2/auditoria_geral.py
import os
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402

ee.Initialize(project=sp.PROJETO)
ARQ = os.path.join(AQUI, 'amostra.csv.gz')
ERA5D = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR')
N_PONTOS, SEMENTE = 300, 2026
DECADAS = [(1961, 1970), (1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020), (2021, 2025), (2026, 2026)]
NUCLEO = ['pr_mm', 'tmax_C', 'tmin_C', 'RH', 'et_potencial', 'rs', 'u2', 'vpd']
BANDAS = sp.BANDAS_SAB
DERIVADAS = ['chuva_efetiva', 'amplitude_diaria', 'deficit_diario']
NOMES = {'pr_mm': 'Chuva', 'tmax_C': 'Tmax', 'tmin_C': 'Tmin', 'RH': 'UR', 'et_potencial': 'ETo', 'et_real': 'ET real',
         'vpd': 'VPD', 'rs': 'Radiação', 'u2': 'Vento', 'tsolo_C': 'Temp. do solo', 'tfolha_C': 'Temp. da folha',
         'transpiracao_mm': 'Transpiração', 'runoff_sup_mm': 'Escoamento superficial',
         'runoff_sub_mm': 'Escoamento subsuperficial', 'soil_moisture_0_5cm_m3_m3': 'Umidade do solo 0-5 cm',
         'soil_moisture_0_100cm_m3_m3': 'Umidade do solo 0-100 cm', 'chuva_efetiva': 'Chuva efetiva',
         'amplitude_diaria': 'Amplitude', 'deficit_diario': 'Déficit'}
ADITIVAS = {'tmax_C', 'tmin_C', 'RH', 'tsolo_C', 'tfolha_C', 'soil_moisture_0_5cm_m3_m3', 'soil_moisture_0_100cm_m3_m3',
            'vpd', 'amplitude_diaria'}


def padronizar(img):
    return ee.Image(ee.Algorithms.If(img.bandNames().contains('precipitation_mm'),
                                     img.select(sp.BANDAS_ANTIGAS, sp.BANDAS_SAB), img.select(sp.BANDAS_SAB)))


def era5_bruto(d):
    """O ERA5-Land do dia nas unidades do SAB, SEM calibração (as contas de unidade do motor V1.7)."""
    col = ERA5D.filterDate(d, d.advance(1, 'day'))
    e = ee.Image(ee.Algorithms.If(col.size().gt(0), col.first(), ee.Image(ERA5D.first()).multiply(0).selfMask()))
    t = e.select('temperature_2m').subtract(273.15)
    td = e.select('dewpoint_temperature_2m').subtract(273.15)

    def es(x):
        return x.expression('0.6108 * exp(17.27 * T / (T + 237.3))', {'T': x})
    tmax = e.select('temperature_2m_max').subtract(273.15)
    tmin = e.select('temperature_2m_min').subtract(273.15)
    rh = es(td).divide(es(t)).multiply(100).min(100)
    esm = es(tmax).add(es(tmin)).divide(2)
    return ee.Image.cat([
        e.select('total_precipitation_sum').multiply(1000).rename('pr_mm'), tmax.rename('tmax_C'), tmin.rename('tmin_C'),
        rh.rename('RH'), e.select('total_evaporation_sum').multiply(-1000).rename('et_real'),
        esm.subtract(esm.multiply(rh).divide(100)).rename('vpd'),
        e.select('surface_solar_radiation_downwards_sum').divide(1e6).rename('rs'),
        e.select('u_component_of_wind_10m').hypot(e.select('v_component_of_wind_10m')).multiply(0.748).rename('u2'),
        e.select('soil_temperature_level_1').subtract(273.15).rename('tsolo_C'),
        e.select('skin_temperature').subtract(273.15).rename('tfolha_C'),
        e.select('evaporation_from_bare_soil_sum').multiply(-1000).rename('transpiracao_mm'),   # nome trocado no ERA5
        e.select('surface_runoff_sum').multiply(1000).rename('runoff_sup_mm'),
        e.select('sub_surface_runoff_sum').multiply(1000).rename('runoff_sub_mm'),
        e.select('volumetric_soil_water_layer_1').rename('soil_moisture_0_5cm_m3_m3'),
        e.expression('(l1*7 + l2*21 + l3*72) / 100', {'l1': e.select('volumetric_soil_water_layer_1'),
                                                       'l2': e.select('volumetric_soil_water_layer_2'),
                                                       'l3': e.select('volumetric_soil_water_layer_3')})
         .rename('soil_moisture_0_100cm_m3_m3')]).toFloat()


def imagem_do_dia(data, regiao):
    d = ee.Date(data)
    sab = ee.ImageCollection(sp.SAB).filterDate(d, d.advance(1, 'day'))
    alg = ee.String(ee.Algorithms.If(sab.first().propertyNames().contains('versao_algoritmo'),
                                     sab.first().get('versao_algoritmo'), 'V1.0'))
    g = padronizar(sab.first()).rename([f'g_{b}' for b in BANDAS])
    ent = ee.Image(sp.colecao(regiao, d, d.advance(1, 'day')).first())
    e = ent.select(BANDAS + DERIVADAS).rename([f'e_{b}' for b in BANDAS + DERIVADAS])
    r = era5_bruto(d).rename([f'r_{b}' for b in BANDAS if b != 'et_potencial'])
    b = sp._brdwgd_do_dia(d).select(['pr_mm', 'tmax_C', 'tmin_C', 'RH', 'et_potencial', 'rs', 'u2', 'vpd'])
    b = b.rename([f'b_{x}' for x in NUCLEO])
    teto = sp._correcao_mes(int(data[5:7])).select(['teto_ssur', 'teto_swat'])
    return ee.Image.cat([g, e, r, b, teto]).set('alg', alg)


def pontos():
    brasil = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    mascara = ee.Image(ee.ImageCollection(sp.SAB).filterDate('2001-01-15', '2001-01-16').first()).select(0).mask()
    pts = ee.FeatureCollection.randomPoints(brasil.geometry(), N_PONTOS * 3, SEMENTE)
    pts = mascara.reduceRegions(collection=pts, reducer=ee.Reducer.first().setOutputs(['ok']), crs=sp.CRS,
                                crsTransform=sp.TRANSFORM).filter(ee.Filter.eq('ok', 1)).limit(N_PONTOS)
    pts = pts.map(lambda f: f.set('uf', ee.Algorithms.If(brasil.filterBounds(f.geometry()).size().gt(0),
                                                         ee.Feature(brasil.filterBounds(f.geometry()).first()).get(sp.GAUL_UF),
                                                         'sem estado')))
    info = pts.getInfo()['features']
    return ee.FeatureCollection([ee.Feature(ee.Geometry.Point(f['geometry']['coordinates']),
                                            {'ponto': i, 'lon': f['geometry']['coordinates'][0],
                                             'lat': f['geometry']['coordinates'][1], 'uf': f['properties'].get('uf')})
                                 for i, f in enumerate(info)])


def amostrar():
    feitos = pd.read_csv(ARQ) if os.path.exists(ARQ) else pd.DataFrame(columns=['data'])
    pts = pontos()
    regiao = pts.geometry().bounds()
    datas = [f'{a}-{m:02d}-15' for a in range(1961, 2027) for m in range(1, 13) if not (a == 2026 and m > 11)]
    novas = [d for d in datas if d not in set(feitos.data.astype(str))]
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    partes = [feitos] if len(feitos) else []
    for i, data in enumerate(novas):
        if time.time() > limite:
            pd.concat(partes).to_csv(ARQ, index=False)
            print('Tempo desta vez acabou; a próxima retoma daqui.')
            raise SystemExit(3)
        img = imagem_do_dia(data, regiao)
        for tentativa in range(4):
            try:
                fs = img.reduceRegions(collection=pts, reducer=ee.Reducer.first(), crs=sp.CRS,
                                       crsTransform=sp.TRANSFORM, tileScale=4).getInfo()['features']
                alg = img.get('alg').getInfo()
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {data}: {str(e)[:120]} | nova tentativa em {20 * (tentativa + 1)} s', flush=True)
                time.sleep(20 * (tentativa + 1))
        else:
            raise RuntimeError(f'{data}: não deu depois de 4 tentativas')
        partes.append(pd.DataFrame([{'data': data, 'alg': alg, **f['properties']} for f in fs]))
        if i % 24 == 23:
            pd.concat(partes).to_csv(ARQ, index=False)
            print(f'   {data} ({i + 1}/{len(novas)})', flush=True)
    d = pd.concat(partes)
    d.to_csv(ARQ, index=False)
    return d


# ---------------------------------------------------------------- relatório
def decada(ano):
    return next(f'{a}-{z}' if a != z else str(a) for a, z in DECADAS if a <= ano <= z)


def pct(x):
    return f'{100 * x:.1f}%' if pd.notna(x) else '-'


def compara(d, a, b, aditiva):
    """Iguais (±0,01), mediana e faixa 5–95% da diferença (aditiva) ou da razão (multiplicativa)."""
    ok = d[a].notna() & d[b].notna()
    x, y = d.loc[ok, a], d.loc[ok, b]
    if len(x) < 30:
        return '-', '-'
    iguais = ((x - y).abs() <= 0.01).mean()
    if aditiva:
        v = x - y
        return pct(iguais), f'{v.median():+.2f} ({v.quantile(.05):+.2f} a {v.quantile(.95):+.2f})'
    v = (x / y.where(y > 0.5)).dropna()
    return pct(iguais), (f'×{v.median():.2f} ({v.quantile(.05):.2f} a {v.quantile(.95):.2f})' if len(v) > 30 else '-')


INVARIANTES = [  # (nome, função -> série booleana "viola", só onde as colunas existem)
    ('Tmin > Tmax', lambda d: d.e_tmin_C > d.e_tmax_C + 0.01),
    ('UR fora de 0-100', lambda d: (d.e_RH < 0) | (d.e_RH > 100.01)),
    ('valor negativo (chuva, ETo, ET, transp., escoamentos, radiação, vento)',
     lambda d: (d[['e_pr_mm', 'e_et_potencial', 'e_et_real', 'e_transpiracao_mm', 'e_runoff_sup_mm', 'e_runoff_sub_mm',
                   'e_rs', 'e_u2']] < -0.001).any(axis=1)),
    ('ET real > ETo', lambda d: d.e_et_real > d.e_et_potencial + 0.01),
    ('transpiração > ET real', lambda d: d.e_transpiracao_mm > d.e_et_real + 0.01),
    ('escoamento superficial > chuva', lambda d: d.e_runoff_sup_mm > d.e_pr_mm + 0.1),
    ('escoamento superficial > chuva + 10 mm', lambda d: d.e_runoff_sup_mm > d.e_pr_mm + 10),
    ('chuva efetiva ≠ chuva − escoamento sup.', lambda d: (d.e_chuva_efetiva - (d.e_pr_mm - d.e_runoff_sup_mm).clip(lower=0)).abs() > 0.02),
    ('amplitude ≠ Tmax − Tmin', lambda d: (d.e_amplitude_diaria - (d.e_tmax_C - d.e_tmin_C)).abs() > 0.02),
    ('déficit ≠ ETo − ET real', lambda d: (d.e_deficit_diario - (d.e_et_potencial - d.e_et_real).clip(lower=0)).abs() > 0.02),
    ('umidade do solo 0-5 acima do teto', lambda d: d.e_soil_moisture_0_5cm_m3_m3 > d.teto_ssur + 0.001),
    ('umidade do solo 0-100 acima do teto', lambda d: d.e_soil_moisture_0_100cm_m3_m3 > d.teto_swat + 0.001),
    ('VPD incoerente com Tmax, Tmin e UR (> 0,15 kPa)', lambda d: (d.e_vpd - vpd_calc(d)).abs() > 0.15),
    ('chuva ≥ 450 mm/dia', lambda d: d.e_pr_mm >= 450),
    ('vento > 15 m/s', lambda d: d.e_u2 > 15),
    ('radiação > 40 MJ/m²', lambda d: d.e_rs > 40),
    ('temperatura fora de −10 a 50 °C', lambda d: (d[['e_tmax_C', 'e_tmin_C']] < -10).any(axis=1) | (d[['e_tmax_C', 'e_tmin_C']] > 50).any(axis=1)),
]


def vpd_calc(d):
    def es(t):
        return 0.6108 * np.exp(17.27 * t / (t + 237.3))
    e = (es(d.e_tmax_C) + es(d.e_tmin_C)) / 2
    return (e - e * d.e_RH / 100).clip(lower=0)


def relatorio(d):
    d = d.copy()
    d['decada'] = d.data.astype(str).str[:4].astype(int).map(decada)
    L = ['# Auditoria geral antes do SAB_V2: bruto × gravado × entregue, 19 variáveis, 1961–2026', '',
         'Pedido do responsável (30/11/2026). Só leitura. Script `pesquisa/auditoria_v2/auditoria_geral.py`. '
         f'{d.ponto.nunique()} pontos sorteados nos pixels entregues, dia 15 de cada mês. Bruto = BR-DWGD (núcleo, '
         'até 2025) e ERA5-Land `DAILY_AGGR` sem calibração; gravado = `SAB_V1`; entregue = a leitura do painel e dos '
         'pedidos.', '',
         '## 1. Gravado × bruto (o quanto o banco se afasta da fonte)', '',
         'Nos dias de 1961–2025, o núcleo (chuva, Tmax, Tmin, UR, ETo, radiação, vento, VPD) deveria ser IGUAL ao BR-DWGD; '
         'as demais vêm do ERA5-Land calibrado (o número mostra a calibração). Em 2026 tudo vem do ERA5-Land calibrado.', '',
         '| Variável | Década | Fonte bruta | Iguais (±0,01) | Gravado − bruto (ou gravado ÷ bruto): mediana (5% a 95%) |',
         '|---|---|---|---|---|']
    for b in BANDAS:
        for dec, g in d.groupby('decada', sort=True):
            fonte = 'b' if (b in NUCLEO and dec != '2026') else 'r'
            if f'{fonte}_{b}' not in g:
                continue
            i, v = compara(g, f'g_{b}', f'{fonte}_{b}', b in ADITIVAS)
            L.append(f'| {NOMES[b]} | {dec} | {"BR-DWGD" if fonte == "b" else "ERA5-Land"} | {i} | {v} |')
    L += ['', '## 2. Entregue × gravado (o quanto a leitura muda)', '',
          '| Variável | Década | Iguais (±0,01) | Entregue − gravado (ou ÷): mediana (5% a 95%) |', '|---|---|---|---|']
    for b in BANDAS:
        for dec, g in d.groupby('decada', sort=True):
            i, v = compara(g, f'e_{b}', f'g_{b}', b in ADITIVAS)
            L.append(f'| {NOMES[b]} | {dec} | {i} | {v} |')
    L += ['', '## 3. O entregue respeita a física? (% dos pixel-dias que violam)', '',
          '| Invariante | ' + ' | '.join(sorted(d.decada.unique())) + ' |', '|---|' + '---|' * d.decada.nunique()]
    for nome, f in INVARIANTES:
        cel = []
        for dec, g in d.groupby('decada', sort=True):
            try:
                v = f(g)
                cel.append(pct(v[v.notna()].mean()))
            except KeyError:
                cel.append('-')
        L.append(f'| {nome} | ' + ' | '.join(cel) + ' |')
    L += ['', 'Leitura: na seção 1, um núcleo que não é ~100% igual ao BR-DWGD nos dias até 2025 é defeito de gravação; '
          'uma calibração com faixa 5–95% muito larga (ex.: ×0,2 a ×5) mostra onde o fator mais mexe. Na seção 3, '
          'qualquer valor acima de 0% é candidato a correção no SAB_V2.']
    out = os.path.join(AQUI, 'AUDITORIA_GERAL.md')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    relatorio(amostrar())
