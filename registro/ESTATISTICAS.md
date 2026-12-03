# Estatísticas do SAB: diário × mensal, do histórico à previsão

Atualizado em **03/12/2026, 18h50 (Brasília)**, com os testes concluídos até hoje (D12, D13, D14, D17, D21, D22, D23 e
a emenda 1, os testes em dados nunca vistos do D24 e os valores da V1.8 de `registro/VALORES_ATUAIS_E_V18.md`). Cada
número traz a referência e o arquivo de onde veio. **⏳** = ainda sem teste. Os nomes das variáveis são os do
dicionário do SAB (`00_Dicionario_Variaveis_SAB`). O quadro "Validação" da página de pedido e o inventário
`registro/VALIDACOES_SAB.md` saem de `pesquisa/quadro_validacoes.py`.

**Como ler:** *viés* = SAB − referência (ou SAB ÷ referência − 1, em %); *r* = correlação (1 = acompanha perfeitamente);
*r anom.* = correlação das anomalias (sem o ciclo do ano: mede se o SAB acerta os desvios, não só as estações do ano);
*EMA* = erro médio absoluto; *KGE* = índice usado para vazão de rios (1 = perfeito); *detecção* = parte dos dias com
precipitação na estação que o SAB também marca; *alarme falso* = parte dos dias marcados pelo SAB que a estação não
teve. No **diário** o erro é sempre maior que no **mensal**: no mês os erros de cada dia se compensam.

**Referências:** estações (INMET), pluviômetros (ANA), vazão dos rios (CAMELS-BR e ANA), satélites (CHIRPS, SMAP, MODIS,
MOD16) e produtos de modelo (TerraClimate, GLDAS, GLEAM). Contra produtos de modelo, r baixo pode ser da própria
referência; estações e pluviômetros são a verdade de campo.

**Ressalva de 1961–2025:** o BR-DWGD (a base do SAB nesse período) foi interpolado a partir das estações do INMET e de
parte dos postos da ANA. Contra essas mesmas estações a comparação **não é independente** e mostra o melhor caso. A
comparação independente é a de 2026 (seção 2), a validação cruzada de Xavier et al. (2022), os satélites e a vazão dos
rios.

## 1. Histórico (1961–2025)

