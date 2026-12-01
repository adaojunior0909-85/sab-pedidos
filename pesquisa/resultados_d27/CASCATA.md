# D27: cascata das correções da V1.8, da mais influente para a menos (estações do INMET, 2026)

Ressalva: estas estações entraram na calibração da V1.8 (D6); o teste mostra a interação entre as correções.

## Influência de cada correção (onde ela vale)

| Correção | Dias-estação afetados | Precipitação | Radiação solar | Vento a 2 m | Evapotranspiração de referência | Variáveis derivadas que mudam junto |
|---|---|---|---|---|---|---|
| precipitação | 23877 | 12.6% | 0.0% | 0.0% | 0.0% | 7: precipitação efetiva, escoamento superficial, escoamento subsuperficial, evapotranspiração real (T2), déficit hídrico, transpiração, balanço hídrico |
| radiação solar | 8293 | 0.0% | 5.9% | 0.0% | 4.4% | 4: evapotranspiração de referência, déficit hídrico, teto da evapotranspiração real, transpiração |
| velocidade do vento a 2 m | 14962 | 0.0% | 0.0% | 17.5% | 2.7% | 3: evapotranspiração de referência, déficit hídrico, teto da evapotranspiração real |

## Cascata (|viés| mensal no Brasil e r diário; tolerância: +3 pontos por região, −0,01 no r)

| Passo | O que entra | precipitação | radiação solar | velocidade do vento a 2 m | evapotranspiração de referência | temperatura máxima do ar | temperatura mínima do ar | umidade relativa do ar | déficit de pressão de vapor | Mantido? |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | atual | 65.2% / 0.42 | 174.9% / 0.78 | 166.6% / 0.52 | 341.9% / 0.84 | 123.4% / 0.93 | 80.1% / 0.88 | 135.4% / 0.80 | 203.6% / 0.83 | ✅ |
| 1 | + precipitação | 74.8% / 0.42 | 174.9% / 0.78 | 166.6% / 0.52 | 341.9% / 0.84 | 123.4% / 0.93 | 80.1% / 0.88 | 135.4% / 0.80 | 203.6% / 0.83 | ❌ precipitação, Brasil: |viés| 65.2% → 74.8%; precipitação, Centro-Oeste: |viés| 11.4% → 27.6%; precipitação, Nordeste: |viés| 68.6% → 90.4% |
| 2 | + radiação solar | 74.8% / 0.42 | 171.7% / 0.78 | 166.6% / 0.52 | 338.0% / 0.84 | 123.4% / 0.93 | 80.1% / 0.88 | 135.4% / 0.80 | 203.6% / 0.83 | ❌ precipitação, Brasil: |viés| 65.2% → 74.8%; precipitação, Centro-Oeste: |viés| 11.4% → 27.6%; precipitação, Nordeste: |viés| 68.6% → 90.4% |
| 3 | + velocidade do vento | 74.8% / 0.42 | 171.7% / 0.78 | 145.1% / 0.49 | 333.4% / 0.84 | 123.4% / 0.93 | 80.1% / 0.88 | 135.4% / 0.80 | 203.6% / 0.83 | ❌ precipitação, Brasil: |viés| 65.2% → 74.8%; precipitação, Centro-Oeste: |viés| 11.4% → 27.6%; precipitação, Nordeste: |viés| 68.6% → 90.4% |

## Decisão (regras fixadas antes)

**A cascata para no passo 1**: a correção desse passo piora outra variável além da tolerância (ver a tabela).

