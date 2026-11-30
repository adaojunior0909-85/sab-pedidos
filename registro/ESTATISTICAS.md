# Estatísticas do SAB: diário × mensal, do histórico à previsão

Atualizado em **30/11/2026, 15h40 (Brasília)**. Cada número traz a referência e de onde veio. **⏳** = em análise (o
protocolo indicado preenche). Atualizado pelas conferências automáticas.

**Como ler:** *viés* = SAB − referência (ou SAB ÷ referência − 1, em %); *r* = correlação (1 = acompanha perfeitamente);
*r anom.* = correlação das anomalias (sem o ciclo do ano: mede se o SAB acerta os desvios, não só as estações do ano);
*EMA* = erro médio absoluto; *KGE* = nota usada para rios (1 = perfeito). No **dia** o erro é sempre maior que no **mês**:
no mês os erros de cada dia se compensam.

## 1. Histórico (1961–2025)

| Variável | Escala | Referência | Viés | r / r anom. | Erro | Fonte |
|---|---|---|---|---|---|---|
| **Chuva** | Diário | Postos (validação cruzada do BR-DWGD, 1961–2020) | 0,004 mm/dia | r 0,65 (Amazônia 0,38) | RMSE 8,2 mm | Xavier et al. 2022 |
| | Diário | 16.652 pluviômetros da ANA, 1961–2025 | ⏳ | ⏳ (+ acerto de dia chuvoso) | ⏳ EMA | D17 |
| | Mensal | 1.279 pluviômetros da ANA, 2020–2024 | −0,6% | — | — | D1 |
| | Mensal | CHIRPS, por década 1981–2025 | −0,5% a −4,3% | r anom. 0,87–0,97 | — | validar_historico |
| | Mensal | Pluviômetros da ANA, 1961–2025 | ⏳ | ⏳ | ⏳ | D17 |
| **Tmax** | Diário | 626 estações convencionais do INMET, 1961–2026 | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Automáticas do INMET (2025) | +0,01 °C | — | — | D6 |
| | Mensal | TerraClimate, por década | (nível da referência) | r anom. 0,79–0,96 | — | validar_historico |
| **Tmin** | Diário | INMET convencionais 1961–2026 | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Automáticas do INMET (2025) | +0,02 °C | — | — | D6 |
| **Umidade do ar** | Diário | INMET convencionais | ⏳ | ⏳ | ⏳ | D23 |
| | Mensal | Automáticas do INMET (2025) | +0,2 ponto | — | — | D6 |
| **VPD** | Diário / Mensal | INMET | ⏳ / −0,01 kPa | ⏳ | ⏳ | D23 / D6 |
| **Radiação** | Diário / Mensal | INMET (convencionais: pela insolação) | ⏳ / −1,6% | ⏳ | ⏳ | D23 / D6 |
| **Vento** | Diário / Mensal | INMET | ⏳ / −2,7% | ⏳ | ⏳ | D23 / D6 |
| **ETo** | Diário / Mensal | INMET (FAO-56 com os dados da estação) | ⏳ / −0,6% | ⏳ | ⏳ | D23 / D6 |
| **Umidade do solo 0–5 cm** | Diário | Satélite SMAP L3 (2015–2026) | −0,038 m³/m³ (Norte −0,081) | r 0,63; r anom. 0,37 (Norte 0,21) | ubRMSE 0,126 | D13 etapa A |
| | Mensal | Satélite SMAP (2016–2021) | −0,02 | r anom. 0,89 (Norte 0,42) | — | validar_solo_folha |
| | Mensal | GLDAS, por década 1961–2025 | — | r anom. 0,53–0,86 | — | multifonte |
| **Umidade do solo 0–100 cm** | Diário / Mensal | SMAP L4 raiz / GLDAS | ⏳ | ⏳ | ⏳ | D13 etapa B |
| **Temperatura da folha** | Diário | MODIS (dia e noite), 2002–2026 | ⏳ | ⏳ | ⏳ | D15 (tabela diária a acrescentar) |
| | Mensal | MODIS (dia), 2016–2021 | −7 °C (horários diferentes) | r anom. 0,80 | — | validar_solo_folha |
| **Temperatura do solo** | Mensal | MODIS (noite), 2016–2021 | +6,8 °C (horários diferentes) | r anom. 0,80 | — | validar_solo_folha |
| **ET real** | Mensal | MOD16, 2016–2021 | −8% | r anom. 0,47 (Norte 0,06) | — | validar_solo_folha |
| | Mensal | GLEAM (897 bacias), 1980–2018 | ⏳ | ⏳ | ⏳ | D14 |
| | Anual | Balanço das bacias (chuva − vazão) | ⏳ | — | ⏳ | D14 |
| **Escoamento total** | Mensal | Vazão de 512 rios, 1981–2018 (hoje) | −35% | KGE 0,31 | — | D9 |
| | Mensal | Idem, com a correção E3 + R2 | −17% | KGE 0,44 | — | D9/D11 |
| | Mensal | Idem, modelo treinado | ⏳ | ⏳ | — | D12 |
| | Diário | (rios respondem com atraso de dias: a régua diária não é usada) | — | — | — | — |
| **Escoamento > chuva** | Diário | Própria chuva do SAB | 21% dos dias (hoje) → 0% (E3) | — | — | D9 |

