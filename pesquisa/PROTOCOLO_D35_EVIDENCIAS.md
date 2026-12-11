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

## Emenda 6 (04/12/2026, ~07h40 de Brasília): ajustar o que piorou ou não melhorou, com regras fixadas antes

Pedido do responsável (04/12, 07h11 e 07h13): "Daria para aceitar as correções e tentar ajustar os pontos que pioraram ou
não melhoraram?" e "Faça todos os testes possíveis e vamos analisar os resultados". **Este texto é fixado e enviado ao
GitHub antes de qualquer rodada dos itens abaixo** (o commit desta emenda vem antes do de cada resultado). Valem o
bootstrap, as margens e as situações das emendas 1 e 2 (1.000 sorteios, semente 20261201; |viés| 3 pontos, KGE 0,05,
detecção 3 pontos, erro do p99 3 pontos, ubRMSE 0,005 m³/m³) e as metades da emenda 5 (semente 20261204). **Nada é
gravado no SAB_V1 nem no SAB_V2.** Os candidatos abaixo foram pensados depois de ver os resultados da emenda 5; por isso
cada um é **escolhido numa metade e conferido na outra**, e só conta o que passar na conferência.

- **Item F6 (precipitação, fusão com a ANA):** candidatos novos, contra o F0, nas mesmas metades das 687 automáticas:
  - **F2h** = ocorrência do F0 e quantidade do F2: nos dias em que F0 e F2 têm ≥ 1 mm, vale o F2; em todos os outros
    dias, vale o F0 (a detecção fica a do F0, por construção).
  - **F2reg** = F2 só nas regiões em que, na metade de escolha, o |viés| mensal melhora (mudança < 0) e a detecção não
    tem veto; F0 nas outras.
  Regra (a mesma do item F): na escolha, A no |viés| mensal do Brasil e sem veto (região e clima) no |viés| nem na
  detecção; entre os que passam, o de maior correlação diária; na conferência, o escolhido precisa das mesmas condições.
  Nenhum passa ou o escolhido não se confirma → fica o F0 com aviso. Os quadros por estrato das duas metades são gravados.
- **Item X6 (extremos):** ajuste na metade de escolha, 2000–2012; medida na metade de conferência, 2013–2026; contra o X1:
  - **QMf** = QM com correção da frequência: por região × estação do ano, limiar t da grade com a mesma frequência de dias
    ≥ 1 mm das estações (se a grade tiver menos dias chuvosos, t = 1 mm); dias da grade abaixo de t viram 0; os dias ≥ t
    são mapeados pelos quantis (0,5 a 99,9%) dos dias ≥ 1 mm das estações; acima do último quantil, razão constante.
  - **QMfc** = QMf com o total do mês do X1 conservado (como o QMc).
  - **LOCI95c** = escala do LOCI (região × mês) aplicada só aos dias acima do p95 dos dias ≥ 1 mm da grade (p95 da
    metade de escolha, região × mês), os outros dias sem mudança, e o total do mês do X1 conservado.
  Regra (a mesma do item X): erro do p99 do Brasil caindo ≥ 10% com IC inteiro do lado bom; sem veto no erro do p99 nem
  no |viés| mensal (região e clima); correlação diária do Brasil sem queda > 0,02. **Entre todos os que passam, o QMc da
  emenda 5 incluído (medido de novo na mesma rodada), entra o de menor erro do p99.**
- **Item M6 (escoamento na grade):** com os 922 pixels de 2026 já extraídos (`m2_pixels/pixel_mes_2026.csv`; sem Earth
  Engine). **M2g** = M2 limitado à precipitação do mês (escoamento ≤ precipitação) e **recuo para o M0 no pixel inteiro**
  quando o M2 precisou do limite ou ficou no limite do modelo (|ln fator| = ln 4) em mais de 20% dos meses desse pixel.
  Conferências, em cada metade dos pixels (sorteio por região, semente 20261204), as duas precisam passar:
  (a) volume cortado pelo limite ≤ 5% do volume do M2 nos pixels que ficaram com o M2, em cada região;
  (b) pixel-meses no limite do modelo ≤ 5% nos pixels que ficaram com o M2;
  (c) em cada região, a direção da mudança M2g − M0 (mediana) é a mesma das bacias de 2026 (ou as duas ≈ 0: |mediana|
  < 0,5 mm/mês e |viés| < 1 ponto);
  (d) pixels recuados ≤ 30% em cada região; acima disso a região inteira fica no M0 (e a conferência é refeita sem ela).
  Passa → o M2g pode ir ao SAB_SIM (área de teste) numa rodada própria; não passa → na grade fica o M0.
- **Item U6 (umidade do solo, contra o SMAP L3):** sem Earth Engine; dias de 2024–2025 (escolha) e de 2026 (conferência,
  só `provisoria_era5`), pontos divididos em metades por região (semente 20261204); a conferência usa a outra metade dos
  pontos **e** o ano de 2026. Candidatos contra o U0:
  - **U0Tn** = U0T (teto na porosidade) só no Norte; U0 nas outras regiões;
  - **U0b** = U0 menos o viés médio SAB − SMAP L3 por região × mês, estimado na metade de escolha em 2024–2025, limitado
    a [0,02; porosidade];
  - **U0Tnb** = U0Tn e depois U0b.
  Métricas por ponto (≥ 30 dias): |viés|, ubRMSE e r das anomalias contra o SMAP L3. Regra: A no |viés| (U0b, U0Tnb) ou
  no ubRMSE (U0Tn) do Brasil; sem veto em região e clima no |viés| (margem 0,01 m³/m³) nem no ubRMSE (0,005); r das
  anomalias do Brasil sem queda > 0,02. Na escolha (metade de escolha, 2025 medido com o viés de 2024) e na conferência
  (outra metade, 2026). Entre os que passam nas duas, o de menor ubRMSE; empate (≤ 0,002) → o mais simples (U0Tn, U0b,
  U0Tnb). Também é medido, só para leitura, o viés SAB − SMAP por região (comparar com o viés contra o GLDAS da emenda 5).
