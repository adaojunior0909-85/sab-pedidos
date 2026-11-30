# Protocolo D12: escoamento corrigido por um modelo treinado com a vazão dos rios (Brasil todo, região e período)

Fixado em 30/11/2026, **antes** de qualquer treino ou resultado. Pedido do responsável: "não existe alguma
metodologia ou treinamento de dados para reduzir esse erro?" e "para o Brasil todo, por região e por período, para
pegar toda variação de região, mensal, estação e etc". Emenda só antes de rodar a etapa afetada, datada. Só leitura no
Earth Engine. Nada é gravado sem o OK do responsável; o aprovado entra no SAB_V2 (`pesquisa/PLANO_SAB_V2.md`).

## 1. Ponto de partida (a referência a vencer)
**M0 = o escoamento já aprovado:** superficial pelo E3 do D9 (ou o E3L, se o D9-B indicar) e subsuperficial pelo R2
do D11. Contra a vazão de 512 rios (CAMELS-BR, 1981–2018): KGE mediano 0,44, viés −17%, mas pior no Nordeste ocidental
(+95%) e no Parnaíba (+33%). Literatura que motiva o treino: GRUN (Ghiggi et al., 2019, *ESSD* 11:1655), modelo
treinado com vazões medidas que bate com os rios melhor que 13 modelos globais; LSTM regionais (Kratzert et al., 2019;
no Brasil, trabalhos com bacias do CABra e do Rio Grande do Sul).

## 2. O que o modelo aprende
O **fator de correção mensal do escoamento total** de cada pixel-mês: c = escoamento corrigido ÷ escoamento M0.
- Treino na escala da bacia: alvo = vazão observada do mês ÷ escoamento M0 da bacia no mês (em log, limitado a
  [−ln 4; ln 4]).
- Aplicação no pixel: escoamento superficial = chuva do dia × mín(1, k3 × c) (nunca passa da chuva do dia);
  subsuperficial = R2 × c. A forma dia a dia continua a do E3 e do R2; o modelo só ajusta o nível do mês.
- Física obrigatória (conferida na auditoria do V2): superficial ≤ chuva do dia; soma do ano de superficial +
  subsuperficial ≤ chuva do ano + variação de armazenamento do solo (relato quando passar).

## 3. Entradas (as mesmas existem em todo pixel do Brasil, não só nas bacias)
- **Do mês e dos anteriores:** chuva do SAB no mês, no mês anterior e nos 3 e 6 meses anteriores; percentil da chuva
  do mês no próprio lugar e mês do calendário; umidade do solo 0–5 e 0–100 cm (SAB e ERA5-Land) e quanto ela está
  perto do máximo do lugar; ETo e ET real; Tmax e Tmin; escoamento superficial e subsuperficial do ERA5-Land; o k3 do E3.
- **Do lugar (fixos):** relevo e declividade (SRTM); textura e profundidade do solo (mapas de solo do Earth Engine);
  uso e cobertura da terra (o mapa anual disponível no Earth Engine); índice de aridez (chuva ÷ ETo média 1991–2020);
  latitude e longitude **não** entram (o modelo não pode decorar o lugar).
- **Do calendário:** mês (seno e cosseno), para captar a estação.
Nada da vazão observada entra como entrada. Fontes que o Earth Engine não tiver ficam de fora, e isso é dito.

## 4. Modelos candidatos (fixados antes)
- **M0:** o aprovado (sem treino).
- **M1, regressão linear regularizada (ridge)** nas entradas padronizadas.
- **M2, árvores com gradiente (histogram gradient boosting)**, 300 árvores, profundidade máxima 6, taxa 0,05, perda
  absoluta, semente 20261130; sem ajuste de hiperparâmetros olhando o teste.
- **M3, LSTM regional** (fase 2, só se o M2 passar na Etapa C e o ambiente do GitHub comportar; protocolo próprio antes).

## 5. Como se testa (o modelo nunca é avaliado em bacia ou período que viu no treino)
- **V1, bacias novas:** 10 grupos de bacias sorteados (semente 20261130), cada grupo com bacias de todas as regiões;
  treina em 9, testa no 10.º, gira os 10.
