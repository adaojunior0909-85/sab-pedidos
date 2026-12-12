# Frente B: código que decide o SAB_V2 e a V1.9, comparado com os protocolos

Auditoria só de leitura. Feita em 12/12/2026 sobre o sab-pedidos no ramo validacoes-2, commit 4cadc24b (11/12/2026 23:35 UTC).
Nenhum arquivo dos clones foi alterado. Nada foi rodado no Earth Engine.

Limite importante: o clone é raso. O validacoes-2 tem só 60 commits, e a fronteira é 0d08cdce (11/12 05:15 UTC).
Os outros ramos têm histórico até 07/12. O intervalo de 07/12 a 11/12 05:15 não pôde ser lido no git, e o `gh api` foi recusado (403).
Por isso, a regra 5 (seção 1, achado N7) foi conferida pelas datas escritas nos protocolos, nos registros e nos cabeçalhos dos resultados, e não pelo git log.

Contagem: 0 crítico, 2 altos, 7 médios e 10 baixos.

---

## 1. Achados, em ordem de gravidade

### N1: em 2026, o "Sul sem fator (λ = 0)" do SAB_V2 não está no código do P1 nem do P2
- **Gravidade:** Alto
- **Onde:**
  - PROTOCOLO_D37*.md:20, que define o SAB_V2;
  - pesquisa/sab_v2/d37_aprovacao.py:947–948 (parte_p1);
  - pesquisa/chuva/d24_automaticas.py:269–272;
  - pesquisa/chuva/d17_analise.py:30–36.
- **Evidência:**
  - Protocolo, linha 20: "F2w (...) e, por cima, o X7reg (...); em 2026, também o Sul sem fator (λ = 0)".
  - d37_aprovacao.py:947: `F2w = (0.5 * X1 + 0.5 * F2)` e, na 948, `V2 = x7reg(E, F2w, ...)`.
  - X1 vem de d24_automaticas.py:269: `x0 = np.where((DIAS.year == 2026)[None, :], sab, x0c)`.
  - Na 271: `raz = ... A.RAZAO[k].get(r, 1.0)`. Na 272: `x1 = x0 * raz[:, DIAS.month...]`.
  - Em d17_analise.py:30–36, a RAZAO tem o Sul (por exemplo, 5: 'Sul': 1.1449). O fator do Sul fica aplicado também em 2026.
  - `grep -n "lambda\|λ"` em d37_aprovacao.py só acha funções lambda, nas linhas 1051, 1329 e 1330.
  - Nenhum quadro nem texto (P1.md, P2.md, RESUMO) fala em λ.
- **Por que é furo:** o D38 decide a precipitação de 2026 no Sul, e a do Brasil, que contém o Sul, sobre um candidato diferente do SAB_V2 que o protocolo definiu. A linha "2026" do P1 e o quadro do D38 que vem dela (NAO_INFERIORIDADE.md, P1 2026) avaliam outra correção.
  - Se o `sab` de 2026 extraído pelo D24 já era V1.8 (já com a RAZAO), o fator do Sul entra duas vezes em 2026. Isso não foi conferido; ver seção 3.
- **Correção sugerida:** no P1 e no P2, para 2026 e região Sul, usar RAZAO = 1 em X1 antes de montar o F2w (ou o candidato definido). Refazer P1 e P2 de 2026 e o quadro do D38. Declarar em emenda.
- **Status:** NOVO.

### N2: a regra "medida só sobre o P1 e sem melhora no P2 fica só para 2026" (D37 §4) não está no código, e o P1 tem um período "2000–2026" fora do protocolo
- **Gravidade:** Alto
- **Onde:**
  - PROTOCOLO_D37*.md:64–65 e :51;
  - d37_aprovacao.py:952–953 (períodos do P1) e 434–448 (recomendar);
  - resultados_d38/NAO_INFERIORIDADE.md, linhas da tabela do P1.
- **Evidência:**
  - Protocolo, linhas 64–65: "Uma correção que só foi medida sobre a base ERA5-Land (P1) e não melhora no P2 fica só para 2026 e a previsão, não para o histórico."
  - Linha 51: estratos do P1 "2000–2012, 2013–2025, 2026".
  - Código, 952–953: `periodos = {'2000–2012': ..., '2013–2025': ..., '2026': ..., '2000–2026': np.ones(len(anos), bool)}`.
  - recomendar() (434–448) não cruza P1 com P2.
  - O D38 lista o P1 2000–2012, 2013–2025 e 2000–2026 como decisões ("executar…") do histórico.
