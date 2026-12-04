# SAB: resultados detalhados dos testes da madrugada de 04/12/2026

Montado em 04/12/2026, ~07h00 (Brasília), a pedido do responsável ("Quero todos os resultados detalhados dos últimos testes"). Só leitura: nada foi gravado em asset. Todos os caminhos são do branch `validacoes-2` de `adaojunior0909-85/sab-pedidos`.

Como ler: "Mudança" = depois − antes, mediana das estações/bacias/pontos, IC 95% por bootstrap (1.000 sorteios, semente 20261201). Situações do D35: **melhora** (IC inteiro do lado bom), **neutro**, **aviso**, **veto** (piora além da margem com IC inteiro do lado ruim), **pequeno** (n < 10). Margens: \|viés\| 3 pontos, KGE 0,05, detecção 3 pontos, erro do p99 3 pontos.

## Resumo

| Teste | Terminou | Resultado | Decisão pela regra fixada antes |
|---|---|---|---|
| M2 com recuo (M2r), escoamento | 01h41 | Brasil \|viés\| 35,9% → 25,8% (−10,1; IC −16,1 a −5,5) nas 240 bacias de 2026 | **Entra o M2r** (recuo para o M0 no Parnaíba) |
| M2 nos pixels da grade (m2_pixels) | 06h41 | 12,0% dos pixel-meses cortados pela física (limite 5%); 7,0% no limite do modelo (limite 5%); Nordeste em direção oposta às bacias | **Não passa**: o asset do M2 no SAB_SIM não sai; vai ao responsável |
| F2, F2o, F2r (fusão com a ANA) | 02h36 | Nenhum passa na metade de escolha (\|viés\| mensal do Brasil sem IC inteiro do lado bom) | **Fica o F0 com aviso** (muda a decisão de 01h29) |
| Extremos QM, QMc, LOCI | 02h36 | QMc: erro do p99 37,2% → 31,6% (−5,7; IC −7,2 a −4,2), \|viés\| neutro | **Entra o QMc** |
| Degrau de 2015 (umidade do solo) | 01h41 | +0,0043 m³/m³, dentro do que os anos-placebo dão (até 0,0072) | 2015 **não é especial**; o lado é o GLDAS |
| Viés seco contra o GLDAS | 01h41 | Brasil −0,037 m³/m³; NE −0,071, CO −0,070, SE −0,073; Norte e Sul ~0 | Tratamento só testado contra o SMAP (falta rodar) |
| Porosidade grade × ponto | 01h18 | Grade − ponto: mediana −0,001 m³/m³ | Mesmo teto: o U0T não depende da escala |
| K7 (Tmax do GFS corrigida) | 01h41 (fim da sequência) | 4 de 7 números reproduzem | Diferença máxima nacional menor que a do roteiro (2,3 e 1,95 °C × 2,9 e 2,6) |
| MODIS (resolução, opções 1 e 2) | rodando | 12 das 24 exportações na resolução nativa falharam por falta de memória no Earth Engine | Precisa de correção (pedaços menores) |

## 1. Escoamento: M2 com recuo (M2r)

Arquivos: `pesquisa/resultados_sab_v2/TRATAMENTO_M2.md`, `TRATAMENTO_M2.csv`, `TRATAMENTO_M2r.csv`; base pelo D35: `D35_SAB_V2.md`, `D35_M2.csv`.

### 1a. Escolha do recuo (teste V4, vazão da ANA 2019–2025)

| Região hidrográfica | Bacias | Mudança do \|viés\| (pontos) | Mudança do KGE | Recuo |
|---|---|---|---|---|
| amazon | 21 | −7,6 | +0,104 | não |
| e_atlantic | 38 | −15,1 | +0,241 | não |
| eastern_ne_atlantic | 6 | −16,3 | +0,153 | não |
| paraguay | 1 | −32,7 | +0,412 | menos de 5 bacias |
| parana | 122 | −14,7 | +0,239 | não |
| **parnaiba** | 9 | **+13,9** | +0,366 | **sim** |
| s_atlantic | 37 | −11,0 | +0,094 | não |
| sao_francisco | 44 | −17,2 | +0,708 | não |
| se_atlantic | 72 | −10,1 | +0,279 | não |
| tocantins-araguaia | 28 | −25,2 | +0,240 | não |
| uruguay | 36 | −9,1 | +0,004 | não |
| western_ne_atlantic | 25 | −14,5 | +0,694 | não |

