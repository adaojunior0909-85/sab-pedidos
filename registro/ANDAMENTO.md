# Andamento das auditorias e correções do SAB

> [nota de 24/12/2026, nº 418] o estado de hoje e a lista única do que falta estão no topo do `registro/CONTINUAR_AQUI.md`.

> [nota de 21/12/2026, auditoria para a passagem de conta] arquivo parado em 13/12; o estado de hoje está no topo do `registro/CONTINUAR_AQUI.md` e na `registro/PASSAGEM_2026-12-21_NOITE.md`.

Atualizado em **02/12/2026, ~15h30 (Brasília)**. Regra 0: qualquer alteração precisa da autorização do responsável. Para continuar em outra conversa: `CLAUDE.md` na raiz. Atualizado a cada conferência automática (a próxima é às 17h41).
Detalhes técnicos: `registro/CONTINUAR_AQUI.md`. Rodadas no GitHub: aba **Actions** → "Rotina - Conferência final (fila)".

**13/12, noite:** vento (a), 17A, 12A e 3A gravadas (`17fbfb9e`, `cac123cb`, `aeed1d64`, `cf2e1814`); PR #54 juntado, PR #53 fechado sem juntar; 5A, 6A, 7A, 8A, 13A e 16A feitas e ainda não gravadas. Ver `registro/PASSAGEM_2026-12-13_NOITE.md`.

