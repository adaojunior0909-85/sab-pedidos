# Fontes de dados do SAB: o que é, onde baixar, como baixar e o que trocar se o link mudar

Atualizado em 09/12/2026, ~07h (Brasília), a pedido do responsável: "Deixe tudo registrado as fontes, links, passo a
passo e tudo mais no GitHub assim não precisa fazer nova busca, somente corrigir se mudar link dos dados".

**Como usar:** antes de procurar qualquer dado, leia a fonte aqui.
- Se o link ou o arquivo mudou, troque só o que a coluna "Se mudar" indica e escreva a data da troca neste arquivo.
- Origem, data e SHA-256 de cada arquivo baixado ficam em `pesquisa/rastro/` (`FONTES.md` e `manifesto_*.jsonl`).
- Onde cada dado fica guardado (repositório, Releases, artefatos): `registro/MAPA_DOS_DADOS.md`.
- Credencial nunca vai para arquivo nem para a conversa: a do Earth Engine fica só no segredo `EE_CREDENCIAL` do GitHub.

---

## 1. Quadro geral

| Fonte | Variáveis | Período que temos | Como chega | Onde fica guardado | Código que lê | Se mudar |
|---|---|---|---|---|---|---|
| **INMET automáticas** (ZIP anual do portal) | todas (precipitação, temperatura máxima e mínima do ar, umidade relativa do ar, radiação solar, velocidade do vento, ETo calculada) | 2000 a 31/10/2026 | **manual** (§2-A) → Drive "SAB INMET" | Drive + Release `bruto-inmet` | `pesquisa/chuva/d24_automaticas.py` (`IDS`, linha 29), `pesquisa/d10/d10_inmet_dados.py` (`IDS`, linha 19), `pesquisa/decisiva_d6h_dados.py` (2010–2024), `pesquisa/sab_v2/d37_m1.py` (usa os dois `IDS`) | arquivo novo no Drive = id novo: trocar o id de 2026 nos dois `IDS` (d24 e d10) e apagar o cache do ano (§4) |
| **INMET convencionais** ("BDMEP conv.zip") | precipitação, temperaturas, umidade, radiação (insolação), vento, ETo | 1961 a ~29/11/2026 (arquivo de 29/11) | **manual** (§2-B) → Drive | Drive (id `1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA`) + Release `bruto-inmet` | `pesquisa/d23_validacao_diaria.py` (`ID_ZIP`, linha 23), `pesquisa/rastro_tarefas.py` (`BDMEP_CONV`, linha 27) | trocar o id nas duas linhas e no `CLAUDE.md` (seção "Dados do Drive") |
| **ANA telemétricas** (webservice, Brasil todo) | precipitação (de 15 em 15 min ou de hora em hora → dia) | 01/01 a 30/11/2026 (V1.9 revista) | **automático**, pela fila (`v19r_baixar`) | `grandes/v19r/ana_t/*.json` (artefato) → Release `pacotes-<data>` | `pesquisa/cascata/v19r.py` (`API`, `lista_ana`, `baixar_estacao`) | trocar `API` no topo do arquivo |
| **ANA convencionais** (pluviômetros, série histórica) | precipitação diária | 1961 até o que a ANA publicou (2026 parcial, ~junho) | **automático** (D17, `HidroSerieHistorica`) | Release `pacotes-2026-12-07` (`d17_…tar.gz`, pasta `d17/postos/`) | `pesquisa/chuva/d17_postos.py`, `pesquisa/cascata/v19r.py` (`d17_postos`) | `API` em `pesquisa/decisiva_d1.py` |
| **ANA vazão** (bacias) | vazão diária → escoamento mensal | 2019–2025 (D12/D14 V4) e 2026 (D33) | **automático** (`HidroSerieHistorica`, tipoDados=3) | `grandes/d33/vazao_2026.csv` → Release | `pesquisa/escoamento/d12_d14_v4.py`, `pesquisa/escoamento/d33_parnaiba.py` | `API` no topo de cada arquivo |
| **CAMELS-BR** | vazão e contorno de 897 bacias | 1980–2018 | arquivo fixo (Zenodo, DOI permanente) | `pesquisa/dados/camels_d12/` | `pesquisa/escoamento/*` | não muda (DOI) |
| **Earth Engine** (ERA5-Land, BR-DWGD, SMAP, GLDAS, MODIS, CHIRPS, IMERG…) | ver `pesquisa/rastro/FONTES.md` | por coleção | **automático** (só leitura) | não precisa: o catálogo guarda as versões | todo `pesquisa/*` que chama `ee.` | coleção trocada de nome: trocar o identificador no código (listado em `pesquisa/rastro/FONTES.md`) |
| **CHIRPS diário** (peso das redes na V1.9 revista) | precipitação | 2026 (o que houver) | **automático** | Earth Engine | `pesquisa/cascata/v19r.py` (`CHIRPS`: tenta `UCSB-CHG/CHIRPS/DAILY`, depois as `V3`) | acrescentar o id novo na lista `CHIRPS` |
| **GLEAM 4.3a** | evapotranspiração real | 1980–2025 | **manual** (SFTP com a conta do responsável) | Release `bruto-gleam-v4.3a` | `pesquisa/sab_v2/gleam_sonda.py` e o T5 do D37 | anotar a versão nova aqui antes de usar |
| **RONI (NOAA CPC)** | índice do El Niño | mensal, até o mês passado | **automático** (`rotina_roni.yml`, dia 11) | `pesquisa/dados/roni_cpc.csv` | `pesquisa/sab_pedido.py` (`serie_roni`) | URL: https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt |
| **NASA POWER** | radiação, vento (comparação) | — | **automático** (API) | `pesquisa/resultados_power/` | `pesquisa/testemunha_power.py` | https://power.larc.nasa.gov/api/ |
| **MODIS pelo AppEEARS** | temperatura de superfície | — | **automático** (login no segredo do GitHub) | Release `pacotes-<data>` | `pesquisa/resolucao_appeears.py` | https://appeears.earthdatacloud.nasa.gov/api |
| **CEMADEN** | precipitação (pluviômetros automáticos) | — | **pedido feito** pelo Informa.BR (protocolo 01217.009278/2026-17) | — | — | conferir a resposta em 21/12 (tarefa agendada) **[Nota de 24/12/2026: os dados foram baixados pela PED em 22 e 23/12 e estão no Drive; ver a §8]** |
| **Simepar** (Paraná) | precipitação, estações | — | **sem acesso aberto conhecido**: pedido a fazer (§2-D) | — | — | — |

