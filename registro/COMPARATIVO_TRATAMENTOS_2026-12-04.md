# Comparativo dos tratamentos individuais onde as correções pioram (emenda 7 do D35)

Montado em 04/12/2026, ~10h40 (Brasília), a pedido do responsável (10h27): "Vamos manter a regra e tratar onde piora de
forma individual da melhor forma possível com o maior número de tratamentos possíveis e verificar o que fica melhor".
**Regras do D35 mantidas** (emendas 1, 2, 5, 6). Regras de cada tratamento **fixadas antes de rodar** na emenda 7
(`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`, commit 67fec45). Cada tratamento foi **escolhido numa metade dos dados e
conferido na outra** (ou num conjunto independente). **Nada foi gravado no SAB_V1 nem no SAB_V2**; o motor, a
configuração e os dados de produção não mudaram. Resultados completos: `pesquisa/resultados_sab_v2/E7_LOCAL.md` (itens
locais), `E7_F_X.md` (fusão e extremos, fila do GitHub, 04/12 12h41) e `E8_LOCAL.md` (outras pioras).

## 1. Resumo e recomendação

| Onde piora (antes) | Tratamentos testados | O que passou pela regra | Recomendação |
|---|---|---|---|
| Escoamento na grade: M2 corta 12% dos pixel-meses pela física (CO 19%) | M2g, M2gNS, M2pm, M2s, M7reg (melhor por região) | **M7reg**: Norte e Sul com M2g, Centro-Oeste e Sudeste com M2s (fator pela metade), Nordeste no M0. Passa nas duas metades: volume cortado ≤ 3,0%, no limite ≤ 0,3%, direção igual à das bacias | levar o M7reg ao SAB_SIM (área de teste) e, antes, conferir o M2s contra a vazão nas bacias do CO e SE (pede "pode" para a rodada) |
| Precipitação do Sul na V1.8 (automáticas \|viés\| 7,7% → 16,2%) | λ = 0; 0,25; 0,5; 0,75; 1 (efeito do fator do Sul encolhido) | **λ = 0** (Sul sem o fator da V1.8): automáticas da outra metade 16,6% → 8,0% (−8,6 pontos, IC −10,0 a −4,3); ANA independente neutro (15,5% → 17,1%, IC −5,6 a +5,9) | pela regra entra o λ = 0, **mas as redes discordam**: na ANA (sem as estações com defeito) o viés do total vai de −1,2% (V1.8) para −10,1% (λ = 0). Decidir à noite (cartão) |
| Velocidade do vento a 2 m: KGE do conjunto 0,47 → 0,41 | Wa (aditivo no NE), Wr (fator nas outras regiões), Wra (aditivo) | **nenhum**: os fatores tirados numa metade erram feio na outra e no tempo (CO: +12% → −51%) | fica a V1.8. A queda do KGE é **efeito de juntar regiões**: o KGE mediano por estação não piora (0,23 → 0,24) e no Nordeste sobe. O vento fora do NE vai pela K19 (EQM, 2026+) |
| Umidade do solo (viés contra o SMAP) | U0b (de novo), U0b50, U0bc (por região × clima × mês) | os três passam; pela regra entra o **U0b** (empate no ubRMSE 0,054 e o mais simples ganha) | manter o U0b. O U0bc reduz mais o \|viés\| (0,062 → 0,047 contra 0,054), sem veto; se quiser priorizar o \|viés\|, é a alternativa |
| Estações que mais pioram (A819 +6.918 pontos, ANA 3055019 +1.235...) | QC pelas vizinhas da mesma rede | **28 estações marcadas** (21 automáticas, 7 ANA): todas as que mais pioram têm total muito abaixo das vizinhas (defeito ou falha de dados) | tirar as 28 das medidas. Só 2 postos (ANA 2551063 e 2551070, Paraná) indicam recuo no pixel, e a piora é pequena (+14,5 e +12,3 pontos) |
| Fusão F2 (detecção cai no NE e CO) | F2hc, F2oc, F2w, F2t, F2h, F7reg | **F2w** (metade F0, metade F2) passa na escolha e na conferência: \|viés\| mensal 10,1% → 8,6% (−1,4 ponto, IC −2,2 a −0,8), detecção 80,8% → 87,5%, correlação diária 0,433 → 0,593, alarme falso 47,4% → 44,4%; **sem veto em nenhuma região** (NE detecção +2,3, CO +3,5). Na outra divisão (sensibilidade) também passa | **entra o F2w no SAB_V2** (substitui o "F0 com aviso") |
| Extremos (QMfc quase passou, correlação −0,035) | QMfc90, QMfc95, QMc95, LOCI90c, X7reg | **X7reg** (melhor por região: Norte QMfc90, NE QMfc95, CO QMc95, SE QMfc95, Sul QMc95): erro do p99 37,2% → 21,7% (−15,5 pontos, IC −17,3 a −13,8), \|viés\| mensal 9,8% → 9,9% (neutro), correlação 0,432 → 0,420 (−0,012). Melhora o p99 em todas as regiões. Passa também na sensibilidade | **entra o X7reg** (substitui o LOCI95c, 27,2%) |
| K19 (EQM piora a chuva) | sem rodada nova | — | o EQM vai ao motor só nas 5 variáveis, a chuva fica; antes, conciliar o vento com a K21 de 08/11 (lá o EQM subiu o viés do vento de +0,085 para +0,107 m/s) |

