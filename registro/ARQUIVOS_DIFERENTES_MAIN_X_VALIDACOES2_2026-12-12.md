# Arquivos que existem na `main` e no `validacoes-2` com conteúdo diferente (12/12/2026)

Só leitura: nada foi rodado nem alterado nos arquivos listados. Método: `git diff --numstat origin/validacoes-2 origin/main`
(commits `d2121f7a` da main e `43199945` do validacoes-2), mais a data do último commit de cada ramo e a leitura das linhas
trocadas. **+** = linhas que só a `main` tem; **−** = linhas que só o `validacoes-2` tem. Dos 40 arquivos: 38 com conteúdo
diferente e 2 renomeados com 1% de mudança (`k26_rodada2/…K26_R_serie.csv.gz` e `k26_rodada4/…K26_S_serie.csv.gz`, pasta de
2026-12-01 no validacoes-2 e de 2026-11-29 na main; mesmo dado). O número da conversa era 39; a contagem do git é 38 + 2.
Limite: a leitura é pelo diff, não por execução; onde a coluna "vale" diz "provável", falta conferir rodando.

Regra geral que decide quase tudo: **as rotinas agendadas (cron) rodam com o arquivo da `main`**; a fila de pesquisa
(`rotina_conferencia.yml`, disparada com `ref=validacoes-2`) roda com o arquivo do `validacoes-2`.

## 1. Só o `validacoes-2` deve valer (a `main` está desatualizada de propósito)
| Arquivo | main + / − | Vale | Se rodar a da `main` |
|---|---|---|---|
| `CLAUDE.md` | +5 / −179 | validacoes-2 (regras completas). A main é só um ponteiro, por decisão de 09/12 | Uma conversa nova leria só o ponteiro e não teria as regras; basta o ponteiro mandar para o validacoes-2 |
| `.github/workflows/rotina_conferencia.yml` | +1 / −39 | validacoes-2 (tem as entradas `so` e `teste_aviso`, a permissão `issues: write` e o grupo por ramo e tarefa) | Disparar com `inputs[so]` dá erro de entrada desconhecida; a fila não roda por tarefa |
| `rotinas/conferencia/fila.py` | +15 / −1087 | validacoes-2 (fila completa) | A main tem uma fila antiga e curta: perde cadeias, `so_disparo`, artefatos e avisos |
| `rotinas/conferencia/fila_estado.json` | +34 / −593 | validacoes-2 (estado real das tarefas) | Estado antigo: tarefas já feitas voltariam a "pendente" e rodariam de novo |
| `rotinas/conferencia/logs/k26_rodada1.txt` a `k26_rodada4.txt` | até +9 / −462 | validacoes-2 (LOG mais novo, 01/12) | LOG de 29/11: só perde histórico |
| `.gitignore` | +0 / −2 | validacoes-2 (ignora `grandes/` e `cache_d23/`) | Dados grandes da fila poderiam ser commitados sem querer |
| `pesquisa/requirements.txt` | +0 / −7 | validacoes-2 (7 pacotes a mais) | Faltam pacotes das análises recentes; a fila pode quebrar |
| `pesquisa/validar_2026_independente.py` | +1 / −5 | validacoes-2 (tem `com_ufs`, os 27 estados) | A análise por estado deixa de existir |
| `pesquisa/dados/camels/LEIA.md` | +0 / −3 | validacoes-2 (3 linhas a mais) | Só perde texto |
| `rotinas/roni/d19_roni_estimado.py` | +2 / −12 | validacoes-2 (usa `d19_serie_completa.csv` e a coluna `provisorio_tri`) | Cai na série antiga; o RONI estimado pode sair incompleto |
| `rotinas/conferencia/CONFERENCIA_FINAL.md` | +211 / −2 | **provável** main (gerado de novo em 12/12 nos dois; a main tem a versão longa). Conferir qual rodada gerou cada uma | Só relatório; sem efeito no motor |

