# FRENTE E: registro de decisões e coerência texto × decisões × histórico (V1.0 → SAB_V2)

Auditoria só de leitura, 12/12/2026. Nada foi alterado nos clones; nenhum commit, PR, checkout ou chamada ao Earth Engine.
Fontes: clone `sab-pedidos` (ramo `validacoes-2`, HEAD `4cadc24`, raso: só 60 commits), clone `sab-motor` (`main`
`dc37e5e`) e, para o histórico, um clone completo à parte em `/tmp/e_audit/sp` (sem checkout; mesmo HEAD `4cadc24`,
1.998 commits; refs `refs/pull/35..44/head` buscadas só para leitura). Horários de commit em Brasília (BRT).
`gh api` de leitura foi recusado (HTTP 403), por isso o estado aberto/fechado dos PRs não foi lido pela API.

Resumo: **0 crítico, 4 alto, 12 médio, 8 baixo** (24 achados).

---

## 1. Achados por gravidade

### ALTO

#### E-A1. "B1 reavaliado" registrado com os quadros superados do U (HIST/LOCAL), não com o `U_quadro` novo
- **Onde:** `registro/AUDITORIA_PROJETO.md:28`; `registro/CONTINUAR_AQUI.md:91`; `registro/PASSAGEM_2026-12-09_TARDE.md:14`;
  `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:223`; × `pesquisa/resultados_d38/NAO_INFERIORIDADE.md:17,21,83,84`.
- **Evidência:** AUDITORIA:28 (11/12 03h17): "B1 reavaliado: U2 2015–2023 |viés| 0,070 → 0,058 m³/m³ (−0,012), executar
  onde não há veto (veto Norte e muito úmido, r); U1 2026 0,063 → 0,054 (−0,008), com aviso." Esses números são das
  linhas 17 (`HIST_quadro.csv`, U2) e 21 (`LOCAL_quadro.csv`, U1) do NAO_INFERIORIDADE. As linhas do quadro novo
  (`U_quadro.csv`, correção de 10/12) dizem outra coisa: linha 83, U2 2015–2023 "**executar com aviso onde não há veto**"
  (0,058 → 0,052; p Holm 0,140) e a lista de vetos muda com a sensibilidade; linha 84, U1 2026 "**executar onde não há
  veto**" (0,057 → 0,049; p 0,016). O próprio B1 (`SAB_V2_DECISOES.md:166`) manda "REAVALIAR NO `d38_quadro_final` COM O
  `U_quadro.csv` NOVO" e lista 6 vetos para o U2 (Norte r e r das anomalias, subúmido úmido |viés|, úmido r, muito úmido
  r e r das anomalias), não 2.
- **Por que é furo:** quem decide o B1 pela AUDITORIA ou pelo CONTINUAR lê "melhora, 2 vetos, U1 com aviso", quando o
  quadro que vale dá "neutro/não inferior, 6 vetos no U2, U1 sem aviso". Decisão provável errada sobre onde a umidade do
  solo muda no SAB_V2.
- **Correção:** emendar AUDITORIA:28 e CONTINUAR:91 (riscar o "B1 reavaliado" e apontar NAO_INFERIORIDADE:83–85);
  atualizar o B1 com o resultado do `d38_quadro_final`; tirar U1/U2 antigos do D38 (já pedido na REVISAO).
- **Situação:** JÁ CONHECIDO em parte (REVISAO_CONFERENCIAS ponto 1 e seção d: "U1, U2 antigos … ainda entram no D38 e
  no RESUMO"). **NOVO**: o registro (AUDITORIA, CONTINUAR, VERSOES:223) trata os números antigos como o B1 reavaliado.

#### E-A2. Teste de bandas confere 248 bandas; a forma registrada da imagem mensal tem até 496
- **Onde:** `registro/PADRAO_NOMES_SAB_V2.md:100,109–110`; `pesquisa/sab_v2/d39_teste_bandas.py:9,12,181`;
  `registro/SAB_V2_DECISOES.md:174` (B9); `encadeamento.json` (motivo "248 = 8 variáveis x 31 dias").
- **Evidência:** PADRAO:109–110 "Uma imagem por mês, `SAB_V2_AAAA_MM`; cada banda `<nome curto>_AAAAMMDD` (16 bandas
  guardadas × até 31 dias = até 496 bandas por imagem)", "decidido em 11/12/2026, ~19h30" (linha 100). O teste:
  d39_teste_bandas.py:9 "Monta UMA imagem com 248 bandas (8 x 31)"; :181 "CABE: 248 bandas gravadas e lidas de volta".
- **Por que é furo:** o teste autorizado (11/12 20h22) não cobre a forma registrada. Um "CABE" com 248 pode ser lido como
  prova de que a imagem de 496 bandas cabe (limite de bandas e tamanho por imagem), e o plano B (uma imagem por dia) não
  seria acionado a tempo.
- **Correção:** antes de ler o resultado, registrar que o teste vale só para 8 × 31; rodar (com "pode") um teste com 16 ×
  31 = 496 ou declarar a forma mensal "não testada" no B9/PADRAO.
- **Situação:** NOVO.

#### E-A3. M7reg na grade muda na direção oposta à do teste local e o relatório não faz a conferência que promete
- **Onde:** `pesquisa/resultados_sab_v2/M7REG_SIM.md:7–11`; `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md:15,34–36`;
  `pesquisa/sab_v2/m7reg_sim.py:25–26,633–662`; `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:198`; `SAB_V2_DECISOES.md:202`.
