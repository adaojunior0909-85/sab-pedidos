# Padrão de nomes técnicos e unidades das variáveis do SAB_V2

Registrado em 11/12/2026, ~11h15 (Brasília). Autorização do responsável (11/12, 11h13): "Pode registrar o padrão",
em resposta à pergunta "Os nomes técnicos da auditoria podem virar o padrão do SAB_V2?".

Origem: auditoria de nomes técnicos, unidades e definições de 11/12/2026, feita sobre o commit cc3f86c deste
repositório e o sab-motor (V1.7b no ramo main, V1.8 no ramo claude/tender-maxwell-6ka6dt). A auditoria tem as
18 divergências com arquivo e linha (documento fora do repositório, no Claude Docs da conversa de 11/12).

## O que este registro decide e o que não decide

- **Decide:** o nome técnico, o símbolo, a unidade diária, a agregação mensal, a altura ou a camada e o nome da coluna
  de cada uma das 20 variáveis do SAB_V2 (tabela abaixo). Vale para as colunas do CSV e do .xlsx, o dicionário, os
  rótulos do painel e os documentos novos do SAB_V2.
- **Não muda o SAB_V1:** as entregas atuais seguem com os nomes de hoje. Trocar os nomes na rotina de pedidos e no
  painel é outra ação, com o seu próprio "pode".
- **Não decide:** as definições que mudam entre períodos (lista no fim). Cada uma precisa de decisão própria.
- **Nomes das bandas do ativo:** decididos depois, em 11/12/2026 ~19h30 (seção "Nomes das bandas do ativo", no fim;
  pendência 1 resolvida).

## Regras do padrão

1. Nome técnico em português. Nunca "chuva": sempre "precipitação". Nenhum termo em inglês (runoff, skin, VPD).
2. Unidades com símbolos SI e com a base de tempo: °C, %, m s⁻¹, MJ m⁻² d⁻¹, kPa, mm d⁻¹, m³ m⁻³ (WMO-No. 8, §1.5.3;
   FAO-56, cap. 1 e 3).
3. A camada ou a altura entra no nome quando faz parte da definição.
4. O nome da coluna é ASCII, sem acento, com a unidade no fim, como hoje.
5. O dicionário traz, em cada linha, a unidade diária e a do arquivo mensal (soma ou média das diárias).
6. Umidade do solo é sempre umidade volumétrica, θ, em m³ m⁻³ (volume de água sobre volume de solo). Umidade relativa
   é só do ar.

## Tabela das 20 variáveis

| Nº | Nome técnico | Símbolo | Unidade (dia) | No mensal | Altura ou camada | Coluna no SAB_V1 | Coluna no SAB_V2 |
|---|---|---|---|---|---|---|---|
| 1 | Precipitação | P | mm d⁻¹ | soma (mm mês⁻¹) | superfície | Precipitacao_mm | Precipitacao_mm |
| 2 | Precipitação não escoada (P − Qs), índice | P − Qs | mm d⁻¹ | soma | superfície | Precipitacao_Efetiva_mm | Precipitacao_Nao_Escoada_mm |
| 3 | Escoamento superficial | Qs | mm d⁻¹ | soma | superfície | Runoff_Superficial_mm | Escoamento_Superficial_mm |
| 4 | Escoamento subsuperficial | Qsb | mm d⁻¹ | soma | perfil do solo | Runoff_Subsuperficial_mm | Escoamento_Subsuperficial_mm |
| 5 | Escoamento total | Q = Qs + Qsb | mm d⁻¹ | soma | — | só no painel | Escoamento_Total_mm (entra no CSV do V2: nº 547, 28/12/2026) |
| 6 | Temperatura máxima do ar | Tmax | °C | média das máximas diárias | 2 m | Temperatura_Maxima_C | Temperatura_Maxima_Ar_C |
| 7 | Temperatura mínima do ar | Tmin | °C | média das mínimas diárias | 2 m | Temperatura_Minima_C | Temperatura_Minima_Ar_C |
| 8 | Amplitude térmica diária do ar | Tmax − Tmin | °C | média | 2 m | Amplitude_Termica_C | Amplitude_Termica_Diaria_C |
| 9 | Temperatura do solo | Ts | °C | média | 0–7 cm | Temperatura_Solo_C | Temperatura_Solo_0_7cm_C |
| 10 | Temperatura da superfície (radiativa) | Tsup | °C | média | superfície | Temperatura_Folha_C | Temperatura_Superficie_C |
| 11 | Umidade relativa do ar | UR | % | média | 2 m | Umidade_Relativa_Porc | Umidade_Relativa_Ar_pct |
| 12 | Velocidade do vento | u₂ | m s⁻¹ | média | 2 m | Vento_ms | Velocidade_Vento_2m_m_s |
| 13 | Radiação solar global (irradiação diária) | Rs | MJ m⁻² d⁻¹ | média das diárias | superfície | Radiacao_Solar_MJ_m2 | Radiacao_Solar_Global_MJ_m2_d |
| 14 | Déficit de pressão de vapor do ar | DPV | kPa | média | 2 m | Deficit_Pressao_Vapor_kPa | Deficit_Pressao_Vapor_kPa |
| 15 | Evapotranspiração de referência (FAO-56 Penman-Monteith) | ETo | mm d⁻¹ | soma | grama de referência | Evapotranspiracao_Potencial_mm | Evapotranspiracao_Referencia_mm |
| 16 | Evapotranspiração real | ETr | mm d⁻¹ | soma | — | Evapotranspiracao_Real_mm | Evapotranspiracao_Real_mm |
| 17 | Transpiração da vegetação | T | mm d⁻¹ | soma | — | Transpiracao_Planta_mm | Transpiracao_Vegetacao_mm |
| 18 | Déficit de evapotranspiração (ETo − ETr) | DEF | mm d⁻¹ | soma | — | Deficit_Hidrico_mm | Deficit_Hidrico_mm |
| 19 | Umidade volumétrica do solo | θ | m³ m⁻³ | média | 0–5 cm | Umidade_Volumetrica_Solo_0_5cm_m3_m3 | Umidade_Volumetrica_Solo_0_5cm_m3_m3 |
| 20 | Umidade volumétrica do solo | θ | m³ m⁻³ | média | 0–100 cm | Umidade_Volumetrica_Solo_0_100cm_m3_m3 | Umidade_Volumetrica_Solo_0_100cm_m3_m3 |

