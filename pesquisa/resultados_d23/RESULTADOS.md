# D23: SAB × estações convencionais do INMET, diário e mensal (1961–2026)

626 estações. SAB = asset SAB_V1 como está gravado: BR-DWGD em 1961–2025 e ERA5-Land calibrado (motor V1.7) em 2026.
Ressalvas: a estação mede um ponto e o pixel ~11 km (parte do erro diário é escala); em 1961–2025 o BR-DWGD foi
interpolado a partir destas estações (comparação não independente); 2026 é independente e vem à parte.
Viés = SAB − estação; EMA = erro médio absoluto; RMSE = raiz do erro quadrático médio; r = correlação;
r anom. = correlação das anomalias (sem o ciclo do ano). Radiação solar da estação pela insolação (Angström);
evapotranspiração de referência da estação pela FAO-56 com os dados da própria estação.

## Diário (Brasil, 1961–2026)

| Variável | Estações | Pares | Viés | Viés % | EMA | RMSE | r | r anom. |
|---|---|---|---|---|---|---|---|---|
| Temperatura máxima do ar (°C) | 561 | 6,106,776 | -0.11 | — | 0.33 | 0.71 | 0.99 | 0.98 |
| Temperatura mínima do ar (°C) | 563 | 6,204,533 | -0.00 | — | 0.38 | 0.85 | 0.98 | 0.95 |
| Umidade relativa do ar (pontos) | 555 | 5,727,502 | -0.52 | — | 4.51 | 6.03 | 0.89 | 0.84 |
| Déficit de pressão de vapor (kPa) | 545 | 5,347,744 | +0.01 | — | 0.15 | 0.20 | 0.93 | 0.88 |
| Radiação solar (MJ/m²) | 445 | 4,947,855 | -0.08 | -0.5% | 1.62 | 2.27 | 0.91 | 0.88 |
| Velocidade do vento a 2 m (m/s) | 544 | 5,279,104 | +0.01 | +0.9% | 0.57 | 0.78 | 0.69 | 0.56 |
| Evapotranspiração de referência (mm) | 425 | 3,784,785 | +0.03 | +0.8% | 0.38 | 0.52 | 0.93 | 0.88 |
| Precipitação (mm) | 569 | 6,346,419 | -0.12 | -2.9% | 2.71 | 6.87 | 0.78 | 0.76 |

Precipitação diária: detecção de dia ≥ 1 mm 91% (alarme falso 34%); ≥ 10 mm 71% (alarme falso 33%). Correlação com a leitura da estação no mesmo dia 0.78 × no dia seguinte 0.30.

## Mensal (Brasil, 1961–2026)

| Variável | Estações | Pares | Viés | Viés % | EMA | RMSE | r | r anom. |
|---|---|---|---|---|---|---|---|---|
| Temperatura máxima do ar (°C) | 561 | 198,165 | -0.12 | — | 0.31 | 0.59 | 0.99 | 0.96 |
| Temperatura mínima do ar (°C) | 561 | 201,031 | -0.00 | — | 0.35 | 0.75 | 0.98 | 0.88 |
| Umidade relativa do ar (pontos) | 555 | 185,162 | -0.51 | — | 3.28 | 4.56 | 0.91 | 0.77 |
| Déficit de pressão de vapor (kPa) | 541 | 172,144 | +0.00 | — | 0.11 | 0.15 | 0.94 | 0.83 |
| Radiação solar (MJ/m²) | 444 | 159,378 | -0.09 | -0.5% | 0.74 | 1.03 | 0.96 | 0.87 |
| Velocidade do vento a 2 m (m/s) | 543 | 169,253 | +0.01 | +0.8% | 0.42 | 0.56 | 0.75 | 0.49 |
| Evapotranspiração de referência (mm) | 424 | 118,904 | +0.03 | +0.7% | 0.22 | 0.33 | 0.96 | 0.84 |
| Precipitação (mm/mês) | 568 | 190,350 | -3.59 | -2.9% | 26.96 | 45.05 | 0.93 | 0.84 |

