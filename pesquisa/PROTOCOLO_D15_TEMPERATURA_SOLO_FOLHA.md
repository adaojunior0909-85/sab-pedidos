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
