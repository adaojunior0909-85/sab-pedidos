# Vazão mensal 1961–1979 das bacias do CAMELS-BR v1.1 (Chagas et al., 2020; doi:10.5281/zenodo.3964745; CC-BY-4.0), a
# partir do arquivo em m³/s (02), convertida para mm/mês pela área da bacia (area_gsim): mm = Q × 86.400 ÷ (área × 10⁶)
# × 1.000, somado no mês; só meses com >= 25 dias observados (a mesma regra do arquivo de 1980–2018). Para o teste
# histórico (1961–1979) do D9, D11, D12 e do SAB_V2. Saída: pesquisa/dados/camels_d12/vazao_mensal_1961_1979.csv.gz
#     python pesquisa/escoamento/preparar_vazao_historica.py /pasta/extraida
import glob
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(AQUI, '..', 'dados', 'camels_d12')


def main(pasta):
    b = pd.read_csv(os.path.join(DADOS, 'bacias.csv'), dtype={'gauge_id': str})
    area = dict(zip(b.gauge_id, b.area_gsim))
    linhas = []
    for arq in glob.glob(os.path.join(pasta, '02_CAMELS_BR_streamflow_m3s', '*_streamflow_m3s.txt')):
        gid = os.path.basename(arq).split('_')[0]
        if gid not in area:
            continue
        q = pd.read_csv(arq, sep=r'\s+').dropna(subset=['streamflow_m3s'])
        q = q[q.year.between(1960, 1979)]
        if q.empty:
            continue
        q['mm'] = q.streamflow_m3s * 86400 / (area[gid] * 1e6) * 1000
        g = q.groupby(['year', 'month'])['mm'].agg(['sum', 'count']).reset_index()
        g = g[g['count'] >= 25]
        dias = pd.to_datetime(dict(year=g.year, month=g.month, day=1)).dt.days_in_month
        g['q_obs_mm'] = (g['sum'] / g['count'] * dias).round(3)
        g.insert(0, 'id', gid)
        linhas.append(g[['id', 'year', 'month', 'q_obs_mm']].rename(columns={'year': 'ano', 'month': 'mes'}))
    v = pd.concat(linhas)
    v.to_csv(os.path.join(DADOS, 'vazao_mensal_1961_1979.csv.gz'), index=False)
    print(f'{v.id.nunique()} bacias com vazão em 1960–1979; {len(v)} bacia-meses')


if __name__ == '__main__':
    main(sys.argv[1])
