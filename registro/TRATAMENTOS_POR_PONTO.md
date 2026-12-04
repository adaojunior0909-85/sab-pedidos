# Inventário dos tratamentos por ponto, região ou estrato (todas as variáveis)

Criado em 04/12/2026, ~01h55 (Brasília), a pedido do responsável: "os pontos onde pioraram vamos tratar de forma
individual [...] cuidando dos degraus" (01h27) e "quando falo isso é de todas as variáveis" (01h30). Regras do
tratamento: `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`, **emenda 5** (fixada antes de rodar, commit 475a1c3).

**Como ler.** Cada linha é um lugar onde uma correção piora, ou onde já se viu um defeito. "Origem" é o arquivo de onde
sai o número. "Tratamento" segue o princípio da emenda 5: o padrão é o **recuo** (volta ao valor sem a correção naquele
lugar); outro tratamento só entra se for escolhido numa parte dos dados e confirmado em outra. **Nada aqui foi gravado**
no SAB_V1 nem no SAB_V2. Situação: ✅ decidido, 🔄 na fila do GitHub, ⏳ pendente (precisa de rodada ou decisão),
ℹ️ só registro.

Atualizar esta tabela a cada resultado novo (e anotar na `AUDITORIA_PROJETO.md`).

## 0. Emenda 7 (04/12, ~10h40): o maior número de tratamentos onde ainda piora

Regras fixadas antes (commit 67fec45); comparativo: `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md`; detalhe:
`pesquisa/resultados_sab_v2/E7_LOCAL.md` (e `E7_F_X.md` quando a fila rodar).

| Variável / lugar | Tratamentos testados | Resultado pela regra | Situação |
|---|---|---|---|
| Escoamento na grade (CO 19% cortado, NE na direção oposta) | M2gNS, M2pm, M2s, M7reg | **M7reg passa**: Norte e Sul M2g, CO e SE M2s (fator pela metade), NE M0; corte ≤ 3,0%, limite ≤ 0,3% | ⏳ conferir M2s nas bacias (leitura aproximada: CO 51,0% → 40,1%) e SAB_SIM com "pode" |
| Precipitação do Sul (V1.8) | λ = 0; 0,25; 0,5; 0,75; 1 | **λ = 0 passa** (automáticas 16,6% → 8,0%, melhora; ANA neutro); ANA sem defeitos: viés do total −1,2% (V1.8) → −10,1% (λ = 0) | ✅ decidido 04/12 10h42: V1.8 gravada como está (Sul com aviso); λ = 0 no Sul vai para a V1.9 |
| Vento a 2 m (KGE do conjunto 0,47 → 0,41) | Wa, Wr, Wra | nenhum passa; a queda do KGE é efeito de juntar regiões (por estação 0,23 → 0,24) | ✅ fica a V1.8 |
| Umidade do solo | U0b, U0b50, U0bc | os três passam; entra o **U0b** (empate no ubRMSE); U0bc tem o menor \|viés\| (0,047) | ✅ U0b (U0bc alternativa) |
| Estações que mais pioram (precipitação) | QC pelas vizinhas da mesma rede | **28 marcadas** (21 automáticas, 7 ANA), incluindo A819, A837, A901, A908, A871, A027, A387 e ANA 3055019, 2651084, 2950118, 2852079, 3054030; recuo no pixel indicado só em ANA 2551063 e 2551070 (+14,5 e +12,3 pontos) | ⏳ tirar das medidas (pede "pode": muda as tabelas) |
| Fusão F2 (detecção no NE e CO) | F2hc, F2oc, F2w, F2t, F2h, F7reg | **F2w entra** (\|viés\| 10,1% → 8,6%; detecção 80,8% → 87,5%; correlação 0,433 → 0,593; sem veto) | ✅ SAB_V2 (04/12 12h41) |
| Extremos | QMfc90, QMfc95, QMc95, LOCI90c, X7reg | **X7reg entra** (erro do p99 37,2% → 21,7%; correlação −0,012) | ✅ SAB_V2 (04/12 12h41) |
| Precipitação diária NE, CO, Sul (emenda 8) | Pλ, Pa, Pt | **Pλ passa** (MAE 3,48 → 3,32 mm/dia; \|viés\| mensal igual); 21 convencionais, não independentes | ⏳ V1.9 |
| Escoamento V1.8, bacias que pioram (emenda 8) | Br, Bλ | nenhuma região hidrográfica piora na mediana: fica a V1.8; NSE do NE pede a fila | ✅ / ⏳ NSE |
| K19 (chuva) | — | EQM só nas 5 variáveis; conciliar o vento com a K21 (08/11) antes de levar ao motor | ℹ️ |

