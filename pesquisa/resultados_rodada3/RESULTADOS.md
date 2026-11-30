# Resultados: previsão estendida de chuva e temperatura

Protocolo: `pesquisa/PROTOCOLO.md`. 989 pontos classe A. Treino 1982-2010; teste 2011 em diante. MSESS > 0 = melhor que a média histórica; acerto de tercil: 33% = acaso.

## 1. Quantas células têm previsão aprovada (5 regiões x 4 estações = 20 por linha)

| Variável | Alvo | Aprovadas | Métodos escolhidos nas aprovadas |
|---|---|---|---|
| Amplitude térmica (°C) | M2 (dias ~31-60) | 13 de 20 | ENS (6), R1 (3), R2 (3), P1 (1) |
| Amplitude térmica (°C) | M3 (dias ~61-90) | 8 de 20 | R1 (3), R2 (3), ENS (2) |
| Amplitude térmica (°C) | Q1 (dias ~16-31) | 15 de 20 | R2 (7), ENS (5), P1 (3) |
| Chuva efetiva (mm) | M2 (dias ~31-60) | 2 de 20 | ENS_raiz (2) |
| Chuva efetiva (mm) | M3 (dias ~61-90) | 2 de 20 | R2 (1), ENS_raiz (1) |
| Chuva efetiva (mm) | Q1 (dias ~16-31) | 2 de 20 | ENS_raiz (1), R2 (1) |
| Déficit hídrico (mm) | M2 (dias ~31-60) | 7 de 20 | R2 (2), R1t (2), ENS (2), R2t (1) |
| Déficit hídrico (mm) | M3 (dias ~61-90) | 6 de 20 | R1t (2), R2 (2), R1 (1), ENS (1) |
| Déficit hídrico (mm) | Q1 (dias ~16-31) | 12 de 20 | R2 (5), ENS (3), R2t (2), P1 (1), R1t (1) |
| ETo (mm) | M2 (dias ~31-60) | 6 de 20 | R1 (2), R2t (1), R1t (1), ENS (1), E2 (1) |
| ETo (mm) | M3 (dias ~61-90) | 6 de 20 | R1t (2), R1 (2), ENS (2) |
| ETo (mm) | Q1 (dias ~16-31) | 7 de 20 | ENS (2), R2 (2), P1t (1), P1 (1), R2t (1) |
| ET real (mm) | M2 (dias ~31-60) | 7 de 20 | R1 (3), ENS (2), R2 (1), R1t (1) |
| ET real (mm) | M3 (dias ~61-90) | 5 de 20 | R2 (2), R1 (2), R1t (1) |
| ET real (mm) | Q1 (dias ~16-31) | 10 de 20 | ENS (3), R1 (2), P1 (2), R1t (1), R2 (1), P1t (1) |
| Radiação (MJ/m²/dia) | M2 (dias ~31-60) | 2 de 20 | R2t (1), E2 (1) |
| Radiação (MJ/m²/dia) | M3 (dias ~61-90) | 2 de 20 | ENSt (1), E2 (1) |
| Radiação (MJ/m²/dia) | Q1 (dias ~16-31) | 5 de 20 | C1 (1), R2 (1), R2t (1), E2t (1), E2 (1) |
| Escoamento subsuperficial (mm) | M2 (dias ~31-60) | 6 de 20 | P1t (1), R1_raiz (1), P1 (1), R1t_raiz (1), P1_raiz (1), R2_raiz (1) |
| Escoamento subsuperficial (mm) | M3 (dias ~61-90) | 5 de 20 | R1_raiz (3), P1t_raiz (1), P1_raiz (1) |
| Escoamento subsuperficial (mm) | Q1 (dias ~16-31) | 10 de 20 | P1_raiz (4), P1t (2), ENS_raiz (1), R1t (1), R1_raiz (1), R2_raiz (1) |
| Escoamento superficial (mm) | M2 (dias ~31-60) | 3 de 20 | C1_raiz (2), E2_raiz (1) |
| Escoamento superficial (mm) | M3 (dias ~61-90) | 2 de 20 | R1t_raiz (1), C1_raiz (1) |
| Escoamento superficial (mm) | Q1 (dias ~16-31) | 2 de 20 | C1_raiz (1), R1t_raiz (1) |
| Umidade do solo 0-100 cm (m³/m³) | M2 (dias ~31-60) | 13 de 20 | P1 (5), R1 (4), ENS (2), E2 (1), R1t (1) |
| Umidade do solo 0-100 cm (m³/m³) | M3 (dias ~61-90) | 10 de 20 | R1 (4), ENSt (2), ENS (2), E2 (1), P1 (1) |
| Umidade do solo 0-100 cm (m³/m³) | Q1 (dias ~16-31) | 17 de 20 | P1 (7), R2 (6), P1t (2), ENS (1), R1 (1) |
| Umidade do solo 0-5 cm (m³/m³) | M2 (dias ~31-60) | 7 de 20 | R1t (4), R1 (2), E2 (1) |
| Umidade do solo 0-5 cm (m³/m³) | M3 (dias ~61-90) | 5 de 20 | R1t (4), R1 (1) |
| Umidade do solo 0-5 cm (m³/m³) | Q1 (dias ~16-31) | 8 de 20 | R1t (3), ENS (3), R1 (1), R2 (1) |
| Temperatura da folha (°C) | M2 (dias ~31-60) | 14 de 20 | E2t (4), R1t (2), C1 (2), R2t (2), R2 (2), ENS (1), ENSt (1) |
| Temperatura da folha (°C) | M3 (dias ~61-90) | 14 de 20 | E2t (5), R1t (2), ENSt (2), ENS (2), C1 (1), R2 (1), R2t (1) |
| Temperatura da folha (°C) | Q1 (dias ~16-31) | 17 de 20 | ENSt (5), R2t (4), E2t (3), R2 (3), ENS (2) |
| Transpiração (mm) | M2 (dias ~31-60) | 9 de 20 | ENS (5), R2 (1), P1 (1), R1t (1), R1 (1) |
| Transpiração (mm) | M3 (dias ~61-90) | 3 de 20 | P1 (1), R1 (1), ENS (1) |
| Transpiração (mm) | Q1 (dias ~16-31) | 11 de 20 | ENS (3), P1 (3), R2 (2), R1t (1), R1 (1), ENSt (1) |
| Temperatura do solo (°C) | M2 (dias ~31-60) | 14 de 20 | E2t (4), R2t (3), R1t (2), R1 (2), C1 (1), ENS (1), ENSt (1) |
| Temperatura do solo (°C) | M3 (dias ~61-90) | 14 de 20 | E2t (5), R1t (2), ENSt (2), ENS (2), C1 (1), R2 (1), R2t (1) |
| Temperatura do solo (°C) | Q1 (dias ~16-31) | 17 de 20 | ENSt (6), R2t (4), R2 (3), ENS (2), E2t (2) |
| Vento (m/s) | M2 (dias ~31-60) | 20 de 20 | P1 (11), R2 (8), ENS (1) |
| Vento (m/s) | M3 (dias ~61-90) | 20 de 20 | R2 (11), P1 (9) |
| Vento (m/s) | Q1 (dias ~16-31) | 20 de 20 | R2 (12), P1 (7), ENS (1) |
| Umidade relativa (%) | M2 (dias ~31-60) | 14 de 20 | ENS (5), R1 (5), R2 (2), P1 (2) |
| Umidade relativa (%) | M3 (dias ~61-90) | 9 de 20 | R1 (4), ENS (3), R2 (1), P1 (1) |
| Umidade relativa (%) | Q1 (dias ~16-31) | 13 de 20 | P1 (5), ENS (4), R2 (4) |
| VPD (kPa) | M2 (dias ~31-60) | 13 de 20 | R2 (4), R1 (4), ENS (3), P1 (2) |
| VPD (kPa) | M3 (dias ~61-90) | 9 de 20 | R1 (7), R2 (1), ENS (1) |
| VPD (kPa) | Q1 (dias ~16-31) | 16 de 20 | R2 (9), ENS (7) |

