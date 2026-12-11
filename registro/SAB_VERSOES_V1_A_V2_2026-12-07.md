# SAB: como estava no V1 e como ficou em cada versão até o V2 (07/12/2026, Brasília)

Só leitura: nada foi alterado. Fontes: `registro/VISAO_GERAL_VERSOES_2026-12-04.md` (métricas V1.7 × V1.8 de
`pesquisa/resultados_cascata/METRICAS_COMPLETAS.csv`), `REGISTRO_GERAL.md`, `entrega/base_07/CHANGELOG_05.md`,
`registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md`, `pesquisa/resultados_d37/LOCAL.md` e `RESUMO_SAB_V2.md`,
`rotinas/resultados/k19/2026-12-03/` e o README do `sab-motor`.

Sinais: ✅ melhora · ⚠️ piora · ➖ neutro ou igual. Sempre o valor e a diferença.

---

## 1. Linha do tempo das versões

| Versão | Quando | Vale para | O que mudou | Situação |
|---|---|---|---|---|
| **V1.0** | base | 1961–2025 | BR-DWGD (Xavier et al., 2022) na grade de 0,1°; derivadas calculadas (ETo FAO-56, balanço, escoamento, umidade do solo) | gravada; **nunca regravada** |
| **V1.5** | 20/10 (pacote v4) | 2026 em diante | ERA5-Land calibrado pela média 1986–2025 + previsão GFS 15 dias; máscara de qualidade | substituída |
| **V1.6** | 08–09/11 (K21) | 2026 em diante | umidade relativa do ar pelo EQM (quantis); radiação solar ≤ céu claro (FAO-56 eq. 37); teto da precipitação; vento volta à correção na média | substituída |
| **V1.7** | 24–25/11 | 2026 em diante | radiação solar = 0 no litoral (ERA5-Land com 0 no mar) vira vazio | **motor gravando hoje** (V1.7b desde 04/12 preserva os dias da V1.8) |
| **V1.8** | 30/11 (D5/D6); gravada 04/12 16h40 | 2026 | precipitação: fator por região (janela de 5 anos) com transição suave; vento Nordeste × 0,825 (radiação sem correção: λ = 0, ver nota de 11/12); ETo refeita; escoamento E3 + R2 | **gravada em 2026 até 04/12**; dias novos ainda saem V1.7 (B11) |
| **V1.9** | testada 04/12 | 2026 | Sul λ = 0; Pλ no NE e no CO; 28 estações fora das medidas; EQM nas temperaturas e na radiação | só teste (B6, B7) |
| **SAB_V2** | 30/11 em diante | 1961 até hoje | tudo da V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10 | só teste (SAB_SIM); nada gravado |

---

## 2. Precipitação

### 2.1 V1.0 e V1.5 (K17, 03/11)
| Período | Versão | Contra | Correlação |
|---|---|---|---|
| 1961–2025 | V1.0 | CHIRPS | r = 0,91 |
| 2026 | V1.5 | CHIRPS | r = 0,88 (−0,03) |

**Achado que levou à V1.8 (29/11):** o método do motor (ERA5-Land calibrado), aplicado a 2021–2025, **subestima a
precipitação** em todos os anos e regiões. Brasil −9,6% (pior ano −13%), Nordeste −12%, Centro-Oeste −12% (pior ano
−16%), Norte −9%, Sul −8%, Sudeste −7%.

### 2.2 V1.6
Teto da precipitação: min(corrigida; máx(bruta; 1,5 × máximo do BR-DWGD)). Corrigiu um ponto com 546 mm em 2026
(fator da média até 5×). O EQM foi testado e **piorou** a precipitação (erro 4,01 → 4,24 mm/dia, +6%): ⚠️ não usado.

### 2.3 V1.7 → V1.8 (2026; |viés| = mediana por estação)

INMET automáticas, mensal (452 estações):

| Lugar | Viés do total | \|viés\| mediano | KGE |
|---|---|---|---|
| Brasil | −6,2% → −0,6% (+5,6) ✅ | 19,0% → 18,7% (−0,3) ✅ | 0,83 → 0,84 (+0,01) |
| Norte | −4,6% → −4,2% (+0,4) | 19,3% → 19,3% ➖ | 0,84 → 0,85 |
| Nordeste | −11,0% → −1,3% (+9,7) ✅ | 24,0% → 24,5% (+0,5) ➖ | 0,81 → 0,83 |
| Centro-Oeste | −19,1% → −4,7% (+14,4) ✅ | 29,2% → 22,2% (−7,0) ✅ | 0,73 → 0,80 (+0,07) |
| Sudeste | −6,0% → −5,7% (+0,3) | 18,0% → 18,0% ➖ | 0,84 → 0,85 |
| **Sul** | +3,7% → +12,8% (+9,1) ⚠️ | 7,7% → 16,2% (+8,5) ⚠️ | 0,76 → 0,74 (−0,02) |

