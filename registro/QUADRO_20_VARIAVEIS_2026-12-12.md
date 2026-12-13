# Quadro das 20 variáveis do SAB_V2 (só leitura, 12/12/2026)

**Só leitura dos resultados já gravados** (D37, D38 §1 de 12/12 08h47, M1, S, E13, T5, U, B5). **Nenhuma regra, margem, classe ou decisão muda.**
Montado pelo decisor-sab sobre o `origin/validacoes-2` no commit `43199945`; nada foi gravado nem disparado.
Estado da fila (`estado_sab.py`, 12/12): nada rodando, nada falhou; pendentes sem disparo `d23b_refazer`, `k16`, `resolucao_modis`.

**Como ler.** Os resultados são do Brasil e vêm do D37 e do D38. O §1 do D38 em vigor é o `NAO_INFERIORIDADE.md` de 12/12 08h47 (já inclui o MGB).
"pt" = pontos percentuais. Nas variáveis 6 a 15, o M1 mede o SAB como está hoje: é leitura "dentro da amostra" e não decide (D38, emenda 5, item 3.3).

## 1. Precipitação
- **Tratamento:** fator da V1.8 por região (30/11); F2w e X7reg (04/12; A2); P1 pela regra do D38 (08/12): entra com aviso, menos nos extremos do Sul. Vale só para 2026 e a previsão.
- **P2 × ANA, erro médio absoluto:** 1961–80: 2,394 → 2,479 mm/dia (+0,085); 1981–00: 2,347 → 2,447 (+0,100); 2001–25: 2,641 → 2,739 (+0,098).
- **|viés| 1961–80:** 5,23 → 5,59% (+0,36 pt; Holm 0,011). Classe: tratar individualmente.
- **2026, P1:** erro médio absoluto 4,125 → 3,825 mm/dia (−0,300); |viés| 15,12 → 14,96% (−0,16 pt; Holm 1,0) = não inferior.
- **2026, P2:** |viés| 18,46 → 17,38% (−1,08 pt; Holm 0,110) = não inferior.
- **Vetos:** Brasil no P2, nos 3 períodos: erro do R95p 9,66 → 18,23% (+8,57 pt, em 1961–80) e ETS ≥ 20 mm. P1 2013–25: Norte (NSE 0,023 → −0,082). P1 2000–26, só leitura: Sul (R95p 7,54 → 19,22%). P2 2026: Centro-Oeste, Norte e muito úmido (NSE).
- **Pendente:** fase 2 do D38 (C0 a C3, 25 casos); D39 fase 1 (escolha 1a); 2026 relido em jan/2027, com o λ do Sul; P2A 2026 sem decisão (n = 3); previsão: F1 (emenda 14).

## 2. Precipitação não escoada (P − Qs)
- **Tratamento:** não achei decisão própria. Herda da precipitação e do escoamento superficial; é calculada na exportação.
- **Resultado (SAB_V1, D1):** escoamento superficial maior que a precipitação em 16,68% / 18,34% / 13,95% dos pixel-dias (1961–80 / 81–00 / 01–25). Em 2026: 0,0041%.
- **Pendente:** sem teste que decida. Contra qual precipitação vale a E3 é decisão própria (D39). Previsão sem verdade.

## 3. Escoamento superficial
- **Tratamento:** E3 (D9, 30/11). No V2: total corrigido dividido pela S1.
- **Resultado:** D9: KGE 0,31 → 0,35 (+0,04). Valor em mm: não achei (só o do total).
- **Pendente:** B8 (divisão S1), na etapa 1. Sem verdade fora de 2001–2018.

## 4. Escoamento subsuperficial
- **Tratamento:** R2, fator em [0,5; 2] (D11, 30/11). Divisão S1.
- **Resultado (B5, 2001–18, contra o fluxo de base observado de 28,4 mm/mês):** atual 5,7 mm/mês (−22,7; −80,1%); S1 27,6 mm/mês (−0,8; −2,9%). |viés| 73,44 → 18,91% (−54,5 pt; Holm 0,011) = melhora.
- **Vetos:** na passagem atual → S0: Centro-Oeste (r) e subúmido úmido (r).
- **Pendente:** B8. 2019–2025 sem teste da divisão.

