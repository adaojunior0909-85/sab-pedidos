# D13, Etapa A: auditoria da umidade do solo entregue (2.000 pixels)

Todos os dias de 2024–2026 (histórico = BR-DWGD/ERA5 gravado até 2025; ERA5 2026 = V1.7; previsão GFS = balde do motor) e o dia 15 de cada mês de 1961–2023. Limite físico = porosidade (Saxton e Rawls, 2006).

## 1–3, 5: teto, dias parados, resposta à chuva e porosidade (Brasil)

| Rota | Pixel-dias | No teto 0–5 (%) | No teto 0–100 (%) | Parado c/ chuva ≥ 10 mm, 0–5 (%) | idem 0–100 (%) | Mudança 0–5 c/ chuva ≥ 30 mm | idem ≥ 50 mm | Mudança 0–100 c/ ≥ 30 mm | Acima da porosidade (%) | Umidade ÷ porosidade |
|---|---|---|---|---|---|---|---|---|---|---|
| ERA5 2026 | 654,000 | 1.2 | 1.3 | 8.1 | 19.1 | 0.0155 | 0.0155 | 0.0100 | 5.7 | 0.54 |
| histórico | 1,462,000 | 1.2 | 2.4 | 8.3 | 22.1 | 0.0111 | 0.0133 | 0.0060 | 5.0 | 0.53 |
| previsão GFS | 44,000 | 49.6 | 5.5 | 66.9 | 6.9 | 0.0425 | 0.0535 | 0.0216 | 53.2 | 1.03 |

Com a porosidade + 0,05 m³/m³ (ressalva da emenda 4, só relato): ERA5 2026 1.9%, histórico 1.7%, previsão GFS 21.8%.

Por região: `etapaA_auditoria.csv`.

## 4: contra o SMAP L3 (satélite, 2015–2026, dias com dado)

| Região | Pares | Viés | ubRMSE | r dias | r anomalias | p95 SAB − SMAP | p5 SAB − SMAP |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 172,947 | -0.012 | 0.127 | 0.37 | 0.42 | -0.034 | -0.007 |
| Nordeste | 149,516 | -0.011 | 0.067 | 0.68 | 0.58 | -0.035 | +0.003 |
| Norte | 363,375 | -0.081 | 0.142 | 0.45 | 0.21 | -0.106 | -0.072 |
| Sudeste | 102,776 | -0.006 | 0.087 | 0.49 | 0.60 | -0.008 | -0.014 |
| Sul | 60,800 | +0.020 | 0.113 | 0.50 | 0.63 | -0.065 | +0.071 |
| Brasil | 849,414 | -0.038 | 0.126 | 0.63 | 0.37 | -0.065 | -0.021 |

## Histórico (dia 15 de cada mês)

| Década | No teto 0–5 (%) | No teto 0–100 (%) | Acima da porosidade (%) |
|---|---|---|---|
| 1960s | 3.5 | 8.4 | 6.4 |
| 1970s | 5.5 | 11.2 | 7.7 |
| 1980s | 5.1 | 11.8 | 7.7 |
| 1990s | 4.8 | 9.4 | 7.5 |
| 2000s | 3.6 | 7.7 | 7.2 |
| 2010s | 2.6 | 5.2 | 6.8 |
| 2020s | 2.3 | 2.9 | 6.5 |

## Condições físicas obrigatórias (emenda 2) para o método atual (U0)

| Rota | 1. não travar (≤ 1% no teto; ≤ 5% parado) | 2. reage à chuva ≥ 30 mm em todas as regiões | 3. ≤ 1% acima da porosidade |
|---|---|---|---|
| ERA5 2026 | ❌ | ✅ | ❌ |
| histórico | ❌ | ✅ | ❌ |
| previsão GFS | ❌ | ✅ | ❌ |

Onde há ❌, a correção é obrigatória (emenda 2): Etapa B (calibração) e Etapa C (balde da previsão).
