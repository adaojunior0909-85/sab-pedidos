# Protocolo D9-B: o E3 em solo encharcado (saturação real × artefato do fator SMAP)

Fixado em 30/11/2026, **antes** de rodar (`pesquisa/escoamento/d9b_extrair.py`, `d9b_analise.py`). Emenda do D9, a
pedido do responsável: "nos anos de anomalias, onde choveu muito acima do normal, como está sendo agora, tem 2 dias de
sol e 5 de chuva, não tem solo que consiga absorver água e está tudo saturado, e na minha visão vira enxurrada mesmo;
preciso que verifique isso tudo também até na literatura". O E3 continua aprovado; este protocolo decide se ele
precisa de um limite e de que forma, antes de entrar na V1.8 e no SAB_V2.

## O que já se sabe (antes de rodar)
- **O caso:** no TESTE-0015 (Pato Branco, 01–21/11/2026) o escoamento do mês passa da chuva do ERA5 no mês, e o E3
  dá k = 1 (toda a chuva vira enxurrada, chuva efetiva 0). O fator SMAP desse pixel está perto de 5.
- **Rios (CAMELS-BR, 1981–2018, bacia-mês com chuva > 5 mm), coeficiente escoamento ÷ chuva do mês (mediana):**
  meses com chuva ≥ p90 e os 2 anteriores ≥ p67 ("encharcado"): rio **0,37** (p90 0,79), SAB atual 0,21, E3 0,23; no
  Sul, rio **0,63** (Atlântico Sul) e **0,70** (Uruguai), E3 0,42–0,45. Na média das bacias o k do E3 passa de 0,8 em
  0,1% dos meses e de 0,99 em 0,01%. Ou seja: nos meses encharcados o rio devolve MUITO da chuva, e o SAB fica abaixo.
- **Literatura:** a umidade antecedente do solo controla o coeficiente de escoamento mais do que a própria chuva, e o
  coeficiente por evento vai de 0 a 1 (Merz e Blöschl, 2009, *Water Resources Research*, doi:10.1029/2008WR007163,
  64 mil eventos em 459 bacias); escoamento por excesso de saturação (Dunne e Black, 1970); o método SCS-CN usa a
  condição de umidade antecedente (AMC III = solo úmido → mais escoamento), também em bacias do Paraná.

## Etapa A: auditoria e simulação pixel a pixel no Brasil todo (descritiva)
**Amostra:** 2.000 pixels entregues sorteados (semente 2026), todos os meses de 1961 a 10/2026.
**Por pixel-mês:** chuva do SAB; escoamento superficial entregue (S0) e subsuperficial; umidade do solo 0–100 cm
entregue (média); chuva, escoamento superficial e umidade 0–100 do ERA5-Land (MONTHLY_AGGR).
**Contas:** k3 = mín(1, S0 ÷ máx(chuva ERA5, 1 mm)) (o E3); k2 = coeficiente do próprio ERA5-Land; classes de
umidade do pixel-mês:
- **chuva do mês:** percentil no próprio pixel e mês do calendário (≤ p33, normal, ≥ p67, ≥ p90);
- **antecedente:** chuva dos 2 meses anteriores, percentil no pixel e mês;
- **solo:** umidade 0–100 cm do mês ÷ o p99 do próprio pixel (≥ 0,95 = perto da saturação).
**Relato (tabelas fixadas):** frequência de k3 ≥ 0,6, ≥ 0,8 e ≥ 0,99 por classe de umidade, região e década;
mediana de k3 e de k2 por classe; quanto do k3 alto acontece em mês encharcado (chuva ≥ p67 E antecedente ≥ p67 OU
solo ≥ 0,95) e quanto em mês seco ou normal; os meses de 2026; o fator SMAP nos pixel-meses com k3 ≥ 0,99.

## Regra de decisão da Etapa A (fixada antes)
- **k3 alto plausível:** se pelo menos **80%** dos pixel-meses com k3 ≥ 0,8 estão em mês encharcado, o E3 fica como
  está (a saturação explica; é o que os rios mostram).
- **Artefato:** se mais de **20%** dos pixel-meses com k3 ≥ 0,8 estão em mês seco ou normal (chuva ≤ p67 E
  antecedente ≤ p67 E solo < 0,95), o E3 ganha um **limite só fora do encharcado**: nesses meses, k3 ≤ o p95 do k3 do
  próprio pixel nos meses da mesma classe (E3L). No encharcado não há limite além de 1.
- O E3L, se indicado, passa pela régua dos rios na Etapa B antes de valer.

## Etapa B (só se a Etapa A indicar o E3L): régua dos rios
Mesma régua do D9 (512 bacias, 1981–2018). O E3L substitui o E3 se, nas 3 janelas, a mediana do KGE não cair mais de
0,02 e, nos bacia-meses encharcados, a mediana de |ln(SAB ÷ rio)| não piorar.

## O que acontece depois
O resultado (E3 ou E3L) entra na V1.8 (2026 e previsão) e no SAB_V2, com as auditorias e o OK do responsável.
