# Emenda 7 do D35: F7 e X7, o maior número de tratamentos individuais (04/12/2026 12:41, Brasília)

687 automáticas do INMET. Regras fixadas antes de rodar (emenda 7, `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`). Divisão principal: semente 20261204 (a mesma das emendas 5 e 6); sensibilidade: semente 20261205 (só leitura; veto do vencedor nela → entra com aviso). Nada foi gravado no Earth Engine.

## Decisões (regras fixadas antes)

- **F7:** **Entra o F2w**. Na sensibilidade (semente 20261205) o vencedor seria: F2oc.
- **X7:** **Entra o X7reg**. Na sensibilidade o vencedor seria: QMc95.

## Divisão principal (semente 20261204)

### F7: candidatos (semente 20261204)

F7reg (melhor por região na metade de escolha): Norte: F2, Nordeste: F2, Centro-Oeste: F2, Sudeste: F2h, Sul: F2.

| Candidato | Escolha: passa? | Veredito na escolha | r mediana (escolha) | Conferência: passa? | Veredito na conferência | r mediana (conferência) | Alarme falso (conf.) |
|---|---|---|---|---|---|---|---|
| F2 | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.593 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %) | 0.607 | 39.1% |
| F2hc | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.568 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: subúmido seco (detecção %) | 0.582 | 46.0% |
| F2oc | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.581 | sim | entra | 0.594 | 45.7% |
| F2w | sim | entra com aviso em muito úmido | 0.576 | sim | entra | 0.593 | 44.4% |
| F2t | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.593 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %) | 0.607 | 39.1% |
| F2h | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.570 | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.586 | 47.4% |
| F7reg | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.577 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %), subúmido seco (detecção %) | 0.601 | 42.6% |
| F0 (base) | - | - | 0.425 | - | - | 0.433 | 47.4% |

### X7: extremos (semente 20261204; ajuste na escolha 2000–2012, medida na conferência 2013–2026)

X7reg (melhor por região na metade de escolha, 2013–2026): Norte: QMfc90, Nordeste: QMfc95, Centro-Oeste: QMc95, Sudeste: QMfc95, Sul: QMc95.

| Candidato | Erro do p99: X1 → candidato | Queda relativa | \|viés\| mensal | Correlação | Alarme falso | Veredito D35 | Passa? |
|---|---|---|---|---|---|---|---|
| LOCI95c | 37.2% → 27.2% | 26.9% | 9.8% → 9.8% | 0.432 → 0.417 | 46.9% → 46.7% | entra | sim |
| QMfc | 37.2% → 12.2% | 67.3% | 9.8% → 9.8% | 0.432 → 0.397 | 46.9% → 38.2% | entra | não |
| QMfc90 | 37.2% → 25.4% | 31.8% | 9.8% → 9.8% | 0.432 → 0.420 | 46.9% → 46.4% | entra | sim |
| QMfc95 | 37.2% → 23.3% | 37.5% | 9.8% → 9.9% | 0.432 → 0.421 | 46.9% → 46.5% | entra | sim |
| QMc95 | 37.2% → 18.8% | 49.4% | 9.8% → 9.9% | 0.432 → 0.412 | 46.9% → 46.4% | entra | não |
| LOCI90c | 37.2% → 28.4% | 23.8% | 9.8% → 9.9% | 0.432 → 0.418 | 46.9% → 46.6% | entra | sim |
| X7reg | 37.2% → 21.7% | 41.6% | 9.8% → 9.9% | 0.432 → 0.420 | 46.9% → 46.5% | entra | sim |

## Sensibilidade (semente 20261205)

### F7: candidatos (semente 20261205)

F7reg (melhor por região na metade de escolha): Norte: F0, Nordeste: F2hc, Centro-Oeste: F2hc, Sudeste: F2w, Sul: F0.

| Candidato | Escolha: passa? | Veredito na escolha | r mediana (escolha) | Conferência: passa? | Veredito na conferência | r mediana (conferência) | Alarme falso (conf.) |
|---|---|---|---|---|---|---|---|
| F2 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %) | 0.605 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %) | 0.593 | 38.5% |
| F2hc | sim | entra | 0.577 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %) | 0.569 | 46.5% |
| F2oc | sim | entra | 0.591 | sim | entra | 0.580 | 45.8% |
| F2w | sim | entra | 0.585 | sim | entra | 0.578 | 44.6% |
| F2t | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %) | 0.605 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %) | 0.593 | 38.5% |
| F2h | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.581 | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.572 | 47.4% |
| F7reg | sim | entra | 0.499 | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %) | 0.496 | 46.5% |
| F0 (base) | - | - | 0.427 | - | - | 0.429 | 47.4% |

### X7: extremos (semente 20261205; ajuste na escolha 2000–2012, medida na conferência 2013–2026)

X7reg (melhor por região na metade de escolha, 2013–2026): Norte: X1, Nordeste: QMc95, Centro-Oeste: QMfc95, Sudeste: QMfc95, Sul: QMfc.

