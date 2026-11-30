# Estatísticas do SAB: diário × mensal, do histórico à previsão

Atualizado em **30/11/2026, 16h30 (Brasília)**. Cada número traz a referência e de onde veio. **⏳** = em análise (o
protocolo indicado preenche). Atualizado pelas conferências automáticas. Os nomes das variáveis são os do dicionário
do SAB (`00_Dicionario_Variaveis_SAB`).

**Como ler:** *viés* = SAB − referência (ou SAB ÷ referência − 1, em %); *r* = correlação (1 = acompanha perfeitamente);
*r anom.* = correlação das anomalias (sem o ciclo do ano: mede se o SAB acerta os desvios, não só as estações do ano);
*EMA* = erro médio absoluto; *KGE* = índice usado para vazão de rios (1 = perfeito). No **diário** o erro é sempre maior
que no **mensal**: no mês os erros de cada dia se compensam.

**Referências:** estações (INMET), pluviômetros (ANA), satélites (CHIRPS, SMAP, MODIS, MOD16) e produtos de modelo
(TerraClimate, GLDAS, GLEAM). Contra produtos de modelo, r baixo pode ser da própria referência (ex.: radiação e
velocidade do vento do TerraClimate); estações e pluviômetros são a verdade de campo.

## 1. Histórico (1961–2025)

