# D29: incerteza das decisões (bootstrap por blocos, 1.000 sorteios; Holm sobre a família)

"Segura" = o intervalo de 95% fica todo do lado de melhora (sentido da decisão) e o p de Holm < 0,05. "Limite ±50%" diz se a decisão mudaria com o limite da regra 50% menor ou maior.

| Teste | Unidades | Diferença | IC 95% | p (Holm) | Segura? | Limite da regra | Limite ±50% muda? |
|---|---|---|---|---|---|---|---|
| D12 escoamento: KGE do Brasil, M2 − M0 | 439 | +0.225 | +0.195 a +0.268 | 0.000 | ✅ | 0.05 | não |
| D12 escoamento: |viés| no Parnaíba, M2 − M0 (pontos) | 9 | +13.934 | -9.199 a +33.929 | 0.864 | ⚠️ não | 10 | sim |
| D14 ET real: |viés| do Brasil, T2 − T0 (pontos) | 441 | -5.697 | -7.024 a -4.583 | 0.000 | ✅ | -2 | não |
| D13 umidade: ubRMSE, U0T − U0 (m³/m³) | 1960 | -0.000 | -0.001 a -0.000 | 0.042 | ✅ | 0.005 | não |
| D13 umidade: % acima da porosidade, U0T − U0 | 1960 | -5.945 | -6.588 a -5.331 | 0.000 | ✅ | -1 | não |
| D13 referência: ubRMSE do SMAP L4 contra o L3 (o piso possível) | 1960 | 0.058 | 0.056 a 0.061 | — | referência | — | — |
| D22 balanço: |viés| da ET, B1 − B0 (pontos) | 512 | +0.299 | -0.075 a +0.659 | 0.620 | ⚠️ não | 2 | não |
| D25 precipitação: |viés| 2026, V1.8 − atual (pontos) | 106 | -4.552 | -5.720 a -3.500 | 0.000 | ✅ | 0 | — |
| D25 precipitação: |viés| 2026, V1.8 suave − V1.8 com salto (pontos) | 106 | +0.038 | -0.194 a +0.314 | 1.000 | ⚠️ não | 1 | não |
| D25 radiação solar: |viés| 2026, V1.8 − atual (pontos) | 66 | -0.862 | -1.860 a +1.219 | 1.000 | ⚠️ não | 0 | — |
| D25 radiação solar: |viés| 2026, V1.8 suave − V1.8 com salto (pontos) | 66 | -0.050 | -0.142 a +0.132 | 1.000 | ⚠️ não | 1 | não |
| D25 velocidade do vento a 2 m: |viés| 2026, V1.8 − atual (pontos) | 92 | -9.621 | -12.760 a -6.157 | 0.016 | ✅ | 0 | — |
| D25 velocidade do vento a 2 m: |viés| 2026, V1.8 suave − V1.8 com salto (pontos) | 92 | -0.235 | -0.548 a -0.006 | 0.240 | ⚠️ não | 1 | não |

## Decisão (descritiva; método fixado antes)

**6 de 12 diferenças são estatisticamente seguras** (IC 95% de um lado só, depois de Holm). As outras estão dentro do acaso: a decisão delas vale pela regra, mas deve ser dita com essa ressalva.