INMET convencionais, mensal (60 estações; não independentes):

| Lugar | Viés do total | \|viés\| mediano | KGE |
|---|---|---|---|
| Brasil | −11,6% → −7,1% (+4,5) ✅ | 21,4% → 21,2% (−0,2) | 0,76 → 0,79 (+0,03) |
| Nordeste | −10,9% → −1,5% (+9,4) ✅ | 21,1% → 15,1% (−6,0) ✅ | 0,85 → 0,89 |
| Centro-Oeste | −27,0% → −18,5% (+8,5) ✅ | 34,9% → 28,5% (−6,4) ✅ | 0,69 → 0,75 |
| Sul | −0,8% → +8,5% (+9,3) ⚠️ | 7,1% → 10,4% (+3,3) ⚠️ | 0,77 → 0,75 |

Pluviômetros da ANA no Sul (45, independentes), mensal: viés −3,8% → +5,7%; |viés| 17,1% → 15,5% (−1,6) ✅;
KGE 0,50 → 0,50 ➖.

Pluviômetros da ANA de 2026 (D5, 1.322 postos com ≥ 6 meses; Δ em pontos contra o BR-DWGD de 2025):

| Lugar | V1.7 | V1.8 | Leitura |
|---|---|---|---|
| Brasil | −4,5 | +3,6 | ✅ aprovada |
| Nordeste | −16,1 | −4,9 | ✅ |
| Centro-Oeste | −8,8 | +0,9 | ✅ |
| Sul | −4,6 | +3,2 | ✅ |
| Norte | −0,8 | +5,8 | ⚠️ piora (fator 1 na região) |
| Sudeste | +2,1 | +8,7 | ⚠️ piora (fator 1 na região) |

Escala **diária** (automáticas): MAE no Nordeste 3,22 → 3,37 mm/dia (+0,15, +4,7%) ⚠️; NSE −0,03 → −0,12 ⚠️. Também
piora no Centro-Oeste (NSE 0,03 → −0,05) e no Sul (0,17 → 0,10). Efeito esperado de um fator mensal aplicado aos dias.

Degrau na virada do mês (D28): até 26% (Centro-Oeste, junho → julho) ⚠️; a transição suave baixou para ≤ 1,5% por
dia, com a média do mês exata ✅.

### 2.4 V1.9 (teste)
| Item | Antes → depois | Diferença | Leitura |
|---|---|---|---|
| Sul λ = 0, automáticas | \|viés\| 16,6% → 8,0% | −8,6 pontos (IC −10,0 a −4,3) | ✅ |
| Sul λ = 0, ANA | 15,5% → 17,1% | +1,6 (IC −5,6 a +5,9) | ➖ |
| Sul λ = 0, ANA sem as 7 suspeitas, viés do total | −1,2% → −10,1% | −8,9 pontos | ⚠️ redes discordam |
| Pλ NE e CO, diária | MAE 3,48 → 3,32 mm/dia; NSE 0,04 → 0,08 | −0,16 mm/dia (−4,6%); +0,04 | ✅ |

### 2.5 SAB_V2 (teste)
| Item | Antes → depois | Diferença | Leitura |
|---|---|---|---|
| F2w, \|viés\| mensal | 10,1% → 8,6% | −1,4 ponto (IC −2,2 a −0,8) | ✅ |
| F2w, detecção dos dias com precipitação | 80,8% → 87,5% | +6,7 pontos | ✅ |
| F2w, correlação diária | 0,433 → 0,593 | +0,160 | ✅ |
| F2w, alarme falso | 47,4% → 44,4% | −3,0 pontos | ✅ |
| X7reg, erro do p99 | 37,2% → 21,7% | −15,5 pontos (IC −17,3 a −13,8) | ✅ |
| X7reg, \|viés\| mensal; correlação | 9,8% → 9,9%; 0,432 → 0,420 | +0,1; −0,012 | ➖ |

---

