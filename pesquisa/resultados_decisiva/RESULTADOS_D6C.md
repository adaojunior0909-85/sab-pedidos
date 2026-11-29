# D6C. Estações convencionais do INMET (2025–2026) × o banco, em todas as variáveis medidas

Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Por estação: δ = (grade − estação) em 2026 menos a mesma diferença em 2025, nos mesmos meses (temperaturas, UR, VPD); nas demais, (grade ÷ estação − 1) em 2026 menos em 2025, em pontos percentuais. Δ = mediana das estações; IC 95% por reamostragem. **OK** = |Δ| ≤ tolerância; **viés** = |Δ| > tolerância com IC de um lado só. 2025 = BR-DWGD (régua); 2026 = V1.7 gravada.

Teste sintético (antes dos dados reais): +1 °C → viés em 2026 (ajuste indicado); sem viés → OK. **PASSOU**

Conta em dobro: 276 pares estação × variável refeitos; maior diferença 5.7e-14. **OK**

## Resultado (Δ de 2026; mediana [IC 95%])

| Variável | Tolerância | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|---|
| Tmax (°C) | 0.5 | -0.3 [-0.5; +0.4] (8) **inconclusivo (< 15 estações)** | +0.1 [-0.1; +0.5] (12) **inconclusivo (< 15 estações)** | -0.4 [-0.6; -0.1] (7) **inconclusivo (< 15 estações)** | -0.3 [-0.7; +0.2] (9) **inconclusivo (< 15 estações)** | +0.2 (1) **inconclusivo (< 15 estações)** | -0.1 [-0.3; +0.1] (37) **OK** |
| Tmin (°C) | 0.5 | -0.1 [-0.4; +0.2] (9) **inconclusivo (< 15 estações)** | -0.2 [-0.3; +0.1] (19) **OK** | -0.7 [-1.0; -0.0] (7) **inconclusivo (< 15 estações)** | -0.4 [-0.6; -0.3] (14) **inconclusivo (< 15 estações)** | +0.2 (2) **inconclusivo (< 15 estações)** | -0.3 [-0.4; -0.1] (51) **OK** |
| Umidade relativa (p.p.) | 3.0 | -0.5 [-1.6; +1.0] (8) **inconclusivo (< 15 estações)** | -1.5 [-6.4; +0.8] (11) **inconclusivo (< 15 estações)** | -0.6 [-1.7; +0.3] (6) **inconclusivo (< 15 estações)** | -0.4 [-2.7; +0.5] (8) **inconclusivo (< 15 estações)** | -3.5 (1) **inconclusivo (< 15 estações)** | -0.7 [-1.5; -0.2] (34) **OK** |
| VPD (kPa) | 0.1 | +0.02 [-0.02; +0.04] (5) **inconclusivo (< 15 estações)** | +0.10 [-0.00; +0.27] (8) **inconclusivo (< 15 estações)** | -0.00 [-0.06; +0.01] (6) **inconclusivo (< 15 estações)** | -0.01 [-0.06; +0.10] (6) **inconclusivo (< 15 estações)** | +0.08 (1) **inconclusivo (< 15 estações)** | +0.01 [-0.01; +0.05] (26) **inconclusivo (< 30 estações)** |
| Radiação (%) | 5.0 | +5.1 [+2.7; +6.3] (7) **inconclusivo (< 15 estações)** | +1.8 [-0.2; +3.5] (12) **inconclusivo (< 15 estações)** | -1.5 (4) **inconclusivo (< 15 estações)** | -1.2 [-4.4; +4.9] (9) **inconclusivo (< 15 estações)** | +2.2 (2) **inconclusivo (< 15 estações)** | +1.3 [-0.5; +2.9] (34) **OK** |
| Vento a 2 m (%) | 10.0 | +11.7 [+0.5; +68.6] (13) **inconclusivo (< 15 estações)** | +17.0 [+7.1; +29.1] (17) **viés em 2026 (ajuste indicado)** | +19.9 [-4.8; +99.8] (6) **inconclusivo (< 15 estações)** | +8.3 [-3.6; +60.7] (10) **inconclusivo (< 15 estações)** | -2.4 (1) **inconclusivo (< 15 estações)** | +13.0 [+7.1; +22.7] (47) **viés em 2026 (ajuste indicado)** |
| ETo (%) | 5.0 | +1.0 [-0.6; +8.5] (5) **inconclusivo (< 15 estações)** | +6.7 (4) **inconclusivo (< 15 estações)** | -3.2 (3) **inconclusivo (< 15 estações)** | -4.4 (4) **inconclusivo (< 15 estações)** | - (0) **inconclusivo (< 15 estações)** | +1.0 [-3.2; +5.7] (16) **inconclusivo (< 30 estações)** |
| Chuva (%) | 5.0 | -6.8 [-10.4; +0.2] (5) **inconclusivo (< 15 estações)** | +3.9 [-13.4; +39.7] (7) **inconclusivo (< 15 estações)** | -11.3 [-20.2; +18.5] (7) **inconclusivo (< 15 estações)** | -11.7 [-19.1; -1.5] (11) **inconclusivo (< 15 estações)** | -9.2 (1) **inconclusivo (< 15 estações)** | -9.2 [-11.7; -1.5] (31) **viés em 2026 (ajuste indicado)** |

