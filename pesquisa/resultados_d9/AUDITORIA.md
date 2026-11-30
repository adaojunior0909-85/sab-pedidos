# Protocolo D9, etapa 0: auditoria do escoamento (bruto × gravado × entregue)

Feita ANTES da validação, a pedido do responsável (30/11/2026). Só leitura. Script: `pesquisa/escoamento/d9_auditoria.py`.

- **bruto:** BR-DWGD (chuva de 1961-2025) e ERA5-Land `DAILY_AGGR` (chuva e escoamento do próprio modelo);
- **gravado:** o asset `SAB_V1`, sem correção nenhuma;
- **entregue:** o gravado com a correção de leitura dos dias V1.0 (fator SMAP/ERA5, como no painel e nos pedidos).

"Passa da chuva" = escoamento superficial maior que a chuva do dia + 0.1 mm.

## 1. Em que etapa o escoamento passa a chuva

| Amostra | Pixel-dias | ERA5 bruto: escoamento > chuva do ERA5 | ERA5 bruto × chuva do SAB | Gravado | Entregue | Entregue > chuva + 10 mm |
|---|---|---|---|---|---|---|
| A: TESTE-0015, 01-21/11/2026 | 1050 | 0.00% | 0.00% | 1.71% | 1.71% | 0.86% |
| B: 1981-1990 (dia 15, 300 pontos) | 36000 | 0.00% | 4.84% | 10.39% | 9.00% | 0.59% |
| B: 2001-2010 (dia 15, 300 pontos) | 36000 | 0.00% | 3.92% | 7.84% | 6.81% | 0.71% |
| B: 2021-2025 (dia 15, 300 pontos) | 18000 | 0.00% | 2.83% | 5.68% | 5.06% | 0.67% |
| B: 2026 (dia 15, 300 pontos) | 3300 | 0.00% | 0.00% | 0.55% | 0.55% | 0.15% |

Leitura: se a coluna "ERA5 bruto: escoamento > chuva do ERA5" é ~0 e as seguintes não, o problema nasce quando o escoamento do modelo é juntado com outra chuva (a observada ou a calibrada) e/ou multiplicado pelo fator SMAP.

## 2. Cada etapa reproduz a anterior?

| Amostra | Comparação | Iguais (±0,01 mm) | Maior diferença (mm) | Razão mediana (5%–95%) |
|---|---|---|---|---|
| A: TESTE-0015 | chuva gravada ÷ chuva do ERA5 | 12.29% | 9.48 | 1.07 (0.97–1.11) |
| A: TESTE-0015 | escoamento gravado ÷ ERA5 bruto | 10.95% | 162.21 | 3.25 (2.46–5.00) |
| A: TESTE-0015 | entregue ÷ gravado | 100.00% | 0.00 | 1.00 (1.00–1.00) |
| B: 1981-1990 | chuva gravada = BR-DWGD bruto | 100.00% | 0.00 | 1.00 (1.00–1.00) |
| B: 1981-1990 | chuva gravada ÷ chuva do ERA5 | 15.49% | 112.62 | 0.61 (0.00–5.73) |
| B: 1981-1990 | escoamento gravado ÷ ERA5 bruto | 38.65% | 194.42 | 1.62 (0.27–6.11) |
| B: 1981-1990 | entregue ÷ gravado | 85.26% | 71.22 | 1.00 (0.33–1.00) |
| B: 2001-2010 | chuva gravada = BR-DWGD bruto | 100.00% | 0.00 | 1.00 (1.00–1.00) |
| B: 2001-2010 | chuva gravada ÷ chuva do ERA5 | 19.41% | 149.48 | 0.68 (0.00–6.54) |
| B: 2001-2010 | escoamento gravado ÷ ERA5 bruto | 44.07% | 267.78 | 1.60 (0.25–5.94) |
| B: 2001-2010 | entregue ÷ gravado | 87.38% | 177.71 | 1.00 (0.35–1.00) |
| B: 2021-2025 | chuva gravada = BR-DWGD bruto | 100.00% | 0.00 | 1.00 (1.00–1.00) |
| B: 2021-2025 | chuva gravada ÷ chuva do ERA5 | 18.78% | 201.64 | 0.82 (0.00–8.76) |
| B: 2021-2025 | escoamento gravado ÷ ERA5 bruto | 50.79% | 781.74 | 1.52 (0.26–5.36) |
| B: 2021-2025 | entregue ÷ gravado | 89.46% | 769.98 | 1.00 (0.39–1.00) |
| B: 2026 | chuva gravada = BR-DWGD bruto | - | - | - |
| B: 2026 | chuva gravada ÷ chuva do ERA5 | 29.36% | 12.76 | 0.97 (0.71–1.32) |
| B: 2026 | escoamento gravado ÷ ERA5 bruto | 52.00% | 132.68 | 1.67 (0.35–5.00) |
| B: 2026 | entregue ÷ gravado | 100.00% | 0.00 | 1.00 (1.00–1.00) |

