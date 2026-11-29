# D6-H, etapa 1 (pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md, seção D6-H): valores mensais das estações automáticas do
# INMET em 2010–2024, a partir dos ZIPs anuais do portal que o responsável pôs no Drive dele (pasta SAB_INMET, link
# compartilhado). Baixa um ano por vez, tira os valores mensais com as MESMAS regras do D6 (inclusive a emenda 1) e
# apaga os brutos. Saída: resultados_decisiva/d6h/mensal_<ano>.csv, estacoes.csv e INMET_ZIPS.txt (SHA-256).
#     python pesquisa/decisiva_d6h_dados.py <pasta temporária>
import calendar
import glob
import hashlib
import os
import shutil
import subprocess
import sys
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d6 as D6  # noqa: E402

SAI = os.path.join(D6.SAIDA, 'd6h')
IDS = {2010: '1vaaKxdj6I3Ce_dFvupi3o1uB3lK25viJ', 2011: '1ifiqhZCbbTmJIJDourJpazb0YJNJpzjf',
       2012: '1Qpel92fgotFaYmMF1BNVxX_LgWCbKgn4', 2013: '1Y2JNBU1J6oiNfRfQY8l28Je8i1HLnfag',
       2014: '11Fn50CXwV-IG_VPXCPbGWUZzlD-FuGQZ', 2015: '1Uoda79wG5LBlerGW107AthhFT2rI15-h',
       2016: '1onXl1vsA7JaTNw0HF2blRxPq_5QuMI42', 2017: '1iiN5CMuFlzQGjr1bUmrdEtc-LfrlTf5L',
       2018: '1rvouEtDP5xyX0G77zAKRRcDZ-6r6QX-o', 2019: '13e5NofhUPGjuIHP_2fL7zWZ5zV2md2pf',
       2020: '1X8i_RbggNL5KtiyclDOcW9a0IRt8rzt3', 2021: '1d_jsnGKUuTjeEeGKQgiSC2AWjskOjH_U',
       2022: '1gzu8I8tStxMt84AgaFsB0w73UxGXhaMn', 2023: '1UeU81c3Alk6mqV1JcDZKFkmTN_KChL3v',
       2024: '19vAtqmTtBq1fh6kVKk3h-DoZCIwnu1l7'}


def ano(a, tmp):
    arq = os.path.join(SAI, f'mensal_{a}.csv')
    if os.path.exists(arq):
        return {}
    z = os.path.join(tmp, f'{a}.zip')
    subprocess.run(['curl', '-sL', '--retry', '4', '--max-time', '900', '-o', z,
                    f'https://drive.usercontent.google.com/download?id={IDS[a]}&export=download&confirm=t'], check=True)
    sha = hashlib.sha256(open(z, 'rb').read()).hexdigest()
    pasta = os.path.join(tmp, str(a))
    with zipfile.ZipFile(z) as f:
        f.extractall(pasta)
    meta, linhas = {}, []
    for c in sorted(glob.glob(os.path.join(pasta, '**', '*.CSV'), recursive=True)):
        try:
            est, d = D6.ler_estacao(c)
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {os.path.basename(c)}: {str(e)[:80]}', flush=True)
            continue
        if est['uf'] not in D6.REG_UF or not est['codigo']:
            continue
        meta[est['codigo']] = est
        dia = D6.diario(d)
        dia['eto'] = D6.eto_fao56(dia.tmax, dia.tmin, dia.ur, dia.u2, dia.rs, est['lat'], est['alt'], dia.index.dayofyear)
        dia = dia[dia.index.year == a]
        for (aa, m), x in dia.groupby([dia.index.year, dia.index.month]):
            nd = calendar.monthrange(aa, m)[1]
            r = {'codigo': est['codigo'], 'ano': aa, 'mes': m}
            for v in ('tmax', 'tmin', 'ur', 'vpd', 'rs', 'u2', 'eto'):
                r[v] = x[v].mean() if x[v].count() >= 25 else np.nan
            r['chuva'] = x.chuva.sum() if x.chuva.count() == nd else np.nan
            linhas.append(r)
    pd.DataFrame(linhas).round(4).to_csv(arq, index=False)
    shutil.rmtree(pasta)
    os.remove(z)
    with open(os.path.join(SAI, 'INMET_ZIPS.txt'), 'a', encoding='utf-8') as f:
        f.write(f'{sha}  {a}.zip\n')
    print(f'   {a}: {len(meta)} estações, {len(linhas)} meses', flush=True)
    return meta


def main():
    tmp = sys.argv[1]
    os.makedirs(SAI, exist_ok=True)
    os.makedirs(tmp, exist_ok=True)
    arq_e = os.path.join(SAI, 'estacoes.csv')
    todas = pd.read_csv(arq_e).set_index('codigo').to_dict('index') if os.path.exists(arq_e) else {}
    for a in sorted(IDS):
        for k, v in ano(a, tmp).items():
            todas.setdefault(k, v)
        e = pd.DataFrame([{'codigo': k, **{c: v[c] for c in ('nome', 'uf', 'lat', 'lon', 'alt')}} for k, v in todas.items()])
        e['regiao'] = e.uf.map(D6.REG_UF)
        e.to_csv(arq_e, index=False)


if __name__ == '__main__':
    main()