### 1b. M2 × M0 no V4 (439 bacias, KGE e \|viés\| por região e clima)

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 439 | KGE | 0.449 | 0.675 | +0.225 (+0.196 a +0.261) | melhora |
| Brasil | Brasil | 439 | \|viés\| % | 29.867 | 17.413 | -12.454 (-14.323 a -10.028) | melhora |
| regiao | Norte | 34 | KGE | 0.562 | 0.730 | +0.168 (+0.069 a +0.260) | melhora |
| regiao | Norte | 34 | \|viés\| % | 26.734 | 14.468 | -12.266 (-17.193 a -0.295) | melhora |
| regiao | Nordeste | 72 | KGE | 0.091 | 0.332 | +0.242 (+0.026 a +0.566) | melhora |
| regiao | Nordeste | 72 | \|viés\| % | 36.730 | 29.506 | -7.224 (-18.557 a +2.205) | neutro |
| regiao | Centro-Oeste | 51 | KGE | 0.288 | 0.596 | +0.308 (+0.186 a +0.343) | melhora |
| regiao | Centro-Oeste | 51 | \|viés\| % | 52.686 | 29.190 | -23.496 (-29.436 a -15.418) | melhora |
| regiao | Sudeste | 163 | KGE | 0.369 | 0.719 | +0.350 (+0.261 a +0.415) | melhora |
| regiao | Sudeste | 163 | \|viés\| % | 28.552 | 17.268 | -11.285 (-16.550 a -7.680) | melhora |
| regiao | Sul | 119 | KGE | 0.628 | 0.730 | +0.102 (+0.065 a +0.137) | melhora |
| regiao | Sul | 119 | \|viés\| % | 24.828 | 13.223 | -11.605 (-14.686 a -8.756) | melhora |
| clima | semiárido | 11 | KGE | -0.328 | 0.093 | +0.421 (-0.310 a +1.322) | neutro |
| clima | semiárido | 11 | \|viés\| % | 31.128 | 30.728 | -0.400 (-11.097 a +14.792) | neutro |
| clima | subúmido seco | 42 | KGE | -0.283 | 0.441 | +0.724 (+0.203 a +1.177) | melhora |
| clima | subúmido seco | 42 | \|viés\| % | 38.537 | 19.563 | -18.975 (-26.655 a -4.239) | melhora |
| clima | subúmido úmido | 235 | KGE | 0.369 | 0.665 | +0.295 (+0.237 a +0.344) | melhora |
| clima | subúmido úmido | 235 | \|viés\| % | 35.154 | 20.320 | -14.834 (-17.774 a -10.154) | melhora |
| clima | úmido | 143 | KGE | 0.605 | 0.730 | +0.126 (+0.086 a +0.175) | melhora |
| clima | úmido | 143 | \|viés\| % | 24.052 | 13.318 | -10.734 (-14.486 a -7.040) | melhora |
| clima | muito úmido | 8 | KGE | 0.655 | 0.791 | +0.137 (+0.060 a +0.225) | pequeno |
| clima | muito úmido | 8 | \|viés\| % | 10.633 | 7.438 | -3.195 (-30.406 a +0.351) | pequeno |

### 1c. Conferência em 2026 (240 bacias do D33): M2r × M0

| Estrato | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 240 | \|viés\| % | 35.86 | 25.81 | -10.05 (-16.14 a -5.50) | melhora |
| Norte | 20 | \|viés\| % | 29.42 | 25.49 | -3.93 (-13.48 a +3.80) | neutro |
| Nordeste | 61 | \|viés\| % | 46.12 | 34.65 | -11.47 (-24.88 a +3.55) | neutro |
| Centro-Oeste | 32 | \|viés\| % | 50.96 | 28.11 | -22.85 (-31.57 a -15.78) | melhora |
| Sudeste | 87 | \|viés\| % | 24.17 | 17.62 | -6.56 (-15.42 a -0.17) | melhora |
| Sul | 40 | \|viés\| % | 41.46 | 36.61 | -4.85 (-11.15 a +9.91) | neutro |
| semiárido | 10 | \|viés\| % | 55.54 | 43.31 | -12.23 (-41.25 a +9.38) | neutro |
| subúmido seco | 35 | \|viés\| % | 59.53 | 35.74 | -23.78 (-34.27 a -1.33) | melhora |
| subúmido úmido | 128 | \|viés\| % | 32.72 | 21.75 | -10.97 (-17.86 a -3.36) | melhora |
| úmido | 66 | \|viés\| % | 29.79 | 26.98 | -2.81 (-11.81 a +7.77) | neutro |
| muito úmido | 1 | \|viés\| % | 54.23 | 12.56 | -41.67 (-41.67 a -41.67) | pequeno |
| amazon | 10 | \|viés\| % | 27.42 | 23.76 | -3.65 (-35.64 a +0.50) | neutro |
| e_atlantic | 27 | \|viés\| % | 37.12 | 29.66 | -7.45 (-29.27 a +6.71) | neutro |
| eastern_ne_atlantic | 6 | \|viés\| % | 58.00 | 37.13 | -20.87 (-33.89 a +3.34) | pequeno |
| parana | 32 | \|viés\| % | 44.78 | 24.55 | -20.23 (-31.72 a -5.70) | melhora |
| parnaiba | 9 | \|viés\| % | 50.68 | 50.68 | +0.00 (+0.00 a +0.00) | pequeno |
| s_atlantic | 15 | \|viés\| % | 25.08 | 22.48 | -2.61 (-7.88 a +17.66) | neutro |
| sao_francisco | 28 | \|viés\| % | 68.75 | 31.95 | -36.79 (-49.07 a -20.76) | melhora |
| se_atlantic | 47 | \|viés\| % | 19.24 | 12.56 | -6.69 (-12.06 a +4.08) | neutro |
| tocantins-araguaia | 17 | \|viés\| % | 43.72 | 31.22 | -12.50 (-25.09 a -2.98) | melhora |
| uruguay | 26 | \|viés\| % | 52.66 | 39.61 | -13.04 (-19.49 a -8.21) | melhora |
| western_ne_atlantic | 23 | \|viés\| % | 21.26 | 27.36 | +6.10 (-33.38 a +22.77) | aviso |

Ressalva: o D33 de 2026 já tinha sido lido no agregado; o recuo foi escolhido só no V4. Aviso em western_ne_atlantic (+6,1 pontos, IC −33,4 a +22,8).

## 2. M2 nos pixels da grade (m2_pixels)

Arquivos: `pesquisa/resultados_sab_v2/M2_PIXELS.md`, dados em `pesquisa/resultados_sab_v2/m2_pixels/` (amostra, estáticos, uso da terra, `mensal/1991–2026`, `pixel_mes_2026.csv`). 922 pixels de 0,1°, meses 1 a 11 de 2026, M2 treinado no CAMELS 1961–2018. Rodou em 86 min (05h15–06h41).

