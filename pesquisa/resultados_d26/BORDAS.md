# D26: degraus nas divisas entre regiões (correções por região da V1.8, 2026)

Diferença entre pixels vizinhos em |ln|: 0,05 ≈ 5%. "Natural" = p90 dentro das regiões, antes da correção.

| Variável | Mês | Natural (p90) | Divisas antes | Divisas depois | Com transição suave | Degrau? | Média da região muda |
|---|---|---|---|---|---|---|---|
| precipitação | 1 | 0.089 | 0.031 | 0.096 | 0.031 | ⚠️ sim | 0.7% |
| radiação solar | 1 | 0.008 | 0.003 | 0.057 | 0.004 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 1 | 0.032 | 0.012 | 0.023 | 0.012 | não | 0.9% |
| precipitação | 2 | 0.087 | 0.032 | 0.099 | 0.032 | ⚠️ sim | 0.8% |
| radiação solar | 2 | 0.008 | 0.003 | 0.055 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 2 | 0.034 | 0.011 | 0.021 | 0.011 | não | 0.9% |
| precipitação | 3 | 0.087 | 0.034 | 0.089 | 0.034 | ⚠️ sim | 0.7% |
| radiação solar | 3 | 0.008 | 0.003 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 3 | 0.032 | 0.010 | 0.021 | 0.010 | não | 0.9% |
| precipitação | 4 | 0.107 | 0.041 | 0.138 | 0.041 | ⚠️ sim | 0.9% |
| radiação solar | 4 | 0.007 | 0.003 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 4 | 0.034 | 0.011 | 0.024 | 0.011 | não | 0.9% |
| precipitação | 5 | 0.113 | 0.036 | 0.161 | 0.036 | ⚠️ sim | 2.1% |
| radiação solar | 5 | 0.009 | 0.003 | 0.057 | 0.004 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 5 | 0.032 | 0.009 | 0.021 | 0.010 | não | 0.9% |
| precipitação | 6 | 0.127 | 0.040 | 0.070 | 0.041 | não | 1.0% |
| radiação solar | 6 | 0.007 | 0.002 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 6 | 0.032 | 0.010 | 0.025 | 0.011 | não | 0.9% |
| precipitação | 7 | 0.142 | 0.035 | 0.089 | 0.037 | não | 2.1% |
| radiação solar | 7 | 0.007 | 0.002 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 7 | 0.033 | 0.010 | 0.026 | 0.010 | não | 0.9% |
| precipitação | 8 | 0.130 | 0.022 | 0.050 | 0.022 | não | 1.9% |
| radiação solar | 8 | 0.007 | 0.002 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 8 | 0.034 | 0.011 | 0.025 | 0.011 | não | 0.9% |
| precipitação | 9 | 0.140 | 0.059 | 0.238 | 0.060 | ⚠️ sim | 2.1% |
| radiação solar | 9 | 0.008 | 0.002 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 9 | 0.033 | 0.012 | 0.023 | 0.012 | não | 0.9% |
| precipitação | 10 | 0.118 | 0.041 | 0.195 | 0.042 | ⚠️ sim | 1.5% |
| radiação solar | 10 | 0.008 | 0.002 | 0.057 | 0.003 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 10 | 0.033 | 0.011 | 0.024 | 0.012 | não | 0.9% |
| precipitação | 11 | 0.123 | 0.040 | 0.113 | 0.040 | não | 0.9% |
| radiação solar | 11 | 0.008 | 0.003 | 0.056 | 0.004 | ⚠️ sim | 0.2% |
| velocidade do vento a 2 m | 11 | 0.036 | 0.013 | 0.025 | 0.013 | não | 0.9% |

## Divisas com degrau (mediana antes → depois → suave)

