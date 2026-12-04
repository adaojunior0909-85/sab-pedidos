# Emenda 7 do D35, itens locais (M7, U7, S7, W7, Q7) (04/12/2026 10:36, Brasília)

Regras fixadas antes de rodar (emenda 7, commit 67fec45). Sem Earth Engine; nada gravado em asset.

## Decisões

- **M7:** **Passa: M7reg** (Norte: M2g, Nordeste: M0, Centro-Oeste: M2s, Sudeste: M2s, Sul: M2g). Pode ir ao SAB_SIM numa rodada própria.
- **U7:** **Entra o U0b.**
- **S7:** **Entra λ = 0.00 no Sul** (o fator da V1.8 no Sul com o efeito encolhido).
- **W7:** **Nenhum candidato passa: fica a V1.8 (W0).**
- **Q7:** **28 estações marcadas saem das medidas (não da grade).** Nenhum recuo de pixel fica indicado onde a coluna "Recuo no pixel?" diz "não".

## M7. Escoamento na grade (922 pixels de 2026, metades da emenda 6)

Conferências por região: (a) volume cortado ≤ 5%; (b) pixel-meses no limite do modelo ≤ 5%; (c) direção da mudança igual à das bacias de 2026 (M2 − M0); (d) recuados ≤ 30% (pixels no M2g; pixel-meses no M2pm). Região no M0 = sem mudança. M7reg (melhor por região na escolha, ordem M2g, M2s, M2pm, M0): Norte: M2g, Nordeste: M0, Centro-Oeste: M2s, Sudeste: M2s, Sul: M2g.

