# D29: incerteza das decisões (bootstrap por blocos, 1.000 sorteios; Holm sobre a família)

"Segura" = o intervalo de 95% fica todo do lado de melhora (sentido da decisão) e o p de Holm < 0,05. "Limite ±50%" diz se a decisão mudaria com o limite da regra 50% menor ou maior.

| Teste | Unidades | Diferença | IC 95% | p (Holm) | Segura? | Limite da regra | Limite ±50% muda? |
|---|---|---|---|---|---|---|---|
| D12 escoamento: KGE do Brasil, M2 − M0 | 439 | +0.225 | +0.195 a +0.268 | 0.000 | ✅ | 0.05 | não |
| D12 escoamento: |viés| no Parnaíba, M2 − M0 (pontos) | 9 | +13.934 | -9.199 a +33.929 | 0.648 | ⚠️ não | 10 | sim |
| D14 ET real: |viés| do Brasil, T2 − T0 (pontos) | 441 | -5.697 | -7.024 a -4.583 | 0.000 | ✅ | -2 | não |
| D13 umidade: ubRMSE, U0T − U0 (m³/m³) | 1960 | -0.000 | -0.001 a -0.000 | 0.036 | ✅ | 0.005 | não |
| D13 umidade: % acima da porosidade, U0T − U0 | 1960 | -5.945 | -6.588 a -5.331 | 0.000 | ✅ | -1 | não |
| D13 referência: ubRMSE do SMAP L4 contra o L3 (o piso possível) | 1960 | 0.058 | 0.056 a 0.061 | — | referência | — | — |
| D22 balanço: |viés| da ET, B1 − B0 (pontos) | 512 | +0.299 | -0.075 a +0.659 | 0.496 | ⚠️ não | 2 | não |
| D25 precipitação: |viés| 2026, V1.8 − atual (pontos) | 150 | +9.482 | +7.473 a +11.924 | 0.000 | ⚠️ não | 0 | — |
| D25 precipitação: |viés| 2026, V1.8 suave − V1.8 com salto (pontos) | 150 | +0.060 | -0.281 a +0.461 | 1.000 | ⚠️ não | 1 | não |
| D25 radiação solar: |viés| 2026, V1.8 − atual (pontos) | 150 | -3.963 | -5.920 a -2.595 | 0.000 | ✅ | 0 | — |
| D25 radiação solar: |viés| 2026, V1.8 suave − V1.8 com salto (pontos) | 150 | +0.058 | -0.112 a +0.292 | 1.000 | ⚠️ não | 1 | não |
| D25 velocidade do vento a 2 m: |viés| 2026, V1.8 − atual (pontos) | 150 | -26.902 | -35.783 a -19.329 | 0.000 | ✅ | 0 | — |
| D25 velocidade do vento a 2 m: |viés| 2026, V1.8 suave − V1.8 com salto (pontos) | 150 | -0.486 | -1.122 a +0.030 | 0.410 | ⚠️ não | 1 | não |

## Decisão (descritiva; método fixado antes)

**6 de 12 diferenças são estatisticamente seguras** (IC 95% de um lado só, depois de Holm). As outras estão dentro do acaso: a decisão delas vale pela regra, mas deve ser dita com essa ressalva.

