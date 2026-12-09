# V1.9 (V19S) × V1.8 (2026, dias ERA5): decisão pela regra da emenda 9 do D35 (09/12/2026 05:18, Brasília)

Regras fixadas antes de rodar (D35, emenda 9; classes e margens do D38: |viés| 3 pontos, MAE 0,1 mm/dia). Mudança = mediana V1.9 − mediana V1.8 por estação (mesmos pares), IC 95% por bootstrap de blocos de 2°. Negativo = o erro caiu. Nada é gravado.

## Decisão

- **Sul** (expoente 0): **não entra: volta ao fator da V1.8 (ajuste pontual)** — pior: ANA telemétricas (independente), |viés| do total (pontos de %).
- **Nordeste** (expoente 0.5): **não entra: volta ao fator da V1.8 (ajuste pontual)** — pior: INMET convencionais, |viés| do total (pontos de %).
- **Centro-Oeste** (expoente 0.5): **não entra: volta ao fator da V1.8 (ajuste pontual)** — pior: INMET convencionais, |viés| do total (pontos de %).
- **Guarda do Brasil** (automáticas e bacias não inferiores): ok.

**Ajuste pontual (fixado antes):** refazer a V19S com expoente 1 em Sul, Nordeste, Centro-Oeste e repetir a conferência técnica.

## Quadro (decide: as fontes de cada região; Brasil: a guarda; o resto é leitura)