## 2. Paraná: método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Amplitude térmica (°C) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 26% | +0.03 | sem sinal: média histórica |
| Amplitude térmica (°C) | M2 | JJA | R2 | +0.02 (-0.05 a +0.09) | 37% | +0.01 | sem sinal: média histórica |
| Amplitude térmica (°C) | M2 | MAM | E2 | -0.04 (-0.14 a +0.05) | 28% | -0.03 | sem sinal: média histórica |
| Amplitude térmica (°C) | M2 | SON | ENS | +0.06 (-0.03 a +0.15) | 34% | +0.05 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | DJF | R2 | -0.09 (-0.21 a +0.05) | 32% | -0.04 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | JJA | ENS | -0.03 (-0.11 a +0.06) | 37% | -0.01 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | MAM | E2 | -0.05 (-0.13 a +0.03) | 28% | -0.02 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | SON | ENS | +0.03 (-0.04 a +0.09) | 31% | +0.03 | sem sinal: média histórica |
| Amplitude térmica (°C) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 28% | +0.03 | sem sinal: média histórica |
| Amplitude térmica (°C) | Q1 | JJA | R2 | +0.07 (+0.01 a +0.13) | 39% | +0.06 | R2 |
| Amplitude térmica (°C) | Q1 | MAM | E1 | +0.01 (-0.08 a +0.10) | 31% | +0.01 | sem sinal: média histórica |
| Amplitude térmica (°C) | Q1 | SON | R2 | +0.07 (-0.07 a +0.20) | 38% | +0.06 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 31% | +0.00 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | JJA | R2_raiz | -0.03 (-0.12 a +0.05) | 32% | -0.05 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | MAM | E2_raiz | +0.01 (-0.10 a +0.15) | 35% | +0.01 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | SON | E2_raiz | +0.02 (-0.06 a +0.08) | 34% | +0.03 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | DJF | R2_raiz | -0.07 (-0.18 a +0.04) | 30% | -0.05 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | JJA | R1_raiz | +0.01 (-0.05 a +0.05) | 33% | -0.00 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | MAM | E2_raiz | -0.00 (-0.06 a +0.08) | 34% | -0.01 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | SON | E2_raiz | +0.02 (-0.06 a +0.08) | 36% | +0.01 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 29% | +0.00 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | JJA | R1_raiz | -0.02 (-0.04 a +0.02) | 35% | -0.04 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | MAM | E2_raiz | +0.02 (-0.04 a +0.11) | 36% | +0.02 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | SON | R2_raiz | +0.01 (-0.07 a +0.07) | 37% | -0.01 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | DJF | R1 | +0.07 (-0.03 a +0.17) | 35% | -0.01 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | JJA | R2 | +0.26 (+0.01 a +0.42) | 50% | +0.22 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | MAM | ENS | +0.06 (+0.00 a +0.09) | 36% | +0.05 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | SON | ENS | +0.17 (+0.08 a +0.28) | 47% | +0.19 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | DJF | R1 | +0.05 (-0.08 a +0.14) | 35% | -0.02 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | JJA | R2 | +0.18 (-0.09 a +0.37) | 48% | +0.17 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | MAM | E2 | +0.04 (-0.05 a +0.15) | 38% | +0.07 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | SON | ENS | +0.14 (+0.08 a +0.19) | 43% | +0.12 | sem sinal: média histórica |
| Déficit hídrico (mm) | Q1 | DJF | ENS | +0.08 (-0.02 a +0.12) | 37% | +0.03 | sem sinal: média histórica |
| Déficit hídrico (mm) | Q1 | JJA | R2 | +0.31 (+0.12 a +0.43) | 50% | +0.19 | R2 |
| Déficit hídrico (mm) | Q1 | MAM | ENS | +0.15 (+0.02 a +0.19) | 38% | +0.05 | ENS |
| Déficit hídrico (mm) | Q1 | SON | R2 | +0.30 (+0.19 a +0.40) | 53% | +0.25 | R2 |
| ETo (mm) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 25% | +0.02 | sem sinal: média histórica |
| ETo (mm) | M2 | JJA | R2 | +0.16 (-0.05 a +0.31) | 38% | +0.09 | sem sinal: média histórica |
| ETo (mm) | M2 | MAM | ENS | +0.06 (-0.03 a +0.12) | 32% | +0.05 | sem sinal: média histórica |
| ETo (mm) | M2 | SON | E2 | +0.13 (+0.04 a +0.21) | 36% | +0.10 | E2 |
| ETo (mm) | M3 | DJF | R2 | +0.01 (-0.13 a +0.14) | 34% | -0.01 | sem sinal: média histórica |
| ETo (mm) | M3 | JJA | R1 | +0.10 (-0.04 a +0.20) | 34% | +0.03 | sem sinal: média histórica |
| ETo (mm) | M3 | MAM | ENS | +0.08 (+0.03 a +0.13) | 31% | +0.09 | sem sinal: média histórica |
| ETo (mm) | M3 | SON | E2 | +0.09 (+0.02 a +0.17) | 32% | +0.07 | sem sinal: média histórica |
| ETo (mm) | Q1 | DJF | ENS | +0.04 (-0.03 a +0.10) | 28% | +0.04 | sem sinal: média histórica |
| ETo (mm) | Q1 | JJA | R2 | +0.30 (+0.13 a +0.42) | 45% | +0.17 | R2 |
| ETo (mm) | Q1 | MAM | ENS | +0.03 (-0.10 a +0.14) | 33% | +0.02 | sem sinal: média histórica |
| ETo (mm) | Q1 | SON | R2 | +0.13 (+0.04 a +0.21) | 36% | +0.11 | sem sinal: média histórica |
| ET real (mm) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 27% | +0.01 | sem sinal: média histórica |
| ET real (mm) | M2 | JJA | R1 | +0.04 (-0.06 a +0.11) | 33% | +0.02 | sem sinal: média histórica |
| ET real (mm) | M2 | MAM | ENS | -0.03 (-0.09 a +0.02) | 31% | -0.01 | sem sinal: média histórica |
| ET real (mm) | M2 | SON | C0 | +0.00 (+0.00 a +0.00) | 28% | +0.01 | sem sinal: média histórica |
| ET real (mm) | M3 | DJF | ENS | -0.01 (-0.08 a +0.04) | 29% | -0.01 | sem sinal: média histórica |
| ET real (mm) | M3 | JJA | ENS | +0.03 (-0.01 a +0.07) | 29% | +0.02 | sem sinal: média histórica |
| ET real (mm) | M3 | MAM | C0 | +0.00 (+0.00 a +0.00) | 29% | +0.01 | sem sinal: média histórica |
| ET real (mm) | M3 | SON | C0 | +0.00 (+0.00 a +0.00) | 27% | +0.01 | sem sinal: média histórica |
| ET real (mm) | Q1 | DJF | R2 | -0.04 (-0.09 a +0.02) | 29% | -0.02 | sem sinal: média histórica |
| ET real (mm) | Q1 | JJA | ENS | +0.06 (+0.01 a +0.10) | 30% | +0.04 | sem sinal: média histórica |
| ET real (mm) | Q1 | MAM | C0 | +0.00 (+0.00 a +0.00) | 29% | +0.00 | sem sinal: média histórica |
| ET real (mm) | Q1 | SON | ENS | +0.04 (+0.00 a +0.08) | 28% | +0.03 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 24% | +0.02 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | JJA | R2 | -0.05 (-0.18 a +0.09) | 32% | -0.05 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | MAM | E2 | +0.06 (-0.04 a +0.16) | 31% | +0.04 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | SON | E2 | +0.17 (+0.04 a +0.25) | 38% | +0.12 | E2 |
| Radiação (MJ/m²/dia) | M3 | DJF | R2 | -0.01 (-0.05 a +0.03) | 26% | +0.00 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | JJA | E2 | -0.02 (-0.17 a +0.10) | 28% | -0.02 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | MAM | E2 | +0.02 (-0.03 a +0.08) | 27% | +0.01 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | SON | E2 | +0.11 (+0.01 a +0.19) | 33% | +0.07 | E2 |
| Radiação (MJ/m²/dia) | Q1 | DJF | R1 | +0.00 (-0.05 a +0.06) | 25% | +0.01 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | JJA | R2 | +0.05 (-0.04 a +0.14) | 30% | +0.02 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | MAM | E1 | +0.06 (-0.02 a +0.13) | 33% | +0.04 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | SON | E2 | +0.12 (+0.02 a +0.22) | 32% | +0.07 | E2 |
| Escoamento subsuperficial (mm) | M2 | DJF | ENS_raiz | +0.32 (+0.15 a +0.48) | 28% | +0.04 | ENS_raiz |
| Escoamento subsuperficial (mm) | M2 | JJA | R1_raiz | +0.22 (-0.02 a +0.50) | 34% | +0.05 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M2 | MAM | E2_raiz | +0.01 (-0.22 a +0.36) | 31% | -0.07 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M2 | SON | R2_raiz | +0.36 (+0.18 a +0.59) | 41% | +0.09 | R2_raiz |
| Escoamento subsuperficial (mm) | M3 | DJF | R1_raiz | +0.25 (+0.01 a +0.44) | 32% | +0.00 | R1_raiz |
| Escoamento subsuperficial (mm) | M3 | JJA | R1_raiz | +0.13 (-0.13 a +0.33) | 29% | -0.08 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M3 | MAM | E2_raiz | +0.02 (-0.16 a +0.34) | 28% | -0.06 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M3 | SON | R1_raiz | +0.27 (+0.20 a +0.46) | 32% | +0.03 | R1_raiz |
| Escoamento subsuperficial (mm) | Q1 | DJF | ENS_raiz | +0.34 (+0.24 a +0.44) | 32% | +0.09 | ENS_raiz |
| Escoamento subsuperficial (mm) | Q1 | JJA | R1_raiz | +0.14 (-0.01 a +0.51) | 41% | +0.15 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | Q1 | MAM | R1_raiz | +0.37 (+0.15 a +0.60) | 41% | +0.13 | R1_raiz |
| Escoamento subsuperficial (mm) | Q1 | SON | R2_raiz | +0.47 (+0.27 a +0.69) | 47% | +0.17 | R2_raiz |
| Escoamento superficial (mm) | M2 | DJF | ENS_raiz | -0.00 (-0.03 a +0.02) | 29% | -0.04 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | JJA | R2_raiz | +0.00 (-0.14 a +0.11) | 29% | -0.12 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | MAM | E2_raiz | -0.01 (-0.19 a +0.19) | 36% | -0.04 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | SON | E2_raiz | +0.12 (+0.01 a +0.19) | 36% | +0.01 | E2_raiz |
| Escoamento superficial (mm) | M3 | DJF | E2_raiz | -0.03 (-0.19 a +0.11) | 30% | -0.06 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | JJA | R2_raiz | -0.11 (-0.22 a -0.01) | 33% | -0.14 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | MAM | E2_raiz | +0.00 (-0.11 a +0.13) | 33% | -0.07 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | SON | E2_raiz | +0.11 (-0.03 a +0.19) | 33% | -0.01 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | DJF | R1_raiz | -0.01 (-0.03 a +0.01) | 29% | -0.04 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | JJA | R1_raiz | +0.02 (-0.01 a +0.08) | 28% | -0.17 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | MAM | E2_raiz | +0.03 (-0.08 a +0.16) | 34% | -0.04 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | SON | R2_raiz | -0.01 (-0.08 a +0.04) | 35% | -0.10 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | DJF | P1 | +0.12 (+0.04 a +0.17) | 39% | +0.10 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | JJA | R2 | +0.16 (-0.04 a +0.27) | 42% | +0.08 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | MAM | ENS | +0.18 (+0.08 a +0.23) | 42% | +0.12 | ENS |
| Umidade do solo 0-100 cm (m³/m³) | M2 | SON | R1 | +0.14 (-0.03 a +0.27) | 40% | +0.11 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | DJF | ENS | +0.02 (-0.04 a +0.08) | 36% | +0.07 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | JJA | R2 | -0.05 (-0.27 a +0.09) | 35% | -0.03 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | MAM | E2 | +0.05 (-0.10 a +0.20) | 39% | +0.08 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | SON | E2 | +0.11 (-0.02 a +0.23) | 38% | +0.13 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | DJF | P1 | +0.27 (+0.11 a +0.38) | 47% | +0.16 | P1 |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | JJA | R2 | +0.25 (-0.03 a +0.43) | 44% | +0.11 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | MAM | P1 | +0.40 (+0.14 a +0.53) | 51% | +0.21 | P1 |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | SON | R2 | +0.34 (+0.09 a +0.48) | 53% | +0.20 | R2 |
| Umidade do solo 0-5 cm (m³/m³) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 39% | +0.08 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | JJA | R2 | +0.00 (-0.23 a +0.14) | 41% | +0.06 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | MAM | E2 | +0.04 (-0.14 a +0.16) | 42% | +0.03 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | SON | E2 | +0.12 (+0.01 a +0.21) | 41% | +0.13 | E2 |
| Umidade do solo 0-5 cm (m³/m³) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 41% | +0.07 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M3 | JJA | R2 | -0.07 (-0.32 a +0.07) | 41% | -0.02 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M3 | MAM | E2 | +0.06 (-0.08 a +0.20) | 41% | +0.07 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M3 | SON | E2 | +0.09 (+0.01 a +0.20) | 41% | +0.15 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 37% | +0.06 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | JJA | R2 | +0.05 (-0.13 a +0.17) | 45% | +0.08 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | MAM | ENS | +0.09 (-0.05 a +0.17) | 39% | +0.03 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | SON | R2 | +0.03 (-0.11 a +0.15) | 37% | +0.06 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 30% | +0.02 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | JJA | E1 | -0.06 (-0.22 a +0.03) | 32% | -0.02 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | MAM | C0 | +0.00 (+0.00 a +0.00) | 36% | +0.03 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | SON | ENS | +0.05 (+0.00 a +0.11) | 33% | +0.08 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 34% | +0.03 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | JJA | E1 | +0.01 (-0.07 a +0.06) | 28% | +0.03 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | MAM | C0 | +0.00 (+0.00 a +0.00) | 35% | +0.02 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | SON | C0 | +0.00 (+0.00 a +0.00) | 30% | +0.03 | sem sinal: média histórica |
| Temperatura da folha (°C) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 26% | +0.02 | sem sinal: média histórica |
| Temperatura da folha (°C) | Q1 | JJA | C0 | +0.00 (+0.00 a +0.00) | 33% | -0.01 | sem sinal: média histórica |
| Temperatura da folha (°C) | Q1 | MAM | E1 | -0.13 (-0.25 a -0.03) | 38% | -0.08 | sem sinal: média histórica |
| Temperatura da folha (°C) | Q1 | SON | R2 | +0.15 (+0.08 a +0.22) | 36% | +0.14 | R2 |
| Transpiração (mm) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 25% | +0.02 | sem sinal: média histórica |
| Transpiração (mm) | M2 | JJA | R2 | -0.03 (-0.13 a +0.06) | 34% | -0.03 | sem sinal: média histórica |
| Transpiração (mm) | M2 | MAM | C0 | +0.00 (+0.00 a +0.00) | 34% | +0.00 | sem sinal: média histórica |
| Transpiração (mm) | M2 | SON | C0 | +0.00 (+0.00 a +0.00) | 27% | +0.01 | sem sinal: média histórica |
| Transpiração (mm) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 28% | +0.00 | sem sinal: média histórica |
| Transpiração (mm) | M3 | JJA | ENS | +0.03 (-0.00 a +0.05) | 30% | +0.01 | sem sinal: média histórica |
| Transpiração (mm) | M3 | MAM | C0 | +0.00 (+0.00 a +0.00) | 33% | +0.00 | sem sinal: média histórica |
| Transpiração (mm) | M3 | SON | ENS | +0.02 (-0.02 a +0.05) | 28% | +0.02 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 29% | +0.01 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | JJA | ENS | +0.07 (+0.04 a +0.10) | 34% | +0.02 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | MAM | C0 | +0.00 (+0.00 a +0.00) | 34% | -0.00 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | SON | R2 | -0.02 (-0.09 a +0.05) | 30% | +0.00 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 31% | +0.03 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | JJA | E1 | -0.06 (-0.23 a +0.03) | 35% | -0.02 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | MAM | C0 | +0.00 (+0.00 a +0.00) | 37% | +0.04 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | SON | ENS | +0.07 (+0.02 a +0.12) | 34% | +0.10 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 35% | +0.03 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | JJA | E1 | +0.01 (-0.06 a +0.07) | 31% | +0.05 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | MAM | C0 | +0.00 (+0.00 a +0.00) | 34% | +0.02 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | SON | C0 | +0.00 (+0.00 a +0.00) | 29% | +0.03 | sem sinal: média histórica |
| Temperatura do solo (°C) | Q1 | DJF | R2 | +0.08 (-0.02 a +0.16) | 36% | +0.04 | sem sinal: média histórica |
| Temperatura do solo (°C) | Q1 | JJA | E1 | -0.12 (-0.26 a -0.02) | 33% | -0.07 | sem sinal: média histórica |
| Temperatura do solo (°C) | Q1 | MAM | E1 | -0.12 (-0.22 a -0.02) | 37% | -0.07 | sem sinal: média histórica |
| Temperatura do solo (°C) | Q1 | SON | R2 | +0.18 (+0.10 a +0.26) | 39% | +0.18 | R2 |
| Vento (m/s) | M2 | DJF | P1 | +0.60 (+0.51 a +0.68) | 69% | +0.53 | P1 |
| Vento (m/s) | M2 | JJA | P1 | +0.68 (+0.62 a +0.72) | 68% | +0.53 | P1 |
| Vento (m/s) | M2 | MAM | P1 | +0.61 (+0.55 a +0.66) | 67% | +0.49 | P1 |
| Vento (m/s) | M2 | SON | P1 | +0.67 (+0.61 a +0.73) | 73% | +0.58 | P1 |
| Vento (m/s) | M3 | DJF | P1 | +0.59 (+0.53 a +0.65) | 67% | +0.50 | P1 |
| Vento (m/s) | M3 | JJA | R2 | +0.57 (+0.46 a +0.65) | 69% | +0.52 | R2 |
| Vento (m/s) | M3 | MAM | P1 | +0.64 (+0.59 a +0.69) | 67% | +0.49 | P1 |
| Vento (m/s) | M3 | SON | P1 | +0.63 (+0.56 a +0.70) | 70% | +0.54 | P1 |
| Vento (m/s) | Q1 | DJF | P1 | +0.56 (+0.47 a +0.65) | 66% | +0.49 | P1 |
| Vento (m/s) | Q1 | JJA | R2 | +0.64 (+0.57 a +0.69) | 68% | +0.50 | R2 |
| Vento (m/s) | Q1 | MAM | R2 | +0.58 (+0.52 a +0.65) | 68% | +0.47 | R2 |
| Vento (m/s) | Q1 | SON | R2 | +0.61 (+0.53 a +0.67) | 72% | +0.56 | R2 |
| Umidade relativa (%) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 30% | +0.02 | sem sinal: média histórica |
| Umidade relativa (%) | M2 | JJA | R2 | +0.05 (-0.16 a +0.16) | 35% | -0.02 | sem sinal: média histórica |
| Umidade relativa (%) | M2 | MAM | E2 | +0.02 (-0.10 a +0.12) | 32% | +0.01 | sem sinal: média histórica |
| Umidade relativa (%) | M2 | SON | ENS | +0.11 (+0.02 a +0.19) | 36% | +0.08 | ENS |
| Umidade relativa (%) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 33% | +0.02 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | JJA | R1 | +0.04 (-0.14 a +0.15) | 35% | -0.03 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | MAM | E2 | +0.04 (-0.05 a +0.13) | 30% | +0.03 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | SON | ENS | +0.09 (-0.02 a +0.15) | 34% | +0.06 | sem sinal: média histórica |
| Umidade relativa (%) | Q1 | DJF | P1 | +0.02 (-0.06 a +0.11) | 35% | +0.03 | sem sinal: média histórica |
| Umidade relativa (%) | Q1 | JJA | ENS | +0.17 (+0.09 a +0.23) | 35% | +0.10 | ENS |
| Umidade relativa (%) | Q1 | MAM | ENS | +0.14 (-0.04 a +0.24) | 38% | +0.05 | sem sinal: média histórica |
| Umidade relativa (%) | Q1 | SON | R2 | +0.11 (-0.03 a +0.23) | 39% | +0.09 | sem sinal: média histórica |
| VPD (kPa) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 30% | +0.04 | sem sinal: média histórica |
| VPD (kPa) | M2 | JJA | R2 | +0.09 (-0.19 a +0.23) | 37% | +0.03 | sem sinal: média histórica |
| VPD (kPa) | M2 | MAM | ENS | +0.11 (-0.03 a +0.18) | 36% | +0.08 | sem sinal: média histórica |
| VPD (kPa) | M2 | SON | ENS | +0.07 (-0.00 a +0.14) | 33% | +0.06 | sem sinal: média histórica |
| VPD (kPa) | M3 | DJF | R2 | +0.04 (-0.09 a +0.16) | 36% | -0.02 | sem sinal: média histórica |
| VPD (kPa) | M3 | JJA | R1 | +0.05 (-0.16 a +0.15) | 34% | -0.01 | sem sinal: média histórica |
| VPD (kPa) | M3 | MAM | ENS | +0.11 (+0.03 a +0.17) | 33% | +0.10 | sem sinal: média histórica |
| VPD (kPa) | M3 | SON | ENS | +0.07 (+0.01 a +0.11) | 34% | +0.06 | sem sinal: média histórica |
| VPD (kPa) | Q1 | DJF | ENS | +0.08 (+0.03 a +0.13) | 35% | +0.07 | sem sinal: média histórica |
| VPD (kPa) | Q1 | JJA | ENS | +0.23 (+0.06 a +0.32) | 43% | +0.13 | ENS |
| VPD (kPa) | Q1 | MAM | ENS | +0.10 (-0.15 a +0.24) | 40% | +0.04 | sem sinal: média histórica |
| VPD (kPa) | Q1 | SON | R2 | +0.10 (-0.09 a +0.24) | 43% | +0.08 | sem sinal: média histórica |

