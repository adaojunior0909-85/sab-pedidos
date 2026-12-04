# Lista única de decisões pendentes (03/12/2026, ~06h de Brasília)

Pedido do responsável (03/12, 05h58): "analisar o que precisa para após incluir tudo na lista de decisão e vermos cada
uma de forma individual". Base: seção 3 do relatório final da consolidação (arquivos do projeto do Claude,
`consolidacao/relatorio_final.md`), `registro/CONTINUAR_AQUI.md`, `registro/RETOMADA_POS_E5.md`,
`registro/AUDITORIA_PROJETO.md` e os resultados citados em cada ficha (caminho do arquivo ao lado de cada número).

**Como foi feito.** Só leitura. Nada foi disparado, a fila não foi tocada e o Earth Engine não foi usado (a V18E está
rodando). Duas contas novas foram feitas no contêiner, só com arquivos que já estão no repositório: o IC 95% por
estrato do E3 + R2 no histórico (tabela mensal das bacias do D12, `d12_tabela.montar()`) e do M2 no teste V4
(`pesquisa/resultados_d12/v4_bacias.csv`). As duas usam o bootstrap das bacias da regra do D35 (1.000 sorteios, semente
20261201). Os scripts ficaram fora do repositório e não mudam nenhum resultado guardado. Quando um item precisa de
rodada nova, a ficha diz isso, sem rodar.

**Já resolvidos desde o relatório (não entram na lista):** cascata E1–E5 (fichas em `pesquisa/resultados_cascata/`);
escoamento acima da precipitação (defasagem entre meses, `pesquisa/conferencias/ESCOAMENTO_ACIMA_PRECIPITACAO.md`;
vale o balanço de 6 a 12 meses); radiação solar do Norte (fica sem fator: `DECISAO_V18.md`, A não cumprido no Brasil,
−1,2 pontos com IC −1,9 a +1,1); zip de 29/11; notebooks do Drive; semiárido com fator próprio (o passo 3 decidiu por
clima: semiárido −9,4 pontos, IC −11,3 a −6,7, entra com λ = 1, `DECISAO_V18.md`).

## Resultado das decisões (03/12, 09h33 a 09h42; a ficha 1 às 06h08)

Todas as 11 decisões foram tomadas pelo responsável em cartões, uma por uma, com a opção recomendada. A ficha 12 é só
confirmação.

**O que ficou pendente de execução** (nada disto foi feito por esta lista; cada item roda depois da V18E atual, por quem
cuida da fila, regra 8):
1. Ficha 2: mudar o passo 3 (`pesquisa/cascata/sim.py`, V18E) para a transição suave nas divisas e rodar a V18E de novo
   no SAB_SIM. O "pode" é o cartão de 09h33.
2. Ficha 4: rodar `d36_fator_clima` de novo, com o litoral novo, só para o registro (sem Earth Engine). O "pode" é o
   cartão de 09h35.
3. Ficha 10: trocar "chuva" por "precipitação" no `sab_pedido.py` (coluna nova com a antiga por uma versão), no PR da
   versão coordenada da V1.8.
4. Ficha 11: rever a resolução depois da V18E.

**Para o SAB_V2, cada um com "pode" próprio:** conferir a porosidade nos pontos do SMAP e o GLDAS por década (ficha 5);
rodar o M2 no SAB_SIM (6); E3 + R2 no histórico, com aviso no Nordeste (7); D35 de extremos com QM/LOCI (8); F2 pelo
D35 (9).

**Para o dicionário da V1.8:** vento do Nordeste calibrado nas mesmas estações (3); X1 nos extremos (8); a coluna
antiga `Chuva_Efetiva_mm` (10).

## Ordem (da que bloqueia mais para a que bloqueia menos)

