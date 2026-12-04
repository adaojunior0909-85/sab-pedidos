# UMIDADE DO SOLO: DEGRAU DE 2015 E VIÉS SECO CONTRA O GLDAS, PONTO A PONTO (emenda 5 do D35, item U).
# Pedido do responsável (04/12/2026 01h27 e 01h29): "sobre a umidade a mesma coisa" (tratar os pontos que pioram um a
# um, cuidando dos degraus) e "Pode, salve tudo, colocar rodar tudo no GitHub". NÃO usa o Earth Engine: lê o cache da
# conferência de 04/12 01h18 (`resultados_d13/dias/`, `resultados_d13/gldas_dia15/`, `resultados_d9b/pontos.json`).
# Perguntas (fixadas antes, em pesquisa/PROTOCOLO_D35_EVIDENCIAS.md, emenda 5):
#   U1. O degrau de 2015 é especial? Degrau "placebo" em cada ano de 2005 a 2020 (5 anos depois − 5 anos antes da
#       diferença SAB − GLDAS, mediana dos pontos, IC 95% bootstrap). 2015 só é "mudança de série" se o IC dele ficar
#       fora de zero E o |degrau| de 2015 for o maior dos anos-placebo, ou ≥ 2× a mediana dos |degraus| placebo.
#   U2. De que lado está o degrau? Degrau de cada série sozinha (SAB e GLDAS) contra a própria climatologia mensal;
#       o lado com |degrau| maior e IC fora de zero é apontado (o outro lado vira "sem degrau").
#   U3. Viés seco por ponto (SAB − GLDAS, média 1961–2025), por região e clima, com a lista dos pontos com
#       |viés| > 0,05 m³/m³ e dos pontos com |degrau 2015| > 0,02 m³/m³ (vão para registro/TRATAMENTOS_POR_PONTO.md).
# Nada aqui decide um tratamento: a saída diz onde o tratamento vai ser testado (regra na emenda 5).
# Saída: pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md, degrau_vies_por_ponto.csv, degrau_placebo.csv.
#     python pesquisa/solo/degrau_2015_vies_seco.py        (DEGRAU_SINTETICO=1: só o teste sintético)
import glob
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
for p in (AQUI, PESQ, os.path.join(PESQ, 'cascata')):
    sys.path.insert(0, p)
R13 = os.path.join(PESQ, 'resultados_d13')
BRT = timezone(timedelta(hours=-3))
N_BOOT, SEMENTE = 1000, 20261201
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
UF_REG = {'AC': 'Norte', 'AP': 'Norte', 'AM': 'Norte', 'PA': 'Norte', 'RO': 'Norte', 'RR': 'Norte', 'TO': 'Norte',
          'AL': 'Nordeste', 'BA': 'Nordeste', 'CE': 'Nordeste', 'MA': 'Nordeste', 'PB': 'Nordeste', 'PE': 'Nordeste',
          'PI': 'Nordeste', 'RN': 'Nordeste', 'SE': 'Nordeste', 'DF': 'Centro-Oeste', 'GO': 'Centro-Oeste',
          'MT': 'Centro-Oeste', 'MS': 'Centro-Oeste', 'ES': 'Sudeste', 'MG': 'Sudeste', 'RJ': 'Sudeste', 'SP': 'Sudeste',
          'PR': 'Sul', 'RS': 'Sul', 'SC': 'Sul'}
LIM_VIES, LIM_DEGRAU = 0.05, 0.02


def ic(x, semente=SEMENTE):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    if len(x) < 10:
        return np.nan, np.nan, np.nan
    rng = np.random.default_rng(semente)
    b = np.median(x[rng.integers(0, len(x), (N_BOOT, len(x)))], 1)
    return float(np.median(x)), float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))


def degrau_por_ponto(d, col, ano):
    """Média por ponto de col em [ano, ano+4] menos em [ano−5, ano−1]."""
    a = d[d.ano.between(ano - 5, ano - 1)].groupby('ponto')[col].mean()
    b = d[d.ano.between(ano, ano + 4)].groupby('ponto')[col].mean()
    return (b - a).dropna()


