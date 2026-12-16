# D39: medida do relevo do pixel e da estação (só leitura; 16/12/2026 09:18 de Brasília)

Só medida: nenhuma opção é escolhida aqui (pendências 6 e 7 da auditoria de 16/12/2026; a escolha é do responsável). As classes de altitude e o corte de 50 m são só descritivos, não estão no protocolo e não são régua; o único corte do protocolo é o de 100 m da altitude da estação (D39 l.58).

## Parte A: relevo do pixel de 0,1° (diferença para a média da banda mea do GMTED2010_FULL)

Pixels da máscara do SAB: 72.042.

| Classe de altitude (mea) | Altitude média (mea, m) | Diferença | Pixels | Média (m) | Mediana (m) | P5 (m) | P95 (m) | Média do módulo (m) | Módulo > 50 m | Módulo > 100 m | Fora de ±1.000 m |
|---|---|---|---|---|---|---|---|---|---|---|---|
| todas | 323 | GMTED be75 − mea | 72.042 | +0,7 | +0,5 | -1,5 | +2,5 | 1,1 | 0 (0,0%) | 0 (0,0%) | 0 |
| todas | 323 | SRTM 90 m − mea | 72.041 | +0,2 | +0,5 | -0,5 | +0,5 | 0,7 | 57 (0,1%) | 23 (0,0%) | 0 |
| todas | 323 | SRTM 30 m − mea | 72.042 | +0,0 | -0,5 | -0,5 | +0,5 | 0,5 | 0 (0,0%) | 0 (0,0%) | 0 |
| abaixo_500m | 209 | GMTED be75 − mea | 56.307 | +1,0 | +1,5 | -0,5 | +2,5 | 1,2 | 0 (0,0%) | 0 (0,0%) | 0 |
| abaixo_500m | 209 | SRTM 90 m − mea | 56.306 | +0,2 | +0,5 | -0,5 | +0,5 | 0,7 | 57 (0,1%) | 23 (0,0%) | 0 |
| abaixo_500m | 209 | SRTM 30 m − mea | 56.307 | +0,0 | -0,5 | -0,5 | +0,5 | 0,5 | 0 (0,0%) | 0 (0,0%) | 0 |
| 500_a_1000m | 697 | GMTED be75 − mea | 14.459 | -0,1 | -0,5 | -1,5 | +1,5 | 0,9 | 0 (0,0%) | 0 (0,0%) | 0 |
| 500_a_1000m | 697 | SRTM 90 m − mea | 14.459 | +0,0 | +0,5 | -0,5 | +1,5 | 0,6 | 0 (0,0%) | 0 (0,0%) | 0 |
| 500_a_1000m | 697 | SRTM 30 m − mea | 14.459 | +0,0 | +0,5 | -0,5 | +0,5 | 0,5 | 0 (0,0%) | 0 (0,0%) | 0 |
| acima_1000m | 1.123 | GMTED be75 − mea | 1.276 | -0,6 | -0,5 | -2,5 | +1,5 | 1,1 | 0 (0,0%) | 0 (0,0%) | 0 |
| acima_1000m | 1.123 | SRTM 90 m − mea | 1.276 | +0,1 | -0,5 | -1,5 | +1,5 | 0,8 | 0 (0,0%) | 0 (0,0%) | 0 |
| acima_1000m | 1.123 | SRTM 30 m − mea | 1.276 | +0,0 | +0,5 | -0,5 | +0,5 | 0,5 | 0 (0,0%) | 0 (0,0%) | 0 |

A média é exata (pela soma); mediana, percentis e média do módulo saem do histograma de 1 m (erro ≤ 0,5 m) e não incluem os valores fora de −1.000 a +1.000 m (coluna própria); esses contam no "módulo > 50 m" e no "> 100 m".
No litoral, o SRTM tem o mar mascarado e o GMTED pode não ter: a diferença nos pixels da costa mistura relevo e máscara do mar (não conferido).

## Parte B: relevo da estação (modelo − altitude do cadastro)

Estações fora da grade do SAB: 1 (fora da medida). Sem altitude no cadastro: 0. Sem valor do modelo, por coluna: s30_ponto 1, s30_raio 1, mea01 4, be7501 4, s9001 4, s3001 4.