## 1. Precipitação

| Lugar | O que piora ou o defeito (número) | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Extremos, emenda 6 | QMf 12,0% (vetos no \|viés\| N, CO), QMfc 12,2% (correlação −0,035), LOCI95c 27,2% (passa), QMc 31,6% | `resultados_sab_v2/E6_F_X.md` | **entra o LOCI95c** (substitui o QMc pela regra: menor erro do p99 entre os que passam) | ✅ (04/12 07h32) |
| Fusão F2, emenda 6 | F2h: \|viés\| +3,1 (escolha) e +1,8 (conferência), veto no NE e Sul; F2reg: conferência −1,0 (IC −2,1 a −0,1) mas veto na detecção no NE e CO e A não cumprido na escolha | `resultados_sab_v2/E6_F_X.md` | fica o F0 com aviso | ❌ |
| Sul (V1.8, fator por região) | automáticas do INMET: \|viés\| 0,8% → 8,8% | `pesquisa/resultados_d25/ESTACOES.md` | V1.8 com aviso no Sul; contraprova da ANA (45 estações) confirma: viés mensal −3,8% → +5,7%, \|viés\| mediano por estação 17,1% → 15,5%, KGE 0,50 igual | ✅ decidido 04/12 00h56 (V1.8 com aviso). SAB_V2: ⏳ D36 refeito (fator por clima/pixel × por região) |
| Centro-Oeste | transição suave pior que o salto: 18,0% × 16,6% | `resultados_d25/ESTACOES.md` | recuo para o salto no Centro-Oeste, se o D36 refeito confirmar | ⏳ |
| Divisas do Centro-Oeste (meses 1–5, 9, 10) | degrau nas divisas (ex.: set CO/Norte 0,073 → 0,355) | `resultados_d26/BORDAS.md` | transição suave (V18S, disco de 1°) resolve a maioria (set CO/Norte → 0,076) | ✅ V18S |
| Estrato intensidade < 1 mm | pior estrato da V18S: +276 pontos (convencionais), +175 (automáticas), +180 (ANA) | `resultados_cascata/V18S.md`, `VEREDITOS.md` | garoa: \|viés\| relativo explode com totais pequenos; tratar como limiar (≥ 1 mm) nas medidas, não na grade | ℹ️ medida, não correção |
| Convencionais que mais pioram (V18S) | c:82890 +53,9; c:82296 +27,5; c:83097 +15,3; c:82690 +13,6; c:83361 +12,7; c:83309 +11,8; c:83377 +11,7; c:83446 +10,2 (pontos de \|viés\|) | `resultados_cascata/V18S.md` | 1º conferir a estação (QC); se a estação estiver boa, recuo no pixel | ⏳ |
| Automáticas que mais pioram (V18S) | a:A819 +6.917,9 (defeito provável da estação); A837 +117,1; A901 +80,3; A908 +66,1; A871 +52,0; A723 +51,4; A027 +45,6; A387 +42,8 | `resultados_cascata/V18S.md` | idem: QC da estação antes; A819 sai da medida se o defeito se confirmar | ⏳ |
| Postos da ANA que mais pioram (V18S) | n:3055019 +1.235,2; 2956017 +242,9; 2651084 +132,4; 2950118 +84,5; 2852079 +42,7; 3054030 +23,2; 2851093 +15,4; 2551063 +14,5 | `resultados_cascata/V18S.md` | idem | ⏳ |
| F2, Nordeste (detecção ≥ 1 mm) | 79,7% → 75,4% (−4,3; IC −6,2 a −1,7: veto) | `resultados_sab_v2/D35_SAB_V2.md`, `TRATAMENTO_F2_EXTREMOS.md` | F2, F2o e F2r testados na metade de escolha (342 automáticas): **nenhum passa** no A (|viés| mensal do Brasil sem IC inteiro do lado bom; correlação 0,593 / 0,582 / 0,593). Pela regra fixada antes (emenda 5, item F): **fica o F0 com aviso**. Isso muda a decisão de 01h29 (F2 entrava pela amostra inteira); decisão do responsável à noite | ⚠️ F0 com aviso (04/12 02h36) |
| F2, Norte e Centro-Oeste (régua antiga) | detecção 87,1 → 84,4% e 84,1 → 80,7% | `resultados_d24/V4.md` | sem efeito: fica o F0 (linha acima) | ⚠️ F0 |
| Extremos (p99 dos dias ≥ 1 mm) | erro 38,1% (X1); X2c 34,6% não passa (precisava 34,3%); Nordeste, Sul, úmido e muito úmido sem melhora | `resultados_d24/V4.md`, `D35_SAB_V2.md`, `TRATAMENTO_F2_EXTREMOS.md` | **entra o QMc** (ajuste 2000–2012 na metade de escolha, medida 2013–2026 na de conferência): erro do p99 do Brasil 37,2% → 31,6% (−5,7 pontos, IC −7,2 a −4,2; queda de 15%), |viés| mensal 9,79% → 9,84% (neutro), correlação 0,432 → 0,432. QM (11,2%) e LOCI (16,4%) erram menos no p99 mas têm veto no |viés| mensal em quase todas as regiões (QM) ou no Norte, Centro-Oeste e subúmido úmido (LOCI) | ✅ QMc (04/12 02h36) |
| Homogeneidade por UF (SAB × ERA5) | quebras em Acre, Piauí, Rio Grande do Sul, Roraima, Tocantins (anos 1969–2021) | `rotinas/resultados/k19/2026-12-03/D6_homogeneidade_por_estado.csv` | D10/D28: homogeneização na data só se a quebra for de DADOS (2 famílias de referência) | ⏳ |
| Homogeneidade por UF (SAB / CHIRPS) | Amapá, Goiás, Mato Grosso (2013–2014) | idem | idem | ⏳ |
| Valores extremos | > 400 mm/dia: 4 pixel-dias (classe A, 2026) e 5 (classe B, 1963–2021) | `k19/.../D2_qc_resumo.csv` | conferir dia a dia contra estações; recuo só no pixel-dia | ⏳ |
| 2020–2025 | ajuste do M5 não aplicar | `resultados_decisiva/DECISAO_FINAL.md` | mantém BR-DWGD | ✅ |

