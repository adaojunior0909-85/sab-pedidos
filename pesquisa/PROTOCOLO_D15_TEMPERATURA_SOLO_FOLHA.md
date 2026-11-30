# Protocolo D15: temperatura do solo e da folha (nível de 2026 e previsão)

Fixado em 30/11/2026, **antes** de rodar. Só leitura; o aprovado entra na V1.8 e no SAB_V2.

## Por quê
- Vêm do ERA5-Land (camada 1 do solo e temperatura de pele) e **ficam vazias nos dias de previsão** (o GFS não tem).
- Em 2026 ficaram abaixo da régua do GLDAS-2.1 (2022–2024) no Norte e no Centro-Oeste (parte B do teste das 16).
- Contra o MODIS LST (Aqua, 2016–2021): r = 0,80 nas duas; o nível do MODIS (13h30 e 01h30) não é o da média diária,
  então o nível não é comparável diretamente.

## Etapa A: nível de 2026
Diferença 2026 − régua 2022–2024 contra o GLDAS-2.1 e contra o MODIS LST (mesmo horário de passagem, comparado por
anomalia), por região. Se as duas apontarem a mesma direção com |Δ| ≥ 0,5 °C (IC de um lado), o ajuste aditivo por região
e mês é proposto e conferido por validação cruzada (metade dos pixels calibra, metade confere; aprovado se |Δ| ≤ 0,5).

## Etapa B: previsão (preencher os dias GFS)
- **P0:** vazio (atual). **P1, persistência** do último dia ERA5. **P2, regressão** treinada nos dias ERA5 de 2021–2025:
  temperatura do solo e da folha a partir de Tmax, Tmin, radiação, umidade do solo 0–5 cm e a do dia anterior (por pixel
  e mês do calendário). **P3:** P2 com as entradas da previsão GFS corrigida (D8).
- Teste como no D8: contra o dia ERA5 que substitui o dia previsto, por prazo (1, 2–5, 6–10, 11–15 dias).
- **Regra:** entra o de menor erro médio absoluto que ganhe da persistência em pelo menos 10% nos prazos 1–5, e que não
  fique pior que a persistência em nenhum prazo; senão a previsão continua vazia nessas duas variáveis.

## Emenda 1 (30/11/2026, antes de rodar): todo o período do satélite
O nível e o ritmo são conferidos contra o MODIS LST em **todo o período do Aqua (07/2002–2025)** e do Terra
(2000–2025, relato), não só 2016–2021; a previsão (Etapa B) é treinada em todos os dias ERA5 de 1981–2025 e testada
fora da amostra (2016–2025 e 2026).

## Emenda 2 (30/11/2026, antes de rodar): detalhes da extração e do teste
- **Pixels:** os 2.000 do D9-B (`pesquisa/resultados_d9b/pontos.json`, sorteio fixado), todos os dias.
- **SAB:** tsolo, tfolha, Tmax, Tmin, radiação e umidade 0–5 cm gravadas, 1981–2026 (em 2026 só os dias ERA5).
- **MODIS LST** (MYD11A1 Aqua 07/2002–2025; MOD11A1 Terra 2000–2025, relato): média dos pixels de 1 km dentro do
  pixel de 0,1°, só com qualidade boa (bits 0–1 do QC = 00) e com ≥ 50% do pixel coberto; dia e noite.
- **GLDAS-2.1** (3 horas, média do dia): temperatura da superfície e do solo 0–10 cm, 2020–2026 (régua 2022–2024).
- **Etapa A:** Δ = (2026 − média 2022–2024) do SAB − o mesmo da referência, por região e mês, nos mesmos dias; IC 90%
  por reamostragem dos pixels (1.000 vezes, semente 20261130). A direção vale se as duas referências (GLDAS e MODIS dia +
  noite em média) tiverem o mesmo sinal com |Δ| ≥ 0,5 °C e o IC não cruzar zero.
- **Etapa B, duas fases:** (1) agora, teste "previsão perfeita": em 2016–2025, a partir de cada dia ERA5, cada método
  prevê os 15 dias seguintes usando as entradas ERA5 verdadeiras (o P2 usa a própria previsão do dia anterior, em
  cadeia), comparado com o valor ERA5 por prazo; P2 treinado em 1981–2015 (mínimos quadrados por pixel e mês). Se nem
  assim o P2 ganhar da persistência pela regra, ele cai já. (2) A regra da Etapa B vale no teste com as entradas da
  previsão GFS (fotografias da rotina de previsão), quando houver ≥ 30 dias de fotografias conferidas.
