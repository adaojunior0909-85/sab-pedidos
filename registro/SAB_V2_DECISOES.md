# SAB_V2: o que já foi decidido, o que falta decidir e o que espera resultado (07/12/2026, ~02h50 Brasília)

**11/12/2026 ~21h35: D38, emenda 5 gravada (correções da revisão das conferências, fixadas antes da fase 2; só protocolo; nada roda; nada muda no SAB_V1 nem no motor).** "Pode registrar com (c)" (11/12 21h26), em resposta a "Recomendo registrar a emenda com a (c) e o Holm com p = 1, e depois tratar a calibração de 2026 numa emenda própria"; texto preparado com "Pode, as duas" (11/12 21h09). Muda: as 25 estações do ano viram aviso (cumpre o D37, emenda 4, item 5) e seguem 11 casos anuais; automáticas do INMET, postos do BR-DWGD e conferências já vistas deixam de contar como teste independente; no histórico, as variáveis do ar passam a ser decididas pela grade própria do D39 contra redes independentes do BR-DWGD (aeroportos, SONDA, LABREN, BSRN, estaduais fora do BR-DWGD), valendo só com o D39 aprovado na rodada única; M7reg contra vazão em todas as regiões; contagem do que sai; Holm da fase 2 com estrato sem dado em p = 1. Fica: margens, métrica principal e vetos do §1; balanço como métrica principal da evapotranspiração real; B5 decidindo. 10 desvios declarados. Fora: a calibração de 2026 contra o BR-DWGD (decisão à parte). Revisada pelo decisor-sab (2 rodadas; 5 erros corrigidos antes do commit). `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, emenda 5.


**11/12/2026 ~20h05: V1.9, o Sul volta à V1.8 na umidade do solo e a rotina diária ganha coleção própria (desvio declarado da emenda 12 do D35; só código e SAB_SIM; nada muda no SAB_V1 nem no motor; gravar espera "pode gravar").** "Pode corrigir os dois" (11/12 19h50), em resposta à auditoria do pacote de encerramento da V1.9 (11/12 19h44). (1) O tratamento da umidade do solo do Sul sai da V19R: na conferência (V19R_DECISAO.md, 11/12 18:30; SMAP L3, 124 pontos) só 1 de 8 métricas melhora (MAE de janeiro a junho 0,0810 → 0,0781 m³/m³, p 0,036), sem veto; a emenda 12 não pedia a volta, e a escolha foi feita depois de ver os resultados, por isso é desvio declarado (nota no fim da emenda 12 do PROTOCOLO_D35). (2) A rotina diária (`rotinas/gravacao/v18_diario.py`) passa a calcular cada dia na SAB_SIM/V19RD a partir de uma cópia do dia V1.7 ERA5 feita no mesmo dia (SAB_BACKUP_2026_V17D), em vez de reaproveitar os dias de 24/11 a 16/12 da V19R e do SAB_BACKUP_2026_V17, que vieram da previsão GFS; antes de trocar, confere que o dia do SAB_V1 ainda é igual à cópia. As 4 etapas v19r_asset, v19r_conferir, v19r_tecnica e v19d_prova são refeitas no SAB_SIM. Revisão do decisor-sab antes do commit: 3 ❌ apontados e corrigidos (funções em dobro no v18_diario.py, a `fonte` do motor que seria apagada, este registro).

**11/12/2026 ~20h30: nomes 18 a 20 conferidos, revisão das conferências registrada como pendência e teste de bandas encadeado (só texto e uma tarefa de teste; nenhuma regra, margem, classe, resultado ou código de conferência muda; nada no SAB_V1 nem no motor).** "Pode os três" (11/12 20h22), em resposta a: (1) "Posso registrar sm05 e sm100 como estão e trocar cwd por def?"; (2) "Posso registrar a lista das 11 conferências como pendência da rodada única do V2? É só texto, sem mexer em regra nem em resultado."; (3) "Posso rodar o teste de bandas quando a V1.9 terminar? Ele grava só uma imagem de teste no SAB_SIM e apaga no fim." Antes: "Pode começar 1, 2 e 3" (11/12 19h58). (1) **Nomes:** `sm05` e `sm100` ficam (o CMIP6 só tem `mrsos`/`mrsol` em massa, kg m⁻²; `sm` como no ESA CCI; `standard_name` CF `volume_fraction_of_condensed_water_in_soil` e a camada nos metadados); `cwd` passa a **`def`** (TerraClimate, ETo − ETr), porque no ETCCDI CWD é o número máximo de dias úmidos seguidos e o D37 usa o ETCCDI. Fontes em `registro/PADRAO_NOMES_SAB_V2.md` (fim). (2) **Revisão das conferências** (decisor-sab, só leitura, sobre 6aea905): 11 pontos a mudar, 5 graves: D38 lê quadros que não decidem (U2b, U1/U2 antigos, T5b, B5, estações do ano); RESUMO_SAB_V2 de 07/12 sem o veto do T4; P1 conferido na metade que ajudou a escolher F2w e X7reg; umidade do solo corrigida e conferida pelo mesmo SMAP L3; automáticas do INMET tratadas como independentes do BR-DWGD. Regra 5: nenhuma régua do D37/D38 muda (resultados já vistos); só ressalvas, contagens e testes novos com emenda antes; os itens 1, 7 e 8 esbarram em decisões em vigor. Pendência da rodada única: linha B18. Lista completa: `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md`. (3) **Teste de bandas:** tarefa `d39_teste_bandas` (`pesquisa/sab_v2/d39_teste_bandas.py`), disparada pelo `encadeamento.json` só depois das 4 etapas da V1.9 ok; grava só `SAB_SIM/TESTE_BANDAS_V2_2026_01` (248 bandas, 1° × 1°) e apaga no fim; resultado em `pesquisa/resultados_d39/TESTE_BANDAS.md`. Conta de assets: uma imagem por dia (24.106 de 1961 a 2026) não cabe nas 21.886 vagas enquanto a SAB_V1 existir (faltam 2.220); por mês são 792. Linha B9 atualizada.

**11/12/2026 ~19h30: nomes das bandas e unidades do SAB_V2 registrados (pendência 1 do PADRAO resolvida; só texto; nada muda no SAB_V1; nada roda nem grava).** "Pode registrar" (11/12 19h26), em resposta a "Posso registrar nas decisões do V2 os nomes e essas unidades?", depois de "Temos que usar nomes padrão de climatologia conforme a literatura" e do pedido de auditoria das unidades. (1) Forma: uma imagem por mês `SAB_V2_AAAA_MM`, banda `<nome curto>_AAAAMMDD`; plano B, se o limite de bandas não permitir, uma imagem por dia `SAB_V2_AAAA_MM_DD`. (2) 20 nomes curtos: 12 das tabelas oficiais do CMIP6 (pr, mrros, mrrob, mrro, tasmax, tasmin, tsl, ts, hurs, rsds, evspsbl, tran) e 8 propostos (pmqs, dtr, u2, vpd, eto, cwd, sm05, sm100; sm05, sm100 e cwd a conferir na literatura); 4 só na exportação (pmqs, mrro, dtr, cwd), 16 guardados. (3) Unidades: as do PADRAO (FAO-56: mm d⁻¹, °C, %, m s⁻¹ a 2 m, MJ m⁻² d⁻¹, kPa, m³ m⁻³); em cada banda, `units`, `standard_name` CF quando existir, unidade CF/CMIP6 e fator. O formato numérico (B9, inteiro com escala) continua para a rodada única. Tabela em `registro/PADRAO_NOMES_SAB_V2.md` (seção "Nomes das bandas do ativo"); auditoria das unidades em `registro/AUDITORIA_UNIDADES_SAB_V2.md`.

**11/12/2026 ~17h44: SAB_V1 sai do Earth Engine depois do SAB_V2 (decisão do responsável; nada é excluído nem exportado agora).** Palavras dele (11/12 17h41–17h43): "Depois que montarmos o v2 vamos excluir o v1?"; "Mas se o v2 será criada do zero e as outras bases servirão de referência, não tem o porque o v1 ficar ocupando cotas certo?"; e, sobre as duas condições propostas na conversa, "Deixe tudo isso registrado então blz". Condições: (1) **momento**: a coleção `SAB_V1` só é excluída quando o SAB_V2 estiver no ar e o motor diário rodando nele; até lá, a V1 é a base em uso; (2) **cópia**: antes de excluir, a V1 é exportada para fora do Earth Engine (Drive ou Cloud Storage), porque a exclusão não tem volta. Motivo: libera a cota do `clima-492922` (a SAB_V1 ocupa 24.101 de 28.114 assets e 96,20 de 114,99 GB, `pesquisa/resultados_d39/COTA_EE.md`). A exportação e a exclusão pedem, cada uma, o "pode" dele na hora (regras 0 e 3). Ligado ao B9.

**11/12/2026 ~16h17: B9, proposta de formato registrada para a rodada única (NÃO é decisão; nada roda nem grava).** Item 10 do "Pode tudo, se pedir cadastro não pare…" (11/12 16h00), depois da leitura da cota (`d39_cota_ee`, 16h11): o `clima-492922` usa 28.114 de 50.000 assets e 114,99 de 268,44 GB; as imagens contam como assets, a cota conta o `sizeBytes`, e a SAB_V1 a 40,2% do cru indica compressão. Proposta: inteiro de 16 bits com escala por banda (estudo em `pesquisa/resultados_d39/ESCALA_INTEIRO.md`), vários dias por imagem e um teste de gravação de 1 a 3 dias no `SAB_SIM` (pede "pode gravar") antes de escolher 0,05°. Quem decide é o responsável, na rodada única. Linha B9 da tabela B atualizada.

**11/12/2026 ~12h38: D40 registrado como RASCUNHO (fase 2 do SAB_V2 base própria: modelo próprio de água e energia para as 11 variáveis de solo, água e superfície; só protocolo; nada roda).** "Pode pedir o rascunho" (11/12 11h49) e "Pode registrar o d40" (11/12 12h29). Modelo principal: Noah-MP v5; reserva técnica: VIC 5; reserva por pixel: o ERA5-Land calibrado. Forçante só da grade da fase 1, sem reanálise nem satélite. Linha de base: as bandas do ERA5-Land calibrado aprovadas na rodada única. Regra: D38 §1 (emendas 1, 3 e 4, item 10); tratamento individual pelo D39 §5. Pendentes (§16 do D40): os itens PROPOSTA (camadas, passo de 1 h, semente 20261212, roteamento > 10.000 km², métrica principal, margem de 0,5 °C, período sem referência, tolerância de 0,1 mm ano⁻¹ e os demais marcados) e as decisões do responsável (referência da transpiração e da temperatura do solo de 0–7 cm; ETr > ETo × D1). Começa só depois da fase 1 aprovada (D39, emenda 2, item 3) e da aprovação na rodada única (B17); gravar depende do B9 e do "pode gravar". Rascunho revisado pelo decisor-sab (16 correções de texto aplicadas antes do commit). `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md`.

**11/12/2026 ~10h25: D38, emenda 4 gravada (fase 2, §4 a §6, fixada antes de rodar; só protocolo; nada roda).** "Pode registrar" (11/12 10h23). Candidatos, verdade, divisão e aceite dos 38 "tratar individualmente" do §1 (P2 21, P2A 9, T4 3, T5a 2, T5b 2, P1 2026 SON 1) e das linhas do §4.3, §5 e §6; desvios declarados no item 13. `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, emenda 4 (commit cc3f86c). *(Linha acrescentada em 11/12 ~14h17 pela auditoria do dia: faltava no topo, regra 9.)*

