# CONFERÊNCIA DA V1.8 GRAVADA (só leitura; roda sozinha DEPOIS da tarefa de gravação gravar_v18, que ainda não existe).
# Pedido do responsável (04/12/2026 ~00h56, "pode seguir"): conferência ANA/INMET + K16 da V1.8 gravada, automática.
# Como as métricas contra ANA, INMET e SMAP já foram medidas no SAB_SIM/V18S (pesquisa/resultados_cascata/V18S.md e
# METRICAS_COMPLETAS.md), a conferência prova que o SAB_V1 de 2026 ficou IGUAL ao V18S, pixel a pixel, em pontos
# sorteados de todos os dias: se for igual, aquelas métricas valem para a versão gravada; se não, falha e avisa.
#   python pesquisa/conferencias/conferir_gravacao_v18.py     (CONF_PONTOS=300 por dia; CONF_SECO=1 só lista)
import json
import os
import random
import sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (PESQ, RAIZ, os.path.join(PESQ, 'cascata')):
    sys.path.insert(0, p)
# [08/12, D35 emenda 9] GRAVAR_VERSAO=V1.9: confere a V1.9 gravada contra a SAB_SIM/V19S (estado e saída próprios)
VERSAO = os.environ.get('GRAVAR_VERSAO', 'V1.8').strip()
SIM_NOME, SUF = {'V1.8': ('V18S', 'v18'), 'V1.9': ('V19S', 'v19')}[VERSAO]
SIM_NOME = os.environ.get('GRAVAR_SIM') or SIM_NOME          # [08/12, emenda 10] V1.9 tratada: V19T
SAIDA = os.path.join(PESQ, f'resultados_gravacao_{SUF}')
BRT = timezone(timedelta(hours=-3))
TOL = 1e-4                                   # diferença máxima aceita (arredondamento de exportação)


def main():
    import ee
    import sim as S
    import sab_pedido as sp
    ee.Initialize(project=sp.PROJETO)
    n_pts = int(os.environ.get('CONF_PONTOS', '300'))
    v18 = ee.ImageCollection(f'{S.SIM}/{SIM_NOME}')
    ids = sorted(v18.aggregate_array('system:index').getInfo())
    # [04/12] só os dias que a gravação trocou (rotinas/gravacao/estado_gravar_v18.json): os dias de previsão do V18S
    # (congelados em 23/11) já foram refeitos pelo motor e não são comparáveis
    arq_est = os.path.join(RAIZ, 'rotinas', 'gravacao', f'estado_gravar_{SUF}.json')
    if os.path.exists(arq_est):
        trocados = {o[-8:] for o in json.load(open(arq_est)).get('trocados', [])}
        if trocados:
            ids = [i for i in ids if i[-8:] in trocados]
    v1 = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-01-01')
    v1_ids = {i[-8:]: i for i in v1.aggregate_array('system:index').getInfo()}
    os.makedirs(SAIDA, exist_ok=True)
    if os.environ.get('CONF_SECO') == '1':
        print(f'{len(ids)} dias no {SIM_NOME}; {len(v1_ids)} dias de 2026 no SAB_V1')
        return 0
    random.seed(20261204)
    linhas, faltam, difs = [], [], []
    regiao = ee.Geometry.Rectangle([-74, -34, -34, 6])
    for i in ids:
        d = i[-8:]
        if d not in v1_ids:
            faltam.append(d)
            continue
        a = ee.Image(f'{S.SIM}/{SIM_NOME}/{i}')
        b = ee.ImageCollection(sp.SAB).filter(ee.Filter.eq('system:index', v1_ids[d])).first()
        bandas = a.bandNames().getInfo()
        dif = a.select(bandas).subtract(ee.Image(b).select(bandas)).abs()
        pts = dif.sample(region=regiao, scale=11132, numPixels=n_pts, seed=random.randint(1, 10**6), geometries=False)
        mx = pts.reduceColumns(ee.Reducer.max().repeat(len(bandas)), bandas).get('max').getInfo()
        props = ee.Image(b).toDictionary().getInfo()
        m = max(x for x in mx if x is not None) if any(x is not None for x in mx) else None
        difs.append(m)
        linhas.append({'dia': d, 'max_dif': m, 'pior_banda': bandas[mx.index(m)] if m is not None else '',
                       'versao': props.get('versao'), 'algoritmo': props.get('alg') or props.get('algoritmo') or props.get('Versao_Algoritmo')})
        print(f'   {d}: maior diferença {m}', flush=True)
    import pandas as pd
    pd.DataFrame(linhas).to_csv(os.path.join(SAIDA, 'CONFERENCIA.csv'), index=False)
    ruins = [x for x in linhas if x['max_dif'] is None or x['max_dif'] > TOL]
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    ok = not ruins and not faltam
    txt = [f'# Conferência da {VERSAO} gravada no SAB_V1 ({agora}, Brasília)', '',
           f'{len(linhas)} dias comparados com o SAB_SIM/{SIM_NOME} em {n_pts} pontos sorteados por dia, todas as bandas.', '',
           f'- Resultado: **{f"IGUAL ao {SIM_NOME} (as métricas de {SIM_NOME}.md valem para a versão gravada)" if ok else "DIFERENTE"}**',
           f'- Dias do {SIM_NOME} que faltam no SAB_V1: {len(faltam)} {faltam[:10]}',
           f'- Dias com diferença acima de {TOL}: {len(ruins)} {[x["dia"] for x in ruins[:10]]}',
           f'- Detalhe por dia: `CONFERENCIA.csv`']
    open(os.path.join(SAIDA, 'CONFERENCIA.md'), 'w', encoding='utf-8').write('\n'.join(txt) + '\n')
    print('\n'.join(txt))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
