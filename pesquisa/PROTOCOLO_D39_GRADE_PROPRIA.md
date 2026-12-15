# D39: grade própria do SAB a partir das estações (proposta registrada em 07/12/2026)

**Situação:** PROPOSTA REGISTRADA. **Nada roda** até a rodada única de decisões (depois do D37). **Nota de situação (12/12/2026):** o fim do D37 foi cumprido, menos o F1–F3 e a releitura de 2026; saiu o quadro do §1 do D38, e a fase 2 do D38 vai para a etapa 1 da rodada única (etapa 1 aprova o que roda, incluindo a fase 1 do D39). Entre 11/12 e 12/12 rodaram, com "pode" explícito do responsável, três testes: `d39_cota_ee` e `d39_evaonline` só de leitura, e `d39_teste_bandas`, que **gravou e apagou** uma imagem de teste em `SAB_SIM/TESTE_BANDAS_V2_2026_01` (248 bandas por imagem: CABE). **Nada da grade em si roda** (nenhuma exportação nem gravação da grade) até a emenda 3 e o "pode" da etapa 1.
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
5. **Armazenamento (float32, sem compressão; 1961–2026 = 24.106 dias).** *[Corrigido em 14/12/2026, só a conta: a grade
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
   com a precipitação dele mesmo.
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