- **Evidência:** COMPARATIVO:34–36 "M7reg na metade de conferência (mm/mês, mediana do pixel-mês): Norte +2,0 (21% dos
  pixels recuados, 1,4% do volume cortado); Centro-Oeste +0,8 …; Sudeste +1,3 …; Sul +4,3 … Bacias de 2026 na mesma
  direção". Na grade (M7REG_SIM:7–11, 10/12 23:47): Norte 78,2 → 78,1 (−0,2%, **26%** pixels-mês recuados), CO 25,4 →
  25,3 (−0,3%), **SE 27,1 → 25,8 (−4,8%)**, **Sul 87,6 → 84,5 (−3,6%)**. O cabeçalho do script (m7reg_sim.py:25–26) diz
  que o relatório "confere com a tabela da emenda 7 (mesma direção da mudança por região)", mas `parte_relatorio()`
  (linhas 633–662) só escreve médias; não há comparação de direção (grep de "direç" no arquivo só acha a linha 26).
  O registro C (linha 202) diz que o relatório decide se o M7reg entra; nenhuma leitura ou decisão foi registrada.
  VERSOES:198 segue com "cortado ≤ 3,0%".
- **Por que é furo:** o M7reg está em A2 como "decidido" (SAB_V2_DECISOES:85). Na grade ele **reduz** o escoamento em
  todas as regiões tratadas, quando o teste local e as bacias diziam aumento (viés M2 − M0 Sul +9,3). Pode ser diferença
  de média × mediana ou de período, mas ninguém leu; o critério prometido no código não existe.
- **Correção:** registrar a leitura do M7REG_SIM com a comparação de direção feita à mão (ou com código novo, com
  "pode"); explicar o sinal ou tirar o M7reg do A2 até o teste contra vazão (REVISAO ponto 7).
