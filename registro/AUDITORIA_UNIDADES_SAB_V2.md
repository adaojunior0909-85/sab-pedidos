# Auditoria das unidades das 20 variáveis do SAB (11/12/2026, ~19h20 de Brasília)

Feita só com leitura (nada no Earth Engine). Guardada aqui como fonte do registro de nomes e unidades do SAB_V2
(registro/SAB_V2_DECISOES.md, 11/12 ~19h30; registro/PADRAO_NOMES_SAB_V2.md, seção "Nomes das bandas do ativo").

## Veredito

Manter as unidades atuais do SAB_V1, que são as da FAO-56 e das estações brasileiras, e declarar em cada banda a unidade
canônica CF/CMIP6 com o fator de conversão. Todas as conversões para CF são exatas (soma ou multiplicação por constante),
menos uma: o vento, cuja diferença é de altura (2 m × 10 m), não de unidade.

Por quê:
1. As fontes de referência do SAB já vêm nessas unidades: INMET (convencional e automática), ANA, BR-DWGD e CHIRPS.
2. É a unidade da FAO-56 e da literatura agronômica e hidrológica brasileira, que é quem usa o dado.
3. As fontes em unidades SI (ERA5-Land, GLDAS, MERRA-2) já são convertidas na entrada; mudar a saída para CF
   acrescentaria uma segunda conversão e números como 2,3×10⁻⁵ kg m⁻² s⁻¹ para 2 mm por dia, fáceis de ler errado.
4. CF/CMIP6 continua atendido pelos metadados: quem quiser kg m⁻² s⁻¹ ou K converte com o fator declarado.

Grafia recomendada nos metadados (UDUNITS, aceita pela CF): `mm d-1`, `degC`, `%`, `m s-1`, `MJ m-2 d-1`, `kPa`, `m3 m-3`.

## Tabela

Fatores: 1 mm d⁻¹ = 1 kg m⁻² d⁻¹ = 1/86400 kg m⁻² s⁻¹; 1 MJ m⁻² d⁻¹ = 11,574 W m⁻²; K = °C + 273,15; 1 kPa = 1000 Pa.