| Região | Pixels | Pixel-meses | M0 (mm/mês, mediana) | M2 | Mudança M2 − M0 | Bacias 2026: M2 − M0 (viés %) | Mesma direção? | Cortados | No limite |
|---|---|---|---|---|---|---|---|---|---|
| Norte | 199 | 1990 | 37.2 | 50.6 | +4.1 | +3.5 | sim | 15.8% | 2.4% |
| Nordeste | 200 | 1999 | 0.8 | 0.9 | +0.0 | -7.0 | não | 6.2% | 10.0% |
| Centro-Oeste | 200 | 2000 | 3.8 | 8.1 | +1.5 | +18.6 | sim | 19.1% | 9.8% |
| Sudeste | 200 | 2000 | 8.3 | 17.8 | +3.8 | +2.8 | sim | 14.1% | 10.0% |
| Sul | 122 | 1220 | 39.1 | 40.7 | +4.5 | +9.3 | sim | 0.6% | 0.3% |

- (a) Pixel-meses cortados pela física (M2 > precipitação): **12,0%** (limite 5%). Pior no Centro-Oeste (19,1%) e no Norte (15,8%).
- (b) Fator no limite do modelo (|ln| = ln 4): **7,0%** (limite 5%). Nordeste, Centro-Oeste e Sudeste perto de 10%.
- (c) Direção igual à das bacias de 2026: sim em 4 regiões; **não no Nordeste** (pixels +0,0 mm/mês, bacias −7,0%).

**Decisão (emenda 5):** não passa nas conferências (a) e (b), nem na (c) do Nordeste. O asset do M2 no SAB_SIM não é feito; o M2r continua válido nas bacias, mas não na grade como está.

## 3. Precipitação: F2, F2o e F2r (fusão com a ANA)

Arquivos: `pesquisa/resultados_sab_v2/TRATAMENTO_F2_EXTREMOS.md` (escolha), `D35_F2.csv` (amostra inteira).

### 3a. Metade de escolha (342 automáticas do INMET, semente 20261204)

| Candidato | Passa? | Motivo | Correlação diária mediana |
|---|---|---|---|
| F2 | não | \|viés\| mensal do Brasil não melhora com IC inteiro do lado bom | 0,593 |
| F2o (ocorrência do F0) | não | idem | 0,582 |
| F2r (recuo do F0 por região) | não | idem; nenhuma região teve veto na detecção nesta metade, então F2r = F2 | 0,593 |

**Decisão (emenda 5, item F):** fica o **F0 com aviso**.

Quadros por região da metade de escolha (gerados às 07h03 pela tarefa `sab_v2_f2_escolha`; `TRATAMENTO_F2_ESCOLHA.md` e `TRATAMENTO_F2_escolha_<candidato>.csv`). O F2r é igual ao F2 nesta metade (nenhuma região teve veto na detecção).

**F2** (metade de escolha, 342 automáticas)

| Região | n | Métrica | F0 | F2 | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| Brasil | 337 | \|viés\| % | 9.98 | 9.07 | -0.91 (-2.30 a +0.01) | neutro |
| Brasil | 337 | detecção % | 80.95 | 82.88 | +1.93 (+0.49 a +2.90) | melhora |
| Norte | 44 | \|viés\| % | 6.18 | 5.91 | -0.27 (-1.62 a +1.03) | neutro |
| Norte | 44 | detecção % | 86.39 | 84.83 | -1.56 (-3.07 a +0.36) | neutro |
| Nordeste | 73 | \|viés\| % | 12.85 | 9.99 | -2.86 (-6.93 a +0.00) | neutro |
| Nordeste | 73 | detecção % | 78.34 | 75.27 | -3.07 (-6.81 a +0.00) | aviso |
| Centro-Oeste | 70 | \|viés\| % | 13.98 | 12.02 | -1.96 (-5.63 a -0.10) | melhora |
| Centro-Oeste | 70 | detecção % | 81.58 | 79.82 | -1.76 (-4.55 a +0.01) | neutro |
| Sudeste | 76 | \|viés\| % | 7.86 | 8.14 | +0.29 (-2.45 a +1.55) | neutro |
| Sudeste | 76 | detecção % | 81.42 | 85.65 | +4.23 (+2.22 a +5.49) | melhora |
| Sul | 74 | \|viés\| % | 9.45 | 8.45 | -1.00 (-2.90 a +2.46) | neutro |
| Sul | 74 | detecção % | 76.77 | 85.49 | +8.71 (+4.91 a +10.65) | melhora |

**F2o** (metade de escolha, 342 automáticas)

| Região | n | Métrica | F0 | F2o | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| Brasil | 337 | \|viés\| % | 9.98 | 16.65 | +6.67 (+4.84 a +8.99) | veto |
| Brasil | 337 | detecção % | 80.95 | 89.34 | +8.39 (+7.32 a +9.29) | melhora |
| Norte | 44 | \|viés\| % | 6.18 | 6.51 | +0.33 (-1.22 a +3.64) | neutro |
| Norte | 44 | detecção % | 86.39 | 87.79 | +1.40 (+0.34 a +3.62) | melhora |
| Nordeste | 73 | \|viés\| % | 12.85 | 18.21 | +5.36 (+0.81 a +10.54) | veto |
| Nordeste | 73 | detecção % | 78.34 | 85.37 | +7.02 (+3.42 a +10.20) | melhora |
| Centro-Oeste | 70 | \|viés\| % | 13.98 | 23.96 | +9.98 (+5.39 a +14.05) | veto |
| Centro-Oeste | 70 | detecção % | 81.58 | 87.35 | +5.77 (+2.80 a +8.17) | melhora |
| Sudeste | 76 | \|viés\| % | 7.86 | 10.36 | +2.50 (-1.08 a +6.94) | neutro |
| Sudeste | 76 | detecção % | 81.42 | 92.82 | +11.40 (+10.23 a +12.44) | melhora |
| Sul | 74 | \|viés\| % | 9.45 | 23.33 | +13.87 (+10.66 a +17.59) | veto |
| Sul | 74 | detecção % | 76.77 | 90.53 | +13.75 (+10.80 a +15.87) | melhora |

Leitura: o F2 erra por pouco o A (|viés| do Brasil −0,9 ponto, IC −2,3 a +0,01: o limite de cima passa do zero por 0,01). O F2o acerta mais dias de chuva (detecção +8,4 pontos), mas, por somar os dias que o F0 tinha e o F2 não, aumenta o |viés| (+6,7 pontos, veto no Nordeste, no Centro-Oeste e no Sul).

