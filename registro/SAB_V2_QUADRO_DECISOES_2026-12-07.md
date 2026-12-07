# SAB_V2: quadro completo das decisões com as métricas (07/12/2026, ~03h, Brasília)

Pedido do responsável: "Quero tudo detalhado com as métricas do que temos e que precisa ser decidido, lembrando que tudo
onde melhora vamos executar e onde piora tratar de forma individual de acordo com a literatura e a estatística com o
maior rigor possível".

Só leitura: nada foi alterado, disparado ou gravado. Fontes: `registro/SAB_V2_DECISOES.md`,
`registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md`, `pesquisa/resultados_d37/RESUMO_SAB_V2.md`,
`pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md`, `pesquisa/resultados_d10/ETAPA2.md`,
`registro/RELATORIO_UNICO_2026-12-04.md`, `rotinas/resultados/k19/2026-12-03/`, `rotinas/conferencia/logs/v18d_prova.txt`.

**A regra aplicada abaixo:** onde melhora → executar. Onde piora → tratar individualmente, com o método da literatura,
escolhido numa metade dos dados e conferido na outra. Ela já existe para os casos de piora (emenda 7 do D35, 04/12 10h27).
Sinais: ✅ melhora (executar) · ⚠️ piora (tratar individualmente) · ➖ neutro (o IC 95% cruza o zero) · ⏳ espera resultado.

> **Ponto que só o responsável decide:** o "neutro" conta como melhora? Exemplo: na umidade do solo em 2026 o
> |viés| cai de 0,063 para 0,054 m³/m³ (−14%), mas o IC cruza o zero no Brasil. Pela regra fixada antes (D37), neutro
> **não** aprova. Proposta: neutro sem piora em nenhuma região → executar com aviso; neutro com veto regional → tratar
> individualmente.

---

## 1. Já decidido e em execução (para conferência)

| Variável | Correção | Antes → depois | Diferença | Situação |
|---|---|---|---|---|
| precipitação | V1.8 (fator por região) | Brasil 2026 −9,6% corrigido | — | ✅ gravada no SAB_V1 de 2026 (04/12) |
| precipitação | F2w (fusão com pluviômetros) | \|viés\| mensal 10,1% → 8,6% | −1,4 ponto (IC −2,2 a −0,8) | ✅ 2000–2026; histórico em B4 |
| | | detecção de dias com precipitação 80,8% → 87,5% | +6,7 pontos | |
| | | correlação diária 0,433 → 0,593 | +0,160 | |
| precipitação (extremos) | X7reg | erro do p99 37,2% → 21,7% | −15,5 pontos (IC −17,3 a −13,8) | ✅; antes de 2000 espera o P2 |
| | | \|viés\| mensal 9,8% → 9,9%; correlação 0,432 → 0,420 | +0,1 ponto; −0,012 | ➖ |
| radiação solar | Norte × 0,941 | estações 2026 no Norte +6% | −6% | ✅ |
| evapotranspiração de referência | refeita (N × 0,928; NE × 0,923) | 2026: N +5,5%, NE +8,7% | ≈ −5,5% e −8,7% | ✅ |
| evapotranspiração real | T2 (por bacia e ano) | \|viés\| 11,2% → 5,5% (2020–2025) | −5,7 pontos | ✅ |
| | | 10,7% → 4,7% (1961–1979); 8,1% → 4,1% (2001–2018) | −6,0; −4,0 pontos | ✅; versão pixel a pixel espera o T4/T5 |
| escoamento superficial | E3 | KGE 0,31 → 0,35 | +0,04 | ✅ |
| escoamento subsuperficial | R2 | total × rios KGE 0,35 → 0,44; viés −36% → −17% | +0,09; +19 pontos | ✅ |
| escoamento total | M2r / M7reg | KGE 0,00 → 0,67 (1961–1979) | +0,67 | ✅ nas bacias |
| | | 0,14 → 0,70 (2001–2018); 0,13 → 0,69 (ANA 2019–2025) | +0,56 | ✅ |
| | | 2026: \|viés\| 35,9% → 25,8% | −10,0 pontos | ⏳ na grade: relatório do SAB_SIM |
| velocidade do vento a 2 m | Nordeste × 0,825 | viés +21,0% → +11,3% | −9,7 pontos | ✅ |

