# SAB: auditoria independente dos documentos de 02/12/2026

Feita em 02/12/2026, entre 19h25 e 20h15 (Brasília). Só leitura: nada foi gravado no repositório, nada foi disparado ou cancelado. Fonte primária: `adaojunior0909-85/sab-pedidos`, branch `validacoes-2`, commit `91a2bab` (02/12 17h58), e `main` em `ccacd6b`; estado da fila pela API do GitHub Actions às ~19h40; referências pelo Crossref e pelas páginas das editoras.

Legenda: ✅ confere · ❌ diverge (com o valor correto) · ⚠️ confere com ressalva · ❓ sem fonte.

## 0. O que não foi possível auditar

- **"SAB: todos os resultados (02/12/2026)"** (artifact NDKUTGtZ66BKzsyvZtTG5E): é um documento do Claude que esta conversa não consegue abrir (acesso negado). Nenhum número dele foi conferido. Para auditar, o dono precisa compartilhá-lo com o projeto, ou alguém colar o texto.
- **Sessões da outra conta** (cshk_…): não foram abertas; o Chrome não está ligado a esta conversa. As afirmações sobre o que foi dito nelas foram conferidas só pelo registro do GitHub (`CONTINUAR_AQUI.md`, `AUDITORIA_PROJETO.md`, `ANDAMENTO.md`).
- **Tarefas do Earth Engine** (quantos dias da E2 já exportaram): não há acesso. O LOG da E2 atual ainda não está no repositório (ver seção 4).

## 1. Erros encontrados (com correção)