## Chuva: V1.8 pela regra do D5 (rede do INMET, independente da ANA)

| Região | Estações | Δ V1.7 | Δ V1.8 | Decisão (regra do D5) |
|---|---|---|---|---|
| Norte | 5 | - | - | inconclusivo (< 15 estações) |
| Nordeste | 7 | - | - | inconclusivo (< 15 estações) |
| Centro-Oeste | 7 | - | - | inconclusivo (< 15 estações) |
| Sudeste | 11 | - | - | inconclusivo (< 15 estações) |
| Sul | 1 | - | - | inconclusivo (< 15 estações) |
| Brasil | 31 | -9.2 | -0.8 [-3.2; +5.6] | V1.8 aprovada |

## Erro de representação do próprio banco em 2025 (BR-DWGD − estação; relato)

- Tmax (°C): mediana -0.08
- Tmin (°C): mediana -0.08
- Umidade relativa (p.p.): mediana -0.25
- VPD (kPa): mediana -0.03
- Radiação (%): mediana +0.19
- Vento a 2 m (%): mediana +10.40
- ETo (%): mediana +1.98
- Chuva (%): mediana -7.50

## Mês a mês (relato): mediana de (grade − estação) 2026 menos 2025, Brasil

| Variável | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tmax (°C) | -0.22 | -0.41 | -0.19 | -0.14 | +0.08 | -0.25 | -0.32 | -0.55 | -0.45 | -0.16 | - | - |
| Tmin (°C) | -0.10 | -0.15 | -0.32 | -0.44 | -0.31 | -0.33 | -0.34 | -0.25 | -0.21 | -0.25 | - | - |
| Umidade relativa (p.p.) | -1.33 | -0.13 | -0.90 | -0.94 | -1.94 | -0.91 | -1.34 | -0.59 | -1.10 | -2.12 | - | - |
| VPD (kPa) | +0.04 | +0.02 | +0.02 | +0.04 | +0.07 | +0.02 | -0.01 | -0.02 | -0.02 | +0.07 | - | - |
| Radiação (%) | +3.28 | -1.06 | +1.68 | +2.21 | +1.16 | +1.46 | +0.89 | -1.45 | -4.60 | +2.28 | - | - |
| Vento a 2 m (%) | +14.53 | +24.55 | +11.10 | +8.54 | +21.07 | +5.46 | +10.76 | +22.46 | +4.06 | +11.16 | - | - |
| ETo (%) | +4.48 | -1.88 | -0.27 | +1.12 | +4.85 | -0.66 | -1.88 | -0.18 | -7.67 | +3.18 | - | - |
| Chuva (%) | -9.94 | +2.85 | -13.07 | -17.38 | -1.20 | -11.02 | +19.43 | -2.70 | -16.03 | -6.25 | - | - |

## Sensibilidade (relatada)

- Tmax (°C), ≥ 6 meses: Brasil OK (Δ -0.18; 30 estações)
- Tmax (°C), sem fora de ± 5 desvios: Brasil OK (Δ -0.14; 36 estações)
- Tmin (°C), ≥ 6 meses: Brasil OK (Δ -0.31; 37 estações)
- Tmin (°C), sem fora de ± 5 desvios: Brasil OK (Δ -0.29; 49 estações)
- Umidade relativa (p.p.), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ -0.78; 27 estações)
- Umidade relativa (p.p.), sem fora de ± 5 desvios: Brasil OK (Δ -0.58; 32 estações)
- VPD (kPa), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ +0.02; 21 estações)
- VPD (kPa), sem fora de ± 5 desvios: Brasil inconclusivo (< 30 estações) (Δ +0.01; 23 estações)
- Radiação (%), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ +1.06; 24 estações)
- Radiação (%), sem fora de ± 5 desvios: Brasil OK (Δ +1.43; 33 estações)
- Vento a 2 m (%), ≥ 6 meses: Brasil viés em 2026 (ajuste indicado) (Δ +12.38; 37 estações)
- Vento a 2 m (%), sem fora de ± 5 desvios: Brasil viés em 2026 (ajuste indicado) (Δ +11.71; 41 estações)
- ETo (%), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ +1.19; 12 estações)
- ETo (%), sem fora de ± 5 desvios: Brasil inconclusivo (< 30 estações) (Δ +0.98; 16 estações)
- Chuva (%), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ -9.53; 19 estações)
- Chuva (%), sem fora de ± 5 desvios: Brasil inconclusivo (< 30 estações) (Δ -9.53; 27 estações)

## Cobertura

Estações com algum mês de 2026 por estado: AC 1; AL 6; AM 7; AP 2; BA 11; CE 5; DF 2; GO 8; MA 5; MG 22; MS 1; MT 6; PA 10; PB 8; PE 7; PI 4; PR 6; RJ 8; RN 5; RR 2; RS 11; SC 1; SE 1; SP 5; TO 6