---

## 2. Passo a passo dos downloads manuais (clique a clique)

### 2-A. INMET, estações automáticas (ZIP do ano)
1. Abra **https://portal.inmet.gov.br/dadoshistoricos**.
2. Desça a página até a lista "ANO 20XX (AUTOMÁTICA)" e toque em **"ANO 2026 (AUTOMÁTICA)"**. Baixa um `.zip` (~100 MB).
   - O INMET atualiza o ZIP do ano corrente uma vez por mês: o de dezembro traz até o fim de novembro.
3. Abra o **Google Drive** → pasta **"SAB INMET"** → **Novo** → **Upload de arquivo** → escolha o `.zip`.
4. Renomeie para o padrão **`2026 ate DD-MM-2026.zip`** (a data do último dia que o arquivo traz), como o atual
   "2026 ate 31-10-2026.zip". Não apague o antigo.
5. Avise na conversa: "subi o INMET 2026". O Claude:
   - pega o id novo pelo conector do Drive;
   - troca o id de 2026 em `pesquisa/chuva/d24_automaticas.py` e `pesquisa/d10/d10_inmet_dados.py`;
   - apaga o cache de 2026 (§4);
   - guarda a cópia na Release `bruto-inmet` com o SHA-256 em `pesquisa/rastro/manifesto_inmet.jsonl`.
   Tudo isso com o "pode" do responsável.