### 3b. F2 × F0 na amostra inteira (687 automáticas; é a base da decisão de 01h29)

| Estrato | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 677 | \|viés\| % | 10.03 | 8.37 | -1.66 (-2.40 a -0.79) | melhora |
| **Brasil** | 587 | correlação diária | 0.43 | 0.60 | +0.17 (+0.15 a +0.19) | melhora |
| **Brasil** | 687 | detecção ≥ 1 mm % | 80.79 | 81.94 | +1.15 (+0.50 a +2.04) | melhora |
| Norte | 88 | \|viés\| % | 6.67 | 6.53 | -0.14 (-1.15 a +0.99) | neutro |
| Norte | 86 | correlação diária | 0.35 | 0.37 | +0.02 (+0.01 a +0.04) | melhora |
| Norte | 88 | detecção ≥ 1 mm % | 86.55 | 85.24 | -1.32 (-2.69 a -0.42) | neutro |
| Nordeste | 148 | \|viés\| % | 13.31 | 9.81 | -3.49 (-6.64 a -1.27) | melhora |
| Nordeste | 140 | correlação diária | 0.41 | 0.55 | +0.13 (+0.09 a +0.20) | melhora |
| Nordeste | 154 | detecção ≥ 1 mm % | 79.67 | 75.40 | -4.27 (-6.20 a -1.68) | veto |
| Centro-Oeste | 141 | \|viés\| % | 13.55 | 11.93 | -1.62 (-4.13 a -0.10) | melhora |
| Centro-Oeste | 112 | correlação diária | 0.39 | 0.44 | +0.05 (+0.02 a +0.09) | melhora |
| Centro-Oeste | 141 | detecção ≥ 1 mm % | 81.58 | 79.21 | -2.37 (-4.56 a -0.90) | neutro |
| Sudeste | 152 | \|viés\| % | 7.76 | 6.69 | -1.08 (-3.01 a +0.17) | neutro |
| Sudeste | 147 | correlação diária | 0.47 | 0.69 | +0.22 (+0.20 a +0.24) | melhora |
| Sudeste | 153 | detecção ≥ 1 mm % | 81.36 | 85.65 | +4.29 (+2.94 a +5.72) | melhora |
| Sul | 148 | \|viés\| % | 9.85 | 9.61 | -0.24 (-2.01 a +1.67) | neutro |
| Sul | 102 | correlação diária | 0.49 | 0.81 | +0.33 (+0.28 a +0.35) | melhora |
| Sul | 151 | detecção ≥ 1 mm % | 76.07 | 83.92 | +7.85 (+6.36 a +9.81) | melhora |
| semiárido | 76 | \|viés\| % | 12.06 | 7.73 | -4.33 (-7.19 a +0.03) | neutro |
| semiárido | 75 | correlação diária | 0.41 | 0.55 | +0.14 (+0.08 a +0.25) | melhora |
| semiárido | 77 | detecção ≥ 1 mm % | 72.92 | 72.38 | -0.54 (-3.07 a +0.15) | neutro |
| subúmido seco | 45 | \|viés\| % | 12.03 | 9.15 | -2.89 (-6.85 a +1.30) | neutro |
| subúmido seco | 44 | correlação diária | 0.45 | 0.61 | +0.16 (+0.06 a +0.24) | melhora |
| subúmido seco | 45 | detecção ≥ 1 mm % | 80.46 | 78.23 | -2.23 (-3.80 a +1.34) | neutro |
| subúmido úmido | 284 | \|viés\| % | 10.11 | 8.22 | -1.89 (-2.91 a -0.63) | melhora |
| subúmido úmido | 258 | correlação diária | 0.42 | 0.58 | +0.16 (+0.10 a +0.18) | melhora |
| subúmido úmido | 286 | detecção ≥ 1 mm % | 81.66 | 81.91 | +0.25 (-0.82 a +1.35) | neutro |
| úmido | 248 | \|viés\| % | 9.56 | 8.48 | -1.08 (-2.12 a +0.47) | neutro |
| úmido | 188 | correlação diária | 0.46 | 0.68 | +0.22 (+0.17 a +0.25) | melhora |
| úmido | 250 | detecção ≥ 1 mm % | 81.19 | 85.48 | +4.29 (+2.72 a +5.84) | melhora |
| muito úmido | 24 | \|viés\| % | 10.87 | 9.90 | -0.96 (-6.38 a +1.06) | neutro |
| muito úmido | 22 | correlação diária | 0.41 | 0.52 | +0.12 (+0.00 a +0.32) | neutro |
| muito úmido | 25 | detecção ≥ 1 mm % | 89.14 | 90.74 | +1.60 (-2.51 a +3.47) | neutro |

Leitura: na amostra inteira o F2 melhora o Brasil (\|viés\| −1,7 pontos, IC −2,4 a −0,8) e a correlação sobe em todas as regiões (no Sul 0,49 → 0,81), mas a detecção de dias ≥ 1 mm no Nordeste cai 79,7% → 75,4% (veto). Com metade das estações o IC do Brasil alarga e deixa de ficar inteiro do lado bom.

## 4. Precipitação: extremos (QM, QMc, LOCI)

Ajuste na metade de escolha, 2000–2012; medida na metade de conferência, 2013–2026. Arquivos: `pesquisa/resultados_sab_v2/TRATAMENTO_F2_EXTREMOS.md`, `TRATAMENTO_X_QM.csv`, `TRATAMENTO_X_QMc.csv`, `TRATAMENTO_X_LOCI.csv`.