| Variável | Escala | Referência | Viés | r / r anom. | Erro | Fonte |
|---|---|---|---|---|---|---|
| **Precipitação** | Diário | Postos (validação cruzada do BR-DWGD, 1961–2020) | 0,004 mm/dia | r 0,65 (Amazônia 0,38) | RMSE 8,2 mm | Xavier et al. 2022 |
| | Diário | 16.652 pluviômetros da ANA, 1961–2025 | ⏳ | ⏳ (+ acerto de dia chuvoso) | ⏳ EMA | D17 |
| | Diário | 626 estações convencionais do INMET | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | 1.279 pluviômetros da ANA, 2020–2024 | −0,6% | — | — | D1 |
| | Mensal | CHIRPS, por década 1981–2025 | −0,5% a −4,3% | r anom. 0,87–0,97 | — | validar_historico |
| | Mensal | TerraClimate, por década 1961–2025 | −2,5% a +2,9% (até 2020) | r anom. 0,81–0,94 | — | validar_historico |
| **Temperatura máxima do ar** | Diário | 626 estações convencionais do INMET | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | +0,01 °C | — | — | D6 |
| | Mensal | TerraClimate, por década | (nível da referência) | r anom. 0,79–0,96 | — | validar_historico |
| **Temperatura mínima do ar** | Diário | INMET convencionais | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | +0,02 °C | — | — | D6 |
| | Mensal | TerraClimate, por década | (nível da referência) | r anom. 0,60–0,91 | — | validar_historico |
| **Amplitude térmica** | Diário / Mensal | (derivada das temperaturas máxima e mínima) | ⏳ | ⏳ | ⏳ | D23 |
| **Umidade relativa do ar** | Diário | INMET convencionais | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | +0,2 ponto | — | — | D6 |
| **Déficit de pressão de vapor (DPV)** | Diário | INMET convencionais | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | −0,01 kPa | — | — | D6 |
| | Mensal | TerraClimate | — | r anom. 0,26–0,97 (mediana 0,63) | — | validar_historico |
| **Radiação solar** | Diário | INMET convencionais (pela insolação) | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | −1,6% | — | — | D6 |
| | Mensal | TerraClimate | — | r anom. 0,09–0,78 (mediana 0,67) | — | validar_historico |
| **Velocidade do vento a 2 m** | Diário | INMET convencionais | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | −2,7% | — | — | D6 |
| | Mensal | TerraClimate | — | r anom. −0,12–0,81 (mediana 0,70) | — | validar_historico |
| **Evapotranspiração de referência (ETo)** | Diário | INMET convencionais (FAO-56 com os dados da estação) | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Estações automáticas do INMET (2025) | −0,6% | — | — | D6 |
| | Mensal | TerraClimate | — | r anom. 0,47–0,88 (mediana 0,81) | — | validar_historico |
| **Evapotranspiração real** | Mensal | MOD16, 2016–2021 | −8% | r anom. 0,47 (Norte 0,06) | — | validar_solo_folha |
| | Mensal | TerraClimate, por década | — | r anom. 0,53–0,88 (mediana 0,66) | — | validar_historico |
| | Mensal | GLEAM (897 bacias), 1980–2018 | ⏳ | ⏳ | ⏳ | D14 |
| | Anual | Balanço das bacias (precipitação − vazão) | ⏳ | — | ⏳ | D14 |
| **Transpiração** | Mensal | (parte da evapotranspiração real) | ⏳ | ⏳ | ⏳ | D14 |
| **Déficit hídrico** | Mensal | (ETo − evapotranspiração real) | segue as duas | — | — | — |
| **Umidade volumétrica do solo 0–5 cm** | Diário | Satélite SMAP L3 (2015–2026) | −0,038 m³/m³ (Norte −0,081) | r 0,63; r anom. 0,37 (Norte 0,21) | ubRMSE 0,126 | D13 etapa A |
| | Mensal | Satélite SMAP (2016–2021) | −0,02 m³/m³ | r anom. 0,89 (Norte 0,42) | — | validar_solo_folha |
| | Mensal | GLDAS, por década 1961–2025 | — | r anom. 0,53–0,86 | — | multifonte |
| **Umidade volumétrica do solo 0–100 cm** | Diário | SMAP L4 zona de raízes | ⏳ | ⏳ | ⏳ | D13 etapa B |
| | Mensal | TerraClimate, por década | — | r anom. 0,57–0,98 (mediana 0,70) | — | validar_historico |
| **Temperatura de superfície (folha)** | Diário | MODIS (dia e noite), 2002–2026 | ⏳ | ⏳ | ⏳ | D15 (tabela diária a acrescentar) |
| | Mensal | MODIS (dia), 2016–2021 | −7 °C (horários diferentes) | r anom. 0,80 | — | validar_solo_folha |
| **Temperatura do solo** | Diário | MODIS (noite), 2002–2026 | ⏳ | ⏳ | ⏳ | D15 (tabela diária a acrescentar) |
| | Mensal | MODIS (noite), 2016–2021 | +6,8 °C (horários diferentes) | r anom. 0,80 | — | validar_solo_folha |
| **Escoamento superficial + subsuperficial** | Mensal | Vazão de 512 rios, 1981–2018 (hoje) | −35% | KGE 0,31 | — | D9 |
| | Mensal | Idem, com a correção E3 + R2 | −17% | KGE 0,44 | — | D9/D11 |
| | Mensal | Idem, modelo treinado | ⏳ | ⏳ | — | D12 |
| | Mensal | TerraClimate, por década | — | r anom. 0,18–0,79 (mediana 0,65) | — | validar_historico |
| | Diário | (rios respondem com atraso de dias: a régua diária não é usada) | — | — | — | — |
| **Escoamento superficial > precipitação** | Diário | Própria precipitação do SAB | 21% dos dias (hoje) → 0% (E3) | — | — | D9 |
| **Precipitação efetiva** | Diário | (precipitação − escoamento superficial) | nunca negativa com o E3 | — | — | D9 |

## 2. 2026 (ERA5 calibrado, V1.7 gravada; V1.8 = correção aprovada, ainda não gravada)

| Variável | Escala | Referência | V1.7 | V1.8 | Fonte |
|---|---|---|---|---|---|
| Precipitação | Mensal | 1.964 pluviômetros da ANA | −5% (NE −16%, CO −12%) | −0,1 ponto | D5 |
| Precipitação | Mensal | 139 automáticas do INMET | −6,0% | +3,8% | D6 |
| Precipitação | Diário | Pluviômetros da ANA | ⏳ | ⏳ (com e sem fusão) | D17 / D21 |
| Temperatura máxima / mínima do ar | Mensal | ~336 automáticas do INMET | +0,1 / −0,1 °C | igual | D6 |
| Umidade relativa do ar | Mensal | INMET | −1,5 ponto | igual | D6 |
| Déficit de pressão de vapor | Mensal | INMET | +0,04 kPa | igual | D6 |
| Radiação solar | Mensal | INMET | +1,4% (Norte +6,4%) | Norte × 0,941 | D6 |
| Velocidade do vento a 2 m | Mensal | INMET | +3,2% (Nordeste +23%) | Nordeste × 0,825 | D6 |
| Evapotranspiração de referência | Mensal | INMET | +0,4% (N +5,5%, NE +8,7%) | refeita | D6 |
| As 8 acima | Diário | INMET convencionais 2026 | ⏳ | ⏳ | D23 |
| Temperatura do solo e de superfície | Mensal | GLDAS / MODIS (2026 − 2022–24) | −0,8 °C / +1,6 °C (discordam: fica) | — | D15 |

