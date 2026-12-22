# RASCUNHO do protocolo D44: previsão estendida de 16 a 90 dias de precipitação e temperatura máxima e mínima do ar com fontes novas (17/12/2026)

**Situação:** RASCUNHO, só texto. Não é protocolo gravado. Nada roda, nada baixa da web, nada grava no Earth Engine,
nada dispara a fila, nenhum código muda. Escrito pelo "pode" do responsável de 17/12/2026, ~15h34 de Brasília
(18:34:37 UTC): "Pode, pelo "pode" permanente de 16/12 (só texto), no validacoes-2: escrever
pesquisa/resultados_d44/RASCUNHO_PROTOCOLO_D44.md só de texto, com todas as opções do plano D44 v2 (AL, métodos,
verificação, RG, AC) e as fontes do v1, os 7 pontos que faltam para o nível máximo, as referências marcadas conferidas
ou não conferidas e a recomendação do decisor-sab marcada só como recomendação; (...)". Toda opção marcada
RECOMENDAÇÃO é só recomendação do decisor-sab: quem escolhe é o responsável, antes de olhar qualquer dado (regra 5).

## 1. Pedido e ponto de partida

- Pedidos do responsável em 17/12/2026 (palavras dele): "Temperatura e precipitação não tem como colocarmos nesse teste
  piloto de acima de 15 dias até 90 dias?"; "Vamos testar o maior número de possibilidades, nem que precise buscar em
  outras fontes de informações é possível?"; "Por mais que a precipitação erre, vamos testar e tentar aumentar o nível
  de acerto? (...) tentarmos acertar o mais próximo possível no mensal já está de bom tamanho (...) Preciso que toda
  decisão seja verificada e auditada conforme a literatura e de acordo com todos os níveis máximos da estatística";
  "Sempre tentar chuva como precipitação".
- Pesquisa de 18/11 (`pesquisa/PROTOCOLO.md`): só métodos estatísticos com dados do SAB (C0, C1, P1, E1, E2, R1, R2,
  ENS; l.35-42), alvos Q1 (16-31 d), M2 (31-60 d), M3 (61-90 d) (l.22-28), treino 1982-2010 e teste 2011-2025
  (l.49-53), régua em l.65-72. Fora do escopo daquela fase: GEFS estendido, C3S, aprendizado de máquina não linear
  (l.74-77). O D44 abre uma fase nova e não emenda aquele protocolo.
- Resultados de 18/11: precipitação aprovada em 1 a 3 de 20 combinações de região e estação
  (`pesquisa/resultados/RESULTADOS.md` e `pesquisa/resultados_rodada2/RESULTADOS.md` l.9-11); temperatura mínima do ar
  13 de 20 em Q1 (l.14).
- A ordem de 18/11 ("novas fontes p/ chuva só se piloto der certo",
  `registro/arquivos_projeto/consolidacao/notas_sessoes.md` l.68) muda pelo pedido do responsável de 17/12.
- O que a pesquisa de 18/11 não cobriu: modelos dinâmicos, MJO, SAM/AAO, PDO, calibração estatística de modelo,
  combinação de vários modelos e mistura estatístico+dinâmico.
- ⚠ `notas_sessoes.md` l.64 diz "MSESS ≥ 0,2 → > 0"; o `pesquisa/PROTOCOLO.md` l.67 diz MSESS ≥ 0,05. Vale o protocolo.
- Piloto hoje: `pesquisa/piloto.py` (main, l.1) prevê só temperatura máxima e mínima do ar, só nas células aprovadas
  (l.10). `rotinas/estado/piloto.json` (main, 04/12 05:34): 2 emissões, a última em 2026-12-01, "conferência: ainda
  nenhuma". O `pesquisa/PROTOCOLO.md` da main (l.110) diz "A prova definitiva é para frente", sem regra de aceite.

## 2. Fontes levantadas em 17/12/2026 (páginas de terceiros; todas "a conferir" por download antes de usar)

