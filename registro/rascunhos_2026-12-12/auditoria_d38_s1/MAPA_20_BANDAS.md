# Mapa das 20 bandas do SAB_V2: de onde vem cada uma e qual teste decide (auditoria só de leitura)

Feito em 12/12/2026, sobre o ramo `validacoes-2` no commit `1097302` (12/12/2026 04:36 UTC). Nada foi alterado no
repositório, na fila nem no Earth Engine. Nomes das bandas: `registro/PADRAO_NOMES_SAB_V2.md` (tabela das 20 variáveis,
linhas 36–55). Horários da fila em Brasília (são os do `fila_estado`; o commit do mesmo resultado sai 3 h depois em UTC).

## Como ler

- **Fonte V1 → candidato V2:** o que o SAB_V1 entrega hoje e o que o SAB_V2 propõe.
- **Teste que decide:** o teste que, pelo texto registrado hoje, decide a banda naquele período.
- **Já rodou?:** arquivo e linha do resultado. Data do resultado pelo `fila_estado` e pelo LOG.
- **Classe/estado:** a classe que o teste deu, quando rodou.
- **SEM TESTE QUE DECIDA:** nenhum teste registrado decide aquela banda × período, porque não há candidato fixado ou
  porque falta o teste fora da amostra.
- **SEM VERDADE:** o próprio protocolo diz que não há referência.
- **Unidades:** o D38 §1 usa como métrica principal da precipitação, do escoamento e da evapotranspiração real o
  |viés| relativo (%, mediana por posto, bacia ou estação). O valor em mm dessas linhas não está no
  `nao_inferioridade.csv`; está nos arquivos do D37 de cada teste. A diferença do |viés| % é dada em pontos.

**Abreviações dos arquivos**

| Sigla | Arquivo |
|---|---|
| NI | `pesquisa/resultados_d38/nao_inferioridade.csv` (D38 §1, quadro final). Rodou em 11/12 03:16: `rotinas/conferencia/fila_estado_d38_quadro_final_d39_evaonline.json`, tarefa `d38_quadro_final` = ok; `rotinas/conferencia/logs/d38_quadro_final.txt:5` ("77 testes × período"). O número após NI é a linha do csv; a linha 1 é o cabeçalho. |
| P37 | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` |
| P38 | `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` |
| P39 | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` |
| P40 | `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md` (rascunho; "Nada roda", linha 3) |
| R37 | `pesquisa/resultados_d37/` |
| DEC | `registro/SAB_V2_DECISOES.md` |
| FALTA | `registro/FALTA_SAB_V2.md` |
| PAD | `registro/PADRAO_NOMES_SAB_V2.md` |

**Estado geral (vale para todas as linhas):**
- A **decisão em vigor** é esperar tudo e decidir de uma vez (DEC:126–129). Nenhuma decisão do quadro B e nenhuma fase 2
  do D38 foram tomadas.
- A **fase 2 do D38** (emendas 4 e 5) não rodou em nenhuma parte. Não há tarefa dela em nenhum `fila_estado_*.json`.
- O **D39** não rodou: só `d39_evaonline` (ok, 11/12 03:16) e `d39_cota_ee` (ok, 11/12 16:11), que não decidem banda.
  A emenda 3 do D39 é rascunho (`pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md`).
- O **D40** é rascunho e nada roda (P40:3).
- **Testes que só valem com o SAB_V2 montado:** o D1 no V2, o D26 e o D28 no V2 e o D38 §4.1 (homogeneidade das 12 bandas
  sem estação, P38:96). Nenhum rodou. O §4.1 não tem emenda com as séries de cada família (P38:118) e a emenda 4 não o
  inclui (P38:234).

## Tabela

