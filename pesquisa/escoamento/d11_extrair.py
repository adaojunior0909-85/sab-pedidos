# Protocolo D11 (../PROTOCOLO_D11_ESCOAMENTO_SUBSUPERFICIAL.md). Só LÊ o Earth Engine. Para cada ano de 1981 a 2018 e
# cada uma das 512 bacias do CAMELS-BR, a média na bacia dos totais mensais de: SUP (superficial E3 do D9),
# R0 (subsuperficial entregue hoje), R1 (ERA5-Land puro), R2 (ERA5-Land × fator SMAP/ERA5 limitado a [0,5; 2]),
# R3 (coeficiente subsuperficial do ERA5-Land × chuva do SAB) e P. Grava um CSV por ano em pesquisa/resultados_d11/anos/
# (retoma; TEMPO_MAX_MIN; código 3 se faltarem anos). Métricas e decisão: d11_metricas.py.
#     python pesquisa/escoamento/d11_extrair.py [ano_ini ano_fim]
import glob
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
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar, bacias, ERA5M)

SENS = os.environ.get('D11_SENSIBILIDADE') == '1'      # emenda 2: variantes do limite do fator
SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d11s' if SENS else 'resultados_d11')
ANOS = os.path.join(SAIDA, 'anos')
CAMPOS = ('SUP', 'R0', 'R2', 'R2a', 'R2b', 'R2c', 'R2d', 'P') if SENS else ('SUP', 'R0', 'R1', 'R2', 'R3', 'P')
LIMITES = {'R2a': (0.25, 4), 'R2b': (0.33, 3), 'R2c': (0.5, None), 'R2d': (None, 2)}


def fator_rsub(m):
    solo = ee.Image(f'{sp.SOLO}/Matriz_Solo_{m:02d}')
    return sp._expandir(solo.select('rsub_m_smap')).divide(sp._expandir(solo.select('rsub_m_era5')).max(1e-3))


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
                                            i.select('runoff_sup_mm'))).rename('s0')
            sub = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sub_mm').multiply(c.select('c_rsub')),
                                            i.select('runoff_sub_mm'))).rename('sub')
            return ee.Image.cat([sup, sub, i.select('pr_mm').rename('p')]).toFloat()

        dia = ee.ImageCollection(sp.SAB).filterDate(ini, fim).map(ler).sum()
        e = ee.Image(ec.ERA5M.filterDate(ini, fim).first())
        tp = e.select('total_precipitation_sum').multiply(1000).max(1)
        ssro = e.select('sub_surface_runoff_sum').multiply(1000).max(0)
        p = dia.select('p')
        sup = dia.select('s0').divide(tp).clamp(0, 1).multiply(p)                     # E3 do D9
        bandas += [sup.rename(f'SUP_{m:02d}'), dia.select('sub').rename(f'R0_{m:02d}'), ssro.rename(f'R1_{m:02d}'),
                   ssro.multiply(fator_rsub(m).clamp(0.5, 2)).rename(f'R2_{m:02d}'),
                   ssro.divide(tp).clamp(0, 1).multiply(p).rename(f'R3_{m:02d}'), p.rename(f'P_{m:02d}')]
        f = fator_rsub(m)
        for nome, (lo, hi) in LIMITES.items():
            g = f if lo is None else f.max(lo)
            g = g if hi is None else g.min(hi)
            bandas.append(ssro.multiply(g).rename(f'{nome}_{m:02d}'))
    return ee.Image.cat(bandas).toFloat()


def extrair(ano, feats, partes=1):
    img = pilha_do_ano(ano)
    n = -(-len(feats) // partes)
    todas = []
    for i in range(0, len(feats), n):
        todas += img.reduceRegions(collection=ee.FeatureCollection(feats[i:i + n]), reducer=ee.Reducer.mean(),
                                   crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=8).getInfo()['features']
    return pd.DataFrame([{'id': f['properties']['id'], 'ano': ano, 'mes': m,
                          **{k: f['properties'].get(f'{k}_{m:02d}') for k in CAMPOS}}
                         for f in todas for m in range(1, 13)])


def main(a0=1981, a1=2018):
    os.makedirs(ANOS, exist_ok=True)
    fc = ec.bacias()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for ano in range(a0, a1 + 1):
        arq = os.path.join(ANOS, f'{ano}.csv.gz')
        if os.path.exists(arq):
            continue
        if time.time() > limite:
            print('Tempo desta vez acabou; a próxima retoma daqui.')
            raise SystemExit(3)
        t0 = time.time()
        for tentativa in range(4):
            try:
                df = extrair(ano, fc, (1, 4, 16, 64)[tentativa])
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {ano}: {str(e)[:150]} | nova tentativa em {30 * (tentativa + 1)} s', flush=True)
                time.sleep(30 * (tentativa + 1))
        else:
            raise RuntimeError(f'{ano}: não deu depois de 4 tentativas')
        df.round(3).to_csv(arq, index=False)
        print(f'   {ano}: {df.id.nunique()} bacias em {time.time() - t0:.0f} s', flush=True)
    print(f'Anos prontos: {len(glob.glob(os.path.join(ANOS, "*.csv.gz")))}')


if __name__ == '__main__':
    main(*map(int, sys.argv[1:3])) if len(sys.argv) >= 3 else main()
