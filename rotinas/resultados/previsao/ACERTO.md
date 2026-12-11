# Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 45 (de 9 fotografia(s), 2026-11-24 a 2026-12-02).

## Brasil: MAE (ganho sobre a persistência)

| Variável | 1 d | 2 d | 3 d | 5 d | 7 d |
|---|---|---|---|---|---|
| Chuva (mm) | 4.01 (+31%) | 4.23 (+29%) | 4.47 (+24%) | 4.43 (+31%) | 4.57 (+39%) |
| Tmax (°C) | 1.33 (+40%) | 1.35 (+39%) | 1.48 (+30%) | 1.44 (+35%) | 1.62 (+22%) |
| Tmin (°C) | 0.80 (+23%) | 0.84 (+14%) | 0.88 (+3%) | 0.88 (+8%) | 0.93 (-14%) |
| UR (%) | 4.30 (+44%) | 4.23 (+45%) | 4.32 (+43%) | 4.46 (+45%) | 4.92 (+27%) |
| Vento (m/s) | 0.40 (+36%) | 0.39 (+39%) | 0.40 (+36%) | 0.44 (+30%) | 0.45 (+23%) |
| Radiação (MJ/m²) | 3.03 (+36%) | 3.11 (+35%) | 3.31 (+30%) | 3.46 (+30%) | 3.60 (+24%) |
| ETo (mm) | 0.70 (+39%) | 0.71 (+38%) | 0.74 (+33%) | 0.78 (+35%) | 0.83 (+25%) |

## Brasil: viés (previsão − ERA5)

| Variável | 1 d | 2 d | 3 d | 5 d | 7 d |
|---|---|---|---|---|---|
| Chuva (mm) | -0.07 | +0.26 | +0.74 | +0.41 | +0.06 |
| Tmax (°C) | -0.46 | -0.59 | -0.76 | -0.76 | -0.70 |
| Tmin (°C) | -0.23 | -0.33 | -0.43 | -0.44 | -0.42 |
| UR (%) | -0.15 | +0.54 | +1.17 | +0.92 | -0.33 |
| Vento (m/s) | -0.11 | -0.09 | -0.09 | -0.15 | -0.19 |
| Radiação (MJ/m²) | -0.58 | -0.77 | -0.96 | -1.06 | -1.62 |
| ETo (mm) | -0.21 | -0.25 | -0.30 | -0.33 | -0.43 |

## Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|
| Centro-Oeste | 5.40 (+19%) | 1.54 (+19%) | 0.78 (+9%) | 4.57 (+29%) | 0.39 (+36%) | 3.93 (+15%) | 0.82 (+17%) |
| Nordeste | 0.42 (+89%) | 0.89 (+57%) | 0.91 (+10%) | 4.89 (+61%) | 0.40 (+37%) | 2.37 (+50%) | 0.69 (+50%) |
| Norte | 5.11 (+10%) | 1.52 (+31%) | 0.85 (-0%) | 3.87 (+35%) | 0.42 (+24%) | 2.99 (+30%) | 0.71 (+34%) |
| Sudeste | 5.45 (+35%) | 1.48 (+38%) | 0.79 (+21%) | 4.60 (+52%) | 0.39 (+36%) | 3.73 (+42%) | 0.74 (+42%) |
| Sul | 5.33 (+35%) | 1.75 (+33%) | 0.99 (+45%) | 5.35 (+28%) | 0.42 (+63%) | 4.61 (+24%) | 0.86 (+24%) |
