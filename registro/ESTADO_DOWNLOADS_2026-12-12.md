# Estado dos downloads das redes do SAB_V2 (12/12/2026, 09h25 de Brasília)

Guia com links e comandos: `PASSO_A_PASSO_DOWNLOADS_2026-12-12.md`. Arquivos brutos ficam no Drive, pasta
**SAB INMET** (conta Gmail do Adão, compartilhada com a conta da UTFPR), uma subpasta por fonte. Nada de chaves ou senhas
aqui nem na conversa.

| Fonte | Estado | Onde / próximo passo |
|---|---|---|
| INMET e ANA (histórico) | guardados de vez | Release `pacotes-2026-12-11`; não vencem em janeiro |
| INMET automáticas 2026 até 30/11 | **subido** e conferido (90.261.887 bytes, 12/12 08h55) | SAB INMET, `2026 até 30-11-2026.zip`; o de 31/10 foi restaurado da lixeira e mantido. Trocar o id no código (d24, d10) pede "pode" na conversa do SAB |
| BR-DWGD, dados das estações (Xavier, UFES) | **subido** e conferido: 7 arquivos (pr.npz 1,35 GB; Tmax, Tmin, RH, u2, Rs 100–113 MB; README) | SAB INMET/brdwgd. Arrays `data` (dia × estação), `lat_lon_alt`, `ID`; 01/01/1961–31/12/2025; citar Xavier et al. 2022, doi 10.1002/joc.7731 |
| GHCN-Daily (NOAA) | **baixando** no notebook (5.989 arquivos BR; ~1.000 às 09h05) | subir Downloads\ghcnd em SAB INMET/ghcnd |
| GHCNh (NOAA, horário) | **baixando** (1.225 estações BR) | conferir tamanho > 0; subir em SAB INMET/ghcnh |
| SONDA (INPE) | comando enviado 09h19 | subir em SAB INMET/sonda |
| BSRN (PANGAEA) | falta; pede conta do PANGAEA (do Adão) | SAB INMET/bsrn, **só no Drive** (redistribuição proibida) |
| Torres de fluxo LBA v2 (ORNL DAAC 1842) | falta; provável conta Earthdata | SAB INMET/fluxo |
| REDEMET (METAR, API) | falta, por último; pede chave | só se o GHCNh faltar aeroporto; chave vai como segredo do GitHub |
| Agritempo, Simepar | **abandonados** pelo Adão em 12/12 09h22 | — |
| Cemaden | pedido aberto (protocolo 01217.009278/2026-17) | resposta até 21/12/2026 |

Quem retomar: para cada "subi X", conferir no Drive (nome, tamanho, data) e atualizar esta tabela.