| # | Documento | Afirmação | Fonte primária | Correção |
|---|---|---|---|---|
| E1 | Regra científica, linha 2 do quadro de efeitos | "o D36 parece avaliar nas mesmas estações da calibração" | `pesquisa/d36_fator_clima.py:3,56-63`: cada bloco de 5° é corrigido só com as estações dos outros blocos | O D36 é fora da amostra (validação cruzada por blocos), como o D30. A diferença real é outra: o "FR" do D36 é um fator **reestimado das estações do INMET**, com fator também no Norte e no Sudeste; **não é o fator da V1.8** (calibrado na ANA, D5, com fator 1 no N e no SE). Logo o D36 não avalia a V1.8 simulada. |
| E2 | Decisões, seção 2 | "Recomendação: FR, como na V1.8 já simulada. No D36 ela zera o viés (6,6 → 0,6)" | mesmo arquivo | Mesmo ponto do E1: o 0,6% é do FR reestimado no D36, não da V1.8. O que mede a V1.8 é o D29/D25 (−4,6 pontos, 106 estações) e o D32 (Sul). |
| E3 | Regra científica, linha 5 | "Amazônia e Atlântico NE ocidental (KGE 0,15 para −1,22)" | `pesquisa/resultados_cascata/HISTORICO.md:15,25` | 0,15 → −1,22 é **só o Atlântico NE ocidental**, e sob **E3 + R2** (não M2). A Amazônia **melhora** com E3 + R2 (0,35 → 0,67; 20 melhoram, 2 pioram). |
| E4 | Decisões, seção 11 | "M2 … piora a Amazônia e o Nordeste ocidental (+6,1 pontos)" | `resultados_d12/treino/quebras.csv` (V2) e `resultados_d12/D33_PARNAIBA.md:54` | Mistura de fontes: no V2 o M2 piora a Amazônia e o **Nordeste oriental** (eastern_ne_atlantic); o +6,1 do **ocidental** é do teste de 2026 (D33). O `ANDAMENTO.md:33` também diz "Nordeste atlântico". |
| E5 | Decisões, seção 11, e Regra científica, linha 6 | T2: "falta a tabela por região para conferir os 3 pontos" | `resultados_cascata/HISTORICO.md:64-80` (e a própria seção 6 das Decisões) | A tabela existe. Nenhuma região do IBGE piora; a única bacia que piora é o Nordeste oriental, 10,6% → 11,3% (+0,7 ponto, 6 bacias), abaixo de 3 pontos. |
| E6 | Decisões, seção 11 | "A única regra numérica desse tipo já usada no projeto é a do D32" | `d30_fator_continuo.py:9-10`; `resultados_d27/CASCATA.md:13`; `resultados_d12/V4.md:26-28` | Falso. Já houve vetos por piora regional fixados antes: D30 (nenhuma região piora mais de **2 pontos**), D27 (tolerância **+3 pontos por região**), D12 emenda 7 (veto do Parnaíba, **10 pontos**). |
| E7 | Decisões, seção 6, e Regra científica, linha 6 | D22: "O ganho na ET é de +0,3 ponto (IC −0,1 a +0,7)" | `resultados_d29/INCERTEZA.md:13`; `resultados_d22/ETAPA_B.md:7-8` | É **piora**, não ganho: a diferença é \|viés\| da ET B1 − B0 = +0,3 ponto (4,4% → 4,7% no V1), dentro do acaso. |
| E8 | Decisões, seção 5 | D29 Parnaíba "IC −9,2 a +34,9" | `resultados_d29/INCERTEZA.md:8` | O D29 dá **−9,2 a +33,9**. O +34,9 é do bootstrap do D33 (`D33_PARNAIBA.md:26`). |
| E9 | Decisões, seção 3 | D10 EA radiação Norte, convencionais: "+4,7% (−0,2 a +6,8)" | `resultados_d10/ETAPA2.md:37` | **+5,2% (−0,6 a +6,8)** na análise refeita de 02/12 (15h55). O valor citado é da versão anterior. |
| E10 | Decisões, seção 4 | "A correção do D10 … baixou um degrau injetado de 1 °C para no máximo 0,06 °C" | nenhuma; `resultados_d10/ETAPA2.md:155-163` | ❓ Sem fonte. O que a validação cruzada real mostra: 4 de 5 correções aprovadas; **Sul 1986-02 reprovada** (degrau +0,1% → +1,9%; r 0,487 → 0,465). |
| E11 | O que falta, linha 4 | "O D10 etapa 2 achou 5 degraus de dados, todos no vento a 2 m da referência (Nordeste +20,5%)" | `resultados_d10/ETAPA2.md:44,120-135` | São duas coisas diferentes: os 5 degraus DADOS são quebras **no histórico do SAB** (N 1994-05, CO 2000-10, Sul 1969-10, 1986-02, 2006-01); o +20,5% do Nordeste é o teste **de 2026** (EA). Nenhum dos 5 degraus é no Nordeste. |
| E12 | Decisões, seção 7 | D17: "p99 sai 36% abaixo dos 16.652 pluviômetros, e o máximo 62% abaixo" | `resultados_d17/RESULTADOS.md:3,56` | Usados **7.929** postos (16.652 é o inventário baixado). p99 = **−35%** (−36% é o p95). **Rx1day = −25%**; o −62% é "dias ≥ 50 mm", não o máximo. |
| E13 | Decisões, seção 7 | "o X2 mudava o total do mês em 2 a 7%" | `resultados_d17/RESULTADOS.md` (parte M) | 1,6% a 6,8% (CO +1,6%, abaixo do limite de ±2%). Arredondamento enganoso, mesma conclusão. |
| E14 | Decisões, seção 7 | Tabela atribuída ao "D21" com automáticas do INMET | `resultados_d24/V4.md:28-35` | Os números (todos conferem) são do **D24 item B**, não do D21 (o D21 usa os postos da ANA em validação cruzada). |
| E15 | Decisões, seção 4 | "Régua antiga: … o D27 parava a cascata no passo 3" | `resultados_d27/CASCATA.md:24` | O D27 para no **passo 1** (Sul). No passo 3 o vento também fica fora da tolerância (r 0,52 → 0,49, queda de 0,03 contra o limite de 0,01). |
| E16 | Decisões, seção 9 | Emenda D35 "por volta de 12h30" de 01/12 | commit `d318a56`, 01/12 14:19 UTC | O protocolo foi gravado às **11h19** de Brasília. Já eram conhecidos D25, D29, D30 (06h33), D31 (08h56), D33 (09h50) e D32 (10h24). O D36 é posterior (11h39). |
| E17 | O que falta, seção 3A item 5 e "Em andamento" | "D13 etapa B" em andamento / resultado pendente | `PAINEL_FILA.md` (d13_etapaB ok 30/11 20h26); `resultados_d13/V4.md` | A etapa B rodou em 30/11 (nenhum método cumpre tudo) e o **V4 (01/12) decidiu: "Entra o U0T no SAB_V2"**. O que falta é a emenda 1 (conferir contra o GLDAS por década e o degrau de 2015). |
| E18 | O que falta, seção 1 | "PRs juntados: #12–#17, #19–#21" | API do GitHub | Também foram juntados **#18, #22, #23 e #24** (todos no main). |
| E19 | O que falta, linha 2 da auditoria | "No Sudeste e no Sul as duas redes discordaram" | `RESULTADOS_D5.md`, `RESULTADOS_D6.md:168-175` | Discordam também no **Nordeste e no Centro-Oeste** (ANA: V1.8 aprovada; INMET: "sem ganho, manter V1.7"). Só o Norte concorda. |
| E20 | O que falta, linha 10 | "SAB (r 0,81–0,83)"; "CHIRPS e PERSIANN à frente" | `resultados_d23/BASES.md` (2026 mensal) | r do SAB 0,80–0,83; em 2026 mensal **as 5 bases** (CHIRPS, ERA5, GLDAS 2.1, PERSIANN, POWER) ficam à frente do SAB V1.7. |