def montar():
    p = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    import unicodedata
    nome = {'ACRE': 'AC', 'AMAPA': 'AP', 'AMAZONAS': 'AM', 'PARA': 'PA', 'RONDONIA': 'RO', 'RORAIMA': 'RR', 'TOCANTINS': 'TO',
            'ALAGOAS': 'AL', 'BAHIA': 'BA', 'CEARA': 'CE', 'MARANHAO': 'MA', 'PARAIBA': 'PB', 'PERNAMBUCO': 'PE',
            'PIAUI': 'PI', 'RIO GRANDE DO NORTE': 'RN', 'SERGIPE': 'SE', 'DISTRITO FEDERAL': 'DF', 'GOIAS': 'GO',
            'MATO GROSSO': 'MT', 'MATO GROSSO DO SUL': 'MS', 'ESPIRITO SANTO': 'ES', 'MINAS GERAIS': 'MG',
            'RIO DE JANEIRO': 'RJ', 'SAO PAULO': 'SP', 'PARANA': 'PR', 'RIO GRANDE DO SUL': 'RS', 'SANTA CATARINA': 'SC'}
    sem = p.uf.map(lambda u: unicodedata.normalize('NFKD', str(u)).encode('ascii', 'ignore').decode().upper().strip())
    p['regiao'] = sem.map(nome).fillna(sem).map(UF_REG)
    try:
        import estratos as X
        p['clima'] = X.estratos(p.lat.values, p.lon.values)['clima']
    except Exception as x:  # noqa: BLE001
        print('clima indisponível:', x, flush=True)
        p['clima'] = None
    s = pd.concat([pd.read_csv(a, usecols=['data', 'ponto', 'sm5'], parse_dates=['data'])
                   for a in sorted(glob.glob(os.path.join(R13, 'dias', '*.csv.gz')))], ignore_index=True)
    s = s[s.data.dt.day == 15]
    g = pd.concat([pd.read_csv(a, parse_dates=['data']) for a in sorted(glob.glob(os.path.join(R13, 'gldas_dia15', '*.csv')))],
                  ignore_index=True)
    d = s.merge(g, on=['ponto', 'data'], how='inner').rename(columns={'sm5': 'sab'}).dropna(subset=['sab', 'gldas'])
    d['ano'], d['mes'] = d.data.dt.year, d.data.dt.month
    d['dif'] = d.sab - d.gldas
    for c in ('sab', 'gldas'):       # anomalia contra a climatologia mensal do próprio ponto (para o U2)
        d[f'a_{c}'] = d[c] - d.groupby(['ponto', 'mes'])[c].transform('mean')
    return p, d


def analisar(p, d):
    plac = []
    for ano in range(2005, 2021):
        m, lo, hi = ic(degrau_por_ponto(d, 'dif', ano).to_numpy())
        ms, los, his = ic(degrau_por_ponto(d, 'a_sab', ano).to_numpy())
        mg, log_, hig = ic(degrau_por_ponto(d, 'a_gldas', ano).to_numpy())
        plac.append({'ano': ano, 'degrau_dif': m, 'ic_lo': lo, 'ic_hi': hi, 'degrau_sab': ms, 'sab_lo': los, 'sab_hi': his,
                     'degrau_gldas': mg, 'gldas_lo': log_, 'gldas_hi': hig})
    plac = pd.DataFrame(plac)
    r15 = plac[plac.ano == 2015].iloc[0]
    outros = plac[plac.ano != 2015].degrau_dif.abs()
    fora = (r15.ic_lo > 0) or (r15.ic_hi < 0)
    especial = fora and (abs(r15.degrau_dif) >= outros.max() or abs(r15.degrau_dif) >= 2 * outros.median())
    lado_s = abs(r15.degrau_sab) if (r15.sab_lo > 0 or r15.sab_hi < 0) else 0
    lado_g = abs(r15.degrau_gldas) if (r15.gldas_lo > 0 or r15.gldas_hi < 0) else 0
    lado = 'nenhum' if max(lado_s, lado_g) == 0 else ('SAB' if lado_s > lado_g else 'GLDAS')
    pp = p.set_index('ponto')
    pp['vies'] = d.groupby('ponto').dif.mean()
    pp['vies_ate_2014'] = d[d.ano <= 2014].groupby('ponto').dif.mean()
    pp['vies_2015_em_diante'] = d[d.ano >= 2015].groupby('ponto').dif.mean()
    pp['degrau_2015'] = degrau_por_ponto(d, 'dif', 2015)
    pp['degrau_2015_sab'] = degrau_por_ponto(d, 'a_sab', 2015)
    pp['degrau_2015_gldas'] = degrau_por_ponto(d, 'a_gldas', 2015)
    pp['marca_vies'] = pp.vies.abs() > LIM_VIES
    pp['marca_degrau'] = pp.degrau_2015.abs() > LIM_DEGRAU
    return plac, pp.reset_index(), especial, lado, r15


