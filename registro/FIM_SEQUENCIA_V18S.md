# Fim da sequência automática pós-V18E (04/12/2026 01:41, Brasília)

Pedido do responsável em 03/12/2026 (~09h50): tudo automatizado no GitHub, aviso só em erro ou no fim. Nada foi gravado no SAB_V1; K17, K19 e K1–K7 só leram o Earth Engine.

## Situação de cada passo

- v18s_ensaio: ok (fim 03/12 12:54)
- v18s_asset: ok (fim 03/12 17:16)
- v18s_testes: ok (fim 03/12 17:45)
- metricas_completas: ok (fim 03/12 18:42)
- d36_litoral: ok (fim 03/12 19:00)
- k17: ok (fim 03/12 19:32)
- k19: ok (fim 03/12 21:35)
- k1k7_grade: ok (fim 03/12 22:57)
- k1k7_k4: ok (fim 03/12 22:57)
- k1k7_k2k5: ok (fim 04/12 00:33)
- k1k7_k3: ok (fim 04/12 00:43)
- k1k7_k7: ok (fim 04/12 01:41)

## V1.8 estratificada (V18E) contra a E0

## V18E: V1.8 estratificada (passo 3: todas as correções com o λ de cada estrato, a partir da E0)

- **precipitação × conv** (corrigida nesta etapa): estratos que melhoram 24, que pioram 8; o pior: intensidade < 1 mm (+276.4 pontos). Pontos: 18 melhoram, 12 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: -4.7 pontos (IC 95% -6.4 a -2.9). Os que mais pioram: c:82890 (+53.9), c:82296 (+27.5), c:83097 (+15.3), c:82690 (+13.6), c:83446 (+13.2), c:83361 (+12.7), c:83377 (+12.3), c:83309 (+11.8).
- **radiação solar × conv** (corrigida nesta etapa): estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **velocidade do vento a 2 m × conv** (corrigida nesta etapa): estratos que melhoram 23, que pioram 1; o pior: altitude ≥ 800 m (+1.5 pontos). Pontos: 11 melhoram, 7 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: -9.4 pontos (IC 95% -12.4 a -5.4). Os que mais pioram: c:83192 (+17.4), c:82882 (+17.0), c:82696 (+16.9), c:82586 (+15.9), c:82598 (+15.7), c:82296 (+13.1), c:83184 (+11.8).
- **evapotranspiração de referência × conv** (corrigida nesta etapa): estratos que melhoram 18, que pioram 1; o pior: mes 9 (+0.8 pontos). Pontos: 9 melhoram, 1 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: -1.1 pontos (IC 95% -1.9 a -0.4). Os que mais pioram: c:82690 (+3.3).
- **precipitação × auto** (corrigida nesta etapa): estratos que melhoram 27, que pioram 6; o pior: intensidade < 1 mm (+174.3 pontos). Pontos: 123 melhoram, 140 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: -5.4 pontos (IC 95% -6.1 a -2.2). Os que mais pioram: a:A819 (+7408.7), a:A837 (+117.1), a:A032 (+81.9), a:A901 (+80.3), a:A908 (+66.1), a:A871 (+64.2), a:A723 (+51.4), a:A027 (+45.6).
- **precipitação × ana** (corrigida nesta etapa): estratos que melhoram 12, que pioram 13; o pior: intensidade < 1 mm (+180.3 pontos). Pontos: 20 melhoram, 24 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +2.0 pontos (IC 95% -9.1 a +11.0). Os que mais pioram: n:3055019 (+1235.2), n:2956017 (+242.9), n:2651084 (+132.4), n:2950118 (+84.5), n:2852079 (+42.7), n:3054030 (+23.2), n:2851093 (+15.4), n:2551063 (+14.5).
- **umidade volumétrica do solo (0–5 cm) × smap** (corrigida nesta etapa): estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **escoamento (superficial + subsuperficial) × bacias** (corrigida nesta etapa): estratos que melhoram 22, que pioram 1; o pior: bacia western_ne_atlantic (+1.4 pontos). Pontos: 182 melhoram, 57 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: -21.7 pontos (IC 95% -24.2 a -19.4). Os que mais pioram: 33330000 (+119.2), 17090000 (+77.8), 18200000 (+74.5), 33760000 (+62.5), 33170000 (+59.3), 13470000 (+55.0), 33730000 (+54.3), 41685000 (+51.0).

