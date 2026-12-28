# D39: grade própria do SAB a partir das estações (proposta registrada em 07/12/2026)

**Situação:** PROPOSTA REGISTRADA. **Nada roda** até a rodada única de decisões (depois do D37). **Nota de situação (12/12/2026):** o fim do D37 foi cumprido, menos o F1–F3 e a releitura de 2026; saiu o quadro do §1 do D38, e a fase 2 do D38 vai para a etapa 1 da rodada única (etapa 1 aprova o que roda, incluindo a fase 1 do D39). Entre 11/12 e 12/12 rodaram, com "pode" explícito do responsável, três testes: `d39_cota_ee` e `d39_evaonline` só de leitura, e `d39_teste_bandas`, que **gravou e apagou** uma imagem de teste em `SAB_SIM/TESTE_BANDAS_V2_2026_01` (248 bandas por imagem: CABE). **Nada da grade em si roda** (nenhuma exportação nem gravação da grade) até a emenda 3 e o "pode" da etapa 1. **[nota de 24/12/2026, nº 431: situação atual: a fase 1 do D39 foi aprovada para rodar, como item da rodada única, em 21/12/2026 (nº 198); o resultado ainda será aprovado por ele, pelo quadro final (lista única do CONTINUAR_AQUI, linha 9); a primeira ida foi feita em 24/12/2026 (nº 421 e 427) e a segunda foi disparada no mesmo dia (nº 430). O texto acima fica como histórico.]**
- Antes de qualquer disparo, este protocolo é completado com emendas datadas, com o teste sintético antes, e
  aprovado pelo responsável.
- Gravar no Earth Engine só com o "pode gravar".

## 0. Pedido e palavras do responsável (07/12/2026)
- "Eu não quero fazer igual, quero igual para melhor e não depender dos dados dele e que sirva para validação para os
  próximos anos".
- Sobre os pontos onde piorar: "Usar a regra atual de analisar os pontos de forma específica?" → sim (§5).
- Autorização para registrar: "Pode salvar".

**Contexto:**
- Como o BR-DWGD foi feito: `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`.
- SAB × autor, etapa por etapa: `registro/SAB_x_XAVIER_METODOS_2026-12-07.md`.
- Até o D39 decidir, a regra do B13 continua valendo: o que vem de medição e análise com os dados do Brasil
  permanece como dado principal.

## 1. Objetivo
Construir uma grade diária de 0,1° do Brasil (o "SAB-E") **diretamente das estações**, sem usar os dados do autor do
BR-DWGD. A grade precisa:
- ficar **igual ou melhor** que o BR-DWGD em cada região, variável e período;
- **refazer-se todo ano** quando saem os dados das estações, validando e substituindo o ERA5-Land calibrado do ano
  anterior sem esperar a publicação do BR-DWGD;
- guardar uma **rede de estações fora da grade**, para validar os anos seguintes.

**Variáveis:** precipitação, temperatura máxima e mínima do ar, umidade relativa do ar, radiação solar, velocidade do
vento a 2 m e, calculados na grade pela FAO-56, a evapotranspiração de referência e o déficit de pressão de vapor.

## 2. Dados brutos (só leitura; sem contornar sites bloqueados, regra 4)
| Rede | Período | Onde |
|---|---|---|
| INMET convencionais (626 estações) | 1961–2026 | Drive do responsável, "BDMEP conv.zip" |
| INMET automáticas | 2000–2026 | Drive do responsável, ZIPs anuais |
| ANA pluviômetros (já usados no D21: 8.385 postos) e telemétricas | 1961–2026 | APIs públicas da ANA |
| Órgãos estaduais (DAEE/SPÁGUAS-SP, IAT-PR, FUNCEME-CE, AESA-PB, EMPARN-RN etc.) e CEMADEN | conforme o acesso | só onde o acesso for aberto; levantamento antes |

## 2b. Busca máxima de dados brutos, só com qualidade e tudo justificado (acrescentado em 07/12/2026)
Pedido do responsável: "adicionar para que a busca dos dados brutos sejam o maior possível para ter um maior número de
amostragem? Mas desde que sejam dados de qualidades e justificar tudo depois".

### 2b.1 Fontes a levantar (só acesso aberto ou cedido oficialmente; nunca contornar bloqueio, regra 4; respeitar a licença)
| Grupo | Fontes | Variáveis |
|---|---|---|
| Federais | INMET (convencionais e automáticas); ANA (Hidroweb, com os postos de outros operadores cadastrados nela, e telemetria); CEMADEN (pluviômetros automáticos, desde ~2014); SGB/CPRM | todas / precipitação |
| Estaduais | DAEE/SPÁGUAS-SP; IAC/CIIAGRO-SP; IDR-Paraná (ex-IAPAR) e IAT-PR; EPAGRI/CIRAM-SC; SEAPDR/Emater-RS; FUNCEME-CE; AESA-PB; EMPARN-RN; APAC-PE; INEMA-BA; IGAM-MG; INCAPER-ES; SEMARH-AL; SEMAR-PI; SIMEHGO-GO; e as demais que tiverem rede aberta | precipitação e, onde houver, temperaturas, umidade, vento e radiação |
| Agro e pesquisa | Embrapa Agritempo e redes da Embrapa; universidades com estações documentadas | todas |
| Setor elétrico | COPEL, CEMIG, Furnas e outras (muitas já estão na Hidroweb) | precipitação |
| Aeroportos | DECEA/REDEMET (METAR/SYNOP) e as cópias internacionais (NOAA ISD/GSOD, GHCN-Daily) | temperaturas, umidade, vento, precipitação |
| Radiação | SONDA (INPE), BSRN (estações no Brasil), LABREN, piranômetros das automáticas do INMET | radiação solar |
| Torres de fluxo | LBA e AmeriFlux/FLUXNET no Brasil (Amazônia, Pantanal, Cerrado) | radiação, vento, umidade, temperatura |
| Redes privadas e cidadãs | cooperativas, usinas, redes amadoras | só entram se passarem no §2b.3 (camada C) |

### 2b.2 Critérios de admissão (fixados antes de olhar os dados)
1. **Metadados mínimos:** coordenadas, altitude, operador e instrumento quando houver.
   - Coordenada dentro do Brasil ou a até 50 km da divisa.
   - Altitude conferida com o modelo de relevo: mais de 100 m de diferença vai para verificação.
2. **Duplicatas:** a mesma estação em mais de uma fonte (≤ 1 km e valores idênticos ou r ≥ 0,99) fica só uma vez, a
   da fonte original, com o pareamento registrado. É o caso comum entre INMET, GHCN e ISD, e entre a ANA e os estaduais.
3. **Dia e unidade:** tudo convertido para a janela do dia do SAB. A defasagem é conferida pela correlação com as
   vizinhas (0 × ±1 dia) e corrigida ou descartada.
4. **Controle de qualidade** (o do §3, passos 1 e 2), mais estas checagens:
   - valores repetidos (linha reta);
   - totais acumulados depois de falhas (vários dias lançados num só);
   - zeros falsos na estação chuvosa;
   - unidades trocadas;
   - consistência interna.
5. **Tamanho mínimo:**
   - para a grade, ≥ 1 ano com ≥ 80% dos dias depois do QC;
   - para a validação, qualquer tamanho com o QC aprovado.

### 2b.3 Camadas de confiança e teste de cada fonte
| Camada | O que é | Como entra |
|---|---|---|
| A | Redes oficiais com instrumento e manutenção documentados (INMET, ANA, CEMADEN, estaduais, SONDA/BSRN) | entra se passar no §2b.2 |
| B | Outras institucionais (Embrapa, universidades, setor elétrico, aeroportos) | entra só se a grade **com** a fonte não piorar a validação cruzada e a rede guardada (regra do §4), testado fonte a fonte |
| C | Privadas e cidadãs | o mesmo teste da B, com margem mais exigente: precisa **melhorar** com significância. Do contrário, serve só de conferência |

A **rede guardada** (§3, passo 6) é sorteada antes, só da camada A, estratificada por região, e nunca entra na grade.
*(Redes que chegarem depois: ver a "Emenda das redes que chegarem depois (13/12/2026)", no fim deste arquivo.)*

### 2b.4 Justificativa de tudo (rastro)
- **`pesquisa/resultados_d39/FONTES.md`:** uma ficha por fonte, com:
  - origem e endereço, licença, data do download;
  - período, variáveis e número de estações;
  - camada;
  - estações e dados aprovados e reprovados, com o motivo;
  - duplicatas removidas;
  - efeito na validação (com × sem a fonte, valor e diferença).
- **`pesquisa/resultados_d39/REPROVADOS.csv`:** cada estação ou trecho descartado, com o código do motivo (faixa,
  linha reta, acumulado, vizinhas, homogeneidade, metadado, duplicata, defasagem).
- **Contagem final** por variável, região e década: estações antes e depois, e o ganho em relação ao autor (15.116
  pluviômetros e 1.252 estações meteorológicas).

## 3. Etapas (os detalhes e os limites numéricos vão nas emendas, antes de rodar)
1. **Controle de qualidade do histórico inteiro:**
   - faixas físicas;
   - consistência interna (Tmin ≤ Tmax; radiação solar ≤ Ra);
   - QC iterativo com vizinhas (Durre et al. 2010; o mesmo do D38 §3, agora diário e em 1961–2026);
   - precipitação incluída.
2. **Homogeneidade estatística**:
   - testes de quebra (Pettitt, SNHT, como no D10) contra a referência das vizinhas, em todas as variáveis,
     **inclusive a precipitação**;
   - metadados quando houver.
3. **Radiação solar das convencionais:** coeficientes de Angström calibrados por região e mês contra os piranômetros
   das automáticas próximas, no lugar dos genéricos 0,25/0,50.
4. **Vento:** a conversão de 10 m para 2 m é conferida com as estações; os degraus de troca de rede (2003–2008) são
   tratados no passo 2.
5. **Interpolação:**
   - **referência mínima:** IDW e ADW como o autor (5 vizinhas, potência 2), para comparar igual por igual;
   - **concorrentes:**
     - krigagem com covariáveis (altitude, ERA5-Land, satélite onde faltam estações);
     - interpolação da anomalia sobre a normal;
     - ajuste pela altitude por região e estação do ano;
     - na precipitação, ocorrência e quantidade em duas etapas.
6. **Validação:**
   - deixa uma estação de fora, e também blocos de 1°;
   - as mesmas métricas do autor (R, viés, RMSE, MAE, CRE, PC, CSI, CSIL, CSIH; dia chuvoso > 0,5 mm; p95);
   - por região, variável e período;
   - a **rede guardada** (sorteada antes, estratificada por região) nunca entra na grade.
7. **Comparação com o BR-DWGD:** nos mesmos pontos e dias, com IC por reamostragem em blocos e Holm, como no D37 e D38.
   *(Remissão de 13/12/2026: a unidade do ponto está na "Emenda da unidade do ponto (13/12/2026)", no fim deste arquivo.)*

## 4. Regra de decisão (a mesma do D38 §1)
| Grade nova × BR-DWGD (por região, variável e período) | O que acontece |
|---|---|
| Melhora com significância (IC inteiro do lado bom e p de Holm < 0,05) | entra |
| Não piora além da margem do D38 (r 0,02; KGE/NSE 0,05; \|viés\| 3 pontos; MAE/RMSE 5%) | entra com aviso |
| Piora (veto) | tratamento individual (§5) |

## 5. Tratamento individual onde piorar (nesta ordem)
1. **Ver a causa:** falta de estações, serra, litoral, anos antigos ou defeito de estação que o QC não pegou.
2. **Buscar mais dados:** órgãos estaduais, CEMADEN e outras redes abertas daquela região.
3. **Trocar o método só ali:** outro interpolador, covariável ou ajuste, escolhido pela validação cruzada e pela literatura.
4. **Testar de novo**, com a mesma regra, fixada antes.
5. **Se ainda piorar:** naquele ponto fica o BR-DWGD, com aviso e o motivo registrado. O ponto fica marcado como
   **pendente**, para voltar quando houver mais dados.

O SAB fica sempre com a melhor opção em cada ponto e reduz a dependência aos poucos, sem nunca piorar o dado.

*(Remissão de 13/12/2026: o que o quadro mostra sobre os pontos do passo 5 está na "Emenda do §5 (13/12/2026)", no fim deste arquivo.)*
*(Remissão de 13/12/2026: a unidade do ponto do passo 5 está na "Emenda da unidade do ponto (13/12/2026)", no fim deste arquivo.)*

## 6. Atualização anual (depois de aprovado)
Quando os dados de um ano saem:
1. QC, homogeneidade e grade daquele ano, no GitHub;
2. validação na rede guardada;
3. comparação com o ERA5-Land calibrado gravado;
4. troca pelo SAB-E com a regra do §4.

A troca segue a mesma lógica da emenda 3 (ERA5-Land → BR-DWGD), agora sem depender do autor. A gravação é sempre
com o "pode gravar".

## 7. Riscos conhecidos (escritos antes)
- O autor usou 15.116 pluviômetros (com órgãos estaduais); nós temos cerca de 9 mil. Sem os estaduais, a
  precipitação pode sair pior em SP, PR, CE e outros estados. É o §5 que trata isso.
- O D21 mostrou que juntar postos ajuda pouco no Norte e no Centro-Oeste, onde faltam estações.
- **Processamento:** 65 anos × 8 variáveis, rodado em pedaços na fila do GitHub. O armazenamento entra junto com o B9.
- A comparação nas estações que entram na grade não é independente; a decisão usa a validação cruzada e a rede guardada.

## Emenda 1 (11/12/2026, ~11h35 de Brasília): teste de resolução, 0,1° × 0,05°, por variável
**Autorização do responsável (11/12, 11h31):** "Grava a emenda para testes futuros". Fixada antes de olhar qualquer
dado. Só registro: nada roda, e o escopo das fases do SAB_V2 não é decidido aqui.

**Por quê:** o responsável quer resolução mais fina que 0,1°. O que limita a resolução real é a densidade de
estações, não o tamanho do pixel; por isso a resolução de cada variável sai de um teste, e não de uma escolha prévia.

1. **Concorrentes, para cada uma das 8 variáveis da grade** (P, Tmax, Tmin, UR, u₂, Rs, DPV, ETo; a amplitude
   segue Tmax e Tmin):
   - (a) grade diária de 0,1°;
   - (b) grade diária de 0,05°;
   - (c) normal climatológica de 1991–2020 a 0,05°, ajustada pelo relevo, combinada com a anomalia diária
     interpolada a 0,1°: somada à normal nas temperaturas, UR, u₂, Rs, DPV e ETo; como razão, multiplicada pela
     normal, na precipitação.
   Cada concorrente usa o melhor interpolador do §3, passo 5, escolhido pela validação cruzada.
2. **Covariáveis:** modelo de relevo de alta resolução em todas as variáveis (fonte citada na ficha do §2b.4).
   **Precipitação por satélite** entra só como concorrente separado, na precipitação, e só com estas condições
   escritas antes:
   - o produto é citado e a licença respeitada; a base deixa de vir só das estações naquele período, e isso fica
     registrado por período;
   - produtos que usam pluviômetros (CHIRPS, IMERG final) não servem de comparação independente;
   - a cobertura começa em 1981 (CHIRPS) ou 2000 (IMERG); antes disso o método é outro, e a homogeneidade da série
     é testada na emenda do §3, passo 2.
3. **Teste:** rede guardada e validação cruzada (uma estação fora e blocos de 1°), por variável, região e período,
   com as métricas do §3, passo 6, nos mesmos pontos e dias para os concorrentes.
4. **Regra:** (b) ou (c) só substituem (a) se melhorarem com significância (IC 95% inteiro do lado bom e p de Holm
   < 0,05), como no D38 §1. Empate ou piora: a variável fica a 0,1°. O satélite segue a mesma regra contra o
   melhor concorrente sem satélite.
5. **Armazenamento (float32, sem compressão; 1961–2026 = 24.106 dias).** [nota de 21/12/2026: a primeira gravação do SAB_V2 cobre só 1961–2025 = 23.741 dias (decisão de 21/12 05:13:09 UTC, item (2), topo do registro/SAB_V2_DECISOES.md); 2026 entra depois em gravação própria; sem apagar texto] *[Corrigido em 14/12/2026, só a conta: a grade
   lida do SAB_V1 é 452 × 391 = 176.732 pixels (+12,2%), não 394 × 394 = 155.236; a premissa de 11/12 estava errada. Texto de
   11/12, para histórico: "15,0 GB por banda a 0,1° (394 × 394) e 59,9 GB a 0,05° (788 × 788). As 8 bandas: 120 GB a 0,1° e 479 GB a
   0,05°. Só Tmax, Tmin, DPV e ETo a 0,05°: cerca de 300 GB".]* **Conta corrigida:** 17,0 GB por banda a 0,1° (452 × 391) e
   68,2 GB a 0,05° (904 × 782, o dobro de colunas e de linhas; geometria de 0,05° ainda não conferida). As 8 bandas: 136 GB a
   0,1° e 545 GB a 0,05°. Só Tmax, Tmin, DPV e ETo a 0,05°: cerca de 340 GB (os "cerca de 300 GB" de 11/12 × 1,138, mesma
   base); em inteiro de 16 bits com fator de escala, cerca de metade (no B9 de 14/12, 8 variáveis a 16 bits deram 0,309 do
   cru do próprio 16 bits (8.483.136 bytes), em 3 dias [corrigido em 14/12/2026: o texto dizia "do float32 cru"; contra o float32 cru, 16.966.272 bytes, é 0,155]; o formato do SAB_V2 não está decidido). A cota do projeto `clima-492922` segue no D39.

## Emenda 2 (11/12/2026, ~11h55 de Brasília): escopo do SAB_V2 base própria, fase 1 agora e fase 2 depois
**Autorização do responsável (11/12, 11h41):** "Pode registrar e use o máximo das skills que temos no claude para
executar isso, pois quero o maior nível de precisão dos dados", em resposta a "Posso registrar o escopo assim?". Só
registro: nada roda, nada é gravado no Earth Engine e o SAB_V1 não muda. Não antecipa a rodada única: a aprovação do
D39 continua nela (B14).

1. **Fase 1 (este protocolo):** a grade própria das estações produz 8 bandas guardadas, com os nomes do
   `registro/PADRAO_NOMES_SAB_V2.md`: precipitação (P), temperatura máxima e mínima do ar a 2 m, umidade relativa do
   ar, velocidade do vento a 2 m (u₂), radiação solar global (Rs), déficit de pressão de vapor do ar (DPV) e
   evapotranspiração de referência (ETo). A amplitude térmica diária do ar (Tmax − Tmin) é calculada na exportação.
   A resolução de cada banda sai do teste da emenda 1. Cada banda substitui o BR-DWGD só pela regra do §4; onde
   piorar, segue o §5 (fica o BR-DWGD, com aviso e o ponto pendente). Até lá vale o B13.
2. **Durante a fase 1, as outras 8 bandas guardadas continuam do ERA5-Land calibrado**, como no SAB_V1 e nos itens 2,
   5, 8 e 9 da emenda 4 do D38: evapotranspiração real, transpiração da vegetação, escoamento superficial e
   subsuperficial, temperatura do solo de 0–7 cm, temperatura da superfície e umidade volumétrica do solo de 0–5 cm e
   de 0–100 cm. Precipitação não escoada (P − Qs) e déficit de evapotranspiração (ETo − ETr) são calculados na
   exportação; o escoamento total (Qs + Qsb) é calculado no painel e, se entrar no CSV, na exportação. O dicionário
   avisa que P − Qs e ETo − ETr juntam duas origens: P e ETo da grade própria, Qs e ETr do ERA5-Land, que os calculou
   com a precipitação dele mesmo. [nota de 21/12/2026, decisão do responsável de 21/12/2026 05:13:09 UTC (R1 reaberta só neste ponto): na primeira gravação do SAB_V2 essas 8 bandas seguem do ERA5-Land calibrado só com as correções já decididas; o que os itens 5, 8 e 9 da emenda 4 do D38 previam para elas (T2m e T2λ, U0bc, M7reg e M0 relidos) é fase 2 do D38 e fica, com o M7reg e o B8, para uma versão seguinte, com rodada, quadro e "pode gravar" próprios; lista das correções que ficam na "Emenda de desvio: fase 2 do D38, M7reg e B8 fora da primeira gravação do SAB_V2 (21/12/2026)", item 3, no fim do `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`; sem apagar texto]
3. **Fase 2:** as 11 variáveis de solo, água e superfície (as 8 bandas do item 2, mais P − Qs, escoamento total e
   ETo − ETr) passam a sair de um modelo próprio de balanço de água e energia, forçado pela grade da fase 1. Ela só
   começa depois da fase 1 aprovada e com protocolo próprio, registrado antes de olhar qualquer dado (regra 5). Esse
   protocolo fixa o modelo, os mapas de entrada, as conferências independentes e a regra de decisão, e diz quais
   conferências já foram vistas no D37 (como no item 13 da emenda 4 do D38). Até lá, nada da fase 2 roda.
4. **Fora do escopo desta emenda:** a previsão (GFS calibrado); a relação com os itens 3, 4, 6 e 7 da emenda 4 do D38
   (precipitação, velocidade do vento a 2 m e variáveis do ar sobre o BR-DWGD); e contra qual precipitação vale a
   regra E3 (escoamento superficial nunca acima da precipitação) quando P vier da grade própria e Qs do ERA5-Land.
   Cada um é decisão própria, com o seu "pode".
5. **Ordem da fase 1, cada passo com "pode" próprio:**
   1. levantamento e download das redes (§2b), com a ficha de cada fonte;
   2. emendas com os limites numéricos do §3 (controle de qualidade, homogeneidade, Angström, vento, interpolação), a
      janela do dia da grade e a definição de UR e de vento da grade (pendências 2 e 3 do
      `registro/PADRAO_NOMES_SAB_V2.md`, cada uma com decisão própria);
   3. teste sintético;
   4. código, escrito com teste antes e revisado antes do commit;
   5. execução por partes na fila do GitHub, só depois da aprovação do D39 na rodada única (B14);
   6. gravação no Earth Engine só com o "pode gravar", depois de fechados o formato e a cota (B9).
6. **Precisão:** pedido do responsável, citado acima. Como cumprir fica fixado em cada emenda do item 5.

## Nota de auditoria (11/12/2026, ~14h17 de Brasília; nenhuma regra muda)
- Horas: a emenda 1 foi gravada no commit 709bec3 às 11h32 e a emenda 2 no commit dd96574 às 11h46 (Brasília); os
  cabeçalhos dizem "~11h35" e "~11h55". Vale a hora do commit.
- Onde o texto usa os símbolos `Tmax` e `Tmin` em texto corrido, leia temperatura máxima e mínima do ar (regra 6 e
  `registro/PADRAO_NOMES_SAB_V2.md`).
- Item 5 da emenda 1 (armazenamento): as contas de 15,0, 59,9, 120 e 479 GB são em float32 sem compressão. O estudo
  de gravação em inteiro de 16 bits com escala por banda está em `pesquisa/resultados_d39/ESCALA_INTEIRO.md`, só
  como estudo; formato e cota seguem no B9.

## Emenda do §5 (13/12/2026)
Escolha 13A do responsável, fixada **antes de rodar** (a grade do D39 não rodou; regra 5). Só texto.
1. O quadro de evidências do D39 (como no D35) mostra, para cada variável × região × período do §4, a **contagem de
   pontos que ficam no BR-DWGD** pelo passo 5 do §5 e a **porcentagem** que essa contagem representa do total de
   pontos daquela variável × região × período, **sempre a contagem junto com a porcentagem**.
2. **Sem régua:** nenhuma contagem ou porcentagem aprova, reprova ou veta a grade própria, uma variável, uma região
   ou um período, e não há limite de quantos pontos podem ficar no BR-DWGD.
3. A **unidade do ponto** (a mesma em que o §5 marca o ponto como pendente) é fixada **antes de qualquer disparo**,
   numa emenda datada, e não depois de ver os dados.
4. Não muda: a regra de decisão do §4 (a do D38 §1, com as mesmas margens e classes), os passos 1 a 5 do §5, as
   emendas 1 e 2, as decisões de 13/12 sobre os pontos em que a grade própria piorar (o V2 mantém o BR-DWGD com aviso
   e pendente; opções A e B fora do V2) e o rascunho dos limites do controle de qualidade.

## Emenda das redes que chegarem depois (13/12/2026)
Segunda das 2 emendas de desvio da escolha 6A do responsável, fixada **antes de rodar** (a grade do D39 não rodou e
não houve sorteio da rede guardada; regra 5). Só texto.
1. A fase 1 pode seguir com as redes que já estão no repositório ou no Drive antes do primeiro disparo da fase 1. Essa
   lista de redes e o arquivo de cada rede ficam **congelados antes desse disparo**, com o SHA-256 de cada arquivo
   registrado na ficha da fonte em `pesquisa/resultados_d39/FONTES.md` (§2b.4), como no corte fixo da emenda 12 do D35.
2. Rede que chegar depois **não entra nessa execução**: entra numa **rodada nova** do D39, com as mesmas regras (§2b.2,
   §2b.3, §4, §5 e emendas em vigor) e a mesma unidade do ponto. Se for da camada A e entrar na grade, com sorteio
   próprio da rede guardada dela (estratificado por região), feito e registrado antes de qualquer comparação com essa
   rede; se for da camada B ou C, pelo teste fonte a fonte do §2b.3. A rede guardada já sorteada não é sorteada de novo
   e nunca entra na grade. É por essa rodada nova que os pontos pendentes do §5, passo 5, voltam quando houver mais
   dados.
3. Rede de verdade independente (D38, emenda 5, item 3.3) que chegar depois entra só como verdade, na rodada nova; até
   lá, nos pontos e variáveis sem verdade independente, decide a validação cruzada com o aviso "sem verdade
   independente", como já diz o D38, emenda 5, item 3.3 (nada muda no D38).
4. A rodada nova pede os seus "pode" (o que roda, os resultados e, se o SAB_V2 já estiver gravado, o "pode gravar").
   Esta emenda não aprova nem roda nada (R1).
5. Não muda: a regra do §4, os passos do §5, o §6 (atualização anual, para os dados de cada ano novo), a emenda 1, a
   emenda 2 fora da ordem do item 5, a emenda do §5 de 13/12 (a unidade do ponto segue o item 3 dela; esta emenda não a
   fixa), o rascunho da emenda 3 e a condição de gravá-la depois dos downloads do §2b.1 (entrada de 12/12 02h34), a R1,
   as escolhas 7A e 8A e a Emenda da ordem da fase 2 do D38.
6. **Desvio declarado:** muda a ordem da emenda 2, item 5 (o passo 1, levantamento e download, deixa de ter de terminar
   antes da execução) e o sorteio único da rede guardada do §2b.3 e do §3, passo 6. Escrita antes de a grade rodar e de
   qualquer sorteio da rede guardada (o controle de admissão parcial da precipitação de 11/12, em
   `pesquisa/resultados_d39/qc_2b2`, já foi visto e não trata da rede guardada nem da ordem).

## Emenda da unidade do ponto (13/12/2026)
Fecha o item 3 da Emenda do §5 (escolha 13A). Fixada **antes de qualquer disparo**: a grade do D39 não rodou e não
existe nenhuma comparação da grade própria com o BR-DWGD (regra 5). Fixa regra; nenhuma margem ou classe muda.
1. **Unidade do ponto:** o pixel da grade entregue daquela variável, na resolução que sair do teste da emenda 1. É nele
   que o §5, passo 5, deixa o BR-DWGD e marca o ponto como pendente, e é ele que a Emenda do §5 conta. É a mesma unidade
   da escolha 12A e da 1b.
2. **Avaliação:** pelas estações de teste dentro do pixel, como no P2A do D38, emenda 5, item 2.2. São as da validação
   cruzada e da rede guardada (§3, passo 6) e, onde houver, as de verdade independente (D38, emenda 5, item 3.3), cada
   uma com o aviso que já leva. As que caem no mesmo pixel são avaliadas juntas, nos mesmos dias (§3, passo 7).
3. **Só em variável × região × período com veto no §4:** o pixel passa pelos passos 1 a 4 do §5, com a regra do §4. Vai
   ao BR-DWGD (com aviso, motivo e pendente) só o pixel que ainda ficar em veto. Fora das células com veto, vale o §4.
4. **Pixel sem estação de teste** numa célula com veto não tem veredito próprio: fica com a grade própria, com o aviso
   "sem verificação própria", e não vai ao BR-DWGD (escolha 1a). Não some do quadro.
5. **Quadro (Emenda do §5, item 1):** o total de pontos é o de pixels da grade daquela variável × região × período. O
   quadro mostra três contagens, cada uma com a porcentagem desse total e sempre juntas: pixels que ficam no BR-DWGD,
   pixels avaliados e pixels sem verificação própria. Sem régua.
6. **Fixados na emenda 3, antes do disparo, sem ver os dados:** a família de Holm e os blocos da reamostragem no nível
   do pixel; o que se entrega quando a variável sai a 0,05° e o BR-DWGD é de 0,1°.
7. **Rodada nova** (Emenda das redes que chegarem depois, item 2): usa a mesma unidade. Um pixel que ganhar estação de
   teste passa a ter veredito.
8. **Já visto (regra 5):** os testes `d39_cota_ee`, `d39_evaonline` e `d39_teste_bandas`, o `qc_2b2` parcial e o M1 do
   D38. Nenhum compara a grade própria com o BR-DWGD.
9. **Não muda:** o §4, os passos do §5, as emendas 1 e 2, a Emenda do §5 (fora o item 3, que esta fecha), a Emenda das
   redes, o rascunho da emenda 3, as escolhas 1a, 1b, 5A e 12A, as decisões de 13/12 sobre os pontos que pioram
   (BR-DWGD com aviso e pendente; opções A e B fora do V2) e a R1. Não aprova nem roda nada.

## Emenda da resolução da etapa 2 da R1 (15/12/2026, ~16h30 de Brasília)
**Autorização do responsável (15/12/2026, ~16h27 de Brasília):** "Cancelar as 5 rodadas presas / Emenda do 0,1° no D39 /
Nota no CLAUDE.md / Investigar o ECMWF" (quebras de linha marcadas com " / "), em resposta à pergunta "Quais dos 4 pedidos à
parte do SAB você autoriza agora?", cujo texto pronto deste item era: "Pode gravar no D39 a emenda datada da decisão de 15/12
(~08h53, SAB_V2 primeiro todo a 0,1°), mudando a emenda 2, item 1, e a emenda da unidade do ponto, itens 1 e 6, com a linha
no topo do registro no mesmo commit, depois da revisão do decisor-sab sem ❌. Nada roda nem vai ao Earth Engine."
**De onde vem:** a decisão do responsável de 15/12/2026, ~08h53 de Brasília, nas palavras dele: "Vamos primeiro padronizar o
v2 tudo para 0.1 e posteriormente acharmos um modo de fazer todos os dados padrões a 0.05 se for viável." (topo do
`registro/SAB_V2_DECISOES.md`, entrada "15/12/2026: DECISÃO DO RESPONSÁVEL: SAB_V2 primeiro todo a 0,1°", commit cb4a0807).
Texto do `pesquisa/resultados_d39/RASCUNHO_EMENDA_RESOLUCAO_D39.md` (escolha 8-1, commit e8431a45), com uma mudança de
redação no item 3 (a emenda 3 ainda é rascunho). Fixada antes de qualquer disparo da grade do D39 (regra 5): a grade não
rodou e não existe comparação dela com o BR-DWGD (item 8 da Emenda da unidade do ponto); o teste de resolução da emenda 1
não existe (`pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.13). Visto depois de 13/12: só o `d39_teste_b9`
(14/12; `pesquisa/resultados_d39/TESTE_B9.md`), que mede a grade e o erro de ida e volta em 16 bits, não a qualidade de
nenhuma resolução. Só texto; nenhuma margem, métrica ou classe muda; nada roda nem grava.
1. **Resolução na etapa 2 da R1:** todas as bandas do SAB_V2 saem a 0,1°, na grade lida do SAB_V1: 452 × 391 pixels,
   transformação afim [0,09999847412109375; 0; −74,0; 0; −0,09999847412109375; 5,300001621246338] (lida de
   `SAB_V1/SAB_2026_01_01`, `pesquisa/resultados_d39/TESTE_B9.md` l.8). Vale para as 8 bandas da grade própria (emenda 2,
   item 1) e para as 8 do ERA5-Land calibrado (emenda 2, item 2).
2. **Emenda 2, item 1 (l.209), "A resolução de cada banda sai do teste da emenda 1":** na etapa 2 da R1, a resolução de
   cada banda é 0,1°, pelo item 1 desta emenda; o teste da emenda 1 fica para a etapa posterior (item 4).
3. **Emenda da unidade do ponto:**
   - item 1 (l.289), "na resolução que sair do teste da emenda 1": na etapa 2 da R1, o pixel de 0,1° da grade do item 1
     desta emenda;
   - item 6 (l.302-303): a primeira parte, "a família de Holm e os blocos da reamostragem no nível do pixel", continua a
     ser fixada na emenda 3, antes do disparo, e vale no pixel de 0,1°; a segunda parte, "o que se entrega quando a
     variável sai a 0,05° e o BR-DWGD é de 0,1°", passa para a etapa posterior, porque na etapa 2 nenhuma variável sai a
     0,05°.
4. **Emenda 1 (l.162-197) para a etapa posterior:** o teste de resolução 0,1° × 0,05° por variável, com os concorrentes
   (a), (b) e (c), as covariáveis do item 2 dela e a regra do item 4 dela, fica gravado como está e não roda na etapa 2 da
   R1. Quando a etapa posterior rodar, ela usa a regra da emenda 1 como foi fixada em 11/12/2026. Se a etapa posterior é
   viável, quando roda e como grava ainda não está decidido; cada passo pede "pode" próprio do responsável (regra 0).
5. **Regra 5 na etapa posterior:** quando o teste da emenda 1 rodar, os resultados da grade a 0,1° da etapa 2 já terão
   sido vistos. Isso fica declarado agora, e a regra da emenda 1 não muda por causa deles.
6. **Passam para a etapa posterior, sem apagar texto, como já decidido em 15/12/2026 ~08h53:** a seção "Geometria e
   entrega a 0,05° (D39 l.302-303)" do `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` (itens (a) a (e) e as 4 notas de
   15/12); a decisão das duas coleções de 15/12 ~07h40; a nota do "mesmo pixel" da 12A a 0,05°; o rascunho do D43
   (`pesquisa/resultados_d43/RASCUNHO_PROTOCOLO_D43.md`).
7. **Não muda:** o §3, passo 5 (interpoladores e covariáveis, inclusive altitude, ERA5-Land e satélite), que vale a 0,1°;
   o §4 e os passos do §5; a emenda 2 fora do item 1; a Emenda do §5; a Emenda das redes que chegarem depois; a Emenda da
   unidade do ponto fora dos itens 1 e 6; o rascunho da emenda 3 (inclusive a seção "Holm e blocos no nível do pixel (D39
   l.302-303)" e as escolhas do responsável registradas nela, que valem no pixel de 0,1°); as escolhas 1a, 1b, 5A e 12A
   (a 12A a 0,1° não muda); a R1. Não aprova nem roda nada.

## Emenda 3 (17/12/2026): controle de qualidade, duplicatas, defasagem, homogeneidade e pixel
**Autorização do responsável:** 17/12/2026, ~15h34 de Brasília (18:34:51 UTC): "Pode gravar a emenda 3 do D39 (controle de qualidade, duplicatas, defasagem, homogeneidade e pixel), com a semente do bootstrap do D39 20261217, com o texto de /tmp/sabw/emendas/EMENDA3_D39.md (SHA-256 e69859a5d8519cc9413148cc3c0c6f8a881bd694b8e7b855d0bc056157f88be9), conferido pelo decisor-sab em 17/12/2026, no fim do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md, depois da Emenda da resolução da etapa 2 da R1 (l.312-354), trocando o marcador da autorização pelas minhas palavras e a hora deste pode, num commit só no validacoes-2, esperando a liberação da coordenação, com linha no topo do registro/SAB_V2_DECISOES.md e no diário, e conferência no GitHub. Só texto: não muda código, não roda nada, não dispara a fila nem vai ao Earth Engine."
**De onde vem:** texto do `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` (abaixo, "E3"), só com as opções escolhidas pelo
responsável de 12/12 a 17/12/2026 ("Escolha do responsável" em cada ponto); as opções não escolhidas ficam no rascunho, sem
uso. Citações do validacoes-2 em 5db19049; cada item dá a linha do E3 e o commit que a escreveu (git blame). Outras siglas:
"L" = `pesquisa/resultados_d39/RASCUNHO_LIMITES_S3_D39.md`; "ESP" = `pesquisa/resultados_d39/ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md`.
Fecha o que o §2b.2 (l.56-71), o §3, passos 1 e 2 (l.97-105), e a Emenda da unidade do ponto, item 6 (l.302-303, primeira
parte), deixam para esta emenda. Os limites do §3, passos 3 a 6 (Angström, vento, interpolação e rede guardada), vão na
emenda dos limites, logo abaixo.
**Regra 5:** fixada antes de qualquer disparo da grade do D39: a grade não rodou, não houve sorteio da rede guardada e não
existe comparação da grade própria com o BR-DWGD (l.261-262 e l.306-307). Já vistos, declarados (E3 l.67-92, f01a6720): o
controle parcial de 11/12 (`qc_2b2`, só precipitação diária: contagens, pares a ≤ 1 km, r em defasagem 0 e ±1 dia, os 3
pares de fonte original; o `DEFINICOES_PRE_DADOS.md` regravado depois das saídas); o QC mensal do D38 §3; a busca de quebra
do D10; os extremos da ANA no D17; as variáveis do ar das automáticas no D37 M1. Vistos depois, antes das escolhas que os
usam: a medida `d39_relevo` (`pesquisa/resultados_d39/RELEVO.md`, Parte B), antes da AV-1 e da AZ-1 (item 10); as contagens
da linha reta nas 626 convencionais do INMET (vento 72.809 → 88.019 valores reprovados, +15.210, +20,9%), antes da LR-A
(item 7; E3 l.433, 5a921a2a); testes do decisor-sab só com dados simulados, fora do repositório (itens 9 e 11). A escolha 2
tirou o limite de 0,10 no r por ter sido escolhido depois de ver os pares (E3 l.44, fad49ac6); a escolha 3 e a escolha 11
tratam de coisas já vistas e ficam como desvio declarado (E3 l.45 e l.53). **Ordem:** pela condição de 12/12/2026 02h34
(E3 l.18-31, 7ee7ca22; l.279), esta emenda é gravada depois dos downloads do §2b.1 (escolha 5-a, cumprida em 15/12; topo do
`registro/SAB_V2_DECISOES.md`, entradas de 15/12 da 5-a e da condição dela), da conferência de Durre et al. (2010) (14 e
15/12; E3 l.287, 0baab88c) e do teste sintético rodado contra as funções vazias (item 12): desvio declarado da ordem da
emenda 2, item 5 (l.227-233), como a l.281-282 já fez. Só texto; nenhuma margem, métrica ou classe do §4 muda; nada roda
nem grava.
**Semente do bootstrap do D39 (SE-1):** 20261217, escrita pelo responsável no "pode" desta emenda (L l.245, 1d014c33; inteiro
de 8 dígitos AAAAMMDD, diferente da semente da rede guardada e das já usadas no projeto, lista da L l.245). Vale na B3 e na
PP1 (item 11), no deslocamento por estação (DS-1, item 1), no valor crítico do SNHT (SN-1, item 9) e, pela emenda dos
limites, na IH-1 e na VS-1 do sub-item (ae) da L.

1. **Janela do dia e defasagem** (§2b.2 item 3, l.61-62):
   - escolha 1 (E3 l.22 e l.43; 7ee7ca22, fad49ac6): precipitação de 10 UTC de D−1 a 10 UTC de D (hora da leitura da ANA e
     das automáticas no BR-DWGD); variáveis do ar de 0 a 24 UTC; as convencionais do INMET (12 UTC) com deslocamento de 2 h
     declarado; declaradas a troca de janela em 2026 (ERA5-Land de 00 a 24 UTC) e a mistura de janelas em P − Qs;
   - escolha 2 (E3 l.44, fad49ac6): sem limite no r; cada rede com o deslocamento da sua convenção documentada; uma estação só
     é corrigida com ≥ 2 vizinhas de outra rede, o deslocamento alternativo vencendo em todas e o IC 95% da diferença de r
     excluindo 0; por trecho;
   - DS-1 (E3 l.443-449; 401ca403, 80bedb14) [proposta]: alternativas −1 e +1 dia; trecho = cada parte da série entre trocas
     registradas no metadado (sem troca, a série inteira); por vizinha de outra rede com ≥ 365 dias em comum no trecho, em
     ≥ 2 anos civis, IC 95% percentil de 2.000 sorteios dos anos civis com a semente 20261217 (leitura declarada da SE-1);
     corrige para a alternativa com o IC inteiro acima de 0 em todas as vizinhas válidas, com ≥ 2; com menos de 2, fica o
     deslocamento da rede; alternativas opostas tiram o trecho com o código "defasagem" (o "descartada" da l.62); [nota de 21/12/2026: a DS-1 vale só para a precipitação; ver as "Notas datadas de 21/12/2026 sobre a DS-1", no fim do protocolo; sem apagar texto]
   - MH-1 (E3 l.459-464, 8c75e073) [proposta]: nas séries horárias, o dia só tem valor com ≥ 22 horas com dado na janela da
     variável; o valor do dia é a soma (precipitação, radiação solar), a máxima das máximas e a mínima das mínimas horárias
     (temperatura máxima do ar, temperatura mínima do ar) e a média (demais).
2. **Duplicatas** (§2b.2 item 2, l.59-60):
   - LD-1 (E3 l.567-573; 2086c89d, 52ccda87): as duplicatas, dentro da mesma fonte e entre fontes, em todas as variáveis,
     ficam numa etapa própria do §2b.2, antes de `qc()` (item 12), com função e teste próprios; `qc()` recebe o diário sem
     as séries retiradas;
   - as 10 definições do E3 §1 (l.94-110, f01a6720), sem mudança: dias em comum na mesma data nominal, defasagem 0; ≥ 365
     dias em comum (abaixo, inconclusivo); r de Pearson da precipitação diária; idênticos = |diferença| ≤ 0,05 mm em ≥ 99%
     dos dias em comum; a ≤ 1 km: inconclusivo, duplicata por idênticos, duplicata por r ≥ 0,99 ou não duplicata (ANA
     convencional × telemétrica: "co-localizado, instrumentos diferentes"); dia com dado e tamanho mínimo provisório como
     no item 6 e 7 de lá; distância haversine, raio 6.371,0 km; fora do Brasil a mais de 50 km da divisa; r em ±1 dia só
     como informação;
   - 2B, tolerâncias e co-localizados (ESP l.34, l.37 e l.38; E3 l.301-304, 7a4ecbf3), escolhas de 13/12: na temperatura
     máxima do ar, na temperatura mínima do ar, na umidade relativa do ar, na velocidade do vento e na radiação solar,
     duplicata só com ≤ 1 km e valores idênticos; **mudança datada da l.59: o r ≥ 0,99 vale só na precipitação** (DA1, E3
     l.309); tolerância de metade do passo de cada fonte (provisórios: 0,05 °C; 0,5 ponto percentual; 0,05 m/s); pares
     co-localizados numa coluna própria; 1A (ESP l.33): faixas de 5 e 10 km só informativas; 3A (ESP l.35): código OMM e
     ICAO só para achar candidatos; par ligado só pelo código a mais de 1 km vira "verificar coordenada"; 4A (ESP l.36):
     GHCNh agregado nas janelas do item 1, dia só com ≥ 22 horas;
   - DA2-1, DA3-1, DA4-1 e DA6-1 (E3 l.316, 322, 328, 342; 4d12c63d, 43dabffd, 99f21a5b, 712a56e0): nas variáveis do ar,
     par por variável (sai só a série da variável duplicada); dia com dado e dias em comum como os itens 1 e 6 do §1, por
     variável, ≥ 22 horas de 0 a 24 UTC nas horárias; tamanho mínimo provisório por variável (≥ 1 ano civil com ≥ 80% dos
     dias, ≥ 292 em 365 e ≥ 293 em 366); na velocidade do vento, "idêntico" compara a velocidade medida, antes da conversão
     para 2 m (leitura declarada da ESP l.37);
   - TR-1 (E3 l.453-457, a6f53888) [proposta]: na radiação solar, valores em MJ m⁻² d⁻¹ e tolerância igual à metade do maior
     dos dois passos (da ficha da fonte; sem ficha, o menor intervalo positivo entre valores distintos da estação);
   - DF-1 (E3 l.360-367, 79db7e5f) [proposta]: as mesmas regras valem dentro da mesma fonte (desvio declarado do "mais de uma
     fonte" da l.59); fica a série com mais dias com dado, sem QC; no empate, a de menor código; a outra sai com o código
     "duplicata"; com < 365 dias em comum, as duas ficam; OC-1 (E3 l.502-506, b24d2c97) [proposta]: código como no arquivo,
     comparado como texto, byte a byte, em UTF-8;
   - interface da etapa, escolhas de 17/12 (E3 l.578-646; bd6683bb, a998f34e) [proposta]: MF-1 (módulo
     `pesquisa/sab_v2/duplicatas_d39.py`, função `duplicatas(...)`, teste `pesquisa/sab_v2/teste_duplicatas_d39.py`); DE-1
     (diário na data nominal do arquivo, antes da janela e do deslocamento do item 1; ⚠ dois diários na precipitação das
     automáticas do INMET); CE-1 (`cadastro` da IT-1 com `operadora`, `código OMM` e `código ICAO`; "operadora INMET" quando
     o texto traz "INMET"); FI-1 (`fichas` com unidade e passo); VM-1 (tabela `vento_medido`, altura só como informação);
     SR-1 (séries retiradas nas colunas da tabela de marcas da IT-1 mais `rede`; teste "duplicatas", código "duplicata",
     "marcado por" = "<rede>:<código>" da série que fica); PM-1 (pareamento com as 16 colunas do `PAREAMENTOS.csv` de 11/12
     e mais sete); OD-2 (par sem regra de fonte original sai "A_DECIDIR", e a rodada para antes de `qc()` até o responsável
     decidir); CN-1 (por rede e variável: duplicatas, inconclusivas, co-localizadas e novas, as faixas da 1A e os pares
     "A_DECIDIR"); "idêntico" = |diferença| ≤ tolerância + 10⁻⁶; o `regras` é o mesmo da IT-1; a etapa não sorteia.
3. **Fonte original** (l.59-60): E3 §2 (l.112-117, f01a6720): INMET × ANA com operadora INMET, fica a do INMET; ANA
   convencional × telemétrica, cada uma original da sua série com r < 0,99 (co-localizadas), "a decidir" com r ≥ 0,99;
   escolha 3 (E3 l.45, fad49ac6): nos 3 pares 82184 × 152003, 83225 × 1238029 e 83867 × 2649021, fica o INMET (pares já
   vistos, desvio declarado); DA5-1 (E3 l.336, 1010e9ee): nas variáveis do ar, a rede que opera é a original (INMET ×
   GHCN-Daily ou GHCNh: fica a do INMET); qualquer outro caso vai ao responsável, pela OD-2 (item 2).
4. **Ordem dos testes e verificação** (§2b.2 item 4, l.63-68): OT-1 (E3 l.391-396; 401ca403, 76923338) [proposta]: depois
   das etapas do §2b.2 (coordenada, duplicatas, janela e deslocamento), estação por estação: (1) faixas físicas (item 5);
   (2) consistência interna (item 6); (3) status da ANA, linha reta e acumulados (item 7); (4) QC com vizinhas (item 8), na
   ordem precipitação diária, variáveis do ar diárias, unidades trocadas, precipitação mensal, zeros falsos; (5)
   homogeneidade (item 9); o valor reprovado não entra em nenhum teste seguinte (nem como alvo, vizinha, percentil, rank ou
   mediana); o marcado segue até a verificação; nos acumulados, "sem dado" é só a ausência no arquivo. VV-1 (E3 l.398-403,
   90de62fa) [proposta]: a "verificação pelas vizinhas" é o teste do item 8 da mesma variável; o que ele reprova sai com o
   código "vizinhas" e a coluna "marcado por"; o que não pode ser testado fica, com o aviso "não verificado", contado por
   variável e região.
5. **Faixas físicas** (§3 passo 1, l.98): a tabela do E3 §4 (l.136-146, f01a6720/a9b2359f/ad06191a), com a escolha 4 (E3
   l.46, a9b2359f): reprova precipitação < 0 mm ou > 1.828,8 mm (Durre et al. 2010, Tabela 1, conferido); temperatura
   máxima do ar < −20 °C ou > 50 °C; temperatura mínima do ar < −20 °C ou > 40 °C; umidade relativa do ar < 0% ou > 100%;
   velocidade do vento a 2 m < 0 ou > 40 m s⁻¹; radiação solar < 0 ou > Ra (FAO-56). Vai para verificação (item 4):
   precipitação > 300 mm; temperatura máxima do ar > 45 °C; temperatura mínima do ar < −10 °C; umidade relativa do ar < 5%;
   velocidade do vento a 2 m > 15 m s⁻¹; radiação solar > 1,1 × Rso ou < 0,03 × Ra [proposta, menos Ra]. RQ-1 (E3 l.437-441,
   0fe14dc3) [proposta]: Rso = (0,75 + 2×10⁻⁵·z)·Ra (FAO-56, eq. 37, conferida), z pela altitude do item 10. VB-1 (E3
   l.351-358, db91ee13) [proposta]: fica a faixa; o valor de estação entre 1.310,68 mm (máximo da banda de 16 bits;
   518,12 mm, 28,3%, abaixo dos 1.828,8 mm) e 1.828,8 mm vai para verificação como todo valor > 300 mm e, se aprovado, entra; se
   algum pixel passar de 1.310,68 mm, a contagem de cortes da codificação sai diferente de 0, a gravação para e o caso vai
   ao responsável.
6. **Consistência interna** (§3 passo 1, l.99), o E3 §5 (l.148-153, f01a6720/5ee9fcaf/ad06191a), pelas escolhas de 15/12 (Durre et al. 2010,
   Tabela 1 e Tabela 3, conferidos; E3 l.287): antes do teste iterativo, IG-1 (E3 l.289, 7eebf01d): temperatura máxima do ar
   e temperatura mínima do ar as duas iguais a 0 °C no mesmo dia, as duas reprovadas; 10 ou mais dias no mês com a máxima
   igual à mínima, todas as do mês reprovadas; M-igual (E3 l.253-254, ee25ee04) [proposta]: a igualdade que sobrar vai para
   verificação, sem reprovação automática e fora do teste iterativo; teste iterativo, M-3, 4a-2 e V-1 (E3 l.254, 261, 288;
   ee25ee04, d265c88c, b1849820): a temperatura mínima do ar acima da temperatura máxima do ar no mesmo dia, sem tolerância
   (l.99), e a máxima abaixo da mínima do dia anterior ou do seguinte em mais de 1 °C contam como inconsistências; em cada
   volta, percorrida a série inteira, são reprovados todos os valores com o maior número de inconsistências, empates
   incluídos (mistura declarada da l.99 com o método do artigo); amplitude defasada, 4b-1 e AD-1 (E3 l.268, 290; 49f5a3aa,
   59e70222): máxima ≥ a maior mínima dos dias anterior, mesmo e seguinte + 40 °C, reprovadas a máxima e as três mínimas; a
   variante da mínima (≤ a menor máxima − 40 °C), reprovadas a mínima e as três máximas; AF-1 (E3 l.488-493, 1319e3fe)
   [proposta]: só os dias presentes; roda com o valor do dia e pelo menos um dos três do outro lado; radiação solar > Ra,
   reprovada.
7. **Linha reta, status, acumulados, zeros falsos e unidades** (§2b.2 item 4, l.64-67), o E3 §6 (l.155-168) com:
   - LR-A (E3 l.433-434, 5a921a2a) [literatura, conferida no PDF de Durre et al. 2010 em 16/12/2026, p.1618 e Tabela 1]: 20
     ou mais valores presentes iguais seguidos são reprovados; falta e valor já reprovado são pulados, sem limite; na
     precipitação, os zeros também são pulados; escolha 6 (E3 l.48, fad49ac6) [proposta]: o mesmo limite na umidade
     relativa do ar, na velocidade do vento e na radiação solar; na velocidade do vento os zeros contam e as sequências de
     zero também são reprovadas (extensão declarada; a LR-1 fica sem uso);
   - escolha 7 (E3 l.49, fad49ac6): status da ANA: só o status 1 no principal; sensibilidade com 1 e 2, como o D17
     (`pesquisa/PROTOCOLO_D17_EXTREMOS_CHUVA.md` l.38-39);
   - escolha 8 e PC-1 do (Q1) (E3 l.50 e l.479; fad49ac6, 73c2550d) [proposta]: valor depois de ≥ 2 dias ausentes no arquivo e acima do
     percentil 99 (interpolação linear) dos dias com precipitação > 0,5 mm da série inteira, sem os reprovados, vai para
     verificação; com < 100 dias com precipitação, o teste não se aplica;
   - escolha 9 e MZ-1 (E3 l.51 e l.486; fad49ac6, 3fec4054) [proposta]: mês todo em 0 mm, com média daquele mês do calendário ≥ 100 mm
     nos anos com o mês válido (sem o próprio mês; ≥ 5 anos), enquanto ≥ 3 vizinhas a ≤ 150 km somam ≥ 50 mm cada: o mês
     vira sem dado;
   - escolha 10 e BU-1 (E3 l.52 e l.500; fad49ac6, 9512ba66) [proposta]: razão entre o total mensal da estação e a mediana das vizinhas
     dentro de um fator 1,5 de 10, de 1/10 ou de 1/25,4, bordas exatas e dentro, em ≥ 12 meses de calendário consecutivos,
     válidos e na mesma faixa (mês inválido, sem 3 vizinhas ou com 0 mm interrompe): o trecho vai para verificação.
8. **QC com vizinhas** (§3 passo 1, l.100): o E3 §7 (l.170-181):
   - vizinhas, escolha 11 e CV-1 (E3 l.53 e l.424; ad06191a, a60faed7) [proposta]: rede = fonte × tipo do cadastro; em cada
     teste, entram primeiro as da mesma rede com valor no dia, da mais próxima à mais distante, até o máximo do teste (5 a
     ≤ 150 km; 7 a ≤ 75 km no teste da precipitação diária); com menos de 3, completam as de outras redes, já com a
     defasagem corrigida, até esse máximo; estações a ≤ 1 km do alvo não entram; com menos de 3, não julgada; iterativo, uma
     estação por vez, a de maior desvio. Desvio declarado: muda o "mesmo do D38 §3" da l.100 e o "com < 3, não julgada" do
     D38 l.77 e do D35 l.376;
   - precipitação diária, 4c-1 (E3 l.176 e l.276; 5ee9fcaf, f2250360) [literatura, conferido no artigo, apêndice C], com DZ-1,
     DB-1, RK-1 e VS-1 do (VS) do E3 (l.291-294; b6708d28, 98031ccc, fb59a97a, bf319940), GL-1 (l.382, aa28254b) e NV-1
     (l.389, e9744f2e): vizinhas a ≤ 75 km com total presente e não reprovado, até 7 por dia, ≥ 3 em cada um dos dias −1, 0 e
     +1 (senão, o total não é testado); grandeza = a menor diferença absoluta entre o total do alvo e os das vizinhas nos
     3 dias (zero com o alvo entre o menor e o maior); Δrank pela DZ-1, tratado como 1 abaixo de 1; rank percentual = 100 ×
     rank médio ÷ n entre os totais > 0 não reprovados da estação, janela de 29 dias centrada, ≥ 20 valores; limite =
     −45,72·ln(Δrank) + 269,24 mm, ou 269,24 mm sem Δrank (30,76 mm, −10,3%, abaixo dos 300 mm do item 5; os dois convivem);
     diferença maior que o limite: o total do alvo é reprovado, de forma automática;
   - variáveis do ar diárias, escolha 12 e AA-1 (E3 l.54 e l.417; fad49ac6, e97ba1f8) [proposta]: anomalia = valor − mediana da
     estação naquele mês do calendário; d = anomalia − mediana das anomalias das vizinhas; reprovado quando |d − mediana de
     d| > 5 × 1,4826 × MAD (estação × mês do calendário, sem os reprovados), com ≥ 20 valores e MAD > 0;
   - precipitação mensal, escolha 13 e AM-1 (E3 l.55 e l.410; fad49ac6, 19259e24) [proposta]: mês válido pelo D6 e ≥ 3 vizinhas com o
     mês válido; |ln(total da estação ÷ mediana das vizinhas)| > ln 2 (declarado diferente do D38); iterativo por mês, a
     estação de maior desvio tem todos os dias do mês reprovados, com o código "vizinhas"; mês com 0 mm vai ao teste de
     zeros falsos.
9. **Homogeneidade** (§3 passo 2, l.102-105): o E3 §8 (l.183-192, f01a6720/fad49ac6): Pettitt e SNHT com α = 0,01, n efetivo
   pela autocorrelação de ordem 1, candidata quando os dois concordam a ± 12 meses (D10 l.57-59); série mensal da estação
   contra a mediana das vizinhas do item 8, em diferença (temperaturas, umidade relativa do ar) ou em ln da razão
   (precipitação, radiação solar, velocidade do vento; escolha 14, E3 l.56); mês válido pelo D6; ≥ 6 anos válidos de cada
   lado; vizinhas com quebra confirmada saem da referência antes de testar as outras (escolha 14); quebra confirmada =
   aparece também com outra combinação de vizinhas ou coincide com troca registrada no metadado; o trecho anterior sai da
   grade e fica só para conferência; a correção do degrau é outra emenda. Escolhas de 16/12 (E3 l.538-562, 78336b36)
   [proposta; leitura declarada do código do D10, `pesquisa/d10/d10_etapa2.py`]: VQ-1 (segmentação binária até 3 níveis,
   ≥ 72 meses válidos de cada lado; sai o trecho anterior à última quebra confirmada); MQ-1 (data = média arredondada das
   datas dos dois testes; "aparece também" e "coincide" a ± 12 meses); XC-1 (outra combinação = a da CV-1 sem a vizinha
   mais próxima, entrando a seguinte, até 5); ZR-1 (mês com 0 mm na estação ou na mediana fica fora da série e conta como
   faltante); SN-1 (valor crítico do SNHT por 1.000 séries de ruído branco com o n efetivo arredondado, semente 20261217);
   EF-1 (r1 limitado a 0 a 0,95; n efetivo = n·(1 − r1) ÷ (1 + r1), mínimo 3; Pettitt com K × (n efetivo ÷ n)^1,5).
10. **Altitude, ilhas e tamanho mínimo** (§2b.2 itens 1 e 5, l.56-58 e l.69-71): a altitude da estação é conferida com o
    modelo de relevo da AE-1, fixado na emenda dos limites (item 11 dela, gravada logo depois desta): mais de 100 m vai para
    verificação (l.58); AV-1 e AZ-1 (E3 l.532, 00a50705) [proposta]: a estação marcada leva "altitude não verificada", sem
    troca nem reprovação automática, e segue com a altitude do cadastro em todas as contas; a estação sem altitude no
    cadastro usa o SRTM 30 m (`USGS/SRTMGL1_003`) no ponto, com o aviso "altitude do modelo", inclusive na Rso do item 5;
    escolha 15 (E3 l.57, fad49ac6): as ilhas A302, 332000, A422 e 1738001 ficam fora da grade continental, só para
    conferência; tamanho mínimo para a grade (l.70) depois do QC: ≥ 1 ano civil com ≥ 80% dos dias, sem os dias reprovados
    pelos itens 5 a 9 e sem os status retirados no item 7, denominador o ano civil inteiro (E3 l.199-201), por variável
    (DA4-1).
11. **Nível do pixel** (Emenda da unidade do ponto, item 6, l.302-303, primeira parte; pixel de 0,1° pela Emenda da
    resolução da etapa 2 da R1): H2 (E3 l.239, 7ff023f0): família de Holm de um pixel só (o p ajustado do pixel é o p do
    bootstrap do pixel); a célula segue o §4 com a família dos 11 estratos da fase 2 do D38; o p de Benjamini e Hochberg ao
    lado, só como leitura; B3 (E3 l.240, 04b7decf): na célula, blocos de 2° × 2° pela coordenada do pixel, 2.000 sorteios,
    semente 20261217; blocos de 1° e de 4° só como sensibilidade, com a decisão que muda marcada (D37 l.482-486); PP1 (E3
    l.241, 9999b525) [proposta]: p e IC 95% do pixel por reamostragem em blocos de 1 ano civil da série do pixel, 2.000
    sorteios, semente 20261217 (desvio declarado do D37 emenda 4, item 2: aqui a amostra é o ano); pixel com período de
    menos de 1 ano civil fica "sem verificação própria" (l.297-298); BP-1 (E3 l.508-514, 86ad0ca2) [proposta]: coluna =
    ⌊(longitude + 74,0) ÷ passo⌋ e linha = ⌊(5,300001621246338 − latitude) ÷ passo⌋, passo 0,09999847412109375°,
    coordenada com 6 casas e conta decimal exata; a estação na linha entre dois pixels fica no pixel a leste ou ao sul.
12. **Implementação e teste** (l.4 e l.233): IT-1 (E3 l.466-472; 401ca403, 3acd6af9) [proposta]: módulo
    `pesquisa/sab_v2/qc_d39.py`, função `qc(diario, cadastro, regras)`; `diario` em tabela longa, já na janela do item 1;
    `cadastro` = (estação, rede, latitude, longitude, altitude, UF, região, trocas de metadado com data); `regras` com cada
    número desta emenda, nada embutido no código; saída = tabela de marcas (estação, variável, data inicial, data final,
    teste, ação, código do `REPROVADOS.csv` da l.91-92, marcado por), na ordem do item 4. Teste antes do código: escrito com
    a saída esperada à mão, revisado pelo decisor-sab caso a caso e rodado contra a função vazia, com a rodada registrada; o
    código só entra com todos os casos passando e a revisão item por item. TD-1 e RT-1 (E3 l.639 e l.646, a998f34e): o mesmo
    caminho na etapa das duplicatas; os casos DUP-1 a DUP-5 saíram do teste do QC para o das duplicatas. Feito até aqui:
    teste do QC e `qc_d39.py` vazio no commit 1396125e (rodada com 52 casos, 0 passaram, registrada em b5ab77b9); RT-1 e
    teste das duplicatas com `duplicatas_d39.py` vazio no commit a423e21b; rodadas contra as funções vazias registradas em
    0741651e (duplicatas: 16 casos, 16 NotImplementedError) e badfedcc (QC: 47 casos, 47 NotImplementedError). SHA-256:
    `teste_qc_d39.py` 4deb6be3457252b6201b3763037c37c56fdc9b8cad7ea2e86536c451a0b4a17a; `qc_d39.py`
    903816608b0c2e315d74bad32a4fc11260e358f65068c9c4813e52a02bd81026; `teste_duplicatas_d39.py`
    ca6b32839b75e79264deff943f42567b80cf0782f0e3ecc33ec0d5316341a03a; `duplicatas_d39.py`
    0c234d57ab1c8948fb7918b0063a2babe5eccf9cc8fb8afc6df08d97718cd6e7. O teste inclui um valor de precipitação entre
    1.310,68 mm e 1.828,8 mm (VB-1; E3 l.285). Escrever o código, mudar os testes e rodá-los pedem "pode" próprio.
13. **Fora desta emenda e o que não muda:**
    - ficam para a etapa posterior do 0,05°, sem apagar texto (Emenda da resolução, item 6): a seção "Geometria e entrega a
      0,05°" do E3 (itens (a) a (e) e as 4 notas de 15/12) e a parte "a 0,05°" da l.302-303;
    - decisões próprias, fora desta emenda (l.229-231): a umidade relativa do ar e a velocidade do vento da grade (escolhas
      16 e 17, E3 l.58-59; a 17 registrada como escolha 7-1, `registro/SAB_V2_DECISOES.md`, commit 66c58f53); a conversão
      do vento e os demais limites do §3 vão na emenda dos limites;
    - seguem não conferidos, declarados: os passos de resolução e a unidade da radiação solar de cada fonte (ESP l.37); se
      os arquivos do GHCN trazem operadora e código OMM (ESP l.35); a janela das leituras das convencionais do INMET nas
      variáveis do ar; Künsch (1989) no artigo (PP1); se a leitura do pixel no Earth Engine segue o piso da BP-1; se um par
      INMET convencional × automática é "mesma fonte" ou entre fontes (E3 l.624); quantos meses o ZR-1 tira no semiárido;
    - não muda: o §4, os passos do §5, as emendas 1 e 2 fora do que está acima, a Emenda do §5, a Emenda das redes que
      chegarem depois, a Emenda da unidade do ponto fora do item 6, a Emenda da resolução da etapa 2 da R1, as escolhas 1a,
      1b, 5A e 12A, as decisões de 13/12 sobre os pontos que pioram e a R1. Não aprova nem roda nada.

## Emenda dos limites do §3 (gravada em 19/12/2026, depois da Emenda 3; palavras do "pode" e, no lugar da hora, "hora não consta na conversa", no item 14)

*Leitura: "rascunho" é `pesquisa/resultados_d39/RASCUNHO_LIMITES_S3_D39.md`; "l.N" sem outro arquivo citado é linha dele, e "(§8, (x))" é o sub-item de origem. Cada código (AN-1, VC-1...) é uma escolha do responsável já gravada no §7 do rascunho, no §8 ((aa) a (ag), l.604-663) ou na nota da l.87 (16/12/2026, ~08h24, 11:24:15 UTC), com data, hora e palavras dele; esta emenda só as junta, sem escolha nova. **Desambiguação:** PC-1 e VS-1 desta emenda são os do rascunho dos limites e vão escritos "PC-1 (L, (af))" e "VS-1 (L, (ae))"; a Emenda 3 tem outros PC-1 (D39 l.484) e VS-1 (D39 l.501). Onde a cláusula copiada diz "a fixar na emenda" ou "apontado, sem opções", o item 13 diz que código a fecha ou, se nenhum, o deixa apontado, sem escolha. **Não muda nenhuma linha da Emenda 3** (l.356-575) **nem roda coisa alguma;** acrescenta, pela GQ-1 (item 5), a chave `guardada` (sim/não) ao `cadastro` da IT-1 (D39 l.549), sem mudar a assinatura da IT-1 (rascunho l.659), e dá no item 12 o SHA-256 atual do teste do QC, no lugar do da D39 l.558.*

**Regra 5.** Fixada antes de qualquer disparo da grade: não houve sorteio da rede guardada nem rodada com dados reais desta emenda, além das declaradas aqui. Já vistos, declarados: a medida `d39_relevo` (ok em 16/12/2026 09:18, como no `fila_estado_d39_relevo.json`, antes das 14:34:34 UTC em qualquer fuso; rodada 49788190085, rascunho §8, (aa) e (ab)), antes da RP-1 e da AE-1 (16/12 14:34:34 UTC); a contagem da MD-1 (rascunho l.268, só INMET convencionais 1991–2020, sem tirar nada da grade); a conferência dos cadastros da RE-1 (rascunho l.262: 22.160 estações, 0 sem região). Os testes sintéticos dos limites usam só dados simulados.

### Item 1. Angström (calibração por região × mês)
- **AN-1** (rascunho, §7, linha 223; origem AN-a): a calibração de Angström das convencionais (D39 l.106-107) é feita por região × mês: as 5 regiões dos estratos do D37 e do D38 (D37 l.51; D38 l.475) × os 12 meses (§1, (AN-a), l.19); o degrau na divisa que a l.19 aponta (D26 l.11-13) fica como custo declarado, atenuado porque a interpolação vem depois.
- **AN-4** (rascunho, §7, linha 224; origem AN-b): entram só pares convencional × automática co-localizados, a ≤ 1 km (`ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md` l.34; escolha 11 do `RASCUNHO_EMENDA3_D39.md`, l.53), com ≥ 365 dias em comum depois do QC (o mínimo da mesma especificação, l.37) (§1, (AN-b), l.24); ⚠ quantos pares a ≤ 1 km existem por região segue não conferido (l.24); se forem poucos, decide a regra de onde faltam pares, (AN-d), sem mudar esta (l.51; regra 5).
- **AN-6** (rascunho, §7, linha 225; origem AN-c): o ajuste é a regressão linear de Rs/Ra contra n/N nos dias em comum: Rs do piranômetro, soma de 0–24 UTC, como no BR-DWGD (BRDWGD l.25); n da convencional; Ra e N pela FAO-56; só os dias aprovados no QC da emenda 3 nas duas séries (§1, (AN-c), l.28); ⚠ a janela do dia da insolação das convencionais segue não conferida (l.28; BRDWGD l.114).
- **AN-8** (rascunho, §7, linha 226; origem AN-d): com a AN-1 (rascunho l.223), a célula é região × mês; a célula com menos de 3 pares válidos (3 como o mínimo de vizinhas do D38 l.76-77) fica com os genéricos 0,25/0,50, com o aviso "Angström genérico" na ficha e no dicionário (§1, (AN-d), l.32); a AN-9 não vale.
- **AN-10** (rascunho, §7, linha 227; origem AN-e): a troca é conferida só como leitura: viés e RMSE (em MJ m⁻² d⁻¹ e %) do coeficiente calibrado × genérico, deixando um par de fora, por região e mês; a troca vale como a D39 l.107 diz ("no lugar dos genéricos"), sem régua nova (§1, (AN-e), l.36); o §4 julga a grade inteira depois.
- **RA-1** (rascunho, §7, linha 270; origem (z)): - Escolha do responsável (16/12/2026, ~00h48 de Brasília (03:48 UTC)): RA-1 em (Q10), sub-item (z) do §8 (regressão da AN-6), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: mínimos quadrados ordinários com intercepto, todos os dias aprovados de todos os pares da célula juntos, sem pesos [proposta] (§8, (z), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q10) não valem.
- **PC-1 (L, (af))** (rascunho, §8, sub-item (af)): viés = estimado − medido e % sobre a média da radiação solar medida; PC-2 fica escrita, sem uso.

### Item 2. Velocidade do vento a 2 m (conversão)
- **VC-1** (rascunho, §7, linha 228; origem VC-a): a conversão para 2 m é conferida só como leitura: onde houver velocidade do vento medida a 2 m e a outra altura no mesmo local (mesma estação ou estações a ≤ 1 km), a razão medida é comparada com o fator da eq. 47 para aquela altura, por região, com IC 95% por reamostragem em blocos de 1 ano civil (como a PP1, `RASCUNHO_EMENDA3_D39.md` l.241); a conversão fica a da escolha 7-1 (eq. 47 da FAO-56, 0,748 a 10 m, altura do metadado; `RASCUNHO_EMENDA3_D39.md` l.59); sem nenhum par, a velocidade do vento a 2 m leva o aviso "conversão para 2 m não conferida com estações" (§2, (VC-a), l.63); ⚠ quais redes medem a velocidade do vento a 2 m ou em duas alturas segue não conferido (l.66).
- **VC-4** (rascunho, §7, linha 229; origem VC-b): a estação sem altura no metadado usa a altura documentada na ficha da rede (§2b.4), quando a ficha a documentar (o INMET a 10 m, BRDWGD l.15 e l.26); sem altura da estação nem da rede, a estação fica fora da velocidade do vento e segue nas outras variáveis (§2, (VC-b), l.69); ⚠ a l.69 cita "BRDWGD l.14", e o vento a 10 m está na l.15 (a l.14 é a radiação solar).
- **VS-1 (L, (ae))** (rascunho, §8, sub-item (ae)): o IC 95% da VC-1 usa 2.000 sorteios e a semente do bootstrap do D39 (a da Emenda 3, 20261217, B3 e PP1; nenhuma semente nova é criada por este item).

### Item 3. Interpolação: escolha do método, nível e parâmetros
- **IN-2** (rascunho, §7, linha 230; origem IN-a): a referência de cada variável é o método que o autor usou nela (BRDWGD l.21-26); um concorrente só a substitui se melhorar com significância (IC 95% inteiro do lado bom e p de Holm < 0,05) na validação cruzada por blocos de 1°, com o RMSE como métrica principal (§3, (IN-a), l.95), a régua que a emenda 1 usa entre resoluções (D39 l.187-189); ⚠ a família do Holm desta régua não está definida na l.95 nem na emenda 1, que diz "como no D38 §1" (D39 l.188): fica a fixar antes de gravar a emenda dos limites, com "pode" próprio.
- **IN-4** (rascunho, §7, linha 231; origem IN-b): um interpolador por variável para o Brasil inteiro; os resultados por região saem só como leitura, e a troca local fica para o §5, passo 3 (D39 l.135), só onde houver veto (§3, (IN-b), l.99); com a IN-2 (rascunho l.230), a significância é julgada no Brasil (⚠ a família do Holm, como na IN-2 (rascunho l.230)). *Acréscimo desta emenda, fora da cláusula: a HF-1 (rascunho l.242) fecha a família do Holm.*
- **IN-7** (rascunho, §7, linha 233; origem IN-c): na referência, os parâmetros do autor, como no IN-6 (i) (l.104: 5 vizinhas, potência 2, decaimento ≈200 km e ≈800 km, 0,0060 °C/m; BRDWGD l.93-96), sem escolher o resto do IN-6; nos concorrentes, só a lista de candidatos de cada parâmetro é fixada na emenda [proposta], e o valor sai da validação cruzada nas estações da grade, com a rede guardada fora (D39 l.121), pela regra da IN-2 (rascunho l.230) (§3, (IN-c), l.110); ⚠ a lista de candidatos ainda não está escrita; ⚠ escolher o valor e comparar com a referência na mesma validação cruzada favorece o concorrente, e a rede guardada, fora de tudo, é a conferência independente; se a validação cruzada que escolhe o valor é aninhada fica a fixar na emenda; é a opção mais cara na fila (l.127).
- **IN-8** (rascunho, §7, linha 232; origem IN-d): na etapa 2, o satélite entra na precipitação como no §3, passo 5 (D39 l.113), com as condições da emenda 1, item 2 (D39 l.177-184), por remissão: produto citado e licença respeitada; CHIRPS e IMERG final não são comparação independente; só no período de cobertura (1981 ou 2000), com o método sem satélite antes; homogeneidade testada no passo 2; e, pela IN-2 (rascunho l.230), só entra se melhorar com significância contra o melhor concorrente sem satélite (D39 l.188-189) (§3, (IN-d), l.114); fica como o rascunho da emenda de resolução manda (`RASCUNHO_EMENDA_RESOLUCAO_D39.md` l.26 e l.29); a IN-9 não vale.
- **HF-1** (rascunho, §7, linha 242; origem (a)): uma família de Holm por variável: as comparações de cada concorrente daquela variável contra a referência, no Brasil, no RMSE; na precipitação, a comparação do satélite contra o melhor concorrente sem satélite (IN-8, l.232) entra na mesma família [proposta] (§8, (a), HF-1, l.247 em 012e005a). Fecha o ⚠ da família do Holm das escolhas IN-2 e IN-4 (l.230-231). Custos declarados: com várias variáveis, a chance de uma troca por acaso em alguma delas passa de 5%; é leitura declarada do "como no D38 §1" (D39 l.188), sem os 11 estratos da HF-3. O ⚠ de como a regra da IN-2 se aplica entre candidatos de um parâmetro da IN-7 (§8, (a), l.250 em 012e005a) segue apontado, sem opções. A HF-2 e a HF-3 não valem.
- **LC-1** (rascunho, §7, linha 243; origem (b)): listas curtas e fechadas de candidatos dos concorrentes [proposta]: (ii) gradiente de altitude {um para o Brasil; por região; por região × estação do ano (DJF, MAM, JJA, SON)}, por regressão nas estações da grade; (iii) interpolação da anomalia {o método do autor na variável; a krigagem de (v)}; (iv) limiar da probabilidade de ocorrência {0,4; 0,5; 0,6}; (v) krigagem: modelo de variograma {exponencial; esférico}, vizinhas {8; 16}, covariáveis {altitude; altitude e ERA5-Land do mesmo dia e da mesma variável}, com o satélite só na precipitação, pela IN-8; os números contínuos do variograma (efeito pepita, patamar e alcance) ajustados ao variograma empírico em cada dobra da validação cruzada, sem lista [proposta] (§8, (b), LC-1, l.255 em 012e005a). Fecha o ⚠ "a lista de candidatos ainda não está escrita" da escolha IN-7 (l.233). Custos declarados: um valor melhor fora da lista não é testado; ⚠ nenhuma lista está em literatura conferida no repositório. Se a validação cruzada que escolhe o valor é aninhada segue apontado, sem opções (§8, (b), l.258 em 012e005a). A LC-2 e a LC-3 não valem.
- **VG-1** (rascunho, §7, linha 267; origem (s)): - Escolha do responsável (16/12/2026, ~00h47 de Brasília (03:47 UTC)): VG-1 em (P15), sub-item (s) do §8 (ajuste do variograma da LC-1), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: por variável × mês do calendário × dobra, com os resíduos diários padronizados pelo desvio padrão do dia; 20 classes de 0 ao dobro do decaimento do autor; mínimos quadrados não lineares com peso pelo número de pares e limites nos parâmetros [proposta] (§8, (s), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (P15) não valem.
- **VA-1** (rascunho, §7, linha 248; origem (f)): a validação cruzada que escolhe o valor dos parâmetros da IN-7 é aninhada [proposta]: a de fora é a da IN-2 (blocos de 1°); em cada dobra de fora, uma validação cruzada de dentro, só com as estações das outras dobras e também por blocos de 1°, escolhe o valor de cada parâmetro da lista da LC-1 pelo menor RMSE no Brasil; o concorrente, com o valor escolhido na dobra, prevê as estações do bloco de fora, e são esses erros que a IN-2 e a família da HF-1 comparam com a referência; o valor que vai para a grade é o que a mesma escolha de dentro dá com todas as estações da grade [proposta], e o valor de cada dobra sai só como leitura (§8, (f), VA-1, l.297 em d0b60f9f; como o D35 l.133-139). Fecha o ⚠ do aninhamento da escolha IN-7 (l.233) e do §8 (b). Custos declarados: a mais cara na fila (cada dobra de fora repete as combinações da lista em todas as dobras de dentro, sobre a IN-7, l.127); o valor pode mudar de dobra para dobra. ⚠ O número de dobras da validação cruzada por blocos de 1° segue a fixar na emenda (§8, (f), l.300 em d0b60f9f). A VA-2 e a VA-3 não valem.
- **RC-1** (rascunho, §7, linha 249; origem (g)): entre candidatos de um mesmo parâmetro, ganha o de menor RMSE no Brasil, sem exigir significância; a regra da IN-2 vale uma vez, para o concorrente com o valor escolhido contra a referência, e só essa comparação entra na família da HF-1 [proposta] (§8, (g), RC-1, l.308 em d0b60f9f; como o D35 escolhe dentro, l.136-139). Com a VA-1 (linha acima), a escolha de dentro não usa os erros que decidem a troca. Fecha o ⚠ da regra da IN-2 entre candidatos (§8, (a), l.256 em d0b60f9f). Custo declarado: leitura declarada do "pela regra da IN-2" (l.233) como a troca da referência; entre candidatos pode escolher ruído, o que a VA-1 corrige. A RC-2 e a RC-3 não valem.
- **RB-1** (rascunho, §7, linha 269; origem (u)): - Escolha do responsável (16/12/2026, ~00h48 de Brasília (03:48 UTC)): RB-1 em (P17), sub-item (u) do §8 (RMSE no Brasil na escolha de dentro da RC-1), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: mediana dos RMSE das estações na validação de dentro; empate pela ordem da lista da LC-1 [proposta] (§8, (u), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (P17) não valem.
- **DB-3** (rascunho, §7, linha 251; origem (h)): a validação cruzada por blocos de 1° tem 10 dobras por regra fixa, sem semente: grupo do bloco = resto, de 0 a 9, de (⌊latitude⌋ + 3 × ⌊longitude⌋) por 10, com o bloco dado pelos graus inteiros abaixo da latitude e da longitude da estação; na VA-1 (l.248), a de dentro usa os mesmos grupos, menos o de fora (9 dobras) [proposta] (§8, (h), DB-3, l.324 em 0427755e). Fecha o ⚠ do número de dobras da escolha VA-1 (l.248; §8, (f), l.303 em 0427755e). Sem semente nova: as duas da SE-1 (l.245) seguem as únicas. Custos declarados: regra nova, sem precedente no projeto nem em literatura conferida no repositório; o treino de cada dobra perde cerca de 10% dos blocos; o número de estações por grupo varia. Seguem os ⚠ do (h): as bordas dos blocos de 1° ficam a fixar na emenda (l.325 em 0427755e; a D21 usou os graus inteiros); quantos blocos de 1° têm estação da grade não está contado (l.326 em 0427755e); nenhuma das três opções está em literatura conferida no repositório (l.327 em 0427755e). O DB-1 e o DB-2 não valem.
- **BB-1** (rascunho, §7, linha 266; origem (v)): - Escolha do responsável (16/12/2026, ~00h47 de Brasília (03:47 UTC)): BB-1 em (P18), sub-item (v) do §8 (bordas dos blocos de 1° da DB-3), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: bloco = (⌊latitude⌋, ⌊longitude⌋), piso matemático com coordenada de 6 casas e conta decimal exata; sobre o grau inteiro, o bloco ao norte ou a leste [proposta] (§8, (v), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (P18) não valem.
- **GD-1** (rascunho, §7, linha 258; origem (n)): as dobras ficam como estão (DB-3, l.251, e uma estação de fora, D39 l.118); ao prever uma estação de fora, saem do treino daquela previsão as estações do mesmo sítio (RG-6, l.237), nas duas validações cruzadas e na de fora e na de dentro da VA-1 (l.248) [proposta] (§8, (n), GD-1, l.388 em f413835a). Custos declarados: regra nova; o treino de algumas previsões perde uma ou mais estações (só nos sítios); "deixa uma estação de fora" passa a "deixa o sítio de fora", leitura declarada da D39 l.118. Seguem os ⚠ do (n): quantos sítios com mais de uma estação existem, e quantos cruzam uma linha de grau inteiro, não está contado; nenhuma das opções está em literatura conferida no repositório. A GD-2 e a GD-3 não valem.
- **IH-1** (rascunho, §7, linha 257; origem (m)): o IC 95% e o p de Holm da IN-2 seguem o D37: o RMSE de cada estação da grade na série inteira das previsões da validação cruzada de fora (VA-1, l.248); a diferença concorrente − referência por estação; a estatística do Brasil é a mediana dessas diferenças, ponderada pelo número de vezes que o bloco saiu; IC 95% percentil de 2.000 sorteios de blocos de 2° × 2° pela coordenada da estação; p bicaudal pela fórmula do D37 (l.207-208); Holm na família da HF-1 (l.242); blocos de 1° e 4° e o p de Benjamini e Hochberg só como leitura, com a decisão que muda marcada (D37 l.481-486; como a B3); semente: a do bootstrap do D39 da SE-1 (l.245), sem semente nova [proposta] (§8, (m), IH-1, l.379 em f413835a). Custos declarados: a mediana das diferenças por estação não é o RMSE de todos os pares do Brasil (leitura declarada do "RMSE no Brasil" da IN-2, l.230); usar aqui a semente que a SE-1 nomeia para a B3 e a PP1 é leitura declarada. Segue o ⚠ do (m): Künsch (1989) e Lahiri (2003) não conferidos no artigo. A IH-2 e a IH-3 não valem.
- **NA-1 e FA-1** (rascunho, §7, linha 256; origem (l)): no concorrente "interpolação da anomalia sobre a normal" a 0,1° (D39 l.114), a normal é mensal, por estação, de 1991–2020, com pelo menos 24 dos 30 anos válidos em cada mês (80%, como os 80% da D39 l.70), com o mês válido pela regra do D6 (≥ 25 dias; precipitação com todos os dias), como na homogeneidade [proposta] (§8, (l), NA-1, l.366 em f413835a); a forma é a da emenda 1 (c) (D39 l.173-175): somada nas variáveis do ar; na precipitação, razão sobre a normal da quantidade nos dias chuvosos (> 0,5 mm, D39 l.119), aplicada só nos dias com ocorrência, como nas duas etapas da LC-1 (iv) (l.243) [proposta] (§8, (l), FA-1, l.370 em f413835a). Custos declarados: a estação sem 24 anos válidos em 1991–2020, como as automáticas desde 2000, fica fora deste concorrente e segue nos outros (⚠ quantas não está contado); no mês seco, a normal da quantidade sai de poucos dias chuvosos (⚠ o mínimo de dias chuvosos fica a fixar na emenda). Segue o ⚠ do (l): como a normal das estações vai a 0,1° fica a fixar na emenda. A NA-2, a NA-3, a FA-2 e a FA-3 não valem.
- **NG-1 e MD-1** (rascunho, §7, linha 268; origem (t)): Escolha de 16/12/2026, ~08h11 de Brasília (11:11:59 UTC), no rascunho l.268: no (P16), sub-item (t) (l.537-548), ficam a NG-1 (a normal das estações vai a 0,1° pelo mesmo interpolador da anomalia escolhido na LC-1 (iii), com o gradiente de altitude da LC-1 (ii) nas variáveis do ar, em cada dobra, só com as estações do treino) e a MD-1 (a normal da quantidade de um mês do calendário exige ≥ 20 dias chuvosos no total dos anos válidos de 1991–2020; com menos, a estação fica fora deste concorrente naquele mês). Números da MD-1 (INMET convencionais, 1991–2020, ≥ 24 anos válidos, contagem da nota de reabertura de 16/12/2026 ~08h01 (11:01:45 UTC), rascunho l.268): tira 130 de 2.468 estação-meses (5,3%), em 63 de 243 estações, de junho a novembro. Com esta escolha, o (P16) deixa de estar reaberto, e o teste sintético volta a usar o resultado esperado do (t). Nenhuma das opções está em literatura conferida no repositório (l.547); o 20 é o mesmo da RK-1 (`RASCUNHO_EMENDA3_D39.md` l.293).
- **PS-1** (rascunho, §7, linha 255; origem (k)): na etapa 2, o produto de satélite da precipitação é o CHIRPS v2 diário, de 01/01/1981 até a última imagem do UCSB-CHG/CHIRPS/DAILY lida antes do primeiro disparo, com a data registrada na ficha da fonte (§2b.4); antes de 1981 e depois dessa data, o método sem satélite [proposta] (§8, (k), PS-1, l.353 em f413835a). Fecha o "produto não escolhido" da escolha IN-8 (l.232), cujas condições seguem valendo (licença, período de cobertura, homogeneidade e, pela IN-2 e pela HF-1, só entra se melhorar com significância contra o melhor concorrente sem satélite). Custos declarados: a série muda de método em 1981 e no fim de 2026 (a última imagem lida em 09/12 é de 31/10/2026; ⚠ o inventário mais antigo dá 30/09/2026, §8 (k)); de 2027 em diante, só a v3, em outra emenda; estações próprias do CHIRPS sem lista publicada. A PS-2, a PS-3 e a PS-4 não valem. [Nota de 16/12/2026: o CHIRPS publica lista mensal das estações usadas; ver a nota na l.126 do PROTOCOLO_D41; nada mais muda.]
- **VZ-1** (rascunho, §7, linha 260; origem (p)): as listas mensais de estações do CHIRPS (CHC) do período da PS-1 são baixadas antes do primeiro disparo e registradas com o SHA-256 na ficha da fonte; cada estação × mês da precipitação a ≤ 1 km de uma localização da lista daquele mês fica marcado, e mês sem lista legível conta como marcado; (a) os estação × mês marcados saem da comparação do concorrente com satélite contra o melhor sem satélite (IN-8, HF-1, IH-1), nos mesmos pontos e dias, e, se não sobrar estação × mês, o satélite não entra; (b) se o satélite entrar na grade, os estação × mês marcados saem da precipitação da rede guardada, na grade própria e no BR-DWGD, com a contagem publicada [proposta] (§8, (p), VZ-1, l.422 em 1c8a4152). Custos declarados no §8 (p): muitos estação × mês podem sair (não contado); o satélite pode ficar fora; a rede guardada perde meses da precipitação em 1981–2026 se o satélite entrar; baixar as listas na fila não foi conferido (⚠ do (p)); regra nova. O conflito com o D41 l.126 ("Lista de estações publicada: não") segue apontado, sem correção, e pede "pode" próprio.

### Item 4. ADW da referência: fórmula, geometria, vizinhança, decaimento, ponto da grade
- **AW-1** (rascunho, §7, linha 271; origem (r)): "AW-1: trago o PDF" (toque do responsável de 16/12/2026 04h09 de Brasília, 07:09:20 UTC) e "Pode registrar" (toque de 04h14, 07:14:38 UTC, no cartão "Posso registrar a AW-1 e a conferência do ADW nos PDFs de Xavier et al.?", com o texto pronto: "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem, com conferência no GitHub: (1) escolher a AW-1 em (P14) no RASCUNHO_LIMITES_S3_D39.md; (2) gravar no mesmo rascunho a conferência do ADW nos PDFs de Xavier et al. 2016 e 2022 que mandei (eq. 6 a 9 e expoentes m por variável), revisada pelo decisor-sab, com as opções dos pontos que os artigos não fixam; linhas no topo do registro e no diário. Nada grava no protocolo, roda ou vai ao Earth Engine."), com a recomendação do decisor-sab de 16/12/2026: conferir no artigo de Xavier et al. a fórmula, os expoentes e o decaimento exato do ADW, com o PDF trazido pelo responsável (Xavier et al. 2016 e 2022, mandados em 16/12/2026 04h12); até a conferência ser gravada, a parte do ADW do teste sintético espera [proposta] (§8, (r), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (P14) não valem. *Fato posterior, fora da citação: a conferência já está gravada no rascunho, l.471 (eq. 6 a 9, item 4 desta emenda).*
- **GE-1** (rascunho, §7, linha 272; origem (r1)): - Escolha do responsável (16/12/2026, ~04h28 de Brasília (07:28 UTC)): GE-1 em (Q11), sub-item (r1) do §8 (geometria do IDW e do ADW: distância e ângulo), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: distância haversine, raio 6.371,0 km, a do projeto, no IDW e no ADW; θ = diferença entre os azimutes iniciais, na esfera, do ponto para cada estação [proposta] (§8, (r1), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q11) não valem.
- **CH-1, MN-1, EV-1 e ZD-1** (rascunho, §7, linha 273; origem (r2)): - Escolha do responsável (16/12/2026, ~04h28 de Brasília (07:28 UTC)): CH-1, MN-1, EV-1 e ZD-1 em (Q12), sub-item (r2) do §8 (vizinhança: casco convexo, menos de 5 vizinhas, empate na quinta e distância zero), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: as 5 mais próximas com dado no dia em todo ponto, sem exceção para o casco convexo e sem distância máxima, como o suplemento de 2022, p.18; com 1 a 4, a mesma fórmula com n_j igual ao número delas (com 1, o valor dela; com nenhuma, falta); empate na quinta pela ordem do código da OC-1; estação a distância zero dá o valor dela (média, se mais de uma) [proposta] (§8, (r2), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q12) não valem.
- **MP-1 e DN-1** (rascunho, §7, linha 274; origem (r3)): - Escolha do responsável (16/12/2026, ~04h28 de Brasília (07:28 UTC)): MP-1 e DN-1 em (Q13), sub-item (r3) do §8 (média ponderada e denominador da eq. 8), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: valor = Σ W_k z_k ÷ Σ W_k; o "l ≠ k" da eq. 8 vale no numerador e no denominador [proposta] (§8, (r3), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q13) não valem.
- **CD-1 e ME-1** (rascunho, §7, linha 275; origem (r4)): - Escolha do responsável (16/12/2026, ~04h28 de Brasília (07:28 UTC)): CD-1 e ME-1 em (Q14), sub-item (r4) do §8 (decaimento e expoente m do ADW), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: decaimento de 200 km exatos na precipitação e de 800 km exatos nas outras variáveis do ADW; os m de 2016 (p.2649) sem mudar [proposta] (§8, (r4), do RASCUNHO_LIMITES_S3_D39.md). O (Q14) tem uma opção em cada parte; o que está em "Fora das opções" só o responsável reabre.
- **IDW na temperatura mínima do ar (l.87)** (rascunho, §3, nota de 16/12/2026, ~08h24 (11:24:15 UTC), na l.87): na referência da IN-2 (l.95), a temperatura mínima do ar vai pelo IDW com altitude, como a temperatura máxima do ar. Base: Xavier et al. 2022, seção 3.3.3 (p.8) e Tabela 5 (p.9) (na temperatura mínima do ar, ADWElAdj com ranking médio 1,429 e RMSE 1,604 °C; IDWElAdj com 1,571 e 1,616 °C, +0,012 °C, +0,7%), "To avoid using different interpolation methods for Tmax and Tmin, we selected IDWElAdj", e seção 3.4.1 (p.10), "For Tmax and Tmin we used IDWElAdj". O relatório v_3.2.4 do autor (p.4, Tabela 3: ADW_alti 1,429 e 1,566 °C; IDW_alti 1,571 e 1,571 °C) repete o mesmo ranking e não traz frase de escolha; a página do BR-DWGD manda o método para o artigo de 2022 (cópia guardada de 19/10/2026). A frase "ADW com altitude na temperatura mínima do ar", no início da l.87 do rascunho, era a leitura do melhor ranking da tabela (nota de 16/12 no fim da l.29 de `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`, commit 0baab88). Consequências: o ADW com altitude entra como concorrente na temperatura mínima do ar e só substitui a referência pela régua da IN-2; a temperatura mínima do ar sai da lista das variáveis com decaimento de 800 km da CD-1 (l.512) na referência; o m = 4 da temperatura mínima do ar na ME-1 (l.514) fica escrito, sem uso na referência. Não conferido (fim da l.87): nenhuma frase do autor diz qual método a v_3.2.4 usa.
- **DT-1** (rascunho, §8, sub-item (ad)): o ADW com altitude na temperatura mínima do ar usa decaimento de 800 km e m = 4 (Xavier et al. 2016, p.2648-2649), com o ajuste pela altitude; DT-2 fica escrita, sem uso.
- **PQ-1** (rascunho, §7, linha 276; origem (r5)): - Escolha do responsável (16/12/2026, ~04h28 de Brasília (07:28 UTC)): PQ-1 em (Q15), sub-item (r5) do §8 (ponto da grade de 0,1°), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: em todas as variáveis, o ponto é o centro do pixel de 0,1° do SAB; nas temperaturas, a altitude do ponto é a do pixel [proposta] (§8, (r5), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q15) não valem.

- Conferência da fórmula (rascunho l.471, Xavier et al. 2016, eq. 6 a 9): r = e^(−x/CDD), com CDD ≈ 200 km na precipitação e 800 km nas demais; w_k = r^m, com m = 1 na precipitação e na velocidade do vento a 2 m, 6 na evapotranspiração de referência, na temperatura máxima do ar e na radiação solar, 4 na temperatura mínima do ar e na umidade relativa do ar; a_k = Σ_{l≠k} w_l (1 − cos θ_lk) / Σ_{l≠k} w_l (n = 5); W_k = w_k (1 + a_k). IDW: W_k = 1/d^p, com p = 2. Na referência da IN-2, a temperatura mínima do ar vai pelo IDW com altitude (l.87), sai da lista dos 800 km da CD-1 (l.512) e o m = 4 da ME-1 (l.514) fica escrito, sem uso na referência; o concorrente ADW com altitude usa m = 4 e 800 km (DT-1; `teste_limites_d39.py` l.197-198). Esta conferência só repete o que o rascunho conferiu; não escolhe nada.

### Item 5. Rede guardada (a verdade independente da validação)
- **RG-1** (rascunho, §7, linha 234; origem RG-a): a rede guardada são 10% das estações da camada A de cada região (§4, (RG-a), l.139); ⚠ o arredondamento por região não está fixado, e a base da contagem (estação ou sítio; com ou sem SONDA, LABREN e BSRN) segue as opções do §6, sem escolha; ⚠ nenhuma fração está no protocolo nem em literatura conferida no repositório (l.142).
- **RG-4** (rascunho, §7, linha 235; origem RG-b): semente própria da rede guardada, diferente da semente do bootstrap do D39 (`RASCUNHO_EMENDA3_D39.md` l.230 e l.240), fixada no "pode" que gravar a emenda dos limites; dentro de cada região, a ordem segue o SHA-256 de (código da estação + semente), como a divisão do D38 (l.441); o sorteio é feito na lista congelada antes do primeiro disparo (D39 l.263-265), antes do QC com vizinhas e de qualquer interpolação; a lista sorteada é gravada com o SHA-256 do arquivo antes de qualquer comparação (D39 l.268) (§4, (RG-b), l.145); a RG-5 não vale; ⚠ se a RG-6 (sítio) ou a RG-9 (estratos por tipo) do §6 for escolhida, a ordem passa a ser por sítio ou por estrato, a fixar com elas.
- **RG-6** (rascunho, §7, linha 237; origem RG-c): sorteio por sítio: sítio = a estação da camada A com todas as da camada A a ≤ 1 km dela, ligadas em cadeia [proposta]; o sítio inteiro é sorteado junto, e a fração da RG-1 (l.234) conta sítios (§6, (RG-c), l.185); nenhuma gêmea a ≤ 1 km de estação guardada fica na grade (D39 l.80 e l.121). Custos declarados: regra nova; sítio com várias estações tira mais estações da grade; a cadeia pode juntar estações a mais de 1 km entre si (⚠ quantos sítios assim existem segue não conferido, l.185). Com a RG-4 (l.235), a ordem por SHA-256 passa a ser por sítio, como a linha da RG-4 aponta; a chave do sítio nessa ordem fica a fixar antes da emenda. A RG-7 e a RG-8 não valem.
- **RG-9** (rascunho, §7, linha 238; origem RG-d): estratos região × tipo (só precipitação; com alguma variável do ar), com a fração da RG-1 em cada estrato; o arredondamento é fixado na emenda [proposta] (§6, (RG-d), l.192). Com a RG-6 (rascunho l.237), a unidade em cada estrato é o sítio, e o tipo do sítio com estações dos dois tipos fica a fixar com o arredondamento. Segue o ⚠ da l.194: estação do ar sem todas as variáveis conta como "com alguma variável do ar". Custo declarado: no Norte e no Centro-Oeste, onde faltam estações (D39 l.156-158), sai da grade uma parte das poucas estações do ar. A RG-10 não vale.
- **RG-11** (rascunho, §7, linha 239; origem RG-e): a estação guardada não serve de vizinha de nenhuma estação da grade: nem no QC, nem na homogeneidade, nem como par na calibração de Angström (§1), nem na conferência da conversão do vento (§2) [proposta]; o QC da própria estação guardada usa as vizinhas da grade (§6, (RG-e), l.199). Custo declarado: menos vizinhas e menos pares, sobretudo onde faltam estações (D39 l.156-158). Segue o ⚠ da l.202: se a estação guardada é homogeneizada antes de validar não está fixado. A RG-12 e a RG-13 não valem.
- **AR-3** (rascunho, §7, linha 244; origem (c)): em cada estrato região × tipo com n sítios (base da contagem do §8, (c), l.262 em 012e005a: sítios da RG-6 da camada A da lista congelada, sem SONDA, LABREN e BSRN, por estrato da RG-9), o número de sítios guardados é g = max(1, ⌊0,10 × n + 0,5⌋) se n ≥ 2 e g = 0 se n = 1 (ao mais próximo, com a metade para cima, e no mínimo 1 quando n ≥ 2) [proposta] (§8, (c), AR-3, l.265 em 012e005a). Fecha o ⚠ do arredondamento por região da escolha RG-1 (l.234). Custos declarados: regra com dois casos; estrato de 1 sítio fica sem rede guardada; com n de 2 a 4 guarda de 25% a 50%. ⚠ Quantos sítios há em cada estrato não está conferido (a lista congelada ainda não existe); a regra fica fixada antes de contar (regra 5). ⚠ A região do sítio que cruze a divisa de duas regiões segue a fixar na emenda (§8, (c), l.262 em 012e005a). A AR-1 e a AR-2 não valem.
- **OS-2** (rascunho, §7, linha 246; origem (e)): na ordem da RG-4, que com a RG-6 e a RG-9 é por sítio dentro de cada estrato, a chave de cada sítio é o SHA-256 de (todos os códigos de estação do sítio, em ordem crescente, unidos por "+", mais a semente) [proposta] (§8, (e), OS-2, rascunho l.318). Fecha a primeira parte do "Apontado, sem opções" do §8 (l.277 em 012e005a). Custos declarados: regra nova; a chave muda se o sítio ganhar ou perder estação antes do congelamento da lista (por isso conta só a lista congelada, D39 l.263-265). A validação cruzada aninhada da IN-7 e a regra da IN-2 entre candidatos de um parâmetro seguem apontadas, sem opções. A OS-1 e a OS-3 não valem.
- **TX-1** (rascunho, §7, linha 265; origem (q)): - Escolha do responsável (16/12/2026, ~00h47 de Brasília (03:47 UTC)): TX-1 em (P13), sub-item (q) do §8 (texto do SHA-256 e sítios guardados da RG-4 e da OS-2), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: texto = códigos do sítio na ordem da OC-1, unidos por "+", mais "+" e a semente em decimal, em UTF-8, sem espaço nem quebra; SHA-256 em hexadecimal minúsculo; em cada estrato, ordem crescente desse texto e guardados os g primeiros da AR-3; colisão desfeita pelo texto da chave [proposta] (§8, (q), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (P13) não valem.
- **HG-1** (rascunho, §7, linha 253; origem (i)): a estação da rede guardada não é homogeneizada antes de validar: passa só pelo QC (D39 l.71) e entra na validação com a série inteira, como medida [proposta] (§8, (i), HG-1, l.337 em f413835a). Fecha o ⚠ da l.202, que seguia aberto na escolha RG-11 (l.239). Custo declarado: uma quebra real da estação guardada (troca de instrumento ou de local) entra como erro da grade própria e do BR-DWGD, comparados nos mesmos pontos e dias (D39 l.122), e o erro da rede guardada sai pessimista ali. A HG-2 e a HG-3 não valem.
- **SD-1** (rascunho, §7, linha 254; origem (j)): o sítio que cruza a divisa de duas regiões fica na região em que tem mais estações; no empate, na região da primeira estação na ordem crescente dos códigos, a mesma ordem da OS-2 (l.246) [proposta] (§8, (j), SD-1, l.346 em f413835a). Fecha o ⚠ da l.273 e o "a fixar na emenda" da escolha AR-3 (l.244). Custo declarado: regra nova, com desempate; a ordem dos códigos não tem sentido físico. Seguem os ⚠ do (j): se existe sítio assim não está conferido (a lista congelada ainda não existe, D39 l.263-265), e como a região de cada estação é atribuída no D39 não está fixado nem conferido. A SD-2 e a SD-3 não valem.
- **RE-1** (rascunho, §7, linha 261; origem (y)): - Escolha do responsável (16/12/2026, ~00h47 de Brasília (03:47 UTC)): RE-1 em (Q9), sub-item (y) do §8 (região de cada estação na SD-1), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: pela UF do cadastro com o mapa UF_REG (d35_emenda6_local.py l.32); sem UF, a região da estação com UF mais próxima pela haversine [proposta] (§8, (y), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q9) não valem.
- **RE-1, completação** (rascunho, §7, linha 262): a RE-1 acima fica completa assim, sem mudar a escolha. O mapa UF_REG (`d35_emenda6_local.py` l.32) só tem os 27 nomes por extenso, e os cadastros do INMET (convencionais e automáticas) trazem a sigla; por isso, antes do mapa, a UF passa pela normalização de texto da l.155 do mesmo arquivo (sem acento, maiúscula, sem espaço nas pontas) e a sigla vira o nome por esta tabela das 27 siglas, a da API de localidades do IBGE (`servicodados.ibge.gov.br/api/v1/localidades/estados`): Norte: AC, AM, AP, PA, RO, RR, TO; Nordeste: AL, BA, CE, MA, PB, PE, PI, RN, SE; Centro-Oeste: DF, GO, MS, MT; Sudeste: ES, MG, RJ, SP; Sul: PR, RS, SC. Conferência nos cadastros do repositório (`pesquisa/resultados_decisiva/d6c/estacoes.csv`, `pesquisa/dados/d24/estacoes.csv`, `pesquisa/dados/d17/inventario.csv`), contra a coluna `regiao` de cada um: só com o mapa, ficavam sem região 626 de 626 convencionais e 687 de 687 automáticas (a ANA, 20.847, já funcionava); com a tabela e a normalização, 0 sem região e 0 diferenças em 22.160 estações (626 + 687 + 20.847).
- **TS-1** (rascunho, §7, linha 263; origem (w)): - Escolha do responsável (16/12/2026, ~00h47 de Brasília (03:47 UTC)): TS-1 em (Q7), sub-item (w) do §8 (sítio com os dois tipos na RG-9), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: "com alguma variável do ar" = atende o tamanho mínimo da DA4-1 em pelo menos uma variável do ar, contado na lista congelada, sem QC; senão, "só precipitação" [proposta] (§8, (w), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q7) não valem.
- **EG-1** (rascunho, §7, linha 264; origem (x)): - Escolha do responsável (16/12/2026, ~00h47 de Brasília (03:47 UTC)): EG-1 em (Q8), sub-item (x) do §8 (estrato sem sítio na AR-3), pelo "pode" permanente do responsável de 16/12/2026 ~00h11 de Brasília (03:11 UTC), no topo do registro/SAB_V2_DECISOES.md ("de agora até eu revogar, [...] em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar"), com a recomendação do decisor-sab de 16/12/2026: n = 0 dá g = 0; a lista sorteada registra os 10 estratos com n e g; a célula sem sítio guardado leva o aviso "sem rede guardada" e não entra na decisão daquela célula [proposta] (§8, (x), do RASCUNHO_LIMITES_S3_D39.md). As outras opções de (Q8) não valem.
- **GQ-1** (rascunho, §8, sub-item (ag)): a chave `guardada` entra no `cadastro` da IT-1 (D39, item 12 da Emenda 3), preenchida pela `rede_guardada()` antes de `qc()`; GQ-2 fica escrita, sem uso. O caso novo no teste do controle de qualidade (GQ1-a a GQ1-e no `teste_qc_d39.py`) já existe no teste (commit 35fe0b5), e o SHA-256 dele está no item 12 desta emenda. Apontado, sem escolha: o passo "preenchida pela `rede_guardada()` antes de `qc()`" não é conferido por nenhum teste (`teste_qc_d39.py` l.68 o declara fora; `teste_limites_d39.py` só confere a saída da `rede_guardada()`).

### Item 6. SONDA, LABREN e BSRN: desvio declarado da D39 l.76 (RG-14)
- **RG-14** (rascunho, §7, linha 240; origem RG-f): SONDA, LABREN e BSRN ficam fora do sorteio e fora da grade, só como verdade independente da radiação solar (D38 l.397-399; D39 l.292-294); a fração da RG-1 conta os outros sítios da camada A (com a RG-6, rascunho l.237) (§6, (RG-f), l.212). Custo declarado: desvio da D39 l.76 (a camada A inclui SONDA e BSRN, que "entra se passar no §2b.2"), que antecipa na fase 1 a proposta da emenda 5, item 10, do D38 (D38 l.495-497); a emenda dos limites escreve o desvio, com "pode" próprio; a grade perde as poucas estações com piranômetro de referência. Seguem os ⚠ das l.209 (o LABREN não aparece na tabela das camadas, D39 l.74-78) e l.214 (os aeroportos, camada B, ficam fora deste item). A RG-15 não vale.

- **Desvio declarado:** a D39 l.76 (camada A inclui SONDA e BSRN, que "entra se passar no §2b.2") deixa de valer neste ponto: SONDA, LABREN e BSRN ficam fora do sorteio e fora da grade, só como verdade independente da radiação solar. A camada B (aeroportos) segue como está. Não há escolha nova; é a RG-14 já escolhida.

### Item 7. Sementes (SE-1)
- **SE-1** (rascunho, §7, linha 245; origem (d)): o responsável escreve cada uma das duas sementes (a da rede guardada, RG-4, l.235, e a do bootstrap do D39, B3 e PP1, `RASCUNHO_EMENDA3_D39.md` l.240-241) no texto do próprio "pode" que grava a emenda dela, como inteiro de 8 dígitos no formato AAAAMMDD, diferente da outra e das quatro já usadas no projeto (20261204, 20261206, 20261211 e 20261212); o decisor-sab confere isso antes de oferecer o texto (§8, (d), SE-1, l.271 em 012e005a). Nenhum número de semente fica escrito no rascunho. Se as duas emendas forem gravadas no mesmo "pode", os dois números vão no mesmo texto (§8, (d), l.274 em 012e005a). A SE-2 e a SE-3 não valem. [Nota de 15/12/2026, "pode" do responsável de ~17h41 de Brasília, item (3): "as quatro já usadas" está incompleto; a escolha SE-1 não muda e o texto acima fica como estava. Sementes no formato AAAAMMDD já usadas ou fixadas no projeto (validacoes-2, conferidas na fonte pelo decisor-sab em 15/12): 20261020 (`entrega/base_07/validacoes/K1_K7_reconstrucao.py` l.274); 20261125 (`pesquisa/metricas_completas.py` l.93); 20261130 (D12 l.38, D21 l.41, D40 l.132; `pesquisa/escoamento/d12_treino.py` l.25); 20261201 (D35 l.10 e l.142; `pesquisa/sab_v2/d35_sab_v2.py` l.28); 20261204 (D35 l.209, D37 l.33; `pesquisa/sab_v2/m2_pixels.py` l.32); 20261205 (D35 l.310; `pesquisa/sab_v2/d35_tratamentos.py` l.705, 20261204 + 1); 20261206 (D37 l.34 e l.202; `pesquisa/sab_v2/d37_aprovacao.py` l.29); 20261208 (D35 l.436; `pesquisa/cascata/v19.py` l.37); 20261209 (`pesquisa/sab_v2/d39_evaonline.py` l.100); 20261211 (D38 l.294, D40 l.228; `pesquisa/sab_v2/d38_fase2_comum.py` l.30); 20261212 (D38 l.441; D40 l.131, proposta); 20261215 (`pesquisa/sab_v2/teste_decodificacao_v2.py` l.51, teste sintético). As de outro formato já usadas ficam de fora também (o formato AAAAMMDD da SE-1 já as exclui): 0, 1, 2, 3, 4, 5, 7, 9, 11, 14, 17, 21, 22, 23, 24, 25, 26 (25 + 1), 34, 36, 42, 1961 e 2026 (ex.: D9 l.32; `pesquisa/hindcast.py` l.356; `rotinas/gravacao/gravar_v18.py` l.203), e as que os testes sintéticos tiram de variáveis (ano, ano × 100 + mês). O decisor-sab confere cada semente nova contra toda esta lista antes de oferecer o texto. O repositório sab-motor não pôde ser lido (HTTP 403) e fica fora desta lista.]

- **Semente da rede guardada desta emenda (RG-4, SE-1): 20261219.** É inteiro de 8 dígitos no formato AAAAMMDD, diferente da semente do bootstrap (20261217, D39 l.380, B3 e PP1) e das doze da nota da SE-1 (rascunho l.245: 20261020, 20261125, 20261130, 20261201, 20261204, 20261205, 20261206, 20261208, 20261209, 20261211, 20261212, 20261215). Veio escrita por extenso pelo responsável no texto do "pode" de 19/12/2026 que manda gravar esta emenda (na conversa; palavras dele: "com a semente da rede guardada 20261219 (escrita por mim, por extenso, neste pedido)"). A semente do bootstrap da VS-1 é a 20261217, já gravada na Emenda 3.

### Item 8. Ordem: desvio declarado da D39 l.229-232 (OR-2)
- **OR-2** (rascunho, §7, linha 259; origem (o)): o teste sintético dos limites vem antes de gravar a emenda dos limites, como a condição da emenda 3 e o `FALTA_PARA_RODAR_2026-12-13.md` (l.8-10): o teste usa o texto deste rascunho com as escolhas do §7 [proposta]; grava-se depois, com "pode" próprio, e a emenda declara o desvio da ordem do D39 l.229-232, como a D39 l.281-282 já fez com a emenda 2, item 5 (§8, (o), OR-2, l.403 em f413835a). Fecha o conflito de ordem apontado no (o): o §5 deste rascunho (l.160-161) e o D39 l.227-233 punham a gravação antes do teste. Custos declarados: desvio declarado da ordem gravada; se o texto mudar depois do teste, o teste roda de novo; a nota datada no §5, passos 2 e 3 (l.160-161), que a opção prevê, não é escrita neste commit e fica para item posterior, com "pode" próprio. A OR-1 e a OR-3 não valem. *Fato posterior, fora da cláusula: "não é escrita neste commit" era do commit do rascunho; a nota está no rascunho l.161.*

- **Desvio declarado:** a D39 l.229-232 põe a gravação das emendas com limites antes do teste sintético (passo 2 antes do passo 3). Esta emenda é gravada depois de os três testes sintéticos estarem escritos e rodados contra funções vazias (item 12), e antes do código; o código só se escreve e se roda com "pode" próprio, na ordem do item 12 da Emenda 3. A nota datada da OR-2 está no rascunho l.161 (15/12/2026, ~23h59; 16/12 02:59 UTC). Não há escolha nova; é a OR-2.

### Item 9. Implementação dos limites (IF-1)
- **IF-1** (rascunho, §8, sub-item (ac) (Q16)): módulo único `pesquisa/sab_v2/limites_d39.py`, com o mesmo `cadastro` e o mesmo `regras` da IT-1, as seis funções (`rede_guardada`, `dobras`, `angstrom`, `vento`, `interpolar`, `decidir`) e o teste `pesquisa/sab_v2/teste_limites_d39.py` com a saída esperada escrita à mão, rodado antes contra as funções vazias; IF-2, IF-3 e IF-4 ficam escritas, sem uso. Todo número e toda semente do código vêm do `regras`, nada embutido (IT-1).

### Item 10. Altitude do pixel de 0,1° (RP-1)
- **RP-1** (rascunho, §8, sub-item (aa)): a altitude do pixel de 0,1° é a média da banda `mea` do `USGS/GMTED2010_FULL` (7,5″) na célula; RP-2, RP-3 e RP-4 ficam escritas, sem uso.

### Item 11. Modelo de relevo da altitude da estação (AE-1)
- **AE-1** (rascunho, §8, sub-item (ab)): o modelo de relevo é o SRTM 30 m (`USGS/SRTMGL1_003`). A altitude da estação é conferida com ele no ponto da coordenada do cadastro, e mais de 100 m de diferença vai para verificação (D39 l.58); AE-2 e AE-3 ficam escritas, sem uso. Este é o "modelo de relevo da AE-1, fixado na emenda dos limites (item 11 dela, gravada logo depois desta)" (D39 l.529) a que o item 10 da Emenda 3 remete (AV-1/AZ-1 da altitude, ilhas e tamanho mínimo).

### Item 12. Testes: SHA-256 por extenso
Remissão ao item 12 da Emenda 3 (IT-1), sem mudar as linhas dela. Os SHA-256 atuais dos três testes sintéticos, escritos à mão antes do código, rodados contra funções vazias (NotImplementedError) e conferidos antes desta gravação, são:
- `pesquisa/sab_v2/teste_qc_d39.py` (52 casos, inclui GQ1-a a GQ1-e): `f3519d1333256fa4a472f2ac99971a83b9ac0f80d54527554f7333f1402d917a`.
- `pesquisa/sab_v2/teste_limites_d39.py` (31 casos): `3349bc1833439b60ee35cab649905cd44a22d091e28e7905c1637205e4550cbe`.
- `pesquisa/sab_v2/teste_duplicatas_d39.py` (16 casos): `ca6b32839b75e79264deff943f42567b80cf0782f0e3ecc33ec0d5316341a03a`.
O SHA-256 do teste do QC (`4deb6be3…`) citado no item 12 da Emenda 3 é o de antes dos casos GQ1; vale o de cima. Rodadas contra funções vazias registradas nos commits 9f79bd7 (limites, 31 casos) e 35fe0b5 (QC, 52 casos). Os 52 casos do `teste_qc_d39.py` não são os 52 da D39 l.555 (`teste_qc_d39.py` l.85). O arquivo `pesquisa/sab_v2/limites_d39.py` (seis funções vazias) tem SHA-256 `7a283c9ae88bbdbbfd8e44bef3b425cba1e009533f05e2f24ca799507b8da18e`. Se um teste mudar, o SHA muda por nota datada, com "pode" próprio, antes de rodar o código.

### Item 13. Pontos apontados e o código que fecha cada um
Pontos que as cláusulas copiadas chamam "a fixar" ou "apontado" e o código que já os fecha no rascunho (linha): família do Holm HF-1 (242); lista de candidatos e variograma LC-1 (243) e VG-1 (267); ordem do sorteio por sítio e chave do sítio OS-2 (246) e TX-1 (265); validação cruzada aninhada VA-1 (248); escolha entre candidatos RC-1 (249) e RB-1 (269); dobras DB-3 (251), BB-1 (266) e GD-1 (258); homogeneização da estação guardada HG-1 (253); arredondamento por região AR-3 (244); região de cada estação SD-1 (254) e RE-1 (261-262); satélite PS-1 (255) e VZ-1 (260); sítio de dois tipos TS-1 (263); estrato sem sítio EG-1 (264); normal das estações NA-1 e FA-1 (256) e NG-1 e MD-1 (268); regressão do Angström RA-1 (270).
Apontados, sem escolha (nenhum código os fecha; nada novo é escolhido aqui):
- Contagens não conferidas: pares convencional × automática a ≤ 1 km por região (AN-4, l.224); quantas estações ficam sem 24 anos válidos (NA-1, l.256).
- Künsch (1989) e Lahiri (2003) (IH-1, l.257) não conferidos no artigo; nenhuma opção de LC-1 (l.243), DB-3, GD-1, NG-1/MD-1 e RG-1 está em literatura conferida no repositório (cada linha diz).
- Contagens e ⚠ que as cláusulas copiadas deixam abertos, sem escolha (cada linha diz): DB-3 (blocos, l.251), GD-1 (l.258) e RG-6 (sítios, l.237), AR-3 (l.244), SD-1 (l.254), VZ-1 (l.260); PS-1 (30/09, l.255), RG-14 (l.209 e l.214) e VC-4 (l.69).
- Janela do dia da insolação das convencionais (AN-6, l.225) e quais redes medem a velocidade do vento a 2 m ou em duas alturas (VC-1, l.228): não conferidos.
- VZ-1 × D41 l.126: o D41 já foi corrigido por nota de 16/12/2026 (~00h07, 03:07 UTC); fica apontado só se o CHIRPS passa a decidir pela regra 3 do D41, o que pede "pode" próprio.
- DA4-1 (tamanho mínimo provisório por variável, D39 l.417-420 e l.534-536): a TS-1 o usa na lista congelada, sem QC (l.263), e o item 10 da Emenda 3 o usa depois do QC; são dois usos, sem conflito.
- `MAPA.md` citado nos testes não existe no repositório; não é fonte de nenhuma regra desta emenda.

### Item 14. Gravação
Gravada em 19/12/2026 no fim do protocolo, depois da Emenda 3, com a semente da rede guardada **20261219** (RG-4, SE-1) e as palavras do responsável: "pode" (resposta do responsável, em 19/12/2026, ao texto pronto que oferece gravar a v4; a semente 20261219 está nas palavras dele do bloco de 19/12: "com a semente da rede guardada 20261219 (escrita por mim, por extenso, neste pedido)"). Hora do "pode": hora não consta na conversa. SHA-256 do texto desta emenda: calculado sobre o arquivo de texto que vai da linha do título `## Emenda dos limites do §3` até a última linha do item 13, com uma quebra de linha no fim, sem o `### Item 14` e sem o que vem depois: a5946a72f5ed6ad2cb5ea08c7725999c262dbf3bb3c1e1c05b3dd0bed22c2cd8.

## Nota datada de 20/12/2026: SHA-256 novo do teste das duplicatas (l.675)
Nota pela regra da l.675 ("Se um teste mudar, o SHA muda por nota datada, com "pode" próprio, antes de rodar o código"), acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.
- (a) O teste `pesquisa/sab_v2/teste_duplicatas_d39.py`, citado na l.674 (16 casos, `ca6b32839b75e79264deff943f42567b80cf0782f0e3ecc33ec0d5316341a03a`) e no item 12 da Emenda 3 (l.560), passa a valer com o SHA-256 `890a238b7a101bfafeb41500099f8bc82cccef99d463039d9c9f9be304f0732a` (18 casos: os 16 de antes, mais VT-2 e VT-3), o do commit bdbf6b7 (conferido no GitHub em 20/12/2026).
- (b) Histórico: os casos VT-2 e VT-3 entraram no commit e96d632 (19/12/2026, SHA-256 do teste `7304af338f8a3029b4da18abf05f36ac1c4d5a8f1b307adb5d595ec257797282`); o VT-2 foi reforçado no commit bdbf6b7 (20/12/2026: `reprovada_por_este_par` vazia e contagens GHCNh × velocidade do vento a 2 m). Rodada de 20/12/2026 10:57:56 UTC contra a função vazia (`duplicatas_d39.py`, SHA-256 `0c234d57ab1c8948fb7918b0063a2babe5eccf9cc8fb8afc6df08d97718cd6e7`): 18 casos, 18 NotImplementedError.
- (c) Desvio declarado: a rodada de 19/12/2026 17:50 UTC (registrada no commit e96d632) rodou um `duplicatas_d39.py` sem commit (SHA-256 `72090054088bca78e7ad3636a07151de522eb22db8b253e6867325bb5bad270c`) contra o teste de 18 casos, antes desta nota. Esse código não está no repositório e não vale.
- (d) Não mudam as l.560, 672, 673 e 674, a faixa l.577-686 da Emenda dos limites nem o SHA-256 `a5946a72…2cd8` do item 14 dela. Os SHA-256 dos testes do QC (l.672) e dos limites (l.673) e das funções vazias `qc_d39.py` (l.559) e `limites_d39.py` (l.675) seguem como estão.
- (e) Palavras do responsável: "Gravar a nota" (20/12/2026 11:08:57 UTC, 08h08 de Brasília), em resposta à pergunta "Posso gravar a nota do SHA no fim do PROTOCOLO_D39?", feita logo depois do texto pronto recomendado, que está por extenso no topo do `registro/SAB_V2_DECISOES.md` (entrada de 20/12/2026, NOTA do SHA). Nada roda, nada vai à fila nem ao Earth Engine; o `duplicatas_d39.py` não muda.

## Emenda da radiação solar das automáticas (21/12/2026)
**Autorização do responsável** (21/12/2026, 20:54:36 UTC, 17h54 de Brasília), início e item (1): "Pode, no validacoes-2, cada item separado, com revisão do decisor-sab antes de cada um, sem fila e sem Earth Engine: (1) gravar no fim do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md a "Emenda da radiação solar das automáticas (21/12/2026)" com a regra do D6 inteira: o dia tem valor só com todas as horas de 10 a 21 UTC com valor, e as horas em branco fora disso contam como 0; commit só de texto, com o topo do registro/SAB_V2_DECISOES.md e o diário, conferido no GitHub; [...]"

Fecha, para a radiação solar das estações automáticas do INMET, a MH-1 da Emenda 3 (l.397-399), antes de qualquer comparação com a grade. Só o formato dos arquivos é conhecido (D6, Emenda 1, `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md` l.76-81). Regra 5: nenhum resultado que esta emenda afeta foi visto (a fase 1 do D39 não rodou; a leitura só rodou com dados sintéticos).

1. O INMET deixa em branco a radiação horária quando não há sol (D6, Emenda 1). Na radiação solar das automáticas, o dia tem valor só com todas as horas de 10 a 21 UTC com valor; as horas em branco fora de 10–21 UTC contam como 0, como no D6 (`pesquisa/decisiva_d6.py` l.100-101). A leitura emite um aviso com o número de horas assim contadas.
2. O valor do dia continua sendo a soma (MH-1), com as unidades da leitura.
3. Não muda: a MH-1 nas outras variáveis e nas outras redes horárias; a janela de 0–24 UTC das variáveis do ar e da radiação; o resto da Emenda 3, a Emenda dos limites e a nota de 20/12.
4. ⚠ Declarado, sem número novo: o intervalo de 10 a 21 UTC veio da estação A001 (D6, Emenda 1, l.78-79); no oeste do país, um branco às 22 UTC pode ser falta de verdade.

## Notas datadas de 21/12/2026 sobre a DS-1 (l.392-396)
Notas acrescentadas no fim do protocolo, sem apagar nem mudar nenhuma linha acima, a não ser a nota curta na l.396. Regra 5: nenhuma correlação de deslocamento foi calculada com os dados reais da lista congelada (a fase 1 do D39 não rodou).

1. **Só na precipitação** (decisão do responsável de 21/12/2026, 20:54:36 UTC, 17h54 de Brasília, item (3): "Pode, no validacoes-2, cada item separado, com revisão do decisor-sab antes de cada um, sem fila e sem Earth Engine: [...] (3) só texto, commit próprio: na DS-1, a correlação do deslocamento usa só a precipitação diária, e o deslocamento só se aplica a ela; [...]"): a correlação do deslocamento por estação (DS-1, escolha 2) usa só a precipitação diária, e o deslocamento só se aplica a ela; as variáveis do ar seguem a escolha 1 (0 a 24 UTC; l.386-388), sem deslocamento. Fecha o ponto da DS-1 e da escolha 2 (E3 l.44) que não dizia em que variável se mede o r.

2. **Tabela rede × deslocamento** (decisão do responsável de 21/12/2026, 20:54:36 UTC, item (4): "Pode, no validacoes-2, cada item separado, com revisão do decisor-sab antes de cada um, sem fila e sem Earth Engine: [...] (4) só texto, commit próprio: tabela rede × deslocamento na DS-1, com a fonte de cada linha; rede sem documento fica com deslocamento 0 e aviso; [...]"): o deslocamento da convenção documentada de cada rede (escolha 2, l.389), na precipitação (item 1). Rede sem documento fica com deslocamento 0 e aviso. O deslocamento é em dias, em relação à janela de 10 UTC de D−1 a 10 UTC de D (escolha 1, l.386).

| Rede (lista congelada) | Convenção | Deslocamento | Fonte |
|---|---|---|---|
| ANA convencional (Hidroweb) | leitura às 7h locais (10 UTC), lançada no dia da leitura | 0 | Cartilha do observador: pluviometria, ANA/SGB, 2024, p. 13 e 20, citada em `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` l.43; `pesquisa/PROTOCOLO_D20_JANELA_DO_DIA.md` l.22; ⚠ a Cartilha documenta os observadores da ANA; as estaduais e os 133 postos do CEMADEN hospedados na Hidroweb (`pesquisa/resultados_d39/FONTES.md` §5) entram com 0 e aviso |
| INMET convencional (BDMEP) | leitura às 12 UTC | 0, com as 2 h de diferença declaradas | escolha 1 (l.386-388) e E3 l.43; sem documento de metadado do INMET no repositório: aviso |
| INMET automática | dia montado das horas na janela do SAB | 0 | escolha 1 (l.386), MH-1 (l.397-399) e `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` l.21; ⚠ o rótulo da hora: o cabeçalho do CSV traz "HORA (UTC)" e "TEMPERATURA MÁXIMA NA HORA ANT. (AUT) (°C)", mas a coluna "PRECIPITAÇÃO TOTAL, HORÁRIO (mm)" não diz se a hora marca o fim ou o começo (lido em 21/12/2026 no `INMET_automaticas_2000.zip` da Release `bruto-inmet`); aviso |
| ANA telemétrica 2026 | dia civil do DataHora do serviço, com ≥ 22 horas com dado | 0 | `pesquisa/cascata/v19r.py` l.111-123; `registro/FONTES_E_DOWNLOADS.md` l.20; ⚠ o fuso do DataHora não está documentado no repositório, e a janela é de 0 a 24 h do relógio do serviço, não de 10 a 10 UTC: aviso |
| GHCN-Daily | dia como a rede de origem informa | 0 | sem documento no repositório: aviso |

As redes sem leitor nesta etapa (GHCNh, SONDA, BSRN, torres LBA, BR-DWGD, NASA POWER) e as que entram depois pela rodada nova não estão na tabela; entram com a mesma regra (sem documento: 0 e aviso).

3. **Fuso das telemétricas da ANA** (decisão do responsável de 21/12/2026, 21:06:30 UTC, 18h06 de Brasília, item (1): "Pode, no validacoes-2, cada item separado, com revisão do decisor-sab antes de cada um, sem fila e sem Earth Engine: (1) só texto, commit próprio: as telemétricas da ANA ficam com deslocamento 0 e aviso, e a DS-1 corrige cada estação pelas vizinhas; [...]"): a linha da ANA telemétrica 2026 da tabela do item 2 fica como está (deslocamento 0 e aviso: o fuso do DataHora do serviço não está documentado no repositório); cada estação é corrigida, se for o caso, pela própria DS-1 (vizinhas de outra rede, l.392-396). Os dados de 15 minutos não são baixados de novo, e a lista congelada (FONTES.md §5) não muda.

## Emenda da precipitação repetida, das camadas B e C, das tolerâncias do ar e do metadado (22/12/2026)
**Autorização do responsável** (22/12/2026, 10:13:33 UTC, 07h13 de Brasília): "Pode, o bloco inteiro", em resposta à pergunta da tarefa "Devo seguir com o bloco de decisões recomendado?", feita junto com o bloco pronto, que diz: "Decido, com as opções recomendadas [...]: (1-1) na precipitação repetida entre redes, fica a série da rede de origem (INMET ou ANA) e sai a cópia do GHCN-Daily; outro par sem regra segue parando a rodada; (2-1) "fonte", no teste das camadas B e C (D39 l.77-78), é a rede da lista congelada × camada, cada uma sozinha contra a grade só da camada A, com o |viés| como métrica principal e uma família de Holm por variável; a camada C continua precisando melhorar com significância; as telemétricas ficam para 2026; (3-1) a tolerância das variáveis do ar é metade do passo de cada fonte (com passos diferentes, metade do maior), com o passo contado antes, só em leitura, nos dados reais; (6-1) as trocas de metadado das automáticas são contadas antes, só em leitura, e eu escolho a tolerância antes de rodar a fase 1; [...] (20) Só texto: no fim do PROTOCOLO_D39, emenda datada com a (1-1), a (2-1), a (3-1) e a (6-1), e notas datadas com a (5-1), a (8-1) e as decisões de 20 e 21/12 que ainda não estiverem lá, sem mudar o que já está escrito, com registro e diário." O bloco inteiro está no `registro/SAB_V2_DECISOES.md` (entrada de 22/12/2026, item (19)).

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta emenda afeta foi visto (a fase 1 do D39 não rodou; as duplicatas só rodaram com dados sintéticos). Declarado: o controle de admissão parcial da precipitação de 11/12 (`pesquisa/resultados_d39/qc_2b2/`, com o `PAREAMENTOS.csv` da ANA e do INMET, sem o GHCN-Daily) já tinha sido visto (l.283-284).

1. **Precipitação repetida entre redes** (completa o item 3 da Emenda 3, l.438-442, e a l.59-60). No par duplicado da precipitação entre o GHCN-Daily e o INMET (convencional ou automática) ou a ANA (convencional ou telemétrica), fica a série do INMET ou da ANA, que é a rede de origem, e sai a do GHCN-Daily, com o código "duplicata" e o pareamento registrado. As regras já escritas não mudam: INMET × ANA com operadora INMET, ANA convencional × telemétrica, os 3 pares da escolha 3 e a DA5-1 nas variáveis do ar. Qualquer outro par sem regra segue "A_DECIDIR", e a rodada para (OD-2, l.435).
   - Custo declarado: perdem-se os dias que só a cópia do GHCN-Daily tem (não contado).
   - ⚠ A cópia lançada com um dia de diferença não é pega, porque a decisão usa a defasagem 0; olhar as colunas r_info de ±1 dia do pareamento.

2. **"Fonte" no teste das camadas B e C** (l.77-78). Fonte é a rede da lista congelada × a camada (tabela de camadas de 21/12, nota 2 abaixo). Na primeira gravação (1961–2025), as fontes testadas são três: GHCN-Daily (camada B), Hidroweb da camada B e Hidroweb da camada C. As telemétricas da ANA das camadas B e C só têm 2026 e ficam para a gravação de 2026.
   - Cada fonte é testada sozinha: a grade da camada A mais a fonte, contra a grade só da camada A, na validação cruzada e na rede guardada (l.77), pela regra do §4 (l.125-131), que é a do D38 §1.
   - A métrica principal é o |viés|.
   - Uma família de Holm por variável.
   - Camada B: entra se não piorar (melhora ou não inferior, com aviso). Camada C: só entra se melhorar com significância; do contrário, serve só de conferência.
   - Regra nova declarada: antes desta emenda, o protocolo não dizia o que é "fonte", nem a métrica principal, nem a família de Holm deste teste. **Leitura declarada, que não está nas palavras do responsável:** (i) entram na família todas as comparações deste teste para a variável; (ii) ela é separada da família da HF-1 (l.602) e da do §4; (iii) as outras métricas seguem com o veto do D38 §1.1 e as margens do §4, como na comparação com o BR-DWGD (diário nº 207); (iv) as três fontes da primeira gravação são as da opção (2-1) na `registro/PASSAGEM_2026-12-21_NOITE.md` §4, item 2.
   - ⚠ Apontado, sem escolha: se a fonte que passa entra no país inteiro ou só nas regiões e períodos em que passou; se as fontes aprovadas sozinhas são conferidas juntas no fim; o que vale quando a fonte fica dentro da margem com a estimativa do lado ruim (§4 l.129 × D38 §1.1, itens 2 e 6); e o que vale quando a validação cruzada e a rede guardada discordam.

3. **Tolerância das variáveis do ar nas duplicatas** (l.413). Vale metade do passo de cada fonte e, com passos diferentes, metade do maior dos dois, como na TR-1 (l.422). O passo é contado antes, só em leitura, nos dados reais da lista congelada; os números entram por nota datada, com "pode" próprio, antes da rodada das duplicatas. Até lá, 0,05 °C, 0,5 ponto percentual e 0,05 m/s seguem provisórios e não valem para a rodada.

4. **Trocas de metadado das automáticas do INMET** (l.392-393 e l.520). As trocas de latitude, longitude e altitude entre os arquivos da mesma automática são contadas antes, só em leitura, com o tamanho de cada uma. O responsável escolhe a tolerância depois da contagem e antes de rodar a fase 1, e ela entra por nota datada, com "pode" próprio. A contagem mostra só o metadado, e nenhum efeito na grade nem na validação. Sem a escolha, a fase 1 não roda.

5. **Não muda:** as linhas acima desta emenda, os testes e os SHA-256 fixados, a lista congelada (`pesquisa/resultados_d39/FONTES.md` §5), as margens, a semente e a regra do sorteio, e o código. Os números que ainda faltam (itens 3 e 4) e o código dos itens 1 e 2 vêm em passos próprios. Nada aqui é o "pode gravar" do V2.

## Notas datadas de 22/12/2026: decisões de 20 a 22/12 que valem para a fase 1
Autorizadas pelas mesmas palavras (22/12/2026, 10:13:33 UTC, 07h13 de Brasília; item (20) do bloco acima). Acrescentadas sem apagar nem mudar nenhuma linha acima. O texto inteiro, com as palavras do responsável, está no `registro/SAB_V2_DECISOES.md`; as decisões de 20 e 21/12 têm lá o número do diário indicado.

1. **Duas decisões de 22/12:**
   - **Séries curtas (5-1):** a série com o QC aprovado entra na validação com qualquer tamanho, como a l.71 já diz, em passo próprio; para a grade, segue o mínimo da l.70.
   - **Telemétricas da ANA na DS-1 (8-1):** a DS-1 pede pelo menos 365 dias em comum em pelo menos 2 anos civis (l.392-394), e a lista congelada só tem 334 dias de 2026. Por isso, o deslocamento delas fica 0, com aviso; a correção pela DS-1 (nota 3 de 21/12, última linha das notas sobre a DS-1) não acontece com estes dados.

2. **Decisões de 20 e 21/12 que ainda não estavam neste protocolo:**

| Decisão | O que vale | Completa | Diário |
|---|---|---|---|
| Lista congelada (20/12, 23:51:30 UTC) | as redes, os arquivos e os SHA-256 da rodada são os do `pesquisa/resultados_d39/FONTES.md` §5 (commit 29c1136); CEMADEN do pedido só pela rodada nova; os 133 postos do CEMADEN que já estão na Hidroweb ficam (21/12, 00:03:51 UTC) | l.263-265 | nº 197 |
| B14 (21/12, 04:59:43 UTC) | fase 1 aprovada como item da etapa 1 da rodada única | l.234 | nº 198 |
| Radiação solar do Norte × 0,941 (21/12, 15:22:28 UTC) | não entra na primeira gravação, nem na grade nem nos pontos em que fica o BR-DWGD | §4 e §5 | nº 201 |
| Pressão de vapor de saturação (21/12, 15:22:28 UTC) | FAO-56 (17,27 e 237,3) em tudo | l.29 | nº 202 |
| Concorrente sem nenhum dia em comum com a referência (21/12, 17:03:32 UTC) | entra na família de Holm com p = 1, diferença e IC vazios, veredito "referência" e aviso | l.598 e l.602 | nº 204 |
| Leitura (21/12, 20:37:43 UTC) | nomes das redes; cadastro da ANA convencional pelo `inventario.csv`; valor com q_flag ou m_flag do GHCN-Daily não entra; código OMM e ICAO vazios (o OMM do GHCN-Daily confirmado vazio em 22/12, (7-1)) | itens 1 e 2 da Emenda 3 | nº 205 |
| Normal da NA-1 (21/12, 20:37:43 e 20:54:36 UTC) | média; na precipitação, a de todos os dias chuvosos dos anos válidos juntos | l.612-613 | nº 206 e 212 |
| Grade nova × BR-DWGD (21/12, 20:37:43 UTC) | a métrica principal é o \|viés\|; o RMSE é secundário | l.125-131 | nº 207 |
| "Uma estação de fora" com mais de um candidato (21/12, 20:37:43 UTC) | vale o candidato escolhido pela validação de dentro na dobra de blocos que contém a estação | l.605-606 | nº 208 |
| Vizinhas da DS-1 (21/12, 22:27:00 UTC) | até 7, a até 75 km, sem as a até 1 km, só de outra rede | l.392-396 | nº 223 |
| Rótulo da hora das automáticas (21/12, 22:27:00 UTC) | marca o fim do intervalo; ⚠ sem documento do INMET no repositório | l.386 e l.397-399 | nº 223 |
| Cadastro do GHCN-Daily e malha da divisa (21/12, 22:27:00 UTC) | `ghcnd-stations.txt` da NOAA e `BR_Pais_2024` do IBGE (`FONTES.md` §7) | l.57 | nº 223 |
| Sorteio da rede guardada, antes de sortear (21/12, 22:59:19 UTC) | GHCN-Daily fora do sorteio, como camada B; as ilhas da l.533 saem antes; "rede\|código" só nos códigos repetidos entre redes; distância ao contorno inteiro do país, com a costa | l.80, l.57, l.533 e l.637 | nº 227 |
| Camadas do sorteio (21/12, 23:41:05 UTC) | tabela `pesquisa/resultados_d39/CAMADAS_D39_recomendada_2026-12-21.csv` (SHA-256 `9354cd721564ca17f46cda3cff64fcbbda11ba64e8a7f85280b8d8bb94856b50`); SUDENE e DNOCS na A; Defesa Civil na B; antes do sorteio sai a estação da A sem nenhum dia com valor em nenhuma variável, contado na leitura, sem QC; as 6 de teste fora do sorteio e da grade | l.73-80 e l.635 | nº 230 |

O período da primeira gravação (1961–2025) e a saída da fase 2 do D38, do M7reg e do B8 (21/12, 05:13:09 UTC) já têm nota datada na l.190 e na l.217 (diário nº 200 e 199, nessa ordem).

## Nota datada de 22/12/2026: trocas de metadado, tolerâncias do ar e regra das camadas B e C (completa a emenda de 22/12/2026)
**Autorização do responsável** (22/12/2026, 11:16:35 UTC, 08h16 de Brasília): "Pode, o bloco inteiro", em resposta à pergunta do canal sab "Pode seguir com o bloco inteiro?", sobre o bloco que ele colou às 11:16:14 UTC, que diz: "Decido, com as opções recomendadas: (6-2) a troca de metadado das automáticas só conta quando passa de 1 km ou de 10 m de altitude; as menores seguem anotadas no cadastro, sem dividir a série nem confirmar quebra; (3-2) as tolerâncias das duplicatas do ar ficam em 0,05 °C, 0,5 ponto percentual e 0,05 m/s, metade do passo contado no INMET até 2025, desde que a contagem de 2026 e do GHCN-Daily não mostre passo maior; se mostrar, vale metade dele; (15-1) a fonte das camadas B e C que passar no Brasil entra no país todo, menos nas regiões e nos períodos em que tiver veto; (15-2) as fontes aprovadas sozinhas são conferidas juntas no fim, pela mesma regra; se juntas não passarem, entra só a de melhor resultado; (15-3) a fonte com a estimativa do lado ruim não entra, mesmo dentro da margem (D38 §1.1, itens 2 e 6); (15-4) a fonte precisa passar na validação cruzada e na rede guardada; se as duas discordarem, não entra; [...]" O bloco inteiro está no `registro/SAB_V2_DECISOES.md` (entrada de 22/12/2026, item (26)).

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou). Já visto, declarado: a contagem dos passos e das trocas de metadado do INMET até 2025 (22/12/2026, 10:33 UTC, só leitura, sem as automáticas de 2026 e sem o GHCN-Daily), que é a contagem que os itens 3 e 4 da emenda de 22/12/2026 mandavam fazer antes.

1. **Trocas de metadado das automáticas do INMET** (fecha o item 4 da emenda de 22/12/2026; l.392-393 e l.520). A troca conta quando a estação muda mais de 1 km ou mais de 10 m de altitude. A troca menor segue anotada no cadastro, sem dividir a série na DS-1 e sem confirmar quebra na homogeneidade.
   - Contagem: 1.043 trocas em 563 de 648 estações; contam 297, em 268 estações.
   - **Leitura declarada, a da contagem que ele viu:** a distância é a haversine com raio de 6.371,0 km; "passa de" é maior, e não igual; cada arquivo é comparado com o anterior da mesma estação, e mudanças pequenas seguidas não se somam; a troca só da UF não conta; com latitude, longitude ou altitude faltando num dos lados, a troca conta (nenhum caso na contagem).

2. **Tolerâncias das variáveis do ar nas duplicatas** (fecha, com condição, o item 3 da emenda de 22/12/2026; l.413). 0,05 °C nas temperaturas máxima e mínima do ar, 0,5 ponto percentual na umidade relativa do ar e 0,05 m/s na velocidade do vento medida.
   - Passos contados: 0,1 °C nas convencionais e nas automáticas; 0,1 ponto percentual nas convencionais e 1 nas automáticas; 0,1 m/s nas duas. O número é metade do maior.
   - **Condição:** a contagem das automáticas de 2026 e do GHCN-Daily. Se ela mostrar passo maior, vale metade dele. Até ela sair, a etapa das duplicatas não roda com os dados reais.
   - A radiação solar segue a TR-1 (l.422).

3. **Regra das camadas B e C** (fecha os quatro pontos apontados no item 2 da emenda de 22/12/2026; l.77-78):
   - **Onde entra:** a fonte que passar no Brasil entra no país todo, menos nas regiões e nos períodos em que tiver veto.
   - **Juntas no fim:** as fontes aprovadas sozinhas são conferidas juntas, pela mesma regra. Se juntas não passarem, entra só a de melhor resultado.
   - **Estimativa do lado ruim:** a fonte não entra, mesmo dentro da margem (D38 §1.1, itens 2 e 6).
   - **Duas validações:** a fonte precisa passar na validação cruzada e na rede guardada. Se as duas discordarem, não entra.
   - ⚠ Apontado, sem escolha, a fechar antes da rodada: (i) quais são os períodos deste teste (este protocolo não os fixa); (ii) o que é "melhor resultado" quando as fontes juntas não passam; (iii) a família de Holm da leitura (i) do item 2 da emenda: com 2.000 sorteios, o menor p possível é 2 ÷ 2.001, cerca de 0,001, e numa família com mais de 50 comparações nenhuma fonte pode melhorar com significância nem levar veto.

4. **Não muda:** as linhas acima desta nota, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, a regra do sorteio e o código. O código dos itens 1 e 3 vem em passos próprios. A (R-2 b), dos arquivos na Release, e a (E-1), do bucket, estão no registro. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: períodos, "melhor resultado" e família de Holm do teste das camadas B e C (completa a nota anterior de 22/12/2026)
**Autorização do responsável** (22/12/2026, 14:17:25 UTC, 11h17 de Brasília): "Decido, para o teste das camadas B e C do D39: (i) o período que decide é um só, 1961–2025; outros recortes são só leitura; (ii) "melhor resultado", quando as fontes juntas não passam, é a maior queda do |viés| no Brasil na validação cruzada, entre as que já passaram sozinhas nas duas validações; (iii) a família de Holm segue uma por variável, com todas as comparações do teste, e este teste usa 10.000 sorteios no lugar de 2.000, com a mesma semente 20261217." e "(B) Só texto: gravar as três escolhas do teste B e C em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou, e o teste das camadas B e C não tem código). Fecha os três pontos apontados, sem escolha, no item 3 da nota anterior de 22/12/2026:

1. **Período que decide:** um só, 1961–2025. Outros recortes são só leitura.
2. **"Melhor resultado",** quando as fontes aprovadas sozinhas não passam juntas: a maior queda do |viés| no Brasil na validação cruzada, entre as que já passaram sozinhas nas duas validações.
3. **Família de Holm:** segue uma por variável, com todas as comparações do teste. **Este teste usa 10.000 sorteios** no lugar de 2.000, com a mesma semente 20261217. Os demais testes do protocolo seguem com os seus.

**Não muda:** as linhas acima desta nota, os testes e os SHA-256 fixados, a lista congelada, as margens, a regra do sorteio, o sorteio gravado e o código. O código do teste (item (30)) vem em passo próprio, com o teste sintético antes. Nada aqui é o "pode gravar" do V2.

⚠ Apontado, sem escolha, a fechar antes do código: (i) a família por variável só permite melhorar ou vetar se o número de comparações ficar em 250 ou menos (com 10.000 sorteios o menor p é 2 ÷ 10.001): só no |viés| são 66 na precipitação (3 fontes × 11 estratos × 2 validações); com as seis métricas que têm margem seriam 396, e nenhuma fonte poderia melhorar com significância nem levar veto; (ii) com um período só, o veto da (15-1) fica só por região.

## Nota datada de 22/12/2026: família de Holm do teste das camadas B e C (item (D), E2-A)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "Item (D), E2, opção E2-A. Decido, para o teste das camadas B e C do D39, mantendo a minha decisão (iii) de 22/12 (uma família de Holm por variável, com todas as comparações do teste, e 10.000 sorteios): as comparações deste teste são, para cada fonte e cada validação, o |viés| nos 11 estratos (Brasil, 5 regiões e 5 climas) e r, KGE, NSE, MAE e RMSE só no Brasil, onde têm veto pelo D38 §1.1. A família tem tamanho fixo: 128 na precipitação (três fontes e as juntas, nas duas validações) e 32 em cada temperatura (uma fonte, nas duas validações). Comparação não feita entra com p = 1. As fontes sozinhas são decididas com p = 1 no lugar das juntas, sem refazer depois. As outras métricas por região e clima saem só como leitura, com aviso." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Fecha o ⚠ (i) da nota de 22/12/2026 sobre períodos, "melhor resultado" e família: 128 e 32 cabem no limite de 250 comparações (menor p com 10.000 sorteios = 2 ÷ 10.001).
- ⚠ Custo declarado: fora do |viés|, uma piora numa região ou clima em r, KGE, NSE, MAE ou RMSE vira só aviso; o `d38.py` (l.222-225) veta estrato em qualquer métrica, e esta é leitura declarada do D38 §1.1, item 3.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: interpolador do teste das camadas B e C (item (D), E1-A)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "Item (D), E1, opção E1-A. Decido: no teste das camadas B e C do D39, as duas grades (só a camada A, e a camada A mais a fonte) usam o método de referência da IN-2 da variável. O teste das camadas vem antes da escolha do método, que depois usa a camada A mais as fontes aprovadas." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- ⚠ Custo declarado: o ganho de uma fonte pode ser outro com o método final. A rede guardada passa a decidir as camadas (já vinha da (15-4)) e deixa de ser intocada na conferência final.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: conferência das fontes juntas no teste das camadas B e C (item (D), E3-A)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "Item (D), E3, opção E3-A. Decido: na conferência das fontes juntas (15-2) do D39, se houver fonte da camada C, o conjunto precisa melhorar com significância no |viés| do Brasil nas duas validações. Se só houver fontes da camada B, basta melhorar ou ser não inferior pelo D38 §1.1, itens 1 e 2, com a estimativa do lado bom, nas duas validações. Os vetos valem como nas fontes sozinhas. Se as juntas não passarem, entra só a de melhor resultado, como já decidi." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Completa a (15-2) e é compatível com a (15-3): a estimativa do lado ruim não entra. Custo declarado: o conjunto com fonte da camada C passa menos.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: comparação do satélite na precipitação (IN-8 e HF-1, MS-1)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "Decido, no D39, a comparação do satélite na precipitação (IN-8 e HF-1): opção MS-1. O satélite é comparado uma vez, com o método sem satélite de menor diferença de RMSE no Brasil pela conta da IH-1, na série inteira da validação cruzada. A referência conta, com diferença 0, e o método vale mesmo sem ter passado. No empate fica a referência e, entre concorrentes, a ordem da lista. A comparação usa os dias em comum dos dois, sem os estação × mês marcados da VZ-1. O satélite só entra com o IC 95% inteiro do lado bom e p de Holm menor que 0,05. A família da precipitação tem os concorrentes sem satélite contra a referência, mais essa comparação. Satélite sem nenhum dia para comparar entra na família com p = 1 e não entra na grade. A comparação dele com a referência sai só como leitura." e "Pode, no validacoes-2, num commit só de texto, com revisão do decisor-sab antes e conferência no GitHub: gravar esta decisão em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Depois, o código segue pelo item (E) que já autorizei, com teste antes. Sem fila e sem Earth Engine. Nada aqui é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- ⚠ Hoje o `decidir()` do `limites_d39.py` compara todo concorrente só com a referência; o código desta regra vem pelo item (E), com teste antes.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: duas leituras na mesma data depois da DS-1 (decisão 18, 18-A)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "Decisão 18, opção 18-A. Decido: quando a DS-1 (só na precipitação) puser duas leituras na mesma data, a data fica sem valor, com aviso e contagem por estação." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. O código vem depois, com "pode" próprio e teste antes. Sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- ⚠ Custo declarado: como o mês da precipitação só é válido com todos os dias (l.612), cada emenda com data vazia tira aquele mês da normal e da homogeneidade. Até o código, o `normais_d39.py` (l.60) segue parando com "linha repetida".

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: estação guardada corrigida pela DS-1 (decisão 17, 17-A)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "Decisão 17, opção 17-A. Decido: na precipitação, a estação guardada também é corrigida pela DS-1, com as vizinhas da grade, e nunca é vizinha de ninguém. Isto completa a HG-1 (D39 l.638) só neste ponto: "passa só pelo QC, como medida" vale para os valores e para a homogeneização; o acerto da data segue o §2b.2, item 3 (l.61-62). O quadro conta quantas guardadas foram corrigidas ou perderam trecho, e a validação sem a correção sai ao lado, só como leitura." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. O código que faltar vem depois, com "pode" próprio e teste antes. Sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- ⚠ A correção escolhe o dia que mais concorda com as vizinhas da grade própria; por isso a validação sem a correção sai ao lado. O código de hoje já corrige a guardada (item (27), registro); a contagem no quadro e a leitura sem a correção ainda não têm código.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: mínimo de anos do teste do pixel (PP1, PP-10)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "PP1, opção PP-10. Decido: no teste do pixel do D39 (PP1, l.541-544), o pixel só tem veredito próprio com pelo menos 10 anos civis no período da célula, no lugar de 1. Conta o ano civil com pelo menos 80% dos dias com dado ao mesmo tempo na estação, na grade própria e no BR-DWGD. Abaixo disso, fica "sem verificação própria", como nas l.297-298, e o quadro conta esses pixels." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Muda a PP1 (l.541-544) só no mínimo e na contagem do ano. Custo declarado: em simulação com H0 verdadeira (bootstrap percentil por ano), o lado do veto sai falso em cerca de 4,6% (o certo seria 2,5%), e o pixel fica com o BR-DWGD.
- ⚠ Apontado, sem escolha: os períodos do §4 não estão fixados neste protocolo; fixar antes da rodada.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: uma só troca por variável (IN-4, 4-A)
**Autorização do responsável** (22/12/2026, 15:30:17 UTC, 12h30 de Brasília): "IN-4, uma só troca por variável, opção 4-A. Decido: no D39, se mais de um concorrente sem satélite passar pela IN-2, entra na grade o de maior queda do RMSE no Brasil, medida pela estatística da IH-1 (l.611); no empate, a ordem do §3, passo 5. A família da HF-1 não muda. A rede guardada segue como conferência independente, sem mudar a escolha. O satélite segue a regra própria dele, que decido à parte." e "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. O código vem depois, com "pode" próprio e teste antes. Sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- A regra do satélite é a MS-1, desta mesma data. Custo declarado: o ganho do escolhido sai um pouco otimista; a rede guardada é a conferência da escolha do método, com a ressalva da E1-A (ela já decidiu as camadas).

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: veto num clima no teste das camadas B e C (item (D), E5-A)
**Autorização do responsável** (22/12/2026, 17:03:41 UTC, 14h03 de Brasília): "Item (D), E5, opção E5-A. Decido: no teste das camadas B e C do D39, a fonte com veto do |viés| num clima, em qualquer uma das duas validações, não entra nas estações daquele clima, em nenhuma região, como já vale para a região (15-1) e pelo D38 §1.1, itens 3 e 4. Vale igual para as fontes juntas. Região com menos de 10 estações não decide e segue o clima; clima com menos de 10 não decide e segue o Brasil; os dois ficam com aviso e com o número de estações, por validação. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou; o código do teste das camadas existe sem commit e só rodou com dados sintéticos).

- Completa a (15-1) e responde ao ⚠ (ii) da nota de 22/12/2026 sobre períodos, "melhor resultado" e família: o veto passa a valer também por clima.
- ⚠ Custo declarado: a fonte perde as estações do clima vetado mesmo nas regiões em que melhorou.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: tolerâncias do ar nas duplicatas, com a contagem de 2026 e do GHCN-Daily (opção (3-3); cumpre a condição da (3-2))
**Autorização do responsável** (22/12/2026, 17:21:42 UTC, 14h21 de Brasília): "Tolerância das temperaturas nas duplicatas do D39, opção (3-3). Decido: a tolerância fica em 0,05 °C na temperatura máxima e na temperatura mínima do ar, metade do passo da rede, que a contagem mostrou ser 0,1 °C nas automáticas de 2026 e no GHCN-Daily. Vale também para as estações com passo próprio maior; as 5 do GHCN-Daily com 0,2 °C não têm, pela coordenada do cadastro, outra estação com temperatura a até 1 km. A umidade relativa do ar fica em 0,5 ponto percentual e a velocidade do vento medida em 0,05 m/s. Com isto, a condição da (3-2) está cumprida. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto e o resultado da contagem (automáticas de 2026 até 30/11 e GHCN-Daily, trocas de metadado de 2026, as quatro automáticas que saíram do arquivo e, só como aviso, os graus inteiros e o mesmo número da OMM a mais de 1 km) em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou). Já visto, declarado: os passos por rede e por estação, a distância entre estações pelo cadastro, os dias por ano das 5 séries de passo próprio maior e o padrão dos valores de 12 séries do GHCN-Daily. Nenhum par de séries foi comparado e nenhuma duplicata foi contada.

1. **Tolerâncias das variáveis do ar nas duplicatas** (cumpre a condição do item 2 da nota de 22/12/2026 sobre trocas de metadado, tolerâncias e camadas B e C; l.413 e l.788-790): 0,05 °C nas temperaturas máxima e mínima do ar, 0,5 ponto percentual na umidade relativa do ar e 0,05 m/s na velocidade do vento medida. O passo que decide é o da rede. Esta condição deixa de travar a etapa das duplicatas com os dados reais; as outras condições da fase 1 e o "pode" próprio da fila seguem.

2. **Contagem** (só leitura; rodada pelo responsável no Colab, com o RESUMO colado em 22/12/2026, 16:59:21 UTC; arquivos da lista congelada, com o SHA-256 conferido; célula sem commit, SHA-256 `79301bdcef37db113d95791873f027db1226d35b21b60ad89b40313d60e68a49`). O passo da rede foi medido de dois jeitos: o menor intervalo entre valores distintos e o maior passo que serve a 99% dos valores diferentes de zero.

| Rede | Variável | Menor intervalo | Passo que serve a 99% | Estações | Estações avaliadas (≥ 365 valores e ≥ 10 distintos), pelo passo próprio |
|---|---|---|---|---|---|
| INMET automáticas, 2026 até 30/11 | temperatura máxima do ar | 0,1 °C | 0,1 °C | 565 | 558: 0,1 °C em todas |
| INMET automáticas, 2026 até 30/11 | temperatura mínima do ar | 0,1 °C | 0,1 °C | 566 | 559: 0,1 °C em todas |
| INMET automáticas, 2026 até 30/11 | umidade relativa do ar | 0,1 ponto percentual | 1 ponto percentual | 548 | 539: 1 ponto percentual em todas |
| INMET automáticas, 2026 até 30/11 | velocidade do vento medida | 0,1 m/s | 0,1 m/s | 537 | 524: 0,1 m/s em todas |
| GHCN-Daily | temperatura máxima do ar | 0,1 °C | 0,1 °C | 169 | 55: 0,1 °C em 52 e 0,2 °C em 3 (BR002047016, BRM00082825, BRM00082915) |
| GHCN-Daily | temperatura mínima do ar | 0,1 °C | 0,1 °C | 172 | 75: 0,1 °C em 72 e 0,2 °C em 3 (BRM00082191, BRM00082915, BRM00083881) |

   - GHCN-Daily: 5.989 séries lidas, 174 com temperatura; 4.486 valores de temperatura tirados pelas marcas (q_flag ou m_flag); sem umidade relativa do ar nem velocidade do vento.
   - As 5 estações de passo próprio de 0,2 °C: a do INMET mais próxima fica a 2,1 km de uma delas e entre 3,7 e 8,3 km das outras, e nenhuma outra do GHCN-Daily com temperatura fica a até 1 km (os postos da ANA que ficam a até 1 km só têm precipitação); duplicata de temperatura só existe a até 1 km (l.410-412). Nenhuma tem um ano civil com 80% dos dias de temperatura (o melhor tem 284), então a temperatura delas não entra na grade (l.70 e l.534-536) e pode entrar só na validação (l.71 e (5-1)). O mínimo é por variável; a precipitação delas segue a regra própria.
   - Estações do INMET até 2025 com passo próprio maior que o da rede, na mesma conta: 15 na temperatura máxima do ar e 18 na mínima (todas 0,2 °C), nenhuma acima de 1 ponto percentual na umidade relativa do ar (503 das 556 convencionais avaliadas têm passo próprio de 0,2 ponto percentual, maior que o 0,1 da rede delas e dentro da tolerância de 0,5) e 27 na velocidade do vento medida (24 convencionais, de 0,2 a 0,3 m/s; 3 automáticas, de 0,5 a 1 m/s). Vale para elas o passo da rede.
   - **De onde sai cada número:** a tabela, a linha do GHCN-Daily, o cadastro igual das 630, as quatro que saíram, o "NULL" da A772 e as contas de graus inteiros vêm do RESUMO. O resto foi contado na conversa, só leitura: as distâncias e o número da OMM com o `admissao_20261222T105857Z.csv`; as guardadas com o `rede_guardada_20261222T105857Z.json` (os dois em `pesquisa/resultados_d39/`); as trocas, as horas e o INMET até 2025 com os ZIPs da Release `bruto-inmet` (o de 2026, até 31/10, não é o da lista congelada); os dias por ano com as séries do GHCN-Daily da lista congelada.

3. **Trocas de metadado com 2026** (atualiza a contagem do item 1 da mesma nota; a regra não muda): as 630 automáticas do arquivo até 30/11 têm o mesmo cadastro do arquivo até 31/10. Contra o arquivo anterior de cada estação, 20 mudaram e 11 passam de 1 km ou de 10 m. De 2000 a 2026 são 1.063 trocas em 565 de 704 estações; contam 308, em 273 estações. A A772 traz "NULL" na altitude: a leitura a trata como sem altitude, e vale a AZ-1 (l.530-532).

4. **Quatro automáticas que saíram do arquivo:** a A450, a A451, a A659 e a A773 estão no arquivo de 2026 até 31/10 e não estão no de até 30/11, que é o da lista congelada. Até 31/10, a A450 e a A451 não têm nenhum valor em 2026, a A659 tem 6.744 horas de temperatura máxima do ar e a A773, nova, tem 4.905. A lista congelada não muda: as três primeiras ficam com os dados que têm até 2025 (a A450 para em 2024 e a A451, em 2021), e a A773 fica de fora. Nada muda na primeira gravação (1961–2025).

5. ⚠ **Apontado, só como aviso, sem escolha:**
   - **Graus inteiros:** no GHCN-Daily, 46 das 55 estações avaliadas na temperatura máxima do ar e 67 das 75 na mínima têm mais de 20% de valores em graus inteiros (o esperado é perto de 10%; nas convencionais do INMET, 158 de 562 e 170 de 564). A cópia arredondada para grau inteiro não é reconhecida com esta tolerância. Se houver regra para isso, ela vem antes da etapa das duplicatas com os dados reais (regra 5).
   - **Mesmo número da OMM a mais de 1 km:** 49 estações do GHCN-Daily trazem no código o mesmo número de uma convencional do INMET, e 44 delas ficam a mais de 1 km dela (37 até 10 km; 7 acima, até 131 km), entre elas 4 das 5 do item 2. Podem ser cópias com a coordenada diferente, que a regra de 1 km não acha com o código OMM vazio ((7-1), l.767, que segue em vigor). Três são de estações guardadas (82723, 82915 e 83618). Se houver regra para isso, ela é escolha do responsável e vem antes da etapa das duplicatas com os dados reais e do teste das camadas B e C (regra 5).

**Não muda:** as linhas acima desta nota, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: vizinhas no teste das camadas B e C (item (D), E4-A)
**Autorização do responsável** (22/12/2026, 17:29:25 UTC, 14h29 de Brasília): "Item (D), E4, opção E4-A. Decido: no teste das camadas B e C do D39, o QC, a DS-1 e a homogeneidade são feitos uma vez só, e só as estações da camada A que estão na grade servem de vizinhas, também para conferir as estações das fontes B e C. As fontes B e C não são vizinhas de ninguém no teste. O valor medido é o mesmo nas duas grades. Depois do teste, as fontes aprovadas passam a servir de vizinhas na grade final, e o QC, a DS-1 e a homogeneidade são refeitos com elas. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou; o teste das camadas só rodou com dados sintéticos).

- Vale dentro das regras das vizinhas já escritas (no QC e na homogeneidade, l.493-524; na DS-1, até 7, a até 75 km, sem as a até 1 km, só de outra rede, l.392-396 e l.771): a E4-A só diz de quais estações elas saem no teste.
- ⚠ Custo declarado: onde há poucas estações da camada A, o controle das fontes B e C fica com menos vizinhas no teste, até ser refeito na grade final.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: períodos da comparação com o BR-DWGD e do teste do pixel (PER-A)
**Autorização do responsável** (22/12/2026, 17:31:25 UTC, 14h31 de Brasília): "Períodos do §4 do D39, opção PER-A. Decido: na comparação da grade própria com o BR-DWGD (§4) e no teste do pixel (PP1), os períodos da primeira gravação são dois, 1961–1990 e 1991–2025, como no P2 do D37. Outros recortes são só leitura. O degrau entre 1990 e 1991, onde a fonte mudar de um período para o outro, sai contado no quadro, com aviso. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Completa o §4 (l.125-131), que julga por região, variável e período sem fixar quais, e o PP1: responde ao aviso de que os períodos precisavam ser fixados antes da rodada. O teste das camadas B e C segue no período 1961–2025.
- "Como no P2 do D37" refere-se ao texto original do D37 (l.51-52); a emenda 1 do D37 (l.93-94) depois passou o P2 a outros períodos. Vale o que está escrito por extenso: 1961–1990 e 1991–2025.
- ⚠ Custo declarado: a fonte escolhida pode mudar de um período para o outro, com degrau em 1990/1991.
- ⚠ Apontados, sem escolha, a fechar antes da rodada: como contar o degrau no quadro e se a família de Holm do §4 junta os dois períodos.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: estação sem valor no SRTM (ALT-1A)
**Autorização do responsável** (22/12/2026, 17:42:11 UTC, 14h42 de Brasília): "Altitude, ALT-1A. Decido: no D39, a estação sem valor no SRTM no ponto segue com a altitude do cadastro, com o aviso "altitude não verificada"; se também não tiver altitude no cadastro, a rodada para e me mostra. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou. Declarado: a escolha foi feita depois de vista a leitura das altitudes no SRTM, que o responsável rodou em 22/12/2026 (`ALTITUDE_SRTM_estacoes.csv`, 37.092 estações e postos, SHA-256 `c23ab2cca6e943ad7aa483c7a626535477ccf781c8fa23ce7453f250ee661277`; ainda fora do FONTES).

- Completa o item 10 da Emenda 3 (l.528-534), que trata da estação sem altitude no cadastro (AZ-1) e da diferença maior que 100 m (AV-1), e não da estação sem valor no SRTM.
- A altitude do cadastro segue em todas as contas, como na estação marcada pela AV-1, inclusive na Rso.
- Sem altitude também no cadastro, a rodada para e mostra ao responsável (nenhum caso nessa leitura).
- Casos sem valor no SRTM nessa leitura (4): a automática do INMET A302 (São Pedro e São Paulo, 15 m no cadastro; fica fora da grade, só para conferência, l.533-534); a C891 (latitude −84; sai pela coordenada); e, no BR-DWGD, o 836001 e o A302 (os postos do BR-DWGD não são rede de estações da grade).
- ⚠ O código não muda aqui: `pesquisa/sab_v2/admissao_d39.py` para com erro quando falta o valor do SRTM. Ajustar pede código com teste e "pode" próprio, antes da rodada.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: altitude 0 no cadastro (ALT-2A)
**Autorização do responsável** (22/12/2026, 17:42:31 UTC, 14h42 de Brasília): "Altitude, ALT-2A. Decido: no D39, altitude 0 no cadastro conta como sem altitude quando o SRTM no ponto for maior que 100 m: a estação usa o SRTM, com o aviso "altitude do modelo". Com o SRTM até 100 m, o 0 fica. Isto completa a AV-1 e a AZ-1 (D39 l.530-532) só neste ponto. Registrar que o limite foi escolhido depois de ver as altitudes, antes de qualquer rodada da grade. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou. Declarado: o limite de 100 m para o 0 foi escolhido depois de vista a leitura das altitudes no SRTM, de 22/12/2026 (o arquivo e o SHA-256 da nota ALT-1A, acima), antes de qualquer rodada da grade.

- Completa o item 10 da Emenda 3 (AV-1/AZ-1, l.530-532) só neste ponto. A estação com 0 no cadastro e SRTM acima de 100 m segue a regra da AZ-1: SRTM no ponto, com o aviso "altitude do modelo", inclusive na Rso do item 5. Ela não leva a marca da AV-1.
- O limite de 100 m é o mesmo da verificação da altitude (l.58; AE-1).
- Contagem nessa leitura, fora os postos do BR-DWGD: 2.530 estações com 0 m no cadastro; 1.928 com SRTM acima de 100 m (1.283 telemétricas da ANA, 638 do GHCN-Daily, 4 convencionais e 3 automáticas do INMET). As outras 602 ficam com o 0.
- Estação sem valor no SRTM segue a nota ALT-1A (nenhuma estação da grade com 0 nessa situação nessa leitura).
- ⚠ O código não muda aqui: `pesquisa/sab_v2/admissao_d39.py` trata o 0 como valor. Ajustar pede código com teste e "pode" próprio, antes da rodada.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: altitude do cadastro entre 0 e 3 m em relevo alto (ALT-3A)
**Autorização do responsável** (22/12/2026, 17:42:54 UTC, 14h42 de Brasília): "Altitude, ALT-3A. Decido: no D39, altitude do cadastro maior que 0 e menor que 3 m, com o SRTM no ponto maior que 100 m, conta como sem altitude: a estação usa o SRTM, com o aviso "altitude do modelo". Isto completa a AV-1 e a AZ-1 (D39 l.530-532) só neste ponto. Registrar que o limite foi escolhido depois de ver as altitudes, antes de qualquer rodada da grade. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com registro no topo do SAB_V2_DECISOES e no diário. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou. Declarado: os limites de 3 m e de 100 m foram escolhidos depois de vista a leitura das altitudes no SRTM, de 22/12/2026 (o arquivo e o SHA-256 da nota ALT-1A, acima), antes de qualquer rodada da grade.

- Completa o item 10 da Emenda 3 (AV-1/AZ-1, l.530-532) só neste ponto. A estação com altitude do cadastro maior que 0 e menor que 3 m e SRTM acima de 100 m segue a regra da AZ-1: SRTM no ponto, com o aviso "altitude do modelo", inclusive na Rso do item 5. Ela não leva a marca da AV-1.
- Nessa leitura, fora os postos do BR-DWGD, são 7 convencionais do INMET, de 1,06 a 1,64 m no cadastro e 876 a 1.327 m no SRTM: 83380, 83605, 83638, 83641, 83733, 83834 e 83873. No BR-DWGD, só o posto 535024 (os postos do BR-DWGD não são rede de estações da grade).
- Ficam fora, por terem de 3 a 5 m no cadastro (SRTM acima de 100 m), 5 estações parecidas (fora os postos do BR-DWGD), que seguem com o aviso da AV-1: GHCN-Daily BR00E3-1520 (4 m × 747 m), BR00E2-0420 (5 m × 551 m), BR00E1-0040 (3 m × 265 m) e BR00E2-1240 (5 m × 261 m), e a automática do INMET S712 (5 m × 392 m). O texto de escolha mostrado ao responsável citava só 3 delas (BR00E3-1520, BR00E2-0420 e S712).
- O 0 no cadastro segue a nota ALT-2A.
- ⚠ O código não muda aqui: `pesquisa/sab_v2/admissao_d39.py` usa o valor do cadastro. Ajustar pede código com teste e "pode" próprio, antes da rodada.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: mesmo número da OMM no GHCN-Daily e no INMET (OM-1), com a contagem corrigida
**Autorização do responsável** (22/12/2026, 17:44:21 UTC, 14h44 de Brasília): "Mesmo número da OMM no GHCN-Daily e no INMET, opção OM-1. Decido: a estação do GHCN-Daily que tem, na lista de estações da NOAA (ghcnd-stations.txt), o mesmo número da OMM de uma convencional do INMET é tratada como a mesma estação, a qualquer distância. Fica a série do INMET e sai a do GHCN-Daily, da grade e da validação: a temperatura máxima e a temperatura mínima do ar inteiras; a precipitação inteira, quando o código da estação termina com o próprio número da OMM; e só os valores com a marca de fonte S, na precipitação das outras. Nessas outras, a precipitação de outra fonte fica e segue as regras já escritas. Isto muda, só nestes pares, as minhas escolhas 2B e 3A de 13/12 (D39 l.410-415): aqui o número decide, sem comparar valores. Cada par fica registrado e contado. O número é usado só nesta regra; o código OMM do cadastro continua vazio, como na (7-1). Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com a contagem corrigida no lugar da que está na nota da (3-3) (181 estações com o mesmo número; 153 a mais de 1 km, 136 até 10 km e 17 acima, até 223 km; 12 com a do INMET guardada; e as 5 de passo de 0,2 °C entre elas), e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. O código desta regra vem depois, com teste antes e "pode" próprio. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou). Já visto, declarado: o número, o nome e a coordenada das estações no cadastro; as datas com dado, até 2025, das séries do GHCN-Daily e das convencionais do INMET com o mesmo número; as datas com dado das 174 séries do GHCN-Daily com temperatura; e a marca de fonte de cada valor do GHCN-Daily. Nenhum valor foi comparado e nenhuma duplicata foi contada.

1. **Contagem corrigida** (vale no lugar da que está no item 5 da nota da (3-3), acima). Aquela contou só as estações com o código começado por BRM; esta usa a coluna do número da OMM do `ghcnd-stations.txt` (posições 81 a 85), que está na lista congelada.

| | Nota da (3-3) | Contagem completa |
|---|---|---|
| estações do GHCN-Daily com o mesmo número de uma convencional do INMET | 49 | 181 |
| a mais de 1 km dela | 44 | 153 |
| dessas, entre 1 e 10 km | 37 | 136 |
| dessas, acima de 10 km | 7, até 131 km | 17, até 223 km |
| com a do INMET guardada, a mais de 1 km | 3 | 12 |
| entre as 5 de passo próprio de 0,2 °C | 4 | as 5 (a BR002047016 tem o número 83630, de Franca, a 6,5 km) |

   As tolerâncias da (3-3) não mudam. A temperatura dessas 5 estações, que pela nota da (3-3) (l.918) podia entrar só na validação, agora sai também dela.

2. **Regra (OM-1).** Das 181 estações do GHCN-Daily, a qualquer distância, saem da grade e da validação:
   - a temperatura máxima e a temperatura mínima do ar, inteiras;
   - a precipitação inteira das 53 em que o código termina com o próprio número da OMM;
   - na precipitação das outras 128, só os valores com a marca de fonte S. A precipitação de outra fonte fica e segue as regras já escritas (a (1-1) e a l.404-409).

   A marca S é a dos valores tirados das mensagens meteorológicas de hora em hora; a NOAA avisa que eles podem diferir bastante do dado diário, principalmente na precipitação (readme do GHCN-Daily, https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt).

   **Leitura declarada:** o número da OMM da convencional é o código dela no INMET (5 algarismos). A retirada vem antes das comparações da etapa das duplicatas: só o que fica é comparado e segue para a DS-1, o QC e a homogeneidade, e o que sai não serve de vizinha (l.401-403 e l.443-444).

3. **O que muda e o que segue.** Só nestes pares, a OM-1 muda a 2B (duplicata do ar só a até 1 km e com valores idênticos, l.410-412) e a 3A (o código OMM só acha candidatos, l.414-415), também nos 28 a até 1 km. Na precipitação que sai pelo item 2, muda também, só nestes pares, a definição de duplicata da l.59-60 e das l.404-409 (a até 1 km, com valores idênticos ou r ≥ 0,99). É a mesma ideia da DA5-1 (l.441-442) e da (1-1): fica a rede que opera. A (7-1) segue: o código OMM do cadastro continua vazio, e o número é usado só aqui. A regra vale para as convencionais do INMET; as automáticas não trazem o número da OMM no cadastro.

4. **Efeito na cobertura, até 2025** (só datas; sem os valores com q_flag ou m_flag). Sai algo de 145 das 181 estações, 130 delas a mais de 1 km; as outras 36 só têm precipitação de outra fonte.
   - O INMET não tem 3.199 dos 61.123 dias de temperatura máxima do ar que saem, 4.266 dos 94.480 de temperatura mínima do ar e 4.015 dos 77.064 de precipitação.
   - Somando as estações, deixam de existir no GHCN-Daily 24 anos civis com 80% dos dias na temperatura mínima do ar (em 10 estações) e 18 na precipitação (em 10 estações); o INMET tem todos. Na temperatura máxima do ar, nenhum.
   - No GHCN-Daily inteiro, 22 estações têm ano civil com 80% dos dias de temperatura; 10 são destas e saem.

5. ⚠ **Custos e exceções declarados:**
   - Em três estações, a cópia pode ser de outro aparelho com o mesmo número: BRM00083587 (nome do aeroporto de Confins, a 33 km da de Belo Horizonte), BRM00083698 (nome do aeroporto de Campos, a 5,9 km) e BRM00083967 (Canoas, a 12 km da de Porto Alegre). Elas também saem.
   - Em duas, o número está num pluviômetro de outro lugar: BR00E4-0560 (Sorocaba, com o número de Tremembé, a 202 km) e BR001746006 (Ponte da BR-040, com o de João Pinheiro, a 20 km). Delas nada sai, porque só têm precipitação de outra fonte.
   - Em 4 das 53, 5.643 dias de precipitação têm a marca I (coleção internacional) e também saem.

6. **Registro e código.** Cada par fica registrado e contado: a estação do GHCN-Daily, a do INMET, a distância e os dias retirados por variável. O código vem em passo próprio, com o teste antes e "pode" próprio, antes da etapa das duplicatas com os dados reais e do teste das camadas B e C. ⚠ O código não muda aqui: `pesquisa/sab_v2/leitura_d39.py` não guarda a marca de fonte (l.745-774) nem o número da OMM (l.780-792). As 181, 53 e 128 estações servem de conferência do código.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: estação do GHCN-Daily com o código de um posto da ANA (COD-1)
**Autorização do responsável** (22/12/2026, 23:05:06 UTC, 20h05 de Brasília): "voce recomenda isso? Estações do GHCN-Daily com o código de um posto da ANA, opção COD-1. Decido: a estação do GHCN-Daily cujo código, sem o "BR" e sem os zeros à esquerda, é igual ao código de um posto convencional da ANA com série na lista congelada é tratada como o mesmo posto, a qualquer distância. Na precipitação, fica a série da ANA e sai a do GHCN-Daily inteira, da grade e da validação, sem comparar valores. Nas que são também da OM-1, sai também a precipitação que a OM-1 deixou. Na precipitação, a coordenada que vale é a da ANA. As temperaturas não mudam com esta regra. A estação do GHCN-Daily com código da ANA sem série na lista continua, pelas regras já escritas. Isto muda, só nestes pares, a duplicata da precipitação só a até 1 km e pelos valores (D39 l.59-60 e l.404-409), a precipitação que a nota da OM-1 (item 2) deixou nas 47 em comum e a 3A (l.414-415, o código só acha candidatos), e leva a (1-1) a qualquer distância. Cada par fica registrado e contado, com a distância e os dias retirados. Os 9 postos a mais de 1 km em que a coordenada da ANA cai fora do quadrado do próprio código, e a do GHCN-Daily dentro, ficam só listados, até eu decidir. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com a contagem (2.405 estações; 392 a mais de 1 km, 136 até 2 km, 181 até 10 km e 75 acima, até 119 km; 232 com o posto da ANA guardado, 32 delas a mais de 1 km) e o custo em dias e anos, e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. O código desta regra vem depois, com teste antes e "pode" próprio, e pode ser no mesmo commit do código da OM-1. Não é o meu "pode gravar" do V2. se sim pode" (resposta do Claude no chat, 23:05:10 UTC: "Sim, recomendo a COD-1, então o seu "pode" vale e já vai para gravação.") O "pode" dependia da resposta à pergunta dele; a resposta foi sim, e a COD-1 já era a recomendada no texto da escolha.

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou). Já visto, declarado: o código, o nome e a coordenada no cadastro, com o responsável e a operadora; a camada, a admissão e a lista da rede guardada, só para contar; as datas com dado das 2.405 séries do GHCN-Daily e dos postos da ANA de mesmo código; a marca de fonte de cada valor do GHCN-Daily; o status de cada dia da ANA; as datas de temperatura das 13 estações do item 4; e as datas de precipitação da convencional do INMET em Propriá (83097). Nenhum valor foi comparado e nenhuma duplicata foi contada.

1. **Contagem.** O código do GHCN-Daily é `BR00` e 7 algarismos (2.385 estações) ou `BR0000` e 5 algarismos (20).

| | a até 1 km | a mais de 1 km | total |
|---|---|---|---|
| estações do GHCN-Daily com o código de um posto convencional da ANA com série na lista congelada | 2.013 | 392 (136 entre 1 e 2 km; 181 entre 2 e 10 km; 75 acima, até 119 km) | 2.405 |
| com o posto da ANA na rede guardada | 200 | 32 | 232 |
| também na OM-1 | 12 | 35 | 47 |
| nome que bate (igual ou parecido), onde há nome para comparar | 1.573 de 1.580 | 320 de 328 | 1.893 de 1.908 |

   Nenhuma estação do GHCN-Daily está na rede guardada. Os 2.405 postos da ANA estão admitidos: 2.347 na camada A, 57 na B e 1 na C.

2. **Regra (COD-1).** Nas 2.405, a qualquer distância, a precipitação do GHCN-Daily sai inteira, da grade e da validação, e fica a série da ANA, com a coordenada da ANA. Nas 47 que são também da OM-1, sai também a precipitação que a OM-1 deixou.

   **Leitura declarada:** o código se compara sem o "BR" e sem os zeros à esquerda, só nas duas formas do item 1. Como na OM-1, a retirada vem antes das comparações da etapa das duplicatas: o que sai não é comparado, não serve de vizinha e não segue para a DS-1, o QC e a homogeneidade (l.401-403 e l.443-444).

3. **O que muda e o que segue.** Só nestes pares, a COD-1 muda a definição de duplicata da precipitação (l.59-60 e l.404-409: a até 1 km, com valores idênticos ou r ≥ 0,99), a 3A (l.414-415: o código só acha candidatos) e o item 2 da nota da OM-1 (a precipitação de outra fonte que ficava nas 47), e leva a (1-1) a qualquer distância. As temperaturas máxima e mínima do ar não mudam com esta regra: a OM-1 cuida das que têm o número de uma convencional do INMET. A estação do GHCN-Daily com código da ANA sem série na lista (170) e as de código de outras redes seguem as regras já escritas.

4. **Custo na cobertura, de 1961 a 2025** (só datas; sem os valores com q_flag ou m_flag; na ANA, dias com qualquer status, salvo onde diz status 1).

| | 392 a mais de 1 km | 2.405 |
|---|---|---|
| dias de precipitação que saem | 2.989.858 | 19.333.533 |
| dias que a ANA não tem | 31.657 (1,1%) | 93.860 (0,5%) |
| anos civis com 80% dos dias que a ANA não tem | 53, em 10 estações | 212, em 48 estações |
| dias que a ANA não tem, contando nela só o status 1 | 36.940 (1,2%) | 133.423 (0,7%) |
| anos civis com 80% dos dias que a ANA não tem, contando nela só o status 1 | 59 | 296 |

   - Dos 19.333.533 dias, 10.227 (marca S) já saem pela OM-1. Saem também 3.302.587 dias de antes de 1961, em 603 estações, que a grade não usa.
   - Em 13 das 2.405 há temperatura fora da OM-1 (62.225 dias), que fica, com a coordenada do GHCN-Daily.
   - No teste do GHCN-Daily como fonte (camada B), a precipitação fica com as outras 3.584 das 5.989 estações, menos o que a OM-1 tira.
   - Propriá (BR001036026) e Joaquim Távora (BR002349030) somam 32 dos 53 anos. Em Propriá, a série da ANA na lista para em 31/12/1973, e a convencional do INMET (83097), a 3,1 km da estação do GHCN-Daily e a 1,0 km do posto da ANA, tem 6.804 dos 6.881 dias seguintes.
   - Em 58 das 2.405 (57 na camada B e 1 na C; 17 a mais de 1 km; nenhuma com o posto na rede guardada), o posto da ANA só entra na grade se a fonte dele passar no teste da camada; a cópia do GHCN-Daily sai mesmo assim (505.182 dias).

5. **Por que o código basta, e o que não está provado** (só cadastro e datas).
   - 10.210 dos 10.408 postos da ANA com série (98,1%) caem no quadrado de 1° do próprio código. Em 339 das 392, as que têm pelo menos 30 dias sem dado para comparar, os dias sem dado das duas séries coincidem, na mediana, em 99,5%; com o posto mais próximo de outro código (367 pares, entre os 2.405), em 2,3%.
   - Em 364 das 392, o nome bate ou os dias sem dado coincidem em pelo menos 90%. Em 28 nenhuma das duas provas confirma; em 25 delas a ANA tem pelo menos 98% dos dias do GHCN-Daily. As outras três são Propriá (4.747 de 11.628 dias, 41%), Curitiba, BR002549075 (5.990 de 6.644, 90%), e DNOS-8.DRS, BR002054014 (3.823 de 4.189, 91%).
   - A NOAA também junta as séries pelo código da rede (Menne et al., 2012, https://ncei.noaa.gov/pub/data/ghcn/daily/papers/menne-durre-etalsubmitted.pdf). ⚠ No mesmo artigo, duas séries que casam a mais de 40 km ficam as duas de fora. Aqui são 15 pares; a ANA tem pelo menos 99,6% dos dias de cada um (no pior, BR000651002, 4.995 de 5.011 dias), e a da ANA fica. Entre os 12 com nome para comparar, só o BR002451052 tem nome diferente (Cândido de Abreu na NOAA, Pitanga na ANA; 51 km; posto na rede guardada); a ANA tem todos os 3.471 dias dele.
   - ⚠ Não conferido: o documento da ANA que explica o código (o site não abre daqui) e o nome em 64 das 392.

6. **Nove postos da ANA com a coordenada em dúvida, só listados** (a mais de 1 km da cópia; a da ANA cai fora do quadrado do código e a do GHCN-Daily, dentro; entre parênteses, a distância até a borda): Santa Edwiges 1556007 (92 km), Mineração Ponte Massangana 1063001 (27 km, na rede guardada), Porto Velho 2152000 (22 km), Projeto Rio Formoso 1249002 (18 km), Santa Rosa 2056007 (3,5 km), Passo São Borja 2856006 (2,0 km), São Mateus do Maranhão 344011 (0,9 km), Seringal Guarany 969001 (0,7 km) e Camapuã 1954004 (0,3 km). Até o responsável decidir, vale a coordenada da ANA.

7. **Registro e código.** Cada par fica registrado e contado: a estação do GHCN-Daily, o posto da ANA, a distância e os dias retirados. O código vem em passo próprio, com o teste antes e "pode" próprio, e pode ser no mesmo commit do código da OM-1, antes da etapa das duplicatas com os dados reais e do teste das camadas B e C. As 2.405 e as 392 estações, os 19.323.306 dias que saem de 1961 a 2025 depois da OM-1 e os 22.625.893 com os de antes de 1961 servem de conferência do código.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: coordenada da convencional do INMET em Água Clara (83615) (LAT-4)
**Autorização do responsável** (22/12/2026, 23:40:52 UTC, 20h40 de Brasília): "Coordenada da convencional do INMET em Água Clara (83615), opção LAT-4. Decido: no D39, a estação 83615 passa de −22,45 e −52,97 para −20,45 e −52,8833 (20°27' S, 52°53' O). É a coordenada do posto 2052001 da ANA (responsável e operadora INMET, 1975 a 1998), que pelas datas é, com quase toda a certeza, a mesma estação, e da lista de estações ISD da NOAA (número 836150). A altitude (316 m) fica como o INMET dá. O valor original fica registrado ao lado, com a marca "coordenada corrigida". O arquivo do INMET, a lista congelada e o sorteio da rede guardada não mudam. As regras OM-1 e COD-1 não mudam; só a distância do par 83615 × BR002052002 passa de 223 para 0,03 km, e a contagem da OM-1 fica em 181 estações: 29 a até 1 km e 152 a mais de 1 km, sendo 136 até 10 km e 16 acima, até 202 km. O posto 2052001 e a automática A756 passam a ficar a até 1 km da 83615 e seguem as regras já escritas das duplicatas e das vizinhas, sem regra nova. A correção vale só para esta estação. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com as fontes conferidas (posto 2052001 da ANA, lista ISD da NOAA, automática A756, posto 2052002 da ANA e a cidade), o que joga contra a longitude nova e o que não deu para conferir, e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. O código desta correção vem depois, com teste antes e "pode" próprio. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou). Já visto, declarado: coordenada, nome, operador e altitude nos cadastros; o relevo nos pontos; as datas com precipitação da 83615, do posto 2052001 e dos postos convencionais da ANA até 75 km dos dois pontos; as datas com dado da 83615 nas outras variáveis; as marcas de fonte da BR002052002; o status dos dias da ANA; e a camada, a admissão e a lista da rede guardada. Nenhum valor foi comparado. A opção foi escolhida depois de uma auditoria independente, que trocou a recomendação anterior (LAT-1, só a latitude).

1. **Correção (LAT-4).** Só na estação 83615:

| | arquivo do INMET (original, guardado) | vale no D39 |
|---|---|---|
| latitude | −22,45 (22°27' S) | −20,45 (20°27' S) |
| longitude | −52,97 (52°58' O) | −52,8833 (52°53' O) |
| altitude | 316 m | 316 m (não muda) |
| marca | | "coordenada corrigida" |

   Entre os dois pontos são 222,6 km. O ponto novo fica em Mato Grosso do Sul, e a região, dada pela estação mais próxima com o estado conhecido (l.640), passa a Centro-Oeste.

2. **Fontes conferidas.**

| Fonte | Latitude | Longitude | Altitude | Distância do ponto novo |
|---|---|---|---|---|
| ANA, posto 2052001, responsável e operadora INMET, 1975 a 1998 (`pesquisa/dados/d17/inventario.csv`, l.11462) | −20,45 | −52,8833 | não traz | 0 km |
| NOAA, lista ISD, 836150, AGUA CLARA (https://www.ncei.noaa.gov/pub/data/noaa/isd-history.txt, lida em 22/12/2026) | −20,450 | −52,883 | 365 m | 0,03 km |
| INMET, automática A756, Água Clara | −20,4444 | −52,8758 | 323,63 m | 0,99 km |
| ANA, posto 2052002, Água Clara | −20,4453 | −52,9019 | não traz | 2,0 km |
| Cidade de Água Clara (Wikipédia, sem dizer a origem) | −20,4478 | −52,8778 | não usada | 0,6 km |

   - Os dois cadastros da estação (ANA e NOAA) concordam no minuto e devem vir de uma origem só: contam como um documento. A automática e o posto 2052002 têm cadastro e coordenada próprios; a origem da coordenada da cidade não foi conferida.
   - **O posto 2052001 é, com quase toda a certeza, a própria 83615:** mesmo operador; em 1975, as duas séries de precipitação têm todos os dias de 01/01 a 31/08 e param no mesmo dia; de setembro de 1975 a julho de 1993, só têm dado nos mesmos três meses (outubro e novembro de 1985 e janeiro de 1993); 396 dos 455 dias do posto existem na 83615. Só datas.
   - **Literatura:** erros de digitação de 1°, 2° ou até 10° na coordenada aparecem em muitos arquivos de estações; a coordenada reconhecida como errada é corrigida, e só a estação que não pode ser corrigida fica fora (Schneider et al., 2014, seções 4.1 e 4.2.1, https://link.springer.com/article/10.1007/s00704-013-0860-x). Com coordenadas divergentes, consultam-se fontes geográficas externas, e o dado original fica guardado (Becker et al., 2013, seção 3, https://essd.copernicus.org/articles/5/71/2013/essd-5-71-2013.pdf).

3. **Grau de certeza.** A latitude tem certeza muito alta. A longitude é provável, não provada.
   - ⚠ **O que joga contra a longitude nova:** os 365 m da lista da NOAA combinam com o relevo de −20,45 e −52,97 (385 m, modelo Copernicus de 90 m), e não com o do ponto novo (296 m, SRTM). E a NOAA sozinha não bastaria: nas outras 180 estações da OM-1, a coordenada da lista do GHCN-Daily, também da NOAA, fica a 9 km ou mais da do INMET em 18 (11 delas com código de posto de outra rede).
   - **O que pesa a favor:** a automática A756, medida à parte, fica a 0,99 km do ponto novo e a 9,8 km da longitude antiga; só 27 de 257 convencionais ficam a 9,8 km ou mais da automática de mesmo nome. Os 316 m do INMET ficam a 20 m do relevo do ponto novo e a 69 m do outro.
   - **Não conferido:** nenhum documento do INMET (o catálogo não abre daqui); a lista da OMM (OSCAR, que não permite leitura automática); a origem da coordenada da cidade. A coordenada nova é arredondada ao minuto, e o posto 2052005, da CESP, usa a mesma: pode ser o ponto da cidade, com 1 a 2 km de folga.

4. **Consequências nas regras já escritas, sem regra nova.**
   - **OM-1:** a contagem do item 1 daquela nota passa a 181 estações, 29 a até 1 km e 152 a mais de 1 km (136 até 10 km e 16 acima, até 202 km); eram 28 e 153 (136 e 17, até 223 km). No item 3 dela, onde está "nos 28 a até 1 km", passam a ser 29. O par 83615 × BR002052002 passa de 223 para 0,03 km. Não mudam as 53 e 128, as 12 com a do INMET guardada, as 145 de que sai algo nem os dias: a BR002052002 só tem precipitação com a marca I.
   - **COD-1:** não muda. A precipitação da BR002052002 já sai por ela.
   - **Duplicatas e vizinhas:** o posto 2052001 fica no mesmo ponto da 83615 e a A756, a 0,99 km. Eles não servem de vizinhas dela (l.497; na DS-1, l.771). O par 83615 × 2052001 tem 396 dias em comum e entra na comparação; se os valores confirmarem a duplicata, fica a série do INMET (l.404-409 e l.438). O 2052001 não entra na grade em nenhum caso, porque não tem ano civil com 80% dos dias (l.534-536). A 83615 e a A756 não têm dia em comum (1998 e 2010) e não formam par da AN-4 (l.585).
   - **Admissão e sorteio:** a 83615 segue admitida, camada A. O `admissao_20261222T105857Z.csv` guarda a coordenada antiga. O sorteio não se refaz: nem a 83615, nem o 2052001, nem a A756, nem o 2052002 estão na rede guardada. Com a coordenada nova, a 83615, o 2052001 e a A756 seriam um sítio só pela RG-6 (l.632); fica o que está gravado.
   - **Altitude:** o relevo no ponto novo é 296 m (SRTM, lido em 22/12 no posto 2052001, mesmo ponto), 20 m abaixo do cadastro; segue sem a marca da AV-1. A leitura de 22/12 da própria 83615 usou o ponto antigo (245 m).

5. **Código.** Vem em passo próprio, com o teste antes e "pode" próprio, depois do código da OM-1 e da COD-1: troca a latitude e a longitude só da 83615, guarda o original ao lado, com a marca, e a tabela dos pares da OM-1 sai com a distância nova. Proposta, a confirmar no "pode" do código: se o arquivo do INMET vier com outro valor, não corrigir e avisar.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, o arquivo do INMET, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: degrau de 1990/1991 no quadro (DG-2)
**Autorização do responsável** (22/12/2026, 23:34:28 UTC, 20h34 de Brasília): "Degrau de 1990/1991 no quadro, opção DG-2. Decido: no quadro da grade própria contra o BR-DWGD, para cada variável e região, contar os pixels em que a fonte entregue muda de 1961–1990 para 1991–2025, separados pelo sentido da troca (do BR-DWGD para a grade própria e da grade própria para o BR-DWGD), com a porcentagem do total de pixels, e mostrar neles, em cada sentido, a diferença média da fonte de 1991–2025 menos a de 1961–1990 nos dias comuns de 1961–2025 (mediana e faixa de 5% a 95% entre os pixels, em valor e em %, ou só em °C nas temperaturas), com aviso. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Fecha o primeiro ponto apontado, sem escolha, na nota da PER-A (como contar o degrau no quadro).
- ⚠ Custo declarado: a média calculada em 1961–2025 pode diferir do pulo exato em 1990/1991; a medida não vem de norma.
- ⚠ Apontado, sem escolha, a fechar antes do código: se o BR-DWGD desta conta é o que seria entregue (déficit de pressão de vapor pela FAO-56 e os 3 degraus do vento), como dizia a opção apresentada.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: família de Holm do §4 com os dois períodos (HOLM-1)
**Autorização do responsável** (22/12/2026, 23:34:28 UTC, 20h34 de Brasília): "Família de Holm do §4 com os dois períodos, opção HOLM-1. Decido: na comparação da grade própria com o BR-DWGD (§4), cada período (1961–1990 e 1991–2025) tem a sua família de Holm, por variável e métrica, com os 11 estratos (Brasil, 5 regiões e 5 climas). Os dois períodos não se juntam. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Fecha o segundo ponto apontado, sem escolha, na nota da PER-A. Segue o item 11 (nível do pixel, a célula com os 11 estratos) e a D38, emenda 5.
- ⚠ Custo declarado: a chance de um falso positivo em algum dos dois períodos vai a até cerca de 10%, em vez de 5% se juntassem.
- Não muda a PP1 (a família do pixel é de um pixel só).

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: de onde ler o BR-DWGD para o quadro e a montagem (BRD-1)
**Autorização do responsável** (22/12/2026, 23:37:25 UTC, 20h37 de Brasília): "De onde ler o BR-DWGD, opção BRD-1. Decido: no D39, os valores do BR-DWGD para o quadro e para a montagem do SAB_V2 saem do histórico 1961–2025 do SAB_V1 e, nos pixels B, da coleção pública do autor, como na leitura de hoje, com os valores lidos dela guardados com SHA-256. O déficit de pressão de vapor do ar é recalculado pela FAO-56, das temperaturas e da umidade relativa do ar. Antes do uso, a igualdade do SAB_V1 com a coleção do autor é conferida nas 7 variáveis do autor, com a tolerância de ±0,01 da auditoria de 30/11, fora dos pixels B: nos pixels das estações antes do quadro e nos pixels que forem receber o BR-DWGD antes da montagem. Se algum valor passar da tolerância, a rodada para e me mostra. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. A leitura vem depois, com "pode" próprio. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou).

- Fixa a fonte do BR-DWGD, que o protocolo não dizia. Os 3 degraus do vento (D38 §4.4) seguem aplicados depois da leitura.
- ⚠ Custo declarado: os pixels B vêm da coleção viva do autor (por isso os valores guardados); o SAB_V1 não pode ser apagado antes de o SAB_V2 estar montado e conferido.
- ⚠ Apontado, sem escolha, a decidir pelo responsável antes do código: se, nos pixels que ficam com o BR-DWGD, a evapotranspiração de referência é a do autor ou é recalculada pela FAO-56, à vista da decisão de 21/12/2026 (nº 202, a mesma equação em tudo) e dos 3 degraus do vento, que mudam uma das entradas dela.
- ⚠ Visto antes: a auditoria geral de 30/11 (300 pontos, dia 15 de cada mês) deu o SAB_V1 igual ao BR-DWGD (±0,01) nas 7 variáveis do autor.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 22/12/2026: cópias em graus inteiros no GHCN-Daily (GI-1)
**Autorização do responsável** (22/12/2026, 23:37:47 UTC, 20h37 de Brasília): "Cópias em graus inteiros no GHCN-Daily, opção GI-1. Decido: não há regra própria; a regra das duplicatas do ar segue como está, e o quadro leva o aviso de que uma cópia arredondada para grau inteiro pode não ser reconhecida. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou); o que já se conhecia está declarado abaixo.

- Fecha, sem regra nova, o aviso "Graus inteiros" da nota de 22/12/2026 sobre as tolerâncias do ar (item 5).
- ⚠ Visto antes, na Release pacotes-2026-12-22, sem comparar valores entre estações: depois da OM-1, 13 estações do GHCN-Daily com temperatura ficam a até 1 km de uma do INMET, 9 delas com mais de 20% em grau inteiro (máxima e mínima juntas), e nenhuma das 13 tem um ano civil com 80% dos dias.
- ⚠ Custo declarado: uma cópia pode entrar na validação das séries curtas.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: postos da ANA operados pelo INMET que repetem a convencional (AI-1)
**Autorização do responsável** (23/12/2026, 04:16:11 UTC, 01h16 de Brasília): "Postos da ANA operados pelo INMET no D39, opção AI-1. Decido: conta como a mesma estação o par formado por um posto convencional da ANA que tem o INMET como operadora no cadastro e pela convencional do INMET mais próxima dele, quando ela fica a mais de 1 km e a até 10 km (haversine, raio 6.371,0 km), as duas com série na lista congelada e com as coordenadas do cadastro já com as minhas correções gravadas antes da rodada. Só cadastro e datas decidem, sem comparar valores. Na precipitação, saem do posto da ANA, da grade e da validação, os dias em que essa convencional tem valor no arquivo, na mesma data nominal, antes do controle de qualidade; se o controle de qualidade reprovar depois o dia da convencional, o da ANA não volta. Os outros dias do posto ficam e seguem as regras já escritas. A retirada vem depois da OM-1 e da COD-1 e antes das duplicatas, da DS-1, do controle de qualidade, da homogeneidade e do tamanho mínimo; o que a OM-1 e a COD-1 tiraram do GHCN-Daily não volta. Isto muda, só nestes pares, a definição de duplicata das l.59-60 e l.404-409 e a faixa de 10 km da l.414, que deixa de ser só informativa, e estende a eles a regra da l.438 e da l.733: fica a do INMET. Os pares a até 1 km seguem as regras já escritas, mesmo os que não deram duplicata; os a mais de 10 km ficam como estão; os dois casos levam aviso e contagem no quadro. O posto guardado continua guardado com os dias que sobrarem, mesmo com série curta; sem nenhum dia, sai da rede guardada, sem sortear outro. Cada par fica registrado, com a distância e os dias retirados. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. O código vem depois, com "pode" próprio e teste antes. O sorteio da rede guardada não se refaz. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou. Declarado: antes desta nota foram vistos o cadastro, a presença de dado por dia e as duplicatas de 11/12; nenhum valor de precipitação foi comparado entre os dois postos de um par. Fontes: `admissao_20261222T105857Z.csv`, `rede_guardada_20261222T105857Z.json`, `pesquisa/dados/d17/inventario.csv`, `pesquisa/resultados_d39/qc_2b2/PAREAMENTOS.csv`; Releases `pacotes-2026-12-07` (`d17_2026-12-07.tar.gz`, SHA-256 `05c55ebd…`) e `bruto-inmet` (`INMET_BDMEP_convencionais.zip`, SHA-256 `7915d845…`).

- Contagem pelo cadastro, já com a LAT-4: 301 postos a mais de 1 km (236 de 1 a 10 km e 65 a mais de 10 km).
- ⚠ Custo declarado: dos 236, 157 ficam sem um ano civil com 80% dos dias e saem da grade como série curta (5 já estavam assim); os 11.801 dias que só eles têm ficam fora da grade; saem 1.464.837 dias repetidos. Dos 27 postos guardados entre eles, 18 ficam sem um ano com 80%, e 6 desses sem nenhum dia (a rede guardada passa de 1.119 para 1.113). Se o controle de qualidade reprovar o dia da convencional, o dia não volta.
- ⚠ Não medido (regra 5): se os valores dos dois postos de um par são iguais.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: coordenada da convencional do INMET em Itambacuri (83490) (LON-1)
**Autorização do responsável** (23/12/2026, 04:20:46 UTC, 01h20 de Brasília): "Coordenada da convencional do INMET em Itambacuri (83490), opção LON-1. Decido: no D39, a estação 83490 passa de −18,02 e −41,02 para −18,0167 e −41,70 (18°01' S, 41°42' O). É a coordenada do posto 1841014 da ANA (responsável e operadora INMET), que pelas datas é, com quase toda a certeza, a mesma estação. Na prática só a longitude muda: −18,02 é −18,0167 arredondado. A altitude (285 m) fica como o INMET dá. O valor original fica registrado ao lado, com a marca "coordenada corrigida". O arquivo do INMET, a lista congelada e o sorteio da rede guardada não mudam. As regras OM-1 e COD-1 e as contagens delas não mudam. O posto 1841014 passa a ficar no mesmo ponto da 83490 e segue as regras já escritas das duplicatas e das vizinhas, sem regra nova; se os valores não confirmarem a cópia, as duas séries ficam. O terreno nesse ponto tem 463 m, então a estação leva a marca "altitude não verificada" das regras já escritas, e a altitude do INMET segue nas contas. A correção vale só para esta estação. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39, com as fontes conferidas (postos 1841014 e 1841002 da ANA e a cidade), o que joga contra (a altitude) e o que não deu para conferir, e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. O código desta correção vem depois, com teste antes e "pode" próprio, e pode ser no mesmo commit do código da LAT-4. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou); o que já se conhecia está declarado abaixo.

1. **Fontes conferidas.**

| Fonte | Latitude | Longitude | Altitude |
|---|---|---|---|
| **INMET, convencional 83490 (a do cadastro)** | −18,02 | **−41,02** | 285 m |
| ANA, posto 1841014, responsável e operador INMET, desde 1936 | −18,0167 | −41,70 | não traz |
| ANA, posto 1841002, operado pela ANA, 1941 a 1971 | −18,0167 | −41,70 | não traz |
| Cidade (Wikipédia) | −18,017 | −41,70 | não traz |
| Cidade (cidade-brasil.com.br) | −18,0308 | −41,685 | 334 m |

- **O posto 1841014 é, com quase toda a certeza, a própria estação.** De fevereiro de 1961 a dezembro de 1966, faltam 228 dias de precipitação no INMET e 219 na ANA, e **217 são os mesmos**. Com os outros postos em volta, a coincidência fica entre 0 e 12%. Em 1975, as duas só têm precipitação de março a julho e param no mesmo dia, 31/07/1975. De 1968 a 1971 as faltas não batem: cada arquivo perdeu meses diferentes. Só olhei datas, nenhum valor.
- **O erro parece de digitação.** Em minutos, o INMET dá 18°01' e 41°01'; a ANA, 18°01' e 41°42'. O minuto da longitude parece copiado do da latitude. É dedução minha.
- **O que está em jogo:** dados de 1961 a 1975. Contando só os anos com pelo menos 80% dos dias, são 11 anos de precipitação, 10 de temperatura máxima do ar, 11 de temperatura mínima do ar, 11 de umidade relativa do ar e 11 de velocidade do vento; de insolação, nenhum. A estação não está na rede guardada.

2. **O que joga contra: a altitude.** O INMET diz 285 m. No ponto de hoje o terreno tem 279 m e combina; no ponto da ANA tem 463 m e não combina (178 m a mais). Se a certa for −41,70, são duas coincidências raras: um ponto errado combina assim por acaso em cerca de 1 caso em 20, e só 28 das 626 convencionais (4%) têm 178 m ou mais de diferença. Pesa menos que a cidade e as datas por dois motivos: a cidade fica a 334 m, só 49 m acima dos 285 m (o site não cita a fonte), e a coordenada da ANA é em minutos inteiros, com folga de cerca de 1 km.

3. **Grau de certeza.**
- A longitude −41,02 está errada? Sim, certeza muito alta.
- A certa é −41,70? Muito provável, com folga de 1 a 2 km.
- A altitude de 285 m está certa? Não dá para saber.
- **Literatura:** o centro mundial de precipitação (GPCC) encontra erros de digitação na latitude e na longitude em muitos arquivos. Corrige quando reconhece o erro, só marca para não usar a que não dá para corrigir, consulta fontes geográficas de fora e guarda o original (Schneider et al., 2014, seções 4.1 e 4.2.1, https://link.springer.com/article/10.1007/s00704-013-0860-x; Becker et al., 2013, seção 3, https://essd.copernicus.org/articles/5/71/2013/essd-5-71-2013.pdf).

4. **O que não deu para conferir.**
- O catálogo de estações do INMET não abre daqui, e não contornei. A correção não vem de um documento do INMET.
- A lista de estações da NOAA não traz a 83490. Em Água Clara ela ajudou; aqui não.
- A coordenada oficial da cidade no IBGE. As dos dois sites não citam a origem.
- A altitude certa e o lugar exato da estação, fechada em 1975.
- As coordenadas dos dois postos e a da Wikipédia são iguais ao minuto e podem ter uma origem só: contam como uma prova, não três.
- O INMET não foi consultado. O pedido da coordenada pode ser preparado; a correção não espera por ele, e um documento do INMET vale mais do que isto.

5. **Só fatos.**
- Regra 5, já visto: nome, operador, coordenada e altitude nos cadastros; o relevo nos pontos; as datas com dado da 83490 em todas as variáveis; as datas com precipitação do posto 1841014 e dos postos 1741012, 1841008, 1841003, 1741009 e 1841007 (o 1841002 não tem série na lista); o status dos dias da ANA; a camada, a admissão e a lista da rede guardada. Nenhum valor foi comparado e a fase 1 não rodou.
- Fontes: `INMET_BDMEP_convencionais.zip` (Release `bruto-inmet`; cabeçalho: ITAMBACURI, 83490, −18.02, −41.02, 285 m, desativada, 1961-01-01 a 1975-11-30); `pesquisa/dados/d17/inventario.csv` (1841014 e 1841002); `pesquisa/resultados_d39/admissao_20261222T105857Z.csv` (83490 e 1841014 admitidas, camada A, dentro do Brasil; nenhuma na rede guardada); relevo, CSV com SHA-256 `c23ab2cc…`; municípios, `rotinas/dados/municipios_gaul2015.csv`; lista ISD da NOAA, https://www.ncei.noaa.gov/pub/data/noaa/isd-history.txt (vai de 834880, Itamarandiba, a 834920, Teófilo Otoni, sem 834900); Wikipédia em inglês (Itambacuri) e cidade-brasil.com.br.
- Datas, precipitação: 83490, 4.093 dias, de 02/02/1961 a 31/07/1975; 1841014, 3.651 dias, de 01/02/1961 a 31/07/1975, todos com status 1; 3.503 em comum, 148 só da ANA, 590 só do INMET. De 02/02/1961 a 31/12/1966 (2.159 dias): faltam 228 e 219, 217 em comum (94% dos 230 dias que faltam em algum dos dois). De 1968 a 1971: 127 e 85, nenhum em comum. Em 1967: 93 e 184, 92 em comum. De 1972 a 31/07/1975: 752 e 1.155, 744 em comum; em 1974 nenhuma das duas tem dado.
- Anos com 80% dos dias: 83490, precipitação 1961 a 1966 e 1968 a 1972; 1841014, 1961 a 1966 e 1969 a 1971.
- Distâncias (raio de 6.371,0 km): ponto de hoje ao corrigido, 71,9 km; corrigido ao posto 1841014, 0 km; à cidade (−18,0308; −41,685), 2,2 km. Corrigir só a longitude (−18,02; −41,70) daria um ponto a 0,37 km, na mesma célula da grade; a coordenada inteira foi preferida porque é a de um cadastro e o relevo já foi lido nela.
- Vizinhas no cadastro da admissão até 75 km: 64 do ponto de hoje, nenhuma a até 10 km; 38 do ponto corrigido, uma a até 1 km (1841014) e a seguinte a 24 km (A527).
- Relevo (SRTM 30 m): 279 m no ponto de hoje, 463 m no do posto. Das 626 convencionais, 334 ficam a até 6 m do terreno, 45 passam de 100 m e 28 chegam a 178 m ou mais. O acaso (cerca de 5%) é a fração média de outras estações, de 60 a 85 km de cada convencional, com terreno a até 6 m da altitude dela.
- A região não muda (Sudeste): a estação com estado conhecido mais próxima é de Minas Gerais nos dois pontos (1841008 e 1841014).
- Nenhuma estação do GHCN-Daily traz o número 83490, então a OM-1 e a COD-1 não mudam.
- O BR-DWGD também traz a 83490 em −18,02 e −41,02, com 312 m. A coordenada é a do INMET, provavelmente copiada, e não pesa a favor dela.
- Na nota da AI-1 (nº 323), o 1841014 estava entre os 65 postos a mais de 10 km da convencional mais próxima (83492, a 26,8 km). Com a LON-1 ele passa a ficar a até 1 km da 83490 e sai daquela conta: 64 a mais de 10 km, e os 301 a mais de 1 km viram 300. Os 236 de 1 a 10 km, os dias retirados e a rede guardada da AI-1 não mudam: depois do 1841014, o posto mais perto do ponto corrigido fica a 24 km.
- Cópias não confirmadas: dos 214 postos da ANA operados pelo INMET a até 1 km de uma convencional, 124 deram duplicata, 77 não deram e 13 ficaram inconclusivos (comparação de 11/12, `PAREAMENTOS.csv`).
- Com a coordenada nova, a 83490 e o 1841014 seriam um sítio só pela RG-6 (D39 l.632), e a validação os trata assim pela GD-1; nenhuma está na rede guardada, e o sorteio não se refaz.
- ⚠ O arquivo da admissão traz a coordenada antiga. O ponto corrigido fica no interior de Minas Gerais, então a admissão não muda. O relevo no ponto novo já foi lido, no posto 1841014, mesmo ponto: 463 m.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, o arquivo do INMET, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: gradiente de altitude do concorrente com ajuste pela altitude (GR-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Gradiente de altitude no D39, opção GR-1. Decido: no concorrente do ajuste pela altitude, há um coeficiente por variável e por estrato da LC-1 (ii), o mesmo em todos os dias do estrato. Ele sai de uma regressão por mínimos quadrados, sem pesos, com todos os dias e todas as estações do treino da dobra (VA-1): o valor do dia contra a altitude, a latitude e a longitude, cada um menos a média das estações do estrato com dado naquele dia. Só o coeficiente da altitude é usado: o valor de cada vizinha é levado à altitude do ponto com o coeficiente do estrato do ponto e depois interpolado com o método do autor na variável. O mesmo coeficiente serve à normal da NG-1. Vale na temperatura máxima do ar, na temperatura mínima do ar, na umidade relativa do ar, na velocidade do vento a 2 m e na radiação solar; na precipitação, não. Se a regressão do estrato não tiver solução, usa-se o coeficiente do Brasil. Depois do ajuste, a umidade relativa do ar fica entre 0 e 100%, e a velocidade do vento a 2 m e a radiação solar não ficam abaixo de zero. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** O D39 pede o ajuste pela altitude por região e estação do ano (l.113-116) e o gradiente saído de regressão nas estações da grade, com três candidatos (LC-1 (ii), l.603), usado também na normal das estações (NG-1, l.613) e calculado dentro de cada dobra (VA-1, l.605). Não dizia em que dados a regressão é feita, com quais outras variáveis nem em quais variáveis o ajuste vale.
2. **Literatura (conferida em 22/12).** Stahl et al. (2006), Agric. For. Meteorol. 139 (só o resumo): na Colúmbia Britânica, calcular o gradiente das próprias estações foi melhor nos anos com mais estações altas. Haylock et al. (2008), E-OBS: a altitude entra no ajuste mensal.
3. **Custo declarado da opção.** Não acompanha a mudança de um dia para o outro (inversão, frente fria). A alternativa GR-2 (só altitude) está no ESCOLHA_GRADIENTE_OCORRENCIA.md e não foi a escolhida.
4. **Leituras sem artigo conferido:** comparar cada dia com a própria média; a lista das variáveis do ajuste.
5. **Não conferido:** o texto completo de Stahl; quantas estações há por região e altitude, que só aparece na fase 1.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: ocorrência da precipitação nas duas etapas (PO-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Ocorrência da precipitação no D39, opção PO-1. Decido: nas duas etapas, a probabilidade de ocorrência em cada ponto é a média ponderada de 0 e 1 das estações vizinhas com dado no dia (1 quando o dia passa de 0,5 mm), com as mesmas vizinhas e os mesmos pesos do método do autor na precipitação. Há precipitação quando a probabilidade é maior ou igual ao limiar da LC-1 (iv); senão, o ponto fica com 0 mm. Onde há, a quantidade é interpolada pelo método do autor na precipitação, só com as estações que passaram de 0,5 mm naquele dia. A mesma ocorrência vale para a FA-1. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** O D39 pede, na precipitação, ocorrência e quantidade em duas etapas (l.113-116), com o limiar de ocorrência entre {0,4; 0,5; 0,6} (LC-1 (iv), l.603), também na interpolação da anomalia (FA-1, l.612). Não dizia como a probabilidade é calculada nem o que se faz na segunda etapa.
2. **Literatura (conferida em 22/12).** Thornton et al. (1997), como descrito no livro do meteoland (https://emf-creaf.github.io/meteolandbook/spatialinterpolation.html): a probabilidade é a média ponderada de 0 e 1 das vizinhas (a página escreve o sentido do limiar invertido e não dá o valor; o artigo original não foi aberto). Haylock et al. (2008) usam krigagem indicadora, com dia de precipitação a partir de 0,5 mm e limiar 0,4 por validação cruzada (opção PO-2, não escolhida).
3. **Custo declarado da opção.** Não usa a estrutura espacial estimada dos dados. Como a quantidade usa só as estações que passaram de 0,5 mm, precipitações de até 0,5 mm viram zero.
4. **Leitura sem artigo conferido:** interpolar a quantidade só com as estações com precipitação.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: janela do dia do ERA5-Land e do CHIRPS (JD-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Janela do dia do ERA5-Land e do CHIRPS no D39, opção JD-1. Decido: na precipitação do dia D (de 10 UTC de D−1 a 10 UTC de D), o ERA5-Land é a soma das 24 horas dessa mesma janela (ECMWF/ERA5_LAND/HOURLY, total_precipitation_hourly). Como a imagem de cada hora traz a hora que termina nela, são as imagens de 11:00 UTC de D−1 até 10:00 UTC de D, inclusive. Soma negativa vira zero depois de somar as 24 horas; faltando alguma hora, o dia fica sem ERA5-Land. O CHIRPS é o do dia D−1, com D de 02/01/1981 até a data da última imagem da PS-1. Nas temperaturas máxima e mínima do ar, na umidade relativa do ar, na velocidade do vento a 2 m e na radiação solar, o ERA5-Land é o do dia D de 0 a 24 UTC (ECMWF/ERA5_LAND/DAILY_AGGR). Dia sem o produto fica sem a covariável, nunca preenchido com outro dia, e é contado no relatório. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** A precipitação do dia D vai de 10 UTC de D−1 a 10 UTC de D e as variáveis do ar, de 0 a 24 UTC (D39 l.385-388); o ERA5-Land é covariável da krigagem (LC-1 (v), l.603) e o satélite é o CHIRPS v2 diário do Earth Engine (PS-1, l.614). Não dizia como juntar as horas na janela nem que dia do CHIRPS usar.
2. **Fatos dos produtos (catálogo do Earth Engine, conferido em 22/12).** O ERA5-Land horário tem a precipitação hora a hora; pelo que o catálogo descreve, a imagem de cada hora traz a hora que termina nela (dedução). O diário (DAILY_AGGR) é o total por dia em UTC. O CHIRPS só tem o total diário, em parte estimado.
3. **Custo declarado da opção.** Cerca de 24 vezes mais imagens na soma horária; o CHIRPS fica com 10 horas de diferença em relação à janela. As alternativas JD-2 e JD-3 estão no ESCOLHA_LEITORES_ERA5_CHIRPS.md e não foram as escolhidas.
4. **Não conferido:** o horário em que o dia do CHIRPS começa (lido como 0 a 24 UTC, sem confirmação; as páginas do CHC não foram abertas); quanto custa a soma horária de 1961 a 2025 na fila.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: valor do ERA5-Land e do CHIRPS no ponto (LP-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Valor do ERA5-Land e do CHIRPS no ponto no D39, opção LP-1. Decido: o ERA5-Land é o bruto, sem a calibração do SAB. O ERA5-Land e o CHIRPS são lidos por interpolação bilinear, em todas as variáveis, inclusive na precipitação (nela o motor do SAB usa o pixel mais próximo; aqui a diferença é declarada). Vale igual na estação (na sua coordenada) e no ponto da grade (o centro do pixel de 0,1° do SAB, PQ-1). Contas do ERA5-Land, como no motor V1.7 antes da calibração, salvo a umidade relativa do ar: precipitação em metros × 1000; temperaturas em K − 273,15; radiação solar em J m⁻² ÷ 1.000.000, com o valor 0 tratado como sem dado; velocidade do vento a 2 m = raiz da soma dos quadrados das duas componentes médias do dia a 10 m × 0,748, calculada em cada ponto do ERA5-Land antes da bilinear; umidade relativa do ar = 100 × e°(Td) ÷ e°(T), com a e°(T) da FAO-56, 0,6108 × exp(17,27 T ÷ (T + 237,3)), como na decisão de 21/12 (nº 202), e a temperatura do ar (T) e a do ponto de orvalho (Td) médias do dia já interpoladas, limitada a 0–100%. Onde faltar valor em algum dos quatro pontos vizinhos, vale a média dos que têm valor, com os pesos da bilinear refeitos para somar 1; sem nenhum, vale o ponto do produto com valor mais próximo, com a distância registrada. A posição dos pontos dos dois produtos é conferida no Earth Engine antes da primeira leitura; se não for a esperada (ERA5-Land em múltiplos de 0,1°; bordas do CHIRPS em múltiplos de 0,05°), a rodada para e me mostra. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** O ponto da grade é o centro do pixel de 0,1° (PQ-1, l.625) e as covariáveis valem a 0,1° (l.350). Não dizia qual versão do ERA5-Land nem como ler o valor no ponto. O ERA5-Land é o bruto porque a calibração do SAB usou o BR-DWGD, feito com as mesmas estações, e deixaria a validação boa demais.
2. **Fontes (conferidas em 22/12).** Motor do SAB (`sab-motor`, `05a_motor_sab_v1_7_SIMULACAO.py`: l.799 precipitação sem bilinear; l.800-813 bilinear e umidade); grade do SAB (`pesquisa/sab_v2/d39_teste_bandas.py` l.32). A umidade relativa do ar segue a e°(T) da FAO-56, pela decisão de 21/12 (nº 202); o motor usa uma constante um pouco diferente.
3. **Custo declarado da opção.** A bilinear suaviza um pouco os picos e aumenta um pouco os dias com precipitação fraca; na precipitação, é diferente do motor. A regra para ponto sem valor (litoral) é nova, proposta junto da opção. A alternativa LP-2 (o pixel que contém o ponto) está no ESCOLHA_LEITORES_ERA5_CHIRPS.md e não foi a escolhida.
4. **Não conferido:** a posição exata dos pontos dos dois produtos no Earth Engine (conferida antes da primeira leitura, como diz a decisão).

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: controle da insolação das convencionais (BI-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Controle da insolação das convencionais no D39, opção BI-1. Decido: antes de entrar nos pares da AN-6 e na radiação solar estimada, a insolação do dia passa por dois testes, nesta ordem: (1) valor menor que 0 ou maior que a duração do dia N (FAO-56, eq. 34, na latitude da estação e na data nominal) é reprovado; (2) 20 ou mais valores iguais seguidos são reprovados, como na LR-A, pulando a falta, o valor já reprovado e o 0, que nunca é reprovado por este teste. O dia reprovado fica sem insolação: não entra em par, não gera radiação solar estimada e vai ao REPROVADOS.csv com o motivo. Vale também para a estação guardada. Se a conferência do dia da insolação (AN-6) mostrar que ela não é da data nominal, a rodada para e me mostra. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** As convencionais medem a insolação, e a radiação solar delas é estimada por Angström calibrado contra os piranômetros das automáticas (AN-1, AN-4, AN-6, AN-8, l.584-589). O protocolo não dizia nenhum teste da insolação; hoje ela é lida crua (`leitura_d39.py`).
2. **Literatura (conferida em 22/12).** ECA&D, documento dos algoritmos, seção 4.1 (https://cdn.knmi.nl/system/data_center_publications/files/000/067/636/original/ecad_atbd_copy1.pdf): na insolação diária, só marca valor menor que 0 ou de 24 horas ou mais. FAO-56, eq. 34: a duração do dia N é o máximo possível de sol.
3. **Custo declarado da opção.** Não pega um valor errado mas possível, nem muitos dias seguidos de 0 por aparelho parado. As alternativas BI-2 (mais vizinhas) e BI-3 (só a faixa) estão no ESCOLHA_INSOLACAO_RS.md e não foram as escolhidas.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: ordem do controle da radiação solar das convencionais (OQ-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Ordem do controle da radiação solar das convencionais no D39, opção OQ-1. Decido: (1) o controle de qualidade da Emenda 3 (itens 4 a 9) roda primeiro sem a radiação solar estimada; na radiação solar, só com os piranômetros; (2) com os dias aprovados dos piranômetros e a insolação aprovada, é feita a calibração da AN-6; (3) a radiação solar das convencionais é estimada da insolação aprovada, com os coeficientes da região e do mês (AN-1 e AN-8); (4) a estimada passa pelos testes que a Emenda 3 já fixa para a radiação solar, na ordem da OT-1: faixas do item 5, linha reta do item 7, vizinhas do item 8 e homogeneidade do item 9. As vizinhas seguem a CV-1, sem mudança: primeiro as da mesma rede e, com menos de 3, completam os piranômetros aprovados. O valor marcado para verificação segue a VV-1. Os piranômetros não são julgados de novo, e a calibração não é refeita. A guardada segue a RG-11 e a HG-1: não é vizinha de ninguém e não passa pela homogeneidade. O tamanho mínimo do item 10, na radiação solar das convencionais, é contado depois disso. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** As faixas (l.452-461), a linha reta (l.477-481), as vizinhas (mesma rede primeiro, CV-1) e a homogeneidade (l.493-515) da radiação solar já estavam escritas, e o marcado é verificado pelas vizinhas (VV-1, l.443-451), mas não a ordem em que a radiação solar estimada passa pelo controle (`ROTEIRO_FASE1_D39.md` l.69).
2. **Custo declarado da opção.** A estimativa erra mais que o piranômetro e pode ser reprovada mais vezes; uma etapa a mais; na primeira etapa, mais dias de piranômetro podem ficar sem julgamento. A alternativa OQ-2 (sem vizinhas na estimada, mudando o protocolo) está no ESCOLHA_INSOLACAO_RS.md e não foi a escolhida.
3. **Fontes:** D39 l.443-461, l.477-481, l.493-515, l.584-589, l.634 (RG-11), l.638 (HG-1).
4. **Não conferido:** quantos pares a até 1 km existem por região.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: erros das séries curtas (5-1) (CT-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Erros das séries curtas (5-1) no D39, opção CT-1. Decido: série curta é a estação × variável, fora da rede guardada, com dias aprovados no controle de qualidade, mas sem nenhum ano civil com pelo menos 80% dos dias (l.534-536). Ela não entra na interpolação da grade; como vizinha no controle de qualidade, vale o que já está escrito. Depois da escolha do método, a grade final prevê o valor dela no ponto da estação, nos dias aprovados dela, do mesmo modo que na rede guardada. As métricas do §3, passo 6, saem à parte, só como leitura, por variável, região e período (1961–1990 e 1991–2025), com todos os dias das séries curtas juntos e o número de estações e de dias. Elas não pesam no teste das camadas B e C, na escolha do método (IN-2 e MS-1), na regra do §4 nem no teste do pixel (§5). A estação guardada com série curta continua na rede guardada. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** Para a grade, pelo menos 1 ano civil com 80% dos dias; para a validação, qualquer tamanho com o controle aprovado (l.69-71, l.534-536; nota 5-1, l.755). O protocolo não dizia se os erros dela pesam na decisão (IH-1, l.611; §4, l.286-297) ou só são mostrados.
2. **Literatura (22/12).** Nas buscas, não se achou regra para o tamanho mínimo de uma estação de teste; dois conjuntos em grade abertos não põem mínimo (https://essd.copernicus.org/articles/13/435/2021/essd-13-435-2021.xml; https://repositorio.aemet.es/bitstream/20.500.11765/12685/1/Merino%20et%20al_IJC_2021.pdf).
3. **Custo declarado da opção.** Onde há poucas estações (Norte, Centro-Oeste), essa informação não pesa. Prever a série curta com a grade final no ponto da estação é proposta junto da opção. As alternativas CT-2 e CT-3 estão no ESCOLHA_SERIES_CURTAS.md e não foram as escolhidas. ⚠ Dias de 2026 ficam para a gravação de 2026.
4. **Não conferido:** quantas séries curtas existem por região (a fase 1 não rodou).

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: homogeneidade da precipitação com o satélite (IN-8) (SH-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Homogeneidade da precipitação com o satélite (IN-8) no D39, opção SH-1. Decido: se o satélite (CHIRPS) passar pela MS-1, a mudança de método em 1981 é testada antes de ele entrar na grade. Em cada estação da grade, de 1961 a 2025, a série é a mensal do logaritmo da razão entre a precipitação prevista na validação cruzada de fora e a medida. Ela é feita duas vezes: (a) com o método sem satélite até 31/12/1980 e o método com CHIRPS de 01/01/1981 em diante; (b) com o método sem satélite no período inteiro. O método sem satélite é o que iria para a grade sem o CHIRPS (4-A), ou a referência, se nenhum concorrente passou. As duas contas usam os mesmos meses: válidos, sem 0 mm na medida nem nas duas previsões e sem os marcados pela VZ-1. Entram as estações com pelo menos 72 desses meses até dezembro de 1980 e pelo menos 72 de janeiro de 1981 em diante. Os testes são os do item 9 (Pettitt e SNHT, α = 0,01, n efetivo, segmentação binária). Como esta série não usa vizinhas, a confirmação por outra combinação de vizinhas ou pelo metadado não se aplica: há quebra em 1981 quando os dois testes concordam a até 12 meses e a data média fica a até 12 meses de janeiro de 1981. O satélite não entra se as estações com quebra em 1981 forem significativamente mais numerosas em (a) do que em (b) (teste exato de McNemar nas mesmas estações, unilateral, p < 0,05, no Brasil, fora da família de Holm da HF-1). Se nenhuma estação puder ser testada, ele também não entra. Quando ele não entra, fica o método sem satélite no período inteiro. As contagens são publicadas por região, com o número de estações testadas. Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** O satélite só entra se melhorar com significância (MS-1, l.843-844; IN-8, l.601), e, como antes de 1981 o método é outro, a homogeneidade é testada (l.177-184; PS-1, l.614), com Pettitt e SNHT, α = 0,01 (item 9, l.515) e 72 meses válidos de cada lado (l.523). O protocolo não dizia em que série o degrau é testado nem o que acontece se houver.
2. **Literatura (22/12).** O teste de McNemar compara duas condições nas mesmas estações, contando só as que mudam de resultado (https://cran.r-project.org/web/packages/exact2x2/vignettes/exactMcNemar.pdf). Não se achou regra publicada para aceitar ou recusar satélite pelo degrau: a regra é proposta do projeto.
3. **Custo declarado da opção.** Um teste a mais; com 4 ou menos estações que mudam de resultado, nunca barra (o menor p é 0,0625; com 5, 0,031); supõe estações independentes, e vizinhas parecidas podem barrar o satélite por acaso; não achar degrau não prova que ele não existe. Só o p < 0,05 do McNemar é número novo; 72 meses, 12 meses e α = 0,01 já são do item 9. ⚠ O fim de 2026 fica para a gravação de 2026.
4. **Fontes:** D39 l.177-184, l.515, l.523, l.601, l.614, l.615 (VZ-1), l.843-844, l.880-881 (4-A). A alternativa SH-2 (só avisar) está no ESCOLHA_SATELITE_HOMOGENEIDADE.md e não foi a escolhida. ⚠ Pela JD-1, o dia 01/01/1981 não tem CHIRPS; o que o método com CHIRPS faz em dia sem o produto fica a resolver no código, sem decisão aqui.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: velocidade do vento a 2 m do BR-DWGD no §4 (VD-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Velocidade do vento do BR-DWGD no §4 do D39, opção VD-1. Decido: na comparação da grade própria com o BR-DWGD (§4) e no teste do pixel (§5), a velocidade do vento a 2 m do BR-DWGD entra já com os 3 degraus do D38 §4.4 (Centro-Oeste 2000-10, Sul 1969-10 e Sul 2006-01), com a correção do D10 §7, como ela seria entregue onde o BR-DWGD fica de reserva. Os valores são lidos pela BRD-1, a conferência de ±0,01 é feita antes dos degraus, e os degraus entram depois dela. O mesmo valor é o comparado e o montado no SAB_V2. Os 2 degraus do §4.3 ficam sem correção, com aviso, como já está no D38 (l.713-716). A decisão 1b não muda: os degraus só são entregues onde o BR-DWGD fica de reserva. Pode, num commit só no validacoes-2, depois do da BRD-1, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** A correção de 3 degraus do vento onde o BR-DWGD fica de reserva estava decidida (D38 §4.4, l.116-117; decisão 1b); o protocolo não dizia se, na comparação do §4, o vento do BR-DWGD já leva a correção.
2. **Os degraus em número (diferença antes → depois):** Centro-Oeste 2000-10, +10,3% → +7,2%; Sul 1969-10, +9,0% → +2,6%; Sul 2006-01, +14,7% → +1,6% (D10, `resultados_d10/ETAPA2.md` l.154-157; o valor em m/s não está no resumo).
3. **Custo declarado da opção.** Os degraus foram escolhidos por melhorarem contra estações já vistas; isso pode favorecer o BR-DWGD, e assim fica mais difícil a grade própria passar. A alternativa VD-2 (sem os degraus) está no ESCOLHA_VENTO_BRDWGD.md e não foi a escolhida. A BRD-1 já está gravada (nº 320). [nota de 24/12/2026, nº 431: o arquivo ESCOLHA_VENTO_BRDWGD.md não está no repositório nem no histórico do git.]
4. **Fontes:** D38 §4.3-4.4 (l.110-117) e l.713-716; nota 1b (`SAB_V2_DECISOES`, 13/12); D10 §7.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: evapotranspiração de referência nos pixels com o BR-DWGD (ET-1)
**Autorização do responsável** (23/12/2026, 04:33:25 UTC, 01h33 de Brasília): "Evapotranspiração de referência nos pixels com o BR-DWGD no D39, opção ET-1. Decido: onde o pixel ficar com o BR-DWGD na evapotranspiração de referência, o valor é recalculado pela FAO-56, com a mesma equação da grade própria, sempre das variáveis do BR-DWGD naquele pixel e dia (temperatura máxima e mínima do ar, umidade relativa do ar, radiação solar e velocidade do vento a 2 m com os 3 degraus do D38 §4.4), mesmo que outra variável entregue naquele pixel seja da grade própria. Os degraus entram aqui só nesta conta; na velocidade do vento a 2 m entregue segue a decisão 1b. O mesmo valor é o comparado no §4 e no teste do pixel e o montado no SAB_V2. O SAB_V2 leva o aviso de que, onde as fontes se misturam no pixel, a conta refeita com as variáveis entregues pode não dar o valor entregue. Pode, num commit só no validacoes-2, depois do da BRD-1, com revisão do decisor-sab antes e conferência no GitHub: gravar isto em nota datada no fim do PROTOCOLO_D39 e registrar no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Só texto: sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **O que estava em aberto.** Na grade própria, a evapotranspiração de referência e o déficit de pressão de vapor são calculados pela FAO-56 (l.28-29); na BRD-1, o déficit de pressão de vapor desses pixels é recalculado pela FAO-56; a pressão de vapor de saturação é a da FAO-56 em tudo (nº 202). Faltava dizer qual evapotranspiração de referência vai nos pixels com o BR-DWGD.
2. **Custo declarado da opção.** Difere do valor publicado pelo autor, sobretudo onde entram os degraus do vento (Centro-Oeste e Sul); o tamanho da diferença ainda não foi medido. Cada variável pode ficar com uma fonte diferente no mesmo pixel: a conta usa sempre as variáveis do BR-DWGD, e usar as entregues foi descartado porque daria um valor que ninguém comparou. A alternativa ET-2 (manter a do autor) está no ESCOLHA_ETO_BRDWGD.md e não foi a escolhida.
3. **Fontes:** D39 l.28-29; D38 §4.4; decisão nº 202 (21/12); BRD-1 (22/12, 23:37:25 UTC, nº 320).

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: listas do CHIRPS na VZ-1 (global e extra; coordenadas arredondadas), decidido pela recomendação
**Autorização do responsável** (23/12/2026, 04:55:37 UTC, 01h55 de Brasília): "Exceção à minha regra do "pode", só para a fila de 23/12. Pode: quando algo esperar uma escolha minha, inclusive as que ainda faltam, aplique a opção recomendada, com base na literatura ou na estatística e revisão do decisor-sab, e siga. [...] Marque cada item como "decidido pela recomendação" e liste tudo para eu revisar, primeiro o que mexe no controle de qualidade. Continua valendo: com ❌ do decisor-sab não grave; [...] sem dado real, sem fila, sem Earth Engine, [...] e isto não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. **Decidido pela recomendação; ele pode trocar antes da rodada.**

1. **O que estava em aberto** (ficha da VZ-1, `pesquisa/resultados_d39/FONTES.md` §10): o uso das listas global e extra juntas e a precisão das coordenadas das listas.
2. **Listas (LG-1):** a lista de um mês é a união das listas `global.stationsUsed` e `extra.stationsUsed` daquele mês (onde não há extra, só a global). As duas são estações que o CHIRPS usou. Mês sem a global legível conta como sem lista (marcado, como a VZ-1 já diz).
3. **Coordenadas arredondadas (VP-2):** uma estação × mês é marcada se estiver a até 1 km de uma localização da lista (regra de hoje) **ou** dentro da célula de arredondamento dela: diferença de latitude e diferença de longitude, cada uma, até h. As coordenadas são antes arredondadas a 4 casas, e zeros à direita não contam. d é o número de casas da coordenada que tiver **mais** casas, porque as duas vêm, em geral, do mesmo arredondamento. (a) d ≤ 1: h = 0,5 × 10^-d grau. (b) d ≥ 2 e as duas coordenadas compatíveis com minuto inteiro (a até 0,0001° de um múltiplo de 1/60° ou, se for maior, a até meia unidade da última casa, 0,5 × 10^-d grau): h = 1/120 de grau (meio minuto) mais 0,5 × 10^-d grau, porque o minuto foi arredondado de novo ao ser escrito com d casas. (c) Nos outros casos vale só o 1 km, que já contém a célula de d casas.
4. **Base (estatística):** o arredondamento erra até meia unidade em cada coordenada. Com 1 casa são até cerca de 5,6 km por eixo e 7,9 km na diagonal; em minutos inteiros, 0,93 km e 1,31 km (com 2 casas, até cerca de 1,5 km e 2,1 km, somado o segundo arredondamento). Nos dois casos a regra de 1 km pode deixar passar a própria estação, favorecendo o CHIRPS na comparação (o risco que a VZ-1 existe para evitar). Conferido na lista global de 01/2020 (Drive, só leitura): das 417 localizações na janela do SAB (33,8°S a 5,3°N; 74,0°O a 28,8°O), 50 têm 1 casa, 38 têm 2 e 329 têm 3 ou mais, pela coordenada com mais casas; 270 são compatíveis com minuto inteiro nas duas pelo critério do item 3 (236 a até 0,0001° e mais 34 escritas com 2 ou 3 casas). A lista extra do mesmo mês tem 6 na janela, todas com 3 ou mais.
5. **Custo:** pode marcar estações vizinhas que o CHIRPS não usou (perde estação × mês; não favorece o CHIRPS). Uma coordenada exata que termine em zeros, ou que caia em minuto inteiro, conta como arredondada. Coordenada truncada, e não arredondada, pode errar o dobro e não fica toda coberta. O arredondamento do cadastro das nossas estações também não é tratado. Só foi conferido um mês. Com 2 casas, muitas coordenadas são compatíveis com minuto inteiro por acaso e também são marcadas.
6. **Código:** a VZ-1 está em `satelite_d39.marcados_chirps` (≤ 1 km); a união das listas e a célula de arredondamento precisam estar no código, com teste e "pode" dele, antes do primeiro disparo com o satélite.

**Não muda:** as linhas acima desta nota, a PS-1, o período, os testes, a lista congelada, as margens, as sementes, o sorteio gravado e o código. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: nota (c) de 16/12, como descrever o BR-DWGD no SAB_V2 e o valor de `fonte`, decidido pela recomendação
**Autorização do responsável** (23/12/2026, 04:55:37 UTC, 01h55 de Brasília): a mesma exceção da nota anterior ("quando algo esperar uma escolha minha, inclusive as que ainda faltam, aplique a opção recomendada [...] e siga").

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. **Decidido pela recomendação; ele pode trocar antes da gravação.**

1. **O que estava em aberto** (`registro/PASSAGEM_2026-12-21_NOITE.md` l.68, nota (c)): a redação de onde fica o BR-DWGD e o valor de `fonte` nesses pontos, antes de gravar. Já estava decidido, e não muda: `fonte` é uma por dia, com os valores do D37 l.176, e vale para as 8 bandas da grade (FD-1, 16/12 ~16h05); os pontos pendentes do D39 §5 entram provisórios, com aviso (16/12 ~07h53), listados em `PONTOS_PENDENTES_AAAA.csv`, com o SHA-256 em `sha256_pendentes` (PP-2).
2. **Redação:** onde o SAB_V2 entrega o BR-DWGD, o texto da ficha, do dicionário e do aviso é "BR-DWGD como está, com aviso" (D38, emenda de desvio, item 5; decisão 1a de 13/12), com três exceções já decididas, ditas no texto: velocidade do vento a 2 m, "com os 3 degraus" (D38 §4.4; decisão 1b; VD-1); déficit de pressão de vapor, "recalculado pela FAO-56" (BRD-1); evapotranspiração de referência, "recalculada pela FAO-56 com as variáveis do BR-DWGD" (ET-1). A palavra "calibrado" não se usa para o BR-DWGD.
3. **`fonte`:** nos dias de 1961 a 2025, `definitiva`, sem valor novo. Leitura declarada: vale para as 8 bandas da grade e para os pixels fora dos pontos pendentes; nos pendentes, o BR-DWGD segue provisório, com aviso, e quem os identifica é a lista da PP-2. As 8 bandas de solo, água e superfície seguem do ERA5-Land calibrado, dito na ficha.
4. **Fica em aberto:** o valor de `versao` (um rótulo que não está em nenhuma regra gravada; não é inventado aqui) — escolha dele antes do "pode gravar".

**Não muda:** as linhas acima desta nota, o D37, o D38, o código, os testes, a lista congelada, as margens e as sementes. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: homogeneidade que alterna (item 9), opção LA-3
**Autorização do responsável** (23/12/2026, 10:33:19 UTC, 07h33 de Brasília): "3. Homogeneidade que alterna (item 9), opção LA-3. Decido: quando a lista das estações com quebra confirmada repete uma lista de uma volta anterior que não é a última, o laço para; a estação com quebra confirmada em todas as voltas que se repetem, com a mesma data, é reprovada como hoje; a que tem quebra só em algumas, ou com data diferente, não perde nenhum dia e leva o aviso "homogeneidade não concluída"; se as 10 voltas acabarem sem repetir e sem estabilizar, a estação com quebra na última volta também não perde nenhum dia e leva o mesmo aviso; o quadro conta essas estações por variável e região; onde o laço para com duas listas seguidas iguais, nada muda. Primeiro, nota datada no fim do PROTOCOLO_D39, dizendo que a alternância apareceu com 5, 6 e 7 estações inventadas; no mesmo commit, o código no qc_d39.py e no qc_rs_estimada_d39.py, com casos novos nos testes deles e no do qc_volume_d39.py, sem mudar o que os casos de hoje cobram, e nota de correção do registro nº 351."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; o que se conhecia veio só de estações inventadas.

- **O que apareceu:** com 5, 6 e 7 estações inventadas, a lista das excluídas alterna entre uma lista com quebras e a lista vazia; depois de 10 voltas, nada era reprovado e nada era avisado. Também apareceu com 40 estações inventadas (caso B3 do `teste_qc_d39_escala.py`), entre listas não vazias: o laço antigo reprovava pela lista da 10ª volta. Com a LA-3, são 7.686 dias reprovados a menos na precipitação e 4 estações passam a aviso; o resto das marcas é igual. Por isso o B3, que compara com o commit 213de8e, deixa de dar igual; esse teste não foi mudado e a adaptação espera o responsável.
- **Regra:** a da autorização acima. Vale para as seis variáveis do item 9 e para a radiação solar estimada das convencionais (OQ-1, passo 4).
- **Leituras declaradas (⚠), para rever:** (1) "a mesma data" é a da última quebra confirmada, que é a que decide os dias reprovados; (2) "as voltas que se repetem" são as voltas depois da primeira vez da lista repetida, até a volta em que ela se repete, inclusive (o ciclo); a primeira vez não conta, porque pode ter saído de outra lista de excluídas; a estação que só teve quebra antes delas não leva nada; (3) o aviso é um só por estação e variável, sobre o período da série que sobrou do controle; (4) a contagem no quadro, por variável e região, vem com o código do quadro.
- **Teste:** o `teste_qc_d39.py` ganhou o caso LA-1 e a conferência do laço (LA-laço), sem mudar o que os casos de antes cobram; passa a 53 casos, com SHA-256 `740a047024dbf422d9ba26dc60f2dc9b7252bb6e983d936a62a889bbd8852372` (item 12 da emenda dos limites: o SHA muda por nota datada). O `teste_qc_rs_estimada_d39.py` e o `teste_qc_volume_d39.py` também ganharam casos.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz e no SHA-256 do `teste_qc_d39.py`, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: métricas do teste das camadas B e C e leitura sem a correção da data, decidido pela recomendação
**Autorização do responsável** (23/12/2026, 12:26 UTC, 09h26 de Brasília): "4. Peça 4: alimentar o teste das camadas B e C e a leitura sem a correção da data nas guardadas (17-A, só leitura), usando a marca do item 2, inclusive na homogeneidade da radiação solar estimada." e "Quando algo esperar uma escolha minha, aplique a opção recomendada, com base na literatura ou na estatística e revisão do decisor-sab; se ela completar o protocolo, grave antes a nota datada no fim dele."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. **Decidido pela recomendação; o responsável pode trocar antes da rodada.**

1. **Estações previstas:** na validação cruzada, só as da camada A que estão na grade, as mesmas nas duas grades; na rede guardada, todas as guardadas, com qualquer tamanho de série (l.71; 5-1; CT-1).
2. **Métricas:** por estação, na série inteira de 1961–2025, só nos dias previstos pelas duas grades, sem mínimo de dias (como a IH-1). A métrica que não puder ser calculada numa estação fica sem valor ali. Custo declarado: a estação com poucos dias pesa igual às outras.
3. **Leitura sem a correção da data (17-A):** o controle de qualidade é refeito com as guardadas sem a correção, e só as marcas delas valem nessa leitura. Sai só na rede guardada, ao lado, e não pesa na decisão.

**Não muda:** as linhas acima desta nota, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota de 23/12/2026 (nº 360; 15:45 UTC, 12h45 de Brasília): camada e clima de cada estação no teste das camadas B e C

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. **Decidido pelo responsável** (mensagem de 23/12/2026, 12h45 de Brasília).

1. **Clima:** "o clima da estação é o do pixel do mapa de aridez do D35 (pesquisa/cascata/estratos.py) que contém a coordenada dela; se esse pixel não tem valor ou a estação cai fora do mapa, vale o pixel com valor mais próximo (haversine, raio de 6.371,0 km), sem limite de distância, e a estação sai numa lista com a distância em km."
2. **Camada:** "A camada de cada estação é a já gravada em pesquisa/resultados_d39/admissao_20261222T105857Z.csv, com o SHA-256 conferido; estação sem camada para a rodada." (SHA-256 `b8be5a238fb09855e822aaecf959ba809c3071f0ea63b575da17e56a844d6cbe`.)

Leituras do código (⚠, para o responsável rever antes da rodada): a coordenada é a do cadastro da leitura; a estação sem coordenada fica sem clima, e o programa para nela; a distância vai até o centro do pixel; no empate, vale o primeiro pixel na ordem de linha e coluna. Código: `pesquisa/sab_v2/climas_d39.py`. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: interpolação da anomalia sobre a normal (ES-1, KN-1, AL-1, LF-1, VN-1 e OA-1; nº 361)
**Autorização do responsável** (23/12/2026, 18:18 UTC, 15h18 de Brasília): "Concorrente da anomalia do D39. Decido:
(1) ES-1: em cada dobra de fora, o estrato do gradiente, a combinação da krigagem e o limiar de ocorrência são os que os concorrentes do ajuste pela altitude, da krigagem e das duas etapas escolheram por dentro naquela mesma dobra; neste concorrente a validação de dentro escolhe só entre os dois candidatos da LC-1 (iii), o método do autor e a krigagem. Na grade, valem os candidatos da grade de cada um.
(2) KN-1: na krigagem da normal, a normal de cada estação é levada à altitude do ponto com o coeficiente da GR-1 (na precipitação, sem gradiente) e interpolada por krigagem ordinária, sem covariável, com o mesmo modelo e o mesmo número de vizinhas da krigagem escolhida e com variograma próprio, por variável, mês do calendário e dobra, pela conta da VG-1.
(3) AL-1: a estação sem normal (NA-1 ou MD-1) não é vizinha neste concorrente, mas é prevista e conta no erro; a normal da estação prevista nunca é usada.
(4) LF-1: os limites valem no valor final e são contados: umidade relativa do ar de 0 a 100%; precipitação, velocidade do vento a 2 m e radiação solar não abaixo de zero.
Pode, num commit só no validacoes-2, com teste antes, revisão do decisor-sab e conferência no GitHub: nota datada no fim do PROTOCOLO_D39 com estas quatro regras; o código da interpolação da anomalia na validação cruzada e na grade, pela LC-1 (iii), NG-1, MD-1, NA-1, FA-1, GR-1 e PO-1; a ligação no programa_fase1_d39.py; e registro no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. O que ainda não estiver fixado vem para eu decidir, sem valor inventado. Só dados sintéticos, sem mudar os módulos da lista da QV-4, sem fila, sem Earth Engine, sem apagar, nada na main. Com algum ❌ do decisor-sab, não gravar e me mostrar. Não é o meu "pode gravar" do V2."

**Segunda autorização** (23/12/2026, 18:45 UTC, 15h45 de Brasília): "Exceção à minha regra de um "pode" por ação, só para esta fila do concorrente da anomalia do D39 (nº 361). Faça em cascata, sem me perguntar entre os passos:
(1) Decisão VN-1: na KN-1, o variograma da normal é um só por variável, mês do calendário e dobra, feito com as normais das estações do treino da dobra niveladas pelo coeficiente único do Brasil da GR-1 naquela dobra, sem refazer por estação prevista, qualquer que seja o estrato do gradiente. As normais das vizinhas continuam levadas à altitude do ponto com o coeficiente do estrato do ponto. Na precipitação, sem gradiente.
(2) Decisão OA-1: a ocorrência é a mesma da PO-1, com todas as estações vizinhas com dado no dia, tenham normal ou não. A AL-1 vale só na normal e na anomalia ou razão.
(3) Correção, com teste antes de cada item: (a) na grade, a normal do pixel e o variograma dela usam todas as estações da grade com normal no mês do calendário, mesmo sem dado naquele mês e ano; (b) o variograma da normal pela VN-1; (c) a combinação da krigagem usada pela anomalia é a do concorrente de nome "krigagem", nunca a do satélite; (d) a ocorrência pela OA-1; (e) as normais da grade calculadas uma vez só, com a mesma saída; (f) declarar no cabeçalho que a estação do mesmo sítio em outra dobra entra no variograma.
(4) Revisão do decisor-sab. Se houver ❌ que seja só erro de código ou de registro, corrija com teste e peça nova revisão, no máximo duas vezes. Se um ❌ pedir decisão minha, ou sobrar depois das duas vezes, não grave e me mostre.
(5) Sem nenhum ❌, grave num commit só no validacoes-2, com conferência no GitHub: código e testes do nº 361, nota datada no fim do PROTOCOLO_D39 com as quatro regras e estas duas decisões, e registro no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI.
No fim, um relatório só. Só dados sintéticos, sem mudar os módulos da lista da QV-4, sem fila, sem Earth Engine, sem apagar, nada na main. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **Regras:** ES-1, KN-1, AL-1 e LF-1 (primeira autorização) e VN-1 e OA-1 (segunda), com o texto do responsável acima.
2. **Código.** pesquisa/sab_v2/anomalia_d39.py (validação cruzada), grade_d39.py (grade) e programa_fase1_d39.py (a anomalia roda depois da krigagem, do gradiente e das duas etapas). Teste antes: teste_anomalia_d39.py.
3. **Antes do commit,** a revisão do decisor-sab achou quatro erros no primeiro código (normal da grade sem as estações sem dado no mês; variograma da normal refeito por estação; combinação do satélite no lugar da krigagem; choque entre AL-1 e PO-1 na ocorrência), corrigidos pela segunda autorização.
4. **Leituras sem artigo conferido:** as do cabeçalho do anomalia_d39.py.
5. **Custo:** nenhuma das seis opções tem artigo conferido no repositório.

**Não muda:** as linhas acima desta nota, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota de 23/12/2026 (nº 363): duplicata entre camadas no teste das camadas B e C (DC-1)

Decisão do responsável em 23/12/2026, 19:18 UTC (16h18 de Brasília), item (1) da fila de código: "Duplicata entre camadas, opção DC-1: só no teste das camadas B e C, quando uma estação da camada A e outra da B ou C forem duplicatas, fica a da camada A, mesmo com menos dias; o número de casos sai no quadro; fora desse teste a DF-1 fica como está." Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou.

1. **Regra (DC-1).** Vale só na rodada do teste das camadas, para todo par decidido como duplicata com um lado na camada A e o outro na B ou C: fica a série da camada A e sai a outra, qualquer que seja a regra que decidiria o par fora do teste (por exemplo, DF-1, DA5-1, (1-1), a da fonte original ou "A_DECIDIR"). Os pares A com A, B com B, B com C e C com C não mudam.
2. **Contagem.** O quadro das camadas traz os pares A com B ou C duplicados, quantos a DC-1 mudou e a lista deles.
3. **Código.** pesquisa/sab_v2/duplicatas_camadas_d39.py (novo), encadeamento_volume_d39.py e programa_fase1_d39.py. A etapa das duplicatas (duplicatas_d39.py e duplicatas_volume_d39.py, da lista da QV-4) não muda. Teste antes: teste_duplicatas_camadas_d39.py.

**Não muda:** as linhas acima desta nota, salvo, só no teste das camadas e só no ponto que ela diz, a DF-1, as outras regras da fonte original (item 3 da Emenda 3) e a OD-2, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota de 23/12/2026 (nº 369): pixel do Brasil e região do pixel na grade diária (MB-1 e RX-1), decidido pela recomendação (rever)

Autorização do responsável em 23/12/2026, 21:27:51 UTC (18h27 de Brasília), no modo automático (texto inteiro no topo do registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos [...] que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." Ele não escolheu estes dois pontos um a um. Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 e a grade não rodaram; nenhum resultado que esta nota afeta foi visto.

1. **MB-1 (pixel do Brasil).** O pixel de 0,1° entra na grade própria quando o centro dele (PQ-1) está dentro da malha BR_Pais_2024 do IBGE (FONTES.md §7) e ele pertence ao maior conjunto de pixels ligados, inclusive na diagonal: é a grade continental da l.533. As ilhas que não encostam nele saem. Saem contados os pixels tirados e a diferença para a máscara do SAB_V1, dos dois lados. Opções não seguidas: a máscara do SAB_V1; a união das duas.
2. **RX-1 (região do pixel).** O pixel não tem UF; a região dele é a da estação com UF mais próxima, pela haversine, como a RE-1 já faz com a estação sem UF. Opções não seguidas: o município de centro mais próximo; a malha de UF do IBGE.
3. **O que muda.** MB-1: quais pixels da borda e do litoral têm grade própria. RX-1: só os pixels perto da divisa entre regiões, e só se o método escolhido tiver ajuste por região. Nenhuma das duas muda a validação nem a escolha do método.
4. **Código.** pesquisa/sab_v2/mascara_d39.py e grade_meses_d39.py.

**Não muda:** as linhas acima desta nota, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota de 23/12/2026 (nº 370): leitura do BR-DWGD, os degraus do vento e os pixels sem BR-DWGD (BR-1 a BR-5), decidido pela recomendação (rever)

Autorização do responsável em 23/12/2026, 21:27:51 UTC (18h27 de Brasília), no modo automático (texto inteiro no topo do registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos [...] que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." Ele não escolheu estes pontos um a um. Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **BR-1 (valor só de um lado, na BRD-1).** No pixel que tem BR-DWGD (classe A da SAB_MASCARA_QUALIDADE), o dia em que só o SAB_V1 ou só a coleção do autor tem o valor não tem diferença a medir: é contado, sai vazio e não para a rodada. O dia sem a imagem de um dos dois é contado à parte. Opção não seguida: parar a rodada.
2. **BR-2 (ajustes dos degraus, na VD-1).** A correção do D10 §7 é a gravada em `pesquisa/resultados_d10/etapa2_correcao_cv.csv` (SHA-256 `0dafde2d549623ae01ce0b65638bc126603f2490dee66d09b391257da6d10818`): 12 ajustes em logaritmo natural, um por mês do calendário; valor corrigido = valor × exp(−ajuste), do mês da data em diante. ⚠ Foram calibrados com metade das estações, a outra metade conferiu. Opção não seguida: recalibrar com todas.
3. **BR-3 (Sul desde 01/2006).** Os ajustes de 10/1969 e de 01/2006 se somam, porque cada um é relativo ao nível logo antes da sua data. ⚠ A soma chega a −25% em agosto e não foi validada em conjunto. Opção não seguida: só o último.
4. **BR-4 (pixels sem BR-DWGD).** Nas classes C e fora da máscara, o valor do SAB_V1 é o ERA5-Land calibrado, e não o BR-DWGD: o BR-DWGD ali é vazio, no quadro e no teste do pixel.
5. **BR-5 (pixel do Brasil sem BR-DWGD).** Fica com a grade própria, com o aviso "sem verificação própria" (l.297-298), também onde a célula tiver veto e houver estação de teste, porque não há BR-DWGD para comparar nem para ficar de reserva.
6. **Não fixado, a decidir antes da montagem:** o que as 8 bandas da grade entregam nos pixels fora da MB-1.
7. **Código.** pesquisa/sab_v2/brdwgd_d39.py. Teste antes: teste_brdwgd_d39.py.

**Não muda:** as linhas acima desta nota, a BRD-1, a VD-1 e a ET-1, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: leituras do quadro final contra o BR-DWGD (QF-1 a QF-8)
**Autorização do responsável:** o modo automático de 23/12/2026 (21:27:51 UTC, 18h27 de Brasília; texto inteiro no `registro/SAB_V2_DECISOES.md`, nº 369): nos pontos "que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"". **Todas as escolhas abaixo levam essa marca: decidido pela recomendação (rever).**

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: nenhum resultado que esta nota afeta foi visto (a fase 1 do D39 não rodou e não existe nenhuma comparação da grade própria com o BR-DWGD). O §4, o §5, a PER-A, a HOLM-1, a PP1, a PP-10, a DG-2, a VZ-1, a 17-A, a VD-1 e a ET-1 valem como estão escritos; esta nota só fecha o que o código do quadro precisou e o texto não dizia.

1. **QF-1 (quem decide):** as estações da validação cruzada por blocos e as da rede guardada decidem juntas (Emenda da unidade do ponto, item 2). A cruzada por blocos sozinha, a rede guardada sozinha, a cruzada com uma estação de fora e a guardada sem a correção da data (17-A) saem ao lado, só como leitura. Enquanto não houver verdade independente ligada, o quadro sai com o aviso "sem verdade independente". ⚠ A cruzada por blocos também escolheu o método, e por isso sai um pouco otimista para a grade própria; a guardada ao lado é a conferência.
2. **QF-2 (mínimo por pixel):** o pixel entra nos estratos da célula com pelo menos 365 dias distintos com os três valores no período, o mínimo por unidade do código do D37 (`d37_aprovacao.py`, l.883; está só no código, e não no texto daquele protocolo). A l.71 aceita qualquer tamanho na validação: a estação com menos dias segue nas contagens, e os pixels que ficam fora da célula saem contados. ⚠ O teste das camadas não tem esse mínimo (l.1404). O teste do próprio pixel segue a PP-10.
3. **QF-3 (métricas):** as seis da tabela do §4 (|viés| %, r, KGE, NSE, MAE e RMSE), a principal é o |viés| em %, também nas temperaturas, como no teste das camadas; veto em qualquer uma das seis conta. As métricas saem dos pares juntos do pixel, e a célula compara as medianas entre os pixels.
4. **QF-4 (piora do |viés| acima da margem sem certeza):** piora estimada do |viés| acima da margem, com o IC cruzando o zero, não cumpre a linha 2 da tabela do §4: a célula vai ao tratamento individual (§5), como no D38, §1.1, item 6, e só o pixel com veto próprio iria ao BR-DWGD. Nas outras cinco métricas é só aviso. A estimativa do lado ruim, mas dentro da margem, entra com aviso, porque a tabela do §4 (l.129) diz isso, embora o D38, §1.1, item 6, mandasse tratar. Opção não seguida: entrar com aviso nos dois casos.
5. **QF-5 (onde o pixel é testado):** nos pixels cuja região, cujo clima ou cujo Brasil vá ao tratamento individual naquela variável e período (veto, ou o caso da QF-4). Região com menos de 10 unidades segue o clima, e clima com menos de 10, o Brasil (D38, §1.1, item 5).
6. **QF-6 (déficit de pressão de vapor e evapotranspiração de referência):** o medido e o previsto na estação saem pela mesma conta da grade (FAO-56), das variáveis da própria estação, só nos dias em que todas existem; a evapotranspiração de referência usa a altitude da estação, e não a do pixel, e a estação sem altitude não entra nela.
7. **QF-7 (estações marcadas do CHIRPS):** se o satélite entrar na grade, a VZ-1(b) vale para todas as estações de teste do quadro, também as da validação cruzada; a contagem sai por conjunto. Sem isso, o CHIRPS que já usou a estação favoreceria a grade própria. ⚠ Custo: perde estação × mês desde 1981.
8. **QF-8 (teste do pixel):** a reamostragem usa todos os anos civis com par; os 80% dos dias só contam para o mínimo de 10 anos da PP-10. O veto em qualquer das seis métricas manda o pixel ao BR-DWGD, com aviso e pendente. A contagem "ficam no BR-DWGD" é provisória: vem antes dos passos 1 a 4 do §5, que são do responsável.
9. **Código e teste.** pesquisa/sab_v2/quadro_d39.py (parte P12 do programa), com teste_quadro_d39.py; as margens × 0,5 e × 2 (D38, §1.2) e os blocos de 1° e 4° saem ao lado, só como informação.

- ⚠ Custo declarado: o BR-DWGD foi feito com muitas das estações do teste, e a grade própria é prevista sem a estação; a comparação favorece o BR-DWGD.

**Não muda:** as linhas acima desta nota, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Emenda de 23/12/2026: dia da ANA convencional sem status (SB-1; muda a escolha 7, l.482)

Escolha do responsável em 22/12/2026, 22:18:31 UTC (19h18 de Brasília): "Aceitar, com aviso", em resposta à pergunta "O que fazer com os dias de chuva da ANA sem status?", com três opções: aceitar com aviso, deixar de fora ou usar só na comparação. "Pode" da gravação: 22/12/2026, 22:24:37 UTC (19h24 de Brasília), "Gravar a regra e o código", em resposta a "Devo gravar a regra e o código dos dias da ANA sem status?", com o texto desta emenda em anexo. Confirmação e "pode" de hoje: 23/12/2026, 19:53:46 UTC (16h53 de Brasília): "SB-1. Confirmo a escolha "Aceitar, com aviso". Pode, no validacoes-2, em dois commits (primeiro a emenda no protocolo, depois o código), com teste antes, revisão do decisor-sab antes de cada um e conferência no GitHub. Exceção, só para a SB-1, à proibição de mudar os módulos da lista da QV-4. Só dados sintéticos, sem fila, sem Earth Engine, sem apagar, nada na main. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.

1. Regra (SB-1). No principal, o dia da ANA convencional com valor de precipitação e sem status (em branco ou não numérico na Hidroweb, guardado como 0 na série) entra junto com o status 1. Ele passa pelo controle de qualidade inteiro, como qualquer outro dia, e leva o aviso "sem status da ANA", contado por estação e por ano.
2. O que segue fora do principal: os status 2, 3 e 4 e qualquer outro código (há 3.106 dias com o código 21).
3. Conta de comparação: a mesma rodada só com o status 1, relatada ao lado. Não decide nada. A sensibilidade com o status 2, já fixada na escolha 7, continua, agora sobre o principal da SB-1 (0, 1 e 2); deixa de ser igual à do D17 (1 e 2). As contas mudam só do controle de qualidade em diante: as duplicatas e a DS-1 seguem com qualquer status.
4. Por que muda: a escolha 7 e o D17 (l.38-39) tratam dos status 1 a 4 e não citam o dia sem status. O D5 (l.29) o deixava de fora do mês completo, e a admissão parcial de 11/12 (DEFINICOES_PRE_DADOS, item 6) aceitava qualquer status. O D5 e o D17 não mudam.
5. Tamanho (contagem da auditoria de 22/12, séries da Hidroweb, sem controle de qualidade): 9.861.847 de 108.929.352 dias com valor (9,1%). Nos 9.005 postos da camada A, até 2025: Ceará 41,3%, Piauí 22,4%, Rio Grande do Norte 20,4%, Bahia 17,0%, Paraíba 9,9% e Alagoas 7,0%. Sem a SB-1, 355 desses postos ficam sem nenhum dia.
6. Custo declarado: são dias que a ANA não classificou; podem incluir valor estimado, duvidoso ou acumulado que só o controle de qualidade pode apontar.
7. Regra 5: escolhida antes de qualquer rodada da fase 1 e de qualquer comparação com a rede guardada. Já vistos, declarados: a admissão parcial de 11/12, o sorteio gravado (nº 253) e as contagens de status acima. No sorteio, 28 dos 986 locais guardados só têm postos sem nenhum dia de status 1; com a SB-1, eles podem servir à validação, se passarem no controle. O sorteio não muda e não se refaz.
8. D44: pela QV-4 (PROTOCOLO_D44_REGRA_DE_ACEITE, l.72), a SB-1 vale também no controle de qualidade da AC-4 se o código entrar até 31/12/2026.

Não muda: as linhas acima desta emenda, salvo a escolha 7 (l.482) no ponto que ela diz, os testes e os SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado; o código muda em passo próprio. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: leituras da homogeneidade que alterna (LA-3, nº 356), confirmadas pela recomendação (rever)
**Autorização do responsável** (23/12/2026, 21:27:51 UTC, 18h27 de Brasília), no modo automático (texto inteiro no registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos a) a f), i) e j) da lista de decisões, e nos que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." As letras são as da lista da mensagem dele de 23/12/2026, 19:53 UTC, 16h53 de Brasília. Ele não escolheu este ponto um a um.

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.

Ficam confirmadas as três primeiras leituras declaradas na nota da LA-3 (l.1393), sem mudar o código; a (4), a contagem no quadro por variável e região, ainda não tem código: o quadro_d39.py (nº 371) não a traz, e ela tem de entrar antes da rodada:
1. "a mesma data" é a da última quebra confirmada, porque é ela que decide quais dias são reprovados;
2. "as voltas que se repetem" são as voltas depois da primeira vez da lista repetida, até a volta em que ela se repete, inclusive; a primeira vez não conta, porque pode ter saído de outra lista de estações excluídas; a estação que só teve quebra antes delas não leva nada;
3. o aviso "homogeneidade não concluída" é um só por estação e variável, sobre o período que sobrou do controle.

Efeito: quando a lista se repete, a estação só perde dias se a quebra for a mesma em todas as voltas do ciclo; se as 10 voltas acabarem sem repetir nem estabilizar, não perde nenhum; com duas listas seguidas iguais, nada muda. A estação que fica com aviso será contada no quadro. Custo: uma quebra verdadeira que só apareça em parte das voltas fica na grade, com aviso.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: Fernando de Noronha fora da grade continental, só para conferência (NO-1), decisão do responsável
**Autorização do responsável** (23/12/2026, 21:48:12 UTC, 18h48 de Brasília): "Decido as duas pela recomendação, cada uma no seu commit, no validacoes-2: (1) Fernando de Noronha no D39, opção NO-1: a estação BR000082400 do GHCN-Daily (camada B) fica fora da grade continental, só para conferência, como as ilhas da l.533 do PROTOCOLO_D39 (A302, 332000, A422 e 1738001). Pode: nota datada no fim do PROTOCOLO_D39; a estação na lista 'ilhas_fora_da_grade' e a linha dela em FONTES do regras_producao_d39.py; os testes teste_admissao_d39.py e teste_regras_producao_d39.py. Exceção, só para isto, à proibição de mudar os módulos da lista da QV-4, até 31/12/2026, sem misturar com o commit da SB-1. [...] Nas duas: teste antes quando houver código, revisão do decisor-sab, registro no SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI, e conferência no GitHub. Só dados sintéticos, sem fila, sem Earth Engine, sem apagar, nada na main. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto.

1. **Regra (NO-1).** A BR000082400 (GHCN-Daily, camada B, −3,85 e −32,417, Fernando de Noronha) fica fora da grade continental, em todas as variáveis, só para conferência. A lista da escolha 15 (l.533-534) passa a ter cinco estações: A302, 332000, A422, 1738001 e BR000082400.
2. **O que faltava:** o posto da ANA no mesmo ponto (332000; −3,85 e −32,4167) já estava na lista; a do GHCN-Daily, da camada B, não.
3. **O que não muda:** a estação segue na leitura, no pareamento e na lista de admissão gravada; o sorteio não muda, porque ela não está na rede guardada; o pixel dela já ficava fora da grade pela MB-1.
4. **Código e teste.** regras_producao_d39.py (a lista e a linha em FONTES); teste_admissao_d39.py e teste_regras_producao_d39.py. Como os outros quatro códigos, ela é tirada pela função ilhas do admissao_d39.py, que não muda.

**Não muda:** as linhas acima desta nota, salvo a lista da l.533 no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: leituras do código dos nº 341 a 353, 358 e 360, confirmadas pela recomendação (rever)
**Autorização do responsável** (23/12/2026, 21:27:51 UTC, 18h27 de Brasília), no modo automático (texto inteiro no registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos a) a f), i) e j) da lista de decisões, e nos que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." As letras são as da lista da mensagem dele de 23/12/2026, 19:53 UTC, 16h53 de Brasília. Ele não escolheu este ponto um a um.

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.

Ficam confirmadas, como estão no código, as escolhas que esses registros marcaram "para ele rever" (o texto inteiro de cada uma está no registro do número):
- **Mexem no controle de qualidade:** nº 352 (listas global e extra do CHIRPS juntas; célula de arredondamento além do 1 km; só acrescenta marcações); nº 348 (insolação: "seguidos" é a ordem das datas, sem os dias pulados; estação sem latitude fica sem insolação aprovada); nº 351 (piranômetro que perdeu dados antes de uma quebra entra como referência com o que restou; código igual nas duas redes é erro); nº 358, item 3 (na leitura sem a correção da data, o controle é refeito e só as marcas das guardadas valem; não pesa na decisão).
- **Radiação solar:** nº 349 (piranômetro é o das automáticas do INMET; latitude da convencional; convencional sem região ou latitude não é estimada; duas automáticas a no máximo 1 km contam como dois pares).
- **Interpolação e grade:** nº 342 (krigagem: satélite como concorrente à parte; regressão nacional do dia, sem pesos; dia sem covariável, ou com menos estações que coeficientes, sem previsão; limites físicos; alcance como no gstat, em que o alcance prático da exponencial é três vezes ele; no empate do ajuste, o maior alcance; as estações do mesmo sítio saem da regressão e das vizinhas, mas o variograma é o da dobra; em "uma estação de fora", o variograma é o da dobra de blocos dela; menos de 3 classes com pares para o processo); nº 345 (sem o gradiente fixo de 0,0060 °C/m; limites no valor final; o "coeficiente do Brasil" é o do candidato único para o Brasil); nº 346 (probabilidade igual ao limiar conta como precipitação; a quantidade usa as 5 mais próximas entre as que passaram de 0,5 mm, que podem não ser as 5 da probabilidade); nº 347 (pontos do ERA5-Land e do CHIRPS: soma negativa zerada antes da bilinear, valor mais próximo com a distância registrada e sem distância máxima, radiação solar negativa sem dado, como o 0, empate de distância sem regra fixa, ponto fora da área lida é erro, o CHIRPS vale para o dia D até a data da última imagem); nº 343 (valor interpolado não é ajustado e é contado; evapotranspiração de referência negativa vai a 0 e é contada; pixel sem vizinha, altitude ou covariável fica sem valor; na krigagem, os valores cortados pelos limites não são contados; pressão de vapor de saturação pela FAO-56, e não a do motor (nº 202); sem os outros cortes do motor, como o da radiação de ondas longas).
- **Satélite:** nº 350 (quebra de 1981: testes como o qc_d39 os roda; mês com 0 mm na medida ou numa previsão sai; a data da quebra é o primeiro mês com valor a partir da data média; a série entra sem tirar a média de cada mês do calendário).
- **Teste das camadas B e C:** nº 358, itens 1 e 2 (na cruzada preveem-se só as da camada A na grade, na guardada todas; métricas por estação em 1961–2025, sem mínimo de dias); nº 360 (coordenada do cadastro; estação sem coordenada para o programa; distância até o centro do pixel; no empate, o primeiro pixel).
- **Programa, saídas e textos:** nº 344 (divisão por estação; lista dos concorrentes obrigatórios; CSV ruim num ZIP para a rodada); nº 341 (décadas de ×1 a ×0; camada A sem efeito "com e sem a fonte"; códigos a mais no REPROVADOS.csv); nº 353 ("BR-DWGD como está, com aviso", com as três exceções; fonte = definitiva em 1961–2025).

**Custos declarados:** no nº 342, a vizinha do mesmo sítio ainda conta no variograma quando o sítio cruza a linha de um bloco (não medido); no nº 358, item 2, a estação com poucos dias pesa igual às outras.

**Volta para ele antes do "pode gravar":** a contagem do nº 343, se houver pixel-dia com a temperatura mínima do ar maior que a máxima. O valor não é ajustado aqui, e esses pixels-dia também entram no déficit de pressão de vapor e na evapotranspiração de referência; o que fazer com eles não está decidido.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: valor de `versao` na primeira gravação do SAB_V2 (VR-1), decidido pela recomendação (rever)
**Autorização do responsável** (23/12/2026, 21:27:51 UTC, 18h27 de Brasília), no modo automático (texto inteiro no registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos a) a f), i) e j) da lista de decisões, e nos que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." As letras são as da lista da mensagem dele de 23/12/2026, 19:53 UTC, 16h53 de Brasília. Ele não escolheu este ponto um a um.

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.

1. **Regra:** `versao` = "V2.0", igual em todos os dias de 1961 a 2025 da primeira gravação (e em `versao_AAAAMMDD` da imagem mensal, FD-1).
2. **Motivo:** segue o rótulo que o projeto já usa no algoritmo do SAB_V1 ("V1.7", "V1.8", "V1.9"). A origem do dado fica em `fonte`.
3. **Atenção no dicionário:** no SAB_V1, `versao` guarda a origem do dia (por exemplo, "provisoria_gfs...") e o algoritmo fica em `versao_algoritmo`; no SAB_V2, `versao` é a versão e `fonte` é a origem.
4. O rótulo das gravações seguintes (2026, fase 2) não é decidido aqui.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: leituras do código dos nº 365, 367 e 368 e a coluna do CSIL (CS-1), confirmadas pela recomendação (rever)
**Autorização do responsável** (23/12/2026, 21:27:51 UTC, 18h27 de Brasília), no modo automático (texto inteiro no registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos a) a f), i) e j) da lista de decisões, e nos que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." As letras são as da lista da mensagem dele de 23/12/2026, 19:53 UTC, 16h53 de Brasília. Ele não escolheu este ponto um a um.

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.

1. **Satélite e quebra de 1981 (nº 365; SH-1, MS-1 e PS-1).** Dia de 1981 em diante em que o satélite não prevê usa a previsão do método sem satélite, e é contado; mês válido é o que tem todos os dias medidos; mês em que algum dia medido não tem nenhuma previsão sai das duas contas; os erros são os da validação cruzada por blocos, os mesmos da decisão; só entram as estações das dobras; a prevista negativa por arredondamento segue como está.
2. **Dia da insolação (nº 367; AN-6 e BI-1).** O r de Pearson entre a insolação relativa da data D e a radiação solar relativa de D − 1, D e D + 1, nos mesmos dias. Só é "data nominal" se o próprio dia tiver o maior r em todos os pares e com todos juntos; um par fora disso ou com r indefinido, ou nenhum par, para a rodada, e a tabela dos pares é mostrada ao responsável.
3. **Aviso "Angström genérico" (nº 367; AN-8).** Vai à ficha das convencionais agora e ao dicionário quando o do SAB_V2 for escrito.
4. **Séries curtas (nº 368; CT-1).** O percentil 95 é o do medido em todos os dias do conjunto, com o mesmo limite para o medido e o previsto; a previsão usa a coordenada, a altitude e as covariáveis da própria estação; a estação da grade a menos de 1 km dela é usada, como na grade; PC e CSI só na precipitação, e CSIH em todas; um alvo nunca é vizinho de outro; com o satélite, vale a regra do nº 365 no dia em que ele não prevê, e esses dias são contados numa coluna; o viés sai na unidade da variável e em %; "estações" e "dias" são só os previstos. Só leitura: nada disso decide.
5. **CS-1 (CSIL, §3, passo 6, l.119).** O protocolo cita o CSIL (extremos baixos) sem definição, e ela não foi achada no artigo de 2017; os de 2016 e 2022 não abriram pela internet, mas os PDFs dos dois estão com o responsável (FONTES.md §8, nº 234), e a definição deve ser lida neles. Até lá a coluna sai vazia, sem número inventado; o aviso "sem definição na fonte" ainda não tem código e vai junto da tabela num passo próprio. O CSIL não decide nada. Opção não seguida: usar o percentil 5 por simetria com o CSIH.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: fonte sem nenhuma estação na variável, no teste das camadas B e C (NS-1), decidido pela recomendação (rever)
**Autorização do responsável** (23/12/2026, 21:27:51 UTC, 18h27 de Brasília), no modo automático (texto inteiro no registro/SAB_V2_DECISOES.md, nº 369): "(2) Nos pontos a) a f), i) e j) da lista de decisões, e nos que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)"." As letras são as da lista da mensagem dele de 23/12/2026, 19:53 UTC, 16h53 de Brasília. Ele não escolheu este ponto um a um.

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima.

1. Quando a fonte das camadas B ou C não tem nenhuma estação com dado na grade numa variável, depois do controle de qualidade, as duas grades são a mesma e a diferença é 0. Hoje isso sai "entra com aviso" na camada B.
2. **Regra:** essa fonte sai "sem estação": não entra, não é contada como aprovada, não chama a conferência das fontes juntas e não vai para a rodada principal. Ela continua na família de Holm, com p = 1, e o tamanho fixo da família (E2-A) não muda.
3. Efeito: em geral a grade fica igual, e muda só o que o quadro diz. A grade pode mudar em dois casos: onde uma estação dela, que no teste saiu como duplicata da camada A (DC-1), tiraria a da camada A na rodada principal (DF-1); e onde uma estação dela, mesmo fora da grade, serviria de vizinha no controle refeito com as fontes aprovadas (E4-A).

4. **Código e teste.** camadas_d39.py e camadas_metricas_d39.py (nenhum dos dois está na lista da QV-4); testar() passa a devolver em 'sozinhas' a situação de cada fonte por variável. Leitura declarada: "com dado na grade" é ter série limpa com algum dia de 1961–2025 e estar nas dobras. Testes: teste_camadas_d39.py, teste_camadas_metricas_d39.py e teste_programa_fase1_d39.py.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: as listas de estações do CHIRPS não são publicadas; a VZ-1 usa as marcas prontas (LP-N), decidido pela recomendação (rever)

Autorização: modo automático do responsável (23/12/2026, 21:27:51 UTC, 18h27 de Brasília; texto inteiro no registro/SAB_V2_DECISOES.md, nº 369).

1. A autorização do CHC (22/12/2026) diz "You may download these station lists". Ela não fala em republicar. O CHIRPS v2 é de domínio público (PROTOCOLO_D41, l.126), mas isso não é dito das listas.
2. **Regra:** as listas, inteiras ou em parte, não vão ao repositório, a uma Release nem a artefato do GitHub. Elas ficam no Drive do responsável.
3. Hoje a fila não entra no Drive do responsável (ROTEIRO_FASE1_D39.md, l.80) e só baixa de lá arquivo compartilhado por link, e compartilhar as listas assim seria publicá-las. Ler com a credencial, como faz o converter_xlsx.yml, é outro caminho, não avaliado aqui. Por isso a marcação da VZ-1 é feita numa célula do Colab, que o responsável roda, com o mesmo código (satelite_d39.marcados_chirps e unir_listas) e o cadastro da leitura da rodada, com as coordenadas corrigidas (LAT-4 e LON-1). Entram todas as estações do cadastro com precipitação, inclusive as guardadas (VZ-1 (b)), em todos os meses da PS-1. A data final da PS-1 é entrada da célula, que para sem ela. Sai um CSV só com a rede, a estação, o ano e o mês marcados das nossas estações, com o SHA-256 do CSV, do cadastro (lista de rede, estação, latitude e longitude) e do conjunto das listas. O programa lê esse CSV no lugar das listas, e para se o SHA-256 do cadastro não for o da rodada.
4. Leitura declarada: a marca é resultado nosso, e não a lista; ela diz que há uma estação do CHIRPS a até 1 km (ou na célula de arredondamento), e a publicação cita Funk et al. (2015).
5. Pedir ao CHC para republicar as listas é opcional e fica com o responsável. Rodar a célula, e levar o CSV das marcas ao repositório ou a uma Release, pedem "pode" próprio dele.
6. **Código, com teste antes e só com dados inventados:** pesquisa/sab_v2/marcas_chirps_d39.py (o cadastro, as marcas e a leitura delas), pesquisa/colab/celula_marcas_vz1.py e as entradas no programa_fase1_d39.py (arquivo_marcas_chirps), no encadeamento_volume_d39.py e no quadro_d39.py. A rodada grava o CADASTRO_PRECIPITACAO.csv, que a célula lê, e para se o cadastro, o CSV das marcas, a data final da PS-1 ou a regra da VZ-1 forem outros. Estação sem coordenada é contada e fica sem marca: ela não passa da conferência da coordenada. A regra da VZ-1 não muda. Ordem: a primeira ida à fila grava o cadastro e para nas marcas; o responsável roda a célula; a segunda ida segue dali.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: autocorrelação no teste de Pettitt (item 9), opção A1 com o complemento
**Autorização do responsável** (24/12/2026, 11:26:28 UTC, 08h26 de Brasília): "a) Autocorrelação da homogeneidade, opção A1: no teste de Pettitt, o expoente da correção pelo número efetivo de meses passa de 1,5 para 2 (muda a EF-1). O SNHT fica como está. Vale também para a radiação solar estimada (qc_rs_estimada_d39.py) e para o teste do satélite em 1981 (SH-1, satelite_hom_d39.py)." E (24/12/2026, 11:49:25 UTC, 08h49 de Brasília): "1. Complemento da a). Fica o expoente 2 no teste de Pettitt, e o r1 usado no Pettitt passa a ser calculado depois de tirar os degraus candidatos (muda a EF-1 e usa, só no Pettitt, a ideia da EF-2). Como: acha-se o ponto candidato do próprio Pettitt, sem exigir significância, e a série é dividida nele; cada lado com 144 meses válidos ou mais é dividido mais uma vez, do mesmo jeito; só se divide se ficarem pelo menos 72 meses válidos de cada lado; tira-se a média de cada pedaço, e o r1 sai do que sobra, com os limites de hoje (0 a 0,95). A estatística do Pettitt e a data da quebra seguem na série original. O SNHT fica como está. Vale também para o qc_rs_estimada_d39.py e o satelite_hom_d39.py (SH-1). Limite declarado na nota: três degraus grandes alternados, ou dois no mesmo sentido, ainda podem não ser acusados. Vai no mesmo commit da a), com teste de degrau de 5 desvios, de período ruim que volta ao normal e de série sem degrau. As escolhas b) e c) não mudam, e a ordem a), b), c) continua."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; o que se conhecia veio só de séries inventadas. Muda a EF-1 (l.527) só no Pettitt.

- **Expoente:** no Pettitt, K × (n efetivo ÷ n)^2, no lugar de 1,5.
- **r1 do Pettitt, sem os degraus candidatos:** a série é dividida no ponto candidato do próprio Pettitt, sem exigir significância; cada lado com 144 meses válidos ou mais é dividido mais uma vez, do mesmo jeito; só se divide se ficarem ≥ 72 meses válidos de cada lado (o número da VQ-1, l.523, sem número novo; 144 é o dobro dele); tira-se a média de cada pedaço, e o r1 sai do que sobra, limitado a 0 a 0,95. A estatística K e a data da quebra seguem na série original. É a ideia da EF-2, preterida em 16/12 (`pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md`, l.560 e l.564), usada só no Pettitt.
- **O que não muda:** o SNHT, com o n efetivo da série inteira (EF-1) e o valor crítico da SN-1; o α, a concordância, a segmentação e a confirmação. Vale igual no `qc_rs_estimada_d39.py` e no `satelite_hom_d39.py` (SH-1), que usam a mesma função.
- **Por que o complemento:** com o expoente 2 e o r1 da série com o degrau dentro, a quebra muito grande sobe o r1, derruba o n efetivo e some. Séries inventadas (200 por caso, meses com autocorrelação de ordem 1; número de séries com quebra acusada pelos dois testes com o expoente 1,5 / com o expoente 2 sozinho / com o complemento): sem degrau, r1 0,6, 252 meses: 32 / 0 / 2; degrau de 5 desvios no meio: 200 / 0 / 200; de 2 desvios: 200 / 197 / 200; período ruim de 5 desvios que volta ao normal, 360 meses: 185 / 0 / 184; o mesmo com 2 desvios: 172 / 4 / 147.
- **Limite declarado:** três degraus grandes alternados, ou dois no mesmo sentido, ainda podem não ser acusados. No período ruim que volta ao normal, parte das séries não é acusada porque o Pettitt e o SNHT escolhem pontas diferentes, a mais de 12 meses; já era assim. Contra o expoente 1,5 há perda (séries inventadas, 200 por caso, r1 0,6; conta da revisão): três degraus de 5 desvios alternados, 480 meses, 187 acusadas antes e 0 agora; degrau de 1 desvio, 252 meses, 177 antes e 137 agora. No período ruim de 2 desvios, a queda de 172 para 147 também vem da correção. Dois degraus de 5 desvios no mesmo sentido, 360 meses: 23 antes e 23 agora.
- **Literatura:** Serinaldi e Kilsby (2016, doi 10.1007/s00477-015-1041-5): o Pettitt acusa demais com autocorrelação, e a variância tem de ser corrigida. Wang (2008, doi 10.1175/2008JAMC1741.1): só o resumo foi lido. O expoente 2 não foi achado escrito em artigo: vem da conta da variância e da simulação.
- **Teste:** o `teste_qc_d39.py` ganhou a conferência PT-1 (a conta do p refeita à parte, série sem degrau, degrau de 5 desvios e período ruim que volta ao normal), e o expoente dele passou a 2; continua com 53 casos, mais as conferências LA-laço e PT-1. SHA-256 `6924bf711e33c0b8e9041333a735fab80855c9a7ec43a0c3c45e94477e5944f5` (item 12 da emenda dos limites: o SHA muda por nota datada). O caso LA-1 continua alternando. No `teste_qc_d39_escala.py`, a referência do commit 213de8e recebe a mesma mudança por um texto escrito à parte, em todos os conjuntos.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz e no SHA-256 do `teste_qc_d39.py`, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: teste mensal da precipitação nos meses secos (item 8, AM-1; item 9, ZR-1), opção B1
**Autorização do responsável** (24/12/2026, 11:26:28 UTC, 08h26 de Brasília): "b) Teste mensal da precipitação, opção B1 (muda a AM-1 e a ZR-1): com a mediana das vizinhas em 30 mm ou mais, vale a regra de hoje. Abaixo de 30 mm, o mês só é reprovado se passar do limite de ln 2 e tiver 100 mm ou mais acima da mediana das vizinhas. E o mês com mediana das vizinhas abaixo de 30 mm não entra na série da homogeneidade da precipitação. O mês seco que não chega aos 100 mm conta como não julgado por este teste: o valor já marcado que nenhum outro teste julgou leva o aviso "não verificado" (VV-1)."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; o que se conhecia veio só de estações inventadas. Muda a AM-1 (l.511) e a ZR-1 (l.525) só na precipitação.

- **Números novos:** mediana das vizinhas de 30 mm e excesso de 100 mm sobre ela. São proposta própria, testada com dados inventados; não foi achada literatura com esses números, e isso fica declarado.
- **O problema:** no mês seco, uma pancada isolada já faz a estação ter o dobro das vizinhas. No controle inteiro, com dados inventados, saíam 530 de 1.671 meses secos bons (31,7%); com a B1 saem 26 (1,6%). Como saíam os totais altos, a média do que sobrava ficava baixa.
- **Por que o mês seco sai da homogeneidade:** o corte antigo limpava, sem querer, essa série. Em 40 redes inventadas com um degrau de 1,5 vez, o controle inteiro achou 36 com a regra antiga, 16 só com a regra nova do teste mensal e 37 com o complemento.
- **O que custa:** um erro de ×10 em mês seco pode ficar (meses inventados de 10 mm em média: apanhados 92,7% antes e 48,5% agora; de 20 mm, 92,2% e 64,7%; de 80 mm, 99,1% e 99,0%); e, onde há muitos meses secos, a homogeneidade da precipitação pede séries mais longas para chegar aos 72 meses de cada lado (no semiárido inventado, uns 28 anos contra 22).
- **Leituras declaradas (⚠), para rever:** (1) no mês seco, o total abaixo da metade da mediana também não é reprovado, porque não tem 100 mm a mais; (2) a mediana de 0 mm segue fora do teste, como na AM-1; (3) na homogeneidade, a mediana é a das vizinhas de cada combinação da XC-1; (4) a mediana e o excesso são arredondados a 10⁻⁶ mm só para comparar com 30 e com 100, para o resto da soma em ponto flutuante não decidir; (5) o valor que já tinha sido julgado pelo teste mensal e deixa de ser quando uma vizinha sai continua como julgado, como era.
- **Teste:** o `teste_qc_d39.py` ganhou os casos MB-1 a MB-10, HB-1 e HB-2; passa a 65 casos, com SHA-256 `7cd6961921bbda41b3e91b77357b50d42f37b80fd46766b3ccdcd26ed62afc49` (item 12 da emenda dos limites: o SHA muda por nota datada). No `teste_qc_d39_escala.py`, a referência do commit 213de8e recebe a mesma regra por um texto escrito à parte, em todos os conjuntos.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz e no SHA-256 do `teste_qc_d39.py`, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: fim das 10 voltas da homogeneidade (item 9), opção C1
**Autorização do responsável** (24/12/2026, 11:26:28 UTC, 08h26 de Brasília): "c) Fim das 10 voltas da homogeneidade, opção C1 (muda a LA-3): se as 10 voltas acabarem sem repetir nem estabilizar, decide-se estação por estação pelas 4 últimas voltas. Quem tem quebra em todas as 4, com a mesma data, é reprovado; quem tem só em algumas, ou com data diferente, não perde nenhum dia e leva o aviso "homogeneidade não concluída". Vale também para a radiação solar estimada (qc_rs_estimada_d39.py). Onde o laço já parava, nada muda."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; o que se conhecia veio só de estações inventadas. Muda, na LA-3 (nota de 23/12/2026), só o que se faz quando as 10 voltas acabam sem repetir nem estabilizar.

- **Regra:** contam as 4 últimas voltas (7ª a 10ª). Fica igual o resto da LA-3: a parada com duas listas seguidas iguais e a da lista repetida.
- **O problema:** com a LA-3, se as 10 voltas acabavam, nenhuma estação do país era reprovada naquela variável. Em 24 redes inventadas grandes (8 de precipitação, 8 de temperatura e 8 de radiação solar), as voltas acabaram em 21 com o teste de antes e em 16 só com o expoente 2. Com a C1, em 13 redes com o expoente 2 (1.500 estações de precipitação ou 800 de temperatura), de 89 a 97 de cada 100 estações reprovadas tinham degrau de verdade no lugar certo; as outras 3 a 11 não tinham. Essas contas são de antes do complemento do nº 396 e não foram refeitas com ele.
- **Por que 4 voltas:** com 3 ou 4 o resultado foi quase o mesmo; o 4 cobre inteiro o segundo ciclo mais comum entre as redes que oscilam. É número próprio, escolhido com dados inventados.
- **Leituras declaradas (⚠), para rever:** (1) "a mesma data" é a da última quebra confirmada, como na leitura (1) da LA-3; (2) a estação que só teve quebra antes da 7ª volta não perde dia nem leva aviso, como a que só teve quebra antes do ciclo; (3) a estação com quebra na 7ª, na 8ª ou na 9ª volta e sem quebra na 10ª, que antes saía sem aviso, passa a levar o aviso.
- **Literatura:** Menne e Williams (2009, J. Climate 22:1700–1717): a quebra é atribuída estação por estação, e não com a rede inteira de uma vez.
- **Teste:** a conferência LA-laço do `teste_qc_d39.py` ganhou 10 casos do fim das voltas; ele continua com 65 casos, com SHA-256 `63a981c6d8f662d88ffd0c401bb40d9780e74dba3678dd54212c22530ce920ea` (item 12 da emenda dos limites: o SHA muda por nota datada). O laco_la3_oraculo do `teste_qc_d39_escala.py` segue a regra nova, escrita à parte. O `qc_rs_estimada_d39.py` usa a mesma função.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz e no SHA-256 do `teste_qc_d39.py`, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: mês de precipitação que o teste diário deixa incompleto (item 8), opção K1
**Autorização do responsável:** mensagem dele de 24/12/2026, 12:20:59 UTC (09h20 de Brasília): "sobre os K faça o recomendado e pode executar", em resposta ao texto em que a K1 estava como recomendada. O texto recomendado: "Decido e pode gravar a opção K1: o mês de precipitação que estava completo antes do teste diário contra as vizinhas (4c-1) e perdeu dias nele é comparado com as vizinhas da CV-1 com o mês completo, só nos dias que sobraram, pela mesma regra do teste mensal (ln 2, a B1 e o mínimo de 3 vizinhas, com a mediana das somas desses dias). Se passar do limite, os dias que sobraram também são reprovados, com o código "vizinhas". A conta é feita uma vez, depois do teste mensal (muda a AM-1; nenhum número novo). Se a soma dos dias que sobraram ou a mediana das vizinhas for 0 mm, o mês fica fora desta conta. Os dias comparados contam como julgados (VV-1). O mês que já estava incompleto no arquivo, ou que perdeu dias antes do teste diário, continua fora."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; o que se conhecia veio só de estações inventadas. Muda a AM-1 (l.511), só na precipitação. Nenhum número novo: o ln 2, os 30 mm e os 100 mm da B1 e o mínimo de 3 vizinhas são os que já valem.

- **O problema:** num mês todo errado por ×10, o teste diário contra as vizinhas (4c-1) tira só alguns dias. O mês fica incompleto, sai do teste mensal, e os outros dias errados ficam na série.
- **O que se viu, com dados inventados** (24 redes por clima, 96 ao todo, de 8 estações em 8 anos; de 94 a 96 meses errados em cada clima): dias errados que ficam, antes e com a K1: em meses de 250 mm, 1.240 e 0 de 1.703; de 120 mm, 448 e 0 de 1.111; de 60 mm, 153 e 14 de 689; de 20 mm, 96 e 96 de 307. O que sobra a mais por mês, nos de 250 mm, cai de 933 mm para 0 mm.
- **O que custa:** no mês com um só dia digitado errado, a K1 tira o mês inteiro em parte dos casos (nos meses de 60 mm, 13 meses a mais em 96). Dias bons perdidos em 2.880, antes e com a K1: 90 e 150 (250 mm); 390 e 540 (120 mm); 390 e 780 (60 mm); 480 e 540 (20 mm).
- **Limites do estudo:** são dados inventados, e o tamanho real só sai com dado real; o dia digitado errado valia sempre 350 mm ou mais, e o erro pequeno não foi testado; nessas redes, nenhum mês sem erro perdeu dia no teste diário, e por isso a K1 não foi posta à prova neles; o mês seco (20 mm) não melhora, pela B1; não se procurou literatura para esta regra.
- **Leituras declaradas (⚠), para rever:** (1) as vizinhas são escolhidas como na AM-1, entre as que têm o mês completo depois do teste mensal: a que perdeu dias ou o mês não serve; (2) os 30 mm e os 100 mm da B1 valem sobre a soma dos dias que sobraram; (3) a conta não volta ao teste diário nem ao mensal depois de tirar os dias; (4) os dias que a K1 tira saem com o mesmo teste e código dos outros ("vizinhas"), sem coluna própria.
- **Teste:** o `teste_qc_d39.py` ganhou os casos KB-1 a KB-15 e passa a 80 casos, com SHA-256 `c16aa667f686095e2abb5de8163fcf673981edaf628adf8c69db49cb1daa022b` (item 12 da emenda dos limites: o SHA muda por nota datada). No `teste_qc_d39_escala.py`, a referência do commit 213de8e recebe a mesma regra por um texto escrito à parte, e o primeiro conjunto ganhou 15 meses errados por ×10: 470 dias reprovados e 237 julgados que ficam, iguais nas duas versões.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz e no SHA-256 do `teste_qc_d39.py`, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: data final da primeira rodada da fase 1, 31/12/2025
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 3: "Data final. A primeira rodada da fase 1, em todas as idas, usa só dados de estação até 31/12/2025, também no controle de qualidade; 2026 fica para a gravação de 2026. O corte é feito fora dos módulos da QV-4. A lista congelada e o sorteio não mudam, mas as telemétricas da ANA, que só têm 2026, ficam sem dado nesta rodada; o quadro conta as estações e os locais guardados sem dado por isso. A data final do CHIRPS nesta rodada é 31/12/2025, passada por fora do regras_producao_d39.py. Reabre, só nesta rodada: o uso dos dados de 2026 da minha decisão de 20/12, o período do controle de qualidade (D39 l.100) e a data final da PS-1."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou. Vale só na primeira rodada, em todas as idas.

- **Dados de estação:** o `programa_fase1_d39.py` tira, logo depois da leitura e antes do controle de qualidade, os dias depois de 31/12/2025 da precipitação, das variáveis do ar, da janela das automáticas, do vento e da insolação (`recorta`). Os módulos da QV-4 não mudam. No lugar do período 1961–2026 da l.100, o controle de qualidade desta rodada vai até 31/12/2025.
- **CHIRPS:** a data final da PS-1 (l.614) é a mesma, 31/12/2025, posta pelo programa, por fora do `regras_producao_d39.py`; com outra data, a rodada para. A `celula_marcas_vz1.py` do Colab já vem com ela.
- **O que não muda:** a lista congelada e o sorteio. Todos os arquivos da lista seguem lidos e conferidos pelo SHA-256.
- **Contagem:** as estações que só têm valor depois de 31/12/2025, por rede, e os locais guardados que ficam sem nenhuma estação com valor por isso, saem no `QUADRO_AVISOS.csv` e, uma a uma, no `SEM_DADO_PELA_DATA_FINAL.csv`.
- **Leituras declaradas (⚠), para rever:** (1) as repetidas do GHCN-Daily, a AI-1 e o cadastro (com as coordenadas) são resolvidos na leitura, com todos os dias, antes do corte; (2) a data do corte é a do arquivo, antes da correção da data (DS-1): numa série com a data adiantada um dia, o dia 31/12/2025 de verdade está gravado em 01/01/2026 e fica fora; e, na série com a data atrasada um dia, o dia gravado em 31/12/2025 passa a 01/01/2026 depois da DS-1 e segue no controle de qualidade e na validação cruzada (no máximo 1 dia por série); o quadro só usa até 31/12/2025; (3) a guardada sem dado segue no sorteio, e as estações a até 1 km dela seguem fora da grade (RG-6); (4) a estação que só tem linhas sem valor até 31/12/2025 e valor depois também conta como sem dado; (5) a contagem inclui as telemétricas das camadas B e C, que já ficariam fora desta rodada (l.737); (6) a tabela da AI-1, dos dias retirados e dos que ficam, segue contando 2026.
- **Pela lista do sorteio, sem ler dado:** 63 dos 986 locais guardados (6,4%) só têm telemétricas da ANA; o número certo sai na rodada.
- **Roteiro:** no ROTEIRO_FASE1_D39.md, a leitura da última data do CHIRPS antes da primeira ida (l.82 e l.129) não é necessária nesta rodada, porque a data é fixa.
- **Teste, antes do código e só com dados inventados:** `teste_programa_fase1_d39.py` (t_data_final), `teste_quadro_d39.py` e `pesquisa/colab/teste_celula_marcas_vz1.py`.

**Não muda:** as linhas acima desta nota, salvo, só nesta rodada, nos pontos que ela diz (a l.100 e a PS-1), os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: normal da precipitação com até 3 dias faltando (N-1) e a referência onde falta a normal (S-1)
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 4: "d) Normal da precipitação, N-1 e S-1. Muda a NA-1, só na normal da precipitação: vale o mês com 90% dos dias ou mais e no máximo 3 dias seguidos faltando. Onde faltar normal ou razão, este concorrente usa o valor da referência, contado e publicado, na validação e na grade. O número é passado por fora do regras_producao_d39.py, que é da QV-4. A homogeneidade continua com o mês completo."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **N-1, muda a NA-1 (l.612) só na precipitação:** o mês vale com 90% dos dias ou mais e no máximo 3 dias seguidos faltando: até 3 dias faltando nos meses de 30 e 31 dias e até 2 em fevereiro. É a regra do D37, emenda 12, item 3. O resto da NA-1 e da MD-1 (24 dos 30 anos, 20 dias chuvosos, 1991–2020) não muda. As variáveis do ar não mudam.
- **S-1:** onde falta a normal ou a anomalia do ponto (na precipitação, no dia com ocorrência, a normal ou a razão), este concorrente usa o valor da referência, com as mesmas estações de treino. Vale na validação cruzada, na escolha por dentro, nas séries curtas, nos locais guardados e na grade. O dia sem ocorrência segue com 0 mm. Só fica sem previsão o dia em que a referência também não prevê.
- **Contagem publicada:** na validação cruzada, a coluna "da_referência" do `CONTAGENS_P7.csv`; na rede guardada, uma linha por variável no `QUADRO_AVISOS.csv`, só quando a contagem é maior que zero (com o método sem satélite, antes da troca pelo satélite, se ele entrar); na grade, a contagem "anomalia_da_referência" de cada mês, junto das outras.
- **O número por fora:** os 90% e os 3 dias ficam no `normais_d39.py` e são postos nas regras pelo `programa_fase1_d39.py`. O `regras_producao_d39.py` não muda.
- **Diferença declarada:** a NA-1 diz "como na homogeneidade", e a homogeneidade (`qc_d39.py`) continua com o mês completo.
- **Literatura:** a WMO-No. 1203 (2017), §4.4.1, pede o mês completo para somas e, para médias, não aceita 11 ou mais dias faltando nem 5 ou mais seguidos. A N-1 é mais estrita que o critério das médias e não cumpriria o das somas; aqui a normal é a média por dia chuvoso, e não uma soma. O guia não trata desse caso.
- **Leituras declaradas (⚠), para rever:** (1) a falha que atravessa a virada do mês conta em cada mês só a parte dele; (2) nas temperaturas, a referência tem o gradiente fixo dela, então no mesmo ponto um dia pode ter gradiente diferente do outro; (3) na krigagem, o dia sem a covariável no ponto também cai na S-1; (4) nas séries curtas, que são só leitura, a S-1 vale, mas o número de dias dela não sai à parte; se o satélite entrar, a contagem é a do método sem satélite, antes da troca; (5) nesses dias a diferença contra a referência é zero, o que não favorece nenhum dos dois.
- **Teste, antes do código e só com dados inventados:** `teste_normais_d39.py` (NOR-10 a NOR-12), `teste_anomalia_d39.py` (a validação contra uma conta à parte e a grade), `teste_programa_fase1_d39.py` e `teste_quadro_d39.py`.

**Não muda:** as linhas acima desta nota, salvo a NA-1 na precipitação e a leitura "sem previsão" do dia sem normal, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: |viés| das temperaturas em °C, com margem de 0,2 °C
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 5: "e) Temperaturas máxima e mínima do ar: |viés| em °C, com margem de 0,2 °C, no quadro final, no teste do pixel e no teste das camadas B e C; a porcentagem sai ao lado, só como leitura. Reabre, só nisto, o D38 §1.2, a tabela do §4 do D39, a QF-3, a margem do teste das camadas (nota de 22/12) e o limite dos 0,2 °C ao D41. A escolha (3) de 13/12, sobre 2026, não muda."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **O que muda, só na temperatura máxima e na temperatura mínima do ar:** a métrica principal do §4, o |viés|, passa a ser em °C, com margem de 0,2 °C, no lugar da porcentagem com margem de 3 pontos. Vale no quadro final (células de 2° e o teste do pixel) e no teste das camadas B e C. As outras cinco métricas e as margens delas não mudam.
- **A porcentagem ao lado:** sai em cada tabela com os dois valores, a diferença, o IC e o p, e com "só leitura" no lugar da classe. Não veta, não dá aviso e não entra na família de Holm.
- **Por quê:** o zero do Celsius é escolha de escala: 3% valem 0,96 °C com média de 32 °C e 0,42 °C com média de 14 °C.
- **De onde vem o 0,2 °C:** é a margem que o responsável já tinha escolhido para o D41 (12 e 13/12), pela OMM, WMO-No. 8, anexo 1.A.
- **O que reabre, só nisto:** o D38 §1.2, a tabela do §4 deste protocolo, a QF-3, a margem do teste das camadas (nota de 22/12) e o limite dos 0,2 °C ao D41. A escolha (3) de 13/12, sobre 2026, não muda.
- **Família de Holm:** o mesmo tamanho de antes, no quadro (HOLM-1) e nas camadas (E2-A): o °C entra no lugar da porcentagem.
- **Leituras declaradas (⚠), para rever:** (1) as margens × 0,5 e × 2, que são só informação, passam a 0,1 e 0,4 °C; (2) o KGE em °C continua com a razão das médias, que também depende do zero da escala, e segue vetando; (3) o quadro da fase 2 e os quadros antigos do D37 e do D38 não usam esta margem; (4) o efeito da fonte, na ficha de cada fonte, sai em °C e em porcentagem.
- **Teste, antes do código e só com dados inventados:** `teste_camadas_d39.py` (caso 12b), `teste_camadas_metricas_d39.py` (CM7b e CM7c), `teste_quadro_d39.py` (t_graus) e `teste_saidas_d39.py`.

**Não muda:** as linhas acima desta nota, salvo o que ela diz que reabre, os outros testes e SHA-256 fixados, a lista congelada, as outras margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: tratamento individual das células com veto (F-1 e P-0)
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 6: "f) Tratamento individual, F-1 e P-0. Lista fechada: causa anotada numa lista fixa; só redes já admitidas (restringe o §5, passo 2, nesta rodada); só os métodos já calculados na fase 1, e o satélite só se tiver passado pela MS-1 e pela SH-1. Em cada dobra, o método da célula é o de menor |viés| nas outras nove; na grade e na rede guardada, o de menor |viés| nas dez dobras. O |viés| é a métrica principal do §4; a IN-2, que usa o RMSE, segue valendo na escolha nacional. A regra do §4 uma vez, com as seis métricas, sem segunda volta; se ainda houver veto, passo 5. Se região e clima pedirem métodos diferentes, vale o da região; região com menos de 10 unidades segue o clima, e clima com menos de 10, o Brasil (QF-5); com veto só no Brasil, vale o método do Brasil. O degrau na divisa entre métodos é medido e publicado. Pixel sem estação em célula com veto fica como está decidido (1a), com a contagem por célula."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **Quando:** depois do primeiro quadro final, em cada variável × período × região, clima ou Brasil com veto, ou com a piora do |viés| da QF-4. Uma volta só.
- **Passo 1, a causa:** anotada numa lista fixa: falta de estações, serra, litoral, anos antigos, ou defeito de estação que o controle de qualidade não pegou. O programa mostra "a anotar" enquanto o responsável não disser a causa. É só anotação: não muda conta e não tira estação.
- **Passo 2, mais dados:** nesta rodada, só as redes já admitidas.
- **Passo 3, o método só ali:** entre os métodos já calculados na fase 1. O satélite só entra na lista se já estiver na grade nacional (MS-1 e SH-1). Em cada dobra, o método da célula é o de menor |viés| nas outras nove; na grade e na rede guardada, o de menor |viés| nas dez.
- **Passo 4, testar de novo:** a regra do §4 uma vez, com as seis métricas, em todas as células. A que ainda tiver veto vai ao passo 5: BR-DWGD nos pixels com veto próprio, com aviso.
- **Que célula vale no pixel:** a da região; se ela não pediu tratamento, a do clima; se ele também não, a do Brasil. Região com menos de 10 unidades segue o clima, e clima com menos de 10, o Brasil (QF-5).
- **A grade diária:** quando pedida junto com o quadro, roda depois dele, com o método de cada pixel e período. Se o quadro parar, a grade não sai. Pedida sem o quadro, sai com o método nacional e avisa no registro da rodada.
- **O degrau na divisa entre métodos:** medido por mês do calendário, pela conta e pela regra 1 do D26, e publicado. Nas temperaturas, a diferença é em °C, e não em logaritmo. Não muda nada na grade.
- **P-0:** o pixel sem estação de teste em célula com veto fica com a grade própria (escolha 1a); o quadro conta esses pixels por célula, em número e em %.
- **Leituras declaradas (⚠), para rever:** (1) o |viés| da célula é o do §4: °C nas temperaturas e % nas outras, por pixel, e a mediana entre os pixels; (2) a comparação usa os dias em comum dos métodos, em pixels com pelo menos 365 desses dias; (3) no empate fica o método nacional e, entre os outros, a ordem da lista; (4) o clima com veto vale também no pixel de região que passou no teste; (5) o déficit de pressão de vapor e a evapotranspiração de referência não têm método próprio e seguem as variáveis de que são calculados; (6) a célula que só passar a ter veto depois da troca vai ao passo 5, sem segunda volta; (7) o método pode mudar entre 1990 e 1991 no mesmo pixel: a quantidade sai nos avisos; (8) o degrau entre métodos é medido só nas variáveis trocadas; o déficit de pressão de vapor e a evapotranspiração de referência também ganham divisa ali, sem medida própria; (9) a contagem da P-0 é das células que terminam com veto, e inclui o pixel que tem estação, mas não tem BR-DWGD (BR-5) ou não tem dia em comum no período.
- **Séries curtas (CT-1):** a estação em pixel com outro método é prevista por ele, naquele período, como na rede guardada; o SERIES_CURTAS.csv é regravado depois do quadro.
- **Arquivos novos:** QUADRO_TRATAMENTO.csv, QUADRO_ANTES_DO_TRATAMENTO.csv e QUADRO_DEGRAU_ENTRE_METODOS.csv.
- **Código e teste (escrito antes, só com dados inventados):** `individual_d39.py`, `quadro_d39.py`, `grade_d39.py`, `grade_meses_d39.py`, `series_curtas_d39.py` e `programa_fase1_d39.py`; `teste_individual_d39.py`, `teste_quadro_d39.py`, `teste_grade_meses_d39.py`, `teste_series_curtas_d39.py` e `teste_programa_fase1_d39.py`. Vai junto o conserto do `teste_regras_producao_d39.py`, que falhou nos testes do GitHub dos nº 403 e 404: ele não sabia que os dois números da N-1 entram pelo programa. Nenhum número mudou.

**Não muda:** as linhas acima desta nota, salvo o §5, passo 2, que fica restrito nesta rodada às redes já admitidas, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado, a IN-2 na escolha nacional e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: três leituras a mais no quadro final
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 7: "g) Três leituras a mais no quadro, sem mudar quem decide: a referência sem a estação contra a grade própria; aviso onde só a rede guardada dá veto; e a porcentagem de estações de teste que o autor do BR-DWGD usou, se der para cruzar."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

Só leitura: quem decide continua sendo a QF-1, e nenhuma classe, margem ou contagem do quadro muda.

- **(i) A referência sem a estação contra a grade própria:** por variável, período, região, clima e Brasil, nos mesmos pontos e dias, com as seis métricas e as mesmas classes do §4. A referência é o método do autor do BR-DWGD com as nossas estações, previsto sem a estação; a grade própria é a de depois do tratamento individual. Sai em QUADRO_CONTRA_A_REFERENCIA.csv.
- **(ii) Só a rede guardada dá veto:** aviso na célula em que a rede guardada sozinha tem veto em alguma métrica, e a validação cruzada por blocos sozinha, em nenhuma. O aviso diz as métricas. ⚠ Com menos de 10 pixels, a rede guardada não dá veto: ali, não sair o aviso não quer dizer que as duas concordam.
- **(iii) Estações que o autor do BR-DWGD usou:** em número e em %, por variável, região e conjunto, pela coordenada a até 1 km. Sai em QUADRO_ESTACOES_DO_AUTOR.csv.
- **⚠ A (iii) ainda não tem a lista:** ela está nos arquivos de estações do BR-DWGD, no Drive do responsável (`FONTES.md`), e não há licença conhecida; por isso não vai ao repositório. Sem a lista, o quadro sai com o aviso "sem a lista de estações do autor do BR-DWGD", e a porcentagem não é calculada.
- **Leituras declaradas (⚠), para rever:** (1) 1 km é a distância do mesmo sítio, já usada no projeto; o código da estação no arquivo do autor não foi conferido, e por isso o cruzamento é só pela coordenada; (2) a porcentagem não sai para o déficit de pressão de vapor e para a evapotranspiração de referência, que são calculados.
- **Código e teste (escrito antes, só com dados inventados):** `quadro_d39.py` e `programa_fase1_d39.py`; `teste_quadro_d39.py`.

**Não muda:** as linhas acima desta nota, a QF-1, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: velocidade do vento a 2 m do BR-DWGD no Sul, como o autor publica
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 8: "h) Velocidade do vento a 2 m do BR-DWGD no Sul: usar como o autor publica, na comparação, na evapotranspiração de referência e na entrega, com aviso dos degraus de 1969 e 2006; a versão com os ajustes sai ao lado, só como leitura. O ajuste do Centro-Oeste fica. Reabre, só no Sul: a VD-1, a ET-1, a BR-2, a BR-3, o D38 §4.4 (B3), a decisão 1b, o item 5 da Emenda de desvio do D38 e a redação "com os 3 degraus". Fica declarado na nota que o viés do vento do BR-DWGD contra as automáticas do INMET no Sul já tinha sido visto, e que essas estações também servem de teste no D39 (regra 5)."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **O que muda, só no Sul:** a velocidade do vento a 2 m do BR-DWGD entra como o autor publica, sem os ajustes de 10/1969 e de 01/2006, na comparação (§4 e §5), na evapotranspiração de referência recalculada e na entrega. O ajuste do Centro-Oeste (10/2000) fica.
- **Aviso:** onde o SAB_V2 entregar esse vento, e no quadro: "como o autor publica, com degraus na série em outubro de 1969 e em janeiro de 2006 (não são do clima; atenção a tendências)".
- **Ao lado, só como leitura:** a comparação com os dois ajustes, na velocidade do vento e na evapotranspiração de referência, no QUADRO_FINAL.csv, em conjunto próprio.
- **Por quê (conta feita em 24/12 com dados do repositório, `pesquisa/resultados_decisiva/d6h` e `pesquisa/resultados_d10/etapa2_correcao_cv.csv`):** nas automáticas do INMET no Sul, de 2010 a 2024 (96 estações, médias mensais, média medida de 1,82 m/s), o vento do autor tem média de 1,76 m/s (−3,6%), e com os dois ajustes, 1,47 m/s (−19,3%).
- **O que reabre, só no Sul:** a VD-1, a ET-1, a BR-2, a BR-3, o D38 §4.4 (B3), a decisão 1b, o item 5 da Emenda de desvio do D38 e a redação "com os 3 degraus" (l.1380). A redação passa a ser: no Centro-Oeste, "com o degrau de 2000 corrigido"; no Sul, "como o autor publica, com os degraus de 1969 e 2006"; nas outras regiões, "BR-DWGD como está".
- **Regra 5, já visto:** o viés do vento do BR-DWGD contra as automáticas do INMET no Sul já tinha sido visto quando esta escolha foi feita, e essas estações também servem de teste no D39. Nenhuma comparação da grade própria com o BR-DWGD foi vista.
- **⚠ Fica em aberto:** a tendência do vento no Sul antes e depois de 2006. E o aviso na entrega: o texto está pronto no código, mas a montagem do V2 ainda não o leva; é preciso fazer isso antes de gravar. [nota de 24/12/2026, nº 431: o aviso na montagem está resolvido no nº 422. A tendência do vento no Sul segue em aberto.]
- **Código e teste (escrito antes, só com dados inventados):** `brdwgd_d39.py` e `quadro_d39.py`; `teste_brdwgd_d39.py` e `teste_quadro_d39.py`.

**Não muda:** as linhas acima desta nota, salvo o que ela diz que reabre no Sul, os outros testes e SHA-256 fixados (também o do arquivo dos ajustes), a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: temperatura mínima do ar maior que a máxima
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 9: "Temperatura mínima maior que a máxima (nº 343): trocar as duas de lugar, com contagem, na grade própria e na montagem, quando ao menos uma das duas vier da grade própria. Onde as duas forem do BR-DWGD, fica como está, só com contagem."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **Na grade própria:** depois de interpolar (e depois do satélite e do tratamento individual), no pixel-dia em que a temperatura mínima do ar passa da máxima, as duas trocam de lugar. O número de pixels-dia trocados sai nas contagens do mês.
- **Na montagem:** o mesmo, quando ao menos uma das duas vier da grade própria. Onde as duas forem do BR-DWGD, os valores ficam como estão e só são contados, à parte. Quem chama a montagem tem de dizer de onde vem cada pixel; se houver o caso e isso faltar, a montagem para.
- **Déficit de pressão de vapor e evapotranspiração de referência:** não mudam com a troca, porque a FAO-56 usa as duas temperaturas de forma simétrica (conferido no teste).
- **O que substitui:** a leitura do nº 343 de que esse valor "não é ajustado e é contado", só para a mínima maior que a máxima; e fecha o ponto "Volta para ele antes do "pode gravar"" da nota dos nº 341 a 353.
- **Leituras declaradas (⚠), para rever:** (1) as previsões nas estações, que o quadro usa, não são trocadas: cada variável é avaliada como o método a prevê; (2) no pixel em que uma das duas é do BR-DWGD, depois da troca o valor dela passa para a outra banda; o registro da fonte por pixel não acompanha a troca, e a contagem é o que mostra quantos são; (3) o degrau na divisa da troca de método é medido antes desta troca; (4) a grade própria troca antes de se saber de onde vem cada pixel na entrega: se depois só uma das duas for dela, o valor entregue pode ser o que a grade previu para a outra (exemplo inventado: a grade dá máxima de 15 °C e mínima de 20 °C, e a mínima do pixel é a do BR-DWGD, 14 °C; saem 20 °C e 14 °C, e não 15 °C e 14 °C). ⚠ Falta, antes de gravar o V2: o programa da montagem final guardar a contagem num arquivo.
- **Código e teste (escrito antes, só com dados inventados):** `grade_d39.py` e `montagem_v2.py`; `teste_grade_d39.py`, `teste_montagem_v2.py` e `teste_gravar_v2_ee.py`; no `teste_gradiente_d39.py`, só o dado inventado mudou (a mínima estava acima da máxima).

**Não muda:** as linhas acima desta nota, salvo o ponto do nº 343 que ela diz, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: teste da mudança de método em 1981, sem o ciclo do ano
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 10: "Teste da quebra de 1981 (nº 350): tirar o ciclo do ano, como na homogeneidade."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **O que muda na SH-1:** em cada estação, a série mensal do logaritmo da razão entre a precipitação prevista e a medida perde a média de cada mês do calendário antes dos testes de Pettitt e SNHT, como na homogeneidade (item 9).
- **Como é contada:** a média sai só dos meses que a SH-1 usa, e separada para cada uma das duas contas, a (com o satélite desde 1981) e a b (sem ele).
- **O que substitui:** no nº 350, a leitura "a série entra sem tirar a média de cada mês do calendário". O resto da SH-1 fica igual: os meses usados, o mínimo de 72 meses de cada lado, a janela de 12 meses, o teste de McNemar e a regra de entrada.
- **Efeito:** um erro que se repete todo ano na mesma época deixa de esconder um degrau em 1981. O teste mostra que, com um ciclo forte igual nas duas contas, o resultado é o mesmo que sem ciclo.
- **Código e teste (escrito antes, só com dados inventados):** `satelite_hom_d39.py` e `teste_satelite_hom_d39.py`.

**Não muda:** as linhas acima desta nota, salvo a leitura do nº 350 que ela diz, os outros testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: duas leituras a mais, com séries longas, ao lado da QF-2 e do nº 358
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 11: "Ficam como estão, com uma leitura a mais ao lado: QF-2, com a conta dos pixels de 10 anos ou mais; e nº 358, com a conta de 365 dias ou mais. O nº 367 fica como está."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

Só leitura: quem decide não muda. A QF-2 continua com o mínimo de 365 dias por pixel, o teste das camadas B e C continua sem mínimo de dias por estação (nº 358), e o nº 367 fica como está.

- **Ao lado da QF-2:** as mesmas contas da célula, só com os pixels de 10 anos ou mais, com a classe que muda marcada. "10 anos" é o mínimo que já vale no teste do pixel (PP-10): 10 anos civis com 80% dos dias. Sai no QUADRO_FINAL.csv, em conjunto próprio, com a coluna `muda_com_10_anos`.
- **Ao lado do nº 358:** as mesmas comparações do teste das camadas, das fontes sozinhas e das juntas, só com as estações de 365 dias ou mais, com a mesma família de Holm e a classe que muda marcada. Sai em CAMADAS_LEITURA_365_DIAS.csv.
- **Leitura declarada (⚠), para rever:** os 365 dias do teste das camadas são os dias comuns às duas grades em 1961–2025, os mesmos que entram na conta da estação. ⚠ "Muda" também aparece quando a classe só vira "pequeno" ou "sem dado" por falta de pixels ou de estações: não é, por si, uma mudança de resultado.
- **Código e teste (escrito antes, só com dados inventados):** `quadro_d39.py`, `camadas_metricas_d39.py` e `programa_fase1_d39.py`; `teste_quadro_d39.py` e `teste_camadas_metricas_d39.py`.

**Não muda:** as linhas acima desta nota, a QF-2, a leitura do nº 358, o nº 367, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: correções que não mudam regra: avisos da QF-4 e da AI-1, porcentagem da homogeneidade, A713 e item 3 da RX-1
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 12: "Correções que não mudam regra: QF-4, só os textos dos avisos; AI-1, os avisos dos 216 e dos 64 postos no quadro; nº 383, a porcentagem só sobre as estações da grade; nº 349, declarar o caso da A713; RX-1, corrigir o item 3 da nota."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

Nenhuma regra, margem, classe ou decisão muda.

1. **QF-4, só os textos dos avisos.** O aviso passa a dizer qual é o caso: "piora estimada acima da margem, sem significância" (e se é porque o IC cruza o zero ou porque o p de Holm não é menor que 0,05); "piora certa (o IC não cruza o zero), dentro da margem"; "não inferioridade não provada: o IC passa da margem". ⚠ Os dois últimos saem só na métrica principal, que é a que decide se a célula entra com aviso. A situação da célula é a mesma de antes.
2. **AI-1, os avisos no quadro.** O QUADRO_AVISOS.csv traz a contagem dos postos da ANA operados pelo INMET por distância à convencional mais próxima: até 1 km, de 1 a 10 km, mais de 10 km e empate. No cadastro gravado são 216, 236 e 64; o quadro mostra os da rodada. ⚠ Os dias que aparecem ao lado são os retirados na leitura, antes do corte da data final.
3. **Nº 383, a porcentagem da homogeneidade não concluída.** Passa a ser só sobre as estações da grade, em colunas próprias. A contagem total, com as guardadas e as de série curta, continua.
4. **Nº 349, a automática A713.** Ela tem duas convencionais no mesmo ponto (83204 e 83770) e pode contar como dois pares na calibração da radiação solar do Sudeste, se as duas tiverem 365 dias de insolação em comum com ela. A conta não muda.
5. **RX-1, item 3 da nota do nº 369, corrigido.** Aquele item diz que a região do pixel muda "só os pixels perto da divisa entre regiões, e só se o método escolhido tiver ajuste por região" e que não muda a validação. Não é só isso. A mesma região também: diz em que pixel entram os ajustes do vento do BR-DWGD; põe o pixel da estação no estrato por região que decide no §4; e separa as contagens por região. ⚠ Tamanho estimado na conferência de 24/12, e não medido na grade: perto de 3% dos pixels com a região trocada (20 de 706 pontos com a UF já gravada), sobretudo entre o Norte, o Nordeste e o Centro-Oeste.
6. **Código e teste (escrito antes, só com dados inventados):** `quadro_d39.py`, `programa_fase1_d39.py` e `angstrom_d39.py` (só o texto); `teste_quadro_d39.py`.

**Não muda:** as linhas acima desta nota, salvo o item 3 do nº 369, que o ponto 5 corrige, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: RX-1, região do pixel pela malha de estados do IBGE
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 13: "RX-1, região do pixel: usar a malha de estados do IBGE se eu trouxer o arquivo antes da primeira ida com dado real; depois disso, vale a regra de hoje até o fim desta rodada, e se conta quantos pixels mudariam."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

- **Se a malha chegar antes da primeira ida com dado real:** a região de cada pixel passa a ser a do estado em que o centro dele cai, na malha de estados do IBGE (BR_UF_2024).
- **Se chegar depois:** vale a regra de hoje (a região da estação com UF mais próxima, nº 369) até o fim desta rodada, e a malha só serve para contar quantos pixels mudariam.
- **Nos dois casos** sai o REGIAO_DOS_PIXELS.csv, com a regra que valeu, o número e a % de pixels que mudam, e de que região para qual.
- **Hoje a malha não está no projeto:** sem ela, nada muda. O SHA-256 do arquivo é registrado no FONTES.md quando ele chegar, e o programa confere antes de abrir.
- **Leituras declaradas (⚠), para rever:** (1) o pixel cujo centro não cai em nenhum estado, por diferença de contorno entre as malhas, fica com a regra de hoje e é contado; (2) a região das estações não muda: a UF delas vem do cadastro (RE-1); (3) quem roda diz se a malha chegou antes da primeira ida, e sem isso o programa para.
- **Código e teste (só com dados inventados):** `mascara_d39.py` e `grade_meses_d39.py`; `teste_mascara_d39.py` e `teste_grade_meses_d39.py`. ⚠ Aqui o teste foi escrito junto com o código, e não antes.

**Não muda:** as linhas acima desta nota, salvo a RX-1 do nº 369 no caso que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: SB-1 lado a lado, com o método já escolhido
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 14: "SB-1 lado a lado: a conta só com o status 1 e a com 0, 1 e 2 repetem o controle de qualidade, as contagens e a validação cruzada só do método já escolhido, sem refazer a escolha do método. É só leitura e não decide nada. Escrever o código com dados inventados. Isto encerra a suspensão deste item do meu "pode" de 24/12, 00:24:53 UTC."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

Depois da decisão da rodada principal, a rodada pode fazer mais duas contas da precipitação: uma só com os dias de status 1 da ANA convencional, e outra com os de status 0, 1 e 2. Nada decide.

1. **O que se repete em cada conta, na pasta dela:** o controle de qualidade e as etapas até as dobras (P1-P6), as contagens e a validação cruzada, por blocos e de uma estação por vez, só do método já escolhido.
2. **O que não se refaz:** a escolha do método, a dos parâmetros e a das camadas. Cada dobra usa o candidato que a conta principal escolheu para ela.
3. **O que sai:** SB1_SERIES.csv (estações e dias limpos por rede e região), SB1_NORMAIS.csv (estações com normal por região e mês) e SB1_ERROS.csv (viés, MAE e RMSE em mm/dia, por região e no Brasil). Sempre o valor de cada conta e a diferença, em valor e em % da principal. A rodada passa a gravar também o CONTAGEM_SERIES.csv de cada conta.
4. **Leituras declaradas (⚠), para rever:** (1) "método já escolhido" é o que iria para a grade: o método sem satélite e, se o satélite entrou, também ele, cada um à parte; (2) os erros usam só as estações e os dias em comum das três contas, todos com o mesmo peso; (3) o tratamento individual das células (F-1) não entra: a comparação é do método nacional; (4) com o status 2 a rede tem mais vizinhas, e o teste das vizinhas pode reprovar dias de outros postos: essa conta pode ficar com menos dias que a principal; (5) com covariáveis, cada conta lê as suas no Earth Engine, só leitura; (6) as normais mudam junto, porque saem das séries limpas de cada conta.
5. **Como se liga:** extras['comparação_SB1'] = True no programa. O padrão é não fazer. Rodar pede um "pode" próprio, porque lê dado real.
6. **Código e teste (escrito antes, só com dados inventados):** `comparacao_sb1_d39.py` e `programa_fase1_d39.py`; `teste_comparacao_sb1_d39.py`. Com as regras da conta principal, a conta à parte dá os mesmos erros, número por número.

**Não muda:** as linhas acima desta nota, a regra da SB-1, a decisão da rodada principal, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: arquivo da fila da fase 1, para as três primeiras idas
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 15: "Arquivo da fila da fase 1, para as três primeiras idas do roteiro (nº 389): (1) leitura e cadastro; (2) controle de qualidade até a contagem das normais; (3) só as covariáveis, com a parada logo depois delas. As listas dos concorrentes (LC-1 e DT-1), o método do satélite e a data final do CHIRPS são passados por fora do regras_producao_d39.py. Gravar o código, já testado com dados inventados, depois dos itens 3 a 14, sem o arquivo de pedido, para que nada dispare: o único gatilho é o arquivo de pedido, sem horário automático, sem o próprio workflow no gatilho, sem tarefa no fila.py e sem entrada no encadeamento.json. Disparar cada ida pede um "pode" meu, próprio. Isto encerra a suspensão deste item do meu "pode" de 24/12, 00:24:53 UTC."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

O código das três idas do nº 389 (ROTEIRO_FASE1_D39.md) está escrito e testado com dados inventados. Nada dispara: o arquivo de pedido não existe no repositório.

1. **Gatilho.** O `.github/workflows/fase1_d39.yml` só roda quando o `pesquisa/fase1_d39/PEDIDO.json` muda no validacoes-2. Não tem horário, não dispara por mudança nele mesmo, não tem tarefa no fila.py nem entrada no encadeamento.json. Cada ida pede um "pode" próprio do responsável, e o pedido leva as palavras dele e o SHA-256 do código revisado: com outro código, a rodada para.
2. **Primeira ida, "cadastro":** baixa das Releases os arquivos da lista congelada, confere o SHA-256, lê e grava o CADASTRO_PRECIPITACAO.csv. Nada da P1 em diante é calculado. Já avisa se alguma estação está sem camada, sem coordenada conferida ou sem altitude.
3. **Fora da fila:** o responsável roda a célula das marcas do CHIRPS no Colab, com esse cadastro.
4. **Segunda ida, "normais":** com as marcas, o teste das camadas B e C, o controle de qualidade até as dobras, o NORMAIS_CONTAGEM.csv e o CONTAGEM_SERIES.csv; para ali.
5. **Terceira ida, "covariáveis":** só a leitura do ERA5-Land e do CHIRPS no Earth Engine (só leitura), e para logo depois delas, antes da validação cruzada. Se parar no meio, a seguinte continua dos anos já lidos.
6. **Por fora do regras_producao_d39.py, que não muda:** as listas dos concorrentes (LC-1 e DT-1), o método do satélite (MS-1) e a data final do CHIRPS, que é a mesma dos dados de estação, 31/12/2025.
7. **O que sai da máquina:** só os CSV de resumo e as covariáveis nas estações, como artefato, por 90 dias. As séries das estações não saem: o repositório é público. Por isso cada ida refaz a leitura. O robô não grava no repositório nem no Earth Engine, e a credencial só entra na terceira ida.
8. **Leituras declaradas (⚠), para rever:** (1) a ordem que desempata os concorrentes é a do §3, passo 5: referência, krigagem, anomalia, duas etapas, gradiente e ADW com altitude, com o satélite por último na precipitação; (2) as coordenadas e a rede guardada são as do sorteio gravado em 22/12/2026; (3) a estação que a admissão gravada marca "acima de 1,5 grau" da divisa entra como distância infinita, e fica fora; (4) a rodada para depois de 5 horas; (5) o tempo e a memória com os dados reais ainda não foram medidos: é a primeira ida que mede; (6) a decisão das camadas e o CAMADAS_LEITURA_365_DIAS.csv, com erros da referência por fonte, não saem da máquina na segunda ida, e são refeitos nas seguintes; mostrá-los antes é escolha do responsável; (7) a terceira ida lê o Earth Engine um dia de cada vez e pode precisar de mais de uma rodada: cada continuação refaz antes a leitura e o controle de qualidade, com pedido e "pode" próprios. Decide-se depois do tempo da segunda ida.
9. **Código e teste (escrito antes, só com dados inventados):** `rodada_fase1_d39.py`, `programa_fase1_d39.py` (as paradas "cadastro" e "covariáveis") e `fase1_d39.yml`; `teste_rodada_fase1_d39.py`. Hoje não há PEDIDO.json no repositório; quando houver, o teste confere que ele tem o "pode" e todos os campos.

**Não muda:** as linhas acima desta nota, as regras de produção, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: bucket para gravar o SAB_V2 (BK-G), que fecha a E-1 do bucket
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 17: "Bucket, opção BK-G, que fecha a E-1 do bucket (não é a E-1 do item 16): os arquivos entram no Earth Engine por um bucket do Google Cloud Storage, armazenamento padrão, região us-central1. Eu mesmo ativo o faturamento, crio o bucket e o alerta de orçamento, só quando a fase 1 estiver aprovada e antes do ensaio no SAB_SIM. Custo aceito: cerca de US$ 0,88 por mês para cerca de 44 GB, sem contar as operações. Antes de subir os arquivos, me mostrar a estimativa das operações; se a conta passar do que eu tiver visto, parar e me mostrar. A trava do gravar_v2_ee.py continua ligada. Agora, só o texto."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

Só o texto. A E-1 deste item é a do bucket (nota de 22/12/2026, item 14 do adaptador), e não a E-1 da evapotranspiração (nº 415).

1. **Decidido:** os arquivos da gravação entram no Earth Engine por um bucket do Google Cloud Storage, de armazenamento padrão, na região us-central1.
2. **Quem faz e quando:** o próprio responsável ativa o faturamento, cria o bucket e o alerta de orçamento, só quando a fase 1 estiver aprovada e antes do ensaio no SAB_SIM. Nada é criado nem gasto agora.
3. **Custo aceito:** cerca de US$ 0,88 por mês para cerca de 44 GB, enquanto os arquivos ficarem lá, sem contar as operações.
4. **Antes de subir os arquivos:** mostrar a ele a estimativa das operações. Se a conta passar do que ele tiver visto, parar e mostrar.
5. **A trava do `gravar_v2_ee.py` continua ligada.**

**Não muda:** as linhas acima desta nota, nenhum código, nenhuma regra e nenhum número do protocolo. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: leituras e escolhas confirmadas pelo responsável
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 18: "Confirmo como estão, só texto: MB-1, BR-1, BR-4, BR-5, QF-5, QF-6, QF-7, QF-8, as leituras 1 a 3 da LA-3, DC-1, OD-2, NS-1, CS-1, VR-1, AL-F, LP-N, P7 (nº 386, 387 e 388) e as leituras dos nº 349, 365 e 368. A QF-1 e a QF-2 ficam como estão, com as leituras dos itens 7 e 11."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Regra 5: a fase 1 do D39 não rodou; nenhum resultado com dado real foi visto.

Só o texto: tiram o "(rever)" do que segue. Nenhuma regra, número ou código muda.

| O que | Onde está |
|---|---|
| MB-1, pixel do Brasil | nota do nº 369 |
| BR-1, BR-4 e BR-5, leitura do BR-DWGD e pixels sem BR-DWGD | nota do nº 370 |
| QF-5, QF-6, QF-7 e QF-8, leituras do quadro final | nota do nº 371 |
| LA-3, leituras 1 a 3 | nota do nº 374 (código no nº 356); no fim das 10 voltas vale a opção C1 de 24/12 |
| DC-1, duplicata entre camadas no teste das camadas B e C | nota do nº 363 |
| OD-2, a rodada para no par sem regra | Emenda 3, item 2; mantida no nº 378 |
| NS-1, fonte sem nenhuma estação na variável | nota do nº 382 |
| CS-1, coluna do CSIL com aviso | nota do nº 381; código no nº 383 |
| VR-1, valor de `versao` na primeira gravação | nota do nº 380 |
| AL-F, altitudes do SRTM por arquivo | nota do nº 384, no pesquisa/resultados_d39/FONTES.md §11 |
| LP-N, marcas do CHIRPS prontas | nota do nº 385 |
| P7: escolha dos candidatos uma vez só, parada por variável e pedaços por dobra | ROTEIRO_FASE1_D39.md, nº 386, 387 e 388 |
| Leituras declaradas dos nº 349, 365 e 368 | registro/SAB_V2_DECISOES.md |

**QF-1 e QF-2:** ficam como estão, com as leituras a mais dos itens 7 (nº 406) e 11 (nº 410). A CS-1 segue com o aviso até a definição do CSIL ser lida nos PDFs do BR-DWGD (pesquisa/resultados_d39/FONTES.md §8).

**Não muda:** as linhas acima desta nota, nenhum código, nenhuma regra e nenhum número do protocolo. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: código escrito antes de gravar (nº 422 a 424)
**Autorização do responsável:** a mensagem dele de 24/12/2026, 18:29:14 UTC (15h29 de Brasília): "Pode, só texto, num commit só no validacoes-2, com conferência no GitHub: acrescentar uma nota datada no fim do PROTOCOLO_D39_GRADE_PROPRIA.md e outra no fim do PROTOCOLO_D44_REGRA_DE_ACEITE.md, dizendo que o aviso do vento no Sul na montagem, o arquivo da contagem da temperatura mínima maior que a máxima e o código da conferência da OP-6A foram escritos, com o hash de cada commit, e que a contagem da montagem não inclui o que a grade própria já trocou (GRADE_CONTAGENS.csv). Com linha no topo do SAB_V2_DECISOES e no diário. Sem apagar nem mudar regra, sem fila, sem Earth Engine, nada na main. Não é o meu "pode gravar" do V2."

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. Só texto; nenhuma regra, número ou código muda.

Foram escritos, com dados inventados e revisão do decisor-sab, três códigos que estavam por fazer antes de gravar (nº 401, 407 e 408):

- o aviso do vento no Sul na montagem do mês: commit `238e0fc2` (nº 422);
- o arquivo com a contagem da temperatura mínima do ar maior que a máxima: commit `0e4d4ce5` (nº 423). A contagem da montagem não inclui o que a grade própria já trocou antes: essa parte está no GRADE_CONTAGENS.csv;
- o código da conferência da OP-6A, que guarda o hash usado: commit `92a12d63` (nº 424).

Nada aqui é o "pode gravar" do V2.

## Nota datada de 25/12/2026 (nº 439)

Escolha do responsável (25/12/2026, 12:40:07 UTC): a decisão das camadas B e C (§2b.3) só é mostrada ao responsável junto com o quadro final. Nada muda na conta nem na regra, e a decisão continua sem sair da máquina antes disso.

**Nota de 25/12/2026 (nº 445):** vento a 2 m no Sul, onde vier do BR-DWGD: o SAB não publica a tendência de 1961 a 2025, nem a da evapotranspiração de referência que usa esse vento, por causa dos degraus de 1969 e 2006. O valor diário continua. Nenhuma conta nem regra muda.

## Nota datada de 25/12/2026: a credencial do Earth Engine entra também no workflow do banco das covariáveis (nº 450)
**Autorização do responsável:** o bloco único dele de 25/12/2026, 13:32:30 UTC (10h32 de Brasília), item 5: "Banco das covariáveis, do adiantar_v2/1_banco_covariaveis.diff, refeito sobre o commit mais novo, com nota no PROTOCOLO_D39 de que a credencial do Earth Engine, só leitura, entra também no workflow do banco. Sem o pacote e sem a validação cruzada em levas."

O `banco_covariaveis_d39.yml` lê o ERA5-Land e o CHIRPS nos pontos dos cadastros publicados, em todos os dias dos anos pedidos, com a credencial do Earth Engine, só leitura, apagada ao fim de cada trabalho; a saída é o artefato `covariaveis-<rodada>`, por 90 dias. Com isto, muda só o fim da frase do item 7 da nota que descreve as idas ("e a credencial só entra na terceira ida"): ela entra também no banco. Nenhum dado de estação entra ou sai, e nada é gravado no repositório nem no Earth Engine.

**Não muda:** as contas, o leitor (JD-1, LP-1, PS-1), as margens, as sementes, o sorteio gravado e os módulos da lista da QV-4. Nada roda sem o `PEDIDO_BANCO.json`, com "pode" próprio. Regra 5: a validação cruzada não rodou; nenhum resultado de concorrente com dado real foi visto.

## Nota datada de 25/12/2026: radiação solar fora da faixa física, na grade própria (nº 452)
**Autorização do responsável:** o bloco único dele de 25/12/2026, 13:32:30 UTC (10h32 de Brasília), item 6: "Radiação solar da grade própria (já escolhido por mim no bloco de 14 itens): cortar no valor de céu claro e subir para 3% do topo da atmosfera o que ficar abaixo, antes da evapotranspiração de referência, contando os casos por região e mês. Só na grade final; o BR-DWGD fica como está. Reabre a leitura do nº 343."

- Na grade própria, antes do déficit de pressão de vapor e da evapotranspiração de referência: a radiação solar acima da de céu claro (FAO-56, eq. 37) é cortada nela, e a abaixo de 3% da radiação no topo da atmosfera (eq. 21) sobe para 3%. Os dois casos são contados por região, no arquivo de contagens do mês.
- **O que substitui:** a leitura do nº 343 de que o valor fora da faixa "não é ajustado e é contado", agora para a radiação solar.
- ⚠ Dois detalhes que o texto dele não fixa, decididos pela recomendação: os 3% sobem ao primeiro múltiplo de 0,01 MJ/m²/dia (o passo da banda), para o valor gravado não ficar abaixo do limite; no pixel sem altitude não há céu claro, e o teto não se aplica. No passo de 0,01, o valor gravado pode ficar até 0,005 MJ/m²/dia acima do céu claro.

**Não muda:** o BR-DWGD, os módulos da lista da QV-4, as margens, as sementes, o sorteio gravado e a validação cruzada. Regra 5: a grade final ainda não foi feita com dado real. Nada aqui é o "pode gravar" do V2.

## Nota datada de 25/12/2026 (nº 469): a ida "normais" em duas partes

Escolha do responsável: o toque dele, em 25/12/2026, 20:22:07 UTC (17h22 de Brasília), na opção "Acelerar e dividir em duas" do cartão "Dividir a ida em duas partes para não estourar o tempo?" (texto da opção: "Muda sua escolha de hoje cedo: a decisão das fontes extras sai da máquina, cifrada com senha sua. Duas idas de 3 a 4 h. Agora só gravo; cada ida pede seu "pode".").

1. **Parte 1, "camadas":** a leitura e o teste das camadas B e C (§2b.3). Para antes de aplicar a decisão. O LOG e os resumos não dizem o que foi aprovado.
2. **Parte 2, "normais":** a leitura e tudo o que a segunda ida já fazia depois do teste, com o resultado do teste trazido da parte 1. Se os dados, as regras ou o código não forem os mesmos, para e avisa; não refaz o teste.
3. **O que muda no texto anterior:** na nota das três idas (nº 389), o item 7 ("O que sai da máquina") e o item 8 (6); e a nota do nº 439. O resultado do teste das camadas passa a sair da máquina, só num arquivo cifrado (AES-256, senha no segredo SENHA_CAMADAS do GitHub, criada pelo responsável), por 90 dias, para as idas "normais" e "covariáveis".
4. **O que não muda:** a decisão das camadas só é mostrada ao responsável com o quadro final; as séries das estações não saem da máquina; nenhuma regra, margem, semente ou conta; os 9 módulos da QV-4; cada ida pede um "pode" próprio. A ida única continua possível no código.
5. **Regra 5:** a escolha foi feita só pelo tempo das etapas. Nenhuma contagem nem decisão das camadas foi vista: a ida do nº 448 parou antes do NORMAIS_CONTAGEM.csv.

Nada aqui é o "pode gravar" do V2.

## Nota datada de 26/12/2026 (nº 480): o que sai da máquina na validação cruzada (P7)

**Autorização do responsável** (26/12/2026, 11:39:13 UTC, 08h39 de Brasília, no chat do projeto): "Não está clicavel pois está bloqueado então faça o recomendado". Respondia à explicação da pergunta "o que uma máquina pode entregar para a outra, protegido por senha", cuja recomendada era "Só os erros por estação" ("sai apenas o resultado da prova. Os dados das estações não saem."). O cartão da mesma pergunta, que ele não conseguia tocar, dizia: "Séries não saem. Reabre, só nisso, sua regra. Usa a senha das camadas. Cada parte relê tudo. Registro no GitHub, só texto."

1. **Passam a poder sair da máquina**, além dos CSV de resumo, das covariáveis nas estações e do resultado cifrado do teste das camadas (nº 469): os pedaços da validação cruzada e a marca dos dados. Os pedaços levam, por estação, as medidas de erro usadas para escolher os candidatos e, na validação de fora, o erro de cada dia, com o cadastro das estações.
2. **Só cifrados**, com a senha do segredo SENHA_CAMADAS (AES-256, como no nº 469), como artefato do GitHub, por 90 dias, para os trabalhos seguintes da mesma validação. Sem a cifra, nada disso sai. A cifra dos pedaços entra no arquivo da fila da validação cruzada, ainda por escrever.
3. **As séries das estações continuam sem sair**, inclusive os dados prontos (P1 a P6). Cada trabalho refaz a leitura e o controle de qualidade.
4. **O que muda no texto anterior:** o item 7 da nota das três idas (nº 389), só nisto; e a senha do nº 469 passa a cifrar também os pedaços. O nº 414 (as séries não saem) continua valendo.
5. **Não muda:** nenhuma regra, margem, classe, semente, conta ou código; a decisão das camadas só é mostrada com o quadro final; cada ida pede um "pode" próprio. Nada roda.
6. **Regra 5:** a validação cruzada não rodou e nenhum erro dela foi visto. A escolha é só de execução.
7. **Continua valendo:** conferir a licença de cada fonte antes de guardar os pedaços em artefato (nº 388; ROTEIRO_FASE1_D39.md, nota "P7 em pedaços por dobra", item 7). Esta nota não dispensa isso.
8. **Leituras declaradas (⚠, rever):** o cartão não dizia, e fica dito aqui: o erro é o de cada dia, com o cadastro; os pedaços levam também a escolha dos candidatos, as contagens, os dados da máquina e o manifesto (nome, chave e SHA-256 das partes); os 90 dias são os do nº 469. A marca dos dados é um código SHA-256 dos dados já conferidos, sem nenhum valor.

⚠ Declarado: a licença de repasse das fontes não está toda conferida (`pesquisa/resultados_d39/RASCUNHO_LICENCAS.md`); com os erros de todas as estações, quem tivesse a senha talvez pudesse deduzir parte dos valores medidos (não testado).

Nada aqui é o "pode gravar" do V2.

## Nota datada de 26/12/2026: a contagem de séries fica na máquina (nº 483)

Autorização: a mensagem dele de 26/12/2026, 14:36:57 UTC (11h36 de Brasília), no chat do projeto, passo 2 (texto inteiro no registro/SAB_V2_DECISOES.md, nº 482). Só muda o que sai da máquina.

1. O CONTAGEM_SERIES.csv (estações e dias por variável, rede e região) deixa de sair nos resumos: por rede e região, ele deixa deduzir a decisão das camadas B e C, que só é mostrada ao responsável com o quadro final (nº 439).
2. Ele continua sendo gravado dentro da máquina, e a SB-1 lado a lado continua lendo-o dali.
3. Muda, só nisto, o item 4 ("Segunda ida") e o item 7 ("os CSV de resumo") da nota das três idas (nº 389).
4. Não muda nenhuma regra, margem, classe, semente ou conta. Nada roda.
5. ⚠ Declarado: esta nota não garante que o resto que sai não dê pista nenhuma. Antes de qualquer próxima ida que publique resumos, conferir se o que ela publica revela a decisão (não conferido).

Nada aqui é o "pode gravar" do V2.

## Nota datada de 26/12/2026: uma parte até a P7 só é refeita quando muda o código que faz a conta dela (nº 485)

Autorização: a mensagem dele de 26/12/2026, 14:58:30 UTC (11h58 de Brasília), no chat do projeto (texto inteiro no registro/SAB_V2_DECISOES.md, nº 485). Só muda a execução.

1. **O que decide se uma parte gravada até a P7 continua valendo** (leitura, teste das camadas, P1 a P6, marca dos dados, escolha e erro de fora da P7 e os pedaços dela) passa a ser o SHA-256 do código que faz a conta: o `programa_fase1_d39.py` e tudo o que ele importa, direta ou indiretamente, entre os módulos que o SHA do código inteiro já cobre, menos o que só é usado depois da P7 (`quadro_d39`, `grade_meses_d39`, `brdwgd_d39`, `individual_d39`, `series_curtas_d39`, `comparacao_sb1_d39`, `mascara_d39`, `metricas_autor_d39` e o que só eles importam). Os dados e as regras continuam entrando na chave como antes.
2. **O pacote das camadas** (nº 469) leva esse SHA no campo `conta_sha256` do `CAMADAS.json`.
3. **Muda, só nisto,** o item 2 da nota do nº 469 (a palavra "o código") e a regra comum do `ROTEIRO_FASE1_D39.md` ("o mesmo commit").
4. **Não muda:** o pedido de cada ida continua exigindo o SHA-256 do código inteiro; as partes da P8 em diante continuam refeitas com qualquer mudança de código; nenhuma regra, margem, classe, semente ou conta.
5. ⚠ Mudar o `programa_fase1_d39.py`, o `rodada_fase1_d39.py` (o banco das covariáveis o importa), o `decidir_volume_d39.py` ou outro módulo da conta continua refazendo todas as partes até a P7 (o banco das covariáveis tem chave própria, nº 478). Por isso o código que ainda falta da rodada final, se entrar depois da ida "camadas", tem de ficar em arquivo novo e sem que nenhum módulo da conta o importe.
6. **Regra 5:** a validação cruzada não rodou e nenhum erro dela foi visto.

Nada roda. Nada aqui é o "pode gravar" do V2.

## Nota datada de 26/12/2026, 14h38 de Brasília (nº 489): o que sai da rodada final (decisão dele, antes de qualquer erro da validação cruzada)

Autorização: a mensagem dele de 26/12/2026, 17:38:07 UTC (14h38 de Brasília), no chat do projeto: "Decisão 1 (licenças), opção A. Decisão 2 (o que sai), opção A. Decisão 3 (limites físicos), opção A. Decisão 4 (leitura no Earth Engine), opção A. Valem os textos completos do arquivo SUAS_DECISOES. Não é o meu "pode gravar" do V2." Texto completo da opção, que ela manda valer: "Decisão 2, opção A. Pode registrar, antes de qualquer erro da validação cruzada ser visto, o que sai da rodada final do D39, por 90 dias: (1) abertos, só se o quadro final terminar: CONTAGENS_P7, NORMAIS_CONTAGEM, SERIES_CURTAS, GRADE_CONTAGENS e os QUADRO_*, menos QUADRO_PIXELS e QUADRO_AVISOS; deste sai uma cópia sem códigos de estação; (2) linha feita de uma só estação ou um só pixel sai só cifrada; (3) todo o resto, inclusive QUADRO_PIXELS, QUADRO_AVISOS completo, listas com código de estação, a grade diária e as partes entre máquinas, só cifrado com a minha senha; (4) se a rodada parar antes do quadro final, sai tudo só cifrado, e o LOG não mostra código de estação nem contagem; (5) as séries das estações não saem. Nota datada no PROTOCOLO_D39, topo do SAB_V2_DECISOES e diário, só texto, no validacoes-2. Não é o meu "pode gravar" do V2."

**Regra 5:** a validação cruzada não foi disparada e nenhum erro dela foi visto. ⚠ Fica um risco não testado: deduzir um valor por subtração (Brasil menos as regiões). Nada roda.

## Nota datada de 26/12/2026, 14h38 de Brasília (nº 490): Earth Engine, só leitura, na rodada final (decisão dele)

Autorização: a mensagem dele de 26/12/2026, 17:38:07 UTC (14h38 de Brasília), no chat do projeto: "Decisão 1 (licenças), opção A. Decisão 2 (o que sai), opção A. Decisão 3 (limites físicos), opção A. Decisão 4 (leitura no Earth Engine), opção A. Valem os textos completos do arquivo SUAS_DECISOES. Não é o meu "pode gravar" do V2." Texto completo da opção, que ela manda valer: "Decisão 4, opção A. Pode usar a credencial do Earth Engine, só leitura e apagada no fim, no arquivo da rodada final do D39 (altitude do pixel, covariáveis dos pixels e BR-DWGD), com nota no PROTOCOLO_D39 e registro, no validacoes-2. Nada é gravado no Earth Engine."

Acrescenta a rodada final aos lugares em que a credencial é usada (antes, só a terceira ida e o banco). Nada roda.

## Nota datada de 26/12/2026 (nº 492): o CSIL passa a ser calculado

Pela autorização permanente dele (nº 487) e pela definição dos PDFs do BR-DWGD que ele trouxe em 25/12 (nº 467): **CSIL é o CSI dos dias abaixo do percentil 5 do medido** (Xavier et al. 2016, doi 10.1002/joc.4518, p. 2649, eq. 15), e o CSIH, dos dias acima do percentil 95. Deixa de sair o aviso "CSIL sem definição na fonte (CS-1)". É só leitura: não decide nada, nenhuma margem, classe ou veredito muda. ⚠ Na precipitação, quando o percentil 5 é 0 (muitos dias sem precipitação), nenhum dia fica abaixo dele e a coluna sai vazia. **Regra 5:** o quadro final não rodou.

## Nota datada de 26/12/2026, 16h55 de Brasília (nº 496): cópias a mais de 1 km (opção A) e reabertura da AI-1 só nisto
**Escolhas do responsável**, em dois cartões, na conversa "Auditar dados e código antes do V2": às 19:55:22 UTC, "A: retirar séries e anos repetidos", na pergunta "Retirar da grade própria as séries repetidas a mais de 1 km?" (texto ao lado no cartão: "Vale o texto da opção A do arquivo. Pede código novo e repetir a ida das camadas (cerca de 2h40, com pode próprio)."); às 19:55:27 UTC, "Sim, reabrir a AI-1 só nisto", na pergunta "Aplicar a mesma regra aos postos ANA/INMET a mais de 10 km?" (texto ao lado: "Os 20 pares que são cópia seguem a regra da opção A ou C. Vale o texto da AI-1 que está no arquivo."). O arquivo é `DECISAO_COPIAS_MAIS_DE_1KM.md`, da auditoria de 26/12; os dois textos vão abaixo, como estavam nele. O "pode" próprio da ida "camadas", que os textos citam, veio depois, pela autorização ampliada (nº 495).

**Texto da opção A:**
```
Cópias a mais de 1 km no D39, opção A. Decido, antes da validação cruzada:
(1) duas séries da mesma variável a mais de 1 km, a qualquer distância, são cópia com 365 dias ou mais em comum e 99% ou mais de dias idênticos, nas tolerâncias já fixadas; na precipitação, também com 90% ou mais de idênticos nos dias em que uma das duas passa de 0,5 mm.
(2) Se a série toda não for cópia, o mesmo teste vale em cada ano civil com 292 dias ou mais em comum (293 no bissexto), e saem só os dias em comum desses anos.
(3) Até 10 km, fica a série que as regras em vigor já preferem; sem regra para o par, a de mais dias com dado e, no empate, a de menor código.
(4) Acima de 10 km, fica a que tem maior correlação média, nos dias copiados, com as 5 estações mais próximas da grade fora do par, com 365 dias ou mais em comum (nas variáveis do ar, com os desvios da média do mês); sem como calcular, vale o item 3.
(5) Nenhuma coordenada muda. A rede guardada não se sorteia de novo; a guardada sem nenhum dia sai. No teste das camadas vale a DC-1.
(6) Ficam como estão os pares da AI-1 a mais de 10 km. Eles, os meses copiados fora destes critérios e as coordenadas em graus inteiros vão como aviso e lista no quadro final.
Isto muda, só nestes pares, o limite de 1 km das l.59-60 e l.404-416 do PROTOCOLO_D39. Fica declarado que os pares já foram vistos e que nenhum erro da validação cruzada foi visto.
Pode gravar isto em nota datada no PROTOCOLO_D39, no topo do SAB_V2_DECISOES e no diário, no validacoes-2, com revisão do decisor-sab. O código vem depois, fora dos 9 módulos da QV-4, com teste antes. A validação cruzada espera. A nova ida "camadas" tem "pode" próprio. Não é o meu "pode gravar" do V2.
```

**Texto da AI-1:**
```
Reabro, só nisto, a AI-1 (nº 323): os postos da ANA operados pelo INMET a mais de 10 km da convencional deixam de "ficar como estão" quando forem cópia pela regra das cópias a mais de 1 km, e seguem essa regra. Os outros ficam como estão, com aviso. Pode gravar em nota datada no PROTOCOLO_D39, no topo do SAB_V2_DECISOES e no diário, no validacoes-2, com revisão do decisor-sab. Não é o meu "pode gravar" do V2.
```

Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. O item (6) da opção A vale com a mudança da AI-1: os postos da ANA operados pelo INMET a mais de 10 km que forem cópia seguem a opção A; os outros ficam, com aviso. Regra 5, o que já tinha sido visto: os 297 pares (586 estações; 45 a mais de 20 km; 74 a mais de 10 km), contados pela auditoria com os valores lidos das estações. A ida "camadas" 51976620493 tinha terminado, com o resultado cifrado e não aberto; nenhum erro da validação cruzada tinha sido visto.

## Nota datada de 26/12/2026, 17h25 de Brasília (nº 499): ele não quer gastar com bucket; a BK-G fica superada

Mensagem dele de 26/12/2026, 20:00:15 UTC (17h00 de Brasília), no chat do projeto: "Eu não quero gastar com bucket". Com isso, a BK-G (item 17 do código único de 24/12/2026, nº 416; nota datada de 24/12 acima) fica **SUPERADA**: o V2 não usa bucket pago. O texto antigo fica como histórico. A E-1 do bucket (por onde os arquivos entram no Earth Engine) volta a ficar **em aberto**. Em estudo, **sem escolha dele**: uma tabela temporária no BigQuery no modo gratuito (sandbox). Nada foi testado, criado ou ligado, e o teste com o BigQuery não está autorizado. A trava do `gravar_v2_ee.py` continua, e esta nota não é o "pode gravar" do V2.

## Nota datada de 26/12/2026, 17h55 de Brasília (nº 498): leituras das cópias a mais de 1 km, fixadas antes da ida
Pela autorização ampliada (nº 495; regra 0d), com a recomendação do decisor-sab. Nenhum erro da validação cruzada foi visto. O código é o `pesquisa/sab_v2/copias_d39.py`.
- Item (4): a vizinha serve com 365 dias ou mais em comum com a série toda. O r usa os dias copiados, com pelo menos 365 deles em comum com a vizinha na cópia da série toda e 292 (293 num único ano bissexto) na cópia por ano; sem isso, vale o item 3. Com menos de 5 vizinhas, usam-se as que houver. Redes fora da grade (RG-14) não servem de vizinha, nem as guardadas, nem, no teste das camadas, as camadas B e C.
- Item (3): "mais dias com dado" no vento são os do diário (velocidade do vento a 2 m, 22 horas ou mais), como na DF-1 das duplicatas; os valores comparados são os da velocidade medida.
- Precipitação sem nenhum dia acima de 0,5 mm em comum não é cópia. Os pares são tratados do mais perto para o mais longe.
- Nas automáticas, os "dias em comum" são os do diário; a janela do dia tira as mesmas datas e fica com as outras do ano.
- A radiação solar estimada pela insolação entra depois desta etapa e não passa pelo teste de cópia.
- A guardada que ficar sem nenhum dia sai, e as gêmeas dela continuam fora da grade (na AI-1 elas voltam): é a leitura mais conservadora.
- Item (6): faltam no quadro final a lista dos meses copiados fora destes critérios, a das coordenadas em graus inteiros (já calculada na etapa das cópias) e a dos pares da AI-1 a mais de 10 km que ficam. O quadro passa a receber as séries da leitura, antes das duplicatas e das cópias. A definição de "mês copiado" é fixada antes de o quadro rodar.

## Nota datada de 26/12/2026, 20h29 de Brasília (nº 503): o V2 vai ao Earth Engine por um bucket só de passagem
**Escolha do responsável**, num cartão, na conversa "Gravar o V2 sem pagar bucket", às 23:27:10 UTC (20h27 de Brasília): "Bucket só de passagem", na pergunta "Escolher o caminho do V2 até o Earth Engine sem gastar?" (texto ao lado: "Previsto US$ 0, sem garantia: podem ser centavos, ou US$ 0,88 por mês se a limpeza falhar. Automático. Você cria o bucket depois.").
- A E-1 do bucket (reaberta no nº 499) fecha assim: cada mês entra no bucket, o Earth Engine lê, o programa confere e o arquivo é apagado. Leitura nossa: a BK-G (nº 416) volta a valer só nesta forma, de passagem; os US$ 0,88 por mês deixam de ser custo aceito e viram só o risco se a limpeza falhar; continuam a região us-central1 e a estimativa das operações mostrada a ele antes de subir.
- O projeto tem conta de faturamento (tela do Google mostrada por ele). O teste com o BigQuery, só com números inventados, teve o "pode" dele num cartão (22:25:57 UTC, "Pode testar o BigQuery") e não foi feito: as rodadas 52018932028 e 52019163643 pararam na conferência da cobrança, sem criar tabela.
- O cartão definiu só o caminho. Continuam só dele: criar o bucket e o alerta de orçamento (depois da fase 1 aprovada), apagar os temporários, aceitar a grade sem cifra nesse bucket (nº 489) e o "pode gravar".
- Falta no `gravar_v2_ee.py`, antes do ensaio: teste do `enviar_gcs`, parada pela estimativa das operações e limpeza do bucket. A trava continua ligada. Contas e condições do plano: `SEM_BUCKET.md`, nos arquivos do projeto (rascunho).

## Nota datada de 27/12/2026 (nº 507): o banco das covariáveis começa em 1950, e os dias de antes de 1961 entram na validação cruzada
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d): "Se uma ida falhar, corrija a causa e repita uma vez; se falhar de novo, pare e me avise."

- **O que houve:** a validação cruzada (P7, rodada 52068502374, nº 505) falhou nos 15 primeiros trabalhos com "parte banco 1945: não está gravada ou o SHA-256 não bate". Há estações, entre as das dobras, as guardadas e as séries curtas, com dias observados antes de 1961, e o banco das covariáveis só tinha 1961 a 2025. A falha foi na leitura das covariáveis, antes de qualquer conta da P7: nenhum erro foi calculado. A rodada foi cancelada.
- **Correção:** o banco passa a ler o ERA5-Land desde 1950, o primeiro ano dele. Dia de antes de 1950 sai sem covariável, como o `leitor_covariaveis_d39.ler` já fazia quando não há imagem. Na conta, muda só o `banco_covariaveis_d39.py`; o leitor, os pontos, a data final e o raio não mudam, e os anos de 1961 a 2025 não são lidos de novo.
- **Leitura declarada (⚠):** os dias de estação de antes de 1961 entram na P7, como o código já previa (não há corte por baixo; o `recorta` só corta depois de 31/12/2025; IH-1: "na série inteira"). A frase da l.1068 sobre os dias de antes de 1961, "que a grade não usa", é sobre a grade, que começa em 1961.
- **Leitura declarada (⚠):** antes de 1950 (e em 01/01/1950, na precipitação), na krigagem e no satélite o candidato com o ERA5-Land não prevê; na anomalia, o dia sem previsão fica com a da referência (S-1). Na escolha entre os candidatos, cada um é avaliado nos dias que ele prevê (`krigagem_d39.py`, `_de_dentro`); na comparação entre os concorrentes entram só os dias que os dois têm (`decidir_volume_d39.py`). Regra 5: nada foi ajustado olhando erro; nenhum erro da P7 existe ainda.
- **Teste, com dados inventados:** `pesquisa/sab_v2/teste_banco_anos_antigos_d39.py` (falhou antes da correção e passa depois): o banco dá os mesmos valores e vazios que o `ler`; a rodada inteira com estações desde 1949 dá a mesma escolha, os mesmos erros e o mesmo quadro pelo banco, pelo `ler` e nos pedaços da fila.


## Nota datada de 27/12/2026 (nº 511): teste a mais da precipitação nas estações ANA telemétricas da rede guardada, com dados de 2000 a 2025 (regra escrita antes de qualquer erro)
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), com a recomendação do decisor-sab. Só texto: nada roda. O disparo e a saída aberta de qualquer resultado pedem "pode" próprio dele.

**Regra 5, o que já foi visto:** só a contagem de dias por estação (nº 510). Nenhum erro da validação cruzada nem da rede guardada existe. As telemétricas da ANA de 2026 já foram comparadas com o SAB_V1 (D32 e V1.9).

1. **O que é:** só leitura, resultado separado. Não muda a rodada principal, o sorteio, a lista congelada, o quadro final, nenhuma escolha de método, classe, pixel pendente ou margem, e não é refeito para melhorar o número. O resultado é relatado qualquer que seja.
2. **Estações:** as 64 ANA telemétricas dos 63 locais guardados que só têm telemétrica (`pesquisa/ana_guardadas/contar_dias.py`, `so_telemetricas`). Nenhuma sai nem entra à mão.
3. **Dados:** precipitação do serviço público da ANA, de 01/01/2000 a 31/12/2025, baixada de uma vez, com o SHA-256 de cada resposta. Dia = soma do dia civil do DataHora, com 22 horas ou mais com dado, deslocamento 0 e aviso (l.721). Ano sem resposta depois de 4 tentativas fica sem dado e é contado. São dados fora da lista congelada: não entram na grade. A frase da l.726 ("não são baixados de novo") é sobre o fuso dos dados de 2026 e segue valendo.
4. **Controle de qualidade:** o mesmo do D39 para a estação guardada, com os módulos como estão (nenhum muda): vizinhas só da grade (RG-11), sem homogeneizar (HG-1), data corrigida pela DS-1 (17-A), com a conta sem a correção ao lado. Roda à parte: dela só se aproveitam as séries das 64; o que mudar nas outras estações é contado e não é usado. A telemétrica que for cópia de uma estação da grade pelas regras das duplicatas ou do nº 496 sai deste teste, contada.
5. **O que se compara:** a grade própria final e o BR-DWGD do quadro final, os dois no pixel de 0,1° que contém a estação, nos mesmos dias. A grade própria é a do método final de cada pixel (§5 incluído), antes de o BR-DWGD entrar nos pixels pendentes; os pendentes são contados.
6. **CHIRPS:** se o satélite entrar na grade, os meses marcados pela VZ-1 saem das duas grades. As marcas das 64 são calculadas antes, com as mesmas listas e a mesma regra; sem elas, o teste não roda.
7. **Unidade e mínimo:** o pixel, com 365 dias distintos ou mais (QF-2), só no período 1991–2025 (os dados começam em 2000). Resultado para o Brasil e para cada região com 10 pixels ou mais; nas outras, só o número de pixels, sem erro.
8. **Métricas:** as seis do quadro (|viés| em %, com o valor em mm ao lado, r, KGE, NSE, MAE e RMSE), a diferença grade própria − BR-DWGD, IC 95% por blocos de 2° com 2.000 sorteios e a semente 20261217, e o p de Holm numa família própria: por métrica, os estratos do item 7. As métricas do autor saem só como leitura. Ao lado, só como leitura: o RMSE do total mensal (meses com 90% dos dias ou mais e no máximo 3 seguidos faltando) e a conta sem os pixels com pluviômetro da lista congelada ou da lista do autor do BR-DWGD, quando houver, a até 1 km da estação.
9. **Classes:** as do D38 são escritas só como leitura; não aprovam nem vetam.
10. **O que sai:** as séries da ANA não saem da máquina. Tudo o mais sai só cifrado, com a senha dele, por 90 dias. A tabela agregada do item 7 só sai aberta com um "pode" dele, sem código de estação e sem linha de um só pixel (como no nº 489). O LOG não mostra código de estação nem erro.
11. **Quando:** uma vez, depois do quadro final pronto e gravado, com os métodos já fixados. Falha do programa corrige-se sem mudar esta regra. O código fica em `pesquisa/ana_guardadas`, fora de `pesquisa/sab_v2`, com teste antes, só com dados inventados.

**Limites declarados (⚠):** a janela do dia da telemétrica (0 a 24 h do relógio do serviço) não é a da grade (10 a 10 UTC), o que piora as medidas diárias das duas grades; a DS-1 escolhe o dia que mais concorda com as vizinhas da grade própria, e por isso a conta sem a correção sai ao lado; no quadro final a previsão é no ponto da estação, e aqui é a do pixel: os números não se somam nem se comparam direto; são poucas estações, e o resultado não representa cada região; não se sabe se o autor do BR-DWGD usou telemétricas.

**Não muda:** as linhas acima desta nota, a lista congelada, o sorteio, as margens, as sementes, os módulos da lista da QV-4 e a conta da validação cruzada. Nada aqui é o "pode gravar" do V2.

## Nota datada de 27/12/2026 (nº 513): duas leituras a mais na rede guardada, com o valor do pixel nas duas grades (regra escrita antes de qualquer erro)
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), com a recomendação do decisor-sab. Motivo: a pergunta dele de 27/12/2026, 13:20:40 UTC, na conversa do artigo, sobre de onde vêm os erros e quais dados foram comparados. Só texto: nada roda.

**Regra 5, o que já foi visto:** só contagens (locais guardados e a distância deles aos pluviômetros da lista do autor do BR-DWGD). Nenhum erro da validação cruzada nem da rede guardada existe. A comparação do SAB_V1, que em 1961–2025 é o BR-DWGD, com 626 estações do INMET já foi vista (D23).

1. **O que é:** só leitura, resultado separado. Não decide nada e não é refeito para melhorar o número. É relatado qualquer que seja o resultado.
2. **Leitura 1, pixel contra pixel:** as estações da rede guardada que entram no quadro final, nas oito variáveis dele. Compara a grade própria final com o BR-DWGD do quadro final, os dois no pixel de 0,1° que contém a estação, nos mesmos dias. A grade própria é a do método final de cada pixel (§5 incluído), antes de o BR-DWGD entrar nos pixels pendentes; os pendentes são contados.
3. **Leitura 2, locais sem pluviômetro da lista do autor:** a mesma conta da leitura 1, só na precipitação e só nos locais guardados em que nenhuma estação tem pluviômetro da lista do autor a até 1 km, pela coordenada, e que não têm estação do INMET (o autor usa a rede do INMET). Pela contagem da conversa do artigo (não conferida aqui), são 69 locais antes de tirar os do INMET; vale a regra, não o número. Ao lado: os demais locais guardados com precipitação; e só os locais da leitura 2 sem pluviômetro da lista a até 10 km.
4. **Medidas:** as mesmas séries da estação guardada do quadro final (QC, sem homogeneizar, data corrigida pela DS-1). Se o satélite entrar na grade, os meses marcados pela VZ-1 saem das duas grades. O vento do BR-DWGD no Sul é o do quadro final.
5. **Unidade, períodos e mínimo:** o pixel, com as estações da leitura juntas e 365 dias distintos ou mais no período (QF-2); 1961–1990 e 1991–2025. Resultado para o Brasil e para cada região, só com 10 pixels ou mais; nos outros, só o número de pixels, sem erro.
6. **Métricas:** as seis do quadro (|viés| em %, com o valor na unidade ao lado, r, KGE, NSE, MAE e RMSE), a mediana entre os pixels de cada grade e a diferença grade própria − BR-DWGD. Nas temperaturas máxima e mínima do ar, o |viés| é em °C, com a % ao lado. IC 95% por blocos de 2°, 2.000 sorteios, semente 20261217. O p de Holm é de família própria: por leitura e conjunto, período, variável e métrica, com os estratos do item 5.
7. **Classes:** as do D38 são escritas só como leitura; não aprovam nem vetam.
8. **O que sai:** tudo só cifrado, com a senha dele, por 90 dias (nº 489, item 3). As duas tabelas agregadas só saem abertas com um "pode" dele, sem código de estação e sem linha de um só pixel, depois de conferido se dá para deduzir valor por subtração. As séries não saem. O LOG não mostra código de estação, contagem nem erro.
9. **Lista do autor:** sem licença conhecida; não vai ao repositório, a Release nem ao LOG (AL-F). O modo de levar a marcação dos locais à máquina é fixado antes da rodada; se algo tirado da lista tiver de subir ao GitHub, mesmo cifrado, pede "pode" dele. Sem a marcação, a leitura 2 não roda, e a leitura 1 roda.
10. **Quando:** uma vez, depois do quadro final e da grade prontos, com os métodos já fixados, de preferência na mesma rodada, sem leitura nova no Earth Engine. O código fica fora de `pesquisa/sab_v2`, com teste antes, só com dados inventados, e revisão do decisor-sab. Falha do programa corrige-se sem mudar esta regra.

**Limites declarados (⚠):** na leitura 1, o BR-DWGD foi feito com muitas destas estações, o que o favorece; a estação mede um ponto e o pixel tem cerca de 11 km, nas duas grades. Na leitura 2, "sem pluviômetro da lista a até 1 km" não prova que o autor não usou a estação: a lista tem 14.170 postos e o produto cita 15.116, e a coordenada pode diferir; são poucos locais, não sorteados para isto, e não representam o Brasil nem cada região. Os números não se somam aos do quadro final, que é no ponto da estação.

**Não muda:** as linhas acima desta nota, a QF-1, o nº 511, a lista congelada, o sorteio, as margens, as sementes, os módulos da lista da QV-4 e a conta da validação cruzada. Nada aqui é o "pode gravar" do V2.

## Nota datada de 27/12/2026 (nº 514): o que sai aberto da ida "covariáveis"
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d). É a conferência que o item 5 da nota do nº 483 manda fazer antes de qualquer ida que publique resumos. Só muda o que sai da máquina, e para menos.

**O que foi conferido, no código:** na ida "covariáveis" a decisão das camadas B e C já está aplicada quando são feitos quatro dos CSV de resumo: NORMAIS_CONTAGEM.csv (estações por variável, região e mês), DIAS_SEM_STATUS_ANA.csv e COVARIAVEIS_RELATORIO.csv (com código de estação) e CONFERENCIA_DIA_INSOLACAO.csv. Comparados com o cadastro e a admissão, que são públicos, os três primeiros podem deixar deduzir a decisão, que só é mostrada ao responsável com o quadro final (nº 439). O quarto não foi examinado a fundo e fica pela mesma cautela.

1. Na ida "covariáveis", dos resumos só sai o RESUMO_RODADA.json (pedido, onde parou e por quê, tempo e memória de cada etapa e parte, versões, e quatro contagens feitas antes da decisão: cadastro das marcas, marcas do CHIRPS, estações só com dado depois da data final e estações fora do próprio pixel). Os outros CSV continuam sendo feitos e ficam na máquina, que é apagada no fim.
2. Nas outras idas nada muda. A ida "camadas" para antes de aplicar a decisão, e nenhum desses quatro CSV é feito nela; a duração das etapas pode dar uma pista fraca, já declarada no `tempo_d39.py`. ⚠ A ida "normais" ainda publicaria o NORMAIS_CONTAGEM, o DIAS_SEM_STATUS_ANA e o CONFERENCIA_DIA_INSOLACAO: não está prevista de novo e, se for, esta conferência vem antes.
3. Nesta ida, muda o item 7 ("os CSV de resumo") da nota das três idas (nº 389). O que sai da rodada final continua sendo o do nº 489.
4. O código da conta não muda: só o `fase1_d39.yml` e o teste `teste_rodada_fase1_d39.py`.
5. ⚠ Declarado: o LOG da ida não foi examinado frase a frase; se ela parar com aviso do protocolo, o motivo da parada sai no LOG e no RESUMO_RODADA.json, e pode citar contagem, código de estação ou fonte. Parte da contagem das normais de 25/12/2026 já está no registro (nº 473). A contagem das normais com o código das cópias (nº 496) só será vista com o quadro final (nº 489).

Nada aqui é o "pode gravar" do V2.

## Nota datada de 27/12/2026 (nº 518): a data final vale também depois da correção da data (DS-1)
Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. **Autorização:** regra 0d (nº 495) e o pedido dele de 27/12/2026, 18:03:15 UTC: "Então confira tudo de forma bem detalhada". Regra 5: a ida "covariáveis" (rodada 52132692319) parou antes da validação cruzada; nenhum erro foi calculado.

- **O que muda:** na leitura declarada (2) da nota de 24/12/2026 sobre a data final, sai o trecho "e segue no controle de qualidade e na validação cruzada". A medida que a DS-1 leva de 31/12/2025 para 01/01/2026 sai logo depois do deslocamento, antes do controle de qualidade, também no teste das camadas e na conta da SB-1. É no máximo 1 dia por série de precipitação, contado num aviso da rodada; não vai ao REPROVADOS.csv.
- **Por quê:** a rodada usa só dados até 31/12/2025, e nem o banco das covariáveis nem o CHIRPS dela têm 01/01/2026. Foi isso que parou a ida, e a validação cruzada pararia no mesmo lugar.
- **O que não muda:** na série com a data adiantada um dia, o 31/12/2025 de verdade está gravado em 01/01/2026, já saiu na leitura e não volta. Nas guardadas, a conta sem a correção (17-A) mantém o 31/12/2025 da data lançada; as duas contas podem diferir em 1 dia.
- **Código e teste:** `encadeamento_volume_d39.py` e `programa_fase1_d39.py`; `teste_data_final_deslocamento_d39.py` repete a queda sem a data final e passa com ela. Os módulos da QV-4 não mudam. O código da conta muda: a ida "camadas" é refeita; o banco das covariáveis continua valendo.

## Nota datada de 27/12/2026 (nº 519): o variograma da krigagem só percorre as estações que têm a variável
Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. **Autorização:** a mesma do nº 518. Regra 5: nenhum erro da validação cruzada foi calculado.

- **Só a execução muda.** As dobras têm as estações de todas as variáveis (perto de 9.700), e fora da precipitação perto de 1.000 têm a variável. O variograma percorria todos os pares, e os que não têm valor somavam zero. Agora só entram os pares em que as duas estações têm valor. A LC-1 (v), a VG-1 e a KN-1 não mudam.
- **Igualdade:** saída igual bit a bit, salvo a variável com um só dia na rede inteira (diferença na 16ª casa), que não acontece com dado real. Conferido com dados inventados: `teste_krigagem_volume_d39.py`, com 60 estações sem a variável no grupo, e 51.243 casos sorteados na revisão, sem nenhuma diferença.
- **Tempo, com valores inventados:** 400 dias de temperatura máxima do ar em 9.700 estações, 1.036 com valor: de 54,7 s para 0,6 s (−54,1 s) por variograma. Um pedaço inteiro da escolha da krigagem dela, no tamanho real e em 4 processos: 6,1 min. Antes, só os 20 variogramas do pedaço levariam perto de 300 min, com limite de 348 para o trabalho todo.

## Nota datada de 27/12/2026 (nº 521): a anomalia e o gradiente gastam menos memória
Acrescentada no fim do protocolo, sem apagar nem mudar nenhuma linha acima. **Autorização:** a mesma do nº 518. Regra 5: nenhum erro da validação cruzada foi calculado.

- **Só a execução muda.** Na anomalia da precipitação, a rede da ocorrência usa a mesma tabela de dias com dado da rede dos valores e guarda 0 ou 1 em 1 byte. Na anomalia e no gradiente das variáveis do ar, as somas da regressão da altitude de cada treino são feitas uma vez, antes de dividir as estações entre os processos, e não uma vez em cada um. Nenhuma regra, conta, margem ou candidato muda (PO-1, GR-1, NG-1, S-1 e ZD-1 iguais).
- **Igualdade:** bit a bit, com dados inventados: `teste_krigagem_volume_d39.py` e 84 saídas na revisão, contra o código do nº 519.
- **Por quê:** no tamanho real, com valores inventados e em 4 processos, um pedaço da escolha da anomalia da precipitação (1 de 60) passava de 15 GB de memória e caía. Agora termina em 27,3 min, com pico de 12,5 GB na máquina. A anomalia da temperatura máxima do ar já cabia antes do conserto (18,2 min, 13,7 GB); a medida dela com ele sai antes de disparar a ida "camadas". Queda por memória para tudo e não se repete (nº 509).
- Os módulos da QV-4 não mudam. O código da conta muda: a ida "camadas" é feita com ele.

## Nota datada de 27/12/2026 (nº 525): três pontos que estavam sem escolha, fixados antes de qualquer erro da validação cruzada

Achados na auditoria de pendências de 27/12/2026, pedida pelo responsável (28/12/2026, 00:04:25 UTC: "Audite tudo para que não fique nada para trás como aconteceu agora e caso ficou algo vamos resolver."). Escolhidos pela recomendação, no modo automático dele (regra 0e, nº 524). Regra 5: nenhum erro da validação cruzada foi visto.

1. **Nove postos da ANA com a coordenada em dúvida (COD-1, item 6; nº 313): nesta rodada fica a coordenada da ANA, como o código já faz.**
   - Entre parênteses, a distância da coordenada da ANA até a borda do quadrado de 1° do código e, depois, até a coordenada do GHCN-Daily: 1556007 (92 e 106 km), 1063001 (27 e 67 km, na rede guardada), 2152000 (22 e 33 km), 1249002 (18 e 21 km), 2056007 (3,5 e 11 km), 2856006 (2,0 e 7 km), 344011 (0,9 e 3 km), 969001 (0,7 e 54 km) e 1954004 (0,3 e 6 km). Oito ficam na grade.
   - **Motivo:** a COD-1 já manda valer a da ANA até haver escolha; a do GHCN-Daily não foi provada por documento; mudar agora refaz as marcas do CHIRPS (célula no Colab, com ele), o banco das covariáveis (cerca de 22 h), a ida "camadas" e a ida "covariáveis".
   - **⚠ Aviso, com código a escrever na rodada final, fora da conta:** a lista dos nove, com as duas distâncias, sai no pacote cifrado, e o QUADRO_AVISOS leva a contagem. O 1063001 é apontado na leitura da rede guardada: se a coordenada estiver errada, a grade própria e o BR-DWGD são comparados no pixel errado nesse ponto.
   - **Como desfazer:** trocar as coordenadas ou tirar os nove numa rodada futura, com a conta refeita.
2. **VZ-1 e a escolha de dentro do método com satélite (nº 269, "a levar a ele antes de escrever esse método"): fica como o código faz.**
   - Os estação × mês marcados entram no treino e na escolha de dentro, que é só entre os 8 candidatos do próprio método com satélite. Eles saem da comparação do satélite com os outros métodos (P8) e do teste da quebra de 1981. Se o satélite entrar na grade, saem também do quadro final, nas duas grades, na rede guardada e nas estações da validação cruzada (VZ-1(b) e QF-7).
   - **Motivo:** o candidato é escolhido sem a dobra de fora e julgado nela, só nos meses não marcados. Por isso a escolha de dentro não dá vantagem ao satélite na decisão.
   - **⚠ Limite, a declarar junto do quadro:** o candidato pode não ser o melhor para os lugares e meses em que o CHIRPS não usou a estação. Isso pode prejudicar o satélite na decisão ou, se ele entrar, deixar a grade um pouco pior. O tamanho não foi medido. As marcas são 2.840.028 de 8.174.520 estação × mês possíveis (34,7%, com e sem dado), e nos postos da ANA se concentram de 1981 a 2011.
   - **Como desfazer:** passar as marcas à escolha de dentro numa rodada futura. Isso muda o código da conta e refaz a ida "camadas", a ida "covariáveis" e a validação cruzada inteira.
3. **Cópia lançada com um dia de diferença (item 1 da emenda de 22/12/2026: "olhar as colunas r_info de ±1 dia do pareamento"): não sai da conta nesta rodada; é contada e declarada.**
   - **Motivo:** a regra das duplicatas usa a mesma data, e tirar essas cópias seria regra nova dentro do código da conta.
   - **O que se conta, fixado agora:** entre os pares a até 1 km comparados na etapa das duplicatas, com 365 dias ou mais em comum e "não duplicata" na mesma data, quantos têm, em +1 ou em −1 dia, 99% ou mais de dias idênticos ou, só na precipitação, correlação de 0,99 ou mais. Sai por variável, com o total de pares comparados e quantos têm uma estação da rede guardada.
   - **⚠ Código a escrever na rodada final, fora da conta:** o programa já calcula essas colunas, mas nenhuma saída as grava. A lista com os códigos sai só no pacote cifrado; no QUADRO_AVISOS, só contagens.
   - **⚠ Limite:** até 1 km, a cópia não deixa a validação cruzada otimista, porque as estações do mesmo sítio saem do treino (GD-1); ela só pesa em dobro na grade. A mais de 1 km, a cópia com um dia de diferença não é procurada por nenhuma regra (a do nº 496 também usa a mesma data). Se houver, a validação cruzada fica um pouco otimista ali, e isso não está medido.
   - **Como desfazer:** regra própria numa rodada futura.

**Não muda:** o código da conta, a lista congelada, o sorteio, as margens, as sementes, os módulos da QV-4 e a conta da validação cruzada. **Falta, antes da rodada final:** o código dos avisos dos itens 1 e 3, com teste antes e revisão do decisor-sab. Nada aqui é o "pode gravar" do V2.

## Nota datada de 27/12/2026 (nº 528): o que é "mês copiado" e as três listas do item (6) da nota do nº 496
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), com a recomendação do decisor-sab. A nota do nº 498 mandava definir "mês copiado" antes de o quadro final rodar. Só aviso e lista: nada sai da grade e nenhuma conta do quadro muda.

**Regra 5:** nenhum erro da validação cruzada foi visto, e nenhuma lista foi feita com dado real.

1. **Mês copiado:** duas séries da mesma variável, de estações diferentes, a qualquer distância, num mês civil de 1961 a 2025, com 80% ou mais dos dias em comum (23 de 28; 24 de 29 ou 30; 25 de 31) e 99% ou mais deles idênticos (num mês, todos), nas tolerâncias das duplicatas. Dia com dado como nas cópias; datas e valores da leitura, antes do deslocamento.
2. **Precipitação:** 5 dias ou mais em comum em que uma das duas passa de 0,5 mm. Com 1 a 4, o mês idêntico só é contado à parte; sem nenhum, não é cópia. **Outras variáveis:** 5 valores diferentes ou mais, contados na primeira estação do par, nos dias em comum, para não contar sensor parado. ⚠ Os mínimos de 5 dias e de 5 valores são proposta, sem fonte no projeto.
3. **Quem entra:** os pares em que as duas séries ficaram na grade ou na rede guardada. Fica fora o que a regra das cópias já tirou. O vento é comparado a 2 m. ⚠ Na radiação solar, a tolerância é metade do maior dos menores intervalos das duas séries, e a estimada pela insolação não entra.
4. **Cada linha traz:** as duas estações, a distância (até 1 km, de 1 a 10 km, mais de 10 km), os dias em comum, os dias com precipitação e se uma das duas é da rede guardada. Este último caso é destacado a ele, porque a estação guardada deixaria de ser independente naquele mês.
5. **Coordenadas em graus inteiros:** as da etapa das cópias que têm série na grade ou na rede guardada.
6. **Postos da AI-1 a mais de 10 km:** posto, convencional, distância, dias que ficam e o que houve (fica; saiu a série ou anos pela regra das cópias; saiu por outro motivo).
7. **O que sai (nº 489):** as três listas têm código de estação e só saem cifradas (LISTA_MESES_COPIADOS.csv, LISTA_GRAUS_INTEIROS.csv e LISTA_POSTOS_AI1_LONGE.csv). No QUADRO_AVISOS vão só contagens.
8. **Código:** `listas_copias_d39.py` (novo) e a chamada no `quadro_d39.py`, com `teste_listas_copias_d39.py` e `teste_quadro_d39.py`. Nenhum módulo da conta muda. ⚠ Tempo e memória só medidos com dados inventados (9.000 estações, 1 ano, 2 processos: 4 s e 201 MB).

Nada aqui é o "pode gravar" do V2.

## Nota datada de 27/12/2026 (nº 529): a rodada final em cinco etapas na fila, e o que sai de cada uma
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), que inclui a grade em partes e o código que falta. O que sai segue a decisão dele do nº 489, e o Earth Engine, só leitura, a do nº 490. Só código e teste com dados inventados: nada é disparado.

**Regra 5:** nenhum erro da validação cruzada foi visto. Dividir em etapas só muda a execução: as contas, os sorteios e as chaves são as do programa.

1. **Por que dividir:** ler o BR-DWGD de 65 anos e fazer a grade diária dos 780 meses não cabe nos 360 minutos de um trabalho. Medido com valores inventados (73.013 pixels, 4.500 estações de precipitação e 700 das outras, só a conta, sem a leitura do Earth Engine): um mês da grade leva de 0,4 a 0,5 min no método de referência e de 4,2 a 5,2 min no caso mais pesado, com 3 meses ao mesmo tempo e pico de 5,9 a 8,1 GB na máquina; o arquivo do mês tem 60 a 61 MB, perto de 47 GB nos 780; sugestão de 40 blocos.
2. **As etapas:** (a) *decide*: junta a validação cruzada, decide os métodos, prevê a rede guardada e diz em que pixels o BR-DWGD é lido; (b) *anos*: um pedaço dos 65 anos do BR-DWGD, sem os dados das estações; (c) *quadro*: roda o quadro até as trocas do tratamento individual (§5) e deixa a grade só preparada; (d) *bloco*: um pedaço dos meses da grade; (e) *fecha*: junta os meses e roda o quadro inteiro, com a grade pronta. Menos a (b), cada trabalho refaz a leitura e o controle de qualidade.
3. **O que impede misturar rodadas:** a marca dos dados (nº 480), a chave das partes e a chave dos meses. Peça que falta, de outro código ou de outros dados para a rodada; nada é refeito calado.
4. **Entre as máquinas** viajam só partes cifradas (nº 489, item 3): da decisão em diante, com o BR-DWGD nos pixels das estações, os erros da rede guardada e a grade. As séries das estações, a leitura e o controle de qualidade não saem.
5. **O que sai aberto**, só da etapa *fecha* e só se o quadro final terminar: os CSV da lista do nº 489, item 1. Linha com contagem de estações ou de pixels igual a 1 fica só no pacote cifrado (item 2); aqui isso vale para qualquer das contagens da linha, mais do que a letra. ⚠ No QUADRO_DEGRAU_ENTRE_METODOS a contagem é a dos pares de pixels na divisa; a média "nos pixels trocados" não diz de quantos pixels é. Do QUADRO_AVISOS sai uma cópia em que o código de estação é trocado por um aviso.
6. **Cifrado:** todos os CSV, a decisão das camadas e dos métodos (DECISOES.json) e o LOG inteiro. **No LOG do GitHub**, só o nome, a hora e a duração das etapas, a memória, a reserva em disco e o disco livres, os números das rodadas e dos processos e, numa parada, o tipo do erro e o lugar do programa (arquivo, linha e função), sem a mensagem (item 4).
7. **Malhas do IBGE:** baixadas do IBGE em cada trabalho, com o SHA-256 do FONTES.md §7. A de estados chegou antes da primeira ida (nº 420), e por isso a região do pixel sai dela (RX-1).
8. **Pedido:** `pesquisa/fase1_d39/PEDIDO_FINAL.json`, que ainda não existe: os campos do PEDIDO_CV.json, a rodada da validação cruzada, o número de blocos da grade e o de blocos de anos. Só entra depois de a validação cruzada terminar bem.
9. **⚠ Declarado:** a memória, o disco e o tempo com dado real não foram medidos (o disco da etapa *fecha* é conta: com 20 blocos ela pede perto de 63 GB livres antes da leitura, senão para no começo); a falha das séries curtas (CT-1, só leitura) não para a rodada, e nesse caso o SERIES_CURTAS.csv fica só no pacote cifrado; uma leitura do Earth Engine cortada no meio pode parar o trabalho, que então se repete; as causas do tratamento individual não são passadas e saem como "a anotar" (F-1); a lista de estações do autor do BR-DWGD continua fora (nº 406); deduzir um valor por subtração (Brasil menos as regiões) não é testado (nº 489); as leituras dos nº 511 e 513 não estão neste código.
10. **Código:** `fila_final_d39.py` (novo), `final_d39.py`, `grade_meses_d39.py` e `brdwgd_d39.py`, `fila_final_d39.yml` e `fila_final_etapa.yml`; testes em `teste_fila_final_d39.py`. Nenhum módulo da conta muda.

Nada aqui é o "pode gravar" do V2.
