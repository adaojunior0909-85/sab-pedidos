# Protocolo D42: previsão própria do SAB_V2 (gravado em 12/12/2026)

Gravado em 12/12/2026 a partir do rascunho feito a pedido do responsável ("Pode os quatro", 12/12 02h24) e revisado por um revisor separado (Opus) em 12/12, com as correções dele aplicadas. **Autorização:** "Execute de forma automática tudo que acha necessário" (12/12 02h54, Brasília), em resposta à recomendação, aceitou as escolhas em bloco; "Pode seguir a ordem então a vamos agilizar isso" (12/12 07h35) aprovou gravar os 8 itens na ordem sugerida, um por vez, com o repositório livre; "Sim, sem o AIFS" (12/12 08h44) confirmou a leitura da escolha 4a. Este protocolo é o item 8 de 8. **Só texto:** nada roda, nada é baixado; nada muda no SAB_V1, no motor, na coleta diária, na fila ou no Earth Engine. **O D8 não muda** (aprovado e congelado em 30/11, na `main`). Cópia do rascunho: `registro/rascunhos_2026-12-12/regras_v2/4_PROTOCOLO_PREVISAO_PROPRIA.md`.

Referências: `sab-pedidos` ramo `validacoes-2` commit `1097302` (e `origin/main` onde dito; os números de linha são desses commits); motor = `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py`, o arquivo que rodava na leitura (`rodar_motor.py:40`). **Decidido** = o que leva "decisão do responsável (12/12/2026)". PROPOSTA = ainda não decidido. "A conferir" = fato externo ainda não lido na fonte.

## 1. Objetivo

Previsão de 1 a 15 dias com identidade própria do SAB: **conjunto de vários modelos, calibrado**, conferido em **estações independentes**, com **CRPS** e com o **ganho sobre o GFS sozinho**, tudo fixado antes (regra 5). Pedido do responsável (12/12 00h30, relatado em `registro/rascunhos_2026-12-12/auditoria_total/partes/G_FONTES_E_LACUNAS.md:10-11`): "somente a previsão com identidade própria minha e com o maior rigor estatístico e literário possível".

**Ganho esperado:** a literatura costuma relatar de 10% a 30% de melhora no CRPS com conjunto calibrado. **Não foi medido no SAB e não entra em nenhuma regra.** O protocolo mede; não supõe.

## 2. O que está registrado hoje

| Registro | O que diz | Onde |
|---|---|---|
| D8 (congelado em 30/11) | Correção do GFS por variável × faixa de prazo do motor × região, candidatos G0 a G3; R1 = o dia ERA5 do próprio SAB; R2 = ANA e estações como veto; duas dobras por dia-alvo; mínimo de 10 dias-alvo por dobra | `origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:35-44`, `:60`, `:65-68`, `:75-77` |
| Resultado do D8 | 8 emissões, 8 dias-alvo (25/11 a 02/12); "nada é decidido" | `origin/main:pesquisa/resultados_d8/RESULTADOS_D8.md:5`, `:9` |
| D37, emenda 1, item 5 | A previsão de precipitação do V2 é o X7reg sobre a grade GFS; M2r, T2 e U0b aplicados aos dias previstos; medida com ≥ 30 emissões | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:100-105` |
| D37, emenda 4, item 8 | Por prazo: viés, MAE, RMSE, r, ETS; ganho = 1 − EQM ÷ EQM da referência, contra a climatologia do SAB 1991–2020 e a persistência; sem ganho sobre a climatologia = "sem ganho" | `:214-217` |
| D37, emenda 4, itens 3 e 4 | Holm com família = estratos (Brasil, regiões, climas), p bicaudal; ETS em 1, 10, 20 e 50 mm/dia | `:200-205` |
| D37, emenda 7 B | Correção nova: protocolo antes; três conjuntos separados (anos nunca usados no teste); mais simples primeiro; aceite em todos os estratos; duas verdades; física; sem degraus; selo de incerteza | `:291-306` |
| Coleta diária | Na leitura (commit `1097302`): fotografia no artefato `grandes-*` do GitHub por **90 dias**. Desde 12/12/2026 (PR #48 na `main`; 3bd6475 no `validacoes-2`), também para sempre na release `previsao-v2-AAAA-MM` do repositório privado `sab-previsoes` (§10, 4d) | `rotinas/resultados/previsao_v2/COLETA.md:3` |
| Motor | GFS `NOAA/GFS0P25` 00Z; matriz `SICSB_MATRIZ_GFS_V2`; prazo L = arredondar para cima (fim do dia − hora da rodada) ÷ 24 h; faixas L1, L2a5, L6a10, L11a15 (o prazo 16 entra em L11a15); solo e água por balde SCS-CN (`cn = 60 + 35 × saturação`, evapotranspiração real (ETr) cortada em ETo, drenagem 0,04) | motor `:318`, `:376`, `:170`, `:1040-1056`, `:1239`, `:1246`, `:1252` |
| Plano e protocolo geral | "previsão por conjunto (GEFS) — a abrir"; GEFS estendido fora do escopo da previsão longa (não contradiz) | `pesquisa/PLANO_SAB_V2.md:114`; `pesquisa/PROTOCOLO.md:74-77` |
| D39, emenda 2 | Previsão fora do escopo da fase 1 | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:214` |
| Nomes | Pendência 4: temperaturas máxima e mínima do ar na previsão "média ± meia amplitude" | `registro/PADRAO_NOMES_SAB_V2.md:85` |