- **Por que é furo:**
  - Uma melhora vista só no P1 pode aprovar a correção para o histórico, o que o protocolo proíbe.
  - O período 2000–2026 não foi fixado e contém 2000–2012, os anos em que o X7reg foi ajustado (o `DIAS.year <= 2012` da linha 948). A conferência mistura anos de ajuste.
- **Correção sugerida:**
  - Tirar o período '2000–2026' do P1 ou marcá-lo como descritivo, sem entrar no D38.
  - Implementar a regra P1 × P2 em recomendar() e na consolidação do D38.
  - No P1, só os anos 2013–2025 e 2026 contam como teste fora da amostra.
- **Status:** NOVO.

### N3: o D38 ignora os vetos de detecção (POD) e de alarme falso (FAR) que o D37 fixou
- **Gravidade:** Médio
- **Onde:**
  - d38.py:30–33 (MARGEM_ABS);
  - d37_aprovacao.py:43;
  - NAO_INFERIORIDADE.md:1970, 2026 e 2082.
- **Evidência:**
  - d37_aprovacao.py:43 tem `'pod': ('detecção ≥ 1 mm %', 3.0, ...)` e `'far': (..., 3.0, ...)`.
  - MARGEM_ABS do D38 não tem essas métricas, e o resultado sai 'sem_margem'.
  - NAO_INFERIORIDADE.md:1970: "P2A 1961–2025 região Nordeste detecção ≥ 1 mm % ... -3.160 pontos (IC -3.691 a -2.010) | 0.011 | veto | sem_margem". O mesmo acontece no semiárido (2026) e no muito úmido (2082).
- **Por que é furo:** a emenda 1, item 1 do D38 diz que valem as margens que o D37 fixou. Três vetos do D37 somem no D38. Hoje não mudam nenhuma decisão, porque o P2A não decide sozinho, mas a regra escrita não é a executada.
- **Correção sugerida:** pôr 'detecção ≥ 1 mm %' e 'alarme falso ≥ 1 mm %' com 3,0 em MARGEM_ABS (FAR em MENOR_MELHOR) e refazer o quadro.
- **Status:** NOVO.

### N4: o T4 contra o MGB (emenda 13 do D37) não está no T4_quadro.csv nem no D38
- **Gravidade:** Médio
- **Onde:**
  - d37_resto.py:110–115;
  - resultados_d37/T4_quadro.csv;
  - dados/camels_d12/e13_mensal.csv.gz.
- **Evidência:**
  - O código, nas linhas 110–114, acrescenta `('MGB (CAMELS-BR)', ...)` se o arquivo existir, e ele existe hoje (`find` acha pesquisa/dados/camels_d12/e13_mensal.csv.gz).
  - O T4_quadro.csv tem só "T4 GLEAM (CAMELS-BR)" (88 linhas) e "T4 MOD16" (44 linhas).
  - O T4.md é de 08/12 15:12, anterior à extração da emenda 13.
- **Por que é furo:** a emenda 13, item 4 manda o T4 MGB entrar no T4_quadro e ser lido pelo D38. A decisão da evapotranspiração real no D38 foi tomada sem essa referência.
- **Correção sugerida:** refazer o T4 (pedido `T4` na fila) e depois o D38.
- **Status:** NOVO.

### N5: as metades de conferência do P2 são sorteadas de novo a cada execução, sobre um conjunto que depende dos dados
- **Gravidade:** Médio
- **Onde:** d37_aprovacao.py:1005–1012 e 1060–1065 (parte_p2).
- **Evidência:**
  - O sorteio por região é feito sobre os postos com ≥ 3 × 365 dias até NDIAS.
  - Não há lista congelada nem SHA dos postos de escolha e de conferência. Já o P1 usa a lista fixa de dados/d24/estacoes.csv, em d35_tratamentos.py:102–110.
- **Por que é furo:**
  - Se o número de postos válidos muda (mais dias, novo recorte), os postos trocam de metade.
  - A emenda 4, item 3 do D38 pede "postos nunca usados" na fase 2, e isso não pode ser garantido sem a lista gravada.
- **Correção sugerida:** gravar a lista dos postos de conferência do P2 (CSV com SHA-256) e lê-la nas próximas execuções.
- **Status:** NOVO.

