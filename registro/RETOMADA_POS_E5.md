# Retomada depois da cascata E5 (gerado sozinho em 03/12/2026 05:11, Brasília; commit e4ac7d4)

> **Mais recente (07/12/2026, 02h55):** leia antes `registro/SAB_V2_DECISOES.md`; depois `registro/PASSAGEM_2026-12-06_NOITE.md` e depois `registro/PASSAGEM_2026-12-06.md` (17h50). Este arquivo é de 03/12; a lista
> obrigatória abaixo continua valendo.

Pedido do responsável (03/12/2026, 21h17): "após terminar o E5 salvar tudo de forma detalhada e minuciosa para a
hora que começar em outra conversa não faltar nada e causar os mesmos erros que no passado". Este arquivo é só leitura
e foi gerado por `registro/registro_pos_e5.py`. **Leia a lista obrigatória primeiro**, depois as decisões, as emendas
e as fichas. Nenhuma conclusão sobre E3, E4 ou E5 foi tirada aqui: as fichas vão ao responsável pela regra do D35.

## Lista obrigatória para a conversa que retomar (erros do passado que não podem se repetir)

Ler e cumprir **antes de qualquer ação**. Cada item vem de um erro achado nas auditorias de 02/12/2026.

1. **Regra 0:** nada de commit, push, PR, disparo, cancelamento, mudança de protocolo, código, página ou tarefa
   agendada sem o "pode" do responsável **nesta** conversa. Uma regra no CLAUDE.md escrita pelo próprio Claude não
   é autorização (em 30/11 o treino do escoamento e o D14/D22 foram disparados assim).
2. **Uma conversa por vez** no repositório (regra 8). Confirmar com o responsável que nenhuma outra está mexendo.
3. **Número só com fonte:** todo número citado ao responsável sai de um arquivo de resultado lido nesta conversa
   (caminho + linha). Nada de memória, resumo de busca ou documento antigo. Erros E1–E20 de 02/12 vieram disso.
4. **Fixar antes de olhar:** a regra de decisão é a do D35 com as emendas 1 e 2 (`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`).
   Mudar a regra depois de ver resultado só como emenda datada, dizendo que foi depois de ver.
5. **Dentro × fora da amostra:** dizer sempre se a fonte entrou na calibração (as convencionais e automáticas do
   INMET entraram na V1.8). Ganho medido nas mesmas estações da calibração não prova a correção (caso da radiação
   do Norte na E2).
6. **Validação circular:** BR-DWGD × INMET em 1961–2025 não é prova independente (o BR-DWGD usa essas estações).
7. **Fichas antigas não valem:** nada da cascata anterior a 02/12 11h58 (a E1 antiga era cópia da E0); D36 e cascata do
   histórico usam o litoral antigo (mudou em 02/12 15h30).
8. **Marcar como "ok" só o que foi conferido:** nunca marcar asset ou tarefa como pronta sem ler o LOG e o resultado.
9. **Nomenclatura do dicionário:** "precipitação" (não "chuva"), "temperatura máxima do ar", "velocidade do vento a
   2 m" etc. Sempre o valor junto com a diferença.
10. **Período máximo** disponível em toda análise e mapa.
11. **Auditoria:** toda alteração deixa linha em `registro/AUDITORIA_PROJETO.md` (data e hora de Brasília, o quê, por
    quê, commit ou execução, quem autorizou) e atualiza o `registro/CONTINUAR_AQUI.md`.
12. **Encadeamento:** decidido desligar depois da E5 (02/12 21h14); a tarefa `pos_e5_desligar` faz isso sozinha na
    sequência pós-E5 (autorizada 02/12 22h23). Confirmar com o responsável se ele quer manter só o painel.
13. **Passo 3 autorizado (02/12 21h14) e automatizado (02/12 22h23):** `pos_e5_decidir` → `v18e_ensaio` → `v18e_asset`
    → `v18e_testes` no SAB_SIM. Não inclui gravar no SAB_V1 (isso precisa do "pode gravar").
14. **Horário:** conferir a data com `TZ=America/Sao_Paulo date` (em 02/12 anotações saíram como "03/12" por engano).
15. **Medida certa para o que se quer provar:** o |viés| do conjunto num estrato não enxerga ganho dentro do estrato;
    p por contagem com 1.000 sorteios não passa no Holm de família grande; método novo só depois de teste sintético
    com controle positivo (lições da emenda 3).

## Decisões em vigor (cópia do topo do CONTINUAR_AQUI.md)

#### 🧭 COMECE AQUI — estado em 02/12/2026, ~23h20 (Brasília) — leia este bloco inteiro antes de agir

O responsável conferirá tudo em 03/12 e abrirá uma **conversa nova**. Este bloco junta o que está rodando, onde sai cada
resultado, as decisões de 02/12 com o horário certo, a regra em vigor, o que falta e os erros a evitar. Os detalhes
estão nos dois blocos logo abaixo ("Sequência automática pós-E5" e "Decisões de 02–03/12") e em
`registro/AUDITORIA_PROJETO.md` (uma linha por alteração, a mais nova no topo). Se `registro/RETOMADA_POS_E5.md` já
existir, ele é mais novo que este bloco: leia-o primeiro.

**Horários:** tudo em Brasília (UTC−3). Em 02/12 algumas anotações saíram com a data "03/12 ~21h" por engano; foram
corrigidas para 02/12 às 23h10 (commit 2b785bb). Para saber a hora certa: `TZ=America/Sao_Paulo date`.

##### 1. O que está rodando no GitHub (branch `validacoes-2`, aba Actions) e onde ver

| Item | Estado às 23h18 de 02/12 | Onde ver o resultado | O que acontece depois |
|---|---|---|---|
| Cascata 2026 E0 → E5 no SAB_SIM (cadeia longa `cascata_e0_asset…cascata_e5_testes`) | E0, E1 e E2 ok; **E3 asset ok** (23h09, 138 min); **E3 testes rodando** desde 23h10; E4 e E5 pendentes (cada asset levou de 2h20 a 3h10) | `pesquisa/resultados_cascata/E3.md`, `E4.md`, `E5.md`, `VEREDITOS.md`; estado em `rotinas/conferencia/fila_estado_cascata_e0_asset_…_cascata_e5_testes.json`; LOGs em `rotinas/conferencia/logs/` | Segue sozinha até a E5 (decisão de 20h53). Nada grava no SAB_V1 |
| Sequência automática pós-E5 (até o passo 3 do plano) | Esperando `cascata_e5_testes` ok; linha com "autorizado" no `rotinas/conferencia/encadeamento.json`. **03/12 04h35:** a pedido do responsável, o Claude dispara à mão a `rotina_encadear.yml` assim que a E5 e os testes dela ficarem ok (conferências a partir das 05h15), sem esperar as 07h27 | `registro/RETOMADA_POS_E5.md`, `pesquisa/resultados_cascata/DECISAO_V18.md` e `V18E_DECISAO.json`, `pesquisa/resultados_cascata/V18E.md` | O encadeamento (a cada 3 h, minuto 27 das horas UTC 1, 4, 7…) dispara `registro_pos_e5` → `pos_e5_desligar` (desliga a `rotina_encadear.yml`) → `pos_e5_decidir` (`pesquisa/cascata/decidir.py`, λ por região e clima) → `v18e_ensaio` → `v18e_asset` (SAB_SIM/V18E) → `v18e_testes` (contra a E0). Cada passo só começa se o anterior ficou ok. **Para antes do SAB_V1** |
| Aviso pelo bot | Issue #25 aberta ("Lembrete: avisar quando a cascata 2026 terminar a E5") | Comentários do github-actions[bot] na issue #25 | `rotinas/conferencia/aviso_issue.py` comenta quando uma tarefa vigiada (`cascata_*`, `registro_pos_e5`, `pos_e5_*`, `v18e_*`) falha ou quando `cascata_e5_testes` / `v18e_testes` termina ok |
| **Fase A dos modelos alternativos** (D35, emenda 3; cadeia própria `so=alternativas_fase_a`) | **Terminou ok às 23h19** (execução 47017062002, 12 min). **Decisão: nenhum modelo alternativo cumpre a regra da emenda 3 em nenhum estrato** (resumo logo abaixo da tabela) | `pesquisa/resultados_alternativas/FASE_A.md` (seção "Decisão" e tabelas por variável e fonte), `fase_a.csv`, `fase_a_intensidade.csv`, `fase_a.json` (escolhas por bloco); LOG `rotinas/conferencia/logs/alternativas_fase_a.txt` | Resultado é **proposta** para a fase B (levar um modelo para a grade), que só roda depois da E5 e com novo "pode". Não muda a cascata, o passo 3, o SAB_SIM nem o SAB_V1 |
| Resolução (`so=resolucao`, aberta pela outra conversa) | Rodando desde 22h38 (MODIS Terra, Aqua e MOD16 com amostra de 12 meses) | `pesquisa/resultados_resolucao/RESULTADOS.md` | — |
| Painel e resumo | Atualizados sozinhos a cada 3 h | `registro/PAINEL_FILA.md`, `registro/RESUMO_RESULTADOS.md` | — |

**O que a fase A mostrou** (lido em `pesquisa/resultados_alternativas/fase_a.csv` e `FASE_A.md`, 2026 até 23/11, fora
da amostra):
- **Nenhuma proposta.** O caso mais perto foi o RK nas automáticas do Centro-Oeste (94 estações): a mediana do |viés|
  por estação cai de 22,3% (FR) para 18,3%, ou seja −4,1 pontos (IC −7,5 a −0,8). Mas o p de Holm foi 0,69, e o caso não
  passa.
- **Radiação solar (convencionais, 49 estações):** o fator regional fora da amostra piora a estação típica. No Brasil,
  a mediana vai de 3,2% (F0) para 4,3% (FR). No Norte (9 estações), vai de 2,5% para 5,0%, enquanto o conjunto do Norte
  melhora de 5,0% para 1,4%. É o mesmo padrão da contradição E2 × D36: o fator acerta a soma regional e erra as estações.
  Isso reforça o padrão "sem fator" na radiação.
- **Precipitação, frequência e dias fortes (só relatado):**
  - Sem correção, o SAB tem dias ≥ 1 mm demais: +12,6 pp nas convencionais e +12,3 pp nas automáticas.
  - Nos dias com ≥ 30 mm na estação, o SAB subestima de 60% a 65%.
  - Os fatores não mexem nisso. QM e LOCI zeram o erro de frequência e reduzem a subestimativa dos dias fortes para
    50–58%.
  - Ponto contra pixel de 0,1° explica parte da subestimativa. É candidato natural para o D35 de extremos e o SAB_V2,
    com emenda própria.
- **ANA no Sul (45 estações, independente):**
  - O fator regional treinado no INMET de 2026 piora a ANA. O |viés| do conjunto vai de 3,8% para 7,1%, e a mediana por
    estação de 17,1% para 18,4%.
  - Não é o fator da V1.8 (o D32 confirmou a V1.8 no Sul), mas merece conferência no passo 3.
- **Poucas estações completas em 2026:** 60 convencionais na precipitação, 49 na radiação e 61 no vento. Por isso vários
  estratos ficaram com menos de 10 e não decidiram.

Se precisar rodar a fase A de novo (por exemplo, depois da E3): ler o LOG, achar a causa, propor a correção e **pedir o "pode"** antes de mudar código ou disparar de
novo. Ela lê a E0 nos pontos do cache da cascata (artefato `grandes/cascata/v2/E0/<versão>`); se o cache não vier,
lê no Earth Engine por `reduceRegions` (só leitura, nada exportado). Como referência (`CASC`), lê a E1 e a E2, e a E3 só se
`E3.md` já existir quando ela chegar nesse ponto.

##### 2. Decisões do responsável em 02/12 (horário de Brasília)

