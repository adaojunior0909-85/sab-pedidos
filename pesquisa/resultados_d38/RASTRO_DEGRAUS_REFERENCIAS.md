# D38 §2: degraus que estão nas REFERÊNCIAS, não no SAB (registro para rastreabilidade)

Decisão do responsável (07/12/2026 ~03h10): "Se os degraus são dos modelos então deve ficar sem correção e com a informação para rastreabilidade futura". **Nenhum destes degraus muda o SAB.** Fonte: D10 etapa 2 (`pesquisa/resultados_d10/etapa2_EC.csv`, Pettitt + SNHT, α = 0,01) e D13 (degrau de 2015 da umidade do solo).

Famílias: S1 automáticas do INMET; S2 convencionais; F2 TerraClimate; F5 ERA5-Land. Degrau = 5 anos depois − 5 anos antes (°C, p.p., kPa) ou razão em ln (radiação, vento, ETo, precipitação).

| Variável | Região | Data | Achada em | S1 | S2 | F2 (TerraClimate) | F5 (ERA5-Land) | Entre as referências |
|---|---|---|---|---|---|---|---|---|
| temperatura mínima do ar | Nordeste | 1973-01 | F2 | — | +0.167 | +0.614 | +0.320 | +0.296 |
| temperatura mínima do ar | Sudeste | 1984-01 | F2 | — | +0.003 | -0.552 | +0.009 | +0.630 |
| umidade relativa do ar | Norte | 2019-01 | F2 | +0.144 | +0.288 | +3.786 | +2.081 | +1.868 |
| déficit de pressão de vapor | Norte | 2001-09 | F2 | — | +0.012 | +0.101 | +0.067 | +0.047 |
| déficit de pressão de vapor | Norte | 2016-01 | F2 | -0.005 | -0.007 | -0.132 | -0.007 | +0.107 |
| déficit de pressão de vapor | Nordeste | 2016-05 | S1 | -0.030 | +0.032 | -0.135 | -0.016 | +0.112 |
| déficit de pressão de vapor | Sudeste | 2016-01 | F2 | -0.015 | +0.010 | -0.131 | -0.024 | +0.106 |
| radiação solar | Norte | 1973-02 | F2 | — | +0.004 | -0.050 | -0.019 | +0.031 |
| radiação solar | Norte | 1998-12 | F2 | — | -0.004 | +0.067 | +0.044 | +0.011 |
| radiação solar | Nordeste | 1977-01 | F2 | — | +0.003 | -0.053 | -0.019 | +0.036 |
| radiação solar | Centro-Oeste | 1975-11 | F2 | — | -0.009 | -0.074 | -0.009 | +0.059 |
| velocidade do vento a 2 m | Norte | 1968-10 | F2 | — | -0.042 | -0.160 | +0.128 | +0.236 |
| velocidade do vento a 2 m | Norte | 2000-12 | F2 | — | +0.014 | -0.119 | -0.001 | +0.083 |
| velocidade do vento a 2 m | Nordeste | 2009-12 | F5 | +0.017 | +0.004 | -0.134 | -0.081 | +0.049 |
| velocidade do vento a 2 m | Nordeste | 2011-04 | F2 | +0.016 | +0.003 | -0.160 | -0.082 | +0.082 |
| velocidade do vento a 2 m | Sudeste | 1967-11 | S2, F2 | — | +0.027 | +0.191 | +0.075 | +0.138 |
| velocidade do vento a 2 m | Sudeste | 2006-09 | S2 | +0.220 | +0.101 | +0.073 | +0.094 | +0.023 |
| evapotranspiração de referência | Norte | 1998-12 | F2 | — | -0.003 | +0.055 | — | — |
| chuva | Nordeste | 1987-11 | S2 | — | -0.051 | +0.019 | -0.002 | +0.030 |
| chuva | Brasil | 1979-07 | F2 | — | +0.001 | +0.043 | -0.065 | +0.121 |

| umidade do solo 0–5 cm | Brasil | 2015 | GLDAS × SAB | — | — | — | — | SAB − GLDAS +0,0043 m³/m³ (IC +0,0034 a +0,0057); só GLDAS −0,0085; só SAB −0,0038. Comum (mediana dos outros anos 0,0038; maior 0,0072): do lado do GLDAS (`pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md`) |

Total: 21 degraus registrados; nenhum vai para correção.
