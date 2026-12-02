# Sensibilidade à resolução: cada referência na grade do SAB (0,1°) × na resolução nativa

Diferença = nativa − grade do SAB, na média mensal de cada região (a mesma máscara de pixels entregues). Somas em % do valor; o resto na unidade da variável. Regra fixada antes de rodar: irrelevante se o percentil 95 de |diferença| ≤ 1/5 da tolerância das comparações (cabeçalho do script).

| Fonte | Variável | Região | Meses | Mediana da diferença | P95 de \|diferença\| | Limite | Resultado |
|---|---|---|---|---|---|---|---|
| chirps | mean | Brasil | 549 | +0.002 | 0.011 | - | só correlação (unidade diferente) |
| chirps | mean | Centro-Oeste | 549 | +0.002 | 0.015 | - | só correlação (unidade diferente) |
| chirps | mean | Nordeste | 549 | +0.014 | 0.052 | - | só correlação (unidade diferente) |
| chirps | mean | Norte | 549 | +0.004 | 0.011 | - | só correlação (unidade diferente) |
| chirps | mean | Sudeste | 549 | +0.006 | 0.022 | - | só correlação (unidade diferente) |
| chirps | mean | Sul | 549 | +0.001 | 0.025 | - | só correlação (unidade diferente) |
| terraclimate | agua_solo | Brasil | 768 | -0.052 | 0.087 | - | só correlação (unidade diferente) |
| terraclimate | agua_solo | Centro-Oeste | 768 | -0.227 | 0.289 | - | só correlação (unidade diferente) |
| terraclimate | agua_solo | Nordeste | 768 | -0.202 | 0.341 | - | só correlação (unidade diferente) |
| terraclimate | agua_solo | Norte | 768 | +0.072 | 0.140 | - | só correlação (unidade diferente) |
| terraclimate | agua_solo | Sudeste | 768 | -0.041 | 0.150 | - | só correlação (unidade diferente) |
| terraclimate | agua_solo | Sul | 768 | +0.004 | 0.057 | - | só correlação (unidade diferente) |
| terraclimate | escoamento | Brasil | 768 | -0.200% | 0.489% | 1.0% | ✅ irrelevante |
| terraclimate | escoamento | Centro-Oeste | 768 | -0.270% | 1.344% | 1.0% | ⚠️ relevante |
| terraclimate | escoamento | Nordeste | 768 | -0.471% | 1.453% | 1.0% | ⚠️ relevante |
| terraclimate | escoamento | Norte | 768 | -0.229% | 0.711% | 1.0% | ✅ irrelevante |
| terraclimate | escoamento | Sudeste | 768 | +0.085% | 1.527% | 1.0% | ⚠️ relevante |
| terraclimate | escoamento | Sul | 768 | -0.175% | 0.740% | 1.0% | ✅ irrelevante |
| terraclimate | et_potencial | Brasil | 768 | -0.016% | 0.024% | 1.0% | ✅ irrelevante |
| terraclimate | et_potencial | Centro-Oeste | 768 | -0.005% | 0.034% | 1.0% | ✅ irrelevante |
| terraclimate | et_potencial | Nordeste | 768 | -0.015% | 0.048% | 1.0% | ✅ irrelevante |
| terraclimate | et_potencial | Norte | 768 | -0.001% | 0.020% | 1.0% | ✅ irrelevante |
| terraclimate | et_potencial | Sudeste | 768 | -0.058% | 0.101% | 1.0% | ✅ irrelevante |
| terraclimate | et_potencial | Sul | 768 | -0.058% | 0.102% | 1.0% | ✅ irrelevante |
| terraclimate | et_real | Brasil | 768 | -0.018% | 0.036% | 1.0% | ✅ irrelevante |
| terraclimate | et_real | Centro-Oeste | 768 | -0.016% | 0.158% | 1.0% | ✅ irrelevante |
| terraclimate | et_real | Nordeste | 768 | -0.016% | 0.240% | 1.0% | ✅ irrelevante |
| terraclimate | et_real | Norte | 768 | -0.018% | 0.055% | 1.0% | ✅ irrelevante |
| terraclimate | et_real | Sudeste | 768 | -0.009% | 0.323% | 1.0% | ✅ irrelevante |
| terraclimate | et_real | Sul | 768 | -0.050% | 0.103% | 1.0% | ✅ irrelevante |
| terraclimate | pr_mm | Brasil | 768 | -0.114% | 0.286% | 1.0% | ✅ irrelevante |
| terraclimate | pr_mm | Centro-Oeste | 768 | -0.150% | 0.908% | 1.0% | ✅ irrelevante |
| terraclimate | pr_mm | Nordeste | 768 | -0.172% | 0.429% | 1.0% | ✅ irrelevante |
| terraclimate | pr_mm | Norte | 768 | -0.112% | 0.354% | 1.0% | ✅ irrelevante |
| terraclimate | pr_mm | Sudeste | 768 | -0.052% | 0.354% | 1.0% | ✅ irrelevante |
| terraclimate | pr_mm | Sul | 768 | -0.114% | 0.307% | 1.0% | ✅ irrelevante |
| terraclimate | rs | Brasil | 768 | -0.001 | 0.003 | 0.1 | ✅ irrelevante |
| terraclimate | rs | Centro-Oeste | 768 | -0.000 | 0.005 | 0.1 | ✅ irrelevante |
| terraclimate | rs | Nordeste | 768 | -0.000 | 0.006 | 0.1 | ✅ irrelevante |
| terraclimate | rs | Norte | 768 | +0.000 | 0.003 | 0.1 | ✅ irrelevante |
| terraclimate | rs | Sudeste | 768 | -0.005 | 0.011 | 0.1 | ✅ irrelevante |
| terraclimate | rs | Sul | 768 | -0.005 | 0.009 | 0.1 | ✅ irrelevante |
| terraclimate | tmax_C | Brasil | 768 | -0.014 | 0.015 | 0.1 | ✅ irrelevante |
| terraclimate | tmax_C | Centro-Oeste | 768 | -0.015 | 0.018 | 0.1 | ✅ irrelevante |
| terraclimate | tmax_C | Nordeste | 768 | -0.015 | 0.019 | 0.1 | ✅ irrelevante |
| terraclimate | tmax_C | Norte | 768 | -0.010 | 0.012 | 0.1 | ✅ irrelevante |
| terraclimate | tmax_C | Sudeste | 768 | -0.022 | 0.026 | 0.1 | ✅ irrelevante |
| terraclimate | tmax_C | Sul | 768 | -0.020 | 0.025 | 0.1 | ✅ irrelevante |
| terraclimate | tmin_C | Brasil | 768 | -0.013 | 0.014 | 0.1 | ✅ irrelevante |
| terraclimate | tmin_C | Centro-Oeste | 768 | -0.015 | 0.018 | 0.1 | ✅ irrelevante |
| terraclimate | tmin_C | Nordeste | 768 | -0.013 | 0.015 | 0.1 | ✅ irrelevante |
| terraclimate | tmin_C | Norte | 768 | -0.012 | 0.014 | 0.1 | ✅ irrelevante |
| terraclimate | tmin_C | Sudeste | 768 | -0.015 | 0.020 | 0.1 | ✅ irrelevante |
| terraclimate | tmin_C | Sul | 768 | -0.011 | 0.014 | 0.1 | ✅ irrelevante |
| terraclimate | u2 | Brasil | 768 | -0.000 | 0.001 | 0.04 | ✅ irrelevante |
| terraclimate | u2 | Centro-Oeste | 768 | -0.000 | 0.001 | 0.04 | ✅ irrelevante |
| terraclimate | u2 | Nordeste | 768 | -0.001 | 0.001 | 0.04 | ✅ irrelevante |
| terraclimate | u2 | Norte | 768 | -0.001 | 0.001 | 0.04 | ✅ irrelevante |
| terraclimate | u2 | Sudeste | 768 | +0.000 | 0.001 | 0.04 | ✅ irrelevante |
| terraclimate | u2 | Sul | 768 | +0.000 | 0.001 | 0.04 | ✅ irrelevante |
| terraclimate | vpd | Brasil | 768 | -0.001 | 0.001 | 0.02 | ✅ irrelevante |
| terraclimate | vpd | Centro-Oeste | 768 | -0.001 | 0.002 | 0.02 | ✅ irrelevante |
| terraclimate | vpd | Nordeste | 768 | -0.001 | 0.002 | 0.02 | ✅ irrelevante |
| terraclimate | vpd | Norte | 768 | -0.001 | 0.001 | 0.02 | ✅ irrelevante |
| terraclimate | vpd | Sudeste | 768 | -0.002 | 0.003 | 0.02 | ✅ irrelevante |
| terraclimate | vpd | Sul | 768 | -0.002 | 0.002 | 0.02 | ✅ irrelevante |