| Candidato | Erro do p99: X1 → candidato | Queda relativa | \|viés\| mensal | Correlação | Alarme falso | Veredito D35 | Passa? |
|---|---|---|---|---|---|---|---|
| LOCI95c | 37.3% → 28.0% | 25.1% | 9.6% → 9.5% | 0.430 → 0.416 | 46.9% → 46.8% | entra | sim |
| QMfc | 37.3% → 12.7% | 66.0% | 9.6% → 9.8% | 0.430 → 0.395 | 46.9% → 38.0% | entra | não |
| QMfc90 | 37.3% → 25.0% | 33.0% | 9.6% → 9.6% | 0.430 → 0.419 | 46.9% → 46.6% | entra | sim |
| QMfc95 | 37.3% → 23.4% | 37.4% | 9.6% → 9.5% | 0.430 → 0.422 | 46.9% → 46.6% | entra | sim |
| QMc95 | 37.3% → 18.3% | 51.0% | 9.6% → 9.5% | 0.430 → 0.411 | 46.9% → 46.5% | entra | sim |
| LOCI90c | 37.3% → 29.1% | 21.9% | 9.6% → 9.5% | 0.430 → 0.417 | 46.9% → 46.7% | entra | sim |
| X7reg | 37.3% → 22.8% | 38.8% | 9.6% → 9.6% | 0.430 → 0.413 | 46.9% → 45.5% | entra | sim |

## Quadros por estrato (divisão principal)

### F2, escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 9.069 | -0.910 (-2.301 a +0.005) | neutro |
| Brasil | Brasil | 337 | detecção % | 80.952 | 82.879 | +1.927 (+0.494 a +2.905) | melhora |
| regiao | Norte | 44 | |viés| % | 6.178 | 5.908 | -0.270 (-1.623 a +1.028) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 84.828 | -1.562 (-3.073 a +0.363) | neutro |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 9.989 | -2.859 (-6.931 a +0.000) | neutro |
| regiao | Nordeste | 73 | detecção % | 78.343 | 75.269 | -3.074 (-6.805 a +0.000) | aviso |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 12.019 | -1.961 (-5.628 a -0.099) | melhora |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 79.820 | -1.763 (-4.546 a +0.008) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 8.145 | +0.285 (-2.451 a +1.549) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 85.651 | +4.233 (+2.219 a +5.493) | melhora |
| regiao | Sul | 74 | |viés| % | 9.453 | 8.453 | -1.000 (-2.898 a +2.464) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 85.488 | +8.713 (+4.906 a +10.649) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 8.470 | -3.572 (-8.091 a +2.845) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 72.392 | -0.370 (-2.692 a +1.769) | neutro |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 12.848 | -1.575 (-7.172 a +3.320) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 78.010 | +0.524 (-3.478 a +3.672) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 9.919 | -0.937 (-2.718 a +0.155) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 81.973 | +0.413 (-0.794 a +2.311) | neutro |
| clima | úmido | 130 | |viés| % | 7.895 | 7.173 | -0.723 (-2.603 a +0.974) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 86.587 | +3.794 (+1.837 a +5.563) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 6.114 | -5.553 (-5.553 a +1.385) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 87.565 | -0.190 (-3.882 a +7.062) | pequeno |

### F2, conferência

Veredito: entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 7.897 | -2.189 (-3.057 a -1.040) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 81.730 | +0.891 (-0.061 a +1.943) | neutro |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-1.822 a +1.371) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 85.318 | -1.430 (-3.012 a -0.258) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 9.149 | -4.334 (-7.503 a -0.527) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 76.399 | -4.393 (-7.825 a -1.729) | veto |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.258 | -0.770 (-5.053 a +1.779) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 78.278 | -3.041 (-5.957 a -0.988) | veto |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 5.715 | -1.754 (-5.041 a +0.421) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 85.942 | +4.597 (+2.059 a +6.882) | melhora |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.192 | +0.105 (-1.965 a +2.270) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 83.648 | +8.327 (+5.997 a +10.407) | melhora |
| clima | semiárido | 38 | |viés| % | 12.065 | 7.269 | -4.796 (-9.089 a +0.724) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 72.318 | -2.798 (-4.574 a -0.006) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 7.344 | -3.973 (-7.343 a +1.671) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 78.267 | -2.800 (-5.815 a +1.459) | neutro |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 6.488 | -2.589 (-4.062 a -0.580) | melhora |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 81.885 | -0.689 (-1.833 a +1.282) | neutro |
| clima | úmido | 118 | |viés| % | 10.491 | 9.909 | -0.582 (-2.088 a +1.420) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 84.732 | +4.420 (+2.583 a +7.023) | melhora |
| clima | muito úmido | 15 | |viés| % | 10.063 | 10.216 | +0.153 (-7.532 a +1.752) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 91.028 | +0.794 (-3.168 a +2.221) | neutro |