## 2. Tabela de conferência dos números

### 2.1 Decisões pendentes (UybWtCmeM7EfveSG8HrF3q)

| Seção | Número | Fonte (arquivo:linha) | Situação |
|---|---|---|---|
| 1 | Ensaio: E1 3,95 → 4,04 mm/dia; E2 rs 21,0 → 20,5 | `rotinas/conferencia/logs/cascata_ensaio.txt:75,77` | ✅ (ressalva: em 23/11 a E5 não mudou, 0,217 → 0,217) |
| 1 | "refaço da E2 em diante, cerca de 10 h" | — | ❓ estimativa |
| 2 | Quadro D36 precipitação (7 linhas × 5 métodos, 514 estações) | `resultados_d36/FATOR_CLIMA.md:9-16` | ✅ todos |
| 2 | D29: −4,6 pontos, IC −5,7 a −3,5 | `resultados_d29/INCERTEZA.md:14` | ✅ (106 estações; mede a V1.8, não o FR do D36) |
| 2 | D30: 21,9 / 25,2 / 28,8; NE 21,8 → 31,2; N 20,6 → 38,9 | `resultados_d30/CONTINUO.md:9-12` | ✅ |
| 2 | D36 só convencionais 21,4 → 21,0 | `FATOR_CLIMA.md:31` | ✅ |
| 2 | D27 Sul 0,8% → 8,8% (4 estações) | `resultados_d27/CASCATA.md:18`; `resultados_d31/SUL.md:5` | ✅ |
| 2 | Explicação "a diferença D30 × D36 é a amostra" | — | ⚠️ plausível (D36 treina também nas automáticas), não demonstrada |
| 3 | D36 radiação: Brasil 3,2/4,4/4,0; Norte 2,5/6,8/4,2; soma Norte 5,0/1,0/0,4 | `FATOR_CLIMA.md:39,42` | ✅ |
| 3 | D30 radiação: 3,0/4,8/3,8; Norte 2,1/6,1/5,9 | `CONTINUO.md:20,23` | ✅ |
| 3 | D29 radiação −0,9 (IC −1,9 a +1,2) | `INCERTEZA.md:16` | ✅ |
| 3 | D10 EA Norte automáticas +6,1% (+3,6 a +9,6) | `ETAPA2.md:37` | ✅ |
| 3 | D10 EA Norte convencionais +4,7% (−0,2 a +6,8) | `ETAPA2.md:37` | ❌ +5,2% (−0,6 a +6,8) |
| 3 | "o D6 aprovou pela média (12 a 22 estações por metade)" | `RESULTADOS_D6_VC.md:7` | ⚠️ na radiação foram 18/18 |
| 4 | D10 EA vento NE +20,5% (16,2–29,2) / +19,3% (9,0–39,1) | `ETAPA2.md:44` | ✅ |
| 4 | D27 vento 21,0% (r 0,52) → 11,2% (r 0,49) | `CASCATA.md:17,20` | ✅ |
| 4 | D29 vento −9,6 (IC −12,8 a −6,2), 92 estações | `INCERTEZA.md:18` | ✅ |
| 4 | D30 vento Brasil 45,5 → 38,2; NE 35,4 → 34,1; SE 35,9 → 48,1 | `CONTINUO.md:31-35` | ✅ |
| 4 | E0 convencionais 1,13 × 1,37 m/s (+21,0%) | `resultados_cascata/E0.md:88` | ❌ estação 1,14 m/s (61 estações); SAB 1,37 e +21,0% conferem |
| 4 | Degraus D10 (N −15%, CO +15,5%, Sul +17,8/−14,1/+10,6%) | `ETAPA2.md:120,126,133,135,136` | ✅ |
| 4 | "um fator constante não muda a correlação" | — | ⚠️ vale por estação; com o fator só no NE, o r agregado pode mudar |
| 5 | Quadro D12 V4 (8 linhas) | `resultados_d12/V4.md:7-18` | ✅ todos |
| 5 | "M2 melhora em 16 das 17 regiões" | `V4.md` | ✅ (pelo \|viés\|; o Uruguai empata no KGE) |
| 5 | D33: −0,8 a +21,8; ~66 bacias; 2026 Parnaíba 50,7 → 44,5; Brasil 35,9 → 25,9 (240) | `D33_PARNAIBA.md:8,35,43,48` | ✅ |
| 5 | D29 Parnaíba IC −9,2 a +34,9 | `INCERTEZA.md:8` | ❌ +33,9 |
| 5 | E3+R2 histórico: 0,32 → 0,43; 38,8 → 23,2; 364/129; NE −0,09 → −0,17; 4,55 → 7,78% | `HISTORICO.md:9,11,58` | ✅ |
| 6 | Quadro D14 V4 por região (7 linhas, 321/93) | `HISTORICO.md:64-72` | ✅ todos |
| 6 | Primeira rodada: quedas 4,0 / 2,8 / 3,5 / 6,1 | `resultados_d14/RESULTADOS.md:7-9` | ✅ |
| 6 | D22: KGE Paraná 0,45 → 0,31/0,26; Atl. SE 0,40 → 0,24/0,17 | `ETAPA_B.md:24-25` | ✅ |
| 6 | D22: "ganho na ET +0,3 (−0,1 a +0,7)" | `INCERTEZA.md:13` | ❌ é piora (B1 − B0) |
| 6 | Resíduo 40 mm (+3%), Norte 212 (+11%), Sul 12 (+1%) | `ETAPA_A.md:3,9,11` | ✅ |
| 7 | D17 p99 −36%, máximo −62%, 16.652 postos | `resultados_d17/RESULTADOS.md` | ❌ ver E12 |
| 7 | X2c 38,1% → 34,6% (queda de 9%) | `resultados_d24/V4.md:9` | ✅ |
| 7 | Tabela "D21" (6 regiões × 4 medidas) | `resultados_d24/V4.md:30-35` | ✅ valores; ❌ atribuição (é D24-B) |
| 8 | D26: 18 variável-mês; 0,057 → 0,003; precipitação 2,1% (maio, setembro) | `resultados_d26/BORDAS.md:8,19,31,64` | ✅ |
| 8 | D29 suave × salto +0,04 (−0,19 a +0,31) | `INCERTEZA.md:15` | ✅ |
| 8 | Litoral antigo 150 estações, 3,2·15,1 → 0,6·13,9; 8.060 pixels | `FATOR_CLIMA.md:25`; `AUDITORIA_PROJETO.md:18` | ✅ |
| 9 | Critérios de fora do padrão e "decisão final do responsável" | `PROTOCOLO_D35_EVIDENCIAS.md:18-21,34` | ✅ |
| 9 | "12h30" | commit d318a56 | ❌ 11h19 |
| 10 | Tabela-resumo, coluna "Régua antiga": "Reprovaria E0 por −11,6% vs convencionais" | `E0.md:9` | ✅ |