**Nos 27 estados** (fora da tabela; todos no CSV): 198 de 297 combinações irrelevantes.

**Onde a resolução pesa:** terraclimate/escoamento/Centro-Oeste; terraclimate/escoamento/Nordeste; terraclimate/escoamento/Sudeste; terraclimate/escoamento/UF acre; terraclimate/escoamento/UF amapa; terraclimate/escoamento/UF maranhao; terraclimate/escoamento/UF minas gerais; terraclimate/escoamento/UF parana; terraclimate/escoamento/UF pernambuco; terraclimate/escoamento/UF roraima; terraclimate/escoamento/UF santa catarina; terraclimate/escoamento/UF sao paulo; terraclimate/escoamento/UF sergipe; terraclimate/et_real/UF alagoas; terraclimate/et_real/UF ceara; terraclimate/et_real/UF distrito federal; terraclimate/et_real/UF paraiba; terraclimate/et_real/UF pernambuco; terraclimate/et_real/UF rio grande do norte; terraclimate/et_real/UF sergipe; terraclimate/pr_mm/UF alagoas; terraclimate/pr_mm/UF maranhao; terraclimate/pr_mm/UF mato grosso; terraclimate/pr_mm/UF paraiba; terraclimate/pr_mm/UF pernambuco; terraclimate/pr_mm/UF rondonia; terraclimate/pr_mm/UF sergipe

**Meses ou estados que o Earth Engine não fechou** (13; a fonte fica "incompleta" onde faltam):

- modis_terra_lst 2003-09: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2003-10: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2004-09: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2004-10: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2005-09: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2005-10: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2006-09: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2006-10: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2007-09: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2007-10: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2008-09: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2008-10: tempo esgotado no Earth Engine (4 tentativas)
- modis_terra_lst 2009-09: tempo esgotado no Earth Engine (4 tentativas)

**modis_terra_lst: ainda sem nenhum mês medido** (não entra como irrelevante).

**modis_aqua_lst: ainda sem nenhum mês medido** (não entra como irrelevante).

**modis_mod16_et: ainda sem nenhum mês medido** (não entra como irrelevante).

**smap: ainda sem nenhum mês medido** (não entra como irrelevante).

**gldas: ainda sem nenhum mês medido** (não entra como irrelevante).
