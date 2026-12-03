# D23: SAB × estações convencionais do INMET, diário e mensal (1961–2026)

626 estações. SAB = asset SAB_V1 como está gravado: BR-DWGD em 1961–2025 e ERA5-Land calibrado (motor V1.7) em 2026.
Ressalvas: a estação mede um ponto e o pixel ~11 km (parte do erro diário é escala); em 1961–2025 o BR-DWGD foi
interpolado a partir destas estações (comparação não independente); 2026 é independente e vem à parte.
Viés = SAB − estação; EMA = erro médio absoluto; RMSE = raiz do erro quadrático médio; r = correlação;
r anom. = correlação das anomalias (sem o ciclo do ano). Radiação solar da estação pela insolação (Angström);
evapotranspiração de referência da estação pela FAO-56 com os dados da própria estação.

## Resumo

Viés (SAB − estação) e correlação (r). 1961–2026 = histórico (BR-DWGD, não independente); 2026 = V1.7, independente.

| Variável | Diário 1961–2026 | Mensal 1961–2026 | Diário 2026 | Mensal 2026 |
|---|---|---|---|---|
| Temperatura máxima do ar | −0,11 °C · r 0,99 | −0,12 °C · r 0,99 | −0,23 °C · r 0,93 | −0,20 °C · r 0,98 |
| Temperatura mínima do ar | 0,00 °C · r 0,98 | 0,00 °C · r 0,98 | −0,06 °C · r 0,88 | −0,17 °C · r 0,92 |
| Umidade relativa do ar | −0,52 pontos · r 0,89 | −0,51 pontos · r 0,91 | −3,44 pontos · r 0,80 | −3,07 pontos · r 0,86 |
| Déficit de pressão de vapor | +0,01 kPa · r 0,93 | 0,00 kPa · r 0,94 | +0,10 kPa · r 0,83 | +0,07 kPa · r 0,89 |
| Radiação solar | −0,08 MJ/m² (−0,5%) · r 0,91 | −0,09 MJ/m²/dia (−0,5%) · r 0,96 | +0,20 MJ/m² (+1,1%) · r 0,78 | +0,21 MJ/m²/dia (+1,2%) · r 0,92 |
| Velocidade do vento a 2 m | +0,01 m/s (+0,9%) · r 0,69 | +0,01 m/s (+0,8%) · r 0,75 | +0,26 m/s (+22,7%) · r 0,52 | +0,24 m/s (+20,9%) · r 0,64 |
| Evapotranspiração de referência | +0,03 mm (+0,8%) · r 0,93 | +0,03 mm/dia (+0,7%) · r 0,96 | +0,22 mm (+5,5%) · r 0,84 | +0,18 mm/dia (+4,5%) · r 0,93 |
| Precipitação | −0,12 mm/dia (−2,9%) · r 0,78 | −3,59 mm/mês (−2,9%) · r 0,93 | −0,70 mm/dia (−15,5%) · r 0,42 | −16,49 mm/mês (−13,4%) · r 0,81 |

**Principais achados**

1. **Temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar e evapotranspiração de referência ficam quase iguais às estações** no histórico (r de 0,89 a 0,99 no diário, viés de no máximo 1%). Lembre: em 1961–2025 essas estações entram no BR-DWGD.
2. **Precipitação: o total está certo (−2,9%), o dia é mais difícil** (r 0,78). O SAB marca 91% dos dias com ≥ 1 mm na estação, com 34% de alarme falso. Nos 7.929 pluviômetros da ANA, os extremos de um dia ficam 25% a 35% abaixo do posto (a grade de 11 km suaviza o ponto).
3. **Velocidade do vento a 2 m: nível certo (+0,9%), mas o ritmo diário é o mais fraco** (r 0,69).
4. **2026 (V1.7, independente) é a parte fraca:** as temperaturas seguem boas (r 0,88 a 0,93), mas a precipitação cai para r 0,42 (−15,5%), o vento fica 22,7% acima e a umidade relativa do ar 3,4 pontos abaixo. A V1.8 corrige o nível da precipitação e do vento.
5. **Outras 7 bases nas mesmas estações:** de 1961 a 2025 o SAB tem o r maior em todos os pares (precipitação diária 0,72–0,85 contra 0,28–0,53); em 2026, na precipitação, empata no diário e fica atrás no mensal.
6. **Fora da tabela:** a amplitude térmica (das temperaturas máxima e mínima) ainda não foi calculada à parte; as outras 10 variáveis do SAB não são medidas por estação e estão no `registro/ESTATISTICAS.md`.

## Tabelas completas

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

## Outras referências para as mesmas variáveis

### Pluviômetros da ANA (precipitação)

| Referência | Período | Escala | Viés | Erro | r e acerto do dia | Arquivo |
|---|---|---|---|---|---|---|
| 7.929 pluviômetros (≥ 120 meses completos) | 1961–2025 | Diário | −0,1% | EMA 2,7 mm | r 0,76; detecção ≥ 1 mm 93% (alarme falso 40%); ≥ 10 mm 69% (34%) | `resultados_d17/RESULTADOS.md` |
| Idem | 1961–2025 | Mensal | 0,0% | EMA 25 mm/mês | r 0,92 | idem |
| Idem, extremos | 1961–2025 | Diário | total 0%; máximo de 1 dia −25%; percentil 99 −35% (só o efeito da área do pixel já dá −11%) | — | — | idem |
| 1.279 pluviômetros estáveis | 2010–2024 | Mensal | −0,6% (IC 95%: −1,1% a 0,0%) | — | — | `resultados_decisiva/RESULTADOS_D1.md` |
| 45 pluviômetros telemétricos no Sul (V1.7) | 2026 | Mensal | 161,3 × 167,7 mm/mês (−3,8%) | — | r 0,70 | `registro/VALORES_ATUAIS_E_V18.md` |
| Pluviômetros por região (V1.7) | 2026 | Diário | — | EMA de 4,10 mm/dia (Nordeste) a 8,70 mm/dia (Norte) | — | `resultados_d21/RESULTADOS.md` |

