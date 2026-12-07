# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 (07/12/2026 03:25, Brasília)

Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §1 (fixadas antes de rodar). Só lê os quadros `pesquisa/resultados_d37/*_quadro.csv`; os números são os do D37 (bootstrap por blocos de 2°, Holm). Margens: |viés| 3 pontos; KGE e NSE 0,05; r 0,02; ubRMSE 0,005 m³/m³; |viés| da umidade 0,01 m³/m³; MAE e RMSE 5% do valor atual. Sensibilidade: margens × 0,5 e × 2 (só informação).

## Decisão por teste e período

| Variável | Teste | Período | Decisão (margem do protocolo) | Margem × 0,5 | Margem × 2 | Métrica principal no Brasil | Estratos com veto (tratamento individual) |
|---|---|---|---|---|---|---|---|
| escoamento total | B3 | 1981–2000 | **executar** | executar | executar | |viés| %: 35.950 → 13.501 (-22.450; IC -27.459 a -18.240; p Holm 0.011) = melhora | — |
| escoamento total | B3 | 2001–2018 | **executar** | executar | executar | |viés| %: 42.344 → 15.003 (-27.341; IC -30.531 a -23.978; p Holm 0.011) = melhora | — |
| escoamento total | B4 | 2026 | **executar** | executar | executar | |viés| %: 35.855 → 25.806 (-10.050; IC -18.937 a -3.715; p Holm 0.024) = melhora | — |
| evapotranspiração real | T2 | 1961–1979 | **executar** | executar | executar | |viés| %: 10.696 → 4.663 (-6.034; IC -8.123 a -4.147; p Holm 0.011) = melhora | — |
| evapotranspiração real | T3 | 1981–2000 | **executar** | executar | executar | |viés| %: 9.921 → 5.032 (-4.889; IC -5.813 a -3.647; p Holm 0.011) = melhora | — |
| evapotranspiração real | T3 | 2001–2018 | **executar** | executar | executar | |viés| %: 8.118 → 4.141 (-3.977; IC -5.381 a -2.798; p Holm 0.011) = melhora | — |
| umidade do solo 0–5 cm | U2 | 2015–2023 | **executar onde não há veto** | executar onde não há veto | executar onde não há veto | |viés| (unidade): 0.070 → 0.058 (-0.012; IC -0.018 a -0.004; p Holm 0.027) = melhora | Norte (r); muito úmido (r) |
| escoamento total | B1 | 2019–2025 | **executar** | executar | executar | |viés| %: 43.827 → 17.288 (-26.539; IC -29.909 a -23.185; p Holm 0.011) = melhora | — |
| escoamento total | B2 | 1961–1979 | **executar** | executar | executar | |viés| %: 42.022 → 15.268 (-26.755; IC -31.570 a -22.247; p Holm 0.011) = melhora | — |
| evapotranspiração real | T1 | 2020–2025 | **executar** | executar | executar | |viés| %: 11.202 → 5.505 (-5.697; IC -7.525 a -4.051; p Holm 0.011) = melhora | — |
| umidade do solo 0–5 cm | U1 | 2026 | **executar com aviso onde não há veto** | executar com aviso onde não há veto | executar com aviso onde não há veto | |viés| (unidade): 0.063 → 0.054 (-0.008; IC -0.016 a -0.001; p Holm 0.256) = nao_inferior | Norte (r); muito úmido (r) |
| evapotranspiração real × modelos (GLEAM, MOD16) | T4 GLEAM (CAMELS-BR) | 1981–2000 | **tratar individualmente** | tratar individualmente | tratar individualmente | |viés| %: 6.389 → 7.598 (+1.210; IC -1.048 a +3.131; p Holm 1.000) = neutro_pior; Brasil com veto em MAE, r, KGE | Centro-Oeste (KGE); Centro-Oeste (MAE); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sudeste (MAE); Sudeste (r); Sul (KGE); Sul (r); subúmido úmido (KGE); subúmido úmido (MAE); subúmido úmido (r); úmido (KGE) |
| evapotranspiração real × modelos (GLEAM, MOD16) | T4 GLEAM (CAMELS-BR) | 2001–2018 | **tratar individualmente** | tratar individualmente | tratar individualmente | |viés| %: 5.399 → 6.278 (+0.879; IC -0.731 a +2.687; p Holm 1.000) = neutro_pior; Brasil com veto em MAE, r, KGE | Centro-Oeste (KGE); Centro-Oeste (MAE); Centro-Oeste (r); Nordeste (KGE); Nordeste (MAE); Norte (KGE); Sudeste (KGE); Sudeste (MAE); Sudeste (r); Sul (KGE); Sul (r); subúmido seco (KGE); subúmido seco (MAE); subúmido seco (r); subúmido úmido (KGE); subúmido úmido (MAE); subúmido úmido (r); úmido (KGE); úmido (r) |
| evapotranspiração real × modelos (GLEAM, MOD16) | T4 MOD16 | 2001–2018 | **tratar individualmente** | tratar individualmente | tratar individualmente | |viés| %: 15.940 → 17.742 (+1.801; IC -0.611 a +3.284; p Holm 0.840) = neutro_pior; Brasil com veto em KGE | Nordeste (KGE); Sudeste (KGE); Sudeste (MAE); subúmido úmido (KGE); úmido (KGE); úmido (r) |

## Todas as linhas (classe pela regra do D38 ao lado da situação do D37)

