# D17, emenda 1: chuva DIÁRIA nos pixels dos pluviômetros (pesquisa/dados/d17/pixels.csv, de d17_postos.py).
# Só LÊ o Earth Engine (nada é gravado nem exportado). Roda na fila (rotinas/conferencia/fila.py); retomável (código 3).
#   sab:  pr_mm do SAB_V1, 1961–2026 (1961–2025 = BR-DWGD; 2026 = só os dias ERA5 gravados pela V1.7, sem os de
#         previsão GFS) -> parte H e o X0 de 2026;
#   era5: total_precipitation_sum do ERA5-Land diário, 1981–2026, no pixel do SAB (vizinho mais próximo, como o motor)
#         -> parte M (o método de 2026 refeito de trás para frente);
#   estatico.csv: fator da média (SICSB_1986_2025, como fator_v10 do motor, teto 5) e teto do dia (1,5 x o maior dia
#         do BR-DWGD no pixel e mês, SICSB_EQM_1986_2025), de cada mês, com o mesmo expandir_borda do motor
#         (05a_motor_sab_v1_8_SIMULACAO.py, sab-motor PR #4, commit 1d1e675).
# Os dados diários (grandes) ficam FORA do repositório, em grandes/d17/ (sobem como artefato do GitHub; a rodada
# seguinte da fila baixa o último artefato e continua). Valores em décimos de mm (int16; -1 = sem dado).
#     python pesquisa/chuva/d17_pixels.py
import glob
import json
import os
import subprocess
import sys
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'escoamento'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar)

GRANDES = os.path.join(RAIZ, 'grandes', 'd17')
DADOS = os.path.join(RAIZ, 'pesquisa', 'dados', 'd17')
LOTE = 500
FATOR_MAX, FATOR_TETO_CHUVA = 5.0, 1.5
CLIMA = 'projects/clima-492922/assets/SICSB_1986_2025'
EQM = 'projects/clima-492922/assets/SICSB_EQM_1986_2025'


def restaurar():
    """Baixa o último artefato 'grandes-*' deste repositório (rodadas anteriores da fila)."""
    if os.environ.get('GITHUB_ACTIONS') != 'true' or os.path.exists(os.path.join(GRANDES, '.restaurado')):
        return
    repo = os.environ['GITHUB_REPOSITORY']
    r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts?per_page=100'], capture_output=True, text=True)
    arts = [a for a in json.loads(r.stdout or '{}').get('artifacts', [])
            if a['name'].startswith('grandes-') and not a['expired']]
    os.makedirs(GRANDES, exist_ok=True)
    # junta TODOS os artefatos (cada arquivo é o mesmo em qualquer rodada; os que já existem ficam)
    pasta = os.path.basename(GRANDES)
    for a in sorted(arts, key=lambda a: a['created_at'], reverse=True):
        z = os.path.join(RAIZ, 'grandes', 'ultimo.zip')
        with open(z, 'wb') as f:
            subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts/{a["id"]}/zip'], stdout=f, check=True)
        n = 0
        with zipfile.ZipFile(z) as zz:
            for nome in zz.namelist():
                if nome.startswith(pasta + '/') and not os.path.exists(os.path.join(RAIZ, 'grandes', nome)):
                    zz.extract(nome, os.path.join(RAIZ, 'grandes'))
                    n += 1
        os.remove(z)
        print(f'   artefato {a["name"]}: {n} arquivos novos de {pasta}', flush=True)
    open(os.path.join(GRANDES, '.restaurado'), 'w').close()


def expandir_borda(img):
    return img.unmask(img.reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM).focalMean(1, 'square', 'pixels'))


def pontos(px):
    return ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon, r.lat]), {'pid': r.pid}) for r in px.itertuples()])


def amostrar(img, px):
    fc = img.reduceRegions(collection=pontos(px), reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                           tileScale=4)
    return {f['properties']['pid']: f['properties'] for f in fc.getInfo()['features']}