| Hora | Decisão | Onde ficou |
|---|---|---|
| ~20h20 | Corrigir os erros E1–E20 nos 3 documentos do Claude ("Decisões pendentes", "O que falta", "Regra científica") | Documentos (links no item 7) |
| 20h50 | "Pode" para anotar a auditoria independente no GitHub | AUDITORIA, seção "Auditoria independente de 02/12 (noite)" |
| 20h53 | Cascata E0 → E5 **segue até a E5**; o D27 ("para no passo 1") vira critério da decisão final da V1.8 | Bloco "Decisões de 02–03/12", item 1 |
| 21h04 | Executar o plano "SAB: plano para fechar do histórico à previsão", começando nesta conversa | Plano (item 7) |
| ~21h10 | **Emenda 1 do D35** (regra por estrato) e, no cartão "3 pontos + piora significativa", **emenda 2** (veto só com piora > margem **e** IC inteiro acima de zero; sensibilidade 1, 2, 4, 5 pontos) | `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` |
| 21h11 | Salvar todas as decisões para continuar na conversa principal | Bloco "Decisões de 02–03/12" |
| 21h14 | "Sobre a decisão 1 e 3 ok, a 2 deixa como está": encadeamento **ligado até a E5 e desligado depois**; chave PIX **fica como está** no `Codigo.gs`; **"pode" para o passo 3** (rodada estratificada da V1.8 no SAB_SIM depois da E5) | Bloco "Decisões", lista "Falta decidir" itens 1 a 3 |
| 21h17 | Agendar no GitHub o registro detalhado pós-E5 | `registro/registro_pos_e5.py`, tarefa `registro_pos_e5` |
| 22h22–22h24 | Aviso pelo bot na issue #25 e **sequência automática pós-E5 até o item 4** (para antes de gravar no SAB_V1) | Bloco "Sequência automática pós-E5"; `pesquisa/cascata/decidir.py` |
| ~22h45 | Cartão "Fixar e rodar a fase A": **emenda 3 do D35** e comparação de modelos alternativos nos pontos, sem exportar no Earth Engine | Emenda 3; `pesquisa/cascata/alternativas.py`; tarefa `alternativas_fase_a` |
| 23h11 | Pergunta "posso desligar que ele continua?": sim, tudo roda no GitHub sem depender da conversa | — |
| 23h16 | Atualizar todo o GitHub de forma detalhada para retomar em conversa nova (este bloco) | Este bloco |

##### 3. Regra de decisão em vigor (`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`)
- **D35** (quadro de evidências), com estratos de região, clima pela aridez, altitude, litoral, estação do ano e mês.
  Bootstrap de 1.000 sorteios, semente 20261201.
- **Emenda 1:**
  - Brasil com IC 95% abaixo de zero.
  - Decidem a região e o clima. Estrato com menos de 10 estações não decide sozinho.
  - Estrato vetado: sem correção ou com fator encolhido λ ∈ {0; 0,25; 0,5; 0,75}, escolhido por CV em blocos de 5°.
  - Decidem as fontes independentes (ANA, vazão, SMAP). O INMET entrou na V1.8, então decide só onde não há outra fonte.
  - Selo alta, média ou experimental.
- **Emenda 2:**
  - Veto só quando a piora passa de 3 pontos (KGE 0,05; ubRMSE 0,005 m³/m³) **e** o IC fica inteiro acima de zero.
  - Os 3 pontos são convenção do projeto, não da literatura.
- **Emenda 3 (fase A):**
  - Candidatos: F0, FR (referência), FK, FRK, FS, QM, LOCI e RK. CV espacial aninhada, com escolha por região e por clima.
  - **Melhora** pela mediana do |viés| por estação; **veto** pelo |viés| do conjunto. Holm com p pela aproximação normal do bootstrap.
  - A ANA confere de forma independente no Sul.
  - Dois ajustes vieram do teste sintético, antes de qualquer dado real, e estão escritos na emenda.

##### 4. O que o responsável precisa decidir ou fazer (nada bloqueia esta noite)
1. Em 03/12: ler os comentários da issue #25, `E3.md`/`E4.md`/`E5.md`, `FASE_A.md` e, se a sequência já tiver chegado
   lá, `DECISAO_V18.md` e `V18E.md`.
2. **"Pode gravar"** no SAB_V1 (passo 4 do plano: simulação final, K16, D5/D6): só com autorização explícita.
3. **Fase B** dos modelos alternativos: a fase A **não propôs nada**, então não há o que levar à grade por enquanto. Ler `FASE_A.md` e decidir se vale a fase A2 (novas fontes) ou um D35 de extremos com QM/LOCI (dias fortes e frequência).
4. Depois da E5 o encadeamento desliga sozinho (`pos_e5_desligar`) e o painel a cada 3 h para junto. Decidir se quer
   manter só o painel.
5. Conferir (não é decisão): "5.570 municípios" na página × 5.506 polígonos GAUL no painel.
6. Piloto acima de 15 dias: emissão de 03/12 08h17 com o vento sob aviso, como o D16 decidiu (sem mudança).

##### 5. Pendências fora desta rodada (cada uma precisa de "pode" próprio)
- **D36 refeito** com o fator da V1.8 e o litoral novo (o D36 atual usa o litoral antigo, mudado em 02/12 15h30).
- **Semiárido com fator próprio por clima.**
- **E3 + R2 no histórico**: os meses com escoamento acima da precipitação sobem de 4,6% para 7,8%. Só nos climas úmidos. **Conferido em 03/12 04h20** (`pesquisa/conferencias/ESCOAMENTO_ACIMA_PRECIPITACAO.md`): é defasagem entre meses; no ano hidrológico cai para 0,01% (H0 0,18%); a vazão observada passa a precipitação do mês em 16,65% dos meses. O teste mensal não mede erro físico do subsuperficial; usar balanço de 6–12 meses.
- **Contradição da radiação solar no Norte (E2 × D36):**
  - Na E2, a soma do Norte cai de 5,0% para 1,2% e a ETo melhora (IC −2,3 a −0,5). Mas é dentro da amostra, nas
    mesmas estações que calibraram o fator.
  - No conjunto, a mudança é −1,2 com IC de −1,9 a +1,1: 4 estações melhoram e 5 pioram.
  - O D36, fora da amostra, piora as estações do Norte de 2,5% para 6,8%.
  - O Norte tem só 9 estações (menos de 10).
  - Padrão: sem fator. O λ é testado no passo 3, e a fase A compara as alternativas.
- **Vento do Nordeste × 0,825:** esperar a ficha da E3 (`E3.md`).
- **U0T** (emenda 1 do D13; GLDAS por década).
- **Fase A2**, com emenda própria antes de rodar:
  - MERGE ou CHIRPS como covariável da precipitação;
  - CERES ou nuvens do MODIS na radiação;
  - rugosidade pelo MapBiomas no vento (FAO-56);
  - mapeamento de CDF contra o SMAP (falta o SMAP diário por ponto);
  - balanço no escoamento.
- **Referências citadas de memória, a conferir antes de qualquer texto final:** Gudmundsson et al. 2012 (QM), Schmidli et
  al. 2006 (LOCI), Hengl et al. 2007 (regressão-krigagem), Rozante et al. 2010 (MERGE), Reichle e Koster 2004 (CDF),
  Beck et al. 2016, Ringard et al. 2017, Habib et al. 2014, Roberts et al. 2017 (CV espacial), DelSole e Tippett 2014,
  Wilks, Middleton e Thomas 1997 (aridez).
- **Passos 4 a 8 do plano:** simulação final e "pode gravar"; SAB_V2; previsão (D8 por região e prazo, estendida com
  C3S e RPSS); referências novas (CEMADEN 21/12, PML-V2/GLEAM, SMAP L4); selo.

##### 6. Erros a evitar (lista completa de 13 itens em `registro/registro_pos_e5.py`, copiada no `RETOMADA_POS_E5.md`)
1. **Regra 0:** nada muda sem o "pode" do responsável **nesta** conversa. Uma regra escrita pelo próprio Claude não é
   autorização.
2. **Uma conversa por vez** no repositório (regra 8). Antes de mexer, confirmar que nenhuma outra está mexendo.
3. **Número só com fonte lida nesta conversa** (caminho e linha). Os erros E1–E20 vieram de números de memória.
4. **Fixar a regra antes de olhar.** Mudança depois de ver resultado entra como emenda datada.
5. **Dentro × fora da amostra:** o INMET entrou na V1.8. A validação BR-DWGD × INMET em 1961–2025 é circular.
6. **Fichas da cascata anteriores a 02/12 11h58 não valem.** O D36 e a cascata do histórico usam o litoral antigo.
7. **Só marcar "ok" depois de ler o LOG e o resultado.**
8. **Nomenclatura do dicionário:** "precipitação", "temperatura máxima do ar", "velocidade do vento a 2 m". Valor sempre
   junto com a diferença. Usar o período máximo disponível.
9. **Toda alteração vai para a AUDITORIA** (com data e hora de Brasília) e atualiza este arquivo.
10. **Novo (02/12):** conferir a data com `TZ=America/Sao_Paulo date`. O relógio do contêiner está em UTC e em 02/12
    deu "03/12".
11. **Novo (02/12):** antes de apontar conflito, ler o código. O `encadear.py` já exigia "autorizado" desde 30/11, e o
    achado 3 da auditoria estava errado.
12. **Novo (02/12):**
    - O |viés| do conjunto num estrato não enxerga ganho dentro do estrato, porque os erros das estações se cancelam.
    - Com 1.000 sorteios, o p por contagem nunca passa no Holm de uma família grande.
    - Em métodos novos, rodar um teste sintético com controle positivo antes dos dados reais.
13. **Acesso (contêiner do Claude):**
    - A API de conteúdo do GitHub (PUT) é bloqueada pelo proxy. Grave com `git clone` e `git push` no `validacoes-2`.
    - `gh api` com POST em `actions/workflows/rotina_conferencia.yml/dispatches` funcionou (23h06).
    - Os artefatos `grandes/` não descem para o contêiner da conversa.

##### 7. Documentos e arquivos de referência
- **Documentos do Claude** (privados; abrir logado na conta do responsável):
  - Plano "SAB: plano para fechar do histórico à previsão": https://claude.ai/artifact/9KkXAbGtT8aGj875dni29p
  - "Decisões pendentes": https://claude.ai/artifact/UybWtCmeM7EfveSG8HrF3q
  - "O que falta": https://claude.ai/artifact/9Y5Fsi5KBXzuHBQHqKMfUo
  - "Regra científica": https://claude.ai/artifact/VyNiTKepoXuy1RS8vp8J6G
- **Arquivos do projeto do Claude** (fora do GitHub, pasta `auditoria/` dos arquivos do projeto):
  - `leitura_sequencial.md` (leitura completa das 3 conversas da outra conta);
  - `AUDITORIA_INDEPENDENTE_2026-12-02.md`;
  - `AUDITORIA_PONTA_A_PONTA_2026-12-02.md`.
