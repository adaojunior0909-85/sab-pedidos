# FRENTE F: contradições entre documentos e decisões (SAB_V1 → SAB_V2)

Auditoria só de leitura. Estado lido: `origin/validacoes-2` em **fdd6bed4** (12/12/2026, 00:32 UTC), exportado com `git archive` para /tmp (fora do clone). O clone local continua em 4cadc24b; nada foi alterado.

`git log` no início e no fim (12/12): a ponta é **fdd6bed4** "D38: emenda 5 gravada", e antes dela fad49ac6 "D39: recomendação auditada da emenda 3 no rascunho". Nenhum commit depois de fdd6bed4. Os dois commits novos em relação ao clone estão na tabela (assuntos 1, 2, 3, 11 e 18).

Critério de "em vigor": o registro mais novo aprovado pelo responsável, com as palavras dele. Gravidade **alto** quando o texto velho pode levar a uma decisão errada.

Ids da frente E citados quando o assunto é o mesmo (não repetidos como novos): E-A1, E-A2, E-A3, E-A4, E-M1, E-M10, E-M12, E-B5, E-B7.

---

## 1. Tabela de consistência (uma linha por assunto)

| # | Assunto | O que cada documento diz (arquivo:linha, data) | EM VIGOR (palavras e data) | Textos velhos que pedem nota | Nota de conversa que disse o contrário | Grav. |
|---|---|---|---|---|---|---|
| 1 | Histórico 1961–2025, variáveis do ar (P, Tmax, Tmin, UR, Rs, u2, ETo, DPV) | `SAB_V2_DECISOES.md:181` B13: P, temperaturas, UR e radiação das automáticas "permanecem como dado principal" (BR-DWGD; 07/12). `CONTINUAR_AQUI.md:195–201`: o mesmo. `PROTOCOLO_D39:17–18`: "Até o D39 decidir, a regra do B13 continua valendo". `D39:21` e emenda 2 (`:190–227`, 11/12): fase 1 = 8 bandas da grade própria. `D38` emenda 5 3.3 (`:391–394`, 11/12): Tmax, Tmin, UR, u2, Rs, DPV e ETo "passam a vir da grade própria do D39"; até o B14 vale o B13; se o D39 for reprovado, BR-DWGD sem correção região × mês, com aviso. `D38` emenda 4 item 7 (`:~290`): região × mês sobre o BR-DWGD. `SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md:54–55, 105`: "quem decide … é o M1 (automáticas 2000–2026, independentes)". `D37 §1:27` e `RESUMO_SAB_V2.md:49`: "demais variáveis sem mudança até o D10". `FALTA_SAB_V2.md:33–36`: dependem do D10. `PERIODOS_FONTES:13`: "7 variáveis do BR-DWGD". | **Emenda 5 do D38** (fdd6bed4), autorizada com "Pode registrar com (c)" (11/12 21h26 BRT). Ar do histórico = grade própria (D39, fase 1). BR-DWGD = provisório até o B14 e reserva se o D39 for reprovado. Antes dela: D39 e2, "Grava a emenda…" (11/12 ~11h46). | B13 (`SAB_V2_DECISOES:181`), `CONTINUAR:195–201`, `D39:17–18` (sem dizer o que vale depois), `SAB_COMPLEMENTO:54–55/105`, `D37 §1:27`, `RESUMO_SAB_V2:49` (as duas cópias), `FALTA:33–36`, `PERIODOS:13`, `D38` e4 item 7 (sem nota de que ficou só para 2026 em diante). | `.task-notes/…T3Xr…/working-notes.md:29` (11/12 ~10h40): "Hoje: 1961–2025 dessas 7 = grade BR-DWGD". Era correto como "hoje", mas sem dizer que a decisão já era grade própria. O B13 sem nota é a fonte provável da recomendação "deixar o ar no BR-DWGD". | **alto** (F-A1) |
| 2 | Histórico 1961–2025, precipitação | `D38` e4 item 3 (`:~250–265`): C0 BR-DWGD / C1 X7reg / C2 F2w / C3 F2w+X7reg sobre o BR-DWGD, decidido em postos da ANA. `D38` emenda 5 (`:418–419`): a relação com os itens 3, 4 e 6 "continua decisão própria". `D39` e2: P na grade própria; a relação com o D38 e4 fica "fora do escopo". `SAB_V2_DECISOES:79` (A2): F2w "decidido" (04/12). `:172` (B4): F2w no histórico "pendente". | **Nenhuma decisão final.** Duas vias abertas em paralelo: D38 e4 item 3 (sobre o BR-DWGD) e D39 fase 1 (grade própria). A emenda 5 não incluiu a precipitação na lista do item 3.3. | A2 `:79` (mostra o F2w como decidido para o histórico), `PLANO_SAB_V2.md` (V2 = BR-DWGD corrigido). | `T3Xr:32`: "itens 3 (precip histórico sobre BR-DWGD) e 7 … viram reserva (D39 §5)". **Não registrado**: a emenda 5 mantém o item 3 como decisão própria. | **alto** (F-A6) |
| 3 | Histórico, vento a 2 m | `D38` emenda 5 `:391`: vento na grade própria. A mesma emenda, `:418–419`: a relação com o item 6 (vento sobre o BR-DWGD) "continua decisão própria". `:353`: o vento §4.3 segue na fase 2. | A emenda 5 (11/12 21h26), mas **ela se contradiz**. | — | — | **alto** (F-A5) |
| 4 | Histórico, solo e água (umidade do solo sm05/sm100, escoamentos, ET real, transpiração, temperaturas do solo e da superfície) | `PERIODOS:14`: ERA5-Land. `SAB_V2_DECISOES` A2: ERA5-Land com fator SMAP. `D39` e2: na fase 1, as outras 8 vêm do ERA5-Land calibrado. `D40` (rascunho, 11/12 12h38): fase 2 com Noah-MP v5 1961–2026 a 0,1°; reservas VIC 5 e, por pixel, ERA5-Land calibrado. `SAB_COMPLEMENTO`: "temperatura da folha" × `PADRAO` "temperatura da superfície". | Fase 1: ERA5-Land calibrado (D39 e2). Fase 2: **D40 ainda é RASCUNHO**, não aprovado. | `PLANO_SAB_V2` (não fala em fase 2). | — | médio (F-M10) |
| 5 | Fonte de 2026 e do ano corrente | `D37` e3 (`:168–189`): prioridade BR-DWGD ("definitiva") > ERA5-Land calibrado > GFS, com teste T-troca. `SAB_V2_DECISOES:178` (B10): troca ERA5 → BR-DWGD desligada no motor. `:208` (C): BR-DWGD 2026 e teste de troca. `D39 §6` (`:140–148`): troca anual pelo SAB-E, "sem depender do autor". `D39:24–25`: refeito todo ano. `D38` emenda 5 3.3: correção região × mês sobre o BR-DWGD "fica só para 2026 em diante"; a calibração de 2026 contra o BR-DWGD fica "decisão à parte". `REGISTRO_MANUAL.md:108`: "2026 provisório até o BR-DWGD cobrir 2026". | **Sem regra única.** D37 e3 (BR-DWGD) e D39 §6 (SAB-E) apontam para lados opostos. A emenda 5 deixa a calibração de 2026 "à parte". | `D37` e3, B10, linha C `:208`, `REGISTRO_MANUAL:108`. | `G2KB8:36–39`: "em aberto: calibração de 2026". É coerente, mas não aponta o conflito. | **alto** (F-A4) |
| 6 | Previsão | `PLANO_SAB_V2` D8: GFS calibrado; `:114` "previsão por conjunto (GEFS) a abrir". `D37` e1 (`:78–107`): X7reg sobre o GFS; M2r/T2/U0b nos dias previstos. `D39` e2 item 4: previsão "fora do escopo". `D40`: não trata a previsão do solo. `SAB_V2_DECISOES:206–207` (C): F1–F3 ~06/01/2027, D8 ~23–26/12. `CLAUDE.md:24` e `PERIODOS:16`: 15 dias. `REGISTRO_GERAL:20`: 16 dias. | GFS calibrado pela matriz (V1; D37 e1). **Não há registro** de previsão com identidade própria. | Todos os textos acima tratam o GFS calibrado como destino final. | `T3Xr:29`: "Previsão continua de modelo (GFS) com calibração própria". | **alto** (F-A7) |
| 7 | O que é o SAB_V2 | `SAB_V2_DECISOES:44` ("decisão de 30/11, PLANO"): "todas as correções aprovadas", sem D39/D40. `SAB_VERSOES_V1_A_V2:22`: "V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10". `PLANO_SAB_V2`: BR-DWGD corrigido. Topo do `SAB_V2_DECISOES:16–20` e `D39` e2: fase 1 = D39; fase 2 = D40. | D39 e2 (11/12 ~11h46) e D40 (rascunho, 11/12 12h38), confirmados pela emenda 5 (11/12 21h26). | `SAB_V2_DECISOES:44`, `SAB_VERSOES:22`, `PLANO`, `RESUMO_SAB_V2`. | — | **alto** (F-A9) |
| 8 | Papel do BR-DWGD | B13 (`:181`): "base principal". `D37` e3: fonte "definitiva" de 2026. `D38` e4: base dos tratamentos C0–C3 e do item 7. `D39` e emenda 5: comparação no histórico, provisório até o B14 e reserva se o D39 for reprovado. `D39 §6`: troca anual sem o autor. | Ar do histórico: **reserva e provisório** (emenda 5). Precipitação e 2026: ainda abertos (linhas 2 e 5). | B13, `D37` e3, `CONTINUAR:195–201`. | `T3Xr:29` (ver linha 1). | **alto**, contado em F-A1/F-A4 |
| 9 | M0 × M2r/M7reg | `SAB_V2_DECISOES:88` (A2): M2r/M7reg "só no SAB_SIM; entrar no V2 depende do relatório (ver C)". `:205` (C): M7reg em "5 pedaços"; o relatório decide. `CLAUDE.md:78`: "fica o M0". `RESUMO_RESULTADOS.md:13–14, 37`: "O M0 fica". `SAB_VERSOES:198`: "cortado ≤ 3,0%". `D38` emenda 5 §6: o M7REG_SIM não decide; o M7reg é decidido pela vazão (CAMELS-BR) em todas as regiões. | Emenda 5 §6 (11/12 21h26). | `SAB_V2_DECISOES:88` e `:205`, `CLAUDE.md:78`, `RESUMO_RESULTADOS:13–14/37`, `SAB_VERSOES:198` (E-A3). | `T3Xr:6`: "recuo Norte 26% passa (≤30%)". Velho frente à emenda 5. | médio (F-M5; parte é E-A3) |
| 10 | T0 × T2 | `SAB_V2_DECISOES:85` (A2): T2 listado como decidido. `D38` (T4/T5a): veto, tratar individualmente (T2m/T2λ). `CLAUDE.md:82`: "fica o T0". `RESUMO_RESULTADOS:17`: "O T0 fica". `RESUMO_SAB_V2`: sem o veto do T4 (REVISAO ponto 2). | Regra do D38 §1: veto leva a tratamento individual; ainda decide-se na rodada única (B14). | A2 `:85`, `CLAUDE.md:82`, `RESUMO_RESULTADOS:17`, `RESUMO_SAB_V2`. | — | **alto** (F-A2) |
| 11 | F0 × F2w | `SAB_V2_DECISOES:79` (A2): F2w decidido 04/12. A3: F0 substituído pelo F2w. `:172` (B4): F2w no histórico pendente. `CLAUDE.md:89`: "fica o F0". `RESUMO_RESULTADOS:22, 25`: "Fica o F0". | F2w em 2026 decidido (04/12). No histórico, pendente (B4 e D38 e4 item 3). | `CLAUDE.md:89`, `RESUMO_RESULTADOS:22/25`. | — | médio (F-M6) |
| 12 | X1 × X7reg | `SAB_V2_DECISOES:80` (A2): X7reg. `D37` e1: X7reg sobre o GFS. `CLAUDE.md:86`: "fica o X1". `RESUMO_RESULTADOS:20, 25`: "Fica o X1". | X7reg (A2). | `CLAUDE.md:86`, `RESUMO_RESULTADOS:20/25` (E-M12). | — | médio (F-M6) |
| 13 | U0b | `SAB_V2_DECISOES:89` (A2): U0b decidido. A3: U0T/U0Tn de fora. `:169` (B1): reavaliar com o U_quadro novo. `RESUMO_RESULTADOS:16`: "**Entra o U0T no SAB_V2**" (conferido em `pesquisa/resultados_d13/V4.md:14`). `COMPARATIVO_TRATAMENTOS_2026-12-04:18, 78–80`: o U0b entra pela regra; o U0bc tem viés menor. `D38` emenda 5 §4: fase 2 por blocos de 2° (semente 20261212). V1.9: o Sul volta à V1.8. | U0b em A2, com B1 aberto e o teste da emenda 5 §4 pendente. | `RESUMO_RESULTADOS:16` (diz o contrário da A3), `CONTINUAR:100` (E-A1). | — | **alto**, contado em F-A3 (U0T); o resto é E-A1 |
| 14 | Radiação Norte × 0,941 e ETo N/NE | `SAB_V2_DECISOES:82, 84` (A2): × 0,941; ETo × 0,928 / × 0,923. `PLANO:35, 37, 98`: aprovada (D6). `CLAUDE.md:75`. `RESUMO_RESULTADOS:31` (D30): "o fator contínuo substitui o fator por região". `SAB_VERSOES:247–259` (nota de 11/12 09h45): a V1.8 gravada **não** tem o × 0,941. `D35:603–604`: premissa. | Sem registro novo. A nota de 11/12 09h45 diz que o V1 gravado não aplica o fator, e o D30 diz que o fator contínuo substitui o regional. | A2 `:82/84`, `PLANO:35/37/98`, `CLAUDE.md:75` (E-A4). | — | **alto** (F-A8 = E-A4, com lugares extras) |
| 15 | V1.9 como última do SAB_V1 | `D35` emenda 11-a (`:540–550`). `SAB_V2_DECISOES:114` (08/12 ~14h15). `CONTINUAR:155–158`: sem V1.10. `REGISTRO_GERAL.md:350–378`: "V1.9 REPROVADA" (D7, 29/11). `SAB_VERSOES:21`: "testada 04/12, Sul λ = 0" (E-B5). `FALTA:18`: o λ = 0 no Sul "vai na V1.9". `RESUMO_RESULTADOS:39`: "S7 entra λ = 0 no Sul". | V1.9 é a última (08/12). O Sul volta à V1.8 (92d4c237). | `REGISTRO_GERAL:350–378` (o mesmo nome para outra versão), `SAB_VERSOES:21`, `FALTA:18`, `RESUMO_RESULTADOS:39`. | — | médio (F-M4) |
| 16 | SAB_V1 sai do Earth Engine depois do V2 | `SAB_V2_DECISOES:12` (11/12 17h41–43, "Deixe tudo isso registrado então blz"). `CONTINUAR:26–27` coerente. `PLANO:5, 27`: "o V1 continua disponível", "nunca é regravado". `FALTA:59` e `SAB_V2_DECISOES:220`: "escolher se o usuário pode pedir V1 ou V2". | `SAB_V2_DECISOES:12` (11/12). | `PLANO:5/27`, `FALTA:59`, `SAB_V2_DECISOES:220` (ficam sem sentido se o V1 sai). | — | baixo (F-B6) |
| 17 | Janela da precipitação | `CLAUDE.md:88`: "D20 (janela do dia fica como hoje)". `JANELA_DA_PRECIPITACAO.md:8–13`: 12–12 UTC até 2025, 00–24 em 2026 e na previsão. `PLANO:111`: 12–12. `PROTOCOLO_D20:22`: ANA às 10 UTC. `BRDWGD_COMO_FOI_FEITO:21`: automáticas 10–10 UTC. `PADRAO:81–89` (pendência 6) e `D39` e2 5.2: pendente. fad49ac6 (rascunho da emenda 3 do D39): recomenda 10–10, com 12–12 como alternativa. | **Nada decidido.** Pendência 6 do PADRAO e emenda 3 do D39 em rascunho. | `CLAUDE.md:88`, `JANELA:13`, `PLANO:111` (E-B7). | `T3Xr:134` (11/12 ~20h40): recomendou **12–12 UTC**. `ESCOLHAS_E3_D39.md:3`: 12–12. Às ~21h15 (fad49ac6) a recomendação virou **10–10 UTC**. O responsável recebeu duas recomendações opostas em ~35 min. | médio (F-M1) |
| 18 | Formato do asset (imagem por mês, bandas, inteiro com escala) | `PADRAO:100–113`: `SAB_V2_AAAA_MM`, banda `<nome>_AAAAMMDD`, "16 × até 31 = até 496 bandas"; plano B, uma imagem por dia. `PADRAO:117–118`: inteiro com escala "decide-se na rodada única". `SAB_V2_DECISOES:177` (B9): proposta, inteiro de 16 bits, 248 bandas. | B9 é **proposta** (11/12 16h16, "NÃO é decisão"). | `PADRAO:100/109` escrito como se estivesse decidido (E-A2). | — | médio (F-M8; parte é E-A2) |
| 19 | Resolução 0,1° × 0,05° | `D39` e1 (`:157+`): teste 0,1° × 0,05°; "cota não foi conferida". `D40:106`: banda da fase 1 a 0,05° agregada a 0,1° (proposta). `D40 §1`: 0,1°. `PADRAO`: grade única 394 × 394. | Sem decisão. O teste do D39 e1 é pendente. | `PADRAO` (não trata bandas de 0,05° e 0,1° na mesma imagem), `D39` e1 item 5 (a cota foi lida em 11/12). | — | médio (F-M7) |
| 20 | "Esperar tudo e decidir de uma vez" | `SAB_V2_DECISOES:126`: "DECISÃO EM VIGOR (07/12 ~03h30)", sem marca de encerrada. `D38` e4 item 12: decide de uma vez. `CONTINUAR:102, 105`. Na prática, decisões entram uma a uma (D39 e1/e2, nomes, emenda 5). | Rodada única B14 (`:182`). | `:126` (E-M1). | — | médio (E-M1, não contado de novo) |
| 21 | Rodada única (B14) | `SAB_V2_DECISOES:182`. `D38` emenda 5 `:393, 481`. `PASSAGEM_2026-12-09_NOITE:65`. | B14 (coerente). | — | — | sem contradição |
| 22 | Nomes das bandas (cwd × def, sm05/sm100) | `PADRAO:142–144`. Topo do `SAB_V2_DECISOES:8` (11/12 20h30). O texto de 19h30 (`:10`) ainda diz "cwd", corrigido às 20h30. | `PADRAO` e `SAB_V2_DECISOES:8` (11/12 20h30). | — | — | sem contradição |
| 23 | Downloads das redes (ISD/GHCN, BSRN…) | `D38` emenda 5: uma tarefa da fila do GitHub "pode" baixar, com "pode" por fonte ("o bloqueio é da rede desta conversa"). `CONTINUAR:39`: downloads "esperam o responsável liberar os sites". | Emenda 5 (11/12 21h26). | `CONTINUAR:39`. | `T3Xr:96`: o responsável respondeu "**Pode, pelo GitHub**" e a conversa **recusou** ("seria outro caminho… regra 4"). Depois a emenda 5 registrou esse mesmo caminho. | médio (F-M2) |
| 24 | Leitura inicial de uma conversa nova | `CLAUDE.md:10–15` (validacoes-2): ler CLAUDE + SAB_V2_DECISOES + a passagem mais nova. A mais nova é `PASSAGEM_2026-12-09_NOITE`; não há passagem de 10 nem de 11/12. `CLAUDE.md:73–93` "Decididos (situação 30/11)". `origin/main:CLAUDE.md`: só um ponteiro. `SAB_V2_DECISOES` seção G: o CLAUDE da main "é de 06/12". `ANDAMENTO.md`: cabeçalho de 02/12, última entrada de 09/12 13h30. | — | `CLAUDE.md:73–93` (E-M12), seção G, `ANDAMENTO`. | — | médio (F-M3) |
| 25 | Registros gerais | `REGISTRO_GERAL.md` e `REGISTRO_MANUAL.md` param em 29/11 (o apêndice automático "refeito em 29/11 19:48" também). `REGISTRO_GERAL:56`: regra 2 com o SAB_V2 paralelo. | — | Os dois arquivos, sem aviso de que pararam. | — | médio (F-M9) |
| 26 | Semente 20261212 | `D38` emenda 5 §4: blocos de 2° do SMAP. `D40`: a mesma semente para outra coisa (proposta). | — | — | — | baixo (F-B4) |

