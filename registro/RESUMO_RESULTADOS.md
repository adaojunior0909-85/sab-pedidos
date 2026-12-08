# Resumo de todos os resultados (gerado sozinho a cada 3 h; só leitura)

Atualizado em 08/12/2026 09:00 (Brasília). Cada linha é a seção "Decisão" de um arquivo de resultado, pela regra fixada antes de rodar. Detalhes no arquivo de cada linha.

| Teste | Arquivo | Decisão |
|---|---|---|
| ALTERNATIVAS | `pesquisa/resultados_alternativas/FASE_A.md` | Nenhum modelo alternativo cumpre a regra da emenda 3 em nenhum estrato que decide. Os estratos ficam com o que o passo 3 decidir (fator encolhido ou sem correção). |
| CORRECAO_ERA5 | `pesquisa/resultados_correcao_era5/RESULTADOS.md` | ### Chuva |
| D10 | `pesquisa/resultados_d10/ETAPA2.md` | **5 degrau(s) de DADOS** nas quebras de data desconhecida; as correções aprovadas vão ao responsável como proposta (correção na leitura, K16). Já decidido e não reaberto: a precipitação de 2020–2025 (D1) e o histórico sem degrau em 2020 nas automáticas (D6-H), salvo família nova marcando DADOS. |
| D11 | `pesquisa/resultados_d11/RESULTADOS.md` | **R2 fator limitado a [0,5; 2]** substitui o R0 (KGE 0.44; R0 0.35). Entra na V1.8 (2026 e previsão) e no SAB_V2, com as auditorias e o OK do responsável (PLANO_SAB_V2.md). |
| D12 | `pesquisa/resultados_d12/RESULTADOS.md` | **O M0 fica**: nenhum modelo passou a regra em V2, V3 e V5. As tabelas viram o aviso por região e período. |
| D12 | `pesquisa/resultados_d12/V4.md` | **Fica o M0.** parnaiba: /viés/ piorou mais de 10 pontos |
| D13 | `pesquisa/resultados_d13/ETAPA_B.md` | **Nenhum método cumpre tudo**: o caso vai ao responsável com a tabela (a emenda 2 exige corrigir). |
| D13 | `pesquisa/resultados_d13/V4.md` | **Entra o U0T no SAB_V2.** |
| D14 | `pesquisa/resultados_d14/RESULTADOS.md` | **O T0 fica** (regra: /viés/ anual contra o balanço cai ≥ 5 pontos em V1, V2, V3 e V5; o ritmo não muda com o fator). |
| D14 | `pesquisa/resultados_d14/V4.md` | **O T2 é adotado no SAB_V2.** |
| D15 | `pesquisa/resultados_d15/RESULTADOS.md` | - tfolha: **o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias de fotografias) - tsolo: **o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias de fotografias) |
| D17 | `pesquisa/resultados_d17/RESULTADOS.md` | **Fica o X1 com aviso nos extremos**: nenhum método passa em todas as células. |
| D20 | `pesquisa/resultados_d20/RESULTADOS.md` | **Fica o J0 (como hoje)**: o J1 não cumpriu todas as condições. |
| D21 | `pesquisa/resultados_d21/RESULTADOS.md` | **Fica o F0** (V1.8 revista sem pluviômetro): nenhuma fusão passou em todas as células. |
| D22 | `pesquisa/resultados_d22/ETAPA_B.md` | **Fica o B0** (sem fechamento); o resíduo por região vira aviso no dicionário. |
| D23 | `pesquisa/resultados_d23/BASES.md` | - precipitação, diário, 2026: o SAB fica à frente de 1 de 5 bases (gldas21). - precipitação, mensal, 2026: o SAB fica à frente de 0 de 5 bases (nenhuma). - temperatura máxima do ar, diário, 2026: o SAB fica à frente de 3 de 3 bases (era5, gldas21, power). - temperatura máxima do ar, mensal, 2026: o SAB fica à frente de 3 de 3 bases (era5, gldas21, power). - temperatura mínima do ar, diário, 2026:  |
| D24 | `pesquisa/resultados_d24/V4.md` | - **A (D17): o X2c não passa; fica o X1 com aviso:** erro do p99 38.1% → 34.6% (precisa cair 10%). - **B (D21): fica o F0 (sem fusão):** F1: Norte: detecção 87.1 → 84.5%, alarme falso 45.7 → 42.9%; Nordeste: detecção 81.7 → 77.2%, alarme falso 51.8 → 39.7%; Centro-Oeste: detecção 84.1 → 80.5%, alarme falso 48.9 → 42.8% / F2: Norte: detecção 87.1 → 84.4%, alarme falso 45.7 → 43.3%; Nordeste: detecç |
| D25 | `pesquisa/resultados_d25/ESTACOES.md` | **A V1.8 piora em algum ponto:** precipitação, Sul: 0.8% → 8.8% **A transição suave não passa:** precipitação, Centro-Oeste: suave 18.0% × com salto 16.6% |
| D26 | `pesquisa/resultados_d26/BORDAS.md` | **Degrau em 18 variável-mês, e a transição suave não resolve tudo** (ou muda a média da região mais de 1%): vai ao responsável. |
| D27 | `pesquisa/resultados_d27/CASCATA.md` | **A cascata para no passo 1**: a correção desse passo piora outra variável além da tolerância (ver a tabela). |
| D28 | `pesquisa/resultados_d28/TEMPO.md` | - Virada do mês: **14 saltos acima de 5%.** **A interpolação que preserva a média do mês (emenda 1) resolve e entra na V1.8 e no SAB_V2** (mudança diária ≤ 2% e média do mês mantida em 1%). - Virada 2025 → 2026 e passagem para a previsão: **a V1.8 não cria degrau novo.** |
| D29 | `pesquisa/resultados_d29/INCERTEZA.md` | **6 de 12 diferenças são estatisticamente seguras** (IC 95% de um lado só, depois de Holm). As outras estão dentro do acaso: a decisão delas vale pela regra, mas deve ser dita com essa ressalva. |
| D30 | `pesquisa/resultados_d30/CONTINUO.md` | - precipitação: **fica o fator por região** (Brasil 25.2% → 28.8% (precisa cair 10%)). - radiação solar: **o fator contínuo substitui o fator por região.** - velocidade do vento a 2 m: **fica o fator por região** (Brasil 38.2% → 38.6% (precisa cair 10%); Centro-Oeste: 61.4% → 65.0%; Norte: 38.2% → 42.6%). |
| D32 | `pesquisa/resultados_d32/SUL_ANA.md` | **A V1.8 se confirma no Sul** (nenhuma das duas medidas piora mais de 3 pontos). |
| D38 | `pesquisa/resultados_d38/NAO_INFERIORIDADE.md` | / Variável / Teste / Período / Decisão (margem do protocolo) / Margem × 0,5 / Margem × 2 / Métrica principal no Brasil / Estratos com veto (tratamento individual) / /---/---/---/---/---/---/---/---/ / escoamento total / B3 / 1981–2000 / **executar** / executar / executar / /viés/ %: 35.950 → 13.501 (-22.450; IC -27.459 a -18.240; p Holm 0.011) = melhora / — / / escoamento total / B3 / 2001–2018 /  |
| D9 | `pesquisa/resultados_d9/RESULTADOS.md` | **E3 coef. do SAB × chuva**: elegível e com a maior mediana do KGE em 1981-2018 (0.35; E0 0.31). Entra na V1.8 (2026 e previsão) e no SAB_V2 (1961 em diante), com as auditorias e o OK do responsável (PLANO_SAB_V2.md). |
| D9B | `pesquisa/resultados_d9b/RESULTADOS_A.md` | Entre as duas faixas da regra (72% encharcado, 11% seco/normal): **o E3 fica**, e o caso vai ao responsável com estes números. |
| DECISIVA | `pesquisa/resultados_decisiva/DECISAO_FINAL.md` | / O quê / Decisão / /---/---/ / Histórico 2020–2025 (chuva) / **manter o BR-DWGD**; o ajuste do M5 na chuva 2021–25 NÃO deve ser aplicado / / 2026 (dias ERA5) / **a V1.8 (C3) está na direção certa**: ela leva o ERA5-Land ao nível do BR-DWGD, que concorda com os pluviômetros; o C3G (que passou na leva 1) é a versão melhorada / / Previsão (matriz do GFS 2021–2025) / **manter**: a calibração foi feit |
| ESCOAMENTO | `pesquisa/resultados_escoamento/RESULTADOS.md` | Nenhum candidato passou nas quatro condições: **o M0 fica**. O dicionário ganha o aviso quantitativo (KGE e viés do M0 por região, tabela acima). |
| SAB_V2 | `pesquisa/resultados_sab_v2/E7_F_X.md` | - **F7:** **Entra o F2w**. Na sensibilidade (semente 20261205) o vencedor seria: F2oc. - **X7:** **Entra o X7reg**. Na sensibilidade o vencedor seria: QMc95. |
| SAB_V2 | `pesquisa/resultados_sab_v2/E7_LOCAL.md` | - **M7:** **Passa: M7reg** (Norte: M2g, Nordeste: M0, Centro-Oeste: M2s, Sudeste: M2s, Sul: M2g). Pode ir ao SAB_SIM numa rodada própria. - **U7:** **Entra o U0b.** - **S7:** **Entra λ = 0.00 no Sul** (o fator da V1.8 no Sul com o efeito encolhido). - **W7:** **Nenhum candidato passa: fica a V1.8 (W0).** - **Q7:** **28 estações marcadas saem das medidas (não da grade).** Nenhum recuo de pixel fica |
| SAB_V2 | `pesquisa/resultados_sab_v2/E8_LOCAL.md` | - **P8:** **Entra o Plam** (para a V1.9). - **B8:** **Nenhum candidato passa: fica a V1.8.** |
| SAB_V2 | `pesquisa/resultados_sab_v2/M2_PIXELS.md` | **Não passa em alguma conferência: vai ao responsável com esta tabela.** |
| SAB_V2 | `pesquisa/resultados_sab_v2/TRATAMENTO_M2.md` | **Entra o M2r** (M2 com recuo para o M0 em: parnaiba). |
