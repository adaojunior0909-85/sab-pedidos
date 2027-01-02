# SAB (Sistema Agrometeorológico Brasileiro): instruções para qualquer conversa do Claude

Este arquivo é lido sozinho pelo Claude Code ao abrir o repositório. **Leia-o inteiro antes de agir.**

**Primeiro passo:** todo o trabalho (registro, protocolos, resultados, fila) está no ramo `validacoes-2`, não na `main`.
Rode `git fetch origin validacoes-2 && git checkout validacoes-2` e leia o `CLAUDE.md` de lá (pode ser mais novo que
este). Onde está cada coisa (repositórios `sab-pedidos` e `sab-motor`, auditoria, conversas, LOGs, fontes dos dados):
seção G de `registro/SAB_V2_DECISOES.md`.

**Leitura inicial (curta, para economizar tokens):** leia só (1) o `CLAUDE.md` do `validacoes-2`, (2) `registro/SAB_V2_DECISOES.md`,
(3) a **lista única** do que falta, no topo do `registro/CONTINUAR_AQUI.md` (só a primeira seção; o resto do arquivo é histórico),
e (4) **todas** as passagens da data mais nova (`ls registro | grep PASSAGEM`; pode haver mais de uma no mesmo dia, ex. `_MANHA`,
`_TARDE`). Todo o resto (o que vem abaixo da lista única no `registro/CONTINUAR_AQUI.md`, `ANDAMENTO.md`, `PAINEL_FILA.md`, `RETOMADA_POS_E5.md`, protocolos
`pesquisa/PROTOCOLO_D*.md`, resultados, `ESTATISTICAS.md`, `LINKS.md`, `PLANO_SAB_V2.md`, passagens mais antigas) só quando o assunto
pedir, **por busca (grep), sem ler inteiro**.
Leia também `git log -20 --oneline` do `validacoes-2`, para saber o que foi feito depois da última passagem.
Antes de citar o estado de uma tarefa (ok, falhou, pendente), confira o fila_estado e o LOG mais recentes dela; o painel e as passagens podem estar atrasados.

Antes de qualquer alteração autorizada (código, fila, Earth Engine, registro), confira por busca a seção de erros a evitar da registro/RETOMADA_POS_E5.md e da passagem mais nova.

## Quem e o quê
- Responsável: Adão Alves Rodrigues Junior (UTFPR Pato Branco). Fala **só português**; quer passo a passo clique a
  clique quando tiver de agir; lê no celular (respostas curtas e diretas). Está com pouco limite de uso: economize.
- O SAB é uma grade diária de 0,1° do Brasil no Google Earth Engine (projeto `clima-492922`, asset `SAB_V1`):
  BR-DWGD 1961–2025, ERA5-Land calibrado em 2026 (motor V1.7d, com a V1.9 por cima: gravada em 12/12/2026 e aplicada toda noite, no fim do motor), previsão GFS de 15 dias. Pedidos de dados por e-mail
  (Apps Script + GitHub Actions), painel no Earth Engine.
- Repositórios: `adaojunior0909-85/sab-pedidos` (este) e `adaojunior0909-85/sab-motor` (o motor diário).
  Branches de trabalho: `validacoes-2` (pesquisa, protocolos, fila, registro, página de pedido) e
  `claude/vigilant-newton-7vpy3m` (código que vai para a `main` por PR).

## Regras (não negociáveis)
0. **QUALQUER ALTERAÇÃO PRECISA DE AUTORIZAÇÃO DO RESPONSÁVEL** (pedido dele, 30/11/2026, 20h). Sem um "pode" dele na
   conversa, só **ler, conferir e relatar**. Precisam de autorização, pedida antes em uma linha: commit, push, PR,
   disparar a fila ou qualquer rotina, corrigir código, mudar página, painel, protocolo, registro ou a
   `encadeamento.json`, criar, mudar ou apagar tarefas agendadas. Uma autorização vale para o que foi pedido, não
   para o resto. As tarefas agendadas também só relatam.
