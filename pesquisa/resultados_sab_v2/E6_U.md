# Emenda 6 do D35, item U6: umidade do solo contra o SMAP L3 (04/12/2026 07:18, Brasília)

2000 pontos do SMAP (metades por região, semente 20261204); escolha = metade de escolha em 2025 (viés tirado com 2024); conferência = a outra metade em 2026 (viés de 2024–2025 da metade de escolha). SAB 0–5 cm × SMAP L3. Regras fixadas antes (emenda 6). Sem Earth Engine.

## Leitura: viés SAB − SMAP L3 por região (2024–2026, todos os pontos)

| Região | Viés SAB − SMAP (m³/m³) | Viés SAB − GLDAS (emenda 5, 1961–2025) |
|---|---|---|
| Norte | -0.080 | +0,008 |
| Nordeste | -0.012 | −0,071 |
| Centro-Oeste | -0.013 | −0,070 |
| Sudeste | -0.007 | −0,073 |
| Sul | +0.020 | +0,002 |
| Brasil | -0.039 | −0,037 |

## Metade de escolha

| Candidato | Métrica principal | Veredito D35 | r anomalias (Brasil) | Passa? |
|---|---|---|---|---|
| U0Tn | ubRMSE m³/m³ | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.485 → 0.485 | não |
| U0b | |viés| m³/m³ | entra | 0.485 → 0.484 | sim |
| U0Tnb | |viés| m³/m³ | entra | 0.485 → 0.485 | sim |

### U0Tn (escolha)

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 987 | |viés| m³/m³ | 0.061 | 0.062 | +0.001 (+0.000 a +0.003) | neutro |
| Brasil | Brasil | 987 | ubRMSE m³/m³ | 0.061 | 0.061 | -0.000 (-0.001 a +0.000) | neutro |
| regiao | Norte | 448 | |viés| m³/m³ | 0.089 | 0.092 | +0.003 (+0.000 a +0.006) | neutro |
| regiao | Norte | 448 | ubRMSE m³/m³ | 0.079 | 0.078 | -0.000 (-0.001 a +0.001) | neutro |
| regiao | Nordeste | 169 | |viés| m³/m³ | 0.029 | 0.029 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Nordeste | 169 | ubRMSE m³/m³ | 0.042 | 0.042 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 194 | |viés| m³/m³ | 0.062 | 0.062 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 194 | ubRMSE m³/m³ | 0.056 | 0.056 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 113 | |viés| m³/m³ | 0.035 | 0.035 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 113 | ubRMSE m³/m³ | 0.046 | 0.046 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 63 | |viés| m³/m³ | 0.064 | 0.064 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 63 | ubRMSE m³/m³ | 0.061 | 0.061 | +0.000 (+0.000 a +0.000) | neutro |
| clima | semiárido | 86 | |viés| m³/m³ | 0.025 | 0.025 | +0.000 (+0.000 a +0.000) | neutro |
| clima | semiárido | 86 | ubRMSE m³/m³ | 0.037 | 0.037 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 62 | |viés| m³/m³ | 0.039 | 0.039 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 62 | ubRMSE m³/m³ | 0.046 | 0.046 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 324 | |viés| m³/m³ | 0.048 | 0.048 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 324 | ubRMSE m³/m³ | 0.047 | 0.047 | -0.000 (-0.000 a +0.000) | neutro |
| clima | úmido | 434 | |viés| m³/m³ | 0.090 | 0.094 | +0.004 (+0.001 a +0.007) | neutro |
| clima | úmido | 434 | ubRMSE m³/m³ | 0.076 | 0.075 | -0.001 (-0.001 a +0.001) | neutro |
| clima | muito úmido | 81 | |viés| m³/m³ | 0.087 | 0.087 | +0.000 (-0.017 a +0.008) | neutro |
| clima | muito úmido | 81 | ubRMSE m³/m³ | 0.080 | 0.080 | -0.000 (-0.003 a +0.002) | neutro |