## 2. 2026 (ERA5 calibrado, V1.7 gravada; V1.8 = correção aprovada, ainda não gravada)

| Variável | Escala | Referência | V1.7 | V1.8 | Fonte |
|---|---|---|---|---|---|
| Chuva | Mensal | 1.964 pluviômetros da ANA | −5% (NE −16%, CO −12%) | −0,1 ponto | D5 |
| Chuva | Mensal | 139 automáticas do INMET | −6,0% | +3,8% | D6 |
| Chuva | Diário | Pluviômetros da ANA | ⏳ | ⏳ (com e sem fusão) | D17 / D21 |
| Tmax / Tmin | Mensal | ~336 automáticas do INMET | +0,1 / −0,1 °C | igual | D6 |
| Umidade do ar | Mensal | INMET | −1,5 ponto | igual | D6 |
| VPD | Mensal | INMET | +0,04 kPa | igual | D6 |
| Radiação | Mensal | INMET | +1,4% (Norte +6,4%) | Norte × 0,941 | D6 |
| Vento | Mensal | INMET | +3,2% (Nordeste +23%) | Nordeste × 0,825 | D6 |
| ETo | Mensal | INMET | +0,4% (N +5,5%, NE +8,7%) | refeita | D6 |
| Tmax, Tmin, UR, vento, radiação, ETo | Diário | INMET convencionais 2026 | ⏳ | ⏳ | D23 |
| Temperatura do solo e da folha | Mensal | GLDAS / MODIS (2026 − 2022–24) | −0,8 °C / +1,6 °C (discordam: fica) | — | D15 |

## 3. Previsão

| Horizonte | Escala | O que mede | Resultado | Fonte |
|---|---|---|---|---|
| 1–15 dias (GFS) | Diário | EMA por prazo contra o dia ERA5 que a substitui | ⏳ (conferência começou em 22/11) | D8 |
| 1–15 dias | Diário | Tmax na emenda ERA5 → GFS | salto de +1,5 °C (tolerância ±2) | simulação V1.8 |
| 1–15 dias | Diário | Temperatura do solo e da folha (hoje vazias) | regressão erra 0,4–0,7 × a persistência (entradas perfeitas) | D15 fase 1 |
| 1–15 dias | Diário | Umidade do solo | trava no teto em ~50% dos dias | D13 etapa A |
| 16–31 dias | Quinzena | Células região × estação aprovadas | Tmin 13/20; Tmax 8/20; chuva 2/20 | rodada 2 |
| 31–90 dias | Mês | Idem | Tmin 11–12/20; Tmax 4–6/20; chuva 2–3/20 | rodada 2 |