0b. **Modo "seguir sozinho" (pedido do responsável em 15/12/2026; versão curta desde 02/01/2027, com o mesmo efeito).** Texto completo: `registro/CLAUDE_MD_HISTORICO.md`, "Regra 0b". **Em caso de dúvida, vale o texto completo; leia-o antes de ligar ou usar o modo.**
   **Liga e desliga:** liga só com um "pode" próprio dele na conversa e vale só nela (conversa nova, subagente, tarefa agendada e rotina só relatam). "para" desliga na hora; religar pede novo "pode".
   **Permite (exceção às regras 0 e 9, só neste limite):** commit e push no `validacoes-2`, sem "pode" item a item, **só de texto**, em `registro/DIARIO_SAB.md`, no topo e em notas datadas do `registro/SAB_V2_DECISOES.md` e em `pesquisa/resultados_*/RASCUNHO_*.md`, de quatro tipos:
   (1) linhas do diário dos commits feitos, do "pode" que ligou e do "para" que desligou; (2) notas datadas que só acrescentam fato já gravado no repositório (hash ou arquivo:linha) ou apontam conflito sem escolher, sem marcar nada como SUPERADO, RESOLVIDO, CONFIRMADO ou reaberto;
   (3) correções de citação para bater com a fonte aberta na hora, sem mudar número, margem, classe, conclusão ou situação de item, com nota datada do que era (palavras dele, só para o texto literal); (4) rascunhos de assunto já pendente e as correções deles, com todas as opções e a recomendação do decisor-sab marcada só como recomendação, sem escolher.
   Em (2), (3) e (4), a linha no topo do registro começa por "RASCUNHO", "NOTA" ou "CORREÇÃO DE CITAÇÃO" (nunca "DECISÃO", "CONFIRMADA" ou "REABRE") e diz "sem decisão" e "modo seguir sozinho (regra 0b), sem 'pode' do responsável"; o mesmo no commit e no diário.
   **Condições, todas juntas:** (a) o decisor-sab recomendou o passo como o próximo, na ordem, disse que cabe na 0b e não marcou ❌ (⚠ vai no relatório; ⚠ de dúvida sobre este limite faz parar); (b) a Conferência das fontes dele vai completa; (c) valem as regras 8 e 11; (d) cada commit ganha relatório com hash, arquivos, linhas a mais e a menos, ⚠ e Conferência; (e) nunca se apaga texto.
   **Para e espera o "pode" dele:** escolher entre opções; tomar, confirmar, reabrir ou mudar decisão; mexer na seção DECISÃO EM VIGOR; protocolo (nota inclusive); código ou dados (`encadeamento.json` e `fila_estado_*` inclusive); resultados (`pesquisa/resultados_*` fora dos `RASCUNHO_*.md`, `registro/RESUMO_RESULTADOS.md`); passagem, `CONTINUAR_AQUI.md` ou qualquer arquivo não listado acima;
   gravar no Earth Engine; disparar a fila ou rotina; PR ou `main`; criar, mudar ou apagar tarefas agendadas; CLAUDE.md, `.claude/` ou esta regra; qualquer ❌; qualquer dúvida se o passo cabe aqui; e tudo o mais que a regra 0 pede. Cada relatório termina com o texto pronto do próximo passo que é dele (regra 9).
   **Escolhas em lote:** o que é dele continua sem ser feito sem o "pode", mas não para a conversa a cada passo: vai numa lista numerada única, na ordem das dependências (item 1 = o recomendado como próximo), só com item que já se responde com o que está no repositório. Enquanto isso, a conversa adianta só o que cabe nesta regra e não depende de item sem resposta (na condição (a), "o próximo" é o próximo entre esses). Cada item traz todas as opções, a recomendação marcada só como recomendação, os ⚠, de que depende e um bloco pronto por opção (recomendada primeiro, um "pode" por ação), com a Conferência completa.
   A lista sai quando não há mais o que adiantar, ou antes se houver prazo. ❌, dúvida se um passo cabe aqui ou ⚠ de dúvida sobre este limite param o adiantamento na hora, e a lista sai já, com esse ponto no item 1; "para" desliga o modo, e ela sai com o que já tiver. Até lá, cada relatório diz quantos itens esperam e traz o "para" pronto. Cada resposta vale só para o item e a opção que nomeia, nunca como "tudo", "na ordem" ou "o recomendado"; a que não nomeia o item não vale para nenhum, e a conversa pergunta quais. Sem resposta, o item e o que depende dele não andam. Os respondidos são executados um por vez, na ordem das dependências, com decisor-sab e relatório;
   o que muda regra, roda a fila ou grava segue com um "pode" por ação; se o item de que outro depende falhar, ganhar ❌ ou tiver outra opção escolhida, o dependente volta na lista seguinte. O "pode gravar" nunca vai na mesma lista que item de que dependa.
   **Auditoria profunda, antes da gravação:** com o modo ligado, quando o decisor-sab conferir, item por item contra o `estado_sab.py` e o topo do `registro/SAB_V2_DECISOES.md`, que todas as pendências até a gravação do SAB_V2 estão encerradas, a conversa roda a auditoria, só leitura, com os oito pontos (i) a (viii) do texto completo. Ela não corrige nada sozinha (só citação, tipo 3; o resto vira passo dele, com texto pronto); o que não der para ler é declarado não auditado; o relatório vai na conversa, com cada achado (arquivo:linha) e a Conferência completa; guardá-lo em arquivo pede "pode".
   Sem ❌, termina com os textos prontos da etapa 2 da R1 (aprovar os resultados; depois, o "pode gravar"), um "pode" por ação; com ❌, com os passos dele para fechar cada um, e a gravação espera. Gravar no Earth Engine é sempre só com o "pode gravar" dele (regra 3).
   **"Pode" permanente de 16/12/2026 (até ele revogar; commit be00a91b; palavras dele no texto completo; não muda as regras 0, 0b e 9 nem a main):** pela exceção de 13/12 (regra 9, commit 3986b362), no `validacoes-2`, em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem perguntar, um item por commit, na ordem, conferido no GitHub, com um relatório por leva; parar e perguntar sem recomendação, com ❌ ou se o passo gravar no protocolo, rodar código ou for ao Earth Engine. Nada grava no protocolo, roda ou vai ao Earth Engine.