## 2. Só a `main` deve valer (tem coisa que o validacoes-2 não tem)
| Arquivo | main + / − | Vale | Se rodar o do `validacoes-2` |
|---|---|---|---|
| `rotinas/gravacao/conferencia_gravacao.py` | +10 / −22 | main (PR #51: previsão só até 31/12/2026, aceita V1.6 a V1.9, usa `regras_conferencia.py`) | A conferência semanal falha de novo (já falhou em 08/12) e falharia a partir de 22/12. **Falta levar o PR #51 ao validacoes-2.** |
| `.github/workflows/rotina_previsao.yml` | +9 / −1 | main (roda o D8 diário e guarda `pesquisa/resultados_d8`) | A previsão roda sem o relato D8 |
| `.github/workflows/rotina_roni.yml` | +2 / −0 | main (guarda o ONI oficial do CPC ao lado do RONI) | Perde só o ONI; o RONI segue |
| `rotinas/roni/rodar_roni.py` | +10 / −1 | main (chama `oni.py`) | Idem; o `oni.py` nem existe no validacoes-2 |
| `.github/workflows/municipios.yml` | +21 / −1 | main (entrada `destino=repo`, grava `rotinas/dados/municipios_gaul2015.csv`) | Só exporta para o Drive; perde a gravação no repositório |
| `listar_municipios.py` | +13 / −0 | main (acompanha o `municipios.yml`) | Idem |
| `.github/workflows/pesquisa_extrair.yml` | +13 / −4 | main (entrada `etapa`, rodada 3 de 16 variáveis; sem `git pull --rebase`/push no final) | Roda só as rodadas 1 e 2 |
| `pesquisa/extrair_dados.py` | +70 / −0 | main (rodada 3) | Sem a rodada 3 |
| `pesquisa/hindcast.py` | +33 / −13 | main (variáveis da rodada 3) | Idem |
| `pesquisa/piloto.py` | +52 / −3 | main (usa `resultados_rodada3`) | Idem; a pasta `resultados_rodada3` só existe na main |
| `pesquisa/PROTOCOLO.md` | +46 / −0 | main (texto da rodada 3) | Só perde texto |
| `rotinas/previsao/acerto_previsao.py` | +37 / −11 | main (confere 7 bandas a mais para o D8) | O ACERTO.md volta às 7 variáveis de cima; o D8 fica sem as 7 |
| `rotinas/roni/02_auditoria_roni_cpc.py` | +1 / −1 | main (tabela do CPC com 2026 até setembro e outubro: 2,0 e 2,2) | Auditoria com dois meses a menos |
| `pesquisa/dados/sst_mensal.csv` | +1 / −0 | main (linha de 28/11/2026) | Falta uma linha; a próxima rotina completa |

Observação: nos itens desta seção o `validacoes-2` não tem os arquivos `d8_analise.py`, `oni.py`, `PROTOCOLO_D8_PREVISAO_GFS.md` nem a pasta
`pesquisa/resultados_rodada3`. Se alguém trouxer a main para o validacoes-2 (merge), essa seção chega junto.

## 3. Cada ramo tem a própria cópia (gerados sozinhos; vale o do ramo que roda a rotina)
| Arquivo | main + / − | Vale | Se rodar a outra |
|---|---|---|---|
| `rotinas/PAINEL.md` | +36 / −28 | o de cada ramo (a `rotina_encadear.yml` atualiza) | Painel de outro ramo mostra estado de outra fila |
| `rotinas/estado/previsao.json`, `roni.json`, `conferencia.json` | pequenos | main (as rotinas diárias rodam na main; hoje 12/12) | Mostra estado velho |
| `rotinas/estado/gravacao.json` | +4 / −3 | **conferir**: a main mostra "falhou" de 08/12 (a falha já corrigida pelo PR #51); a próxima rodada semanal limpa | Sem efeito além do aviso |
| `rotinas/estado/k26.json`, `piloto.json` | +11 / −11 e +2 / −2 | validacoes-2 (rodadas de 01/12) | Estado de 29/11 |
| `rotinas/resultados/previsao/ACERTO.md`, `conferidos.csv`, `erros.csv` | +24 / −19, +139, +8652 | main (a rotina de acerto diário da previsão grava na main; último 12/12) | O validacoes-2 tem a versão antiga e perde as comparações novas |
| `rotinas/resultados/k26_rodada2/…`, `k26_rodada4/…` (renomeados) | 1% | validacoes-2 (pasta de 01/12) | Mesmo dado em pasta de 29/11 |

## 4. O que fazer (nada foi feito; cada item precisa de "pode")
1. Levar a `conferencia_gravacao.py` + `regras_conferencia.py` (PR #51) para o validacoes-2: é o único item que quebra algo se ficar como está.
2. Decidir se as coisas de 30/11 que só a main tem (D8 diário, ONI, rodada 3, `municipios destino=repo`) devem entrar no validacoes-2 ou ficar só na main; hoje o validacoes-2 não as tem.
3. Conferir `CONFERENCIA_FINAL.md` e `rotinas/estado/gravacao.json` rodando a rotina de novo.
