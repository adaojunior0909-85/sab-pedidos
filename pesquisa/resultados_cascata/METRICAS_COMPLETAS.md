# Métricas completas: hoje (E0) × V1.8 estratificada (V18E, V18S), 2026, por variável, fonte, escala e região

Gerado por `pesquisa/cascata/metricas.py completas` com os mesmos pares estação × SAB dos testes da cascata (depois do controle de qualidade da precipitação; só dias ERA5). Viés = viés da soma; |viés| mediano = mediana por estação; MAE, RMSE e ubRMSE na unidade da variável (por dia ou por mês); r de Pearson; KGE de 2012 (r, β = μ SAB/μ verdade, γ = CV SAB/CV verdade); NSE. "Conjunto" junta todos os pares do grupo; "mediana" é a mediana das estações com pares suficientes (≥ 200 dias, ≥ 20 no SMAP, ≥ 6 meses). Escoamento só mensal.

## Resumo (Brasil)

| Variável (referência) | Escala | Lugar | Versão | Estações | Pares | Viés | |viés| mediano | MAE | RMSE | ubRMSE | r (conjunto · mediana) | β | γ | KGE (conjunto · mediana) | NSE (conjunto · mediana) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Precipitação (INMET convencionais; mm) | diária | Brasil | E0 | 106 | 20907 | -15.6% | 22.9% | 5.13 | 11.81 | 11.79 | 0.41 · 0.42 | 0.84 | 0.85 | 0.37 · 0.30 | 0.07 · 0.11 |
| Precipitação (INMET convencionais; mm) | diária | Brasil | V18E | 106 | 20907 | -11.3% | 20.7% | 5.22 | 11.96 | 11.95 | 0.41 · 0.41 | 0.89 | 0.85 | 0.38 · 0.32 | 0.05 · 0.10 |
| Precipitação (INMET convencionais; mm) | diária | Brasil | V18S | 106 | 20907 | -11.4% | 20.8% | 5.22 | 11.96 | 11.95 | 0.41 · 0.41 | 0.89 | 0.85 | 0.38 · 0.32 | 0.05 · 0.10 |
| Precipitação (INMET convencionais; mm) | mensal | Brasil | E0 | 60 | 306 | -11.6% | 21.4% | 47.65 | 75.76 | 74.15 | 0.80 · 0.89 | 0.88 | 1.06 | 0.76 · 0.71 | 0.61 · 0.64 |
| Precipitação (INMET convencionais; mm) | mensal | Brasil | V18E | 60 | 306 | -6.9% | 21.2% | 46.80 | 74.47 | 73.89 | 0.81 · 0.90 | 0.93 | 1.03 | 0.79 · 0.71 | 0.63 · 0.63 |
| Precipitação (INMET convencionais; mm) | mensal | Brasil | V18S | 60 | 306 | -7.1% | 21.2% | 46.71 | 74.46 | 73.86 | 0.81 · 0.90 | 0.93 | 1.03 | 0.79 · 0.71 | 0.63 · 0.63 |
| Precipitação (INMET automáticas; mm) | diária | Brasil | E0 | 519 | 102368 | -5.1% | 18.2% | 4.35 | 10.47 | 10.46 | 0.44 · 0.46 | 0.95 | 0.81 | 0.41 · 0.38 | 0.09 · 0.12 |
| Precipitação (INMET automáticas; mm) | diária | Brasil | V18E | 519 | 102368 | +0.8% | 17.8% | 4.47 | 10.68 | 10.68 | 0.44 · 0.46 | 1.01 | 0.81 | 0.41 · 0.37 | 0.05 · 0.10 |
| Precipitação (INMET automáticas; mm) | diária | Brasil | V18S | 519 | 102368 | +0.9% | 17.8% | 4.47 | 10.69 | 10.69 | 0.44 · 0.46 | 1.01 | 0.81 | 0.41 · 0.37 | 0.05 · 0.10 |
| Precipitação (INMET automáticas; mm) | mensal | Brasil | E0 | 452 | 2927 | -6.2% | 19.0% | 41.22 | 62.75 | 62.28 | 0.84 · 0.89 | 0.94 | 0.99 | 0.83 · 0.70 | 0.70 · 0.68 |
| Precipitação (INMET automáticas; mm) | mensal | Brasil | V18E | 452 | 2927 | -0.7% | 18.7% | 41.85 | 63.59 | 63.58 | 0.84 · 0.90 | 0.99 | 0.96 | 0.84 · 0.71 | 0.69 · 0.68 |
| Precipitação (INMET automáticas; mm) | mensal | Brasil | V18S | 452 | 2927 | -0.6% | 18.7% | 41.84 | 63.56 | 63.55 | 0.84 · 0.90 | 0.99 | 0.96 | 0.84 · 0.71 | 0.69 · 0.68 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Brasil | E0 | 45 | 12074 | -2.8% | 15.5% | 4.51 | 11.51 | 11.51 | 0.64 · 0.70 | 0.97 | 0.74 | 0.55 · 0.59 | 0.40 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Brasil | V18E | 45 | 12074 | +6.7% | 15.4% | 4.67 | 11.66 | 11.65 | 0.64 · 0.71 | 1.07 | 0.74 | 0.55 · 0.60 | 0.38 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Brasil | V18S | 45 | 12074 | +6.6% | 15.4% | 4.67 | 11.67 | 11.66 | 0.64 · 0.71 | 1.07 | 0.74 | 0.55 · 0.60 | 0.38 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Brasil | E0 | 45 | 346 | -3.8% | 17.1% | 67.76 | 100.11 | 99.91 | 0.60 · 0.79 | 0.96 | 0.70 | 0.50 · 0.63 | 0.35 · 0.41 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Brasil | V18E | 45 | 346 | +5.8% | 15.5% | 70.08 | 101.45 | 100.99 | 0.60 · 0.79 | 1.06 | 0.71 | 0.50 · 0.65 | 0.33 · 0.34 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Brasil | V18S | 45 | 346 | +5.7% | 15.5% | 70.42 | 101.92 | 101.47 | 0.59 · 0.79 | 1.06 | 0.71 | 0.50 · 0.60 | 0.32 · 0.34 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Brasil | E0 | 66 | 12377 | +1.1% | 3.2% | 2.49 | 3.35 | 3.34 | 0.78 · 0.78 | 1.01 | 0.93 | 0.77 · 0.75 | 0.58 · 0.54 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Brasil | V18E | 66 | 12377 | +1.1% | 3.2% | 2.49 | 3.35 | 3.34 | 0.78 · 0.78 | 1.01 | 0.93 | 0.77 · 0.75 | 0.58 · 0.54 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Brasil | V18S | 66 | 12377 | +1.1% | 3.2% | 2.49 | 3.35 | 3.34 | 0.78 · 0.78 | 1.01 | 0.93 | 0.77 · 0.75 | 0.58 · 0.54 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Brasil | E0 | 49 | 308 | +1.2% | 3.2% | 0.94 | 1.29 | 1.27 | 0.92 · 0.95 | 1.01 | 0.92 | 0.89 · 0.86 | 0.85 · 0.80 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Brasil | V18E | 49 | 308 | +1.2% | 3.2% | 0.94 | 1.29 | 1.27 | 0.92 · 0.95 | 1.01 | 0.92 | 0.89 · 0.86 | 0.85 · 0.80 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Brasil | V18S | 49 | 308 | +1.2% | 3.2% | 0.94 | 1.29 | 1.27 | 0.92 · 0.95 | 1.01 | 0.92 | 0.89 · 0.86 | 0.85 · 0.80 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Brasil | E0 | 92 | 17046 | +22.7% | 43.9% | 0.69 | 0.87 | 0.83 | 0.52 · 0.40 | 1.23 | 0.67 | 0.38 · 0.11 | 0.11 · -1.38 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Brasil | V18E | 92 | 17046 | +13.5% | 38.5% | 0.67 | 0.83 | 0.82 | 0.50 · 0.40 | 1.14 | 0.61 | 0.35 · 0.15 | 0.18 · -1.29 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Brasil | V18S | 92 | 17046 | +13.3% | 38.5% | 0.66 | 0.83 | 0.81 | 0.50 · 0.40 | 1.13 | 0.61 | 0.35 · 0.16 | 0.19 · -1.29 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Brasil | E0 | 61 | 436 | +21.0% | 45.7% | 0.49 | 0.61 | 0.56 | 0.64 · 0.64 | 1.21 | 0.67 | 0.47 · 0.06 | 0.27 · -8.26 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Brasil | V18E | 61 | 436 | +11.6% | 42.0% | 0.47 | 0.56 | 0.55 | 0.64 · 0.64 | 1.12 | 0.54 | 0.41 · 0.06 | 0.38 · -7.45 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Brasil | V18S | 61 | 436 | +11.3% | 39.7% | 0.47 | 0.56 | 0.55 | 0.64 · 0.64 | 1.11 | 0.54 | 0.41 · 0.06 | 0.38 · -6.51 |
| ETo (INMET convencionais; mm/dia) | diária | Brasil | E0 | 48 | 7166 | +5.5% | 8.5% | 0.60 | 0.78 | 0.74 | 0.84 · 0.84 | 1.05 | 0.98 | 0.83 · 0.80 | 0.64 · 0.59 |
| ETo (INMET convencionais; mm/dia) | diária | Brasil | V18E | 48 | 7166 | +4.1% | 7.3% | 0.57 | 0.74 | 0.73 | 0.84 · 0.84 | 1.04 | 0.94 | 0.82 · 0.80 | 0.67 · 0.61 |
| ETo (INMET convencionais; mm/dia) | diária | Brasil | V18S | 48 | 7166 | +4.1% | 7.3% | 0.57 | 0.74 | 0.73 | 0.84 · 0.84 | 1.04 | 0.94 | 0.82 · 0.80 | 0.67 · 0.61 |
| ETo (INMET convencionais; mm/dia) | mensal | Brasil | E0 | 29 | 166 | +4.5% | 6.1% | 0.31 | 0.40 | 0.36 | 0.94 · 0.95 | 1.05 | 1.05 | 0.91 · 0.85 | 0.81 · 0.63 |
| ETo (INMET convencionais; mm/dia) | mensal | Brasil | V18E | 29 | 166 | +3.4% | 5.6% | 0.28 | 0.36 | 0.33 | 0.94 · 0.95 | 1.03 | 0.99 | 0.93 · 0.86 | 0.85 · 0.72 |
| ETo (INMET convencionais; mm/dia) | mensal | Brasil | V18S | 29 | 166 | +3.4% | 5.6% | 0.28 | 0.36 | 0.33 | 0.94 · 0.95 | 1.03 | 0.99 | 0.93 · 0.86 | 0.85 · 0.72 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Brasil | E0 | 240 | 1659 | -37.5% | 47.4% | 23.21 | 36.00 | 33.39 | 0.55 · 0.78 | 0.62 | 1.52 | 0.21 · -0.14 | -0.01 · -1.10 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Brasil | V18E | 240 | 1659 | -15.8% | 35.6% | 21.24 | 34.52 | 34.05 | 0.63 · 0.82 | 0.84 | 1.41 | 0.43 · 0.01 | 0.08 · -0.78 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Brasil | V18S | 240 | 1659 | -15.8% | 35.6% | 21.24 | 34.54 | 34.07 | 0.64 · 0.82 | 0.84 | 1.41 | 0.43 · 0.01 | 0.08 · -0.77 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Brasil | E0 | 1996 | 237042 | -12.4% | 22.8% | 0.0957 | 0.1286 | 0.1236 | 0.64 · 0.65 | 0.88 | 0.94 | 0.62 · 0.36 | 0.33 · -0.74 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Brasil | V18E | 1995 | 237036 | -12.4% | 22.8% | 0.0957 | 0.1286 | 0.1236 | 0.64 · 0.65 | 0.88 | 0.94 | 0.62 · 0.36 | 0.33 · -0.74 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Brasil | V18S | 1995 | 237036 | -12.4% | 22.8% | 0.0957 | 0.1286 | 0.1236 | 0.64 · 0.65 | 0.88 | 0.94 | 0.62 · 0.36 | 0.33 · -0.74 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Brasil | E0 | 1989 | 21089 | -12.7% | 22.8% | 0.0890 | 0.1200 | 0.1143 | 0.67 · 0.78 | 0.87 | 0.98 | 0.64 · 0.35 | 0.35 · -1.61 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Brasil | V18E | 1989 | 21089 | -12.7% | 22.8% | 0.0890 | 0.1200 | 0.1143 | 0.67 · 0.78 | 0.87 | 0.98 | 0.64 · 0.35 | 0.35 · -1.61 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Brasil | V18S | 1989 | 21089 | -12.7% | 22.8% | 0.0890 | 0.1200 | 0.1143 | 0.67 · 0.78 | 0.87 | 0.98 | 0.64 · 0.35 | 0.35 · -1.61 |

