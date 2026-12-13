# Passagem de 13/12/2026 (madrugada, ~02h50 de Brasília): para continuar em outra conta

Escrita porque o limite semanal do responsável chegou a 96%. **Só texto.** Nada roda, nada grava, nenhuma regra, margem ou classe muda. Autorização: "salve tudo no GitHub mas com auditoria para que nada se perca e que possa ser continuado em uma outra conta" (13/12). Não passou pelo decisor-sab (pouco limite); o que está aqui foi conferido na hora pelo git, pelo `gh api` e pelo `estado_sab.py`, ou está marcado como não conferido.

## 0. Como retomar (conta nova)
1. `git fetch origin validacoes-2 && git checkout validacoes-2`; ler o `CLAUDE.md`, o topo do `registro/SAB_V2_DECISOES.md` e esta passagem. O hook `estado_sab.py` dá o estado de tarefas.
2. **Regra de trabalho que o responsável exige (13/12):** uma ação por mensagem; cada "pode" cita o arquivo e a ação e termina com "só isso; não vale para outros itens"; nunca "na ordem", "tudo" nem "de forma automática"; mostrar a decisão em uma pergunta com o que muda e o que bloqueia; a opção **RECOMENDADO** sempre primeiro, uma por bloco de código, sem valores de exemplo.
3. Esta conta tinha acesso de leitura ao `sab-previsoes` (privado) por `add_repo` autorizado em 13/12. Numa conta nova, pedir de novo (só leitura).

## 1. O que foi feito em 13/12 (todos no `validacoes-2`, conferidos com git fetch + git show)
- **Lista dos "pode" amplos: toda confirmada, uma a uma, com "pode" próprio:** R1 `bfa8d32c`, B10 (R2) `17d6d927`, 1a `06bc984e`, 1b `663ba47e`, 1c `a09ca2b6`, 2a `0c4462d8`, 2b `cf5db178`, 2c `34b4c390`, 2d `86918cd7`, 3a `7b0ea7b9`, 3b `6af9efbb`, 3c `990d5b06`, 3d `f33a9dba`, 4a `f751db16`, 4b `cc829eae`, 4c `71d50ad2`, 4d `873846a5`. Nenhuma foi reaberta. Cada uma tem entrada no topo do `registro/SAB_V2_DECISOES.md` e marca na lista PENDENTE. **Nenhuma aprova item da etapa 1** (fase 2 do D38, D39 fase 1, B8, M7reg: cada um ainda precisa de "pode").
- **Conferência semanal da gravação (`3f85ad40`):** o registro dizia que falharia em ~22/12/2026 e que não estava corrigida. **Estava errado:** o PR #51 (commit `896c7168`, só na `main`) já corrigiu; os mesmos arquivos entraram no `validacoes-2` por `0669d492` (idênticos, conferido byte a byte); teste ok; simulação sem problema em 22/12, 28/12 e 04/01/2027; só o ERA5 com mais de 10 dias de atraso falha, desde 11/01/2027. Corrigidas 7 linhas (5 no `SAB_V2_DECISOES.md`, 2 na `REGRA_ANO_CORRENTE_SAB_V2.md`). **Não vale mais** qualquer texto dizendo "falha em 22/12" ou "exige PR antes de 28/12".
- Antes, ainda em 13/12: quadro das 20 variáveis (`13d92311`, lacuna 8 `7332740b`), três pendências do responsável (`eb5c5be6`), notas de substituição no `CLAUDE.md` (`a230d317`), conflito do Sul (`279e7be5`), lista dos "pode" amplos (`3313a84c`), limpeza do registro (`8f9d9536`), cópia do PR #51 (`0669d492`), cabeçalho do `rotina_gravacao.yml` (`ed7702d5`), diferenças main × validacoes-2 (`1886253d`).

## 2. Estado em 13/12 ~02h45 de Brasília (05h45 UTC), só leitura
- **estado_sab:** nada rodando, nada falhou. Pendentes sem disparo desde 04/12: `d23b_refazer`, `k16`, `resolucao_modis` (ninguém decidiu disparar ou largar).
- **Motor (sab-motor):** `Motor SAB (gravar)` id 49066118125, disparada à mão, começou 13/12 01h20, terminou 02h10, `guarda` e `motor` com sucesso. Há também `gravar` disparada à mão em 12/12 01h20 e `reserva do cron` em 12/12 13h47, todas com sucesso. **Não conferido:** gravação em dobro entre a disparada à mão e a reserva do cron (o log do motor não foi aberto).
- **`sab-previsoes` (privado, lido por `gh api`):** release `previsao-v2-2026-12` (criada 12/12 07h49) com 5 arquivos, `2026-12-08.csv.gz` a `2026-12-12.csv.gz` (~28 a 29 MB cada, gravados 12/12 08h53). São as fotografias do K1 nos pontos. **Nenhum arquivo de membros do GEFS/ECMWF ainda.**
- **PRs abertos:** sab-pedidos **#53** (cabeçalho do `rotina_gravacao.yml`; o responsável tem de juntar; o ramo `cabecalho-rotina-gravacao` **não** pode ser apagado); sab-motor **#4** (V1.8 revista, superado; não juntar por engano).

