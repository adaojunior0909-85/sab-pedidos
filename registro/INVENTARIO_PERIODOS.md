# Inventário dos períodos de cada fonte (07/12/2026 18:31, Brasília)

Gerado por `rotinas/conferencia/inventario_periodos.py` (emenda 12 do D37; só leitura do Earth Engine). Regra: cada variável usa o máximo de dados da própria fonte, sem corte comum; mês sem imagem fica de fora em silêncio e aparece aqui. 2026 está parcial: as medidas anuais de 2026 são refeitas em janeiro de 2027.

| Fonte | Início | Fim | Usada em | Meses sem imagem | Meses incompletos |
|---|---|---|---|---|---|
| SAB (SAB_V1, sem a previsão) | 1961-01-01 | 2026-11-30 | todas | — | 0 |
| ERA5-Land diário | 1950-01-02 | 2026-11-30 | base de 2026; T e U | — | 1: 1950-01 (30) |
| ERA5-Land por hora | 1950-01-01 | 2026-12-01 | janela do dia (D20) | — | 2: 1950-01 (743); 2026-12 (8) |
| GLDAS 2.0 (Noah, 3 h) | 1948-01-01 | 2014-12-31 | umidade e temperatura do solo (U, S) | — | 1: 1948-01 (247) |
| GLDAS 2.1 (Noah, 3 h) | 2000-01-01 | 2026-11-16 | umidade e temperatura do solo (U, S) | — | 2: 2000-01 (247); 2026-11 (128) |
| SMAP L3 (SPL3SMP_E) | 2015-03-31 | 2026-12-04 | umidade volumétrica do solo (U) | — | 14: 2015-03 (1); 2015-05 (30); 2015-12 (30); 2016-05 (30); 2016-09 (29); 2019-06 (19) … |
| SMAP L4 (SPL4SMGP, 3 h) | 2015-03-31 | 2026-12-04 | umidade volumétrica do solo (U) | — | 2: 2015-03 (8); 2026-12 (32) |
| MODIS MOD11A2 (8 dias) | 2000-02-18 | 2026-11-17 | temperatura da folha (S) | — | 0 |
| MODIS MOD16A2GF (8 dias) | 2000-01-01 | 2025-12-27 | evapotranspiração real (T4) | — | 0 |
| CHIRPS diário | 1981-01-01 | 2026-09-30 | precipitação (D23 emenda 1) | — | 0 |
| PERSIANN-CDR | 1983-01-01 | 2026-07-31 | precipitação (D23 emenda 1) | — | 1: 2021-07 (30) |
| IMERG V07 (meia hora) | 1998-01-01 | 2026-12-06 | precipitação (D23 emenda 1) | — | 2: 2026-11 (1425); 2026-12 (247) |
| BR-DWGD (Xavier) | 1961-01-01 | 2025-12-31 | base do SAB 1961–2025 | — | 0 |
| INMET automáticas (ZIPs anuais, Drive) | 2000 | 2026 (parcial até o último ZIP) | M1 e P1 (todas as variáveis medidas) | — | 0 |
