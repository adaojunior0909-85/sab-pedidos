# Passagem de 21/12/2026, noite (de 20/12 a 21/12/2026, ~21h20 de Brasília): auditoria e estado para continuar em outra conta
Só texto. Nada foi gravado no SAB_V2; a fila não foi disparada nem o Earth Engine usado nos itens de 20 e 21/12. Comece pela seção "PASSAGEM PARA OUTRA CONTA" no topo do `registro/CONTINUAR_AQUI.md` (estado dos itens (1) a (18), limites e mensagem pronta para colar); aqui está o detalhe. Esta passagem fica no lugar da `PASSAGEM_2026-12-17.md`, que segue como histórico. Antes de citar o estado de uma tarefa da fila, rode `python3 .claude/hooks/estado_sab.py`.

Pedido do responsável (21/12/2026, 23:52:24 UTC, 20h52 de Brasília): "Preciso que analise tudo que fizemos e atualize todo repositório para caso acabar o limite semanal eu possa continuar em outra conta, então audite tudo e atualize".

Abreviações: REG = `registro/SAB_V2_DECISOES.md`; D39 = `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`; FONTES = `pesquisa/resultados_d39/FONTES.md`. As linhas do REG mudam a cada entrada nova no topo: procure pela data e pelo nº do diário.

## 1. O que a auditoria conferiu (só leitura, em `67f01fe`)
- **Diário:** 1 a 230, sem falta e sem repetição; todo commit de trabalho desde 18/12 tem o hash na Parte 1, menos o `67f01fe`, que entra com esta passagem. Depois da auditoria entrou o `2d93875` (nº 231, de outra conversa); esta passagem é o nº 232. Os commits automáticos (painel, membros, capa, coleta) não entram no diário.
- **Código do D39:** os 14 módulos do D39 e da gravação (admissão, cv, decodificação, deslocamento, duplicatas, encadeamento, janela, leitura, limites, montagem, normais, pixel, qc, satélite) e o `pre_gravacao_v2.py` têm no registro o SHA-256, inteiro ou abreviado, que está no ramo; 21 arquivos de teste rodados, todos passaram, só com dados sintéticos (`teste_qc_d39_escala.py` não foi rodado de novo).
- **Decisões de 20 e 21/12:** todas estão no REG e na Parte 2 do diário. Faltavam no `CONTINUAR_AQUI.md` as do nº 203 em diante (resolvido nesta passagem) e falta a nota datada no fim do D39 (§2, achado 1).
- **`pre_gravacao_v2.py`:** dá 14 ✅ e 0 ❌, mas só procura arquivos pelo nome; não quer dizer "pronto para gravar".
- **Regras:** o CLAUDE.md, o `.claude/agents/decisor-sab.md`, os ganchos e o `.claude/settings.json` estão no ramo. As habilidades da conta antiga ("sab" e "trabalho-seguro") não passam para a nova; o trabalho não depende delas, porque as regras estão no CLAUDE.md.
- **Não conferido:** Drive, Releases, Actions, PRs e Earth Engine ao vivo; o `sab-motor`; se chegou a resposta do pedido do CEMADEN (01217.009278/2026-17, prazo em 21/12); quantos pares com o GHCN-Daily caem em "A_DECIDIR" (nas outras 4 redes, o controle de 11/12 deu 3, já resolvidos).

## 2. Textos velhos corrigidos com nota datada, sem apagar nada
`CONTINUAR_AQUI.md` (topo), `PASSO_A_PASSO_OUTRA_CONTA.md` (mensagem de começo), `PASSAGEM_2026-12-17.md`, `FALTA_SAB_V2.md`, `RESUMO_SAB_V2.md`, `ANDAMENTO.md`, linha B14 do REG, FONTES §1.2 (período das automáticas), §1.3 (camada da Hidroweb) e §7 (uso dos dois arquivos), `RASCUNHO_EMENDA3_D39.md`, `RASCUNHO_LIMITES_S3_D39.md` e `FALTA_PARA_RODAR_2026-12-13.md`.