| Banda | Período | Fonte V1 → candidato V2 | Teste que decide | Já rodou? (arquivo:linha) | Classe/estado | Observação |
|---|---|---|---|---|---|---|
| 1 precipitação | 1961–1980 | BR-DWGD (P37:11) → testado no D37: C3 = F2w + X7reg (P37:20). Fase 2: C0 atual, C1 só X7reg, C2 só F2w, C3 (P38:248–263). Concorre a grade própria do D39 (P39:196) | D38 §1 (P2) → caso anual da fase 2 (P38:351) → D38 fase 2, emenda 4 item 3 e emenda 5 item 3.2 (P38:382) | §1: sim, NI:48. Fase 2: não | §1: tratar individualmente. \|viés\| 5,232 → 5,587 % (+0,355 ponto; IC +0,204 a +0,511; Holm 0,011) = neutro_pior; Brasil com veto no erro do R95p e no ETS ≥ 20 mm | A relação D38 × D39 na precipitação é "decisão própria" (P39:214; P38:418). Teste final nos postos da ANA não usados pelo P2. A lista de postos do BR-DWGD não abriu (403) → aviso "pode estar no BR-DWGD" (P38:382–385) |
| 1 precipitação | 1981–2000 | igual | igual | §1: NI:53. Fase 2: não | §1: tratar individualmente. 5,167 → 5,327 % (+0,161 ponto; IC +0,054 a +0,297; Holm 0,066); veto no Brasil no R95p e no ETS ≥ 10 e ≥ 20 mm | igual |
| 1 precipitação | 2001–2025 | igual | igual; as automáticas saem do teste final (P38:382) | §1: NI:58. Fase 2: não | §1: tratar individualmente. 5,418 → 5,574 % (+0,156 ponto; IC −0,018 a +0,282; Holm 0,810); veto no Brasil no R95p e no ETS ≥ 20 mm | Em 1961–2025 junto: NI:68, 4,916 → 5,169 % (+0,253 ponto). O P2A, média dos postos no pixel (NI:39), também dá tratar individualmente |
| 1 precipitação | 2000–2025 (automáticas) | o P1 mede a F2w sobre a **base ERA5-Land calibrada**, não sobre o BR-DWGD (P37:33) | O P1 decide só a base ERA5-Land, ou seja 2026 e a previsão (P37:64–65). Para o histórico decide o P2 (linhas acima) | sim: NI:19 (2000–2012), NI:24 (2013–2025), NI:34 (2000–2026). M1 como leitura: R37/M1.md:3021–3022 | 2000–2012: 10,730 → 9,217 % (−1,512 ponto; IC −2,997 a −0,473; Holm 0,088) = não inferior. 2013–2025: 9,371 → 8,404 % (−0,966 ponto; Holm 0,580) = não inferior, com veto no Norte (NSE). 2000–2026: 9,703 → 8,166 % (−1,537 ponto; Holm 0,044) = melhora, com veto no Sul (erro do R95p). O responsável aceitou ("Pode valer o d38", DEC:103) | As automáticas do D35 são "conferência já vista" (P38:362) e estão dentro do BR-DWGD (P38:382). Não servem de teste final do histórico |
| 1 precipitação | 2026 | V1.8 até 23/11 e V1.7 depois (P37:14); a V1.9 revista está no SAB_SIM, sem gravar → V1.8 + F2w + X7reg (P37:20) | D38 §1 (P1, P2, P2A de 2026); releitura com 2026 inteiro, sem os postos do D5, e colocação tripla no Sul (P38:265–268; emenda 5 item 2.3); depois o T-troca, quando o BR-DWGD publicar 2026 (P37:178–186) | §1: NI:29 (P1), NI:63 (P2), NI:43 (P2A). Releitura: não | P1: 15,118 → 14,956 % (−0,162 ponto; IC −2,700 a +0,939; Holm 1,000) = não inferior, executar com aviso. P2: 18,457 → 17,381 % (−1,075 ponto; Holm 0,110) = não inferior, com vetos (NSE) no Centro-Oeste, no Norte e no muito úmido. P2A: "pequeno" → caso anual da fase 2 (P38:351) | A releitura espera 2026 fechado: refeita em janeiro de 2027 (P37:437–440). Nos extremos do Sul a fusão não entra (DEC:103) |
| 1 precipitação | previsão 15 dias | GFS (CLAUDE.md:24) → X7reg sobre o GFS, sem F2w (P37:100–102) | F1 (P37:86), com ≥ 30 emissões (P37:104) | coleta: 4 emissões, de 08 a 11/12 (`rotinas/resultados/previsao_v2/COLETA.md:7–10`). F1: não | coleta em andamento | ≥ 30 emissões por volta de 06/01/2027 (DEC:206) |
| 2 precipitação não escoada (P − Qs), na exportação | 1961–1980 / 1981–2000 / 2001–2025 | P do BR-DWGD − Qs do ERA5-Land × fator SMAP (PAD:37, PAD:60) → P (C0–C3 ou D39) − Qs (M2r/M7reg dividido pela S1, com E3) | D1, só a regra física (P37:147, P37:267); o valor herda P e Qs | D1 rodou só sobre o SAB_V1 (ok 07/12 03:43): R37/D1.md:9 | **SEM TESTE QUE DECIDA** (só regra física). No V1, Qs > P em 16,68 % / 18,34 % / 13,95 % dos pixel-dias | Contra qual P vale a E3 quando P vier da grade própria e Qs do ERA5-Land: decisão própria pendente (P39:214–217; P40:317). D1 no V2: não rodou (o V2 não existe) |
| 2 precipitação não escoada | 2026 | V1.8 com E3 (`registro/PLANO_GRAVACAO_V18.md:82`) → idem V2 | D1 | R37/D1.md:9 | V1: 958 pixel-dias (0,0041 %) | herda P e Qs |
| 2 precipitação não escoada | previsão | GFS → idem | — | — | **SEM VERDADE** (P37:289: "—") | — |
| 3 escoamento superficial | 1961–1980 / 1981–2000 | ERA5-Land × fator SMAP (`pesquisa/PLANO_SAB_V2.md:39`) → total M2r/M7reg dividido pela S1 (B5), com E3 | total: D38 §1 (B2, B3); divisão: nenhum teste | total: NI:12, NI:4. Divisão: não | Divisão: **SEM VERDADE** (P37:284: "—"); 1981–2000 são os anos do ajuste da S1 (P37:264) | A divisão S1 vem do B5, que só testou 2001–2018 |
| 3 escoamento superficial | 2001–2025 | igual | B5 (divisão), que continua decidindo (P38:344); total pelo B3 e B1 | sim: NI:2 e NI:3; R37/B5.md:5 (rodou 07/12 13:37) | atual → S0: executar onde não há veto (vetos: Centro-Oeste (r), subúmido úmido (r)). S0 → S1: \|viés\| 73,437 → 18,912 % (−54,525 pontos; Holm 0,011) = melhora → executar. "Divisão escolhida: S1" | Só 2001–2018 (bacias dos grupos 5–9). **2019–2025: SEM TESTE QUE DECIDA a divisão.** A regra da divisão (B8) ainda não foi aprovada (DEC:176) |
| 3 escoamento superficial | 2026 | V1.8 com E3 → igual | total: B4; divisão: nenhum teste | NI:6 (total) | Divisão: **SEM VERDADE** (P37:284) | — |
| 3 escoamento superficial | previsão | GFS → M2r/M7reg aplicado aos dias previstos (P37:101) | — | — | **SEM VERDADE** (P37:284) | — |
| 4 escoamento subsuperficial | 1961–1980 / 1981–2000 | ERA5-Land × fator SMAP; o gravado é ~9 % do ERA5-Land (`pesquisa/PLANO_SAB_V2.md:40`) → total dividido pela S1 | como na banda 3 | como na banda 3 | Divisão: **SEM VERDADE** (P37:284) | — |
| 4 escoamento subsuperficial | 2001–2025 | igual | B5 | R37/B5.md:11–13 | Conjunto do Brasil, 2001–2018: escoamento de base observado 28,4 mm mês⁻¹. Atual 5,7 mm mês⁻¹ (−22,7 mm mês⁻¹; −80,1 %); S1 27,6 mm mês⁻¹ (−0,8 mm mês⁻¹; −2,9 %) | 2019–2025: SEM TESTE QUE DECIDA a divisão |
| 4 escoamento subsuperficial | 2026 / previsão | V1.8 com R2 → igual | — | — | **SEM VERDADE** (P37:284) | — |
| 5 escoamento total (no painel; no CSV, se entrar) | 1961–1980 | ERA5-Land × fator SMAP → M2r nas bacias; M7reg na grade (P37:21) | D38 §1, B2 1961–1979 (M2r nas bacias). O M7reg na grade é decidido pela fase 2, emenda 5 item 6 (P38:447–453) | §1: NI:12. Fase 2: não | §1: executar. 42,022 → 15,268 % (−26,755 pontos; IC −31,570 a −22,247; Holm 0,011) = melhora | O M7reg nunca foi medido contra a vazão (P38:447). Nordeste e semiárido: emenda 4 item 9 (P38:291), não rodou |
| 5 escoamento total | 1981–2000 | igual | B3 + fase 2 (M7reg) | NI:4 | executar. 35,950 → 13,501 % (−22,450 pontos; Holm 0,011) = melhora | igual |
| 5 escoamento total | 2001–2025 | igual | B3 (2001–2018) e B1 (2019–2025) + fase 2 (M7reg) | NI:5, NI:11 | B3: 42,344 → 15,003 % (−27,341 pontos; Holm 0,011). B1: 43,827 → 17,288 % (−26,539 pontos; Holm 0,011). Os dois = melhora → executar | Para o M7reg, as bacias do B1 são do treino → leitura "dentro da amostra" (P38:450–452) |
| 5 escoamento total | 2026 | V1.8 (E3 + R2) → M7reg | B4 | NI:6; M7reg no SAB_SIM: `pesquisa/resultados_sab_v2/M7REG_SIM.md` (`m7reg_relatorio` ok, 10/12 23:47) | B4: 35,855 → 25,806 % (−10,050 pontos; IC −18,937 a −3,715; Holm 0,024) = melhora. M7REG_SIM: Sudeste 27,1 → 25,8 mm mês⁻¹ (−4,8 %), Sul 87,6 → 84,5 mm mês⁻¹ (−3,6 %) | O M7REG_SIM é só leitura e não decide (P38:453) |
| 5 escoamento total | previsão | GFS → M2r aplicado (P37:101) | F2 (P37:87) | coleta 4 de 30 | coleta em andamento | — |
| 6 temperatura máxima do ar | 1961–1980 / 1981–2000 / 2001–2025 | BR-DWGD → grade própria do D39, fase 1 (P38:391–395; P39:196) | D39 §4 com o D38 §1, contra redes independentes do BR-DWGD (aeroportos NOAA ISD/GSOD) (P38:398–402). Antes das séries dos aeroportos: validação cruzada, com aviso "sem verdade independente" (P38:407–409) | não: o D39 não foi aprovado (B14, DEC:182). ISD/GSOD deram 403 nesta rede (P38:411) | não rodou | Até o D39 ser aprovado vale o B13. Se não for aprovado, fica o BR-DWGD, sem correção, com aviso (P38:393–395). Leitura não independente: O1/D23 (R37/LOCAL.md:355). Nos anos antigos, onde não há aeroporto, na prática fica **sem verdade independente** |
| 6 temperatura máxima do ar | 2000–2025 (automáticas) | BR-DWGD | nenhum: o M1 passa a ser leitura "dentro da amostra" (P38:386–390) | sim, M1 ok em 08/12 09:41: R37/M1.md:2986–2987 | viés mediano 2000–2012: +0,022 °C (IC −0,001 a +0,040 °C; Holm 1,000). 2013–2025: +0,010 °C (Holm 1,000) | não decide |
| 6 temperatura máxima do ar | 2026 | ERA5-Land calibrado, V1.8/V1.7 → igual + correção por região × mês onde o M1 mostrar viés fora da margem (P38:280–285), agora só de 2026 em diante (P38:394–395); EQM no motor (§5; B7, DEC:175) | D38 fase 2: emenda 4 item 7 e §5 | não | M1 2026 (leitura): +0,145 °C (IC +0,072 a +0,207 °C; Holm 0,045), R37/M1.md:2988 | **Lacuna:** a emenda 5 item 3.3 torna o M1 de 2000–2026 leitura e não diz qual verdade decide 2026. Não há margem em °C: o §1.2 fixa \|viés\| em pontos % (P38:54); os 0,5 °C só existem como PROPOSTA no D40 §8.3 (P40:307) |
| 6 temperatura máxima do ar | previsão | GFS, média ± meia amplitude (PAD:84) → sem mudança (a previsão está fora do escopo do D39, P39:214) | só leitura: ACERTO × ERA5 e D18 × INMET (P37:90); ganho sobre a climatologia (P37:214–217) | coleta 4 de 30 | **SEM TESTE QUE DECIDA** (sem candidato) | pendência 4 do PAD (PAD:84) |
| 7 temperatura mínima do ar | 1961–1980 / 1981–2000 / 2001–2025 | igual à banda 6 | igual à banda 6 | não | não rodou | igual à banda 6 |
| 7 temperatura mínima do ar | 2000–2025 (automáticas) | BR-DWGD | nenhum (leitura) | R37/M1.md:2991–2992 | 2000–2012: +0,003 °C; 2013–2025: −0,004 °C (Holm 1,000 nos dois) | — |
| 7 temperatura mínima do ar | 2026 | igual à banda 6 | D38 fase 2, emenda 4 item 7 e §5 | não | M1 2026: −0,020 °C (IC −0,152 a +0,062 °C; Holm 1,000), R37/M1.md:2993 | igual à banda 6 |
| 7 temperatura mínima do ar | previsão | igual à banda 6 | — | — | **SEM TESTE QUE DECIDA** | — |
| 8 amplitude térmica diária do ar, na exportação | todos os períodos com dado | Tmax − Tmin → herda as bandas 6 e 7 | D1, só a regra física (P37:147) | R37/D1.md:8 (só o V1) | V1: 0 pixel-dias com máxima < mínima, em todos os períodos | **SEM TESTE QUE DECIDA** (herda). Previsão: **SEM VERDADE** (P37:289) |
| 9 temperatura do solo 0–7 cm | 1961–1980 / 1981–2000 | ERA5-Land `soil_temperature_level_1` (`registro/AUDITORIA_UNIDADES_SAB_V2.md:35`) → fase 1 sem mudança (P39:202); fase 2 no D40 | nenhum | — | **SEM VERDADE** (P37:288: "—") | D40 §9.8, período sem referência, é só PROPOSTA (P40:230) |
| 9 temperatura do solo 0–7 cm | 2001–2025 | igual | Nenhum com candidato: o §6 diz "sem correção se as referências discordarem no sinal" (P38:161) e a emenda 4 não fixa candidato | S1 rodou (09/12 04:40, `fila_estado_d37_s_extrair_d37_s.json`): R37/S.md:7. E13: R37/E13.md:110, 121 | **SEM TESTE QUE DECIDA** (fica o V1). × GLDAS 2.1 (0–10 cm): +0,94 °C, MAE 1,12 °C, r 0,852. × SMAP L4: +1,43 °C. × MODIS Aqua 01h30: +6,44 °C | A referência da temperatura do solo no D40 é decisão pendente do responsável (P40:180; §16.2) |
| 9 temperatura do solo 0–7 cm | 2026 | ERA5-Land; o nível de 2026 fica (D15, CLAUDE.md:84) | nenhum | R37/S.md:18 | **SEM TESTE QUE DECIDA**. × GLDAS: +0,92 °C | — |
| 9 temperatura do solo 0–7 cm | previsão | GFS; a previsão vai à fase 2 do D15 (CLAUDE.md:84) | — | — | **SEM VERDADE** (P37:288) | — |
| 10 temperatura da superfície | 1961–1980 / 1981–2000 | ERA5-Land `skin_temperature` (PAD:63–64) → igual; fase 2 no D40 | nenhum | — | **SEM VERDADE** (P37:288) | — |
| 10 temperatura da superfície | 2001–2025 | igual | nenhum com candidato (P38:161) | R37/S.md:29; R37/E13.md:176 | **SEM TESTE QUE DECIDA**. × MODIS, média do dia e da noite: +0,35 °C, MAE 1,12 °C. × MODIS Terra + Aqua, 4 horários: +0,23 °C | — |
| 10 temperatura da superfície | 2026 | igual | nenhum | R37/S.md:40 | **SEM TESTE QUE DECIDA**. × MODIS, média do dia e da noite: +2,05 °C, MAE 2,09 °C | O viés de 2026 (+2,05 °C) é ~6 vezes o de 2001–2025 (+0,35 °C) e não tem teste: vale olhar na rodada única |
| 10 temperatura da superfície | previsão | GFS | — | — | **SEM VERDADE** (P37:288) | — |
| 11 umidade relativa do ar | 1961–1980 / 1981–2000 / 2001–2025 | BR-DWGD → grade do D39 | D39 §4 contra aeroportos (P38:398–402) | não | não rodou | A definição muda entre períodos (média medida no BR-DWGD; calculada no ERA5-Land): pendência 2 do PAD (PAD:81–82), decisão própria |
| 11 umidade relativa do ar | 2000–2025 (automáticas) | BR-DWGD | nenhum (leitura) | R37/M1.md:2996–2997 | 2000–2012: −0,080 pontos de UR; 2013–2025: +0,034 pontos de UR (Holm 1,000 nos dois) | — |
| 11 umidade relativa do ar | 2026 | ERA5-Land calibrado com EQM desde a V1.6 (DEC:175) → igual + emenda 4 item 7 | D38 fase 2, emenda 4 item 7 (e §5, só para conferir a V1.6) | não | M1 2026: −2,125 pontos de UR (IC −2,583 a −1,384; Holm 0,045), R37/M1.md:2998 | Mesma lacuna da banda 6 sobre qual verdade decide 2026 |
| 11 umidade relativa do ar | previsão | GFS → sem mudança | D18 e F, só leitura (P37:90) | coleta 4 de 30 | **SEM TESTE QUE DECIDA** | — |
| 12 velocidade do vento a 2 m | 1961–1980 | BR-DWGD (u10 × 0,75) → grade do D39 (P38:391) + degrau do Sul 1969-10 corrigido (§4.4, P38:116) | D39 §4 contra aeroportos; o degrau já foi decidido (B3, DEC:171) | degrau: `pesquisa/resultados_d10/ETAPA2.md:133` (D10 etapa 2, 02/12). D39: não | degrau do Sul 1969-10: entra (decidido 07/12). D39: não rodou | A relação entre os degraus sobre o BR-DWGD e a grade do D39 é decisão própria (P38:418–419) |
| 12 velocidade do vento a 2 m | 1981–2000 | igual; degraus do Sul 1986-02 e do Norte 1994-05 → tratamento individual (§4.3, P38:110) | D38 fase 2, emenda 4 item 6 (RHtests e HOMER, P38:276–278) + D39 | ETAPA2.md:120, 135. Fase 2: não | não rodou | igual |
| 12 velocidade do vento a 2 m | 2001–2025 | igual; degraus do Centro-Oeste 2000-10 e do Sul 2006-01 entram (§4.4) | D39 | ETAPA2.md:126, 136 | os 2 degraus entram (decidido). D39: não rodou | B13, C3 (vento × outras bases, DEC:181): sem protocolo escrito |
| 12 velocidade do vento a 2 m | 2000–2025 (automáticas) | BR-DWGD | nenhum (leitura) | R37/M1.md:3011–3012 | 2000–2012: −0,068 m s⁻¹ (IC −0,112 a −0,035 m s⁻¹; Holm 0,132). 2013–2025: −0,011 m s⁻¹ | — |
| 12 velocidade do vento a 2 m | 2026 | ERA5-Land × 0,748, Nordeste × 0,825 (DEC:83; PAD:83) → igual + emenda 4 item 7 + §5 | D38 fase 2, emenda 4 item 7 e §5 | não | M1 2026: −0,082 m s⁻¹ (IC −0,119 a −0,027 m s⁻¹; Holm 0,768), R37/M1.md:3013 | O EQM do vento já foi reprovado na K21 (P38:121–122). A definição muda entre períodos (pendência 3 do PAD) |
| 12 velocidade do vento a 2 m | previsão | GFS (D16: piloto com aviso, CLAUDE.md:85) → sem mudança | só leitura | coleta 4 de 30 | **SEM TESTE QUE DECIDA** | — |
| 13 radiação solar global | 1961–1980 / 1981–2000 / 2001–2025 | BR-DWGD (Angström 0,25/0,50 nas convencionais) → grade do D39 com Angström calibrado (P39 §3.3) | D39 §4 contra SONDA, LABREN e BSRN (P38:400–401); fora deles, validação cruzada (P38:407) | não; BSRN deu 403 e SONDA/LABREN estão bloqueados nesta rede (P38:411–413) | não rodou | B13, C2 (radiação das convencionais): sem protocolo escrito |
| 13 radiação solar global | 2000–2025 (automáticas) | BR-DWGD | nenhum (leitura dentro da amostra) | R37/M1.md:3006–3007 | 2000–2012: −0,265 MJ m⁻² d⁻¹ (IC −0,327 a −0,198; Holm 0,045). 2013–2025: −0,234 MJ m⁻² d⁻¹ (IC −0,296 a −0,163; Holm 0,045) | É o único viés do ar significativo no histórico, mas é leitura: não decide |
| 13 radiação solar global | 2026 | V1.8: Norte × 0,941 (DEC:82) → igual + emenda 4 item 7 + §5 | D38 fase 2, emenda 4 item 7 e §5 | não | M1 2026: +0,000 MJ m⁻² d⁻¹ (IC −0,098 a +0,140; Holm 1,000), R37/M1.md:3008 | — |
| 13 radiação solar global | previsão | GFS → sem mudança | só leitura | coleta 4 de 30 | **SEM TESTE QUE DECIDA** | — |
| 14 déficit de pressão de vapor do ar | 1961–1980 / 1981–2000 / 2001–2025 | BR-DWGD → calculado pela FAO-56 na grade do D39 | Pelo texto, decide a validação cruzada, com aviso "sem verdade independente", fora dos pontos do SONDA, LABREN e BSRN (P38:407–409) | não | não rodou; **na prática, sem verdade independente** | **Confira:** o texto põe o DPV com a ETo, mas os aeroportos medem temperatura e umidade (P38:400), o que daria verdade para o DPV. Equação de e°: pendência 5 do PAD (PAD:86) |
| 14 déficit de pressão de vapor do ar | 2000–2025 (automáticas) | BR-DWGD | nenhum (leitura) | R37/M1.md:3001–3002 | 2000–2012: +0,003 kPa; 2013–2025: −0,001 kPa (Holm 1,000) | — |
| 14 déficit de pressão de vapor do ar | 2026 | ERA5-Land calibrado → igual + emenda 4 item 7 | D38 fase 2, emenda 4 item 7 | não | M1 2026: +0,051 kPa (IC +0,038 a +0,066 kPa; Holm 0,045), R37/M1.md:3003 | Lacuna de verdade em 2026, como na banda 6 |
| 14 déficit de pressão de vapor do ar | previsão | GFS → sem mudança | D18, só leitura | coleta 4 de 30 | **SEM TESTE QUE DECIDA** | — |
| 15 evapotranspiração de referência | 1961–1980 / 1981–2000 / 2001–2025 | BR-DWGD (FAO-56 na grade) → FAO-56 na grade do D39 | validação cruzada, "sem verdade independente", fora do SONDA, LABREN e BSRN (P38:407–409) | não | não rodou | Leituras: × pet do TerraClimate 1961–1990, 102,50 → 111,38 mm mês⁻¹ (+10,15 mm mês⁻¹; +10,3 %) (R37/E13.md:77); 1991–2025, +10,28 mm mês⁻¹ (+9,8 %) (E13.md:88). × Ep do GLEAM 1980–2000: −3,8 mm mês⁻¹ (−3,5 %) (R37/T5.md:423). EVAonline (`pesquisa/resultados_d39_evaonline/EVAONLINE.md`). B13, C1: sem protocolo |
| 15 evapotranspiração de referência | 2000–2025 (automáticas) | BR-DWGD | nenhum (leitura) | R37/M1.md:3016–3017 | 2000–2012: +0,006 mm d⁻¹; 2013–2025: +0,014 mm d⁻¹ (Holm 1,000) | — |
| 15 evapotranspiração de referência | 2026 | V1.8 refeita: Norte × 0,928, Nordeste × 0,923 (DEC:84) → igual + emenda 4 item 7 | D38 fase 2, emenda 4 item 7 | não | M1 2026: +0,003 mm d⁻¹ (IC −0,035 a +0,046; Holm 1,000), R37/M1.md:3018 | — |
| 15 evapotranspiração de referência | previsão | GFS → sem mudança | só leitura | coleta 4 de 30 | **SEM TESTE QUE DECIDA** | — |
| 16 evapotranspiração real | 1961–1980 | ERA5-Land × fator SMAP (P37:12–13) → T2 (por bacia e ano; P37:22) | D38 §1, T2 1961–1979. Sem T4 nem T5a → decide o balanço, com aviso (P38:203) | NI:7 | executar com aviso. 10,696 → 4,663 % (−6,034 pontos; IC −8,123 a −4,147; Holm 0,011) = melhora | 1980 fica fora (o T2 vai até 1979). O T2 na grade (pixel a pixel) não existe (FALTA:29; R37/T5.md:163) |
| 16 evapotranspiração real | 1981–2000 | igual | D38 §1, T3 + T4 + T5a; o veto do T4 ou do T5a no Brasil leva ao tratamento individual (P38:199) → fase 2, emenda 4 item 5, T2m e T2λ (P38:270–274) | §1: NI:8, NI:69, NI:72. Fase 2: não | T3: executar, 9,921 → 5,032 % (−4,889 pontos). T4 GLEAM: tratar individualmente (veto no Brasil no MAE, r e KGE). T5a: veto no Brasil no r e no KGE → **tratamento individual** | O csv não junta os testes da emenda 2 (o código ainda não segue a emenda: P38:208–211). A emenda 5 manda refazer o quadro com a lista fixa (P38:342), ainda não feito |
| 16 evapotranspiração real | 2001–2018 | igual | igual | NI:9, NI:70, NI:71, NI:73 | T3: 8,118 → 4,141 % (−3,977 pontos). T4 GLEAM e MOD16 com veto no Brasil; T5a com veto no KGE → **tratamento individual** | O T4 com o MGB, prometido na emenda 13 item 4 (P37:552–553), não está no T4 (ver Conferência) |
| 16 evapotranspiração real | 2019/20–2024/25 | igual | D38 §1, T1. Sem T4 nem T5a → decide o balanço, com aviso (P38:203) | NI:13 | executar com aviso. 11,202 → 5,505 % (−5,697 pontos; IC −7,525 a −4,051; Holm 0,011) | O T2 na grade não existe |
| 16 evapotranspiração real | 2026 | V1.8 com ETr ≤ ETo (DEC:85) → T2 | nenhum | D1 do V1: R37/D1.md:7 | **SEM VERDADE** até set/2027 (P37:88, P37:285) | O D1 conta 252.878 pixel-dias (1,0759 %) com ETr > ETo em 2026, apesar da regra ETr ≤ ETo |
| 16 evapotranspiração real | previsão | GFS → T2 aplicado aos dias previstos | — | — | **SEM VERDADE** (P37:88) | — |
| 17 transpiração da vegetação | 1961–1979 | ERA5-Land `evaporation_from_bare_soil_sum`, que traz a transpiração (PAD:65–66) → sem mudança (P38:244–246); fase 2 no D40 | nenhum | — | **SEM VERDADE** (o GLEAM só começa em 1980, P37:328) | — |
| 17 transpiração da vegetação | 1980–2000 / 2001–2025 | igual | nenhum: o T5b é só leitura (P38:244; emenda 5 item 1.1) | NI:74, NI:75; R37/T5.md:185, 238 (d37_t5 ok, 07/12 06:07) | **SEM VERDADE independente** (o GLEAM é modelo); **SEM TESTE QUE DECIDA** (sem candidato). r × Et 0,844 contra r × Eb 0,233 (1980–2000): "não confirmado que é evaporação do solo" | O csv mostra o T5b como "tratar individualmente", com rótulo de evapotranspiração real; a emenda 4 item 2 diz que não é tratamento. No D40 a referência é decisão do responsável (P40:168–170) |
| 17 transpiração da vegetação | 2026 / previsão | igual | — | — | **SEM VERDADE** (P37:286, P37:328–329) | — |
| 18 déficit de evapotranspiração (ETo − ETr), na exportação | 1961–1980 / 1981–2000 / 2001–2025 | ETo − ETr do V1 → ETo (D39) − ETr (T2 / fase 2), com aviso de "duas origens" (P39:202–208) | D1, só a regra física; herda as bandas 15 e 16 | D1 do V1: R37/D1.md:7 (0 pixel-dias com ETr > ETo). E13: R37/E13.md:11, 22 | **SEM TESTE QUE DECIDA** (herda). × def do TerraClimate 1961–1990: 16,74 → 20,52 mm mês⁻¹ (+2,68 mm mês⁻¹; +20,1 %). 1991–2025: 21,18 → 24,80 mm mês⁻¹ (+1,65 mm mês⁻¹; +9,8 %) | regra "déficit ≥ 0" com o modelo do D40: pendência (P40:302, §7.10) |
| 18 déficit de evapotranspiração | 2026 | herda | — | D1.md:7 | **SEM VERDADE** (herda a ETr, P37:285) | — |
| 18 déficit de evapotranspiração | previsão | herda | — | — | **SEM VERDADE** (P37:289) | — |
| 19 umidade volumétrica do solo 0–5 cm | 1961–1980 / 1981–2000 / 2001–2014 | ERA5-Land camada 1 ajustada ao SMAP L4 (PAD:71–72) → U0b, ajustado em 2024–2025 e estendido para trás | nenhum decide o nível: o U3 só mede o ritmo (anomalias × GLDAS) e mede o atual | U3 rodou (d37_u_hist ok, 09/12 09:14): R37/U.md:306, 328, 350 | **SEM TESTE QUE DECIDA** o U0b antes de 2015. r mediano das anomalias: 0,506 (1961–1980), 0,554 (1981–2000), 0,556 (2001–2014, GLDAS 2.0) | Lacuna já listada em FALTA:31 (item 2.4). O T5c (× SMs do GLEAM) também é leitura |
| 19 umidade volumétrica do solo 0–5 cm | 2015–2023 | U0b | D38 §1, U2 com o quadro novo; fase 2, emenda 4 item 8 e emenda 5 item 4, para o Norte e o muito úmido (U0bc) | §1: NI:76 (d37_u_analise ok, 09/12 09:32). Fase 2: não | executar com aviso onde não há veto: 0,058 → 0,052 m³ m⁻³ (−0,006 m³ m⁻³; −10 %; IC −0,011 a −0,001; Holm 0,140) = não inferior. Vetos: Norte (r, r das anomalias), muito úmido (r, r das anomalias), subúmido úmido (\|viés\|), úmido (r) | **Subúmido úmido e úmido: SEM TESTE QUE DECIDA.** A fase 2 só tem candidato para o Norte e o muito úmido (P38:354). Pelo §1.1 item 4 (P38:43) eles ficam sem a correção. A linha antiga NI:10 (0,070 → 0,058 m³ m⁻³) foi superada (DEC:169; P38:342). DEC:169 pede reavaliar |
| 19 umidade volumétrica do solo 0–5 cm | 2024–2025 | U0b | nenhum fora da amostra (anos do ajuste; o U2b é leitura) | NI:78 | **SEM TESTE QUE DECIDA** fora da amostra | — |
| 19 umidade volumétrica do solo 0–5 cm | 2026 | V1.8 → U0b | D38 §1, U1; fase 2, emenda 4 item 8, para o Norte e o muito úmido | NI:77 | executar onde não há veto: 0,057 → 0,049 m³ m⁻³ (−0,008 m³ m⁻³; −14 %; IC −0,013 a −0,003; Holm 0,016) = melhora. Vetos: Norte, Sul (r das anomalias), muito úmido, subúmido úmido (\|viés\|), úmido (r) | **Sul, subúmido úmido e úmido: SEM TESTE QUE DECIDA** (sem candidato). O U0b foi ajustado e conferido no mesmo SMAP L3: na fase 2 vale a divisão por blocos de 2° (P38:424–425) |
| 19 umidade volumétrica do solo 0–5 cm | previsão | GFS → U0b aplicado | F3 (P37:89) | coleta 4 de 30 | coleta em andamento | — |
| 20 umidade volumétrica do solo 0–100 cm | 1961–1980 / 1981–2000 / 2001–2014 | ERA5-Land, camadas 1 a 3 ponderadas, ajustada ao SMAP L4 da zona das raízes (PAD:73–74) → sem mudança (R37/U.md:251); fase 2 no D40 | nenhum (só o ritmo × GLDAS) | R37/U.md:317, 339, 361 | **SEM TESTE QUE DECIDA** (sem candidato). r mediano das anomalias: 0,484 / 0,559 / 0,549 | O §6 diz "depois do T5 e do U4" (P38:162); a emenda 4 não fixa candidato |
| 20 umidade volumétrica do solo 0–100 cm | 2015–2023 | igual | nenhum: o SMAP L4 não é independente, porque o V1 foi ajustado a ele (R37/U.md:253) | U4: R37/U.md:257 | **SEM TESTE QUE DECIDA**. × SMAP L4: viés +0,0001 m³ m⁻³, ubRMSE 0,0220 m³ m⁻³, r 0,877 | — |
| 20 umidade volumétrica do solo 0–100 cm | 2024–2026 | igual | nenhum | R37/U.md:279 | **SEM TESTE QUE DECIDA**. × SMAP L4: +0,0048 m³ m⁻³ | — |
| 20 umidade volumétrica do solo 0–100 cm | previsão | GFS | "SMAP (F)" na cobertura (P37:287); nenhuma regra fixada para 0–100 cm | coleta 4 de 30 | **SEM TESTE QUE DECIDA** | — |