| # | Decisão | O que ela bloqueia | Recomendação curta |
|---|---|---|---|
| 1 | Emenda datada da troca das réguas pelo D35 | A legitimidade das fichas 4 a 9, que reabrem decisões tomadas pela régua antiga | Escrever a emenda, com a régua antiga ao lado do D35 em cada caso |
| 2 | D26: degraus nas divisas entre regiões | O pacote V1.8 (a V18E rodando não tem transição suave) | Transição suave antes do "pode gravar" |
| 3 | Vento do Nordeste × 0,825 (o erro é do ERA5 ou da referência?) | O pacote V1.8 (a V18E já leva o fator) | Manter o fator: o erro é do ERA5 de 2026 |
| 4 | D36: precipitação por região ou contínua; refazer com o litoral novo | O pacote V1.8 (precipitação) | Por região; refazer o D36 só para o registro |
| 5 | U0T (D13 etapa B) na V1.8 e no SAB_V2 | Pacote V1.8 e SAB_V2 (umidade do solo) | Fora da V1.8; no SAB_V2 só depois de conferir a porosidade |
| 6 | D12: M2 (escoamento treinado) | Pacote V1.8 ou SAB_V2 (escoamento) | M2 no SAB_V2, com rodada própria; V1.8 fica com o E3 + R2 |
| 7 | E3 + R2 no histórico | SAB_V2 | Entra no SAB_V2, com aviso no Nordeste |
| 8 | D17: extremos X1 ou X2c | Dicionário da V1.8 | X1 com aviso; extremos no SAB_V2 com o QM/LOCI |
| 9 | D21: fusão F2 com pluviômetros | SAB_V2 | Fora da V1.8; testar no SAB_V2 |
| 10 | "Chuva" → "precipitação" nos arquivos entregues | Versão coordenada do `sab_pedido.py` | Trocar textos já; coluna nova com a antiga por uma versão |
| 11 | Fim da resolução (MODIS) | PR `validacoes-2` → `main` | Deixar terminar sozinha; decidir depois da V18E |
| 12 | Falhas antigas d3, d12, d13_v4, d15, d33 | Nada | Só confirmar o encerramento |

---

## Ficha 1. Emenda datada da troca das réguas pelo D35

**O que é.** Em 01/12 o responsável passou a decidir pelo quadro de evidências (D35) no lugar das réguas de passar ou
não passar. D12, D14, D17, D21 e D25 já tinham sido decididos por réguas fixadas antes, e alguns voltam à mesa pelo
D35 (fichas 6 a 9). O protocolo `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` tem as emendas 1 a 3 datadas, mas **não tem uma
emenda que registre a troca em si**: quando foi, por quê e o que fazer com as decisões já tomadas. O item 7 da
auditoria do relatório final marcou isso como o maior risco de método.

**O que os números mostram.** Os casos em que a régua antiga e o D35 discordam já existem:
- D12 (M2): a régua antiga diz "fica o M0" porque o Parnaíba, com 9 bacias, piorou mais de 10 pontos de |viés|
  (`pesquisa/resultados_d12/V4.md`). Pelo D35, o Parnaíba não decide (menos de 10 bacias e bacia não é estrato que
  decide) e o M2 melhora todas as regiões (ficha 6).
- D21 (F2): a régua antiga barra pela detecção no Norte, Nordeste e Centro-Oeste; o |viés| mensal melhora nas 5 regiões
  (ficha 9).
- D17 (X2c): a régua antiga pedia queda de 10% no erro do p99 e o X2c ficou a 0,3 ponto disso (ficha 8).

**Opções.**
1. **Escrever a emenda agora** (recomendada): data e hora da troca (01/12, ~12h30, segundo o relatório da consolidação de 02/12), a justificativa
   (pedido do responsável de olhar os dados como um todo), a lista das decisões tomadas pela régua antiga, e a regra de
   que cada decisão reaberta mostra lado a lado o que a régua antiga dizia e o que o D35 diz, marcada "aplicada depois de
   ver os resultados". Consequência: as fichas 6 a 9 podem ser decididas sem parecer escolha feita depois de olhar. Só
   muda texto do protocolo.
2. **Não reabrir nada:** as decisões antigas ficam como estão e o D35 vale só para o que ainda não tinha sido
   decidido. Consequência: M2, F2 e X2c ficam fora, mesmo com o D35 favorável.
3. **Deixar como está, sem emenda:** consequência: a banca pode ler a troca como ajuste depois de ver os números.

**Recomendação:** opção 1. Não precisa de rodada.

