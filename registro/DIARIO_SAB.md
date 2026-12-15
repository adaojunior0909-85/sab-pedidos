# Diário cronológico do SAB (registro/DIARIO_SAB.md)

Criado em 13/12/2026 a pedido do responsável ("Pode criar um registro cronológico detalhado do SAB ... com cada decisão, pedido, 'pode', commit, resultado e pendência, com data, hora e fonte"). Só texto; nenhuma regra, margem ou classe muda.

**Como ler:** a Parte 1 lista, em ordem, todos os commits do ramo `validacoes-2` (fonte = o hash do commit; hora de Brasília como gravada pelo git). A Parte 2 guarda o que só existe na conversa (pedidos e "pode" do responsável), com o commit que o executou. A Parte 3 lista o que está pendente em 13/12/2026 ~23h. Para o texto completo de qualquer item, abra o commit (`git show <hash>`) ou `registro/SAB_V2_DECISOES.md`.
**Manutenção:** acrescentar no fim da Parte 1 e da Parte 2 a cada commit e a cada "pode"; nunca apagar linha.

## Parte 1. Commits do validacoes-2 (fonte: git log)

### 13/12/2026 (60 commits)
| Hora | Hash | Tipo | O que foi |
|---|---|---|---|
| 04:40 | `eb5c5be` | regra de trabalho | Registro: três pendências do responsável (umidade do solo 0–100 cm, temperaturas do solo e da superfície, margem em unidade física das variáveis do ar de 2026), sem recomendação (só texto; nenhuma regra muda) [skip ci] |
| 04:42 | `a230d31` | regra de trabalho | CLAUDE.md: nota de 13/12 nas linhas D12, D14, D17 e D21 (substituídas pelo que está nas seções A2 e A3 do registro); só texto, nada apagado [skip ci] |
| 04:43 | `13d9231` | regra de trabalho | Registro: quadro das 20 variáveis do SAB_V2 (resultados até 12/12) e linha do topo; só leitura, nenhuma regra muda [skip ci] |
| 04:44 | `279e7be` | decisão | Registro: conflito PENDENTE do responsável sobre os extremos do Sul no P1 (decisão de 08/12 × D38 §1 de 12/12), sem recomendação (só texto; nenhuma regra muda) [skip ci] |
| 04:46 | `7332740` | regra de trabalho | Registro: lacuna 8 do quadro das 20 variáveis com a lista completa do §1.2 do D38 (só texto; nenhuma regra muda) [skip ci] |
| 04:52 | `3313a84` | pendência | Registro: PENDENTE do responsável, decisões gravadas por 'pode' amplo a confirmar ou reabrir uma a uma (só texto; nenhuma regra muda) [skip ci] |
| 04:55 | `bfa8d32` | decisão | Registro: decisão R1 (rodada única em duas etapas) confirmada pelo responsável; só texto, nenhum item da etapa 1 aprovado [skip ci] |
| 05:27 | `17d6d92` | decisão | Registro: B10 (R2) confirmada pelo responsável (só texto) |
| 05:29 | `06bc984` | decisão | Registro: decisão 1a confirmada pelo responsável (só texto) |
| 05:30 | `663ba47` | decisão | Registro: decisão 1b confirmada pelo responsável (só texto) |
| 05:30 | `a09ca2b` | decisão | Registro: decisão 1c confirmada pelo responsável (só texto) |
| 05:31 | `0c4462d` | decisão | Registro: decisão 2a confirmada pelo responsável (só texto) |
| 05:32 | `cf5db17` | decisão | Registro: decisão 2b confirmada pelo responsável (só texto) |
| 05:32 | `34b4c39` | decisão | Registro: decisão 2c confirmada pelo responsável (só texto) |
| 05:33 | `86918cd` | decisão | Registro: decisão 2d confirmada pelo responsável (só texto) |
| 05:33 | `7b0ea7b` | decisão | Registro: decisão 3a confirmada pelo responsável (só texto) |
| 05:34 | `6af9efb` | decisão | Registro: decisão 3b confirmada pelo responsável (só texto) |
| 05:34 | `990d5b0` | decisão | Registro: decisão 3c confirmada pelo responsável (só texto) |
| 05:35 | `f33a9db` | decisão | Registro: decisão 3d confirmada pelo responsável (só texto) |
| 05:35 | `f751db1` | decisão | Registro: decisão 4a confirmada pelo responsável (só texto) |
| 05:36 | `cc829ea` | decisão | Registro: decisão 4b confirmada pelo responsável (só texto) |
| 05:37 | `71d50ad` | decisão | Registro: decisão 4c confirmada pelo responsável (só texto) |
| 05:38 | `873846a` | decisão | Registro: decisão 4d confirmada pelo responsável (só texto) |
| 05:40 | `3f85ad4` | registro/código | Registro: conferência semanal da gravação já corrigida pelo PR #51 (só texto) |
| 05:44 | `57c9840` | passagem | Registro: passagem de 13/12 (madrugada) para continuar em outra conta (só texto) |
| 05:54 | `306b520` | registro/código | D39: lista do que falta para a fase 1 poder rodar (só texto) |
| 05:59 | `e146bd0` | registro/código | Registro: pontos em que a grade própria piorar mantêm o BR-DWGD com aviso (só texto) |
| 06:08 | `b6d1dc7` | pendência | Registro: PENDENTE, opções de tratamento adicional nos pontos em que a grade própria piorar (só texto) |
| 06:14 | `c076a19` | registro/código | D39: especificação do cruzamento de estações das redes novas com INMET e ANA (só texto) |
| 06:24 | `f4e11a9` | decisão | D39: escolhas 1A, 2B, 3A e 4A na especificação do cruzamento de estações (só texto) |
| 06:26 | `4effe14` | passagem | Registro: acréscimo à passagem de 13/12 com as decisões e arquivos de depois das 02h50 (só texto) |
| 06:28 | `5162318` | registro/código | D39: tolerância de idêntico nas variáveis que não são chuva na especificação do cruzamento (só texto) |
| 06:29 | `311fc21` | registro/código | D39: pares co-localizados em coluna própria na especificação do cruzamento (só texto) |
| 06:30 | `4e9a558` | registro/código | Registro: pontos em que a grade própria piorar valem só os tratamentos previstos; A e B fora do V2 (só texto) |
| 06:32 | `eeea095` | registro/código | D39: BR-DWGD como mais uma lista de estações na especificação do cruzamento (só texto) |
| 06:42 | `3986b36` | decisão | SAB_V2: decisão do responsável sobre juntar decisões só de texto num único pode (só texto) |
| 06:43 | `434c700` | decisão | SAB_V2: seis escolhas do responsavel registradas e pendencias correspondentes marcadas como resolvidas (so texto) |
| 06:44 | `5818776` | passagem | Passagem de 13/12: seção 9 com o que foi feito depois do 8 (só texto) |
| 07:06 | `07855d2` | decisão | SAB_V2: conflito do vento (escolha 4 x D38 3.3 e D39) registrado como pendente; escolha 4 suspensa (so texto) |
| 07:08 | `ef36918` | passagem | Passagem de 13/12: auditoria final da manha e texto para outra conta (so texto) |
| 07:08 | `27b75b8` | passagem | Passagem de 13/12: corrige a contagem de commits (so texto) |
| 08:18 | `448e858` | rotina automática | Coleta da previsão do SAB_V2 (2026-12-13) |
| 08:55 | `573ff00` | rotina automática | Capa: anomalia atual (2026-12-13) |
| 09:02 | `2aeacf5` | passagem | Passagem de 13/12: rascunho do pre_gravacao_v2 (barrado pelo decisor) e resultado da revisao (so texto) |
| 14:41 | `aefbca5` | rotina automática | Painel da fila (2026-12-13 14:41 UTC) [skip ci] |
| 18:30 | `52e94aa` | regra de trabalho | Regra 9: exceção de juntar decisões só de texto num único pode (só texto) |
| 18:40 | `17fbfb9` | registro/código | Registro: opção (a) do vento (grade própria do D39 com o BR-DWGD de reserva) e notas nos cinco trechos (só texto) |
| 20:05 | `cac123c` | decisão | Registro: escolha 17A (pre_gravacao_v2 fica em rascunho) e três PENDENTE marcados como resolvidos (só texto) |
| 20:10 | `aeed1d6` | decisão | Registro: escolha 12A (E3 contra a precipitação entregue no V2, mesmo pixel) (só texto) |
| 20:20 | `cf2e181` | decisão | D13 e registro: escolha 3A (solo 0–100 cm como está) como desvio declarado da emenda 2 (só texto) |
| 20:24 | `8cc641b` | decisão | Passagem de 13/12 (noite): escolhas gravadas e não gravadas, ordem dos próximos pode e comando para outra conta (só texto) |
| 20:32 | `9edb8a7` | decisão | Registro: escolha 5A (histórico, ano atual e previsão com identidade própria) e notas RESOLVIDO (só texto) |
| 20:39 | `b04e250` | decisão | Escolha 7A: GHCNh no lugar do ISD/GSOD na emenda 5 do D38, nota datada e entrada no registro (só texto) |
| 21:28 | `c960c84` | decisão | Escolha 8A: downloads no aparelho do responsável, para o Drive; nota na emenda 5 do D38 e entrada no registro (só texto) |
| 21:34 | `f8cf554` | decisão | Registro: correção das marcas da escolha 7A (RESOLVIDO e nota sobre a 0b) (só texto) |
| 21:39 | `ccae8ca` | registro/código | D39: emenda do §5 (13/12/2026), contagem e porcentagem de pontos no BR-DWGD sem régua; entrada no registro (só texto) |
| 21:46 | `7b8c7aa` | regra de trabalho | Regra de coerência do bloco recomendado: regra 9 do CLAUDE.md, item 12 do decisor-sab e entrada no registro (só texto) |
| 21:55 | `f9f184d` | decisão | D38: emenda da ordem da fase 2 (13/12/2026), primeira das 2 emendas de desvio da escolha 6A; entrada no registro (só texto) |
| 22:06 | `29ff91a` | decisão | D39: emenda das redes que chegarem depois (13/12/2026), segunda das 2 emendas de desvio da escolha 6A; entrada no registro (só texto) |
| 22:19 | `3db19a1` | registro/código | D39: emenda da unidade do ponto (13/12/2026), pixel avaliado pelas estações de teste; entrada no registro (só texto) |

