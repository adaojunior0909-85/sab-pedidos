# D36: fator por clima ou por pixel × fator por região (validação cruzada por blocos de 5°, 2026)

Cada célula: |viés| (%) da soma do estrato · mediana do |viés| por estação, com o bloco corrigido só pelas estações dos outros blocos. F0 sem correção · FR por região (V1.8) · FK por clima · FKR por clima × região · FP contínuo.

## Precipitação (514 estações, 3230 estação-meses)

| Estrato | Valor | Estações | Verdade | F0 | FR | FK | FKR | FP |
|---|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 514 | 125.3 mm/mês | 6.6 · 19.6 | 0.6 · 17.8 | 0.4 · 18.6 | 0.2 · 17.5 | 3.5 · 16.8 |
| regiao | Centro-Oeste | 105 | 109.0 mm/mês | 19.6 · 30.5 | 1.9 · 23.5 | 11.0 · 25.9 | 1.8 · 23.9 | 7.4 · 22.0 |
| regiao | Nordeste | 87 | 91.1 mm/mês | 10.3 · 25.2 | 1.1 · 28.3 | 2.7 · 31.4 | 11.3 · 35.0 | 2.5 · 27.9 |
| regiao | Norte | 58 | 170.6 mm/mês | 4.9 · 20.6 | 0.2 · 19.3 | 3.3 · 19.7 | 3.4 · 19.8 | 4.5 · 21.1 |
| regiao | Sudeste | 147 | 128.5 mm/mês | 6.1 · 17.7 | 2.1 · 16.2 | 1.6 · 14.4 | 2.5 · 16.3 | 3.2 · 14.3 |
| regiao | Sul | 117 | 134.2 mm/mês | 3.5 · 8.0 | 0.1 · 9.2 | 5.3 · 10.9 | 0.6 · 10.3 | 2.8 · 10.3 |
| clima | muito úmido | 17 | 227.6 mm/mês | 3.2 · 21.7 | 0.0 · 26.9 | 0.8 · 20.0 | 1.5 · 24.3 | 2.0 · 21.9 |
| clima | semiárido | 43 | 67.6 mm/mês | 18.9 · 36.7 | 9.9 · 35.8 | 8.0 · 41.6 | 24.9 · 52.4 | 2.6 · 37.4 |
| clima | subúmido seco | 32 | 75.1 mm/mês | 0.1 · 24.4 | 6.4 · 25.5 | 1.2 · 26.8 | 1.4 · 22.2 | 3.3 · 24.9 |
| clima | subúmido úmido | 227 | 116.5 mm/mês | 13.5 · 21.4 | 3.3 · 19.1 | 1.3 · 19.3 | 0.7 · 18.7 | 7.1 · 16.9 |
| clima | úmido | 195 | 143.6 mm/mês | 0.1 · 10.9 | 2.1 · 11.3 | 0.6 · 12.5 | 2.0 · 12.0 | 1.3 · 12.6 |
| altitude | 200–500 m | 146 | 112.0 mm/mês | 10.7 · 24.0 | 1.2 · 18.7 | 2.8 · 21.9 | 1.6 · 16.9 | 6.1 · 19.9 |
| altitude | 500–800 m | 108 | 122.6 mm/mês | 9.9 · 20.1 | 3.5 · 16.7 | 0.3 · 16.4 | 1.5 · 17.3 | 5.3 · 16.2 |
| altitude | < 200 m | 177 | 133.8 mm/mês | 2.2 · 16.0 | 2.5 · 15.8 | 1.7 · 16.9 | 0.6 · 17.7 | 0.3 · 15.1 |
| altitude | ≥ 800 m | 83 | 131.6 mm/mês | 6.3 · 17.6 | 2.4 · 17.8 | 1.5 · 17.7 | 0.6 · 17.6 | 4.4 · 17.6 |
| costa | interior | 413 | 119.4 mm/mês | 7.6 · 20.9 | 0.8 · 18.4 | 0.8 · 19.3 | 0.8 · 18.2 | 3.8 · 17.6 |
| costa | litoral | 101 | 144.3 mm/mês | 4.0 · 16.1 | 0.0 · 14.4 | 0.6 · 15.9 | 1.5 · 15.4 | 2.5 · 14.3 |
| estacao | DJF | 355 | 201.7 mm/mês | 3.0 · 23.8 | 0.8 · 23.1 | 1.2 · 23.3 | 0.8 · 24.7 | 4.6 · 23.5 |
| estacao | JJA | 388 | 62.4 mm/mês | 7.7 · 30.5 | 1.8 · 30.7 | 3.2 · 35.9 | 1.5 · 32.6 | 4.0 · 29.2 |
| estacao | MAM | 403 | 128.8 mm/mês | 7.0 · 25.0 | 1.6 · 25.5 | 3.0 · 24.6 | 0.5 · 27.5 | 1.5 · 23.0 |
| estacao | SON | 400 | 131.4 mm/mês | 10.2 · 26.7 | 0.1 · 22.9 | 1.1 · 26.6 | 0.5 · 23.2 | 4.4 · 24.6 |
| fonte | automáticas | 454 | 124.4 mm/mês | 6.0 · 19.3 | 0.1 · 16.9 | 0.2 · 16.8 | 0.1 · 17.0 | 3.3 · 15.9 |
| fonte | convencionais | 60 | 133.8 mm/mês | 11.6 · 21.4 | 4.7 · 21.0 | 5.5 · 26.1 | 0.6 · 20.5 | 5.0 · 21.5 |