### F2hc, escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 8.827 | -1.152 (-2.276 a +0.121) | neutro |
| Brasil | Brasil | 337 | detecção % | 80.952 | 80.549 | -0.403 (-1.097 a -0.098) | neutro |
| regiao | Norte | 44 | |viés| % | 6.178 | 6.017 | -0.162 (-1.534 a +1.020) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 86.126 | -0.264 (-1.039 a +0.149) | neutro |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 10.184 | -2.664 (-7.170 a +0.189) | neutro |
| regiao | Nordeste | 73 | detecção % | 78.343 | 75.176 | -3.166 (-5.335 a -0.608) | veto |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 12.213 | -1.767 (-5.375 a +0.000) | neutro |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 81.312 | -0.271 (-2.601 a +0.200) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 8.171 | +0.311 (-2.454 a +1.521) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 81.101 | -0.317 (-0.917 a +0.248) | neutro |
| regiao | Sul | 74 | |viés| % | 9.453 | 9.099 | -0.354 (-2.938 a +2.708) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 76.825 | +0.051 (-0.994 a +0.360) | neutro |
| clima | semiárido | 38 | |viés| % | 12.042 | 8.701 | -3.341 (-7.598 a +2.757) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 70.818 | -1.944 (-5.085 a -0.119) | neutro |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 12.848 | -1.575 (-7.172 a +3.247) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 76.947 | -0.540 (-5.016 a +0.000) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 9.979 | -0.878 (-2.576 a +0.378) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 81.079 | -0.481 (-0.949 a +0.089) | neutro |
| clima | úmido | 130 | |viés| % | 7.895 | 7.308 | -0.587 (-2.542 a +1.466) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 82.119 | -0.674 (-1.219 a +0.144) | neutro |
| clima | muito úmido | 9 | |viés| % | 11.667 | 6.234 | -5.433 (-5.433 a +1.289) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 87.835 | +0.080 (-1.024 a +0.560) | pequeno |

### F2hc, conferência

Veredito: entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: subúmido seco (detecção %).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 8.097 | -1.989 (-2.999 a -0.946) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 80.017 | -0.822 (-1.290 a -0.403) | neutro |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-1.914 a +1.276) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 86.058 | -0.690 (-1.596 a +0.000) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 9.149 | -4.334 (-7.697 a -0.595) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 78.040 | -2.751 (-3.984 a -0.813) | neutro |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.046 | -0.982 (-4.939 a +1.863) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 80.451 | -0.868 (-2.649 a +0.000) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 5.878 | -1.592 (-5.019 a +0.416) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 81.437 | +0.092 (-0.609 a +0.992) | neutro |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.915 | +0.828 (-0.904 a +2.789) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 74.320 | -1.001 (-2.139 a +0.931) | neutro |
| clima | semiárido | 38 | |viés| % | 12.065 | 7.371 | -4.694 (-9.359 a +0.575) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 72.287 | -2.829 (-3.958 a -0.213) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 7.229 | -4.088 (-7.557 a +1.218) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 77.907 | -3.161 (-5.694 a -1.391) | veto |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 6.807 | -2.270 (-4.137 a -0.577) | melhora |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 81.457 | -1.117 (-1.732 a -0.018) | neutro |
| clima | úmido | 118 | |viés| % | 10.491 | 10.275 | -0.217 (-1.677 a +2.009) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 79.399 | -0.913 (-1.539 a +0.498) | neutro |
| clima | muito úmido | 15 | |viés| % | 10.063 | 10.496 | +0.433 (-7.392 a +1.631) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 90.234 | +0.000 (-1.921 a +0.513) | neutro |

### F2oc, escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 8.794 | -1.185 (-2.245 a +0.062) | neutro |
| Brasil | Brasil | 337 | detecção % | 80.952 | 87.105 | +6.153 (+4.998 a +7.236) | melhora |
| regiao | Norte | 44 | |viés| % | 6.178 | 6.017 | -0.162 (-1.552 a +1.030) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 87.655 | +1.265 (+0.157 a +2.895) | melhora |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 10.184 | -2.664 (-6.794 a +0.144) | neutro |
| regiao | Nordeste | 73 | detecção % | 78.343 | 79.929 | +1.586 (-0.748 a +4.007) | neutro |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 12.222 | -1.758 (-5.380 a -0.010) | melhora |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 85.718 | +4.135 (+1.273 a +5.981) | melhora |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 8.062 | +0.203 (-2.474 a +1.447) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 90.594 | +9.176 (+7.678 a +10.079) | melhora |
| regiao | Sul | 74 | |viés| % | 9.453 | 8.760 | -0.693 (-2.869 a +2.506) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 89.093 | +12.319 (+9.096 a +14.207) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 8.813 | -3.229 (-7.781 a +2.917) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 74.584 | +1.823 (+0.143 a +4.873) | melhora |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 12.848 | -1.575 (-7.172 a +3.204) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 80.858 | +3.371 (+0.000 a +7.376) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 9.979 | -0.878 (-2.596 a +0.292) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 86.707 | +5.146 (+4.207 a +6.766) | melhora |
| clima | úmido | 130 | |viés| % | 7.895 | 7.292 | -0.604 (-2.515 a +1.100) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 90.624 | +7.831 (+5.684 a +9.422) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 6.142 | -5.525 (-5.525 a +1.002) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 92.610 | +4.855 (+0.013 a +13.267) | pequeno |

