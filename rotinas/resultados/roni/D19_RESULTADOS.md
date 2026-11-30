# D19: o RONI estimado nos meses sem número do CPC (resultado)

Teste retrospectivo na auditoria mensal `rotinas/resultados/roni/d19_serie_completa.csv`: 511 trimestres com os 12 anteriores publicados (1982–2026). 

| Método | MAE (°C) | Redução × O0 | Fase certa | Viés médio |
|---|---|---|---|---|
| O0 atual (OISST) | 0.100 | +0% | 82.6% | +0.009 |
| O1: desconta 3 trimestres | 0.099 | +1% | 82.4% | +0.000 |
| O2: desconta 6 | 0.102 | -2% | 82.4% | -0.000 |
| O3: desconta 12 | 0.098 | +1% | 84.1% | +0.000 |

Trimestres com OISST provisório (49, os que a operação usa): MAE O0 0.081; O3 0.089; O6 0.095; O12 0.090; viés O0 +0.023.

Só 2015 em diante (125 trimestres): MAE O0 0.095; O3 0.085; O6 0.092; O12 0.090.

## Decisão (regra fixada antes)

**O O0 fica**: nenhum desconto reduziu o erro em 20% sem errar mais a fase. A diferença OISST − CPC não é persistente o bastante para ser descontada; o aviso de estimativa (Fonte_ENSO) continua.
