# Umidade do solo: degrau de 2015 e viés seco contra o GLDAS, ponto a ponto (04/12/2026 01:41, Brasília)

Emenda 5 do D35 (item U). Sem Earth Engine: cache da conferência de 04/12 01h18. SAB 0–5 cm × GLDAS Noah 0–10 cm, dia 15 de cada mês, 1961–2025, 2.000 pontos do SMAP. Mediana dos pontos, IC 95% por bootstrap.

## U1. O degrau de 2015 é especial? (degrau = 5 anos depois − 5 anos antes, m³/m³)

| Ano | SAB − GLDAS (IC 95%) | Só SAB (IC) | Só GLDAS (IC) |
|---|---|---|---|
| 2005 | -0.0004 (-0.0008 a -0.0001) | -0.0042 (-0.0048 a -0.0037) | -0.0050 (-0.0054 a -0.0047) |
| 2006 | -0.0010 (-0.0012 a -0.0006) | -0.0012 (-0.0015 a -0.0010) | -0.0007 (-0.0010 a -0.0004) |
| 2007 | +0.0015 (+0.0011 a +0.0018) | -0.0003 (-0.0005 a -0.0000) | -0.0014 (-0.0016 a -0.0011) |
| 2008 | +0.0006 (+0.0002 a +0.0011) | +0.0013 (+0.0012 a +0.0016) | +0.0018 (+0.0014 a +0.0022) |
| 2009 | +0.0012 (+0.0008 a +0.0016) | +0.0026 (+0.0023 a +0.0029) | +0.0015 (+0.0011 a +0.0021) |
| 2010 | +0.0029 (+0.0026 a +0.0032) | +0.0009 (+0.0007 a +0.0013) | -0.0021 (-0.0024 a -0.0017) |
| 2011 | +0.0038 (+0.0034 a +0.0042) | +0.0003 (-0.0001 a +0.0007) | -0.0035 (-0.0038 a -0.0030) |
| 2012 | +0.0055 (+0.0050 a +0.0063) | -0.0013 (-0.0017 a -0.0008) | -0.0064 (-0.0069 a -0.0060) |
| 2013 | +0.0067 (+0.0059 a +0.0074) | -0.0033 (-0.0037 a -0.0029) | -0.0092 (-0.0097 a -0.0088) |
| 2014 | +0.0061 (+0.0053 a +0.0068) | -0.0039 (-0.0043 a -0.0036) | -0.0099 (-0.0108 a -0.0091) |
| 2015 | +0.0043 (+0.0034 a +0.0057) | -0.0038 (-0.0040 a -0.0035) | -0.0085 (-0.0094 a -0.0071) |
| 2016 | -0.0000 (-0.0007 a +0.0009) | -0.0042 (-0.0046 a -0.0038) | -0.0053 (-0.0064 a -0.0045) |
| 2017 | -0.0063 (-0.0068 a -0.0057) | -0.0040 (-0.0044 a -0.0035) | +0.0016 (+0.0011 a +0.0022) |
| 2018 | -0.0072 (-0.0078 a -0.0064) | -0.0027 (-0.0031 a -0.0024) | +0.0039 (+0.0034 a +0.0046) |
| 2019 | -0.0059 (-0.0068 a -0.0050) | -0.0052 (-0.0056 a -0.0049) | +0.0012 (+0.0001 a +0.0022) |
| 2020 | -0.0067 (-0.0083 a -0.0046) | -0.0074 (-0.0078 a -0.0069) | -0.0019 (-0.0032 a -0.0006) |

**Leitura (regra fixada antes):** 2015 NÃO é mudança de série especial (degrau +0.0043; maior |degrau| dos outros anos 0.0072; mediana 0.0038). Lado do degrau (U2): **GLDAS**.

## U3. Viés SAB − GLDAS por região e clima (m³/m³)