## Bandas × períodos sem teste que decida

1. **Precipitação não escoada, amplitude térmica, déficit de evapotranspiração e escoamento total na exportação:** só a
   regra física do D1, que herda as bandas de origem. O D1 rodou só sobre o SAB_V1. Na previsão, as três primeiras ficam
   SEM VERDADE.
2. **Escoamento superficial e subsuperficial, a divisão:** 1961–2000, 2026 e previsão ficam SEM VERDADE. De 2019 a 2025
   fica SEM TESTE: o B5 só cobre 2001–2018.
3. **Temperatura do solo 0–7 cm e temperatura da superfície:** 1961–2000 SEM VERDADE. 2001–2025 e 2026 SEM TESTE QUE
   DECIDA (não há candidato). Previsão SEM VERDADE. Na superfície, o viés de 2026 contra o MODIS (+2,05 °C) não tem teste.
4. **Transpiração da vegetação:** SEM VERDADE em todos os períodos. Há o GLEAM 1980–2025 como modelo, só para leitura.
5. **Evapotranspiração real:** 2026 e previsão SEM VERDADE. O T2 na grade não existe.
6. **Umidade volumétrica do solo 0–5 cm:**
   - 1961–2014: nada decide o nível do U0b;
   - 2024–2025: só há os anos do ajuste;
   - subúmido úmido e úmido (2015–2023 e 2026) e Sul (2026): têm veto e nenhum candidato.
