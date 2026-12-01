# D23 emenda 1: SAB × outras bases nas 626 estações do INMET (mesma amostra em cada par)

Ressalva: em 1961–2025 o BR-DWGD (a base do SAB) foi feito com estas estações; a comparação justa é a de 2026.
Defasagem do dia da precipitação (regra 2): era5 +0, chirps +0, persiann +0, imerg +0, gldas21 +0, power +0.

## Precipitação

| Base | Período | Escala | Dias/meses | r SAB | r base | viés SAB | viés base | SAB à frente? |
|---|---|---|---|---|---|---|---|---|
| chirps | 1981–2000 | diário | 2068493 | 0.81 | 0.46 | -2% | -3% | ✅ |
| chirps | 1981–2000 | mensal | 66327 | 0.94 | 0.93 | -2% | -3% | ✅ |
| chirps | 2001–2025 | diário | 2232064 | 0.74 | 0.47 | -5% | -3% | ✅ |
| chirps | 2001–2025 | mensal | 69441 | 0.92 | 0.91 | -4% | -2% | ❌ |
| chirps | 2026 | diário | 19642 | 0.42 | 0.45 | -14% | -12% | ❌ |
| chirps | 2026 | mensal | 322 | 0.83 | 0.93 | -11% | -4% | ❌ |
| era5 | 1961–1980 | diário | 1202674 | 0.85 | 0.41 | -2% | +3% | ✅ |
| era5 | 1961–1980 | mensal | 38411 | 0.93 | 0.76 | -2% | +3% | ✅ |
| era5 | 1981–2000 | diário | 1066642 | 0.85 | 0.46 | -2% | +5% | ✅ |
| era5 | 1981–2000 | mensal | 34224 | 0.95 | 0.84 | -2% | +5% | ✅ |
| era5 | 2001–2025 | diário | 1063262 | 0.80 | 0.48 | -4% | -5% | ✅ |
| era5 | 2001–2025 | mensal | 33429 | 0.93 | 0.85 | -4% | -5% | ✅ |
| era5 | 2026 | diário | 9902 | 0.45 | 0.46 | -15% | -18% | ❌ |
| era5 | 2026 | mensal | 205 | 0.81 | 0.83 | -10% | -16% | ❌ |
| gldas21 | 1981–2000 | diário | 113728 | 0.81 | 0.45 | -3% | +4% | ✅ |
| gldas21 | 1981–2000 | mensal | 3697 | 0.94 | 0.88 | -3% | +4% | ✅ |
| gldas21 | 2001–2025 | diário | 2176558 | 0.74 | 0.42 | -4% | +3% | ✅ |
| gldas21 | 2001–2025 | mensal | 67684 | 0.92 | 0.84 | -4% | +3% | ✅ |
| imerg | 2001–2025 | diário | 2232064 | 0.74 | 0.53 | -5% | -1% | ❌ |
| imerg | 2001–2025 | mensal | 69441 | 0.92 | 0.91 | -4% | -1% | ❌ |
| persiann | 1981–2000 | diário | 1799134 | 0.80 | 0.44 | -3% | +4% | ✅ |
| persiann | 1981–2000 | mensal | 55568 | 0.94 | 0.87 | -3% | +4% | ✅ |
| persiann | 2001–2025 | diário | 2230766 | 0.74 | 0.44 | -5% | +1% | ❌ |
| persiann | 2001–2025 | mensal | 69160 | 0.92 | 0.86 | -4% | +2% | ❌ |
| persiann | 2026 | diário | 15621 | 0.40 | 0.45 | -14% | -13% | ❌ |
| persiann | 2026 | mensal | 250 | 0.80 | 0.87 | -10% | -4% | ❌ |
| power | 1981–2000 | diário | 2068493 | 0.81 | 0.45 | -2% | -2% | ✅ |
| power | 1981–2000 | mensal | 66327 | 0.94 | 0.89 | -2% | -2% | ✅ |
| power | 2001–2025 | diário | 2232064 | 0.74 | 0.46 | -5% | -11% | ✅ |
| power | 2001–2025 | mensal | 69441 | 0.92 | 0.91 | -4% | -10% | ✅ |
| power | 2026 | diário | 22732 | 0.42 | 0.43 | -16% | -34% | ❌ |
| power | 2026 | mensal | 349 | 0.83 | 0.88 | -12% | -32% | ❌ |