## 3. Onde o registro se contradiz ou fica em silêncio

**(a) A verdade do D8 é o próprio SAB.** O R1 é o dia ERA5-Land calibrado do SAB. Mede continuidade, não acerto no chão; o `ACERTO.md` da `main` faz o mesmo (`origin/main:rotinas/resultados/previsao/ACERTO.md:3`). Para dizer "melhor que o GFS", a verdade tem de ser estação (decisão 4b, §10).

**(b) Duas contagens diferentes.** O D8 decide com 10 dias-alvo por dobra em cada faixa × região (`D8:76`); o D37 pede ≥ 30 emissões para F1 a F3 (`D37:104`). Na leitura havia 8 emissões. Este protocolo pede ≥ 90 emissões (decisão 4c, §10).

**(c) Faixa de prazo no script do D8.** O texto do D8 já manda usar a faixa do motor (`D8:35-36`, `:60`); a auditoria achou o script `d8_analise.py` deslocado um dia (`registro/rascunhos_2026-12-12/auditoria_total/AUDITORIA_TOTAL_SAB.md:18`, alto 4). Este protocolo não muda o D8; a correção do script segue o texto do D8.

**(d) Solo e água na previsão.** O D37 aplica M2r, T2 e U0b (ajustados no ERA5-Land) ao balde SCS-CN (alto 13, `AUDITORIA_TOTAL_SAB.md:27`), e o corte ETr ≤ ETo contraria a FAO-56 (alto 10, `:24`). Nenhum registro diz como prever solo e água com identidade própria.

**(e) Fotografias que somem** em 90 dias: resolvido em 12/12/2026 só para a fotografia do K1 nos pontos (§10, 4d).

**(f) Estações como verdade.** O D37, emenda 7, tabela A, usa as automáticas como verdade da previsão (`D37:282`); a emenda 5 do D38 diz que estações que o BR-DWGD já usa deixam de contar como teste independente (`D38:324-326`). Para a previsão, as automáticas são independentes dos modelos globais só em parte (alguns dados delas entram na assimilação) e deixam de ser independentes da calibração se ela for ajustada contra o SAB-E feito com elas.

**(g) O D37 já define a previsão do V2.** A emenda 1, item 5 (`D37:100-102`) diz que a precipitação prevista do V2 é o X7reg sobre o GFS. Este protocolo troca isso: precisa de emenda ao D37 ou fica como produto paralelo até o aceite (sem decisão, §9 item 8).

## 4. Modelos de base