## 5. Escoamento total
- **Tratamento:** M2r nas bacias. M7reg na grade (04/12), só no SAB_SIM; entrar no V2 depende do relatório.
- **Resultado (vazão, mm/mês; obs. → atual → M2r):** 1961–79: 43,8 → 29,2 (−14,6) → 38,0 (−5,8); 1981–00: 49,2 → 34,7 (−14,5) → 44,1 (−5,1); 2001–18: 45,1 → 28,3 (−16,8) → 39,6 (−5,5); 2019–25: 41,8 → 24,9 (−16,9) → 35,6 (−6,2). 2026: |viés| 35,86 → 25,81% (−10,05 pt; Holm 0,024). Tudo = melhora → executar.
- **Vetos:** nenhum.
- **Pendente:** o M7reg contra a vazão em todas as regiões (D38, emenda 5, item 6); Nordeste e semiárido (emenda 4, item 9); previsão: F2.

## 6. Temperatura máxima do ar
- **Tratamento:** nenhuma correção decidida. Histórico pela grade própria do D39, se aprovada; senão BR-DWGD com aviso (B13, nota de 12/12). EQM do motor: só simular (B7, 07/12).
- **Resultado:** 2013–25: 29,78 → 29,85 °C (+0,07); viés mediano +0,010 °C (Holm 1,0). 2026: 29,03 → 29,19 °C (+0,16); viés mediano +0,145 °C (IC +0,072 a +0,207; Holm 0,045).
- **Pendente:** D39 (emenda 3 é rascunho; faltam as verdades independentes). 2026: emenda 4, item 7, sem margem em °C. Previsão sem candidato.

## 7. Temperatura mínima do ar
- **Tratamento:** igual à temperatura máxima do ar.
- **Resultado:** 2013–25: 18,78 → 18,81 °C (+0,03). 2026: 18,17 → 18,10 °C (−0,07); viés mediano −0,020 °C (Holm 1,0).
- **Pendente:** igual à temperatura máxima do ar.

## 8. Amplitude térmica
- **Tratamento:** não achei decisão própria. Herda (D38 §6).
- **Resultado:** D1: 0 pixel-dias com máxima menor que a mínima. Valor da amplitude: não achei.
- **Pendente:** sem teste que decida. Previsão = "média ± meia amplitude" (pendência 4 do PADRAO).

## 9. Temperatura do solo
- **Tratamento:** D15 (30/11): o nível de 2026 fica; o P2 da previsão vai à fase 2.
- **Resultado:** × GLDAS 0–10 cm: viés +0,94 °C (erro médio 1,12) em 2001–25 e +0,92 °C em 2026. × SMAP L4: 25,43 → 26,65 °C (viés mediano +1,43).
- **Pendente:** previsão: fase 2 do D15; D40. Sem candidato no D38.

## 10. Temperatura da superfície
- **Tratamento:** igual ao D15.
- **Resultado:** × MODIS, média do dia e da noite: +0,35 °C (2001–25) e +2,05 °C (2026). × GLDAS: +0,44 °C nos dois. × MODIS 4 horários: 25,44 → 25,79 °C (viés mediano +0,23).
- **Pendente:** igual à temperatura do solo. O viés de 2026 não tem teste.

## 11. Umidade relativa do ar
- **Tratamento:** nenhuma nova (EQM desde a V1.6). D39, se aprovado.
- **Resultado:** 2013–25: 71,77 → 71,96% (+0,20 ponto). 2026: 74,41 → 72,78% (−1,63 ponto); viés mediano −2,125 pontos (IC −2,583 a −1,384; Holm 0,045).
- **Pendente:** D39. Emenda 4, item 7. Definição única (pendência 2 do PADRAO). D18.

## 12. Velocidade do vento a 2 m
- **Tratamento:** Nordeste × 0,825 (D6, 30/11). O W7 não passou (04/12). 3 degraus entram (B3, 07/12), só onde o BR-DWGD ficar de reserva (escolha 1b, 12/12). Previsão estendida: piloto com aviso (D16).
- **Resultado:** 2000–12: 1,61 → 1,51 m/s (−0,09; −5,9%); viés mediano −0,068 (Holm 0,132). 2026: 1,36 → 1,30 m/s (−0,06; −4,4%); viés mediano −0,082 (Holm 0,768).
- **Pendente:** homogeneização (emenda 4, item 6; 2 degraus vão ao tratamento individual). D39. Definição única (pendência 3).

