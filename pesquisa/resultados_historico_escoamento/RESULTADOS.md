# Teste histórico (1961–1979) das correções do escoamento

Vazão do CAMELS-BR em m³/s convertida para mm pela área da bacia (conferida: igual ao arquivo oficial em mm em 1981–1985). Bacias de avaliação do D9 com vazão no período; total mensal na bacia; KGE, viés por bacia, mediana.

## Escoamento superficial (D9): total = superficial do método + subsuperficial atual

| Recorte | Bacias | E0 atual: KGE / viés | E3 escolhido: KGE / viés | Regra |
|---|---|---|---|---|
| Brasil | 420 | 0.26 / -36% | 0.30 / -39% | ✅ |
| amazon | 12 | 0.43 / -45% | 0.43 / -47% | ✅ |
| e_atlantic | 44 | -0.05 / -65% | 0.01 / -62% | ✅ |
| parana | 113 | 0.34 / -39% | 0.40 / -40% | ✅ |
| parnaiba | 9 | -2.42 / +6% | -1.50 / -1% | ✅ |
| s_atlantic | 26 | 0.40 / -30% | 0.44 / -36% | ⚠️ |
| sao_francisco | 52 | -0.34 / -18% | -0.31 / -22% | ✅ |
| se_atlantic | 71 | 0.23 / -40% | 0.24 / -45% | ✅ |
| tocantins-araguaia | 27 | 0.19 / -54% | 0.16 / -54% | ⚠️ |
| uruguay | 39 | 0.53 / -16% | 0.59 / -23% | ✅ |
| western_ne_atlantic | 21 | -0.17 / +63% | -0.01 / +33% | ✅ |

⚠️ **Piora em 1961–1979 em: s_atlantic, tocantins-araguaia**. O caso vai ao responsável antes do SAB_V2.

## Escoamento subsuperficial (D11): total = superficial E3 + subsuperficial do método

| Recorte | Bacias | R0 atual: KGE / viés | R2 escolhido: KGE / viés | Regra |
|---|---|---|---|---|
| Brasil | 420 | 0.30 / -39% | 0.36 / -19% | ✅ |
| amazon | 12 | 0.43 / -47% | 0.60 / -16% | ✅ |
| e_atlantic | 44 | 0.01 / -62% | 0.12 / -52% | ✅ |
| parana | 113 | 0.40 / -40% | 0.40 / -22% | ✅ |
| parnaiba | 9 | -1.50 / -1% | -2.35 / +44% | ⚠️ |
| s_atlantic | 26 | 0.44 / -36% | 0.65 / -17% | ✅ |
| sao_francisco | 52 | -0.31 / -22% | -0.43 / -3% | ⚠️ |
| se_atlantic | 71 | 0.24 / -45% | 0.30 / -24% | ✅ |
| tocantins-araguaia | 27 | 0.16 / -54% | 0.37 / -25% | ✅ |
| uruguay | 39 | 0.59 / -23% | 0.68 / -5% | ✅ |
| western_ne_atlantic | 21 | -0.01 / +33% | -3.21 / +134% | ⚠️ |

⚠️ **Piora em 1961–1979 em: parnaiba, sao_francisco, western_ne_atlantic**. O caso vai ao responsável antes do SAB_V2.

