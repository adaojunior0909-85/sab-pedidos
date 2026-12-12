# D37: teste de aprovação do SAB_V2 (versão atual × SAB_V2), com todas as métricas

**Fixado em 06/12/2026, 16h25 (Brasília), antes de rodar qualquer parte.** Pedido do responsável (06/12, ~16h20):
"registre tudo, faça todos os testes antes para aprovar a versão 2 do sab. Nesses testes eu quero o resumo final de
como está a última versão e como ficará a versão 2, com todas as métricas estatísticas de erro, viés, R e etc.
salve todo o registro no GitHub". Só leitura: nada é gravado no Earth Engine (nem no SAB_V1, nem no SAB_SIM, nem no
SAB_V2). Script: `pesquisa/sab_v2/d37_aprovacao.py`; saídas em `pesquisa/resultados_d37/`.

## 1. As duas versões comparadas
**Atual** = o que o SAB entrega hoje (`SAB_V1`):
- 1961–2025: o BR-DWGD (precipitação, temperaturas máxima e mínima do ar, umidade relativa do ar, radiação solar,
  velocidade do vento a 2 m, evapotranspiração de referência) e o ERA5-Land com o fator SMAP (escoamento, umidade do
  solo, evapotranspiração real);
- 2026: a V1.8 gravada em 04/12 (até 23/11) e a V1.7 nos dias seguintes.

**SAB_V2 (candidato)** = a versão atual com o pacote de correções já escolhido pelo quadro D35 (emendas 5 a 8):

| Variável | Correção no SAB_V2 | Onde foi escolhida |
|---|---|---|
| Precipitação | F2w (metade da grade + metade da fusão com os pluviômetros da ANA a até 50 km) e, por cima, o X7reg (cauda corrigida por região: Norte QMfc90, Nordeste QMfc95, Centro-Oeste QMc95, Sudeste QMfc95, Sul QMc95); em 2026, também o Sul sem fator (λ = 0) | `resultados_sab_v2/E7_F_X.md`, `E7_LOCAL.md` |
| Escoamento (superficial + subsuperficial) | M2r (escoamento treinado com a vazão, com recuo para o M0 no Parnaíba). O M7reg (versão na grade) entra no lugar quando a conferência dele terminar | `TRATAMENTO_M2.md`, `E7_LOCAL.md` |
| Evapotranspiração real | T2 (treinada com o balanço das bacias, ≤ evapotranspiração de referência) | `resultados_d14/V4.md` |
| Umidade volumétrica do solo 0–5 cm | U0b (viés SAB − SMAP por região × mês tirado, entre 0,02 e a porosidade) | `E7_LOCAL.md` |
| Demais variáveis | sem mudança (SAB_V2 = atual) até a decisão do D10 | — |

**Regra de composição (fixada aqui):** na precipitação, o X7reg é ajustado de novo **sobre o F2w** (a entrada que ele
terá no SAB_V2), com o mesmo método por região listado acima, na metade de escolha das estações e nos anos de ajuste;
nada é escolhido de novo.

## 2. Os testes (sempre em dados fora da amostra de ajuste)
| Teste | Variável | Verdade | Período | Fora da amostra |
|---|---|---|---|---|
| P1 | precipitação (base ERA5-Land calibrada, a de 2026 e da previsão) | automáticas do INMET (D24) | 2000–2026 | metade de conferência das estações (semente 20261204); X7reg ajustado em 2000–2012 |
| P2 | precipitação (base BR-DWGD, o histórico) | pluviômetros da ANA (D17) | 1961–2025 | metade de conferência dos postos (semente 20261206); a fusão usa só vizinhos de outros blocos de 1° (D21); X7reg ajustado em 1961–1990 na metade de escolha |
| B1 | escoamento total | vazão da ANA 2019–2025 (V4) | 2019–2025 | anos nunca vistos (M2 treinado em 1961–2018) |
| B2 | escoamento total | vazão do CAMELS-BR | 1961–1979 | anos nunca vistos (M2 treinado em 1981–2018) |
| T1 | evapotranspiração real | balanço das bacias (precipitação − vazão) | 2019/20–2024/25 | anos nunca vistos (T2 treinado até 2018) |
| U1 | umidade do solo 0–5 cm | SMAP L3 | 2026 | metade de conferência dos pontos; viés ajustado em 2024–2025 na outra metade |
| O1 | as demais variáveis | estações convencionais do INMET (D23, D25) e as tabelas da cascata | 1961–2026 | 1961–2025 **não é independente** (o BR-DWGD usa essas estações); 2026 é independente |

**Ressalvas fixadas antes:** (a) no P2 o BR-DWGD foi interpolado também desses postos, então a versão atual sai
favorecida (a medida dela é otimista); (b) no B1/B2 o recuo do M2r foi escolhido no V4, então o B1 é dentro da amostra
para o recuo, e o B2 não; (c) o O1 não testa correção nenhuma, só mostra como as variáveis sem mudança estão.

## 3. Métricas (todas, nas duas versões, com o valor na unidade e a diferença)
- **No conjunto** (todos os pares do estrato juntos): n de pares, média observada, média do SAB, viés (unidade e %),
  MAE, RMSE, ubRMSE, r de Pearson, r², KGE (Kling 2012: r, β = μs/μo, γ = CVs/CVo) e NSE.
- **Por unidade** (estação, posto, bacia ou ponto) e mediana no estrato: |viés| %, MAE, RMSE, r, KGE, NSE.
- **Precipitação, também:** detecção de dia com precipitação ≥ 1 mm (POD), alarme falso (FAR) e erro do percentil 99.
- Escalas: diária e mensal (precipitação e umidade do solo; e, pela emenda 10, todas as variáveis do M1); mensal (escoamento); anual (evapotranspiração real).
- Estratos: Brasil, as 5 regiões, os 5 climas (aridez) e o período (P1: 2000–2012, 2013–2025, 2026; P2: 1961–1990,
  1991–2025).

## 4. Regra de leitura (a do D35, emendas 1 e 2)
Para cada estrato, a mudança da mediana por unidade (SAB_V2 − atual), com IC 95% por bootstrap das unidades (1.000
sorteios, semente 20261206). Situação: **melhora** (IC inteiro do lado bom), **neutro**, **aviso** (piora acima da
margem com IC cruzando o zero), **veto** (piora acima da margem e IC inteiro do lado ruim), **pequeno** (< 10 unidades).
Margens: 3 pontos de |viés| %, 0,05 de KGE ou NSE, 0,02 de r, 5% do MAE/RMSE do atual, 0,005 m³/m³ na umidade do solo.
Métrica principal de cada variável: precipitação |viés| % (e erro do p99 para a cauda); escoamento KGE; evapotranspiração
real |viés| %; umidade do solo |viés| m³/m³.

**Recomendação por variável (o responsável decide):** "pronta" se o Brasil melhora na principal e nenhum estrato tem
veto; "pronta com aviso" se só há aviso ou estrato pequeno; "volta ao atual onde há veto" (região ou clima vetado fica
sem a correção); "não aprovada" se o Brasil não melhora. Uma correção que só foi medida sobre a base ERA5-Land (P1) e
não melhora no P2 fica só para 2026 e a previsão, não para o histórico.

## 5. Ordem
1. Teste sintético (dados inventados com resposta conhecida) das métricas, do bootstrap e da composição F2w → X7reg.
2. Parte local (sem dados grandes): B1, B2, T1, U1, O1.
3. Fila (dados grandes nos artefatos, um pedido por vez): P1 e depois P2.
4. Resumo: `pesquisa/resultados_d37/RESUMO_SAB_V2.md` (quadro final atual × SAB_V2, variável por variável) e cópia
   do resumo em `registro/RESUMO_SAB_V2.md`.