## 2. Radiação solar

| Lugar | O que piora ou o defeito | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Norte | fator ×0,941 acerta a soma regional, mas fora da amostra piora as estações do Norte 2,5% → 6,8% | `resultados_d36/FATOR_CLIMA.md` (D36) × E2 | D30: fator contínuo substitui o por região na radiação; D36 refeito decide | ⏳ D36 refeito |
| Divisa Centro-Oeste/Norte (todos os meses) | degrau ~0,06 (antes 0,002) | `resultados_d26/BORDAS.md` | transição suave (V18S): volta a 0,003–0,005 | ✅ V18S |
| Estações (E2) | c:82184 +5,9; c:83033 +5,9; pior estrato mês 8 (+1,3) | `resultados_cascata/VEREDITOS.md` | QC da estação; recuo no pixel se confirmado | ⏳ |
| Valores acima do céu claro | rs > 1,1 × Rso: classe B 0,8% e classe C 17,6% dos pixel-dias (1961–2025) | `k19/.../D2_qc_resumo.csv` | limite físico na gravação do SAB_V2 (rs ≤ 1,1 Rso), com teste | ⏳ |
| Homogeneidade por UF | 8 UFs (Acre, Amazonas, Bahia, Maranhão, Rio Grande do Sul…; 1974–2021) | `k19/.../D6_homogeneidade_por_estado.csv` | D10 | ⏳ |
| Norte (D10, etapa 2) | +6,1% (IC +3,6 a +9,6) "inconclusivo" | `resultados_d10/ETAPA2.md` | só registro (não é DADOS) | ℹ️ |

