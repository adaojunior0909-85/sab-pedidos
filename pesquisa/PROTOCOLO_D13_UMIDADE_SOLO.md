# Protocolo D13: umidade do solo 0–5 e 0–100 cm (auditoria, correção e previsão)

Fixado em 30/11/2026, **antes** de rodar. Pedido do responsável: "a umidade do solo de 0–5 e 0–100 também precisava
corrigir da mesma forma, pois acho que da forma que está não está certa". Emenda só antes de rodar a etapa afetada,
datada. Só leitura. O aprovado entra na V1.8 (2026 e previsão) e no SAB_V2, com as auditorias e o OK do responsável.

## 1. Como é hoje e o que já se viu
- **Cálculo atual:** ERA5-Land (camada 1 para 0–5 cm; camadas 1–3 ponderadas para 0–100 cm) × fator mensal
  SMAP L4 ÷ ERA5-Land (médias 2015–2025, `SICSB_SOLO_2015_2025`), cortado num teto (média do SMAP + 3 desvios,
  no máximo 0,9). Na previsão GFS, um "balde" do motor a partir do último dia ERA5.
- **Validações:** anomalias contra o SMAP L3 r = 0,89 na mediana das regiões (Norte 0,42), 2016–2021; contra o
  GLDAS-2.0, r de 0,53 a 0,86 por década e região; auditoria geral: o entregue fica ~0,08 m³/m³ abaixo do ERA5-Land
  (a calibração), 0% acima do teto (por construção).
- **TESTE-0015 (Pato Branco, 11/2026):** nos dias de previsão GFS a umidade 0–5 cm fica **travada em 0,500** (o teto)
  em 38% dos dias e a 0–100 cm **não responde à chuva** (0,491–0,492 com 55 mm num dia); nos dias ERA5 ela responde,
  mas em 05/11 (40 mm) a 0–5 cm caiu de 0,489 para 0,479.
- **Possíveis defeitos:** (a) o teto e o fator multiplicativo achatam os extremos úmidos (o solo encharcado nunca
  chega à saturação, o que conflita com o escoamento do E3 em mês encharcado); (b) calibração de 2015–2025 aplicada a
  1961–2014; (c) o balde da previsão satura e para.

## 2. Etapa A: auditoria no Brasil todo (descritiva, tabelas fixadas)
**Amostra:** os 2.000 pixels do D9-B; **todos os dias de 2024 a 2026** (rotas ERA5 e GFS) e o dia 15 de cada mês de
1961–2023. Referências no mesmo pixel e dia: SMAP L3 (`NASA/SMAP/SPL3SMP_E`, manhã; 2015+), SMAP L4
(`NASA/SMAP/SPL4SMGP`, 0–5 cm e zona de raízes; 2015+), ERA5-Land bruto; porosidade estimada pela textura do solo
(argila e areia do OpenLandMap, pedotransferência de Saxton e Rawls, 2006).
**Tabelas (por rota ERA5 × GFS × histórico, região, estação e classe de umidade do D9-B):**
1. % de pixel-dias **no teto** (até 0,001 abaixo) e % parados (mudança < 0,001 de um dia para o outro em dia com
   chuva ≥ 10 mm);
2. resposta à chuva: mudança média da umidade em dias com chuva ≥ 10, ≥ 30 e ≥ 50 mm (tem de ser positiva na 0–5 cm);
3. coerência: % de dias com 0–5 cm acima da porosidade; correlação 0–5 × 0–100 cm;
4. contra o SMAP L3 (2015+): viés, erro sem viés (ubRMSE), correlação dos dias e das anomalias, e os extremos (p5 e
   p95 de cada pixel);
5. no mês encharcado: a umidade chega perto da porosidade? (mediana de umidade ÷ porosidade).

## 3. Etapa B: métodos de correção (fixados antes)
- **U0, atual:** fator mensal + teto.
- **U1, ajuste de distribuição (CDF matching):** para cada pixel e mês do calendário, o percentil do ERA5-Land vira o
  mesmo percentil do SMAP L4 (Reichle e Koster, 2004; Drusch et al., 2005; Brocca et al., 2011). Mantém a dinâmica do
  ERA5-Land e leva os extremos aos do SMAP, sem teto artificial; limite físico = porosidade.
- **U2, média e desvio:** (ERA5 − média ERA5) × (desvio SMAP ÷ desvio ERA5) + média SMAP, por pixel e mês; limite =
  porosidade.
- **U3, ERA5-Land bruto** (referência; limite = porosidade).
**Treino e teste:** as estatísticas do SMAP L4 de 2015–2020 calibram; 2021–2025 testa, contra o **SMAP L3** (medida
de satélite, independente do L4 que calibra) e contra o L4.