---

## 2. O que o responsável precisa decidir, item a item

### B1. Umidade volumétrica do solo no V2 (U0b)
| Período | Verdade | \|viés\| antes → depois | Diferença | Leitura |
|---|---|---|---|---|
| 2001–2025 | SMAP 2015–2023 | 0,070 → 0,058 m³/m³ | −0,012 m³/m³ (−17%) | ✅ melhora no Brasil |
| 2001–2025, Norte e muito úmido | idem | correlação (r) piora | — | ⚠️ veto: lá fica o atual |
| 2026 | SMAP 2026 | 0,063 → 0,054 m³/m³ | −0,008 m³/m³ (−14%) | ➖ neutro no Brasil: não aprovado |
| 1961–2000 | GLDAS | a fazer (teste U do D37) | — | ⏳ |

Alternativas já testadas em 2026 (outra metade dos pontos do SMAP):

| Candidato | \|viés\| | ubRMSE | r das anomalias |
|---|---|---|---|
| U0 (atual) | 0,062 | 0,061 | 0,475 |
| U0b | 0,054 (−13%) | 0,054 (−11%) | 0,475 (igual) |
| U0b50 | 0,057 (−8%) | 0,056 (−8%) | 0,477 (+0,002) |
| **U0bc** (por região × clima × mês) | **0,047 (−24%)** | 0,054 (−11%) | 0,473 (−0,002) |

U0bc no Norte: 0,088 → 0,060 m³/m³ (−32%), sem veto em nenhuma região.

**Aplicando a regra:**
- ✅ Executar o U0b em 2001–2025 onde melhora.
- ⚠️ No Norte e no muito úmido, tratar individualmente. O candidato natural é o **U0bc**, que já passou sem veto.
  Literatura: casamento de distribuições (CDF matching; Reichle & Koster, 2004) e colocação tripla SMAP × GLDAS × SAB
  (Stoffelen, 1998; Dorigo et al., 2010), que mede o erro de cada base sem tratar nenhuma como verdade.
- ➖ 2026 depende da resposta sobre o "neutro".
- ⏳ 1961–2014 é extrapolação (o SMAP começa em 2015); fica para o teste U do D37.

### B2. O degrau de 2015 na umidade do solo
- Degrau (5 anos depois − 5 anos antes, SAB − GLDAS): **+0,0043 m³/m³** (IC +0,0034 a +0,0057).
- Nos outros anos de 2005 a 2020: mediana 0,0038, máximo 0,0072 m³/m³ (2018: −0,0072). **2015 não é especial.**
- O degrau está do lado do GLDAS: só o GLDAS −0,0085; só o SAB −0,0038 m³/m³.
- **Leitura pela regra fixada antes:** não há degrau do SAB a corrigir. **Sugestão: encerrar sem correção.**

Viés SAB − GLDAS em 1961–2025 (m³/m³; o GLDAS é modelo, não verdade):

| Estrato | Viés (IC 95%) | Até 2014 | 2015 em diante |
|---|---|---|---|
| Brasil | −0,037 (−0,043 a −0,031) | −0,040 | −0,027 |
| Norte | +0,008 (−0,001 a +0,014) | +0,005 | +0,014 |
| Nordeste | −0,071 (−0,077 a −0,063) | −0,072 | −0,062 |
| Centro-Oeste | −0,070 (−0,078 a −0,059) | −0,074 | −0,050 |
| Sudeste | −0,073 (−0,081 a −0,066) | −0,072 | −0,074 |
| Sul | +0,002 (−0,024 a +0,019) | +0,001 | +0,006 |

O SAB é mais seco que o GLDAS no NE, CO e SE (≈ −0,07 m³/m³), mas isso só vira correção se o SMAP ou a colocação tripla
confirmarem (teste U do D37).

