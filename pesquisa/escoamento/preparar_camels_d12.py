# D12, emenda 3: as 897 bacias do CAMELS-BR v1.1 (Chagas et al., 2020; doi:10.5281/zenodo.3964745; CC-BY-4.0), com a
# marca de interferência. A régua do D9/D11 (pesquisa/dados/camels/) NÃO muda. Entrada: a pasta com os zips 01, 03 e 14
# extraídos. Saída em pesquisa/dados/camels_d12/:
#   bacias.geojson       contornos simplificados (0,01°) das 897, com id, região, área e marca
#   bacias.csv           id, nome, região, lat, lon, área, regulação, uso consuntivo e marca 'avaliacao' (as 512 do D9)
#   vazao_mensal.csv.gz  vazão mensal observada (mm/mês) 1980–2018, meses com >= 25 dias observados
#     python pesquisa/escoamento/preparar_camels_d12.py /pasta/extraida
import glob
import json
import os
import sys

import pandas as pd
import shapefile
from shapely.geometry import mapping, shape

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'dados', 'camels_d12')


def main(pasta):
    os.makedirs(SAIDA, exist_ok=True)
    a = os.path.join(pasta, '01_CAMELS_BR_attributes')
    rd = lambda f: pd.read_csv(os.path.join(a, f), sep=r'\s+', dtype={'gauge_id': str})  # noqa: E731
    d = rd('camels_br_human_intervention.txt').merge(rd('camels_br_location.txt'), on='gauge_id')
    com_vazao = {os.path.basename(f).split('_')[0] for f in
                 glob.glob(os.path.join(pasta, '03_CAMELS_BR_streamflow_mm_selected_catchments', '*_streamflow_mm.txt'))}
    d = d[d.gauge_id.isin(com_vazao)].copy()
    d['avaliacao'] = (d.area_gsim.between(500, 50000) & (d.regulation_degree < 10) & (d.consumptive_use_perc < 10)).astype(int)
    d[['gauge_id', 'gauge_name', 'gauge_region', 'gauge_lat', 'gauge_lon', 'area_gsim', 'regulation_degree',
       'consumptive_use_perc', 'avaliacao']].to_csv(os.path.join(SAIDA, 'bacias.csv'), index=False)
    info = d.set_index('gauge_id')
    feats = []
    for s in shapefile.Reader(os.path.join(pasta, '14_CAMELS_BR_catchment_boundaries',
                                           'camels_br_catchments.shp')).iterShapeRecords():
        gid = str(int(s.record['gauge_id']))
        if gid not in info.index:
            continue
        g = shape(s.shape.__geo_interface__).buffer(0).simplify(0.01, preserve_topology=True)
        r = info.loc[gid]
        feats.append({'type': 'Feature', 'geometry': mapping(g),
                      'properties': {'id': gid, 'regiao': r.gauge_region, 'area_km2': float(r.area_gsim),
                                     'regulacao': float(r.regulation_degree), 'uso': float(r.consumptive_use_perc),
                                     'avaliacao': int(r.avaliacao)}})
    with open(os.path.join(SAIDA, 'bacias.geojson'), 'w') as f:
        json.dump({'type': 'FeatureCollection', 'features': feats}, f, separators=(',', ':'))
    linhas = []
    for arq in glob.glob(os.path.join(pasta, '03_CAMELS_BR_streamflow_mm_selected_catchments', '*_streamflow_mm.txt')):
        gid = os.path.basename(arq).split('_')[0]
        q = pd.read_csv(arq, sep=r'\s+')
        q = q[q.year.between(1980, 2018)]
        g = q.groupby(['year', 'month'])['streamflow_mm'].agg(['sum', 'count']).reset_index()
        g = g[g['count'] >= 25]
        dias = pd.to_datetime(dict(year=g.year, month=g.month, day=1)).dt.days_in_month
        g['q_obs_mm'] = (g['sum'] / g['count'] * dias).round(3)
        g.insert(0, 'id', gid)
        linhas.append(g[['id', 'year', 'month', 'q_obs_mm']].rename(columns={'year': 'ano', 'month': 'mes'}))
    v = pd.concat(linhas)
    v.to_csv(os.path.join(SAIDA, 'vazao_mensal.csv.gz'), index=False)
    print(f'{len(d)} bacias ({d.avaliacao.sum()} de avaliação); {len(feats)} contornos; {v.id.nunique()} com vazão; '
          f'{len(v)} bacia-meses')


if __name__ == '__main__':
    main(sys.argv[1])
