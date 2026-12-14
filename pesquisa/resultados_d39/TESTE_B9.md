# Teste B9 (escolha 16A): 16 bits com escala no SAB_SIM

Rodado em 14/12/2026 16:57 UTC. 3 dia(s) do SAB_V1 (2026_01_01 a 2026_01_03), 8 variáveis, grade inteira 394 x 394, numa imagem de 24 bandas. Leitura do SAB_V1 só leitura; grava só `SAB_SIM/TESTE_B9_*`, apagado no fim. Float32 de controle: não.

## Cota

- antes: 28.603 assets; 117,049 GB
- limpeza prévia de `TESTE_B9_16BITS`: não existia
- limpeza prévia de `TESTE_B9_FLOAT32`: não existia

## Variante 16BITS

- Exportação: COMPLETED
- cota com o asset presente (16BITS): 28.604 assets; 117,051 GB
- Bandas gravadas: 24 de 24; grade 394 x 393
- sizeBytes: 2.607.912 bytes = 0,0026 GB (cru: 7.432.416 bytes; razão 0,351)
- Pixels válidos (soma das bandas): 1.699.128; sizeBytes por pixel válido: 1,535 bytes
- Maior erro de ida e volta por variável: eto 0.005000, hurs 0.005000, pr 0.010000, rsds 0.005000, tasmax 0.005000, tasmin 0.005000, u2 0.005000, vpd 0.000500
- Pixels cortados pelo clamp: 0; máscara igual à da origem: NÃO
- Veredito: NÃO PASSOU: grade (394, 393) em vez de 394 x 394; máscara diferente da origem
- Asset de teste: apagado e conferido.

## Cota depois de apagar (a cota do Earth Engine pode demorar a refletir o apagar)

- depois: 28.603 assets; 117,049 GB
- diferença (depois − antes): +0 assets e +0,000 GB
