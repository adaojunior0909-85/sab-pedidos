# V1.9 revista (SAB_SIM/V19R): conferência técnica (10/12/2026 17:22, Brasília)

Regras da emenda 12 do D35 (bandas não tratadas iguais à V18S a 0,001; a conta da tabela longe das divisas), com os limiares da técnica da V19S (≥ 99% dos pixels e ≥ 50 por grupo). Só leitura do SAB_SIM/V19R e da V18S, um dia ERA5 por mês (11 dias). Divisa = outra região a até 1° (o raio da transição suave do D26).

- **T1** (bandas não tratadas iguais à V18S, ≤ 0.001; 15 bandas): ok; maior diferença 0.00e+00 % (umidade relativa do ar).
- **T2** (umidade volumétrica do solo 0–5 cm: U0b só em Sudeste, Sul, fora do muito úmido, limitado a 0,02 e à porosidade; no resto igual à V18S a 0.001): FALHOU.
- **T3** (mesmo número de pixels com dado que a V18S): ok.

| Região | Grupo | Divisa | Pixels | Iguais à conta | % | Diferentes com a V1.8 fora de 0,02–porosidade | Mediana V1.8 (m³/m³) | Mediana V19R (m³/m³) | Mediana de V19R − V1.8 por pixel (m³/m³) |
|---|---|---|---|---|---|---|---|---|---|
| Centro-Oeste | não tratado | longe | 7535 | 7397 | 98.17% | 138 | 0.1906 | 0.1906 | +0.0000 |
| Centro-Oeste | não tratado | perto | 3157 | 3026 | 95.85% | 131 | 0.1989 | 0.1989 | +0.0000 |
| Nordeste | não tratado | longe | 7821 | 7808 | 99.83% | 13 | 0.1095 | 0.1095 | +0.0000 |
| Nordeste | não tratado | perto | 1947 | 1913 | 98.25% | 34 | 0.1493 | 0.1493 | +0.0000 |
| Norte | não tratado | longe | 20053 | 17575 | 87.64% | 2478 | 0.3231 | 0.3231 | +0.0000 |
| Norte | não tratado | perto | 3410 | 3193 | 93.64% | 217 | 0.2152 | 0.2152 | +0.0000 |
| Sudeste | não tratado | longe | 22 | 22 | 100.00% | 0 | 0.2691 | 0.2691 | +0.0000 |
| Sudeste | tratado | longe | 4301 | 4301 | 100.00% | 0 | 0.1953 | 0.2083 | +0.0121 |
| Sudeste | tratado | perto | 2156 | 2156 | 100.00% | 0 | 0.1662 | 0.1792 | +0.0121 |
| Sul | não tratado | longe | 55 | 55 | 100.00% | 0 | 0.3874 | 0.3874 | +0.0000 |
| Sul | não tratado | perto | 44 | 43 | 97.73% | 1 | 0.3949 | 0.3949 | +0.0000 |
| Sul | tratado | longe | 3201 | 3201 | 100.00% | 0 | 0.3396 | 0.3421 | -0.0058 |
| Sul | tratado | perto | 561 | 561 | 100.00% | 0 | 0.2982 | 0.2736 | -0.0058 |

**Aviso:** 3012 pixels diferentes da conta têm a V1.8 fora de 0,02–porosidade: o limite do U0b está sendo aplicado onde o U0b não entra (mesmo que o T2 passe pelos 99%).

Leitura: "não tratado" com pixels diferentes e a V18S fora de 0,02–porosidade indica o limite do `sim.py` aplicado fora do U0b. "Perto" das divisas é só leitura (o U0b é pintado por estado, sem a transição suave do D26).

**Resultado: NÃO PASSOU (parar e consertar a conta antes de qualquer gravação).**
