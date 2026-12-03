# Valores atuais × como vão ficar com a V1.8 estratificada (2026, por variável e região)

Gerado por `pesquisa/conferencias/valores_e0_v18.py` (só leitura dos resultados da cascata). "Hoje" = E0, o SAB_V1 de 2026 sem correção. "V1.8" = a etapa da cascata em que a correção entra, com o λ do `DECISAO_V18.md` (precipitação 1, radiação 0, vento 1, escoamento 1, umidade do solo 0).

**Métricas.** Viés da soma do estrato (%, com sinal; o |viés| é o valor absoluto; no escoamento, a mediana do viés por bacia) e correlação diária mediana por estação (r). **KGE não sai da cascata:** ela guarda só somas por estação e a correlação diária; o KGE precisaria de uma rodada nova (fica anotado). IC 95%: o da mudança do |viés| no `DECISAO_V18.md` (bootstrap por blocos de 5°, conv + auto juntas na precipitação), com o λ de cada região.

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
