# Teste B9 (escolha 16A): 16 bits com escala no SAB_SIM

Rodado em 14/12/2026 18:23 UTC. 3 dia(s) do SAB_V1 (2026_01_01 a 2026_01_03), 8 variáveis, grade inteira lida da origem (exportação e medições nela), numa imagem de 24 bandas. Leitura do SAB_V1 só leitura; grava só `SAB_SIM/TESTE_B9_*`, apagado no fim. Float32 de controle: não.

## Cota

- antes: 28.603 assets; 117,049 GB
- grade lida de `SAB_V1/SAB_2026_01_01`: 452 x 391 pixels; affineTransform [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338]; borda [oeste, sul, leste, norte] [-74.0, -33.79940176010132, -28.800689697265625, 5.300001621246338]
- limpeza prévia de `TESTE_B9_16BITS`: não existia
- limpeza prévia de `TESTE_B9_FLOAT32`: não existia

## Variante 16BITS

- Exportação: COMPLETED
- cota com o asset presente (16BITS): 28.604 assets; 117,051 GB
- Bandas gravadas: 24 de 24; grade 453 x 391
- sizeBytes: 2.621.813 bytes = 0,0026 GB (cru: 8.501.904 bytes; razão 0,308)
- Pixels válidos (soma das bandas): 1.699.152; sizeBytes por pixel válido: 1,543 bytes
- Maior erro de ida e volta por variável: eto 0.005000, hurs 0.005000, pr 0.010000, rsds 0.005000, tasmax 0.005000, tasmin 0.005000, u2 0.005000, vpd 0.000500
- Pixels cortados pelo clamp: 0; máscara igual à da origem: sim
- Grade da origem: dimensões {'width': 452, 'height': 391}; affineTransform [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338]
- Grade da gravada: dimensões {'width': 453, 'height': 391}; affineTransform [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338]
- Máscara: 0 banda(s) com soma de pixels válidos diferente pela parte inteira (origem → gravada)
- Soma de máscara de todas as bandas (origem → gravada, diferença): eto_20260101 70798.5 → 70798.5 (+0); eto_20260102 70798.5 → 70798.5 (+0); eto_20260103 70798.5 → 70798.5 (+0); hurs_20260101 70798.5 → 70798.5 (+0); hurs_20260102 70798.5 → 70798.5 (+0); hurs_20260103 70798.5 → 70798.5 (+0); pr_20260101 70798.5 → 70798.5 (+0); pr_20260102 70798.5 → 70798.5 (+0); pr_20260103 70798.5 → 70798.5 (+0); rsds_20260101 70798.5 → 70798.5 (+0); rsds_20260102 70798.5 → 70798.5 (+0); rsds_20260103 70798.5 → 70798.5 (+0); tasmax_20260101 70798.5 → 70798.5 (+0); tasmax_20260102 70798.5 → 70798.5 (+0); tasmax_20260103 70798.5 → 70798.5 (+0); tasmin_20260101 70798.5 → 70798.5 (+0); tasmin_20260102 70798.5 → 70798.5 (+0); tasmin_20260103 70798.5 → 70798.5 (+0); u2_20260101 70798.5 → 70798.5 (+0); u2_20260102 70798.5 → 70798.5 (+0); u2_20260103 70798.5 → 70798.5 (+0); vpd_20260101 70798.5 → 70798.5 (+0); vpd_20260102 70798.5 → 70798.5 (+0); vpd_20260103 70798.5 → 70798.5 (+0)
- Pixels válidos na borda oeste (1ª banda): origem 1.07843 → gravada 1.07843
- Pixels válidos na borda leste (1ª banda): origem 0 → gravada 0
- Pixels válidos na borda norte (1ª banda): origem 1.05882 → gravada 1.05882
- Pixels válidos na borda sul (1ª banda): origem 0.392157 → gravada 0.392157
- Veredito: NÃO PASSOU: grade gravada 453 x 391 [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338] diferente da lida da origem 452 x 391 [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338]
- Asset de teste: apagado e conferido.

## Cota depois de apagar (a cota do Earth Engine pode demorar a refletir o apagar)

- depois: 28.603 assets; 117,049 GB
- diferença (depois − antes): +0 assets e +0,000 GB
