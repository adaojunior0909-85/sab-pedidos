# D16 (protocolo no validacoes-2: pesquisa/PROTOCOLO_D16_VENTO_PREVISIBILIDADE.md, fixado em 30/11/2026): o vento
# "previsível demais" na previsão estendida é artefato da rede de estações do BR-DWGD?
# Refaz o hindcast da rodada 3 SÓ para o vento, com os mesmos métodos, pontos, alvos e regra, trocando o alvo:
#   (a) vento do SAB (como foi); (b) vento do ERA5-Land no mesmo ponto (independente da rede); (c) vento do SAB sem
#   tendência (removida, em cada ponto, a reta da média anual ajustada em 1981–2010).
# Regra: se em (b) E (c) as combinações aprovadas caírem para no máximo METADE de (a) → artefato (o vento sai do
# piloto); se em (b) ficar com >= 80% das de (a) → sinal real (fica); entre os dois → fica com aviso.
# Chamado por: python pesquisa/extrair_dados.py d16 (workflow "pesquisa_extrair", etapa d16). Saída em
# pesquisa/dados/d16/ (era5/<ano>.csv.gz, resultados de cada alvo e D16_RESULTADOS.md).
import glob
import gzip
import os
import shutil
import subprocess
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(AQUI, 'dados')
D16 = os.path.join(DADOS, 'd16')
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']


def extrair_era5(ee, sp, quinzenas, com_retentativa, lista, lote, ano_ini=1981, ano_fim=2025):
    pasta = os.path.join(D16, 'era5')
    os.makedirs(pasta, exist_ok=True)
    col = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR')
    fcs = [ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(p['lon']), float(p['lat'])]), {'id': p['id']})
                                 for p in lista[i:i + lote]]) for i in range(0, len(lista), lote)]
    for ano in range(ano_ini, ano_fim + 1):
        arq = os.path.join(pasta, f'{ano}.csv.gz')
        if os.path.exists(arq):
            continue
        t0 = time.time()
        bandas, nomes = [], []
        for q, d0, d1 in quinzenas(ano):
            c = col.filterDate(str(d0), str(d1)).map(
                lambda i: i.select('u_component_of_wind_10m').hypot(i.select('v_component_of_wind_10m')).multiply(0.748))
            bandas += [c.mean(), c.count().toFloat()]
            nomes += [f'u2_{q:02d}', f'n_{q:02d}']
        img = ee.Image.cat(bandas).rename(nomes)
        linhas = []
        for fc in fcs:
            r = com_retentativa(lambda: img.reduceRegions(collection=fc, reducer=ee.Reducer.first(), crs=sp.CRS,
                                                           crsTransform=sp.TRANSFORM).getInfo())
            for f in r['features']:
                p = f['properties']
                linhas.append({'id': p['id'], 'ano': ano, **{n: p.get(n) for n in nomes}})
        pd.DataFrame(linhas).sort_values('id').round(4).to_csv(arq, index=False)
        print(f'   ERA5 vento {ano}: {len(linhas)} pontos em {time.time() - t0:.0f} s', flush=True)


def pasta_alvo(nome, tabela_por_ano):
    """Uma cópia da pasta de dados em que o vento da rodada 3 (sab/u2_*) é trocado pelo alvo do teste."""
    p = os.path.join(D16, f'dados_{nome}')
    if os.path.exists(p):
        shutil.rmtree(p)
    os.makedirs(os.path.join(p, 'sab'))
    for f in ('pontos.csv', 'roni_cpc.csv', 'sst_mensal.csv'):
        shutil.copy(os.path.join(DADOS, f), p)
    shutil.copytree(os.path.join(DADOS, 'brdwgd'), os.path.join(p, 'brdwgd'))
    for ano, tab in tabela_por_ano.items():
        tab.to_csv(os.path.join(p, 'sab', f'{ano}.csv.gz'), index=False)
    return p