- **Item K6 (pontos da K19, UR e vento de 2026):** a K19 já mediu, num teste separado (2024–2025, 150 pixels A, nunca
  usados no ajuste), a correção só na média (atual) × mapeamento de quantis (EQM) para chuva, Tmax, Tmin, UR, radiação e
  vento. Leitura com regra fixada aqui (sem nova rodada): para cada variável o EQM é recomendado ao motor (2026+) se o
  erro diário cair, a razão dos desvios ficar mais perto de 1 e a correlação não cair mais de 0,02; senão fica a correção
  atual. É mudança do motor: só com "pode" próprio do responsável, depois da V1.8 gravada.
- **Relatório único:** `registro/RELATORIO_UNICO_2026-12-04.md` (e cópia em `/mnt/project-files/resultados/`): como era
  (V1.7), o que mudou (V1.8 e cada correção), como está cada teste por ponto e região, e a recomendação.
- **O que esta emenda não faz:** não grava nada, não muda a V1.8, não reabre as decisões da emenda 5 fora dos itens acima.

## Emenda 7 (04/12/2026, ~10h32 de Brasília; antes dizia ~10h45 por erro meu): o maior número de tratamentos individuais onde ainda piora, regras fixadas antes

Pedido do responsável (04/12, 10h27): "Vamos manter a regra e tratar onde piora de forma individual da melhor forma
possível com o maior número de tratamentos possíveis e verificar o que fica melhor [...] fazer todos os testes
possíveis". **As regras das emendas 1, 2, 5 e 6 (incluindo o D35) ficam como estão.** Este texto é enviado ao GitHub
**antes** de qualquer rodada dos itens abaixo (o commit desta emenda vem antes do de cada resultado). Valem o bootstrap,
as margens e as situações das emendas 1 e 2 (1.000 sorteios, semente 20261201) e as metades da emenda 5 (semente
20261204). **Nada é gravado no SAB_V1 nem no SAB_V2; o motor, a configuração e os dados de produção não mudam.**

Princípios (contra o ajuste sob medida): (i) cada candidato tem forma fixada aqui, com no máximo um parâmetro por região
(ou região × mês/estação), estimado só na metade de **escolha**; (ii) só conta o que passar na **conferência** (outra
metade de estações, pontos, pixels ou outro conjunto independente); (iii) além dos candidatos únicos para o Brasil, há
um **composto por região** ("o melhor em cada lugar"): em cada região, entre os candidatos do item, fica o que, **na
metade de escolha**, não tem veto naquela região e tem a melhor métrica principal (empate dentro de 0,5 ponto ou 0,002
m³/m³ → o mais simples, na ordem listada); o composto é então conferido na outra metade como qualquer candidato;
(iv) **sensibilidade:** as rodadas dos itens F7 e X7 repetem a escolha e a conferência com outra divisão das estações
(semente 20261205), só para leitura; se o vencedor tiver veto nessa divisão, entra **com aviso**; (v) ressalva: as
metades de conferência dos itens F e X já foram lidas para os candidatos das emendas 5 e 6 (não para os desta emenda).

- **Item F7 (precipitação, fusão com a ANA; fila do GitHub, dados grandes do D24):** contra o F0, nas metades da emenda 5:
  - **F2hc** = F2h (emenda 6) com o total de cada estação-mês do F2 conservado (multiplica os dias do F2h pelo
    Σ F2 ÷ Σ F2h do mês);
  - **F2oc** = F2o (emenda 5) com o total do mês do F2 conservado;
  - **F2w** = 0,5 × F0 + 0,5 × F2 (mistura ponderada fixa);
  - **F2t** = F2 com limiar de ocorrência por região × estação do ano: t = quantil da grade F2 (metade de escolha,
    2000–2026) com a mesma frequência de dias ≥ 1 mm das estações (t ≤ 1 mm; se a F2 já tiver dias chuvosos
    suficientes, t = 1); dias com t ≤ F2 < 1 mm passam a 1 mm; depois, o total do mês do F2 conservado;
  - **F7reg** = composto por região (princípio iii) entre F0, F2, F2hc, F2oc, F2w, F2t, F2h; métrica principal |viés|
    mensal, veto em |viés| ou detecção da região exclui.
  Regra (a do item F): na escolha, A no |viés| mensal do Brasil e sem veto (região e clima) no |viés| nem na detecção;
  todos os que passam na escolha são medidos na conferência; **entra, entre os que passam também na conferência, o de
  maior correlação diária na escolha**. Nenhum → fica o F0 com aviso.
- **Item X7 (extremos; fila do GitHub):** ajuste na metade de escolha (2000–2012), medida na conferência (2013–2026),
  contra o X1:
  - **QMfc90** e **QMfc95** = QMf (emenda 6) aplicado só aos dias acima do p90 / p95 dos dias ≥ 1 mm da grade (região ×
    estação, metade de escolha, 2000–2012), outros dias sem mudança, total do mês do X1 conservado;
  - **QMc95** = QM (emenda 5) só acima do p95, total do mês conservado;
  - **LOCI90c** = como o LOCI95c, com o p90;
  - **X7reg** = composto por região entre LOCI95c, QMfc, QMfc90, QMfc95, QMc95, LOCI90c: em cada região, na metade de
    escolha medida em 2013–2026, o de menor erro do p99 sem veto (p99 e |viés|) e com queda da correlação ≤ 0,02 na
    região; nenhuma → X1 na região.
  Regra (a do item X): erro do p99 do Brasil caindo ≥ 10% com IC inteiro do lado bom; sem veto no erro do p99 nem no
  |viés| mensal (região e clima); correlação diária do Brasil sem queda > 0,02. **Entre os que passam (o LOCI95c medido
  de novo na mesma rodada), entra o de menor erro do p99.**
