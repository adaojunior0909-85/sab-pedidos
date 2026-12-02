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
| 0 | atual | 11.5% / 0.42 | 1.2% / 0.78 | 21.0% / 0.52 | 4.7% / 0.84 | 0.7% / 0.93 | 0.8% / 0.88 | 4.1% / 0.80 | 6.9% / 0.83 | ✅ |
| 1 | + precipitação | 6.1% / 0.42 | 1.2% / 0.78 | 21.0% / 0.52 | 4.7% / 0.84 | 0.7% / 0.93 | 0.8% / 0.88 | 4.1% / 0.80 | 6.9% / 0.83 | ❌ precipitação, Sul: |viés| 0.8% → 8.8% |
| 2 | + radiação solar | 6.1% / 0.42 | 0.0% / 0.78 | 21.0% / 0.52 | 3.4% / 0.84 | 0.7% / 0.93 | 0.8% / 0.88 | 4.1% / 0.80 | 6.9% / 0.83 | ❌ precipitação, Sul: |viés| 0.8% → 8.8% |
| 3 | + velocidade do vento | 6.1% / 0.42 | 0.0% / 0.78 | 11.2% / 0.49 | 2.3% / 0.84 | 0.7% / 0.93 | 0.8% / 0.88 | 4.1% / 0.80 | 6.9% / 0.83 | ❌ precipitação, Sul: |viés| 0.8% → 8.8%; velocidade do vento a 2 m: r diário 0.52 → 0.49 |

## Decisão (regras fixadas antes)

**A cascata para no passo 1**: a correção desse passo piora outra variável além da tolerância (ver a tabela).