- **No repositório:**
  - `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (regra e emendas 1 a 3);
  - `pesquisa/resultados_cascata/` (fichas E0–E5, VEREDITOS, DECISAO_V18, V18E);
  - `pesquisa/resultados_alternativas/` (fase A);
  - `registro/PAINEL_FILA.md`, `registro/RESUMO_RESULTADOS.md` e `registro/AUDITORIA_PROJETO.md`;
  - `registro/LINKS.md` (todos os links).

#### 🔎 DECISÕES DE 02–03/12 (auditoria independente e plano) — LEIA PRIMEIRO (atualizado 02/12, ~21h15 Brasília; antes escrito 03/12 por engano)
Feito pela conversa da auditoria independente (conta principal). Detalhes: `registro/AUDITORIA_PROJETO.md` (linhas de
02/12 20h20 a 02/12 21h15 e seção "Auditoria independente de 02/12 (noite)"). **O trabalho volta para a conversa
principal** (pedido do responsável, 02/12 21h11). Uma conversa por vez no repositório (regra 8).

**Decidido pelo responsável**
1. 02/12 20h53: a cascata E0 → E5 **segue até a E5** no SAB_SIM; o D27 ("para no passo 1") entra como critério na
   decisão final da V1.8.
2. 02/12 21h04: executar o plano "SAB: plano para fechar do histórico à previsão (03/12/2026)" (documento do Claude;
   resumo abaixo).
3. 02/12 ~21h10: **emenda 1 do D35** (`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`): regra de decisão por estrato. Brasil com
   IC 95% abaixo de zero; estratos que decidem = região (5) e clima por aridez (5); estrato vetado fica sem correção ou
   com fator encolhido λ ∈ {0; 0,25; 0,5; 0,75} por validação cruzada; estrato com < 10 estações não decide sozinho;
   fontes independentes decidem; selo de confiança (alta, média, experimental) no dicionário. Fixada depois das fichas
   E0–E2 e antes das E3–E5.
4. 02/12 21h10: **emenda 2 do D35**: veto só se a piora passar da margem (3 pontos; 0,05 de KGE; 0,005 m³/m³ de
   ubRMSE) **e** o IC 95% da piora no estrato ficar inteiro acima de zero; cada ficha mostra a sensibilidade com margens
   de 1, 2, 4 e 5 pontos (só informação). Os 3 pontos são convenção do projeto (D32, D27, D30), não da literatura.

**Veredito da auditoria (a confirmar pelo responsável no "pode gravar")**
- Histórico 1961–2025 (SAB_V1) intocado. Precipitação 2026: V1.8 por região (D29 −4,6 pontos, IC −5,7 a −3,5; D32 no Sul).
- Radiação do Norte: **sem fator como padrão**; no passo 3 testar o fator encolhido (λ). A E2 melhora a soma do Norte
  (5,0% → 1,2%) e a ETo (IC −2,3 a −0,5), mas contra as mesmas estações que calibraram o fator; na radiação o IC do
  conjunto cruza o zero (−1,9 a +1,1; 4 melhoram, 5 pioram); o D36 fora da amostra piora as estações do Norte
  (2,5% → 6,8%); o Norte tem 9 estações (< 10).
- Extremos: X1 com aviso. Sem fusão com pluviômetros na V1.8. D15, D19 e D20 como estão. T2 no SAB_V2. Aviso no semiárido.
- Ainda não concluídos: vento do Nordeste × 0,825 (esperar a E3), E3 + R2 no histórico (meses com escoamento acima
  da precipitação sobem de 4,6% para 7,8%), U0T (emenda 1 do D13, GLDAS por década).
- Os erros E1–E20 dos documentos "Decisões pendentes", "O que falta" e "Regra científica" foram corrigidos (02/12 ~20h20).
- Não usar fichas da cascata anteriores a 02/12 11h58 (a E1 antiga era cópia da E0).

**Plano (ordem)**: 1 regra (feito: emendas 1 e 2) → 2 cascata até a E5 (rodando) → 3 rodada estratificada da V1.8 no
SAB_SIM (precipitação FR + Sul encolhido + semiárido por clima; radiação sem fator e teste de λ; vento do NE só se a E3
confirmar; escoamento com limite físico (superficial do dia ≤ precipitação do dia) e E3 + R2 só nos climas úmidos;
ETo recalculada; D36 refeito com o fator da V1.8 e o litoral novo) → 4 simulação final, K16, D5/D6 e "pode gravar" →
5 SAB_V2 (degraus do vento, X2c por região, T2, U0T, E3 + R2 por clima) → 6 previsão (D8 por região e prazo;
estendida com novos preditores e C3S, RPSS) → 7 referências novas (CEMADEN 21/12, PML-V2/GLEAM, SMAP L4) → 8 selo.
O passo 3 em diante muda código e dispara a fila: **cada um precisa de "pode"**.

**Falta o responsável decidir**
1. ~~Encadeamento~~ **Decidido (02/12 21h14): ligado até a E5, desligar depois** (recomendação aceita). Correção da auditoria: o `encadear.py` já respeita a
   regra 0 (só dispara linha com "autorizado" preenchido; a única linha, D13, está vazia), então ele não dispara nada
   sozinho. A cadeia da cascata termina sozinha na E5 (é a própria fila, autorizada em 02/12 20h53). Ao desligar
   depois da E5, o painel da fila (a cada 3 h) para junto; avaliar se vale manter só o painel.
2. ~~Chave PIX~~ **Decidido (02/12 21h14): fica como está** no `Codigo.gs`.
3. ~~"pode" para o passo 3~~ **Autorizado (02/12 21h14): rodada estratificada da V1.8 no SAB_SIM depois que a E5
   terminar**, executada pela conversa principal, com ensaio curto antes da cadeia longa e cada mudança anotada na
   AUDITORIA. Não inclui gravar no SAB_V1 (isso segue precisando do "pode gravar").
4. Piloto acima de 15 dias: o vento sai na emissão de 03/12 08h17 com aviso, como o D16 decidiu (sem mudança).
5. Conferir (não é decisão): "5.570 municípios" na página × 5.506 polígonos GAUL no painel.
6. **Agendado (02/12 21h20, pedido do responsável às 21h17):** quando `cascata_e5_testes` ficar ok, o encadeamento
   (a cada 3 h) dispara a tarefa `registro_pos_e5` (`registro/registro_pos_e5.py`, só leitura), que gera
   `registro/RETOMADA_POS_E5.md`: lista obrigatória contra os erros do passado, decisões, emendas do D35, fichas E0–E5,
   estado de todas as tarefas, resumo dos resultados e últimas linhas da auditoria. Depois disso, desligar o
   encadeamento (decisão de 21h14), com o "pode" do responsável.
7. **Fase A dos modelos alternativos (02/12 ~23h, cartão "Fixar e rodar a fase A"):** emenda 3 do D35 em
   `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (lista fixa F0, FR, FK, FRK, FS, QM, LOCI, RK; validação aninhada por blocos de
   5°; melhora pela mediana do |viés| por estação, veto pelo conjunto; Holm; ANA como checagem independente no Sul).
   Script `pesquisa/cascata/alternativas.py` (teste sintético ok), tarefa `alternativas_fase_a` na fila em cadeia
   própria, em paralelo com a cascata; só lê a E0 nos pontos (nada exportado no Earth Engine). Resultado em
   `pesquisa/resultados_alternativas/FASE_A.md` = **proposta** para a fase B (depois da E5, com novo "pode"); não muda
   a cascata, o passo 3, o SAB_SIM nem o SAB_V1. Fase A2 (MERGE/CHIRPS, CERES/MODIS, MapBiomas, SMAP diário) fica
   para depois, com emenda própria.

## Regra de decisão em vigor (cópia das emendas do D35)

#### Emenda 1 (02/12/2026, ~21h10 de Brasília; antes datada 03/12 por engano): regra de decisão por estrato