| Candidato | Erro do p99: X1 → candidato | Queda relativa | Correlação | Passa? |
|---|---|---|---|---|
| QM | 37,2% → 11,2% | 70,0% | 0,432 → 0,430 | não: veto no \|viés\| mensal em todas as regiões e climas (Brasil 9,8% → 50,0%) |
| **QMc** | 37,2% → 31,6% | 15,2% | 0,432 → 0,432 | **sim** |
| LOCI | 37,2% → 16,4% | 56,0% | 0,432 → 0,402 | não: veto no \|viés\| no Norte, Centro-Oeste e subúmido úmido; correlação cai 0,030 |

### 4a. QMc (o que entra)

| Estrato | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 305 | erro do p99 % | 37.22 | 31.56 | -5.67 (-7.15 a -4.16) | melhora |
| **Brasil** | 340 | \|viés\| % | 9.79 | 9.84 | +0.05 (-0.17 a +0.20) | neutro |
| Norte | 44 | erro do p99 % | 39.27 | 26.37 | -12.90 (-16.02 a -7.88) | melhora |
| Norte | 44 | \|viés\| % | 8.12 | 8.18 | +0.06 (-0.22 a +0.20) | neutro |
| Nordeste | 74 | erro do p99 % | 35.43 | 32.64 | -2.79 (-5.48 a +0.57) | neutro |
| Nordeste | 75 | \|viés\| % | 13.49 | 13.45 | -0.04 (-0.15 a +0.20) | neutro |
| Centro-Oeste | 56 | erro do p99 % | 42.89 | 31.93 | -10.96 (-12.60 a -8.08) | melhora |
| Centro-Oeste | 71 | \|viés\| % | 10.39 | 10.57 | +0.17 (-0.32 a +1.24) | neutro |
| Sudeste | 76 | erro do p99 % | 41.18 | 34.28 | -6.91 (-7.49 a -5.01) | melhora |
| Sudeste | 76 | \|viés\| % | 9.69 | 9.66 | -0.03 (-0.21 a +0.13) | neutro |
| Sul | 55 | erro do p99 % | 23.09 | 22.96 | -0.12 (-2.20 a +2.54) | neutro |
| Sul | 74 | \|viés\| % | 9.56 | 9.64 | +0.08 (-0.20 a +0.14) | neutro |
| semiárido | 38 | erro do p99 % | 32.10 | 29.21 | -2.89 (-6.80 a +0.61) | neutro |
| semiárido | 38 | \|viés\| % | 15.26 | 15.24 | -0.02 (-0.15 a +0.23) | neutro |
| subúmido seco | 26 | erro do p99 % | 39.79 | 34.19 | -5.60 (-7.31 a -0.08) | melhora |
| subúmido seco | 26 | \|viés\| % | 10.91 | 10.91 | -0.01 (-0.32 a +0.20) | neutro |
| subúmido úmido | 134 | erro do p99 % | 42.01 | 33.09 | -8.92 (-10.60 a -7.15) | melhora |
| subúmido úmido | 143 | \|viés\| % | 9.05 | 9.18 | +0.14 (-0.21 a +0.57) | neutro |
| úmido | 92 | erro do p99 % | 29.06 | 26.65 | -2.40 (-5.90 a -0.63) | melhora |
| úmido | 118 | \|viés\| % | 9.53 | 9.52 | -0.01 (-0.14 a +0.15) | neutro |
| muito úmido | 15 | erro do p99 % | 34.76 | 25.21 | -9.55 (-14.26 a +2.42) | neutro |
| muito úmido | 15 | \|viés\| % | 16.40 | 16.27 | -0.13 (-0.14 a +1.08) | neutro |

### 4b. QM

| Estrato | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 305 | erro do p99 % | 37.22 | 11.17 | -26.05 (-28.77 a -22.95) | melhora |
| **Brasil** | 340 | \|viés\| % | 9.79 | 50.02 | +40.24 (+37.92 a +42.68) | veto |
| Norte | 44 | erro do p99 % | 39.27 | 15.62 | -23.65 (-33.59 a -17.47) | melhora |
| Norte | 44 | \|viés\| % | 8.12 | 51.49 | +43.37 (+36.52 a +50.20) | veto |
| Nordeste | 74 | erro do p99 % | 35.43 | 13.60 | -21.84 (-26.93 a -14.01) | melhora |
| Nordeste | 75 | \|viés\| % | 13.49 | 76.92 | +63.43 (+57.15 a +68.17) | veto |
| Centro-Oeste | 56 | erro do p99 % | 42.89 | 11.01 | -31.88 (-35.78 a -26.57) | melhora |
| Centro-Oeste | 71 | \|viés\| % | 10.39 | 46.28 | +35.88 (+30.87 a +39.77) | veto |
| Sudeste | 76 | erro do p99 % | 41.18 | 8.29 | -32.90 (-36.48 a -28.60) | melhora |
| Sudeste | 76 | \|viés\| % | 9.69 | 49.48 | +39.79 (+30.57 a +45.04) | veto |
| Sul | 55 | erro do p99 % | 23.09 | 9.97 | -13.12 (-18.33 a -8.63) | melhora |
| Sul | 74 | \|viés\| % | 9.56 | 42.36 | +32.80 (+28.45 a +35.81) | veto |
| semiárido | 38 | erro do p99 % | 32.10 | 15.81 | -16.29 (-23.89 a -7.99) | melhora |
| semiárido | 38 | \|viés\| % | 15.26 | 66.78 | +51.52 (+40.40 a +63.40) | veto |
| subúmido seco | 26 | erro do p99 % | 39.79 | 12.54 | -27.24 (-34.13 a -17.31) | melhora |
| subúmido seco | 26 | \|viés\| % | 10.91 | 64.53 | +53.61 (+35.17 a +70.01) | veto |
| subúmido úmido | 134 | erro do p99 % | 42.01 | 9.24 | -32.77 (-35.66 a -29.33) | melhora |
| subúmido úmido | 143 | \|viés\| % | 9.05 | 49.93 | +40.88 (+36.41 a +43.59) | veto |
| úmido | 92 | erro do p99 % | 29.06 | 10.27 | -18.78 (-23.79 a -14.99) | melhora |
| úmido | 118 | \|viés\| % | 9.53 | 44.97 | +35.43 (+32.17 a +39.45) | veto |
| muito úmido | 15 | erro do p99 % | 34.76 | 19.29 | -15.47 (-22.68 a +16.00) | neutro |
| muito úmido | 15 | \|viés\| % | 16.40 | 56.76 | +40.36 (+28.40 a +71.32) | veto |

