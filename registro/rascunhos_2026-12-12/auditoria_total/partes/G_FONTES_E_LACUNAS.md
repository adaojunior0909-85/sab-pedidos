# FRENTE G: fontes de cada variável e lacunas para a meta (SAB_V1 → SAB_V2)

Só leitura. Clones: `sab-pedidos` ramo `validacoes-2` HEAD 4cadc24, mais `origin/validacoes-2` com fad49ac6 (rascunho
da emenda 3 do D39, auditado) e fdd6bed4 (emenda 5 do D38), lidos por `git show`; `sab-motor` `main` dc37e5e.
Citações "arquivo:linha" foram abertas com `sed -n`/`grep -n` nesta frente. Linhas do D38 com "e5" são da versão
de `origin/validacoes-2` (emenda 5, cabeçalho em :314).

## 0. Critério e leituras da frase do responsável

Frase (12/12 00h30): "quero fazer toda base histórica e ano atual, mas somente a previsão com identidade própria minha
e com o maior rigor estatístico e literário possível, é melhor com tudo já temos no mercado".

- **(a)** tudo próprio, inclusive a previsão; **(b)** histórico e ano atual próprios, previsão própria também. Como
  escritas pelo coordenador, (a) e (b) dizem a mesma coisa e dão **a mesma tabela**.
- **(c) leitura literal** (acrescentada por esta frente): "fazer toda a base histórica e o ano atual" (pode ser com o
  melhor do mercado) "mas somente a previsão com identidade própria". Nessa leitura, as lacunas de **"ser próprio"**
  no histórico e no ano corrente caem de alto para médio; as de **"melhor que o mercado"** e todas as da previsão
  continuam como estão. A tabela marca com "(c↓)" o que muda.
- **Ambiguidade de "é melhor com tudo [o que] já temos no mercado":** "melhor *que* o mercado" (meta de benchmark)
  ou "feito *com* o mercado" (usar os produtos como insumo). As duas pedem o mesmo teste: só dá para afirmar uma ou
  outra comparando o V2 com os produtos de mercado em verdade independente (lacuna G-L2). **Pergunta ao responsável
  recomendada**, sem bloquear nada.

Legenda de gravidade: **alto** = sem fechar a lacuna não dá para dizer que o SAB é próprio ou melhor naquela variável
e período. Categorias: **[DEP]** dependência de terceiros (fato), **[LAC]** lacuna para a meta, **[FURO]** algo
fixado que contraria a literatura.

## 1. Legenda das fontes (o que cada sigla da tabela quer dizer)

| Sigla | O que é | Onde |
|---|---|---|
| V1-hist | SAB_V1 1961–2025 = BR-DWGD v_3.2.4 nas 7 variáveis do ar; solo e água do ERA5-Land "calibrado" | `registro/PERIODOS_FONTES_2026-12-07.md:13–14`; motor histórico `entrega/base_07/originais_somente_registro/O0_motor_mestre_V1_0_SAB_V1_historico.py:2` |
| V1-ano | 2026 = ERA5-Land DAILY_AGGR calibrado contra médias mensais BR-DWGD × ERA5 1986–2025 (motor V1.7/V1.8) | `PERIODOS:15`; `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py:169, 792–873`; `O2_climatologia_SICSB_1986_2025.py:66–69` |
| V1-prev | GFS 0,25° 00Z, +15 d, matriz por prazo (média e variância) contra o BR-DWGD 2021–2025, só GFS v16 | `PERIODOS:16`; motor `:170, :215, :258, :277`; `entrega/base_07/03_matriz_gfs_v2_1.py:2, 19, 90–99` |
| CAL-P | P multiplicativa por mês + teto 1,5 × máx. BR-DWGD | motor `:290, :827` |
| CAL-ar | Tmax/Tmin aditivas (`:840–841`), UR por EQM (`:831`, asset `:173`), u2 multiplicativa sobre média vetorial × 0,748 (`:812–813, :831–838`), Rs multiplicativa ≤ Rso (`:839`) | motor |
| CAL-solo | θ e escoamento × fator SMAP L4/ERA5 2015–2025 (`:171, :853–872`); o fator do escoamento usa overland_runoff_flux e baseflow_flux do SMAP L4 | motor; `O4_solo_SICSB_SOLO_2015_2025.py:53–57, 69–71`; `O0:153–167` |
| BRUTO | ETr, T (banda trocada), Ts (soil_temperature_level_1), Tsup (skin) do ERA5-Land sem calibração | motor `:845–851`; `O0:185–188` |
| LIM | ETr ≤ ETo e T ≤ ETr | motor `:771–776`; `O0:217–222` |
| BALDE | previsão de solo/água: balde SCS-CN com P e ETo do GFS calibrado | motor `:1230–1257` (CN `:1239`, ETr `:1246`); Ts/Tsup mascaradas `:1258–1259` |
| A2 | correções "decididas" do V2: P V1.8 (`:75`), F2w (`:76`), X7reg (`:77`), Rs N × 0,941 (`:79`), u2 NE × 0,825 (`:80`), ETo N × 0,928 / NE × 0,923 (`:81`), ETr ≤ ETo em 2026 e T2 (`:82`), E3 (`:83`), R2 (`:84`), M2r/M7reg (`:85`), U0b (`:86`) | `registro/SAB_V2_DECISOES.md:72–86` |
| D39-f1 | grade própria das estações, fase 1, 8 bandas (P, Tmax, Tmin, UR, Rs, u2, ETo, DPV); IDW/ADW de referência e concorrentes (krigagem com covariáveis incl. ERA5-Land e satélite, anomalia, altitude, P em duas etapas); comparação **só com o BR-DWGD**; refazer todo ano | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:21–29, 110–115, 121, 140–148`; emenda 2 `:196–201` |
| D39-fora | fora da emenda 2: previsão; itens 3, 4, 6 e 7 da e4 do D38; E3 com P própria | D39 `:214–217` |
| D38-e5 | ar do histórico passa à grade do D39 (`:391–395`); verdade independente = ISD/GSOD, SONDA/LABREN/BSRN, estaduais, Agritempo (`:396–401`), downloads 403 (`:411–414`); P e vento sobre o BR-DWGD seguem decisão própria (`:418–419`); calibração de 2026 contra o BR-DWGD fora da emenda (`:321–322`) | `origin/validacoes-2:pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` |
| D40 | rascunho: Noah-MP v5 para as 8 bandas de solo e água, 1961–2026 (`:32–42, :58–60`); reservas VIC 5 e ERA5-Land calibrado (`:70–74`); forçante só da fase 1, sem reanálise nem satélite (`:76–108`, `:96`); mapas de terceiros (`:109–123`), **"2026 repete 2025"** (`:118`); T sem referência independente (`:168–170`); θ por CEMADEN/SMAP (`:171–177`); Ts/Tsup (`:178–181`); ETr > ETo pede decisão (`:182–184`); SMAP L4, GLEAM, MOD16, GLDAS, MERRA-2 excluídos da decisão (`:185–190`) | `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md` |
| D37 | prev. no V2: X7reg sobre o GFS; M2r, T2, U0b nos dias previstos; ≥ 30 emissões (`:100–105`); e3 prioridade BR-DWGD > ERA5-Land > GFS (`:168–187`); e4 previsão: ganho sobre climatologia SAB 1991–2020 e persistência (`:214–216`) | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` |
| D23 | comparação descritiva, dentro da amostra, 626 convencionais, só P/Tmax/Tmin/Rs, contra ERA5-Land, CHIRPS, PERSIANN, IMERG, GLDAS, POWER | `pesquisa/PROTOCOLO_D23_VALIDACAO_DIARIA_MENSAL.md:27–50`; `pesquisa/resultados_d23/BASES.md` |