- **V2, região inteira de fora:** treina sem uma região hidrográfica da ANA, testa nela; gira as 12 regiões. É o teste
  de lugar sem posto.
- **V3, período novo:** treina em 1981–2010, testa em 2011–2018 (anos de clima diferente).
- **V4, clima atual (se houver acesso):** vazão da ANA de 2019 a 2025 nas mesmas bacias (HidroWeb), com o modelo
  treinado em 1981–2018. Sem acesso, fica de fora e isso é dito.

## 6. Métricas e quebras (tudo relatado, passe ou não)
KGE, viés e correlação por bacia (meses de teste), e mediana entre bacias, quebrados por:
**Brasil; cada uma das 12 regiões hidrográficas; cada uma das 5 regiões do IBGE; cada mês do ano; cada estação
(DJF, MAM, JJA, SON); cada década; classe de umidade (seco, normal, encharcado, como no D9-B); tamanho da bacia (500–
2.000, 2.000–10.000, 10.000–50.000 km²); aridez (úmido, subúmido, semiárido).**

## 7. Regra de decisão (para trocar o M0 por um modelo)
Um candidato substitui o M0 se, **em V2 e em V3** (e em V4, se houver):
1. a mediana do KGE no Brasil subir pelo menos **0,05**;
2. **nenhuma** região hidrográfica com 5 ou mais bacias ficar com a mediana do KGE mais de **0,02** abaixo do M0;
3. **nenhuma** estação do ano ficar com a mediana do KGE mais de **0,02** abaixo do M0;
4. a mediana do |viés| no Brasil não piorar, e em nenhuma região piorar mais de **5 pontos**;
5. na classe encharcado, a mediana de |ln(simulado ÷ rio)| não piorar.
Se mais de um passar, fica o de maior KGE no Brasil em V2. Se nenhum passar, o M0 fica, e as tabelas da seção 6
viram o aviso por região e período no dicionário.

## 8. Auditoria
Teste sintético antes dos dados reais (rios inventados = M0 × um fator conhecido que depende da umidade: o modelo tem
de recuperar o fator nas bacias de teste; rios = M0: o modelo não pode piorar). Conta em dobro do KGE. Conferência de
vazamento: nenhuma bacia de teste no treino da mesma rodada (lista gravada). Sensibilidade relatada: sem as bacias com
regulação ou uso consuntivo acima de 5%.

## 9. Etapas
A. Extração das entradas por bacia-mês (512 bacias, 1981–2018) e por pixel-mês (para aplicar), só leitura.
B. Teste sintético; V1, V2, V3 (e V4); tabelas da seção 6; decisão da seção 7.
C. Se aprovado: mapa do fator c por pixel-mês de 1961 a hoje (meses sem rio usam o modelo), auditoria física e
   inclusão no pacote do SAB_V2.

## Emenda 1 (30/11/2026, antes de qualquer extração ou treino): o maior número de entradas possível
Pedido do responsável: "podemos incluir o maior número de variáveis para reduzir os erros?". A seção 3 passa a ser:

**Nível 1 (existem de 1961 até hoje; entram no modelo principal):**
- **As 19 variáveis do SAB no mês:** chuva, Tmax, Tmin, amplitude, UR, VPD, radiação, vento, ETo, ET real,
  transpiração, déficit, umidade do solo 0–5 e 0–100 cm, temperatura do solo e da folha, escoamento superficial e
  subsuperficial (M0) e chuva efetiva.
- **Memória (o encharcamento):** chuva, ETo e déficit acumulados nos 1, 2, 3, 6 e 12 meses anteriores; umidade do solo
  do mês anterior; percentis no próprio lugar e mês do calendário (chuva, antecedente, umidade).
- **Como a chuva caiu no mês (o "5 dias de chuva e 2 de sol"):** número de dias com chuva ≥ 1, ≥ 10, ≥ 30 e ≥ 50 mm;
  maior chuva de 1 dia e de 3 dias seguidos; maior sequência de dias chuvosos; fração da chuva do mês em dias ≥ 30 mm.
