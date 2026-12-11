# V1.9 revista: todas as regiões e variáveis, máximo de dados (D35, emenda 12; 11/12/2026 04:46, Brasília)

Regras fixadas antes (emenda 12, 09/12 ~06h20). Referência: a V1.8 (no ar). Corte: 30/11/2026. Nada é gravado: os tratamentos aceitos vão ao SAB_SIM/V19R e voltam a ser conferidos antes do "pode gravar".

## Dados (regra 3: arquivo congelado de cada rede)

| Rede | Estações | Dias com par | SHA-256 | Dia da estação ↔ SAB |
|---|---|---|---|---|
| INMET automáticas | 501 | 99632 | `2c31b796e51d2426…` | D+0 |
| INMET convencionais | 106 | 20760 | `5c653f441578d75b…` | D+0 |
| ANA telemétricas | 2985 | 724861 | `6218ba887ab7b159…` | D+0 |
| ANA convencionais (pluviômetros) | 2036 | 363994 | `a0a5eb61bdf5f015…` | D+0 |

Meses retirados pelo controle de qualidade (todas as redes juntas): 4384. Outras variáveis: 616 automáticas do INMET (D37 M1, 2026 até 31/10). Simepar, Cemaden e redes estaduais: sem acesso aberto sem cadastro; ficam como pedido a fazer (aviso). INMET de novembro: download manual pendente (aviso).

## Peso das redes (colocação tripla estação × V1.7 × UCSB-CHG/CHIRPS/DAILY)

Meses do CHIRPS que entraram no peso das redes (dias pareados estação × E0 × CHIRPS): 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09, 2026-10. Meses sem imagens do CHIRPS ficam fora do peso, com aviso; E0 e V18S e os candidatos usam todos os dias.

| Rede | Região | Dias | R² | Peso | Nota |
|---|---|---|---|---|---|
| INMET automáticas | Centro-Oeste | 19220 | 0.23 | 0.30 |  |
| INMET automáticas | Nordeste | 12416 | 0.29 | 0.41 |  |
| INMET automáticas | Norte | 10511 | 0.24 | 0.32 |  |
| INMET automáticas | Sudeste | 32751 | 0.38 | 0.62 |  |
| INMET automáticas | Sul | 24734 | 0.42 | 0.72 |  |
| INMET convencionais | Centro-Oeste | 1886 | 0.34 | 0.51 |  |
| INMET convencionais | Nordeste | 6917 | 0.39 | 0.64 |  |
| INMET convencionais | Norte | 4325 | 0.27 | 0.37 |  |
| INMET convencionais | Sudeste | 4761 | 0.44 | 0.78 |  |
| INMET convencionais | Sul | 1564 | 0.36 | 0.57 |  |
| ANA convencionais (pluviômetros) | Centro-Oeste | 47021 | 0.21 | 0.27 |  |
| ANA convencionais (pluviômetros) | Nordeste | 87753 | 0.26 | 0.34 |  |
| ANA convencionais (pluviômetros) | Norte | 60952 | 0.17 | 0.21 |  |
| ANA convencionais (pluviômetros) | Sudeste | 117561 | 0.35 | 0.55 |  |
| ANA convencionais (pluviômetros) | Sul | 50707 | 0.20 | 0.25 |  |
| ANA telemétricas | Centro-Oeste | 121594 | 0.28 | 0.38 |  |
| ANA telemétricas | Nordeste | 61223 | 0.42 | 0.71 |  |
| ANA telemétricas | Norte | 95606 | 0.35 | 0.55 |  |
| ANA telemétricas | Sudeste | 198802 | 0.43 | 0.75 |  |
| ANA telemétricas | Sul | 190485 | 0.57 | 1.32 |  |

## Decisão por célula (as duas leituras precisam aprovar o mesmo candidato)