### 2-B. INMET, estações convencionais (BDMEP)
1. Abra **https://bdmep.inmet.gov.br/**.
2. No formulário, escolha **diário**, **estações convencionais**, **todas as estações** e **todas as variáveis**.
   Ponha o período **01/01/1961 a 30/11/2026** (o arquivo inteiro, para substituir o atual), o formato **CSV** e o
   seu e-mail. Toque em **Enviar**.
3. O INMET manda por e-mail um link para baixar o `.zip`. Baixe.
4. Suba no Drive, pasta **"SAB INMET"**, com o nome **`BDMEP conv ate DD-MM-2026.zip`**. Não apague o antigo.
5. Avise na conversa. O Claude troca o id em `pesquisa/d23_validacao_diaria.py`, `pesquisa/rastro_tarefas.py` e
   `CLAUDE.md`, e apaga o cache do D23 (§4), com o "pode".

### 2-C. GLEAM (quando sair versão nova)
- Pelo SFTP da Universidade de Gent (`aether.ugent.be`, porta 2225), com o usuário e a senha que o GLEAM manda por
  e-mail ao responsável. A senha **não** vai para o repositório. A versão em uso é a 4.3a; versão nova pede emenda.

### 2-D. Simepar e redes estaduais (pedido, sem contornar bloqueio)
- O Simepar não tem download aberto de séries.
- Pedido formal: site **https://www.simepar.br** → **Contato** (ou e-mail institucional), dizendo:
  - finalidade: pesquisa da UTFPR Pato Branco;
  - pedido: precipitação diária de 2026 das estações automáticas do Paraná, em CSV;
  - compromisso: citação da fonte.
- Ou pela mesma plataforma usada com o CEMADEN (Informa.BR, pedido de acesso à informação).
- Quando chegar, sobe no Drive (pasta "SAB INMET" ou uma pasta nova "SAB redes estaduais") e entra numa emenda nova.

---

## 3. Serviço da ANA: o que já se sabe (não precisa testar de novo)

- **Endereço:** `https://telemetriaws1.ana.gov.br/ServiceANA.asmx`. Não precisa de login.
- **Lista das telemétricas ativas:** `ListaEstacoesTelemetricas?statusEstacoes=0&origem=`.
  - Em 09/12/2026: 5.527 estações, das quais 5.208 com estado e coordenadas no Brasil.
  - Origens: Setor Elétrico 2.919, RHN 1.590, Açudes do Semiárido 628, CotaOnline 237, outras.
  - Campos: `CodEstacao`, `NomeEstacao`, `Municipio-UF`, `Latitude`, `Longitude`, `Altitude`, `Origem`, `Operadora`.
- **Dados telemétricos:** `DadosHidrometeorologicos?codEstacao=<código>&dataInicio=DD/MM/AAAA&dataFim=DD/MM/AAAA`.
  - **O código vai SEM os zeros à esquerda.** Com eles a resposta é "Sem dados para esta estação…"; conferido em
    09/12 com 00047008, 02251081 e outras.
  - Um ano inteiro sai numa consulta, em 2 a 3 s por estação.
  - Campos: `DataHora`, `Chuva` (mm no intervalo), `Nivel`, `Vazao`.
  - Dia válido: ≥ 22 horas com dado (regra do D32).
- **Série histórica (convencionais, consistida ou bruta):**
  `HidroSerieHistorica?codEstacao=<código>&dataInicio=…&dataFim=…&tipoDados=2` (2 = precipitação; 3 = vazão)
  `&nivelConsistencia=`. Os dados de 2026 chegam com meses de atraso.
- **Inventário antigo** (`HidroInventario`): muitos códigos dão "Sem dados". Para estações ativas, use a lista acima.
- **Ritmo:** 4 consultas ao mesmo tempo, no máximo; 40 sem resposta seguidas = serviço fora: parar e tentar na
  rodada seguinte (já está no código).
  **[Nota de 01/01/2027, nº 576: exceção só para a ida dos 4.195 postos convencionais: 1 consulta por vez junto das 4 das telemétricas (5 no total), parando com 10 sem resposta seguidas ou mais de 5% de falhas.]**