### F2oc, conferência

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 8.106 | -1.981 (-2.968 a -1.044) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 87.201 | +6.362 (+5.347 a +7.049) | melhora |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-1.893 a +1.290) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 87.347 | +0.599 (-0.495 a +1.939) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 8.416 | -5.067 (-7.728 a -0.551) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 81.493 | +0.701 (-0.426 a +3.945) | neutro |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.258 | -0.770 (-4.875 a +2.170) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 84.802 | +3.483 (+1.469 a +5.030) | melhora |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 5.760 | -1.710 (-5.007 a +0.369) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 90.473 | +9.128 (+8.027 a +10.757) | melhora |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.629 | +0.542 (-1.294 a +2.422) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 87.488 | +12.167 (+9.404 a +14.302) | melhora |
| clima | semiárido | 38 | |viés| % | 12.065 | 7.181 | -4.883 (-9.315 a +0.567) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 76.953 | +1.837 (+0.000 a +5.000) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 7.368 | -3.948 (-7.326 a +1.302) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 85.715 | +4.647 (+1.796 a +6.954) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 6.834 | -2.243 (-3.882 a -0.412) | melhora |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 87.634 | +5.060 (+4.278 a +7.218) | melhora |
| clima | úmido | 118 | |viés| % | 10.491 | 10.063 | -0.428 (-1.768 a +1.581) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 88.030 | +7.718 (+6.079 a +10.432) | melhora |
| clima | muito úmido | 15 | |viés| % | 10.063 | 10.470 | +0.407 (-7.532 a +1.605) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 94.647 | +4.412 (+0.329 a +5.808) | melhora |

### F2w, escolha

Veredito: entra com aviso em muito úmido.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 9.055 | -0.924 (-1.772 a -0.274) | melhora |
| Brasil | Brasil | 337 | detecção % | 80.952 | 87.290 | +6.337 (+5.220 a +7.252) | melhora |
| regiao | Norte | 44 | |viés| % | 6.178 | 5.492 | -0.686 (-1.747 a +1.062) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 87.695 | +1.304 (+0.193 a +2.961) | melhora |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 9.932 | -2.916 (-6.506 a -0.215) | melhora |
| regiao | Nordeste | 73 | detecção % | 78.343 | 82.038 | +3.696 (+1.017 a +6.374) | melhora |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 13.764 | -0.216 (-2.956 a +0.476) | neutro |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 86.288 | +4.705 (+1.782 a +6.430) | melhora |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 8.188 | +0.329 (-1.864 a +1.208) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 90.005 | +8.586 (+7.173 a +9.718) | melhora |
| regiao | Sul | 74 | |viés| % | 9.453 | 8.805 | -0.648 (-2.288 a +1.653) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 88.589 | +11.814 (+8.802 a +14.308) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 8.730 | -3.312 (-6.747 a +0.307) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 76.330 | +3.568 (+1.657 a +7.531) | melhora |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 12.848 | -1.575 (-5.898 a +3.598) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 82.038 | +4.552 (+0.000 a +7.247) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 9.979 | -0.878 (-2.142 a +0.000) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 87.290 | +5.729 (+4.398 a +6.840) | melhora |
| clima | úmido | 130 | |viés| % | 7.895 | 7.410 | -0.486 (-2.210 a +0.566) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 90.488 | +7.695 (+5.829 a +9.587) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 8.891 | -2.777 (-2.777 a +0.693) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 91.557 | +3.802 (+0.000 a +13.267) | pequeno |

### F2w, conferência

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 8.644 | -1.443 (-2.183 a -0.845) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 87.460 | +6.621 (+5.789 a +7.518) | melhora |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-2.150 a +0.069) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 87.957 | +1.209 (+0.000 a +2.288) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 10.847 | -2.636 (-5.759 a -0.582) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 83.076 | +2.284 (+0.000 a +5.296) | neutro |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.046 | -0.982 (-4.199 a +0.000) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 84.848 | +3.530 (+1.591 a +5.316) | melhora |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 5.430 | -2.039 (-4.620 a -0.264) | melhora |
| regiao | Sudeste | 76 | detecção % | 81.345 | 90.483 | +9.138 (+7.955 a +10.415) | melhora |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.066 | -0.021 (-1.151 a +1.648) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 87.154 | +11.833 (+8.948 a +13.991) | melhora |
| clima | semiárido | 38 | |viés| % | 12.065 | 9.614 | -2.450 (-6.562 a +0.839) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 77.178 | +2.062 (+0.189 a +5.191) | melhora |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 9.291 | -2.025 (-4.824 a +2.092) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 85.851 | +4.783 (+2.335 a +7.598) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 7.135 | -1.942 (-3.443 a -0.708) | melhora |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 88.086 | +5.512 (+4.604 a +7.477) | melhora |
| clima | úmido | 118 | |viés| % | 10.491 | 9.795 | -0.696 (-1.483 a +1.229) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 88.086 | +7.774 (+6.240 a +10.498) | melhora |
| clima | muito úmido | 15 | |viés| % | 10.063 | 9.592 | -0.471 (-8.558 a +0.076) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 93.979 | +3.745 (+0.800 a +5.583) | melhora |