- **ERA5-Land bruto:** chuva, escoamento superficial e subsuperficial, água do solo nas 4 camadas, evaporação.
- **El Niño / La Niña:** RONI do trimestre e a fase.
- **Do lugar:** altitude, declividade, índice topográfico de umidade (onde a água se acumula) e distância vertical à
  drenagem (de mapas hidrográficos do Earth Engine); argila, areia, silte, profundidade do solo e grupo hidrológico do
  solo; uso e cobertura da terra do ano (fração de floresta, lavoura, pasto, área urbana, água); aridez e chuva média
  anual (1991–2020).
- **Calendário:** mês (seno e cosseno).

**Nível 2 (só existem a partir de 2000; modelo separado "2000+", testado à parte):** NDVI e EVI (MODIS), umidade do
solo do SMAP (2015+), armazenamento total de água do GRACE (2002+), chuva do IMERG.

**Regras para as entradas (fixadas antes):**
- toda entrada é calculada do mesmo jeito na bacia e no pixel; latitude, longitude e código da bacia não entram;
- nada derivado da vazão observada entra;
- **teste de ablação:** o modelo é treinado com o Nível 1 inteiro e também só com o núcleo da seção 3 original; o
  Nível 1 inteiro só fica se melhorar o KGE do Brasil em V2 em pelo menos 0,02; o modelo 2000+ só é usado de 2000 em
  diante e só se melhorar o KGE em V3 em pelo menos 0,02 sobre o modelo do Nível 1 no mesmo período;
- importância de cada entrada (por permutação, nas bacias de teste) é relatada, por região e estação;
- fonte que o Earth Engine não tiver fica de fora e isso é dito.

## Emenda 2 (30/11/2026, antes de qualquer extração ou treino)
- **Uso e cobertura da terra:** o mapa anual começa em 1985, não em 1961. De 1961 a 1984 entra o mapa de 1985 (fixo),
  e isso é dito. Sensibilidade relatada: o modelo treinado só com 1985–2018 contra o treinado com o mapa fixo.
- **NDVI e EVI:** não são variáveis do SAB e não entram nos arquivos; seriam só pistas da vegetação (interceptação,
  infiltração, solo exposto na entressafra). Ficam no nível 2 (2000+) e só são mantidos se passarem no teste de ablação
  (KGE +0,02 em V3). As variáveis do próprio SAB que já refletem a vegetação (transpiração, ET real, temperatura da
  folha) estão no nível 1.

## Emenda 3 (30/11/2026, antes de qualquer extração ou treino): mais dados, conjunto de modelos e modelos regionais
Recomendação aceita pelo responsável ("se você acha que pode melhorar pode iniciar"):
1. **Mais bacias no treino:** as 897 bacias do CAMELS-BR, com a marca de interferência (regulação e uso consuntivo,
   área). O **treino** usa todas, com a marca como entrada; a **avaliação** (seções 5–7) continua só nas bacias sem
   interferência (as 512 do D9/D11: área 500–50.000 km², regulação < 10%, uso < 10%), para a régua não mudar.
2. **Mais anos (V4):** vazão da ANA de 2019 a 2025 nas mesmas bacias, se o acesso funcionar; entra no teste V4 e,
   depois da decisão, no treino final.
3. **Conjunto de modelos:** **M4 = média de M1 e M2** (e do M3, se houver), concorrendo pela mesma regra da seção 7.
   Todo modelo entrega também a **faixa de 80%** (percentis 10 e 90 do erro nas bacias de teste, por região e estação),
   que vira coluna de incerteza no SAB_V2 se o modelo for aprovado.
4. **Nacional × regional:** **M2r = um M2 por macrorregião do IBGE** (treinado só com as bacias da região), concorrendo
   com o M2 nacional. No teste V2 (região inteira de fora) o M2r não se aplica (não há bacias da região no treino) e
   usa o M2 nacional; ele concorre em V1 e V3.

