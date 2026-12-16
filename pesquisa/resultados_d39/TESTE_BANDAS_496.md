# Teste de 496 bandas numa imagem da grade inteira (SAB_V2)

Rodado em 16/12/2026 14:55 UTC. Janeiro de 2026 lido do SAB_V1 (só leitura), 16 bandas guardadas x 31 dias, inteiro de 16 bits com a TABELA de `decodificacao_v2.py`. Grava só `SAB_SIM/TESTE_496_*`, apagado no fim. Plano B (B1 e B2, 248 bandas cada) só se a A for NÃO COUBE.

## Cota e grade

- Cota antes: 28.611 assets; 117,079 GB
- Grade lida de `SAB_V1/SAB_2026_01_01`: 452 x 391 pixels; affineTransform [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338]
- SAB_V1: os 31 dias de janeiro de 2026 existem, com as 16 bandas.

## Variante A: 16 variáveis x 31 dias = 496 bandas

- Variáveis: pr, mrros, mrrob, tasmax, tasmin, tsl, ts, hurs, u2, rsds, vpd, eto, evspsbl, tran, sm05, sm100
- Limpeza prévia de `TESTE_496_A`: não existia
- Exportação: COMPLETED
- Cota com o asset presente: 28.612 assets; 117,136 GB
- Bandas gravadas: 496 de 496; grade 452 x 391 (lida da origem: 452 x 391)
- sizeBytes: 57.005.100 bytes = 0,0570 GB (cru em 16 bits: 175.318.144 bytes; razão 0,325)
- Pixels válidos (soma das bandas): 35.107.221
- Maior erro de ida e volta por variável (limite: meia escala com folga de 1%): eto 0.005000 (limite 0.005050), evspsbl 0.000500 (limite 0.000505), hurs 0.005000 (limite 0.005050), mrrob 0.010000 (limite 0.010100), mrros 0.010000 (limite 0.010100), pr 0.010000 (limite 0.010100), rsds 0.005000 (limite 0.005050), sm05 0.000050 (limite 0.000051), sm100 0.000050 (limite 0.000051), tasmax 0.005000 (limite 0.005050), tasmin 0.005000 (limite 0.005050), tran 0.000500 (limite 0.000505), ts 0.005000 (limite 0.005050), tsl 0.005000 (limite 0.005050), u2 0.005000 (limite 0.005050), vpd 0.000500 (limite 0.000505)
- Pixels cortados pelo clamp: 0; máscara igual à da origem: sim
- Veredito: PASSOU
- Asset de teste: apagado e conferido.
- Classe: COUBE

## Resultado

- COUBE: 496 bandas numa imagem da grade inteira, gravadas e lidas de volta dentro de todos os limites.

## Cota depois de apagar (a cota do Earth Engine pode demorar a refletir o apagar)

- Depois: 28.611 assets; 117,079 GB
- Diferença (depois − antes): +0 assets e +0,000 GB
