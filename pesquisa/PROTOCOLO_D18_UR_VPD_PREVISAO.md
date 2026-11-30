# Protocolo D18: umidade do ar e VPD na previsão, contra as estações

Fixado em 30/11/2026, **antes** de rodar. Complementa o D8 (que usa o dia ERA5 como referência) com verdade de chão.

## Dados
Estações automáticas do INMET de dezembro de 2026 em diante (o responsável baixa do portal em janeiro, como fez para
2025–2026; o bloqueio do site não é contornado), com as regras de leitura do D6.

## Medidas
UR média e VPD do dia: previsão (fotografias da rotina "acerto da previsão", por prazo) × estação, e o dia ERA5 que
substitui a previsão × estação, por região.

## Regra
A correção do D8 para UR e VPD só vale se, contra as estações, o erro médio absoluto da previsão corrigida não ficar
mais de 5% acima do da previsão atual em nenhuma região e prazo (veto). Sem os dados do INMET, o veto não se aplica e
isso é dito no resultado do D8.