**Decisão do responsável (12/12/2026), 4a:** entram GFS, GEFS e ECMWF IFS (IFS determinístico mais o conjunto IFS ENS; AIFS fora). Cada um entra só depois de conferir acesso.

| Modelo | O que se sabe (fonte oficial, lida em 12/12) | A conferir |
|---|---|---|
| GFS (NOAA, 0,25°) | o do motor | data da troca do GFS v16 |
| GEFS v12 | 31 membros (30 + controle), 4 ciclos, 16 dias, ~0,25° (página do EMC). **Reforecast: 2000–2019**, um por dia com 5 membros (11 uma vez por semana), no AWS `noaa-gefs-retrospective` (registro de dados abertos do AWS, lido em 12/12). A revisão anterior dizia 1989–2019; vale o que o AWS publica. Tempo real: NOMADS e AWS `noaa-gefs-pds` | **O GEFS não está no Earth Engine** (conferido em 12/12): pede rotina própria de download |
| ECMWF IFS e conjunto | Dados abertos: CC BY 4.0 com atribuição; IFS 0,25° (0,1° desde 20/10/2026); 00 e 12 UTC até 360 h, 06 e 18 UTC até 144 h; conjunto IFS incluído. O conjunto do ECMWF tem 51 membros (50 + controle) | quantos membros estão nos dados abertos; quanto tempo ficam guardados; reforecast aberto |
| AIFS e AIFS ENS (ECMWF) | Nos dados abertos, 0,25°, até 360 h. **Fora** (4a) | — |
| ECMWF no Earth Engine | `ECMWF/NRT_FORECAST/IFS/OPER`: desde 12/11/2024, 0,25°, 15 dias, a cada 12 h, CC BY 4.0; só previsões determinísticas (cada imagem diz se é IFS ou AIFS; entram só as do IFS), sem membros do conjunto; tem máxima e mínima da temperatura a 2 m em janelas de 3 h e 6 h | o conjunto IFS ENS vem só de fora do Earth Engine |

**Só o GEFS tem reforecast conferido.** Os pesos de um conjunto de vários modelos não podem ser treinados em reforecast; dependem de previsões reais guardadas (§7).

**Troca de versão** = mudança anunciada pelo centro (ex.: novo ciclo do IFS, troca do GFS, a passagem do IFS a 0,1°). A janela de treino daquele modelo recomeça só com a versão nova, e o modelo fica fora do conjunto até ter N dias (PROPOSTA).

## 5. Definições fixas (PROPOSTA)
- **Prazo e faixa:** iguais aos do motor: `prazo_L` e `faixa_prazo` (motor `:1040-1056`). Janela do dia: 00–24 UTC até o responsável escolher outra (`registro/REGRA_ANO_CORRENTE_SAB_V2.md`, §3a).
- **Horizonte de cada modelo:** o último dia com a janela inteira coberta. O IFS vai até 360 h; o dia sem um modelo segue sem ele, e isso é dito.
- **Variáveis da fase 1:** precipitação, temperatura máxima do ar, temperatura mínima do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar; DPV e ETo calculados de cada membro, nunca da média. Temperaturas máxima e mínima do ar vindas da máxima e mínima do próprio modelo (fecha a pendência 4 dos nomes, se ele aceitar).
- **Ida até a estação:** interpolação bilinear a partir da grade de cada modelo.
- **Solo e água:** fora da fase 1. Depois, o modelo do D40 forçado por cada membro. Até lá o balde fica como está, com o aviso "previsão simplificada".
- **Números:** CRPS na unidade da variável (mm/dia, °C, %, m/s, MJ/m²/dia) ao lado do CRPSS em % (regra 6b).

