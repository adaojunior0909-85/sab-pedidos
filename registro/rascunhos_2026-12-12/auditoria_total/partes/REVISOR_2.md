# REVISOR SEPARADO, 2ª rodada: tentativa de derrubar os graves das frentes F e G (12/12/2026)

Só leitura. Estado lido: `origin/validacoes-2` em **fdd6bed4** (emenda 5 do D38), por `git show`; a cópia de trabalho do clone
continua em 4cadc24 e não foi tocada. `sab-motor` em `main` dc37e5e. Nada rodado no Earth Engine, nenhum commit, nenhum
`gh` de escrita, nenhuma ferramenta `mcp__hearthbot__`. Toda citação abaixo foi aberta agora (`git show … | sed -n`/`grep -n`).

Critério de "em vigor": o registro mais novo aprovado pelo responsável, com as palavras dele. Critério de lacuna alta (G):
"sem ela, não dá para dizer que o SAB é próprio ou melhor naquela variável e período".

---

## 1. Autorização e data da emenda 5 do D38

- O texto "Pode registrar com (c)" (11/12, 21h26 de Brasília), em resposta a "Recomendo registrar a emenda com a (c) e o Holm
  com p = 1, e depois tratar a calibração de 2026 numa emenda própria", aparece em quatro lugares coerentes entre si:
  `PROTOCOLO_D38_TRATAMENTOS.md:316–318`, `SAB_V2_DECISOES.md:3`, a linha nova de `AUDITORIA_PROJETO.md` e a mensagem do
  commit fdd6bed4 (00:32:33 UTC de 12/12 = 21h32 de Brasília). "(c)" está definido na própria emenda (`:318`: "é o caminho do
  item 3.3 para as variáveis do ar no histórico"). As notas da conversa (`.task-notes/…G2KB8…/working-notes.md`) trazem
  "Pode, as duas" (21h09) e "Recomendo (c)", mas **não** a frase de 21h26 nem a hora dela.
- **Limite desta conferência:** as quatro fontes foram escritas pelo Claude. A mensagem original do responsável está na
  linha do tempo do projeto, que não pude abrir (as ferramentas `mcp__hearthbot__` estão vetadas). Fica "conferido no
  registro; não conferido na fonte primária".
- Detalhes de hora (baixo): o cabeçalho diz "~21h35" (`:314`), mas o commit é de 21h32; pela nota de auditoria do próprio
  D38 (`:311`), vale a hora do commit. As notas G2KB8 põem a seção "pedido 'confira tudo'" em "12/12 ~00h30 UTC (21h30 BRT)",
  depois do "pode" de 21h26, mas o conteúdo dessa seção (D5, ISMN, opção (c)) é o que levou à recomendação. A hora da nota
  está trocada.

**A emenda 5 põe mesmo o ar na grade própria?** Sim, com condição. Em `:391–395`: temperaturas máxima e mínima do ar,
umidade relativa do ar, velocidade do vento a 2 m, radiação solar, DPV e ETo "passam a vir da grade própria do D39 (fase 1)".
Na mesma frase: "Até a aprovação do D39 na rodada única (B14), vale o B13; se o D39 não for aprovado, o histórico fica no
BR-DWGD, sem a correção por região × mês, com aviso". Isso confirma a direção que já estava no D39, emenda 2, item 1
(`PROTOCOLO_D39:196–201`, 11/12 11h46: "Cada banda substitui o BR-DWGD só pela regra do §4 … Até lá vale o B13"). A
**precipitação não** está na lista do item 3.3.

---

## 2. F-A1 a F-A9

| Id | Lado velho (aberto) | Lado novo (aberto) | Em vigor | O texto velho levaria a decisão diferente? | Veredito |
|---|---|---|---|---|---|
| **F-A1** B13 sem nota | `SAB_V2_DECISOES.md:181` (B13, 07/12): "precipitação, temperaturas …, umidade relativa e radiação das automáticas **permanecem como dado principal**"; `PROTOCOLO_D39:17–18`: "Até o D39 decidir, a regra do B13 continua valendo" | Emenda 5 `:391–395` (11/12 21h26); D39 e2 `:200–201` | **B13 continua em vigor até o B14.** Depois, grade própria se o D39 for aprovado; BR-DWGD é reserva. A emenda 5 **não supera** o B13: ela o mantém como regra provisória. | Em parte. Quem lê só o B13 conclui "BR-DWGD para sempre". Mas a linha seguinte da mesma tabela (B14, `:182`) já diz, desde 07/12, "se ainda piorar, fica o BR-DWGD", e o topo do arquivo (`:3`) traz a emenda 5. | ⚠️ Confere a falta de nota. A correção sugerida está **errada** ("superado pela emenda 5"). O certo é anotar: "vale até o B14; depois, grade própria (D39 e2 item 1; D38 e5 3.3), BR-DWGD só como reserva. A precipitação segue em aberto (F-A6)". Gravidade: **médio** (fica alto só se o B13 for lido sozinho, o que a leitura inicial do `CLAUDE.md:10–14` não faz). |
| **F-A2** T2 "decidido" | `SAB_V2_DECISOES.md:85` (A2: "**T2** (por bacia e ano)", na tabela "Correções que entram … (decididas)"); `CLAUDE.md:82` ("fica o T0"); `RESUMO_RESULTADOS.md:17–18` (T0 fica; T2 adotado) | D38 §6 `:155` e emenda 4 item 5 `:270–275` (T2m/T2λ); emenda 2 item c `:199–200` (veto do T4 no Brasil manda o período para tratamento individual); seção C do mesmo arquivo, `:200` ("tratamento individual (T2m, T2λ; D38 §6)") | D38 §1 com emendas 2 e 4: o T2 tal como está **não entra** nos períodos com veto; decidem T2m/T2λ na fase 2. | Sim. A A2 está no arquivo de leitura obrigatória e põe o T2 vetado como "decidido". A seção C do mesmo arquivo desmente, mas sem remissão. | ✅ **alto**, NOVO quanto à A2. Correção certa: nota datada na A2:85 apontando o veto e o caso da fase 2. CLAUDE.md:82 e RESUMO_RESULTADOS são de 30/11 e índice, não registro (ver F-A3). |
| **F-A3** RESUMO_RESULTADOS | `registro/RESUMO_RESULTADOS.md:1–3`: "gerado sozinho a cada 3 h … Cada linha é a seção 'Decisão' de um arquivo de resultado"; `:16` "**Entra o U0T no SAB_V2**" (D13 V4); `:13–14`, `:17`, `:20`, `:22`, `:31`, `:39` | A2 `:89` (U0b) e A3 `:91–93` (U0T fora) | A2/A3. O RESUMO é **índice de resultados por arquivo**, não registro de decisão. | Pouco provável: a leitura inicial (`CLAUDE.md:10–14`) não inclui o RESUMO. Mas ele lista resultados opostos lado a lado (`:17` T0 fica × `:18` T2 adotado) e o título "Decisão" engana. | ⚠️ Confere o conteúdo; gravidade **médio**, não alto. Correção certa: cabeçalho gerado dizendo "não é registro de decisão; ver SAB_V2_DECISOES", ou "superado por …" nas linhas com decisão posterior. |
| **F-A4** fonte de 2026 | D37 e3 `:174–175` ("BR-DWGD ('definitiva') > ERA5-Land calibrado > GFS"); B10 `SAB_V2_DECISOES:178`; C `:208` | D39 §6 `:140–148` ("troca pelo SAB-E … A troca segue a mesma lógica da emenda 3 …, agora sem depender do autor"); emenda 5 `:321–322` (calibração de 2026 contra o BR-DWGD "para decisão à parte") e `:394–395` (região × mês sobre o BR-DWGD "só para 2026 em diante, na parte que vem do ERA5-Land calibrado") | Hoje, D37 e3. O D39 §6 o substitui **só se** o D39 for aprovado; ele cita a mesma lógica, não a contradiz. O que falta é a **calibração do ano corrente**: a emenda 5 deixou isso aberto. | Sim, quanto ao degrau: histórico da grade própria e 2026 calibrado contra a climatologia do BR-DWGD deixam um degrau em 2025/2026, e nenhum registro diz qual referência calibra o ano corrente. "Lados opostos" é exagero: é sucessão condicional. | ⚠️ Confere a lacuna, não a contradição. **alto** (o responsável pede o ano corrente próprio). Correção certa: abrir a "referência do ano corrente" junto com a emenda própria da calibração de 2026 que a própria emenda 5 prometeu (`:317–318`), e anotar no D37 e3 que ele vira reserva se o D39 §6 valer. |
| **F-A5** vento na emenda 5 | `:418–419`: "A relação com os itens 3, 4 e 6 da emenda 4 (precipitação e velocidade do vento a 2 m sobre o BR-DWGD) continua decisão própria"; `:353` (vento §4.3 segue na fase 2) | `:391–392`: vento a 2 m entre as variáveis que "passam a vir da grade própria" | A **fonte** do vento no histórico é a grade própria se o D39 for aprovado, e o BR-DWGD se não for (`:393–394`). O item 6 da emenda 4 (`:276–278`, RHtests/HOMER nos degraus do vento **do BR-DWGD**) é o tratamento da reserva e fica sem decisão. | Não quanto à fonte: as duas frases cabem juntas (fonte condicional × tratamento da reserva). É **ambiguidade**, não contradição. O que fica de fato sem resposta: (i) o item 6 roda antes do B14 ou só se o D39 cair; (ii) os 3 degraus do vento aprovados no B3/§4.4 (`SAB_V2_DECISOES:171`, `D38:116–117`, "entram no SAB_V2") valem sobre o BR-DWGD, e com o vento da grade própria perdem o objeto. Item 7 da emenda 4 (`:280`) não tinha vento; a emenda 5 o acrescentou sem dizer. | ⚠️ Leitura parcialmente errada da frente F. Gravidade **médio**. Correção certa: emenda curta dizendo que o item 6 e os degraus do B3 valem só para a reserva BR-DWGD (ou para a homogeneização da própria grade, D39 §3 passo 2), e que o vento entrou no 3.3 além do item 7. |
| **F-A6** precipitação histórica | A2 `:79` (F2w "decidido", sem período); `T3Xr/working-notes.md:32` ("itens 3 … e 7 … viram reserva (D39 §5)") | D39 e2 item 1 `:196–201` (P na grade própria, pela regra do §4) e item 4 `:214–217` (relação com os itens 3 e 4 "fora do escopo … decisão própria"); emenda 5 `:418–419`; B4 `:172` (F2w no histórico pendente) | Duas vias **registradas como abertas de propósito**: D39 (grade própria) e D38 e4 item 3 (C0–C3 sobre o BR-DWGD). Nenhuma ordem decidida. | Sim, mas só pela A2:79 (que mostra o F2w como decidido sem dizer "2026") e pela nota T3Xr:32 (que afirmou "reserva" sem registro). O registro em vigor diz que está aberto. | ⚠️ Confere, mas é **decisão aberta declarada**, não contradição. Gravidade **médio**. Correção certa: anotar na A2:79 "2026 em diante; histórico em B4"; registrar a ordem C0–C3 × D39 antes de qualquer caso da fase 2 rodar. |
| **F-A7** previsão própria | `PLANO_SAB_V2.md:114` ("previsão por conjunto (GEFS) a abrir"); `PROTOCOLO.md:74–77` (GEFS fora do escopo); D37 `:100–102` (X7reg sobre a grade GFS; M2r/T2/U0b nos dias previstos); D39 e2 `:214` (previsão fora do escopo); `T3Xr:29` ("Previsão continua de modelo (GFS) com calibração própria") | Nenhum registro novo. `git grep` por "identidade própria", "previsão própria", "CRPS" no `origin/validacoes-2`: nada. | GFS calibrado pela matriz (V1) e D37 e1. | Sim: toda conversa nova repete "GFS calibrado". O pedido do responsável é de 12/12 00h30 (relatado), **depois** de fdd6bed4, então é lacuna nova e não contradição de texto. | ✅ **alto**. Correção certa: registrar o pedido e abrir protocolo de previsão fixado antes de ver dados (ver G-L1). |
| **F-A8** Rs Norte × 0,941 | A2 `:82` e `:84`; `CLAUDE.md:75`; `PLANO` | `SAB_VERSOES:247–259` (11/12 09h45: a V1.8 gravada não tem o × 0,941; λ = 0); `RESUMO_RESULTADOS:31` (D30) | A nota de 11/12: o × 0,941 não está no V1 e o Norte segue no §6 do D38. | Sim, para quem lê a A2. Já conhecido. A nota de 11/12 cita "SAB_V2_DECISOES.md l.62", mas hoje a linha é a 82 (deslocou). Se a ETo N × 0,928 (A2:84) foi feita com a Rs corrigida, ela também fica sob suspeita (não conferido). | ✅ Mesmo assunto do E-A4. Mantenho **médio**, como a 1ª rodada. JÁ CONHECIDO. |
| **F-A9** "O que é o SAB_V2" | `SAB_V2_DECISOES.md:44–47` ("histórico corrigido de 1961 até hoje … com todas as correções aprovadas", decisão de 30/11); `SAB_VERSOES:22` ("tudo da V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10") | Topo `:3`, `:16`, `:20` (D39 e2: fase 1 = 8 bandas da grade própria; D40 fase 2); emenda 5 | D39 e2 e emenda 5 (o D40 ainda é rascunho). | Sim. `:44` é o parágrafo de definição do arquivo de leitura obrigatória e descreve o V2 como o V1 corrigido. O `SAB_VERSOES:22` está desatualizado. É uma fonte provável da "informação batida". | ✅ **alto**. NOVO. Correção certa: nota na `:44` e no `SAB_VERSOES:22`: "desde 11/12: fase 1 = grade própria (D39, aprovação no B14), fase 2 = D40 (rascunho), BR-DWGD e ERA5-Land como reserva". |

---

## 3. G-F1: "ETr ≤ ETo" como limite físico

- **Onde está fixado (aberto):** `pesquisa/PLANO_SAB_V2.md:116–119` ("só limites físicos: … ET real ≤ ETo; transpiração ≤ ET
  real"); `SAB_V2_DECISOES.md:85` (A2: "≤ evapotranspiração de referência (2026)").
- **O que o código faz: trunca. Não é só aviso.**
  - `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py:771–776` (`finalizar`):
    `et_real_l = et_real.min(et_pot.unmask(et_real))` e `transp_l = transp.min(et_real_l)`.
  - Histórico: `entrega/base_07/originais_somente_registro/O0_motor_mestre_V1_0_SAB_V1_historico.py:220–222`, a mesma
    operação. Ali a ETo é a banda `ET` do **BR-DWGD** (`:182–183`) e a ETr é a `total_evaporation_sum` do **ERA5-Land**
    (`:185`): o corte compara duas fontes diferentes.
  - Previsão: o balde também trunca, `et_real = … .min(et_potencial)` (motor `:1246`).
  - Também: a ETr do ERA5-Land passa por `.max(0)` (`O0:185`; motor `:845`), o que zera o orvalho e a condensação (efeito menor).
- **Literatura (FAO-56, Allen et al. 1998, cap. 6, aberta em fao.org/3/X0490E/x0490e0a.htm):** "Kc … often 5–10% higher than
  the reference (where Kc = 1.0)", "even 15–20% greater for some tall crops such as maize, sorghum or sugar cane"; com solo
  molhado "Kc may exceed 1"; picos de evaporação do solo molhado chegam a "1.0–1.2". Logo ETr > ETo (grama) é físico. Na
  floresta úmida isso é ainda mais comum, porque a evaporação da água interceptada não está no Kc de cultura; **esse ponto
  não foi conferido em artigo aqui**. O próprio D40 já admite o problema (`PROTOCOLO_D40:182–184`: "o modelo … pode dar ETr
  maior que ETo em floresta, e precisa de decisão própria").
- **Efeito no déficit: a frente G erra aqui.** `def` é definido como `max(ETo − ETr, 0)` (`PADRAO_NOMES_SAB_V2.md:142`,
  como o `def` do TerraClimate). Com isso, `max(ETo − min(ETr, ETo), 0) = max(ETo − ETr, 0)`: **o corte não muda o `def`**.
  O `def ≥ 0` vem da definição, não do furo. O corte muda a **ETr** e a **transpiração** (T ≤ ETr truncada), e tudo o que
  usa a ETr: T2/balanço e a leitura do D1, que conta ETr > ETo como quebra (D37 emenda 6 item 4, citado em `D40:184`).
- **Veredito:** ✅ o furo existe, no texto e no código. A gravidade **alta** se sustenta para as bandas ETr e transpiração,
  porque o dado gravado no V1 está truncado e a A2 o leva ao V2. É JÁ CONHECIDO em parte (D40 §16, l.182–184; B17) e NOVO
  quanto ao código e ao PLANO. A correção da frente está quase certa: tirar a regra dos "limites físicos" do PLANO e
  decidir antes de rodar. O teto alternativo deve citar uma regra da literatura: Kc_max da FAO-56 (eq. 72; não conferi os
  números da eq. aqui), ou energia disponível. A afirmação sobre o `def` deve ser retirada.

---

## 4. G-L1 a G-L7 (lacunas altas)

| Id | Evidência citada | Conferido agora | Alto se sustenta? | Veredito |
|---|---|---|---|---|
| **G-L1** previsão sem protocolo, conjunto, verificação probabilística ou benchmark | D39 `:214`; `PLANO:114`; `PROTOCOLO.md:74–77`; matriz `03_matriz_gfs_v2_1.py:2, 19–21, 90–99`; D8 `origin/main:…D8…:38–45`; D37 `:214–217` | ✅ tudo confere. A matriz é "GFS v16 x BR-DWGD", rodadas de 2021-03-23 a 2025-12-31. O D37 e4 item 8 mede só viés, MAE, RMSE, r, ETS e ganho sobre a climatologia SAB 1991–2020 e a persistência. Não há CRPS, confiabilidade nem GFS bruto/ECMWF/GEFS. A data do GFS v17 não foi conferida. | Sim. Sem isso não dá para dizer "própria" nem "melhor" na previsão, que é justamente o que o responsável pediu. | ✅ **alto**. Mesmo assunto do F-A7 (contar uma vez); NOVO quanto ao método e ao benchmark. |
| **G-L2** nenhum benchmark de mercado fixado | D39 `:121, 123–128` (só o BR-DWGD); D40 `:185–190` (GLEAM, SMAP L4, MOD16, GLDAS, MERRA-2 excluídos); D23 `:27–50` (descritivo) | ✅ Ressalva: o D39 e1 (`:172–184`) admite satélite como **concorrente** de interpolação, não como benchmark. O D23 só tem decisão "descritiva" e reconhece que 1961–2025 está dentro da amostra. | Sim, **se** "é melhor com tudo [que] já temos no mercado" quer dizer "melhor que o mercado". Se quer dizer "feito com o mercado", cai para médio. A frente G já registrou a ambiguidade. | ✅ **alto (condicional)**. NOVO. Correção certa: fixar, antes de rodar, uma comparação por variável em rede guardada conferida contra as listas de estações dos próprios produtos. |
| **G-L3** ano corrente sem caminho próprio | motor `:169, :792–873`; e5 `:321–322`; D40 `:118`; B10 `:178`; `BASES.md:14–15, 22–23` | ✅ Números do D23 em 2026: P diária r 0,42 (SAB) × 0,45 (CHIRPS) e 0,45 × 0,46 (ERA5); mensal 0,83 × 0,93 (CHIRPS). Tmax 2026: 0,93 × 0,90 (`:61`). Ressalvas: amostra pequena em 2026 (19.642 dias-estação; 322 estação-meses no CHIRPS mensal) e versão do SAB da época do D23 (não conferida; provavelmente V1.7). | Sim: o ano corrente é ERA5-Land calibrado pela climatologia do BR-DWGD; nada nele é próprio, e o D23 mostra que não é melhor na precipitação. | ✅ **alto**. Junta com F-A4 (contar uma vez). |
| **G-L4** fase 2 só rascunho; 8 bandas ERA5-Land | motor `:845–851` (ETr, T, Ts brutos; banda trocada da transpiração anotada); D39 e2 `:202–208`; D40 `:168–170` (transpiração sem referência independente), `:178–181` | ✅ | Sim, para "próprio" nas 8 bandas de solo e água. "3 de 8 sem verdade para dizer 'melhor'": transpiração e temperatura do solo confirmadas; a terceira não está nomeada no texto da frente. | ✅ **alto** (médio na leitura (c) da frente G). Parte JÁ CONHECIDA (F-M10). |
| **G-L5** verdade do ar depende de downloads bloqueados | e5 `:407–414`, `:486–489` | ✅ | Não totalmente. O desenho da emenda 5 já prevê a falta: decide a validação cruzada com o aviso "sem verdade independente" (`:407–409`). Nos pontos de validação cruzada o BR-DWGD está dentro da amostra e leva vantagem (`:402–403`), então uma vitória da grade própria ali é conservadora. A falta impede "melhor em verdade independente", não "melhor que o BR-DWGD". | ⚠️ **médio**. Registrado na própria emenda (JÁ CONHECIDO, F-M2). |
| **G-L6** precipitação histórica: via própria não decidida | D39 `:151–152`, `:130–138` | ✅ as linhas. Mas a via própria **está registrada** (D39 e2 item 1, `:196–201`); o que está aberto é a ordem com o C0–C3 (F-A6) e a própria aprovação do D39 (B14). | Em parte. A rede menor (≈ 9 mil × 15.116 do autor) e o §5 devolvendo ao BR-DWGD onde piorar são riscos reais de a P ficar parcialmente de terceiros. | ⚠️ **médio**, mesmo assunto do F-A6 (não contar duas vezes). |
| **G-L7** previsão de solo e água sem modelo próprio; Ts e Tsup sem previsão | motor `:1230–1257` (balde SCS-CN, CN 60 + 35 × saturação), `:1258–1259` (Ts e Tsup mascaradas); D40 sem "previs" (`grep`) | ✅ | Sim, para "previsão própria" nessas bandas. | ✅ **alto**. NOVO. Liga com G-F2 (correções treinadas no ERA5-Land aplicadas ao balde, D37 `:100–102`). |

---

## 5. G-L16: recorde de precipitação

- **O rascunho** (`origin/validacoes-2:pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md`) usa **os dois**, em lugares diferentes:
  `:30` "Recorde mundial de precipitação em 24 h: 1.825 mm (OMM, conferido); 1.828,8 mm fica 'a conferir'"; `:123` "< 0 mm
  ou > 1.828,8 mm … reprova: recorde mundial, [literatura, a conferir]". A frente G cita ":18–43"; a linha exata é a 30.
- **Durre et al. 2010** (PDF aberto em ncei.noaa.gov/pub/data/ghcn/daily/papers/durre-menne-etal2010.pdf, tabela 1, "world
  record exceedance check"): PRCP < 0 ou > **1828,8 mm** (= 72 polegadas). Na mesma tabela: temperatura < −89,4 °C ou
  > 57,7 °C; neve > 1925 mm; altura de neve > 11.460 mm.
- **OMM** (tabela de recordes de 25/07/2025, public.wmo.int): maior precipitação em 24 h = **1.825 mm**, Foc-Foc, La Réunion,
  7–8/01/1966.
- **Qual está certo para quê:** os dois estão certos. 1.825 mm é o **recorde medido** (OMM). 1.828,8 mm é o **limite do teste
  de QC** de Durre et al., arredondado para 72 polegadas, um pouco acima do recorde. Para um limiar de reprovação citado como
  "Durre et al. 2010", o número é 1.828,8 mm. Se o texto disser "recorde mundial (OMM)", é 1.825 mm. A correção certa é usar
  **um só** número, com a fonte certa, nas linhas 30 e 123 (por exemplo, "> 1.828,8 mm, limite de Durre et al. 2010, logo
  acima do recorde da OMM de 1.825 mm"), e trocar "a conferir" por conferido.
- **Veredito:** ✅ (o valor do artigo é 1.828,8 mm). Gravidade **baixo**. NOVO quanto à inconsistência interna do rascunho.

---

## 6. Os 11 pontos da revisão das conferências × emenda 5 (texto) × código em fdd6bed4

Pontos de `REVISAO_CONFERENCIAS.md` §3 (cópia em `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md`). Código: `git log` e
`git diff 6aea905 origin/validacoes-2` mostram que **nenhum** dos arquivos de conferência mudou desde a revisão
(d38.py, d37_aprovacao.py, d37_u.py, d37_m1.py, d39_evaonline.py, d35_tratamentos.py, m7reg_sim.py, d29_incerteza.py,
acerto_previsao.py, conferir_gravacao_v18.py). Só mudaram v18_diario.py e v19r.py (92d4c23, ponto 4) e fila.py (4cadc24, só a
tarefa `d39_teste_bandas`). A emenda 5 é "só protocolo e registro" (commit; `:318–319`).

| # | Ponto | Emenda 5 trata no TEXTO? | CÓDIGO em fdd6bed4 |
|---|---|---|---|
| 1 | D38 decide com quadros que não deviam; estações do ano como grupos | ✅ §1 (`:338–358`): lista fixa; U2b, U1/U2 antigos e T5b fora; 25 estações do ano viram aviso; B5 continua | ❌ `d38.py` ainda lê `glob(…'resultados_d37', '*_quadro.csv')` (`ler_quadros`, l.~129–131), sem lista fixa. `NAO_INFERIORIDADE.md` de 11/12 ainda mostra os 38 casos, sem nota |
| 2 | RESUMO_SAB_V2 velho e incompleto | ❌ fora (`:320–321`, "não tocam a fase 2") | ❌ `d37_aprovacao.py` sem mudança |
| 3 | P1 confere na metade da escolha | ✅ §2.1 (`:362–366`): "conferência já vista"; lista SHA-256 das nunca usadas | ❌ |
| 4 | V1.9 diária confere contra a própria origem | ❌ fora da emenda | ⚠️ corrigido em boa parte em 92d4c23 (`v18_diario.py`, V19RD); falta o recálculo independente (B18) |
| 5 | Umidade do solo pelo mesmo SMAP L3 | ✅ §4 (`:424–433`): blocos de 2° com semente 20261212; Cemaden no semiárido; cache com versão | ❌ `d37_u.py` sem mudança (cache por mês e lote sem versão, l.~155–160) |
| 6 | ETr T1/T2/T3 no mesmo P − Q | ✅ §5 (`:437–443`): ressalvas, sensibilidade com a P do V2, contagem dos anos retirados | ❌ |
| 7 | M7reg sem teste contra vazão | ✅ §6 (`:447–453`): CAMELS-BR em todas as regiões; `M7REG_SIM` não decide | ❌ `m7reg_sim.py` sem mudança |
| 8 | Automáticas do INMET como independentes do BR-DWGD | ✅ §3 (`:378–420`): M1 vira "dentro da amostra"; ar decidido em redes fora do BR-DWGD; §3.4 manda corrigir o cabeçalho do `d39_evaonline.py` | ❌ `d39_evaonline.py:3` ainda diz "independente" |
| 9 | P2A com todos os postos; P2 2026 com postos do D5 | ✅ §2.2 e §2.3 (`:367–374`) | ❌ |
| 10 | Casos que somem em silêncio | ✅ §7 (`:457–461`): contagens; Holm da fase 2 com p = 1 para estrato sem dado | ❌ `d38.py` ainda descarta linhas com n = 0 (`if not (n > 0) … continue`); o §1 publicado não muda, por regra |
| 11 | Menores (D29, LOCAL 1.000 × 2.000 sorteios, ACERTO) | ❌ fora | ❌ |

Resumo: **a emenda 5 trata no texto os pontos 1, 3, 5, 6, 7, 8, 9 e 10** (8 de 11), como ela mesma diz em `:320`. **O código
não mudou para nenhum deles.** O único com código novo é o ponto 4, por outro commit (92d4c23) e só em parte. A emenda diz
que o código será feito antes de cada parte da fase 2, com "pode" e teste sintético (`:318–319`). Hoje o `d38_quadro` ainda
leria todos os `*_quadro.csv` se fosse rodado de novo. Fora da lista dos 11, mas na mesma revisão: a fila ainda dispara
análises do D37 só com `depois_de`, sem `depois_de_ok` (por exemplo, `d37_p2` em `fila.py:629–630`; D-01 da 1ª rodada). Não
foi tratado.

---

## 7. Tabela final

| Achado | Veredito | Gravidade final | Novo ou já conhecido | Correção certa? |
|---|---|---|---|---|
| F-A1 B13 sem nota | ⚠️ (o B13 **continua em vigor** até o B14, pela própria emenda 5) | médio | NOVO | ❌ "superado" está errado; anotar "vale até o B14; depois, grade própria; P em aberto" |
| F-A2 T2 "decidido" na A2 | ✅ | alto | NOVO (A2); RESUMO_SAB_V2 = ponto 2 da revisão | ✅ |
| F-A3 RESUMO_RESULTADOS | ⚠️ (é índice, fora da leitura inicial) | médio | NOVO | ✅ (cabeçalho "não é registro de decisão") |
| F-A4 fonte do ano corrente | ⚠️ (lacuna real; "lados opostos" é exagero: o D39 §6 sucede o D37 e3 se aprovado) | alto | NOVO (junta com G-L3) | ⚠️ falta incluir a calibração de 2026 que a emenda 5 adiou |
| F-A5 vento na emenda 5 | ⚠️ (ambiguidade, não contradição; o ponto real é o item 6 e o B3/§4.4 perdendo o objeto) | médio | NOVO | ⚠️ trocar por "item 6 e B3 só na reserva BR-DWGD; vento entrou além do item 7" |
| F-A6 P histórica em duas vias | ⚠️ (aberta de propósito no D39 e2 item 4 e na e5 `:418–419`) | médio | NOVO (A2:79 e nota T3Xr) | ✅ |
| F-A7 previsão própria sem registro | ✅ | alto | NOVO (o pedido é posterior a fdd6bed4) | ✅ |
| F-A8 Rs Norte × 0,941 | ✅ | médio | JÁ CONHECIDO (E-A4) | ✅ (+ conferir se a ETo N/NE dependia dele) |
| F-A9 definição do SAB_V2 velha | ✅ | alto | NOVO | ✅ |
| G-F1 ETr ≤ ETo como limite físico | ✅ furo; código **trunca** (`min`), no histórico com ETo do BR-DWGD e ETr do ERA5-Land | alto (ETr e transpiração) | NOVO (código e PLANO); em parte conhecido (D40 `:182–184`, B17) | ⚠️ retirar "afeta o `def`": `def = max(ETo−ETr,0)` não muda com o corte |
| G-L1 previsão sem método nem benchmark | ✅ | alto | parte F-A7; NOVO no método | ✅ |
| G-L2 sem benchmark de mercado | ✅ | alto (se "melhor que o mercado") | NOVO | ✅ |
| G-L3 ano corrente sem caminho próprio | ✅ (números do D23 conferidos; amostra pequena) | alto | parte F-A4; NOVO no desempenho | ✅ |
| G-L4 fase 2 só rascunho | ✅ | alto | parte F-M10 | ✅ |
| G-L5 verdade do ar bloqueada | ⚠️ (a validação cruzada conservadora já está no desenho) | médio | JÁ CONHECIDO (F-M2; a própria e5) | ✅ |
| G-L6 P histórica | ⚠️ (a via própria está registrada; aberta é a ordem) | médio | JÁ CONHECIDO (= F-A6) | ✅ |
| G-L7 previsão de solo e água | ✅ | alto | NOVO | ✅ |
| G-L16 1.828,8 × 1.825 mm | ✅ (Durre = 1.828,8 mm, limite de QC; OMM = 1.825 mm, recorde medido); o rascunho usa os dois (`:30` e `:123`) | baixo | NOVO | ✅ (usar um número, com a fonte certa) |
| Autorização "Pode registrar com (c)" 11/12 21h26 | ⚠️ coerente em 4 registros; fonte primária não aberta | — | — | — |

**Contagem depois da revisão:** dos 9 F-A, ficam altos F-A2, F-A4, F-A7 e F-A9 (4); caem para médio F-A1, F-A3, F-A5, F-A6
e F-A8 (5). Do lado G, ficam altos G-F1, G-L1, G-L2 (condicional), G-L3, G-L4 e G-L7 (6); caem para médio G-L5 e G-L6. Sem
contar em dobro (F-A7 = G-L1 na falta de protocolo; F-A4 = G-L3; F-A6 = G-L6), sobram **8 altos distintos**: T2 na A2;
ano corrente; previsão própria (protocolo e método); definição do V2; ETr ≤ ETo; benchmark de mercado; fase 2 em rascunho;
previsão de solo e água.

---

## 8. Conferência das fontes

| Citação | Conferida |
|---|---|
| `origin/validacoes-2:pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:116–117, 155, 160, 199–200, 248–285, 311, 314–489` (em especial :316–322, :338–358, :353, :362–374, :378–420, :391–395, :402–410, :418–419, :424–461, :465–481, :486–489) | ✅ |
| `origin/validacoes-2:registro/SAB_V2_DECISOES.md:3, 16, 20, 44–47, 51–89, 91–93, 126–130, 169–185, 200–208` | ✅ |
| `git show fdd6bed4` (mensagem, diff de SAB_V2_DECISOES, CONTINUAR_AQUI, AUDITORIA_PROJETO) | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:17–18, 28–29, 96–155, 170–188, 190–235` | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:94–124, 160–200`; grep "previs" (sem ocorrência de previsão) | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:96–107, 168–189, 207–208, 210–217` | ✅ |
| `origin/validacoes-2:pesquisa/PLANO_SAB_V2.md:108–122` | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO.md:72–77` | ✅ |
| `origin/validacoes-2:CLAUDE.md:8–16, 70–93` | ✅ |
| `origin/validacoes-2:registro/RESUMO_RESULTADOS.md:1–40` | ✅ |
| `origin/validacoes-2:registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:18–23, 245–259` | ✅ |
| `origin/validacoes-2:registro/PADRAO_NOMES_SAB_V2.md:49, 53, 69–70, 138, 142, 160–163` | ✅ |
| `origin/validacoes-2:pesquisa/resultados_d23/BASES.md:1–30, 55–65, 118–126`; `PROTOCOLO_D23…:27–50` | ✅ |
| `origin/validacoes-2:pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md:13, 21, 30, 45, 123, 142, 160, 188` | ✅ |
| `origin/validacoes-2:pesquisa/sab_v2/d38.py` (`ler_quadros`, glob `*_quadro.csv`, descarte n = 0) | ✅ |
| `origin/validacoes-2:pesquisa/sab_v2/d39_evaonline.py:1–4` ("independente") | ✅ |
| `origin/validacoes-2:pesquisa/sab_v2/d37_u.py:~155–160` (cache sem versão) | ✅ |
| `origin/validacoes-2:rotinas/conferencia/fila.py:613–650` (d37_* com `depois_de`, sem `depois_de_ok`) e diff 6aea905 → origin | ✅ |
| `git log`/`git diff --stat 6aea905 origin/validacoes-2` dos arquivos de conferência | ✅ |
| `git ls-tree origin/validacoes-2 pesquisa/resultados_d37/` (9 `*_quadro.csv`) | ✅ |
| `entrega/base_07/originais_somente_registro/O0_motor_mestre_V1_0_SAB_V1_historico.py:115, 180–224` | ✅ |
| `entrega/base_07/03_matriz_gfs_v2_1.py:1–3, 17–21, 88–100` | ✅ |
| `origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:36–46` | ✅ |
| `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py:760–782, 843–852, 1228–1260` | ✅ |
| `.task-notes/…G2KB8…/working-notes.md` (inteiro); `.task-notes/…T3Xr…/working-notes.md:20–40` | ✅ |
| `sab_v2_preparo/REVISAO_CONFERENCIAS.md` (inteiro); `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md:1–5` | ✅ |
| Frase do responsável "Pode registrar com (c)" na linha do tempo do projeto | ❌ não aberta (ferramentas vetadas); só nos registros |
| Durre et al. 2010, JAMC 49:1615, tabela 1 (PRCP > 1828,8 mm) — PDF em ncei.noaa.gov/pub/data/ghcn/daily/papers/durre-menne-etal2010.pdf | ✅ |
| OMM, tabela de recordes de 25/07/2025: 1.825 mm em 24 h, Foc-Foc, 7–8/01/1966 — public.wmo.int/sites/default/files/2025-07/Table_Records_25Jul2025.pdf | ✅ |
| Allen et al. 1998, FAO-56, cap. 6 (Kc 5–10% e 15–20% acima da referência; Kc > 1 com solo molhado; picos 1,0–1,2) — fao.org/3/X0490E/x0490e0a.htm | ✅ |
| FAO-56 eq. 72 (Kc_max 1,05–1,30) | ❌ não aberta |
| Interceptação em floresta úmida com ETr > ETo (artigo específico) | ❌ não conferido |
| Zeri et al., Mendeley Data doi 10.17632/xrk5rfcpvg.2: CC BY 4.0, 360 estações, ago/2015–abr/2019, 0,1 e 0,2 m — data.mendeley.com/datasets/xrk5rfcpvg/2 | ✅ |
| Dorigo et al. 2021 (ISMN sem rede no Brasil) | ❌ não reaberto nesta rodada |
| Data da troca GFS v16 → v17 | ❌ não conferida |