### 2.2 O que falta (9Y5Fsi5KBXzuHBQHqKMfUo)

| Item | Número | Fonte | Situação |
|---|---|---|---|
| D1 | 1.279 postos; outras bases 7 a 11% abaixo | `RESULTADOS_D1.md` (Brasil −7,1 a −10,6%) | ✅ |
| D5 | 1.964; V1.7 −5,1 / −15,8 / −11,6; V1.8 N +5,3, SE +9,1 | `RESULTADOS_D5.md` | ✅ |
| D6 | radiação N +6,4%; vento NE +23% | `RESULTADOS_D6.md` | ✅ (+23,2%) |
| D32 | 45 estações; −5,5% → +4,2% | `SUL_ANA.md:7` | ✅ (ressalva: PR e RS sul pioram na mediana, 17,1 → 27,7 e 29,2 → 41,2) |
| K26 | rodadas 1 a 11 até 02/12 | commits do `main` (r7 25/11; r1–4 29/11; r5, 6, 8–11 02/12) | ✅ |
| K16 v8.1 | aprovada 30/11 | `CONTINUAR_AQUI.md:319` | ✅ (pelo registro) |
| CEMADEN | protocolo 01217.009278/2026-17, prazo 21/12 | `CONTINUAR_AQUI.md:625` | ✅ (pelo registro) |
| Dados | 13.437 pluviômetros | `CONTINUAR_AQUI.md:663` | ✅ (pelo registro) |
| Decisão 3 | D36 radiação 2,5% → 6,8%; 3,2 contra 4,4 | `FATOR_CLIMA.md` | ✅ |
| Decisão 4 | vento 60 de 60 × 8 de 60 (D16) | `CONTINUAR_AQUI.md:434-435` | ✅ |
| Decisão 8 | D36 19,6 → 17,8; D30 21,9/25,2/28,8 | arquivos acima | ✅ |
| Decisão 9 | 0,32 → 0,43; NE −0,09 → −0,17; 4,6 → 7,8% | `HISTORICO.md` | ✅ |
| Decisão 10 | CHIRPS r 0,93; SAB 0,81–0,83 | `BASES.md` | ⚠️ SAB 0,80–0,83 |
| Decisão 11 | Tmax +2,3 → +1,5 °C | `registro/ESTATISTICAS.md:91` | ⚠️ +1,5 °C confere; o +2,3 °C não foi localizado |
| Decisão 14 | RONI r 0,99; ASO 2,3 × 2,0 | `CONTINUAR_AQUI.md:331` | ✅ ASO; r 0,99 não localizado |
| Decisão 15 | commit 7576813 com link errado | `CONTINUAR_AQUI.md:522` | ✅ |
| 3A item 1 | "cerca de 18 h" | — | ❓ estimativa |
| PRs | lista | API | ❌ faltam #18, #22–#24 |