---

## 2. Achados por gravidade

### ALTO (9)

**F-A1. B13 sem nota de superação: o ar do histórico aparece como BR-DWGD "principal".** NOVO.
- Onde: `registro/SAB_V2_DECISOES.md:181`, `registro/CONTINUAR_AQUI.md:195–201`, `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:17–18`; também `SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md:54–55, 105`, `PROTOCOLO_D37 §1:27`, `RESUMO_SAB_V2.md:49` (as duas cópias), `FALTA_SAB_V2.md:33–36`, `PERIODOS_FONTES:13`.
- Evidência: B13 "… permanecem como dado principal". A emenda 5 do D38 (fdd6bed4, `:391–394`; "Pode registrar com (c)", 11/12 21h26) diz que Tmax, Tmin, UR, u2, Rs, DPV e ETo "passam a vir da grade própria do D39", e que o BR-DWGD é só provisório até o B14 e reserva se o D39 for reprovado. O SAB_COMPLEMENTO diz que o M1 "independente" decide, e a emenda 5 trata o M1 como dentro da amostra (o BR-DWGD usa as automáticas).
- Por que é furo: quem lê o B13 ou o CONTINUAR (a leitura inicial) conclui que o ar fica no BR-DWGD. É a origem provável da recomendação que o responsável recebeu.
- Correção: nota datada no B13, no CONTINUAR:195 e no D39:17 ("superado pela emenda 5 do D38, 11/12 21h26: ar = grade própria; BR-DWGD só provisório até o B14 e reserva"). Marcar o SAB_COMPLEMENTO:54–55/105, o D37 §1, o RESUMO_SAB_V2:49 e o FALTA:33–36 como velhos.