| Fonte | Alvos | Reprevisões | Acesso | Custo e observações |
|---|---|---|---|---|
| F1. Índices MJO (RMM, IRI Data Library e CPC), SAM/AAO, PDO, somados ao R2 | Q1, M2, M3 (MJO só serve no Q1) | 1982-2025, régua de 18/11 ao pé da letra | sem conta | KB; reusa hindcast.py |
| F2. NMME (IRI Data Library; tempo real da CPC no dia 9) | M2, M3 (Q1 não: mensal) | 1982-2010 (alguns modelos 1991-2020); arquivo de 2011-2025 a conferir | sem conta | dezenas de MB; mensal 1°; máxima e mínima não estão no hindcast, só temperatura a 2 m |
| F3. Copernicus C3S sazonal, 9 a 10 sistemas (inclui NCEP CFSv2), Climate Data Store | M2, M3 (Q1 só com o diário) | SEAS5 1981-2016 (25 membros, 7 meses); UKMO 1993-2016; Météo-France 1993-2024; DWD 1993-2023; CMCC 1993-2022; CFSv2 1993-2016; JMA 1993-2020; ECCC 1980-2023; BoM 1993-2018 | conta gratuita e chave num segredo do GitHub (regra 1) | mensal 1° pequeno; diário em GB; sai dia 6 (ECMWF) e 10 (outros); CC BY |
| F4. ECMWF sub-sazonal 46 dias: reprevisões Planette (balde S3 público planette-ifs-46-day) e tempo real dynamical.org (balde dynamical-ecmwf-ifs-subs, desde 28/06/2023) | Q1; M2 só até o dia 46 (não cobre) | 2006-2025, 10 membros, IFS CY49R1, 1,5° | sem conta | arquivos globais de 1,5°: medir; CC BY 4.0 |
| F5. Base S2S do ECMWF (ECDS), 13 centros, inclui CPTEC/INPE | Q1; M2 só nos centros com alcance ≥ 60 d | varia por centro | conta gratuita e segredo | 1,5°; tempo real com 48 h de atraso (1 semana BoM, CNRM, UKMO); CPTEC, JMA, BoM, CMA e outros em CC BY-NC 4.0 |
| F6. NOAA GEFSv12, 35 dias (00 UTC; balde noaa-gefs-pds) | Q1 | 2000-2019, 35 d uma vez por semana, 11 membros (balde noaa-gefs-retrospective) | sem conta | GRIB global 0,25°: baixar só as variáveis; medir |
| F7. IRI, previsão sazonal por tercis já calibrada | nenhum como produto | hindcast de verificação | sem conta | não tem valor em mm/°C: não passa o item 1 da régua; só evidência (RPSS) |
| F8. INMET | fora | | | publica só texto e mapas; regra 4 (não contornar bloqueio) |

- Nenhuma fonte usa o Earth Engine nem a fila de conferência; iriam num workflow próprio, com um "pode" por disparo.
- Não mexer na rotina `membros_v2` (D42 l.148).
- Em aberto: volume real de cada fonte (medir com 1 arquivo); se a licença NC é compatível com o uso do SAB.

## 3. Opções (todas; RECOMENDAÇÃO do decisor-sab marcada só como recomendação)

### 3.1 AL: alvos

- **AL-1:** os de 18/11 (Q1, M2, M3, janelas a partir da emissão). M2 e M3 já são totais de cerca de um mês.
- **AL-2:** mês civil seguinte e o outro (o que o produto mostraria).
- **AL-3:** janelas de 16 a 45 d e de 46 a 90 d.
- RECOMENDAÇÃO: AL-1 decide; AL-2 só como evidência. ⚠ ECMWF 46 d cobre Q1 e parte do M2; GEFS 35 d só Q1; M2 inteiro e
  M3 dependem de C3S e NMME, que vêm por mês civil (por isso AL-2 é o alvo natural dessas fontes).

### 3.2 Métodos (por fonte; todos ajustados e escolhidos só no treino)

- **B0:** bruto com o viés da média removido. **B1:** média e variância.
- **QM:** quantile mapping.
- **MOS:** regressão do alvo na média do conjunto.
- **EMOS/NGR:** regressão gaussiana não homogênea; para a precipitação, distribuição para valor não negativo
  (ex.: gama censurada).