### 15/12/2026 (a Parte 1 parou em 13/12; os commits de 14/12 e os de 15/12 anteriores a este ainda não estão aqui, ver `git log`)
| Hora | Hash | Tipo | O que foi |
|---|---|---|---|
| ver `git log` | este commit (ver `git log`) | registro/código | Teste sintético da função de decodificação em pesquisa/sab_v2/teste_decodificacao_v2.py; entrada no registro; diário (sem a função) |
| ver `git log` | este commit (ver `git log`) | registro/código | Função única de decodificação do SAB_V2 em pesquisa/sab_v2/decodificacao_v2.py (teste PASSOU, 117 OK); entrada no registro; notas datadas; diário (sem os adaptadores) |
| ver `git log` | `b5959ad` | registro | D39: rascunho da geometria e da entrega a 0,05° na emenda 3 (grade aninhada, máscara, entrega só a 0,05°, veto com o pixel de 0,1° do BR-DWGD); linha no topo do registro; só texto, não grava no protocolo |
| ver git log | 99fcc8c | decisão | Forma da gravação se alguma variável sair a 0,05° (duas coleções, duas imagens mensais por mês); linha no topo do registro e nota datada no item (1) da entrada de 15/12; só texto |
| ver git log | 766ec04 | registro | D39: rascunho da referência de 0,1° do §5 passo 5 em 2026 (pixel de 0,1° que contém o de 0,05°, da fonte que a regra do ano corrente der para os pontos pendentes do §5; sem interpolação; com aviso; segue pendente); nota datada no item (e) da seção da geometria a 0,05° e linha no topo do registro; só texto, não grava no protocolo |
| ver git log | a34b5b3 | registro | D39: rascunho do "mesmo pixel" da 12A a 0,05° (escoamento superficial pela E3 em cada pixel de 0,05° com o k3 do pixel de 0,1°; P − Qs e ETo − ETr no pixel de 0,05°; evapotranspiração real de 0,1° nos 4 pixels, sem interpolação); nota datada no item (e) da seção da geometria a 0,05° e linha no topo do registro; só texto, não grava no protocolo |
| ver git log | 5bd1d3b | registro | D43: rascunho do protocolo do descasamento entre as variáveis do ERA5-Land a 0,1° e as de 0,05° (T0 a T6, R1 a R3 só como teste), com as correções C1 a C4 do decisor-sab; linha no topo do registro; só texto, nada roda |
| ver git log | 9aaabfa | registro | D39: nota de conflito do k3 substituto a 0,05° (média de 1991–2020 do D9 × k3 do mês até o dia da D38 emenda 10 item 3), sem decisão; nota datada no item (e) da seção da geometria a 0,05° e linha no topo do registro; só texto, não grava no protocolo |
| ver git log | 2904e21 | registro | D39: rascunho do k3 substituto a 0,05° (nos dias com ERA5-Land diário e sem o ERA5-Land mensal, k3 do mês até o dia, como na D38 emenda 10 item 3; nos dias de previsão segue em aberto até o T3 do rascunho do D43); nota datada no item (e) da seção da geometria a 0,05° e linha no topo do registro; só texto, não grava no protocolo |