**12/12, ~22h:** Emenda 1 ao D42 gravada (`63a588e4`), guarda da cópia V1.7 da rodada (`15fe0a3d`), auditoria das decisões (`e10fa126`), regra do NASA POWER (`01e1c218`), decisor-sab só leitura (PR #50 juntado). Código do K1* ainda não escrito. Em 13/12 conferir o motor (desde 23h07), a rotina dos membros (06h23) e a 1ª cópia da V17G (16h51). Detalhes: topo de `registro/CONTINUAR_AQUI.md`.

**09/12, ~13h30 (passagem):** leia `registro/PASSAGEM_2026-12-09_NOITE.md`. d38.py segue as emendas 2 e 3; `v19r_extrair` corrigido (CHIRPS só até 31/10) e cadeia `v19r_*` rodando; falta fechar o D37 (`m7reg_asset`, `d37_u_pm`) antes do `d38_quadro_final` (à mão, com pode próprio).

**09/12, ~03h (passagem):** leia `registro/PASSAGEM_2026-12-09.md`. V1.9 simulando no SAB_SIM (decisão ~11h–13h de 09/12; gravar só com "pode gravar"; PR #6 do motor juntado); sem V1.10 (tudo além da V1.9 vai ao SAB_V2); P1 e B1 pelo D38; D37 falta S 2026, U histórico, SMAP da tarde e m7reg (em faixas, depois da V1.9).

**08/12, ~13h40–20h10:** P1 pelo D38; V1.9 (emendas 9 e 10) escrita, testada e na fila; emenda 11 (V1.10) anulada pela 11-a; PR #6 no sab-motor; consertos do S, U e m7reg (contorno, nomes, faixas contra "out of memory"); 5 rodadas fantasmas que o GitHub não deixa cancelar.

**07/12, ~22h35:** K16 cancelada (o vigia a religou); vigia só religa cadeia com sinal nas últimas 12 h.

**07/12, ~18h25:** emenda 13 do D37 (variáveis das bases que já usamos e ficaram sem conferir: SMAP da tarde, MODIS Aqua, ponto de orvalho, CAMELS-BR, TerraClimate, SMAP L4, MOD16 potencial) escrita, testada e na fila.

**07/12, ~18h:** emenda 12 do D37 (máximo de dados por variável, 2026 parcial, mês válido com no máximo 3 dias seguidos faltando, sensibilidades da literatura) aplicada e testada; consertos do U, do S, do vigia e do D38; inventário dos períodos. U, S, A0 e inventário redisparados. Ver `registro/CONTINUAR_AQUI.md` (topo).

**07/12, ~03h30: ESPERANDO O D37 INTEIRO** (decisão do responsável: decidir tudo de uma vez). D38 §1–§3 ok no GitHub (03h24). Aviso na issue #25 e na conversa (tarefa agendada). Ver `registro/SAB_V2_DECISOES.md`, topo.

**07/12, 03h45:** D38 (protocolo fixado antes; `d38_quadro` e `d38_qc` no GitHub); vigias sem aviso; B2 encerrado; B3 = vento (3 degraus entram no V2); B5 → QC iterativo; T4 saiu (T2 → tratamento individual). Ver `registro/SAB_V2_DECISOES.md`, seção B0.

**07/12, 02h55:** decisões do SAB_V2 num só lugar: `registro/SAB_V2_DECISOES.md`. A0 e M7reg em pedaços (Earth Engine sem memória), B5
corrigido, GLEAM disparado; tudo na fila, aviso na issue #25.

**06/12, 22h15 (passagem da noite):** leia `registro/PASSAGEM_2026-12-06_NOITE.md`. T5 e emenda 9 do D37 (GLEAM 4.3a: evapotranspiração real e partes,
umidade do solo 5 e 95 cm, Ep, Ep_rad, Ep_aero, S) na fila; rastreabilidade (Releases do GitHub + manifestos SHA-256 em
`pesquisa/rastro/`) rodando; conversa do dia em `registro/conversas/CONVERSA_2026-12-06.md`.

**06/12, 19h05:** todo o D37 rodando no GitHub (A0, P1, P2, M1, U, T4, S, B5, D1); aviso único na issue #25 quando terminar.

**06/12, 18h35:** M1 (automáticas, todas as variáveis) e U1–U4 (umidade do solo em todas as células, 1961–2026, colocação tripla) escritos, testados e na fila. Faltam T4/T5, S1/S2, B5, D1.

**06/12, 18h05:** D37 emendas 3 (troca das fontes), 4 (estatística: blocos, Holm, ETS, ETCCDI...) e 5 (máximo de dados), autorizadas ("tudo bem rigoroso"); B, T, U refeitos: umidade do solo 2026 passa a "não aprovada". Detalhe no topo do `CONTINUAR_AQUI.md`.

**06/12, 17h50 (passagem entre contas):** tudo para a outra conta continuar e auditar em `registro/PASSAGEM_2026-12-06.md`; três propostas esperando o "pode" (troca das fontes GFS → ERA5-Land → BR-DWGD como regra do SAB_V2, conferência com o máximo de dados, testes M1 a D1).

**06/12, ~17h40 (antes escrito 17h50):** D37 emenda 2 (20 variáveis, alinhamento de pixel e dia); A0 na fila; PR #33 (coleta diária da previsão) para o responsável juntar; faltam M1, U1–U4, T4/T5, S1/S2, B5, D1.

**06/12, 16h45:** D37 emenda 1: do histórico até a previsão (matriz em `registro/RESUMO_SAB_V2.md`); faltam U3 (GLDAS) e a coleta da previsão.

**06/12, 16h35:** D37, teste de aprovação do SAB_V2 (atual × SAB_V2, todas as métricas). Parte local pronta; precipitação
na fila (`d37_p1`, `d37_p2`). Resumo: `registro/RESUMO_SAB_V2.md`.

**06/12, 16h20:** rotina de pedidos 2026.12.06 na main (PR #32): só "Precipitacao_Efetiva_mm", sem a janela no CSV. V1.8
diária em prova (só SAB_SIM). O que falta para o SAB_V2: `registro/FALTA_SAB_V2.md`.

**06/12, 15h30 (retomada na conta principal):** V1.8 gravada em 04/12 (conferida); AppEEARS concluído (05/12); na fila,
uma por vez: M7reg (falta ~1 rodada), depois D23 refeito, MODIS e K16. Detalhe no topo do `registro/CONTINUAR_AQUI.md`.

**02/12, noite (~23h20):** estado completo para a conversa nova no bloco "🧭 COMECE AQUI" do topo de
`registro/CONTINUAR_AQUI.md`. Rodando: cascata (E3 asset ok, E3 testes, depois E4 e E5), fase A dos modelos
alternativos (D35 emenda 3, execução 47017062002, `pesquisa/resultados_alternativas/FASE_A.md`) e resolução. Depois da
E5, a sequência automática segue até a V1.8 estratificada no SAB_SIM (para antes do SAB_V1); aviso na issue #25.

**02/12, tarde:** pacote da auditoria ponta a ponta aplicado (cascata, fila, D10, resolução; detalhe na auditoria).
D10 etapa 2 concluída (5 degraus de DADOS, todos no vento a 2 m). K26 rodadas 9–11 disparadas no main. Ensaios curtos
com dados reais antes de soltar a cascata E1 → E5 e a resolução.

**02/12:** inventário do que estava fora do repositório (commit c44fe84): `registro/INVENTARIO_FORA_DO_REPOSITORIO.md`,
5 notebooks do Drive em `registro/drive_colab_2026-12-02/` e `entrega/extras/teste_k25.py` (passou). Cascata corrigida
(id do dia; id da bacia; downloads com novas tentativas), E1 sendo refeita (o "350/350" anotado antes era do LOG de 01/12), testes da E0 redisparados; D27 refeito
(pareado); D10 etapa 2 e resolução rodando. Lista única do que falta: topo do `registro/CONTINUAR_AQUI.md`.

**01/12, tarde:** prontos D23 bases, D24 (D17 X2c e D21 nas automáticas), D25, D29, D30, D31, D32 (Sul × ANA: V1.8
confirmada), D33 (veto do Parnaíba não se sustenta), K26 1–4. Rodando: cascata de 2026 (D34/D35, asset SAB_SIM), D36 e
cascata do histórico. Passagem para outra conta: topo do `registro/CONTINUAR_AQUI.md`.

**01/12:** prontos D12 V4, D13 V4, D14 V4, D22 etapa B, D12 opções, D25, D26 e D27. Rodando D23 (SAB × 6 bases), D28 (virada
do mês), D29 (incerteza: IC 95%, Holm, limite ±50%) e D30 (fator contínuo × por região). Uma vigia dispara à mão o painel e
a capa quando o GitHub pula o horário. Estado do dia em `registro/CONTINUAR_AQUI.md` e `registro/PAINEL_FILA.md`.

## ✅ Concluídos

- 07/12: comparação SAB × Xavier com métricas (`registro/SAB_x_XAVIER_METODOS_2026-12-07.md`); D39 (grade própria a partir das estações) registrado como proposta em `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` (B14), sem rodar.

- 07/12: leitura completa de como o BR-DWGD foi feito (artigos 2016/2022, suplementar, relatório v_3.2.4) → `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`; B13 registrado (comparar com outras bases só o que o autor calculou ou estimou: ETo, radiação das convencionais, vento; o que vem de medição e análise com os dados do Brasil permanece como dado principal).

| Protocolo | O que testou | Resultado |
|---|---|---|
| D8 | Previsão GFS contra o dia ERA5 que a substitui | Roda todo dia na rotina da previsão (relato cresce com os dias) |
| D9 / D9-B | Escoamento superficial nunca acima da chuva | **Entra o E3** (escoamento = chuva × k do mês) |
| D11 | Escoamento subsuperficial | **Entra o R2** (fator limitado), com escada contínua no semiárido |
| D13, etapa A | Umidade do solo entregue hoje | **Precisa corrigir**: a previsão GFS trava no teto em ~50% dos dias; o histórico e 2026 também falham nas condições físicas |
| D15 | Temperatura do solo e da folha | **Nível de 2026 fica** (o GLDAS diz −0,8 °C e o satélite MODIS diz +1,6 °C: as referências discordam). **Previsão desses dias**: a regressão erra metade da persistência → segue para o teste com a previsão GFS real |
| D16 | Vento "previsível demais" na previsão estendida | Fica no piloto, **com aviso** (PR #17 juntado) |
| D12 | Escoamento treinado com a vazão de 897 bacias | **Fica o atual (M0)**: o melhor modelo (KGE 0,44 → 0,74 no Brasil) piora a Amazônia e o Nordeste atlântico ⚠️ *Resultado pela régua antiga; desde o D35 (01/12) a decisão é do responsável pelo quadro de evidências: pendente (lista em `registro/CONTINUAR_AQUI.md`, seção C).* |
| D14 | Evapotranspiração real contra o balanço das bacias | **Fica a atual (T0)**: o T2 baixa o viés de 8,4% para 4,4%, mas não cai os 5 pontos em todos os testes ⚠️ *Resultado pela régua antiga; desde o D35 (01/12) a decisão é do responsável pelo quadro de evidências: pendente (lista em `registro/CONTINUAR_AQUI.md`, seção C).* |
| D22, etapa A | Quanto o balanço hídrico não fecha | Sobram 40 mm/ano (+3% da precipitação) no Brasil; Norte 212 mm (+11%), Sul 12 mm (+1%) |
| D19 | RONI estimado nos meses sem número do NOAA | **Fica o atual** |
| D20 | O mesmo "dia" (12h–12h UTC) para todas as variáveis | **Fica como hoje** (a mudança não melhora o bastante) |
| Página e painel | Logos, duas portas, contador de acessos, gráficos no painel 2026.12.3 | **No ar** (implantado pelo responsável) |

## ⏳ Rodando no GitHub
- 09/12 ~06h45: **V1.9 revista** (D35 emenda 12), cadeia `v19r_baixar → v19r_extrair → v19r_analise → v19r_ensaio → v19r_asset → v19r_conferir`; resultados em `pesquisa/resultados_cascata/V19R_*.md`. Gravação pede outro "pode gravar".

| Protocolo | O que está fazendo | Depois |
|---|---|---|

| D13 | Dias de 2015–2023 prontos; etapa B disparada em 30/11, 20h20 (autorizada) | Escolhe o método de correção da umidade volumétrica do solo |
| D17 / D21 | ✅ Concluídos: fica o X1 com aviso nos extremos; fica o F0 (sem fusão) ⚠️ *Resultado pela régua antiga; desde o D35 (01/12) a decisão é do responsável pelo quadro de evidências: pendente (lista em `registro/CONTINUAR_AQUI.md`, seção C).* | Levar ao ESTATISTICAS |
| D23 | ✅ Concluído (diário e mensal); ressalva: 1961–2025 não é independente (BR-DWGD usa essas estações) | Separar 2026; emenda 1 com ERA5-Land, GLDAS, CHIRPS etc. |

## ⌛ Esperando

| Item | Esperando o quê |
|---|---|
| D15, fase 2 | ≥ 30 dias de fotografias da previsão GFS |
| D18 (umidade do ar na previsão) | Dados do INMET de dezembro (você baixa em janeiro) |
| Pacote V1.8 e SAB_V2 | Todas as decisões acima e o seu "pode gravar" |

## 📌 Com você (quando estiver num computador)

| O quê | Como |
|---|---|
| Visual novo da página (com anomalia atual) | Colar o `Formulario.html` novo no Apps Script e implantar nova versão (link em `registro/LINKS.md`). PR #19 (rotina diária 17h37) já juntado |