7. **Umidade volumétrica do solo 0–100 cm:** nenhum período tem teste que decida, porque não há candidato.
8. **Temperaturas máxima e mínima do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar, DPV e ETo:**
   - **Previsão:** SEM TESTE QUE DECIDA (sem candidato; a coleta só descreve).
   - **2026:** o teste está fixado (emenda 4 item 7), mas não está escrito qual verdade decide depois da emenda 5 item 3.3,
     nem a margem em unidade física (°C, %, m s⁻¹, MJ m⁻² d⁻¹, kPa, mm d⁻¹).
   - **Histórico:** decide o D39. DPV, ETo e os anos antigos sem aeroporto ficam, pelo texto, "sem verdade independente"
     (só validação cruzada).
9. **Precipitação e velocidade do vento a 2 m no histórico:** dois caminhos possíveis, D38 fase 2 e D39. A relação entre
   eles está escrita como "decisão própria", ainda não tomada.

## Conferência das fontes

Cada afirmação foi conferida abrindo o arquivo (grep ou sed) neste commit.

1. ✅ As 20 variáveis, com nomes e colunas: PAD:36–55.
2. ✅ Fontes do V1 em 1961–2025 e em 2026: P37:10–14.
3. ✅ Candidatos do V2 (F2w + X7reg, M2r/M7reg, T2, U0b; as demais sem mudança): P37:20–24.
4. ✅ O P1 usa a base ERA5-Land calibrada: P37:33. Correção medida só no P1 fica para 2026 e a previsão: P37:64–65.
5. ✅ Cinco períodos, previsão e ETr "sem verdade" em 2026 e na previsão: P37:84–90.
6. ✅ Na previsão o V2 = X7reg sobre o GFS, sem F2w; ≥ 30 emissões: P37:100–105.
7. ✅ As derivadas pelo D1: P37:147. O D1 roda sobre o SAB_V1 gravado: P37:267.
8. ✅ T-troca: P37:178–186.
9. ✅ Cobertura (tabela A da emenda 7): P37:281–289, com a divisão "—" fora de 2001–2025 (284), transpiração "sem fonte"
   (286), temperaturas do solo e da folha "—" antes de 2001 (288) e derivadas "—" na previsão (289).