| Variável | Região | Clima | Estações | Escolhido (L1) | Escolhido (L2) | Entra? | Motivo |
|---|---|---|---|---|---|---|---|
| precipitação | Centro-Oeste | subúmido seco | 23 | — | — | não | L1: menos de 5 estações em cada metade (0 e 13) | L2: 9 estações (menos de 10) |
| precipitação | Centro-Oeste | subúmido úmido | 822 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Centro-Oeste | úmido | 125 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Nordeste | semiárido | 368 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Nordeste | subúmido seco | 188 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Nordeste | subúmido úmido | 249 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Nordeste | úmido | 77 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Norte | muito úmido | 104 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Norte | subúmido seco | 2 | — | — | não | L1: 0 estações (menos de 10) | L2: 0 estações (menos de 10) |
| precipitação | Norte | subúmido úmido | 287 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Norte | úmido | 468 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Sudeste | muito úmido | 22 | — | — | não | L1: menos de 5 estações em cada metade (11 e 4) | L2: menos de 5 estações em cada metade (10 e 4) |
| precipitação | Sudeste | semiárido | 64 | — | — | não | L1: menos de 5 estações em cada metade (0 e 25) | L2: menos de 5 estações em cada metade (0 e 12) |
| precipitação | Sudeste | subúmido seco | 162 | V1.8 | — | não | L1: a V1.8 é a melhor na escolha | L2: menos de 5 estações em cada metade (4 e 53) |
| precipitação | Sudeste | subúmido úmido | 1090 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Sudeste | úmido | 252 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| precipitação | Sul | muito úmido | 50 | μ = 0.25 no fator da V1.8 | V1.8 | não | L1: r diário piora; erro do p99 (pontos de %) piora | L2: a V1.8 é a melhor na escolha |
| precipitação | Sul | subúmido úmido | 56 | — | — | não | L1: menos de 5 estações em cada metade (31 e 1) | L2: menos de 5 estações em cada metade (15 e 1) |
| precipitação | Sul | úmido | 1219 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| temperatura máxima do ar | Centro-Oeste | subúmido seco | 3 | — | — | não | L1: 2 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura máxima do ar | Centro-Oeste | subúmido úmido | 90 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| temperatura máxima do ar | Centro-Oeste | úmido | 9 | — | — | não | L1: 6 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura máxima do ar | Nordeste | semiárido | 46 | escala linear (+0.710) | metade da escala (+0.374) | não | L1: MAE diário não melhora (-0.039; IC -0.106 a +0.029); ubRMSE diário piora | L2: MAE diário não melhora (-0.088; IC -0.118 a +0.028) |
| temperatura máxima do ar | Nordeste | subúmido seco | 16 | — | — | não | L1: 6 estações (menos de 10) | L2: 5 estações (menos de 10) |
| temperatura máxima do ar | Nordeste | subúmido úmido | 23 | — | — | não | L1: menos de 5 estações em cada metade (7 e 3) | L2: 6 estações (menos de 10) |
| temperatura máxima do ar | Nordeste | úmido | 13 | — | — | não | L1: 6 estações (menos de 10) | L2: 6 estações (menos de 10) |
| temperatura máxima do ar | Norte | muito úmido | 6 | — | — | não | L1: 5 estações (menos de 10) | L2: 5 estações (menos de 10) |
| temperatura máxima do ar | Norte | subúmido seco | 1 | — | — | não | L1: 1 estações (menos de 10) | L2: 0 estações (menos de 10) |
| temperatura máxima do ar | Norte | subúmido úmido | 21 | V1.8 | — | não | L1: a V1.8 é a melhor na escolha | L2: menos de 5 estações em cada metade (4 e 9) |
| temperatura máxima do ar | Norte | úmido | 31 | V1.8 | metade da escala (-0.227) | não | L1: a V1.8 é a melhor na escolha | L2: MAE diário não melhora (-0.034; IC -0.183 a +0.040) |
| temperatura máxima do ar | Sudeste | muito úmido | 5 | — | — | não | L1: 5 estações (menos de 10) | L2: 5 estações (menos de 10) |
| temperatura máxima do ar | Sudeste | semiárido | 7 | — | — | não | L1: 5 estações (menos de 10) | L2: 4 estações (menos de 10) |
| temperatura máxima do ar | Sudeste | subúmido seco | 12 | — | — | não | L1: menos de 5 estações em cada metade (2 e 10) | L2: menos de 5 estações em cada metade (2 e 10) |
| temperatura máxima do ar | Sudeste | subúmido úmido | 87 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| temperatura máxima do ar | Sudeste | úmido | 27 | V1.8 | metade da escala (-0.072) | não | L1: a V1.8 é a melhor na escolha | L2: MAE diário não melhora (+0.000; IC -0.064 a +0.016) |
| temperatura máxima do ar | Sul | muito úmido | 6 | — | — | não | L1: 3 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura máxima do ar | Sul | subúmido úmido | 6 | — | — | não | L1: 3 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura máxima do ar | Sul | úmido | 124 | V1.8 | escala linear (-0.370) | não | L1: a V1.8 é a melhor na escolha | L2: MAE diário não melhora (+0.063; IC -0.032 a +0.119) |
| temperatura mínima do ar | Centro-Oeste | subúmido seco | 3 | — | — | não | L1: 2 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura mínima do ar | Centro-Oeste | subúmido úmido | 90 | metade da escala (+0.161) | metade da escala (+0.094) | não | L1: MAE diário não melhora (+0.005; IC -0.042 a +0.023) | L2: MAE diário não melhora (+0.002; IC -0.031 a +0.009) |
| temperatura mínima do ar | Centro-Oeste | úmido | 9 | — | — | não | L1: 6 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura mínima do ar | Nordeste | semiárido | 46 | V1.8 | escala linear (+0.187) | não | L1: a V1.8 é a melhor na escolha | L2: MAE diário não melhora (-0.039; IC -0.096 a +0.005) |
| temperatura mínima do ar | Nordeste | subúmido seco | 16 | — | — | não | L1: 6 estações (menos de 10) | L2: 5 estações (menos de 10) |
| temperatura mínima do ar | Nordeste | subúmido úmido | 23 | — | — | não | L1: menos de 5 estações em cada metade (7 e 3) | L2: 6 estações (menos de 10) |
| temperatura mínima do ar | Nordeste | úmido | 13 | — | — | não | L1: 6 estações (menos de 10) | L2: 6 estações (menos de 10) |
| temperatura mínima do ar | Norte | muito úmido | 6 | — | — | não | L1: 5 estações (menos de 10) | L2: 5 estações (menos de 10) |
| temperatura mínima do ar | Norte | subúmido seco | 1 | — | — | não | L1: 1 estações (menos de 10) | L2: 0 estações (menos de 10) |
| temperatura mínima do ar | Norte | subúmido úmido | 21 | escala linear (-0.383) | — | não | L1: MAE diário não melhora (+0.049; IC -0.129 a +0.094) | L2: menos de 5 estações em cada metade (4 e 9) |
| temperatura mínima do ar | Norte | úmido | 31 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| temperatura mínima do ar | Sudeste | muito úmido | 5 | — | — | não | L1: 5 estações (menos de 10) | L2: 5 estações (menos de 10) |
| temperatura mínima do ar | Sudeste | semiárido | 7 | — | — | não | L1: 5 estações (menos de 10) | L2: 4 estações (menos de 10) |
| temperatura mínima do ar | Sudeste | subúmido seco | 12 | — | — | não | L1: menos de 5 estações em cada metade (2 e 10) | L2: menos de 5 estações em cada metade (2 e 10) |
| temperatura mínima do ar | Sudeste | subúmido úmido | 87 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| temperatura mínima do ar | Sudeste | úmido | 27 | metade da escala (+0.134) | V1.8 | não | L1: MAE diário não melhora (-0.017; IC -0.023 a +0.078) | L2: a V1.8 é a melhor na escolha |
| temperatura mínima do ar | Sul | muito úmido | 6 | — | — | não | L1: 3 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura mínima do ar | Sul | subúmido úmido | 6 | — | — | não | L1: 3 estações (menos de 10) | L2: 2 estações (menos de 10) |
| temperatura mínima do ar | Sul | úmido | 125 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| umidade relativa do ar | Centro-Oeste | subúmido seco | 3 | — | — | não | L1: 2 estações (menos de 10) | L2: 2 estações (menos de 10) |
| umidade relativa do ar | Centro-Oeste | subúmido úmido | 89 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| umidade relativa do ar | Centro-Oeste | úmido | 8 | — | — | não | L1: 5 estações (menos de 10) | L2: 2 estações (menos de 10) |
| umidade relativa do ar | Nordeste | semiárido | 44 | escala linear (-5.729) | escala linear (-5.777) | não | L1: MAE diário não melhora (+4.476; IC -1.929 a +5.199); KGE diário piora | L2: MAE diário não melhora (+1.941; IC -2.837 a +5.062) |
| umidade relativa do ar | Nordeste | subúmido seco | 14 | — | — | não | L1: 1 estações (menos de 10) | L2: 1 estações (menos de 10) |
| umidade relativa do ar | Nordeste | subúmido úmido | 20 | — | — | não | L1: 5 estações (menos de 10) | L2: 2 estações (menos de 10) |
| umidade relativa do ar | Nordeste | úmido | 12 | — | — | não | L1: 4 estações (menos de 10) | L2: 4 estações (menos de 10) |
| umidade relativa do ar | Norte | muito úmido | 6 | — | — | não | L1: 4 estações (menos de 10) | L2: 4 estações (menos de 10) |
| umidade relativa do ar | Norte | subúmido seco | 1 | — | — | não | L1: 1 estações (menos de 10) | L2: 0 estações (menos de 10) |
| umidade relativa do ar | Norte | subúmido úmido | 19 | escala linear (+2.769) | — | não | L1: passa (a, b, c) | L2: menos de 5 estações em cada metade (3 e 8) |
| umidade relativa do ar | Norte | úmido | 24 | V1.8 | — | não | L1: a V1.8 é a melhor na escolha | L2: menos de 5 estações em cada metade (4 e 11) |
| umidade relativa do ar | Sudeste | muito úmido | 5 | — | — | não | L1: 4 estações (menos de 10) | L2: 4 estações (menos de 10) |
| umidade relativa do ar | Sudeste | semiárido | 7 | — | — | não | L1: 5 estações (menos de 10) | L2: 3 estações (menos de 10) |
| umidade relativa do ar | Sudeste | subúmido seco | 12 | — | — | não | L1: menos de 5 estações em cada metade (2 e 9) | L2: menos de 5 estações em cada metade (2 e 9) |
| umidade relativa do ar | Sudeste | subúmido úmido | 87 | metade da escala (+1.217) | metade da escala (+1.120) | não | L1: MAE diário não melhora (-0.293; IC -0.573 a +0.060) | L2: passa (a, b, c) |
| umidade relativa do ar | Sudeste | úmido | 27 | metade da escala (+0.804) | escala linear (+0.530) | não | L1: MAE diário não melhora (-0.111; IC -0.646 a +0.500) | L2: MAE diário não melhora (+0.163; IC -0.471 a +0.310); KGE diário piora |
| umidade relativa do ar | Sul | muito úmido | 6 | — | — | não | L1: 2 estações (menos de 10) | L2: 0 estações (menos de 10) |
| umidade relativa do ar | Sul | subúmido úmido | 6 | — | — | não | L1: 1 estações (menos de 10) | L2: 1 estações (menos de 10) |
| umidade relativa do ar | Sul | úmido | 123 | metade da escala (+1.117) | V1.8 | não | L1: passa (a, b, c) | L2: a V1.8 é a melhor na escolha |
| radiação solar | Centro-Oeste | subúmido seco | 3 | — | — | não | L1: 1 estações (menos de 10) | L2: 1 estações (menos de 10) |
| radiação solar | Centro-Oeste | subúmido úmido | 93 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| radiação solar | Centro-Oeste | úmido | 8 | — | — | não | L1: 2 estações (menos de 10) | L2: 2 estações (menos de 10) |
| radiação solar | Nordeste | semiárido | 62 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| radiação solar | Nordeste | subúmido seco | 20 | — | — | não | L1: 7 estações (menos de 10) | L2: 5 estações (menos de 10) |
| radiação solar | Nordeste | subúmido úmido | 29 | — | — | não | L1: menos de 5 estações em cada metade (8 e 3) | L2: 6 estações (menos de 10) |
| radiação solar | Nordeste | úmido | 16 | — | — | não | L1: 7 estações (menos de 10) | L2: 5 estações (menos de 10) |
| radiação solar | Norte | muito úmido | 7 | — | — | não | L1: 5 estações (menos de 10) | L2: 5 estações (menos de 10) |
| radiação solar | Norte | subúmido seco | 1 | — | — | não | L1: 0 estações (menos de 10) | L2: 0 estações (menos de 10) |
| radiação solar | Norte | subúmido úmido | 27 | V1.8 | — | não | L1: a V1.8 é a melhor na escolha | L2: menos de 5 estações em cada metade (3 e 10) |
| radiação solar | Norte | úmido | 39 | escala linear (× 0.944) | metade da escala (× 0.976) | não | L1: MAE diário não melhora (-0.180; IC -0.560 a +0.088) | L2: passa (a, b, c) |
| radiação solar | Sudeste | muito úmido | 5 | — | — | não | L1: 5 estações (menos de 10) | L2: 4 estações (menos de 10) |
| radiação solar | Sudeste | semiárido | 8 | — | — | não | L1: 5 estações (menos de 10) | L2: 4 estações (menos de 10) |
| radiação solar | Sudeste | subúmido seco | 14 | — | — | não | L1: menos de 5 estações em cada metade (2 e 10) | L2: menos de 5 estações em cada metade (2 e 8) |
| radiação solar | Sudeste | subúmido úmido | 88 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| radiação solar | Sudeste | úmido | 32 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| radiação solar | Sul | muito úmido | 6 | — | — | não | L1: 2 estações (menos de 10) | L2: 0 estações (menos de 10) |
| radiação solar | Sul | subúmido úmido | 6 | — | — | não | L1: 2 estações (menos de 10) | L2: 0 estações (menos de 10) |
| radiação solar | Sul | úmido | 126 | V1.8 | — | não | L1: a V1.8 é a melhor na escolha | L2: menos de 5 estações em cada metade (4 e 14) |
| velocidade do vento a 2 m | Centro-Oeste | subúmido seco | 2 | — | — | não | L1: 1 estações (menos de 10) | L2: 1 estações (menos de 10) |
| velocidade do vento a 2 m | Centro-Oeste | subúmido úmido | 96 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| velocidade do vento a 2 m | Centro-Oeste | úmido | 9 | — | — | não | L1: 5 estações (menos de 10) | L2: 2 estações (menos de 10) |
| velocidade do vento a 2 m | Nordeste | semiárido | 56 | V1.8 | fator da V1.8 encolhido (μ = 0.5: × 1.101) | não | L1: a V1.8 é a melhor na escolha | L2: MAE diário não melhora (+0.041; IC -0.035 a +0.107) |
| velocidade do vento a 2 m | Nordeste | subúmido seco | 21 | — | — | não | L1: 6 estações (menos de 10) | L2: 6 estações (menos de 10) |
| velocidade do vento a 2 m | Nordeste | subúmido úmido | 28 | — | — | não | L1: 8 estações (menos de 10) | L2: 3 estações (menos de 10) |
| velocidade do vento a 2 m | Nordeste | úmido | 14 | — | — | não | L1: 6 estações (menos de 10) | L2: 6 estações (menos de 10) |
| velocidade do vento a 2 m | Norte | muito úmido | 10 | — | — | não | L1: 5 estações (menos de 10) | L2: 5 estações (menos de 10) |
| velocidade do vento a 2 m | Norte | subúmido seco | 1 | — | — | não | L1: 1 estações (menos de 10) | L2: 0 estações (menos de 10) |
| velocidade do vento a 2 m | Norte | subúmido úmido | 24 | V1.8 | escala linear (× 0.917) | não | L1: a V1.8 é a melhor na escolha | L2: MAE diário não melhora (+0.001; IC -0.059 a +0.038); r diário piora; INMET automáticas: |viés| (m/s; % na radiação) piora |
| velocidade do vento a 2 m | Norte | úmido | 41 | escala linear (× 0.925) | V1.8 | não | L1: MAE diário não melhora (-0.060; IC -0.090 a +0.001) | L2: a V1.8 é a melhor na escolha |
| velocidade do vento a 2 m | Sudeste | muito úmido | 4 | — | — | não | L1: 4 estações (menos de 10) | L2: 4 estações (menos de 10) |
| velocidade do vento a 2 m | Sudeste | semiárido | 7 | — | — | não | L1: 6 estações (menos de 10) | L2: 3 estações (menos de 10) |
| velocidade do vento a 2 m | Sudeste | subúmido seco | 16 | — | — | não | L1: menos de 5 estações em cada metade (2 e 11) | L2: menos de 5 estações em cada metade (2 e 9) |
| velocidade do vento a 2 m | Sudeste | subúmido úmido | 92 | metade da escala (× 0.980) | metade da escala (× 0.987) | não | L1: MAE diário não melhora (+0.000; IC -0.013 a +0.007) | L2: MAE diário não melhora (+0.000; IC -0.006 a +0.003) |
| velocidade do vento a 2 m | Sudeste | úmido | 32 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| velocidade do vento a 2 m | Sul | muito úmido | 5 | — | — | não | L1: 1 estações (menos de 10) | L2: 0 estações (menos de 10) |
| velocidade do vento a 2 m | Sul | subúmido úmido | 7 | — | — | não | L1: 1 estações (menos de 10) | L2: 1 estações (menos de 10) |
| velocidade do vento a 2 m | Sul | úmido | 132 | V1.8 | V1.8 | não | L1: a V1.8 é a melhor na escolha | L2: a V1.8 é a melhor na escolha |
| umidade volumétrica do solo 0–5 cm | Centro-Oeste | menos o muito úmido | — | — | — | não | L1: MAE 0.0747 → 0.0688 m³/m³ (diferença mediana por ponto -0.0019 m³/m³; IC 95% -0.0093 a +0.0028 m³/m³; 388 pontos; p de Holm: não calculado nesta análise) | L2: MAE 0.0721 → 0.0721 m³/m³ (diferença mediana por ponto +0.0002 m³/m³; IC 95% -0.0010 a +0.0010 m³/m³; 387 pontos; p de Holm: não calculado nesta análise) |
| umidade volumétrica do solo 0–5 cm | Nordeste | menos o muito úmido | — | — | — | não | L1: MAE 0.0405 → 0.0393 m³/m³ (diferença mediana por ponto -0.0007 m³/m³; IC 95% -0.0022 a +0.0006 m³/m³; 341 pontos; p de Holm: não calculado nesta análise) | L2: MAE 0.0436 → 0.0431 m³/m³ (diferença mediana por ponto -0.0007 m³/m³; IC 95% -0.0030 a +0.0013 m³/m³; 341 pontos; p de Holm: não calculado nesta análise) |
| umidade volumétrica do solo 0–5 cm | Norte | todos | — | — | — | não | veto do D38 (r): fica |
| umidade volumétrica do solo 0–5 cm | Sudeste | menos o muito úmido | — | — | — | **sim** | L1: MAE 0.0581 → 0.0521 m³/m³ (diferença mediana por ponto -0.0064 m³/m³; IC 95% -0.0073 a -0.0050 m³/m³; 225 pontos; p de Holm: não calculado nesta análise) | L2: MAE 0.0569 → 0.0511 m³/m³ (diferença mediana por ponto -0.0121 m³/m³; IC 95% -0.0143 a -0.0059 m³/m³; 225 pontos; p de Holm: não calculado nesta análise) |
| umidade volumétrica do solo 0–5 cm | Sul | menos o muito úmido | — | — | — | **sim** | L1: MAE 0.0840 → 0.0796 m³/m³ (diferença mediana por ponto -0.0039 m³/m³; IC 95% -0.0055 a -0.0011 m³/m³; 120 pontos; p de Holm: não calculado nesta análise) | L2: MAE 0.0810 → 0.0762 m³/m³ (diferença mediana por ponto -0.0113 m³/m³; IC 95% -0.0120 a -0.0064 m³/m³; 120 pontos; p de Holm: não calculado nesta análise) |