| Candidato | Metade | Região | Usa | Recuados | Volume cortado | No limite | Mudança mediana (mm/mês) | Bacias 2026 (pontos de viés) | Mesma direção? | Passa? |
|---|---|---|---|---|---|---|---|---|---|---|
| M2gNS | escolha | Norte | M2g | 28% | 1.5% | 0.1% | +0.6 | +3.5 | sim | sim |
| M2gNS | escolha | Nordeste | M0 | 0% | 0.0% | 0.0% | +0.0 | -7.0 | — | sim |
| M2gNS | escolha | Centro-Oeste | M0 | 0% | 0.0% | 0.0% | +0.0 | +18.6 | — | sim |
| M2gNS | escolha | Sudeste | M0 | 0% | 0.0% | 0.0% | +0.0 | +2.8 | — | sim |
| M2gNS | escolha | Sul | M2g | 0% | 0.1% | 0.3% | +4.6 | +9.3 | sim | sim |
| M2gNS | conferência | Norte | M2g | 21% | 1.4% | 0.1% | +2.0 | +3.5 | sim | sim |
| M2gNS | conferência | Nordeste | M0 | 0% | 0.0% | 0.0% | +0.0 | -7.0 | — | sim |
| M2gNS | conferência | Centro-Oeste | M0 | 0% | 0.0% | 0.0% | +0.0 | +18.6 | — | sim |
| M2gNS | conferência | Sudeste | M0 | 0% | 0.0% | 0.0% | +0.0 | +2.8 | — | sim |
| M2gNS | conferência | Sul | M2g | 0% | 0.0% | 0.3% | +4.3 | +9.3 | sim | sim |
| M2pm | escolha | Norte | M2pm | 18% | 0.0% | 0.0% | +1.8 | +3.5 | sim | sim |
| M2pm | escolha | Nordeste | M2pm | 16% | 0.0% | 0.0% | +0.0 | -7.0 | não | não |
| M2pm | escolha | Centro-Oeste | M2pm | 22% | 0.0% | 0.0% | +0.2 | +18.6 | sim | sim |
| M2pm | escolha | Sudeste | M2pm | 23% | 0.0% | 0.0% | +0.8 | +2.8 | sim | sim |
| M2pm | escolha | Sul | M2pm | 1% | 0.0% | 0.0% | +4.5 | +9.3 | sim | sim |
| M2pm | conferência | Norte | M2pm | 16% | 0.0% | 0.0% | +2.6 | +3.5 | sim | sim |
| M2pm | conferência | Nordeste | M2pm | 15% | 0.0% | 0.0% | +0.0 | -7.0 | não | não |
| M2pm | conferência | Centro-Oeste | M2pm | 30% | 0.0% | 0.0% | +0.1 | +18.6 | sim | não |
| M2pm | conferência | Sudeste | M2pm | 25% | 0.0% | 0.0% | +0.2 | +2.8 | sim | sim |
| M2pm | conferência | Sul | M2pm | 1% | 0.0% | 0.0% | +4.2 | +9.3 | sim | sim |
| M2s | escolha | Norte | M2s | 0% | 1.1% | 0.0% | +1.5 | +3.5 | sim | sim |
| M2s | escolha | Nordeste | M2s | 0% | 1.6% | 0.0% | +0.0 | -7.0 | não | não |
| M2s | escolha | Centro-Oeste | M2s | 0% | 2.0% | 0.0% | +0.5 | +18.6 | sim | sim |
| M2s | escolha | Sudeste | M2s | 0% | 1.8% | 0.0% | +1.7 | +2.8 | sim | sim |
| M2s | escolha | Sul | M2s | 0% | 0.4% | 0.0% | +2.1 | +9.3 | sim | sim |
| M2s | conferência | Norte | M2s | 0% | 1.0% | 0.0% | +1.9 | +3.5 | sim | sim |
| M2s | conferência | Nordeste | M2s | 0% | 1.0% | 0.0% | +0.0 | -7.0 | não | não |
| M2s | conferência | Centro-Oeste | M2s | 0% | 3.0% | 0.0% | +0.8 | +18.6 | sim | sim |
| M2s | conferência | Sudeste | M2s | 0% | 1.9% | 0.0% | +1.3 | +2.8 | sim | sim |
| M2s | conferência | Sul | M2s | 0% | 0.1% | 0.0% | +2.0 | +9.3 | sim | sim |
| M2g (emenda 6) | escolha | Norte | M2g | 28% | 1.5% | 0.1% | +0.6 | +3.5 | sim | sim |
| M2g (emenda 6) | escolha | Nordeste | M2g | 26% | 0.9% | 3.8% | +0.0 | -7.0 | não | não |
| M2g (emenda 6) | escolha | Centro-Oeste | M2g | 47% | 1.6% | 2.5% | +0.0 | +18.6 | não | não |
| M2g (emenda 6) | escolha | Sudeste | M2g | 45% | 1.5% | 7.5% | +0.0 | +2.8 | não | não |
| M2g (emenda 6) | escolha | Sul | M2g | 0% | 0.1% | 0.3% | +4.6 | +9.3 | sim | sim |
| M2g (emenda 6) | conferência | Norte | M2g | 21% | 1.4% | 0.1% | +2.0 | +3.5 | sim | sim |
| M2g (emenda 6) | conferência | Nordeste | M2g | 23% | 0.5% | 6.1% | +0.0 | -7.0 | não | não |
| M2g (emenda 6) | conferência | Centro-Oeste | M2g | 63% | 1.5% | 2.7% | +0.0 | +18.6 | não | não |
| M2g (emenda 6) | conferência | Sudeste | M2g | 48% | 1.7% | 6.7% | +0.0 | +2.8 | não | não |
| M2g (emenda 6) | conferência | Sul | M2g | 0% | 0.0% | 0.3% | +4.3 | +9.3 | sim | sim |
| M7reg | escolha | Norte | M2g | 28% | 1.5% | 0.1% | +0.6 | +3.5 | sim | sim |
| M7reg | escolha | Nordeste | M0 | 0% | 0.0% | 0.0% | +0.0 | -7.0 | — | sim |
| M7reg | escolha | Centro-Oeste | M2s | 0% | 2.0% | 0.0% | +0.5 | +18.6 | sim | sim |
| M7reg | escolha | Sudeste | M2s | 0% | 1.8% | 0.0% | +1.7 | +2.8 | sim | sim |
| M7reg | escolha | Sul | M2g | 0% | 0.1% | 0.3% | +4.6 | +9.3 | sim | sim |
| M7reg | conferência | Norte | M2g | 21% | 1.4% | 0.1% | +2.0 | +3.5 | sim | sim |
| M7reg | conferência | Nordeste | M0 | 0% | 0.0% | 0.0% | +0.0 | -7.0 | — | sim |
| M7reg | conferência | Centro-Oeste | M2s | 0% | 3.0% | 0.0% | +0.8 | +18.6 | sim | sim |
| M7reg | conferência | Sudeste | M2s | 0% | 1.9% | 0.0% | +1.3 | +2.8 | sim | sim |
| M7reg | conferência | Sul | M2g | 0% | 0.0% | 0.3% | +4.3 | +9.3 | sim | sim |