| # | Variável (nome proposto) | Unidade em cada fonte | SAB_V1 | CMIP6/CF | FAO-56 e literatura BR | Recomendo | Observação |
|---|---|---|---|---|---|---|---|
| 1 | Precipitação (pr) | INMET A: mm por hora (soma no dia); INMET C: mm por dia; ANA: mm por dia (leitor do repositório); BR-DWGD: mm; CHIRPS: mm/d; ERA5-Land: m (×1000); GLDAS: kg m⁻² s⁻¹; GFS: kg m⁻² por passo; TerraClimate: mm por mês | mm d⁻¹ | kg m⁻² s⁻¹ (precipitation_flux) | mm d⁻¹ | **mm d⁻¹** | conversão CF exata (÷86400) |
| 2 | Precipitação menos escoamento superficial (pmqs, exportação) | derivada (P − Qs) | mm d⁻¹ | sem variável CMIP6 | mm d⁻¹ | **mm d⁻¹** | nome e unidade são do SAB |
| 3 | Escoamento superficial (mrros) | ERA5-Land: m (×1000); GLDAS Qs_acc: kg m⁻² | mm d⁻¹ | kg m⁻² s⁻¹ (surface_runoff_flux) | mm d⁻¹ | **mm d⁻¹** | exata |
| 4 | Escoamento subsuperficial (mrrob) | ERA5-Land: m (×1000); GLDAS Qsb_acc: kg m⁻² | mm d⁻¹ | kg m⁻² s⁻¹ (subsurface_runoff_flux) | mm d⁻¹ | **mm d⁻¹** | exata |
| 5 | Escoamento total (mrro, exportação) | ERA5-Land runoff_sum: m (×1000); TerraClimate ro: mm por mês | mm d⁻¹ | kg m⁻² s⁻¹ (runoff_flux) | mm d⁻¹ | **mm d⁻¹** | exata |
| 6 | Temperatura máxima do ar a 2 m (tasmax) | INMET A e C: °C; BR-DWGD: °C; ERA5-Land: K; MERRA-2 T2M: K; GFS: °C; TerraClimate: °C ×0,1 | °C | K (air_temperature, 2 m) | °C | **°C** | exata (+273,15) |
| 7 | Temperatura mínima do ar a 2 m (tasmin) | igual à máxima | °C | K | °C | **°C** | exata |
| 8 | Amplitude térmica diária (dtr, exportação) | derivada (máx − mín) | °C | sem variável CMIP6 nas tabelas day/Eday | °C | **°C** | numa diferença, °C e K são iguais |
| 9 | Temperatura do solo, camada superior (tsl) | ERA5-Land soil_temperature_level_1: K; GLDAS SoilTMP0_10cm: K | °C | K (soil_temperature) | °C | **°C** | exata; declarar a profundidade (ERA5-Land nível 1 = 0–7 cm) |
| 10 | Temperatura da superfície (ts) | ERA5-Land skin_temperature: K; GLDAS AvgSurfT: K | °C | K (surface_temperature) | °C | **°C** | exata |
| 11 | Umidade relativa do ar a 2 m (hurs) | INMET A e C: %; BR-DWGD: %; GFS: %; MERRA-2: só umidade específica (kg kg⁻¹, precisa de T e pressão para virar %) | % | % (relative_humidity) | % | **%** | mesma unidade em todos |
| 12 | Velocidade do vento a 2 m (u2) | INMET A: m s⁻¹ a 10 m (×0,748); INMET C: m s⁻¹; BR-DWGD: m s⁻¹ a 2 m; ERA5-Land, GFS: m s⁻¹ a 10 m; MERRA-2 U2M: m s⁻¹ a 2 m; TerraClimate: m s⁻¹ ×0,01 | m s⁻¹ (2 m) | m s⁻¹, mas sfcWind é a **10 m** | m s⁻¹ a 2 m | **m s⁻¹ a 2 m** | unidade igual; a altura não. Não chamar de sfcWind; declarar height = 2 m e a redução FAO-56 usada |
| 13 | Radiação solar global (rsds) | INMET A: kJ m⁻² por hora (soma ÷1000); INMET C: não mede (insolação em h, radiação por Angström); BR-DWGD: MJ m⁻² (d⁻¹); ERA5-Land: J m⁻² (÷10⁶); GLDAS, GFS: W m⁻²; TerraClimate: W m⁻² ×0,1 | MJ m⁻² d⁻¹ | W m⁻² (surface_downwelling_shortwave_flux_in_air) | MJ m⁻² d⁻¹ | **MJ m⁻² d⁻¹** | exata (×11,574 para W m⁻²); principal ponto de erro de quem mistura fontes |
| 14 | Déficit de pressão de vapor (vpd) | INMET: calculado da temperatura e da umidade relativa do ar; BR-DWGD: kPa (nome vpd no repositório); TerraClimate: kPa ×0,01 | kPa | sem variável CMIP6; CF canônica Pa | kPa | **kPa** | exata (×1000 para Pa); parte da literatura usa hPa (÷10 para kPa) |
| 15 | Evapotranspiração de referência (eto) | BR-DWGD: mm (d⁻¹); calculada pela FAO-56 nas estações | mm d⁻¹ | sem variável CMIP6 (evspsblpot é evaporação potencial, outro conceito) | mm d⁻¹ | **mm d⁻¹** | não chamar de evspsblpot |
| 16 | Evapotranspiração real (evspsbl) | ERA5-Land total_evaporation_sum: m de equivalente de água (×1000, sinal negativo = evaporação); GLDAS Evap: kg m⁻² s⁻¹; MOD16 ET: kg m⁻² por 8 dias ×0,1; TerraClimate aet: mm ×0,1; GLEAM: mm (repositório; manual não aberto) | mm d⁻¹ | kg m⁻² s⁻¹ (water_evapotranspiration_flux) | mm d⁻¹ | **mm d⁻¹, positiva** | conferir o sinal na entrada do ERA5-Land |
| 17 | Transpiração (tran) | ERA5-Land: m (×1000, sinal); no SAB_V1 vem da banda evaporation_from_bare_soil_sum, que tem os valores da transpiração (componentes trocados no catálogo; ver PADRAO_NOMES_SAB_V2); GLDAS Tveg: **W m⁻²** (fluxo de calor latente, ÷2,45 MJ kg⁻¹ para virar mm) | mm d⁻¹ | kg m⁻² s⁻¹ (transpiration_flux) | mm d⁻¹ | **mm d⁻¹** | a do GLDAS não é conversão direta: depende do calor latente |
| 18 | Déficit hídrico (def, exportação; antes cwd) | derivada (ETo − ETr ou balanço) | mm d⁻¹ | sem variável CMIP6 | mm (por dia ou acumulado) | **mm d⁻¹** | declarar se é diário ou acumulado |
| 19 | Umidade volumétrica do solo 0–5 cm (sm05) | SMAP L3 e L4: m³ m⁻³ (Volume fraction); ERA5-Land nível 1 (0–7 cm): m³ m⁻³; GLDAS 0–10 cm: kg m⁻² | m³ m⁻³ | mrsos: kg m⁻² na camada de 0–10 cm (mass_content_of_water_in_soil_layer) | m³ m⁻³ (ou %) | **m³ m⁻³** | o CMIP6 mede massa por área numa camada de 10 cm; θ × espessura em mm = kg m⁻². Conceito diferente, conversão exata só com a espessura declarada |
| 20 | Umidade volumétrica do solo 0–100 cm (sm100) | SMAP L4 rootzone (0–100 cm): m³ m⁻³; ERA5-Land por camadas: m³ m⁻³ | m³ m⁻³ | mrsol por camada ou mrso total: kg m⁻² | m³ m⁻³; na hidrologia, também mm de água na camada | **m³ m⁻³** | para mm: ×1000 (camada de 1 m) |