| Conjunto | Coordenada | Modelo | Estações | Altitude do cadastro (mediana, m) | Diferença (mediana, m) | Módulo (mediana, m) | Módulo (P95, m) | Módulo > 100 m (D39 l.58) |
|---|---|---|---|---|---|---|---|---|
| INMET automática | > 2 casas | (a) SRTM 30 m no ponto | 648 | 339 | -1,0 | 7,0 | 88,3 | 29 (4,5%) |
| INMET automática | > 2 casas | (b) SRTM 30 m, média em 500 m | 648 | 339 | -3,4 | 9,3 | 84,0 | 29 (4,5%) |
| INMET automática | > 2 casas | (c) pixel 0,1°, GMTED mea | 646 | 340 | -5,0 | 24,8 | 166,1 | 76 (11,8%) |
| INMET automática | > 2 casas | (c) pixel 0,1°, GMTED be75 | 646 | 340 | -4,1 | 24,6 | 167,6 | 75 (11,6%) |
| INMET automática | > 2 casas | (c) pixel 0,1°, SRTM 90 m | 646 | 340 | -4,8 | 24,8 | 172,1 | 77 (11,9%) |
| INMET automática | > 2 casas | (c) pixel 0,1°, SRTM 30 m | 646 | 340 | -5,0 | 24,5 | 166,1 | 76 (11,8%) |
| INMET automática | ≤ 2 casas | (a) SRTM 30 m no ponto | 37 | 280 | -2,7 | 14,6 | 84,1 | 2 (5,4%) |
| INMET automática | ≤ 2 casas | (b) SRTM 30 m, média em 500 m | 37 | 280 | -5,4 | 15,2 | 81,0 | 2 (5,4%) |
| INMET automática | ≤ 2 casas | (c) pixel 0,1°, GMTED mea | 37 | 280 | +0,7 | 18,1 | 126,0 | 4 (10,8%) |
| INMET automática | ≤ 2 casas | (c) pixel 0,1°, GMTED be75 | 37 | 280 | +1,6 | 17,4 | 125,5 | 4 (10,8%) |
| INMET automática | ≤ 2 casas | (c) pixel 0,1°, SRTM 90 m | 37 | 280 | +2,7 | 15,7 | 125,4 | 4 (10,8%) |
| INMET automática | ≤ 2 casas | (c) pixel 0,1°, SRTM 30 m | 37 | 280 | +0,7 | 18,1 | 126,0 | 4 (10,8%) |
| INMET convencional | > 2 casas | (a) SRTM 30 m no ponto | 351 | 349 | +0,1 | 1,4 | 31,5 | 4 (1,1%) |
| INMET convencional | > 2 casas | (b) SRTM 30 m, média em 500 m | 351 | 349 | -2,2 | 4,3 | 37,6 | 4 (1,1%) |
| INMET convencional | > 2 casas | (c) pixel 0,1°, GMTED mea | 350 | 356 | +1,0 | 20,6 | 134,2 | 30 (8,6%) |
| INMET convencional | > 2 casas | (c) pixel 0,1°, GMTED be75 | 350 | 356 | +2,1 | 21,0 | 134,0 | 30 (8,6%) |
| INMET convencional | > 2 casas | (c) pixel 0,1°, SRTM 90 m | 350 | 356 | +1,2 | 20,4 | 133,8 | 30 (8,6%) |
| INMET convencional | > 2 casas | (c) pixel 0,1°, SRTM 30 m | 350 | 356 | +1,0 | 20,6 | 134,2 | 30 (8,6%) |
| INMET convencional | ≤ 2 casas | (a) SRTM 30 m no ponto | 275 | 349 | +0,8 | 30,0 | 356,9 | 41 (14,9%) |
| INMET convencional | ≤ 2 casas | (b) SRTM 30 m, média em 500 m | 275 | 349 | +0,7 | 27,8 | 359,4 | 40 (14,5%) |
| INMET convencional | ≤ 2 casas | (c) pixel 0,1°, GMTED mea | 275 | 349 | +7,0 | 34,4 | 396,9 | 56 (20,4%) |
| INMET convencional | ≤ 2 casas | (c) pixel 0,1°, GMTED be75 | 275 | 349 | +6,5 | 33,9 | 397,1 | 56 (20,4%) |
| INMET convencional | ≤ 2 casas | (c) pixel 0,1°, SRTM 90 m | 275 | 349 | +7,8 | 33,8 | 395,9 | 56 (20,4%) |
| INMET convencional | ≤ 2 casas | (c) pixel 0,1°, SRTM 30 m | 275 | 349 | +7,0 | 34,4 | 397,1 | 56 (20,4%) |