## 6. O que este teste NÃO cobre (fica listado no resumo)
A grade inteira do SAB_V2 não existe ainda: integridade (K17, K19, K26), degraus nas divisas e no tempo (D26, D28)
no histórico, e o D10 (degraus de dados) ficam para depois da montagem, como em `registro/FALTA_SAB_V2.md`.

## Emenda 1 (06/12/2026, 16h40, Brasília): do histórico até a previsão, em todas as variáveis
Pedido do responsável (06/12, ~16h38): "Preciso que tudo seja verificado com o histórico até a previsão, já que a v2 é
todos os dados". Fixada antes de rodar as partes novas (o P1 e o P2 ainda não tinham começado; a parte local já tinha
rodado e não muda). Cada variável é medida em **cinco períodos**: 1961–1980, 1981–2000, 2001–2025, 2026 e a previsão
(prazos de 1 a 15 dias). Período sem verdade independente fica escrito como "sem verdade", nunca omitido.

| Variável | 1961–1980 | 1981–2000 | 2001–2025 | 2026 | Previsão |
|---|---|---|---|---|---|
| Precipitação | P2 (ANA) | P2 (ANA) | P2 (ANA) e P1 (automáticas) | P2 e P1 | F1: X7reg sobre a previsão GFS × pluviômetros telemétricos da ANA |
| Escoamento total | B2 (1961–1979) | B3: bacias novas, 1981–2018 (10 grupos, como o V1 do D12) | B3 e B1 (2019–2025) | B4: 240 bacias de 2026 (D33) | F2: × vazão telemétrica da ANA |
| Evapotranspiração real | T2: 1961–1979 (como o V5 do D14) | T3: bacias novas, 1981–2018 | T3 e T1 (2020–2025) | sem verdade (o balanço pede o ano hidrológico inteiro: set/2027) | sem verdade |
| Umidade do solo 0–5 cm | U3: GLDAS por década (anomalias: r e ubRMSE; o nível do GLDAS é outro) | U3 | U3 e U2: SMAP L3 2015–2023 (metade de conferência) | U1 (SMAP 2026) | F3: × SMAP L3 |
| Demais variáveis (sem correção) | O1 por década (D23) | O1 | O1 | O1 (independente) e cascata | ACERTO da previsão (× ERA5) e D18 (× INMET) |

Regras das partes novas (as mesmas da seção 4):
1. **P2:** os resultados saem por período 1961–1980, 1981–2000, 2001–2025 e 2026 (o X7reg continua ajustado em
   1961–1990 na metade de escolha). Em 2026 a base é o que estava gravado no SAB_V1 quando o D17 extraiu os dados.
2. **B3 e T3 (bacias novas):** M2 e T2 treinados sem as bacias do grupo testado (10 grupos por região, semente
   20261130 do D12), anos 1981–2018; o recuo do Parnaíba vale igual. **T2 (1961–1979):** treino em 1981–2018.
3. **B4 (2026):** a tabela do D33 já existente (|viés| do total de 2026 por bacia; não há série mensal completa).
4. **U2:** viés do U0b ajustado em 2024–2025 na metade de escolha, medido na metade de conferência em cada ano de
   2015 a 2023. **U3:** fila, só leitura do GLDAS no Earth Engine, mesmos pontos do SMAP.
5. **Previsão (F1, F2, F3):** a correção que depende de observação do próprio dia (a fusão F2w) **não existe na
   previsão**; no SAB_V2 a previsão da precipitação = X7reg sobre a grade GFS, e o escoamento, a evapotranspiração real
   e a umidade do solo = as mesmas fórmulas (M2r, T2, U0b) aplicadas aos dias previstos. Para medir é preciso guardar,
   todo dia, a previsão em vigor nos pontos de verdade (postos telemétricos da ANA, pontos do SMAP, bacias), porque o
   SAB_V1 sobrescreve a previsão quando o ERA5 chega. A medida só vale com **≥ 30 emissões** guardadas; antes disso o
   resultado sai como "coleta em andamento". A coleta é uma rotina diária nova (na `main`, por PR).
6. **Decisão final:** uma correção é "pronta" no SAB_V2 só se for "pronta" (ou "pronta com aviso") **em todos os
   períodos que têm verdade**; se piorar em um período, ela vale só nos outros e o motivo fica escrito.

**Nota de 12/12/2026 (F1–F3 × trava do SAB_V1; nenhuma regra muda):** a coleta (`rotinas/previsao/fotografia_v2.py`) lê o asset `SAB_V1`, que não recebe dia depois de 31/12/2026 (trava de 12/12 07h27): até lá são 24 emissões (08 a 31/12/2026), as últimas com o horizonte cortado; desde 13/12 a previsão do SAB_V1 sai com a V1.9 (D42 §11, item 2). **O mínimo de 30 emissões do item 5 não muda.** F1–F3 seguem "coleta em andamento" e nenhum F1–F3 é calculado antes de uma emenda datada que fixe, antes de qualquer conta: a referência das emissões de 2027; a de 13 a 31/12; se 2026 e 2027 somam e como contam as de horizonte cortado; o que F2 e F3 comparam em 2027 (o K1* do D42 §11 não cobre solo e água); a persistência em 2027. PENDENTE do responsável.

## Emenda 2 (06/12/2026, 17h05, Brasília): as 20 variáveis, todas as fontes e o alinhamento de pixel e de dia
Pedido do responsável (06/12, ~17h): "Pode" (emenda 2 e PR da coleta da previsão) e "quero saber se as conferências
estão seguindo as regras de ajuste do tamanho do pixel, alinhamento dos pixels e etc, tudo que fique o mais auditado
possível, corrigido e pronto para o v2". Fixada antes de rodar as partes novas (o P1 e o P2 ainda não começaram).

### A. Regras de alinhamento (valem para todas as conferências, velhas e novas)
Auditoria do código feita antes desta emenda: todas as extrações leem o SAB na grade dele (`sp.CRS`, `sp.TRANSFORM`,
0,1°, origem 73,9° O / 5,4° N), o ponto cai no pixel que o contém (o mesmo do painel e dos pedidos), os pixels do
litoral sem dado são preenchidos pela média dos vizinhos 3 × 3 (igual à rotina de pedidos) e as bacias usam a média
ponderada pela área do pixel dentro do polígono. Ficam como regra:
1. **Pixel:** o valor do SAB é sempre o do pixel de 0,1° que contém o ponto (`lin = ⌊(5,4 − lat) ÷ Δ⌋`,
   `col = ⌊(lon + 73,9) ÷ Δ⌋`, Δ = 0,0999985°). Bacia: média ponderada pela área. Nenhuma interpolação.
2. **Outra resolução (verdade em grade):** a verdade é levada à grade do SAB pela **média da área do pixel** (MODIS 1 km,
   SMAP 9 km com a média dos pixels que tocam o pixel do SAB) ou o SAB é levado à grade da verdade pela média (GLDAS
   0,25°, GLEAM 0,1°/0,25°); nunca um pixel de 1 km contra um de 11 km.
3. **Representatividade (ponto × área):** um pluviômetro vê um ponto; o pixel, 120 km². Por isso a cauda (erro do
   p99) também é medida contra a **média dos postos do mesmo pixel** onde há ≥ 3 postos da ANA no pixel (o "P2-área");
   uma correção da cauda que só melhora contra o ponto e piora contra a área fica com aviso.
4. **Altitude:** em temperaturas, umidade relativa do ar, déficit de pressão de vapor e evapotranspiração de referência,
   cada estação recebe a diferença entre a altitude dela e a altitude média do pixel (SRTM); os resultados saem também
   por faixa de diferença (< 100 m, 100–300 m, > 300 m). Não se corrige o observado (a correção pelo gradiente de
   −6,5 °C/km só aparece como sensibilidade).
5. **Litoral e pixel preenchido:** estação cujo pixel não tem dado próprio (preenchido pela média dos vizinhos) sai
   marcada e as medidas saem com e sem ela.