## 3. Cascavel (pixel): método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Amplitude térmica (°C) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 24% | +0.03 | sem sinal: média histórica |
| Amplitude térmica (°C) | M2 | JJA | R2 | -0.05 (-0.19 a +0.08) | 39% | -0.04 | sem sinal: média histórica |
| Amplitude térmica (°C) | M2 | MAM | E2 | -0.09 (-0.30 a +0.08) | 29% | -0.00 | sem sinal: média histórica |
| Amplitude térmica (°C) | M2 | SON | E2 | +0.17 (+0.03 a +0.28) | 37% | +0.13 | E2 |
| Amplitude térmica (°C) | M3 | DJF | R1 | -0.26 (-0.59 a +0.02) | 34% | -0.07 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | JJA | ENS | -0.11 (-0.22 a +0.00) | 48% | -0.07 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | MAM | E2 | -0.15 (-0.38 a +0.01) | 30% | -0.04 | sem sinal: média histórica |
| Amplitude térmica (°C) | M3 | SON | E2 | +0.12 (-0.01 a +0.21) | 32% | +0.07 | sem sinal: média histórica |
| Amplitude térmica (°C) | Q1 | DJF | ENS | +0.08 (+0.00 a +0.18) | 31% | +0.08 | ENS |
| Amplitude térmica (°C) | Q1 | JJA | R2 | +0.02 (-0.04 a +0.09) | 53% | +0.03 | sem sinal: média histórica |
| Amplitude térmica (°C) | Q1 | MAM | E1 | -0.05 (-0.21 a +0.11) | 27% | -0.02 | sem sinal: média histórica |
| Amplitude térmica (°C) | Q1 | SON | R2 | +0.07 (-0.09 a +0.21) | 40% | +0.09 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | DJF | E1 | -0.22 (-0.41 a +0.02) | 42% | -0.07 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | JJA | R2_raiz | -0.14 (-0.45 a +0.08) | 31% | -0.09 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | MAM | R1 | -0.05 (-0.13 a +0.08) | 31% | -0.07 | sem sinal: média histórica |
| Chuva efetiva (mm) | M2 | SON | E2_raiz | +0.01 (-0.16 a +0.09) | 38% | -0.03 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | DJF | R2_raiz | -0.06 (-0.20 a +0.09) | 33% | -0.06 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | JJA | R2_raiz | -0.09 (-0.42 a +0.05) | 37% | -0.12 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | MAM | R1 | -0.05 (-0.12 a +0.08) | 24% | -0.02 | sem sinal: média histórica |
| Chuva efetiva (mm) | M3 | SON | E2_raiz | -0.03 (-0.16 a +0.09) | 39% | -0.03 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | DJF | P1_raiz | -0.45 (-0.87 a -0.14) | 34% | -0.14 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | JJA | C0 | +0.00 (+0.00 a +0.00) | 41% | -0.02 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | MAM | R1_raiz | -0.01 (-0.10 a +0.06) | 46% | -0.03 | sem sinal: média histórica |
| Chuva efetiva (mm) | Q1 | SON | ENS_raiz | +0.06 (-0.05 a +0.12) | 36% | -0.05 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | DJF | R1 | +0.05 (-0.02 a +0.09) | 48% | +0.12 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | JJA | ENS | +0.33 (+0.21 a +0.42) | 84% | +0.68 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | MAM | ENS | +0.02 (-0.11 a +0.05) | 48% | +0.22 | sem sinal: média histórica |
| Déficit hídrico (mm) | M2 | SON | ENS | +0.13 (+0.04 a +0.35) | 62% | +0.30 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | DJF | R1 | +0.02 (-0.17 a +0.07) | 43% | +0.02 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | JJA | R1 | +0.31 (+0.23 a +0.42) | 84% | +0.68 | R1 |
| Déficit hídrico (mm) | M3 | MAM | C0 | +0.00 (+0.00 a +0.00) | 31% | +0.25 | sem sinal: média histórica |
| Déficit hídrico (mm) | M3 | SON | E1 | +0.03 (-0.01 a +0.15) | 48% | +0.15 | sem sinal: média histórica |
| Déficit hídrico (mm) | Q1 | DJF | ENS | +0.05 (-0.13 a +0.09) | 48% | +0.11 | sem sinal: média histórica |
| Déficit hídrico (mm) | Q1 | JJA | R2 | +0.40 (+0.25 a +0.49) | 81% | +0.63 | R2 |
| Déficit hídrico (mm) | Q1 | MAM | ENS | +0.20 (-0.05 a +0.24) | 46% | +0.14 | sem sinal: média histórica |
| Déficit hídrico (mm) | Q1 | SON | ENS | +0.24 (+0.17 a +0.35) | 70% | +0.43 | ENS |
| ETo (mm) | M2 | DJF | ENS | +0.07 (+0.02 a +0.12) | 33% | +0.09 | sem sinal: média histórica |
| ETo (mm) | M2 | JJA | R2 | +0.20 (+0.03 a +0.34) | 49% | +0.31 | sem sinal: média histórica |
| ETo (mm) | M2 | MAM | ENS | +0.11 (-0.01 a +0.20) | 39% | +0.15 | sem sinal: média histórica |
| ETo (mm) | M2 | SON | E2 | +0.15 (+0.06 a +0.23) | 37% | +0.15 | sem sinal: média histórica |
| ETo (mm) | M3 | DJF | R1 | +0.07 (-0.14 a +0.18) | 44% | +0.07 | sem sinal: média histórica |
| ETo (mm) | M3 | JJA | R1 | +0.21 (+0.09 a +0.31) | 50% | +0.30 | sem sinal: média histórica |
| ETo (mm) | M3 | MAM | E2 | +0.07 (-0.02 a +0.17) | 38% | +0.18 | sem sinal: média histórica |
| ETo (mm) | M3 | SON | E2 | +0.10 (+0.01 a +0.19) | 32% | +0.10 | sem sinal: média histórica |
| ETo (mm) | Q1 | DJF | R2 | +0.08 (+0.02 a +0.16) | 28% | +0.11 | sem sinal: média histórica |
| ETo (mm) | Q1 | JJA | R2 | +0.31 (+0.16 a +0.43) | 52% | +0.35 | sem sinal: média histórica |
| ETo (mm) | Q1 | MAM | ENS | +0.09 (-0.07 a +0.23) | 37% | +0.10 | sem sinal: média histórica |
| ETo (mm) | Q1 | SON | ENS | +0.15 (+0.06 a +0.23) | 32% | +0.14 | sem sinal: média histórica |
| ET real (mm) | M2 | DJF | R2 | +0.02 (-0.10 a +0.15) | 28% | +0.01 | sem sinal: média histórica |
| ET real (mm) | M2 | JJA | R2 | -0.03 (-0.13 a +0.07) | 26% | -0.04 | sem sinal: média histórica |
| ET real (mm) | M2 | MAM | E2 | +0.00 (-0.12 a +0.13) | 27% | -0.00 | sem sinal: média histórica |
| ET real (mm) | M2 | SON | E2 | +0.05 (-0.09 a +0.16) | 29% | +0.06 | sem sinal: média histórica |
| ET real (mm) | M3 | DJF | ENS | -0.05 (-0.16 a +0.06) | 25% | -0.03 | sem sinal: média histórica |
| ET real (mm) | M3 | JJA | ENS | +0.00 (-0.07 a +0.06) | 24% | -0.02 | sem sinal: média histórica |
| ET real (mm) | M3 | MAM | E2 | +0.04 (-0.04 a +0.13) | 30% | +0.01 | sem sinal: média histórica |
| ET real (mm) | M3 | SON | C0 | +0.00 (+0.00 a +0.00) | 17% | -0.01 | sem sinal: média histórica |
| ET real (mm) | Q1 | DJF | R2 | -0.00 (-0.07 a +0.09) | 27% | +0.04 | sem sinal: média histórica |
| ET real (mm) | Q1 | JJA | ENS | +0.07 (-0.00 a +0.13) | 30% | +0.05 | sem sinal: média histórica |
| ET real (mm) | Q1 | MAM | C0 | +0.00 (+0.00 a +0.00) | 28% | +0.01 | sem sinal: média histórica |
| ET real (mm) | Q1 | SON | R2 | -0.01 (-0.06 a +0.04) | 30% | -0.02 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | DJF | C1 | -0.06 (-0.36 a +0.17) | 38% | -0.12 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | JJA | R2t | +0.04 (-0.31 a +0.31) | 48% | +0.13 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | MAM | E2t | -0.34 (-0.89 a +0.07) | 39% | -0.28 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M2 | SON | E2t | +0.08 (-0.20 a +0.28) | 47% | +0.05 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | DJF | E1t | -0.18 (-0.73 a +0.23) | 38% | -0.21 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | JJA | E2t | -0.11 (-0.57 a +0.27) | 39% | +0.01 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | MAM | E2t | -0.39 (-0.77 a -0.05) | 38% | -0.22 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | M3 | SON | E2t | +0.13 (-0.15 a +0.36) | 47% | +0.12 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | DJF | C1 | -0.00 (-0.17 a +0.15) | 40% | +0.03 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | JJA | C1 | -0.02 (-0.23 a +0.20) | 47% | +0.05 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | MAM | E1t | -0.18 (-0.57 a +0.12) | 39% | -0.06 | sem sinal: média histórica |
| Radiação (MJ/m²/dia) | Q1 | SON | E2t | +0.07 (-0.09 a +0.19) | 42% | +0.02 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M2 | DJF | ENS_raiz | +0.26 (+0.07 a +0.45) | 39% | +0.01 | ENS_raiz |
| Escoamento subsuperficial (mm) | M2 | JJA | ENS_raiz | +0.07 (-0.12 a +0.32) | 19% | -0.11 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M2 | MAM | E2_raiz | +0.05 (-0.11 a +0.26) | 29% | -0.03 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M2 | SON | R2 | +0.29 (+0.03 a +0.51) | 43% | +0.03 | R2 |
| Escoamento subsuperficial (mm) | M3 | DJF | ENS_raiz | +0.09 (-0.22 a +0.39) | 35% | -0.08 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M3 | JJA | R2 | +0.01 (-0.36 a +0.29) | 20% | -0.18 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M3 | MAM | R1_raiz | +0.15 (-0.08 a +0.59) | 32% | +0.13 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | M3 | SON | R1_raiz | +0.34 (+0.21 a +0.60) | 43% | +0.07 | R1_raiz |
| Escoamento subsuperficial (mm) | Q1 | DJF | ENS | +0.46 (+0.30 a +0.63) | 47% | +0.09 | ENS |
| Escoamento subsuperficial (mm) | Q1 | JJA | R1_raiz | +0.12 (-0.09 a +0.50) | 34% | +0.06 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | Q1 | MAM | E2_raiz | +0.04 (-0.15 a +0.26) | 31% | -0.09 | sem sinal: média histórica |
| Escoamento subsuperficial (mm) | Q1 | SON | R2 | +0.26 (-0.00 a +0.54) | 48% | +0.14 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | DJF | E1t | -0.12 (-0.37 a +0.11) | 45% | +0.01 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | JJA | C1_raiz | +0.08 (-0.02 a +0.25) | 31% | +0.01 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | MAM | E2t_raiz | -0.02 (-0.16 a +0.20) | 39% | -0.04 | sem sinal: média histórica |
| Escoamento superficial (mm) | M2 | SON | ENSt | +0.15 (+0.08 a +0.24) | 36% | -0.01 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | DJF | E2t_raiz | -0.08 (-0.35 a +0.29) | 36% | -0.03 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | JJA | ENSt | +0.15 (-0.03 a +0.29) | 36% | -0.01 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | MAM | R2t_raiz | -0.01 (-0.09 a +0.23) | 38% | +0.07 | sem sinal: média histórica |
| Escoamento superficial (mm) | M3 | SON | R2t_raiz | +0.17 (-0.04 a +0.31) | 37% | +0.06 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | DJF | C1_raiz | +0.07 (-0.04 a +0.19) | 30% | +0.04 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | JJA | C1_raiz | +0.04 (-0.01 a +0.17) | 27% | -0.08 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | MAM | E2t_raiz | +0.01 (-0.06 a +0.17) | 43% | +0.02 | sem sinal: média histórica |
| Escoamento superficial (mm) | Q1 | SON | R2t | -0.08 (-0.28 a +0.03) | 33% | -0.06 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | DJF | E1t | -0.01 (-0.30 a +0.16) | 39% | -0.02 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | JJA | R2t | +0.22 (-0.19 a +0.37) | 52% | +0.19 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | MAM | C1 | +0.07 (-0.20 a +0.17) | 44% | -0.00 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M2 | SON | R1t | +0.14 (-0.19 a +0.27) | 45% | +0.12 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | DJF | C1 | +0.10 (-0.05 a +0.17) | 45% | +0.01 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | JJA | R2t | +0.07 (-0.29 a +0.20) | 40% | +0.00 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | MAM | C1 | +0.13 (-0.03 a +0.20) | 54% | +0.14 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | M3 | SON | E2t | +0.18 (-0.10 a +0.33) | 49% | +0.18 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | DJF | P1t | +0.14 (-0.27 a +0.37) | 51% | +0.08 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | JJA | R1t | +0.25 (-0.07 a +0.38) | 42% | +0.18 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | MAM | ENSt | +0.24 (-0.05 a +0.35) | 52% | +0.08 | sem sinal: média histórica |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | SON | R2t | +0.37 (-0.07 a +0.54) | 54% | +0.15 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | DJF | C1 | +0.12 (-0.01 a +0.19) | 55% | +0.12 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | JJA | R2t | +0.13 (-0.26 a +0.27) | 48% | +0.14 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | MAM | C1 | +0.09 (-0.13 a +0.16) | 44% | -0.05 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M2 | SON | E2t | +0.18 (-0.04 a +0.24) | 46% | +0.07 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M3 | DJF | C1 | +0.08 (-0.15 a +0.15) | 48% | -0.01 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M3 | JJA | R2t | +0.06 (-0.34 a +0.19) | 40% | +0.02 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | M3 | MAM | R1t | +0.16 (+0.03 a +0.26) | 53% | +0.10 | R1t |
| Umidade do solo 0-5 cm (m³/m³) | M3 | SON | E1t | +0.12 (+0.00 a +0.26) | 47% | +0.15 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | DJF | E1t | -0.03 (-0.18 a +0.07) | 48% | -0.01 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | JJA | R2t | +0.16 (-0.14 a +0.28) | 57% | +0.21 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | MAM | ENSt | +0.11 (-0.20 a +0.21) | 47% | -0.06 | sem sinal: média histórica |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | SON | R2t | +0.12 (-0.04 a +0.22) | 40% | +0.05 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | DJF | C1 | +0.12 (-0.07 a +0.25) | 51% | +0.04 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | JJA | C1 | +0.15 (+0.05 a +0.21) | 38% | +0.13 | C1 |
| Temperatura da folha (°C) | M2 | MAM | C1 | +0.13 (-0.05 a +0.25) | 41% | +0.11 | sem sinal: média histórica |
| Temperatura da folha (°C) | M2 | SON | ENSt | +0.16 (+0.03 a +0.23) | 38% | +0.08 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | DJF | E1t | -0.02 (-0.42 a +0.17) | 47% | -0.00 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | JJA | C1 | +0.15 (+0.03 a +0.21) | 34% | +0.12 | C1 |
| Temperatura da folha (°C) | M3 | MAM | P1t | -0.01 (-0.27 a +0.21) | 33% | +0.00 | sem sinal: média histórica |
| Temperatura da folha (°C) | M3 | SON | C1 | +0.19 (-0.00 a +0.28) | 55% | +0.11 | sem sinal: média histórica |
| Temperatura da folha (°C) | Q1 | DJF | C1 | +0.13 (+0.05 a +0.21) | 42% | +0.06 | C1 |
| Temperatura da folha (°C) | Q1 | JJA | C1 | +0.10 (+0.01 a +0.16) | 32% | +0.03 | C1 |
| Temperatura da folha (°C) | Q1 | MAM | C1 | +0.06 (-0.09 a +0.16) | 43% | +0.01 | sem sinal: média histórica |
| Temperatura da folha (°C) | Q1 | SON | R2t | +0.22 (+0.11 a +0.29) | 44% | +0.15 | R2t |
| Transpiração (mm) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 24% | -0.01 | sem sinal: média histórica |
| Transpiração (mm) | M2 | JJA | R2 | -0.11 (-0.27 a +0.03) | 34% | -0.07 | sem sinal: média histórica |
| Transpiração (mm) | M2 | MAM | E2 | +0.00 (-0.12 a +0.12) | 31% | +0.02 | sem sinal: média histórica |
| Transpiração (mm) | M2 | SON | C0 | +0.00 (+0.00 a +0.00) | 17% | +0.01 | sem sinal: média histórica |
| Transpiração (mm) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 24% | -0.00 | sem sinal: média histórica |
| Transpiração (mm) | M3 | JJA | R2 | -0.03 (-0.07 a +0.01) | 27% | -0.04 | sem sinal: média histórica |
| Transpiração (mm) | M3 | MAM | R1 | +0.03 (-0.01 a +0.08) | 33% | +0.00 | sem sinal: média histórica |
| Transpiração (mm) | M3 | SON | ENS | +0.02 (-0.02 a +0.05) | 21% | +0.02 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 25% | -0.00 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | JJA | ENS | +0.04 (-0.02 a +0.10) | 41% | -0.01 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | MAM | C0 | +0.00 (+0.00 a +0.00) | 30% | -0.00 | sem sinal: média histórica |
| Transpiração (mm) | Q1 | SON | R2 | -0.03 (-0.12 a +0.04) | 31% | -0.02 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | DJF | C1 | +0.15 (-0.04 a +0.27) | 49% | +0.05 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | JJA | C1 | +0.17 (+0.06 a +0.23) | 34% | +0.13 | C1 |
| Temperatura do solo (°C) | M2 | MAM | C1 | +0.15 (-0.07 a +0.28) | 47% | +0.14 | sem sinal: média histórica |
| Temperatura do solo (°C) | M2 | SON | ENSt | +0.18 (+0.05 a +0.25) | 43% | +0.14 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | DJF | C1 | +0.11 (-0.20 a +0.26) | 53% | +0.07 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | JJA | C1 | +0.16 (+0.04 a +0.22) | 36% | +0.12 | C1 |
| Temperatura do solo (°C) | M3 | MAM | P1t | +0.01 (-0.28 a +0.24) | 32% | +0.03 | sem sinal: média histórica |
| Temperatura do solo (°C) | M3 | SON | C1 | +0.21 (+0.01 a +0.30) | 52% | +0.15 | C1 |
| Temperatura do solo (°C) | Q1 | DJF | C1 | +0.15 (+0.07 a +0.24) | 48% | +0.11 | C1 |
| Temperatura do solo (°C) | Q1 | JJA | E1t | -0.04 (-0.25 a +0.10) | 33% | -0.02 | sem sinal: média histórica |
| Temperatura do solo (°C) | Q1 | MAM | C1 | +0.08 (-0.10 a +0.20) | 48% | +0.03 | sem sinal: média histórica |
| Temperatura do solo (°C) | Q1 | SON | R2t | +0.25 (+0.13 a +0.33) | 48% | +0.22 | R2t |
| Vento (m/s) | M2 | DJF | P1 | +0.83 (+0.75 a +0.91) | 97% | +0.95 | P1 |
| Vento (m/s) | M2 | JJA | P1 | +0.86 (+0.81 a +0.90) | 99% | +0.97 | P1 |
| Vento (m/s) | M2 | MAM | P1 | +0.81 (+0.73 a +0.88) | 100% | +0.99 | P1 |
| Vento (m/s) | M2 | SON | P1 | +0.84 (+0.79 a +0.88) | 99% | +0.97 | P1 |
| Vento (m/s) | M3 | DJF | P1 | +0.85 (+0.80 a +0.90) | 98% | +0.96 | P1 |
| Vento (m/s) | M3 | JJA | P1 | +0.80 (+0.74 a +0.84) | 100% | +0.98 | P1 |
| Vento (m/s) | M3 | MAM | P1 | +0.84 (+0.77 a +0.90) | 98% | +0.97 | P1 |
| Vento (m/s) | M3 | SON | P1 | +0.81 (+0.67 a +0.89) | 98% | +0.95 | P1 |
| Vento (m/s) | Q1 | DJF | P1 | +0.77 (+0.68 a +0.85) | 93% | +0.89 | P1 |
| Vento (m/s) | Q1 | JJA | P1 | +0.81 (+0.74 a +0.85) | 97% | +0.95 | P1 |
| Vento (m/s) | Q1 | MAM | P1 | +0.80 (+0.74 a +0.87) | 98% | +0.97 | P1 |
| Vento (m/s) | Q1 | SON | P1 | +0.81 (+0.74 a +0.86) | 98% | +0.95 | P1 |
| Umidade relativa (%) | M2 | DJF | C1 | +0.12 (-0.10 a +0.23) | 39% | +0.02 | sem sinal: média histórica |
| Umidade relativa (%) | M2 | JJA | R2t | +0.24 (+0.01 a +0.38) | 41% | +0.16 | sem sinal: média histórica |
| Umidade relativa (%) | M2 | MAM | E2t | +0.07 (-0.39 a +0.30) | 44% | -0.09 | sem sinal: média histórica |
| Umidade relativa (%) | M2 | SON | E2t | +0.09 (-0.27 a +0.28) | 39% | -0.06 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | DJF | R1t | -0.05 (-0.60 a +0.13) | 35% | -0.12 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | JJA | E2t | +0.21 (-0.18 a +0.39) | 36% | +0.08 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | MAM | E2t | +0.23 (-0.07 a +0.38) | 46% | +0.05 | sem sinal: média histórica |
| Umidade relativa (%) | M3 | SON | E2t | +0.05 (-0.24 a +0.21) | 41% | -0.00 | sem sinal: média histórica |
| Umidade relativa (%) | Q1 | DJF | E1t | -0.01 (-0.18 a +0.11) | 45% | -0.03 | sem sinal: média histórica |
| Umidade relativa (%) | Q1 | JJA | ENSt | +0.22 (+0.08 a +0.31) | 46% | +0.13 | ENSt |
| Umidade relativa (%) | Q1 | MAM | ENSt | +0.07 (-0.31 a +0.28) | 41% | -0.07 | sem sinal: média histórica |
| Umidade relativa (%) | Q1 | SON | R1t | +0.19 (+0.03 a +0.31) | 46% | +0.13 | R1t |
| VPD (kPa) | M2 | DJF | C1 | +0.16 (+0.02 a +0.26) | 49% | +0.10 | C1 |
| VPD (kPa) | M2 | JJA | R2t | +0.25 (-0.00 a +0.39) | 48% | +0.22 | sem sinal: média histórica |
| VPD (kPa) | M2 | MAM | E2t | +0.03 (-0.57 a +0.32) | 41% | -0.17 | sem sinal: média histórica |
| VPD (kPa) | M2 | SON | E2t | +0.08 (-0.33 a +0.23) | 45% | -0.04 | sem sinal: média histórica |
| VPD (kPa) | M3 | DJF | ENSt | +0.09 (-0.28 a +0.23) | 38% | -0.08 | sem sinal: média histórica |
| VPD (kPa) | M3 | JJA | ENSt | +0.25 (+0.03 a +0.34) | 50% | +0.21 | ENSt |
| VPD (kPa) | M3 | MAM | C1 | +0.27 (+0.05 a +0.39) | 54% | +0.08 | C1 |
| VPD (kPa) | M3 | SON | E2t | +0.06 (-0.22 a +0.19) | 45% | +0.02 | sem sinal: média histórica |
| VPD (kPa) | Q1 | DJF | ENSt | +0.12 (+0.00 a +0.20) | 45% | +0.01 | ENSt |
| VPD (kPa) | Q1 | JJA | ENSt | +0.26 (+0.08 a +0.37) | 59% | +0.19 | ENSt |
| VPD (kPa) | Q1 | MAM | ENSt | +0.00 (-0.50 a +0.27) | 41% | -0.08 | sem sinal: média histórica |
| VPD (kPa) | Q1 | SON | R2t | +0.19 (+0.01 a +0.31) | 41% | +0.08 | R2t |