| Variável | Escala | Referência | Viés | r / r anom. | Erro | Fonte |
|---|---|---|---|---|---|---|
| **Precipitação** | Diário | Postos fora da interpolação (validação cruzada do BR-DWGD, 1961–2020) | 0,004 mm/dia | r 0,65 (Amazônia 0,38) | RMSE 8,2 mm | Xavier et al. 2022 |
| | Diário | 7.929 pluviômetros da ANA, 1961–2025 | −0,1% | r 0,76; detecção ≥ 1 mm 93% (alarme falso 40%); ≥ 10 mm 69% (34%) | EMA 2,7 mm | `resultados_d17/RESULTADOS.md` |
| | Diário | 569 estações convencionais do INMET, 1961–2026 | −0,12 mm/dia (−2,9%) | r 0,78; r anom. 0,76; detecção ≥ 1 mm 91% (alarme falso 34%); ≥ 10 mm 71% (33%) | EMA 2,71 mm; RMSE 6,87 mm | `resultados_d23/RESULTADOS.md` |
| | Diário (extremos) | 7.929 pluviômetros da ANA | total 0%; máximo de 1 dia −25%; percentil 99 −35% | — | — | D17 (a grade de 11 km suaviza o ponto: só o efeito da área já dá −11%) |
| | Diário | Outras 6 bases nas mesmas estações (CHIRPS, ERA5-Land, GLDAS, IMERG, PERSIANN, NASA POWER) | — | r do SAB 0,72–0,85 × das bases 0,28–0,53 | — | `resultados_d23/BASES.md` |
| | Mensal | 568 estações convencionais do INMET | −3,59 mm/mês (−2,9%) | r 0,93; r anom. 0,84 | EMA 26,96 mm/mês | D23 |
| | Mensal | 7.929 pluviômetros da ANA | 0,0% | r 0,92 | EMA 25 mm/mês | D17 |
| | Mensal | 1.279 pluviômetros estáveis da ANA, 2010–2024 | −0,6% (IC 95%: −1,1% a 0,0%) | — | — | `resultados_decisiva/RESULTADOS_D1.md` |
| | Mensal | CHIRPS, por década 1981–2025 | −0,5% a −4,3% | r anom. 0,87–0,97 | — | validar_historico |
| | Mensal | TerraClimate, por década 1961–2025 | −2,5% a +2,9% (até 2020) | r anom. 0,81–0,94 | — | validar_historico |
| **Temperatura máxima do ar** | Diário | 561 estações convencionais do INMET | −0,11 °C | r 0,99; r anom. 0,98 | EMA 0,33 °C | D23 |
| | Mensal | Idem | −0,12 °C | r 0,99; r anom. 0,96 | EMA 0,31 °C | D23 |
| | Mensal | TerraClimate, por década | (nível da referência) | r anom. 0,79–0,96 | — | validar_historico |
| **Temperatura mínima do ar** | Diário | 563 estações convencionais do INMET | 0,00 °C | r 0,98; r anom. 0,95 | EMA 0,38 °C | D23 |
| | Mensal | Idem | 0,00 °C | r 0,98; r anom. 0,88 | EMA 0,35 °C | D23 |
| | Mensal | TerraClimate, por década | (nível da referência) | r anom. 0,60–0,91 | — | validar_historico |
| **Amplitude térmica** | Diário / Mensal | (derivada das temperaturas máxima e mínima, não testada à parte) | segue as duas | — | — | — |
| **Umidade relativa do ar** | Diário | 555 estações convencionais do INMET | −0,52 ponto | r 0,89; r anom. 0,84 | EMA 4,51 pontos | D23 |
| | Mensal | Idem | −0,51 ponto | r 0,91; r anom. 0,77 | EMA 3,28 pontos | D23 |
| **Déficit de pressão de vapor (DPV)** | Diário | 545 estações convencionais do INMET | +0,01 kPa | r 0,93; r anom. 0,88 | EMA 0,15 kPa | D23 |
| | Mensal | Idem | 0,00 kPa | r 0,94; r anom. 0,83 | EMA 0,11 kPa | D23 |
| | Mensal | TerraClimate | — | r anom. 0,26–0,97 (mediana 0,63) | — | validar_historico |
| **Radiação solar** | Diário | 445 estações convencionais do INMET (pela insolação) | −0,08 MJ/m² (−0,5%) | r 0,91; r anom. 0,88 | EMA 1,62 MJ/m² | D23 |
| | Mensal | Idem | −0,09 MJ/m²/dia (−0,5%) | r 0,96; r anom. 0,87 | EMA 0,74 MJ/m²/dia | D23 |
| | Mensal | TerraClimate | — | r anom. 0,09–0,78 (mediana 0,67) | — | validar_historico |
| **Velocidade do vento a 2 m** | Diário | 544 estações convencionais do INMET | +0,01 m/s (+0,9%) | r 0,69; r anom. 0,56 | EMA 0,57 m/s | D23 |
| | Mensal | Idem | +0,01 m/s (+0,8%) | r 0,75; r anom. 0,49 | EMA 0,42 m/s | D23 |
| | Mensal | TerraClimate | — | r anom. −0,12–0,81 (mediana 0,70) | — | validar_historico |
| **Evapotranspiração de referência (ETo)** | Diário | 425 estações convencionais do INMET (FAO-56 com os dados da estação) | +0,03 mm (+0,8%) | r 0,93; r anom. 0,88 | EMA 0,38 mm | D23 |
| | Mensal | Idem | +0,03 mm/dia (+0,7%) | r 0,96; r anom. 0,84 | EMA 0,22 mm/dia | D23 |
| | Mensal | TerraClimate | — | r anom. 0,47–0,88 (mediana 0,81) | — | validar_historico |
| **Evapotranspiração real** | Mensal | MOD16, 2016–2021 | −8% | r anom. 0,47 (Norte 0,06) | — | validar_solo_folha |
| | Mensal | TerraClimate, por década | — | r anom. 0,53–0,88 (mediana 0,66) | — | validar_historico |
| | Mensal | GLEAM, por região | — | r anom. 0,55 (Norte) a 0,75 (Centro-Oeste) | — | `resultados_d14/RESULTADOS.md` |
| | Anual | Balanço das bacias (precipitação − vazão), CAMELS 1961–2018 | — | — | \|viés\| mediano 8,4% (o T2 daria 4,4%; não adotado na V1) | D14 |
| | Anual | Balanço de 441 bacias da ANA, 2019/20–2024/25 (nunca vistos) | 939 × 939 mm/ano (mediana, 0%) | — | \|viés\| mediano por bacia 11,2% (T2: 5,5% → **adotado no SAB_V2**) | `resultados_d14/V4.md` |
| **Transpiração** | Mensal | (parte da evapotranspiração real, não testada à parte) | segue a evapotranspiração real | — | — | — |
| **Déficit hídrico** | Mensal | (ETo − evapotranspiração real) | segue as duas | — | — | — |
| **Balanço hídrico das bacias** | Anual | Precipitação − evapotranspiração real − escoamento − variação da água do solo | resíduo mediano 40 mm/ano (+3% da precipitação; Norte 212 mm, +11%; Sul 12 mm, +1%) | — | — | `resultados_d22/ETAPA_A.md` (fechar o balanço piorou os rios: fica o B0) |
| **Umidade volumétrica do solo 0–5 cm** | Diário | Satélite SMAP L3 (2015–2026) | −0,038 m³/m³ (Norte −0,081) | r 0,63; r anom. 0,37 (Norte 0,21) | ubRMSE 0,126 | D13 etapa A |
| | Diário | SMAP L3, teste 2021–2025 (calibração 2015–2020) | −0,040 m³/m³ | r anom. 0,42 | ubRMSE 0,125 | `resultados_d13/ETAPA_B.md` |
| | Mensal | Satélite SMAP (2016–2021) | −0,02 m³/m³ | r anom. 0,89 (Norte 0,42) | — | validar_solo_folha |
| | Mensal | GLDAS, por década 1961–2025 | — | r anom. 0,53–0,86 | — | multifonte |
| **Umidade volumétrica do solo 0–100 cm** | Diário | sem referência independente (o SMAP L4 é modelo e calibra a correção) | — | — | — | D13 |
| | Mensal | TerraClimate, por década | — | r anom. 0,57–0,98 (mediana 0,70) | — | validar_historico |
| **Temperatura de superfície (folha)** | Diário | MODIS (dia e noite), 2002–2026 | ⏳ | ⏳ | ⏳ | D15 (tabela diária ainda não feita) |
| | Mensal | MODIS (dia), 2016–2021 | −7 °C (horários diferentes) | r anom. 0,80 | — | validar_solo_folha |
| **Temperatura do solo** | Diário | MODIS (noite), 2002–2026 | ⏳ | ⏳ | ⏳ | D15 (tabela diária ainda não feita) |
| | Mensal | MODIS (noite), 2016–2021 | +6,8 °C (horários diferentes) | r anom. 0,80 | — | validar_solo_folha |
| **Escoamento superficial + subsuperficial** | Mensal | Vazão de 512 rios (CAMELS-BR), 1981–2018, versão entregue | −35% | KGE 0,31 | — | D9 |
| | Mensal | Idem, com a correção E3 + R2 | −17% | KGE 0,44 | — | D9/D11 |
| | Mensal | Idem, modelo treinado com a vazão (M2) | — | KGE 0,74 | — | D12 (piora a Amazônia e o Nordeste atlântico: **fica o M0**) |
| | Mensal | Vazão de 439 rios da ANA, 2019–2025 (nunca vistos) | \|viés\| mediano 30% (M2: 17%) | KGE 0,45 (M2: 0,67) | — | `resultados_d12/V4.md` (Parnaíba piora com o M2: **fica o M0**) |
| | Mensal | TerraClimate, por década | — | r anom. 0,18–0,79 (mediana 0,65) | — | validar_historico |
| | Diário | (os rios respondem com atraso de dias: a régua diária não é usada) | — | — | — | — |
| **Escoamento superficial > precipitação** | Diário | Própria precipitação do SAB | 21% dos dias (versão entregue) → 0% (E3) | — | — | D9 |
| **Precipitação efetiva** | Diário | (precipitação − escoamento superficial) | nunca negativa com o E3 | — | — | D9 |