**Achados que pedem "pode" próprio (não mexidos):**
1. D39: nota datada no fim com o que as decisões de 20 e 21/12 completam: B14 aprovado e lista congelada (a l.3, a l.635 e a l.639 dizem o contrário); vizinhas da DS-1; rótulo da hora (a l.720 diz que não está definido); cadastro do GHCN-Daily e malha do IBGE; (A1) a (D1) e as camadas (a) a (e) do sorteio; normal = média; |viés| como métrica principal; candidato da "uma estação de fora"; concorrente sem dia em comum com p = 1.
2. CLAUDE.md: a lista de pendentes e as tarefas agendadas citam prazos vencidos (D8 em 01/12, CEMADEN em 21/12).
3. `encadeamento_d39.py`, aviso do cabeçalho: diz que "rede|código" vale em todas as etapas; vale do qc em diante. É código. `janela_d39.py` e o teste dele ainda dizem que o rótulo da hora de cada fonte não está conferido.

## 3. O que falta até o "pode gravar" do SAB_V2 (1961–2025), na ordem
**A. Feito, só com dados sintéticos:** lista congelada (29c1136); B14 (3e07c15); duplicatas, qc para ~22 mil estações, limites e correção do "nan" (c038037, eca0ab5, d6ef724, 0f4a77e); janela, pixel, admissão, validação cruzada e CHIRPS (fe95d86, 1c0b1f6); leitura (cda12ad, 8f862bd, b2ac3a1, 370fc50); normais (23fb6ae); deslocamento (23cc9b6); encadeamento (f52f863, 370fc50); montagem em 16 bits (066379f); camadas do sorteio (67f01fe).

**B. Sorteio da rede guardada (RG-4, semente 20261219):** a célula está pronta (item (5)); ele roda; o resultado é conferido e gravado com SHA-256 antes de qualquer comparação (item (17)).

**C. Antes de rodar a fase 1 com os dados reais (não começado, salvo indicação):**
1. Tirar da grade as estações gêmeas a até 1 km das guardadas (RG-6, D39 l.632) e as 6 estações de teste: passo novo no encadeamento, com teste antes.
2. Decisões do §4, itens 1 a 6.
3. Vizinhas da DS-1 no código (item (7): escrito, sem revisão e sem commit); o teste fonte a fonte das camadas B e C (D39 l.77-78) também não tem código. [nota de 22/12/2026: o item (7) foi revisado e está no repositório, nº 233; o código do ZIP está superado]
4. Altitude SRTM das estações (item (12)) [nota de 22/12/2026: a célula está no repositório, nº 237; falta rodar]; altitude do pixel, ilhas, normais na grade, Angström, vento, satélite e "uma estação de fora" ainda fora do encadeamento.
5. CHIRPS: listas mensais com SHA-256 (VZ-1, D39 l.615) e a data da última imagem (PS-1, l.614) (item (10)). [nota de 22/12/2026: a célula está no repositório, nº 235; falta rodar]
6. Arquivo único com os números do `regras` da rodada real: hoje os valores ficam nos testes e na célula do sorteio.
7. Memória e tempo com dados reais, e o roteiro por partes (item (13)); tarefa na fila (não existe). [nota de 22/12/2026: roteiro no repositório, nº 238; a tarefa na fila segue sem existir]

**D. Rodar e julgar:** rodar por partes; resolver os pares "A_DECIDIR"; gerar a grade diária das 8 bandas (só existe a interpolação em pontos); `REPROVADOS.csv` (D39 l.91); quadro × BR-DWGD (§4 do D39; sem código); pontos pendentes do §5 (`PONTOS_PENDENTES_AAAA.csv`).

**E. As 8 bandas do ERA5-Land em 1961–2025:** aplicar na grade as correções já decididas (D38, emenda de desvio, item 3). O T2 na grade não existe (`QUADRO_20_VARIAVEIS_2026-12-12.md`, seção 16).

**F. Montar e conferir:** adaptador do Earth Engine com a trava (item (14)) [nota de 22/12/2026: escrito, nº 239]; nova leitura da cota (item (11); a última é de 14/12, `pesquisa/resultados_d39/COTA_EE.md`); ensaio de um ano por década no SAB_SIM e as conferências da seção D do REG.

