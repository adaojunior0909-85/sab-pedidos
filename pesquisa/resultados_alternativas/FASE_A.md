# D35, emenda 3, fase A: modelos alternativos nos estratos que pioram (só nos pontos de estação)

Gerado por `pesquisa/cascata/alternativas.py` com a regra fixada antes na emenda 3 de `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`. Nada foi exportado no Earth Engine; a cascata, o SAB_SIM e o SAB_V1 não mudaram. É proposta para a fase B (depois da E5, com novo "pode" do responsável).

## Decisão

Nenhum modelo alternativo cumpre a regra da emenda 3 em nenhum estrato que decide. Os estratos ficam com o que o passo 3 decidir (fator encolhido ou sem correção).

Dados: E0 nos pontos, 2026 até 23/11/2026; defasagem das automáticas 0 e da ANA 0 dia(s), as da E0.

## Como ler

- Cada célula: mediana do |viés| por estação (%) e, entre parênteses, o |viés| do conjunto (%), fora da amostra (bloco de 5° previsto sem as próprias estações).
- SEL: escolha aninhada por estrato (região: SEL_R; clima: SEL_K). As diferenças são em pontos, com IC 95% (negativo = melhora). Melhora conta pela mediana por estação; veto pelo conjunto (emenda 2).
- CASC: etapa da cascata, só referência, dentro da amostra no INMET.

## precipitação · conv

Mediana do |viés| por estação (%) fora da amostra; entre parênteses, o |viés| do conjunto.

| Estrato | n | FR | F0 | FK | FRK | FS | QM | LOCI | RK | SEL | CASC | Escolhido | SEL − FR, mediana (IC 95%) | SEL − FR, conjunto (IC 95%) | SEL − F0, conjunto (IC 95%) | Proposta | Por quê |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Brasil | 60 | 18,5 (0,6) | 21,4 (11,6) | 22,3 (0,1) | 18,5 (0,6) | 18,5 (0,5) | 28,3 (3,9) | 28,5 (1,1) | 19,2 (0,6) | 19,5 (3,1) | 21,2 (6,9) | — | 1,0 (-6,5 a 4,6) | 2,5 (-6,1 a 5,9) | -8,5 (-12,4 a -0,4) | — | Brasil: só informação. |
| Centro-Oeste | 11 | 16,8 (3,6) | 34,9 (27,0) | 27,0 (16,3) | 16,8 (3,6) | 18,1 (3,2) | 27,6 (18,9) | 29,0 (19,2) | 20,7 (6,1) | 16,1 (4,5) | 27,6 (17,1) | FR | -0,7 (-6,3 a 0,0) | 0,9 (-2,5 a 2,2) | -22,4 (-30,1 a 7,1) | não | a escolha aninhada ficou com o FR. |
| Nordeste | 17 | 20,1 (0,2) | 21,1 (10,9) | 27,7 (4,8) | 20,1 (0,2) | 19,9 (0,2) | 36,1 (6,3) | 28,0 (1,0) | 24,7 (6,7) | 21,3 (8,9) | 15,1 (1,5) | FS | 1,2 (-10,9 a 9,3) | 8,6 (-8,3 a 10,2) | -2,1 (-5,5 a 0,0) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FS contra o FR ≥ 0,05. |
| Norte | 12 | 22,2 (2,8) | 19,9 (6,0) | 8,8 (0,4) | 22,2 (2,8) | 21,6 (2,8) | 29,7 (11,5) | 28,8 (3,7) | 14,8 (6,7) | 17,8 (8,1) | 19,9 (6,0) | FK | -4,4 (-20,2 a 7,6) | 5,2 (-17,1 a 13,2) | 2,1 (-10,7 a 12,2) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FK contra o FR ≥ 0,05. |
| Sudeste | 16 | 21,3 (1,0) | 20,6 (8,0) | 18,4 (4,4) | 21,3 (1,0) | 22,1 (0,8) | 26,1 (6,9) | 28,3 (2,1) | 14,0 (0,0) | 19,6 (2,5) | 20,6 (8,0) | RK | -1,7 (-7,0 a 4,6) | 1,5 (-6,8 a 6,8) | -5,4 (-8,8 a 12,2) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| Sul | 4 | 7,4 (1,1) | 7,1 (0,8) | 15,5 (13,7) | 7,4 (1,1) | 7,0 (1,5) | 33,6 (29,5) | 26,7 (23,0) | 23,3 (29,7) | 7,4 (1,1) | 10,6 (8,7) | FR | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| muito úmido | 3 | 67,3 (64,1) | 45,8 (49,5) | 14,8 (0,3) | 67,3 (64,1) | 69,0 (65,5) | 86,6 (116,5) | 72,5 (85,3) | 32,9 (41,4) | 67,3 (64,1) | 45,8 (49,5) | FR | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| semiárido | 8 | 34,0 (20,3) | 42,6 (29,3) | 30,3 (5,1) | 34,0 (20,3) | 35,1 (21,4) | 38,0 (18,6) | 35,9 (23,6) | 29,1 (4,7) | 34,0 (20,3) | 39,3 (22,5) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | -8,9 (-11,8 a -5,6) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| subúmido seco | 7 | 27,6 (19,6) | 25,4 (4,3) | 33,6 (5,6) | 27,6 (19,6) | 30,7 (17,1) | 20,8 (30,3) | 19,6 (22,6) | 24,7 (12,4) | 27,6 (19,6) | 23,4 (12,5) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | 15,2 (-10,3 a 24,6) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| subúmido úmido | 26 | 16,5 (0,3) | 17,7 (16,1) | 23,4 (1,2) | 16,5 (0,3) | 17,0 (0,6) | 23,5 (7,4) | 21,8 (10,1) | 15,8 (2,1) | 20,5 (12,1) | 18,6 (9,9) | RK | 4,0 (-3,3 a 18,6) | 11,8 (-4,2 a 17,2) | -4,1 (-7,1 a -1,7) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| úmido | 16 | 10,3 (4,3) | 14,2 (11,4) | 12,9 (0,2) | 10,3 (4,3) | 9,7 (3,7) | 33,6 (7,0) | 29,4 (2,0) | 17,3 (1,2) | 15,1 (1,3) | 14,2 (9,4) | FS | 4,8 (-1,6 a 10,1) | -3,0 (-5,6 a 5,3) | -10,1 (-10,9 a 14,2) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FS contra o FR ≥ 0,05. ANA: 0,1 (-0,3 a 0,7). |