- **ELR:** regressão logística estendida para tercis.
- **MM-I:** combinação de vários modelos com pesos iguais. **MM-P:** pesos pelo desempenho no treino.
- **HB:** híbrido, média do conjunto + ENSO, MJO, TSM do Atlântico (TNA, TSA) na regressão.
- **ENS-F:** média das fontes corrigidas (candidato fixo).
- RECOMENDAÇÃO: todos os acima; MM-I decide e MM-P fica como evidência (pesos estimados em 20 a 30 anos se ajustam
  demais ao treino); no HB, índices fixados antes (MJO só no Q1).

### 3.3 Verificação

- **PE-1:** esquema A = corte no tempo dentro dos anos da fonte (treino até 2010 se forem pelo menos 10 anos; senão a
  primeira metade); esquema B = ano de fora, refazendo climatologia, calibração e escolha sem o ano (sem vazamento).
- **PE-2:** só o ano de fora em todos os anos da fonte (A e B viram o mesmo teste; enfraquece a régua).
- RECOMENDAÇÃO: PE-1, com período fixado por fonte e o esquema B como principal nas fontes curtas.
- Referências de comparação nos mesmos anos: C0, C1, persistência (P1) e o R2 de 18/11 (o R2 só como evidência).
- Emissão: cada emissão (dias 1 e 16) usa só a última rodada que já estava publicada naquele dia.
- Escores: MSESS, ACC, RPSS sem viés para conjunto pequeno, CRPSS, BSS por tercil, área ROC e diagrama de confiabilidade
  (padrão SVSLRF da OMM); IC 95% por bootstrap em blocos de anos; FDR de Benjamini-Hochberg sobre todas as comparações.
- O que passar no hindcast ainda vai ao piloto para frente antes de virar produto.

### 3.4 Os 7 pontos que faltam para o nível máximo (a fixar antes dos dados)

1. CRPS justo para conjuntos de tamanhos diferentes (10 membros nas reprevisões, 101 em tempo real).
2. Bootstrap por anos inteiros, com todas as células juntas (preserva a correlação espacial), e o número de
   reamostragens.
3. Teste da diferença entre métodos por bootstrap pareado, além da comparação com a referência.
4. Habilidade mínima detectável com o número de anos de cada fonte, calculada antes de rodar.
5. Lista fechada de fontes × métodos × células, para que o FDR conte todas as comparações.
6. O α do FDR (Wilks sugere α_FDR = 2α sob correlação espacial; não conferido).
7. A ressalva do D23: o SAB de 1961-2025 usa as estações que servem de verificação.

### 3.5 RG: régua

- **RG-1:** a de 18/11 ao pé da letra (`pesquisa/PROTOCOLO.md` l.65-72).
- **RG-2 (mais rígida):** RG-1 + (5) a célula sobrevive ao FDR; (6) área ROC dos tercis acima e abaixo com IC inferior
  > 0,5; (7) confiabilidade dos tercis acima e abaixo com inclinação > 0 (IC). Os limites 0,5 e 0 são nulos naturais.
- Escolha do responsável dentro da RG-2: α do FDR de 0,05 ou de 0,10.
- RECOMENDAÇÃO: RG-2, fixada no D44 antes de qualquer dado; a régua de 18/11 não muda. ⚠ Desde 01/12 o responsável
  decide pelo quadro de evidências (D35): a RG-2 entra como classificação dentro do quadro, não como régua que decide
  sozinha.

### 3.6 AC: regra de aceite para entrar no painel ou no SAB

- **AC-1:** célula aprovada no hindcast entra quando, no piloto para frente, após no mínimo 24 emissões (1 ano, 4
  estações), o RPSS acumulado for > 0 e estiver dentro do IC do hindcast, e nenhuma região × estação for pior que a
  climatologia com significância (veto).