### B3. D10: os 5 degraus de dados no histórico
> **Correção do registro:** o `SAB_V2_DECISOES.md` diz "temperaturas, umidade relativa, DPV". Pelo
> `pesquisa/resultados_d10/ETAPA2.md`, **os 5 degraus de DADOS são todos da velocidade do vento a 2 m**. Nas
> temperaturas, na umidade relativa do ar e no déficit de pressão de vapor, os degraus achados são da referência
> (TerraClimate/ERA5-Land), não do SAB, ou não há degrau.

Validação cruzada (degrau na metade que confere e correlação das anomalias):

| Região | Data | Degrau antes → depois | Diferença | r antes → depois | Leitura |
|---|---|---|---|---|---|
| Centro-Oeste | 2000-10 | +10,3% → +7,2% | −3,1 pontos | 0,495 → 0,501 | ✅ executar |
| Sul | 1969-10 | +9,0% → +2,6% | −6,4 pontos | 0,487 → 0,505 | ✅ executar |
| Sul | 2006-01 | +14,7% → +1,6% | −13,1 pontos | 0,487 → 0,542 | ✅ executar |
| Norte | 1994-05 | +0,1% → +0,4% | +0,3 ponto | 0,571 → 0,570 | ⚠️ o protocolo marcou "aprovada", mas os números não melhoram: degrau já era ~0 nas convencionais (+0,1%); só a TerraClimate (−12,3%) e o ERA5-Land (−15,0%) mostram o degrau. Tratar individualmente |
| Sul | 1986-02 | +0,1% → +1,9% | +1,8 ponto | 0,487 → 0,465 | ⚠️ piora: não aprovada. Tratar individualmente |

Literatura para os dois casos ⚠️: homogeneização com estações vizinhas e metadados (troca de anemômetro, de altura, de
local), por SNHT (Alexandersson, 1986), Pettitt (1979), RHtests (Wang, 2008) ou HOMER (Mestre et al., 2013); vento com
queda de longo prazo ("stilling", McVicar et al., 2012) não deve ser lido como degrau.

Passagem 2021–2025 (BR-DWGD) → 2026 (ERA5-Land): vento no Nordeste **+20,5%** nas automáticas e **+19,3%** nas
convencionais (DADOS), já coberto pelo fator Nordeste × 0,825 (seção 1).

### B4. F2w (fusão com pluviômetros) no histórico 1961–2025
- Validada só em 2000–2026 (números na seção 1).
- Risco: o BR-DWGD já é interpolado dos mesmos pluviômetros; fundir de novo conta o mesmo dado duas vezes.
- **Aplicando a regra:** ✅ executar em 2026 e na previsão; ⏳ no histórico, só depois do P2/P2A (ANA 1961–2025, com
  postos fora da interpolação).

### B5. Tirar as 28 estações marcadas das medidas (21 automáticas de 361; 7 postos da ANA de 36)
Exemplos: automática A819 com 0 mm no ano, contra 282 mm do SAB e vizinhas normais; posto ANA 3055019 com 6 mm, contra
917 mm. Sem as 28 (V1.7 → V1.8, |viés| mediano):

| Rede e região | Com as 28 | Sem as 28 |
|---|---|---|
| automáticas, Brasil | — | 18,3% → 18,2% (−0,1 ponto) |
| automáticas, Centro-Oeste | — | 28,4% → 21,2% (−7,2 pontos) |
| automáticas, Sul | 7,7% → 16,2% (+8,5) | 7,6% → 15,1% (+7,5 pontos) |
| ANA, Sul | 17,1% → 15,5% (−1,6) | 15,5% → 13,6% (−1,9 pontos) |

Muda só as tabelas de validação, não a grade. Só 2 postos (ANA 2551063 e 2551070, Paraná) mostram um recuo real no
pixel (+14,5 e +12,3 pontos). **Sugestão: aprovar** (controle de qualidade padrão; vizinhas da mesma rede).