- **Item M7 (escoamento na grade, 922 pixels de 2026, sem Earth Engine):** metades de pixels da emenda 6:
  - **M2gNS** = M2g (emenda 6) só no Norte e no Sul; M0 nas outras regiões;
  - **M2pm** = recuo por pixel-mês: M2 onde o M2 ≤ precipitação do mês e fora do limite do modelo; M0 nos outros meses;
  - **M2s** = fator do M2 pela metade (ln fator × 0,5), limitado à precipitação do mês;
  - **M7reg** = composto por região, na ordem M2g, M2s, M2pm, M0: o primeiro que passa nas conferências da região na
    metade de escolha.
  Conferências por região (as da emenda 6): (a) volume cortado ≤ 5% do volume do candidato; (b) pixel-meses no limite do
  modelo ≤ 5%; (c) direção da mudança candidato − M0 (mediana) igual à das bacias de 2026 (M2 − M0), ou as duas ≈ 0;
  (d) pixels recuados (M2g) ou **pixel-meses recuados (M2pm)** ≤ 30%. Passa na escolha **e** na conferência → pode ir ao
  SAB_SIM numa rodada própria. Entre os que passam, o que mantém o M2 em mais regiões; empate → o de menor volume cortado.
  Ressalva: a grade só confere a física; a melhora contra a vazão vem das bacias (M2r).
- **Item U7 (umidade do solo, contra o SMAP L3, sem Earth Engine):** mesmas metades e anos da emenda 6:
  - **U0bc** = U0 menos o viés SAB − SMAP por região × clima × mês (célula com < 30 pares ponto-dia → região × mês);
  - **U0b50** = U0 menos metade do viés do U0b (encolhimento fixo, menos dependente do SMAP sob floresta);
  - U0b (emenda 6) medido de novo. Regra da emenda 6 (A no |viés|, sem veto, r das anomalias sem queda > 0,02; entre os
    que passam nas duas metades, o de menor ubRMSE; empate ≤ 0,002 → o mais simples: U0b, U0b50, U0bc).
- **Item S7 (precipitação do Sul na V1.8, sem Earth Engine):** a V1.8 sobe o total no Sul (automáticas +3,7% → +12,7%).
  Candidatos: V1.8 com o efeito do fator do Sul encolhido, s_λ = s_V1.7 × (s_V1.8 ÷ s_V1.7)^λ por estação, λ ∈ {0; 0,25;
  0,5; 0,75; 1} (λ = 1 é a V1.8, λ = 0 é a V1.7; aproximação pelo total do período). **Escolha:** metade de escolha das
  automáticas do Sul (sorteio da emenda 5), λ de menor |viés| mediano. **Conferência:** (1) a outra metade das
  automáticas do Sul e (2) os 45 postos da ANA no Sul (independentes). Entra o λ escolhido se, contra a V1.8, nas duas
  conferências o |viés| não tem veto e em pelo menos uma melhora com IC inteiro do lado bom; senão fica a V1.8 com aviso.
  Leitura ao lado: convencionais do Sul (diário, D25; não independentes).
- **Item W7 (velocidade do vento a 2 m na V1.8, sem Earth Engine):** convencionais do INMET de 2026 (D25, diário), metades
  por região (semente 20261204). Achado a conferir (só leitura, antes): o KGE do conjunto do Brasil cai 0,47 → 0,41 com a
  V1.8 embora o KGE do Nordeste suba; hipótese: efeito de juntar regiões (o Norte e o Centro-Oeste seguem +28% e +38%).
  Candidatos contra a V18S (W0):
  - **Wa** = no Nordeste, correção aditiva com a mesma mudança média da V1.8 por mês (preserva a variabilidade da V1.7);
  - **Wr** = V18S mais fator por região (Σ estação ÷ Σ SAB, metade de escolha, 2026) nas regiões fora do Nordeste em que
    o viés da metade de escolha passa de 10%;
  - **Wra** = Wr com correção aditiva nessas regiões.
  Métricas por estação (mensal): |viés| (margem 3 pontos) e KGE (margem 0,05). Regra: A no |viés| do Brasil contra a W0
  e sem veto (região) no |viés| nem no KGE, na conferência; entre os que passam, o de maior KGE mediano. Ao lado: KGE do
  conjunto do Brasil e sensibilidade temporal (fator de jan–jun aplicado a jul–nov). Ressalva: as convencionais entraram
  na calibração da V1.8 no Nordeste; mudança do vento fora do Nordeste em 2026+ é mudança do motor ("pode" próprio).
- **Item Q7 (controle de qualidade das estações que mais pioram, sem Earth Engine):** para cada estação com total de 2026
  (automáticas, convencionais, ANA), r_i = ln(SAB ÷ estação) na V1.7; a estação é **marcada** se |r_i − mediana dos r
  das 5 vizinhas mais próximas da mesma rede a ≤ 150 km| > ln 2 (discorda do SAB duas vezes mais que as vizinhas);
  com < 3 vizinhas, não julgada. Estação marcada sai das medidas (não da grade). Recuo no pixel só se ≥ 2 estações não
  marcadas a ≤ 50 km pioram mais que a margem com a V1.8. Ao lado: os quadros da V1.7 → V1.8 por região sem as marcadas.
- **Item K7 (K19, chuva fora do EQM):** sem rodada nova: a K19 já exclui a chuva do EQM; a chuva no motor segue a correção
  atual. O EQM com correção de frequência da chuva é o mesmo princípio do QMf/QMfc (item X7) e só seria levado ao motor
  se um QMf passar aqui. Também se registra (leitura) que a K21 de 08/11 tinha tirado o vento do EQM (viés +0,085 →
  +0,107 m/s), o que a K19 D5 de 2024–2025 contradiz: a decisão do vento no motor pede essa conciliação antes.
- **Saídas:** `pesquisa/resultados_sab_v2/E7_*.md` e `.csv`; comparativo único em `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md`
  (cópia em `/mnt/project-files/resultados/`); inventário `registro/TRATAMENTOS_POR_PONTO.md` atualizado.
- **O que esta emenda não faz:** não grava nada, não muda a V1.8, nem o motor, nem decisões anteriores fora dos itens.

## Emenda 8 (04/12/2026, ~10h44 de Brasília): as outras pioras (todas as variáveis e métricas), regras fixadas antes