10. ✅ Transpiração com referência GLEAM 1980–2025; 2026 e previsão sem fonte: P37:328–329.
11. ✅ 2026 parcial, refeito em janeiro de 2027: P37:437–440.
12. ✅ D38 §1.1 item 4 (estrato com veto fica sem a correção): P38:43. Margens do §1.2 (|viés| em pontos; MAE/RMSE 5 %):
    P38:53–56.
13. ✅ §4.1 (12 bandas sem estação; emenda própria pendente): P38:96 e 118. §4.3: P38:110. §4.4: P38:116.
14. ✅ O §6 sem candidato para as temperaturas do solo e da folha, a transpiração e o 0–100 cm: P38:161–162.
15. ✅ Emenda 2: o veto do T4/T5a leva ao tratamento individual (P38:199); período sem T4/T5a decide pelo balanço com
    aviso (P38:203); o código não segue (P38:208–211).
16. ✅ Emenda 4: o que entra (P38:234); T5b não é tratamento (244); precipitação C0–C3 (248–263); 2026 (265–268); ETr T2m
    e T2λ (270–274); vento (276–278); variáveis do ar do M1 (280–285); umidade do solo no Norte e no muito úmido
    (287–289); escoamento no Nordeste (291).
17. ✅ Emenda 5: B5 continua decidindo (P38:344); 11 casos anuais (351); umidade do solo só no Norte e no muito úmido (354);
    automáticas "já vistas" (362); automáticas fora do teste final do histórico (382); variáveis do ar pelo D39 e
    correção por região × mês só de 2026 em diante (386–395); "sem verdade independente" para DPV e ETo (407–409);
    downloads 403 (411); relação com os itens 3, 4 e 6 é decisão própria (418–419); M7reg contra a vazão (447–453).