## Umidade do solo tratada, mês a mês e por estação do ano (regra 5; só leitura; SMAP L3 2026)

| Região | Clima | Período | Pontos | SMAP (m³/m³) | V1.8 (m³/m³; viés) | Tratada (m³/m³; viés) | MAE V1.8 → tratada (m³/m³) |
|---|---|---|---|---|---|---|---|
| Sudeste | menos o muito úmido | 01 | 225 | 0.2356 | 0.2576 (+0.0220) | 0.2353 (-0.0002) | 0.0698 → 0.0662 |
| Sudeste | menos o muito úmido | 02 | 225 | 0.2420 | 0.2773 (+0.0354) | 0.2474 (+0.0055) | 0.0749 → 0.0678 |
| Sudeste | menos o muito úmido | 03 | 225 | 0.2371 | 0.2765 (+0.0394) | 0.2455 (+0.0084) | 0.0791 → 0.0711 |
| Sudeste | menos o muito úmido | 04 | 225 | 0.1947 | 0.2300 (+0.0353) | 0.2025 (+0.0078) | 0.0719 → 0.0647 |
| Sudeste | menos o muito úmido | 05 | 225 | 0.1777 | 0.1835 (+0.0059) | 0.1791 (+0.0015) | 0.0586 → 0.0583 |
| Sudeste | menos o muito úmido | 06 | 225 | 0.2076 | 0.2006 (-0.0070) | 0.2126 (+0.0051) | 0.0656 → 0.0652 |
| Sudeste | menos o muito úmido | 07 | 225 | 0.1913 | 0.1751 (-0.0163) | 0.1926 (+0.0012) | 0.0640 → 0.0616 |
| Sudeste | menos o muito úmido | 08 | 225 | 0.1825 | 0.1476 (-0.0349) | 0.1773 (-0.0052) | 0.0633 → 0.0556 |
| Sudeste | menos o muito úmido | 09 | 225 | 0.2343 | 0.1774 (-0.0569) | 0.2208 (-0.0135) | 0.0778 → 0.0635 |
| Sudeste | menos o muito úmido | 10 | 225 | 0.2480 | 0.1914 (-0.0567) | 0.2489 (+0.0009) | 0.0774 → 0.0630 |
| Sudeste | menos o muito úmido | 11 | 225 | 0.2624 | 0.2271 (-0.0353) | 0.2678 (+0.0055) | 0.0642 → 0.0609 |
| Sudeste | menos o muito úmido | DJF | 225 | 0.2385 | 0.2667 (+0.0282) | 0.2409 (+0.0024) | 0.0722 → 0.0669 |
| Sudeste | menos o muito úmido | MAM | 225 | 0.2034 | 0.2300 (+0.0266) | 0.2092 (+0.0058) | 0.0698 → 0.0647 |
| Sudeste | menos o muito úmido | JJA | 225 | 0.1939 | 0.1748 (-0.0191) | 0.1944 (+0.0005) | 0.0643 → 0.0609 |
| Sudeste | menos o muito úmido | SON | 225 | 0.2472 | 0.1969 (-0.0503) | 0.2441 (-0.0031) | 0.0736 → 0.0625 |
| Sul | menos o muito úmido | 01 | 120 | 0.2299 | 0.3052 (+0.0753) | 0.2669 (+0.0370) | 0.1013 → 0.0819 |
| Sul | menos o muito úmido | 02 | 120 | 0.2247 | 0.2876 (+0.0629) | 0.2457 (+0.0209) | 0.0921 → 0.0749 |
| Sul | menos o muito úmido | 03 | 120 | 0.2275 | 0.2891 (+0.0616) | 0.2579 (+0.0304) | 0.0877 → 0.0735 |
| Sul | menos o muito úmido | 04 | 120 | 0.2735 | 0.3063 (+0.0327) | 0.2855 (+0.0120) | 0.0854 → 0.0806 |
| Sul | menos o muito úmido | 05 | 120 | 0.3309 | 0.3377 (+0.0067) | 0.3571 (+0.0261) | 0.0874 → 0.0903 |
| Sul | menos o muito úmido | 06 | 121 | 0.3344 | 0.3534 (+0.0189) | 0.3904 (+0.0559) | 0.0861 → 0.0976 |
| Sul | menos o muito úmido | 07 | 120 | 0.3785 | 0.3690 (-0.0095) | 0.3915 (+0.0131) | 0.0829 → 0.0845 |
| Sul | menos o muito úmido | 08 | 120 | 0.3828 | 0.3747 (-0.0081) | 0.3890 (+0.0062) | 0.0964 → 0.0966 |
| Sul | menos o muito úmido | 09 | 120 | 0.3773 | 0.3663 (-0.0110) | 0.3856 (+0.0083) | 0.0996 → 0.0997 |
| Sul | menos o muito úmido | 10 | 120 | 0.3983 | 0.3749 (-0.0234) | 0.3677 (-0.0307) | 0.0999 → 0.0999 |
| Sul | menos o muito úmido | 11 | 120 | 0.3514 | 0.3543 (+0.0029) | 0.3144 (-0.0371) | 0.1108 → 0.1127 |
| Sul | menos o muito úmido | DJF | 120 | 0.2274 | 0.2966 (+0.0693) | 0.2566 (+0.0292) | 0.0968 → 0.0785 |
| Sul | menos o muito úmido | MAM | 120 | 0.2765 | 0.3106 (+0.0342) | 0.2994 (+0.0230) | 0.0869 → 0.0813 |
| Sul | menos o muito úmido | JJA | 121 | 0.3648 | 0.3655 (+0.0007) | 0.3903 (+0.0255) | 0.0885 → 0.0930 |
| Sul | menos o muito úmido | SON | 120 | 0.3767 | 0.3656 (-0.0110) | 0.3584 (-0.0182) | 0.1030 → 0.1036 |

Sem verdade de chão em 2026 que decida (ficam como na V1.8, com aviso): evapotranspiração real, temperaturas do solo e da folha, transpiração, umidade do solo 0–100 cm. Escoamento: refeito da precipitação nova e conferido nas bacias (guarda).