### Estações automáticas do INMET

| Referência | Período | Escala | Resultado | Arquivo |
|---|---|---|---|---|
| 452 estações automáticas (V1.7) | 2026 | Mensal | Precipitação 116,7 × 124,4 mm/mês (−6,2%); r 0,46 | `registro/VALORES_ATUAIS_E_V18.md` |
| Estações automáticas | 2025 | Mensal | Temperatura máxima do ar +0,01 °C; mínima +0,02 °C; umidade relativa do ar +0,2 ponto; déficit de pressão de vapor −0,01 kPa; radiação solar −1,6%; velocidade do vento a 2 m −2,7%; evapotranspiração de referência −0,6% | D6 (`registro/ESTATISTICAS.md`, versão de 30/11) |

As automáticas ainda não entram na tabela diária de 1961–2026 acima (só as convencionais).

### Outras bases nas mesmas estações do INMET (D23 emenda 1, `BASES.md`)

Faixa da correlação (r) do SAB e das outras bases, cada par na mesma amostra. Em 2026 o SAB é a V1.7.

| Variável | Período | Escala | Bases | r do SAB | r das bases |
|---|---|---|---|---|---|
| Temperatura máxima do ar | 1961–2025 | Diário | ERA5-Land, GLDAS 2.0, GLDAS 2.1, NASA POWER | 0.98 a 0.99 | 0.78 a 0.93 |
| Temperatura máxima do ar | 1961–2025 | Mensal | ERA5-Land, GLDAS 2.0, GLDAS 2.1, NASA POWER | 0.98 a 0.99 | 0.84 a 0.96 |
| Temperatura máxima do ar | 2026 | Diário | ERA5-Land, GLDAS 2.1, NASA POWER | 0.93 | 0.81 a 0.90 |
| Temperatura máxima do ar | 2026 | Mensal | ERA5-Land, GLDAS 2.1, NASA POWER | 0.98 | 0.87 a 0.94 |
| Temperatura mínima do ar | 1961–2025 | Diário | ERA5-Land, GLDAS 2.0, GLDAS 2.1, NASA POWER | 0.98 a 0.99 | 0.84 a 0.91 |
| Temperatura mínima do ar | 1961–2025 | Mensal | ERA5-Land, GLDAS 2.0, GLDAS 2.1, NASA POWER | 0.98 a 0.99 | 0.92 a 0.94 |
| Temperatura mínima do ar | 2026 | Diário | ERA5-Land, GLDAS 2.1, NASA POWER | 0.88 a 0.92 | 0.83 a 0.87 |
| Temperatura mínima do ar | 2026 | Mensal | ERA5-Land, GLDAS 2.1, NASA POWER | 0.92 a 0.96 | 0.85 a 0.88 |
| Radiação solar | 1961–2025 | Diário | ERA5-Land, GLDAS 2.0, GLDAS 2.1, NASA POWER | 0.91 a 0.94 | 0.58 a 0.89 |
| Radiação solar | 1961–2025 | Mensal | ERA5-Land, GLDAS 2.0, GLDAS 2.1, NASA POWER | 0.95 a 0.97 | 0.86 a 0.94 |
| Radiação solar | 2026 | Diário | ERA5-Land, GLDAS 2.1, NASA POWER | 0.78 a 0.83 | 0.77 a 0.83 |
| Radiação solar | 2026 | Mensal | ERA5-Land, GLDAS 2.1, NASA POWER | 0.92 a 0.95 | 0.87 a 0.95 |
| Precipitação | 1961–2025 | Diário | CHIRPS, ERA5-Land, GLDAS 2.0, GLDAS 2.1, IMERG, PERSIANN, NASA POWER | 0.72 a 0.85 | 0.28 a 0.53 |
| Precipitação | 1961–2025 | Mensal | CHIRPS, ERA5-Land, GLDAS 2.0, GLDAS 2.1, IMERG, PERSIANN, NASA POWER | 0.91 a 0.95 | 0.76 a 0.93 |
| Precipitação | 2026 | Diário | CHIRPS, ERA5-Land, GLDAS 2.1, PERSIANN, NASA POWER | 0.40 a 0.45 | 0.40 a 0.46 |
| Precipitação | 2026 | Mensal | CHIRPS, ERA5-Land, GLDAS 2.1, PERSIANN, NASA POWER | 0.80 a 0.83 | 0.83 a 0.93 |

## As outras variáveis do SAB (fora desta tabela)

Amplitude térmica (derivada das temperaturas máxima e mínima: ainda não calculada à parte), precipitação efetiva,
escoamento superficial e subsuperficial, evapotranspiração real, transpiração, déficit hídrico, umidade volumétrica
do solo (0–5 e 0–100 cm), temperatura do solo e temperatura de superfície (folha) são conferidas contra outras
referências (satélites SMAP, MODIS e MOD16, vazão dos rios, balanço das bacias, GLEAM, TerraClimate): tabela
completa das 19 variáveis em `registro/ESTATISTICAS.md`.

Por região e por década (diário e mensal): `medidas.csv` (a coluna `variavel` usa os códigos: tmax, tmin, ur, vpd, rs, u2, eto = evapotranspiração de referência, chuva = precipitação).
