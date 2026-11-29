# D7. V1.9: chuva de 2026 corrigida mês a mês pelos pluviômetros (validação cruzada, 2 dobras)

Protocolo `pesquisa/PROTOCOLO_D7_V19_FATORES_MENSAIS.md`. Δ = mediana de δ dos postos (como o D5, p.p.); erro mensal = média do |razão das somas 2026 − 2025| nos meses × regiões com ≥ 10 postos. **Aprovada** se, nas duas dobras, |Δ_V1.9| Brasil ≤ |Δ_V1.8rev| + 1 e ≤ 5; ≥ 4 regiões com |Δ| ≤ 5; erro mensal ≥ 25% menor que o da V1.8 revista.

## Dobra: calibra em A, confere em B (982 postos)

| Produto | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil | Erro mensal (p.p.) |
|---|---|---|---|---|---|---|---|
| V1.7 | -4.2 | -15.0 | -11.1 | +2.7 | -4.2 | -5.7 | inf |
| V1.8 revista | -4.2 | -2.3 | -0.6 | +2.7 | +3.4 | -0.2 | inf |
| V1.9 | +3.6 | +52.8 | +16.4 | +23.5 | +8.4 | +19.6 | inf |

Condições: Brasil ❌; regiões ❌; erro mensal ✅ (inf → inf).

## Dobra: calibra em B, confere em A (982 postos)

| Produto | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil | Erro mensal (p.p.) |
|---|---|---|---|---|---|---|---|
| V1.7 | +1.6 | -17.3 | -12.4 | +2.4 | -4.2 | -4.2 | 11.5 |
| V1.8 revista | +1.6 | -6.2 | -3.3 | +2.4 | +2.6 | -0.1 | 9.6 |
| V1.9 | +17.3 | +22.5 | +7.7 | +35.5 | +20.1 | +23.4 | 22.2 |

Condições: Brasil ❌; regiões ❌; erro mensal ❌ (9.6 → 22.2).

**Resultado: V1.9 REPROVADA** (vai ao responsável; nada é gravado).

## Fatores com todos os postos (relato)

| Região | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Norte | 1.15 | 0.96 | 1.09 | 1.17 | 1.13 | 1.23 | 1.50 | 1.33 | - | - | - | - |
| Nordeste | 1.47 | 1.89 | 1.62 | 1.35 | 1.50 | 2.00 | 1.82 | 1.37 | - | - | - | - |
| Centro-Oeste | 1.28 | 1.32 | 1.26 | 1.34 | 1.40 | 1.33 | - | - | - | - | - | - |
| Sudeste | 0.99 | 1.56 | 1.26 | 1.13 | 1.23 | 1.37 | 1.93 | 1.67 | - | - | - | - |
| Sul | 1.22 | 1.65 | 1.01 | 1.10 | 1.40 | 1.09 | - | - | - | - | - | - |