### N6: o QC §3 do D38 reprova estações pela discordância com a V1.7, que é uma das versões comparadas
- **Gravidade:** Médio
- **Onde:** d38.py:378, com o QC nas linhas 328–465.
- **Evidência:** o desvio é `ln(s17/e)` menos a mediana das vizinhas. As estações que mais discordam da V1.7 saem, e depois a tabela principal compara V1.7 → V1.8 sobre as restantes.
- **Por que é furo:** é uma autocomparação parcial: as estações são escolhidas pela própria base da comparação. O efeito tende a favorecer a V1.7 na comparação. O próprio protocolo D38 §3 prescreve isso, então o código segue o texto e o furo está no desenho.
- **Correção sugerida:** fazer o QC contra as vizinhas observadas (posto contra postos) ou contra uma referência que não entre na comparação. Ou declarar a limitação e mostrar a sensibilidade sem o QC.
- **Status:** NOVO. Não está nos 11 pontos.

### N7: regra 5, limiares e métricas mudados depois de haver resultado gravado
- **Gravidade:** Médio
- **Onde:**
  - D38 §1.1 (métrica principal = |viés| para todas as variáveis, contra o KGE do escoamento no D37 §4 e no B5 da emenda 6 do D37);
  - D38, emenda 1, item 2 (umidade do solo 0,01 → 0,005);
  - registro/SAB_V2_DECISOES.md:166;
  - d38.py:28–29.
- **Evidência:**
  - d38.py:28 diz "0,005 m³/m³ (...) no lugar dos 0,01 m³/m³ do §1.2 (fixada em 09/12/2026, 09h52)".
  - O registro B1 (linha 166) cita "D38 §1 (já rodado)" com os números de U2 e U1 antes dessa emenda.
  - A emenda diz "sem ver número por estrato". Mas o resultado do Brasil já tinha sido visto: U2 |viés| 0,0582 → 0,0524 (−0,0058), U1 2026 −0,0078 (U_quadro.csv).
  - Com 0,01, a mudança no Brasil fica dentro da margem nos dois sentidos. Com 0,005, a decisão pode mudar de classe nos estratos.
  - A troca do KGE por |viés| no escoamento (07/12) veio depois dos quadros B de 06/12 e não foi declarada como desvio.
- **Situação dos números:**
  - Conferi que, no B5 do Brasil, o KGE também melhora, então a troca de métrica principal não muda o resultado de hoje.
  - Para a margem do solo, não refiz a classificação com 0,01 para saber se algum estrato mudou.
- **Outras mudanças feitas depois de haver resultado, todas declaradas como desvio no texto:**
  - D38, emenda 2, item h;
  - D38, emenda 4 (fase 2, depois do quadro final);
  - D35, emenda 12 (o Sul volta à V1.8, `sim.FORA_V19R`);
  - D37, emenda 11 (sensibilidades).
- **Por que é furo:** a regra 5 manda fixar antes de rodar. As duas primeiras mudanças acima foram feitas depois de haver números e não estão marcadas como desvio.
- **Correção sugerida:** registrar as duas como desvio declarado e mostrar no D38 a classificação com a margem e a métrica originais ao lado das novas.
- **Status:** NOVO. O histórico git de 07/12 a 11/12 não pôde ser lido (clone raso).

### N8: a guarda e o veto da V1.9 revista usam o N_MIN 10 do D38, mas a emenda 12 do D35 decide com ≥ 5 estações
- **Gravidade:** Médio
- **Onde:** cascata/v19r.py:468–469 (d38.classificar com r.n); d38.py:49 (`N_MIN = 10`); PROTOCOLO_D35, emenda 12 (MIN_EST 5).
- **Evidência:** `t['classe'] = [d38.classificar(r.metrica, r.v18, r.mud, r.lo, r.hi, r.n, ...)]`. Com n de 5 a 9, a classe é 'pequeno'. guarda_volta (473–479) só volta região com `classe == 'veto'`.
- **Por que é furo:** uma rede com 5 a 9 estações numa região entra na decisão da célula (MIN_EST 5), mas nunca veta. Uma piora real nessas redes passa sem voltar à V1.8.
- **Correção sugerida:** usar o mesmo mínimo nos dois lados, ou declarar que estratos de 5 a 9 estações não vetam. Mostrar quantos (região, rede) caíram em 'pequeno'.
- **Status:** NOVO. Relacionado ao ponto 10 da revisão (a guarda passa com qualquer número de redes), mas é outro mecanismo.

