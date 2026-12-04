# D35 do SAB_V2 com os dados que já existem (04/12/2026 01:17, Brasília)

**Aplicado depois de ver os resultados** (emenda 4): o teste V4 de cada estudo já tinha rodado. Bootstrap das bacias ou pontos, 1.000 sorteios, semente 20261201; estratos que decidem: região e clima. Situação: melhora (IC inteiro do lado bom), neutro, aviso (piora acima da margem com IC cruzando o zero), veto (piora acima da margem e IC inteiro do lado ruim), pequeno (< 10). Nada foi gravado no Earth Engine.

## M2 (escoamento treinado) × M0 (E3 + R2): vazão da ANA 2019–2025, nunca vista

439 bacias. Régua antiga (D12, emenda 7): "fica o M0" (veto pelo Parnaíba, 9 bacias). **Este protocolo: entra com aviso em muito úmido.**

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 439 | KGE | 0.449 | 0.675 | +0.225 (+0.196 a +0.261) | melhora |
| Brasil | Brasil | 439 | |viés| % | 29.867 | 17.413 | -12.454 (-14.323 a -10.028) | melhora |
| regiao | Norte | 34 | KGE | 0.562 | 0.730 | +0.168 (+0.069 a +0.260) | melhora |
| regiao | Norte | 34 | |viés| % | 26.734 | 14.468 | -12.266 (-17.193 a -0.295) | melhora |
| regiao | Nordeste | 72 | KGE | 0.091 | 0.332 | +0.242 (+0.026 a +0.566) | melhora |
| regiao | Nordeste | 72 | |viés| % | 36.730 | 29.506 | -7.224 (-18.557 a +2.205) | neutro |
| regiao | Centro-Oeste | 51 | KGE | 0.288 | 0.596 | +0.308 (+0.186 a +0.343) | melhora |
| regiao | Centro-Oeste | 51 | |viés| % | 52.686 | 29.190 | -23.496 (-29.436 a -15.418) | melhora |
| regiao | Sudeste | 163 | KGE | 0.369 | 0.719 | +0.350 (+0.261 a +0.415) | melhora |
| regiao | Sudeste | 163 | |viés| % | 28.552 | 17.268 | -11.285 (-16.550 a -7.680) | melhora |
| regiao | Sul | 119 | KGE | 0.628 | 0.730 | +0.102 (+0.065 a +0.137) | melhora |
| regiao | Sul | 119 | |viés| % | 24.828 | 13.223 | -11.605 (-14.686 a -8.756) | melhora |
| clima | semiárido | 11 | KGE | -0.328 | 0.093 | +0.421 (-0.310 a +1.322) | neutro |
| clima | semiárido | 11 | |viés| % | 31.128 | 30.728 | -0.400 (-11.097 a +14.792) | neutro |
| clima | subúmido seco | 42 | KGE | -0.283 | 0.441 | +0.724 (+0.203 a +1.177) | melhora |
| clima | subúmido seco | 42 | |viés| % | 38.537 | 19.563 | -18.975 (-26.655 a -4.239) | melhora |
| clima | subúmido úmido | 235 | KGE | 0.369 | 0.665 | +0.295 (+0.237 a +0.344) | melhora |
| clima | subúmido úmido | 235 | |viés| % | 35.154 | 20.320 | -14.834 (-17.774 a -10.154) | melhora |
| clima | úmido | 143 | KGE | 0.605 | 0.730 | +0.126 (+0.086 a +0.175) | melhora |
| clima | úmido | 143 | |viés| % | 24.052 | 13.318 | -10.734 (-14.486 a -7.040) | melhora |
| clima | muito úmido | 8 | KGE | 0.655 | 0.791 | +0.137 (+0.060 a +0.225) | pequeno |
| clima | muito úmido | 8 | |viés| % | 10.633 | 7.438 | -3.195 (-30.406 a +0.351) | pequeno |

## U0T (teto na porosidade) × U0: SMAP, teste V4 de 2026 (calibração 2015–2025)