- precipitação, mês 1: Centro-Oeste/Nordeste 0.063 → 0.099 → 0.068; Centro-Oeste/Norte 0.032 → 0.092 → 0.031; Centro-Oeste/Sudeste 0.029 → 0.079 → 0.028; Centro-Oeste/Sul 0.029 → 0.060 → 0.031; Nordeste/Norte 0.031 → 0.123 → 0.030; Nordeste/Sudeste 0.031 → 0.115 → 0.031; Sudeste/Sul 0.029 → 0.061 → 0.031
- radiação solar, mês 1: Centro-Oeste/Nordeste 0.005 → 0.005 → 0.004; Centro-Oeste/Norte 0.002 → 0.061 → 0.004; Centro-Oeste/Sudeste 0.003 → 0.003 → 0.003; Centro-Oeste/Sul 0.001 → 0.001 → 0.001; Nordeste/Norte 0.003 → 0.062 → 0.005; Nordeste/Sudeste 0.003 → 0.003 → 0.003; Sudeste/Sul 0.003 → 0.003 → 0.003
- precipitação, mês 2: Centro-Oeste/Nordeste 0.046 → 0.095 → 0.050; Centro-Oeste/Norte 0.027 → 0.081 → 0.027; Centro-Oeste/Sudeste 0.034 → 0.073 → 0.034; Centro-Oeste/Sul 0.045 → 0.078 → 0.048; Nordeste/Norte 0.027 → 0.130 → 0.024; Nordeste/Sudeste 0.038 → 0.129 → 0.038; Sudeste/Sul 0.064 → 0.083 → 0.064
- radiação solar, mês 2: Centro-Oeste/Nordeste 0.003 → 0.003 → 0.003; Centro-Oeste/Norte 0.003 → 0.059 → 0.003; Centro-Oeste/Sudeste 0.003 → 0.003 → 0.003; Centro-Oeste/Sul 0.002 → 0.002 → 0.002; Nordeste/Norte 0.003 → 0.062 → 0.005; Nordeste/Sudeste 0.003 → 0.003 → 0.003; Sudeste/Sul 0.005 → 0.005 → 0.005
- precipitação, mês 3: Centro-Oeste/Nordeste 0.043 → 0.030 → 0.041; Centro-Oeste/Norte 0.029 → 0.082 → 0.027; Centro-Oeste/Sudeste 0.037 → 0.094 → 0.040; Centro-Oeste/Sul 0.044 → 0.049 → 0.043; Nordeste/Norte 0.030 → 0.103 → 0.031; Nordeste/Sudeste 0.038 → 0.103 → 0.038; Sudeste/Sul 0.043 → 0.083 → 0.046
- radiação solar, mês 3: Centro-Oeste/Nordeste 0.005 → 0.005 → 0.005; Centro-Oeste/Norte 0.002 → 0.061 → 0.003; Centro-Oeste/Sudeste 0.002 → 0.002 → 0.002; Centro-Oeste/Sul 0.001 → 0.001 → 0.001; Nordeste/Norte 0.003 → 0.061 → 0.004; Nordeste/Sudeste 0.004 → 0.004 → 0.004; Sudeste/Sul 0.003 → 0.003 → 0.003
- precipitação, mês 4: Centro-Oeste/Nordeste 0.038 → 0.041 → 0.038; Centro-Oeste/Norte 0.033 → 0.142 → 0.033; Centro-Oeste/Sudeste 0.066 → 0.177 → 0.066; Centro-Oeste/Sul 0.026 → 0.155 → 0.033; Nordeste/Norte 0.045 → 0.131 → 0.045; Nordeste/Sudeste 0.053 → 0.171 → 0.059; Sudeste/Sul 0.032 → 0.037 → 0.032
- radiação solar, mês 4: Centro-Oeste/Nordeste 0.004 → 0.004 → 0.004; Centro-Oeste/Norte 0.003 → 0.062 → 0.005; Centro-Oeste/Sudeste 0.002 → 0.002 → 0.002; Centro-Oeste/Sul 0.002 → 0.002 → 0.002; Nordeste/Norte 0.002 → 0.061 → 0.004; Nordeste/Sudeste 0.002 → 0.002 → 0.002; Sudeste/Sul 0.004 → 0.004 → 0.004
- precipitação, mês 5: Centro-Oeste/Nordeste 0.049 → 0.042 → 0.059; Centro-Oeste/Norte 0.031 → 0.233 → 0.030; Centro-Oeste/Sudeste 0.048 → 0.234 → 0.055; Centro-Oeste/Sul 0.034 → 0.194 → 0.027; Nordeste/Norte 0.026 → 0.096 → 0.030; Nordeste/Sudeste 0.055 → 0.125 → 0.056; Sudeste/Sul 0.024 → 0.146 → 0.027
- radiação solar, mês 5: Centro-Oeste/Nordeste 0.003 → 0.003 → 0.002; Centro-Oeste/Norte 0.002 → 0.061 → 0.003; Centro-Oeste/Sudeste 0.003 → 0.003 → 0.003; Centro-Oeste/Sul 0.003 → 0.003 → 0.003; Nordeste/Norte 0.002 → 0.062 → 0.004; Nordeste/Sudeste 0.004 → 0.004 → 0.004; Sudeste/Sul 0.006 → 0.006 → 0.006
- radiação solar, mês 6: Centro-Oeste/Nordeste 0.002 → 0.002 → 0.002; Centro-Oeste/Norte 0.002 → 0.061 → 0.003; Centro-Oeste/Sudeste 0.003 → 0.003 → 0.003; Centro-Oeste/Sul 0.002 → 0.002 → 0.002; Nordeste/Norte 0.002 → 0.061 → 0.003; Nordeste/Sudeste 0.003 → 0.003 → 0.003; Sudeste/Sul 0.006 → 0.006 → 0.006
- radiação solar, mês 7: Centro-Oeste/Nordeste 0.001 → 0.001 → 0.002; Centro-Oeste/Norte 0.001 → 0.060 → 0.002; Centro-Oeste/Sudeste 0.002 → 0.002 → 0.002; Centro-Oeste/Sul 0.002 → 0.002 → 0.002; Nordeste/Norte 0.002 → 0.060 → 0.003; Nordeste/Sudeste 0.004 → 0.004 → 0.004; Sudeste/Sul 0.005 → 0.005 → 0.005
- radiação solar, mês 8: Centro-Oeste/Nordeste 0.002 → 0.002 → 0.003; Centro-Oeste/Norte 0.002 → 0.060 → 0.002; Centro-Oeste/Sudeste 0.002 → 0.002 → 0.002; Centro-Oeste/Sul 0.001 → 0.001 → 0.001; Nordeste/Norte 0.002 → 0.061 → 0.003; Nordeste/Sudeste 0.003 → 0.003 → 0.003; Sudeste/Sul 0.004 → 0.004 → 0.004
- precipitação, mês 9: Centro-Oeste/Nordeste 0.077 → 0.276 → 0.091; Centro-Oeste/Norte 0.073 → 0.355 → 0.076; Centro-Oeste/Sudeste 0.054 → 0.394 → 0.061; Centro-Oeste/Sul 0.025 → 0.280 → 0.023; Nordeste/Norte 0.065 → 0.067 → 0.066; Nordeste/Sudeste 0.051 → 0.072 → 0.051; Sudeste/Sul 0.033 → 0.138 → 0.033
- radiação solar, mês 9: Centro-Oeste/Nordeste 0.004 → 0.004 → 0.004; Centro-Oeste/Norte 0.002 → 0.061 → 0.003; Centro-Oeste/Sudeste 0.002 → 0.002 → 0.002; Centro-Oeste/Sul 0.002 → 0.002 → 0.002; Nordeste/Norte 0.002 → 0.061 → 0.004; Nordeste/Sudeste 0.003 → 0.003 → 0.003; Sudeste/Sul 0.005 → 0.005 → 0.005
- precipitação, mês 10: Centro-Oeste/Nordeste 0.064 → 0.185 → 0.066; Centro-Oeste/Norte 0.042 → 0.253 → 0.042; Centro-Oeste/Sudeste 0.032 → 0.254 → 0.032; Centro-Oeste/Sul 0.019 → 0.197 → 0.015; Nordeste/Norte 0.054 → 0.097 → 0.054; Nordeste/Sudeste 0.048 → 0.096 → 0.048; Sudeste/Sul 0.024 → 0.061 → 0.022
- radiação solar, mês 10: Centro-Oeste/Nordeste 0.004 → 0.004 → 0.005; Centro-Oeste/Norte 0.002 → 0.060 → 0.003; Centro-Oeste/Sudeste 0.003 → 0.003 → 0.003; Centro-Oeste/Sul 0.003 → 0.003 → 0.003; Nordeste/Norte 0.002 → 0.061 → 0.004; Nordeste/Sudeste 0.003 → 0.003 → 0.003; Sudeste/Sul 0.009 → 0.009 → 0.009
- radiação solar, mês 11: Centro-Oeste/Nordeste 0.005 → 0.005 → 0.006; Centro-Oeste/Norte 0.003 → 0.061 → 0.004; Centro-Oeste/Sudeste 0.003 → 0.003 → 0.003; Centro-Oeste/Sul 0.002 → 0.002 → 0.002; Nordeste/Norte 0.003 → 0.062 → 0.005; Nordeste/Sudeste 0.004 → 0.004 → 0.004; Sudeste/Sul 0.008 → 0.008 → 0.008

## Decisão (regras fixadas antes)

**Degrau em 18 variável-mês, e a transição suave não resolve tudo** (ou muda a média da região mais de 1%): vai ao responsável.