## 4. Depois de trocar um arquivo de fonte: apagar o cache certo

| Fonte trocada | Cache a apagar (na fila, com o "pode") |
|---|---|
| INMET automáticas 2026 | `grandes/d24/estacoes/2026.csv.gz` e `grandes/d37_m1/estacoes/2026.csv.gz`. Ficam nos artefatos `grandes-*`: a tarefa que refaz precisa rodar com o cache apagado. |
| BDMEP | o cache diário do D23 em `grandes/d23/` (estações) |
| ANA telemétricas (dados novos depois de 30/11) | `grandes/v19r/ana_t/` (rodar `v19r_baixar` de novo; o corte da emenda 12 é 30/11) |

## 5. Corte e homogeneidade (emenda 12 do D35)
- Toda análise da V1.9 revista usa dados só até **30/11/2026**.
- `pesquisa/resultados_cascata/V19R_DADOS.md` registra o SHA-256 do arquivo congelado de cada rede.
- Dado novo que chegar depois (INMET de novembro, Simepar, CEMADEN) entra numa **rodada nova**, pela mesma regra, com o
  SHA-256 novo. Nunca se mistura com a rodada já feita.

## 7. Ids dos arquivos no Drive (pasta "SAB INMET"; baixar com `curl -L "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`)

| Arquivo | Id |
|---|---|
| BDMEP conv.zip (convencionais, 1961–2026, arquivo de 29/11) | `1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA` |
| INMET automáticas 2000 | `1RhPrmTnUrCiYbIOuCGpP_qFASd71pt2y` |
| INMET automáticas 2001 | `1qSsugvmMc8ZYv2Dkaq95k28KjMyChvzZ` |
| INMET automáticas 2002 | `1GpfxKDQEoxJEBwUsZkgae9iJTRwGCc1B` |
| INMET automáticas 2003 | `1idCPsp0RNf8Jr_IagbkPKZ4tcJhRARww` |
| INMET automáticas 2004 | `1f01ftnBb_hWmXuD3SqlN5uFUxBYJALey` |
| INMET automáticas 2005 | `1jDe-L0XghvBYk1K1lijSp4sApG32jUNq` |
| INMET automáticas 2006 | `1UctBlJQ9vGrgM4kvoQ_u_rQXWxN9R5_M` |
| INMET automáticas 2007 | `1Zi7SwKc1iPp1urOpbaAsH5jf93aWTb-K` |
| INMET automáticas 2008 | `1T59G4R5IJkXzM_PyEkcnlrtGAMFOOviS` |
| INMET automáticas 2009 | `18pNcwP87HIC-qy9mBLfZ9A5Fu6sh98L4` |
| INMET automáticas 2010 | `1vaaKxdj6I3Ce_dFvupi3o1uB3lK25viJ` |
| INMET automáticas 2011 | `1ifiqhZCbbTmJIJDourJpazb0YJNJpzjf` |
| INMET automáticas 2012 | `1Qpel92fgotFaYmMF1BNVxX_LgWCbKgn4` |
| INMET automáticas 2013 | `1Y2JNBU1J6oiNfRfQY8l28Je8i1HLnfag` |
| INMET automáticas 2014 | `11Fn50CXwV-IG_VPXCPbGWUZzlD-FuGQZ` |
| INMET automáticas 2015 | `1Uoda79wG5LBlerGW107AthhFT2rI15-h` |
| INMET automáticas 2016 | `1onXl1vsA7JaTNw0HF2blRxPq_5QuMI42` |
| INMET automáticas 2017 | `1iiN5CMuFlzQGjr1bUmrdEtc-LfrlTf5L` |
| INMET automáticas 2018 | `1rvouEtDP5xyX0G77zAKRRcDZ-6r6QX-o` |
| INMET automáticas 2019 | `13e5NofhUPGjuIHP_2fL7zWZ5zV2md2pf` |
| INMET automáticas 2020 | `1X8i_RbggNL5KtiyclDOcW9a0IRt8rzt3` |
| INMET automáticas 2021 | `1d_jsnGKUuTjeEeGKQgiSC2AWjskOjH_U` |
| INMET automáticas 2022 | `1gzu8I8tStxMt84AgaFsB0w73UxGXhaMn` |
| INMET automáticas 2023 | `1UeU81c3Alk6mqV1JcDZKFkmTN_KChL3v` |
| INMET automáticas 2024 | `19vAtqmTtBq1fh6kVKk3h-DoZCIwnu1l7` |
| INMET automáticas 2025 | `1_X1Lg9TBORH1yRPJd5M3CPRgffbIKIXG` |
| INMET automáticas 2026 (2026 ate 31-10-2026.zip) | `1BmvnWwAGwUpa3qxbsp1KRdK9X25R4TZi` |
| Pasta "SAB INMET" | https://drive.google.com/drive/folders/1P65n8WJ1bsIc0G8wOxnGUbZM0mAXXB4q |