Menor mediana do |viés| por estação no Brasil: **FP** (16.8%; F0 19.6%, FR 17.8%). Régua do D30, só como referência: o FK não cairia 10% sobre o FR.

## Radiação solar (49 estações, 308 estação-meses)

| Estrato | Valor | Estações | Verdade | F0 | FR | FK | FKR | FP |
|---|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 49 | 18.1 MJ/m²/dia | 1.2 · 3.2 | 0.9 · 4.4 | 0.3 · 3.4 | 0.8 · 3.7 | 0.7 · 4.0 |
| regiao | Centro-Oeste | 5 | 18.1 MJ/m²/dia | 0.5 · 2.7 | 0.7 · 3.5 | 1.8 · 2.5 | 0.8 · 3.5 | 1.5 · 3.5 |
| regiao | Nordeste | 22 | 19.5 MJ/m²/dia | 0.3 · 3.3 | 1.6 · 4.2 | 1.0 · 4.0 | 1.7 · 4.3 | 1.8 · 4.3 |
| regiao | Norte | 9 | 17.6 MJ/m²/dia | 5.0 · 2.5 | 1.0 · 6.8 | 3.6 · 1.8 | 0.2 · 2.7 | 0.4 · 4.2 |
| regiao | Sudeste | 10 | 16.7 MJ/m²/dia | 0.5 · 3.0 | 0.3 · 3.7 | 1.3 · 2.6 | 0.2 · 2.9 | 0.8 · 2.7 |
| regiao | Sul | 3 | 16.1 MJ/m²/dia | 0.9 · 4.2 | 0.4 · 7.6 | 1.8 · 3.5 | 0.3 · 7.3 | 0.4 · 7.6 |
| clima | semiárido | 12 | 20.8 MJ/m²/dia | 1.2 · 2.7 | 3.4 · 3.2 | 2.2 · 2.6 | 2.2 · 2.5 | 3.2 · 3.8 |
| clima | subúmido seco | 4 | 18.2 MJ/m²/dia | 2.7 · 1.6 | 2.1 · 3.4 | 0.1 · 4.8 | 0.1 · 5.9 | 1.0 · 3.9 |
| clima | subúmido úmido | 19 | 18.2 MJ/m²/dia | 1.7 · 4.1 | 1.7 · 4.9 | 0.2 · 3.3 | 0.9 · 4.0 | 1.5 · 4.9 |
| clima | úmido | 14 | 15.9 MJ/m²/dia | 2.2 · 3.0 | 1.6 · 4.0 | 1.2 · 3.5 | 0.4 · 3.5 | 2.3 · 3.8 |
| altitude | 200–500 m | 14 | 19.5 MJ/m²/dia | 0.7 · 2.1 | 3.7 · 4.8 | 0.7 · 3.0 | 1.3 · 2.9 | 2.6 · 4.0 |
| altitude | 500–800 m | 10 | 17.6 MJ/m²/dia | 1.8 · 3.3 | 0.3 · 3.0 | 0.1 · 1.8 | 0.4 · 2.6 | 0.0 · 2.2 |
| altitude | < 200 m | 15 | 18.0 MJ/m²/dia | 1.8 · 4.2 | 0.3 · 6.2 | 0.5 · 3.8 | 1.5 · 6.0 | 0.1 · 6.2 |
| altitude | ≥ 800 m | 10 | 17.1 MJ/m²/dia | 0.7 · 2.9 | 0.1 · 3.8 | 1.0 · 3.1 | 0.2 · 3.9 | 0.3 · 3.4 |
| costa | interior | 43 | 18.2 MJ/m²/dia | 1.4 · 2.7 | 0.9 · 4.2 | 0.1 · 3.3 | 0.6 · 3.5 | 0.6 · 4.0 |
| costa | litoral | 6 | 17.6 MJ/m²/dia | 0.3 · 4.3 | 1.4 · 6.1 | 1.6 · 4.0 | 2.7 · 5.7 | 1.9 · 5.7 |
| estacao | DJF | 39 | 19.2 MJ/m²/dia | 1.7 · 3.8 | 0.1 · 4.9 | 0.8 · 3.0 | 0.6 · 2.9 | 0.1 · 3.8 |
| estacao | JJA | 35 | 17.1 MJ/m²/dia | 0.6 · 4.1 | 1.6 · 4.7 | 0.1 · 3.5 | 0.8 · 4.4 | 1.4 · 4.7 |
| estacao | MAM | 40 | 17.2 MJ/m²/dia | 2.3 · 4.6 | 0.6 · 4.9 | 0.5 · 4.3 | 1.4 · 4.3 | 0.3 · 4.9 |
| estacao | SON | 29 | 20.5 MJ/m²/dia | 0.4 · 3.5 | 1.7 · 5.5 | 0.2 · 3.4 | 0.2 · 3.9 | 1.2 · 5.6 |
| fonte | convencionais | 49 | 18.1 MJ/m²/dia | 1.2 · 3.2 | 0.9 · 4.4 | 0.3 · 3.4 | 0.8 · 3.7 | 0.7 · 4.0 |

Menor mediana do |viés| por estação no Brasil: **F0** (3.2%; F0 3.2%, FR 4.4%). Régua do D30, só como referência: o FK cairia ≥ 10% sobre o FR.