## V1.8 estratificada com transição suave nas divisas (V18S, D26) contra a E0

## V18S: V1.8 estratificada com transição suave nas divisas (D26: fator médio num disco de 1°)

- **precipitação × conv** (corrigida nesta etapa): estratos que melhoram 24, que pioram 8; o pior: intensidade < 1 mm (+276.6 pontos). Pontos: 21 melhoram, 13 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: -4.5 pontos (IC 95% -6.1 a -2.9). Os que mais pioram: c:82890 (+53.9), c:82296 (+27.5), c:83097 (+15.3), c:82690 (+13.6), c:83361 (+12.7), c:83309 (+11.8), c:83377 (+11.7), c:83446 (+10.2).
- **radiação solar × conv** (corrigida nesta etapa): estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **velocidade do vento a 2 m × conv** (corrigida nesta etapa): estratos que melhoram 24, que pioram 1; o pior: altitude ≥ 800 m (+1.8 pontos). Pontos: 14 melhoram, 8 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: -9.7 pontos (IC 95% -12.7 a -5.6). Os que mais pioram: c:83192 (+17.4), c:82882 (+17.0), c:82696 (+16.9), c:82586 (+15.9), c:82598 (+15.7), c:82296 (+13.1), c:83184 (+11.8), c:83334 (+3.1).
- **evapotranspiração de referência × conv** (corrigida nesta etapa): estratos que melhoram 18, que pioram 1; o pior: mes 9 (+0.8 pontos). Pontos: 9 melhoram, 1 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: -1.1 pontos (IC 95% -1.9 a -0.4). Os que mais pioram: c:82690 (+3.3).
- **precipitação × auto** (corrigida nesta etapa): estratos que melhoram 26, que pioram 6; o pior: intensidade < 1 mm (+175.4 pontos). Pontos: 146 melhoram, 149 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: -5.5 pontos (IC 95% -6.1 a -2.1). Os que mais pioram: a:A819 (+6917.9), a:A837 (+117.1), a:A901 (+80.3), a:A908 (+66.1), a:A871 (+52.0), a:A723 (+51.4), a:A027 (+45.6), a:A387 (+42.8).
- **precipitação × ana** (corrigida nesta etapa): estratos que melhoram 12, que pioram 13; o pior: intensidade < 1 mm (+179.5 pontos). Pontos: 20 melhoram, 25 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +1.9 pontos (IC 95% -8.9 a +11.0). Os que mais pioram: n:3055019 (+1235.2), n:2956017 (+242.9), n:2651084 (+132.4), n:2950118 (+84.5), n:2852079 (+42.7), n:3054030 (+23.2), n:2851093 (+15.4), n:2551063 (+14.5).
- **umidade volumétrica do solo (0–5 cm) × smap** (corrigida nesta etapa): estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **escoamento (superficial + subsuperficial) × bacias** (corrigida nesta etapa): estratos que melhoram 22, que pioram 0; o pior: bacia western_ne_atlantic (+0.4 pontos). Pontos: 182 melhoram, 57 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: -21.8 pontos (IC 95% -24.2 a -19.4). Os que mais pioram: 33330000 (+117.9), 17090000 (+77.8), 18200000 (+74.5), 33760000 (+62.5), 33170000 (+59.3), 13470000 (+55.0), 33730000 (+54.3), 41685000 (+51.0).

## Métricas completas, Brasil: hoje (E0) × V18E × V18S (viés, |viés|, MAE, RMSE, ubRMSE, r, KGE, NSE)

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

Por região: `pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`.

## D36 refeito com o litoral novo (só registro): linhas Brasil e costa da precipitação

## Precipitação (514 estações, 3230 estação-meses)

| Estrato | Valor | Estações | Verdade | F0 | FR | FK | FKR | FP |
|---|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 514 | 125.3 mm/mês | 6.6 · 19.6 | 0.6 · 17.8 | 0.4 · 18.6 | 0.2 · 17.5 | 3.5 · 16.8 |
| costa | interior | 413 | 119.4 mm/mês | 7.6 · 20.9 | 0.8 · 18.4 | 0.8 · 19.3 | 0.8 · 18.2 | 3.8 · 17.6 |
| costa | litoral | 101 | 144.3 mm/mês | 4.0 · 16.1 | 0.0 · 14.4 | 0.6 · 15.9 | 1.5 · 15.4 | 2.5 · 14.3 |