6. **Mais de uma estação no pixel:** entra cada uma (unidade = estação), e o número por pixel fica registrado.
7. **Dia:** cada fonte com a janela dela (BR-DWGD e postos: dia de 12 a 12 UTC, ~9h a 9h de Brasília; ERA5-Land e GFS:
   0 a 24 UTC; automáticas: horas somadas de 12 a 12 UTC, máxima e mínima no mesmo dia; SMAP: passagem da manhã). O
   deslocamento (−1, 0, +1 dia) é escolhido pela maior correlação mediana **em cada base e período separados**
   (histórico BR-DWGD e 2026 ERA5-Land têm janelas diferentes) e fica escrito.
8. **Unidades e fatores de escala** conferidos contra o dicionário do SAB em cada fonte (teste sintético).
9. **A0, auditoria do alinhamento (fila, só leitura):** para cada conjunto de estações, postos, pontos e bacias: pixel
   recalculado = pixel usado, distância ao centro do pixel, pixel preenchido ou não, estações por pixel, diferença de
   altitude. Sai em `pesquisa/resultados_d37/A0_ALINHAMENTO.md`; achado que muda um resultado manda refazer aquele teste.

### B. As 20 variáveis do dicionário, cada uma com todas as fontes que existem
| Variável | Verdade (independente em negrito) | Teste |
|---|---|---|
| precipitação | **pluviômetros da ANA** 1961–2026, **automáticas do INMET** 2000–2026, convencionais (D23) | P1, P2, P2-área |
| precipitação efetiva, déficit hídrico, amplitude térmica | calculadas das corrigidas: regras físicas (efetiva ≤ precipitação, déficit = ETo − ET real ≥ 0, amplitude = máx − mín ≥ 0) em 100% dos pares, e as métricas herdadas | D1 |
| escoamento total | **vazão de 512 bacias** 1961–2026 | B1–B4 |
| escoamento superficial × subsuperficial | **escoamento de base da vazão diária do CAMELS-BR** (filtro de Lyne-Hollick, α = 0,925, 3 passagens) | B5 |
| evapotranspiração real | **balanço das bacias**; GLEAM v3/v4 (mensal) e MOD16 (8 dias) como referências | T1–T4 |
| transpiração | GLEAM (transpiração) | T5 |
| umidade do solo 0–5 cm | **SMAP L3 diário 2015–2026** (todos os dias, não só o dia 15); GLDAS 1961–2014 (anomalias) | U1–U3 |
| umidade do solo 0–100 cm | SMAP L4 zona das raízes 2015–2026; GLDAS 1961–2014 (anomalias) | U4 |
| temperatura máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar, velocidade do vento a 2 m, evapotranspiração de referência | **automáticas do INMET 2000–2026** (todas as variáveis horárias dos ZIPs do Drive), convencionais 1961–2026 (D23; independentes só em 2026), as 6 bases do D23 | M1 |
| temperatura do solo | GLDAS (camada 0–10 cm), MODIS (superfície, sensibilidade) | S1 |
| temperatura da folha | **MODIS LST** (AppEEARS, levado à média do pixel), GLDAS (temperatura média da superfície) | S2 |
| previsão (as 20) | **pluviômetros e vazão telemétricos da ANA**, SMAP L3, automáticas do INMET (quando o Drive tiver o mês), e o dia que depois vira ERA5 | F1–F3 (coleta diária, ≥ 30 emissões) |

Para as variáveis sem correção no SAB_V2 a régua é a mesma, mas o resultado é **como estão** (o atual) e entra no selo
de confiança do dicionário; se alguma piorar no tempo (degrau) ou passar dos limites físicos, vira achado com protocolo
próprio (como o D10). Nenhuma variável fica sem linha na matriz: sem verdade, a célula diz "sem verdade" e por quê.

### C. Ordem (um pedido por vez na fila)
A0 → P1 → P2 (com P2-área e o deslocamento por período) → M1 (automáticas, todas as variáveis) → U1–U4 (SMAP diário,
L4, GLDAS) → T4/T5 (GLEAM, MOD16) → S1/S2 → B5 (CAMELS diário) → D1 → coleta da previsão (PR) → F1–F3 depois de 30
emissões. O resumo final é refeito a cada parte.

## Emenda 3 (06/12/2026, 18h00, Brasília): troca das fontes (previsão GFS → ERA5-Land → BR-DWGD)
Pedido do responsável (06/12, ~17h40): "está também registrado a substituição dos dados conforme saírem as fontes
principais... excluir dados do GFS e substituir pelo ERA5, quando sair os dados do BR-DWGD apagar os dados do ERA5-Land";
autorização às ~18h: "Preciso que tudo seja bem rigoroso, então faça o que for preciso". Achado antes desta emenda (só
leitura no `sab-motor`): GFS → ERA5-Land é automática no motor; ERA5-Land → BR-DWGD existe mas está **desligada**
(`05b_motor_sab_v1_7_GRAVACAO.py`: `DATA_LIMITE_PROTECAO = '2025-12-31'`, `CONVERTER_EM_DEFINITIVO = False`).
1. **Prioridade de cada dia no SAB_V2:** BR-DWGD ('definitiva') > ERA5-Land calibrado ('provisoria_era5') > GFS
   ('provisoria_gfs'). Cada imagem guarda a fonte e a versão nas propriedades.
