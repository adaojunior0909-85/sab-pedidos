# D13, Etapa B: métodos de correção da umidade do solo (0–5 cm)

Calibração 2015–2020 (SMAP L4, por pixel e mês do calendário); teste 2021–2025 contra o SMAP L3 (satélite, independente).

| Método | Viés | ubRMSE | r anomalias | |p95 − SMAP| | No limite (%) | Parado c/ chuva ≥ 10 (%) | Resposta a ≥ 30 mm | Acima da porosidade (%) |
|---|---|---|---|---|---|---|---|---|
| U0 | -0.040 | 0.125 | 0.42 | 0.087 | 1.6 | 8.7 | +0.0106 | 5.5 |
| U1 | -0.045 | 0.127 | 0.43 | 0.093 | 5.7 | 15.9 | +0.0145 | 0.0 |
| U2 | -0.046 | 0.128 | 0.42 | 0.094 | 5.6 | 14.1 | +0.0138 | 0.0 |
| U3 | +0.037 | 0.137 | 0.44 | 0.121 | 18.7 | 37.7 | +0.0129 | 0.0 |
| UF | -0.045 | 0.126 | 0.42 | 0.099 | 5.5 | 16.8 | +0.0103 | 0.0 |

| Método | r anom. (≤ −0,02 em nenhuma região) | ubRMSE | extremos | porosidade | não travar | reage à chuva |
|---|---|---|---|---|---|---|
| U1 | ❌ | ❌ | ❌ | ✅ | ❌ | ✅ |
| U2 | ❌ | ❌ | ❌ | ✅ | ❌ | ✅ |
| U3 | ✅ | ❌ | ❌ | ✅ | ❌ | ✅ |
| UF | ✅ | ❌ | ❌ | ✅ | ❌ | ✅ |

## Decisão (regra fixada antes)

**Nenhum método cumpre tudo**: o caso vai ao responsável com a tabela (a emenda 2 exige corrigir).

Falta (emenda 1): conferir o método escolhido contra o GLDAS por década (1961–2025) e o degrau em 2015 (D10), antes de entrar no SAB_V2. Por região: `etapaB_metodos.csv`.