1962 pontos. Régua antiga (D13 V4): "passou". **Este protocolo: entra.** Ressalva da ficha 5: antes de entrar no SAB_V2 falta conferir a porosidade nos pontos do SMAP e o GLDAS por década (emenda 1 do D13). Atenção: na cascata de 2026 (E5, outra montagem, porosidade da grade) o U0T PIOROU o ubRMSE (+0,0033, IC +0,0026 a +0,0040); os dois testes discordam, e a conferência da porosidade decide.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 1962 | ubRMSE m³/m³ | 0.062 | 0.061 | -0.000 (-0.001 a -0.000) | melhora |
| regiao | Norte | 891 | ubRMSE m³/m³ | 0.085 | 0.083 | -0.002 (-0.003 a -0.001) | melhora |
| regiao | Nordeste | 341 | ubRMSE m³/m³ | 0.041 | 0.041 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Centro-Oeste | 385 | ubRMSE m³/m³ | 0.054 | 0.054 | -0.000 (-0.001 a +0.000) | neutro |
| regiao | Sudeste | 222 | ubRMSE m³/m³ | 0.050 | 0.050 | +0.000 (+0.000 a +0.000) | neutro |
| regiao | Sul | 123 | ubRMSE m³/m³ | 0.061 | 0.061 | -0.000 (-0.000 a +0.001) | neutro |
| clima | semiárido | 176 | ubRMSE m³/m³ | 0.042 | 0.042 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido seco | 126 | ubRMSE m³/m³ | 0.046 | 0.046 | +0.000 (+0.000 a +0.000) | neutro |
| clima | subúmido úmido | 636 | ubRMSE m³/m³ | 0.047 | 0.047 | +0.000 (-0.000 a +0.000) | neutro |
| clima | úmido | 854 | ubRMSE m³/m³ | 0.084 | 0.082 | -0.002 (-0.003 a -0.001) | melhora |
| clima | muito úmido | 170 | ubRMSE m³/m³ | 0.082 | 0.080 | -0.002 (-0.003 a -0.000) | melhora |

## F2 (fusão com os pluviômetros da ANA) × F0: automáticas do INMET 2000–2026

687 estações (587 com ≥ 3 postos da ANA a até 50 km). Decide o |viés| (3 pontos); correlação e detecção só relatadas. Régua antiga (D24 item B): "fica o F0" (detecção no N, NE e CO). **Este protocolo: entra.** Ressalva: em 2000–2025 o BR-DWGD já usa parte desses postos (não é todo independente).

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 677 | |viés| % | 10.032 | 8.371 | -1.661 (-2.399 a -0.795) | melhora |
| Brasil | Brasil | 587 | correlação diária | 0.429 | 0.599 | +0.170 (+0.153 a +0.194) | melhora |
| Brasil | Brasil | 687 | detecção ≥ 1 mm % | 80.792 | 81.942 | +1.151 (+0.501 a +2.044) | melhora |
| regiao | Norte | 88 | |viés| % | 6.674 | 6.530 | -0.144 (-1.154 a +0.988) | neutro |
| regiao | Norte | 86 | correlação diária | 0.348 | 0.369 | +0.021 (+0.006 a +0.040) | melhora |
| regiao | Norte | 88 | detecção ≥ 1 mm % | 86.553 | 85.236 | -1.317 (-2.694 a -0.420) | neutro |
| regiao | Nordeste | 148 | |viés| % | 13.305 | 9.815 | -3.491 (-6.638 a -1.274) | melhora |
| regiao | Nordeste | 140 | correlação diária | 0.411 | 0.546 | +0.135 (+0.094 a +0.202) | melhora |
| regiao | Nordeste | 154 | detecção ≥ 1 mm % | 79.673 | 75.405 | -4.268 (-6.197 a -1.678) | veto |
| regiao | Centro-Oeste | 141 | |viés| % | 13.548 | 11.927 | -1.621 (-4.130 a -0.102) | melhora |
| regiao | Centro-Oeste | 112 | correlação diária | 0.387 | 0.440 | +0.052 (+0.022 a +0.087) | melhora |
| regiao | Centro-Oeste | 141 | detecção ≥ 1 mm % | 81.577 | 79.209 | -2.368 (-4.561 a -0.898) | neutro |
| regiao | Sudeste | 152 | |viés| % | 7.764 | 6.686 | -1.079 (-3.012 a +0.169) | neutro |
| regiao | Sudeste | 147 | correlação diária | 0.471 | 0.692 | +0.221 (+0.202 a +0.245) | melhora |
| regiao | Sudeste | 153 | detecção ≥ 1 mm % | 81.364 | 85.651 | +4.288 (+2.942 a +5.718) | melhora |
| regiao | Sul | 148 | |viés| % | 9.853 | 9.615 | -0.238 (-2.010 a +1.674) | neutro |
| regiao | Sul | 102 | correlação diária | 0.486 | 0.812 | +0.325 (+0.283 a +0.347) | melhora |
| regiao | Sul | 151 | detecção ≥ 1 mm % | 76.070 | 83.916 | +7.846 (+6.362 a +9.813) | melhora |
| clima | semiárido | 76 | |viés| % | 12.065 | 7.732 | -4.333 (-7.189 a +0.032) | neutro |
| clima | semiárido | 75 | correlação diária | 0.406 | 0.548 | +0.143 (+0.084 a +0.253) | melhora |
| clima | semiárido | 77 | detecção ≥ 1 mm % | 72.917 | 72.379 | -0.537 (-3.066 a +0.148) | neutro |
| clima | subúmido seco | 45 | |viés| % | 12.035 | 9.149 | -2.886 (-6.850 a +1.300) | neutro |
| clima | subúmido seco | 44 | correlação diária | 0.450 | 0.606 | +0.156 (+0.060 a +0.244) | melhora |
| clima | subúmido seco | 45 | detecção ≥ 1 mm % | 80.464 | 78.231 | -2.233 (-3.802 a +1.339) | neutro |
| clima | subúmido úmido | 284 | |viés| % | 10.108 | 8.221 | -1.887 (-2.909 a -0.630) | melhora |
| clima | subúmido úmido | 258 | correlação diária | 0.420 | 0.577 | +0.157 (+0.098 a +0.178) | melhora |
| clima | subúmido úmido | 286 | detecção ≥ 1 mm % | 81.663 | 81.914 | +0.251 (-0.815 a +1.353) | neutro |
| clima | úmido | 248 | |viés| % | 9.562 | 8.481 | -1.081 (-2.124 a +0.470) | neutro |
| clima | úmido | 188 | correlação diária | 0.462 | 0.680 | +0.218 (+0.171 a +0.248) | melhora |
| clima | úmido | 250 | detecção ≥ 1 mm % | 81.188 | 85.477 | +4.289 (+2.719 a +5.840) | melhora |
| clima | muito úmido | 24 | |viés| % | 10.865 | 9.904 | -0.961 (-6.381 a +1.057) | neutro |
| clima | muito úmido | 22 | correlação diária | 0.407 | 0.524 | +0.117 (+0.000 a +0.323) | neutro |
| clima | muito úmido | 25 | detecção ≥ 1 mm % | 89.138 | 90.736 | +1.598 (-2.508 a +3.472) | neutro |