### N9: pesos por colocação tripla da V19R com R² ausente viram peso 1 sem aviso, e são estimados com as duas metades
- **Gravidade:** Médio
- **Onde:** cascata/v19r.py:490–504 (pesos_tc) e 634–641 (metades).
- **Evidência:** quando o R² sai NaN, o peso cai em 1 sem registro. Os pesos usam todas as estações, inclusive as da metade de conferência.
- **Por que é furo:** a metade de conferência entra, em parte, na escolha (vazamento pequeno). Um peso que falha vira peso cheio sem aparecer em nenhum relatório.
- **Correção sugerida:** estimar os pesos só na metade de escolha, contar e listar os NaN, e decidir antes o que fazer com eles.
- **Status:** NOVO.

### N10: casos que somem em silêncio fora da lista da revisão
- **Gravidade:** Baixo
- **Onde:**
  - d37_m1.py:150–152 (arquivo ilegível pulado só com print);
  - m7reg_sim.py:170–171 (`except: pass`);
  - m7reg_sim.py:271–272 (`except ... continue` na leitura do MapBiomas);
  - d38.py:136–137 (linhas com n = 0 ou NaN saem; ver ponto 10).
- **Por que é furo:** a perda não é contada no relatório, então um quadro pode decidir sobre menos estações do que diz.
- **Correção sugerida:** contar e escrever o número de casos descartados em cada saída.
- **Status:** NOVO (exceto d38.py:136, que é o ponto 10).

### N11: o D38 rotula a evapotranspiração real anual como mm/mês
- **Gravidade:** Baixo
- **Onde:** d38.py:47 (`UNIDADE_VAR = {... 'T': 'mm/mês' ...}`); NAO_INFERIORIDADE.md:354 e 596; LOCAL.md:215.
- **Evidência:** T1 a T5a são anuais (ano hidrológico). O NAO_INFERIORIDADE mostra MAE 139,476 "mm/mês", e o LOCAL.md diz mm/ano.
- **Correção sugerida:** 'T': 'mm/ano' (e conferir 'B').
- **Status:** NOVO.

### N12: o rótulo VARIAVEL['T5'] está errado
- **Gravidade:** Baixo
- **Onde:** d38.py:39–40.
- **Evidência:** `'T5': 'evapotranspiração real × balanço hídrico'`, mas o T5 do D37 compara com o GLEAM (PROTOCOLO_D37:317–320 e 349: T5a, evapotranspiração real anual × E; T5b, transpiração × Et e Eb). O balanço hídrico é o do T1 ao T3.
- **Correção sugerida:** corrigir o texto.
- **Status:** NOVO.

### N13: o texto diz "falha de 5 dias" e o código usa no máximo 3 dias seguidos
- **Gravidade:** Baixo
- **Onde:** d37_aprovacao.py:141 (REGRAS_MES 'mensal' (0.9, 4)) contra 915–916 e 976.
- **Correção sugerida:** alinhar o texto ao código (ou o código ao protocolo, se o protocolo diz 5).
- **Status:** NOVO.

### N14: o deslocamento de dia do P2 testa só {0, −1}, e o protocolo diz −1, 0 e +1; o de 2026 é aplicado por cima do histórico
- **Gravidade:** Baixo
- **Onde:** d37_aprovacao.py:1042 (`def desloca`), 1051 (`desloca(P26[am26], k)`) e 1055 (`P[:, i26] = desloca(P26, lag26)`).
- **Por que é furo:** um teste a menos do que o fixado. O rótulo do deslocamento de 2026 sugere absoluto, mas ele é relativo ao do histórico.
- **Correção sugerida:** testar os três e explicar o rótulo.
- **Status:** NOVO.

### N15: a classificação 'nao_inferior' do D38 inclui mudança = 0
- **Gravidade:** Baixo
- **Onde:** d38.py:92–110 (classificar).
- **Por que é furo:** o §1 do D38 pede a estimativa "do lado bom". Com zero exato, uma variável sem nenhuma mudança conta como não inferior. É de efeito pequeno.
- **Status:** NOVO.

### N16: anos 2026/2027 fixos no código
- **Gravidade:** Baixo
- **Onde:** m2_pixels.py (ANOS até 2027 e MESES_2026).
- **Por que é furo:** em 2027, o código não acompanha o ano sem edição manual.
- **Status:** NOVO.