## 4. Média de cada método no Brasil (sem escolha; MSESS médio das 20 células, teste)

| Variável | Alvo | C0 | C1 | C1_raiz | E1 | E1_raiz | E1t | E1t_raiz | E2 | E2_raiz | E2t | E2t_raiz | ENS | ENS_raiz | ENSt | ENSt_raiz | P1 | P1_raiz | P1t | P1t_raiz | R1 | R1_raiz | R1t | R1t_raiz | R2 | R2_raiz | R2t | R2t_raiz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Umidade relativa (%) | Q1 | +0.00 | +0.15 | +nan | -0.00 | +nan | +0.13 | +nan | +0.02 | +nan | +0.16 | +nan | +0.27 | +nan | +0.25 | +nan | +0.29 | +nan | +0.25 | +nan | +0.29 | +nan | +0.26 | +nan | +0.29 | +nan | +0.26 | +nan |
| Umidade relativa (%) | M2 | +0.00 | +0.18 | +nan | +0.01 | +nan | +0.17 | +nan | +0.02 | +nan | +0.19 | +nan | +0.25 | +nan | +0.26 | +nan | +0.26 | +nan | +0.24 | +nan | +0.29 | +nan | +0.28 | +nan | +0.28 | +nan | +0.27 | +nan |
| Umidade relativa (%) | M3 | +0.00 | +0.18 | +nan | +0.00 | +nan | +0.17 | +nan | +0.02 | +nan | +0.19 | +nan | +0.19 | +nan | +0.24 | +nan | +0.19 | +nan | +0.22 | +nan | +0.24 | +nan | +0.25 | +nan | +0.23 | +nan | +0.24 | +nan |
| VPD (kPa) | Q1 | +0.00 | +0.19 | +nan | -0.01 | +nan | +0.17 | +nan | +0.01 | +nan | +0.20 | +nan | +0.30 | +nan | +0.28 | +nan | +0.31 | +nan | +0.28 | +nan | +0.31 | +nan | +0.30 | +nan | +0.34 | +nan | +0.29 | +nan |
| VPD (kPa) | M2 | +0.00 | +0.22 | +nan | -0.01 | +nan | +0.22 | +nan | +0.01 | +nan | +0.24 | +nan | +0.25 | +nan | +0.30 | +nan | +0.28 | +nan | +0.28 | +nan | +0.30 | +nan | +0.31 | +nan | +0.30 | +nan | +0.30 | +nan |
| VPD (kPa) | M3 | +0.00 | +0.22 | +nan | -0.01 | +nan | +0.22 | +nan | +0.01 | +nan | +0.24 | +nan | +0.20 | +nan | +0.28 | +nan | +0.21 | +nan | +0.26 | +nan | +0.26 | +nan | +0.29 | +nan | +0.26 | +nan | +0.28 | +nan |
| Radiação (MJ/m²/dia) | Q1 | +0.00 | -0.09 | +nan | -0.01 | +nan | -0.10 | +nan | -0.00 | +nan | -0.09 | +nan | +0.06 | +nan | -0.06 | +nan | +0.01 | +nan | -0.11 | +nan | +0.05 | +nan | -0.08 | +nan | +0.05 | +nan | -0.08 | +nan |
| Radiação (MJ/m²/dia) | M2 | +0.00 | -0.14 | +nan | -0.00 | +nan | -0.14 | +nan | +0.00 | +nan | -0.13 | +nan | +0.06 | +nan | -0.11 | +nan | +0.01 | +nan | -0.15 | +nan | +0.06 | +nan | -0.12 | +nan | +0.04 | +nan | -0.13 | +nan |
| Radiação (MJ/m²/dia) | M3 | +0.00 | -0.14 | +nan | -0.01 | +nan | -0.16 | +nan | +0.00 | +nan | -0.14 | +nan | +0.03 | +nan | -0.13 | +nan | -0.01 | +nan | -0.17 | +nan | +0.04 | +nan | -0.13 | +nan | +0.02 | +nan | -0.13 | +nan |
| Vento (m/s) | Q1 | +0.00 | -0.15 | +nan | +0.01 | +nan | -0.16 | +nan | +0.02 | +nan | -0.15 | +nan | +0.50 | +nan | +0.08 | +nan | +0.58 | +nan | +0.14 | +nan | +0.50 | +nan | +0.19 | +nan | +0.59 | +nan | +0.16 | +nan |
| Vento (m/s) | M2 | +0.00 | -0.16 | +nan | +0.01 | +nan | -0.16 | +nan | +0.02 | +nan | -0.16 | +nan | +0.51 | +nan | +0.06 | +nan | +0.59 | +nan | +0.13 | +nan | +0.52 | +nan | +0.19 | +nan | +0.60 | +nan | +0.15 | +nan |
| Vento (m/s) | M3 | +0.00 | -0.16 | +nan | +0.02 | +nan | -0.17 | +nan | +0.02 | +nan | -0.16 | +nan | +0.45 | +nan | +0.03 | +nan | +0.53 | +nan | +0.08 | +nan | +0.46 | +nan | +0.08 | +nan | +0.52 | +nan | +0.09 | +nan |
| ETo (mm) | Q1 | +0.00 | -0.04 | +nan | -0.01 | +nan | -0.04 | +nan | +0.01 | +nan | -0.01 | +nan | +0.16 | +nan | +0.03 | +nan | +0.14 | +nan | +0.00 | +nan | +0.16 | +nan | +0.01 | +nan | +0.17 | +nan | +0.01 | +nan |
| ETo (mm) | M2 | +0.00 | -0.07 | +nan | -0.00 | +nan | -0.05 | +nan | +0.01 | +nan | -0.04 | +nan | +0.15 | +nan | -0.02 | +nan | +0.13 | +nan | -0.04 | +nan | +0.17 | +nan | -0.03 | +nan | +0.16 | +nan | -0.04 | +nan |
| ETo (mm) | M3 | +0.00 | -0.05 | +nan | -0.00 | +nan | -0.03 | +nan | +0.01 | +nan | -0.01 | +nan | +0.11 | +nan | -0.01 | +nan | +0.07 | +nan | -0.05 | +nan | +0.13 | +nan | -0.02 | +nan | +0.13 | +nan | -0.03 | +nan |
| ET real (mm) | Q1 | +0.00 | +0.01 | +nan | -0.03 | +nan | -0.02 | +nan | -0.00 | +nan | +0.00 | +nan | +0.13 | +nan | +0.09 | +nan | +0.13 | +nan | +0.10 | +nan | +0.14 | +nan | +0.10 | +nan | +0.13 | +nan | +0.11 | +nan |
| ET real (mm) | M2 | +0.00 | -0.00 | +nan | -0.02 | +nan | -0.02 | +nan | -0.00 | +nan | -0.01 | +nan | +0.10 | +nan | +0.07 | +nan | +0.08 | +nan | +0.06 | +nan | +0.13 | +nan | +0.10 | +nan | +0.10 | +nan | +0.08 | +nan |
| ET real (mm) | M3 | +0.00 | -0.00 | +nan | -0.02 | +nan | -0.02 | +nan | -0.01 | +nan | -0.01 | +nan | +0.06 | +nan | +0.04 | +nan | +0.02 | +nan | +0.00 | +nan | +0.09 | +nan | +0.06 | +nan | +0.07 | +nan | +0.05 | +nan |
| Transpiração (mm) | Q1 | +0.00 | +0.04 | +nan | -0.04 | +nan | -0.00 | +nan | -0.02 | +nan | +0.02 | +nan | +0.13 | +nan | +0.13 | +nan | +0.12 | +nan | +0.13 | +nan | +0.11 | +nan | +0.13 | +nan | +0.14 | +nan | +0.15 | +nan |
| Transpiração (mm) | M2 | +0.00 | +0.05 | +nan | -0.03 | +nan | +0.02 | +nan | -0.02 | +nan | +0.03 | +nan | +0.10 | +nan | +0.11 | +nan | +0.09 | +nan | +0.11 | +nan | +0.10 | +nan | +0.13 | +nan | +0.12 | +nan | +0.14 | +nan |
| Transpiração (mm) | M3 | +0.00 | +0.05 | +nan | -0.03 | +nan | +0.01 | +nan | -0.02 | +nan | +0.02 | +nan | +0.04 | +nan | +0.07 | +nan | +0.02 | +nan | +0.06 | +nan | +0.07 | +nan | +0.09 | +nan | +0.03 | +nan | +0.07 | +nan |
| Escoamento superficial (mm) | Q1 | +0.00 | -0.04 | +0.04 | -0.05 | -0.03 | -0.09 | +0.02 | -0.02 | -0.01 | -0.07 | +0.03 | +0.03 | +0.02 | -0.03 | +0.05 | -0.07 | -0.03 | -0.11 | +0.01 | +0.02 | +0.03 | -0.03 | +0.06 | +0.04 | +0.04 | -0.02 | +0.06 |
| Escoamento superficial (mm) | M2 | +0.00 | -0.06 | +0.07 | -0.05 | -0.03 | -0.13 | +0.04 | -0.02 | -0.01 | -0.10 | +0.06 | +0.04 | +0.03 | -0.04 | +0.09 | -0.06 | -0.04 | -0.13 | +0.04 | +0.05 | +0.05 | -0.02 | +0.10 | +0.07 | +0.06 | -0.04 | +0.10 |
| Escoamento superficial (mm) | M3 | +0.00 | -0.05 | +0.07 | -0.05 | -0.03 | -0.12 | +0.03 | -0.02 | -0.01 | -0.09 | +0.05 | +0.02 | +0.02 | -0.04 | +0.08 | -0.09 | -0.06 | -0.14 | +0.01 | +0.02 | +0.02 | -0.03 | +0.08 | +0.04 | +0.04 | -0.04 | +0.08 |
| Escoamento subsuperficial (mm) | Q1 | +0.00 | -1.12 | +0.21 | -0.08 | -0.04 | -1.14 | +0.17 | -0.08 | -0.06 | -1.17 | +0.17 | +0.41 | +0.39 | -0.87 | +0.38 | +0.32 | +0.41 | -1.21 | +0.44 | +0.38 | +0.44 | -0.38 | +0.46 | +0.34 | +0.47 | -0.81 | +0.37 |
| Escoamento subsuperficial (mm) | M2 | +0.00 | -0.88 | +0.23 | -0.07 | -0.05 | -0.90 | +0.19 | -0.07 | -0.05 | -0.93 | +0.19 | +0.34 | +0.34 | -0.72 | +0.36 | +0.29 | +0.34 | -0.93 | +0.41 | +0.38 | +0.42 | -0.32 | +0.45 | +0.38 | +0.45 | -0.64 | +0.38 |
| Escoamento subsuperficial (mm) | M3 | +0.00 | -1.92 | +0.25 | -0.09 | -0.06 | -1.87 | +0.19 | -0.08 | -0.05 | -1.93 | +0.20 | +0.26 | +0.24 | -1.72 | +0.33 | +0.19 | +0.24 | -1.92 | +0.36 | +0.26 | +0.34 | -1.32 | +0.42 | +0.30 | +0.31 | -1.62 | +0.30 |
| Umidade do solo 0-5 cm (m³/m³) | Q1 | +0.00 | +0.11 | +nan | -0.02 | +nan | +0.09 | +nan | +0.01 | +nan | +0.11 | +nan | +0.14 | +nan | +0.18 | +nan | +0.10 | +nan | +0.14 | +nan | +0.14 | +nan | +0.17 | +nan | +0.16 | +nan | +0.18 | +nan |
| Umidade do solo 0-5 cm (m³/m³) | M2 | +0.00 | +0.14 | +nan | +0.00 | +nan | +0.13 | +nan | +0.02 | +nan | +0.15 | +nan | +0.12 | +nan | +0.19 | +nan | +0.08 | +nan | +0.16 | +nan | +0.15 | +nan | +0.20 | +nan | +0.15 | +nan | +0.18 | +nan |
| Umidade do solo 0-5 cm (m³/m³) | M3 | +0.00 | +0.14 | +nan | -0.01 | +nan | +0.12 | +nan | +0.01 | +nan | +0.14 | +nan | +0.08 | +nan | +0.17 | +nan | +0.02 | +nan | +0.12 | +nan | +0.11 | +nan | +0.18 | +nan | +0.12 | +nan | +0.15 | +nan |
| Umidade do solo 0-100 cm (m³/m³) | Q1 | +0.00 | +0.15 | +nan | +0.00 | +nan | +0.14 | +nan | +0.02 | +nan | +0.16 | +nan | +0.41 | +nan | +0.38 | +nan | +0.48 | +nan | +0.45 | +nan | +0.41 | +nan | +0.41 | +nan | +0.44 | +nan | +0.42 | +nan |
| Umidade do solo 0-100 cm (m³/m³) | M2 | +0.00 | +0.16 | +nan | +0.01 | +nan | +0.16 | +nan | +0.03 | +nan | +0.17 | +nan | +0.27 | +nan | +0.30 | +nan | +0.32 | +nan | +0.34 | +nan | +0.32 | +nan | +0.34 | +nan | +0.29 | +nan | +0.32 | +nan |
| Umidade do solo 0-100 cm (m³/m³) | M3 | +0.00 | +0.16 | +nan | +0.01 | +nan | +0.16 | +nan | +0.02 | +nan | +0.17 | +nan | +0.18 | +nan | +0.24 | +nan | +0.19 | +nan | +0.25 | +nan | +0.23 | +nan | +0.26 | +nan | +0.20 | +nan | +0.24 | +nan |
| Temperatura do solo (°C) | Q1 | +0.00 | +0.23 | +nan | -0.04 | +nan | +0.22 | +nan | -0.02 | +nan | +0.25 | +nan | +0.22 | +nan | +0.33 | +nan | +0.22 | +nan | +0.30 | +nan | +0.26 | +nan | +0.32 | +nan | +0.30 | +nan | +0.36 | +nan |
| Temperatura do solo (°C) | M2 | +0.00 | +0.27 | +nan | -0.02 | +nan | +0.28 | +nan | -0.01 | +nan | +0.29 | +nan | +0.21 | +nan | +0.36 | +nan | +0.20 | +nan | +0.33 | +nan | +0.27 | +nan | +0.36 | +nan | +0.30 | +nan | +0.39 | +nan |
| Temperatura do solo (°C) | M3 | +0.00 | +0.27 | +nan | -0.02 | +nan | +0.28 | +nan | -0.01 | +nan | +0.29 | +nan | +0.16 | +nan | +0.33 | +nan | +0.11 | +nan | +0.28 | +nan | +0.15 | +nan | +0.33 | +nan | +0.25 | +nan | +0.35 | +nan |
| Temperatura da folha (°C) | Q1 | +0.00 | +0.21 | +nan | -0.04 | +nan | +0.19 | +nan | -0.02 | +nan | +0.22 | +nan | +0.20 | +nan | +0.30 | +nan | +0.18 | +nan | +0.27 | +nan | +0.17 | +nan | +0.29 | +nan | +0.28 | +nan | +0.33 | +nan |
| Temperatura da folha (°C) | M2 | +0.00 | +0.25 | +nan | -0.03 | +nan | +0.26 | +nan | -0.01 | +nan | +0.28 | +nan | +0.19 | +nan | +0.33 | +nan | +0.17 | +nan | +0.30 | +nan | +0.17 | +nan | +0.33 | +nan | +0.28 | +nan | +0.36 | +nan |
| Temperatura da folha (°C) | M3 | +0.00 | +0.25 | +nan | -0.02 | +nan | +0.26 | +nan | -0.02 | +nan | +0.27 | +nan | +0.14 | +nan | +0.31 | +nan | +0.09 | +nan | +0.25 | +nan | +0.14 | +nan | +0.31 | +nan | +0.23 | +nan | +0.33 | +nan |
| Amplitude térmica (°C) | Q1 | +0.00 | -0.09 | +nan | -0.02 | +nan | -0.12 | +nan | -0.00 | +nan | -0.10 | +nan | +0.16 | +nan | +0.01 | +nan | +0.16 | +nan | +0.02 | +nan | +0.15 | +nan | -0.00 | +nan | +0.16 | +nan | +0.04 | +nan |
| Amplitude térmica (°C) | M2 | +0.00 | -0.12 | +nan | -0.01 | +nan | -0.14 | +nan | +0.00 | +nan | -0.12 | +nan | +0.14 | +nan | -0.03 | +nan | +0.12 | +nan | -0.04 | +nan | +0.15 | +nan | -0.01 | +nan | +0.14 | +nan | -0.01 | +nan |
| Amplitude térmica (°C) | M3 | +0.00 | -0.11 | +nan | -0.02 | +nan | -0.14 | +nan | -0.00 | +nan | -0.12 | +nan | +0.09 | +nan | -0.06 | +nan | +0.06 | +nan | -0.09 | +nan | +0.09 | +nan | -0.06 | +nan | +0.09 | +nan | -0.04 | +nan |
| Déficit hídrico (mm) | Q1 | +0.00 | -0.05 | +nan | -0.00 | +nan | -0.05 | +nan | +0.03 | +nan | -0.02 | +nan | +0.25 | +nan | +0.09 | +nan | +0.26 | +nan | +0.08 | +nan | +0.26 | +nan | +0.14 | +nan | +0.29 | +nan | +0.15 | +nan |
| Déficit hídrico (mm) | M2 | +0.00 | -0.10 | +nan | +0.01 | +nan | -0.09 | +nan | +0.02 | +nan | -0.07 | +nan | +0.20 | +nan | +0.02 | +nan | +0.18 | +nan | -0.01 | +nan | +0.24 | +nan | +0.09 | +nan | +0.24 | +nan | +0.07 | +nan |
| Déficit hídrico (mm) | M3 | +0.00 | -0.06 | +nan | +0.01 | +nan | -0.05 | +nan | +0.03 | +nan | -0.03 | +nan | +0.15 | +nan | +0.02 | +nan | +0.09 | +nan | -0.01 | +nan | +0.18 | +nan | +0.08 | +nan | +0.19 | +nan | +0.04 | +nan |
| Chuva efetiva (mm) | Q1 | +0.00 | -0.03 | -0.02 | -0.04 | -0.04 | -0.08 | -0.05 | -0.02 | -0.02 | -0.05 | -0.03 | +0.01 | +0.01 | -0.02 | -0.00 | -0.05 | -0.04 | -0.09 | -0.06 | +0.00 | +0.01 | -0.03 | -0.01 | +0.01 | +0.01 | -0.02 | -0.00 |
| Chuva efetiva (mm) | M2 | +0.00 | -0.06 | -0.03 | -0.04 | -0.04 | -0.10 | -0.07 | -0.02 | -0.02 | -0.08 | -0.05 | +0.02 | +0.02 | -0.04 | -0.01 | -0.04 | -0.04 | -0.10 | -0.06 | +0.01 | +0.01 | -0.04 | -0.02 | +0.02 | +0.02 | -0.05 | -0.01 |
| Chuva efetiva (mm) | M3 | +0.00 | -0.06 | -0.03 | -0.04 | -0.04 | -0.11 | -0.07 | -0.02 | -0.02 | -0.08 | -0.05 | +0.01 | +0.00 | -0.06 | -0.03 | -0.06 | -0.06 | -0.12 | -0.09 | -0.00 | +0.00 | -0.06 | -0.03 | +0.00 | +0.00 | -0.07 | -0.03 |

## Parâmetros escolhidos no treino

- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 100000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 100000.0
- R1 mm: lambda 10.0
- R2 mm: lambda 100.0
- R1t mm: lambda 10.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 10.0
- R2 mm: lambda 100.0
- R1t mm: lambda 10.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 10.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 100000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 100000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 30.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 30.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 1000.0
- R1 raiz: lambda 30.0
- R2 raiz: lambda 1000.0
- R1t raiz: lambda 30.0
- R2t raiz: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 30.0
- R2 raiz: lambda 1000.0
- R1t raiz: lambda 30.0
- R2t raiz: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 30.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 30.0
- R2t raiz: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 100.0
- R1t mm: lambda 30.0
- R2t mm: lambda 100.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 10000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 10000.0