0c. **Autorização permanente do SAB V2 (nº 487; a mensagem dele de 26/12/2026, 16:49:09 UTC (13h49 de Brasília), no chat do projeto; vale até o responsável cancelar).** Palavras dele, literais: "Autorização permanente do SAB V2, até eu cancelar. Siga sozinho com o que você recomendar, sem me pedir "pode": rascunhos, testes, commits no validacoes-2, disparo das idas já previstas no roteiro (uma vez cada, com testes verdes e sem ❌ do decisor-sab) e registros. Registre esta regra no CLAUDE.md e no SAB_V2_DECISOES. Continuam precisando de mim: o "pode gravar" do V2, gravar no Earth Engine, mexer na main, apagar qualquer coisa, gastar dinheiro, mudar regra ou conta, mudar o que sai da máquina e decisões que dependem de ver resultados. Se algo falhar, pare esse passo, me avise e siga com o que não depende dele. Junte as decisões que forem minhas num único aviso."
   **Como se lê junto das outras regras:** é exceção às regras 0 e 9 (um "pode" por ação) só no que ele listou (rascunhos, testes, commits no `validacoes-2`, disparo das idas já previstas no roteiro e registros) e só no SAB V2. O que não está nessa lista segue a regra 0. Continuam como hoje as regras 1, 3, 4, 5, 8 e 11, a revisão do decisor-sab antes de commit de código (regra 9) e o "só ler e relatar" de subagentes e tarefas agendadas. O que for dele vai com o texto pronto (regra 9), num único aviso. Não substitui a 0b.