### N17: o período do MOD16 é rotulado '2001–2018', mas os dados começam em 2002
- **Gravidade:** Baixo
- **Onde:** d37_resto.py:107 (`(2002, 2018)`) e o rótulo f'2001–{a1}' na linha 118.
- **Status:** NOVO.

### N18: o comentário do erro da umidade do solo em decidir.py descreve outra coisa
- **Gravidade:** Baixo
- **Onde:** cascata/decidir.py, função erro().
- **Evidência:** o comentário diz "viés médio absoluto do ponto". O código calcula |viés médio do conjunto|.
- **Status:** NOVO.

### N19: o RESUMO do D37 mostra números de U que não batem com o U_quadro.csv atual
- **Gravidade:** Baixo (é sintoma do ponto 2)
- **Onde:** resultados_d37/RESUMO_SAB_V2.md:14 contra U_quadro.csv (Brasil).
- **Evidência:**
  - RESUMO: "U2 SMAP 2015–2023: 0.070 → 0.058 (-0.012; melhora)" e "U1 SMAP 2026: 0.063 → 0.054 (-0.008; neutro)".
  - CSV: U2 0,0582 → 0,0524 (−0,0058; neutro) e U1 0,0567 → 0,0489 (−0,0078; melhora).
  - A classe se inverte nos dois.
  - O RESUMO_SAB_V2.md:43 diz que a umidade do solo em 2026 "não aprovada (... neutro)", mas o quadro atual dá 'melhora' no U1 do Brasil.
- **Status:** JÁ CONHECIDO, ponto 2. Acrescento a evidência numérica.

---

## 2. Status dos já conhecidos

Os 11 pontos são os de /mnt/project-files/sab_v2_preparo/REVISAO_CONFERENCIAS.md, revisados em 6aea905.

Depois daquele commit, só mudaram sim.py, v19r.py (+1 linha perto da 1332), v18_diario.py, fila.py, PROTOCOLO_D35 (desvio do Sul) e d39_teste_bandas.py (novo). As linhas abaixo foram reabertas agora em 4cadc24.

| # | Ponto | Status | Linha atual |
|---|---|---|---|
| 1 | D38 lê quadros que não devia (todo `*_quadro.csv`) | não corrigido | d38.py:131 (`glob ... '*_quadro.csv'`) |
| 2 | RESUMO do D37 velho e incompleto | não corrigido | d37_aprovacao.py:1121–1157; RESUMO linha 1 "07/12/2026 09:03"; ver N19 |
| 3 | ok_ambas no P1 (escolha usa a conferência) | não corrigido | d35_tratamentos.py:631–632 |
| 4 | V1.9 diária | corrigido em boa parte em 92d4c23 (v18_diario.py); não reconferido | — |
| 5 | U: mesmo SMAP, todas as células, cache sem versão | não corrigido | d37_u.py:158 (cache), 395–443 |
| 6 | T1/T2/T3 com o mesmo P − Q | não corrigido | FAMILIA em d38.py:44–45 junta os três |
| 7 | M7reg sem teste contra vazão (conferência compara direção com o próprio modelo) | não corrigido | m7reg_sim.py:25–26; o mesmo padrão aparece na conferência (c) de m2_pixels.py, que compara com d33_bacias_2026 |
| 8 | INMET tratado como independente | não corrigido | d39_evaonline.py:3 |
| 9 | P2A com todos os postos | não corrigido | d37_aprovacao.py:1075 |
| 10 | Casos que somem em silêncio; Holm; guarda | não corrigido | d38.py:136–137; v19r.py:1074, 1085, 1104 (`except Exception`); guarda em v19r.py:477 passa com qualquer número de redes (`bool(len(g)) and ...all()`) |
| 11 | D29 e menores | não corrigido | d29_incerteza.py:17 (semente fixa 20261201), 24, 30 |

Os já conhecidos das auditorias de unidades e da emenda 3 do D39 não são retomados aqui. Nesta frente não achei nada no código de decisão que os contradiga.

---

## 3. O que não deu para abrir ou conferir

