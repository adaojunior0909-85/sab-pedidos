# Protocolo D9: escoamento superficial nunca acima da chuva do dia

Fixado em 30/11/2026, **antes** de rodar o teste (`pesquisa/escoamento/d9_extrair.py` e `d9_metricas.py`). Nada aqui
muda depois de rodar.

## Por quê (decisão do responsável, 30/11/2026)
O pedido TESTE-0015 (Pato Branco e Cascavel, 01/11 a 14/12/2026) trouxe escoamento superficial maior que a chuva do
dia em 04-05/11 e 21/11/2026 (até 204 mm de escoamento com 92 mm de chuva num pixel de Pato Branco). Nos dias de
1961-2025 isso acontece em cerca de 29% dos pixel-dias (K26, `ESCOAMENTO.md`). O responsável decidiu que **o escoamento
superficial não pode passar da chuva do dia**: a enxurrada sai da chuva que cai naquele dia (no Brasil não há neve
derretendo). Até aqui essa condição era só um aviso no dicionário. A partir deste protocolo ela é **obrigatória**, e o
teste só escolhe **como** cumpri-la.

O escoamento **subsuperficial** não entra: é a água que drena de dentro do solo e pode, sim, passar da chuva do dia
(dias secos depois de semanas de chuva). Ele continua como está (a correção "teto2" da K26 segue como decisão à parte).

## Causa (já medida)
- Dias de 1961-2025: a chuva é a observada (BR-DWGD, janela 12-12 UTC) e o escoamento é do ERA5-Land, gerado pela
  chuva **do modelo** (janela 00-24 UTC), multiplicado na leitura pelo fator SMAP/ERA5 (teto 5). Onde o modelo choveu
  e o pluviômetro não, sai escoamento sem chuva. Alinhar as janelas não resolve (teste 1 de `ESCOAMENTO.md`).
- Dias de 2026 (ERA5-Land calibrado, motor V1.7) e previsão: mesma fonte, mas a chuva é calibrada e o escoamento não.
- Contra a vazão dos rios (CAMELS-BR, 512 bacias, 1981-2018), o escoamento total entregue fica 35% abaixo do rio
  (KGE mediano 0,31); o coeficiente do ERA5 aplicado à chuva observada (M3) ficou com viés de -15% e r 0,86, com o
  mesmo KGE (0,30) (`pesquisa/resultados_escoamento/RESULTADOS.md`). Esses números já eram conhecidos ao escrever
  este protocolo; por isso a regra abaixo é de **não inferioridade** e vale para métodos que ainda não foram medidos.

## Etapa 0: auditoria antes da validação (pedido do responsável)
Antes de testar qualquer correção, conferir a cadeia inteira, pixel a pixel e dia a dia, **dado bruto × gravado ×
entregue** (`pesquisa/escoamento/d9_auditoria.py`, só leitura):
- **A:** os 50 pixels do TESTE-0015 nos dias Provisorio_ERA5 (01-21/11/2026): o CSV entregue × o banco gravado × o
  ERA5-Land bruto (`DAILY_AGGR`: chuva e escoamento do próprio modelo);
- **B:** 300 pontos sorteados no Brasil (semente 2026), dia 15 de cada mês de 1981-1990, 2001-2010, 2021-2025 e 2026:
  chuva gravada × BR-DWGD bruto; escoamento gravado × ERA5-Land bruto; entregue × gravado.

Perguntas: (1) cada etapa reproduz a anterior (a chuva gravada é o BR-DWGD? o escoamento gravado é o ERA5 vezes o
fator esperado? o entregue é o gravado vezes o fator de leitura?); (2) em que etapa o escoamento passa a chuva (no
ERA5 bruto, contra a sua própria chuva, isso deve ser ~0). Uma etapa que não reproduz a anterior é defeito e é
corrigida antes de tudo. A validação abaixo só roda depois que o responsável vir a auditoria.

## Métodos (todos cumprem a condição por construção)
Em cada pixel e dia D, com P(D) a chuva do SAB do dia e S0(D) o escoamento superficial entregue hoje:

- **E0, atual** (referência, não cumpre a condição).
- **E1, teto:** S1(D) = mín(S0(D), P(D)).
- **E2, coeficiente do ERA5-Land do mês:** S2(D) = P(D) × k2, com k2 = escoamento superficial ÷ chuva do ERA5-Land
  no mesmo mês e pixel (`ECMWF/ERA5_LAND/MONTHLY_AGGR`, `surface_runoff_sum` ÷ máx(`total_precipitation_sum`, 1 mm)),
  limitado a 0-1.
- **E3, coeficiente do SAB do mês:** S3(D) = P(D) × k3, com k3 = soma de S0 no mês ÷ máx(chuva do ERA5-Land no mês,
  1 mm), limitado a 0-1 (guarda a calibração do fator SMAP, que o E2 descarta).

Meses sem ERA5-Land mensal ainda publicado (os últimos de 2026 e os dias de previsão) usam o k do mesmo mês do ano na
média de 1991-2020 (mesmo pixel). Isso não é avaliado aqui (o CAMELS vai até 2018) e fica anotado no dicionário.

A chuva efetiva continua chuva − escoamento superficial; com E1, E2 ou E3 ela nunca sai negativa nem zerada à força.

## Avaliação
1. **Contra a vazão dos rios (CAMELS-BR):** a mesma régua do protocolo anterior (512 bacias, 1981-2018, meses com
   pelo menos 25 dias de vazão, total mensal na bacia, pixel pesado pela fração dentro). Compara-se o escoamento
   total = superficial do método + subsuperficial entregue hoje. Métricas por bacia: KGE, viés (%) e r.
2. **Quanto muda a enxurrada:** na mesma amostra, a soma do escoamento superficial de cada método em relação ao E0,
   por mês do ano e por região hidrográfica (só informação).

## Regra de decisão
Um método é **elegível** se, nas três janelas (1981-2018, 1981-1999 e 2000-2018):
- a mediana do KGE não ficar mais de **0,05** abaixo da do E0; e
- a mediana do |viés| não ficar mais de **5 pontos** acima da do E0.

Entre os elegíveis fica o de **maior mediana do KGE** em 1981-2018 (empate até 0,01: o que muda menos a soma da
enxurrada). Se nenhum for elegível, fica mesmo assim o de maior mediana do KGE, porque a condição física é
obrigatória; o resultado registra a perda e o dicionário avisa.

## O que acontece depois
O método escolhido entra **na leitura** (painel e `sab_pedido.py`, como a correção dos dias V1.0): o banco gravado no
Earth Engine não muda. Isso pede versão nova do painel e da rotina dos pedidos, K16 nova e o OK do responsável antes
de ir ao ar. A K26 passa a ter o item "escoamento superficial > chuva" como reprovação obrigatória.

## Emenda 1 (30/11/2026, antes de rodar a validação; a regra de decisão NÃO muda)
Destino do método escolhido, pela regra nova do responsável (`pesquisa/PLANO_SAB_V2.md`): em vez de só na leitura, entra na gravação da V1.8 (dias de 2026 e previsão, no `SAB_V1`) e do `SAB_V2` (1961 em diante), com as auditorias do plano. Até lá, pode entrar na leitura como correção urgente, com K16.

## Emenda 2 (30/11/2026, antes do teste histórico): 1961–1979
O E3 vale de 1961 em diante. Teste histórico contra a vazão de 1961–1979 (CAMELS-BR m³/s → mm) em
`pesquisa/escoamento/hist_escoamento.py`; a regra está no `pesquisa/PLANO_SAB_V2.md` ("Toda a parte histórica").
