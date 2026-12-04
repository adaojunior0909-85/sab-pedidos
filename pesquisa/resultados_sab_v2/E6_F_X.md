# Emenda 6 do D35: F2h, F2reg, QMf, QMfc, LOCI95c (04/12/2026 07:32, Brasília)

687 automáticas do INMET; metade de escolha 342, de conferência 345 (semente 20261204). Regras fixadas antes de rodar (emenda 6, `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`). Nada foi gravado no Earth Engine.

## F6. Precipitação: F2h e F2reg

F2reg: F2 em Centro-Oeste, Nordeste, Norte, Sul; F0 nas outras.

| Candidato | Metade | Passa? | Veredito | Correlação mediana | Alarme falso mediano |
|---|---|---|---|---|---|
| F2h | escolha | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.570 | 47.3% |
| F2h | conferência | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.586 | 47.4% |
| F2reg | escolha | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.494 | 42.6% |
| F2reg | conferência | não | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %), subúmido seco (detecção %) | 0.496 | 42.6% |
| F0 (base) | conferência | - | - | 0.433 | 47.4% |

**Decisão F6 (regra fixada antes):** **Nenhum candidato passa na escolha: fica o F0 com aviso.**

### F2h, metade de escolha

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

### F2h, metade de conferência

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

### F2reg, metade de escolha

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 9.301 | -0.678 (-2.250 a +0.010) | neutro |
| Brasil | Brasil | 337 | detecção % | 80.952 | 81.567 | +0.615 (-0.336 a +1.337) | neutro |
| regiao | Norte | 44 | |viés| % | 6.178 | 5.908 | -0.270 (-1.623 a +1.028) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 84.828 | -1.562 (-3.073 a +0.363) | neutro |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 9.989 | -2.859 (-6.931 a +0.000) | neutro |
| regiao | Nordeste | 73 | detecção % | 78.343 | 75.269 | -3.074 (-6.805 a +0.000) | aviso |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 12.019 | -1.961 (-5.628 a -0.099) | melhora |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 79.820 | -1.763 (-4.546 a +0.008) | neutro |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 7.860 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 81.418 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 74 | |viés| % | 9.453 | 8.453 | -1.000 (-2.898 a +2.464) | neutro |
| regiao | Sul | 74 | detecção % | 76.775 | 85.488 | +8.713 (+4.906 a +10.649) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 7.732 | -4.310 (-8.433 a +2.127) | neutro |
| clima | semiárido | 38 | detecção % | 72.761 | 72.392 | -0.370 (-2.692 a +1.722) | neutro |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 12.848 | -1.575 (-8.471 a +2.044) | neutro |
| clima | subúmido seco | 19 | detecção % | 77.487 | 77.373 | -0.114 (-3.480 a +0.000) | neutro |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 10.184 | -0.673 (-2.200 a +0.345) | neutro |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 80.753 | -0.807 (-1.374 a -0.094) | neutro |
| clima | úmido | 130 | |viés| % | 7.895 | 7.030 | -0.865 (-2.601 a +0.685) | neutro |
| clima | úmido | 130 | detecção % | 82.793 | 85.511 | +2.718 (+0.885 a +4.847) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 11.667 | +0.000 (-3.630 a +1.385) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 87.565 | -0.190 (-3.882 a +6.439) | pequeno |

### F2reg, metade de conferência

