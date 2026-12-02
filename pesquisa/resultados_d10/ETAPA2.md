# D10, etapa 2: degraus no histórico do SAB (8 variáveis medidas nas estações)

Protocolo `pesquisa/PROTOCOLO_D10_EMENDAS.md` (fixado em 30/11/2026). Rodado em 02/12/2026 17:24 UTC. D = SAB − referência (temperaturas, UR, VPD) ou ln(SAB ÷ referência) (radiação, vento, ETo, precipitação), sem o ciclo do ano. Famílias: S1 = estações automáticas do INMET; S2 = estações convencionais do INMET (BDMEP); F2 = TerraClimate; F5 = ERA5-Land. As estações entram no BR-DWGD: em 1961–2025 servem para achar degrau, não como régua independente. Valores com o degrau na unidade da variável (°C, p.p., kPa) ou em % (razões).

Fora desta etapa: as 11 variáveis sem estação, os pluviômetros da ANA (S3) e as famílias F1, F3, F4, F6 e F7.

## EA: 2026 (ERA5-Land calibrado) × os mesmos meses de 2021–2025 (BR-DWGD)

Δ = mediana das estações (IC 95%, 2.000 reamostragens). DADOS se |Δ| ≥ T com IC de um lado só nas duas redes.

| Variável | Região | S1: estações | S1: Δ | S2: estações | S2: Δ | Decisão |
|---|---|---|---|---|---|---|
| temperatura máxima do ar | Norte | 48 | +0.26 °C (+0.03 a +0.50) | 12 | -0.22 °C (-0.54 a +0.37) | inconclusivo |
| temperatura máxima do ar | Nordeste | 68 | -0.25 °C (-0.46 a -0.03) | 18 | +0.00 °C (-0.20 a +0.20) | sem degrau |
| temperatura máxima do ar | Centro-Oeste | 76 | +0.02 °C (-0.13 a +0.10) | 11 | -0.28 °C (-0.57 a -0.06) | inconclusivo |
| temperatura máxima do ar | Sudeste | 136 | +0.24 °C (+0.15 a +0.33) | 10 | -0.23 °C (-0.46 a +0.35) | inconclusivo |
| temperatura máxima do ar | Sul | 67 | -0.02 °C (-0.13 a +0.09) | 3 | +0.12 °C (-0.60 a +0.33) | inconclusivo |
| temperatura máxima do ar | Brasil | 395 | +0.09 °C (+0.01 a +0.13) | 54 | -0.12 °C (-0.29 a +0.12) | sem degrau |
| temperatura mínima do ar | Norte | 48 | +0.08 °C (-0.06 a +0.28) | 11 | -0.11 °C (-0.50 a +0.18) | inconclusivo |
| temperatura mínima do ar | Nordeste | 68 | -0.03 °C (-0.22 a +0.01) | 27 | -0.07 °C (-0.32 a +0.35) | sem degrau |
| temperatura mínima do ar | Centro-Oeste | 76 | -0.33 °C (-0.48 a -0.09) | 11 | -0.31 °C (-0.77 a -0.00) | inconclusivo |
| temperatura mínima do ar | Sudeste | 136 | -0.11 °C (-0.20 a +0.00) | 18 | -0.32 °C (-0.49 a -0.24) | sem degrau |
| temperatura mínima do ar | Sul | 68 | -0.03 °C (-0.17 a +0.08) | 4 | -0.28 °C (-0.74 a +0.19) | inconclusivo |
| temperatura mínima do ar | Brasil | 396 | -0.09 °C (-0.14 a -0.02) | 71 | -0.28 °C (-0.34 a -0.11) | sem degrau |
| umidade relativa do ar | Norte | 38 | -1.09 p.p. (-1.86 a -0.46) | 12 | -0.58 p.p. (-1.16 a +0.19) | inconclusivo |
| umidade relativa do ar | Nordeste | 56 | -2.06 p.p. (-3.51 a -1.44) | 19 | -3.28 p.p. (-4.43 a -2.05) | inconclusivo |
| umidade relativa do ar | Centro-Oeste | 73 | -0.94 p.p. (-1.61 a -0.09) | 10 | -0.43 p.p. (-1.74 a +0.43) | inconclusivo |
| umidade relativa do ar | Sudeste | 126 | -1.06 p.p. (-1.62 a -0.85) | 11 | -0.18 p.p. (-2.13 a +1.54) | inconclusivo |
| umidade relativa do ar | Sul | 59 | -2.27 p.p. (-3.40 a -1.79) | 3 | -0.36 p.p. (-3.32 a +3.27) | inconclusivo |
| umidade relativa do ar | Brasil | 352 | -1.47 p.p. (-1.75 a -1.07) | 55 | -1.07 p.p. (-2.05 a -0.56) | sem degrau |
| déficit de pressão de vapor | Norte | 38 | +0.04 kPa (+0.03 a +0.08) | 11 | +0.01 kPa (-0.01 a +0.08) | inconclusivo |
| déficit de pressão de vapor | Nordeste | 55 | +0.07 kPa (+0.03 a +0.13) | 14 | +0.16 kPa (+0.09 a +0.22) | inconclusivo |
| déficit de pressão de vapor | Centro-Oeste | 73 | +0.02 kPa (-0.01 a +0.04) | 10 | -0.01 kPa (-0.03 a +0.02) | inconclusivo |
| déficit de pressão de vapor | Sudeste | 125 | +0.05 kPa (+0.02 a +0.06) | 7 | +0.00 kPa (-0.07 a +0.10) | inconclusivo |
| déficit de pressão de vapor | Sul | 57 | +0.04 kPa (+0.02 a +0.06) | 3 | +0.01 kPa (-0.15 a +0.07) | inconclusivo |
| déficit de pressão de vapor | Brasil | 348 | +0.04 kPa (+0.03 a +0.05) | 45 | +0.03 kPa (+0.01 a +0.09) | sem degrau |
| radiação solar | Norte | 44 | +6.1% (+3.6 a +9.6%) | 9 | +4.7% (-0.2 a +6.8%) | inconclusivo |
| radiação solar | Nordeste | 61 | +4.6% (+3.3 a +5.7%) | 20 | +1.8% (+0.8 a +3.8%) | sem degrau |
| radiação solar | Centro-Oeste | 73 | +0.4% (+0.0 a +1.9%) | 5 | +0.7% (-2.7 a +4.9%) | inconclusivo |
| radiação solar | Sudeste | 129 | +0.5% (-0.4 a +1.7%) | 10 | -0.3% (-1.2 a +0.8%) | inconclusivo |
| radiação solar | Sul | 60 | +0.6% (-0.4 a +1.4%) | 3 | -1.3% (-1.6 a +3.6%) | inconclusivo |
| radiação solar | Brasil | 367 | +1.6% (+0.9 a +2.4%) | 47 | +1.2% (+0.0 a +2.6%) | sem degrau |
| velocidade do vento a 2 m | Norte | 45 | +8.7% (-0.3 a +14.4%) | 16 | +21.0% (+6.1 a +50.2%) | inconclusivo |
| velocidade do vento a 2 m | Nordeste | 59 | +20.5% (+16.2 a +29.2%) | 18 | +19.3% (+8.2 a +39.1%) | DADOS |
| velocidade do vento a 2 m | Centro-Oeste | 69 | -2.3% (-10.8 a +5.7%) | 8 | +17.5% (+2.2 a +63.8%) | inconclusivo |
| velocidade do vento a 2 m | Sudeste | 126 | -0.4% (-2.5 a +3.7%) | 13 | +5.8% (-2.1 a +21.8%) | inconclusivo |
| velocidade do vento a 2 m | Sul | 59 | -4.8% (-12.8 a -1.0%) | 3 | -3.4% (-10.3 a +7.7%) | inconclusivo |
| velocidade do vento a 2 m | Brasil | 358 | +3.3% (-0.3 a +5.0%) | 58 | +14.7% (+8.2 a +22.2%) | inconclusivo |
| evapotranspiração de referência | Norte | 28 | +5.2% (+2.5 a +9.9%) | 8 | +5.3% (+0.6 a +8.6%) | inconclusivo |
| evapotranspiração de referência | Nordeste | 41 | +5.1% (+3.3 a +9.0%) | 9 | +6.2% (+2.3 a +8.2%) | inconclusivo |
| evapotranspiração de referência | Centro-Oeste | 61 | -1.3% (-2.6 a +0.1%) | 4 | -1.7% (-4.2 a +9.1%) | inconclusivo |
| evapotranspiração de referência | Sudeste | 108 | -1.1% (-1.9 a -0.2%) | 5 | -2.3% (-6.8 a +5.8%) | inconclusivo |
| evapotranspiração de referência | Sul | 40 | -1.2% (-3.0 a +0.5%) | 2 | -4.1% (-6.5 a -1.7%) | inconclusivo |
| evapotranspiração de referência | Brasil | 278 | -0.2% (-1.0 a +1.5%) | 28 | +3.1% (-0.1 a +6.4%) | inconclusivo |
| precipitação | Norte | 19 | +6.7% (-22.7 a +57.5%) | 7 | -7.3% (-36.0 a +11.7%) | inconclusivo |
| precipitação | Nordeste | 28 | -18.4% (-46.4 a +7.2%) | 13 | +2.5% (-26.5 a +16.4%) | inconclusivo |
| precipitação | Centro-Oeste | 36 | -28.7% (-42.6 a -8.8%) | 8 | -11.2% (-41.8 a +19.3%) | inconclusivo |
| precipitação | Sudeste | 108 | -1.4% (-9.7 a +3.8%) | 14 | -11.6% (-26.6 a +2.2%) | inconclusivo |
| precipitação | Sul | 39 | +16.1% (+3.9 a +23.6%) | 2 | -7.5% (-18.2 a +4.7%) | inconclusivo |
| precipitação | Brasil | 230 | -2.1% (-7.9 a +3.2%) | 44 | -7.9% (-15.8 a +1.1%) | sem degrau |

