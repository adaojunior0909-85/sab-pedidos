# QC D39 §2b.2 parcial, passo 1: lê as 4 fontes de precipitação diária e grava, por fonte:
#   trab/est_<fonte>.csv  (fonte, codigo, nome, uf, lat, lon, operadora, dias_com_dado, primeiro, ultimo,
#                          anos_80 = nº de anos civis com dias com dado >= 80% do ano civil)
#   trab/serie_<fonte>.npy (float32 [n_estacoes, NDIAS], NaN = sem dado; dia 0 = 1961-01-01), na ordem do CSV
# Sem nenhum controle de qualidade (o QC do §2b.2 ainda não tem limites).
#     python3 -I 01_ler_fontes.py <pasta dados> <pasta repo>
import glob
import json
import math
import os
import sys
from datetime import date

import numpy as np
import pandas as pd

DADOS, REPO = sys.argv[1], sys.argv[2]
TRAB = os.path.join(DADOS, 'trab')
DIA0 = date(1961, 1, 1).toordinal()
NDIAS = date(2026, 12, 31).toordinal() - DIA0 + 1
ANOS = np.array([date.fromordinal(DIA0 + i).year for i in range(NDIAS)], np.int16)
DIAS_ANO = {a: (366 if (a % 4 == 0 and (a % 100 != 0 or a % 400 == 0)) else 365) for a in range(1961, 2027)}
MIN_ANO = {a: math.ceil(0.8 * n) for a, n in DIAS_ANO.items()}      # 292 ou 293


def resumo(s):
    ok = np.isfinite(s)
    n = int(ok.sum())
    if n == 0:
        return n, '', '', 0
    cont = np.bincount(ANOS[ok] - 1961, minlength=66)
    anos80 = int(sum(cont[a - 1961] >= MIN_ANO[a] for a in range(1961, 2027)))
    idx = np.flatnonzero(ok)
    return n, date.fromordinal(DIA0 + int(idx[0])).isoformat(), date.fromordinal(DIA0 + int(idx[-1])).isoformat(), anos80


def gravar(nome, linhas, series):
    m = pd.DataFrame(linhas)
    r = [resumo(s) for s in series]
    m['dias_com_dado'] = [x[0] for x in r]
    m['primeiro'] = [x[1] for x in r]
    m['ultimo'] = [x[2] for x in r]
    m['anos_80'] = [x[3] for x in r]
    m.to_csv(os.path.join(TRAB, f'est_{nome}.csv'), index=False)
    np.save(os.path.join(TRAB, f'serie_{nome}.npy'), np.array(series, np.float32).reshape(len(series), NDIAS))
    print(f'{nome}: {len(m)} estações; {(m.dias_com_dado > 0).sum()} com ≥ 1 dia; {(m.anos_80 >= 1).sum()} com anos_80 ≥ 1',
          flush=True)


def inmet_conv():
    L, S = [], []
    for arq in sorted(glob.glob(os.path.join(DADOS, 'bdmep', '*.csv'))):
        with open(arq, encoding='latin1') as f:
            linhas = f.read().splitlines()
        meta = {}
        k = None
        for i, l in enumerate(linhas):
            if l.startswith('Data Medicao'):
                k = i
                break
            if ':' in l:
                meta[l.split(':', 1)[0].strip()] = l.split(':', 1)[1].strip()
        cab = linhas[k].split(';')
        jp = next((j for j, c in enumerate(cab) if c.startswith('PRECIPITACAO')), None)
        s = np.full(NDIAS, np.nan, np.float32)
        if jp is not None:
            for l in linhas[k + 1:]:
                c = l.split(';')
                if len(c) <= jp or c[jp] in ('', 'null'):
                    continue
                try:
                    i = date.fromisoformat(c[0]).toordinal() - DIA0
                    v = float(c[jp].replace(',', '.'))
                except ValueError:
                    continue
                if 0 <= i < NDIAS:
                    s[i] = v
        L.append({'fonte': 'INMET_CONV', 'codigo': meta.get('Codigo Estacao', ''), 'nome': meta.get('Nome', ''),
                  'uf': '', 'lat': float(meta['Latitude'].replace(',', '.')),
                  'lon': float(meta['Longitude'].replace(',', '.')), 'operadora': 'INMET',
                  'arquivo': os.path.basename(arq)})
        S.append(s)
    cad = pd.read_csv(os.path.join(REPO, 'pesquisa/resultados_decisiva/d6c/estacoes.csv'), dtype={'codigo': str})
    uf = dict(zip(cad.codigo, cad.uf))
    for x in L:
        x['uf'] = uf.get(x['codigo'], '')
    gravar('INMET_CONV', L, S)


