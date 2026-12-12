# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 55 (de 10 fotografia(s), 2026-11-24 a 2026-12-03).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d | 2 d | 3 d | 5 d | 7 d |
|---|---|---|---|---|---|
| Chuva (mm) | 4.25 (+30%) | 4.49 (+28%) | 4.71 (+24%) | 4.99 (+27%) | 5.22 (+33%) |
| Tmax (°C) | 1.33 (+41%) | 1.34 (+41%) | 1.47 (+34%) | 1.47 (+36%) | 1.65 (+33%) |
| Tmin (°C) | 0.80 (+23%) | 0.84 (+16%) | 0.88 (+7%) | 0.90 (+10%) | 1.01 (-3%) |
| UR (%) | 4.36 (+44%) | 4.29 (+46%) | 4.37 (+43%) | 4.52 (+45%) | 5.22 (+33%) |
| Vento (m/s) | 0.40 (+36%) | 0.39 (+38%) | 0.40 (+36%) | 0.44 (+28%) | 0.46 (+32%) |
| Radiação (MJ/m²) | 3.04 (+37%) | 3.08 (+37%) | 3.36 (+31%) | 3.47 (+31%) | 3.74 (+28%) |
| ETo (mm) | 0.70 (+41%) | 0.70 (+40%) | 0.74 (+35%) | 0.78 (+35%) | 0.84 (+32%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d | 2 d | 3 d | 5 d | 7 d |
|---|---|---|---|---|---|
| Chuva (mm) | -0.26 | -0.02 | +0.44 | +0.16 | -0.90 |
| Tmax (°C) | -0.40 | -0.52 | -0.70 | -0.66 | -0.40 |
| Tmin (°C) | -0.22 | -0.33 | -0.41 | -0.39 | -0.30 |
| UR (%) | -0.24 | +0.41 | +1.06 | +0.78 | -0.15 |
| Vento (m/s) | -0.09 | -0.07 | -0.07 | -0.12 | -0.11 |
| Radiação (MJ/m²) | -0.50 | -0.68 | -0.86 | -0.96 | -1.02 |
| ETo (mm) | -0.19 | -0.23 | -0.28 | -0.29 | -0.28 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 5.59 (+18%) | 1.51 (+27%) | 0.77 (+13%) | 4.56 (+34%) | 0.40 (+40%) | 3.94 (+20%) | 0.81 (+25%) |
| Nordeste | 0.57 (+83%) | 0.90 (+55%) | 0.92 (+10%) | 4.97 (+59%) | 0.38 (+37%) | 2.36 (+48%) | 0.67 (+49%) |
| Norte | 5.79 (+11%) | 1.55 (+33%) | 0.85 (-2%) | 3.90 (+37%) | 0.42 (+21%) | 3.05 (+31%) | 0.72 (+36%) |
| Sudeste | 5.20 (+37%) | 1.43 (+41%) | 0.79 (+26%) | 4.67 (+51%) | 0.40 (+35%) | 3.61 (+42%) | 0.71 (+43%) |
| Sul | 4.69 (+42%) | 1.73 (+40%) | 1.05 (+49%) | 5.54 (+29%) | 0.43 (+62%) | 4.55 (+26%) | 0.82 (+28%) |
