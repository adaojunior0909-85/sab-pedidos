# D6. Estações automáticas do INMET (2025–2026) × o banco, em todas as variáveis medidas

Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Por estação: δ = (grade − estação) em 2026 menos a mesma diferença em 2025, nos mesmos meses (temperaturas, UR, VPD); nas demais, (grade ÷ estação − 1) em 2026 menos em 2025, em pontos percentuais. Δ = mediana das estações; IC 95% por reamostragem. **OK** = |Δ| ≤ tolerância; **viés** = |Δ| > tolerância com IC de um lado só. 2025 = BR-DWGD (régua); 2026 = V1.7 gravada.

Teste sintético (antes dos dados reais): +1 °C → viés em 2026 (ajuste indicado); sem viés → OK. **PASSOU**

Conta em dobro: 2185 pares estação × variável refeitos; maior diferença 5.7e-14. **OK**

## Resultado (Δ de 2026; mediana [IC 95%])

| Variável | Tolerância | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|---|
| Tmax (°C) | 0.5 | +0.3 [+0.1; +0.5] (42) **OK** | -0.2 [-0.4; +0.1] (50) **OK** | +0.0 [-0.2; +0.1] (63) **OK** | +0.2 [+0.2; +0.3] (126) **OK** | -0.0 [-0.1; +0.1] (55) **OK** | +0.1 [+0.0; +0.2] (336) **OK** |
| Tmin (°C) | 0.5 | +0.1 [-0.2; +0.3] (42) **OK** | -0.1 [-0.2; +0.0] (50) **OK** | -0.3 [-0.5; -0.1] (63) **OK** | -0.1 [-0.2; +0.0] (126) **OK** | -0.0 [-0.2; +0.1] (56) **OK** | -0.1 [-0.2; -0.0] (337) **OK** |
| Umidade relativa (p.p.) | 3.0 | -1.2 [-1.8; -0.4] (35) **OK** | -2.5 [-3.5; -1.5] (38) **OK** | -0.4 [-1.4; +0.1] (61) **OK** | -1.1 [-1.9; -0.7] (113) **OK** | -2.2 [-2.7; -1.8] (46) **OK** | -1.5 [-1.7; -1.1] (293) **OK** |
| VPD (kPa) | 0.1 | +0.05 [+0.02; +0.08] (35) **OK** | +0.09 [+0.03; +0.13] (36) **OK** | +0.01 [-0.02; +0.03] (60) **OK** | +0.04 [+0.02; +0.06] (112) **OK** | +0.05 [+0.03; +0.06] (46) **OK** | +0.04 [+0.03; +0.05] (289) **OK** |
| Radiação (%) | 5.0 | +6.4 [+4.4; +11.0] (36) **viés em 2026 (ajuste indicado)** | +4.8 [+3.8; +6.1] (44) **OK** | +0.4 [-0.7; +1.9] (54) **OK** | -0.1 [-0.6; +1.1] (117) **OK** | -0.1 [-1.7; +1.4] (39) **OK** | +1.4 [+0.7; +2.3] (290) **OK** |
| Vento a 2 m (%) | 10.0 | +3.2 [-2.2; +16.2] (38) **OK** | +23.2 [+14.7; +31.2] (43) **viés em 2026 (ajuste indicado)** | +1.8 [-2.9; +8.4] (59) **OK** | -0.9 [-3.1; +2.1] (111) **OK** | -2.2 [-10.2; +6.0] (49) **OK** | +3.2 [+0.4; +6.1] (300) **OK** |
| ETo (%) | 5.0 | +5.5 [+2.1; +9.7] (24) **viés em 2026 (ajuste indicado)** | +8.7 [+3.6; +10.4] (27) **viés em 2026 (ajuste indicado)** | -1.3 [-2.9; +0.4] (40) **OK** | -1.9 [-2.4; +0.3] (86) **OK** | -1.5 [-3.7; +0.7] (24) **OK** | +0.4 [-0.8; +1.0] (201) **OK** |
| Chuva (%) | 5.0 | -1.5 [-16.0; +3.6] (16) **OK** | -23.4 [-31.6; +4.3] (18) **inconclusivo** | -20.9 [-41.8; -10.7] (25) **viés em 2026 (ajuste indicado)** | -6.8 [-13.9; +0.4] (65) **inconclusivo** | +6.8 [+1.5; +38.9] (15) **viés em 2026 (ajuste indicado)** | -6.0 [-13.2; -0.8] (139) **viés em 2026 (ajuste indicado)** |

## Chuva: V1.8 pela regra do D5 (rede do INMET, independente da ANA)

