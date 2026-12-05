## 05/12/2026 02:28 (Brasília): MODIS Terra e MOD16 pelo AppEEARS da NASA (3ª forma)

Pedido do responsável (03/12): "Faça o máximo de testes possíveis" e "Eu tenho já cadastro nesse site da nasa". Média por estado na projeção sinusoidal do MODIS (nativa), calculada pelo AppEEARS; os 12 meses da amostra de cada fonte. Diferença conhecida: o AppEEARS usa o estado inteiro, o Earth Engine só os pixels entregues pelo SAB. Detalhe por estado e mês: `APPEEARS.csv`.

- modis_terra_lst: 336 de 336 estado-mês com valor do AppEEARS
  - Earth Engine nativa: sem valor para comparar nesses meses
  - AppEEARS − grade do SAB: mediana +0.10 °C, mediana do |dif| 0.11 °C, maior |dif| 0.97 °C (324 estado-mês)
- modis_mod16_et: 336 de 336 estado-mês com valor do AppEEARS
  - Earth Engine nativa: sem valor para comparar nesses meses
  - AppEEARS − grade do SAB: mediana -0.12 %, mediana do |dif| 0.21 %, maior |dif| 3.37 % (270 estado-mês)