## 2. Tabela variável × período

Nomes curtos de `registro/PADRAO_NOMES_SAB_V2.md:123–144`. "Fixado?" = o teste contra o produto de mercado está em
protocolo com linha. Referências [Rn] na seção 7.

### 2.1 Precipitação — `pr`

| Período | (1) Hoje no V1 | (2) Decidido para o V2 | (3) Ainda de terceiros | (4) Falta para próprio e melhor | (5) Benchmark de mercado / fixado? |
|---|---|---|---|---|---|
| Histórico 1961–2025 | BR-DWGD v_3.2.4 (`PERIODOS:13`) | D39-f1 na grade própria (`D39:196–201`), mas a relação com C0–C3 sobre o BR-DWGD segue "decisão própria" (`D38-e5:418–419`; `D39:214–217`). Duas vias em paralelo = F-A6 | Se o D39 piorar, fica o BR-DWGD (`D39:130–138`); rede menor que a do autor, ~9 mil × 15.116 (`D39:151–152`); covariável ERA5-Land/satélite na krigagem (`D39:110–115`, `:172–184`) | Decidir a via (F-A6); QC Durre [R9] (já citado em `D39:99`); homogeneização WMO-1245 [R10] (D39 usa Pettitt/SNHT `:101–103`); ensemble de incerteza [R11][R12]; validação por rede guardada + blocos (já em `D39:116–120`) | MSWEP [R5], CHIRPS [R4], MERGE/CPTEC [R6] (1998–), IMERG, BR-DWGD [R1][R2]. **Fixado só o BR-DWGD** (`D39:121`). Os outros: só o D23, descritivo e dentro da amostra |
| Ano corrente 2026 → 2027 | ERA5-Land × fator mensal + teto 1,5 (motor `:806, :827, :290`) | A2:75–77 (V1.8, F2w, X7reg); D37 e3 põe BR-DWGD > ERA5 > GFS (`:168–187`), D39 §6 troca anual (`:140–148`): sem regra única = F-A4; calibração de 2026 fora da e5 (`D38-e5:321–322`); B10 troca desligada (`SAB_V2_DECISOES:175`) | Forçante ERA5-Land; fator e teto treinados no BR-DWGD; F2w usa produto de satélite/estação do dia (A2:76) | Grade de estações em tempo quase real (INMET automáticas, ANA telemétricas) com fusão satélite à maneira do MERGE [R6] — **nenhum protocolo** (G-L3) | D23: em 2026 o SAB fica **atrás** do CHIRPS (r diário 0,42 × 0,45; mensal 0,83 × 0,93) e do ERA5 (0,45 × 0,46) (`BASES.md:14–15, 22`). Benchmark contra MERGE/IMERG Late/CHIRPS-prelim **não fixado** |
| Previsão 15 d | GFS × matriz por prazo (`:1188`) | X7reg sobre o GFS (`D37:100–102`); F2w não existe na previsão | GFS (modelo único, v16 na matriz) | Protocolo próprio (F-A7): conjunto (GEFS [R19], ECMWF ENS), pós-processamento probabilístico (EMOS/CSGD [R16][R17]), CRPS [R15], diagrama de confiabilidade, Brier por limiar | **Só climatologia e persistência** (`D37:214–216`). GFS bruto, ECMWF e GEFS **não fixados** |

