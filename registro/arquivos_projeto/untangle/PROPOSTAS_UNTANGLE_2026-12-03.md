# Desembaraçar o sab-pedidos: propostas (skill untangle-codebase)

3/12/2026, Brasília. Repositório `adaojunior0909-85/sab-pedidos`, branch `validacoes-2`, commit `2788c0f`. O `sab-motor`
foi olhado só onde se liga ao sab-pedidos.

**Nada foi alterado.** Este arquivo é só a lista de propostas. Cada item precisa do seu "pode" antes de virar código.
Extras escolhidos: **comentários e testes**.

## O que foi olhado

- 268 arquivos .py e 34 .js no repositório. **Código vivo** (rodado pelos workflows, pela fila ou importado): 136 .py
  fora de `entrega/`, mais 18 workflows. `entrega/` tem 349 arquivos, quase todos cópias versionadas (pacote do zip).
- Evidência do Git (últimos 684 commits): `rotinas/conferencia/fila.py` mudou **62 vezes**, muito mais que qualquer
  outro código (o 2º, `pesquisa/capa_anomalia.py`, mudou 10). É ali que está a maior alavanca.
- Testes offline rodados aqui, sem Earth Engine: `teste_sab_pedido.py`, `teste_sab_xlsx.py` e `fumaca_sab_pedido.py`
  **passaram todos**. Nada foi rodado na fila nem no Earth Engine.

## Correções propostas (cada uma acima dos problemas que resolve)

### P1. Separar o catálogo de tarefas do motor da fila, com um estado por tarefa
O `fila.py` mistura o motor da fila com a lista de ~70 tarefas de pesquisa. Toda tarefa nova edita o motor. O estado
fica em arquivos com o nome da cadeia (`fila_estado_<ids juntados>.json`), e três programas precisam saber decifrar
esse nome. Proposta:
- `rotinas/conferencia/tarefas.json` (ou um `.py` só com dados) com as tarefas. O `fila.py` fica só com o motor.
- Estado **um arquivo por tarefa** (`fila_estado/<id>.json`), do mesmo jeito que `rotinas/estado/<rotina>.json` já
  faz. Cada cadeia passa a ser uma lista explícita de ids gravada no próprio estado, e não um nome de arquivo.
- Regras de horário e de pré-condição viram um campo genérico da tarefa (`janela`, `exige`), sem `if` por tipo.
- Os passos "depois do pull" (refazer painel, refazer VEREDITOS) viram uma lista declarada pela tarefa.

Problemas que resolve:
- `rotinas/conferencia/fila.py:43-348` tem a lista inteira de tarefas dentro do motor. Por isso o arquivo mudou 62 vezes.
- `fila.py:358` monta o nome do arquivo de estado juntando os ids com `_`. `encadear.py:107` refaz a mesma conta
  trocando `,` por `_`. São duas cópias da mesma convenção, e nada liga uma à outra (ligação escondida).
- `encadear.py:38` (`tarefas_da_cadeia`) adivinha quais tarefas são de uma cadeia procurando pedaços do nome do
  arquivo. Uma tarefa cujo id é prefixo de outro pode casar errado.
- `fila.py:361` (`ler`) junta todos os arquivos de estado. `fila.py:390` (`situacao_dep`) e `fila.py:379` (`_quando`)
  existem só para descobrir qual cópia é a mais nova, e `_quando` fixa o ano em `2026/`, o que quebra na virada do ano.
- `fila.py:371` (`gravar`) filtra tarefas de outras cadeias. É remendo da auditoria, item 13.
- A regra "para rodar de novo, gravar `pendente` **no arquivo da cadeia que vai rodá-la**; apagar não basta" (CLAUDE.md
  e `fila.py:355`) é uma convenção que quem chama precisa saber de cor.