2. **GFS → ERA5-Land:** automática, como hoje. Antes de ser sobrescrita, a previsão fica guardada nos pontos de
   conferência (coleta diária, PR #33), para que a previsão possa ser medida (F1–F3).
3. **ERA5-Land → BR-DWGD:** quando o BR-DWGD publicar um ano novo, os dias desse ano só trocam no SAB_V2 depois do
   **teste T-troca**, fixado aqui:
   - (a) cada correção do SAB_V2 (F2w, X7reg, M2r, T2, U0b) é medida no ano novo **sobre a base BR-DWGD**, com a mesma
     régua (P2, B, T, U), porque foi ajustada no ERA5-Land; a que não melhorar no BR-DWGD não é aplicada a ele;
   - (b) **degrau na emenda das fontes:** por região e variável, a diferença entre a média dos 30 dias antes e a dos
     30 dias depois do último dia BR-DWGD, comparada com a mesma diferença nos anos de 1991–2020 (variabilidade
     natural); degrau acima do p95 natural é aviso e vai ao responsável (mesma ideia do D28);
   - (c) os dias ERA5-Land substituídos **não são apagados sem cópia**: ficam num asset de backup (como o
     `SAB_BACKUP_2026_V17`) até o responsável liberar.
4. **SAB_V1:** o motor continua com `CONVERTER_EM_DEFINITIVO = False` até o responsável decidir; mudar o motor é PR no
   `sab-motor` e gravar é só com o "pode gravar".

**Nota de 12/12/2026 (regra do ano corrente):** depois que o D39 for aprovado, a fonte definitiva de cada ano fechado no V2 é a grade própria do ano (D39 §6); o BR-DWGD passa a reserva. Antes disso, ou se o D39 não for aprovado, vale esta emenda. Ver `registro/REGRA_ANO_CORRENTE_SAB_V2.md`.

**Nota de 12/12/2026 (B10):** o item 4 desta emenda fica resolvido: a troca não é ligada no SAB_V1 (trava de 12/12 07h27; D35, emenda 11-a); `CONVERTER_EM_DEFINITIVO = False` fica, e a troca para o definitivo vale só no SAB_V2, pela nota acima.

## Emenda 4 (06/12/2026, 18h00, Brasília): estatística rigorosa, de acordo com a literatura
Mesma autorização ("tudo bem rigoroso... para que a confiabilidade dos dados seja a maior possível em todas as
variáveis"). Fixada antes de rodar: o P1, o P2 e o A0 ainda estão esperando a vez na fila. Vale para **todas** as
partes do D37, inclusive as já rodadas (B, T, U, O são refeitas com estas regras).
1. **Dependência espacial (bootstrap por blocos).** Estações vizinhas não são independentes (a correlação da
   precipitação diária cai em ~100–300 km). O IC 95% da mudança da mediana passa a sortear **blocos de 2° × 2°**
   (pela coordenada da unidade), não unidades soltas: 2.000 sorteios, semente 20261206, mediana ponderada pelo número
   de vezes que o bloco saiu. Unidade sem coordenada: bootstrap por unidade, marcado na tabela.
2. **Dependência no tempo.** As métricas de cada unidade são calculadas na série inteira do período, e a unidade (ou o
   bloco) é a amostra; nenhuma conta trata dias como independentes. Estrato com < 10 unidades continua "pequeno".
3. **Muitas comparações (Holm 1979).** Para cada métrica, em cada teste e período, a família são os estratos (Brasil,
   regiões, climas). Do bootstrap sai o p bicaudal (p = 2 × menor fração de sorteios de um lado do zero, com +1 no
   numerador e no denominador) e o p ajustado por Holm. **"melhora" e "veto" exigem p ajustado < 0,05**; sem isso,
   "neutro" ou "aviso". A tabela mostra o p ajustado.
4. **Precipitação diária, categorias (OMM, Wilks 2011):** POD, FAR e **ETS** (Gilbert, acerto descontado o acaso) nos
   limiares de 1, 10, 20 e 50 mm/dia; **extremos (índices ETCCDI):** Rx1day (máxima anual, média dos anos, erro %) e
   R95p (total anual acima do p95 da própria estação em 1961–1990 ou no período, erro %), além do erro do p99.
5. **Estações do ano:** as métricas principais saem também por DJF, MAM, JJA e SON (só leitura; não mudam a
   recomendação, mas um veto numa estação do ano vira aviso).
6. **Umidade do solo (Stoffelen 1998; Gruber et al. 2016; meta do SMAP de ubRMSE ≤ 0,04 m³/m³):** além das métricas,
   **colocação tripla** SMAP × GLDAS × SAB (erro de cada um sem supor que alguma é a verdade) e **r das anomalias**
   (tirado o ciclo do ano, média móvel de 31 dias do dia do ano); a meta de 0,04 m³/m³ é informada ao lado do ubRMSE.
7. **Temperaturas e demais variáveis contínuas:** também o r das anomalias (sem o ciclo do ano), que mede se o SAB
   acompanha a variação do dia a dia e não só a estação.
8. **Previsão (Wilks 2011; Jolliffe e Stephenson 2012):** por prazo (1 a 15 dias): viés, MAE, RMSE, r e ETS, e o
   **ganho sobre referências**: 1 − EQM_previsão ÷ EQM_referência, com referência = climatologia do SAB 1991–2020 no
   mesmo dia do ano e = persistência (o último dia ERA5). Previsão sem ganho sobre a climatologia num prazo fica
   marcada como "sem ganho" naquele prazo.
9. **Controle de qualidade das verdades antes de qualquer medida** (OMM, guia 8 e 100): fora da grade; fora das faixas
   físicas (precipitação < 0 ou > 500 mm/dia; temperatura do ar < −15 ou > 50 °C; umidade relativa do ar fora de 0–100%;
   umidade do solo fora de 0–0,6 m³/m³); mesmo valor ≠ 0 repetido ≥ 10 dias seguidos; as 28 estações marcadas e a C891
   saem; o número de valores retirados por regra fica escrito. As medidas saem com e sem as estações suspeitas.
10. **Representatividade:** onde há ≥ 2 postos no mesmo pixel, a diferença entre eles (RMSE entre postos) é informada
    como o piso do erro que nenhuma grade de 0,1° consegue baixar.
11. Tudo isto passa no **teste sintético** antes dos dados reais (bloco, Holm, ETS, Rx1day, colocação tripla, ganho
    sobre a climatologia).

## Emenda 5 (06/12/2026, 18h00, Brasília): o máximo de dados e o período mais longo de cada fonte
Mesma autorização. Cada conferência usa **todo o período em que a fonte existe** dentro de 1961–2026 e **todas as
unidades** que passam no controle de qualidade (item 9 da emenda 4):
| Fonte | Período | Unidades |
|---|---|---|
| Pluviômetros da ANA | 1961–2026 | todos os 20.847 do inventário com ≥ 1 ano completo depois do controle (hoje 16.652 com ≥ 3 anos) |
| Automáticas do INMET | 2000–2026 | as 686 válidas, **todas as variáveis** |
| Convencionais do INMET | 1961–2026 | 626 (independentes só em 2026) |
| Vazão (CAMELS-BR e ANA) | 1961–2026 | as 897 bacias, mensal e diário (B5) |
| SMAP L3 (0–5 cm) | 31/03/2015–2026, **todos os dias** | **todas as células de 36 km do Brasil**, com o SAB levado à média da célula (regra 2) |
| SMAP L4 (0–100 cm) | 2015–2026 | as mesmas células |
| GLDAS 2.0 e 2.1 | 1961–2014 e 2000–2026 | as mesmas células (0,25°) |
| GLEAM, MOD16 | 1980–2026, 2001–2026 | todas as bacias e células |
| MODIS LST | 2000–2026 | as estações e os pontos (média do pixel) |
| CEMADEN | ~2014–2026 | se o acesso público permitir sem contornar bloqueio (regra 4); senão, fica escrito |
| Torres de fluxo (LBA e outras abertas) | o que houver | se públicas |
| Previsão | do PR #33 em diante | mínimo 30 emissões para o primeiro resultado; refeito com 90 e a cada 90 |
Quando o período da fonte não cobre um trecho do SAB (umidade do solo antes de 2015, evapotranspiração real antes de
1980), a célula do resumo diz qual verdade foi usada (modelo ou balanço) e que ela é mais fraca.

### Ordem (substitui a seção C da emenda 2)
Estatística (emenda 4) no código e teste sintético → refazer B, T, U e O com ela → A0 → P1 → P2 → M1 → U1–U4 (SMAP
diário em todas as células, L4, GLDAS, colocação tripla) → T4/T5 → S1/S2 → B5 → D1 → F1–F3 (≥ 30 emissões) →
T-troca quando o BR-DWGD publicar 2026.

## Emenda 6 (06/12/2026, 19h00, Brasília): T4, S1/S2, B5 e D1 fixados antes de rodar; tudo roda no GitHub
Pedido do responsável (06/12, ~18h50): "Preciso que todos os testes sejam feitos no GitHub pois quero economizar
tokens, então tudo roda lá, e quando tudo acabar você me avisa". Código: `pesquisa/sab_v2/d37_resto.py`.
1. **T4:** evapotranspiração real anual (ano hidrológico out–set) × GLEAM (arquivo 08 do CAMELS-BR, 1981–2018) e ×
   MOD16A2GF (2002–2018, média na bacia na grade do SAB), atual × SAB_V2 (T2 previsto fora da amostra, os mesmos 10
   grupos do T3). São modelos: a leitura diz se o SAB_V2 se aproxima deles; a verdade principal continua o balanço.
   **Transpiração (T5): sem fonte acessível** (o GLEAM com transpiração exige cadastro no servidor deles; fica escrito).
2. **S1/S2:** médias do mês 2001–2026 nas células do U: temperatura do solo × GLDAS 2.1 (0–10 cm); temperatura da
   folha × MODIS MOD11A2 (média da área a 1 km: dia, noite e a média dos dois) e × GLDAS 2.1 (superfície). Como estão.
3. **B5 (regra de escolha fixada aqui):** escoamento de base observado = vazão diária do CAMELS-BR (Zenodo 3964745) com
   o filtro de Lyne-Hollick (α = 0,925, 3 passagens, só trechos contínuos ≥ 30 dias; mês com ≥ 25 dias). Divisão do
   M2r (total) em superficial e subsuperficial: **S0** = mantém a proporção do M0 (E3 + R2); **S1** = fração de base
   observada mediana por região e mês, ajustada nos grupos 0–4 em 1981–2000. Teste nos grupos 5–9 em 2001–2018
   (bacias e anos nunca vistos). Principal: KGE do escoamento de base mensal por bacia. **Fica a S1 só se o quadro
   S0 → S1 der "pronta" ou "pronta com aviso"; senão fica a S0.** Também sai o atual → S0.
4. **D1:** em todos os pixels e dias de cada ano de 1961 a 2026 (SAB_V1 gravado, sem os dias de previsão), número e
   fração de pixel-dias que quebram: ET real > ET de referência; máxima < mínima do ar; escoamento superficial >
   precipitação; umidade relativa do ar fora de 0–100%; umidade do solo fora de 0–0,6 m³/m³; valores negativos;
   transpiração > ET real. As fórmulas do SAB_V2 (mínimos e cortes no código) são conferidas nos testes sintéticos.
5. **Aviso:** quando todas as tarefas do D37 terminarem, a fila comenta na issue #25 mencionando o responsável (e-mail e
   celular pelo GitHub), sem conversa do Claude.

## Emenda 7 (06/12/2026, 20h55, Brasília): cobertura por variável e regra para qualquer correção nova
Pedido do responsável (06/12, ~20h50): "Caso necessite de correções como será realizado, a regra precisa ser a mais
rigorosa possível de acordo com a literatura e estatística". Fixada antes de qualquer resultado do M1, U, T4, S, B5, D1.

### A. Cobertura (variável × período × verdade × unidades)
| Variável | 1961–2000 | 2001–2025 | 2026 | Previsão | Unidades |
|---|---|---|---|---|---|
| precipitação | ANA (P2) | ANA (P2), automáticas (P1, M1) | idem | ANA telemétricas (F) | 16.652 postos (meta 20.847), 686 automáticas |
| temperatura máx./mín. do ar, umidade relativa, DPV, radiação solar, vento a 2 m, ETo | convencionais (D23, não independentes) | automáticas (M1) | automáticas (M1) | automáticas (F) | 686 automáticas, 626 convencionais |
| escoamento total | vazão (B2, B3) | vazão (B3, B1) | vazão (B4) | ANA telemétricas (F) | 512 bacias (240 em 2026) |
| escoamento superficial × subsuperficial | — | escoamento de base (B5) | — | — | bacias dos grupos 5–9 |
| evapotranspiração real | balanço (T2, T3), GLEAM (T4) | balanço, GLEAM, MOD16 (T1, T3, T4) | sem verdade até set/2027 | sem verdade | 512 bacias |
| transpiração | sem fonte | sem fonte | sem fonte | — | — |
| umidade do solo 0–5 e 0–100 cm | GLDAS 2.0 (U3, só o ritmo) | SMAP L3/L4, GLDAS (U1–U4) | SMAP (U1) | SMAP (F) | ~7.800 células de ~33 km |
| temperatura do solo e da folha | — | GLDAS, MODIS (S1/S2) | idem | — | ~7.800 células |
| precipitação efetiva, déficit hídrico, amplitude térmica | regras físicas (D1) | D1 | D1 | — | todos os pixels e dias |

### B. Regra para qualquer correção nova que os resultados pedirem (a mais rigorosa)
1. **Protocolo antes:** cada correção nova ganha protocolo próprio, datado e publicado antes de ver o dado de teste.
2. **Três conjuntos separados:** ajuste (metade das unidades, sorteio por região), escolha (outra parte) e teste final
   em unidades **e** anos nunca usados (validação cruzada por blocos no espaço de 2° e no tempo por ano inteiro;
   Roberts et al. 2017). Nada do teste entra no ajuste.
3. **Modelo mais simples primeiro:** viés constante → por região e mês → quantis; só sobe de complexidade se o mais
   simples falhar no teste (parcimônia; Maraun e Widmann 2018 para correção de viés).
4. **Aceite:** o quadro do D35 com IC por blocos e Holm (emenda 4) no **Brasil e em todos os estratos** (região, clima,
   estação do ano), em **todos os períodos com verdade** (emenda 1); nenhum veto; efeito acima da margem.
5. **Robustez:** a mesma conclusão em pelo menos duas verdades independentes quando existirem (ex.: ANA e automáticas;
   SMAP e colocação tripla) e com e sem as estações suspeitas.
6. **Física:** a correção não pode quebrar nenhuma regra do D1, nem o balanço (precipitação = ET real + escoamento +
   variação do armazenamento, dentro do erro do D22), nem conservar mal o total do mês.
7. **Sem degraus:** conferência no tempo (D28) e nas divisas (D26) antes de aprovar.
8. **Incerteza publicada:** cada valor corrigido sai com o selo de confiança por variável, região e período.
9. **Decisão do responsável** pelo quadro de evidências; gravar só com o "pode gravar"; o SAB_V1 nunca é regravado.

## Emenda 8 (06/12/2026, 21h25, Brasília): T5 com o GLEAM 4.3a (transpiração, evapotranspiração real, umidade do solo)
Autorização do responsável (06/12, ~21h20): "Pode t5". Fixada antes de baixar qualquer dado do GLEAM (a sonda só listou
as pastas). Código: `pesquisa/sab_v2/d37_t5.py`; fila `so=d37_gleam,d37_t5`.
1. **Fonte:** GLEAM v4.3a mensal (SFTP aether.ugent.be:2225; conta do responsável, credencial só nos segredos do
   GitHub), 1980–2025, 0,1°: E (evapotranspiração real), Et (transpiração), Eb (evaporação do solo), SMs (umidade do solo
   superficial), SMrz (zona das raízes). Fluxos em mm/mês (mm/dia × dias do mês, se o arquivo disser mm/dia).
2. **Unidade de comparação:** as 897 bacias do CAMELS-BR; média na bacia = centros de pixel de 0,1° dentro do polígono,
   peso cos(lat) (bacia menor que um pixel: o pixel mais perto). O SAB vem das somas mensais por bacia já extraídas no
   D12 (`resultados_d12/mensal`), como entregue (com os mínimos ET real ≤ ETo e transpiração ≤ ET real).
3. **T5a, evapotranspiração real anual** (ano hidrológico out–set) × E, atual × SAB_V2 (T2 fora da amostra, os mesmos 10
   grupos do T3/T4), 1981–2000 e 2001–2018; 2019–2025 só o atual (o T2 na grade não existe). Quadro do D35 com blocos de
   2° e Holm (emenda 4); principal |viés| %. GLEAM é referência, não verdade: o balanço (T1–T3) continua o principal.
4. **T5b, transpiração mensal** (`Transpiracao_Planta_mm`) × Et e × Eb, 1980–2000 e 2001–2025, todas as bacias com ≥ 24
   meses. **Regra:** a banda "se comporta como evaporação do solo" se o r com Eb for maior que com Et (quadro "melhora",
   p Holm < 0,05) no Brasil e sem "veto" em nenhuma região. Se sim: aviso no dicionário e proposta ao responsável de
   trocar a fonte da transpiração no SAB_V2, com protocolo próprio (emenda 7, seção B). Se não: aviso com as métricas.
   Também sai a parte da ET real (SAB transpiração/ET real × GLEAM Et/E e Eb/E) por região. Nenhuma correção sai do T5.
5. **T5c, umidade volumétrica do solo mensal**, atual: 0–5 cm × SMs e 0–100 cm × SMrz, 1980–2000 e 2001–2025; valor e
   r das anomalias mensais (a zona das raízes do GLEAM não é 0–100 cm: vale o ritmo). É a segunda verdade independente
   do U (emenda 7, B5), sem decisão sozinha.
6. **Cobertura (emenda 7, A):** transpiração passa a ter verdade de referência 1980–2025 (GLEAM, T5); 2026 e previsão
   continuam sem fonte. `d37_t5` entra na lista de tarefas finais do aviso da issue #25.

## Emenda 9 (06/12/2026, 21h35, Brasília; horário corrigido pelo commit, antes escrito 21h55): as outras variáveis do GLEAM (evaporação potencial, suas partes, estresse e divisão)
Autorização do responsável (06/12, ~21h50): "Pode emenda 9". Base: README e Log do GLEAM 4.3 lidos do servidor
(`pesquisa/resultados_d37/GLEAM_DOCS.md`): E = Et + Eb + Ew + Ei + Es + Ec; S = E/Ep; Ep pela equação de Penman (saldo de
radiação, temperatura do ar, vento, altura da vegetação, DPV), com as partes radiativa (Ep_rad) e aerodinâmica (Ep_aero);
camadas do solo de 5 cm e 95 cm desde a 4.3; forçantes da 4.3a: MSWX (radiação, temperatura, DPV), ERA5 (vento), MSWEP
(precipitação), ESA CCI (umidade do solo assimilada). Fixada antes de baixar estas variáveis. Código: T5d em
`pesquisa/sab_v2/d37_t5.py` (a tarefa `d37_t5` baixa o que faltar antes de analisar).
1. **Dados novos:** Ep, Ep_rad, Ep_aero, S, Ei, Ew, Es, Ec mensais 1980–2025 (~20 GB, um arquivo por vez), média na bacia
   como na emenda 8.
2. **Comparações (mensais, 1980–2000 e 2001–2025, só o atual; no histórico o SAB_V2 tem a mesma meteorologia):**
   Ep × evapotranspiração de referência; Ep_rad × termo da radiação e Ep_aero × termo aerodinâmico da FAO-56, calculados
   com as médias do mês do SAB (temperaturas máxima e mínima do ar, DPV, radiação solar, vento a 2 m, altitude, latitude;
   G = 0; ensaio: a soma reproduz a ETo gravada com r 0,999 e viés −0,7%; Exemplo 17 da FAO-56 no teste sintético);
   S × ET real ÷ ETo; divisão da ET real: (ET real − transpiração) do SAB × (E − Et) e × (E − Eb) do GLEAM.
   Fechamento do GLEAM (E × soma das partes) informado.
3. **Regra:** aviso na variável quando, no Brasil, o r mediano das anomalias mensais < 0,5 ou (Ep e S) o |viés| %
   mediano > 25%; regiões com r mediano das anomalias < 0,5 listadas. Ep_rad aponta a radiação solar; Ep_aero, o vento a
   2 m e o DPV; Ep, a evapotranspiração de referência; S, o déficit hídrico. A divisão da ET real conta como segunda
   evidência do T5b. O GLEAM é referência (reanálise e satélite), não verdade: as estações (M1, D23) continuam o
   principal da meteorologia. Nenhuma correção sai do T5 (emenda 7, seção B).
4. **H (calor sensível): fora** (o SAB não tem saldo de radiação da superfície; não dá comparação confiável).
5. Texto da emenda 8, item 5, corrigido pela documentação: a zona das raízes do GLEAM 4.3 vai a 100 cm (5 + 95 cm); o
   principal continua o r das anomalias; o viés passa a ser comparável.

## Emenda 10 (07/12/2026, ~10h05, Brasília): escala mensal no M1, fixada antes de qualquer resultado do M1
Pedido do responsável (07/12): "Mas isso para todas as variáveis?" (o mensal em todos os períodos, como no P1) e "Sim
pode fazer". O M1 ainda não rodou (`d37_m1_dados`, `d37_m1_extrair` e `d37_m1_analise` na fila).

**O que entra:**
1. **Escala mensal no M1**, além da diária, com os mesmos períodos (2000–2012, 2013–2025, 2026, 2000–2026) e os mesmos
   estratos (Brasil, 5 regiões, 5 climas e, na precipitação, sem as marcadas da emenda 7 do D35). As variáveis são as
   temperaturas máxima e mínima do ar, a umidade relativa do ar, o déficit de pressão de vapor, a radiação solar, a
   velocidade do vento a 2 m, a evapotranspiração de referência e a precipitação.
2. **Só meses completos:** todos os dias do mês com a estação e o SAB, depois do controle de qualidade e do
   deslocamento do dia. **(Substituído pela emenda 11: ≥ 90% dos dias e sem falha de 5 seguidos; 100% vira sensibilidade.)**
   - Precipitação e ETo: total do mês.
   - Demais variáveis: média do mês.
3. **Métricas:** as mesmas da diária. A r das anomalias é calculada sem o ciclo do ano (média do mesmo mês na própria
   estação).
4. **Por estação:** exige ≥ 12 meses (≥ 6 em 2026).
5. **IC por blocos e Holm:** continuam sobre o viés mediano diário. Na média do mês, o viés é o mesmo; no total do mês,
   é o diário × dias.
6. **Teste sintético antes:** mês completo entra, mês com um dia faltando sai, total e média corretos, anomalia sem o
   ciclo (`D37M1_SINTETICO=1`).
7. Nada mais muda no M1. A escala diária fica igual, porque o código só foi reorganizado.

## Emenda 11 (07/12/2026, ~10h40, Brasília): regra do mês válido (≥ 90% dos dias) e sensibilidade (itens 1 e 2 revistos pela emenda 12)
Pedido do responsável (07/12): "Sobre os meses completos não pode ocorrer de alguns meses ter 85 90% dos dados [...]
e prejudicar em um conjunto final dos dados?" e "Sim pode aplicar, mas sempre seguindo com rigor análises estatísticas
e conforme a literatura".

**1. Regra principal do mês válido** (escala mensal do M1, do P2 e de toda chamada de `avaliar_chuva` daqui em diante;
substitui o "só meses completos" da emenda 10):
- o mês vale com **≥ 90% dos dias** com estação e SAB, depois do controle de qualidade e do deslocamento do dia;
- e **nenhuma falha de 5 ou mais dias seguidos dentro do mês**, contando o começo e o fim do mês.

**2. Literatura**
- A OMM (WMO-No. 1203, 2017, *Guidelines on the Calculation of Climate Normals*) aceita valor mensal com até 10 dias
  faltando e menos de 5 seguidos.
- A regra mais antiga, "3/5" (WMO-No. 341, 1989), aceita até 5 faltando e até 3 seguidos.
- A nossa regra fica entre as duas: no máximo 3 dias faltando num mês de 30 dias e nenhuma falha de 5 seguidos.

**3. Comparação pareada**
- Estação e SAB são somados ou médios **nos mesmos dias**. Assim, o dia que falta não cria viés na comparação.
- Precipitação e ETo usam o total dos dias pareados, sem completar os que faltam.
- As demais variáveis usam a média dos dias pareados.

**4. Sensibilidade obrigatória**
- Na mesma saída: regra de 100% (a antiga) e regra de ≥ 80% (com a mesma falha máxima).
- A conclusão "muda" quando a diferença passa das margens do D38 §1: r 0,02; KGE 0,05; MAE 5%; |viés| 3 pontos.
  - No P1 e no P2, compara-se a diferença SAB_V2 − atual em cada regra.
  - No M1, compara-se cada medida entre as regras.
- Onde muda, o caso é marcado no quadro único.

**5. P1** (já tinha saído em 07/12, 07h59, com a regra de 100%)
- A sensibilidade é **feita depois do resultado**, em arquivo à parte: `pesquisa/resultados_d37/P1_MENSAL_SENSIBILIDADE.md`,
  na tarefa `d37_p1_mensal`.
- Não muda a recomendação do P1, que usa as métricas diárias por estação, e não substitui o `P1.md`.

**6. Recomendações do D37:** continuam saindo das métricas diárias por estação. A escala mensal é evidência para o quadro do D35.

**7. Teste sintético antes**
- Mês de 30 dias com 27 pareados e falhas curtas: vale na regra principal e não na de 100%.
- Falha de 5 dias seguidos, no meio ou no fim do mês: o mês sai.
- ≥ 80% aceita 24 dias.
- O total é somado só nos dias pareados.
- Variáveis `D37_SINTETICO=1` e `D37M1_SINTETICO=1`.
8. **Correção no mesmo dia (07/12, ~15h):** o P2 (e o P2A) também já tinham saído (07/12, 09h03) com a regra de 100%. A
   sensibilidade deles também é **feita depois do resultado**, em arquivos à parte (`P2_MENSAL_SENSIBILIDADE.md`,
   `P2A_MENSAL_SENSIBILIDADE.md`; tarefa `d37_p2_mensal`), sem mudar a recomendação. A regra principal nova vale para o
   M1 e para o que rodar daqui em diante.

## Emenda 12 (07/12/2026, ~18h05, Brasília): máximo de dados por variável, 2026 parcial e sensibilidades da literatura
Pedidos do responsável (07/12):
- "analisar de cada variável o maior número de dados possíveis mas respeitando aquelas regras de 90% [...] indiferente
  se não tem os dados completos em 2026, pois creio que somente em janeiro de 2027 teremos o ano completo";
- "Tudo está de acordo com análises estatísticas e com a literatura?" e "Sim, pode aplicar tudo".

Fixada antes dos resultados que ela afeta (M1 ainda não rodou; U histórico 2026 e S 2026 refeitos depois desta emenda).

**1. Máximo de dados, sem corte comum**
- Cada variável usa **todo o período de cada fonte**, do primeiro ao último mês publicado (Klemeš, 1986; Wilks, 2019).
- Mês sem imagem, ou sem o par estação × SAB, fica de fora **em silêncio**: não para a extração.
  - Conserto no código: `d37_u.media` devolve bandas mascaradas em mês vazio; vale para o U histórico e para o S.
- Quais meses ficaram de fora sai no inventário (item 8).

**2. 2026 parcial**
- 2026 entra com os meses válidos que já tem.
- Medidas **anuais** de 2026 (evapotranspiração real por ano hidrológico, balanços) só com o ano completo.
- Tudo de 2026 é **refeito em janeiro de 2027**, com o ano fechado.
- Para comparar 2026 com o passado sem misturar estação do ano, o M1 tem um período a mais: **"2000–2025 (mesmos meses de
  2026)"** (só os meses do calendário que 2026 já tem).

