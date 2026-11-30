# Protocolo D9: escoamento superficial nunca acima da chuva (resultado)

Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_D9_ESCOAMENTO_SUPERFICIAL.md`. Escoamento total (superficial do método + subsuperficial entregue) contra a vazão do CAMELS-BR, total mensal na bacia, 1981-2018.

## Brasil (mediana entre as bacias)

| Método | Período | Bacias | KGE | Viés (%) | |Viés| (%) | r |
|---|---|---|---|---|---|---|
| E0 atual (passa da chuva) | 1981-2018 | 512 | 0.31 | -35 | 38 | 0.73 |
| E1 teto mín(escoamento, chuva) | 1981-2018 | 512 | 0.29 | -47 | 48 | 0.77 |
| E2 coef. do ERA5-Land × chuva | 1981-2018 | 512 | 0.15 | -64 | 64 | 0.80 |
| E3 coef. do SAB × chuva | 1981-2018 | 512 | 0.35 | -36 | 40 | 0.79 |
| E0 atual (passa da chuva) | 1981-1999 | 512 | 0.28 | -31 | 36 | 0.72 |
| E1 teto mín(escoamento, chuva) | 1981-1999 | 512 | 0.29 | -45 | 47 | 0.77 |
| E2 coef. do ERA5-Land × chuva | 1981-1999 | 512 | 0.17 | -62 | 62 | 0.80 |
| E3 coef. do SAB × chuva | 1981-1999 | 512 | 0.32 | -35 | 38 | 0.80 |
| E0 atual (passa da chuva) | 2000-2018 | 512 | 0.31 | -40 | 42 | 0.75 |
| E1 teto mín(escoamento, chuva) | 2000-2018 | 512 | 0.28 | -51 | 51 | 0.78 |
| E2 coef. do ERA5-Land × chuva | 2000-2018 | 512 | 0.13 | -66 | 66 | 0.82 |
| E3 coef. do SAB × chuva | 2000-2018 | 512 | 0.35 | -39 | 42 | 0.82 |

## Por região hidrográfica (1981-2018, mediana do KGE)

| Região | Bacias | E0 | E1 | E2 | E3 |
|---|---|---|---|---|---|
| amazon | 22 | 0.33 | 0.20 | 0.11 | 0.40 |
| e_atlantic | 49 | 0.01 | -0.02 | -0.11 | 0.01 |
| eastern_ne_atlantic | 6 | -0.00 | -0.06 | -0.22 | 0.19 |
| paraguay | 2 | 0.06 | -0.02 | -0.17 | 0.10 |
| parana | 145 | 0.35 | 0.33 | 0.16 | 0.41 |
| parnaiba | 9 | -0.89 | -0.66 | -0.40 | -0.80 |
| s_atlantic | 41 | 0.48 | 0.33 | 0.05 | 0.45 |
| sao_francisco | 54 | -0.20 | -0.06 | 0.16 | -0.21 |
| se_atlantic | 83 | 0.34 | 0.33 | 0.32 | 0.35 |
| tocantins-araguaia | 33 | 0.20 | 0.14 | 0.17 | 0.22 |
| uruguay | 41 | 0.55 | 0.34 | 0.02 | 0.56 |
| western_ne_atlantic | 27 | 0.03 | 0.30 | 0.40 | 0.17 |

## Quanto muda o escoamento superficial (soma nas bacias, em relação ao E0)

| Mês | Chuva (mm/mês, média) | E0 (mm/mês) | E1 | E2 | E3 |
|---|---|---|---|---|---|
| jan | 214 | 35.0 | -22% | -46% | -3% |
| fev | 168 | 26.7 | -24% | -48% | -4% |
| mar | 176 | 31.2 | -27% | -54% | -4% |
| abr | 116 | 22.3 | -31% | -58% | -4% |
| mai | 87 | 21.5 | -33% | -68% | -1% |
| jun | 65 | 16.8 | -33% | -71% | -2% |
| jul | 58 | 15.4 | -29% | -74% | +0% |
| ago | 50 | 11.8 | -33% | -77% | -9% |
| set | 80 | 18.1 | -29% | -73% | -9% |
| out | 124 | 24.6 | -31% | -67% | -6% |
| nov | 164 | 27.8 | -30% | -58% | -10% |
| dez | 205 | 34.0 | -25% | -49% | -5% |
| **ano** | 1506 | 285 | **-28%** | **-59%** | **-5%** |

## Regra de decisão (elegível: nas 3 janelas, KGE ≥ E0 − 0,05 e |viés| ≤ E0 + 5)

| Método | 1981-2018: KGE / |viés| | 1981-1999: KGE / |viés| | 2000-2018: KGE / |viés| | Elegível? |
|---|---|---|---|---|
| E1 teto mín(escoamento, chuva) | ❌ 0.29 (-0.02) / 48 (+10) | ❌ 0.29 (+0.01) / 47 (+10) | ❌ 0.28 (-0.04) / 51 (+9) | não |
| E2 coef. do ERA5-Land × chuva | ❌ 0.15 (-0.16) / 64 (+26) | ❌ 0.17 (-0.12) / 62 (+26) | ❌ 0.13 (-0.19) / 66 (+24) | não |
| E3 coef. do SAB × chuva | ✅ 0.35 (+0.04) / 40 (+2) | ✅ 0.32 (+0.04) / 38 (+2) | ✅ 0.35 (+0.03) / 42 (-0) | **sim** |

## Decisão

**E3 coef. do SAB × chuva**: elegível e com a maior mediana do KGE em 1981-2018 (0.35; E0 0.31). Entra na V1.8 (2026 e previsão) e no SAB_V2 (1961 em diante), com as auditorias e o OK do responsável (PLANO_SAB_V2.md).