| Candidato | Passa nas duas metades? | Regiões com M2 (alguma forma) |
|---|---|---|
| M2gNS | sim | 2 (Norte: M2g, Sul: M2g) |
| M2pm | não | 5 (Norte: M2pm, Nordeste: M2pm, Centro-Oeste: M2pm, Sudeste: M2pm, Sul: M2pm) |
| M2s | não | 5 (Norte: M2s, Nordeste: M2s, Centro-Oeste: M2s, Sudeste: M2s, Sul: M2s) |
| M2g (emenda 6) | não | 5 (Norte: M2g, Nordeste: M2g, Centro-Oeste: M2g, Sudeste: M2g, Sul: M2g) |
| M7reg | sim | 4 (Norte: M2g, Centro-Oeste: M2s, Sudeste: M2s, Sul: M2g) |

**Decisão M7 (regra fixada antes):** **Passa: M7reg** (Norte: M2g, Nordeste: M0, Centro-Oeste: M2s, Sudeste: M2s, Sul: M2g). Pode ir ao SAB_SIM numa rodada própria.

Ressalva: a grade só confere a física e a direção; a melhora contra a vazão vem das bacias (M2r, emenda 5).

## U7. Umidade do solo 0–5 cm contra o SMAP L3 (metades e anos da emenda 6)

| Candidato | Metade | Veredito D35 (|viés|) | |viés| mediano U0 → cand. | ubRMSE mediano U0 → cand. | r anomalias | Passa? |
|---|---|---|---|---|---|---|
| U0b | escolha | entra | 0.061 → 0.049 | 0.061 → 0.060 | 0.485 → 0.484 | sim |
| U0b50 | escolha | entra | 0.061 → 0.054 | 0.061 → 0.058 | 0.485 → 0.485 | sim |
| U0bc | escolha | entra | 0.061 → 0.045 | 0.061 → 0.059 | 0.485 → 0.485 | sim |
| U0b | conferência | entra | 0.062 → 0.054 | 0.061 → 0.054 | 0.475 → 0.475 | sim |
| U0b50 | conferência | entra | 0.062 → 0.057 | 0.061 → 0.056 | 0.475 → 0.477 | sim |
| U0bc | conferência | entra | 0.062 → 0.047 | 0.061 → 0.054 | 0.475 → 0.473 | sim |

**Decisão U7 (regra fixada antes; empate ≤ 0,002 → o mais simples, U0b, U0b50, U0bc):** **Entra o U0b.**