## Textos que acompanham o padrão no dicionário do SAB_V2

- **Precipitação:** altura de lâmina acumulada no dia, em mm; nunca "volume".
- **Precipitação não escoada:** índice não validado, P − Qs com mínimo zero. Não é a precipitação efetiva da FAO nem
  a água que infiltrou.
- **Escoamento subsuperficial:** no ERA5-Land, a água que drena por baixo da superfície.
- **Temperatura da superfície:** temperatura teórica que fecha o balanço de energia da superfície (variável `skin_temperature` do
  ERA5-Land). Não é medida da folha.
- **Transpiração da vegetação:** vem da banda evaporation_from_bare_soil_sum do ERA5-Land, que, pelo catálogo do Earth
  Engine, tem os valores da transpiração da vegetação (três componentes da evapotranspiração estão trocados). Não é a
  evapotranspiração da cultura (ETc).
- **Evapotranspiração de referência:** ETo FAO-56 Penman-Monteith; a FAO-56 desaconselha o termo "potencial".
- **Déficit de evapotranspiração:** ETo − ETr, no sentido do balanço de Thornthwaite e Mather; não mede estresse da planta.
- **Déficit de pressão de vapor do ar:** e°médio − ea (FAO-56, eq. 12 e 19), média diária, em kPa.
- **Umidade volumétrica do solo de 0–5 cm:** no SAB_V1, camada 1 do ERA5-Land (0–7 cm) ajustada à média mensal do
  SMAP L4 de 0–5 cm.
- **Umidade volumétrica do solo de 0–100 cm:** no SAB_V1, média das camadas 1, 2 e 3 do ERA5-Land ponderada pela
  espessura (7, 21 e 72 cm), ajustada ao SMAP L4 da zona radicular. Não é "a zona radicular completa".
- **Latitude e longitude:** graus decimais, WGS 84.

## Pendências fora deste padrão (cada uma precisa de decisão própria)

1. ~~Nomes das bandas do ativo do SAB_V2 (hoje pr_mm, chuva_efetiva, runoff_sup_mm, tfolha_C, et_potencial etc.).~~
   **Resolvida em 11/12/2026 ~19h30** ("Pode registrar"): seção "Nomes das bandas do ativo", abaixo.