## Extremos: X2c × X1 (erro do p99 dos dias com ≥ 1 mm), automáticas do INMET 2000–2026

Só o quadro: o D35 ainda não tem medida de extremos fixada (ficha 8: "D35 de extremos com QM/LOCI, com emenda e rodada próprias"). A coluna "situação" usa 3 pontos só como referência, não decide.

| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 596 | erro do p99 % | 38.139 | 34.636 | -3.503 (-4.301 a -2.393) | melhora |
| regiao | Norte | 88 | erro do p99 % | 47.572 | 43.344 | -4.229 (-5.889 a -2.392) | melhora |
| regiao | Nordeste | 141 | erro do p99 % | 35.826 | 34.534 | -1.292 (-3.490 a +0.212) | neutro |
| regiao | Centro-Oeste | 112 | erro do p99 % | 42.499 | 39.826 | -2.673 (-3.602 a -1.488) | melhora |
| regiao | Sudeste | 149 | erro do p99 % | 41.467 | 34.792 | -6.675 (-7.100 a -5.493) | melhora |
| regiao | Sul | 106 | erro do p99 % | 22.181 | 22.240 | +0.059 (-1.319 a +1.013) | neutro |
| clima | semiárido | 75 | erro do p99 % | 34.564 | 31.523 | -3.041 (-5.832 a -0.930) | melhora |
| clima | subúmido seco | 44 | erro do p99 % | 38.282 | 34.179 | -4.103 (-6.981 a -1.450) | melhora |
| clima | subúmido úmido | 259 | erro do p99 % | 42.184 | 36.819 | -5.365 (-6.036 a -4.173) | melhora |
| clima | úmido | 194 | erro do p99 % | 31.760 | 30.792 | -0.969 (-3.508 a +0.667) | neutro |
| clima | muito úmido | 24 | erro do p99 % | 36.586 | 34.639 | -1.948 (-5.159 a +1.973) | neutro |

## O que ainda falta para o SAB_V2 (precisa do Earth Engine, só leitura)

- **Extremos com QM/LOCI** pelo D35: precisa da emenda de extremos (medida e margem fixadas antes) e de rodada.
- **M2 na grade** (rodada no SAB_SIM) antes de montar o SAB_V2, como pede a ficha 6.
- **U0T:** porosidade nos pontos do SMAP e GLDAS por década (ficha 5).