**Decidido (03/12, 06h08, cartão):** opção 1, "Escrever a emenda agora". Feito: emenda 4 em
`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`.

## Ficha 2. D26: degraus nas divisas entre regiões

**O que é.** Fator por região cria salto entre pixels vizinhos de regiões diferentes. A V18E (passo 3, rodando agora) usa
"o menor λ entre região e clima" no pixel (`pesquisa/cascata/sim.py`, `montar_aux`), **sem transição suave**.

**O que os números mostram** (`pesquisa/resultados_d26/BORDAS.md`, diferença entre vizinhos em |ln|, 0,05 ≈ 5%):
- Precipitação: degrau acima do natural em 7 dos 11 meses. Pior caso, setembro: Centro-Oeste/Sudeste 0,054 → 0,394
  (cerca de 39%) e Centro-Oeste/Norte 0,073 → 0,355. A transição suave volta para 0,061 e 0,076.
- Radiação solar: degrau em todos os meses, nas divisas com o Norte (0,002 → 0,061). Com a radiação sem fator na V18E,
  esse degrau some.
- Velocidade do vento a 2 m: sem degrau em nenhum mês.
- A transição suave muda a média da região em 0,2% a 2,1%.
- D25 (`pesquisa/resultados_d25/ESTACOES.md`, INMET, dentro da amostra): com a transição suave, o |viés| da precipitação
  no Centro-Oeste vai de 16,6% (com salto) para 18,0%, ou seja, +1,4 ponto. No Brasil vai de 6,1% para 6,3%. Pela régua
  antiga, "a transição suave não passa". Pela emenda 2 do D35, +1,4 ponto fica abaixo da margem de 3 e não veta
  (régua antiga × D35, aplicada depois de ver, emenda 4).

**Opções.**
1. **Transição suave antes do "pode gravar"** (recomendada): muda o código do passo 3 e exige rodar a V18E de novo no
   SAB_SIM (cerca de 2 a 3 h de asset, como as etapas da cascata). Consequência: sem saltos de até ~39% na precipitação
   nas divisas; a média da região muda até 2,1%.
2. **Gravar sem transição e pôr aviso no dicionário** (recomendação do relatório de 02/12). Consequência: mapas mensais
   com linhas retas nas divisas, visíveis no painel e na capa.
3. **Transição só no SAB_V2.**

**Recomendação:** opção 1, porque a precipitação é a variável mais vista no painel e o salto passa de 10× o natural em
setembro e outubro. **Precisa de rodada nova** (V18E com transição), depois que a V18E atual terminar, e de "pode"
para mudar o código e disparar.

**Decidido (03/12, 09h33, cartão):** opção 1, "Transição suave antes de gravar". A mudança no código do passo 3 e a
nova V18E no SAB_SIM ficam para **depois que a V18E atual terminar**, feitas pela conversa que cuida da fila (regra 8);
nada foi mudado nem disparado por esta lista.

## Ficha 3. Vento do Nordeste × 0,825: o erro é do ERA5 ou da referência?

**O que é.** A V1.8 multiplica a velocidade do vento a 2 m do Nordeste por 0,825. O relatório de 02/12 (item 4 da
auditoria) levantou a dúvida de o problema estar na referência (BR-DWGD) e não no ERA5.

**O que os números mostram.**
- D10, parte EA (`pesquisa/resultados_d10/ETAPA2.md`): comparando 2026 (ERA5-Land calibrado) com os mesmos meses de
  2021–2025 (BR-DWGD), a diferença SAB ÷ estação no Nordeste sobe +20,5% nas automáticas (59 estações, IC +16,2 a
  +29,2%) e +19,3% nas convencionais (18, IC +9,0 a +39,1%). As duas redes concordam, e a estação é a mesma nos dois
  períodos. Logo, quem mudou foi a grade de 2026, ou seja, o **ERA5**.
- D10, parte EC: as quebras do Nordeste (2009-12 e 2011-04) saem como "REFERÊNCIA" porque quem salta são o TerraClimate
  e o ERA5 histórico (−14,8% e −7,9%), não as estações (+0,3% a +1,7%). Os 5 degraus "DADOS" são no Norte (1994-05),
  Centro-Oeste (2000-10) e Sul (1969-10, 1986-02, 2006-01), todos no histórico. **Nenhum é no Nordeste.** A leitura do
  relatório ("todos no vento da referência, Nordeste +20,5%") juntou as duas partes; a parte EA aponta para o ERA5.