**Conferência da suspeita (04/12 ~07h20, só leitura): é defeito de construção do QM, não do método.** O QM como foi montado
troca a intensidade dos dias ≥ 1 mm da grade pela das estações, mas não corrige quantos dias chuvosos a grade tem. Pelo
D24 (`pesquisa/resultados_d24/V4.md`), a grade (X1/F0) tem bem mais dias ≥ 1 mm que as estações: dias da grade ÷ dias
da estação = detecção ÷ (1 − alarme falso). Esse excesso explica o \|viés\| do QM quase sozinho:

| Lugar | Detecção ≥ 1 mm | Alarme falso | Dias chuvosos grade ÷ estação | \|viés\| mensal com o QM |
|---|---|---|---|---|
| Brasil | 81,9% | 47,4% | 1,56 | 50,0% |
| Norte | 87,1% | 45,7% | 1,60 | 51,5% |
| Nordeste | 81,7% | 51,8% | 1,70 | 76,9% |
| Centro-Oeste | 84,1% | 48,9% | 1,65 | 46,3% |
| Sudeste | 81,5% | 45,1% | 1,48 | 49,5% |
| Sul | 76,7% | 45,2% | 1,40 | 42,4% |

Com ~1,5 vez mais dias chuvosos e cada um levado à intensidade da estação, o total do mês sobe ~40–70%, que é o que se
mediu (o Nordeste, com mais excesso, tem o maior \|viés\|; o Sul, com menos, o menor). O QMc não sofre disso porque
conserva o total do mês, e o LOCI corrige a frequência (limiar), por isso o viés dele é pequeno. O QM correto teria de
corrigir a frequência antes (zerar os dias da grade abaixo do limiar que dá a frequência da estação, e depois mapear
as intensidades). Isso seria um candidato novo ("QMf") e, pela emenda 5, precisaria de regra fixada antes de rodar:
fica como sugestão para o responsável. **A decisão de hoje (entra o QMc) não muda.**

### 4c. LOCI

| Estrato | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 302 | erro do p99 % | 37.22 | 16.39 | -20.88 (-23.88 a -18.49) | melhora |
| **Brasil** | 340 | \|viés\| % | 9.79 | 11.89 | +2.10 (+0.36 a +3.85) | neutro |
| Norte | 44 | erro do p99 % | 39.27 | 22.82 | -16.45 (-26.63 a +2.62) | neutro |
| Norte | 44 | \|viés\| % | 8.12 | 12.88 | +4.76 (+2.59 a +7.54) | veto |
| Nordeste | 74 | erro do p99 % | 35.43 | 19.24 | -16.20 (-22.42 a -7.93) | melhora |
| Nordeste | 75 | \|viés\| % | 13.49 | 16.12 | +2.63 (-1.39 a +7.19) | neutro |
| Centro-Oeste | 53 | erro do p99 % | 42.89 | 17.76 | -25.15 (-28.89 a -20.55) | melhora |
| Centro-Oeste | 71 | \|viés\| % | 10.39 | 18.10 | +7.70 (+2.56 a +12.44) | veto |
| Sudeste | 76 | erro do p99 % | 41.18 | 12.14 | -29.05 (-30.97 a -24.29) | melhora |
| Sudeste | 76 | \|viés\| % | 9.69 | 9.05 | -0.64 (-2.27 a +1.02) | neutro |
| Sul | 55 | erro do p99 % | 23.09 | 9.87 | -13.22 (-17.37 a -8.67) | melhora |
| Sul | 74 | \|viés\| % | 9.56 | 7.30 | -2.26 (-4.55 a +0.65) | neutro |
| semiárido | 38 | erro do p99 % | 32.10 | 22.50 | -9.60 (-21.58 a -0.64) | melhora |
| semiárido | 38 | \|viés\| % | 15.26 | 16.08 | +0.82 (-3.43 a +9.09) | neutro |
| subúmido seco | 26 | erro do p99 % | 39.79 | 19.69 | -20.10 (-25.45 a -12.00) | melhora |
| subúmido seco | 26 | \|viés\| % | 10.91 | 13.02 | +2.11 (-2.58 a +9.28) | neutro |
| subúmido úmido | 131 | erro do p99 % | 42.01 | 15.49 | -26.59 (-30.25 a -24.13) | melhora |
| subúmido úmido | 143 | \|viés\| % | 9.05 | 12.86 | +3.82 (+0.95 a +6.42) | veto |
| úmido | 92 | erro do p99 % | 29.06 | 12.79 | -16.27 (-20.93 a -12.16) | melhora |
| úmido | 118 | \|viés\| % | 9.53 | 9.07 | -0.46 (-1.98 a +1.71) | neutro |
| muito úmido | 15 | erro do p99 % | 34.76 | 28.92 | -5.84 (-18.43 a +26.66) | neutro |
| muito úmido | 15 | \|viés\| % | 16.40 | 13.22 | -3.18 (-5.98 a +5.61) | neutro |

## 5. Umidade do solo: degrau de 2015 e viés seco contra o GLDAS

Arquivos: `pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md`, `degrau_vies_por_ponto.csv`, `degrau_placebo.csv`. SAB 0–5 cm × GLDAS Noah 0–10 cm, dia 15 de cada mês, 1961–2025, 2.000 pontos do SMAP.

### 5a. O degrau de 2015 é especial? (degrau = 5 anos depois − 5 anos antes, m³/m³)

