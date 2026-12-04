# Conferência da umidade do solo antes do SAB_V2: porosidade e GLDAS por década (04/12/2026 01:18, Brasília)

Ficha 5 e emenda 1 do D13. Só leitura do Earth Engine. Pontos: os 2.000 do SMAP (`resultados_d9b/pontos.json`); SAB 0–5 cm entregue no dia 15 de cada mês de 1961–2025; GLDAS Noah 0–10 cm (2.0 até 1999, 2.1 de 2000 em diante).

## 1. Porosidade do ponto (250 m) × da grade do SAB (pixel de 0,1°, a da E5)

"Grade" = como a E5 aplicou (conta direto na grade de 0,1°); "média" = média dos pixels de 250 m do pixel.

| Lugar | Pontos | Ponto (mediana) | Grade (mediana) | Grade − ponto (mediana) | |Grade − ponto| > 0,05 | Média − ponto (mediana) |
|---|---|---|---|---|---|---|
| Brasil | 1968 | 0.446 | 0.445 | -0.001 | 0.0% | +0.000 |
| Norte | 894 | 0.451 | 0.451 | -0.001 | 0.0% | +0.000 |
| Nordeste | 343 | 0.439 | 0.438 | -0.001 | 0.0% | +0.001 |
| Centro-Oeste | 385 | 0.438 | 0.436 | -0.002 | 0.0% | +0.000 |
| Sudeste | 223 | 0.451 | 0.449 | -0.002 | 0.0% | +0.000 |
| Sul | 123 | 0.474 | 0.471 | +0.000 | 0.0% | +0.002 |

## 2. Por década: SAB (U0 e U0T) × GLDAS

| Década | Pontos-dia | Viés U0 | Viés U0T (ponto) | Viés U0T (grade) | r anom. U0 | r anom. U0T (grade) | Acima da porosidade: ponto | grade |
|---|---|---|---|---|---|---|---|---|
| 1960s | 216000 | -0.038 | -0.043 | -0.042 | 0.24 | 0.25 | 6.4% | 6.8% |
| 1970s | 240000 | -0.036 | -0.041 | -0.041 | 0.38 | 0.39 | 7.7% | 8.1% |
| 1980s | 240000 | -0.032 | -0.037 | -0.037 | 0.42 | 0.43 | 7.7% | 8.1% |
| 1990s | 240000 | -0.033 | -0.038 | -0.037 | 0.36 | 0.37 | 7.5% | 7.9% |
| 2000s | 240000 | -0.025 | -0.030 | -0.029 | 0.57 | 0.57 | 7.2% | 7.6% |
| 2010s | 240000 | -0.020 | -0.025 | -0.024 | 0.49 | 0.49 | 6.8% | 7.2% |
| 2020s | 168000 | -0.022 | -0.026 | -0.026 | 0.49 | 0.51 | 6.5% | 6.9% |

## 3. Degrau de 2015 (SAB − GLDAS, 2015–2019 menos 2010–2014; m³/m³)

- U0: +0.0035 (IC 95% +0.0026 a +0.0044; 1995 pontos)
- U0T_grade: +0.0037 (IC 95% +0.0028 a +0.0047; 1994 pontos)

## Como ler (fixado antes de rodar)

- Se a porosidade da grade e a do ponto diferem pouco (mediana |dif| ≤ 0,02), os dois testes do U0T mediram o mesmo teto e a discordância vem de outra coisa (período, calibração). Se diferem mais, o teto a usar no SAB_V2 é o que for físico no pixel entregue: a da grade, e o V4 precisa ser refeito com ela.
- O U0T não deve piorar a correlação das anomalias com o GLDAS em nenhuma década (queda > 0,02 = aviso).
- Degrau de 2015 com IC inteiro fora de zero = mudança de série nesse ano; o SAB_V2 precisa tratá-la antes do U0T.

Detalhe: `conferencia_porosidade_pontos.csv`, `conferencia_gldas_decadas.csv`, cache do GLDAS em `gldas_dia15/`.