## Temperatura máxima do ar

| Base | Período | Escala | Dias/meses | r SAB | r base | viés SAB | viés base | SAB à frente? |
|---|---|---|---|---|---|---|---|---|
| era5 | 1961–1980 | diário | 1168788 | 0.98 | 0.88 | -0.19 °C | -1.70 °C | ✅ |
| era5 | 1961–1980 | mensal | 37924 | 0.98 | 0.93 | -0.19 °C | -1.71 °C | ✅ |
| era5 | 1981–2000 | diário | 1058220 | 0.99 | 0.91 | -0.10 °C | -2.00 °C | ✅ |
| era5 | 1981–2000 | mensal | 34477 | 0.99 | 0.95 | -0.10 °C | -2.00 °C | ✅ |
| era5 | 2001–2025 | diário | 1007027 | 0.99 | 0.93 | -0.14 °C | -1.93 °C | ✅ |
| era5 | 2001–2025 | mensal | 32744 | 0.99 | 0.96 | -0.14 °C | -1.93 °C | ✅ |
| era5 | 2026 | diário | 7024 | 0.93 | 0.90 | -0.37 °C | -2.00 °C | ✅ |
| era5 | 2026 | mensal | 182 | 0.98 | 0.94 | -0.41 °C | -1.91 °C | ✅ |
| gldas21 | 1981–2000 | diário | 112653 | 0.99 | 0.80 | -0.08 °C | -1.62 °C | ✅ |
| gldas21 | 1981–2000 | mensal | 3674 | 0.99 | 0.85 | -0.08 °C | -1.62 °C | ✅ |
| gldas21 | 2001–2025 | diário | 2051600 | 0.99 | 0.87 | -0.10 °C | -1.73 °C | ✅ |
| gldas21 | 2001–2025 | mensal | 66527 | 0.99 | 0.90 | -0.10 °C | -1.73 °C | ✅ |
| power | 1981–2000 | diário | 2061922 | 0.99 | 0.80 | -0.07 °C | -0.69 °C | ✅ |
| power | 1981–2000 | mensal | 67134 | 0.99 | 0.84 | -0.07 °C | -0.69 °C | ✅ |
| power | 2001–2025 | diário | 2102283 | 0.99 | 0.83 | -0.10 °C | -0.63 °C | ✅ |
| power | 2001–2025 | mensal | 68178 | 0.99 | 0.85 | -0.10 °C | -0.63 °C | ✅ |
| power | 2026 | diário | 15349 | 0.93 | 0.81 | -0.23 °C | +0.52 °C | ✅ |
| power | 2026 | mensal | 363 | 0.98 | 0.87 | -0.21 °C | +0.67 °C | ✅ |

## Temperatura mínima do ar

| Base | Período | Escala | Dias/meses | r SAB | r base | viés SAB | viés base | SAB à frente? |
|---|---|---|---|---|---|---|---|---|
| era5 | 1961–1980 | diário | 1201218 | 0.98 | 0.88 | -0.07 °C | +1.02 °C | ✅ |
| era5 | 1961–1980 | mensal | 39016 | 0.98 | 0.92 | -0.08 °C | +1.02 °C | ✅ |
| era5 | 1981–2000 | diário | 1083073 | 0.99 | 0.89 | -0.04 °C | +0.72 °C | ✅ |
| era5 | 1981–2000 | mensal | 35267 | 0.99 | 0.93 | -0.04 °C | +0.71 °C | ✅ |
| era5 | 2001–2025 | diário | 1016387 | 0.99 | 0.91 | -0.04 °C | +0.55 °C | ✅ |
| era5 | 2001–2025 | mensal | 32939 | 0.99 | 0.94 | -0.04 °C | +0.54 °C | ✅ |
| era5 | 2026 | diário | 9117 | 0.92 | 0.87 | -0.47 °C | -0.14 °C | ❌ |
| era5 | 2026 | mensal | 235 | 0.96 | 0.88 | -0.57 °C | -0.24 °C | ❌ |
| gldas21 | 1981–2000 | diário | 112313 | 0.99 | 0.87 | -0.03 °C | +0.35 °C | ✅ |
| gldas21 | 1981–2000 | mensal | 3668 | 0.99 | 0.92 | -0.03 °C | +0.35 °C | ✅ |
| gldas21 | 2001–2025 | diário | 2082675 | 0.99 | 0.89 | +0.02 °C | -0.23 °C | ✅ |
| gldas21 | 2001–2025 | mensal | 67329 | 0.99 | 0.93 | +0.02 °C | -0.23 °C | ✅ |
| power | 1981–2000 | diário | 2081426 | 0.98 | 0.88 | -0.01 °C | +0.25 °C | ✅ |
| power | 1981–2000 | mensal | 67718 | 0.98 | 0.92 | -0.01 °C | +0.25 °C | ✅ |
| power | 2001–2025 | diário | 2135742 | 0.99 | 0.90 | +0.01 °C | +0.18 °C | ✅ |
| power | 2001–2025 | mensal | 69051 | 0.99 | 0.93 | +0.01 °C | +0.17 °C | ✅ |
| power | 2026 | diário | 19264 | 0.88 | 0.83 | -0.06 °C | +0.26 °C | ✅ |
| power | 2026 | mensal | 467 | 0.92 | 0.85 | -0.17 °C | +0.15 °C | ✅ |