### B6. V1.9 do SAB_V1 (precipitação: Sul λ = 0; Pλ no NE e no CO)
| Teste | Antes → depois | Diferença | Leitura |
|---|---|---|---|
| Sul λ = 0, automáticas (outra metade) | \|viés\| 16,6% → 8,0% | −8,6 pontos (IC −10,0 a −4,3) | ✅ |
| Sul λ = 0, ANA independente | 15,5% → 17,1% | +1,6 ponto (IC −5,6 a +5,9) | ➖ |
| Sul λ = 0, ANA sem as 7 marcadas, viés do total | −1,2% → −10,1% | −8,9 pontos | ⚠️ as redes discordam |
| Sul, convencionais (8; não independentes) | V1.8 melhor: 15,2% → 12,3% | −2,9 pontos | a favor da V1.8 |
| Pλ no NE e CO, diário (conferência) | MAE 3,48 → 3,32 mm/dia | −0,16 mm/dia (−4,6%) | ✅ |
| | NSE 0,04 → 0,08; \|viés\| mensal 22,4% → 22,4% | +0,04; igual | |

Tabela do λ no Sul (|viés| mediano):

| λ | Automáticas (conferência) | ANA (44) | ANA sem as 7 (37), viés do total |
|---|---|---|---|
| 0 (V1.7) | 8,0% | 17,1% | −10,1% |
| 0,25 | 9,8% | 15,6% | −7,9% |
| 0,5 | 12,5% | 14,6% | −5,7% |
| 0,75 | 14,7% | 14,9% | −3,5% |
| 1 (V1.8) | 16,6% | 15,5% | −1,2% |

**Aplicando a regra:** ✅ Pλ no NE e no CO. ⚠️ No Sul as duas redes discordam em cerca de 12% do total de 2026; tratar
individualmente: colocação tripla para precipitação (automáticas × ANA × SAB; Roebeling et al., 2012; Massari et al.,
2017) para saber qual rede erra, antes de escolher λ. O P1 (automáticas 2000–2026) e o P2 (ANA 1961–2025) na fila medem
de novo.

### B7. Motor com o EQM (mapeamento de quantis; K19 D5, teste 2024–2025, 150 pixels)
| Variável | Erro atual → EQM | Diferença | Leitura |
|---|---|---|---|
| temperatura máxima do ar | 1,10 → 1,03 °C | −0,07 °C (−6%) | ✅ |
| temperatura mínima do ar | 0,79 → 0,78 °C | −0,01 °C (−1%) | ✅ (pequeno) |
| umidade relativa do ar | 4,40 → 3,42 p.p.; razão dos desvios 1,24 → 1,03 | −0,98 p.p. (−22%) | ✅ |
| radiação solar | 2,34 → 2,19 MJ/m²/dia | −0,15 (−7%) | ✅ |
| velocidade do vento a 2 m | 0,363 → 0,239 m/s; razão 1,71 → 1,19 | −0,124 m/s (−34%) | ✅ |
| precipitação | 4,01 → 4,24 mm/dia | +0,23 mm/dia (+6%) | ⚠️ fica como está |
| vento, viés na K21 (08/11) | +0,085 → +0,107 m/s | +0,022 m/s (+26%) | ⚠️ conciliar |

**Aplicando a regra:** ✅ EQM nas 5 variáveis. ⚠️ Precipitação: manter a correção atual. ⚠️ Vento: o erro cai 34%,
mas o viés sobe 26% na K21; tratar individualmente, com quantis por delta (QDM, Cannon et al., 2015) ou EQM com ajuste
do viés médio (Gudmundsson et al., 2012), conferido em período fora do ajuste.

### B8. Divisão do escoamento total corrigido em superficial e subsuperficial
⏳ Espera o B5 do D37 (fluxo de base Lyne-Hollick, α = 0,925, 3 passadas), na fila.

### B9. Formato e armazenamento do SAB_V2
Estimativa: ~10 MB por dia (16 bandas, 394 × 394 pixels) → ~240 GB sem compressão para ~24 mil dias. Opções: só as
bandas que mudam, ou um arquivo por ano. Antes: conferir a cota do projeto `clima-492922`. Sem métrica: decisão
de construção.