Pedido do responsável em 02/12/2026 ("a literatura valida tratar de forma diferente locais onde afetam mais as
correções onde as demais melhoram"). Plano: documento do Claude "SAB: plano para fechar do histórico à previsão
(03/12/2026)". **Quando foi fixada:** depois das fichas E0, E1 e E2 da cascata e antes das fichas E3, E4 e E5. Para a E1
e a E2 a regra vale do mesmo jeito, mas a decisão delas deve dizer que foi aplicada depois de ver os resultados. Base:
correção estratificada ou regionalizada (Ringard et al. 2017; Habib et al. 2014), validação cruzada espacial (Roberts
et al. 2017) e comparações múltiplas (Holm, como no D29).

Uma correção entra num estrato só se cumprir A e B. Os itens C a F dizem o que fazer quando não cumpre.

- **A. Brasil:** a mudança no |viés| do conjunto (bootstrap do item 1, 1.000 sorteios, semente 20261201) tem IC 95%
  inteiro abaixo de zero.
- **B. Veto por estrato:** nenhum estrato que decide piora mais que a margem:
  - variáveis com |viés| em % da soma (precipitação, radiação solar, velocidade do vento a 2 m, ETo, ET real): **3 pontos**;
  - escoamento nas bacias: **3 pontos** de |viés| ou queda de **0,05** na mediana do KGE do estrato;
  - umidade do solo contra o SMAP: piora de **0,005 m³/m³** no ubRMSE mediano do estrato.
- **Estratos que decidem:** a região (5) e o clima pelo índice de aridez do item 2 (5 classes). Litoral × interior,
  altitude, estação do ano, mês e intensidade do dia **só são relatados**; não vetam, para não multiplicar comparações.
  Se um deles piorar mais que a margem, o caso ganha aviso no dicionário.
- **C. Estrato vetado:** a correção não entra nele. O estrato fica sem correção ou com o fator encolhido
  `λ·f + (1 − λ)·1`, com λ ∈ {0; 0,25; 0,5; 0,75} escolhido por validação cruzada por blocos de 5°, desde que o fator
  encolhido cumpra A e B no estrato.
- **D. Estrato pequeno:** com menos de **10** estações (ou 10 bacias, ou 10 pontos SMAP), o estrato não aprova nem veta
  sozinho. Ele segue a decisão da classe de clima a que pertence e recebe aviso.
- **E. Fonte que decide:** decidem as fontes independentes da calibração (ANA, vazão, SMAP; item 3). O INMET, que entrou
  na V1.8, decide só nas variáveis sem outra fonte (radiação solar, velocidade do vento a 2 m, temperaturas, umidade
  relativa) e aparece como apoio na precipitação.
- **F. Selo de confiança no dicionário** (por variável e período):
  - **alta:** validação independente cumpre A e B em todos os estratos que decidem;
  - **média:** cumpre A, com estratos vetados ou pequenos sob aviso, ou só tem validação circular (BR-DWGD × INMET em
    1961–2025);
  - **experimental:** sem referência independente, ou com referências que discordam no sinal.
- Cada ficha continua mostrando o quadro do item 1 ao 7 e, ao lado, o que a régua antiga diria e o que esta regra diz.

Esta emenda não muda código nem dados. A aplicação (rodada estratificada da V1.8 no SAB_SIM) é o passo 3 do plano e
grava só no SAB_SIM. O SAB_V1 só muda com o "pode gravar" do responsável.

#### Emenda 2 (02/12/2026, ~21h12 de Brasília; antes datada 03/12 por engano): veto só com piora significativa, e sensibilidade da margem

Escolha do responsável em 02/12/2026, 21h10 (cartão "3 pontos + piora significativa"), antes das fichas E3, E4 e E5.
Os 3 pontos são convenção do projeto (D32; D27 com +3 por região; D30 com 2), não um número da literatura. A literatura
pede que o limiar seja fixado antes e que se mostre se a decisão depende dele (comparação de desempenho: DelSole e
Tippett 2014; Wilks). Por isso o item B da emenda 1 passa a ser:

- **B (novo). Veto por estrato:** um estrato que decide só é vetado se as **duas** condições valerem:
  1. a piora estimada passa da margem da emenda 1 (3 pontos de |viés|; 0,05 no KGE mediano das bacias; 0,005 m³/m³ no
     ubRMSE do SMAP); **e**
  2. o IC 95% da piora no estrato fica **inteiro acima de zero** (bootstrap das estações, bacias ou pontos do próprio
     estrato, 1.000 sorteios, semente 20261201).
  Piora acima da margem com IC que cruza o zero não veta: o estrato entra com aviso.
- **Sensibilidade (só informação, não decide):** cada ficha mostra também a decisão de cada estrato com margens de
  1, 2, 4 e 5 pontos (no KGE: 0,02, 0,03, 0,07 e 0,08; no ubRMSE: 0,002, 0,003, 0,007 e 0,008 m³/m³). Se a decisão
  mudar com a margem, o caso é marcado na ficha e no dicionário.
- O resto da emenda 1 (A, C, D, E, F) continua igual.

#### Emenda 3 (02/12/2026, ~23h de Brasília): modelos alternativos nos estratos que pioram (fase A)

Pergunta do responsável (02/12, noite): "onde piora não tem como tentar outros tipos de modelos, o máximo possível para
tentar ajustar sem afetar os degraus que já decidimos?". Escolha no cartão: "Fixar e rodar a fase A". **Fixada antes de
qualquer resultado das alternativas** (o script `pesquisa/cascata/alternativas.py` foi escrito junto com esta emenda e
só foi testado com dados sintéticos). Base: correção por fator, mapeamento de quantis (Gudmundsson et al. 2012), LOCI
(Schmidli et al. 2006), regressão com krigagem dos resíduos (Hengl et al. 2007), validação cruzada espacial aninhada
(Roberts et al. 2017) e Holm. As referências foram citadas de memória e serão conferidas antes de entrar em texto final.

**O que a fase A é e o que não é.** Só compara, nos pontos de estação, modelos de correção que podem substituir o fator
da cascata num estrato. Não muda a cascata E0 → E5, nem o passo 3 (emendas 1 e 2), nem o SAB_SIM ou o SAB_V1. Não
exporta nada no Earth Engine (só lê valores nos pontos, que em geral já estão no cache da cascata). O resultado é uma
**proposta**; levar um modelo para a grade é a fase B, depois da E5, com novo "pode" do responsável.

- **Dados:** valores diários da **E0** (sem correção) nos pontos, em 2026 até o último dia ERA5. Precipitação contra
  INMET convencionais, INMET automáticas e ANA (Sul); radiação solar e velocidade do vento a 2 m contra as INMET
  convencionais. Na E0 a radiação e o vento são os mesmos da E1 e da E2, que só mexem antes deles. Precipitação com os
  meses marcados pelo controle de qualidade de `testes.marcar_qualidade` fora. Defasagem das automáticas e da ANA: a da
  E0 (`resultados_cascata/E0/outros.json`).
- **Medida:** a do D35. Por estação, Σ SAB corrigido ÷ Σ verdade nos meses completos (precipitação: soma, ≥ 28
  dias; radiação e vento: média mensal, ≥ 25 dias). Por estrato, duas leituras:
  - **melhora** pela **mediana do |viés| por estação** (um fator por estrato já zera o |viés| do conjunto no treino; o
    que um modelo alternativo pode ganhar é a diferença entre as estações de dentro do estrato);
  - **veto** pelo **|viés| do conjunto** (emenda 2: piora > 3 pontos com IC inteiro acima de zero).
  - Só relatado, não decide: na precipitação, erro na frequência de dias ≥ 1 mm e viés nos dias com ≥ 30 mm na estação.
- **Lista fixa de candidatos** (nada entra depois de ver resultado):
  - `F0` sem correção;
  - `FR` fator multiplicativo por região (Σ verdade ÷ Σ SAB do treino; é o tipo de correção da cascata e a
    **referência**);
  - `FK` fator por classe de clima (aridez);
  - `FRK` fator por região × clima (célula com menos de 10 estações no treino usa o `FR`);
  - `FS` fator por região × estação do ano, encolhido para o `FR` com peso n ÷ (n + 10) (n = estações da célula);
  - `QM` mapeamento empírico de quantis diário por região (99 quantis; na precipitação, dias secos pelo limiar que
    iguala a frequência de dias < 0,1 mm do treino; acima do último quantil, a razão do último quantil);
  - `LOCI` (só precipitação) por região: limiar de dia com precipitação que iguala a frequência de dias ≥ 1 mm do treino
    e fator que iguala a média dos dias com precipitação;
  - `RK` fator por estação: log(Σ verdade ÷ Σ SAB) do treino regredido em latitude, longitude, altitude, litoral e clima,
    mais os resíduos por inverso do quadrado da distância (vizinhos a até 500 km, mínimo de 3), fator limitado a
    0,5–2.
  - Só referência, não candidato: `CASC`, o valor da etapa da cascata que corrige a variável (E1 precipitação, E2
    radiação, E3 vento), quando o asset existir. No INMET é dentro da amostra (o INMET entrou na V1.8).
- **Validação sem sorte:**
  1. **Fora (teste):** blocos de 5° × 5°; cada bloco é previsto por modelos treinados só com as estações dos outros
     blocos.
  2. **Dentro (escolha):** no treino de cada bloco de fora, validação deixando um bloco de fora escolhe, **por estrato**,
     o candidato com a menor mediana do |viés| por estação. Duas escolhas separadas: por região (`SEL_R`) e por clima
     (`SEL_K`). Estrato com menos de 10 estações no treino fica com o `FR`.
  3. A escolha aninhada (`SEL_R`, `SEL_K`) é o que conta; o desempenho de cada candidato fixo sai só como informação.
  4. **Holm:** para cada variável e fonte, os testes "candidato melhor que o `FR`" (mediana do |viés| por estação) de
     todos os candidatos nos estratos que decidem formam uma família; bootstrap das estações (1.000 sorteios, semente
     20261201) e p unilateral pela aproximação normal (mudança ÷ desvio-padrão do bootstrap).
- **Regra (proposta para a fase B):** um modelo alternativo é proposto para um estrato (região ou clima) só se:
  1. a escolha aninhada for melhor que o `FR` no estrato, com IC 95% da mudança da mediana do |viés| por estação
     inteiro abaixo de zero, e o candidato escolhido na maioria dos blocos tiver p de Holm < 0,05 contra o `FR`;
  2. o |viés| do conjunto não piorar contra o `FR` nem contra o `F0` pela emenda 2 (piora > 3 pontos com IC inteiro
     acima de zero veta);
  3. o estrato tiver pelo menos 10 estações (emenda 1, item D);
  4. na precipitação, onde houver pelo menos 10 estações da ANA no estrato (Sul), a ANA (independente; modelos
     treinados no INMET e aplicados nas estações da ANA) não mostrar piora da mediana do |viés| por estação com IC
     inteiro acima de zero (emenda 1, item E).
  Sem modelo que cumpra tudo, o estrato fica com o que o passo 3 decidir (fator encolhido ou sem correção).
- **Ajustes feitos no teste sintético, antes de qualquer dado real** (registrados para auditoria): (a) no controle
  positivo (fator que muda com a latitude dentro de uma região), o |viés| do conjunto não via a melhora do `RK` (os erros
  das estações se cancelam), por isso a melhora passou para a mediana por estação e o conjunto ficou como veto; (b) com o p
  por contagem do bootstrap (mínimo 1/1001) o Holm de ~70 testes nunca passaria de 0,07, por isso o p usa a aproximação
  normal. Com os ajustes, o sintético propõe o `RK` no estrato com gradiente e nada nos estratos de fator constante.
- **Fase A2 (depois, precisa de leitura nova):** MERGE/CHIRPS como covariável da precipitação, CERES ou nuvens do MODIS
  na radiação, rugosidade pelo MapBiomas no vento (FAO-56), mapeamento de CDF da umidade do solo contra o SMAP (falta o
  SMAP diário por ponto) e balanço no escoamento. Cada uma entra com emenda própria antes de rodar.

##### Fase A (emenda 3): decisão da rodada

#### Decisão

Nenhum modelo alternativo cumpre a regra da emenda 3 em nenhum estrato que decide. Os estratos ficam com o que o passo 3 decidir (fator encolhido ou sem correção).

Dados: E0 nos pontos, 2026 até 23/11/2026; defasagem das automáticas 0 e da ANA 0 dia(s), as da E0.

## Fichas da cascata E0 → E5 (2026, SAB_SIM; nada no SAB_V1)

Para cada etapa: a ficha e os degraus. Aplicar a emenda 1 e 2 do D35 a cada variável corrigida na etapa, separando o
que é dentro da amostra (INMET) do que é independente (ANA, vazão, SMAP).

### E0: D34/D35, etapa E0: base (SAB_V1 de 2026, sem correção) (asset `projects/clima-492922/assets/SAB_SIM/E0`, 2026)

Arquivo completo: `pesquisa/resultados_cascata/E0.md`.

#### Ficha da etapa (para a decisão)

- E0 é a base.

<details><summary>Degraus da E0</summary>

#### Degraus

| Onde | Medida |
|---|---|
| 2025 → 2026 · pr_mm · Brasil | +9.10% |
| 2025 → 2026 · pr_mm · Norte | +1.14% |
| 2025 → 2026 · pr_mm · Nordeste | -17.26% |
| 2025 → 2026 · pr_mm · Centro-Oeste | -8.50% |
| 2025 → 2026 · pr_mm · Sudeste | +7.54% |
| 2025 → 2026 · pr_mm · Sul | +52.55% |
| 2025 → 2026 · rs · Brasil | +0.06% |
| 2025 → 2026 · rs · Norte | +14.39% |
| 2025 → 2026 · rs · Nordeste | +6.06% |
| 2025 → 2026 · rs · Centro-Oeste | +6.26% |
| 2025 → 2026 · rs · Sudeste | -4.10% |
| 2025 → 2026 · rs · Sul | -8.37% |
| 2025 → 2026 · u2 · Brasil | +2.75% |
| 2025 → 2026 · u2 · Norte | -2.11% |
| 2025 → 2026 · u2 · Nordeste | +17.38% |
| 2025 → 2026 · u2 · Centro-Oeste | -7.77% |
| 2025 → 2026 · u2 · Sudeste | -1.94% |
| 2025 → 2026 · u2 · Sul | -24.96% |
| 2025 → 2026 · et_potencial · Brasil | +2.09% |
| 2025 → 2026 · et_potencial · Norte | +16.60% |
| 2025 → 2026 · et_potencial · Nordeste | +8.92% |
| 2025 → 2026 · et_potencial · Centro-Oeste | +6.97% |
| 2025 → 2026 · et_potencial · Sudeste | -0.22% |
| 2025 → 2026 · et_potencial · Sul | -33.26% |

Dias medidos: só os de ERA5 (até 23/11/2026); os dias de previsão GFS ficam fora. Bacias: só os meses inteiros de ERA5.

</details>

### E1: D34/D35, etapa E1: precipitação (asset `projects/clima-492922/assets/SAB_SIM/E1`, 2026)

Arquivo completo: `pesquisa/resultados_cascata/E1.md`.

#### Ficha da etapa (para a decisão)

- **precipitação × conv** (corrigida nesta etapa): estratos que melhoram 24, que pioram 8; o pior: intensidade < 1 mm (+276.4 pontos). Pontos: 18 melhoram, 12 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: -4.7 pontos (IC 95% -6.4 a -2.9). Os que mais pioram: c:82890 (+53.9), c:82296 (+27.5), c:83097 (+15.3), c:82690 (+13.6), c:83446 (+13.2), c:83361 (+12.7), c:83377 (+12.3), c:83309 (+11.8).
- **radiação solar × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **velocidade do vento a 2 m × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **evapotranspiração de referência × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × auto** (corrigida nesta etapa): estratos que melhoram 27, que pioram 6; o pior: intensidade < 1 mm (+174.3 pontos). Pontos: 123 melhoram, 140 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: -5.4 pontos (IC 95% -6.1 a -2.2). Os que mais pioram: a:A819 (+7408.7), a:A837 (+117.1), a:A032 (+81.9), a:A901 (+80.3), a:A908 (+66.1), a:A871 (+64.2), a:A723 (+51.4), a:A027 (+45.6).
- **precipitação × ana** (corrigida nesta etapa): estratos que melhoram 12, que pioram 13; o pior: intensidade < 1 mm (+180.3 pontos). Pontos: 20 melhoram, 24 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +2.0 pontos (IC 95% -9.1 a +11.0). Os que mais pioram: n:3055019 (+1235.2), n:2956017 (+242.9), n:2651084 (+132.4), n:2950118 (+84.5), n:2852079 (+42.7), n:3054030 (+23.2), n:2851093 (+15.4), n:2551063 (+14.5).
- **umidade volumétrica do solo (0–5 cm) × smap**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **escoamento (superficial + subsuperficial) × bacias**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).

<details><summary>Degraus da E1</summary>

#### Degraus