**3. Mês válido: falha máxima de 3 dias seguidos** (revê a emenda 11, item 1)
- Principal: **≥ 90% dos dias pareados e no máximo 3 dias seguidos sem par** (antes: nenhuma falha de 5 ou mais).
- Sensibilidade: 100% e ≥ 80% (≥ 80% com a mesma falha máxima de 3 dias).
- Literatura (corrige o item 2 da emenda 11):
  - regra "3/5" da OMM (WMO-No. 341, 1989): sem valor mensal com mais de 3 dias seguidos ou mais de 5 no total faltando;
  - WMO-No. 1203 (2017): sem valor mensal com 11 ou mais dias faltando. O segundo critério dela (dias seguidos) **não foi
    conferido no texto oficial** (o PDF da OMM não abriu daqui); a emenda 11 tinha escrito "menos de 5 seguidos" sem
    conferir;
  - total mensal de precipitação: a prática convencional não aceita dia faltando. Aqui o dia faltando é aceito porque a
    comparação é **pareada** (o mesmo dia sai da estação e do SAB). A regra de 100% fica na sensibilidade.
- Resultado: a regra principal cumpre a "3/5" nos dias seguidos e fica abaixo das duas no total (≤ 3 faltando num mês
  de 30 dias).
- O P1 e o P2 já saíram (07/12) com a regra de 100%. As sensibilidades mensais deles (`*_MENSAL_SENSIBILIDADE.md`) foram
  feitas com a falha de 5 dias e ficam como estão (registro). O M1 e o que rodar daqui em diante usam 3 dias.