| Estrato | Pontos | Viés 1961–2025 (IC) | Até 2014 | 2015 em diante | Degrau 2015 | Pontos |viés| > 0,05 | Pontos |degrau| > 0,02 |
|---|---|---|---|---|---|---|---|
| Brasil | 2000 | -0.037 (-0.043 a -0.031) | -0.040 | -0.027 | +0.0043 | 1293 | 600 |
| Norte | 917 | +0.008 (-0.001 a +0.014) | +0.005 | +0.014 | +0.0084 | 543 | 193 |
| Nordeste | 343 | -0.071 (-0.077 a -0.063) | -0.072 | -0.062 | -0.0083 | 243 | 118 |
| Centro-Oeste | 388 | -0.070 (-0.078 a -0.059) | -0.074 | -0.050 | +0.0119 | 270 | 161 |
| Sudeste | 226 | -0.073 (-0.081 a -0.066) | -0.072 | -0.074 | -0.0160 | 171 | 116 |
| Sul | 126 | +0.002 (-0.024 a +0.019) | +0.001 | +0.006 | -0.0021 | 66 | 12 |
| muito úmido | 174 | +0.026 (+0.013 a +0.046) | +0.025 | +0.037 | +0.0022 | 90 | 22 |
| semiárido | 178 | -0.070 (-0.075 a -0.063) | -0.070 | -0.064 | -0.0039 | 128 | 63 |
| subúmido seco | 129 | -0.079 (-0.091 a -0.062) | -0.078 | -0.070 | -0.0068 | 95 | 56 |
| subúmido úmido | 639 | -0.071 (-0.077 a -0.066) | -0.074 | -0.060 | +0.0006 | 459 | 276 |
| úmido | 880 | +0.002 (-0.005 a +0.010) | -0.000 | +0.012 | +0.0082 | 521 | 183 |

## Pontos marcados (lista completa em `degrau_vies_por_ponto.csv`; vão ao inventário de tratamentos)

- |viés| > 0.05 m³/m³: 1293 pontos; |degrau 2015| > 0.02 m³/m³: 600 pontos; os dois: 386.
- Os 15 mais secos: 984 (Norte, -0.263), 813 (Sudeste, -0.233), 1503 (Centro-Oeste, -0.232), 1426 (Norte, -0.228), 442 (Centro-Oeste, -0.227), 1041 (Centro-Oeste, -0.226), 911 (Norte, -0.224), 513 (Centro-Oeste, -0.224), 1096 (Centro-Oeste, -0.224), 969 (Nordeste, -0.222), 633 (Centro-Oeste, -0.221), 572 (Sudeste, -0.221), 138 (Centro-Oeste, -0.221), 271 (Norte, -0.219), 921 (Centro-Oeste, -0.219).
- Os 15 maiores degraus: 1258 (Sudeste, +0.112), 491 (Sudeste, +0.107), 84 (Centro-Oeste, +0.087), 340 (Centro-Oeste, +0.087), 1132 (Sudeste, -0.083), 1605 (Sudeste, -0.071), 296 (Sudeste, -0.069), 584 (Nordeste, -0.069), 1836 (Nordeste, -0.067), 921 (Centro-Oeste, +0.066), 1130 (Centro-Oeste, +0.066), 970 (Centro-Oeste, +0.066), 1622 (Sudeste, +0.066), 390 (Centro-Oeste, +0.065), 981 (Sul, +0.065).

## Como ler (fixado antes, emenda 5)

- GLDAS é modelo, não verdade: o viés é diferença entre duas estimativas. O tratamento do viés seco só é testado contra o SMAP (2015–2025, pontos fora do ajuste) e contra o GLDAS por década; não é calibrado no GLDAS.
- Se 2015 NÃO é especial, o "degrau de 2015" é variação comum entre períodos e não pede tratamento próprio; o U0T volta a depender só do viés seco. Se É especial e o lado é o SAB, o tratamento é testado no SAB (homogeneização na data, D10); se o lado é o GLDAS, o SAB não muda.

