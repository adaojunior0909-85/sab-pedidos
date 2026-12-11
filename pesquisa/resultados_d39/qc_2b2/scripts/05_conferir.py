# QC D39 §2b.2 parcial, passo 5 (verification-before-completion): refaz as contagens principais por OUTRO caminho,
# lendo de novo os arquivos brutos (sem os .npy do passo 1) e com outro método de busca dos pares.
#   a) estações por fonte, direto dos arquivos;
#   b) pares a ≤ 1 km: matriz de distâncias completa entre cada par de fontes (sem a grade de 0,02°);
#   c) INMET_CONV × ANA_CONV: n, r, fração idênticos e decisão via pandas (merge por data), lendo o CSV do BDMEP com
#      pandas e o .npz da ANA; compara com PAREAMENTOS.csv;
#   d) tamanho mínimo provisório (anos_80) via groupby de pandas, para INMET_CONV e ANA_TELE;
#   e) REPROVADOS_PARCIAL.csv: refaz a lista a partir de PAREAMENTOS.csv.
#     python3 -I 05_conferir.py <pasta dados> <pasta saida> <pasta repo>
import glob
import json
import os
import sys
from datetime import date

import numpy as np
import pandas as pd

DADOS, SAIDA, REPO = sys.argv[1:4]
DIA0 = date(1961, 1, 1).toordinal()
OK = []


def conf(nome, a, b):
    ok = a == b
    OK.append(ok)
    print(f'{"OK " if ok else "DIFERENTE"} {nome}: {a} | {b}', flush=True)


def ler_bdmep(arq):
    with open(arq, encoding='latin1') as f:
        linhas = f.read().splitlines()
    meta = {l.split(':', 1)[0].strip(): l.split(':', 1)[1].strip() for l in linhas[:9] if ':' in l}
    k = next(i for i, l in enumerate(linhas) if l.startswith('Data Medicao'))
    d = pd.read_csv(arq, sep=';', skiprows=k, header=0, encoding='latin1', na_values=['null', ''], low_memory=False)
    c = [x for x in d.columns if str(x).startswith('PRECIPITACAO')]
    s = pd.Series(pd.to_numeric(d[c[0]], errors='coerce').to_numpy() if c else np.nan,
                  index=pd.to_datetime(d['Data Medicao'], errors='coerce')).dropna()
    return meta, s[s.index.notna()]


def ler_npz(cod):
    z = np.load(os.path.join(DADOS, 'd17', 'postos', f'{cod}.npz'))
    v = z['val']
    idx = pd.to_datetime([date.fromordinal(DIA0 + i) for i in np.flatnonzero(v >= 0)])
    return pd.Series(v[v >= 0] / 10.0, index=idx)


def hav(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2))
    a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def anos80(s):
    if len(s) == 0:
        return 0
    cont = s.groupby(s.index.year).size()
    dias = pd.Series([366 if pd.Timestamp(f'{a}-12-31').dayofyear == 366 else 365 for a in cont.index], cont.index)
    return int((cont >= np.ceil(0.8 * dias)).sum())


