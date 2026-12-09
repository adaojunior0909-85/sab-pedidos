# Passagem de 09/12/2026, ~13h30 (Brasília): D38 emendas 2 e 3 no código, V1.9 revista destravada

Continua `PASSAGEM_2026-12-09_TARDE.md` (auditoria do D38). Lembrete: o estado de qualquer tarefa vem do gancho SessionStart
(`estado_sab.py`) ou do `fila_estado` e do LOG conferidos na hora, nunca desta passagem sozinha.

## O que foi feito (todo commitado e conferido no GitHub, ramo validacoes-2)
| Commit | O quê | Revisão do decisor-sab |
|---|---|---|
| `c0d31c2d` | `pesquisa/sab_v2/d38.py` segue a emenda 2 (evapotranspiração real: balanço T1/T2/T3 com T4 e T5a do mesmo período; sem T5b; umidade do solo antiga × nova não se juntam; estratos vetados somados; veto do T4/T5a no Brasil → tratamento individual) e a emenda 3 (rótulos "região pequena: segue o clima de cada pixel" e "clima pequeno: segue o Brasil"; nenhuma lista de vetos muda). Teste sintético incluso | todos ✅ |
| `33e505ca` | tarefa `chirps_cobertura` (só leitura no Earth Engine) | — |
| `a8bf8fd2` | `pesquisa/cascata/v19r.py`: pula meses do CHIRPS sem imagens, apaga cache vazio de mês que ganhou imagens, lista no `V19R_REVISAO.md` os meses do CHIRPS no peso das redes; nota técnica no fim da emenda 12 do D35 e no topo do `SAB_V2_DECISOES.md` (nenhuma regra muda) | todos ✅ (após 2 ❌ corrigidos) |
| `ba08daaf` | `v19r_extrair` de volta a pendente (tentativas 0) | — |

## Diagnóstico do `v19r_extrair` (09/12)
Falhou 3 vezes ("extração sem as bandas ['precipitation']"). Causa confirmada por `chirps_cobertura`
(`pesquisa/resultados_cascata/CHIRPS_COBERTURA.md`): o `UCSB-CHG/CHIRPS/DAILY` termina em **31/10/2026** (novembro e dezembro: 0
imagens). As coleções `CHIRPS/V3/DAILY_RNL` e `DAILY_SAT` não existem/sem acesso. O peso das redes passa a usar só jan–out; E0 e V18S
seguem até 30/11.

## O que está rodando (conferir no gancho)
- Rodada `48348184275` (disparada 09/12 ~13h22 Brasília): `so=v19r_baixar,v19r_extrair,v19r_analise,v19r_ensaio,v19r_asset,v19r_conferir`
  (o `v19r_baixar` já estava ok). Resultados saem sozinhos: `V19R_REVISAO.md`, depois `V19R_DECISAO.md`.
- Rodada antiga `48300855063` (início 09/12 ~09h22 Brasília) ainda "em andamento" no passo da fila, sem que se saiba qual tarefa:
  pode haver duas rodadas ao mesmo tempo no Earth Engine (regra de uma exportação por vez). Se `v19r_ensaio` ou `v19r_asset` falharem por
  conflito, essa é a causa provável. Conferir se ela terminou.

## O que falta (ordem certa, sugerida pelo decisor-sab)
1. Fim do D37: `m7reg_asset` (falhou por falta de memória em 08/12, pendente) e `d37_u_pm` (esperando a vez).
2. Só então o `d38_quadro_final`, **à mão, com "pode" próprio** (regra em `SAB_V2_DECISOES.md`: não dispara sozinho). O código já segue as emendas 1, 2 e 3.
3. Quadro único (20 variáveis, valor e diferença) → o responsável decide numa rodada. B1 ("nada a decidir" no registro × "reavaliar" na passagem da tarde) entra aqui.
4. Corrigir no registro os números do P1 e o veto do Norte (emenda 1, item 8 do D38) — precisa de "pode".
5. V1.9 revista: terminar a cadeia `v19r`; a V1.9 original não vale em nenhuma região (V19_DECISAO); **gravar só com "pode gravar"**.
- Observações do decisor-sab, não feitas (opcional, pedem "pode"): a tabela conjunta da evapotranspiração real no D38 não mostra a sensibilidade (margem × 0,5, × 2 e BH) nem o teste de origem de cada estrato vetado.
- Pendentes antigos sem urgência: `d23b_refazer`, `k16`, `resolucao_modis`.

