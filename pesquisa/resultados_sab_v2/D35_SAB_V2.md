# D35 do SAB_V2 com os dados que já existem (04/12/2026 01:00, Brasília)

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

## O que ainda falta para o SAB_V2 (precisa do Earth Engine, só leitura)

- **F2 (fusão com pluviômetros da ANA)** e **extremos (X2c)**: falta a tabela por estação do D24 (tarefa `d24_por_estacao`).
- **Extremos com QM/LOCI** pelo D35: precisa da emenda de extremos (medida e margem fixadas antes) e de rodada.
- **M2 na grade** (rodada no SAB_SIM) antes de montar o SAB_V2, como pede a ficha 6.
- **U0T:** porosidade nos pontos do SMAP e GLDAS por década (ficha 5).

