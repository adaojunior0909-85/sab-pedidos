# D5. Pluviômetros da ANA de 2026 × V1.7 (gravada) e V1.8 (proposta)

Protocolo `pesquisa/PROTOCOLO_D5_PLUVIOMETROS_2026.md`. Para cada posto: δ = (produto ÷ posto − 1) em 2026 menos (BR-DWGD ÷ posto − 1) em 2025, nos mesmos meses (tira o erro ponto × pixel, que é o mesmo nos dois anos). Δ = mediana dos postos, em pontos percentuais; IC 95% por reamostragem. **Aprovada** = |Δ_V1.8| ≤ 5 e menor que |Δ_V1.7|; **piora** = |Δ_V1.8| > |Δ_V1.7| + 2; **ajuste indicado** = |Δ_V1.8| > 5 com IC de um lado só.

Teste sintético (antes dos dados reais): fator 1,10 → V1.8 aprovada; fator 1,40 → V1.8 piora (fator 1 nesta região). **PASSOU**

Conta em dobro: 1964 postos refeitos por outra implementação; maior diferença 1.1e-13 p.p. **OK**

## Resultado

| Região | Postos | BR-DWGD 2025 ÷ posto (mediana; desvio típico) | Δ V1.7 | Δ V1.8 | Δ CHIRPS (relato) | Decisão |
|---|---|---|---|---|---|---|
| Norte | 338 | -2.7% (±12.9) | -1.0 [-4.3; +1.7] | +5.3 [+0.8; +8.2] | +6.6 [+3.9; +11.0] | **V1.8 piora (fator 1 nesta região)** |
| Nordeste | 465 | +0.0% (±13.7) | -15.8 [-18.5; -11.1] | -4.0 [-7.1; +0.2] | +5.8 [+2.8; +7.9] | **V1.8 aprovada** |
| Centro-Oeste | 284 | -5.1% (±12.1) | -11.6 [-16.4; -8.5] | -1.9 [-7.0; +0.9] | +5.3 [+2.5; +10.6] | **V1.8 aprovada** |
| Sudeste | 567 | -4.3% (±12.2) | +2.4 [-0.2; +5.7] | +9.1 [+5.4; +11.9] | +1.9 [-0.5; +4.3] | **V1.8 piora (fator 1 nesta região)** |
| Sul | 310 | -4.1% (±9.0) | -4.2 [-7.9; -1.8] | +3.0 [-0.5; +5.4] | -8.6 [-11.0; -4.2] | **V1.8 aprovada** |
| Brasil | 1964 | -3.1% (±11.9) | -5.1 [-6.6; -3.5] | +3.1 [+1.1; +4.8] | +2.6 [+1.1; +4.0] | **V1.8 aprovada** |

**Recomendação da regra (vai ao responsável; nada é gravado):** gravar a V1.8 com fator 1 em Norte, Sudeste.

Relato: **V1.8 revista** (fator 1 em Norte, Sudeste): Norte -1.0 [-4.3; +1.7]; Nordeste -4.0 [-7.1; +0.2]; Centro-Oeste -1.9 [-7.0; +0.9]; Sudeste +2.4 [-0.2; +5.7]; Sul +3.0 [-0.5; +5.4]; Brasil -0.1 [-1.5; +1.5] p.p.

## Mês a mês (relato): razão das somas de todos os postos, 2026 (produto) menos 2025 (BR-DWGD), p.p.

| Região | Mês | Postos | V1.7 | V1.8 | Fator V1.8 |
|---|---|---|---|---|---|
| Norte | 1 | 283 | -4.5 | +3.2 | 1.083 |
| Norte | 2 | 297 | +8.5 | +12.5 | 1.038 |
| Norte | 3 | 292 | -0.3 | +2.3 | 1.027 |
| Norte | 4 | 276 | -0.8 | +4.1 | 1.052 |
| Norte | 5 | 234 | -2.1 | +6.7 | 1.089 |
| Norte | 6 | 252 | +0.6 | +13.9 | 1.149 |
| Norte | 7 | 124 | -14.5 | -0.7 | 1.185 |
| Norte | 8 | 89 | -20.6 | +1.2 | 1.286 |
| Nordeste | 1 | 426 | -26.3 | -16.1 | 1.141 |
| Nordeste | 2 | 419 | -14.0 | -0.6 | 1.154 |
| Nordeste | 3 | 412 | -13.6 | -3.6 | 1.116 |
| Nordeste | 4 | 413 | -12.5 | +1.7 | 1.164 |
| Nordeste | 5 | 316 | -19.9 | -3.0 | 1.216 |
| Nordeste | 6 | 438 | -2.4 | +7.4 | 1.101 |
| Nordeste | 7 | 429 | -23.4 | -21.1 | 1.029 |
| Nordeste | 8 | 248 | +3.1 | +9.0 | 1.055 |
| Nordeste | 9 | 54 | -47.0 | -41.4 | 1.071 |
| Centro-Oeste | 1 | 234 | -14.6 | -6.9 | 1.096 |
| Centro-Oeste | 2 | 236 | -13.3 | -5.4 | 1.097 |
| Centro-Oeste | 3 | 238 | -9.7 | -1.5 | 1.094 |
| Centro-Oeste | 4 | 233 | -16.7 | -3.7 | 1.167 |
| Centro-Oeste | 5 | 251 | -2.4 | +36.0 | 1.437 |
| Centro-Oeste | 6 | 238 | -9.1 | +4.2 | 1.154 |
| Sudeste | 1 | 503 | +6.8 | +5.9 | 0.992 |
| Sudeste | 2 | 512 | +1.2 | +6.7 | 1.055 |
| Sudeste | 3 | 496 | -4.3 | +9.5 | 1.146 |
| Sudeste | 4 | 487 | -0.9 | +7.0 | 1.087 |
| Sudeste | 5 | 516 | +19.9 | +36.8 | 1.150 |
| Sudeste | 6 | 498 | -15.5 | -1.4 | 1.174 |
| Sudeste | 7 | 474 | -7.2 | +11.0 | 1.219 |
| Sudeste | 8 | 275 | -13.0 | -7.0 | 1.080 |
| Sul | 1 | 282 | -3.8 | +1.0 | 1.053 |
| Sul | 2 | 290 | -6.7 | -3.0 | 1.043 |
| Sul | 3 | 297 | +8.9 | +15.4 | 1.062 |
| Sul | 4 | 272 | +0.6 | +1.9 | 1.013 |
| Sul | 5 | 242 | -25.7 | -15.7 | 1.145 |
| Sul | 6 | 228 | -5.4 | +10.5 | 1.179 |

