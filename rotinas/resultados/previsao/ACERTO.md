# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 10 (de 4 fotografia(s), 2026-11-24 a 2026-11-27).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d | 2 d | 3 d |
|---|---|---|---|
| Chuva (mm) | 4.05 (+34%) | 4.27 (+35%) | 4.21 (+37%) |
| Tmax (°C) | 1.36 (+46%) | 1.34 (+43%) | 1.47 (+36%) |
| Tmin (°C) | 0.84 (+28%) | 0.88 (+18%) | 0.97 (+4%) |
| UR (%) | 4.60 (+41%) | 4.46 (+40%) | 4.05 (+40%) |
| Vento (m/s) | 0.42 (+39%) | 0.37 (+43%) | 0.35 (+48%) |
| Radiação (MJ/m²) | 3.04 (+41%) | 3.05 (+39%) | 3.37 (+31%) |
| ETo (mm) | 0.73 (+42%) | 0.71 (+38%) | 0.73 (+30%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d | 2 d | 3 d |
|---|---|---|---|
| Chuva (mm) | -0.24 | -0.08 | +0.03 |
| Tmax (°C) | -0.44 | -0.38 | -0.30 |
| Tmin (°C) | -0.16 | -0.28 | -0.42 |
| UR (%) | -0.63 | +0.00 | +0.96 |
| Vento (m/s) | -0.20 | -0.13 | -0.13 |
| Radiação (MJ/m²) | -0.38 | -0.20 | +0.04 |
| ETo (mm) | -0.21 | -0.16 | -0.12 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 6.21 (+21%) | 1.45 (+25%) | 0.68 (+23%) | 4.66 (+23%) | 0.30 (+49%) | 3.77 (+14%) | 0.78 (+18%) |
| Nordeste | 0.14 (+97%) | 0.89 (+66%) | 0.96 (+1%) | 4.79 (+65%) | 0.38 (+39%) | 2.40 (+60%) | 0.67 (+60%) |
| Norte | 3.49 (+40%) | 1.43 (+40%) | 0.89 (+9%) | 3.79 (+31%) | 0.44 (+23%) | 2.72 (+41%) | 0.69 (+40%) |
| Sudeste | 8.29 (-6%) | 1.54 (+44%) | 0.77 (+46%) | 4.92 (+29%) | 0.40 (+57%) | 3.84 (+38%) | 0.78 (+28%) |
| Sul | 6.20 (-2%) | 1.71 (+41%) | 1.26 (+47%) | 6.49 (+36%) | 0.34 (+73%) | 4.23 (+24%) | 0.85 (+10%) |
