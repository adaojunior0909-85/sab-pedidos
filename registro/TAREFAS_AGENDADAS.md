# Tarefas agendadas do Claude (recriar ao trocar de conta ou de conversa)

As tarefas agendadas ficam presas à conversa que as criou. Ao assumir o SAB numa conversa nova, crie todas abaixo com
`create_trigger` (ou `send_later` nas de uma vez só), com os nomes e textos exatos. Antes, confira com
`list_triggers` que não há uma igual. Na conversa antiga, apague as dela (`delete_trigger`) para não haver duas
conversas trabalhando. Horários em Brasília (UTC−3).

O que roda sozinho no GitHub e **não** precisa de tarefa agendada:
- motor da noite (sab-motor);
- `rotina_previsao` (16h13), `rotina_saude` (segunda, 14h29), `rotina_roni` (dia 11), `rotina_k26` (dia 15),
  `piloto_temperatura` (dias 3 e 17);
- `rotina_capa` (17h37, anomalia da capa da página);
- `rotina_encadear` (a cada 3 h: painel `registro/PAINEL_FILA.md` e disparo das análises seguintes já planejadas em
  `rotinas/conferencia/encadeamento.json`).

## 1. SAB – vigia diária (recorrente)
- cron: `CRON_TZ=America/Sao_Paulo 43 19 * * *`
- texto:
  > Vigia diária do SAB (responda curto, em português, para o celular). Leia `registro/PAINEL_FILA.md` (atualizado
  > sozinho a cada 3 h) e o Actions dos dois repositórios (motor da noite no sab-motor; `rotina_previsao`,
  > `rotina_capa` e `rotina_encadear` no sab-pedidos). Se uma tarefa da fila falhou por erro de código óbvio e
  > pequeno, corrija (uma correção por tarefa por dia), grave `{"situacao": "pendente", "tentativas": 0}` no arquivo
  > da cadeia e redispare. Quando uma análise terminar (✅ no painel), leia o resultado, decida pela regra do
  > protocolo e atualize `registro/ESTATISTICAS.md` (diário e mensal, sempre valor junto com a diferença),
  > `ANDAMENTO.md` e `CONTINUAR_AQUI.md`; se o passo seguinte já estiver planejado no `CLAUDE.md`, acrescente-o em
  > `rotinas/conferencia/encadeamento.json`. NUNCA: merge, gravar no Earth Engine, motor em modo gravar, mudar regra
  > de protocolo depois de olhar os dados, apagar branch, mexer no Google Drive. Avise no celular (PushNotification,
  > uma linha) só se algo quebrou e precisa do responsável ("SAB: precisa de você –") ou se uma decisão saiu;
  > senão, uma linha "Tudo certo:" com números.

## 2. SAB – D8 (uma vez)
- quando: 01/12/2026, 10h07 (13h07 UTC)
- texto:
  > Rode a análise do D8 (previsão GFS × o dia ERA5 que a substitui), como no protocolo `pesquisa/PROTOCOLO_D8*`,
  > leia o relato da `rotina_previsao` e registre o resultado (diário e mensal) em `registro/ESTATISTICAS.md`.

## 3. SAB – CEMADEN (uma vez)
- quando: 21/12/2026, 10h07
- texto:
  > Confira a resposta do CEMADEN ao pedido pelo Informa.BR (protocolo 01217.009278/2026-17) com o responsável e,
  > se os dados chegaram, planeje a validação (protocolo novo, regra fixada antes de rodar).
