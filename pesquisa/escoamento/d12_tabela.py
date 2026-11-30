# D12 (pesquisa/PROTOCOLO_D12_ESCOAMENTO_TREINADO.md, emendas 1–5): a tabela bacia-mês para o treino.
# Junta a extração mensal (pesquisa/resultados_d12/mensal/<ano>.csv.gz), os fixos do lugar (estaticos.csv,
# uso_terra.csv.gz: 1961–1984 com o mapa de 1985), o RONI, a vazão (CAMELS-BR, 1980–2018 e 1960–1979) e calcula:
#   memória: chuva, ETo e déficit dos 1, 2, 3, 6 e 12 meses anteriores; umidade do mês anterior;
#   percentis no próprio lugar e mês do calendário (chuva, antecedente de 3 meses, umidade 0–100);
#   aridez e chuva média anual (1991–2020); mês (seno, cosseno); fase do RONI;
#   alvo: ln(vazão ÷ escoamento M0), limitado a ±ln 4; classe de umidade (como o D9-B).
# Região do IBGE da bacia: a UF do pluviômetro da ANA mais próximo do posto fluviométrico (inventário do D17).
import glob
import os

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
R12 = os.environ.get('D12_DIR') or os.path.join(RAIZ, 'pesquisa', 'resultados_d12')
CAM = os.path.join(RAIZ, 'pesquisa', 'dados', 'camels_d12')
LIM = np.log(4)

NUCLEO = ['chuva', 'chuva_m1', 'chuva_m3', 'chuva_m6', 'p_chuva', 'solo_0_5', 'solo_0_100', 'p_solo', 'eto', 'et_real',
          'tmax', 'tmin', 'era5_esc_sup', 'era5_esc_sub', 'k3', 'altitude_m', 'declividade_graus', 'areia_0cm',
          'argila_0cm', 'floresta', 'lavoura', 'pasto', 'urbano_solo', 'aridez', 'mes_sen', 'mes_cos']


def regiao_ibge(b):
    inv = pd.read_csv(os.path.join(RAIZ, 'pesquisa', 'dados', 'd17', 'inventario.csv'))
    from scipy.spatial import cKDTree
    t = cKDTree(np.c_[inv.lat, inv.lon])
    _, i = t.query(np.c_[b.gauge_lat, b.gauge_lon])
    return inv.regiao.to_numpy()[i]


def montar(com_vazao=True):
    arqs = sorted(glob.glob(os.path.join(R12, 'mensal', '*.csv.gz')))
    d = pd.concat([pd.read_csv(a) for a in arqs], ignore_index=True).sort_values(['id', 'ano', 'mes'])
    d['t'] = d.ano * 12 + d.mes
    g = d.groupby('id')
    for v in ('chuva', 'eto', 'deficit'):
        s = g[v].shift(1)
        for k in (1, 2, 3, 6, 12):
            d[f'{v}_m{k}'] = s.groupby(d.id).rolling(k, min_periods=k).sum().reset_index(level=0, drop=True)
    for v in ('solo_0_5', 'solo_0_100'):
        d[f'{v}_ant'] = g[v].shift(1)
    # meses seguidos de verdade (sem buraco) para a memória
    d.loc[g.t.diff().ne(1), [c for c in d.columns if c.endswith(('_m1', '_ant'))]] = np.nan
    gm = d.groupby(['id', 'mes'])
    d['p_chuva'] = gm.chuva.rank(pct=True)
    d['p_antecedente'] = gm.chuva_m3.rank(pct=True)
    d['p_solo'] = gm.solo_0_100.rank(pct=True)
    d['solo_rel'] = d.solo_0_100 / d.groupby('id').solo_0_100.transform('max')
    d['k3'] = d.m0_sup / d.chuva.clip(lower=0.1)
    clim = d[d.ano.between(1991, 2020)].groupby('id')[['chuva', 'eto']].mean() * 12
    d = d.merge((clim.chuva / clim.eto.clip(lower=1)).rename('aridez'), on='id', how='left')
    d = d.merge(clim.chuva.rename('chuva_media_anual'), on='id', how='left')
    d['mes_sen'], d['mes_cos'] = np.sin(2 * np.pi * d.mes / 12), np.cos(2 * np.pi * d.mes / 12)
    roni = pd.read_csv(os.path.join(RAIZ, 'pesquisa', 'dados', 'roni_cpc.csv'))[['ano', 'mes', 'RONI']]
    d = d.merge(roni, on=['ano', 'mes'], how='left')
    d['fase_enso'] = np.sign(d.RONI.where(d.RONI.abs() >= 0.5, 0))
    est = pd.read_csv(os.path.join(R12, 'estaticos.csv'))
    d = d.merge(est, on='id', how='left')
    uso = pd.read_csv(os.path.join(R12, 'uso_terra.csv.gz'))
    d['ano_uso'] = d.ano.clip(lower=uso.ano.min(), upper=uso.ano.max())
    d = d.merge(uso.rename(columns={'ano': 'ano_uso'}), on=['id', 'ano_uso'], how='left')
    b = pd.read_csv(os.path.join(CAM, 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    b['regiao_ibge'] = regiao_ibge(b)
    d = d.merge(b[['id', 'gauge_region', 'regiao_ibge', 'area_gsim', 'regulation_degree', 'consumptive_use_perc',
                   'avaliacao']], on='id', how='left')
    d['classe'] = np.select([((d.p_chuva >= 0.67) & (d.p_antecedente >= 0.67)) | (d.solo_rel >= 0.95),
                             (d.p_chuva <= 0.33) & (d.p_antecedente <= 0.33)], ['encharcado', 'seco'], 'normal')
    if com_vazao:
        q = pd.concat([pd.read_csv(os.path.join(CAM, 'vazao_mensal.csv.gz')),
                       pd.read_csv(os.path.join(CAM, 'vazao_mensal_1961_1979.csv.gz'))]).drop_duplicates(['id', 'ano', 'mes'])
        d = d.merge(q, on=['id', 'ano', 'mes'], how='left')
        ok = (d.q_obs_mm > 0) & (d.m0_total > 0)
        d['alvo'] = np.where(ok, np.log(d.q_obs_mm.clip(lower=1e-3) / d.m0_total.clip(lower=1e-3)).clip(-LIM, LIM), np.nan)
    return d


def entradas(d, conjunto):
    """'nucleo' = seção 3 original; 'nivel1' = tudo do nível 1 (emenda 1). Nada de lat/lon, código ou vazão."""
    if conjunto == 'nucleo':
        return [c for c in NUCLEO if c in d.columns]
    fora = {'id', 't', 'ano', 'mes', 'ano_uso', 'q_obs_mm', 'alvo', 'gauge_region', 'regiao_ibge', 'area_gsim', 'avaliacao',
            'classe', 'gauge_lat', 'gauge_lon'}
    return [c for c in d.columns if c not in fora and pd.api.types.is_numeric_dtype(d[c])]


if __name__ == '__main__':
    d = montar()
    print(d.shape, d.alvo.notna().sum(), 'meses com alvo;', len(entradas(d, 'nivel1')), 'entradas no nível 1')
