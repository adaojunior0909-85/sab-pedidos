# Teste de 496 bandas numa imagem da grade inteira (SAB_V2)

Rodado em 16/12/2026 12:24 UTC. Janeiro de 2026 lido do SAB_V1 (só leitura), 16 bandas guardadas x 31 dias, inteiro de 16 bits com a TABELA de `decodificacao_v2.py`. Grava só `SAB_SIM/TESTE_496_*`, apagado no fim. Plano B (B1 e B2, 248 bandas cada) só se a A for NÃO COUBE.

## Cota e grade

- Cota antes: 28.611 assets; 117,079 GB
- Grade lida de `SAB_V1/SAB_2026_01_01`: 452 x 391 pixels; affineTransform [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338]
- SAB_V1: os 31 dias de janeiro de 2026 existem, com as 16 bandas.

## Variante A: 16 variáveis x 31 dias = 496 bandas

- Variáveis: pr, mrros, mrrob, tasmax, tasmin, tsl, ts, hurs, u2, rsds, vpd, eto, evspsbl, tran, sm05, sm100
- Limpeza prévia de `TESTE_496_A`: não existia
- ERRO: RecursionError: maximum recursion depth exceeded
- Asset de teste: não existia.
- Classe: INCONCLUSIVO

## Resultado

- INCONCLUSIVO: a A não chegou a um resultado (tempo, cancelamento ou erro). Não decide nada; rodar de novo.

## Cota depois de apagar (a cota do Earth Engine pode demorar a refletir o apagar)

- Depois: 28.611 assets; 117,079 GB
- Diferença (depois − antes): +0 assets e +0,000 GB