### U0b (conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 980 | |viés| m³/m³ | 0.062 | 0.054 | -0.008 (-0.014 a -0.002) | melhora |
| Brasil | Brasil | 980 | ubRMSE m³/m³ | 0.061 | 0.054 | -0.006 (-0.008 a -0.004) | melhora |
| regiao | Norte | 443 | |viés| m³/m³ | 0.088 | 0.070 | -0.018 (-0.030 a -0.007) | melhora |
| regiao | Norte | 443 | ubRMSE m³/m³ | 0.082 | 0.078 | -0.005 (-0.008 a -0.002) | melhora |
| regiao | Nordeste | 172 | |viés| m³/m³ | 0.027 | 0.028 | +0.001 (-0.003 a +0.004) | neutro |
| regiao | Nordeste | 172 | ubRMSE m³/m³ | 0.041 | 0.039 | -0.001 (-0.003 a -0.000) | melhora |
| regiao | Centro-Oeste | 192 | |viés| m³/m³ | 0.048 | 0.053 | +0.006 (-0.009 a +0.012) | neutro |
| regiao | Centro-Oeste | 192 | ubRMSE m³/m³ | 0.056 | 0.047 | -0.009 (-0.011 a -0.006) | melhora |
| regiao | Sudeste | 112 | |viés| m³/m³ | 0.056 | 0.058 | +0.002 (-0.005 a +0.006) | neutro |
| regiao | Sudeste | 112 | ubRMSE m³/m³ | 0.050 | 0.040 | -0.010 (-0.013 a -0.008) | melhora |
| regiao | Sul | 61 | |viés| m³/m³ | 0.076 | 0.072 | -0.004 (-0.013 a +0.004) | neutro |
| regiao | Sul | 61 | ubRMSE m³/m³ | 0.060 | 0.060 | +0.000 (-0.005 a +0.003) | neutro |
| clima | semiárido | 90 | |viés| m³/m³ | 0.025 | 0.024 | -0.001 (-0.008 a +0.004) | neutro |
| clima | semiárido | 90 | ubRMSE m³/m³ | 0.041 | 0.038 | -0.003 (-0.004 a -0.001) | melhora |
| clima | subúmido seco | 66 | |viés| m³/m³ | 0.042 | 0.045 | +0.003 (-0.007 a +0.009) | neutro |
| clima | subúmido seco | 66 | ubRMSE m³/m³ | 0.044 | 0.040 | -0.004 (-0.008 a -0.000) | melhora |
| clima | subúmido úmido | 314 | |viés| m³/m³ | 0.039 | 0.047 | +0.008 (+0.000 a +0.018) | neutro |
| clima | subúmido úmido | 314 | ubRMSE m³/m³ | 0.047 | 0.042 | -0.005 (-0.008 a -0.004) | melhora |
| clima | úmido | 421 | |viés| m³/m³ | 0.091 | 0.069 | -0.022 (-0.030 a -0.014) | melhora |
| clima | úmido | 421 | ubRMSE m³/m³ | 0.082 | 0.077 | -0.005 (-0.009 a -0.003) | melhora |
| clima | muito úmido | 89 | |viés| m³/m³ | 0.086 | 0.052 | -0.034 (-0.067 a -0.018) | melhora |
| clima | muito úmido | 89 | ubRMSE m³/m³ | 0.080 | 0.077 | -0.003 (-0.008 a -0.001) | melhora |

### U0b50 (conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 980 | |viés| m³/m³ | 0.062 | 0.057 | -0.005 (-0.010 a -0.000) | melhora |
| Brasil | Brasil | 980 | ubRMSE m³/m³ | 0.061 | 0.056 | -0.004 (-0.006 a -0.003) | melhora |
| regiao | Norte | 443 | |viés| m³/m³ | 0.088 | 0.076 | -0.011 (-0.020 a -0.005) | melhora |
| regiao | Norte | 443 | ubRMSE m³/m³ | 0.082 | 0.078 | -0.005 (-0.007 a -0.003) | melhora |
| regiao | Nordeste | 172 | |viés| m³/m³ | 0.027 | 0.028 | +0.000 (-0.003 a +0.003) | neutro |
| regiao | Nordeste | 172 | ubRMSE m³/m³ | 0.041 | 0.039 | -0.001 (-0.002 a -0.000) | melhora |
| regiao | Centro-Oeste | 192 | |viés| m³/m³ | 0.048 | 0.047 | -0.001 (-0.007 a +0.007) | neutro |
| regiao | Centro-Oeste | 192 | ubRMSE m³/m³ | 0.056 | 0.050 | -0.005 (-0.007 a -0.003) | melhora |
| regiao | Sudeste | 112 | |viés| m³/m³ | 0.056 | 0.057 | +0.002 (-0.003 a +0.003) | neutro |
| regiao | Sudeste | 112 | ubRMSE m³/m³ | 0.050 | 0.041 | -0.008 (-0.010 a -0.007) | melhora |
| regiao | Sul | 61 | |viés| m³/m³ | 0.076 | 0.074 | -0.002 (-0.009 a +0.002) | neutro |
| regiao | Sul | 61 | ubRMSE m³/m³ | 0.060 | 0.058 | -0.001 (-0.005 a +0.001) | neutro |
| clima | semiárido | 90 | |viés| m³/m³ | 0.025 | 0.022 | -0.003 (-0.004 a +0.003) | neutro |
| clima | semiárido | 90 | ubRMSE m³/m³ | 0.041 | 0.039 | -0.002 (-0.003 a -0.001) | melhora |
| clima | subúmido seco | 66 | |viés| m³/m³ | 0.042 | 0.042 | +0.000 (-0.005 a +0.005) | neutro |
| clima | subúmido seco | 66 | ubRMSE m³/m³ | 0.044 | 0.041 | -0.003 (-0.006 a -0.000) | melhora |
| clima | subúmido úmido | 314 | |viés| m³/m³ | 0.039 | 0.044 | +0.004 (-0.002 a +0.009) | neutro |
| clima | subúmido úmido | 314 | ubRMSE m³/m³ | 0.047 | 0.043 | -0.004 (-0.007 a -0.003) | melhora |
| clima | úmido | 421 | |viés| m³/m³ | 0.091 | 0.078 | -0.013 (-0.019 a -0.006) | melhora |
| clima | úmido | 421 | ubRMSE m³/m³ | 0.082 | 0.078 | -0.004 (-0.007 a -0.002) | melhora |
| clima | muito úmido | 89 | |viés| m³/m³ | 0.086 | 0.065 | -0.021 (-0.044 a -0.008) | melhora |
| clima | muito úmido | 89 | ubRMSE m³/m³ | 0.080 | 0.076 | -0.004 (-0.008 a -0.002) | melhora |

