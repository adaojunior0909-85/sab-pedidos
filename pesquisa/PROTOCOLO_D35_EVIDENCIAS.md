# Protocolo D35: quadro de evidências (no lugar da régua de passar ou não passar)

Pedido do responsável em 01/12/2026: analisar os dados como um todo, com o máximo de informação, e decidir no fim.
Base: a avaliação de produtos de precipitação e reanálises é feita por estrato climático, estação do ano, altitude e
intensidade (MSWEP, Beck et al. 2019; CHIRPS, Funk et al. 2015; correção de viés, Teutschbein e Seibert 2012, Maraun
2016), e os erros da reanálise dependem do regime de tempo (convectivo × frontal × orográfico), não de fronteira política.

## O que sai para cada correção (fixado antes de olhar os resultados)
1. **Conjunto (Brasil):** média da verdade e do SAB (com unidade), viés da soma (%), correlação diária mediana por
   estação; mudança no |viés| com **IC 95%** (bootstrap das estações, 1.000 sorteios, semente 20261201).
2. **Estratos:** região; clima pelo índice de aridez do SAB (precipitação ÷ ETo de Hargreaves, normal 1961–2025;
   semiárido < 0,5 · subúmido seco 0,5–0,65 · subúmido úmido 0,65–1,0 · úmido 1,0–1,5 · muito úmido ≥ 1,5; UNEP, Middleton
   e Thomas 1997); altitude (< 200, 200–500, 500–800, ≥ 800 m); litoral (< 100 km do mar) × interior; estação do ano;
   mês; e, na precipitação, a intensidade do dia (< 1, 1–10, 10–30, 30–50, ≥ 50 mm), a detecção e o alarme falso.
3. **Independência:** cada fonte com o rótulo de se entrou ou não na calibração (INMET entrou na V1.8; ANA, vazão e SMAP não).
4. **Quem melhora e quem piora:** estação por estação (e bacia por bacia), quantas melhoram e pioram (> 0,5 ponto) e as
   que mais pioram.
5. **Casos fora do padrão, só por critério objetivo e independente do resultado** (OMM, guia n.º 8): mês da estação
   *parado* (todos os dias 0, com ≥ 25 dias), *persistência* (mesmo valor ≥ 1 mm em ≥ 5 dias seguidos) e *pico* (total
   do mês > 5 × a mediana dos vizinhos a até 50 km + 20 mm, com ≥ 3 vizinhos). Nunca pelo SAB. Os resultados saem
   **com e sem** esses meses.
6. **Degraus:** entre dias (razão etapa ÷ anterior, por região), nas divisas entre regiões (salto entre pixels vizinhos
   de lados diferentes × do mesmo lado, na grade do asset) e na passagem 2025 → 2026 (salto do SAB menos o salto das
   estações, 17–31/12/2025 × 1–15/01/2026).
7. **A régua antiga** (D34) fica só como referência.

## Testes novos ligados a este quadro
- **D36:** fator da precipitação (e da radiação solar) por clima, por clima × região e contínuo por pixel, contra o
  fator por região e contra não corrigir, com validação cruzada por blocos de 5° (estações do INMET convencionais e
  automáticas de 2026), no mesmo quadro de estratos.
- **Cascata do histórico (1961–2025):** escoamento (E3 + R2), evapotranspiração real (T2) e umidade do solo (U0T), nas
  bacias e nos pontos do SMAP, no mesmo quadro.

A decisão final é do responsável, olhando as fichas de cada variável.

## Emenda 1 (02/12/2026, ~21h10 de Brasília; antes datada 03/12 por engano): regra de decisão por estrato