def estatico(px):
    arq = os.path.join(DADOS, 'estatico.csv.gz')
    if os.path.exists(arq):
        return
    bandas = []
    for m in range(1, 13):
        c = ee.Image(f'{CLIMA}/Matriz_Clima_{m:02d}')
        q = ee.Image(f'{EQM}/Matriz_EQM_{m:02d}')
        fator = expandir_borda(c.select('pr_m_br')).divide(expandir_borda(c.select('pr_m_era')).max(1e-3)).min(FATOR_MAX)
        teto = expandir_borda(q.select('pr_max_br')).multiply(FATOR_TETO_CHUVA)
        bandas += [fator.rename(f'fator_{m:02d}'), teto.rename(f'teto_{m:02d}')]
    img = ee.Image.cat(bandas).toFloat()
    linhas = []
    for k in range(0, len(px), LOTE):
        r = amostrar(img, px.iloc[k:k + LOTE])
        linhas += [{'pid': p, **{b: v.get(b) for b in v if b != 'pid'}} for p, v in r.items()]
    pd.DataFrame(linhas).round(4).to_csv(arq, index=False)
    print(f'   estático: {len(linhas)} pixels', flush=True)


def colecao(fonte, ano):
    ini, fim = f'{ano}-01-01', f'{ano + 1}-01-01'
    if fonte == 'sab':
        col = ee.ImageCollection(sp.SAB).filterDate(ini, fim) \
            .filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
        return col.map(lambda i: ec.padronizar(i).select('pr_mm').rename(
            ee.Date(i.get('system:time_start')).format('YYYYMMdd')).toFloat())
    col = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').filterDate(ini, fim)
    return col.map(lambda i: i.select('total_precipitation_sum').multiply(1000).max(0).rename(
        ee.Date(i.get('system:time_start')).format('YYYYMMdd')).toFloat())


def um_lote(fonte, ano, k, px):
    arq = os.path.join(GRANDES, fonte, f'{ano}_{k:03d}.npz')
    if os.path.exists(arq):
        return 0
    img = colecao(fonte, ano).toBands()
    for tentativa in range(4):
        try:
            r = amostrar(img, px)
            break
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {fonte} {ano} lote {k}: {str(e)[:150]}', flush=True)
            time.sleep(20 * (tentativa + 1))
    else:
        raise RuntimeError(f'{fonte} {ano} lote {k}: não deu')
    datas = sorted({b[-8:] for v in r.values() for b in v if b != 'pid'})
    pids = list(px.pid)
    col = {d: j for j, d in enumerate(datas)}
    val = np.full((len(pids), len(datas)), -1, np.int16)
    for i, p in enumerate(pids):
        for b, x in r.get(p, {}).items():
            if b != 'pid' and x is not None:
                val[i, col[b[-8:]]] = int(round(min(float(x), 3000) * 10))
    np.savez_compressed(arq, pid=np.array(pids), data=np.array(datas), val=val)
    return 1


def main():
    restaurar()
    px = pd.read_csv(os.path.join(DADOS, 'pixels.csv'))
    estatico(px)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    tarefas = [(f, a, k) for f, anos in [('era5', range(1981, 2027)), ('sab', range(1961, 2027))] for a in anos
               for k in range(0, len(px), LOTE)]
    for f in ('sab', 'era5'):
        os.makedirs(os.path.join(GRANDES, f), exist_ok=True)
    falta = [t for t in tarefas if not os.path.exists(os.path.join(GRANDES, t[0], f'{t[1]}_{t[2] // LOTE:03d}.npz'))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    t0, feitos = time.time(), 0
    with ThreadPoolExecutor(int(os.environ.get('D17_THREADS') or 6)) as ex:
        for i in range(0, len(falta), 12):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
                raise SystemExit(3)
            feitos += sum(ex.map(lambda t: um_lote(t[0], t[1], t[2] // LOTE, px.iloc[t[2]:t[2] + LOTE]), falta[i:i + 12]))
            print(f'   lotes: {feitos} de {len(falta)} ({(time.time() - t0) / 60:.0f} min)', flush=True)
    n = len(glob.glob(os.path.join(GRANDES, '*', '*.npz')))
    print(f'✅ D17 pixels: {n} lotes', flush=True)


if __name__ == '__main__':
    main()