- Cascata E3 (`pesquisa/resultados_cascata/E3.md`, INMET convencionais, **dentro da amostra**): Nordeste 1,62 m/s
  observado; o SAB vai de +22,6% para 1,66 m/s (+2,7%). Brasil: |viés| 21,0% → 11,6% (−9,4 pontos, IC −12,4 a −5,4).
  No estrato Nordeste o IC é −24,1 a +3,8 (cruza o zero) e 7 estações pioram mais de 11 pontos.
- Correção dupla: o "era_hora/variância" (K26 rodada 3) não está na V1.8 (entra "numa versão depois", CONTINUAR_AQUI,
  resumo de 29/11), então hoje não há correção dupla.

**Opções.**
1. **Manter o × 0,825 na V1.8** (recomendada; é o que a V18E já faz), com aviso de que foi calibrado e conferido nas
   mesmas estações, e a regra de que o "era_hora/variância" só entra depois de novo teste junto com o fator.
2. **Tirar o fator** e esperar uma fonte independente (fase A2: rugosidade pelo MapBiomas). Consequência: o Nordeste
   fica cerca de +22% acima das estações em 2026.
3. **Fator encolhido (λ = 0,5 ou 0,75)**. Precisa de rodada com validação cruzada por blocos.

**Recomendação:** opção 1. Não precisa de rodada.

**Decidido (03/12, 09h34, cartão):** opção 1, "Manter o × 0,825, com aviso". Nada muda na V18E (ela já aplica o fator).
Fica para o dicionário: o aviso de que o fator foi calibrado e conferido nas mesmas estações; e a regra de que o
"era_hora/variância" só entra depois de novo teste junto com o fator.

## Ficha 4. D36: precipitação por região ou contínua; refazer com o litoral novo

**O que é.** O D36 comparou, fora da amostra (blocos de 5°), o fator da precipitação por região (FR, o da V1.8), por
clima (FK), por clima × região (FKR) e contínuo por pixel (FP). Ele usou a definição antiga de litoral, que mudou em
02/12 às 15h30 (Corumbá, Tabatinga e Ponta Porã saíam "litoral").

**O que os números mostram.**
- D36 (`pesquisa/resultados_d36/FATOR_CLIMA.md`, 514 estações): mediana do |viés| por estação no Brasil F0 19,6%,
  FR 17,8%, FP 16,8%; |viés| do conjunto FR 0,6%, FP 3,5%.
- D30 (`pesquisa/resultados_d30/CONTINUO.md`, outra amostra): Brasil F0 21,9%, FR 25,2%, contínuo 28,8%.
- O litoral **só entra nas linhas "costa"** do D36: o FR é por região e mês, o FK por clima e mês. Pela emenda 1 do
  D35, litoral × interior só é relatado e não veta. Refazer o D36 com o litoral novo muda só essas linhas.
- O passo 3 (`DECISAO_V18.md`) já decidiu a precipitação por região com λ = 1 em todos os estratos (Brasil −5,4 pontos,
  IC −6,0 a −3,5).

**Opções.**
1. **Fica por região (FR) na V1.8; refazer o D36 só para o registro** (recomendada). O D36 lê os artefatos `grandes/`,
   que não descem para o contêiner, então precisa de uma rodada curta na fila (`d36_fator_clima`), sem o Earth Engine e
   depois da V18E.
2. **Fica por região e não refazer o D36**, com nota de que as linhas "costa" usam o litoral antigo.
3. **Trocar para o contínuo (FP).** Consequência: o D30 mostra piora nas estações (25,2% → 28,8%) e seria preciso
   refazer o passo 3.

**Recomendação:** opção 1. **Rodada curta na fila** (só leitura), com "pode".

**Decidido (03/12, 09h35, cartão):** opção 1, "Por região; refazer D36 só p/ registro". A V18E não muda. A rodada
`d36_fator_clima` (sem Earth Engine) fica para depois da V18E, pela conversa que cuida da fila (regra 8).