---

## 4. Resumo para interpretar

**Legenda:** 🟢 confiável · 🟡 usar com cuidado · 🔴 com defeito conhecido (sendo corrigido) · ⏳ em análise

### Semáforo por variável

| Variável | Histórico diário | Histórico mensal | 2026 (mensal) | Previsão 1–15 dias | Em uma frase |
|---|---|---|---|---|---|
| Chuva | 🟡 r 0,65 | 🟢 viés −0,6% | 🟢 com a V1.8 | ⏳ | Ótima no total do mês; no dia, a chuva de um ponto é difícil para qualquer grade |
| Tmax / Tmin | ⏳ D23 | 🟢 ±0,02 °C | 🟢 ±0,1 °C | ⏳ (salto de +1,5 °C na emenda) | Muito confiáveis |
| Umidade do ar / VPD | ⏳ D23 | 🟢 +0,2 ponto | 🟢 −1,5 ponto | ⏳ | Muito confiáveis |
| Radiação / Vento / ETo | ⏳ D23 | 🟢 até 3% | 🟢 com a V1.8 | ⏳ | Confiáveis; Norte e Nordeste corrigidos em 2026 |
| Umidade do solo | 🔴 r anom. 0,37 | 🟡 r anom. 0,89 (Norte 0,42) | 🔴 teto | 🔴 trava em ~50% dos dias | Ritmo mensal bom; dia a dia e previsão com defeito → correção obrigatória (D13) |
| Temperatura do solo e da folha | ⏳ | 🟢 ritmo r 0,80 | 🟢 (nível fica) | 🔴 vazia hoje | Boas no histórico; previsão vai ser preenchida |
| ET real e transpiração | — | 🟡 r 0,47 (Norte 🔴 0,06) | 🟡 | — | Usar como índice; teste contra o balanço das bacias (D14) |
| Escoamento | 🔴 21% dos dias acima da chuva | 🔴 KGE 0,31 → 🟡 0,44 com a correção | 🔴 → 🟡 | — | Corrigido (E3 + R2): nunca mais acima da chuva; modelo treinado em teste (D12) |
| Previsão 16–90 dias | — | Tmin 🟡 · Tmax 🟡 · chuva 🔴 | — | — | Tmin a mais útil; chuva estendida acerta pouco (normal) |

### Diário × mensal: o quanto o SAB acompanha a referência (correlação, 0 a 1)

```
                         DIÁRIO                         MENSAL
Chuva                    ████████████▌        0,65      ███████████████████   0,95
Umidade do solo 0–5 cm   ████████████▌        0,63      █████████████████▊    0,89
  (só as variações)      ███████▍             0,37      █████████████████▊    0,89
Tmax / Tmin              ⏳ D23                         █████████████████▌    0,79–0,96
Temperatura do solo      ⏳ D15                         ████████████████      0,80
ET real                  —                              █████████▍            0,47
```

**Como interpretar:**
1. **No mês, quase tudo acompanha bem a realidade** (r ≈ 0,8 a 0,95). É a escala certa para clima, safra, balanço
   hídrico e comparação entre anos.
2. **No dia, o erro é maior para todo produto em grade**, porque o pixel tem ~11 km e a estação mede um ponto. Para uso
   diário (ex.: dia de chuva para plantio), use a informação como tendência da região, não como a medida exata do sítio.
3. **As três variáveis com defeito confirmado já estão sendo corrigidas:** escoamento (corrigido), umidade do solo
   (método sendo escolhido) e ET real (em teste). Até a correção entrar, use-as com o aviso do dicionário.
4. **A previsão de 1 a 15 dias ainda está sendo medida** (D8): os números entram aqui conforme os dias previstos são
   conferidos com o dado real.
