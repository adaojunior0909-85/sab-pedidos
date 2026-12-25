# RASCUNHO (25/12/2026): cinco pontos da Emenda 1 do D40 e o texto da coluna Versao_Algoritmo

Sem decisão. Item 12 do bloco do responsável (25/12/2026, 13:32:30 UTC): "Só rascunho, sem decidir: as opções dos cinco pontos da Emenda 1 do D40 e o texto novo da Versao_Algoritmo." "Recomendação" é só recomendação. Nenhum valor da base Ksat-SSIR-DB foi aberto.

## Cinco pontos (a fixar em nota datada antes de abrir qualquer valor da base)

### 1. Porosidade efetiva (item 2)
A função (ii) usa a porosidade efetiva como entrada.
- **A (recomendação):** recalcular a porosidade efetiva com cada textura (medida, Coleção 3 e Coleção 4), pela função de retenção escolhida. Sem isso, com a função (ii), a condutividade sai quase igual nas três e o veto dela fica vazio. ⚠ Muda o item 2 da Emenda 1, que manda usar a mesma porosidade efetiva nas três: precisa de decisão expressa do responsável, não só de nota.
- **B:** a mesma porosidade efetiva para as três, como está escrito no item 2. Mais simples, mas o veto da condutividade perde o sentido com a função (ii).

### 2. O que é "local elegível" no sorteio (item 7)
- **A (recomendação):** passa na DV-1 e não está no HYBRAS (item 6), tem coordenada do trabalho original (item 8) e tem textura medida. Ter condutividade de laboratório não é exigido, porque as colunas dela só abrem depois do sorteio.
  - ⚠ O item 4 também fecha as colunas de textura até o sorteio. Saber se há textura medida teria de sair do método ou de uma marca sem o valor; e o item 7 só cita os itens 6 e 8, então A acrescenta uma condição a ele.
- **B:** só os itens 6 e 8, sem olhar a textura. Segue o texto ao pé da letra, mas pode sortear blocos sem nada para conferir.

### 3. A semente 20261212
Ela já é a do sorteio de blocos da umidade do solo (D38, fase 2), e o responsável a aceitou "só para este sorteio" do D40.
- **A (recomendação):** manter. São sorteios sobre dados diferentes; uma frase na nota declara o uso nos dois.
- **B:** outra semente para o D40, escolhida por ele antes do sorteio. ⚠ Reabre a semente já aceita por ele em 23/12 (nº 376).

### 4. Linha de controle (item 11)
No ubRMSE de um valor constante, o valor não entra: sobra o desvio das medidas.
- **A (recomendação):** manter o ubRMSE e escrever na nota que a linha de controle é o desvio das medidas (em log10) nos locais de conferência. A pergunta continua a mesma: o mapa de textura explica mais que um número único?
- **B:** comparar também o RMSE, em que o valor da média geométrica conta. Junta o viés, que o item 13 manda não decidir na condutividade.

### 5. Métricas do veto da condutividade de laboratório (itens 13 e 14)
- **A (recomendação):** ubRMSE (margem de 5%) e r (0,02). O viés não decide, pelo item 13; o RMSE sai como leitura.
- **B:** RMSE, ubRMSE e r, as margens todas do item 13. Mais chances de veto, e o RMSE traz o viés de volta.
- **C:** só o ubRMSE.

## Texto da coluna Versao_Algoritmo (dicionário do pedido por e-mail)

Hoje o texto para na V1.5 e não fala do SAB_V2.

- **A (recomendação):** "Versao que produziu o dia. V2.0: SAB_V2, 1961 a 2025. V1.0 a V1.9: SAB_V1 (V1.0 e o historico, com a umidade do solo e o escoamento corrigidos na leitura; as demais sao dos dias provisorios e da previsao). No arquivo mensal, as versoes presentes no mes."
- **B:** o texto de hoje, mais uma frase para cada versão de V1.6 a V1.9 e uma para a V2.0. Fica mais completo e muito mais longo; as frases das V1.6 a V1.9 têm de ser tiradas do registro do motor.

Ligado a isto, e sem "pode" (mudança de código no `sab_pedido.py`, antes de entregar o V2): num dia do V2 a coluna sairia "V1.0" e a Tipo_Dado, "Desconhecido". Opção recomendada para a Tipo_Dado do V2: "Historico_Observado"; a outra é um nome próprio, como "Historico_SAB_V2". Se for a primeira, o texto da Tipo_Dado também muda, porque hoje ele diz "(BR-DWGD)" e o V2 usa a grade própria. O valor "V2.0" gravado no V2 ainda tem de ser confirmado.