## K17 (como está, motor V1.0–V1.5)

`rotinas/resultados/k17/2026-12-03/LOG_K17.txt`

```
RESULTADO FINAL K17
====================================================================================================
   P1  FALHA         Inventário do SAB_V1
   P2  ATENÇÃO       Histórico gravado = V1.0 recalculada hoje
   P3  INFO          Onde a V1.0 difere da V1.3/V1.5 (rota definitiva)
   P4  ATENÇÃO       Matrizes de calibração gravadas = códigos originais (O2 e O4)
   P5  ATENÇÃO       Provisórios de 2026 = V1.5 (SAB_2026_11_22, SAB_2026_11_23, SAB_2026_11_24) e previsão com propriedades
   P6  OK            Coerência física (fração de pixels com cada problema)
   P7  INFO          Chuva do SAB x CHIRPS (fonte independente)
   P8  ATENÇÃO       RONI do asset = tabela oficial do CPC
   P9  OK            Máscara de qualidade = a que o 01b gravou

   ⚠️ VALIDAÇÃO FINAL PENDENTE: P1, P2, P4, P5, P8 não saíram ✅. Me envie o zip: o detalhe diz o motivo.

Tempo: 32 min. Nada foi gravado no Earth Engine (trava de somente leitura).
📦 /tmp/k17_a8u9ht1n/validacao_K17_20261203_190039.zip
```

## K19 (como está)

`rotinas/resultados/k19/2026-12-03/LOG_K19.txt`

