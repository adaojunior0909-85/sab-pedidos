# Passagem de 15/12/2026, TARDE e NOITE (até 16/12 ~00h05 de Brasília): LEIA ESTE ARQUIVO, depois `PASSAGEM_2026-12-15_MANHA.md` (só o que continua valendo)
Só texto. Nada rodou na fila por pedido desta conversa além da guarda dos membros (item 3), nada foi gravado no Earth Engine, nenhum código mudou. **A emenda 3 do D39 e a emenda dos limites do §3 do D39 continuam rascunho; nenhuma foi gravada no protocolo.** Antes de citar o estado de qualquer tarefa, rode `python3 .claude/hooks/estado_sab.py` e confira o `fila_estado` e o LOG (regra 12 do CLAUDE.md). Horas em Brasília (UTC−3), com a hora UTC entre parênteses onde ajuda.

Autorização desta passagem (responsável, 16/12/2026, ~00h02 de Brasília (03:02:38 UTC)), item (2) do "pode": "gravar a passagem de hoje em registro/PASSAGEM_2026-12-15_TARDE.md, sem sobrescrever outra, com o resumo da auditoria, os commits de hoje, a guarda do ECMWF de 14/12 (rodada 49629151428: GEFS guardado, ECMWF encerrado pelo limite de 330 min com 77 erros 503, nada guardado) e a lista do que falta, e pôr no diário a linha do "Disparar" das 16h35 e a deste "pode". Nada grava no protocolo, roda ou vai ao Earth Engine." O texto inteiro do "pode" está na linha nº 130 da Parte 2 do `registro/DIARIO_SAB.md`.

## 1. Estado em 16/12/2026, ~00h04 de Brasília (`estado_sab.py`, 03:04 UTC)
- `validacoes-2` em `5ee9fcaf` (troca do texto da 4d-1, B-1) antes do commit desta passagem.
- **Fila:** nada rodando, nada falhou. Pendentes desde 04/12, sem tentativa: `d23b_refazer`, `k16`, `resolucao_modis`. Últimos `ok`: `d39_teste_b9` (14/12 15h42) e `d39_cota_ee` (14/12 06h12), horas da fila.
- Existe outra passagem de 15/12: a `PASSAGEM_2026-12-15_MANHA.md` (commit `e036e8a9`). Esta não a substitui.

## 2. Resumo da auditoria de 15/12 (~13h de Brasília)
O relatório inteiro é o `AUDITORIA_DECISOES_2026-12-15.md`, entregue nesta conversa como arquivo da tarefa; **não está no repositório**. [nota de 24/12/2026, nº 431: conferido de novo: segue fora do repositório e do histórico do git.]
1. Nenhuma decisão em vigor contradiz outra; os conflitos antigos (Sul, rota dos downloads, ISD × GHCNh, objetivo do V2, K1 × trava) estão resolvidos e anotados.
2. 10 pontos de texto defasado ou rastro incompleto, nenhum com ❌ e nenhum mudando decisão: (3.1) a lista "Pendentes (06/12)" do CLAUDE.md (nota posta em `ab570399`); (3.2) `AUDITORIA_PROJETO.md` parado em 12/12 01h34 (nota em `7b83f409`); (3.3) 112 commits de 12/12 fora do diário (notas em `ca5ccfd6` e `7b83f409`); (3.4) emendas 8 e 10 do D38 (`88522e08`); (3.5) confirmação 1a e o conflito do Sul (`2079e0da`); (3.6) B9 e o tipo do escoamento (`785554cb`); (3.7) horas do diário em UTC (já corrigido em `1eb438e5`); (3.8) `cookies.txt` das torres LBA no Drive; (3.9) 5 rodadas presas na fila; (3.10) rodada dos membros cancelada em 15/12.
3. O que segura a gravação do SAB_V2 é o D39 (grade própria): as duas emendas seguem rascunho, o teste sintético e o código não existem e a etapa 1 da R1 não começou.

