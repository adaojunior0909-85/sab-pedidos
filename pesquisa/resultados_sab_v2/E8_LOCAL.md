# Emenda 8 do D35: as outras pioras (P8 e B8) (04/12/2026 10:45, Brasília)

Regras fixadas antes de rodar (emenda 8). Sem Earth Engine; nada gravado.

## Decisões

- **P8:** **Entra o Plam** (para a V1.9).
- **B8:** **Nenhum candidato passa: fica a V1.8.**

## P8. Precipitação diária da V1.8 (convencionais do D25, 2026; Nordeste, Centro-Oeste, Sul)

| Candidato | Metade | MAE diário V18S → cand. (mm/dia) | NSE diário | \|viés\| mensal | Veredito D35 (MAE) | Passa? |
|---|---|---|---|---|---|---|
| V1.7 (leitura) | escolha | 4.17 → 3.99 | 0.07 → 0.12 | 23.0% → 24.6% | — | — |
| Plam | escolha | 4.17 → 4.07 | 0.07 → 0.10 | 23.0% → 20.5% | entra com aviso em Centro-Oeste, Sul | sim |
| Pa | escolha | 4.17 → 4.13 | 0.07 → 0.13 | 23.0% → 23.7% | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |
| Pt | escolha | 4.17 → 4.19 | 0.07 → 0.05 | 23.0% → 21.3% | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |
| V1.7 (leitura) | conferência | 3.48 → 3.18 | 0.04 → 0.10 | 22.4% → 27.2% | — | — |
| Plam | conferência | 3.48 → 3.32 | 0.04 → 0.07 | 22.4% → 22.4% | entra com aviso em Centro-Oeste, Sul | sim |
| Pa | conferência | 3.48 → 3.42 | 0.04 → 0.09 | 22.4% → 22.4% | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |
| Pt | conferência | 3.48 → 3.53 | 0.04 → -0.01 | 22.4% → 22.4% | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | não |

**Decisão P8 (regra fixada antes; Plam = Pλ):** **Entra o Plam** (para a V1.9).

### Plam (conferência)

Veredito: entra com aviso em Centro-Oeste, Sul.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 21 | MAE mm/dia | 3.479 | 3.323 | -0.156 (-0.156 a -0.050) | melhora |
| Brasil | Brasil | 21 | NSE | 0.036 | 0.075 | +0.039 (+0.003 a +0.042) | melhora |
| Brasil | Brasil | 21 | |viés| % | 22.431 | 22.390 | -0.041 (-4.737 a +5.970) | neutro |
| regiao | Nordeste | 15 | MAE mm/dia | 3.228 | 3.137 | -0.091 (-0.129 a -0.021) | melhora |
| regiao | Nordeste | 15 | NSE | 0.021 | 0.041 | +0.019 (-0.002 a +0.043) | neutro |
| regiao | Nordeste | 15 | |viés| % | 22.583 | 22.390 | -0.193 (-6.104 a +5.970) | neutro |
| regiao | Centro-Oeste | 5 | MAE mm/dia | 3.534 | 3.482 | -0.052 (-0.156 a -0.052) | pequeno |
| regiao | Centro-Oeste | 5 | NSE | 0.122 | 0.128 | +0.006 (+0.003 a +0.039) | pequeno |
| regiao | Centro-Oeste | 5 | |viés| % | 22.431 | 26.123 | +3.692 (-8.180 a +4.996) | pequeno |
| regiao | Sul | 1 | MAE mm/dia | 5.465 | 5.382 | -0.083 (-0.083 a -0.083) | pequeno |
| regiao | Sul | 1 | NSE | 0.121 | 0.156 | +0.035 (+0.035 a +0.035) | pequeno |
| regiao | Sul | 1 | |viés| % | 8.207 | 3.850 | -4.357 (-4.357 a -4.357) | pequeno |

