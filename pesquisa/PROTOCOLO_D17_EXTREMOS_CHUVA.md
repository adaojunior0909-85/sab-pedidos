# Protocolo D17: extremos de chuva em 2026 e na previsão

Fixado em 30/11/2026, **antes** de rodar. Só leitura; o aprovado entra no pacote de 2026 (V1.8) e na previsão.

## Por quê
A correção da chuva de 2026 (V1.8 revista) foi aprovada pelo total (D5, D6, D6C). Os extremos (dias fortes) não foram
conferidos à parte, e são eles que importam para enxurrada, erosão e alagamento.

## Verdade de chão
Pluviômetros da ANA (mesma rede do D5, 2026 e 2021–2025) e estações automáticas do INMET (D6). Pares ponto × pixel.

## Medidas (por região e estação do ano)
p95 e p99 da chuva diária nos dias com chuva; nº de dias ≥ 30 e ≥ 50 mm por mês; maior chuva de 1 dia e de 3 dias no
mês (Rx1day, Rx3day). Sempre como no D5: 2026 contra 2021–2025 (o erro ponto × pixel se cancela).

## Métodos
- **X0:** V1.7 gravada; **X1:** V1.8 revista; **X2:** V1.8 revista + ajuste da cauda (mapeamento de quantis só acima
  do p90, calibrado nos pares 2021–2025, sem mudar o total do mês mais que 2%).

## Regra de decisão
Entra o método (X1 ou X2) que deixar Rx1day e p99 a no máximo ±10% da régua 2021–2025 em todas as regiões com ≥ 15
postos, sem tirar o total mensal da regra do D5. Se nenhum, fica o X1 (o total aprovado) e os extremos ganham aviso.
A previsão GFS segue o D8 (os extremos da previsão são relatados lá, por prazo).

## Emenda 1 (30/11/2026, antes de rodar): 1961–2026
Extremos são raros: 5 anos não bastam. O teste passa a usar **todos os anos com pluviômetro da ANA (1961–2026)**,
séries diárias (o mesmo serviço do D5; postos com ≥ 10 anos completos), em duas partes:
- **H, histórico (1961–2025):** extremos do SAB (BR-DWGD) × pluviômetros, por década e região, com o fator de redução
  por área (ponto × pixel de ~11 km) relatado à parte, estimado pelos próprios postos (média de vários postos dentro do
  mesmo pixel × o posto isolado); vai ao D10 e ao SAB_V2.
- **M, o método de 2026 de trás para frente (1981–2025):** a chuva do ERA5-Land calibrada como na V1.8 revista,
  calculada para 1981–2025, × pluviômetros; mais 2026. O ajuste da cauda (X2) é calibrado em 1981–2010 e testado em
  2011–2026. A regra da seção "Regra de decisão" vale em 2011–2026 (fora da amostra) e em cada década.

## Emenda 2 (30/11/2026, antes de olhar qualquer dado): definições da conta
Fixadas antes de abrir as séries (só o inventário foi visto: 20.847 postos de chuva no Brasil, 16.652 candidatos em
9.661 pixels).
- **Dia válido do posto:** valor presente e status 1 (real). Os status 2 (estimado), 3 (duvidoso) e 4 (acumulado de
  vários dias) ficam de fora, porque achatam ou inflam os extremos. Relato de sensibilidade: com status 1 e 2.
- **Mês completo:** todos os dias válidos. **Posto entra** se tiver ≥ 120 meses completos (10 anos) em 1961–2026.
- **Pareamento:** só meses completos do posto; no pixel, os mesmos dias (mês sem algum dia no pixel sai).
- **Medidas por mês (posto e pixel, cada um nos próprios valores):** total, Rx1day, Rx3day (maior soma de 3 dias
  seguidos dentro do mês), nº de dias ≥ 30 e ≥ 50 mm. **p95 e p99:** dos dias com chuva (≥ 1 mm), juntando todos os
  pares do grupo (região × estação × período).
- **Grupos:** região (pela UF do posto), estação (DJF, MAM, JJA, SON), décadas 1961–70 … 2011–20, 2021–25 e 2026.
- **Régua:** a razão pixel ÷ posto do SAB histórico (BR-DWGD) nos mesmos meses; para 2026, a de 2021–2025 (como no D5).
  Um método X passa numa célula se |(X ÷ posto) ÷ (BR ÷ posto) − 1| ≤ 10% no Rx1day médio e no p99.
- **X0 e X1 de 1981–2025 (parte M):** X0 = mín(ERA5 × fator da média; máx(ERA5; 1,5 × maior dia do BR-DWGD no pixel e
  mês)), como a V1.7; X1 = X0 × razão da V1.8 revista (região e mês; 1 no Norte e no Sudeste). Conferência: em 2026,
  o X0 calculado tem de reproduzir a chuva gravada pela V1.7 (mediana do |erro| ≤ 0,1 mm/dia); se não, o relato diz.
- **X2:** mapeamento de quantis dos dias com chuva acima do p90 do X1, por região × estação, levando os quantis do X1 aos
  do BR-DWGD nos mesmos pixels e dias (níveis 90, 91, …, 99, 99,5, 99,9; linear entre eles; acima do 99,9 mantém a
  razão do 99,9), calibrado em 1981–2010. Só é elegível se mudar o total médio mensal em no máximo ±2% em cada região
  em 2011–2025.
- **Decisão (seção "Regra de decisão"):** em 2011–2025 (fora da amostra do X2), em todas as regiões com ≥ 15 postos e em
  cada estação, e em cada década de 1981–2025; e em 2026 pela régua 2021–2025. Passando os dois, fica o X1 (mais
  simples) se ele passar; senão o X2; senão o X1 com aviso.
- **Parte H (só relato, vai ao D10 e ao SAB_V2):** BR ÷ posto do Rx1day, Rx3day, p95, p99 e dias ≥ 50 mm por década e
  região; **fator de redução por área:** nos pixels com ≥ 2 postos válidos nos mesmos meses, Rx1day da média dos postos ÷
  média dos Rx1day de cada posto (por região) — o quanto um pixel de ~11 km "deveria" ficar abaixo do posto isolado.

## Emenda 3 (30/11/2026, antes de olhar qualquer dado): o X2 sem degrau no p90
Escrito como na emenda 2, o mapeamento leva o p90 do X1 direto ao p90 do BR-DWGD: os dias logo abaixo do p90 ficam
iguais e os logo acima saltam (e a ordem dos valores pode se inverter). Passa a ser feito pela **razão**: X2 = X1 × r(X1),
com r = 1 até o p90 do X1, r = q_BR(L) ÷ q_X1(L) nos níveis 91, …, 99, 99,5 e 99,9, linear (em mm) entre eles e
constante acima do 99,9. Contínuo no p90; o resto da emenda 2 fica igual.