## 4. Regra de decisão da Etapa B (para trocar o U0)
Um método substitui o U0 se, no teste 2021–2025 contra o SMAP L3, na 0–5 cm:
1. a correlação das anomalias não cair mais de 0,02 em nenhuma região;
2. o ubRMSE do Brasil não piorar, e em nenhuma região piorar mais de 0,005 m³/m³;
3. o erro nos extremos melhorar: |p95 do método − p95 do SMAP L3| cai pelo menos 0,01 m³/m³ no Brasil, ou a fração
   de pixel-dias no teto cai pelo menos 50%;
4. no máximo 1% dos pixel-dias acima da porosidade.
Se mais de um passar, fica o de menor ubRMSE no Brasil. A 0–100 cm segue o mesmo método da 0–5 cm (sem medida de
satélite independente para a zona de raízes; o L4 é relatado). **Histórico (1961–2014):** o método escolhido não pode
criar degrau em 2015 (conferido pelo D10, contra o GLDAS-2.0 e 2.1). [Nota de 13/12/2026: na 0–100 cm do SAB_V2 isto não vale; ver o desvio declarado logo depois da emenda 2.]

## 5. Etapa C: a umidade na previsão GFS
O balde da previsão é refeito para não travar: começa do último dia ERA5 (já corrigido pelo método escolhido), soma a
chuva prevista que infiltra (chuva − escoamento superficial do E3) e tira a ET real, com limite na porosidade (não no
teto). Testado como no D8: contra o dia ERA5 que depois substitui o dia previsto, nas fotografias da previsão; aprovado
se o erro médio absoluto por prazo for menor que o do balde atual em pelo menos 10% e a fração de dias travados cair
para menos de 5%.

## 6. Também entra no D12
A umidade corrigida (método escolhido) é a que entra como entrada no modelo do escoamento.

## Emenda 1 (30/11/2026, antes de rodar a Etapa B): toda a parte histórica
O método escolhido vale de 1961 em diante (calibrado em 2015–2020, aplicado a toda a série do ERA5-Land). Condição a
mais para trocar o U0: contra o GLDAS-2.0 (1961–2014) e o GLDAS-2.1 (2000–2025), a correlação das anomalias mensais
da 0–5 e da 0–100 cm não pode cair mais de 0,02 em nenhuma combinação de década e região; e o D10 não pode achar degrau
em 2015 (o início do SMAP).

## Emenda 2 (30/11/2026, antes de rodar as Etapas B e C): os defeitos são corrigidos obrigatoriamente
Pedido do responsável ("você me dá certeza que a umidade do solo irá ser corrigida?"). Como no D9 (escoamento ≤ chuva),
passam a ser **condições físicas obrigatórias** para a umidade entregue, em todas as rotas e de 1961 em diante:
1. **não travar:** no máximo 1% dos pixel-dias no limite superior e no máximo 5% "parados" (mudança < 0,001) em dia com
   chuva ≥ 10 mm;
2. **reagir à chuva:** a mudança média da 0–5 cm em dia com chuva ≥ 30 mm tem de ser positiva em todas as regiões;
3. **limite físico = a porosidade** do solo (pedotransferência pela textura), não o teto estatístico.
A Etapa C passa a escolher, entre o balde novo e variantes dele, o que cumpre 1–3 com o menor erro contra o dia ERA5 que
substitui a previsão (a exigência de melhorar 10% sai; o erro não pode piorar mais de 5%). Na Etapa B, se nenhum método
de calibração passar na seção 4, fica o fator atual **sem o teto**, com o limite da porosidade, desde que cumpra 1–3.

### Nota de 13/12/2026 (DESVIO DECLARADO, não é emenda nova): umidade volumétrica do solo de 0–100 cm no SAB_V2
A escolha 1 do responsável (13/12/2026), confirmada como opção A do solo 0–100 cm, mantém a 0–100 cm **como está** no SAB_V2, sem correção e com aviso, **até o D40**. Isso é um **desvio declarado** da regra 5, e não uma emenda nova, porque foi feito depois de ver a etapa A. No SAB_V2 a 0–100 cm **não segue o método da 0–5 cm** e **não cumpre a emenda 2 nas condições 1 e 3**.
- **Condição 1 (etapa A, U0, Brasil):** no teto 0–100 cm, ERA5 2026 1,33% (+0,33 ponto sobre o limite de 1%), histórico 2,44% (+1,44) e previsão GFS 5,51% (+4,51); parado com precipitação ≥ 10 mm na 0–100 cm, 19,09% (+14,09 pontos sobre o limite de 5%), 22,12% (+17,12) e 6,91% (+1,91).
- **Condição 3:** não cumprida por construção (o limite continua o teto, não a porosidade). A fração acima da porosidade da 0–100 cm **não foi medida** (a etapa A mediu só a 0–5 cm).
- **V1.8 e V1.9:** o efeito sobre a 0–100 cm não está confirmado.
- Fontes: `pesquisa/resultados_d13/ETAPA_A.md` e `etapaA_auditoria.csv`.