0d. **Autorização permanente do SAB V2, ampliada (nº 495; a mensagem dele de 26/12/2026, 19:57:03 UTC (16h57 de Brasília), no chat do projeto; vale até o responsável cancelar; amplia a 0c).** Palavras dele, literais: "Autorização permanente do SAB V2, ampliada, até eu cancelar. Siga sempre a opção recomendada, sem me perguntar, também quando mudar regra ou conta, desde que passe pelo decisor-sab sem ❌ e fique registrado com data e motivo. Inclui agora: o código das séries repetidas (opção A e "Sim" da AI-1), refazer a ida "camadas", disparar a validação cruzada, a grade em partes, a comparação V1 x V2, os 9 pontos da auditoria e o código que falta. Toda ida só parte com testes verdes. Se uma ida falhar, corrija a causa e repita uma vez; se falhar de novo, pare e me avise. Escolhas de método são feitas antes de ver os resultados e seguem o protocolo. Continuam só comigo: o "pode gravar" do V2, gravar no Earth Engine, mexer na main, apagar qualquer coisa, gastar dinheiro e deixar sair da máquina algo além do que já decidi. Registre no CLAUDE.md e no SAB_V2_DECISOES e me mande um resumo do que foi escolhido por mim." Antes dela, às 19:56:41 UTC: "Quero tudo o que é recomendando em um único código, e todas as recomendações futuras ser tomadas de forma automática, pois não estarei em casa".
   **Como se lê junto das outras regras:** no SAB V2, é exceção às regras 0 e 9 (um "pode" por ação): segue-se a opção recomendada sem perguntar, também quando muda regra ou conta, com revisão do decisor-sab sem ❌ e registro com data e motivo. As escolhas de método são feitas antes de ver os resultados e seguem o protocolo (regra 5). Cada ida só parte com os testes do GitHub verdes; se falhar, corrige-se a causa e repete-se uma vez; na segunda falha, para e avisa. Continuam só dele: o "pode gravar" do V2, gravar no Earth Engine, mexer na main, apagar qualquer coisa, gastar dinheiro e deixar sair da máquina algo além do já decidido. Continuam as regras 1, 3, 4, 5, 8 e 11, e as demais no que esta não muda, e o "só ler e relatar" de subagentes e tarefas agendadas. Ao fim, ele recebe o resumo do que foi escolhido pela recomendação. Onde a 0c diz outra coisa sobre regra, conta ou ida, vale esta. As decisões que dependem de ver resultados (0c; R1, etapa 2; D35) não foram citadas nesta mensagem: seguem com ele até ele dizer o contrário.
0e. **Modo automático do SAB V2 (nº 524; a mensagem dele de 28/12/2026, 00:06:58 UTC (27/12, 21h06 de Brasília), no chat do projeto; vale até o responsável cancelar; amplia a 0d).** Palavras dele, literais: "Adicione que qualquer decisão futura seja da forma automática exceto gravar a versão final, pois irei dormir e quero que continue mas sempre com as decisões recomendadas".
   **Como se lê junto das outras regras:** no SAB V2, qualquer decisão que aparecer segue a opção recomendada, sem perguntar, com revisão do decisor-sab sem ❌ e registro com data e motivo; cada uma entra na lista única `registro/ESCOLHAS_NO_LUGAR_DELE.md` (o que era, opções, recomendada, motivo, como desfazer). A exceção dele é gravar a versão final. ⚠ Leitura nossa, a mais segura, até ele dizer o contrário: continuam esperando por ele, como na 0d: gravar no Earth Engine (o SAB_V2 e o ensaio de um mês), criar o bucket ou gastar dinheiro, apagar qualquer coisa, mexer na main e deixar sair da máquina algo além do já decidido (tornar público o que hoje é fechado, inclusive). Também espera por ele ligar a rotina diária. "Decisão futura" não reabre nem contraria decisão que ele já tomou, nem dispensa o "pode" próprio que ele já reservou (ex.: nº 509, 511 e 513; decisão 2a). ⚠ O que o protocolo já manda o programa escolher sozinho, por regra fixada antes de rodar, segue como está. As outras decisões que dependem de ver resultados (0c; R1, etapa 2; D35), com a aprovação da fase 1 pelo quadro final, seguem com ele, como na 0d. ⚠ Falha de uma ida com causa técnica clara, sem nenhum resultado científico visto: na segunda falha, o conserto com teste, revisão do decisor-sab sem ❌, registro e testes do GitHub verdes, e mais uma ida, seguem como opção recomendada (muda, só nisso, a 0d). Na terceira falha, com causa incerta ou com conserto que mude o método: para e avisa. Não vale para a validação cruzada (P7): nela segue a escolha dele do nº 509 (só rede ou máquina do GitHub se repete, uma vez; erro do programa, tempo ou memória param tudo). Continuam as regras 1, 3, 4, 5, 8 e 11, e as demais no que esta não muda, e o "só ler e relatar" de subagentes e tarefas agendadas.