## radiação solar · conv

Mediana do |viés| por estação (%) fora da amostra; entre parênteses, o |viés| do conjunto.

| Estrato | n | FR | F0 | FK | FRK | FS | QM | RK | SEL | CASC | Escolhido | SEL − FR, mediana (IC 95%) | SEL − FR, conjunto (IC 95%) | SEL − F0, conjunto (IC 95%) | Proposta | Por quê |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Brasil | 49 | 4,3 (1,2) | 3,2 (1,2) | 3,3 (0,6) | 4,3 (1,1) | 4,5 (1,2) | 3,6 (0,1) | 3,5 (0,5) | 4,3 (1,2) | 3,4 (0,0) | — | 0,0 (0,0 a 0,1) | -0,0 (-0,0 a 0,0) | 0,0 (-2,3 a 2,5) | — | Brasil: só informação. |
| Centro-Oeste | 5 | 2,5 (1,1) | 2,7 (0,5) | 2,5 (1,5) | 2,5 (1,1) | 2,4 (1,1) | 1,8 (1,6) | 5,5 (5,1) | 2,5 (1,1) | 2,7 (0,5) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | 0,6 (-2,2 a 2,2) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| Nordeste | 22 | 4,4 (1,8) | 3,3 (0,3) | 4,7 (1,3) | 4,4 (1,6) | 4,4 (1,9) | 4,1 (0,2) | 3,8 (1,0) | 4,5 (1,8) | 3,2 (0,2) | F0 | 0,1 (-0,1 a 0,1) | -0,0 (-0,0 a 0,0) | 1,5 (-1,8 a 2,8) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |
| Norte | 9 | 5,0 (1,4) | 2,5 (5,0) | 1,9 (3,6) | 5,0 (1,4) | 5,1 (1,4) | 2,1 (4,1) | 2,2 (2,0) | 5,0 (1,4) | 4,0 (1,2) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | -3,6 (-6,2 a 3,7) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| Sudeste | 10 | 3,7 (0,0) | 3,0 (0,5) | 4,2 (1,8) | 3,7 (0,0) | 4,0 (0,0) | 4,0 (1,7) | 2,9 (0,8) | 3,7 (0,0) | 3,0 (0,5) | RK | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | -0,5 (-0,7 a 0,8) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| Sul | 3 | 7,5 (0,3) | 4,2 (0,9) | 3,3 (3,5) | 7,5 (0,3) | 7,5 (0,3) | 4,8 (1,3) | 6,0 (0,6) | 7,5 (0,3) | 4,2 (0,9) | FR | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| semiárido | 12 | 3,9 (3,8) | 2,7 (1,2) | 4,0 (2,5) | 3,9 (3,5) | 4,0 (3,9) | 3,4 (1,3) | 2,9 (3,2) | 3,9 (3,8) | 2,7 (1,2) | F0 | 0,0 (-0,2 a 0,1) | -0,0 (-0,1 a 0,0) | 2,6 (0,1 a 3,3) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |
| subúmido seco | 4 | 3,2 (1,9) | 1,6 (2,7) | 3,2 (0,4) | 3,2 (1,9) | 3,3 (1,8) | 2,9 (1,7) | 1,0 (0,1) | 3,2 (1,9) | 1,6 (2,7) | FR | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| subúmido úmido | 19 | 4,9 (1,8) | 4,1 (1,7) | 3,1 (0,1) | 4,9 (1,8) | 4,9 (1,8) | 3,1 (0,4) | 4,8 (0,3) | 3,1 (0,5) | 4,0 (0,5) | FK | -1,7 (-3,3 a 0,8) | -1,3 (-3,5 a 1,9) | -1,1 (-1,5 a 1,3) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FK contra o FR ≥ 0,05. |
| úmido | 14 | 4,6 (1,2) | 3,0 (2,2) | 3,3 (0,1) | 4,6 (1,2) | 4,7 (1,2) | 4,6 (0,4) | 3,4 (1,5) | 4,1 (2,2) | 3,9 (0,9) | F0 | -0,5 (-2,6 a 1,2) | 1,0 (-1,6 a 2,3) | -0,0 (-0,7 a 0,6) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |

## velocidade do vento a 2 m · conv

Mediana do |viés| por estação (%) fora da amostra; entre parênteses, o |viés| do conjunto.

| Estrato | n | FR | F0 | FK | FRK | FS | QM | RK | SEL | Escolhido | SEL − FR, mediana (IC 95%) | SEL − FR, conjunto (IC 95%) | SEL − F0, conjunto (IC 95%) | Proposta | Por quê |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Brasil | 61 | 39,1 (1,7) | 45,7 (21,0) | 34,0 (5,2) | 39,1 (1,2) | 39,0 (1,7) | 43,3 (6,7) | 36,6 (7,6) | 45,4 (3,1) | — | 6,4 (-4,1 a 12,4) | 1,4 (-3,2 a 4,2) | -17,9 (-23,8 a 0,8) | — | Brasil: só informação. |
| Centro-Oeste | 8 | 62,7 (48,1) | 87,4 (38,0) | 61,0 (18,7) | 62,7 (48,1) | 62,8 (48,3) | 44,9 (3,8) | 81,1 (22,2) | 62,7 (48,1) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | 10,1 (-106,9 a 63,7) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| Nordeste | 20 | 34,0 (12,9) | 33,5 (22,6) | 26,8 (6,0) | 34,0 (11,8) | 33,7 (12,6) | 47,2 (22,8) | 22,2 (11,2) | 31,8 (11,4) | RK | -2,2 (-14,2 a 12,0) | -1,4 (-6,4 a 4,2) | -11,1 (-18,1 a -1,9) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| Norte | 17 | 51,5 (0,0) | 69,6 (28,3) | 45,8 (18,7) | 51,5 (0,0) | 54,8 (0,4) | 48,3 (0,9) | 54,3 (0,1) | 55,2 (8,3) | FK | 3,8 (-7,6 a 28,3) | 8,2 (-8,8 a 22,7) | -20,0 (-29,4 a 17,9) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FK contra o FR ≥ 0,05. |
| Sudeste | 13 | 35,0 (4,5) | 40,9 (7,0) | 32,4 (13,9) | 35,0 (4,5) | 35,0 (4,4) | 42,4 (17,1) | 43,7 (16,3) | 40,9 (7,1) | FK | 5,9 (-8,1 a 22,6) | 2,6 (-5,8 a 7,1) | 0,1 (-4,0 a 5,7) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FK contra o FR ≥ 0,05. |
| Sul | 3 | 6,5 (3,5) | 7,9 (8,5) | 4,1 (5,3) | 6,5 (3,5) | 6,5 (3,5) | 25,2 (29,5) | 37,3 (39,0) | 6,5 (3,5) | FR | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| muito úmido | 2 | 66,3 (66,5) | 110,6 (111,1) | 32,4 (5,6) | 66,3 (66,5) | 70,0 (70,2) | 56,6 (56,4) | 85,9 (85,6) | 66,3 (66,5) | FR | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| semiárido | 13 | 45,4 (22,2) | 34,6 (28,7) | 49,9 (19,2) | 47,1 (20,4) | 44,7 (22,1) | 55,9 (30,8) | 23,0 (13,7) | 47,1 (17,6) | RK | 1,7 (-13,5 a 27,3) | -4,6 (-18,2 a 7,1) | -11,1 (-22,9 a 1,7) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| subúmido seco | 7 | 65,5 (60,6) | 78,7 (70,1) | 24,7 (0,9) | 65,5 (60,6) | 66,3 (60,6) | 42,4 (32,2) | 36,9 (19,3) | 65,5 (60,6) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | -9,5 (-24,9 a 7,0) | não | menos de 10 estações; a escolha aninhada ficou com o FR. |
| subúmido úmido | 23 | 32,3 (14,5) | 32,4 (18,4) | 30,6 (0,4) | 32,3 (14,5) | 32,4 (14,8) | 34,8 (2,3) | 29,8 (0,3) | 40,6 (16,4) | RK | 8,4 (-18,0 a 27,1) | 1,9 (-26,4 a 31,7) | -2,0 (-12,2 a 6,3) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| úmido | 16 | 36,1 (18,5) | 43,1 (4,0) | 47,9 (0,4) | 36,1 (18,5) | 36,6 (18,4) | 49,1 (25,1) | 50,8 (24,9) | 50,4 (14,0) | FR | 14,3 (-6,8 a 31,4) | -4,4 (-8,0 a 9,2) | 10,1 (-15,8 a 14,6) | não | a escolha aninhada ficou com o FR. |