def relatorio(plac, pp, especial, lado, r15):
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    L = [f'# Umidade do solo: degrau de 2015 e viés seco contra o GLDAS, ponto a ponto ({agora}, Brasília)', '',
         'Emenda 5 do D35 (item U). Sem Earth Engine: cache da conferência de 04/12 01h18. SAB 0–5 cm × GLDAS Noah '
         '0–10 cm, dia 15 de cada mês, 1961–2025, 2.000 pontos do SMAP. Mediana dos pontos, IC 95% por bootstrap.', '',
         '## U1. O degrau de 2015 é especial? (degrau = 5 anos depois − 5 anos antes, m³/m³)', '',
         '| Ano | SAB − GLDAS (IC 95%) | Só SAB (IC) | Só GLDAS (IC) |', '|---|---|---|---|']
    for r in plac.itertuples():
        L.append(f'| {r.ano} | {r.degrau_dif:+.4f} ({r.ic_lo:+.4f} a {r.ic_hi:+.4f}) | {r.degrau_sab:+.4f} '
                 f'({r.sab_lo:+.4f} a {r.sab_hi:+.4f}) | {r.degrau_gldas:+.4f} ({r.gldas_lo:+.4f} a {r.gldas_hi:+.4f}) |')
    L += ['', f'**Leitura (regra fixada antes):** 2015 {"É" if especial else "NÃO é"} mudança de série especial '
          f'(degrau {r15.degrau_dif:+.4f}; maior |degrau| dos outros anos {plac[plac.ano != 2015].degrau_dif.abs().max():.4f}; '
          f'mediana {plac[plac.ano != 2015].degrau_dif.abs().median():.4f}). Lado do degrau (U2): **{lado}**.', '',
          '## U3. Viés SAB − GLDAS por região e clima (m³/m³)', '',
          '| Estrato | Pontos | Viés 1961–2025 (IC) | Até 2014 | 2015 em diante | Degrau 2015 | Pontos |viés| > 0,05 | Pontos |degrau| > 0,02 |',
          '|---|---|---|---|---|---|---|---|']
    grupos = [('Brasil', pp)] + [(r, pp[pp.regiao == r]) for r in REG]
    if pp.clima.notna().any():
        grupos += [(c, pp[pp.clima == c]) for c in sorted(pp.clima.dropna().unique())]
    for nome, g in grupos:
        if not len(g):
            continue
        m, lo, hi = ic(g.vies.to_numpy())
        L.append(f'| {nome} | {len(g)} | {m:+.3f} ({lo:+.3f} a {hi:+.3f}) | {g.vies_ate_2014.median():+.3f} | '
                 f'{g.vies_2015_em_diante.median():+.3f} | {g.degrau_2015.median():+.4f} | {int(g.marca_vies.sum())} | '
                 f'{int(g.marca_degrau.sum())} |')
    L += ['', '## Pontos marcados (lista completa em `degrau_vies_por_ponto.csv`; vão ao inventário de tratamentos)', '',
          f'- |viés| > {LIM_VIES} m³/m³: {int(pp.marca_vies.sum())} pontos; |degrau 2015| > {LIM_DEGRAU} m³/m³: '
          f'{int(pp.marca_degrau.sum())} pontos; os dois: {int((pp.marca_vies & pp.marca_degrau).sum())}.',
          '- Os 15 mais secos: ' + ', '.join(f'{int(r.ponto)} ({r.regiao}, {r.vies:+.3f})'
                                           for r in pp.nsmallest(15, 'vies').itertuples()) + '.',
          '- Os 15 maiores degraus: ' + ', '.join(f'{int(r.ponto)} ({r.regiao}, {r.degrau_2015:+.3f})'
                                                for r in pp.reindex(pp.degrau_2015.abs().sort_values(ascending=False).index)
                                                .head(15).itertuples()) + '.', '',
          '## Como ler (fixado antes, emenda 5)', '',
          '- GLDAS é modelo, não verdade: o viés é diferença entre duas estimativas. O tratamento do viés seco só é testado '
          'contra o SMAP (2015–2025, pontos fora do ajuste) e contra o GLDAS por década; não é calibrado no GLDAS.',
          '- Se 2015 NÃO é especial, o "degrau de 2015" é variação comum entre períodos e não pede tratamento próprio; '
          'o U0T volta a depender só do viés seco. Se É especial e o lado é o SAB, o tratamento é testado no SAB '
          '(homogeneização na data, D10); se o lado é o GLDAS, o SAB não muda.', '']
    return '\n'.join(L) + '\n'