Veredito: entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Nordeste (detecção %), Centro-Oeste (detecção %), subúmido seco (detecção %).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 340 | |viés| % | 10.087 | 9.077 | -1.010 (-2.122 a -0.132) | melhora |
| Brasil | Brasil | 340 | detecção % | 80.839 | 80.664 | -0.175 (-1.007 a +0.666) | neutro |
| regiao | Norte | 44 | |viés| % | 8.135 | 7.771 | -0.364 (-1.822 a +1.371) | neutro |
| regiao | Norte | 44 | detecção % | 86.748 | 85.318 | -1.430 (-3.012 a -0.258) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.482 | 9.149 | -4.334 (-7.503 a -0.527) | melhora |
| regiao | Nordeste | 75 | detecção % | 80.792 | 76.399 | -4.393 (-7.825 a -1.729) | veto |
| regiao | Centro-Oeste | 71 | |viés| % | 12.028 | 11.258 | -0.770 (-5.053 a +1.779) | neutro |
| regiao | Centro-Oeste | 71 | detecção % | 81.319 | 78.278 | -3.041 (-5.957 a -0.988) | veto |
| regiao | Sudeste | 76 | |viés| % | 7.470 | 7.470 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.345 | 81.345 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 74 | |viés| % | 10.087 | 10.192 | +0.105 (-1.965 a +2.270) | neutro |
| regiao | Sul | 74 | detecção % | 75.321 | 83.648 | +8.327 (+5.997 a +10.407) | melhora |
| clima | semiárido | 38 | |viés| % | 12.065 | 7.269 | -4.796 (-9.192 a +0.571) | neutro |
| clima | semiárido | 38 | detecção % | 75.116 | 72.681 | -2.435 (-3.859 a +0.113) | neutro |
| clima | subúmido seco | 26 | |viés| % | 11.316 | 10.090 | -1.226 (-6.447 a +3.712) | neutro |
| clima | subúmido seco | 26 | detecção % | 81.068 | 77.004 | -4.064 (-7.499 a -1.146) | veto |
| clima | subúmido úmido | 143 | |viés| % | 9.077 | 7.638 | -1.439 (-3.213 a +0.000) | neutro |
| clima | subúmido úmido | 143 | detecção % | 82.574 | 80.528 | -2.047 (-2.925 a -0.615) | neutro |
| clima | úmido | 118 | |viés| % | 10.491 | 10.743 | +0.252 (-1.143 a +1.985) | neutro |
| clima | úmido | 118 | detecção % | 80.312 | 83.845 | +3.533 (+2.125 a +6.380) | melhora |
| clima | muito úmido | 15 | |viés| % | 10.063 | 10.217 | +0.154 (-6.192 a +1.962) | neutro |
| clima | muito úmido | 15 | detecção % | 90.234 | 90.736 | +0.501 (-4.659 a +1.904) | neutro |

## X6. Extremos (ajuste: escolha, 2000–2012; medida: conferência, 2013–2026)

| Candidato | Erro do p99: X1 → candidato | Queda relativa | \|viés\| mensal | Correlação | Alarme falso | Veredito D35 | Passa? |
|---|---|---|---|---|---|---|---|
| QMc | 37.2% → 31.6% | 15.2% | 9.8% → 9.8% | 0.432 → 0.432 | 46.9% → 44.9% | entra | sim |
| QMf | 37.2% → 12.0% | 67.6% | 9.8% → 12.3% | 0.432 → 0.400 | 46.9% → 38.1% | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Norte (|viés| %), Centro-Oeste (|viés| %), subúmido úmido (|viés| %) | não |
| QMfc | 37.2% → 12.2% | 67.3% | 9.8% → 9.8% | 0.432 → 0.397 | 46.9% → 38.2% | entra | não |
| LOCI95c | 37.2% → 27.2% | 26.9% | 9.8% → 9.8% | 0.432 → 0.417 | 46.9% → 46.7% | entra | sim |

**Decisão X6 (regra fixada antes; o QMc conta):** **Entra o LOCI95c.**

### QMc

Veredito: entra.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 305 | erro do p99 % | 37.225 | 31.555 | -5.669 (-7.154 a -4.165) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 9.839 | +0.052 (-0.166 a +0.203) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 26.373 | -12.897 (-16.018 a -7.881) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 8.179 | +0.059 (-0.217 a +0.203) | neutro |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 32.644 | -2.788 (-5.477 a +0.566) | neutro |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 13.450 | -0.036 (-0.145 a +0.200) | neutro |
| regiao | Centro-Oeste | 56 | erro do p99 % | 42.887 | 31.930 | -10.957 (-12.600 a -8.082) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 10.567 | +0.174 (-0.325 a +1.241) | neutro |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 34.279 | -6.905 (-7.486 a -5.012) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 9.660 | -0.031 (-0.207 a +0.133) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 22.962 | -0.124 (-2.199 a +2.539) | neutro |
| regiao | Sul | 74 | |viés| % | 9.564 | 9.640 | +0.076 (-0.198 a +0.141) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 29.213 | -2.890 (-6.801 a +0.609) | neutro |
| clima | semiárido | 38 | |viés| % | 15.259 | 15.240 | -0.019 (-0.145 a +0.234) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 34.189 | -5.598 (-7.312 a -0.083) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 10.905 | -0.006 (-0.317 a +0.199) | neutro |
| clima | subúmido úmido | 134 | erro do p99 % | 42.013 | 33.091 | -8.922 (-10.602 a -7.154) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 9.184 | +0.137 (-0.207 a +0.571) | neutro |
| clima | úmido | 92 | erro do p99 % | 29.058 | 26.655 | -2.403 (-5.899 a -0.631) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 9.522 | -0.010 (-0.142 a +0.148) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 25.211 | -9.549 (-14.258 a +2.425) | neutro |
| clima | muito úmido | 15 | |viés| % | 16.397 | 16.269 | -0.128 (-0.140 a +1.084) | neutro |