## precipitação · auto

Mediana do |viés| por estação (%) fora da amostra; entre parênteses, o |viés| do conjunto.

| Estrato | n | FR | F0 | FK | FRK | FS | QM | LOCI | RK | SEL | CASC | Escolhido | SEL − FR, mediana (IC 95%) | SEL − FR, conjunto (IC 95%) | SEL − F0, conjunto (IC 95%) | Proposta | Por quê |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Brasil | 452 | 16,4 (0,1) | 19,0 (6,2) | 17,6 (0,6) | 15,9 (0,4) | 16,0 (0,3) | 20,0 (1,0) | 19,6 (0,9) | 17,0 (2,3) | 17,8 (0,9) | 18,7 (0,7) | — | 1,3 (-0,2 a 2,9) | 0,9 (-1,3 a 1,8) | -5,2 (-7,6 a -0,6) | — | Brasil: só informação. |
| Centro-Oeste | 94 | 22,3 (0,1) | 29,2 (19,1) | 23,8 (8,9) | 23,4 (1,8) | 21,7 (0,6) | 29,0 (1,4) | 28,4 (0,8) | 18,3 (0,0) | 18,3 (0,0) | 22,0 (4,2) | RK | -4,1 (-7,5 a -0,8) | -0,0 (-2,9 a 2,6) | -19,0 (-20,5 a -7,8) | não | p de Holm do RK contra o FR ≥ 0,05. |
| Nordeste | 70 | 26,7 (2,0) | 24,0 (11,0) | 25,8 (2,1) | 32,5 (5,8) | 26,3 (2,1) | 31,2 (2,6) | 32,7 (0,6) | 33,9 (14,0) | 33,9 (2,6) | 24,7 (1,0) | F0 | 7,2 (-2,3 a 19,4) | 0,7 (-4,1 a 7,5) | -8,3 (-14,3 a 8,1) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |
| Norte | 46 | 20,3 (1,4) | 19,3 (4,6) | 19,1 (2,9) | 23,7 (2,7) | 20,4 (1,5) | 28,1 (0,0) | 27,6 (1,7) | 29,0 (0,1) | 20,4 (3,8) | 19,3 (4,6) | FK | 0,1 (-3,9 a 4,0) | 2,4 (-3,9 a 3,4) | -0,8 (-2,1 a 2,0) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FK contra o FR ≥ 0,05. |
| Sudeste | 131 | 16,2 (0,2) | 18,0 (6,0) | 14,5 (3,9) | 14,7 (0,9) | 14,7 (0,5) | 18,9 (1,2) | 18,4 (0,9) | 13,7 (3,4) | 16,6 (0,9) | 18,0 (6,0) | RK | 0,5 (-2,5 a 3,1) | 0,7 (-1,7 a 2,2) | -5,1 (-7,6 a 2,3) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| Sul | 111 | 8,8 (0,1) | 7,7 (3,7) | 7,5 (4,1) | 9,3 (1,5) | 8,9 (0,0) | 10,0 (0,4) | 9,3 (0,5) | 13,0 (10,0) | 8,0 (4,1) | 16,2 (12,7) | FK | -0,8 (-2,1 a 1,8) | 4,0 (-2,8 a 4,6) | 0,3 (-0,1 a 1,0) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do FK contra o FR ≥ 0,05. ANA: -1,2 (-2,8 a 1,4). |
| muito úmido | 14 | 19,6 (3,5) | 14,1 (5,7) | 20,1 (0,4) | 19,6 (3,5) | 16,0 (3,0) | 27,5 (3,8) | 25,9 (0,6) | 27,9 (15,6) | 19,6 (5,1) | 14,1 (4,8) | F0 | 0,0 (-3,5 a 5,1) | 1,6 (-3,1 a 3,0) | -0,7 (-2,7 a 3,2) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |
| semiárido | 35 | 29,7 (5,2) | 34,0 (17,4) | 39,9 (10,0) | 47,2 (11,5) | 31,3 (5,7) | 37,9 (8,6) | 41,3 (11,3) | 50,5 (34,8) | 51,6 (19,8) | 33,6 (7,3) | FR | 21,9 (1,2 a 46,3) | 14,7 (-15,1 a 37,7) | 2,4 (-24,9 a 41,5) | não | a escolha aninhada ficou com o FR. |
| subúmido seco | 24 | 21,7 (7,4) | 23,8 (2,7) | 22,2 (3,9) | 20,5 (5,0) | 20,7 (7,2) | 22,2 (2,6) | 19,4 (0,1) | 26,1 (14,8) | 24,1 (3,1) | 22,4 (2,1) | LOCI | 2,4 (-6,4 a 11,0) | -4,4 (-6,5 a 6,4) | 0,4 (-7,7 a 8,7) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do LOCI contra o FR ≥ 0,05. |
| subúmido úmido | 202 | 18,5 (3,1) | 21,9 (13,6) | 19,1 (0,3) | 18,9 (0,6) | 18,4 (2,7) | 23,2 (3,3) | 22,4 (5,2) | 16,4 (3,8) | 16,4 (3,8) | 20,1 (7,6) | RK | -2,1 (-4,7 a 0,3) | 0,6 (-1,1 a 2,2) | -9,8 (-11,7 a -8,0) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| úmido | 177 | 10,3 (3,4) | 10,6 (1,1) | 11,1 (0,2) | 11,2 (0,7) | 10,6 (3,4) | 11,8 (5,1) | 12,3 (3,5) | 14,1 (2,8) | 10,4 (3,1) | 16,2 (6,5) | FR | 0,0 (0,0 a 1,3) | -0,2 (-0,4 a 0,2) | 2,0 (-1,5 a 3,1) | não | a escolha aninhada ficou com o FR. |