2. Uma definição só de umidade relativa do ar para todos os períodos (hoje: média medida no BR-DWGD; calculada da
   temperatura e do ponto de orvalho médios no ERA5-Land; GFS na previsão).
   **Resolvida em 15/12/2026, para a grade do D39** (escolha 6-1 do responsável, ~10h56 de Brasília, sem apagar texto; `registro/SAB_V2_DECISOES.md`, topo): a definição escolhida em 12/12/2026 02h34 (item 16 da Recomendação auditada, `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` l.58): média diária como cada rede mede: convencional, a média diária do BDMEP (leituras de horário fixo); automática, média das 24 horas de 0–24 UTC; diferença entre redes declarada e testada na homogeneidade; decisão própria, fora da emenda 3 (`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.229-231, "a definição de UR e de vento da grade"). Não gravada no protocolo do D39. Sem decisão: o item 16 não trata da umidade relativa do ar calculada no ERA5-Land nem da do GFS na previsão, citadas acima.
3. Uma definição só de velocidade do vento (hoje: média escalar × 0,75 no BR-DWGD; módulo do vetor médio × 0,748 no
   ERA5-Land).
   **Resolvida em 15/12/2026, para a grade do D39** (escolha 7-1 do responsável, ~10h56 de Brasília, sem apagar texto; `registro/SAB_V2_DECISOES.md`, topo): a definição escolhida em 12/12/2026 02h34 (item 17 da Recomendação auditada, `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` l.59): média escalar da velocidade medida, levada a 2 m pela eq. 47 da FAO-56 (0,748 a 10 m, tabela 2.9, conferido); altura do metadado de cada estação; sujeita à conferência com estações (`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.108); decisão própria, fora da emenda 3 (`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.229-231, "a definição de UR e de vento da grade"). Não gravada no protocolo do D39. Nas duplicatas, a comparação é da velocidade medida, antes da conversão (escolha DA6-1 de 15/12). Sem decisão: o item 17 não trata do módulo do vetor médio × 0,748 do ERA5-Land, citado acima.
4. Temperaturas máxima e mínima do ar na previsão (hoje: média ± meia amplitude).
5. Equação da pressão de vapor de saturação: FAO-56 (17,27 e 237,3) em todo o SAB_V2, no lugar da de Alduchov e
   Eskridge (17,625 e 243,04) do motor; diferença de −0,04% a −0,23% em e° entre 10 e 40 °C.
   **Resolvida em 21/12/2026** (decisão do responsável de 15:22:28 UTC, 12h22 de Brasília, item (b); `registro/SAB_V2_DECISOES.md`, topo; sem apagar texto): a FAO-56 (17,27 e 237,3) em todo o SAB_V2, na grade própria, nos pontos em que o BR-DWGD fica de reserva e na gravação de 2026. O SAB_V1 segue com a equação do motor.
6. Janela da precipitação do BR-DWGD: 12–12 UTC (entrega/JANELA_DA_PRECIPITACAO.md) ou 10–10 UTC nas automáticas
   (registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md); conferir na publicação original.
7. "Chuva" nos documentos antigos: ficam como registro do que foi feito; os novos usam só "precipitação".
8. Troca dos nomes na rotina de pedidos e no painel do SAB_V1, se e quando você quiser.

## Fontes

- FAO-56, cap. 1: https://www.fao.org/4/X0490E/x0490e04.htm
- FAO-56, cap. 3: https://www.fao.org/4/X0490E/x0490e07.htm
- WMO-No. 8, cap. 1: https://old.wmo.int/extranet/pages/prog/www/IMOP/publications/CIMO-Guide/Prelim_2018_ed/8_I_1_en_MR_tc.pdf
- Catálogo do ERA5-Land diário no Earth Engine: https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_DAILY_AGGR

## Nomes das bandas do ativo (decidido em 11/12/2026, ~19h30 de Brasília)

Palavras do responsável (11/12, conversa): "Isso mesmo, para o v2 vamos modificar o nome conforme já acertamos e colocar
alguma coisa para conseguirmos identificar data mês e ano neh"; "Para reduzir o tamanho temos que abreviar e depois na
descrição dos dados e informações identificar de forma mais precisa"; "Temos que usar nomes padrão de climatologia conforme
a literatura"; "Sobre as unidades o que seria o mais correto, pois depende de como está nas bases de dados certo, pode
auditar?". Autorização: "Pode registrar" (11/12, 19h26), em resposta a "Posso registrar nas decisões do V2 os nomes e
essas unidades?".

**Forma do nome.** Uma imagem por mês, `SAB_V2_AAAA_MM`; cada banda `<nome curto>_AAAAMMDD` (16 bandas guardadas × até
31 dias = até 496 bandas por imagem). Plano B, se o limite de bandas por imagem não permitir: uma imagem por dia,
`SAB_V2_AAAA_MM_DD`, com bandas `<nome curto>`. O nome curto é código; o nome técnico em português, a unidade e a
definição ficam nas propriedades da banda e no dicionário (as colunas do CSV e do .xlsx seguem a tabela das 20 variáveis
acima). O tamanho em GB quase não depende do nome da banda (~7 KB de nomes por imagem mensal contra ~120 MB de dados).

**Nota de 16/12/2026 (decisão do responsável de ~05h35, sem apagar o texto acima):** se 496 bandas não couberem numa imagem da grade inteira, o plano B da imagem mensal passa a ser duas imagens por mês, de até 248 bandas cada (as 8 variáveis da grade e as 8 do ERA5-Land calibrado, até 31 dias), com bandas `<nome curto>_AAAAMMDD`; a imagem diária `SAB_V2_AAAA_MM_DD` continua só para os dias sem fonte definitiva (decisão de 16/12 ~05h06, topo do `registro/SAB_V2_DECISOES.md`). Ficam com "pode" próprio: o nome das duas imagens e o teste de 496 e de 248 bandas na grade inteira no SAB_SIM. Nada roda nem grava. **Nota de 16/12/2026 (decisão do responsável de ~07h26, commit 43159bc; nota pelo "pode" de ~07h57, sem apagar o texto acima):** as bandas das imagens diárias `SAB_V2_AAAA_MM_DD` se chamam `<nome curto>_AAAAMMDD`, com a data do próprio dia, e não `<nome curto>`, como a l.112 diz para o plano B; é o nome que o contrato de 14/12, item 2, e a função de decodificação (`pesquisa/sab_v2/decodificacao_v2.py` l.56 e l.98) aceitam. Posta no fim desta linha para não mudar a numeração das seguintes.

**Unidades.** As da tabela das 20 variáveis (FAO-56 e estações brasileiras). Em cada banda, nas propriedades: `units`
(grafia UDUNITS: `mm d-1`, `degC`, `%`, `m s-1`, `MJ m-2 d-1`, `kPa`, `m3 m-3`), o `standard_name` CF quando existir, a
unidade canônica CF/CMIP6 e o fator de conversão. Quando o formato for inteiro com escala (B9, decide-se na rodada
única), a unidade vale depois de aplicar o fator de escala. Fonte das unidades de cada base: `registro/AUDITORIA_UNIDADES_SAB_V2.md`.

**Nomes curtos.** 12 tirados das tabelas oficiais do CMIP6 (cmip6-cmor-tables, day e Eday, conferidas em 11/12) e 8
propostos, sem nome no CMIP6. "Só na exportação" = calculada na entrega, não guardada como banda.

| Nº | Variável | Nome curto | Origem | standard_name CF | Unidade no SAB_V2 | Unidade CF/CMIP6 | Conversão |
|---|---|---|---|---|---|---|---|
| 1 | Precipitação | pr | CMIP6 day | precipitation_flux | mm d-1 | kg m-2 s-1 | ÷ 86400 |
| 2 | Precipitação não escoada (P − Qs) | pmqs | proposto; só na exportação | — | mm d-1 | — | — |
| 3 | Escoamento superficial | mrros | CMIP6 Eday | surface_runoff_flux | mm d-1 | kg m-2 s-1 | ÷ 86400 |
| 4 | Escoamento subsuperficial | mrrob | CMIP6 Eday | subsurface_runoff_flux | mm d-1 | kg m-2 s-1 | ÷ 86400 |
| 5 | Escoamento total | mrro | CMIP6 day; só na exportação | runoff_flux | mm d-1 | kg m-2 s-1 | ÷ 86400 |
| 6 | Temperatura máxima do ar (2 m) | tasmax | CMIP6 day | air_temperature | degC | K | + 273,15 |
| 7 | Temperatura mínima do ar (2 m) | tasmin | CMIP6 day | air_temperature | degC | K | + 273,15 |
| 8 | Amplitude térmica diária do ar | dtr | proposto; só na exportação | — | degC | — | — (diferença: °C = K) |
| 9 | Temperatura do solo (0–7 cm) | tsl | CMIP6 Eday | soil_temperature | degC | K | + 273,15; declarar a camada |
| 10 | Temperatura da superfície | ts | CMIP6 Eday | surface_temperature | degC | K | + 273,15 |
| 11 | Umidade relativa do ar (2 m) | hurs | CMIP6 day | relative_humidity | % | % | igual |
| 12 | Velocidade do vento (2 m) | u2 | proposto (sfcWind do CMIP6 é a 10 m) | — | m s-1 | m s-1 | igual; altura 2 m, não 10 m |
| 13 | Radiação solar global | rsds | CMIP6 day | surface_downwelling_shortwave_flux_in_air | MJ m-2 d-1 | W m-2 | × 11,574 |
| 14 | Déficit de pressão de vapor do ar | vpd | proposto | — (a conferir) | kPa | Pa | × 1000 |
| 15 | Evapotranspiração de referência | eto | proposto (não é evspsblpot) | — | mm d-1 | — | — |
| 16 | Evapotranspiração real | evspsbl | CMIP6 Eday | water_evapotranspiration_flux | mm d-1 (positiva) | kg m-2 s-1 | ÷ 86400 |
| 17 | Transpiração da vegetação | tran | CMIP6 Eday | transpiration_flux | mm d-1 | kg m-2 s-1 | ÷ 86400 |
| 18 | Déficit de evapotranspiração (ETo − ETr) | def | TerraClimate (nome `def`; a fórmula pet − aet vem de Stephenson 1998 e Tercek 2021, que a abreviam "CWD"); no SAB, def = max(ETo − ETr, 0) (`sab_pedido.py`, que já exporta `def`); declarar nos metadados; só na exportação; conferido 11/12 (`cwd` descartado: no ETCCDI, CWD é o número máximo de dias úmidos seguidos) | — (sem nome CF) | mm d-1 | — | — |
| 19 | Umidade volumétrica do solo 0–5 cm | sm05 | proposto; conferido 11/12: sem nome curto no CMIP6 (mrsos é massa em 0–10 cm); `sm` como no ESA CCI; camada no nome | volume_fraction_of_condensed_water_in_soil (camada 0–0,05 m nos metadados) | m3 m-3 | 1 (CF); `mrsos` do CMIP6: kg m-2 | = (m3 m-3 = 1); para `mrsos`: θ × espessura da camada em mm |
| 20 | Umidade volumétrica do solo 0–100 cm | sm100 | proposto; conferido 11/12: sem nome curto no CMIP6 (mrsol é massa por camada); `sm` como no ESA CCI; camada no nome | volume_fraction_of_condensed_water_in_soil (camada 0–1 m nos metadados) | m3 m-3 | 1 (CF); `mrsol` do CMIP6: kg m-2 | = (m3 m-3 = 1); para `mrsol`: θ × 1000 (camada de 1 m) |

Não conferido: a tabela de nomes padrão CF (cfconventions.org), o texto da FAO-56 e o site do GLEAM, bloqueados nesta
sessão; os `standard_name` acima vêm das tabelas do CMIP6. Nada muda no SAB_V1.

**Nomes 18 a 20 conferidos na literatura (11/12/2026 ~20h30; "Pode os três", 11/12 20h22, item 1).** Fontes lidas:
- CMIP6 `mrsos`: "The mass of water in all phases in the upper 10cm of the soil layer", kg m-2,
  `mass_content_of_water_in_soil_layer` (cmip6dr.ceda.ac.uk, var 40c091a0-1dc9-db6d-6d59-01528c375ab3). `mrsol`: "in each
  soil layer, the mass of water in all phases, including ice", kg m-2 (var 591389b8-9e49-11e5-803c-0d0b866b59f3). O CMIP6
  não tem nome curto para umidade volumétrica.
- CF: `volume_fraction_of_condensed_water_in_soil` (fração de volume, adimensional; água líquida e gelo), cfeditor.ceda.ac.uk,
  termhistory/686.
- ESA CCI Soil Moisture: variável `sm`, "Volumetric Soil Moisture", m3 m-3 (esa-cci-sm.readthedocs.io, varnames). O SMAP L4
  usa `sm_surface` (0–5 cm) e `sm_rootzone` (0–100 cm), como já lido no código (`entrega/extras/simular_K26.py`, linha 298).
- ETCCDI: "CWD. Maximum length of wet spell, maximum number of consecutive days with RR ≥ 1mm"
  (etccdi.pacificclimate.org/list_27_indices.shtml). O D37 usa índices do ETCCDI (emenda 4).
- Déficit hídrico climático = PET − AET: Stephenson (1998), J. Biogeography 25:855–870; Tercek et al. (2021), PLOS ONE,
  doi 10.1371/journal.pone.0256586. TerraClimate no Earth Engine: banda `def` ("Climate water deficit", mm), com `pet` =
  ETo ASCE Penman-Monteith. O hindcast do SAB já chama essa variável de `def` (`registro/CONTINUAR_AQUI.md`).
- Cuidado com `def`: é palavra reservada do Python; como nome de banda funciona, mas no xarray só se lê por `ds['def']`.
