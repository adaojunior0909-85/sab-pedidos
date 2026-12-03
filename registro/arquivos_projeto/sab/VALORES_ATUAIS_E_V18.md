# Valores atuais × como vão ficar com a V1.8 estratificada (2026, por variável e região)

Gerado por `pesquisa/conferencias/valores_e0_v18.py` (só leitura dos resultados da cascata). "Hoje" = E0, o SAB_V1 de 2026 sem correção. "V1.8" = a etapa da cascata em que a correção entra, com o λ do `DECISAO_V18.md` (precipitação 1, radiação 0, vento 1, escoamento 1, umidade do solo 0).

**Métricas desta primeira parte.** Viés da soma do estrato (%, com sinal; o |viés| é o valor absoluto; no escoamento, a mediana do viés por bacia) e correlação diária mediana por estação (r). IC 95%: o da mudança do |viés| no `DECISAO_V18.md` (bootstrap por blocos de 5°, conv + auto juntas na precipitação), com o λ de cada região. **MAE, RMSE, ubRMSE, KGE (r, β, γ) e NSE** estão na seção "Todas as métricas" no fim: entre estações (média do período de cada estação), com os dados já gravados. As mesmas métricas no tempo (diária e mensal) saem do passo `metricas_completas` da sequência automática, logo depois dos testes da V18S (`pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`).

**Aproximados (≈):** ETo e escoamento. Na cascata, a E3 e a E4 já levam a radiação corrigida, que não entra na V1.8; o efeito da radiação (E1 → E2) foi tirado somando a diferença de volta. O valor exato sai dos testes da V18E (`pesquisa/resultados_cascata/V18E.md`), na sequência automática.

## Resumo (Brasil)

| Variável | Referência | Pontos | Verdade | Viés hoje | Viés V1.8 | Diferença no |viés| | r hoje → V1.8 | IC da mudança (DECISAO) |
|---|---|---|---|---|---|---|---|---|
| Precipitação | INMET convencionais (calibração) | 60 | 133.82 mm/mês | -11.6% | -6.9% | -4.7 | 0.42 → 0.42 | -5.4 (-6.0 a -3.5) |
| Precipitação | INMET automáticas (calibração) | 452 | 124.38 mm/mês | -6.2% | -0.7% | -5.4 | 0.46 → 0.46 | -5.4 (-6.0 a -3.5) |
| Precipitação | ANA telemétricas no Sul (independente) | 45 | 167.65 mm/mês | -3.8% | +5.8% | +2.0 | 0.70 → 0.71 | — |
| Radiação solar | INMET convencionais | 49 | 18.13 MJ/m²/dia | +1.2% | +1.2% | +0.0 | 0.78 → 0.78 | -1.2 (-1.9 a +1.1) |
| Vento a 2 m | INMET convencionais | 61 | 1.14 m/s | +21.0% | +11.6% | -9.4 | 0.42 → 0.42 | -9.4 (-12.4 a -5.4) |
| ETo | INMET convencionais | 29 | 4.01 mm/dia | +4.5% | ≈+3.4% | -1.1 | 0.84 → 0.84 | — |
| Escoamento | vazão da ANA (240 bacias, independente) | 240 | 247.63 mm | -41.1% | ≈-17.4% | -23.7 | — → — | -21.7 (-24.2 a -19.4) |
| Umidade do solo 0–5 cm | SMAP L3 (independente) | 1989 | 0.289 m³/m³ | -12.7% | -12.7% | +0.0 | — → — | +0.0033 (+0.0026 a +0.0040) |