### 2.3 Regra científica (VyNiTKepoXuy1RS8vp8J6G), números do projeto

| Linha | Número | Situação |
|---|---|---|
| Sul 0,8% → 8,8% por 4 estações | ✅ D31 (é a V1.8, não o FR do D36; no D36 o Sul tem soma 3,5 → 0,1 e mediana 8,0 → 9,2) |
| Linha 2: D30 25,2 contra 21,9 | ✅ |
| Linha 2: "o D36 parece avaliar nas mesmas estações" | ❌ E1 |
| Linha 3: 3,2 contra 4,4; Norte 2,5 → 6,8 | ✅ |
| Linha 4: "falta mostrar o IC do Nordeste fora da amostra" | ⚠️ existe o D6-VC (metade que confere: +4,0%, IC −8,9 a +10,6) |
| Linha 5: KGE 0,44 → 0,74 | ✅ (D12 V1, 1961–2018, `resultados_d12/RESULTADOS.md:7,9`) |
| Linha 5: 364 contra 129 | ✅ |
| Linha 5: Amazônia e NE ocidental 0,15 → −1,22 | ❌ E3 |
| Linha 6: D29 T2 −5,7 (−7,0 a −4,6) | ✅ |
| Linha 6: B1/B2 "ganho na ET" | ❌ E7 |
| δ = 3 pontos "herdada do D32" | ✅ (mas ver E6: o projeto já usou 2, 3 e 10 pontos) |

