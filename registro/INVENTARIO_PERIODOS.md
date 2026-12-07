# Inventário dos períodos de cada fonte (07/12/2026 18:08, Brasília)

Gerado por `rotinas/conferencia/inventario_periodos.py` (emenda 12 do D37; só leitura do Earth Engine). Regra: cada variável usa o máximo de dados da própria fonte, sem corte comum; mês sem imagem fica de fora em silêncio e aparece aqui. 2026 está parcial: as medidas anuais de 2026 são refeitas em janeiro de 2027.

| Fonte | Início | Fim | Usada em | Meses sem imagem | Meses incompletos |
|---|---|---|---|---|---|
| SAB (SAB_V1, sem a previsão) | — | — | todas | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| ERA5-Land diário | — | — | base de 2026; T e U | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| ERA5-Land por hora | — | — | janela do dia (D20) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| GLDAS 2.0 (Noah, 3 h) | — | — | umidade e temperatura do solo (U, S) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| GLDAS 2.1 (Noah, 3 h) | — | — | umidade e temperatura do solo (U, S) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| SMAP L3 (SPL3SMP_E) | — | — | umidade volumétrica do solo (U) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| SMAP L4 (SPL4SMGP, 3 h) | — | — | umidade volumétrica do solo (U) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| MODIS MOD11A2 (8 dias) | — | — | temperatura da folha (S) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| MODIS MOD16A2GF (8 dias) | — | — | evapotranspiração real (T4) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| CHIRPS diário | — | — | precipitação (D23 emenda 1) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| PERSIANN-CDR | — | — | precipitação (D23 emenda 1) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| IMERG V07 (meia hora) | — | — | precipitação (D23 emenda 1) | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| BR-DWGD (Xavier) | — | — | base do SAB 1961–2025 | não respondeu: List.map: A mapped algorithm must take one argument. | — |
| INMET automáticas (ZIPs anuais, Drive) | 2000 | 2026 (parcial até o último ZIP) | M1 e P1 (todas as variáveis medidas) | — | 0 |
