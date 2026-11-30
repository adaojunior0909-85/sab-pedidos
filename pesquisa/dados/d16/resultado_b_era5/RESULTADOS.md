# Resultados: previsão estendida de chuva e temperatura

Protocolo: `pesquisa/PROTOCOLO.md`. 989 pontos classe A. Treino 1982-2010; teste 2011 em diante. MSESS > 0 = melhor que a média histórica; acerto de tercil: 33% = acaso.

## 1. Quantas células têm previsão aprovada (5 regiões x 4 estações = 20 por linha)

| Variável | Alvo | Aprovadas | Métodos escolhidos nas aprovadas |
|---|---|---|---|
| Vento (m/s) | M2 (dias ~31-60) | 2 de 20 | ENS (2) |
| Vento (m/s) | M3 (dias ~61-90) | 1 de 20 | ENS (1) |
| Vento (m/s) | Q1 (dias ~16-31) | 5 de 20 | ENS (4), C1 (1) |

## 2. Paraná: método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Vento (m/s) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 32% | +0.00 | sem sinal: média histórica |
| Vento (m/s) | M2 | JJA | E2 | -0.01 (-0.13 a +0.10) | 36% | -0.00 | sem sinal: média histórica |
| Vento (m/s) | M2 | MAM | R2 | -0.10 (-0.26 a +0.04) | 34% | -0.04 | sem sinal: média histórica |
| Vento (m/s) | M2 | SON | C0 | +0.00 (+0.00 a +0.00) | 34% | +0.01 | sem sinal: média histórica |
| Vento (m/s) | M3 | DJF | C0 | +0.00 (+0.00 a +0.00) | 32% | +0.01 | sem sinal: média histórica |
| Vento (m/s) | M3 | JJA | R1 | -0.02 (-0.08 a +0.04) | 30% | -0.00 | sem sinal: média histórica |
| Vento (m/s) | M3 | MAM | R1 | -0.02 (-0.08 a +0.05) | 35% | -0.01 | sem sinal: média histórica |
| Vento (m/s) | M3 | SON | C0 | +0.00 (+0.00 a +0.00) | 37% | +0.00 | sem sinal: média histórica |
| Vento (m/s) | Q1 | DJF | ENS | -0.04 (-0.09 a +0.01) | 33% | -0.02 | sem sinal: média histórica |
| Vento (m/s) | Q1 | JJA | R1 | +0.03 (-0.02 a +0.08) | 37% | +0.01 | sem sinal: média histórica |
| Vento (m/s) | Q1 | MAM | C0 | +0.00 (+0.00 a +0.00) | 37% | +0.00 | sem sinal: média histórica |
| Vento (m/s) | Q1 | SON | C0 | +0.00 (+0.00 a +0.00) | 39% | +0.02 | sem sinal: média histórica |

## 3. Cascavel (pixel): método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Vento (m/s) | M2 | DJF | E2t | -0.14 (-0.26 a -0.06) | 30% | -0.09 | sem sinal: média histórica |
| Vento (m/s) | M2 | JJA | C1 | -0.02 (-0.05 a +0.02) | 34% | -0.00 | sem sinal: média histórica |
| Vento (m/s) | M2 | MAM | E2t | +0.03 (-0.14 a +0.20) | 40% | +0.05 | sem sinal: média histórica |
| Vento (m/s) | M2 | SON | R1t | +0.02 (-0.04 a +0.11) | 27% | +0.01 | sem sinal: média histórica |
| Vento (m/s) | M3 | DJF | E2t | -0.02 (-0.18 a +0.13) | 35% | -0.01 | sem sinal: média histórica |
| Vento (m/s) | M3 | JJA | C1 | +0.00 (-0.04 a +0.04) | 33% | -0.01 | sem sinal: média histórica |
| Vento (m/s) | M3 | MAM | R1t | -0.04 (-0.10 a +0.01) | 32% | -0.03 | sem sinal: média histórica |
| Vento (m/s) | M3 | SON | C1 | +0.00 (-0.03 a +0.04) | 32% | +0.01 | sem sinal: média histórica |
| Vento (m/s) | Q1 | DJF | ENSt | -0.03 (-0.11 a +0.02) | 42% | -0.03 | sem sinal: média histórica |
| Vento (m/s) | Q1 | JJA | C1 | -0.01 (-0.03 a +0.01) | 23% | +0.00 | sem sinal: média histórica |
| Vento (m/s) | Q1 | MAM | R1t | +0.00 (-0.05 a +0.06) | 39% | -0.00 | sem sinal: média histórica |
| Vento (m/s) | Q1 | SON | C1 | +0.00 (-0.02 a +0.03) | 39% | +0.03 | sem sinal: média histórica |

## 4. Média de cada método no Brasil (sem escolha; MSESS médio das 20 células, teste)

| Variável | Alvo | C0 | C1 | E1 | E1t | E2 | E2t | ENS | ENSt | P1 | P1t | R1 | R1t | R2 | R2t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vento (m/s) | Q1 | +0.00 | -0.01 | -0.05 | -0.07 | -0.02 | -0.03 | +0.03 | +0.01 | -0.02 | -0.04 | +0.03 | +0.01 | +0.03 | +0.01 |
| Vento (m/s) | M2 | +0.00 | -0.02 | -0.03 | -0.06 | -0.01 | -0.03 | +0.05 | +0.01 | -0.01 | -0.03 | +0.04 | +0.02 | +0.03 | -0.00 |
| Vento (m/s) | M3 | +0.00 | -0.02 | -0.02 | -0.05 | -0.01 | -0.04 | +0.03 | -0.00 | -0.03 | -0.06 | +0.02 | -0.01 | +0.00 | -0.03 |

## Parâmetros escolhidos no treino

- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 10000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 10000.0