## Por região

| Variável (referência) | Escala | Lugar | Versão | Estações | Pares | Viés | |viés| mediano | MAE | RMSE | ubRMSE | r (conjunto · mediana) | β | γ | KGE (conjunto · mediana) | NSE (conjunto · mediana) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Precipitação (INMET convencionais; mm) | diária | Brasil | E0 | 106 | 20907 | -15.6% | 22.9% | 5.13 | 11.81 | 11.79 | 0.41 · 0.42 | 0.84 | 0.85 | 0.37 · 0.30 | 0.07 · 0.11 |
| Precipitação (INMET convencionais; mm) | diária | Brasil | V18E | 106 | 20907 | -11.3% | 20.7% | 5.22 | 11.96 | 11.95 | 0.41 · 0.41 | 0.89 | 0.85 | 0.38 · 0.32 | 0.05 · 0.10 |
| Precipitação (INMET convencionais; mm) | diária | Brasil | V18S | 106 | 20907 | -11.4% | 20.8% | 5.22 | 11.96 | 11.95 | 0.41 · 0.41 | 0.89 | 0.85 | 0.38 · 0.32 | 0.05 · 0.10 |
| Precipitação (INMET convencionais; mm) | diária | Norte | E0 | 25 | 4606 | -7.4% | 22.7% | 7.49 | 14.84 | 14.83 | 0.31 · 0.35 | 0.93 | 0.77 | 0.27 · 0.23 | -0.07 · 0.03 |
| Precipitação (INMET convencionais; mm) | diária | Norte | V18E | 25 | 4606 | -7.4% | 22.7% | 7.49 | 14.84 | 14.83 | 0.31 · 0.35 | 0.93 | 0.77 | 0.27 · 0.23 | -0.07 · 0.03 |
| Precipitação (INMET convencionais; mm) | diária | Norte | V18S | 25 | 4606 | -7.4% | 22.7% | 7.49 | 14.84 | 14.84 | 0.31 · 0.35 | 0.93 | 0.77 | 0.27 · 0.23 | -0.07 · 0.03 |
| Precipitação (INMET convencionais; mm) | diária | Nordeste | E0 | 35 | 7477 | -22.8% | 26.1% | 3.67 | 9.62 | 9.59 | 0.45 · 0.41 | 0.77 | 0.94 | 0.40 · 0.28 | 0.11 · 0.09 |
| Precipitação (INMET convencionais; mm) | diária | Nordeste | V18E | 35 | 7477 | -13.5% | 22.8% | 3.81 | 10.00 | 9.99 | 0.44 · 0.41 | 0.87 | 0.96 | 0.43 · 0.30 | 0.04 · 0.03 |
| Precipitação (INMET convencionais; mm) | diária | Nordeste | V18S | 35 | 7477 | -13.4% | 22.8% | 3.81 | 10.00 | 9.99 | 0.44 · 0.41 | 0.87 | 0.96 | 0.43 · 0.30 | 0.04 · 0.03 |
| Precipitação (INMET convencionais; mm) | diária | Centro-Oeste | E0 | 13 | 2104 | -26.6% | 29.1% | 5.68 | 12.19 | 12.10 | 0.37 · 0.38 | 0.73 | 0.66 | 0.24 · 0.16 | 0.11 · 0.12 |
| Precipitação (INMET convencionais; mm) | diária | Centro-Oeste | V18E | 13 | 2104 | -16.9% | 22.3% | 5.91 | 12.29 | 12.25 | 0.37 · 0.38 | 0.83 | 0.66 | 0.26 · 0.20 | 0.10 · 0.10 |
| Precipitação (INMET convencionais; mm) | diária | Centro-Oeste | V18S | 13 | 2104 | -18.1% | 22.8% | 5.89 | 12.27 | 12.22 | 0.37 · 0.38 | 0.82 | 0.66 | 0.26 · 0.20 | 0.10 · 0.10 |
| Precipitação (INMET convencionais; mm) | diária | Sudeste | E0 | 25 | 5035 | -10.7% | 16.5% | 4.70 | 11.16 | 11.15 | 0.45 · 0.48 | 0.89 | 0.86 | 0.43 · 0.42 | 0.10 · 0.17 |
| Precipitação (INMET convencionais; mm) | diária | Sudeste | V18E | 25 | 5035 | -10.7% | 16.5% | 4.70 | 11.16 | 11.15 | 0.45 · 0.48 | 0.89 | 0.86 | 0.43 · 0.42 | 0.10 · 0.17 |
| Precipitação (INMET convencionais; mm) | diária | Sudeste | V18S | 25 | 5035 | -10.4% | 16.5% | 4.70 | 11.16 | 11.15 | 0.45 · 0.48 | 0.90 | 0.86 | 0.43 · 0.42 | 0.10 · 0.17 |
| Precipitação (INMET convencionais; mm) | diária | Sul | E0 | 8 | 1685 | -20.3% | 15.2% | 5.75 | 12.71 | 12.65 | 0.49 · 0.54 | 0.80 | 0.90 | 0.44 · 0.52 | 0.18 · 0.21 |
| Precipitação (INMET convencionais; mm) | diária | Sul | V18E | 8 | 1685 | -12.6% | 12.4% | 5.94 | 13.00 | 12.98 | 0.49 · 0.54 | 0.87 | 0.91 | 0.46 · 0.52 | 0.14 · 0.20 |
| Precipitação (INMET convencionais; mm) | diária | Sul | V18S | 8 | 1685 | -12.8% | 12.4% | 5.93 | 12.99 | 12.97 | 0.49 · 0.54 | 0.87 | 0.91 | 0.46 · 0.52 | 0.14 · 0.20 |
| Precipitação (INMET convencionais; mm) | mensal | Brasil | E0 | 60 | 306 | -11.6% | 21.4% | 47.65 | 75.76 | 74.15 | 0.80 · 0.89 | 0.88 | 1.06 | 0.76 · 0.71 | 0.61 · 0.64 |
| Precipitação (INMET convencionais; mm) | mensal | Brasil | V18E | 60 | 306 | -6.9% | 21.2% | 46.80 | 74.47 | 73.89 | 0.81 · 0.90 | 0.93 | 1.03 | 0.79 · 0.71 | 0.63 · 0.63 |
| Precipitação (INMET convencionais; mm) | mensal | Brasil | V18S | 60 | 306 | -7.1% | 21.2% | 46.71 | 74.46 | 73.86 | 0.81 · 0.90 | 0.93 | 1.03 | 0.79 · 0.71 | 0.63 · 0.63 |
| Precipitação (INMET convencionais; mm) | mensal | Norte | E0 | 12 | 44 | -6.0% | 19.9% | 57.29 | 84.98 | 84.43 | 0.78 · 0.83 | 0.94 | 1.25 | 0.66 · 0.62 | 0.45 · 0.56 |
| Precipitação (INMET convencionais; mm) | mensal | Norte | V18E | 12 | 44 | -6.0% | 19.9% | 57.29 | 84.98 | 84.43 | 0.78 · 0.83 | 0.94 | 1.25 | 0.66 · 0.62 | 0.45 · 0.56 |
| Precipitação (INMET convencionais; mm) | mensal | Norte | V18S | 12 | 44 | -5.8% | 19.4% | 57.19 | 84.92 | 84.39 | 0.78 · 0.83 | 0.94 | 1.25 | 0.66 · 0.62 | 0.45 · 0.56 |
| Precipitação (INMET convencionais; mm) | mensal | Nordeste | E0 | 17 | 90 | -10.9% | 21.1% | 28.73 | 46.49 | 45.25 | 0.91 · 0.95 | 0.89 | 0.97 | 0.85 · 0.75 | 0.81 · 0.83 |
| Precipitação (INMET convencionais; mm) | mensal | Nordeste | V18E | 17 | 90 | -1.5% | 15.1% | 28.22 | 44.95 | 44.93 | 0.91 · 0.94 | 0.98 | 0.94 | 0.89 · 0.81 | 0.83 · 0.86 |
| Precipitação (INMET convencionais; mm) | mensal | Nordeste | V18S | 17 | 90 | -1.5% | 15.1% | 28.38 | 45.04 | 45.02 | 0.91 · 0.94 | 0.99 | 0.95 | 0.89 · 0.81 | 0.83 · 0.86 |
| Precipitação (INMET convencionais; mm) | mensal | Centro-Oeste | E0 | 11 | 58 | -27.0% | 34.9% | 55.75 | 76.17 | 65.53 | 0.84 · 0.89 | 0.73 | 0.97 | 0.69 · 0.62 | 0.58 · 0.51 |
| Precipitação (INMET convencionais; mm) | mensal | Centro-Oeste | V18E | 11 | 58 | -17.1% | 27.6% | 51.10 | 69.27 | 64.75 | 0.84 · 0.89 | 0.83 | 0.93 | 0.75 · 0.70 | 0.65 · 0.61 |
| Precipitação (INMET convencionais; mm) | mensal | Centro-Oeste | V18S | 11 | 58 | -18.5% | 28.5% | 50.66 | 69.42 | 64.11 | 0.84 · 0.89 | 0.82 | 0.93 | 0.75 · 0.70 | 0.65 · 0.60 |
| Precipitação (INMET convencionais; mm) | mensal | Sudeste | E0 | 16 | 94 | -8.0% | 20.6% | 57.23 | 95.12 | 94.40 | 0.76 · 0.94 | 0.92 | 1.06 | 0.74 · 0.72 | 0.53 · 0.61 |
| Precipitação (INMET convencionais; mm) | mensal | Sudeste | V18E | 16 | 94 | -8.0% | 20.6% | 57.23 | 95.12 | 94.40 | 0.76 · 0.94 | 0.92 | 1.06 | 0.74 · 0.72 | 0.53 · 0.61 |
| Precipitação (INMET convencionais; mm) | mensal | Sudeste | V18S | 16 | 94 | -7.7% | 20.6% | 57.12 | 95.04 | 94.37 | 0.76 · 0.94 | 0.92 | 1.05 | 0.74 · 0.72 | 0.53 · 0.61 |
| Precipitação (INMET convencionais; mm) | mensal | Sul | E0 | 4 | 20 | -0.8% | 7.1% | 43.02 | 53.38 | 53.37 | 0.79 · 0.78 | 0.99 | 0.92 | 0.77 · 0.75 | 0.61 · 0.60 |
| Precipitação (INMET convencionais; mm) | mensal | Sul | V18E | 4 | 20 | +8.7% | 10.6% | 45.82 | 58.55 | 57.15 | 0.78 · 0.77 | 1.09 | 0.93 | 0.75 · 0.72 | 0.53 · 0.50 |
| Precipitação (INMET convencionais; mm) | mensal | Sul | V18S | 4 | 20 | +8.5% | 10.4% | 45.76 | 58.42 | 57.07 | 0.78 · 0.77 | 1.08 | 0.93 | 0.75 · 0.72 | 0.53 · 0.50 |
| Precipitação (INMET automáticas; mm) | diária | Brasil | E0 | 519 | 102368 | -5.1% | 18.2% | 4.35 | 10.47 | 10.46 | 0.44 · 0.46 | 0.95 | 0.81 | 0.41 · 0.38 | 0.09 · 0.12 |
| Precipitação (INMET automáticas; mm) | diária | Brasil | V18E | 519 | 102368 | +0.8% | 17.8% | 4.47 | 10.68 | 10.68 | 0.44 · 0.46 | 1.01 | 0.81 | 0.41 · 0.37 | 0.05 · 0.10 |
| Precipitação (INMET automáticas; mm) | diária | Brasil | V18S | 519 | 102368 | +0.9% | 17.8% | 4.47 | 10.69 | 10.69 | 0.44 · 0.46 | 1.01 | 0.81 | 0.41 · 0.37 | 0.05 · 0.10 |
| Precipitação (INMET automáticas; mm) | diária | Norte | E0 | 54 | 10636 | -4.9% | 17.8% | 6.24 | 13.69 | 13.69 | 0.33 · 0.36 | 0.95 | 0.77 | 0.29 · 0.28 | -0.05 · -0.01 |
| Precipitação (INMET automáticas; mm) | diária | Norte | V18E | 54 | 10636 | -4.9% | 17.8% | 6.24 | 13.69 | 13.69 | 0.33 · 0.36 | 0.95 | 0.77 | 0.29 · 0.28 | -0.05 · -0.01 |
| Precipitação (INMET automáticas; mm) | diária | Norte | V18S | 54 | 10636 | -4.5% | 17.3% | 6.25 | 13.71 | 13.70 | 0.33 · 0.36 | 0.96 | 0.77 | 0.29 · 0.28 | -0.06 · -0.01 |
| Precipitação (INMET automáticas; mm) | diária | Nordeste | E0 | 91 | 12669 | -10.2% | 27.2% | 3.22 | 9.13 | 9.13 | 0.35 · 0.34 | 0.90 | 0.83 | 0.33 · 0.25 | -0.03 · -0.01 |
| Precipitação (INMET automáticas; mm) | diária | Nordeste | V18E | 91 | 12669 | +0.1% | 25.5% | 3.37 | 9.54 | 9.54 | 0.35 · 0.34 | 1.00 | 0.84 | 0.33 · 0.21 | -0.12 · -0.04 |
| Precipitação (INMET automáticas; mm) | diária | Nordeste | V18S | 91 | 12669 | -0.2% | 25.5% | 3.37 | 9.53 | 9.53 | 0.35 · 0.34 | 1.00 | 0.84 | 0.33 · 0.21 | -0.12 · -0.04 |
| Precipitação (INMET automáticas; mm) | diária | Centro-Oeste | E0 | 101 | 20204 | -17.3% | 26.5% | 4.16 | 10.06 | 10.04 | 0.35 · 0.36 | 0.83 | 0.77 | 0.29 · 0.28 | 0.03 · 0.03 |
| Precipitação (INMET automáticas; mm) | diária | Centro-Oeste | V18E | 101 | 20204 | -3.0% | 17.6% | 4.44 | 10.48 | 10.48 | 0.34 · 0.36 | 0.97 | 0.78 | 0.30 · 0.28 | -0.05 · -0.04 |
| Precipitação (INMET automáticas; mm) | diária | Centro-Oeste | V18S | 101 | 20204 | -3.5% | 17.5% | 4.42 | 10.46 | 10.46 | 0.34 · 0.36 | 0.96 | 0.78 | 0.30 · 0.28 | -0.05 · -0.04 |
| Precipitação (INMET automáticas; mm) | diária | Sudeste | E0 | 137 | 33868 | -5.5% | 16.4% | 4.16 | 10.00 | 10.00 | 0.48 · 0.50 | 0.95 | 0.81 | 0.44 · 0.43 | 0.15 · 0.16 |
| Precipitação (INMET automáticas; mm) | diária | Sudeste | V18E | 137 | 33868 | -5.5% | 16.4% | 4.16 | 10.00 | 10.00 | 0.48 · 0.50 | 0.95 | 0.81 | 0.44 · 0.43 | 0.15 · 0.16 |
| Precipitação (INMET automáticas; mm) | diária | Sudeste | V18S | 137 | 33868 | -5.2% | 16.4% | 4.17 | 10.01 | 10.01 | 0.48 · 0.50 | 0.95 | 0.81 | 0.44 · 0.43 | 0.15 · 0.16 |
| Precipitação (INMET automáticas; mm) | diária | Sul | E0 | 136 | 24991 | +5.3% | 9.3% | 4.52 | 10.45 | 10.45 | 0.53 · 0.56 | 1.05 | 0.82 | 0.49 · 0.51 | 0.17 · 0.22 |
| Precipitação (INMET automáticas; mm) | diária | Sul | V18E | 136 | 24991 | +14.8% | 16.6% | 4.72 | 10.83 | 10.81 | 0.53 · 0.57 | 1.15 | 0.82 | 0.48 · 0.50 | 0.10 · 0.20 |
| Precipitação (INMET automáticas; mm) | diária | Sul | V18S | 136 | 24991 | +14.9% | 16.3% | 4.73 | 10.85 | 10.83 | 0.53 · 0.57 | 1.15 | 0.82 | 0.48 · 0.50 | 0.10 · 0.20 |
| Precipitação (INMET automáticas; mm) | mensal | Brasil | E0 | 452 | 2927 | -6.2% | 19.0% | 41.22 | 62.75 | 62.28 | 0.84 · 0.89 | 0.94 | 0.99 | 0.83 · 0.70 | 0.70 · 0.68 |
| Precipitação (INMET automáticas; mm) | mensal | Brasil | V18E | 452 | 2927 | -0.7% | 18.7% | 41.85 | 63.59 | 63.58 | 0.84 · 0.90 | 0.99 | 0.96 | 0.84 · 0.71 | 0.69 · 0.68 |
| Precipitação (INMET automáticas; mm) | mensal | Brasil | V18S | 452 | 2927 | -0.6% | 18.7% | 41.84 | 63.56 | 63.55 | 0.84 · 0.90 | 0.99 | 0.96 | 0.84 · 0.71 | 0.69 · 0.68 |
| Precipitação (INMET automáticas; mm) | mensal | Norte | E0 | 46 | 314 | -4.6% | 19.3% | 59.11 | 90.60 | 90.26 | 0.85 · 0.91 | 0.95 | 1.00 | 0.84 · 0.77 | 0.71 · 0.69 |
| Precipitação (INMET automáticas; mm) | mensal | Norte | V18E | 46 | 314 | -4.6% | 19.3% | 59.11 | 90.60 | 90.26 | 0.85 · 0.91 | 0.95 | 1.00 | 0.84 · 0.77 | 0.71 · 0.69 |
| Precipitação (INMET automáticas; mm) | mensal | Norte | V18S | 46 | 314 | -4.2% | 19.3% | 58.99 | 90.26 | 89.97 | 0.85 · 0.91 | 0.96 | 1.00 | 0.85 · 0.77 | 0.71 · 0.69 |
| Precipitação (INMET automáticas; mm) | mensal | Nordeste | E0 | 70 | 356 | -11.0% | 24.0% | 33.80 | 55.61 | 54.76 | 0.85 · 0.84 | 0.89 | 0.96 | 0.81 · 0.65 | 0.71 · 0.63 |
| Precipitação (INMET automáticas; mm) | mensal | Nordeste | V18E | 70 | 356 | -1.0% | 24.7% | 35.38 | 57.48 | 57.47 | 0.84 · 0.85 | 0.99 | 0.95 | 0.83 · 0.65 | 0.69 · 0.61 |
| Precipitação (INMET automáticas; mm) | mensal | Nordeste | V18S | 70 | 356 | -1.3% | 24.5% | 35.28 | 57.51 | 57.50 | 0.84 · 0.85 | 0.99 | 0.95 | 0.83 · 0.65 | 0.69 · 0.61 |
| Precipitação (INMET automáticas; mm) | mensal | Centro-Oeste | E0 | 94 | 581 | -19.1% | 29.2% | 42.09 | 62.15 | 58.81 | 0.82 · 0.88 | 0.81 | 1.05 | 0.73 · 0.62 | 0.63 · 0.56 |
| Precipitação (INMET automáticas; mm) | mensal | Centro-Oeste | V18E | 94 | 581 | -4.2% | 22.0% | 40.67 | 61.33 | 61.17 | 0.81 · 0.89 | 0.96 | 0.99 | 0.81 · 0.68 | 0.64 · 0.60 |
| Precipitação (INMET automáticas; mm) | mensal | Centro-Oeste | V18S | 94 | 581 | -4.7% | 22.2% | 40.77 | 61.43 | 61.22 | 0.81 · 0.89 | 0.95 | 1.00 | 0.80 · 0.68 | 0.63 · 0.60 |
| Precipitação (INMET automáticas; mm) | mensal | Sudeste | E0 | 131 | 1046 | -6.0% | 18.0% | 39.64 | 61.09 | 60.62 | 0.86 · 0.94 | 0.94 | 0.99 | 0.84 · 0.75 | 0.72 · 0.76 |
| Precipitação (INMET automáticas; mm) | mensal | Sudeste | V18E | 131 | 1046 | -6.0% | 18.0% | 39.64 | 61.09 | 60.62 | 0.86 · 0.94 | 0.94 | 0.99 | 0.84 · 0.75 | 0.72 · 0.76 |
| Precipitação (INMET automáticas; mm) | mensal | Sudeste | V18S | 131 | 1046 | -5.7% | 18.0% | 39.58 | 61.00 | 60.57 | 0.86 · 0.94 | 0.94 | 0.99 | 0.85 · 0.75 | 0.72 · 0.76 |
| Precipitação (INMET automáticas; mm) | mensal | Sul | E0 | 111 | 630 | +3.7% | 7.7% | 38.33 | 51.93 | 51.69 | 0.79 · 0.82 | 1.04 | 0.89 | 0.76 · 0.64 | 0.61 · 0.57 |
| Precipitação (INMET automáticas; mm) | mensal | Sul | V18E | 111 | 630 | +12.7% | 16.2% | 41.65 | 56.24 | 53.61 | 0.79 · 0.84 | 1.13 | 0.90 | 0.74 · 0.65 | 0.54 · 0.48 |
| Precipitação (INMET automáticas; mm) | mensal | Sul | V18S | 111 | 630 | +12.8% | 16.2% | 41.76 | 56.39 | 53.72 | 0.79 · 0.84 | 1.13 | 0.90 | 0.74 · 0.65 | 0.54 · 0.48 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Brasil | E0 | 45 | 12074 | -2.8% | 15.5% | 4.51 | 11.51 | 11.51 | 0.64 · 0.70 | 0.97 | 0.74 | 0.55 · 0.59 | 0.40 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Brasil | V18E | 45 | 12074 | +6.7% | 15.4% | 4.67 | 11.66 | 11.65 | 0.64 · 0.71 | 1.07 | 0.74 | 0.55 · 0.60 | 0.38 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Brasil | V18S | 45 | 12074 | +6.6% | 15.4% | 4.67 | 11.67 | 11.66 | 0.64 · 0.71 | 1.07 | 0.74 | 0.55 · 0.60 | 0.38 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Sul | E0 | 45 | 12074 | -2.8% | 15.5% | 4.51 | 11.51 | 11.51 | 0.64 · 0.70 | 0.97 | 0.74 | 0.55 · 0.59 | 0.40 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Sul | V18E | 45 | 12074 | +6.7% | 15.4% | 4.67 | 11.66 | 11.65 | 0.64 · 0.71 | 1.07 | 0.74 | 0.55 · 0.60 | 0.38 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | diária | Sul | V18S | 45 | 12074 | +6.6% | 15.4% | 4.67 | 11.67 | 11.66 | 0.64 · 0.71 | 1.07 | 0.74 | 0.55 · 0.60 | 0.38 · 0.47 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Brasil | E0 | 45 | 346 | -3.8% | 17.1% | 67.76 | 100.11 | 99.91 | 0.60 · 0.79 | 0.96 | 0.70 | 0.50 · 0.63 | 0.35 · 0.41 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Brasil | V18E | 45 | 346 | +5.8% | 15.5% | 70.08 | 101.45 | 100.99 | 0.60 · 0.79 | 1.06 | 0.71 | 0.50 · 0.65 | 0.33 · 0.34 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Brasil | V18S | 45 | 346 | +5.7% | 15.5% | 70.42 | 101.92 | 101.47 | 0.59 · 0.79 | 1.06 | 0.71 | 0.50 · 0.60 | 0.32 · 0.34 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Sul | E0 | 45 | 346 | -3.8% | 17.1% | 67.76 | 100.11 | 99.91 | 0.60 · 0.79 | 0.96 | 0.70 | 0.50 · 0.63 | 0.35 · 0.41 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Sul | V18E | 45 | 346 | +5.8% | 15.5% | 70.08 | 101.45 | 100.99 | 0.60 · 0.79 | 1.06 | 0.71 | 0.50 · 0.65 | 0.33 · 0.34 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | mensal | Sul | V18S | 45 | 346 | +5.7% | 15.5% | 70.42 | 101.92 | 101.47 | 0.59 · 0.79 | 1.06 | 0.71 | 0.50 · 0.60 | 0.32 · 0.34 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Brasil | E0 | 66 | 12377 | +1.1% | 3.2% | 2.49 | 3.35 | 3.34 | 0.78 · 0.78 | 1.01 | 0.93 | 0.77 · 0.75 | 0.58 · 0.54 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Brasil | V18E | 66 | 12377 | +1.1% | 3.2% | 2.49 | 3.35 | 3.34 | 0.78 · 0.78 | 1.01 | 0.93 | 0.77 · 0.75 | 0.58 · 0.54 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Brasil | V18S | 66 | 12377 | +1.1% | 3.2% | 2.49 | 3.35 | 3.34 | 0.78 · 0.78 | 1.01 | 0.93 | 0.77 · 0.75 | 0.58 · 0.54 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Norte | E0 | 16 | 2663 | +3.9% | 2.5% | 2.81 | 3.77 | 3.71 | 0.64 · 0.64 | 1.04 | 0.84 | 0.60 · 0.58 | 0.33 · 0.37 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Norte | V18E | 16 | 2663 | +3.9% | 2.5% | 2.81 | 3.77 | 3.71 | 0.64 · 0.64 | 1.04 | 0.84 | 0.60 · 0.58 | 0.33 · 0.37 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Norte | V18S | 16 | 2663 | +3.9% | 2.5% | 2.81 | 3.77 | 3.71 | 0.64 · 0.64 | 1.04 | 0.84 | 0.60 · 0.58 | 0.33 · 0.37 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Nordeste | E0 | 27 | 5181 | +0.5% | 3.4% | 2.52 | 3.39 | 3.38 | 0.76 · 0.79 | 1.00 | 0.94 | 0.75 · 0.77 | 0.54 · 0.55 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Nordeste | V18E | 27 | 5181 | +0.5% | 3.4% | 2.52 | 3.39 | 3.38 | 0.76 · 0.79 | 1.00 | 0.94 | 0.75 · 0.77 | 0.54 · 0.55 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Nordeste | V18S | 27 | 5181 | +0.5% | 3.4% | 2.52 | 3.39 | 3.38 | 0.76 · 0.79 | 1.00 | 0.94 | 0.75 · 0.77 | 0.54 · 0.55 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Centro-Oeste | E0 | 6 | 1313 | +0.7% | 3.3% | 2.29 | 3.05 | 3.05 | 0.73 · 0.74 | 1.01 | 0.86 | 0.69 · 0.71 | 0.51 · 0.51 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Centro-Oeste | V18E | 6 | 1313 | +0.7% | 3.3% | 2.29 | 3.05 | 3.05 | 0.73 · 0.74 | 1.01 | 0.86 | 0.69 · 0.71 | 0.51 · 0.51 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Centro-Oeste | V18S | 6 | 1313 | +0.7% | 3.3% | 2.29 | 3.05 | 3.05 | 0.73 · 0.74 | 1.01 | 0.86 | 0.69 · 0.71 | 0.51 · 0.51 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Sudeste | E0 | 13 | 2557 | +0.4% | 2.7% | 2.26 | 3.00 | 3.00 | 0.83 · 0.82 | 1.00 | 1.00 | 0.83 · 0.81 | 0.66 · 0.64 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Sudeste | V18E | 13 | 2557 | +0.4% | 2.7% | 2.26 | 3.00 | 3.00 | 0.83 · 0.82 | 1.00 | 1.00 | 0.83 · 0.81 | 0.66 · 0.64 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Sudeste | V18S | 13 | 2557 | +0.4% | 2.7% | 2.26 | 3.00 | 3.00 | 0.83 · 0.82 | 1.00 | 1.00 | 0.83 · 0.81 | 0.66 · 0.64 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Sul | E0 | 4 | 663 | -1.1% | 4.3% | 2.28 | 3.10 | 3.10 | 0.90 · 0.90 | 0.99 | 1.00 | 0.90 · 0.88 | 0.80 · 0.78 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Sul | V18E | 4 | 663 | -1.1% | 4.3% | 2.28 | 3.10 | 3.10 | 0.90 · 0.90 | 0.99 | 1.00 | 0.90 · 0.88 | 0.80 · 0.78 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | diária | Sul | V18S | 4 | 663 | -1.1% | 4.3% | 2.28 | 3.10 | 3.10 | 0.90 · 0.90 | 0.99 | 1.00 | 0.90 · 0.88 | 0.80 · 0.78 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Brasil | E0 | 49 | 308 | +1.2% | 3.2% | 0.94 | 1.29 | 1.27 | 0.92 · 0.95 | 1.01 | 0.92 | 0.89 · 0.86 | 0.85 · 0.80 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Brasil | V18E | 49 | 308 | +1.2% | 3.2% | 0.94 | 1.29 | 1.27 | 0.92 · 0.95 | 1.01 | 0.92 | 0.89 · 0.86 | 0.85 · 0.80 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Brasil | V18S | 49 | 308 | +1.2% | 3.2% | 0.94 | 1.29 | 1.27 | 0.92 · 0.95 | 1.01 | 0.92 | 0.89 · 0.86 | 0.85 · 0.80 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Norte | E0 | 9 | 61 | +5.0% | 2.5% | 1.33 | 1.85 | 1.62 | 0.84 · 0.81 | 1.05 | 0.64 | 0.60 · 0.57 | 0.58 · 0.32 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Norte | V18E | 9 | 61 | +5.0% | 2.5% | 1.33 | 1.85 | 1.62 | 0.84 · 0.81 | 1.05 | 0.64 | 0.60 · 0.57 | 0.58 · 0.32 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Norte | V18S | 9 | 61 | +5.0% | 2.5% | 1.33 | 1.85 | 1.62 | 0.84 · 0.81 | 1.05 | 0.64 | 0.60 · 0.57 | 0.58 · 0.32 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Nordeste | E0 | 22 | 124 | +0.3% | 3.3% | 0.96 | 1.27 | 1.27 | 0.92 · 0.97 | 1.00 | 0.95 | 0.91 · 0.91 | 0.85 · 0.88 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Nordeste | V18E | 22 | 124 | +0.3% | 3.3% | 0.96 | 1.27 | 1.27 | 0.92 · 0.97 | 1.00 | 0.95 | 0.91 · 0.91 | 0.85 · 0.88 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Nordeste | V18S | 22 | 124 | +0.3% | 3.3% | 0.96 | 1.27 | 1.27 | 0.92 · 0.97 | 1.00 | 0.95 | 0.91 · 0.91 | 0.85 · 0.88 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Centro-Oeste | E0 | 5 | 38 | +0.5% | 2.7% | 0.86 | 1.01 | 1.01 | 0.84 · 0.88 | 1.01 | 0.78 | 0.73 · 0.75 | 0.69 · 0.58 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Centro-Oeste | V18E | 5 | 38 | +0.5% | 2.7% | 0.86 | 1.01 | 1.01 | 0.84 · 0.88 | 1.01 | 0.78 | 0.73 · 0.75 | 0.69 · 0.58 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Centro-Oeste | V18S | 5 | 38 | +0.5% | 2.7% | 0.86 | 1.01 | 1.01 | 0.84 · 0.88 | 1.01 | 0.78 | 0.73 · 0.75 | 0.69 · 0.58 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Sudeste | E0 | 10 | 65 | +0.5% | 3.0% | 0.67 | 0.89 | 0.89 | 0.94 · 0.96 | 1.01 | 1.00 | 0.94 · 0.88 | 0.89 · 0.85 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Sudeste | V18E | 10 | 65 | +0.5% | 3.0% | 0.67 | 0.89 | 0.89 | 0.94 · 0.96 | 1.01 | 1.00 | 0.94 · 0.88 | 0.89 · 0.85 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Sudeste | V18S | 10 | 65 | +0.5% | 3.0% | 0.67 | 0.89 | 0.89 | 0.94 · 0.96 | 1.01 | 1.00 | 0.94 · 0.88 | 0.89 · 0.85 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Sul | E0 | 3 | 20 | -0.9% | 4.2% | 0.70 | 0.83 | 0.81 | 0.99 · 0.99 | 0.99 | 0.99 | 0.98 · 0.91 | 0.97 · 0.96 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Sul | V18E | 3 | 20 | -0.9% | 4.2% | 0.70 | 0.83 | 0.81 | 0.99 · 0.99 | 0.99 | 0.99 | 0.98 · 0.91 | 0.97 · 0.96 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | mensal | Sul | V18S | 3 | 20 | -0.9% | 4.2% | 0.70 | 0.83 | 0.81 | 0.99 · 0.99 | 0.99 | 0.99 | 0.98 · 0.91 | 0.97 · 0.96 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Brasil | E0 | 92 | 17046 | +22.7% | 43.9% | 0.69 | 0.87 | 0.83 | 0.52 · 0.40 | 1.23 | 0.67 | 0.38 · 0.11 | 0.11 · -1.38 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Brasil | V18E | 92 | 17046 | +13.5% | 38.5% | 0.67 | 0.83 | 0.82 | 0.50 · 0.40 | 1.14 | 0.61 | 0.35 · 0.15 | 0.18 · -1.29 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Brasil | V18S | 92 | 17046 | +13.3% | 38.5% | 0.66 | 0.83 | 0.81 | 0.50 · 0.40 | 1.13 | 0.61 | 0.35 · 0.16 | 0.19 · -1.29 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Norte | E0 | 23 | 4339 | +37.8% | 65.3% | 0.66 | 0.81 | 0.76 | 0.15 · 0.21 | 1.38 | 0.57 | -0.02 · -0.38 | -0.56 · -2.24 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Norte | V18E | 23 | 4339 | +37.8% | 65.3% | 0.66 | 0.81 | 0.76 | 0.15 · 0.21 | 1.38 | 0.57 | -0.02 · -0.38 | -0.56 · -2.24 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Norte | V18S | 23 | 4339 | +37.6% | 65.3% | 0.65 | 0.81 | 0.76 | 0.15 · 0.21 | 1.38 | 0.57 | -0.02 · -0.38 | -0.56 · -2.24 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Nordeste | E0 | 31 | 5471 | +22.2% | 32.4% | 0.77 | 0.96 | 0.89 | 0.48 · 0.52 | 1.22 | 0.63 | 0.32 · 0.25 | -0.01 · -1.20 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Nordeste | V18E | 31 | 5471 | +2.3% | 25.9% | 0.69 | 0.85 | 0.85 | 0.49 · 0.52 | 1.02 | 0.62 | 0.36 · 0.24 | 0.21 · -0.28 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Nordeste | V18S | 31 | 5471 | +2.1% | 25.6% | 0.69 | 0.85 | 0.85 | 0.49 · 0.52 | 1.02 | 0.62 | 0.36 · 0.25 | 0.22 · -0.28 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Centro-Oeste | E0 | 12 | 2167 | +43.6% | 114.0% | 0.61 | 0.75 | 0.67 | 0.44 · 0.44 | 1.44 | 0.57 | 0.17 · 0.14 | -0.21 · -2.05 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Centro-Oeste | V18E | 12 | 2167 | +43.6% | 114.0% | 0.61 | 0.75 | 0.67 | 0.44 · 0.44 | 1.44 | 0.57 | 0.17 · 0.14 | -0.21 · -2.05 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Centro-Oeste | V18S | 12 | 2167 | +43.6% | 114.0% | 0.61 | 0.75 | 0.67 | 0.44 · 0.44 | 1.44 | 0.57 | 0.17 · 0.14 | -0.21 · -2.05 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Sudeste | E0 | 18 | 3738 | +19.5% | 46.5% | 0.69 | 0.88 | 0.86 | 0.31 · 0.44 | 1.20 | 0.55 | 0.15 · 0.12 | -0.07 · -0.98 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Sudeste | V18E | 18 | 3738 | +19.5% | 46.5% | 0.69 | 0.88 | 0.86 | 0.31 · 0.44 | 1.20 | 0.55 | 0.15 · 0.12 | -0.07 · -0.98 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Sudeste | V18S | 18 | 3738 | +18.8% | 46.5% | 0.69 | 0.88 | 0.86 | 0.31 · 0.44 | 1.19 | 0.55 | 0.15 · 0.14 | -0.07 · -0.91 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Sul | E0 | 8 | 1331 | -10.5% | 19.8% | 0.61 | 0.79 | 0.78 | 0.56 · 0.53 | 0.89 | 0.85 | 0.53 · 0.50 | 0.24 · 0.08 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Sul | V18E | 8 | 1331 | -10.5% | 19.8% | 0.61 | 0.79 | 0.78 | 0.56 · 0.53 | 0.89 | 0.85 | 0.53 · 0.50 | 0.24 · 0.08 |
| Vento a 2 m (INMET convencionais; m/s) | diária | Sul | V18S | 8 | 1331 | -10.5% | 19.8% | 0.61 | 0.79 | 0.78 | 0.56 · 0.53 | 0.89 | 0.85 | 0.53 · 0.50 | 0.24 · 0.08 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Brasil | E0 | 61 | 436 | +21.0% | 45.7% | 0.49 | 0.61 | 0.56 | 0.64 · 0.64 | 1.21 | 0.67 | 0.47 · 0.06 | 0.27 · -8.26 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Brasil | V18E | 61 | 436 | +11.6% | 42.0% | 0.47 | 0.56 | 0.55 | 0.64 · 0.64 | 1.12 | 0.54 | 0.41 · 0.06 | 0.38 · -7.45 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Brasil | V18S | 61 | 436 | +11.3% | 39.7% | 0.47 | 0.56 | 0.55 | 0.64 · 0.64 | 1.11 | 0.54 | 0.41 · 0.06 | 0.38 · -6.51 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Norte | E0 | 17 | 119 | +28.3% | 69.6% | 0.47 | 0.54 | 0.50 | 0.23 · 0.31 | 1.28 | 0.41 | -0.01 · -0.27 | -0.23 · -15.63 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Norte | V18E | 17 | 119 | +28.3% | 69.6% | 0.47 | 0.54 | 0.50 | 0.23 · 0.31 | 1.28 | 0.41 | -0.01 · -0.27 | -0.23 · -15.63 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Norte | V18S | 17 | 119 | +28.1% | 68.4% | 0.47 | 0.54 | 0.50 | 0.24 · 0.31 | 1.28 | 0.41 | -0.00 · -0.27 | -0.22 · -15.63 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Nordeste | E0 | 20 | 144 | +22.6% | 33.5% | 0.57 | 0.73 | 0.63 | 0.57 · 0.81 | 1.23 | 0.61 | 0.38 · 0.24 | 0.05 · -3.10 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Nordeste | V18E | 20 | 144 | +2.7% | 25.5% | 0.51 | 0.61 | 0.61 | 0.59 · 0.81 | 1.03 | 0.58 | 0.41 · 0.32 | 0.34 · -1.04 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Nordeste | V18S | 20 | 144 | +2.4% | 25.5% | 0.51 | 0.61 | 0.61 | 0.59 · 0.81 | 1.02 | 0.59 | 0.42 · 0.32 | 0.34 · -0.83 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Centro-Oeste | E0 | 8 | 63 | +38.0% | 87.4% | 0.45 | 0.51 | 0.40 | 0.57 · 0.63 | 1.38 | 0.34 | 0.13 · 0.22 | -0.11 · -10.65 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Centro-Oeste | V18E | 8 | 63 | +38.0% | 87.4% | 0.45 | 0.51 | 0.40 | 0.57 · 0.63 | 1.38 | 0.34 | 0.13 · 0.22 | -0.11 · -10.65 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Centro-Oeste | V18S | 8 | 63 | +38.0% | 87.4% | 0.45 | 0.51 | 0.40 | 0.57 · 0.63 | 1.38 | 0.34 | 0.13 · 0.22 | -0.11 · -10.65 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Sudeste | E0 | 13 | 97 | +7.0% | 40.9% | 0.48 | 0.57 | 0.57 | 0.44 · 0.77 | 1.07 | 0.31 | 0.11 · 0.32 | 0.17 · -9.48 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Sudeste | V18E | 13 | 97 | +7.0% | 40.9% | 0.48 | 0.57 | 0.57 | 0.44 · 0.77 | 1.07 | 0.31 | 0.11 · 0.32 | 0.17 · -9.48 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Sudeste | V18S | 13 | 97 | +6.3% | 40.9% | 0.48 | 0.57 | 0.57 | 0.44 · 0.77 | 1.06 | 0.31 | 0.11 · 0.32 | 0.17 · -8.61 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Sul | E0 | 3 | 13 | -8.5% | 7.9% | 0.15 | 0.19 | 0.15 | 0.44 · 0.43 | 0.92 | 1.45 | 0.27 · 0.28 | -1.55 · -1.65 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Sul | V18E | 3 | 13 | -8.5% | 7.9% | 0.15 | 0.19 | 0.15 | 0.44 · 0.43 | 0.92 | 1.45 | 0.27 · 0.28 | -1.55 · -1.65 |
| Vento a 2 m (INMET convencionais; m/s) | mensal | Sul | V18S | 3 | 13 | -8.5% | 7.9% | 0.15 | 0.19 | 0.15 | 0.44 · 0.43 | 0.92 | 1.45 | 0.27 · 0.28 | -1.55 · -1.65 |
| ETo (INMET convencionais; mm/dia) | diária | Brasil | E0 | 48 | 7166 | +5.5% | 8.5% | 0.60 | 0.78 | 0.74 | 0.84 · 0.84 | 1.05 | 0.98 | 0.83 · 0.80 | 0.64 · 0.59 |
| ETo (INMET convencionais; mm/dia) | diária | Brasil | V18E | 48 | 7166 | +4.1% | 7.3% | 0.57 | 0.74 | 0.73 | 0.84 · 0.84 | 1.04 | 0.94 | 0.82 · 0.80 | 0.67 · 0.61 |
| ETo (INMET convencionais; mm/dia) | diária | Brasil | V18S | 48 | 7166 | +4.1% | 7.3% | 0.57 | 0.74 | 0.73 | 0.84 · 0.84 | 1.04 | 0.94 | 0.82 · 0.80 | 0.67 · 0.61 |
| ETo (INMET convencionais; mm/dia) | diária | Norte | E0 | 13 | 2133 | +6.2% | 7.9% | 0.66 | 0.84 | 0.81 | 0.68 · 0.72 | 1.06 | 0.85 | 0.64 · 0.65 | 0.36 · 0.33 |
| ETo (INMET convencionais; mm/dia) | diária | Norte | V18E | 13 | 2133 | +6.2% | 7.9% | 0.66 | 0.84 | 0.81 | 0.68 · 0.72 | 1.06 | 0.85 | 0.64 · 0.65 | 0.36 · 0.33 |
| ETo (INMET convencionais; mm/dia) | diária | Norte | V18S | 13 | 2133 | +6.1% | 7.9% | 0.66 | 0.84 | 0.81 | 0.68 · 0.72 | 1.06 | 0.85 | 0.64 · 0.65 | 0.36 · 0.33 |
| ETo (INMET convencionais; mm/dia) | diária | Nordeste | E0 | 19 | 2516 | +8.9% | 10.6% | 0.69 | 0.87 | 0.77 | 0.85 · 0.87 | 1.09 | 0.94 | 0.82 · 0.81 | 0.61 · 0.65 |
| ETo (INMET convencionais; mm/dia) | diária | Nordeste | V18E | 19 | 2516 | +5.4% | 8.2% | 0.61 | 0.79 | 0.75 | 0.85 · 0.87 | 1.05 | 0.91 | 0.81 · 0.80 | 0.68 · 0.66 |
| ETo (INMET convencionais; mm/dia) | diária | Nordeste | V18S | 19 | 2516 | +5.4% | 7.8% | 0.61 | 0.79 | 0.75 | 0.85 · 0.87 | 1.05 | 0.91 | 0.81 · 0.80 | 0.68 · 0.66 |
| ETo (INMET convencionais; mm/dia) | diária | Centro-Oeste | E0 | 4 | 986 | +0.5% | 4.1% | 0.50 | 0.65 | 0.65 | 0.79 · 0.80 | 1.01 | 0.86 | 0.75 · 0.77 | 0.63 · 0.61 |
| ETo (INMET convencionais; mm/dia) | diária | Centro-Oeste | V18E | 4 | 986 | +0.5% | 4.1% | 0.50 | 0.65 | 0.65 | 0.79 · 0.80 | 1.01 | 0.86 | 0.75 · 0.77 | 0.63 · 0.61 |
| ETo (INMET convencionais; mm/dia) | diária | Centro-Oeste | V18S | 4 | 986 | +0.5% | 4.1% | 0.50 | 0.65 | 0.65 | 0.79 · 0.80 | 1.01 | 0.86 | 0.75 · 0.77 | 0.63 · 0.61 |
| ETo (INMET convencionais; mm/dia) | diária | Sudeste | E0 | 8 | 1262 | +1.8% | 4.8% | 0.43 | 0.56 | 0.56 | 0.90 · 0.90 | 1.02 | 1.01 | 0.89 · 0.89 | 0.78 · 0.79 |
| ETo (INMET convencionais; mm/dia) | diária | Sudeste | V18E | 8 | 1262 | +1.8% | 4.8% | 0.43 | 0.56 | 0.56 | 0.90 · 0.90 | 1.02 | 1.01 | 0.89 · 0.89 | 0.78 · 0.79 |
| ETo (INMET convencionais; mm/dia) | diária | Sudeste | V18S | 8 | 1262 | +1.8% | 4.8% | 0.43 | 0.56 | 0.56 | 0.90 · 0.90 | 1.02 | 1.01 | 0.89 · 0.89 | 0.78 · 0.79 |
| ETo (INMET convencionais; mm/dia) | diária | Sul | E0 | 4 | 269 | -5.7% | 7.6% | 0.43 | 0.55 | 0.51 | 0.93 · 0.92 | 0.94 | 0.98 | 0.91 · 0.90 | 0.84 · 0.83 |
| ETo (INMET convencionais; mm/dia) | diária | Sul | V18E | 4 | 269 | -5.7% | 7.6% | 0.43 | 0.55 | 0.51 | 0.93 · 0.92 | 0.94 | 0.98 | 0.91 · 0.90 | 0.84 · 0.83 |
| ETo (INMET convencionais; mm/dia) | diária | Sul | V18S | 4 | 269 | -5.7% | 7.6% | 0.43 | 0.55 | 0.51 | 0.93 · 0.92 | 0.94 | 0.98 | 0.91 · 0.90 | 0.84 · 0.83 |
| ETo (INMET convencionais; mm/dia) | mensal | Brasil | E0 | 29 | 166 | +4.5% | 6.1% | 0.31 | 0.40 | 0.36 | 0.94 · 0.95 | 1.05 | 1.05 | 0.91 · 0.85 | 0.81 · 0.63 |
| ETo (INMET convencionais; mm/dia) | mensal | Brasil | V18E | 29 | 166 | +3.4% | 5.6% | 0.28 | 0.36 | 0.33 | 0.94 · 0.95 | 1.03 | 0.99 | 0.93 · 0.86 | 0.85 · 0.72 |
| ETo (INMET convencionais; mm/dia) | mensal | Brasil | V18S | 29 | 166 | +3.4% | 5.6% | 0.28 | 0.36 | 0.33 | 0.94 · 0.95 | 1.03 | 0.99 | 0.93 · 0.86 | 0.85 · 0.72 |
| ETo (INMET convencionais; mm/dia) | mensal | Norte | E0 | 8 | 48 | +4.5% | 7.2% | 0.32 | 0.38 | 0.34 | 0.82 · 0.93 | 1.04 | 0.79 | 0.72 · 0.71 | 0.58 · 0.54 |
| ETo (INMET convencionais; mm/dia) | mensal | Norte | V18E | 8 | 48 | +4.5% | 7.2% | 0.32 | 0.38 | 0.34 | 0.82 · 0.93 | 1.04 | 0.79 | 0.72 · 0.71 | 0.58 · 0.54 |
| ETo (INMET convencionais; mm/dia) | mensal | Norte | V18S | 8 | 48 | +4.4% | 7.1% | 0.31 | 0.38 | 0.34 | 0.82 · 0.93 | 1.04 | 0.79 | 0.72 · 0.71 | 0.58 · 0.54 |
| ETo (INMET convencionais; mm/dia) | mensal | Nordeste | E0 | 10 | 50 | +8.8% | 9.7% | 0.43 | 0.54 | 0.37 | 0.94 · 0.98 | 1.09 | 0.98 | 0.89 · 0.86 | 0.74 · 0.50 |
| ETo (INMET convencionais; mm/dia) | mensal | Nordeste | V18E | 10 | 50 | +5.5% | 6.1% | 0.32 | 0.42 | 0.34 | 0.95 · 0.98 | 1.05 | 0.91 | 0.88 · 0.90 | 0.84 · 0.79 |
| ETo (INMET convencionais; mm/dia) | mensal | Nordeste | V18S | 10 | 50 | +5.5% | 6.1% | 0.32 | 0.42 | 0.34 | 0.95 · 0.98 | 1.05 | 0.91 | 0.88 · 0.90 | 0.84 · 0.79 |
| ETo (INMET convencionais; mm/dia) | mensal | Centro-Oeste | E0 | 4 | 30 | +0.6% | 4.8% | 0.22 | 0.28 | 0.27 | 0.90 · 0.94 | 1.01 | 0.84 | 0.81 · 0.81 | 0.81 · 0.81 |
| ETo (INMET convencionais; mm/dia) | mensal | Centro-Oeste | V18E | 4 | 30 | +0.6% | 4.8% | 0.22 | 0.28 | 0.27 | 0.90 · 0.94 | 1.01 | 0.84 | 0.81 · 0.81 | 0.81 · 0.81 |
| ETo (INMET convencionais; mm/dia) | mensal | Centro-Oeste | V18S | 4 | 30 | +0.6% | 4.8% | 0.22 | 0.28 | 0.27 | 0.90 · 0.94 | 1.01 | 0.84 | 0.81 · 0.81 | 0.81 · 0.81 |
| ETo (INMET convencionais; mm/dia) | mensal | Sudeste | E0 | 5 | 30 | +2.4% | 4.7% | 0.22 | 0.28 | 0.27 | 0.96 · 0.98 | 1.02 | 1.12 | 0.87 · 0.92 | 0.87 · 0.92 |
| ETo (INMET convencionais; mm/dia) | mensal | Sudeste | V18E | 5 | 30 | +2.4% | 4.7% | 0.22 | 0.28 | 0.27 | 0.96 · 0.98 | 1.02 | 1.12 | 0.87 · 0.92 | 0.87 · 0.92 |
| ETo (INMET convencionais; mm/dia) | mensal | Sudeste | V18S | 5 | 30 | +2.4% | 4.7% | 0.22 | 0.28 | 0.27 | 0.96 · 0.98 | 1.02 | 1.12 | 0.87 · 0.92 | 0.87 · 0.92 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Brasil | E0 | 240 | 1659 | -37.5% | 47.4% | 23.21 | 36.00 | 33.39 | 0.55 · 0.78 | 0.62 | 1.52 | 0.21 · -0.14 | -0.01 · -1.10 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Brasil | V18E | 240 | 1659 | -15.8% | 35.6% | 21.24 | 34.52 | 34.05 | 0.63 · 0.82 | 0.84 | 1.41 | 0.43 · 0.01 | 0.08 · -0.78 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Brasil | V18S | 240 | 1659 | -15.8% | 35.6% | 21.24 | 34.54 | 34.07 | 0.64 · 0.82 | 0.84 | 1.41 | 0.43 · 0.01 | 0.08 · -0.77 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Norte | E0 | 20 | 130 | -44.0% | 51.1% | 43.71 | 57.12 | 47.60 | 0.63 · 0.84 | 0.56 | 1.60 | 0.17 · 0.08 | 0.03 · -0.42 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Norte | V18E | 20 | 130 | -9.1% | 29.1% | 36.56 | 48.24 | 47.80 | 0.78 · 0.86 | 0.91 | 1.45 | 0.49 · 0.07 | 0.31 · -0.51 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Norte | V18S | 20 | 130 | -8.7% | 28.8% | 36.71 | 48.49 | 48.09 | 0.78 · 0.86 | 0.91 | 1.45 | 0.49 · 0.07 | 0.30 · -0.51 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Nordeste | E0 | 61 | 459 | -41.7% | 53.3% | 14.22 | 23.97 | 22.64 | 0.51 · 0.78 | 0.58 | 1.98 | -0.17 · -0.87 | -0.30 · -1.86 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Nordeste | V18E | 61 | 459 | -18.9% | 46.6% | 14.40 | 26.67 | 26.43 | 0.56 · 0.81 | 0.81 | 1.85 | 0.02 · -0.66 | -0.61 · -2.50 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Nordeste | V18S | 61 | 459 | -19.3% | 47.3% | 14.36 | 26.60 | 26.35 | 0.56 · 0.82 | 0.81 | 1.85 | 0.02 · -0.66 | -0.60 · -2.40 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Centro-Oeste | E0 | 32 | 192 | -59.5% | 64.2% | 24.58 | 28.89 | 18.43 | 0.40 · 0.74 | 0.41 | 2.23 | -0.49 · -0.45 | -1.69 · -2.62 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Centro-Oeste | V18E | 32 | 192 | -42.6% | 48.6% | 21.25 | 24.98 | 19.23 | 0.46 · 0.80 | 0.57 | 1.92 | -0.15 · -0.19 | -1.01 · -2.02 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Centro-Oeste | V18S | 32 | 192 | -42.7% | 48.6% | 21.24 | 24.97 | 19.21 | 0.46 · 0.80 | 0.57 | 1.92 | -0.15 · -0.19 | -1.01 · -2.02 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Sudeste | E0 | 87 | 637 | -18.3% | 36.4% | 22.31 | 30.88 | 30.19 | 0.67 · 0.87 | 0.82 | 1.73 | 0.17 · -0.08 | -0.17 · -0.46 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Sudeste | V18E | 87 | 637 | +2.1% | 24.2% | 20.69 | 30.89 | 30.88 | 0.73 · 0.90 | 1.02 | 1.54 | 0.40 · 0.09 | -0.17 · -0.32 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Sudeste | V18S | 87 | 637 | +2.2% | 24.2% | 20.70 | 30.91 | 30.90 | 0.73 · 0.90 | 1.02 | 1.54 | 0.40 · 0.09 | -0.17 · -0.32 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Sul | E0 | 40 | 241 | -52.7% | 52.2% | 30.57 | 53.68 | 47.13 | 0.29 · 0.53 | 0.47 | 0.78 | 0.09 · 0.08 | -0.20 · -0.77 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Sul | V18E | 40 | 241 | -36.8% | 38.8% | 27.44 | 50.72 | 47.44 | 0.30 · 0.59 | 0.63 | 0.73 | 0.17 · 0.23 | -0.07 · -0.44 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | mensal | Sul | V18S | 40 | 241 | -36.8% | 38.8% | 27.44 | 50.72 | 47.44 | 0.30 · 0.59 | 0.63 | 0.73 | 0.17 · 0.23 | -0.07 · -0.44 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Brasil | E0 | 1996 | 237042 | -12.4% | 22.8% | 0.0957 | 0.1286 | 0.1236 | 0.64 · 0.65 | 0.88 | 0.94 | 0.62 · 0.36 | 0.33 · -0.74 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Brasil | V18E | 1995 | 237036 | -12.4% | 22.8% | 0.0957 | 0.1286 | 0.1236 | 0.64 · 0.65 | 0.88 | 0.94 | 0.62 · 0.36 | 0.33 · -0.74 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Brasil | V18S | 1995 | 237036 | -12.4% | 22.8% | 0.0957 | 0.1286 | 0.1236 | 0.64 · 0.65 | 0.88 | 0.94 | 0.62 · 0.36 | 0.33 · -0.74 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Norte | E0 | 916 | 101715 | -18.8% | 22.5% | 0.1246 | 0.1581 | 0.1401 | 0.47 · 0.50 | 0.81 | 1.03 | 0.44 · 0.26 | -0.16 · -1.45 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Norte | V18E | 916 | 101715 | -18.8% | 22.5% | 0.1246 | 0.1581 | 0.1401 | 0.47 · 0.50 | 0.81 | 1.03 | 0.44 · 0.26 | -0.16 · -1.45 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Norte | V18S | 916 | 101715 | -18.8% | 22.5% | 0.1246 | 0.1581 | 0.1401 | 0.47 · 0.50 | 0.81 | 1.03 | 0.44 · 0.26 | -0.16 · -1.45 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Nordeste | E0 | 341 | 41933 | -8.4% | 20.0% | 0.0486 | 0.0666 | 0.0654 | 0.67 · 0.79 | 0.92 | 0.99 | 0.66 · 0.58 | 0.38 · 0.28 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Nordeste | V18E | 341 | 41933 | -8.4% | 20.0% | 0.0486 | 0.0666 | 0.0654 | 0.67 · 0.79 | 0.92 | 0.99 | 0.66 · 0.58 | 0.38 · 0.28 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Nordeste | V18S | 341 | 41933 | -8.4% | 20.0% | 0.0486 | 0.0666 | 0.0654 | 0.67 · 0.79 | 0.92 | 0.99 | 0.66 · 0.58 | 0.38 · 0.28 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Centro-Oeste | E0 | 388 | 47912 | -6.1% | 29.0% | 0.0918 | 0.1244 | 0.1237 | 0.37 · 0.66 | 0.94 | 0.91 | 0.36 · 0.38 | -0.11 · -0.71 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Centro-Oeste | V18E | 388 | 47912 | -6.1% | 29.0% | 0.0918 | 0.1244 | 0.1237 | 0.37 · 0.66 | 0.94 | 0.91 | 0.36 · 0.38 | -0.11 · -0.71 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Centro-Oeste | V18S | 388 | 47912 | -6.1% | 29.0% | 0.0918 | 0.1244 | 0.1237 | 0.37 · 0.66 | 0.94 | 0.91 | 0.36 · 0.38 | -0.11 · -0.71 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Sudeste | E0 | 225 | 28741 | -2.3% | 23.4% | 0.0697 | 0.0890 | 0.0889 | 0.44 · 0.55 | 0.98 | 1.15 | 0.42 · 0.37 | -0.27 · -0.91 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Sudeste | V18E | 225 | 28741 | -2.3% | 23.4% | 0.0697 | 0.0890 | 0.0889 | 0.44 · 0.55 | 0.98 | 1.15 | 0.42 · 0.37 | -0.27 · -0.91 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Sudeste | V18S | 225 | 28741 | -2.3% | 23.4% | 0.0697 | 0.0890 | 0.0889 | 0.44 · 0.55 | 0.98 | 1.15 | 0.42 · 0.37 | -0.27 · -0.91 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Sul | E0 | 126 | 16741 | +5.8% | 20.9% | 0.0933 | 0.1153 | 0.1138 | 0.49 · 0.77 | 1.06 | 0.80 | 0.45 · 0.31 | 0.09 · 0.01 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Sul | V18E | 125 | 16735 | +5.9% | 20.8% | 0.0932 | 0.1151 | 0.1136 | 0.49 · 0.77 | 1.06 | 0.80 | 0.45 · 0.31 | 0.09 · 0.01 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | diária | Sul | V18S | 125 | 16735 | +5.9% | 20.8% | 0.0932 | 0.1151 | 0.1136 | 0.49 · 0.77 | 1.06 | 0.80 | 0.45 · 0.31 | 0.09 · 0.01 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Brasil | E0 | 1989 | 21089 | -12.7% | 22.8% | 0.0890 | 0.1200 | 0.1143 | 0.67 · 0.78 | 0.87 | 0.98 | 0.64 · 0.35 | 0.35 · -1.61 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Brasil | V18E | 1989 | 21089 | -12.7% | 22.8% | 0.0890 | 0.1200 | 0.1143 | 0.67 · 0.78 | 0.87 | 0.98 | 0.64 · 0.35 | 0.35 · -1.61 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Brasil | V18S | 1989 | 21089 | -12.7% | 22.8% | 0.0890 | 0.1200 | 0.1143 | 0.67 · 0.78 | 0.87 | 0.98 | 0.64 · 0.35 | 0.35 · -1.61 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Norte | E0 | 911 | 9236 | -18.6% | 21.9% | 0.1149 | 0.1466 | 0.1273 | 0.52 · 0.76 | 0.81 | 1.11 | 0.47 · 0.19 | -0.17 · -3.22 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Norte | V18E | 911 | 9236 | -18.6% | 21.9% | 0.1149 | 0.1466 | 0.1273 | 0.52 · 0.76 | 0.81 | 1.11 | 0.47 · 0.19 | -0.17 · -3.22 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Norte | V18S | 911 | 9236 | -18.6% | 21.9% | 0.1149 | 0.1466 | 0.1273 | 0.52 · 0.76 | 0.81 | 1.11 | 0.47 · 0.19 | -0.17 · -3.22 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Nordeste | E0 | 341 | 3751 | -9.1% | 19.9% | 0.0431 | 0.0581 | 0.0565 | 0.70 · 0.87 | 0.91 | 1.06 | 0.68 · 0.62 | 0.38 · 0.24 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Nordeste | V18E | 341 | 3751 | -9.1% | 19.9% | 0.0431 | 0.0581 | 0.0565 | 0.70 · 0.87 | 0.91 | 1.06 | 0.68 · 0.62 | 0.38 · 0.24 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Nordeste | V18S | 341 | 3751 | -9.1% | 19.9% | 0.0431 | 0.0581 | 0.0565 | 0.70 · 0.87 | 0.91 | 1.06 | 0.68 · 0.62 | 0.38 · 0.24 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Centro-Oeste | E0 | 388 | 4263 | -6.7% | 28.4% | 0.0877 | 0.1187 | 0.1178 | 0.36 · 0.74 | 0.93 | 0.94 | 0.35 · 0.36 | -0.16 · -1.39 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Centro-Oeste | V18E | 388 | 4263 | -6.7% | 28.4% | 0.0877 | 0.1187 | 0.1178 | 0.36 · 0.74 | 0.93 | 0.94 | 0.35 · 0.36 | -0.16 · -1.39 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Centro-Oeste | V18S | 388 | 4263 | -6.7% | 28.4% | 0.0877 | 0.1187 | 0.1178 | 0.36 · 0.74 | 0.93 | 0.94 | 0.35 · 0.36 | -0.16 · -1.39 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Sudeste | E0 | 225 | 2475 | -2.5% | 23.7% | 0.0660 | 0.0831 | 0.0829 | 0.43 · 0.56 | 0.97 | 1.28 | 0.37 · 0.16 | -0.49 · -2.62 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Sudeste | V18E | 225 | 2475 | -2.5% | 23.7% | 0.0660 | 0.0831 | 0.0829 | 0.43 · 0.56 | 0.97 | 1.28 | 0.37 · 0.16 | -0.49 · -2.62 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Sudeste | V18S | 225 | 2475 | -2.5% | 23.7% | 0.0660 | 0.0831 | 0.0829 | 0.43 · 0.56 | 0.97 | 1.28 | 0.37 · 0.16 | -0.49 · -2.62 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Sul | E0 | 124 | 1364 | +5.2% | 21.1% | 0.0868 | 0.1070 | 0.1056 | 0.48 · 0.89 | 1.05 | 0.87 | 0.47 · 0.36 | 0.02 · -0.18 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Sul | V18E | 124 | 1364 | +5.2% | 21.1% | 0.0868 | 0.1070 | 0.1056 | 0.48 · 0.89 | 1.05 | 0.87 | 0.47 · 0.36 | 0.02 · -0.18 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | mensal | Sul | V18S | 124 | 1364 | +5.2% | 21.1% | 0.0868 | 0.1070 | 0.1056 | 0.48 · 0.89 | 1.05 | 0.87 | 0.47 · 0.36 | 0.02 · -0.18 |