## 3. Velocidade do vento a 2 m

| Lugar | O que piora ou o defeito | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Nordeste (2026) | +23%; fator ×0,825 (D6) | `PLANO_SAB_V2.md`, ficha 3 | fator regional aprovado | ✅ |
| Degraus de DADOS (D10) | Nordeste +20,5%; Norte 1994-05 −15,0%; Centro-Oeste 2000-10 +15,5%; Sul 1969-10 +17,8%; Sul 1986-02 −14,1%; Sul 2006-01 +10,6% | `resultados_d10/ETAPA2.md` | correção na data (seção 7 do D10), proposta ao responsável (K16) | ⏳ decisão |
| Altitude ≥ 800 m | pior estrato da E3/V18S: +1,5 a +1,8 pontos | `resultados_cascata/V18S.md` | recuo do fator acima de 800 m se o D35 vetar (hoje aviso) | ⏳ |
| Estações (V18S) | c:83192 +17,4; c:82882 +17,0; c:82696 +16,9; c:82586 +15,9; c:82598 +15,7; c:82296 +13,1; c:83184 +11,8 | `resultados_cascata/V18S.md` | QC da estação; recuo no pixel | ⏳ |
| Centro-Oeste e Norte (fator contínuo) | 61,4% → 65,0% e 38,2% → 42,6% | `resultados_d30/CONTINUO.md` | fica o fator por região | ✅ |
| Homogeneidade por UF | 19 UFs (1970–2012) | `k19/.../D6_homogeneidade_por_estado.csv` | D10 | ⏳ |

## 4. Evapotranspiração de referência (ETo)

| Lugar | O que piora | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Estação c:82690 | +3,3 pontos | `resultados_cascata/V18S.md` | QC; recuo no pixel | ⏳ |
| Clima úmido / mês 9 | pior estrato: +1,1 / +0,8 a +1,7 | `VEREDITOS.md`, `V18S.md` | aviso (abaixo da margem) | ℹ️ |

## 5. Temperatura máxima e mínima, umidade relativa e VPD

| Lugar | O que piora ou o defeito | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Tmin 1961–1970 | degrau contra 2 referências | `PLANO_SAB_V2.md` | D10 | ⏳ |
| Emenda com o GFS | +2,3 °C na máxima nacional | `PLANO_SAB_V2.md` | D8 | ⏳ |
| Homogeneidade por UF | Tmax 16 UFs, Tmin 24 UFs, UR 17 UFs | `k19/.../D6_homogeneidade_por_estado.csv` | D10 | ⏳ |
| Valores extremos | Tmax > 45 °C: 2 pixel-dias (classe C, 1961); Tmin < −10 °C: 4 pixel-dias (1991) | `k19/.../D2_qc_resumo.csv` | conferir dia a dia | ⏳ |
| VPD Nordeste | +0,07 kPa (inconclusivo) | `resultados_d10/ETAPA2.md` | só registro | ℹ️ |

## 6. Evapotranspiração real e transpiração

