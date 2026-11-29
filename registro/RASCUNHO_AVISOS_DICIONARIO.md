# Rascunho: avisos novos do dicionário dos pedidos (29/11/2026)

Redigidos a partir da verdade de chão (D1, D5, D6, D6C, D6-H). **Ainda não aplicados**: o `sab_pedido.py` está embutido
sem mudança na K16 (`entrega/base_07/validacoes/K16_validacao_identidade_email.py`), no guia de envio
(`Guia_Envio_Email_SAB.html`) e o painel do Earth Engine tem o mesmo texto da radiação (testes `teste_k16.py` e
`teste_06_2026_11_5.py`). Aplicar numa versão coordenada da rotina (2026.11.29 ou seguinte): `sab_pedido.py` + K16 +
guia + painel, com os testes. Atualizar os números de 2026 se a V1.8 revista já estiver gravada.

## Precipitacao_mm

**Texto novo:**

> Volume total de chuva no periodo. A janela de acumulo de cada dia esta na coluna Janela_Chuva_UTC. VALIDACAO COM PLUVIOMETROS (29/11/2026): de 1961 a 2025 a chuva e a do BR-DWGD, interpolada de pluviometros; 1.279 pluviometros da ANA com serie estavel confirmam o BR-DWGD tambem em 2020-2024 (diferenca de -0,6%). Desde 2020, produtos de satelite e reanalise (CHIRPS, IMERG, PERSIANN, ERA5-Land, TerraClimate) ficam de 7% a 11% abaixo desses pluviometros: em comparacoes com essas bases a partir de 2020 o SAB sai mais chuvoso por esse motivo, nao por erro do SAB. Dias Provisorio_ERA5 de 2026 gravados pela V1.7: chuva abaixo dos pluviometros da ANA (cerca de -5% no Brasil, -16% no Nordeste e -12% no Centro-Oeste; 1.964 pluviometros, jan-ago/2026); a correcao esta em teste e, quando gravada, aparece em Versao_Algoritmo.

## Umidade_Relativa_Porc

**Texto novo:**

> Umidade relativa do ar. Nos dias provisorios, calculada das medias diarias de temperatura e ponto de orvalho do ERA5-Land e calibrada pelo BR-DWGD. VALIDACAO COM ESTACOES DO INMET (29/11/2026): o historico acompanha as estacoes automaticas tambem desde 2020 (sem degrau); bases de satelite e reanalise ficam 1 a 2 pontos mais secas desde 2020. Em 2026 (V1.7), cerca de 1,5 ponto abaixo das estacoes, dentro da tolerancia.

## Vento_ms

**Texto novo:**

> Velocidade media do vento a 2 metros de altura (convertida de 10 m pelo fator FAO-56). Dias Provisorio_ERA5 de 2026 gravados pela V1.7: no Nordeste, cerca de 23% acima das estacoes do INMET (correcao em teste).

## Radiacao_Solar_MJ_m2

**Texto novo:**

> Radiacao solar global incidente na superficie. Vazia nos dias em que o valor gravado fica abaixo de 3% da radiacao no topo da atmosfera, o que nao acontece de dia (ex.: 0); nesses dias a Evapotranspiracao_Potencial_mm e o Deficit_Hidrico_mm, calculados com essa radiacao, tambem saem vazios. Auditoria K26: cerca de 0,0001% dos pixel-dias de 1961 a 2025; em 2026, pixels do litoral em 04-20/03 e 23/09-08/10 (o ERA5-Land traz radiacao 0 nesses pontos) e alguns dias da previsao. Dias Provisorio_ERA5 de 2026 gravados pela V1.7: no Norte, cerca de 6% acima das estacoes do INMET (correcao em teste).

## Evapotranspiracao_Potencial_mm

**Texto novo:**

> Evapotranspiracao de Referencia FAO-56 Penman-Monteith (demanda da atmosfera). No historico vem do BR-DWGD; nos dias provisorios e na previsao e calculada com a meteorologia calibrada. Dias Provisorio_ERA5 de 2026 gravados pela V1.7: cerca de 5% a 9% acima da calculada com as estacoes do INMET no Norte e no Nordeste, por causa da radiacao e do vento (correcao em teste).