## Diário (Brasil, 2026, independente)

| Variável | Estações | Pares | Viés | Viés % | EMA | RMSE | r | r anom. |
|---|---|---|---|---|---|---|---|---|
| Temperatura máxima do ar (°C) | 79 | 15,349 | -0.23 | — | 1.16 | 1.53 | 0.93 | 0.80 |
| Temperatura mínima do ar (°C) | 97 | 19,264 | -0.06 | — | 1.27 | 1.73 | 0.88 | 0.65 |
| Umidade relativa do ar (pontos) | 75 | 14,616 | -3.44 | — | 6.77 | 9.18 | 0.80 | 0.61 |
| Déficit de pressão de vapor (kPa) | 63 | 11,689 | +0.10 | — | 0.27 | 0.36 | 0.83 | 0.64 |
| Radiação solar (MJ/m²) | 66 | 12,377 | +0.20 | +1.1% | 2.49 | 3.35 | 0.78 | 0.68 |
| Velocidade do vento a 2 m (m/s) | 92 | 17,046 | +0.26 | +22.7% | 0.69 | 0.87 | 0.52 | 0.32 |
| Evapotranspiração de referência (mm) | 48 | 7,166 | +0.22 | +5.5% | 0.60 | 0.78 | 0.84 | 0.66 |
| Precipitação (mm) | 106 | 22,732 | -0.70 | -15.5% | 4.72 | 11.33 | 0.42 | 0.34 |

Precipitação diária: detecção de dia ≥ 1 mm 80% (alarme falso 43%); ≥ 10 mm 41% (alarme falso 54%). Correlação com a leitura da estação no mesmo dia 0.42 × no dia seguinte 0.36.

## Mensal (Brasil, 2026, independente)

| Variável | Estações | Pares | Viés | Viés % | EMA | RMSE | r | r anom. |
|---|---|---|---|---|---|---|---|---|
| Temperatura máxima do ar (°C) | 57 | 363 | -0.20 | — | 0.61 | 0.77 | 0.98 | 0.82 |
| Temperatura mínima do ar (°C) | 73 | 467 | -0.17 | — | 0.83 | 1.22 | 0.92 | 0.60 |
| Umidade relativa do ar (pontos) | 57 | 347 | -3.07 | — | 4.85 | 7.10 | 0.86 | 0.42 |
| Déficit de pressão de vapor (kPa) | 47 | 279 | +0.07 | — | 0.18 | 0.26 | 0.89 | 0.51 |
| Radiação solar (MJ/m²) | 49 | 308 | +0.21 | +1.2% | 0.95 | 1.31 | 0.92 | 0.59 |
| Velocidade do vento a 2 m (m/s) | 61 | 436 | +0.24 | +20.9% | 0.49 | 0.60 | 0.64 | 0.26 |
| Evapotranspiração de referência (mm) | 29 | 166 | +0.18 | +4.5% | 0.30 | 0.40 | 0.93 | 0.50 |
| Precipitação (mm/mês) | 50 | 295 | -16.49 | -13.4% | 44.44 | 73.83 | 0.81 | 0.60 |

## As outras variáveis do SAB (fora desta tabela)

Amplitude térmica (derivada das temperaturas máxima e mínima: ainda não calculada à parte), precipitação efetiva, escoamento superficial e
subsuperficial, evapotranspiração real, transpiração, déficit hídrico, umidade volumétrica do solo (0–5 e 0–100 cm),
temperatura do solo e temperatura de superfície (folha) são conferidas contra outras referências (satélites SMAP,
MODIS e MOD16, vazão dos rios, balanço das bacias, GLEAM, TerraClimate): tabela completa das 19 variáveis em
`registro/ESTATISTICAS.md`.

Por região e por década (diário e mensal): `medidas.csv` (a coluna `variavel` usa os códigos: tmax, tmin, ur, vpd, rs, u2, eto = evapotranspiração de referência, chuva = precipitação).