- **AC-2:** igual, com 48 emissões (2 anos).
- **AC-3:** só evidência em março, e o responsável decide pelo quadro (D35).
- ⚠ 24 e 48 emissões não vêm da literatura; 24 dão cerca de 6 por região × estação, e o veto quase nunca dispara;
  emissões a cada 15 dias com alvos de 30 dias se sobrepõem (bootstrap em blocos).
- ❌ para a precipitação hoje: o `piloto.py` só prevê temperatura; AC de precipitação exige mudar o código (com "pode"
  próprio).
- RECOMENDAÇÃO: AC-1 como aviso precoce e AC-3 para decidir.
- **Prazo:** a AC precisa ser fixada no protocolo antes de abrir qualquer conferência do piloto (regra 5). A primeira
  conferência possível (Q1 da emissão de 01/12) fica para o começo de janeiro de 2027: fixar até 31/12/2026.

**[Nota de 22/12/2026: a regra de aceite foi decidida pelo responsável às 14:17:25 UTC: AC-4, com as estações como verdade, e está gravada em `pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md`. As opções AC-1, AC-2 e AC-3 e a recomendação acima ficam só como histórico. A primeira conferência possível é a da emissão de 16/11 (alvo Q1 de 01 a 15/12), e não a de 01/12. O resto deste rascunho segue rascunho.]**

### 3.7 PS: precipitação em sombra no piloto

- Os métodos de 18/11 nas 20 células, só guardados e conferidos, sem produto. Custo quase zero (o `piloto.py` já lê
  pr_mm, l.76), mas precisa de regra para frente fixada antes e de PR na main (o agendamento só vale lá, regra 2).

### 3.8 Fases (opções)

- **Fase 1, sem conta:** F1, F2, F6, F4. **Fase 2, com conta:** F3, F5.
- RECOMENDAÇÃO: as duas fases, com PE-1 e ENS-F, e a PS.

### 3.9 Escolhas do responsável de 22/12/2026 (só texto, no rascunho; nada gravado no protocolo)

Palavras do responsável (22/12/2026, 17:00:55 UTC, 14h00 de Brasília): "Pode, pelo "pode" permanente de 16/12 (só texto),
no validacoes-2: escrever no RASCUNHO_PROTOCOLO_D44.md as escolhas recomendadas pelo decisor-sab: AL-1 decide e AL-2
fica como evidência; todos os métodos, com MM-I decidindo e MM-P como evidência; PE-1; RG-2 como classificação dentro do
quadro D35; as duas fases com a PS. A regra de aceite é a AC-4 já gravada e não muda. Deixar em aberto o α do FDR e
anotar, sem escolher, a verificação do hindcast pelo SAB × estações na AC-4 e o FDR das células × Holm da AC-4. (...)"

- **Alvos (3.1):** AL-1 decide; AL-2 fica como evidência.
- **Métodos (3.2):** todos (B0, B1, QM, MOS, EMOS/NGR, ELR, MM-I, MM-P, HB e ENS-F); MM-I decide e MM-P fica como
  evidência.
- **Verificação (3.3):** PE-1.
- **Régua (3.5):** RG-2, como classificação dentro do quadro de evidências (D35). O α do FDR (0,05 ou 0,10) fica em
  aberto, sem escolha.
- **Regra de aceite (3.6):** a AC-4 decidida às 14:17:25 UTC de 22/12/2026 e gravada em
  `pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md` (commit decd9578) não muda. AC-1, AC-2 e AC-3 ficam só como histórico.
- **Fases (3.8) e PS (3.7):** as duas fases, com a PS.

Anotados, sem escolha (a fixar antes de rodar, regra 5):

- ⚠ **Verdade no hindcast × na AC-4:** a PE-1 não diz contra o que o hindcast é verificado (em 18/11 foi o BR-DWGD,
  `pesquisa/PROTOCOLO.md` l.16-17), e a AC-4 (item
  (6)) julga o piloto para frente contra estações com controle de qualidade, com o SAB_V1 e o SAB_V2 só como leitura.
  Falta dizer se o hindcast também é conferido contra estações e qual das duas verificações aprova a célula (ver o
  ponto 7 de 3.4, a ressalva do D23).