## 3. Guarda dos membros de 14/12 (o "Disparar" de ~16h35)
- O responsável respondeu "Disparar" (~16h35) ao pedido de buscar de novo a emissão de 14/12 do ECMWF, que a rodada `49482896288` não guardou (dezenas de HTTP 503 do bucket do ECMWF entre 07h11 e 12h19 UTC; limite de 330 min). Foi criada a rodada **`49629151428`** da `rotina_membros_v2.yml` (15/12 19:35:53 UTC, na `main`).
- **GEFS:** o job `guarda (gefs)` terminou com sucesso em 38 s e registrou "2026-12-14_gefs.npz já guardado" e "Nada novo para subir.": o GEFS de 14/12 já estava guardado (linha 2026-12-14 do `rotinas/resultados/previsao_v2/MEMBROS_gefs.md`: 31 membros, 64 janelas, 0 faltando).
- **ECMWF:** o job `guarda (ecmwf)` foi **cancelado pelo limite de 330 min** (16/12 01:06:14 UTC), no passo de baixar e guardar nas células das estações, no prazo de 324 h de 360 h; o log tem **77 avisos "HTTP 503 Service Unavailable"** ("conta como faltando"); o passo de subir disse "Nada novo para subir.". **Nada guardado**: o `MEMBROS_ecmwf.md` segue só com a linha de 2026-12-13 (51 membros, 60 janelas, 6610 / 2478 células, 1122 faltando).
- A rotina diária só tenta hoje e ontem; a emissão de 14/12 do ECMWF só volta com outro disparo manual, com "pode" próprio.

## 4. Commits de 15/12 depois da passagem da manhã (`e036e8a9`), na ordem (hora UTC do git)
- 15h03 a 15h04: `75b0e9d2` IN-8, `b0b554a4` IN-7, `28ef70d1` RG-1, `747b31eb` RG-4 (rascunho dos limites); `1eb438e5` e `9ad5d5d9` (diário, itens 15 e 16 da terceira lista).
- 17h13 a 17h14 (lista de ~13h54): `28b2cbb5` conferência do PDF de Durre et al. (2010); `b1849820` V-1, `7eebf01d` IG-1, `59e70222` AD-1, `b6708d28` DZ-1, `98031ccc` DB-1, `fb59a97a` RK-1, `bf319940` VS-1 (emenda 3); `ae454035` RG-6, `51a6352b` RG-9, `1d4e19dd` RG-11, `ac297b83` RG-14 (limites); `3df5ec8f` opções dos números em aberto; `ca5ccfd6`, `7b83f409`, `88522e08`, `2079e0da`, `785554cb` (notas da auditoria).
- 19h27 a 19h38: `defff350`, `ffb6bd9b`, `3f648f22` (correções de citação no rascunho dos limites); `ab570399` (nota no CLAUDE.md); `d6d6f466` (D39: emenda da resolução da etapa 2 da R1, toda a 0,1°, grade 452 × 391, gravada no protocolo); `2f2df963` (diário).
- 20h04 a 20h46: `8a133939` (nota da conferência do Drive); `012e005a` (condição da escolha 5-a cumprida); `a696cf55` HF-1, `f6b4cd43` LC-1, `617590c9` AR-3, `4d360eef` SE-1, `8b194e56` OS-2; `d0b60f9f` opções VA e RC; `d792f225` VA-1, `e19b371f` RC-1; `1d014c33` nota das sementes.
- 21h44 a 22h36: `0427755e` opções DB; `706f0f6f` DB-3; `f413835a` opções dos 9 pontos.
- 22h49 a 22h50: `4d802873` HG-1, `e8d5099e` SD-1, `4e56f0dd` PS-1, `ab175eb9` NA-1 e FA-1, `78b0b778` IH-1, `29a3f959` GD-1, `53855ef7` OR-2, `db91ee13` VB-1, `79db7e5f` DF-1.
- 23h19: `1c8a4152` opções VZ-1 a VZ-3 em (p).
- 16/12, horas UTC: `ca986336` VZ-1 (02h46); `7f5f3dd0` nota da OR-2 no §5 dos limites (03h00); `5ee9fcaf` troca do texto da 4d-1, B-1 (03h03). Dos robôs: `7574b387`, `7e0a1ea5` (capa) e `f6bf8fe3` (painel da fila).
- Lista inteira: `git log --oneline e036e8a9..` no `validacoes-2`. Cada commit tem linha na Parte 1 do diário, posta no commit seguinte.