## Ficha 5. U0T (D13 etapa B): umidade do solo com teto na porosidade

**O que é.** O U0T põe teto na porosidade (`min(U0; porosidade)`). A etapa B não achou método que cumprisse tudo; a
segunda chance (V4) escolheu o U0T "para o SAB_V2". A E5 da cascata testou o U0T em 2026.

**O que os números mostram.**
- E5 de 2026 contra o SMAP L3, independente (`pesquisa/resultados_cascata/E5.md` e `DECISAO_V18.md`, 1.989 pontos):
  ubRMSE **piora** +0,0033 m³/m³ (IC +0,0026 a +0,0040); o |viés| do conjunto vai de 12,7% para 13,9% (0,29 m³/m³
  no SMAP; o SAB vai para 0,25). Nenhum estrato melhora e 15 pioram; o pior é o clima muito úmido (+2,6 pontos).
  Regra do D35: A não cumprido, a correção não entra (λ = 0 na V18E).
- Os dias-ponto acima da porosidade caem de 5,5% para 2,4%, mas não zeram. A porosidade da E5 e a dos pontos do SMAP
  parecem não ser a mesma.
- V4 de 2026 (`pesquisa/resultados_d13/V4.md`, outra montagem, calibração 2015–2025): U0T ubRMSE 0,122 contra 0,124
  do U0; "passou".
- Histórico 2015–2025 (`pesquisa/resultados_cascata/HISTORICO.md`, H3): ubRMSE 0,0647 → 0,0635 m³/m³; dias acima da
  porosidade 6,01% → 0%.
- Falta a conferência da emenda 1 do D13: GLDAS por década (1961–2025) e o degrau de 2015.

**Opções.**
1. **Fora da V1.8; no SAB_V2 só depois de conferir a porosidade e o GLDAS por década** (recomendada). Consequência: a
   umidade do solo de 2026 continua podendo passar da porosidade em alguns dias, com aviso.
2. **U0T na V1.8 como limite físico**, contra o D35, com aviso. Consequência: o erro contra o SMAP piora em 2026.
3. **U0T no SAB_V2 sem mais conferência**, pelo V4 e pelo H3.

**Recomendação:** opção 1. **Precisa de rodada** (porosidade nos pontos do SMAP e GLDAS por década).

**Decidido (03/12, 09h35, cartão):** opção 1, "Fora da V1.8; SAB_V2 após conferir". A V18E não muda (λ = 0 na umidade do solo). Antes do SAB_V2: rodada que confere a porosidade nos pontos do SMAP e o GLDAS por década (emenda 1 do D13), com "pode" próprio.

**Decidido (04/12, 01h29, responsável, depois da conferência de 01h18):** o U0T fica fora; primeiro se trata o degrau de 2015 e o viés seco contra o GLDAS, ponto a ponto (D35, emenda 5, item U). Rodada local de 01h50: 2015 não é degrau especial e o lado é o GLDAS; o viés seco vai ao teste contra o SMAP. Inventário: `registro/TRATAMENTOS_POR_PONTO.md`.

## Ficha 6. D12: adotar o M2 (escoamento treinado)?

**O que é.** O M2 é o escoamento treinado com a vazão de 897 bacias (CAMELS 1961–2018). O M0 é o E3 + R2. Pela régua
antiga ficou o M0.

**O que os números mostram.**
- V4, vazão da ANA 2019–2025, nunca vista (`pesquisa/resultados_d12/V4.md`, 439 bacias): KGE mediano no Brasil 0,45 →
  0,67; |viés| 30% → 17%. A régua antiga vetou pelo Parnaíba (9 bacias; |viés| 16,0% → 29,9%).
- O D33 (`pesquisa/resultados_d12/D33_PARNAIBA.md`) mostrou que o veto some ao tirar uma bacia e não aparece em 2026.
  Em 2026 (240 bacias) o |viés| cai de 35,9% para 25,9%; só o western_ne_atlantic piora (21,3% → 27,4%).
- D35 aplicado ao V4 (conta nova desta análise, depois de ver o resultado; mudança na mediana do KGE e do |viés|,
  IC 95%):

