# Diagnóstico (30/11/2026, pedido do responsável): o mapa da capa mostra o sul e a Campanha do RS com precipitação
# muito abaixo do normal nos últimos 30 dias (−57% a −82%), enquanto o norte do RS, SC e PR ficam ~+50%, num ano de
# El Niño. Confere o SAB contra bases independentes na mesma janela. Só leitura no Earth Engine.
# CRITÉRIO FIXADO ANTES DE RODAR: se o IMERG e o CHIRPS (onde cobrir a janela) derem, ambos, ≥ 2 × o SAB numa caixa,
# o SAB de 2026 está errado ali (vai para o D5/D6 e a V1.8); se ambos ficarem a ±35% do SAB, o déficit é real.
#     python pesquisa/capa_checar_sul.py
import json
import os
import sys
from datetime import datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402

CAIXAS = {'Campanha RS (Bagé/Uruguaiana)': [-57.5, -31.5, -54, -29.5], 'Sul do RS (Pelotas/Jaguarão)': [-54.5, -33.5, -52, -31.5],
          'Norte RS (Passo Fundo)': [-54, -29, -51.5, -27.5], 'Oeste SC': [-53.5, -27.5, -51, -26.5]}
FONTE_GFS = 'NOAA/GFS0P25 (rodada 00Z)'


def main():
    r = json.load(open(os.path.join(AQUI, 'dados', 'capa_anomalia', 'resumo.json'), encoding='utf-8'))
    d0 = datetime.strptime(r['janelas']['ultimos30']['inicio'], '%Y-%m-%d').date()
    d1 = datetime.strptime(r['janelas']['ultimos30']['fim'], '%Y-%m-%d').date()
    a, b = str(d0), str(d1 + timedelta(days=1))
    sab = ee.ImageCollection(sp.SAB).filterDate(a, b).map(lambda i: ee.Image(ec.padronizar(i)).select('pr_mm').copyProperties(
        i, ['fonte', 'system:time_start']))
    era = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').filterDate(a, b).map(
        lambda i: i.select('total_precipitation_sum').multiply(1000).rename('pr_mm').copyProperties(i, ['system:time_start']))
    chirps = ee.ImageCollection('UCSB-CHG/CHIRPS/DAILY').filterDate(a, b).select(['precipitation'], ['pr_mm'])
    imerg_hh = ee.ImageCollection('NASA/GPM_L3/IMERG_V07').filterDate(a, b).select('precipitation')
    dias = [d0 + timedelta(days=k) for k in range((d1 - d0).days + 1)]

    def imerg_dia(d):     # mm/h a cada meia hora → mm/dia (dia UTC)
        c = imerg_hh.filterDate(str(d), str(d + timedelta(days=1)))
        return c.sum().multiply(0.5).rename('pr_mm').set('n', c.size(), 'system:time_start', ee.Date(str(d)).millis())
    imerg = ee.ImageCollection([imerg_dia(d) for d in dias])
    print(f'Janela {d0} a {d1} ({len(dias)} dias)')
    print(f'Fontes dos dias do SAB: {sab.aggregate_histogram("fonte").getInfo()}')
    print(f'Dias com dado: SAB {sab.size().getInfo()}, ERA5-Land {era.size().getInfo()}, CHIRPS {chirps.size().getInfo()}, '
          f'IMERG meias-horas {imerg_hh.size().getInfo()} (de {48 * len(dias)})')
    n_chirps = chirps.size().getInfo()
    linhas = ['| Caixa | SAB | ERA5-Land bruto | IMERG | CHIRPS (dias) |', '|---|---|---|---|---|']
    for nome, bb in CAIXAS.items():
        g = ee.Geometry.Rectangle(bb)
        v = {}
        for k, col in (('SAB', sab), ('ERA5', era), ('IMERG', imerg), ('CHIRPS', chirps)):
            if k == 'CHIRPS' and n_chirps == 0:      # o CHIRPS sai com ~3 semanas de atraso
                v[k] = float('nan')
                continue
            x = col.sum().reduceRegion(ee.Reducer.mean(), g, 11132, maxPixels=1e9).get('pr_mm')
            v[k] = ee.Number(ee.Algorithms.If(x, x, -1)).getInfo()
        nch = chirps.size().getInfo()
        linhas.append(f'| {nome} | {v["SAB"]:.0f} mm | {v["ERA5"]:.0f} mm | {v["IMERG"]:.0f} mm | {v["CHIRPS"]:.0f} mm ({nch}) |')
        print(linhas[-1], flush=True)
        if nome.startswith('Campanha'):   # dia a dia
            g2 = g
            def serie(col):
                return col.map(lambda i: ee.Feature(None, {'d': ee.Date(i.get('system:time_start')).format('MM-dd'),
                    'v': i.reduceRegion(ee.Reducer.mean(), g2, 11132, maxPixels=1e9).get('pr_mm')})).aggregate_array('v').getInfo()
            s_sab, s_im, s_era = serie(sab), serie(imerg), serie(era)
            print('   dia a dia (Campanha): data | SAB | IMERG | ERA5-Land')
            for k, d in enumerate(dias):
                def g_(s):
                    return f'{s[k]:.1f}' if k < len(s) and s[k] is not None else '-'
                print(f'   {d:%d/%m} | {g_(s_sab)} | {g_(s_im)} | {g_(s_era)}', flush=True)
    os.makedirs(os.path.join(AQUI, 'resultados_capa'), exist_ok=True)
    open(os.path.join(AQUI, 'resultados_capa', 'CHECAGEM_SUL.md'), 'w', encoding='utf-8').write(
        f'# Checagem da precipitação no Sul, {d0} a {d1}\n\n' + '\n'.join(linhas) + '\n')


if __name__ == '__main__':
    main()