### U0b (escolha)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 982 | |viés| m³/m³ | 0.061 | 0.049 | -0.012 (-0.017 a -0.008) | melhora |
| Brasil | Brasil | 982 | ubRMSE m³/m³ | 0.061 | 0.060 | -0.002 (-0.004 a +0.000) | neutro |
| regiao | Norte | 448 | |viés| m³/m³ | 0.089 | 0.058 | -0.031 (-0.039 a -0.021) | melhora |
| regiao | Norte | 448 | ubRMSE m³/m³ | 0.079 | 0.080 | +0.001 (-0.001 a +0.003) | neutro |
| regiao | Nordeste | 169 | |viés| m³/m³ | 0.029 | 0.030 | +0.001 (-0.004 a +0.005) | neutro |
| regiao | Nordeste | 169 | ubRMSE m³/m³ | 0.042 | 0.042 | -0.001 (-0.002 a +0.001) | neutro |
| regiao | Centro-Oeste | 193 | |viés| m³/m³ | 0.062 | 0.059 | -0.003 (-0.012 a +0.003) | neutro |
| regiao | Centro-Oeste | 193 | ubRMSE m³/m³ | 0.056 | 0.049 | -0.006 (-0.009 a -0.001) | melhora |
| regiao | Sudeste | 110 | |viés| m³/m³ | 0.035 | 0.030 | -0.005 (-0.007 a +0.004) | neutro |
| regiao | Sudeste | 110 | ubRMSE m³/m³ | 0.047 | 0.040 | -0.006 (-0.009 a -0.005) | melhora |
| regiao | Sul | 62 | |viés| m³/m³ | 0.063 | 0.061 | -0.003 (-0.004 a +0.008) | neutro |
| regiao | Sul | 62 | ubRMSE m³/m³ | 0.061 | 0.059 | -0.002 (-0.005 a +0.001) | neutro |
| clima | semiárido | 86 | |viés| m³/m³ | 0.025 | 0.027 | +0.002 (-0.004 a +0.006) | neutro |
| clima | semiárido | 86 | ubRMSE m³/m³ | 0.037 | 0.037 | -0.001 (-0.002 a +0.001) | neutro |
| clima | subúmido seco | 60 | |viés| m³/m³ | 0.039 | 0.036 | -0.002 (-0.009 a +0.006) | neutro |
| clima | subúmido seco | 60 | ubRMSE m³/m³ | 0.046 | 0.043 | -0.003 (-0.005 a -0.000) | melhora |
| clima | subúmido úmido | 322 | |viés| m³/m³ | 0.049 | 0.056 | +0.007 (-0.001 a +0.011) | neutro |
| clima | subúmido úmido | 322 | ubRMSE m³/m³ | 0.047 | 0.044 | -0.003 (-0.005 a -0.001) | melhora |
| clima | úmido | 433 | |viés| m³/m³ | 0.090 | 0.060 | -0.030 (-0.037 a -0.022) | melhora |
| clima | úmido | 433 | ubRMSE m³/m³ | 0.076 | 0.078 | +0.002 (-0.001 a +0.004) | neutro |
| clima | muito úmido | 81 | |viés| m³/m³ | 0.087 | 0.047 | -0.040 (-0.066 a -0.030) | melhora |
| clima | muito úmido | 81 | ubRMSE m³/m³ | 0.080 | 0.084 | +0.004 (-0.001 a +0.006) | neutro |

### U0Tnb (escolha)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 982 | |viés| m³/m³ | 0.061 | 0.048 | -0.013 (-0.018 a -0.009) | melhora |
| Brasil | Brasil | 982 | ubRMSE m³/m³ | 0.061 | 0.059 | -0.002 (-0.004 a -0.000) | melhora |
| regiao | Norte | 448 | |viés| m³/m³ | 0.089 | 0.059 | -0.030 (-0.038 a -0.022) | melhora |
| regiao | Norte | 448 | ubRMSE m³/m³ | 0.079 | 0.079 | +0.001 (-0.001 a +0.003) | neutro |
| regiao | Nordeste | 169 | |viés| m³/m³ | 0.029 | 0.030 | +0.001 (-0.004 a +0.005) | neutro |
| regiao | Nordeste | 169 | ubRMSE m³/m³ | 0.042 | 0.042 | -0.001 (-0.002 a +0.001) | neutro |
| regiao | Centro-Oeste | 193 | |viés| m³/m³ | 0.062 | 0.059 | -0.003 (-0.012 a +0.003) | neutro |
| regiao | Centro-Oeste | 193 | ubRMSE m³/m³ | 0.056 | 0.049 | -0.006 (-0.009 a -0.001) | melhora |
| regiao | Sudeste | 110 | |viés| m³/m³ | 0.035 | 0.030 | -0.005 (-0.007 a +0.004) | neutro |
| regiao | Sudeste | 110 | ubRMSE m³/m³ | 0.047 | 0.040 | -0.006 (-0.009 a -0.005) | melhora |
| regiao | Sul | 62 | |viés| m³/m³ | 0.063 | 0.061 | -0.003 (-0.004 a +0.008) | neutro |
| regiao | Sul | 62 | ubRMSE m³/m³ | 0.061 | 0.059 | -0.002 (-0.005 a +0.001) | neutro |
| clima | semiárido | 86 | |viés| m³/m³ | 0.025 | 0.027 | +0.002 (-0.004 a +0.006) | neutro |
| clima | semiárido | 86 | ubRMSE m³/m³ | 0.037 | 0.037 | -0.001 (-0.002 a +0.001) | neutro |
| clima | subúmido seco | 60 | |viés| m³/m³ | 0.039 | 0.036 | -0.002 (-0.009 a +0.006) | neutro |
| clima | subúmido seco | 60 | ubRMSE m³/m³ | 0.046 | 0.043 | -0.003 (-0.005 a -0.000) | melhora |
| clima | subúmido úmido | 322 | |viés| m³/m³ | 0.049 | 0.056 | +0.007 (-0.001 a +0.012) | neutro |
| clima | subúmido úmido | 322 | ubRMSE m³/m³ | 0.047 | 0.044 | -0.003 (-0.005 a -0.001) | melhora |
| clima | úmido | 433 | |viés| m³/m³ | 0.090 | 0.059 | -0.031 (-0.038 a -0.022) | melhora |
| clima | úmido | 433 | ubRMSE m³/m³ | 0.076 | 0.077 | +0.002 (-0.001 a +0.004) | neutro |
| clima | muito úmido | 81 | |viés| m³/m³ | 0.087 | 0.045 | -0.042 (-0.069 a -0.031) | melhora |
| clima | muito úmido | 81 | ubRMSE m³/m³ | 0.080 | 0.083 | +0.003 (-0.001 a +0.006) | neutro |