1. **Nunca** pôr credencial em arquivo ou conversa (a do Earth Engine fica só no segredo `EE_CREDENCIAL` do GitHub).
2. **Nada na `main` sem o responsável:** abrir PR (`gh api -X POST repos/.../pulls`), ele junta. PR para a main sempre de um ramo novo criado a partir da main atual, só com os arquivos da mudança; nunca do validacoes-2. O CLAUDE.md da main é só um ponteiro: as regras mudam só aqui, no validacoes-2, por commit. Arquivos em .claude/ mudam nos dois ramos (commit aqui + PR na main).
3. **Earth Engine só leitura** nas validações. **Nunca gravar** no EE nem rodar o motor em modo gravar sem o
   "pode gravar" explícito. O histórico 1961–2025 do SAB_V1 nunca é regravado; correções vão para o SAB_V2 (paralelo).
4. Não contornar sites que bloqueiam acesso (ex.: INMET). Google Drive do responsável: só ler; alterar só se ele pedir.
5. **Toda regra de decisão é fixada antes de rodar** (protocolo + emendas datadas antes de olhar os dados). Teste
   sintético antes dos dados reais. Sempre o **período mais longo** disponível.
6. Nomes das variáveis sempre os do dicionário do SAB (precipitação, temperatura máxima/mínima do ar, umidade relativa
   do ar, velocidade do vento a 2 m, radiação solar, déficit de pressão de vapor, evapotranspiração de referência,
   evapotranspiração real, umidade volumétrica do solo...), nunca "chuva", "Tmax", "ET".
6b. Em qualquer número mostrado ao público ou ao responsável: **sempre o valor (mm, °C...) junto com a diferença
   (%, °C)**, nunca só a porcentagem (pedido do responsável, 30/11/2026).
7. GitHub: só `gh api` (REST). Disparar a fila:
   `gh api -X POST repos/adaojunior0909-85/sab-pedidos/actions/workflows/rotina_conferencia.yml/dispatches -f ref=validacoes-2 -f "inputs[so]=<tarefas separadas por vírgula>"`
   O `rotina_conferencia.yml` pode estar desligado no GitHub (estava em 24/12/2026: `disabled_manually`). Confira antes com
   `gh api repos/adaojunior0909-85/sab-pedidos/actions/workflows/rotina_conferencia.yml --jq .state`; religar pede o "pode" do responsável.