### 2.2 Tmax, Tmin e amplitude — `tasmax`, `tasmin`, `dtr`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | BR-DWGD (`PERIODOS:13`); `dtr` derivado | Grade própria D39 (`D38-e5:391–395`); BR-DWGD provisório até o B14 e reserva | Verdade independente depende de ISD/GSOD etc. com 403 (`D38-e5:411–414`); sem ela, decide a validação cruzada (`:407–410`) | Baixar e travar a rede independente antes de rodar (G-L5); ensemble [R11][R12]; homogeneização [R10] | BR-DWGD (fixado, `D39:121`); ERA5-Land [R3] **não fixado** |
| Ano corrente | ERA5-Land + aditiva mensal (motor `:840–841`) | Sem decisão própria (F-A4) | ERA5-Land; climatologia do BR-DWGD | Grade de estações em tempo quase real (G-L3) | D23 2026: SAB r 0,93 × ERA5 0,90 (Tmax) (`BASES.md:61`); não fixado |
| Previsão | GFS por variância, meia-amplitude (motor `:1189–1200`) | Matriz GFS (pendência 4, `PADRAO:81–89`) | GFS | Como em `pr` | Só clima/persistência (`D37:214–216`) |

### 2.3 Umidade relativa — `hurs`; DPV — `vpd`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | UR do BR-DWGD; DPV calculado das Tmax/Tmin/UR do BR-DWGD com es 17,625 (`sab_pedido.py:1020–1035`) | Grade própria D39 (`D38-e5:391–395`); UR "como cada rede mede" no rascunho e3 (`RASCUNHO_EMENDA3_D39.md:18–43`) | Pendências 2 e 5 (UR e equação de es) (`PADRAO:81–89`) | Rede independente (G-L5) | BR-DWGD (fixado); ERA5-Land não |
| Ano corrente | UR pelo ponto de orvalho do ERA5-Land + EQM (motor `:819–821, :831`); DPV `:842–843` | F-A4 | ERA5-Land; EQM treinado no BR-DWGD | G-L3 | D23 não cobre UR; `RESULTADOS.md` dá −3,4 pontos em 2026 |
| Previsão | GFS + matriz (`:1203–1209`) | Matriz | GFS | Como em `pr` | Clima/persistência |

### 2.4 Vento a 2 m — `u2`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | BR-DWGD | Contraditório: grade própria (`D38-e5:391`) × "decisão própria" (`:418–419`) = F-A5 | Conversão × 0,748 de 10 m para 2 m (rascunho e3); u2 NE × 0,825 (A2:80) | Fechar F-A5; rede independente | BR-DWGD (fixado); ERA5-Land não |
| Ano corrente | |média vetorial| × 0,748 × fator mensal (motor `:812–813, :831–838`) | A2:80 (NE × 0,825) | ERA5-Land; fator do BR-DWGD | G-L3 | `RESULTADOS.md` 2026: +22,7%; não fixado |
| Previsão | GFS × 0,748 + matriz (`:1163, :1202`) | Matriz | GFS | Como em `pr` | Clima/persistência |

### 2.5 Radiação solar — `rsds`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | BR-DWGD | Grade própria D39 (Angström, `D39:105–106`) | Angström precisa de insolação; verdade SONDA/LABREN/BSRN bloqueada (`D38-e5:411–414`) | Rede de piranômetros independente; satélite como concorrente (`D39:172–184`) | BR-DWGD (fixado); ERA5-Land, POWER, produtos de satélite não |
| Ano corrente | ERA5-Land × fator ≤ Rso (motor `:815–816, :839`) | A2:79 Rs N × 0,941 (E-A4; λ 0 em `V18E_DECISAO.json`; a V1.8 gravada não tem o fator, `SAB_VERSOES:249–259`) | ERA5-Land | G-L3 | D23 2026: SAB r 0,83 × ERA5 0,83 (`BASES.md:123`); não fixado |
| Previsão | GFS + matriz | Matriz | GFS | Como em `pr` | Clima/persistência |

### 2.6 ETo — `eto`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | PM FAO-56 das variáveis BR-DWGD (motor `:738`) | Grade própria D39 (8ª banda) | As das entradas | As das entradas | BR-DWGD; EVAonline (ajustado ao BR-DWGD, `EVAONLINE.md`); não fixado além do BR-DWGD |
| Ano corrente | PM das entradas calibradas (`:842`) | A2:81 ETo N × 0,928, NE × 0,923 | ERA5-Land | G-L3 | Não fixado |
| Previsão | PM das entradas GFS calibradas | Matriz | GFS | Previsão probabilística da ETo a partir do conjunto | Clima/persistência |