| Onde | Medida |
|---|---|
| dia a dia · pr_mm · Centro-Oeste | 26.10% |
| dia a dia · pr_mm · Nordeste | 9.38% |
| dia a dia · pr_mm · Norte | 0.00% |
| dia a dia · pr_mm · Sudeste | 3.17% |
| dia a dia · pr_mm · Sul | 9.38% |
| dia a dia · rs · Centro-Oeste | 0.00% |
| dia a dia · rs · Nordeste | 0.00% |
| dia a dia · rs · Norte | 0.00% |
| dia a dia · rs · Sudeste | 0.00% |
| dia a dia · rs · Sul | 0.00% |
| dia a dia · u2 · Centro-Oeste | 0.00% |
| dia a dia · u2 · Nordeste | 0.00% |
| dia a dia · u2 · Norte | 0.00% |
| dia a dia · u2 · Sudeste | 0.00% |
| dia a dia · u2 · Sul | 0.00% |
| dia a dia · et_potencial · Centro-Oeste | 0.00% |
| dia a dia · et_potencial · Nordeste | 0.00% |
| dia a dia · et_potencial · Norte | 0.00% |
| dia a dia · et_potencial · Sudeste | 0.00% |
| dia a dia · et_potencial · Sul | 0.00% |
| divisas · pr_mm | borda 13.12% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · rs | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · u2 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · et_potencial | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sup_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sub_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · soil_moisture_0_5cm_m3_m3 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| 2025 → 2026 · pr_mm · Brasil | +11.47% |
| 2025 → 2026 · pr_mm · Norte | +1.14% |
| 2025 → 2026 · pr_mm · Nordeste | -4.96% |
| 2025 → 2026 · pr_mm · Centro-Oeste | -0.92% |
| 2025 → 2026 · pr_mm · Sudeste | +7.61% |
| 2025 → 2026 · pr_mm · Sul | +57.25% |
| 2025 → 2026 · rs · Brasil | +0.06% |
| 2025 → 2026 · rs · Norte | +14.39% |
| 2025 → 2026 · rs · Nordeste | +6.06% |
| 2025 → 2026 · rs · Centro-Oeste | +6.26% |
| 2025 → 2026 · rs · Sudeste | -4.10% |
| 2025 → 2026 · rs · Sul | -8.37% |
| 2025 → 2026 · u2 · Brasil | +2.75% |
| 2025 → 2026 · u2 · Norte | -2.11% |
| 2025 → 2026 · u2 · Nordeste | +17.38% |
| 2025 → 2026 · u2 · Centro-Oeste | -7.77% |
| 2025 → 2026 · u2 · Sudeste | -1.94% |
| 2025 → 2026 · u2 · Sul | -24.96% |
| 2025 → 2026 · et_potencial · Brasil | +2.09% |
| 2025 → 2026 · et_potencial · Norte | +16.60% |
| 2025 → 2026 · et_potencial · Nordeste | +8.92% |
| 2025 → 2026 · et_potencial · Centro-Oeste | +6.97% |
| 2025 → 2026 · et_potencial · Sudeste | -0.22% |
| 2025 → 2026 · et_potencial · Sul | -33.26% |

Dias medidos: só os de ERA5 (até 23/11/2026); os dias de previsão GFS ficam fora. Bacias: só os meses inteiros de ERA5.

</details>

### E2: D34/D35, etapa E2: radiação solar (asset `projects/clima-492922/assets/SAB_SIM/E2`, 2026)

Arquivo completo: `pesquisa/resultados_cascata/E2.md`.

#### Ficha da etapa (para a decisão)

- **precipitação × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% -0.0 a +0.0).
- **radiação solar × conv** (corrigida nesta etapa): estratos que melhoram 13, que pioram 5; o pior: mes 8 (+1.3 pontos). Pontos: 4 melhoram, 5 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: -1.2 pontos (IC 95% -1.9 a +1.1). Os que mais pioram: c:82184 (+5.9), c:83033 (+5.9), c:82863 (+1.9), c:83064 (+1.4), c:82331 (+1.1).
- **velocidade do vento a 2 m × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **evapotranspiração de referência × conv** (corrigida nesta etapa): estratos que melhoram 17, que pioram 1; o pior: clima úmido (+1.1 pontos). Pontos: 6 melhoram, 2 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: -1.3 pontos (IC 95% -2.3 a -0.5). Os que mais pioram: c:82863 (+4.7), c:83033 (+3.9).
- **precipitação × auto**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × ana**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **umidade volumétrica do solo (0–5 cm) × smap**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **escoamento (superficial + subsuperficial) × bacias**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).

<details><summary>Degraus da E2</summary>

#### Degraus

| Onde | Medida |
|---|---|
| dia a dia · pr_mm · Centro-Oeste | 0.00% |
| dia a dia · pr_mm · Nordeste | 0.00% |
| dia a dia · pr_mm · Norte | 0.00% |
| dia a dia · pr_mm · Sudeste | 0.00% |
| dia a dia · pr_mm · Sul | 0.00% |
| dia a dia · rs · Centro-Oeste | 0.00% |
| dia a dia · rs · Nordeste | 0.03% |
| dia a dia · rs · Norte | 0.13% |
| dia a dia · rs · Sudeste | 0.00% |
| dia a dia · rs · Sul | 0.00% |
| dia a dia · u2 · Centro-Oeste | 0.00% |
| dia a dia · u2 · Nordeste | 0.00% |
| dia a dia · u2 · Norte | 0.00% |
| dia a dia · u2 · Sudeste | 0.00% |
| dia a dia · u2 · Sul | 0.00% |
| dia a dia · et_potencial · Centro-Oeste | 0.00% |
| dia a dia · et_potencial · Nordeste | 0.02% |
| dia a dia · et_potencial · Norte | 0.35% |
| dia a dia · et_potencial · Sudeste | 0.02% |
| dia a dia · et_potencial · Sul | 0.01% |
| divisas · pr_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · rs | borda 6.08% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · u2 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · et_potencial | borda 3.85% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sup_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sub_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · soil_moisture_0_5cm_m3_m3 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| 2025 → 2026 · pr_mm · Brasil | +11.47% |
| 2025 → 2026 · pr_mm · Norte | +1.14% |
| 2025 → 2026 · pr_mm · Nordeste | -4.96% |
| 2025 → 2026 · pr_mm · Centro-Oeste | -0.92% |
| 2025 → 2026 · pr_mm · Sudeste | +7.61% |
| 2025 → 2026 · pr_mm · Sul | +57.25% |
| 2025 → 2026 · rs · Brasil | -0.43% |
| 2025 → 2026 · rs · Norte | +8.39% |
| 2025 → 2026 · rs · Nordeste | +6.02% |
| 2025 → 2026 · rs · Centro-Oeste | +6.26% |
| 2025 → 2026 · rs · Sudeste | -4.10% |
| 2025 → 2026 · rs · Sul | -8.37% |
| 2025 → 2026 · u2 · Brasil | +2.75% |
| 2025 → 2026 · u2 · Norte | -2.11% |
| 2025 → 2026 · u2 · Nordeste | +17.38% |
| 2025 → 2026 · u2 · Centro-Oeste | -7.77% |
| 2025 → 2026 · u2 · Sudeste | -1.94% |
| 2025 → 2026 · u2 · Sul | -24.96% |
| 2025 → 2026 · et_potencial · Brasil | +1.71% |
| 2025 → 2026 · et_potencial · Norte | +11.93% |
| 2025 → 2026 · et_potencial · Nordeste | +8.90% |
| 2025 → 2026 · et_potencial · Centro-Oeste | +6.97% |
| 2025 → 2026 · et_potencial · Sudeste | -0.22% |
| 2025 → 2026 · et_potencial · Sul | -33.26% |

Nota: esta etapa refaz a evapotranspiração de referência (ETo), mas **não** refaz a evapotranspiração real nem o VPD, que seguem os da etapa anterior.

Dias medidos: só os de ERA5 (até 23/11/2026); os dias de previsão GFS ficam fora. Bacias: só os meses inteiros de ERA5.

</details>

### E3: D34/D35, etapa E3: velocidade do vento a 2 m (asset `projects/clima-492922/assets/SAB_SIM/E3`, 2026)

Arquivo completo: `pesquisa/resultados_cascata/E3.md`.

#### Ficha da etapa (para a decisão)

- **precipitação × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% -0.0 a +0.0).
- **radiação solar × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **velocidade do vento a 2 m × conv** (corrigida nesta etapa): estratos que melhoram 23, que pioram 1; o pior: altitude ≥ 800 m (+1.5 pontos). Pontos: 11 melhoram, 7 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: -9.4 pontos (IC 95% -12.4 a -5.4). Os que mais pioram: c:83192 (+17.4), c:82882 (+17.0), c:82696 (+16.9), c:82586 (+15.9), c:82598 (+15.7), c:82296 (+13.1), c:83184 (+11.8).
- **evapotranspiração de referência × conv** (corrigida nesta etapa): estratos que melhoram 16, que pioram 2; o pior: mes 9 (+1.7 pontos). Pontos: 9 melhoram, 1 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: -1.1 pontos (IC 95% -1.9 a +0.0). Os que mais pioram: c:82690 (+3.3).
- **precipitação × auto**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × ana**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **umidade volumétrica do solo (0–5 cm) × smap**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **escoamento (superficial + subsuperficial) × bacias**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).

<details><summary>Degraus da E3</summary>

#### Degraus

| Onde | Medida |
|---|---|
| dia a dia · pr_mm · Centro-Oeste | 0.00% |
| dia a dia · pr_mm · Nordeste | 0.00% |
| dia a dia · pr_mm · Norte | 0.00% |
| dia a dia · pr_mm · Sudeste | 0.00% |
| dia a dia · pr_mm · Sul | 0.00% |
| dia a dia · rs · Centro-Oeste | 0.00% |
| dia a dia · rs · Nordeste | 0.00% |
| dia a dia · rs · Norte | 0.00% |
| dia a dia · rs · Sudeste | 0.00% |
| dia a dia · rs · Sul | 0.00% |
| dia a dia · u2 · Centro-Oeste | 0.00% |
| dia a dia · u2 · Nordeste | 0.37% |
| dia a dia · u2 · Norte | 0.00% |
| dia a dia · u2 · Sudeste | 0.11% |
| dia a dia · u2 · Sul | 0.00% |
| dia a dia · et_potencial · Centro-Oeste | 0.00% |
| dia a dia · et_potencial · Nordeste | 1.17% |
| dia a dia · et_potencial · Norte | 0.00% |
| dia a dia · et_potencial · Sudeste | 0.06% |
| dia a dia · et_potencial · Sul | 0.00% |
| divisas · pr_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · rs | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · u2 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · et_potencial | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sup_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sub_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · soil_moisture_0_5cm_m3_m3 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| 2025 → 2026 · pr_mm · Brasil | +11.47% |
| 2025 → 2026 · pr_mm · Norte | +1.14% |
| 2025 → 2026 · pr_mm · Nordeste | -4.96% |
| 2025 → 2026 · pr_mm · Centro-Oeste | -0.92% |
| 2025 → 2026 · pr_mm · Sudeste | +7.61% |
| 2025 → 2026 · pr_mm · Sul | +57.25% |
| 2025 → 2026 · rs · Brasil | -0.43% |
| 2025 → 2026 · rs · Norte | +8.39% |
| 2025 → 2026 · rs · Nordeste | +6.02% |
| 2025 → 2026 · rs · Centro-Oeste | +6.26% |
| 2025 → 2026 · rs · Sudeste | -4.10% |
| 2025 → 2026 · rs · Sul | -8.37% |
| 2025 → 2026 · u2 · Brasil | -2.87% |
| 2025 → 2026 · u2 · Norte | -2.11% |
| 2025 → 2026 · u2 · Nordeste | -0.94% |
| 2025 → 2026 · u2 · Centro-Oeste | -7.77% |
| 2025 → 2026 · u2 · Sudeste | -2.02% |
| 2025 → 2026 · u2 · Sul | -24.96% |
| 2025 → 2026 · et_potencial · Brasil | +0.87% |
| 2025 → 2026 · et_potencial · Norte | +11.93% |
| 2025 → 2026 · et_potencial · Nordeste | +5.66% |
| 2025 → 2026 · et_potencial · Centro-Oeste | +6.97% |
| 2025 → 2026 · et_potencial · Sudeste | -0.23% |
| 2025 → 2026 · et_potencial · Sul | -33.26% |