- `fila.py:484-494` traz um caso especial da K26 dentro de `pode()`: janela 11h/7h até 22h50, motor de hoje e motor V1.7.
- `fila.py:496` (`minutos_ate_janela_k26`) repete a mesma janela.
- `fila.py:455-458` (`subir`) traz um caso especial da cascata: se existir `resultados_cascata`, refaz `VEREDITOS.md`.
- Nomes como `fila_estado_cascata_e0_asset_..._cascata_e5_testes.json` com 240 caracteres. Há 50 arquivos de estado
  soltos em `rotinas/conferencia/`.

> **Só depois que a cascata E5 e a sequência pós-E5 terminarem.** Mexer no estado com cadeias rodando quebraria as
> cadeias. A troca precisa de um passo que converta os arquivos atuais sem perder nenhuma situação.

### P2. Um módulo `sab_comum` com a definição do SAB (grade, assets, bandas, fatores, Earth Engine)
Hoje o `sab_pedido.py` (a rotina dos pedidos por e-mail) é, na prática, a biblioteca de constantes de todo o
repositório. Outros scripts de pesquisa fazem esse papel por efeito colateral.
- Criar `sab_comum.py` com: `PROJETO`, `SAB`, `CRS`, `TRANSFORM`, bandas, dicionário, regiões, **fatores da V1.8**,
  `iniciar_ee()` e as funções físicas (`radiacao_topo`, `correcao_mes`, `vpd`). Pedidos, pesquisa e rotinas importam
  dali. O `sab_pedido.py` fica só com o que é do pedido.

Problemas que resolve:
- 30 scripts de pesquisa e de rotinas fazem `import sab_pedido as sp` para pegar `TRANSFORM` (70 usos), `SAB` (49),
  `CRS` (37) e `PROJETO` (17). O código estável (a grade) mora dentro do código mais volátil (a rotina de e-mail), que é
  a direção errada de dependência.
- Pesquisa usa funções privadas do pedido: `sp._correcao_mes` (11 usos), `sp._redutor_media` (8), `sp._radiacao_topo`
  (7). Qualquer mudança interna no pedido quebra a pesquisa (ligação desnecessária).
- 10 scripts importam `escoamento_camels` ou `validar_2026_independente` só porque eles ligam o Earth Engine ao serem
  importados. Os próprios comentários dizem "(inicializa o Earth Engine; padronizar)".
- `clima-492922` está escrito à mão em 13 arquivos. O `TRANSFORM` da grade (`0.09999847...`) está em 10. Há 4 formas
  diferentes de `ee.Initialize(project=...)`.
- Os fatores da V1.8 estão em duas cópias com formatos diferentes: `pesquisa/cascata/sim.py:39-40`
  (`{'Norte': 0.941}`, `{'Nordeste': 0.825}`) e `pesquisa/d26_bordas.py:22-23` (listas por índice de região).
- `fila.py:542` (`motor_v17_pronto`) importa o `sab_pedido` inteiro só para ter `PROJETO` e `SAB`.

### P3. Uma só rotina para restaurar os dados grandes (artefatos `grandes-*`)
- Criar uma função única, `grandes.restaurar(pastas, exigidos)`, com caminho por parâmetro e sem variável global, a
  partir da versão mais completa (`pesquisa/cascata/testes.py:190`). Todos os scripts chamam essa função.

Problemas que resolve:
- 6 versões de `restaurar()`: `chuva/d17_pixels.py:41`, `chuva/d17_analise.py:301`, `solo/d13_etapaB.py:25`,
  `solo/d15_analise.py:28`, `d10/d10_etapa2.py:85` (reimplementa a baixa, com tentativas próprias) e
  `cascata/testes.py:190`.
- `solo/d13_etapaB.py:25-30` sobrescreve a global `d17_pixels.GRANDES` de outro módulo antes de chamar. Mudar o
  `d17_pixels` quebra o D13 sem aviso (ligação escondida).
- Cada uma testa "estou no GitHub?" de um jeito: `NO_GITHUB`, `GITHUB_ACTIONS == 'true'` ou `!= 'true'`.