**G. Fechar:** auditoria profunda (CLAUDE.md, regra 0b, "Fim do fluxo"); etapa 2 da R1; "pode gravar" do V2, que nenhuma mensagem dele deu até aqui.

**Com prazo:** `rastro_pacotes` antes de 10/01/2027 (o artefato mais novo dos caches vence nessa data; seção F do REG); conferência semanal: falha se a defasagem do ERA5 passar de 10 dias (11/01/2027, `pre_gravacao_v2.py`); D8 (previsão): resultado previsto para 23 a 26/12 (REG, tabela C); 31/12/2026: trava só do SAB_V1.

## 4. Decisões do responsável em aberto
**Travam a fase 1 com dados reais:**
1. **Precipitação repetida entre redes.** A DA5-1 (D39 l.441-442) só resolve as variáveis do ar. Na precipitação, o par duplicado ANA × GHCN-Daily ou INMET × GHCN-Daily sai "A_DECIDIR" e a rodada para (OD-2, l.435; `duplicatas_d39.py`, função `fonte_original`). Nas outras 4 redes, o controle de 11/12 (`pesquisa/resultados_d39/qc_2b2/PAREAMENTOS.csv`) só achou 3 pares a decidir, já resolvidos pela escolha 3; ANA convencional × telemétrica sai inconclusivo (334 dias, contra o mínimo de 365). Opções: (1-1) RECOMENDADO: na precipitação também fica a série da rede de origem (INMET ou ANA/Hidroweb) e sai a cópia do GHCN-Daily, como diz a D39 l.59-60; qualquer outro par sem regra segue parando a rodada. Protege a camada A e a rede guardada; custo: perdem-se os dias que só a cópia tem (não contado). (1-2) fica a série com mais dias com dado; custo: a cópia, da camada B, pode tomar o lugar de uma estação da A. (1-3) manter a parada e decidir par a par depois de ver a contagem; custo: a rodada espera. ⚠ Nas três, a cópia lançada com um dia de diferença não é pega (a decisão usa defasagem 0); olhar as colunas r_info de ±1 dia.
2. **O que é "fonte" no teste da camada B (D39 l.77-78)**, item (8). Opções: (2-1) RECOMENDADO: a rede da lista congelada × camada (GHCN-Daily, Hidroweb B, Hidroweb C, telemétricas B e C; as telemétricas só têm 2026 e ficam para a gravação de 2026), cada fonte sozinha contra a grade só da camada A, com o |viés| como métrica principal e uma família de Holm por variável (proposta nova: o protocolo não fixa isso para este teste); (2-2) cada responsável ou operadora (998 nomes na B: quase sem força estatística); (2-3) toda a B como uma fonte só (contraria "fonte a fonte"); (2-4) primeira gravação só com a camada A (mais barata; deixa 1.345 postos da Hidroweb de fora e pede desvio declarado).
3. **Tolerâncias das variáveis do ar nas duplicatas** (0,05 °C; 0,5 ponto percentual; 0,05 m/s; D39 l.413 e l.569): provisórias desde 13/12. Opções: (3-1) RECOMENDADO: contar antes, só em leitura, o passo de cada fonte nos dados reais, e então fixar metade do passo (com passos diferentes, metade do maior, como a TR-1); (3-2) fixar já os três valores.
4. **Redes da lista congelada sem leitor.** Já decidido, não reabrir: SONDA e BSRN fora do sorteio e da grade, só como verdade independente da radiação solar (RG-14, D39 l.647-649); GHCNh, verdade independente das variáveis do ar, fora da grade (escolha 7A, D38 l.417 e l.495-497, em vigor com o B14); BR-DWGD, comparação e reserva (D39 §4 e §5). Em aberto: o papel das torres LBA e do NASA POWER (produto em grade, não estação) e, para ler GHCNh, SONDA e BSRN, a agregação e a janela do dia. Sem recomendação fechada: falta a ficha de cada uma. Não trava a rodada; sem esses leitores, decide a validação cruzada, com o aviso "sem verdade independente" (D38 l.408-410).
5. **Séries curtas na validação:** a D39 l.71 aceita qualquer tamanho; o `encadeamento_d39.py` tira da validação também. Opções: (5-1) RECOMENDADO: passo próprio de validação com as curtas, como diz o protocolo; (5-2) deixar fora, com desvio declarado.
6. **Tolerância das trocas de metadado das automáticas** (`leitura_d39.py` l.124-127): hoje qualquer diferença em latitude, longitude ou altitude entre os arquivos vira troca, corta a série na DS-1 e confirma quebra no QC. Opções: (6-1) RECOMENDADO: contar antes, só em leitura, as trocas e o tamanho delas, e fixar a tolerância antes de rodar; (6-2) rodar como está, sem tolerância.