| Lugar | O que piora | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Norte | r = 0,06 com o MOD16 (Brasil 0,47) | `PLANO_SAB_V2.md` | T2 adotado no SAB_V2 (D14 V4) | ✅ T2 |
| Homogeneidade por UF | 14 UFs (1973–2021) | `k19/.../D6_homogeneidade_por_estado.csv` | D10 | ⏳ |

## 7. Escoamento (superficial e subsuperficial)

| Lugar | O que piora | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Grade, M2g (emenda 6: limite na precipitação + recuo por pixel) | recuo em 55% dos pixels do Centro-Oeste e 46% do Sudeste (> 30%: região no M0); Nordeste: M2g − M0 ≈ 0 contra −7,0 nas bacias; Norte e Sul passam nas duas metades | `resultados_sab_v2/E6_M2G.md` | não passa pela regra: na grade fica o M0. Leitura: um M2g só no Norte e no Sul passaria, mas isso pede regra nova | ❌ (04/12 07h18) |
| M0 atual > precipitação do mês | 6,4% dos pixel-meses de 2026 | `resultados_sab_v2/E6_M2G.md` | é do M0 (o mês pode receber água do anterior); registrar | ℹ️ |
| Parnaíba (9 bacias) | M2 no V4: \|viés\| 16,0% → 29,9% | `resultados_d12/V4.md` | **M2r: recuo para o M0 no Parnaíba** (escolhido no V4, conferido em 2026: Brasil −10,1 pontos, IC −16,1 a −5,5, sem veto) | ✅ pela emenda 5 (rodada local 04/12 ~01h50; GitHub repete) |
| western_ne_atlantic (23 bacias, 2026) | M2: \|viés\| 21,3% → 27,4% (+6,1; IC −33,4 a +22,8: aviso) | `resultados_sab_v2/TRATAMENTO_M2.md` | aviso; recuo só se uma rodada nova der veto | ℹ️ aviso |
| Clima muito úmido | 8 bacias no V4 (KGE +0,14), 1 em 2026: "pequeno" | `D35_SAB_V2.md` | aviso (amostra pequena) | ℹ️ aviso |
| Semiárido | neutro (11 bacias; KGE +0,42, IC −0,31 a +1,32) | `D35_SAB_V2.md` | aviso | ℹ️ |
| R2 no Nordeste ocidental e Parnaíba | viés +95% e +33% | `resultados_d11/RESULTADOS.md` | entra com ressalva; M2r cobre o Parnaíba | ⏳ auditoria do V2 |
| Bacias que mais pioram na V18S (E3 + R2) | 33330000 +117,9; 17090000 +77,8; 18200000 +74,5; 33760000 +62,5; 33170000 +59,3; 13470000 +55,0; 33730000 +54,3; 41685000 +51,0 | `resultados_cascata/V18S.md` | comparar com o M2 nos pixels (item M-grade) | 🔄 `m2_pixels` |
| Escoamento > precipitação | 8,8% (1961–70) → 5,1% (2021–25) → 0,5% (2026) dos pixel-dias | `auditoria_v2/AUDITORIA_GERAL.md` | E3 (≤ precipitação) | ✅ |
| Grade de 0,1° (922 pixels, 2026) | M2 corta 12,0% dos pixel-meses pela física (CO 19,1%, Norte 15,8%, SE 14,1%); 7,0% no limite do modelo; Nordeste em direção oposta às bacias | `resultados_sab_v2/M2_PIXELS.md` | não passa: na grade fica o M0; precisa de M2 que respeite a física (corte ≤ 5%) antes do asset | ❌ (04/12 06h41) |

## 8. Umidade do solo (0–5 e 0–100 cm)