## 3. Decisões: protocolo, aplicação e contradições

Aplicação correta das regras fixadas antes (conferida no arquivo de resultado de cada teste): D5 (fator 1 em N e SE) ✅; D6-VC (radiação N e vento NE aprovados) ✅; D12 emenda 7 (fica o M0 pelo Parnaíba) ✅; D14 emenda 2 (T2 no SAB_V2) ✅; D13 emenda 5 (U0T no SAB_V2) ✅; D17 (X1) ✅; D21 e D24-B (F0) ✅; D22 (B0) ✅; D27 (para no passo 1) ✅; D30 (precipitação e vento ficam FR; radiação troca para o contínuo) ✅; D32 (V1.8 confirmada no Sul) ✅; D35 (sem régua; decisão do responsável) ✅.

Contradições a resolver:

1. **Registro × resultado:** `ANDAMENTO.md:34` ainda diz "fica o T0", e o D14 V4 adotou o T2. `ANDAMENTO.md:33` diz que o M2 piora "o Nordeste atlântico" sem dizer qual.
2. **Entre os documentos (mesma conta):** D12 — "O que falta" recomenda "M2 só se a E4 não piorar o semiárido; senão M0 + R2"; "Decisões" recomenda "M2 no SAB_V2, testar contra E3 + R2 em 2026". D36 — "O que falta" manda refazer com o litoral novo (A2); "Decisões" manda não refazer agora (seção 8); "Regra científica" manda refazer a avaliação com validação cruzada e bootstrap (linha 11). Vento — "O que falta" (C) põe o vento só depois do A3; "Decisões" recomenda ×0,825 já em 2026.
3. **Dentro de "Decisões":** a seção 2 recomenda o FR; a seção 11 diz que o FR viola a regra proposta no Sul. O documento reconhece, mas a recomendação da seção 10 não foi ajustada.
4. **Independência das estações:** o próprio D35 (item 3) diz "INMET entrou na V1.8", e o D27 avisa que as estações dele entraram na calibração (D6). Portanto o D29 e o D27 na radiação e no vento são, ao menos em parte, dentro da amostra. Na precipitação a V1.8 foi calibrada na ANA (D5), então o INMET é independente.
5. **Painel × estado:** `PAINEL_FILA.md` (17h31) mostra a E1 testes "falhou" e a E2 pendente com a última linha da E2 antiga ("Tempo desta vez acabou"); o arquivo de estado da cadeia mostra E1 testes ok (17h58) e E2 rodando. O painel estava defasado.
6. **Entre contas:** não conferido nas conversas (sem Chrome). Pelo registro, a correção "E1 350/350 vinha do LOG de 01/12" (`AUDITORIA_PROJETO.md:23`) já foi superada: o LOG atual (`cascata_e1_asset.txt`, 02/12 17h31, tentativa 2, commit 1613e9e) mostra **350 de 350 dias** da E1 nova.

## 4. Estado real da fila (às ~19h40 de 02/12)