| Estrato | Bacias | KGE (IC) | |viés| em pontos (IC) |
|---|---|---|---|
| Brasil | 439 | +0,23 (+0,20 a +0,26) | −12,5 (−14,2 a −9,8) |
| Centro-Oeste | 51 | +0,31 (+0,18 a +0,34) | −23,5 (−29,7 a −13,8) |
| Nordeste | 72 | +0,24 (+0,03 a +0,57) | −7,2 (−19,0 a +2,8) |
| Norte | 34 | +0,17 (+0,07 a +0,26) | −12,3 (−17,4 a +0,2) |
| Sudeste | 163 | +0,35 (+0,26 a +0,41) | −11,3 (−16,8 a −7,5) |
| Sul | 119 | +0,10 (+0,07 a +0,14) | −11,6 (−14,3 a −8,7) |
| semiárido | 11 | +0,42 (−0,31 a +1,37) | −0,4 (−11,1 a +14,8) |
| subúmido seco | 42 | +0,72 (+0,20 a +1,24) | −19,0 (−26,7 a −5,5) |
| subúmido úmido | 235 | +0,30 (+0,23 a +0,35) | −14,8 (−17,6 a −10,4) |
| úmido | 143 | +0,13 (+0,09 a +0,18) | −10,7 (−14,5 a −7,2) |
| muito úmido | 8 | +0,14 (+0,06 a +0,22) | −3,2 (−30,4 a +0,1) |

  Nenhum estrato que decide piora. Pelo D35, o M2 entraria.
- A E4 da cascata 2026 testou o E3 + R2 (M0), não o M2. Não há rodada do M2 na grade.

**Opções.**
1. **V1.8 com o E3 + R2; M2 no SAB_V2** (recomendada), com a emenda da ficha 1 e uma rodada do M2 no SAB_SIM antes.
2. **M2 já na V1.8.** Precisa de código novo, de uma etapa E4-M2 no SAB_SIM e de nova V18E. Atrasa o pacote.
3. **Fica o M0** (régua antiga).

**Recomendação:** opção 1. **Precisa de rodada nova** (M2 no SAB_SIM) para entrar em qualquer versão.

**Decidido (03/12, 09h38, cartão):** opção 1, "V1.8 com E3+R2; M2 no SAB_V2". A V18E não muda. Antes do SAB_V2: rodada do M2 no SAB_SIM, com o D35 e a régua antiga lado a lado (emenda 4), com "pode" próprio.

**Decidido (04/12, 01h29, responsável):** o M2 entra no SAB_V2 pelo D35 (**adotado depois de ver os resultados**; pela régua antiga do D12 ficaria o M0), com tratamento individual do que piora (emenda 5, item M): M2r = recuo para o M0 no Parnaíba (escolhido no V4, conferido em 2026, sem veto; western_ne_atlantic e muito úmido com aviso). Falta o M2 nos pixels (`m2_pixels`, na fila) e depois o asset no SAB_SIM.

## Ficha 7. E3 + R2 no histórico (SAB_V2)

**O que é.** Levar o escoamento E3 + R2 para 1961–2025, que só pode ir para o SAB_V2 (o SAB_V1 histórico nunca é
regravado).

**O que os números mostram.**
- `pesquisa/resultados_cascata/HISTORICO.md` (512 bacias, 1961–2025): KGE mediano 0,32 → 0,43; |viés| 38,8% → 23,2%;
  364 bacias melhoram e 129 pioram. O Nordeste piora: KGE −0,09 → −0,17.
- O escoamento acima da precipitação no mês (4,55% → 7,78%) é defasagem entre meses: no ano hidrológico cai de 0,18%
  para 0,01% (`pesquisa/conferencias/ESCOAMENTO_ACIMA_PRECIPITACAO.md`).
- D35 aplicado (conta nova desta análise, bootstrap das bacias): Brasil KGE +0,11 (IC +0,08 a +0,16) e |viés| −15,6
  pontos (IC −17,5 a −13,3), então A cumprido. **Nordeste:** KGE −0,08 (IC −0,33 a +0,08) e |viés| +1,0 (IC −6,0 a
  +12,9). A piora passa da margem de 0,05, mas o IC cruza o zero: pela emenda 2, **entra com aviso**. Todas as outras
  regiões e as 5 classes de clima melhoram o KGE. Por bacia, o western_ne_atlantic é o pior (KGE 0,15 → −1,22).