**F-A2. T2 aparece como decidido em A2, sem o veto do D38.** NOVO (o RESUMO_SAB_V2 já era o ponto 2 da REVISAO).
- Onde: `SAB_V2_DECISOES.md:85`; `CLAUDE.md:82` ("fica o T0"); `RESUMO_RESULTADOS.md:17`.
- Evidência: A2 lista o T2 entre as "correções que entram (decididas)". O D38 (T4/T5a) vetou o T2 e mandou tratar individualmente (T2m/T2λ). O CLAUDE.md e o RESUMO_RESULTADOS ainda dizem T0.
- Por que é furo: três documentos dão três respostas (T2, T0, individual). Uma decisão tomada com a A2 levaria o T2 vetado ao V2.
- Correção: nota na A2:85 com o veto e o que fica pendente na rodada única; marcar o CLAUDE.md:82 e o RESUMO_RESULTADOS:17.

**F-A3. RESUMO_RESULTADOS (automático, 11/12 18:31) lista resultados superados sem marca, entre eles "Entra o U0T no SAB_V2".** NOVO.
- Onde: `registro/RESUMO_RESULTADOS.md:13–14, 16, 17, 20, 22, 25, 31, 37, 39` (a origem do l.16 foi conferida em `pesquisa/resultados_d13/V4.md:14`).
- Evidência: l.16 "Entra o U0T no SAB_V2" contra A2:89 (U0b) e A3 (U0T fora); M0, T0, X1 e F0 "ficam"; D30 "fator contínuo substitui o regional"; S7 "λ = 0 no Sul".
- Por que é furo: o arquivo é regerado e tem data recente, então parece atual. Quem o lê acha que o U0T entra.
- Correção: o gerador deve marcar "superado por …" em cada resultado com decisão posterior, ou o arquivo ganha um cabeçalho dizendo que não é registro de decisão.