### QMf

Veredito: entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Norte (|viés| %), Centro-Oeste (|viés| %), subúmido úmido (|viés| %).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 302 | erro do p99 % | 37.225 | 12.046 | -25.221 (-27.896 a -22.517) | melhora |
| Brasil | Brasil | 340 | |viés| % | 9.788 | 12.314 | +2.527 (+1.167 a +4.149) | neutro |
| regiao | Norte | 44 | erro do p99 % | 39.270 | 18.142 | -21.129 (-31.933 a -11.401) | melhora |
| regiao | Norte | 44 | |viés| % | 8.120 | 11.792 | +3.673 (+1.265 a +6.876) | veto |
| regiao | Nordeste | 74 | erro do p99 % | 35.432 | 13.545 | -21.888 (-26.406 a -15.043) | melhora |
| regiao | Nordeste | 75 | |viés| % | 13.485 | 17.119 | +3.634 (-0.584 a +8.142) | aviso |
| regiao | Centro-Oeste | 53 | erro do p99 % | 42.887 | 12.452 | -30.455 (-35.286 a -25.123) | melhora |
| regiao | Centro-Oeste | 71 | |viés| % | 10.393 | 18.283 | +7.891 (+2.744 a +13.008) | veto |
| regiao | Sudeste | 76 | erro do p99 % | 41.184 | 8.795 | -32.389 (-36.066 a -27.454) | melhora |
| regiao | Sudeste | 76 | |viés| % | 9.691 | 8.424 | -1.267 (-3.131 a +1.016) | neutro |
| regiao | Sul | 55 | erro do p99 % | 23.087 | 10.042 | -13.045 (-17.498 a -8.313) | melhora |
| regiao | Sul | 74 | |viés| % | 9.564 | 7.378 | -2.186 (-4.040 a +1.039) | neutro |
| clima | semiárido | 38 | erro do p99 % | 32.103 | 17.795 | -14.308 (-22.113 a -8.386) | melhora |
| clima | semiárido | 38 | |viés| % | 15.259 | 18.122 | +2.863 (-2.656 a +11.355) | neutro |
| clima | subúmido seco | 26 | erro do p99 % | 39.788 | 13.545 | -26.243 (-31.118 a -16.805) | melhora |
| clima | subúmido seco | 26 | |viés| % | 10.911 | 14.072 | +3.161 (-4.348 a +9.973) | aviso |
| clima | subúmido úmido | 131 | erro do p99 % | 42.013 | 10.527 | -31.561 (-35.908 a -28.217) | melhora |
| clima | subúmido úmido | 143 | |viés| % | 9.047 | 13.360 | +4.313 (+1.278 a +6.624) | veto |
| clima | úmido | 92 | erro do p99 % | 29.058 | 11.413 | -17.645 (-21.849 a -14.332) | melhora |
| clima | úmido | 118 | |viés| % | 9.532 | 10.580 | +1.048 (-1.893 a +2.748) | neutro |
| clima | muito úmido | 15 | erro do p99 % | 34.759 | 23.843 | -10.916 (-24.322 a +16.330) | neutro |
| clima | muito úmido | 15 | |viés| % | 16.397 | 14.002 | -2.396 (-5.802 a +7.628) | neutro |

### QMfc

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

### LOCI95c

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