**Opções.**
1. **Entra no SAB_V2, com aviso no Nordeste** (recomendada).
2. **Entra no SAB_V2 fora do Nordeste** (λ = 0 no Nordeste). Consequência: degrau na divisa (ver ficha 2).
3. **Esperar o M2** (ficha 6) e decidir os dois juntos no SAB_V2.

**Recomendação:** opção 1. Não precisa de rodada para decidir; a montagem do SAB_V2 é outro passo, com "pode" próprio.

**Decidido (03/12, 09h39, cartão):** opção 1, "Entra no SAB_V2, aviso no NE". O E3 + R2 vale para 1961–2025 no SAB_V2 (o SAB_V1 não é regravado), com aviso no Nordeste. A montagem do SAB_V2 é outro passo, com "pode" próprio.

## Ficha 8. D17: extremos de precipitação, X1 ou X2c

**O que os números mostram** (`pesquisa/resultados_d24/V4.md`, 687 automáticas do INMET, 2000–2026): erro mediano do
p99 X1 38,1%, X2 30,6%, X2c 34,6% (a régua pedia queda de 10%, ou seja, até 34,3%). A correlação diária não muda (0,429
→ 0,430). A fase A (`pesquisa/resultados_alternativas/FASE_A.md`) mostrou que nos dias com ≥ 30 mm o SAB subestima de
60% a 65%, e que o QM e o LOCI reduzem para 50–58%.

**Opções.** 1. **X1 com aviso na V1.8; extremos no SAB_V2 com um D35 próprio de extremos (QM/LOCI)** (recomendada).
2. X2c na V1.8 pelo D35 (precisa de uma medida de extremos que o D35 ainda não tem). 3. X1 sem mais testes.

**Recomendação:** opção 1. O D35 de extremos precisa de emenda própria e de rodada.

**Decidido (03/12, 09h40, cartão):** opção 1, "X1 com aviso; extremos no V2". A V1.8 fica com o X1 e aviso no dicionário. No SAB_V2: D35 de extremos com QM/LOCI, com emenda e rodada próprias ("pode" próprio).

**Decidido (04/12, 01h29, responsável):** os extremos esperam o teste QM/QMc/LOCI da emenda 5 (item X), escolha 2000–2012 numa metade das automáticas e conferência 2013–2026 na outra. Na fila: `sab_v2_tratamentos_fx`.

## Ficha 9. D21: fusão F2 com pluviômetros da ANA

**O que os números mostram** (`pesquisa/resultados_d24/V4.md`, 687 automáticas, 2000–2026): correlação diária no Brasil
0,429 → 0,599; |viés| mensal 3,1% → 2,6%, e cai nas 5 regiões (Nordeste 9,4% → 3,8%; Sul 3,1% → 1,9%). A régua barrou
pela detecção de dias ≥ 1 mm no Norte (87,1% → 84,4%), no Nordeste (81,7% → 77,4%) e no Centro-Oeste (84,1% → 80,7%),
embora o alarme falso caia nas três. Ressalva: em 2000–2025 o BR-DWGD já usa parte dessas estações, então o teste não é
todo independente. Para 2026, a fusão diária precisa das telemétricas da ANA dia a dia, que não estão guardadas.

**Opções.** 1. **Fora da V1.8; testar no SAB_V2 pelo D35** (recomendada). 2. F2 só no Sul e no Sudeste na V1.8 (precisa de
código, da série diária das telemétricas e de rodada). 3. Fica o F0 de vez.

**Recomendação:** opção 1.

**Decidido (03/12, 09h41, cartão):** opção 1, "Fora da V1.8; testar no SAB_V2". A V1.8 fica sem fusão (F0). O F2 é testado no SAB_V2 pelo D35, com a régua antiga ao lado (emenda 4), com "pode" próprio.