## 6. Histórico deste arquivo
- 09/12/2026 ~07h: criado (V1.9 revista; achado dos zeros à esquerda no código da ANA).

## 8. Cemaden: o que está no Drive (nota de 24/12/2026; pasta SAB INMET/CEMADEN, id `159dvFb7qJ4lifYDDTP3t0BhesicKXuU6`)

Baixado pelo responsável na Plataforma de Entrega de Dados (PED). São 7 ZIPs e 5 listas de códigos de sensor. Nenhum dado bruto entra no repositório.

| ZIP (PED_Cemaden_…) | Bytes | Id no Drive | O que se sabe |
|---|---|---|---|
| 10de04… | 2.345.690.715 | `1YqbFUxNgwlVTzZwlk_cu0dxrmtb0rA99` | **Lido inteiro em 23/12** (requisição 222822): 5.044 estações pluviométricas, de 05/01/2011 a 22/12/2026 17h30, 634.086.890 linhas; SHA-256 `6ed65a900aadaaa386df0d16ea1e925c4fabd9179b201b6cce9e221e3287eda0` (INVENTARIO_CEMADEN.txt, no Drive) |
| 752e7c… | 17.135 | `1iSpiob-PjdAE2HddEyfjXzrLinC6ryc2` | **Lido em 24/12**: só o dia 22/12/2026, de 10 estações (BA, PE, PI e RN) com vento, radiação solar, umidade e temperatura do solo; **não é histórico**; SHA-256 `0a6a6d8167b84fa5e04c52d3c15bb506299120611e1c56163800eb6fa21b9d11` |
| ebb073… | 2.345.871.560 | `1ZVX2_EkU7Q3W6tDHW0PVx5-WHH11QnHZ` | **não conferido**; o tamanho é quase o do primeiro (180.845 bytes a mais): pode ser o mesmo pedido, feito de novo |
| 8d50dc… | 299.852.469 | `10uS_LWIcpy251kfpcGWnd9unom1OmXai` | **não conferido** |
| 14a44b… | 200.148.551 | `16HUjR0cHYoIXOUF2JEGSZlw0g4PwVmhQ` | **não conferido** |
| 9a5b3a… | 193.969.958 | `12ODgv3aYmwZo5uoaDu8v05D2z-HdFvmp` | **não conferido** |
| c86977… | 113.519.693 | `1FRaz4lg6-OyPweBYiVCI1JUAAMMbFmWY` | **não conferido** |