## Precipitação × INMET convencionais (calibração) (mm/mês; V1.8 = E1)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 60 | 133.82 | 118.28 | 124.58 | -11.6% | -6.9% | -4.7 | 0.42 → 0.42 | -5.4 (-6.0 a -3.5) |
| Norte | 12 | 161.94 | 152.27 | 152.27 | -6.0% | -6.0% | +0.0 | 0.37 → 0.37 | +0.0 (+0.0 a +0.0); λ 1 |
| Nordeste | 17 | 97.44 | 86.78 | 95.96 | -10.9% | -1.5% | -9.4 | 0.39 → 0.40 | -9.8 (-10.9 a -0.0); λ 1 |
| Centro-Oeste | 11 | 143.96 | 105.14 | 119.34 | -27.0% | -17.1% | -9.9 | 0.38 → 0.38 | -14.3 (-15.8 a -12.7); λ 1 |
| Sudeste | 16 | 146.38 | 134.73 | 134.73 | -8.0% | -8.0% | +0.0 | 0.48 → 0.48 | +0.0 (+0.0 a +0.0); λ 1 |
| Sul | 4 | 147.26 | 146.07 | 160.00 | -0.8% | +8.7% | +7.9 | 0.52 → 0.53 | +9.0 (+8.2 a +9.6); λ 1 |

## Precipitação × INMET automáticas (calibração) (mm/mês; V1.8 = E1)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 452 | 124.38 | 116.73 | 123.50 | -6.2% | -0.7% | -5.4 | 0.46 → 0.46 | -5.4 (-6.0 a -3.5) |
| Norte | 46 | 172.45 | 164.53 | 164.53 | -4.6% | -4.6% | +0.0 | 0.36 → 0.36 | +0.0 (+0.0 a +0.0); λ 1 |
| Nordeste | 70 | 88.78 | 79.05 | 87.89 | -11.0% | -1.0% | -10.0 | 0.34 → 0.34 | -9.8 (-10.9 a -0.0); λ 1 |
| Centro-Oeste | 94 | 105.54 | 85.43 | 101.10 | -19.1% | -4.2% | -14.9 | 0.36 → 0.36 | -14.3 (-15.8 a -12.7); λ 1 |
| Sudeste | 131 | 126.96 | 119.39 | 119.39 | -6.0% | -6.0% | +0.0 | 0.50 → 0.50 | +0.0 (+0.0 a +0.0); λ 1 |
| Sul | 111 | 133.63 | 138.63 | 150.64 | +3.7% | +12.7% | +9.0 | 0.56 → 0.57 | +9.0 (+8.2 a +9.6); λ 1 |

## Precipitação × ANA telemétricas no Sul (independente) (mm/mês; V1.8 = E1)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 45 | 167.65 | 161.27 | 177.31 | -3.8% | +5.8% | +2.0 | 0.70 → 0.71 | — |
| Sul | 45 | 167.65 | 161.27 | 177.31 | -3.8% | +5.8% | +2.0 | 0.70 → 0.71 | — |

## Radiação solar × INMET convencionais (MJ/m²/dia; V1.8 = E0)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 49 | 18.13 | 18.35 | 18.35 | +1.2% | +1.2% | +0.0 | 0.78 → 0.78 | -1.2 (-1.9 a +1.1) |
| Norte | 9 | 17.64 | 18.52 | 18.52 | +5.0% | +5.0% | +0.0 | 0.65 → 0.65 | —; λ 0 |
| Nordeste | 22 | 19.47 | 19.53 | 19.53 | +0.3% | +0.3% | +0.0 | 0.79 → 0.79 | —; λ 0 |
| Centro-Oeste | 5 | 18.13 | 18.22 | 18.22 | +0.5% | +0.5% | +0.0 | 0.74 → 0.74 | —; λ 0 |
| Sudeste | 10 | 16.66 | 16.75 | 16.75 | +0.5% | +0.5% | +0.0 | 0.82 → 0.82 | —; λ 0 |
| Sul | 3 | 16.08 | 15.93 | 15.93 | -0.9% | -0.9% | +0.0 | 0.90 → 0.90 | —; λ 0 |

