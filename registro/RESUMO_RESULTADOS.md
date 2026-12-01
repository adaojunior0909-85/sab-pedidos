# Resumo de todos os resultados (gerado sozinho a cada 3 h; só leitura)

Atualizado em 01/12/2026 06:27 (Brasília). Cada linha é a seção "Decisão" de um arquivo de resultado, pela regra fixada antes de rodar. Detalhes no arquivo de cada linha.

| Teste | Arquivo | Decisão |
|---|---|---|
| CORRECAO_ERA5 | `pesquisa/resultados_correcao_era5/RESULTADOS.md` | ### Chuva |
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
| D25 | `pesquisa/resultados_d25/ESTACOES.md` | **A V1.8 piora em algum ponto:** precipitação: /viés/ do Brasil 65.2% → 74.8%; precipitação, Centro-Oeste: 11.4% → 27.6%; precipitação, Nordeste: 68.6% → 90.4%; precipitação, Sul: 166.1% → 189.6% **A transição suave (V1.8 suave) substitui o salto na divisa.** |
| D26 | `pesquisa/resultados_d26/BORDAS.md` | **Degrau em 18 variável-mês, e a transição suave não resolve tudo** (ou muda a média da região mais de 1%): vai ao responsável. |
| D27 | `pesquisa/resultados_d27/CASCATA.md` | **A cascata para no passo 1**: a correção desse passo piora outra variável além da tolerância (ver a tabela). |
| D28 | `pesquisa/resultados_d28/TEMPO.md` | - Virada do mês: **14 saltos acima de 5%.** **A interpolação que preserva a média do mês (emenda 1) resolve e entra na V1.8 e no SAB_V2** (mudança diária ≤ 2% e média do mês mantida em 1%). - Virada 2025 → 2026 e passagem para a previsão: **a V1.8 não cria degrau novo.** |
| D29 | `pesquisa/resultados_d29/INCERTEZA.md` | **6 de 12 diferenças são estatisticamente seguras** (IC 95% de um lado só, depois de Holm). As outras estão dentro do acaso: a decisão delas vale pela regra, mas deve ser dita com essa ressalva. |
| D30 | `pesquisa/resultados_d30/CONTINUO.md` | - precipitação: **fica o fator por região** (Brasil 20.4% → 22.5% (precisa cair 10%); Nordeste: 28.2% → 32.1%). - radiação solar: **fica o fator por região** (Brasil 4.8% → 4.9% (precisa cair 10%)). - velocidade do vento a 2 m: **fica o fator por região** (Brasil 42.4% → 39.8% (precisa cair 10%); Sudeste: 49.0% → 60.0%). |
| D9 | `pesquisa/resultados_d9/RESULTADOS.md` | **E3 coef. do SAB × chuva**: elegível e com a maior mediana do KGE em 1981-2018 (0.35; E0 0.31). Entra na V1.8 (2026 e previsão) e no SAB_V2 (1961 em diante), com as auditorias e o OK do responsável (PLANO_SAB_V2.md). |
| D9B | `pesquisa/resultados_d9b/RESULTADOS_A.md` | Entre as duas faixas da regra (72% encharcado, 11% seco/normal): **o E3 fica**, e o caso vai ao responsável com estes números. |
| DECISIVA | `pesquisa/resultados_decisiva/DECISAO_FINAL.md` | / O quê / Decisão / /---/---/ / Histórico 2020–2025 (chuva) / **manter o BR-DWGD**; o ajuste do M5 na chuva 2021–25 NÃO deve ser aplicado / / 2026 (dias ERA5) / **a V1.8 (C3) está na direção certa**: ela leva o ERA5-Land ao nível do BR-DWGD, que concorda com os pluviômetros; o C3G (que passou na leva 1) é a versão melhorada / / Previsão (matriz do GFS 2021–2025) / **manter**: a calibração foi feit |
| ESCOAMENTO | `pesquisa/resultados_escoamento/RESULTADOS.md` | Nenhum candidato passou nas quatro condições: **o M0 fica**. O dicionário ganha o aviso quantitativo (KGE e viés do M0 por região, tabela acima). |