Pedido do responsável em 02/12/2026 ("a literatura valida tratar de forma diferente locais onde afetam mais as
correções onde as demais melhoram"). Plano: documento do Claude "SAB: plano para fechar do histórico à previsão
(03/12/2026)". **Quando foi fixada:** depois das fichas E0, E1 e E2 da cascata e antes das fichas E3, E4 e E5. Para a E1
e a E2 a regra vale do mesmo jeito, mas a decisão delas deve dizer que foi aplicada depois de ver os resultados. Base:
correção estratificada ou regionalizada (Ringard et al. 2017; Habib et al. 2014), validação cruzada espacial (Roberts
et al. 2017) e comparações múltiplas (Holm, como no D29).

Uma correção entra num estrato só se cumprir A e B. Os itens C a F dizem o que fazer quando não cumpre.

- **A. Brasil:** a mudança no |viés| do conjunto (bootstrap do item 1, 1.000 sorteios, semente 20261201) tem IC 95%
  inteiro abaixo de zero.
- **B. Veto por estrato:** nenhum estrato que decide piora mais que a margem:
  - variáveis com |viés| em % da soma (precipitação, radiação solar, velocidade do vento a 2 m, ETo, ET real): **3 pontos**;
  - escoamento nas bacias: **3 pontos** de |viés| ou queda de **0,05** na mediana do KGE do estrato;
  - umidade do solo contra o SMAP: piora de **0,005 m³/m³** no ubRMSE mediano do estrato.
- **Estratos que decidem:** a região (5) e o clima pelo índice de aridez do item 2 (5 classes). Litoral × interior,
  altitude, estação do ano, mês e intensidade do dia **só são relatados**; não vetam, para não multiplicar comparações.
  Se um deles piorar mais que a margem, o caso ganha aviso no dicionário.
- **C. Estrato vetado:** a correção não entra nele. O estrato fica sem correção ou com o fator encolhido
  `λ·f + (1 − λ)·1`, com λ ∈ {0; 0,25; 0,5; 0,75} escolhido por validação cruzada por blocos de 5°, desde que o fator
  encolhido cumpra A e B no estrato.
- **D. Estrato pequeno:** com menos de **10** estações (ou 10 bacias, ou 10 pontos SMAP), o estrato não aprova nem veta
  sozinho. Ele segue a decisão da classe de clima a que pertence e recebe aviso.
- **E. Fonte que decide:** decidem as fontes independentes da calibração (ANA, vazão, SMAP; item 3). O INMET, que entrou
  na V1.8, decide só nas variáveis sem outra fonte (radiação solar, velocidade do vento a 2 m, temperaturas, umidade
  relativa) e aparece como apoio na precipitação.
- **F. Selo de confiança no dicionário** (por variável e período):
  - **alta:** validação independente cumpre A e B em todos os estratos que decidem;
  - **média:** cumpre A, com estratos vetados ou pequenos sob aviso, ou só tem validação circular (BR-DWGD × INMET em
    1961–2025);
  - **experimental:** sem referência independente, ou com referências que discordam no sinal.
- Cada ficha continua mostrando o quadro do item 1 ao 7 e, ao lado, o que a régua antiga diria e o que esta regra diz.

Esta emenda não muda código nem dados. A aplicação (rodada estratificada da V1.8 no SAB_SIM) é o passo 3 do plano e
grava só no SAB_SIM. O SAB_V1 só muda com o "pode gravar" do responsável.

## Emenda 2 (02/12/2026, ~21h12 de Brasília; antes datada 03/12 por engano): veto só com piora significativa, e sensibilidade da margem

Escolha do responsável em 02/12/2026, 21h10 (cartão "3 pontos + piora significativa"), antes das fichas E3, E4 e E5.
Os 3 pontos são convenção do projeto (D32; D27 com +3 por região; D30 com 2), não um número da literatura. A literatura
pede que o limiar seja fixado antes e que se mostre se a decisão depende dele (comparação de desempenho: DelSole e
Tippett 2014; Wilks). Por isso o item B da emenda 1 passa a ser:

- **B (novo). Veto por estrato:** um estrato que decide só é vetado se as **duas** condições valerem:
  1. a piora estimada passa da margem da emenda 1 (3 pontos de |viés|; 0,05 no KGE mediano das bacias; 0,005 m³/m³ no
     ubRMSE do SMAP); **e**
  2. o IC 95% da piora no estrato fica **inteiro acima de zero** (bootstrap das estações, bacias ou pontos do próprio
     estrato, 1.000 sorteios, semente 20261201).
  Piora acima da margem com IC que cruza o zero não veta: o estrato entra com aviso.
- **Sensibilidade (só informação, não decide):** cada ficha mostra também a decisão de cada estrato com margens de
  1, 2, 4 e 5 pontos (no KGE: 0,02, 0,03, 0,07 e 0,08; no ubRMSE: 0,002, 0,003, 0,007 e 0,008 m³/m³). Se a decisão
  mudar com a margem, o caso é marcado na ficha e no dicionário.
- O resto da emenda 1 (A, C, D, E, F) continua igual.

## Emenda 3 (02/12/2026, ~23h de Brasília): modelos alternativos nos estratos que pioram (fase A)

Pergunta do responsável (02/12, noite): "onde piora não tem como tentar outros tipos de modelos, o máximo possível para
tentar ajustar sem afetar os degraus que já decidimos?". Escolha no cartão: "Fixar e rodar a fase A". **Fixada antes de
qualquer resultado das alternativas** (o script `pesquisa/cascata/alternativas.py` foi escrito junto com esta emenda e
só foi testado com dados sintéticos). Base: correção por fator, mapeamento de quantis (Gudmundsson et al. 2012), LOCI
(Schmidli et al. 2006), regressão com krigagem dos resíduos (Hengl et al. 2007), validação cruzada espacial aninhada
(Roberts et al. 2017) e Holm. As referências foram citadas de memória e serão conferidas antes de entrar em texto final.

**O que a fase A é e o que não é.** Só compara, nos pontos de estação, modelos de correção que podem substituir o fator
da cascata num estrato. Não muda a cascata E0 → E5, nem o passo 3 (emendas 1 e 2), nem o SAB_SIM ou o SAB_V1. Não
exporta nada no Earth Engine (só lê valores nos pontos, que em geral já estão no cache da cascata). O resultado é uma
**proposta**; levar um modelo para a grade é a fase B, depois da E5, com novo "pode" do responsável.

- **Dados:** valores diários da **E0** (sem correção) nos pontos, em 2026 até o último dia ERA5. Precipitação contra
  INMET convencionais, INMET automáticas e ANA (Sul); radiação solar e velocidade do vento a 2 m contra as INMET
  convencionais. Na E0 a radiação e o vento são os mesmos da E1 e da E2, que só mexem antes deles. Precipitação com os
  meses marcados pelo controle de qualidade de `testes.marcar_qualidade` fora. Defasagem das automáticas e da ANA: a da
  E0 (`resultados_cascata/E0/outros.json`).
- **Medida:** a do D35. Por estação, Σ SAB corrigido ÷ Σ verdade nos meses completos (precipitação: soma, ≥ 28
  dias; radiação e vento: média mensal, ≥ 25 dias). Por estrato, duas leituras:
  - **melhora** pela **mediana do |viés| por estação** (um fator por estrato já zera o |viés| do conjunto no treino; o
    que um modelo alternativo pode ganhar é a diferença entre as estações de dentro do estrato);
  - **veto** pelo **|viés| do conjunto** (emenda 2: piora > 3 pontos com IC inteiro acima de zero).
  - Só relatado, não decide: na precipitação, erro na frequência de dias ≥ 1 mm e viés nos dias com ≥ 30 mm na estação.
- **Lista fixa de candidatos** (nada entra depois de ver resultado):
  - `F0` sem correção;
  - `FR` fator multiplicativo por região (Σ verdade ÷ Σ SAB do treino; é o tipo de correção da cascata e a
    **referência**);
  - `FK` fator por classe de clima (aridez);
  - `FRK` fator por região × clima (célula com menos de 10 estações no treino usa o `FR`);
  - `FS` fator por região × estação do ano, encolhido para o `FR` com peso n ÷ (n + 10) (n = estações da célula);
  - `QM` mapeamento empírico de quantis diário por região (99 quantis; na precipitação, dias secos pelo limiar que
    iguala a frequência de dias < 0,1 mm do treino; acima do último quantil, a razão do último quantil);
  - `LOCI` (só precipitação) por região: limiar de dia com precipitação que iguala a frequência de dias ≥ 1 mm do treino
    e fator que iguala a média dos dias com precipitação;
  - `RK` fator por estação: log(Σ verdade ÷ Σ SAB) do treino regredido em latitude, longitude, altitude, litoral e clima,
    mais os resíduos por inverso do quadrado da distância (vizinhos a até 500 km, mínimo de 3), fator limitado a
    0,5–2.
  - Só referência, não candidato: `CASC`, o valor da etapa da cascata que corrige a variável (E1 precipitação, E2
    radiação, E3 vento), quando o asset existir. No INMET é dentro da amostra (o INMET entrou na V1.8).
- **Validação sem sorte:**
  1. **Fora (teste):** blocos de 5° × 5°; cada bloco é previsto por modelos treinados só com as estações dos outros
     blocos.
  2. **Dentro (escolha):** no treino de cada bloco de fora, validação deixando um bloco de fora escolhe, **por estrato**,
     o candidato com a menor mediana do |viés| por estação. Duas escolhas separadas: por região (`SEL_R`) e por clima
     (`SEL_K`). Estrato com menos de 10 estações no treino fica com o `FR`.
  3. A escolha aninhada (`SEL_R`, `SEL_K`) é o que conta; o desempenho de cada candidato fixo sai só como informação.
  4. **Holm:** para cada variável e fonte, os testes "candidato melhor que o `FR`" (mediana do |viés| por estação) de
     todos os candidatos nos estratos que decidem formam uma família; bootstrap das estações (1.000 sorteios, semente
     20261201) e p unilateral pela aproximação normal (mudança ÷ desvio-padrão do bootstrap).
- **Regra (proposta para a fase B):** um modelo alternativo é proposto para um estrato (região ou clima) só se:
  1. a escolha aninhada for melhor que o `FR` no estrato, com IC 95% da mudança da mediana do |viés| por estação
     inteiro abaixo de zero, e o candidato escolhido na maioria dos blocos tiver p de Holm < 0,05 contra o `FR`;
  2. o |viés| do conjunto não piorar contra o `FR` nem contra o `F0` pela emenda 2 (piora > 3 pontos com IC inteiro
     acima de zero veta);
  3. o estrato tiver pelo menos 10 estações (emenda 1, item D);
  4. na precipitação, onde houver pelo menos 10 estações da ANA no estrato (Sul), a ANA (independente; modelos
     treinados no INMET e aplicados nas estações da ANA) não mostrar piora da mediana do |viés| por estação com IC
     inteiro acima de zero (emenda 1, item E).
  Sem modelo que cumpra tudo, o estrato fica com o que o passo 3 decidir (fator encolhido ou sem correção).
- **Ajustes feitos no teste sintético, antes de qualquer dado real** (registrados para auditoria): (a) no controle
  positivo (fator que muda com a latitude dentro de uma região), o |viés| do conjunto não via a melhora do `RK` (os erros
  das estações se cancelam), por isso a melhora passou para a mediana por estação e o conjunto ficou como veto; (b) com o p
  por contagem do bootstrap (mínimo 1/1001) o Holm de ~70 testes nunca passaria de 0,07, por isso o p usa a aproximação
  normal. Com os ajustes, o sintético propõe o `RK` no estrato com gradiente e nada nos estratos de fator constante.
- **Fase A2 (depois, precisa de leitura nova):** MERGE/CHIRPS como covariável da precipitação, CERES ou nuvens do MODIS
  na radiação, rugosidade pelo MapBiomas no vento (FAO-56), mapeamento de CDF da umidade do solo contra o SMAP (falta o
  SMAP diário por ponto) e balanço no escoamento. Cada uma entra com emenda própria antes de rodar.

## Emenda 4 (03/12/2026, ~06h15 de Brasília): registro datado da troca das réguas pelo quadro de evidências

Escolha do responsável em 03/12/2026, 06h08 (cartão "Decisão 1 de 11: registrar como emenda datada a troca das réguas
pelo D35?", opção "Escrever a emenda agora"). Lista de decisões: `registro/DECISOES_PENDENTES_2026-12-03.md`, ficha 1.
**Esta emenda foi escrita depois de ver os resultados** das réguas antigas e das fichas E0–E5; ela não muda nenhuma
regra, só registra a troca e diz como tratar o que já tinha sido decidido.

- **Quando foi a troca:** 01/12/2026, ~12h30 de Brasília (data registrada no relatório da consolidação de 02/12). Desde
  então o responsável decide pelo quadro de evidências (este protocolo), não por réguas de passar ou não passar.
- **Por quê:** pedido do responsável de analisar os dados como um todo, com o máximo de informação, e decidir no fim
  (cabeçalho deste protocolo). As réguas antigas decidiam por um único número e um único limiar.
- **Decisões tomadas antes pela régua antiga** (fixada antes de cada teste):
  - D12, emenda 7 (teste V4, vazão da ANA 2019–2025): "fica o M0" (`pesquisa/resultados_d12/V4.md`);
  - D14 (`pesquisa/resultados_d14/RESULTADOS.md`): "o T0 fica"; no teste V4, "o T2 é adotado no SAB_V2" (`V4.md`);
  - D17, D24 item A: "o X2c não passa; fica o X1 com aviso" (`pesquisa/resultados_d24/V4.md`);
  - D21, D24 item B: "fica o F0 (sem fusão)" (`pesquisa/resultados_d24/V4.md`);
  - D25: "a V1.8 piora em algum ponto" (precipitação, Sul) e "a transição suave não passa" (precipitação,
    Centro-Oeste) (`pesquisa/resultados_d25/ESTACOES.md`).
- **Regra para reabrir:** essas decisões continuam valendo até o responsável decidir outra coisa pela ficha do caso.
  Cada decisão reaberta mostra, lado a lado, o que a régua antiga disse e o que este protocolo (emendas 1 e 2) diz, com
  a marca "**aplicada depois de ver os resultados**". As contas novas feitas para isso (IC por estrato) usam o mesmo
  bootstrap das emendas 1 e 2 (1.000 sorteios, semente 20261201) e ficam descritas na ficha.
- **O que não muda:** as emendas 1, 2 e 3, as decisões do passo 3 (`pesquisa/resultados_cascata/DECISAO_V18.md`), o
  SAB_SIM e o SAB_V1. Esta emenda só muda texto.

## Emenda 5 (04/12/2026, ~01h45 de Brasília): tratamento por ponto, região ou estrato do que piora (SAB_V2)

Pedido do responsável em 04/12/2026, 01h27 ("Vamos aplicar a correção, os pontos onde pioraram vamos tratar de forma
individual [...] cuidando dos degraus [...] sobre a umidade a mesma coisa e o que está pendente tbm") e 01h29 ("Pode,
salve tudo, colocar rodar tudo no GitHub"); 01h30: vale para todas as variáveis (inventário único em
`registro/TRATAMENTOS_POR_PONTO.md`). **Decisão registrada:** M2 e F2 entram no SAB_V2 pelo D35, **adotado depois de ver
os resultados** (emenda 4); pelas réguas antigas ficariam o M0 (D12, emenda 7) e o F0 (D24, item B). O U0T fica fora até
tratar o degrau de 2015 e o viés seco. Os extremos esperam o item X abaixo. **Nada é gravado no SAB_V1 nem no SAB_V2.**

Regras desta emenda, **fixadas antes de rodar os itens abaixo** (commit desta emenda vem antes do de cada resultado).
Bootstrap, margens e situações das emendas 1 e 2 (1.000 sorteios, semente 20261201; |viés| 3 pontos, KGE 0,05, ubRMSE
0,005 m³/m³; detecção 3 pontos; erro do p99 3 pontos), salvo onde dito.

**Princípio do tratamento individual.** Onde uma correção piora, o tratamento padrão é o **recuo** (volta ao valor sem a
correção naquele lugar), porque não cria método novo ajustado nos mesmos dados. Um tratamento diferente do recuo só entra
se for escolhido numa parte dos dados e confirmado em outra (estações, bacias ou anos que não serviram à escolha).

- **Item M (M2, escoamento):** candidato **M2r** = M2 com recuo para o M0 nas regiões hidrográficas (≥ 5 bacias) onde, no
  teste V4 (2019–2025), a mediana do |viés| piora > 3 pontos ou a do KGE cai > 0,05. Conferência em 2026 (D33 parte D,
  240 bacias; ressalva: o D33 já foi lido no agregado): o M2r entra se o |viés| do Brasil melhorar com IC inteiro do lado
  bom e nenhum estrato (região, clima, região hidrográfica com ≥ 5 bacias) tiver veto. Se o M2r falhar e o M2 passar, fica
  o M2; se os dois falharem, vai ao responsável. Script: `pesquisa/sab_v2/d35_tratamentos.py` (parte M; sem Earth Engine).
- **Item M-grade (M2 nos pixels):** amostra de 1.000 pixels de 0,1° (200 por região, semente 20261204), entradas do D12
  (núcleo) extraídas no pixel como nas bacias, 1991–2026 (a memória e os percentis precisam da série). Conferências: (a)
  meses cortados pela física (escoamento ≤ precipitação) ≤ 5%; (b) fator M2/M0 no limite do modelo (|ln| = ln 4) ≤ 5% dos
  pixel-meses; (c) em cada região, a direção da mudança M2 − M0 (mediana) é a mesma das bacias de 2026. Passa → próxima
  rodada é o asset no SAB_SIM ("pode" próprio já dado: área de teste); não passa → vai ao responsável. Script:
  `pesquisa/sab_v2/m2_pixels.py` (só leitura do Earth Engine).
- **Item F (F2, fusão com a ANA):** as 687 automáticas do INMET são divididas em duas metades por região (semente
  20261204): **escolha** e **conferência**. Candidatos: **F2**; **F2o** = ocorrência do F0 (onde F0 ≥ 1 mm e F2 < 1 mm,
  fica o F0); **F2r** = recuo para o F0 nas regiões onde, na metade de escolha, a detecção ≥ 1 mm piora > 3 pontos com IC
  inteiro do lado ruim. Na escolha, ficam os candidatos com A no |viés| mensal do Brasil e sem veto (região e clima) no
  |viés| nem na detecção; entre eles, o de maior correlação diária. Na conferência, o escolhido precisa das mesmas
  condições; se falhar, fica o F0 com aviso. A régua antiga (D24, B) aparece ao lado. Script: `d35_tratamentos.py` (parte F).
- **Item X (extremos, QM/LOCI):** candidatos ajustados na metade de **escolha**, 2000–2012, e medidos na metade de
  **conferência**, 2013–2026: **QM** (mapeamento de quantis dos dias ≥ 1 mm, região × estação do ano, 0,5 a 99,9%, acima
  do último quantil razão constante), **QMc** (QM com o total do mês do X1 conservado, como o X2c), **LOCI** (limiar de dia
  chuvoso e escala da intensidade por região × mês). Entra o candidato com: erro do p99 do Brasil caindo ≥ 10% (régua do
  D24, mantida) com IC inteiro do lado bom; sem veto no erro do p99 nem no |viés| mensal (região e clima); correlação
  diária do Brasil sem queda > 0,02. Entre os que passam, o de menor erro do p99. Nenhum passa → fica o X1 com aviso.
  Script: `d35_tratamentos.py` (parte X).
- **Item U (umidade do solo):** `pesquisa/solo/degrau_2015_vies_seco.py` (sem Earth Engine). U1: 2015 só é mudança de
  série especial se o IC do degrau ficar fora de zero E o |degrau| de 2015 for o maior dos anos-placebo 2005–2020 ou ≥ 2×
  a mediana deles. U2: o lado do degrau (SAB ou GLDAS) é o de |degrau| maior com IC fora de zero, cada série contra a
  própria climatologia. U3: viés por ponto, região e clima; pontos com |viés| > 0,05 m³/m³ ou |degrau 2015| > 0,02 vão ao
  inventário. O GLDAS é modelo, não verdade: nenhum tratamento é calibrado nele.
- **O que esta emenda não faz:** não grava nada, não muda a V1.8 nem as decisões das fichas 1–12, e não reabre o U0T.