## Decisões do responsável hoje (palavras)
| Quando (aprox., Brasília) | Palavras | O que virou |
|---|---|---|
| 11h | "Pode corrigir pesquisa/sab_v2/d38.py ... leitura do item 3 ... com teste sintético antes ... Sem rodar o d38_quadro_final" | commit `c0d31c2d` |
| 11h | "Pode corrigir ... (estratos_pequenos e a legenda) ... sem mudar nenhuma lista de vetos" | commit `c0d31c2d` |
| 13h | "Pode escrever e disparar uma tarefa só de leitura que liste a última data e o número de imagens por mês do ... CHIRPS/DAILY em 2026" | `33e505ca` + rodada |
| 13h | "Pode corrigir o v19r_extrair para pular os meses sem imagens do CHIRPS ..." e depois "Pode corrigir ... além do que já está feito ... com a mesma nota técnica" | `a8bf8fd2` |
| 13h20 | "Pode marcar o v19r_extrair como pendente ... e disparar ... a mesma cadeia" | `ba08daaf` + rodada `48348184275` |

## Texto pronto para o responsável (um "pode" por ação)
Nada pendente de "pode" agora. O próximo "pode" provável, depois que a cadeia v19r terminar, é pedir a leitura do `V19R_DECISAO.md`
(só leitura); depois, o `d38_quadro_final`, só quando `m7reg_asset` e `d37_u_pm` terminarem.

## Conta/conversa nova
- Uma conversa nova **não herda** as tarefas agendadas; pergunte antes de criar (regra 8 e `TAREFAS_AGENDADAS.md`). A conta nova precisa de
  GitHub conectado ao `sab-pedidos` e `sab-motor`. O CLAUDE.md da `main` é só um ponteiro para o `validacoes-2`.
- Subagentes `decisor-sab` ficam em `.claude/agents` (no repositório); o gancho SessionStart injeta o estado.

## Erros a evitar
- Não commitar código de protocolo sem revisão do decisor-sab ✅ item a item (regra 9); com ❌, parar e mostrar.
- A leitura da emenda 2 do D38 é por **variável × período**: nunca juntar umidade do solo antiga × nova, P1 × P2 × P2A, nem o T5b.
- Não afirmar estado de tarefa pelo painel ou por passagem; o log da `v19r_extrair` mostra o erro antigo até a nova rodada gravar o seu.
- O contêiner da conversa não baixa artefatos nem lê o Earth Engine: use a fila (tarefa só leitura) e o resultado em `pesquisa/resultados_*`.
- `sleep` longo é bloqueado: espere com laço em segundo plano.

## Adendo (09/12 ~16h): auditoria completa pelo decisor-sab e correções do registro
- Estado: `v19r_baixar`, `v19r_extrair`, `v19r_analise`, `v19r_ensaio` ok; `v19r_asset` rodando (~meio-dia de 10/12), depois `v19r_conferir` → `V19R_DECISAO.md`. D37: só falta `m7reg_asset` → `m7reg_relatorio` (pendente, 110 faixas). `d37_u_pm` e `d37_u_tarde` ok. `d39_evaonline` autorizado, roda depois do `v19r_asset`. Rodadas 48348184275 e 48300855063 terminaram; a antiga era do `d37_u`.
- V1.9: a original não entra em nenhuma região; a revista só traz a umidade do solo 0–5 cm (Sudeste e Sul), com veto do D37 no r das anomalias do Sul e o SMAP da tarde piorando o |viés| do Brasil (0,0469 → 0,0506 m³/m³). A gravação ainda aponta para a V19S (`fila.py` 577–581, `gravar_v18.py` 32, `v18_diario.py` 39 e 94): **só corrigir depois do `V19R_DECISAO.md` e se algo entrar** (o caminho diário da V19R exige desenho, não é só trocar o nome). Não há arquivos de autorização de gravação.
- Corrigido no registro (commit `5f6ee2b6`, nenhuma decisão muda): P1 por período e veto do Norte (NSE 2013–2025); B1 marcado como sujeito ao quadro novo; seção de estado atualizada.
- **Ainda não feito (cada um pede "pode")**: `m7reg_asset,m7reg_relatorio` (depois do `v19r_asset` ok); `d38_quadro_final` (depois do M7reg); `V19R_REVISAO.md` sem valor em m³/m³ e sem p de Holm (regra 6b; ajustar `escrever` do `v19r.py`); caminho de gravação da V19R; fase 2 do D38 (§4–§6); montagem do SAB_V2; decisões B1, B4, B8, M7reg, Norte, T2, B9, B11, B13, B14 numa rodada.
- O painel marca `m7reg_asset` como "falhou" por uma linha antiga; o programa (gancho) diz pendente e vale.