## 5. O que falta até a gravação do SAB_V2 (ordem preparada pelo decisor-sab em 16/12 ~02h55 UTC; cada passo com "pode" próprio)
1. **Item C:** nota no `PROTOCOLO_D41_COMPARACAO_MERCADO.md` l.126 (o CHIRPS publica, por mês, a lista das estações usadas; a célula diz "não"), com notas curtas nas l.41, 113 e 138 do D41 e nas l.255 e 368 do rascunho dos limites; muda protocolo, então vai com linha no topo do registro no mesmo commit. Texto preparado pelo decisor-sab (opção C-1 recomendada; C-2 e C-3 alternativas). Precisa vir antes de gravar a emenda dos limites.
2. **Teste sintético** dos limites e da emenda 3 (escolha OR-2: antes de gravar a emenda dos limites).
3. **Gravar a emenda 3 do D39** no protocolo, com as sementes do bootstrap escritas pelo responsável (escolha SE-1).
4. **Gravar a emenda dos limites do §3 do D39**, com a semente da rede guardada e o desvio da ordem do D39 l.229-232 declarado (OR-2).
5. **Código** do D39 (revisão do decisor-sab item por item, regra 9).
6. **Etapa 2 da R1** (aprovar os resultados pelas regras já fixadas).
7. **"pode gravar"** do SAB_V2 (regra 3).
Fora da ordem, do responsável:
- `cookies.txt` das torres LBA: estava na pasta "SAB INMET", subpasta `fluxo`, do Drive (`registro/ESTADO_DOWNLOADS_2026-12-12.md` l.16); o mesmo arquivo pede "apagar o `cookies.txt` no Drive (só o responsável)" (l.16 e l.26); as passagens de 13/12 (MANHA l.36; AUDITORIA l.40) pedem apagar a cópia local; não há registro de que foi apagado. A busca pela conta da UTFPR não o achou, o que não prova que sumiu. Apagar é do responsável, no Drive e no computador.
- 5 rodadas presas desde 04 a 06/12 (`47346430222`, `47451376347`, `47572919382`, `47623172195`, `47708196496`): cancelar deu HTTP 409 ("not been queued yet"), as 5 têm 0 jobs; não foram apagadas (pede "pode" próprio).
- ECMWF de 14/12: outro disparo manual, se quiser, com "pode" próprio (item 3).

## 6. Prazos (da auditoria, §5)
- 21/12: resposta do CEMADEN ao pedido 01217.009278/2026-17.
- ~23 a 26/12: resultado do D8.
- 31/12/2026: trava do SAB_V1.
- 01/01/2027: o SAB fica sem dias novos até o "pode gravar" do V2 (decisão de 15/12); o script diário do V2 não existe.
- 10 e 11/01/2027: vencem artefatos da fila.

## 7. Erros a evitar (desta conversa)
- Um toque numa opção do cartão (ex.: "VZ-1", "B-1") é a escolha, não o "pode" de escrever: pedir o "pode" antes do commit (regra 0).
- `git rev-parse --short HEAD origin/validacoes-2` com dois nomes falha ("Needed a single revision"): conferir um por vez.
- Os robôs (capa e painel) gravam no `validacoes-2` durante a noite: `git fetch` e conferir HEAD = origin antes de cada commit.
- O clone é raso: o `git log` de um arquivo pode apontar o commit raiz do clone (`75b0e9d2`) e não o commit real; conferir pelo log da rodada no GitHub.