| Tarefa | Estado no repositório | Evidência | Relatado |
|---|---|---|---|
| E0 asset | ok 01/12 14h17 (350 dias) | estado da cadeia longa | ✅ |
| E0 testes | ok 02/12 16h36 na cadeia própria; a cadeia longa ainda guarda "falhou 13h04" (cópia velha) | `PAINEL_FILA.md`, estado | ✅ |
| E1 asset | ok 02/12 17h31, 350/350 | `logs/cascata_e1_asset.txt` | ✅ |
| E1 testes | ok 17h31–17h58 (27 min) | estado da cadeia | ✅ |
| E2 asset | rodando desde 17h58 (tentativa 1) | commit 91a2bab; run 46963911137 em andamento desde 17h29 | ✅. Ressalva: o LOG `cascata_e2_asset.txt` no repositório é o **antigo** (01/12 17h58, 22h40 e 02/12 03h47; 0 de 350); o da E2 nova só aparece quando a rodada terminar. Progresso real desconhecido. |
| E2 testes a E5 | pendentes | estado | ✅ |
| resolução | rodando desde 17h32 (tentativa 2); última linha "modis_terra_lst 2009-10: Computation timed out" | painel; run 46964338110 em andamento | ⚠️ o "O que falta" não diz que ela voltou a dar timeout |
| D10 etapa 2 | ok 02/12 15h05 | painel | ✅ |
| K26 9–11 (main) | ok 02/12 (último 17h09) | commits do main | ✅ (resolve o item 15 da auditoria de código) |
| Estados velhos | `k26_rodada2` "rodando desde 29/11", `historico` "rodando desde 25/11", `d15_analise` "falhou" | `fila_estado*.json` | ⚠️ cópias antigas; não são tarefas vivas |

Itens da auditoria de código de 13h50 que o registro dá como corrigidos (`AUDITORIA_PROJETO.md:15-22`): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 (parcial), 11, 12, 13, 14, 15, 16, 18, 19, 20. Não conferi o código dessas correções linha a linha; só o registro. Um ponto observado: no ensaio, a escolha da defasagem saiu com correlações `nan` e ficou em D−1 (`cascata_ensaio.txt`, fim), o que merece conferência na E1/E2 reais.

## 5. As 31 referências

Conferidas no Crossref uma a uma: **as 31 existem, e autores, ano, periódico, volume, páginas e DOI conferem.** Diferenças menores: Gudmundsson et al. 2012 tem o título começando por "Technical Note:"; Maraun e Widmann saiu online em 2017 (impresso 2018); Valavi et al. e Walker e Nowacki saíram online em 2018 e 2010 (impressos em 2019 e 2011); Xavier et al. 2016 saiu online em 2015.

Conteúdo conferido no texto do artigo:

| Referência | Afirmação do documento | Situação |
|---|---|---|
| Ringard et al. 2017 | QM único piorou o viés global e melhorou 7 de 23; com 23 classes, 18 de 23 | ✅ (rBIAS médio −3% → −25% com o QM único) |
| Habib et al. 2014 | fator fixo às vezes piorou a vazão; variável no espaço e no tempo foi melhor | ✅ |
| Vernimmen et al. 2012 | equação única reduziu o RMSE em 9% a 14%, seis regiões | ✅ (9% na estação seca, 14% no total anual) |
| Knoben et al. 2019 | KGE = −0,41 equivale à média | ✅ (1 − √2) |
| Demais 27 | uso geral (validação cruzada espacial, FDR, não inferioridade, encolhimento etc.) | ⚠️ compatível com o tema de cada obra; não conferi trechos |

A nota do documento ("23 de 31 citados de memória; acesso ao Crossref bloqueado") está superada: agora as 31 estão conferidas.

## 6. O que fica sem confirmação

- Todo o documento "SAB: todos os resultados".
- O que foi dito nas conversas da outra conta (só conferido via registro do GitHub).
- Progresso da E2 no Earth Engine e o LOG da E2 atual.
- Estimativas de tempo (10 h, 18 h).
- Tmax +2,3 °C (o +1,5 °C confere), RONI r 0,99, "1 °C → 0,06 °C" (este último sem fonte).
- Se as correções da auditoria de código estão de fato no código (conferido só o registro).
