# D12, Etapa A1 (../PROTOCOLO_D12_ESCOAMENTO_TREINADO.md, seção 3 e emendas): entradas FIXAS do lugar, média em cada
# uma das 897 bacias. Só LÊ o Earth Engine. Cada fonte é tentada à parte; a que não existir fica de fora e o motivo vai
# para o LOG e para FONTES.md. Saída: pesquisa/resultados_d12/estaticos.csv, uso_terra.csv.gz (frações por ano,
# 1985 em diante) e FONTES.md.
#     python pesquisa/escoamento/d12_estaticos.py
import json
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402

ee.Initialize(project=sp.PROJETO)
SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d12')
BACIAS = os.path.join(RAIZ, 'pesquisa', 'dados', 'camels_d12', 'bacias.geojson')
MAPBIOMAS = ['projects/mapbiomas-public/assets/brazil/lulc/collection9/mapbiomas_collection90_integration_v1',
             'projects/mapbiomas-public/assets/brazil/lulc/collection8/mapbiomas_collection80_integration_v1']
# MapBiomas (nível 1 agregado): floresta, formação natural não florestal, agropecuária (pasto + lavoura), área não
# vegetada (inclui urbano), água
CLASSES = {'floresta': [3, 4, 5, 6, 49], 'natural_nao_florestal': [11, 12, 32, 29, 50, 13],
           'pasto': [15], 'lavoura': [18, 19, 39, 20, 40, 62, 41, 36, 46, 47, 35, 48, 9, 21],
           'urbano_solo': [24, 30, 25, 23], 'agua': [33, 31]}


def bacias(partes=1):
    g = json.load(open(BACIAS))['features']
    return [ee.Feature(ee.Geometry(f['geometry']), {'id': f['properties']['id']}) for f in g]


def media(img, feats, escala=1000):
    out = []
    n = 100
    for i in range(0, len(feats), n):
        out += img.reduceRegions(collection=ee.FeatureCollection(feats[i:i + n]), reducer=ee.Reducer.mean(),
                                 scale=escala, tileScale=8).getInfo()['features']
    return pd.DataFrame([{'id': f['properties']['id'], **{k: v for k, v in f['properties'].items() if k != 'id'}}
                         for f in out])


def fontes():
    """Cada fonte devolve (nome, imagem com bandas nomeadas). As que falharem ficam de fora."""
    def srtm():
        e = ee.Image('USGS/SRTMGL1_003').select('elevation')
        return ee.Image.cat([e.rename('altitude_m'), ee.Terrain.slope(e).rename('declividade_graus')])

    def merit():
        m = ee.Image('MERIT/Hydro/v1_0_1')
        dec = ee.Terrain.slope(m.select('elv')).max(0.1).multiply(3.14159265 / 180).tan()
        area_esp = m.select('upa').multiply(1e6).divide(90)          # área de contribuição por largura (m)
        return ee.Image.cat([area_esp.divide(dec).log().rename('indice_topografico_umidade'),
                             m.select('hnd').rename('altura_acima_drenagem_m')])

    def solo():
        cl = ee.Image('OpenLandMap/SOL/SOL_CLAY-WFRACTION_USDA-3A1A1A_M/v02')
        sa = ee.Image('OpenLandMap/SOL/SOL_SAND-WFRACTION_USDA-3A1A1A_M/v02')
        return ee.Image.cat([cl.select('b0').rename('argila_0cm'), cl.select('b60').rename('argila_60cm'),
                             sa.select('b0').rename('areia_0cm'), sa.select('b60').rename('areia_60cm')])

    return [('SRTM (relevo)', srtm), ('MERIT Hydro (índice topográfico de umidade, altura acima da drenagem)', merit),
            ('OpenLandMap (argila e areia)', solo)]
# chuva média anual e aridez (1991–2020) saem da série mensal do d12_extrair.py, na montagem da tabela (d12_tabela.py)


def uso_terra(feats):
    for aid in MAPBIOMAS:
        try:
            mb = ee.Image(aid)
            nomes = mb.bandNames().getInfo()
            break
        except Exception as e:  # noqa: BLE001
            print(f'   MapBiomas {aid}: {str(e)[:100]}')
    else:
        return None, 'MapBiomas: nenhuma coleção acessível; uso da terra fica de fora'
    linhas = []
    for b in nomes:
        ano = int(b.split('_')[-1])
        cls = mb.select(b)
        img = ee.Image.cat([cls.remap(v, [1] * len(v), 0).rename(k) for k, v in CLASSES.items()])
        df = media(img, feats, escala=300)
        df['ano'] = ano
        linhas.append(df)
        print(f'   uso da terra {ano}', flush=True)
    return pd.concat(linhas), f'MapBiomas ({aid}), {nomes[0][-4:]}–{nomes[-1][-4:]}'


def main():
    os.makedirs(SAIDA, exist_ok=True)
    feats = bacias()
    tab, log = None, []
    for nome, f in fontes():
        try:
            df = media(f(), feats)
            tab = df if tab is None else tab.merge(df, on='id', how='outer')
            log.append(f'- ✅ {nome}')
            print(f'   ✅ {nome}', flush=True)
        except Exception as e:  # noqa: BLE001
            log.append(f'- ❌ {nome}: fica de fora ({str(e)[:150]})')
            print(f'   ❌ {nome}: {str(e)[:150]}', flush=True)
    tab.round(4).to_csv(os.path.join(SAIDA, 'estaticos.csv'), index=False)
    try:
        ut, msg = uso_terra(feats)
        if ut is not None:
            ut.round(4).to_csv(os.path.join(SAIDA, 'uso_terra.csv.gz'), index=False)
        log.append(('- ✅ ' if ut is not None else '- ❌ ') + msg)
    except Exception as e:  # noqa: BLE001
        log.append(f'- ❌ uso da terra: fica de fora ({str(e)[:150]})')
    with open(os.path.join(SAIDA, 'FONTES.md'), 'w', encoding='utf-8') as f:
        f.write('# D12: fontes das entradas fixas do lugar\n\n' + '\n'.join(log) + '\n')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