### U0bc (conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 980 | |viés| m³/m³ | 0.062 | 0.047 | -0.015 (-0.021 a -0.008) | melhora |
| Brasil | Brasil | 980 | ubRMSE m³/m³ | 0.061 | 0.054 | -0.007 (-0.008 a -0.005) | melhora |
| regiao | Norte | 443 | |viés| m³/m³ | 0.088 | 0.060 | -0.028 (-0.040 a -0.019) | melhora |
| regiao | Norte | 443 | ubRMSE m³/m³ | 0.082 | 0.078 | -0.004 (-0.007 a -0.002) | melhora |
| regiao | Nordeste | 172 | |viés| m³/m³ | 0.027 | 0.030 | +0.002 (-0.002 a +0.006) | neutro |
| regiao | Nordeste | 172 | ubRMSE m³/m³ | 0.041 | 0.040 | -0.001 (-0.002 a +0.000) | neutro |
| regiao | Centro-Oeste | 192 | |viés| m³/m³ | 0.048 | 0.043 | -0.004 (-0.017 a +0.003) | neutro |
| regiao | Centro-Oeste | 192 | ubRMSE m³/m³ | 0.056 | 0.046 | -0.009 (-0.011 a -0.006) | melhora |
| regiao | Sudeste | 112 | |viés| m³/m³ | 0.056 | 0.058 | +0.002 (-0.007 a +0.009) | neutro |
| regiao | Sudeste | 112 | ubRMSE m³/m³ | 0.050 | 0.040 | -0.010 (-0.012 a -0.008) | melhora |
| regiao | Sul | 61 | |viés| m³/m³ | 0.076 | 0.072 | -0.004 (-0.013 a +0.004) | neutro |
| regiao | Sul | 61 | ubRMSE m³/m³ | 0.060 | 0.059 | -0.001 (-0.006 a +0.003) | neutro |
| clima | semiárido | 90 | |viés| m³/m³ | 0.025 | 0.023 | -0.002 (-0.004 a +0.002) | neutro |
| clima | semiárido | 90 | ubRMSE m³/m³ | 0.041 | 0.038 | -0.002 (-0.004 a -0.001) | melhora |
| clima | subúmido seco | 66 | |viés| m³/m³ | 0.042 | 0.040 | -0.001 (-0.012 a +0.009) | neutro |
| clima | subúmido seco | 66 | ubRMSE m³/m³ | 0.044 | 0.040 | -0.004 (-0.007 a -0.001) | melhora |
| clima | subúmido úmido | 314 | |viés| m³/m³ | 0.039 | 0.040 | +0.001 (-0.004 a +0.004) | neutro |
| clima | subúmido úmido | 314 | ubRMSE m³/m³ | 0.047 | 0.041 | -0.006 (-0.009 a -0.004) | melhora |
| clima | úmido | 421 | |viés| m³/m³ | 0.091 | 0.069 | -0.022 (-0.031 a -0.012) | melhora |
| clima | úmido | 421 | ubRMSE m³/m³ | 0.082 | 0.077 | -0.005 (-0.008 a -0.002) | melhora |
| clima | muito úmido | 89 | |viés| m³/m³ | 0.086 | 0.049 | -0.037 (-0.067 a -0.018) | melhora |
| clima | muito úmido | 89 | ubRMSE m³/m³ | 0.080 | 0.077 | -0.003 (-0.007 a -0.002) | melhora |

## S7. Precipitação do Sul na V1.8: efeito do fator encolhido (λ)