## Dias de chuva (relato; meses com todos os dias status 1)

- Norte: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.63, 2026 = 1.73
- Nordeste: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.59, 2026 = 1.73
- Centro-Oeste: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.75, 2026 = 1.76
- Sudeste: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.38, 2026 = 1.57
- Sul: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.42, 2026 = 1.71
- Brasil: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.54, 2026 = 1.68

## Escala ponto × pixel (relato)

- Desvio típico do BR-DWGD 2025 ÷ posto (mediana do |desvio|): 11.9% (é o erro de representação; o δ tira a parte fixa dele).
- Pixels com ≥ 2 postos: 25 (60 postos); |δ_V1.7| mediano nesses postos 19.8 p.p. × 18.7 p.p. em todos.

## Sensibilidade (relatada)

- só postos com ≥ 6 meses: Norte V1.8 piora (fator 1 nesta região) (V1.7 -0.8, V1.8 +5.8; 181 postos); Nordeste V1.8 aprovada (V1.7 -16.1, V1.8 -4.9; 399 postos); Centro-Oeste V1.8 aprovada (V1.7 -8.8, V1.8 +0.9; 118 postos); Sudeste V1.8 piora (fator 1 nesta região) (V1.7 +2.1, V1.8 +8.7; 457 postos); Sul V1.8 aprovada (V1.7 -4.6, V1.8 +3.2; 167 postos); Brasil V1.8 aprovada (V1.7 -4.5, V1.8 +3.6; 1322 postos)
- sem os postos fora de mediana ± 5 desvios: Norte V1.8 piora (fator 1 nesta região) (V1.7 -1.7, V1.8 +4.7; 324 postos); Nordeste V1.8 aprovada (V1.7 -15.7, V1.8 -3.7; 448 postos); Centro-Oeste V1.8 aprovada (V1.7 -11.3, V1.8 -1.5; 279 postos); Sudeste V1.8 piora (fator 1 nesta região) (V1.7 +2.3, V1.8 +9.0; 558 postos); Sul V1.8 aprovada (V1.7 -4.5, V1.8 +2.4; 306 postos); Brasil V1.8 aprovada (V1.7 -5.3, V1.8 +2.9; 1915 postos)
- só da rede da ANA (operada pelo SGB-CPRM): Norte V1.8 piora (fator 1 nesta região) (V1.7 -1.0, V1.8 +5.3; 338 postos); Nordeste V1.8 aprovada (V1.7 -15.8, V1.8 -4.0; 465 postos); Centro-Oeste V1.8 aprovada (V1.7 -11.6, V1.8 -1.9; 284 postos); Sudeste V1.8 piora (fator 1 nesta região) (V1.7 +2.3, V1.8 +9.0; 566 postos); Sul V1.8 aprovada (V1.7 -4.2, V1.8 +3.0; 310 postos); Brasil V1.8 aprovada (V1.7 -5.1, V1.8 +3.1; 1963 postos)

## Cobertura

Postos usados por estado: ACRE 11; ALAGOAS 19; AMAPÁ 13; AMAZONAS 91; BAHIA 197; CEARÁ 52; DISTRITO FEDERAL 5; ESPÍRITO SANTO 74; GOIÁS 82; MARANHÃO 93; MATO GROSSO 116; MATO GROSSO DO SUL 81; MINAS GERAIS 348; PARAÍBA 9; PARÁ 109; PERNAMBUCO 39; PIAUÍ 29; RIO DE JANEIRO 80; RIO GRANDE DO NORTE 20; RIO GRANDE DO SUL 212; RONDÔNIA 31; RORAIMA 27; SANTA CATARINA 98; SERGIPE 7; SÃO PAULO 65; TOCANTINS 56
Estados sem posto usável: PARANÁ.
Postos com mês completo em 2026, por mês: 1: 1837; 2: 1823; 3: 1832; 4: 1781; 5: 1612; 6: 1703; 7: 1051; 8: 630; 9: 54
Nível dos meses de 2026: {1: 13161} (1 = bruto, 2 = consistido).