## 6. Candidatos (do mais simples ao mais complexo, D37 emenda 7 B, item 3; PROPOSTA)
| # | Candidato | Para quê |
|---|---|---|
| K0 | GFS bruto | "ganho sobre o GFS sozinho" |
| K1 | GFS com a matriz atual (ou o vencedor do D8, se decidir antes) | o que o SAB já faz |
| K1p | EMOS sobre o GFS sozinho (variância ajustada, sem conjunto) | separa o ganho da calibração do ganho do conjunto |
| K2 | Média do conjunto de vários modelos com correção de viés por faixa × região × mês | conjunto simples |
| K3g | EMOS só com o GEFS | ganho do conjunto de um modelo |
| K3 | EMOS / NGR de vários modelos (Gneiting et al., 2005): normal para temperaturas máxima e mínima do ar e velocidade do vento a 2 m; gama censurada e deslocada para a precipitação (Scheuerer e Hamill, 2015) | conjunto calibrado |
| K4 | BMA (Raftery et al., 2005) | alternativa ao K3 |

**Combinação no K3 e K4 (fixada antes):** um coeficiente por modelo; controle separado dos perturbados; membros do mesmo modelo dividem o coeficiente; coeficientes ≥ 0; ajuste pelo menor CRPS.

**Coerência entre variáveis:** os membros calibrados são reordenados (ECC, Schefzik et al., 2013). Como os conjuntos têm tamanhos diferentes (31 e 51), o molde do reordenamento é escolhido antes (PROPOSTA: os membros do ECMWF, ou o reordenamento de Schaake). A ordem dos membros se mantém ao longo dos prazos, por causa do forçamento do solo.

## 7. Verdade, divisão e testes
- **Verdade (decisão do responsável (12/12/2026), 4b):** estações; o próprio SAB nunca decide. PROPOSTA para as redes: estações fora do ajuste: rede guardada do D39 (`D39:116-120`), postos telemétricos da ANA sorteados para fora e aeroportos (METAR). Duas verdades, como pede a emenda 7 B, item 5: ANA e automáticas. O R1 do D8 só como leitura. Controle de qualidade antes (`D37:218-221`); a diferença entre postos do mesmo pixel como piso do erro (`D37:222-223`).
- **Treino (PROPOSTA):**
  - *Hindcast* (reforecast): só candidatos GFS e GEFS. A variância ajustada com 5 membros é corrigida para 31 membros.
  - *Vários modelos*: janela móvel de N dias com previsões reais guardadas, N fixado antes (o valor de Gneiting et al., 2005, a conferir no artigo). Só decide em tempo real.
- **Três conjuntos separados** (emenda 7 B, item 2). Todas as emissões de um dia-alvo no mesmo conjunto.
- **Métrica principal:** CRPS (no conjunto bruto de tamanhos diferentes, o CRPS justo, Ferro 2014, a conferir). Ganho = CRPSS contra K0 e K1 (o "ganho sobre o GFS"). **Ganho do conjunto** = CRPSS do K3 contra o K1p.
- **Teste da diferença (PROPOSTA):** média das diferenças pareadas de CRPS por dia-alvo, bootstrap em blocos no tempo (7 dias) e no espaço (2°), p bicaudal como no D37. Diebold-Mariano com variância robusta só como conferência.
- **Holm** como no D37: família = estratos (Brasil, regiões, climas e estações do ano), uma família por variável × faixa × referência.
- **"Sem ganho" sobre a climatologia** segue o D37, pelo EQM. O CRPSS contra a climatologia (do SAB 1991–2020, janela de ±15 dias no dia do ano) é leitura a mais.
- **Leituras:** escore de Brier na precipitação acima de 1, 10, 20 e 50 mm/dia (os limiares do D37); diagrama de confiabilidade; PIT (na precipitação, sorteado nos zeros); razão espalhamento/erro; e, na mediana do conjunto, viés, MAE, RMSE, r e ETS, como no D37.
- **Aceite (decisão do responsável (12/12/2026), 4c):** CRPSS do candidato contra o K1 > 0, com IC95% > 0 e p de Holm < 0,05 no Brasil, depois de ≥ 90 emissões. PROPOSTA para o resto: K0 só leitura; sem margem mínima de CRPSS; **veto** = algum estrato com CRPSS < 0 e p de Holm < 0,05; cobertura do intervalo de 80% entre 75% e 85%, com n mínimo por estrato (PROPOSTA); a mesma conclusão nas duas verdades; e os itens 6 a 8 da emenda 7 B (física, sem degraus, selo de incerteza), sem mudança.
- **Tamanho mínimo:** 90 emissões em tempo real (decisão 4c). As 90 emissões só começam a contar quando existir a rotina de download e guarda dos membros do GEFS e do ECMWF (§10, 4d). O teste sintético de poder, com n = 90 e a mesma família de Holm, só informa o poder; não muda o n. A confirmação em tempo real é teste mais fraco que o da emenda 7 B (não há "anos nunca usados"); chamar a previsão de definitiva pede um ano inteiro fora do treino.
- **Teste sintético antes** (regra 5): conjunto inventado com viés, espalhamento e pesos conhecidos e tamanhos diferentes; o EMOS e a combinação têm de recuperar os valores, o ECC tem de manter a coerência, e o CRPS tem de ordenar os candidatos.

