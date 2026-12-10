# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 36 (de 8 fotografia(s), 2026-11-24 a 2026-12-01).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d | 2 d | 3 d | 5 d | 7 d |
|---|---|---|---|---|---|
| Chuva (mm) | 4.01 (+32%) | 4.24 (+30%) | 4.54 (+24%) | 4.37 (+34%) | 4.47 (+43%) |
| Tmax (°C) | 1.33 (+40%) | 1.33 (+41%) | 1.48 (+34%) | 1.44 (+35%) | 1.50 (+29%) |
| Tmin (°C) | 0.79 (+25%) | 0.83 (+17%) | 0.88 (+7%) | 0.85 (+6%) | 0.94 (-21%) |
| UR (%) | 4.22 (+45%) | 4.15 (+46%) | 4.24 (+45%) | 4.44 (+43%) | 4.87 (+29%) |
| Vento (m/s) | 0.40 (+37%) | 0.38 (+39%) | 0.40 (+38%) | 0.45 (+29%) | 0.47 (+23%) |
| Radiação (MJ/m²) | 3.04 (+37%) | 3.05 (+38%) | 3.29 (+33%) | 3.47 (+31%) | 3.46 (+29%) |
| ETo (mm) | 0.70 (+40%) | 0.69 (+40%) | 0.73 (+37%) | 0.78 (+36%) | 0.78 (+33%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d | 2 d | 3 d | 5 d | 7 d |
|---|---|---|---|---|---|
| Chuva (mm) | +0.03 | +0.36 | +0.97 | +0.45 | +0.13 |
| Tmax (°C) | -0.48 | -0.58 | -0.78 | -0.76 | -0.35 |
| Tmin (°C) | -0.25 | -0.33 | -0.44 | -0.43 | -0.36 |
| UR (%) | +0.01 | +0.56 | +1.32 | +0.91 | -1.24 |
| Vento (m/s) | -0.13 | -0.09 | -0.10 | -0.16 | -0.23 |
| Radiação (MJ/m²) | -0.47 | -0.59 | -0.78 | -0.82 | -1.08 |
| ETo (mm) | -0.20 | -0.22 | -0.28 | -0.29 | -0.32 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 5.50 (+19%) | 1.56 (+16%) | 0.74 (+13%) | 4.49 (+28%) | 0.39 (+35%) | 3.89 (+16%) | 0.81 (+18%) |
| Nordeste | 0.31 (+92%) | 0.87 (+60%) | 0.90 (+8%) | 4.62 (+64%) | 0.39 (+39%) | 2.29 (+53%) | 0.66 (+55%) |
| Norte | 5.12 (+13%) | 1.50 (+34%) | 0.86 (+1%) | 3.84 (+35%) | 0.42 (+25%) | 2.97 (+33%) | 0.71 (+37%) |
| Sudeste | 5.85 (+30%) | 1.42 (+44%) | 0.79 (+25%) | 4.55 (+52%) | 0.39 (+37%) | 3.75 (+44%) | 0.73 (+45%) |
| Sul | 4.93 (+31%) | 1.82 (+30%) | 0.96 (+49%) | 5.67 (+23%) | 0.39 (+65%) | 4.52 (+24%) | 0.85 (+23%) |