**4. Janela das horas da máxima e da mínima** (M1, sensibilidade)
- Principal: o D6 (≥ 20 das 24 horas do dia UTC).
- Sensibilidade: o dia só vale com **todas** as horas da janela típica do extremo:
  - máxima: 15 a 21 UTC;
  - mínima: 06 a 12 UTC.
- Mede quanto o extremo perdido numa hora em branco pesa (WMO-No. 8, 2018, cap. 2).
- Saída: tabela "sensibilidade à janela das horas" no M1.md, diária e mensal. Margens do D38 §1.

**5. Falta não aleatória** (M1; Little e Rubin, 2019)
- Em cada estação, compara a anomalia do SAB (que não falta) nos dias **sem** dado da estação com os dias **com** dado.
- Erro padrão com n efetivo pela autocorrelação de 1 dia: n·(1−ρ)/(1+ρ) (Wilks, 2019, cap. 5).
- Marca a estação com |t| > 3 e ao menos 30 dias sem dado.
- Brasil: diferença mediana com IC 95% por blocos de 2°; Holm entre as variáveis.
- Sensibilidade: medidas sem as estações marcadas (diária e mensal). Se mudar pelas margens do D38, o caso vai ao quadro
  único com aviso.

**6. Tamanho do bloco e outra correção para muitos testes** (quadro do D37 e D38; só leitura)
- O IC por blocos é refeito com blocos de **1° e 4°** (Künsch, 1989; Lahiri, 2003), além do de 2°.
- Ao lado do Holm, sai o p de **Benjamini e Hochberg (1995)**, que controla a taxa de falsas descobertas.
- Coluna "Muda com" no quadro: bloco 1°, bloco 4°, BH, margem × 0,5 ou × 2.
- No D38: coluna "Com BH (leitura)" ao lado das margens × 0,5 e × 2.
- **A decisão continua a do protocolo** (bloco de 2°, Holm, margem do D38 §1). Onde muda, o caso é marcado.

