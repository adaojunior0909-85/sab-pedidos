# D6, validação cruzada (pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md, "viés em 2026"): para cada variável × região marcada
# com viés, metade das estações (sorteio fixo, semente 2026) calibra um ajuste de 2026 e a outra metade confere.
# Ajuste: aditivo (+ c) nas temperaturas, UR e VPD; multiplicativo (× f) nas demais. c (ou f) = mediana, nas estações de
# calibração, do valor que zera o δ de cada estação. Aprovado se o |Δ| na metade que confere cair para ≤ tolerância.
# A chuva segue a regra do D5 (V1.8), não entra aqui. Só leitura; nada é gravado.
#     python pesquisa/decisiva_d6_vc.py
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d1 as D  # noqa: E402
import decisiva_d6 as D6  # noqa: E402


def zera(p, var):
    """Por estação: o ajuste de 2026 que zera o seu δ."""
    _, adit, _ = D6.VARS[var]
    x = p.dropna(subset=[var, f'g_{var}'])
    a, c = x[x.ano == 2025], x[x.ano == 2026]
    meses = a[['codigo', 'mes']].merge(c[['codigo', 'mes']])
    a, c = a.merge(meses), c.merge(meses)
    n = meses.groupby('codigo').size()
    if adit:
        z = (a[f'g_{var}'] - a[var]).groupby(a.codigo).mean() - (c[f'g_{var}'] - c[var]).groupby(c.codigo).mean()
    else:
        sa, sc = a.groupby('codigo')[[var, f'g_{var}']].sum(), c.groupby('codigo')[[var, f'g_{var}']].sum()
        z = (sa[f'g_{var}'] / sa[var]) / (sc[f'g_{var}'] / sc[var])
    return z[n.reindex(z.index) >= 3].dropna()


def main():
    p, est = D6.montar()
    dec = pd.read_csv(os.path.join(D6.SAIDA, 'D6_decisao.csv'))
    alvo = dec[dec.decisao.str.startswith('viés') & (dec.variavel != 'chuva') & (dec.regiao != 'Brasil')]
    reg = est.set_index('codigo').regiao
    rng = np.random.default_rng(2026)
    L = ['# D6, validação cruzada dos ajustes indicados (2026; só leitura)', '',
         'Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Metade das estações (sorteio fixo) calibra; a outra metade '
         'confere. **Aprovado** se o |Δ| na metade que confere cair para ≤ tolerância. A chuva segue a regra do D5.', '',
         '| Variável | Região | Estações (calibra / confere) | Ajuste | Δ antes (confere) | Δ depois (confere) | Tolerância | Resultado |',
         '|---|---|---|---|---|---|---|---|']
    for r in alvo.itertuples():
        var, rg = r.variavel, r.regiao
        _, adit, tol = D6.VARS[var]
        cods = sorted(c for c in reg.index if reg[c] == rg)
        z = zera(p[p.codigo.isin(cods)], var)
        cods = sorted(z.index)
        sel = rng.permutation(len(cods))
        cal, conf = [cods[i] for i in sel[: len(cods) // 2]], [cods[i] for i in sel[len(cods) // 2:]]
        aj = float(z.loc[cal].median())
        q = p[p.codigo.isin(conf)].copy()
        antes = D6.deltas(q, var).delta
        m = q.ano == 2026
        q.loc[m, f'g_{var}'] = q.loc[m, f'g_{var}'] + aj if adit else q.loc[m, f'g_{var}'] * aj
        depois = D6.deltas(q, var).delta
        ic = D.bootstrap(depois)
        ok = abs(depois.median()) <= tol
        L.append(f'| {D6.NOME[var]} | {rg} | {len(cal)} / {len(conf)} | {"+" if adit else "×"} {aj:.3f} | '
                 f'{antes.median():+.2f} | {depois.median():+.2f} [{ic[0]:+.2f}; {ic[1]:+.2f}] | {tol} | '
                 f'**{"aprovado" if ok else "reprovado"}** |')
    L += ['', 'O ajuste aprovado vai ao responsável como proposta (correção de 2026 na gravação, nova versão do motor, '
          'com prévia de simulação); nada é gravado sem autorização.']
    with open(os.path.join(D6.SAIDA, 'RESULTADOS_D6_VC.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