- **Histórico git de 07/12 a 11/12 05:15 UTC:** o clone é raso e o `gh api` foi recusado (403). Por isso, o N7 não tem hash de commit; usei as datas escritas nos textos.
- **Se o `sab` de 2026 extraído pelo D24 era V1.7 ou V1.8:** isso decide se, no N1, o fator do Sul em 2026 entra uma ou duas vezes.
- **Margem do solo:** não refiz a classificação de U com 0,01 por estrato (N7).
- **sab-motor:** não aberto nesta frente.
- **Não lidos em detalhe:**
  - cascata/testes.py, historico.py, alternativas.py, metricas.py, estratos.py e v19.py;
  - pesquisa/d30*;
  - sab_v2/gleam_sonda.py e d39_cota_ee;
  - resultados_cascata/V19R_TECNICA.md.
- **V19R:** a V19R_DECISAO.md (11/12 18:30) foi conferida contra a V19R_CONFERENCIA.csv e bate.
  - Brasil: todas as linhas 'nao_inferior', guarda ok.
  - Sul no SMAP: L2 MAE 0,0810 → 0,0781, Holm 0,036, a única 'melhora'. Isso confere com o texto do desvio do Sul na emenda 12 do D35.

---

## 4. Conferência das fontes

Cada citação foi reaberta agora com sed -n ou grep -n, em 4cadc24, exceto onde indicado.

| Citação | Conferida |
|---|---|
| PROTOCOLO_D37:20 "em 2026, também o Sul sem fator (λ = 0)" | ✅ |
| PROTOCOLO_D37:51 (períodos do P1) e 64–65 (regra P1 × P2) | ✅ |
| d37_aprovacao.py:947–948 (F2w e V2) e 952–953 (período 2000–2026) | ✅ |
| d37_aprovacao.py:43 (pod/far 3,0) | ✅ |
| d37_aprovacao.py:141, 915–916 e 976 (3 contra 5 dias) | ✅ (lido na sessão anterior, mesmo commit) |
| d37_aprovacao.py:1005–1012, 1060–1065 e 1075 (metades e P2A) | ✅ (1075 reaberta agora; as outras lidas na sessão anterior, mesmo commit) |
| d37_aprovacao.py:1051 (desloca de 2026) | ✅ |
| d24_automaticas.py:269–272 (x0 de 2026 = sab; x1 = x0 × RAZAO) | ✅ |
| d17_analise.py:30–36 (RAZAO com o Sul) | ✅ |
| d38.py:28–33 (MARGEM_UMIDADE e MARGEM_ABS sem POD/FAR) | ✅ |
| d38.py:39–40 (VARIAVEL T5), 47 (UNIDADE_VAR) e 49 (N_MIN 10) | ✅ |
| d38.py:131–142 (leitura dos quadros, n > 0, split do estrato) | ✅ |
| d38.py:378 (ln(s17/e)) | ✅ (lido na sessão anterior, mesmo commit) |
| NAO_INFERIORIDADE.md:1970, 2026 e 2082 (vetos de detecção como sem_margem) | ✅ |
| NAO_INFERIORIDADE.md:354 e 596 (mm/mês) e LOCAL.md:215 (mm/ano) | ✅ (sessão anterior) |
| T4_quadro.csv só com GLEAM e MOD16; d37_resto.py:107–118; e13_mensal.csv.gz existe | ✅ |
| U_quadro.csv (Brasil) e RESUMO_SAB_V2.md:14 e 43 | ✅ |
| registro/SAB_V2_DECISOES.md:166 (B1 cita o D38 já rodado) | ✅ (sessão anterior) |
| d35_tratamentos.py:631–632 (ok_ambas) | ✅ |
| m7reg_sim.py:25–26 | ✅ |
| m7reg_sim.py:170–171 e 271–272 | ✅ (sessão anterior) |
| d37_u.py:158 (cache) | ✅ |
| d39_evaonline.py:3 | ✅ |
| v19r.py:466–479 (Holm, classificar, guarda) | ✅ |
| v19r.py:1074, 1085 e 1104 (except) | ✅ |
| v19r.py:490–504 (pesos_tc) | ✅ (sessão anterior) |
| d29_incerteza.py:17, 24 e 30 | ✅ |
| d37_m1.py:150–152 | ✅ (sessão anterior) |
| decidir.py, função erro() | ✅ (sessão anterior; linha exata não anotada) |
| m2_pixels.py (ANOS e MESES_2026 fixos) | ✅ (sessão anterior; linha exata não anotada) |
| Histórico git das margens entre 07/12 e 11/12 | ❌ não conferido (clone raso, gh 403) |
| Versão do `sab` de 2026 no D24 | ❌ não conferido |