def inmet_aut():
    cad = pd.read_csv(os.path.join(REPO, 'pesquisa/dados/d24/estacoes.csv'), dtype={'codigo': str})
    pos = {c: i for i, c in enumerate(cad.codigo)}
    S = np.full((len(cad), NDIAS), np.nan, np.float32)
    sem_cad = set()
    for arq in sorted(glob.glob(os.path.join(DADOS, 'd37_m1', 'estacoes', '*.csv.gz'))):
        d = pd.read_csv(arq, usecols=['codigo', 'data', 'chuva'], dtype={'codigo': str})
        d = d[d.chuva.notna()]
        i = (pd.to_datetime(d.data).map(pd.Timestamp.toordinal) - DIA0).to_numpy()
        j = d.codigo.map(pos)
        sem_cad |= set(d.codigo[j.isna()])
        ok = j.notna().to_numpy()
        S[j[ok].astype(int).to_numpy(), i[ok]] = d.chuva.to_numpy()[ok]
    if sem_cad:
        print(f'   automáticas no cache sem linha no cadastro d24: {sorted(sem_cad)}')
    L = [{'fonte': 'INMET_AUT', 'codigo': r.codigo, 'nome': r.nome if isinstance(r.nome, str) else '', 'uf': r.uf,
          'lat': r.lat, 'lon': r.lon, 'operadora': 'INMET', 'arquivo': 'd37_m1/estacoes'} for r in cad.itertuples()]
    gravar('INMET_AUT', L, list(S))


def ana_conv():
    inv = pd.read_csv(os.path.join(REPO, 'pesquisa/dados/d17/inventario.csv'), dtype={'codigo': str})
    inv = inv.drop_duplicates('codigo').set_index('codigo')
    L, S = [], []
    for arq in sorted(glob.glob(os.path.join(DADOS, 'd17', 'postos', '*.npz'))):
        cod = os.path.basename(arq)[:-4]
        z = np.load(arq)
        v = z['val']
        s = np.full(NDIAS, np.nan, np.float32)
        n = min(len(v), NDIAS)
        ok = v[:n] >= 0
        s[:n][ok] = v[:n][ok] / 10.0
        r = inv.loc[cod] if cod in inv.index else None
        L.append({'fonte': 'ANA_CONV', 'codigo': cod, 'nome': '', 'uf': '' if r is None else r.uf,
                  'lat': np.nan if r is None else r.lat, 'lon': np.nan if r is None else r.lon,
                  'operadora': '' if r is None else r.operadora, 'arquivo': f'd17/postos/{cod}.npz'})
        S.append(s)
    gravar('ANA_CONV', L, S)


def ana_tele():
    lst = pd.read_csv(os.path.join(DADOS, 'v19r', 'ana_lista.csv'), dtype={'codigo': str}).drop_duplicates('codigo')
    lst = lst.set_index('codigo')
    L, S = [], []
    for arq in sorted(glob.glob(os.path.join(DADOS, 'v19r', 'ana_t', '*.json'))):
        cod = os.path.basename(arq)[:-5]
        d = json.load(open(arq))
        s = np.full(NDIAS, np.nan, np.float32)
        for k, v in d.items():
            i = date.fromisoformat(k[:10]).toordinal() - DIA0
            if 0 <= i < NDIAS and v is not None:
                s[i] = float(v)
        r = lst.loc[cod] if cod in lst.index else None
        L.append({'fonte': 'ANA_TELE', 'codigo': cod, 'nome': '' if r is None else r.nome,
                  'uf': '' if r is None else r.uf, 'lat': np.nan if r is None else r.lat,
                  'lon': np.nan if r is None else r.lon, 'operadora': '' if r is None else r.operadora,
                  'arquivo': f'v19r/ana_t/{cod}.json'})
        S.append(s)
    gravar('ANA_TELE', L, S)


if __name__ == '__main__':
    os.makedirs(TRAB, exist_ok=True)
    for f in (inmet_conv, inmet_aut, ana_conv, ana_tele):
        f()
