# D6, emenda 3: valores mensais das estações CONVENCIONAIS do INMET (BDMEP, diários 1961–2026), com as regras do D6.
# Radiação pela insolação (Angström, FAO-56). Saída: resultados_decisiva/d6c/estacoes.csv, mensal.csv (2024–2026, para
# o D6) e mensal_1961_2026.csv.gz (tudo, para testes futuros).
#     python pesquisa/decisiva_d6c_dados.py <pasta com os CSV extraídos>
import calendar
import glob
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d6 as D6  # noqa: E402

SAI = os.path.join(D6.SAIDA, 'd6c')
UF_POR_CODIGO = None


def ra_n(lat, doy):
    phi = np.radians(lat)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    dec = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(dec), -1, 1))
    ra = 24 * 60 / np.pi * 0.0820 * dr * (ws * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(ws))
    return ra, 24 / np.pi * ws


def ler(arq):
    with open(arq, encoding='latin1') as f:
        cab = [next(f) for _ in range(9)]
    meta = {l.split(':', 1)[0].strip(): l.split(':', 1)[1].strip() for l in cab if ':' in l}
    with open(arq, encoding='latin1') as f:
        linhas = f.read().splitlines()
    k = next(i for i, l in enumerate(linhas) if l.startswith('Data Medicao'))
    d = pd.read_csv(arq, sep=';', skiprows=k, header=0, encoding='latin1', na_values=['null', ''], low_memory=False)
    nomes = {'Data Medicao': 'data', 'EVAPORACAO': 'evap', 'INSOLACAO': 'insol', 'PRECIPITACAO': 'chuva',
             'TEMPERATURA MAXIMA': 'tmax', 'TEMPERATURA MEDIA': 'tmed', 'TEMPERATURA MINIMA': 'tmin',
             'UMIDADE RELATIVA DO AR, MEDIA': 'ur', 'UMIDADE RELATIVA DO AR, MINIMA': 'urmin', 'VENTO': 'vento'}
    ren = {}
    for c in d.columns:
        for chave, novo in nomes.items():
            if str(c).startswith(chave) and novo not in ren.values():
                ren[c] = novo
                break
    d = d.rename(columns=ren)
    for c in nomes.values():
        if c not in d:
            d[c] = np.nan
    d = d[list(nomes.values())]
    d['data'] = pd.to_datetime(d.data, errors='coerce')
    for c in d.columns[1:]:
        d[c] = pd.to_numeric(d[c], errors='coerce')
    return meta, d.dropna(subset=['data'])


def main():
    pasta = sys.argv[1]
    os.makedirs(SAI, exist_ok=True)
    # UF e região: pelo cadastro das automáticas não dá; usa o estado no polígono pelo nome do arquivo? O BDMEP não
    # traz a UF no cabeçalho: a região sai das coordenadas (estado mais próximo entre as estações automáticas do D6).
    auto = pd.read_csv(os.path.join(D6.SAIDA, 'd6h', 'estacoes.csv'))
    auto = auto[auto.lat > -35]
    metas, linhas = [], []
    for arq in sorted(glob.glob(os.path.join(pasta, '**', 'dados_*_D_*.csv'), recursive=True)):
        meta, d = ler(arq)
        try:
            cod, lat, lon, alt = meta['Codigo Estacao'], float(meta['Latitude']), float(meta['Longitude']), float(meta['Altitude'])
        except (KeyError, ValueError):
            continue
        k = ((auto.lat - lat) ** 2 + (auto.lon - lon) ** 2).idxmin()
        metas.append({'codigo': cod, 'nome': meta.get('Nome'), 'uf': auto.loc[k, 'uf'], 'lat': lat, 'lon': lon, 'alt': alt})
        d = d.set_index('data')
        d.loc[~d.tmax.between(-10, 50), 'tmax'] = np.nan
        d.loc[~d.tmin.between(-10, 50), 'tmin'] = np.nan
        d.loc[~((d.ur > 0) & (d.ur <= 100)), 'ur'] = np.nan
        d.loc[~d.vento.between(0, 40), 'vento'] = np.nan
        d.loc[~d.chuva.between(0, 500), 'chuva'] = np.nan
        doy = d.index.dayofyear
        ra, nmax = ra_n(lat, doy)
        d['rs'] = np.where(d.insol.between(0, 15), (0.25 + 0.50 * np.clip(d.insol / nmax, 0, 1)) * ra, np.nan)
        d['u2'] = d.vento * 0.748
        es = (D6.e0(d.tmax) + D6.e0(d.tmin)) / 2
        d['vpd'] = es * (1 - d.ur / 100)
        d['eto'] = D6.eto_fao56(d.tmax, d.tmin, d.ur, d.u2, d.rs, lat, alt, doy)
        for (a, m), x in d.groupby([d.index.year, d.index.month]):
            nd = calendar.monthrange(a, m)[1]
            r = {'codigo': cod, 'ano': a, 'mes': m}
            for v in ('tmax', 'tmin', 'ur', 'vpd', 'rs', 'u2', 'eto'):
                r[v] = x[v].mean() if x[v].count() >= 25 else np.nan
            r['chuva'] = x.chuva.sum() if x.chuva.count() == nd else np.nan
            linhas.append(r)
    e = pd.DataFrame(metas).drop_duplicates('codigo')
    e['regiao'] = e.uf.map(D6.REG_UF)
    e.to_csv(os.path.join(SAI, 'estacoes.csv'), index=False)
    m = pd.DataFrame(linhas).round(4)
    m.to_csv(os.path.join(SAI, 'mensal_1961_2026.csv.gz'), index=False, compression='gzip')
    m[m.ano >= 2024].to_csv(os.path.join(SAI, 'mensal.csv'), index=False)
    print(f'   convencionais: {len(e)} estações; {len(m)} meses; 2025–2026: {(m.ano >= 2025).sum()}')
    print(m[m.ano == 2026].count().to_dict())


if __name__ == '__main__':
    main()