### 2.7 ET real — `evspsbl`; transpiração — `tran`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land bruto (`O0:185–188`), T pela banda trocada evaporation_from_bare_soil_sum (`PADRAO:62–74`; D-06); LIM ETr ≤ ETo e T ≤ ETr (`O0:217–222`) | Fase 2 D40 (Noah-MP), **rascunho** (F-M10); até lá ERA5-Land calibrado (`D39:202–208`) | ERA5-Land; no D40 forçante da fase 1 + mapas de terceiros (`D40:109–123`) | **[FURO G-F1]** ETr ≤ ETo; T sem referência independente, decisão (a)/(b) pendente (`D40:168–170`); verdade por fluxo turbulento (torres, `de Ávila 2023` [R21]) | GLEAM [R7][R8], MOD16: **excluídos da decisão** (`D40:185–190`); nenhum teste de "melhor que" fixado |
| Ano corrente | ERA5-Land bruto + LIM (motor `:845–851, :771–776`) | A2:82 ETr ≤ ETo em 2026 e T2 (T2 vetado no D38: F-A2) | ERA5-Land | D40 `:118` "2026 repete 2025" só para mapas; forçante própria do ano depende da fase 1 anual | Não fixado |
| Previsão | Balde SCS-CN (`:1246`) | T2 aplicado aos dias previstos (`D37:100–105`) | GFS | **[FURO G-F2]** | Clima/persistência |

### 2.8 Escoamento — `mrros` (Qs), `mrrob` (Qsb), `mrro` (Q)

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land × fator SMAP L4/ERA5 2015–2025 (`O0:153–167`; alvo = overland_runoff_flux e baseflow_flux do SMAP L4, `O4:69–71`) | D40 (rascunho); M2r/M7reg (A2:85); E3 Qs ≤ P (A2:83), com P própria fora do escopo (`D39:214–217`) | ERA5-Land; fator do SMAP L4 (modelo Catchment, não observação) | **[FURO G-F3]**; validação contra vazão (CAMELS-BR, `D38-e5:447–452`) com bacias guardadas | GloFAS/GLDAS/ERA5-Land contra vazão: não fixado; só M7reg contra vazão |
| Ano corrente | Idem com ERA5-Land do ano (motor `:853–872`) | A2:85 | Idem | Idem | Não fixado |
| Previsão | Balde SCS-CN (`:1230–1257`) | M2r nos dias previstos (`D37:100–105`) | GFS; CN de tabela | **[FURO G-F2]**; previsão por conjunto hidrológico | Clima/persistência; vazão ANA telemétrica para coleta (`D37:103`) |

### 2.9 Umidade do solo — `sm05` (0–5 cm), `sm100` (0–100 cm)

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land camada 1 (e 0–100) × fator SMAP L4 (`PADRAO:62–74`; `O0:153–167`) | D40 Noah-MP (rascunho); U0b (A2:86); limite θ ≤ porosidade (`PLANO:116–118`) | SMAP L4 ajustou a linha de base (`D40:185–187`); mapas de solo de terceiros (`D40:109–123`) | Verdade in situ: CEMADEN semiárido 2015–2019 a 10/20 cm (`D38-e5:427–432`) — cobre pouco espaço e só desde 2015; ISMN sem rede no Brasil | ESA CCI SM, SMAP L3/L4, ERA5-Land: **não fixados** (SMAP L4 excluído da decisão, `D40:185`) |
| Ano corrente | Idem com o ano | U0b | Idem | Idem | Não fixado |
| Previsão | Balde SCS-CN | U0b nos dias previstos (`D37:100–105`) | GFS | **[FURO G-F2]** | Clima/persistência |

### 2.10 Temperatura do solo — `tsl`; temperatura da superfície — `ts`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land bruto, soil_temperature_level_1 e skin (`O0:185–188`) | D40 (rascunho) | ERA5-Land | Ts sem rede de geotermômetros decidida; Tsup só MODIS desde 2000 (`D40:178–181`) | MODIS LST (Tsup): não fixado; Ts: nenhum |
| Ano corrente | ERA5-Land bruto (motor `:848–851`) | — | ERA5-Land | Idem | Não fixado |
| Previsão | **Sem valor**: mascaradas (motor `:1258–1259`; D8 deixa vazias) | Nada decidido | — | Previsão inexistente | — |

### 2.11 Derivadas de exportação — `pmqs` (P − Qs), `def` (ETo − ETr)

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Todos | `pmqs` = max(pr − Qs, 0) (`sab_pedido.py:1127`); `def` = ETo − ETr ≥ 0 por causa do LIM | Herdam pr, Qs, ETo e ETr | Herdam | `def ≥ 0` é consequência do **[FURO G-F1]**; com P própria e Qs do ERA5-Land, E3 fica sem regra (`D39:216`) | Nenhum produto de mercado direto |

## 3. Furos de método (algo fixado que contraria a literatura)

**G-F1. "ET real ≤ ETo" tratado como limite físico.** ALTO. NOVO quanto ao código e à regra (o D40 já pede decisão,
`:182–184`).
- Onde: `pesquisa/PLANO_SAB_V2.md:116–118` ("só limites físicos ... ET real ≤ ETo"); `SAB_V2_DECISOES.md:82` (A2);
  motor `05b_motor_sab_v1_7b_GRAVACAO.py:771–776`; `O0_motor_mestre_V1_0_SAB_V1_historico.py:217–222`.
- Por que é furo: a FAO-56 [R20] define Kc = ETc/ETo e diz que Kc fica 5–10% acima da referência e até 15–20% em
  culturas altas, e pode passar de 1 com solo molhado. ETr > ETo é físico (floresta, irrigação, logo após a chuva). O
  corte trunca a ETr na Amazônia e faz `def` nunca negativo por construção. Com isso a ETr do SAB não pode ser dita
  melhor que GLEAM/MOD16, que não cortam.
