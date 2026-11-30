# D20: o mesmo "dia" para todas as variáveis (resultado)

11,908,000 pixel-dias sorteados de 1961 a 2026 (2.000 pixels). J0 = como hoje; J1 = tudo na janela da chuva (12–12 UTC).

| Região | Corr. chuva × aumento da umidade J0 → J1 | Escoamento > chuva (%) J0 → J1 | Corr. chuva × escoamento J0 → J1 |
|---|---|---|---|
| Centro-Oeste | 0.19 → 0.17 (média na janela: 0.18) | 6.8 → 6.3 | 0.15 → 0.20 |
| Nordeste | 0.22 → 0.21 (média na janela: 0.23) | 5.3 → 4.1 | 0.12 → 0.17 |
| Norte | 0.12 → 0.11 (média na janela: 0.13) | 11.5 → 10.3 | 0.17 → 0.22 |
| Sudeste | 0.27 → 0.25 (média na janela: 0.27) | 5.4 → 4.4 | 0.29 → 0.31 |
| Sul | 0.30 → 0.26 (média na janela: 0.33) | 9.7 → 7.7 | 0.39 → 0.44 |
| Brasil | 0.18 → 0.16 (média na janela: 0.18) | 8.7 → 7.6 | 0.19 → 0.24 |

Mudança das médias (Brasil, J1 ÷ J0 − 1): etreal -0.03%, transp +31.33%, escsup -0.48%, escsub -0.01%, sm5 +0.24%; temperatura do solo -0.82 °C, da folha -0.06 °C.

| Condição | Cumpre |
|---|---|
| 1. correlação chuva × aumento da umidade sobe ≥ 0,05 em todas as regiões | ❌ |
| 2. escoamento > chuva cai ≥ 80% em todas as regiões | ❌ |
| 3. médias mudam no máximo ±1% | ❌ |
| 4. 2026 × pluviômetros não cai | avaliado no D21 (alinhamento do dia pelos pluviômetros) |

## Decisão (regra fixada antes)

**Fica o J0 (como hoje)**: o J1 não cumpriu todas as condições.

Observação: com o E3 aprovado no D9, o escoamento superficial do dia passa a ser chuva × k3, que já está na janela da chuva; a condição 2 mede o escoamento gravado hoje (ERA5). Por década: `medidas_por_decada.csv`.