## Riscos de erro encontrados

1. Radiação: o INMET automático vem em kJ m⁻² por hora, o ERA5-Land em J m⁻² e o GLDAS em W m⁻²; três fatores diferentes
   para a mesma variável.
2. Vento: o "sfcWind" do CMIP6 e quase todas as reanálises são a 10 m; o SAB é a 2 m. A diferença é de altura.
3. Sinal: evaporação e transpiração do ERA5-Land vêm negativas (convenção do ECMWF).
4. Escala embutida: o BR-DWGD no Earth Engine vem compactado em inteiro (a precipitação usa ×0,00686666 + 225 no
   código do repositório); TerraClimate e MOD16 também têm fator. A unidade do documento só vale depois do fator.
5. Umidade do solo: kg m⁻² (CMIP6, GLDAS) e m³ m⁻³ (SMAP, ERA5-Land) não são intercambiáveis sem a espessura da camada.

## O que conferi e onde

- CMIP6: tabelas oficiais CMIP6_day.json e CMIP6_Eday.json (raw.githubusercontent.com, PCMDI cmip6-cmor-tables), com o
  standard_name CF de cada variável.
- Earth Engine: catálogo STAC oficial (storage.googleapis.com/earthengine-stac) para ERA5-Land diário e horário,
  TerraClimate, MOD16A2GF, GLDAS-2.1, MERRA-2, SMAP L3 e L4, GFS e CHIRPS.
- INMET automática: leitor do repositório (pesquisa/decisiva_d6.py), com as conversões aplicadas.
- INMET convencional (BDMEP): cabeçalho de um arquivo baixado (mm, h, mm, °C, %, m/s).
- BR-DWGD: texto do site oficial salvo no repositório (pesquisa/resultados_brdwgd/fontes/site_brdwgd_26-11-2026.txt):
  precipitação em mm, temperaturas máxima e mínima do ar em °C, radiação solar em MJ/m², umidade relativa do ar em %, vento a 2 m em m/s e ETo em mm. O vpd em kPa vem do código do repositório, não do site.

## O que não consegui abrir

- cfconventions.org (tabela de nomes padrão CF): bloqueado nesta sessão. Usei o standard_name que as tabelas CMIP6 trazem.
- Texto da FAO-56 (www.fao.org): bloqueado. As unidades FAO-56 acima vêm do código do repositório que a implementa.
- Site do GLEAM (www.gleam.eu): bloqueado. Unidade (mm) só pelo uso no repositório.
- ANA: unidade da série de precipitação só pelo leitor do repositório; telemetria (cota, vazão) não conferida.
- MERRA-2: só a coleção de variáveis de superfície (slv); a de fluxos não conferida.