## Radiação solar

| Base | Período | Escala | Dias/meses | r SAB | r base | viés SAB | viés base | SAB à frente? |
|---|---|---|---|---|---|---|---|---|
| era5 | 1961–1980 | diário | 804595 | 0.92 | 0.73 | -1% | +2% | ✅ |
| era5 | 1961–1980 | mensal | 25899 | 0.97 | 0.90 | -0% | +3% | ✅ |
| era5 | 1981–2000 | diário | 855796 | 0.93 | 0.77 | -1% | +3% | ✅ |
| era5 | 1981–2000 | mensal | 27607 | 0.96 | 0.91 | -1% | +4% | ✅ |
| era5 | 2001–2025 | diário | 797937 | 0.94 | 0.83 | +0% | +4% | ✅ |
| era5 | 2001–2025 | mensal | 25666 | 0.97 | 0.94 | +0% | +4% | ✅ |
| era5 | 2026 | diário | 5160 | 0.83 | 0.83 | +1% | +4% | ✅ |
| era5 | 2026 | mensal | 142 | 0.95 | 0.95 | +1% | +4% | ❌ |
| gldas21 | 1981–2000 | diário | 94699 | 0.93 | 0.69 | -0% | +1% | ✅ |
| gldas21 | 1981–2000 | mensal | 3089 | 0.96 | 0.91 | -0% | +1% | ✅ |
| gldas21 | 2001–2025 | diário | 1751588 | 0.93 | 0.79 | -1% | +5% | ✅ |
| gldas21 | 2001–2025 | mensal | 56318 | 0.96 | 0.89 | -1% | +4% | ✅ |
| power | 1981–2000 | diário | 1448183 | 0.91 | 0.84 | -0% | +4% | ✅ |
| power | 1981–2000 | mensal | 46819 | 0.95 | 0.91 | -0% | +4% | ✅ |
| power | 2001–2025 | diário | 1796572 | 0.92 | 0.89 | -1% | +3% | ✅ |
| power | 2001–2025 | mensal | 57783 | 0.96 | 0.93 | -1% | +3% | ✅ |
| power | 2026 | diário | 12301 | 0.78 | 0.83 | +1% | +4% | ❌ |
| power | 2026 | mensal | 305 | 0.92 | 0.92 | +1% | +4% | ✅ |

## Decisão (regra 4 da emenda 1, fixada antes; descritiva)

- precipitação, diário, 2026: o SAB fica à frente de 0 de 4 bases (nenhuma).
- precipitação, mensal, 2026: o SAB fica à frente de 0 de 4 bases (nenhuma).
- temperatura máxima do ar, diário, 2026: o SAB fica à frente de 2 de 2 bases (era5, power).
- temperatura máxima do ar, mensal, 2026: o SAB fica à frente de 2 de 2 bases (era5, power).
- temperatura mínima do ar, diário, 2026: o SAB fica à frente de 1 de 2 bases (power).
- temperatura mínima do ar, mensal, 2026: o SAB fica à frente de 1 de 2 bases (power).
- radiação solar, diário, 2026: o SAB fica à frente de 1 de 2 bases (era5).
- radiação solar, mensal, 2026: o SAB fica à frente de 1 de 2 bases (power).