## 13. Radiação solar
- **Tratamento:** Norte × 0,941 (D6, 30/11).
- **Resultado (MJ m⁻² d⁻¹):** 2000–12: 18,76 → 18,75 (−0,02); viés mediano −0,265 (IC −0,327 a −0,198; Holm 0,045). 2013–25: viés mediano −0,234 (Holm 0,045). 2026: 17,12 → 17,37 (+0,25; +1,4%); viés mediano +0,000 (Holm 1,0).
- **Pendente:** D39 (sem verdade independente comparada ainda). Emenda 4, item 7.

## 14. Déficit de pressão de vapor
- **Tratamento:** não achei decisão própria (calculado).
- **Resultado:** 2013–25: 0,97 → 0,96 kPa (−0,02). 2026: 0,87 → 0,91 kPa (+0,03); viés mediano +0,051 kPa (IC +0,038 a +0,066; Holm 0,045).
- **Pendente:** D39 (o texto diz "sem verdade independente"). Equação de e° (pendência 5). D18.

## 15. Evapotranspiração de referência
- **Tratamento:** refeita com Norte × 0,928 e Nordeste × 0,923 (30/11).
- **Resultado:** 2013–25: 4,08 → 4,11 mm/dia (+0,03; +0,8%). 2026: 3,63 → 3,67 (+0,04; +1,0%); viés mediano +0,003 (Holm 1,0). × pet do TerraClimate, 1961–90: 102,50 → 111,38 (viés mediano +10,15; +10,3%)*.
- **Pendente:** D39 (validação cruzada). Emenda 4, item 7.

## 16. Evapotranspiração real
- **Tratamento:** ≤ evapotranspiração de referência (2026) e T2. Correção de 12/12: o T2 entra só em 1961–79 e 2020–25, com aviso.
- **Resultado (balanço, erro médio absoluto em mm/ano):** 1961–79: 143,2 → 74,3 (−68,9); 1981–00: 147,7 → 76,4 (−71,3); 2001–18: 122,5 → 65,9 (−56,6); 2020–25: 139,5 → 78,3 (−61,2). **Mas** × GLEAM 1981–00: erro médio 70,7 → 101,8 (+31,1) e KGE 0,451 → −0,549.
- **Vetos:** 1981–2018: Brasil no T4 GLEAM, no T4 MOD16 (2001–18) e no T5a (KGE, r), mais regiões e climas. Classe: tratar individualmente.
- **Pendente:** fase 2: T2m e T2λ. O T2 na grade não existe. 2026 sem verdade até set/2027. "Cortada na evapotranspiração de referência × FAO-56": PENDENTE.

## 17. Transpiração da vegetação
- **Tratamento:** não achei decisão própria. Não muda no V2 (emenda 4, item 2).
- **Resultado (× Et do GLEAM):** 1980–00: 43,6 → 52,3 mm/mês (+8,7; +19,9%). 2001–25: 46,8 → 52,3 (+5,6; +11,9%).
- **Vetos:** nenhum (o T5b é só leitura).
- **Pendente:** D40 (B17). A referência é decisão pendente.

## 18. Déficit de evapotranspiração
- **Tratamento:** não achei decisão própria. Herda das variáveis 15 e 16.
- **Resultado (× def do TerraClimate):** 1961–90: 16,74 → 20,52 (viés mediano +2,68; +20,1%). 1991–2025: 21,18 → 24,80 (+1,65; +9,8%)*.

## 19. Umidade do solo 0–5 cm
- **Tratamento:** U0b (04/12), onde não há veto (D38 §1, 12/12).
- **Resultado:** 2015–23: |viés| 0,0582 → 0,0524 m³/m³ (−0,0058; Holm 0,140) = não inferior → **executar com aviso onde não há veto** (`NAO_INFERIORIDADE.md:38`). 2026: 0,0567 → 0,0489 (−0,0078; Holm 0,016) = melhora → executar onde não há veto.
- **Vetos:** Norte e muito úmido (r e r das anomalias), subúmido úmido (|viés|), úmido (r). Em 2026, também Sul (r das anomalias).
- **Pendente:** fase 2: U0bc só no Norte e no muito úmido. Subúmido úmido, úmido e Sul sem candidato. Em 1961–2014 nada decide o nível.