| Ano | SAB − GLDAS (IC 95%) | Só SAB (IC) | Só GLDAS (IC) |
|---|---|---|---|
| 2005 | -0.0004 (-0.0008 a -0.0001) | -0.0042 (-0.0048 a -0.0037) | -0.0050 (-0.0054 a -0.0047) |
| 2006 | -0.0010 (-0.0012 a -0.0006) | -0.0012 (-0.0015 a -0.0010) | -0.0007 (-0.0010 a -0.0004) |
| 2007 | +0.0015 (+0.0011 a +0.0018) | -0.0003 (-0.0005 a -0.0000) | -0.0014 (-0.0016 a -0.0011) |
| 2008 | +0.0006 (+0.0002 a +0.0011) | +0.0013 (+0.0012 a +0.0016) | +0.0018 (+0.0014 a +0.0022) |
| 2009 | +0.0012 (+0.0008 a +0.0016) | +0.0026 (+0.0023 a +0.0029) | +0.0015 (+0.0011 a +0.0021) |
| 2010 | +0.0029 (+0.0026 a +0.0032) | +0.0009 (+0.0007 a +0.0013) | -0.0021 (-0.0024 a -0.0017) |
| 2011 | +0.0038 (+0.0034 a +0.0042) | +0.0003 (-0.0001 a +0.0007) | -0.0035 (-0.0038 a -0.0030) |
| 2012 | +0.0055 (+0.0050 a +0.0063) | -0.0013 (-0.0017 a -0.0008) | -0.0064 (-0.0069 a -0.0060) |
| 2013 | +0.0067 (+0.0059 a +0.0074) | -0.0033 (-0.0037 a -0.0029) | -0.0092 (-0.0097 a -0.0088) |
| 2014 | +0.0061 (+0.0053 a +0.0068) | -0.0039 (-0.0043 a -0.0036) | -0.0099 (-0.0108 a -0.0091) |
| 2015 | +0.0043 (+0.0034 a +0.0057) | -0.0038 (-0.0040 a -0.0035) | -0.0085 (-0.0094 a -0.0071) |
| 2016 | -0.0000 (-0.0007 a +0.0009) | -0.0042 (-0.0046 a -0.0038) | -0.0053 (-0.0064 a -0.0045) |
| 2017 | -0.0063 (-0.0068 a -0.0057) | -0.0040 (-0.0044 a -0.0035) | +0.0016 (+0.0011 a +0.0022) |
| 2018 | -0.0072 (-0.0078 a -0.0064) | -0.0027 (-0.0031 a -0.0024) | +0.0039 (+0.0034 a +0.0046) |
| 2019 | -0.0059 (-0.0068 a -0.0050) | -0.0052 (-0.0056 a -0.0049) | +0.0012 (+0.0001 a +0.0022) |
| 2020 | -0.0067 (-0.0083 a -0.0046) | -0.0074 (-0.0078 a -0.0069) | -0.0019 (-0.0032 a -0.0006) |

**Leitura (regra fixada antes):** 2015 não é especial (+0,0043; o maior dos anos-placebo é 0,0072 em 2018 e a mediana deles 0,0038). Quem muda em 2015 é o GLDAS (−0,0085), não o SAB (−0,0038).

### 5b. Viés SAB − GLDAS por região e clima (m³/m³)

| Estrato | Pontos | Viés 1961–2025 (IC) | Até 2014 | 2015 em diante | Degrau 2015 | Pontos \|viés\| > 0,05 | Pontos \|degrau\| > 0,02 |
|---|---|---|---|---|---|---|---|
| Brasil | 2000 | -0.037 (-0.043 a -0.031) | -0.040 | -0.027 | +0.0043 | 1293 | 600 |
| Norte | 917 | +0.008 (-0.001 a +0.014) | +0.005 | +0.014 | +0.0084 | 543 | 193 |
| Nordeste | 343 | -0.071 (-0.077 a -0.063) | -0.072 | -0.062 | -0.0083 | 243 | 118 |
| Centro-Oeste | 388 | -0.070 (-0.078 a -0.059) | -0.074 | -0.050 | +0.0119 | 270 | 161 |
| Sudeste | 226 | -0.073 (-0.081 a -0.066) | -0.072 | -0.074 | -0.0160 | 171 | 116 |
| Sul | 126 | +0.002 (-0.024 a +0.019) | +0.001 | +0.006 | -0.0021 | 66 | 12 |
| muito úmido | 174 | +0.026 (+0.013 a +0.046) | +0.025 | +0.037 | +0.0022 | 90 | 22 |
| semiárido | 178 | -0.070 (-0.075 a -0.063) | -0.070 | -0.064 | -0.0039 | 128 | 63 |
| subúmido seco | 129 | -0.079 (-0.091 a -0.062) | -0.078 | -0.070 | -0.0068 | 95 | 56 |
| subúmido úmido | 639 | -0.071 (-0.077 a -0.066) | -0.074 | -0.060 | +0.0006 | 459 | 276 |
| úmido | 880 | +0.002 (-0.005 a +0.010) | -0.000 | +0.012 | +0.0082 | 521 | 183 |

Pontos marcados: 1.293 com \|viés\| > 0,05; 600 com \|degrau\| > 0,02; 386 com os dois. Mais secos: ponto 984 (Norte, −0,263), 813 (Sudeste, −0,233), 1503 (Centro-Oeste, −0,232). Maiores degraus: 1258 (Sudeste, +0,112), 491 (Sudeste, +0,107).

## 6. Umidade do solo: porosidade e GLDAS por década

Arquivos: `pesquisa/resultados_d13/CONFERENCIA_POROSIDADE_GLDAS.md`, `conferencia_porosidade_pontos.csv`, `conferencia_gldas_decadas.csv`.

### 6a. Porosidade do ponto (250 m) × da grade (0,1°)