## precipitação · ana (treino INMET)

Mediana do |viés| por estação (%) fora da amostra; entre parênteses, o |viés| do conjunto.

| Estrato | n | FR | F0 | FK | FRK | FS | QM | LOCI | RK | SEL | Escolhido | SEL − FR, mediana (IC 95%) | SEL − FR, conjunto (IC 95%) | SEL − F0, conjunto (IC 95%) | Proposta | Por quê |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Brasil | 45 | 18,4 (7,1) | 17,1 (3,8) | 17,2 (3,1) | 19,3 (8,3) | 18,2 (7,2) | 18,4 (5,5) | 19,3 (6,1) | 22,0 (14,8) | 17,1 (3,8) | — | -1,3 (-2,9 a 1,3) | -3,3 (-3,4 a 3,8) | 0,0 (0,0 a 0,0) | — | Brasil: só informação. |
| Sul | 45 | 18,4 (7,1) | 17,1 (3,8) | 17,2 (3,1) | 19,3 (8,3) | 18,2 (7,2) | 18,4 (5,5) | 19,3 (6,1) | 22,0 (14,8) | 17,1 (3,8) | F0 | -1,3 (-2,9 a 1,3) | -3,3 (-3,4 a 3,8) | 0,0 (0,0 a 0,0) | não | mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |
| muito úmido | 2 | 52,0 (52,1) | 50,3 (50,3) | 48,9 (48,9) | 52,0 (52,1) | 51,8 (51,9) | 53,3 (53,3) | 53,3 (53,4) | 56,6 (56,7) | 50,3 (50,3) | F0 | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do F0 contra o FR ≥ 0,05. |
| subúmido úmido | 2 | 22,5 (3,7) | 23,3 (7,5) | 27,1 (24,8) | 22,5 (3,7) | 22,4 (3,5) | 24,0 (4,7) | 23,9 (4,3) | 23,1 (22,8) | 23,1 (22,8) | RK | — (— a —) | — (— a —) | — (— a —) | não | menos de 10 estações; mediana do |viés| por estação não melhora com IC inteiro abaixo de zero; p de Holm do RK contra o FR ≥ 0,05. |
| úmido | 41 | 18,1 (0,4) | 15,6 (3,2) | 15,6 (3,1) | 19,0 (1,7) | 18,2 (0,5) | 17,1 (1,8) | 18,1 (1,0) | 21,9 (7,6) | 18,1 (0,4) | FR | 0,0 (0,0 a 0,0) | 0,0 (0,0 a 0,0) | -2,8 (-4,0 a 3,4) | não | a escolha aninhada ficou com o FR. |