## 20. Umidade do solo 0–100 cm
- **Tratamento:** não achei decisão própria (há contradição, ver a lacuna 1).
- **Resultado:** × SMAP L4 2015–23: viés +0,0001 m³/m³ (não independente). × GLEAM, zona das raízes, 2001–25: 0,353 → 0,261 (−0,092; −26,2%).
- **Pendente:** D40. O D38 §6 diz "depois do T5 e do U4", sem candidato.

\* O E13 não diz a unidade; pela escala do arquivo (média do mês), é mm/mês.

## Lacunas e conflitos
1. **Umidade do solo 0–100 cm.** O D13 (linha 53) diz que "segue o mesmo método da 0–5 cm". O `U.md` (linha 251) diz que "o SAB_V2 não muda esta banda". A linha A2 do registro não diz a camada.
2. **`CLAUDE.md` desatualizado** (linhas 78 a 89): ainda diz que ficam o M0 (D12), o T0 (D14), o X1 (D17) e o F0 (D21). O registro (A2, A3 e linhas 153–154) já trocou por M2r/M7reg, T2, X7reg e F2w.
3. **`RESUMO_RESULTADOS.md:16`** diz "Entra o U0T". A A2 diz U0b, e a A3 (linha 151) põe o U0T fora.
4. **Números velhos da umidade 0–5 cm.** `HIST.md`, `LOCAL.md` e `RESUMO_SAB_V2.md` de 07/12 ainda mostram 0,070 → 0,058. Vale o do `U_quadro` (o B1 já marca o antigo como superado).
5. **Rótulo do B5.** O `nao_inferioridade.csv` (linhas 2–3) põe o B5 como "escoamento total", mas o B5 mede o escoamento subsuperficial contra o fluxo de base.
6. **Transpiração no D37.** A linha 153 do protocolo dá o GLEAM como referência (T5); a linha 292 diz "sem fonte".
7. **Temperatura do solo e da superfície.** O D38 §6 (linha 161) só prevê "sem correção se as referências discordarem no sinal". Na média do dia e da noite, MODIS e GLDAS têm o mesmo sinal (+). Só o MODIS de dia (−3,93 °C) discorda. A emenda 4 não fixou candidato. Ficam sem regra clara.
8. **Margem em unidade física.** Não está fixada para a correção das variáveis do ar em 2026 (emenda 4, item 7): o §1.2 do D38 não tem margem em unidade física para as variáveis do ar (só |viés| 3 pontos, KGE 0,05, NSE 0,05, r 0,02 e erro médio/RMSE 5%).
9. **Radiação no D30.** O `RESUMO_RESULTADOS.md:31` diz que "o fator contínuo substitui" o fator por região. Não achei decisão que o adote; a A2 mantém Norte × 0,941.
10. **Velocidade do vento na lista de abertas.** A lista de decisões abertas (linha 184, estado das 04h40) ainda mostra o vento (emenda 5, item 3.3) em aberto. A escolha 1b das 09h05 (linha 31) parece resolvê-lo. Precisa confirmar.
11. **D23 pode mudar.** A tarefa `d23b_refazer` está pendente desde 04/12; o `BASES.md` (SAB × 6 bases em 2026) pode mudar.

## Recomendação do decisor, regra 5 e o que falta
- Guardar este quadro como texto e registrar os conflitos 1, 7 e 8 como PENDENTES, sem critério novo.
- Regra 5: é tudo leitura do que já está gravado; nenhuma régua muda. Qualquer candidato novo para as variáveis 9, 10 e 20 viria depois de ver o S, o U4 e o T5c, e precisaria ser registrado como desvio declarado.
- Aprovar o B8 (ou outra parte da etapa 1) sozinho bate com "decidir tudo de uma vez" (linhas 188–191 e 207 do registro); por isso não entra como texto pronto.
- A fase 2 do D38 não tem código. O D39 está sem a emenda 3 gravada, sem as verdades independentes comparadas e sem teste sintético. F1–F3 dependem da emenda 14.
- ❌ do próprio decisor (não achei): a unidade do E13; o valor em mm do escoamento superficial sozinho; o valor da amplitude térmica.

