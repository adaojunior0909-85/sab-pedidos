# Emenda 6 do D35, item M6: M2g nos pixels da grade, 2026 (04/12/2026 07:18, Brasília)

921 pixels, 9209 pixel-meses (`m2_pixels/pixel_mes_2026.csv`, sem Earth Engine). M2g = M2 limitado à precipitação do mês; recuo para o M0 no pixel inteiro quando o M2 precisou do limite ou ficou no limite do modelo em mais de 20% dos meses. Regras fixadas antes (emenda 6).

## Antes (o que o m2_pixels mediu) e a física do próprio M0

- M2 sem limite > precipitação: 12.0% dos pixel-meses; no limite do modelo: 8.1%.
- **M0 (atual) > precipitação: 6.4% dos pixel-meses** (o escoamento atual também passa da precipitação do mês em parte dos casos; o mês pode receber água do anterior).

## Metade de escolha: não passa

| Região | Pixels | Recuados | Volume cortado | No limite | M0 (mediana) | M2g (mediana) | M2g − M0 | Bacias 2026 (M2 − M0, viés %) | Mesma direção? | Decisão |
|---|---|---|---|---|---|---|---|---|---|---|
| Norte | 99 | 28% | 1.5% | 0.1% | 35.0 | 45.6 | +0.6 | +3.5 | sim | passa |
| Nordeste | 100 | 26% | 0.9% | 3.8% | 1.1 | 1.1 | +0.0 | -7.0 | não | não passa |
| Centro-Oeste | 100 | 47% | - | - | - | - | - | - | - | região no M0 (d) |
| Sudeste | 100 | 45% | - | - | - | - | - | - | - | região no M0 (d) |
| Sul | 61 | 0% | 0.1% | 0.3% | 38.5 | 41.7 | +4.6 | +9.3 | sim | passa |

## Metade de conferência: não passa

| Região | Pixels | Recuados | Volume cortado | No limite | M0 (mediana) | M2g (mediana) | M2g − M0 | Bacias 2026 (M2 − M0, viés %) | Mesma direção? | Decisão |
|---|---|---|---|---|---|---|---|---|---|---|
| Norte | 100 | 21% | 1.4% | 0.1% | 38.8 | 53.1 | +2.0 | +3.5 | sim | passa |
| Nordeste | 100 | 23% | 0.5% | 6.1% | 0.7 | 0.6 | +0.0 | -7.0 | não | não passa |
| Centro-Oeste | 100 | 63% | - | - | - | - | - | - | - | região no M0 (d) |
| Sudeste | 100 | 48% | - | - | - | - | - | - | - | região no M0 (d) |
| Sul | 61 | 0% | 0.0% | 0.3% | 39.7 | 39.5 | +4.3 | +9.3 | sim | passa |

## Amostra inteira (só leitura)

| Região | Pixels | Pixels recuados |
|---|---|---|
| Norte | 199 | 25% |
| Nordeste | 200 | 24% |
| Centro-Oeste | 200 | 55% |
| Sudeste | 200 | 46% |
| Sul | 122 | 0% |

**Decisão M6 (regra fixada antes):** **Não passa: na grade fica o M0.**