## Emenda 3 (30/11/2026, antes de qualquer análise): censo de todos os pixels
Pedido do responsável ("de 70 mil, só 2 mil não é pouco? não podemos deixar mais robusto nem que demore?"). Além dos
2.000 pixels (que dão as séries dia a dia), a Etapa A passa a ter um **censo de TODOS os pixels entregues** (~70 mil),
calculado no próprio Earth Engine (só leitura; nada é gravado nem exportado), e resumido por **estado (27), região
(5), bioma** e numa grade de 0,5° (para mapas):
1. % de dias no limite superior e % de dias "parados" com chuva ≥ 10 mm, por rota (histórico 2024–2025, ERA5 2026,
   previsão GFS);
2. mudança média da 0–5 cm em dia com chuva ≥ 30 mm;
3. % de dias acima da porosidade (Saxton e Rawls, 2006, pela argila e areia);
4. contra o SMAP L3 (todos os dias de 2015 a 2025 com dado): correlação, viés e ubRMSE, pixel a pixel;
5. contra o GLDAS-2.0 (1961–2014) e 2.1 (2000–2025): correlação das anomalias mensais, por década.
As decisões das seções 4 e das emendas 1 e 2 passam a ser conferidas também no censo: uma condição só é cumprida se
valer no censo em todos os estados (com no mínimo 30 pixels) e regiões. O mesmo censo é refeito com o método escolhido
antes de entrar na V1.8 e no SAB_V2.

## Emenda 4 (30/11/2026, depois da Etapa A e antes da Etapa B): todos os dias de 2015–2023
A Etapa A saiu (`pesquisa/resultados_d13/ETAPA_A.md`): o U0 falha nas condições físicas da emenda 2 nas três rotas
(a previsão GFS fica no teto em ~50% dos dias). Para a Etapa B, a extração dos 2.000 pixels passa a ter **todos os
dias de 2015 a 2023** (antes só o dia 15 de cada mês), pela regra do período mais longo: o ajuste por pixel e mês do
calendário (U1 e U2) precisa de dias suficientes. Calibração em 2015–2020 e teste em 2021–2025, como na seção 3; os
dados diários ficam no artefato do GitHub (grandes/d13) e a Etapa B roda na fila.
**Ressalva da Etapa A:** a porosidade de Saxton e Rawls (2006) é conhecida por subestimar a de solos tropicais muito
argilosos (Latossolos); por isso a fração "acima da porosidade" é relatada com essa ressalva, e a condição 3 da
emenda 2 também é conferida com a porosidade + 0,05 m³/m³ (relato, não muda a regra).

## Emenda 5 (30/11/2026, 21h30, autorizada pelo responsável; ANTES de olhar 2026): teste V4 em 2026
A etapa B não teve vencedor (nenhum método cumpriu tudo). A regra antiga não muda. Os candidatos passam por um teste
novo, nos dias de 2026 (janeiro a novembro, nunca usados), contra o SMAP L3, com a regra fixada aqui:
- **Calibração:** 2015–2025 inteiro (uso real), SMAP L4, por pixel e mês, como na etapa B.
- **Candidatos:** U0T = o atual com teto na porosidade (min(U0; porosidade)); UF = fator sem o teto de 0,5, limite =
  porosidade; U1 = CDF por pixel e mês. Referência: U0 (o atual).
- **"Parado com precipitação":** conta só os dias abaixo do limite − 0,02 (solo saturado que não sobe é físico, não
  travamento).
- **Um candidato é adotado no SAB_V2 se, em 2026:**
  1. acima da porosidade em ≤ 1% dos dias;
  2. ubRMSE no Brasil ≤ U0 + 0,005, e correlação das anomalias no Brasil ≥ U0 − 0,02, sem nenhuma região cair mais
     de 0,05;
  3. "parado com precipitação ≥ 10 mm" (dias abaixo do limite) ≤ o do U0 + 2 pontos.
  Se mais de um passar, fica o de menor ubRMSE; empate até 0,002 → o mais simples (U0T, depois UF, depois U1).
- Saída: `pesquisa/resultados_d13/V4.md`, escrita sozinha pela fila (`so=d13_v4`).