- ⚠ **FDR das células × Holm da AC-4:** o FDR da RG-2 conta as células do hindcast (ponto 5 de 3.4); o Holm da AC-4
  (item (2)) conta variável × alvo no piloto para frente. São famílias diferentes; falta fixar a lista de cada uma.

Continua valendo: a precipitação no piloto (PS) pede mudança de código com "pode" próprio; os pontos em aberto da AC-4
(`pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md`) e os 7 pontos de 3.4 seguem sem escolha; as referências não conferidas de
5 continuam não conferidas; o protocolo D44, fora a AC-4, não está gravado.

### 3.10 Escolhas do responsável de 22/12/2026 sobre o α do FDR e as duas anotações de 3.9 (só texto, no rascunho)

Palavras do responsável (22/12/2026, 18:38:06 UTC, 15h38 de Brasília): "Pode, pelo "pode" permanente de 16/12 (só texto), no validacoes-2: escrever no RASCUNHO_PROTOCOLO_D44.md as escolhas OP-10A (α do FDR = 0,05), OP-11A (hindcast aprova contra o BR-DWGD, estações como evidência) e OP-12A (FDR das células e Holm da AC-4 em famílias separadas), como estão no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Nada grava no protocolo, nenhum código muda, nada baixa, roda ou vai ao Earth Engine."

- **α do FDR na RG-2 (3.5):** OP-10A, α = 0,05.
- **Verdade do hindcast × estações da AC-4 (anotação de 3.9):** OP-11A: o hindcast aprova a célula contra o
  BR-DWGD/SAB, como em 18/11, e uma conferência contra estações com controle de qualidade entra como evidência no
  quadro (D35); para frente, decide a AC-4 (estações). ⚠ Ressalva do D23: o BR-DWGD usa as mesmas estações.
- **FDR das células × Holm da AC-4 (anotação de 3.9):** OP-12A: duas famílias separadas; o FDR conta a lista fechada
  de fontes × métodos × células do hindcast (ponto 5 de 3.4), e o Holm da AC-4 conta as variáveis × alvos do piloto
  para frente (OP-1A, gravada no protocolo).
- Opções e motivos em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`. O resto do D44, fora a AC-4, segue
  rascunho; nada aqui grava no protocolo.

## 4. Ordem das dependências

1. Este rascunho (só texto).
2. Escolhas do responsável neste rascunho (só texto).
3. Medir acesso e volume de cada fonte (código, "pode" próprio).
4. Contas e segredos do C3S e da S2S (o responsável; regra 1).
5. Gravar o protocolo D44 (antes, a AC até 31/12/2026).
6. Teste sintético escrito e rodado contra a função vazia; depois o código, com revisão item por item (regra 9).
7. Downloads.
8. Hindcast e quadro com valor e diferença (regra 6b).
9. Piloto para frente (PR na main).

Conflitos: nenhum com a DECISÃO EM VIGOR (`registro/SAB_V2_DECISOES.md` l.723 valia até o fim do D37, cumprido em
l.739). Não disputa a fila com o D39, mas disputa tempo de conversa; a prioridade é do responsável.

## 5. Referências

Conferidas (só os metadados): Weigel, Liniger e Appenzeller (2007), Monthly Weather Review 135:118-124 (RPSS sem viés
para conjunto pequeno); Manzanas et al. (2019), Climate Dynamics 53:1287-1305 (ajuste de viés e recalibração na previsão
sazonal; o que o artigo conclui não foi conferido); de Andrade, Coelho e Cavalcanti, Climate Dynamics 52:5451-5475
(online em 2018; qualidade da precipitação das reprevisões S2S; o conteúdo sobre as semanas 3-4 não foi conferido).

Não conferidas: Gneiting et al. (2005, EMOS); Vigaud, Robertson e Tippett (2017, ELR e combinação de modelos
sub-sazonais); Wilks (2016, FDR); Scheuerer e Hamill (2015, gama censurada para a precipitação); Ferro (2014, escores
justos); padrão SVSLRF da OMM.
