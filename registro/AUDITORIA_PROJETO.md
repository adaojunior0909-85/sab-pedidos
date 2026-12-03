# Auditoria das ações feitas pelo projeto "SAB" (Claude, outra conta)

Pedido do responsável (02/12/2026, 12h19, Brasília): toda alteração feita por esta conversa deixa aqui uma anotação,
para a auditoria pela conta principal do Claude. Uma linha por ação, a mais recente em cima. Horários de Brasília.
Leituras não alteram nada e não entram aqui, exceto quando geram um achado que precisa de conferência.

| Data e hora | Ação | Onde | Autorização do responsável | Como conferir |
|---|---|---|---|---|
| 02/12 ~23h10 BRT | Fase A dos modelos alternativos nos estratos que pioram: **emenda 3 do D35** (lista fixa de candidatos F0, FR, FK, FRK, FS, QM, LOCI, RK; CV espacial aninhada por blocos de 5°; escolha por região e por clima; melhora pela mediana do |viés| por estação, veto pelo |viés| do conjunto como na emenda 2; Holm; ANA independente no Sul), fixada antes de qualquer resultado real; dois ajustes vieram do teste sintético e estão registrados na emenda. Script novo `pesquisa/cascata/alternativas.py` (só lê a E0 nos pontos, do cache da cascata; nada exportado no Earth Engine; não mexe na cascata, no passo 3, no SAB_SIM nem no SAB_V1) e tarefa `alternativas_fase_a` (só por disparo, cadeia própria, roda em paralelo). Corrigidas as datas das minhas linhas e do bloco do CONTINUAR feitos por volta das 21h de 02/12 (estavam como 03/12) | `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (emenda 3; datas das emendas 1 e 2), `pesquisa/cascata/alternativas.py`, `rotinas/conferencia/fila.py`, `registro/CONTINUAR_AQUI.md`, este arquivo | Cartão de decisão: "Fixar e rodar a fase A" (responsável, 02/12 ~22h45), depois da pergunta "onde piora não tem como tentar outros tipos de modelos…" | `ALT_SINTETICO=1 python pesquisa/cascata/alternativas.py` (ok: propõe RK no estrato com gradiente, QM no de viés por intensidade, nada nos de fator constante); disparo `so=alternativas_fase_a` (Actions, execução 47017062002, 02/12 23h06) |
| 02/12 ~23h10 BRT | Sequência automática pós-E5 até o item 4 (passo 3), sem gravar no SAB_V1: `encadeamento.json` passa a disparar `registro_pos_e5,pos_e5_desligar,pos_e5_decidir,v18e_ensaio,v18e_asset,v18e_testes` quando `cascata_e5_testes` ficar ok; cada passo só começa se o anterior ficou ok (`depois_de_ok`). Novo `pesquisa/cascata/decidir.py` (regra do D35 emendas 1 e 2 operacionalizada no cabeçalho, escrita antes das fichas E3–E5; teste sintético ok): λ por região e clima → `resultados_cascata/V18E_DECISAO.json` e `DECISAO_V18.md`. `sim.py`: etapa `V18E` (da E0, fatores encolhidos 1 + λ·(f − 1) na precipitação, radiação e vento; ETo refeita; escoamento e teto da umidade do solo onde λ = 1; clima por aridez levado ao Earth Engine como matriz) e `ensaio_v18e` (2 dias em SAB_SIM/ENSAIO). `testes.py`: V18E comparada com a E0 (sem mudança nas etapas E1–E5). Fora desta rodada (ficam para depois, com novo pode): D36 refeito, semiárido com fator próprio por clima, E3 + R2 no histórico | `pesquisa/cascata/decidir.py`, `pesquisa/cascata/sim.py`, `pesquisa/cascata/testes.py`, `rotinas/conferencia/fila.py`, `rotinas/conferencia/encadeamento.json` | pedido no chat do projeto (02/12 22h23: "adicione sequência automatizada até o item 4") | `CASCATA_SINTETICO=1 python pesquisa/cascata/decidir.py`; `FILA_SO=... python rotinas/conferencia/fila.py --lista` |
| 02/12 ~22h35 BRT | Aviso sem gastar tokens: `rotinas/conferencia/aviso_issue.py` (novo) comenta na issue #25 como github-actions[bot], mencionando o responsável, quando uma tarefa vigiada (`cascata_*`, `registro_pos_e5`, `pos_e5_*`, `v18e_*`) falha ou quando `cascata_e5_testes` / `v18e_testes` termina ok; chamado pela `fila.py` depois de cada tarefa (nunca derruba a fila). `rotina_conferencia.yml`: permissão `issues: write` e entrada `teste_aviso=sim` (job só com o comentário de teste). Issue #25 criada como lembrete. Conferências horárias do Claude apagadas. Obs.: as linhas acima marcadas "03/12 21h" foram feitas em 02/12 por volta das 21h (Brasília) | `rotinas/conferencia/aviso_issue.py`, `rotinas/conferencia/fila.py`, `.github/workflows/rotina_conferencia.yml`, issue #25 | pedidos no chat do projeto (02/12 22h22 e 22h24) | disparar com `inputs[teste_aviso]=sim` e ver o comentário do bot na issue #25 |
| 02/12 ~21h20 BRT | Agendado o registro pós-E5: script novo `registro/registro_pos_e5.py` (só lê o repositório; gera `registro/RETOMADA_POS_E5.md` e anota aqui e no CONTINUAR_AQUI), tarefa `registro_pos_e5` na fila (só por disparo) e linha no `encadeamento.json` (quando `cascata_e5_testes` ok, com "autorizado"); CLAUDE.md manda ler o RETOMADA primeiro. Testado a seco (script gera o arquivo; `fila.py --lista` mostra a tarefa; `encadear.py` seco: "esperando cascata_e5_testes"). A cascata em andamento não foi tocada | `registro/registro_pos_e5.py`, `rotinas/conferencia/fila.py`, `rotinas/conferencia/encadeamento.json`, `CLAUDE.md`, `registro/CONTINUAR_AQUI.md` | Pedido do responsável às 21h17 ("agende no github que após terminar o E5 salvar tudo de forma detalhada e minuciosa…") | este commit; `ENCADEAR_SECO=1 python rotinas/conferencia/encadear.py` |
| 02/12 ~21h16 BRT | Decisões registradas: encadeamento ligado até a E5 e desligado depois (já respeita a regra 0; corrigido o achado 3 da auditoria); chave PIX fica no `Codigo.gs`; "pode" para o passo 3 do plano (rodada estratificada da V1.8 no SAB_SIM, depois da E5, pela conversa principal). Nada de código, fila ou dados mudou | `registro/CONTINUAR_AQUI.md`, este arquivo | Mensagem do responsável às 21h14: "sobre a decisão 1 e 3 ok a 2 deixa como esta" | este commit |
| 02/12 ~21h15 BRT | Consolidação das decisões de 02–03/12 no topo do `CONTINUAR_AQUI.md` para continuar na conversa principal (o trabalho volta para ela). Nada de código, fila ou dados mudou | `registro/CONTINUAR_AQUI.md` (bloco "DECISÕES DE 02–03/12") | Pedido do responsável às 21h11 ("salve todas essas decisões para podermos continuar na conversa principal") | este commit |
| 02/12 ~21h12 BRT | Emenda 2 do protocolo D35: veto por estrato só com piora acima da margem E IC 95% da piora acima de zero; sensibilidade com margens de 1, 2, 4 e 5 pontos em cada ficha (só informação). Antes das fichas E3–E5. Nada de código, fila ou dados mudou | `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (seção "Emenda 2") | Cartão de decisão: "3 pontos + piora significativa" (responsável, 21h10) | este commit |
| 02/12 ~21h10 BRT | Emenda 1 do protocolo D35: regra de decisão por estrato (Brasil com IC; veto de 3 pontos por região e clima; fator encolhido no estrato vetado; mínimo de 10 estações; selo de confiança). Fixada depois das fichas E0–E2 e antes das E3–E5. Nada de código, fila ou dados mudou | `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (seção "Emenda 1") | Cartão de decisão: "Esta conversa, começando já" (responsável, 21h04), que inclui registrar a regra comum | este commit |
| 02/12 20h53 BRT | Decisão registrada: a cascata E0 → E5 segue até a E5 mesmo com o D27 dizendo "para no passo 1"; o D27 entra como critério na decisão final da V1.8. Nada foi disparado ou cancelado | `registro/CONTINUAR_AQUI.md` (bloco da auditoria, item 1) | Cartão de decisão: "Deixar seguir até a E5" (responsável, 20h53) | este commit |
| 02/12 ~20h55 BRT | Anotação da auditoria independente (esta linha, a seção "Auditoria independente de 02/12 (noite)" abaixo e o bloco no topo do `CONTINUAR_AQUI.md`). Nada foi disparado, cancelado ou mudado em código, fila ou dados | `registro/AUDITORIA_PROJETO.md`, `registro/CONTINUAR_AQUI.md` | "pode" do responsável às 20h50 (chat do projeto) | este commit |
| 02/12 ~20h20 BRT | Correção dos erros E1–E20 nos 3 documentos do Claude ("Decisões pendentes", "O que falta", "Regra científica"); "dias de chuva" → "dias com precipitação" | Claude Docs (fora do GitHub) | Cartão de decisão: "Chrome e corrigir os documentos" | histórico de versões de cada documento |
| 02/12 ~17h45 BRT | Resolução: MODIS Terra, Aqua e MOD16 com amostra de 12 meses espalhados no período (o resto das fontes completo); nota no RESULTADOS; disparada `so=resolucao` | `pesquisa/sensibilidade_resolucao.py` (`AMOSTRA`, `amostra`) | Cartão de decisão: "Amostra de 12 meses por fonte" (responsável, 17h31) | sintético de `amostra` ok; `pesquisa/resultados_resolucao/RESULTADOS.md` |
| 02/12 ~17h45 BRT | Conferido achado da consolidação: no ensaio (só janeiro) defasagem "nan", bacias 0 e SMAP sem ubRMSE são esperados (exigem ≥ 200 dias / ≥ 6 meses). Na E0 real (424d5a3): defasagem 0 nas automáticas (correlação 0,458 × 0,451 em +1 e 0,200 em −1) e na ANA (0,687 × 0,267 e 0,163), 240 bacias, SMAP com 1.989 pontos e ubRMSE 0,062. A cadeia reusa a defasagem da E0 em todas as etapas. Antes era fixa: +1 nas automáticas (a outra conta), 0 na ANA | `pesquisa/resultados_cascata/E0/outros.json`, LOG `cascata_e0_testes` | idem (pacote da auditoria) | LOG e `outros.json` |
| 02/12 ~17h45 BRT | ANDAMENTO: corrigido "E1 350/350" e marcadas como pendentes do responsável (D35) as decisões antigas por régua (M0, T0, X1, F0) | `registro/ANDAMENTO.md` | pedido no chat do projeto | ler a tabela "Concluídos" |
| 02/12 ~17h35 BRT | Ensaios passaram: cascata (E1–E5 exportam em 2 dias reais, cada etapa muda a sua banda; testes da E1 em janeiro) e resolução (1 mês de cada fonte sem estado pulado; tempo por mês: CHIRPS 5 min, TerraClimate 5, MODIS Terra 27, Aqua 22, MOD16 64, SMAP 5, GLDAS 6). E0 refeita com o código novo (424d5a3) | `rotinas/conferencia/logs/cascata_ensaio.txt`, `resolucao_ensaio.txt` | pacote da auditoria | LOGs |
| 02/12 ~17h35 BRT | Workflow da fila reativado (a fila do main desliga o agendamento quando acaba; desligado ele recusa também os disparos do validacoes-2) e cadeia longa da cascata E0 → E5 disparada | Actions (workflow 429946435 `enable`; disparo `so=cascata_e0_asset,…,cascata_e5_testes`) | idem | Actions |
| 02/12 ~17h35 BRT | K26 rodadas 9, 10 e 11 terminaram no main (ok; mesmo padrão das outras rodadas: C FALHA, A3 e B ATENÇÃO). Toda a K26 rodada | `main` ccacd6b, `rotinas/conferencia/CONFERENCIA_FINAL.md` | idem | `rotinas/resultados/k26_rodada9..11/2026-12-02/` |
| 02/12 ~15h55 BRT | Ensaio da cascata retomável: não apaga nem reenvia imagem pronta ou exportação ainda na fila do EE (a 1ª tentativa esgotou 40 min atrás das exportações da E1 e a 2ª recomeçou do zero); tempo esgotado sai com código 3 (tarefa `parcial`); corrigida variável `alvo` que faltaria na conferência final do ensaio (achada com pyflakes) | `pesquisa/cascata/sim.py` (`ensaio`), `rotinas/conferencia/fila.py` | pacote da auditoria ("pode", 14h40) | LOG de `cascata_ensaio` |
| 02/12 ~15h55 BRT | D10 etapa 2: análise refeita com 2026 até outubro — mesmas decisões (5 degraus de DADOS no vento; EA vento Nordeste DADOS); só ICs mudaram na 2ª casa | `pesquisa/resultados_d10/` (c203ab4, pela fila) | idem | `git diff 3e40e27 c203ab4 -- pesquisa/resultados_d10/` |
| 02/12 ~15h30 BRT | Pacote da auditoria ponta a ponta (20 itens) — cascata: exportação que falha 2× para a etapa com o erro do EE (2); testes só com dias ERA5 até 23/11 e bacias só em meses inteiros (6); k3 da E4 só até o último dia ERA5 (7); defasagem −1/0/+1 escolhida pela correlação na E0 e reusada nas etapas (9); cache com a versão do asset (11); 27 estados conferidos no GAUL (16); fator sem o dia vira erro (18); nota de que E2/E3 não refazem ET real nem VPD (20); arquivos grandes exigidos com falha clara (10, parcial); testes da Ek exigem `E{k-1}/medidas.csv` (4) | `pesquisa/cascata/sim.py`, `testes.py` | "Pode" do responsável ao pacote (chat do projeto, 14h40) | testes sintéticos ok; ensaio `so=cascata_ensaio` |
| 02/12 ~15h30 BRT | Litoral × interior: distância só ao mar (antes qualquer pixel fora do Brasil; Foz, Uruguaiana, Corumbá, Tabatinga e Ponta Porã saíam "litoral"); 8.060 pixels passam a interior, nenhum ao contrário. Atinge também D36 e cascata do histórico se forem refeitos (8) | `pesquisa/cascata/estratos.py` | idem | `estratos.sintetico()` com as 8 cidades |
| 02/12 ~15h30 BRT | Fila: dependência lê a entrada mais nova entre as cadeias da tarefa (4); tarefas da cascata não seguem se a anterior falhou (`depois_de_ok`) e os testes da Ek esperam os da E(k−1); 12 rodadas parciais seguidas viram "falhou" (12); arquivo de cada cadeia guarda só as tarefas dela (13; arquivos atuais aparados, e o `fila_estado.json` recebeu as 78 tarefas "ok" que só existiam em cópias); VEREDITOS refeito depois do pull (14); tarefas de ensaio `cascata_ensaio` e `resolucao_ensaio` | `rotinas/conferencia/fila.py`, `fila_estado_*.json` | idem | `FILA_SO=... fila.py --lista` |
| 02/12 ~15h30 BRT | D10: 2026 só até outubro, o último mês inteiro de ERA5 (1); baixa os artefatos uma vez só (10); conjunto de estações calculado uma vez por região (19). Análise refeita | `pesquisa/d10/d10_etapa2.py`; `fila_estado_d10_etapa2.json` (pendente) | idem | `D10_SINTETICO=1` ok; `pesquisa/resultados_d10/ETAPA2.md` |
| 02/12 ~15h30 BRT | Resolução: tentativas por pedido (grade e cada lote de estados), 1 estado por pedido no MODIS, região sem valor nativo se faltar estado, "incompleto" e lista de pulados no resumo, modo ensaio (3) | `pesquisa/sensibilidade_resolucao.py` | idem | sintético de `agregar_nativa` ok; ensaio `so=resolucao_ensaio` |
| 02/12 14h41 BRT | K26 rodadas 9–11: disparo manual da fila no `main` (15) | Actions, run no `main` | idem | `rotinas/conferencia/` no main |
| 02/12 ~15h30 BRT | Correção de registro: "E1 refeita 350/350" vinha do LOG de 01/12; a E1 está sendo refeita desde 13h05 (17) | `registro/CONTINUAR_AQUI.md` | idem | `rotinas/conferencia/logs/cascata_e1_asset.txt` |
| 02/12 ~14h35 BRT | Testes da E0 passaram (bbd38b2), mas com 2 lacunas; corrigidas: (1) degrau 2025 → 2026 não lia as bandas do SAB_V1 (`SAB_2025_12_17_pr_mm`) → `banda_data` aceita esse nome, cache novo `sab_v1_dez2025_v2`, extração sem banda lida não grava cache vazio; (2) SMAP L3 com 0 pontos (passa a cada 2–3 dias e o mínimo era 25 dias/mês) → mínimo de 8 dias/mês só para o SMAP | `pesquisa/cascata/testes.py` | "vamos continuar com as correções" | teste sintético ok (asserts novos de `banda_data`); E0.md refeito |
| 02/12 ~14h35 BRT | Testes da E0 refeitos com as duas correções | `rotinas/conferencia/fila_estado_cascata_e0_testes.json` (pendente, 0) + disparo `so=cascata_e0_testes` | idem | `pesquisa/resultados_cascata/E0.md` (seções Degraus e SMAP) |
| 02/12 ~13h35 BRT | ANDAMENTO atualizado com o inventário (c44fe84, feito por outra conversa) e o estado de 02/12 | `registro/ANDAMENTO.md` | pedido no chat do projeto (regra do CLAUDE.md: ANDAMENTO a cada gravação) | ler o parágrafo "02/12" no topo |
| 02/12 ~13h45 BRT | Correção dos testes da cascata: id da bacia comparado como inteiro (o geojson tem texto), cache `bacias.csv` vazio é apagado e refeito, erro claro se nada casar; download de artefatos tenta 4× (HTTP 503) e pula o artefato | `pesquisa/cascata/testes.py` (`bacias_mensal`, `baixar_artefato`, `restaurar`), commit 58d3776 | "Anote tudo o que falta e vamos continuar com as correções" | teste sintético `testes.sintetico()` ok; LOG de `cascata_e0_testes` |
| 02/12 ~13h45 BRT | Mesmo download com 4 tentativas no D10 etapa 2 (a 1ª tentativa caiu em HTTP 503) | `pesquisa/d10/d10_etapa2.py`, commit 58d3776 | idem | `D10_SINTETICO=1` ok; LOG de `d10_etapa2` |
| 02/12 ~13h45 BRT | Testes da E0 liberados numa cadeia própria (a cadeia longa está no meio da E1 e regravaria o estado antigo) | `rotinas/conferencia/fila_estado_cascata_e0_testes.json` (pendente, 0) + disparo `so=cascata_e0_testes` | idem | run no Actions; `pesquisa/resultados_cascata/E0.md` |
| 02/12 ~13h45 BRT | Lista única do que falta (19 itens: GitHub, esperando dado, decisões, fora do repositório) | `registro/CONTINUAR_AQUI.md` (topo), commit 58d3776 | idem | ler a seção "LISTA ÚNICA" |
| 02/12 13:05 | Registro do que estava fora do repositório: inventário novo, 5 notebooks do Colab copiados do Drive (Cancelamento, 7-Auditoria valores, NOAA RONI, K16 v3, K16 v7.1; sem credencial nem dado pessoal) e teste offline da K25 (32 conferências, passou) | `registro/INVENTARIO_FORA_DO_REPOSITORIO.md`, `registro/drive_colab_2026-12-02/`, `entrega/extras/teste_k25.py`, `registro/CONTINUAR_AQUI.md` (validacoes-2) | "Então já adicione no repositório para não se perder e atualize tudo" (13h01) | Este commit ("Registro: inventário do que estava fora…"); SHA-256 dos notebooks no inventário; `python3 -I entrega/extras/teste_k25.py` |
| 02/12 12:20 | Criado este arquivo de auditoria | `registro/AUDITORIA_PROJETO.md` (validacoes-2) | Pedido às 12h19 ("deixa uma anotação no GitHub para que seja feita uma auditoria") | Este commit |
| 02/12 12:00 | Disparo da cadeia da cascata: `so=cascata_e0_asset,…,cascata_e5_testes` (a E0 já pronta é pulada; começou por `cascata_e0_testes`) | GitHub Actions, `rotina_conferencia.yml`, execução 46909302396 | Cartão de decisão às 11h59: "Cancelar a rodada e disparar" | Commit 75be52e ("começou cascata_e0_testes"); `registro/PAINEL_FILA.md` |
| 02/12 11:59 | Cancelada a execução 46875420945 (E2 com o código antigo: 0 de 350 dias desde 01/12 17h58, exportações falhando por data inválida) | GitHub Actions, `rotina_conferencia.yml` | Cartão de decisão às 11h59: "Cancelar a rodada e disparar" | Aba Actions, execução 46875420945 "cancelled"; o estado da cadeia não foi regravado por ela |
| 02/12 11:58 | Commit ba40953 no validacoes-2: correção do id do dia na cascata | `pesquisa/cascata/sim.py`, `pesquisa/cascata/testes.py`, `fila_estado_cascata_e0_asset_…_cascata_e5_testes.json`, `registro/CONTINUAR_AQUI.md` | "pode" às 11h44 (procurar a causa e corrigir) e cartão às 11h47: "Corrigir, refazer E1 e seguir" | `git show ba40953`; testes sintéticos de `sim.py` e `testes.py` (`CASCATA_SINTETICO=1`) |


## Auditoria independente de 02/12 (noite)

Feita por outra conversa (conta principal), **só leitura**, entre 19h25 e 20h50 de Brasília. Foram lidas inteiras e em
ordem as 3 conversas da outra conta (início, parte 1, parte 2), conferidos os números dos 3 documentos do Claude contra
o repositório (`validacoes-2`) e conferido o estado da fila pela API do GitHub. Relatório completo e notas ficam nos
arquivos do projeto do Claude (`auditoria/AUDITORIA_INDEPENDENTE_2026-12-02.md` e `auditoria/leitura_sequencial.md`).

**Erros corrigidos nos documentos (E1–E20, resumo):** o D36 é fora da amostra (blocos de 5°), mas o FR dele é
reestimado no INMET e não é o fator da V1.8; KGE 0,15 → −1,22 é só o Atlântico NE ocidental (a Amazônia melhora com
E3 + R2); a tabela por região do T2 existe (nenhuma região piora mais de 0,7 ponto); D22 na ET é piora de +0,3 ponto,
não ganho; D29 Parnaíba IC −9,2 a +33,9; D10 EA radiação Norte +5,2% (−0,6 a +6,8); "degrau de 1 °C → 0,06 °C" sem
fonte (o D10 aprovou 4 de 5 correções, Sul 1986-02 reprovada); D17 com 7.929 postos, p99 −35%, Rx1day −25%; X2 muda o
mês em 1,6–6,8%; a tabela "D21" é do D24 item B; o D27 para no passo 1; a emenda D35 é das 11h19 de 01/12 (commit
d318a56); já havia vetos regionais fixados antes (D30, D27, D12 emenda 7, D32); os 5 degraus do D10 são do histórico,
nenhum no Nordeste; as redes discordam também no NE e no CO; em 2026 as 5 bases ficam à frente da V1.7; PRs #12–#24
juntados; o D13 etapa B já rodou e o V4 escolheu o U0T.

**Achados que pedem decisão ou conferência do responsável:**
1. **D27 × cascata:** o D27 refeito (02/12 12h36) diz que a cascata para no passo 1, mas a cadeia E0 → E5 segue
   rodando no SAB_SIM. Decidir se segue (só gasta máquina) e como o D27 entra no julgamento da V1.8.
2. **Ações sem "pode" explícito** (conversa parte 2): disparo do treino do escoamento e do D14/D22 na vigia de 30/11
   (base: regra do CLAUDE.md escrita pelo próprio Claude); marcação dos assets E0 e E1 como "ok" e novo disparo na
   mensagem final "Resultados" (essa E1 era cópia da E0, achado do commit ba40953); "considero o visual aprovado"
   decidido pelo Claude; PR #17 aberto por iniciativa própria; tentativa de envio forçado (bloqueada).
3. **Encadeamento automático** (`rotina_encadear.yml`, ativo desde o PR #20). **Correção (03/12 21h15):** desde 30/11
   o `encadear.py` só dispara linha com "autorizado" preenchido (regra 0), e a única linha (D13) está vazia; não há
   conflito. O responsável aceitou deixar ligado até a E5 e desligar depois.
4. **Repositório público:** o `Codigo.gs` publicado traz a chave PIX (número de celular) no texto de apoio do e-mail.
   É intencional, mas fica visível para qualquer pessoa. Decidir se mantém.
5. **Validação circular:** D23 contra o INMET em 1961–2025 usa as mesmas estações do BR-DWGD; só 2026 conta.
6. **Litoral × interior** mudou em 02/12 15h30 (8.060 pixels): D36 e cascata do histórico já publicados usam a
   classificação antiga.
7. **Capa:** "5.570 municípios" na página; a malha GAUL do painel tem 5.506 polígonos. Conferir qual malha a página usa.
   A checagem da grade da Campanha usou só 6 estações da ANA (15 de 241 ativas); a frase da MetSul veio só do resumo
   da busca; Bagé (1–28/11) e SAB (25/10–23/11) são janelas diferentes.
8. **Números contraditórios na conversa:** radiação "erro ≤ 3%" (o D36 dá 3,2–4,4%); "muito confiáveis, r > 0,8"
   com radiação 0,67 e vento 0,70; lista de El Niño forte 1982/1997/2015/2023 (checagem da grade) × 1982/1991/1997/2015
   (regra do RONI); "quatro fontes" quando a checagem tinha 3 testes.

## Detalhe do commit ba40953

- **Causa:** o id dos dias no `SAB_SIM` é `26_01_01` (fim de `SAB_2026_01_01`), mas o código esperava `20260101`.
  - Testes da E0 e da E1: o leitor de bandas só aceitava 8 dígitos seguidos, não leu nenhum valor do SAB e quebrou com
    `KeyError 's'` (3 tentativas cada, até 02/12 02h55).
  - E2: a data virava `26_0-1_-01` e todas as exportações falhavam no Earth Engine.
  - **E1 antiga sem a correção:** o fator da precipitação de cada dia não era achado e ficava 1,0. Os 350 dias da E1
    eram cópia da E0.
- **Correção:** `ymd()` em `sim.py` (id → AAAAMMDD), `banda_data()` e checagem de bandas em `testes.py`, cache novo
  `grandes/cascata/v2`, testes sintéticos que pegam o erro.
- **Earth Engine (só no SAB_SIM, nunca no SAB_V1):** a partir da E1, imagens sem a propriedade `ids = v2` são apagadas
  (`apagar_antigos`) e refeitas. Isso apaga os 350 dias antigos da E1 quando a `cascata_e1_asset` rodar. A E0 não é
  tocada.
- **Estado da fila:** `cascata_e0_testes`, `cascata_e1_asset`, `cascata_e1_testes` e `cascata_e2_asset` gravados como
  `{"situacao": "pendente", "tentativas": 0}` no arquivo da cadeia longa.

## Achados de leitura que pedem conferência

- 02/12 12:15: o D27 (`pesquisa/resultados_d27/CASCATA.md`) rodou em 01/12 às 03h48, antes da correção do pareamento
  (06h30). Os valores (ex.: radiação solar |viés| 174,9%) parecem ter o mesmo defeito do D25 antigo. Não usar antes de
  conferir. Confirmado: o D27 usa `d25_integrado.metricas`, que só passou a parear os dias às 06h30 (o LOG do D27 mostra o
  commit b18ea34, anterior). Refeito com autorização às 12h36 (acima).

- 02/12 12:25: a `resolucao` estava presa num ciclo desde 25/11. O pedido único a 1 km (Brasil, 5 regiões e 27
  estados) estourava o tempo do Earth Engine em todo mês do MODIS Terra (169 meses pulados, 2003-09 a 2009-09), e o ano
  sem nenhuma linha não era gravado, então cada rodada recomeçava em 2003. Corrigido no commit de 12h28 (acima). A
  correção não foi testada no Earth Engine antes do disparo (só o teste sintético da média ponderada).

- 02/12 12:50: a etapa 2 do D10 cobre só as 8 variáveis medidas nas estações e as famílias S1, S2, F2 e F5. Ficam para
  depois as 11 variáveis sem estação, os pluviômetros da ANA (S3) e as famílias F1, F3, F4, F6 e F7.

## Fora do GitHub (para registro)

- Relatório de todos os resultados (só leitura), num documento do Claude: "SAB: todos os resultados (02/12/2026)".
- Patches guardados nos arquivos do projeto: `cascata/correcao_ids_cascata.patch` e `cascata/correcao_resolucao.patch`.
- Tarefa agendada desta conversa: conferir os testes da E0 às 14h35 de 02/12 (só leitura).
