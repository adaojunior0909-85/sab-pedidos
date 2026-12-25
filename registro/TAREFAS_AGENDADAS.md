# Tarefas agendadas do Claude (recriar ao trocar de conta ou de conversa)

**Regra 0 do CLAUDE.md:** qualquer alteração precisa de autorização do responsável; estas tarefas só leem e relatam.

As tarefas agendadas ficam presas à conversa que as criou. Ao assumir o SAB numa conversa nova (com autorização), crie
todas abaixo com
`create_trigger` (ou `send_later` nas de uma vez só), com os nomes e textos exatos. Antes, confira com
`list_triggers` que não há uma igual. Na conversa antiga, apague as dela (`delete_trigger`) para não haver duas
conversas trabalhando. Horários em Brasília (UTC−3).

O que roda sozinho no GitHub e **não** precisa de tarefa agendada:
- motor da noite (sab-motor);
- `rotina_previsao` (16h13), `rotina_saude` (segunda, 14h29), `rotina_roni` (dia 11), `rotina_k26` (dia 15),
  `piloto_temperatura` (dias 3 e 17);
- `rotina_capa` (17h37, anomalia da capa da página);
- `rotina_encadear` (a cada 3 h: painel `registro/PAINEL_FILA.md`; dispara as análises de
  `rotinas/conferencia/encadeamento.json` só quando a linha tem `"autorizado"` preenchido).

## 0. SAB: avisar quando o D37 terminar (criada em 07/12 ~03h30, conversa session_01SALJFgUWh6c1c8gL2aKKjd) [nota de 24/12/2026, nº 431: cumprida; o D37 terminou e o quadro final saiu em 12/12; não recriar]
- Pedido do responsável (07/12 ~03h30): "Quando acabar me avise no GitHub e aqui". Id `trig_018WYJNce5nexL5xCMAPBVUg`.
- cron: `CRON_TZ=America/Sao_Paulo 17 8,20 * * *` (08h17 e 20h17)
- O que faz (só lê): confere se existe `rotinas/conferencia/aviso_d37_completo.txt` no `validacoes-2`. Se não existe,
  procura "falhou" nos `fila_estado_d37*.json` e `fila_estado_m7reg*.json` e avisa só falha nova. Se existe, confere o
  `d38_quadro_final`, avisa na conversa e no celular ("peça 'verificar o resultado final do D37 e do D38'") e se desativa.
- Fica presa a esta conversa. Numa conversa nova, recriar só com autorização e apagar esta.

## 0b. Conferir a V1.9 de manhã (criada em 08/12 ~19h46, conversa session_01SALJFgUWh6c1c8gL2aKKjd) [nota de 24/12/2026, nº 431: cumprida; a V1.9 saiu e está gravada; não recriar]
- Pedido do responsável (08/12 15h02): "Me avise quando sair o resultado da V1.9". Id `trig_01VxH1nr5UQKiFjw4MxtKGpG`.
- quando: uma vez, 09/12 07h47 (`send_later`); se a V1.9 não tiver saído, ela mesma agenda outra conferência.
- texto:
  > Conferir de novo a V1.9 na fila (v19s_asset: quantos dias de 350 prontos no LOG; depois v19s_tecnica, v19s_testes,
  > v19s_decisao, v19d_prova; V19_TECNICA.md e V19_DECISAO.md). Se a decisão saiu, disparar
  > v19_trat,v19t_ensaio,v19t_asset,v19t_tecnica,v19t_testes,v19t_decisao e avisar o responsável (português, curto,
  > valor e diferença). Se não, dizer onde está e nova previsão, e agendar outra conferência. Quando o v19s_asset estiver
  > ok, disparar também so=m7reg_asset,m7reg_relatorio (autorizado pelo responsável em 08/12 ~20h10: "Pode fazer";
  > faixas de longitude, roda depois da V19S).
- Os dois disparos foram autorizados (08/12: "Me avise quando sair o resultado da V1.9", "Pode fazer"). Gravar não.

## 1. SAB – vigia diária (recorrente)
- cron: `CRON_TZ=America/Sao_Paulo 43 19 * * *`
- texto:
  > Vigia diária do SAB, SÓ LEITURA (regra 0 do CLAUDE.md: qualquer alteração precisa de autorização do
  > responsável). Responda curto, em português, para o celular. Leia `registro/PAINEL_FILA.md` e o Actions dos dois
  > repositórios (motor da noite no sab-motor; `rotina_previsao`, `rotina_capa` e `rotina_encadear` no sab-pedidos).
  > Relate em poucas linhas o que terminou, o que falhou e por quê, e o que espera autorização (ex.: "pode disparar a
  > etapa B do D13?"). NÃO faça commit, push, PR, disparo, correção de código, mudança de registro, página, painel,
  > protocolo ou tarefa agendada: proponha e espere o "pode". Avise no celular (PushNotification, uma linha) só se
  > algo quebrou ("SAB: precisa de você –") ou se há algo esperando autorização; senão, uma linha "Tudo certo:" com
  > números.

## 2. SAB – D8 (uma vez) [nota de 24/12/2026, nº 418: encerrada; o D8 terminou sem decisão, PR 57; não recriar]
- quando: 01/12/2026, 10h07 (13h07 UTC)
- texto:
  > SÓ LEITURA (regra 0 do CLAUDE.md). Leia o relato do D8 (previsão GFS × o dia ERA5 que a substitui) produzido pela
  > `rotina_previsao` e resuma para o responsável, diário e mensal, sempre valor junto com a diferença. Para gravar no
  > `registro/ESTATISTICAS.md`, peça autorização.

## 3. SAB – CEMADEN (uma vez) [nota de 24/12/2026, nº 418: cumprida; os dados chegaram e foram conferidos, `registro/FONTES_E_DOWNLOADS.md` §8; não recriar]
- quando: 21/12/2026, 10h07
- texto:
  > SÓ LEITURA. Lembre o responsável de conferir a resposta do CEMADEN ao pedido pelo Informa.BR (protocolo
  > 01217.009278/2026-17) e, se os dados chegaram, proponha um protocolo de validação, sem rodar nada antes da
  > autorização.