## 2. 2026 (ERA5-Land calibrado: V1.7 gravada; V1.8 = correção em avaliação, ainda não gravada)

Comparação independente: as estações e os postos de 2026 não entram no ERA5-Land. Na V1.8, a radiação solar e a
umidade do solo ficaram sem correção (λ 0 no `pesquisa/resultados_cascata/DECISAO_V18.md`); os números antigos da V1.8 (D5/D6: radiação
Norte × 0,941, precipitação −0,1 ponto e +3,8%) foram substituídos pelos da cascata.

| Variável | Escala | Referência | V1.7 (gravada) | V1.8 (em avaliação) | Fonte |
|---|---|---|---|---|---|
| Precipitação | Mensal | 452 estações automáticas do INMET | 116,7 × 124,4 mm/mês (−6,2%) | 123,5 mm/mês (−0,7%) | `registro/VALORES_ATUAIS_E_V18.md` |
| Precipitação | Mensal | 60 estações convencionais do INMET | 118,3 × 133,8 mm/mês (−11,6%) | 124,6 mm/mês (−6,9%) | idem |
| Precipitação | Mensal | 45 pluviômetros telemétricos da ANA no Sul | 161,3 × 167,7 mm/mês (−3,8%) | 177,3 mm/mês (+5,8%) | idem; D32 |
| Precipitação | Mensal | 50 estações convencionais do INMET (D23) | −16,5 mm/mês (−13,4%); r 0,81 | — | `resultados_d23/medidas.csv` |
| Precipitação | Diário | 106 estações convencionais do INMET | −0,70 mm/dia (−15,5%); r 0,42; detecção ≥ 1 mm 80% (alarme falso 43%); ≥ 10 mm 41% (54%) | — | D23 |
| Precipitação | Diário | Pluviômetros da ANA, por região | EMA de 4,10 mm/dia (Nordeste) a 8,70 mm/dia (Norte) | a fusão com os postos (F1/F2) não foi adotada: fica o F0 | `resultados_d21/RESULTADOS.md`; D24 |
| Precipitação | Total jan–set | Satélite CHIRPS | 1.187 × 1.260 mm (−5,8%); correlação espacial 0,83 | — | `resultados_2026/RESULTADOS.md` |
| Temperatura máxima do ar | Diário / Mensal | Estações convencionais do INMET | −0,23 °C, EMA 1,16 °C, r 0,93 / −0,20 °C, r 0,98 | igual | D23 |
| Temperatura mínima do ar | Diário / Mensal | Idem | −0,06 °C, EMA 1,27 °C, r 0,88 / −0,17 °C, r 0,92 | igual | D23 |
| Temperatura máxima / mínima do ar | Mensal | ~336 estações automáticas do INMET | +0,1 / −0,1 °C | igual | D6 |
| Umidade relativa do ar | Diário / Mensal | Estações convencionais do INMET | −3,4 pontos, EMA 6,8 pontos, r 0,80 / −3,1 pontos, r 0,86 | igual | D23 |
| Déficit de pressão de vapor | Diário / Mensal | Idem | +0,10 kPa, EMA 0,27 kPa, r 0,83 / +0,07 kPa, r 0,89 | igual | D23 |
| Radiação solar | Média do período | 49 estações convencionais do INMET | 18,35 × 18,13 MJ/m²/dia (+1,2%; Norte +5,0%); r 0,78 | igual (sem correção) | VALORES_ATUAIS_E_V18 |
| Velocidade do vento a 2 m | Média do período | 61 estações convencionais do INMET | 1,37 × 1,14 m/s (+21,0%; Nordeste 1,98 × 1,62 m/s, +22,6%); r 0,42 | 1,27 m/s (+11,6%; Nordeste 1,66 m/s, +2,7%) | idem |
| Evapotranspiração de referência | Média do período | 29 estações convencionais do INMET | 4,19 × 4,01 mm/dia (+4,5%); r 0,84 | ≈ 4,15 mm/dia (≈ +3,4%) | idem |
| Escoamento superficial + subsuperficial | Total do período | Vazão de 240 rios da ANA | 154,7 × 247,6 mm (mediana do viés por bacia −41,1%) | ≈ 208,5 mm (≈ −17,4%) | idem |
| Umidade volumétrica do solo 0–5 cm | Média do período | Satélite SMAP L3, 1.989 pixels | 0,252 × 0,289 m³/m³ (−12,7%) | igual | idem |
| Umidade volumétrica do solo 0–5 cm | Diário | SMAP L3, 2.000 pixels | −0,036 m³/m³; r anom. 0,36; 5,7% dos dias acima da porosidade | U0T no SAB_V2: −0,039 m³/m³; r anom. 0,36; 0% acima da porosidade | `resultados_d13/V4.md` |
| Temperatura do solo e de superfície | Mensal | GLDAS / MODIS (2026 − 2022–24) | −0,8 °C / +1,6 °C (as duas discordam: o nível fica) | — | D15 |