**11/12/2026 ~11h46: D39, emendas 1 e 2 gravadas (só protocolo; nada roda; a aprovação do D39 segue na rodada única, B14).** Emenda 1 ("Grava a emenda para testes futuros", 11/12 11h31; commit 709bec3, que não trouxe esta linha, acrescentada agora pela regra 9): teste de resolução 0,1° × 0,05° por variável, com a normal fina de 1991–2020 e a anomalia diária como terceiro concorrente; 0,05° só entra se melhorar com significância. Emenda 2 ("Pode registrar e use o máximo das skills que temos no claude para executar isso, pois quero o maior nível de precisão dos dados", 11/12 11h41): fase 1 = 8 bandas da grade própria (P, Tmax, Tmin, UR, u₂, Rs, DPV, ETo), cada uma pela regra do §4/§5 do D39 e com o B13 valendo até lá; as outras 8 bandas seguem do ERA5-Land calibrado; fase 2 (modelo próprio de água e energia para as 11 de solo, água e superfície) só com protocolo próprio, depois da fase 1 aprovada. Fora do escopo: previsão, itens 3, 4, 6 e 7 da emenda 4 do D38 e a regra E3 com P da grade própria. `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`, emendas 1 e 2.

**10/12/2026 ~05h30: correções do registro a pedido do responsável ("Pode corrigir só o registro/SAB_V2_DECISOES.md", 10/12 05h25; nenhuma decisão, regra, margem ou classe muda): (1) P1 de 08/12: período e escala de cada número conferidos em `pesquisa/resultados_d37/P1.md` (MAE 4,23 → 3,60 mm/dia e r 0,44 → 0,58 = 2000–2026, conjunto diário; o "4,22 → 3,44" é o quadro do D35 por estação; a diferença fica explicada) e veto do Norte conferido; (2) linha "precipitação do Sul λ = 0" (A2) e B6 marcados como superados (V1.9 original: nenhuma região entrou; substituída pela V1.9 revista, V19R); (3) B1: de "nada a decidir" para "reavaliar no `d38_quadro_final` com o `U_quadro.csv` novo"; (4) "juntar V1.8 diária e V1.9" consta como decidido na emenda 9 do D35; (5) estado de 09/12 ~03h e ~16h trocado pelo estado de 10/12 ~05h30.**

**09/12/2026 ~16h: correções do registro pela auditoria (nenhuma decisão, regra, margem ou classe muda): (1) P1 por período e veto do Norte no NSE em 2013–2025 gravados abaixo, na seção do P1 (item 8 da emenda 1 do D38); (2) o B1 abaixo e a linha "B1 (09/12)" usam o U antigo e ficam sujeitos ao quadro novo (U novo traz mais vetos): reavaliar depois do `d38_quadro_final`; (3) a seção "Estado em 09/12 ~03h" ficou superada pela seção "Estado em 09/12 ~16h".**

**09/12/2026: o UCSB-CHG/CHIRPS/DAILY termina em 31/10/2026 (CHIRPS_COBERTURA.md); o peso das redes pela colocação tripla usa só os dias pareados com CHIRPS (janeiro a outubro de 2026); E0 e V18S seguem com todos os meses até 30/11/2026. Nota técnica no fim da emenda 12 do D35; nenhuma regra muda.**

**09/12/2026 11h05: item 4 da emenda 1 do D38 aplicado (emenda 3 do PROTOCOLO_D38), pela regra já fixada em pesquisa/cascata/decidir.py: região com menos de 10 unidades segue o clima de cada pixel; clima com menos de 10 unidades segue o Brasil; os dois com aviso. Nenhuma lista de vetos muda.**

**09/12/2026 11h04: leitura do item 3 da emenda 1 do D38 gravada na emenda 2 do PROTOCOLO_D38 (só a evapotranspiração real junta T2/T3 com T4 e T5a do mesmo período; veto do T4/T5a no Brasil leva ao tratamento individual; escrita depois de conhecido o veto do T4, KGE 0,451 → −0,549 em 1981–2000). O código ainda não a segue.**

