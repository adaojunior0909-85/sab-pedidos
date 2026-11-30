# Protocolo D9-B, Etapa A: o k do E3 em solo encharcado × seco (2.000 pixels, 1961–10/2026)

Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_D9B_SATURACAO.md`. Pixel-meses com chuva > 5 mm. k3 = coeficiente de escoamento superficial do E3; k2 = o do próprio ERA5-Land. Encharcado = (chuva do mês ≥ p67 e chuva dos 2 meses anteriores ≥ p67) ou umidade 0–100 cm ≥ 95% do máximo do pixel.

Pixel-meses analisados: 1.434.892

## 1. Com que frequência o k3 é alto, por classe de umidade

| Classe | Pixel-meses | k3 mediano | k2 (ERA5) mediano | k3 ≥ 0,6 | k3 ≥ 0,8 | k3 ≥ 0,99 |
|---|---|---|---|---|---|---|
| encharcado | 400.369 | 0.20 | 0.08 | 4.58% | 1.42% | 0.56% |
| intermediário | 478.842 | 0.06 | 0.04 | 0.96% | 0.27% | 0.09% |
| seco ou normal | 555.681 | 0.05 | 0.03 | 0.62% | 0.16% | 0.05% |

## 2. Por região (todas as classes) e no encharcado

| Região | k3 ≥ 0,6 | k3 ≥ 0,8 | k3 ≥ 0,99 | k3 ≥ 0,8 no encharcado | k3 ≥ 0,8 no seco/normal |
|---|---|---|---|---|---|
| Centro-Oeste | 0.95% | 0.30% | 0.11% | 0.68% | 0.15% |
| Nordeste | 1.13% | 0.43% | 0.18% | 1.47% | 0.08% |
| Norte | 2.40% | 0.69% | 0.25% | 1.62% | 0.20% |
| Sudeste | 0.45% | 0.10% | 0.03% | 0.28% | 0.02% |
| Sul | 3.88% | 1.19% | 0.49% | 2.88% | 0.29% |

## 3. Por década

| Década | k3 ≥ 0,6 | k3 ≥ 0,8 | k3 ≥ 0,99 |
|---|---|---|---|
| 1960s | 1.56% | 0.56% | 0.24% |
| 1970s | 1.88% | 0.55% | 0.20% |
| 1980s | 1.76% | 0.50% | 0.18% |
| 1990s | 1.80% | 0.52% | 0.20% |
| 2000s | 1.97% | 0.63% | 0.25% |
| 2010s | 1.80% | 0.49% | 0.17% |
| 2020s | 2.15% | 0.61% | 0.19% |

## 4. 2026 (até outubro)

| Mês | Pixel-meses | k3 mediano | k3 ≥ 0,8 | encharcados |
|---|---|---|---|---|
| 01/2026 | 1990 | 0.09 | 0.4% | 13% |
| 02/2026 | 1987 | 0.14 | 0.2% | 17% |
| 03/2026 | 1999 | 0.19 | 0.6% | 34% |
| 04/2026 | 1993 | 0.17 | 2.1% | 38% |
| 05/2026 | 1649 | 0.16 | 3.6% | 30% |
| 06/2026 | 1672 | 0.07 | 2.4% | 26% |
| 07/2026 | 1467 | 0.04 | 1.0% | 13% |
| 08/2026 | 1163 | 0.03 | 0.7% | 13% |
| 09/2026 | 1671 | 0.02 | 1.3% | 8% |
| 10/2026 | 1831 | 0.02 | 0.2% | 13% |

## 5. Os pixel-meses com k3 ≥ 0,8

- quantos: 7.863 (0.55% do total)
- em mês encharcado: **72.3%**; em mês seco ou normal: **11.2%**; o resto intermediário
- escoamento entregue ÷ escoamento do ERA5 nesses meses (o fator): mediana 4.3 (5% a 95%: 2.0 a 5.0)
- k2 (o próprio ERA5) nesses meses: mediana 0.25

## Decisão (regra fixada antes)

Entre as duas faixas da regra (72% encharcado, 11% seco/normal): **o E3 fica**, e o caso vai ao responsável com estes números.