def sintetico():
    rng = np.random.default_rng(0)
    datas = pd.date_range('2000-01-15', '2025-12-15', freq='MS') + pd.Timedelta(days=14)
    d = pd.DataFrame({'ponto': np.repeat(np.arange(60), len(datas)), 'data': np.tile(datas, 60)})
    d['ano'], d['mes'] = d.data.dt.year, d.data.dt.month
    d['gldas'] = 0.3 + rng.normal(0, 0.01, len(d))
    d['sab'] = d.gldas - 0.03 + np.where(d.ano >= 2015, 0.02, 0.0)
    d['dif'] = d.sab - d.gldas
    for c in ('sab', 'gldas'):
        d[f'a_{c}'] = d[c] - d.groupby(['ponto', 'mes'])[c].transform('mean')
    p = pd.DataFrame({'ponto': np.arange(60), 'regiao': 'Sul', 'clima': 'úmido', 'uf': 'PR', 'lat': -25.0, 'lon': -50.0})
    plac, pp, especial, lado, r15 = analisar(p, d)
    assert especial and lado == 'SAB', (especial, lado)
    assert abs(r15.degrau_dif - 0.02) < 0.003
    d2 = d.assign(sab=d.gldas - 0.03)
    d2['dif'] = d2.sab - d2.gldas
    d2['a_sab'] = d2.sab - d2.groupby(['ponto', 'mes']).sab.transform('mean')
    assert not analisar(p, d2)[2], 'sem degrau não pode ser especial'
    print('sintético do degrau de 2015 e do viés seco: ok', flush=True)


def main():
    p, d = montar()
    plac, pp, especial, lado, r15 = analisar(p, d)
    plac.round(5).to_csv(os.path.join(R13, 'degrau_placebo.csv'), index=False)
    pp.round(5).to_csv(os.path.join(R13, 'degrau_vies_por_ponto.csv'), index=False)
    txt = relatorio(plac, pp, especial, lado, r15)
    open(os.path.join(R13, 'DEGRAU_2015_VIES_SECO.md'), 'w', encoding='utf-8').write(txt)
    print(txt, flush=True)
    return 0


if __name__ == '__main__':
    sintetico()
    if os.environ.get('DEGRAU_SINTETICO') != '1':
        sys.exit(main())
