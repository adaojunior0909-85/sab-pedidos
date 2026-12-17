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
     deslocamento da rede; alternativas opostas tiram o trecho com o código "defasagem" (o "descartada" da l.62);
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
