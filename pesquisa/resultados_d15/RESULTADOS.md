# D15: temperatura do solo e da folha (resultado)

## Etapa A: nível de 2026 (2026 − média 2022–2024, SAB − referência, °C)

- **tfolha**: Brasil Δ contra o GLDAS -0.78 (IC -0.79 a -0.77); contra o MODIS +1.65 (IC +1.63 a +1.67). Células região × mês com direção confirmada pelas duas: **1** de 54.
- **tsolo**: Brasil Δ contra o GLDAS -0.74 (IC -0.75 a -0.73); contra o MODIS +1.61 (IC +1.59 a +1.63). Células região × mês com direção confirmada pelas duas: **1** de 54.

Onde a direção é confirmada, o ajuste aditivo por região e mês é proposto e conferido por validação cruzada (metade dos pixels calibra, metade confere) antes de entrar. Tabelas: `etapaA_tfolha.csv`, `etapaA_tsolo.csv`.

## Etapa B, fase 1: previsão com entradas perfeitas (2016–2025), erro médio absoluto (°C)

| Variável | Prazo | P1 persistência | P2 regressão | P2 ÷ P1 |
|---|---|---|---|---|
| tfolha | 1 | 0.77 | 0.51 | 0.67 |
| tfolha | 2-5 | 1.27 | 0.62 | 0.49 |
| tfolha | 6-10 | 1.50 | 0.64 | 0.43 |
| tfolha | 11-15 | 1.58 | 0.64 | 0.41 |
| tsolo | 1 | 0.54 | 0.36 | 0.68 |
| tsolo | 2-5 | 1.00 | 0.51 | 0.51 |
| tsolo | 6-10 | 1.24 | 0.55 | 0.44 |
| tsolo | 11-15 | 1.33 | 0.56 | 0.42 |

## Decisão da fase 1 (regra fixada antes)

- tfolha: **o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias de fotografias)
- tsolo: **o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias de fotografias)