## Precipitação: frequência e dias fortes (só relatado, não decide)

Erro na frequência de dias ≥ 1 mm (pontos percentuais; SAB corrigido − estação) e viés nos dias em que a estação teve ≥ 30 mm (%), fora da amostra. Fatores multiplicativos quase não mudam a frequência; o QM e o LOCI mexem nela.

- **conv · Brasil:** FR 14,1 pp e -60,3%; F0 12,6 pp e -64,8%; FK 14,2 pp e -59,9%; FRK 14,1 pp e -60,3%; FS 14,4 pp e -60,6%; QM 0,3 pp e -50,1%; LOCI 0,5 pp e -53,5%; RK 13,9 pp e -59,0%
- **conv · Centro-Oeste:** FR 16,3 pp e -68,9%; F0 12,8 pp e -78,1%; FK 13,8 pp e -75,0%; FRK 16,3 pp e -68,9%; FS 16,4 pp e -69,2%; QM 1,0 pp e -71,2%; LOCI 1,3 pp e -72,3%; RK 15,3 pp e -71,3%
- **conv · Nordeste:** FR 14,7 pp e -59,8%; F0 13,0 pp e -63,9%; FK 15,3 pp e -57,2%; FRK 14,7 pp e -59,8%; FS 14,7 pp e -59,6%; QM -0,2 pp e -46,2%; LOCI -0,1 pp e -50,2%; RK 13,2 pp e -61,0%
- **conv · Norte:** FR 18,0 pp e -66,2%; F0 18,1 pp e -67,2%; FK 18,9 pp e -65,4%; FRK 18,0 pp e -66,2%; FS 18,4 pp e -66,3%; QM 2,0 pp e -52,8%; LOCI 2,6 pp e -57,1%; RK 19,6 pp e -62,0%
- **conv · Sudeste:** FR 11,7 pp e -57,5%; F0 10,7 pp e -61,8%; FK 12,3 pp e -56,1%; FRK 11,7 pp e -57,5%; FS 12,3 pp e -58,4%; QM 0,1 pp e -47,4%; LOCI 0,2 pp e -51,1%; RK 11,6 pp e -57,8%
- **conv · Sul:** FR 8,0 pp e —%; F0 7,8 pp e —%; FK 9,3 pp e —%; FRK 8,0 pp e —%; FS 8,0 pp e —%; QM -2,0 pp e —%; LOCI -2,0 pp e —%; RK 10,6 pp e —%
- **auto · Brasil:** FR 13,2 pp e -63,0%; F0 12,3 pp e -64,7%; FK 13,3 pp e -62,5%; FRK 13,3 pp e -63,1%; FS 13,5 pp e -63,3%; QM -0,1 pp e -55,9%; LOCI 0,0 pp e -57,8%; RK 12,9 pp e -64,6%
- **auto · Centro-Oeste:** FR 11,2 pp e -73,6%; F0 9,1 pp e -78,6%; FK 10,3 pp e -75,8%; FRK 11,4 pp e -73,1%; FS 11,5 pp e -73,8%; QM -0,1 pp e -69,2%; LOCI 0,1 pp e -70,7%; RK 11,1 pp e -73,6%
- **auto · Nordeste:** FR 16,1 pp e -70,1%; F0 14,1 pp e -73,9%; FK 16,4 pp e -71,1%; FRK 16,9 pp e -70,5%; FS 16,3 pp e -70,1%; QM 0,3 pp e -62,5%; LOCI 0,4 pp e -63,7%; RK 17,4 pp e -67,4%
- **auto · Norte:** FR 18,3 pp e -68,5%; F0 18,0 pp e -69,3%; FK 18,1 pp e -68,7%; FRK 18,2 pp e -68,9%; FS 19,4 pp e -69,4%; QM -0,5 pp e -61,6%; LOCI -0,3 pp e -63,5%; RK 18,4 pp e -68,6%
- **auto · Sudeste:** FR 12,5 pp e -60,9%; F0 11,8 pp e -63,4%; FK 13,0 pp e -59,4%; FRK 12,6 pp e -60,6%; FS 13,0 pp e -61,4%; QM -0,1 pp e -53,3%; LOCI 0,0 pp e -55,5%; RK 12,1 pp e -62,7%
- **auto · Sul:** FR 12,0 pp e -53,2%; F0 12,4 pp e -51,4%; FK 12,4 pp e -51,3%; FRK 11,8 pp e -53,9%; FS 11,9 pp e -53,1%; QM -0,2 pp e -45,2%; LOCI 0,0 pp e -47,0%; RK 10,3 pp e -58,0%
- **ana (treino INMET) · Brasil:** FR 13,6 pp e -50,3%; F0 14,0 pp e -48,5%; FK 14,1 pp e -48,2%; FRK 13,5 pp e -50,9%; FS 13,6 pp e -50,3%; QM 2,2 pp e -42,1%; LOCI 2,5 pp e -43,3%; RK 12,5 pp e -53,9%
- **ana (treino INMET) · Sul:** FR 13,6 pp e -50,3%; F0 14,0 pp e -48,5%; FK 14,1 pp e -48,2%; FRK 13,5 pp e -50,9%; FS 13,6 pp e -50,3%; QM 2,2 pp e -42,1%; LOCI 2,5 pp e -43,3%; RK 12,5 pp e -53,9%