18. ✅ D39: variáveis (P39:28); fase 1 = 8 bandas (196); as outras 8 do ERA5-Land (202–208); fase 2 (209); previsão e E3
    fora do escopo (214–217); execução só depois da aprovação (225).
19. ✅ D40: rascunho, nada roda (P40:3); 8 bandas (32–37); transpiração sem referência (168–170); temperatura do solo (180);
    período sem referência = PROPOSTA (230).
20. ✅ D38 §1 rodou em 11/12 03:16 (`fila_estado_d38_quadro_final_d39_evaonline.json`; `logs/d38_quadro_final.txt:2, 4, 6`).
    Todas as linhas NI citadas (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 19, 24, 29, 34, 39, 43, 48, 53, 58, 63, 68, 69,
    70, 71, 72, 73, 74, 75, 76, 77, 78) foram lidas uma a uma, com os números como estão no csv.
21. ✅ M1 ok em 08/12 09:41 (`fila_estado_d37_m1_dados_d37_m1_extrair_d37_m1_analise.json`). Vieses: R37/M1.md:2986–3023.
22. ✅ S ok em 09/12 04:40 (`fila_estado_d37_s_extrair_d37_s.json`). R37/S.md:7, 18, 29 e 40.
23. ✅ U3 e U4: R37/U.md:251, 253, 257, 279, 306, 317, 328, 339, 350 e 361 (d37_u_hist ok 09/12 09:14; d37_u_analise ok
    09/12 09:32).