| Lugar | Referência | Métrica | Estações | V1.8 | V1.9 | Mudança (IC 95%) | Classe | Papel |
|---|---|---|---|---|---|---|---|---|
| Brasil | INMET automáticas | |viés| do total (pontos de %) | 452 | 18.66 | 18.48 | -0.18 (-1.61 a +0.59) | não inferior | guarda |
| Brasil | INMET automáticas | MAE diário (mm/dia) | 434 | 4.33 | 4.22 | -0.11 (-0.15 a -0.02) | melhora | guarda |
| Norte | INMET automáticas | |viés| do total (pontos de %) | 46 | 19.30 | 19.30 | +0.00 (-0.50 a +1.54) | não inferior | leitura |
| Norte | INMET automáticas | MAE diário (mm/dia) | 44 | 6.02 | 6.02 | -0.00 (-0.03 a +0.00) | não inferior | leitura |
| Nordeste | INMET automáticas | |viés| do total (pontos de %) | 70 | 24.49 | 23.87 | -0.62 (-4.13 a +4.50) | pior | leitura |
| Nordeste | INMET automáticas | MAE diário (mm/dia) | 62 | 2.87 | 2.77 | -0.10 (-0.13 a -0.03) | melhora | leitura |
| Centro-Oeste | INMET automáticas | |viés| do total (pontos de %) | 94 | 22.18 | 26.84 | +4.66 (-0.32 a +6.91) | pior | leitura |
| Centro-Oeste | INMET automáticas | MAE diário (mm/dia) | 90 | 4.45 | 4.27 | -0.17 (-0.26 a -0.07) | melhora | leitura |
| Sudeste | INMET automáticas | |viés| do total (pontos de %) | 131 | 17.96 | 17.96 | +0.00 (+0.00 a +0.19) | não inferior | leitura |
| Sudeste | INMET automáticas | MAE diário (mm/dia) | 131 | 4.01 | 4.00 | -0.01 (-0.04 a +0.00) | não inferior | leitura |
| Sul | INMET automáticas | |viés| do total (pontos de %) | 111 | 16.16 | 7.72 | -8.45 (-9.97 a -4.93) | melhora | decide |
| Sul | INMET automáticas | MAE diário (mm/dia) | 107 | 4.72 | 4.51 | -0.21 (-0.28 a -0.12) | melhora | decide |
| Brasil | ANA telemétricas (independente) | |viés| do total (pontos de %) | 45 | 15.53 | 17.07 | +1.54 (-9.20 a +6.89) | pior | leitura |
| Brasil | ANA telemétricas (independente) | MAE diário (mm/dia) | 45 | 4.41 | 4.19 | -0.22 (-0.33 a -0.03) | melhora | leitura |
| Sul | ANA telemétricas (independente) | |viés| do total (pontos de %) | 45 | 15.53 | 17.07 | +1.54 (-9.20 a +6.89) | pior | decide |
| Sul | ANA telemétricas (independente) | MAE diário (mm/dia) | 45 | 4.41 | 4.19 | -0.22 (-0.33 a -0.03) | melhora | decide |
| Brasil | INMET convencionais | |viés| do total (pontos de %) | 60 | 21.21 | 21.21 | +0.00 (-1.73 a +4.63) | pior | leitura |
| Brasil | INMET convencionais | MAE diário (mm/dia) | 54 | 4.85 | 4.85 | -0.00 (-0.26 a +0.00) | não inferior | leitura |
| Norte | INMET convencionais | |viés| do total (pontos de %) | 12 | 19.42 | 19.65 | +0.22 (+0.00 a +0.45) | não inferior | leitura |
| Norte | INMET convencionais | MAE diário (mm/dia) | 12 | 7.16 | 7.16 | +0.00 (-0.00 a +0.00) | não inferior | leitura |
| Nordeste | INMET convencionais | |viés| do total (pontos de %) | 17 | 15.06 | 16.32 | +1.25 (-7.91 a +5.34) | pior | decide |
| Nordeste | INMET convencionais | MAE diário (mm/dia) | 17 | 3.44 | 3.42 | -0.02 (-0.10 a -0.02) | melhora | decide |
| Centro-Oeste | INMET convencionais | |viés| do total (pontos de %) | 11 | 28.47 | 30.45 | +1.99 (-3.31 a +4.87) | pior | decide |
| Centro-Oeste | INMET convencionais | MAE diário (mm/dia) | 7 | 5.37 | 5.26 | -0.10 (-0.13 a -0.05) | melhora | decide |
| Sudeste | INMET convencionais | |viés| do total (pontos de %) | 16 | 20.64 | 20.64 | +0.00 (+0.00 a +1.73) | não inferior | leitura |
| Sudeste | INMET convencionais | MAE diário (mm/dia) | 14 | 4.74 | 4.71 | -0.03 (-0.06 a +0.00) | não inferior | leitura |
| Sul | INMET convencionais | |viés| do total (pontos de %) | 4 | nan | nan | +nan (+nan a +nan) | sem dados | leitura |
| Sul | INMET convencionais | MAE diário (mm/dia) | 4 | nan | nan | +nan (+nan a +nan) | sem dados | leitura |
| Brasil | vazão da ANA nas bacias (independente) | |viés| do total (pontos de %) | 240 | 35.59 | 36.09 | +0.50 (-1.88 a +2.46) | não inferior | guarda |
| Norte | vazão da ANA nas bacias (independente) | |viés| do total (pontos de %) | 20 | 28.83 | 29.13 | +0.31 (+0.00 a +0.78) | não inferior | leitura |
| Nordeste | vazão da ANA nas bacias (independente) | |viés| do total (pontos de %) | 61 | 47.29 | 48.64 | +1.35 (-7.87 a +3.25) | pior | leitura |
| Centro-Oeste | vazão da ANA nas bacias (independente) | |viés| do total (pontos de %) | 32 | 48.63 | 49.62 | +0.99 (+0.68 a +2.59) | não inferior | leitura |
| Sudeste | vazão da ANA nas bacias (independente) | |viés| do total (pontos de %) | 87 | 24.17 | 24.17 | +0.00 (-0.36 a +0.24) | não inferior | leitura |
| Sul | vazão da ANA nas bacias (independente) | |viés| do total (pontos de %) | 40 | 38.83 | 41.46 | +2.62 (-7.16 a +5.26) | pior | leitura |