## 2. Escoamento na grade (M7; 922 pixels de 2026, metades de pixels)

| Candidato | Passa nas duas metades? | Onde usa o M2 |
|---|---|---|
| M2g (emenda 6) | não (CO e SE com > 30% dos pixels recuados; NE em direção oposta) | todas |
| M2gNS | sim | Norte e Sul |
| M2pm (recuo por pixel-mês) | não (NE em direção oposta; CO com 30% dos pixel-meses recuados na conferência) | todas |
| M2s (fator pela metade) | não (NE: mudança 0,0 contra −7,0 nas bacias) | todas |
| **M7reg** | **sim** | Norte (M2g), CO (M2s), SE (M2s), Sul (M2g) |

M7reg na metade de conferência (mm/mês, mediana do pixel-mês): Norte +2,0 (21% dos pixels recuados, 1,4% do volume
cortado); Centro-Oeste +0,8 (3,0% cortado); Sudeste +1,3 (1,9%); Sul +4,3 (0,0%); Nordeste sem mudança. Bacias de 2026
na mesma direção (viés M2 − M0: Norte +3,5, CO +18,6, SE +2,8, Sul +9,3 pontos). Pela regra, o M7reg passa sobre o
M2gNS porque mantém o M2 em mais regiões. **Ressalva:** o M2s (fator pela metade) não foi medido contra a vazão mês a
mês. Leitura aproximada nas bacias de 2026 (fator do total pela metade, sem o limite): Centro-Oeste \|viés\| mediano
51,0% (M0) → 40,1% (M2s), −10,9 pontos (IC −15,5 a −7,7), contra 28,1% do M2 inteiro; Sudeste 24,2% → 19,7%, −4,5
(IC −10,4 a +0,2, neutro), contra 17,6%. Ou seja, o M2s guarda cerca de metade do ganho do M2 sem estourar a física.
Antes do SAB_SIM, refazer essa conta com a série mensal das bacias.

## 3. Precipitação do Sul na V1.8 (S7)

| λ | Automáticas, escolha (\|viés\| mediano / viés do total) | Automáticas, conferência | ANA no Sul (todas, 44) | ANA no Sul sem as 7 marcadas pelo QC (37) |
|---|---|---|---|---|
| 0 (V1.7 no Sul) | 7,1% / +2,1% | 8,0% | 17,1% / −3,8% | 15,5% / −10,1% |
| 0,25 | 7,2% / +4,1% | 9,8% | 15,6% / −1,5% | 15,0% / −7,9% |
| 0,5 | 9,9% / +6,2% | 12,5% | 14,6% / +0,8% | 13,1% / −5,7% |
| 0,75 | 12,4% / +8,4% | 14,7% | 14,9% / +3,2% | 12,7% / −3,5% |
| 1 (V1.8) | 14,9% / +10,6% | 16,6% | 15,5% / +5,7% | 13,6% / −1,2% |

Pela regra (escolha nas automáticas, conferência nas automáticas da outra metade e na ANA): **λ = 0 entra** (com o QC
aplicado, também: automáticas −8,6 pontos, IC −10,1 a −4,6, melhora; ANA +1,8, IC −5,6 a +7,2, neutro). Leitura: as
automáticas do INMET e os pluviômetros da ANA discordam no Sul em cerca de 12% do total de 2026; a ANA limpa prefere a
V1.8 (λ entre 0,75 e 1), as automáticas preferem a V1.7. Convencionais do Sul (8 estações, não independentes): a V1.8
fica melhor (|viés| 15,2% → 12,3%). λ = 0,5 é o meio-termo (melhora as automáticas e fica neutro na ANA), mas não foi o
escolhido pela regra. Aplicar o λ exige refazer o asset da V1.8 no SAB_SIM e os testes (≈ 5 h na fila) antes de gravar.

## 4. Velocidade do vento a 2 m (W7; convencionais do D25, 2026)

| Candidato | \|viés\| mediano V1.8 → cand. | KGE mensal mediano por estação | KGE do conjunto (mensal) | Passa? |
|---|---|---|---|---|
| Wa (aditivo no NE) | 33,6% → 33,6% | 0,24 → 0,24 | 0,29 → 0,29 | não |
| Wr (fator em N, CO, SE, Sul) | 33,6% → 42,9% | 0,24 → 0,27 | 0,29 → 0,42 | não |
| Wra (aditivo em N, CO, SE, Sul) | 33,6% → 40,9% | 0,24 → 0,18 | 0,29 → 0,43 | não |