Pedido do responsável (04/12, 10h43): "Preciso que análise todos as outras variações que pioraram também". Varredura
feita antes desta emenda (só leitura): comparei E0 × V18S em `resultados_cascata/METRICAS_COMPLETAS.csv` (todas as
variáveis, fontes, escalas e regiões; piora = |viés| ou viés +1 ponto, r/KGE/NSE −0,02, RMSE/MAE +2%) e as fichas da
`V18S.md`. Pioras que ainda não tinham tratamento: (1) precipitação **diária** no Nordeste, Centro-Oeste e Sul (MAE,
RMSE e NSE pioram com o fator da V1.8, embora o total do mês melhore no NE e CO); (2) escoamento: 57 de 240 bacias
pioram na V1.8 (as piores no Parnaíba, códigos 33…) e o NSE mensal do Nordeste cai −0,30 → −0,60. Sem piora a tratar:
radiação (igual), ETo (melhora; c:82690 +3,3 e mês 9 +0,8 abaixo da margem), temperaturas e umidade relativa (a V1.8 não
muda; a K19 mostra o EQM melhorando as cinco variáveis). Valem as emendas 1, 2, 5, 6 e 7. **Nada é gravado.**

- **Item P8 (precipitação diária na V1.8; convencionais do D25, 2026, diário; metades por região, semente 20261204;
  regiões em que a V1.8 muda: Nordeste, Centro-Oeste, Sul):** candidatos contra a V18S, todos com o mesmo total de
  cada estação-mês da V18S exceto o Pλ:
  - **Pλ** = efeito do fator pela metade (V1.7 × (V18S ÷ V1.7)^0,5, dia a dia);
  - **Pa** = a mudança do mês da V18S somada em partes iguais aos dias com V1.7 ≥ 1 mm (se o mês não tiver dia
    chuvoso, fica a V18S; nunca abaixo de 0);
  - **Pt** = a mudança do mês aplicada só aos dias com V1.7 ≥ 10 mm, por fator que conserva o total do mês da V18S (sem
    dia ≥ 10 mm, fica a V18S).
  Métricas por estação: MAE diário (margem 0,1 mm/dia), NSE diário (margem 0,05), |viés| mensal (margem 3 pontos).
  Regra: em cada metade, A no MAE diário do conjunto das três regiões e sem veto (região) no MAE, NSE ou |viés|; entra o
  que passa nas duas metades com o menor MAE na conferência; empate (≤ 0,02 mm/dia) → o mais simples (Pλ, Pa, Pt).
  Ressalva: as convencionais entraram na calibração da V1.8 (não independentes); o resultado é para a V1.9.
- **Item B8 (escoamento da V1.8; 240 bacias de 2026, total do período):** metades de bacias por região (semente
  20261204). Candidato **Br** = recuo para a V1.7 nas regiões hidrográficas (≥ 3 bacias na metade de escolha) em que a
  mediana do |viés| piora > 3 pontos na metade de escolha; **Bλ** = efeito da V1.8 pela metade nessas mesmas regiões.
  Regra: na conferência, as regiões tratadas (juntas) melhoram o |viés| com IC inteiro do lado bom contra a V18S e o
  Brasil não tem veto; entre os dois, o de menor |viés| nas regiões tratadas. O NSE mensal do Nordeste pede a série
  mensal das bacias (cache da fila): fica registrado, sem rodada aqui.
- **O que esta emenda não faz:** não grava nada, não muda a V1.8 que será gravada hoje (decisão das 10h42) nem o motor.

## Emenda 9 (08/12/2026, ~13h50 de Brasília): V1.9 na grade (simulação e testes antes da gravação), regras fixadas antes

Pedidos do responsável (08/12): "Porque não junta o 1.8 e 1.9 em uma só para corrigir tudo de uma vez?" e "Faça todos
os testes para a gravação anterior do v2 e vamos finalizar isso hoje, caso precise de ajustes pontuais já vamos fazer
tbm". A V1.9 junta a V1.8 (V18S, gravada em 04/12) com o que as emendas 7 (S7) e 8 (P8) já decidiram, numa gravação só
de 2026 (os 327 dias V1.8 e os dias novos que o motor gravou como V1.7). **Nada é gravado no SAB_V1 nesta emenda**: só
o SAB_SIM/V19S; a troca pede o "pode gravar" do responsável depois do relatório.

- **O que muda da V18S para a V19S (só a precipitação; o resto é a mesma conta):** o fator diário da precipitação de
  cada região, f, vira f^e antes da transição suave das divisas (D26): **Sul e = 0** (sem fator: λ = 0 do S7),
  **Nordeste e Centro-Oeste e = 0,5** (Pλ do P8), Norte e Sudeste e = 1 (o fator já é 1). O escoamento é refeito pela
  mesma conta da V1.8 (depende da precipitação). Mesmos 350 dias de `resultados_cascata/dias.json`, a partir da E0.
- **Conferência técnica (V19S × V18S × E0, 11 dias ERA5, um por mês, 5 mil pixels sorteados por dia):**
  (T1) bandas que não dependem da precipitação iguais à V18S (|diferença| ≤ 0,001); (T2) nos pixels longe das divisas
  (razão V18S ÷ E0 igual ao fator da região a 1e-4) com E0 ≥ 0,5 mm: V19S ÷ E0 = f^e a 0,001 em ≥ 99% dos pixels de
  cada região (≥ 50 pixels por região); (T3) mesmo número de pixels com dado que a V18S. Falhou uma: para e conserta
  (erro de conta, não de decisão).