| Lugar | O que piora ou o defeito | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Viés contra o SMAP L3 (emenda 6) | Norte −0,080 m³/m³ (contra o GLDAS só +0,008); NE −0,012, CO −0,013, SE −0,007, Sul +0,020 | `resultados_sab_v2/E6_U.md` | **U0b** (viés SAB − SMAP por região × mês tirado): passa na escolha e na conferência (2026, outra metade): Brasil \|viés\| 0,062 → 0,054 (IC −0,014 a −0,002), ubRMSE 0,061 → 0,054; Norte \|viés\| 0,088 → 0,070; nenhum veto. Ressalva: o SMAP sob floresta densa (Norte) é menos confiável | ✅ U0b entra pela regra (04/12 07h18) |
| U0T só no Norte (U0Tn, emenda 6) | conferência: ubRMSE −0,0004 (melhora pequena), \|viés\| do Norte +0,006 | `resultados_sab_v2/E6_U.md` | não passa na metade de escolha (A) | ❌ |
| U0T (teto na porosidade) | E5: ubRMSE +0,0033 (IC +0,0026 a +0,0040); contra o GLDAS o teto aumenta o viés seco em ~0,005 | `resultados_cascata/E5.md`, `resultados_d13/CONFERENCIA_POROSIDADE_GLDAS.md` | fica fora (recuo total) | ✅ decidido 04/12 01h29 |
| Degrau de 2015 | +0,0043 m³/m³, mas **não é especial**: anos-placebo chegam a 0,0072; o lado é o **GLDAS** (anomalia do GLDAS cai até 2014 e sobe em 2017–2018) | `resultados_d13/DEGRAU_2015_VIES_SECO.md` | nenhum tratamento no SAB pela regra da emenda 5 | ✅ pela regra (rodada local; GitHub repete) |
| Viés seco (SAB − GLDAS) | Nordeste −0,071, Centro-Oeste −0,070, Sudeste −0,073; semiárido −0,070, subúmido seco −0,079, subúmido úmido −0,071; Norte +0,008, Sul +0,002; muito úmido +0,026 | `DEGRAU_2015_VIES_SECO.md` | GLDAS é modelo: tratamento só se o SMAP (2015–2025, pontos fora do ajuste) também mostrar | ⏳ teste contra o SMAP |
| Pontos marcados | 1.293 com \|viés\| > 0,05; 600 com \|degrau 2015\| > 0,02 (386 nos dois). Mais secos: 984 (Norte −0,263), 813 (Sudeste −0,233), 1503 (CO −0,232), 1426 (Norte −0,228), 442 (CO −0,227)… | `resultados_d13/degrau_vies_por_ponto.csv` | lista ponto a ponto no CSV | ⏳ |
| Previsão GFS | 0–5 cm no teto em ~50% dos dias; 0–100 cm não responde | `PLANO_SAB_V2.md` (D13) | balde da previsão sem travar | ⏳ |
| Bruto > 0,9 (V1.0) | 0,2% dos pixel-dias (classe A) | `k19/.../D2_qc_resumo.csv` | já corrigido na leitura | ✅ |

## 9. Temperatura do solo e da folha

| Lugar | O que piora | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| Previsão | vazias | `PLANO_SAB_V2.md` | D15: P2 vai à fase 2 (≥ 30 dias de fotografias do GFS) | ⏳ |
| Norte e Centro-Oeste (2026) | abaixo do GLDAS | `PLANO_SAB_V2.md` | D10 / D8-c | ⏳ |

## 10. Auditorias K17, K19 (resumo) e K1–K7 reconstruídas (todas as variáveis)