**09/12 09h52: margem única da umidade do solo no D38 = 0,005 m³/m³ (|viés| e ubRMSE), gravada na emenda 1 do PROTOCOLO_D38; PR #36 juntado.**

Pedido do responsável (07/12, 02h29): "Para o V2 então quais foram todas as decisões já tomadas, quais tem que ser
analisadas e tomadas e o que dependerá de outros resultados para finalizarmos. Atualize tudo no GitHub que quero seguir
em outra nova pesquisa para economizar tokens, então tudo seja bem detalhado para não se perder nada".

**Leia este arquivo primeiro numa conversa nova.** Ele junta o que estava espalhado em `registro/FALTA_SAB_V2.md`,
`registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md`, `registro/RELATORIO_UNICO_2026-12-04.md`, `pesquisa/PLANO_SAB_V2.md`,
`pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`, `pesquisa/resultados_d37/RESUMO_SAB_V2.md`, `registro/PASSAGEM_2026-12-06.md`
e `registro/PASSAGEM_2026-12-06_NOITE.md`. Cada linha diz de onde vem. **Regra 0 continua:** sem um "pode" do responsável
na conversa, só ler, conferir e relatar.

O que é o SAB_V2 (decisão de 30/11/2026, `pesquisa/PLANO_SAB_V2.md`): o histórico corrigido de **1961 até hoje**,
gravado num asset **novo e paralelo** (`SAB_V2`), com todas as correções aprovadas, auditado antes de valer. O SAB_V1
(1961–2025) **nunca é regravado**. Nada do SAB_V2 foi gravado até agora; os testes de gravação vão só para a área de
simulação `SAB_SIM` (Earth Engine, projeto `clima-492922`).

---

## A. Decisões já tomadas (com a data e as palavras do responsável)

