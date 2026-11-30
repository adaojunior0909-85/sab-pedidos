# D12: escoamento corrigido por modelo treinado com a vazão dos rios (resultado)

Entradas: **nucleo** (26; ablação em V2: núcleo KGE 0.70 × nível 1 0.71). Treino com 897 bacias; avaliação nas de avaliação. V4 (vazão da ANA 2019–2025): fora nesta rodada.

| Modelo | V1 | V2 | V3 | V5 (1961–1979) |
|---|---|---|---|---|
| M0 | 0.44 | 0.44 | 0.44 | 0.36 |
| M1 | 0.59 | 0.52 | 0.56 | 0.57 |
| M2 | 0.74 | 0.70 | 0.73 | 0.69 |
| M4 | 0.68 | 0.65 | 0.67 | 0.64 |
| M2r | 0.76 | 0.67 | 0.76 | 0.74 |

KGE mediano por bacia no Brasil.

## Regra da seção 7

- M1: ❌ V2: região pior (amazon, s_atlantic, uruguay); V2: estação pior; V3: região pior (amazon, s_atlantic, uruguay); V5: região pior (amazon, s_atlantic, uruguay)
- M2: ❌ V2: região pior (amazon, eastern_ne_atlantic); V3: |viés| pior
- M4: ❌ V2: região pior (amazon, s_atlantic, uruguay); V3: região pior (amazon, uruguay); V5: região pior (s_atlantic, uruguay)
- M2r: ❌ V2: região pior (amazon); V2: |viés| pior; V3: |viés| pior

## Decisão

**O M0 fica**: nenhum modelo passou a regra em V2, V3 e V5. As tabelas viram o aviso por região e período.

Quebras por região, estação, mês, década, classe, tamanho e aridez: `treino/quebras.csv`.