| Item | O que piora ou o defeito | Origem | Tratamento / recuo | Situação |
|---|---|---|---|---|
| K19 D5 com regra (emenda 6, item K6) | teste 2024–2025, 150 pixels A, EQM × atual: Tmax erro 1,10 → 1,03 °C; Tmin 0,79 → 0,78; UR 4,40 → 3,42 (razão dos desvios 1,24 → 1,03); radiação 2,34 → 2,19; vento 0,363 → 0,239 m/s (razão 1,71 → 1,19); chuva 4,01 → 4,24 mm (piora) | `rotinas/resultados/k19/2026-12-03/D5_metricas_teste_2024_2025.csv` | **EQM no motor (2026+) para Tmax, Tmin, UR, radiação e vento; chuva fica com a correção atual**. Mudança do motor: só com "pode" próprio, depois da V1.8 gravada | ✅ recomendado (pede "pode") |
| K17 P1 | "FALHA" esperada: o roteiro de 03/11 procura dias V1.5; o banco tem 328 provisórios e 23 de previsão V1.7 | `rotinas/resultados/k17/2026-12-03/K17_RESUMO.csv` | nenhum (a K17 é de antes da V1.6/V1.7) | ℹ️ |
| K17 P2 | 48 de 128 comparações < 99%: histórico gravado × V1.0 recalculada hoje, só nas variáveis acumuladas do ERA5-Land (pr, ETo, ET real, transpiração, escoamento; ex.: 1961-01-15 ET real 36,8%) | idem | revisão da fonte depois da gravação; documentar, não regravar o histórico | ℹ️ aviso |
| K17 P4 | 15 de 44 comparações < 99% nas matrizes de calibração (Matriz_Clima_01, Matriz_Solo_07) | idem | conferir as matrizes contra os códigos originais | ⏳ |
| K17 P5 | provisórios × V1.5: UR 0,5–0,7%, ETo 7,5–9,8% iguais (esperado: V1.6/V1.7 mudaram UR e radiação) | idem | nenhum (mudança aprovada) | ℹ️ |
| K17 P8 | 1 estação do CPC fora do asset do RONI | idem | rodar o 02 (RONI) | ⏳ |
| K19 D3 | máximos anuais isolados nos pixels A: Tmax 4, Tmin 393, chuva 4 | `registro/FIM_SEQUENCIA_V18S.md` (K19) | conferir caso a caso; se erro, na leitura | ⏳ |
| K19 D5 | UR de 2026: amplitude das anomalias 1,24× a do BR-DWGD; vento 1,71× | idem | no motor (2026+): escala de variância ou EQM | ⏳ |
| K19 D6 | quebras ~1971: UR (7 UFs, −5,5), Tmin (11 UFs, +0,9 °C), vento (6 UFs, +0,32); ET real e precipitação/CHIRPS de 2026 fora do intervalo em 2 e 3 UFs | idem e `D6_homogeneidade_por_estado.csv` | documentar; homogeneizar só com referência independente (D10) | ⏳ |
| K19 D1 | diferença fora das variáveis acumuladas em 10 dias de 2026 | idem | investigar (D1_*.csv) antes de corrigir | ⏳ |
| K1c (grade) | 0 de 3 números batem (datas não descritas no roteiro) | `FIM_SEQUENCIA_V18S.md`, `rotinas/resultados/k1_k7/` | fidelidade baixa esperada da reconstrução | ℹ️ |
| K1d / K6 | K1d 14 de 16; K6 1 de 5 | idem | conferir as 4 do K6 contra o roteiro | ⏳ |
| K2 / K5 | K2 5 de 8; K5 1 de 5 | idem | idem | ⏳ |
| K3a / K3b | K3a 0 de 4; K3b 6 de 7 | idem | idem | ⏳ |
| K4 | 2 de 3 | idem | depende do acervo do GFS não ter sido reingerido | ℹ️ |
| K7 | 4 de 7; não bate a diferença máxima nacional (roteiro +2,9 / +2,6 °C × reconstrução +2,3 / +2,0 °C) nem o p (5e-7 × < 1e-9) | `rotinas/resultados/k1_k7/k7/K1_K7_esperado_x_obtido.csv` | mesma direção, tamanho menor: registrar na replicação | ℹ️ |

## Na fila do GitHub (04/12 ~01h55, cadeia `solo_degrau_2015,sab_v2_tratamento_m2,sab_v2_tratamentos_fx,m2_pixels`)

Cada etapa avisa na issue #25 ao terminar ou falhar. Depois de cada resultado, esta tabela é atualizada.