**7. Consertos que esta emenda leva junto**
- U histórico e S: mês de 2026 sem imagem derrubava a extração (consertado pelo item 1).
- Vigia das cadeias:
  - estava cego, porque rodadas presas de 04 a 06/12 contavam como "em andamento";
  - agora cada cadeia é olhada pela própria rodada;
  - cadeia sem sinal há mais de 36 h só vai ao LOG e nunca é religada sozinha.
- D38: linhas sem unidade (n = 0) derrubavam a leitura dos quadros e ficam de fora. Linhas por estação do ano
  ("Brasil · DJF") passam a ser lidas como Brasil (antes saíam "sem Brasil").

**8. Inventário dos períodos** (`rotinas/conferencia/inventario_periodos.py`, tarefa `inventario_periodos`)
- Só lê o Earth Engine.
- Para cada fonte: primeira e última data, meses sem imagem e meses incompletos.
- Saídas: `registro/INVENTARIO_PERIODOS.md` e `rotinas/conferencia/periodos.json`.
- Rodar todo mês exige agendamento na `main` (PR): fica para depois, com autorização.

**9. Testes sintéticos antes** (todos passaram em 07/12)
- `D37_SINTETICO=1`: BH ≤ Holm e o exemplo clássico; regra do mês.
- `D37M1_SINTETICO=1`:
  - 3 dias seguidos ficam e 4 tiram o mês;
  - a janela das horas tira o dia que perdeu uma hora dentro da janela e mantém o que perdeu fora;
  - a falta ligada à anomalia é marcada e a falta ao acaso não;
  - "mesmos meses" seleciona só os meses de 2026.
- `VIGIA_SINTETICO=1`: rodada presa não esconde cadeia morta; cadeia antiga não é religada; cadeia na fila do GitHub não
  é dada como parada.
- `INVENTARIO_SINTETICO=1` e `D38_SINTETICO=1`.