### A1. Regras do projeto que valem para o SAB_V2
| Decisão | Quando | Fonte |
|---|---|---|
| SAB_V2 paralelo, de 1961 até hoje, com todas as correções aprovadas; SAB_V1 1961–2025 nunca regravado | 30/11 ("Preciso que faça em toda parte histórica também todas essas correções") | `pesquisa/PLANO_SAB_V2.md` |
| Só limites físicos (sem "cortes" estatísticos) | 30/11 | `PLANO_SAB_V2.md`, seção "Regra: só limites físicos" |
| Sempre o período mais longo de cada referência; custo e tempo não decidem | 30/11 ("quanto mais robusto melhor, indiferente se irá demorar") | `PLANO_SAB_V2.md` |
| Decisão pelo quadro de evidências (D35), não por régua de passar/não passar | 01/12 | `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (emendas 1 a 8) |
| Teste de aprovação do SAB_V2 (D37): atual × V2, todas as métricas, do histórico à previsão, todas as variáveis | 06/12 16h25 | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` |
| D37 emenda 1 (cada variável em 1961–1980, 1981–2000, 2001–2025, 2026 e previsão; "pronta" só se for pronta em todos os períodos com verdade) | 06/12 16h40 | protocolo D37 |
| D37 emenda 2 (20 variáveis, todas as fontes, alinhamento de pixel e de dia; C891 "CRIOSFERA" fora) | 06/12 ~17h ("Pode") | protocolo D37 |
| D37 emenda 3: **troca das fontes como regra do V2** (previsão GFS → ERA5-Land → BR-DWGD); ao trocar, refazer o teste no BR-DWGD e conferir o degrau | 06/12 18h05 ("faça o que for preciso") | protocolo D37 |
| D37 emenda 4: estatística rigorosa (blocos espaciais de 2°, Holm, ETS, ETCCDI...) | 06/12 18h05 | protocolo D37 |
| D37 emenda 5: o máximo de dados e o período mais longo de cada fonte | 06/12 18h05 | protocolo D37 |
| D37 emenda 6: T4, S1/S2, B5 e D1 fixados antes de rodar; tudo roda no GitHub | 06/12 19h00 | protocolo D37 |
| D37 emenda 7: cobertura por variável e **regra mais rigorosa para qualquer correção nova** que os resultados pedirem | 06/12 20h55 | protocolo D37, seção B |
| D37 emendas 8 e 9: T5 com o GLEAM 4.3a (transpiração, ET real e partes, umidade do solo 5 e 95 cm, Ep, Ep_rad, Ep_aero, S) | 06/12 21h23 e 21h36 ("Pode t5", "Pode emenda 9") | protocolo D37 |
| Rastreabilidade: manifestos SHA-256 + cópias brutas em Releases do GitHub (não vencem) | 06/12 21h50 ("Pode release e rastreabilidade") | `registro/MAPA_DOS_DADOS.md`, `pesquisa/rastro/` |
| Dicionário: "precipitação", nunca "chuva" (coluna `Precipitacao_Efetiva_mm`) | 06/12 ~16h (PR #32 juntado) | topo do `CONTINUAR_AQUI.md` |
| **Padrão de nomes técnicos e unidades das 20 variáveis do SAB_V2** (português, nunca "chuva", sem inglês, SI com base de tempo, umidade do solo em θ m³ m⁻³; o SAB_V1 não muda; bandas e definições por período ficam pendentes) | 11/12 11h13 ("Pode registrar o padrão") | `registro/PADRAO_NOMES_SAB_V2.md` |
| Uma tarefa do Earth Engine por vez na fila | 04/12 23h00 | `RETOMADA_POS_E5.md` |
| Sem conferências automáticas do Claude; avisar só em falha ou conclusão (issue #25) | 04/12 22h14 | topo do `CONTINUAR_AQUI.md` |

### A2. Correções que entram no SAB_V2 (decididas)
| Variável | Correção | Resultado que sustentou | Quando | Fonte |
|---|---|---|---|---|
| precipitação | V1.8 revista: fator por região (C3, janela de 5 anos) | 2026 −9,6% no Brasil corrigido; D32 confirma no Sul × ANA | 30/11 (pacote V1.8); **gravada no SAB_V1 de 2026 em 04/12 16h40** | `PLANO_SAB_V2.md`; `AUDITORIA_PROJETO.md` |
| precipitação | **F2w** (fusão com pluviômetros: metade F0, metade F2) | \|viés\| mensal 10,1% → 8,6% (−1,4 ponto, IC −2,2 a −0,8); detecção 80,8% → 87,5%; correlação diária 0,433 → 0,593; sem veto regional | 04/12 12h41 | `COMPARATIVO_TRATAMENTOS_2026-12-04.md` §1 |
| precipitação (extremos) | **X7reg** (N QMfc90, NE QMfc95, CO QMc95, SE QMfc95, Sul QMc95), substitui o LOCI95c | erro do p99 37,2% → 21,7% (−15,5 pontos, IC −17,3 a −13,8); \|viés\| mensal 9,8% → 9,9% (neutro) | 04/12 12h41 | idem |
| ~~precipitação do Sul~~ | ~~**λ = 0** (Sul sem o fator da V1.8)~~ **SUPERADA (10/12):** na V1.9 original (`pesquisa/resultados_cascata/V19_DECISAO.md`, 09/12 05h18) nenhuma região entrou e o Sul voltou ao fator da V1.8; a V1.9 foi substituída pela V1.9 revista (V19R, emenda 12 do D35) | automáticas 16,6% → 8,0%; ANA neutro (15,5% → 17,1%) — as redes discordam | 04/12 10h42 (ia na V1.9); superada em 09/12 | `COMPARATIVO...` §3 e §7; `V19_DECISAO.md`; `V19R_DECISAO.md` |
| radiação solar | Norte × 0,941 (D6) | estações 2026 Norte +6% | 30/11 | `PLANO_SAB_V2.md` |
| velocidade do vento a 2 m | Nordeste × 0,825 (D6); **nenhum tratamento novo** (W7 não passou) | os fatores de uma metade erram na outra (CO +12% → −51%) | 30/11 e 04/12 | `COMPARATIVO...` §4 |
| evapotranspiração de referência | refeita com as correções (N × 0,928, NE × 0,923) | 2026 N +5,5%, NE +8,7% | 30/11 | `PLANO_SAB_V2.md` |
| evapotranspiração real | ≤ evapotranspiração de referência (2026); **T2** (por bacia e ano) | \|viés\| 11,2% → 5,5% (2020–2025); 10,7% → 4,7% (1961–1979); 8,1% → 4,1% (2001–2018) | 01/12 (D24) e 04/12 | `RESUMO_SAB_V2.md` |
| escoamento superficial | **E3** (D9: nunca acima da precipitação) | KGE 0,31 → 0,35 | 30/11 | `PLANO_SAB_V2.md` |
| escoamento subsuperficial | **R2** (D11: fator limitado a [0,5; 2]; escada contínua no semiárido) | com o E3, total × rios KGE 0,35 → 0,44; viés −36% → −17% | 30/11 | idem |
| escoamento total | **M2r** nas bacias → na grade, **M7reg** (N e Sul M2g; CO e SE M2s; NE M0) | KGE 0,00 → 0,67 (1961–1979); 0,14 → 0,70 (2001–2018); 0,13 → 0,69 (ANA 2019–2025); 2026 \|viés\| 35,9% → 25,8% | 04/12 21h26 ("pode usar o escoamento por regiao"): **só no SAB_SIM**; entrar no V2 depende do relatório (ver C) | `COMPARATIVO...` §2; `RESUMO_SAB_V2.md` |
| umidade volumétrica do solo | **U0b** (D13; o mais simples, empata no ubRMSE 0,054; U0bc é a alternativa se priorizar o \|viés\|) | SMAP 2015–2023 \|viés\| 0,070 → 0,058 m³/m³ | 04/12 | `COMPARATIVO...` §5 |

### A3. O que já ficou de FORA (decidido)
- F2 em todas as outras formas (F2hc, F2oc, F2t, F2h, F7reg); M2 sem limite na grade (`m2_pixels` não passou: 12,0% dos
  pixel-meses cortados pela física); U0T/U0Tn; QM/QMf/QMfc puros; LOCI95c (trocado pelo X7reg). Fonte: `RELATORIO_UNICO_2026-12-04.md`
  e `COMPARATIVO...` §1.
- D12 M2 "para tudo" e D14 T2 "para tudo" em 30/11 → refeitos pela segunda chance (D24) e pelas emendas do D35.
- Fusão F0 (30/11) foi substituída pelo F2w (04/12).

---

## ✅ 08/12 (~14h): P1 decidido pela regra do D38
Palavras do responsável: "Pode valer o d38." O P1 (precipitação do SAB_V2 com os pluviômetros, F2w, × automáticas do
INMET) segue a regra de não inferioridade do D38, não a do D37: MAE 4,23 → 3,60 mm/dia (−15%), r 0,44 → 0,58, |viés| do
total 15,1% → 15,0% (neutro). *(Conferido em 10/12 no `P1.md`: MAE e r são de 2000–2026, conjunto diário de todos os pares; o |viés| 15,1% → 15,0% é de 2026, mediana por estação. Ver a correção abaixo.)* **A fusão entra no SAB_V2 com aviso; nos extremos do Sul (veto no R95p) não entra**
(tratamento individual). Em discussão no mesmo momento: juntar V1.8 diária e V1.9 numa gravação só: **decidido na emenda 9 do D35** (08/12 ~13h50; `pesquisa/PROTOCOLO_D35*.md`: "A V1.9 junta a V1.8 (V18S) com o que as emendas 7 e 8 já decidiram, numa gravação só de 2026"; pedido do responsável: "Porque não junta o 1.8 e 1.9 em uma só para corrigir tudo de uma vez?").

**Correção de 09/12 ~16h (números do P1 por período, de `pesquisa/resultados_d37/P1_quadro.csv`, Brasil, atual → SAB_V2; diferença; IC 95%; p de Holm; o texto de 08/12 acima fica como foi dito):**
- O "15,1% → 15,0% (neutro)" é **só de 2026**: |viés| do total 15,12% → 14,96% (−0,16 ponto; IC −2,70 a +0,94; Holm 1,0) = neutro.
- **2000–2026:** |viés| 9,70% → 8,17% (−1,54 ponto; IC −2,32 a −0,70; Holm 0,044) = **melhora**; MAE 4,22 → 3,44 mm/dia (−0,78 mm/dia); r 0,433 → 0,579 (+0,147); erro do p99 37,7% → 23,0% (−14,7 pontos).
- 2000–2012: |viés| 10,73% → 9,22% (−1,51 ponto; Holm 0,088; neutro). 2013–2025: 9,37% → 8,40% (−0,97 ponto; Holm 0,580; neutro).
- **Veto do Norte, NSE, 2013–2025** (`P1.md`, quadro do D35 de 2013–2025; 43 estações em 28 blocos; conferido em 10/12): 0,023 → −0,082 (−0,105; IC −0,124 a −0,043; Holm 0,028) = veto → o Norte vai ao tratamento individual (fase 2). Em 2000–2012 e em 2026 é aviso; em 2000–2026, aviso.
- Veto do Sul (erro do R95p) só em 2000–2026: 7,54% → 19,22% (+11,68 pontos; IC +6,93 a +15,03; Holm 0,011); em 2000–2012 e 2013–2025 é aviso e em 2026 o estrato é pequeno.
- **Correção de 10/12 (conferida em `pesquisa/resultados_d37/P1.md`):** os números de 08/12 "MAE 4,23 → 3,60 mm/dia (−0,63; −15%) e r 0,441 → 0,576" são da seção 2000–2026, **conjunto diário** (todos os pares juntos: 301 estações, 1.427.970 pares; |viés| 3,9% → 3,6%). O "4,22 → 3,44" (−0,78) é do **quadro do D35 por estação** (mediana das estações) no mesmo período. São duas contas diferentes; não há erro. Para comparação: em 2000–2012 o conjunto diário dá MAE 4,29 → 3,55 mm/dia (−0,74; −17%) e |viés| 9,8% → 7,9%, que não são os números de 08/12.

## ✅ 08/12 (~14h15): V1.9 é a última do SAB_V1; o resto vai ao SAB_V2
- Responsável: "Após o v1.9 será tudo aplicado no V2 como estamos fazendo. Que o v2 irá gravar tudo, histórico + 2026 e
  previsão. Você tem várias fontes de dados e não deve ser específico as estações da Ana."
- Sem V1.10 (D35, emenda 11-a). As correções de todas as variáveis, com todas as fontes, nos três períodos, seguem o
  D37 e o §6 do D38.

## 🔄 Estado em 10/12 ~05h30 (substitui os de 09/12 ~03h e ~16h; fatos do `fila_estado` e dos LOGs; os anteriores estão em `registro/PASSAGEM_2026-12-09*.md` e no histórico do git)
- **V1.9 revista (V19R, emenda 12 do D35):** `v19r_asset` ok (10/12 00h34 → 03h14; 350 dias em `SAB_SIM/V19R`) e `v19r_conferir` ok (10/12 03h14 → 03h52) → `pesquisa/resultados_cascata/V19R_DECISAO.md`: guarda do Brasil ok; nenhuma região com veto volta à V1.8. Nada gravado no SAB_V1: a gravação continua travada sem o "pode gravar" e ainda montada para a V19S (falta apontar para a V19R).
- **Fila:** nada rodando, nada falhou. Pendentes: `m7reg_asset` (→ `m7reg_relatorio`; 110 faixas), `k16`, `d23b_refazer`, `resolucao_modis`. `d39_evaonline` na fila, ainda não disparado (disparo autorizado em 09/12 18h36 depois do `v19r_asset` ok, sem outra exportação do Earth Engine rodando).
- **D37:** só falta `m7reg_asset` → `m7reg_relatorio`. Depois o `d38_quadro_final`, à mão, com "pode" próprio (inclui reavaliar o B1).
- **Não autorizado:** rodar o E13 de novo depois do S e do CAMELS (proposto em 08/12 13h32); exceção à regra de uma exportação por vez.

## ⏸️ DECISÃO EM VIGOR (07/12 ~03h30): ESPERAR TUDO E DECIDIR DE UMA VEZ
Palavras do responsável (~03h25): "Antes de qualquer decisão não seria melhor aguardar o que está rodando e juntar todas
as decisões de uma só vez?" e (~03h30): "Vamos esperar tudo e registre tudo e atualize tudo. Quando acabar me avise no GitHub e aqui".
- **Nenhuma decisão do B e nenhuma fase 2 do D38 antes do fim do D37.** Nada é programado nem gravado enquanto isso
  (economia de tokens). O B11 (V1.8 diária) também espera: o script converte depois todos os dias acumulados.
- **Aviso no GitHub:** issue #25, "🎉 Todos os testes do D37 terminaram" (`rotinas/conferencia/aviso_issue.py`); em
  seguida o `d38_quadro_final` (não inferioridade com todos os quadros) **não dispara mais sozinho** (09/12, pedido do responsável): é disparado à mão, com "pode" próprio, depois das pendências da emenda 1 do D38; ele também avisa ao terminar.
- **Aviso na conversa:** tarefa agendada "SAB: avisar quando o D37 terminar" (`trig_018WYJNce5nexL5xCMAPBVUg`, 08h17 e
  20h17 de Brasília, só lê; ver `registro/TAREFAS_AGENDADAS.md` §0).
- **Depois do aviso:** pedir "verificar o resultado final do D37 e do D38" → quadro único (20 variáveis, valor e
  diferença) → o responsável decide tudo numa rodada → fase 2 do D38 (§4–§6) só onde ainda precisar → montagem do V2 →
  "pode gravar".
- **Já saíram até 07/12 06h43:** T4, T5 (GLEAM), S (2001–2025), D1, D38. **Falha a ajustar na rodada única:**
  `d37_s_extrair` parou em 2026 ("Image.subtract: ... 0 and 1": mês de 2026 sem MODIS); 2001–2025 completo, o `d37_s`
  saiu ok sem 2026. Confirmado pelo responsável (07/12 ~06h50): "Vamos aguardar resultado final e fazemos todos os
  ajustes analisando todos os resultados".
- Resultados do D38 que já saíram no GitHub (07/12 03h24, iguais ao ensaio): `pesquisa/resultados_d38/NAO_INFERIORIDADE.md`,
  `QC_ESTACOES.md`, `RASTRO_DEGRAUS_REFERENCIAS.md`.

## B0. Decisões de 07/12 (~03h10 e ~03h20) e o D38
Palavras do responsável: "Se o resultado foi neutro mas reduziu as métricas de erro não acha que é viável as correções?
Se os degraus são dos modelos então deve ficar sem correção e com a informação para rastreabilidade futura. [...] B12
desativa todos os vigias. B3 isso mesmo e não somente nessa variável mas em todas as demais. B7 simular com o maior
rigor possível [...]. Os tratamentos de forma individual tem que ser para todas as variáveis com o maior rigor
estatístico e com o maior número de dados e conferência com a literatura." Depois: "Execute a melhor decisão possível,
sempre fazendo testes, simulações e etc e pedir a minha aprovação para gravar [...] rodando no GitHub".
- **Protocolo `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`** (fixado ~03h40 antes de rodar): §1 não inferioridade (o
  "neutro" que reduz o erro entra com aviso se não passar da margem e sem veto); §2 degraus das referências sem
  correção, só registro; §3 QC iterativo das estações; §4 homogeneidade nas 20 variáveis; §5 EQM do motor com rigor;
  §6 tratamentos individuais de todas as variáveis, com literatura; §7 ordem.
- Rodando no GitHub: `d38_quadro` e `d38_qc` (sem Earth Engine). Fase 2 (§4–§6) depois do D37.
- Ensaio no contêiner antes do disparo (mesmos dados): U1 2026 → "executar com aviso onde não há veto" (não inferior;
  |viés| 0,063 → 0,054 m³/m³); U2 2015–2023 → "executar onde não há veto" (Norte e muito úmido no r); T4 → tratar
  individualmente; QC: 22 reprovadas (17 marcam muito menos, 5 muito mais), 6 das 28 da emenda 7 voltam; Sul nas
  automáticas piora com a V1.8 nos três conjuntos (+7,7 pontos sem as reprovadas), ANA neutra.
- Análises detalhadas desta conversa: `registro/SAB_V2_QUADRO_DECISOES_2026-12-07.md`,
  `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md` (V1.0 → V2 com as métricas), `registro/SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md`
  (as 20 variáveis; decidir agora × esperar testes × esperar decisões).
- Gravar (B11 e o SAB_V2): só com o "pode gravar" do responsável.

## B. O que precisa ser analisado e decidido pelo responsável (resultado já existe ou é proposta)
| # | Assunto | O que há | O que decidir | Onde ler |
|---|---|---|---|---|
| B1 | **Umidade do solo no V2** | D37: 2001–2025 "volta ao atual onde há veto: Norte (r), muito úmido (r)"; 2026 "não aprovada" (\|viés\| 0,063 → 0,054 m³/m³, mas neutro no Brasil). **D38 §1 (já rodado):** U2 2015–2023 = melhora (0,070 → 0,058 m³/m³, −17%; IC −0,018 a −0,004; p Holm 0,027) → executar onde não há veto; U1 2026 = não inferior (0,063 → 0,054 m³/m³, −13%; IC −0,016 a −0,001) → executar com aviso onde não há veto | **REAVALIAR NO `d38_quadro_final` COM O `U_quadro.csv` NOVO (correção de 10/12).** O quadro novo (`pesquisa/resultados_d37/U_quadro.csv`) dá U2 2015–2023, Brasil: |viés| 0,0582 → 0,0524 m³/m³ (−0,0058; −10%; IC −0,0107 a −0,0009; Holm 0,140) = **neutro**, e mais vetos: U2 no Norte (r e r das anomalias), subúmido úmido (|viés|), úmido (r) e muito úmido (r e r das anomalias); U1 2026: Brasil 0,0567 → 0,0489 m³/m³ (−14%) = melhora, com vetos no Norte (r e r das anomalias), Sul (r das anomalias), subúmido úmido (|viés|), úmido (r) e muito úmido (r e r das anomalias). O U2 0,070 → 0,058 m³/m³ ao lado está **superado**. Texto anterior, superado: ~~NADA A DECIDIR (09/12, ~03h, corrigido a pedido do responsável: "O combinado não foi usar todos os dados que melhora e tratar de forma individual onde piora?"; "Pode atualizar"). Segue a regra do D38:** a U0b entra onde melhora; em 2026 entra com aviso; Norte e muito úmido → tratamento individual (§6; 1º candidato U0bc, região × clima × mês); se ainda piorar, fica o valor atual com aviso e pendente. Esperando: d37_u_hist (U3, 1961–2014 × GLDAS), d37_u_pm/d37_u_tarde (SMAP da tarde, sensibilidade) e a fase 2 do D38~~ | `pesquisa/resultados_d38/NAO_INFERIORIDADE.md`; `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` §1 e §6; `pesquisa/resultados_d37/RESUMO_SAB_V2.md` |
| B2 | Umidade do solo: o "degrau de 2015" | **ENCERRADO 07/12 ~03h10:** degrau +0,0043 m³/m³ é comum e está do lado do GLDAS; "se os degraus são dos modelos então deve ficar sem correção e com a informação para rastreabilidade" | sem correção; registrado em `pesquisa/resultados_d38/RASTRO_DEGRAUS_REFERENCIAS.md` (D38 §2) | `pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md` |
| B3 | **D10: 5 degraus de DADOS no histórico — CORRIGIDO 07/12: são todos da velocidade do vento a 2 m** (nas temperaturas, UR e DPV os degraus são das referências) | CO 2000-10 (+10,3% → +7,2%), Sul 1969-10 (+9,0% → +2,6%), Sul 2006-01 (+14,7% → +1,6%) melhoram; Norte 1994-05 (+0,1% → +0,4%) e Sul 1986-02 (+0,1% → +1,9%) não | **decidido 07/12 ~03h10 ("B3 isso mesmo e ... em todas as demais"):** os 3 que melhoram entram no V2; os 2 outros vão ao tratamento individual; homogeneidade estendida às 20 variáveis (D38 §4, fase 2) | `pesquisa/resultados_d10/ETAPA2.md`; `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` §4 |
| B4 | **F2w no histórico 1961–2025** | o BR-DWGD já é interpolado dos pluviômetros; fundir de novo os mesmos postos pode contar o dado duas vezes. Validado só em 2000–2026 | F2w só em 2026 e na previsão, ou teste próprio no histórico (espera o P2) | `FALTA_SAB_V2.md` 2.1 |
| B5 | **Estações suspeitas nas medidas** — revisto 07/12: das 28 marcadas, 10 têm 1–2 meses e 2 concordam com o SAB (as vizinhas é que tinham defeito) | QC iterativo (Durre et al. 2010) no lugar do "tirar as 28" | aplicar o QC iterativo do D38 §3 (`d38_qc`); muda só as tabelas | `pesquisa/resultados_d38/QC_ESTACOES.md` |
| ~~B6~~ | ~~**V1.9** do SAB_V1 (Sul λ = 0, Pλ no NE e CO, sem as 28)~~ **SUPERADO (10/12)** | testado em `E7_LOCAL.md`, `E8_LOCAL.md`; V1.9 original sem nenhuma região (`V19_DECISAO.md`, 09/12 05h18) | nada: substituído pela V1.9 revista (V19R, emenda 12 do D35); a gravação pede o "pode gravar" próprio | `COMPARATIVO...` §7; `V19R_DECISAO.md` |
| B7 | Motor com EQM — **revisto 07/12:** a K19 D5 comparou com a V1.5 (o motor roda a V1.7); a UR já usa EQM desde a V1.6; o EQM do vento foi reprovado na K21 | novo de verdade: Tmax (−6%), Tmin (−1%), radiação (−7%) | **decidido 07/12 ~03h10:** simular com o maior rigor (dados brutos, ajuste 1986–2015, teste 2016–2025, 2026 independente, BSRN/SONDA) antes de qualquer mudança (D38 §5, fase 2) | `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` §5 |
| B8 | Divisão do escoamento total corrigido em superficial e subsuperficial | lacuna achada em 06/12; o B5 (fluxo de base) vai propor a regra | aprovar a regra quando o B5 sair | protocolo D37, emenda 6 |
| B9 | **Formato e armazenamento do SAB_V2** | estimativa ~240 GB sem compressão (16 bandas, ~24 mil dias, 394 × 394 pixels). **Cota lida em 11/12:** 28.114 de 50.000 assets e 114,99 de 268,44 GB (250 GiB) usados; a cota conta o `sizeBytes`, e a SAB_V1 float32 ocupa 40,2% do cru, abaixo dos 45,7% só dos pixels válidos, o que indica compressão. **Decidido 11/12 (topo):** a SAB_V1 sai do Earth Engine depois do SAB_V2 no ar com o motor diário, com cópia fora do EE antes. **Proposta para a rodada única (11/12, não decisão):** inteiro de 16 bits com escala por banda (int16 no que pode ser negativo: temperaturas, evapotranspiração real, transpiração e escoamento se houver negativos; uint16 no resto; offset 0; ausente −32768 ou 65535; bandas `_cod` e uma função única de leitura), vários dias por imagem (por mês = 248 bandas; o máximo de bandas por imagem está a confirmar, ESCALA §8) e teste de 1 a 3 dias no `SAB_SIM` com o "pode gravar" antes de escolher 0,05° | só as bandas que mudam ou um arquivo por ano; cota conferida em 11/12 (`COTA_EE.md`); falta o teste de 1 a 3 dias e o máximo de bandas por imagem (**11/12 ~20h30:** teste de 248 bandas encadeado depois da V1.9, `d39_teste_bandas`; uma imagem por dia não cabe enquanto a SAB_V1 existir: 24.106 imagens para 21.886 vagas) | `FALTA_SAB_V2.md` §3; `pesquisa/resultados_d39/ESCALA_INTEIRO.md`; `pesquisa/resultados_d39/COTA_EE.md` |
| B10 | Previsão: troca ERA5-Land → BR-DWGD está **desligada** no motor (`DATA_LIMITE_PROTECAO = '2025-12-31'`, `CONVERTER_EM_DEFINITIVO = False` em `05b_motor_sab_v1_7_GRAVACAO.py`) | regra escrita na emenda 3; código não mudou | "pode" para ligar no motor quando o BR-DWGD publicar 2026 (depois do teste) | `PASSAGEM_2026-12-06.md` §4 |
| B11 | V1.8 diária no SAB_V1 (dias novos de 2026 ainda gravados como V1.7 pelo motor) | prova ok em 07/12 01h36: SAB_SIM/V18D_PROVA igual à V18S (diferença 0,00) | "pode gravar" em `rotinas/gravacao/AUTORIZACAO_V18_DIARIO.txt` | `rotinas/conferencia/logs/v18d_prova.txt` |
| B12 | Vigias | **FEITO 07/12 ~03h40** ("B12 desativa todos os vigias"; opção recomendada): sem avisos dos vigias; religamento silencioso das cadeias paradas (até 3 em 24 h); comenta só se o disparo falhar ou as 3 tentativas acabarem. Erros e fins de tarefa seguem na issue #25 | — | `rotinas/conferencia/vigia_fila.py` |
| B13 | **BR-DWGD (base principal): comparar com outras bases só o que o autor calculou ou estimou** — pedido do responsável 07/12 ("aonde tudo foi calculado vamos comparar com os dados de outras bases para o v2"), com a correção dele: "aonde foi realizado as análises de acordo com os dados do Brasil permanece como dado principal" | lido nos artigos de 2016 e 2022, no suplementar e no relatório v_3.2.4: calculados ou estimados com fórmula genérica = ETo FAO-56 na grade, radiação solar das convencionais por Angström (0,25 + 0,50·n/N), vento u2 = 0,75 × u10; o resto é medição e análise com os dados do Brasil | C1 ETo, C2 radiação das convencionais, C3 vento × outras bases; precipitação, temperaturas (inclusive o gradiente de 0,0060 °C/m tirado de estações brasileiras), umidade relativa e radiação das automáticas **permanecem como dado principal**; protocolo antes de rodar; disparo na rodada única, com "pode" | `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` §6 |
| B14 | **D39: grade própria do SAB a partir das estações (SAB-E)** — pedido do responsável 07/12: "quero igual para melhor e não depender dos dados dele e que sirva para validação para os próximos anos"; onde piorar, "analisar os pontos de forma específica"; "Pode salvar" | proposta registrada; nada roda. QC e homogeneidade estatística do histórico inteiro (precipitação incluída), Angström calibrado, interpolação com covariáveis, validação cruzada (estação e blocos de 1°) com as métricas do autor, rede guardada para os próximos anos, atualização anual. **07/12: §2b** (busca máxima de dados brutos: federais, estaduais, Embrapa, setor elétrico, aeroportos, radiação, torres de fluxo; admissão por qualidade, camadas A/B/C testadas fonte a fonte; ficha e motivo de cada fonte e descarte). **11/12: emenda 1** (teste de resolução 0,1° × 0,05° por variável) e **emenda 2** (escopo: fase 1 = 8 bandas da grade própria, as outras 8 seguem do ERA5-Land calibrado; fase 2 só com protocolo próprio; fase 2 = D40, B17) | completar o protocolo (emendas, teste sintético) e dar o "pode" na rodada única; regra do D38 (melhora entra; não inferior entra com aviso; veto → tratamento individual; se ainda piorar, fica o BR-DWGD com aviso e pendente) | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`; `registro/SAB_x_XAVIER_METODOS_2026-12-07.md` |
| B15 | **D37 emenda 12 (07/12 ~18h05): máximo de dados por variável, 2026 parcial e sensibilidades** — pedidos do responsável: "analisar de cada variável o maior número de dados possíveis mas respeitando aquelas regras de 90%" e "Sim, pode aplicar tudo" | aplicada (protocolo + código + testes sintéticos). Sem corte comum; mês sem dado sai em silêncio; 2026 refeito em janeiro de 2027; mês válido ≥ 90% e no máximo 3 dias seguidos sem par (regra "3/5" da OMM); sensibilidades: janela das horas da máxima e da mínima, falta não aleatória, mesmos meses de 2026, blocos de 1° e 4°, BH ao lado do Holm; inventário dos períodos | ler as colunas "Muda com" e "Com BH (leitura)" na rodada única; agendar o inventário todo mês (PR na `main`) | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emenda 12); `registro/REGRA_MAXIMO_DE_DADOS_JUSTIFICATIVA_2026-12-07.md`; `registro/PERIODOS_FONTES_2026-12-07.md`; `registro/INVENTARIO_PERIODOS.md` |
| B16 | **D37 emenda 13 (07/12 ~18h25): variáveis das bases que já usamos e ficaram sem conferir** — pedidos do responsável: "vai que essas tem outras variáveis que podemos usar tbm para conferência?" e "Sim, pode fazer a emenda 13 com tudo" | na fila (só leitura). SMAP L3 da tarde (sensibilidade; a manhã segue principal); MODIS Aqua (cada horário separado + média dos 4); pressão de vapor real pelo ponto de orvalho (mesmo sensor da umidade: confere a conta, não a umidade) e pressão no M1; CAMELS-BR (MSWEP, CPC, CHIRPS, temperaturas do CPC; MGB no T4); déficit hídrico, aet e pet do TerraClimate; SMAP L4 e MOD16 potencial só leitura | ler `E13.md`, `U_SMAP_TARDE.md`, o T4 com o MGB e as tabelas novas do M1 na rodada única | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emenda 13) |
| B17 | **D40: modelo próprio de água e energia (fase 2 do SAB_V2 base própria)** — "Pode pedir o rascunho" (11/12 11h49) e "Pode registrar o d40" (11/12 12h29) | rascunho registrado; nada roda; Noah-MP v5 (reserva VIC 5 e, por pixel, o ERA5-Land calibrado), forçante só da grade da fase 1, mapas de terceiros, regra do D38 §1 | decidir os itens PROPOSTA e o §16 (transpiração, temperatura do solo de 0–7 cm, ETr > ETo × D1) por emenda datada antes de olhar dados; aprovar na rodada única; só depois da fase 1 aprovada | `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md` |
| B18 | **Conferências do SAB_V2: contra o que cada uma compara (revisão de 11/12)** | 11 pontos a mudar, 5 graves (D38 com quadros que não decidem; RESUMO velho; P1 na metade da escolha; umidade do solo pelo mesmo SMAP; automáticas do INMET como independentes do BR-DWGD); a autocomparação da V1.9 diária foi corrigida em boa parte em 92d4c23 (falta conferir contra recálculo independente) | o que aplicar, item por item, cada um com "pode" próprio e revisão do decisor-sab; regra 5: só ressalvas, contagens e testes novos com emenda antes; conflitos nos itens 1, 7 e 8 **11/12 21h35:** os pontos 1, 3, 5, 6, 7, 8, 9 e 10 ficaram fixados para a fase 2 na emenda 5 do D38. | `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md` |

---

## C. O que depende de resultados que ainda vão sair (fila do GitHub, só leitura salvo o SAB_SIM)
Situação às 02h50 de 07/12. O aviso final do D37 sai sozinho na **issue #25**; o resumo se refaz sozinho em
`pesquisa/resultados_d37/RESUMO_SAB_V2.md` (e `registro/RESUMO_SAB_V2.md`).

| Resultado | Cadeia (`inputs[so]`) | Situação | Decide o quê | Sai em |
|---|---|---|---|---|
| **A0** alinhamento (pixel, litoral, altitude) | `d37_a0` | refeito em pedaços (07/12 02h06; 250 pixels por consulta, conferência de cada um dos 11.576 pixels); na fila | se as comparações por ponto valem | `pesquisa/resultados_d37/A0_ALINHAMENTO.md` |
| **P1** precipitação × automáticas 2000–2026; **P2/P2A** × ANA 1961–2025 e média dos postos no pixel | `d37_p1,d37_p2` | esperando a vez | F2w e X7reg no histórico (B4) e antes de 2000; Sul λ = 0 | `P1.*`, `P2.*` |
| **M1** automáticas, todas as variáveis | `d37_m1_dados,d37_m1_extrair,d37_m1_analise` | esperando | temperaturas, umidade relativa, vento, radiação no V2 | `M1.*` |
| **U** umidade do solo (SMAP diário, L4, GLDAS; células 3×3, 1961–2026) | `d37_u_celulas,d37_u_dia,d37_u_hist,d37_u_analise` e `..._d37_s_extrair_d37_s` | células prontas (7.841); o resto esperando | B1, B2 e U0b antes de 2015 | `U*.md` |
| **T4** ET real × GLEAM e MOD16 | `d37_mod16,d37_t4` | **SAIU 07/12 02h44:** contra o GLEAM 1981–2000 o T2 afasta-se: KGE mediano por bacia 0,451 → −0,549, r mediano 0,556 → 0,375, \|viés\| 6,4% → 7,6% (neutro); MOD16 igual. O balanço (verdade principal) segue melhorando (11,2% → 5,5%), mas a variação de ano para ano piora → **tratamento individual (T2m, T2λ; D38 §6)** | T2 na grade | `T4.md` |
| **T5** GLEAM 4.3a (transpiração, ET real e partes, umidade 5/95 cm, Ep, S) | `d37_gleam,d37_t5` | **download rodando desde 07/12 ~02h25** (antes nunca tinha começado: ver E) | transpiração e T2 na grade; avisos por região | `T5.md` |
| **S1/S2** temperaturas do solo e de superfície × MODIS e GLDAS | `d37_u_celulas,d37_s_extrair,d37_s` | esperando | temperaturas do solo e da folha no V2 | `S*.md` |
| **B5** fluxo de base (Lyne-Hollick, α = 0,925, 3 passadas) | `d37_b5` | corrigido em 07/12 02h28 (erro de nome de coluna); na fila | regra da divisão superficial/subsuperficial (B8) | `B5.md` |
| **D1** regras físicas das derivadas | `d37_d1` | esperando | amplitude térmica, déficit hídrico, precipitação efetiva | `D1.md` |
| **M7reg no SAB_SIM** (escoamento por região, 2026 jan–nov) | `m7reg_sonda,m7reg_conferir,m7reg_asset,m7reg_relatorio` | refeito em 5 pedaços por mês (07/12 02h24; 55 pedaços, conferência de sobreposição e cobertura); na fila | **se o M7reg entra no V2** | `pesquisa/resultados_sab_v2/M7REG_SIM.md` e `pesquisa/resultados_sab_v2/m7reg/CONFERENCIA_PEDACOS.md` |
| **F1–F3** previsão GFS × verdade | coleta `rotina_previsao_v2.yml` (PR #33 juntado em 07/12 00h16) | precisa de ≥ 30 emissões: ~06/01/2027 | previsão no V2 | `rotinas/resultados/previsao_v2/COLETA.md` |
| **D8** previsão GFS, 14 variáveis | congelado | resultado ~23–26/12 | previsão | relato da `rotina_previsao` (ver `registro/TAREFAS_AGENDADAS.md` §2) |
| BR-DWGD de 2026 publicado | fora do SAB | sem data | teste das correções no BR-DWGD e degrau ERA5 → BR-DWGD (emenda 3) | — |
| CEMADEN | tarefa agendada (conta antiga) em 21/12 | — | ampliar a conferência | — |

---

## D. Depois das decisões: construir, conferir, entregar (nada disso existe ainda)
1. **Script que monta o SAB_V2** na grade, 1961–2026, com todas as correções aprovadas e o mesmo dicionário de bandas.
2. **Ensaio** em poucos anos (um por década) no SAB_SIM, um pedido por vez, com o tempo estimado de tudo.
3. **Conferência do V2 montado:** integridade (K17, K19, K26: dias, máscara, limites físicos); degraus no tempo e nas
   divisas (D26, D28) e nas passagens 2025 → 2026 → previsão; quadro do D35 V1 × V2 por variável, região, clima e década,
   sempre com o valor e a diferença.
4. **"Pode gravar"** do responsável para o asset `SAB_V2`.
5. **Entrega:** rotina de pedidos e painel lendo o V2 (escolher se o usuário pode pedir V1 ou V2); selo de confiança por
   variável e período (D35, emenda 1, item F); nova versão no Zenodo (DOI) e documentação.

**Ordem sugerida:** B (decisões com resultado pronto) → esperar C (D37 inteiro) → decidir B4, B8, M7reg → D1 a D5.

---

## E. Erros de 06–07/12 a não repetir
- **Dizer que algo está rodando sem conferir qual rodada é.** Em 07/12 às 02h03 foi dito ao responsável que o GLEAM
  baixava havia 4h40; a rodada 47722123040 era do `d37_p1,d37_p2` esperando a vez, e o `d37_gleam` nunca tinha começado.
  Conferir sempre pelo `FILA_SO` no LOG da rodada ou pelo `fila_estado_<cadeia>.json`.
- **Escrever horário de memória.** Vários horários da auditoria estavam errados; o certo é o do `git log` com
  `TZ=America/Sao_Paulo`.
- **Anotar resultado antes de ele sair** (a "cancelada" que o GitHub recusou).
- **Pedido grande demais ao Earth Engine** ("User memory limit exceeded", "out of memory"): dividir em pedaços com
  conferência de que nada falta nem se repete (A0 e M7reg, 07/12).
- **Tarefa com `min` alto demais** nunca roda ("não cabe no tempo deste job"): manter `min` ≤ ~220.
- **Dar uma cadeia por viva sem olhar a rodada dela.** Em 07/12 a A0 morreu (máquina do GitHub perdida) e o vigia não viu,
  porque rodadas presas de outros dias contavam como "em andamento". Conserto na emenda 12 do D37.
- **Religar cadeia antiga sozinho.** O conserto do vigia (emenda 12) tratava como "antiga" só a cadeia sem sinal há mais de
  36 h; às 20h56 de 07/12 ele religou a K16, parada de propósito em 04/12. A rodada foi parada (08/12, com autorização) e o
  limite baixou para 12 h.
- **Mês sem imagem no Earth Engine** (2026 ainda aberto, MODIS que falta) derrubava extrações inteiras (U histórico, S):
  usar `d37_u.media` (bandas mascaradas).
- **Usar só parte do que uma base oferece sem mostrar ao responsável o que fica de fora** (SMAP só da manhã, MODIS só Terra; 07/12): toda escolha de recorte vai ao responsável com o que se perde.
- **Ler CSV de resultado sem tratar linha vazia** (estrato com n = 0): o D38 ia quebrar no quadro final.
- Responder só em português, curto, com o valor e a diferença.

---

## F. Onde está cada coisa
- Conversas inteiras: `registro/conversas/CONVERSA_2026-12-06.md` e `registro/conversas/CONVERSA_2026-12-07.md`.
- Toda alteração com a autorização: `registro/AUDITORIA_PROJETO.md`.
- Estado da fila: `registro/PAINEL_FILA.md` (a cada 3 h) e `rotinas/conferencia/fila_estado_*.json`; LOGs em
  `rotinas/conferencia/logs/<tarefa>.txt`.
- Dados guardados para sempre: Releases `bruto-inmet` (28 ZIPs do INMET), `pacotes-2026-12-07` (22.113 arquivos, 4,35 GB
  dos artefatos que venciam em 30 dias), `bruto-gleam-v4.3a` (quando o T5 terminar); manifestos com SHA-256 em
  `pesquisa/rastro/`; índice em `registro/MAPA_DOS_DADOS.md`. **Rodar `rastro_pacotes` de novo antes de 30/12.**

---

## G. Como uma conversa nova acha tudo (rastreabilidade completa)
- **Repositórios:** `adaojunior0909-85/sab-pedidos` (este: pesquisa, fila, registro, página de pedido) e
  `adaojunior0909-85/sab-motor` (o motor diário que grava o SAB_V1; não tem CLAUDE.md).
- **Ramos:** `validacoes-2` = **tudo o que está aqui** (registro, protocolos, resultados, fila). A `main` só recebe
  código por PR que o responsável junta; o `CLAUDE.md` da `main` é de 06/12 18h29 e manda ler o
  `registro/RETOMADA_POS_E5.md` do `validacoes-2`, que aponta para este arquivo. Ramo das conversas do Claude:
  `claude/vigilant-newton-7vpy3m` (código que vai para a `main`).
- **Primeiro passo de qualquer conversa nova:** `git fetch origin validacoes-2 && git checkout validacoes-2`, ler o
  `CLAUDE.md` **deste** ramo e depois este arquivo.
- **O que foi feito, por quem e com qual autorização:** `registro/AUDITORIA_PROJETO.md` (uma linha por alteração, a
  mais nova em cima, com a frase do responsável) e `git log origin/validacoes-2` (horário certo:
  `TZ=America/Sao_Paulo git log --date=format-local:'%d/%m %H:%M'`). Conversas inteiras: `registro/conversas/`.
  Passagens: `registro/PASSAGEM_2026-12-06.md` (17h50) e `registro/PASSAGEM_2026-12-06_NOITE.md` (22h15).
- **O que rodou no GitHub:** aba Actions → "Rotina - Conferência final (fila)"; o LOG de cada tarefa em
  `rotinas/conferencia/logs/<tarefa>.txt` (com o commit do código e a tentativa); estado em
  `rotinas/conferencia/fila_estado_<cadeia>.json`; painel a cada 3 h em `registro/PAINEL_FILA.md`; avisos de falha e de
  fim na issue #25.
- **De onde veio cada dado:** `pesquisa/rastro/FONTES.md` (fontes e coleções do Earth Engine com versão),
  `pesquisa/rastro/manifesto_<fonte>.jsonl` (cada arquivo com SHA-256, data, commit e rodada), Releases do GitHub
  (`bruto-inmet`, `pacotes-2026-12-07`, `bruto-gleam-v4.3a`) e o índice `registro/MAPA_DOS_DADOS.md`.
- **Decisões e regras:** protocolos `pesquisa/PROTOCOLO_D*.md` (cada emenda com data e hora, fixada antes de rodar);
  resultados em `pesquisa/resultados_*/`.