## Parte 2. Pedidos e "pode" do responsável em 13/12/2026 (fonte: conversa; commit que executou)

| Ordem | Pedido ou "pode" (resumo fiel) | Resultado | Commit |
|---|---|---|---|
| 1 | Ler o CLAUDE.md do validacoes-2, o registro e as passagens de 13/12; mostrar só o estado e o próximo "pode" | Feito, só leitura | (nenhum) |
| 2 | "Pode registrar ... a escolha 5A" (histórico, ano atual e previsão com identidade própria) | Gravado | `9edb8a7` |
| 3 | Pergunta se algumas decisões podem ser juntadas; decisor-sab barrou juntar 7A+8A+13A num "pode" só (regra 9) | Barrado, sem commit | (nenhum) |
| 4 | "Pode gravar, só texto, a escolha 7A" (GHCNh no lugar do ISD/GSOD) | Gravado | `b04e250` |
| 5 | "Pode gravar ... a escolha 8A" (downloads no aparelho do responsável, para o Drive) | Gravado | `c960c84` |
| 6 | "Pode gravar ... notas RESOLVIDO 7A, 0b, 8A" | Gravado | `f8cf554` |
| 7 | "Pode gravar ... a escolha 13A" (emenda do §5 do D39) | Gravado | `ccae8ca` |
| 8 | "Pode gravar ... a regra de coerência do bloco recomendado" | Gravado | `7b8c7aa` |
| 9 | "Pode abrir um PR na main com só o .claude/agents/decisor-sab.md ... Eu junto" | PR #55 aberto (ele junta); **juntado em 14/12/2026, 00h43 UTC (merge `e5b5ad46`; anotado em 15/12)** | (PR #55, não é commit do validacoes-2) |
| 10 | "Pode gravar ... a primeira das 2 emendas de desvio da escolha 6A" (ordem da fase 2 do D38) | Gravado | `f9f184d` |
| 11 | "Pode gravar ... a segunda das 2 emendas" (redes que chegarem depois, D39) | Gravado | `29ff91a` |
| 12 | "Pode gravar ... Emenda da unidade do ponto (13/12/2026)", opção A (D39) | Gravado | `3db19a1` |
| 13 | Pedir ao decisor-sab que confira o texto do "pode" do código e do teste sintético da fase 2 do D38; pedir a lista auditada do que falta para a V1.9 e o V2 | Feito, só leitura | (nenhum) |
| 14 | "sim execute o recomendavel" (opção A, módulo comum da fase 2) | Resultou no "pode" seguinte | (nenhum) |
| 15 | "Pode escrever, só código e teste sintético, o módulo comum da fase 2 do D38 em pesquisa/sab_v2/d38_fase2_comum.py ... decisor-sab revisa ... com ❌, não há commit" | Módulo escrito; 1ª revisão: 3 ❌ (7.1 em dois pontos e nomes do dicionário) | **sem commit** |
| 16 | "Pode corrigir o d38_fase2_comum.py ... (1) contar descartadas e linha de saídas; (2) Saidas.retirar; (3) nome da variável e unidade do escoamento; (4) cabeçalho; (5) teste do Holm de 11. Depois, mandar de novo à revisão" | Corrigido; 2ª revisão: 3 ❌ novos (unidade do M7reg em KGE/NSE/r, nome "Umidade volumétrica do solo", estações suspeitas sem contagem) | **sem commit** |
| 17 | Pergunta sobre criar um "canal" com o máximo de detalhe para não perder informações; depois pedido de mudar de Sessões para Canais com o SAB | Expliquei que o canal se cria no aplicativo (botão + ao lado de Canais); nada criado por mim | (nenhum) |
| 18 | "Pode criar um registro cronológico detalhado do SAB (registro/DIARIO_SAB.md, só texto) ... Só isso." | Este arquivo criado; commit autorizado e feito depois | `eafe492` |
| 19 | Correções autorizadas por "pode" após as revisões 3ª a 10ª do decisor-sab, todas com ❌ (o texto dos ❌ da 3ª à 7ª não ficou em arquivo; o da 10ª: vetores datetime64 e timedelta64 viravam inteiro ao converter para objeto) | Corrigidos; cobertos pelos testes sintéticos 14 a 20 | **sem commit** até o item 21 |
| 20 | 11ª revisão do decisor-sab do módulo (md5 a011acda95a3fe0bf92d7251f6a255c9) | Sem ❌; fuzz de 1002 combinações sem divergência | (nenhum) |
| 21 | "Pode fazer um commit só no validacoes-2 com: (1) pesquisa/sab_v2/d38_fase2_comum.py ... (2) entrada no topo do SAB_V2_DECISOES.md; (3) linhas novas no DIARIO_SAB.md ..." (14/12) | Gravado: módulo, entrada no registro e este diário | commit de 14/12 (ver `git log`) |
| 22 | 14/12/2026 ~20h: "Pode reabrir ... só a codificação do escoamento superficial (mrros): uint16, escala 0,02, deslocamento −10 (faixa −10 a 1.300,68 mm, erro 0,01 mm), sem ramo int16" (só texto). Fonte: `registro/SAB_V2_DECISOES.md` (topo e linha B9) | Gravado: escoamento superficial (mrros) do SAB_V2 reaberto e fixado em uint16, escala 0,02, deslocamento −10 | `f81caf7` |
| 23 | 14/12/2026 ~20h: "Pode gravar, só texto, a linha de 14/12/2026 ~20h (linha nº 22 do DIARIO_SAB.md gravada; commit 6c51a8e) no registro/DIARIO_SAB.md" | Gravado: esta linha (nº 23) | `6c51a8e` é o commit da nº 22; o desta fica no `git log` |
| 24 | 15/12/2026 ~06h23: "Faça a opção recomendado" (opção A do decisor-sab ao "pode" de ~04h30, que não foi gravado por conflito no item 1): forma das 16 bandas na primeira gravação do SAB_V2; nenhum dia de 2027 até a etapa 2 da R1; Durre (1.828,8 mm e linha reta de 20 dias) marcado como conferido; PR #55 anotado como juntado (14/12/2026, 00h43 UTC, merge `e5b5ad46`) (só texto). Fonte: `registro/SAB_V2_DECISOES.md` (topo) | Gravado: entrada no topo do `registro/SAB_V2_DECISOES.md` (l.3 a 8), marcas no `RASCUNHO_EMENDA3_D39.md` (l.46, 139 e 157) e o PR #55 anotado neste diário (l.86, 105 e 111) | `a9b2359` |
| 25 | 15/12/2026 ~06h29: "Seguir com o passo 2" (opção 2 do quadro único do decisor-sab de 15/12): o D40 não é condição do primeiro "pode gravar" do SAB_V2; o V2 vai ao ar na etapa 2 da R1 com as 8 bandas do ERA5-Land calibrado; o D40 tem rodada e "pode gravar" próprios depois (só texto). Fonte: `registro/SAB_V2_DECISOES.md` (topo e linha B17) | Gravado: entrada no topo do `registro/SAB_V2_DECISOES.md` (l.3 a 7) e nota datada na linha B17 (l.409), sem apagar texto | `cc07524` |
| 26 | 15/12/2026 ~06h37: "Faça a opção recomendado" (opção 3 do quadro único do decisor-sab de 15/12): interface da função única de decodificação do SAB_V2 (módulo `pesquisa/sab_v2/decodificacao_v2.py`, TABELA, decodificar, bloco_js, ErroDecodificacao, adaptadores e metadados por dia como `<prop>_AAAAMMDD`); a função não é escrita (só texto). Fonte: `registro/SAB_V2_DECISOES.md` (topo) | Gravado: entrada no topo do `registro/SAB_V2_DECISOES.md` (l.3 a 8) | `82da6cf` |
| 27 | 15/12/2026 ~06h56: "Faça a opção recomendado" (opção 1 da revisão do decisor-sab de 15/12): commit do teste sintético da função de decodificação em `pesquisa/sab_v2/teste_decodificacao_v2.py`, sem mudança, depois das correções dos itens 10 a 14 e da revisão sem ❌; entrada no topo do `registro/SAB_V2_DECISOES.md`; RESOLVIDO na nota do teste da entrada da interface. Fonte: `registro/SAB_V2_DECISOES.md` (topo) | Gravado: teste, entrada no registro e este diário | este commit (ver `git log`) |
| 28 | 15/12/2026 ~07h03, ~07h11 e ~07h16: três "Faça a opção recomendado" (opções 1 das revisões do decisor-sab de 15/12): escrever a função única de decodificação do SAB_V2 em `pesquisa/sab_v2/decodificacao_v2.py`, sem commit (a revisão deu 1 ❌: a matriz não era conferida); corrigir o ❌ (recusa da matriz que não é de inteiros com pelo menos uma dimensão ou tem valor fora da faixa do tipo declarado); commit da função depois da revisão sem ❌, com entrada no topo do `registro/SAB_V2_DECISOES.md` e notas datadas nas entradas da interface e do teste. Fonte: `registro/SAB_V2_DECISOES.md` (topo) | Gravado: função, entrada no registro, notas e este diário | este commit (ver `git log`) |
| 29 | 15/12/2026 ~07h30, "Faça o recomendado" (passo 1 da opção 1 do rascunho do decisor-sab de 15/12): geometria e entrega a 0,05° da emenda 3 do D39 registradas só como rascunho (grade aninhada, máscara, entrega só a 0,05°, veto no §5 passo 5 com o pixel de 0,1° do BR-DWGD, itens em aberto); gravar no protocolo segue a condição de 12/12 02h34 (só texto). Fonte: `registro/SAB_V2_DECISOES.md` (topo) | Gravado: seção nova no `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` (l.203) e linha no topo do `registro/SAB_V2_DECISOES.md` (l.3) | `b5959ad` |
| 30 | 15/12/2026 ~07h40, "Faça o recomendado" (passo 2 da opção 1 do rascunho do decisor-sab de 15/12): forma da gravação se alguma variável sair a 0,05° na etapa 2 da R1 (cada mês gravado uma vez em duas imagens mensais de duas coleções, uma a 0,1° e outra a 0,05°, na geometria que for gravada na emenda 3 do D39; bandas <curto>_AAAAMMDD; plano B do registro/PADRAO_NOMES_SAB_V2.md linha 110 para cada coleção); o nome da segunda coleção e o teste de bandas a 0,05° na grade inteira ficam com "pode" próprio (só texto). Fonte: registro/SAB_V2_DECISOES.md (topo) | Gravado: entrada no topo do registro/SAB_V2_DECISOES.md (l.3) e nota datada no item (1) da entrada de 15/12 sobre a forma das 16 bandas (l.33) | 99fcc8c |
| 31 | 15/12/2026 ~07h52, "Faça o recomendado" (opção 1 do rascunho do decisor-sab de 15/12 sobre a referência de 2026): referência de 0,1° do §5 passo 5 do D39 em 2026 registrada só como rascunho (enquanto não houver BR-DWGD de 2026, o pixel de 0,1° que contém o pixel de 0,05°, da fonte que a regra do ano corrente der em 2026 para os pontos pendentes do §5, registro/REGRA_ANO_CORRENTE_SAB_V2.md §2.2, hoje PROPOSTA; sem interpolação, com aviso e motivo; o pixel segue pendente); seguem em aberto, cada um com "pode" próprio, o item 4 do §5 da regra do ano corrente, qual pixel fica em veto em 2026 e a marca de fonte por pixel; gravar no protocolo segue a condição de 12/12 02h34; não muda a regra do ano corrente (só texto). Fonte: registro/SAB_V2_DECISOES.md (topo) | Gravado: nota datada no item (e) da seção "Geometria e entrega a 0,05° (D39 l.302-303)" do pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md (l.213) e linha no topo do registro/SAB_V2_DECISOES.md (l.3) | 766ec04 |
| 32 | 15/12/2026 ~08h04, "Faça o recomendado" (opção 1 do rascunho do decisor-sab de 15/12 sobre o "mesmo pixel" da 12A): o "mesmo pixel" da escolha 12A quando a precipitação sair a 0,05° registrado só como rascunho (em cada pixel de 0,05° o escoamento superficial é a precipitação entregue × o k3 do pixel de 0,1° que o contém; P − Qs e ETo − ETr calculados no pixel de 0,05°; a evapotranspiração real do pixel de 0,1° vale, sem interpolação, para os 4 pixels de 0,05°; aviso de resoluções diferentes); seguem em aberto, cada um com "pode" próprio, o escoamento subsuperficial e o total a 0,05°, o teste da E3 contra os rios com a precipitação da grade própria e a leitura dos pedidos e do painel a 0,05°; gravar no protocolo segue a condição de 12/12 02h34 (só texto). Fonte: registro/SAB_V2_DECISOES.md (topo) | Gravado: nota datada no item (e) da seção "Geometria e entrega a 0,05° (D39 l.302-303)" do pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md (l.214) e linha no topo do registro/SAB_V2_DECISOES.md | a34b5b3 |
| 33 | 15/12/2026 ~08h12 e ~08h19, dois "Faça o recomendado" (rascunho do D43 do plano do decisor-sab de 15/12; depois, o commit com as correções C1 a C4 da revisão do decisor-sab): rascunho do protocolo D43, descasamento entre as variáveis do ERA5-Land a 0,1° e as de 0,05° (testes T0 a T6; R1 a R3 só como teste, com a entrega por emenda datada e pela régua do D38 §1; leitura pelo quadro de evidências do D35); gravar como protocolo, o script do T0 e cada disparo da fila têm "pode" próprio (só texto). Fonte: registro/SAB_V2_DECISOES.md (topo) | Gravado: pesquisa/resultados_d43/RASCUNHO_PROTOCOLO_D43.md e linha no topo do registro/SAB_V2_DECISOES.md | 5bd1d3b |
| 34 | 15/12/2026 ~08h29, "Faça o recomendado" (nota do conflito do k3 recomendada pelo decisor-sab de 15/12): nota de conflito, sem decisão: o k3 substituto da nota do "mesmo pixel" da 12A a 0,05° (média de 1991–2020, como no D9) conflita com a D38 emenda 10 item 3 (k3 do mês até o dia); a escolha 12A deixou a previsão e os dias provisórios sem decisão; o k3 substituto a 0,05° segue o que o responsável decidir, com "pode" próprio; o T3 do rascunho do D43 o mede; não escolhe entre o D9 e a D38 emenda 10; gravar no protocolo segue a condição de 12/12 02h34 (só texto). Fonte: registro/SAB_V2_DECISOES.md (topo) | Gravado: nota datada no item (e) da seção "Geometria e entrega a 0,05° (D39 l.302-303)" do pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md (l.215) e linha no topo do registro/SAB_V2_DECISOES.md (l.3) | 9aaabfa |
| 35 | 15/12/2026 ~08h44, "Faça o recomendado" (opção 1 da escolha do k3 recomendada pelo decisor-sab de 15/12): k3 substituto a 0,05° registrado só como rascunho: nos dias com ERA5-Land diário e sem o ERA5-Land mensal, o k3 do pixel de 0,1° usado a 0,05° é o do mês até o dia, como na D38 emenda 10 item 3, no lugar da média de 1991–2020 da nota do "mesmo pixel"; nos dias de previsão, sem ERA5-Land nenhum, o k3 substituto segue em aberto, com "pode" próprio, até o T3 do rascunho do D43; não muda o PROTOCOLO_D9 nem o PROTOCOLO_D38; gravar no protocolo segue a condição de 12/12 02h34 (só texto). Fonte: registro/SAB_V2_DECISOES.md (topo) | Gravado: nota datada no item (e) da seção "Geometria e entrega a 0,05° (D39 l.302-303)" do pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md (l.216) e linha no topo do registro/SAB_V2_DECISOES.md (l.3) | 2904e21 |