## 3. O que conferir em 13/12 (só leitura; os lembretes agendados estavam presos à conta antiga)
1. **A partir de 07h15:** a rodada `rotina_membros_v2.yml` das 06h23 apareceu na `main`? Há arquivo novo na release `previsao-v2-2026-12`? A primeira emissão só vale depois de conferida pela definição de emissão válida (D42 §11). A contagem das 90 emissões começa em 13/12/2026.
2. **A partir de 17h15:** a cópia V17G de 16h51 (`rotina_previsao_v2.yml`) deu certo? Arquivo `_v17g.csv.gz`, `COLETA_V17G.md`. Se falhar, corrigir antes de ~01h de 14/12. A guarda diária V17G está em `copia_v17g.py`.
3. Gravação em dobro do motor (ver §2).
Gatilhos antigos (conta anterior): `trig_014nyztxMENtgoUr9ypRCq9E` e `trig_01WhHxmQLs3qNRMcwcUy1zNK`. Numa conta nova, criar de novo só com "pode" (regra 0).

## 4. Pendências do responsável (sem recomendação gravada; ele decide)
Umidade do solo 0–100 cm (D13:53 × U.md:251); temperatura do solo e da superfície (D38 §6 linha 161); margem em unidade física das variáveis do ar em 2026 (emenda 4 item 7); conflito do Sul (decisão de 08/12 × D38 §1 de 12/12, P1 2000–2026); vento (emenda 5 §3.3 × escolha 1b); leitura do objetivo de 11/12 21h30; rota dos downloads (emenda 5 × regra 4); GHCNh; ETr ≤ ETo; calibração de 2026 contra o BR-DWGD; itens dos D40, D41 e D42.

## 5. Prazos
- 21/12: conferir a resposta do CEMADEN. ~23 a 26/12: D8. **31/12/2026: trava do SAB_V1** (depois disso não há produto atualizado até o SAB_V2). ~06/01/2027: F1–F3 (24 emissões pelo SAB_V1). **Antes de 10/01/2027:** rodar `rastro_pacotes` (os artefatos `grandes-*` vencem em 30 dias; 3 vencem em 10–11/01/2027), com "pode". 11/01/2027: primeira data em que a conferência semanal falha por ERA5 atrasado. 01/2027: releitura de 2026.
- Sem prazo mas aberto: 29/02/2028 derruba a capa (não corrigido); K1* (código, só leitura no EE, teste sintético, revisão do decisor, adiado); D39 emenda 3 e fase 1; D38 fase 2; D40; B8; M7reg.

## 6. Ações do responsável fora do GitHub
- **Apagar 45 ramos** (o proxy desta sessão bloqueia `gh api -X DELETE`, HTTP 403; não contornar). Manter `main`, `validacoes-2`, `claude/vigilant-newton-7vpy3m`, `claude/gifted-brahmagupta-4wyvci`, `claude/tender-maxwell-6ka6dt` (nos dois repositórios) e `cabecalho-rotina-gravacao`. A lista completa está na conversa de 13/12 e no `registro/ARQUIVOS_DIFERENTES_MAIN_X_VALIDACOES2_2026-12-12.md` (arquivos); dizer "apaguei" para o Claude conferir por `gh api`. A autorização de apagar não está gravada no registro.
- Drive e disco local: apagar `cookies.txt` local em `fluxo`; **não apagar `nasa_power` local** até o Drive mostrar 2063 arquivos / 6,03 GB; as outras pastas locais (ghcnd, ghcnh, sonda, fluxo) já batem com o Drive.
- 5 rodadas presas na fila do GitHub (47346430222, 47451376347, 47572919382, 47623172195, 47708196496): não cancelam (409) nem apagam (403); só o suporte do GitHub.

## 7. Erros a evitar (aprendidos nesta conversa)
- Não afirmar estado sem conferir (afirmei que a conferência semanal falharia em 22/12 sem reler o código; estava errado).
- Texto igual pode aparecer em mais de uma linha do registro (lista PENDENTE × rascunho histórico de 12/12): conferir a linha antes de substituir.
- O commit `896c7168` está só na `main`; `main` e `validacoes-2` divergem por desenho (crons rodam da `main`; a fila, do `validacoes-2`).
- O gancho "commit e push" do Stop repete sempre; só commitar com "pode".
