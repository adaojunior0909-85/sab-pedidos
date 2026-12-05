# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 3 (de 2 fotografia(s), 2026-11-24 a 2026-11-25).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d |
|---|---|
| Chuva (mm) | 3.65 (+42%) |
| Tmax (°C) | 1.25 (+40%) |
| Tmin (°C) | 0.81 (+28%) |
| UR (%) | 4.31 (+36%) |
| Vento (m/s) | 0.49 (+24%) |
| Radiação (MJ/m²) | 2.92 (+38%) |
| ETo (mm) | 0.75 (+38%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d |
|---|---|
| Chuva (mm) | -0.64 |
| Tmax (°C) | -0.42 |
| Tmin (°C) | -0.09 |
| UR (%) | -1.42 |
| Vento (m/s) | -0.30 |
| Radiação (MJ/m²) | -0.23 |
| ETo (mm) | -0.22 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 5.09 (+41%) | 1.38 (+24%) | 0.78 (+12%) | 4.69 (+14%) | 0.29 (+33%) | 3.80 (+22%) | 0.82 (+21%) |
| Nordeste | 0.07 (+99%) | 0.80 (+70%) | 0.84 (+13%) | 4.00 (+65%) | 0.44 (+47%) | 1.93 (+66%) | 0.67 (+63%) |
| Norte | 1.83 (+63%) | 1.21 (+39%) | 0.82 (+11%) | 3.76 (+30%) | 0.63 (+0%) | 2.17 (+44%) | 0.68 (+38%) |
| Sudeste | 8.95 (+12%) | 1.59 (+24%) | 0.64 (+70%) | 5.34 (+29%) | 0.31 (+48%) | 3.96 (+26%) | 0.81 (+21%) |
| Sul | 11.51 (-162%) | 1.72 (+20%) | 1.01 (+44%) | 5.85 (+7%) | 0.49 (+34%) | 5.93 (-8%) | 1.10 (-11%) |