**Decidido (04/12, 01h29, responsável):** o F2 entra no SAB_V2 pelo D35 (**adotado depois de ver os resultados**; pela régua antiga ficaria o F0), com tratamento individual da piora da detecção no Nordeste: candidatos F2o e F2r (emenda 5, item F). Na fila: `sab_v2_tratamentos_fx`.

## Ficha 10. "Chuva" → "precipitação" nos arquivos entregues

**O que é.** A regra 6 do `CLAUDE.md` pede os nomes do dicionário. O `Codigo.gs` 2026.12.03 já usa os nomes do
dicionário, mas o `sab_pedido.py` ainda entrega a coluna `Chuva_Efetiva_mm` (linha 196) e textos com "chuva", como
`Janela_Chuva_UTC` e o grupo "Chuva e escoamento".

**Opções.** 1. **Trocar os textos já; coluna nova `Precipitacao_Efetiva_mm` com a antiga repetida por uma versão, com
aviso** (recomendada). 2. Trocar tudo de uma vez. Consequência: quem já lê `Chuva_Efetiva_mm` por nome quebra. 3. Trocar
só no SAB_V2.

**Recomendação:** opção 1, na versão coordenada do pacote V1.8 (PR para a `main`). Não precisa de rodada; precisa de
mudança de código com "pode".

**Decidido (03/12, 09h42, cartão):** opção 1, "Textos já; coluna nova + antiga". Na versão coordenada da V1.8 (PR para a `main`): textos com "precipitação"; coluna `Precipitacao_Efetiva_mm` e a antiga `Chuva_Efetiva_mm` juntas por uma versão, com aviso. A mudança no `sab_pedido.py` ainda não foi feita.

## Ficha 11. Fim da resolução (MODIS)

**O que mostra** (`pesquisa/resultados_resolucao/RESULTADOS.md` e o LOG `rotinas/conferencia/logs/resolucao.txt`): o
CHIRPS e o TerraClimate estão prontos; o escoamento do TerraClimate é "relevante" no Centro-Oeste, no Nordeste e no
Sudeste (P95 1,3% a 1,5% para um limite de 1%). O MODIS Terra, o Aqua, o MOD16, o SMAP e o GLDAS ainda não têm nenhum
mês medido. Os meses de setembro e outubro do MODIS Terra esgotam o tempo do Earth Engine (4 tentativas). A tarefa
segue rodando desde 03/12 às 03h54.

**Opções.** 1. **Deixar terminar sozinha e decidir depois da V18E** (recomendada); se o MODIS seguir sem mês medido,
fechar com o que houver e anotar. 2. Cancelar agora e fechar com CHIRPS e TerraClimate (cancelar exige "pode" e mexe na
fila). 3. Aumentar o tempo por mês (muda código).

**Recomendação:** opção 1. Nada a fazer agora.

**Decidido (03/12, 09h42, cartão):** opção 1, "Deixar terminar; ver após a V18E". Nada muda agora; se o MODIS seguir sem mês medido, fecha com o que houver e anota.

## Ficha 12. Falhas antigas (decisiva_d3, d12_extrair, d12_opcoes, d13_v4, d15_analise, d33)

**O que mostra.** Todas têm a marca mais recente "ok" nos arquivos de estado da fila (`rotinas/conferencia/fila_estado_*`)
e resultado escrito:
- decisiva_d3: ok 29/11 15h16 ("a rede não explica");
- d12_extrair: ok 30/11 18h50 (65 anos prontos);
- d12_opcoes: ok 01/12 03h42 (`OPCOES.md`);
- d13_v4: ok 01/12 04h07 (`V4.md`);
- d15_analise: ok 30/11 14h36 (a falha de 12h24 foi superada pela cadeia `d15_extrair,d15_analise`);
- d33_parnaiba: ok 01/12 09h50 (`D33_PARNAIBA.md`).

Os erros que aparecem nos LOGs são de tentativas anteriores, porque os LOGs acumulam. Por exemplo: `KeyError`, o
`gdown` com "Too many users" e "identically-labeled Series".

**Decisão:** só confirmar o encerramento. Não precisa de rodada.

**Decidido (03/12, 09h47, mensagem do responsável: "Se não vai afetar o banco encerre"):** as seis encerradas. Só registro: nada muda no banco, nos assets ou na fila.
