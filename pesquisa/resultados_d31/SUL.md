# D31: por que a V1.8 piora a precipitação no Sul (diagnóstico, só conferência)

Estações convencionais do INMET no Sul, 2026, só os dias com dado na estação e no SAB, meses com ≥ 28 dias. Cada célula: média por estação-mês (mm/mês) e, entre parênteses, a diferença da soma contra a estação.

Total: | Sul | 4 | 147 mm | 146 mm (-0.8%) | 160 mm (+8.8%) |

## A. Mês a mês

| Mês | Estações | Estação | Atual (V1.7) | V1.8 | Fator da V1.8 | Fator que acertaria (estação ÷ atual) |
|---|---|---|---|---|---|---|
| 01 | 4 | 86 mm | 90 mm (+4.3%) | 95 mm (+9.8%) | 1.053 | 0.959 |
| 03 | 2 | 163 mm | 95 mm (-41.4%) | 101 mm (-37.7%) | 1.062 | 1.706 |
| 04 | 2 | 126 mm | 133 mm (+5.7%) | 135 mm (+7.1%) | 1.013 | 0.946 |
| 05 | 2 | 121 mm | 161 mm (+33.4%) | 184 mm (+52.7%) | 1.145 | 0.750 |
| 06 | 2 | 96 mm | 86 mm (-10.8%) | 101 mm (+5.2%) | 1.179 | 1.121 |
| 07 | 2 | 162 mm | 173 mm (+6.8%) | 197 mm (+21.6%) | 1.139 | 0.936 |
| 08 | 2 | 73 mm | 138 mm (+88.9%) | 156 mm (+113.7%) | 1.131 | 0.530 |
| 09 | 2 | 317 mm | 240 mm (-24.4%) | 270 mm (-14.8%) | 1.128 | 1.323 |
| 10 | 2 | 242 mm | 255 mm (+5.2%) | 268 mm (+10.5%) | 1.050 | 0.951 |

## B. Por estado e faixa

| Lugar | Estações | Estação | Atual (V1.7) | V1.8 |
|---|---|---|---|---|
| PR | 1 | 160 mm | 157 mm (-2.1%) | 172 mm (+7.3%) |
| RS norte | 2 | 142 mm | 146 mm (+2.8%) | 160 mm (+13.0%) |
| RS sul (Campanha e sul) | 1 | 88 mm | 54 mm (-38.4%) | 57 mm (-35.1%) |

## C. Mês seco × úmido (terços da precipitação da estação no Sul)

| Classe | Estações | Estação | Atual (V1.7) | V1.8 |
|---|---|---|---|---|
| seco (terço de baixo) | 4 | 70 mm | 83 mm (+19.2%) | 91 mm (+29.6%) |
| médio | 2 | 124 mm | 141 mm (+13.4%) | 157 mm (+27.1%) |
| úmido (terço de cima) | 2 | 245 mm | 214 mm (-12.7%) | 232 mm (-5.1%) |

## D. Robustez e qualidade

- Soma do Sul: atual -0.8%, V1.8 +8.8%.
- Mediana por estação: atual -6.3%, V1.8 +0.7% (4 estações).
- Tirando uma estação por vez, o viés da V1.8 fica entre +4.3% e +10.2%.
- Estações em que a V1.8 piora: 2 de 4.

As 8 estações que mais pesam no excesso da V1.8 (soma de 2026):

| Estação | Lugar | Lat, lon | Meses | Estação | Atual (V1.7) | V1.8 |
|---|---|---|---|---|---|---|
| 83936 | RS norte | -29.72, -53.72 | 9 | 1337 mm | 1386 mm (+4%) | 1527 mm (+14%) |
| 83767 | PR | -23.41, -51.93 | 9 | 1438 mm | 1409 mm (-2%) | 1544 mm (+7%) |
| 83942 | RS norte | -29.20, -51.19 | 1 | 81 mm | 73 mm (-11%) | 77 mm (-6%) |
| 83967 | RS sul (Campanha e sul) | -30.05, -51.17 | 1 | 88 mm | 54 mm (-38%) | 57 mm (-35%) |

- Meses com a estação em ~0 mm e o SAB ≥ 50 mm (dado faltando como zero?): 0 de 20.
- Meses com a estação acima de 3 × o SAB: 0 de 20.
- Sem esses meses: atual -0.8%, V1.8 +8.8%.

## E. A razão estação ÷ ERA5-Land no Sul muda de um ano para o outro? (1961–2026)

Razão da soma do Sul (estação ÷ ERA5-Land bruto) por mês do ano: mediana e faixa de 10–90% entre os anos, e 2026.

| Mês | Anos | Mediana | 10–90% | 2026 | 2026 fora da faixa? |
|---|---|---|---|---|---|
| 01 | 65 | 0.93 | 0.78–1.11 | 0.86 | não |
| 02 | 65 | 0.96 | 0.82–1.12 | — | — |
| 03 | 65 | 0.99 | 0.81–1.18 | 1.84 | sim |
| 04 | 65 | 1.02 | 0.83–1.22 | 0.98 | não |
| 05 | 65 | 1.05 | 0.86–1.35 | 0.86 | não |
| 06 | 65 | 1.06 | 0.86–1.28 | 1.14 | não |
| 07 | 65 | 1.08 | 0.89–1.41 | 0.94 | não |
| 08 | 65 | 0.98 | 0.68–1.27 | 0.47 | sim |
| 09 | 65 | 0.98 | 0.76–1.25 | 1.32 | sim |
| 10 | 65 | 0.96 | 0.82–1.21 | 0.95 | não |
| 11 | 65 | 0.90 | 0.71–1.10 | — | — |
| 12 | 65 | 0.93 | 0.78–1.11 | — | — |

Por fase do ENSO (RONI do mês), todos os meses de 1981 em diante:

| Fase | Meses | Mediana da razão | 10–90% |
|---|---|---|---|
| El Niño forte | 30 | 0.99 | 0.85–1.15 |
| El Niño | 112 | 0.98 | 0.82–1.20 |
| neutro | 202 | 1.03 | 0.83–1.22 |
| La Niña | 188 | 0.98 | 0.79–1.23 |
| 2026 (fases: El Niño, El Niño forte, La Niña, neutro, sem RONI) | 9 | 0.95 | 0.78–1.42 |

## F. Outras bases nas mesmas estações do Sul, 2026 (mesma amostra de cada par)

| Base | Estações | Estação | Base | SAB atual (V1.7) | SAB V1.8 |
|---|---|---|---|---|---|
| era5 | 4 | 147 mm | 146 mm (-0.6%) | 146 mm (-0.8%) | 160 mm (+8.8%) |
| chirps | 4 | 137 mm | 126 mm (-8.1%) | 134 mm (-2.0%) | 148 mm (+8.5%) |
| persiann | 4 | 120 mm | 117 mm (-2.8%) | 118 mm (-1.4%) | 130 mm (+8.1%) |
| imerg | — | sem meses completos em 2026 | | | |

## Como ler

- A: se o "fator que acertaria" ficar perto de 1 nos meses em que o fator da V1.8 é > 1, a V1.8 corrige um erro que em 2026 não existiu no Sul.
- B e D: se a piora vier de um estado, de poucas estações ou de meses suspeitos, a causa é local ou de dado.
- E: se a razão varia muito entre os anos (faixa larga) ou muda com o ENSO, um fator fixo por mês não acerta um ano qualquer; se 2026 cai fora da faixa, o ano é atípico.
- F: se as outras bases também ficam acima da estação, a estação pode estar subestimando (e o contrário).

