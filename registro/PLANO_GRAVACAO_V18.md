# Plano da gravação da V1.8 no SAB_V1 e do que vem depois (03/12/2026, ~20h; só plano, nada gravado)

Nada aqui roda sem o **"pode gravar"** explícito do responsável. Escrito a pedido dele ("adianta tudo isso, deixa tudo
automatizado no github", 03/12 19h50) e da pergunta "para regravar não precisa deletar os dados? irá fazer isso?".

## 1. Regravar apaga dados?
- O histórico 1961–2025 do SAB_V1 **não é tocado**.
- Os dias de 2026 (hoje 328 imagens provisórias V1.7, mais a previsão) são **substituídos**: no Earth Engine isso é
  sobrescrever cada imagem (apagar e escrever no mesmo id). Por isso, **antes**, cópia de segurança de todas as imagens
  de 2026 numa coleção nova (ex.: `projects/clima-492922/assets/SAB_BACKUP_2026_V17`, `ee.data.copyAsset`), conferida
  imagem a imagem (contagem e propriedades). Só depois a substituição.
- Para voltar atrás: copiar de volta da cópia de segurança.
- O motor diário (repositório sab-motor) continua gravando os dias novos com a V1.7 até ser atualizado para a V1.8;
  a atualização do motor faz parte do mesmo "pode gravar".
- O SAB_V2 vai para um asset novo; nada do SAB_V1 é apagado por ele.

## Decisão de 04/12 (~00h56): aviso do Sul
A V1.8 entra com **aviso para a precipitação do Sul**: contra os pluviômetros independentes da ANA, o viés mensal passa de −3,8% para +5,7% (|viés| mediano por estação 17,1% → 15,5%; KGE 0,50 igual). O aviso vai no dicionário (`Precipitacao_mm`) e na página. Resposta do responsável: "pode seguir".

## 2. Passo a passo da gravação (a escrever e testar antes do "pode gravar")
1. Script `gravar_v18.py` (ainda não existe): modo ensaio (só lista o que faria), cópia de segurança, conferência da
   cópia, substituição dia a dia a partir do `SAB_SIM/V18S` (propriedade `Versao_Algoritmo` = V1.8), conferência final.
2. Motor sab-motor na V1.8 (PR próprio no sab-motor).
3. PR #30 (precipitação no lugar de chuva: `sab_pedido.py` 2026.12.04 e painel 2026.12.4) juntado junto, e o painel
   `_PRONTO` colado no Code Editor.

## 3. Depois da gravação (já encadeado em 04/12: quando a tarefa `gravar_v18` ficar ok, a fila dispara `conferencia_v18_gravada,k16`)
- Conferência contra ANA e INMET da versão gravada (as mesmas métricas do `METRICAS_COMPLETAS.md`, agora no SAB_V1).
- K16 no GitHub (`so=k16`) com o painel 2026.12.4 e o e-mail 2026.12.04.
- Página de pedido: trocar o grupo "2026" do quadro de validação pelos números da versão gravada.

## 4. SAB_V2 (atualizado 04/12 ~07h05; decisões do responsável de 01h27–01h30)
- **Decidido:** M2 e F2 entram pelo D35 (adotado depois de ver os resultados; pelas réguas antigas ficariam M0 e F0), com
  tratamento individual do que piora (D35, emenda 5). U0T fora. Extremos esperam o QM/QMc/LOCI. Inventário de tudo:
  `registro/TRATAMENTOS_POR_PONTO.md`.
- **Feito:** M2r (recuo para o M0 no Parnaíba) passa na conferência de 2026 (`pesquisa/resultados_sab_v2/TRATAMENTO_M2.md`);
  degrau de 2015 não é especial, o lado é o GLDAS (`pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md`).
- **Resultado do `sab_v2_tratamentos_fx` (02h36, `pesquisa/resultados_sab_v2/TRATAMENTO_F2_EXTREMOS.md`):**
  - **F2: nenhum candidato (F2, F2o, F2r) passa na metade de escolha** (342 automáticas): o |viés| mensal do Brasil não
    melhora com IC inteiro do lado bom. Pela regra fixada antes (emenda 5, item F), **fica o F0 com aviso**. Isso muda a
    decisão de 01h29, que valia para a amostra inteira; **a decisão final é do responsável à noite** (seguir a regra, que
    é o que está registrado, ou rever a emenda com justificativa escrita).
  - **Extremos: entra o QMc** (erro do p99 do Brasil 37,2% → 31,6%, −5,7 pontos, IC −7,2 a −4,2; |viés| mensal neutro;
    correlação igual). QM e LOCI caem mais no p99, mas têm veto no |viés| mensal.
- **`m2_pixels` (ok 06h41, `pesquisa/resultados_sab_v2/M2_PIXELS.md`): NÃO passa.** 12,0% dos pixel-meses cortados pela
  física (M2 > precipitação; limite 5%), 7,0% no limite do modelo (limite 5%), Nordeste em direção oposta às bacias. O
  asset do M2 no SAB_SIM não sai; o M2r vale nas bacias, mas na grade o escoamento fica no M0 até um M2 que respeite a física.
- **Relatório completo:** `registro/RESULTADOS_DETALHADOS_2026-12-04.md`.
- **Emenda 6 (04/12 07h18–07h32; regras fixadas antes):** extremos com o **LOCI95c** (substitui o QMc); umidade com o
  **U0b** (viés contra o SMAP tirado); F2h, F2reg, M2g e U0Tn não passam; K19: EQM recomendado ao motor para Tmax, Tmin,
  UR, radiação e vento. Tudo junto, com recomendação: `registro/RELATORIO_UNICO_2026-12-04.md`.
- **Depois (não está na fila, de propósito):** o asset do M2 no SAB_SIM só se o `m2_pixels` passar nas três
  conferências da emenda 5; o viés seco da umidade contra o SMAP; o D36 refeito; o QC das estações que mais pioram.
  Cada um com regra fixada antes. O SAB_V2 é gravado uma vez, com o pacote fechado e o "pode gravar".

## 5. Avisos
Toda tarefa da fila comenta na issue #25 ao terminar ou falhar (mencionando o responsável). O vigia das cadeias
(`rotinas/conferencia/vigia_fila.py`, a cada 3 h pela `rotina_encadear.yml`) avisa cadeia parada ou rodada travada e
chama de novo a cadeia parada (até 3 vezes em 24 h).

## 6. PRONTO PARA A NOITE (04/12/2026, ~02h30; preparado, NADA executado)

**Descoberta importante:** o motor diário V1.7 refaz sozinho todo dia provisório com versão diferente da dele
(`status_dia` do 05b: "provisórios acompanham sempre a versão atual"). Se a troca fosse feita com o motor V1.7, na noite
seguinte (23h07) ele regravaria todos os dias V1.8 como V1.7. Por isso a troca só roda com o motor **V1.7b** no ar.

**O que foi preparado:**
- `rotinas/gravacao/gravar_v18.py` (sab-pedidos): `ensaio` (só lê) → `backup` → `conferir_backup` → `trocar`, e `voltar`
  para desfazer. Travas: "pode gravar" (arquivo `rotinas/gravacao/AUTORIZACAO_GRAVAR_V18.txt`, 1ª linha `pode gravar`),
  backup conferido, motor aceitando a V1.8 (lê o `rodar_motor.py` do sab-motor), só ids `SAB_2026_*` (histórico nunca),
  só os dias que ainda estão como foram congelados (provisória ERA5, V1.7). Testes: `testes/teste_gravar_v18.py`.
- Tarefas na fila: `gravar_v18_ensaio` (só lê; rodada de conferência já disparada), `gravar_v18_backup`,
  `gravar_v18_conferir_backup`, `gravar_v18` (fora da janela do motor). Depois do `gravar_v18` ok, o encadeamento
  dispara `conferencia_v18_gravada,k16` (agora só nos dias trocados).
- **sab-motor, PR em rascunho "Motor V1.7b"**: as mesmas contas da V1.7, mas mantém os dias provisórios V1.8
  (`ALGORITMOS_PROVISORIOS_ACEITOS`). SHA-256 novo, lançador 2026.12.04, testes ok. Juntar não muda nada enquanto não
  houver dia V1.8 no SAB_V1.

**O que a V1.8 cobre e o que não cobre:** troca os ~327 dias provisórios ERA5 de 2026 congelados em 23/11 (os do
SAB_SIM/V18S, já medidos contra ANA, INMET e SMAP). Os dias novos depois do congelamento e a previsão continuam saindo
na V1.7 até o motor V1.8 (as correções da V18S portadas para dentro do motor: fator da precipitação por região com
interpolação diária e transição suave, vento do Nordeste, ETo refeita, escoamento E3 + R2). O motor V1.8 é trabalho
próprio (com simulação e prévia antes, como manda o README do sab-motor). A coluna `Versao_Algoritmo` mostra a versão de
cada dia.

**Passo a passo da noite (na ordem; cada passo é seu):**
1. Ler `rotinas/gravacao/GRAVAR_V18.md` (resultado do ensaio: quantos dias, amostra igual à E0, motor).
2. Juntar o PR do sab-motor (V1.7b) na `main` do sab-motor.
3. Dar o "pode gravar": criar `rotinas/gravacao/AUTORIZACAO_GRAVAR_V18.txt` no branch validacoes-2 com a 1ª linha
   `pode gravar` (ou pedir ao Claude, que cria com o seu nome, data e a mensagem).
4. Disparar a cadeia `so=gravar_v18_backup,gravar_v18_conferir_backup,gravar_v18` (Actions → Rotina - Conferência
   final (fila) → Run workflow) ou pedir ao Claude. Ela avisa na issue #25 a cada passo; a conferência e a K16 vêm sozinhas.
5. Com a conferência ok: juntar o PR #30 (precipitação no lugar de chuva) e colar o painel `_PRONTO` no Code Editor.
6. Se algo der errado: `gravar_v18.py voltar` (copia de volta da cópia de segurança; precisa do mesmo "pode gravar").