**SAB × outras bases em 2026** (mesmas estações, `resultados_d23/BASES.md`): na **precipitação**, o SAB não fica à
frente no mensal (0 de 5 bases; r do SAB 0,80–0,83 × das bases 0,83–0,93) e fica à frente de 1 de 5 no diário. Na
**temperatura máxima do ar**, fica à frente das 3 bases (ERA5-Land, GLDAS e NASA POWER), no diário e no mensal; na
**mínima** e na **radiação solar**, de 2 de 3. A precipitação de 2026 é o ponto fraco, e é o que a V1.8 corrige.

## 3. Previsão

| Horizonte | Escala | O que mede | Resultado | Fonte |
|---|---|---|---|---|
| 1–15 dias (GFS) | Diário | EMA por prazo contra o dia ERA5 que a substitui | ⏳ (conferência começou em 22/11) | D8 |
| 1–15 dias | Diário | Temperatura máxima do ar na emenda ERA5 → GFS | salto de +1,5 °C (tolerância ±2) | simulação V1.8 |
| 1–15 dias | Diário | Temperatura do solo e de superfície (hoje vazias) | regressão erra 0,41–0,68 × a persistência (entradas perfeitas); fase 2 com ≥ 30 dias de previsões | D15 fase 1 |
| 1–15 dias | Diário | Umidade volumétrica do solo | trava no teto em ~50% dos dias | D13 etapa A |
| 16–31 dias | Quinzena | Células região × estação aprovadas | T. mínima 13/20; T. máxima 8/20; precipitação 2/20 | rodada 2 (pesquisa, fora do produto) |
| 31–90 dias | Mês | Idem | T. mínima 11–12/20; T. máxima 4–6/20; precipitação 2–3/20 | rodada 2 (pesquisa, fora do produto) |