```
RESULTADO K19 (auditoria profunda; nada é aprovado ou reprovado aqui)
====================================================================================================
   D2  ATENÇÃO       Controle de qualidade físico (todos os dias; classes A, B e C)
   D3  ATENÇÃO       Consistência espacial dos extremos anuais
   D4  OK            ETo e VPD coerentes com as outras variáveis
   D5  INFO          Emenda 2025/2026 (chuva, Tmax, Tmin, UR, radiação, vento): correção só na média x mapeamento de quantis
   D6  ATENÇÃO       Homogeneidade das séries e costura de 2026
   D1  FALHA         Reprodução das 16 bandas pelo código (pixels sorteados de todas as classes)

CANDIDATAS A CORREÇÃO (decidir juntos; nada foi corrigido):
   1. [D2] radiação > 1,1 x céu claro (FAO-56) nos pixels A: 51 pixel-dias (1987-1987 (1 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 0.0000% dos pixel-dias | referência: WMO-No. 1269; FAO-56
   2. [D2] radiação > 1,1 x céu claro (FAO-56) nos pixels B: 14592 pixel-dias (1961-2025 (65 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 0.7969% dos pixel-dias | referência: WMO-No. 1269; FAO-56
   3. [D2] radiação > 1,1 x céu claro (FAO-56) nos pixels C: 4242 pixel-dias (1961-2025 (65 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 17.6075% dos pixel-dias | referência: WMO-No. 1269; FAO-56
   4. [D2] Tmax > 45 °C nos pixels C: 2 pixel-dias (1961-1961 (1 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 0.0083% dos pixel-dias | referência: WMO-No. 1269; ETCCDI
   5. [D2] Tmin < -10 °C nos pixels A: 4 pixel-dias (1991-1991 (1 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 0.0000% dos pixel-dias | referência: WMO-No. 1269; ETCCDI
   6. [D2] chuva > 400 mm/dia nos pixels A: 4 pixel-dias (2026-2026 (1 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 0.0000% dos pixel-dias | referência: WMO-No. 1269; ETCCDI
   7. [D2] chuva > 400 mm/dia nos pixels B: 5 pixel-dias (1963-2021 (4 anos))
      correção permitida: conferir o local e decidir (pode ser real) | tamanho: 0.0003% dos pixel-dias | referência: WMO-No. 1269; ETCCDI
   8. [D3] máximos anuais isolados nos pixels A (Tmax 4, Tmin 393, chuva 4, ETo 0); maior Tmax isolada em 1961 (-70.25, -11.05)
      correção permitida: conferir caso a caso (pode ser real); se erro, na leitura | tamanho: ver D3_*.csv | referência: teste espacial (Hubbard & You 2005); WMO-No. 1269
   9. [D5] UR de 2026: a amplitude das anomalias diárias é 1.24x a do BR-DWGD (a correção só na média não ajusta a variância)
      correção permitida: no motor, só 2026 em diante (escala de variância, como na previsão GFS desde a K8, ou EQM) | tamanho: razão dos desvios 1.24 (EQM: 1.03) | referência: Teutschbein & Seibert 2012; K8
   10. [D5] vento de 2026: a amplitude das anomalias diárias é 1.71x a do BR-DWGD (a correção só na média não ajusta a variância)
      correção permitida: no motor, só 2026 em diante (escala de variância, como na previsão GFS desde a K8, ou EQM) | tamanho: razão dos desvios 1.71 (EQM: 1.19) | referência: Teutschbein & Seibert 2012; K8
   11. [D6] quebra em RH (SAB x ERA5) por volta de 1971 em 7 estados (salto médio -5.453)
      correção permitida: só documentar se vier da referência (ERA5 antes de 1979, por exemplo) ou da rede de estações do BR-DWGD; homogeneizar só com referência independente concordando | tamanho: ver D6_*.csv | referência: Pettitt 1979; Alexandersson 1986; Peterson et al. 1998
   12. [D6] quebra em tmin_C (SAB x ERA5) por volta de 1971 em 11 estados (salto médio +0.897)
      correção permitida: só documentar se vier da referência (ERA5 antes de 1979, por exemplo) ou da rede de estações do BR-DWGD; homogeneizar só com referência independente concordando | tamanho: ver D6_*.csv | referência: Pettitt 1979; Alexandersson 1986; Peterson et al. 1998
   13. [D6] quebra em u2 (SAB x ERA5) por volta de 1972 em 6 estados (salto médio +0.317)
      correção permitida: só documentar se vier da referência (ERA5 antes de 1979, por exemplo) ou da rede de estações do BR-DWGD; homogeneizar só com referência independente concordando | tamanho: ver D6_*.csv | referência: Pettitt 1979; Alexandersson 1986; Peterson et al. 1998
   14. [D6] et_real (SAB x ERA5): 2026 fora do intervalo de 1996-2025 (|z| > 3) em 2 estados
      correção permitida: no motor (2026+): é a emenda entre o BR-DWGD e o ERA5 calibrado | tamanho: ver D6_homogeneidade | referência: Peterson et al. 1998
   15. [D6] pr_mm (SAB / CHIRPS): 2026 fora do intervalo de 1996-2025 (|z| > 3) em 3 estados
      correção permitida: no motor (2026+): é a emenda entre o BR-DWGD e o ERA5 calibrado | tamanho: ver D6_homogeneidade | referência: Peterson et al. 1998
   16. [D1] diferença fora das variáveis acumuladas do ERA5 em 10 dia(s): ['2026-01-15', '2026-02-15', '2026-03-15', '2026-04-15', '2026-05-15', '2026-06-15', '2026-07-15', '2026-08-15']
      correção permitida: investigar antes de qualquer correção (D1_*.csv mostra banda e classe) | tamanho: ver D1_*.csv | referência: -

Tempo: 107 min. Nada foi gravado no Earth Engine (trava de somente leitura).
📦 ./validacao_K19_20261203_194831.zip  <- me envie este zip
```

## K1–K7 reconstruídas: quantos números do roteiro batem

| Parte | K | Batem | Não batem | Outros |
|---|---|---|---|---|
| grade | K1a | 4 | 0 | 0 |
| grade | K1c | 0 | 3 | 0 |
| grade | K1d | 14 | 2 | 0 |
| grade | K6 | 1 | 4 | 0 |
| k4 | K4 | 2 | 1 | 0 |
| k2k5 | K2 | 5 | 3 | 0 |
| k2k5 | K5 | 1 | 4 | 0 |
| k3 | K3a | 0 | 4 | 0 |
| k3 | K3b | 6 | 1 | 0 |
| k7 | K7 | 4 | 3 | 0 |

## Continua esperando o "pode" do responsável

- gravar a V1.8 no SAB_V1 ("pode gravar")
- o PR do sab_pedido (precipitação; decisão 10; rascunho no branch precipitacao-v18, falta o painel)
- as rodadas do SAB_V2