- **Conferência estatística (V1.8 → V1.9, 2026, dias ERA5, os mesmos pares estação × SAB dos testes da cascata, depois
  do controle de qualidade):** por estação, |viés| do total nos meses completos (pontos de %) e MAE diário (mm/dia);
  mudança = mediana V1.9 − mediana V1.8, IC 95% por bootstrap de blocos de 2° (1000 sorteios, semente 20261208).
  Classes do D38: **melhora** (IC inteiro < 0), **não inferior** (limite de cima do IC < margem), **pior** (o resto).
  Margens do D38/P8: |viés| 3 pontos; MAE 0,1 mm/dia.
  - **Regiões tratadas, com as fontes das decisões que as criaram:** Sul (S7): automáticas do Sul e ANA no Sul
    (independente); Nordeste e Centro-Oeste (P8): convencionais da região. A região **entra** se todas as duas métricas
    de todas as fontes dela (com ≥ 5 estações) forem melhora ou não inferior, e ao menos uma for melhora.
  - **Guarda do Brasil:** automáticas (todas) e bacias (|viés| do escoamento, 240 bacias de 2026): não inferior.
  - **Só leitura (não decide):** convencionais do Sul (8 estações), automáticas do Nordeste e do Centro-Oeste, as
    outras variáveis (iguais por construção), degraus nas divisas.
- **Ajuste pontual (uma vez, fixado agora):** região que não entra volta ao fator da V1.8 (e = 1) e a V19S é refeita só
  com essa mudança, com a conferência técnica de novo. Se a guarda do Brasil falhar, nada é ajustado sozinho: vai ao
  responsável.
- **Depois (com a V1.9 aprovada aqui):** prova da V1.9 diária (refaz 2 dias pelo caminho diário e compara com a V19S;
  diferença ≤ 0,001) e o motor do sab-motor aceitar os dias 'V1.9' (PR, o responsável junta). Só então o "pode gravar":
  cópia de segurança da V1.8 de 2026 → troca pela V19S → conferência pixel a pixel → dias novos pela V1.9 diária.

## Emenda 10 (08/12/2026, ~14h05 de Brasília): onde a V1.9 piora, tratamento individual pela literatura, regras fixadas antes

Pedido do responsável (08/12, ~14h): "Aonde piora vamos tratar de forma individual conforme a literatura e todas as
métricas estatísticas respeitando as regras de número de dados diários e mensais". Fixada **antes** de sair qualquer
resultado da V19S (só o ensaio de 2 dias tinha terminado, sem métricas). Vem depois da emenda 9 (a decisão por região
fica como está); esta emenda trata o que **ainda piora** dentro da V1.9. Nada é gravado no SAB_V1.

- **Dados (regras de número de dados, as da emenda 12 do D37 / OMM-1203 e WMO-341):** escala diária = só dias com par
  estação × SAB (depois do controle de qualidade e do deslocamento do dia); **mês válido** = ≥ 90% dos dias do mês com
  par e no máximo 3 dias seguidos sem par (`d37_m1.mensal_tab`, fmin 0,9, gmax 4); estação entra com ≥ 6 meses válidos
  (2026, dias ERA5 até 23/11); estrato com ≥ 5 estações (bacias: ≥ 5 bacias, cada uma com ≥ 6 meses de vazão). Fontes:
  automáticas e convencionais do INMET, ANA no Sul (independente), vazão da ANA (independente); as 22 estações
  reprovadas pelo controle de qualidade do D38 (Durre et al., 2010) ficam fora das métricas, não da grade.
- **Todas as métricas** (diária e mensal): viés e |viés| do total (%), MAE, RMSE, ubRMSE, r de Pearson, KGE de 2012
  (Kling et al., 2012, com r, β e γ) e NSE; na precipitação também detecção de dia chuvoso (≥ 1 mm, ETCCDI: POD, FAR e
  CSI) e erro do p99 (%). Escoamento: mensal por bacia (|viés|, NSE, KGE, r).
- **Onde piora:** estrato região × clima (aridez; as duas classes que o motor já aplica pixel a pixel, `sim.lam_img`) em
  que a V1.9 fica **pior com IC 95% inteiro do lado ruim** (bootstrap de blocos de 2°, 1000, semente 20261208; emenda 2)
  em alguma métrica, contra a V1.8 (no ar) **ou** contra a V1.7 (E0, sem correção).
- **Tratamentos candidatos (só os que o motor consegue aplicar todo dia, pixel a pixel):**
  - **Precipitação e velocidade do vento a 2 m (escala linear com encolhimento, Teutschbein e Seibert, 2012; Schmidli
    et al., 2006):** no estrato, efeito da correção da V1.9 encolhido, x = E0 × F^μ, μ ∈ {0 (= V1.7); 0,25; 0,5; 0,75;
    1 (= V1.9)} e, na precipitação, também o fator inteiro da V1.8.
  - **Garoa (dias < 1 mm; "drizzle effect", Dai, 2006; ajuste da frequência do LOCI, Schmidli et al., 2006):** por
    região, limiar t ∈ {0,1; 0,2; 0,3; 0,5; 0,7; 1,0} mm abaixo do qual o dia vira 0 e fator k nos dias ≥ t que conserva
    o total do estrato na metade de escolha; t = o que iguala a frequência de dias ≥ 1 mm da estação.
  - **Escoamento:** no estrato da bacia (região × clima do exutório), efeito da V1.9 sobre a V1.7 encolhido,
    esc = E0 + μ (V1.9 − E0), μ ∈ {0; 0,25; 0,5; 0,75}.
  - **Ponto isolado (estação):** não há correção diária por estação que o motor aplique (precisaria do dado da estação
    todo dia); estação que piora e passou no controle de qualidade fica com **aviso** na V1.9 e entra na fusão com os
    pluviômetros do SAB_V2 (F2w, P1 decidido hoje pelo D38).
- **Escolha e conferência:** estações (e bacias) divididas em duas metades por blocos de 2° (semente 20261208). Na
  metade de escolha, o candidato de menor MAE diário (escoamento: menor |viés|; garoa: o t da frequência) sem piora
  significativa em outra métrica. Na metade de conferência, entra se: (a) a métrica que piorou deixa de piorar
  significativamente contra a referência que acusou a piora; (b) nenhuma métrica piora significativamente contra a
  V1.9; (c) no Sul, a ANA (independente) não piora significativamente. Empate (diferença ≤ margem do D38) → o mais
  simples (μ maior, isto é, mais perto da V1.9). Margens do D38: |viés| 3 pontos; MAE e RMSE 2%; r 0,02; KGE e NSE
  0,05; CSI 0,02; p99 3 pontos.