---

## 4. Resumo para interpretar

**Legenda:** 🟢 confiável · 🟡 usar com cuidado · 🔴 com defeito conhecido (sendo corrigido) · ⏳ em análise

### Semáforo das 19 variáveis

| Variável | Histórico diário | Histórico mensal | 2026 | Previsão 1–15 dias | Em uma frase |
|---|---|---|---|---|---|
| Precipitação | 🟡 r 0,76–0,78 (extremos −25% a −35%) | 🟢 viés −0,6% a −2,9%; r 0,92–0,93 | 🟡 −6,2% (V1.8: −0,7%) | ⏳ | Ótima no total do mês; no dia e nos extremos de um ponto, a grade suaviza |
| Precipitação efetiva | 🟢 com o E3 | 🟢 | 🟢 | ⏳ | Segue a precipitação e o escoamento corrigido |
| Escoamento superficial | 🔴 21% dos dias acima da precipitação | 🔴 → 🟡 com a correção | 🔴 −41% → 🟡 ≈ −17% | — | Corrigido (E3): nunca mais acima da precipitação |
| Escoamento subsuperficial | 🔴 ~9% do ERA5 | 🔴 → 🟡 KGE 0,44–0,45 | 🔴 → 🟡 | — | Corrigido (R2); o modelo treinado com os rios não foi adotado (D12) |
| Temperatura máxima do ar | 🟢 −0,11 °C; r 0,99 | 🟢 −0,12 °C; r 0,99 | 🟢 −0,23 °C; r 0,93 | ⏳ (salto de +1,5 °C na emenda) | Muito confiável |
| Temperatura mínima do ar | 🟢 0,00 °C; r 0,98 | 🟢 0,00 °C; r 0,98 | 🟢 −0,06 °C; r 0,88 | ⏳ | Muito confiável |
| Amplitude térmica | 🟢 (das duas acima) | 🟢 | 🟢 | ⏳ | Segue as temperaturas |
| Temperatura do solo | ⏳ D15 | 🟢 ritmo r 0,80 | 🟢 (o nível fica) | 🔴 vazia hoje | Boa no histórico; previsão vai ser preenchida |
| Temperatura de superfície (folha) | ⏳ D15 | 🟢 ritmo r 0,80 | 🟢 (o nível fica) | 🔴 vazia hoje | Idem |
| Umidade relativa do ar | 🟢 −0,52 ponto; r 0,89 | 🟢 −0,51 ponto; r 0,91 | 🟢 −3,4 pontos; r 0,80 | ⏳ | Muito confiável; em 2026 um pouco seca |
| Velocidade do vento a 2 m | 🟡 +0,9%; r 0,69 | 🟡 +0,8%; r 0,75 | 🟡 +21% (V1.8: +11,6%) | ⏳ | Nível certo no histórico; o dia a dia é o mais difícil; 2026 forte demais |
| Radiação solar | 🟢 −0,5%; r 0,91 | 🟢 −0,5%; r 0,96 | 🟢 +1,2% (Norte +5,0%) | ⏳ | Confiável |
| Déficit de pressão de vapor | 🟢 +0,01 kPa; r 0,93 | 🟢 0,00 kPa; r 0,94 | 🟢 +0,10 kPa; r 0,83 | ⏳ | Muito confiável |
| Evapotranspiração de referência (ETo) | 🟢 +0,8%; r 0,93 | 🟢 +0,7%; r 0,96 | 🟢 +4,5% (V1.8: ≈ +3,4%) | ⏳ | Confiável |
| Evapotranspiração real | — | 🟡 r 0,47–0,75; balanço \|viés\| 8–11% | 🟡 | — | Usar como índice; o T2 (\|viés\| 5,5%) entra no SAB_V2 |
| Transpiração | — | 🟡 (parte da evapotranspiração real) | 🟡 | — | Idem |
| Déficit hídrico | — | 🟡 (segue a evapotranspiração real) | 🟡 | — | Melhora junto com a evapotranspiração real |
| Umidade volumétrica do solo 0–5 cm | 🔴 r anom. 0,37–0,42 | 🟡 r anom. 0,89 (Norte 0,42) | 🔴 −12,7%; 5,7% dos dias acima da porosidade | 🔴 trava em ~50% dos dias | Correção U0T no SAB_V2 tira o excesso; o ritmo diário continua fraco |
| Umidade volumétrica do solo 0–100 cm | 🔴 teto | 🟡 r 0,57–0,98 | 🔴 teto | 🔴 parada | Correção obrigatória (D13) |

