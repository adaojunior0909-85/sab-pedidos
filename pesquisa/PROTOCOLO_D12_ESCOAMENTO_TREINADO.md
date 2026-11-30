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