- **Sem candidato que passe:** o estrato fica na V1.9 **com aviso** (registrado com as métricas), e vai ao tratamento
  do SAB_V2.
- **Depois:** os tratamentos aceitos entram juntos numa rodada SAB_SIM/V19T (só SAB_SIM), com a conferência técnica e
  a conferência estatística da emenda 9 de novo (V19T contra a V1.8 e a V1.7); só então o "pode gravar".

## Emenda 11 (08/12/2026, ~14h10 de Brasília): todas as variáveis, com todos os dados que já temos (V1.10), regras fixadas antes

Pedidos do responsável (08/12): "Vai fazer isso em todas as variareis e com todos os dados que já temos?" e "Sim, pode
fazer a emenda 11 e seguir com a V1.9". A V1.9 (emendas 9 e 10) segue como está e pode ser gravada antes; esta emenda
prepara a **V1.10**: as mesmas regras de tratamento individual, agora em todas as variáveis do SAB de 2026 e com todas
as fontes que já estão no repositório ou nos artefatos. Fixada antes de qualquer resultado desta emenda. Nada é
gravado no SAB_V1 (só SAB_SIM/V110).

- **Fontes (todas as que já temos para 2026), regra de dados da emenda 10 (mês válido ≥ 90% dos dias com par e no
  máximo 3 dias seguidos sem par; estação com ≥ 6 meses válidos; estrato com ≥ 5 estações; sem as reprovadas do D38):**
  - INMET **automáticas, todas as variáveis** (pares do D37 M1, 686 estações, 2000–2026: temperatura máxima e mínima do
    ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar, velocidade do vento a 2 m,
    evapotranspiração de referência, precipitação, pressão de vapor real do ar);
  - INMET **convencionais** (precipitação, radiação solar, velocidade do vento a 2 m, evapotranspiração de referência);
  - **ANA** no Sul (precipitação, independente) e **vazão da ANA** em 240 bacias (escoamento, independente);
  - **SMAP L3** (umidade volumétrica do solo 0–5 cm, independente);
  - **bases em grade** (MSWEP, CHIRPS, CPC, GLDAS, TerraClimate, MODIS, SMAP L4, GLEAM): **só leitura**, pelos resultados
    que já saíram (D23, D37 E13 e T4). São modelos ou misturas, não verdade de chão; não decidem.
- **Variáveis que a V1.9 muda** (precipitação, velocidade do vento a 2 m, escoamento): as regras da emenda 10, agora
  também com as automáticas na velocidade do vento a 2 m.
- **Variáveis que a V1.9 não muda** (temperatura máxima e mínima do ar, umidade relativa do ar, radiação solar; o déficit
  de pressão de vapor e a evapotranspiração de referência são **refeitos** delas pela FAO-56, eq. 11–13 e 6, e
  conferidos como derivadas):
  - **Onde piora:** estrato região × clima em que 2026 fica pior que 2000–2025 nos mesmos meses e nas mesmas estações
    (IC 95% inteiro do lado ruim, blocos de 2°) em alguma métrica, **ou** em que o viés mediano de 2026 tem o IC 95%
    inteiro além da incerteza de medida da OMM (WMO-No. 8, anexo 1.A): temperaturas 0,2 °C; umidade relativa 3 pontos;
    radiação solar 5%; velocidade do vento 0,5 m/s.
  - **Candidatos (Teutschbein e Seibert, 2012; Gudmundsson et al., 2012), por célula região × clima:** escala linear
    constante (aditiva nas temperaturas e na umidade relativa; multiplicativa na radiação e no vento), a mesma pela
    metade, e mapeamento empírico de quantis por decis (EQM). Umidade relativa limitada a 1–100%; radiação ≥ 0.
  - **Escolha e conferência (amostra dividida no espaço e no tempo, Klemeš, 1986):** ajuste na metade de escolha das
    estações (blocos de 2°) com os meses de janeiro a junho de 2026; conferência na outra metade com os meses de julho
    em diante. Entra se: (a) a piora que acusou deixa de ser significativa; (b) nenhuma métrica fica significativamente
    pior que a V1.9, inclusive no déficit de pressão de vapor e na evapotranspiração de referência refeitos; (c) as
    convencionais (radiação, vento, ETo), quando houver ≥ 5 no estrato, também não pioram. Empate (dentro das margens
    do D38) → o mais simples (sem correção, metade, escala linear, EQM).
- **Umidade volumétrica do solo 0–5 cm:** o U0b (viés por região e mês ajustado no SMAP 2024–2025) já decidido pelo D38
  para 2026 ("executar com aviso onde não há veto"): entra fora do Norte e do clima muito úmido (os vetos no r).
- **Evapotranspiração real e temperaturas do solo e da folha:** sem verdade de chão em 2026 que decida (só modelos);
  ficam como estão, com aviso, e vão ao SAB_V2.
- **Estação isolada:** como na emenda 10 (aviso; fusão do SAB_V2).
- **Depois:** os tratamentos aceitos vão juntos à SAB_SIM/V110 (a partir da V1.9 escolhida), com a conferência técnica
  e a estatística (V110 contra a V1.9 e a V1.8, todas as variáveis e fontes); a gravação da V1.10 pede outro "pode
  gravar".

## Emenda 11-a (08/12/2026, ~14h15, Brasília): não haverá V1.10; tudo o que passa da V1.9 vai ao SAB_V2
- **Palavras do responsável:** "Após o v1.9 será tudo aplicado no V2 como estamos fazendo. Que o v2 irá gravar tudo,
  histórico + 2026 e previsão. Você tem várias fontes de dados e não deve ser específico as estações da Ana. Por isso
  estamos montando o V2 para corrigir tudo que for necessário acima do V1.9."
- **O que muda:** a emenda 11 fica **sem efeito** antes de qualquer resultado (nenhum código dela foi rodado nem
  publicado). Não existe V1.10 nem `SAB_SIM/V110`. A V1.9 (emendas 9 e 10) é a **última versão do SAB_V1**, só em 2026.