## Emenda 13 (07/12/2026, ~18h25, Brasília): as variáveis das bases que já usamos e ficaram sem conferir
Pedidos do responsável (07/12): "temos algumas bases de dados que estamos apenas conferindo algumas variáveis mas vai que
essas tem outras variáveis que podemos usar tbm para conferência?", "Você está me dizendo que pegou dados parciais no dia
e não amostragem toda?" e "Sim, pode fazer a emenda 13 com tudo".

Fixada antes de qualquer resultado das partes novas. Tudo é só leitura. Valem as regras das emendas 4, 11 e 12: mês
válido, blocos de 2°, Holm, margens do D38.

**1. SMAP L3 da tarde** (`d37_u.py dia_pm` e `tarde`; saída `U_SMAP_TARDE.md`)
- A manhã (6h) **continua a referência principal**: perto das 6h o solo e a planta estão quase na mesma temperatura, e
  a medida erra menos (guia do produto SMAP L3).
- A tarde (18h) e "manhã + tarde" (média das passagens do dia) entram como **sensibilidade**, com o mesmo U1/U2:
  - IC por blocos e colocação tripla;
  - quantos dias com SMAP cada célula ganha.
- Se a recomendação mudar com a tarde, o caso é marcado no quadro único.
- O arquivo é `U_tarde_sens.csv` e não `*_quadro.csv`: o D38 não o lê como teste novo.

**2. MODIS Aqua** (`d37_e13.py`)
- MYD11A2, de dia (13h30) e de noite (01h30), 2002–2026, ao lado do Terra que o S já usa (10h30 e 22h30).
- **Cada horário é comparado separado**, e a média dos 4 horários vem ao lado. Média de fotos de horas diferentes não
  substitui a comparação por horário.
- Temperatura da folha: comparada com o dia, a noite, a média do Aqua e a média dos 4 horários. Temperatura do solo:
  comparada com a noite do Aqua.

**3. Pressão de vapor real pelo ponto de orvalho e pressão atmosférica** (M1, automáticas do INMET)
- ea = média de e°(Td) das horas, com ≥ 20 das 24 horas. Comparada com a do SAB pela FAO-56, eq. 19 (a conta do déficit
  de pressão de vapor).
- **Limite registrado:** nas automáticas, o ponto de orvalho sai do mesmo sensor da umidade relativa. Por isso ele não é
  medida independente da umidade: confere a conta diária do vapor.
- Pressão: média das horas × FAO-56, eq. 7, pela altitude (a que a ETo usa). Só leitura.
- Os anos baixados antes desta emenda são baixados de novo. A rodada do M1 que tinha acabado de começar foi parada
  (07/12, ~18h15) para entrar com isso.

**4. CAMELS-BR** (`d37_e13.py camels`; Zenodo, doi:10.5281/zenodo.3964745)
- Por bacia e mês, 1980–2018:
  - precipitação MSWEP, CPC e CHIRPS;
  - temperaturas mínima, média e máxima do CPC;
  - evapotranspiração real do MGB.
- O mês vale pela regra das emendas 11 e 12, aplicada na série diária da referência.
- O SAB é o das bacias do D12 (`resultados_d12/mensal`, como está).
- **Independência registrada:**
  - o CPC usa estações do GTS, e parte delas também está no BR-DWGD;
  - o MSWEP mistura satélite, reanálise e estações;
  - o MGB é modelo hidrológico.
- **T4:** o MGB entra como terceira referência (atual × SAB_V2, ano hidrológico). Assim, o `T4_quadro.csv` ganha o teste
  "T4 MGB (CAMELS-BR)" e o D38 passa a lê-lo.

**5. TerraClimate, déficit hídrico** (`d37_e13.py`)
- O SAB calcula o déficit hídrico como ETo − ET real (≥ 0), somado no mês. O TerraClimate tem a mesma ideia (`def` =
  pet − aet).
- Período: 1961–1990, 1991–2025 e 2026.
- No mesmo pedido, o `aet` e o `pet` do TerraClimate. O `pet` é Penman–Monteith de referência, então a ETo pode ser
  comparada em valor.

**6 a 8. Só leitura** (entram no quadro único como evidência e não decidem nada sozinhas)
- **6. SMAP L4:** evapotranspiração real e temperaturas do solo (1ª camada) e da superfície, 2015–2026. É modelo com
  assimilação, não medição.
- **7. MOD16, evapotranspiração potencial:** a definição é diferente da FAO-56, então **só o ritmo** (r das anomalias
  mensais), nunca o valor.
- **8. Pressão atmosférica:** item 3.

**9. Fora, com o motivo**
- A previsão e o ERA5-Land de 2026: são a base do SAB nesse ano.
- As entradas do GLDAS (temperatura do ar, precipitação etc.): vêm de reanálise parecida, e a conferência seria em
  círculo.
- Rajada, direção do vento e nível dos rios: não existem no SAB.

**10. Teste sintético antes** (todos passaram em 07/12)
- `D37M1_SINTETICO=1`: Td = 20 °C dá ea = 2,338 kPa; menos de 20 horas deixa o dia vazio; 1013 hPa dá 101,3 kPa; FAO-56,
  eq. 7 e eq. 19.
- `D37U_SINTETICO=1`: alinhar matrizes; média manhã + tarde.
- `D37E13_SINTETICO=1`:
  - regra do mês na série diária (3 dias seguidos ficam e 4 tiram o mês; abaixo de 90% sai);
  - total = média × dias;
  - dia ausente conta como falta;
  - anomalia mensal.
- `D37R_SINTETICO=1`.
- O formato do CAMELS-BR foi conferido num arquivo real (MGB: 898 bacias, 1980–2014).

## Emenda 14 (12/12/2026): F1–F3 depois da trava do SAB_V1, fixada antes de qualquer conta de F1–F3 e antes do código do K1*

Autorização do responsável (12/12/2026): "B, recomendado: pode gravar a emenda 14 do D37 (F1–F3 depois da trava), só texto e antes do código do K1*..." Resolve a nota de 12/12/2026 no fim da emenda 1 (F1–F3 × trava). Nenhuma outra regra, margem ou classe muda.

1. **Mínimo.** O mínimo de **30 emissões** do item 5 da emenda 1 **não muda** e conta **por prazo** (emenda 4, item 8): emissão com o horizonte cortado pela trava conta só nos prazos que tem.
2. **Referência da série inteira: a família V1.7.** (a) fotografias de 08 a 12/12/2026 (`rotinas/resultados/previsao_v2/COLETA.md`); (b) cópia V1.7 da rodada do dia (`SAB_BACKUP_2026_V17G`, guardada em `grandes/previsao_v2/AAAA-MM-DD_v17g.csv.gz` a partir de 13/12/2026, commit 15fe0a3d); (c) de 2027 em diante, o K1* do D42 §11 (Emenda 1 ao D42), recalculado e nunca gravado no Earth Engine. A fotografia com a V1.9 (a previsão que o SAB_V1 entrega desde 13/12/2026) fica **só como leitura**.
3. **Condição.** Esta referência só vale para F1–F3 depois que o teste de equivalência do D42 §11 (item 6, limite de 1×10⁻³ por variável) passar. Até lá, nenhum F1–F3 é calculado com o K1*.
4. **Série.** As emissões de 2026 e de 2027 somam numa **série só**.
5. **F2 e F3 em 2027.** Ficam **sem referência** em 2027 até o SAB_V2 ter previsão de solo e água: o K1* do D42 §11 cobre só as 6 variáveis da fase 1 (D42 §5), não solo e água.
6. **Persistência em 2027.** A linha de persistência (o último dia ERA5 do SAB_V1, emenda 4, item 8) **sai** em 2027, porque o SAB_V1 não recebe mais dia depois de 31/12/2026. O ganho é medido só sobre a **climatologia**.
7. **Regra 5.** Fixada antes do código do K1* e antes de qualquer conta de F1–F3 ou de diferença entre o K1* e a V17G. A coleta atual (`rotinas/previsao/fotografia_v2.py`) só guarda; nenhum resultado foi visto.
