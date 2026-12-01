# D12, opções do escoamento treinado (EXPLORATÓRIO, pedido do responsável em 01/12/2026: "faça todas as opções
# possíveis e vamos ver se os dados melhoram"). Todas no mesmo teste V4 (vazão da ANA 2019–2025). Como o V4 já foi
# visto (emenda 7), este relato NÃO decide nada: a opção que parecer melhor precisa de um teste em dados novos (vazão
# de 2026 completa, no começo de 2027) com a regra fixada antes.
# Opções (treino: CAMELS 1961–2018; física: total ≤ precipitação do mês):
#   M0   atual
#   M2   gradient boosting, fator até ×4 (o da emenda 7)
#   M2P  M2, mas no Parnaíba fica o M0 (a única região que barrou o M2)
#   M2L  M2 com o fator limitado a ×2 (menos agressivo)
#   M2V  M2 com o viés de cada região hidrográfica corrigido no treino (Σ vazão ÷ Σ simulado, 1981–2018, limitado a
#        [0,5; 2])
#   M2VL M2V com o fator limitado a ×2
# Saída: pesquisa/resultados_d12/OPCOES.md.
#     python pesquisa/escoamento/d12_opcoes.py
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d12_d14_v4 as V  # noqa: E402

OPCOES = ['M0', 'M2', 'M2P', 'M2L', 'M2V', 'M2VL']


def main():
    import d12_tabela as T
    import d12_treino as TR
    b = pd.read_csv(os.path.join(T.CAM, 'bacias.csv'))
    v4 = V.vazao_v4(b)
    d = T.montar()
    X = T.entradas(d, 'nucleo')
    d = d.merge(v4[['id', 'ano', 'mes', 'q_v4_mm']], on=['id', 'ano', 'mes'], how='left')
    com = d[d.alvo.notna() & (d.ano <= 2018)].copy()
    m = TR.m2().fit(com[X].to_numpy(float), com.alvo.to_numpy())
    # viés por região no treino (dentro da amostra de treino, 1981–2018)
    p_tr = m.predict(com[X].to_numpy(float))
    com['sim'] = com.m0_total * np.exp(np.clip(p_tr, -T.LIM, T.LIM))
    fv = (com.groupby('gauge_region').q_obs_mm.sum() / com.groupby('gauge_region').sim.sum()).clip(0.5, 2.0)
    te = d[d.ano.between(2019, 2025) & (d.avaliacao == 1) & d.q_v4_mm.notna() & (d.m0_total > 0)].copy()
    p = m.predict(te[X].to_numpy(float))
    f4, f2 = np.exp(np.clip(p, -T.LIM, T.LIM)), np.exp(np.clip(p, -np.log(2), np.log(2)))
    reg = te.gauge_region.map(fv).fillna(1.0).to_numpy()
    sims = {'M0': te.m0_total.to_numpy(), 'M2': te.m0_total * f4, 'M2L': te.m0_total * f2,
            'M2V': te.m0_total * f4 * reg, 'M2VL': te.m0_total * f2 * reg}
    sims['M2P'] = np.where(te.gauge_region == 'parnaiba', te.m0_total, sims['M2'])
    teto = te.chuva.clip(lower=0).to_numpy()
    for k in OPCOES:
        te[f'sim_{k}'] = np.minimum(np.asarray(sims[k], float), teto)
    L = []
    for i, g in te.groupby('id'):
        if len(g) < V.MIN_MESES:
            continue
        o = g.q_v4_mm.to_numpy()
        L.append({'id': i, 'gauge_region': g.gauge_region.iloc[0], 'regiao_ibge': g.regiao_ibge.iloc[0],
                  **{f'kge_{k}': TR.kge(g[f'sim_{k}'].to_numpy(), o) for k in OPCOES},
                  **{f'vies_{k}': 100 * (g[f'sim_{k}'].sum() / max(o.sum(), 1e-9) - 1) for k in OPCOES}})
    bb = pd.DataFrame(L).dropna()
    linhas = []
    for nome, g in [('Brasil', bb)] + list(bb.groupby('regiao_ibge')) + list(bb.groupby('gauge_region')):
        linhas.append([nome, len(g)] + [f'{g[f"kge_{k}"].median():.2f} / {g[f"vies_{k}"].abs().median():.0f}%' for k in OPCOES])
    passa = []
    for k in OPCOES[1:]:
        sub = bb[['id', 'gauge_region', 'regiao_ibge', 'kge_M0', 'vies_M0', f'kge_{k}', f'vies_{k}']]
        ok, mot = V.regra_d12(sub.rename(columns={f'kge_{k}': 'kge_M2', f'vies_{k}': 'vies_M2'}))
        passa.append(f'- **{k}**: ' + ('passaria na regra da emenda 7' if ok else 'não passaria: ' + '; '.join(mot)))
    txt = ('# D12, opções do escoamento treinado (EXPLORATÓRIO; não decide)\n\n'
           f'Teste V4 (vazão da ANA 2019–2025, {len(bb)} bacias de avaliação). Cada célula: **KGE mediano / |viés| mediano**. '
           'O V4 já foi visto na emenda 7, então isto só mostra se alguma opção melhora; a decisão precisa de dados novos '
           '(vazão de 2026 completa) com a regra fixada antes.\n\n'
           + V.tabela(linhas, ['Região', 'Bacias'] + OPCOES)
           + '\n\n## Se a regra da emenda 7 valesse aqui (só para comparar)\n\n' + '\n'.join(passa) + '\n')
    open(os.path.join(T.R12, 'OPCOES.md'), 'w', encoding='utf-8').write(txt)
    print(txt, flush=True)


if __name__ == '__main__':
    main()
