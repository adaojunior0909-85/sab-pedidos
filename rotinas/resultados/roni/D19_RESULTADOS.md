# D19: o RONI estimado nos meses sem número do CPC (resultado)

Teste retrospectivo na auditoria mensal `rotinas/resultados/roni/2026-11-29/auditoria_RONI_SAB_x_CPC.csv`: 449 trimestres com os 12 anteriores publicados (1982–2020). A tabela não tem 08/2023 a 08/2026.

| Método | MAE (°C) | Redução × O0 | Fase certa | Viés médio |
|---|---|---|---|---|
| O0 atual (OISST) | 0.102 | +0% | 83.3% | +0.005 |
| O1: desconta 3 trimestres | 0.100 | +1% | 83.1% | -0.001 |
| O2: desconta 6 | 0.104 | -2% | 82.2% | -0.002 |
| O3: desconta 12 | 0.100 | +2% | 84.6% | -0.002 |

Só 2015 em diante (63 trimestres): MAE O0 0.104; O3 0.084; O6 0.095; O12 0.091.

## Decisão (regra fixada antes)

**O O0 fica**: nenhum desconto reduziu o erro em 20% sem errar mais a fase. A diferença OISST − CPC não é persistente o bastante para ser descontada; o aviso de estimativa (Fonte_ENSO) continua.

**Ressalva (30/11/2026):** a decisão é **provisória**. A auditoria não tem 08/2023 a 08/2026, justamente o período em
que a diferença OISST − CPC cresceu (+0,34 em ASO/2026); e de 2015 em diante o desconto de 3 trimestres já reduz o erro
em ~19% (perto do limite de 20%). Antes de fechar: completar a auditoria SAB × CPC de 2023 a 2026 (rodada de auditoria
do RONI sem gravar, ROTINA_TESTE=1) e refazer este teste com a mesma regra.