- **Situação:** JÁ CONHECIDO em parte (REVISAO ponto 7: "M7reg sem teste contra vazão", "grade × a própria tabela local,
  só a direção"). **NOVO**: a direção está invertida no resultado e a conferência de direção nem roda.

#### E-A4. Radiação do Norte × 0,941 e ETo N × 0,928 / NE × 0,923 continuam como "decididos", mas a V1.8 gravada não tem o fator da radiação; há duas "V1.8"
- **Onde:** `registro/SAB_V2_DECISOES.md:79,81`; `CLAUDE.md:75`; `pesquisa/cascata/v19r.py:51`;
  `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md:603–604`; `pesquisa/resultados_cascata/DECISAO_V18.md` e `V18E_DECISAO.json`
  (rs λ = 0); `sab-motor` ramo `claude/tender-maxwell-6ka6dt` (`1d1e675`, 29/11, nunca juntado; PR #4 não juntado) ×
  `REGISTRO_GERAL.md:48`.
- **Evidência:** SAB_V2_DECISOES:79 "| radiação solar | Norte × 0,941 (D6) | … | 30/11 |"; :81 "refeita com as correções
  (N × 0,928, NE × 0,923)". CLAUDE.md:75 "D5/D6 (V1.8 revista: … radiação N × 0,941, vento NE × 0,825, ETo refeita)".
  v19r.py:51 `FATOR_V18 = {('rs', 'Norte'): S.FATOR_RS['Norte'], ('u2', 'Nordeste'): …}`. D35:603–604 "onde a V1.8 já tem
  fator (radiação no Norte × 0,941 …)". Já DECISAO_V18/V18E_DECISAO dão rs λ = 0 em todas as regiões ("A não
  cumprido"), e a nota de 11/12 09h45 em SAB_VERSOES diz que a V1.8 gravada não tem o × 0,941. No motor, a "V1.8
  revista" com × 0,941 existe só no ramo não juntado; REGISTRO_GERAL:48 chama de aprovada ("Junte e aprove o V1.8").
- **Por que é furo:** a V1.9 (v19r.py) e a emenda 12 partem de uma V1.8 com fator de radiação que a V1.8 gravada não tem;
  se o FATOR_V18 for usado para "desfazer" ou "encolher" o fator, a radiação/ETo do Norte da V19R fica errada. A tabela A2
  manda levar ao SAB_V2 fatores de radiação e ETo que não estão em nenhum dado gravado. Duas definições de "V1.8"
  (motor × cascata) levam a decisão errada sobre o que o SAB_V2 herda.
- **Correção:** confirmar no código da V19R o que `FATOR_V18` faz com rs Norte; corrigir A2:79/81, CLAUDE.md:75 e
  D35:603–604 (nota de emenda, não reescrita); registrar no REGISTRO_GERAL que a V1.8 do motor (PR #4) não foi a gravada.
- **Situação:** JÁ CONHECIDO em parte (nota de 11/12 09h45 em SAB_VERSOES lista os mesmos lugares e diz "não
  corrigido"). **NOVO**: as duas definições de V1.8 (ramo do motor não juntado × V18S gravada) e a ETo N/NE da A2.

### MÉDIO

#### E-M1. "DECISÃO EM VIGOR: esperar tudo e decidir de uma vez" continua no registro, mas várias decisões foram tomadas uma a uma antes do fim do D37
- **Onde:** `SAB_V2_DECISOES.md:123–130` × linhas 97 (P1, 08/12 ~14h), 111 (V1.9 última do SAB_V1, 08/12 ~14h15),
  3 (V1.9 Sul, 11/12 20h05), entrada de 11/12 17h44 (SAB_V1 sai do EE), PADRAO:100 (forma da imagem "decidido" 11/12 19h30).
- **Evidência:** l.125–126 "Nenhuma decisão do B e nenhuma fase 2 do D38 antes do fim do D37. Nada é programado nem
  gravado enquanto isso". O D37 terminou em 10/12 23:47 (`m7reg_relatorio` ok no fila_estado); P1 e V1.9 foram
  decididos em 08/12; o B1 "nada a decidir" (commit `ff786a8d`, 09/12) foi revertido depois. B9 diz que o formato se
  decide na rodada única; PADRAO diz que a forma mensal está "decidida".
- **Por que é furo:** o responsável pode mudar de ideia, mas a seção não diz que foi superada nem quais decisões saíram
  antes; "nada é gravado" contradiz SAB_SIM gravado (V19R, M7reg, teste de bandas).
- **Correção:** marcar a seção como encerrada em 10/12 23:47 e listar as decisões tomadas fora da rodada única.
- **Situação:** NOVO.

#### E-M2. AUDITORIA_PROJETO sem nenhuma linha entre 07/12 ~21h15 e 09/12 ~18h58; PRs #37–#43 fora do registro
- **Onde:** `registro/AUDITORIA_PROJETO.md:39–40`; RETOMADA_POS_E5 item 11 (toda mudança tem linha na AUDITORIA).
- **Evidência:** nesse intervalo houve, por commit: P1 decidido (`ac65ded2`), emendas 9–11a do D35 (`9faed766`,
  `a5e5d942`, `3d60a18d`, `a70d61d1`), código V1.9 e `a8bf8fd2` (v19r), B1 "nada a decidir" (`ff786a8d`), emendas 1–3
  do D38 (`684648af`, `b4ec7620`, `fe471819`), margem 0,005 (`a7d9fa73`), código do D38 (`c57edd8a`, `c0d31c2d`),
  regras do CLAUDE.md (`8f4e8f60`, `f709c8cb`, `6d25a483`, `751ebbf9`, `45f4b418`, `771b5b6b`), PRs #35–#43 do
  sab-pedidos e PR #6 do sab-motor (V1.7c). Só PASSAGEM_2026-12-09_MANHA cita #35 e #36; #37–#43 não aparecem no
  registro; #40 e #41 não aparecem em lugar nenhum.
- **Por que é furo:** a trilha de "quem mudou o quê, com que 'pode'" some justamente no dia das regras novas.
- **Correção:** completar a AUDITORIA com uma linha por commit acima (hash, autorização, palavras).
- **Situação:** NOVO.

#### E-M3. PR #40 aberto a partir do `validacoes-2` (regra 2 violada pelo próprio commit que a criou); #40 e #41 fechados sem registro
- **Onde:** `refs/pull/40/head` = `6d25a483` ("CLAUDE.md: regras 2 (PR de ramo novo), 10 e 11"), contido em
  `origin/validacoes-2`; `refs/pull/41/head` = `f709c8cb` (ramo `claude/regra9-decisor`).
- **Evidência:** `git rev-list --count main..6d25a483` = 1.697 commits; `git diff --stat` = 6.443 arquivos. Os PRs
  juntados #35, #36, #37, #38, #42, #43 têm 1 commit cada e base = main anterior (ok); #39 tem 2 commits, um deles
  `a282525d` "Atualiza do main (PR #38)" (antes da regra). #44 (`4d2c2fdf`, ramo novo do main `51a466ff`, só
  `.claude/hooks/estado_sab.py`) está pendente (estado não confirmado; API recusada).
- **Por que é furo:** a regra 2 nasceu num PR que a fere; nenhum registro diz por que #40/#41 não foram juntados nem se o
  conteúdo de #41 (regra 9 decisor) entrou por outro PR.
- **Correção:** linha na AUDITORIA para #40 (fechado: aberto do ramo errado) e #41; conferir se o texto de `f709c8cb`
  está no main (o diff main × validacoes-2 em `.claude/` só mostra `estado_sab.py`, então parece que sim, via #42/#43).
- **Situação:** NOVO.

#### E-M4. Emenda 4 do D37 vale para partes já rodadas (B, T, U, O) sem ser declarada desvio da regra 5
- **Onde:** `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:193`; commit `c40e0408` (06/12 17:54) × `9082ff8a` (LOCAL.md e
  LOCAL_quadro, 16:31) e `3b97e5e6` (HIST.md, 16:43).
- **Evidência:** l.193 "partes do D37, inclusive as já rodadas (B, T, U, O são refeitas com estas regras)". A emenda saiu
  71 e 83 min depois dos resultados que ela refaz, sem a frase de desvio que as emendas 11 do D37 e 4/5 do D35 usam.
- **Por que é furo:** regra 5 (regra fixada antes do dado). Mesmo que refazer seja mais rigoroso, o texto precisa dizer
  que foi escrita depois.
- **Correção:** nota de emenda declarando a ordem.
- **Situação:** NOVO.

#### E-M5. Emenda 12 do D37 diz "fixada antes dos resultados que ela afeta", mas o U já tinha saído
- **Onde:** `PROTOCOLO_D37_APROVACAO_SAB_V2.md:429`; commit `2ba9582f` (07/12 18:06) × `e55a75e7` (U.md/U_quadro, 07/12
  17:38).
- **Evidência:** l.429 "Fixada antes dos resultados que ela afeta (M1 ainda não rodou; U histórico 2026 e S 2026 refeitos
  depois desta emenda)". O U foi refeito em 09/12 09:32 (`2dddabf4`), mas o U de 17:38 já estava no repositório 28 min antes.
- **Por que é furo:** a afirmação só é verdadeira se o U de 17:38 for descartado por inteiro; o texto não diz isso.
- **Correção:** nota dizendo que o U de 07/12 17:38 foi visto e que vale só o de 09/12.
- **Situação:** NOVO.

#### E-M6. Margem 0,005 do D38 registrada "sem ver número por estrato" 20 min depois do `U_quadro` por estrato
- **Onde:** `PROTOCOLO_D38_TRATAMENTOS.md:180`; `SAB_V2_DECISOES.md:29`; commit `a7d9fa73` (09/12 09:52) × `2dddabf4`
  (U_quadro.csv com estratos, 09:32; e já em `e55a75e7`, 07/12 17:38).
- **Evidência:** D38:180 "antes do `d38_quadro_final` e sem ver número por estrato". Conferi: o único estrato perto da
  margem (subúmido úmido, |viés| U2 +0,0101) é veto com 0,005 e com 0,01; a troca não muda nenhum veto.
- **Por que é furo:** a frase é falsa quanto ao arquivo existir; sem efeito no resultado.
- **Correção:** nota: "o U_quadro por estrato já estava no repositório; a troca não muda veto (conferido)".
- **Situação:** NOVO.

#### E-M7. DECISAO_V18 não declara que E1/E2 foram decididos com regra escrita depois (exigência da emenda 1 do D35)
- **Onde:** `pesquisa/resultados_cascata/DECISAO_V18.md` (commit `5dcdf4b4`, 03/12 05:36); D35 emenda 1 (`f02dbbf1`,
  02/12 21:05) × E1.md (`f7317f16`, 17:58) e E2.md (`6cf2c8b5`, 20:50).
- **Evidência:** a emenda 1 do D35 reconhece que E0/E1/E2 vieram antes e pede a declaração; o cabeçalho do DECISAO_V18 só
  diz que a regra foi escrita antes de E3–E5.
- **Correção:** nota no DECISAO_V18.
- **Situação:** NOVO.

#### E-M8. Emendas 6, 7 e 8 do D35 gravadas 2 a 5 minutos antes dos resultados que decidem (rodados no local)
- **Onde:** D35 emenda 6 `ee82b983` (04/12 07:15) → E6 `054215f6` (07:18); emenda 7 `67fec455` (10:32) → E7_LOCAL
  `07a69231` (10:37), COMPARATIVO `3855cbe8` (10:39), decisão Sul λ = 0 (10:42); emenda 8 `b76a7838` (10:44) → E8_LOCAL
  `063b8796` (10:46). Emenda 6 depois de `f9f64b11` (M2_PIXELS, 06:41); emenda 8 diz "varredura feita antes".
- **Por que é furo:** com conta local de minutos, a ordem de commit não prova que o resultado não foi visto antes; a
  emenda 8 admite varredura anterior. Cabeçalhos com hora posterior ao commit (emenda 7 "10h45" × commit 10:32).
- **Correção:** declarar, em cada uma, o que já tinha sido visto (como a emenda 5 faz).
- **Situação:** NOVO (a emenda 8 declara a varredura; as 6 e 7 não).

#### E-M9. V1.9 Sul: "desvio da regra 5" apoiado em palavras ambíguas; o veto do D37 no Sul já justificaria a volta
- **Onde:** `SAB_V2_DECISOES.md:3`; D35:633 (desvio declarado, commit `92d4c23`, 11/12 20:03) × `V19R_DECISAO.md`
  (`9f18d3db`, 18:30); PASSAGEM_2026-12-09_NOITE (adendo: veto D37 no Sul, r das anomalias, U1).
- **Evidência:** l.3 "'Pode corrigir os dois' (11/12 19h50), em resposta à auditoria do pacote de encerramento". A
  pergunta tratava de "volta à V1.8 × fica com aviso"; "os dois" se refere aos dois pontos (Sul e rotina diária), não
  escolhe explicitamente a volta. V19R_DECISAO: Sul sem veto, 1 de 8 métricas melhora (MAE 0,0810 → 0,0781, Holm 0,036).
  O V19R_conferir não testa o r das anomalias, onde o D37 tinha veto no Sul.
- **Correção:** registrar a pergunta exata e a resposta; dizer se a volta se apoia no veto do D37 (regra já fixada) ou é
  escolha nova (desvio).
- **Situação:** NOVO (REVISAO ponto 4 cobre a parte diária).

#### E-M10. Seções B e C (e "Estado em 10/12") desatualizadas: tudo que C espera já rodou
- **Onde:** `SAB_V2_DECISOES.md:117–121, 169, 173, 176, 187–208, 220`.
- **Evidência:** C: "Situação às 02h50 de 07/12" (l.188); l.202 "refeito em 5 pedaços por mês". fila_estado: `d37_a0` ok
  07/12 18:12, `p1` 07:59, `p2` 09:03, `u_analise` 09/12 09:32, `t5` 07/12 06:07, `s` 09/12 04:40, `b5` 07/12 13:37,
  `t4` 08/12 15:12, `e13` 08/12 13:32, `m1_analise` 08/12 09:41, `u_pm` 09/12 15:28, `m7reg_relatorio` 10/12 23:47,
  `d38_quadro_final` 11/12 03:16. B4 (P2 saiu), B8 ("quando o B5 sair": saiu 07/12 13:37), B11 (superado pela emenda 9 /
  V1.9 diária) sem atualização. l.119–120 ainda dão `m7reg_asset` e `d38_quadro_final` como pendentes. CONTINUAR (10/12
  14h) já anotou "linha ~183 ainda fala em '5 pedaços por mês'".
- **Correção:** fechar C, atualizar B4/B8/B11 e substituir o "Estado em 10/12".
- **Situação:** NOVO (só o "5 pedaços" já tinha sido notado).

#### E-M11. Seção A promete "a data e as palavras do responsável", mas a maioria das linhas não tem as palavras
- **Onde:** `SAB_V2_DECISOES.md:48–95`.
- **Evidência:** cabeçalho l.48 "Decisões já tomadas (com a data e as palavras do responsável)". Das ~28 linhas de A1/A2,
  só ~8 têm citação; em A2 só a do M7reg ("pode usar o escoamento por regiao", 04/12 21h26). V1.0–V1.7 também não têm
  palavras no REGISTRO_GERAL.
- **Correção:** acrescentar coluna "palavras/fonte" ou marcar "palavras não registradas".
- **Situação:** NOVO.

#### E-M12. CLAUDE.md (validacoes-2) "Decididos" contradiz a A2: "fica o M0", "fica o T0", "fica o F0", "X1"
- **Onde:** `CLAUDE.md:74–89` × `SAB_V2_DECISOES.md:72–87`.
- **Evidência:** CLAUDE.md:78 "D12 (…): **fica o M0**"; :82 "D14 (…): **fica o T0**"; :86 "D17 (extremos: fica o X1 com
  aviso)"; :89 "D21 (…): fica o F0, sem fusão". A A2 leva M2r/M7reg, T2, F2w e X7reg ao SAB_V2.
- **Por que é furo:** CLAUDE.md é lido primeiro por toda conversa; "situação 30/11" não diz que vale só para o SAB_V1.
- **Correção:** acrescentar "(SAB_V1; no SAB_V2 vale a A2)" em cada item. A G (l.258+) também diz que o CLAUDE.md do main é
  de 06/12 18h29; desde o PR #42 o main tem só um apontador.
- **Situação:** NOVO.

### BAIXO

- **E-B1.** Hora do cabeçalho de emendas posterior à do commit: D35 emendas 4 (06h15 × 06:08), 5 (01h45 × 01:33), 6
  (07h40 × 07:15), 7 (10h45 × 10:32), 10 (14h05 × 14:01); D37 E2 (17h05 × 17:39, anterior), E3–E5 (18h00 × 17:54), E6
  (19h00 × 18:18), E11 (10h40 × 11:59); D38 emenda 4 (10h35 × 10:25). NOVO.
- **E-B2.** Cabeçalho do D38 "Fixado em 07/12/2026, ~03h40 … antes de rodar qualquer parte com dados reais" (l.3), mas
  commit `ce77f8c0` 03:24 e `d38_quadro` `54374169` 03:25; o ensaio com dados reais no contêiner foi declarado depois na
  emenda 1 item 7. JÁ declarado.
- **E-B3.** `SAB_V2_DECISOES.md:29` liga "PR #36 juntado" à margem 0,005; o PR #36 (`565ee388`) é um ajuste de
  configuração em `.claude/`, sem relação. NOVO.
- **E-B4.** l.27 (09/12 11h04) "código ainda não a segue" — já corrigido por `c0d31c2d`; falta nota. NOVO.
- **E-B5.** SAB_VERSOES: linha da V1.9 ainda "testada 04/12"; a V1.9 foi decidida em 08/12 e refeita em 11/12 (V19R). NOVO.
- **E-B6.** D35 L2 = "janela comum janeiro a junho de 2026" (l.584–586) e a V19R_DECISAO usa o mesmo período: ok, mas
  os textos da V1.9 dizem "de janeiro a junho" sem indicar que é a L2 da emenda 12. Só clareza. NOVO.
- **E-B7.** Janela da precipitação do BR-DWGD: `entrega/JANELA_DA_PRECIPITACAO.md:8` (12–12 UTC) ×
  `BRDWGD_COMO_FOI_FEITO_2026-12-07.md` (automáticas 10–10 UTC) × `SAB_x_XAVIER_METODOS:31`. JÁ CONHECIDO
  (PADRAO_NOMES:88; RASCUNHO_EMENDA3_D39:72–73), ainda aberto.
- **E-B8.** U0b 2026 "−13%" em B1/PASSAGEM × −14% pela conta de 0,063 → 0,054 com mais casas (0,0567 → 0,0487 no quadro
  novo); arredondamento. NOVO.

---

## 1A. Linha do tempo V1.0 → SAB_V2 (tarefa 1)

| Versão | O que foi decidido | Quem / palavras / data | Commit | Código e asset batem? |
|---|---|---|---|---|
| V1.0 | base (BR-DWGD + ERA5) | sem palavras registradas | anterior ao histórico do motor | não conferido |
| V1.5 | pacote v4 (20/10) | REGISTRO_GERAL; sem palavras | não conferido | não conferido |
| V1.6 | K21 (08–09/11) | REGISTRO_GERAL; sem palavras | não conferido | não conferido |
| V1.7 | motor PRs #1–#3 (24/11 21:11) | REGISTRO_GERAL; sem palavras | sab-motor `main` | sim (main tem #1–#3, #5 V1.7b 04/12, #6 V1.7c 08/12, #7 01h Apps Script 11/12) |
| V1.8 (motor) | etapa B + "revista" (rs N × 0,941, u2 NE × 0,825, ETo) | "Junte e aprove o V1.8" (REGISTRO_GERAL:48) | `0b13fda` 25/11, `1d1e675` 29/11, ramo `claude/tender-maxwell-6ka6dt`, PR #4 **não juntado** | **não**: nunca entrou no main (E-A4) |
| V1.8 (gravada) | cascata V18S (rs λ = 0, pr/u2/esc λ = 1, solo λ = 0) | "pode gravar" 04/12 13h56 (`AUTORIZACAO_GRAVAR_V18.txt`) | `5dcdf4b4` DECISAO_V18 03/12; gravada 04/12 16h40 | sim com V18E_DECISAO; não com A2:79/81 (E-A4) |
| V1.8 diária (B11) | prova V18D | prova 07/12 01:31 "OK (maior diferença 0.00e+00)" | — | autocomparação (JÁ CONHECIDO, REVISAO 4) |
| V1.9 | última do SAB_V1 (08/12 ~14h15); emenda 12 D35; V19R; Sul volta à V1.8 (11/12) | "Pode corrigir os dois" 11/12 19h50 | `6d03d777`, `7c364fa5`, `9f18d3db`, `92d4c23` | código: `gravar_v18.py:30–40` exige `AUTORIZACAO_GRAVAR_V19.txt` (ausente ✅); `GRAVAR_SIM=V19R` em `fila.py` ✅; `v19r_asset` rodando desde 11/12 20:04 |
| SAB_V2 | A2 (M2r/M7reg, T2, F2w, X7reg, U0b…), D37/D38/D39/D40, nomes e forma 11/12 | 07/12 03h30 "esperar tudo"; nomes "Pode registrar" 11/12 19h26 | ver E-M1 | nada gravado no SAB_V2 ✅; M7reg e bandas só no SAB_SIM; E-A2, E-A3 |

Decisões no código e não no registro: `FATOR_V18` com rs Norte (E-A4). Decisões registradas que o código não cumpre:
conferência de direção do M7reg (E-A3); forma de 496 bandas (E-A2).

## 1B. Regra 5: emendas × resultados (tarefa 2)

| Emenda | Commit da emenda | Resultado afetado (commit) | Ordem | Declarada? |
|---|---|---|---|---|
| D35 e1 | `f02dbbf1` 02/12 21:05 | E1 `f7317f16` 17:58; E2 `6cf2c8b5` 20:50 | depois de E1/E2, antes de E3–E5 | sim no D35; não no DECISAO_V18 (E-M7) |
| D35 e2 | `d212a50b` 21:10 | E3 `9c3e8790` 23:39 | antes | — |
| D35 e3 | `2b785bb8` 23:06 | E3 23:39 | antes | — |
| D35 e4 | `656377be` 03/12 06:08 | E4 `93e4df5b` 02:28, E5 `3ba88cc1` 04:58 | depois | sim ("depois de ver") |
| D35 e5 | `475a1c34` 04/12 01:33 | D35_SAB_V2 `7d52da97` 01:00 / `a2287839` 01:17 | depois | sim (M2/F2 após resultado) |
| D35 e6 | `ee82b983` 07:15 | M2_PIXELS `f9f64b11` 06:41; E6 `054215f6` 07:18 | depois de M2_PIXELS; 3 min antes do E6 | não (E-M8) |
| D35 e7 | `67fec455` 10:32 | E7_LOCAL `07a69231` 10:37 | 5 min antes | não (E-M8) |
| D35 e8 | `b76a7838` 10:44 | E8_LOCAL `063b8796` 10:46 | 2 min antes; varredura anterior | em parte |
| D35 e9–11a | `9faed766` 08/12 13:49; `a5e5d942` 14:01; `3d60a18d` 14:10; `a70d61d1` 14:14 | P1 decidido `ac65ded2` 08/12 | não conferido em detalhe | — |
| D35 e12 | `6d03d777` 09/12 06:19 | V19_DECISAO `7c364fa5` 05:18 | depois (declarado ponto de partida) | sim |
| D35 desvio Sul | `92d4c23` 11/12 20:03 | V19R_DECISAO `9f18d3db` 18:30 | depois | sim (E-M9) |
| D37 e1 | `8a30339e` 06/12 16:37 | LOCAL `9082ff8a` 16:31 | depois | sim ("não muda") |
| D37 e2 | `ab9e2a36` 17:39 | HIST `3b97e5e6` 16:43 | depois | não conferido |
| D37 e3–e5 | `c40e0408` 17:54 | LOCAL 16:31, HIST 16:43 | depois | **não** (E-M4) |
| D37 e6–e10 | `5300fb3a` 18:18; `60675bac` 20:53; `3884d61e` 21:23; `32ff1a3d` 21:36; `5dca30fc` 07/12 10:04 | — | não conferido por item | — |
| D37 e11 | `bacbf910` 07/12 11:59 | P1 `7d4fea31` 07:59; P2 `de0c5eec` 09:03 | depois | sim ("depois do resultado") |
| D37 e12 | `2ba9582f` 18:06 | U `e55a75e7` 17:38 | depois | **diz o contrário** (E-M5) |
| D37 e13 | `6cf0fb5a` 18:26 | — | não conferido | — |
| D38 cabeçalho | `ce77f8c0` 07/12 03:24 | d38_quadro `54374169` 03:25; ensaio no contêiner | ensaio antes | sim, na e1 item 7 (E-B2) |
| D38 e1 | `684648af` 09/12 09:31 | U_quadro `2dddabf4` 09:32 | 1 min antes | — |
| D38 margem 0,005 | `a7d9fa73` 09:52 | U_quadro 09:32 | depois | diz "sem ver" (E-M6) |
| D38 e2 | `b4ec7620` 11:04 | veto T4 (t4 08/12 15:12) | depois | sim |
| D38 e3 | `fe471819` 11:05 | — | não conferido | — |
| D38 e4 | `cc3f86c6` 11/12 10:25 | quadro final `26cac4a0` 03:16 | depois | sim (item 13) |
| D39 e1–e2 | 11/12 ~11h46 (registro) | — | não conferido por commit | AUDITORIA_E3_D39 (JÁ CONHECIDO) |
| D39 rascunho e3 | não juntado | — | rascunho | JÁ CONHECIDO (item 2: 0,10 fere regra 5) |

## 1C. Números conferidos na fonte (tarefa 3) — 38 números

Todos ✅ salvo indicação: P1 (P1_quadro.csv e P1.md:15,17,1143,1145, 6 números); B1 novo (U_quadro: 0,0582 → 0,0524,
−0,0058, IC −0,0107 a −0,0009, Holm 0,140; U1 0,0567, lista de 6 vetos); D38 (77 testes; 14, 5, 16, 4, 38; P2 21, P2A 9,
T4 3, T5a 2, T5b 2, P1 2026 SON 1); COTA_EE (28.114 / 50.000; 114,99 / 268,44 GB; 24.101; 96,20); 21.886; 24.106 dias;
2.220; 792; 40,2% / 45,7% (ESCALA_INTEIRO:246, 395–396); ~240 GB (conta: 239,5); 120 / 479 GB (ESCALA:221–222);
EVAonline (EVAONLINE.md:15–21: 14 cidades, 53.064 dias, MAE 0,37 × 0,91, PBIAS +0,4% × +15,8%, KGE 0,897 × 0,663);
V19R Sul (0,0810 → 0,0781; −0,0105; IC −0,0118 a −0,0051; Holm 0,036); B3 (D10 ETAPA2:153–157); T4 (T4.md:11–12, 38–39;
KGE 0,451 → −0,549); B2 0,0043; QC 22 e 6 (QC_ESTACOES:5, 32); M7REG_SIM (5 regiões). ❌ só os usos: B1 antigo como novo
(E-A1) e "≤ 3,0%" × 26% recuados (E-A3). Arredondamento −13%/−14% (E-B8).

## 1D. "conferido / ok / feito" × LOG e fila_estado (tarefa 5)

- "B1 reavaliado" (AUDITORIA:28): ❌ (E-A1).
- B11 "prova ok … diferença 0,00": verdadeiro no LOG, mas é autocomparação (JÁ CONHECIDO, REVISAO 4).
- "M7reg passa … cortado ≤ 3,0%" (VERSOES:198): ❌ na grade (26% recuados no Norte; E-A3).
- `m7reg_relatorio` "confere com a tabela da emenda 7": ❌, não confere (E-A3).
- "Nada gravado no SAB_V1 pela V1.9": ✅ (`AUTORIZACAO_GRAVAR_V19.txt` ausente; `GRAVAR_SIM=V19R`).
- `d38_quadro_final` ok 11/12 03:16 (0 min, só leitura) ✅; `d39_evaonline` ok 03:16 ✅; `v19r_asset` rodando desde
  20:04, `v19r_conferir`/`tecnica`/`v19d_prova` pendentes ✅ como dito no CONTINUAR; `d39_teste_bandas` encadeado
  (autorizado 20h22), ainda sem estado ✅.
- "Estado em 10/12": `m7reg_asset` e `d38_quadro_final` pendentes ❌ (já rodaram; E-M10).

---

## 2. Itens já conhecidos desta frente: situação em 12/12

| Item conhecido | Fonte | Situação |
|---|---|---|
| D38 decide com quadros que não deviam (U1/U2 antigos, U2b) | REVISAO 1 e d | **aberto**; e o registro repete os antigos (E-A1) |
| RESUMO velho e incompleto | REVISAO 2 | aberto (não reconferido aqui) |
| P1 na metade da escolha | REVISAO 3 | aberto |
| V1.9 diária autocomparação | REVISAO 4 | corrigido em parte em `92d4c23`; conferência final contra recálculo ainda não feita |
| M7reg sem teste contra vazão | REVISAO 7 | aberto; agravado (direção invertida; E-A3) |
| Radiação N × 0,941 ainda citada | nota 11/12 09h45 (SAB_VERSOES) | **aberto** nos 4 lugares listados (E-A4) |
| D39 emenda 3: 0,10 fere regra 5; janela do dia | AUDITORIA_E3_D39 2; RASCUNHO_EMENDA3 | aberto (rascunho não juntado) |
| Janela BR-DWGD 12–12 × 10–10 UTC | PADRAO_NOMES:88 | aberto (E-B7) |
| "5 pedaços por mês" na C | CONTINUAR 10/12 14h | aberto (E-M10) |

## 3. O que não consegui abrir ou conferir

- Estado aberto/fechado/juntado dos PRs #40, #41, #44 (API `gh` recusada, 403); só os refs.
- Conversas de 11/12 com as palavras exatas da pergunta "volta × aviso" (não estão no repositório além do resumo da l.3).
- SAB_COMPLEMENTO_E_DECISOES, FALTA_SAB_V2, PERIODOS_FONTES e BRDWGD_COMO_FOI_FEITO lidos só por busca, não por inteiro.
- AUDITORIA_UNIDADES_SAB_V2 não lida em detalhe.
- Emendas 6–10 e 13 do D37 e 3 do D38: ordem por commit não cruzada com o resultado afetado.
- V1.0–V1.6: commits e assets não conferidos.
- O que `FATOR_V18` faz exatamente na conta da V19R (só a linha 51 foi lida).
- "17 marcam menos, 5 mais" (não localizado).

## 4. Conferência das fontes (aberto na hora)

| Citação | Arquivo:linha / commit | ✅/❌ |
|---|---|---|
| "B1 reavaliado: U2 … 0,070 → 0,058 …" | registro/AUDITORIA_PROJETO.md:28 | ✅ |
| U2 HIST 0,070 → 0,058 / U1 LOCAL 0,063 → 0,054 | NAO_INFERIORIDADE.md:17, 21 | ✅ |
| U_quadro U2/U1/U2b e vetos | NAO_INFERIORIDADE.md:83–85 | ✅ |
| B1 "REAVALIAR NO d38_quadro_final…" | SAB_V2_DECISOES.md:166 | ✅ |
| Old B1 em CONTINUAR / PASSAGEM TARDE / VERSOES | CONTINUAR_AQUI.md:91; PASSAGEM_2026-12-09_TARDE.md:14; SAB_VERSOES:223 | ✅ |
| "16 bandas … até 496" / "decidido 11/12 ~19h30" | PADRAO_NOMES_SAB_V2.md:109–110, 100 | ✅ |
| "248 bandas (8 x 31)" / "CABE: 248" | d39_teste_bandas.py:9, 12, 181 | ✅ |
| M7REG_SIM por região | M7REG_SIM.md:7–11 | ✅ |
| M7reg local +2,0 … +4,3; "mesma direção" | COMPARATIVO_TRATAMENTOS_2026-12-04.md:34–36 | ✅ |
| "cortado ≤ 3,0%" | COMPARATIVO:15; SAB_VERSOES:198 | ✅ |
| relatório "confere … mesma direção" sem código | m7reg_sim.py:25–26, 633–662 | ✅ |
| radiação N × 0,941 / ETo N × 0,928, NE × 0,923 | SAB_V2_DECISOES.md:79, 81 | ✅ |
| "D5/D6 … radiação N × 0,941" | CLAUDE.md:75 | ✅ |
| FATOR_V18 | pesquisa/cascata/v19r.py:51 | ✅ |
| fator na V1.8 (emenda 12) | PROTOCOLO_D35_EVIDENCIAS.md:603–604 | ✅ |
| "fica o M0/T0/X1/F0" | CLAUDE.md:78, 82, 86, 89 | ✅ |
| DECISÃO EM VIGOR | SAB_V2_DECISOES.md:123–126 | ✅ |
| "PR #36 juntado" | SAB_V2_DECISOES.md:29 | ✅ |
| "código ainda não a segue" | SAB_V2_DECISOES.md:27 | ✅ |
| V1.9 Sul, "Pode corrigir os dois" | SAB_V2_DECISOES.md:3 | ✅ |
| desvio declarado da emenda 12 | PROTOCOLO_D35_EVIDENCIAS.md:633 | ✅ |
| D38 "Fixado em 07/12 ~03h40" | PROTOCOLO_D38_TRATAMENTOS.md:3 | ✅ |
| "sem ver número por estrato" | PROTOCOLO_D38_TRATAMENTOS.md:180 | ✅ |
| D37 "Fixada antes dos resultados que ela afeta" | PROTOCOLO_D37_APROVACAO_SAB_V2.md:429 | ✅ |
| D37 "inclusive as já rodadas" | PROTOCOLO_D37_APROVACAO_SAB_V2.md:193 | ✅ |
| seções A/C e "Situação às 02h50" | SAB_V2_DECISOES.md:48, 188, 202 | ✅ |
| janela 12–12 × 10–10 | JANELA_DA_PRECIPITACAO.md:8; BRDWGD_COMO_FOI_FEITO (tabela); PADRAO_NOMES:88 | ✅ |
| REVISAO pontos 1, 4, 7 e seção d | REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md:45–52, 102, 107, 110 | ✅ |
| Commits e horários das emendas (tabela 1B) | `git log` no clone completo `/tmp/e_audit/sp` | ✅ (os marcados "não conferido" não) |
| PRs #35–#44 (heads, contagens) | `refs/pull/*/head`, `git rev-list`, `git diff --stat` | ✅ refs; ❌ estado pela API |
| REGISTRO_GERAL:48 "Junte e aprove o V1.8" | REGISTRO_GERAL.md:48 | ✅ (lido antes da compactação, não reaberto agora) |
| V18E_DECISAO rs λ = 0 | V18E_DECISAO.json; DECISAO_V18.md | ✅ (lido antes da compactação, não reaberto agora) |