## 3. Temperaturas máxima e mínima do ar
| Versão | O que mudou | Métrica |
|---|---|---|
| V1.0 | BR-DWGD | D10: nenhum degrau do SAB no histórico (os achados são da TerraClimate/ERA5-Land) |
| V1.5–V1.8 | correção na média | sem mudança da V1.7 para a V1.8 |
| V1.9 (EQM, K19 D5, 2024–2025, base = V1.5) | quantis | máxima 1,10 → 1,03 °C (−0,07, −6%) ✅; mínima 0,79 → 0,78 °C (−0,01, −1%) ➖ |
| V2 | D10 | nada a corrigir nas temperaturas |

Passagem 2021–2025 → 2026 (D10 EA, Brasil): máxima +0,09 °C (automáticas), −0,13 °C (convencionais); mínima −0,09 °C e
−0,28 °C. Sem degrau.

---

## 4. Umidade relativa do ar
| Versão | O que mudou | Métrica |
|---|---|---|
| V1.5 | correção na média | base |
| **V1.6** | **EQM** (já no motor desde 09/11) | erro 4,40 → 3,42 p.p. (−0,98, −22%) ✅; razão dos desvios 1,24 → 1,03 ✅ |
| V1.7, V1.8 | sem mudança | — |
| V2 | D10 | nenhum degrau do SAB |

> **Correção do quadro anterior (B7):** o EQM da umidade relativa do ar **já está no motor desde a V1.6**. O B7 só traz
> novidade para as temperaturas e a radiação solar. Para o vento, o EQM foi **reprovado** na K21 de 08/11.

Passagem 2021–2025 → 2026 (Brasil): −1,47 p.p. (automáticas) e −1,06 p.p. (convencionais). Sem degrau; Nordeste
−2,06 e −3,25 p.p. (inconclusivo).

---

## 5. Radiação solar
| Versão | O que mudou | Métrica |
|---|---|---|
| V1.6 | ≤ céu claro (Rso) | 1.695 pixel-dias de 2026 acima de 1,1 Rso corrigidos |
| V1.7 | 0 no litoral vira vazio | ERA5-Land com 0 no mar em 04–20/03 e 23/09–08/10/2026 |
| V1.8 | sem correção (λ = 0 em todas as regiões; o × 0,941 do Norte foi aprovado no D6_VC mas não entrou; ver nota de 11/12) | convencionais: Brasil viés +1,1% → +1,1% ➖; Norte +3,9% → +3,9% ➖ (as estações do conjunto não mudam); D10 EA: Norte +6,1% (automáticas) |
| V1.9 (EQM) | quantis | erro 2,34 → 2,19 MJ/m²/dia (−0,15, −7%) ✅ |
| V2 | — | nada novo; limite rs ≤ 1,1 Rso a testar |

Mensal, convencionais (49): KGE 0,89; |viés| 3,2%; Norte KGE 0,60 (o mais fraco).

---

## 6. Velocidade do vento a 2 m
| Versão | O que mudou | Métrica |
|---|---|---|
| V1.6 | EQM testado | erro −33% (0,363 → 0,239 m/s), mas viés +0,085 → +0,107 m/s (limite 0,10) ⚠️ **reprovado**; ficou a média |
| V1.8 | Nordeste × 0,825 | mensal, Brasil: viés +21,0% → +11,3% (−9,7) ✅; \|viés\| 45,7% → 39,7% (−6,0) ✅; NSE 0,27 → 0,38 ✅; **KGE 0,47 → 0,41 (−0,06)** ⚠️ |
| | | Nordeste: viés +22,6% → +2,4% (−20,2) ✅; KGE 0,38 → 0,42 ✅; NSE 0,05 → 0,34 ✅ |
| | | sem mudança: Norte +28,3%, Centro-Oeste +38,0%, Sudeste +7,0%, Sul −8,5% |
| V1.9 / V2 | Wa, Wr, Wra | nenhum passou (fatores de uma metade erram na outra: CO +12% → −51%) |
| V2 | D10 | 3 degraus a corrigir (CO 2000, Sul 1969, Sul 2006); 2 em tratamento individual |

A queda do KGE do conjunto vem de juntar regiões; por estação: 0,24 → 0,24 ➖.

---