## Todas as métricas (leitura; conjunto e mediana por estação)

| Lugar | Referência | Versão | Estações | Pares | Viés | |viés| mediano | MAE | RMSE | r | KGE | NSE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Brasil | INMET automáticas | V1.8 | 519 | 102368 | +0.9% | 17.8% | 4.47 | 10.69 | 0.44 | 0.41 | 0.05 |
| Brasil | INMET automáticas | V1.9 | 519 | 102368 | -3.5% | 16.6% | 4.38 | 10.52 | 0.44 | 0.41 | 0.08 |
| Norte | INMET automáticas | V1.8 | 46 | 10472 | -4.8% | 16.8% | 6.21 | 13.63 | 0.33 | 0.29 | -0.05 |
| Norte | INMET automáticas | V1.9 | 46 | 10472 | -5.0% | 17.0% | 6.21 | 13.62 | 0.33 | 0.29 | -0.05 |
| Nordeste | INMET automáticas | V1.8 | 70 | 12088 | -1.3% | 23.3% | 3.42 | 9.55 | 0.35 | 0.33 | -0.10 |
| Nordeste | INMET automáticas | V1.9 | 70 | 12088 | -6.4% | 22.6% | 3.34 | 9.35 | 0.36 | 0.33 | -0.05 |
| Centro-Oeste | INMET automáticas | V1.8 | 94 | 20075 | -3.5% | 17.6% | 4.41 | 10.44 | 0.34 | 0.30 | -0.05 |
| Centro-Oeste | INMET automáticas | V1.9 | 94 | 20075 | -10.8% | 21.4% | 4.26 | 10.20 | 0.34 | 0.30 | -0.00 |
| Sudeste | INMET automáticas | V1.8 | 131 | 33734 | -5.2% | 16.4% | 4.16 | 10.00 | 0.48 | 0.44 | 0.15 |
| Sudeste | INMET automáticas | V1.9 | 131 | 33734 | -5.4% | 16.4% | 4.15 | 9.99 | 0.48 | 0.44 | 0.15 |
| Sul | INMET automáticas | V1.8 | 111 | 24269 | +13.5% | 13.2% | 4.69 | 10.80 | 0.53 | 0.48 | 0.11 |
| Sul | INMET automáticas | V1.9 | 111 | 24269 | +4.1% | 7.6% | 4.49 | 10.42 | 0.53 | 0.50 | 0.17 |
| Brasil | ANA telemétricas (independente) | V1.8 | 45 | 12074 | +6.6% | 15.4% | 4.67 | 11.67 | 0.64 | 0.55 | 0.38 |
| Brasil | ANA telemétricas (independente) | V1.9 | 45 | 12074 | -2.8% | 15.5% | 4.51 | 11.51 | 0.64 | 0.55 | 0.40 |
| Sul | ANA telemétricas (independente) | V1.8 | 45 | 12074 | +6.6% | 15.4% | 4.67 | 11.67 | 0.64 | 0.55 | 0.38 |
| Sul | ANA telemétricas (independente) | V1.9 | 45 | 12074 | -2.8% | 15.5% | 4.51 | 11.51 | 0.64 | 0.55 | 0.40 |
| Brasil | INMET convencionais | V1.8 | 106 | 20907 | -11.4% | 20.8% | 5.22 | 11.96 | 0.41 | 0.38 | 0.05 |
| Brasil | INMET convencionais | V1.9 | 106 | 20907 | -13.9% | 21.6% | 5.16 | 11.87 | 0.41 | 0.37 | 0.06 |
| Norte | INMET convencionais | V1.8 | 12 | 2498 | +4.1% | 11.9% | 6.93 | 13.41 | 0.34 | 0.31 | -0.11 |
| Norte | INMET convencionais | V1.9 | 12 | 2498 | +4.1% | 11.9% | 6.93 | 13.41 | 0.34 | 0.31 | -0.11 |
| Nordeste | INMET convencionais | V1.8 | 17 | 4316 | -9.3% | 22.8% | 3.68 | 9.27 | 0.44 | 0.43 | 0.04 |
| Nordeste | INMET convencionais | V1.9 | 17 | 4316 | -14.0% | 21.5% | 3.60 | 9.09 | 0.45 | 0.42 | 0.08 |
| Centro-Oeste | INMET convencionais | V1.8 | 11 | 2030 | -16.1% | 22.8% | 5.66 | 12.02 | 0.36 | 0.25 | 0.09 |
| Centro-Oeste | INMET convencionais | V1.9 | 11 | 2030 | -20.7% | 26.3% | 5.54 | 11.97 | 0.36 | 0.24 | 0.10 |
| Sudeste | INMET convencionais | V1.8 | 16 | 3639 | -8.2% | 14.6% | 4.81 | 11.39 | 0.45 | 0.43 | 0.09 |
| Sudeste | INMET convencionais | V1.9 | 16 | 3639 | -8.4% | 14.6% | 4.81 | 11.39 | 0.45 | 0.43 | 0.09 |
| Sul | INMET convencionais | V1.8 | 4 | 1097 | -4.5% | 11.2% | 5.51 | 11.42 | 0.53 | 0.53 | 0.13 |
| Sul | INMET convencionais | V1.9 | 4 | 1097 | -12.8% | 10.6% | 5.30 | 11.03 | 0.53 | 0.51 | 0.19 |
| Brasil | vazão da ANA nas bacias (independente) | V1.8 | 240 | 1659 | -15.8% | 35.6% | 21.24 | 34.54 | 0.64 | 0.43 | 0.08 |
| Brasil | vazão da ANA nas bacias (independente) | V1.9 | 240 | 1659 | -17.5% | 36.1% | 21.17 | 34.41 | 0.63 | 0.42 | 0.08 |
| Norte | vazão da ANA nas bacias (independente) | V1.8 | 20 | 130 | -8.7% | 28.8% | 36.71 | 48.49 | 0.78 | 0.49 | 0.30 |
| Norte | vazão da ANA nas bacias (independente) | V1.9 | 20 | 130 | -8.9% | 29.1% | 36.64 | 48.37 | 0.78 | 0.49 | 0.30 |
| Nordeste | vazão da ANA nas bacias (independente) | V1.8 | 61 | 459 | -19.3% | 47.3% | 14.36 | 26.60 | 0.56 | 0.02 | -0.60 |
| Nordeste | vazão da ANA nas bacias (independente) | V1.9 | 61 | 459 | -23.0% | 48.6% | 14.01 | 25.48 | 0.56 | 0.02 | -0.47 |
| Centro-Oeste | vazão da ANA nas bacias (independente) | V1.8 | 32 | 192 | -42.7% | 48.6% | 21.24 | 24.97 | 0.46 | -0.15 | -1.01 |
| Centro-Oeste | vazão da ANA nas bacias (independente) | V1.9 | 32 | 192 | -45.1% | 49.6% | 21.25 | 25.06 | 0.47 | -0.14 | -1.03 |
| Sudeste | vazão da ANA nas bacias (independente) | V1.8 | 87 | 637 | +2.2% | 24.2% | 20.70 | 30.91 | 0.73 | 0.40 | -0.17 |
| Sudeste | vazão da ANA nas bacias (independente) | V1.9 | 87 | 637 | +2.2% | 24.2% | 20.70 | 30.90 | 0.73 | 0.40 | -0.17 |
| Sul | vazão da ANA nas bacias (independente) | V1.8 | 40 | 241 | -36.8% | 38.8% | 27.44 | 50.72 | 0.30 | 0.17 | -0.07 |
| Sul | vazão da ANA nas bacias (independente) | V1.9 | 40 | 241 | -41.0% | 41.5% | 27.63 | 51.28 | 0.30 | 0.14 | -0.09 |
