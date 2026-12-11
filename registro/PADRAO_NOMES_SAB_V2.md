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
- **Não decide:** os nomes das bandas do ativo do SAB_V2, nem as definições que mudam entre períodos (lista no fim).
  Cada um desses itens precisa de decisão própria.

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
| 5 | Escoamento total | Q = Qs + Qsb | mm d⁻¹ | soma | — | só no painel | Escoamento_Total_mm (se entrar no CSV) |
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

1. Nomes das bandas do ativo do SAB_V2 (hoje pr_mm, chuva_efetiva, runoff_sup_mm, tfolha_C, et_potencial etc.).
2. Uma definição só de umidade relativa do ar para todos os períodos (hoje: média medida no BR-DWGD; calculada da
   temperatura e do ponto de orvalho médios no ERA5-Land; GFS na previsão).
3. Uma definição só de velocidade do vento (hoje: média escalar × 0,75 no BR-DWGD; módulo do vetor médio × 0,748 no
   ERA5-Land).
4. Temperaturas máxima e mínima do ar na previsão (hoje: média ± meia amplitude).
5. Equação da pressão de vapor de saturação: FAO-56 (17,27 e 237,3) em todo o SAB_V2, no lugar da de Alduchov e
   Eskridge (17,625 e 243,04) do motor; diferença de −0,04% a −0,23% em e° entre 10 e 40 °C.
6. Janela da precipitação do BR-DWGD: 12–12 UTC (entrega/JANELA_DA_PRECIPITACAO.md) ou 10–10 UTC nas automáticas
   (registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md); conferir na publicação original.
7. "Chuva" nos documentos antigos: ficam como registro do que foi feito; os novos usam só "precipitação".
8. Troca dos nomes na rotina de pedidos e no painel do SAB_V1, se e quando você quiser.

## Fontes

- FAO-56, cap. 1: https://www.fao.org/4/X0490E/x0490e04.htm
- FAO-56, cap. 3: https://www.fao.org/4/X0490E/x0490e07.htm
- WMO-No. 8, cap. 1: https://old.wmo.int/extranet/pages/prog/www/IMOP/publications/CIMO-Guide/Prelim_2018_ed/8_I_1_en_MR_tc.pdf
- Catálogo do ERA5-Land diário no Earth Engine: https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_DAILY_AGGR
