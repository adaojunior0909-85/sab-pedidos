# Resultados: previsão estendida de chuva e temperatura

Protocolo: `pesquisa/PROTOCOLO.md`. 989 pontos classe A. Treino 1982-2010; teste 2011 em diante. MSESS > 0 = melhor que a média histórica; acerto de tercil: 33% = acaso.

## 1. Quantas células têm previsão aprovada (5 regiões x 4 estações = 20 por linha)

| Variável | Alvo | Aprovadas | Métodos escolhidos nas aprovadas |
|---|---|---|---|
| Vento (m/s) | M2 (dias ~31-60) | 20 de 20 | P1 (11), R2 (7), ENS (2) |
| Vento (m/s) | M3 (dias ~61-90) | 20 de 20 | R2 (10), P1 (9), ENS (1) |
| Vento (m/s) | Q1 (dias ~16-31) | 20 de 20 | R2 (10), P1 (9), ENS (1) |

## 2. Paraná: método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Vento (m/s) | M2 | DJF | P1 | +0.34 (+0.24 a +0.45) | 56% | +0.28 | P1 |
| Vento (m/s) | M2 | JJA | P1 | +0.48 (+0.40 a +0.55) | 57% | +0.34 | P1 |
| Vento (m/s) | M2 | MAM | P1 | +0.35 (+0.24 a +0.45) | 55% | +0.27 | P1 |
| Vento (m/s) | M2 | SON | R2 | +0.39 (+0.26 a +0.51) | 57% | +0.27 | R2 |
| Vento (m/s) | M3 | DJF | P1 | +0.36 (+0.28 a +0.43) | 54% | +0.27 | P1 |
| Vento (m/s) | M3 | JJA | R2 | +0.32 (+0.14 a +0.45) | 53% | +0.26 | R2 |
| Vento (m/s) | M3 | MAM | P1 | +0.38 (+0.28 a +0.47) | 56% | +0.28 | P1 |
| Vento (m/s) | M3 | SON | P1 | +0.33 (+0.19 a +0.45) | 53% | +0.25 | P1 |
| Vento (m/s) | Q1 | DJF | P1 | +0.33 (+0.24 a +0.43) | 54% | +0.28 | P1 |
| Vento (m/s) | Q1 | JJA | P1 | +0.43 (+0.35 a +0.49) | 54% | +0.29 | P1 |
| Vento (m/s) | Q1 | MAM | R2 | +0.36 (+0.27 a +0.45) | 56% | +0.27 | R2 |
| Vento (m/s) | Q1 | SON | R2 | +0.37 (+0.26 a +0.47) | 56% | +0.28 | R2 |

## 3. Cascavel (pixel): método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Vento (m/s) | M2 | DJF | P1 | +0.67 (+0.55 a +0.81) | 85% | +0.73 | P1 |
| Vento (m/s) | M2 | JJA | P1 | +0.76 (+0.65 a +0.83) | 84% | +0.76 | P1 |
| Vento (m/s) | M2 | MAM | P1 | +0.55 (+0.35 a +0.73) | 59% | +0.42 | P1 |
| Vento (m/s) | M2 | SON | P1 | +0.72 (+0.55 a +0.82) | 88% | +0.71 | P1 |
| Vento (m/s) | M3 | DJF | P1 | +0.69 (+0.49 a +0.81) | 83% | +0.73 | P1 |
| Vento (m/s) | M3 | JJA | P1 | +0.66 (+0.53 a +0.74) | 80% | +0.74 | P1 |
| Vento (m/s) | M3 | MAM | P1 | +0.65 (+0.52 a +0.78) | 77% | +0.61 | P1 |
| Vento (m/s) | M3 | SON | P1 | +0.62 (+0.19 a +0.81) | 84% | +0.60 | P1 |
| Vento (m/s) | Q1 | DJF | P1 | +0.60 (+0.47 a +0.73) | 87% | +0.68 | P1 |
| Vento (m/s) | Q1 | JJA | P1 | +0.69 (+0.55 a +0.78) | 71% | +0.65 | P1 |
| Vento (m/s) | Q1 | MAM | P1 | +0.59 (+0.38 a +0.73) | 71% | +0.53 | P1 |
| Vento (m/s) | Q1 | SON | P1 | +0.69 (+0.53 a +0.79) | 87% | +0.75 | P1 |

## 4. Média de cada método no Brasil (sem escolha; MSESS médio das 20 células, teste)

| Variável | Alvo | C0 | C1 | E1 | E1t | E2 | E2t | ENS | ENSt | P1 | P1t | R1 | R1t | R2 | R2t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vento (m/s) | Q1 | +0.00 | -0.03 | -0.01 | -0.04 | -0.00 | -0.03 | +0.45 | +0.35 | +0.55 | +0.52 | +0.45 | +0.43 | +0.54 | +0.54 |
| Vento (m/s) | M2 | +0.00 | -0.03 | -0.00 | -0.03 | +0.00 | -0.03 | +0.45 | +0.35 | +0.55 | +0.52 | +0.46 | +0.44 | +0.54 | +0.53 |
| Vento (m/s) | M3 | +0.00 | -0.02 | -0.00 | -0.03 | +0.00 | -0.02 | +0.39 | +0.30 | +0.47 | +0.45 | +0.39 | +0.37 | +0.46 | +0.46 |

## Parâmetros escolhidos no treino

- R1 mm: lambda 10.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 10.0
- R2t mm: lambda 100.0
- R1 mm: lambda 10.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 10.0
- R2t mm: lambda 100.0
- R1 mm: lambda 10.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 10.0
- R2t mm: lambda 100.0
