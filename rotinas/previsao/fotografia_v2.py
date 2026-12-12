# D37, emenda 1 item 5 e emenda 2 (pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md): COLETA DIÁRIA DA PREVISÃO para conferir o
# SAB_V2 também na previsão (F1–F3). O SAB_V1 sobrescreve cada dia previsto quando o ERA5 chega; por isso, todo dia, esta
# rotina guarda a previsão GFS em vigor (as 16 bandas, todos os dias previstos) nos pontos onde haverá verdade:
#   - postos telemétricos da ANA (pluviométricos e fluviométricos, inventário guardado na 1ª vez);
#   - estações automáticas do INMET (pesquisa/dados/d24/estacoes.csv);
#   - pontos do SMAP (pesquisa/resultados_d9b/pontos.json);
#   - bacias do CAMELS-BR (média ponderada pela área do pixel no polígono).
# Mais o último dia ERA5 (persistência). Valor = pixel de 0,1° que contém o ponto (sp.CRS, sp.TRANSFORM), como os pedidos.
# SÓ LEITURA no Earth Engine. A fotografia vai para grandes/previsao_v2/<emissão>.csv.gz (artefato 'grandes-*' do GitHub,
# guardado 90 dias, e, para sempre, arquivo da release 'previsao-v2-AAAA-MM' do repositório privado sab-previsoes, que o fluxo rotina_previsao_v2.yml sobe)
# e uma linha por emissão em rotinas/resultados/previsao_v2/COLETA.md. A conferência (F1–F3) só roda
# com ≥ 30 emissões.
#     python rotinas/previsao/fotografia_v2.py          (FOTO_V2_SINTETICO=1: só o teste sintético)
import json
import os
import re
import sys
import time
import urllib.request
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import sab_pedido as sp  # noqa: E402

PASTA = os.path.join(RAIZ, 'rotinas', 'resultados', 'previsao_v2')
GRANDES = os.path.join(RAIZ, 'grandes', 'previsao_v2')
INV_ANA = os.path.join(PASTA, 'ana_telemetricas.csv')
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
BRT = timezone(timedelta(hours=-3))
LOTE = 400


def baixar(url, tent=4):
    for k in range(tent):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as e:  # noqa: BLE001
            if k == tent - 1:
                raise
            print(f'   ANA: tentativa {k + 1} falhou ({e}); de novo', flush=True)
            time.sleep(10 * (k + 1))


def campo(x, k):
    m = re.search(rf'<{k}>(.*?)</{k}>', x, re.S)
    return m.group(1).strip() if m else ''


def inventario_ana():
    """Postos telemétricos da ANA no Brasil (uma vez; depois lê o CSV guardado)."""
    if os.path.exists(INV_ANA):
        return pd.read_csv(INV_ANA, dtype={'codigo': str})
    out = []
    for tp, tipo in ((2, 'pluviometrica'), (1, 'fluviometrica')):
        s = baixar(f'{API}/HidroInventario?codEstDE=&codEstATE=&tpEst={tp}&nmEst=&nmRio=&codSubBacia=&codBacia='
                   '&nmMunicipio=&nmEstado=&sgResp=&sgOper=&telemetrica=1')
        for x in re.findall(r'<Table[^>]*>(.*?)</Table>', s, re.S):
            if campo(x, 'Operando') not in ('1', ''):
                continue
            try:
                la, lo = float(campo(x, 'Latitude')), float(campo(x, 'Longitude'))
            except ValueError:
                continue
            out.append({'codigo': campo(x, 'Codigo'), 'tipo': tipo, 'lat': la, 'lon': lo,
                        'area_km2': campo(x, 'AreaDrenagem')})
    d = pd.DataFrame(out).drop_duplicates(['codigo', 'tipo'])
    d = d[(d.lat <= sp.TRANSFORM[5]) & (d.lat >= -34) & (d.lon >= sp.TRANSFORM[2]) & (d.lon <= -28.5)]
    os.makedirs(PASTA, exist_ok=True)
    d.to_csv(INV_ANA, index=False)
    print(f'   inventário da ANA: {len(d)} postos telemétricos guardados', flush=True)
    return d