## 8. Guarda das previsões
Cada emissão de cada modelo, nos pontos de verdade, fica guardada sem prazo de validade (não nos artefatos de 90 dias). Volume a estimar antes: 31 + 51 membros × 15 dias × 6 variáveis por ponto por dia. Sem os membros não há conjunto; sem guarda permanente não há o ano inteiro. **Situação em 12/12/2026:** a guarda permanente gravada em 12/12 (PR #48 na `main`; 3bd6475 no `validacoes-2`) cobre só a fotografia do K1 nos pontos; a rotina dos membros do GEFS e do ECMWF não existe ainda (§10, 4d). Cada gravação nova pede "pode gravar".

## 9. Pontos de decisão e situação em 12/12/2026

1. **Quais modelos entram** (§4): decidido (4a): GFS, GEFS e ECMWF IFS (determinístico + IFS ENS), sem o AIFS.
2. **Verdade:** decidido (4b): estações; o próprio SAB nunca decide.
3. **Régua de aceite** do §7: decidido no núcleo (4c); margem mínima de CRPSS, veto, cobertura e as duas verdades seguem PROPOSTA.
4. **Tamanho mínimo** em tempo real: decidido (4c), ≥ 90 emissões. Se o hindcast do GEFS decide sozinho: sem decisão.
5. **Onde guardar as previsões** de forma permanente (§8): a fotografia do K1 está guardada desde 12/12 (4d); os membros do GEFS e do ECMWF, ainda não. **Nota de situação (12/12, noite):** a rotina dos membros existe desde 12/12 (PR #49 juntado, `rotina_membros_v2.yml`, 06h23 de Brasília, segredo `PREVISOES_TOKEN`); a primeira rodada era esperada em 13/12 06h23 e só vale como emissão depois de conferida pela definição de emissão válida da §11.
6. **Solo e água na previsão:** sem decisão (esperar o modelo do D40 ou manter o balde com aviso).
7. **Temperaturas máxima e mínima do ar** vindas do próprio modelo: sem decisão.
8. **Relação com o D37, emenda 1, item 5** (§3g): sem decisão (emenda ao D37 ou produto paralelo até o aceite). E o D8: sem decisão (decide como está e vira o K1, ou fica só como leitura).
9. **Valores PROPOSTA dos §5 a §7** (limiares, bloco, PIT, janela de treino, molde do ECC, horizonte, regra de versão, interpolação): sem decisão.

## 10. Decisões do responsável (12/12/2026) e o que foi conferido

"Execute de forma automática tudo que acha necessário" (12/12 02h54), em resposta à recomendação, e "Pode seguir a ordem então a vamos agilizar isso" (12/12 07h35), que aprovou a gravação (item 8 de 8).

- **§9 item 1, modelos (4a). Decisão do responsável (12/12/2026).** Entram GFS, GEFS e ECMWF IFS. "ECMWF IFS" = o IFS determinístico (no Earth Engine) mais o conjunto IFS ENS (fora dele), com o AIFS fora, porque o §6 precisa de conjuntos. Leitura confirmada pelo responsável em 12/12 às 08h44: "Sim, sem o AIFS". Conferido em 12/12:
  - **GEFS:** não está no Earth Engine; vem do NOMADS ou do AWS. O reforecast é de 2000–2019, com 5 membros por dia (tabela do §4).
  - **ECMWF, dados abertos:** CC BY 4.0. O conjunto tem 50 membros perturbados mais o controle (o controle é igual ao IFS determinístico desde o ciclo 50r1).
  - **Guarda do ECMWF:** o portal guarda só de 2 a 4 dias. Há cópias no AWS, no Azure e no BigQuery, mas não foi conferido quanto tempo elas guardam. O histórico completo pede contrato com o ECMWF.
  - **ECMWF no Earth Engine:** só o IFS determinístico (`ECMWF/NRT_FORECAST/IFS/OPER`, desde 12/11/2024).
  - **Consequência:** o GEFS e o conjunto do ECMWF precisam de uma rotina própria de download diário, fora do Earth Engine. Essa rotina fica para depois, com "pode" próprio.
- **§9 item 2, verdade (4b). Decisão do responsável (12/12/2026).** A verdade são as estações. O próprio SAB nunca decide; o R1 do D8 fica só como leitura (§7).
- **§9 item 3, régua de aceite (4c). Decisão do responsável (12/12/2026).** O aceite pede ganho no CRPS sobre o GFS calibrado (K1), com IC95% acima de zero e correção de Holm, depois de pelo menos 90 emissões (§7). Continuam PROPOSTA: K0 só como leitura, sem margem mínima, o veto, a cobertura do intervalo de 80% e a mesma conclusão nas duas verdades.
- **§9 item 5, guarda permanente (4d). Gravada em 12/12/2026** (itens 1 e 2 de 8: PR #48 na `main`, `rotina_previsao_v2.yml`; commit 3bd6475 no `validacoes-2`, `fotografia_v2.py` e `COLETA.md`; a recuperação das fotografias antigas rodou ok):
  - release mensal `previsao-v2-AAAA-MM` no repositório privado `sab-previsoes`, um arquivo por emissão, com gravação atômica;
  - estimativa do rascunho: cerca de 34 MB por emissão e 12 GB por ano (por cima), sem custo em dinheiro;
  - ligada antes de 08/03/2027, quando venceria o primeiro artefato de 90 dias.
  - **Limite:** isso guarda só a fotografia do SAB_V1 (o K1 nos pontos). Os membros do GEFS e do ECMWF que o §8 pede ainda não são guardados: **a rotina de download e guarda do GEFS e do ECMWF não existia em 12/12 de manhã (nota de situação: foi criada na tarde de 12/12 pelo PR #49; ver §9 item 5)**, e o portal do ECMWF guarda só de 2 a 4 dias. **As 90 emissões do 4c só começam a contar quando essa rotina existir** (nota de situação: ela existe desde 12/12; a contagem segue a definição de emissão válida da §11, só a partir de 13/12/2026).
  - Texto da proposta: `registro/rascunhos_2026-12-12/regras_v2/5_GUARDA_PERMANENTE_PREVISOES.md`.
- **§9 itens 4 (hindcast) e 6 a 9:** sem decisão nova.

## 11. Emenda 1 (12/12/2026): referência do aceite 4c no lugar do K1 lido do SAB_V1 e emissão válida

Fixada **antes** de olhar qualquer emissão dos membros e antes de calcular qualquer diferença entre o K1* e a V17G ou as fotografias. Autorização do responsável (12/12/2026): "Pode executar em sequência... (2) gravar a Emenda 1 ao D42 como no último rascunho..." (12/12) e, depois da conferência do decisor-sab (7 ❌ de texto corrigidos), "Pode gravar a Emenda 1 ao D42 (nova §11...) com as 7 correções do decisor e os 2 acréscimos (matrizes guardadas até o 4c; troca do GFS v17 que mude o acervo só por emenda)" (12/12); limite do teste de equivalência 1e-3 na unidade de cada uma das 6 variáveis e tolerância de falta nenhuma. Nenhuma outra regra muda.

1. **Motivo.** O aceite 4c (§9 item 3) mede o ganho contra o K1, e a fotografia do K1 lê o asset `SAB_V1` (`rotinas/previsao/fotografia_v2.py`), que para em 31/12/2026 (trava de 12/12 07h27). Só as emissões de 13/12 a 31/12 (19) têm K1 por essa via, com o horizonte cortado pela trava a partir da emissão de 17 ou 18/12 (`fim_horizonte`, `sab-motor` 629aeaa, linhas 1077 a 1082); o 4c pede 90. Esta emenda também fecha, só para o 4c, o ponto aberto do §9 item 8 (papel do D8).
2. **K1\* (nova referência do 4c, no lugar da fotografia do K1 lida do SAB_V1).** A rota GFS completa do motor V1.7d (`sab-motor` 629aeaa, `05b_motor_sab_v1_7d_GRAVACAO.py`, linhas 1200 a 1217), **sem os fatores da V1.9**: matriz `SICSB_MATRIZ_GFS_V2` V2.1; teto de precipitação da `SICSB_EQM_1986_2025`; escala de variância com os tetos K11 nas temperaturas máxima e mínima do ar; amplitude térmica mínima de 1 °C; fator do vento limitado entre 0,5 e 2,0; umidade relativa do ar pela escala de variância; radiação solar limitada à de céu claro (altitude do SRTM); reamostragem bilinear antes de compor. Aplicada ao GFS bruto (`NOAA/GFS0P25`) para todas as emissões, inclusive de 2027 em diante. Lido no pixel de 0,1°; nas bacias, a média, como na fotografia. **Escolha declarada:** a partir de 13/12 o SAB_V1 entrega a previsão de 2026 já com a V1.9; por isso o K1* **não** é "o que o SAB já faz" em dezembro; a escolha se justifica porque os fatores da V1.9 só existem para 2026 (`v18_diario.py`).
3. **Pareamento de rodada.** No aceite 4c, o K1* da emissão E usa a rodada 00Z **de E**, a mesma dos membros, no prazo do motor (`prazo_L`). A rodada de E−1 não vale (deixaria a referência 24 h mais velha). Só no teste de equivalência (item 6) vale a rodada que estava gravada em cada dia.
4. **Sem gravação.** O K1* nunca é gravado no SAB_V1 nem em ativo novo do Earth Engine (regra 3); só é recalculado e lido, e não é guardado na release. **Ressalva ao §8:** o K1* é derivado, e o que o §8 manda guardar são as emissões dos modelos. Isso só vale enquanto o Earth Engine mantiver o GFS bruto: a conferência de 12/12 achou o início do acervo em 01/07/2015 (usado de 2015 a 2025 em `K9A_validacao_ampliada.py`), mas **não achou política de retenção publicada** e o Earth Engine não foi lido nessa conferência. Se uma conferência futura mostrar prazo de retenção, a guarda do GFS bruto nos pontos passa a ser exigida por emenda. A máscara que o motor lê do SAB_V1 (dia 31/12/2025) tem de ser guardada antes da exclusão do SAB_V1 (exige "pode gravar" próprio). Pelo mesmo motivo, a `SICSB_MATRIZ_GFS_V2` (V2.1) e a `SICSB_EQM_1986_2025` não são apagadas nem trocadas antes de o 4c ser calculado; sem elas não há como recalcular o K1*.
5. **Vencedor do D8.** Entra só como leitura; a cláusula "ou o vencedor do D8" do K1 (§5) deixa de valer para o 4c.
6. **Teste de equivalência K1\* × K1 entregue.** Compara o K1* com (a) a cópia V1.7 da rodada do dia (`SAB_BACKUP_2026_V17G`), guardada sem arredondar em `grandes/previsao_v2/AAAA-MM-DD_v17g.csv.gz`, de 13/12 a 31/12/2026, com a rodada de cada dia (`rodada_gfs_ms`); e (b) as fotografias de 08/12 a 12/12/2026 (dias GFS ainda na V1.7), que não guardam a rodada e estão arredondadas a 4 casas. A rodada de cada dia é deduzida pela regra do motor (`rodada_para_dia`, `sab-motor` 629aeaa, linhas 1084 a 1092): nos dias a partir do dia da referência, a 00Z completa mais recente na hora do motor (em geral a de E−1); nos dias anteriores, a 00Z do próprio dia (ou a completa anterior). Dia cuja rodada não puder ser deduzida sem dúvida fica fora de (b), e isso é dito.
   - **Variáveis (as 6 da fase 1):** precipitação, temperatura máxima do ar, temperatura mínima do ar, umidade relativa do ar, velocidade do vento a 2 m e radiação solar. Solo e água ficam fora (dependem do estado do balde); a linha de persistência fica fora.
   - **Critério:** a maior diferença absoluta por variável, na unidade da variável, em todos os pontos e prazos, tem de ser **menor ou igual a 1×10⁻³**, o mesmo valor para as 6 variáveis. Precedente: `TOL = 1e-3` de `rotinas/gravacao/v18_diario.py`; está acima do erro do arredondamento de 4 casas (5×10⁻⁵). O limite vale se o K1* reusar o código do motor com a mesma rodada; Se o K1* for escrito fora do Earth Engine, o limite só pode mudar por nova emenda datada antes de qualquer diferença ser calculada; depois disso, não muda.
   - **Plano B:** o teste roda depois de 31/12/2026, com todos os dias. Se falhar, corrige-se o código e repete-se, sem mudar o critério nem o limite. O 4c só é calculado depois de o teste passar. Se o teste não passar até a 90ª emissão válida, o 4c não é calculado e o caso volta ao responsável, para outra emenda (K1p ou outra referência); nada é relaxado automaticamente.
7. **Troca do GFS v16 para v17.** O aceite usa todas as emissões juntas; o K1* segue com a V2.1. O resultado é mostrado também separado em antes e depois da troca, só como leitura extra. Se a troca mudar o acervo do Earth Engine (coleção, bandas ou as 208 saídas da rodada completa), o K1* e a regra de rodada completa só mudam por emenda datada antes de calcular o 4c; até lá, as emissões depois da troca ficam pendentes (nem válidas nem inválidas). **Data da troca:** não confirmada em 12/12/2026 ; é conferida no aviso oficial do NWS antes da separação.
8. **Emissão válida.** Conta para as 90 a emissão em que, para o GEFS **e** para o ECMWF IFS ENS, estão todos os membros e todas as janelas de 6 h (GEFS: 31 membros e 64 janelas; ECMWF: 51 membros e 60 janelas), não falta nenhuma variável, o campo `faltando` é 0, nenhum valor dos arrays do `.npz` é −32768 (`FALTA`; o código guarda assim, sem somar em `faltando`, um valor não finito: `membros_v2.py`, linhas 163-164 e 301) e a rodada 00Z de E está completa no Earth Engine para o K1* (as 208 saídas da regra do motor, `sab-motor` 629aeaa, linhas 56 a 58 e 232 a 233). **Tolerância de falta: nenhuma.** Quando a emissão foi baixada não importa, só se está completa. Dia sem linha em `MEMBROS_<modelo>.md` é lacuna, calculada ao contar (o código não a registra). Contam só as emissões de 13/12/2026 em diante; a de 12/12, se for guardada (a rotina baixa hoje e ontem, `membros_v2.py`, linha 505), não conta. A regra foi fixada antes de alguém ler qualquer linha de `MEMBROS_*.md`.
9. **Inalterado.** Os limiares do 4c (CRPSS maior que 0, IC95% maior que 0, p de Holm menor que 0,05 no Brasil, com 90 emissões válidas); a contagem das 90 só começa com a rotina dos membros; 4a, 4b e 4d, salvo o item 4 acima. **K0 só leitura** segue PROPOSTA.
10. **Ordem, cada passo com "pode" próprio:** código do K1* (teste sintético e revisão do decisor); guarda da máscara antes da exclusão do SAB_V1; teste de equivalência depois de 31/12/2026.
