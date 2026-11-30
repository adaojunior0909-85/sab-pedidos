# D11, emenda 2: sensibilidade do limite do fator do subsuperficial (só relato). Lê pesquisa/resultados_d11s/anos/ e a
# vazão do CAMELS-BR (1981–2018, as 512 bacias). Saída: pesquisa/resultados_d11s/RESULTADOS.md.
#     python pesquisa/escoamento/d11s_metricas.py
import glob
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from escoamento_metricas import kge, DADOS  # noqa: E402

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d11s')
NOMES = {'R0': 'R0 atual', 'R2': 'R2 [0,5; 2] (escolhido)', 'R2a': 'R2a [0,25; 4]', 'R2b': 'R2b [0,33; 3]',
         'R2c': 'R2c [0,5; sem teto]', 'R2d': 'R2d [sem piso; 2]'}


def main():
    arqs = sorted(a for a in glob.glob(os.path.join(SAIDA, 'anos', '*.csv.gz')) if 1981 <= int(os.path.basename(a)[:4]) <= 2018)
    if len(arqs) < 38:
        print(f'Só {len(arqs)} de 38 anos prontos.')
        raise SystemExit(1)
    s = pd.concat(pd.read_csv(a, dtype={'id': str}) for a in arqs)
    q = pd.read_csv(os.path.join(DADOS, 'vazao_mensal.csv.gz'), dtype={'id': str})
    d = q.merge(s, on=['id', 'ano', 'mes'])
    for m in NOMES:
        d['T' + m] = d.SUP + d[m]
    mt = pd.DataFrame([{'id': g_id, **{f'{k}_{m}': v for m in NOMES for k, v in
                                       zip(('kge', 'vies', 'r'), kge(g['T' + m].values, g.q_obs_mm.values))}}
                       for g_id, g in d.dropna(subset=['T' + m for m in NOMES]).groupby('id')])
    k2, v2 = mt.kge_R2.median(), mt.vies_R2.abs().median()
    L = ['# D11, emenda 2: sensibilidade do limite do fator (só relato)', '',
         'Escoamento total (superficial E3 + subsuperficial com cada limite) × vazão de 512 bacias, 1981–2018.', '',
         '| Variante | KGE mediano | Δ KGE × R2 | |viés| mediano (%) | Δ |viés| × R2 | Subsuperficial total ÷ R2 |',
         '|---|---|---|---|---|---|']
    alerta = []
    for m, nome in NOMES.items():
        k, v = mt[f'kge_{m}'].median(), mt[f'vies_{m}'].abs().median()
        L.append(f'| {nome} | {k:.2f} | {k - k2:+.2f} | {v:.0f} | {v - v2:+.0f} | {d[m].sum() / d.R2.sum():.2f} |')
        if m not in ('R0', 'R2') and k > k2 + 0.05:
            alerta.append(nome)
    estavel = all(abs(mt[f'kge_{m}'].median() - k2) <= 0.03 and abs(mt[f'vies_{m}'].abs().median() - v2) <= 5
                  for m in ('R2a', 'R2b', 'R2c', 'R2d'))
    L += ['', ('**O limite não distorce o resultado**: todas as variantes ficam a ±0,03 do KGE e ±5 pontos do |viés| do R2.'
               if estavel else '**O resultado depende do limite** (alguma variante fora de ±0,03 no KGE ou ±5 no |viés|).'),
          '' if not alerta else f'⚠️ Melhor que o R2 em mais de 0,05 no KGE: {", ".join(alerta)}. O caso vai ao responsável.']
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sys.exit(main())
