# Tratamento individual do F2 e dos extremos (D35, emenda 5, itens F e X) (04/12/2026 07:03, Brasília)

687 automáticas do INMET; metade de escolha 342, de conferência 345 (sorteio por região, semente 20261204). **D35 adotado depois de ver os resultados** (emenda 4): pela régua antiga (D24) ficariam o F0 e o X1. Nada foi gravado no Earth Engine.

## F. Fusão com a ANA

F2r: recuo para o F0 em nenhuma região (veto na detecção, metade de escolha).

### Escolha

| Candidato | Passa? | Veredito | Correlação mediana |
|---|---|---|---|
| F2 | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.593 |
| F2o | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.582 |
| F2r | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.593 |

**Decisão F (regra fixada antes):** **Nenhum candidato passa na escolha: fica o F0 com aviso.**

## Quadros da escolha por estrato (metade de escolha, contra o F0)

### F2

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

### F2o

Veredito: não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 337 | |viés| % | 9.979 | 16.649 | +6.670 (+4.839 a +8.994) | veto |
| Brasil | Brasil | 337 | detecção % | 80.952 | 89.340 | +8.388 (+7.316 a +9.286) | melhora |
| regiao | Norte | 44 | |viés| % | 6.178 | 6.513 | +0.335 (-1.216 a +3.643) | neutro |
| regiao | Norte | 44 | detecção % | 86.390 | 87.790 | +1.400 (+0.337 a +3.619) | melhora |
| regiao | Nordeste | 73 | |viés| % | 12.848 | 18.212 | +5.364 (+0.808 a +10.539) | veto |
| regiao | Nordeste | 73 | detecção % | 78.343 | 85.368 | +7.025 (+3.417 a +10.203) | melhora |
| regiao | Centro-Oeste | 70 | |viés| % | 13.980 | 23.961 | +9.981 (+5.393 a +14.050) | veto |
| regiao | Centro-Oeste | 70 | detecção % | 81.583 | 87.349 | +5.766 (+2.797 a +8.170) | melhora |
| regiao | Sudeste | 76 | |viés| % | 7.860 | 10.363 | +2.504 (-1.075 a +6.935) | neutro |
| regiao | Sudeste | 76 | detecção % | 81.418 | 92.818 | +11.399 (+10.232 a +12.438) | melhora |
| regiao | Sul | 74 | |viés| % | 9.453 | 23.325 | +13.872 (+10.663 a +17.590) | veto |
| regiao | Sul | 74 | detecção % | 76.775 | 90.527 | +13.753 (+10.804 a +15.875) | melhora |
| clima | semiárido | 38 | |viés| % | 12.042 | 16.669 | +4.627 (+0.884 a +12.660) | veto |
| clima | semiárido | 38 | detecção % | 72.761 | 78.688 | +5.926 (+3.200 a +13.065) | melhora |
| clima | subúmido seco | 19 | |viés| % | 14.423 | 17.859 | +3.436 (-0.726 a +10.084) | aviso |
| clima | subúmido seco | 19 | detecção % | 77.487 | 83.400 | +5.913 (+0.375 a +11.101) | melhora |
| clima | subúmido úmido | 141 | |viés| % | 10.857 | 17.453 | +6.596 (+2.742 a +9.700) | veto |
| clima | subúmido úmido | 141 | detecção % | 81.560 | 89.433 | +7.873 (+6.259 a +9.117) | melhora |
| clima | úmido | 130 | |viés| % | 7.895 | 15.778 | +7.883 (+5.135 a +12.796) | veto |
| clima | úmido | 130 | detecção % | 82.793 | 91.791 | +8.998 (+7.110 a +10.937) | melhora |
| clima | muito úmido | 9 | |viés| % | 11.667 | 8.916 | -2.751 (-8.170 a +16.377) | pequeno |
| clima | muito úmido | 9 | detecção % | 87.755 | 92.623 | +4.868 (+0.013 a +15.986) | pequeno |

### F2r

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

