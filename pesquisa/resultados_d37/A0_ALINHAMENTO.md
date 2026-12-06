# D37 A0: alinhamento das conferências com a grade do SAB (06/12/2026 17:41, Brasília)

Regras: emenda 2, seção A, de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`. Grade do SAB: 0,1° (Δ = 0,0999985°), origem 73,9° O / 5,4° N; o pixel de um ponto é o que o contém. Só leitura.

| Conjunto | Pontos | Pixel usado = recalculado | Distância ao centro do pixel (mediana / p95 / máx.) | Fora da grade | Pixels com ≥ 2 pontos | Pontos em pixel preenchido (litoral) | Δ altitude ponto − pixel (mediana / p95 de \|Δ\|) | \|Δ\| > 300 m |
|---|---|---|---|---|---|---|---|---|
| ANA pluviômetros (D17, P2) | 16652 | 100.0% | 4.2 / 6.6 / 7.8 km | 0 | 3412 de 9661 | falta o Earth Engine | falta o Earth Engine | — |
| INMET automáticas (D24, P1, M1) | 686 | 100.0% | 4.3 / 6.4 / 7.8 km | 1 (C891) | 7 de 679 | falta o Earth Engine | falta o Earth Engine | — |
| pontos do SMAP (D13, U1–U4) | 2000 | 100.0% | 4.4 / 6.7 / 7.7 km | 0 | 26 de 1974 | falta o Earth Engine | falta o Earth Engine | — |

## Bacias (escoamento, evapotranspiração real)

897 bacias do CAMELS-BR. Média ponderada pela área do pixel dentro do polígono (reduceRegions com a grade do SAB). Tamanho em pixels de 0,1°:

| Faixa | Bacias |
|---|---|
| < 5 pixels (a média pesa poucos pixels: aviso) | 173 |
| 5–50 | 415 |
| 50–500 | 239 |
| > 500 | 70 |

## Leitura

- "Pixel usado = recalculado" abaixo de 100% é defeito: o teste daquele conjunto é refeito.
- A distância ao centro vai até ~7,8 km (meia diagonal do pixel); é a escala do que o SAB representa.
- Pontos em pixel preenchido e com |Δ altitude| > 300 m saem marcados em `A0_pontos.csv` e os testes M1, P1 e P2 mostram as medidas com e sem eles (regras 4 e 5).