Fatores tirados da metade de escolha: Norte × 0,728, CO × 0,467, SE × 0,551, Sul × 1,184 (poucas estações por região:
4 a 9 na conferência). No tempo (jan–jun → jul–nov) o fator erra muito (CO: viés +12,1% → −50,6%; SE −14,2% → −54,8%).
Nenhum passa: **fica a V1.8**. A queda do KGE do conjunto (0,47 → 0,41 no relatório; 0,35 → 0,29 nesta metade) vem de
juntar regiões com vieses diferentes depois de corrigir só o Nordeste; por estação o KGE não piora.

## 5. Umidade do solo (U7; SMAP L3, conferência = outra metade dos pontos em 2026)

| Candidato | \|viés\| mediano | ubRMSE mediano | r anomalias | Passa nas duas metades? |
|---|---|---|---|---|
| U0 (atual) | 0,062 | 0,061 | 0,475 | — |
| **U0b** | 0,054 | 0,054 | 0,475 | sim (entra pela regra) |
| U0b50 | 0,057 | 0,056 | 0,477 | sim |
| U0bc | 0,047 | 0,054 | 0,473 | sim (melhor \|viés\|; Norte 0,088 → 0,060; nenhum veto) |

## 6. Controle de qualidade das estações (Q7)

Marcadas: 21 de 361 automáticas julgadas e 7 de 36 postos da ANA julgados. As que mais pioravam são defeito ou falha de
dados (ex.: A819 com 0 mm no ano contra 282 mm do SAB e vizinhas normais; ANA 3055019 com 6 mm contra 917 mm). Sem as
marcadas, a V1.7 → V1.8 fica: automáticas do Brasil 18,3% → 18,2%; CO 28,4% → 21,2%; Sul 7,6% → 15,1%; ANA no Sul
15,5% → 13,6%. Lista completa: `pesquisa/resultados_sab_v2/E7_Q_estacoes.csv`.

## 6b. As outras pioras (emenda 8, pedido das 10h43; `pesquisa/resultados_sab_v2/E8_LOCAL.md`)

Varredura de todas as variáveis, fontes, escalas e regiões (E0 × V18S em `METRICAS_COMPLETAS.csv`) e das fichas da
V18S. **Sem piora a tratar:** radiação solar (igual: |viés| 3,2%), ETo (melhora: |viés| mensal 6,1% → 5,6%; c:82690
+3,3 e mês 9 +0,8 ficam abaixo da margem), temperaturas e umidade relativa (a V1.8 não muda 2026; no motor, a K19 mostra o
EQM melhorando as cinco variáveis), umidade do solo (a V1.8 não muda). **Pioras novas tratadas:**

| Onde piora (V1.7 → V1.8) | Tratamentos | Resultado pela regra |
|---|---|---|
| Precipitação **diária** no NE, CO e Sul (ex.: automáticas do NE, MAE 3,22 → 3,37 mm/dia; NSE −0,03 → −0,12) | Pλ (fator pela metade), Pa (mudança do mês somada nos dias chuvosos), Pt (só nos dias ≥ 10 mm) | **Pλ passa nas duas metades**: conferência MAE 3,48 → 3,32 mm/dia (−0,16, IC −0,16 a −0,05), NSE 0,04 → 0,08, \|viés\| mensal igual (22,4%). Pa e Pt não passam. Só 21 convencionais na conferência (CO e Sul com < 10, "pequeno") e elas entraram na calibração: vai para a V1.9 junto com o Sul |
| Escoamento: 57 de 240 bacias pioram; NSE mensal do NE −0,30 → −0,60 | Br (recuo por região hidrográfica), Bλ | **nenhuma região hidrográfica piora na mediana** (Parnaíba 57,2% → 48,1%; NE atlântico leste 72,0% → 59,7%): fica a V1.8. As bacias que pioram são casos isolados. O NSE do NE pede a série mensal das bacias (só na fila) |

## 7. O que falta e o que pede o "pode" do responsável

1. ~~Fusão e extremos na fila~~ feito (12h41): entram o F2w e o X7reg no SAB_V2.
2. Sul: escolher entre gravar a V1.8 como está (com aviso) ou refazê-la com λ = 0 no Sul antes de gravar.
3. M7reg: conferir o M2s nas bacias e, se mantiver a melhora, rodada no SAB_SIM ("pode" próprio).
4. Tirar as 28 estações marcadas das medidas (muda só as tabelas de validação, não a grade).
5. V1.9: Sul sem fator (λ = 0, decisão das 10h42) e, no NE e CO, o fator pela metade (Pλ), com nova conferência antes.
6. NSE mensal do escoamento no Nordeste: rodada na fila com a série mensal das bacias.