Nota: esta etapa refaz a evapotranspiração de referência (ETo), mas **não** refaz a evapotranspiração real nem o VPD, que seguem os da etapa anterior.

Dias medidos: só os de ERA5 (até 23/11/2026); os dias de previsão GFS ficam fora. Bacias: só os meses inteiros de ERA5.

</details>

### E4: D34/D35, etapa E4: escoamento (asset `projects/clima-492922/assets/SAB_SIM/E4`, 2026)

Arquivo completo: `pesquisa/resultados_cascata/E4.md`.

#### Ficha da etapa (para a decisão)

- **precipitação × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% -0.0 a +0.0).
- **radiação solar × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **velocidade do vento a 2 m × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **evapotranspiração de referência × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × auto**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × ana**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **umidade volumétrica do solo (0–5 cm) × smap**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **escoamento (superficial + subsuperficial) × bacias** (corrigida nesta etapa): estratos que melhoram 22, que pioram 1; o pior: bacia western_ne_atlantic (+1.4 pontos). Pontos: 182 melhoram, 57 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: -21.7 pontos (IC 95% -24.2 a -19.4). Os que mais pioram: 33330000 (+119.2), 17090000 (+77.8), 18200000 (+74.5), 33760000 (+62.5), 33170000 (+59.3), 13470000 (+55.0), 33730000 (+54.3), 41685000 (+51.0).

<details><summary>Degraus da E4</summary>

#### Degraus

| Onde | Medida |
|---|---|
| dia a dia · pr_mm · Centro-Oeste | 0.00% |
| dia a dia · pr_mm · Nordeste | 0.00% |
| dia a dia · pr_mm · Norte | 0.00% |
| dia a dia · pr_mm · Sudeste | 0.00% |
| dia a dia · pr_mm · Sul | 0.00% |
| dia a dia · rs · Centro-Oeste | 0.00% |
| dia a dia · rs · Nordeste | 0.00% |
| dia a dia · rs · Norte | 0.00% |
| dia a dia · rs · Sudeste | 0.00% |
| dia a dia · rs · Sul | 0.00% |
| dia a dia · u2 · Centro-Oeste | 0.00% |
| dia a dia · u2 · Nordeste | 0.00% |
| dia a dia · u2 · Norte | 0.00% |
| dia a dia · u2 · Sudeste | 0.00% |
| dia a dia · u2 · Sul | 0.00% |
| dia a dia · et_potencial · Centro-Oeste | 0.00% |
| dia a dia · et_potencial · Nordeste | 0.00% |
| dia a dia · et_potencial · Norte | 0.00% |
| dia a dia · et_potencial · Sudeste | 0.00% |
| dia a dia · et_potencial · Sul | 0.00% |
| divisas · pr_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · rs | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · u2 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · et_potencial | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sup_mm | borda 11.70% × dentro 2.24% (mediana do salto entre vizinhos) |
| divisas · runoff_sub_mm | borda 38.89% × dentro 24.34% (mediana do salto entre vizinhos) |
| divisas · soil_moisture_0_5cm_m3_m3 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| 2025 → 2026 · pr_mm · Brasil | +11.47% |
| 2025 → 2026 · pr_mm · Norte | +1.14% |
| 2025 → 2026 · pr_mm · Nordeste | -4.96% |
| 2025 → 2026 · pr_mm · Centro-Oeste | -0.92% |
| 2025 → 2026 · pr_mm · Sudeste | +7.61% |
| 2025 → 2026 · pr_mm · Sul | +57.25% |
| 2025 → 2026 · rs · Brasil | -0.43% |
| 2025 → 2026 · rs · Norte | +8.39% |
| 2025 → 2026 · rs · Nordeste | +6.02% |
| 2025 → 2026 · rs · Centro-Oeste | +6.26% |
| 2025 → 2026 · rs · Sudeste | -4.10% |
| 2025 → 2026 · rs · Sul | -8.37% |
| 2025 → 2026 · u2 · Brasil | -2.87% |
| 2025 → 2026 · u2 · Norte | -2.11% |
| 2025 → 2026 · u2 · Nordeste | -0.94% |
| 2025 → 2026 · u2 · Centro-Oeste | -7.77% |
| 2025 → 2026 · u2 · Sudeste | -2.02% |
| 2025 → 2026 · u2 · Sul | -24.96% |
| 2025 → 2026 · et_potencial · Brasil | +0.87% |
| 2025 → 2026 · et_potencial · Norte | +11.93% |
| 2025 → 2026 · et_potencial · Nordeste | +5.66% |
| 2025 → 2026 · et_potencial · Centro-Oeste | +6.97% |
| 2025 → 2026 · et_potencial · Sudeste | -0.23% |
| 2025 → 2026 · et_potencial · Sul | -33.26% |

Dias medidos: só os de ERA5 (até 23/11/2026); os dias de previsão GFS ficam fora. Bacias: só os meses inteiros de ERA5.

</details>

### E5: D34/D35, etapa E5: umidade volumétrica do solo (asset `projects/clima-492922/assets/SAB_SIM/E5`, 2026)

Arquivo completo: `pesquisa/resultados_cascata/E5.md`.

#### Ficha da etapa (para a decisão)

- **precipitação × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 60. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% -0.0 a +0.0).
- **radiação solar × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 49. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **velocidade do vento a 2 m × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 61. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **evapotranspiração de referência × conv**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 29. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × auto**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 452. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **precipitação × ana**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 45. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).
- **umidade volumétrica do solo (0–5 cm) × smap** (corrigida nesta etapa): estratos que melhoram 0, que pioram 15; o pior: clima muito úmido (+2.6 pontos). Pontos: 118 melhoram, 169 pioram (> 0,5 ponto), de 1989. Mudança no |viés| do conjunto: +1.1 pontos (IC 95% +0.9 a +1.4). Os que mais pioram: s:1191 (+24.1), s:1920 (+22.4), s:1356 (+19.4), s:1923 (+18.1), s:1239 (+16.6), s:623 (+14.9), s:1163 (+13.2), s:136 (+13.0).
- **escoamento (superficial + subsuperficial) × bacias**: estratos que melhoram 0, que pioram 0. Pontos: 0 melhoram, 0 pioram (> 0,5 ponto), de 240. Mudança no |viés| do conjunto: +0.0 pontos (IC 95% +0.0 a +0.0).

<details><summary>Degraus da E5</summary>

#### Degraus

| Onde | Medida |
|---|---|
| dia a dia · pr_mm · Centro-Oeste | 0.00% |
| dia a dia · pr_mm · Nordeste | 0.00% |
| dia a dia · pr_mm · Norte | 0.00% |
| dia a dia · pr_mm · Sudeste | 0.00% |
| dia a dia · pr_mm · Sul | 0.00% |
| dia a dia · rs · Centro-Oeste | 0.00% |
| dia a dia · rs · Nordeste | 0.00% |
| dia a dia · rs · Norte | 0.00% |
| dia a dia · rs · Sudeste | 0.00% |
| dia a dia · rs · Sul | 0.00% |
| dia a dia · u2 · Centro-Oeste | 0.00% |
| dia a dia · u2 · Nordeste | 0.00% |
| dia a dia · u2 · Norte | 0.00% |
| dia a dia · u2 · Sudeste | 0.00% |
| dia a dia · u2 · Sul | 0.00% |
| dia a dia · et_potencial · Centro-Oeste | 0.00% |
| dia a dia · et_potencial · Nordeste | 0.00% |
| dia a dia · et_potencial · Norte | 0.00% |
| dia a dia · et_potencial · Sudeste | 0.00% |
| dia a dia · et_potencial · Sul | 0.00% |
| divisas · pr_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · rs | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · u2 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · et_potencial | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sup_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · runoff_sub_mm | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| divisas · soil_moisture_0_5cm_m3_m3 | borda 0.00% × dentro 0.00% (mediana do salto entre vizinhos) |
| 2025 → 2026 · pr_mm · Brasil | +11.47% |
| 2025 → 2026 · pr_mm · Norte | +1.14% |
| 2025 → 2026 · pr_mm · Nordeste | -4.96% |
| 2025 → 2026 · pr_mm · Centro-Oeste | -0.92% |
| 2025 → 2026 · pr_mm · Sudeste | +7.61% |
| 2025 → 2026 · pr_mm · Sul | +57.25% |
| 2025 → 2026 · rs · Brasil | -0.43% |
| 2025 → 2026 · rs · Norte | +8.39% |
| 2025 → 2026 · rs · Nordeste | +6.02% |
| 2025 → 2026 · rs · Centro-Oeste | +6.26% |
| 2025 → 2026 · rs · Sudeste | -4.10% |
| 2025 → 2026 · rs · Sul | -8.37% |
| 2025 → 2026 · u2 · Brasil | -2.87% |
| 2025 → 2026 · u2 · Norte | -2.11% |
| 2025 → 2026 · u2 · Nordeste | -0.94% |
| 2025 → 2026 · u2 · Centro-Oeste | -7.77% |
| 2025 → 2026 · u2 · Sudeste | -2.02% |
| 2025 → 2026 · u2 · Sul | -24.96% |
| 2025 → 2026 · et_potencial · Brasil | +0.87% |
| 2025 → 2026 · et_potencial · Norte | +11.93% |
| 2025 → 2026 · et_potencial · Nordeste | +5.66% |
| 2025 → 2026 · et_potencial · Centro-Oeste | +6.97% |
| 2025 → 2026 · et_potencial · Sudeste | -0.23% |
| 2025 → 2026 · et_potencial · Sul | -33.26% |

Dias medidos: só os de ERA5 (até 23/11/2026); os dias de previsão GFS ficam fora. Bacias: só os meses inteiros de ERA5.

</details>

## Estado de todas as tarefas da fila (marca mais recente de cada uma)

