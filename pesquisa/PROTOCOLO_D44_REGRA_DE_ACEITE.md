# Protocolo D44, parte gravada: regra de aceite (AC-4) da previsão de 16 a 90 dias (22/12/2026)

**Situação:** gravada só esta regra. O resto do D44 segue rascunho em `pesquisa/resultados_d44/RASCUNHO_PROTOCOLO_D44.md`. Só texto: nenhum código muda, nada roda, nada vai à fila nem ao Earth Engine.

**Autorização do responsável** (22/12/2026, 14:17:25 UTC, 11h17 de Brasília): a regra abaixo, decidida por ele, e o item: "(A) Só texto, até 31/12/2026: gravar a regra do D44 acima em pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, com registro no topo do SAB_V2_DECISOES e no diário e nota datada no §3.6 do rascunho. O resto do D44 segue rascunho."

## A regra, com as palavras dele

"Decido a regra de aceite do D44: AC-4, com as estações como verdade."

- (1) A decisão é por variável × alvo (precipitação, temperatura máxima e temperatura mínima do ar; Q1, M2 e M3), juntando todas as células aprovadas no hindcast.
- (2) Passa quando o RPSS for maior que 0 contra 1/3 por tercil e também contra a climatologia com tendência (C1), com o IC 95% inteiro acima de zero nas duas comparações e p de Holm menor que 0,05 entre variável × alvo.
- (3) Bootstrap em blocos de 4 emissões seguidas, com todos os pontos juntos, e pelo menos 10.000 sorteios; a semente fica fixada no protocolo antes da primeira conferência que conte.
- (4) Com 24 emissões sai só aviso; a decisão é com 48 e é reconfirmada com 90; se não se confirmar, sai.
- (5) Veto: a região × estação do ano com o IC 95% inteiro abaixo de zero não entra.
- (6) Verdade: estações com controle de qualidade; o SAB_V1 e o SAB_V2 servem só de leitura e nunca decidem. As redes e os limites dos tercis de cada estação ficam fixados no protocolo antes da primeira conferência que conte.
- (7) As conferências automáticas do piloto contra o SAB_V1, a partir de 03/01/2027, são só leitura, e o Q1 das emissões de 16/11 e 01/12/2026 não conta.
- (8) Passar por esta regra é classificação: quem aprova a entrada no painel ou no SAB sou eu, pelo quadro (D35).

## O que já se sabia ao decidir (regra 5)

- Nenhuma conferência do piloto foi aberta nem usada. Há três emissões gravadas na `main` (`pesquisa/piloto/previsoes/`: 16/11, 01/12 e 16/12/2026), e nenhuma delas foi comparada com observação nesta decisão.
- Apontado antes da escolha (auditoria de 22/12/2026, na conversa; relatório fora do repositório): 24, 48 e os blocos de 4 emissões não têm fonte na literatura registrada no repositório; 90 é o número do D42; 48 emissões dão 12 blocos, cerca de 3 por estação do ano, e o veto da região × estação do ano será fraco; o SAB_V1 para em 31/12/2026, e a conferência contra estações pede código que ainda não existe.

## Em aberto, sem escolha, a fixar antes da primeira conferência que conte

- A semente do bootstrap (item (3)). **[Fixado em 22/12/2026 (OP-0A), ver "Pontos fixados depois".]**
- As redes de estações, o controle de qualidade e os limites dos tercis de cada estação (item (6)).
- ⚠ Como o p de cada variável × alvo sai das duas comparações do item (2) antes do Holm. **[Fixado em 22/12/2026 (OP-4A), ver "Pontos fixados depois".]**
- ⚠ Como a climatologia com tendência (C1) vira probabilidade por tercil: o piloto guarda só a climatologia C0 e as probabilidades do método. **[Fixado em 22/12/2026 (OP-5A), ver "Pontos fixados depois".]**
- ⚠ Como contar 24, 48 e 90 emissões e os blocos de 4: todas as emissões ou só as que têm célula aprovada naquela variável × alvo (a temperatura máxima do ar em M2 e M3 não tem nenhuma de dezembro a fevereiro). **[Fixado em 22/12/2026 (OP-3C), ver "Pontos fixados depois".]** **[Fixado em 22/12/2026 (OP-3D), ver "Pontos fixados depois".]**
- ⚠ Qual é a primeira emissão que conta, e se M2 e M3 das emissões de 16/11 e 01/12/2026 contam: o item (7) só exclui o Q1 delas. **[Fixado em 22/12/2026 (OP-2A), ver "Pontos fixados depois".]**
- ⚠ No veto (item (5)), contra qual referência é o IC (1/3, C1 ou qualquer das duas) e se ele vale por variável × alvo.
- ⚠ Como ligar cada estação ao ponto previsto e que peso cada uma tem ao juntar as células.
- ⚠ Qual previsão é julgada (a do piloto de hoje ou a das fontes novas do D44) e o tamanho da família de Holm enquanto a precipitação não estiver no piloto (`pesquisa/piloto.py` não a prevê). **[Fixado em 22/12/2026 (OP-1A), ver "Pontos fixados depois".]** **[Fixado em 22/12/2026 (OP-1D), ver "Pontos fixados depois".]**
- Prazo: o Q1 da emissão de 16/12/2026 vai de 01 a 15/01/2027. Pela regra 5, tudo isto precisa estar gravado antes de olhar qualquer dado de estação desse período.

