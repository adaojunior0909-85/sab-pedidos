# D7 (pesquisa/PROTOCOLO_D7_V19_FATORES_MENSAIS.md): V1.9, chuva de 2026 corrigida mês a mês pelos pluviômetros, com
# validação cruzada em 2 dobras. Só leitura; usa os dados do D5 (pesquisa/resultados_decisiva/d5/). Sem Earth Engine.
#     python pesquisa/decisiva_d7.py
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d5 as D5  # noqa: E402

REGIOES = D5.REGIOES
REV = {m: {r: (1.0 if r in ('Norte', 'Sudeste') else D5.RAZAO[m][r]) for r in REGIOES} for m in D5.RAZAO}  # V1.8 revista


def pares(p):
    """Linhas posto × mês com 2025 e 2026 completos, no posto e na grade (mesmo critério do D5)."""
    t = D5.deltas(p)                                  # postos aceitos no D5 (≥ 3 meses, ≥ 30 mm em cada ano)
    a = p[(p.ano == 2025) & p.codigo.isin(t.index)][['codigo', 'mes', 'regiao', 'chuva', 'sab']]
    b = p[(p.ano == 2026) & p.codigo.isin(t.index)][['codigo', 'mes', 'chuva', 'sab']]
    x = a.merge(b, on=['codigo', 'mes'], suffixes=('25', '26'))
    x = x[x.chuva25 > 0]
    x['alvo'] = x.chuva26 * x.sab25 / x.chuva25
    return x


def fatores(x):
    f = {}
    for (r, m), g in x.groupby(['regiao', 'mes']):
        if g.codigo.nunique() >= 15 and g.sab26.sum() > 0:
            f[(r, m)] = float(np.clip(g.alvo.sum() / g.sab26.sum(), 0.5, 2.0))
    return f


def produto(p, nome, f=None):
    q = p.copy()
    m26 = q.ano == 2026
    if nome == 'V1.8 revista':
        q.loc[m26, 'sab'] = q.loc[m26, 'sab'] * [REV[m][r] for m, r in zip(q.loc[m26, 'mes'], q.loc[m26, 'regiao'])]
    elif nome == 'V1.9':
        q.loc[m26, 'sab'] = q.loc[m26, 'sab'] * [f.get((r, m), REV[m][r])
                                                 for m, r in zip(q.loc[m26, 'mes'], q.loc[m26, 'regiao'])]
    return q


def erro_mensal(q):
    e = []
    for (r, m), g in q.groupby(['regiao', 'mes']):
        a5, a6 = g[g.ano == 2025], g[g.ano == 2026]
        comuns = set(a5.codigo) & set(a6.codigo)
        if len(comuns) < 10:
            continue
        a5, a6 = a5[a5.codigo.isin(comuns)], a6[a6.codigo.isin(comuns)]
        e.append(abs(100 * (a6.sab.sum() / a6.chuva.sum() - a5.sab.sum() / a5.chuva.sum())))
    return float(np.mean(e)) if e else np.nan


def main():
    p, inv = D5.montar()
    reg_de = inv.set_index('codigo')[['regiao']]
    x = pares(p)
    cods = sorted(x.codigo.unique())
    rng = np.random.default_rng(2026)
    sel = rng.permutation(len(cods))
    metade = {'A': set(cods[i] for i in sel[: len(cods) // 2]), 'B': set(cods[i] for i in sel[len(cods) // 2:])}
    L = ['# D7. V1.9: chuva de 2026 corrigida mês a mês pelos pluviômetros (validação cruzada, 2 dobras)', '',
         'Protocolo `pesquisa/PROTOCOLO_D7_V19_FATORES_MENSAIS.md`. Δ = mediana de δ dos postos (como o D5, p.p.); erro '
         'mensal = média do |razão das somas 2026 − 2025| nos meses × regiões com ≥ 10 postos. **Aprovada** se, nas duas '
         'dobras, |Δ_V1.9| Brasil ≤ |Δ_V1.8rev| + 1 e ≤ 5; ≥ 4 regiões com |Δ| ≤ 5; erro mensal ≥ 25% menor que o da V1.8 '
         'revista.', '']
    passa = []
    for cal, conf in (('A', 'B'), ('B', 'A')):
        f = fatores(x[x.codigo.isin(metade[cal])])
        pc = p[p.codigo.isin(metade[conf])]
        res = {}
        for nome in ('V1.7', 'V1.8 revista', 'V1.9'):
            q = produto(pc, nome, f)
            t = D5.deltas(q, razao=lambda m, r: 1.0)          # q já traz o produto em 'sab'
            a = D5.avaliar(t, reg_de).set_index('regiao')
            res[nome] = (a.d_v17, erro_mensal(q[q.codigo.isin(t.index)]))
        d19, d18 = res['V1.9'][0], res['V1.8 revista'][0]
        c1 = abs(d19['Brasil']) <= abs(d18['Brasil']) + 1 and abs(d19['Brasil']) <= 5
        c2 = sum(abs(d19[r]) <= 5 for r in REGIOES) >= 4
        c3 = res['V1.9'][1] <= 0.75 * res['V1.8 revista'][1]
        passa.append(c1 and c2 and c3)
        L += [f'## Dobra: calibra em {cal}, confere em {conf} ({len(metade[conf])} postos)', '',
              '| Produto | ' + ' | '.join(REGIOES + ['Brasil']) + ' | Erro mensal (p.p.) |', '|---|' + '---|' * 7]
        for nome, (d, e) in res.items():
            L.append(f'| {nome} | ' + ' | '.join(f'{d[r]:+.1f}' for r in REGIOES + ['Brasil']) + f' | {e:.1f} |')
        L += ['', f'Condições: Brasil {"✅" if c1 else "❌"}; regiões {"✅" if c2 else "❌"}; erro mensal '
              f'{"✅" if c3 else "❌"} ({res["V1.8 revista"][1]:.1f} → {res["V1.9"][1]:.1f}).', '']
    ok = all(passa)
    L += [f'**Resultado: V1.9 {"APROVADA" if ok else "REPROVADA"}** (vai ao responsável; nada é gravado).', '']
    f = fatores(x)
    L += ['## Fatores com todos os postos (relato)', '', '| Região | ' + ' | '.join(str(m) for m in range(1, 13)) + ' |',
          '|---|' + '---|' * 12]
    for r in REGIOES:
        L.append(f'| {r} | ' + ' | '.join(f'{f[(r, m)]:.2f}' if (r, m) in f else '-' for m in range(1, 13)) + ' |')
    pd.DataFrame([{'regiao': r, 'mes': m, 'fator': v} for (r, m), v in f.items()]).to_csv(
        os.path.join(D5.SAIDA, 'D7_fatores_v19.csv'), index=False)
    with open(os.path.join(D5.SAIDA, 'RESULTADOS_D7.md'), 'w', encoding='utf-8') as fo:
        fo.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