8. Uma conversa por vez mexendo no repositório.
9. Sempre que precisar de uma ação, decisão ou autorização do responsável, termine a resposta com o texto pronto para ele copiar, em bloco de código (uma opção por bloco). Ao terminar um trabalho, ofereça também, pronto, o comando de encerramento (gravar a passagem). O responsável não deve precisar escrever nem conferir comandos por conta própria. Toda decisão gravada em protocolo vai também, no mesmo commit, para o topo do `registro/SAB_V2_DECISOES.md`. O texto pronto nunca traz valor de exemplo: quando houver opções, um bloco por opção, a recomendada primeiro, conferida contra as decisões já gravadas. Coerência (decidida em 13/12/2026): o primeiro bloco de código, o recomendado, é sempre o item que o texto da própria resposta recomenda como próximo; nunca outro item por ser mais barato ou mais rápido. Se outro critério pesar (custo, tempo, limite de uso), diga-o no texto e ofereça esse item em bloco separado, rotulado "alternativa, não recomendado". Antes de oferecer um texto de 'pode' que dispare a fila, grave, rode quadro final ou altere o registro de resultados, delegue a proposta ao subagente decisor-sab, que confere contra as decisões em vigor (seção DECISÃO EM VIGOR do registro/SAB_V2_DECISOES.md) e a ordem das dependências. Um 'pode' por ação, na ordem certa, nunca várias ações num bloco só. **Exceção (decidida em 13/12/2026, commit 3986b362):** decisões só de texto, que não mudam regra, margem ou classe, não rodam a fila, não gravam no Earth Engine e já estão cobertas por decisão em vigor, podem ser juntadas num único 'pode', com cada item listado pelo nome, nunca como "tudo" ou "na ordem"; o que muda regra, roda a fila ou grava segue com um 'pode' por ação. O que contrariar decisão em vigor não entra no texto pronto; é apontado como conflito. Mostre ao responsável a seção 'Conferência das fontes' do decisor-sab completa, sem resumir. Todo código que implemente protocolo, emenda ou regra de decisão (pesquisa/sab_v2/*, quadros, gatilhos da fila) passa, antes do commit, pela revisão do decisor-sab: ele compara o código item por item com o texto do protocolo e marca ✅ ou ❌. Com algum ❌, não faz commit; mostra ao responsável.
10. Antes de abrir PR, liste os PRs abertos (gh api repos/adaojunior0909-85/sab-pedidos/pulls?state=open); se outro mexe no mesmo arquivo, avise o responsável e espere ele juntar. Depois de abrir, confira pelo gh api o número de commits e de arquivos do PR e informe; se for maior que o da mudança, feche o PR e refaça.
11. Depois de qualquer commit, push ou PR, confirme no GitHub (git fetch e git show) que a mudança está lá, nos ramos certos, e diga o que conferiu. Nunca diga 'feito' sem conferir.
12. No início de toda conversa, o gancho SessionStart injeta o ESTADO DO SAB GERADO POR PROGRAMA. O resumo inicial e qualquer afirmação sobre estado de tarefa usam só esses fatos, ou o fila_estado e o LOG conferidos na hora; nunca o painel ou as passagens sozinhos. Antes de mostrar o resumo inicial ou uma lista de pendências, o decisor-sab confere cada item contra os fatos do programa e as decisões em vigor e marca ✅ ou ❌; com ❌, corrija antes de mostrar. Se o programa avisar que falhou, diga isso ao responsável.

## Como a fila funciona (`rotinas/conferencia/fila.py`, workflow `rotina_conferencia.yml`)
- Cada tarefa tem `id`, `cmd`, `min`, `parcial` (código 3 = continua na próxima rodada), `depois_de`, `so_disparo`
  (dados grandes: só roda disparada pelo nome). Com `inputs[so]`, a cadeia se redispara sozinha até acabar.
- Estado: `rotinas/conferencia/fila_estado_<so>.json`; **a leitura junta todos os arquivos** (o da cadeia por último).
  Para rodar de novo uma tarefa "falhou" ou "ok": gravar `{"situacao": "pendente", "tentativas": 0}` **no arquivo da
  cadeia** que vai rodá-la (apagar a entrada não basta).
- Dados grandes ficam em `grandes/` e sobem como artefato `grandes-<run>`; a rodada seguinte junta todos os artefatos
  (`d17_pixels.restaurar`). O contêiner da conversa **não** consegue baixar artefatos: rode as análises na fila.
- LOG de cada tarefa: `rotinas/conferencia/logs/<id>.txt`; resultados em `pesquisa/resultados_*`.

## Dados do Drive do responsável (só leitura, pela pasta "SAB INMET", compartilhada por link)
- **Todas as fontes, links, passo a passo dos downloads e o que trocar se um link mudar:** `registro/FONTES_E_DOWNLOADS.md`
  (leia antes de procurar qualquer dado).
- "BDMEP conv.zip" (626 estações convencionais do INMET, diário 1961–2026): id `1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA`,
  baixa com `curl -L "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`.
- ZIPs anuais das automáticas (2000–2026) e "BDMEP.zip" na mesma pasta (ids pelo conector do Drive).

## Protocolos (pesquisa/PROTOCOLO_D*.md)
**O responsável decide pelo quadro de evidências (D35), não por réguas de passar ou não passar (desde 01/12/2026).** O que está decidido e pendente hoje:
`.claude/hooks/estado_sab.py` e topo do `registro/SAB_V2_DECISOES.md`; cada regra no seu `pesquisa/PROTOCOLO_D*.md`, resultados em `pesquisa/resultados_*`.
Lista antiga por protocolo (30/11 a 06/12/2026), na íntegra: `registro/CLAUDE_MD_HISTORICO.md`, "Seção Protocolos" (histórico, não é o estado de hoje).

## Página de pedido: capa com mapas (aprovada pelo responsável em 30/11/2026)
Modelo: `entrega/base_07/automacao_email/apps_script/Formulario_modelo.html`; `python3 montar_pagina_pedido.py` gera o `Formulario.html` para colar no Apps
Script; testes na mesma pasta (`teste_*_gs.js` e `teste_capa.py`). Mapas: `pesquisa/capa_mapa.py` (normal) e `capa_anomalia.py` (atual; este roda todo dia, 17h37, `rotina_capa.yml`).
Desenho, períodos, regras da anomalia e checagens, na íntegra: `registro/CLAUDE_MD_HISTORICO.md`, "Seção Página de pedido".

## O que está no ar (o responsável implanta colando no Apps Script)
- Página de pedido: `Codigo.gs` 2026.12.24, colado pelo responsável em 24/12/2026 (nomes das variáveis pelo dicionário do SAB; os antigos continuam aceitos).
  O `Formulario.html` da capa nova está pronto no link (`registro/LINKS.md`); confirmar com o responsável
  se ele já colou e implantou a versão nova.
- Tarefas agendadas da conversa antiga (conta anterior), já só de leitura: vigia diária às 19h43. A do D8 está
  encerrada (sem decisão, nº 395) e a do CEMADEN, cumprida (nº 418). Antes de criar as da conversa nova, perguntar ao responsável se apaga as antigas (regra 8).
- Painel: a versão mais nova no repositório é a 2026.12.6 (`entrega/base_07/06_painel_sab_2026_12_6_PRONTO.js`); confirmar com o
  responsável qual está publicada no Earth Engine. **[Nota de 26/12/2026 (nº 478): a versão mais nova é a 2026.12.7 (`entrega/base_07/06_painel_sab_2026_12_7_PRONTO.js`); falta o responsável colar no Earth Engine.]**
- Como o responsável implanta: abrir o link raw → Ctrl+F5 → Ctrl+A, Ctrl+C → Apps Script → arquivo → Ctrl+A,
  Ctrl+V → Salvar → Implantar → Gerenciar implantações → lápis → Nova versão → Implantar.

## Automação (roda sozinha no GitHub, sem conversa do Claude)
- `rotina_encadear.yml` (a cada 3 h): atualiza `registro/PAINEL_FILA.md` (estado de cada cadeia e última linha do
  LOG). O painel pode estar atrasado: o estado de uma tarefa se afirma pelo `.claude/hooks/estado_sab.py` ou pelo fila_estado e o
  LOG conferidos na hora, nunca só pelo painel (regra 12). Também dispara as análises seguintes de `rotinas/conferencia/encadeamento.json`
  quando as anteriores terminam, mas **só as que têm `"autorizado"` com a data do "pode" do responsável** (regra 0).
  Sem isso, o painel mostra "esperando autorização" e nada é disparado.
- `rotina_capa.yml` (17h37), `rotina_previsao.yml` (16h13), `rotina_gravacao.yml` (segunda), `rotina_roni.yml` (dia 11),
  `rotina_k26.yml` (dia 15), `piloto_temperatura.yml` (dias 3 e 17) e o motor da noite (sab-motor).

## Tarefas agendadas do Claude (ficam presas à conversa que as criou)
Uma conversa nova **não herda** os agendamentos. Com autorização do responsável (regra 0), crie as de
`registro/TAREFAS_AGENDADAS.md` (nomes, horários e textos exatos): vigia diária às 19h43. As do D8 (encerrada, nº 395) e do CEMADEN
(cumprida, nº 418) não se recriam. Todas só leem e relatam. A conferência a cada 3 h não é
mais necessária: a `rotina_encadear.yml` faz isso no GitHub.

## Skills
Existe a skill "sab", para o chat normal (fora do Claude Code): ela faz lá o papel dos ganchos e do decisor-sab. Em conflito, vale este arquivo.
No Claude Code não é preciso instalar nada: as outras skills usadas (design de páginas, gráficos) já vêm no Claude.
O que garante a continuidade é este arquivo + o `registro/`. Ao terminar um trabalho **autorizado**: commit, push no
`validacoes-2` e atualizar `registro/CONTINUAR_AQUI.md` e `registro/ANDAMENTO.md`.