## Adendo 2 (09/12, fim do limite da conta): o que ficou pela metade
- **Patch não aplicado:** `registro/PATCH_v19r_2026-12-09.diff` (aplicar com `git apply registro/PATCH_v19r_2026-12-09.diff`). Ele traz, no `pesquisa/cascata/v19r.py`: `comparar_w` devolve 'a' e 'b' (medianas antes/depois); `texto_solo` (umidade do solo em m³/m³ com a diferença; "p de Holm: não calculado nesta análise"); teste sintético. A revisão do decisor-sab deu 2 ❌: (1) trocar o rótulo para "diferença mediana por ponto" e testar um caso em que ela ≠ b − a; (2) o `V19R_REVISAO.md` só muda se a `analise` rodar de novo (pede "pode").
- **Autorizado pelo responsável e NÃO feito** ("Pode corrigir o pesquisa/cascata/v19r.py: por_mes também para as células da umidade do solo (com cabeçalho e nota se vazio); conferir com as classes do D38 (p bicaudal do bootstrap e Holm por estratos, como na emenda 4 do D37; guarda e volta da região pelo D38) e com a umidade do solo × SMAP 2026 por região nas duas leituras; e o rótulo 'diferença mediana por ponto'. Com teste sintético e revisão do decisor-sab antes do commit; com todos os itens ✅, commit e push ... Sem disparar nada."):
  - Diagnóstico (só leitura): `V19R_MESES.csv` vazio porque `por_mes` só cobre precipitação e nenhuma célula de precipitação entrou; a umidade do solo (Sudeste, Sul) é tratada e não tem a tabela da regra 5 da emenda 12.
  - `conferir` não usa as classes do D38: "melhora" sem Holm; "não inferior" inclui estimativa do lado ruim; "pior" (hi > margem) junta neutro/aviso/veto e decide guarda e volta da região. E **não confere a umidade do solo**, única correção que entra.
  - Plano: em `comparar_w`, p bicaudal do bootstrap (fórmula do `d37_aprovacao.ic_dif_medianas`); Holm por (leitura × rede × métrica) sobre os estratos (copiar `d37_aprovacao.holm`); classe por `d38.classificar` com os nomes do D38 ('|viés| %', 'MAE'; solo: '|viés| (unidade)', 'ubRMSE', 'MAE', 'r'), passando a mudança bruta (b − a); guarda ok só com melhora/nao_inferior; volta da região só com veto; bacias por `comparar_w` (peso 1) para ter o p; solo: pares SMAP de `T.medir_etapa('V18S')` × `('V19R')` por região e Brasil, L1 e L2 (meses ≤ 6), via `solo_tab`; `analisar_solo` passar a devolver os pares para a `por_mes` da umidade do solo; CSV com cabeçalho mesmo vazio e nota no relatório.
  - **Prazo:** o `v19r_conferir` roda sozinho quando o `v19r_asset` terminar (~meio-dia de 10/12) com o código atual; se a correção não entrar antes, ele terá de rodar de novo (só lê o Earth Engine; pede "pode").

## Adendo 3 (09/12, depois): correção do v19r.py escrita, esperando revisão
- O `registro/PATCH_v19r_2026-12-09.diff` foi substituído pela versão completa (tudo do Adendo 2 já implementado: p bicaudal e Holm no `comparar_w`/`classificar_conf`, classes do D38 via `d38.classificar`, guarda só com melhora/nao_inferior, volta só com veto, umidade do solo × SMAP no `conferir`, `por_mes_solo`, `juntar_meses` com cabeçalho, rótulo "diferença mediana por ponto"). Teste sintético ok.
- **Falta:** revisão do decisor-sab item por item; com tudo ✅, `git apply` do patch, commit e push no validacoes-2 (autorizado). Com ❌, corrigir e revisar de novo. Se o `v19r_conferir` já tiver rodado com o código antigo, pedir "pode" para rodá-lo de novo.

## Adendo 4 (09/12, fim): correção do v19r.py commitada
- Revisão do decisor-sab: todos os 10 itens ✅ (p bicaudal e Holm iguais ao D37; família leitura × rede × métrica; classes pelo `d38.classificar`; guarda só melhora/nao_inferior; volta só com veto, inclusive da umidade do solo; umidade do solo × SMAP no `conferir`; regra 5 da umidade do solo; rótulo). O patch foi aplicado e o arquivo `PATCH_v19r_2026-12-09.diff` removido.
- Ressalvas não bloqueantes (opcional, pedem "pode"): nota no `V19R_REVISAO.md` para cada variável sem célula tratada (hoje só aparece se as duas estiverem vazias); unidade "mm" nas linhas de precipitação do `V19R_MESES.csv` (o MAE é mm/dia); se a precipitação da V19R diferir da V18S só por arredondamento, a mediana +0,0000x vira "neutro_pior" pelo D38 e a guarda falha (é a regra como está escrita); `V19R_DECISAO.md` não avisa se faltar o SMAP (só o LOG).
- Próximo: `v19r_asset` → `v19r_conferir` (roda sozinho, já com este código se começar depois deste commit) → `V19R_DECISAO.md` → decisão do responsável.