def pontos():
    a = inventario_ana()
    p = [pd.DataFrame({'id': 'ana:' + a.codigo + ':' + a.tipo.str[0], 'lat': a.lat, 'lon': a.lon})]
    e = pd.read_csv(os.path.join(RAIZ, 'pesquisa', 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    e = e[(e.lat <= sp.TRANSFORM[5]) & (e.lat >= -34)]              # tira a C891 (Antártida)
    p.append(pd.DataFrame({'id': 'inmet:' + e.codigo, 'lat': e.lat, 'lon': e.lon}))
    s = pd.DataFrame(json.load(open(os.path.join(RAIZ, 'pesquisa', 'resultados_d9b', 'pontos.json'))))
    p.append(pd.DataFrame({'id': 'smap:' + s.ponto.astype(str), 'lat': s.lat, 'lon': s.lon}))
    return pd.concat(p, ignore_index=True).drop_duplicates('id')


def inventario_sab(ee, hoje):
    col = ee.ImageCollection(sp.SAB).filterDate(str(hoje - timedelta(days=20)), str(hoje + timedelta(days=20)))
    idx, ver = ee.List([col.aggregate_array('system:index'), col.aggregate_array('versao')]).getInfo()
    return {date(int(i[4:8]), int(i[9:11]), int(i[12:14])): v for i, v in zip(idx, ver)}


def empilhar(ee, dias):
    """Uma imagem com as 16 bandas de cada dia: nome <banda>__<AAAAMMDD>."""
    imgs = []
    for d in dias:
        i = ee.Image(f'{sp.SAB}/SAB_{d:%Y_%m_%d}').select(sp.BANDAS_SAB)
        imgs.append(i.rename([f'{b}__{d:%Y%m%d}' for b in sp.BANDAS_SAB]))
    return ee.Image.cat(imgs)


def longo(props, chave, casas=4):
    """Propriedades {banda__data: valor} → linhas (id, data, banda, valor). casas=None: sem arredondar (autorização de 12/12: guarda da V17G; emenda ao D42 ainda não escrita)."""
    linhas = []
    for pr in props:
        k = pr.get(chave)
        for nome, v in pr.items():
            if '__' not in nome or v is None:
                continue
            b, d = nome.rsplit('__', 1)
            linhas.append((k, f'{d[:4]}-{d[4:6]}-{d[6:]}', b, float(v) if casas is None else round(float(v), casas)))
    return pd.DataFrame(linhas, columns=['id', 'data', 'banda', 'valor'])


def coletar(ee, img, pts, bacias, casas=4):
    partes = []
    for k in range(0, len(pts), LOTE):
        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(r.lon), float(r.lat)]), {'id': r.id})
                                   for r in pts.iloc[k:k + LOTE].itertuples()])
        fs = img.reduceRegions(collection=fc, reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                               tileScale=4).getInfo()['features']
        partes.append(longo([f['properties'] for f in fs], 'id', casas))
        print(f'   pontos: {min(k + LOTE, len(pts))} de {len(pts)}', flush=True)
    for k in range(0, len(bacias), 50):
        fs = img.reduceRegions(collection=ee.FeatureCollection(bacias[k:k + 50]), reducer=ee.Reducer.mean(), crs=sp.CRS,
                               crsTransform=sp.TRANSFORM, tileScale=8).getInfo()['features']
        partes.append(longo([{**f['properties'], 'id': f'bacia:{f["properties"]["gauge_id"]}'} for f in fs], 'id', casas))
    print(f'   bacias: {len(bacias)}', flush=True)
    return pd.concat(partes, ignore_index=True)