## 7. Evapotranspiração de referência (convencionais, mensal)
| Lugar | V1.7 → V1.8 | Diferença |
|---|---|---|
| Brasil | viés +4,5% → +3,4%; \|viés\| 6,1% → 5,6%; KGE 0,91 → 0,93; NSE 0,81 → 0,85 | −1,1; −0,5; +0,02; +0,04 ✅ |
| Nordeste | viés +8,8% → +5,5%; NSE 0,74 → 0,84 | −3,3; +0,10 ✅ |
| Norte | +4,5% → +4,4% | ➖ |

Diária: Brasil viés +5,5% → +4,1% ✅; Nordeste +8,9% → +5,4% ✅.

---

## 8. Escoamento (superficial + subsuperficial) × vazão

### 8.1 V1.7 → V1.8 (240 bacias, 2026, mensal)
| Lugar | Viés | KGE | NSE |
|---|---|---|---|
| Brasil | −37,5% → −15,8% (+21,7) ✅ | 0,21 → 0,43 (+0,22) ✅ | −0,01 → 0,08 ✅ |
| Norte | −44,0% → −8,7% ✅ | 0,17 → 0,49 ✅ | 0,03 → 0,30 ✅ |
| Nordeste | −41,7% → −19,3% ✅ | −0,17 → 0,02 ✅ | **−0,30 → −0,60 (−0,30)** ⚠️ |
| Centro-Oeste | −59,5% → −42,7% ✅ | −0,49 → −0,15 ✅ | −1,69 → −1,01 ✅ |
| Sudeste | −18,3% → +2,2% ✅ | 0,17 → 0,40 ✅ | −0,17 → −0,17 ➖ |
| Sul | −52,7% → −36,8% ✅ | 0,09 → 0,17 ✅ | −0,20 → −0,07 ✅ |

57 das 240 bacias pioram; nenhuma região hidrográfica piora na mediana.

### 8.2 Atual (SAB_V1) → V1.8 (M0) → SAB_V2 (M2r), ANA 2019–2025 nunca vista (D37 B1, 439 bacias)
| Lugar | KGE mediano | \|viés\| mediano | NSE |
|---|---|---|---|
| Brasil | 0,130 → 0,283 → **0,690** (+0,560) | 43,8% → 29,9% → **17,3%** (−26,5) | 0,420 → 0,597 → 0,788 |
| Norte | 0,213 → 0,498 → 0,715 | 48,4% → 26,7% → 14,5% | 0,463 → 0,653 → 0,843 |
| Nordeste | 0,017 → −0,019 → 0,401 | 43,4% → 36,7% → 26,5% | 0,303 → 0,327 → 0,620 |
| Centro-Oeste | −0,292 → −0,018 → 0,411 | 65,4% → 52,7% → 29,2% | −0,339 → 0,114 → 0,521 |
| Sudeste | 0,031 → 0,158 → 0,699 | 43,9% → 28,6% → 17,3% | 0,105 → 0,256 → 0,740 |
| Sul | 0,472 → 0,625 → 0,768 | 39,8% → 24,8% → 13,2% | 0,402 → 0,629 → 0,753 |
| semiárido | −0,679 → −0,574 → 0,180 | 28,5% → 31,1% → 30,7% (+2,2) ➖ | IC cruza o zero: neutro |

Todas as regiões melhoram com p (Holm) = 0,011. Outros períodos (M2r): 1961–1979 KGE 0,00 → 0,67; 2001–2018
0,14 → 0,70; 2026 |viés| 35,9% → 25,8%. Na grade, o M2 inteiro corta 12% dos pixel-meses pela física ⚠️ → M7reg
(cortado ≤ 3,0%), relatório no SAB_SIM ⏳.

Etapas antigas: E3 (D9) KGE 0,31 → 0,35; E3 + R2 (D11) KGE 0,35 → 0,44, viés −36% → −17%.

---

## 9. Evapotranspiração real (T0 → T2, |viés| contra o balanço das bacias)
| Período | Antes → depois | Diferença |
|---|---|---|
| 1961–1979 | 10,7% → 4,7% | −6,0 pontos ✅ |
| bacias novas (1981–2000) | 9,9% → 5,0% | −4,9 ✅ |
| 2001–2018 | 8,1% → 4,1% | −4,0 ✅ |
| 2020–2025 | 11,2% → 5,5% | −5,7 ✅ |
| 2026 | sem verdade até set/2027 | — |

V1.7 → V1.8: sem mudança. Versão pixel a pixel espera o T4/T5 ⏳.

---