- **Para onde vai:** a correção de todas as variáveis, com todas as fontes juntas (automáticas e convencionais do
  INMET, ANA, vazão das bacias, SMAP; bases em grade só como leitura), no histórico 1961–2025, em 2026 e na previsão, é
  o que já está fixado no **D37** (emendas 1 a 13) e no **§6 do D38** (tratamento individual por variável × período ×
  estrato). Nenhuma fonte decide sozinha: na precipitação do Sul, por exemplo, o §6 do D38 usa a colocação tripla
  automáticas × ANA × SAB.

## Emenda 12 (09/12/2026, ~06h20 de Brasília): V1.9 revista em todas as regiões e variáveis, com o máximo de dados e regras de homogeneidade, fixadas antes
- **Palavras do responsável (09/12):** "Quero que revise todas as regiões para v1.9 e vamos tratar os dados onde piora
  de forma individual, nem que busquemos dados da Ana, inmet, simepar e demais estações automáticas ou não"; "tínhamos
  combinados de usar o maior número de dados certo?"; "Incluir todas as variáveis ou o máximo possível"; sobre as cinco
  regras de homogeneidade e o peso das redes: "Pode" ("Se for preciso download manual vamos fazendo com o que temos").
- **O que muda:** a emenda 11-a (V1.9 = última versão do SAB_V1, só a precipitação de três regiões) fica superada **só
  para a V1.9**: a V1.9 é revista nas 5 regiões × clima e em todas as variáveis que têm verdade de chão em 2026. O
  resto (histórico, previsão, fusão) continua no SAB_V2 (D37, §6 do D38). Fixada **antes** de qualquer dado novo ser
  baixado ou medido; a decisão de 09/12 05h18 (`V19_DECISAO.md`: as três regiões voltam ao fator da V1.8) é o ponto de
  partida, isto é, **a referência é a V1.8 (V18S)** e a V1.7 (E0) é a base sem correção. Nada é gravado no SAB_V1:
  só o SAB_SIM/V19R; a troca pede outro "pode gravar".
- **Fontes (máximo de dados, corte fixo em 30/11/2026, dias ERA5 até essa data):**
  - precipitação: INMET automáticas (`a:`) e convencionais (`c:`), **ANA telemétricas do Brasil todo** (`t:`, as 5.527
    estações ativas de `ListaEstacoesTelemetricas`, baixadas agora de 01/01 a 30/11/2026; substituem as 45 do D32) e
    **ANA convencionais** (`p:`, os pluviômetros do D17, Release `pacotes-2026-12-07`, os dias de 2026 que houver);
  - temperatura máxima e mínima do ar, umidade relativa do ar, radiação solar, velocidade do vento a 2 m, déficit de
    pressão de vapor e evapotranspiração de referência: INMET automáticas (D37 M1) e, na radiação, no vento e na ETo,
    também as convencionais (pares da cascata);
  - umidade volumétrica do solo 0–5 cm: SMAP L3 (independente); escoamento: vazão da ANA em 240 bacias (guarda);
  - Simepar, Cemaden e redes estaduais: só entram se o acesso for aberto sem contornar bloqueio (regra 4); se não,
    ficam registradas como pedido a fazer, com aviso. Bases em grade (MSWEP, GLDAS etc.): só leitura.
  - o que não puder ser baixado agora (INMET de novembro, que depende de download manual) fica fora, com aviso; não
    se espera por ele.
- **Cinco regras de homogeneidade (iguais para todas as fontes):**
  1. **pareado:** toda comparação é no mesmo par estação × dia (as versões comparadas veem exatamente os mesmos dias);
  2. **mesmo controle e mesma regra:** dia acima de 500 mm vira falta; meses suspeitos pela `testes.marcar_qualidade`
     rodada com **todas as redes juntas** (parada, persistência ≥ 5 dias, pico contra os vizinhos a 50 km); as 22
     reprovadas do D38 fora; alinhamento do dia (estação D ↔ SAB D−1, D ou D+1) escolhido **por rede** pela maior
     correlação diária mediana na E0 e mantido nas outras versões; mês válido ≥ 90% dos dias com par e no máximo 3
     seguidos sem par; estação com ≥ 6 meses válidos; estrato com ≥ 5 estações;
  3. **corte fixo:** só dados até 30/11/2026; o arquivo congelado de cada rede tem o SHA-256 registrado em
     `V19R_DADOS.md` antes da análise;
  4. **duas leituras obrigatórias:** (L1) máximo de dados (cada estação com todos os seus meses válidos) e (L2) janela
     comum **janeiro a junho de 2026** (todas as redes têm dado). Um tratamento **só entra se as duas leituras o
     aprovarem com o mesmo candidato**; se discordarem, a célula fica na V1.8 com aviso de tratamento individual;
  5. **por mês e por estação do ano:** o relatório traz cada célula tratada mês a mês e em DJF, MAM, JJA e SON (só
     leitura, não decide).
- **Peso das redes pela colocação tripla** (Stoffelen, 1998; McColl et al., 2014), só na precipitação: em cada região,
  por rede, com os dias pareados estação × V1.7 (ERA5-Land) × CHIRPS diário (primeira coleção com 2026 entre
  `UCSB-CHG/CHIRPS/DAILY`, `UCSB-CHG/CHIRPS/V3/DAILY_RNL`, `UCSB-CHG/CHIRPS/V3/DAILY_SAT`): R² da rede com a verdade
  (limitado a 0,05–0,95), peso = R²/(1 − R²) (razão sinal-ruído). O peso entra na mediana das diferenças por estação
  (mediana ponderada, também no bootstrap) e nas somas que ajustam a escala linear. Rede ou região sem trio suficiente
  (< 1.000 dias) ou sem CHIRPS: peso 1, com aviso. Nas outras variáveis, peso 1.