- **Por que não conferidos:** passam do limite de 10 MB da leitura do Drive usada aqui, e a rede desta conversa não alcança o endereço de download do Drive. São 5 ZIPs grandes; pela quantidade, devem trazer as redes agrometeorológica, hidrológica, Acqua e geotécnica, mas isso é suposição até abrir. Falta saber de cada um: tipo de estação, datas e sensores.
- **Códigos dos sensores** (agro.csv, hidro.csv, acqua.csv, geo.csv e pluvi.csv, lidos em 24/12): 10 = precipitação (a lista escreve "Chuva") e 240 = intensidade da precipitação, nas cinco; 60 = temperatura do ar; 90 = umidade relativa do ar; 180 e 190 = velocidade e direção do vento; 210 = radiação solar; 280 = saldo de radiação; 290 a 320 = temperatura do solo, níveis 1 a 4; 330 a 360, 610 e 620 = umidade do solo, níveis 1 a 6; 20 = nível do rio; 600 = precipitação acumulada diária. O 250, que aparece em 57.510 linhas da requisição 222822, não está em nenhuma das listas.
- **Uso:** só em rodada futura do D39 (§5). Não entra na primeira rodada, que segue a lista congelada.

**Nota de 24/12/2026 (nº 418): os 7 ZIPs estão conferidos; a coluna "não conferido" da tabela acima ficou velha.** O responsável rodou a conferência no computador dele, no PowerShell, só leitura; os dois inventários (INVENTARIO_CEMADEN_2.txt e INVENTARIO_CEMADEN_GEO.txt) ficam fora do repositório.

| ZIP | Rede | Estações | Linhas | Período (hora como está no arquivo) | SHA-256 |
|---|---|---|---|---|---|
| 10de049f… | pluviométrica | 5.044 | 634.086.890 | 05/01/2011 a 22/12/2026 17h30 | `6ed65a900aadaaa386df0d16ea1e925c4fabd9179b201b6cce9e221e3287eda0` |
| ebb07393… | pluviométrica, com as mesmas contagens por UF e por ano do anterior; vai 6h20 mais longe no dia 22/12 | 5.044 | 634.143.253 | 05/01/2011 a 22/12/2026 23h50 | `743db78191df6caf7f0485b620e2489ecdc66ac266fe9e40011a2a43f9eea730` |
| c869778a… | agrometeorológica | 74 | 21.807.849 | 23/11/2014 18h00 a 22/12/2026 23h00 | `ce97b698e0c53f431b948c4e596f4e3055cdc732f49026c718d6ede97ba8dce1` |
| 14a44bd6… | hidrológica | 136 | 42.703.188 | 14/08/2014 16h00 a 22/12/2026 23h50 | `1dfd2ebedef0874e5b9f03b233b14b3a0045a815b415d1dd606caf6136023996` |
| 8d50dc0e… | Acqua | 441 | 74.147.719 | 23/10/2014 19h00 a 22/12/2026 23h20 | `56190e7820d68d5f456b0b1215a42344763f7905b489d686a781328311df0558` |
| 9a5b3a8f… | geotécnica | 104 | 24.741.072 | 15/05/2019 a 22/12/2026 | `45c9f8ec9d43c817c9d4e0e9503121f89e7807b7fa114901650c4a1830d734b0` |
| 752e7c73… | agrometeorológica, um dia só | 10 | não lidas | 22/12/2026 | `0a6a6d8167b84fa5e04c52d3c15bb506299120611e1c56163800eb6fa21b9d11` |

- **752e7c73…** traz só 10 arquivos de estações agrometeorológicas do dia 22/12/2026; não é histórico.
- **Geotécnica (9a5b3a8f…):** 104 arquivos, um por estação (BA 15, PE 13, RJ 25, RS 5, SC 11, SP 35), com precipitação, precipitação acumulada e umidade do solo em 6 níveis; o ausente é −999 (o valor que o script da conferência tratou como vazio); a precipitação está preenchida em 4.373.988 das 24.741.072 linhas (18%).
- **Soma das redes:** 5.799 estações com dado, contra 5.803 nos cadastros, segundo a conversa de 23/12 (número não refeito aqui).
- **Uso:** segue o mesmo: só em rodada futura do D39. Não falta baixar nem conferir nada.