## Vento a 2 m × INMET convencionais (m/s; V1.8 = E3)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 61 | 1.14 | 1.37 | 1.27 | +21.0% | +11.6% | -9.4 | 0.42 → 0.42 | -9.4 (-12.4 a -5.4) |
| Norte | 17 | 0.76 | 0.98 | 0.98 | +28.3% | +28.3% | +0.0 | 0.21 → 0.21 | +0.0 (+0.0 a +0.0); λ 1 |
| Nordeste | 20 | 1.62 | 1.98 | 1.66 | +22.6% | +2.7% | -19.9 | 0.56 → 0.56 | -19.9 (-24.1 a +3.8); λ 1 |
| Centro-Oeste | 8 | 0.83 | 1.15 | 1.15 | +38.0% | +38.0% | +0.0 | 0.44 → 0.44 | +0.0 (+0.0 a +0.0); λ 1 |
| Sudeste | 13 | 1.04 | 1.11 | 1.11 | +7.0% | +7.0% | +0.0 | 0.45 → 0.45 | +0.0 (+0.0 a +0.0); λ 1 |
| Sul | 3 | 1.37 | 1.25 | 1.25 | -8.5% | -8.5% | +0.0 | 0.53 → 0.53 | +0.0 (+0.0 a +0.0); λ 1 |

## ETo × INMET convencionais (mm/dia; V1.8 = E3, aproximado)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 29 | 4.01 | 4.19 | ≈4.15 | +4.5% | ≈+3.4% | -1.1 | 0.84 → 0.84 | — |
| Norte | 8 | 4.11 | 4.30 | ≈4.30 | +4.5% | ≈+4.5% | +0.0 | 0.72 → 0.72 | — |
| Nordeste | 10 | 4.50 | 4.90 | ≈4.75 | +8.8% | ≈+5.5% | -3.3 | 0.87 → 0.87 | — |
| Centro-Oeste | 4 | 3.88 | 3.90 | ≈3.90 | +0.6% | ≈+0.6% | +0.0 | 0.80 → 0.80 | — |
| Sudeste | 5 | 3.32 | 3.40 | ≈3.40 | +2.4% | ≈+2.4% | +0.0 | 0.90 → 0.90 | — |
| Sul | 2 | 3.39 | 3.21 | ≈3.21 | -5.2% | ≈-5.2% | +0.0 | 0.92 → 0.92 | — |

## Escoamento × vazão da ANA (240 bacias, independente) (mm; V1.8 = E4, aproximado)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 240 | 247.63 | 154.70 | ≈208.52 | -41.1% | ≈-17.4% | -23.7 | — → — | -21.7 (-24.2 a -19.4) |
| Norte | 20 | 466.03 | 260.79 | ≈423.57 | -50.5% | ≈-18.8% | -31.7 | — → — | -34.9 (-42.0 a -21.5); λ 1 |
| Nordeste | 61 | 141.69 | 82.63 | ≈114.91 | -47.5% | ≈-22.1% | -25.4 | — → — | -22.8 (-26.8 a -18.6); λ 1 |
| Centro-Oeste | 32 | 224.40 | 90.93 | ≈128.78 | -61.6% | ≈-47.6% | -14.0 | — → — | -16.9 (-19.2 a -14.7); λ 1 |
| Sudeste | 87 | 258.94 | 211.43 | ≈264.47 | -20.7% | ≈-2.1% | -18.6 | — → — | -16.2 (-22.4 a +0.6); λ 1 |
| Sul | 40 | 293.99 | 139.18 | ≈185.85 | -50.0% | ≈-26.2% | -23.8 | — → — | -15.9 (-20.0 a -12.2); λ 1 |

## Umidade do solo 0–5 cm × SMAP L3 (independente) (m³/m³; V1.8 = E0)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 1989 | 0.289 | 0.252 | 0.252 | -12.7% | -12.7% | +0.0 | — → — | +0.0033 (+0.0026 a +0.0040) |
| Norte | 911 | 0.389 | 0.317 | 0.317 | -18.6% | -18.6% | +0.0 | — → — | —; λ 0 |
| Nordeste | 341 | 0.150 | 0.136 | 0.136 | -9.1% | -9.1% | +0.0 | — → — | —; λ 0 |
| Centro-Oeste | 388 | 0.222 | 0.207 | 0.207 | -6.7% | -6.7% | +0.0 | — → — | —; λ 0 |
| Sudeste | 225 | 0.219 | 0.214 | 0.214 | -2.5% | -2.5% | +0.0 | — → — | —; λ 0 |
| Sul | 124 | 0.326 | 0.343 | 0.343 | +5.2% | +5.2% | +0.0 | — → — | —; λ 0 |