### F2t, escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 9.069 | -0.910 (-2.301 a +0.005) | neutro |
| Brasil | Brasil | 337 | detecção % | 80.952 | 82.879 | +1.927 (+0.494 a +2.905) | melhora |
| regiao | Norte | 44 | |viés| % | 6.178 | 5.908 | -0.270 (-1.623 a +1.028) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 84.828 | -1.562 (-3.073 a +0.363) | neutro |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 9.989 | -2.859 (-6.931 a +0.000) | neutro |
| regiao | Nordeste | 73 | detecção % | 78.343 | 75.269 | -3.074 (-6.805 a +0.000) | aviso |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 12.019 | -1.961 (-5.628 a -0.099) | melhora |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 79.820 | -1.763 (-4.546 a +0.008) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 8.145 | +0.285 (-2.451 a +1.549) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 85.651 | +4.233 (+2.219 a +5.493) | melhora |
| regiao | Sul | 74 | |viés| % | 9.453 | 8.453 | -1.000 (-2.898 a +2.464) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 85.488 | +8.713 (+4.906 a +10.649) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 8.470 | -3.572 (-8.091 a +2.845) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 72.392 | -0.370 (-2.692 a +1.769) | neutro |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 12.848 | -1.575 (-7.172 a +3.320) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 78.010 | +0.524 (-3.478 a +3.672) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 9.919 | -0.937 (-2.718 a +0.155) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 81.973 | +0.413 (-0.794 a +2.311) | neutro |
| clima | úmido | 130 | |viés| % | 7.895 | 7.173 | -0.723 (-2.603 a +0.974) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 86.587 | +3.794 (+1.837 a +5.563) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 6.114 | -5.553 (-5.553 a +1.385) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 87.565 | -0.190 (-3.882 a +7.062) | pequeno |

### F2t, conferência

Veredito: entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 7.897 | -2.189 (-3.057 a -1.040) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 81.730 | +0.891 (-0.061 a +1.943) | neutro |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-1.822 a +1.371) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 85.318 | -1.430 (-3.012 a -0.258) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 9.149 | -4.334 (-7.503 a -0.527) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 76.399 | -4.393 (-7.825 a -1.729) | veto |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.258 | -0.770 (-5.053 a +1.779) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 78.278 | -3.041 (-5.957 a -0.988) | veto |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 5.715 | -1.754 (-5.041 a +0.421) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 85.942 | +4.597 (+2.059 a +6.882) | melhora |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.192 | +0.105 (-1.965 a +2.270) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 83.648 | +8.327 (+5.997 a +10.407) | melhora |
| clima | semiárido | 38 | |viés| % | 12.065 | 7.269 | -4.796 (-9.089 a +0.724) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 72.318 | -2.798 (-4.574 a -0.006) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 7.344 | -3.973 (-7.343 a +1.671) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 78.267 | -2.800 (-5.815 a +1.459) | neutro |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 6.488 | -2.589 (-4.062 a -0.580) | melhora |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 81.885 | -0.689 (-1.833 a +1.282) | neutro |
| clima | úmido | 118 | |viés| % | 10.491 | 9.909 | -0.582 (-2.088 a +1.420) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 84.732 | +4.420 (+2.583 a +7.023) | melhora |
| clima | muito úmido | 15 | |viés| % | 10.063 | 10.216 | +0.153 (-7.532 a +1.752) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 91.028 | +0.794 (-3.168 a +2.221) | neutro |

### F2h, escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 13.115 | +3.136 (+1.380 a +4.108) | veto |
| Brasil | Brasil | 337 | detecção % | 80.952 | 80.952 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Norte | 44 | |viés| % | 6.178 | 6.466 | +0.288 (-0.706 a +2.066) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 86.390 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 16.416 | +3.568 (+0.052 a +7.248) | veto |
| regiao | Nordeste | 73 | detecção % | 78.343 | 78.343 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 19.495 | +5.515 (+1.521 a +9.575) | veto |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 81.583 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 6.853 | -1.007 (-3.890 a +1.253) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 81.418 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 74 | |viés| % | 9.453 | 13.871 | +4.417 (+2.025 a +7.911) | veto |
| regiao | Sul | 74 | detecção % | 76.775 | 76.775 | +0.000 (+0.000 a +0.000) | neutro |
| clima | semiárido | 38 | |viés| % | 12.042 | 13.989 | +1.947 (-0.002 a +8.007) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 72.761 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 16.350 | +1.927 (-1.596 a +6.418) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 77.487 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 12.866 | +2.010 (-0.383 a +4.344) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 81.560 | +0.000 (+0.000 a +0.000) | neutro |
| clima | úmido | 130 | |viés| % | 7.895 | 12.695 | +4.800 (+0.451 a +6.643) | veto |
| clima | úmido | 130 | detecção % | 82.793 | 82.793 | +0.000 (+0.000 a +0.000) | neutro |
| clima | muito úmido | 9 | |viés| % | 11.667 | 9.378 | -2.289 (-7.494 a +5.816) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 87.755 | +0.000 (+0.000 a +0.000) | pequeno |