**F-A4. A fonte de 2026 e do ano corrente não tem regra única.** NOVO.
- Onde: `PROTOCOLO_D37` e3 `:168–189`; `SAB_V2_DECISOES.md:178` (B10) e `:208`; `PROTOCOLO_D39 §6:140–148`; `D38` emenda 5 3.3 (`:391–394`); `REGISTRO_MANUAL.md:108`.
- Evidência: o D37 e3 prioriza o BR-DWGD como "definitiva" para 2026. O D39 §6 faz a troca anual pelo SAB-E "sem depender do autor". A emenda 5 empurra a correção região × mês sobre o BR-DWGD para 2026 em diante e deixa a calibração de 2026 contra o BR-DWGD como "decisão à parte".
- Por que é furo: com o histórico vindo da grade própria e 2026 calibrado para parecer o BR-DWGD, sobra um degrau em 2025/2026. O responsável quer histórico e ano atual próprios, e nenhum registro diz qual referência calibra o ano corrente.
- Correção: abrir uma decisão "referência do ano corrente" (grade própria do ano × BR-DWGD) e anotar no D37 e3 e no B10 que dependem dela.

**F-A5. A emenda 5 do D38 se contradiz no vento a 2 m.** NOVO (commit fdd6bed4).
- Onde: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:391` × `:418–419` × `:353`.
- Evidência: l.391 põe o vento na grade própria. l.418–419: "A relação com os itens 3, 4 e 6 da emenda 4 (precipitação e velocidade do vento a 2 m sobre o BR-DWGD) continua decisão própria". l.353 mantém o vento §4.3 na fase 2.
- Por que é furo: o mesmo texto, gravado há poucas horas, dá duas fontes para o vento do histórico.
- Correção: na própria emenda (por nova emenda, já que a 5 foi gravada), dizer se o item 6 da emenda 4 vira reserva ou continua teste.

**F-A6. A precipitação do histórico tem duas vias em paralelo, e uma conversa disse que uma delas "virou reserva".** NOVO.
- Onde: `D38` e4 item 3; emenda 5 `:418–419`; `D39` e2 (fora do escopo); `SAB_V2_DECISOES.md:79` × `:172`; `.task-notes/…T3Xr…/working-notes.md:32`.
- Evidência: o D38 e4 item 3 testa C0–C3 sobre o BR-DWGD e a emenda 5 o mantém como "decisão própria". O D39 e2 põe a P na grade própria. A A2:79 mostra o F2w como decidido, e a B4:172 como pendente. A nota T3Xr:32 disse ao responsável que o item 3 "vira reserva (D39 §5)", o que não está em nenhum registro.
- Por que é furo: o responsável pode achar que a P já é da grade própria, ou aprovar o C1–C3 sem ver que concorre com ela.
- Correção: registrar a ordem (grade própria primeiro; C0–C3 como reserva, ou o contrário) e corrigir a A2:79 para "2026 em diante".

**F-A7. A previsão com identidade própria não tem protocolo; todos os textos tratam o GFS calibrado como destino.** NOVO.
- Onde: `PLANO_SAB_V2` D8 e `:114` ("GEFS a abrir"); `D37` e1 `:78–107`; `D39` e2 item 4 (fora do escopo); `D40` (não trata a previsão do solo); `SAB_V2_DECISOES.md:206–207`; `.task-notes/…T3Xr…/working-notes.md:29`.
- Evidência: o em vigor é X7reg/matriz sobre o GFS. A nota T3Xr:29 disse "Previsão continua de modelo (GFS) com calibração própria". O pedido do responsável (previsão "com identidade própria minha e com o maior rigor estatístico e literário possível") não está registrado em lugar nenhum.
- Por que é furo: sem registro, cada conversa repete "GFS calibrado". As variáveis de solo da fase 2 (D40) não têm previsão definida.
- Correção: registrar o pedido como pendência com protocolo próprio, antes de ver os dados (regra 5): base de modelos ou conjunto, pós-processamento, verificação e previsão das variáveis do D40.

**F-A8. Radiação Norte × 0,941 e ETo N/NE como decididos.** JÁ CONHECIDO (E-A4); lugares extras.
- Onde: além do E-A4, `PLANO_SAB_V2.md:35, 37, 98`, `RESUMO_RESULTADOS.md:31` (D30), `CLAUDE.md:75`.
- Evidência: A2:82/84 dizem decidido. A nota de 11/12 09h45 (`SAB_VERSOES:247–259`) diz que a V1.8 gravada não tem o × 0,941. O D30 diz que o fator contínuo substitui o regional.
- Correção: a do E-A4, estendida a esses lugares.

**F-A9. "O que é o SAB_V2" está desatualizado na seção de decisões.** NOVO.
- Onde: `SAB_V2_DECISOES.md:44`; `SAB_VERSOES_V1_A_V2_2026-12-07.md:22`; `PLANO_SAB_V2.md`; `RESUMO_SAB_V2.md`.
- Evidência: "todas as correções aprovadas" e "V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10", sem a fase 1 (D39) nem a fase 2 (D40).
- Por que é furo: é o primeiro parágrafo de definição que uma conversa nova lê. Ele descreve o V2 como o V1 corrigido (BR-DWGD + ERA5-Land), o oposto da base própria.
- Correção: nota em `:44` e `SAB_VERSOES:22`: "SAB_V2 = fase 1 (D39, grade própria do ar) + fase 2 (D40, rascunho, modelo próprio de solo e água) + correções aprovadas em 2026 em diante; ver a emenda 5 do D38".

### MÉDIO (10)

- **F-M1. Janela da precipitação: recomendações opostas em ~35 min.** `CLAUDE.md:88` e `JANELA:13` ("fica como hoje", 12–12), `PLANO:111` (12–12), `BRDWGD_COMO_FOI_FEITO:21` (automáticas 10–10). A nota T3Xr:134 (~20h40) e `ESCOLHAS_E3_D39.md:3` recomendaram 12–12. fad49ac6 (~21h15, `AUDITORIA_E3_D39.md:8, 15, 42`) passou a recomendar 10–10. Nada decidido. A parte do CLAUDE/JANELA é E-B7; a troca da recomendação é NOVA.
- **F-M2. Downloads: o pedido do responsável foi recusado e depois registrado.** `.task-notes/…T3Xr…:96`: "Pode, pelo GitHub", recusado pela conversa. A emenda 5 registra esse caminho. `CONTINUAR:39` ainda diz "esperam liberar os sites". NOVO.
- **F-M3. Leitura inicial sem passagem de 10–11/12.** `CLAUDE.md:10–15` manda ler a passagem mais nova, que é de 09/12. D39 e2, D40 e a emenda 5 só aparecem no topo do SAB_V2_DECISOES. Junto: `CLAUDE.md:73–93` (E-M12), seção G, `ANDAMENTO` parado em 09/12. NOVO na parte das passagens.
- **F-M4. Duas versões com o nome V1.9.** `REGISTRO_GERAL.md:350–378` ("V1.9 REPROVADA", D7, 29/11) × V1.9/V19R atual. Também `SAB_VERSOES:21` (E-B5), `FALTA:18`, `RESUMO_RESULTADOS:39`. NOVO quanto ao nome duplicado.
- **F-M5. M7reg: "depende do relatório" × "o relatório não decide".** `SAB_V2_DECISOES:88, 205` e `CLAUDE.md:78` × emenda 5 §6 (vazão CAMELS-BR). Nota T3Xr:6 ("26% passa"). Parte é E-A3; NOVO quanto à emenda 5.
- **F-M6. F0/X1 "ficam" em textos velhos.** `CLAUDE.md:86, 89`, `RESUMO_RESULTADOS:20, 22, 25` × A2/A3. E-M12 em parte.
- **F-M7. Resolução mista sem formato.** O D39 e1 (0,05°) e o D40:106 (0,1°) contra o `PADRAO` (grade única 394 × 394) e o B9. NOVO.
- **F-M8. Formato escrito como decidido.** `PADRAO:100/109` × B9 `:177` e `PADRAO:117` ("rodada única"). Parte é E-A2.
- **F-M9. REGISTRO_GERAL e REGISTRO_MANUAL param em 29/11, sem aviso.** NOVO.
- **F-M10. Fase 2 (solo e água) ainda em rascunho, sem nota nos textos que descrevem o V2.** O D40 não foi aprovado e o `PLANO` não o cita. Ligado ao F-A9.

### BAIXO (6)

- **F-B1.** Horizonte da previsão: 15 dias (`CLAUDE.md:24`, `PERIODOS:16`, `D37` e1) × 16 dias (`REGISTRO_GERAL:20`).
- **F-B2.** `PERIODOS:13` "7 variáveis" × 8 (PADRAO/D39, com o DPV).
- **F-B3.** `SAB_COMPLEMENTO` "temperatura da folha" × `PADRAO` "temperatura da superfície".
- **F-B4.** Semente 20261212 para duas coisas (emenda 5 §4 e D40).
- **F-B5.** `D39` e1 item 5 "cota não conferida" (lida em 11/12, B9).
- **F-B6.** `PLANO:5, 27`, `FALTA:59` e `SAB_V2_DECISOES:220` supõem o V1 disponível ou escolhível, contra `SAB_V2_DECISOES:12` (o V1 sai do Earth Engine depois do V2).

**Total: 9 altas, 10 médias, 6 baixas** (o F-A8 é o mesmo assunto do E-A4, contado aqui pelos lugares extras).

---

## 3. Status dos já conhecidos (frente E e REVISAO_CONFERENCIAS)

| Id | Assunto | Status em fdd6bed4 |
|---|---|---|
| E-A1 | B1 antigo (U) | Continua aberto (`CONTINUAR:100`, `SAB_VERSOES:223–226`). A emenda 5 §4 acrescenta o teste por blocos e não anota o B1. |
| E-A2 | 248 × 496 bandas | Continua aberto (`PADRAO:100–113` × B9 `:177`). |
| E-A3 | M7reg "cortado ≤ 3,0%" | Continua aberto. A emenda 5 §6 muda o critério (vazão) e a linha C `:205` não foi anotada (F-M5). |
| E-A4 | × 0,941 | Continua aberto; lugares extras em F-A8. |
| E-M1 | "Esperar tudo" sem marca | Continua aberto (`:126`). |
| E-M10 | Seções B/C velhas | Continua aberto. Somam-se B13 (F-A1) e C `:205/:208` (F-M5, F-A4). |
| E-M12 | CLAUDE.md "Decididos" de 30/11 | Continua aberto (`CLAUDE.md:73–93`). |
| E-B5 | `SAB_VERSOES:21` | Continua aberto. |
| E-B7 | Janela no CLAUDE/JANELA | Continua aberto, agravado pela troca da recomendação (F-M1). |
| REVISAO ponto 2 | RESUMO_SAB_V2 sem o veto do T4 | Continua aberto (F-A2). |
| REVISAO ponto 8 | M1 dentro da amostra | Corrigido na versão gravada da emenda 5. O `SAB_COMPLEMENTO:54–55/105` ainda diz "independente" (F-A1). |

---

## 4. O que não consegui abrir ou conferir

- O texto exato da conversa que recomendou "deixar o histórico do ar no BR-DWGD" não foi localizado. As notas abertas (G2KB8, T3Xr) não trazem essa frase. A origem provável é o B13 sem nota (F-A1). **Não conferido.**
- As linhas exatas dos itens 3 e 7 da emenda 4 do D38 estão marcadas como "~" (lidas por trecho, sem o número exato). O conteúdo foi conferido.
- Não abri o estado dos PRs nem outros ramos além de `origin/validacoes-2` e `origin/main:CLAUDE.md`.
- Não abri o artigo original do BR-DWGD. A janela das automáticas (10–10 UTC) vem só de `BRDWGD_COMO_FOI_FEITO:21`.
- As decisões dadas só em conversa, sem nota, não puderam ser vistas.
- `.task-notes/…RfGs…` é de outro assunto (NEXUS-RURAL); ignorado.

---

## 5. Conferência das fontes

| Fonte | Aberta | Observação |
|---|---|---|
| `registro/SAB_V2_DECISOES.md` (fdd6bed4) | ✅ | linhas atuais conferidas |
| `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` (emenda 5) | ✅ | `:353`, `:391–394`, `:418–419`, `:481` conferidas |
| `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` | ✅ | |
| `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md` | ✅ | |
| `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` | ✅ | |
| `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` | ✅ | |
| `pesquisa/PLANO_SAB_V2.md` | ✅ | |
| `registro/CONTINUAR_AQUI.md` | ✅ | |
| `registro/RESUMO_RESULTADOS.md` + `resultados_d13/V4.md` | ✅ | |
| `registro/RESUMO_SAB_V2.md` (2 cópias) | ✅ | |
| `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md` | ✅ | |
| `registro/SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md` | ✅ | |
| `registro/PADRAO_NOMES_SAB_V2.md` | ✅ | |
| `registro/PERIODOS_FONTES_2026-12-07.md` | ✅ | |
| `registro/FALTA_SAB_V2.md` | ✅ | |
| `registro/REGISTRO_MANUAL.md`, `REGISTRO_GERAL.md` | ✅ | |
| `registro/ANDAMENTO.md`, `AUDITORIA_PROJETO.md` | ✅ | |
| `registro/PASSAGEM_2026-12-09_NOITE.md` | ✅ | |
| `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` | ✅ | |
| `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md` | ✅ | |
| `entrega/JANELA_DA_PRECIPITACAO.md`, `PROTOCOLO_D20`, `resultados_d20` | ✅ | |
| `CLAUDE.md` (validacoes-2 e main) | ✅ | |
| `.task-notes` G2KB8, T3Xr, RfGs | ✅ | |
| `sab_v2_preparo/` (RASCUNHO_EMENDA5, REVISAO_CONFERENCIAS) | ✅ | |
| `ESCOLHAS_E3_D39.md`, `AUDITORIA_E3_D39.md` | ✅ | |
| Conversa da recomendação "ar no BR-DWGD" | ❌ | não localizada |
| PRs e outros ramos | ❌ | fora do que foi aberto |
| Artigo do BR-DWGD | ❌ | não aberto |

---

## 6. Commits novos

- **fdd6bed4** (emenda 5 do D38, 12/12 00:32 UTC). Em vigor para o ar do histórico. Contradiz:
  - a si mesmo no vento (F-A5);
  - o B13, a l.44 e a A2 do SAB_V2_DECISOES, que não foram anotados (F-A1, F-A9, F-A2);
  - o `CONTINUAR:39` sobre os downloads (F-M2);
  - a linha C `:205` do M7reg (F-M5).

  Deixa abertos a precipitação (F-A6) e 2026 (F-A4).
- **fad49ac6** (rascunho da emenda 3 do D39). Recomenda 10–10 UTC depois de a conversa ter recomendado 12–12 meia hora antes (F-M1). Não muda nenhum protocolo.
- `git log` final (12/12): nenhum commit depois de fdd6bed4.