## Outras medidas

| Medida | Hoje (E0) | V1.8 |
|---|---|---|
| Bacia-meses com escoamento acima da precipitação | 2.34% | ≈5.04% (E4) |
| ubRMSE mediano da umidade do solo × SMAP | 0.0620 m³/m³ | 0.0620 m³/m³ (não muda) |
| Dias-ponto com umidade do solo acima da porosidade | 5.52% | 5.52% (não muda; a E5 levaria a 2,40%, mas não entra) |

## Todas as métricas, entre estações (média do período de cada estação; dados já gravados)

Cada estação entra com a média do período (2026, meses completos); as métricas comparam essas médias entre estações (desenho espacial), não a série no tempo. Viés e |viés| mediano em %; MAE, RMSE e ubRMSE na unidade da variável (por mês na precipitação e no escoamento, por dia nas outras); r de Pearson; KGE de 2012 com r, β (média SAB ÷ média verdade) e γ (CV SAB ÷ CV verdade); NSE. A convencional do INMET sai só no Brasil (as coordenadas estão nos artefatos grandes). ≈: sem o passo da radiação, que não entra na V1.8. No tempo (diária e mensal): `pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`, quando a sequência automática chegar lá.

| Variável (referência) | Lugar | Versão | Estações | Viés | |viés| mediano | MAE | RMSE | ubRMSE | r | β | γ | KGE | NSE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Precipitação (INMET convencionais; mm) | Brasil | hoje (E0) | 60 | -9.4% | 21.4% | 35.24 | 50.19 | 48.37 | 0.82 | 0.91 | 1.15 | 0.74 | 0.58 |
| Precipitação (INMET convencionais; mm) | Brasil | V1.8 (E1) | 60 | -5.3% | 21.2% | 33.94 | 47.03 | 46.42 | 0.83 | 0.95 | 1.09 | 0.80 | 0.64 |
| Precipitação (INMET automáticas; mm) | Brasil | hoje (E0) | 452 | -4.2% | 19.0% | 25.89 | 41.14 | 40.83 | 0.79 | 0.96 | 1.02 | 0.78 | 0.58 |
| Precipitação (INMET automáticas; mm) | Norte | hoje (E0) | 46 | -4.8% | 19.3% | 37.12 | 53.20 | 52.71 | 0.82 | 0.95 | 0.91 | 0.79 | 0.66 |
| Precipitação (INMET automáticas; mm) | Nordeste | hoje (E0) | 70 | -8.8% | 24.0% | 19.81 | 27.18 | 26.27 | 0.91 | 0.91 | 1.01 | 0.88 | 0.82 |
| Precipitação (INMET automáticas; mm) | Centro-Oeste | hoje (E0) | 94 | -18.8% | 29.2% | 31.79 | 45.42 | 40.82 | 0.78 | 0.81 | 1.15 | 0.67 | 0.47 |
| Precipitação (INMET automáticas; mm) | Sudeste | hoje (E0) | 131 | -5.8% | 18.0% | 23.29 | 31.83 | 30.98 | 0.78 | 0.94 | 0.96 | 0.77 | 0.58 |
| Precipitação (INMET automáticas; mm) | Sul | hoje (E0) | 111 | +9.2% | 7.7% | 23.14 | 48.08 | 46.45 | 0.57 | 1.09 | 0.95 | 0.55 | 0.04 |
| Precipitação (INMET automáticas; mm) | Brasil | V1.8 (E1) | 452 | +2.2% | 18.7% | 27.11 | 42.83 | 42.75 | 0.78 | 1.02 | 1.00 | 0.78 | 0.54 |
| Precipitação (INMET automáticas; mm) | Norte | V1.8 (E1) | 46 | -4.8% | 19.3% | 37.12 | 53.20 | 52.71 | 0.82 | 0.95 | 0.91 | 0.79 | 0.66 |
| Precipitação (INMET automáticas; mm) | Nordeste | V1.8 (E1) | 70 | +2.0% | 24.7% | 20.66 | 28.84 | 28.79 | 0.90 | 1.02 | 1.01 | 0.90 | 0.80 |
| Precipitação (INMET automáticas; mm) | Centro-Oeste | V1.8 (E1) | 94 | -4.3% | 22.0% | 27.66 | 42.51 | 42.26 | 0.78 | 0.96 | 1.07 | 0.76 | 0.54 |
| Precipitação (INMET automáticas; mm) | Sudeste | V1.8 (E1) | 131 | -5.8% | 18.0% | 23.29 | 31.83 | 30.98 | 0.78 | 0.94 | 0.96 | 0.77 | 0.58 |
| Precipitação (INMET automáticas; mm) | Sul | V1.8 (E1) | 111 | +18.7% | 16.2% | 31.09 | 55.20 | 49.14 | 0.57 | 1.19 | 0.96 | 0.53 | -0.26 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | Brasil | hoje (E0) | 45 | -0.4% | 17.1% | 44.96 | 65.67 | 65.67 | 0.57 | 1.00 | 0.37 | 0.24 | 0.29 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | Sul | hoje (E0) | 45 | -0.4% | 17.1% | 44.96 | 65.67 | 65.67 | 0.57 | 1.00 | 0.37 | 0.24 | 0.29 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | Brasil | V1.8 (E1) | 45 | +9.5% | 15.5% | 46.05 | 66.83 | 65.08 | 0.57 | 1.10 | 0.38 | 0.24 | 0.26 |
| Precipitação (ANA telemétricas no Sul (independente); mm) | Sul | V1.8 (E1) | 45 | +9.5% | 15.5% | 46.05 | 66.83 | 65.08 | 0.57 | 1.10 | 0.38 | 0.24 | 0.26 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | Brasil | hoje (E0) | 49 | +1.2% | 3.2% | 0.70 | 0.92 | 0.89 | 0.93 | 1.01 | 0.93 | 0.90 | 0.85 |
| Radiação solar (INMET convencionais; MJ/m²/dia) | Brasil | V1.8 (E0) | 49 | +1.2% | 3.2% | 0.70 | 0.92 | 0.89 | 0.93 | 1.01 | 0.93 | 0.90 | 0.85 |
| Vento a 2 m (INMET convencionais; m/s) | Brasil | hoje (E0) | 61 | +22.6% | 47.2% | 0.49 | 0.59 | 0.54 | 0.64 | 1.23 | 0.62 | 0.43 | 0.27 |
| Vento a 2 m (INMET convencionais; m/s) | Brasil | V1.8 (E3) | 61 | +13.1% | 43.1% | 0.47 | 0.56 | 0.54 | 0.64 | 1.13 | 0.48 | 0.35 | 0.36 |
| ETo (INMET convencionais; mm/dia) | Brasil | hoje (E0) | 29 | +5.0% | 6.1% | 0.28 | 0.34 | 0.27 | 0.93 | 1.05 | 1.14 | 0.83 | 0.66 |
| ETo (INMET convencionais; mm/dia) | Brasil | V1.8 (E3≈) | 29 | +4.0% | 5.6% | 0.25 | 0.30 | 0.25 | 0.92 | 1.04 | 1.08 | 0.89 | 0.74 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Brasil | hoje (E0) | 240 | -38.9% | 47.4% | 18.18 | 25.75 | 21.43 | 0.52 | 0.61 | 1.10 | 0.37 | -0.10 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Norte | hoje (E0) | 20 | -44.5% | 51.1% | 36.63 | 46.05 | 32.86 | 0.49 | 0.56 | 1.25 | 0.28 | -0.56 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Nordeste | hoje (E0) | 61 | -42.2% | 53.3% | 10.45 | 14.97 | 12.73 | 0.45 | 0.58 | 1.37 | 0.22 | -0.26 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Centro-Oeste | hoje (E0) | 32 | -59.5% | 64.2% | 22.99 | 24.55 | 10.39 | 0.07 | 0.41 | 2.06 | -0.53 | -7.79 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Sudeste | hoje (E0) | 87 | -18.3% | 36.4% | 13.69 | 18.34 | 17.17 | 0.47 | 0.82 | 1.15 | 0.42 | -0.14 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Sul | hoje (E0) | 40 | -52.8% | 52.2% | 26.65 | 36.92 | 26.48 | 0.12 | 0.47 | 0.58 | -0.11 | -0.96 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Brasil | V1.8 (E4≈) | 240 | -17.2% | 35.6% | 14.07 | 20.60 | 19.61 | 0.66 | 0.83 | 1.11 | 0.60 | 0.30 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Norte | V1.8 (E4≈) | 20 | -8.9% | 29.1% | 22.69 | 29.00 | 28.27 | 0.74 | 0.91 | 1.21 | 0.65 | 0.38 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Nordeste | V1.8 (E4≈) | 61 | -19.4% | 46.6% | 9.72 | 13.97 | 13.49 | 0.52 | 0.81 | 1.31 | 0.39 | -0.09 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Centro-Oeste | V1.8 (E4≈) | 32 | -42.6% | 48.6% | 17.11 | 18.88 | 10.12 | 0.15 | 0.57 | 1.52 | -0.08 | -4.19 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Sudeste | V1.8 (E4≈) | 87 | +2.2% | 24.2% | 10.74 | 14.62 | 14.60 | 0.65 | 1.02 | 1.01 | 0.65 | 0.27 |
| Escoamento (vazão da ANA nas bacias (independente); mm/mês) | Sul | V1.8 (E4≈) | 40 | -36.9% | 38.8% | 21.20 | 32.84 | 27.48 | 0.07 | 0.63 | 0.58 | -0.09 | -0.55 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Brasil | hoje (E0) | 1989 | -13.0% | 22.8% | 0.0798 | 0.1078 | 0.1008 | 0.68 | 0.87 | 0.92 | 0.65 | 0.37 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Norte | hoje (E0) | 911 | -18.6% | 21.9% | 0.1034 | 0.1305 | 0.1083 | 0.47 | 0.81 | 1.00 | 0.44 | -0.30 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Nordeste | hoje (E0) | 341 | -9.1% | 19.9% | 0.0362 | 0.0499 | 0.0480 | 0.55 | 0.91 | 1.11 | 0.53 | 0.01 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Centro-Oeste | hoje (E0) | 388 | -6.7% | 28.4% | 0.0788 | 0.1080 | 0.1070 | 0.24 | 0.93 | 0.85 | 0.22 | -0.28 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Sudeste | hoje (E0) | 225 | -2.5% | 23.7% | 0.0549 | 0.0714 | 0.0711 | 0.37 | 0.97 | 1.26 | 0.32 | -0.59 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Sul | hoje (E0) | 124 | +5.2% | 21.1% | 0.0742 | 0.0935 | 0.0919 | 0.41 | 1.05 | 1.12 | 0.40 | -0.46 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Brasil | V1.8 (E0) | 1989 | -13.0% | 22.8% | 0.0798 | 0.1078 | 0.1008 | 0.68 | 0.87 | 0.92 | 0.65 | 0.37 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Norte | V1.8 (E0) | 911 | -18.6% | 21.9% | 0.1034 | 0.1305 | 0.1083 | 0.47 | 0.81 | 1.00 | 0.44 | -0.30 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Nordeste | V1.8 (E0) | 341 | -9.1% | 19.9% | 0.0362 | 0.0499 | 0.0480 | 0.55 | 0.91 | 1.11 | 0.53 | 0.01 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Centro-Oeste | V1.8 (E0) | 388 | -6.7% | 28.4% | 0.0788 | 0.1080 | 0.1070 | 0.24 | 0.93 | 0.85 | 0.22 | -0.28 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Sudeste | V1.8 (E0) | 225 | -2.5% | 23.7% | 0.0549 | 0.0714 | 0.0711 | 0.37 | 0.97 | 1.26 | 0.32 | -0.59 |
| Umidade do solo 0–5 cm (SMAP L3 (independente); m³/m³) | Sul | V1.8 (E0) | 124 | +5.2% | 21.1% | 0.0742 | 0.0935 | 0.0919 | 0.41 | 1.05 | 1.12 | 0.40 | -0.46 |
