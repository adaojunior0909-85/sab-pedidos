# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 (12/12/2026 08:47, Brasília)

Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §1 (fixadas antes de rodar), com as emendas 1 a 7. Só lê os quadros da lista fixa da emenda 5 (item 1.1); os números são os do D37 (bootstrap por blocos de 2°, Holm). Margens (emenda 1, 09/12/2026): |viés| 3 pontos; erro do R95p, do Rx1day e do p99 3 pontos; detecção e alarme falso ≥ 1 mm 3 pontos (as do D37); KGE e NSE 0,05; r e r das anomalias 0,02; ETS 0,02; ubRMSE e |viés| da umidade do solo 0,005 m³/m³; MAE e RMSE 5% do valor atual. Quadros separados por fonte (arquivo). Estações do ano não decidem: viram aviso no caso anual (emenda 5, item 1.3). Brasil com menos de 10 unidades: sem decisão (emenda 6, item 1). Cada referência do T4 (GLEAM, MOD16 e MGB) entra no período do balanço que contém os anos dela, com os anos cobertos à vista (emenda 7). Sensibilidade: margens × 0,5 e × 2 e, pela emenda 12 do D37, o p de Benjamini e Hochberg no lugar do Holm (só informação); compara também a lista de estratos vetados. O quadro de 11/12 está guardado ao lado (`NAO_INFERIORIDADE_2026-12-11.md`).

## Decisão por fonte, teste e período (casos anuais)

| Variável | Fonte | Teste | Período | Decisão (margem do protocolo) | Vale para | Margem × 0,5 | Margem × 2 | Com BH (leitura) | Métrica principal no Brasil | Estratos com veto (tratamento individual) | Estratos pequenos sob aviso (< 10 unidades: região segue o clima de cada pixel; clima segue o Brasil) | Avisos das estações do ano | Anos cobertos (emenda 7) | Linhas sem dado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| escoamento total | B5_quadro.csv | B5 atual→S0 | 2001–2018 | **executar onde não há veto** | — | executar onde não há veto | executar onde não há veto | executar onde não há veto | |viés| %: 82.468 → 73.437 (-9.032; IC -11.189 a -7.053; p Holm 0.011) = melhora | Centro-Oeste (r); subúmido úmido (r) | muito úmido (n = 9): clima pequeno: segue o Brasil | — | — | 0 |
| escoamento total | B5_quadro.csv | B5 S0→S1 | 2001–2018 | **executar** | — | executar | executar | executar | |viés| %: 73.437 → 18.912 (-54.525; IC -57.632 a -50.355; p Holm 0.011) = melhora | — | muito úmido (n = 9): clima pequeno: segue o Brasil | — | — | 0 |
| escoamento total | HIST_quadro.csv | B3 | 1981–2000 | **executar** | — | executar | executar | executar | |viés| %: 35.950 → 13.501 (-22.450; IC -27.459 a -18.240; p Holm 0.011) = melhora | — | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| escoamento total | HIST_quadro.csv | B3 | 2001–2018 | **executar** | — | executar | executar | executar | |viés| %: 42.344 → 15.003 (-27.341; IC -30.531 a -23.978; p Holm 0.011) = melhora | — | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| escoamento total | HIST_quadro.csv | B4 | 2026 | **executar** | — | executar | executar | executar | |viés| %: 35.855 → 25.806 (-10.050; IC -18.937 a -3.715; p Holm 0.024) = melhora | — | muito úmido (n = 1): clima pequeno: segue o Brasil | — | — | 0 |
| evapotranspiração real | HIST_quadro.csv | T2 | 1961–1979 | **executar** | — | executar | executar | executar | |viés| %: 10.696 → 4.663 (-6.034; IC -8.123 a -4.147; p Holm 0.011) = melhora | — | muito úmido (n = 3): clima pequeno: segue o Brasil | — | — | 0 |
| evapotranspiração real | HIST_quadro.csv | T3 | 1981–2000 | **executar** | — | executar | executar | executar | |viés| %: 9.921 → 5.032 (-4.889; IC -5.813 a -3.647; p Holm 0.011) = melhora | — | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| evapotranspiração real | HIST_quadro.csv | T3 | 2001–2018 | **executar** | — | executar | executar | executar | |viés| %: 8.118 → 4.141 (-3.977; IC -5.381 a -2.798; p Holm 0.011) = melhora | — | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| escoamento total | LOCAL_quadro.csv | B1 | 2019–2025 | **executar** | — | executar | executar | executar | |viés| %: 43.827 → 17.288 (-26.539; IC -29.909 a -23.185; p Holm 0.011) = melhora | — | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| escoamento total | LOCAL_quadro.csv | B2 | 1961–1979 | **executar** | — | executar | executar | executar | |viés| %: 42.022 → 15.268 (-26.755; IC -31.570 a -22.247; p Holm 0.011) = melhora | — | muito úmido (n = 3): clima pequeno: segue o Brasil | — | — | 0 |
| evapotranspiração real | LOCAL_quadro.csv | T1 | 2020–2025 | **executar** | — | executar | executar | executar | |viés| %: 11.202 → 5.505 (-5.697; IC -7.525 a -4.051; p Holm 0.011) = melhora | — | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| precipitação | P1_quadro.csv | P1 | 2000–2012 | **executar com aviso (não inferior)** | só 2026 e previsão (D37 §4: o P2 não melhora no histórico) | executar com aviso (não inferior) | executar com aviso (não inferior) | executar com aviso (não inferior) | |viés| %: 10.730 → 9.217 (-1.512; IC -2.997 a -0.473; p Holm 0.088) = nao_inferior | — | muito úmido (n = 8): clima pequeno: segue o Brasil | DJF: executar com aviso (não inferior); MAM: executar com aviso (não inferior); SON: executar com aviso (não inferior) | — | 0 |
| precipitação | P1_quadro.csv | P1 | 2013–2025 | **executar com aviso onde não há veto** | só 2026 e previsão (D37 §4: o P2 não melhora no histórico) | executar com aviso onde não há veto | executar com aviso onde não há veto | executar com aviso onde não há veto | |viés| %: 9.371 → 8.404 (-0.966; IC -1.979 a +0.042; p Holm 0.580) = nao_inferior | Norte (NSE) | — | DJF: executar com aviso (não inferior); MAM: executar com aviso (não inferior); SON: executar com aviso (não inferior) | — | 0 |
| precipitação | P1_quadro.csv | P1 | 2026 | **executar com aviso (não inferior)** | releitura de 2026 da fase 2 (emenda 6, item 4) | executar com aviso (não inferior) | executar com aviso (não inferior) | executar com aviso (não inferior) | |viés| %: 15.118 → 14.956 (-0.162; IC -2.700 a +0.939; p Holm 1.000) = nao_inferior | — | Centro-Oeste (n = 2): região pequena: segue o clima de cada pixel; Nordeste (n = 4): região pequena: segue o clima de cada pixel; Nordeste (n = 5): região pequena: segue o clima de cada pixel; Sul (n = 5): região pequena: segue o clima de cada pixel; Sul (n = 8): região pequena: segue o clima de cada pixel; muito úmido (n = 4): clima pequeno: segue o Brasil; muito úmido (n = 6): clima pequeno: segue o Brasil; muito úmido (n = 7): clima pequeno: segue o Brasil; subúmido seco (n = 1): clima pequeno: segue o Brasil; subúmido seco (n = 4): clima pequeno: segue o Brasil; subúmido úmido (n = 8): clima pequeno: segue o Brasil | DJF: executar com aviso (não inferior); JJA: executar com aviso (não inferior); MAM: executar com aviso (não inferior); SON: tratar individualmente | — | 3 |
| precipitação | P1_quadro.csv | P1 | 2000–2026 | **só leitura (pela regra daria: executar onde não há veto)** | só leitura (emenda 6, item 3: período não fixado, com os anos do ajuste do X7reg) | executar onde não há veto | executar onde não há veto | executar onde não há veto | |viés| %: 9.703 → 8.166 (-1.537; IC -2.315 a -0.700; p Holm 0.044) = melhora | Sul (erro do R95p %) | — | DJF: executar com aviso (não inferior); JJA: executar com aviso (não inferior); SON: executar com aviso (não inferior) | — | 0 |
| precipitação | P2A_quadro.csv | P2A | 1961–2025 | **tratar individualmente** ⚠️ lista de vetos muda (× 0,5: entra Centro-Oeste (detecção ≥ 1 mm %), Nordeste (NSE), Nordeste (r), Sudeste (NSE), Sudeste (detecção ≥ 1 mm %), Sudeste (r), Sul (detecção ≥ 1 mm %), muito úmido (NSE), subúmido seco (detecção ≥ 1 mm %), subúmido úmido (ETS ≥ 10 mm), subúmido úmido (detecção ≥ 1 mm %), subúmido úmido (r), úmido (detecção ≥ 1 mm %); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Centro-Oeste (r), Nordeste (detecção ≥ 1 mm %), Sudeste (ETS ≥ 10 mm), Sudeste (ETS ≥ 20 mm), Sul (ETS ≥ 1 mm), Sul (ETS ≥ 10 mm), Sul (r), muito úmido (ETS ≥ 10 mm), muito úmido (detecção ≥ 1 mm %), muito úmido (r), semiárido (detecção ≥ 1 mm %), subúmido úmido (ETS ≥ 1 mm), subúmido úmido (NSE), úmido (ETS ≥ 20 mm), úmido (r)) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 3.089 → 3.284 (+0.195; IC -0.200 a +0.780; p Holm 1.000) = neutro_pior; Brasil com veto em erro do R95p %, MAE, ETS ≥ 1 mm, ETS ≥ 10 mm, ETS ≥ 20 mm | Centro-Oeste (MAE); Centro-Oeste (NSE); Centro-Oeste (r); Nordeste (ETS ≥ 10 mm); Nordeste (ETS ≥ 20 mm); Nordeste (detecção ≥ 1 mm %); Nordeste (erro do R95p %); Sudeste (ETS ≥ 1 mm); Sudeste (ETS ≥ 10 mm); Sudeste (ETS ≥ 20 mm); Sudeste (MAE); Sudeste (erro do R95p %); Sul (ETS ≥ 1 mm); Sul (ETS ≥ 10 mm); Sul (ETS ≥ 20 mm); Sul (MAE); Sul (erro do R95p %); Sul (r); muito úmido (ETS ≥ 10 mm); muito úmido (ETS ≥ 20 mm); muito úmido (MAE); muito úmido (detecção ≥ 1 mm %); muito úmido (r); semiárido (detecção ≥ 1 mm %); subúmido seco (ETS ≥ 20 mm); subúmido úmido (ETS ≥ 1 mm); subúmido úmido (ETS ≥ 20 mm); subúmido úmido (MAE); subúmido úmido (NSE); subúmido úmido (erro do R95p %); úmido (ETS ≥ 1 mm); úmido (ETS ≥ 10 mm); úmido (ETS ≥ 20 mm); úmido (MAE); úmido (erro do R95p %); úmido (r) | Centro-Oeste (n = 9): região pequena: segue o clima de cada pixel; Norte (n = 4): região pequena: segue o clima de cada pixel | DJF: tratar individualmente (vetos: Sudeste (ETS ≥ 1 mm), subúmido úmido (ETS ≥ 1 mm), úmido (ETS ≥ 1 mm), úmido (r)); JJA: tratar individualmente (vetos: Sudeste (ETS ≥ 1 mm)); MAM: tratar individualmente (vetos: Nordeste (r), Sudeste (ETS ≥ 1 mm), Sul (ETS ≥ 1 mm), muito úmido (ETS ≥ 1 mm), semiárido (r), subúmido úmido (ETS ≥ 1 mm), úmido (ETS ≥ 1 mm)); SON: tratar individualmente (vetos: Centro-Oeste (r), Sudeste (ETS ≥ 1 mm), Sul (ETS ≥ 1 mm), Sul (r), subúmido úmido (ETS ≥ 1 mm), subúmido úmido (r)) | — | 0 |
| precipitação | P2A_quadro.csv | P2A | 2026 | **sem decisão (amostra pequena no Brasil, n = 3)** | releitura de 2026 da fase 2 (emenda 6, item 4) | sem decisão (amostra pequena no Brasil, n = 3) | sem decisão (amostra pequena no Brasil, n = 3) | sem decisão (amostra pequena no Brasil, n = 3) | |viés| %: 21.788 → 7.796 (-13.993; IC -19.081 a -0.740; p Holm 0.004) = pequeno | — | Sudeste (n = 3): região pequena: segue o clima de cada pixel; subúmido úmido (n = 1): clima pequeno: segue o Brasil; úmido (n = 2): clima pequeno: segue o Brasil | DJF: sem decisão (amostra pequena no Brasil, n = 4); JJA: sem decisão (amostra pequena no Brasil, n = 3); MAM: sem decisão (amostra pequena no Brasil, n = 5); SON: sem dado (33 linhas vazias) | — | 110 |
| precipitação | P2_quadro.csv | P2 | 1961–1980 | **tratar individualmente** ⚠️ lista de vetos muda (× 0,5: entra Centro-Oeste (ETS ≥ 10 mm), Nordeste (MAE), Nordeste (detecção ≥ 1 mm %), Norte (ETS ≥ 10 mm), Norte (ETS ≥ 20 mm), Sudeste (ETS ≥ 10 mm), Sudeste (MAE), Sudeste (NSE), Sudeste (r), Sul (ETS ≥ 10 mm), Sul (MAE), Sul (NSE), Sul (r), semiárido (MAE), semiárido (detecção ≥ 1 mm %), subúmido seco (MAE), subúmido seco (NSE), subúmido seco (detecção ≥ 1 mm %), subúmido seco (r), subúmido úmido (ETS ≥ 10 mm), subúmido úmido (MAE), subúmido úmido (NSE), subúmido úmido (r), úmido (ETS ≥ 10 mm), úmido (MAE), úmido (NSE), úmido (r); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Centro-Oeste (NSE), Centro-Oeste (r), Nordeste (ETS ≥ 10 mm), Nordeste (ETS ≥ 20 mm), Nordeste (NSE), Nordeste (r), Sudeste (ETS ≥ 20 mm), Sudeste (erro do R95p %), Sul (ETS ≥ 20 mm), muito úmido (ETS ≥ 20 mm), semiárido (ETS ≥ 10 mm), semiárido (ETS ≥ 20 mm), semiárido (NSE), semiárido (r), subúmido seco (ETS ≥ 10 mm), subúmido seco (ETS ≥ 20 mm), subúmido úmido (ETS ≥ 20 mm), úmido (ETS ≥ 20 mm)) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 5.232 → 5.587 (+0.355; IC +0.204 a +0.511; p Holm 0.011) = neutro_pior; Brasil com veto em erro do R95p %, ETS ≥ 20 mm | Centro-Oeste (ETS ≥ 20 mm); Centro-Oeste (NSE); Centro-Oeste (erro do R95p %); Centro-Oeste (r); Nordeste (ETS ≥ 10 mm); Nordeste (ETS ≥ 20 mm); Nordeste (NSE); Nordeste (erro do R95p %); Nordeste (r); Sudeste (ETS ≥ 20 mm); Sudeste (erro do R95p %); Sul (ETS ≥ 20 mm); Sul (erro do R95p %); muito úmido (ETS ≥ 20 mm); semiárido (ETS ≥ 10 mm); semiárido (ETS ≥ 20 mm); semiárido (NSE); semiárido (erro do R95p %); semiárido (r); subúmido seco (ETS ≥ 10 mm); subúmido seco (ETS ≥ 20 mm); subúmido seco (erro do R95p %); subúmido úmido (ETS ≥ 20 mm); subúmido úmido (erro do R95p %); úmido (ETS ≥ 20 mm); úmido (erro do R95p %) | — | DJF: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), muito úmido (r), semiárido (r), subúmido seco (r)); JJA: tratar individualmente (vetos: Nordeste (r), semiárido (r), subúmido seco (r)); MAM: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), semiárido (r), subúmido seco (r)); SON: tratar individualmente (vetos: Nordeste (r), semiárido (r)) | — | 0 |
| precipitação | P2_quadro.csv | P2 | 1981–2000 | **tratar individualmente** ⚠️ lista de vetos muda (× 0,5: entra Centro-Oeste (ETS ≥ 10 mm), Centro-Oeste (NSE), Nordeste (ETS ≥ 10 mm), Nordeste (MAE), Nordeste (NSE), Nordeste (detecção ≥ 1 mm %), Nordeste (r), Norte (ETS ≥ 10 mm), Sudeste (ETS ≥ 10 mm), Sudeste (ETS ≥ 20 mm), Sudeste (MAE), Sudeste (r), Sul (ETS ≥ 10 mm), Sul (MAE), Sul (NSE), Sul (r), muito úmido (ETS ≥ 10 mm), semiárido (ETS ≥ 10 mm), semiárido (NSE), semiárido (detecção ≥ 1 mm %), semiárido (r), subúmido seco (MAE), subúmido seco (NSE), subúmido seco (r), subúmido úmido (ETS ≥ 10 mm), subúmido úmido (MAE), subúmido úmido (NSE), subúmido úmido (r), úmido (ETS ≥ 10 mm), úmido (MAE), úmido (NSE), úmido (r); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Centro-Oeste (ETS ≥ 20 mm), Centro-Oeste (r), Nordeste (ETS ≥ 20 mm), Sul (ETS ≥ 20 mm), muito úmido (ETS ≥ 20 mm), semiárido (ETS ≥ 20 mm), subúmido seco (ETS ≥ 10 mm), subúmido seco (ETS ≥ 20 mm), subúmido úmido (ETS ≥ 20 mm), úmido (ETS ≥ 20 mm)) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 5.167 → 5.327 (+0.161; IC +0.054 a +0.297; p Holm 0.066) = neutro_pior; Brasil com veto em erro do R95p %, ETS ≥ 10 mm, ETS ≥ 20 mm | Centro-Oeste (ETS ≥ 20 mm); Centro-Oeste (erro do R95p %); Centro-Oeste (r); Nordeste (ETS ≥ 20 mm); Nordeste (erro do R95p %); Sudeste (erro do R95p %); Sul (ETS ≥ 20 mm); Sul (erro do R95p %); muito úmido (ETS ≥ 20 mm); semiárido (ETS ≥ 20 mm); semiárido (erro do R95p %); subúmido seco (ETS ≥ 10 mm); subúmido seco (ETS ≥ 20 mm); subúmido seco (erro do R95p %); subúmido úmido (ETS ≥ 20 mm); subúmido úmido (erro do R95p %); úmido (ETS ≥ 20 mm); úmido (erro do R95p %) | — | DJF: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), semiárido (r), subúmido seco (r)); JJA: tratar individualmente (vetos: semiárido (r)); MAM: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), semiárido (r)); SON: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), semiárido (r), subúmido seco (r)) | — | 0 |
| precipitação | P2_quadro.csv | P2 | 2001–2025 | **tratar individualmente** ⚠️ lista de vetos muda (× 0,5: entra Centro-Oeste (ETS ≥ 10 mm), Centro-Oeste (NSE), Nordeste (NSE), Nordeste (detecção ≥ 1 mm %), Nordeste (r), Norte (ETS ≥ 10 mm), Norte (ETS ≥ 20 mm), Norte (NSE), Norte (r), Sudeste (ETS ≥ 1 mm), Sudeste (ETS ≥ 10 mm), Sudeste (MAE), Sudeste (NSE), Sul (NSE), Sul (r), muito úmido (ETS ≥ 20 mm), semiárido (MAE), semiárido (NSE), semiárido (detecção ≥ 1 mm %), subúmido seco (ETS ≥ 10 mm), subúmido seco (NSE), subúmido seco (detecção ≥ 1 mm %), subúmido seco (r), subúmido úmido (ETS ≥ 10 mm), subúmido úmido (MAE), subúmido úmido (NSE), úmido (ETS ≥ 10 mm), úmido (MAE), úmido (NSE); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Centro-Oeste (ETS ≥ 20 mm), Centro-Oeste (r), Nordeste (ETS ≥ 10 mm), Nordeste (ETS ≥ 20 mm), Norte (erro do R95p %), Sudeste (ETS ≥ 20 mm), Sudeste (erro do R95p %), Sudeste (r), Sul (ETS ≥ 10 mm), Sul (ETS ≥ 20 mm), Sul (MAE), semiárido (ETS ≥ 10 mm), semiárido (ETS ≥ 20 mm), semiárido (r), subúmido seco (ETS ≥ 20 mm), subúmido úmido (ETS ≥ 20 mm), subúmido úmido (r), úmido (ETS ≥ 20 mm), úmido (r)) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 5.418 → 5.574 (+0.156; IC -0.018 a +0.282; p Holm 0.810) = neutro_pior; Brasil com veto em erro do R95p %, ETS ≥ 20 mm | Centro-Oeste (ETS ≥ 20 mm); Centro-Oeste (erro do R95p %); Centro-Oeste (r); Nordeste (ETS ≥ 10 mm); Nordeste (ETS ≥ 20 mm); Nordeste (erro do R95p %); Norte (erro do R95p %); Sudeste (ETS ≥ 20 mm); Sudeste (erro do R95p %); Sudeste (r); Sul (ETS ≥ 10 mm); Sul (ETS ≥ 20 mm); Sul (MAE); Sul (erro do R95p %); semiárido (ETS ≥ 10 mm); semiárido (ETS ≥ 20 mm); semiárido (erro do R95p %); semiárido (r); subúmido seco (ETS ≥ 20 mm); subúmido seco (erro do R95p %); subúmido úmido (ETS ≥ 20 mm); subúmido úmido (erro do R95p %); subúmido úmido (r); úmido (ETS ≥ 20 mm); úmido (erro do R95p %); úmido (r) | — | DJF: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), Sudeste (r), Sul (r), semiárido (r), subúmido úmido (r), úmido (r)); JJA: tratar individualmente; MAM: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), Sudeste (r), semiárido (r), subúmido úmido (r)); SON: tratar individualmente (vetos: Centro-Oeste (r), Sudeste (r), úmido (r)) | — | 0 |
| precipitação | P2_quadro.csv | P2 | 2026 | **executar com aviso onde não há veto** ⚠️ lista de vetos muda (× 0,5: entra Centro-Oeste (detecção ≥ 1 mm %); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Centro-Oeste (NSE)) | releitura de 2026 da fase 2 (emenda 6, item 4) | executar com aviso onde não há veto | executar com aviso onde não há veto | executar com aviso onde não há veto | |viés| %: 18.457 → 17.381 (-1.075; IC -1.939 a -0.140; p Holm 0.110) = nao_inferior | Centro-Oeste (NSE); Norte (NSE); muito úmido (NSE) | Sudeste (n = 2): região pequena: segue o clima de cada pixel; subúmido seco (n = 1): clima pequeno: segue o Brasil; subúmido úmido (n = 6): clima pequeno: segue o Brasil | JJA: executar com aviso (não inferior); MAM: executar com aviso (não inferior); SON: sem decisão (amostra pequena no Brasil, n = 6) | — | 25 |
| precipitação | P2_quadro.csv | P2 | 1961–2025 | **tratar individualmente** ⚠️ lista de vetos muda (× 0,5: entra Centro-Oeste (ETS ≥ 10 mm), Nordeste (MAE), Nordeste (NSE), Nordeste (detecção ≥ 1 mm %), Norte (ETS ≥ 10 mm), Norte (ETS ≥ 20 mm), Norte (r), Sudeste (ETS ≥ 10 mm), Sudeste (MAE), Sudeste (r), Sul (ETS ≥ 10 mm), Sul (MAE), Sul (NSE), Sul (r), muito úmido (ETS ≥ 20 mm), semiárido (MAE), semiárido (detecção ≥ 1 mm %), subúmido seco (MAE), subúmido seco (NSE), subúmido seco (detecção ≥ 1 mm %), subúmido úmido (ETS ≥ 10 mm), subúmido úmido (MAE), subúmido úmido (NSE), subúmido úmido (r), úmido (ETS ≥ 10 mm), úmido (MAE), úmido (NSE), úmido (r); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Centro-Oeste (ETS ≥ 20 mm), Centro-Oeste (NSE), Centro-Oeste (r), Nordeste (ETS ≥ 10 mm), Nordeste (ETS ≥ 20 mm), Nordeste (r), Norte (erro do R95p %), Sudeste (ETS ≥ 20 mm), Sul (ETS ≥ 20 mm), semiárido (ETS ≥ 10 mm), semiárido (ETS ≥ 20 mm), semiárido (NSE), semiárido (r), subúmido seco (ETS ≥ 10 mm), subúmido seco (ETS ≥ 20 mm), subúmido seco (r), subúmido úmido (ETS ≥ 20 mm), úmido (ETS ≥ 20 mm)) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 4.916 → 5.169 (+0.253; IC +0.149 a +0.410; p Holm 0.011) = neutro_pior; Brasil com veto em erro do R95p %, ETS ≥ 20 mm | Centro-Oeste (ETS ≥ 20 mm); Centro-Oeste (NSE); Centro-Oeste (erro do R95p %); Centro-Oeste (r); Nordeste (ETS ≥ 10 mm); Nordeste (ETS ≥ 20 mm); Nordeste (erro do R95p %); Nordeste (r); Norte (erro do R95p %); Sudeste (ETS ≥ 20 mm); Sudeste (erro do R95p %); Sul (ETS ≥ 20 mm); Sul (erro do R95p %); semiárido (ETS ≥ 10 mm); semiárido (ETS ≥ 20 mm); semiárido (NSE); semiárido (erro do R95p %); semiárido (r); subúmido seco (ETS ≥ 10 mm); subúmido seco (ETS ≥ 20 mm); subúmido seco (erro do R95p %); subúmido seco (r); subúmido úmido (ETS ≥ 20 mm); subúmido úmido (erro do R95p %); úmido (ETS ≥ 20 mm); úmido (erro do R95p %) | — | DJF: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), Sul (r), semiárido (r), subúmido úmido (r), úmido (r)); JJA: tratar individualmente (vetos: semiárido (r), subúmido seco (r)); MAM: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), semiárido (r), subúmido seco (r)); SON: tratar individualmente (vetos: Centro-Oeste (r), Nordeste (r), semiárido (r)) | — | 0 |
| evapotranspiração real × modelos (GLEAM, MOD16, MGB) | T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | **tratar individualmente** ⚠️ lista de vetos muda (BH: entra subúmido seco (KGE), úmido (r); sai —) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 6.389 → 7.598 (+1.210; IC -1.048 a +3.131; p Holm 1.000) = neutro_pior; Brasil com veto em MAE, r, KGE | Centro-Oeste (KGE); Centro-Oeste (MAE); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sudeste (MAE); Sudeste (r); Sul (KGE); Sul (r); subúmido úmido (KGE); subúmido úmido (MAE); subúmido úmido (r); úmido (KGE) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | 1981–2000 | 0 |
| evapotranspiração real × modelos (GLEAM, MOD16, MGB) | T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | **tratar individualmente** | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 5.399 → 6.278 (+0.879; IC -0.731 a +2.687; p Holm 1.000) = neutro_pior; Brasil com veto em MAE, r, KGE | Centro-Oeste (KGE); Centro-Oeste (MAE); Centro-Oeste (r); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sudeste (MAE); Sudeste (r); Sul (KGE); Sul (r); subúmido seco (KGE); subúmido seco (MAE); subúmido seco (r); subúmido úmido (KGE); subúmido úmido (MAE); subúmido úmido (r); úmido (KGE); úmido (r) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | 2001–2018 | 0 |
| evapotranspiração real × modelos (GLEAM, MOD16, MGB) | T4_quadro.csv | T4 MOD16 | 2001–2018 | **tratar individualmente** ⚠️ lista de vetos muda (BH: entra Sudeste (|viés| %), Sul (KGE), subúmido seco (KGE), subúmido úmido (MAE); sai —) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 15.940 → 17.742 (+1.801; IC -0.611 a +3.284; p Holm 0.840) = neutro_pior; Brasil com veto em KGE | Nordeste (KGE); Sudeste (KGE); Sudeste (MAE); subúmido úmido (KGE); úmido (KGE); úmido (r) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | 2002–2018 (referência cobre só 2002–2018 do período) | 0 |
| evapotranspiração real × modelos (GLEAM, MOD16, MGB) | T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | **tratar individualmente** ⚠️ lista de vetos muda (× 2: entra —; sai Sudeste (|viés| %)) ⚠️ lista de vetos muda (BH: entra subúmido úmido (MAE); sai —) | — | tratar individualmente | tratar individualmente | tratar individualmente | |viés| %: 6.648 → 9.755 (+3.107; IC +0.356 a +4.741; p Holm 0.243) = aviso | Centro-Oeste (KGE); Sudeste (MAE); Sudeste (|viés| %) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | 1981–2000 | 0 |
| evapotranspiração real × modelos (GLEAM, MOD16, MGB) | T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | **executar com aviso onde não há veto** ⚠️ depende da margem ⚠️ lista de vetos muda (BH: entra Centro-Oeste (r); sai —) | — | tratar individualmente | executar com aviso onde não há veto | executar com aviso onde não há veto | |viés| %: 7.860 → 7.564 (-0.296; IC -2.378 a +2.195; p Holm 1.000) = nao_inferior | Centro-Oeste (KGE); Nordeste (KGE); subúmido úmido (KGE) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | 2001–2014 (referência cobre só 2001–2014 do período) | 0 |
| evapotranspiração real × GLEAM (T5a) | T5_quadro.csv | T5a | 1981–2000 | **tratar individualmente (o Brasil piora em outra métrica)** | — | tratar individualmente (o Brasil piora em outra métrica) | tratar individualmente (o Brasil piora em outra métrica) | tratar individualmente (o Brasil piora em outra métrica) | |viés| %: 22.601 → 16.905 (-5.696; IC -7.834 a -2.703; p Holm 0.011) = melhora; Brasil com veto em r, KGE | Centro-Oeste (KGE); Centro-Oeste (r); Nordeste (KGE); Norte (KGE); Sudeste (KGE); Sudeste (r); Sul (KGE); Sul (r); semiárido (KGE); subúmido seco (KGE); subúmido úmido (KGE); subúmido úmido (r); úmido (KGE); úmido (r) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| evapotranspiração real × GLEAM (T5a) | T5_quadro.csv | T5a | 2001–2018 | **tratar individualmente (o Brasil piora em outra métrica)** | — | tratar individualmente (o Brasil piora em outra métrica) | tratar individualmente (o Brasil piora em outra métrica) | tratar individualmente (o Brasil piora em outra métrica) | |viés| %: 15.723 → 12.852 (-2.871; IC -5.399 a -0.106; p Holm 0.344) = nao_inferior; Brasil com veto em KGE | Centro-Oeste (KGE); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sul (KGE); Sul (r); semiárido (KGE); subúmido seco (KGE); subúmido úmido (KGE); úmido (KGE) | muito úmido (n = 8): clima pequeno: segue o Brasil | — | — | 0 |
| umidade do solo 0–5 cm | U_quadro.csv | U2 | 2015–2023 | **executar com aviso onde não há veto** ⚠️ muda com BH ⚠️ lista de vetos muda (× 0,5: entra Sul (r das anomalias); sai —) ⚠️ lista de vetos muda (× 2: entra —; sai Norte (r das anomalias)) ⚠️ lista de vetos muda (BH: entra subúmido úmido (RMSE); sai —) | — | executar com aviso onde não há veto | executar com aviso onde não há veto | executar onde não há veto | |viés| (unidade): 0.058 → 0.052 (-0.006; IC -0.011 a -0.001; p Holm 0.140) = nao_inferior | Norte (r das anomalias); Norte (r); muito úmido (r das anomalias); muito úmido (r); subúmido úmido (|viés| (unidade)); úmido (r) | — | — | — | 0 |
| umidade do solo 0–5 cm | U_quadro.csv | U1 | 2026 | **executar onde não há veto** ⚠️ lista de vetos muda (× 2: entra —; sai Norte (r das anomalias), Sul (r das anomalias)) ⚠️ lista de vetos muda (BH: entra Sul (r); sai —) | — | executar onde não há veto | executar onde não há veto | executar onde não há veto | |viés| (unidade): 0.057 → 0.049 (-0.008; IC -0.013 a -0.003; p Holm 0.016) = melhora | Norte (r das anomalias); Norte (r); Sul (r das anomalias); muito úmido (r das anomalias); muito úmido (r); subúmido úmido (|viés| (unidade)); úmido (r) | — | — | — | 0 |

## Decisão por variável × período (evapotranspiração real: balanço com T4 e T5a do mesmo período, emendas 2 e 7)

| Variável | Período | Testes | Decisão conjunta | Estratos vetados (soma dos testes) | Aviso |
|---|---|---|---|---|---|
| evapotranspiração real | 1961–1979 | T2 | **executar** | — | período sem T4/T5a: decide o balanço, com aviso |
| evapotranspiração real | 1981–2000 | T3, T4 GLEAM (CAMELS-BR), T4 MGB (CAMELS-BR), T5a | **tratar individualmente (veto no Brasil em T4 GLEAM (CAMELS-BR), T5a)** | Centro-Oeste (KGE); Centro-Oeste (MAE); Centro-Oeste (r); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sudeste (MAE); Sudeste (r); Sudeste (|viés| %); Sul (KGE); Sul (r); semiárido (KGE); subúmido seco (KGE); subúmido úmido (KGE); subúmido úmido (MAE); subúmido úmido (r); úmido (KGE); úmido (r) | T4 GLEAM (CAMELS-BR): aviso no Brasil (não muda a decisão); T4 MGB (CAMELS-BR): aviso no Brasil (não muda a decisão) |
| evapotranspiração real | 2001–2018 | T3, T4 GLEAM (CAMELS-BR), T4 MGB (CAMELS-BR), T4 MOD16, T5a | **tratar individualmente (veto no Brasil em T4 GLEAM (CAMELS-BR), T4 MOD16, T5a)** | Centro-Oeste (KGE); Centro-Oeste (MAE); Centro-Oeste (r); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sudeste (MAE); Sudeste (r); Sul (KGE); Sul (r); semiárido (KGE); subúmido seco (KGE); subúmido seco (MAE); subúmido seco (r); subúmido úmido (KGE); subúmido úmido (MAE); subúmido úmido (r); úmido (KGE); úmido (r) | T4 MOD16: referência cobre só 2002–2018 do período; T4 MGB (CAMELS-BR): referência cobre só 2001–2014 do período; T4 GLEAM (CAMELS-BR): aviso no Brasil (não muda a decisão); T4 MOD16: aviso no Brasil (não muda a decisão); T4 MGB (CAMELS-BR): aviso no Brasil (não muda a decisão); T5a: aviso no Brasil (não muda a decisão) |
| evapotranspiração real | 2020–2025 | T1 | **executar** | — | período sem T4/T5a: decide o balanço, com aviso |

## Estações do ano (só aviso: emenda 5, item 1.3)

| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto | Linhas sem dado |
|---|---|---|---|---|---|
| P1_quadro.csv | P1 | 2000–2012 · DJF | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2000–2012 · JJA | executar | — | 0 |
| P1_quadro.csv | P1 | 2000–2012 · MAM | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2000–2012 · SON | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2000–2026 · DJF | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2000–2026 · JJA | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2000–2026 · MAM | executar | — | 0 |
| P1_quadro.csv | P1 | 2000–2026 · SON | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2013–2025 · DJF | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2013–2025 · JJA | executar | — | 0 |
| P1_quadro.csv | P1 | 2013–2025 · MAM | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2013–2025 · SON | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2026 · DJF | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2026 · JJA | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2026 · MAM | executar com aviso (não inferior) | — | 0 |
| P1_quadro.csv | P1 | 2026 · SON | tratar individualmente | — | 0 |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | tratar individualmente | Sudeste (ETS ≥ 1 mm); subúmido úmido (ETS ≥ 1 mm); úmido (ETS ≥ 1 mm); úmido (r) | 0 |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | tratar individualmente | Sudeste (ETS ≥ 1 mm) | 0 |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | tratar individualmente | Nordeste (r); Sudeste (ETS ≥ 1 mm); Sul (ETS ≥ 1 mm); muito úmido (ETS ≥ 1 mm); semiárido (r); subúmido úmido (ETS ≥ 1 mm); úmido (ETS ≥ 1 mm) | 0 |
| P2A_quadro.csv | P2A | 1961–2025 · SON | tratar individualmente | Centro-Oeste (r); Sudeste (ETS ≥ 1 mm); Sul (ETS ≥ 1 mm); Sul (r); subúmido úmido (ETS ≥ 1 mm); subúmido úmido (r) | 0 |
| P2A_quadro.csv | P2A | 2026 · DJF | sem decisão (amostra pequena no Brasil, n = 4) | — | 21 |
| P2A_quadro.csv | P2A | 2026 · JJA | sem decisão (amostra pequena no Brasil, n = 3) | — | 21 |
| P2A_quadro.csv | P2A | 2026 · MAM | sem decisão (amostra pequena no Brasil, n = 5) | — | 21 |
| P2_quadro.csv | P2 | 1961–1980 · DJF | tratar individualmente | Centro-Oeste (r); Nordeste (r); muito úmido (r); semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 1961–1980 · JJA | tratar individualmente | Nordeste (r); semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 1961–1980 · MAM | tratar individualmente | Centro-Oeste (r); Nordeste (r); semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 1961–1980 · SON | tratar individualmente | Nordeste (r); semiárido (r) | 0 |
| P2_quadro.csv | P2 | 1961–2025 · DJF | tratar individualmente | Centro-Oeste (r); Nordeste (r); Sul (r); semiárido (r); subúmido úmido (r); úmido (r) | 0 |
| P2_quadro.csv | P2 | 1961–2025 · JJA | tratar individualmente | semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 1961–2025 · MAM | tratar individualmente | Centro-Oeste (r); Nordeste (r); semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 1961–2025 · SON | tratar individualmente | Centro-Oeste (r); Nordeste (r); semiárido (r) | 0 |
| P2_quadro.csv | P2 | 1981–2000 · DJF | tratar individualmente | Centro-Oeste (r); Nordeste (r); semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 1981–2000 · JJA | tratar individualmente | semiárido (r) | 0 |
| P2_quadro.csv | P2 | 1981–2000 · MAM | tratar individualmente | Centro-Oeste (r); Nordeste (r); semiárido (r) | 0 |
| P2_quadro.csv | P2 | 1981–2000 · SON | tratar individualmente | Centro-Oeste (r); Nordeste (r); semiárido (r); subúmido seco (r) | 0 |
| P2_quadro.csv | P2 | 2001–2025 · DJF | tratar individualmente | Centro-Oeste (r); Nordeste (r); Sudeste (r); Sul (r); semiárido (r); subúmido úmido (r); úmido (r) | 0 |
| P2_quadro.csv | P2 | 2001–2025 · JJA | tratar individualmente | — | 0 |
| P2_quadro.csv | P2 | 2001–2025 · MAM | tratar individualmente | Centro-Oeste (r); Nordeste (r); Sudeste (r); semiárido (r); subúmido úmido (r) | 0 |
| P2_quadro.csv | P2 | 2001–2025 · SON | tratar individualmente | Centro-Oeste (r); Sudeste (r); úmido (r) | 0 |
| P2_quadro.csv | P2 | 2026 · DJF | executar | — | 0 |
| P2_quadro.csv | P2 | 2026 · JJA | executar com aviso (não inferior) | — | 0 |
| P2_quadro.csv | P2 | 2026 · MAM | executar com aviso (não inferior) | — | 0 |
| P2_quadro.csv | P2 | 2026 · SON | sem decisão (amostra pequena no Brasil, n = 6) | — | 18 |

## Quadros fora da lista fixa (só leitura: emenda 5, item 1.1)

| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto | Linhas sem dado |
|---|---|---|---|---|---|
| HIST_quadro.csv | U2 | 2015–2023 | executar onde não há veto | Norte (r); muito úmido (r) | 0 |
| LOCAL_quadro.csv | U1 | 2026 | executar com aviso onde não há veto | Norte (r); muito úmido (r) | 0 |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | tratar individualmente | Centro-Oeste (r); Nordeste (r); Norte (r); Sudeste (r); Sul (r); muito úmido (r); semiárido (r); subúmido seco (r); subúmido úmido (r); úmido (r) | 0 |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | tratar individualmente | Centro-Oeste (r); Nordeste (r); Norte (r); Sudeste (r); Sul (r); muito úmido (r); semiárido (r); subúmido seco (r); subúmido úmido (r); úmido (r) | 0 |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | executar onde não há veto | Norte (r das anomalias); Norte (r); muito úmido (r das anomalias); muito úmido (r); subúmido úmido (|viés| (unidade)) | 0 |

Linhas sem dado (n = 0 ou números vazios), fora da conta: 252 no total.

## Todas as linhas (classe pela regra do D38 ao lado da situação do D37)

| Fonte | Teste | Período | Papel | Estrato | Valor | n | Métrica | Atual | SAB_V2 | Mudança (IC 95%) | p Holm | D37 | D38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | Brasil | Brasil | 442 | KGE | -1.130 | -0.623 | +0.507 (IC +0.318 a +0.634) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | Brasil | Brasil | 442 | |viés| % | 82.468% | 73.437% | -9.032 pontos (IC -11.189 a -7.053) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | Brasil | Brasil | 442 | r | 0.684 | 0.667 | -0.017 (IC -0.043 a +0.004) | 1.000 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | Brasil | Brasil | 442 | RMSE | 26.251 mm/mês | 22.908 mm/mês | -3.343 mm/mês (IC -4.945 a -2.074) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Norte | 35 | KGE | -0.131 | 0.063 | +0.194 (IC +0.060 a +0.262) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Norte | 35 | |viés| % | 87.288% | 76.438% | -10.850 pontos (IC -13.856 a -6.987) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Norte | 35 | r | 0.814 | 0.779 | -0.035 (IC -0.115 a +0.014) | 1.000 | aviso | aviso |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Norte | 35 | RMSE | 58.003 mm/mês | 50.580 mm/mês | -7.423 mm/mês (IC -15.772 a -1.231) | 0.012 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Nordeste | 95 | KGE | -2.253 | -1.185 | +1.068 (IC +0.261 a +1.551) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Nordeste | 95 | |viés| % | 84.370% | 86.895% | +2.525 pontos (IC -5.433 a +7.106) | 0.458 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Nordeste | 95 | r | 0.432 | 0.444 | +0.013 (IC -0.043 a +0.087) | 1.000 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Nordeste | 95 | RMSE | 5.312 mm/mês | 4.792 mm/mês | -0.520 mm/mês (IC -1.234 a +0.133) | 0.260 | neutro | nao_inferior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Centro-Oeste | 40 | KGE | -1.052 | -0.834 | +0.218 (IC -0.209 a +0.562) | 0.416 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Centro-Oeste | 40 | |viés| % | 91.144% | 77.723% | -13.421 pontos (IC -16.069 a -9.905) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Centro-Oeste | 40 | r | 0.716 | 0.589 | -0.127 (IC -0.164 a -0.032) | 0.040 | veto | veto |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Centro-Oeste | 40 | RMSE | 30.083 mm/mês | 26.026 mm/mês | -4.057 mm/mês (IC -6.975 a -1.721) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sudeste | 170 | KGE | -1.543 | -0.982 | +0.561 (IC +0.469 a +0.709) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sudeste | 170 | |viés| % | 82.095% | 72.962% | -9.134 pontos (IC -13.883 a -6.256) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sudeste | 170 | r | 0.715 | 0.709 | -0.006 (IC -0.056 a +0.023) | 1.000 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sudeste | 170 | RMSE | 23.672 mm/mês | 20.750 mm/mês | -2.921 mm/mês (IC -4.503 a -1.341) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sul | 102 | KGE | -0.170 | -0.063 | +0.106 (IC +0.036 a +0.232) | 0.012 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sul | 102 | |viés| % | 76.150% | 63.003% | -13.147 pontos (IC -17.022 a -9.955) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sul | 102 | r | 0.648 | 0.680 | +0.032 (IC -0.011 a +0.075) | 1.000 | neutro | nao_inferior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | região | Sul | 102 | RMSE | 34.232 mm/mês | 29.210 mm/mês | -5.022 mm/mês (IC -6.491 a -3.425) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | semiárido | 43 | KGE | -1.165 | -0.562 | +0.602 (IC +0.124 a +0.908) | 0.018 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | semiárido | 43 | |viés| % | 77.932% | 82.198% | +4.266 pontos (IC -0.559 a +15.510) | 0.148 | aviso | aviso |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | semiárido | 43 | r | 0.506 | 0.481 | -0.025 (IC -0.059 a +0.081) | 1.000 | aviso | aviso |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | semiárido | 43 | RMSE | 3.625 mm/mês | 3.260 mm/mês | -0.364 mm/mês (IC -1.171 a +0.322) | 0.260 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido seco | 47 | KGE | -1.703 | -1.044 | +0.659 (IC +0.299 a +1.223) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido seco | 47 | |viés| % | 76.501% | 71.258% | -5.243 pontos (IC -11.217 a -0.546) | 0.111 | neutro | nao_inferior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido seco | 47 | r | 0.605 | 0.585 | -0.020 (IC -0.118 a +0.053) | 1.000 | neutro | neutro_pior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido seco | 47 | RMSE | 10.180 mm/mês | 9.145 mm/mês | -1.035 mm/mês (IC -2.848 a +0.264) | 0.255 | neutro | nao_inferior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido úmido | 203 | KGE | -1.550 | -1.019 | +0.532 (IC +0.425 a +0.664) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido úmido | 203 | |viés| % | 86.339% | 74.726% | -11.613 pontos (IC -13.838 a -8.324) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido úmido | 203 | r | 0.708 | 0.662 | -0.046 (IC -0.081 a -0.019) | 0.011 | veto | veto |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | subúmido úmido | 203 | RMSE | 25.082 mm/mês | 21.974 mm/mês | -3.109 mm/mês (IC -4.418 a -1.833) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | úmido | 140 | KGE | -0.236 | -0.134 | +0.102 (IC +0.041 a +0.361) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | úmido | 140 | |viés| % | 79.800% | 67.967% | -11.834 pontos (IC -15.429 a -8.760) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | úmido | 140 | r | 0.686 | 0.714 | +0.028 (IC -0.015 a +0.059) | 1.000 | neutro | nao_inferior |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | úmido | 140 | RMSE | 37.830 mm/mês | 32.141 mm/mês | -5.688 mm/mês (IC -7.093 a -3.719) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | muito úmido | 9 | KGE | 0.163 | 0.204 | +0.041 (IC -0.018 a +0.438) | 0.416 | pequeno | pequeno |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | muito úmido | 9 | |viés| % | 80.440% | 74.560% | -5.880 pontos (IC -20.953 a -2.611) | 0.011 | pequeno | pequeno |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | muito úmido | 9 | r | 0.793 | 0.798 | +0.005 (IC -0.171 a +0.123) | 1.000 | pequeno | pequeno |
| B5_quadro.csv | B5 atual→S0 | 2001–2018 | decide | clima | muito úmido | 9 | RMSE | 119.778 mm/mês | 109.928 mm/mês | -9.850 mm/mês (IC -19.005 a -1.081) | 0.011 | pequeno | pequeno |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | Brasil | Brasil | 442 | KGE | -0.623 | 0.504 | +1.128 (IC +0.852 a +1.335) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | Brasil | Brasil | 442 | |viés| % | 73.437% | 18.912% | -54.525 pontos (IC -57.632 a -50.355) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | Brasil | Brasil | 442 | r | 0.667 | 0.796 | +0.130 (IC +0.109 a +0.164) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | Brasil | Brasil | 442 | RMSE | 22.908 mm/mês | 13.544 mm/mês | -9.364 mm/mês (IC -10.756 a -6.776) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Norte | 35 | KGE | 0.063 | 0.720 | +0.657 (IC +0.572 a +0.720) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Norte | 35 | |viés| % | 76.438% | 13.280% | -63.158 pontos (IC -69.495 a -58.045) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Norte | 35 | r | 0.779 | 0.881 | +0.102 (IC +0.048 a +0.173) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Norte | 35 | RMSE | 50.580 mm/mês | 20.402 mm/mês | -30.178 mm/mês (IC -39.854 a -16.034) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Nordeste | 95 | KGE | -1.185 | -0.206 | +0.979 (IC +0.334 a +1.815) | 0.024 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Nordeste | 95 | |viés| % | 86.895% | 56.498% | -30.397 pontos (IC -47.481 a -14.635) | 0.032 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Nordeste | 95 | r | 0.444 | 0.598 | +0.154 (IC +0.065 a +0.218) | 0.018 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Nordeste | 95 | RMSE | 4.792 mm/mês | 5.361 mm/mês | +0.568 mm/mês (IC -1.203 a +1.261) | 0.710 | aviso | aviso |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Centro-Oeste | 40 | KGE | -0.834 | 0.407 | +1.241 (IC +0.788 a +1.989) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Centro-Oeste | 40 | |viés| % | 77.723% | 20.547% | -57.176 pontos (IC -64.707 a -51.701) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Centro-Oeste | 40 | r | 0.589 | 0.778 | +0.190 (IC +0.093 a +0.245) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Centro-Oeste | 40 | RMSE | 26.026 mm/mês | 15.255 mm/mês | -10.772 mm/mês (IC -16.458 a -7.533) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sudeste | 170 | KGE | -0.982 | 0.563 | +1.544 (IC +1.250 a +1.689) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sudeste | 170 | |viés| % | 72.962% | 14.197% | -58.765 pontos (IC -62.837 a -52.166) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sudeste | 170 | r | 0.709 | 0.811 | +0.101 (IC +0.062 a +0.154) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sudeste | 170 | RMSE | 20.750 mm/mês | 12.026 mm/mês | -8.724 mm/mês (IC -13.382 a -5.728) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sul | 102 | KGE | -0.063 | 0.616 | +0.679 (IC +0.563 a +0.807) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sul | 102 | |viés| % | 63.003% | 17.146% | -45.858 pontos (IC -52.072 a -40.424) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sul | 102 | r | 0.680 | 0.810 | +0.130 (IC +0.082 a +0.202) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | região | Sul | 102 | RMSE | 29.210 mm/mês | 19.326 mm/mês | -9.884 mm/mês (IC -13.156 a -7.237) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | semiárido | 43 | KGE | -0.562 | -0.063 | +0.499 (IC -0.414 a +1.045) | 0.337 | neutro | neutro_pior |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | semiárido | 43 | |viés| % | 82.198% | 67.698% | -14.500 pontos (IC -33.821 a +53.107) | 0.560 | neutro | neutro_pior |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | semiárido | 43 | r | 0.481 | 0.595 | +0.115 (IC -0.023 a +0.174) | 0.180 | neutro | neutro_pior |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | semiárido | 43 | RMSE | 3.260 mm/mês | 4.492 mm/mês | +1.232 mm/mês (IC +0.152 a +1.913) | 0.108 | aviso | aviso |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido seco | 47 | KGE | -1.044 | 0.265 | +1.309 (IC +0.145 a +1.571) | 0.062 | neutro | nao_inferior |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido seco | 47 | |viés| % | 71.258% | 34.644% | -36.614 pontos (IC -54.663 a -16.263) | 0.024 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido seco | 47 | r | 0.585 | 0.767 | +0.182 (IC +0.104 a +0.217) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido seco | 47 | RMSE | 9.145 mm/mês | 8.074 mm/mês | -1.071 mm/mês (IC -3.022 a +1.096) | 0.710 | neutro | neutro_pior |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido úmido | 203 | KGE | -1.019 | 0.489 | +1.507 (IC +1.232 a +1.667) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido úmido | 203 | |viés| % | 74.726% | 17.256% | -57.470 pontos (IC -63.159 a -52.719) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido úmido | 203 | r | 0.662 | 0.806 | +0.144 (IC +0.117 a +0.179) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | subúmido úmido | 203 | RMSE | 21.974 mm/mês | 12.524 mm/mês | -9.449 mm/mês (IC -11.358 a -7.184) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | úmido | 140 | KGE | -0.134 | 0.601 | +0.735 (IC +0.569 a +0.857) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | úmido | 140 | |viés| % | 67.967% | 17.163% | -50.804 pontos (IC -57.493 a -43.339) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | úmido | 140 | r | 0.714 | 0.819 | +0.105 (IC +0.072 a +0.164) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | úmido | 140 | RMSE | 32.141 mm/mês | 20.292 mm/mês | -11.850 mm/mês (IC -14.921 a -9.784) | 0.011 | melhora | melhora |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | muito úmido | 9 | KGE | 0.204 | 0.779 | +0.575 (IC +0.451 a +0.630) | 0.011 | pequeno | pequeno |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | muito úmido | 9 | |viés| % | 74.560% | 7.912% | -66.648 pontos (IC -69.653 a -49.619) | 0.011 | pequeno | pequeno |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | muito úmido | 9 | r | 0.798 | 0.830 | +0.032 (IC -0.026 a +0.211) | 0.180 | pequeno | pequeno |
| B5_quadro.csv | B5 S0→S1 | 2001–2018 | decide | clima | muito úmido | 9 | RMSE | 109.928 mm/mês | 36.383 mm/mês | -73.545 mm/mês (IC -94.425 a -33.946) | 0.032 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 1981–2000 | decide | Brasil | Brasil | 512 | KGE | 0.035 | 0.692 | +0.656 (IC +0.487 a +0.759) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | Brasil | Brasil | 512 | |viés| % | 35.950% | 13.501% | -22.450 pontos (IC -27.459 a -18.240) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | Brasil | Brasil | 512 | NSE | -0.179 | 0.668 | +0.847 (IC +0.692 a +1.076) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | Brasil | Brasil | 512 | r | 0.723 | 0.888 | +0.165 (IC +0.150 a +0.178) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | Brasil | Brasil | 512 | RMSE | 38.336 mm/mês | 19.544 mm/mês | -18.792 mm/mês (IC -21.521 a -16.138) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Norte | 38 | KGE | 0.282 | 0.700 | +0.418 (IC +0.265 a +0.793) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Norte | 38 | |viés| % | 39.962% | 13.299% | -26.663 pontos (IC -42.393 a -9.760) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Norte | 38 | NSE | 0.002 | 0.704 | +0.702 (IC +0.442 a +1.019) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Norte | 38 | r | 0.758 | 0.883 | +0.125 (IC +0.087 a +0.169) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Norte | 38 | RMSE | 50.675 mm/mês | 26.462 mm/mês | -24.213 mm/mês (IC -35.640 a -12.404) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Nordeste | 84 | KGE | -0.554 | 0.275 | +0.828 (IC +0.335 a +1.222) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Nordeste | 84 | |viés| % | 56.880% | 40.815% | -16.065 pontos (IC -26.657 a -1.773) | 0.078 | neutro | nao_inferior |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Nordeste | 84 | NSE | -0.789 | 0.175 | +0.964 (IC +0.572 a +2.819) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Nordeste | 84 | r | 0.651 | 0.834 | +0.182 (IC +0.117 a +0.305) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Nordeste | 84 | RMSE | 25.980 mm/mês | 14.089 mm/mês | -11.891 mm/mês (IC -16.314 a -6.766) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Centro-Oeste | 59 | KGE | -0.256 | 0.562 | +0.819 (IC +0.637 a +0.960) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Centro-Oeste | 59 | |viés| % | 54.319% | 15.564% | -38.755 pontos (IC -48.242 a -21.082) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Centro-Oeste | 59 | NSE | -0.844 | 0.467 | +1.311 (IC +0.939 a +2.153) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Centro-Oeste | 59 | r | 0.651 | 0.849 | +0.198 (IC +0.127 a +0.266) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Centro-Oeste | 59 | RMSE | 30.853 mm/mês | 17.798 mm/mês | -13.055 mm/mês (IC -21.702 a -8.662) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sudeste | 193 | KGE | -0.126 | 0.690 | +0.816 (IC +0.690 a +0.900) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sudeste | 193 | |viés| % | 39.856% | 15.247% | -24.609 pontos (IC -32.499 a -16.438) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sudeste | 193 | NSE | -0.380 | 0.680 | +1.060 (IC +0.873 a +1.568) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sudeste | 193 | r | 0.762 | 0.898 | +0.136 (IC +0.124 a +0.161) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sudeste | 193 | RMSE | 35.939 mm/mês | 16.076 mm/mês | -19.863 mm/mês (IC -25.072 a -17.474) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sul | 138 | KGE | 0.566 | 0.819 | +0.254 (IC +0.193 a +0.331) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sul | 138 | |viés| % | 24.664% | 7.007% | -17.657 pontos (IC -23.903 a -12.587) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sul | 138 | NSE | 0.328 | 0.773 | +0.445 (IC +0.384 a +0.549) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sul | 138 | r | 0.707 | 0.904 | +0.197 (IC +0.178 a +0.217) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | região | Sul | 138 | RMSE | 48.338 mm/mês | 26.116 mm/mês | -22.222 mm/mês (IC -25.906 a -18.212) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | semiárido | 15 | KGE | -1.342 | -0.580 | +0.762 (IC +0.401 a +4.638) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | semiárido | 15 | |viés| % | 20.391% | 31.787% | +11.396 pontos (IC -2.895 a +28.552) | 0.086 | aviso | aviso |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | semiárido | 15 | NSE | -24.297 | -0.138 | +24.159 (IC +1.826 a +60.505) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | semiárido | 15 | r | 0.645 | 0.835 | +0.190 (IC +0.084 a +0.206) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | semiárido | 15 | RMSE | 33.292 mm/mês | 9.110 mm/mês | -24.182 mm/mês (IC -58.847 a -7.109) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido seco | 50 | KGE | -0.413 | 0.448 | +0.861 (IC +0.463 a +1.585) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido seco | 50 | |viés| % | 49.568% | 26.490% | -23.077 pontos (IC -42.518 a -8.242) | 0.020 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido seco | 50 | NSE | -2.675 | 0.420 | +3.095 (IC +0.764 a +11.533) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido seco | 50 | r | 0.728 | 0.859 | +0.131 (IC +0.088 a +0.164) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido seco | 50 | RMSE | 22.386 mm/mês | 11.834 mm/mês | -10.552 mm/mês (IC -21.328 a -9.082) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido úmido | 273 | KGE | -0.125 | 0.643 | +0.768 (IC +0.689 a +0.853) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido úmido | 273 | |viés| % | 40.736% | 15.712% | -25.024 pontos (IC -32.397 a -19.187) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido úmido | 273 | NSE | -0.448 | 0.632 | +1.081 (IC +0.879 a +1.364) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido úmido | 273 | r | 0.726 | 0.885 | +0.159 (IC +0.139 a +0.179) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | subúmido úmido | 273 | RMSE | 34.599 mm/mês | 17.278 mm/mês | -17.321 mm/mês (IC -19.897 a -14.095) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | úmido | 166 | KGE | 0.528 | 0.790 | +0.263 (IC +0.202 a +0.395) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | úmido | 166 | |viés| % | 28.982% | 9.656% | -19.325 pontos (IC -24.338 a -14.040) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | úmido | 166 | NSE | 0.268 | 0.765 | +0.497 (IC +0.413 a +0.649) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | úmido | 166 | r | 0.725 | 0.902 | +0.178 (IC +0.156 a +0.201) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | úmido | 166 | RMSE | 48.474 mm/mês | 26.879 mm/mês | -21.595 mm/mês (IC -25.521 a -18.297) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | muito úmido | 8 | KGE | 0.464 | 0.765 | +0.302 (IC +0.120 a +0.666) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | muito úmido | 8 | |viés| % | 25.188% | 12.804% | -12.385 pontos (IC -41.812 a -1.097) | 0.054 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | muito úmido | 8 | NSE | 0.091 | 0.684 | +0.593 (IC +0.408 a +1.982) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | muito úmido | 8 | r | 0.654 | 0.872 | +0.219 (IC +0.131 a +0.248) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 1981–2000 | decide | clima | muito úmido | 8 | RMSE | 77.398 mm/mês | 42.669 mm/mês | -34.729 mm/mês (IC -47.646 a -24.634) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 2001–2018 | decide | Brasil | Brasil | 512 | KGE | 0.141 | 0.696 | +0.555 (IC +0.460 a +0.624) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | Brasil | Brasil | 512 | |viés| % | 42.344% | 15.003% | -27.341 pontos (IC -30.531 a -23.978) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | Brasil | Brasil | 512 | NSE | -0.020 | 0.703 | +0.723 (IC +0.614 a +0.865) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | Brasil | Brasil | 512 | r | 0.749 | 0.894 | +0.145 (IC +0.126 a +0.171) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | Brasil | Brasil | 512 | RMSE | 33.248 mm/mês | 18.010 mm/mês | -15.239 mm/mês (IC -18.065 a -13.349) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Norte | 38 | KGE | 0.246 | 0.665 | +0.419 (IC +0.233 a +0.531) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Norte | 38 | |viés| % | 46.898% | 11.789% | -35.108 pontos (IC -42.472 a -16.137) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Norte | 38 | NSE | 0.037 | 0.652 | +0.614 (IC +0.387 a +0.846) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Norte | 38 | r | 0.796 | 0.879 | +0.082 (IC +0.052 a +0.138) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Norte | 38 | RMSE | 50.758 mm/mês | 27.370 mm/mês | -23.388 mm/mês (IC -34.414 a -10.206) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Nordeste | 84 | KGE | -0.319 | 0.261 | +0.580 (IC +0.395 a +1.008) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Nordeste | 84 | |viés| % | 57.945% | 32.643% | -25.302 pontos (IC -31.702 a -10.401) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Nordeste | 84 | NSE | -1.061 | 0.131 | +1.192 (IC +0.600 a +2.419) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Nordeste | 84 | r | 0.618 | 0.823 | +0.205 (IC +0.084 a +0.271) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Nordeste | 84 | RMSE | 17.721 mm/mês | 11.004 mm/mês | -6.717 mm/mês (IC -10.750 a -3.521) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Centro-Oeste | 59 | KGE | -0.276 | 0.548 | +0.824 (IC +0.632 a +0.940) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Centro-Oeste | 59 | |viés| % | 58.135% | 20.982% | -37.153 pontos (IC -46.128 a -29.548) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Centro-Oeste | 59 | NSE | -0.673 | 0.478 | +1.152 (IC +0.904 a +2.188) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Centro-Oeste | 59 | r | 0.753 | 0.881 | +0.129 (IC +0.104 a +0.176) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Centro-Oeste | 59 | RMSE | 29.348 mm/mês | 16.197 mm/mês | -13.151 mm/mês (IC -17.640 a -9.664) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sudeste | 193 | KGE | 0.079 | 0.727 | +0.647 (IC +0.578 a +0.705) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sudeste | 193 | |viés| % | 42.116% | 14.282% | -27.834 pontos (IC -33.771 a -20.126) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sudeste | 193 | NSE | -0.042 | 0.750 | +0.791 (IC +0.609 a +1.025) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sudeste | 193 | r | 0.806 | 0.908 | +0.102 (IC +0.083 a +0.146) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sudeste | 193 | RMSE | 30.678 mm/mês | 14.477 mm/mês | -16.201 mm/mês (IC -19.047 a -11.626) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sul | 138 | KGE | 0.499 | 0.796 | +0.296 (IC +0.248 a +0.366) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sul | 138 | |viés| % | 36.027% | 9.400% | -26.627 pontos (IC -29.999 a -21.109) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sul | 138 | NSE | 0.272 | 0.770 | +0.498 (IC +0.453 a +0.608) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sul | 138 | r | 0.701 | 0.904 | +0.203 (IC +0.180 a +0.244) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | região | Sul | 138 | RMSE | 45.756 mm/mês | 23.849 mm/mês | -21.907 mm/mês (IC -24.946 a -18.076) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | semiárido | 15 | KGE | -1.587 | -0.547 | +1.041 (IC -0.206 a +1.778) | 0.081 | neutro | neutro_pior |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | semiárido | 15 | |viés| % | 35.396% | 36.618% | +1.221 pontos (IC -11.496 a +25.818) | 0.715 | neutro | neutro_pior |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | semiárido | 15 | NSE | -3.643 | -0.965 | +2.678 (IC +0.342 a +4.418) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | semiárido | 15 | r | 0.689 | 0.791 | +0.102 (IC +0.058 a +0.205) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | semiárido | 15 | RMSE | 12.151 mm/mês | 7.436 mm/mês | -4.715 mm/mês (IC -9.012 a -2.726) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido seco | 50 | KGE | -0.032 | 0.432 | +0.464 (IC +0.142 a +1.039) | 0.018 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido seco | 50 | |viés| % | 50.591% | 28.675% | -21.916 pontos (IC -33.323 a -11.827) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido seco | 50 | NSE | -0.644 | 0.295 | +0.940 (IC +0.376 a +5.221) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido seco | 50 | r | 0.738 | 0.851 | +0.113 (IC +0.060 a +0.176) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido seco | 50 | RMSE | 16.766 mm/mês | 9.635 mm/mês | -7.131 mm/mês (IC -11.771 a -4.560) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido úmido | 273 | KGE | 0.011 | 0.671 | +0.660 (IC +0.589 a +0.724) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido úmido | 273 | |viés| % | 46.562% | 16.537% | -30.026 pontos (IC -36.228 a -25.190) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido úmido | 273 | NSE | -0.166 | 0.683 | +0.850 (IC +0.696 a +1.091) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido úmido | 273 | r | 0.779 | 0.896 | +0.118 (IC +0.097 a +0.142) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | subúmido úmido | 273 | RMSE | 29.785 mm/mês | 15.362 mm/mês | -14.423 mm/mês (IC -16.472 a -12.076) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | úmido | 166 | KGE | 0.467 | 0.781 | +0.314 (IC +0.259 a +0.437) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | úmido | 166 | |viés| % | 36.594% | 9.894% | -26.700 pontos (IC -30.467 a -22.951) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | úmido | 166 | NSE | 0.230 | 0.766 | +0.537 (IC +0.466 a +0.705) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | úmido | 166 | r | 0.721 | 0.904 | +0.183 (IC +0.161 a +0.214) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | úmido | 166 | RMSE | 46.554 mm/mês | 24.934 mm/mês | -21.620 mm/mês (IC -24.674 a -18.830) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | muito úmido | 8 | KGE | 0.485 | 0.762 | +0.278 (IC +0.169 a +0.678) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | muito úmido | 8 | |viés| % | 25.709% | 9.260% | -16.449 pontos (IC -47.349 a -7.112) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | muito úmido | 8 | NSE | 0.071 | 0.698 | +0.627 (IC +0.405 a +1.753) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | muito úmido | 8 | r | 0.641 | 0.854 | +0.213 (IC +0.113 a +0.254) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B3 | 2001–2018 | decide | clima | muito úmido | 8 | RMSE | 72.674 mm/mês | 41.965 mm/mês | -30.709 mm/mês (IC -47.838 a -24.284) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | B4 | 2026 | decide | Brasil | Brasil | 240 | |viés| % | 35.855% | 25.806% | -10.050 pontos (IC -18.937 a -3.715) | 0.024 | melhora | melhora |
| HIST_quadro.csv | B4 | 2026 | decide | região | Norte | 20 | |viés| % | 29.420% | 25.489% | -3.931 pontos (IC -22.026 a +3.263) | 0.636 | neutro | neutro_pior |
| HIST_quadro.csv | B4 | 2026 | decide | região | Nordeste | 61 | |viés| % | 46.118% | 34.646% | -11.472 pontos (IC -28.565 a +3.879) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | B4 | 2026 | decide | região | Centro-Oeste | 32 | |viés| % | 50.960% | 28.109% | -22.851 pontos (IC -31.909 a -16.351) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B4 | 2026 | decide | região | Sudeste | 87 | |viés| % | 24.174% | 17.616% | -6.558 pontos (IC -24.375 a -1.137) | 0.056 | neutro | nao_inferior |
| HIST_quadro.csv | B4 | 2026 | decide | região | Sul | 40 | |viés| % | 41.456% | 36.607% | -4.849 pontos (IC -11.863 a +10.291) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | B4 | 2026 | decide | clima | semiárido | 10 | |viés| % | 55.544% | 43.312% | -12.232 pontos (IC -36.843 a +14.088) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | B4 | 2026 | decide | clima | subúmido seco | 35 | |viés| % | 59.526% | 35.743% | -23.783 pontos (IC -37.836 a +1.307) | 0.636 | neutro | nao_inferior |
| HIST_quadro.csv | B4 | 2026 | decide | clima | subúmido úmido | 128 | |viés| % | 32.721% | 21.755% | -10.967 pontos (IC -21.398 a -2.969) | 0.011 | melhora | melhora |
| HIST_quadro.csv | B4 | 2026 | decide | clima | úmido | 66 | |viés| % | 29.789% | 26.983% | -2.806 pontos (IC -13.667 a +5.105) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | B4 | 2026 | decide | clima | muito úmido | 1 | |viés| % | 54.229% | 12.559% | -41.670 pontos (IC -41.670 a -41.670) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T2 | 1961–1979 | decide | Brasil | Brasil | 397 | |viés| % | 10.696% | 4.663% | -6.034 pontos (IC -8.123 a -4.147) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | Brasil | Brasil | 397 | MAE | 143.227 mm/ano | 74.305 mm/ano | -68.922 mm/ano (IC -80.015 a -58.258) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | Brasil | Brasil | 397 | r | 0.171 | 0.831 | +0.661 (IC +0.562 a +0.726) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | Brasil | Brasil | 397 | KGE | -0.087 | 0.616 | +0.703 (IC +0.641 a +0.776) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Norte | 19 | |viés| % | 25.589% | 17.471% | -8.118 pontos (IC -14.034 a -2.970) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Norte | 19 | MAE | 259.709 mm/ano | 201.278 mm/ano | -58.430 mm/ano (IC -216.550 a -37.412) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Norte | 19 | r | 0.000 | 0.388 | +0.388 (IC +0.056 a +0.680) | 0.021 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Norte | 19 | KGE | -0.328 | 0.075 | +0.403 (IC +0.027 a +0.716) | 0.042 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Nordeste | 66 | |viés| % | 14.517% | 3.897% | -10.619 pontos (IC -16.452 a -6.372) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Nordeste | 66 | MAE | 183.438 mm/ano | 63.151 mm/ano | -120.287 mm/ano (IC -159.211 a -90.771) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Nordeste | 66 | r | 0.190 | 0.941 | +0.751 (IC +0.513 a +0.894) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Nordeste | 66 | KGE | -0.003 | 0.793 | +0.795 (IC +0.664 a +1.020) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Centro-Oeste | 41 | |viés| % | 8.143% | 6.612% | -1.531 pontos (IC -6.225 a +0.166) | 0.073 | neutro | nao_inferior |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Centro-Oeste | 41 | MAE | 142.449 mm/ano | 96.586 mm/ano | -45.864 mm/ano (IC -69.954 a -26.194) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Centro-Oeste | 41 | r | 0.082 | 0.699 | +0.616 (IC +0.410 a +0.805) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Centro-Oeste | 41 | KGE | -0.115 | 0.508 | +0.623 (IC +0.464 a +0.745) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sudeste | 172 | |viés| % | 8.425% | 4.155% | -4.270 pontos (IC -6.168 a -1.688) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sudeste | 172 | MAE | 132.056 mm/ano | 66.187 mm/ano | -65.869 mm/ano (IC -79.936 a -53.321) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sudeste | 172 | r | 0.287 | 0.891 | +0.603 (IC +0.496 a +0.702) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sudeste | 172 | KGE | -0.014 | 0.695 | +0.709 (IC +0.621 a +0.783) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sul | 99 | |viés| % | 12.192% | 4.521% | -7.671 pontos (IC -13.862 a -2.591) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sul | 99 | MAE | 135.451 mm/ano | 76.657 mm/ano | -58.795 mm/ano (IC -92.787 a -33.777) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sul | 99 | r | 0.016 | 0.635 | +0.619 (IC +0.488 a +0.703) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | região | Sul | 99 | KGE | -0.227 | 0.446 | +0.673 (IC +0.600 a +0.764) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | semiárido | 12 | |viés| % | 11.272% | 4.725% | -6.547 pontos (IC -15.313 a -1.919) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | semiárido | 12 | MAE | 130.067 mm/ano | 48.880 mm/ano | -81.187 mm/ano (IC -114.146 a -41.590) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | semiárido | 12 | r | 0.550 | 0.978 | +0.428 (IC +0.213 a +0.591) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | semiárido | 12 | KGE | 0.121 | 0.789 | +0.668 (IC +0.586 a +0.726) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido seco | 36 | |viés| % | 10.747% | 3.192% | -7.555 pontos (IC -11.500 a -4.444) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido seco | 36 | MAE | 152.066 mm/ano | 47.132 mm/ano | -104.933 mm/ano (IC -141.116 a -86.159) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido seco | 36 | r | 0.285 | 0.967 | +0.683 (IC +0.494 a +0.956) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido seco | 36 | KGE | 0.028 | 0.821 | +0.793 (IC +0.708 a +1.013) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido úmido | 227 | |viés| % | 9.093% | 4.609% | -4.485 pontos (IC -6.471 a -2.547) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido úmido | 227 | MAE | 138.927 mm/ano | 75.601 mm/ano | -63.326 mm/ano (IC -74.366 a -51.967) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido úmido | 227 | r | 0.228 | 0.862 | +0.635 (IC +0.544 a +0.745) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | subúmido úmido | 227 | KGE | -0.046 | 0.664 | +0.710 (IC +0.611 a +0.795) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | úmido | 119 | |viés| % | 14.541% | 5.344% | -9.196 pontos (IC -14.754 a -3.537) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | úmido | 119 | MAE | 153.492 mm/ano | 80.891 mm/ano | -72.601 mm/ano (IC -100.398 a -43.218) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | úmido | 119 | r | 0.056 | 0.636 | +0.580 (IC +0.495 a +0.671) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | úmido | 119 | KGE | -0.200 | 0.451 | +0.651 (IC +0.604 a +0.739) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | muito úmido | 3 | |viés| % | 76.682% | 20.879% | -55.803 pontos (IC -64.074 a -23.908) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | muito úmido | 3 | MAE | 402.313 mm/ano | 175.028 mm/ano | -227.285 mm/ano (IC -274.940 a -160.347) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | muito úmido | 3 | r | -0.002 | 0.502 | +0.503 (IC +0.503 a +0.705) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T2 | 1961–1979 | decide | clima | muito úmido | 3 | KGE | -0.435 | 0.116 | +0.552 (IC +0.552 a +0.692) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 1981–2000 | decide | Brasil | Brasil | 512 | |viés| % | 9.921% | 5.032% | -4.889 pontos (IC -5.813 a -3.647) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | Brasil | Brasil | 512 | MAE | 147.655 mm/ano | 76.394 mm/ano | -71.261 mm/ano (IC -81.019 a -63.006) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | Brasil | Brasil | 512 | r | -0.023 | 0.820 | +0.842 (IC +0.736 a +0.936) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | Brasil | Brasil | 512 | KGE | -0.281 | 0.630 | +0.911 (IC +0.803 a +1.000) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Norte | 38 | |viés| % | 14.017% | 8.891% | -5.126 pontos (IC -11.083 a -1.848) | 0.016 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Norte | 38 | MAE | 228.185 mm/ano | 156.908 mm/ano | -71.276 mm/ano (IC -113.930 a -30.602) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Norte | 38 | r | 0.193 | 0.679 | +0.485 (IC +0.362 a +0.680) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Norte | 38 | KGE | -0.139 | 0.358 | +0.497 (IC +0.343 a +0.691) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Nordeste | 84 | |viés| % | 12.580% | 5.048% | -7.532 pontos (IC -12.573 a -4.406) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Nordeste | 84 | MAE | 176.112 mm/ano | 58.466 mm/ano | -117.646 mm/ano (IC -159.038 a -91.037) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Nordeste | 84 | r | 0.378 | 0.961 | +0.583 (IC +0.414 a +0.684) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Nordeste | 84 | KGE | 0.004 | 0.848 | +0.844 (IC +0.665 a +0.922) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Centro-Oeste | 59 | |viés| % | 7.547% | 3.862% | -3.685 pontos (IC -6.332 a -0.507) | 0.060 | neutro | nao_inferior |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Centro-Oeste | 59 | MAE | 136.683 mm/ano | 72.697 mm/ano | -63.986 mm/ano (IC -95.249 a -53.602) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Centro-Oeste | 59 | r | 0.104 | 0.834 | +0.730 (IC +0.643 a +0.882) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Centro-Oeste | 59 | KGE | -0.175 | 0.643 | +0.818 (IC +0.717 a +0.919) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sudeste | 193 | |viés| % | 7.844% | 4.145% | -3.699 pontos (IC -5.136 a -0.900) | 0.015 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sudeste | 193 | MAE | 133.872 mm/ano | 71.939 mm/ano | -61.933 mm/ano (IC -70.434 a -51.036) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sudeste | 193 | r | -0.143 | 0.824 | +0.967 (IC +0.861 a +1.039) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sudeste | 193 | KGE | -0.393 | 0.664 | +1.056 (IC +0.954 a +1.107) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sul | 138 | |viés| % | 11.711% | 6.035% | -5.676 pontos (IC -10.705 a -3.317) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sul | 138 | MAE | 151.397 mm/ano | 90.970 mm/ano | -60.427 mm/ano (IC -84.894 a -50.753) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sul | 138 | r | -0.224 | 0.649 | +0.874 (IC +0.513 a +1.074) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | região | Sul | 138 | KGE | -0.428 | 0.429 | +0.857 (IC +0.623 a +1.093) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | semiárido | 15 | |viés| % | 9.602% | 5.920% | -3.682 pontos (IC -8.908 a +2.064) | 0.170 | neutro | nao_inferior |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | semiárido | 15 | MAE | 143.081 mm/ano | 56.633 mm/ano | -86.447 mm/ano (IC -109.372 a -69.539) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | semiárido | 15 | r | 0.369 | 0.966 | +0.596 (IC +0.139 a +0.884) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | semiárido | 15 | KGE | 0.129 | 0.887 | +0.758 (IC +0.471 a +1.008) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido seco | 50 | |viés| % | 6.101% | 2.772% | -3.329 pontos (IC -7.910 a -1.273) | 0.016 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido seco | 50 | MAE | 132.057 mm/ano | 51.090 mm/ano | -80.968 mm/ano (IC -109.845 a -63.841) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido seco | 50 | r | 0.214 | 0.958 | +0.744 (IC +0.527 a +0.989) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido seco | 50 | KGE | -0.131 | 0.813 | +0.944 (IC +0.694 a +1.057) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido úmido | 273 | |viés| % | 8.313% | 4.328% | -3.985 pontos (IC -5.392 a -1.790) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido úmido | 273 | MAE | 139.620 mm/ano | 72.911 mm/ano | -66.709 mm/ano (IC -77.816 a -59.108) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido úmido | 273 | r | -0.065 | 0.841 | +0.905 (IC +0.788 a +1.006) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | subúmido úmido | 273 | KGE | -0.314 | 0.674 | +0.987 (IC +0.869 a +1.073) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | úmido | 166 | |viés| % | 13.355% | 6.565% | -6.790 pontos (IC -11.148 a -4.182) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | úmido | 166 | MAE | 175.216 mm/ano | 101.668 mm/ano | -73.548 mm/ano (IC -94.740 a -54.619) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | úmido | 166 | r | -0.086 | 0.646 | +0.732 (IC +0.459 a +0.923) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | úmido | 166 | KGE | -0.360 | 0.396 | +0.757 (IC +0.465 a +0.900) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | muito úmido | 8 | |viés| % | 26.303% | 15.147% | -11.156 pontos (IC -30.318 a -5.996) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | muito úmido | 8 | MAE | 276.971 mm/ano | 162.312 mm/ano | -114.658 mm/ano (IC -173.545 a -35.720) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | muito úmido | 8 | r | 0.114 | 0.634 | +0.520 (IC +0.006 a +0.808) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 1981–2000 | decide | clima | muito úmido | 8 | KGE | -0.272 | 0.209 | +0.481 (IC +0.317 a +0.753) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 2001–2018 | decide | Brasil | Brasil | 512 | |viés| % | 8.118% | 4.141% | -3.977 pontos (IC -5.381 a -2.798) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | Brasil | Brasil | 512 | MAE | 122.511 mm/ano | 65.892 mm/ano | -56.619 mm/ano (IC -63.076 a -49.751) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | Brasil | Brasil | 512 | r | 0.091 | 0.830 | +0.739 (IC +0.665 a +0.802) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | Brasil | Brasil | 512 | KGE | -0.171 | 0.661 | +0.832 (IC +0.755 a +0.902) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Norte | 38 | |viés| % | 13.104% | 5.219% | -7.885 pontos (IC -12.455 a -2.808) | 0.024 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Norte | 38 | MAE | 222.640 mm/ano | 133.797 mm/ano | -88.843 mm/ano (IC -138.027 a -34.253) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Norte | 38 | r | 0.045 | 0.621 | +0.576 (IC +0.420 a +0.878) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Norte | 38 | KGE | -0.209 | 0.311 | +0.520 (IC +0.410 a +0.731) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Nordeste | 84 | |viés| % | 10.169% | 3.768% | -6.401 pontos (IC -9.848 a -3.085) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Nordeste | 84 | MAE | 134.494 mm/ano | 52.007 mm/ano | -82.488 mm/ano (IC -126.619 a -57.237) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Nordeste | 84 | r | 0.153 | 0.957 | +0.804 (IC +0.478 a +1.089) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Nordeste | 84 | KGE | -0.073 | 0.853 | +0.926 (IC +0.661 a +1.226) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Centro-Oeste | 59 | |viés| % | 6.155% | 2.493% | -3.663 pontos (IC -5.776 a -1.150) | 0.025 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Centro-Oeste | 59 | MAE | 111.289 mm/ano | 58.161 mm/ano | -53.128 mm/ano (IC -58.483 a -36.655) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Centro-Oeste | 59 | r | 0.143 | 0.824 | +0.681 (IC +0.555 a +0.764) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Centro-Oeste | 59 | KGE | -0.054 | 0.647 | +0.701 (IC +0.572 a +0.787) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sudeste | 193 | |viés| % | 5.601% | 3.999% | -1.602 pontos (IC -2.474 a -0.395) | 0.052 | neutro | nao_inferior |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sudeste | 193 | MAE | 113.969 mm/ano | 62.764 mm/ano | -51.204 mm/ano (IC -59.509 a -41.615) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sudeste | 193 | r | 0.069 | 0.871 | +0.801 (IC +0.662 a +0.942) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sudeste | 193 | KGE | -0.176 | 0.753 | +0.929 (IC +0.803 a +1.058) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sul | 138 | |viés| % | 11.379% | 4.341% | -7.037 pontos (IC -9.837 a -4.495) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sul | 138 | MAE | 131.168 mm/ano | 82.687 mm/ano | -48.480 mm/ano (IC -69.202 a -38.153) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sul | 138 | r | 0.086 | 0.662 | +0.576 (IC +0.386 a +0.757) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | região | Sul | 138 | KGE | -0.245 | 0.445 | +0.690 (IC +0.489 a +0.834) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | semiárido | 15 | |viés| % | 8.049% | 4.426% | -3.623 pontos (IC -9.037 a +0.527) | 0.183 | neutro | nao_inferior |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | semiárido | 15 | MAE | 89.302 mm/ano | 38.167 mm/ano | -51.135 mm/ano (IC -62.470 a -32.622) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | semiárido | 15 | r | 0.521 | 0.956 | +0.435 (IC +0.225 a +0.525) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | semiárido | 15 | KGE | 0.298 | 0.848 | +0.550 (IC +0.384 a +0.730) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido seco | 50 | |viés| % | 5.009% | 3.482% | -1.527 pontos (IC -3.466 a +0.243) | 0.183 | neutro | nao_inferior |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido seco | 50 | MAE | 105.421 mm/ano | 42.004 mm/ano | -63.417 mm/ano (IC -84.155 a -42.350) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido seco | 50 | r | 0.448 | 0.948 | +0.500 (IC +0.407 a +0.784) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido seco | 50 | KGE | 0.179 | 0.830 | +0.651 (IC +0.526 a +0.877) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido úmido | 273 | |viés| % | 6.862% | 3.862% | -2.999 pontos (IC -4.667 a -1.882) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido úmido | 273 | MAE | 117.164 mm/ano | 60.250 mm/ano | -56.914 mm/ano (IC -63.494 a -50.672) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido úmido | 273 | r | 0.062 | 0.854 | +0.792 (IC +0.724 a +0.892) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | subúmido úmido | 273 | KGE | -0.177 | 0.719 | +0.896 (IC +0.828 a +0.969) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | úmido | 166 | |viés| % | 11.622% | 4.810% | -6.812 pontos (IC -9.357 a -3.969) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | úmido | 166 | MAE | 141.916 mm/ano | 92.380 mm/ano | -49.536 mm/ano (IC -74.703 a -36.705) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | úmido | 166 | r | 0.078 | 0.659 | +0.582 (IC +0.466 a +0.789) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | úmido | 166 | KGE | -0.249 | 0.436 | +0.684 (IC +0.519 a +0.840) | 0.011 | melhora | melhora |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | muito úmido | 8 | |viés| % | 19.751% | 7.056% | -12.695 pontos (IC -23.713 a +6.013) | 0.222 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | muito úmido | 8 | MAE | 251.373 mm/ano | 178.461 mm/ano | -72.912 mm/ano (IC -152.087 a -31.434) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | muito úmido | 8 | r | -0.297 | 0.603 | +0.900 (IC +0.417 a +1.143) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | T3 | 2001–2018 | decide | clima | muito úmido | 8 | KGE | -0.588 | 0.264 | +0.852 (IC +0.502 a +0.951) | 0.011 | pequeno | pequeno |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | Brasil | Brasil | 979 | |viés| (unidade) | 0.070 m³/m³ | 0.058 m³/m³ | -0.012 m³/m³ (IC -0.018 a -0.004) | 0.027 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | Brasil | Brasil | 979 | ubRMSE | 0.063 m³/m³ | 0.058 m³/m³ | -0.005 m³/m³ (IC -0.007 a -0.003) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | Brasil | Brasil | 972 | r | 0.633 | 0.614 | -0.022 (IC -0.045 a -0.002) | 0.333 | aviso | aviso |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | Brasil | Brasil | 979 | RMSE | 0.106 m³/m³ | 0.096 m³/m³ | -0.009 m³/m³ (IC -0.015 a -0.001) | 0.168 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Norte | 442 | |viés| (unidade) | 0.101 m³/m³ | 0.076 m³/m³ | -0.026 m³/m³ (IC -0.038 a -0.015) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Norte | 442 | ubRMSE | 0.083 m³/m³ | 0.080 m³/m³ | -0.003 m³/m³ (IC -0.007 a -0.000) | 0.210 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Norte | 435 | r | 0.446 | 0.379 | -0.066 (IC -0.102 a -0.030) | 0.011 | veto | veto |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Norte | 442 | RMSE | 0.141 m³/m³ | 0.116 m³/m³ | -0.026 m³/m³ (IC -0.033 a -0.018) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Nordeste | 172 | |viés| (unidade) | 0.030 m³/m³ | 0.032 m³/m³ | +0.002 m³/m³ (IC -0.005 a +0.006) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Nordeste | 172 | ubRMSE | 0.042 m³/m³ | 0.042 m³/m³ | -0.000 m³/m³ (IC -0.003 a +0.001) | 1.000 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Nordeste | 172 | r | 0.763 | 0.770 | +0.007 (IC -0.017 a +0.039) | 1.000 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Nordeste | 172 | RMSE | 0.058 m³/m³ | 0.058 m³/m³ | -0.001 m³/m³ (IC -0.003 a +0.003) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Centro-Oeste | 192 | |viés| (unidade) | 0.054 m³/m³ | 0.055 m³/m³ | +0.002 m³/m³ (IC -0.012 a +0.007) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Centro-Oeste | 192 | ubRMSE | 0.054 m³/m³ | 0.051 m³/m³ | -0.003 m³/m³ (IC -0.008 a +0.001) | 0.715 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Centro-Oeste | 192 | r | 0.672 | 0.678 | +0.001 (IC -0.056 a +0.051) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Centro-Oeste | 192 | RMSE | 0.084 m³/m³ | 0.083 m³/m³ | -0.000 m³/m³ (IC -0.010 a +0.009) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sudeste | 112 | |viés| (unidade) | 0.051 m³/m³ | 0.052 m³/m³ | +0.000 m³/m³ (IC -0.007 a +0.009) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sudeste | 112 | ubRMSE | 0.046 m³/m³ | 0.040 m³/m³ | -0.005 m³/m³ (IC -0.010 a -0.002) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sudeste | 112 | r | 0.705 | 0.737 | +0.032 (IC -0.006 a +0.087) | 0.800 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sudeste | 112 | RMSE | 0.072 m³/m³ | 0.067 m³/m³ | -0.006 m³/m³ (IC -0.009 a +0.002) | 1.000 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sul | 61 | |viés| (unidade) | 0.074 m³/m³ | 0.072 m³/m³ | -0.002 m³/m³ (IC -0.018 a +0.007) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sul | 61 | ubRMSE | 0.058 m³/m³ | 0.055 m³/m³ | -0.004 m³/m³ (IC -0.007 a +0.003) | 1.000 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sul | 61 | r | 0.726 | 0.734 | +0.008 (IC -0.091 a +0.040) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | região | Sul | 61 | RMSE | 0.102 m³/m³ | 0.096 m³/m³ | -0.007 m³/m³ (IC -0.015 a +0.005) | 1.000 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | semiárido | 90 | |viés| (unidade) | 0.028 m³/m³ | 0.031 m³/m³ | +0.003 m³/m³ (IC -0.006 a +0.009) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | semiárido | 90 | ubRMSE | 0.039 m³/m³ | 0.040 m³/m³ | +0.001 m³/m³ (IC -0.000 a +0.003) | 0.618 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | semiárido | 90 | r | 0.721 | 0.707 | -0.014 (IC -0.038 a +0.034) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | semiárido | 90 | RMSE | 0.054 m³/m³ | 0.054 m³/m³ | +0.000 m³/m³ (IC -0.002 a +0.005) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido seco | 66 | |viés| (unidade) | 0.047 m³/m³ | 0.047 m³/m³ | +0.001 m³/m³ (IC -0.009 a +0.008) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido seco | 66 | ubRMSE | 0.043 m³/m³ | 0.044 m³/m³ | +0.001 m³/m³ (IC -0.003 a +0.004) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido seco | 66 | r | 0.786 | 0.785 | -0.001 (IC -0.043 a +0.031) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido seco | 66 | RMSE | 0.065 m³/m³ | 0.065 m³/m³ | -0.000 m³/m³ (IC -0.008 a +0.007) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido úmido | 314 | |viés| (unidade) | 0.045 m³/m³ | 0.052 m³/m³ | +0.007 m³/m³ (IC +0.000 a +0.016) | 0.301 | aviso | aviso |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido úmido | 314 | ubRMSE | 0.048 m³/m³ | 0.044 m³/m³ | -0.005 m³/m³ (IC -0.007 a -0.002) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido úmido | 314 | r | 0.713 | 0.737 | +0.024 (IC -0.007 a +0.047) | 0.804 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | subúmido úmido | 314 | RMSE | 0.070 m³/m³ | 0.072 m³/m³ | +0.002 m³/m³ (IC -0.003 a +0.010) | 1.000 | neutro | neutro_pior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | úmido | 421 | |viés| (unidade) | 0.100 m³/m³ | 0.074 m³/m³ | -0.027 m³/m³ (IC -0.037 a -0.018) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | úmido | 421 | ubRMSE | 0.084 m³/m³ | 0.079 m³/m³ | -0.005 m³/m³ (IC -0.010 a -0.002) | 0.032 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | úmido | 420 | r | 0.448 | 0.416 | -0.030 (IC -0.078 a +0.007) | 0.800 | aviso | aviso |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | úmido | 421 | RMSE | 0.141 m³/m³ | 0.116 m³/m³ | -0.025 m³/m³ (IC -0.033 a -0.018) | 0.011 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | muito úmido | 88 | |viés| (unidade) | 0.103 m³/m³ | 0.072 m³/m³ | -0.040 m³/m³ (IC -0.051 a -0.015) | 0.040 | melhora | melhora |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | muito úmido | 88 | ubRMSE | 0.079 m³/m³ | 0.078 m³/m³ | -0.001 m³/m³ (IC -0.004 a +0.003) | 1.000 | neutro | nao_inferior |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | muito úmido | 82 | r | 0.495 | 0.369 | -0.131 (IC -0.173 a -0.037) | 0.030 | veto | veto |
| HIST_quadro.csv | U2 | 2015–2023 | só leitura | clima | muito úmido | 88 | RMSE | 0.138 m³/m³ | 0.111 m³/m³ | -0.028 m³/m³ (IC -0.037 a -0.016) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | Brasil | Brasil | 439 | KGE | 0.130 | 0.690 | +0.560 (IC +0.446 a +0.632) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | Brasil | Brasil | 439 | |viés| % | 43.827% | 17.288% | -26.539 pontos (IC -29.909 a -23.185) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | Brasil | Brasil | 439 | NSE | 0.034 | 0.689 | +0.655 (IC +0.559 a +0.762) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | Brasil | Brasil | 439 | r | 0.787 | 0.899 | +0.111 (IC +0.092 a +0.130) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | Brasil | Brasil | 439 | RMSE | 29.974 mm/mês | 16.904 mm/mês | -13.070 mm/mês (IC -16.636 a -10.544) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Norte | 34 | KGE | 0.213 | 0.715 | +0.502 (IC +0.284 a +0.590) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Norte | 34 | |viés| % | 48.449% | 14.468% | -33.981 pontos (IC -47.874 a -10.216) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Norte | 34 | NSE | 0.017 | 0.742 | +0.725 (IC +0.411 a +0.996) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Norte | 34 | r | 0.815 | 0.907 | +0.092 (IC +0.063 a +0.134) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Norte | 34 | RMSE | 49.704 mm/mês | 26.140 mm/mês | -23.564 mm/mês (IC -35.676 a -11.057) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Nordeste | 72 | KGE | 0.017 | 0.401 | +0.384 (IC +0.267 a +0.896) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Nordeste | 72 | |viés| % | 43.447% | 26.514% | -16.933 pontos (IC -26.939 a -5.984) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Nordeste | 72 | NSE | -0.385 | 0.385 | +0.769 (IC +0.342 a +1.479) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Nordeste | 72 | r | 0.774 | 0.860 | +0.086 (IC +0.041 a +0.167) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Nordeste | 72 | RMSE | 13.606 mm/mês | 10.320 mm/mês | -3.286 mm/mês (IC -6.644 a -2.157) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Centro-Oeste | 51 | KGE | -0.292 | 0.411 | +0.703 (IC +0.563 a +1.017) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Centro-Oeste | 51 | |viés| % | 65.384% | 29.190% | -36.194 pontos (IC -49.062 a -29.461) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Centro-Oeste | 51 | NSE | -0.762 | 0.464 | +1.225 (IC +0.732 a +2.281) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Centro-Oeste | 51 | r | 0.714 | 0.853 | +0.139 (IC +0.096 a +0.194) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Centro-Oeste | 51 | RMSE | 25.158 mm/mês | 15.090 mm/mês | -10.068 mm/mês (IC -12.804 a -7.303) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sudeste | 163 | KGE | 0.031 | 0.699 | +0.668 (IC +0.608 a +0.741) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sudeste | 163 | |viés| % | 43.895% | 17.268% | -26.627 pontos (IC -34.957 a -16.894) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sudeste | 163 | NSE | -0.020 | 0.726 | +0.746 (IC +0.649 a +0.912) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sudeste | 163 | r | 0.828 | 0.908 | +0.081 (IC +0.064 a +0.102) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sudeste | 163 | RMSE | 27.532 mm/mês | 13.470 mm/mês | -14.062 mm/mês (IC -17.789 a -11.460) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sul | 119 | KGE | 0.472 | 0.768 | +0.297 (IC +0.257 a +0.345) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sul | 119 | |viés| % | 39.767% | 13.223% | -26.544 pontos (IC -29.622 a -21.818) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sul | 119 | NSE | 0.332 | 0.757 | +0.425 (IC +0.329 a +0.517) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sul | 119 | r | 0.759 | 0.906 | +0.148 (IC +0.121 a +0.212) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | região | Sul | 119 | RMSE | 47.443 mm/mês | 25.488 mm/mês | -21.954 mm/mês (IC -27.001 a -15.595) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | semiárido | 11 | KGE | -0.679 | 0.180 | +0.859 (IC -0.217 a +1.365) | 0.181 | neutro | neutro_pior |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | semiárido | 11 | |viés| % | 28.497% | 30.728% | +2.231 pontos (IC -30.589 a +42.560) | 0.941 | neutro | neutro_pior |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | semiárido | 11 | NSE | -1.123 | -0.206 | +0.917 (IC -0.136 a +4.805) | 0.100 | neutro | neutro_pior |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | semiárido | 11 | r | 0.829 | 0.884 | +0.055 (IC +0.011 a +0.156) | 0.042 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | semiárido | 11 | RMSE | 11.957 mm/mês | 7.205 mm/mês | -4.752 mm/mês (IC -9.359 a -1.462) | 0.015 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido seco | 42 | KGE | -0.200 | 0.446 | +0.646 (IC +0.200 a +1.818) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido seco | 42 | |viés| % | 46.038% | 20.336% | -25.703 pontos (IC -41.517 a -9.612) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido seco | 42 | NSE | -0.747 | 0.416 | +1.163 (IC +0.367 a +3.277) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido seco | 42 | r | 0.813 | 0.864 | +0.052 (IC +0.026 a +0.069) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido seco | 42 | RMSE | 13.118 mm/mês | 9.542 mm/mês | -3.577 mm/mês (IC -9.193 a -2.413) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido úmido | 235 | KGE | 0.001 | 0.645 | +0.644 (IC +0.576 a +0.712) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido úmido | 235 | |viés| % | 50.570% | 19.689% | -30.881 pontos (IC -38.265 a -23.924) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido úmido | 235 | NSE | -0.098 | 0.658 | +0.756 (IC +0.658 a +0.895) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido úmido | 235 | r | 0.788 | 0.896 | +0.108 (IC +0.088 a +0.138) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | subúmido úmido | 235 | RMSE | 26.883 mm/mês | 14.971 mm/mês | -11.912 mm/mês (IC -14.125 a -9.282) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | úmido | 143 | KGE | 0.465 | 0.755 | +0.289 (IC +0.257 a +0.379) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | úmido | 143 | |viés| % | 39.884% | 13.318% | -26.566 pontos (IC -30.019 a -21.736) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | úmido | 143 | NSE | 0.349 | 0.759 | +0.410 (IC +0.341 a +0.536) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | úmido | 143 | r | 0.782 | 0.907 | +0.125 (IC +0.099 a +0.173) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | úmido | 143 | RMSE | 47.443 mm/mês | 25.561 mm/mês | -21.882 mm/mês (IC -25.622 a -15.333) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | muito úmido | 8 | KGE | 0.461 | 0.770 | +0.310 (IC +0.126 a +0.634) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | muito úmido | 8 | |viés| % | 20.617% | 7.438% | -13.179 pontos (IC -54.240 a -4.732) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | muito úmido | 8 | NSE | 0.103 | 0.738 | +0.636 (IC +0.396 a +2.186) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | muito úmido | 8 | r | 0.739 | 0.898 | +0.159 (IC +0.080 a +0.223) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B1 | 2019–2025 | decide | clima | muito úmido | 8 | RMSE | 73.125 mm/mês | 38.782 mm/mês | -34.343 mm/mês (IC -45.376 a -24.809) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | Brasil | Brasil | 408 | KGE | 0.004 | 0.675 | +0.671 (IC +0.583 a +0.784) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | Brasil | Brasil | 408 | |viés| % | 42.022% | 15.268% | -26.755 pontos (IC -31.570 a -22.247) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | Brasil | Brasil | 408 | NSE | -0.370 | 0.635 | +1.005 (IC +0.878 a +1.211) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | Brasil | Brasil | 408 | r | 0.689 | 0.874 | +0.185 (IC +0.156 a +0.229) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | Brasil | Brasil | 408 | RMSE | 35.717 mm/mês | 17.808 mm/mês | -17.909 mm/mês (IC -20.104 a -15.270) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Norte | 19 | KGE | 0.187 | 0.644 | +0.458 (IC +0.044 a +0.627) | 0.025 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Norte | 19 | |viés| % | 40.443% | 20.956% | -19.486 pontos (IC -51.469 a +2.418) | 0.142 | neutro | nao_inferior |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Norte | 19 | NSE | -0.086 | 0.561 | +0.647 (IC +0.348 a +1.164) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Norte | 19 | r | 0.784 | 0.885 | +0.102 (IC +0.078 a +0.180) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Norte | 19 | RMSE | 42.946 mm/mês | 28.015 mm/mês | -14.931 mm/mês (IC -29.335 a -3.775) | 0.015 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Nordeste | 72 | KGE | -0.603 | 0.290 | +0.893 (IC +0.466 a +1.555) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Nordeste | 72 | |viés| % | 65.201% | 34.543% | -30.658 pontos (IC -38.666 a -11.886) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Nordeste | 72 | NSE | -1.588 | 0.094 | +1.682 (IC +0.729 a +9.734) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Nordeste | 72 | r | 0.625 | 0.812 | +0.187 (IC +0.098 a +0.461) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Nordeste | 72 | RMSE | 27.674 mm/mês | 13.732 mm/mês | -13.942 mm/mês (IC -16.569 a -10.092) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Centro-Oeste | 41 | KGE | -0.055 | 0.598 | +0.653 (IC +0.544 a +0.816) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Centro-Oeste | 41 | |viés| % | 56.285% | 13.974% | -42.311 pontos (IC -56.282 a -32.962) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Centro-Oeste | 41 | NSE | -0.602 | 0.500 | +1.102 (IC +0.820 a +1.291) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Centro-Oeste | 41 | r | 0.683 | 0.864 | +0.181 (IC +0.101 a +0.229) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Centro-Oeste | 41 | RMSE | 31.856 mm/mês | 18.001 mm/mês | -13.855 mm/mês (IC -20.417 a -8.263) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sudeste | 173 | KGE | -0.167 | 0.680 | +0.847 (IC +0.717 a +0.943) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sudeste | 173 | |viés| % | 43.650% | 16.757% | -26.892 pontos (IC -35.699 a -20.320) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sudeste | 173 | NSE | -0.558 | 0.645 | +1.203 (IC +1.023 a +1.635) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sudeste | 173 | r | 0.743 | 0.889 | +0.146 (IC +0.124 a +0.173) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sudeste | 173 | RMSE | 36.994 mm/mês | 15.802 mm/mês | -21.192 mm/mês (IC -25.026 a -15.742) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sul | 103 | KGE | 0.437 | 0.770 | +0.333 (IC +0.251 a +0.374) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sul | 103 | |viés| % | 27.259% | 8.065% | -19.194 pontos (IC -25.584 a -11.088) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sul | 103 | NSE | 0.066 | 0.735 | +0.669 (IC +0.523 a +0.815) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sul | 103 | r | 0.583 | 0.878 | +0.295 (IC +0.251 a +0.330) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | região | Sul | 103 | RMSE | 40.979 mm/mês | 21.784 mm/mês | -19.195 mm/mês (IC -21.267 a -15.333) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | semiárido | 13 | KGE | -2.530 | -0.616 | +1.914 (IC +0.465 a +3.974) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | semiárido | 13 | |viés| % | 38.131% | 41.321% | +3.190 pontos (IC -51.445 a +17.045) | 0.645 | aviso | aviso |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | semiárido | 13 | NSE | -13.967 | -0.802 | +13.165 (IC +0.283 a +52.061) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | semiárido | 13 | r | 0.602 | 0.807 | +0.205 (IC +0.097 a +0.419) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | semiárido | 13 | RMSE | 27.929 mm/mês | 11.955 mm/mês | -15.974 mm/mês (IC -27.228 a -7.477) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido seco | 40 | KGE | -0.813 | 0.487 | +1.300 (IC +0.588 a +1.980) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido seco | 40 | |viés| % | 48.765% | 20.301% | -28.464 pontos (IC -47.636 a -8.360) | 0.042 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido seco | 40 | NSE | -4.274 | 0.427 | +4.700 (IC +0.941 a +14.470) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido seco | 40 | r | 0.764 | 0.876 | +0.111 (IC +0.041 a +0.180) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido seco | 40 | RMSE | 26.121 mm/mês | 11.829 mm/mês | -14.292 mm/mês (IC -19.680 a -10.090) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido úmido | 231 | KGE | -0.123 | 0.653 | +0.776 (IC +0.678 a +0.843) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido úmido | 231 | |viés| % | 46.960% | 17.449% | -29.511 pontos (IC -35.952 a -23.768) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido úmido | 231 | NSE | -0.558 | 0.600 | +1.158 (IC +0.982 a +1.441) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido úmido | 231 | r | 0.709 | 0.873 | +0.164 (IC +0.138 a +0.204) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | subúmido úmido | 231 | RMSE | 34.071 mm/mês | 17.086 mm/mês | -16.985 mm/mês (IC -19.993 a -13.690) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | úmido | 121 | KGE | 0.427 | 0.769 | +0.341 (IC +0.272 a +0.417) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | úmido | 121 | |viés| % | 30.541% | 8.641% | -21.900 pontos (IC -28.566 a -17.216) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | úmido | 121 | NSE | 0.041 | 0.735 | +0.694 (IC +0.544 a +0.847) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | úmido | 121 | r | 0.625 | 0.881 | +0.256 (IC +0.212 a +0.310) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | úmido | 121 | RMSE | 42.142 mm/mês | 22.864 mm/mês | -19.279 mm/mês (IC -22.521 a -16.256) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | muito úmido | 3 | KGE | 0.204 | 0.650 | +0.446 (IC +0.150 a +0.537) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | muito úmido | 3 | |viés| % | 57.820% | 27.411% | -30.410 pontos (IC -48.092 a -18.493) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | muito úmido | 3 | NSE | -0.696 | 0.630 | +1.326 (IC +0.426 a +1.477) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | muito úmido | 3 | r | 0.635 | 0.851 | +0.216 (IC +0.128 a +0.387) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | B2 | 1961–1979 | decide | clima | muito úmido | 3 | RMSE | 63.953 mm/mês | 35.395 mm/mês | -28.559 mm/mês (IC -51.021 a -17.309) | 0.011 | pequeno | pequeno |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | Brasil | Brasil | 441 | |viés| % | 11.202% | 5.505% | -5.697 pontos (IC -7.525 a -4.051) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | Brasil | Brasil | 441 | MAE | 139.476 mm/ano | 78.300 mm/ano | -61.176 mm/ano (IC -73.207 a -50.259) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Norte | 34 | |viés| % | 16.078% | 7.125% | -8.952 pontos (IC -15.365 a -4.260) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Norte | 34 | MAE | 247.899 mm/ano | 171.372 mm/ano | -76.527 mm/ano (IC -169.171 a -5.972) | 0.050 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Nordeste | 74 | |viés| % | 18.046% | 4.059% | -13.986 pontos (IC -18.119 a -8.651) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Nordeste | 74 | MAE | 179.719 mm/ano | 50.341 mm/ano | -129.379 mm/ano (IC -180.747 a -90.146) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Centro-Oeste | 51 | |viés| % | 8.365% | 4.951% | -3.413 pontos (IC -5.979 a -2.074) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Centro-Oeste | 51 | MAE | 116.017 mm/ano | 76.448 mm/ano | -39.569 mm/ano (IC -95.624 a -33.493) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Sudeste | 163 | |viés| % | 9.418% | 6.316% | -3.102 pontos (IC -4.832 a -1.207) | 0.040 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Sudeste | 163 | MAE | 122.889 mm/ano | 72.443 mm/ano | -50.446 mm/ano (IC -63.349 a -35.013) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Sul | 119 | |viés| % | 10.344% | 5.821% | -4.524 pontos (IC -7.626 a -0.330) | 0.144 | neutro | nao_inferior |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | região | Sul | 119 | MAE | 141.387 mm/ano | 97.070 mm/ano | -44.317 mm/ano (IC -66.903 a -25.840) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | semiárido | 12 | |viés| % | 10.838% | 4.622% | -6.217 pontos (IC -11.323 a +0.110) | 0.165 | neutro | nao_inferior |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | semiárido | 12 | MAE | 106.291 mm/ano | 44.239 mm/ano | -62.052 mm/ano (IC -113.011 a -18.875) | 0.033 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | subúmido seco | 42 | |viés| % | 10.037% | 4.164% | -5.873 pontos (IC -12.677 a -4.300) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | subúmido seco | 42 | MAE | 125.546 mm/ano | 45.903 mm/ano | -79.643 mm/ano (IC -127.218 a -66.601) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | subúmido úmido | 236 | |viés| % | 10.733% | 5.499% | -5.234 pontos (IC -7.326 a -3.305) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | subúmido úmido | 236 | MAE | 136.623 mm/ano | 73.497 mm/ano | -63.125 mm/ano (IC -74.056 a -45.644) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | úmido | 143 | |viés| % | 12.595% | 7.038% | -5.556 pontos (IC -10.070 a +0.188) | 0.165 | neutro | nao_inferior |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | úmido | 143 | MAE | 161.469 mm/ano | 102.989 mm/ano | -58.480 mm/ano (IC -103.019 a -29.310) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | muito úmido | 8 | |viés| % | 15.563% | 9.033% | -6.530 pontos (IC -17.681 a +7.592) | 0.445 | pequeno | pequeno |
| LOCAL_quadro.csv | T1 | 2020–2025 | decide | clima | muito úmido | 8 | MAE | 169.674 mm/ano | 177.255 mm/ano | +7.581 mm/ano (IC -63.362 a +43.528) | 0.672 | pequeno | pequeno |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | Brasil | Brasil | 980 | |viés| (unidade) | 0.063 m³/m³ | 0.054 m³/m³ | -0.008 m³/m³ (IC -0.016 a -0.001) | 0.256 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | Brasil | Brasil | 980 | ubRMSE | 0.061 m³/m³ | 0.054 m³/m³ | -0.006 m³/m³ (IC -0.009 a -0.004) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | Brasil | Brasil | 978 | r | 0.661 | 0.693 | +0.032 (IC +0.005 a +0.057) | 0.085 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | Brasil | Brasil | 980 | RMSE | 0.100 m³/m³ | 0.091 m³/m³ | -0.009 m³/m³ (IC -0.014 a -0.004) | 0.040 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Norte | 443 | |viés| (unidade) | 0.087 m³/m³ | 0.070 m³/m³ | -0.018 m³/m³ (IC -0.033 a -0.005) | 0.099 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Norte | 443 | ubRMSE | 0.082 m³/m³ | 0.078 m³/m³ | -0.005 m³/m³ (IC -0.009 a -0.002) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Norte | 441 | r | 0.500 | 0.439 | -0.061 (IC -0.105 a -0.032) | 0.011 | veto | veto |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Norte | 443 | RMSE | 0.130 m³/m³ | 0.111 m³/m³ | -0.019 m³/m³ (IC -0.026 a -0.011) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Nordeste | 172 | |viés| (unidade) | 0.027 m³/m³ | 0.028 m³/m³ | +0.001 m³/m³ (IC -0.004 a +0.004) | 1.000 | neutro | neutro_pior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Nordeste | 172 | ubRMSE | 0.041 m³/m³ | 0.039 m³/m³ | -0.001 m³/m³ (IC -0.003 a -0.000) | 0.060 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Nordeste | 172 | r | 0.790 | 0.811 | +0.021 (IC +0.006 a +0.037) | 0.072 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Nordeste | 172 | RMSE | 0.051 m³/m³ | 0.050 m³/m³ | -0.002 m³/m³ (IC -0.003 a +0.001) | 0.909 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Centro-Oeste | 192 | |viés| (unidade) | 0.048 m³/m³ | 0.053 m³/m³ | +0.006 m³/m³ (IC -0.010 a +0.013) | 1.000 | aviso | aviso |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Centro-Oeste | 192 | ubRMSE | 0.056 m³/m³ | 0.047 m³/m³ | -0.009 m³/m³ (IC -0.011 a -0.004) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Centro-Oeste | 192 | r | 0.663 | 0.716 | +0.053 (IC +0.025 a +0.078) | 0.016 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Centro-Oeste | 192 | RMSE | 0.082 m³/m³ | 0.076 m³/m³ | -0.003 m³/m³ (IC -0.012 a +0.002) | 0.908 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sudeste | 112 | |viés| (unidade) | 0.056 m³/m³ | 0.058 m³/m³ | +0.002 m³/m³ (IC -0.005 a +0.006) | 1.000 | neutro | neutro_pior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sudeste | 112 | ubRMSE | 0.050 m³/m³ | 0.040 m³/m³ | -0.010 m³/m³ (IC -0.013 a -0.007) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sudeste | 112 | r | 0.574 | 0.745 | +0.171 (IC +0.100 a +0.235) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sudeste | 112 | RMSE | 0.073 m³/m³ | 0.070 m³/m³ | -0.003 m³/m³ (IC -0.014 a -0.001) | 0.216 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sul | 61 | |viés| (unidade) | 0.076 m³/m³ | 0.072 m³/m³ | -0.004 m³/m³ (IC -0.013 a +0.005) | 1.000 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sul | 61 | ubRMSE | 0.060 m³/m³ | 0.060 m³/m³ | +0.000 m³/m³ (IC -0.006 a +0.005) | 0.745 | neutro | neutro_pior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sul | 61 | r | 0.789 | 0.768 | -0.020 (IC -0.072 a +0.010) | 0.297 | aviso | aviso |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | região | Sul | 61 | RMSE | 0.105 m³/m³ | 0.099 m³/m³ | -0.006 m³/m³ (IC -0.011 a +0.001) | 0.700 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | semiárido | 90 | |viés| (unidade) | 0.025 m³/m³ | 0.024 m³/m³ | -0.001 m³/m³ (IC -0.008 a +0.004) | 1.000 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | semiárido | 90 | ubRMSE | 0.041 m³/m³ | 0.038 m³/m³ | -0.003 m³/m³ (IC -0.004 a -0.001) | 0.015 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | semiárido | 90 | r | 0.770 | 0.801 | +0.032 (IC +0.002 a +0.049) | 0.092 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | semiárido | 90 | RMSE | 0.054 m³/m³ | 0.049 m³/m³ | -0.004 m³/m³ (IC -0.006 a -0.001) | 0.133 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido seco | 66 | |viés| (unidade) | 0.043 m³/m³ | 0.045 m³/m³ | +0.003 m³/m³ (IC -0.010 a +0.009) | 1.000 | neutro | neutro_pior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido seco | 66 | ubRMSE | 0.044 m³/m³ | 0.040 m³/m³ | -0.004 m³/m³ (IC -0.009 a +0.000) | 0.147 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido seco | 66 | r | 0.767 | 0.793 | +0.025 (IC -0.005 a +0.050) | 0.297 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido seco | 66 | RMSE | 0.060 m³/m³ | 0.057 m³/m³ | -0.002 m³/m³ (IC -0.009 a +0.004) | 1.000 | neutro | neutro_pior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido úmido | 314 | |viés| (unidade) | 0.039 m³/m³ | 0.047 m³/m³ | +0.008 m³/m³ (IC -0.001 a +0.020) | 0.588 | aviso | aviso |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido úmido | 314 | ubRMSE | 0.047 m³/m³ | 0.042 m³/m³ | -0.005 m³/m³ (IC -0.009 a -0.003) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido úmido | 314 | r | 0.699 | 0.748 | +0.049 (IC +0.025 a +0.082) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | subúmido úmido | 314 | RMSE | 0.066 m³/m³ | 0.069 m³/m³ | +0.002 m³/m³ (IC -0.006 a +0.010) | 1.000 | neutro | neutro_pior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | úmido | 421 | |viés| (unidade) | 0.091 m³/m³ | 0.069 m³/m³ | -0.022 m³/m³ (IC -0.033 a -0.012) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | úmido | 421 | ubRMSE | 0.081 m³/m³ | 0.077 m³/m³ | -0.005 m³/m³ (IC -0.009 a -0.002) | 0.012 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | úmido | 421 | r | 0.537 | 0.505 | -0.031 (IC -0.068 a +0.006) | 0.297 | aviso | aviso |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | úmido | 421 | RMSE | 0.131 m³/m³ | 0.112 m³/m³ | -0.019 m³/m³ (IC -0.026 a -0.013) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | muito úmido | 89 | |viés| (unidade) | 0.086 m³/m³ | 0.052 m³/m³ | -0.034 m³/m³ (IC -0.064 a -0.019) | 0.011 | melhora | melhora |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | muito úmido | 89 | ubRMSE | 0.080 m³/m³ | 0.077 m³/m³ | -0.003 m³/m³ (IC -0.008 a -0.000) | 0.147 | neutro | nao_inferior |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | muito úmido | 87 | r | 0.435 | 0.311 | -0.121 (IC -0.156 a -0.026) | 0.028 | veto | veto |
| LOCAL_quadro.csv | U1 | 2026 | só leitura | clima | muito úmido | 89 | RMSE | 0.130 m³/m³ | 0.101 m³/m³ | -0.030 m³/m³ (IC -0.043 a -0.019) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | Brasil | Brasil | 228 | |viés| % | 12.800% | 10.262% | -2.538 pontos (IC -3.825 a -0.716) | 0.070 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | Brasil | Brasil | 228 | r | 0.361 | 0.563 | +0.202 (IC +0.148 a +0.234) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | Brasil | Brasil | 228 | ETS ≥ 1 mm | 0.161 | 0.231 | +0.070 (IC +0.048 a +0.086) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Norte | 29 | |viés| % | 10.271% | 11.232% | +0.961 pontos (IC -0.312 a +5.071) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Norte | 29 | r | 0.240 | 0.295 | +0.055 (IC -0.008 a +0.135) | 0.113 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Norte | 29 | ETS ≥ 1 mm | 0.061 | 0.076 | +0.015 (IC -0.002 a +0.030) | 0.230 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Nordeste | 63 | |viés| % | 16.222% | 11.460% | -4.762 pontos (IC -8.442 a +0.000) | 0.549 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Nordeste | 63 | r | 0.374 | 0.563 | +0.189 (IC +0.083 a +0.273) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Nordeste | 63 | ETS ≥ 1 mm | 0.160 | 0.235 | +0.075 (IC +0.037 a +0.114) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Centro-Oeste | 41 | |viés| % | 14.772% | 11.409% | -3.362 pontos (IC -6.057 a +0.197) | 0.936 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Centro-Oeste | 41 | r | 0.299 | 0.371 | +0.072 (IC +0.003 a +0.158) | 0.063 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Centro-Oeste | 41 | ETS ≥ 1 mm | 0.130 | 0.159 | +0.030 (IC +0.007 a +0.054) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Sudeste | 57 | |viés| % | 9.418% | 7.534% | -1.884 pontos (IC -3.918 a +0.483) | 0.936 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Sudeste | 57 | r | 0.425 | 0.626 | +0.201 (IC +0.163 a +0.240) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Sudeste | 57 | ETS ≥ 1 mm | 0.229 | 0.292 | +0.063 (IC +0.036 a +0.111) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Sul | 38 | |viés| % | 12.936% | 12.576% | -0.360 pontos (IC -3.808 a +3.207) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Sul | 38 | r | 0.376 | 0.620 | +0.245 (IC +0.184 a +0.337) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | região | Sul | 38 | ETS ≥ 1 mm | 0.194 | 0.287 | +0.093 (IC +0.067 a +0.119) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | semiárido | 31 | |viés| % | 14.333% | 11.460% | -2.873 pontos (IC -7.105 a +0.127) | 0.936 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | semiárido | 31 | r | 0.402 | 0.513 | +0.111 (IC +0.009 a +0.300) | 0.063 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | semiárido | 31 | ETS ≥ 1 mm | 0.221 | 0.278 | +0.057 (IC +0.008 a +0.125) | 0.051 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | subúmido seco | 22 | |viés| % | 12.490% | 10.572% | -1.918 pontos (IC -6.780 a +3.338) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | subúmido seco | 22 | r | 0.423 | 0.605 | +0.182 (IC +0.066 a +0.342) | 0.012 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | subúmido seco | 22 | ETS ≥ 1 mm | 0.204 | 0.310 | +0.106 (IC +0.032 a +0.163) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | subúmido úmido | 99 | |viés| % | 12.814% | 8.475% | -4.339 pontos (IC -5.506 a -1.349) | 0.033 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | subúmido úmido | 99 | r | 0.339 | 0.539 | +0.200 (IC +0.115 a +0.243) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | subúmido úmido | 99 | ETS ≥ 1 mm | 0.144 | 0.207 | +0.063 (IC +0.035 a +0.080) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | úmido | 68 | |viés| % | 11.550% | 11.612% | +0.062 pontos (IC -3.623 a +3.448) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | úmido | 68 | r | 0.360 | 0.575 | +0.215 (IC +0.136 a +0.274) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | úmido | 68 | ETS ≥ 1 mm | 0.179 | 0.251 | +0.072 (IC +0.038 a +0.096) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | muito úmido | 8 | |viés| % | 9.964% | 9.843% | -0.121 pontos (IC -0.312 a +3.739) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | muito úmido | 8 | r | 0.337 | 0.562 | +0.225 (IC +0.008 a +0.416) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · DJF | estação (aviso) | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.130 | 0.147 | +0.017 (IC -0.032 a +0.069) | 0.708 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | Brasil | Brasil | 228 | |viés| % | 15.107% | 12.956% | -2.151 pontos (IC -3.860 a -0.107) | 0.400 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | Brasil | Brasil | 228 | r | 0.396 | 0.567 | +0.171 (IC +0.130 a +0.209) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | Brasil | Brasil | 228 | ETS ≥ 1 mm | 0.233 | 0.300 | +0.067 (IC +0.048 a +0.082) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Norte | 29 | |viés| % | 14.271% | 13.932% | -0.339 pontos (IC -7.154 a +2.930) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Norte | 29 | r | 0.256 | 0.292 | +0.036 (IC +0.001 a +0.113) | 0.129 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Norte | 29 | ETS ≥ 1 mm | 0.089 | 0.092 | +0.003 (IC +0.000 a +0.049) | 0.059 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Nordeste | 63 | |viés| % | 15.948% | 11.947% | -4.001 pontos (IC -8.297 a +1.388) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Nordeste | 63 | r | 0.350 | 0.506 | +0.156 (IC +0.096 a +0.266) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Nordeste | 63 | ETS ≥ 1 mm | 0.195 | 0.250 | +0.055 (IC +0.036 a +0.078) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Centro-Oeste | 41 | |viés| % | 27.109% | 22.689% | -4.420 pontos (IC -7.688 a +1.549) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Centro-Oeste | 41 | r | 0.418 | 0.453 | +0.035 (IC +0.001 a +0.102) | 0.129 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Centro-Oeste | 41 | ETS ≥ 1 mm | 0.251 | 0.302 | +0.051 (IC +0.010 a +0.066) | 0.015 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Sudeste | 57 | |viés| % | 10.929% | 10.929% | -0.000 pontos (IC -3.220 a +2.100) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Sudeste | 57 | r | 0.440 | 0.643 | +0.203 (IC +0.174 a +0.237) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Sudeste | 57 | ETS ≥ 1 mm | 0.278 | 0.379 | +0.100 (IC +0.072 a +0.123) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Sul | 38 | |viés| % | 14.050% | 10.338% | -3.712 pontos (IC -5.371 a +2.196) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Sul | 38 | r | 0.439 | 0.732 | +0.293 (IC +0.215 a +0.337) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | região | Sul | 38 | ETS ≥ 1 mm | 0.256 | 0.378 | +0.122 (IC +0.100 a +0.150) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | semiárido | 31 | |viés| % | 11.123% | 9.187% | -1.937 pontos (IC -8.844 a -0.096) | 0.264 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | semiárido | 31 | r | 0.348 | 0.471 | +0.123 (IC +0.010 a +0.287) | 0.096 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | semiárido | 31 | ETS ≥ 1 mm | 0.221 | 0.269 | +0.048 (IC +0.013 a +0.082) | 0.032 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | subúmido seco | 22 | |viés| % | 12.770% | 13.358% | +0.588 pontos (IC -4.471 a +6.053) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | subúmido seco | 22 | r | 0.421 | 0.590 | +0.169 (IC +0.072 a +0.268) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | subúmido seco | 22 | ETS ≥ 1 mm | 0.223 | 0.296 | +0.073 (IC +0.026 a +0.111) | 0.032 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | subúmido úmido | 99 | |viés| % | 18.146% | 13.932% | -4.214 pontos (IC -6.191 a -0.234) | 0.400 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | subúmido úmido | 99 | r | 0.414 | 0.575 | +0.161 (IC +0.111 a +0.213) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | subúmido úmido | 99 | ETS ≥ 1 mm | 0.251 | 0.315 | +0.064 (IC +0.032 a +0.086) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | úmido | 68 | |viés| % | 14.457% | 15.073% | +0.616 pontos (IC -3.748 a +3.467) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | úmido | 68 | r | 0.396 | 0.609 | +0.213 (IC +0.093 a +0.284) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | úmido | 68 | ETS ≥ 1 mm | 0.227 | 0.316 | +0.089 (IC +0.037 a +0.150) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | muito úmido | 8 | |viés| % | 10.423% | 7.737% | -2.686 pontos (IC -10.143 a +3.626) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | muito úmido | 8 | r | 0.224 | 0.385 | +0.161 (IC -0.020 a +0.351) | 0.149 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · MAM | estação (aviso) | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.046 | 0.073 | +0.027 (IC +0.005 a +0.119) | 0.042 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | Brasil | Brasil | 228 | |viés| % | 23.817% | 18.643% | -5.173 pontos (IC -7.519 a -2.748) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | Brasil | Brasil | 228 | r | 0.428 | 0.599 | +0.172 (IC +0.110 a +0.235) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | Brasil | Brasil | 228 | ETS ≥ 1 mm | 0.243 | 0.327 | +0.084 (IC +0.057 a +0.109) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Norte | 29 | |viés| % | 24.154% | 25.995% | +1.841 pontos (IC -6.215 a +9.977) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Norte | 29 | r | 0.255 | 0.280 | +0.025 (IC -0.024 a +0.110) | 0.668 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Norte | 29 | ETS ≥ 1 mm | 0.146 | 0.148 | +0.002 (IC -0.012 a +0.035) | 0.735 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Nordeste | 63 | |viés| % | 26.234% | 22.066% | -4.168 pontos (IC -7.551 a +1.641) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Nordeste | 63 | r | 0.357 | 0.496 | +0.140 (IC +0.058 a +0.254) | 0.030 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Nordeste | 63 | ETS ≥ 1 mm | 0.164 | 0.230 | +0.066 (IC +0.023 a +0.109) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Centro-Oeste | 41 | |viés| % | 29.309% | 29.076% | -0.233 pontos (IC -11.909 a +9.230) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Centro-Oeste | 41 | r | 0.451 | 0.532 | +0.081 (IC -0.009 a +0.170) | 0.388 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Centro-Oeste | 41 | ETS ≥ 1 mm | 0.265 | 0.327 | +0.062 (IC +0.017 a +0.099) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Sudeste | 57 | |viés| % | 22.184% | 15.820% | -6.364 pontos (IC -10.466 a -2.893) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Sudeste | 57 | r | 0.466 | 0.775 | +0.309 (IC +0.241 a +0.370) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Sudeste | 57 | ETS ≥ 1 mm | 0.304 | 0.453 | +0.149 (IC +0.112 a +0.182) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Sul | 38 | |viés| % | 19.539% | 13.164% | -6.375 pontos (IC -11.256 a -1.254) | 0.036 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Sul | 38 | r | 0.548 | 0.792 | +0.244 (IC +0.145 a +0.279) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | região | Sul | 38 | ETS ≥ 1 mm | 0.334 | 0.467 | +0.133 (IC +0.100 a +0.157) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | semiárido | 31 | |viés| % | 27.934% | 26.412% | -1.522 pontos (IC -21.527 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | semiárido | 31 | r | 0.273 | 0.343 | +0.070 (IC -0.000 a +0.236) | 0.388 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | semiárido | 31 | ETS ≥ 1 mm | 0.127 | 0.186 | +0.059 (IC +0.010 a +0.110) | 0.039 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | subúmido seco | 22 | |viés| % | 38.164% | 28.633% | -9.532 pontos (IC -37.387 a +6.929) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | subúmido seco | 22 | r | 0.379 | 0.549 | +0.170 (IC +0.034 a +0.277) | 0.045 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | subúmido seco | 22 | ETS ≥ 1 mm | 0.193 | 0.319 | +0.126 (IC +0.030 a +0.199) | 0.015 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | subúmido úmido | 99 | |viés| % | 22.794% | 18.175% | -4.620 pontos (IC -7.744 a -1.732) | 0.036 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | subúmido úmido | 99 | r | 0.451 | 0.670 | +0.219 (IC +0.134 a +0.260) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | subúmido úmido | 99 | ETS ≥ 1 mm | 0.270 | 0.364 | +0.093 (IC +0.056 a +0.127) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | úmido | 68 | |viés| % | 18.578% | 14.404% | -4.174 pontos (IC -7.024 a -0.411) | 0.112 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | úmido | 68 | r | 0.465 | 0.675 | +0.210 (IC +0.082 a +0.303) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | úmido | 68 | ETS ≥ 1 mm | 0.281 | 0.362 | +0.081 (IC +0.034 a +0.140) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | muito úmido | 8 | |viés| % | 32.331% | 28.811% | -3.520 pontos (IC -18.357 a +4.570) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | muito úmido | 8 | r | 0.270 | 0.412 | +0.143 (IC -0.019 a +0.337) | 0.668 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · JJA | estação (aviso) | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.149 | 0.165 | +0.016 (IC -0.005 a +0.115) | 0.280 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | Brasil | Brasil | 229 | |viés| % | 15.130% | 13.436% | -1.694 pontos (IC -4.240 a -0.019) | 0.420 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | Brasil | Brasil | 229 | r | 0.423 | 0.619 | +0.196 (IC +0.167 a +0.227) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | Brasil | Brasil | 229 | ETS ≥ 1 mm | 0.254 | 0.326 | +0.072 (IC +0.055 a +0.087) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Norte | 30 | |viés| % | 23.124% | 17.792% | -5.332 pontos (IC -11.577 a +0.257) | 0.984 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Norte | 30 | r | 0.234 | 0.246 | +0.012 (IC -0.036 a +0.077) | 0.739 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Norte | 30 | ETS ≥ 1 mm | 0.109 | 0.135 | +0.026 (IC +0.005 a +0.060) | 0.018 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Nordeste | 63 | |viés| % | 15.081% | 15.288% | +0.207 pontos (IC -4.045 a +2.551) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Nordeste | 63 | r | 0.437 | 0.629 | +0.192 (IC +0.121 a +0.244) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Nordeste | 63 | ETS ≥ 1 mm | 0.227 | 0.313 | +0.086 (IC +0.048 a +0.117) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Centro-Oeste | 41 | |viés| % | 27.348% | 23.210% | -4.137 pontos (IC -10.184 a -0.000) | 0.441 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Centro-Oeste | 41 | r | 0.345 | 0.394 | +0.050 (IC +0.001 a +0.116) | 0.141 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Centro-Oeste | 41 | ETS ≥ 1 mm | 0.218 | 0.259 | +0.042 (IC +0.010 a +0.071) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Sudeste | 57 | |viés| % | 11.104% | 9.568% | -1.536 pontos (IC -4.608 a +0.127) | 0.576 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Sudeste | 57 | r | 0.458 | 0.684 | +0.226 (IC +0.194 a +0.267) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Sudeste | 57 | ETS ≥ 1 mm | 0.313 | 0.407 | +0.094 (IC +0.067 a +0.120) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Sul | 38 | |viés| % | 12.663% | 8.391% | -4.272 pontos (IC -6.925 a -0.340) | 0.275 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Sul | 38 | r | 0.503 | 0.768 | +0.265 (IC +0.175 a +0.286) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | região | Sul | 38 | ETS ≥ 1 mm | 0.290 | 0.393 | +0.102 (IC +0.057 a +0.143) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | semiárido | 31 | |viés| % | 19.427% | 15.288% | -4.139 pontos (IC -10.175 a +1.277) | 0.984 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | semiárido | 31 | r | 0.438 | 0.634 | +0.196 (IC +0.023 a +0.337) | 0.084 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | semiárido | 31 | ETS ≥ 1 mm | 0.270 | 0.351 | +0.081 (IC +0.000 a +0.197) | 0.079 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | subúmido seco | 22 | |viés| % | 12.540% | 9.237% | -3.303 pontos (IC -8.316 a +5.976) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | subúmido seco | 22 | r | 0.444 | 0.640 | +0.197 (IC +0.105 a +0.255) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | subúmido seco | 22 | ETS ≥ 1 mm | 0.271 | 0.363 | +0.092 (IC +0.053 a +0.143) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | subúmido úmido | 100 | |viés| % | 15.105% | 12.382% | -2.724 pontos (IC -6.238 a +1.073) | 0.952 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | subúmido úmido | 100 | r | 0.396 | 0.598 | +0.202 (IC +0.144 a +0.247) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | subúmido úmido | 100 | ETS ≥ 1 mm | 0.253 | 0.316 | +0.063 (IC +0.046 a +0.088) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | úmido | 68 | |viés| % | 14.662% | 13.352% | -1.310 pontos (IC -6.852 a +0.548) | 0.984 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | úmido | 68 | r | 0.458 | 0.642 | +0.183 (IC +0.112 a +0.245) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | úmido | 68 | ETS ≥ 1 mm | 0.253 | 0.327 | +0.074 (IC +0.050 a +0.128) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | muito úmido | 8 | |viés| % | 26.710% | 27.540% | +0.830 pontos (IC -33.644 a +1.659) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | muito úmido | 8 | r | 0.172 | 0.241 | +0.069 (IC -0.049 a +0.435) | 0.552 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 · SON | estação (aviso) | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.096 | 0.135 | +0.039 (IC +0.007 a +0.120) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | |viés| % | 10.730% | 9.217% | -1.512 pontos (IC -2.997 a -0.473) | 0.088 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | erro do p99 % | 36.739% | 20.208% | -16.531 pontos (IC -18.794 a -14.286) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 227 | erro do Rx1day % | 27.561% | 19.387% | -8.175 pontos (IC -11.139 a -5.801) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 226 | erro do R95p % | 19.260% | 20.048% | +0.787 pontos (IC -2.814 a +3.800) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | r | 0.434 | 0.605 | +0.171 (IC +0.128 a +0.198) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | KGE | 0.344 | 0.530 | +0.186 (IC +0.126 a +0.212) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | NSE | 0.068 | 0.278 | +0.209 (IC +0.137 a +0.288) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | MAE | 4.339 mm/dia | 3.334 mm/dia | -1.005 mm/dia (IC -1.236 a -0.863) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | detecção ≥ 1 mm % | 83.649% | 89.010% | +5.361 pontos (IC +3.856 a +7.134) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | alarme falso ≥ 1 mm % | 47.876% | 43.377% | -4.498 pontos (IC -5.901 a -3.291) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | ETS ≥ 1 mm | 0.281 | 0.347 | +0.066 (IC +0.049 a +0.083) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | ETS ≥ 10 mm | 0.208 | 0.307 | +0.099 (IC +0.063 a +0.134) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | ETS ≥ 20 mm | 0.138 | 0.225 | +0.086 (IC +0.061 a +0.111) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | Brasil | Brasil | 228 | ETS ≥ 50 mm | 0.043 | 0.134 | +0.091 (IC +0.077 a +0.119) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | |viés| % | 10.619% | 8.734% | -1.885 pontos (IC -3.925 a +0.113) | 0.504 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | erro do p99 % | 50.122% | 31.334% | -18.788 pontos (IC -26.957 a -14.666) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 28 | erro do Rx1day % | 38.692% | 22.696% | -15.996 pontos (IC -24.189 a -0.830) | 0.104 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 27 | erro do R95p % | 21.595% | 15.689% | -5.905 pontos (IC -20.873 a +9.616) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | r | 0.331 | 0.346 | +0.015 (IC -0.020 a +0.064) | 0.733 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | KGE | 0.233 | 0.275 | +0.043 (IC +0.011 a +0.116) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | NSE | -0.035 | -0.088 | -0.053 (IC -0.133 a +0.050) | 0.556 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | MAE | 6.328 mm/dia | 5.928 mm/dia | -0.400 mm/dia (IC -1.129 a +0.145) | 0.918 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | detecção ≥ 1 mm % | 88.754% | 89.222% | +0.468 pontos (IC -1.298 a +1.814) | 0.567 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | alarme falso ≥ 1 mm % | 45.566% | 43.478% | -2.088 pontos (IC -4.893 a -0.282) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | ETS ≥ 1 mm | 0.222 | 0.248 | +0.026 (IC +0.003 a +0.076) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | ETS ≥ 10 mm | 0.160 | 0.161 | +0.002 (IC -0.005 a +0.035) | 0.487 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | ETS ≥ 20 mm | 0.078 | 0.099 | +0.021 (IC +0.003 a +0.070) | 0.088 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Norte | 29 | ETS ≥ 50 mm | 0.022 | 0.062 | +0.040 (IC +0.011 a +0.082) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | |viés| % | 9.805% | 9.976% | +0.171 pontos (IC -4.653 a +2.041) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | erro do p99 % | 35.847% | 23.997% | -11.850 pontos (IC -15.519 a -6.965) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | erro do Rx1day % | 26.230% | 17.908% | -8.322 pontos (IC -11.735 a -1.637) | 0.048 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | erro do R95p % | 23.772% | 21.985% | -1.787 pontos (IC -7.759 a +3.177) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | r | 0.420 | 0.560 | +0.140 (IC +0.073 a +0.241) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | KGE | 0.344 | 0.456 | +0.112 (IC +0.074 a +0.224) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | NSE | 0.034 | 0.216 | +0.183 (IC +0.056 a +0.383) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | MAE | 2.910 mm/dia | 2.429 mm/dia | -0.481 mm/dia (IC -0.980 a -0.230) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | detecção ≥ 1 mm % | 81.481% | 85.106% | +3.625 pontos (IC -0.505 a +5.935) | 0.366 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | alarme falso ≥ 1 mm % | 51.792% | 48.442% | -3.350 pontos (IC -6.154 a -1.654) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | ETS ≥ 1 mm | 0.252 | 0.319 | +0.067 (IC +0.035 a +0.097) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | ETS ≥ 10 mm | 0.193 | 0.261 | +0.067 (IC +0.032 a +0.149) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | ETS ≥ 20 mm | 0.123 | 0.200 | +0.077 (IC +0.037 a +0.145) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Nordeste | 63 | ETS ≥ 50 mm | 0.034 | 0.124 | +0.089 (IC +0.055 a +0.137) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | |viés| % | 18.120% | 17.036% | -1.084 pontos (IC -7.009 a +0.622) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | erro do p99 % | 41.345% | 19.241% | -22.103 pontos (IC -25.788 a -16.974) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | erro do Rx1day % | 34.088% | 19.561% | -14.527 pontos (IC -20.289 a -6.844) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | erro do R95p % | 22.265% | 31.835% | +9.571 pontos (IC +1.829 a +19.539) | 0.077 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | r | 0.392 | 0.431 | +0.039 (IC +0.001 a +0.115) | 0.176 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | KGE | 0.283 | 0.356 | +0.073 (IC +0.035 a +0.154) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | NSE | 0.005 | 0.024 | +0.019 (IC -0.108 a +0.158) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | MAE | 4.748 mm/dia | 4.070 mm/dia | -0.678 mm/dia (IC -0.998 a -0.236) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | detecção ≥ 1 mm % | 86.520% | 88.295% | +1.775 pontos (IC +0.119 a +4.949) | 0.204 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | alarme falso ≥ 1 mm % | 49.850% | 46.738% | -3.112 pontos (IC -4.297 a -0.738) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | ETS ≥ 1 mm | 0.273 | 0.319 | +0.046 (IC +0.011 a +0.062) | 0.021 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | ETS ≥ 10 mm | 0.187 | 0.220 | +0.032 (IC +0.011 a +0.060) | 0.016 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | ETS ≥ 20 mm | 0.116 | 0.154 | +0.038 (IC -0.002 a +0.075) | 0.208 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Centro-Oeste | 41 | ETS ≥ 50 mm | 0.000 | 0.063 | +0.063 (IC +0.012 a +0.122) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | |viés| % | 7.627% | 7.095% | -0.532 pontos (IC -1.805 a +0.641) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | erro do p99 % | 39.564% | 20.511% | -19.053 pontos (IC -20.996 a -16.042) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | erro do Rx1day % | 28.865% | 19.803% | -9.062 pontos (IC -13.481 a -1.474) | 0.104 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | erro do R95p % | 17.777% | 12.193% | -5.584 pontos (IC -9.731 a +0.886) | 0.672 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | r | 0.487 | 0.683 | +0.195 (IC +0.159 a +0.230) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | KGE | 0.410 | 0.603 | +0.193 (IC +0.156 a +0.226) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | NSE | 0.177 | 0.441 | +0.265 (IC +0.216 a +0.328) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | MAE | 3.963 mm/dia | 3.089 mm/dia | -0.874 mm/dia (IC -1.084 a -0.715) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | detecção ≥ 1 mm % | 83.814% | 92.226% | +8.412 pontos (IC +7.390 a +10.308) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | alarme falso ≥ 1 mm % | 45.197% | 40.548% | -4.649 pontos (IC -6.868 a -3.314) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | ETS ≥ 1 mm | 0.327 | 0.419 | +0.092 (IC +0.065 a +0.123) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | ETS ≥ 10 mm | 0.235 | 0.400 | +0.166 (IC +0.131 a +0.175) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | ETS ≥ 20 mm | 0.155 | 0.266 | +0.112 (IC +0.091 a +0.146) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sudeste | 57 | ETS ≥ 50 mm | 0.041 | 0.167 | +0.126 (IC +0.080 a +0.197) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | |viés| % | 10.682% | 8.663% | -2.018 pontos (IC -4.435 a +2.312) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | erro do p99 % | 22.972% | 15.245% | -7.727 pontos (IC -10.679 a -3.791) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | erro do Rx1day % | 21.273% | 16.348% | -4.925 pontos (IC -11.253 a +1.293) | 0.142 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | erro do R95p % | 12.787% | 20.048% | +7.261 pontos (IC +0.713 a +15.618) | 0.350 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | r | 0.482 | 0.729 | +0.248 (IC +0.172 a +0.303) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | KGE | 0.425 | 0.653 | +0.229 (IC +0.153 a +0.279) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | NSE | 0.091 | 0.489 | +0.398 (IC +0.235 a +0.482) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | MAE | 4.959 mm/dia | 3.449 mm/dia | -1.510 mm/dia (IC -1.772 a -1.197) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | detecção ≥ 1 mm % | 74.616% | 87.979% | +13.363 pontos (IC +10.406 a +16.402) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | alarme falso ≥ 1 mm % | 47.050% | 40.174% | -6.876 pontos (IC -8.118 a -4.816) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | ETS ≥ 1 mm | 0.273 | 0.388 | +0.115 (IC +0.080 a +0.132) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | ETS ≥ 10 mm | 0.240 | 0.426 | +0.186 (IC +0.139 a +0.218) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | ETS ≥ 20 mm | 0.192 | 0.349 | +0.157 (IC +0.117 a +0.198) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | região | Sul | 38 | ETS ≥ 50 mm | 0.112 | 0.251 | +0.139 (IC +0.112 a +0.158) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | |viés| % | 8.555% | 5.412% | -3.142 pontos (IC -6.990 a +0.138) | 0.504 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | erro do p99 % | 35.253% | 23.319% | -11.934 pontos (IC -16.739 a -3.381) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | erro do Rx1day % | 26.230% | 16.649% | -9.580 pontos (IC -14.838 a -2.191) | 0.021 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | erro do R95p % | 19.318% | 16.387% | -2.931 pontos (IC -10.563 a +0.328) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | r | 0.427 | 0.511 | +0.083 (IC -0.006 a +0.299) | 0.330 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | KGE | 0.326 | 0.456 | +0.130 (IC +0.028 a +0.287) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | NSE | 0.063 | 0.140 | +0.077 (IC -0.044 a +0.512) | 0.556 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | MAE | 2.177 mm/dia | 1.905 mm/dia | -0.272 mm/dia (IC -0.513 a -0.040) | 0.057 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | detecção ≥ 1 mm % | 75.478% | 78.932% | +3.454 pontos (IC +0.064 a +6.261) | 0.204 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | alarme falso ≥ 1 mm % | 54.271% | 51.506% | -2.765 pontos (IC -5.722 a -0.423) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | ETS ≥ 1 mm | 0.298 | 0.333 | +0.034 (IC +0.006 a +0.089) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | ETS ≥ 10 mm | 0.177 | 0.265 | +0.089 (IC +0.001 a +0.187) | 0.123 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | ETS ≥ 20 mm | 0.112 | 0.183 | +0.071 (IC +0.005 a +0.150) | 0.088 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | semiárido | 31 | ETS ≥ 50 mm | -0.001 | 0.098 | +0.099 (IC -0.000 a +0.124) | 0.254 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | |viés| % | 8.707% | 11.531% | +2.824 pontos (IC -3.173 a +6.029) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | erro do p99 % | 39.198% | 24.069% | -15.129 pontos (IC -21.207 a -9.923) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | erro do Rx1day % | 30.171% | 22.123% | -8.048 pontos (IC -17.504 a +1.005) | 0.142 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | erro do R95p % | 26.121% | 22.476% | -3.646 pontos (IC -14.491 a +9.920) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | r | 0.461 | 0.611 | +0.150 (IC +0.071 a +0.251) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | KGE | 0.387 | 0.537 | +0.150 (IC +0.062 a +0.258) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | NSE | 0.143 | 0.326 | +0.183 (IC +0.056 a +0.362) | 0.036 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | MAE | 2.889 mm/dia | 2.309 mm/dia | -0.580 mm/dia (IC -0.972 a -0.345) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | detecção ≥ 1 mm % | 80.478% | 87.976% | +7.498 pontos (IC -0.672 a +8.948) | 0.228 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | alarme falso ≥ 1 mm % | 50.279% | 42.740% | -7.539 pontos (IC -10.636 a -1.900) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | ETS ≥ 1 mm | 0.282 | 0.353 | +0.071 (IC +0.032 a +0.137) | 0.016 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | ETS ≥ 10 mm | 0.219 | 0.310 | +0.091 (IC +0.028 a +0.191) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | ETS ≥ 20 mm | 0.143 | 0.235 | +0.092 (IC +0.045 a +0.154) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido seco | 22 | ETS ≥ 50 mm | -0.000 | 0.141 | +0.141 (IC +0.061 a +0.220) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | |viés| % | 10.747% | 8.358% | -2.389 pontos (IC -4.406 a -0.209) | 0.280 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | erro do p99 % | 39.338% | 20.023% | -19.315 pontos (IC -23.190 a -15.336) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | erro do Rx1day % | 30.072% | 19.803% | -10.269 pontos (IC -13.961 a -4.205) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | erro do R95p % | 20.711% | 21.493% | +0.782 pontos (IC -4.663 a +7.105) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | r | 0.434 | 0.604 | +0.170 (IC +0.111 a +0.214) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | KGE | 0.343 | 0.530 | +0.187 (IC +0.108 a +0.218) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | NSE | 0.053 | 0.265 | +0.211 (IC +0.106 a +0.325) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | MAE | 4.281 mm/dia | 3.396 mm/dia | -0.885 mm/dia (IC -1.036 a -0.682) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | detecção ≥ 1 mm % | 85.263% | 90.619% | +5.356 pontos (IC +3.143 a +7.398) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | alarme falso ≥ 1 mm % | 47.126% | 43.838% | -3.288 pontos (IC -5.402 a -2.043) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | ETS ≥ 1 mm | 0.306 | 0.360 | +0.054 (IC +0.037 a +0.075) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | ETS ≥ 10 mm | 0.206 | 0.310 | +0.105 (IC +0.059 a +0.145) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | ETS ≥ 20 mm | 0.127 | 0.225 | +0.097 (IC +0.064 a +0.117) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | subúmido úmido | 99 | ETS ≥ 50 mm | 0.034 | 0.131 | +0.097 (IC +0.058 a +0.132) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | |viés| % | 11.268% | 11.888% | +0.620 pontos (IC -2.376 a +1.786) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | erro do p99 % | 33.221% | 18.613% | -14.608 pontos (IC -17.203 a -6.637) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 67 | erro do Rx1day % | 22.570% | 17.158% | -5.412 pontos (IC -11.486 a -1.845) | 0.050 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 66 | erro do R95p % | 13.631% | 20.595% | +6.964 pontos (IC +0.096 a +13.006) | 0.408 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | r | 0.454 | 0.621 | +0.166 (IC +0.106 a +0.230) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | KGE | 0.381 | 0.539 | +0.158 (IC +0.091 a +0.207) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | NSE | 0.071 | 0.316 | +0.246 (IC +0.061 a +0.366) | 0.050 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | MAE | 5.148 mm/dia | 3.941 mm/dia | -1.208 mm/dia (IC -1.513 a -0.609) | 0.015 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | detecção ≥ 1 mm % | 83.143% | 89.771% | +6.629 pontos (IC +3.000 a +9.708) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | alarme falso ≥ 1 mm % | 46.117% | 40.757% | -5.360 pontos (IC -6.719 a -3.687) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | ETS ≥ 1 mm | 0.260 | 0.335 | +0.075 (IC +0.040 a +0.113) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | ETS ≥ 10 mm | 0.213 | 0.327 | +0.114 (IC +0.052 a +0.192) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | ETS ≥ 20 mm | 0.173 | 0.259 | +0.086 (IC +0.027 a +0.150) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | úmido | 68 | ETS ≥ 50 mm | 0.080 | 0.178 | +0.098 (IC +0.056 a +0.156) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | |viés| % | 10.591% | 7.808% | -2.783 pontos (IC -5.996 a +3.460) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | erro do p99 % | 42.979% | 28.206% | -14.773 pontos (IC -19.237 a -7.447) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | erro do Rx1day % | 44.466% | 26.693% | -17.772 pontos (IC -32.624 a -0.474) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | erro do R95p % | 24.386% | 12.888% | -11.498 pontos (IC -17.059 a -2.744) | 0.350 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | r | 0.368 | 0.517 | +0.149 (IC -0.008 a +0.311) | 0.370 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | KGE | 0.265 | 0.411 | +0.146 (IC +0.031 a +0.324) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | NSE | 0.023 | 0.252 | +0.229 (IC -0.106 a +0.390) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | MAE | 7.385 mm/dia | 6.101 mm/dia | -1.284 mm/dia (IC -1.581 a +0.207) | 0.918 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | detecção ≥ 1 mm % | 89.836% | 93.314% | +3.478 pontos (IC -0.769 a +5.814) | 0.366 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | alarme falso ≥ 1 mm % | 43.141% | 39.106% | -4.035 pontos (IC -6.998 a -0.508) | 0.015 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.156 | 0.196 | +0.040 (IC +0.006 a +0.087) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | ETS ≥ 10 mm | 0.177 | 0.267 | +0.090 (IC -0.012 a +0.155) | 0.376 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | ETS ≥ 20 mm | 0.123 | 0.195 | +0.072 (IC -0.003 a +0.208) | 0.208 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2012 | decide | clima | muito úmido | 8 | ETS ≥ 50 mm | 0.069 | 0.159 | +0.090 (IC -0.003 a +0.168) | 0.254 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | Brasil | Brasil | 298 | |viés| % | 8.981% | 8.760% | -0.220 pontos (IC -1.232 a +1.009) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | Brasil | Brasil | 298 | r | 0.361 | 0.509 | +0.148 (IC +0.115 a +0.181) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | Brasil | Brasil | 298 | ETS ≥ 1 mm | 0.194 | 0.243 | +0.049 (IC +0.034 a +0.059) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Norte | 43 | |viés| % | 7.446% | 7.014% | -0.432 pontos (IC -0.777 a +0.772) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Norte | 43 | r | 0.266 | 0.267 | +0.001 (IC -0.015 a +0.041) | 0.892 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.098 | 0.104 | +0.006 (IC -0.007 a +0.025) | 0.424 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Nordeste | 74 | |viés| % | 16.955% | 12.790% | -4.166 pontos (IC -5.296 a +3.132) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Nordeste | 74 | r | 0.398 | 0.509 | +0.111 (IC +0.058 a +0.176) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.208 | 0.253 | +0.045 (IC +0.021 a +0.078) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Centro-Oeste | 56 | |viés| % | 10.931% | 10.640% | -0.291 pontos (IC -1.626 a +2.713) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Centro-Oeste | 56 | r | 0.307 | 0.340 | +0.033 (IC +0.004 a +0.074) | 0.081 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Centro-Oeste | 56 | ETS ≥ 1 mm | 0.142 | 0.156 | +0.013 (IC +0.003 a +0.064) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Sudeste | 75 | |viés| % | 9.065% | 7.730% | -1.334 pontos (IC -3.391 a +0.904) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Sudeste | 75 | r | 0.411 | 0.586 | +0.176 (IC +0.133 a +0.198) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.247 | 0.288 | +0.041 (IC +0.017 a +0.079) | 0.018 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Sul | 50 | |viés| % | 6.990% | 6.795% | -0.194 pontos (IC -1.197 a +1.548) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Sul | 50 | r | 0.374 | 0.645 | +0.272 (IC +0.235 a +0.299) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | região | Sul | 50 | ETS ≥ 1 mm | 0.212 | 0.302 | +0.090 (IC +0.060 a +0.113) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | semiárido | 38 | |viés| % | 17.304% | 15.887% | -1.417 pontos (IC -5.389 a +3.995) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | semiárido | 38 | r | 0.431 | 0.510 | +0.079 (IC +0.014 a +0.209) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.252 | 0.306 | +0.055 (IC +0.013 a +0.092) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 13.734% | 10.271% | -3.463 pontos (IC -5.724 a -0.472) | 0.374 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | subúmido seco | 26 | r | 0.424 | 0.562 | +0.138 (IC +0.068 a +0.199) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.229 | 0.296 | +0.067 (IC +0.020 a +0.108) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | subúmido úmido | 134 | |viés| % | 8.320% | 7.893% | -0.427 pontos (IC -1.740 a +1.500) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | subúmido úmido | 134 | r | 0.348 | 0.482 | +0.133 (IC +0.087 a +0.172) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | subúmido úmido | 134 | ETS ≥ 1 mm | 0.179 | 0.217 | +0.038 (IC +0.026 a +0.060) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | úmido | 86 | |viés| % | 7.405% | 7.392% | -0.013 pontos (IC -0.925 a +1.086) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | úmido | 86 | r | 0.355 | 0.562 | +0.207 (IC +0.125 a +0.236) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | úmido | 86 | ETS ≥ 1 mm | 0.190 | 0.246 | +0.056 (IC +0.028 a +0.077) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | muito úmido | 14 | |viés| % | 14.560% | 14.089% | -0.471 pontos (IC -7.109 a +4.398) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | muito úmido | 14 | r | 0.321 | 0.408 | +0.088 (IC -0.022 a +0.285) | 0.600 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · DJF | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.144 | 0.157 | +0.013 (IC +0.006 a +0.067) | 0.026 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | Brasil | Brasil | 299 | |viés| % | 12.025% | 10.416% | -1.609 pontos (IC -2.796 a -0.433) | 0.066 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | Brasil | Brasil | 299 | r | 0.395 | 0.531 | +0.136 (IC +0.107 a +0.171) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | Brasil | Brasil | 299 | ETS ≥ 1 mm | 0.253 | 0.306 | +0.053 (IC +0.036 a +0.078) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Norte | 43 | |viés| % | 5.831% | 6.450% | +0.620 pontos (IC -1.182 a +2.905) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Norte | 43 | r | 0.279 | 0.295 | +0.017 (IC +0.001 a +0.065) | 0.096 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.099 | 0.099 | -0.001 (IC -0.009 a +0.034) | 0.560 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Nordeste | 74 | |viés| % | 13.570% | 11.512% | -2.058 pontos (IC -6.233 a +2.465) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Nordeste | 74 | r | 0.369 | 0.489 | +0.120 (IC +0.075 a +0.172) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.175 | 0.219 | +0.044 (IC +0.027 a +0.081) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Centro-Oeste | 57 | |viés| % | 12.246% | 11.956% | -0.290 pontos (IC -5.952 a +1.725) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Centro-Oeste | 57 | r | 0.361 | 0.422 | +0.061 (IC +0.016 a +0.102) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Centro-Oeste | 57 | ETS ≥ 1 mm | 0.242 | 0.274 | +0.032 (IC +0.004 a +0.051) | 0.027 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Sudeste | 75 | |viés| % | 15.543% | 11.552% | -3.992 pontos (IC -6.389 a -0.395) | 0.250 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Sudeste | 75 | r | 0.415 | 0.614 | +0.199 (IC +0.166 a +0.242) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.290 | 0.363 | +0.073 (IC +0.060 a +0.097) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Sul | 50 | |viés| % | 11.751% | 9.641% | -2.110 pontos (IC -3.793 a +0.050) | 0.480 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Sul | 50 | r | 0.475 | 0.726 | +0.251 (IC +0.219 a +0.295) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | região | Sul | 50 | ETS ≥ 1 mm | 0.284 | 0.392 | +0.108 (IC +0.092 a +0.129) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | semiárido | 38 | |viés| % | 17.780% | 13.915% | -3.866 pontos (IC -9.495 a +1.334) | 0.994 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | semiárido | 38 | r | 0.379 | 0.497 | +0.118 (IC +0.047 a +0.250) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.201 | 0.279 | +0.078 (IC +0.020 a +0.106) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 10.594% | 11.183% | +0.589 pontos (IC -6.203 a +5.066) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | subúmido seco | 26 | r | 0.395 | 0.519 | +0.124 (IC +0.072 a +0.284) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.222 | 0.311 | +0.089 (IC +0.027 a +0.119) | 0.012 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | subúmido úmido | 135 | |viés| % | 12.246% | 10.362% | -1.884 pontos (IC -4.180 a -0.162) | 0.288 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | subúmido úmido | 135 | r | 0.387 | 0.516 | +0.129 (IC +0.091 a +0.162) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | subúmido úmido | 135 | ETS ≥ 1 mm | 0.266 | 0.302 | +0.036 (IC +0.016 a +0.069) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | úmido | 86 | |viés| % | 10.478% | 9.676% | -0.802 pontos (IC -2.925 a +2.270) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | úmido | 86 | r | 0.427 | 0.637 | +0.210 (IC +0.121 a +0.259) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | úmido | 86 | ETS ≥ 1 mm | 0.266 | 0.358 | +0.092 (IC +0.043 a +0.116) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | muito úmido | 14 | |viés| % | 15.816% | 14.182% | -1.634 pontos (IC -10.213 a +2.007) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | muito úmido | 14 | r | 0.298 | 0.377 | +0.079 (IC -0.011 a +0.304) | 0.096 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · MAM | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.081 | 0.092 | +0.011 (IC -0.006 a +0.090) | 0.560 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | Brasil | Brasil | 300 | |viés| % | 19.059% | 15.259% | -3.800 pontos (IC -6.506 a -0.928) | 0.040 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | Brasil | Brasil | 300 | r | 0.451 | 0.623 | +0.173 (IC +0.105 a +0.205) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | Brasil | Brasil | 300 | ETS ≥ 1 mm | 0.242 | 0.316 | +0.074 (IC +0.048 a +0.095) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Norte | 43 | |viés| % | 18.643% | 17.201% | -1.441 pontos (IC -4.321 a +3.301) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Norte | 43 | r | 0.259 | 0.259 | -0.001 (IC -0.016 a +0.052) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.149 | 0.162 | +0.013 (IC -0.002 a +0.031) | 0.130 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Nordeste | 74 | |viés| % | 19.247% | 18.045% | -1.201 pontos (IC -8.077 a +3.568) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Nordeste | 74 | r | 0.300 | 0.461 | +0.162 (IC +0.088 a +0.239) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.151 | 0.211 | +0.059 (IC +0.039 a +0.076) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Centro-Oeste | 58 | |viés| % | 29.928% | 24.855% | -5.073 pontos (IC -16.408 a -0.484) | 0.252 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Centro-Oeste | 58 | r | 0.461 | 0.526 | +0.066 (IC +0.001 a +0.170) | 0.141 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Centro-Oeste | 58 | ETS ≥ 1 mm | 0.266 | 0.309 | +0.042 (IC +0.011 a +0.069) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Sudeste | 75 | |viés| % | 21.494% | 14.484% | -7.010 pontos (IC -9.309 a -2.019) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Sudeste | 75 | r | 0.526 | 0.740 | +0.213 (IC +0.158 a +0.258) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.302 | 0.404 | +0.102 (IC +0.074 a +0.134) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Sul | 50 | |viés| % | 10.563% | 8.505% | -2.058 pontos (IC -5.070 a +1.672) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Sul | 50 | r | 0.571 | 0.795 | +0.224 (IC +0.202 a +0.244) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | região | Sul | 50 | ETS ≥ 1 mm | 0.338 | 0.474 | +0.136 (IC +0.116 a +0.156) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | semiárido | 38 | |viés| % | 31.365% | 25.607% | -5.758 pontos (IC -16.327 a +0.643) | 0.660 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | semiárido | 38 | r | 0.254 | 0.433 | +0.178 (IC +0.025 a +0.249) | 0.108 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.127 | 0.197 | +0.070 (IC +0.021 a +0.100) | 0.027 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 26.041% | 22.225% | -3.816 pontos (IC -10.853 a +4.276) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | subúmido seco | 26 | r | 0.304 | 0.505 | +0.202 (IC +0.059 a +0.315) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.163 | 0.274 | +0.110 (IC +0.057 a +0.150) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | subúmido úmido | 136 | |viés| % | 19.234% | 17.355% | -1.879 pontos (IC -7.948 a +0.480) | 0.595 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | subúmido úmido | 136 | r | 0.476 | 0.644 | +0.168 (IC +0.077 a +0.202) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | subúmido úmido | 136 | ETS ≥ 1 mm | 0.270 | 0.345 | +0.075 (IC +0.042 a +0.095) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | úmido | 86 | |viés| % | 14.405% | 11.998% | -2.408 pontos (IC -4.747 a -0.383) | 0.252 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | úmido | 86 | r | 0.521 | 0.718 | +0.198 (IC +0.138 a +0.251) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | úmido | 86 | ETS ≥ 1 mm | 0.307 | 0.414 | +0.108 (IC +0.037 a +0.133) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | muito úmido | 14 | |viés| % | 8.728% | 5.079% | -3.648 pontos (IC -7.276 a +0.701) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | muito úmido | 14 | r | 0.360 | 0.375 | +0.015 (IC -0.044 a +0.247) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · JJA | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.146 | 0.157 | +0.012 (IC +0.003 a +0.133) | 0.078 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | Brasil | Brasil | 299 | |viés| % | 11.134% | 9.350% | -1.784 pontos (IC -2.921 a -0.188) | 0.260 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | Brasil | Brasil | 299 | r | 0.443 | 0.591 | +0.148 (IC +0.114 a +0.185) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | Brasil | Brasil | 299 | ETS ≥ 1 mm | 0.259 | 0.328 | +0.069 (IC +0.050 a +0.083) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Norte | 43 | |viés| % | 9.044% | 10.502% | +1.457 pontos (IC -4.155 a +1.622) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Norte | 43 | r | 0.286 | 0.298 | +0.012 (IC -0.031 a +0.049) | 0.848 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.145 | 0.158 | +0.013 (IC -0.002 a +0.048) | 0.380 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Nordeste | 74 | |viés| % | 13.291% | 13.908% | +0.617 pontos (IC -4.984 a +2.642) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Nordeste | 74 | r | 0.443 | 0.553 | +0.110 (IC +0.054 a +0.174) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.240 | 0.302 | +0.062 (IC +0.029 a +0.114) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Centro-Oeste | 57 | |viés| % | 11.953% | 12.394% | +0.441 pontos (IC -3.735 a +3.736) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Centro-Oeste | 57 | r | 0.373 | 0.418 | +0.045 (IC +0.007 a +0.097) | 0.084 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Centro-Oeste | 57 | ETS ≥ 1 mm | 0.231 | 0.267 | +0.037 (IC +0.012 a +0.052) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Sudeste | 75 | |viés| % | 11.737% | 7.516% | -4.221 pontos (IC -5.733 a -2.384) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Sudeste | 75 | r | 0.485 | 0.668 | +0.183 (IC +0.154 a +0.214) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.307 | 0.374 | +0.067 (IC +0.049 a +0.092) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Sul | 50 | |viés| % | 4.753% | 5.080% | +0.327 pontos (IC -1.043 a +2.710) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Sul | 50 | r | 0.497 | 0.762 | +0.265 (IC +0.234 a +0.306) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | região | Sul | 50 | ETS ≥ 1 mm | 0.282 | 0.401 | +0.119 (IC +0.097 a +0.139) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | semiárido | 38 | |viés| % | 16.102% | 14.809% | -1.293 pontos (IC -10.537 a +4.477) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | semiárido | 38 | r | 0.480 | 0.520 | +0.040 (IC +0.001 a +0.193) | 0.093 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.270 | 0.334 | +0.064 (IC +0.000 a +0.156) | 0.285 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 11.622% | 9.350% | -2.272 pontos (IC -4.925 a +2.085) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | subúmido seco | 26 | r | 0.448 | 0.648 | +0.200 (IC +0.130 a +0.252) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.306 | 0.393 | +0.087 (IC +0.036 a +0.116) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | subúmido úmido | 135 | |viés| % | 11.708% | 9.560% | -2.148 pontos (IC -3.874 a +0.200) | 0.891 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | subúmido úmido | 135 | r | 0.415 | 0.553 | +0.138 (IC +0.090 a +0.170) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | subúmido úmido | 135 | ETS ≥ 1 mm | 0.255 | 0.317 | +0.062 (IC +0.036 a +0.072) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | úmido | 86 | |viés| % | 7.402% | 7.298% | -0.105 pontos (IC -1.764 a +1.849) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | úmido | 86 | r | 0.468 | 0.689 | +0.221 (IC +0.148 a +0.258) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | úmido | 86 | ETS ≥ 1 mm | 0.268 | 0.354 | +0.086 (IC +0.064 a +0.110) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | muito úmido | 14 | |viés| % | 19.424% | 19.427% | +0.003 pontos (IC -4.999 a +0.006) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | muito úmido | 14 | r | 0.430 | 0.499 | +0.069 (IC -0.032 a +0.303) | 0.410 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 · SON | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.168 | 0.177 | +0.009 (IC -0.022 a +0.091) | 0.452 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | |viés| % | 9.371% | 8.404% | -0.966 pontos (IC -1.979 a +0.042) | 0.580 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 297 | erro do p99 % | 37.552% | 22.985% | -14.567 pontos (IC -16.335 a -12.340) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 292 | erro do Rx1day % | 25.741% | 17.762% | -7.979 pontos (IC -10.756 a -5.949) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 292 | erro do R95p % | 15.079% | 15.252% | +0.173 pontos (IC -2.339 a +3.617) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | r | 0.431 | 0.563 | +0.132 (IC +0.107 a +0.165) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | KGE | 0.363 | 0.498 | +0.135 (IC +0.106 a +0.162) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | NSE | 0.062 | 0.255 | +0.193 (IC +0.125 a +0.243) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | MAE | 4.126 mm/dia | 3.424 mm/dia | -0.702 mm/dia (IC -0.895 a -0.546) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | detecção ≥ 1 mm % | 81.010% | 86.989% | +5.979 pontos (IC +4.413 a +7.147) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | alarme falso ≥ 1 mm % | 46.756% | 43.693% | -3.063 pontos (IC -4.049 a -2.367) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | ETS ≥ 1 mm | 0.290 | 0.350 | +0.060 (IC +0.042 a +0.077) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | ETS ≥ 10 mm | 0.204 | 0.291 | +0.087 (IC +0.061 a +0.115) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | ETS ≥ 20 mm | 0.140 | 0.205 | +0.065 (IC +0.050 a +0.082) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | Brasil | Brasil | 298 | ETS ≥ 50 mm | 0.042 | 0.124 | +0.082 (IC +0.061 a +0.103) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | |viés| % | 7.718% | 7.933% | +0.216 pontos (IC -1.413 a +1.240) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | erro do p99 % | 38.868% | 24.339% | -14.529 pontos (IC -20.699 a -10.539) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 42 | erro do Rx1day % | 25.213% | 20.147% | -5.066 pontos (IC -12.999 a +1.664) | 0.535 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 42 | erro do R95p % | 17.399% | 14.623% | -2.776 pontos (IC -8.170 a +3.551) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | r | 0.347 | 0.350 | +0.003 (IC -0.023 a +0.044) | 0.994 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | KGE | 0.272 | 0.315 | +0.043 (IC +0.003 a +0.085) | 0.018 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | NSE | 0.023 | -0.082 | -0.105 (IC -0.124 a -0.043) | 0.028 | veto | veto |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | MAE | 6.492 mm/dia | 6.016 mm/dia | -0.475 mm/dia (IC -0.849 a +0.206) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | detecção ≥ 1 mm % | 86.143% | 85.616% | -0.526 pontos (IC -1.431 a +0.992) | 0.546 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | alarme falso ≥ 1 mm % | 44.541% | 43.680% | -0.861 pontos (IC -1.879 a +0.119) | 0.064 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | ETS ≥ 1 mm | 0.249 | 0.257 | +0.008 (IC -0.002 a +0.027) | 0.266 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | ETS ≥ 10 mm | 0.156 | 0.158 | +0.002 (IC -0.012 a +0.028) | 0.672 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | ETS ≥ 20 mm | 0.091 | 0.107 | +0.016 (IC +0.003 a +0.048) | 0.092 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Norte | 43 | ETS ≥ 50 mm | 0.031 | 0.052 | +0.021 (IC +0.001 a +0.048) | 0.062 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | |viés| % | 13.143% | 10.601% | -2.542 pontos (IC -5.027 a +0.976) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | erro do p99 % | 35.571% | 24.312% | -11.259 pontos (IC -14.699 a -6.895) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 72 | erro do Rx1day % | 21.265% | 19.084% | -2.181 pontos (IC -7.128 a +4.585) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 72 | erro do R95p % | 17.104% | 16.764% | -0.341 pontos (IC -3.984 a +4.151) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | r | 0.418 | 0.527 | +0.109 (IC +0.064 a +0.152) | 0.015 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | KGE | 0.352 | 0.456 | +0.104 (IC +0.054 a +0.143) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | NSE | 0.019 | 0.177 | +0.158 (IC +0.050 a +0.251) | 0.025 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | MAE | 2.754 mm/dia | 2.268 mm/dia | -0.486 mm/dia (IC -0.794 a -0.074) | 0.015 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | detecção ≥ 1 mm % | 80.124% | 82.267% | +2.143 pontos (IC -0.302 a +4.032) | 0.489 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | alarme falso ≥ 1 mm % | 52.512% | 47.816% | -4.696 pontos (IC -7.989 a -2.641) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | ETS ≥ 1 mm | 0.252 | 0.310 | +0.058 (IC +0.025 a +0.091) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | ETS ≥ 10 mm | 0.199 | 0.260 | +0.060 (IC +0.030 a +0.123) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | ETS ≥ 20 mm | 0.138 | 0.205 | +0.067 (IC +0.016 a +0.095) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Nordeste | 74 | ETS ≥ 50 mm | 0.051 | 0.106 | +0.054 (IC +0.032 a +0.086) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | |viés| % | 9.681% | 8.877% | -0.803 pontos (IC -3.547 a +2.009) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 55 | erro do p99 % | 42.260% | 21.877% | -20.384 pontos (IC -24.020 a -16.837) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 53 | erro do Rx1day % | 25.692% | 13.144% | -12.548 pontos (IC -19.657 a -7.369) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 53 | erro do R95p % | 14.814% | 24.111% | +9.296 pontos (IC -1.547 a +14.321) | 0.783 | aviso | aviso |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | r | 0.386 | 0.422 | +0.036 (IC -0.002 a +0.083) | 0.237 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | KGE | 0.308 | 0.371 | +0.063 (IC +0.028 a +0.100) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | NSE | 0.009 | 0.012 | +0.003 (IC -0.077 a +0.084) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | MAE | 4.392 mm/dia | 4.221 mm/dia | -0.171 mm/dia (IC -0.331 a -0.002) | 0.150 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | detecção ≥ 1 mm % | 82.520% | 85.446% | +2.926 pontos (IC +0.179 a +5.174) | 0.126 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | alarme falso ≥ 1 mm % | 48.436% | 46.180% | -2.256 pontos (IC -4.239 a -1.101) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | ETS ≥ 1 mm | 0.287 | 0.308 | +0.021 (IC +0.009 a +0.055) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | ETS ≥ 10 mm | 0.180 | 0.204 | +0.024 (IC +0.007 a +0.054) | 0.044 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | ETS ≥ 20 mm | 0.121 | 0.131 | +0.011 (IC +0.001 a +0.035) | 0.092 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Centro-Oeste | 56 | ETS ≥ 50 mm | 0.021 | 0.072 | +0.051 (IC +0.028 a +0.075) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | |viés| % | 10.059% | 7.507% | -2.553 pontos (IC -4.678 a -0.917) | 0.077 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | erro do p99 % | 40.396% | 27.316% | -13.080 pontos (IC -16.327 a -10.762) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | erro do Rx1day % | 32.928% | 20.308% | -12.620 pontos (IC -17.120 a -9.993) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | erro do R95p % | 15.314% | 9.531% | -5.783 pontos (IC -11.523 a +1.911) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | r | 0.483 | 0.639 | +0.156 (IC +0.138 a +0.190) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | KGE | 0.419 | 0.572 | +0.153 (IC +0.129 a +0.192) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | NSE | 0.166 | 0.382 | +0.216 (IC +0.185 a +0.248) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | MAE | 3.629 mm/dia | 2.966 mm/dia | -0.663 mm/dia (IC -0.871 a -0.499) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | detecção ≥ 1 mm % | 80.381% | 89.366% | +8.984 pontos (IC +6.973 a +10.803) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | alarme falso ≥ 1 mm % | 44.592% | 41.404% | -3.188 pontos (IC -5.490 a -1.598) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | ETS ≥ 1 mm | 0.330 | 0.400 | +0.070 (IC +0.046 a +0.088) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | ETS ≥ 10 mm | 0.239 | 0.356 | +0.117 (IC +0.099 a +0.133) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | ETS ≥ 20 mm | 0.157 | 0.238 | +0.080 (IC +0.057 a +0.116) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sudeste | 75 | ETS ≥ 50 mm | 0.037 | 0.142 | +0.105 (IC +0.080 a +0.153) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | |viés| % | 7.634% | 6.686% | -0.948 pontos (IC -1.922 a +1.568) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | erro do p99 % | 22.833% | 16.593% | -6.240 pontos (IC -10.228 a -2.352) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | erro do Rx1day % | 13.118% | 11.131% | -1.986 pontos (IC -9.698 a +2.295) | 0.976 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | erro do R95p % | 11.210% | 19.041% | +7.831 pontos (IC +1.179 a +13.416) | 0.130 | aviso | aviso |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | r | 0.481 | 0.739 | +0.258 (IC +0.211 a +0.288) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | KGE | 0.448 | 0.675 | +0.227 (IC +0.171 a +0.261) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | NSE | 0.090 | 0.529 | +0.439 (IC +0.345 a +0.494) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | MAE | 5.149 mm/dia | 3.668 mm/dia | -1.481 mm/dia (IC -1.811 a -1.332) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | detecção ≥ 1 mm % | 75.473% | 89.973% | +14.500 pontos (IC +11.565 a +17.585) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | alarme falso ≥ 1 mm % | 45.034% | 38.959% | -6.075 pontos (IC -7.683 a -4.682) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | ETS ≥ 1 mm | 0.280 | 0.392 | +0.112 (IC +0.101 a +0.130) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | ETS ≥ 10 mm | 0.228 | 0.425 | +0.197 (IC +0.166 a +0.210) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | ETS ≥ 20 mm | 0.192 | 0.361 | +0.169 (IC +0.141 a +0.180) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | região | Sul | 50 | ETS ≥ 50 mm | 0.110 | 0.275 | +0.164 (IC +0.127 a +0.197) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | |viés| % | 15.096% | 14.536% | -0.559 pontos (IC -5.273 a +2.592) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | erro do p99 % | 32.679% | 23.409% | -9.270 pontos (IC -16.210 a -6.389) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 37 | erro do Rx1day % | 25.098% | 18.281% | -6.817 pontos (IC -12.482 a +0.851) | 0.438 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 37 | erro do R95p % | 17.230% | 15.079% | -2.150 pontos (IC -10.120 a +5.034) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | r | 0.417 | 0.522 | +0.105 (IC +0.009 a +0.222) | 0.124 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | KGE | 0.344 | 0.437 | +0.093 (IC +0.022 a +0.191) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | NSE | 0.018 | 0.154 | +0.136 (IC -0.012 a +0.376) | 0.303 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | MAE | 2.045 mm/dia | 1.772 mm/dia | -0.273 mm/dia (IC -0.486 a -0.033) | 0.032 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | detecção ≥ 1 mm % | 73.300% | 76.571% | +3.271 pontos (IC -0.447 a +7.152) | 0.489 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | alarme falso ≥ 1 mm % | 54.635% | 50.537% | -4.098 pontos (IC -8.859 a -0.413) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | ETS ≥ 1 mm | 0.294 | 0.339 | +0.045 (IC +0.017 a +0.113) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | ETS ≥ 10 mm | 0.192 | 0.261 | +0.070 (IC -0.006 a +0.183) | 0.255 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | ETS ≥ 20 mm | 0.134 | 0.198 | +0.064 (IC +0.001 a +0.140) | 0.092 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | semiárido | 38 | ETS ≥ 50 mm | 0.037 | 0.123 | +0.086 (IC +0.032 a +0.136) | 0.012 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | |viés| % | 10.675% | 9.271% | -1.405 pontos (IC -5.311 a +0.588) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | erro do p99 % | 39.426% | 27.226% | -12.200 pontos (IC -18.834 a -9.336) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | erro do Rx1day % | 16.476% | 18.576% | +2.100 pontos (IC -12.819 a +8.587) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | erro do R95p % | 20.305% | 12.872% | -7.432 pontos (IC -16.968 a +4.898) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | r | 0.459 | 0.560 | +0.101 (IC +0.083 a +0.207) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | KGE | 0.391 | 0.536 | +0.146 (IC +0.073 a +0.215) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | NSE | 0.067 | 0.258 | +0.190 (IC +0.131 a +0.314) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | MAE | 2.761 mm/dia | 2.267 mm/dia | -0.494 mm/dia (IC -0.752 a -0.170) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | detecção ≥ 1 mm % | 79.951% | 84.594% | +4.643 pontos (IC +0.190 a +7.596) | 0.245 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | alarme falso ≥ 1 mm % | 49.879% | 44.857% | -5.021 pontos (IC -8.507 a -2.849) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.290 | 0.358 | +0.068 (IC +0.030 a +0.123) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | ETS ≥ 10 mm | 0.212 | 0.320 | +0.107 (IC +0.048 a +0.173) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | ETS ≥ 20 mm | 0.144 | 0.224 | +0.080 (IC +0.045 a +0.153) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido seco | 26 | ETS ≥ 50 mm | 0.044 | 0.132 | +0.088 (IC +0.026 a +0.132) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | |viés| % | 9.371% | 7.706% | -1.664 pontos (IC -2.990 a +0.480) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 133 | erro do p99 % | 41.463% | 23.998% | -17.465 pontos (IC -19.738 a -13.981) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 130 | erro do Rx1day % | 28.745% | 17.499% | -11.245 pontos (IC -15.607 a -8.177) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 130 | erro do R95p % | 15.114% | 15.276% | +0.162 pontos (IC -4.858 a +5.169) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | r | 0.416 | 0.544 | +0.129 (IC +0.079 a +0.157) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | KGE | 0.340 | 0.477 | +0.137 (IC +0.096 a +0.160) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | NSE | 0.075 | 0.235 | +0.160 (IC +0.086 a +0.218) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | MAE | 3.961 mm/dia | 3.517 mm/dia | -0.444 mm/dia (IC -0.716 a -0.304) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | detecção ≥ 1 mm % | 81.813% | 87.033% | +5.220 pontos (IC +3.086 a +7.241) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | alarme falso ≥ 1 mm % | 47.462% | 44.219% | -3.243 pontos (IC -4.043 a -2.094) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | ETS ≥ 1 mm | 0.307 | 0.353 | +0.046 (IC +0.027 a +0.068) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | ETS ≥ 10 mm | 0.199 | 0.275 | +0.076 (IC +0.050 a +0.098) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | ETS ≥ 20 mm | 0.131 | 0.187 | +0.056 (IC +0.035 a +0.076) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | subúmido úmido | 134 | ETS ≥ 50 mm | 0.031 | 0.104 | +0.073 (IC +0.054 a +0.091) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | |viés| % | 8.103% | 7.066% | -1.037 pontos (IC -2.354 a +0.666) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | erro do p99 % | 31.482% | 20.786% | -10.697 pontos (IC -12.929 a -7.011) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | erro do Rx1day % | 22.755% | 16.552% | -6.203 pontos (IC -10.749 a -0.192) | 0.308 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | erro do R95p % | 12.587% | 17.109% | +4.522 pontos (IC +1.086 a +8.983) | 0.099 | aviso | aviso |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | r | 0.458 | 0.639 | +0.182 (IC +0.129 a +0.216) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | KGE | 0.401 | 0.557 | +0.155 (IC +0.114 a +0.195) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | NSE | 0.073 | 0.351 | +0.279 (IC +0.132 a +0.344) | 0.018 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | MAE | 5.406 mm/dia | 3.993 mm/dia | -1.413 mm/dia (IC -1.603 a -0.927) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | detecção ≥ 1 mm % | 81.545% | 89.293% | +7.749 pontos (IC +4.030 a +11.043) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | alarme falso ≥ 1 mm % | 44.398% | 40.444% | -3.954 pontos (IC -5.705 a -2.596) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | ETS ≥ 1 mm | 0.277 | 0.352 | +0.074 (IC +0.041 a +0.102) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | ETS ≥ 10 mm | 0.219 | 0.344 | +0.126 (IC +0.087 a +0.162) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | ETS ≥ 20 mm | 0.169 | 0.284 | +0.114 (IC +0.045 a +0.138) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | úmido | 86 | ETS ≥ 50 mm | 0.087 | 0.187 | +0.100 (IC +0.058 a +0.131) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | |viés| % | 15.198% | 13.572% | -1.626 pontos (IC -5.404 a +1.110) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | erro do p99 % | 34.526% | 19.231% | -15.295 pontos (IC -18.388 a -0.463) | 0.035 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 13 | erro do Rx1day % | 23.977% | 25.919% | +1.941 pontos (IC -10.958 a +9.902) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 13 | erro do R95p % | 18.022% | 26.786% | +8.764 pontos (IC -19.930 a +17.344) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | r | 0.388 | 0.428 | +0.040 (IC -0.025 a +0.245) | 0.514 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | KGE | 0.298 | 0.386 | +0.088 (IC +0.016 a +0.243) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | NSE | 0.016 | 0.021 | +0.006 (IC -0.155 a +0.366) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | MAE | 6.909 mm/dia | 6.860 mm/dia | -0.049 mm/dia (IC -1.602 a +0.181) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | detecção ≥ 1 mm % | 89.716% | 93.186% | +3.471 pontos (IC -0.607 a +5.140) | 0.300 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | alarme falso ≥ 1 mm % | 41.255% | 38.408% | -2.847 pontos (IC -6.221 a -0.441) | 0.040 | melhora | melhora |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.237 | 0.252 | +0.015 (IC -0.005 a +0.087) | 0.266 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | ETS ≥ 10 mm | 0.202 | 0.242 | +0.040 (IC -0.010 a +0.149) | 0.316 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | ETS ≥ 20 mm | 0.127 | 0.171 | +0.045 (IC -0.002 a +0.171) | 0.092 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2013–2025 | decide | clima | muito úmido | 14 | ETS ≥ 50 mm | 0.052 | 0.072 | +0.020 (IC -0.011 a +0.195) | 0.317 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | Brasil | Brasil | 178 | |viés| % | 21.092% | 18.454% | -2.638 pontos (IC -4.814 a -0.164) | 0.352 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | Brasil | Brasil | 178 | r | 0.372 | 0.440 | +0.068 (IC +0.027 a +0.132) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | Brasil | Brasil | 178 | ETS ≥ 1 mm | 0.198 | 0.246 | +0.048 (IC +0.026 a +0.077) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Norte | 24 | |viés| % | 20.370% | 19.454% | -0.916 pontos (IC -3.660 a +4.195) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Norte | 24 | r | 0.302 | 0.294 | -0.008 (IC -0.080 a +0.099) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Norte | 24 | ETS ≥ 1 mm | 0.062 | 0.101 | +0.039 (IC -0.016 a +0.047) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Nordeste | 26 | |viés| % | 32.621% | 31.440% | -1.180 pontos (IC -24.728 a +8.254) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Nordeste | 26 | r | 0.360 | 0.376 | +0.017 (IC -0.036 a +0.168) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Nordeste | 26 | ETS ≥ 1 mm | 0.203 | 0.213 | +0.010 (IC -0.029 a +0.063) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Centro-Oeste | 32 | |viés| % | 23.632% | 26.680% | +3.048 pontos (IC -7.328 a +7.790) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Centro-Oeste | 32 | r | 0.406 | 0.388 | -0.018 (IC -0.095 a +0.100) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Centro-Oeste | 32 | ETS ≥ 1 mm | 0.172 | 0.190 | +0.018 (IC -0.008 a +0.057) | 0.428 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Sudeste | 58 | |viés| % | 14.448% | 11.237% | -3.211 pontos (IC -7.733 a +2.004) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Sudeste | 58 | r | 0.427 | 0.633 | +0.206 (IC +0.119 a +0.254) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Sudeste | 58 | ETS ≥ 1 mm | 0.270 | 0.347 | +0.076 (IC +0.042 a +0.110) | 0.028 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Sul | 38 | |viés| % | 22.851% | 16.999% | -5.852 pontos (IC -12.101 a +1.304) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Sul | 38 | r | 0.300 | 0.430 | +0.130 (IC +0.039 a +0.248) | 0.016 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | região | Sul | 38 | ETS ≥ 1 mm | 0.201 | 0.283 | +0.082 (IC +0.029 a +0.146) | 0.018 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | semiárido | 15 | |viés| % | 41.081% | 25.962% | -15.119 pontos (IC -31.754 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | semiárido | 15 | r | 0.418 | 0.418 | +0.000 (IC -0.060 a +0.154) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | semiárido | 15 | ETS ≥ 1 mm | 0.339 | 0.340 | +0.001 (IC -0.044 a +0.085) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | subúmido seco | 12 | |viés| % | 20.956% | 16.663% | -4.293 pontos (IC -13.885 a +11.172) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | subúmido seco | 12 | r | 0.538 | 0.599 | +0.061 (IC -0.030 a +0.302) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | subúmido seco | 12 | ETS ≥ 1 mm | 0.270 | 0.324 | +0.054 (IC +0.000 a +0.174) | 0.290 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 78 | |viés| % | 21.382% | 20.891% | -0.490 pontos (IC -4.639 a +4.358) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 78 | r | 0.382 | 0.412 | +0.030 (IC -0.046 a +0.143) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 78 | ETS ≥ 1 mm | 0.180 | 0.222 | +0.042 (IC +0.002 a +0.066) | 0.174 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | úmido | 66 | |viés| % | 19.378% | 17.356% | -2.022 pontos (IC -5.539 a +0.820) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | úmido | 66 | r | 0.349 | 0.441 | +0.093 (IC +0.033 a +0.154) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | úmido | 66 | ETS ≥ 1 mm | 0.191 | 0.245 | +0.054 (IC +0.015 a +0.114) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | muito úmido | 7 | |viés| % | 15.782% | 14.803% | -0.979 pontos (IC -16.601 a +0.940) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | muito úmido | 7 | r | 0.227 | 0.570 | +0.343 (IC -0.027 a +0.473) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · DJF | estação (aviso) | clima | muito úmido | 7 | ETS ≥ 1 mm | 0.118 | 0.269 | +0.151 (IC +0.008 a +0.268) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | Brasil | Brasil | 192 | |viés| % | 22.114% | 19.691% | -2.423 pontos (IC -4.683 a +0.194) | 0.847 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | Brasil | Brasil | 192 | r | 0.375 | 0.498 | +0.124 (IC +0.059 a +0.169) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | Brasil | Brasil | 192 | ETS ≥ 1 mm | 0.232 | 0.282 | +0.050 (IC +0.030 a +0.073) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Norte | 22 | |viés| % | 17.382% | 13.369% | -4.014 pontos (IC -7.167 a +1.905) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Norte | 22 | r | 0.234 | 0.266 | +0.032 (IC -0.045 a +0.096) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Norte | 22 | ETS ≥ 1 mm | 0.132 | 0.138 | +0.006 (IC -0.007 a +0.054) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Nordeste | 24 | |viés| % | 25.627% | 28.587% | +2.960 pontos (IC -8.366 a +12.164) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Nordeste | 24 | r | 0.264 | 0.404 | +0.140 (IC -0.010 a +0.221) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Nordeste | 24 | ETS ≥ 1 mm | 0.186 | 0.232 | +0.046 (IC -0.018 a +0.074) | 0.852 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Centro-Oeste | 40 | |viés| % | 19.485% | 20.568% | +1.083 pontos (IC -9.515 a +2.623) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Centro-Oeste | 40 | r | 0.365 | 0.344 | -0.021 (IC -0.061 a +0.041) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Centro-Oeste | 40 | ETS ≥ 1 mm | 0.245 | 0.246 | +0.001 (IC -0.019 a +0.027) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Sudeste | 58 | |viés| % | 23.123% | 20.326% | -2.797 pontos (IC -7.340 a +0.535) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Sudeste | 58 | r | 0.387 | 0.600 | +0.214 (IC +0.120 a +0.272) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Sudeste | 58 | ETS ≥ 1 mm | 0.252 | 0.324 | +0.072 (IC +0.048 a +0.110) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Sul | 48 | |viés| % | 17.565% | 17.664% | +0.099 pontos (IC -7.125 a +2.617) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Sul | 48 | r | 0.455 | 0.708 | +0.253 (IC +0.140 a +0.345) | 0.016 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | região | Sul | 48 | ETS ≥ 1 mm | 0.256 | 0.314 | +0.058 (IC +0.042 a +0.092) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | semiárido | 15 | |viés| % | 36.117% | 37.712% | +1.595 pontos (IC -1.841 a +12.681) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | semiárido | 15 | r | 0.296 | 0.477 | +0.181 (IC -0.041 a +0.462) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | semiárido | 15 | ETS ≥ 1 mm | 0.198 | 0.238 | +0.040 (IC -0.018 a +0.053) | 0.796 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | subúmido seco | 11 | |viés| % | 33.274% | 26.057% | -7.217 pontos (IC -26.438 a +7.984) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | subúmido seco | 11 | r | 0.356 | 0.412 | +0.056 (IC -0.005 a +0.248) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | subúmido seco | 11 | ETS ≥ 1 mm | 0.223 | 0.297 | +0.074 (IC +0.025 a +0.119) | 0.014 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 80 | |viés| % | 20.615% | 19.258% | -1.356 pontos (IC -4.458 a +1.357) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 80 | r | 0.377 | 0.430 | +0.053 (IC -0.018 a +0.117) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 80 | ETS ≥ 1 mm | 0.246 | 0.285 | +0.039 (IC +0.012 a +0.063) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | úmido | 78 | |viés| % | 20.446% | 16.815% | -3.631 pontos (IC -8.144 a +0.634) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | úmido | 78 | r | 0.395 | 0.620 | +0.225 (IC +0.119 a +0.315) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | úmido | 78 | ETS ≥ 1 mm | 0.231 | 0.298 | +0.067 (IC +0.030 a +0.085) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | muito úmido | 8 | |viés| % | 19.843% | 16.926% | -2.918 pontos (IC -12.389 a +0.782) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | muito úmido | 8 | r | 0.281 | 0.596 | +0.314 (IC -0.038 a +0.480) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · MAM | estação (aviso) | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.156 | 0.168 | +0.011 (IC +0.006 a +0.146) | 0.070 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | Brasil | Brasil | 201 | |viés| % | 34.642% | 29.368% | -5.274 pontos (IC -7.370 a +0.660) | 0.840 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | Brasil | Brasil | 201 | r | 0.445 | 0.506 | +0.060 (IC +0.005 a +0.140) | 0.279 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | Brasil | Brasil | 202 | ETS ≥ 1 mm | 0.237 | 0.262 | +0.025 (IC +0.010 a +0.054) | 0.022 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Norte | 21 | |viés| % | 37.464% | 37.464% | -0.000 pontos (IC -0.360 a +14.525) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Norte | 21 | r | 0.222 | 0.232 | +0.010 (IC -0.053 a +0.097) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Norte | 20 | ETS ≥ 1 mm | 0.102 | 0.140 | +0.038 (IC -0.014 a +0.087) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Nordeste | 26 | |viés| % | 26.519% | 26.224% | -0.295 pontos (IC -20.012 a +20.927) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Nordeste | 26 | r | 0.391 | 0.456 | +0.064 (IC -0.020 a +0.219) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Nordeste | 26 | ETS ≥ 1 mm | 0.111 | 0.111 | +0.000 (IC -0.016 a +0.052) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Centro-Oeste | 45 | |viés| % | 41.766% | 41.766% | +0.000 pontos (IC -8.847 a +14.743) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Centro-Oeste | 45 | r | 0.316 | 0.482 | +0.166 (IC +0.000 a +0.270) | 0.776 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Centro-Oeste | 45 | ETS ≥ 1 mm | 0.220 | 0.258 | +0.038 (IC +0.000 a +0.088) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Sudeste | 56 | |viés| % | 35.579% | 27.032% | -8.547 pontos (IC -16.787 a -1.174) | 0.198 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Sudeste | 56 | r | 0.388 | 0.619 | +0.231 (IC +0.040 a +0.316) | 0.143 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Sudeste | 58 | ETS ≥ 1 mm | 0.258 | 0.338 | +0.076 (IC +0.008 a +0.121) | 0.216 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Sul | 53 | |viés| % | 24.939% | 24.885% | -0.054 pontos (IC -4.857 a +2.993) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Sul | 53 | r | 0.529 | 0.564 | +0.035 (IC -0.021 a +0.060) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | região | Sul | 53 | ETS ≥ 1 mm | 0.262 | 0.283 | +0.020 (IC -0.000 a +0.044) | 0.490 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | semiárido | 10 | |viés| % | 50.311% | 50.311% | -0.000 pontos (IC -0.000 a +7.920) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | semiárido | 10 | r | 0.074 | 0.141 | +0.067 (IC -0.038 a +0.395) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | semiárido | 13 | ETS ≥ 1 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.020) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | subúmido seco | 11 | |viés| % | 55.707% | 45.375% | -10.332 pontos (IC -33.165 a +5.775) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | subúmido seco | 11 | r | 0.231 | 0.505 | +0.274 (IC +0.000 a +0.360) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | subúmido seco | 11 | ETS ≥ 1 mm | 0.184 | 0.215 | +0.032 (IC -0.008 a +0.109) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 86 | |viés| % | 35.956% | 32.350% | -3.606 pontos (IC -11.364 a +0.326) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 86 | r | 0.410 | 0.549 | +0.138 (IC +0.028 a +0.249) | 0.170 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 84 | ETS ≥ 1 mm | 0.247 | 0.305 | +0.058 (IC +0.018 a +0.107) | 0.070 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | úmido | 87 | |viés| % | 26.606% | 26.606% | +0.000 pontos (IC -4.393 a +3.087) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | úmido | 87 | r | 0.497 | 0.536 | +0.039 (IC -0.028 a +0.081) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | úmido | 87 | ETS ≥ 1 mm | 0.243 | 0.259 | +0.016 (IC +0.003 a +0.044) | 0.216 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | muito úmido | 7 | |viés| % | 30.540% | 27.459% | -3.082 pontos (IC -17.245 a +9.474) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | muito úmido | 7 | r | 0.462 | 0.508 | +0.046 (IC -0.018 a +0.259) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · JJA | estação (aviso) | clima | muito úmido | 7 | ETS ≥ 1 mm | 0.144 | 0.152 | +0.008 (IC +0.000 a +0.102) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | Brasil | Brasil | 194 | |viés| % | 25.620% | 25.735% | +0.115 pontos (IC -0.000 a +0.553) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | Brasil | Brasil | 194 | r | 0.426 | 0.407 | -0.018 (IC -0.041 a +0.000) | 0.671 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | Brasil | Brasil | 196 | ETS ≥ 1 mm | 0.267 | 0.263 | -0.005 (IC -0.020 a +0.014) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Norte | 24 | |viés| % | 57.424% | 57.424% | -0.000 pontos (IC -0.000 a +1.954) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Norte | 24 | r | 0.123 | 0.079 | -0.044 (IC -0.089 a +0.000) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Norte | 25 | ETS ≥ 1 mm | 0.054 | 0.054 | +0.000 (IC +0.000 a +0.019) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Nordeste | 26 | |viés| % | 61.952% | 61.952% | +0.000 pontos (IC +0.000 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Nordeste | 26 | r | 0.362 | 0.362 | +0.000 (IC +0.000 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Nordeste | 27 | ETS ≥ 1 mm | 0.231 | 0.231 | +0.000 (IC -0.040 a +0.000) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Centro-Oeste | 44 | |viés| % | 22.862% | 22.862% | -0.000 pontos (IC -0.000 a +2.065) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Centro-Oeste | 44 | r | 0.404 | 0.372 | -0.032 (IC -0.067 a +0.014) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Centro-Oeste | 44 | ETS ≥ 1 mm | 0.193 | 0.200 | +0.007 (IC -0.017 a +0.057) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Sudeste | 54 | |viés| % | 18.860% | 18.643% | -0.217 pontos (IC -0.708 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Sudeste | 54 | r | 0.481 | 0.435 | -0.046 (IC -0.067 a +0.005) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Sudeste | 54 | ETS ≥ 1 mm | 0.300 | 0.288 | -0.012 (IC -0.035 a +0.022) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Sul | 46 | |viés| % | 16.612% | 17.744% | +1.132 pontos (IC -0.715 a +2.944) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Sul | 46 | r | 0.496 | 0.480 | -0.016 (IC -0.034 a +0.007) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | região | Sul | 46 | ETS ≥ 1 mm | 0.327 | 0.334 | +0.007 (IC -0.004 a +0.020) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | semiárido | 12 | |viés| % | 50.318% | 49.731% | -0.587 pontos (IC -1.174 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | semiárido | 12 | r | 0.339 | 0.339 | +0.000 (IC +0.000 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | semiárido | 13 | ETS ≥ 1 mm | 0.393 | 0.393 | +0.000 (IC +0.000 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | subúmido seco | 11 | |viés| % | 12.864% | 10.255% | -2.609 pontos (IC -2.830 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | subúmido seco | 11 | r | 0.536 | 0.536 | +0.000 (IC -0.038 a +0.005) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | subúmido seco | 11 | ETS ≥ 1 mm | 0.351 | 0.335 | -0.016 (IC -0.051 a +0.000) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | subúmido úmido | 83 | |viés| % | 24.072% | 24.072% | -0.000 pontos (IC -0.002 a +0.935) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | subúmido úmido | 83 | r | 0.402 | 0.387 | -0.015 (IC -0.050 a +0.002) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | subúmido úmido | 84 | ETS ≥ 1 mm | 0.252 | 0.256 | +0.003 (IC -0.010 a +0.027) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | úmido | 80 | |viés| % | 22.287% | 22.287% | +0.000 pontos (IC -0.000 a +2.010) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | úmido | 80 | r | 0.438 | 0.415 | -0.023 (IC -0.065 a +0.003) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | úmido | 80 | ETS ≥ 1 mm | 0.291 | 0.283 | -0.007 (IC -0.033 a +0.019) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | muito úmido | 8 | |viés| % | 26.923% | 26.923% | +0.000 pontos (IC -0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | muito úmido | 8 | r | 0.448 | 0.433 | -0.015 (IC -0.076 a +0.000) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 · SON | estação (aviso) | clima | muito úmido | 8 | ETS ≥ 1 mm | 0.075 | 0.096 | +0.022 (IC +0.000 a +0.058) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | |viés| % | 15.118% | 14.956% | -0.162 pontos (IC -2.700 a +0.939) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 39 | erro do p99 % | 42.834% | 30.605% | -12.229 pontos (IC -23.939 a -5.516) | 0.072 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 67 | erro do Rx1day % | 34.814% | 21.893% | -12.921 pontos (IC -17.971 a +1.455) | 0.747 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 67 | erro do R95p % | 25.152% | 25.023% | -0.129 pontos (IC -10.751 a +12.072) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | r | 0.459 | 0.509 | +0.050 (IC +0.019 a +0.072) | 0.064 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | KGE | 0.385 | 0.444 | +0.059 (IC +0.028 a +0.087) | 0.014 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | NSE | 0.095 | 0.093 | -0.002 (IC -0.044 a +0.047) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | MAE | 4.125 mm/dia | 3.825 mm/dia | -0.300 mm/dia (IC -0.425 a -0.078) | 0.030 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | detecção ≥ 1 mm % | 78.947% | 81.579% | +2.632 pontos (IC +0.769 a +4.557) | 0.055 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | alarme falso ≥ 1 mm % | 45.098% | 43.333% | -1.765 pontos (IC -3.083 a -0.571) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | ETS ≥ 1 mm | 0.287 | 0.315 | +0.028 (IC +0.014 a +0.040) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | ETS ≥ 10 mm | 0.218 | 0.254 | +0.036 (IC +0.013 a +0.062) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 197 | ETS ≥ 20 mm | 0.160 | 0.190 | +0.031 (IC +0.010 a +0.046) | 0.040 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | Brasil | Brasil | 184 | ETS ≥ 50 mm | 0.000 | 0.040 | +0.081 (IC +0.000 a +0.120) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | |viés| % | 11.763% | 9.624% | -2.140 pontos (IC -4.958 a +0.155) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 11 | erro do p99 % | 40.662% | 33.670% | -6.992 pontos (IC -16.467 a +12.933) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 11 | erro do Rx1day % | 29.153% | 25.898% | -3.255 pontos (IC -24.265 a +11.338) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 11 | erro do R95p % | 21.571% | 15.239% | -6.333 pontos (IC -19.218 a +19.553) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | r | 0.376 | 0.371 | -0.005 (IC -0.060 a +0.063) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | KGE | 0.294 | 0.328 | +0.035 (IC -0.017 a +0.073) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | NSE | -0.026 | -0.112 | -0.087 (IC -0.206 a +0.112) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | MAE | 5.705 mm/dia | 5.448 mm/dia | -0.257 mm/dia (IC -1.373 a +0.140) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | detecção ≥ 1 mm % | 85.252% | 84.812% | -0.440 pontos (IC -2.632 a +3.263) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | alarme falso ≥ 1 mm % | 43.968% | 43.406% | -0.562 pontos (IC -4.442 a +0.329) | 0.972 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | ETS ≥ 1 mm | 0.260 | 0.275 | +0.014 (IC -0.003 a +0.049) | 0.264 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | ETS ≥ 10 mm | 0.176 | 0.171 | -0.005 (IC -0.035 a +0.013) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 22 | ETS ≥ 20 mm | 0.101 | 0.123 | +0.022 (IC -0.007 a +0.069) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Norte | 21 | ETS ≥ 50 mm | -0.002 | -0.002 | +0.000 (IC -0.002 a +0.081) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | |viés| % | 23.421% | 21.803% | -1.619 pontos (IC -3.173 a +5.972) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 5 | erro do p99 % | 42.845% | 32.018% | -10.827 pontos (IC -35.166 a -9.317) | 0.010 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 4 | erro do Rx1day % | 43.078% | 24.365% | -18.713 pontos (IC -32.462 a +11.474) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 4 | erro do R95p % | 26.363% | 38.169% | +11.805 pontos (IC -15.312 a +12.072) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | r | 0.372 | 0.476 | +0.104 (IC -0.021 a +0.195) | 0.720 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | KGE | 0.297 | 0.376 | +0.079 (IC -0.024 a +0.131) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | NSE | 0.040 | 0.111 | +0.071 (IC -0.053 a +0.252) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | MAE | 2.757 mm/dia | 2.780 mm/dia | +0.023 mm/dia (IC -0.418 a +0.059) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | detecção ≥ 1 mm % | 77.500% | 77.500% | +0.000 pontos (IC -3.810 a +6.875) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | alarme falso ≥ 1 mm % | 47.345% | 45.238% | -2.107 pontos (IC -3.207 a +0.000) | 0.945 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | ETS ≥ 1 mm | 0.264 | 0.263 | -0.001 (IC -0.045 a +0.030) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | ETS ≥ 10 mm | 0.110 | 0.215 | +0.104 (IC -0.013 a +0.145) | 0.693 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 25 | ETS ≥ 20 mm | 0.081 | 0.115 | +0.034 (IC -0.038 a +0.118) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Nordeste | 21 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.196) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | |viés| % | 18.446% | 18.607% | +0.161 pontos (IC -0.892 a +5.972) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 2 | erro do p99 % | 56.987% | 40.194% | -16.793 pontos (IC -24.169 a -9.417) | 0.010 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 14 | erro do Rx1day % | 36.727% | 36.032% | -0.695 pontos (IC -17.393 a +10.514) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 14 | erro do R95p % | 29.567% | 38.609% | +9.042 pontos (IC -13.812 a +40.888) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | r | 0.437 | 0.411 | -0.026 (IC -0.045 a +0.013) | 0.725 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | KGE | 0.354 | 0.360 | +0.007 (IC -0.016 a +0.044) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | NSE | 0.108 | 0.033 | -0.075 (IC -0.130 a -0.015) | 0.220 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | MAE | 3.677 mm/dia | 3.720 mm/dia | +0.043 mm/dia (IC -0.041 a +0.162) | 0.756 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | detecção ≥ 1 mm % | 74.842% | 75.000% | +0.158 pontos (IC -1.965 a +2.778) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | alarme falso ≥ 1 mm % | 46.165% | 46.367% | +0.202 pontos (IC -3.500 a +0.598) | 0.972 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | ETS ≥ 1 mm | 0.298 | 0.307 | +0.009 (IC -0.013 a +0.025) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | ETS ≥ 10 mm | 0.201 | 0.209 | +0.008 (IC -0.013 a +0.038) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 44 | ETS ≥ 20 mm | 0.118 | 0.117 | -0.001 (IC -0.027 a +0.023) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Centro-Oeste | 38 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.002 a +0.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | |viés| % | 14.243% | 10.275% | -3.968 pontos (IC -6.554 a -1.441) | 0.044 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 16 | erro do p99 % | 43.927% | 18.817% | -25.110 pontos (IC -37.010 a -5.018) | 0.105 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 30 | erro do Rx1day % | 31.076% | 18.515% | -12.561 pontos (IC -21.340 a -1.009) | 0.420 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 30 | erro do R95p % | 21.790% | 17.460% | -4.331 pontos (IC -19.293 a +7.726) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | r | 0.503 | 0.639 | +0.136 (IC +0.076 a +0.161) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | KGE | 0.440 | 0.564 | +0.125 (IC +0.075 a +0.178) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | NSE | 0.188 | 0.323 | +0.135 (IC +0.025 a +0.229) | 0.066 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | MAE | 3.942 mm/dia | 3.497 mm/dia | -0.445 mm/dia (IC -0.732 a -0.299) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | detecção ≥ 1 mm % | 81.881% | 85.000% | +3.119 pontos (IC +0.652 a +6.042) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | alarme falso ≥ 1 mm % | 42.192% | 38.587% | -3.605 pontos (IC -5.673 a -2.095) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | ETS ≥ 1 mm | 0.339 | 0.401 | +0.062 (IC +0.035 a +0.076) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | ETS ≥ 10 mm | 0.264 | 0.325 | +0.061 (IC +0.034 a +0.107) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 58 | ETS ≥ 20 mm | 0.173 | 0.252 | +0.079 (IC +0.046 a +0.104) | 0.022 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sudeste | 56 | ETS ≥ 50 mm | 0.000 | 0.162 | +0.162 (IC +0.000 a +0.246) | 0.792 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | |viés| % | 11.575% | 15.204% | +3.629 pontos (IC -0.187 a +5.826) | 0.640 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 5 | erro do p99 % | 7.165% | 25.608% | +18.443 pontos (IC -12.849 a +19.238) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 8 | erro do Rx1day % | 35.461% | 39.693% | +4.232 pontos (IC -30.658 a +20.166) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 8 | erro do R95p % | 29.954% | 31.313% | +1.359 pontos (IC -12.936 a +24.816) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | r | 0.477 | 0.542 | +0.065 (IC +0.033 a +0.102) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | KGE | 0.407 | 0.476 | +0.070 (IC +0.032 a +0.087) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | NSE | 0.018 | 0.050 | +0.032 (IC -0.039 a +0.112) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | MAE | 4.835 mm/dia | 4.646 mm/dia | -0.189 mm/dia (IC -0.589 a -0.010) | 0.351 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | detecção ≥ 1 mm % | 75.000% | 78.804% | +3.804 pontos (IC +1.068 a +6.324) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | alarme falso ≥ 1 mm % | 46.543% | 44.011% | -2.532 pontos (IC -4.444 a -0.952) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | ETS ≥ 1 mm | 0.265 | 0.309 | +0.044 (IC +0.024 a +0.063) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | ETS ≥ 10 mm | 0.230 | 0.305 | +0.075 (IC +0.042 a +0.091) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | ETS ≥ 20 mm | 0.213 | 0.245 | +0.032 (IC -0.005 a +0.073) | 0.936 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | região | Sul | 48 | ETS ≥ 50 mm | 0.000 | 0.125 | +0.125 (IC +0.000 a +0.176) | 0.792 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | |viés| % | 23.515% | 21.920% | -1.596 pontos (IC -7.945 a +0.692) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | r | 0.355 | 0.540 | +0.185 (IC -0.021 a +0.246) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | KGE | 0.241 | 0.314 | +0.073 (IC -0.025 a +0.150) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | NSE | 0.062 | 0.189 | +0.127 (IC -0.251 a +0.612) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | MAE | 2.007 mm/dia | 1.738 mm/dia | -0.269 mm/dia (IC -0.503 a +0.022) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | detecção ≥ 1 mm % | 72.049% | 73.208% | +1.159 pontos (IC -2.083 a +11.875) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | alarme falso ≥ 1 mm % | 47.971% | 44.987% | -2.983 pontos (IC -5.263 a +2.579) | 0.945 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | ETS ≥ 1 mm | 0.329 | 0.329 | +0.000 (IC -0.026 a +0.060) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | ETS ≥ 10 mm | 0.110 | 0.198 | +0.088 (IC +0.000 a +0.166) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 14 | ETS ≥ 20 mm | 0.052 | 0.273 | +0.221 (IC +0.000 a +0.306) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | semiárido | 12 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.195) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | |viés| % | 18.118% | 15.986% | -2.132 pontos (IC -8.068 a +4.758) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 1 | erro do p99 % | 58.255% | 47.282% | -10.973 pontos (IC -10.973 a -10.973) | 0.010 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 4 | erro do Rx1day % | 39.330% | 37.220% | -2.110 pontos (IC -17.005 a +27.655) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 4 | erro do R95p % | 29.906% | 44.225% | +14.319 pontos (IC -30.069 a +27.474) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | r | 0.503 | 0.533 | +0.031 (IC +0.006 a +0.193) | 0.322 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | KGE | 0.355 | 0.518 | +0.163 (IC +0.010 a +0.252) | 0.186 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | NSE | 0.156 | 0.216 | +0.060 (IC -0.035 a +0.285) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | MAE | 2.635 mm/dia | 2.481 mm/dia | -0.154 mm/dia (IC -0.688 a +0.058) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | detecção ≥ 1 mm % | 77.500% | 77.500% | +0.000 pontos (IC -3.810 a +7.229) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | alarme falso ≥ 1 mm % | 46.575% | 42.353% | -4.222 pontos (IC -8.484 a -0.216) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | ETS ≥ 1 mm | 0.338 | 0.409 | +0.071 (IC +0.005 a +0.097) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | ETS ≥ 10 mm | 0.259 | 0.292 | +0.034 (IC -0.019 a +0.186) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | ETS ≥ 20 mm | 0.144 | 0.165 | +0.021 (IC +0.000 a +0.104) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido seco | 11 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +1.000) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | |viés| % | 16.502% | 15.034% | -1.468 pontos (IC -4.336 a +1.314) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 8 | erro do p99 % | 44.357% | 25.457% | -18.901 pontos (IC -35.712 a -5.724) | 0.070 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 31 | erro do Rx1day % | 29.482% | 19.932% | -9.550 pontos (IC -19.539 a +2.171) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 31 | erro do R95p % | 22.473% | 25.023% | +2.550 pontos (IC -17.442 a +14.777) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | r | 0.463 | 0.477 | +0.013 (IC -0.028 a +0.065) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | KGE | 0.388 | 0.431 | +0.043 (IC -0.005 a +0.093) | 0.545 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | NSE | 0.171 | 0.119 | -0.052 (IC -0.094 a +0.001) | 0.513 | aviso | aviso |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | MAE | 3.747 mm/dia | 3.583 mm/dia | -0.165 mm/dia (IC -0.372 a +0.020) | 0.518 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | detecção ≥ 1 mm % | 79.336% | 80.090% | +0.754 pontos (IC -1.039 a +3.625) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | alarme falso ≥ 1 mm % | 44.817% | 43.406% | -1.411 pontos (IC -3.540 a +0.334) | 0.972 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | ETS ≥ 1 mm | 0.323 | 0.340 | +0.017 (IC +0.000 a +0.037) | 0.230 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | ETS ≥ 10 mm | 0.221 | 0.228 | +0.007 (IC -0.005 a +0.038) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 84 | ETS ≥ 20 mm | 0.140 | 0.153 | +0.013 (IC -0.008 a +0.043) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | subúmido úmido | 74 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.051 (IC +0.000 a +0.162) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | |viés| % | 11.099% | 12.836% | +1.737 pontos (IC -1.687 a +3.804) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 24 | erro do p99 % | 42.409% | 29.026% | -13.383 pontos (IC -25.202 a -1.084) | 0.192 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 28 | erro do Rx1day % | 38.246% | 30.739% | -7.507 pontos (IC -24.266 a +13.654) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 28 | erro do R95p % | 27.522% | 26.462% | -1.059 pontos (IC -14.432 a +17.044) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | r | 0.459 | 0.514 | +0.055 (IC +0.027 a +0.082) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | KGE | 0.389 | 0.444 | +0.055 (IC +0.033 a +0.085) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | NSE | 0.017 | 0.049 | +0.031 (IC -0.054 a +0.090) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | MAE | 4.834 mm/dia | 4.462 mm/dia | -0.372 mm/dia (IC -0.504 a -0.019) | 0.351 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | detecção ≥ 1 mm % | 78.409% | 82.143% | +3.734 pontos (IC +1.104 a +6.316) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | alarme falso ≥ 1 mm % | 45.455% | 43.529% | -1.925 pontos (IC -3.678 a -0.669) | 0.014 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | ETS ≥ 1 mm | 0.266 | 0.303 | +0.037 (IC +0.018 a +0.052) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | ETS ≥ 10 mm | 0.218 | 0.289 | +0.071 (IC +0.030 a +0.085) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 81 | ETS ≥ 20 mm | 0.184 | 0.211 | +0.027 (IC +0.007 a +0.052) | 0.180 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | úmido | 80 | ETS ≥ 50 mm | 0.000 | 0.086 | +0.086 (IC +0.000 a +0.125) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | |viés| % | 13.753% | 13.092% | -0.660 pontos (IC -11.491 a +2.318) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 6 | erro do p99 % | 24.062% | 28.582% | +4.520 pontos (IC -13.317 a +21.072) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 4 | erro do Rx1day % | 38.007% | 25.701% | -12.306 pontos (IC -38.023 a +10.354) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 4 | erro do R95p % | 23.382% | 17.108% | -6.274 pontos (IC -28.613 a +2.387) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | r | 0.383 | 0.491 | +0.108 (IC -0.028 a +0.378) | 0.852 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | KGE | 0.334 | 0.473 | +0.139 (IC +0.002 a +0.338) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | NSE | -0.004 | 0.145 | +0.149 (IC -0.284 a +0.583) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | MAE | 7.561 mm/dia | 7.330 mm/dia | -0.231 mm/dia (IC -2.701 a +0.257) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | detecção ≥ 1 mm % | 90.411% | 94.483% | +4.072 pontos (IC -0.685 a +6.569) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | alarme falso ≥ 1 mm % | 41.071% | 35.377% | -5.694 pontos (IC -6.728 a +0.114) | 0.498 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | ETS ≥ 1 mm | 0.263 | 0.288 | +0.025 (IC +0.010 a +0.115) | 0.011 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | ETS ≥ 10 mm | 0.206 | 0.255 | +0.048 (IC -0.035 a +0.233) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | ETS ≥ 20 mm | 0.166 | 0.169 | +0.002 (IC -0.009 a +0.254) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2026 | decide | clima | muito úmido | 7 | ETS ≥ 50 mm | 0.000 | 0.120 | +0.120 (IC -0.010 a +0.267) | 1.000 | pequeno | pequeno |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | Brasil | Brasil | 298 | |viés| % | 8.879% | 8.779% | -0.100 pontos (IC -1.397 a +0.807) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | Brasil | Brasil | 298 | r | 0.356 | 0.530 | +0.175 (IC +0.132 a +0.200) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | Brasil | Brasil | 298 | ETS ≥ 1 mm | 0.184 | 0.239 | +0.054 (IC +0.041 a +0.064) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Norte | 43 | |viés| % | 7.718% | 7.726% | +0.008 pontos (IC -0.599 a +1.093) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Norte | 43 | r | 0.276 | 0.278 | +0.002 (IC -0.016 a +0.044) | 0.673 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.093 | 0.100 | +0.007 (IC -0.006 a +0.020) | 0.289 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Nordeste | 74 | |viés| % | 15.177% | 12.834% | -2.343 pontos (IC -4.482 a -0.638) | 0.100 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Nordeste | 74 | r | 0.389 | 0.537 | +0.148 (IC +0.084 a +0.211) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.193 | 0.243 | +0.050 (IC +0.026 a +0.081) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Centro-Oeste | 56 | |viés| % | 9.711% | 9.274% | -0.437 pontos (IC -2.479 a +2.533) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Centro-Oeste | 56 | r | 0.296 | 0.362 | +0.066 (IC +0.018 a +0.107) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Centro-Oeste | 56 | ETS ≥ 1 mm | 0.141 | 0.169 | +0.028 (IC +0.005 a +0.055) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Sudeste | 75 | |viés| % | 7.259% | 5.415% | -1.843 pontos (IC -2.466 a +0.161) | 0.756 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Sudeste | 75 | r | 0.428 | 0.598 | +0.169 (IC +0.141 a +0.209) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.242 | 0.286 | +0.043 (IC +0.019 a +0.092) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Sul | 50 | |viés| % | 7.704% | 7.389% | -0.314 pontos (IC -1.703 a +2.096) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Sul | 50 | r | 0.379 | 0.648 | +0.268 (IC +0.232 a +0.296) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | região | Sul | 50 | ETS ≥ 1 mm | 0.206 | 0.290 | +0.083 (IC +0.066 a +0.116) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | semiárido | 38 | |viés| % | 13.406% | 12.675% | -0.731 pontos (IC -1.884 a +3.181) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | semiárido | 38 | r | 0.406 | 0.524 | +0.118 (IC +0.027 a +0.240) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.250 | 0.302 | +0.051 (IC +0.007 a +0.095) | 0.012 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 15.200% | 10.610% | -4.590 pontos (IC -6.756 a -1.199) | 0.033 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | subúmido seco | 26 | r | 0.431 | 0.585 | +0.153 (IC +0.112 a +0.239) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.217 | 0.280 | +0.063 (IC +0.023 a +0.122) | 0.021 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | subúmido úmido | 134 | |viés| % | 7.937% | 7.111% | -0.826 pontos (IC -2.214 a +0.724) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | subúmido úmido | 134 | r | 0.345 | 0.489 | +0.144 (IC +0.099 a +0.186) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | subúmido úmido | 134 | ETS ≥ 1 mm | 0.170 | 0.220 | +0.051 (IC +0.028 a +0.063) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | úmido | 86 | |viés| % | 7.888% | 8.014% | +0.126 pontos (IC -1.195 a +1.261) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | úmido | 86 | r | 0.356 | 0.556 | +0.201 (IC +0.148 a +0.247) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | úmido | 86 | ETS ≥ 1 mm | 0.185 | 0.249 | +0.064 (IC +0.037 a +0.081) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | muito úmido | 14 | |viés| % | 12.606% | 11.600% | -1.007 pontos (IC -4.738 a +2.136) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | muito úmido | 14 | r | 0.308 | 0.433 | +0.125 (IC -0.012 a +0.312) | 0.214 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · DJF | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.142 | 0.155 | +0.014 (IC +0.004 a +0.069) | 0.052 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | Brasil | Brasil | 312 | |viés| % | 11.798% | 10.089% | -1.708 pontos (IC -3.123 a -0.660) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | Brasil | Brasil | 312 | r | 0.392 | 0.533 | +0.141 (IC +0.105 a +0.182) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | Brasil | Brasil | 312 | ETS ≥ 1 mm | 0.249 | 0.298 | +0.049 (IC +0.036 a +0.070) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Norte | 43 | |viés| % | 7.571% | 7.355% | -0.217 pontos (IC -2.313 a +1.528) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Norte | 43 | r | 0.269 | 0.287 | +0.018 (IC -0.002 a +0.071) | 0.150 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.097 | 0.105 | +0.009 (IC -0.006 a +0.037) | 0.412 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Nordeste | 74 | |viés| % | 13.394% | 11.355% | -2.039 pontos (IC -6.956 a +0.585) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Nordeste | 74 | r | 0.345 | 0.469 | +0.123 (IC +0.078 a +0.213) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.183 | 0.240 | +0.057 (IC +0.034 a +0.081) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Centro-Oeste | 65 | |viés| % | 15.673% | 14.507% | -1.165 pontos (IC -4.574 a +0.950) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Centro-Oeste | 65 | r | 0.364 | 0.416 | +0.052 (IC +0.001 a +0.083) | 0.150 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Centro-Oeste | 65 | ETS ≥ 1 mm | 0.244 | 0.265 | +0.021 (IC +0.005 a +0.046) | 0.048 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Sudeste | 75 | |viés| % | 9.870% | 8.351% | -1.519 pontos (IC -3.368 a -0.132) | 0.315 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Sudeste | 75 | r | 0.420 | 0.618 | +0.198 (IC +0.168 a +0.233) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.285 | 0.369 | +0.083 (IC +0.061 a +0.102) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Sul | 55 | |viés| % | 10.535% | 9.564% | -0.971 pontos (IC -4.292 a +1.077) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Sul | 55 | r | 0.469 | 0.726 | +0.257 (IC +0.223 a +0.292) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | região | Sul | 55 | ETS ≥ 1 mm | 0.272 | 0.380 | +0.109 (IC +0.098 a +0.123) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | semiárido | 38 | |viés| % | 12.406% | 10.199% | -2.207 pontos (IC -8.482 a +1.524) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | semiárido | 38 | r | 0.350 | 0.445 | +0.095 (IC +0.032 a +0.262) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.212 | 0.266 | +0.055 (IC +0.017 a +0.106) | 0.016 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 9.866% | 10.424% | +0.558 pontos (IC -5.311 a +4.776) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | subúmido seco | 26 | r | 0.403 | 0.559 | +0.156 (IC +0.065 a +0.245) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.220 | 0.298 | +0.078 (IC +0.033 a +0.111) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | subúmido úmido | 141 | |viés| % | 12.622% | 10.212% | -2.410 pontos (IC -3.872 a -0.459) | 0.060 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | subúmido úmido | 141 | r | 0.385 | 0.515 | +0.130 (IC +0.082 a +0.168) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | subúmido úmido | 141 | ETS ≥ 1 mm | 0.260 | 0.299 | +0.039 (IC +0.022 a +0.067) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | úmido | 93 | |viés| % | 10.117% | 8.874% | -1.243 pontos (IC -3.334 a +0.845) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | úmido | 93 | r | 0.426 | 0.603 | +0.177 (IC +0.121 a +0.246) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | úmido | 93 | ETS ≥ 1 mm | 0.258 | 0.335 | +0.077 (IC +0.033 a +0.114) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | muito úmido | 14 | |viés| % | 15.061% | 11.074% | -3.987 pontos (IC -9.860 a +1.607) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | muito úmido | 14 | r | 0.272 | 0.351 | +0.079 (IC -0.010 a +0.342) | 0.150 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · MAM | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.069 | 0.089 | +0.021 (IC -0.001 a +0.096) | 0.412 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | Brasil | Brasil | 317 | |viés| % | 18.040% | 16.137% | -1.903 pontos (IC -4.053 a -0.636) | 0.066 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | Brasil | Brasil | 317 | r | 0.436 | 0.605 | +0.169 (IC +0.127 a +0.201) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | Brasil | Brasil | 317 | ETS ≥ 1 mm | 0.234 | 0.297 | +0.063 (IC +0.041 a +0.091) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Norte | 44 | |viés| % | 18.776% | 19.914% | +1.138 pontos (IC -1.644 a +3.614) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Norte | 44 | r | 0.262 | 0.266 | +0.004 (IC -0.011 a +0.062) | 0.954 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Norte | 44 | ETS ≥ 1 mm | 0.151 | 0.162 | +0.011 (IC -0.004 a +0.029) | 0.183 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Nordeste | 74 | |viés| % | 17.560% | 17.071% | -0.489 pontos (IC -4.795 a +3.526) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Nordeste | 74 | r | 0.321 | 0.421 | +0.101 (IC +0.048 a +0.270) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.152 | 0.209 | +0.057 (IC +0.035 a +0.087) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Centro-Oeste | 70 | |viés| % | 27.595% | 23.043% | -4.552 pontos (IC -16.299 a -0.285) | 0.140 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Centro-Oeste | 70 | r | 0.444 | 0.546 | +0.102 (IC +0.020 a +0.158) | 0.030 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Centro-Oeste | 70 | ETS ≥ 1 mm | 0.237 | 0.278 | +0.041 (IC +0.010 a +0.063) | 0.012 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Sudeste | 76 | |viés| % | 17.601% | 14.208% | -3.393 pontos (IC -7.067 a -1.029) | 0.140 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Sudeste | 76 | r | 0.501 | 0.733 | +0.232 (IC +0.192 a +0.268) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Sudeste | 76 | ETS ≥ 1 mm | 0.299 | 0.413 | +0.114 (IC +0.087 a +0.137) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Sul | 53 | |viés| % | 10.924% | 9.218% | -1.706 pontos (IC -5.311 a -0.268) | 0.216 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Sul | 53 | r | 0.561 | 0.769 | +0.208 (IC +0.184 a +0.226) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | região | Sul | 53 | ETS ≥ 1 mm | 0.330 | 0.467 | +0.137 (IC +0.107 a +0.147) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | semiárido | 38 | |viés| % | 23.695% | 22.891% | -0.803 pontos (IC -11.175 a +3.472) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | semiárido | 38 | r | 0.259 | 0.375 | +0.116 (IC +0.027 a +0.268) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.141 | 0.199 | +0.058 (IC +0.020 a +0.093) | 0.012 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 27.099% | 30.251% | +3.152 pontos (IC -3.863 a +6.562) | 1.000 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | subúmido seco | 26 | r | 0.356 | 0.503 | +0.147 (IC +0.065 a +0.277) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.177 | 0.271 | +0.094 (IC +0.037 a +0.155) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | subúmido úmido | 142 | |viés| % | 17.857% | 14.831% | -3.026 pontos (IC -6.323 a -0.320) | 0.216 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | subúmido úmido | 142 | r | 0.475 | 0.617 | +0.142 (IC +0.104 a +0.195) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | subúmido úmido | 142 | ETS ≥ 1 mm | 0.258 | 0.325 | +0.067 (IC +0.035 a +0.104) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | úmido | 96 | |viés| % | 15.658% | 12.748% | -2.910 pontos (IC -5.724 a -0.196) | 0.246 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | úmido | 96 | r | 0.501 | 0.675 | +0.174 (IC +0.088 a +0.229) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | úmido | 96 | ETS ≥ 1 mm | 0.291 | 0.371 | +0.080 (IC +0.025 a +0.122) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | muito úmido | 15 | |viés| % | 17.048% | 19.124% | +2.076 pontos (IC -9.475 a +5.278) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | muito úmido | 15 | r | 0.372 | 0.399 | +0.027 (IC -0.039 a +0.300) | 0.954 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · JJA | estação (aviso) | clima | muito úmido | 15 | ETS ≥ 1 mm | 0.141 | 0.152 | +0.011 (IC -0.004 a +0.116) | 0.168 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | Brasil | Brasil | 306 | |viés| % | 11.162% | 9.605% | -1.557 pontos (IC -2.338 a -0.333) | 0.117 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | Brasil | Brasil | 306 | r | 0.442 | 0.598 | +0.156 (IC +0.126 a +0.187) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | Brasil | Brasil | 306 | ETS ≥ 1 mm | 0.260 | 0.326 | +0.066 (IC +0.050 a +0.078) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Norte | 43 | |viés| % | 15.142% | 13.644% | -1.498 pontos (IC -2.381 a +0.653) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Norte | 43 | r | 0.276 | 0.274 | -0.001 (IC -0.021 a +0.062) | 0.812 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Norte | 43 | ETS ≥ 1 mm | 0.141 | 0.155 | +0.014 (IC -0.000 a +0.033) | 0.177 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Nordeste | 74 | |viés| % | 11.755% | 12.686% | +0.931 pontos (IC -1.803 a +3.402) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Nordeste | 74 | r | 0.442 | 0.574 | +0.132 (IC +0.061 a +0.184) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Nordeste | 74 | ETS ≥ 1 mm | 0.238 | 0.302 | +0.064 (IC +0.033 a +0.102) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Centro-Oeste | 57 | |viés| % | 14.564% | 12.864% | -1.700 pontos (IC -5.391 a +0.245) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Centro-Oeste | 57 | r | 0.368 | 0.425 | +0.057 (IC +0.018 a +0.125) | 0.048 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Centro-Oeste | 57 | ETS ≥ 1 mm | 0.232 | 0.268 | +0.036 (IC +0.007 a +0.057) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Sudeste | 75 | |viés| % | 10.766% | 7.139% | -3.627 pontos (IC -4.632 a -1.563) | 0.080 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Sudeste | 75 | r | 0.473 | 0.674 | +0.201 (IC +0.163 a +0.224) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Sudeste | 75 | ETS ≥ 1 mm | 0.302 | 0.369 | +0.067 (IC +0.046 a +0.098) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Sul | 57 | |viés| % | 8.435% | 7.826% | -0.609 pontos (IC -1.667 a +0.843) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Sul | 57 | r | 0.512 | 0.734 | +0.222 (IC +0.176 a +0.266) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | região | Sul | 57 | ETS ≥ 1 mm | 0.276 | 0.391 | +0.116 (IC +0.084 a +0.126) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | semiárido | 38 | |viés| % | 14.255% | 13.056% | -1.200 pontos (IC -3.646 a +1.229) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | semiárido | 38 | r | 0.465 | 0.580 | +0.114 (IC -0.011 a +0.239) | 0.282 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | semiárido | 38 | ETS ≥ 1 mm | 0.273 | 0.331 | +0.059 (IC -0.001 a +0.163) | 0.177 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | subúmido seco | 26 | |viés| % | 8.623% | 7.830% | -0.794 pontos (IC -3.715 a +2.529) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | subúmido seco | 26 | r | 0.452 | 0.659 | +0.207 (IC +0.126 a +0.247) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.293 | 0.377 | +0.083 (IC +0.042 a +0.118) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | subúmido úmido | 135 | |viés| % | 11.594% | 9.250% | -2.344 pontos (IC -4.060 a -0.982) | 0.022 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | subúmido úmido | 135 | r | 0.421 | 0.565 | +0.143 (IC +0.099 a +0.169) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | subúmido úmido | 135 | ETS ≥ 1 mm | 0.255 | 0.311 | +0.057 (IC +0.038 a +0.071) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | úmido | 93 | |viés| % | 9.996% | 9.220% | -0.776 pontos (IC -1.752 a +0.764) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | úmido | 93 | r | 0.474 | 0.668 | +0.194 (IC +0.146 a +0.224) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | úmido | 93 | ETS ≥ 1 mm | 0.269 | 0.346 | +0.078 (IC +0.055 a +0.096) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | muito úmido | 14 | |viés| % | 21.740% | 21.829% | +0.088 pontos (IC -7.203 a +0.412) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | muito úmido | 14 | r | 0.448 | 0.475 | +0.027 (IC -0.021 a +0.279) | 0.644 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 · SON | estação (aviso) | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.170 | 0.167 | -0.003 (IC -0.019 a +0.092) | 0.687 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | |viés| % | 9.703% | 8.166% | -1.537 pontos (IC -2.315 a -0.700) | 0.044 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 305 | erro do p99 % | 37.730% | 22.992% | -14.739 pontos (IC -16.589 a -12.500) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 296 | erro do Rx1day % | 25.325% | 15.475% | -9.850 pontos (IC -11.914 a -6.645) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 296 | erro do R95p % | 14.620% | 15.728% | +1.109 pontos (IC -1.643 a +3.870) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | r | 0.433 | 0.579 | +0.147 (IC +0.108 a +0.173) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | KGE | 0.360 | 0.506 | +0.146 (IC +0.117 a +0.170) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | NSE | 0.064 | 0.272 | +0.208 (IC +0.121 a +0.252) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | MAE | 4.222 mm/dia | 3.444 mm/dia | -0.778 mm/dia (IC -0.963 a -0.631) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | detecção ≥ 1 mm % | 81.253% | 87.329% | +6.076 pontos (IC +4.387 a +7.365) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | alarme falso ≥ 1 mm % | 47.194% | 43.659% | -3.535 pontos (IC -4.472 a -2.711) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | ETS ≥ 1 mm | 0.287 | 0.347 | +0.059 (IC +0.046 a +0.075) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | ETS ≥ 10 mm | 0.206 | 0.300 | +0.094 (IC +0.061 a +0.121) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | ETS ≥ 20 mm | 0.139 | 0.209 | +0.070 (IC +0.055 a +0.094) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | Brasil | Brasil | 301 | ETS ≥ 50 mm | 0.045 | 0.127 | +0.082 (IC +0.062 a +0.106) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | |viés| % | 8.430% | 7.899% | -0.531 pontos (IC -2.231 a +0.257) | 0.908 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 44 | erro do p99 % | 41.614% | 23.984% | -17.630 pontos (IC -21.335 a -9.926) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 42 | erro do Rx1day % | 25.579% | 18.826% | -6.753 pontos (IC -12.102 a +1.909) | 0.376 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 42 | erro do R95p % | 17.849% | 16.075% | -1.774 pontos (IC -9.568 a +5.851) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | r | 0.352 | 0.351 | -0.001 (IC -0.019 a +0.042) | 0.961 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | KGE | 0.278 | 0.316 | +0.038 (IC +0.015 a +0.079) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | NSE | -0.013 | -0.085 | -0.072 (IC -0.127 a -0.009) | 0.156 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | MAE | 6.421 mm/dia | 6.126 mm/dia | -0.295 mm/dia (IC -0.844 a +0.208) | 0.744 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | detecção ≥ 1 mm % | 86.578% | 86.398% | -0.180 pontos (IC -1.466 a +0.878) | 0.614 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | alarme falso ≥ 1 mm % | 45.111% | 43.907% | -1.205 pontos (IC -2.029 a -0.101) | 0.076 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | ETS ≥ 1 mm | 0.240 | 0.255 | +0.015 (IC -0.001 a +0.031) | 0.126 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | ETS ≥ 10 mm | 0.155 | 0.161 | +0.006 (IC -0.013 a +0.032) | 0.723 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | ETS ≥ 20 mm | 0.089 | 0.103 | +0.014 (IC +0.003 a +0.048) | 0.036 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Norte | 43 | ETS ≥ 50 mm | 0.034 | 0.050 | +0.016 (IC +0.004 a +0.041) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | |viés| % | 13.305% | 10.104% | -3.202 pontos (IC -5.545 a -0.012) | 0.308 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | erro do p99 % | 35.400% | 24.287% | -11.113 pontos (IC -13.796 a -8.923) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 72 | erro do Rx1day % | 17.583% | 15.554% | -2.029 pontos (IC -5.308 a +1.537) | 0.900 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 72 | erro do R95p % | 15.174% | 14.117% | -1.057 pontos (IC -8.382 a +3.240) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | r | 0.421 | 0.536 | +0.115 (IC +0.063 a +0.181) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | KGE | 0.331 | 0.465 | +0.134 (IC +0.070 a +0.174) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | NSE | -0.015 | 0.189 | +0.204 (IC +0.086 a +0.313) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | MAE | 2.813 mm/dia | 2.361 mm/dia | -0.452 mm/dia (IC -0.855 a -0.143) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | detecção ≥ 1 mm % | 80.604% | 82.528% | +1.925 pontos (IC -0.466 a +4.721) | 0.522 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | alarme falso ≥ 1 mm % | 53.371% | 47.618% | -5.753 pontos (IC -7.100 a -2.816) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | ETS ≥ 1 mm | 0.256 | 0.313 | +0.057 (IC +0.031 a +0.087) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | ETS ≥ 10 mm | 0.196 | 0.256 | +0.060 (IC +0.033 a +0.122) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | ETS ≥ 20 mm | 0.131 | 0.196 | +0.065 (IC +0.027 a +0.110) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Nordeste | 74 | ETS ≥ 50 mm | 0.048 | 0.108 | +0.060 (IC +0.030 a +0.107) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | |viés| % | 11.502% | 9.510% | -1.992 pontos (IC -4.685 a -0.311) | 0.184 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | erro do p99 % | 42.661% | 21.058% | -21.603 pontos (IC -25.016 a -16.459) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 55 | erro do Rx1day % | 28.909% | 13.419% | -15.491 pontos (IC -20.393 a -8.319) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 55 | erro do R95p % | 14.931% | 28.639% | +13.708 pontos (IC -0.845 a +19.432) | 0.424 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | r | 0.394 | 0.433 | +0.040 (IC -0.007 a +0.080) | 0.279 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | KGE | 0.313 | 0.381 | +0.069 (IC +0.031 a +0.114) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | NSE | 0.012 | 0.029 | +0.018 (IC -0.100 a +0.103) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | MAE | 4.401 mm/dia | 4.161 mm/dia | -0.240 mm/dia (IC -0.411 a -0.099) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | detecção ≥ 1 mm % | 82.993% | 86.570% | +3.577 pontos (IC +0.913 a +5.213) | 0.024 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | alarme falso ≥ 1 mm % | 49.811% | 47.106% | -2.705 pontos (IC -4.034 a -0.895) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | ETS ≥ 1 mm | 0.286 | 0.312 | +0.025 (IC +0.008 a +0.052) | 0.027 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | ETS ≥ 10 mm | 0.184 | 0.206 | +0.022 (IC +0.002 a +0.061) | 0.117 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | ETS ≥ 20 mm | 0.119 | 0.141 | +0.022 (IC +0.002 a +0.039) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Centro-Oeste | 56 | ETS ≥ 50 mm | 0.021 | 0.080 | +0.059 (IC +0.029 a +0.076) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | |viés| % | 7.384% | 5.376% | -2.009 pontos (IC -4.372 a -0.334) | 0.108 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 76 | erro do p99 % | 41.038% | 24.933% | -16.105 pontos (IC -17.026 a -13.873) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 76 | erro do Rx1day % | 33.379% | 16.815% | -16.564 pontos (IC -20.007 a -11.890) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 76 | erro do R95p % | 14.734% | 10.603% | -4.131 pontos (IC -7.754 a +0.937) | 1.000 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | r | 0.477 | 0.647 | +0.171 (IC +0.147 a +0.189) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | KGE | 0.410 | 0.581 | +0.171 (IC +0.145 a +0.200) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | NSE | 0.158 | 0.393 | +0.235 (IC +0.190 a +0.260) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | MAE | 3.747 mm/dia | 3.030 mm/dia | -0.718 mm/dia (IC -0.875 a -0.513) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | detecção ≥ 1 mm % | 81.253% | 89.845% | +8.592 pontos (IC +6.703 a +10.114) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | alarme falso ≥ 1 mm % | 45.015% | 40.723% | -4.292 pontos (IC -6.062 a -2.474) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | ETS ≥ 1 mm | 0.327 | 0.394 | +0.067 (IC +0.052 a +0.092) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | ETS ≥ 10 mm | 0.239 | 0.362 | +0.122 (IC +0.108 a +0.141) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | ETS ≥ 20 mm | 0.154 | 0.249 | +0.095 (IC +0.071 a +0.118) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sudeste | 75 | ETS ≥ 50 mm | 0.041 | 0.144 | +0.103 (IC +0.083 a +0.177) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | |viés| % | 9.423% | 8.826% | -0.597 pontos (IC -2.272 a +2.015) | 0.897 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 55 | erro do p99 % | 22.497% | 17.140% | -5.357 pontos (IC -8.836 a -3.656) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 51 | erro do Rx1day % | 16.163% | 11.796% | -4.366 pontos (IC -9.297 a -0.523) | 0.245 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 51 | erro do R95p % | 7.540% | 19.223% | +11.683 pontos (IC +6.926 a +15.029) | 0.011 | veto | veto |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | r | 0.483 | 0.717 | +0.234 (IC +0.188 a +0.263) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | KGE | 0.443 | 0.652 | +0.209 (IC +0.161 a +0.251) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | NSE | 0.092 | 0.476 | +0.385 (IC +0.297 a +0.438) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | MAE | 5.018 mm/dia | 3.736 mm/dia | -1.282 mm/dia (IC -1.687 a -1.171) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | detecção ≥ 1 mm % | 74.927% | 89.247% | +14.320 pontos (IC +11.353 a +16.739) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | alarme falso ≥ 1 mm % | 45.787% | 39.642% | -6.144 pontos (IC -7.214 a -4.243) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | ETS ≥ 1 mm | 0.279 | 0.392 | +0.114 (IC +0.082 a +0.126) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | ETS ≥ 10 mm | 0.232 | 0.417 | +0.185 (IC +0.155 a +0.208) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | ETS ≥ 20 mm | 0.195 | 0.353 | +0.158 (IC +0.131 a +0.177) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | região | Sul | 53 | ETS ≥ 50 mm | 0.103 | 0.275 | +0.171 (IC +0.133 a +0.183) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | |viés| % | 12.065% | 9.748% | -2.317 pontos (IC -7.172 a +0.848) | 0.870 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | erro do p99 % | 34.962% | 21.873% | -13.089 pontos (IC -15.992 a -9.274) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 37 | erro do Rx1day % | 19.593% | 13.902% | -5.692 pontos (IC -9.391 a -0.085) | 0.270 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 37 | erro do R95p % | 13.578% | 9.775% | -3.804 pontos (IC -8.997 a -0.549) | 0.288 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | r | 0.414 | 0.519 | +0.105 (IC +0.009 a +0.237) | 0.036 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | KGE | 0.336 | 0.460 | +0.124 (IC +0.013 a +0.219) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | NSE | 0.015 | 0.158 | +0.143 (IC +0.006 a +0.388) | 0.156 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | MAE | 2.090 mm/dia | 1.845 mm/dia | -0.245 mm/dia (IC -0.447 a -0.074) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | detecção ≥ 1 mm % | 75.116% | 76.632% | +1.516 pontos (IC -0.433 a +5.088) | 0.522 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | alarme falso ≥ 1 mm % | 54.370% | 51.094% | -3.276 pontos (IC -8.463 a -0.516) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | ETS ≥ 1 mm | 0.300 | 0.333 | +0.033 (IC +0.012 a +0.104) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | ETS ≥ 10 mm | 0.204 | 0.249 | +0.044 (IC +0.007 a +0.188) | 0.020 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | ETS ≥ 20 mm | 0.129 | 0.192 | +0.063 (IC +0.002 a +0.153) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | semiárido | 38 | ETS ≥ 50 mm | 0.038 | 0.104 | +0.067 (IC +0.014 a +0.137) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | |viés| % | 11.316% | 9.282% | -2.034 pontos (IC -5.049 a +3.512) | 0.908 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | erro do p99 % | 39.722% | 27.024% | -12.698 pontos (IC -15.880 a -9.094) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | erro do Rx1day % | 18.275% | 17.361% | -0.914 pontos (IC -13.997 a +6.448) | 0.966 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | erro do R95p % | 20.640% | 12.090% | -8.550 pontos (IC -14.909 a +1.665) | 0.812 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | r | 0.457 | 0.586 | +0.129 (IC +0.082 a +0.219) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | KGE | 0.368 | 0.514 | +0.147 (IC +0.103 a +0.215) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | NSE | 0.074 | 0.272 | +0.198 (IC +0.142 a +0.350) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | MAE | 2.834 mm/dia | 2.310 mm/dia | -0.524 mm/dia (IC -0.805 a -0.224) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | detecção ≥ 1 mm % | 81.068% | 85.581% | +4.513 pontos (IC +1.351 a +7.280) | 0.140 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | alarme falso ≥ 1 mm % | 49.805% | 45.761% | -4.044 pontos (IC -9.203 a -1.617) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | ETS ≥ 1 mm | 0.284 | 0.366 | +0.082 (IC +0.032 a +0.125) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | ETS ≥ 10 mm | 0.220 | 0.327 | +0.107 (IC +0.044 a +0.177) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | ETS ≥ 20 mm | 0.142 | 0.227 | +0.084 (IC +0.053 a +0.156) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido seco | 26 | ETS ≥ 50 mm | 0.041 | 0.159 | +0.118 (IC +0.041 a +0.138) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | |viés| % | 9.014% | 7.090% | -1.924 pontos (IC -3.431 a -0.597) | 0.044 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | erro do p99 % | 42.121% | 24.299% | -17.822 pontos (IC -20.696 a -15.664) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 132 | erro do Rx1day % | 28.684% | 15.737% | -12.947 pontos (IC -16.427 a -9.849) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 132 | erro do R95p % | 14.979% | 16.246% | +1.267 pontos (IC -3.725 a +5.458) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | r | 0.421 | 0.562 | +0.141 (IC +0.082 a +0.169) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | KGE | 0.340 | 0.478 | +0.138 (IC +0.103 a +0.174) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | NSE | 0.067 | 0.239 | +0.172 (IC +0.082 a +0.235) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | MAE | 4.068 mm/dia | 3.459 mm/dia | -0.609 mm/dia (IC -0.793 a -0.340) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | detecção ≥ 1 mm % | 82.634% | 87.461% | +4.826 pontos (IC +3.273 a +7.393) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | alarme falso ≥ 1 mm % | 47.802% | 44.030% | -3.772 pontos (IC -4.606 a -2.330) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | ETS ≥ 1 mm | 0.309 | 0.354 | +0.046 (IC +0.032 a +0.062) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | ETS ≥ 10 mm | 0.197 | 0.288 | +0.090 (IC +0.053 a +0.109) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | ETS ≥ 20 mm | 0.130 | 0.196 | +0.066 (IC +0.043 a +0.082) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | subúmido úmido | 134 | ETS ≥ 50 mm | 0.034 | 0.111 | +0.077 (IC +0.061 a +0.098) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | |viés| % | 9.469% | 8.585% | -0.883 pontos (IC -2.012 a +0.204) | 0.576 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 92 | erro do p99 % | 29.934% | 20.419% | -9.515 pontos (IC -13.506 a -6.499) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 88 | erro do Rx1day % | 19.916% | 14.391% | -5.525 pontos (IC -11.390 a -0.216) | 0.270 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 88 | erro do R95p % | 12.116% | 18.047% | +5.930 pontos (IC +1.847 a +10.836) | 0.130 | aviso | aviso |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | r | 0.463 | 0.637 | +0.174 (IC +0.121 a +0.202) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | KGE | 0.406 | 0.553 | +0.147 (IC +0.105 a +0.178) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | NSE | 0.078 | 0.349 | +0.271 (IC +0.132 a +0.326) | 0.025 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | MAE | 5.364 mm/dia | 4.070 mm/dia | -1.294 mm/dia (IC -1.499 a -0.878) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | detecção ≥ 1 mm % | 80.996% | 88.610% | +7.614 pontos (IC +3.750 a +11.122) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | alarme falso ≥ 1 mm % | 45.082% | 41.064% | -4.018 pontos (IC -5.278 a -2.830) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | ETS ≥ 1 mm | 0.271 | 0.344 | +0.073 (IC +0.033 a +0.090) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | ETS ≥ 10 mm | 0.222 | 0.346 | +0.124 (IC +0.084 a +0.158) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | ETS ≥ 20 mm | 0.180 | 0.282 | +0.102 (IC +0.042 a +0.134) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | úmido | 89 | ETS ≥ 50 mm | 0.088 | 0.179 | +0.091 (IC +0.065 a +0.133) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | |viés| % | 13.230% | 9.909% | -3.321 pontos (IC -8.632 a +0.257) | 0.870 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 15 | erro do p99 % | 34.387% | 24.407% | -9.980 pontos (IC -20.434 a -0.311) | 0.046 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 13 | erro do Rx1day % | 27.669% | 21.687% | -5.982 pontos (IC -11.486 a +5.521) | 0.900 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 13 | erro do R95p % | 18.248% | 18.577% | +0.329 pontos (IC -25.484 a +15.388) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | r | 0.382 | 0.422 | +0.041 (IC -0.020 a +0.267) | 0.406 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | KGE | 0.281 | 0.373 | +0.092 (IC +0.011 a +0.279) | 0.011 | melhora | melhora |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | NSE | -0.045 | 0.049 | +0.094 (IC -0.137 a +0.359) | 1.000 | neutro | neutro_pior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | MAE | 6.983 mm/dia | 6.772 mm/dia | -0.212 mm/dia (IC -1.741 a +0.184) | 0.744 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | detecção ≥ 1 mm % | 90.152% | 93.194% | +3.042 pontos (IC -0.945 a +4.896) | 0.496 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | alarme falso ≥ 1 mm % | 42.999% | 38.776% | -4.223 pontos (IC -6.596 a -0.388) | 0.076 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | ETS ≥ 1 mm | 0.229 | 0.236 | +0.007 (IC -0.006 a +0.089) | 0.126 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | ETS ≥ 10 mm | 0.208 | 0.242 | +0.035 (IC -0.013 a +0.154) | 0.300 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | ETS ≥ 20 mm | 0.132 | 0.168 | +0.036 (IC -0.002 a +0.177) | 0.090 | neutro | nao_inferior |
| P1_quadro.csv | P1 | 2000–2026 | decide | clima | muito úmido | 14 | ETS ≥ 50 mm | 0.053 | 0.085 | +0.032 (IC -0.014 a +0.181) | 0.215 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | Brasil | Brasil | 264 | |viés| % | 3.239% | 3.489% | +0.251 pontos (IC -0.320 a +0.858) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | Brasil | Brasil | 264 | r | 0.939 | 0.923 | -0.016 (IC -0.022 a -0.011) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | Brasil | Brasil | 264 | ETS ≥ 1 mm | 0.694 | 0.654 | -0.041 (IC -0.054 a -0.026) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Norte | 4 | |viés| % | 2.814% | 2.590% | -0.224 pontos (IC -0.448 a -0.000) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Norte | 4 | r | 0.662 | 0.655 | -0.007 (IC -0.010 a -0.005) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Norte | 4 | ETS ≥ 1 mm | 0.258 | 0.247 | -0.011 (IC -0.028 a +0.044) | 0.924 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Nordeste | 57 | |viés| % | 5.171% | 5.069% | -0.102 pontos (IC -1.784 a +0.804) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Nordeste | 57 | r | 0.931 | 0.921 | -0.010 (IC -0.021 a -0.002) | 0.093 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Nordeste | 57 | ETS ≥ 1 mm | 0.688 | 0.660 | -0.029 (IC -0.051 a -0.003) | 0.204 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Centro-Oeste | 12 | |viés| % | 2.119% | 3.444% | +1.325 pontos (IC -0.821 a +2.157) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Centro-Oeste | 12 | r | 0.909 | 0.865 | -0.044 (IC -0.076 a +0.009) | 0.228 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Centro-Oeste | 12 | ETS ≥ 1 mm | 0.612 | 0.570 | -0.042 (IC -0.066 a +0.003) | 0.640 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Sudeste | 151 | |viés| % | 2.935% | 3.005% | +0.070 pontos (IC -0.478 a +0.744) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Sudeste | 151 | r | 0.941 | 0.929 | -0.013 (IC -0.024 a -0.007) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Sudeste | 151 | ETS ≥ 1 mm | 0.706 | 0.659 | -0.048 (IC -0.067 a -0.027) | 0.027 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Sul | 40 | |viés| % | 2.823% | 3.703% | +0.881 pontos (IC -0.877 a +2.108) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Sul | 40 | r | 0.946 | 0.927 | -0.020 (IC -0.046 a -0.015) | 0.024 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | região | Sul | 40 | ETS ≥ 1 mm | 0.694 | 0.652 | -0.042 (IC -0.064 a -0.005) | 0.126 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | semiárido | 27 | |viés| % | 5.377% | 5.371% | -0.006 pontos (IC -2.484 a +1.354) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | semiárido | 27 | r | 0.928 | 0.921 | -0.007 (IC -0.026 a +0.006) | 0.228 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | semiárido | 27 | ETS ≥ 1 mm | 0.702 | 0.657 | -0.045 (IC -0.075 a +0.017) | 0.640 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | subúmido seco | 15 | |viés| % | 4.901% | 4.964% | +0.063 pontos (IC -0.684 a +0.516) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | subúmido seco | 15 | r | 0.938 | 0.931 | -0.008 (IC -0.018 a -0.002) | 0.056 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | subúmido seco | 15 | ETS ≥ 1 mm | 0.688 | 0.670 | -0.018 (IC -0.065 a +0.009) | 0.640 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | subúmido úmido | 123 | |viés| % | 2.661% | 2.737% | +0.076 pontos (IC -0.615 a +0.749) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | subúmido úmido | 123 | r | 0.937 | 0.919 | -0.018 (IC -0.027 a -0.008) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | subúmido úmido | 123 | ETS ≥ 1 mm | 0.691 | 0.644 | -0.047 (IC -0.064 a -0.025) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | úmido | 82 | |viés| % | 3.392% | 3.708% | +0.315 pontos (IC -0.339 a +1.459) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | úmido | 82 | r | 0.944 | 0.918 | -0.025 (IC -0.038 a -0.013) | 0.025 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | úmido | 82 | ETS ≥ 1 mm | 0.706 | 0.661 | -0.046 (IC -0.070 a -0.016) | 0.048 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | muito úmido | 17 | |viés| % | 5.570% | 6.721% | +1.150 pontos (IC -1.228 a +5.611) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | muito úmido | 17 | r | 0.948 | 0.932 | -0.015 (IC -0.038 a -0.005) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · DJF | estação (aviso) | clima | muito úmido | 17 | ETS ≥ 1 mm | 0.684 | 0.635 | -0.049 (IC -0.105 a +0.002) | 0.385 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | Brasil | Brasil | 262 | |viés| % | 3.353% | 3.447% | +0.093 pontos (IC -0.216 a +0.848) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | Brasil | Brasil | 262 | r | 0.938 | 0.924 | -0.013 (IC -0.021 a -0.010) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | Brasil | Brasil | 262 | ETS ≥ 1 mm | 0.738 | 0.694 | -0.044 (IC -0.053 a -0.023) | 0.020 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Norte | 4 | |viés| % | 11.453% | 11.416% | -0.036 pontos (IC -0.205 a +0.173) | 0.737 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Norte | 4 | r | 0.701 | 0.690 | -0.012 (IC -0.021 a +0.028) | 0.627 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Norte | 4 | ETS ≥ 1 mm | 0.312 | 0.324 | +0.012 (IC +0.000 a +0.012) | 0.846 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Nordeste | 56 | |viés| % | 4.288% | 4.301% | +0.013 pontos (IC -0.873 a +1.263) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Nordeste | 56 | r | 0.927 | 0.906 | -0.021 (IC -0.033 a -0.010) | 0.040 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Nordeste | 56 | ETS ≥ 1 mm | 0.672 | 0.644 | -0.028 (IC -0.055 a -0.001) | 0.180 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Centro-Oeste | 12 | |viés| % | 2.681% | 4.648% | +1.967 pontos (IC -0.275 a +5.717) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Centro-Oeste | 12 | r | 0.924 | 0.879 | -0.046 (IC -0.065 a +0.007) | 0.627 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Centro-Oeste | 12 | ETS ≥ 1 mm | 0.667 | 0.662 | -0.006 (IC -0.047 a +0.018) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Sudeste | 149 | |viés| % | 2.898% | 3.066% | +0.168 pontos (IC -0.304 a +0.831) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Sudeste | 149 | r | 0.940 | 0.926 | -0.014 (IC -0.023 a -0.009) | 0.036 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Sudeste | 149 | ETS ≥ 1 mm | 0.754 | 0.713 | -0.041 (IC -0.055 a -0.022) | 0.020 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Sul | 41 | |viés| % | 3.198% | 3.610% | +0.413 pontos (IC -0.581 a +1.918) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Sul | 41 | r | 0.960 | 0.942 | -0.017 (IC -0.028 a -0.010) | 0.042 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | região | Sul | 41 | ETS ≥ 1 mm | 0.746 | 0.717 | -0.029 (IC -0.077 a -0.005) | 0.048 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | semiárido | 26 | |viés| % | 4.060% | 3.505% | -0.555 pontos (IC -1.920 a +0.316) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | semiárido | 26 | r | 0.922 | 0.899 | -0.023 (IC -0.054 a -0.006) | 0.042 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | semiárido | 26 | ETS ≥ 1 mm | 0.687 | 0.654 | -0.033 (IC -0.076 a -0.004) | 0.135 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | subúmido seco | 15 | |viés| % | 6.133% | 4.996% | -1.137 pontos (IC -4.898 a +0.000) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | subúmido seco | 15 | r | 0.933 | 0.920 | -0.013 (IC -0.048 a +0.001) | 0.627 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | subúmido seco | 15 | ETS ≥ 1 mm | 0.709 | 0.683 | -0.026 (IC -0.072 a +0.033) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | subúmido úmido | 122 | |viés| % | 2.513% | 2.932% | +0.419 pontos (IC -0.082 a +1.063) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | subúmido úmido | 122 | r | 0.940 | 0.924 | -0.016 (IC -0.025 a -0.010) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | subúmido úmido | 122 | ETS ≥ 1 mm | 0.743 | 0.698 | -0.045 (IC -0.057 a -0.020) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | úmido | 81 | |viés| % | 3.390% | 4.518% | +1.128 pontos (IC -0.094 a +2.280) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | úmido | 81 | r | 0.945 | 0.931 | -0.014 (IC -0.025 a -0.004) | 0.056 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | úmido | 81 | ETS ≥ 1 mm | 0.746 | 0.700 | -0.046 (IC -0.069 a -0.022) | 0.048 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | muito úmido | 18 | |viés| % | 7.316% | 7.771% | +0.455 pontos (IC -0.726 a +8.182) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | muito úmido | 18 | r | 0.955 | 0.936 | -0.019 (IC -0.030 a -0.009) | 0.045 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · MAM | estação (aviso) | clima | muito úmido | 18 | ETS ≥ 1 mm | 0.756 | 0.717 | -0.039 (IC -0.071 a -0.020) | 0.048 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | Brasil | Brasil | 261 | |viés| % | 4.647% | 5.899% | +1.252 pontos (IC +0.227 a +2.231) | 0.180 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | Brasil | Brasil | 261 | r | 0.953 | 0.937 | -0.016 (IC -0.020 a -0.005) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | Brasil | Brasil | 260 | ETS ≥ 1 mm | 0.753 | 0.712 | -0.040 (IC -0.061 a -0.017) | 0.022 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Norte | 4 | |viés| % | 15.585% | 15.552% | -0.033 pontos (IC -0.276 a -0.000) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Norte | 4 | r | 0.345 | 0.314 | -0.032 (IC -0.043 a +0.015) | 0.960 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Norte | 4 | ETS ≥ 1 mm | 0.264 | 0.249 | -0.015 (IC -0.036 a +0.013) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Nordeste | 55 | |viés| % | 8.319% | 9.686% | +1.366 pontos (IC -0.348 a +3.213) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Nordeste | 55 | r | 0.922 | 0.913 | -0.009 (IC -0.023 a -0.001) | 0.280 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Nordeste | 54 | ETS ≥ 1 mm | 0.624 | 0.608 | -0.016 (IC -0.054 a +0.014) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Centro-Oeste | 12 | |viés| % | 14.272% | 14.742% | +0.471 pontos (IC -3.055 a +2.629) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Centro-Oeste | 12 | r | 0.940 | 0.937 | -0.003 (IC -0.019 a +0.043) | 0.960 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Centro-Oeste | 12 | ETS ≥ 1 mm | 0.709 | 0.642 | -0.067 (IC -0.099 a +0.014) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Sudeste | 150 | |viés| % | 3.836% | 4.481% | +0.645 pontos (IC -0.312 a +1.349) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Sudeste | 150 | r | 0.960 | 0.947 | -0.012 (IC -0.018 a -0.004) | 0.088 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Sudeste | 150 | ETS ≥ 1 mm | 0.782 | 0.750 | -0.032 (IC -0.059 a -0.009) | 0.030 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Sul | 40 | |viés| % | 3.087% | 4.043% | +0.955 pontos (IC -0.973 a +3.089) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Sul | 40 | r | 0.964 | 0.940 | -0.024 (IC -0.033 a -0.000) | 0.306 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | região | Sul | 40 | ETS ≥ 1 mm | 0.805 | 0.754 | -0.052 (IC -0.069 a -0.008) | 0.088 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | semiárido | 24 | |viés| % | 9.253% | 10.617% | +1.364 pontos (IC -0.034 a +5.630) | 0.704 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | semiárido | 24 | r | 0.911 | 0.903 | -0.008 (IC -0.019 a +0.006) | 0.920 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | semiárido | 23 | ETS ≥ 1 mm | 0.620 | 0.582 | -0.039 (IC -0.106 a +0.042) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | subúmido seco | 16 | |viés| % | 18.718% | 18.274% | -0.444 pontos (IC -2.083 a +0.000) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | subúmido seco | 16 | r | 0.936 | 0.925 | -0.011 (IC -0.034 a +0.000) | 0.960 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | subúmido seco | 16 | ETS ≥ 1 mm | 0.679 | 0.653 | -0.025 (IC -0.069 a +0.000) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | subúmido úmido | 122 | |viés| % | 4.282% | 4.455% | +0.174 pontos (IC -0.613 a +0.992) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | subúmido úmido | 122 | r | 0.957 | 0.947 | -0.010 (IC -0.020 a -0.005) | 0.045 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | subúmido úmido | 122 | ETS ≥ 1 mm | 0.766 | 0.730 | -0.036 (IC -0.072 a -0.005) | 0.231 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | úmido | 82 | |viés| % | 3.922% | 6.217% | +2.295 pontos (IC +0.242 a +3.933) | 0.360 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | úmido | 82 | r | 0.946 | 0.936 | -0.010 (IC -0.027 a +0.002) | 0.500 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | úmido | 82 | ETS ≥ 1 mm | 0.769 | 0.729 | -0.040 (IC -0.075 a -0.018) | 0.063 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | muito úmido | 17 | |viés| % | 3.995% | 5.408% | +1.414 pontos (IC -2.049 a +5.731) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | muito úmido | 17 | r | 0.961 | 0.947 | -0.013 (IC -0.020 a -0.005) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · JJA | estação (aviso) | clima | muito úmido | 17 | ETS ≥ 1 mm | 0.788 | 0.763 | -0.025 (IC -0.079 a +0.005) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | Brasil | Brasil | 262 | |viés| % | 3.620% | 4.364% | +0.744 pontos (IC +0.042 a +1.398) | 0.240 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | Brasil | Brasil | 262 | r | 0.943 | 0.928 | -0.015 (IC -0.023 a -0.009) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | Brasil | Brasil | 262 | ETS ≥ 1 mm | 0.741 | 0.698 | -0.043 (IC -0.058 a -0.022) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Norte | 4 | |viés| % | 1.800% | 1.085% | -0.715 pontos (IC -1.242 a -0.000) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Norte | 4 | r | 0.626 | 0.621 | -0.005 (IC -0.043 a +0.003) | 0.640 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Norte | 4 | ETS ≥ 1 mm | 0.350 | 0.343 | -0.007 (IC -0.018 a +0.008) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Nordeste | 54 | |viés| % | 6.069% | 6.931% | +0.862 pontos (IC -2.148 a +3.075) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Nordeste | 54 | r | 0.923 | 0.915 | -0.009 (IC -0.027 a +0.004) | 0.424 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Nordeste | 54 | ETS ≥ 1 mm | 0.615 | 0.598 | -0.017 (IC -0.048 a +0.006) | 0.612 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Centro-Oeste | 12 | |viés| % | 2.740% | 4.313% | +1.573 pontos (IC -0.932 a +1.740) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Centro-Oeste | 12 | r | 0.890 | 0.854 | -0.036 (IC -0.038 a -0.010) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Centro-Oeste | 12 | ETS ≥ 1 mm | 0.690 | 0.679 | -0.011 (IC -0.042 a -0.005) | 0.049 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Sudeste | 152 | |viés| % | 3.197% | 3.555% | +0.358 pontos (IC -0.021 a +0.917) | 0.567 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Sudeste | 152 | r | 0.947 | 0.937 | -0.010 (IC -0.025 a -0.005) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Sudeste | 152 | ETS ≥ 1 mm | 0.769 | 0.721 | -0.048 (IC -0.064 a -0.024) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Sul | 40 | |viés| % | 4.452% | 5.579% | +1.128 pontos (IC -0.966 a +5.060) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Sul | 40 | r | 0.959 | 0.938 | -0.021 (IC -0.029 a -0.011) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | região | Sul | 40 | ETS ≥ 1 mm | 0.770 | 0.721 | -0.049 (IC -0.076 a -0.022) | 0.016 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | semiárido | 25 | |viés| % | 13.596% | 15.986% | +2.390 pontos (IC -4.544 a +4.618) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | semiárido | 25 | r | 0.920 | 0.923 | +0.004 (IC -0.034 a +0.056) | 0.806 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | semiárido | 25 | ETS ≥ 1 mm | 0.621 | 0.601 | -0.020 (IC -0.100 a +0.035) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | subúmido seco | 14 | |viés| % | 5.775% | 5.145% | -0.630 pontos (IC -0.634 a +2.243) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | subúmido seco | 14 | r | 0.938 | 0.933 | -0.005 (IC -0.022 a +0.001) | 0.573 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | subúmido seco | 14 | ETS ≥ 1 mm | 0.711 | 0.686 | -0.025 (IC -0.091 a +0.000) | 0.340 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | subúmido úmido | 124 | |viés| % | 2.808% | 3.173% | +0.365 pontos (IC -0.287 a +1.050) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | subúmido úmido | 124 | r | 0.942 | 0.920 | -0.021 (IC -0.030 a -0.010) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | subúmido úmido | 124 | ETS ≥ 1 mm | 0.749 | 0.704 | -0.045 (IC -0.065 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | úmido | 82 | |viés| % | 3.858% | 4.583% | +0.726 pontos (IC -1.057 a +2.207) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | úmido | 82 | r | 0.947 | 0.932 | -0.015 (IC -0.030 a -0.010) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | úmido | 82 | ETS ≥ 1 mm | 0.765 | 0.713 | -0.053 (IC -0.071 a -0.023) | 0.054 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | muito úmido | 17 | |viés| % | 7.191% | 8.647% | +1.456 pontos (IC -0.320 a +3.029) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | muito úmido | 17 | r | 0.946 | 0.934 | -0.013 (IC -0.035 a -0.009) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 · SON | estação (aviso) | clima | muito úmido | 17 | ETS ≥ 1 mm | 0.759 | 0.705 | -0.054 (IC -0.072 a +0.012) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | |viés| % | 3.089% | 3.284% | +0.195 pontos (IC -0.200 a +0.780) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | erro do p99 % | 9.542% | 11.769% | +2.226 pontos (IC +0.020 a +4.295) | 0.400 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 254 | erro do Rx1day % | 8.982% | 12.582% | +3.601 pontos (IC +1.098 a +6.161) | 0.090 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 253 | erro do R95p % | 5.652% | 14.868% | +9.216 pontos (IC +7.870 a +12.090) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | r | 0.941 | 0.924 | -0.017 (IC -0.022 a -0.013) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | KGE | 0.902 | 0.888 | -0.014 (IC -0.022 a +0.003) | 0.495 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | NSE | 0.880 | 0.837 | -0.044 (IC -0.054 a -0.037) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | MAE | 1.146 mm/dia | 1.338 mm/dia | +0.191 mm/dia (IC +0.122 a +0.243) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | detecção ≥ 1 mm % | 95.308% | 93.302% | -2.006 pontos (IC -2.359 a -1.690) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | alarme falso ≥ 1 mm % | 12.192% | 13.300% | +1.108 pontos (IC +0.444 a +1.980) | 0.040 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | ETS ≥ 1 mm | 0.752 | 0.718 | -0.035 (IC -0.047 a -0.022) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | ETS ≥ 10 mm | 0.693 | 0.664 | -0.028 (IC -0.042 a -0.019) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 262 | ETS ≥ 20 mm | 0.627 | 0.591 | -0.036 (IC -0.053 a -0.026) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | Brasil | Brasil | 260 | ETS ≥ 50 mm | 0.498 | 0.470 | -0.028 (IC -0.050 a +0.004) | 0.918 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | |viés| % | 3.292% | 3.342% | +0.050 pontos (IC -0.153 a +0.099) | 0.670 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | erro do p99 % | 24.331% | 18.418% | -5.913 pontos (IC -23.366 a +8.359) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | erro do Rx1day % | 19.781% | 14.202% | -5.578 pontos (IC -23.518 a +16.355) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | erro do R95p % | 13.410% | 22.551% | +9.141 pontos (IC -17.933 a +26.381) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | r | 0.691 | 0.679 | -0.012 (IC -0.020 a -0.002) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | KGE | 0.657 | 0.672 | +0.015 (IC +0.005 a +0.117) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | NSE | 0.427 | 0.301 | -0.126 (IC -0.129 a +0.019) | 0.320 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | MAE | 3.624 mm/dia | 3.667 mm/dia | +0.044 mm/dia (IC -0.094 a +0.250) | 0.767 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | detecção ≥ 1 mm % | 89.705% | 87.765% | -1.940 pontos (IC -2.782 a +0.000) | 0.282 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | alarme falso ≥ 1 mm % | 32.990% | 32.079% | -0.912 pontos (IC -1.032 a -0.597) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | ETS ≥ 1 mm | 0.377 | 0.379 | +0.003 (IC -0.008 a +0.016) | 0.540 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | ETS ≥ 10 mm | 0.317 | 0.290 | -0.026 (IC -0.036 a -0.017) | 0.011 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | ETS ≥ 20 mm | 0.296 | 0.293 | -0.003 (IC -0.025 a +0.007) | 0.495 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Norte | 4 | ETS ≥ 50 mm | 0.269 | 0.345 | +0.076 (IC -0.028 a +0.209) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | |viés| % | 4.125% | 4.330% | +0.205 pontos (IC -1.229 a +1.098) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | erro do p99 % | 12.766% | 12.042% | -0.723 pontos (IC -5.401 a +5.008) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 54 | erro do Rx1day % | 10.619% | 13.595% | +2.976 pontos (IC -4.861 a +9.372) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 54 | erro do R95p % | 7.089% | 17.504% | +10.415 pontos (IC +5.367 a +15.030) | 0.024 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | r | 0.933 | 0.917 | -0.015 (IC -0.032 a -0.008) | 0.020 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | KGE | 0.870 | 0.882 | +0.012 (IC -0.011 a +0.033) | 0.784 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | NSE | 0.864 | 0.829 | -0.035 (IC -0.066 a -0.019) | 0.012 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | MAE | 0.971 mm/dia | 1.099 mm/dia | +0.128 mm/dia (IC -0.005 a +0.223) | 0.126 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | detecção ≥ 1 mm % | 94.035% | 90.875% | -3.160 pontos (IC -3.691 a -2.010) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | alarme falso ≥ 1 mm % | 17.370% | 16.274% | -1.096 pontos (IC -1.588 a +1.940) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | ETS ≥ 1 mm | 0.715 | 0.695 | -0.020 (IC -0.042 a +0.016) | 0.540 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | ETS ≥ 10 mm | 0.649 | 0.608 | -0.041 (IC -0.079 a -0.020) | 0.016 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 55 | ETS ≥ 20 mm | 0.599 | 0.546 | -0.054 (IC -0.089 a -0.021) | 0.016 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Nordeste | 54 | ETS ≥ 50 mm | 0.482 | 0.514 | +0.037 (IC -0.066 a +0.129) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | |viés| % | 1.763% | 3.124% | +1.361 pontos (IC -0.983 a +2.647) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | erro do p99 % | 17.137% | 16.894% | -0.243 pontos (IC -21.101 a +29.701) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 9 | erro do Rx1day % | 10.318% | 35.286% | +24.968 pontos (IC -7.907 a +33.632) | 0.950 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 9 | erro do R95p % | 11.731% | 40.415% | +28.684 pontos (IC +2.461 a +31.822) | 0.144 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | r | 0.900 | 0.865 | -0.035 (IC -0.044 a -0.018) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | KGE | 0.853 | 0.804 | -0.049 (IC -0.127 a +0.028) | 0.784 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | NSE | 0.809 | 0.701 | -0.107 (IC -0.149 a -0.070) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | MAE | 1.342 mm/dia | 1.644 mm/dia | +0.302 mm/dia (IC +0.124 a +0.512) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | detecção ≥ 1 mm % | 94.591% | 91.779% | -2.811 pontos (IC -3.509 a -1.471) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | alarme falso ≥ 1 mm % | 14.255% | 14.080% | -0.176 pontos (IC -1.744 a +1.436) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | ETS ≥ 1 mm | 0.730 | 0.708 | -0.022 (IC -0.037 a +0.001) | 0.520 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | ETS ≥ 10 mm | 0.647 | 0.573 | -0.074 (IC -0.135 a +0.000) | 0.274 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | ETS ≥ 20 mm | 0.490 | 0.466 | -0.024 (IC -0.122 a +0.030) | 0.404 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Centro-Oeste | 12 | ETS ≥ 50 mm | 0.427 | 0.258 | -0.169 (IC -0.219 a +0.071) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | |viés| % | 2.693% | 2.955% | +0.262 pontos (IC -0.288 a +0.773) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | erro do p99 % | 7.316% | 11.253% | +3.937 pontos (IC +0.860 a +5.631) | 0.252 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 148 | erro do Rx1day % | 8.619% | 11.302% | +2.684 pontos (IC +0.581 a +5.643) | 0.243 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 147 | erro do R95p % | 4.552% | 13.326% | +8.774 pontos (IC +7.725 a +10.810) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | r | 0.944 | 0.929 | -0.015 (IC -0.021 a -0.009) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | KGE | 0.913 | 0.894 | -0.018 (IC -0.023 a +0.001) | 0.495 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | NSE | 0.891 | 0.853 | -0.038 (IC -0.049 a -0.022) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | MAE | 1.136 mm/dia | 1.274 mm/dia | +0.138 mm/dia (IC +0.084 a +0.221) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | detecção ≥ 1 mm % | 95.833% | 94.166% | -1.667 pontos (IC -1.881 a -1.155) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | alarme falso ≥ 1 mm % | 10.145% | 12.014% | +1.869 pontos (IC +0.260 a +2.550) | 0.162 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | ETS ≥ 1 mm | 0.776 | 0.735 | -0.042 (IC -0.053 a -0.022) | 0.045 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | ETS ≥ 10 mm | 0.703 | 0.680 | -0.023 (IC -0.035 a -0.010) | 0.024 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 151 | ETS ≥ 20 mm | 0.630 | 0.594 | -0.036 (IC -0.063 a -0.022) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sudeste | 150 | ETS ≥ 50 mm | 0.497 | 0.484 | -0.007 (IC -0.047 a +0.023) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | |viés| % | 2.808% | 4.074% | +1.266 pontos (IC -0.989 a +2.846) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | erro do p99 % | 7.733% | 11.647% | +3.914 pontos (IC -1.542 a +8.621) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 39 | erro do Rx1day % | 7.364% | 13.654% | +6.289 pontos (IC -2.473 a +13.462) | 0.896 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 39 | erro do R95p % | 5.728% | 18.374% | +12.646 pontos (IC +8.767 a +16.994) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | r | 0.952 | 0.931 | -0.021 (IC -0.032 a -0.009) | 0.030 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | KGE | 0.915 | 0.882 | -0.032 (IC -0.056 a +0.000) | 0.495 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | NSE | 0.904 | 0.839 | -0.065 (IC -0.084 a -0.029) | 0.060 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | MAE | 1.262 mm/dia | 1.518 mm/dia | +0.255 mm/dia (IC +0.094 a +0.415) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | detecção ≥ 1 mm % | 95.308% | 93.451% | -1.857 pontos (IC -2.553 a -0.953) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | alarme falso ≥ 1 mm % | 12.027% | 13.495% | +1.468 pontos (IC -0.217 a +3.038) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | ETS ≥ 1 mm | 0.762 | 0.723 | -0.039 (IC -0.067 a -0.015) | 0.045 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | ETS ≥ 10 mm | 0.728 | 0.690 | -0.038 (IC -0.060 a -0.012) | 0.021 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | ETS ≥ 20 mm | 0.713 | 0.640 | -0.073 (IC -0.081 a -0.037) | 0.016 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | região | Sul | 40 | ETS ≥ 50 mm | 0.559 | 0.467 | -0.092 (IC -0.143 a -0.030) | 0.066 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | |viés| % | 4.125% | 4.266% | +0.140 pontos (IC -1.711 a +1.054) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | erro do p99 % | 11.146% | 13.357% | +2.210 pontos (IC -3.554 a +11.627) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 24 | erro do Rx1day % | 7.444% | 15.628% | +8.184 pontos (IC -1.694 a +17.187) | 0.800 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 24 | erro do R95p % | 6.751% | 21.534% | +14.782 pontos (IC +1.412 a +19.039) | 0.080 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | r | 0.930 | 0.911 | -0.020 (IC -0.039 a +0.001) | 0.059 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | KGE | 0.873 | 0.886 | +0.013 (IC -0.029 a +0.045) | 0.988 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | NSE | 0.860 | 0.808 | -0.053 (IC -0.098 a -0.009) | 0.078 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | MAE | 0.820 mm/dia | 0.883 mm/dia | +0.063 mm/dia (IC +0.036 a +0.190) | 0.052 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | detecção ≥ 1 mm % | 93.069% | 89.894% | -3.175 pontos (IC -4.858 a -2.049) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | alarme falso ≥ 1 mm % | 17.862% | 18.740% | +0.878 pontos (IC -3.122 a +2.575) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | ETS ≥ 1 mm | 0.726 | 0.701 | -0.025 (IC -0.062 a +0.010) | 0.520 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | ETS ≥ 10 mm | 0.635 | 0.608 | -0.026 (IC -0.080 a +0.005) | 0.186 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 25 | ETS ≥ 20 mm | 0.592 | 0.542 | -0.050 (IC -0.102 a +0.002) | 0.189 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | semiárido | 24 | ETS ≥ 50 mm | 0.412 | 0.540 | +0.130 (IC -0.030 a +0.186) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | |viés| % | 2.501% | 1.975% | -0.526 pontos (IC -1.955 a +2.919) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | erro do p99 % | 15.742% | 6.300% | -9.442 pontos (IC -14.659 a +7.881) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | erro do Rx1day % | 11.622% | 10.223% | -1.399 pontos (IC -11.761 a +6.494) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | erro do R95p % | 6.176% | 18.073% | +11.896 pontos (IC +3.087 a +20.211) | 0.070 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | r | 0.939 | 0.934 | -0.005 (IC -0.018 a -0.001) | 0.044 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | KGE | 0.872 | 0.888 | +0.016 (IC -0.013 a +0.051) | 0.988 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | NSE | 0.878 | 0.868 | -0.009 (IC -0.044 a +0.004) | 0.134 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | MAE | 0.901 mm/dia | 0.985 mm/dia | +0.084 mm/dia (IC +0.008 a +0.233) | 0.052 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | detecção ≥ 1 mm % | 95.183% | 92.730% | -2.453 pontos (IC -4.660 a -0.459) | 0.024 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | alarme falso ≥ 1 mm % | 17.126% | 17.030% | -0.096 pontos (IC -1.372 a +3.063) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | ETS ≥ 1 mm | 0.733 | 0.717 | -0.015 (IC -0.044 a +0.000) | 0.470 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | ETS ≥ 10 mm | 0.694 | 0.680 | -0.014 (IC -0.031 a +0.016) | 0.274 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | ETS ≥ 20 mm | 0.660 | 0.587 | -0.073 (IC -0.108 a -0.030) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido seco | 15 | ETS ≥ 50 mm | 0.443 | 0.470 | +0.026 (IC -0.158 a +0.090) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | |viés| % | 2.345% | 2.673% | +0.327 pontos (IC -0.412 a +1.085) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | erro do p99 % | 9.456% | 11.369% | +1.913 pontos (IC -1.688 a +4.674) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 118 | erro do Rx1day % | 9.134% | 12.426% | +3.293 pontos (IC -1.274 a +6.218) | 0.896 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 117 | erro do R95p % | 4.733% | 13.326% | +8.592 pontos (IC +6.617 a +10.151) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | r | 0.944 | 0.926 | -0.018 (IC -0.025 a -0.012) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | KGE | 0.909 | 0.894 | -0.014 (IC -0.024 a +0.001) | 0.495 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | NSE | 0.890 | 0.840 | -0.050 (IC -0.061 a -0.027) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | MAE | 1.089 mm/dia | 1.237 mm/dia | +0.148 mm/dia (IC +0.088 a +0.297) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | detecção ≥ 1 mm % | 95.245% | 93.445% | -1.800 pontos (IC -2.277 a -1.198) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | alarme falso ≥ 1 mm % | 11.924% | 12.781% | +0.856 pontos (IC -0.220 a +2.273) | 0.616 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | ETS ≥ 1 mm | 0.754 | 0.721 | -0.033 (IC -0.054 a -0.018) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | ETS ≥ 10 mm | 0.681 | 0.664 | -0.018 (IC -0.047 a -0.006) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 123 | ETS ≥ 20 mm | 0.616 | 0.574 | -0.043 (IC -0.060 a -0.017) | 0.016 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | subúmido úmido | 122 | ETS ≥ 50 mm | 0.488 | 0.453 | -0.034 (IC -0.063 a +0.014) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | |viés| % | 3.184% | 3.998% | +0.815 pontos (IC +0.013 a +1.919) | 0.561 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | erro do p99 % | 7.850% | 12.023% | +4.174 pontos (IC +1.128 a +8.532) | 0.132 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 80 | erro do Rx1day % | 8.005% | 13.645% | +5.640 pontos (IC +1.752 a +11.533) | 0.066 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 80 | erro do R95p % | 5.821% | 17.360% | +11.539 pontos (IC +8.689 a +16.742) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | r | 0.944 | 0.923 | -0.022 (IC -0.030 a -0.007) | 0.020 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | KGE | 0.909 | 0.881 | -0.028 (IC -0.050 a +0.002) | 0.495 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | NSE | 0.887 | 0.826 | -0.061 (IC -0.081 a -0.026) | 0.060 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | MAE | 1.263 mm/dia | 1.504 mm/dia | +0.240 mm/dia (IC +0.116 a +0.316) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | detecção ≥ 1 mm % | 95.398% | 93.554% | -1.844 pontos (IC -2.383 a -1.224) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | alarme falso ≥ 1 mm % | 11.077% | 12.283% | +1.206 pontos (IC +0.194 a +3.048) | 0.176 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | ETS ≥ 1 mm | 0.762 | 0.717 | -0.044 (IC -0.059 a -0.022) | 0.045 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | ETS ≥ 10 mm | 0.718 | 0.676 | -0.042 (IC -0.057 a -0.021) | 0.024 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | ETS ≥ 20 mm | 0.658 | 0.622 | -0.036 (IC -0.071 a -0.017) | 0.016 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | úmido | 82 | ETS ≥ 50 mm | 0.499 | 0.458 | -0.041 (IC -0.097 a -0.001) | 0.180 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | |viés| % | 6.202% | 6.737% | +0.535 pontos (IC -0.993 a +4.729) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | erro do p99 % | 6.890% | 11.584% | +4.694 pontos (IC +1.761 a +8.357) | 0.210 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | erro do Rx1day % | 9.609% | 8.689% | -0.919 pontos (IC -12.905 a +5.996) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | erro do R95p % | 6.750% | 8.568% | +1.817 pontos (IC -10.071 a +3.740) | 1.000 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | r | 0.951 | 0.930 | -0.021 (IC -0.029 a -0.009) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | KGE | 0.888 | 0.858 | -0.029 (IC -0.051 a -0.004) | 0.370 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | NSE | 0.887 | 0.855 | -0.032 (IC -0.080 a -0.025) | 0.011 | neutro | neutro_pior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | MAE | 1.714 mm/dia | 2.178 mm/dia | +0.463 mm/dia (IC +0.115 a +0.642) | 0.011 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | detecção ≥ 1 mm % | 96.334% | 93.254% | -3.080 pontos (IC -3.272 a -0.807) | 0.040 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | alarme falso ≥ 1 mm % | 9.800% | 8.253% | -1.547 pontos (IC -1.547 a +1.041) | 1.000 | neutro | nao_inferior |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | ETS ≥ 1 mm | 0.771 | 0.721 | -0.050 (IC -0.064 a -0.001) | 0.252 | aviso | aviso |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | ETS ≥ 10 mm | 0.714 | 0.674 | -0.040 (IC -0.069 a -0.027) | 0.028 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | ETS ≥ 20 mm | 0.697 | 0.622 | -0.075 (IC -0.085 a -0.032) | 0.024 | veto | veto |
| P2A_quadro.csv | P2A | 1961–2025 | decide | clima | muito úmido | 17 | ETS ≥ 50 mm | 0.582 | 0.511 | -0.070 (IC -0.132 a +0.057) | 1.000 | aviso | aviso |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | Brasil | Brasil | 4 | |viés| % | 34.942% | 18.639% | -16.302 pontos (IC -29.852 a +2.760) | 0.342 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | Brasil | Brasil | 4 | r | 0.460 | 0.494 | +0.034 (IC -0.120 a +0.188) | 0.798 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | Brasil | Brasil | 4 | ETS ≥ 1 mm | 0.318 | 0.401 | +0.083 (IC -0.007 a +0.165) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | região | Sudeste | 4 | |viés| % | 34.942% | 18.639% | -16.302 pontos (IC -29.852 a +2.760) | 0.342 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | região | Sudeste | 4 | r | 0.460 | 0.494 | +0.034 (IC -0.120 a +0.188) | 0.798 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | região | Sudeste | 4 | ETS ≥ 1 mm | 0.318 | 0.401 | +0.083 (IC -0.007 a +0.165) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 2 | |viés| % | 60.212% | 31.004% | -29.209 pontos (IC -29.852 a -28.565) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 2 | r | 0.554 | 0.716 | +0.162 (IC +0.136 a +0.188) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 2 | ETS ≥ 1 mm | 0.418 | 0.415 | -0.003 (IC -0.007 a +0.000) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | clima | úmido | 2 | |viés| % | 18.869% | 16.445% | -2.424 pontos (IC -7.608 a +2.760) | 0.499 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | clima | úmido | 2 | r | 0.325 | 0.350 | +0.025 (IC -0.120 a +0.169) | 0.798 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · DJF | estação (aviso) | clima | úmido | 2 | ETS ≥ 1 mm | 0.260 | 0.379 | +0.119 (IC +0.072 a +0.165) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | Brasil | Brasil | 5 | |viés| % | 20.987% | 25.057% | +4.069 pontos (IC -5.223 a +10.434) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | Brasil | Brasil | 5 | r | 0.494 | 0.698 | +0.204 (IC +0.000 a +0.204) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | Brasil | Brasil | 5 | ETS ≥ 1 mm | 0.327 | 0.364 | +0.037 (IC +0.000 a +0.122) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | região | Sudeste | 5 | |viés| % | 20.987% | 25.057% | +4.069 pontos (IC -5.223 a +10.434) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | região | Sudeste | 5 | r | 0.494 | 0.698 | +0.204 (IC +0.000 a +0.204) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | região | Sudeste | 5 | ETS ≥ 1 mm | 0.327 | 0.364 | +0.037 (IC +0.000 a +0.122) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 3 | |viés| % | 20.987% | 27.538% | +6.551 pontos (IC +1.159 a +10.434) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 3 | r | 0.665 | 0.746 | +0.081 (IC +0.081 a +0.150) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 3 | ETS ≥ 1 mm | 0.311 | 0.406 | +0.095 (IC -0.022 a +0.122) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | clima | úmido | 2 | |viés| % | 17.319% | 14.663% | -2.656 pontos (IC -5.223 a -0.089) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | clima | úmido | 2 | r | 0.453 | 0.556 | +0.102 (IC +0.000 a +0.204) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · MAM | estação (aviso) | clima | úmido | 2 | ETS ≥ 1 mm | 0.341 | 0.345 | +0.004 (IC +0.000 a +0.008) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | Brasil | Brasil | 3 | |viés| % | 8.061% | 17.527% | +9.467 pontos (IC -7.381 a +9.467) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | Brasil | Brasil | 3 | r | 0.266 | 0.696 | +0.430 (IC -0.006 a +0.430) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | Brasil | Brasil | 3 | ETS ≥ 1 mm | 0.267 | 0.401 | +0.133 (IC +0.000 a +0.133) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | região | Sudeste | 3 | |viés| % | 8.061% | 17.527% | +9.467 pontos (IC -7.381 a +9.467) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | região | Sudeste | 3 | r | 0.266 | 0.696 | +0.430 (IC -0.006 a +0.430) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | região | Sudeste | 3 | ETS ≥ 1 mm | 0.267 | 0.401 | +0.133 (IC +0.000 a +0.133) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 1 | |viés| % | 8.061% | 17.527% | +9.467 pontos (IC +9.467 a +9.467) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 1 | r | 0.164 | 0.279 | +0.115 (IC +0.115 a +0.115) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 1 | ETS ≥ 1 mm | 0.150 | 0.282 | +0.132 (IC +0.132 a +0.132) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | clima | úmido | 2 | |viés| % | 26.585% | 22.894% | -3.691 pontos (IC -7.381 a +0.000) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | clima | úmido | 2 | r | 0.506 | 0.718 | +0.212 (IC -0.006 a +0.430) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 · JJA | estação (aviso) | clima | úmido | 2 | ETS ≥ 1 mm | 0.353 | 0.419 | +0.067 (IC +0.000 a +0.133) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | |viés| % | 21.788% | 7.796% | -13.993 pontos (IC -19.081 a -0.740) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | r | 0.540 | 0.561 | +0.020 (IC -0.055 a +0.155) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | KGE | 0.411 | 0.494 | +0.083 (IC +0.007 a +0.166) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | NSE | 0.121 | 0.284 | +0.163 (IC -0.093 a +0.359) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | MAE | 4.260 mm/dia | 4.376 mm/dia | +0.115 mm/dia (IC -0.847 a +0.115) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | detecção ≥ 1 mm % | 81.579% | 84.211% | +2.632 pontos (IC +1.316 a +5.263) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | alarme falso ≥ 1 mm % | 30.476% | 28.889% | -1.587 pontos (IC -2.698 a -0.657) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | ETS ≥ 1 mm | 0.417 | 0.455 | +0.037 (IC +0.023 a +0.060) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | ETS ≥ 10 mm | 0.254 | 0.352 | +0.098 (IC -0.043 a +0.154) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | ETS ≥ 20 mm | 0.165 | 0.199 | +0.034 (IC -0.093 a +0.126) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | Brasil | Brasil | 3 | ETS ≥ 50 mm | 0.000 | -0.004 | -0.004 (IC -0.004 a +0.084) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | |viés| % | 21.788% | 7.796% | -13.993 pontos (IC -19.081 a -0.740) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | r | 0.540 | 0.561 | +0.020 (IC -0.055 a +0.155) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | KGE | 0.411 | 0.494 | +0.083 (IC +0.007 a +0.166) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | NSE | 0.121 | 0.284 | +0.163 (IC -0.093 a +0.359) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | MAE | 4.260 mm/dia | 4.376 mm/dia | +0.115 mm/dia (IC -0.847 a +0.115) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | detecção ≥ 1 mm % | 81.579% | 84.211% | +2.632 pontos (IC +1.316 a +5.263) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | alarme falso ≥ 1 mm % | 30.476% | 28.889% | -1.587 pontos (IC -2.698 a -0.657) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | ETS ≥ 1 mm | 0.417 | 0.455 | +0.037 (IC +0.023 a +0.060) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | ETS ≥ 10 mm | 0.254 | 0.352 | +0.098 (IC -0.043 a +0.154) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | ETS ≥ 20 mm | 0.165 | 0.199 | +0.034 (IC -0.093 a +0.126) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | região | Sudeste | 3 | ETS ≥ 50 mm | 0.000 | -0.004 | -0.004 (IC -0.004 a +0.084) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | |viés| % | 21.788% | 2.707% | -19.081 pontos (IC -19.081 a -19.081) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | r | 0.603 | 0.721 | +0.118 (IC +0.118 a +0.118) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | KGE | 0.535 | 0.701 | +0.166 (IC +0.166 a +0.166) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | NSE | 0.121 | 0.480 | +0.359 (IC +0.359 a +0.359) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | MAE | 3.803 mm/dia | 2.975 mm/dia | -0.828 mm/dia (IC -0.828 a -0.828) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | detecção ≥ 1 mm % | 81.579% | 84.211% | +2.632 pontos (IC +2.632 a +2.632) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | alarme falso ≥ 1 mm % | 29.545% | 28.889% | -0.657 pontos (IC -0.657 a -0.657) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | ETS ≥ 1 mm | 0.463 | 0.485 | +0.023 (IC +0.023 a +0.023) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | ETS ≥ 10 mm | 0.395 | 0.352 | -0.043 (IC -0.043 a -0.043) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | ETS ≥ 20 mm | 0.165 | 0.290 | +0.126 (IC +0.126 a +0.126) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | subúmido úmido | 1 | ETS ≥ 50 mm | 0.245 | 0.330 | +0.084 (IC +0.084 a +0.084) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | |viés| % | 18.171% | 15.574% | -2.597 pontos (IC -4.454 a -0.740) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | r | 0.473 | 0.523 | +0.050 (IC -0.055 a +0.155) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | KGE | 0.383 | 0.456 | +0.073 (IC +0.007 a +0.139) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | NSE | 0.176 | 0.239 | +0.063 (IC -0.093 a +0.220) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | MAE | 4.825 mm/dia | 4.459 mm/dia | -0.366 mm/dia (IC -0.847 a +0.115) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | detecção ≥ 1 mm % | 82.500% | 85.789% | +3.289 pontos (IC +1.316 a +5.263) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | alarme falso ≥ 1 mm % | 32.070% | 29.545% | -2.524 pontos (IC -2.698 a -2.350) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | ETS ≥ 1 mm | 0.395 | 0.443 | +0.049 (IC +0.037 a +0.060) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | ETS ≥ 10 mm | 0.221 | 0.309 | +0.088 (IC +0.021 a +0.154) | 0.004 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | ETS ≥ 20 mm | 0.179 | 0.176 | -0.002 (IC -0.093 a +0.088) | 1.000 | pequeno | pequeno |
| P2A_quadro.csv | P2A | 2026 | decide | clima | úmido | 2 | ETS ≥ 50 mm | -0.002 | -0.005 | -0.003 (IC -0.004 a -0.002) | 0.004 | pequeno | pequeno |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | Brasil | Brasil | 3289 | |viés| % | 5.904% | 6.238% | +0.334 pontos (IC +0.128 a +0.466) | 0.022 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | Brasil | Brasil | 3289 | r | 0.757 | 0.736 | -0.022 (IC -0.026 a -0.018) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | Brasil | Brasil | 3289 | ETS ≥ 1 mm | 0.378 | 0.373 | -0.005 (IC -0.010 a -0.002) | 0.027 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Norte | 125 | |viés| % | 9.163% | 9.173% | +0.009 pontos (IC -0.159 a +0.241) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Norte | 125 | r | 0.719 | 0.712 | -0.007 (IC -0.017 a +0.004) | 0.304 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Norte | 125 | ETS ≥ 1 mm | 0.222 | 0.236 | +0.015 (IC +0.005 a +0.023) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Nordeste | 1100 | |viés| % | 8.186% | 8.210% | +0.025 pontos (IC -0.197 a +0.541) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Nordeste | 1100 | r | 0.699 | 0.669 | -0.030 (IC -0.037 a -0.024) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Nordeste | 1100 | ETS ≥ 1 mm | 0.323 | 0.320 | -0.004 (IC -0.008 a -0.001) | 0.040 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Centro-Oeste | 184 | |viés| % | 5.598% | 5.634% | +0.037 pontos (IC -0.499 a +0.172) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Centro-Oeste | 184 | r | 0.697 | 0.672 | -0.026 (IC -0.045 a -0.013) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Centro-Oeste | 184 | ETS ≥ 1 mm | 0.256 | 0.263 | +0.007 (IC +0.001 a +0.014) | 0.216 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Sudeste | 1193 | |viés| % | 4.675% | 4.786% | +0.111 pontos (IC -0.042 a +0.532) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Sudeste | 1193 | r | 0.790 | 0.774 | -0.016 (IC -0.019 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Sudeste | 1193 | ETS ≥ 1 mm | 0.423 | 0.414 | -0.009 (IC -0.013 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Sul | 687 | |viés| % | 5.693% | 5.822% | +0.129 pontos (IC -0.102 a +0.466) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Sul | 687 | r | 0.815 | 0.795 | -0.020 (IC -0.026 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | região | Sul | 687 | ETS ≥ 1 mm | 0.439 | 0.436 | -0.003 (IC -0.011 a +0.003) | 0.741 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | semiárido | 656 | |viés| % | 7.857% | 8.064% | +0.206 pontos (IC -0.276 a +0.682) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | semiárido | 656 | r | 0.699 | 0.668 | -0.031 (IC -0.041 a -0.025) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | semiárido | 656 | ETS ≥ 1 mm | 0.332 | 0.327 | -0.005 (IC -0.008 a -0.001) | 0.049 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | subúmido seco | 261 | |viés| % | 8.114% | 8.326% | +0.212 pontos (IC -0.269 a +1.119) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | subúmido seco | 261 | r | 0.717 | 0.690 | -0.027 (IC -0.043 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | subúmido seco | 261 | ETS ≥ 1 mm | 0.331 | 0.328 | -0.003 (IC -0.012 a +0.003) | 0.950 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | subúmido úmido | 1341 | |viés| % | 5.033% | 5.325% | +0.292 pontos (IC +0.035 a +0.492) | 0.190 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | subúmido úmido | 1341 | r | 0.772 | 0.755 | -0.017 (IC -0.021 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | subúmido úmido | 1341 | ETS ≥ 1 mm | 0.392 | 0.387 | -0.004 (IC -0.010 a +0.001) | 0.504 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | úmido | 937 | |viés| % | 5.831% | 6.062% | +0.231 pontos (IC -0.119 a +0.785) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | úmido | 937 | r | 0.789 | 0.774 | -0.015 (IC -0.020 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | úmido | 937 | ETS ≥ 1 mm | 0.412 | 0.408 | -0.004 (IC -0.011 a +0.000) | 0.295 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | muito úmido | 94 | |viés| % | 7.962% | 7.994% | +0.032 pontos (IC -1.545 a +1.072) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | muito úmido | 94 | r | 0.776 | 0.752 | -0.023 (IC -0.037 a -0.005) | 0.032 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · DJF | estação (aviso) | clima | muito úmido | 94 | ETS ≥ 1 mm | 0.371 | 0.377 | +0.005 (IC -0.019 a +0.019) | 0.950 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | Brasil | Brasil | 3291 | |viés| % | 6.502% | 6.851% | +0.349 pontos (IC +0.140 a +0.492) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | Brasil | Brasil | 3291 | r | 0.764 | 0.745 | -0.019 (IC -0.024 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | Brasil | Brasil | 3291 | ETS ≥ 1 mm | 0.411 | 0.402 | -0.009 (IC -0.012 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Norte | 125 | |viés| % | 6.361% | 6.282% | -0.078 pontos (IC -0.245 a +0.306) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Norte | 125 | r | 0.711 | 0.708 | -0.003 (IC -0.012 a +0.009) | 0.683 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Norte | 125 | ETS ≥ 1 mm | 0.233 | 0.240 | +0.007 (IC +0.001 a +0.021) | 0.160 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Nordeste | 1102 | |viés| % | 9.047% | 9.552% | +0.505 pontos (IC +0.204 a +1.070) | 0.027 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Nordeste | 1102 | r | 0.691 | 0.660 | -0.032 (IC -0.036 a -0.026) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Nordeste | 1102 | ETS ≥ 1 mm | 0.291 | 0.285 | -0.005 (IC -0.008 a -0.001) | 0.072 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Centro-Oeste | 183 | |viés| % | 7.997% | 8.005% | +0.008 pontos (IC -0.303 a +0.515) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Centro-Oeste | 183 | r | 0.718 | 0.684 | -0.034 (IC -0.043 a -0.021) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Centro-Oeste | 183 | ETS ≥ 1 mm | 0.375 | 0.373 | -0.001 (IC -0.005 a +0.010) | 0.960 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Sudeste | 1193 | |viés| % | 5.644% | 6.017% | +0.373 pontos (IC +0.052 a +0.787) | 0.114 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Sudeste | 1193 | r | 0.800 | 0.785 | -0.016 (IC -0.019 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Sudeste | 1193 | ETS ≥ 1 mm | 0.481 | 0.471 | -0.010 (IC -0.013 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Sul | 688 | |viés| % | 4.679% | 5.183% | +0.504 pontos (IC +0.198 a +0.808) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Sul | 688 | r | 0.855 | 0.842 | -0.013 (IC -0.017 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | região | Sul | 688 | ETS ≥ 1 mm | 0.495 | 0.489 | -0.006 (IC -0.011 a -0.001) | 0.114 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | semiárido | 656 | |viés| % | 8.740% | 9.657% | +0.917 pontos (IC +0.295 a +1.490) | 0.056 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | semiárido | 656 | r | 0.689 | 0.655 | -0.035 (IC -0.042 a -0.028) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | semiárido | 656 | ETS ≥ 1 mm | 0.299 | 0.292 | -0.007 (IC -0.011 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | subúmido seco | 261 | |viés| % | 8.898% | 9.813% | +0.915 pontos (IC +0.146 a +1.651) | 0.114 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | subúmido seco | 261 | r | 0.701 | 0.676 | -0.025 (IC -0.039 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | subúmido seco | 261 | ETS ≥ 1 mm | 0.322 | 0.312 | -0.010 (IC -0.019 a -0.001) | 0.114 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | subúmido úmido | 1341 | |viés| % | 5.793% | 6.122% | +0.329 pontos (IC +0.050 a +0.578) | 0.114 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | subúmido úmido | 1341 | r | 0.780 | 0.767 | -0.014 (IC -0.021 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | subúmido úmido | 1341 | ETS ≥ 1 mm | 0.450 | 0.443 | -0.008 (IC -0.013 a +0.000) | 0.160 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | úmido | 938 | |viés| % | 5.602% | 6.079% | +0.477 pontos (IC +0.084 a +0.646) | 0.112 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | úmido | 938 | r | 0.818 | 0.806 | -0.012 (IC -0.017 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | úmido | 938 | ETS ≥ 1 mm | 0.467 | 0.458 | -0.008 (IC -0.013 a -0.002) | 0.091 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | muito úmido | 95 | |viés| % | 9.752% | 9.426% | -0.326 pontos (IC -1.689 a +0.186) | 0.756 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | muito úmido | 95 | r | 0.790 | 0.780 | -0.011 (IC -0.031 a +0.006) | 0.542 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · MAM | estação (aviso) | clima | muito úmido | 95 | ETS ≥ 1 mm | 0.448 | 0.437 | -0.011 (IC -0.019 a +0.015) | 0.960 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | Brasil | Brasil | 3288 | |viés| % | 9.166% | 9.413% | +0.247 pontos (IC -0.031 a +0.540) | 0.770 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | Brasil | Brasil | 3288 | r | 0.790 | 0.778 | -0.012 (IC -0.021 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | Brasil | Brasil | 3292 | ETS ≥ 1 mm | 0.438 | 0.426 | -0.012 (IC -0.016 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Norte | 127 | |viés| % | 13.304% | 13.281% | -0.023 pontos (IC -0.282 a +0.043) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Norte | 127 | r | 0.692 | 0.686 | -0.006 (IC -0.021 a +0.003) | 0.711 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Norte | 127 | ETS ≥ 1 mm | 0.291 | 0.300 | +0.009 (IC -0.005 a +0.018) | 0.318 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Nordeste | 1097 | |viés| % | 18.023% | 18.373% | +0.350 pontos (IC -0.347 a +1.303) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Nordeste | 1097 | r | 0.655 | 0.621 | -0.034 (IC -0.043 a -0.027) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Nordeste | 1101 | ETS ≥ 1 mm | 0.283 | 0.270 | -0.013 (IC -0.019 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Centro-Oeste | 184 | |viés| % | 14.267% | 14.373% | +0.106 pontos (IC -0.000 a +1.140) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Centro-Oeste | 184 | r | 0.743 | 0.739 | -0.004 (IC -0.019 a +0.012) | 0.711 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Centro-Oeste | 184 | ETS ≥ 1 mm | 0.394 | 0.390 | -0.004 (IC -0.021 a +0.007) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Sudeste | 1193 | |viés| % | 6.805% | 7.091% | +0.286 pontos (IC +0.004 a +0.676) | 0.506 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Sudeste | 1193 | r | 0.850 | 0.840 | -0.010 (IC -0.016 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Sudeste | 1193 | ETS ≥ 1 mm | 0.527 | 0.516 | -0.010 (IC -0.017 a -0.005) | 0.016 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Sul | 687 | |viés| % | 4.921% | 4.872% | -0.049 pontos (IC -0.324 a +0.219) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Sul | 687 | r | 0.885 | 0.875 | -0.011 (IC -0.016 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | região | Sul | 687 | ETS ≥ 1 mm | 0.550 | 0.545 | -0.005 (IC -0.012 a -0.002) | 0.072 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | semiárido | 652 | |viés| % | 20.430% | 21.677% | +1.247 pontos (IC -0.285 a +2.753) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | semiárido | 652 | r | 0.636 | 0.597 | -0.039 (IC -0.053 a -0.025) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | semiárido | 655 | ETS ≥ 1 mm | 0.282 | 0.263 | -0.019 (IC -0.026 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | subúmido seco | 260 | |viés| % | 20.556% | 20.759% | +0.203 pontos (IC -1.075 a +2.690) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | subúmido seco | 260 | r | 0.666 | 0.636 | -0.029 (IC -0.048 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | subúmido seco | 261 | ETS ≥ 1 mm | 0.303 | 0.290 | -0.014 (IC -0.023 a -0.003) | 0.075 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | subúmido úmido | 1342 | |viés| % | 7.459% | 7.550% | +0.090 pontos (IC -0.172 a +0.523) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | subúmido úmido | 1342 | r | 0.827 | 0.819 | -0.008 (IC -0.015 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | subúmido úmido | 1342 | ETS ≥ 1 mm | 0.497 | 0.490 | -0.006 (IC -0.016 a -0.002) | 0.028 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | úmido | 940 | |viés| % | 5.974% | 6.111% | +0.136 pontos (IC -0.120 a +0.472) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | úmido | 940 | r | 0.852 | 0.843 | -0.010 (IC -0.017 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | úmido | 940 | ETS ≥ 1 mm | 0.517 | 0.508 | -0.009 (IC -0.012 a -0.001) | 0.112 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | muito úmido | 94 | |viés| % | 9.023% | 9.085% | +0.062 pontos (IC -1.381 a +1.519) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | muito úmido | 94 | r | 0.815 | 0.789 | -0.026 (IC -0.045 a +0.015) | 0.711 | aviso | aviso |
| P2_quadro.csv | P2 | 1961–1980 · JJA | estação (aviso) | clima | muito úmido | 94 | ETS ≥ 1 mm | 0.465 | 0.469 | +0.004 (IC -0.027 a +0.027) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | Brasil | Brasil | 3296 | |viés| % | 6.634% | 6.931% | +0.298 pontos (IC +0.094 a +0.512) | 0.050 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | Brasil | Brasil | 3296 | r | 0.778 | 0.761 | -0.017 (IC -0.020 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | Brasil | Brasil | 3302 | ETS ≥ 1 mm | 0.430 | 0.423 | -0.006 (IC -0.010 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Norte | 139 | |viés| % | 11.033% | 11.011% | -0.022 pontos (IC -0.257 a +0.063) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Norte | 139 | r | 0.699 | 0.695 | -0.004 (IC -0.014 a +0.008) | 0.616 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Norte | 139 | ETS ≥ 1 mm | 0.265 | 0.273 | +0.008 (IC -0.001 a +0.021) | 0.348 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Nordeste | 1091 | |viés| % | 12.768% | 13.684% | +0.916 pontos (IC +0.117 a +1.358) | 0.153 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Nordeste | 1091 | r | 0.692 | 0.663 | -0.029 (IC -0.037 a -0.022) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Nordeste | 1097 | ETS ≥ 1 mm | 0.320 | 0.310 | -0.010 (IC -0.015 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Centro-Oeste | 185 | |viés| % | 5.772% | 5.934% | +0.162 pontos (IC -0.252 a +0.407) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Centro-Oeste | 185 | r | 0.721 | 0.703 | -0.017 (IC -0.025 a -0.007) | 0.024 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Centro-Oeste | 185 | ETS ≥ 1 mm | 0.371 | 0.377 | +0.007 (IC -0.002 a +0.012) | 0.400 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Sudeste | 1193 | |viés| % | 4.862% | 5.116% | +0.254 pontos (IC +0.046 a +0.537) | 0.196 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Sudeste | 1193 | r | 0.817 | 0.806 | -0.012 (IC -0.018 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Sudeste | 1193 | ETS ≥ 1 mm | 0.498 | 0.490 | -0.008 (IC -0.013 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Sul | 688 | |viés| % | 4.652% | 5.027% | +0.375 pontos (IC +0.012 a +0.640) | 0.204 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Sul | 688 | r | 0.865 | 0.850 | -0.015 (IC -0.020 a -0.010) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | região | Sul | 688 | ETS ≥ 1 mm | 0.518 | 0.513 | -0.005 (IC -0.011 a +0.000) | 0.400 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | semiárido | 650 | |viés| % | 12.536% | 13.278% | +0.741 pontos (IC +0.081 a +1.762) | 0.184 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | semiárido | 650 | r | 0.694 | 0.663 | -0.031 (IC -0.044 a -0.022) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | semiárido | 654 | ETS ≥ 1 mm | 0.325 | 0.314 | -0.012 (IC -0.016 a -0.004) | 0.040 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | subúmido seco | 259 | |viés| % | 9.743% | 10.748% | +1.005 pontos (IC -0.000 a +2.339) | 0.252 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | subúmido seco | 259 | r | 0.713 | 0.707 | -0.006 (IC -0.036 a +0.001) | 0.339 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | subúmido seco | 261 | ETS ≥ 1 mm | 0.353 | 0.342 | -0.011 (IC -0.019 a +0.001) | 0.400 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | subúmido úmido | 1341 | |viés| % | 5.238% | 5.605% | +0.367 pontos (IC +0.120 a +0.583) | 0.033 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | subúmido úmido | 1341 | r | 0.797 | 0.779 | -0.018 (IC -0.021 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | subúmido úmido | 1341 | ETS ≥ 1 mm | 0.465 | 0.460 | -0.006 (IC -0.011 a +0.001) | 0.400 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | úmido | 950 | |viés| % | 5.528% | 5.948% | +0.420 pontos (IC +0.027 a +0.568) | 0.204 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | úmido | 950 | r | 0.826 | 0.810 | -0.017 (IC -0.019 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | úmido | 950 | ETS ≥ 1 mm | 0.478 | 0.467 | -0.010 (IC -0.012 a -0.002) | 0.063 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | muito úmido | 96 | |viés| % | 12.431% | 12.829% | +0.398 pontos (IC -0.932 a +1.489) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | muito úmido | 96 | r | 0.786 | 0.765 | -0.020 (IC -0.036 a +0.014) | 0.474 | aviso | aviso |
| P2_quadro.csv | P2 | 1961–1980 · SON | estação (aviso) | clima | muito úmido | 96 | ETS ≥ 1 mm | 0.433 | 0.434 | +0.001 (IC -0.022 a +0.026) | 0.893 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | |viés| % | 5.232% | 5.587% | +0.355 pontos (IC +0.204 a +0.511) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3276 | erro do p99 % | 35.347% | 21.559% | -13.788 pontos (IC -15.038 a -13.075) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3285 | erro do Rx1day % | 29.797% | 15.647% | -14.150 pontos (IC -15.297 a -13.521) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3285 | erro do R95p % | 9.661% | 18.229% | +8.568 pontos (IC +6.980 a +10.490) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | r | 0.778 | 0.761 | -0.017 (IC -0.023 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | KGE | 0.651 | 0.683 | +0.032 (IC +0.024 a +0.036) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | NSE | 0.595 | 0.563 | -0.031 (IC -0.041 a -0.027) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | MAE | 2.394 mm/dia | 2.479 mm/dia | +0.085 mm/dia (IC +0.067 a +0.104) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | detecção ≥ 1 mm % | 94.299% | 92.902% | -1.397 pontos (IC -1.546 a -1.258) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | alarme falso ≥ 1 mm % | 38.927% | 38.900% | -0.027 pontos (IC -0.328 a +0.264) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | ETS ≥ 1 mm | 0.446 | 0.439 | -0.007 (IC -0.010 a -0.003) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | ETS ≥ 10 mm | 0.453 | 0.435 | -0.018 (IC -0.022 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3287 | ETS ≥ 20 mm | 0.381 | 0.355 | -0.026 (IC -0.030 a -0.022) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | Brasil | Brasil | 3284 | ETS ≥ 50 mm | 0.184 | 0.262 | +0.078 (IC +0.072 a +0.084) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | |viés| % | 7.077% | 7.082% | +0.004 pontos (IC -0.059 a +0.046) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 125 | erro do p99 % | 46.049% | 27.660% | -18.389 pontos (IC -19.236 a -16.730) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | erro do Rx1day % | 43.040% | 24.151% | -18.889 pontos (IC -20.824 a -17.333) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | erro do R95p % | 14.479% | 12.308% | -2.171 pontos (IC -5.472 a +2.648) | 0.890 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | r | 0.728 | 0.722 | -0.006 (IC -0.010 a +0.004) | 0.228 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | KGE | 0.555 | 0.635 | +0.080 (IC +0.073 a +0.089) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | NSE | 0.520 | 0.516 | -0.004 (IC -0.017 a +0.011) | 0.616 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | MAE | 4.474 mm/dia | 4.398 mm/dia | -0.076 mm/dia (IC -0.141 a +0.007) | 0.186 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | detecção ≥ 1 mm % | 96.340% | 95.599% | -0.741 pontos (IC -1.348 a -0.561) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | alarme falso ≥ 1 mm % | 40.436% | 39.261% | -1.175 pontos (IC -1.308 a -0.445) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | ETS ≥ 1 mm | 0.333 | 0.347 | +0.014 (IC +0.004 a +0.017) | 0.077 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | ETS ≥ 10 mm | 0.390 | 0.376 | -0.014 (IC -0.020 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | ETS ≥ 20 mm | 0.311 | 0.293 | -0.017 (IC -0.024 a -0.004) | 0.022 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Norte | 124 | ETS ≥ 50 mm | 0.087 | 0.211 | +0.124 (IC +0.103 a +0.145) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | |viés| % | 8.154% | 8.423% | +0.269 pontos (IC -0.210 a +0.693) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1089 | erro do p99 % | 45.805% | 30.226% | -15.579 pontos (IC -16.134 a -14.942) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1097 | erro do Rx1day % | 36.198% | 19.644% | -16.555 pontos (IC -17.552 a -15.831) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1097 | erro do R95p % | 13.148% | 24.876% | +11.729 pontos (IC +9.537 a +14.226) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | r | 0.711 | 0.681 | -0.029 (IC -0.033 a -0.024) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | KGE | 0.552 | 0.573 | +0.021 (IC +0.014 a +0.027) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | NSE | 0.493 | 0.443 | -0.050 (IC -0.057 a -0.043) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | MAE | 2.198 mm/dia | 2.282 mm/dia | +0.084 mm/dia (IC +0.052 a +0.113) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | detecção ≥ 1 mm % | 92.654% | 90.463% | -2.192 pontos (IC -2.423 a -1.847) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | alarme falso ≥ 1 mm % | 52.056% | 52.150% | +0.094 pontos (IC -0.267 a +0.388) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | ETS ≥ 1 mm | 0.348 | 0.343 | -0.006 (IC -0.011 a -0.002) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | ETS ≥ 10 mm | 0.362 | 0.338 | -0.024 (IC -0.029 a -0.020) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1100 | ETS ≥ 20 mm | 0.288 | 0.258 | -0.030 (IC -0.037 a -0.027) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Nordeste | 1097 | ETS ≥ 50 mm | 0.117 | 0.187 | +0.071 (IC +0.063 a +0.078) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | |viés| % | 5.856% | 5.868% | +0.013 pontos (IC -0.232 a +0.295) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 183 | erro do p99 % | 41.866% | 19.946% | -21.920 pontos (IC -22.960 a -20.067) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | erro do Rx1day % | 36.759% | 15.327% | -21.432 pontos (IC -23.118 a -20.047) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | erro do R95p % | 10.167% | 25.584% | +15.417 pontos (IC +11.367 a +20.656) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | r | 0.738 | 0.712 | -0.026 (IC -0.035 a -0.016) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | KGE | 0.596 | 0.647 | +0.051 (IC +0.045 a +0.076) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | NSE | 0.535 | 0.478 | -0.057 (IC -0.072 a -0.034) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | MAE | 3.252 mm/dia | 3.326 mm/dia | +0.074 mm/dia (IC +0.013 a +0.151) | 0.075 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | detecção ≥ 1 mm % | 95.226% | 94.129% | -1.097 pontos (IC -1.417 a -0.813) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | alarme falso ≥ 1 mm % | 40.736% | 40.016% | -0.720 pontos (IC -1.128 a -0.359) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | ETS ≥ 1 mm | 0.419 | 0.426 | +0.006 (IC -0.002 a +0.009) | 0.336 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | ETS ≥ 10 mm | 0.414 | 0.401 | -0.013 (IC -0.026 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | ETS ≥ 20 mm | 0.324 | 0.281 | -0.043 (IC -0.049 a -0.032) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Centro-Oeste | 184 | ETS ≥ 50 mm | 0.117 | 0.228 | +0.111 (IC +0.096 a +0.120) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | |viés| % | 4.057% | 4.498% | +0.441 pontos (IC +0.106 a +0.763) | 0.080 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | erro do p99 % | 31.233% | 19.682% | -11.551 pontos (IC -12.248 a -11.039) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1193 | erro do Rx1day % | 27.305% | 15.189% | -12.115 pontos (IC -12.790 a -11.643) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1193 | erro do R95p % | 6.887% | 12.437% | +5.549 pontos (IC +3.715 a +7.052) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | r | 0.813 | 0.799 | -0.014 (IC -0.018 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | KGE | 0.704 | 0.721 | +0.017 (IC +0.013 a +0.022) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | NSE | 0.656 | 0.628 | -0.028 (IC -0.032 a -0.021) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | MAE | 2.330 mm/dia | 2.416 mm/dia | +0.086 mm/dia (IC +0.061 a +0.107) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | detecção ≥ 1 mm % | 94.429% | 93.269% | -1.160 pontos (IC -1.383 a -0.955) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | alarme falso ≥ 1 mm % | 33.145% | 33.548% | +0.403 pontos (IC -0.006 a +0.668) | 0.504 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | ETS ≥ 1 mm | 0.512 | 0.503 | -0.009 (IC -0.012 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | ETS ≥ 10 mm | 0.508 | 0.494 | -0.015 (IC -0.019 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | ETS ≥ 20 mm | 0.429 | 0.408 | -0.021 (IC -0.025 a -0.017) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sudeste | 1192 | ETS ≥ 50 mm | 0.224 | 0.285 | +0.060 (IC +0.051 a +0.070) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | |viés| % | 4.030% | 4.230% | +0.200 pontos (IC -0.009 a +0.448) | 0.378 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | erro do p99 % | 25.614% | 12.435% | -13.179 pontos (IC -13.705 a -12.255) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | erro do Rx1day % | 20.706% | 9.835% | -10.871 pontos (IC -11.771 a -9.892) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | erro do R95p % | 9.146% | 23.549% | +14.403 pontos (IC +12.385 a +15.445) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | r | 0.853 | 0.837 | -0.015 (IC -0.018 a -0.010) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | KGE | 0.761 | 0.788 | +0.028 (IC +0.023 a +0.036) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | NSE | 0.722 | 0.694 | -0.028 (IC -0.037 a -0.021) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | MAE | 2.408 mm/dia | 2.499 mm/dia | +0.090 mm/dia (IC +0.062 a +0.138) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | detecção ≥ 1 mm % | 94.727% | 93.382% | -1.345 pontos (IC -1.590 a -1.185) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | alarme falso ≥ 1 mm % | 34.339% | 34.255% | -0.083 pontos (IC -0.411 a +0.306) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | ETS ≥ 1 mm | 0.504 | 0.497 | -0.008 (IC -0.011 a -0.000) | 0.152 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | ETS ≥ 10 mm | 0.558 | 0.541 | -0.017 (IC -0.021 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | ETS ≥ 20 mm | 0.505 | 0.476 | -0.029 (IC -0.034 a -0.021) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | região | Sul | 687 | ETS ≥ 50 mm | 0.317 | 0.383 | +0.066 (IC +0.041 a +0.078) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | |viés| % | 7.707% | 8.204% | +0.497 pontos (IC +0.007 a +1.068) | 0.294 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 646 | erro do p99 % | 46.875% | 31.750% | -15.125 pontos (IC -15.920 a -14.471) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 652 | erro do Rx1day % | 36.906% | 20.878% | -16.028 pontos (IC -17.285 a -15.096) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 652 | erro do R95p % | 13.074% | 25.000% | +11.926 pontos (IC +8.309 a +15.904) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | r | 0.708 | 0.676 | -0.032 (IC -0.037 a -0.026) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | KGE | 0.547 | 0.561 | +0.014 (IC +0.008 a +0.023) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | NSE | 0.491 | 0.438 | -0.052 (IC -0.063 a -0.046) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | MAE | 1.851 mm/dia | 1.929 mm/dia | +0.078 mm/dia (IC +0.056 a +0.114) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | detecção ≥ 1 mm % | 92.187% | 89.679% | -2.508 pontos (IC -3.060 a -1.970) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | alarme falso ≥ 1 mm % | 54.414% | 54.620% | +0.207 pontos (IC -0.235 a +0.673) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | ETS ≥ 1 mm | 0.351 | 0.343 | -0.008 (IC -0.013 a -0.003) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | ETS ≥ 10 mm | 0.360 | 0.337 | -0.024 (IC -0.033 a -0.020) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 656 | ETS ≥ 20 mm | 0.285 | 0.255 | -0.030 (IC -0.039 a -0.026) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | semiárido | 654 | ETS ≥ 50 mm | 0.110 | 0.178 | +0.068 (IC +0.060 a +0.074) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | |viés| % | 7.630% | 8.126% | +0.497 pontos (IC -0.528 a +1.047) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 260 | erro do p99 % | 43.537% | 29.448% | -14.090 pontos (IC -15.672 a -12.687) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | erro do Rx1day % | 35.720% | 19.553% | -16.167 pontos (IC -17.696 a -13.780) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | erro do R95p % | 11.578% | 23.505% | +11.927 pontos (IC +6.973 a +15.758) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | r | 0.725 | 0.705 | -0.020 (IC -0.036 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | KGE | 0.581 | 0.594 | +0.013 (IC +0.003 a +0.033) | 0.022 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | NSE | 0.518 | 0.480 | -0.038 (IC -0.061 a -0.026) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | MAE | 2.338 mm/dia | 2.413 mm/dia | +0.075 mm/dia (IC +0.033 a +0.159) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | detecção ≥ 1 mm % | 93.581% | 91.667% | -1.915 pontos (IC -2.452 a -1.366) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | alarme falso ≥ 1 mm % | 47.686% | 48.040% | +0.355 pontos (IC -0.402 a +1.093) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | ETS ≥ 1 mm | 0.380 | 0.377 | -0.003 (IC -0.015 a +0.001) | 0.336 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | ETS ≥ 10 mm | 0.389 | 0.361 | -0.028 (IC -0.036 a -0.019) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 261 | ETS ≥ 20 mm | 0.304 | 0.281 | -0.023 (IC -0.037 a -0.020) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido seco | 260 | ETS ≥ 50 mm | 0.116 | 0.189 | +0.073 (IC +0.063 a +0.084) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | |viés| % | 4.335% | 4.730% | +0.395 pontos (IC +0.115 a +0.592) | 0.080 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1339 | erro do p99 % | 33.340% | 19.783% | -13.557 pontos (IC -15.128 a -12.691) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1341 | erro do Rx1day % | 28.856% | 14.581% | -14.275 pontos (IC -15.715 a -13.232) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1341 | erro do R95p % | 8.074% | 15.552% | +7.478 pontos (IC +5.701 a +9.184) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | r | 0.798 | 0.783 | -0.016 (IC -0.020 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | KGE | 0.682 | 0.708 | +0.025 (IC +0.020 a +0.040) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | NSE | 0.628 | 0.601 | -0.027 (IC -0.037 a -0.023) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | MAE | 2.483 mm/dia | 2.553 mm/dia | +0.070 mm/dia (IC +0.052 a +0.109) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | detecção ≥ 1 mm % | 94.602% | 93.401% | -1.201 pontos (IC -1.429 a -1.024) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | alarme falso ≥ 1 mm % | 35.970% | 36.003% | +0.033 pontos (IC -0.459 a +0.559) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | ETS ≥ 1 mm | 0.486 | 0.480 | -0.006 (IC -0.011 a -0.001) | 0.145 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | ETS ≥ 10 mm | 0.481 | 0.464 | -0.016 (IC -0.022 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | ETS ≥ 20 mm | 0.405 | 0.379 | -0.027 (IC -0.031 a -0.021) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | subúmido úmido | 1340 | ETS ≥ 50 mm | 0.198 | 0.274 | +0.077 (IC +0.067 a +0.089) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | |viés| % | 4.585% | 4.932% | +0.347 pontos (IC +0.011 a +0.535) | 0.272 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 937 | erro do p99 % | 28.762% | 15.877% | -12.885 pontos (IC -13.782 a -12.193) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 937 | erro do Rx1day % | 24.014% | 12.346% | -11.668 pontos (IC -12.905 a -11.130) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 937 | erro do R95p % | 9.268% | 18.650% | +9.382 pontos (IC +6.508 a +12.625) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | r | 0.822 | 0.807 | -0.015 (IC -0.018 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | KGE | 0.717 | 0.742 | +0.025 (IC +0.020 a +0.033) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | NSE | 0.667 | 0.641 | -0.026 (IC -0.033 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | MAE | 2.666 mm/dia | 2.747 mm/dia | +0.081 mm/dia (IC +0.045 a +0.118) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | detecção ≥ 1 mm % | 94.568% | 93.421% | -1.148 pontos (IC -1.331 a -0.957) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | alarme falso ≥ 1 mm % | 34.632% | 34.465% | -0.167 pontos (IC -0.437 a +0.250) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | ETS ≥ 1 mm | 0.483 | 0.476 | -0.007 (IC -0.009 a -0.002) | 0.096 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | ETS ≥ 10 mm | 0.510 | 0.494 | -0.016 (IC -0.022 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | ETS ≥ 20 mm | 0.455 | 0.429 | -0.026 (IC -0.029 a -0.015) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | úmido | 936 | ETS ≥ 50 mm | 0.264 | 0.337 | +0.072 (IC +0.060 a +0.084) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | |viés| % | 8.686% | 8.839% | +0.153 pontos (IC -1.056 a +0.764) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | erro do p99 % | 31.392% | 19.460% | -11.932 pontos (IC -17.794 a -11.015) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | erro do Rx1day % | 29.282% | 20.389% | -8.893 pontos (IC -13.317 a -6.700) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | erro do R95p % | 13.478% | 14.578% | +1.100 pontos (IC -2.243 a +6.180) | 0.890 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | r | 0.799 | 0.785 | -0.014 (IC -0.047 a +0.004) | 0.228 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | KGE | 0.649 | 0.691 | +0.042 (IC +0.020 a +0.084) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | NSE | 0.621 | 0.593 | -0.029 (IC -0.080 a +0.012) | 0.572 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | MAE | 4.349 mm/dia | 4.485 mm/dia | +0.136 mm/dia (IC -0.139 a +0.266) | 0.444 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | detecção ≥ 1 mm % | 94.864% | 93.500% | -1.364 pontos (IC -1.686 a -0.585) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | alarme falso ≥ 1 mm % | 30.648% | 30.333% | -0.316 pontos (IC -1.397 a +0.431) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | ETS ≥ 1 mm | 0.455 | 0.443 | -0.011 (IC -0.019 a +0.019) | 0.858 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | ETS ≥ 10 mm | 0.462 | 0.447 | -0.016 (IC -0.036 a +0.000) | 0.052 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | ETS ≥ 20 mm | 0.423 | 0.391 | -0.033 (IC -0.056 a -0.009) | 0.022 | veto | veto |
| P2_quadro.csv | P2 | 1961–1980 | decide | clima | muito úmido | 94 | ETS ≥ 50 mm | 0.251 | 0.315 | +0.064 (IC +0.024 a +0.116) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | Brasil | Brasil | 3440 | |viés| % | 5.951% | 6.146% | +0.196 pontos (IC +0.007 a +0.315) | 0.451 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | Brasil | Brasil | 3440 | r | 0.763 | 0.745 | -0.019 (IC -0.023 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | Brasil | Brasil | 3443 | ETS ≥ 1 mm | 0.380 | 0.373 | -0.007 (IC -0.008 a -0.001) | 0.080 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Norte | 296 | |viés| % | 7.123% | 7.215% | +0.091 pontos (IC -0.268 a +0.263) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Norte | 296 | r | 0.670 | 0.664 | -0.006 (IC -0.013 a -0.000) | 0.038 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Norte | 296 | ETS ≥ 1 mm | 0.192 | 0.202 | +0.010 (IC +0.004 a +0.014) | 0.022 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Nordeste | 1122 | |viés| % | 9.958% | 10.184% | +0.226 pontos (IC -0.151 a +0.717) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Nordeste | 1122 | r | 0.715 | 0.692 | -0.023 (IC -0.032 a -0.019) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Nordeste | 1125 | ETS ≥ 1 mm | 0.340 | 0.334 | -0.006 (IC -0.010 a -0.001) | 0.184 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Centro-Oeste | 257 | |viés| % | 5.521% | 5.691% | +0.170 pontos (IC -0.259 a +0.417) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Centro-Oeste | 257 | r | 0.682 | 0.658 | -0.024 (IC -0.031 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Centro-Oeste | 257 | ETS ≥ 1 mm | 0.238 | 0.242 | +0.004 (IC +0.001 a +0.013) | 0.184 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Sudeste | 1084 | |viés| % | 4.252% | 4.368% | +0.115 pontos (IC -0.062 a +0.356) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Sudeste | 1084 | r | 0.812 | 0.795 | -0.016 (IC -0.018 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Sudeste | 1084 | ETS ≥ 1 mm | 0.442 | 0.436 | -0.006 (IC -0.010 a -0.002) | 0.117 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Sul | 681 | |viés| % | 4.273% | 4.466% | +0.193 pontos (IC -0.022 a +0.424) | 0.700 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Sul | 681 | r | 0.804 | 0.786 | -0.017 (IC -0.025 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | região | Sul | 681 | ETS ≥ 1 mm | 0.413 | 0.409 | -0.004 (IC -0.011 a +0.001) | 0.387 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | semiárido | 695 | |viés| % | 10.309% | 10.758% | +0.449 pontos (IC -0.297 a +0.705) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | semiárido | 695 | r | 0.711 | 0.686 | -0.025 (IC -0.036 a -0.020) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | semiárido | 696 | ETS ≥ 1 mm | 0.348 | 0.340 | -0.008 (IC -0.013 a -0.001) | 0.184 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | subúmido seco | 272 | |viés| % | 8.139% | 8.879% | +0.741 pontos (IC -0.090 a +1.379) | 0.963 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | subúmido seco | 272 | r | 0.725 | 0.702 | -0.024 (IC -0.039 a -0.009) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | subúmido seco | 272 | ETS ≥ 1 mm | 0.343 | 0.338 | -0.005 (IC -0.018 a +0.006) | 0.644 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | subúmido úmido | 1329 | |viés| % | 4.615% | 4.688% | +0.074 pontos (IC -0.079 a +0.265) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | subúmido úmido | 1329 | r | 0.783 | 0.764 | -0.019 (IC -0.024 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | subúmido úmido | 1330 | ETS ≥ 1 mm | 0.398 | 0.393 | -0.005 (IC -0.008 a +0.001) | 0.380 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | úmido | 1008 | |viés| % | 5.177% | 5.282% | +0.105 pontos (IC -0.104 a +0.507) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | úmido | 1008 | r | 0.780 | 0.762 | -0.018 (IC -0.026 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | úmido | 1009 | ETS ≥ 1 mm | 0.389 | 0.384 | -0.005 (IC -0.013 a -0.001) | 0.200 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | muito úmido | 136 | |viés| % | 8.495% | 8.636% | +0.141 pontos (IC -0.388 a +0.997) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | muito úmido | 136 | r | 0.733 | 0.719 | -0.014 (IC -0.035 a -0.004) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · DJF | estação (aviso) | clima | muito úmido | 136 | ETS ≥ 1 mm | 0.311 | 0.324 | +0.013 (IC -0.010 a +0.029) | 0.644 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | Brasil | Brasil | 3460 | |viés| % | 6.158% | 6.500% | +0.341 pontos (IC +0.107 a +0.455) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | Brasil | Brasil | 3460 | r | 0.782 | 0.766 | -0.016 (IC -0.019 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | Brasil | Brasil | 3461 | ETS ≥ 1 mm | 0.417 | 0.412 | -0.005 (IC -0.008 a -0.001) | 0.088 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Norte | 297 | |viés| % | 7.597% | 7.566% | -0.031 pontos (IC -0.290 a +0.099) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Norte | 297 | r | 0.671 | 0.662 | -0.009 (IC -0.015 a -0.002) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Norte | 297 | ETS ≥ 1 mm | 0.195 | 0.203 | +0.008 (IC +0.005 a +0.015) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Nordeste | 1128 | |viés| % | 9.515% | 9.769% | +0.254 pontos (IC -0.022 a +0.857) | 0.720 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Nordeste | 1128 | r | 0.734 | 0.712 | -0.021 (IC -0.030 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Nordeste | 1129 | ETS ≥ 1 mm | 0.338 | 0.333 | -0.006 (IC -0.009 a -0.001) | 0.105 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Centro-Oeste | 256 | |viés| % | 6.726% | 6.748% | +0.022 pontos (IC -0.304 a +0.308) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Centro-Oeste | 256 | r | 0.708 | 0.684 | -0.024 (IC -0.034 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Centro-Oeste | 256 | ETS ≥ 1 mm | 0.358 | 0.362 | +0.004 (IC -0.001 a +0.010) | 0.608 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Sudeste | 1093 | |viés| % | 4.829% | 5.053% | +0.224 pontos (IC -0.051 a +0.571) | 0.720 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Sudeste | 1093 | r | 0.829 | 0.818 | -0.011 (IC -0.016 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Sudeste | 1093 | ETS ≥ 1 mm | 0.502 | 0.492 | -0.010 (IC -0.012 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Sul | 686 | |viés| % | 4.528% | 4.703% | +0.176 pontos (IC -0.037 a +0.478) | 0.720 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Sul | 686 | r | 0.860 | 0.845 | -0.015 (IC -0.019 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | região | Sul | 686 | ETS ≥ 1 mm | 0.480 | 0.471 | -0.008 (IC -0.012 a -0.003) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | semiárido | 699 | |viés| % | 10.318% | 10.261% | -0.057 pontos (IC -0.294 a +0.646) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | semiárido | 699 | r | 0.733 | 0.712 | -0.021 (IC -0.035 a -0.014) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | semiárido | 699 | ETS ≥ 1 mm | 0.351 | 0.346 | -0.006 (IC -0.014 a -0.000) | 0.175 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | subúmido seco | 272 | |viés| % | 8.714% | 9.478% | +0.764 pontos (IC -0.159 a +1.621) | 0.720 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | subúmido seco | 272 | r | 0.746 | 0.728 | -0.018 (IC -0.034 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | subúmido seco | 272 | ETS ≥ 1 mm | 0.358 | 0.356 | -0.002 (IC -0.013 a +0.004) | 0.944 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | subúmido úmido | 1338 | |viés| % | 4.988% | 5.172% | +0.184 pontos (IC -0.033 a +0.460) | 0.720 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | subúmido úmido | 1338 | r | 0.798 | 0.780 | -0.018 (IC -0.023 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | subúmido úmido | 1338 | ETS ≥ 1 mm | 0.456 | 0.452 | -0.004 (IC -0.009 a +0.001) | 0.608 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | úmido | 1014 | |viés| % | 5.406% | 5.606% | +0.200 pontos (IC +0.032 a +0.587) | 0.160 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | úmido | 1014 | r | 0.821 | 0.809 | -0.013 (IC -0.019 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | úmido | 1015 | ETS ≥ 1 mm | 0.449 | 0.441 | -0.007 (IC -0.014 a -0.003) | 0.144 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | muito úmido | 137 | |viés| % | 9.614% | 9.955% | +0.341 pontos (IC -0.303 a +1.097) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | muito úmido | 137 | r | 0.748 | 0.737 | -0.010 (IC -0.026 a +0.004) | 0.162 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · MAM | estação (aviso) | clima | muito úmido | 137 | ETS ≥ 1 mm | 0.283 | 0.296 | +0.013 (IC -0.008 a +0.033) | 0.944 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | Brasil | Brasil | 3377 | |viés| % | 8.983% | 9.347% | +0.365 pontos (IC +0.160 a +0.603) | 0.022 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | Brasil | Brasil | 3377 | r | 0.803 | 0.791 | -0.012 (IC -0.015 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | Brasil | Brasil | 3448 | ETS ≥ 1 mm | 0.440 | 0.432 | -0.007 (IC -0.011 a -0.003) | 0.030 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Norte | 296 | |viés| % | 12.242% | 12.159% | -0.083 pontos (IC -0.304 a +0.156) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Norte | 296 | r | 0.645 | 0.643 | -0.002 (IC -0.011 a +0.007) | 0.717 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Norte | 297 | ETS ≥ 1 mm | 0.245 | 0.251 | +0.006 (IC +0.001 a +0.012) | 0.224 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Nordeste | 1049 | |viés| % | 20.485% | 21.047% | +0.561 pontos (IC +0.038 a +1.636) | 0.310 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Nordeste | 1049 | r | 0.683 | 0.663 | -0.020 (IC -0.029 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Nordeste | 1116 | ETS ≥ 1 mm | 0.289 | 0.280 | -0.009 (IC -0.014 a -0.002) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Centro-Oeste | 259 | |viés| % | 10.717% | 11.160% | +0.442 pontos (IC -0.000 a +1.024) | 0.904 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Centro-Oeste | 259 | r | 0.752 | 0.748 | -0.004 (IC -0.016 a +0.008) | 0.717 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Centro-Oeste | 259 | ETS ≥ 1 mm | 0.417 | 0.419 | +0.002 (IC -0.005 a +0.012) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Sudeste | 1083 | |viés| % | 6.076% | 6.236% | +0.160 pontos (IC -0.131 a +0.509) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Sudeste | 1083 | r | 0.872 | 0.866 | -0.007 (IC -0.014 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Sudeste | 1086 | ETS ≥ 1 mm | 0.570 | 0.564 | -0.006 (IC -0.015 a -0.003) | 0.036 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Sul | 690 | |viés| % | 4.188% | 4.399% | +0.210 pontos (IC +0.019 a +0.439) | 0.324 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Sul | 690 | r | 0.893 | 0.885 | -0.009 (IC -0.014 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | região | Sul | 690 | ETS ≥ 1 mm | 0.560 | 0.551 | -0.009 (IC -0.014 a -0.003) | 0.048 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | semiárido | 633 | |viés| % | 26.984% | 28.641% | +1.657 pontos (IC -0.452 a +3.495) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | semiárido | 633 | r | 0.660 | 0.628 | -0.032 (IC -0.040 a -0.014) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | semiárido | 686 | ETS ≥ 1 mm | 0.279 | 0.270 | -0.009 (IC -0.026 a -0.000) | 0.224 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | subúmido seco | 253 | |viés| % | 19.094% | 20.125% | +1.032 pontos (IC -1.139 a +2.206) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | subúmido seco | 253 | r | 0.723 | 0.702 | -0.021 (IC -0.035 a -0.003) | 0.100 | aviso | aviso |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | subúmido seco | 269 | ETS ≥ 1 mm | 0.338 | 0.331 | -0.007 (IC -0.020 a +0.004) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | subúmido úmido | 1335 | |viés| % | 6.665% | 6.831% | +0.166 pontos (IC -0.104 a +0.471) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | subúmido úmido | 1335 | r | 0.843 | 0.834 | -0.010 (IC -0.016 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | subúmido úmido | 1336 | ETS ≥ 1 mm | 0.503 | 0.498 | -0.005 (IC -0.010 a -0.000) | 0.224 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | úmido | 1021 | |viés| % | 5.910% | 6.109% | +0.200 pontos (IC -0.129 a +0.498) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | úmido | 1021 | r | 0.854 | 0.841 | -0.013 (IC -0.016 a -0.005) | 0.050 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | úmido | 1022 | ETS ≥ 1 mm | 0.510 | 0.505 | -0.005 (IC -0.013 a -0.000) | 0.224 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | muito úmido | 135 | |viés| % | 11.667% | 11.504% | -0.163 pontos (IC -0.921 a +1.470) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | muito úmido | 135 | r | 0.735 | 0.722 | -0.013 (IC -0.025 a +0.005) | 0.717 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · JJA | estação (aviso) | clima | muito úmido | 135 | ETS ≥ 1 mm | 0.350 | 0.343 | -0.007 (IC -0.016 a +0.030) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | Brasil | Brasil | 3417 | |viés| % | 7.192% | 7.407% | +0.215 pontos (IC +0.025 a +0.406) | 0.240 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | Brasil | Brasil | 3417 | r | 0.783 | 0.768 | -0.015 (IC -0.019 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | Brasil | Brasil | 3488 | ETS ≥ 1 mm | 0.421 | 0.415 | -0.005 (IC -0.010 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Norte | 300 | |viés| % | 9.422% | 9.530% | +0.108 pontos (IC -0.114 a +0.463) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Norte | 300 | r | 0.665 | 0.657 | -0.008 (IC -0.017 a -0.001) | 0.068 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Norte | 300 | ETS ≥ 1 mm | 0.245 | 0.252 | +0.007 (IC +0.001 a +0.011) | 0.063 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Nordeste | 1065 | |viés| % | 19.816% | 20.360% | +0.544 pontos (IC +0.000 a +1.706) | 0.400 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Nordeste | 1065 | r | 0.688 | 0.659 | -0.029 (IC -0.042 a -0.022) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Nordeste | 1136 | ETS ≥ 1 mm | 0.309 | 0.299 | -0.010 (IC -0.014 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Centro-Oeste | 263 | |viés| % | 5.698% | 5.657% | -0.041 pontos (IC -0.172 a +0.453) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Centro-Oeste | 263 | r | 0.710 | 0.689 | -0.021 (IC -0.032 a -0.015) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Centro-Oeste | 263 | ETS ≥ 1 mm | 0.346 | 0.346 | -0.001 (IC -0.005 a +0.008) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Sudeste | 1098 | |viés| % | 4.678% | 4.818% | +0.140 pontos (IC -0.096 a +0.444) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Sudeste | 1098 | r | 0.842 | 0.829 | -0.014 (IC -0.017 a -0.010) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Sudeste | 1098 | ETS ≥ 1 mm | 0.532 | 0.524 | -0.008 (IC -0.010 a -0.002) | 0.066 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Sul | 691 | |viés| % | 4.265% | 4.668% | +0.403 pontos (IC +0.044 a +0.602) | 0.240 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Sul | 691 | r | 0.866 | 0.852 | -0.014 (IC -0.018 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | região | Sul | 691 | ETS ≥ 1 mm | 0.522 | 0.515 | -0.007 (IC -0.013 a -0.002) | 0.056 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | semiárido | 654 | |viés| % | 22.315% | 23.042% | +0.727 pontos (IC -0.385 a +1.900) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | semiárido | 654 | r | 0.683 | 0.647 | -0.036 (IC -0.052 a -0.025) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | semiárido | 711 | ETS ≥ 1 mm | 0.309 | 0.298 | -0.011 (IC -0.019 a -0.003) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | subúmido seco | 264 | |viés| % | 13.182% | 13.238% | +0.056 pontos (IC -1.034 a +2.115) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | subúmido seco | 264 | r | 0.721 | 0.700 | -0.022 (IC -0.036 a -0.007) | 0.012 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | subúmido seco | 271 | ETS ≥ 1 mm | 0.348 | 0.351 | +0.003 (IC -0.017 a +0.006) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | subúmido úmido | 1340 | |viés| % | 4.850% | 5.088% | +0.238 pontos (IC -0.146 a +0.345) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | subúmido úmido | 1340 | r | 0.809 | 0.793 | -0.016 (IC -0.021 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | subúmido úmido | 1346 | ETS ≥ 1 mm | 0.479 | 0.473 | -0.006 (IC -0.011 a -0.000) | 0.160 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | úmido | 1021 | |viés| % | 5.442% | 5.718% | +0.276 pontos (IC +0.099 a +0.555) | 0.055 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | úmido | 1021 | r | 0.827 | 0.810 | -0.017 (IC -0.024 a -0.009) | 0.012 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | úmido | 1022 | ETS ≥ 1 mm | 0.478 | 0.465 | -0.013 (IC -0.018 a -0.001) | 0.140 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | muito úmido | 138 | |viés| % | 14.163% | 14.466% | +0.303 pontos (IC -0.350 a +2.804) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | muito úmido | 138 | r | 0.758 | 0.752 | -0.006 (IC -0.024 a +0.013) | 0.522 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 · SON | estação (aviso) | clima | muito úmido | 138 | ETS ≥ 1 mm | 0.311 | 0.333 | +0.022 (IC -0.011 a +0.036) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3429 | |viés| % | 5.167% | 5.327% | +0.161 pontos (IC +0.054 a +0.297) | 0.066 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3200 | erro do p99 % | 33.784% | 19.750% | -14.034 pontos (IC -15.457 a -13.182) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3387 | erro do Rx1day % | 28.250% | 14.459% | -13.791 pontos (IC -15.228 a -13.018) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3383 | erro do R95p % | 9.936% | 19.922% | +9.986 pontos (IC +8.456 a +11.482) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3429 | r | 0.788 | 0.769 | -0.019 (IC -0.022 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3429 | KGE | 0.663 | 0.696 | +0.034 (IC +0.027 a +0.041) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3429 | NSE | 0.611 | 0.576 | -0.036 (IC -0.041 a -0.028) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3430 | MAE | 2.347 mm/dia | 2.447 mm/dia | +0.100 mm/dia (IC +0.072 a +0.114) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3429 | detecção ≥ 1 mm % | 94.809% | 93.469% | -1.339 pontos (IC -1.451 a -1.217) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3430 | alarme falso ≥ 1 mm % | 39.149% | 39.006% | -0.143 pontos (IC -0.366 a +0.037) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3430 | ETS ≥ 1 mm | 0.446 | 0.441 | -0.005 (IC -0.008 a -0.002) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3430 | ETS ≥ 10 mm | 0.463 | 0.442 | -0.021 (IC -0.023 a -0.016) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3430 | ETS ≥ 20 mm | 0.394 | 0.365 | -0.029 (IC -0.034 a -0.025) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | Brasil | Brasil | 3417 | ETS ≥ 50 mm | 0.210 | 0.283 | +0.072 (IC +0.062 a +0.083) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | |viés| % | 6.061% | 6.046% | -0.016 pontos (IC -0.159 a +0.255) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 299 | erro do p99 % | 48.343% | 31.139% | -17.204 pontos (IC -17.711 a -16.419) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 297 | erro do Rx1day % | 41.607% | 22.155% | -19.453 pontos (IC -20.483 a -18.969) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 297 | erro do R95p % | 14.022% | 14.688% | +0.666 pontos (IC -1.469 a +3.584) | 0.614 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | r | 0.691 | 0.684 | -0.007 (IC -0.013 a -0.002) | 0.016 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | KGE | 0.516 | 0.584 | +0.068 (IC +0.063 a +0.079) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | NSE | 0.471 | 0.458 | -0.012 (IC -0.022 a -0.005) | 0.014 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | MAE | 4.903 mm/dia | 4.875 mm/dia | -0.028 mm/dia (IC -0.110 a +0.039) | 0.974 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | detecção ≥ 1 mm % | 95.934% | 95.059% | -0.875 pontos (IC -1.101 a -0.721) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | alarme falso ≥ 1 mm % | 43.245% | 42.215% | -1.030 pontos (IC -1.223 a -0.348) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | ETS ≥ 1 mm | 0.288 | 0.294 | +0.006 (IC +0.004 a +0.011) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | ETS ≥ 10 mm | 0.353 | 0.337 | -0.016 (IC -0.022 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 296 | ETS ≥ 20 mm | 0.278 | 0.268 | -0.010 (IC -0.018 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Norte | 295 | ETS ≥ 50 mm | 0.076 | 0.182 | +0.106 (IC +0.094 a +0.115) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1118 | |viés| % | 8.953% | 9.104% | +0.151 pontos (IC -0.144 a +0.595) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 899 | erro do p99 % | 42.745% | 27.651% | -15.094 pontos (IC -16.169 a -13.774) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1071 | erro do Rx1day % | 35.726% | 20.272% | -15.454 pontos (IC -16.204 a -14.544) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1067 | erro do R95p % | 14.824% | 24.373% | +9.549 pontos (IC +7.685 a +11.811) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1118 | r | 0.734 | 0.717 | -0.017 (IC -0.025 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1118 | KGE | 0.575 | 0.598 | +0.024 (IC +0.014 a +0.032) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1118 | NSE | 0.527 | 0.495 | -0.032 (IC -0.048 a -0.025) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1119 | MAE | 1.746 mm/dia | 1.800 mm/dia | +0.055 mm/dia (IC +0.029 a +0.084) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1118 | detecção ≥ 1 mm % | 93.003% | 91.133% | -1.870 pontos (IC -2.193 a -1.451) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1119 | alarme falso ≥ 1 mm % | 50.636% | 50.633% | -0.004 pontos (IC -0.431 a +0.368) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1119 | ETS ≥ 1 mm | 0.381 | 0.375 | -0.005 (IC -0.008 a -0.000) | 0.252 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1119 | ETS ≥ 10 mm | 0.385 | 0.366 | -0.019 (IC -0.025 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1119 | ETS ≥ 20 mm | 0.312 | 0.289 | -0.023 (IC -0.031 a -0.016) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Nordeste | 1110 | ETS ≥ 50 mm | 0.124 | 0.213 | +0.091 (IC +0.076 a +0.103) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | |viés| % | 4.610% | 4.697% | +0.087 pontos (IC -0.118 a +0.353) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | erro do p99 % | 44.876% | 23.058% | -21.818 pontos (IC -22.981 a -20.229) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 258 | erro do Rx1day % | 38.310% | 16.091% | -22.219 pontos (IC -23.867 a -21.242) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 258 | erro do R95p % | 9.763% | 28.183% | +18.420 pontos (IC +16.268 a +20.886) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | r | 0.716 | 0.694 | -0.022 (IC -0.029 a -0.014) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | KGE | 0.566 | 0.633 | +0.067 (IC +0.052 a +0.074) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | NSE | 0.506 | 0.465 | -0.041 (IC -0.059 a -0.031) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | MAE | 3.376 mm/dia | 3.410 mm/dia | +0.034 mm/dia (IC -0.010 a +0.107) | 0.288 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | detecção ≥ 1 mm % | 95.312% | 94.247% | -1.064 pontos (IC -1.267 a -0.894) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | alarme falso ≥ 1 mm % | 43.526% | 42.907% | -0.619 pontos (IC -0.924 a -0.257) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | ETS ≥ 1 mm | 0.394 | 0.397 | +0.003 (IC -0.004 a +0.009) | 0.600 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | ETS ≥ 10 mm | 0.389 | 0.374 | -0.015 (IC -0.022 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | ETS ≥ 20 mm | 0.303 | 0.264 | -0.040 (IC -0.046 a -0.029) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Centro-Oeste | 256 | ETS ≥ 50 mm | 0.101 | 0.212 | +0.111 (IC +0.092 a +0.122) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | |viés| % | 3.885% | 4.052% | +0.167 pontos (IC -0.135 a +0.279) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1074 | erro do p99 % | 28.389% | 16.213% | -12.176 pontos (IC -12.696 a -11.622) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1078 | erro do Rx1day % | 24.196% | 11.952% | -12.245 pontos (IC -12.638 a -11.719) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1078 | erro do R95p % | 6.392% | 14.000% | +7.608 pontos (IC +5.908 a +8.827) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | r | 0.834 | 0.823 | -0.011 (IC -0.015 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | KGE | 0.738 | 0.764 | +0.026 (IC +0.021 a +0.028) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | NSE | 0.692 | 0.668 | -0.024 (IC -0.028 a -0.018) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | MAE | 2.248 mm/dia | 2.319 mm/dia | +0.071 mm/dia (IC +0.051 a +0.092) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | detecção ≥ 1 mm % | 94.838% | 93.547% | -1.291 pontos (IC -1.396 a -1.123) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | alarme falso ≥ 1 mm % | 31.736% | 31.941% | +0.206 pontos (IC -0.178 a +0.408) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | ETS ≥ 1 mm | 0.533 | 0.528 | -0.005 (IC -0.009 a -0.002) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | ETS ≥ 10 mm | 0.538 | 0.524 | -0.014 (IC -0.017 a -0.010) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1079 | ETS ≥ 20 mm | 0.468 | 0.448 | -0.019 (IC -0.024 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sudeste | 1076 | ETS ≥ 50 mm | 0.266 | 0.319 | +0.052 (IC +0.045 a +0.062) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | |viés| % | 3.837% | 4.090% | +0.253 pontos (IC -0.029 a +0.487) | 0.760 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 672 | erro do p99 % | 24.191% | 12.097% | -12.095 pontos (IC -13.194 a -11.213) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 683 | erro do Rx1day % | 19.039% | 8.781% | -10.259 pontos (IC -10.992 a -9.358) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 683 | erro do R95p % | 9.970% | 24.949% | +14.979 pontos (IC +13.293 a +16.571) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | r | 0.853 | 0.836 | -0.017 (IC -0.021 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | KGE | 0.763 | 0.793 | +0.030 (IC +0.024 a +0.034) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | NSE | 0.722 | 0.690 | -0.032 (IC -0.041 a -0.026) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | MAE | 2.583 mm/dia | 2.688 mm/dia | +0.105 mm/dia (IC +0.080 a +0.143) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | detecção ≥ 1 mm % | 95.116% | 93.830% | -1.287 pontos (IC -1.531 a -1.112) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | alarme falso ≥ 1 mm % | 34.288% | 34.331% | +0.043 pontos (IC -0.293 a +0.390) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | ETS ≥ 1 mm | 0.497 | 0.491 | -0.006 (IC -0.012 a -0.003) | 0.032 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | ETS ≥ 10 mm | 0.560 | 0.541 | -0.019 (IC -0.025 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | ETS ≥ 20 mm | 0.510 | 0.483 | -0.027 (IC -0.033 a -0.022) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | região | Sul | 680 | ETS ≥ 50 mm | 0.355 | 0.402 | +0.046 (IC +0.033 a +0.055) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | |viés| % | 9.125% | 9.325% | +0.200 pontos (IC -0.300 a +1.008) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 498 | erro do p99 % | 44.149% | 29.748% | -14.401 pontos (IC -15.492 a -12.870) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 651 | erro do Rx1day % | 36.181% | 21.604% | -14.577 pontos (IC -15.452 a -13.749) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 647 | erro do R95p % | 16.208% | 25.143% | +8.935 pontos (IC +6.746 a +12.868) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | r | 0.728 | 0.713 | -0.015 (IC -0.031 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | KGE | 0.568 | 0.584 | +0.017 (IC +0.010 a +0.025) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | NSE | 0.519 | 0.488 | -0.031 (IC -0.054 a -0.021) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | MAE | 1.477 mm/dia | 1.504 mm/dia | +0.027 mm/dia (IC +0.008 a +0.056) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | detecção ≥ 1 mm % | 92.593% | 90.625% | -1.968 pontos (IC -2.631 a -1.567) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | alarme falso ≥ 1 mm % | 53.824% | 53.907% | +0.083 pontos (IC -0.193 a +0.578) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | ETS ≥ 1 mm | 0.376 | 0.370 | -0.006 (IC -0.012 a -0.001) | 0.126 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | ETS ≥ 10 mm | 0.381 | 0.363 | -0.019 (IC -0.028 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 692 | ETS ≥ 20 mm | 0.307 | 0.283 | -0.024 (IC -0.031 a -0.015) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | semiárido | 684 | ETS ≥ 50 mm | 0.119 | 0.199 | +0.080 (IC +0.069 a +0.100) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | |viés| % | 8.650% | 8.834% | +0.184 pontos (IC -0.304 a +1.574) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 249 | erro do p99 % | 40.072% | 26.539% | -13.533 pontos (IC -15.783 a -11.929) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 265 | erro do Rx1day % | 33.176% | 17.374% | -15.803 pontos (IC -16.971 a -13.537) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 265 | erro do R95p % | 12.201% | 23.073% | +10.872 pontos (IC +7.748 a +13.290) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | r | 0.746 | 0.728 | -0.018 (IC -0.030 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | KGE | 0.596 | 0.617 | +0.021 (IC +0.013 a +0.037) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | NSE | 0.540 | 0.505 | -0.035 (IC -0.053 a -0.022) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | MAE | 2.029 mm/dia | 2.120 mm/dia | +0.092 mm/dia (IC +0.026 a +0.128) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | detecção ≥ 1 mm % | 93.542% | 92.062% | -1.480 pontos (IC -2.004 a -1.027) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | alarme falso ≥ 1 mm % | 46.740% | 47.207% | +0.467 pontos (IC -0.742 a +0.890) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | ETS ≥ 1 mm | 0.403 | 0.398 | -0.004 (IC -0.013 a +0.005) | 0.850 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | ETS ≥ 10 mm | 0.415 | 0.389 | -0.025 (IC -0.032 a -0.015) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 269 | ETS ≥ 20 mm | 0.326 | 0.296 | -0.030 (IC -0.039 a -0.013) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido seco | 267 | ETS ≥ 50 mm | 0.123 | 0.212 | +0.089 (IC +0.065 a +0.112) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | |viés| % | 4.062% | 4.183% | +0.121 pontos (IC +0.004 a +0.378) | 0.410 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1314 | erro do p99 % | 32.101% | 18.237% | -13.864 pontos (IC -15.612 a -12.800) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | erro do Rx1day % | 27.224% | 12.891% | -14.333 pontos (IC -15.887 a -13.280) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | erro do R95p % | 7.504% | 17.346% | +9.842 pontos (IC +8.249 a +11.670) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | r | 0.810 | 0.793 | -0.017 (IC -0.022 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | KGE | 0.703 | 0.733 | +0.030 (IC +0.025 a +0.043) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | NSE | 0.648 | 0.617 | -0.031 (IC -0.041 a -0.025) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | MAE | 2.418 mm/dia | 2.499 mm/dia | +0.082 mm/dia (IC +0.059 a +0.108) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | detecção ≥ 1 mm % | 94.991% | 93.737% | -1.255 pontos (IC -1.372 a -1.121) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | alarme falso ≥ 1 mm % | 35.855% | 35.559% | -0.297 pontos (IC -0.548 a +0.137) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | ETS ≥ 1 mm | 0.493 | 0.488 | -0.005 (IC -0.008 a -0.000) | 0.252 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | ETS ≥ 10 mm | 0.494 | 0.476 | -0.018 (IC -0.025 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1327 | ETS ≥ 20 mm | 0.432 | 0.401 | -0.031 (IC -0.035 a -0.021) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | subúmido úmido | 1325 | ETS ≥ 50 mm | 0.225 | 0.295 | +0.070 (IC +0.059 a +0.081) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1007 | |viés| % | 4.486% | 4.677% | +0.191 pontos (IC -0.008 a +0.317) | 0.594 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1002 | erro do p99 % | 28.147% | 15.349% | -12.798 pontos (IC -14.350 a -11.714) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1009 | erro do Rx1day % | 23.361% | 11.683% | -11.678 pontos (IC -13.667 a -10.345) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1009 | erro do R95p % | 10.060% | 20.549% | +10.490 pontos (IC +7.288 a +12.591) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1007 | r | 0.820 | 0.804 | -0.016 (IC -0.020 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1007 | KGE | 0.715 | 0.743 | +0.028 (IC +0.022 a +0.037) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1007 | NSE | 0.664 | 0.634 | -0.030 (IC -0.039 a -0.021) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1008 | MAE | 2.864 mm/dia | 2.982 mm/dia | +0.117 mm/dia (IC +0.065 a +0.143) | 0.012 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1007 | detecção ≥ 1 mm % | 95.164% | 93.968% | -1.196 pontos (IC -1.357 a -1.044) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1008 | alarme falso ≥ 1 mm % | 35.032% | 34.903% | -0.129 pontos (IC -0.424 a +0.234) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1008 | ETS ≥ 1 mm | 0.466 | 0.462 | -0.004 (IC -0.011 a -0.001) | 0.252 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1008 | ETS ≥ 10 mm | 0.510 | 0.491 | -0.019 (IC -0.024 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1008 | ETS ≥ 20 mm | 0.454 | 0.429 | -0.025 (IC -0.031 a -0.019) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | úmido | 1007 | ETS ≥ 50 mm | 0.289 | 0.339 | +0.050 (IC +0.040 a +0.068) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | |viés| % | 8.142% | 8.471% | +0.329 pontos (IC -0.441 a +1.191) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 137 | erro do p99 % | 37.356% | 23.863% | -13.494 pontos (IC -17.814 a -11.499) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 135 | erro do Rx1day % | 31.566% | 17.001% | -14.564 pontos (IC -19.380 a -10.143) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 135 | erro do R95p % | 14.721% | 16.720% | +1.999 pontos (IC -1.732 a +5.526) | 0.614 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | r | 0.746 | 0.737 | -0.010 (IC -0.027 a +0.001) | 0.087 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | KGE | 0.599 | 0.658 | +0.059 (IC +0.033 a +0.092) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | NSE | 0.542 | 0.529 | -0.013 (IC -0.044 a +0.009) | 0.242 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | MAE | 5.005 mm/dia | 5.059 mm/dia | +0.054 mm/dia (IC -0.181 a +0.175) | 0.980 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | detecção ≥ 1 mm % | 95.491% | 94.321% | -1.170 pontos (IC -1.394 a -0.807) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | alarme falso ≥ 1 mm % | 34.516% | 34.082% | -0.433 pontos (IC -1.131 a +0.193) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | ETS ≥ 1 mm | 0.359 | 0.372 | +0.013 (IC -0.009 a +0.021) | 0.850 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | ETS ≥ 10 mm | 0.418 | 0.398 | -0.020 (IC -0.034 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | ETS ≥ 20 mm | 0.363 | 0.338 | -0.025 (IC -0.035 a -0.002) | 0.025 | veto | veto |
| P2_quadro.csv | P2 | 1981–2000 | decide | clima | muito úmido | 134 | ETS ≥ 50 mm | 0.178 | 0.246 | +0.068 (IC +0.040 a +0.119) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | Brasil | Brasil | 2681 | |viés| % | 6.091% | 6.133% | +0.043 pontos (IC -0.132 a +0.224) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | Brasil | Brasil | 2681 | r | 0.743 | 0.720 | -0.023 (IC -0.026 a -0.018) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | Brasil | Brasil | 2682 | ETS ≥ 1 mm | 0.358 | 0.352 | -0.006 (IC -0.009 a -0.001) | 0.054 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Norte | 299 | |viés| % | 7.426% | 7.327% | -0.099 pontos (IC -0.232 a +0.233) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Norte | 299 | r | 0.647 | 0.633 | -0.014 (IC -0.022 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Norte | 299 | ETS ≥ 1 mm | 0.182 | 0.193 | +0.010 (IC +0.006 a +0.016) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Nordeste | 697 | |viés| % | 7.237% | 7.176% | -0.061 pontos (IC -0.348 a +0.344) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Nordeste | 697 | r | 0.783 | 0.762 | -0.021 (IC -0.024 a -0.014) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Nordeste | 698 | ETS ≥ 1 mm | 0.411 | 0.406 | -0.005 (IC -0.009 a +0.004) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Centro-Oeste | 305 | |viés| % | 6.460% | 6.558% | +0.098 pontos (IC -0.120 a +0.327) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Centro-Oeste | 305 | r | 0.658 | 0.637 | -0.021 (IC -0.031 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Centro-Oeste | 305 | ETS ≥ 1 mm | 0.246 | 0.250 | +0.005 (IC +0.000 a +0.014) | 0.384 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Sudeste | 809 | |viés| % | 5.319% | 5.501% | +0.182 pontos (IC -0.150 a +0.533) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Sudeste | 809 | r | 0.735 | 0.715 | -0.020 (IC -0.027 a -0.012) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Sudeste | 809 | ETS ≥ 1 mm | 0.370 | 0.354 | -0.017 (IC -0.020 a -0.006) | 0.030 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Sul | 571 | |viés| % | 5.232% | 5.334% | +0.102 pontos (IC -0.245 a +0.385) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Sul | 571 | r | 0.794 | 0.768 | -0.026 (IC -0.034 a -0.018) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | região | Sul | 571 | ETS ≥ 1 mm | 0.408 | 0.403 | -0.005 (IC -0.013 a +0.001) | 0.420 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | semiárido | 416 | |viés| % | 6.984% | 7.307% | +0.323 pontos (IC -0.188 a +0.650) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | semiárido | 416 | r | 0.787 | 0.767 | -0.020 (IC -0.030 a -0.014) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | semiárido | 416 | ETS ≥ 1 mm | 0.426 | 0.424 | -0.002 (IC -0.009 a +0.004) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | subúmido seco | 192 | |viés| % | 6.264% | 6.402% | +0.138 pontos (IC -0.604 a +0.535) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | subúmido seco | 192 | r | 0.790 | 0.774 | -0.016 (IC -0.030 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | subúmido seco | 193 | ETS ≥ 1 mm | 0.418 | 0.415 | -0.003 (IC -0.013 a +0.006) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | subúmido úmido | 1123 | |viés| % | 5.425% | 5.642% | +0.217 pontos (IC -0.068 a +0.420) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | subúmido úmido | 1123 | r | 0.715 | 0.692 | -0.023 (IC -0.030 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | subúmido úmido | 1123 | ETS ≥ 1 mm | 0.328 | 0.325 | -0.003 (IC -0.011 a +0.002) | 0.584 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | úmido | 847 | |viés| % | 6.113% | 6.105% | -0.009 pontos (IC -0.311 a +0.271) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | úmido | 847 | r | 0.747 | 0.722 | -0.025 (IC -0.031 a -0.014) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | úmido | 847 | ETS ≥ 1 mm | 0.361 | 0.355 | -0.006 (IC -0.013 a -0.000) | 0.384 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | muito úmido | 103 | |viés| % | 7.559% | 7.105% | -0.454 pontos (IC -1.913 a +0.930) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | muito úmido | 103 | r | 0.681 | 0.668 | -0.012 (IC -0.023 a +0.018) | 0.279 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · DJF | estação (aviso) | clima | muito úmido | 103 | ETS ≥ 1 mm | 0.205 | 0.214 | +0.009 (IC -0.002 a +0.028) | 0.420 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | Brasil | Brasil | 2689 | |viés| % | 6.171% | 6.256% | +0.085 pontos (IC -0.063 a +0.247) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | Brasil | Brasil | 2689 | r | 0.750 | 0.729 | -0.021 (IC -0.024 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | Brasil | Brasil | 2689 | ETS ≥ 1 mm | 0.400 | 0.395 | -0.005 (IC -0.008 a -0.001) | 0.112 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Norte | 301 | |viés| % | 7.250% | 7.331% | +0.081 pontos (IC -0.267 a +0.357) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Norte | 301 | r | 0.654 | 0.635 | -0.019 (IC -0.024 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Norte | 301 | ETS ≥ 1 mm | 0.177 | 0.187 | +0.009 (IC +0.004 a +0.018) | 0.018 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Nordeste | 698 | |viés| % | 7.663% | 7.656% | -0.007 pontos (IC -0.473 a +0.313) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Nordeste | 698 | r | 0.759 | 0.738 | -0.021 (IC -0.026 a -0.015) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Nordeste | 698 | ETS ≥ 1 mm | 0.368 | 0.368 | +0.000 (IC -0.006 a +0.004) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Centro-Oeste | 305 | |viés| % | 7.653% | 7.852% | +0.199 pontos (IC -0.252 a +0.611) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Centro-Oeste | 305 | r | 0.683 | 0.659 | -0.024 (IC -0.034 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Centro-Oeste | 305 | ETS ≥ 1 mm | 0.358 | 0.363 | +0.004 (IC -0.003 a +0.010) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Sudeste | 813 | |viés| % | 5.973% | 5.935% | -0.038 pontos (IC -0.219 a +0.342) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Sudeste | 813 | r | 0.748 | 0.723 | -0.025 (IC -0.029 a -0.012) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Sudeste | 813 | ETS ≥ 1 mm | 0.434 | 0.422 | -0.012 (IC -0.019 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Sul | 572 | |viés| % | 4.316% | 4.451% | +0.135 pontos (IC -0.169 a +0.448) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Sul | 572 | r | 0.858 | 0.840 | -0.018 (IC -0.024 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | região | Sul | 572 | ETS ≥ 1 mm | 0.498 | 0.490 | -0.009 (IC -0.015 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | semiárido | 417 | |viés| % | 7.700% | 7.873% | +0.173 pontos (IC -0.492 a +0.619) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | semiárido | 417 | r | 0.760 | 0.739 | -0.021 (IC -0.030 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | semiárido | 417 | ETS ≥ 1 mm | 0.390 | 0.382 | -0.008 (IC -0.011 a +0.004) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | subúmido seco | 191 | |viés| % | 8.476% | 8.358% | -0.118 pontos (IC -1.111 a +0.505) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | subúmido seco | 191 | r | 0.753 | 0.740 | -0.014 (IC -0.025 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | subúmido seco | 191 | ETS ≥ 1 mm | 0.392 | 0.391 | -0.002 (IC -0.011 a +0.005) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | subúmido úmido | 1127 | |viés| % | 5.956% | 5.983% | +0.026 pontos (IC -0.133 a +0.332) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | subúmido úmido | 1127 | r | 0.733 | 0.710 | -0.023 (IC -0.027 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | subúmido úmido | 1127 | ETS ≥ 1 mm | 0.400 | 0.393 | -0.007 (IC -0.011 a -0.000) | 0.266 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | úmido | 851 | |viés| % | 5.571% | 5.734% | +0.163 pontos (IC -0.046 a +0.484) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | úmido | 851 | r | 0.777 | 0.761 | -0.015 (IC -0.024 a -0.010) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | úmido | 851 | ETS ≥ 1 mm | 0.434 | 0.422 | -0.011 (IC -0.015 a +0.001) | 0.400 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | muito úmido | 103 | |viés| % | 7.858% | 7.263% | -0.595 pontos (IC -1.766 a +1.123) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | muito úmido | 103 | r | 0.693 | 0.681 | -0.011 (IC -0.023 a +0.007) | 0.350 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · MAM | estação (aviso) | clima | muito úmido | 103 | ETS ≥ 1 mm | 0.178 | 0.190 | +0.013 (IC -0.000 a +0.029) | 0.318 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | Brasil | Brasil | 2661 | |viés| % | 9.423% | 9.758% | +0.335 pontos (IC +0.042 a +0.572) | 0.230 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | Brasil | Brasil | 2661 | r | 0.767 | 0.756 | -0.011 (IC -0.017 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | Brasil | Brasil | 2671 | ETS ≥ 1 mm | 0.430 | 0.423 | -0.007 (IC -0.012 a -0.003) | 0.030 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Norte | 300 | |viés| % | 10.980% | 10.867% | -0.113 pontos (IC -0.687 a +0.285) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Norte | 300 | r | 0.603 | 0.595 | -0.009 (IC -0.020 a -0.002) | 0.090 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Norte | 300 | ETS ≥ 1 mm | 0.233 | 0.242 | +0.008 (IC +0.002 a +0.013) | 0.036 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Nordeste | 672 | |viés| % | 16.810% | 16.819% | +0.009 pontos (IC -0.773 a +0.887) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Nordeste | 672 | r | 0.757 | 0.745 | -0.012 (IC -0.020 a -0.004) | 0.035 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Nordeste | 681 | ETS ≥ 1 mm | 0.356 | 0.354 | -0.002 (IC -0.009 a +0.004) | 0.940 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Centro-Oeste | 305 | |viés| % | 14.305% | 15.060% | +0.754 pontos (IC -1.012 a +1.452) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Centro-Oeste | 305 | r | 0.704 | 0.700 | -0.004 (IC -0.015 a +0.009) | 0.660 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Centro-Oeste | 306 | ETS ≥ 1 mm | 0.367 | 0.367 | -0.000 (IC -0.008 a +0.010) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Sudeste | 812 | |viés| % | 8.613% | 9.135% | +0.522 pontos (IC +0.055 a +0.949) | 0.230 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Sudeste | 812 | r | 0.767 | 0.755 | -0.012 (IC -0.018 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Sudeste | 812 | ETS ≥ 1 mm | 0.466 | 0.457 | -0.010 (IC -0.017 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Sul | 572 | |viés| % | 4.674% | 5.000% | +0.326 pontos (IC -0.043 a +0.542) | 0.742 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Sul | 572 | r | 0.897 | 0.884 | -0.013 (IC -0.018 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | região | Sul | 572 | ETS ≥ 1 mm | 0.578 | 0.570 | -0.009 (IC -0.020 a -0.004) | 0.056 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | semiárido | 401 | |viés| % | 19.760% | 20.149% | +0.389 pontos (IC -0.770 a +1.791) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | semiárido | 401 | r | 0.756 | 0.740 | -0.015 (IC -0.019 a -0.001) | 0.135 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | semiárido | 405 | ETS ≥ 1 mm | 0.356 | 0.352 | -0.004 (IC -0.016 a +0.004) | 0.940 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | subúmido seco | 186 | |viés| % | 18.567% | 18.932% | +0.365 pontos (IC -1.446 a +1.812) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | subúmido seco | 186 | r | 0.728 | 0.713 | -0.015 (IC -0.030 a +0.001) | 0.360 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | subúmido seco | 190 | ETS ≥ 1 mm | 0.352 | 0.345 | -0.008 (IC -0.020 a +0.003) | 0.940 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | subúmido úmido | 1120 | |viés| % | 8.822% | 9.481% | +0.659 pontos (IC +0.137 a +0.876) | 0.088 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | subúmido úmido | 1120 | r | 0.765 | 0.752 | -0.013 (IC -0.017 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | subúmido úmido | 1122 | ETS ≥ 1 mm | 0.448 | 0.439 | -0.009 (IC -0.014 a -0.003) | 0.056 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | úmido | 850 | |viés| % | 6.283% | 6.666% | +0.384 pontos (IC -0.054 a +0.707) | 0.656 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | úmido | 850 | r | 0.817 | 0.803 | -0.014 (IC -0.026 a +0.003) | 0.360 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | úmido | 850 | ETS ≥ 1 mm | 0.494 | 0.484 | -0.010 (IC -0.015 a +0.001) | 0.384 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | muito úmido | 104 | |viés| % | 8.207% | 7.123% | -1.083 pontos (IC -2.251 a +1.237) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | muito úmido | 104 | r | 0.665 | 0.657 | -0.008 (IC -0.027 a +0.003) | 0.428 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · JJA | estação (aviso) | clima | muito úmido | 104 | ETS ≥ 1 mm | 0.271 | 0.273 | +0.003 (IC -0.005 a +0.025) | 0.805 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | Brasil | Brasil | 2540 | |viés| % | 6.764% | 6.826% | +0.062 pontos (IC -0.117 a +0.266) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | Brasil | Brasil | 2540 | r | 0.756 | 0.740 | -0.016 (IC -0.020 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | Brasil | Brasil | 2630 | ETS ≥ 1 mm | 0.410 | 0.403 | -0.007 (IC -0.011 a -0.002) | 0.036 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Norte | 301 | |viés| % | 10.948% | 10.578% | -0.370 pontos (IC -0.743 a +0.213) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Norte | 301 | r | 0.623 | 0.612 | -0.011 (IC -0.019 a -0.002) | 0.104 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Norte | 301 | ETS ≥ 1 mm | 0.240 | 0.246 | +0.007 (IC +0.002 a +0.012) | 0.088 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Nordeste | 554 | |viés| % | 15.444% | 15.621% | +0.177 pontos (IC -0.945 a +1.005) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Nordeste | 554 | r | 0.766 | 0.758 | -0.007 (IC -0.018 a -0.003) | 0.030 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Nordeste | 644 | ETS ≥ 1 mm | 0.365 | 0.357 | -0.009 (IC -0.016 a +0.002) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Centro-Oeste | 306 | |viés| % | 6.331% | 6.499% | +0.168 pontos (IC -0.213 a +0.615) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Centro-Oeste | 306 | r | 0.686 | 0.666 | -0.020 (IC -0.028 a -0.012) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Centro-Oeste | 306 | ETS ≥ 1 mm | 0.342 | 0.346 | +0.005 (IC -0.003 a +0.010) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Sudeste | 809 | |viés| % | 5.838% | 5.698% | -0.140 pontos (IC -0.412 a +0.192) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Sudeste | 809 | r | 0.758 | 0.736 | -0.022 (IC -0.028 a -0.010) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Sudeste | 809 | ETS ≥ 1 mm | 0.449 | 0.435 | -0.014 (IC -0.022 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Sul | 570 | |viés| % | 4.231% | 4.387% | +0.157 pontos (IC -0.071 a +0.422) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Sul | 570 | r | 0.866 | 0.850 | -0.017 (IC -0.022 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | região | Sul | 570 | ETS ≥ 1 mm | 0.515 | 0.504 | -0.011 (IC -0.019 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | semiárido | 321 | |viés| % | 17.362% | 17.218% | -0.143 pontos (IC -1.907 a +1.881) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | semiárido | 321 | r | 0.781 | 0.773 | -0.008 (IC -0.023 a -0.002) | 0.104 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | semiárido | 378 | ETS ≥ 1 mm | 0.369 | 0.355 | -0.019 (IC -0.026 a +0.006) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | subúmido seco | 159 | |viés| % | 9.258% | 9.406% | +0.147 pontos (IC -1.203 a +1.066) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | subúmido seco | 159 | r | 0.780 | 0.777 | -0.003 (IC -0.023 a +0.002) | 0.178 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | subúmido seco | 181 | ETS ≥ 1 mm | 0.418 | 0.415 | -0.003 (IC -0.014 a +0.010) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | subúmido úmido | 1106 | |viés| % | 5.848% | 5.861% | +0.012 pontos (IC -0.293 a +0.252) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | subúmido úmido | 1106 | r | 0.728 | 0.712 | -0.016 (IC -0.024 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | subúmido úmido | 1117 | ETS ≥ 1 mm | 0.409 | 0.401 | -0.008 (IC -0.014 a -0.000) | 0.322 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | úmido | 850 | |viés| % | 5.882% | 6.087% | +0.206 pontos (IC -0.344 a +0.556) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | úmido | 850 | r | 0.808 | 0.782 | -0.026 (IC -0.029 a -0.008) | 0.024 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | úmido | 850 | ETS ≥ 1 mm | 0.442 | 0.436 | -0.006 (IC -0.014 a +0.002) | 0.528 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | muito úmido | 104 | |viés| % | 12.179% | 11.631% | -0.547 pontos (IC -3.202 a +0.312) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | muito úmido | 104 | r | 0.676 | 0.671 | -0.006 (IC -0.019 a +0.017) | 0.807 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 · SON | estação (aviso) | clima | muito úmido | 104 | ETS ≥ 1 mm | 0.270 | 0.273 | +0.004 (IC -0.011 a +0.018) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | |viés| % | 5.418% | 5.574% | +0.156 pontos (IC -0.018 a +0.282) | 0.810 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2637 | erro do p99 % | 34.315% | 19.790% | -14.525 pontos (IC -15.785 a -13.348) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2657 | erro do Rx1day % | 27.765% | 13.405% | -14.360 pontos (IC -15.423 a -13.322) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2654 | erro do R95p % | 9.817% | 20.959% | +11.142 pontos (IC +9.531 a +12.877) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | r | 0.766 | 0.747 | -0.019 (IC -0.022 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | KGE | 0.644 | 0.677 | +0.033 (IC +0.028 a +0.040) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | NSE | 0.580 | 0.540 | -0.040 (IC -0.047 a -0.036) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | MAE | 2.641 mm/dia | 2.739 mm/dia | +0.098 mm/dia (IC +0.072 a +0.123) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | detecção ≥ 1 mm % | 94.011% | 92.617% | -1.394 pontos (IC -1.525 a -1.242) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | alarme falso ≥ 1 mm % | 40.022% | 40.014% | -0.008 pontos (IC -0.301 a +0.220) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | ETS ≥ 1 mm | 0.437 | 0.433 | -0.004 (IC -0.007 a -0.001) | 0.112 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | ETS ≥ 10 mm | 0.441 | 0.423 | -0.018 (IC -0.022 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | ETS ≥ 20 mm | 0.374 | 0.346 | -0.028 (IC -0.033 a -0.023) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | Brasil | Brasil | 2664 | ETS ≥ 50 mm | 0.194 | 0.261 | +0.067 (IC +0.057 a +0.075) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | |viés| % | 6.773% | 6.810% | +0.038 pontos (IC -0.202 a +0.364) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 301 | erro do p99 % | 46.624% | 29.411% | -17.213 pontos (IC -17.795 a -16.193) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | erro do Rx1day % | 40.130% | 20.505% | -19.626 pontos (IC -20.283 a -18.689) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | erro do R95p % | 11.933% | 16.493% | +4.560 pontos (IC +1.825 a +8.248) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | r | 0.668 | 0.653 | -0.015 (IC -0.022 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | KGE | 0.495 | 0.559 | +0.064 (IC +0.057 a +0.072) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | NSE | 0.437 | 0.406 | -0.031 (IC -0.042 a -0.018) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | MAE | 4.999 mm/dia | 5.027 mm/dia | +0.029 mm/dia (IC -0.095 a +0.101) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | detecção ≥ 1 mm % | 95.520% | 94.584% | -0.936 pontos (IC -1.213 a -0.797) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | alarme falso ≥ 1 mm % | 44.550% | 43.859% | -0.690 pontos (IC -0.952 a -0.485) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | ETS ≥ 1 mm | 0.287 | 0.294 | +0.007 (IC +0.004 a +0.012) | 0.033 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | ETS ≥ 10 mm | 0.337 | 0.325 | -0.011 (IC -0.017 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | ETS ≥ 20 mm | 0.264 | 0.253 | -0.011 (IC -0.017 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Norte | 299 | ETS ≥ 50 mm | 0.075 | 0.165 | +0.090 (IC +0.085 a +0.101) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | |viés| % | 7.226% | 7.489% | +0.263 pontos (IC -0.277 a +0.578) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 655 | erro do p99 % | 36.976% | 20.008% | -16.968 pontos (IC -17.409 a -15.757) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 676 | erro do Rx1day % | 29.256% | 13.178% | -16.079 pontos (IC -16.929 a -14.265) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 674 | erro do R95p % | 12.420% | 25.309% | +12.889 pontos (IC +9.010 a +16.260) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | r | 0.785 | 0.767 | -0.019 (IC -0.023 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | KGE | 0.654 | 0.695 | +0.041 (IC +0.035 a +0.048) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | NSE | 0.609 | 0.568 | -0.041 (IC -0.049 a -0.030) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | MAE | 1.745 mm/dia | 1.770 mm/dia | +0.025 mm/dia (IC +0.019 a +0.088) | 0.025 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | detecção ≥ 1 mm % | 92.750% | 90.885% | -1.865 pontos (IC -2.211 a -1.430) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | alarme falso ≥ 1 mm % | 44.088% | 43.614% | -0.474 pontos (IC -0.794 a +0.001) | 0.456 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | ETS ≥ 1 mm | 0.437 | 0.437 | +0.000 (IC -0.007 a +0.002) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | ETS ≥ 10 mm | 0.446 | 0.426 | -0.020 (IC -0.026 a -0.015) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | ETS ≥ 20 mm | 0.384 | 0.354 | -0.030 (IC -0.036 a -0.023) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Nordeste | 680 | ETS ≥ 50 mm | 0.215 | 0.285 | +0.070 (IC +0.057 a +0.082) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | |viés| % | 5.479% | 5.649% | +0.170 pontos (IC -0.070 a +0.479) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 304 | erro do p99 % | 43.172% | 21.201% | -21.971 pontos (IC -23.266 a -20.680) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 303 | erro do Rx1day % | 35.112% | 12.363% | -22.749 pontos (IC -24.788 a -21.251) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 302 | erro do R95p % | 9.280% | 33.434% | +24.154 pontos (IC +20.527 a +25.992) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | r | 0.697 | 0.675 | -0.022 (IC -0.028 a -0.016) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | KGE | 0.564 | 0.616 | +0.051 (IC +0.045 a +0.065) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | NSE | 0.481 | 0.431 | -0.050 (IC -0.065 a -0.040) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | MAE | 3.167 mm/dia | 3.206 mm/dia | +0.038 mm/dia (IC +0.007 a +0.104) | 0.068 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | detecção ≥ 1 mm % | 95.086% | 93.966% | -1.121 pontos (IC -1.402 a -0.899) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | alarme falso ≥ 1 mm % | 44.518% | 43.853% | -0.664 pontos (IC -1.030 a -0.157) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | ETS ≥ 1 mm | 0.391 | 0.396 | +0.005 (IC -0.001 a +0.007) | 0.780 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | ETS ≥ 10 mm | 0.377 | 0.361 | -0.016 (IC -0.024 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | ETS ≥ 20 mm | 0.294 | 0.258 | -0.036 (IC -0.044 a -0.027) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Centro-Oeste | 305 | ETS ≥ 50 mm | 0.106 | 0.201 | +0.095 (IC +0.083 a +0.108) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | |viés| % | 4.911% | 5.035% | +0.124 pontos (IC -0.181 a +0.441) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | erro do p99 % | 32.502% | 21.982% | -10.520 pontos (IC -11.637 a -9.805) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 809 | erro do Rx1day % | 27.265% | 15.353% | -11.913 pontos (IC -12.532 a -11.300) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 809 | erro do R95p % | 7.890% | 12.983% | +5.094 pontos (IC +3.898 a +6.040) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | r | 0.764 | 0.742 | -0.022 (IC -0.029 a -0.013) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | KGE | 0.651 | 0.663 | +0.011 (IC +0.006 a +0.018) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | NSE | 0.576 | 0.536 | -0.041 (IC -0.053 a -0.024) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | MAE | 2.612 mm/dia | 2.708 mm/dia | +0.096 mm/dia (IC +0.057 a +0.135) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | detecção ≥ 1 mm % | 91.882% | 90.792% | -1.090 pontos (IC -1.432 a -0.670) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | alarme falso ≥ 1 mm % | 37.844% | 38.542% | +0.698 pontos (IC +0.035 a +1.064) | 0.342 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | ETS ≥ 1 mm | 0.466 | 0.450 | -0.017 (IC -0.020 a -0.007) | 0.033 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | ETS ≥ 10 mm | 0.453 | 0.434 | -0.019 (IC -0.024 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | ETS ≥ 20 mm | 0.376 | 0.353 | -0.024 (IC -0.032 a -0.018) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sudeste | 810 | ETS ≥ 50 mm | 0.181 | 0.232 | +0.051 (IC +0.042 a +0.060) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | |viés| % | 4.013% | 4.421% | +0.408 pontos (IC -0.024 a +0.589) | 0.726 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 567 | erro do p99 % | 24.343% | 12.577% | -11.766 pontos (IC -12.720 a -10.793) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | erro do Rx1day % | 17.847% | 7.855% | -9.991 pontos (IC -10.796 a -9.028) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | erro do R95p % | 10.231% | 25.282% | +15.051 pontos (IC +13.001 a +16.029) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | r | 0.850 | 0.832 | -0.018 (IC -0.026 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | KGE | 0.763 | 0.789 | +0.025 (IC +0.017 a +0.032) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | NSE | 0.719 | 0.684 | -0.036 (IC -0.048 a -0.029) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | MAE | 2.606 mm/dia | 2.759 mm/dia | +0.153 mm/dia (IC +0.092 a +0.197) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | detecção ≥ 1 mm % | 94.855% | 93.490% | -1.365 pontos (IC -1.530 a -1.154) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | alarme falso ≥ 1 mm % | 34.801% | 34.957% | +0.156 pontos (IC -0.205 a +0.698) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | ETS ≥ 1 mm | 0.501 | 0.492 | -0.009 (IC -0.015 a -0.003) | 0.036 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | ETS ≥ 10 mm | 0.556 | 0.535 | -0.021 (IC -0.029 a -0.016) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | ETS ≥ 20 mm | 0.513 | 0.480 | -0.033 (IC -0.039 a -0.026) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | região | Sul | 570 | ETS ≥ 50 mm | 0.378 | 0.403 | +0.024 (IC +0.016 a +0.039) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | |viés| % | 7.083% | 7.087% | +0.004 pontos (IC -0.315 a +0.460) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 388 | erro do p99 % | 37.440% | 21.619% | -15.821 pontos (IC -16.523 a -14.222) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 402 | erro do Rx1day % | 29.709% | 14.759% | -14.950 pontos (IC -15.758 a -13.647) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 401 | erro do R95p % | 12.527% | 24.353% | +11.826 pontos (IC +7.454 a +16.824) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | r | 0.784 | 0.763 | -0.022 (IC -0.025 a -0.013) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | KGE | 0.656 | 0.691 | +0.035 (IC +0.028 a +0.042) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | NSE | 0.604 | 0.566 | -0.038 (IC -0.048 a -0.030) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | MAE | 1.496 mm/dia | 1.538 mm/dia | +0.042 mm/dia (IC +0.023 a +0.068) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | detecção ≥ 1 mm % | 91.729% | 90.134% | -1.595 pontos (IC -2.350 a -1.310) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | alarme falso ≥ 1 mm % | 46.619% | 45.655% | -0.964 pontos (IC -1.280 a +0.266) | 0.996 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | ETS ≥ 1 mm | 0.442 | 0.439 | -0.003 (IC -0.011 a +0.003) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | ETS ≥ 10 mm | 0.447 | 0.425 | -0.022 (IC -0.027 a -0.015) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | ETS ≥ 20 mm | 0.388 | 0.356 | -0.032 (IC -0.038 a -0.021) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | semiárido | 404 | ETS ≥ 50 mm | 0.207 | 0.277 | +0.069 (IC +0.059 a +0.080) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | |viés| % | 6.311% | 6.549% | +0.238 pontos (IC -0.469 a +0.924) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 184 | erro do p99 % | 35.632% | 20.874% | -14.759 pontos (IC -17.626 a -12.576) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 187 | erro do Rx1day % | 28.798% | 14.320% | -14.478 pontos (IC -17.207 a -12.581) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 186 | erro do R95p % | 11.485% | 24.284% | +12.799 pontos (IC +5.443 a +18.277) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | r | 0.794 | 0.779 | -0.016 (IC -0.023 a -0.006) | 0.016 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | KGE | 0.672 | 0.712 | +0.040 (IC +0.024 a +0.052) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | NSE | 0.625 | 0.588 | -0.036 (IC -0.050 a -0.020) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | MAE | 1.922 mm/dia | 1.975 mm/dia | +0.054 mm/dia (IC +0.003 a +0.124) | 0.102 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | detecção ≥ 1 mm % | 93.197% | 91.652% | -1.544 pontos (IC -2.331 a -0.991) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | alarme falso ≥ 1 mm % | 41.648% | 41.250% | -0.398 pontos (IC -0.935 a +0.931) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | ETS ≥ 1 mm | 0.462 | 0.459 | -0.003 (IC -0.011 a +0.004) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | ETS ≥ 10 mm | 0.460 | 0.449 | -0.011 (IC -0.029 a -0.003) | 0.026 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | ETS ≥ 20 mm | 0.393 | 0.360 | -0.033 (IC -0.040 a -0.016) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido seco | 189 | ETS ≥ 50 mm | 0.221 | 0.283 | +0.062 (IC +0.039 a +0.085) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | |viés| % | 4.883% | 5.024% | +0.141 pontos (IC -0.069 a +0.375) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1113 | erro do p99 % | 35.616% | 20.984% | -14.632 pontos (IC -16.518 a -12.841) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | erro do Rx1day % | 28.736% | 13.701% | -15.035 pontos (IC -16.778 a -13.854) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1119 | erro do R95p % | 8.279% | 19.181% | +10.902 pontos (IC +9.116 a +13.508) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | r | 0.741 | 0.720 | -0.021 (IC -0.028 a -0.017) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | KGE | 0.627 | 0.658 | +0.031 (IC +0.022 a +0.041) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | NSE | 0.544 | 0.499 | -0.045 (IC -0.056 a -0.036) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | MAE | 2.772 mm/dia | 2.850 mm/dia | +0.078 mm/dia (IC +0.054 a +0.109) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | detecção ≥ 1 mm % | 93.824% | 92.519% | -1.305 pontos (IC -1.513 a -1.108) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | alarme falso ≥ 1 mm % | 40.371% | 40.448% | +0.077 pontos (IC -0.342 a +0.496) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | ETS ≥ 1 mm | 0.435 | 0.432 | -0.003 (IC -0.009 a +0.001) | 0.602 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | ETS ≥ 10 mm | 0.425 | 0.410 | -0.016 (IC -0.024 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | ETS ≥ 20 mm | 0.355 | 0.326 | -0.029 (IC -0.035 a -0.024) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | subúmido úmido | 1120 | ETS ≥ 50 mm | 0.164 | 0.235 | +0.071 (IC +0.063 a +0.084) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | |viés| % | 5.198% | 5.209% | +0.012 pontos (IC -0.215 a +0.317) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | erro do p99 % | 29.414% | 16.597% | -12.817 pontos (IC -14.802 a -11.536) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 846 | erro do Rx1day % | 22.851% | 11.119% | -11.732 pontos (IC -14.031 a -10.276) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 846 | erro do R95p % | 10.613% | 21.808% | +11.195 pontos (IC +9.101 a +13.266) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | r | 0.787 | 0.766 | -0.021 (IC -0.026 a -0.011) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | KGE | 0.682 | 0.708 | +0.026 (IC +0.018 a +0.043) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | NSE | 0.609 | 0.569 | -0.040 (IC -0.053 a -0.023) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | MAE | 3.134 mm/dia | 3.269 mm/dia | +0.134 mm/dia (IC +0.053 a +0.170) | 0.012 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | detecção ≥ 1 mm % | 94.675% | 93.438% | -1.237 pontos (IC -1.412 a -1.032) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | alarme falso ≥ 1 mm % | 37.047% | 36.989% | -0.058 pontos (IC -0.414 a +0.328) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | ETS ≥ 1 mm | 0.444 | 0.438 | -0.006 (IC -0.012 a +0.002) | 0.780 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | ETS ≥ 10 mm | 0.468 | 0.454 | -0.014 (IC -0.025 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | ETS ≥ 20 mm | 0.418 | 0.395 | -0.023 (IC -0.032 a -0.014) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | úmido | 848 | ETS ≥ 50 mm | 0.267 | 0.320 | +0.052 (IC +0.031 a +0.069) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | |viés| % | 7.878% | 7.898% | +0.020 pontos (IC -0.897 a +1.774) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 104 | erro do p99 % | 40.142% | 24.384% | -15.758 pontos (IC -18.383 a -12.521) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 102 | erro do Rx1day % | 32.941% | 19.252% | -13.688 pontos (IC -19.829 a -9.398) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 102 | erro do R95p % | 14.107% | 16.370% | +2.263 pontos (IC -1.510 a +7.144) | 0.232 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | r | 0.692 | 0.685 | -0.006 (IC -0.023 a +0.003) | 0.077 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | KGE | 0.508 | 0.571 | +0.063 (IC +0.036 a +0.085) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | NSE | 0.461 | 0.459 | -0.002 (IC -0.042 a +0.008) | 0.278 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | MAE | 5.798 mm/dia | 5.706 mm/dia | -0.093 mm/dia (IC -0.241 a +0.203) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | detecção ≥ 1 mm % | 95.923% | 94.857% | -1.067 pontos (IC -1.516 a -0.776) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | alarme falso ≥ 1 mm % | 39.518% | 38.826% | -0.692 pontos (IC -1.215 a +0.275) | 0.924 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | ETS ≥ 1 mm | 0.287 | 0.306 | +0.019 (IC -0.005 a +0.026) | 0.920 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | ETS ≥ 10 mm | 0.350 | 0.341 | -0.009 (IC -0.022 a +0.004) | 0.278 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | ETS ≥ 20 mm | 0.297 | 0.280 | -0.017 (IC -0.029 a -0.000) | 0.049 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2001–2025 | decide | clima | muito úmido | 103 | ETS ≥ 50 mm | 0.110 | 0.206 | +0.096 (IC +0.042 a +0.124) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | Brasil | Brasil | 1067 | |viés| % | 23.114% | 21.744% | -1.370 pontos (IC -2.205 a -0.248) | 0.044 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | Brasil | Brasil | 1067 | r | 0.311 | 0.324 | +0.013 (IC -0.006 a +0.031) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | Brasil | Brasil | 1069 | ETS ≥ 1 mm | 0.146 | 0.154 | +0.007 (IC +0.001 a +0.017) | 0.126 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Norte | 216 | |viés| % | 20.620% | 20.859% | +0.239 pontos (IC -1.550 a +0.998) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Norte | 216 | r | 0.203 | 0.189 | -0.014 (IC -0.029 a +0.000) | 0.432 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Norte | 217 | ETS ≥ 1 mm | 0.050 | 0.049 | -0.001 (IC -0.005 a +0.010) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Nordeste | 235 | |viés| % | 30.703% | 30.358% | -0.346 pontos (IC -2.078 a +1.288) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Nordeste | 235 | r | 0.332 | 0.325 | -0.007 (IC -0.029 a +0.016) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Nordeste | 236 | ETS ≥ 1 mm | 0.186 | 0.194 | +0.008 (IC -0.002 a +0.020) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Centro-Oeste | 157 | |viés| % | 24.546% | 24.546% | +0.000 pontos (IC -0.512 a +1.394) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Centro-Oeste | 157 | r | 0.252 | 0.224 | -0.028 (IC -0.050 a -0.004) | 0.288 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Centro-Oeste | 157 | ETS ≥ 1 mm | 0.085 | 0.087 | +0.002 (IC -0.008 a +0.014) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Sudeste | 302 | |viés| % | 17.466% | 17.007% | -0.459 pontos (IC -2.907 a +1.225) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Sudeste | 302 | r | 0.433 | 0.454 | +0.021 (IC -0.009 a +0.053) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Sudeste | 302 | ETS ≥ 1 mm | 0.243 | 0.260 | +0.017 (IC +0.003 a +0.029) | 0.120 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Sul | 157 | |viés| % | 25.096% | 22.800% | -2.296 pontos (IC -6.255 a -0.126) | 0.423 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Sul | 157 | r | 0.270 | 0.367 | +0.097 (IC +0.024 a +0.149) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | região | Sul | 157 | ETS ≥ 1 mm | 0.160 | 0.182 | +0.021 (IC +0.010 a +0.044) | 0.033 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | semiárido | 122 | |viés| % | 31.279% | 29.726% | -1.553 pontos (IC -4.804 a +1.870) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | semiárido | 122 | r | 0.415 | 0.404 | -0.011 (IC -0.034 a +0.033) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | semiárido | 123 | ETS ≥ 1 mm | 0.229 | 0.236 | +0.007 (IC -0.003 a +0.021) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | subúmido seco | 94 | |viés| % | 23.593% | 23.222% | -0.371 pontos (IC -3.543 a +0.995) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | subúmido seco | 94 | r | 0.391 | 0.400 | +0.009 (IC -0.030 a +0.023) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | subúmido seco | 94 | ETS ≥ 1 mm | 0.223 | 0.232 | +0.009 (IC -0.009 a +0.030) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 444 | |viés| % | 21.831% | 21.357% | -0.475 pontos (IC -2.248 a +0.552) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 444 | r | 0.329 | 0.330 | +0.001 (IC -0.024 a +0.016) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | subúmido úmido | 445 | ETS ≥ 1 mm | 0.151 | 0.152 | +0.001 (IC -0.005 a +0.015) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | úmido | 349 | |viés| % | 21.511% | 19.875% | -1.636 pontos (IC -3.246 a -0.205) | 0.110 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | úmido | 349 | r | 0.251 | 0.291 | +0.040 (IC +0.009 a +0.072) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | úmido | 349 | ETS ≥ 1 mm | 0.105 | 0.113 | +0.007 (IC -0.003 a +0.022) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | muito úmido | 58 | |viés| % | 25.405% | 23.799% | -1.606 pontos (IC -5.747 a +0.152) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | muito úmido | 58 | r | 0.205 | 0.203 | -0.001 (IC -0.044 a +0.042) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · DJF | estação (aviso) | clima | muito úmido | 58 | ETS ≥ 1 mm | 0.075 | 0.090 | +0.015 (IC +0.000 a +0.033) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | Brasil | Brasil | 1055 | |viés| % | 25.573% | 25.310% | -0.263 pontos (IC -1.357 a +0.420) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | Brasil | Brasil | 1055 | r | 0.319 | 0.335 | +0.016 (IC -0.001 a +0.033) | 0.518 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | Brasil | Brasil | 1061 | ETS ≥ 1 mm | 0.169 | 0.180 | +0.010 (IC +0.006 a +0.016) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Norte | 203 | |viés| % | 27.428% | 26.423% | -1.004 pontos (IC -1.916 a +1.187) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Norte | 203 | r | 0.214 | 0.205 | -0.010 (IC -0.033 a +0.006) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Norte | 203 | ETS ≥ 1 mm | 0.090 | 0.099 | +0.009 (IC +0.000 a +0.016) | 0.205 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Nordeste | 234 | |viés| % | 25.478% | 25.661% | +0.183 pontos (IC -1.681 a +1.795) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Nordeste | 234 | r | 0.275 | 0.268 | -0.007 (IC -0.024 a +0.016) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Nordeste | 235 | ETS ≥ 1 mm | 0.137 | 0.149 | +0.013 (IC +0.001 a +0.024) | 0.205 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Centro-Oeste | 159 | |viés| % | 28.177% | 28.191% | +0.013 pontos (IC -0.000 a +0.947) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Centro-Oeste | 159 | r | 0.292 | 0.272 | -0.020 (IC -0.046 a -0.003) | 0.198 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Centro-Oeste | 162 | ETS ≥ 1 mm | 0.180 | 0.180 | -0.000 (IC -0.007 a +0.013) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Sudeste | 302 | |viés| % | 26.320% | 26.236% | -0.084 pontos (IC -3.117 a +1.149) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Sudeste | 302 | r | 0.412 | 0.443 | +0.031 (IC +0.006 a +0.067) | 0.120 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Sudeste | 303 | ETS ≥ 1 mm | 0.231 | 0.245 | +0.014 (IC +0.005 a +0.026) | 0.072 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Sul | 157 | |viés| % | 21.095% | 18.232% | -2.862 pontos (IC -6.872 a -0.016) | 0.440 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Sul | 157 | r | 0.388 | 0.474 | +0.086 (IC +0.044 a +0.129) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | região | Sul | 158 | ETS ≥ 1 mm | 0.171 | 0.186 | +0.016 (IC +0.008 a +0.033) | 0.020 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | semiárido | 121 | |viés| % | 32.655% | 32.175% | -0.480 pontos (IC -3.753 a +0.991) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | semiárido | 121 | r | 0.302 | 0.328 | +0.027 (IC +0.000 a +0.079) | 0.480 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | semiárido | 122 | ETS ≥ 1 mm | 0.154 | 0.175 | +0.021 (IC +0.007 a +0.046) | 0.072 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | subúmido seco | 96 | |viés| % | 27.922% | 27.472% | -0.450 pontos (IC -3.378 a +0.898) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | subúmido seco | 96 | r | 0.325 | 0.319 | -0.006 (IC -0.034 a +0.026) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | subúmido seco | 97 | ETS ≥ 1 mm | 0.207 | 0.219 | +0.012 (IC -0.014 a +0.035) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 444 | |viés| % | 24.880% | 25.021% | +0.141 pontos (IC -1.212 a +0.953) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 444 | r | 0.339 | 0.350 | +0.011 (IC -0.013 a +0.034) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | subúmido úmido | 447 | ETS ≥ 1 mm | 0.200 | 0.212 | +0.012 (IC +0.001 a +0.020) | 0.126 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | úmido | 337 | |viés| % | 23.240% | 20.859% | -2.381 pontos (IC -4.489 a -0.008) | 0.429 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | úmido | 337 | r | 0.315 | 0.350 | +0.035 (IC -0.009 a +0.065) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | úmido | 338 | ETS ≥ 1 mm | 0.129 | 0.143 | +0.014 (IC +0.002 a +0.028) | 0.126 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | muito úmido | 57 | |viés| % | 21.178% | 23.042% | +1.863 pontos (IC -3.627 a +7.806) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | muito úmido | 57 | r | 0.226 | 0.216 | -0.010 (IC -0.033 a +0.014) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · MAM | estação (aviso) | clima | muito úmido | 57 | ETS ≥ 1 mm | 0.066 | 0.095 | +0.030 (IC -0.008 a +0.036) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | Brasil | Brasil | 788 | |viés| % | 35.743% | 35.321% | -0.422 pontos (IC -2.744 a +0.090) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | Brasil | Brasil | 787 | r | 0.297 | 0.341 | +0.044 (IC +0.021 a +0.069) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | Brasil | Brasil | 824 | ETS ≥ 1 mm | 0.150 | 0.167 | +0.017 (IC +0.004 a +0.026) | 0.088 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Norte | 119 | |viés| % | 33.004% | 33.004% | -0.000 pontos (IC -0.000 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Norte | 118 | r | 0.249 | 0.222 | -0.027 (IC -0.054 a +0.000) | 0.408 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Norte | 121 | ETS ≥ 1 mm | 0.059 | 0.069 | +0.010 (IC -0.009 a +0.018) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Nordeste | 176 | |viés| % | 49.943% | 49.943% | +0.000 pontos (IC -4.997 a +2.839) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Nordeste | 176 | r | 0.221 | 0.237 | +0.016 (IC -0.013 a +0.082) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Nordeste | 189 | ETS ≥ 1 mm | 0.099 | 0.113 | +0.014 (IC -0.001 a +0.023) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Centro-Oeste | 101 | |viés| % | 52.230% | 52.230% | -0.000 pontos (IC -3.810 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Centro-Oeste | 101 | r | 0.249 | 0.255 | +0.005 (IC -0.029 a +0.053) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Centro-Oeste | 113 | ETS ≥ 1 mm | 0.118 | 0.118 | +0.000 (IC -0.030 a +0.032) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Sudeste | 274 | |viés| % | 36.157% | 35.940% | -0.217 pontos (IC -3.187 a +1.298) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Sudeste | 274 | r | 0.364 | 0.434 | +0.070 (IC +0.026 a +0.114) | 0.063 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Sudeste | 283 | ETS ≥ 1 mm | 0.196 | 0.222 | +0.026 (IC +0.003 a +0.049) | 0.130 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Sul | 118 | |viés| % | 23.301% | 21.297% | -2.004 pontos (IC -4.880 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Sul | 118 | r | 0.337 | 0.534 | +0.197 (IC +0.040 a +0.325) | 0.030 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | região | Sul | 118 | ETS ≥ 1 mm | 0.234 | 0.244 | +0.010 (IC +0.000 a +0.057) | 0.736 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | semiárido | 82 | |viés| % | 47.146% | 46.414% | -0.732 pontos (IC -7.676 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | semiárido | 82 | r | 0.244 | 0.344 | +0.100 (IC +0.000 a +0.149) | 0.495 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | semiárido | 94 | ETS ≥ 1 mm | 0.092 | 0.102 | +0.010 (IC +0.000 a +0.063) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | subúmido seco | 72 | |viés| % | 51.734% | 51.734% | +0.000 pontos (IC -6.458 a +5.974) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | subúmido seco | 72 | r | 0.245 | 0.298 | +0.053 (IC +0.000 a +0.083) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | subúmido seco | 74 | ETS ≥ 1 mm | 0.165 | 0.165 | +0.000 (IC -0.016 a +0.003) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 348 | |viés| % | 41.350% | 40.554% | -0.796 pontos (IC -3.215 a +1.245) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 347 | r | 0.313 | 0.360 | +0.046 (IC +0.002 a +0.083) | 0.238 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | subúmido úmido | 364 | ETS ≥ 1 mm | 0.164 | 0.187 | +0.024 (IC +0.004 a +0.044) | 0.144 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | úmido | 252 | |viés| % | 26.053% | 23.678% | -2.375 pontos (IC -4.022 a -0.054) | 0.264 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | úmido | 252 | r | 0.292 | 0.336 | +0.044 (IC +0.009 a +0.099) | 0.176 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | úmido | 258 | ETS ≥ 1 mm | 0.153 | 0.164 | +0.011 (IC -0.008 a +0.027) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | muito úmido | 34 | |viés| % | 24.390% | 20.259% | -4.132 pontos (IC -11.668 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | muito úmido | 34 | r | 0.270 | 0.266 | -0.004 (IC -0.046 a +0.082) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · JJA | estação (aviso) | clima | muito úmido | 34 | ETS ≥ 1 mm | 0.111 | 0.093 | -0.018 (IC -0.029 a +0.030) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | Brasil | Brasil | 6 | |viés| % | 48.455% | 48.455% | +0.000 pontos (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | Brasil | Brasil | 6 | r | 0.285 | 0.285 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | Brasil | Brasil | 6 | ETS ≥ 1 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | região | Nordeste | 6 | |viés| % | 48.455% | 48.455% | +0.000 pontos (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | região | Nordeste | 6 | r | 0.285 | 0.285 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | região | Nordeste | 6 | ETS ≥ 1 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | semiárido | 2 | |viés| % | 23.636% | 23.636% | +0.000 pontos (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | semiárido | 2 | r | 0.076 | 0.076 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | semiárido | 2 | ETS ≥ 1 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | subúmido seco | 2 | |viés| % | 70.235% | 70.235% | +0.000 pontos (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | subúmido seco | 2 | r | 0.566 | 0.566 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | subúmido seco | 2 | ETS ≥ 1 mm | 0.000 | -0.011 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | subúmido úmido | 2 | |viés| % | 66.005% | 66.005% | +0.000 pontos (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | subúmido úmido | 2 | r | 0.163 | 0.163 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 · SON | estação (aviso) | clima | subúmido úmido | 2 | ETS ≥ 1 mm | 0.179 | 0.179 | +0.000 (IC +0.000 a +0.000) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | |viés| % | 18.457% | 17.381% | -1.075 pontos (IC -1.939 a -0.140) | 0.110 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 51 | erro do p99 % | 30.471% | 30.451% | -0.021 pontos (IC -10.077 a +7.799) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | r | 0.380 | 0.381 | +0.002 (IC -0.010 a +0.019) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | KGE | 0.273 | 0.291 | +0.018 (IC +0.006 a +0.029) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | NSE | 0.036 | 0.019 | -0.017 (IC -0.046 a +0.000) | 0.265 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | MAE | 4.498 mm/dia | 4.432 mm/dia | -0.067 mm/dia (IC -0.170 a -0.004) | 0.360 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | detecção ≥ 1 mm % | 81.818% | 82.051% | +0.233 pontos (IC -0.608 a +1.292) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | alarme falso ≥ 1 mm % | 52.847% | 51.681% | -1.166 pontos (IC -1.985 a -0.375) | 0.033 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | ETS ≥ 1 mm | 0.231 | 0.245 | +0.014 (IC +0.007 a +0.020) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | ETS ≥ 10 mm | 0.180 | 0.189 | +0.009 (IC +0.001 a +0.018) | 0.324 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 914 | ETS ≥ 20 mm | 0.105 | 0.106 | +0.001 (IC -0.005 a +0.007) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | Brasil | Brasil | 854 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.002 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | |viés| % | 18.090% | 18.195% | +0.105 pontos (IC -1.254 a +0.789) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 38 | erro do p99 % | 32.163% | 29.006% | -3.156 pontos (IC -12.588 a +9.520) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | r | 0.265 | 0.252 | -0.014 (IC -0.037 a +0.002) | 0.896 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | KGE | 0.155 | 0.154 | -0.001 (IC -0.023 a +0.028) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | NSE | -0.102 | -0.251 | -0.149 (IC -0.200 a -0.120) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | MAE | 8.623 mm/dia | 8.786 mm/dia | +0.163 mm/dia (IC +0.045 a +0.398) | 0.250 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | detecção ≥ 1 mm % | 90.476% | 89.744% | -0.733 pontos (IC -1.539 a -0.349) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | alarme falso ≥ 1 mm % | 49.699% | 49.800% | +0.101 pontos (IC -0.819 a +0.545) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | ETS ≥ 1 mm | 0.136 | 0.144 | +0.008 (IC -0.001 a +0.015) | 0.705 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | ETS ≥ 10 mm | 0.115 | 0.109 | -0.006 (IC -0.010 a +0.007) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 150 | ETS ≥ 20 mm | 0.076 | 0.064 | -0.012 (IC -0.021 a +0.002) | 0.972 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Norte | 148 | ETS ≥ 50 mm | 0.000 | -0.004 | -0.004 (IC -0.004 a +0.000) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | |viés| % | 22.899% | 22.229% | -0.670 pontos (IC -2.015 a +0.724) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 11 | erro do p99 % | 28.173% | 32.791% | +4.618 pontos (IC -24.934 a +29.205) | 1.000 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | r | 0.338 | 0.335 | -0.003 (IC -0.029 a +0.009) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | KGE | 0.231 | 0.241 | +0.010 (IC -0.012 a +0.023) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | NSE | -0.010 | -0.067 | -0.057 (IC -0.098 a -0.014) | 0.091 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | MAE | 3.581 mm/dia | 3.468 mm/dia | -0.113 mm/dia (IC -0.155 a +0.075) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | detecção ≥ 1 mm % | 78.723% | 77.778% | -0.946 pontos (IC -1.629 a +0.828) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | alarme falso ≥ 1 mm % | 54.545% | 52.941% | -1.604 pontos (IC -2.879 a -0.503) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | ETS ≥ 1 mm | 0.239 | 0.250 | +0.011 (IC +0.004 a +0.021) | 0.054 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | ETS ≥ 10 mm | 0.146 | 0.146 | -0.000 (IC -0.014 a +0.009) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 235 | ETS ≥ 20 mm | 0.078 | 0.073 | -0.005 (IC -0.017 a +0.004) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Nordeste | 206 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.002 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | |viés| % | 19.345% | 19.132% | -0.213 pontos (IC -1.692 a +1.206) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | r | 0.324 | 0.301 | -0.023 (IC -0.043 a -0.008) | 0.110 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | KGE | 0.218 | 0.209 | -0.009 (IC -0.029 a +0.016) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | NSE | 0.027 | -0.046 | -0.073 (IC -0.117 a -0.051) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | MAE | 5.311 mm/dia | 5.397 mm/dia | +0.086 mm/dia (IC -0.016 a +0.248) | 0.744 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | detecção ≥ 1 mm % | 82.160% | 80.000% | -2.160 pontos (IC -3.186 a -0.842) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | alarme falso ≥ 1 mm % | 54.666% | 54.611% | -0.055 pontos (IC -1.026 a +0.522) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | ETS ≥ 1 mm | 0.216 | 0.216 | +0.001 (IC -0.010 a +0.008) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | ETS ≥ 10 mm | 0.150 | 0.141 | -0.008 (IC -0.018 a +0.003) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 124 | ETS ≥ 20 mm | 0.077 | 0.069 | -0.009 (IC -0.023 a +0.001) | 0.850 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Centro-Oeste | 114 | ETS ≥ 50 mm | 0.000 | 0.000 | -0.003 (IC -0.004 a +0.000) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | |viés| % | 14.997% | 12.926% | -2.071 pontos (IC -2.839 a +0.000) | 0.480 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 2 | erro do p99 % | 49.243% | 43.239% | -6.004 pontos (IC -6.331 a -5.678) | 0.008 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | r | 0.501 | 0.521 | +0.020 (IC +0.003 a +0.043) | 0.144 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | KGE | 0.402 | 0.422 | +0.020 (IC +0.005 a +0.044) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | NSE | 0.162 | 0.191 | +0.029 (IC -0.011 a +0.074) | 0.456 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | MAE | 4.002 mm/dia | 3.883 mm/dia | -0.119 mm/dia (IC -0.269 a +0.002) | 0.440 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | detecção ≥ 1 mm % | 83.333% | 84.000% | +0.667 pontos (IC -0.256 a +2.091) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | alarme falso ≥ 1 mm % | 49.296% | 47.945% | -1.351 pontos (IC -2.853 a -0.086) | 0.287 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | ETS ≥ 1 mm | 0.318 | 0.331 | +0.014 (IC +0.002 a +0.036) | 0.128 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | ETS ≥ 10 mm | 0.274 | 0.299 | +0.025 (IC +0.009 a +0.038) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 283 | ETS ≥ 20 mm | 0.178 | 0.189 | +0.011 (IC -0.007 a +0.031) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sudeste | 270 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.002 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | |viés| % | 16.236% | 12.828% | -3.407 pontos (IC -5.191 a -0.258) | 0.189 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | r | 0.381 | 0.457 | +0.076 (IC +0.031 a +0.124) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | KGE | 0.271 | 0.344 | +0.073 (IC +0.028 a +0.121) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | NSE | 0.060 | 0.145 | +0.085 (IC +0.038 a +0.162) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | MAE | 4.545 mm/dia | 4.391 mm/dia | -0.154 mm/dia (IC -0.512 a -0.086) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | detecção ≥ 1 mm % | 70.479% | 76.697% | +6.218 pontos (IC +3.019 a +7.739) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | alarme falso ≥ 1 mm % | 59.731% | 59.169% | -0.562 pontos (IC -2.240 a +0.361) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | ETS ≥ 1 mm | 0.185 | 0.206 | +0.021 (IC +0.008 a +0.038) | 0.030 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | ETS ≥ 10 mm | 0.176 | 0.209 | +0.033 (IC +0.016 a +0.065) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 122 | ETS ≥ 20 mm | 0.097 | 0.128 | +0.031 (IC +0.006 a +0.051) | 0.066 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | região | Sul | 116 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.003 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | |viés| % | 25.830% | 26.100% | +0.270 pontos (IC -2.916 a +1.628) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | r | 0.367 | 0.390 | +0.023 (IC -0.023 a +0.044) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | KGE | 0.239 | 0.259 | +0.020 (IC -0.019 a +0.044) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | NSE | 0.029 | 0.029 | +0.000 (IC -0.068 a +0.052) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | MAE | 2.654 mm/dia | 2.600 mm/dia | -0.054 mm/dia (IC -0.148 a +0.049) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | detecção ≥ 1 mm % | 71.612% | 71.308% | -0.304 pontos (IC -2.857 a +1.021) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | alarme falso ≥ 1 mm % | 58.140% | 56.594% | -1.545 pontos (IC -3.940 a -0.542) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | ETS ≥ 1 mm | 0.248 | 0.263 | +0.015 (IC -0.001 a +0.037) | 0.438 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | ETS ≥ 10 mm | 0.167 | 0.189 | +0.022 (IC -0.008 a +0.048) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 122 | ETS ≥ 20 mm | 0.080 | 0.093 | +0.013 (IC -0.005 a +0.029) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | semiárido | 103 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC +0.000 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | |viés| % | 21.544% | 20.985% | -0.558 pontos (IC -2.152 a +0.915) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 1 | erro do p99 % | 0.164% | 32.791% | +32.627 pontos (IC +32.627 a +32.627) | 0.008 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | r | 0.424 | 0.441 | +0.017 (IC -0.032 a +0.040) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | KGE | 0.328 | 0.331 | +0.003 (IC -0.020 a +0.034) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | NSE | 0.081 | 0.038 | -0.043 (IC -0.074 a +0.003) | 0.348 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | MAE | 3.192 mm/dia | 3.203 mm/dia | +0.010 mm/dia (IC -0.271 a +0.089) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | detecção ≥ 1 mm % | 79.847% | 80.659% | +0.812 pontos (IC -1.419 a +1.781) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | alarme falso ≥ 1 mm % | 53.438% | 52.248% | -1.189 pontos (IC -1.615 a +0.237) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | ETS ≥ 1 mm | 0.289 | 0.302 | +0.014 (IC -0.002 a +0.020) | 0.705 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | ETS ≥ 10 mm | 0.223 | 0.215 | -0.007 (IC -0.027 a +0.013) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 90 | ETS ≥ 20 mm | 0.123 | 0.112 | -0.012 (IC -0.032 a +0.017) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido seco | 82 | ETS ≥ 50 mm | 0.000 | 0.000 | -0.001 (IC -0.002 a +0.000) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | |viés| % | 17.211% | 16.319% | -0.893 pontos (IC -2.153 a +0.193) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 6 | erro do p99 % | 33.236% | 39.646% | +6.411 pontos (IC -12.274 a +30.910) | 1.000 | pequeno | pequeno |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | r | 0.404 | 0.395 | -0.009 (IC -0.026 a +0.007) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | KGE | 0.310 | 0.311 | +0.001 (IC -0.012 a +0.019) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | NSE | 0.073 | 0.039 | -0.034 (IC -0.060 a -0.005) | 0.126 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | MAE | 4.557 mm/dia | 4.545 mm/dia | -0.012 mm/dia (IC -0.138 a +0.088) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | detecção ≥ 1 mm % | 83.333% | 83.019% | -0.314 pontos (IC -1.475 a +0.877) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | alarme falso ≥ 1 mm % | 50.617% | 50.000% | -0.617 pontos (IC -1.964 a +0.013) | 0.768 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | ETS ≥ 1 mm | 0.265 | 0.271 | +0.006 (IC -0.002 a +0.015) | 0.705 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | ETS ≥ 10 mm | 0.200 | 0.203 | +0.003 (IC -0.008 a +0.017) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 397 | ETS ≥ 20 mm | 0.123 | 0.116 | -0.007 (IC -0.020 a +0.002) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | subúmido úmido | 373 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.003 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | |viés| % | 15.096% | 13.515% | -1.582 pontos (IC -3.530 a -0.268) | 0.140 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 25 | erro do p99 % | 30.471% | 28.514% | -1.958 pontos (IC -21.017 a +8.873) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | r | 0.340 | 0.358 | +0.018 (IC -0.005 a +0.056) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | KGE | 0.240 | 0.286 | +0.045 (IC +0.014 a +0.063) | 0.090 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | NSE | -0.009 | -0.001 | +0.008 (IC -0.073 a +0.056) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | MAE | 5.749 mm/dia | 5.611 mm/dia | -0.138 mm/dia (IC -0.447 a +0.186) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | detecção ≥ 1 mm % | 82.353% | 83.527% | +1.174 pontos (IC -0.406 a +4.367) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | alarme falso ≥ 1 mm % | 54.692% | 53.572% | -1.120 pontos (IC -2.545 a -0.069) | 0.264 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | ETS ≥ 1 mm | 0.168 | 0.183 | +0.015 (IC +0.003 a +0.023) | 0.128 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | ETS ≥ 10 mm | 0.148 | 0.169 | +0.021 (IC +0.001 a +0.039) | 0.336 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 266 | ETS ≥ 20 mm | 0.093 | 0.103 | +0.009 (IC -0.002 a +0.021) | 0.972 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | úmido | 258 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.004 a +0.000) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | |viés| % | 20.351% | 20.290% | -0.061 pontos (IC -5.487 a +0.084) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 19 | erro do p99 % | 34.162% | 30.451% | -3.711 pontos (IC -17.196 a +12.871) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | r | 0.271 | 0.277 | +0.006 (IC -0.046 a +0.052) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | KGE | 0.171 | 0.163 | -0.008 (IC -0.028 a +0.075) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | NSE | -0.102 | -0.241 | -0.139 (IC -0.233 a -0.040) | 0.016 | veto | veto |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | MAE | 9.097 mm/dia | 9.580 mm/dia | +0.483 mm/dia (IC -0.189 a +0.675) | 0.581 | aviso | aviso |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | detecção ≥ 1 mm % | 93.258% | 92.623% | -0.635 pontos (IC -2.247 a +0.000) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | alarme falso ≥ 1 mm % | 43.243% | 41.667% | -1.577 pontos (IC -1.577 a +0.419) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | ETS ≥ 1 mm | 0.123 | 0.120 | -0.003 (IC -0.008 a +0.025) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | ETS ≥ 10 mm | 0.110 | 0.130 | +0.020 (IC -0.013 a +0.041) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 39 | ETS ≥ 20 mm | 0.092 | 0.084 | -0.008 (IC -0.026 a +0.023) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 2026 | decide | clima | muito úmido | 38 | ETS ≥ 50 mm | 0.000 | 0.000 | +0.000 (IC -0.003 a +0.022) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | Brasil | Brasil | 4682 | |viés| % | 5.122% | 5.374% | +0.251 pontos (IC +0.138 a +0.337) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | Brasil | Brasil | 4682 | r | 0.747 | 0.726 | -0.021 (IC -0.024 a -0.018) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | Brasil | Brasil | 4682 | ETS ≥ 1 mm | 0.370 | 0.363 | -0.007 (IC -0.009 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Norte | 372 | |viés| % | 6.450% | 6.501% | +0.051 pontos (IC -0.205 a +0.317) | 0.918 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Norte | 372 | r | 0.656 | 0.647 | -0.009 (IC -0.014 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Norte | 372 | ETS ≥ 1 mm | 0.189 | 0.202 | +0.012 (IC +0.006 a +0.016) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Nordeste | 1596 | |viés| % | 7.461% | 7.570% | +0.109 pontos (IC -0.087 a +0.389) | 0.845 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Nordeste | 1596 | r | 0.723 | 0.698 | -0.025 (IC -0.030 a -0.021) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Nordeste | 1596 | ETS ≥ 1 mm | 0.344 | 0.344 | -0.001 (IC -0.005 a +0.001) | 0.834 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Centro-Oeste | 356 | |viés| % | 5.289% | 5.500% | +0.211 pontos (IC -0.128 a +0.400) | 0.918 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Centro-Oeste | 356 | r | 0.666 | 0.645 | -0.020 (IC -0.031 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Centro-Oeste | 356 | ETS ≥ 1 mm | 0.245 | 0.250 | +0.005 (IC +0.001 a +0.011) | 0.190 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Sudeste | 1475 | |viés| % | 3.971% | 4.219% | +0.248 pontos (IC +0.043 a +0.477) | 0.108 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Sudeste | 1475 | r | 0.779 | 0.762 | -0.017 (IC -0.021 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Sudeste | 1475 | ETS ≥ 1 mm | 0.411 | 0.401 | -0.009 (IC -0.013 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Sul | 883 | |viés| % | 4.183% | 4.433% | +0.250 pontos (IC +0.047 a +0.453) | 0.108 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Sul | 883 | r | 0.796 | 0.773 | -0.023 (IC -0.029 a -0.019) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | região | Sul | 883 | ETS ≥ 1 mm | 0.415 | 0.412 | -0.003 (IC -0.009 a -0.001) | 0.063 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | semiárido | 963 | |viés| % | 7.080% | 7.305% | +0.225 pontos (IC -0.086 a +0.519) | 0.845 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | semiárido | 963 | r | 0.725 | 0.695 | -0.029 (IC -0.034 a -0.023) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | semiárido | 963 | ETS ≥ 1 mm | 0.353 | 0.350 | -0.004 (IC -0.009 a +0.000) | 0.264 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | subúmido seco | 378 | |viés| % | 6.608% | 6.741% | +0.133 pontos (IC -0.061 a +0.737) | 0.606 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | subúmido seco | 378 | r | 0.737 | 0.719 | -0.018 (IC -0.032 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | subúmido seco | 378 | ETS ≥ 1 mm | 0.355 | 0.353 | -0.002 (IC -0.010 a +0.004) | 0.870 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | subúmido úmido | 1822 | |viés| % | 4.336% | 4.541% | +0.205 pontos (IC +0.060 a +0.366) | 0.040 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | subúmido úmido | 1822 | r | 0.753 | 0.733 | -0.020 (IC -0.024 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | subúmido úmido | 1822 | ETS ≥ 1 mm | 0.374 | 0.368 | -0.006 (IC -0.011 a -0.002) | 0.056 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | úmido | 1355 | |viés| % | 4.686% | 4.996% | +0.310 pontos (IC +0.081 a +0.489) | 0.119 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | úmido | 1355 | r | 0.765 | 0.743 | -0.022 (IC -0.026 a -0.013) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | úmido | 1355 | ETS ≥ 1 mm | 0.385 | 0.379 | -0.006 (IC -0.010 a -0.002) | 0.096 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | muito úmido | 164 | |viés| % | 7.699% | 7.897% | +0.198 pontos (IC -0.312 a +0.993) | 0.918 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | muito úmido | 164 | r | 0.707 | 0.697 | -0.010 (IC -0.029 a -0.002) | 0.027 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · DJF | estação (aviso) | clima | muito úmido | 164 | ETS ≥ 1 mm | 0.299 | 0.305 | +0.005 (IC -0.011 a +0.017) | 0.870 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | Brasil | Brasil | 4682 | |viés| % | 5.617% | 5.871% | +0.254 pontos (IC +0.121 a +0.364) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | Brasil | Brasil | 4682 | r | 0.754 | 0.735 | -0.018 (IC -0.023 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | Brasil | Brasil | 4682 | ETS ≥ 1 mm | 0.400 | 0.395 | -0.005 (IC -0.008 a -0.002) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Norte | 372 | |viés| % | 6.515% | 6.601% | +0.086 pontos (IC -0.151 a +0.274) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Norte | 372 | r | 0.655 | 0.643 | -0.013 (IC -0.017 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Norte | 372 | ETS ≥ 1 mm | 0.187 | 0.196 | +0.009 (IC +0.004 a +0.015) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Nordeste | 1596 | |viés| % | 7.832% | 8.121% | +0.289 pontos (IC -0.056 a +0.619) | 0.640 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Nordeste | 1596 | r | 0.715 | 0.690 | -0.025 (IC -0.032 a -0.021) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Nordeste | 1596 | ETS ≥ 1 mm | 0.314 | 0.309 | -0.005 (IC -0.008 a -0.002) | 0.014 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Centro-Oeste | 356 | |viés| % | 6.205% | 6.241% | +0.036 pontos (IC -0.229 a +0.549) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Centro-Oeste | 356 | r | 0.691 | 0.664 | -0.027 (IC -0.034 a -0.020) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Centro-Oeste | 356 | ETS ≥ 1 mm | 0.357 | 0.359 | +0.003 (IC -0.003 a +0.007) | 0.810 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Sudeste | 1475 | |viés| % | 4.526% | 4.854% | +0.328 pontos (IC +0.147 a +0.559) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Sudeste | 1475 | r | 0.790 | 0.777 | -0.014 (IC -0.017 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Sudeste | 1475 | ETS ≥ 1 mm | 0.470 | 0.461 | -0.009 (IC -0.013 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Sul | 883 | |viés| % | 3.912% | 4.176% | +0.264 pontos (IC +0.020 a +0.481) | 0.232 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Sul | 883 | r | 0.850 | 0.835 | -0.015 (IC -0.019 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | região | Sul | 883 | ETS ≥ 1 mm | 0.486 | 0.477 | -0.010 (IC -0.011 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | semiárido | 963 | |viés| % | 7.842% | 8.265% | +0.423 pontos (IC -0.066 a +0.782) | 0.486 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | semiárido | 963 | r | 0.715 | 0.689 | -0.026 (IC -0.036 a -0.022) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | semiárido | 963 | ETS ≥ 1 mm | 0.320 | 0.313 | -0.007 (IC -0.012 a -0.002) | 0.048 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | subúmido seco | 378 | |viés| % | 7.767% | 8.044% | +0.277 pontos (IC -0.111 a +1.066) | 0.640 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | subúmido seco | 378 | r | 0.726 | 0.701 | -0.025 (IC -0.034 a -0.015) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | subúmido seco | 378 | ETS ≥ 1 mm | 0.348 | 0.339 | -0.010 (IC -0.017 a -0.001) | 0.092 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | subúmido úmido | 1822 | |viés| % | 4.551% | 4.893% | +0.342 pontos (IC +0.173 a +0.479) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | subúmido úmido | 1822 | r | 0.764 | 0.746 | -0.018 (IC -0.022 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | subúmido úmido | 1822 | ETS ≥ 1 mm | 0.431 | 0.422 | -0.009 (IC -0.012 a -0.001) | 0.085 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | úmido | 1355 | |viés| % | 5.129% | 5.352% | +0.223 pontos (IC -0.000 a +0.414) | 0.364 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | úmido | 1355 | r | 0.799 | 0.784 | -0.015 (IC -0.019 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | úmido | 1355 | ETS ≥ 1 mm | 0.448 | 0.440 | -0.008 (IC -0.011 a -0.002) | 0.092 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | muito úmido | 164 | |viés| % | 8.151% | 8.374% | +0.223 pontos (IC -0.676 a +1.013) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | muito úmido | 164 | r | 0.731 | 0.722 | -0.009 (IC -0.023 a +0.003) | 0.093 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · MAM | estação (aviso) | clima | muito úmido | 164 | ETS ≥ 1 mm | 0.295 | 0.306 | +0.012 (IC -0.018 a +0.028) | 0.810 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | Brasil | Brasil | 4671 | |viés| % | 8.487% | 8.711% | +0.224 pontos (IC +0.016 a +0.550) | 0.385 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | Brasil | Brasil | 4671 | r | 0.769 | 0.755 | -0.014 (IC -0.017 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | Brasil | Brasil | 4680 | ETS ≥ 1 mm | 0.422 | 0.413 | -0.009 (IC -0.015 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Norte | 372 | |viés| % | 10.717% | 10.570% | -0.147 pontos (IC -0.466 a +0.150) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Norte | 372 | r | 0.622 | 0.619 | -0.004 (IC -0.010 a +0.003) | 0.474 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Norte | 372 | ETS ≥ 1 mm | 0.243 | 0.248 | +0.005 (IC +0.002 a +0.011) | 0.015 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Nordeste | 1585 | |viés| % | 17.041% | 17.378% | +0.337 pontos (IC -0.026 a +0.878) | 0.648 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Nordeste | 1585 | r | 0.683 | 0.663 | -0.020 (IC -0.030 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Nordeste | 1594 | ETS ≥ 1 mm | 0.301 | 0.292 | -0.009 (IC -0.014 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Centro-Oeste | 356 | |viés| % | 10.521% | 10.686% | +0.165 pontos (IC -0.904 a +0.748) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Centro-Oeste | 356 | r | 0.723 | 0.715 | -0.008 (IC -0.019 a +0.006) | 0.474 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Centro-Oeste | 356 | ETS ≥ 1 mm | 0.383 | 0.383 | -0.001 (IC -0.008 a +0.007) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Sudeste | 1475 | |viés| % | 6.362% | 6.719% | +0.357 pontos (IC +0.016 a +0.582) | 0.385 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Sudeste | 1475 | r | 0.827 | 0.820 | -0.007 (IC -0.011 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Sudeste | 1475 | ETS ≥ 1 mm | 0.516 | 0.507 | -0.009 (IC -0.013 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Sul | 883 | |viés| % | 3.829% | 4.047% | +0.218 pontos (IC -0.043 a +0.440) | 0.740 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Sul | 883 | r | 0.884 | 0.870 | -0.014 (IC -0.017 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | região | Sul | 883 | ETS ≥ 1 mm | 0.559 | 0.549 | -0.010 (IC -0.013 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | semiárido | 957 | |viés| % | 19.715% | 20.826% | +1.111 pontos (IC +0.020 a +1.880) | 0.405 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | semiárido | 957 | r | 0.670 | 0.644 | -0.027 (IC -0.036 a -0.016) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | semiárido | 963 | ETS ≥ 1 mm | 0.294 | 0.279 | -0.015 (IC -0.020 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | subúmido seco | 373 | |viés| % | 18.020% | 18.599% | +0.578 pontos (IC -0.418 a +1.904) | 0.848 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | subúmido seco | 373 | r | 0.701 | 0.677 | -0.023 (IC -0.038 a -0.008) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | subúmido seco | 376 | ETS ≥ 1 mm | 0.323 | 0.309 | -0.013 (IC -0.021 a -0.003) | 0.032 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | subúmido úmido | 1822 | |viés| % | 6.627% | 6.771% | +0.144 pontos (IC -0.034 a +0.494) | 0.651 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | subúmido úmido | 1822 | r | 0.799 | 0.789 | -0.010 (IC -0.016 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | subúmido úmido | 1822 | ETS ≥ 1 mm | 0.476 | 0.467 | -0.008 (IC -0.016 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | úmido | 1355 | |viés| % | 5.542% | 5.815% | +0.273 pontos (IC -0.051 a +0.578) | 0.696 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | úmido | 1355 | r | 0.835 | 0.823 | -0.012 (IC -0.017 a -0.007) | 0.012 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | úmido | 1355 | ETS ≥ 1 mm | 0.507 | 0.497 | -0.010 (IC -0.013 a -0.002) | 0.057 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | muito úmido | 164 | |viés| % | 8.713% | 9.339% | +0.625 pontos (IC -0.221 a +1.052) | 0.939 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | muito úmido | 164 | r | 0.720 | 0.710 | -0.010 (IC -0.032 a +0.003) | 0.474 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · JJA | estação (aviso) | clima | muito úmido | 164 | ETS ≥ 1 mm | 0.358 | 0.375 | +0.017 (IC -0.015 a +0.027) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | Brasil | Brasil | 4620 | |viés| % | 6.237% | 6.495% | +0.258 pontos (IC +0.127 a +0.416) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | Brasil | Brasil | 4620 | r | 0.760 | 0.742 | -0.018 (IC -0.021 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | Brasil | Brasil | 4676 | ETS ≥ 1 mm | 0.414 | 0.407 | -0.007 (IC -0.010 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Norte | 372 | |viés| % | 9.444% | 9.432% | -0.011 pontos (IC -0.511 a +0.102) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Norte | 372 | r | 0.639 | 0.630 | -0.009 (IC -0.015 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Norte | 372 | ETS ≥ 1 mm | 0.244 | 0.254 | +0.010 (IC +0.003 a +0.011) | 0.021 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Nordeste | 1534 | |viés| % | 13.417% | 14.200% | +0.782 pontos (IC -0.022 a +1.189) | 0.420 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Nordeste | 1534 | r | 0.700 | 0.678 | -0.022 (IC -0.028 a -0.017) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Nordeste | 1590 | ETS ≥ 1 mm | 0.322 | 0.315 | -0.007 (IC -0.010 a -0.001) | 0.024 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Centro-Oeste | 356 | |viés| % | 5.437% | 5.461% | +0.024 pontos (IC -0.181 a +0.152) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Centro-Oeste | 356 | r | 0.701 | 0.678 | -0.024 (IC -0.030 a -0.015) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Centro-Oeste | 356 | ETS ≥ 1 mm | 0.346 | 0.352 | +0.006 (IC -0.001 a +0.009) | 0.318 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Sudeste | 1475 | |viés| % | 4.204% | 4.304% | +0.101 pontos (IC -0.033 a +0.444) | 0.500 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Sudeste | 1475 | r | 0.803 | 0.789 | -0.014 (IC -0.017 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Sudeste | 1475 | ETS ≥ 1 mm | 0.488 | 0.479 | -0.009 (IC -0.013 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Sul | 883 | |viés| % | 3.952% | 4.089% | +0.137 pontos (IC +0.084 a +0.475) | 0.020 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Sul | 883 | r | 0.856 | 0.841 | -0.014 (IC -0.020 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | região | Sul | 883 | ETS ≥ 1 mm | 0.510 | 0.504 | -0.006 (IC -0.011 a -0.002) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | semiárido | 918 | |viés| % | 13.409% | 14.054% | +0.645 pontos (IC -0.096 a +1.329) | 0.500 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | semiárido | 918 | r | 0.703 | 0.675 | -0.028 (IC -0.036 a -0.022) | 0.011 | aviso (estação do ano) | veto |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | semiárido | 959 | ETS ≥ 1 mm | 0.323 | 0.314 | -0.009 (IC -0.012 a -0.002) | 0.016 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | subúmido seco | 365 | |viés| % | 9.953% | 10.740% | +0.786 pontos (IC -0.000 a +2.009) | 0.378 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | subúmido seco | 365 | r | 0.721 | 0.711 | -0.010 (IC -0.022 a -0.005) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | subúmido seco | 376 | ETS ≥ 1 mm | 0.362 | 0.356 | -0.006 (IC -0.016 a +0.002) | 0.344 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | subúmido úmido | 1818 | |viés| % | 4.548% | 4.751% | +0.202 pontos (IC +0.010 a +0.331) | 0.344 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | subúmido úmido | 1818 | r | 0.770 | 0.753 | -0.017 (IC -0.022 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | subúmido úmido | 1822 | ETS ≥ 1 mm | 0.445 | 0.436 | -0.008 (IC -0.012 a -0.001) | 0.070 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | úmido | 1355 | |viés| % | 5.253% | 5.512% | +0.259 pontos (IC +0.023 a +0.415) | 0.243 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | úmido | 1355 | r | 0.809 | 0.794 | -0.016 (IC -0.021 a -0.009) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | úmido | 1355 | ETS ≥ 1 mm | 0.465 | 0.457 | -0.008 (IC -0.012 a -0.002) | 0.070 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | muito úmido | 164 | |viés| % | 13.273% | 12.787% | -0.486 pontos (IC -1.568 a +1.254) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | muito úmido | 164 | r | 0.708 | 0.710 | +0.002 (IC -0.023 a +0.011) | 0.706 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 · SON | estação (aviso) | clima | muito úmido | 164 | ETS ≥ 1 mm | 0.316 | 0.327 | +0.011 (IC -0.008 a +0.023) | 0.522 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | |viés| % | 4.916% | 5.169% | +0.253 pontos (IC +0.149 a +0.410) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4681 | erro do p99 % | 35.591% | 21.233% | -14.359 pontos (IC -15.725 a -13.360) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4680 | erro do Rx1day % | 29.165% | 14.293% | -14.872 pontos (IC -15.970 a -13.884) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4679 | erro do R95p % | 9.051% | 20.070% | +11.018 pontos (IC +9.618 a +12.768) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | r | 0.767 | 0.748 | -0.018 (IC -0.023 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | KGE | 0.646 | 0.677 | +0.031 (IC +0.027 a +0.036) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | NSE | 0.581 | 0.544 | -0.037 (IC -0.043 a -0.031) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | MAE | 2.481 mm/dia | 2.564 mm/dia | +0.083 mm/dia (IC +0.075 a +0.107) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | detecção ≥ 1 mm % | 94.156% | 92.751% | -1.405 pontos (IC -1.508 a -1.275) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | alarme falso ≥ 1 mm % | 39.882% | 39.842% | -0.040 pontos (IC -0.235 a +0.176) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | ETS ≥ 1 mm | 0.437 | 0.432 | -0.005 (IC -0.008 a -0.003) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | ETS ≥ 10 mm | 0.441 | 0.422 | -0.020 (IC -0.022 a -0.017) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | ETS ≥ 20 mm | 0.373 | 0.346 | -0.027 (IC -0.031 a -0.023) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | Brasil | Brasil | 4682 | ETS ≥ 50 mm | 0.192 | 0.261 | +0.069 (IC +0.062 a +0.077) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | |viés| % | 5.893% | 5.936% | +0.043 pontos (IC -0.100 a +0.362) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | erro do p99 % | 47.232% | 30.197% | -17.034 pontos (IC -17.802 a -16.354) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | erro do Rx1day % | 40.854% | 21.360% | -19.494 pontos (IC -20.204 a -18.658) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | erro do R95p % | 12.022% | 15.723% | +3.702 pontos (IC +1.357 a +7.023) | 0.012 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | r | 0.680 | 0.666 | -0.013 (IC -0.017 a -0.007) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | KGE | 0.508 | 0.577 | +0.069 (IC +0.061 a +0.075) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | NSE | 0.452 | 0.432 | -0.020 (IC -0.030 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | MAE | 4.955 mm/dia | 4.938 mm/dia | -0.018 mm/dia (IC -0.067 a +0.062) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | detecção ≥ 1 mm % | 95.799% | 94.884% | -0.914 pontos (IC -1.118 a -0.756) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | alarme falso ≥ 1 mm % | 43.889% | 43.238% | -0.651 pontos (IC -0.973 a -0.521) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | ETS ≥ 1 mm | 0.291 | 0.301 | +0.010 (IC +0.005 a +0.013) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | ETS ≥ 10 mm | 0.345 | 0.333 | -0.012 (IC -0.019 a -0.008) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | ETS ≥ 20 mm | 0.272 | 0.257 | -0.015 (IC -0.020 a -0.010) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Norte | 372 | ETS ≥ 50 mm | 0.076 | 0.181 | +0.105 (IC +0.096 a +0.112) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | |viés| % | 7.466% | 7.710% | +0.244 pontos (IC -0.027 a +0.532) | 0.405 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | erro do p99 % | 43.311% | 27.563% | -15.748 pontos (IC -16.470 a -15.050) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1595 | erro do Rx1day % | 34.351% | 17.359% | -16.992 pontos (IC -17.637 a -16.305) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1595 | erro do R95p % | 12.022% | 24.975% | +12.953 pontos (IC +10.482 a +16.264) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | r | 0.731 | 0.708 | -0.023 (IC -0.029 a -0.020) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | KGE | 0.583 | 0.614 | +0.031 (IC +0.020 a +0.036) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | NSE | 0.525 | 0.482 | -0.043 (IC -0.053 a -0.038) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | MAE | 1.960 mm/dia | 2.043 mm/dia | +0.082 mm/dia (IC +0.049 a +0.100) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | detecção ≥ 1 mm % | 92.669% | 90.700% | -1.969 pontos (IC -2.244 a -1.704) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | alarme falso ≥ 1 mm % | 50.227% | 50.298% | +0.071 pontos (IC -0.222 a +0.302) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | ETS ≥ 1 mm | 0.374 | 0.368 | -0.006 (IC -0.007 a -0.002) | 0.030 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | ETS ≥ 10 mm | 0.387 | 0.363 | -0.024 (IC -0.028 a -0.020) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | ETS ≥ 20 mm | 0.315 | 0.285 | -0.030 (IC -0.035 a -0.025) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Nordeste | 1596 | ETS ≥ 50 mm | 0.143 | 0.224 | +0.081 (IC +0.072 a +0.086) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | |viés| % | 4.657% | 4.706% | +0.050 pontos (IC -0.103 a +0.308) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 355 | erro do p99 % | 43.489% | 22.320% | -21.169 pontos (IC -22.880 a -20.506) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 355 | erro do Rx1day % | 36.502% | 14.100% | -22.402 pontos (IC -23.625 a -21.111) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 354 | erro do R95p % | 8.138% | 29.917% | +21.779 pontos (IC +18.701 a +25.168) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | r | 0.707 | 0.684 | -0.023 (IC -0.028 a -0.017) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | KGE | 0.565 | 0.624 | +0.059 (IC +0.048 a +0.064) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | NSE | 0.493 | 0.442 | -0.051 (IC -0.058 a -0.042) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | MAE | 3.245 mm/dia | 3.305 mm/dia | +0.060 mm/dia (IC +0.011 a +0.102) | 0.027 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | detecção ≥ 1 mm % | 95.044% | 93.914% | -1.130 pontos (IC -1.394 a -1.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | alarme falso ≥ 1 mm % | 44.041% | 43.267% | -0.775 pontos (IC -0.985 a -0.338) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | ETS ≥ 1 mm | 0.394 | 0.399 | +0.005 (IC +0.000 a +0.007) | 0.123 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | ETS ≥ 10 mm | 0.383 | 0.365 | -0.018 (IC -0.023 a -0.013) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | ETS ≥ 20 mm | 0.302 | 0.264 | -0.038 (IC -0.042 a -0.030) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Centro-Oeste | 356 | ETS ≥ 50 mm | 0.109 | 0.209 | +0.100 (IC +0.090 a +0.111) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | |viés| % | 3.837% | 3.992% | +0.155 pontos (IC +0.045 a +0.562) | 0.070 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | erro do p99 % | 30.729% | 19.076% | -11.652 pontos (IC -12.134 a -11.157) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | erro do Rx1day % | 26.499% | 14.289% | -12.210 pontos (IC -12.733 a -11.847) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | erro do R95p % | 5.986% | 13.309% | +7.322 pontos (IC +5.582 a +8.880) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | r | 0.802 | 0.787 | -0.015 (IC -0.017 a -0.012) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | KGE | 0.699 | 0.718 | +0.020 (IC +0.016 a +0.022) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | NSE | 0.638 | 0.614 | -0.024 (IC -0.029 a -0.019) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | MAE | 2.405 mm/dia | 2.482 mm/dia | +0.078 mm/dia (IC +0.060 a +0.101) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | detecção ≥ 1 mm % | 93.889% | 92.693% | -1.196 pontos (IC -1.335 a -1.022) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | alarme falso ≥ 1 mm % | 34.421% | 34.880% | +0.459 pontos (IC +0.094 a +0.664) | 0.090 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | ETS ≥ 1 mm | 0.499 | 0.490 | -0.009 (IC -0.011 a -0.006) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | ETS ≥ 10 mm | 0.500 | 0.486 | -0.015 (IC -0.019 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | ETS ≥ 20 mm | 0.425 | 0.403 | -0.022 (IC -0.025 a -0.019) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sudeste | 1475 | ETS ≥ 50 mm | 0.227 | 0.282 | +0.055 (IC +0.053 a +0.060) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | |viés| % | 3.638% | 3.953% | +0.315 pontos (IC +0.054 a +0.497) | 0.117 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | erro do p99 % | 25.192% | 12.903% | -12.289 pontos (IC -13.119 a -11.185) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | erro do Rx1day % | 19.245% | 8.325% | -10.919 pontos (IC -12.115 a -10.019) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | erro do R95p % | 9.242% | 24.566% | +15.325 pontos (IC +14.220 a +16.543) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | r | 0.845 | 0.828 | -0.017 (IC -0.022 a -0.014) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | KGE | 0.757 | 0.782 | +0.026 (IC +0.021 a +0.030) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | NSE | 0.712 | 0.676 | -0.036 (IC -0.044 a -0.029) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | MAE | 2.573 mm/dia | 2.689 mm/dia | +0.116 mm/dia (IC +0.088 a +0.138) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | detecção ≥ 1 mm % | 94.858% | 93.476% | -1.382 pontos (IC -1.549 a -1.210) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | alarme falso ≥ 1 mm % | 35.065% | 35.082% | +0.017 pontos (IC -0.199 a +0.280) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | ETS ≥ 1 mm | 0.495 | 0.489 | -0.006 (IC -0.009 a -0.003) | 0.016 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | ETS ≥ 10 mm | 0.552 | 0.533 | -0.019 (IC -0.025 a -0.016) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | ETS ≥ 20 mm | 0.503 | 0.475 | -0.028 (IC -0.032 a -0.025) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | região | Sul | 883 | ETS ≥ 50 mm | 0.351 | 0.391 | +0.040 (IC +0.028 a +0.052) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | |viés| % | 7.045% | 7.514% | +0.470 pontos (IC -0.020 a +0.830) | 0.390 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | erro do p99 % | 44.496% | 29.665% | -14.831 pontos (IC -15.655 a -13.989) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | erro do Rx1day % | 34.921% | 18.747% | -16.174 pontos (IC -16.972 a -15.214) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | erro do R95p % | 12.170% | 25.566% | +13.396 pontos (IC +9.860 a +17.534) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | r | 0.730 | 0.703 | -0.027 (IC -0.034 a -0.023) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | KGE | 0.581 | 0.607 | +0.026 (IC +0.014 a +0.032) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | NSE | 0.528 | 0.476 | -0.052 (IC -0.059 a -0.042) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | MAE | 1.685 mm/dia | 1.738 mm/dia | +0.052 mm/dia (IC +0.041 a +0.074) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | detecção ≥ 1 mm % | 92.138% | 89.980% | -2.157 pontos (IC -2.611 a -1.813) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | alarme falso ≥ 1 mm % | 52.967% | 53.098% | +0.130 pontos (IC -0.275 a +0.357) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | ETS ≥ 1 mm | 0.371 | 0.365 | -0.006 (IC -0.009 a -0.002) | 0.021 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | ETS ≥ 10 mm | 0.390 | 0.364 | -0.026 (IC -0.031 a -0.020) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | ETS ≥ 20 mm | 0.317 | 0.283 | -0.034 (IC -0.038 a -0.024) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | semiárido | 963 | ETS ≥ 50 mm | 0.139 | 0.212 | +0.072 (IC +0.065 a +0.080) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | |viés| % | 7.136% | 7.478% | +0.342 pontos (IC -0.071 a +0.903) | 0.504 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | erro do p99 % | 40.857% | 25.946% | -14.910 pontos (IC -16.266 a -12.627) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 377 | erro do Rx1day % | 33.404% | 17.663% | -15.741 pontos (IC -17.809 a -14.212) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 377 | erro do R95p % | 10.253% | 22.943% | +12.690 pontos (IC +8.342 a +17.395) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | r | 0.745 | 0.724 | -0.021 (IC -0.029 a -0.012) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | KGE | 0.611 | 0.628 | +0.017 (IC +0.011 a +0.033) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | NSE | 0.547 | 0.506 | -0.041 (IC -0.054 a -0.026) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | MAE | 2.155 mm/dia | 2.225 mm/dia | +0.070 mm/dia (IC +0.023 a +0.105) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | detecção ≥ 1 mm % | 93.551% | 91.885% | -1.666 pontos (IC -2.125 a -1.143) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | alarme falso ≥ 1 mm % | 46.365% | 46.376% | +0.011 pontos (IC -0.547 a +0.654) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | ETS ≥ 1 mm | 0.409 | 0.400 | -0.009 (IC -0.011 a +0.001) | 0.378 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | ETS ≥ 10 mm | 0.414 | 0.389 | -0.024 (IC -0.030 a -0.012) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | ETS ≥ 20 mm | 0.326 | 0.301 | -0.025 (IC -0.035 a -0.017) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido seco | 378 | ETS ≥ 50 mm | 0.137 | 0.224 | +0.088 (IC +0.069 a +0.095) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | |viés| % | 4.013% | 4.151% | +0.138 pontos (IC +0.037 a +0.391) | 0.144 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1821 | erro do p99 % | 33.781% | 19.856% | -13.925 pontos (IC -15.521 a -12.931) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1821 | erro do Rx1day % | 28.243% | 13.611% | -14.633 pontos (IC -16.341 a -13.634) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1820 | erro do R95p % | 6.870% | 17.738% | +10.868 pontos (IC +9.124 a +12.833) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | r | 0.777 | 0.758 | -0.018 (IC -0.022 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | KGE | 0.666 | 0.696 | +0.029 (IC +0.023 a +0.039) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | NSE | 0.597 | 0.563 | -0.034 (IC -0.044 a -0.030) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | MAE | 2.573 mm/dia | 2.662 mm/dia | +0.089 mm/dia (IC +0.058 a +0.106) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | detecção ≥ 1 mm % | 94.287% | 93.040% | -1.247 pontos (IC -1.349 a -1.146) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | alarme falso ≥ 1 mm % | 37.851% | 37.904% | +0.053 pontos (IC -0.237 a +0.459) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | ETS ≥ 1 mm | 0.464 | 0.456 | -0.009 (IC -0.012 a -0.001) | 0.040 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | ETS ≥ 10 mm | 0.461 | 0.442 | -0.019 (IC -0.022 a -0.015) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | ETS ≥ 20 mm | 0.390 | 0.360 | -0.031 (IC -0.034 a -0.023) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | subúmido úmido | 1822 | ETS ≥ 50 mm | 0.197 | 0.267 | +0.070 (IC +0.061 a +0.081) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | |viés| % | 4.362% | 4.592% | +0.230 pontos (IC +0.034 a +0.485) | 0.144 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | erro do p99 % | 29.081% | 16.290% | -12.791 pontos (IC -14.043 a -11.777) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | erro do Rx1day % | 23.914% | 11.447% | -12.467 pontos (IC -13.862 a -11.468) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | erro do R95p % | 9.281% | 20.764% | +11.484 pontos (IC +8.852 a +13.443) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | r | 0.805 | 0.787 | -0.017 (IC -0.020 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | KGE | 0.698 | 0.724 | +0.026 (IC +0.018 a +0.038) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | NSE | 0.640 | 0.607 | -0.033 (IC -0.040 a -0.022) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | MAE | 2.928 mm/dia | 3.045 mm/dia | +0.118 mm/dia (IC +0.071 a +0.157) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | detecção ≥ 1 mm % | 94.688% | 93.485% | -1.203 pontos (IC -1.323 a -1.036) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | alarme falso ≥ 1 mm % | 35.641% | 35.689% | +0.048 pontos (IC -0.372 a +0.257) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | ETS ≥ 1 mm | 0.463 | 0.457 | -0.006 (IC -0.010 a -0.001) | 0.112 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | ETS ≥ 10 mm | 0.490 | 0.474 | -0.015 (IC -0.021 a -0.011) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | ETS ≥ 20 mm | 0.436 | 0.412 | -0.024 (IC -0.029 a -0.017) | 0.011 | veto | veto |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | úmido | 1355 | ETS ≥ 50 mm | 0.276 | 0.327 | +0.051 (IC +0.041 a +0.067) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | |viés| % | 7.900% | 8.267% | +0.366 pontos (IC -0.601 a +1.073) | 1.000 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | erro do p99 % | 38.317% | 22.304% | -16.013 pontos (IC -18.197 a -11.264) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | erro do Rx1day % | 33.282% | 20.162% | -13.120 pontos (IC -18.331 a -8.939) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | erro do R95p % | 12.577% | 14.342% | +1.764 pontos (IC -1.206 a +5.464) | 0.267 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | r | 0.725 | 0.712 | -0.013 (IC -0.023 a +0.001) | 0.055 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | KGE | 0.577 | 0.631 | +0.054 (IC +0.026 a +0.082) | 0.011 | melhora | melhora |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | NSE | 0.513 | 0.488 | -0.026 (IC -0.044 a +0.005) | 0.124 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | MAE | 5.232 mm/dia | 5.232 mm/dia | -0.000 mm/dia (IC -0.212 a +0.221) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | detecção ≥ 1 mm % | 95.316% | 94.330% | -0.987 pontos (IC -1.448 a -0.751) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | alarme falso ≥ 1 mm % | 35.435% | 35.088% | -0.346 pontos (IC -0.956 a +0.408) | 1.000 | neutro | nao_inferior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | ETS ≥ 1 mm | 0.367 | 0.364 | -0.003 (IC -0.010 a +0.019) | 0.468 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | ETS ≥ 10 mm | 0.395 | 0.387 | -0.008 (IC -0.024 a -0.003) | 0.018 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | ETS ≥ 20 mm | 0.343 | 0.323 | -0.019 (IC -0.029 a -0.004) | 0.011 | neutro | neutro_pior |
| P2_quadro.csv | P2 | 1961–2025 | decide | clima | muito úmido | 164 | ETS ≥ 50 mm | 0.180 | 0.257 | +0.077 (IC +0.034 a +0.124) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | |viés| % | 6.389% | 7.598% | +1.210 pontos (IC -1.048 a +3.131) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | MAE | 70.691 mm/ano | 101.834 mm/ano | +31.143 mm/ano (IC +15.385 a +45.697) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | r | 0.556 | 0.375 | -0.181 (IC -0.302 a -0.080) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | KGE | 0.451 | -0.549 | -1.000 (IC -1.167 a -0.734) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | |viés| % | 17.756% | 14.474% | -3.282 pontos (IC -7.826 a +1.675) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | MAE | 239.937 mm/ano | 186.895 mm/ano | -53.042 mm/ano (IC -130.303 a +28.015) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | r | 0.457 | 0.649 | +0.191 (IC +0.032 a +0.283) | 0.024 | melhora | melhora |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | KGE | 0.277 | -0.128 | -0.406 (IC -0.693 a -0.072) | 0.021 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | |viés| % | 8.392% | 10.804% | +2.411 pontos (IC -2.457 a +6.143) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | MAE | 91.738 mm/ano | 120.310 mm/ano | +28.572 mm/ano (IC +11.420 a +52.933) | 0.035 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | r | 0.761 | 0.829 | +0.068 (IC -0.016 a +0.240) | 0.339 | neutro | nao_inferior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | KGE | 0.502 | 0.221 | -0.280 (IC -0.462 a -0.093) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | |viés| % | 2.775% | 3.401% | +0.626 pontos (IC -3.794 a +2.970) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | MAE | 41.470 mm/ano | 87.994 mm/ano | +46.524 mm/ano (IC +30.560 a +54.113) | 0.024 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | r | 0.563 | 0.437 | -0.126 (IC -0.252 a +0.013) | 0.264 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | KGE | 0.510 | -0.658 | -1.167 (IC -1.545 a -0.950) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | |viés| % | 4.668% | 7.921% | +3.253 pontos (IC -0.478 a +4.799) | 0.765 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | MAE | 54.641 mm/ano | 99.992 mm/ano | +45.351 mm/ano (IC +22.402 a +60.274) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | r | 0.557 | 0.278 | -0.279 (IC -0.483 a -0.065) | 0.042 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | KGE | 0.468 | -0.724 | -1.192 (IC -1.408 a -0.814) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | |viés| % | 7.475% | 7.719% | +0.244 pontos (IC -5.399 a +7.051) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | MAE | 76.358 mm/ano | 102.546 mm/ano | +26.189 mm/ano (IC -26.156 a +68.489) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | r | 0.468 | 0.180 | -0.288 (IC -0.628 a -0.111) | 0.020 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | KGE | 0.386 | -0.770 | -1.156 (IC -1.444 a -0.776) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | |viés| % | 12.458% | 5.310% | -7.148 pontos (IC -11.822 a +1.812) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | MAE | 99.794 mm/ano | 72.215 mm/ano | -27.579 mm/ano (IC -51.819 a +19.682) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | r | 0.785 | 0.761 | -0.024 (IC -0.363 a +0.108) | 0.899 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | KGE | 0.511 | 0.497 | -0.014 (IC -0.628 a +0.198) | 0.831 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | |viés| % | 8.392% | 6.506% | -1.886 pontos (IC -5.615 a +1.498) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | MAE | 79.583 mm/ano | 96.807 mm/ano | +17.225 mm/ano (IC -11.542 a +42.582) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | r | 0.579 | 0.632 | +0.053 (IC -0.075 a +0.267) | 0.718 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | KGE | 0.382 | 0.023 | -0.359 (IC -0.532 a -0.089) | 0.072 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | |viés| % | 4.652% | 6.965% | +2.313 pontos (IC -0.200 a +4.146) | 0.710 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | MAE | 54.342 mm/ano | 100.678 mm/ano | +46.336 mm/ano (IC +34.688 a +57.734) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | r | 0.577 | 0.377 | -0.199 (IC -0.356 a -0.080) | 0.020 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | KGE | 0.501 | -0.646 | -1.147 (IC -1.318 a -0.906) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | |viés| % | 8.845% | 8.977% | +0.133 pontos (IC -6.474 a +6.795) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | MAE | 90.769 mm/ano | 106.863 mm/ano | +16.094 mm/ano (IC -45.387 a +72.595) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | r | 0.480 | 0.257 | -0.223 (IC -0.473 a -0.078) | 0.054 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | KGE | 0.402 | -0.575 | -0.977 (IC -1.239 a -0.571) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | |viés| % | 27.730% | 29.485% | +1.755 pontos (IC +0.383 a +18.075) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | MAE | 426.371 mm/ano | 451.541 mm/ano | +25.170 mm/ano (IC +3.088 a +222.509) | 0.036 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | r | 0.328 | 0.459 | +0.131 (IC +0.039 a +0.392) | 0.070 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | KGE | 0.241 | -1.367 | -1.608 (IC -3.377 a -0.694) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | |viés| % | 5.399% | 6.278% | +0.879 pontos (IC -0.731 a +2.687) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | MAE | 57.201 mm/ano | 91.772 mm/ano | +34.572 mm/ano (IC +17.712 a +44.258) | 0.012 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | r | 0.623 | 0.385 | -0.238 (IC -0.330 a -0.178) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | KGE | 0.511 | -0.475 | -0.986 (IC -1.226 a -0.820) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | |viés| % | 13.963% | 11.132% | -2.830 pontos (IC -7.538 a +1.751) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | MAE | 183.913 mm/ano | 135.361 mm/ano | -48.552 mm/ano (IC -111.459 a +23.935) | 0.940 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | r | 0.553 | 0.391 | -0.162 (IC -0.341 a +0.219) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | KGE | 0.357 | -0.135 | -0.492 (IC -0.813 a -0.308) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | |viés| % | 5.603% | 8.040% | +2.437 pontos (IC -0.768 a +5.657) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | MAE | 65.701 mm/ano | 114.999 mm/ano | +49.298 mm/ano (IC +25.493 a +68.300) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | r | 0.713 | 0.567 | -0.146 (IC -0.252 a +0.009) | 0.244 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | KGE | 0.512 | 0.077 | -0.435 (IC -0.621 a -0.257) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | |viés| % | 3.661% | 4.381% | +0.721 pontos (IC -1.729 a +3.042) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | MAE | 38.057 mm/ano | 73.559 mm/ano | +35.502 mm/ano (IC +19.275 a +48.079) | 0.025 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | r | 0.851 | 0.349 | -0.503 (IC -0.660 a -0.371) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | KGE | 0.730 | -0.199 | -0.929 (IC -1.068 a -0.773) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | |viés| % | 4.647% | 6.190% | +1.543 pontos (IC -0.136 a +3.242) | 0.639 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | MAE | 52.262 mm/ano | 93.162 mm/ano | +40.901 mm/ano (IC +31.647 a +50.970) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | r | 0.583 | 0.360 | -0.224 (IC -0.352 a -0.147) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | KGE | 0.518 | -0.629 | -1.147 (IC -1.341 a -0.829) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | |viés| % | 7.450% | 5.750% | -1.700 pontos (IC -9.220 a +5.399) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | MAE | 72.528 mm/ano | 66.721 mm/ano | -5.808 mm/ano (IC -75.749 a +50.993) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | r | 0.544 | 0.332 | -0.212 (IC -0.432 a -0.056) | 0.030 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | KGE | 0.401 | -1.354 | -1.755 (IC -2.110 a -1.077) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | |viés| % | 3.669% | 2.052% | -1.617 pontos (IC -7.318 a +7.483) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | MAE | 51.075 mm/ano | 65.572 mm/ano | +14.497 mm/ano (IC -31.614 a +43.012) | 0.981 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | r | 0.810 | 0.628 | -0.182 (IC -0.384 a +0.101) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | KGE | 0.656 | 0.451 | -0.204 (IC -0.397 a +0.052) | 0.250 | aviso | aviso |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | |viés| % | 4.223% | 4.491% | +0.269 pontos (IC -1.405 a +3.854) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | MAE | 49.635 mm/ano | 83.301 mm/ano | +33.666 mm/ano (IC +20.855 a +52.060) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | r | 0.730 | 0.565 | -0.164 (IC -0.295 a -0.058) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | KGE | 0.593 | 0.198 | -0.395 (IC -0.563 a -0.165) | 0.018 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | |viés| % | 4.647% | 6.052% | +1.405 pontos (IC +0.033 a +2.727) | 0.450 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | MAE | 52.851 mm/ano | 92.651 mm/ano | +39.800 mm/ano (IC +30.321 a +48.187) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | r | 0.639 | 0.350 | -0.290 (IC -0.419 a -0.201) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | KGE | 0.551 | -0.489 | -1.040 (IC -1.273 a -0.836) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | |viés| % | 10.265% | 7.757% | -2.507 pontos (IC -8.917 a +5.172) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | MAE | 111.649 mm/ano | 94.906 mm/ano | -16.744 mm/ano (IC -72.644 a +53.733) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | r | 0.532 | 0.372 | -0.160 (IC -0.302 a -0.047) | 0.030 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | KGE | 0.378 | -0.903 | -1.280 (IC -1.784 a -0.832) | 0.011 | veto | veto |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | |viés| % | 24.165% | 30.229% | +6.064 pontos (IC +4.297 a +14.786) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | MAE | 375.829 mm/ano | 442.733 mm/ano | +66.904 mm/ano (IC +58.497 a +190.232) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | r | 0.103 | 0.055 | -0.048 (IC -0.317 a +0.319) | 1.000 | pequeno | pequeno |
| T4_quadro.csv | T4 GLEAM (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | KGE | -0.082 | -4.084 | -4.003 (IC -6.460 a -1.582) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | Brasil | Brasil | 512 | |viés| % | 15.940% | 17.742% | +1.801 pontos (IC -0.611 a +3.284) | 0.840 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | Brasil | Brasil | 512 | MAE | 166.643 mm/ano | 181.127 mm/ano | +14.484 mm/ano (IC -4.879 a +33.906) | 0.888 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | Brasil | Brasil | 512 | r | 0.361 | 0.248 | -0.112 (IC -0.251 a -0.014) | 0.217 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | Brasil | Brasil | 512 | KGE | 0.127 | -0.400 | -0.526 (IC -0.922 a -0.261) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Norte | 38 | |viés| % | 20.400% | 16.102% | -4.297 pontos (IC -11.176 a +1.429) | 0.840 | neutro | nao_inferior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Norte | 38 | MAE | 284.184 mm/ano | 225.244 mm/ano | -58.941 mm/ano (IC -149.254 a +30.786) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Norte | 38 | r | 0.070 | -0.051 | -0.121 (IC -0.341 a +0.144) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Norte | 38 | KGE | -0.218 | -0.488 | -0.270 (IC -0.948 a +0.222) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Nordeste | 84 | |viés| % | 22.436% | 19.179% | -3.257 pontos (IC -8.246 a +0.329) | 0.656 | neutro | nao_inferior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Nordeste | 84 | MAE | 232.798 mm/ano | 221.665 mm/ano | -11.133 mm/ano (IC -55.907 a +30.103) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Nordeste | 84 | r | 0.649 | 0.503 | -0.146 (IC -0.293 a -0.023) | 0.126 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Nordeste | 84 | KGE | 0.408 | -0.487 | -0.895 (IC -1.369 a -0.249) | 0.018 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Centro-Oeste | 59 | |viés| % | 18.564% | 20.468% | +1.904 pontos (IC -3.894 a +7.710) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Centro-Oeste | 59 | MAE | 151.616 mm/ano | 174.825 mm/ano | +23.209 mm/ano (IC -32.378 a +60.069) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Centro-Oeste | 59 | r | 0.441 | 0.125 | -0.317 (IC -0.534 a -0.056) | 0.152 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Centro-Oeste | 59 | KGE | 0.072 | -0.004 | -0.076 (IC -0.292 a +0.160) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sudeste | 193 | |viés| % | 13.777% | 17.368% | +3.591 pontos (IC +1.223 a +4.999) | 0.060 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sudeste | 193 | MAE | 136.387 mm/ano | 173.874 mm/ano | +37.487 mm/ano (IC +16.025 a +53.576) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sudeste | 193 | r | 0.310 | 0.302 | -0.008 (IC -0.156 a +0.169) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sudeste | 193 | KGE | 0.189 | -0.588 | -0.777 (IC -1.183 a -0.372) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sul | 138 | |viés| % | 14.680% | 16.274% | +1.594 pontos (IC -2.817 a +6.507) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sul | 138 | MAE | 156.592 mm/ano | 159.507 mm/ano | +2.915 mm/ano (IC -34.397 a +53.363) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sul | 138 | r | 0.299 | 0.084 | -0.215 (IC -0.402 a +0.029) | 0.510 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | região | Sul | 138 | KGE | 0.054 | -0.401 | -0.455 (IC -2.062 a -0.075) | 0.080 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | semiárido | 15 | |viés| % | 15.551% | 17.666% | +2.115 pontos (IC -2.028 a +9.721) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | semiárido | 15 | MAE | 114.561 mm/ano | 161.213 mm/ano | +46.652 mm/ano (IC -8.700 a +102.540) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | semiárido | 15 | r | 0.621 | 0.629 | +0.008 (IC -0.028 a +0.141) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | semiárido | 15 | KGE | 0.481 | 0.460 | -0.021 (IC -0.787 a +0.215) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido seco | 50 | |viés| % | 17.940% | 18.210% | +0.270 pontos (IC -5.006 a +3.184) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido seco | 50 | MAE | 148.807 mm/ano | 161.481 mm/ano | +12.674 mm/ano (IC -24.154 a +41.880) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido seco | 50 | r | 0.473 | 0.534 | +0.061 (IC -0.114 a +0.165) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido seco | 50 | KGE | 0.360 | 0.025 | -0.334 (IC -0.897 a -0.057) | 0.080 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido úmido | 273 | |viés| % | 15.453% | 17.737% | +2.284 pontos (IC +0.156 a +4.259) | 0.396 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido úmido | 273 | MAE | 154.388 mm/ano | 176.791 mm/ano | +22.403 mm/ano (IC +7.006 a +42.057) | 0.081 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido úmido | 273 | r | 0.356 | 0.279 | -0.077 (IC -0.212 a +0.056) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | subúmido úmido | 273 | KGE | 0.121 | -0.384 | -0.504 (IC -0.939 a -0.215) | 0.014 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | úmido | 166 | |viés| % | 16.829% | 16.859% | +0.030 pontos (IC -5.885 a +3.585) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | úmido | 166 | MAE | 181.846 mm/ano | 183.110 mm/ano | +1.264 mm/ano (IC -72.796 a +44.679) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | úmido | 166 | r | 0.305 | 0.065 | -0.240 (IC -0.400 a -0.068) | 0.020 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | úmido | 166 | KGE | 0.065 | -0.874 | -0.938 (IC -1.961 a -0.190) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | muito úmido | 8 | |viés| % | 16.273% | 25.168% | +8.896 pontos (IC +5.230 a +19.094) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | muito úmido | 8 | MAE | 229.098 mm/ano | 334.516 mm/ano | +105.419 mm/ano (IC +70.648 a +265.732) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | muito úmido | 8 | r | 0.223 | -0.318 | -0.541 (IC -1.042 a -0.307) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MOD16 | 2001–2018 | decide | clima | muito úmido | 8 | KGE | -0.022 | -1.061 | -1.039 (IC -2.604 a -0.880) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | |viés| % | 6.648% | 9.755% | +3.107 pontos (IC +0.356 a +4.741) | 0.243 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | MAE | 84.090 mm/ano | 107.854 mm/ano | +23.765 mm/ano (IC +5.134 a +39.686) | 0.090 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | r | -0.162 | 0.667 | +0.829 (IC +0.597 a +0.922) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | Brasil | Brasil | 512 | KGE | -0.255 | -0.010 | +0.245 (IC -0.044 a +0.470) | 0.686 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | |viés| % | 8.248% | 8.777% | +0.529 pontos (IC -7.325 a +4.451) | 0.982 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | MAE | 98.257 mm/ano | 109.795 mm/ano | +11.538 mm/ano (IC -77.176 a +51.048) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | r | 0.372 | 0.685 | +0.313 (IC -0.109 a +0.430) | 0.352 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Norte | 38 | KGE | 0.171 | -0.050 | -0.221 (IC -0.692 a -0.003) | 0.400 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | |viés| % | 16.254% | 11.652% | -4.602 pontos (IC -8.922 a +0.472) | 0.497 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | MAE | 171.849 mm/ano | 149.977 mm/ano | -21.873 mm/ano (IC -66.320 a +29.004) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | r | 0.695 | 0.832 | +0.138 (IC -0.080 a +0.402) | 0.394 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Nordeste | 84 | KGE | 0.357 | 0.129 | -0.228 (IC -0.714 a +0.156) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | |viés| % | 7.823% | 4.708% | -3.115 pontos (IC -4.670 a -1.020) | 0.044 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | MAE | 80.408 mm/ano | 80.858 mm/ano | +0.450 mm/ano (IC -15.827 a +9.465) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | r | 0.329 | 0.786 | +0.457 (IC +0.327 a +0.595) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Centro-Oeste | 59 | KGE | 0.277 | -0.234 | -0.511 (IC -0.641 a -0.316) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | |viés| % | 5.949% | 10.686% | +4.737 pontos (IC +1.405 a +6.871) | 0.050 | veto | veto |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | MAE | 70.213 mm/ano | 107.461 mm/ano | +37.248 mm/ano (IC +12.686 a +57.634) | 0.033 | veto | veto |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | r | -0.198 | 0.688 | +0.887 (IC +0.746 a +0.990) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sudeste | 193 | KGE | -0.304 | -0.354 | -0.049 (IC -0.877 a +0.410) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | |viés| % | 4.871% | 9.313% | +4.442 pontos (IC -1.411 a +9.829) | 0.876 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | MAE | 80.532 mm/ano | 96.600 mm/ano | +16.067 mm/ano (IC -9.187 a +61.895) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | r | -0.490 | 0.460 | +0.950 (IC +0.802 a +1.106) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | região | Sul | 138 | KGE | -0.553 | 0.237 | +0.791 (IC +0.596 a +0.957) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | |viés| % | 12.006% | 15.479% | +3.473 pontos (IC +0.113 a +10.565) | 0.248 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | MAE | 123.336 mm/ano | 147.011 mm/ano | +23.675 mm/ano (IC -25.269 a +94.298) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | r | 0.322 | 0.901 | +0.580 (IC +0.010 a +0.822) | 0.069 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | semiárido | 15 | KGE | 0.185 | 0.386 | +0.202 (IC -0.611 a +0.677) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | |viés| % | 10.076% | 11.401% | +1.324 pontos (IC -1.614 a +4.716) | 0.876 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | MAE | 104.055 mm/ano | 121.072 mm/ano | +17.017 mm/ano (IC -19.772 a +44.914) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | r | 0.197 | 0.856 | +0.659 (IC +0.265 a +1.045) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido seco | 50 | KGE | 0.016 | 0.301 | +0.285 (IC -0.111 a +0.581) | 0.686 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | |viés| % | 6.633% | 9.389% | +2.756 pontos (IC -0.789 a +4.527) | 0.775 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | MAE | 76.181 mm/ano | 102.120 mm/ano | +25.938 mm/ano (IC +6.589 a +46.828) | 0.099 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | r | 0.008 | 0.703 | +0.695 (IC +0.440 a +0.858) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | subúmido úmido | 273 | KGE | -0.050 | -0.234 | -0.184 (IC -0.429 a +0.025) | 0.686 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | |viés| % | 5.756% | 8.497% | +2.741 pontos (IC -1.505 a +7.889) | 0.876 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | MAE | 85.383 mm/ano | 108.581 mm/ano | +23.198 mm/ano (IC -7.462 a +54.706) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | r | -0.436 | 0.468 | +0.904 (IC +0.723 a +1.052) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | úmido | 166 | KGE | -0.495 | 0.174 | +0.669 (IC +0.270 a +0.832) | 0.027 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | |viés| % | 8.315% | 13.253% | +4.938 pontos (IC -14.333 a +18.072) | 0.774 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | MAE | 101.201 mm/ano | 156.614 mm/ano | +55.413 mm/ano (IC -82.986 a +160.700) | 1.000 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | r | -0.503 | 0.226 | +0.730 (IC +0.288 a +1.292) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 1981–2000 | decide | clima | muito úmido | 8 | KGE | -0.552 | -1.173 | -0.621 (IC -9.716 a +0.729) | 1.000 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | |viés| % | 7.860% | 7.564% | -0.296 pontos (IC -2.378 a +2.195) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | MAE | 83.006 mm/ano | 89.505 mm/ano | +6.498 mm/ano (IC -9.684 a +20.241) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | r | 0.078 | 0.633 | +0.556 (IC +0.330 a +0.722) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | Brasil | Brasil | 512 | KGE | -0.041 | -0.112 | -0.071 (IC -0.310 a +0.128) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | |viés| % | 6.775% | 10.286% | +3.511 pontos (IC -1.541 a +8.455) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | MAE | 87.481 mm/ano | 131.100 mm/ano | +43.619 mm/ano (IC -14.066 a +88.724) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | r | 0.203 | 0.556 | +0.353 (IC +0.022 a +0.521) | 0.099 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Norte | 38 | KGE | 0.081 | -0.604 | -0.685 (IC -1.317 a -0.044) | 0.175 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | |viés| % | 16.056% | 12.903% | -3.153 pontos (IC -7.162 a +1.980) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | MAE | 164.123 mm/ano | 167.503 mm/ano | +3.381 mm/ano (IC -58.233 a +51.827) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | r | 0.651 | 0.541 | -0.110 (IC -0.258 a +0.255) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Nordeste | 84 | KGE | 0.366 | -0.090 | -0.455 (IC -0.835 a -0.128) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | |viés| % | 8.242% | 4.762% | -3.480 pontos (IC -6.006 a -1.571) | 0.022 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | MAE | 82.759 mm/ano | 70.408 mm/ano | -12.351 mm/ano (IC -29.806 a +2.650) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | r | 0.609 | 0.467 | -0.142 (IC -0.219 a -0.024) | 0.084 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Centro-Oeste | 59 | KGE | 0.476 | -0.178 | -0.654 (IC -0.941 a -0.474) | 0.011 | veto | veto |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | |viés| % | 5.787% | 6.993% | +1.205 pontos (IC -1.655 a +3.185) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | MAE | 72.537 mm/ano | 82.538 mm/ano | +10.001 mm/ano (IC -5.801 a +25.698) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | r | -0.061 | 0.760 | +0.820 (IC +0.666 a +0.965) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sudeste | 193 | KGE | -0.107 | -0.473 | -0.366 (IC -0.795 a +0.201) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | |viés| % | 6.660% | 6.971% | +0.311 pontos (IC -5.751 a +6.254) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | MAE | 82.697 mm/ano | 82.274 mm/ano | -0.423 mm/ano (IC -36.463 a +40.395) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | r | -0.282 | 0.442 | +0.724 (IC +0.403 a +1.043) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | região | Sul | 138 | KGE | -0.376 | 0.142 | +0.518 (IC +0.330 a +0.626) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | |viés| % | 11.385% | 10.744% | -0.641 pontos (IC -2.340 a +9.237) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | MAE | 96.738 mm/ano | 86.116 mm/ano | -10.622 mm/ano (IC -17.620 a +87.617) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | r | 0.709 | 0.777 | +0.068 (IC -0.082 a +0.094) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | semiárido | 15 | KGE | 0.498 | 0.512 | +0.014 (IC -0.464 a +0.106) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | |viés| % | 9.916% | 9.464% | -0.452 pontos (IC -5.106 a +2.073) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | MAE | 95.518 mm/ano | 102.656 mm/ano | +7.139 mm/ano (IC -35.055 a +21.477) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | r | 0.383 | 0.688 | +0.305 (IC +0.070 a +0.639) | 0.015 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido seco | 50 | KGE | 0.284 | 0.288 | +0.004 (IC -0.375 a +0.250) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | |viés| % | 7.081% | 6.993% | -0.089 pontos (IC -2.362 a +1.891) | 1.000 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | MAE | 77.906 mm/ano | 84.542 mm/ano | +6.636 mm/ano (IC -9.112 a +19.506) | 1.000 | aviso | aviso |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | r | 0.128 | 0.674 | +0.546 (IC +0.276 a +0.708) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | subúmido úmido | 273 | KGE | 0.033 | -0.414 | -0.447 (IC -0.708 a -0.137) | 0.024 | veto | veto |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | |viés| % | 7.545% | 7.315% | -0.230 pontos (IC -4.791 a +5.441) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | MAE | 91.047 mm/ano | 93.906 mm/ano | +2.859 mm/ano (IC -29.427 a +38.918) | 1.000 | neutro | neutro_pior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | r | -0.226 | 0.479 | +0.705 (IC +0.317 a +0.988) | 0.011 | melhora | melhora |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | úmido | 166 | KGE | -0.327 | 0.067 | +0.394 (IC +0.044 a +0.521) | 0.222 | neutro | nao_inferior |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | |viés| % | 6.264% | 14.884% | +8.620 pontos (IC -6.824 a +13.701) | 0.810 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | MAE | 75.891 mm/ano | 160.114 mm/ano | +84.223 mm/ano (IC -55.707 a +136.213) | 0.891 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | r | -0.527 | 0.281 | +0.808 (IC +0.456 a +1.313) | 0.011 | pequeno | pequeno |
| T4_quadro.csv | T4 MGB (CAMELS-BR) | 2001–2018 | decide | clima | muito úmido | 8 | KGE | -0.585 | -3.490 | -2.905 (IC -16.257 a +0.200) | 0.295 | pequeno | pequeno |
| T5_quadro.csv | T5a | 1981–2000 | decide | Brasil | Brasil | 512 | |viés| % | 22.601% | 16.905% | -5.696 pontos (IC -7.834 a -2.703) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 1981–2000 | decide | Brasil | Brasil | 512 | MAE | 180.382 mm/ano | 147.010 mm/ano | -33.371 mm/ano (IC -51.084 a -13.145) | 0.018 | melhora | melhora |
| T5_quadro.csv | T5a | 1981–2000 | decide | Brasil | Brasil | 512 | r | 0.566 | 0.011 | -0.555 (IC -0.638 a -0.433) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | Brasil | Brasil | 512 | KGE | 0.395 | -0.961 | -1.356 (IC -1.532 a -1.208) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Norte | 38 | |viés| % | 14.297% | 17.136% | +2.838 pontos (IC -2.546 a +10.438) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Norte | 38 | MAE | 137.604 mm/ano | 188.491 mm/ano | +50.888 mm/ano (IC -20.308 a +123.364) | 0.755 | aviso | aviso |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Norte | 38 | r | 0.277 | 0.249 | -0.028 (IC -0.280 a +0.089) | 1.000 | aviso | aviso |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Norte | 38 | KGE | 0.123 | -0.574 | -0.698 (IC -1.693 a -0.300) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Nordeste | 84 | |viés| % | 13.900% | 20.520% | +6.620 pontos (IC -0.931 a +15.232) | 0.630 | aviso | aviso |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Nordeste | 84 | MAE | 110.780 mm/ano | 188.693 mm/ano | +77.912 mm/ano (IC +18.881 a +126.059) | 0.072 | aviso | aviso |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Nordeste | 84 | r | 0.634 | 0.633 | -0.002 (IC -0.113 a +0.097) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Nordeste | 84 | KGE | 0.366 | -1.122 | -1.488 (IC -2.012 a -1.182) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Centro-Oeste | 59 | |viés| % | 20.673% | 18.891% | -1.782 pontos (IC -7.458 a +3.412) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Centro-Oeste | 59 | MAE | 177.870 mm/ano | 158.486 mm/ano | -19.383 mm/ano (IC -56.421 a +29.580) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Centro-Oeste | 59 | r | 0.543 | 0.116 | -0.427 (IC -0.499 a -0.283) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Centro-Oeste | 59 | KGE | 0.418 | -1.164 | -1.582 (IC -2.050 a -1.371) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sudeste | 193 | |viés| % | 24.765% | 16.616% | -8.149 pontos (IC -11.554 a -4.707) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sudeste | 193 | MAE | 188.343 mm/ano | 135.903 mm/ano | -52.441 mm/ano (IC -76.052 a -30.486) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sudeste | 193 | r | 0.598 | -0.066 | -0.665 (IC -0.740 a -0.520) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sudeste | 193 | KGE | 0.435 | -1.080 | -1.515 (IC -1.814 a -1.391) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sul | 138 | |viés| % | 27.242% | 16.042% | -11.200 pontos (IC -13.916 a -7.916) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sul | 138 | MAE | 213.035 mm/ano | 138.768 mm/ano | -74.268 mm/ano (IC -111.855 a -40.361) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sul | 138 | r | 0.573 | -0.089 | -0.662 (IC -0.734 a -0.537) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | região | Sul | 138 | KGE | 0.380 | -0.505 | -0.885 (IC -1.301 a -0.697) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | semiárido | 15 | |viés| % | 20.732% | 14.385% | -6.347 pontos (IC -13.949 a -2.776) | 0.105 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | semiárido | 15 | MAE | 151.991 mm/ano | 126.329 mm/ano | -25.662 mm/ano (IC -49.408 a +18.553) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | semiárido | 15 | r | 0.695 | 0.445 | -0.251 (IC -0.432 a +0.001) | 0.224 | aviso | aviso |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | semiárido | 15 | KGE | 0.449 | -1.126 | -1.575 (IC -1.944 a -1.353) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido seco | 50 | |viés| % | 23.025% | 20.874% | -2.151 pontos (IC -6.350 a +2.260) | 1.000 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido seco | 50 | MAE | 166.130 mm/ano | 159.287 mm/ano | -6.843 mm/ano (IC -37.589 a +32.586) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido seco | 50 | r | 0.524 | 0.440 | -0.084 (IC -0.336 a +0.073) | 1.000 | aviso | aviso |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido seco | 50 | KGE | 0.314 | -1.396 | -1.710 (IC -2.218 a -1.370) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido úmido | 273 | |viés| % | 22.886% | 17.222% | -5.664 pontos (IC -8.771 a -1.022) | 0.105 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido úmido | 273 | MAE | 180.312 mm/ano | 150.296 mm/ano | -30.016 mm/ano (IC -54.344 a +0.799) | 0.342 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido úmido | 273 | r | 0.566 | -0.018 | -0.584 (IC -0.673 a -0.433) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | subúmido úmido | 273 | KGE | 0.417 | -1.135 | -1.553 (IC -1.810 a -1.396) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | úmido | 166 | |viés| % | 22.766% | 15.119% | -7.647 pontos (IC -11.317 a -3.198) | 0.088 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | úmido | 166 | MAE | 188.438 mm/ano | 142.191 mm/ano | -46.247 mm/ano (IC -90.621 a -10.377) | 0.119 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | úmido | 166 | r | 0.553 | -0.041 | -0.594 (IC -0.687 a -0.441) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | úmido | 166 | KGE | 0.370 | -0.509 | -0.878 (IC -1.172 a -0.692) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | muito úmido | 8 | |viés| % | 17.749% | 20.459% | +2.709 pontos (IC -14.817 a +10.445) | 1.000 | pequeno | pequeno |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | muito úmido | 8 | MAE | 218.747 mm/ano | 281.615 mm/ano | +62.869 mm/ano (IC -84.298 a +154.529) | 1.000 | pequeno | pequeno |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | muito úmido | 8 | r | 0.291 | -0.010 | -0.301 (IC -0.684 a -0.191) | 0.011 | pequeno | pequeno |
| T5_quadro.csv | T5a | 1981–2000 | decide | clima | muito úmido | 8 | KGE | 0.262 | -1.347 | -1.609 (IC -3.190 a -0.542) | 0.011 | pequeno | pequeno |
| T5_quadro.csv | T5a | 2001–2018 | decide | Brasil | Brasil | 512 | |viés| % | 15.723% | 12.852% | -2.871 pontos (IC -5.399 a -0.106) | 0.344 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 2001–2018 | decide | Brasil | Brasil | 512 | MAE | 129.293 mm/ano | 121.698 mm/ano | -7.595 mm/ano (IC -31.463 a +9.759) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | Brasil | Brasil | 512 | r | 0.198 | 0.120 | -0.078 (IC -0.172 a +0.009) | 0.720 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | Brasil | Brasil | 512 | KGE | 0.083 | -0.772 | -0.855 (IC -1.041 a -0.670) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Norte | 38 | |viés| % | 8.444% | 14.177% | +5.732 pontos (IC -1.772 a +12.298) | 0.847 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Norte | 38 | MAE | 77.061 mm/ano | 155.098 mm/ano | +78.037 mm/ano (IC -29.481 a +120.780) | 0.804 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Norte | 38 | r | 0.261 | 0.214 | -0.047 (IC -0.262 a +0.208) | 1.000 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Norte | 38 | KGE | 0.149 | -0.316 | -0.465 (IC -1.018 a -0.077) | 0.048 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Nordeste | 84 | |viés| % | 8.898% | 11.211% | +2.313 pontos (IC -2.858 a +9.748) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Nordeste | 84 | MAE | 79.839 mm/ano | 127.807 mm/ano | +47.968 mm/ano (IC +18.826 a +85.762) | 0.020 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Nordeste | 84 | r | 0.516 | 0.458 | -0.058 (IC -0.214 a +0.019) | 0.798 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Nordeste | 84 | KGE | 0.253 | -0.834 | -1.087 (IC -1.273 a -0.813) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Centro-Oeste | 59 | |viés| % | 8.142% | 10.700% | +2.558 pontos (IC -2.367 a +5.279) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Centro-Oeste | 59 | MAE | 72.588 mm/ano | 105.519 mm/ano | +32.931 mm/ano (IC -7.913 a +56.355) | 0.804 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Centro-Oeste | 59 | r | 0.263 | 0.085 | -0.179 (IC -0.346 a +0.040) | 0.798 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Centro-Oeste | 59 | KGE | 0.204 | -0.734 | -0.939 (IC -1.092 a -0.670) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sudeste | 193 | |viés| % | 17.174% | 12.399% | -4.775 pontos (IC -7.916 a -1.624) | 0.063 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sudeste | 193 | MAE | 135.838 mm/ano | 117.064 mm/ano | -18.773 mm/ano (IC -43.044 a +3.909) | 0.560 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sudeste | 193 | r | 0.143 | 0.156 | +0.014 (IC -0.072 a +0.125) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sudeste | 193 | KGE | 0.041 | -1.168 | -1.209 (IC -1.521 a -0.860) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sul | 138 | |viés| % | 27.771% | 16.172% | -11.599 pontos (IC -16.230 a -7.133) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sul | 138 | MAE | 228.516 mm/ano | 139.184 mm/ano | -89.332 mm/ano (IC -125.234 a -44.927) | 0.011 | melhora | melhora |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sul | 138 | r | 0.121 | -0.139 | -0.260 (IC -0.443 a -0.068) | 0.044 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | região | Sul | 138 | KGE | 0.014 | -0.431 | -0.445 (IC -0.917 a -0.092) | 0.030 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | semiárido | 15 | |viés| % | 8.150% | 5.516% | -2.634 pontos (IC -5.554 a +2.983) | 1.000 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | semiárido | 15 | MAE | 71.615 mm/ano | 70.785 mm/ano | -0.830 mm/ano (IC -12.702 a +34.022) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | semiárido | 15 | r | 0.664 | 0.426 | -0.238 (IC -0.459 a +0.044) | 0.594 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | semiárido | 15 | KGE | 0.245 | -0.546 | -0.791 (IC -1.277 a -0.168) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido seco | 50 | |viés| % | 11.619% | 11.360% | -0.258 pontos (IC -4.337 a +3.385) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido seco | 50 | MAE | 93.687 mm/ano | 113.561 mm/ano | +19.874 mm/ano (IC +1.849 a +30.115) | 0.360 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido seco | 50 | r | 0.499 | 0.476 | -0.023 (IC -0.190 a +0.116) | 1.000 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido seco | 50 | KGE | 0.270 | -0.786 | -1.056 (IC -1.356 a -0.817) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido úmido | 273 | |viés| % | 14.442% | 12.191% | -2.251 pontos (IC -5.062 a +2.160) | 1.000 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido úmido | 273 | MAE | 123.053 mm/ano | 119.460 mm/ano | -3.593 mm/ano (IC -22.473 a +28.602) | 1.000 | neutro | neutro_pior |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido úmido | 273 | r | 0.162 | 0.122 | -0.040 (IC -0.120 a +0.045) | 1.000 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | subúmido úmido | 273 | KGE | 0.085 | -0.982 | -1.067 (IC -1.290 a -0.870) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | úmido | 166 | |viés| % | 22.249% | 14.466% | -7.783 pontos (IC -13.606 a -3.379) | 0.030 | melhora | melhora |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | úmido | 166 | MAE | 185.109 mm/ano | 137.283 mm/ano | -47.826 mm/ano (IC -100.541 a -16.996) | 0.081 | neutro | nao_inferior |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | úmido | 166 | r | 0.179 | -0.060 | -0.239 (IC -0.415 a -0.061) | 0.110 | aviso | aviso |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | úmido | 166 | KGE | 0.028 | -0.431 | -0.459 (IC -0.860 a -0.172) | 0.011 | veto | veto |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | muito úmido | 8 | |viés| % | 17.183% | 22.742% | +5.558 pontos (IC -12.862 a +13.105) | 1.000 | pequeno | pequeno |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | muito úmido | 8 | MAE | 207.066 mm/ano | 325.617 mm/ano | +118.551 mm/ano (IC -93.455 a +211.895) | 1.000 | pequeno | pequeno |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | muito úmido | 8 | r | 0.021 | 0.266 | +0.245 (IC -0.625 a +0.414) | 1.000 | pequeno | pequeno |
| T5_quadro.csv | T5a | 2001–2018 | decide | clima | muito úmido | 8 | KGE | -0.265 | -0.046 | +0.219 (IC -2.027 a +0.339) | 0.565 | pequeno | pequeno |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | Brasil | Brasil | 897 | r | 0.844 | 0.233 | -0.611 (IC -0.675 a -0.527) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | região | Norte | 73 | r | 0.757 | 0.182 | -0.575 (IC -0.774 a -0.410) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | região | Nordeste | 192 | r | 0.766 | 0.240 | -0.526 (IC -0.628 a -0.415) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | região | Centro-Oeste | 84 | r | 0.677 | 0.461 | -0.216 (IC -0.266 a -0.145) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | região | Sudeste | 341 | r | 0.861 | 0.283 | -0.577 (IC -0.657 a -0.477) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | região | Sul | 207 | r | 0.926 | 0.001 | -0.925 (IC -1.001 a -0.843) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | clima | semiárido | 80 | r | 0.828 | 0.312 | -0.516 (IC -0.605 a -0.434) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | clima | subúmido seco | 86 | r | 0.826 | 0.298 | -0.528 (IC -0.711 a -0.407) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | clima | subúmido úmido | 437 | r | 0.805 | 0.301 | -0.505 (IC -0.593 a -0.394) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | clima | úmido | 277 | r | 0.902 | 0.022 | -0.880 (IC -0.963 a -0.772) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 1980–2000 | só leitura | clima | muito úmido | 17 | r | 0.910 | 0.317 | -0.593 (IC -0.776 a -0.480) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | Brasil | Brasil | 897 | r | 0.855 | 0.208 | -0.647 (IC -0.704 a -0.598) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | região | Norte | 73 | r | 0.763 | 0.111 | -0.652 (IC -0.843 a -0.479) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | região | Nordeste | 192 | r | 0.832 | 0.111 | -0.721 (IC -0.775 a -0.639) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | região | Centro-Oeste | 84 | r | 0.744 | 0.351 | -0.393 (IC -0.453 a -0.307) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | região | Sudeste | 341 | r | 0.866 | 0.271 | -0.595 (IC -0.646 a -0.541) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | região | Sul | 207 | r | 0.897 | 0.091 | -0.806 (IC -0.856 a -0.748) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | clima | semiárido | 80 | r | 0.882 | 0.232 | -0.650 (IC -0.735 a -0.549) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | clima | subúmido seco | 86 | r | 0.866 | 0.231 | -0.635 (IC -0.781 a -0.533) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | clima | subúmido úmido | 437 | r | 0.845 | 0.265 | -0.580 (IC -0.630 a -0.513) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | clima | úmido | 277 | r | 0.871 | 0.083 | -0.787 (IC -0.846 a -0.733) | 0.011 | veto | veto |
| T5_quadro.csv | T5b r: Et → Eb | 2001–2025 | só leitura | clima | muito úmido | 17 | r | 0.800 | 0.282 | -0.518 (IC -0.784 a -0.483) | 0.011 | veto | veto |
| U_quadro.csv | U2 | 2015–2023 | decide | Brasil | Brasil | 7836 | |viés| (unidade) | 0.058 m³/m³ | 0.052 m³/m³ | -0.006 m³/m³ (IC -0.011 a -0.001) | 0.140 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | Brasil | Brasil | 7836 | ubRMSE | 0.059 m³/m³ | 0.056 m³/m³ | -0.004 m³/m³ (IC -0.005 a -0.002) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | Brasil | Brasil | 7835 | r | 0.680 | 0.677 | -0.004 (IC -0.021 a +0.015) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | Brasil | Brasil | 7836 | RMSE | 0.093 m³/m³ | 0.088 m³/m³ | -0.005 m³/m³ (IC -0.009 a +0.000) | 0.312 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | Brasil | Brasil | 7836 | r das anomalias | 0.537 | 0.533 | -0.004 (IC -0.008 a +0.000) | 0.525 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Norte | 3484 | |viés| (unidade) | 0.095 m³/m³ | 0.073 m³/m³ | -0.022 m³/m³ (IC -0.033 a -0.012) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Norte | 3484 | ubRMSE | 0.076 m³/m³ | 0.073 m³/m³ | -0.003 m³/m³ (IC -0.006 a -0.001) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Norte | 3483 | r | 0.498 | 0.399 | -0.099 (IC -0.127 a -0.075) | 0.011 | veto | veto |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Norte | 3484 | RMSE | 0.129 m³/m³ | 0.109 m³/m³ | -0.020 m³/m³ (IC -0.029 a -0.013) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Norte | 3484 | r das anomalias | 0.258 | 0.238 | -0.021 (IC -0.028 a -0.009) | 0.011 | veto | veto |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Nordeste | 1401 | |viés| (unidade) | 0.026 m³/m³ | 0.029 m³/m³ | +0.003 m³/m³ (IC +0.000 a +0.005) | 0.140 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Nordeste | 1401 | ubRMSE | 0.043 m³/m³ | 0.042 m³/m³ | -0.001 m³/m³ (IC -0.002 a -0.000) | 0.215 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Nordeste | 1401 | r | 0.785 | 0.798 | +0.013 (IC +0.003 a +0.022) | 0.105 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Nordeste | 1401 | RMSE | 0.052 m³/m³ | 0.053 m³/m³ | +0.001 m³/m³ (IC -0.000 a +0.002) | 0.771 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Nordeste | 1401 | r das anomalias | 0.676 | 0.677 | +0.001 (IC -0.001 a +0.002) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Centro-Oeste | 1487 | |viés| (unidade) | 0.056 m³/m³ | 0.058 m³/m³ | +0.002 m³/m³ (IC -0.003 a +0.006) | 0.864 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Centro-Oeste | 1487 | ubRMSE | 0.055 m³/m³ | 0.048 m³/m³ | -0.007 m³/m³ (IC -0.009 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Centro-Oeste | 1487 | r | 0.713 | 0.731 | +0.018 (IC -0.005 a +0.047) | 0.645 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Centro-Oeste | 1487 | RMSE | 0.084 m³/m³ | 0.084 m³/m³ | +0.000 m³/m³ (IC -0.003 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Centro-Oeste | 1487 | r das anomalias | 0.607 | 0.604 | -0.003 (IC -0.006 a +0.002) | 0.590 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sudeste | 908 | |viés| (unidade) | 0.037 m³/m³ | 0.038 m³/m³ | +0.001 m³/m³ (IC -0.002 a +0.004) | 0.864 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sudeste | 908 | ubRMSE | 0.049 m³/m³ | 0.042 m³/m³ | -0.007 m³/m³ (IC -0.010 a -0.005) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sudeste | 908 | r | 0.649 | 0.734 | +0.085 (IC +0.031 a +0.124) | 0.018 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sudeste | 908 | RMSE | 0.062 m³/m³ | 0.058 m³/m³ | -0.005 m³/m³ (IC -0.008 a -0.002) | 0.016 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sudeste | 908 | r das anomalias | 0.717 | 0.715 | -0.003 (IC -0.007 a +0.000) | 0.525 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sul | 556 | |viés| (unidade) | 0.051 m³/m³ | 0.049 m³/m³ | -0.002 m³/m³ (IC -0.006 a +0.001) | 0.825 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sul | 556 | ubRMSE | 0.058 m³/m³ | 0.058 m³/m³ | +0.000 m³/m³ (IC -0.002 a +0.003) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sul | 556 | r | 0.745 | 0.744 | -0.001 (IC -0.043 a +0.027) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sul | 556 | RMSE | 0.086 m³/m³ | 0.082 m³/m³ | -0.004 m³/m³ (IC -0.007 a +0.000) | 0.312 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | região | Sul | 556 | r das anomalias | 0.738 | 0.725 | -0.013 (IC -0.020 a -0.010) | 0.011 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | semiárido | 766 | |viés| (unidade) | 0.023 m³/m³ | 0.025 m³/m³ | +0.002 m³/m³ (IC -0.001 a +0.005) | 0.825 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | semiárido | 766 | ubRMSE | 0.041 m³/m³ | 0.041 m³/m³ | -0.000 m³/m³ (IC -0.001 a +0.001) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | semiárido | 766 | r | 0.782 | 0.785 | +0.003 (IC -0.008 a +0.013) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | semiárido | 766 | RMSE | 0.049 m³/m³ | 0.050 m³/m³ | +0.001 m³/m³ (IC -0.000 a +0.002) | 0.352 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | semiárido | 766 | r das anomalias | 0.725 | 0.726 | +0.001 (IC -0.002 a +0.001) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido seco | 496 | |viés| (unidade) | 0.032 m³/m³ | 0.036 m³/m³ | +0.004 m³/m³ (IC -0.003 a +0.006) | 0.825 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido seco | 496 | ubRMSE | 0.046 m³/m³ | 0.044 m³/m³ | -0.002 m³/m³ (IC -0.005 a -0.000) | 0.215 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido seco | 496 | r | 0.774 | 0.785 | +0.011 (IC -0.005 a +0.038) | 0.700 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido seco | 496 | RMSE | 0.058 m³/m³ | 0.058 m³/m³ | -0.000 m³/m³ (IC -0.002 a +0.002) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido seco | 496 | r das anomalias | 0.705 | 0.703 | -0.002 (IC -0.006 a +0.003) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido úmido | 2547 | |viés| (unidade) | 0.041 m³/m³ | 0.051 m³/m³ | +0.010 m³/m³ (IC +0.004 a +0.017) | 0.016 | veto | veto |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido úmido | 2547 | ubRMSE | 0.048 m³/m³ | 0.044 m³/m³ | -0.005 m³/m³ (IC -0.006 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido úmido | 2547 | r | 0.732 | 0.750 | +0.019 (IC +0.004 a +0.036) | 0.132 | neutro | nao_inferior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido úmido | 2547 | RMSE | 0.067 m³/m³ | 0.072 m³/m³ | +0.006 m³/m³ (IC +0.001 a +0.012) | 0.105 | aviso | aviso |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | subúmido úmido | 2547 | r das anomalias | 0.652 | 0.647 | -0.005 (IC -0.007 a -0.002) | 0.016 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | úmido | 3344 | |viés| (unidade) | 0.091 m³/m³ | 0.065 m³/m³ | -0.026 m³/m³ (IC -0.033 a -0.018) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | úmido | 3344 | ubRMSE | 0.077 m³/m³ | 0.072 m³/m³ | -0.005 m³/m³ (IC -0.008 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | úmido | 3344 | r | 0.523 | 0.479 | -0.044 (IC -0.071 a -0.019) | 0.018 | veto | veto |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | úmido | 3344 | RMSE | 0.127 m³/m³ | 0.104 m³/m³ | -0.023 m³/m³ (IC -0.029 a -0.017) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | úmido | 3344 | r das anomalias | 0.277 | 0.272 | -0.005 (IC -0.014 a +0.003) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | muito úmido | 683 | |viés| (unidade) | 0.099 m³/m³ | 0.064 m³/m³ | -0.035 m³/m³ (IC -0.050 a -0.022) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | muito úmido | 683 | ubRMSE | 0.072 m³/m³ | 0.073 m³/m³ | +0.001 m³/m³ (IC -0.002 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | muito úmido | 682 | r | 0.479 | 0.333 | -0.147 (IC -0.209 a -0.108) | 0.011 | veto | veto |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | muito úmido | 683 | RMSE | 0.127 m³/m³ | 0.102 m³/m³ | -0.025 m³/m³ (IC -0.037 a -0.016) | 0.011 | melhora | melhora |
| U_quadro.csv | U2 | 2015–2023 | decide | clima | muito úmido | 683 | r das anomalias | 0.274 | 0.229 | -0.045 (IC -0.067 a -0.033) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | Brasil | Brasil | 7836 | |viés| (unidade) | 0.057 m³/m³ | 0.049 m³/m³ | -0.008 m³/m³ (IC -0.013 a -0.003) | 0.016 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | Brasil | Brasil | 7836 | ubRMSE | 0.057 m³/m³ | 0.053 m³/m³ | -0.004 m³/m³ (IC -0.006 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | Brasil | Brasil | 7809 | r | 0.690 | 0.706 | +0.015 (IC -0.002 a +0.036) | 0.087 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | Brasil | Brasil | 7836 | RMSE | 0.091 m³/m³ | 0.084 m³/m³ | -0.007 m³/m³ (IC -0.012 a -0.002) | 0.036 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | Brasil | Brasil | 7836 | r das anomalias | 0.481 | 0.477 | -0.004 (IC -0.009 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | região | Norte | 3484 | |viés| (unidade) | 0.087 m³/m³ | 0.063 m³/m³ | -0.023 m³/m³ (IC -0.033 a -0.011) | 0.016 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Norte | 3484 | ubRMSE | 0.075 m³/m³ | 0.071 m³/m³ | -0.004 m³/m³ (IC -0.007 a -0.002) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Norte | 3457 | r | 0.584 | 0.491 | -0.096 (IC -0.118 a -0.079) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | região | Norte | 3484 | RMSE | 0.124 m³/m³ | 0.103 m³/m³ | -0.021 m³/m³ (IC -0.028 a -0.013) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Norte | 3484 | r das anomalias | 0.195 | 0.169 | -0.026 (IC -0.041 a -0.017) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | região | Nordeste | 1401 | |viés| (unidade) | 0.027 m³/m³ | 0.027 m³/m³ | +0.000 m³/m³ (IC -0.002 a +0.002) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | região | Nordeste | 1401 | ubRMSE | 0.040 m³/m³ | 0.038 m³/m³ | -0.002 m³/m³ (IC -0.003 a -0.001) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Nordeste | 1401 | r | 0.791 | 0.814 | +0.023 (IC +0.015 a +0.030) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Nordeste | 1401 | RMSE | 0.051 m³/m³ | 0.050 m³/m³ | -0.001 m³/m³ (IC -0.002 a -0.000) | 0.144 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | região | Nordeste | 1401 | r das anomalias | 0.628 | 0.630 | +0.002 (IC -0.003 a +0.003) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | região | Centro-Oeste | 1487 | |viés| (unidade) | 0.054 m³/m³ | 0.055 m³/m³ | +0.001 m³/m³ (IC -0.002 a +0.007) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | região | Centro-Oeste | 1487 | ubRMSE | 0.052 m³/m³ | 0.045 m³/m³ | -0.006 m³/m³ (IC -0.009 a -0.004) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Centro-Oeste | 1487 | r | 0.676 | 0.733 | +0.057 (IC +0.037 a +0.079) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Centro-Oeste | 1487 | RMSE | 0.079 m³/m³ | 0.077 m³/m³ | -0.002 m³/m³ (IC -0.005 a +0.001) | 0.502 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | região | Centro-Oeste | 1487 | r das anomalias | 0.560 | 0.574 | +0.014 (IC +0.004 a +0.022) | 0.018 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Sudeste | 908 | |viés| (unidade) | 0.039 m³/m³ | 0.040 m³/m³ | +0.001 m³/m³ (IC -0.003 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | região | Sudeste | 908 | ubRMSE | 0.048 m³/m³ | 0.036 m³/m³ | -0.012 m³/m³ (IC -0.014 a -0.009) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Sudeste | 908 | r | 0.588 | 0.761 | +0.174 (IC +0.104 a +0.230) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Sudeste | 908 | RMSE | 0.065 m³/m³ | 0.055 m³/m³ | -0.010 m³/m³ (IC -0.013 a -0.006) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | região | Sudeste | 908 | r das anomalias | 0.703 | 0.702 | -0.001 (IC -0.006 a +0.005) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | região | Sul | 556 | |viés| (unidade) | 0.055 m³/m³ | 0.052 m³/m³ | -0.002 m³/m³ (IC -0.004 a +0.001) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | região | Sul | 556 | ubRMSE | 0.057 m³/m³ | 0.058 m³/m³ | +0.001 m³/m³ (IC -0.004 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | região | Sul | 556 | r | 0.804 | 0.773 | -0.031 (IC -0.063 a -0.003) | 0.052 | aviso | aviso |
| U_quadro.csv | U1 | 2026 | decide | região | Sul | 556 | RMSE | 0.089 m³/m³ | 0.084 m³/m³ | -0.005 m³/m³ (IC -0.007 a +0.000) | 0.240 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | região | Sul | 556 | r das anomalias | 0.696 | 0.673 | -0.023 (IC -0.029 a -0.019) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | clima | semiárido | 766 | |viés| (unidade) | 0.027 m³/m³ | 0.025 m³/m³ | -0.002 m³/m³ (IC -0.004 a +0.001) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | clima | semiárido | 766 | ubRMSE | 0.039 m³/m³ | 0.037 m³/m³ | -0.002 m³/m³ (IC -0.004 a -0.001) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | semiárido | 766 | r | 0.789 | 0.813 | +0.024 (IC +0.012 a +0.033) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | semiárido | 766 | RMSE | 0.050 m³/m³ | 0.048 m³/m³ | -0.002 m³/m³ (IC -0.003 a -0.000) | 0.035 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | semiárido | 766 | r das anomalias | 0.669 | 0.667 | -0.002 (IC -0.006 a +0.001) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido seco | 496 | |viés| (unidade) | 0.033 m³/m³ | 0.034 m³/m³ | +0.001 m³/m³ (IC -0.005 a +0.005) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido seco | 496 | ubRMSE | 0.044 m³/m³ | 0.040 m³/m³ | -0.004 m³/m³ (IC -0.007 a -0.002) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido seco | 496 | r | 0.760 | 0.802 | +0.041 (IC +0.024 a +0.053) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido seco | 496 | RMSE | 0.058 m³/m³ | 0.055 m³/m³ | -0.002 m³/m³ (IC -0.006 a -0.000) | 0.075 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido seco | 496 | r das anomalias | 0.641 | 0.638 | -0.003 (IC -0.008 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido úmido | 2547 | |viés| (unidade) | 0.040 m³/m³ | 0.051 m³/m³ | +0.010 m³/m³ (IC +0.003 a +0.018) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido úmido | 2547 | ubRMSE | 0.046 m³/m³ | 0.039 m³/m³ | -0.007 m³/m³ (IC -0.009 a -0.005) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido úmido | 2547 | r | 0.709 | 0.762 | +0.053 (IC +0.034 a +0.080) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido úmido | 2547 | RMSE | 0.065 m³/m³ | 0.068 m³/m³ | +0.003 m³/m³ (IC -0.002 a +0.011) | 0.502 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | clima | subúmido úmido | 2547 | r das anomalias | 0.625 | 0.631 | +0.006 (IC +0.001 a +0.011) | 0.077 | neutro | nao_inferior |
| U_quadro.csv | U1 | 2026 | decide | clima | úmido | 3344 | |viés| (unidade) | 0.085 m³/m³ | 0.061 m³/m³ | -0.024 m³/m³ (IC -0.031 a -0.016) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | úmido | 3344 | ubRMSE | 0.075 m³/m³ | 0.070 m³/m³ | -0.005 m³/m³ (IC -0.008 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | úmido | 3343 | r | 0.607 | 0.552 | -0.055 (IC -0.079 a -0.028) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | clima | úmido | 3344 | RMSE | 0.123 m³/m³ | 0.102 m³/m³ | -0.021 m³/m³ (IC -0.027 a -0.015) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | úmido | 3344 | r das anomalias | 0.243 | 0.231 | -0.012 (IC -0.024 a -0.002) | 0.138 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | clima | muito úmido | 683 | |viés| (unidade) | 0.088 m³/m³ | 0.046 m³/m³ | -0.042 m³/m³ (IC -0.052 a -0.030) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | muito úmido | 683 | ubRMSE | 0.072 m³/m³ | 0.073 m³/m³ | +0.000 m³/m³ (IC -0.003 a +0.002) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U1 | 2026 | decide | clima | muito úmido | 657 | r | 0.508 | 0.412 | -0.112 (IC -0.178 a -0.055) | 0.011 | veto | veto |
| U_quadro.csv | U1 | 2026 | decide | clima | muito úmido | 683 | RMSE | 0.121 m³/m³ | 0.091 m³/m³ | -0.030 m³/m³ (IC -0.041 a -0.021) | 0.011 | melhora | melhora |
| U_quadro.csv | U1 | 2026 | decide | clima | muito úmido | 683 | r das anomalias | 0.190 | 0.142 | -0.048 (IC -0.078 a -0.015) | 0.040 | veto | veto |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | Brasil | Brasil | 7836 | |viés| (unidade) | 0.057 m³/m³ | 0.048 m³/m³ | -0.009 m³/m³ (IC -0.014 a -0.004) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | Brasil | Brasil | 7836 | ubRMSE | 0.059 m³/m³ | 0.055 m³/m³ | -0.004 m³/m³ (IC -0.006 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | Brasil | Brasil | 7835 | r | 0.687 | 0.705 | +0.018 (IC -0.004 a +0.035) | 0.264 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | Brasil | Brasil | 7836 | RMSE | 0.090 m³/m³ | 0.085 m³/m³ | -0.005 m³/m³ (IC -0.010 a -0.001) | 0.066 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | Brasil | Brasil | 7836 | r das anomalias | 0.531 | 0.521 | -0.010 (IC -0.014 a -0.003) | 0.011 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Norte | 3484 | |viés| (unidade) | 0.090 m³/m³ | 0.062 m³/m³ | -0.028 m³/m³ (IC -0.038 a -0.016) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Norte | 3484 | ubRMSE | 0.078 m³/m³ | 0.075 m³/m³ | -0.003 m³/m³ (IC -0.005 a -0.001) | 0.030 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Norte | 3483 | r | 0.562 | 0.474 | -0.088 (IC -0.108 a -0.070) | 0.011 | veto | veto |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Norte | 3484 | RMSE | 0.126 m³/m³ | 0.103 m³/m³ | -0.023 m³/m³ (IC -0.031 a -0.015) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Norte | 3484 | r das anomalias | 0.290 | 0.266 | -0.024 (IC -0.033 a -0.012) | 0.011 | veto | veto |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Nordeste | 1401 | |viés| (unidade) | 0.027 m³/m³ | 0.027 m³/m³ | +0.000 m³/m³ (IC -0.002 a +0.002) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Nordeste | 1401 | ubRMSE | 0.040 m³/m³ | 0.039 m³/m³ | -0.001 m³/m³ (IC -0.002 a -0.000) | 0.064 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Nordeste | 1401 | r | 0.803 | 0.820 | +0.017 (IC +0.007 a +0.027) | 0.016 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Nordeste | 1401 | RMSE | 0.050 m³/m³ | 0.049 m³/m³ | -0.001 m³/m³ (IC -0.002 a +0.000) | 0.748 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Nordeste | 1401 | r das anomalias | 0.681 | 0.683 | +0.002 (IC +0.001 a +0.005) | 0.060 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Centro-Oeste | 1487 | |viés| (unidade) | 0.052 m³/m³ | 0.053 m³/m³ | +0.002 m³/m³ (IC -0.002 a +0.007) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Centro-Oeste | 1487 | ubRMSE | 0.053 m³/m³ | 0.046 m³/m³ | -0.007 m³/m³ (IC -0.010 a -0.004) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Centro-Oeste | 1487 | r | 0.707 | 0.746 | +0.039 (IC +0.011 a +0.065) | 0.030 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Centro-Oeste | 1487 | RMSE | 0.079 m³/m³ | 0.079 m³/m³ | -0.000 m³/m³ (IC -0.004 a +0.003) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Centro-Oeste | 1487 | r das anomalias | 0.580 | 0.575 | -0.005 (IC -0.012 a +0.001) | 0.321 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sudeste | 908 | |viés| (unidade) | 0.035 m³/m³ | 0.035 m³/m³ | +0.000 m³/m³ (IC -0.003 a +0.004) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sudeste | 908 | ubRMSE | 0.046 m³/m³ | 0.039 m³/m³ | -0.008 m³/m³ (IC -0.011 a -0.004) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sudeste | 908 | r | 0.677 | 0.767 | +0.090 (IC +0.040 a +0.129) | 0.028 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sudeste | 908 | RMSE | 0.061 m³/m³ | 0.054 m³/m³ | -0.007 m³/m³ (IC -0.010 a -0.003) | 0.014 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sudeste | 908 | r das anomalias | 0.728 | 0.716 | -0.012 (IC -0.017 a -0.007) | 0.011 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sul | 556 | |viés| (unidade) | 0.053 m³/m³ | 0.052 m³/m³ | -0.001 m³/m³ (IC -0.006 a +0.001) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sul | 556 | ubRMSE | 0.062 m³/m³ | 0.057 m³/m³ | -0.005 m³/m³ (IC -0.009 a -0.001) | 0.055 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sul | 556 | r | 0.707 | 0.768 | +0.062 (IC -0.001 a +0.092) | 0.228 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sul | 556 | RMSE | 0.089 m³/m³ | 0.081 m³/m³ | -0.008 m³/m³ (IC -0.012 a -0.004) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | região | Sul | 556 | r das anomalias | 0.688 | 0.675 | -0.013 (IC -0.019 a -0.007) | 0.011 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | semiárido | 766 | |viés| (unidade) | 0.025 m³/m³ | 0.025 m³/m³ | -0.000 m³/m³ (IC -0.003 a +0.003) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | semiárido | 766 | ubRMSE | 0.036 m³/m³ | 0.036 m³/m³ | -0.000 m³/m³ (IC -0.002 a +0.001) | 0.958 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | semiárido | 766 | r | 0.808 | 0.811 | +0.003 (IC -0.010 a +0.017) | 0.547 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | semiárido | 766 | RMSE | 0.046 m³/m³ | 0.046 m³/m³ | +0.000 m³/m³ (IC -0.002 a +0.001) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | semiárido | 766 | r das anomalias | 0.728 | 0.728 | -0.000 (IC -0.003 a +0.003) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido seco | 496 | |viés| (unidade) | 0.032 m³/m³ | 0.032 m³/m³ | -0.000 m³/m³ (IC -0.004 a +0.004) | 1.000 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido seco | 496 | ubRMSE | 0.045 m³/m³ | 0.042 m³/m³ | -0.003 m³/m³ (IC -0.006 a -0.000) | 0.132 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido seco | 496 | r | 0.771 | 0.790 | +0.018 (IC -0.009 a +0.053) | 0.360 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido seco | 496 | RMSE | 0.059 m³/m³ | 0.056 m³/m³ | -0.003 m³/m³ (IC -0.005 a +0.001) | 0.748 | neutro | nao_inferior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido seco | 496 | r das anomalias | 0.676 | 0.674 | -0.002 (IC -0.006 a +0.006) | 1.000 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido úmido | 2547 | |viés| (unidade) | 0.039 m³/m³ | 0.049 m³/m³ | +0.010 m³/m³ (IC +0.004 a +0.017) | 0.011 | veto | veto |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido úmido | 2547 | ubRMSE | 0.046 m³/m³ | 0.041 m³/m³ | -0.005 m³/m³ (IC -0.007 a -0.004) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido úmido | 2547 | r | 0.737 | 0.777 | +0.039 (IC +0.024 a +0.058) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido úmido | 2547 | RMSE | 0.064 m³/m³ | 0.069 m³/m³ | +0.005 m³/m³ (IC +0.000 a +0.011) | 0.145 | aviso | aviso |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | subúmido úmido | 2547 | r das anomalias | 0.652 | 0.647 | -0.005 (IC -0.011 a -0.001) | 0.095 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | úmido | 3344 | |viés| (unidade) | 0.090 m³/m³ | 0.060 m³/m³ | -0.030 m³/m³ (IC -0.039 a -0.021) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | úmido | 3344 | ubRMSE | 0.078 m³/m³ | 0.074 m³/m³ | -0.005 m³/m³ (IC -0.007 a -0.003) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | úmido | 3344 | r | 0.575 | 0.539 | -0.036 (IC -0.062 a -0.010) | 0.055 | aviso | aviso |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | úmido | 3344 | RMSE | 0.126 m³/m³ | 0.102 m³/m³ | -0.025 m³/m³ (IC -0.031 a -0.018) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | úmido | 3344 | r das anomalias | 0.328 | 0.321 | -0.008 (IC -0.019 a +0.001) | 0.320 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | muito úmido | 683 | |viés| (unidade) | 0.085 m³/m³ | 0.047 m³/m³ | -0.038 m³/m³ (IC -0.051 a -0.026) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | muito úmido | 683 | ubRMSE | 0.075 m³/m³ | 0.075 m³/m³ | +0.000 m³/m³ (IC -0.003 a +0.003) | 0.958 | neutro | neutro_pior |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | muito úmido | 682 | r | 0.545 | 0.428 | -0.119 (IC -0.167 a -0.069) | 0.011 | veto | veto |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | muito úmido | 683 | RMSE | 0.122 m³/m³ | 0.095 m³/m³ | -0.027 m³/m³ (IC -0.036 a -0.016) | 0.011 | melhora | melhora |
| U_quadro.csv | U2b | 2024–2025 (anos do ajuste, só leitura) | só leitura | clima | muito úmido | 683 | r das anomalias | 0.266 | 0.220 | -0.046 (IC -0.072 a -0.029) | 0.011 | veto | veto |

Classes: **melhora** (IC inteiro do lado bom e p de Holm < 0,05); **nao_inferior** (estimativa do lado bom e limite do IC abaixo da margem; o IC é o de 95% do D37, sem ajuste de Holm); **neutro_pior** (estimativa do lado ruim sem passar a margem, ou IC largo); **aviso** (piora estimada acima da margem, IC cruza o zero); **veto** (piora acima da margem com IC inteiro do lado ruim e p de Holm < 0,05); **pequeno** (< 10 unidades, não decide nem veta: região pequena segue o clima de cada pixel e clima pequeno segue o Brasil, emenda 3 e D35 emenda 1 item D). Decisão **sem decisão (amostra pequena no Brasil)**: o Brasil tem menos de 10 unidades na métrica principal (emenda 6, item 1). **sem dado**: o grupo não tem nenhuma linha com número (emenda 6, item 2).