24. ✅ D1: R37/D1.md:7–13 (d37_d1 ok, 07/12 03:43).
25. ✅ B5: R37/B5.md:5 e 11–13 (d37_b5 ok, 07/12 13:37).
26. ✅ T5b "não confirmado": R37/T5.md:185 e 238. Ep × ETo: T5.md:423. T2 na grade não existe: T5.md:163.
27. ✅ E13: R37/E13.md:11, 22, 77, 88, 110, 121 e 176.
28. ✅ M7REG_SIM: tabela em `pesquisa/resultados_sab_v2/M7REG_SIM.md` (m7reg_asset ok 10/12 23:46; m7reg_relatorio ok
    10/12 23:47).
29. ✅ Coleta da previsão: 4 emissões (`rotinas/resultados/previsao_v2/COLETA.md:7–10`; última em 2026-12-11, linha 10). A
    coleta guarda as 16 bandas (`rotinas/previsao/fotografia_v2.py:3`).
30. ✅ Degraus do vento: `pesquisa/resultados_d10/ETAPA2.md:120, 126, 133, 135 e 136`. Decisão B3: DEC:171.
31. ✅ DEC: decisão em vigor (126–129); P1 "Pode valer o d38" (103); B1 (169); B4 (172); B7 (175); B8 (176); B13 (181);
    B14 (182); A2 (82–89); F1–F3 (206).
