# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 28 (de 7 fotografia(s), 2026-11-24 a 2026-11-30).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d | 2 d | 3 d | 5 d |
|---|---|---|---|---|
| Chuva (mm) | 4.01 (+32%) | 4.28 (+30%) | 4.79 (+22%) | 4.41 (+34%) |
| Tmax (°C) | 1.34 (+41%) | 1.33 (+43%) | 1.55 (+34%) | 1.48 (+23%) |
| Tmin (°C) | 0.80 (+25%) | 0.85 (+18%) | 0.90 (+7%) | 0.90 (-11%) |
| UR (%) | 4.27 (+44%) | 4.19 (+47%) | 4.50 (+42%) | 4.78 (+30%) |
| Vento (m/s) | 0.40 (+37%) | 0.38 (+41%) | 0.39 (+43%) | 0.45 (+17%) |
| Radiação (MJ/m²) | 2.99 (+38%) | 2.98 (+41%) | 3.29 (+35%) | 3.40 (+23%) |
| ETo (mm) | 0.70 (+40%) | 0.68 (+43%) | 0.74 (+39%) | 0.77 (+26%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d | 2 d | 3 d | 5 d |
|---|---|---|---|---|
| Chuva (mm) | +0.03 | +0.43 | +1.13 | +1.07 |
| Tmax (°C) | -0.48 | -0.59 | -0.80 | -0.84 |
| Tmin (°C) | -0.26 | -0.36 | -0.49 | -0.45 |
| UR (%) | +0.01 | +0.67 | +1.53 | +1.33 |
| Vento (m/s) | -0.14 | -0.09 | -0.08 | -0.12 |
| Radiação (MJ/m²) | -0.27 | -0.37 | -0.57 | -0.51 |
| ETo (mm) | -0.17 | -0.19 | -0.24 | -0.23 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 6.12 (+17%) | 1.67 (+12%) | 0.75 (+11%) | 4.66 (+25%) | 0.38 (+40%) | 3.92 (+13%) | 0.80 (+16%) |
| Nordeste | 0.27 (+94%) | 0.86 (+62%) | 0.92 (+3%) | 4.66 (+64%) | 0.37 (+40%) | 2.21 (+56%) | 0.64 (+57%) |
| Norte | 5.07 (+12%) | 1.53 (+32%) | 0.88 (+1%) | 3.99 (+30%) | 0.43 (+24%) | 2.81 (+36%) | 0.68 (+38%) |
| Sudeste | 6.33 (+26%) | 1.49 (+44%) | 0.82 (+24%) | 4.68 (+50%) | 0.40 (+39%) | 3.98 (+42%) | 0.77 (+42%) |
| Sul | 4.18 (+34%) | 1.71 (+37%) | 0.98 (+50%) | 6.03 (+18%) | 0.36 (+67%) | 4.54 (+22%) | 0.87 (+20%) |