Automáticas do Sul: 111 (escolha 55, conferência 56; sorteio da emenda 5 aplicado à lista do Sul); ANA no Sul (independente): 45. s_λ = s_V1.7 × (s_V1.8 ÷ s_V1.7)^λ por estação (aproximação pelo total do período; λ = 1 é a V1.8, λ = 0 a V1.7).

| λ | Escolha: |viés| mediano | Escolha: viés do total | Conferência (automáticas): |viés| mediano | ANA: |viés| mediano | ANA: viés do total |
|---|---|---|---|---|---|
| 0.00 | 7.1% | +2.1% | 8.0% | 17.1% | -3.8% |
| 0.25 | 7.2% | +4.1% | 9.8% | 15.6% | -1.5% |
| 0.50 | 9.9% | +6.2% | 12.5% | 14.6% | +0.8% |
| 0.75 | 12.4% | +8.4% | 14.7% | 14.9% | +3.2% |
| 1.00 | 14.9% | +10.6% | 16.6% | 15.5% | +5.7% |

λ escolhido na metade de escolha (menor |viés| mediano): **0.00**.

| Conferência | n | |viés| mediano V1.8 → λ escolhido (pontos) | Mudança (IC 95%) | Situação |
|---|---|---|---|---|
| automáticas (outra metade) | 56 | 16.6% → 8.0% | -8.6 (-10.0 a -4.3) | melhora |
| ANA no Sul (independente) | 45 | 15.5% → 17.1% | +1.5 (-5.6 a +5.9) | neutro |

Leitura (convencionais do Sul, D25, 8 estações, diário exato, não independentes): |viés| mediano por λ: 0.00: 15.2% (viés do total -20.3%); 0.25: 13.6% (viés do total -18.5%); 0.50: 13.2% (viés do total -16.6%); 0.75: 12.8% (viés do total -14.7%); 1.00: 12.3% (viés do total -12.7%).

**Decisão S7 (regra fixada antes):** **Entra λ = 0.00 no Sul** (o fator da V1.8 no Sul com o efeito encolhido).

## W7. Velocidade do vento a 2 m na V1.8 (convencionais do D25, 2026, metades por região)

Fatores da metade de escolha (Σ estação ÷ Σ SAB, regiões fora do Nordeste com viés > 10%): Norte × 0.728 (aditivo -0.28 m/s), Centro-Oeste × 0.467 (aditivo -0.55 m/s), Sudeste × 0.551 (aditivo -0.48 m/s), Sul × 1.184 (aditivo +0.30 m/s).

Leitura do achado (conferência): KGE mensal do conjunto V1.7 0.35 → V1.8 0.29; KGE mensal mediano por estação V1.7 0.23 → V1.8 0.24.

| Candidato | |viés| mediano W0 → cand. | KGE mensal mediano W0 → cand. | KGE do conjunto mensal (W0 → cand.) | KGE do conjunto diário | Veredito D35 | Passa? |
|---|---|---|---|---|---|---|
| Wa | 33.6% → 33.6% | 0.24 → 0.24 | 0.29 → 0.29 | 0.32 → 0.33 | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |
| Wr | 33.6% → 42.9% | 0.24 → 0.27 | 0.29 → 0.42 | 0.32 → 0.40 | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |
| Wra | 33.6% → 40.9% | 0.24 → 0.18 | 0.29 → 0.43 | 0.32 → 0.42 | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |

Sensibilidade temporal (fator de jan–jun na escolha, medido em jul–nov na conferência): Norte: viés V1.8 +52.1% → Wr +16.8%; Centro-Oeste: viés V1.8 +12.1% → Wr -50.6%; Sudeste: viés V1.8 -14.2% → Wr -54.8%; Sul: viés V1.8 -6.1% → Wr +19.5%.

**Decisão W7 (regra fixada antes):** **Nenhum candidato passa: fica a V1.8 (W0).**

