# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 15 (de 5 fotografia(s), 2026-11-24 a 2026-11-28).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d | 2 d | 3 d |
|---|---|---|---|
| Chuva (mm) | 4.05 (+33%) | 4.25 (+33%) | 4.80 (+30%) |
| Tmax (°C) | 1.35 (+44%) | 1.37 (+44%) | 1.59 (+30%) |
| Tmin (°C) | 0.83 (+30%) | 0.88 (+21%) | 0.98 (-5%) |
| UR (%) | 4.42 (+43%) | 4.44 (+43%) | 4.73 (+30%) |
| Vento (m/s) | 0.40 (+41%) | 0.38 (+47%) | 0.39 (+39%) |
| Radiação (MJ/m²) | 3.07 (+40%) | 3.07 (+41%) | 3.59 (+28%) |
| ETo (mm) | 0.72 (+42%) | 0.71 (+42%) | 0.80 (+28%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d | 2 d | 3 d |
|---|---|---|---|
| Chuva (mm) | -0.14 | -0.14 | +0.39 |
| Tmax (°C) | -0.47 | -0.49 | -0.57 |
| Tmin (°C) | -0.21 | -0.36 | -0.50 |
| UR (%) | -0.23 | +0.43 | +1.45 |
| Vento (m/s) | -0.16 | -0.08 | -0.04 |
| Radiação (MJ/m²) | -0.33 | -0.28 | -0.26 |
| ETo (mm) | -0.19 | -0.17 | -0.17 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 7.26 (+10%) | 1.69 (+16%) | 0.76 (+18%) | 4.89 (+22%) | 0.39 (+42%) | 3.96 (+13%) | 0.82 (+15%) |
| Nordeste | 0.33 (+94%) | 0.91 (+62%) | 0.91 (+7%) | 5.12 (+61%) | 0.38 (+42%) | 2.49 (+55%) | 0.70 (+57%) |
| Norte | 4.17 (+28%) | 1.47 (+36%) | 0.95 (-1%) | 3.88 (+29%) | 0.41 (+30%) | 2.78 (+39%) | 0.69 (+40%) |
| Sudeste | 6.68 (+20%) | 1.46 (+47%) | 0.77 (+37%) | 4.89 (+37%) | 0.39 (+49%) | 4.27 (+39%) | 0.83 (+34%) |
| Sul | 5.79 (-2%) | 1.90 (+41%) | 1.04 (+58%) | 6.37 (+25%) | 0.37 (+68%) | 4.62 (+25%) | 0.91 (+15%) |
