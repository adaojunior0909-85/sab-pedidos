# Protocolo D9 (../PROTOCOLO_D9_ESCOAMENTO_SUPERFICIAL.md): escoamento superficial nunca acima da chuva. Só LÊ o Earth
# Engine. Para cada ano de 1981 a 2018 e cada uma das 512 bacias do CAMELS-BR, a média na bacia (pixel pesado pela
# fração dentro) dos totais mensais de: S0 (superficial entregue hoje), S1 (teto: mín(S0, chuva) dia a dia),
# S2 (chuva x coeficiente superficial do ERA5-Land do mês), S3 (chuva x soma de S0 / chuva do ERA5-Land do mês),
# SUB (subsuperficial entregue hoje) e P (chuva do SAB). Mesma leitura do escoamento_camels.py (fator SMAP dos dias
# V1.0). Grava um CSV por ano em pesquisa/resultados_d9/anos/ (retoma; TEMPO_MAX_MIN limita cada vez: código 3 se
# faltarem anos). Métricas e decisão: d9_metricas.py.
#     python pesquisa/escoamento/d9_extrair.py [ano_ini ano_fim]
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
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar e bacias)

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d9')
ANOS = os.path.join(SAIDA, 'anos')
CAMPOS = ('S0', 'S1', 'S2', 'S3', 'SUB', 'P')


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
            p = i.select('pr_mm').rename('p')
            return ee.Image.cat([sup, sup.min(p).rename('s1'), sub, p]).toFloat()

        dia = ee.ImageCollection(sp.SAB).filterDate(ini, fim).map(ler).sum()
        e = ee.Image(ec.ERA5M.filterDate(ini, fim).first())
        tp = e.select('total_precipitation_sum').multiply(1000).max(1)
        k2 = e.select('surface_runoff_sum').multiply(1000).divide(tp).clamp(0, 1)
        k3 = dia.select('s0').divide(tp).clamp(0, 1)
        p = dia.select('p')
        bandas += [dia.select('s0').rename(f'S0_{m:02d}'), dia.select('s1').rename(f'S1_{m:02d}'),
                   k2.multiply(p).rename(f'S2_{m:02d}'), k3.multiply(p).rename(f'S3_{m:02d}'),
                   dia.select('sub').rename(f'SUB_{m:02d}'), p.rename(f'P_{m:02d}')]
    return ee.Image.cat(bandas).toFloat()


def extrair(ano, feats, partes=1):
    img = pilha_do_ano(ano)
    n = -(-len(feats) // partes)
    todas = []
    for i in range(0, len(feats), n):
        todas += img.reduceRegions(collection=ee.FeatureCollection(feats[i:i + n]), reducer=ee.Reducer.mean(),
                                   crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=8).getInfo()['features']
    linhas = []
    for f in todas:
        pr = f['properties']
        for m in range(1, 13):
            linhas.append({'id': pr['id'], 'ano': ano, 'mes': m, **{k: pr.get(f'{k}_{m:02d}') for k in CAMPOS}})
    return pd.DataFrame(linhas)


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
                print(f'   ⚠️ {ano}: {str(e)[:150]} | nova tentativa em {30 * (tentativa + 1)} s, em pedidos menores', flush=True)
                time.sleep(30 * (tentativa + 1))
        else:
            raise RuntimeError(f'{ano}: não deu depois de 4 tentativas')
        df.round(3).to_csv(arq, index=False)
        print(f'   {ano}: {df.id.nunique()} bacias em {time.time() - t0:.0f} s', flush=True)
    print(f'Anos prontos: {len(glob.glob(os.path.join(ANOS, "*.csv.gz")))}')


if __name__ == '__main__':
    main(*map(int, sys.argv[1:3])) if len(sys.argv) >= 3 else main()
