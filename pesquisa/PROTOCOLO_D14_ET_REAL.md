# Protocolo D14: ET real e transpiração (1961 até hoje)

Fixado em 30/11/2026, **antes** de rodar, a pedido do responsável ("abra para todos já que temos que corrigir").
Só leitura; o aprovado entra na V1.8 (2026) e no SAB_V2 (1961+), com censo por estado e o OK do responsável.

## Por quê
ET real e transpiração vêm do ERA5-Land (calibração por fator). Contra o MOD16 (2016–2021) a ET real concorda pouco
(r = 0,47; Norte 0,06); a auditoria geral não achou violação física (ET real ≤ ETo, transpiração ≤ ET real: 0%).

## Verdades de chão (independentes do ERA5-Land)
1. **Balanço hídrico das bacias** (a melhor régua de nível): ET = chuva − vazão, no ano hidrológico (out–set), nas
   bacias do CAMELS-BR (512 de avaliação; 1961–2018, vazão em mm e em m³/s convertida), onde a variação do
   armazenamento no ano é pequena; relato também em médias de 5 anos.
2. **GLEAM** (CAMELS-BR, ET por bacia, 1980–2018) e **MOD16** (2001+), para o ritmo mês a mês (anomalias).
3. **Torres de fluxo** (FLUXNET/LBA) só se acessíveis sem contornar bloqueio; senão ficam de fora e isso é dito.

## Métodos
- **T0, atual.**
- **T1, escala pelo balanço:** fator por região hidrográfica e mês do calendário = ET do balanço ÷ ET do SAB
  (treino 1981–2010), limitado a [0,5; 1,5], depois ET ≤ ETo.
- **T2, modelo treinado** (como no D12: mesmas entradas, mesmos testes V1–V5), alvo = ET do balanço anual e GLEAM mensal.
- **Transpiração:** a fração transpiração ÷ ET real do ERA5-Land é mantida (o ERA5 troca os nomes das bandas: conferido
  no motor) e aplicada à ET corrigida; relato da fração por bioma contra a literatura (ex.: florestas tropicais ~0,6–0,8).

## Regra de decisão
Substitui o T0 se, nas bacias e períodos de teste (bacias novas, região de fora, 2011–2018 e 1961–1979):
1. a mediana do |viés| do ET anual contra o balanço cair pelo menos **5 pontos percentuais**;
2. a correlação das anomalias mensais contra GLEAM e MOD16 não cair mais de 0,02 em nenhuma região;
3. física: ET real ≤ ETo; transpiração ≤ ET real; ET + vazão ≤ chuva + 10% no ano (relato quando passar).
Se mais de um passar, fica o de menor |viés|.

## Emenda 1 (30/11/2026, antes de rodar nos dados reais): detalhes
- Dados: a tabela bacia-mês do D12 (1961–2025) e a vazão do CAMELS-BR; o **GLEAM** por bacia vem do arquivo 08 do
  CAMELS-BR v1.1 (somado por mês: `pesquisa/dados/camels_d12/et_gleam_mensal.csv.gz`). O MOD16 por bacia fica para uma
  extração à parte; nesta rodada o ritmo é conferido só contra o GLEAM (e isso é dito).
- **T1:** um fator por região hidrográfica (ano todo), do balanço do treino; a versão por mês do calendário não é
  possível com o balanço anual (relato só).
- **T2:** gradient boosting (como o M2 do D12) no log(ET_bal ÷ ET do SAB) do ano hidrológico, limitado a ±ln 2, com as
  entradas do núcleo do D12 (médias do ano) e a chuva, ETo e ET do ano.
- Como o T1 e o T2 só mudam o nível (fator por bacia-ano), a correlação das anomalias mensais não muda (condição 2
  cumprida por construção; relatada). Teste sintético passou (T0 com −20% planted: T2 recupera em V1, V2, V3 e V5; T1
  não corrige quando a região inteira fica de fora, como devia).

## Emenda 2 (30/11/2026, 21h, autorizada pelo responsável; ANTES de baixar qualquer vazão de 2019–2025): teste V4
O T0 continua o resultado da rodada anterior; a regra antiga não muda. O T2 passa por um teste novo, em dados nunca
vistos, com a regra fixada aqui.
- **V4:** anos hidrológicos (out–set) de 2019/20 a 2024/25 com 12 meses de vazão da ANA (como na emenda 7 do D12) e
  do SAB; ET_bal = precipitação − vazão. O T2 é treinado com todas as bacias e anos do CAMELS (1961–2018), depois
  ET ≤ ETo.
- **O T2 é adotado no SAB_V2 se, em V4:**
  1. a mediana do |viés| anual no Brasil cair pelo menos 2 pontos **e** pelo menos 20% do valor do T0;
  2. nenhuma região hidrográfica com ≥ 5 bacias piorar mais de 3 pontos.
  Senão, fica o T0.
- Saída: `pesquisa/resultados_d14/V4.md`, escrita sozinha pela fila (`so=d12_d14_v4`).
