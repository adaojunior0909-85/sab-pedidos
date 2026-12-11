# QC D39 §2b.2 parcial, passo 3: critério 2 (duplicatas entre fontes).
# Todos os pares de estações de FONTES DIFERENTES a ≤ 1 km (haversine). Para cada par, nos dias em que as duas têm
# precipitação (defasagem 0): n, r de Pearson, fração de dias com |dif| ≤ 0,05 mm. Decisão (DEFINICOES_PRE_DADOS.md):
#   n < 365 → INCONCLUSIVO; frac ≥ 0,99 → DUPLICATA_IDENTICOS; r ≥ 0,99 → DUPLICATA_R; senão → NAO_DUPLICATA.
# r em defasagem ±1 dia: só informação (não decide).
# Fonte original (regra dada no pedido):
#   INMET (conv. ou aut.) × ANA (conv. ou telemétrica) com operadora INMET na ANA → original = INMET;
#   ANA conv. × ANA telemétrica → cada uma original da sua série; duplicata entre elas: original A_DECIDIR;
#   demais casos de duplicata (INMET conv. × aut.; INMET × ANA de outro operador) → A_DECIDIR (sem regra fixada).
# Grava trab/pares.csv.
#     python3 -I 03_pares.py <pasta dados>
import os
import sys

import numpy as np
import pandas as pd

DADOS = sys.argv[1]
TRAB = os.path.join(DADOS, 'trab')
FONTES = ('INMET_CONV', 'INMET_AUT', 'ANA_CONV', 'ANA_TELE')
NMIN, TOL, FRAC, RMIN, DMAX = 365, 0.05, 0.99, 0.99, 1.0
R = 6371.0


def hav(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2))
    a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def pearson(a, b):
    ok = np.isfinite(a) & np.isfinite(b)
    n = int(ok.sum())
    if n < 3:
        return n, np.nan
    x, y = a[ok].astype(np.float64), b[ok].astype(np.float64)
    sx, sy = x.std(), y.std()
    if sx == 0 or sy == 0:
        return n, np.nan
    return n, float(((x - x.mean()) * (y - y.mean())).mean() / (sx * sy))


def main():
    M = {f: pd.read_csv(os.path.join(TRAB, f'est_{f}.csv'), dtype={'codigo': str}) for f in FONTES}
    S = {f: np.load(os.path.join(TRAB, f'serie_{f}.npy'), mmap_mode='r') for f in FONTES}
    todos = pd.concat([m.assign(k=np.arange(len(m))) for m in M.values()], ignore_index=True)
    todos['ci'] = np.floor(todos.lat / 0.02).astype(int)
    todos['cj'] = np.floor(todos.lon / 0.02).astype(int)
    grupos = {key: g.index.to_numpy() for key, g in todos.groupby(['ci', 'cj'])}
    L = []
    for (ci, cj), idx in grupos.items():
        viz = np.concatenate([grupos.get((ci + di, cj + dj), np.array([], int))
                              for di in (-1, 0, 1) for dj in (-1, 0, 1)])
        for a in idx:
            for b in viz:
                if b <= a or todos.fonte.iat[a] == todos.fonte.iat[b]:
                    continue
                d = float(hav(todos.lat.iat[a], todos.lon.iat[a], todos.lat.iat[b], todos.lon.iat[b]))
                if d <= DMAX:
                    L.append((a, b, d))
    print(f'pares entre fontes a ≤ 1 km: {len(L)}', flush=True)
    ordem = {f: i for i, f in enumerate(FONTES)}
    linhas = []
    for a, b, d in L:
        if ordem[todos.fonte.iat[a]] > ordem[todos.fonte.iat[b]]:
            a, b = b, a
        A, B = todos.loc[a], todos.loc[b]
        sa = np.asarray(S[A.fonte][A.k])
        sb = np.asarray(S[B.fonte][B.k])
        n, r = pearson(sa, sb)
        ok = np.isfinite(sa) & np.isfinite(sb)
        frac = float((np.abs(sa[ok] - sb[ok]) <= TOL + 1e-6).mean()) if n else np.nan
        _, rm1 = pearson(sa[1:], sb[:-1])       # A[t+1] × B[t]  (A um dia depois de B)
        _, rp1 = pearson(sa[:-1], sb[1:])       # A[t] × B[t+1]
        if n < NMIN:
            dec = 'INCONCLUSIVO'
        elif frac >= FRAC:
            dec = 'DUPLICATA_IDENTICOS'
        elif r >= RMIN:
            dec = 'DUPLICATA_R'
        else:
            dec = 'NAO_DUPLICATA'
        tipo = f'{A.fonte}x{B.fonte}'
        op_b = str(B.operadora)
        original, rotulo = '', ''
        if dec.startswith('DUPLICATA'):
            if A.fonte.startswith('INMET') and B.fonte.startswith('ANA') and 'INMET' in op_b.upper():
                original = f'{A.fonte}:{A.codigo}'
            else:
                original = 'A_DECIDIR'
        elif dec == 'NAO_DUPLICATA' and tipo == 'ANA_CONVxANA_TELE':
            rotulo = 'co-localizado, instrumentos diferentes'
        linhas.append({'fonte_a': A.fonte, 'codigo_a': A.codigo, 'fonte_b': B.fonte, 'codigo_b': B.codigo,
                       'operadora_b': op_b, 'dist_km': round(d, 3), 'dias_comuns': n,
                       'r': None if np.isnan(r) else round(r, 4), 'frac_identicos': None if np.isnan(frac) else round(frac, 4),
                       'r_info_A(t+1)xB(t)': None if np.isnan(rm1) else round(rm1, 4),
                       'r_info_A(t)xB(t+1)': None if np.isnan(rp1) else round(rp1, 4),
                       'decisao': dec, 'fonte_original': original, 'observacao': rotulo})
    P = pd.DataFrame(linhas).sort_values(['fonte_a', 'fonte_b', 'codigo_a', 'codigo_b'])
    P.to_csv(os.path.join(TRAB, 'pares.csv'), index=False)
    print(P.groupby(['fonte_a', 'fonte_b', 'decisao']).size().to_string())


if __name__ == '__main__':
    main()
