# D38 §3: controle de qualidade iterativo das estações (07/12/2026 03:25, Brasília)

Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §3 (fixadas antes de rodar). Dados: `pesquisa/resultados_sab_v2/E7_Q_estacoes.csv` (totais de 2026 da estação e do SAB V1.7/V1.8 nos mesmos meses). Teste: desvio = ln(SAB ÷ estação) − mediana das até 5 vizinhas da mesma rede a ≤ 150 km (≥ 3). **Iterativo** (Durre et al., 2010): sai uma estação por vez, a de maior |desvio| > ln 2, e as vizinhas são recalculadas. Assim uma estação boa cercada de vizinhas com defeito não é tirada por engano.

## Reprovadas: 22 de 496 (a emenda 7 do D35 marcou 28)

| Ordem | Estação | Rede | Região | Meses | Estação (mm) | SAB V1.7 (mm) | Razão SAB ÷ estação | Desvio (ln) | Vizinhas | Marcada na emenda 7? | Leitura |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | a:A819 | automáticas | Sul | 1 | 0 | 282 | 1411.67 | +7.19 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 1 mês(es) |
| 2 | n:3055019 | ANA no Sul | Sul | 7 | 6 | 917 | 143.31 | +4.90 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |
| 3 | n:2651084 | ANA no Sul | Sul | 3 | 27 | 432 | 16.00 | +2.75 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 3 mês(es) |
| 4 | a:A871 | automáticas | Sul | 1 | 10 | 130 | 12.76 | +2.48 | 3 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 1 mês(es) |
| 5 | a:A908 | automáticas | Centro-Oeste | 1 | 41 | 294 | 7.14 | +2.33 | 4 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 1 mês(es) |
| 6 | a:A837 | automáticas | Sul | 1 | 34 | 348 | 10.21 | +2.28 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 1 mês(es) |
| 7 | n:2950118 | ANA no Sul | Sul | 8 | 146 | 1076 | 7.38 | +2.20 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |
| 8 | a:A351 | automáticas | Nordeste | 2 | 8 | 1 | 0.19 | -1.68 | 4 | sim | a estação marca muito mais que as vizinhas indicam; só 2 mês(es) |
| 9 | a:A027 | automáticas | Centro-Oeste | 8 | 270 | 801 | 2.97 | +1.66 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |
| 10 | a:A241 | automáticas | Norte | 3 | 171 | 612 | 3.57 | +1.66 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 3 mês(es) |
| 11 | a:A387 | automáticas | Nordeste | 2 | 3 | 17 | 5.03 | +1.42 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 2 mês(es) |
| 12 | n:2852079 | ANA no Sul | Sul | 8 | 348 | 1353 | 3.88 | +1.39 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |
| 13 | a:A376 | automáticas | Nordeste | 2 | 6 | 1 | 0.19 | -1.36 | 3 | sim | a estação marca muito mais que as vizinhas indicam; só 2 mês(es) |
| 14 | a:A768 | automáticas | Sudeste | 1 | 9 | 27 | 2.96 | +1.26 | 4 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 1 mês(es) |
| 15 | a:A901 | automáticas | Centro-Oeste | 3 | 13 | 39 | 3.01 | +1.12 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 3 mês(es) |
| 16 | n:3054030 | ANA no Sul | Sul | 6 | 228 | 605 | 2.66 | +1.09 | 3 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |
| 17 | a:A606 | automáticas | Sudeste | 4 | 296 | 854 | 2.88 | +0.92 | 5 | sim | falha provável: a estação marca muito menos que as vizinhas indicam; só 4 mês(es) |
| 18 | a:A421 | automáticas | Nordeste | 1 | 49 | 29 | 0.60 | -0.76 | 5 | sim | a estação marca muito mais que as vizinhas indicam; só 1 mês(es) |
| 19 | a:A965 | automáticas | Centro-Oeste | 5 | 318 | 110 | 0.35 | -0.75 | 3 | sim | a estação marca muito mais que as vizinhas indicam; só 5 mês(es) |
| 20 | a:A506 | automáticas | Sudeste | 8 | 721 | 1070 | 1.48 | +0.75 | 3 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |
| 21 | a:A929 | automáticas | Centro-Oeste | 2 | 398 | 157 | 0.39 | -0.74 | 3 | sim | a estação marca muito mais que as vizinhas indicam; só 2 mês(es) |
| 22 | a:A553 | automáticas | Sudeste | 7 | 433 | 643 | 1.48 | +0.71 | 4 | sim | falha provável: a estação marca muito menos que as vizinhas indicam |