### F2h, conferência

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 11.922 | +1.836 (+0.779 a +3.618) | neutro |
| Brasil | Brasil | 340 | detecção % | 80.839 | 80.839 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Norte | 44 | |viés| % | 8.135 | 9.510 | +1.376 (-0.362 a +5.691) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 86.748 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 21.014 | +7.531 (+2.925 a +12.045) | veto |
| regiao | Nordeste | 75 | detecção % | 80.792 | 80.792 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 16.336 | +4.308 (-0.679 a +7.384) | aviso |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 81.319 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 7.066 | -0.404 (-4.315 a +2.763) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 81.345 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 74 | |viés| % | 10.087 | 13.787 | +3.700 (+0.805 a +7.843) | veto |
| regiao | Sul | 74 | detecção % | 75.321 | 75.321 | +0.000 (+0.000 a +0.000) | neutro |
| clima | semiárido | 38 | |viés| % | 12.065 | 14.772 | +2.707 (-2.276 a +10.214) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 75.116 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 11.864 | +0.548 (-6.095 a +11.181) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 81.068 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 10.981 | +1.904 (-0.085 a +3.755) | neutro |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 82.574 | +0.000 (+0.000 a +0.000) | neutro |
| clima | úmido | 118 | |viés| % | 10.491 | 13.199 | +2.707 (+0.164 a +5.787) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 80.312 | +0.000 (+0.000 a +0.000) | neutro |
| clima | muito úmido | 15 | |viés| % | 10.063 | 16.397 | +6.334 (-6.276 a +9.686) | aviso |
| clima | muito úmido | 15 | detecção % | 90.234 | 90.234 | +0.000 (+0.000 a +0.000) | neutro |

### F7reg, escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 9.069 | -0.910 (-2.808 a +0.100) | neutro |
| Brasil | Brasil | 337 | detecção % | 80.952 | 81.567 | +0.615 (-0.336 a +1.337) | neutro |
| regiao | Norte | 44 | |viés| % | 6.178 | 5.908 | -0.270 (-1.623 a +1.028) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 84.828 | -1.562 (-3.073 a +0.363) | neutro |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 9.989 | -2.859 (-6.931 a +0.000) | neutro |
| regiao | Nordeste | 73 | detecção % | 78.343 | 75.269 | -3.074 (-6.805 a +0.000) | aviso |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 12.019 | -1.961 (-5.628 a -0.099) | melhora |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 79.820 | -1.763 (-4.546 a +0.008) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 6.853 | -1.007 (-3.890 a +1.253) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 81.418 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 74 | |viés| % | 9.453 | 8.453 | -1.000 (-2.898 a +2.464) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 85.488 | +8.713 (+4.906 a +10.649) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 8.470 | -3.572 (-8.091 a +2.939) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 72.392 | -0.370 (-2.692 a +1.722) | neutro |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 13.865 | -0.558 (-5.510 a +4.520) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 77.373 | -0.114 (-3.480 a +0.000) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 9.855 | -1.002 (-3.507 a +0.111) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 80.753 | -0.807 (-1.374 a -0.094) | neutro |
| clima | úmido | 130 | |viés| % | 7.895 | 7.030 | -0.865 (-2.624 a +0.685) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 85.511 | +2.718 (+0.885 a +4.847) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 4.947 | -6.720 (-7.494 a +1.720) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 87.565 | -0.190 (-3.882 a +6.439) | pequeno |

### F7reg, conferência

Veredito: entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %), subúmido seco (detecção %).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 8.700 | -1.387 (-2.423 a -0.210) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 80.664 | -0.175 (-1.007 a +0.666) | neutro |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-1.822 a +1.371) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 85.318 | -1.430 (-3.012 a -0.258) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 9.149 | -4.334 (-7.503 a -0.527) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 76.399 | -4.393 (-7.825 a -1.729) | veto |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.258 | -0.770 (-5.053 a +1.779) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 78.278 | -3.041 (-5.957 a -0.988) | veto |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 7.066 | -0.404 (-4.315 a +2.763) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 81.345 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.192 | +0.105 (-1.965 a +2.270) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 83.648 | +8.327 (+5.997 a +10.407) | melhora |
| clima | semiárido | 38 | |viés| % | 12.065 | 8.566 | -3.499 (-8.319 a +3.316) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 72.681 | -2.435 (-3.859 a +0.113) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 7.489 | -3.827 (-7.683 a +3.081) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 77.004 | -4.064 (-7.499 a -1.146) | veto |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 7.775 | -1.302 (-3.690 a +0.538) | neutro |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 80.528 | -2.047 (-2.925 a -0.615) | neutro |
| clima | úmido | 118 | |viés| % | 10.491 | 10.063 | -0.428 (-2.010 a +1.522) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 83.845 | +3.533 (+2.125 a +6.380) | melhora |
| clima | muito úmido | 15 | |viés| % | 10.063 | 10.216 | +0.153 (-6.288 a +1.962) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 90.736 | +0.501 (-4.659 a +1.904) | neutro |