### Diário × mensal: o quanto o SAB acompanha a referência (correlação, 0 a 1)

Estações do INMET (D23, 1961–2026) para as variáveis do tempo; satélite ou produto de modelo para as outras (fonte na
seção 1). Lembre a ressalva: em 1961–2025 as estações entram no BR-DWGD. 🟢 r ≥ 0,8 · 🟡 0,6 a 0,8 · 🔴 abaixo de 0,6.

| Variável | Diário | Mensal |
|---|---|---|
| Precipitação | 🟡 0,78 | 🟢 0,93 |
| Temperatura máxima do ar | 🟢 0,99 | 🟢 0,99 |
| Temperatura mínima do ar | 🟢 0,98 | 🟢 0,98 |
| Amplitude térmica | (das duas acima) | (das duas acima) |
| Umidade relativa do ar | 🟢 0,89 | 🟢 0,91 |
| Déficit de pressão de vapor | 🟢 0,93 | 🟢 0,94 |
| Radiação solar | 🟢 0,91 | 🟢 0,96 |
| Velocidade do vento a 2 m | 🟡 0,69 | 🟡 0,75 |
| Evapotranspiração de referência | 🟢 0,93 | 🟢 0,96 |
| Evapotranspiração real | — | 🟡 0,66 (TerraClimate) |
| Transpiração | — | (segue a evapotranspiração real) |
| Déficit hídrico | — | (segue a evapotranspiração real) |
| Temperatura do solo | ⏳ D15 | 🟢 0,80 (MODIS) |
| Temperatura de superfície (folha) | ⏳ D15 | 🟢 0,80 (MODIS) |
| Umidade volumétrica do solo 0–5 cm | 🟡 0,63 (variações 0,37) | 🟢 0,89 (SMAP) |
| Umidade volumétrica do solo 0–100 cm | — (sem referência) | 🟡 0,70 (TerraClimate) |
| Escoamento superficial + subsuperficial | (não se mede no dia) | 🟡 0,65 (TerraClimate); KGE 0,44–0,45 nos rios |
| Precipitação efetiva | — | (segue a precipitação) |