- O que fazer: tirar a regra da lista de "limites físicos" do PLANO; decidir no D40 item 10 antes de rodar (regra 5),
  com teto físico (energia disponível) e não ETo.

**G-F2. Correções treinadas na saída do ERA5-Land aplicadas a outra fonte (balde do GFS).** MÉDIO. NOVO.
- Onde: `D37:100–105` (M2r, T2, U0b "aplicados aos dias previstos"); a fonte dos dias previstos é o balde SCS-CN
  (motor `:1230–1257`), não o ERA5-Land.
- Por que é furo: uma correção estatística vale para o sistema em que foi treinada (princípio do MOS; Wilks [R14],
  cap. de pós-processamento). Aplicar uma função ajustada ao ERA5-Land a um balde de CN tabelado não tem suporte; o
  erro do balde tem outra estrutura. Mede-se só depois de ≥ 30 emissões (`D37:103–104`), mas a regra já está fixada.
- O que fazer: treinar cada correção na fonte em que é aplicada, ou trocar o balde pelo modelo da fase 2 rodado com a
  previsão (tudo dentro do protocolo de previsão, G-L1).

**G-F3. Escoamento do SAB_V1 escalado para o escoamento modelado do SMAP L4.** MÉDIO. NOVO.
- Onde: `O4_solo_SICSB_SOLO_2015_2025.py:69–71` (overland_runoff_flux, baseflow_flux como alvo); `O0:153–167`;
  motor `:853–872`.
- Por que é furo: o escoamento do SMAP L4 é saída do modelo Catchment, não medida; o fator troca o viés de um modelo
  pelo de outro e o rótulo "calibrado" sugere ajuste a observação. Não há validação contra vazão na construção do
  fator. Vale para todo o histórico 1961–2025 (fator de 2015–2025 aplicado a 1961).
- O que fazer: documentar no registro como "ajuste a produto modelado"; na fase 2, verdade = vazão (CAMELS-BR,
  `D38-e5:447–452`) com bacias guardadas. O D40 já exclui o SMAP L4 da decisão (`:185`), mas não diz nada do fator
  que está no SAB_V1.

## 4. Lacunas para a meta, em ordem de importância

### ALTO (7)

**G-L1. Previsão própria: sem protocolo, sem conjunto, sem verificação probabilística e sem benchmark de mercado.**
[LAC] JÁ CONHECIDO quanto à falta de protocolo (**F-A7**); NOVO quanto ao benchmark e ao método. Vale em (a), (b) e (c).
- Fato: a previsão fica fora do D39 (`:214–217`); GEFS "a abrir" (`PLANO:114`) e fora do escopo do protocolo geral
  (`pesquisa/PROTOCOLO.md:74–77`); a matriz é só GFS v16 2021-03-23 a 2025-12-31 contra o BR-DWGD
  (`03_matriz_gfs_v2_1.py:19, 90–99`), enquanto o alvo do D8 é o dia ERA5 do SAB (`origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:38–45`).
- NOVO: o único teste fixado é ganho sobre climatologia do SAB e persistência (`D37:214–216`), métricas
  determinísticas (viés, MAE, RMSE, r, ETS). Não há CRPS [R15], confiabilidade, nem comparação com GFS bruto, GEFS ou
  ECMWF. Sem isso não dá para dizer "melhor que o mercado" na previsão.
- Falta: protocolo próprio fixado antes de rodar com (i) base de modelos (GEFS reforecast [R19]; ECMWF open data,
  membros ENS e licença **não conferidos**); (ii) pós-processamento EMOS/NGR [R16] e, para P, distribuição censurada;
  (iii) verificação por CRPS/CRPSS, Brier por limiar, confiabilidade e ETS, por prazo e região, com IC em blocos;
  (iv) benchmark obrigatório contra GFS bruto, GFS-matriz atual e ECMWF; (v) troca para o GFS v17 (data **não
  conferida**) prevista no protocolo, porque a matriz é de v16.

**G-L2. Nenhum benchmark contra produtos de mercado fixado em protocolo para o V2.** [LAC] NOVO. Vale em (a), (b) e
(c) (é o "melhor que o mercado").
- Fato: a fase 1 compara só com o BR-DWGD (`D39:121, 123–128`); o D40 exclui GLEAM, SMAP L4, MOD16, GLDAS e MERRA-2
  da decisão (`D40:185–190`); o D23, que compara com ERA5-Land, CHIRPS, PERSIANN, IMERG, GLDAS e POWER, é descritivo,
  dentro da amostra, nas 626 convencionais e só P/Tmax/Tmin/Rs (`D23:27–50`).
- Falta, por variável: P × MSWEP [R5], MERGE [R6], CHIRPS [R4], IMERG; ar × ERA5-Land [R3]; θ × ESA CCI e SMAP; ETr ×
  GLEAM [R7][R8] e MOD16; Qs/Q × vazão observada. Sempre em rede guardada independente das redes que os produtos
  usaram (MSWEP e MERGE assimilam pluviômetros, então a rede guardada precisa ser checada contra as listas deles).
  "Excluir da decisão" pode continuar, mas o resultado comparativo precisa estar fixado antes de rodar (regra 5).