## 10. Umidade volumétrica do solo 0–5 cm (× SMAP)
| Versão | Métrica | Valor |
|---|---|---|
| V1.0–V1.8 | viés do total (mensal) | −12,7% (igual em todas; a V1.8 não muda) |
| | Norte; Nordeste; Centro-Oeste; Sudeste; Sul | −18,6%; −9,1%; −6,7%; −2,5%; +5,2% |
| | KGE Brasil; Norte | 0,64; 0,47 |
| SAB_V2 U0b, 2001–2025 | \|viés\| | 0,070 → 0,058 m³/m³ (−17%) ✅; veto Norte e muito úmido ⚠️ |
| SAB_V2 U0b, 2026 | \|viés\| | 0,063 → 0,054 m³/m³ (−14%) ➖ |
| | ubRMSE | 0,061 → 0,054 m³/m³ (−11%) ✅ |
| alternativa U0bc, 2026 | \|viés\| | 0,062 → 0,047 m³/m³ (−24%), sem veto |

---

## 11. Onde cada passo piorou (vai para tratamento individual)
| Passo | Variável e lugar | Piora | Encaminhamento |
|---|---|---|---|
| V1.5 → V1.6 (EQM) | velocidade do vento a 2 m | viés +0,085 → +0,107 m/s (+26%) | já resolvido: ficou a média |
| V1.5 → V1.6 (EQM) | precipitação | erro 4,01 → 4,24 mm/dia (+6%) | já resolvido: ficou a média |
| V1.7 → V1.8 | precipitação no Sul | \|viés\| 7,7% → 16,2% (+8,5) | V1.9 (λ = 0) × ANA: redes discordam (B6) |
| V1.7 → V1.8 | precipitação no Norte e Sudeste (ANA D5) | Δ −0,8 → +5,8; +2,1 → +8,7 pontos | fator 1 nessas regiões; P1/P2 medem de novo |
| V1.7 → V1.8 | precipitação diária NE, CO, Sul | NE MAE +0,15 mm/dia; NSE −0,09 | Pλ (V1.9) ✅ |
| V1.7 → V1.8 | velocidade do vento a 2 m, KGE do conjunto | 0,47 → 0,41 (−0,06) | efeito de juntar regiões; por estação igual |
| V1.7 → V1.8 | escoamento, NSE do Nordeste | −0,30 → −0,60 (−0,30) | série mensal das bacias ⏳ |
| V1.8 → V2 | escoamento no semiárido | \|viés\| 28,5% → 30,7% (+2,2) | neutro (11 bacias); aviso |
| V1.8 → V2 | umidade do solo no Norte e muito úmido | r piora | U0bc (B1) |
| V1.8 → V2 | vento (D10) Norte 1994, Sul 1986 | degrau +0,3 e +1,8 ponto | homogeneização individual (B3) |
| V1.8 → V2 | X7reg, correlação diária | 0,432 → 0,420 (−0,012) | neutro; conferir antes de 2000 (P2) |

---

## Nota de 11/12/2026 (09h45, Brasília): correção da radiação do Norte na V1.8

As linhas da V1.8 na seção 1 e na seção 5 diziam "radiação Norte × 0,941". **A V1.8 gravada não tem radiação Norte × 0,941**:
o `pesquisa/resultados_cascata/DECISAO_V18.md` (radiação solar: "A não cumprido: a correção não entra", λ = 0 em todas
as regiões) e o `pesquisa/resultados_cascata/V18E_DECISAO.json` (`rs`: λ = 0 em todas as regiões e climas) mostram
que nenhuma correção da radiação entrou. O × 0,941 foi aprovado no D6_VC (`pesquisa/resultados_decisiva/RESULTADOS_D6_VC.md`
l.7), mas não passou na decisão da V1.8. A radiação do Norte segue no §6 do D38 (correção por região × mês depois do M1).

Partiram da mesma premissa (V1.8 com × 0,941), sem que isso mude o resultado da V1.9: a emenda 12 do D35
(`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` l.603–604), o `pesquisa/cascata/v19r.py` (`FATOR_V18`, l.51), o
`registro/SAB_V2_DECISOES.md` l.62 (tabela A2) e o `registro/VISAO_GERAL_VERSOES_2026-12-04.md` l.14. Por isso os candidatos
"fator da V1.8 encolhido" da radiação do Norte na V19R foram × 1,031 e × 1,063; nenhum entrou e o resultado da V1.9 não
muda. Protocolo, código, tabela A2 e VISAO_GERAL não foram mexidos (fora deste "pode"). Autorizado por Adão (11/12 09h39).