| Lugar | Pontos | Ponto (mediana) | Grade (mediana) | Grade − ponto (mediana) | \|Grade − ponto\| > 0,05 | Média − ponto (mediana) |
|---|---|---|---|---|---|---|
| Brasil | 1968 | 0.446 | 0.445 | -0.001 | 0.0% | +0.000 |
| Norte | 894 | 0.451 | 0.451 | -0.001 | 0.0% | +0.000 |
| Nordeste | 343 | 0.439 | 0.438 | -0.001 | 0.0% | +0.001 |
| Centro-Oeste | 385 | 0.438 | 0.436 | -0.002 | 0.0% | +0.000 |
| Sudeste | 223 | 0.451 | 0.449 | -0.002 | 0.0% | +0.000 |
| Sul | 123 | 0.474 | 0.471 | +0.000 | 0.0% | +0.002 |

### 6b. Por década: SAB (U0 e U0T) × GLDAS

| Década | Pontos-dia | Viés U0 | Viés U0T (ponto) | Viés U0T (grade) | r anom. U0 | r anom. U0T (grade) | Acima da porosidade: ponto | grade |
|---|---|---|---|---|---|---|---|---|
| 1960s | 216000 | -0.038 | -0.043 | -0.042 | 0.24 | 0.25 | 6.4% | 6.8% |
| 1970s | 240000 | -0.036 | -0.041 | -0.041 | 0.38 | 0.39 | 7.7% | 8.1% |
| 1980s | 240000 | -0.032 | -0.037 | -0.037 | 0.42 | 0.43 | 7.7% | 8.1% |
| 1990s | 240000 | -0.033 | -0.038 | -0.037 | 0.36 | 0.37 | 7.5% | 7.9% |
| 2000s | 240000 | -0.025 | -0.030 | -0.029 | 0.57 | 0.57 | 7.2% | 7.6% |
| 2010s | 240000 | -0.020 | -0.025 | -0.024 | 0.49 | 0.49 | 6.8% | 7.2% |
| 2020s | 168000 | -0.022 | -0.026 | -0.026 | 0.49 | 0.51 | 6.5% | 6.9% |

Degrau de 2015 nesta conta (2015–2019 menos 2010–2014): U0 +0,0035 (IC +0,0026 a +0,0044); U0T +0,0037 (IC +0,0028 a +0,0047).

## 7. K7: temperatura máxima do GFS corrigida (set–nov/2025)

Arquivos: `rotinas/resultados/k1_k7/k7/`, log `rotinas/conferencia/logs/k1k7_k7.txt`. 31 dias; rodou em 57 min.

| Lead | Dias | Viés médio (°C) | p do viés | Diferença máxima nacional (°C) | p da máxima | Razão de área ≥ 40 °C |
|---|---|---|---|---|---|---|
| 8 | 31 | −0,097 | 0,517 | 2,314 | < 1e-6 | 5,54 |
| 13 | 31 | −0,140 | 0,536 | 1,953 | < 1e-6 | 5,41 |

| Número | Roteiro de 20/10/2026 | Obtido | Tolerância | Bate? |
|---|---|---|---|---|
| dias | 31 | 31 | 0 | sim |
| p do viés, lead 8 | 0,92 (sem viés) | 0,517 | continuar sem viés | sim |
| p do viés, lead 13 | 0,80 (sem viés) | 0,536 | continuar sem viés | sim |
| diferença máxima, lead 8 | +2,9 °C | +2,31 °C | ±0,3 | **não** (−0,59) |
| diferença máxima, lead 13 | +2,6 °C | +1,95 °C | ±0,3 | **não** (−0,65) |
| p da máxima | < 1e-9 | 5,4e-7 | ≤ 1e-9 | **não** (ainda muito significativo) |
| razão de área ≥ 40 °C | 6 | 5,47 | ±1 | sim |

Leitura: a conclusão do K7 se mantém (sem viés médio, diferença máxima significativa, área ≥ 40 °C ~5,5 vezes), mas o tamanho da diferença máxima ficou ~0,6 °C menor que o do roteiro original.

## 8. MODIS (sensibilidade à resolução, opções 1 e 2)

Arquivos: `pesquisa/resultados_resolucao/modis_lote.json`, log `rotinas/conferencia/logs/resolucao_modis.txt`. Resultados anteriores (fechados em 03/12 14h37): `pesquisa/resultados_resolucao/RESULTADOS.md`.

| Exportação | Concluídas | Prontas na fila do EE | Rodando | Falharam |
|---|---|---|---|---|
| Na grade do SAB (0,1°) | 13 | 11 | 0 | 0 |
| Na resolução nativa (1 km) | 0 | 11 | 1 | **12 ("out of memory")** |

Leitura: as 12 exportações nativas do MODIS Terra (LST) estouraram a memória do Earth Engine (ex.: `RES_modis_terra_lst_2003_09_nativa`); as do MOD16 ainda estavam na fila. **Corrigido às ~07h20:** cada exportação que falha por memória vira 7 exportações de até 4 estados; um grupo que falhar de novo vira estados sozinhos; um estado sozinho que ainda falhar vai para os quadrados de 2° (o caminho que já existia). Os pedaços são juntados antes da conta. Tarefa religada no GitHub.

## 9. O que muda nas decisões

- **F2:** pela regra, fica o F0 com aviso (a decisão de 01h29 foi com a amostra inteira). Decisão final do responsável.
- **M2:** o M2r vale nas bacias, mas o M2 na grade não passa; o SAB_V2 de escoamento fica no M0 na grade até um M2 que respeite a física (corte ≤ 5%).
- **Extremos:** entra o QMc. O QM foi descartado por defeito de construção (não corrige a frequência de dias chuvosos); um QM com correção de frequência fica como candidato novo, com regra a fixar.
- **Umidade:** sem tratamento próprio para 2015; o viés seco precisa ser testado contra o SMAP antes de qualquer correção.
- **MODIS:** exportações nativas divididas em pedaços menores e tarefa religada (04/12 ~07h20).