## 3. TESTE-0015: o entregue bate com o gravado?

| Coluna do CSV | Coluna do banco | Iguais (±0,01 mm) | Maior diferença (mm) |
|---|---|---|---|
| Precipitacao_mm | g_pr | 100.00% | 0.00 |
| Runoff_Superficial_mm | e_sup | 100.00% | 0.00 |
| Runoff_Subsuperficial_mm | e_sub | 100.00% | 0.00 |

### Os 10 piores pixel-dias do TESTE-0015

| Data | Município | Ponto | Chuva entregue | Escoamento entregue | Gravado | ERA5 bruto: escoamento | ERA5 bruto: chuva | Escoamento gravado ÷ ERA5 |
|---|---|---|---|---|---|---|---|---|
| 2026-11-05 | Pato Branco | Ponto_00048 | 91.7 | 204.3 | 204.4 | 42.1 | 83.1 | 4.85 |
| 2026-11-05 | Pato Branco | Ponto_00047 | 81.0 | 162.3 | 162.3 | 33.0 | 74.9 | 4.92 |
| 2026-11-05 | Pato Branco | Ponto_00045 | 80.1 | 157.5 | 157.5 | 32.8 | 71.8 | 4.81 |
| 2026-11-05 | Pato Branco | Ponto_00050 | 80.3 | 145.8 | 145.8 | 30.2 | 76.5 | 4.83 |
| 2026-11-05 | Pato Branco | Ponto_00046 | 70.8 | 114.8 | 114.8 | 24.9 | 66.8 | 4.61 |
| 2026-11-05 | Pato Branco | Ponto_00044 | 71.2 | 99.8 | 99.8 | 21.2 | 64.6 | 4.72 |
| 2026-11-05 | Pato Branco | Ponto_00049 | 70.9 | 98.1 | 98.1 | 19.6 | 68.4 | 5.00 |
| 2026-11-05 | Pato Branco | Ponto_00041 | 60.8 | 83.5 | 83.5 | 18.9 | 55.9 | 4.42 |
| 2026-11-21 | Cascavel | Ponto_00020 | 28.4 | 40.5 | 40.5 | 8.1 | 25.9 | 5.00 |
| 2026-11-07 | Pato Branco | Ponto_00047 | 37.3 | 42.5 | 42.5 | 8.6 | 34.5 | 4.92 |

## 4. Por que passa (cada pixel-dia em que o entregue passa da chuva + 0,1 mm)

| Amostra | Casos | o ERA5 sozinho já passa da própria chuva | o fator SMAP/calibração (o ERA5 cru caberia na chuva) | janela 12-12 UTC (a chuva entrou no dia seguinte do SAB) | o modelo choveu e o pluviômetro não (fonte) | outra |
|---|---|---|---|---|---|---|
| A: TESTE-0015 | 18 | 0.00% | 100.00% | 0.00% | 0.00% | 0.00% |
| B: 1981-1990 | 3239 | 0.00% | 52.30% | 30.72% | 16.98% | 0.00% |
| B: 2001-2010 | 2453 | 0.00% | 49.98% | 32.82% | 17.20% | 0.00% |
| B: 2021-2025 | 910 | 0.00% | 50.88% | 34.07% | 15.05% | 0.00% |
| B: 2026 | 18 | 0.00% | 100.00% | 0.00% | 0.00% | 0.00% |

## 5. Onde passa (amostra B, 1961-2025 e 2026 juntos, por região)

| Região | Pontos | Pixel-dias | Passa da chuva | Excesso médio quando passa (mm) | Chuva média nesses dias (mm) |
|---|---|---|---|---|---|
| Centro-Oeste | 65 | 20215 | 5.69% | 2.9 | 1.8 |
| Nordeste | 62 | 19282 | 2.87% | 3.6 | 2.1 |
| Norte | 126 | 39186 | 10.43% | 4.7 | 3.1 |
| Sudeste | 35 | 10885 | 4.55% | 3.5 | 1.7 |
| Sul | 12 | 3732 | 9.00% | 3.2 | 1.9 |

## 6. Isso indica alagamento?

Não. No ERA5-Land, o escoamento de cada pixel nasce só da chuva que cai **nele mesmo** (o que não infiltra ou transborda do solo). O modelo não tem rios nem leva água de um pixel para outro: não existe "água que veio de cima" no escoamento de um pixel. Por isso, escoamento maior que a chuva do mesmo pixel e dia não é enchente nem alagamento; é mistura de fontes ou de janelas de horário (tabela 4). Alagamento e cheia pedem um modelo de propagação nos rios (por exemplo, o GloFAS) ou a vazão medida (ANA), que é a régua da validação (CAMELS-BR).