| Tarefa | Situação | Fim | Tentativas |
|---|---|---|---|
| agua | ok | 01/12 03:31 | 1 |
| alternativas_fase_a | ok | 02/12 23:19 | 1 |
| auditoria_geral | ok | 30/11 04:45 | 1 |
| brdwgd | ok | 26/11 09:38 | 1 |
| capa_anomalia | ok | 30/11 17:18 | 1 |
| capa_checar_grade | ok | 30/11 18:35 | 1 |
| capa_checar_sul | ok | 30/11 18:02 | 1 |
| capa_mapa | ok | 30/11 18:31 | 1 |
| cascata_e0_asset | ok | 01/12 14:17 | 1 |
| cascata_e0_testes | ok | 02/12 16:36 | 1 |
| cascata_e1_asset | ok | 02/12 17:31 | 2 |
| cascata_e1_testes | ok | 02/12 17:58 | 1 |
| cascata_e2_asset | ok | 02/12 20:41 | 1 |
| cascata_e2_testes | ok | 02/12 20:50 | 1 |
| cascata_e3_asset | ok | 02/12 23:09 | 1 |
| cascata_e3_testes | ok | 02/12 23:39 | 1 |
| cascata_e4_asset | ok | 03/12 02:01 | 1 |
| cascata_e4_testes | ok | 03/12 02:28 | 1 |
| cascata_e5_asset | ok | 03/12 04:42 | 1 |
| cascata_e5_testes | ok | 03/12 04:58 | 1 |
| cascata_ensaio | ok | 02/12 17:21 | 3 |
| cascata_historico | ok | 01/12 11:55 | 1 |
| censo_escoamento | ok | 30/11 11:40 | 1 |
| d10_etapa2 | ok | 02/12 15:05 | 1 |
| d11_extrair | ok | 30/11 06:49 | 1 |
| d11_metricas | ok | 30/11 06:49 | 1 |
| d11s_extrair | ok | 30/11 08:17 | 1 |
| d11s_metricas | ok | 30/11 08:17 | 1 |
| d12_d14_v4 | ok | 30/11 20:42 | 1 |
| d12_estaticos | ok | 30/11 09:05 | 1 |
| d12_extrair | ok | 30/11 18:50 | 1 |
| d12_opcoes | ok | 01/12 03:42 | 1 |
| d12_treino | ok | 30/11 19:55 | 1 |
| d13_censo | ok | 30/11 17:20 | 1 |
| d13_diario | ok | 30/11 20:05 | 1 |
| d13_etapaB | ok | 30/11 20:26 | 1 |
| d13_extrair | ok | 30/11 11:21 | 1 |
| d13_v4 | ok | 01/12 04:07 | 1 |
| d14_d22 | ok | 30/11 19:56 | 1 |
| d15_analise | ok | 30/11 14:36 | 1 |
| d15_extrair | ok | 30/11 12:47 | 2 |
| d17_analise | ok | 30/11 16:37 | 1 |
| d17_pixels | ok | 30/11 09:32 | 1 |
| d17_postos | ok | 30/11 16:30 | 1 |
| d19 | ok | 30/11 08:37 | 1 |
| d19_dados | ok | 30/11 08:37 | 1 |
| d20_analise | ok | 30/11 14:33 | 1 |
| d20_extrair | ok | 30/11 14:31 | 2 |
| d21 | ok | 30/11 16:41 | 1 |
| d22_etapaB | ok | 01/12 04:01 | 1 |
| d23_analise | ok | 30/11 15:49 | 1 |
| d23_extrair | ok | 30/11 15:48 | 1 |
| d23b_analise | ok | 01/12 08:55 | 1 |
| d23b_extrair | ok | 01/12 08:51 | 1 |
| d24_analise | ok | 01/12 09:54 | 1 |
| d24_dados | ok | 01/12 09:36 | 1 |
| d24_pixels | ok | 01/12 09:46 | 1 |
| d25_estacoes | ok | 01/12 06:33 | 1 |
| d26_bordas | ok | 01/12 03:44 | 1 |
| d27_cascata | ok | 02/12 12:38 | 2 |
| d28_tempo | ok | 01/12 05:07 | 1 |
| d29_incerteza | ok | 01/12 06:35 | 1 |
| d30_continuo | ok | 01/12 06:33 | 1 |
| d31_sul | ok | 01/12 08:56 | 1 |
| d32_sul_ana | ok | 01/12 10:24 | 1 |
| d33_parnaiba | ok | 01/12 09:50 | 1 |
| d36_fator_clima | ok | 01/12 11:39 | 1 |
| d9_auditoria | ok | 30/11 03:49 | 2 |
| d9_extrair | ok | 30/11 04:28 | 1 |
| d9_metricas | ok | 30/11 04:28 | 1 |
| d9b_analise | ok | 30/11 07:02 | 1 |
| d9b_extrair | ok | 30/11 07:02 | 1 |
| decisiva_d1 | ok | 26/11 19:59 | 1 |
| decisiva_d3 | ok | 29/11 15:16 | 1 |
| decisiva_d5 | ok | 29/11 16:51 | 1 |
| decisiva_d6 | ok | 29/11 16:54 | 1 |
| decisiva_d6c | ok | 29/11 19:15 | 1 |
| decisiva_d6h | ok | 29/11 18:06 | 1 |
| hist_d11 | ok | 30/11 07:54 | 1 |
| hist_d9 | ok | 30/11 07:51 | 1 |
| hist_escoamento | ok | 30/11 07:54 | 1 |
| historico | ok | 25/11 19:52 | 1 |
| k26_rodada1 | ok | 01/12 09:48 | 1 |
| k26_rodada2 | ok | 29/11 20:30 | 6 |
| k26_rodada3 | ok | 01/12 10:05 | 1 |
| k26_rodada4 | ok | 01/12 10:16 | 1 |
| multifonte_chuva | ok | 26/11 05:53 | 1 |
| multifonte_era5 | ok | 26/11 11:22 | 1 |
| multifonte_gldas20 | ok | 26/11 09:53 | 3 |
| multifonte_gldas21 | ok | 26/11 02:50 | 1 |
| multifonte_mod16 | ok | 26/11 02:14 | 2 |
| power | ok | 26/11 09:31 | 1 |
| registro_pos_e5 | rodando | 03/12 05:11 | 1 |
| resolucao | rodando | 03/12 03:54 | 1 |
| resolucao_ensaio | ok | 02/12 17:06 | 1 |

## Resumo automático de todos os resultados (cópia do registro/RESUMO_RESULTADOS.md)

### Resumo de todos os resultados (gerado sozinho a cada 3 h; só leitura)

Atualizado em 03/12/2026 05:10 (Brasília). Cada linha é a seção "Decisão" de um arquivo de resultado, pela regra fixada antes de rodar. Detalhes no arquivo de cada linha.

| Teste | Arquivo | Decisão |
|---|---|---|
| ALTERNATIVAS | `pesquisa/resultados_alternativas/FASE_A.md` | Nenhum modelo alternativo cumpre a regra da emenda 3 em nenhum estrato que decide. Os estratos ficam com o que o passo 3 decidir (fator encolhido ou sem correção). |
| CORRECAO_ERA5 | `pesquisa/resultados_correcao_era5/RESULTADOS.md` | ### Chuva |
| D10 | `pesquisa/resultados_d10/ETAPA2.md` | **5 degrau(s) de DADOS** nas quebras de data desconhecida; as correções aprovadas vão ao responsável como proposta (correção na leitura, K16). Já decidido e não reaberto: a precipitação de 2020–2025 (D1) e o histórico sem degrau em 2020 nas automáticas (D6-H), salvo família nova marcando DADOS. |
| D11 | `pesquisa/resultados_d11/RESULTADOS.md` | **R2 fator limitado a [0,5; 2]** substitui o R0 (KGE 0.44; R0 0.35). Entra na V1.8 (2026 e previsão) e no SAB_V2, com as auditorias e o OK do responsável (PLANO_SAB_V2.md). |
| D12 | `pesquisa/resultados_d12/RESULTADOS.md` | **O M0 fica**: nenhum modelo passou a regra em V2, V3 e V5. As tabelas viram o aviso por região e período. |
| D12 | `pesquisa/resultados_d12/V4.md` | **Fica o M0.** parnaiba: /viés/ piorou mais de 10 pontos |
| D13 | `pesquisa/resultados_d13/ETAPA_B.md` | **Nenhum método cumpre tudo**: o caso vai ao responsável com a tabela (a emenda 2 exige corrigir). |
| D13 | `pesquisa/resultados_d13/V4.md` | **Entra o U0T no SAB_V2.** |
| D14 | `pesquisa/resultados_d14/RESULTADOS.md` | **O T0 fica** (regra: /viés/ anual contra o balanço cai ≥ 5 pontos em V1, V2, V3 e V5; o ritmo não muda com o fator). |
| D14 | `pesquisa/resultados_d14/V4.md` | **O T2 é adotado no SAB_V2.** |
| D15 | `pesquisa/resultados_d15/RESULTADOS.md` | - tfolha: **o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias de fotografias) - tsolo: **o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias de fotografias) |
| D17 | `pesquisa/resultados_d17/RESULTADOS.md` | **Fica o X1 com aviso nos extremos**: nenhum método passa em todas as células. |
| D20 | `pesquisa/resultados_d20/RESULTADOS.md` | **Fica o J0 (como hoje)**: o J1 não cumpriu todas as condições. |
| D21 | `pesquisa/resultados_d21/RESULTADOS.md` | **Fica o F0** (V1.8 revista sem pluviômetro): nenhuma fusão passou em todas as células. |
| D22 | `pesquisa/resultados_d22/ETAPA_B.md` | **Fica o B0** (sem fechamento); o resíduo por região vira aviso no dicionário. |
| D23 | `pesquisa/resultados_d23/BASES.md` | - precipitação, diário, 2026: o SAB fica à frente de 1 de 5 bases (gldas21). - precipitação, mensal, 2026: o SAB fica à frente de 0 de 5 bases (nenhuma). - temperatura máxima do ar, diário, 2026: o SAB fica à frente de 3 de 3 bases (era5, gldas21, power). - temperatura máxima do ar, mensal, 2026: o SAB fica à frente de 3 de 3 bases (era5, gldas21, power). - temperatura mínima do ar, diário, 2026:  |
| D24 | `pesquisa/resultados_d24/V4.md` | - **A (D17): o X2c não passa; fica o X1 com aviso:** erro do p99 38.1% → 34.6% (precisa cair 10%). - **B (D21): fica o F0 (sem fusão):** F1: Norte: detecção 87.1 → 84.5%, alarme falso 45.7 → 42.9%; Nordeste: detecção 81.7 → 77.2%, alarme falso 51.8 → 39.7%; Centro-Oeste: detecção 84.1 → 80.5%, alarme falso 48.9 → 42.8% / F2: Norte: detecção 87.1 → 84.4%, alarme falso 45.7 → 43.3%; Nordeste: detecç |
| D25 | `pesquisa/resultados_d25/ESTACOES.md` | **A V1.8 piora em algum ponto:** precipitação, Sul: 0.8% → 8.8% **A transição suave não passa:** precipitação, Centro-Oeste: suave 18.0% × com salto 16.6% |
| D26 | `pesquisa/resultados_d26/BORDAS.md` | **Degrau em 18 variável-mês, e a transição suave não resolve tudo** (ou muda a média da região mais de 1%): vai ao responsável. |
| D27 | `pesquisa/resultados_d27/CASCATA.md` | **A cascata para no passo 1**: a correção desse passo piora outra variável além da tolerância (ver a tabela). |
| D28 | `pesquisa/resultados_d28/TEMPO.md` | - Virada do mês: **14 saltos acima de 5%.** **A interpolação que preserva a média do mês (emenda 1) resolve e entra na V1.8 e no SAB_V2** (mudança diária ≤ 2% e média do mês mantida em 1%). - Virada 2025 → 2026 e passagem para a previsão: **a V1.8 não cria degrau novo.** |
| D29 | `pesquisa/resultados_d29/INCERTEZA.md` | **6 de 12 diferenças são estatisticamente seguras** (IC 95% de um lado só, depois de Holm). As outras estão dentro do acaso: a decisão delas vale pela regra, mas deve ser dita com essa ressalva. |
| D30 | `pesquisa/resultados_d30/CONTINUO.md` | - precipitação: **fica o fator por região** (Brasil 25.2% → 28.8% (precisa cair 10%)). - radiação solar: **o fator contínuo substitui o fator por região.** - velocidade do vento a 2 m: **fica o fator por região** (Brasil 38.2% → 38.6% (precisa cair 10%); Centro-Oeste: 61.4% → 65.0%; Norte: 38.2% → 42.6%). |
| D32 | `pesquisa/resultados_d32/SUL_ANA.md` | **A V1.8 se confirma no Sul** (nenhuma das duas medidas piora mais de 3 pontos). |
| D9 | `pesquisa/resultados_d9/RESULTADOS.md` | **E3 coef. do SAB × chuva**: elegível e com a maior mediana do KGE em 1981-2018 (0.35; E0 0.31). Entra na V1.8 (2026 e previsão) e no SAB_V2 (1961 em diante), com as auditorias e o OK do responsável (PLANO_SAB_V2.md). |
| D9B | `pesquisa/resultados_d9b/RESULTADOS_A.md` | Entre as duas faixas da regra (72% encharcado, 11% seco/normal): **o E3 fica**, e o caso vai ao responsável com estes números. |
| DECISIVA | `pesquisa/resultados_decisiva/DECISAO_FINAL.md` | / O quê / Decisão / /---/---/ / Histórico 2020–2025 (chuva) / **manter o BR-DWGD**; o ajuste do M5 na chuva 2021–25 NÃO deve ser aplicado / / 2026 (dias ERA5) / **a V1.8 (C3) está na direção certa**: ela leva o ERA5-Land ao nível do BR-DWGD, que concorda com os pluviômetros; o C3G (que passou na leva 1) é a versão melhorada / / Previsão (matriz do GFS 2021–2025) / **manter**: a calibração foi feit |
| ESCOAMENTO | `pesquisa/resultados_escoamento/RESULTADOS.md` | Nenhum candidato passou nas quatro condições: **o M0 fica**. O dicionário ganha o aviso quantitativo (KGE e viés do M0 por região, tabela acima). |