## EC: quebras de data desconhecida (Pettitt + SNHT, α = 0,01, ± 12 meses)

Degrau = mediana das estações estáveis (≥ 6 anos de cada lado) de (5 anos depois − 5 anos antes). DADOS: |degrau| ≥ T com IC de um lado só em ≥ 2 famílias e as referências de grade entre si sem degrau (≤ T/2).

| Variável | Região | Data | Achada em | S1 | S2 | F2 | F5 | Decisão |
|---|---|---|---|---|---|---|---|---|
| temperatura máxima do ar | Nordeste | 1997-06 | F2 | — | +0.00 °C (+0.00 a +0.00) [94] | +0.19 °C (+0.16 a +0.24) [113] | +0.13 °C (+0.06 a +0.17) [111] | sem degrau |
| temperatura máxima do ar | Nordeste | 2009-01 | S2 | -0.01 °C (-0.07 a +0.15) [16] | +0.01 °C (+0.00 a +0.02) [93] | +0.16 °C (+0.13 a +0.23) [127] | +0.18 °C (+0.12 a +0.22) [124] | sem degrau |
| temperatura máxima do ar | Brasil | 1971-09 | F2 | — | -0.01 °C (-0.04 a -0.01) [212] | -0.38 °C (-0.45 a -0.30) [342] | -0.21 °C (-0.27 a -0.10) [325] | sem degrau |
| temperatura máxima do ar | Brasil | 1983-07 | F2 | — | +0.01 °C (+0.00 a +0.01) [290] | +0.26 °C (+0.22 a +0.33) [397] | +0.12 °C (+0.07 a +0.15) [382] | sem degrau |
| temperatura máxima do ar | Brasil | 1994-08 | F2 | — | +0.01 °C (+0.00 a +0.01) [309] | +0.23 °C (+0.18 a +0.30) [377] | +0.14 °C (+0.10 a +0.19) [364] | sem degrau |
| temperatura mínima do ar | Norte | 1973-01 | F2 | — | +0.01 °C (-0.00 a +0.14) [22] | +0.31 °C (+0.16 a +0.72) [38] | +0.16 °C (-0.06 a +0.49) [36] | sem degrau |
| temperatura mínima do ar | Norte | 1982-10 | F2 | — | -0.00 °C (-0.03 a +0.00) [43] | -0.26 °C (-0.47 a -0.07) [45] | -0.04 °C (-0.14 a +0.16) [43] | sem degrau |
| temperatura mínima do ar | Norte | 1997-08 | F2 | — | -0.00 °C (-0.01 a +0.00) [39] | +0.39 °C (+0.27 a +0.72) [43] | +0.27 °C (+0.06 a +0.52) [41] | sem degrau |
| temperatura mínima do ar | Norte | 2009-10 | F2 | +0.04 °C (-0.01 a +0.73) [3] | -0.00 °C (-0.01 a +0.00) [40] | -0.44 °C (-0.52 a -0.23) [47] | -0.07 °C (-0.18 a +0.06) [45] | sem degrau |
| temperatura mínima do ar | Nordeste | 1973-01 | F2 | — | +0.17 °C (+0.03 a +0.26) [54] | +0.61 °C (+0.43 a +0.71) [89] | +0.32 °C (+0.15 a +0.45) [86] | REFERÊNCIA |
| temperatura mínima do ar | Sudeste | 1972-11 | F2, F5 | — | +0.01 °C (+0.00 a +0.06) [81] | +0.49 °C (+0.43 a +0.64) [123] | +0.38 °C (+0.28 a +0.48) [114] | sem degrau |
| temperatura mínima do ar | Sudeste | 1984-01 | F2 | — | +0.00 °C (+0.00 a +0.01) [97] | -0.55 °C (-0.67 a -0.50) [143] | +0.01 °C (-0.04 a +0.06) [136] | REFERÊNCIA |
| temperatura mínima do ar | Sudeste | 2014-01 | F5 | +0.00 °C (+0.00 a +0.00) [104] | -0.00 °C (-0.00 a +0.00) [52] | -0.23 °C (-0.29 a -0.17) [170] | -0.15 °C (-0.24 a -0.12) [166] | sem degrau |
| temperatura mínima do ar | Brasil | 1973-01 | F2 | — | +0.02 °C (+0.01 a +0.07) [202] | +0.49 °C (+0.41 a +0.55) [329] | +0.32 °C (+0.26 a +0.40) [313] | sem degrau |
| temperatura mínima do ar | Brasil | 1982-08 | F2 | — | -0.00 °C (-0.01 a -0.00) [294] | -0.27 °C (-0.31 a -0.21) [399] | +0.05 °C (+0.01 a +0.10) [383] | sem degrau |
| umidade relativa do ar | Norte | 1968-05 | F2 | — | +0.91 p.p. (-0.77 a +1.93) [18] | +0.42 p.p. (-0.33 a +2.55) [39] | -1.83 p.p. (-2.51 a -1.08) [37] | sem degrau |
| umidade relativa do ar | Norte | 1982-11 | F2 | — | +0.33 p.p. (-1.07 a +0.67) [42] | -2.16 p.p. (-2.44 a -0.88) [45] | -2.40 p.p. (-2.87 a -1.78) [43] | sem degrau |
| umidade relativa do ar | Norte | 1988-09 | S2 | — | +0.57 p.p. (-0.20 a +1.49) [40] | +1.07 p.p. (+0.82 a +1.47) [44] | +2.13 p.p. (+1.43 a +2.79) [42] | sem degrau |
| umidade relativa do ar | Norte | 2001-11 | F2 | — | -0.39 p.p. (-0.76 a +0.11) [41] | -2.62 p.p. (-2.98 a -2.25) [44] | -1.26 p.p. (-1.74 a -0.59) [42] | sem degrau |
| umidade relativa do ar | Norte | 2008-09 | S2 | -0.14 p.p. (-0.84 a +0.18) [3] | -0.52 p.p. (-1.21 a -0.04) [40] | -0.30 p.p. (-1.12 a +0.16) [46] | -0.15 p.p. (-0.67 a +0.18) [44] | sem degrau |
| umidade relativa do ar | Norte | 2012-04 | F2 | +0.56 p.p. (-1.03 a +1.40) [11] | -0.54 p.p. (-1.27 a -0.11) [36] | -0.56 p.p. (-1.25 a -0.03) [52] | -0.59 p.p. (-0.94 a -0.20) [50] | sem degrau |
| umidade relativa do ar | Norte | 2019-01 | F2 | +0.14 p.p. (-0.13 a +0.87) [41] | +0.29 p.p. (-0.68 a +0.85) [26] | +3.79 p.p. (+3.56 a +4.23) [101] | +2.08 p.p. (+1.67 a +2.21) [97] | REFERÊNCIA |
| umidade relativa do ar | Nordeste | 2016-05 | S1 | +0.50 p.p. (-0.03 a +1.04) [117] | -0.91 p.p. (-1.57 a +0.42) [53] | +1.84 p.p. (+1.33 a +2.16) [210] | +0.28 p.p. (+0.00 a +0.59) [205] | sem degrau |
| umidade relativa do ar | Centro-Oeste | 1970-11 | F2 | — | -0.30 p.p. (-1.07 a +1.26) [13] | +2.51 p.p. (+0.38 a +3.65) [20] | +1.35 p.p. (-0.04 a +3.02) [20] | sem degrau |
| umidade relativa do ar | Centro-Oeste | 1999-01 | F2 | — | -0.35 p.p. (-1.52 a +0.21) [30] | -2.70 p.p. (-2.86 a -2.26) [37] | +1.13 p.p. (+0.96 a +1.31) [37] | sem degrau |
| umidade relativa do ar | Sudeste | 1997-07 | F2 | — | -0.27 p.p. (-0.58 a +0.03) [88] | -2.94 p.p. (-3.15 a -2.67) [125] | -0.55 p.p. (-0.73 a -0.39) [120] | sem degrau |
| umidade relativa do ar | Sudeste | 2014-08 | S1 | +0.48 p.p. (+0.25 a +0.88) [104] | -0.24 p.p. (-0.40 a +0.11) [34] | +1.48 p.p. (+1.25 a +1.65) [170] | +0.47 p.p. (+0.32 a +0.62) [166] | sem degrau |
| umidade relativa do ar | Brasil | 2016-05 | S1 | +0.21 p.p. (+0.06 a +0.33) [433] | -0.38 p.p. (-0.75 a +0.10) [146] | +1.82 p.p. (+1.42 a +2.05) [683] | +0.47 p.p. (+0.30 a +0.55) [662] | sem degrau |
| déficit de pressão de vapor | Norte | 2001-09 | F2 | — | +0.01 kPa (-0.02 a +0.03) [41] | +0.10 kPa (+0.09 a +0.12) [44] | +0.07 kPa (+0.04 a +0.09) [42] | REFERÊNCIA |
| déficit de pressão de vapor | Norte | 2016-01 | F2 | -0.01 kPa (-0.02 a +0.01) [47] | -0.01 kPa (-0.02 a +0.03) [30] | -0.13 kPa (-0.14 a -0.10) [96] | -0.01 kPa (-0.02 a +0.01) [92] | REFERÊNCIA |
| déficit de pressão de vapor | Nordeste | 2016-05 | S1 | -0.03 kPa (-0.04 a -0.00) [117] | +0.03 kPa (-0.02 a +0.05) [48] | -0.14 kPa (-0.15 a -0.12) [210] | -0.02 kPa (-0.03 a +0.00) [205] | REFERÊNCIA |
| déficit de pressão de vapor | Centro-Oeste | 1999-01 | F2 | — | +0.01 kPa (-0.01 a +0.05) [30] | +0.09 kPa (+0.07 a +0.11) [37] | -0.03 kPa (-0.04 a -0.02) [37] | sem degrau |
| déficit de pressão de vapor | Centro-Oeste | 2016-01 | F2 | +0.00 kPa (-0.01 a +0.02) [77] | +0.02 kPa (+0.01 a +0.06) [15] | -0.05 kPa (-0.06 a -0.03) [101] | -0.01 kPa (-0.02 a -0.00) [101] | sem degrau |
| déficit de pressão de vapor | Sudeste | 1997-07 | F2 | — | +0.01 kPa (-0.00 a +0.02) [88] | +0.09 kPa (+0.08 a +0.10) [125] | +0.03 kPa (+0.02 a +0.03) [120] | sem degrau |
| déficit de pressão de vapor | Sudeste | 2014-08 | S1 | -0.02 kPa (-0.03 a -0.01) [104] | +0.00 kPa (-0.00 a +0.01) [30] | -0.06 kPa (-0.06 a -0.05) [170] | -0.02 kPa (-0.03 a -0.01) [166] | sem degrau |
| déficit de pressão de vapor | Sudeste | 2016-01 | F2 | -0.01 kPa (-0.02 a -0.01) [107] | +0.01 kPa (-0.01 a +0.02) [23] | -0.13 kPa (-0.14 a -0.12) [161] | -0.02 kPa (-0.03 a -0.02) [157] | REFERÊNCIA |
| déficit de pressão de vapor | Brasil | 2016-05 | S1 | -0.01 kPa (-0.01 a -0.00) [432] | +0.02 kPa (-0.01 a +0.03) [130] | -0.10 kPa (-0.10 a -0.09) [683] | -0.02 kPa (-0.02 a -0.01) [662] | sem degrau |
| radiação solar | Norte | 1973-02 | F2 | — | +0.4% (-0.6 a +2.7%) [13] | -4.9% (-6.1 a -4.0%) [38] | -1.9% (-3.9 a +0.0%) [36] | REFERÊNCIA |
| radiação solar | Norte | 1998-12 | F2 | — | -0.4% (-0.7 a +0.7%) [39] | +6.9% (+3.9 a +8.6%) [44] | +4.5% (+3.8 a +5.5%) [42] | REFERÊNCIA |
| radiação solar | Norte | 2009-01 | S2 | — | -1.5% (-2.4 a -0.2%) [35] | -3.5% (-4.3 a -3.0%) [46] | -0.6% (-2.2 a +0.7%) [44] | sem degrau |
| radiação solar | Nordeste | 1977-01 | F2 | — | +0.3% (-0.7 a +0.9%) [42] | -5.1% (-5.6 a -4.2%) [95] | -1.9% (-2.5 a -1.4%) [92] | REFERÊNCIA |
| radiação solar | Nordeste | 2008-01 | S1 | +4.1% (-1.5 a +10.0%) [2] | -0.5% (-1.0 a +0.3%) [91] | +4.7% (+4.1 a +5.2%) [114] | +0.2% (-0.4 a +1.0%) [111] | sem degrau |
| radiação solar | Nordeste | 2009-09 | S2 | -0.4% (-0.6 a +15.9%) [3] | -1.1% (-1.6 a -0.4%) [91] | +1.4% (+0.6 a +2.0%) [132] | -0.3% (-0.7 a +0.1%) [129] | sem degrau |
| radiação solar | Centro-Oeste | 1975-11 | F2 | — | -0.9% (-2.8 a +1.0%) [9] | -7.1% (-8.0 a -4.1%) [22] | -0.9% (-2.0 a -0.1%) [22] | REFERÊNCIA |
| radiação solar | Centro-Oeste | 1991-02 | S2 | — | +0.4% (+0.1 a +1.8%) [16] | -0.4% (-1.4 a +0.7%) [38] | +0.0% (-0.6 a +0.4%) [38] | sem degrau |
| radiação solar | Centro-Oeste | 2006-09 | S2 | +1.2% (-0.7 a +4.7%) [4] | +0.9% (+0.6 a +1.8%) [25] | +4.2% (+3.1 a +4.9%) [40] | +1.5% (+0.9 a +1.9%) [40] | sem degrau |
| radiação solar | Sudeste | 1983-11 | S2 | — | -0.1% (-0.7 a +0.3%) [80] | -2.1% (-2.7 a -1.6%) [143] | -1.0% (-2.1 a -0.5%) [136] | sem degrau |
| radiação solar | Sudeste | 1992-04 | S2 | — | +0.1% (-0.4 a +1.1%) [76] | -0.1% (-0.6 a +0.7%) [132] | -1.1% (-1.4 a -0.5%) [126] | sem degrau |
| radiação solar | Sudeste | 2006-07 | S2 | +3.3% (+1.1 a +5.6%) [2] | +1.2% (+0.6 a +2.1%) [58] | +2.5% (+2.1 a +3.6%) [100] | +1.9% (+1.4 a +2.6%) [97] | sem degrau |
| radiação solar | Sul | 1977-01 | F5 | — | -0.1% (-0.5 a +1.0%) [32] | -1.9% (-3.0 a -1.5%) [62] | -2.9% (-3.1 a -2.6%) [59] | sem degrau |
| radiação solar | Brasil | 1977-11 | F2 | — | -0.0% (-0.5 a +0.5%) [185] | -3.3% (-3.7 a -2.9%) [347] | -2.3% (-2.6 a -1.8%) [330] | sem degrau |
| velocidade do vento a 2 m | Norte | 1968-10 | F2 | — | -4.2% (-18.0 a +13.0%) [23] | -14.8% (-19.9 a +3.0%) [39] | +13.6% (+5.7 a +27.1%) [37] | REFERÊNCIA |
| velocidade do vento a 2 m | Norte | 1983-04 | S2 | — | +2.9% (-3.2 a +9.2%) [43] | +0.1% (-2.6 a +4.3%) [45] | -1.0% (-4.7 a +2.6%) [43] | sem degrau |
| velocidade do vento a 2 m | Norte | 1994-05 | F5 | — | +0.1% (-5.9 a +7.8%) [38] | -12.3% (-17.9 a -5.2%) [43] | -15.0% (-18.0 a -7.2%) [41] | DADOS |
| velocidade do vento a 2 m | Norte | 2000-12 | F2 | — | +1.4% (-5.2 a +3.5%) [40] | -11.2% (-18.9 a -4.9%) [44] | -0.1% (-6.0 a +3.7%) [42] | REFERÊNCIA |
| velocidade do vento a 2 m | Norte | 2003-12 | S2 | — | -0.5% (-5.7 a +5.3%) [40] | -5.1% (-10.1 a -0.4%) [44] | -0.6% (-2.8 a +2.9%) [42] | sem degrau |
| velocidade do vento a 2 m | Nordeste | 1973-01 | F2, F5 | — | +1.3% (-10.6 a +14.3%) [53] | +59.0% (+52.9 a +71.0%) [89] | +40.9% (+37.3 a +48.2%) [86] | inconclusivo |
| velocidade do vento a 2 m | Nordeste | 2009-12 | F5 | +1.7% (-0.7 a +12.4%) [16] | +0.4% (-2.7 a +3.3%) [86] | -12.5% (-14.3 a -10.8%) [132] | -7.8% (-9.4 a -5.6%) [129] | REFERÊNCIA |
| velocidade do vento a 2 m | Nordeste | 2011-04 | F2 | +1.6% (-3.3 a +5.7%) [21] | +0.3% (-1.6 a +2.1%) [70] | -14.8% (-17.3 a -13.2%) [129] | -7.9% (-9.3 a -6.1%) [126] | REFERÊNCIA |
| velocidade do vento a 2 m | Centro-Oeste | 2000-10 | F5 | — | +7.3% (-4.1 a +14.0%) [26] | +12.4% (+7.0 a +19.5%) [37] | +15.5% (+10.8 a +22.4%) [37] | DADOS |
| velocidade do vento a 2 m | Centro-Oeste | 2009-11 | F5 | +4.3% (-17.2 a +17.3%) [13] | +0.7% (-7.3 a +14.0%) [25] | -7.7% (-12.4 a -0.9%) [47] | -9.1% (-13.6 a +0.1%) [47] | sem degrau |
| velocidade do vento a 2 m | Centro-Oeste | 2017-03 | S1 | +9.6% (+2.7 a +14.5%) [80] | +4.0% (-5.4 a +9.8%) [14] | +1.8% (-0.3 a +3.8%) [104] | +0.4% (-1.7 a +1.6%) [104] | sem degrau |
| velocidade do vento a 2 m | Sudeste | 1967-11 | S2, F2 | — | +2.7% (-1.2 a +9.9%) [80] | +21.0% (+13.0 a +26.4%) [127] | +7.8% (+3.1 a +15.9%) [120] | REFERÊNCIA |
| velocidade do vento a 2 m | Sudeste | 1977-06 | S2 | — | +6.1% (-2.7 a +16.2%) [69] | +5.8% (+2.5 a +7.6%) [122] | +4.9% (+1.0 a +7.5%) [113] | sem degrau |
| velocidade do vento a 2 m | Sudeste | 1994-03 | S2, F2 | — | -4.1% (-6.2 a +1.7%) [73] | -7.5% (-9.0 a -5.8%) [129] | -3.0% (-5.3 a -1.7%) [124] | sem degrau |
| velocidade do vento a 2 m | Sudeste | 2006-09 | S2 | +24.6% (-8.2 a +69.3%) [2] | +10.7% (+6.1 a +22.0%) [65] | +7.5% (+2.9 a +10.1%) [100] | +9.8% (+6.9 a +13.0%) [97] | REFERÊNCIA |
| velocidade do vento a 2 m | Sul | 1969-10 | F5 | — | +9.4% (+1.0 a +24.4%) [48] | +17.3% (+10.1 a +21.0%) [70] | +17.8% (+11.7 a +23.9%) [67] | DADOS |
| velocidade do vento a 2 m | Sul | 1979-01 | F5 | — | +1.6% (-7.1 a +15.9%) [38] | +2.7% (+0.4 a +5.7%) [59] | -5.0% (-8.5 a -3.1%) [56] | sem degrau |
| velocidade do vento a 2 m | Sul | 1986-02 | F5 | — | -1.6% (-5.9 a +4.5%) [31] | -13.1% (-16.9 a -11.2%) [52] | -14.1% (-17.5 a -12.3%) [49] | DADOS |
| velocidade do vento a 2 m | Sul | 2006-01 | S2, F5 | +11.1% (+11.1 a +11.1%) [1] | +14.7% (+9.5 a +32.0%) [37] | +8.4% (+4.6 a +16.5%) [48] | +10.6% (+6.7 a +19.6%) [45] | DADOS |
| evapotranspiração de referência | Norte | 1998-12 | F2 | — | -0.3% (-1.3 a +0.1%) [37] | +5.6% (+4.0 a +8.0%) [44] | — | REFERÊNCIA |
| evapotranspiração de referência | Nordeste | 2017-01 | F2 | -0.5% (-1.1 a +0.2%) [99] | -0.9% (-2.0 a +0.9%) [25] | -4.0% (-4.6 a -3.2%) [196] | — | sem degrau |
| evapotranspiração de referência | Centro-Oeste | 1971-05 | F2 | — | -1.4% (-4.7 a +2.4%) [6] | -4.0% (-5.5 a -3.5%) [20] | — | inconclusivo |
| evapotranspiração de referência | Centro-Oeste | 2016-10 | S1 | +0.7% (-0.5 a +2.2%) [74] | +1.6% (-0.2 a +2.0%) [9] | -1.5% (-1.8 a -1.0%) [104] | — | sem degrau |
| evapotranspiração de referência | Sudeste | 1976-01 | S2 | — | +1.2% (-0.5 a +2.1%) [49] | -1.7% (-2.9 a -1.4%) [114] | — | sem degrau |
| evapotranspiração de referência | Sudeste | 1985-02 | S2 | — | -1.0% (-2.5 a +0.4%) [55] | +1.2% (+0.8 a +1.5%) [149] | — | sem degrau |
| evapotranspiração de referência | Sudeste | 2006-11 | S2 | +3.1% (+1.9 a +4.3%) [2] | +0.8% (-0.1 a +2.4%) [50] | +2.9% (+1.7 a +3.4%) [100] | — | sem degrau |
| precipitação | Nordeste | 1987-11 | S2 | — | -5.0% (-8.2 a -2.0%) [84] | +1.9% (-1.9 a +4.7%) [116] | -0.2% (-6.4 a +2.2%) [113] | REFERÊNCIA |
| precipitação | Brasil | 1979-07 | F2 | — | +0.1% (-1.2 a +2.0%) [248] | +4.4% (+1.6 a +6.1%) [355] | -6.3% (-8.3 a -3.2%) [338] | REFERÊNCIA |
| precipitação | Brasil | 1994-03 | F2 | — | +0.4% (-1.3 a +2.5%) [296] | -8.9% (-10.4 a -5.5%) [377] | -6.8% (-8.4 a -3.7%) [364] | inconclusivo |
| precipitação | Brasil | 2019-01 | F2 | -0.2% (-2.6 a +2.0%) [292] | -0.5% (-2.6 a +2.5%) [96] | +24.6% (+21.1 a +27.8%) [643] | +12.8% (+9.6 a +15.8%) [628] | inconclusivo |