- **Células e candidatos (todas as células região × clima com ≥ 5 estações em cada metade; candidatos fixados agora):**
  - precipitação, a partir da V1.7 (E0): (i) V1.8 (fica como está); (ii) fator da V1.8 encolhido, E0 × (V18S/E0)^μ,
    μ ∈ {0,75; 0,5; 0,25; 0}; (iii) escala linear da célula, E0 × c, com c = Σ peso·estação ÷ Σ peso·E0 na metade de
    escolha, e (iv) a metade dela, E0 × √c; (v) garoa (LOCI) sobre a V1.8, limiar t ∈ {0,1; 0,2; 0,3; 0,5; 0,7; 1,0}
    mm que iguala a frequência de dias ≥ 1 mm, fator k que conserva o total. **Métrica principal: |viés| do total
    mensal** (é o que os fatores corrigem); as outras não podem piorar;
  - temperatura máxima e mínima do ar e umidade relativa do ar: escala linear aditiva da célula (d = média estação −
    V1.8) e a metade dela; umidade limitada a 1–100%; radiação solar e velocidade do vento a 2 m: escala linear
    multiplicativa e a metade dela (≥ 0); onde a V1.8 já tem fator (radiação no Norte × 0,941; vento no Nordeste ×
    0,825) também o fator encolhido, μ ∈ {0,5; 0}. **Métrica principal: MAE diário.** Sem mapeamento de quantis (piorou
    na V1.6 e o motor não aplica por pixel). Déficit de pressão de vapor e evapotranspiração de referência **refeitos**
    pela FAO-56 (a conta do motor) com as variáveis corrigidas;
  - umidade volumétrica do solo 0–5 cm: U0b (viés por região e mês ajustado no SMAP 2024–2025, D37 U1), fora do Norte e
    do clima muito úmido (vetos do D38), limitado a 0,02 e à porosidade;
  - evapotranspiração real, temperaturas do solo e da folha, transpiração, umidade 0–100 cm: sem verdade de chão em 2026
    que decida; ficam como na V1.8, com aviso. Escoamento: refeito pela conta da V1.8 a partir da precipitação nova.
- **Escolha e conferência (amostra dividida no espaço, Klemeš, 1986):** estações em duas metades por blocos de 2°
  (semente 20261208; todas as redes juntas). Na metade de escolha: o candidato de menor métrica principal sem piora
  significativa (IC 95% inteiro do lado ruim, bootstrap de blocos de 2°, 1000 sorteios) em outra métrica contra a V1.8;
  empate (dentro da margem do D38) → o mais simples, na ordem da lista. Na metade de conferência entra se: (a) a
  métrica principal **melhora** contra a V1.8 (IC inteiro do lado bom); (b) nenhuma métrica piora significativamente
  contra a V1.8 (no déficit de pressão de vapor e na ETo refeitos também); (c) **cada rede** com ≥ 5 estações na
  célula não piora significativamente no |viés| nem no MAE (a falha da V1.9 de 05h18: as automáticas melhoravam e a
  ANA piorava); (d) as duas leituras concordam (regra 4). Se o déficit de pressão de vapor ou a ETo piorarem, as
  correções da célula saem nesta ordem até não piorar: vento, radiação, umidade, mínima, máxima.
- **Depois:** os tratamentos aceitos vão juntos ao SAB_SIM/V19R (a partir da E0, mesmos dias de `dias.json`), com a
  conferência técnica (bandas não tratadas iguais à V18S a 0,001; razões iguais às da tabela nos pixels longe das
  divisas) e a estatística em **todas** as estações das duas leituras: V19R × V18S por região e por rede, classes do
  D38. **Guarda do Brasil:** automáticas, ANA telemétricas e bacias não inferiores (margens do D38). Região que piorar
  na conferência volta à V1.8 (uma vez, como na emenda 9). Só então o relatório ao responsável e o pedido de "pode
  gravar".

**Nota técnica da emenda 12 (09/12/2026; não é emenda: nenhum critério, margem ou regra muda).** O `UCSB-CHG/CHIRPS/DAILY` termina em
31/10/2026 (`pesquisa/resultados_cascata/CHIRPS_COBERTURA.md`; novembro e dezembro têm 0 imagens). O peso das redes pela colocação
tripla usa só os dias pareados estação × E0 × CHIRPS (janeiro a outubro de 2026); o mês sem imagens fica fora do peso, com aviso, como
já previa "sem CHIRPS: peso 1, com aviso". O peso de cada rede e região, estimado com janeiro a outubro, vale para todos os dias dela (novembro não recebe peso 1). E0, V18S e os candidatos seguem com todos os meses até 30/11/2026. O `v19r.py` pula o mês sem
imagens, apaga o cache vazio de um mês que passou a ter imagens, e o `V19R_REVISAO.md` lista os meses do CHIRPS que entraram no peso.

**Desvio declarado da emenda 12 (11/12/2026, ~20h05 de Brasília; decisão do responsável DEPOIS de ver os resultados; nenhum critério, margem ou regra muda para as outras regiões).** A emenda 12 só devolve à V1.8 a região que piorar na conferência, e o Sul não piorou: `pesquisa/resultados_cascata/V19R_DECISAO.md` (11/12 18:30) diz que nenhuma região tem veto. Na umidade do solo 0–5 cm do Sul (SMAP L3, 124 pontos), das 8 métricas só o MAE de janeiro a junho melhora (0,0810 → 0,0781 m³/m³, p de Holm 0,036); as outras 7 ficam não inferiores ou neutras. Perguntado se o Sul "volta à V1.8 ou fica na V1.9 com aviso" (11/12 19h44), o responsável respondeu "Pode corrigir os dois" (11/12 19h50), que inclui o Sul voltar à V1.8. Como a escolha veio depois de ver os resultados que ela afeta, fica registrada como desvio da regra 5 (do lado conservador: o Sul fica como está no SAB_V1), não como emenda. No código: `pesquisa/cascata/sim.py` (`FORA_V19R`, `aceitos_v19r`, `IDS_OK_ETAPA['V19R'] = 'v4_sem_sul'`) e `pesquisa/cascata/v19r.py` (`tecnica`). A V19R, a conferência, a conferência técnica e a prova diária são refeitas no SAB_SIM; o `V19R_REVISAO.md` e o `V19R_TRATAMENTOS.json` ficam como saíram (a análise), e o filtro está só no código.