### Pa (conferência)

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 21 | MAE mm/dia | 3.479 | 3.416 | -0.063 (-0.067 a +0.010) | neutro |
| Brasil | Brasil | 21 | NSE | 0.036 | 0.091 | +0.055 (+0.015 a +0.080) | melhora |
| Brasil | Brasil | 21 | |viés| % | 22.431 | 22.431 | +0.000 (-2.753 a +0.533) | neutro |
| regiao | Nordeste | 15 | MAE mm/dia | 3.228 | 3.199 | -0.029 (-0.067 a -0.008) | melhora |
| regiao | Nordeste | 15 | NSE | 0.021 | 0.055 | +0.033 (+0.016 a +0.082) | melhora |
| regiao | Nordeste | 15 | |viés| % | 22.583 | 22.575 | -0.008 (-2.753 a +0.533) | neutro |
| regiao | Centro-Oeste | 5 | MAE mm/dia | 3.534 | 3.544 | +0.010 (-0.063 a +0.010) | pequeno |
| regiao | Centro-Oeste | 5 | NSE | 0.122 | 0.142 | +0.020 (+0.013 a +0.043) | pequeno |
| regiao | Centro-Oeste | 5 | |viés| % | 22.431 | 22.431 | +0.000 (-0.278 a +0.000) | pequeno |
| regiao | Sul | 1 | MAE mm/dia | 5.465 | 5.436 | -0.029 (-0.029 a -0.029) | pequeno |
| regiao | Sul | 1 | NSE | 0.121 | 0.167 | +0.046 (+0.046 a +0.046) | pequeno |
| regiao | Sul | 1 | |viés| % | 8.207 | 8.205 | -0.002 (-0.002 a -0.002) | pequeno |

### Pt (conferência)

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 21 | MAE mm/dia | 3.479 | 3.531 | +0.052 (-0.008 a +0.052) | neutro |
| Brasil | Brasil | 21 | NSE | 0.036 | -0.006 | -0.041 (-0.068 a -0.022) | neutro |
| Brasil | Brasil | 21 | |viés| % | 22.431 | 22.431 | +0.000 (-0.209 a +1.243) | neutro |
| regiao | Nordeste | 15 | MAE mm/dia | 3.228 | 3.230 | +0.002 (-0.008 a +0.040) | neutro |
| regiao | Nordeste | 15 | NSE | 0.021 | -0.033 | -0.055 (-0.069 a -0.025) | veto |
| regiao | Nordeste | 15 | |viés| % | 22.583 | 22.581 | -0.002 (-0.209 a +2.525) | neutro |
| regiao | Centro-Oeste | 5 | MAE mm/dia | 3.534 | 3.552 | +0.018 (-0.007 a +0.057) | pequeno |
| regiao | Centro-Oeste | 5 | NSE | 0.122 | 0.094 | -0.028 (-0.049 a -0.004) | pequeno |
| regiao | Centro-Oeste | 5 | |viés| % | 22.431 | 22.431 | +0.000 (+0.000 a +0.333) | pequeno |
| regiao | Sul | 1 | MAE mm/dia | 5.465 | 5.501 | +0.037 (+0.037 a +0.037) | pequeno |
| regiao | Sul | 1 | NSE | 0.121 | 0.095 | -0.026 (-0.026 a -0.026) | pequeno |
| regiao | Sul | 1 | |viés| % | 8.207 | 8.220 | +0.013 (+0.013 a +0.013) | pequeno |

## B8. Escoamento da V1.8 (240 bacias de 2026, total do período; metades por região)

Regiões hidrográficas que pioram na metade de escolha (|viés| mediano V1.7 → V1.8): nenhuma.

| Candidato | Bacias tratadas na conferência | |viés| mediano V18S → cand. (tratadas) | Mudança (IC 95%) | Situação | Brasil: mudança (IC 95%) | Situação Brasil |
|---|---|---|---|---|---|---|
| Br | 0 | — | — | — | — | — |
| Bλ | 0 | — | — | — | — | — |

**Decisão B8 (regra fixada antes):** **Nenhum candidato passa: fica a V1.8.**

O NSE mensal do Nordeste (−0,30 → −0,60) pede a série mensal das bacias (cache da fila): fica registrado.