### Wa (conferência)

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 27 | |viés| % | 33.645 | 33.644 | -0.000 (-0.117 a +0.607) | neutro |
| Brasil | Brasil | 26 | KGE | 0.238 | 0.240 | +0.002 (-0.001 a +0.013) | neutro |
| regiao | Norte | 5 | |viés| % | 96.500 | 96.500 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Norte | 4 | KGE | -0.074 | -0.074 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Nordeste | 9 | |viés| % | 28.609 | 28.601 | -0.007 (-0.117 a +0.607) | pequeno |
| regiao | Nordeste | 9 | KGE | 0.176 | 0.189 | +0.013 (-0.002 a +0.013) | pequeno |
| regiao | Centro-Oeste | 4 | |viés| % | 43.639 | 43.639 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Centro-Oeste | 4 | KGE | 0.267 | 0.267 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Sudeste | 6 | |viés| % | 38.483 | 38.483 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Sudeste | 6 | KGE | 0.450 | 0.450 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Sul | 3 | |viés| % | 20.718 | 20.718 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Sul | 3 | KGE | 0.291 | 0.291 | +0.000 (+0.000 a +0.000) | pequeno |

### Wr (conferência)

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 27 | |viés| % | 33.645 | 42.913 | +8.442 (-19.480 a +26.020) | aviso |
| Brasil | Brasil | 26 | KGE | 0.238 | 0.274 | +0.035 (-0.140 a +0.239) | neutro |
| regiao | Norte | 5 | |viés| % | 96.500 | 61.488 | -19.544 (-297.336 a +22.490) | pequeno |
| regiao | Norte | 4 | KGE | -0.074 | 0.079 | +0.154 (-0.093 a +2.949) | pequeno |
| regiao | Nordeste | 9 | |viés| % | 28.609 | 28.609 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Nordeste | 9 | KGE | 0.176 | 0.176 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Centro-Oeste | 4 | |viés| % | 43.639 | 38.670 | -4.969 (-118.449 a +50.603) | pequeno |
| regiao | Centro-Oeste | 4 | KGE | 0.267 | 0.448 | +0.180 (-0.365 a +0.821) | pequeno |
| regiao | Sudeste | 6 | |viés| % | 38.483 | 52.036 | +13.554 (-54.360 a +38.986) | pequeno |
| regiao | Sudeste | 6 | KGE | 0.450 | 0.246 | -0.204 (-0.261 a +0.350) | pequeno |
| regiao | Sul | 3 | |viés| % | 20.718 | 6.518 | -14.201 (-14.587 a +34.432) | pequeno |
| regiao | Sul | 3 | KGE | 0.291 | 0.296 | +0.004 (-0.307 a +0.032) | pequeno |

### Wra (conferência)

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 27 | |viés| % | 33.645 | 40.903 | +5.150 (-18.895 a +20.936) | aviso |
| Brasil | Brasil | 26 | KGE | 0.238 | 0.184 | -0.055 (-0.287 a +0.199) | aviso |
| regiao | Norte | 5 | |viés| % | 96.500 | 64.064 | -19.308 (-221.896 a +23.517) | pequeno |
| regiao | Norte | 4 | KGE | -0.074 | -0.153 | -0.078 (-0.627 a +2.209) | pequeno |
| regiao | Nordeste | 9 | |viés| % | 28.609 | 28.609 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Nordeste | 9 | KGE | 0.176 | 0.176 | +0.000 (+0.000 a +0.000) | pequeno |
| regiao | Centro-Oeste | 4 | |viés| % | 43.639 | 31.901 | -11.738 (-99.377 a +35.923) | pequeno |
| regiao | Centro-Oeste | 4 | KGE | 0.267 | 0.205 | -0.063 (-0.562 a +0.549) | pequeno |
| regiao | Sudeste | 6 | |viés| % | 38.483 | 48.052 | +9.570 (-53.539 a +36.844) | pequeno |
| regiao | Sudeste | 6 | KGE | 0.450 | 0.112 | -0.337 (-2.443 a +0.385) | pequeno |
| regiao | Sul | 3 | |viés| % | 20.718 | 12.335 | -8.383 (-18.073 a +51.846) | pequeno |
| regiao | Sul | 3 | KGE | 0.291 | 0.409 | +0.117 (-0.508 a +0.158) | pequeno |

## Q7. Controle de qualidade das estações (vizinhas da mesma rede, V1.7)

Marcada: |ln(SAB ÷ estação) − mediana das 5 vizinhas a ≤ 150 km| > ln 2. Com < 3 vizinhas, não julgada. Convencionais sem coordenadas no repositório: não julgadas.

### automáticas: 452 estações, 361 julgadas, **21 marcadas**