**G-L3. Ano corrente (2026, depois 2027) sem caminho próprio.** [LAC] Parte JÁ CONHECIDA (**F-A4**: sem regra única);
NOVO quanto ao desempenho e ao método. Em (c): "próprio" cai para médio; "melhor" continua alto.
- Fato: ERA5-Land calibrado contra a climatologia do BR-DWGD (motor `:169, :792–873`); calibração de 2026 fora da
  emenda 5 (`D38-e5:321–322`); revisão anual da calibração não adotada (`PERIODOS:1`); D40 "2026 repete 2025"
  (`:118`); B10 pendente (`SAB_V2_DECISOES:175`).
- NOVO: o próprio D23 mostra o SAB de 2026 atrás do CHIRPS e do ERA5-Land na precipitação diária e mensal
  (`BASES.md:14–15, 22–23`). Não há protocolo de grade de estações em tempo quase real (INMET automáticas, ANA
  telemétricas, CEMADEN) com fusão de satélite, que é o que o MERGE [R6] faz desde 1998.
- Falta: decidir a referência do ano corrente (F-A4) e abrir um protocolo "D39 em tempo quase real" (mesmo QC e
  interpolação da fase 1, rodado todo dia, com provisório → definitivo).

**G-L4. Fase 2 (solo e água, 8 bandas) só em rascunho; até lá as 8 bandas são ERA5-Land, parte bruta.** [LAC] Parte
JÁ CONHECIDA (**F-M10**). Em (c) cai para médio no histórico.
- Fato: ETr, T, Ts, Tsup brutos do ERA5-Land (motor `:845–851`); θ e escoamento × fator SMAP L4; o D39 e2 deixa as 8
  bandas no ERA5-Land calibrado (`D39:202–208`).
- NOVO: mesmo aprovado, o D40 não tem verdade independente para T (`:168–170`) nem para Ts (`:178–181`); θ in situ só
  no semiárido 2015–2019 (`D38-e5:427–432`). Para 3 das 8 bandas não dá para dizer "melhor" com nenhum teste.

**G-L5. Verdade independente das variáveis do ar depende de downloads bloqueados.** [DEP]/[LAC] Parte JÁ CONHECIDA
(**F-M2**, o caminho pelo GitHub). Vale em (a), (b) e (c) para "melhor".
- Fato: ISD/GHCN-Daily, BSRN e a pasta do BR-DWGD deram 403 (`D38-e5:411–414`); sem verdade independente decide a
  validação cruzada (`:407–410`); a lista de postos do BR-DWGD não foi achada (`:488`), então não dá para garantir que
  a rede guardada não entrou no BR-DWGD.
- Falta: baixar pela fila do GitHub com "pode" por fonte e **travar** a lista de estações guardadas antes de rodar.

**G-L6. Precipitação histórica: via própria não decidida.** [LAC] JÁ CONHECIDO (**F-A6**). Em (c) cai para médio.
Só id; acrescento o risco do `D39:151–152` (rede ~9 mil × 15.116 do autor; SP, PR e CE podem piorar) e que o §5
devolve ao BR-DWGD onde piorar (`D39:130–138`), o que deixa a P parcialmente de terceiros por desenho.

**G-L7. Previsão das bandas de solo e água sem modelo próprio; Ts e Tsup sem previsão.** [LAC] NOVO. Vale em (a), (b)
e (c).
- Fato: balde SCS-CN com CN tabelado (motor `:1230–1257`); Ts/Tsup mascaradas (`:1258–1259`); o D40 não trata
  previsão (F-A7 cita isso de passagem). Ver também G-F2.
- Falta: rodar o modelo da fase 2 com a forçante prevista (conjunto), com estado inicial do próprio SAB, e verificar
  contra θ in situ e vazão.

### MÉDIO (6)

- **G-L8. Sem conjunto de incerteza da grade.** [LAC] NOVO. Newman et al. 2015 [R11] e Cornes et al. 2018 [R12]
  entregam membros ou incerteza por célula; o D39 tem "faixa de incerteza" só como item "a abrir" (`PLANO:114`).
  Sem isso a comparação com produtos que trazem incerteza fica só na média.
- **G-L9. Interpolação: krigagem com ERA5-Land como covariável na fase 1.** [DEP] NOVO. `D39:110–115`. Se vencer,
  a grade "própria" do ar terá ERA5-Land dentro; o D40 já pede aviso (`:97–99`). Literatura (Hofstra et al. 2008
  [R13]) sustenta a krigagem; o ponto é registrar o que fica de terceiros.
- **G-L10. Revisão anual da calibração não adotada × D39 refeito todo ano.** [LAC] NOVO como ligação: `PERIODOS:1`
  × `D39:140–148`. Ligado a F-A4.
- **G-L11. Janela do dia da precipitação (12–12 × 10–10).** JÁ CONHECIDO (**F-M1**, E-B7). Só id.
- **G-L12. Virada para 2027.** JÁ CONHECIDO (**A9**, **C-M5**). Só id.
- **G-L13. Matriz presa ao GFS v16.** [DEP] NOVO. `03_matriz_gfs_v2_1.py:19` (2021-03-23 a 2025-12-31). Uma troca
  de versão do GFS invalida a matriz sem aviso; a data da troca para o v17 **não foi conferida**.

### BAIXO (3)