Em **2026** (independente), o diário fica mais baixo: temperatura máxima do ar 0,93, mínima 0,88, umidade relativa do
ar 0,80, déficit de pressão de vapor 0,83, radiação solar 0,78, evapotranspiração de referência 0,84, velocidade do
vento a 2 m 0,52 e precipitação 0,42 (D23, `medidas.csv`).

**Como interpretar:**
1. **No mês, as variáveis do tempo acompanham bem a realidade** (r 0,75 a 0,99 nas estações). É a escala certa para
   clima, safra, balanço hídrico e comparação entre anos.
2. **No dia, o erro é maior para todo produto em grade**, porque o pixel tem ~11 km e a estação mede um ponto. Para uso
   diário (ex.: dia de precipitação para plantio), use a informação como tendência da região, não como a medida exata do
   sítio. Os extremos de precipitação de um dia ficam 25% a 35% abaixo do posto.
3. **2026 é a parte mais fraca**: o ERA5-Land calibrado acompanha bem as temperaturas, mas a precipitação diária
   (r 0,42) e o vento (+21%) ficam atrás do histórico. A V1.8 corrige o nível da precipitação, do vento e do
   escoamento; ela ainda não está gravada.
4. **As variáveis com defeito confirmado já têm correção escolhida para o SAB_V2:** escoamento (E3 + R2), umidade
   volumétrica do solo (U0T) e evapotranspiração real (T2). Até a correção entrar, use-as com o aviso do dicionário.
5. **A previsão de 1 a 15 dias ainda está sendo medida** (D8): os números entram aqui conforme os dias previstos são
   conferidos com o dado real.