def sab_vento():
    out = {}
    for a in sorted(glob.glob(os.path.join(DADOS, 'sab', '*.csv.gz'))):
        d = pd.read_csv(a, dtype={'id': str})
        out[int(d.ano.iloc[0])] = d[['id', 'ano'] + [c for c in d.columns if c.startswith(('u2_', 'n_'))]]
    return out


def sem_tendencia(tabs):
    """Tira de cada ponto a reta da média anual do vento ajustada em 1981–2010 (mantém a média de 1981–2010)."""
    todas = pd.concat(tabs.values())
    u = [c for c in todas.columns if c.startswith('u2_')]
    media = todas.assign(m=todas[u].mean(axis=1))[['id', 'ano', 'm']]
    base = media[media.ano.between(1981, 2010)]
    incl = base.groupby('id').apply(lambda g: np.polyfit(g.ano, g.m, 1)[0] if g.m.notna().sum() >= 10 else 0.0)
    out = {}
    for ano, t in tabs.items():
        t = t.copy()
        ajuste = t.id.map(incl).fillna(0) * (ano - 1995.5)
        for c in u:
            t[c] = t[c] - ajuste
        out[ano] = t
    return out


def aprovadas(pasta_res):
    d = pd.read_csv(os.path.join(pasta_res, 'metodo_escolhido_por_celula.csv'))
    d = d[(d.variavel == 'u2') & d.regiao.isin(REGIOES)]
    return int((d.aprovado_regra & (d.produto != 'C0')).sum()), len(d)


def rodar_hindcast(dados, saida):
    subprocess.run([sys.executable, os.path.join(AQUI, 'hindcast.py'), '--dados', dados, '--saida', saida,
                    '--variaveis', 'u2'], check=True)


def main(ee, sp, quinzenas, com_retentativa, lista, lote):
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'scipy'], check=False)
    os.makedirs(D16, exist_ok=True)
    extrair_era5(ee, sp, quinzenas, com_retentativa, lista, lote)
    sab = sab_vento()
    era5 = {int(os.path.basename(a)[:4]): pd.read_csv(a, dtype={'id': str})
            for a in sorted(glob.glob(os.path.join(D16, 'era5', '*.csv.gz')))}
    res = {}
    for nome, tabs in [('a_sab', sab), ('b_era5', era5), ('c_sem_tendencia', sem_tendencia(sab))]:
        dados = pasta_alvo(nome, tabs)
        saida = os.path.join(D16, f'resultado_{nome}')
        rodar_hindcast(dados, saida)
        res[nome] = aprovadas(saida)
        shutil.rmtree(dados)                  # a cópia dos dados não vai para o repositório
        print(f'   {nome}: {res[nome][0]} de {res[nome][1]} aprovadas', flush=True)
    a, b, c = res['a_sab'][0], res['b_era5'][0], res['c_sem_tendencia'][0]
    if b <= a / 2 and c <= a / 2:
        dec = '**Artefato da rede de estações**: com o vento do ERA5 e sem a tendência, as aprovadas caem à metade ou menos. O vento sai do piloto da previsão estendida e o D10 procura os degraus do vento no histórico.'
    elif b >= 0.8 * a:
        dec = '**Sinal real**: com o vento do ERA5 (independente da rede) ficam 80% ou mais das aprovadas. O vento fica no piloto.'
    else:
        dec = '**Entre as duas faixas**: o vento fica no piloto com aviso; a conferência para frente decide.'
    L = ['# D16: o vento "previsível demais" (resultado)', '',
         'Mesmo hindcast da rodada 3, só o vento, trocando o alvo (combinações aprovadas de 60: 5 regiões × 4 estações × 3 alvos).',
         '', '| Alvo | Aprovadas |', '|---|---|',
         f'| (a) vento do SAB (BR-DWGD) | {a} de {res["a_sab"][1]} |',
         f'| (b) vento do ERA5-Land (independente da rede) | {b} de {res["b_era5"][1]} |',
         f'| (c) vento do SAB sem tendência | {c} de {res["c_sem_tendencia"][1]} |', '', '## Decisão (regra fixada antes)', '', dec]
    with open(os.path.join(D16, 'D16_RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
