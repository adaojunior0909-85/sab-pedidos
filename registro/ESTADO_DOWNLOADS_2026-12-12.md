# Estado dos downloads das redes do SAB_V2 (12/12/2026, atualizado às 17h43 de Brasília; contagens do Drive conferidas às 15h12)

Guia com links e comandos: `PASSO_A_PASSO_DOWNLOADS_2026-12-12.md`. Arquivos brutos ficam no Drive, pasta
**SAB INMET** (conta Gmail do Adão, compartilhada com a conta da UTFPR), uma subpasta por fonte. Nada de chaves ou senhas
aqui nem na conversa.

| Fonte | Estado | Onde / próximo passo |
|---|---|---|
| INMET e ANA (histórico) | guardados de vez | Release `pacotes-2026-12-11`; não vencem em janeiro |
| INMET automáticas 2026 até 30/11 | **subido** e conferido (90.261.887 bytes, 12/12 08h55) | SAB INMET, `2026 até 30-11-2026.zip`; o de 31/10 foi restaurado da lixeira e mantido. Trocar o id no código (d24, d10) pede "pode" na conversa do SAB |
| BR-DWGD, dados das estações (Xavier, UFES) | **subido** e conferido: Drive `brdwgd/` 7 arquivos, 1,76 GB (15h12), todos com o prefixo "Cópia de" no nome (pr.npz 1,35 GB; Tmax, Tmin, RH, u2, Rs 100–113 MB; README). Arrays `data` (dia × estação), `lat_lon_alt`, `ID`; 01/01/1961–31/12/2025; citar Xavier et al. 2022, doi 10.1002/joc.7731 | SAB INMET/brdwgd; renomear tirando "Cópia de" se o código esperar o nome original |
| GHCN-Daily (NOAA) | **baixado e subido**: local 5.990 arquivos (propriedades da pasta); Drive 5.990 arquivos, 0,21 GB (script de contagem, 15h12) | SAB INMET/ghcnd (arquivos `.csv.gz` soltos; não há `ghcnd.tar.gz`) |
| GHCNh (NOAA, horário) | **baixado**: local 1.226 arquivos, 49,6 GB (propriedades da pasta). **Upload ao Drive:** 167 arquivos (4,55 GB) às 15h12; às 17h43 o painel do Drive mostrava 1127 de 1226 (restavam ~4 min); o responsável informa que terminou. **Contagem final no Drive ainda não conferida** | SAB INMET/ghcnh (arquivos `.psv` soltos); rodar de novo o script de contagem e esperar 1.226 arquivos e ~49,6 GB; conta sem limite prático de espaço (5,77 GB usados) |
| SONDA (INPE) | **baixado e subido**: local 161 arquivos (1,01 GB); Drive 161 arquivos, 1,02 GB (15h12). 21 estações (BRB 9, CAI 6, CBA 1, CGR 3, CGU 9, CMS 3, CPA 12, CTB 2, CTS 6, FLN 9, JOI 7, MDS 5, NAT 10, ORN 12, PMA 16, PTR 12, SBR 7, SLZ 8, SMS 14, SPK 5, STM 5); CBA, CTB e PTR conferidos contra o site | SAB INMET/sonda; completo |
| BSRN (PANGAEA) | **subido** (print do Drive, 13h58): `FLO_radiation_1994-07_etseq.zip` 149,4 MB; `SMS_basic_rad_2006-04_et_seq.zip` 79,3 MB; `PTR_basic_rad_2006-12_et_seq.zip` 80,9 MB | raiz da SAB INMET, **só no Drive** (redistribuição proibida). Datasets: FLO doi 10.1594/PANGAEA.974493, SMS ...987256, PTR ...987255. BRB e RLM inativas, sem endereço na tabela do PANGAEA |
| Torres de fluxo LBA v2 (ORNL DAAC 1842) | **baixado e subido** com token Earthdata (login Google, sem senha): Drive `fluxo/` 39 arquivos, 2,02 GB (15h12) = 36 `.txt` das 9 torres (BAN, CAX, FNS, K34, K67, K77, K83, PDG, RJA × 4 escalas) + 2 PDFs + `cookies.txt` | SAB INMET/fluxo, arquivos soltos (não há `fluxo.tar.gz`, não é mais necessário); **apagar o `cookies.txt` no Drive** (só o responsável); BAN/FNS/K67 e CAX/K83 têm o mesmo tamanho em bytes: hash pedido, sem resposta |
| REDEMET (METAR, API) | chave obtida e guardada pelo Adão como segredo `REDEMET_API_KEY` do repositório (12/12 13h40) | baixar exige script no repo usando o segredo; só com "pode" do Adão e regra 8 |
| NASA POWER (API) | **teste de 12/12 aprovado** (PowerShell do responsável; Brasília, Salvador e Pato Branco em 2020, e série 1981–2026 em Brasília): 16 parâmetros aceitos (`PRECTOTCORR`, `T2M_MAX`, `T2M_MIN`, `T2M_RANGE`, `T2M`, `T2MDEW`, `RH2M`, `WS2M`, `ALLSKY_SFC_SW_DWN`, `TS`, `TSOIL1`, `EVLAND`, `EVPTRNS`, `GWETTOP`, `GWETPROF`, `PS`), 366 dias e 0 ausentes em 2020; 15 completos de 01/01/1981 a 30/11/2026 (16.770 dias); **radiação solar (`ALLSKY_SFC_SW_DWN`) só desde 01/01/1984**. **Ressalvas:** vento `WS2M` em Pato Branco com média de 2020 de 0,11 m/s (Brasília 2,04 m/s, Salvador 2,22 m/s): não tratar como velocidade do vento a 2 m do SAB sem conferir com as estações; umidade do solo `GWETTOP` e `GWETPROF` em fração de 0 a 1 (unidade "1"), não em m³ m⁻³; `EVPTRNS` em MJ m⁻² d⁻¹ (o que mede, a conferir); `TSOIL1` sem profundidade informada. **Download completo ainda não feito** (687 estações automáticas do INMET, 1981–2026, até 34 parâmetros com checagem prévia, script entregue na conversa de 12/12) | baixar no notebook e subir em SAB INMET/nasa_power; regra de comparação por média na célula do POWER é proposta, ainda não gravada; o código do SAB continua lendo a API na hora (`pesquisa/testemunha_power.py`, `pesquisa/d23_bases.py`) |
| Agritempo, Simepar | **abandonados** pelo Adão em 12/12 09h22 | — |
| Cemaden | pedido registrado como aberto em 29/11 (protocolo 01217.009278/2026-17); **não aparece** em "Meus pedidos" do gov.br do Adão nem no Gmail da UTFPR | resposta até 21/12/2026; conferir o protocolo (buscar "01217.009278" no Gmail pessoal) |

Quem retomar: para cada "subi X", conferir no Drive (nome, tamanho, data) e atualizar esta tabela.

## Lista única do que falta (12/12, 17h43)
1. **GHCNh:** conferir no Drive a contagem final (1.226 arquivos, ~49,6 GB).
2. **LBA:** apagar o `cookies.txt` do Drive; hash das torres que repetem tamanho.
3. **BR-DWGD:** tirar o "Cópia de" dos nomes, se o código esperar o original (opcional).
4. **NASA POWER:** rodar o download completo, subir em SAB INMET/nasa_power, e registrar a regra de comparação por célula antes de olhar qualquer comparação.
5. **REDEMET:** só se faltar algum aeroporto no GHCNh (comparar as listas antes); baixar exige script no repositório e "pode".
6. **Cemaden:** resposta até 21/12/2026 (protocolo 01217.009278/2026-17).
7. **Trocar o id das automáticas 2026 no código** (d24, d10) pelo arquivo `2026 até 30-11-2026.zip`: pede "pode".
Abandonados: Agritempo e Simepar. Nenhuma regra muda por este registro.
