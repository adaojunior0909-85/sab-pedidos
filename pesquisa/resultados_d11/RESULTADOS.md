# Protocolo D11: escoamento subsuperficial (resultado)

Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_D11_ESCOAMENTO_SUBSUPERFICIAL.md`. Escoamento total (superficial E3 do D9 + subsuperficial do método) contra a vazão do CAMELS-BR, total mensal na bacia, 1981-2018.

## Brasil (mediana entre as bacias)

| Método | Período | Bacias | KGE | Viés (%) | |Viés| (%) | r |
|---|---|---|---|---|---|---|
| R0 atual (fator SMAP) | 1981-2018 | 512 | 0.35 | -36 | 40 | 0.79 |
| R1 ERA5-Land sem fator | 1981-2018 | 512 | 0.06 | +18 | 24 | 0.83 |
| R2 fator limitado a [0,5; 2] | 1981-2018 | 512 | 0.44 | -17 | 22 | 0.83 |
| R3 coef. do ERA5 × chuva do SAB | 1981-2018 | 512 | 0.09 | +13 | 19 | 0.86 |
| R0 atual (fator SMAP) | 1981-1999 | 512 | 0.32 | -35 | 38 | 0.80 |
| R1 ERA5-Land sem fator | 1981-1999 | 512 | -0.06 | +24 | 29 | 0.83 |
| R2 fator limitado a [0,5; 2] | 1981-1999 | 512 | 0.43 | -12 | 20 | 0.83 |
| R3 coef. do ERA5 × chuva do SAB | 1981-1999 | 512 | -0.01 | +16 | 21 | 0.86 |
| R0 atual (fator SMAP) | 2000-2018 | 512 | 0.35 | -39 | 42 | 0.82 |
| R1 ERA5-Land sem fator | 2000-2018 | 512 | 0.20 | +11 | 23 | 0.85 |
| R2 fator limitado a [0,5; 2] | 2000-2018 | 512 | 0.47 | -20 | 26 | 0.85 |
| R3 coef. do ERA5 × chuva do SAB | 2000-2018 | 512 | 0.20 | +8 | 20 | 0.87 |

## Por região hidrográfica (1981-2018, mediana do KGE / viés %)

| Região | Bacias | R0 | R1 | R2 | R3 |
|---|---|---|---|---|---|
| amazon | 22 | 0.40 / -46 | 0.55 / +21 | 0.65 / -15 | 0.54 / +23 |
| e_atlantic | 49 | 0.01 / -54 | 0.14 / -41 | 0.10 / -44 | 0.12 / -40 |
| eastern_ne_atlantic | 6 | 0.19 / -64 | 0.20 / -63 | 0.19 / -64 | 0.24 / -62 |
| paraguay | 2 | 0.10 / -69 | 0.65 / -17 | 0.44 / -46 | 0.55 / -16 |
| parana | 145 | 0.41 / -35 | -0.07 / +13 | 0.46 / -19 | -0.00 / +11 |
| parnaiba | 9 | -0.80 / -0 | -2.52 / +104 | -1.14 / +33 | -2.09 / +74 |
| s_atlantic | 41 | 0.45 / -36 | 0.40 / +26 | 0.66 / -14 | 0.55 / +15 |
| sao_francisco | 54 | -0.21 / -25 | -0.39 / +25 | -0.04 / -9 | -0.53 / +20 |
| se_atlantic | 83 | 0.35 / -42 | -0.12 / +19 | 0.40 / -21 | -0.11 / +11 |
| tocantins-araguaia | 33 | 0.22 / -52 | -0.07 / +13 | 0.40 / -24 | -0.08 / +8 |
| uruguay | 41 | 0.56 / -31 | 0.58 / +23 | 0.74 / -13 | 0.63 / +17 |
| western_ne_atlantic | 27 | 0.17 / +19 | -2.68 / +164 | -1.25 / +95 | -2.76 / +157 |

## Quanto muda o subsuperficial (soma nas bacias, em relação ao R0)

| Mês | Chuva (mm/mês) | R0 (mm/mês) | R1 | R2 | R3 |
|---|---|---|---|---|---|
| jan | 214 | 14.6 | 4.1× | 2.3× | 4.0× |
| fev | 168 | 11.5 | 4.3× | 2.4× | 4.1× |
| mar | 176 | 11.4 | 4.4× | 2.4× | 4.2× |
| abr | 116 | 8.2 | 5.0× | 2.7× | 4.8× |
| mai | 87 | 6.7 | 5.1× | 2.7× | 4.8× |
| jun | 65 | 6.4 | 4.2× | 2.2× | 3.7× |
| jul | 58 | 6.9 | 3.6× | 1.9× | 3.3× |
| ago | 50 | 5.9 | 3.2× | 1.7× | 2.8× |
| set | 80 | 5.5 | 3.2× | 1.7× | 3.0× |
| out | 124 | 5.8 | 3.6× | 1.9× | 3.4× |
| nov | 164 | 5.2 | 4.2× | 2.3× | 3.6× |
| dez | 205 | 8.7 | 4.0× | 2.3× | 3.6× |

## Regra de decisão (substitui o R0: nas 3 janelas, KGE ≥ R0 + 0,05 e |viés| ≤ R0)

| Método | 1981-2018: KGE / |viés| | 1981-1999: KGE / |viés| | 2000-2018: KGE / |viés| | Passa? |
|---|---|---|---|---|
| R1 ERA5-Land sem fator | ❌ 0.06 (-0.29) / 24 (-16) | ❌ -0.06 (-0.38) / 29 (-9) | ❌ 0.20 (-0.15) / 23 (-19) | não |
| R2 fator limitado a [0,5; 2] | ✅ 0.44 (+0.09) / 22 (-18) | ✅ 0.43 (+0.11) / 20 (-18) | ✅ 0.47 (+0.12) / 26 (-16) | **sim** |
| R3 coef. do ERA5 × chuva do SAB | ❌ 0.09 (-0.26) / 19 (-21) | ❌ -0.01 (-0.33) / 21 (-17) | ❌ 0.20 (-0.15) / 20 (-22) | não |

## Decisão

**R2 fator limitado a [0,5; 2]** substitui o R0 (KGE 0.44; R0 0.35). Entra na V1.8 (2026 e previsão) e no SAB_V2, com as auditorias e o OK do responsável (PLANO_SAB_V2.md).