- **G-L14. Mapas e relevo de terceiros no D40** (MapBiomas, SoilGrids, HYBRAS, LUH2/HYDE, GLOBMAP, Fan 2017;
  `D40:109–123`). [DEP] NOVO. É prática corrente e não tira a identidade; registrar como dependência declarada.
- **G-L15. Equação de es e DPV do histórico** (17,625 de Alduchov-Eskridge, `sab_pedido.py:1020–1035`, motor `:731`;
  pendência 5 em `PADRAO:81–89`). JÁ CONHECIDO como pendência.
- **G-L16. Durre et al. 2010 está conferido** e pode virar ✅ no rascunho da emenda 3 do D39
  (`RASCUNHO_EMENDA3_D39.md:45–49, 123`): no PDF, recorde 1828,8 mm, ≥ 20 valores iguais, tolerância 1 °C entre dias
  vizinhos, corroboração a ≤ 75 km, ±1 dia, ≥ 3 vizinhas. Nota: o rascunho usa 1.825 mm (`:18–43`) e a faixa 1.828,8 mm
  "a conferir" (`:123`); o valor do artigo é 1828,8 mm. NOVO.

## 5. Dependências de terceiros que ficam mesmo depois das decisões (fato)

| Onde | Dependência | Linha |
|---|---|---|
| Ar, histórico | BR-DWGD como provisório até o B14 e reserva; onde a grade própria piorar, fica o BR-DWGD | `D38-e5:391–395`; `D39:130–138` |
| Ar, histórico | ERA5-Land/satélite como covariável candidata | `D39:110–115, 172–184` |
| u2 | 0,748 (10 → 2 m) e NE × 0,825 | motor `:812–813`; A2:80 |
| Rs | N × 0,941 (não gravado na V1.8) | A2:79; `SAB_VERSOES:249–259` |
| P, ano corrente | fator mensal e teto 1,5 × máx. BR-DWGD | motor `:290, :827`; `D38-e5:321–322` |
| 8 bandas de solo/água | ERA5-Land até a fase 2; fator SMAP L4 | `D39:202–208`; `O4:69–71` |
| D40 | mapas de terceiros; reserva ERA5-Land calibrado | `D40:70–74, 109–123` |
| Previsão | GFS v16 (matriz); BR-DWGD 2021–2025 como alvo da matriz | `03_matriz_gfs_v2_1.py:19, 90–99` |
| Verdade | ISD/GHCN/BSRN/SONDA/Agritempo (bloqueados); CEMADEN (Mendeley) | `D38-e5:396–401, 411–414, 427–432` |

## 6. Situação dos já conhecidos tocados por esta frente

| Id | Situação nesta frente |
|---|---|
| F-A4 | Confirmado; G-L3 acrescenta o desempenho do D23 e a falta de grade em tempo quase real |
| F-A5 | Confirmado (vento); citado em 2.4 |
| F-A6 | Confirmado; G-L6 |
| F-A7 | Confirmado; G-L1 acrescenta benchmark e método probabilístico |
| F-M1 / E-B7 | Aberto; G-L11 |
| F-M2 | Aberto; G-L5 |
| F-M10 | Aberto; G-L4 |
| E-A4 / F-A8 | Aberto (Rs N × 0,941); citado em 2.5 |
| F-A2 | Aberto (T2); citado em 2.7 |
| D-06 | Banda trocada da transpiração: confirmada também no motor histórico (`O0:185–188`) e no `PADRAO:62–74` |
| A9, C-M5 | Aberto; G-L12 |
| Rascunho e3 do D39, item Durre | Pode passar a ✅ (G-L16) |

Nenhuma frente anterior tratou ETr ≤ ETo como furo (G-F1), M2r/T2/U0b no balde (G-F2), o fator SMAP L4 no escoamento
(G-F3), benchmark de mercado (G-L2) nem previsão das bandas de solo (G-L7).

## 7. Referências (conferidas na web nesta frente)