### B10. Troca da fonte ERA5-Land → BR-DWGD na previsão
Regra decidida (emenda 3 do D37), mas o motor está com ela desligada (`DATA_LIMITE_PROTECAO = '2025-12-31'`,
`CONVERTER_EM_DEFINITIVO = False`). ⏳ Depende de o BR-DWGD publicar 2026 e de refazer o teste nele.

### B11. V1.8 diária no SAB_V1 (dias novos de 2026 ainda saem como V1.7)
Prova de 07/12 01h36 (`SAB_SIM/V18D_PROVA` × V18S, dias 10/11 e 20/11): **maior diferença 0,00** (tolerância 0,001) em
todas as bandas. ✅ Pronta; falta o "pode gravar".

### B12. Vigia da fila
Avisa por e-mail a cada 3 h sobre as mesmas 5 rodadas presas (17 h e 27 h no aviso de 06/12 21h53). O GitHub recusou
cancelar (409) e apagar (403). Proposta: avisar uma vez por rodada.

---

## 3. Pioras ainda abertas (fora do B), pela mesma regra
| Onde | Antes → depois | Situação | Tratamento individual proposto |
|---|---|---|---|
| velocidade do vento a 2 m, KGE do conjunto | 0,47 → 0,41 (−0,06) | nenhum tratamento passou (Wa, Wr, Wra); por estação não piora (0,23 → 0,24) | EQM do motor (B7) em 2026+; no histórico, homogeneização (B3) |
| escoamento, 57 de 240 bacias; NSE mensal do NE | −0,30 → −0,60 (−0,30) | nenhuma região hidrográfica piora na mediana | série mensal das bacias na fila |
| escoamento na grade (M2 inteiro) | 12,0% dos pixel-meses cortados pela física | M7reg passou nas duas metades (cortado ≤ 3,0%) | ⏳ relatório do SAB_SIM |
| precipitação, correlação dos extremos (X7reg) | 0,432 → 0,420 (−0,012) | dentro da margem | conferir antes de 2000 (P2) |

---

## 4. O que espera a fila (só leitura, salvo o SAB_SIM)
| Resultado | Decide | Situação às 02h40 de 07/12 |
|---|---|---|
| A0 alinhamento | se as comparações por ponto valem | na fila |
| P1/P2/P2A precipitação | B4, B6, X7reg antes de 2000 | na fila |
| M1 automáticas, todas as variáveis | temperaturas, umidade relativa, vento, radiação no V2 | na fila |
| U umidade do solo (SMAP diário, L4, GLDAS) | B1, B2, U0b antes de 2015 | células prontas (7.841); resto na fila |
| T4 (GLEAM e MOD16) e T5 (GLEAM 4.3a) | T2 na grade, transpiração | rodando |
| S1/S2 temperaturas do solo e de superfície | entram no V2? | na fila |
| B5 fluxo de base | B8 | na fila |
| D1 regras físicas das derivadas | amplitude térmica, déficit hídrico, precipitação efetiva | na fila |
| M7reg no SAB_SIM | escoamento por região no V2 | na fila |
| F1–F3 previsão | previsão no V2 | ≥ 30 emissões: ~06/01/2027 |
| D8 previsão GFS | previsão | ~23–26/12 |

---

## 5. Resumo do que pode ser executado já pela regra (cada um pede o "pode")
1. B2: encerrar sem correção (não há degrau do SAB).
2. B3: corrigir os 3 degraus do vento que melhoram (CO 2000-10, Sul 1969-10, Sul 2006-01) no V2; os 2 outros, tratamento individual.
3. B5: tirar as 28 estações das medidas.
4. B7: EQM no motor para temperaturas máxima e mínima do ar, umidade relativa do ar e radiação solar; vento depois de conciliar com a K21.
5. B11: gravar a V1.8 diária.
6. B1: U0b em 2001–2025 onde não há veto; U0bc testado no Norte e no muito úmido.
7. B6: Pλ no NE e no CO; Sul depois da colocação tripla.
