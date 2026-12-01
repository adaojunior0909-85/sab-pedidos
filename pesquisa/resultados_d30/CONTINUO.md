# D30: fator contínuo no espaço × fator por região (validação cruzada por blocos de 5°, estações do INMET, 2026)

Cada célula: mediana do |viés| mensal por estação (%), cada bloco corrigido só com as estações dos outros blocos.

## Precipitação

| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |
|---|---|---|---|
| Brasil | 21.9% | 25.2% | 28.8% |
| Centro-Oeste | 37.2% | 22.6% | 22.5% |
| Nordeste | 21.8% | 31.2% | 31.2% |
| Norte | 20.6% | 38.9% | 38.9% |
| Sudeste | 16.6% | 22.3% | 23.9% |
| Sul | 10.9% | 14.4% | 14.4% |

## Radiação solar

| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |
|---|---|---|---|
| Brasil | 3.0% | 4.8% | 3.8% |
| Centro-Oeste | 3.3% | 2.6% | 2.1% |
| Nordeste | 3.6% | 4.3% | 4.3% |
| Norte | 2.1% | 6.1% | 5.9% |
| Sudeste | 2.9% | 3.5% | 1.8% |
| Sul | 4.2% | 9.8% | 9.8% |

## Velocidade do vento a 2 m

| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |
|---|---|---|---|
| Brasil | 45.5% | 38.2% | 38.6% |
| Centro-Oeste | 86.1% | 61.4% | 65.0% |
| Nordeste | 35.4% | 34.1% | 35.0% |
| Norte | 76.7% | 38.2% | 42.6% |
| Sudeste | 35.9% | 48.1% | 45.4% |
| Sul | 7.9% | 9.1% | 9.1% |

## Decisão (regra fixada antes)

- precipitação: **fica o fator por região** (Brasil 25.2% → 28.8% (precisa cair 10%)).
- radiação solar: **o fator contínuo substitui o fator por região.**
- velocidade do vento a 2 m: **fica o fator por região** (Brasil 38.2% → 38.6% (precisa cair 10%); Centro-Oeste: 61.4% → 65.0%; Norte: 38.2% → 42.6%).