def main():
    import ee
    ee.Initialize(project=sp.PROJETO)
    hoje = datetime.now(BRT).date()
    arq = os.path.join(GRANDES, f'{hoje}.csv.gz')
    if os.path.exists(arq):
        print(f'fotografia de {hoje} já existe', flush=True)
        return 0
    inv = inventario_sab(ee, hoje)
    gfs = sorted(d for d, v in inv.items() if str(v).startswith('provisoria_gfs'))
    era5 = sorted(d for d, v in inv.items() if v == 'provisoria_era5')
    if not gfs:
        print('sem dias GFS no banco hoje: nada a fotografar', flush=True)
        return 0
    dias = gfs + era5[-1:]
    gj = json.load(open(os.path.join(RAIZ, 'pesquisa', 'dados', 'camels_d12', 'bacias.geojson'), encoding='utf-8'))
    bacias = [ee.Feature(ee.Geometry(f['geometry']), {'gauge_id': str(f['properties'].get('id'))}) for f in gj['features']]
    t0 = time.time()
    d = coletar(ee, empilhar(ee, dias), pontos(), bacias)
    d.insert(0, 'emissao', str(hoje))
    d['tipo'] = np.where(d.data == str(era5[-1]) if era5 else False, 'persistencia', 'previsao')
    d['versao'] = d.data.map({str(k): v for k, v in inv.items()})
    os.makedirs(GRANDES, exist_ok=True)
    d.to_csv(arq + '.tmp', index=False, compression='gzip')   # [guarda permanente] só vira .csv.gz se a escrita terminou
    os.replace(arq + '.tmp', arq)
    os.makedirs(PASTA, exist_ok=True)
    reg = os.path.join(PASTA, 'COLETA.md')
    if not os.path.exists(reg):
        open(reg, 'w', encoding='utf-8').write(
            '# Coleta diária da previsão para conferir o SAB_V2 (D37, F1–F3)\n\nUma linha por emissão. A fotografia fica no '
            "artefato 'grandes-*' do GitHub (90 dias) e, para sempre, na release 'previsao-v2-AAAA-MM' do sab-previsoes (privado). A "
            "conferência roda com "
            "≥ 30 emissões.\n\n"
            '| Emissão | Dias GFS | Persistência | Pontos e bacias | Valores | Tempo |\n|---|---|---|---|---|---|\n')
    open(reg, 'a', encoding='utf-8').write(f'| {hoje} | {len(gfs)} ({gfs[0]} a {gfs[-1]}) | {era5[-1] if era5 else "—"} | '
                                          f'{d.id.nunique()} | {len(d)} | {time.time() - t0:.0f} s |\n')
    print(f'✅ fotografia de {hoje}: {len(gfs)} dias GFS, {d.id.nunique()} pontos e bacias, {len(d)} valores', flush=True)
    return 0


def sintetico():
    props = [{'id': 'x', 'pr_mm__20261207': 1.23456, 'tmax_C__20261207': 30.0, 'outra': 5}, {'id': 'y', 'pr_mm__20261208': None}]
    d = longo(props, 'id')
    assert len(d) == 2 and set(d.banda) == {'pr_mm', 'tmax_C'} and d.data.iloc[0] == '2026-12-07' and d.valor.iloc[0] == 1.2346
    assert longo([{'id': 'x', 'pr_mm__20261207': 1.23456789}], 'id', None).valor.iloc[0] == 1.23456789   # sem arredondar
    print('fotografia_v2 sintético: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('FOTO_V2_SINTETICO') == '1':
        import copia_v17g  # noqa: E402  (no modo de teste o erro aparece)
        copia_v17g.sintetico()
    else:
        rc = main()
        try:                                    # a guarda da V17G nunca derruba a fotografia (import, teste e coleta)
            import copia_v17g  # noqa: E402
            copia_v17g.sintetico()
            copia_v17g.main()
        except Exception as e:  # noqa: BLE001
            print(f'::warning::cópia V1.7G não guardada: {e}', flush=True)
        sys.exit(rc)