| Estação | Região | Estação (mm) | V1.7 (mm) | V1.8 (mm) | Piora do |viés| (pontos) | Vizinhas | Desvio (ln) | Marcada? | Recuo no pixel? |
|---|---|---|---|---|---|---|---|---|---|
| a:A819 | Sul | 0 | 282 | 296 | +6917.9 | 5 | +7.19 | sim | não |
| a:A837 | Sul | 34 | 348 | 388 | +117.1 | 5 | +2.28 | sim | não |
| a:A901 | Centro-Oeste | 13 | 39 | 50 | +80.3 | 5 | +1.12 | sim | não |
| a:A908 | Centro-Oeste | 41 | 294 | 321 | +66.1 | 4 | +2.33 | sim | não |
| a:A871 | Sul | 10 | 130 | 135 | +52.0 | 4 | +2.29 | sim | não |
| a:A723 | Centro-Oeste | 333 | 429 | 600 | +51.4 | 0 | — | — | não |
| a:A027 | Centro-Oeste | 270 | 801 | 924 | +45.6 | 5 | +1.66 | sim | não |
| a:A387 | Nordeste | 3 | 17 | 19 | +42.8 | 5 | +1.42 | sim | não |
| a:A032 | Centro-Oeste | 1 | 2 | 3 | +41.8 | 1 | — | — | não |
| a:A720 | Centro-Oeste | 61 | 84 | 108 | +39.5 | 2 | — | — | não |

### ANA no Sul: 44 estações, 36 julgadas, **7 marcadas**

| Estação | Região | Estação (mm) | V1.7 (mm) | V1.8 (mm) | Piora do |viés| (pontos) | Vizinhas | Desvio (ln) | Marcada? | Recuo no pixel? |
|---|---|---|---|---|---|---|---|---|---|
| n:3055019 | Sul | 6 | 917 | 996 | +1235.2 | 5 | +4.90 | sim | não |
| n:2956017 | Sul | 27 | 555 | 621 | +242.9 | 2 | — | — | não |
| n:2651084 | Sul | 27 | 432 | 468 | +132.4 | 5 | +2.75 | sim | não |
| n:2950118 | Sul | 146 | 1076 | 1199 | +84.5 | 5 | +2.20 | sim | não |
| n:2852079 | Sul | 348 | 1353 | 1502 | +42.7 | 5 | +1.39 | sim | não |
| n:3054030 | Sul | 228 | 605 | 658 | +23.2 | 4 | +1.00 | sim | não |
| n:2851093 | Sul | 822 | 1024 | 1151 | +15.4 | 5 | +0.41 | não | não |
| n:2551063 | Sul | 1458 | 2118 | 2329 | +14.5 | 5 | +0.30 | não | sim |
| n:2753029 | Sul | 831 | 874 | 983 | +13.1 | 4 | +0.10 | não | não |
| n:2551070 | Sul | 1665 | 1976 | 2181 | +12.3 | 5 | +0.14 | não | sim |

### V1.7 → V1.8 por região, com e sem as estações marcadas (|viés| mediano por estação)

| Rede | Região | n (todas) | V1.7 → V1.8 (todas) | n (sem marcadas) | V1.7 → V1.8 (sem marcadas) |
|---|---|---|---|---|---|
| ANA no Sul | Brasil | 44 | 16.3% → 16.1% | 37 | 15.5% → 13.6% |
| ANA no Sul | Sul | 44 | 16.3% → 16.1% | 37 | 15.5% → 13.6% |
| automáticas | Brasil | 452 | 19.0% → 18.7% | 431 | 18.3% → 18.2% |
| automáticas | Norte | 46 | 19.3% → 19.3% | 45 | 18.3% → 18.3% |
| automáticas | Nordeste | 70 | 24.0% → 24.5% | 64 | 21.8% → 23.4% |
| automáticas | Centro-Oeste | 94 | 29.2% → 22.2% | 88 | 28.4% → 21.2% |
| automáticas | Sudeste | 131 | 18.0% → 18.0% | 127 | 17.8% → 17.8% |
| automáticas | Sul | 111 | 7.7% → 16.2% | 107 | 7.6% → 15.1% |

**Decisão Q7 (regra fixada antes):** **28 estações marcadas saem das medidas (não da grade).** Nenhum recuo de pixel fica indicado onde a coluna "Recuo no pixel?" diz "não".