| Região | Estações | Δ V1.7 | Δ V1.8 | Decisão (regra do D5) |
|---|---|---|---|---|
| Norte | 16 | -1.5 | +8.1 [-10.2; +12.3] | V1.8 piora (fator 1 nesta região) |
| Nordeste | 18 | -23.4 | -9.6 [-21.0; +16.2] | sem ganho (manter V1.7) |
| Centro-Oeste | 25 | -20.9 | -6.1 [-15.4; +13.2] | sem ganho (manter V1.7) |
| Sudeste | 65 | -6.8 | +3.2 [-3.8; +12.6] | V1.8 aprovada |
| Sul | 15 | +6.8 | +13.4 [+7.9; +45.2] | V1.8 piora (fator 1 nesta região) |
| Brasil | 139 | -6.0 | +3.8 [-1.0; +9.8] | V1.8 aprovada |

## Erro de representação do próprio banco em 2025 (BR-DWGD − estação; relato)

- Tmax (°C): mediana +0.01
- Tmin (°C): mediana +0.02
- Umidade relativa (p.p.): mediana +0.20
- VPD (kPa): mediana -0.01
- Radiação (%): mediana -1.62
- Vento a 2 m (%): mediana -2.70
- ETo (%): mediana -0.61
- Chuva (%): mediana -4.11

## Mês a mês (relato): mediana de (grade − estação) 2026 menos 2025, Brasil

| Variável | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tmax (°C) | -0.02 | -0.09 | -0.09 | +0.02 | +0.37 | +0.21 | +0.07 | +0.21 | -0.04 | +0.42 | - | - |
| Tmin (°C) | +0.08 | -0.13 | -0.24 | -0.09 | -0.09 | -0.11 | -0.16 | -0.04 | -0.22 | +0.02 | - | - |
| Umidade relativa (p.p.) | -1.55 | -0.86 | -1.63 | -1.37 | -1.63 | -0.81 | -0.91 | -1.54 | -1.20 | -1.97 | - | - |
| VPD (kPa) | +0.05 | +0.02 | +0.05 | +0.04 | +0.05 | +0.02 | +0.02 | +0.04 | +0.03 | +0.06 | - | - |
| Radiação (%) | +0.98 | -1.04 | +1.23 | +2.76 | +2.16 | +3.40 | +2.50 | +1.74 | -0.12 | +3.47 | - | - |
| Vento a 2 m (%) | +4.38 | +0.70 | +3.02 | +3.67 | +8.63 | +1.94 | +3.51 | +3.32 | +0.75 | +0.74 | - | - |
| ETo (%) | +0.47 | -1.79 | +0.47 | +1.90 | +2.96 | +1.75 | +2.03 | +0.12 | -1.09 | +2.94 | - | - |
| Chuva (%) | -17.91 | -11.02 | -2.67 | -0.61 | +5.33 | -1.51 | -11.45 | -33.78 | -7.88 | +1.86 | - | - |

## Sensibilidade (relatada)

- Tmax (°C), ≥ 6 meses: Brasil OK (Δ +0.10; 277 estações)
- Tmax (°C), sem fora de ± 5 desvios: Brasil OK (Δ +0.07; 330 estações)
- Tmin (°C), ≥ 6 meses: Brasil OK (Δ -0.13; 277 estações)
- Tmin (°C), sem fora de ± 5 desvios: Brasil OK (Δ -0.10; 332 estações)
- Umidade relativa (p.p.), ≥ 6 meses: Brasil OK (Δ -1.26; 225 estações)
- Umidade relativa (p.p.), sem fora de ± 5 desvios: Brasil OK (Δ -1.40; 291 estações)
- VPD (kPa), ≥ 6 meses: Brasil OK (Δ +0.03; 222 estações)
- VPD (kPa), sem fora de ± 5 desvios: Brasil OK (Δ +0.04; 284 estações)
- Radiação (%), ≥ 6 meses: Brasil OK (Δ +1.28; 195 estações)
- Radiação (%), sem fora de ± 5 desvios: Brasil OK (Δ +1.27; 273 estações)
- Vento a 2 m (%), ≥ 6 meses: Brasil OK (Δ +3.13; 228 estações)
- Vento a 2 m (%), sem fora de ± 5 desvios: Brasil OK (Δ +2.73; 281 estações)
- ETo (%), ≥ 6 meses: Brasil OK (Δ +0.67; 133 estações)
- ETo (%), sem fora de ± 5 desvios: Brasil OK (Δ +0.30; 194 estações)
- Chuva (%), ≥ 6 meses: Brasil OK (Δ -2.14; 49 estações)
- Chuva (%), sem fora de ± 5 desvios: Brasil viés em 2026 (ajuste indicado) (Δ -6.00; 131 estações)

## Cobertura

Estações com algum mês de 2026 por estado: AC 6; AL 7; AM 19; AP 4; BA 43; CE 14; DF 5; ES 11; GO 26; MA 14; MG 68; MS 27; MT 60; PA 32; PB 9; PE 16; PI 21; PR 26; RJ 26; RN 7; RO 3; RR 1; RS 98; SC 23; SE 6; SP 41; TO 20