### P4. O painel do Earth Engine e o `sab_pedido.py` devem ler a mesma especificação
O `sab_pedido.py` reimplementa em Python partes do painel em JavaScript. Os comentários são a única ligação.
- Proposta mínima: um arquivo de especificação (`spec_sab.json`) com limites, escalas, bandas e dicionário, que o painel
  e o Python leem. As fórmulas (correção do mês, Ra) ficam com um teste de equivalência que roda os dois com o mesmo
  pixel sintético.
- Problemas: `sab_pedido.py:93-95` ("CFG.escalaArea do painel", "CFG.escalaPonto", "CFG.limitePontosGrade"),
  `sab_pedido.py:988` ("montarCorrecaoMes do painel"), `sab_pedido.py:1068` ("radiacaoTopo do painel 2026.11.5"),
  `sab_pedido.py:110` ("dicionario_regioes do painel"). Se o painel mudar, nada avisa o Python.

> Esta é a mais cara e mexe no painel. Pode ficar para depois de P1 a P3.

### P5. Versões antigas saem da árvore e ficam só no Git (tags)
- Uma versão por arquivo na árvore. As anteriores ficam em tags do Git (`painel-2026.12.2`, `motor-v1.6`...). O
  `montar_entrega.sh` busca a versão pela tag quando precisar montar o zip.
- O par SIMULAÇÃO/GRAVAÇÃO do motor fica **no sab-motor** como um único arquivo com `SIMULAR` vindo do modo.
  **Atenção:** isso mexe na trava do SHA-256 do `rodar_motor.py`, então só com a sua decisão explícita, e por PR no
  sab-motor.

Problemas que resolve (sobras):
- `entrega/base_07/` tem 13 versões do painel (`06_painel_sab_2026_10_4.js` até `2026_12_3`), cada uma com uma cópia
  `_PRONTO` (cerca de 3.700 linhas cada).
- 15 grupos de arquivos byte a byte idênticos (ex.: `rotinas/k26/K26_auditoria_final.py` =
  `entrega/base_07/validacoes/K26_auditoria_final.py`; `rotinas/roni/02_auditoria_roni_cpc.py` =
  `entrega/base_07/02_auditoria_roni_cpc.py`; motor v1.5/v1.6/v1.7 em duas pastas e também em `pesquisa/motor/`).
- `pesquisa/k26/K26_v1_8.py`, `_v1_9.py` e `_v1_10.py` não são chamados por nada. Copiam `vpd_ee`, `regiao_para_pid`,
  `razao_e_vies`, `permutacao` e `outliers_tukey` da versão viva.
- sab-motor: `05a_..._SIMULACAO.py` e `05b_..._GRAVACAO.py` diferem **só** em 2 linhas (`SIMULAR = True/False` e o
  cabeçalho), em 3 versões (6 arquivos de cerca de 2.300 linhas).

### P6. Um workflow reutilizável para "Python + credencial do Earth Engine + commit"
- Criar `.github/workflows/_base_python_ee.yml` (workflow `workflow_call`) com checkout, setup-python, credencial e
  commit com tentativas. Os outros passam a chamá-lo.
- Problemas: 18 workflows repetem `checkout` + `setup-python`, e 17 repetem o passo de montar `EE_CREDENCIAL`. O
  `pesquisa_k26.yml:43` roda `pesquisa/${SCRIPT_K26:-testar_mascara_h.py}`, com um script padrão para um caso só.

> Mexe nos workflows. **Só depois da cascata**, e com o seu "pode".