**Marcadas na emenda 7 que o QC iterativo mantém:** a:A312, a:A335, a:A872, a:A958, n:2955026, n:3055022 (a vizinhança delas tinha estações com defeito).

## V1.7 → V1.8, |viés| mediano por estação: Todas as estações

| Rede | Região | Estações | V1.7 | V1.8 | Mudança (IC 95%) | Leitura |
|---|---|---|---|---|---|---|
| automáticas | Brasil | 452 | 19.0% | 18.7% | -0.3 (-1.6 a +0.8) pontos | neutro |
| automáticas | Norte | 46 | 19.3% | 19.3% | +0.0 (-2.1 a +0.9) pontos | neutro |
| automáticas | Nordeste | 70 | 24.0% | 24.5% | +0.5 (-5.0 a +6.2) pontos | neutro |
| automáticas | Centro-Oeste | 94 | 29.2% | 22.2% | -7.0 (-10.4 a -3.1) pontos | melhora |
| automáticas | Sudeste | 131 | 18.0% | 18.0% | +0.0 (-0.8 a +0.5) pontos | neutro |
| automáticas | Sul | 111 | 7.7% | 16.2% | +8.4 (+4.9 a +9.9) pontos | piora |
| ANA no Sul | Brasil | 44 | 16.3% | 16.1% | -0.2 (-6.1 a +6.2) pontos | neutro |
| ANA no Sul | Sul | 44 | 16.3% | 16.1% | -0.2 (-6.1 a +6.2) pontos | neutro |

## V1.7 → V1.8, |viés| mediano por estação: Sem as reprovadas pelo QC (principal)

| Rede | Região | Estações | V1.7 | V1.8 | Mudança (IC 95%) | Leitura |
|---|---|---|---|---|---|---|
| automáticas | Brasil | 435 | 18.3% | 18.2% | -0.1 (-1.4 a +1.0) pontos | neutro |
| automáticas | Norte | 45 | 18.3% | 18.3% | +0.0 (-3.0 a +1.8) pontos | neutro |
| automáticas | Nordeste | 66 | 21.8% | 23.4% | +1.6 (-5.2 a +5.0) pontos | neutro |
| automáticas | Centro-Oeste | 89 | 28.8% | 21.3% | -7.6 (-10.6 a -2.7) pontos | melhora |
| automáticas | Sudeste | 127 | 17.8% | 17.8% | +0.0 (-1.3 a +0.4) pontos | neutro |
| automáticas | Sul | 108 | 7.6% | 15.3% | +7.7 (+4.5 a +9.9) pontos | piora |
| ANA no Sul | Brasil | 39 | 15.2% | 13.6% | -1.6 (-6.4 a +5.2) pontos | neutro |
| ANA no Sul | Sul | 39 | 15.2% | 13.6% | -1.6 (-6.4 a +5.2) pontos | neutro |

## V1.7 → V1.8, |viés| mediano por estação: Sem as reprovadas e só com ≥ 6 meses (sensibilidade)

| Rede | Região | Estações | V1.7 | V1.8 | Mudança (IC 95%) | Leitura |
|---|---|---|---|---|---|---|
| automáticas | Brasil | 270 | 15.8% | 16.9% | +1.1 (-1.2 a +3.8) pontos | neutro |
| automáticas | Norte | 30 | 11.7% | 11.2% | -0.5 (-1.0 a +0.0) pontos | neutro |
| automáticas | Nordeste | 28 | 20.5% | 20.8% | +0.3 (-7.4 a +5.9) pontos | neutro |
| automáticas | Centro-Oeste | 54 | 26.2% | 19.9% | -6.3 (-11.1 a +0.8) pontos | neutro |
| automáticas | Sudeste | 102 | 17.9% | 17.9% | +0.0 (-0.6 a +0.5) pontos | neutro |
| automáticas | Sul | 56 | 6.2% | 13.0% | +6.8 (+4.6 a +9.9) pontos | piora |
| ANA no Sul | Brasil | 32 | 15.1% | 11.9% | -3.2 (-7.3 a +5.3) pontos | neutro |
| ANA no Sul | Sul | 32 | 15.1% | 11.9% | -3.2 (-7.3 a +5.3) pontos | neutro |

Uso: as reprovadas saem **só das tabelas de validação** (a grade não muda). A decisão V1.7 → V1.8 é robusta onde a leitura é a mesma nas três tabelas.
