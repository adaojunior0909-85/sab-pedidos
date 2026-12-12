# Rascunho 4: protocolo da previsão própria do SAB_V2

Rascunho de 12/12/2026, feito a pedido do responsável ("Pode os quatro", 12/12 05h24). **Não está gravado no repositório.** Gravar pede o "pode gravar" dele. Nada roda, nada é baixado; nada muda no SAB_V1, no motor, na coleta diária, na fila ou no Earth Engine. **O D8 não muda** (aprovado e congelado em 30/11, na `main`). Revisado por um revisor separado (Opus) em 12/12; as correções dele estão aplicadas.

Referências: `sab-pedidos` ramo `validacoes-2` commit `1097302` (e `origin/main` onde dito); motor = `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py`, o arquivo que roda (`rodar_motor.py:40`). PROPOSTA = ainda não registrado. "A conferir" = fato externo ainda não lido na fonte.

## 1. Objetivo

Previsão de 1 a 15 dias com identidade própria do SAB: **conjunto de vários modelos, calibrado**, conferido em **estações independentes**, com **CRPS** e com o **ganho sobre o GFS sozinho**, tudo fixado antes (regra 5). Pedido do responsável (12/12 00h30, relatado em `/mnt/project-files/sab_auditoria_total/partes/G_FONTES_E_LACUNAS.md:10-11`): "somente a previsão com identidade própria minha e com o maior rigor estatístico e literário possível".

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
| Coleta diária | Fotografia no artefato `grandes-*` do GitHub por **90 dias** | `rotinas/resultados/previsao_v2/COLETA.md:3` |
| Motor | GFS `NOAA/GFS0P25` 00Z; matriz `SICSB_MATRIZ_GFS_V2`; prazo L = arredondar para cima (fim do dia − hora da rodada) ÷ 24 h; faixas L1, L2a5, L6a10, L11a15 (o prazo 16 entra em L11a15); solo e água por balde SCS-CN (`cn = 60 + 35 × saturação`, evapotranspiração real (ETr) cortada em ETo, drenagem 0,04) | motor `:318`, `:376`, `:170`, `:1040-1056`, `:1239`, `:1246`, `:1252` |
| Plano e protocolo geral | "previsão por conjunto (GEFS) — a abrir"; GEFS estendido fora do escopo da previsão longa (não contradiz) | `pesquisa/PLANO_SAB_V2.md:114`; `pesquisa/PROTOCOLO.md:74-77` |
| D39, emenda 2 | Previsão fora do escopo da fase 1 | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:214` |
| Nomes | Pendência 4: temperaturas máxima e mínima do ar na previsão "média ± meia amplitude" | `registro/PADRAO_NOMES_SAB_V2.md:85` |

## 3. Onde o registro se contradiz ou fica em silêncio

**(a) A verdade do D8 é o próprio SAB.** O R1 é o dia ERA5-Land calibrado do SAB. Mede continuidade, não acerto no chão; o `ACERTO.md` da `main` faz o mesmo (`origin/main:rotinas/resultados/previsao/ACERTO.md:3`). Para dizer "melhor que o GFS", a verdade tem de ser estação.

**(b) Duas contagens diferentes.** O D8 decide com 10 dias-alvo por dobra em cada faixa × região (`D8:76`); o D37 pede ≥ 30 emissões para F1 a F3 (`D37:104`). Hoje há 8 emissões.

**(c) Faixa de prazo no script do D8.** O texto do D8 já manda usar a faixa do motor (`D8:35-36`, `:60`); a auditoria achou o script `d8_analise.py` deslocado um dia (`AUDITORIA_TOTAL_SAB.md:18`, alto 4). Este protocolo não muda o D8; a correção do script segue o texto do D8.

**(d) Solo e água na previsão.** O D37 aplica M2r, T2 e U0b (ajustados no ERA5-Land) ao balde SCS-CN (alto 13, `AUDITORIA_TOTAL_SAB.md:27`), e o corte ETr ≤ ETo contraria a FAO-56 (alto 10, `:24`). Nenhum registro diz como prever solo e água com identidade própria.

**(e) Fotografias que somem** em 90 dias.

**(f) Estações como verdade.** O D37, emenda 7, tabela A, usa as automáticas como verdade da previsão (`D37:282`); a emenda 5 do D38 diz que estações que o BR-DWGD já usa deixam de contar como teste independente (`D38:324-326`). Para a previsão, as automáticas são independentes dos modelos globais só em parte (alguns dados delas entram na assimilação) e deixam de ser independentes da calibração se ela for ajustada contra o SAB-E feito com elas.

**(g) O D37 já define a previsão do V2.** A emenda 1, item 5 (`D37:100-102`) diz que a precipitação prevista do V2 é o X7reg sobre o GFS. Este protocolo troca isso: precisa de emenda ao D37 ou fica como produto paralelo até o aceite.

## 4. Modelos de base (PROPOSTA; cada um entra só depois de conferir acesso)

| Modelo | O que se sabe (fonte oficial, lida em 12/12) | A conferir |
|---|---|---|
| GFS (NOAA, 0,25°) | o do motor | data da troca do GFS v16 |
| GEFS v12 | 31 membros (30 + controle), 4 ciclos, 16 dias, ~0,25° (página do EMC). **Reforecast: 2000–2019**, um por dia com 5 membros (11 uma vez por semana), no AWS `noaa-gefs-retrospective` (registro de dados abertos do AWS, lido em 12/12). A revisão anterior dizia 1989–2019; vale o que o AWS publica. Tempo real: NOMADS e AWS `noaa-gefs-pds` | **O GEFS não está no Earth Engine** (conferido em 12/12): pede rotina própria de download |
| ECMWF IFS e conjunto | Dados abertos: CC BY 4.0 com atribuição; IFS 0,25° (0,1° desde 20/10/2026); 00 e 12 UTC até 360 h, 06 e 18 UTC até 144 h; conjunto IFS incluído. O conjunto do ECMWF tem 51 membros (50 + controle) | quantos membros estão nos dados abertos; quanto tempo ficam guardados; reforecast aberto |
| AIFS e AIFS ENS (ECMWF) | Nos dados abertos, 0,25°, até 360 h | idem |
| ECMWF no Earth Engine | `ECMWF/NRT_FORECAST/IFS/OPER`: desde 12/11/2024, 0,25°, 15 dias, a cada 12 h, CC BY 4.0; só previsões determinísticas (cada imagem diz se é IFS ou AIFS), sem membros do conjunto; tem máxima e mínima da temperatura a 2 m em janelas de 3 h e 6 h | o conjunto IFS ENS vem só de fora do Earth Engine |

**Só o GEFS tem reforecast conferido.** Os pesos de um conjunto de vários modelos não podem ser treinados em reforecast; dependem de previsões reais guardadas (§7).

**Troca de versão** = mudança anunciada pelo centro (ex.: novo ciclo do IFS, nova versão do AIFS ENS, troca do GFS, a passagem do IFS a 0,1°). A janela de treino daquele modelo recomeça só com a versão nova, e o modelo fica fora do conjunto até ter N dias (PROPOSTA).

## 5. Definições fixas (PROPOSTA)
- **Prazo e faixa:** iguais aos do motor: `prazo_L` e `faixa_prazo` (motor `:1040-1056`). Janela do dia: 00–24 UTC até o responsável escolher outra (rascunho 2, §3a).
- **Horizonte de cada modelo:** o último dia com a janela inteira coberta. O IFS e o AIFS vão até 360 h; o dia sem um modelo segue sem ele, e isso é dito.
- **Variáveis da fase 1:** precipitação, temperatura máxima do ar, temperatura mínima do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar; DPV e ETo calculados de cada membro, nunca da média. Temperaturas máxima e mínima do ar vindas da máxima e mínima do próprio modelo (fecha a pendência 4 dos nomes, se ele aceitar).
- **Ida até a estação:** interpolação bilinear a partir da grade de cada modelo.
- **Solo e água:** fora da fase 1. Depois, o modelo do D40 forçado por cada membro. Até lá o balde fica como está, com o aviso "previsão simplificada".
- **Números:** CRPS na unidade da variável (mm/dia, °C, %, m/s, MJ/m²/dia) ao lado do CRPSS em % (regra 6b).

## 6. Candidatos (do mais simples ao mais complexo, D37 emenda 7 B, item 3)
| # | Candidato | Para quê |
|---|---|---|
| K0 | GFS bruto | "ganho sobre o GFS sozinho" |
| K1 | GFS com a matriz atual (ou o vencedor do D8, se decidir antes) | o que o SAB já faz |
| K1p | EMOS sobre o GFS sozinho (variância ajustada, sem conjunto) | separa o ganho da calibração do ganho do conjunto |
| K2 | Média do conjunto de vários modelos com correção de viés por faixa × região × mês | conjunto simples |
| K3g | EMOS só com o GEFS | ganho do conjunto de um modelo |
| K3 | EMOS / NGR de vários modelos (Gneiting et al., 2005): normal para temperaturas e velocidade do vento; gama censurada e deslocada para a precipitação (Scheuerer e Hamill, 2015) | conjunto calibrado |
| K4 | BMA (Raftery et al., 2005) | alternativa ao K3 |

**Combinação no K3 e K4 (fixada antes):** um coeficiente por modelo; controle separado dos perturbados; membros do mesmo modelo dividem o coeficiente; coeficientes ≥ 0; ajuste pelo menor CRPS.

**Coerência entre variáveis:** os membros calibrados são reordenados (ECC, Schefzik et al., 2013). Como os conjuntos têm tamanhos diferentes (31 e 51), o molde do reordenamento é escolhido antes (PROPOSTA: os membros do ECMWF, ou o reordenamento de Schaake). A ordem dos membros se mantém ao longo dos prazos, por causa do forçamento do solo.

## 7. Verdade, divisão e testes (PROPOSTA)
- **Verdade:** estações fora do ajuste: rede guardada do D39 (`D39:116-120`), postos telemétricos da ANA sorteados para fora e aeroportos (METAR). Duas verdades, como pede a emenda 7 B, item 5: ANA e automáticas. O R1 do D8 só como leitura. Controle de qualidade antes (`D37:218-221`); a diferença entre postos do mesmo pixel como piso do erro (`D37:222-223`).
- **Treino:**
  - *Hindcast* (reforecast): só candidatos GFS e GEFS. A variância ajustada com 5 membros é corrigida para 31 membros.
  - *Vários modelos*: janela móvel de N dias com previsões reais guardadas, N fixado antes (o valor de Gneiting et al., 2005, a conferir no artigo). Só decide em tempo real.
- **Três conjuntos separados** (emenda 7 B, item 2). Todas as emissões de um dia-alvo no mesmo conjunto.
- **Métrica principal:** CRPS (no conjunto bruto de tamanhos diferentes, o CRPS justo, Ferro 2014, a conferir). Ganho = CRPSS contra K0 e K1 (o "ganho sobre o GFS"). **Ganho do conjunto** = CRPSS do K3 contra o K1p.
- **Teste da diferença:** média das diferenças pareadas de CRPS por dia-alvo, bootstrap em blocos no tempo (7 dias) e no espaço (2°), p bicaudal como no D37. Diebold-Mariano com variância robusta só como conferência.
- **Holm** como no D37: família = estratos (Brasil, regiões, climas e estações do ano), uma família por variável × faixa × referência.
- **"Sem ganho" sobre a climatologia** segue o D37, pelo EQM. O CRPSS contra a climatologia (do SAB 1991–2020, janela de ±15 dias no dia do ano) é leitura a mais.
- **Leituras:** escore de Brier na precipitação acima de 1, 10, 20 e 50 mm/dia (os limiares do D37); diagrama de confiabilidade; PIT (na precipitação, sorteado nos zeros); razão espalhamento/erro; e, na mediana do conjunto, viés, MAE, RMSE, r e ETS, como no D37.
- **Aceite** (escolha 4c de 12/12, a gravar, no §10): CRPSS do candidato contra o K1 > 0, com IC95% > 0 e p de Holm < 0,05 no Brasil, depois de ≥ 90 emissões. PROPOSTA para o resto: K0 só leitura; sem margem mínima de CRPSS; **veto** = algum estrato com CRPSS < 0 e p de Holm < 0,05; cobertura do intervalo de 80% entre 75% e 85%, com n mínimo por estrato (PROPOSTA); a mesma conclusão nas duas verdades; e os itens 6 a 8 da emenda 7 B (física, sem degraus, selo de incerteza), sem mudança.
- **Tamanho mínimo:** 90 emissões em tempo real (escolha 4c de 12/12, a gravar). O teste sintético de poder, com n = 90 e a mesma família de Holm, só informa o poder; não muda o n. A confirmação em tempo real é teste mais fraco que o da emenda 7 B (não há "anos nunca usados"); chamar a previsão de definitiva pede um ano inteiro fora do treino.
- **Teste sintético antes** (regra 5): conjunto inventado com viés, espalhamento e pesos conhecidos e tamanhos diferentes; o EMOS e a combinação têm de recuperar os valores, o ECC tem de manter a coerência, e o CRPS tem de ordenar os candidatos.

## 8. Guarda das previsões
Cada emissão de cada modelo, nos pontos de verdade, fica guardada sem prazo de validade (não nos artefatos de 90 dias). Volume a estimar antes: 31 + 51 membros × 15 dias × 6 variáveis por ponto por dia. Sem os membros não há conjunto; sem guarda permanente não há o ano inteiro. Onde guardar é decisão dele (cada gravação com "pode gravar").

## 9. O que só o responsável decide

1. **Quais modelos entram** (§4). Recomendo GFS, GEFS e ECMWF (IFS e conjunto abertos), depois de conferir acesso e número de membros.
2. **Verdade:** estações (como aqui) ou o próprio SAB (como o D8). Recomendo estações.
3. **Régua de aceite** do §7, incluindo a margem mínima de CRPSS.
4. **Tamanho mínimo** em tempo real e se o hindcast do GEFS decide sozinho.
5. **Onde guardar as previsões** de forma permanente (§8).
6. **Solo e água na previsão:** esperar o modelo do D40 ou manter o balde com aviso.
7. **Temperaturas máxima e mínima do ar** vindas do próprio modelo.
8. **Relação com o D37, emenda 1, item 5** (§3g): emenda ao D37 ou produto paralelo até o aceite. E o D8: decide como está e vira o K1, ou fica só como leitura.
9. **Valores PROPOSTA dos §5 a §7** (limiares, bloco, PIT, janela de treino, molde do ECC, horizonte, regra de versão, interpolação): aceitar em bloco ou um a um.

Textos prontos (um por ação, nesta ordem):

A conferência do GEFS e do ECMWF foi feita em 12/12, só leitura: §10.
```
Pode gravar o protocolo da previsão própria com as escolhas 4a a 4c
```

## 10. Escolhas do responsável (12/12) e o que foi conferido

Ele pediu em 12/12, às 05h54: "Execute de forma automática tudo que acha necessário", em resposta à recomendação. Cada escolha abaixo está marcada **escolha do responsável, 12/12, a gravar**: vale como decisão proposta, mas só entra no registro com o "pode gravar" dele.

- **§9 item 1, modelos (4a). Escolha do responsável, 12/12, a gravar.** Entram GFS, GEFS e ECMWF IFS. Leio "ECMWF IFS" como o IFS determinístico (no Earth Engine) mais o conjunto IFS ENS (fora dele), com o AIFS fora, porque o §6 precisa de conjuntos. Essa leitura é minha e tem de ser confirmada na gravação. Conferido em 12/12:
  - **GEFS:** não está no Earth Engine; vem do NOMADS ou do AWS. O reforecast é de 2000–2019, com 5 membros por dia (tabela do §4 corrigida).
  - **ECMWF, dados abertos:** CC BY 4.0. O conjunto tem 50 membros perturbados mais o controle (o controle é igual ao IFS determinístico desde o ciclo 50r1).
  - **Guarda do ECMWF:** o portal guarda só de 2 a 4 dias. Há cópias no AWS, no Azure e no BigQuery, mas não conferi quanto tempo elas guardam. O histórico completo pede contrato com o ECMWF.
  - **ECMWF no Earth Engine:** só o IFS determinístico (`ECMWF/NRT_FORECAST/IFS/OPER`, desde 12/11/2024).
  - **Consequência:** o GEFS e o conjunto do ECMWF precisam de uma rotina própria de download diário, fora do Earth Engine. Essa rotina fica para depois do aceite do protocolo, com "pode" próprio.
- **§9 item 2, verdade (4b). Escolha do responsável, 12/12, a gravar.** A verdade são as estações. O próprio SAB nunca decide; o R1 do D8 fica só como leitura (§7).
- **§9 item 3, régua de aceite (4c). Escolha do responsável, 12/12, a gravar.** O aceite pede ganho no CRPS sobre o GFS calibrado (K1), com IC95% acima de zero e correção de Holm, depois de pelo menos 90 emissões (§7 reescrito). Continuam PROPOSTA: K0 só como leitura, sem margem mínima, o veto, a cobertura do intervalo de 80% e a mesma conclusão nas duas verdades.
- **§9 item 5, guarda permanente (4d).** Proposta pronta, sem commit, em `5_GUARDA_PERMANENTE_PREVISOES.md`, com os dois diffs:
  - release mensal do GitHub, um arquivo por emissão;
  - cerca de 34 MB por emissão e 12 GB por ano (estimativa por cima), sem custo em dinheiro;
  - ligar antes de 08/03/2027, quando vence o primeiro artefato.
  - **Limite:** isso guarda só a fotografia do SAB_V1 (o K1 nos pontos). Os membros do GEFS e do ECMWF que o §8 pede ainda não são guardados, e o portal do ECMWF guarda só de 2 a 4 dias. **As 90 emissões do 4c só começam a contar quando existir a rotina de download e guarda do GEFS e do ECMWF.**
- **§9 itens 4 e 6 a 9:** sem escolha nova.