## Emenda 4 (30/11/2026, antes de qualquer treino): toda a parte histórica
- A extração das entradas vai de **1960** (memória de 12 meses) a 2025, e o fator c é aplicado de 1961 em diante.
- **V5, teste histórico:** o modelo treinado em 1981–2018 é testado em **1961–1979**, com a vazão do CAMELS-BR em m³/s
  convertida para mm (`pesquisa/dados/camels_d12/vazao_mensal_1961_1979.csv.gz`; 771 bacias, 365 de avaliação com
  ≥ 5 anos). A regra da seção 7 vale também em V5 (itens 2 a 5: nenhuma região nem estação pior que o M0).

## Emenda 5 (30/11/2026, antes de treinar): a extração começa em 1961
O SAB começa em 01/01/1961; 1960 não existe na grade (a extração quebrava em 1960-01). As entradas de memória de
1961 (1 a 12 meses antes) ficam vazias nos meses sem passado suficiente; o treino usa só os meses com todas as entradas
(1962 em diante para a memória de 12 meses), e isso é dito no resultado.

## Emenda 6 (30/11/2026, antes de treinar nos dados reais): detalhes da montagem
- **Área da bacia não entra como entrada** (o pixel não tem área de bacia; entraria um valor que não existe na
  aplicação). Regulação e uso consuntivo entram (no pixel valem 0, a situação natural).
- **Região do IBGE de cada bacia:** a UF do pluviômetro da ANA mais próximo do posto fluviométrico (inventário do D17).
- **Classe de umidade (como o D9-B):** encharcado = percentil da chuva do mês e do antecedente de 3 meses ≥ 0,67, ou
  umidade 0–100 ≥ 95% do máximo da bacia; seco = os dois percentis ≤ 0,33; o resto, normal.
- **Percentis no próprio lugar e mês** usam toda a série de entradas (não usam a vazão).
- **V4** (vazão da ANA 2019–2025) fica fora desta rodada; a regra vale em V2, V3 e V5 (V5 sem o item 1, como na emenda 4).
- Teste sintético (seção 8) passou: com um fator conhecido dependente da umidade, o KGE mediano em V2 vai de 0,75 (M0)
  a 0,99 (M2); com rios = M0, fica igual (0,992 × 0,992).

## Emenda 7 (30/11/2026, 21h, autorizada pelo responsável; ANTES de baixar qualquer vazão de 2019–2025): teste V4
O responsável viu a decisão da seção 7 (fica o M0) e perguntou se a melhora do M2 compensa. A regra da seção 7 **não
muda**: o M0 continua o resultado desta rodada. Para não escolher o resultado depois de ver os números, o M2 passa por
um teste novo, em dados que ninguém olhou, com a regra fixada aqui. A regra serve ao uso real: o modelo final é
treinado com todas as bacias e regiões.
- **V4:** vazão mensal da ANA (HidroSerieHistorica, tipo 3, média do mês; em cada mês fica o nível de consistência mais
  alto), 2019–2025, nos postos do CAMELS-BR, convertida em mm pela área (`area_gsim`). Entram as bacias de avaliação
  com ≥ 36 meses de vazão.
- **Treino:** M2 (mesmos hiperparâmetros e entradas do núcleo) com as 897 bacias e todos os meses com vazão do CAMELS
  (1961–2018). **Física:** o total simulado no mês fica ≤ a precipitação do mês (relatar quantos meses foram cortados).
- **O M2 é adotado no SAB_V2 se, em V4:**
  1. a mediana do KGE no Brasil subir pelo menos 0,05 sobre o M0;
  2. nenhuma região hidrográfica com ≥ 5 bacias ficar com a mediana do KGE mais de 0,05 abaixo do M0;
  3. nenhuma região do IBGE ficar com a mediana do KGE mais de 0,05 abaixo do M0;
  4. a mediana do |viés| no Brasil não piorar, e em nenhuma região hidrográfica piorar mais de 10 pontos.
  Senão, fica o M0. A tolerância de 0,05 (e não 0,02) é fixada antes porque o V4 tem só 7 anos por bacia.
- Teste sintético antes (o M2 com o fator verdadeiro tem de passar; o M2 igual ao M0 não pode passar no item 1).
- Saída: `pesquisa/resultados_d12/V4.md`, escrita sozinha pela fila (`so=d12_d14_v4`).
