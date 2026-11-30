# Teste HISTÓRICO (1961–1979) das correções do escoamento já escolhidas (D9: E3; D11: R2), contra a vazão de 1961–1979
# (CAMELS-BR em m³/s convertida para mm; pesquisa/dados/camels_d12/vazao_mensal_1961_1979.csv.gz), nas bacias de
# avaliação (as 512 do D9). Regra fixada antes (PLANO_SAB_V2.md, "toda a parte histórica"): o método escolhido não pode
# ficar mais de 0,02 abaixo do atual na mediana do KGE, nem mais de 5 pontos acima na mediana do |viés|, no Brasil e em
# cada região com >= 5 bacias; se ficar, o caso vai ao responsável. Saída: pesquisa/resultados_historico_escoamento/.
#     python pesquisa/escoamento/hist_escoamento.py
import glob
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from escoamento_metricas import kge  # noqa: E402

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_historico_escoamento')
VAZAO = os.path.join(RAIZ, 'pesquisa', 'dados', 'camels_d12', 'vazao_mensal_1961_1979.csv.gz')
BACIAS = os.path.join(RAIZ, 'pesquisa', 'dados', 'camels', 'bacias.csv')


def ler(pasta, a0=1961, a1=1979):
    arqs = [a for a in glob.glob(os.path.join(RAIZ, 'pesquisa', pasta, 'anos', '*.csv.gz'))
            if a0 <= int(os.path.basename(a)[:4]) <= a1]
    return pd.concat(pd.read_csv(a, dtype={'id': str}) for a in arqs) if len(arqs) == a1 - a0 + 1 else None


def tabela(d, pares, nomes, reg):
    linhas = []
    for gid, g in d.groupby('id'):
        x = {'id': gid, 'regiao': reg.get(gid)}
        for m, col in pares.items():
            x[f'kge_{m}'], x[f'vies_{m}'], x[f'r_{m}'] = kge(g[col].values, g.q_obs_mm.values)
        linhas.append(x)
    return pd.DataFrame(linhas)


def bloco(mt, atual, escolhido, nomes, titulo):
    L = [f'## {titulo}', '', '| Recorte | Bacias | ' + ' | '.join(f'{nomes[m]}: KGE / viés' for m in nomes) + ' | Regra |',
         '|---|---|' + '---|' * len(nomes) + '---|']
    alerta = []
    for rec, g in [('Brasil', mt)] + list(mt.groupby('regiao')):
        g = g.dropna(subset=[f'kge_{atual}'])
        if len(g) < (1 if rec == 'Brasil' else 5):
            continue
        k0, v0 = g[f'kge_{atual}'].median(), g[f'vies_{atual}'].abs().median()
        k1, v1 = g[f'kge_{escolhido}'].median(), g[f'vies_{escolhido}'].abs().median()
        ok = k1 >= k0 - 0.02 and v1 <= v0 + 5
        if not ok:
            alerta.append(rec)
        L.append(f'| {rec} | {len(g)} | ' + ' | '.join(f'{g[f"kge_{m}"].median():.2f} / {g[f"vies_{m}"].median():+.0f}%'
                                                   for m in nomes) + f' | {"✅" if ok else "⚠️"} |')
    L += ['', ('**O método escolhido vale também em 1961–1979** (não piora o atual em nenhum recorte).' if not alerta else
               f'⚠️ **Piora em 1961–1979 em: {", ".join(alerta)}**. O caso vai ao responsável antes do SAB_V2.'), '']
    return L


def main():
    q = pd.read_csv(VAZAO, dtype={'id': str})
    b = pd.read_csv(BACIAS, dtype={'gauge_id': str})
    reg = dict(zip(b.gauge_id, b.gauge_region))
    q = q[q.id.isin(reg)]
    d9, d11 = ler('resultados_d9'), ler('resultados_d11')
    if d9 is None or d11 is None:
        print('Faltam anos de 1961–1979 em resultados_d9/anos ou resultados_d11/anos; rode antes os extratores.')
        raise SystemExit(1)
    os.makedirs(SAIDA, exist_ok=True)
    L = ['# Teste histórico (1961–1979) das correções do escoamento', '',
         'Vazão do CAMELS-BR em m³/s convertida para mm pela área da bacia (conferida: igual ao arquivo oficial em mm em '
         '1981–1985). Bacias de avaliação do D9 com vazão no período; total mensal na bacia; KGE, viés por bacia, mediana.', '']
    for nome, d, pares, nomes, atual, esc in [
            ('Escoamento superficial (D9): total = superficial do método + subsuperficial atual', d9,
             {'E0': None, 'E3': None}, {'E0': 'E0 atual', 'E3': 'E3 escolhido'}, 'E0', 'E3'),
            ('Escoamento subsuperficial (D11): total = superficial E3 + subsuperficial do método', d11,
             {'R0': None, 'R2': None}, {'R0': 'R0 atual', 'R2': 'R2 escolhido'}, 'R0', 'R2')]:
        if 'S0' in d:
            d = d.assign(E0=d.S0 + d.SUB, E3=d.S3 + d.SUB)
        else:
            d = d.assign(R0=d.SUP + d.R0, R2=d.SUP + d.R2)
        m = q.merge(d, on=['id', 'ano', 'mes']).dropna(subset=list(nomes))
        mt = tabela(m, {k: k for k in nomes}, nomes, reg)
        mt.round(4).to_csv(os.path.join(SAIDA, f'metricas_{atual}.csv'), index=False)
        L += bloco(mt, atual, esc, nomes, nome)
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sys.exit(main())