## Metade de conferência

| Candidato | Métrica principal | Veredito D35 | r anomalias (Brasil) | Passa? |
|---|---|---|---|---|
| U0Tn | ubRMSE m³/m³ | entra | 0.475 → 0.475 | sim |
| U0b | |viés| m³/m³ | entra | 0.475 → 0.475 | sim |
| U0Tnb | |viés| m³/m³ | entra | 0.475 → 0.475 | sim |

### U0Tn (conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 982 | |viés| m³/m³ | 0.063 | 0.063 | +0.001 (-0.001 a +0.004) | neutro |
| Brasil | Brasil | 982 | ubRMSE m³/m³ | 0.061 | 0.060 | -0.000 (-0.001 a -0.000) | melhora |
| regiao | Norte | 443 | |viés| m³/m³ | 0.088 | 0.094 | +0.006 (+0.001 a +0.010) | neutro |
| regiao | Norte | 443 | ubRMSE m³/m³ | 0.082 | 0.081 | -0.002 (-0.004 a -0.000) | melhora |
| regiao | Nordeste | 172 | |viés| m³/m³ | 0.027 | 0.027 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Nordeste | 172 | ubRMSE m³/m³ | 0.041 | 0.041 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 194 | |viés| m³/m³ | 0.048 | 0.048 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 194 | ubRMSE m³/m³ | 0.056 | 0.056 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 112 | |viés| m³/m³ | 0.056 | 0.056 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 112 | ubRMSE m³/m³ | 0.050 | 0.050 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 61 | |viés| m³/m³ | 0.076 | 0.076 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 61 | ubRMSE m³/m³ | 0.060 | 0.060 | +0.000 (+0.000 a +0.000) | neutro |
| clima | semiárido | 90 | |viés| m³/m³ | 0.025 | 0.025 | +0.000 (+0.000 a +0.000) | neutro |
| clima | semiárido | 90 | ubRMSE m³/m³ | 0.041 | 0.041 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 67 | |viés| m³/m³ | 0.043 | 0.043 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 67 | ubRMSE m³/m³ | 0.044 | 0.044 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 314 | |viés| m³/m³ | 0.039 | 0.039 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 314 | ubRMSE m³/m³ | 0.047 | 0.047 | +0.000 (-0.000 a +0.000) | neutro |
| clima | úmido | 422 | |viés| m³/m³ | 0.091 | 0.095 | +0.004 (+0.001 a +0.008) | neutro |
| clima | úmido | 422 | ubRMSE m³/m³ | 0.082 | 0.081 | -0.001 (-0.004 a -0.000) | melhora |
| clima | muito úmido | 89 | |viés| m³/m³ | 0.086 | 0.094 | +0.007 (-0.015 a +0.021) | neutro |
| clima | muito úmido | 89 | ubRMSE m³/m³ | 0.080 | 0.078 | -0.002 (-0.005 a -0.000) | melhora |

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

### U0Tnb (conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 980 | |viés| m³/m³ | 0.062 | 0.054 | -0.008 (-0.015 a -0.002) | melhora |
| Brasil | Brasil | 980 | ubRMSE m³/m³ | 0.061 | 0.055 | -0.006 (-0.008 a -0.004) | melhora |
| regiao | Norte | 443 | |viés| m³/m³ | 0.088 | 0.069 | -0.019 (-0.030 a -0.008) | melhora |
| regiao | Norte | 443 | ubRMSE m³/m³ | 0.082 | 0.077 | -0.005 (-0.008 a -0.003) | melhora |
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
| clima | subúmido úmido | 314 | |viés| m³/m³ | 0.039 | 0.047 | +0.008 (+0.001 a +0.018) | neutro |
| clima | subúmido úmido | 314 | ubRMSE m³/m³ | 0.047 | 0.041 | -0.006 (-0.008 a -0.004) | melhora |
| clima | úmido | 421 | |viés| m³/m³ | 0.091 | 0.069 | -0.022 (-0.031 a -0.014) | melhora |
| clima | úmido | 421 | ubRMSE m³/m³ | 0.082 | 0.077 | -0.005 (-0.009 a -0.003) | melhora |
| clima | muito úmido | 89 | |viés| m³/m³ | 0.086 | 0.047 | -0.039 (-0.069 a -0.023) | melhora |
| clima | muito úmido | 89 | ubRMSE m³/m³ | 0.080 | 0.076 | -0.003 (-0.008 a -0.001) | melhora |

**Decisão U6 (regra fixada antes):** **Entra o U0b.**

