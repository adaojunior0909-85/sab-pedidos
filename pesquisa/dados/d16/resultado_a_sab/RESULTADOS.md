# Resultados: previsão estendida de chuva e temperatura

Protocolo: `pesquisa/PROTOCOLO.md`. 989 pontos classe A. Treino 1982-2010; teste 2011 em diante. MSESS > 0 = melhor que a média histórica; acerto de tercil: 33% = acaso.

## 1. Quantas células têm previsão aprovada (5 regiões x 4 estações = 20 por linha)

| Variável | Alvo | Aprovadas | Métodos escolhidos nas aprovadas |
|---|---|---|---|
| Vento (m/s) | M2 (dias ~31-60) | 20 de 20 | P1 (11), R2 (8), ENS (1) |
| Vento (m/s) | M3 (dias ~61-90) | 20 de 20 | R2 (11), P1 (9) |
| Vento (m/s) | Q1 (dias ~16-31) | 20 de 20 | R2 (12), P1 (7), ENS (1) |

## 2. Paraná: método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Vento (m/s) | M2 | DJF | P1 | +0.60 (+0.51 a +0.68) | 69% | +0.53 | P1 |
| Vento (m/s) | M2 | JJA | P1 | +0.68 (+0.62 a +0.72) | 68% | +0.53 | P1 |
| Vento (m/s) | M2 | MAM | P1 | +0.61 (+0.55 a +0.66) | 67% | +0.49 | P1 |
| Vento (m/s) | M2 | SON | P1 | +0.67 (+0.61 a +0.73) | 73% | +0.58 | P1 |
| Vento (m/s) | M3 | DJF | P1 | +0.59 (+0.53 a +0.65) | 67% | +0.50 | P1 |
| Vento (m/s) | M3 | JJA | R2 | +0.57 (+0.46 a +0.65) | 69% | +0.52 | R2 |
| Vento (m/s) | M3 | MAM | P1 | +0.64 (+0.59 a +0.69) | 67% | +0.49 | P1 |
| Vento (m/s) | M3 | SON | P1 | +0.63 (+0.56 a +0.70) | 70% | +0.54 | P1 |
| Vento (m/s) | Q1 | DJF | P1 | +0.56 (+0.47 a +0.65) | 66% | +0.49 | P1 |
| Vento (m/s) | Q1 | JJA | R2 | +0.64 (+0.57 a +0.69) | 68% | +0.50 | R2 |
| Vento (m/s) | Q1 | MAM | R2 | +0.58 (+0.52 a +0.65) | 68% | +0.47 | R2 |
| Vento (m/s) | Q1 | SON | R2 | +0.61 (+0.53 a +0.67) | 72% | +0.56 | R2 |

## 3. Cascavel (pixel): método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Vento (m/s) | M2 | DJF | P1 | +0.83 (+0.75 a +0.91) | 97% | +0.95 | P1 |
| Vento (m/s) | M2 | JJA | P1 | +0.86 (+0.81 a +0.90) | 99% | +0.97 | P1 |
| Vento (m/s) | M2 | MAM | P1 | +0.81 (+0.73 a +0.88) | 100% | +0.99 | P1 |
| Vento (m/s) | M2 | SON | P1 | +0.84 (+0.79 a +0.88) | 99% | +0.97 | P1 |
| Vento (m/s) | M3 | DJF | P1 | +0.85 (+0.80 a +0.90) | 98% | +0.96 | P1 |
| Vento (m/s) | M3 | JJA | P1 | +0.80 (+0.74 a +0.84) | 100% | +0.98 | P1 |
| Vento (m/s) | M3 | MAM | P1 | +0.84 (+0.77 a +0.90) | 98% | +0.97 | P1 |
| Vento (m/s) | M3 | SON | P1 | +0.81 (+0.67 a +0.89) | 98% | +0.95 | P1 |
| Vento (m/s) | Q1 | DJF | P1 | +0.77 (+0.68 a +0.85) | 93% | +0.89 | P1 |
| Vento (m/s) | Q1 | JJA | P1 | +0.81 (+0.74 a +0.85) | 97% | +0.95 | P1 |
| Vento (m/s) | Q1 | MAM | P1 | +0.80 (+0.74 a +0.87) | 98% | +0.97 | P1 |
| Vento (m/s) | Q1 | SON | P1 | +0.81 (+0.74 a +0.86) | 98% | +0.95 | P1 |

## 4. Média de cada método no Brasil (sem escolha; MSESS médio das 20 células, teste)

| Variável | Alvo | C0 | C1 | E1 | E1t | E2 | E2t | ENS | ENSt | P1 | P1t | R1 | R1t | R2 | R2t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vento (m/s) | Q1 | +0.00 | -0.15 | +0.01 | -0.16 | +0.02 | -0.15 | +0.50 | +0.08 | +0.58 | +0.14 | +0.50 | +0.19 | +0.59 | +0.16 |
| Vento (m/s) | M2 | +0.00 | -0.16 | +0.01 | -0.16 | +0.02 | -0.16 | +0.51 | +0.06 | +0.59 | +0.13 | +0.52 | +0.19 | +0.60 | +0.15 |
| Vento (m/s) | M3 | +0.00 | -0.16 | +0.02 | -0.17 | +0.02 | -0.16 | +0.45 | +0.03 | +0.53 | +0.08 | +0.46 | +0.08 | +0.52 | +0.09 |

## Parâmetros escolhidos no treino

- R1 mm: lambda 10.0
- R2 mm: lambda 100.0
- R1t mm: lambda 10.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 10.0
- R2 mm: lambda 100.0
- R1t mm: lambda 10.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 10.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 30.0
- R2t mm: lambda 1000.0