32. ✅ FALTA: 2.3 (T2 na grade, linha 29) e 2.4 (U0b antes de 2015, linha 31).
33. ✅ PAD: precipitação não escoada (60), transpiração (65–66), θ do V1 (71–74), pendências 2 a 5 (81–86).
34. ✅ E3 + R2 na V1.8: `registro/PLANO_GRAVACAO_V18.md:82`. Fator SMAP no escoamento: `pesquisa/PLANO_SAB_V2.md:39–40`.
35. ✅ ERA5-Land `soil_temperature_level_1` e `skin_temperature`: `registro/AUDITORIA_UNIDADES_SAB_V2.md:35–36`.
36. ❌ **O T4 com o MGB não existe nos resultados.** A emenda 13 item 4 manda o `T4_quadro.csv` ganhar o teste "T4 MGB
    (CAMELS-BR)" (P37:552–553), e o E13 diz que esse quadro "está no T4" (R37/E13.md:3). Mas "MGB" aparece 0 vez em
    R37/T4.md e em `logs/d37_t4.txt`, e o `T4_quadro.csv` só tem GLEAM 1981–2000, GLEAM 2001–2018 e MOD16 2001–2018.
37. ❌ **O quadro do D38 §1 ainda não segue a emenda 5.** O csv ainda traz U2b (NI:78), o U2 antigo (NI:10), o T5b
    (NI:74–75) e as estações do ano como casos de decisão. A emenda 5 manda refazer com a lista fixa (P38:338–346). Não é
    erro do resultado; é pendência registrada.
38. ⚠️ **Texto a conferir: o DPV.** P38:407–409 põe o DPV, junto da ETo, como "sem verdade independente" fora do SONDA,
    LABREN e BSRN, mas o motivo dado é que os aeroportos não medem radiação; o DPV não depende de radiação. Não muda
    nenhum resultado.
39. ⚠️ **Margem da emenda 4 item 7 sem unidade física.** O item 7 usa "a margem do D38", e o §1.2 só tem |viés| em pontos
    % (P38:54). A margem de 0,5 °C só aparece como PROPOSTA no D40 §8.3.