## Correção (seção 7) e validação cruzada, só para DADOS

| Variável | Região | Data | Família | Degrau na metade que confere: antes → depois | r das anomalias: antes → depois | Aprovada |
|---|---|---|---|---|---|---|
| velocidade do vento a 2 m | Norte | 1994-05 | S2 | +0.1% → +0.4% | 0.571 → 0.570 | sim |
| velocidade do vento a 2 m | Centro-Oeste | 2000-10 | S2 | +10.3% → +7.2% | 0.495 → 0.501 | sim |
| velocidade do vento a 2 m | Sul | 1969-10 | S2 | +9.0% → +2.6% | 0.487 → 0.505 | sim |
| velocidade do vento a 2 m | Sul | 1986-02 | S2 | +0.1% → +1.9% | 0.487 → 0.465 | não |
| velocidade do vento a 2 m | Sul | 2006-01 | S2 | +14.7% → +1.6% | 0.487 → 0.542 | sim |

## Decisão (seção 6, fixada antes)

**5 degrau(s) de DADOS** nas quebras de data desconhecida; as correções aprovadas vão ao responsável como proposta (correção na leitura, K16). Já decidido e não reaberto: a precipitação de 2020–2025 (D1) e o histórico sem degrau em 2020 nas automáticas (D6-H), salvo família nova marcando DADOS.