## Últimas 40 linhas da auditoria (registro/AUDITORIA_PROJETO.md)

| Data e hora | Ação | Onde | Autorização do responsável | Como conferir |
|---|---|---|---|---|
| 03/12 ~05h10 BRT | PR #27 (rotina única dos artefatos grandes-*, `pesquisa/artefatos_grandes.py`) juntado pelo responsável às 05h07, antes do início da sequência pós-E5 (o Claude tinha recomendado esperar o fim dela). Conferido no validacoes-2 depois do merge: compila; `testes/teste_artefatos_grandes.py` e `testes/teste_fila.py` passam. A pós-E5 ainda não tinha começado, então começa já com o código novo (não muda no meio de uma cadeia). Primeiro uso real: `pos_e5_decidir` e `v18e_testes` (chamam `cascata/testes.restaurar`); conferir no LOG as linhas "artefato grandes-…: N arquivos novos" | `pesquisa/artefatos_grandes.py`, `pesquisa/cascata/testes.py`, `pesquisa/chuva/d17_pixels.py`, `pesquisa/d10/d10_etapa2.py` (validacoes-2, via PR #27), este arquivo | Merge feito pelo próprio responsável (05h07) | `rotinas/conferencia/logs/pos_e5_decidir.txt`, `v18e_testes.txt` |
| 03/12 ~05h10 BRT | Desembaraçar o código (skill untangle-codebase), só com o "pode" do responsável e sem mexer no que está rodando. (1) Análise só de leitura com 6 propostas (P1 fila, P2 módulo comum, P3 artefatos grandes, P4 painel × Python, P5 versões antigas, P6 workflow-base) mais comentários e testes: arquivo `untangle/PROPOSTAS_UNTANGLE_2026-12-03.md` na pasta do projeto (fora do GitHub). (2) PR #26: `testes/teste_fila.py` novo (testes de comportamento da fila numa cópia em pasta temporária; não lê nem grava estado real), juntado pelo responsável às 05h05. (3) PR #27 aberto, **não juntado**: `pesquisa/artefatos_grandes.py` (rotina única dos artefatos grandes-*), d17_pixels, d10_etapa2 e cascata/testes passam a chamá-la; teste offline `testes/teste_artefatos_grandes.py`. Juntar só depois da sequência pós-E5 (cascata/testes.py é usado por ela). P1 (fila) e P6 (workflows) ficam para depois do pós-E5; P4 e P5 (inclui a trava SHA do sab-motor) só com decisão à parte. Nada disparado ou cancelado; nada no Earth Engine | `testes/teste_fila.py` (validacoes-2, via PR #26), branch `untangle/restaurar-grandes` (PR #27), este arquivo, `registro/CONTINUAR_AQUI.md` | Responsável às 05h01 ("se acha que executando tudo que sugeriu não irá afetar o projeto pode executar"), com a regra "as alterações somente com minha autorização" (04h58); juntar cada PR fica com ele | `python testes/teste_fila.py`; `python testes/teste_artefatos_grandes.py`; PRs #26 e #27 |
| 03/12 ~04h35 BRT | Início da sequência pós-E5 adiantado sem mudar a sequência nem o código: em vez de esperar o encadeamento das 07h27, o Claude confere a fila a partir das 05h15 e, quando `cascata_e5_testes` ficar ok, dispara à mão a `rotina_encadear.yml` (workflow_dispatch, a mesma que roda a cada 3 h), que dispara a linha já autorizada do `encadeamento.json`. Não mexe no main, no cron, no `encadeamento.json` nem no `fila.py` (a rodada da cascata já em andamento não leria código novo; o cron só muda no main). Se a E5 falhar, nada é disparado | Actions (disparo da `rotina_encadear.yml` a anotar quando acontecer), este arquivo, `registro/CONTINUAR_AQUI.md` | Pedido do responsável às 04h32 ("se der para executar antes vamos") | este commit |
| 03/12 ~04h20 BRT | Conferência só de leitura (sem Earth Engine; a E5 rodando): escoamento acima da precipitação é defasagem entre meses ou R2 inflando? Histórico 1961–2025 (tabela mensal do D12; H1 = E3 + R2, o modelo da E4): 1 mês H0 4,55% → H1 7,78%, mas 6 meses 0,37% → 0,20%, ano hidrológico 0,18% → 0,01%, nenhuma bacia na série inteira; 77% dos casos em junho–agosto (precipitação mediana 1,1 mm); só o subsuperficial passa (superficial 0,00% com o E3); sem R2 seria 3,55%; a vazão observada passa a precipitação em 16,65% dos meses. Conclusão: defasagem (água guardada saindo na estiagem), não água criada. 2026 da cascata e previsão sem dado salvo (não conferidos) | `pesquisa/conferencias/escoamento_acima_precipitacao.py`, `pesquisa/conferencias/ESCOAMENTO_ACIMA_PRECIPITACAO.md` (novos), `registro/CONTINUAR_AQUI.md`, este arquivo | Pedido do responsável às 04h18 ("Faça") | este commit |
| 02/12 ~23h25 BRT | Resultado da fase A lido e anotado no bloco COMECE AQUI do `CONTINUAR_AQUI.md`: terminou ok às 23h19 (12 min); nenhum modelo alternativo cumpre a emenda 3 (mais perto: RK nas automáticas do Centro-Oeste, mediana −4,1 pontos, IC −7,5 a −0,8, p de Holm 0,69); radiação: fator regional fora da amostra piora a mediana por estação (Brasil 3,2% → 4,3%; Norte 2,5% → 5,0%) e melhora o conjunto do Norte (5,0% → 1,4%); precipitação com dias ≥ 1 mm a mais (+12 pp) e dias ≥ 30 mm subestimados (60–65%), que só QM/LOCI mexem (relatado). Nada mudou em código, fila ou dados | `registro/CONTINUAR_AQUI.md`, este arquivo | Pedido do responsável às 23h16 (registro detalhado) | `pesquisa/resultados_alternativas/FASE_A.md`, `fase_a.csv`; estado `rotinas/conferencia/fila_estado_alternativas_fase_a.json` |
| 02/12 ~23h25 BRT | Registro completo para a conversa nova: bloco "🧭 COMECE AQUI" no topo do `CONTINUAR_AQUI.md` (o que está rodando e onde ver: cascata com E3 asset ok e E3 testes rodando, sequência pós-E5, issue #25, fase A execução 47017062002, resolução; decisões de 02/12 com horário de Brasília; regra D35 com emendas 1 a 3; o que falta decidir; pendências fora da rodada, inclusive a contradição da radiação do Norte E2 × D36 e as referências a conferir; 15 erros a evitar; links dos documentos). `CLAUDE.md` passa a mandar ler esse bloco quando o `RETOMADA_POS_E5.md` não existir, e o protocolo D35. `LINKS.md` com os 4 documentos do Claude. `ANDAMENTO.md` com a linha da noite. `registro_pos_e5.py`: datas corrigidas (02/12), itens 12–15 da lista atualizados, e o RETOMADA passa a copiar também o bloco COMECE AQUI, a emenda 3 e a decisão da fase A (testado a seco; o arquivo de teste foi apagado para não parecer que a E5 terminou). Nada de fila, tarefa disparada ou dado mudou | `registro/CONTINUAR_AQUI.md`, `CLAUDE.md`, `registro/LINKS.md`, `registro/ANDAMENTO.md`, `registro/registro_pos_e5.py`, este arquivo | Pedido do responsável às 23h16 ("atualize todo o git hub… deixe tudo muito detalhado para evitar perdas de informações e ruídos") | este commit; `REGISTRO_SECO=1 python registro/registro_pos_e5.py` |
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

## Arquivos de resultado e registro mudados desde 02/12 (117)

- `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`
- `pesquisa/conferencias/ESCOAMENTO_ACIMA_PRECIPITACAO.md`
- `pesquisa/resultados_alternativas/FASE_A.md`
- `pesquisa/resultados_alternativas/fase_a.csv`
- `pesquisa/resultados_alternativas/fase_a.json`
- `pesquisa/resultados_alternativas/fase_a_intensidade.csv`
- `pesquisa/resultados_cascata/E0.md`
- `pesquisa/resultados_cascata/E0/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/E0/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/E0/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/E0/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/E0/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/E0/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/E0/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/E0/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/E0/medidas.csv`
- `pesquisa/resultados_cascata/E0/outros.json`
- `pesquisa/resultados_cascata/E1.md`
- `pesquisa/resultados_cascata/E1/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/E1/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/E1/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/E1/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/E1/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/E1/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/E1/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/E1/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/E1/medidas.csv`
- `pesquisa/resultados_cascata/E1/outros.json`
- `pesquisa/resultados_cascata/E2.md`
- `pesquisa/resultados_cascata/E2/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/E2/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/E2/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/E2/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/E2/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/E2/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/E2/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/E2/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/E2/medidas.csv`
- `pesquisa/resultados_cascata/E2/outros.json`
- `pesquisa/resultados_cascata/E3.md`
- `pesquisa/resultados_cascata/E3/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/E3/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/E3/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/E3/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/E3/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/E3/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/E3/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/E3/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/E3/medidas.csv`
- `pesquisa/resultados_cascata/E3/outros.json`
- `pesquisa/resultados_cascata/E4.md`
- `pesquisa/resultados_cascata/E4/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/E4/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/E4/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/E4/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/E4/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/E4/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/E4/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/E4/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/E4/medidas.csv`
- `pesquisa/resultados_cascata/E4/outros.json`
- `pesquisa/resultados_cascata/E5.md`
- `pesquisa/resultados_cascata/E5/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/E5/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/E5/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/E5/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/E5/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/E5/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/E5/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/E5/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/E5/medidas.csv`
- `pesquisa/resultados_cascata/E5/outros.json`
- `pesquisa/resultados_cascata/VEREDITOS.md`
- `pesquisa/resultados_cascata/ensaio/E1.md`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_ana_pr.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_auto_pr.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_bacias_esc.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_conv_eto.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_conv_pr.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_conv_rs.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_conv_u2.csv`
- `pesquisa/resultados_cascata/ensaio/E1/estacoes_smap_solo.csv`
- `pesquisa/resultados_cascata/ensaio/E1/medidas.csv`
- `pesquisa/resultados_cascata/ensaio/E1/outros.json`
- `pesquisa/resultados_d10/ETAPA2.md`
- `pesquisa/resultados_d10/etapa2_EA.csv`
- `pesquisa/resultados_d10/etapa2_EC.csv`
- `pesquisa/resultados_d10/etapa2_correcao_cv.csv`
- `pesquisa/resultados_d27/CASCATA.md`
- `pesquisa/resultados_resolucao/MESES_PULADOS.txt`
- `pesquisa/resultados_resolucao/RESULTADOS.md`
- `pesquisa/resultados_resolucao/modis_aqua_lst/2016.csv`
- `pesquisa/resultados_resolucao/modis_aqua_lst/2017.csv`
- `pesquisa/resultados_resolucao/modis_aqua_lst/2018.csv`
- `pesquisa/resultados_resolucao/modis_aqua_lst/2019.csv`
- `pesquisa/resultados_resolucao/modis_aqua_lst/2020.csv`
- `pesquisa/resultados_resolucao/modis_aqua_lst/2021.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2003.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2005.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2007.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2009.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2011.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2013.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2016.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2018.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2020.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2022.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2024.csv`
- `pesquisa/resultados_resolucao/modis_terra_lst/2026.csv`
- `registro/ANDAMENTO.md`
- `registro/AUDITORIA_PROJETO.md`
- `registro/CONTINUAR_AQUI.md`
- `registro/INVENTARIO_FORA_DO_REPOSITORIO.md`
- `registro/LINKS.md`
- `registro/PAINEL_FILA.md`
- `registro/RESUMO_RESULTADOS.md`
- `rotinas/PAINEL.md`