## Parte 3. Pendências em 13/12/2026 ~23h (fonte: estado_sab.py, auditoria de 13/12 e conversa)

- **Fila:** nada rodando, nada falhou. Pendentes desde 04/12: `d23b_refazer`, `k16`, `resolucao_modis` (disparar ou retirar, cada um com "pode").
- **PR #55** (decisor-sab.md na main): aberto, aguarda o responsável juntar. **RESOLVIDO: juntado em 14/12/2026, 00h43 UTC (merge `e5b5ad46`; anotado em 15/12).**
- **`pesquisa/sab_v2/d38_fase2_comum.py`:** não rastreado, sem commit. Aguarda o "pode" da correção dos 3 ❌ da 2ª revisão (unidade do M7reg só no MAE/RMSE e afins; nome "Umidade volumétrica do solo"; contagem das estações suspeitas na análise "sem suspeitas") e nova revisão do decisor-sab. Depois, "pode" do commit (com a entrada no topo do SAB_V2_DECISOES.md). **RESOLVIDO em 14/12/2026:** 11ª revisão sem ❌ e módulo commitado (itens 19 a 21 da Parte 2).
- **Pendências do módulo comum (14/12/2026):** o rótulo "sem dado" do grupo e a sensibilidade × 0,5 e × 2 ficam para o quadro refeito (emenda 4 item 12); a coluna "anos cobertos" (emenda 7 item 2) é da etapa da evapotranspiração real.
- **Fase 2 do D38, 4 etapas restantes** (evapotranspiração, precipitação, solo com ajuste no d37_u.py, escoamento): cada uma com "pode" próprio.
- **A confirmar na etapa do escoamento:** unidade do M7reg (mm/mês pela regra do B; o dicionário dá mm/dia para a grade diária).
- **Outros "pode" não dados:** emenda só de texto do ar de 2026; ~~registro da escolha 16A; nova leitura da cota do EE (só leitura); "pode gravar" do B9 no SAB_SIM~~ **RESOLVIDO em 14/12/2026:** escolha 16A registrada, cota relida e B9 PASSOU na 4ª versão (`e24e2fb`, grade lida de 452 × 391, não 394 × 394; resultado no topo do `SAB_V2_DECISOES.md`; o formato do SAB_V2 segue sem decisão); correções de texto "0b"; atualização do topo do `CONTINUAR_AQUI.md` e da passagem; `rastro_pacotes` antes de 30/12/2026 (artefatos `grandes-*` vencem); este diário no git.
- **Com o responsável:** ~~juntar o PR #55~~ (juntado em 14/12/2026, 00h43 UTC, merge `e5b5ad46`; anotado em 15/12); downloads da 8A (GHCNh, NASA POWER, INMET de dezembro, limpezas no Drive); trazer o PDF de Durre et al. (2010); confirmar as tarefas agendadas desta conta.
- **14/12 de manhã, só leitura:** conferir se a rotina dos membros do GEFS/ECMWF (D42) rodou (0 execuções desde 12/12); conferência semanal de 14/12 às 14h29; ERA5 de dezembro em janeiro de 2027.
- **Itens desatualizados na auditoria:** topo do `CONTINUAR_AQUI.md` (L3, L12), `PASSAGEM_2026-12-13_NOITE.md` §3, §4 e §6, `TAREFAS_AGENDADAS.md` §2, L262 e L263 do registro, cabeçalho do `COLETA_V17G.md`.
- **Não auditados:** `sab-motor` e `sab-previsoes` (HTTP 403 na auditoria).