## Conferência das fontes (do decisor-sab, arquivos do `origin/validacoes-2` em `43199945`)
- ✅ `registro/PADRAO_NOMES_SAB_V2.md:36-55` (as 20 variáveis); 59–60 (P − Qs é índice não validado); 81–86 (pendências 2 a 5).
- ✅ `registro/SAB_V2_DECISOES.md`: linhas 136–147 (A2); 151 e 153–154 (A3); 158–161 (P1, 08/12); 168–169 (veto do Norte, NSE 0,023 → −0,082, e do Sul, R95p 7,54 → 19,22%); 23 (T4 com o MGB); 31 (B13, escolhas 1a a 1c); 37 (D38 de 06h21 e vetos da umidade); 57 (evapotranspiração real cortada na de referência, PENDENTE); 184 (lista de abertas); 188–191 e 207 (decisão em vigor e rodada única); 233 (B1); 235 (B3); 236 (B4); 239 (B7); 240 (B8); 245 (B13); 246 (B14); 249 (B17); 5 (emenda 14).
- ✅ `pesquisa/resultados_d38/nao_inferioridade.csv`: linhas 2–3 (B5), 4–6 (B3/B4), 7–9 e 12 (T1–T3), 10–11 (B1/B2), 13–16 (P1), 17–18 (P2A), 19–23 (P2), 24–28 (T4), 29–30 (T5a), 31–32 (U).
- ✅ `pesquisa/resultados_d38/NAO_INFERIORIDADE.md`: linha 3 (margens), 45–48 (evapotranspiração real por período).
- ✅ `pesquisa/resultados_d37/P2_quadro.csv`: linhas 134, 137, 141, 427, 713, 992. `P1_quadro.csv`: 706 e 713.
- ✅ `pesquisa/resultados_d37/HIST.md`: 11–12, 98–99, 205–206, 231, 281–282, 307, 357–358, 383. `LOCAL.md`: 15–17, 119–121, 223–224, 251.
- ✅ `pesquisa/resultados_d37/T4_quadro.csv`: 3 e 5. `T5.md`: 185, 189–190, 238, 242–243, 387.
- ✅ `pesquisa/resultados_d37/U_quadro.csv`: 2 e 57. `U.md`: 251, 257, 317, 339, 361. `B5.md`: 1, 5, 11, 13.
- ✅ `pesquisa/resultados_d37/M1.md`: temperatura máxima do ar 33, 51; temperatura mínima do ar 454, 472; umidade relativa do ar 875, 893; déficit de pressão de vapor 1171, 1189; radiação solar 1449, 1485; velocidade do vento a 2 m 1745, 1781; evapotranspiração de referência 2059, 2077; vieses medianos 2987–2988, 2993, 2998, 3003, 3006–3008, 3011, 3013, 3018.
- ✅ `pesquisa/resultados_d37/S.md`: 7, 18, 29, 40, 73, 84. `E13.md`: 11, 22, 77, 110, 176. `D1.md`: 7–13.
- ✅ `pesquisa/resultados_d15/RESULTADOS.md`: 5–6 e 25–26.
- ✅ `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`: 158, 160–163, 244, 248, 265, 270, 276, 280, 287, 291 e 376–453 (emenda 5).
- ✅ `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`: 196, 202, 209, 214–216. `PROTOCOLO_D13_UMIDADE_SOLO.md`: 53.
- ✅ `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`: 153 e 287–295.
- ✅ `registro/FALTA_SAB_V2.md`: 31–33. `registro/RESUMO_RESULTADOS.md`: 12, 16, 24, 31.
- ✅ `CLAUDE.md` (validacoes-2): 75–92.
- ✅ `estado_sab.py`: pendentes `d23b_refazer`, `k16`, `resolucao_modis`; nada falhou.
- ❌ Unidade do E13 (evapotranspiração de referência × TerraClimate e déficit × TerraClimate): não está escrita no arquivo; o "mm/mês" é inferido.
- ❌ Valor em mm do escoamento superficial sozinho: não achei.
- ❌ Valor da amplitude térmica: não achei.

*As linhas citadas valem para o commit `43199945`; o registro foi editado depois (commit `8f9d9536`), então os números de linha de `SAB_V2_DECISOES.md` podem ter se deslocado.*