| Id | Referência | Conferência |
|---|---|---|
| R1 | Xavier, King e Scanlon 2016, Int. J. Climatol., "Daily gridded meteorological variables in Brazil (1980–2013)", doi 10.1002/joc.4518 | título ✅; DOI só pela URL (parcial) |
| R2 | Xavier, Scanlon, King e Alves 2022, Int. J. Climatol. 42(16):8390–8404, doi 10.1002/joc.7731 | ✅ |
| R3 | Muñoz-Sabater et al. 2021, ESSD 13:4349–4383, doi 10.5194/essd-13-4349-2021 (não assimila observações diretamente) | ✅ |
| R4 | Funk et al. 2015, Sci. Data 2:150066, doi 10.1038/sdata.2015.66 (CHIRPS) | ✅ |
| R5 | Beck et al. 2019, BAMS 100(3):473–500, doi 10.1175/BAMS-D-17-0138.1 (MSWEP v2) | ✅ |
| R6 | Rozante, Moreira, de Gonçalves e Vila 2010, Wea. Forecasting 25(3):885–894, doi 10.1175/2010WAF2222325.1 (MERGE; o README do CPTEC confirma IMERG V07B + pluviômetros, 1998–) | ✅ |
| R7 | Martens et al. 2017, GMD 10:1903, doi 10.5194/gmd-10-1903-2017 (GLEAM v3) | ✅ pela URL |
| R8 | Miralles et al. 2011, HESS 15:453, doi 10.5194/hess-15-453-2011 (GLEAM) | ✅ pela URL |
| R9 | Durre, Menne, Gleason, Houston e Vose 2010, JAMC 49:1615–1633, doi 10.1175/2010JAMC2375.1 | ✅ PDF aberto |
| R10 | WMO-No. 1245, Guidelines on Homogenization, 2020, ISBN 978-92-63-11245-3, doi 10.25607/OBP-1920 | ✅ |
| R11 | Newman et al. 2015, J. Hydrometeor. 16(6):2481–2500 (ensemble de grade, EUA) | **não conferido** (autores e DOI não exibidos) |
| R12 | Cornes, van der Schrier, van den Besselaar e Jones 2018, JGR Atmos., doi 10.1029/2017JD028200 (E-OBS ensemble) | DOI ✅; volume não exibido |
| R13 | Hofstra, Haylock, New, Jones e Frei 2008, JGR 113:D21110 (comparação de interpolações; krigagem melhor) | ✅; DOI não exibido |
| R14 | Wilks, Statistical Methods in the Atmospheric Sciences, 4ª ed., Elsevier, 2019, ISBN 978-0-12-815823-4 | ✅ (o D37:214 cita a ed. 2011) |
| R15 | Hersbach 2000, Wea. Forecasting 15(5):559–570, doi 10.1175/1520-0434(2000)015<0559:DOTCRP>2.0.CO;2 (CRPS) | ✅ |
| R16 | Gneiting, Raftery, Westveld e Goldman 2005, MWR 133(5):1098–1118 (EMOS/NGR) | ✅; DOI não exibido |
| R17 | Gneiting e Raftery 2007, JASA (regras de escore próprias) | **não conferido** |
| R18 | Maraun 2013, J. Climate, "Bias correction, quantile mapping, and downscaling: revisiting the inflation issue" | **não conferido** (página bloqueada; DOI provável 10.1175/JCLI-D-12-00821.1 só pelo nome do PDF) |
| R19 | Hamill et al. 2022, MWR 150(1):59–79 (reanálise/reforecast GEFSv12) | ✅; DOI não exibido |
| R20 | Allen et al. 1998, FAO Irrigation and Drainage Paper 56, cap. 5–6 (Kc > 1; ETc 5–10% e até 15–20% acima da referência) | ✅ |
| R21 | de Ávila et al. 2023, Atmosphere 14(6):959, doi 10.3390/atmos14060959 (SALDAS-2; Noah-MP melhor em 21 torres) | ✅ |
| R22 | Niu et al. 2011, JGR 116:D12109 (Noah-MP) | ✅; DOI 10.1029/2010JD015139 só pelo nome do PDF |
| R23 | Liang, Lettenmaier, Wood e Burges 1994, JGR 99(D7):14415–14428, doi 10.1029/94JD00483 (VIC) | ✅ |

## 8. O que não consegui abrir ou conferir

- `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`: não aberto diretamente nesta frente.
- Mudança de `SAB_V2_DECISOES.md` em `origin/validacoes-2` (+5/−3): não lida; as linhas citadas são do HEAD 4cadc24.
- ECMWF open data: membros do ENS e licença não conferidos. Data de troca do GFS v16 → v17 não conferida.
- R11, R17, R18 não conferidos (ver seção 7).
- Nenhum número novo foi calculado; o desempenho de 2026 é o que o D23 gravou.

## 9. Conferência das fontes do repositório

| Fonte | Aberta | Observação |
|---|---|---|
| `registro/PADRAO_NOMES_SAB_V2.md:34–55, 62–74, 81–89, 123–144` | ✅ | |
| `registro/PERIODOS_FONTES_2026-12-07.md:1, 13–16` | ✅ | |
| `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:16–22, 249–259` | ✅ | |
| `registro/SAB_V2_DECISOES.md:72–86, 163–183` (HEAD) | ✅ | origin com +5/−3 não lida |
| `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:21–29, 96–155, 157–227` | ✅ | igual em HEAD e origin |
| `origin:pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md:18–49, 123` | ✅ | |
| `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:32–123, 150–200` | ✅ | |
| `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:64–65, 100–105, 168–187, 214–216` | ✅ | |
| `origin:pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:314–322, 391–419, 427–452, 488` | ✅ | |
| `pesquisa/PROTOCOLO_D23_VALIDACAO_DIARIA_MENSAL.md:27–50`; `resultados_d23/BASES.md`, `RESULTADOS.md` | ✅ | |
| `pesquisa/resultados_d39_evaonline/EVAONLINE.md` | ✅ | |
| `pesquisa/PLANO_SAB_V2.md:114–118`; `pesquisa/PROTOCOLO.md:74–77` | ✅ | |
| `origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:14, 22–27, 38–45` | ✅ | |
| `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py` (linhas citadas) | ✅ | |
| `entrega/base_07/originais_somente_registro/O0_…historico.py`, `O2_…`, `O4_…` | ✅ | |
| `entrega/base_07/03_matriz_gfs_v2_1.py:2, 19, 90–99` | ✅ | |
| `pesquisa/cascata/sim.py:52–69, 240–300, 461`; `resultados_cascata/V18E_DECISAO.json` | ✅ | |
| `sab_pedido.py:202–219, 1020–1035, 1127` | ✅ | |
| Frentes A–F e `REVISOR_GRAVES.md` | ✅ | para não repetir; ids citados |
