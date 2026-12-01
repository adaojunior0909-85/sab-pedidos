# D30: fator contínuo no espaço × fator por região (validação cruzada por blocos de 5°, estações do INMET, 2026)

Cada célula: mediana do |viés| mensal por estação (%), cada bloco corrigido só com as estações dos outros blocos.

## Precipitação

| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |
|---|---|---|---|
| Brasil | 22.7% | 20.4% | 22.5% |
| Centro-Oeste | 24.6% | 19.9% | 20.8% |
| Nordeste | 23.8% | 28.2% | 32.1% |
| Norte | 25.3% | 21.6% | 20.2% |
| Sudeste | 20.4% | 21.7% | 20.3% |
| Sul | 9.4% | 15.8% | 15.8% |

## Radiação solar

| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |
|---|---|---|---|
| Brasil | 3.6% | 4.8% | 4.9% |
| Centro-Oeste | 3.9% | 2.1% | 2.4% |
| Nordeste | 3.6% | 4.5% | 4.7% |
| Norte | 3.2% | 5.4% | 6.0% |
| Sudeste | 2.9% | 4.0% | 2.1% |
| Sul | 7.5% | 12.1% | 12.1% |

## Velocidade do vento a 2 m

| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |
|---|---|---|---|
| Brasil | 41.4% | 42.4% | 39.8% |
| Centro-Oeste | 121.3% | 77.8% | 55.7% |
| Nordeste | 28.7% | 32.3% | 34.1% |
| Norte | 50.5% | 35.6% | 35.5% |
| Sudeste | 45.7% | 49.0% | 60.0% |
| Sul | 17.0% | 26.9% | 28.5% |

## Decisão (regra fixada antes)

- precipitação: **fica o fator por região** (Brasil 20.4% → 22.5% (precisa cair 10%); Nordeste: 28.2% → 32.1%).
- radiação solar: **fica o fator por região** (Brasil 4.8% → 4.9% (precisa cair 10%)).
- velocidade do vento a 2 m: **fica o fator por região** (Brasil 42.4% → 39.8% (precisa cair 10%); Sudeste: 49.0% → 60.0%).