def main():
    C = json.load(open(os.path.join(SAIDA, 'contagens.json')))['por_fonte']
    P = pd.read_csv(os.path.join(SAIDA, 'PAREAMENTOS.csv'), dtype={'codigo_a': str, 'codigo_b': str})
    REP = pd.read_csv(os.path.join(SAIDA, 'REPROVADOS_PARCIAL.csv'), dtype={'codigo': str})

    # a) contagens de estações
    bd = sorted(glob.glob(os.path.join(DADOS, 'bdmep', '*.csv')))
    conv = {}
    for arq in bd:
        meta, s = ler_bdmep(arq)
        conv[meta['Codigo Estacao']] = (float(meta['Latitude']), float(meta['Longitude']), s)
    conf('INMET_CONV arquivos', len(bd), C['INMET_CONV']['no_cadastro_ou_arquivo'])
    conf('INMET_CONV com ≥1 dia', sum(len(v[2]) > 0 for v in conv.values()), C['INMET_CONV']['com_1_dia_ou_mais'])
    aut = set()
    for arq in glob.glob(os.path.join(DADOS, 'd37_m1', 'estacoes', '*.csv.gz')):
        d = pd.read_csv(arq, usecols=['codigo', 'chuva'], dtype={'codigo': str})
        aut |= set(d.codigo[d.chuva.notna()])
    conf('INMET_AUT com ≥1 dia (cache M1)', len(aut), C['INMET_AUT']['com_1_dia_ou_mais'])
    npz = glob.glob(os.path.join(DADOS, 'd17', 'postos', '*.npz'))
    conf('ANA_CONV arquivos .npz', len(npz), C['ANA_CONV']['no_cadastro_ou_arquivo'])
    js = glob.glob(os.path.join(DADOS, 'v19r', 'ana_t', '*.json'))
    tele = {os.path.basename(f)[:-5]: json.load(open(f)) for f in js}
    conf('ANA_TELE arquivos .json', len(js), C['ANA_TELE']['no_cadastro_ou_arquivo'])
    conf('ANA_TELE com ≥1 dia', sum(len(v) > 0 for v in tele.values()), C['ANA_TELE']['com_1_dia_ou_mais'])

    # b) pares a ≤ 1 km por matriz completa
    cad_a = pd.read_csv(os.path.join(REPO, 'pesquisa/dados/d24/estacoes.csv'), dtype={'codigo': str})
    inv = pd.read_csv(os.path.join(REPO, 'pesquisa/dados/d17/inventario.csv'), dtype={'codigo': str}).drop_duplicates('codigo')
    inv = inv[inv.codigo.isin({os.path.basename(f)[:-4] for f in npz})]
    lt = pd.read_csv(os.path.join(DADOS, 'v19r', 'ana_lista.csv'), dtype={'codigo': str}).drop_duplicates('codigo')
    lt = lt[lt.codigo.isin(tele)]
    G = {'INMET_CONV': pd.DataFrame([(k, v[0], v[1]) for k, v in conv.items()], columns=['codigo', 'lat', 'lon']),
         'INMET_AUT': cad_a[['codigo', 'lat', 'lon']], 'ANA_CONV': inv[['codigo', 'lat', 'lon']],
         'ANA_TELE': lt[['codigo', 'lat', 'lon']]}
    F = list(G)
    tot = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = G[F[i]], G[F[j]]
            n = 0
            for k in range(0, len(a), 500):
                aa = a.iloc[k:k + 500]
                D = hav(aa.lat.to_numpy()[:, None], aa.lon.to_numpy()[:, None], b.lat.to_numpy()[None], b.lon.to_numpy()[None])
                n += int((D <= 1.0).sum())
            m = int(((P.fonte_a == F[i]) & (P.fonte_b == F[j])).sum())
            conf(f'pares ≤1 km {F[i]} x {F[j]}', n, m)
            tot += n
    conf('pares ≤1 km total', tot, len(P))

    # c) INMET_CONV × ANA_CONV por pandas
    q = P[(P.fonte_a == 'INMET_CONV') & (P.fonte_b == 'ANA_CONV')]
    dif_dec, dif_num = 0, 0
    for r in q.itertuples():
        x = pd.concat([conv[r.codigo_a][2].rename('a'), ler_npz(r.codigo_b).rename('b')], axis=1, join='inner').dropna()
        n = len(x)
        rr = x.a.corr(x.b) if n >= 3 else np.nan
        fr = ((x.a - x.b).abs() <= 0.05 + 1e-6).mean() if n else np.nan
        dec = 'INCONCLUSIVO' if n < 365 else 'DUPLICATA_IDENTICOS' if fr >= 0.99 else 'DUPLICATA_R' if rr >= 0.99 \
            else 'NAO_DUPLICATA'
        dif_dec += dec != r.decisao
        dif_num += (n != r.dias_comuns) or (n >= 3 and not np.isnan(rr) and abs(rr - r.r) > 1e-3)
    conf('INMET_CONV x ANA_CONV: decisões diferentes (pandas × numpy)', dif_dec, 0)
    conf('INMET_CONV x ANA_CONV: n ou r diferentes', dif_num, 0)
    dups = q[q.decisao.str.startswith('DUPLICATA')]
    conf('INMET_CONV x ANA_CONV duplicatas', len(dups), 128)

    # d) anos_80 por groupby
    a80c = sum(anos80(v[2]) >= 1 for v in conv.values())
    conf('INMET_CONV com ≥1 ano ≥80% (todas; nenhuma reprovada)', a80c, C['INMET_CONV']['ficam_tamanho_ok'])
    a80t = sum(anos80(pd.Series(list(d.values()), index=pd.to_datetime(list(d)))) >= 1 for d in tele.values())
    conf('ANA_TELE com ≥1 ano ≥80% (nenhuma reprovada)', a80t, C['ANA_TELE']['ficam_tamanho_ok'])

    # e) reprovados refeitos de PAREAMENTOS
    cop = set(P.loc[P.decisao.str.startswith('DUPLICATA') & P.fonte_original.str.startswith('INMET', na=False),
                    'fonte_b'] + ':' + P.loc[P.decisao.str.startswith('DUPLICATA') &
                                             P.fonte_original.str.startswith('INMET', na=False), 'codigo_b'])
    rd = set(REP.loc[REP.motivo.str.startswith('DUPLICATA'), 'fonte'] + ':' + REP.loc[REP.motivo.str.startswith('DUPLICATA'), 'codigo'])
    conf('reprovadas por duplicata (conjunto)', sorted(cop) == sorted(rd), True)
    conf('reprovadas por duplicata (número)', len(cop), C['ANA_CONV']['duplicata_reprovadas'])
    print('TUDO CONFERE' if all(OK) else 'HÁ DIFERENÇAS')


if __name__ == '__main__':
    main()