**Não travam a fase 1:**
7. **Código OMM do GHCN-Daily** (escolha 11, item (8)): ele só acha candidatos e não decide duplicata (D39 l.414-415). Opções: (7-1) RECOMENDADO: manter vazio; (7-2) preencher no GHCN-Daily e nas convencionais do INMET, depois de conferir que os códigos são iguais (código, teste e revisão).
8. **DS-1 nas telemétricas:** a DS-1 pede ao menos 365 dias em comum em 2 anos civis (D39 l.393-394), e a lista só tem 334 dias de 2026; a decisão de 21/12 21:06:30 UTC diz que a DS-1 corrige cada estação delas, o que nunca acontece com estes dados. Opções: (8-1) RECOMENDADO: aceitar o deslocamento 0 com aviso, com nota datada; (8-2) reabrir o mínimo de dias só para elas.
9. **T2 (evapotranspiração real) na grade, 1961–1979 e 2020–2025:** fazer o código ou deixar fora da primeira gravação, com aviso. Trava a montagem.
10. Regra do ano corrente (itens 3, 4, 7 e 8), itens PROPOSTA do D42, D40: valem para 2026 em diante.

## 5. Item (9): o que ainda está aberto das pendências antigas
| Pendência | Situação | O que trava |
|---|---|---|
| PDF de Xavier et al. (2022) | fechada: a referência foi conferida em 16/12, e em 21/12 ele mandou o PDF e o suplemento (falta só o registro no FONTES, já autorizado; [nota de 22/12/2026: registrado no FONTES §8, nº 234]) | nada |
| Fila parada desde 04/12: `d23b_refazer`, `k16`, `resolucao_modis` | aberta: rodar ou retirar, uma por vez. Recomendação: retirar a `resolucao_modis` (o AppEEARS já cobriu, `pesquisa/resultados_resolucao/APPEEARS.md`); as outras duas podem esperar | nada na primeira gravação |
| Nota (c) de 16/12 ("BR-DWGD calibrado" não aparece no registro) | aberta. Recomendação: "BR-DWGD como está, com aviso"; na velocidade do vento a 2 m, com os 3 degraus já decididos (D38, emenda de desvio, item 5) | a redação e o valor de `fonte`, antes de gravar |
| Nota (e) de 16/12 (cada mês gravado uma vez × imagens diárias) | aberta no papel; com 1961–2025 primeiro, só vale para 2026 em diante | nada na primeira gravação |
| Tolerâncias das variáveis do ar | aberta (§4, item 3) | a etapa das duplicatas com dados reais |

## 6. O que só existe fora do repositório
- No ZIP `SAB_passagem_outra_conta_2026-12-21.zip`, entregue a ele: a célula do sorteio (versão 5), o código do item (7) sem revisão, as células do BR-DWGD e as já usadas, os relatórios de 20 e 21/12 (a varredura de 21/12 é a que o REG cita como "etapas"; o §3 acima fica no lugar dela) e as notas de trabalho. [nota de 22/12/2026: o item (7) foi revisado e está no repositório, nº 233; o código do ZIP está superado] [nota de 22/12/2026: ZIP trocado pelo `SAB_passagem_outra_conta_2026-12-22.zip`]
- Com ele: os PDFs de Xavier et al. (não vão ao repositório, que é público) e o de Durre et al. (2010).
- No Drive dele: `MyDrive/SAB_downloads_D39` (ghcnd-stations.txt e BR_Pais_2024.zip) e as redes da pasta "SAB INMET"; os SHA-256 estão no FONTES §4 e §7.