### Possíveis sobras (para você confirmar; podem ser registro da pesquisa)
Estes scripts não são chamados pela fila, por workflow nem por outro script. Podem ser experimentos encerrados, cujo
código serve de registro do que gerou os resultados. Proposta: **não apagar**; mover para `pesquisa/encerrados/` com
uma linha no `LEIA.md` dizendo qual resultado cada um gerou.
`auditoria_a7_cadeia.py`, `auditoria_decisao.py`, `capa_checar_ana.py`, `comparar_rodadas.py`, `decisiva_d2.py`,
`decisiva_d6_vc.py`, `decisiva_d7.py`, `fase2_m1_c3r.py`, `fase2_m5.py`, `validar_fase2.py`,
`conferencias/escoamento_acima_precipitacao.py`, `d10/d10_inmet_dados.py`, `escoamento/preparar_camels_d12.py`,
`escoamento/preparar_vazao_historica.py`. Os `*_teste_sintetico.py` **ficam** (regra 5 do CLAUDE.md).

## Casos especiais encontrados (medida de quanto falta)
No código vivo, fora de `entrega/`, há: 57 `except` largos, 12 deles que engolem o erro (`pass`, `continue` ou
`return None`), 59 `time.sleep` e 76 laços de tentativa. P1 tira os da fila: a K26, a cascata, `_quando`, `gravar` e
`situacao_dep`. P3 tira as tentativas próprias do `d10_etapa2`. Os que ficam têm motivo externo, como a API do GitHub,
o Earth Engine e o push concorrente, e devem ficar.

## Comentários (extra escolhido)
- **Remover:** os comentários-histórico datados que só contam o que o código fazia antes, por exemplo
  `fila.py:372` "[02/12, auditoria item 13] ... (antes copiava todas, e o painel mostrava...)" e
  `fila.py:445` "[01/12] trazido da main (29/11)". São 81 marcas `[dd/mm]` no código vivo e 32 `[2026.mm.dd]` no
  `sab_pedido.py`. O histórico já está no Git e no `registro/`. Onde a marca explica uma decisão do protocolo, ela vira
  uma frase sem data.
- **Manter:** os que falam de algo fora do código, por exemplo `fila.py:414` ("o GitHub recusa o push se um arquivo
  passar de 100 MB"), `sab_pedido.py:102` (o Brasil inteiro estourou a memória do EE), `sab_pedido.py:1163` (o EE
  grava 'mean' com uma banda só).
- **Somem com a correção:** os que apontam para a cópia no painel ("CFG.escalaArea do painel" e outros) somem com P4.
  O "(inicializa o Earth Engine; padronizar)" some com P2.

## Testes (extra escolhido, fazer por último)
- **Falta teste onde mais muda:** o `fila.py` (62 mudanças) não tem nenhum teste. Antes de P1, escrever testes de
  comportamento da fila (dependência, parcial com código 3, tentativas, `so_disparo`, cadeia) com tarefas falsas, para
  servir de rede de segurança. **Proposta prioritária.**
- **Amarrado a detalhes internos:** `testes/teste_sab_pedido.py:274-285` troca o `sp._ee` privado e confere
  `sp._redutor_media(...).saidas`. Reescrever para conferir o comportamento: com uma variável só, a coluna sai com o
  nome da banda e não vazia.
- **Fumaça fora do CI:** `testes/fumaca_sab_pedido.py` diz "o GitHub Actions não roda este arquivo". Ela passa aqui em
  segundos, sem Earth Engine. Proposta: rodar no `pedido_sab.yml` junto com os outros testes.
- **Cópias de testes:** `testes/teste_sab_xlsx.py` e `testes/fumaca_sab_pedido.py` estão duplicados em
  `entrega/extras/09_Versoes_anteriores/...`. Saem com P5.
- Não achei teste que não possa falhar nem teste desligado no código vivo.

## Ordem sugerida
1. Testes de comportamento da fila (só arquivos novos, nada muda no que roda).
2. P2 e P3 (pesquisa e pedido; não mexem na fila nem nos workflows).
3. **Depois da cascata e do pós-E5:** P1, depois P6.
4. P5 e P4, cada um com decisão sua à parte (P5 mexe no sab-motor e na trava do SHA).
5. Comentários e o restante dos testes.

Cada passo vai num branch próprio com PR para você revisar, com o registro em `registro/AUDITORIA_PROJETO.md`.