## 3. Previsão

| Horizonte | Escala | O que mede | Resultado | Fonte |
|---|---|---|---|---|
| 1–15 dias (GFS) | Diário | EMA por prazo contra o dia ERA5 que a substitui | ⏳ (conferência começou em 22/11) | D8 |
| 1–15 dias | Diário | Temperatura máxima do ar na emenda ERA5 → GFS | salto de +1,5 °C (tolerância ±2) | simulação V1.8 |
| 1–15 dias | Diário | Temperatura do solo e de superfície (hoje vazias) | regressão erra 0,4–0,7 × a persistência (entradas perfeitas) | D15 fase 1 |
| 1–15 dias | Diário | Umidade volumétrica do solo | trava no teto em ~50% dos dias | D13 etapa A |
| 16–31 dias | Quinzena | Células região × estação aprovadas | T. mínima 13/20; T. máxima 8/20; precipitação 2/20 | rodada 2 |
| 31–90 dias | Mês | Idem | T. mínima 11–12/20; T. máxima 4–6/20; precipitação 2–3/20 | rodada 2 |

---

## 4. Resumo para interpretar

**Legenda:** 🟢 confiável · 🟡 usar com cuidado · 🔴 com defeito conhecido (sendo corrigido) · ⏳ em análise

### Semáforo das 19 variáveis

| Variável | Histórico diário | Histórico mensal | 2026 (mensal) | Previsão 1–15 dias | Em uma frase |
|---|---|---|---|---|---|
| Precipitação | 🟡 r 0,65 | 🟢 viés −0,6% | 🟢 com a V1.8 | ⏳ | Ótima no total do mês; no dia, a precipitação de um ponto é difícil para qualquer grade |
| Precipitação efetiva | 🟢 com o E3 | 🟢 | 🟢 | ⏳ | Segue a precipitação e o escoamento corrigido |
| Escoamento superficial | 🔴 21% dos dias acima da precipitação | 🔴 → 🟡 com a correção | 🔴 → 🟡 | — | Corrigido (E3): nunca mais acima da precipitação |
| Escoamento subsuperficial | 🔴 ~9% do ERA5 | 🔴 → 🟡 com a correção | 🔴 → 🟡 | — | Corrigido (R2); modelo treinado com rios em teste (D12) |
| Temperatura máxima do ar | ⏳ D23 | 🟢 +0,01 °C; r 0,79–0,96 | 🟢 +0,1 °C | ⏳ (salto de +1,5 °C na emenda) | Muito confiável |
| Temperatura mínima do ar | ⏳ D23 | 🟢 +0,02 °C; r 0,60–0,91 | 🟢 −0,1 °C | ⏳ | Muito confiável |
| Amplitude térmica | ⏳ D23 | 🟢 (das duas acima) | 🟢 | ⏳ | Segue as temperaturas |
| Temperatura do solo | ⏳ D15 | 🟢 ritmo r 0,80 | 🟢 (nível fica) | 🔴 vazia hoje | Boa no histórico; previsão vai ser preenchida |
| Temperatura de superfície (folha) | ⏳ D15 | 🟢 ritmo r 0,80 | 🟢 (nível fica) | 🔴 vazia hoje | Idem |
| Umidade relativa do ar | ⏳ D23 | 🟢 +0,2 ponto | 🟢 −1,5 ponto | ⏳ | Muito confiável |
| Velocidade do vento a 2 m | ⏳ D23 | 🟢 −2,7% | 🟢 com a V1.8 | ⏳ | Confiável; Nordeste corrigido em 2026 |
| Radiação solar | ⏳ D23 | 🟢 −1,6% | 🟢 com a V1.8 | ⏳ | Confiável; Norte corrigido em 2026 |
| Déficit de pressão de vapor | ⏳ D23 | 🟢 −0,01 kPa | 🟢 +0,04 kPa | ⏳ | Muito confiável |
| Evapotranspiração de referência (ETo) | ⏳ D23 | 🟢 −0,6% | 🟢 com a V1.8 | ⏳ | Confiável |
| Evapotranspiração real | — | 🟡 r 0,47 (Norte 🔴 0,06) | 🟡 | — | Usar como índice; teste contra o balanço das bacias (D14) |
| Transpiração | — | 🟡 (parte da evapotranspiração real) | 🟡 | — | Idem (D14) |
| Déficit hídrico | — | 🟡 (segue a evapotranspiração real) | 🟡 | — | Melhora junto com a evapotranspiração real |
| Umidade volumétrica do solo 0–5 cm | 🔴 r anom. 0,37 | 🟡 r anom. 0,89 (Norte 0,42) | 🔴 teto | 🔴 trava em ~50% dos dias | Correção obrigatória (D13) |
| Umidade volumétrica do solo 0–100 cm | 🔴 teto | 🟡 r 0,57–0,98 | 🔴 teto | 🔴 parada | Correção obrigatória (D13) |