### LOCI95c (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 27.197 | -10.027 (-11.155 a -8.405) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.837 | +0.049 (-0.160 a +0.176) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 23.481 | -15.789 (-19.623 a -11.920) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.137 | +0.018 (-0.274 a +0.225) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 27.277 | -8.155 (-10.592 a -5.525) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.479 | -0.006 (-0.127 a +0.118) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 33.483 | -9.404 (-12.368 a -5.552) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.456 | +0.064 (-0.223 a +0.356) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 29.173 | -12.011 (-13.631 a -10.196) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.670 | -0.021 (-0.298 a +0.155) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 19.984 | -3.103 (-5.440 a -0.350) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.532 | -0.032 (-0.081 a +0.058) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 21.105 | -10.998 (-15.432 a -6.648) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 15.086 | -0.173 (-0.388 a +0.257) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 28.438 | -11.349 (-13.214 a -7.014) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.951 | +0.040 (-0.112 a +0.199) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 30.110 | -11.903 (-13.208 a -9.897) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.112 | +0.065 (-0.169 a +0.323) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 23.229 | -5.829 (-9.247 a -3.295) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.509 | -0.023 (-0.074 a +0.106) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 18.276 | -16.483 (-18.272 a +0.577) | neutro |
| clima | muito úmido | 15 | |viés| % | 16.397 | 16.194 | -0.204 (-0.253 a +0.116) | neutro |

### QMfc (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 302 | erro do p99 % | 37.225 | 12.159 | -25.109 (-27.831 a -22.639) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.757 | -0.031 (-0.564 a +0.556) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 14.751 | -24.519 (-32.666 a -15.239) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.045 | -0.075 (-0.646 a +1.129) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 12.828 | -22.604 (-27.270 a -16.207) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 12.341 | -1.145 (-4.014 a +0.907) | neutro |
| regiao | Centro-Oeste | 53 | erro do p99 % | 42.887 | 12.548 | -30.359 (-34.879 a -25.541) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 11.047 | +0.654 (-0.739 a +2.823) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 11.242 | -29.942 (-33.036 a -27.107) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.977 | +0.285 (-0.288 a +0.909) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 8.639 | -14.448 (-18.746 a -9.927) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.367 | -0.196 (-0.890 a +0.377) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 14.608 | -17.495 (-24.053 a -6.264) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 11.143 | -4.115 (-6.086 a +1.071) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 11.326 | -28.462 (-32.116 a -21.265) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 11.711 | +0.800 (-1.555 a +1.492) | neutro |
| clima | subúmido úmido | 131 | erro do p99 % | 42.013 | 11.594 | -30.494 (-33.564 a -27.588) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.825 | +0.778 (-0.399 a +1.452) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 11.037 | -18.021 (-21.956 a -14.327) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.427 | -0.105 (-0.640 a +0.428) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 23.369 | -11.390 (-25.043 a +10.142) | neutro |
| clima | muito úmido | 15 | |viés| % | 16.397 | 15.603 | -0.794 (-1.482 a +1.747) | neutro |

### QMfc90 (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 25.393 | -11.831 (-13.322 a -9.971) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.816 | +0.029 (-0.126 a +0.261) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 24.241 | -15.029 (-21.334 a -11.292) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.064 | -0.055 (-0.357 a +0.280) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 28.512 | -6.920 (-9.686 a -3.666) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.283 | -0.203 (-0.203 a +0.386) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 28.197 | -14.690 (-16.165 a -12.131) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.568 | +0.175 (-0.350 a +0.877) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 26.182 | -15.003 (-16.923 a -13.251) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.638 | -0.053 (-0.351 a +0.242) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 19.001 | -4.085 (-6.997 a -1.995) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.585 | +0.022 (-0.144 a +0.120) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 23.762 | -8.341 (-13.100 a -4.303) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 15.049 | -0.209 (-0.447 a +0.301) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 29.842 | -9.946 (-15.212 a -6.505) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.945 | +0.034 (-0.182 a +0.250) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 27.564 | -14.448 (-15.964 a -12.701) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.095 | +0.047 (-0.219 a +0.343) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 21.667 | -7.391 (-11.601 a -4.977) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.469 | -0.063 (-0.124 a +0.207) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 18.779 | -15.980 (-20.039 a -2.493) | melhora |
| clima | muito úmido | 15 | |viés| % | 16.397 | 16.175 | -0.223 (-0.234 a +1.292) | neutro |