## Pontos fixados depois (escolhas do responsável, datadas)

- **OP-0A, 22/12/2026 (17:48:08 UTC, 14h48 de Brasília; nº 282 do diário):** OP-0A: a semente do bootstrap do item (3) é 20261222 (data da decisão da AC-4), a mesma para todas as variáveis e alvos. Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-0, a opção OP-0A (semente 20261222), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-1A, 22/12/2026 (17:50:56 UTC, 14h50 de Brasília; nº 283 do diário):** OP-1A (parte 1 do OP-1): a família de Holm do item (2) tem tamanho fixo 9 (precipitação, temperatura máxima e temperatura mínima do ar × Q1, M2 e M3) desde o início; a precipitação conta com p = 1 enquanto não estiver no piloto. As 16 variáveis da rodada 3 que o piloto já prevê ficam fora desta família. Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-1, parte 1, a opção OP-1A (família fixa de 9, precipitação com p = 1 até entrar no piloto), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-1D, 22/12/2026 (17:50:56 UTC, 14h50 de Brasília; nº 284 do diário):** OP-1D (parte 2 do OP-1): as fontes novas do D44 (F1 a F6) não são julgadas pela AC-4 agora; só depois de entrarem no piloto, com regra fixada antes. A previsão julgada agora é a do piloto de hoje. Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-1, parte 2, a opção OP-1D (fontes novas só julgadas depois de entrarem no piloto, com regra fixada antes), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-2A, 22/12/2026 (17:54:40 UTC, 14h54 de Brasília; nº 285 do diário):** OP-2A: a primeira emissão que conta é a de 16/12/2026, em todos os alvos (Q1, M2 e M3); as emissões de 16/11 e 01/12/2026 ficam só como leitura em Q1, M2 e M3. Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-2, a opção OP-2A (a primeira emissão que conta é a de 16/12/2026, em todos os alvos), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-3C, 22/12/2026 (17:55:25 UTC, 14h55 de Brasília; nº 286 do diário):** OP-3C (parte 1 do OP-3): as 24, 48 e 90 emissões dos itens (3) e (4) contam só as emissões com pelo menos uma célula aprovada naquela variável × alvo; os blocos de 4 do bootstrap seguem o calendário das emissões (4 emissões seguidas do calendário, com as vazias dentro do bloco). Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-3, parte 1, a opção OP-3C (só emissões com célula aprovada, blocos de 4 pelo calendário), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-3D, 22/12/2026 (17:55:25 UTC, 14h55 de Brasília; nº 287 do diário):** OP-3D (parte 2 do OP-3): o Holm do item (2) é aplicado a cada variável × alvo quando ela chega a 48 emissões, com a família inteira (as que ainda não chegaram contam p = 1). Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-3, parte 2, a opção OP-3D (Holm em cada variável × alvo ao chegar a 48, com a família inteira), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-4A, 22/12/2026 (17:56:10 UTC, 14h56 de Brasília; nº 288 do diário):** OP-4A: o p de cada variável × alvo do item (2) é o maior dos dois p (contra 1/3 e contra C1), pelo teste de interseção-união (passa só se as duas passarem, sem correção entre as duas); cada p é unilateral (RPSS > 0) e sai do mesmo bootstrap do item (3). Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-4, a opção OP-4A (p = o maior dos dois, unilaterais, do mesmo bootstrap), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.

- **OP-5A, 22/12/2026 (17:56:34 UTC, 14h56 de Brasília; nº 289 do diário):** OP-5A: em cada estação, tendência linear ajustada só com os anos antes da emissão; os resíduos desses anos, somados à tendência no ano da emissão, dão a distribuição; a probabilidade de cada tercil é a fração dela em cada tercil fixado em OP-7. Palavras do responsável: "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item OP-5, a opção OP-5A (C1 por resíduos empíricos de cada estação, só com anos antes da emissão), como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário, um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem vai ao Earth Engine." Opções e motivo em `pesquisa/resultados_d44/RASCUNHO_OPCOES_ABERTAS_D44.md`.
