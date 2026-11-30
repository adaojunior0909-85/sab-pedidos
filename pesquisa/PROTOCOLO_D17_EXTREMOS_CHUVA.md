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
