# Estado dos downloads das redes do SAB_V2 (12/12/2026, atualizado às 14h05 de Brasília)

Guia com links e comandos: `PASSO_A_PASSO_DOWNLOADS_2026-12-12.md`. Arquivos brutos ficam no Drive, pasta
**SAB INMET** (conta Gmail do Adão, compartilhada com a conta da UTFPR), uma subpasta por fonte. Nada de chaves ou senhas
aqui nem na conversa.

| Fonte | Estado | Onde / próximo passo |
|---|---|---|
| INMET e ANA (histórico) | guardados de vez | Release `pacotes-2026-12-11`; não vencem em janeiro |
| INMET automáticas 2026 até 30/11 | **subido** e conferido (90.261.887 bytes, 12/12 08h55) | SAB INMET, `2026 até 30-11-2026.zip`; o de 31/10 foi restaurado da lixeira e mantido. Trocar o id no código (d24, d10) pede "pode" na conversa do SAB |
| BR-DWGD, dados das estações (Xavier, UFES) | **subido** e conferido: 7 arquivos (pr.npz 1,35 GB; Tmax, Tmin, RH, u2, Rs 100–113 MB; README) | SAB INMET/brdwgd. Arrays `data` (dia × estação), `lat_lon_alt`, `ID`; 01/01/1961–31/12/2025; citar Xavier et al. 2022, doi 10.1002/joc.7731 |
| GHCN-Daily (NOAA) | **baixado** no notebook: 5.990 arquivos (5.989 estações BR + lista) | a subir como `ghcnd.tar.gz` em SAB INMET (`tar -czf ghcnd.tar.gz ghcnd`); a pasta ghcnd parcial do Drive vem do envio de pasta cancelado |
| GHCNh (NOAA, horário) | **baixando** às 13h43 (1.225 estações BR; esperado 1.226 arquivos com a lista) | quando voltar o prompt, contar `.psv`, ver se houve linha "falhou", subir como `ghcnh.tar.gz` em SAB INMET |
| SONDA (INPE) | **baixado**: 161 ZIPs anuais, 21 estações (BRB 9, CAI 6, CBA 1, CGR 3, CGU 9, CMS 3, CPA 12, CTB 2, CTS 6, FLN 9, JOI 7, MDS 5, NAT 10, ORN 12, PMA 16, PTR 12, SBR 7, SLZ 8, SMS 14, SPK 5, STM 5); CBA, CTB e PTR conferidos contra o site | **subindo** às 13h41 em SAB INMET/sonda; conferir 161 no Drive |
| BSRN (PANGAEA) | **subido** (print do Drive, 13h58): `FLO_radiation_1994-07_etseq.zip` 149,4 MB; `SMS_basic_rad_2006-04_et_seq.zip` 79,3 MB; `PTR_basic_rad_2006-12_et_seq.zip` 80,9 MB | raiz da SAB INMET, **só no Drive** (redistribuição proibida). Datasets: FLO doi 10.1594/PANGAEA.974493, SMS ...987256, PTR ...987255. BRB e RLM inativas, sem endereço na tabela do PANGAEA |
| Torres de fluxo LBA v2 (ORNL DAAC 1842) | **baixado** com token Earthdata (login Google, sem senha; `curl.exe -H "Authorization: Bearer ..."`): 36 arquivos (9 torres BAN, CAX, FNS, K34, K67, K77, K83, PDG, RJA × 4 escalas) + 2 PDFs | apagar cookies.txt, refazer `fluxo.tar.gz` (deve listar 39 itens) e subir; o primeiro tar.gz estava incompleto. BAN/FNS/K67 e CAX/K83 têm o mesmo tamanho: hash pedido, sem resposta |
| REDEMET (METAR, API) | chave obtida e guardada pelo Adão como segredo `REDEMET_API_KEY` do repositório (12/12 13h40) | baixar exige script no repo usando o segredo; só com "pode" do Adão e regra 8 |
| NASA POWER | sem download: o código busca na API oficial na hora (`pesquisa/testemunha_power.py`, `pesquisa/d23_bases.py`) | — |
| Agritempo, Simepar | **abandonados** pelo Adão em 12/12 09h22 | — |
| Cemaden | pedido registrado como aberto em 29/11 (protocolo 01217.009278/2026-17); **não aparece** em "Meus pedidos" do gov.br do Adão nem no Gmail da UTFPR | resposta até 21/12/2026; conferir o protocolo (buscar "01217.009278" no Gmail pessoal) |

Quem retomar: para cada "subi X", conferir no Drive (nome, tamanho, data) e atualizar esta tabela.