| Teste | Período | Estrato | Valor | n | Métrica | Atual | SAB_V2 | Mudança (IC 95%) | p Holm | D37 | D38 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B3 | 1981–2000 | Brasil | Brasil | 512 | KGE | 0.035 | 0.692 | +0.656 (+0.487 a +0.759) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | Brasil | Brasil | 512 | |viés| % | 35.950 | 13.501 | -22.450 (-27.459 a -18.240) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | Brasil | Brasil | 512 | NSE | -0.179 | 0.668 | +0.847 (+0.692 a +1.076) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | Brasil | Brasil | 512 | r | 0.723 | 0.888 | +0.165 (+0.150 a +0.178) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | Brasil | Brasil | 512 | RMSE | 38.336 | 19.544 | -18.792 (-21.521 a -16.138) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Norte | 38 | KGE | 0.282 | 0.700 | +0.418 (+0.265 a +0.793) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Norte | 38 | |viés| % | 39.962 | 13.299 | -26.663 (-42.393 a -9.760) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Norte | 38 | NSE | 0.002 | 0.704 | +0.702 (+0.442 a +1.019) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Norte | 38 | r | 0.758 | 0.883 | +0.125 (+0.087 a +0.169) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Norte | 38 | RMSE | 50.675 | 26.462 | -24.213 (-35.640 a -12.404) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Nordeste | 84 | KGE | -0.554 | 0.275 | +0.828 (+0.335 a +1.222) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Nordeste | 84 | |viés| % | 56.880 | 40.815 | -16.065 (-26.657 a -1.773) | 0.078 | neutro | nao_inferior |
| B3 | 1981–2000 | região | Nordeste | 84 | NSE | -0.789 | 0.175 | +0.964 (+0.572 a +2.819) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Nordeste | 84 | r | 0.651 | 0.834 | +0.182 (+0.117 a +0.305) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Nordeste | 84 | RMSE | 25.980 | 14.089 | -11.891 (-16.314 a -6.766) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Centro-Oeste | 59 | KGE | -0.256 | 0.562 | +0.819 (+0.637 a +0.960) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Centro-Oeste | 59 | |viés| % | 54.319 | 15.564 | -38.755 (-48.242 a -21.082) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Centro-Oeste | 59 | NSE | -0.844 | 0.467 | +1.311 (+0.939 a +2.153) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Centro-Oeste | 59 | r | 0.651 | 0.849 | +0.198 (+0.127 a +0.266) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Centro-Oeste | 59 | RMSE | 30.853 | 17.798 | -13.055 (-21.702 a -8.662) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sudeste | 193 | KGE | -0.126 | 0.690 | +0.816 (+0.690 a +0.900) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sudeste | 193 | |viés| % | 39.856 | 15.247 | -24.609 (-32.499 a -16.438) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sudeste | 193 | NSE | -0.380 | 0.680 | +1.060 (+0.873 a +1.568) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sudeste | 193 | r | 0.762 | 0.898 | +0.136 (+0.124 a +0.161) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sudeste | 193 | RMSE | 35.939 | 16.076 | -19.863 (-25.072 a -17.474) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sul | 138 | KGE | 0.566 | 0.819 | +0.254 (+0.193 a +0.331) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sul | 138 | |viés| % | 24.664 | 7.007 | -17.657 (-23.903 a -12.587) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sul | 138 | NSE | 0.328 | 0.773 | +0.445 (+0.384 a +0.549) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sul | 138 | r | 0.707 | 0.904 | +0.197 (+0.178 a +0.217) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | região | Sul | 138 | RMSE | 48.338 | 26.116 | -22.222 (-25.906 a -18.212) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | semiárido | 15 | KGE | -1.342 | -0.580 | +0.762 (+0.401 a +4.638) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | semiárido | 15 | |viés| % | 20.391 | 31.787 | +11.396 (-2.895 a +28.552) | 0.086 | aviso | aviso |
| B3 | 1981–2000 | clima | semiárido | 15 | NSE | -24.297 | -0.138 | +24.159 (+1.826 a +60.505) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | semiárido | 15 | r | 0.645 | 0.835 | +0.190 (+0.084 a +0.206) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | semiárido | 15 | RMSE | 33.292 | 9.110 | -24.182 (-58.847 a -7.109) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido seco | 50 | KGE | -0.413 | 0.448 | +0.861 (+0.463 a +1.585) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido seco | 50 | |viés| % | 49.568 | 26.490 | -23.077 (-42.518 a -8.242) | 0.020 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido seco | 50 | NSE | -2.675 | 0.420 | +3.095 (+0.764 a +11.533) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido seco | 50 | r | 0.728 | 0.859 | +0.131 (+0.088 a +0.164) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido seco | 50 | RMSE | 22.386 | 11.834 | -10.552 (-21.328 a -9.082) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido úmido | 273 | KGE | -0.125 | 0.643 | +0.768 (+0.689 a +0.853) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido úmido | 273 | |viés| % | 40.736 | 15.712 | -25.024 (-32.397 a -19.187) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido úmido | 273 | NSE | -0.448 | 0.632 | +1.081 (+0.879 a +1.364) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido úmido | 273 | r | 0.726 | 0.885 | +0.159 (+0.139 a +0.179) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | subúmido úmido | 273 | RMSE | 34.599 | 17.278 | -17.321 (-19.897 a -14.095) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | úmido | 166 | KGE | 0.528 | 0.790 | +0.263 (+0.202 a +0.395) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | úmido | 166 | |viés| % | 28.982 | 9.656 | -19.325 (-24.338 a -14.040) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | úmido | 166 | NSE | 0.268 | 0.765 | +0.497 (+0.413 a +0.649) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | úmido | 166 | r | 0.725 | 0.902 | +0.178 (+0.156 a +0.201) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | úmido | 166 | RMSE | 48.474 | 26.879 | -21.595 (-25.521 a -18.297) | 0.011 | melhora | melhora |
| B3 | 1981–2000 | clima | muito úmido | 8 | KGE | 0.464 | 0.765 | +0.302 (+0.120 a +0.666) | 0.011 | pequeno | pequeno |
| B3 | 1981–2000 | clima | muito úmido | 8 | |viés| % | 25.188 | 12.804 | -12.385 (-41.812 a -1.097) | 0.054 | pequeno | pequeno |
| B3 | 1981–2000 | clima | muito úmido | 8 | NSE | 0.091 | 0.684 | +0.593 (+0.408 a +1.982) | 0.011 | pequeno | pequeno |
| B3 | 1981–2000 | clima | muito úmido | 8 | r | 0.654 | 0.872 | +0.219 (+0.131 a +0.248) | 0.011 | pequeno | pequeno |
| B3 | 1981–2000 | clima | muito úmido | 8 | RMSE | 77.398 | 42.669 | -34.729 (-47.646 a -24.634) | 0.011 | pequeno | pequeno |
| B3 | 2001–2018 | Brasil | Brasil | 512 | KGE | 0.141 | 0.696 | +0.555 (+0.460 a +0.624) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | Brasil | Brasil | 512 | |viés| % | 42.344 | 15.003 | -27.341 (-30.531 a -23.978) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | Brasil | Brasil | 512 | NSE | -0.020 | 0.703 | +0.723 (+0.614 a +0.865) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | Brasil | Brasil | 512 | r | 0.749 | 0.894 | +0.145 (+0.126 a +0.171) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | Brasil | Brasil | 512 | RMSE | 33.248 | 18.010 | -15.239 (-18.065 a -13.349) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Norte | 38 | KGE | 0.246 | 0.665 | +0.419 (+0.233 a +0.531) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Norte | 38 | |viés| % | 46.898 | 11.789 | -35.108 (-42.472 a -16.137) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Norte | 38 | NSE | 0.037 | 0.652 | +0.614 (+0.387 a +0.846) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Norte | 38 | r | 0.796 | 0.879 | +0.082 (+0.052 a +0.138) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Norte | 38 | RMSE | 50.758 | 27.370 | -23.388 (-34.414 a -10.206) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Nordeste | 84 | KGE | -0.319 | 0.261 | +0.580 (+0.395 a +1.008) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Nordeste | 84 | |viés| % | 57.945 | 32.643 | -25.302 (-31.702 a -10.401) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Nordeste | 84 | NSE | -1.061 | 0.131 | +1.192 (+0.600 a +2.419) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Nordeste | 84 | r | 0.618 | 0.823 | +0.205 (+0.084 a +0.271) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Nordeste | 84 | RMSE | 17.721 | 11.004 | -6.717 (-10.750 a -3.521) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Centro-Oeste | 59 | KGE | -0.276 | 0.548 | +0.824 (+0.632 a +0.940) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Centro-Oeste | 59 | |viés| % | 58.135 | 20.982 | -37.153 (-46.128 a -29.548) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Centro-Oeste | 59 | NSE | -0.673 | 0.478 | +1.152 (+0.904 a +2.188) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Centro-Oeste | 59 | r | 0.753 | 0.881 | +0.129 (+0.104 a +0.176) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Centro-Oeste | 59 | RMSE | 29.348 | 16.197 | -13.151 (-17.640 a -9.664) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sudeste | 193 | KGE | 0.079 | 0.727 | +0.647 (+0.578 a +0.705) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sudeste | 193 | |viés| % | 42.116 | 14.282 | -27.834 (-33.771 a -20.126) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sudeste | 193 | NSE | -0.042 | 0.750 | +0.791 (+0.609 a +1.025) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sudeste | 193 | r | 0.806 | 0.908 | +0.102 (+0.083 a +0.146) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sudeste | 193 | RMSE | 30.678 | 14.477 | -16.201 (-19.047 a -11.626) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sul | 138 | KGE | 0.499 | 0.796 | +0.296 (+0.248 a +0.366) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sul | 138 | |viés| % | 36.027 | 9.400 | -26.627 (-29.999 a -21.109) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sul | 138 | NSE | 0.272 | 0.770 | +0.498 (+0.453 a +0.608) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sul | 138 | r | 0.701 | 0.904 | +0.203 (+0.180 a +0.244) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | região | Sul | 138 | RMSE | 45.756 | 23.849 | -21.907 (-24.946 a -18.076) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | semiárido | 15 | KGE | -1.587 | -0.547 | +1.041 (-0.206 a +1.778) | 0.081 | neutro | neutro_pior |
| B3 | 2001–2018 | clima | semiárido | 15 | |viés| % | 35.396 | 36.618 | +1.221 (-11.496 a +25.818) | 0.715 | neutro | neutro_pior |
| B3 | 2001–2018 | clima | semiárido | 15 | NSE | -3.643 | -0.965 | +2.678 (+0.342 a +4.418) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | semiárido | 15 | r | 0.689 | 0.791 | +0.102 (+0.058 a +0.205) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | semiárido | 15 | RMSE | 12.151 | 7.436 | -4.715 (-9.012 a -2.726) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido seco | 50 | KGE | -0.032 | 0.432 | +0.464 (+0.142 a +1.039) | 0.018 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido seco | 50 | |viés| % | 50.591 | 28.675 | -21.916 (-33.323 a -11.827) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido seco | 50 | NSE | -0.644 | 0.295 | +0.940 (+0.376 a +5.221) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido seco | 50 | r | 0.738 | 0.851 | +0.113 (+0.060 a +0.176) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido seco | 50 | RMSE | 16.766 | 9.635 | -7.131 (-11.771 a -4.560) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido úmido | 273 | KGE | 0.011 | 0.671 | +0.660 (+0.589 a +0.724) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido úmido | 273 | |viés| % | 46.562 | 16.537 | -30.026 (-36.228 a -25.190) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido úmido | 273 | NSE | -0.166 | 0.683 | +0.850 (+0.696 a +1.091) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido úmido | 273 | r | 0.779 | 0.896 | +0.118 (+0.097 a +0.142) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | subúmido úmido | 273 | RMSE | 29.785 | 15.362 | -14.423 (-16.472 a -12.076) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | úmido | 166 | KGE | 0.467 | 0.781 | +0.314 (+0.259 a +0.437) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | úmido | 166 | |viés| % | 36.594 | 9.894 | -26.700 (-30.467 a -22.951) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | úmido | 166 | NSE | 0.230 | 0.766 | +0.537 (+0.466 a +0.705) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | úmido | 166 | r | 0.721 | 0.904 | +0.183 (+0.161 a +0.214) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | úmido | 166 | RMSE | 46.554 | 24.934 | -21.620 (-24.674 a -18.830) | 0.011 | melhora | melhora |
| B3 | 2001–2018 | clima | muito úmido | 8 | KGE | 0.485 | 0.762 | +0.278 (+0.169 a +0.678) | 0.011 | pequeno | pequeno |
| B3 | 2001–2018 | clima | muito úmido | 8 | |viés| % | 25.709 | 9.260 | -16.449 (-47.349 a -7.112) | 0.011 | pequeno | pequeno |
| B3 | 2001–2018 | clima | muito úmido | 8 | NSE | 0.071 | 0.698 | +0.627 (+0.405 a +1.753) | 0.011 | pequeno | pequeno |
| B3 | 2001–2018 | clima | muito úmido | 8 | r | 0.641 | 0.854 | +0.213 (+0.113 a +0.254) | 0.011 | pequeno | pequeno |
| B3 | 2001–2018 | clima | muito úmido | 8 | RMSE | 72.674 | 41.965 | -30.709 (-47.838 a -24.284) | 0.011 | pequeno | pequeno |
| B4 | 2026 | Brasil | Brasil | 240 | |viés| % | 35.855 | 25.806 | -10.050 (-18.937 a -3.715) | 0.024 | melhora | melhora |
| B4 | 2026 | região | Norte | 20 | |viés| % | 29.420 | 25.489 | -3.931 (-22.026 a +3.263) | 0.636 | neutro | neutro_pior |
| B4 | 2026 | região | Nordeste | 61 | |viés| % | 46.118 | 34.646 | -11.472 (-28.565 a +3.879) | 1.000 | neutro | neutro_pior |
| B4 | 2026 | região | Centro-Oeste | 32 | |viés| % | 50.960 | 28.109 | -22.851 (-31.909 a -16.351) | 0.011 | melhora | melhora |
| B4 | 2026 | região | Sudeste | 87 | |viés| % | 24.174 | 17.616 | -6.558 (-24.375 a -1.137) | 0.056 | neutro | nao_inferior |
| B4 | 2026 | região | Sul | 40 | |viés| % | 41.456 | 36.607 | -4.849 (-11.863 a +10.291) | 1.000 | neutro | neutro_pior |
| B4 | 2026 | clima | semiárido | 10 | |viés| % | 55.544 | 43.312 | -12.232 (-36.843 a +14.088) | 1.000 | neutro | neutro_pior |
| B4 | 2026 | clima | subúmido seco | 35 | |viés| % | 59.526 | 35.743 | -23.783 (-37.836 a +1.307) | 0.636 | neutro | nao_inferior |
| B4 | 2026 | clima | subúmido úmido | 128 | |viés| % | 32.721 | 21.755 | -10.967 (-21.398 a -2.969) | 0.011 | melhora | melhora |
| B4 | 2026 | clima | úmido | 66 | |viés| % | 29.789 | 26.983 | -2.806 (-13.667 a +5.105) | 1.000 | neutro | neutro_pior |
| B4 | 2026 | clima | muito úmido | 1 | |viés| % | 54.229 | 12.559 | -41.670 (-41.670 a -41.670) | 0.011 | pequeno | pequeno |
| T2 | 1961–1979 | Brasil | Brasil | 397 | |viés| % | 10.696 | 4.663 | -6.034 (-8.123 a -4.147) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | Brasil | Brasil | 397 | MAE | 143.227 | 74.305 | -68.922 (-80.015 a -58.258) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | Brasil | Brasil | 397 | r | 0.171 | 0.831 | +0.661 (+0.562 a +0.726) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | Brasil | Brasil | 397 | KGE | -0.087 | 0.616 | +0.703 (+0.641 a +0.776) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Norte | 19 | |viés| % | 25.589 | 17.471 | -8.118 (-14.034 a -2.970) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Norte | 19 | MAE | 259.709 | 201.278 | -58.430 (-216.550 a -37.412) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Norte | 19 | r | 0.000 | 0.388 | +0.388 (+0.056 a +0.680) | 0.021 | melhora | melhora |
| T2 | 1961–1979 | região | Norte | 19 | KGE | -0.328 | 0.075 | +0.403 (+0.027 a +0.716) | 0.042 | melhora | melhora |
| T2 | 1961–1979 | região | Nordeste | 66 | |viés| % | 14.517 | 3.897 | -10.619 (-16.452 a -6.372) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Nordeste | 66 | MAE | 183.438 | 63.151 | -120.287 (-159.211 a -90.771) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Nordeste | 66 | r | 0.190 | 0.941 | +0.751 (+0.513 a +0.894) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Nordeste | 66 | KGE | -0.003 | 0.793 | +0.795 (+0.664 a +1.020) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Centro-Oeste | 41 | |viés| % | 8.143 | 6.612 | -1.531 (-6.225 a +0.166) | 0.073 | neutro | nao_inferior |
| T2 | 1961–1979 | região | Centro-Oeste | 41 | MAE | 142.449 | 96.586 | -45.864 (-69.954 a -26.194) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Centro-Oeste | 41 | r | 0.082 | 0.699 | +0.616 (+0.410 a +0.805) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Centro-Oeste | 41 | KGE | -0.115 | 0.508 | +0.623 (+0.464 a +0.745) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sudeste | 172 | |viés| % | 8.425 | 4.155 | -4.270 (-6.168 a -1.688) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sudeste | 172 | MAE | 132.056 | 66.187 | -65.869 (-79.936 a -53.321) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sudeste | 172 | r | 0.287 | 0.891 | +0.603 (+0.496 a +0.702) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sudeste | 172 | KGE | -0.014 | 0.695 | +0.709 (+0.621 a +0.783) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sul | 99 | |viés| % | 12.192 | 4.521 | -7.671 (-13.862 a -2.591) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sul | 99 | MAE | 135.451 | 76.657 | -58.795 (-92.787 a -33.777) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sul | 99 | r | 0.016 | 0.635 | +0.619 (+0.488 a +0.703) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | região | Sul | 99 | KGE | -0.227 | 0.446 | +0.673 (+0.600 a +0.764) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | semiárido | 12 | |viés| % | 11.272 | 4.725 | -6.547 (-15.313 a -1.919) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | semiárido | 12 | MAE | 130.067 | 48.880 | -81.187 (-114.146 a -41.590) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | semiárido | 12 | r | 0.550 | 0.978 | +0.428 (+0.213 a +0.591) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | semiárido | 12 | KGE | 0.121 | 0.789 | +0.668 (+0.586 a +0.726) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido seco | 36 | |viés| % | 10.747 | 3.192 | -7.555 (-11.500 a -4.444) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido seco | 36 | MAE | 152.066 | 47.132 | -104.933 (-141.116 a -86.159) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido seco | 36 | r | 0.285 | 0.967 | +0.683 (+0.494 a +0.956) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido seco | 36 | KGE | 0.028 | 0.821 | +0.793 (+0.708 a +1.013) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido úmido | 227 | |viés| % | 9.093 | 4.609 | -4.485 (-6.471 a -2.547) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido úmido | 227 | MAE | 138.927 | 75.601 | -63.326 (-74.366 a -51.967) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido úmido | 227 | r | 0.228 | 0.862 | +0.635 (+0.544 a +0.745) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | subúmido úmido | 227 | KGE | -0.046 | 0.664 | +0.710 (+0.611 a +0.795) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | úmido | 119 | |viés| % | 14.541 | 5.344 | -9.196 (-14.754 a -3.537) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | úmido | 119 | MAE | 153.492 | 80.891 | -72.601 (-100.398 a -43.218) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | úmido | 119 | r | 0.056 | 0.636 | +0.580 (+0.495 a +0.671) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | úmido | 119 | KGE | -0.200 | 0.451 | +0.651 (+0.604 a +0.739) | 0.011 | melhora | melhora |
| T2 | 1961–1979 | clima | muito úmido | 3 | |viés| % | 76.682 | 20.879 | -55.803 (-64.074 a -23.908) | 0.011 | pequeno | pequeno |
| T2 | 1961–1979 | clima | muito úmido | 3 | MAE | 402.313 | 175.028 | -227.285 (-274.940 a -160.347) | 0.011 | pequeno | pequeno |
| T2 | 1961–1979 | clima | muito úmido | 3 | r | -0.002 | 0.502 | +0.503 (+0.503 a +0.705) | 0.011 | pequeno | pequeno |
| T2 | 1961–1979 | clima | muito úmido | 3 | KGE | -0.435 | 0.116 | +0.552 (+0.552 a +0.692) | 0.011 | pequeno | pequeno |
| T3 | 1981–2000 | Brasil | Brasil | 512 | |viés| % | 9.921 | 5.032 | -4.889 (-5.813 a -3.647) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | Brasil | Brasil | 512 | MAE | 147.655 | 76.394 | -71.261 (-81.019 a -63.006) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | Brasil | Brasil | 512 | r | -0.023 | 0.820 | +0.842 (+0.736 a +0.936) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | Brasil | Brasil | 512 | KGE | -0.281 | 0.630 | +0.911 (+0.803 a +1.000) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Norte | 38 | |viés| % | 14.017 | 8.891 | -5.126 (-11.083 a -1.848) | 0.016 | melhora | melhora |
| T3 | 1981–2000 | região | Norte | 38 | MAE | 228.185 | 156.908 | -71.276 (-113.930 a -30.602) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Norte | 38 | r | 0.193 | 0.679 | +0.485 (+0.362 a +0.680) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Norte | 38 | KGE | -0.139 | 0.358 | +0.497 (+0.343 a +0.691) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Nordeste | 84 | |viés| % | 12.580 | 5.048 | -7.532 (-12.573 a -4.406) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Nordeste | 84 | MAE | 176.112 | 58.466 | -117.646 (-159.038 a -91.037) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Nordeste | 84 | r | 0.378 | 0.961 | +0.583 (+0.414 a +0.684) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Nordeste | 84 | KGE | 0.004 | 0.848 | +0.844 (+0.665 a +0.922) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Centro-Oeste | 59 | |viés| % | 7.547 | 3.862 | -3.685 (-6.332 a -0.507) | 0.060 | neutro | nao_inferior |
| T3 | 1981–2000 | região | Centro-Oeste | 59 | MAE | 136.683 | 72.697 | -63.986 (-95.249 a -53.602) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Centro-Oeste | 59 | r | 0.104 | 0.834 | +0.730 (+0.643 a +0.882) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Centro-Oeste | 59 | KGE | -0.175 | 0.643 | +0.818 (+0.717 a +0.919) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sudeste | 193 | |viés| % | 7.844 | 4.145 | -3.699 (-5.136 a -0.900) | 0.015 | melhora | melhora |
| T3 | 1981–2000 | região | Sudeste | 193 | MAE | 133.872 | 71.939 | -61.933 (-70.434 a -51.036) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sudeste | 193 | r | -0.143 | 0.824 | +0.967 (+0.861 a +1.039) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sudeste | 193 | KGE | -0.393 | 0.664 | +1.056 (+0.954 a +1.107) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sul | 138 | |viés| % | 11.711 | 6.035 | -5.676 (-10.705 a -3.317) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sul | 138 | MAE | 151.397 | 90.970 | -60.427 (-84.894 a -50.753) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sul | 138 | r | -0.224 | 0.649 | +0.874 (+0.513 a +1.074) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | região | Sul | 138 | KGE | -0.428 | 0.429 | +0.857 (+0.623 a +1.093) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | semiárido | 15 | |viés| % | 9.602 | 5.920 | -3.682 (-8.908 a +2.064) | 0.170 | neutro | nao_inferior |
| T3 | 1981–2000 | clima | semiárido | 15 | MAE | 143.081 | 56.633 | -86.447 (-109.372 a -69.539) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | semiárido | 15 | r | 0.369 | 0.966 | +0.596 (+0.139 a +0.884) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | semiárido | 15 | KGE | 0.129 | 0.887 | +0.758 (+0.471 a +1.008) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido seco | 50 | |viés| % | 6.101 | 2.772 | -3.329 (-7.910 a -1.273) | 0.016 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido seco | 50 | MAE | 132.057 | 51.090 | -80.968 (-109.845 a -63.841) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido seco | 50 | r | 0.214 | 0.958 | +0.744 (+0.527 a +0.989) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido seco | 50 | KGE | -0.131 | 0.813 | +0.944 (+0.694 a +1.057) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido úmido | 273 | |viés| % | 8.313 | 4.328 | -3.985 (-5.392 a -1.790) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido úmido | 273 | MAE | 139.620 | 72.911 | -66.709 (-77.816 a -59.108) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido úmido | 273 | r | -0.065 | 0.841 | +0.905 (+0.788 a +1.006) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | subúmido úmido | 273 | KGE | -0.314 | 0.674 | +0.987 (+0.869 a +1.073) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | úmido | 166 | |viés| % | 13.355 | 6.565 | -6.790 (-11.148 a -4.182) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | úmido | 166 | MAE | 175.216 | 101.668 | -73.548 (-94.740 a -54.619) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | úmido | 166 | r | -0.086 | 0.646 | +0.732 (+0.459 a +0.923) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | úmido | 166 | KGE | -0.360 | 0.396 | +0.757 (+0.465 a +0.900) | 0.011 | melhora | melhora |
| T3 | 1981–2000 | clima | muito úmido | 8 | |viés| % | 26.303 | 15.147 | -11.156 (-30.318 a -5.996) | 0.011 | pequeno | pequeno |
| T3 | 1981–2000 | clima | muito úmido | 8 | MAE | 276.971 | 162.312 | -114.658 (-173.545 a -35.720) | 0.011 | pequeno | pequeno |
| T3 | 1981–2000 | clima | muito úmido | 8 | r | 0.114 | 0.634 | +0.520 (+0.006 a +0.808) | 0.011 | pequeno | pequeno |
| T3 | 1981–2000 | clima | muito úmido | 8 | KGE | -0.272 | 0.209 | +0.481 (+0.317 a +0.753) | 0.011 | pequeno | pequeno |
| T3 | 2001–2018 | Brasil | Brasil | 512 | |viés| % | 8.118 | 4.141 | -3.977 (-5.381 a -2.798) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | Brasil | Brasil | 512 | MAE | 122.511 | 65.892 | -56.619 (-63.076 a -49.751) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | Brasil | Brasil | 512 | r | 0.091 | 0.830 | +0.739 (+0.665 a +0.802) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | Brasil | Brasil | 512 | KGE | -0.171 | 0.661 | +0.832 (+0.755 a +0.902) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Norte | 38 | |viés| % | 13.104 | 5.219 | -7.885 (-12.455 a -2.808) | 0.024 | melhora | melhora |
| T3 | 2001–2018 | região | Norte | 38 | MAE | 222.640 | 133.797 | -88.843 (-138.027 a -34.253) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Norte | 38 | r | 0.045 | 0.621 | +0.576 (+0.420 a +0.878) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Norte | 38 | KGE | -0.209 | 0.311 | +0.520 (+0.410 a +0.731) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Nordeste | 84 | |viés| % | 10.169 | 3.768 | -6.401 (-9.848 a -3.085) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Nordeste | 84 | MAE | 134.494 | 52.007 | -82.488 (-126.619 a -57.237) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Nordeste | 84 | r | 0.153 | 0.957 | +0.804 (+0.478 a +1.089) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Nordeste | 84 | KGE | -0.073 | 0.853 | +0.926 (+0.661 a +1.226) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Centro-Oeste | 59 | |viés| % | 6.155 | 2.493 | -3.663 (-5.776 a -1.150) | 0.025 | melhora | melhora |
| T3 | 2001–2018 | região | Centro-Oeste | 59 | MAE | 111.289 | 58.161 | -53.128 (-58.483 a -36.655) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Centro-Oeste | 59 | r | 0.143 | 0.824 | +0.681 (+0.555 a +0.764) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Centro-Oeste | 59 | KGE | -0.054 | 0.647 | +0.701 (+0.572 a +0.787) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sudeste | 193 | |viés| % | 5.601 | 3.999 | -1.602 (-2.474 a -0.395) | 0.052 | neutro | nao_inferior |
| T3 | 2001–2018 | região | Sudeste | 193 | MAE | 113.969 | 62.764 | -51.204 (-59.509 a -41.615) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sudeste | 193 | r | 0.069 | 0.871 | +0.801 (+0.662 a +0.942) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sudeste | 193 | KGE | -0.176 | 0.753 | +0.929 (+0.803 a +1.058) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sul | 138 | |viés| % | 11.379 | 4.341 | -7.037 (-9.837 a -4.495) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sul | 138 | MAE | 131.168 | 82.687 | -48.480 (-69.202 a -38.153) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sul | 138 | r | 0.086 | 0.662 | +0.576 (+0.386 a +0.757) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | região | Sul | 138 | KGE | -0.245 | 0.445 | +0.690 (+0.489 a +0.834) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | semiárido | 15 | |viés| % | 8.049 | 4.426 | -3.623 (-9.037 a +0.527) | 0.183 | neutro | nao_inferior |
| T3 | 2001–2018 | clima | semiárido | 15 | MAE | 89.302 | 38.167 | -51.135 (-62.470 a -32.622) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | semiárido | 15 | r | 0.521 | 0.956 | +0.435 (+0.225 a +0.525) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | semiárido | 15 | KGE | 0.298 | 0.848 | +0.550 (+0.384 a +0.730) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido seco | 50 | |viés| % | 5.009 | 3.482 | -1.527 (-3.466 a +0.243) | 0.183 | neutro | nao_inferior |
| T3 | 2001–2018 | clima | subúmido seco | 50 | MAE | 105.421 | 42.004 | -63.417 (-84.155 a -42.350) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido seco | 50 | r | 0.448 | 0.948 | +0.500 (+0.407 a +0.784) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido seco | 50 | KGE | 0.179 | 0.830 | +0.651 (+0.526 a +0.877) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido úmido | 273 | |viés| % | 6.862 | 3.862 | -2.999 (-4.667 a -1.882) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido úmido | 273 | MAE | 117.164 | 60.250 | -56.914 (-63.494 a -50.672) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido úmido | 273 | r | 0.062 | 0.854 | +0.792 (+0.724 a +0.892) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | subúmido úmido | 273 | KGE | -0.177 | 0.719 | +0.896 (+0.828 a +0.969) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | úmido | 166 | |viés| % | 11.622 | 4.810 | -6.812 (-9.357 a -3.969) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | úmido | 166 | MAE | 141.916 | 92.380 | -49.536 (-74.703 a -36.705) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | úmido | 166 | r | 0.078 | 0.659 | +0.582 (+0.466 a +0.789) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | úmido | 166 | KGE | -0.249 | 0.436 | +0.684 (+0.519 a +0.840) | 0.011 | melhora | melhora |
| T3 | 2001–2018 | clima | muito úmido | 8 | |viés| % | 19.751 | 7.056 | -12.695 (-23.713 a +6.013) | 0.222 | pequeno | pequeno |
| T3 | 2001–2018 | clima | muito úmido | 8 | MAE | 251.373 | 178.461 | -72.912 (-152.087 a -31.434) | 0.011 | pequeno | pequeno |
| T3 | 2001–2018 | clima | muito úmido | 8 | r | -0.297 | 0.603 | +0.900 (+0.417 a +1.143) | 0.011 | pequeno | pequeno |
| T3 | 2001–2018 | clima | muito úmido | 8 | KGE | -0.588 | 0.264 | +0.852 (+0.502 a +0.951) | 0.011 | pequeno | pequeno |
| U2 | 2015–2023 | Brasil | Brasil | 979 | |viés| (unidade) | 0.070 | 0.058 | -0.012 (-0.018 a -0.004) | 0.027 | melhora | melhora |
| U2 | 2015–2023 | Brasil | Brasil | 979 | ubRMSE | 0.063 | 0.058 | -0.005 (-0.007 a -0.003) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | Brasil | Brasil | 972 | r | 0.633 | 0.614 | -0.022 (-0.045 a -0.002) | 0.333 | aviso | aviso |
| U2 | 2015–2023 | Brasil | Brasil | 979 | RMSE | 0.106 | 0.096 | -0.009 (-0.015 a -0.001) | 0.168 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Norte | 442 | |viés| (unidade) | 0.101 | 0.076 | -0.026 (-0.038 a -0.015) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | região | Norte | 442 | ubRMSE | 0.083 | 0.080 | -0.003 (-0.007 a -0.000) | 0.210 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Norte | 435 | r | 0.446 | 0.379 | -0.066 (-0.102 a -0.030) | 0.011 | veto | veto |
| U2 | 2015–2023 | região | Norte | 442 | RMSE | 0.141 | 0.116 | -0.026 (-0.033 a -0.018) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | região | Nordeste | 172 | |viés| (unidade) | 0.030 | 0.032 | +0.002 (-0.005 a +0.006) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Nordeste | 172 | ubRMSE | 0.042 | 0.042 | -0.000 (-0.003 a +0.001) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Nordeste | 172 | r | 0.763 | 0.770 | +0.007 (-0.017 a +0.039) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Nordeste | 172 | RMSE | 0.058 | 0.058 | -0.001 (-0.003 a +0.003) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Centro-Oeste | 192 | |viés| (unidade) | 0.054 | 0.055 | +0.002 (-0.012 a +0.007) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Centro-Oeste | 192 | ubRMSE | 0.054 | 0.051 | -0.003 (-0.008 a +0.001) | 0.715 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Centro-Oeste | 192 | r | 0.672 | 0.678 | +0.001 (-0.056 a +0.051) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Centro-Oeste | 192 | RMSE | 0.084 | 0.083 | -0.000 (-0.010 a +0.009) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Sudeste | 112 | |viés| (unidade) | 0.051 | 0.052 | +0.000 (-0.007 a +0.009) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Sudeste | 112 | ubRMSE | 0.046 | 0.040 | -0.005 (-0.010 a -0.002) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | região | Sudeste | 112 | r | 0.705 | 0.737 | +0.032 (-0.006 a +0.087) | 0.800 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Sudeste | 112 | RMSE | 0.072 | 0.067 | -0.006 (-0.009 a +0.002) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Sul | 61 | |viés| (unidade) | 0.074 | 0.072 | -0.002 (-0.018 a +0.007) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Sul | 61 | ubRMSE | 0.058 | 0.055 | -0.004 (-0.007 a +0.003) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | região | Sul | 61 | r | 0.726 | 0.734 | +0.008 (-0.091 a +0.040) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | região | Sul | 61 | RMSE | 0.102 | 0.096 | -0.007 (-0.015 a +0.005) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | clima | semiárido | 90 | |viés| (unidade) | 0.028 | 0.031 | +0.003 (-0.006 a +0.009) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | semiárido | 90 | ubRMSE | 0.039 | 0.040 | +0.001 (-0.000 a +0.003) | 0.618 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | semiárido | 90 | r | 0.721 | 0.707 | -0.014 (-0.038 a +0.034) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | semiárido | 90 | RMSE | 0.054 | 0.054 | +0.000 (-0.002 a +0.005) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | subúmido seco | 66 | |viés| (unidade) | 0.047 | 0.047 | +0.001 (-0.009 a +0.008) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | subúmido seco | 66 | ubRMSE | 0.043 | 0.044 | +0.001 (-0.003 a +0.004) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | subúmido seco | 66 | r | 0.786 | 0.785 | -0.001 (-0.043 a +0.031) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | subúmido seco | 66 | RMSE | 0.065 | 0.065 | -0.000 (-0.008 a +0.007) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | subúmido úmido | 314 | |viés| (unidade) | 0.045 | 0.052 | +0.007 (+0.000 a +0.016) | 0.301 | aviso | neutro_pior |
| U2 | 2015–2023 | clima | subúmido úmido | 314 | ubRMSE | 0.048 | 0.044 | -0.005 (-0.007 a -0.002) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | clima | subúmido úmido | 314 | r | 0.713 | 0.737 | +0.024 (-0.007 a +0.047) | 0.804 | neutro | nao_inferior |
| U2 | 2015–2023 | clima | subúmido úmido | 314 | RMSE | 0.070 | 0.072 | +0.002 (-0.003 a +0.010) | 1.000 | neutro | neutro_pior |
| U2 | 2015–2023 | clima | úmido | 421 | |viés| (unidade) | 0.100 | 0.074 | -0.027 (-0.037 a -0.018) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | clima | úmido | 421 | ubRMSE | 0.084 | 0.079 | -0.005 (-0.010 a -0.002) | 0.032 | melhora | melhora |
| U2 | 2015–2023 | clima | úmido | 420 | r | 0.448 | 0.416 | -0.030 (-0.078 a +0.007) | 0.800 | aviso | aviso |
| U2 | 2015–2023 | clima | úmido | 421 | RMSE | 0.141 | 0.116 | -0.025 (-0.033 a -0.018) | 0.011 | melhora | melhora |
| U2 | 2015–2023 | clima | muito úmido | 88 | |viés| (unidade) | 0.103 | 0.072 | -0.040 (-0.051 a -0.015) | 0.040 | melhora | melhora |
| U2 | 2015–2023 | clima | muito úmido | 88 | ubRMSE | 0.079 | 0.078 | -0.001 (-0.004 a +0.003) | 1.000 | neutro | nao_inferior |
| U2 | 2015–2023 | clima | muito úmido | 82 | r | 0.495 | 0.369 | -0.131 (-0.173 a -0.037) | 0.030 | veto | veto |
| U2 | 2015–2023 | clima | muito úmido | 88 | RMSE | 0.138 | 0.111 | -0.028 (-0.037 a -0.016) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | Brasil | Brasil | 439 | KGE | 0.130 | 0.690 | +0.560 (+0.446 a +0.632) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | Brasil | Brasil | 439 | |viés| % | 43.827 | 17.288 | -26.539 (-29.909 a -23.185) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | Brasil | Brasil | 439 | NSE | 0.034 | 0.689 | +0.655 (+0.559 a +0.762) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | Brasil | Brasil | 439 | r | 0.787 | 0.899 | +0.111 (+0.092 a +0.130) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | Brasil | Brasil | 439 | RMSE | 29.974 | 16.904 | -13.070 (-16.636 a -10.544) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Norte | 34 | KGE | 0.213 | 0.715 | +0.502 (+0.284 a +0.590) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Norte | 34 | |viés| % | 48.449 | 14.468 | -33.981 (-47.874 a -10.216) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Norte | 34 | NSE | 0.017 | 0.742 | +0.725 (+0.411 a +0.996) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Norte | 34 | r | 0.815 | 0.907 | +0.092 (+0.063 a +0.134) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Norte | 34 | RMSE | 49.704 | 26.140 | -23.564 (-35.676 a -11.057) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Nordeste | 72 | KGE | 0.017 | 0.401 | +0.384 (+0.267 a +0.896) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Nordeste | 72 | |viés| % | 43.447 | 26.514 | -16.933 (-26.939 a -5.984) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Nordeste | 72 | NSE | -0.385 | 0.385 | +0.769 (+0.342 a +1.479) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Nordeste | 72 | r | 0.774 | 0.860 | +0.086 (+0.041 a +0.167) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Nordeste | 72 | RMSE | 13.606 | 10.320 | -3.286 (-6.644 a -2.157) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Centro-Oeste | 51 | KGE | -0.292 | 0.411 | +0.703 (+0.563 a +1.017) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Centro-Oeste | 51 | |viés| % | 65.384 | 29.190 | -36.194 (-49.062 a -29.461) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Centro-Oeste | 51 | NSE | -0.762 | 0.464 | +1.225 (+0.732 a +2.281) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Centro-Oeste | 51 | r | 0.714 | 0.853 | +0.139 (+0.096 a +0.194) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Centro-Oeste | 51 | RMSE | 25.158 | 15.090 | -10.068 (-12.804 a -7.303) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sudeste | 163 | KGE | 0.031 | 0.699 | +0.668 (+0.608 a +0.741) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sudeste | 163 | |viés| % | 43.895 | 17.268 | -26.627 (-34.957 a -16.894) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sudeste | 163 | NSE | -0.020 | 0.726 | +0.746 (+0.649 a +0.912) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sudeste | 163 | r | 0.828 | 0.908 | +0.081 (+0.064 a +0.102) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sudeste | 163 | RMSE | 27.532 | 13.470 | -14.062 (-17.789 a -11.460) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sul | 119 | KGE | 0.472 | 0.768 | +0.297 (+0.257 a +0.345) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sul | 119 | |viés| % | 39.767 | 13.223 | -26.544 (-29.622 a -21.818) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sul | 119 | NSE | 0.332 | 0.757 | +0.425 (+0.329 a +0.517) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sul | 119 | r | 0.759 | 0.906 | +0.148 (+0.121 a +0.212) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | região | Sul | 119 | RMSE | 47.443 | 25.488 | -21.954 (-27.001 a -15.595) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | semiárido | 11 | KGE | -0.679 | 0.180 | +0.859 (-0.217 a +1.365) | 0.181 | neutro | neutro_pior |
| B1 | 2019–2025 | clima | semiárido | 11 | |viés| % | 28.497 | 30.728 | +2.231 (-30.589 a +42.560) | 0.941 | neutro | neutro_pior |
| B1 | 2019–2025 | clima | semiárido | 11 | NSE | -1.123 | -0.206 | +0.917 (-0.136 a +4.805) | 0.100 | neutro | neutro_pior |
| B1 | 2019–2025 | clima | semiárido | 11 | r | 0.829 | 0.884 | +0.055 (+0.011 a +0.156) | 0.042 | melhora | melhora |
| B1 | 2019–2025 | clima | semiárido | 11 | RMSE | 11.957 | 7.205 | -4.752 (-9.359 a -1.462) | 0.015 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido seco | 42 | KGE | -0.200 | 0.446 | +0.646 (+0.200 a +1.818) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido seco | 42 | |viés| % | 46.038 | 20.336 | -25.703 (-41.517 a -9.612) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido seco | 42 | NSE | -0.747 | 0.416 | +1.163 (+0.367 a +3.277) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido seco | 42 | r | 0.813 | 0.864 | +0.052 (+0.026 a +0.069) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido seco | 42 | RMSE | 13.118 | 9.542 | -3.577 (-9.193 a -2.413) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido úmido | 235 | KGE | 0.001 | 0.645 | +0.644 (+0.576 a +0.712) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido úmido | 235 | |viés| % | 50.570 | 19.689 | -30.881 (-38.265 a -23.924) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido úmido | 235 | NSE | -0.098 | 0.658 | +0.756 (+0.658 a +0.895) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido úmido | 235 | r | 0.788 | 0.896 | +0.108 (+0.088 a +0.138) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | subúmido úmido | 235 | RMSE | 26.883 | 14.971 | -11.912 (-14.125 a -9.282) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | úmido | 143 | KGE | 0.465 | 0.755 | +0.289 (+0.257 a +0.379) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | úmido | 143 | |viés| % | 39.884 | 13.318 | -26.566 (-30.019 a -21.736) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | úmido | 143 | NSE | 0.349 | 0.759 | +0.410 (+0.341 a +0.536) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | úmido | 143 | r | 0.782 | 0.907 | +0.125 (+0.099 a +0.173) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | úmido | 143 | RMSE | 47.443 | 25.561 | -21.882 (-25.622 a -15.333) | 0.011 | melhora | melhora |
| B1 | 2019–2025 | clima | muito úmido | 8 | KGE | 0.461 | 0.770 | +0.310 (+0.126 a +0.634) | 0.011 | pequeno | pequeno |
| B1 | 2019–2025 | clima | muito úmido | 8 | |viés| % | 20.617 | 7.438 | -13.179 (-54.240 a -4.732) | 0.011 | pequeno | pequeno |
| B1 | 2019–2025 | clima | muito úmido | 8 | NSE | 0.103 | 0.738 | +0.636 (+0.396 a +2.186) | 0.011 | pequeno | pequeno |
| B1 | 2019–2025 | clima | muito úmido | 8 | r | 0.739 | 0.898 | +0.159 (+0.080 a +0.223) | 0.011 | pequeno | pequeno |
| B1 | 2019–2025 | clima | muito úmido | 8 | RMSE | 73.125 | 38.782 | -34.343 (-45.376 a -24.809) | 0.011 | pequeno | pequeno |
| B2 | 1961–1979 | Brasil | Brasil | 408 | KGE | 0.004 | 0.675 | +0.671 (+0.583 a +0.784) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | Brasil | Brasil | 408 | |viés| % | 42.022 | 15.268 | -26.755 (-31.570 a -22.247) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | Brasil | Brasil | 408 | NSE | -0.370 | 0.635 | +1.005 (+0.878 a +1.211) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | Brasil | Brasil | 408 | r | 0.689 | 0.874 | +0.185 (+0.156 a +0.229) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | Brasil | Brasil | 408 | RMSE | 35.717 | 17.808 | -17.909 (-20.104 a -15.270) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Norte | 19 | KGE | 0.187 | 0.644 | +0.458 (+0.044 a +0.627) | 0.025 | melhora | melhora |
| B2 | 1961–1979 | região | Norte | 19 | |viés| % | 40.443 | 20.956 | -19.486 (-51.469 a +2.418) | 0.142 | neutro | nao_inferior |
| B2 | 1961–1979 | região | Norte | 19 | NSE | -0.086 | 0.561 | +0.647 (+0.348 a +1.164) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Norte | 19 | r | 0.784 | 0.885 | +0.102 (+0.078 a +0.180) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Norte | 19 | RMSE | 42.946 | 28.015 | -14.931 (-29.335 a -3.775) | 0.015 | melhora | melhora |
| B2 | 1961–1979 | região | Nordeste | 72 | KGE | -0.603 | 0.290 | +0.893 (+0.466 a +1.555) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Nordeste | 72 | |viés| % | 65.201 | 34.543 | -30.658 (-38.666 a -11.886) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Nordeste | 72 | NSE | -1.588 | 0.094 | +1.682 (+0.729 a +9.734) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Nordeste | 72 | r | 0.625 | 0.812 | +0.187 (+0.098 a +0.461) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Nordeste | 72 | RMSE | 27.674 | 13.732 | -13.942 (-16.569 a -10.092) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Centro-Oeste | 41 | KGE | -0.055 | 0.598 | +0.653 (+0.544 a +0.816) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Centro-Oeste | 41 | |viés| % | 56.285 | 13.974 | -42.311 (-56.282 a -32.962) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Centro-Oeste | 41 | NSE | -0.602 | 0.500 | +1.102 (+0.820 a +1.291) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Centro-Oeste | 41 | r | 0.683 | 0.864 | +0.181 (+0.101 a +0.229) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Centro-Oeste | 41 | RMSE | 31.856 | 18.001 | -13.855 (-20.417 a -8.263) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sudeste | 173 | KGE | -0.167 | 0.680 | +0.847 (+0.717 a +0.943) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sudeste | 173 | |viés| % | 43.650 | 16.757 | -26.892 (-35.699 a -20.320) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sudeste | 173 | NSE | -0.558 | 0.645 | +1.203 (+1.023 a +1.635) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sudeste | 173 | r | 0.743 | 0.889 | +0.146 (+0.124 a +0.173) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sudeste | 173 | RMSE | 36.994 | 15.802 | -21.192 (-25.026 a -15.742) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sul | 103 | KGE | 0.437 | 0.770 | +0.333 (+0.251 a +0.374) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sul | 103 | |viés| % | 27.259 | 8.065 | -19.194 (-25.584 a -11.088) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sul | 103 | NSE | 0.066 | 0.735 | +0.669 (+0.523 a +0.815) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sul | 103 | r | 0.583 | 0.878 | +0.295 (+0.251 a +0.330) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | região | Sul | 103 | RMSE | 40.979 | 21.784 | -19.195 (-21.267 a -15.333) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | semiárido | 13 | KGE | -2.530 | -0.616 | +1.914 (+0.465 a +3.974) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | semiárido | 13 | |viés| % | 38.131 | 41.321 | +3.190 (-51.445 a +17.045) | 0.645 | aviso | aviso |
| B2 | 1961–1979 | clima | semiárido | 13 | NSE | -13.967 | -0.802 | +13.165 (+0.283 a +52.061) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | semiárido | 13 | r | 0.602 | 0.807 | +0.205 (+0.097 a +0.419) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | semiárido | 13 | RMSE | 27.929 | 11.955 | -15.974 (-27.228 a -7.477) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido seco | 40 | KGE | -0.813 | 0.487 | +1.300 (+0.588 a +1.980) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido seco | 40 | |viés| % | 48.765 | 20.301 | -28.464 (-47.636 a -8.360) | 0.042 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido seco | 40 | NSE | -4.274 | 0.427 | +4.700 (+0.941 a +14.470) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido seco | 40 | r | 0.764 | 0.876 | +0.111 (+0.041 a +0.180) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido seco | 40 | RMSE | 26.121 | 11.829 | -14.292 (-19.680 a -10.090) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido úmido | 231 | KGE | -0.123 | 0.653 | +0.776 (+0.678 a +0.843) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido úmido | 231 | |viés| % | 46.960 | 17.449 | -29.511 (-35.952 a -23.768) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido úmido | 231 | NSE | -0.558 | 0.600 | +1.158 (+0.982 a +1.441) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido úmido | 231 | r | 0.709 | 0.873 | +0.164 (+0.138 a +0.204) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | subúmido úmido | 231 | RMSE | 34.071 | 17.086 | -16.985 (-19.993 a -13.690) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | úmido | 121 | KGE | 0.427 | 0.769 | +0.341 (+0.272 a +0.417) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | úmido | 121 | |viés| % | 30.541 | 8.641 | -21.900 (-28.566 a -17.216) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | úmido | 121 | NSE | 0.041 | 0.735 | +0.694 (+0.544 a +0.847) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | úmido | 121 | r | 0.625 | 0.881 | +0.256 (+0.212 a +0.310) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | úmido | 121 | RMSE | 42.142 | 22.864 | -19.279 (-22.521 a -16.256) | 0.011 | melhora | melhora |
| B2 | 1961–1979 | clima | muito úmido | 3 | KGE | 0.204 | 0.650 | +0.446 (+0.150 a +0.537) | 0.011 | pequeno | pequeno |
| B2 | 1961–1979 | clima | muito úmido | 3 | |viés| % | 57.820 | 27.411 | -30.410 (-48.092 a -18.493) | 0.011 | pequeno | pequeno |
| B2 | 1961–1979 | clima | muito úmido | 3 | NSE | -0.696 | 0.630 | +1.326 (+0.426 a +1.477) | 0.011 | pequeno | pequeno |
| B2 | 1961–1979 | clima | muito úmido | 3 | r | 0.635 | 0.851 | +0.216 (+0.128 a +0.387) | 0.011 | pequeno | pequeno |
| B2 | 1961–1979 | clima | muito úmido | 3 | RMSE | 63.953 | 35.395 | -28.559 (-51.021 a -17.309) | 0.011 | pequeno | pequeno |
| T1 | 2020–2025 | Brasil | Brasil | 441 | |viés| % | 11.202 | 5.505 | -5.697 (-7.525 a -4.051) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | Brasil | Brasil | 441 | MAE | 139.476 | 78.300 | -61.176 (-73.207 a -50.259) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Norte | 34 | |viés| % | 16.078 | 7.125 | -8.952 (-15.365 a -4.260) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Norte | 34 | MAE | 247.899 | 171.372 | -76.527 (-169.171 a -5.972) | 0.050 | melhora | melhora |
| T1 | 2020–2025 | região | Nordeste | 74 | |viés| % | 18.046 | 4.059 | -13.986 (-18.119 a -8.651) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Nordeste | 74 | MAE | 179.719 | 50.341 | -129.379 (-180.747 a -90.146) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Centro-Oeste | 51 | |viés| % | 8.365 | 4.951 | -3.413 (-5.979 a -2.074) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Centro-Oeste | 51 | MAE | 116.017 | 76.448 | -39.569 (-95.624 a -33.493) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Sudeste | 163 | |viés| % | 9.418 | 6.316 | -3.102 (-4.832 a -1.207) | 0.040 | melhora | melhora |
| T1 | 2020–2025 | região | Sudeste | 163 | MAE | 122.889 | 72.443 | -50.446 (-63.349 a -35.013) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | região | Sul | 119 | |viés| % | 10.344 | 5.821 | -4.524 (-7.626 a -0.330) | 0.144 | neutro | nao_inferior |
| T1 | 2020–2025 | região | Sul | 119 | MAE | 141.387 | 97.070 | -44.317 (-66.903 a -25.840) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | clima | semiárido | 12 | |viés| % | 10.838 | 4.622 | -6.217 (-11.323 a +0.110) | 0.165 | neutro | nao_inferior |
| T1 | 2020–2025 | clima | semiárido | 12 | MAE | 106.291 | 44.239 | -62.052 (-113.011 a -18.875) | 0.033 | melhora | melhora |
| T1 | 2020–2025 | clima | subúmido seco | 42 | |viés| % | 10.037 | 4.164 | -5.873 (-12.677 a -4.300) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | clima | subúmido seco | 42 | MAE | 125.546 | 45.903 | -79.643 (-127.218 a -66.601) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | clima | subúmido úmido | 236 | |viés| % | 10.733 | 5.499 | -5.234 (-7.326 a -3.305) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | clima | subúmido úmido | 236 | MAE | 136.623 | 73.497 | -63.125 (-74.056 a -45.644) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | clima | úmido | 143 | |viés| % | 12.595 | 7.038 | -5.556 (-10.070 a +0.188) | 0.165 | neutro | nao_inferior |
| T1 | 2020–2025 | clima | úmido | 143 | MAE | 161.469 | 102.989 | -58.480 (-103.019 a -29.310) | 0.011 | melhora | melhora |
| T1 | 2020–2025 | clima | muito úmido | 8 | |viés| % | 15.563 | 9.033 | -6.530 (-17.681 a +7.592) | 0.445 | pequeno | pequeno |
| T1 | 2020–2025 | clima | muito úmido | 8 | MAE | 169.674 | 177.255 | +7.581 (-63.362 a +43.528) | 0.672 | pequeno | pequeno |
| U1 | 2026 | Brasil | Brasil | 980 | |viés| (unidade) | 0.063 | 0.054 | -0.008 (-0.016 a -0.001) | 0.256 | neutro | nao_inferior |
| U1 | 2026 | Brasil | Brasil | 980 | ubRMSE | 0.061 | 0.054 | -0.006 (-0.009 a -0.004) | 0.011 | melhora | melhora |
| U1 | 2026 | Brasil | Brasil | 978 | r | 0.661 | 0.693 | +0.032 (+0.005 a +0.057) | 0.085 | neutro | nao_inferior |
| U1 | 2026 | Brasil | Brasil | 980 | RMSE | 0.100 | 0.091 | -0.009 (-0.014 a -0.004) | 0.040 | melhora | melhora |
| U1 | 2026 | região | Norte | 443 | |viés| (unidade) | 0.087 | 0.070 | -0.018 (-0.033 a -0.005) | 0.099 | neutro | nao_inferior |
| U1 | 2026 | região | Norte | 443 | ubRMSE | 0.082 | 0.078 | -0.005 (-0.009 a -0.002) | 0.011 | melhora | melhora |
| U1 | 2026 | região | Norte | 441 | r | 0.500 | 0.439 | -0.061 (-0.105 a -0.032) | 0.011 | veto | veto |
| U1 | 2026 | região | Norte | 443 | RMSE | 0.130 | 0.111 | -0.019 (-0.026 a -0.011) | 0.011 | melhora | melhora |
| U1 | 2026 | região | Nordeste | 172 | |viés| (unidade) | 0.027 | 0.028 | +0.001 (-0.004 a +0.004) | 1.000 | neutro | neutro_pior |
| U1 | 2026 | região | Nordeste | 172 | ubRMSE | 0.041 | 0.039 | -0.001 (-0.003 a -0.000) | 0.060 | neutro | nao_inferior |
| U1 | 2026 | região | Nordeste | 172 | r | 0.790 | 0.811 | +0.021 (+0.006 a +0.037) | 0.072 | neutro | nao_inferior |
| U1 | 2026 | região | Nordeste | 172 | RMSE | 0.051 | 0.050 | -0.002 (-0.003 a +0.001) | 0.909 | neutro | nao_inferior |
| U1 | 2026 | região | Centro-Oeste | 192 | |viés| (unidade) | 0.048 | 0.053 | +0.006 (-0.010 a +0.013) | 1.000 | aviso | neutro_pior |
| U1 | 2026 | região | Centro-Oeste | 192 | ubRMSE | 0.056 | 0.047 | -0.009 (-0.011 a -0.004) | 0.011 | melhora | melhora |
| U1 | 2026 | região | Centro-Oeste | 192 | r | 0.663 | 0.716 | +0.053 (+0.025 a +0.078) | 0.016 | melhora | melhora |
| U1 | 2026 | região | Centro-Oeste | 192 | RMSE | 0.082 | 0.076 | -0.003 (-0.012 a +0.002) | 0.908 | neutro | nao_inferior |
| U1 | 2026 | região | Sudeste | 112 | |viés| (unidade) | 0.056 | 0.058 | +0.002 (-0.005 a +0.006) | 1.000 | neutro | neutro_pior |
| U1 | 2026 | região | Sudeste | 112 | ubRMSE | 0.050 | 0.040 | -0.010 (-0.013 a -0.007) | 0.011 | melhora | melhora |
| U1 | 2026 | região | Sudeste | 112 | r | 0.574 | 0.745 | +0.171 (+0.100 a +0.235) | 0.011 | melhora | melhora |
| U1 | 2026 | região | Sudeste | 112 | RMSE | 0.073 | 0.070 | -0.003 (-0.014 a -0.001) | 0.216 | neutro | nao_inferior |
| U1 | 2026 | região | Sul | 61 | |viés| (unidade) | 0.076 | 0.072 | -0.004 (-0.013 a +0.005) | 1.000 | neutro | nao_inferior |
| U1 | 2026 | região | Sul | 61 | ubRMSE | 0.060 | 0.060 | +0.000 (-0.006 a +0.005) | 0.745 | neutro | neutro_pior |
| U1 | 2026 | região | Sul | 61 | r | 0.789 | 0.768 | -0.020 (-0.072 a +0.010) | 0.297 | aviso | aviso |
| U1 | 2026 | região | Sul | 61 | RMSE | 0.105 | 0.099 | -0.006 (-0.011 a +0.001) | 0.700 | neutro | nao_inferior |
| U1 | 2026 | clima | semiárido | 90 | |viés| (unidade) | 0.025 | 0.024 | -0.001 (-0.008 a +0.004) | 1.000 | neutro | nao_inferior |
| U1 | 2026 | clima | semiárido | 90 | ubRMSE | 0.041 | 0.038 | -0.003 (-0.004 a -0.001) | 0.015 | melhora | melhora |
| U1 | 2026 | clima | semiárido | 90 | r | 0.770 | 0.801 | +0.032 (+0.002 a +0.049) | 0.092 | neutro | nao_inferior |
| U1 | 2026 | clima | semiárido | 90 | RMSE | 0.054 | 0.049 | -0.004 (-0.006 a -0.001) | 0.133 | neutro | nao_inferior |
| U1 | 2026 | clima | subúmido seco | 66 | |viés| (unidade) | 0.043 | 0.045 | +0.003 (-0.010 a +0.009) | 1.000 | neutro | neutro_pior |
| U1 | 2026 | clima | subúmido seco | 66 | ubRMSE | 0.044 | 0.040 | -0.004 (-0.009 a +0.000) | 0.147 | neutro | nao_inferior |
| U1 | 2026 | clima | subúmido seco | 66 | r | 0.767 | 0.793 | +0.025 (-0.005 a +0.050) | 0.297 | neutro | nao_inferior |
| U1 | 2026 | clima | subúmido seco | 66 | RMSE | 0.060 | 0.057 | -0.002 (-0.009 a +0.004) | 1.000 | neutro | neutro_pior |
| U1 | 2026 | clima | subúmido úmido | 314 | |viés| (unidade) | 0.039 | 0.047 | +0.008 (-0.001 a +0.020) | 0.588 | aviso | neutro_pior |
| U1 | 2026 | clima | subúmido úmido | 314 | ubRMSE | 0.047 | 0.042 | -0.005 (-0.009 a -0.003) | 0.011 | melhora | melhora |
| U1 | 2026 | clima | subúmido úmido | 314 | r | 0.699 | 0.748 | +0.049 (+0.025 a +0.082) | 0.011 | melhora | melhora |
| U1 | 2026 | clima | subúmido úmido | 314 | RMSE | 0.066 | 0.069 | +0.002 (-0.006 a +0.010) | 1.000 | neutro | neutro_pior |
| U1 | 2026 | clima | úmido | 421 | |viés| (unidade) | 0.091 | 0.069 | -0.022 (-0.033 a -0.012) | 0.011 | melhora | melhora |
| U1 | 2026 | clima | úmido | 421 | ubRMSE | 0.081 | 0.077 | -0.005 (-0.009 a -0.002) | 0.012 | melhora | melhora |
| U1 | 2026 | clima | úmido | 421 | r | 0.537 | 0.505 | -0.031 (-0.068 a +0.006) | 0.297 | aviso | aviso |
| U1 | 2026 | clima | úmido | 421 | RMSE | 0.131 | 0.112 | -0.019 (-0.026 a -0.013) | 0.011 | melhora | melhora |
| U1 | 2026 | clima | muito úmido | 89 | |viés| (unidade) | 0.086 | 0.052 | -0.034 (-0.064 a -0.019) | 0.011 | melhora | melhora |
| U1 | 2026 | clima | muito úmido | 89 | ubRMSE | 0.080 | 0.077 | -0.003 (-0.008 a -0.000) | 0.147 | neutro | nao_inferior |
| U1 | 2026 | clima | muito úmido | 87 | r | 0.435 | 0.311 | -0.121 (-0.156 a -0.026) | 0.028 | veto | veto |
| U1 | 2026 | clima | muito úmido | 89 | RMSE | 0.130 | 0.101 | -0.030 (-0.043 a -0.019) | 0.011 | melhora | melhora |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | Brasil | Brasil | 512 | |viés| % | 6.389 | 7.598 | +1.210 (-1.048 a +3.131) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | Brasil | Brasil | 512 | MAE | 70.691 | 101.834 | +31.143 (+15.385 a +45.697) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | Brasil | Brasil | 512 | r | 0.556 | 0.375 | -0.181 (-0.302 a -0.080) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | Brasil | Brasil | 512 | KGE | 0.451 | -0.549 | -1.000 (-1.167 a -0.734) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Norte | 38 | |viés| % | 17.756 | 14.474 | -3.282 (-7.826 a +1.675) | 1.000 | neutro | nao_inferior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Norte | 38 | MAE | 239.937 | 186.895 | -53.042 (-130.303 a +28.015) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Norte | 38 | r | 0.457 | 0.649 | +0.191 (+0.032 a +0.283) | 0.024 | melhora | melhora |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Norte | 38 | KGE | 0.277 | -0.128 | -0.406 (-0.693 a -0.072) | 0.021 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Nordeste | 84 | |viés| % | 8.392 | 10.804 | +2.411 (-2.457 a +6.143) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Nordeste | 84 | MAE | 91.738 | 120.310 | +28.572 (+11.420 a +52.933) | 0.035 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Nordeste | 84 | r | 0.761 | 0.829 | +0.068 (-0.016 a +0.240) | 0.339 | neutro | nao_inferior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Nordeste | 84 | KGE | 0.502 | 0.221 | -0.280 (-0.462 a -0.093) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Centro-Oeste | 59 | |viés| % | 2.775 | 3.401 | +0.626 (-3.794 a +2.970) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Centro-Oeste | 59 | MAE | 41.470 | 87.994 | +46.524 (+30.560 a +54.113) | 0.024 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Centro-Oeste | 59 | r | 0.563 | 0.437 | -0.126 (-0.252 a +0.013) | 0.264 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Centro-Oeste | 59 | KGE | 0.510 | -0.658 | -1.167 (-1.545 a -0.950) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sudeste | 193 | |viés| % | 4.668 | 7.921 | +3.253 (-0.478 a +4.799) | 0.765 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sudeste | 193 | MAE | 54.641 | 99.992 | +45.351 (+22.402 a +60.274) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sudeste | 193 | r | 0.557 | 0.278 | -0.279 (-0.483 a -0.065) | 0.042 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sudeste | 193 | KGE | 0.468 | -0.724 | -1.192 (-1.408 a -0.814) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sul | 138 | |viés| % | 7.475 | 7.719 | +0.244 (-5.399 a +7.051) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sul | 138 | MAE | 76.358 | 102.546 | +26.189 (-26.156 a +68.489) | 1.000 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sul | 138 | r | 0.468 | 0.180 | -0.288 (-0.628 a -0.111) | 0.020 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | região | Sul | 138 | KGE | 0.386 | -0.770 | -1.156 (-1.444 a -0.776) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | semiárido | 15 | |viés| % | 12.458 | 5.310 | -7.148 (-11.822 a +1.812) | 1.000 | neutro | nao_inferior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | semiárido | 15 | MAE | 99.794 | 72.215 | -27.579 (-51.819 a +19.682) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | semiárido | 15 | r | 0.785 | 0.761 | -0.024 (-0.363 a +0.108) | 0.899 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | semiárido | 15 | KGE | 0.511 | 0.497 | -0.014 (-0.628 a +0.198) | 0.831 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido seco | 50 | |viés| % | 8.392 | 6.506 | -1.886 (-5.615 a +1.498) | 1.000 | neutro | nao_inferior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido seco | 50 | MAE | 79.583 | 96.807 | +17.225 (-11.542 a +42.582) | 1.000 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido seco | 50 | r | 0.579 | 0.632 | +0.053 (-0.075 a +0.267) | 0.718 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido seco | 50 | KGE | 0.382 | 0.023 | -0.359 (-0.532 a -0.089) | 0.072 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido úmido | 273 | |viés| % | 4.652 | 6.965 | +2.313 (-0.200 a +4.146) | 0.710 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido úmido | 273 | MAE | 54.342 | 100.678 | +46.336 (+34.688 a +57.734) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido úmido | 273 | r | 0.577 | 0.377 | -0.199 (-0.356 a -0.080) | 0.020 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | subúmido úmido | 273 | KGE | 0.501 | -0.646 | -1.147 (-1.318 a -0.906) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | úmido | 166 | |viés| % | 8.845 | 8.977 | +0.133 (-6.474 a +6.795) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | úmido | 166 | MAE | 90.769 | 106.863 | +16.094 (-45.387 a +72.595) | 1.000 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | úmido | 166 | r | 0.480 | 0.257 | -0.223 (-0.473 a -0.078) | 0.054 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | úmido | 166 | KGE | 0.402 | -0.575 | -0.977 (-1.239 a -0.571) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | muito úmido | 8 | |viés| % | 27.730 | 29.485 | +1.755 (+0.383 a +18.075) | 0.011 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | muito úmido | 8 | MAE | 426.371 | 451.541 | +25.170 (+3.088 a +222.509) | 0.036 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | muito úmido | 8 | r | 0.328 | 0.459 | +0.131 (+0.039 a +0.392) | 0.070 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 1981–2000 | clima | muito úmido | 8 | KGE | 0.241 | -1.367 | -1.608 (-3.377 a -0.694) | 0.011 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | Brasil | Brasil | 512 | |viés| % | 5.399 | 6.278 | +0.879 (-0.731 a +2.687) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | Brasil | Brasil | 512 | MAE | 57.201 | 91.772 | +34.572 (+17.712 a +44.258) | 0.012 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | Brasil | Brasil | 512 | r | 0.623 | 0.385 | -0.238 (-0.330 a -0.178) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | Brasil | Brasil | 512 | KGE | 0.511 | -0.475 | -0.986 (-1.226 a -0.820) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Norte | 38 | |viés| % | 13.963 | 11.132 | -2.830 (-7.538 a +1.751) | 1.000 | neutro | nao_inferior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Norte | 38 | MAE | 183.913 | 135.361 | -48.552 (-111.459 a +23.935) | 0.940 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Norte | 38 | r | 0.553 | 0.391 | -0.162 (-0.341 a +0.219) | 1.000 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Norte | 38 | KGE | 0.357 | -0.135 | -0.492 (-0.813 a -0.308) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Nordeste | 84 | |viés| % | 5.603 | 8.040 | +2.437 (-0.768 a +5.657) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Nordeste | 84 | MAE | 65.701 | 114.999 | +49.298 (+25.493 a +68.300) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Nordeste | 84 | r | 0.713 | 0.567 | -0.146 (-0.252 a +0.009) | 0.244 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Nordeste | 84 | KGE | 0.512 | 0.077 | -0.435 (-0.621 a -0.257) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Centro-Oeste | 59 | |viés| % | 3.661 | 4.381 | +0.721 (-1.729 a +3.042) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Centro-Oeste | 59 | MAE | 38.057 | 73.559 | +35.502 (+19.275 a +48.079) | 0.025 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Centro-Oeste | 59 | r | 0.851 | 0.349 | -0.503 (-0.660 a -0.371) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Centro-Oeste | 59 | KGE | 0.730 | -0.199 | -0.929 (-1.068 a -0.773) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sudeste | 193 | |viés| % | 4.647 | 6.190 | +1.543 (-0.136 a +3.242) | 0.639 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sudeste | 193 | MAE | 52.262 | 93.162 | +40.901 (+31.647 a +50.970) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sudeste | 193 | r | 0.583 | 0.360 | -0.224 (-0.352 a -0.147) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sudeste | 193 | KGE | 0.518 | -0.629 | -1.147 (-1.341 a -0.829) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sul | 138 | |viés| % | 7.450 | 5.750 | -1.700 (-9.220 a +5.399) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sul | 138 | MAE | 72.528 | 66.721 | -5.808 (-75.749 a +50.993) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sul | 138 | r | 0.544 | 0.332 | -0.212 (-0.432 a -0.056) | 0.030 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | região | Sul | 138 | KGE | 0.401 | -1.354 | -1.755 (-2.110 a -1.077) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | semiárido | 15 | |viés| % | 3.669 | 2.052 | -1.617 (-7.318 a +7.483) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | semiárido | 15 | MAE | 51.075 | 65.572 | +14.497 (-31.614 a +43.012) | 0.981 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | semiárido | 15 | r | 0.810 | 0.628 | -0.182 (-0.384 a +0.101) | 1.000 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | semiárido | 15 | KGE | 0.656 | 0.451 | -0.204 (-0.397 a +0.052) | 0.250 | aviso | aviso |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido seco | 50 | |viés| % | 4.223 | 4.491 | +0.269 (-1.405 a +3.854) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido seco | 50 | MAE | 49.635 | 83.301 | +33.666 (+20.855 a +52.060) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido seco | 50 | r | 0.730 | 0.565 | -0.164 (-0.295 a -0.058) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido seco | 50 | KGE | 0.593 | 0.198 | -0.395 (-0.563 a -0.165) | 0.018 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido úmido | 273 | |viés| % | 4.647 | 6.052 | +1.405 (+0.033 a +2.727) | 0.450 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido úmido | 273 | MAE | 52.851 | 92.651 | +39.800 (+30.321 a +48.187) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido úmido | 273 | r | 0.639 | 0.350 | -0.290 (-0.419 a -0.201) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | subúmido úmido | 273 | KGE | 0.551 | -0.489 | -1.040 (-1.273 a -0.836) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | úmido | 166 | |viés| % | 10.265 | 7.757 | -2.507 (-8.917 a +5.172) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | úmido | 166 | MAE | 111.649 | 94.906 | -16.744 (-72.644 a +53.733) | 1.000 | neutro | neutro_pior |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | úmido | 166 | r | 0.532 | 0.372 | -0.160 (-0.302 a -0.047) | 0.030 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | úmido | 166 | KGE | 0.378 | -0.903 | -1.280 (-1.784 a -0.832) | 0.011 | veto | veto |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | muito úmido | 8 | |viés| % | 24.165 | 30.229 | +6.064 (+4.297 a +14.786) | 0.011 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | muito úmido | 8 | MAE | 375.829 | 442.733 | +66.904 (+58.497 a +190.232) | 0.011 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | muito úmido | 8 | r | 0.103 | 0.055 | -0.048 (-0.317 a +0.319) | 1.000 | pequeno | pequeno |
| T4 GLEAM (CAMELS-BR) | 2001–2018 | clima | muito úmido | 8 | KGE | -0.082 | -4.084 | -4.003 (-6.460 a -1.582) | 0.011 | pequeno | pequeno |
| T4 MOD16 | 2001–2018 | Brasil | Brasil | 512 | |viés| % | 15.940 | 17.742 | +1.801 (-0.611 a +3.284) | 0.840 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | Brasil | Brasil | 512 | MAE | 166.643 | 181.127 | +14.484 (-4.879 a +33.906) | 0.888 | aviso | aviso |
| T4 MOD16 | 2001–2018 | Brasil | Brasil | 512 | r | 0.361 | 0.248 | -0.112 (-0.251 a -0.014) | 0.217 | aviso | aviso |
| T4 MOD16 | 2001–2018 | Brasil | Brasil | 512 | KGE | 0.127 | -0.400 | -0.526 (-0.922 a -0.261) | 0.011 | veto | veto |
| T4 MOD16 | 2001–2018 | região | Norte | 38 | |viés| % | 20.400 | 16.102 | -4.297 (-11.176 a +1.429) | 0.840 | neutro | nao_inferior |
| T4 MOD16 | 2001–2018 | região | Norte | 38 | MAE | 284.184 | 225.244 | -58.941 (-149.254 a +30.786) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | região | Norte | 38 | r | 0.070 | -0.051 | -0.121 (-0.341 a +0.144) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Norte | 38 | KGE | -0.218 | -0.488 | -0.270 (-0.948 a +0.222) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Nordeste | 84 | |viés| % | 22.436 | 19.179 | -3.257 (-8.246 a +0.329) | 0.656 | neutro | nao_inferior |
| T4 MOD16 | 2001–2018 | região | Nordeste | 84 | MAE | 232.798 | 221.665 | -11.133 (-55.907 a +30.103) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | região | Nordeste | 84 | r | 0.649 | 0.503 | -0.146 (-0.293 a -0.023) | 0.126 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Nordeste | 84 | KGE | 0.408 | -0.487 | -0.895 (-1.369 a -0.249) | 0.018 | veto | veto |
| T4 MOD16 | 2001–2018 | região | Centro-Oeste | 59 | |viés| % | 18.564 | 20.468 | +1.904 (-3.894 a +7.710) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | região | Centro-Oeste | 59 | MAE | 151.616 | 174.825 | +23.209 (-32.378 a +60.069) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Centro-Oeste | 59 | r | 0.441 | 0.125 | -0.317 (-0.534 a -0.056) | 0.152 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Centro-Oeste | 59 | KGE | 0.072 | -0.004 | -0.076 (-0.292 a +0.160) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Sudeste | 193 | |viés| % | 13.777 | 17.368 | +3.591 (+1.223 a +4.999) | 0.060 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Sudeste | 193 | MAE | 136.387 | 173.874 | +37.487 (+16.025 a +53.576) | 0.011 | veto | veto |
| T4 MOD16 | 2001–2018 | região | Sudeste | 193 | r | 0.310 | 0.302 | -0.008 (-0.156 a +0.169) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | região | Sudeste | 193 | KGE | 0.189 | -0.588 | -0.777 (-1.183 a -0.372) | 0.011 | veto | veto |
| T4 MOD16 | 2001–2018 | região | Sul | 138 | |viés| % | 14.680 | 16.274 | +1.594 (-2.817 a +6.507) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | região | Sul | 138 | MAE | 156.592 | 159.507 | +2.915 (-34.397 a +53.363) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | região | Sul | 138 | r | 0.299 | 0.084 | -0.215 (-0.402 a +0.029) | 0.510 | aviso | aviso |
| T4 MOD16 | 2001–2018 | região | Sul | 138 | KGE | 0.054 | -0.401 | -0.455 (-2.062 a -0.075) | 0.080 | aviso | aviso |
| T4 MOD16 | 2001–2018 | clima | semiárido | 15 | |viés| % | 15.551 | 17.666 | +2.115 (-2.028 a +9.721) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | semiárido | 15 | MAE | 114.561 | 161.213 | +46.652 (-8.700 a +102.540) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | clima | semiárido | 15 | r | 0.621 | 0.629 | +0.008 (-0.028 a +0.141) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | semiárido | 15 | KGE | 0.481 | 0.460 | -0.021 (-0.787 a +0.215) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | subúmido seco | 50 | |viés| % | 17.940 | 18.210 | +0.270 (-5.006 a +3.184) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | subúmido seco | 50 | MAE | 148.807 | 161.481 | +12.674 (-24.154 a +41.880) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | clima | subúmido seco | 50 | r | 0.473 | 0.534 | +0.061 (-0.114 a +0.165) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | subúmido seco | 50 | KGE | 0.360 | 0.025 | -0.334 (-0.897 a -0.057) | 0.080 | aviso | aviso |
| T4 MOD16 | 2001–2018 | clima | subúmido úmido | 273 | |viés| % | 15.453 | 17.737 | +2.284 (+0.156 a +4.259) | 0.396 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | subúmido úmido | 273 | MAE | 154.388 | 176.791 | +22.403 (+7.006 a +42.057) | 0.081 | aviso | aviso |
| T4 MOD16 | 2001–2018 | clima | subúmido úmido | 273 | r | 0.356 | 0.279 | -0.077 (-0.212 a +0.056) | 1.000 | aviso | aviso |
| T4 MOD16 | 2001–2018 | clima | subúmido úmido | 273 | KGE | 0.121 | -0.384 | -0.504 (-0.939 a -0.215) | 0.014 | veto | veto |
| T4 MOD16 | 2001–2018 | clima | úmido | 166 | |viés| % | 16.829 | 16.859 | +0.030 (-5.885 a +3.585) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | úmido | 166 | MAE | 181.846 | 183.110 | +1.264 (-72.796 a +44.679) | 1.000 | neutro | neutro_pior |
| T4 MOD16 | 2001–2018 | clima | úmido | 166 | r | 0.305 | 0.065 | -0.240 (-0.400 a -0.068) | 0.020 | veto | veto |
| T4 MOD16 | 2001–2018 | clima | úmido | 166 | KGE | 0.065 | -0.874 | -0.938 (-1.961 a -0.190) | 0.011 | veto | veto |
| T4 MOD16 | 2001–2018 | clima | muito úmido | 8 | |viés| % | 16.273 | 25.168 | +8.896 (+5.230 a +19.094) | 0.011 | pequeno | pequeno |
| T4 MOD16 | 2001–2018 | clima | muito úmido | 8 | MAE | 229.098 | 334.516 | +105.419 (+70.648 a +265.732) | 0.011 | pequeno | pequeno |
| T4 MOD16 | 2001–2018 | clima | muito úmido | 8 | r | 0.223 | -0.318 | -0.541 (-1.042 a -0.307) | 0.011 | pequeno | pequeno |
| T4 MOD16 | 2001–2018 | clima | muito úmido | 8 | KGE | -0.022 | -1.061 | -1.039 (-2.604 a -0.880) | 0.011 | pequeno | pequeno |

Classes: **melhora** (IC inteiro do lado bom e p de Holm < 0,05); **nao_inferior** (estimativa do lado bom e limite do IC abaixo da margem; o IC é o de 95% do D37, sem ajuste de Holm); **neutro_pior** (estimativa do lado ruim sem passar a margem, ou IC largo); **aviso** (piora estimada acima da margem, IC cruza o zero); **veto** (piora acima da margem com IC inteiro do lado ruim e p de Holm < 0,05); **pequeno** (< 10 unidades: segue a classe de clima, D35 emenda 1 item D).