### Diário × mensal: o quanto o SAB acompanha a referência (correlação, 0 a 1)

Mensal: mediana no Brasil contra a melhor referência disponível. Diário: ⏳ = o D23 (estações do INMET), o D15
(satélite MODIS) ou o D13 (satélite SMAP) preenche.

| Variável | Diário | | Mensal | |
|---|---|---|---|---|
| Precipitação | 0,65 | `█████████████░░░░░░░` | 0,97 | `███████████████████░` |
| Temperatura máxima do ar | ⏳ D23 | | 0,89 | `██████████████████░░` |
| Temperatura mínima do ar | ⏳ D23 | | 0,79 | `████████████████░░░░` |
| Amplitude térmica | ⏳ D23 | | ⏳ D23 | |
| Umidade relativa do ar | ⏳ D23 | | ⏳ D23 | |
| Déficit de pressão de vapor | ⏳ D23 | | 0,63 | `█████████████░░░░░░░` |
| Radiação solar | ⏳ D23 | | 0,67 | `█████████████░░░░░░░` |
| Velocidade do vento a 2 m | ⏳ D23 | | 0,70 | `██████████████░░░░░░` |
| Evapotranspiração de referência | ⏳ D23 | | 0,81 | `████████████████░░░░` |
| Evapotranspiração real | — | | 0,66 | `█████████████░░░░░░░` |
| Transpiração | — | | ⏳ D14 | |
| Déficit hídrico | — | | ⏳ D14 | |
| Temperatura do solo | ⏳ D15 | | 0,80 | `████████████████░░░░` |
| Temperatura de superfície (folha) | ⏳ D15 | | 0,80 | `████████████████░░░░` |
| Umidade volumétrica do solo 0–5 cm | 0,63 (variações 0,37) | `█████████████░░░░░░░` | 0,89 | `██████████████████░░` |
| Umidade volumétrica do solo 0–100 cm | ⏳ D13 | | 0,70 | `██████████████░░░░░░` |
| Escoamento superficial + subsuperficial | (não se mede no dia) | | 0,65 | `█████████████░░░░░░░` |
| Precipitação efetiva | — | | (segue a precipitação) | |

Para radiação, vento e déficit de pressão de vapor, o mensal acima é contra o TerraClimate (produto de modelo, cujo
próprio erro baixa o r); contra as estações, o viés mensal é de −1,6%, −2,7% e −0,01 kPa (D6), e o D23 dará o r.

**Como interpretar:**
1. **No mês, as variáveis do tempo acompanham bem a realidade** (r ≈ 0,65 a 0,97). É a escala certa para clima, safra,
   balanço hídrico e comparação entre anos.
2. **No dia, o erro é maior para todo produto em grade**, porque o pixel tem ~11 km e a estação mede um ponto. Para uso
   diário (ex.: dia de precipitação para plantio), use a informação como tendência da região, não como a medida exata do
   sítio.
3. **As variáveis com defeito confirmado já estão sendo corrigidas:** escoamento (corrigido), umidade volumétrica do
   solo (método sendo escolhido) e evapotranspiração real (em teste). Até a correção entrar, use-as com o aviso do
   dicionário.
4. **A previsão de 1 a 15 dias ainda está sendo medida** (D8): os números entram aqui conforme os dias previstos são
   conferidos com o dado real.