### QMfc95 (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 23.262 | -13.963 (-15.774 a -12.262) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.920 | +0.132 (-0.124 a +0.209) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 20.444 | -18.826 (-23.517 a -14.834) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.118 | -0.001 (-0.346 a +0.258) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 25.933 | -9.499 (-12.329 a -6.747) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.388 | -0.097 (-0.203 a +0.359) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 26.442 | -16.445 (-18.243 a -12.522) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.571 | +0.178 (-0.350 a +0.894) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 23.409 | -17.775 (-20.158 a -16.357) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.704 | +0.012 (-0.203 a +0.231) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 16.716 | -6.370 (-7.633 a -3.506) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.487 | -0.077 (-0.175 a +0.089) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 20.837 | -11.266 (-15.726 a -6.713) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 15.006 | -0.253 (-0.374 a +0.458) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 28.601 | -11.186 (-17.297 a -8.956) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.950 | +0.039 (-0.219 a +0.227) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 24.929 | -17.084 (-18.677 a -15.423) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.248 | +0.201 (-0.196 a +0.284) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 20.837 | -8.221 (-12.947 a -6.234) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.458 | -0.074 (-0.162 a +0.185) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 17.798 | -16.961 (-21.041 a -1.603) | melhora |
| clima | muito úmido | 15 | |viés| % | 16.397 | 16.060 | -0.337 (-0.349 a +1.588) | neutro |

### QMc95 (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 18.826 | -18.399 (-20.247 a -16.329) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.916 | +0.128 (-0.153 a +0.299) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 18.626 | -20.644 (-27.309 a -16.193) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.087 | -0.033 (-0.395 a +0.345) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 19.532 | -15.900 (-18.976 a -12.248) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.329 | -0.157 (-0.348 a +0.621) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 21.659 | -21.227 (-23.663 a -17.145) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.576 | +0.184 (-0.501 a +0.969) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 18.595 | -22.589 (-24.098 a -20.844) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.727 | +0.035 (-0.252 a +0.287) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 14.835 | -8.251 (-11.843 a -6.072) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.444 | -0.119 (-0.417 a +0.154) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 19.107 | -12.996 (-21.901 a -9.859) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 14.947 | -0.312 (-0.449 a +0.797) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 21.943 | -17.845 (-22.719 a -13.509) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.979 | +0.069 (-0.348 a +0.348) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 19.564 | -22.449 (-24.261 a -20.983) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.317 | +0.270 (-0.188 a +0.496) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 16.304 | -12.755 (-16.940 a -9.482) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.426 | -0.106 (-0.300 a +0.251) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 19.880 | -14.879 (-26.190 a +2.403) | neutro |
| clima | muito úmido | 15 | |viés| % | 16.397 | 15.936 | -0.461 (-0.473 a +2.175) | neutro |

### LOCI90c (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 28.361 | -8.864 (-9.985 a -7.310) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.892 | +0.104 (-0.159 a +0.174) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 24.485 | -14.785 (-18.427 a -10.431) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.082 | -0.038 (-0.322 a +0.224) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 28.117 | -7.316 (-9.174 a -4.686) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.355 | -0.130 (-0.130 a +0.128) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 33.518 | -9.369 (-11.347 a -5.858) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.450 | +0.057 (-0.194 a +0.418) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 30.758 | -10.426 (-11.828 a -9.154) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.684 | -0.008 (-0.253 a +0.162) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 19.415 | -3.672 (-5.629 a -0.734) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.525 | -0.039 (-0.232 a +0.108) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 23.466 | -8.637 (-13.771 a -5.816) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 15.205 | -0.053 (-0.304 a +0.190) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 30.471 | -9.317 (-11.182 a -5.538) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.942 | +0.031 (-0.076 a +0.140) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 31.580 | -10.432 (-11.767 a -8.611) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 8.977 | -0.070 (-0.194 a +0.282) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 23.791 | -5.268 (-8.574 a -2.968) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.487 | -0.045 (-0.175 a +0.111) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 20.359 | -14.400 (-17.504 a +2.173) | neutro |
| clima | muito úmido | 15 | |viés| % | 16.397 | 16.238 | -0.159 (-0.244 a +0.347) | neutro |

### X7reg (extremos, conferência)

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 21.743 | -15.482 (-17.323 a -13.752) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.933 | +0.145 (-0.213 a +0.292) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 24.241 | -15.029 (-21.334 a -11.292) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.064 | -0.055 (-0.357 a +0.280) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 25.933 | -9.499 (-12.329 a -6.747) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.388 | -0.097 (-0.203 a +0.359) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 21.659 | -21.227 (-23.663 a -17.145) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.576 | +0.184 (-0.501 a +0.969) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 23.409 | -17.775 (-20.158 a -16.357) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.704 | +0.012 (-0.203 a +0.231) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 14.835 | -8.251 (-11.843 a -6.072) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.444 | -0.119 (-0.417 a +0.154) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 20.837 | -11.266 (-15.726 a -6.713) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 15.006 | -0.253 (-0.374 a +0.458) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 27.695 | -12.093 (-17.297 a -9.103) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.950 | +0.039 (-0.219 a +0.227) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 24.196 | -17.817 (-20.475 a -16.467) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.095 | +0.047 (-0.219 a +0.355) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 18.056 | -11.002 (-14.665 a -8.805) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.422 | -0.110 (-0.269 a +0.210) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 16.083 | -18.676 (-20.043 a -3.317) | melhora |
| clima | muito úmido | 15 | |viés| % | 16.397 | 16.175 | -0.223 (-0.234 a +1.292) | neutro |

