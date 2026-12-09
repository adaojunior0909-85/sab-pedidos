# D37 U1–U4: umidade volumétrica do solo em todas as células do Brasil (09/12/2026 09:30, Brasília)

Regras: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emendas 2, 4 e 5). Só leitura. 7841 células de 3×3 pixels (~33 km, a escala do SMAP), média da área de cada fonte na grade do SAB. Dias: 01/04/2015 a 30/11/2026. SAB_V2 = U0b (viés por região e mês ajustado nos pontos de 2024–2025; aqui medido em anos que o ajuste não viu). IC 95% por blocos de 2°, Holm entre os estratos. Meta do SMAP: ubRMSE ≤ 0.04 m³/m³.

## U2: 0–5 cm × SMAP L3, 2015–2023

**Recomendação (regra fixada; principal |viés|): não aprovada (o Brasil não melhora no |viés| (unidade): neutro).**

Células com ubRMSE ≤ 0.04 m³/m³: atual 11%, SAB_V2 17% (de 7836).

**Colocação tripla** (erro de cada fonte nas anomalias, m³/m³, mediana por estrato; nenhuma é tratada como verdade):

| Estrato | Células | SMAP L3 | GLDAS 2.1 | SAB atual | SAB_V2 |
|---|---|---|---|---|---|
| Brasil | 7835 | 0.0382 | 0.0238 | 0.0168 | 0.0161 |
| Norte | 3484 | 0.0544 | 0.0207 | 0.0213 | 0.0182 |
| Nordeste | 1401 | 0.0317 | 0.0270 | 0.0142 | 0.0142 |
| Centro-Oeste | 1487 | 0.0331 | 0.0246 | 0.0155 | 0.0155 |
| Sudeste | 908 | 0.0322 | 0.0288 | 0.0111 | 0.0113 |
| Sul | 555 | 0.0401 | 0.0212 | 0.0176 | 0.0188 |
| semiárido | 766 | 0.0314 | 0.0277 | 0.0141 | 0.0142 |
| subúmido seco | 496 | 0.0347 | 0.0268 | 0.0128 | 0.0128 |
| subúmido úmido | 2547 | 0.0309 | 0.0258 | 0.0143 | 0.0144 |
| úmido | 3343 | 0.0533 | 0.0213 | 0.0211 | 0.0192 |
| muito úmido | 683 | 0.0547 | 0.0160 | 0.0179 | 0.0142 |

### Quadro do D35 (por célula; atual → SAB_V2)

| Estrato | Valor | n (blocos de 2°) | Métrica | Atual | SAB_V2 | Diferença (IC 95% por blocos) | p (Holm) | Situação | Muda com (emenda 12) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 7836 (215) | |viés| (unidade) | 0.0582 | 0.0524 | -0.0058 (-0.0107 a -0.0009) | 0.140 | neutro | bloco 1°, BH |
| Brasil | Brasil | 7836 (215) | ubRMSE | 0.0594 | 0.0558 | -0.0036 (-0.0051 a -0.0020) | 0.011 | melhora | estável |
| Brasil | Brasil | 7835 (215) | r | 0.6802 | 0.6767 | -0.0036 (-0.0212 a +0.0151) | 1.000 | neutro | estável |
| Brasil | Brasil | 7836 (215) | RMSE | 0.0928 | 0.0881 | -0.0047 (-0.0093 a +0.0000) | 0.312 | neutro | bloco 1° |
| Brasil | Brasil | 7836 (215) | r das anomalias | 0.5367 | 0.5327 | -0.0039 (-0.0078 a +0.0004) | 0.525 | neutro | estável |
| região | Norte | 3484 (107) | |viés| (unidade) | 0.0949 | 0.0730 | -0.0219 (-0.0335 a -0.0116) | 0.011 | melhora | bloco 4° |
| região | Norte | 3484 (107) | ubRMSE | 0.0764 | 0.0730 | -0.0034 (-0.0061 a -0.0012) | 0.011 | melhora | bloco 4° |
| região | Norte | 3483 (107) | r | 0.4983 | 0.3993 | -0.0991 (-0.1274 a -0.0752) | 0.011 | veto | estável |
| região | Norte | 3484 (107) | RMSE | 0.1291 | 0.1088 | -0.0202 (-0.0288 a -0.0133) | 0.011 | melhora | estável |
| região | Norte | 3484 (107) | r das anomalias | 0.2585 | 0.2378 | -0.0207 (-0.0283 a -0.0089) | 0.011 | veto | margem × 2 |
| região | Nordeste | 1401 (47) | |viés| (unidade) | 0.0263 | 0.0289 | +0.0026 (+0.0004 a +0.0048) | 0.140 | neutro | margem × 0,5 |
| região | Nordeste | 1401 (47) | ubRMSE | 0.0427 | 0.0416 | -0.0011 (-0.0018 a -0.0001) | 0.215 | neutro | bloco 1° |
| região | Nordeste | 1401 (47) | r | 0.7848 | 0.7982 | +0.0135 (+0.0032 a +0.0216) | 0.105 | neutro | bloco 1°, BH |
| região | Nordeste | 1401 (47) | RMSE | 0.0518 | 0.0526 | +0.0008 (-0.0004 a +0.0017) | 0.771 | neutro | estável |
| região | Nordeste | 1401 (47) | r das anomalias | 0.6764 | 0.6771 | +0.0007 (-0.0014 a +0.0022) | 1.000 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | |viés| (unidade) | 0.0563 | 0.0580 | +0.0017 (-0.0029 a +0.0065) | 0.864 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | ubRMSE | 0.0550 | 0.0482 | -0.0068 (-0.0093 a -0.0035) | 0.011 | melhora | estável |
| região | Centro-Oeste | 1487 (47) | r | 0.7129 | 0.7309 | +0.0180 (-0.0052 a +0.0468) | 0.645 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | RMSE | 0.0843 | 0.0844 | +0.0002 (-0.0031 a +0.0044) | 1.000 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | r das anomalias | 0.6075 | 0.6044 | -0.0031 (-0.0063 a +0.0015) | 0.590 | neutro | estável |
| região | Sudeste | 908 (31) | |viés| (unidade) | 0.0366 | 0.0376 | +0.0011 (-0.0024 a +0.0039) | 0.864 | neutro | estável |
| região | Sudeste | 908 (31) | ubRMSE | 0.0486 | 0.0415 | -0.0071 (-0.0096 a -0.0046) | 0.011 | melhora | estável |
| região | Sudeste | 908 (31) | r | 0.6485 | 0.7337 | +0.0851 (+0.0306 a +0.1241) | 0.018 | melhora | estável |
| região | Sudeste | 908 (31) | RMSE | 0.0624 | 0.0578 | -0.0046 (-0.0080 a -0.0022) | 0.016 | melhora | bloco 4° |
| região | Sudeste | 908 (31) | r das anomalias | 0.7172 | 0.7145 | -0.0027 (-0.0072 a +0.0003) | 0.525 | neutro | estável |
| região | Sul | 556 (23) | |viés| (unidade) | 0.0510 | 0.0494 | -0.0016 (-0.0060 a +0.0009) | 0.825 | neutro | estável |
| região | Sul | 556 (23) | ubRMSE | 0.0579 | 0.0580 | +0.0001 (-0.0023 a +0.0026) | 1.000 | neutro | estável |
| região | Sul | 556 (23) | r | 0.7452 | 0.7445 | -0.0007 (-0.0431 a +0.0274) | 1.000 | neutro | estável |
| região | Sul | 556 (23) | RMSE | 0.0857 | 0.0822 | -0.0035 (-0.0070 a +0.0001) | 0.312 | neutro | estável |
| região | Sul | 556 (23) | r das anomalias | 0.7381 | 0.7246 | -0.0135 (-0.0195 a -0.0100) | 0.011 | neutro | margem × 0,5 |
| clima | semiárido | 766 (32) | |viés| (unidade) | 0.0234 | 0.0254 | +0.0019 (-0.0011 a +0.0050) | 0.825 | neutro | estável |
| clima | semiárido | 766 (32) | ubRMSE | 0.0409 | 0.0407 | -0.0002 (-0.0011 a +0.0007) | 1.000 | neutro | estável |
| clima | semiárido | 766 (32) | r | 0.7821 | 0.7853 | +0.0032 (-0.0084 a +0.0126) | 1.000 | neutro | estável |
| clima | semiárido | 766 (32) | RMSE | 0.0489 | 0.0501 | +0.0011 (-0.0002 a +0.0020) | 0.352 | neutro | estável |
| clima | semiárido | 766 (32) | r das anomalias | 0.7249 | 0.7256 | +0.0007 (-0.0017 a +0.0013) | 1.000 | neutro | estável |
| clima | subúmido seco | 496 (42) | |viés| (unidade) | 0.0325 | 0.0364 | +0.0039 (-0.0027 a +0.0062) | 0.825 | neutro | margem × 0,5 |
| clima | subúmido seco | 496 (42) | ubRMSE | 0.0458 | 0.0442 | -0.0016 (-0.0049 a -0.0001) | 0.215 | neutro | bloco 1° |
| clima | subúmido seco | 496 (42) | r | 0.7739 | 0.7852 | +0.0112 (-0.0054 a +0.0382) | 0.700 | neutro | estável |
| clima | subúmido seco | 496 (42) | RMSE | 0.0584 | 0.0579 | -0.0005 (-0.0025 a +0.0021) | 1.000 | neutro | estável |
| clima | subúmido seco | 496 (42) | r das anomalias | 0.7052 | 0.7030 | -0.0022 (-0.0060 a +0.0031) | 1.000 | neutro | estável |
| clima | subúmido úmido | 2547 (105) | |viés| (unidade) | 0.0412 | 0.0513 | +0.0101 (+0.0041 a +0.0168) | 0.016 | veto | bloco 4° |
| clima | subúmido úmido | 2547 (105) | ubRMSE | 0.0484 | 0.0437 | -0.0047 (-0.0063 a -0.0030) | 0.011 | melhora | estável |
| clima | subúmido úmido | 2547 (105) | r | 0.7317 | 0.7504 | +0.0187 (+0.0041 a +0.0357) | 0.132 | neutro | bloco 1°, BH |
| clima | subúmido úmido | 2547 (105) | RMSE | 0.0665 | 0.0722 | +0.0057 (+0.0009 a +0.0124) | 0.105 | aviso | bloco 1°, BH, margem × 2 |
| clima | subúmido úmido | 2547 (105) | r das anomalias | 0.6517 | 0.6470 | -0.0047 (-0.0073 a -0.0019) | 0.016 | neutro | estável |
| clima | úmido | 3344 (128) | |viés| (unidade) | 0.0908 | 0.0650 | -0.0258 (-0.0335 a -0.0180) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | ubRMSE | 0.0771 | 0.0720 | -0.0051 (-0.0077 a -0.0030) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | r | 0.5230 | 0.4789 | -0.0441 (-0.0712 a -0.0194) | 0.018 | veto | bloco 4° |
| clima | úmido | 3344 (128) | RMSE | 0.1269 | 0.1038 | -0.0231 (-0.0289 a -0.0170) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | r das anomalias | 0.2768 | 0.2723 | -0.0045 (-0.0142 a +0.0032) | 1.000 | neutro | estável |
| clima | muito úmido | 683 (50) | |viés| (unidade) | 0.0987 | 0.0641 | -0.0346 (-0.0500 a -0.0217) | 0.011 | melhora | estável |
| clima | muito úmido | 683 (50) | ubRMSE | 0.0720 | 0.0733 | +0.0013 (-0.0024 a +0.0036) | 1.000 | neutro | estável |
| clima | muito úmido | 682 (50) | r | 0.4791 | 0.3326 | -0.1470 (-0.2087 a -0.1079) | 0.011 | veto | estável |
| clima | muito úmido | 683 (50) | RMSE | 0.1274 | 0.1022 | -0.0252 (-0.0366 a -0.0163) | 0.011 | melhora | estável |
| clima | muito úmido | 683 (50) | r das anomalias | 0.2743 | 0.2289 | -0.0455 (-0.0673 a -0.0326) | 0.011 | veto | estável |

## U1: 0–5 cm × SMAP L3, 2026

**Recomendação (regra fixada; principal |viés|): volta ao atual onde há veto: Norte (r das anomalias), Norte (r), Sul (r das anomalias), muito úmido (r das anomalias), muito úmido (r), subúmido úmido (|viés| (unidade)), úmido (r).**

Células com ubRMSE ≤ 0.04 m³/m³: atual 19%, SAB_V2 30% (de 7836).

**Colocação tripla** (erro de cada fonte nas anomalias, m³/m³, mediana por estrato; nenhuma é tratada como verdade):

| Estrato | Células | SMAP L3 | GLDAS 2.1 | SAB atual | SAB_V2 |
|---|---|---|---|---|---|
| Brasil | 7835 | 0.0327 | 0.0214 | 0.0157 | 0.0147 |
| Norte | 3484 | 0.0512 | 0.0215 | 0.0191 | 0.0155 |
| Nordeste | 1401 | 0.0271 | 0.0210 | 0.0132 | 0.0132 |
| Centro-Oeste | 1487 | 0.0281 | 0.0252 | 0.0140 | 0.0138 |
| Sudeste | 908 | 0.0252 | 0.0190 | 0.0133 | 0.0131 |
| Sul | 555 | 0.0332 | 0.0186 | 0.0167 | 0.0179 |
| semiárido | 766 | 0.0276 | 0.0218 | 0.0131 | 0.0132 |
| subúmido seco | 496 | 0.0282 | 0.0202 | 0.0121 | 0.0123 |
| subúmido úmido | 2547 | 0.0257 | 0.0214 | 0.0134 | 0.0133 |
| úmido | 3343 | 0.0483 | 0.0228 | 0.0195 | 0.0174 |
| muito úmido | 683 | 0.0538 | 0.0172 | 0.0158 | 0.0121 |

### Quadro do D35 (por célula; atual → SAB_V2)

| Estrato | Valor | n (blocos de 2°) | Métrica | Atual | SAB_V2 | Diferença (IC 95% por blocos) | p (Holm) | Situação | Muda com (emenda 12) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 7836 (215) | |viés| (unidade) | 0.0567 | 0.0489 | -0.0078 (-0.0128 a -0.0028) | 0.016 | melhora | bloco 4° |
| Brasil | Brasil | 7836 (215) | ubRMSE | 0.0571 | 0.0527 | -0.0044 (-0.0062 a -0.0030) | 0.011 | melhora | estável |
| Brasil | Brasil | 7809 (215) | r | 0.6897 | 0.7056 | +0.0145 (-0.0024 a +0.0361) | 0.087 | neutro | bloco 1° |
| Brasil | Brasil | 7836 (215) | RMSE | 0.0909 | 0.0837 | -0.0072 (-0.0119 a -0.0020) | 0.036 | melhora | bloco 4° |
| Brasil | Brasil | 7836 (215) | r das anomalias | 0.4807 | 0.4767 | -0.0040 (-0.0093 a +0.0043) | 1.000 | neutro | estável |
| região | Norte | 3484 (107) | |viés| (unidade) | 0.0866 | 0.0633 | -0.0233 (-0.0326 a -0.0110) | 0.016 | melhora | bloco 4° |
| região | Norte | 3484 (107) | ubRMSE | 0.0752 | 0.0711 | -0.0040 (-0.0069 a -0.0017) | 0.011 | melhora | bloco 4° |
| região | Norte | 3457 (107) | r | 0.5837 | 0.4913 | -0.0962 (-0.1183 a -0.0790) | 0.011 | veto | estável |
| região | Norte | 3484 (107) | RMSE | 0.1239 | 0.1032 | -0.0206 (-0.0276 a -0.0130) | 0.011 | melhora | estável |
| região | Norte | 3484 (107) | r das anomalias | 0.1948 | 0.1689 | -0.0259 (-0.0409 a -0.0173) | 0.011 | veto | margem × 2 |
| região | Nordeste | 1401 (47) | |viés| (unidade) | 0.0274 | 0.0274 | +0.0000 (-0.0020 a +0.0016) | 1.000 | neutro | estável |
| região | Nordeste | 1401 (47) | ubRMSE | 0.0400 | 0.0382 | -0.0018 (-0.0025 a -0.0008) | 0.011 | melhora | bloco 4° |
| região | Nordeste | 1401 (47) | r | 0.7907 | 0.8141 | +0.0234 (+0.0146 a +0.0297) | 0.011 | melhora | estável |
| região | Nordeste | 1401 (47) | RMSE | 0.0509 | 0.0498 | -0.0011 (-0.0023 a -0.0001) | 0.144 | neutro | BH |
| região | Nordeste | 1401 (47) | r das anomalias | 0.6283 | 0.6301 | +0.0018 (-0.0026 a +0.0032) | 1.000 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | |viés| (unidade) | 0.0538 | 0.0548 | +0.0010 (-0.0025 a +0.0071) | 1.000 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | ubRMSE | 0.0517 | 0.0452 | -0.0065 (-0.0093 a -0.0043) | 0.011 | melhora | estável |
| região | Centro-Oeste | 1487 (47) | r | 0.6763 | 0.7330 | +0.0567 (+0.0366 a +0.0794) | 0.011 | melhora | estável |
| região | Centro-Oeste | 1487 (47) | RMSE | 0.0787 | 0.0769 | -0.0019 (-0.0054 a +0.0015) | 0.502 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | r das anomalias | 0.5599 | 0.5735 | +0.0137 (+0.0042 a +0.0223) | 0.018 | melhora | bloco 4° |
| região | Sudeste | 908 (31) | |viés| (unidade) | 0.0389 | 0.0398 | +0.0010 (-0.0028 a +0.0039) | 1.000 | neutro | estável |
| região | Sudeste | 908 (31) | ubRMSE | 0.0480 | 0.0360 | -0.0119 (-0.0144 a -0.0086) | 0.011 | melhora | estável |
| região | Sudeste | 908 (31) | r | 0.5876 | 0.7615 | +0.1739 (+0.1035 a +0.2296) | 0.011 | melhora | estável |
| região | Sudeste | 908 (31) | RMSE | 0.0652 | 0.0549 | -0.0103 (-0.0133 a -0.0058) | 0.011 | melhora | estável |
| região | Sudeste | 908 (31) | r das anomalias | 0.7026 | 0.7019 | -0.0007 (-0.0062 a +0.0049) | 1.000 | neutro | estável |
| região | Sul | 556 (23) | |viés| (unidade) | 0.0547 | 0.0524 | -0.0023 (-0.0043 a +0.0008) | 1.000 | neutro | estável |
| região | Sul | 556 (23) | ubRMSE | 0.0568 | 0.0575 | +0.0007 (-0.0036 a +0.0040) | 1.000 | neutro | estável |
| região | Sul | 556 (23) | r | 0.8041 | 0.7726 | -0.0315 (-0.0634 a -0.0028) | 0.052 | aviso | bloco 1°, BH, margem × 2 |
| região | Sul | 556 (23) | RMSE | 0.0887 | 0.0837 | -0.0050 (-0.0070 a +0.0004) | 0.240 | neutro | bloco 1° |
| região | Sul | 556 (23) | r das anomalias | 0.6956 | 0.6726 | -0.0230 (-0.0293 a -0.0192) | 0.011 | veto | margem × 2 |
| clima | semiárido | 766 (32) | |viés| (unidade) | 0.0268 | 0.0253 | -0.0016 (-0.0037 a +0.0012) | 1.000 | neutro | estável |
| clima | semiárido | 766 (32) | ubRMSE | 0.0393 | 0.0370 | -0.0024 (-0.0036 a -0.0013) | 0.011 | melhora | estável |
| clima | semiárido | 766 (32) | r | 0.7891 | 0.8131 | +0.0240 (+0.0120 a +0.0330) | 0.011 | melhora | bloco 4° |
| clima | semiárido | 766 (32) | RMSE | 0.0498 | 0.0480 | -0.0018 (-0.0033 a -0.0005) | 0.035 | melhora | estável |
| clima | semiárido | 766 (32) | r das anomalias | 0.6693 | 0.6674 | -0.0019 (-0.0057 a +0.0014) | 1.000 | neutro | estável |
| clima | subúmido seco | 496 (42) | |viés| (unidade) | 0.0327 | 0.0340 | +0.0013 (-0.0053 a +0.0048) | 1.000 | neutro | estável |
| clima | subúmido seco | 496 (42) | ubRMSE | 0.0436 | 0.0396 | -0.0040 (-0.0072 a -0.0018) | 0.011 | melhora | estável |
| clima | subúmido seco | 496 (42) | r | 0.7605 | 0.8015 | +0.0411 (+0.0239 a +0.0526) | 0.011 | melhora | estável |
| clima | subúmido seco | 496 (42) | RMSE | 0.0579 | 0.0555 | -0.0024 (-0.0060 a -0.0004) | 0.075 | neutro | bloco 1°, BH |
| clima | subúmido seco | 496 (42) | r das anomalias | 0.6413 | 0.6379 | -0.0034 (-0.0080 a +0.0044) | 1.000 | neutro | estável |
| clima | subúmido úmido | 2547 (105) | |viés| (unidade) | 0.0404 | 0.0506 | +0.0102 (+0.0032 a +0.0183) | 0.011 | veto | bloco 4° |
| clima | subúmido úmido | 2547 (105) | ubRMSE | 0.0461 | 0.0391 | -0.0070 (-0.0089 a -0.0054) | 0.011 | melhora | estável |
| clima | subúmido úmido | 2547 (105) | r | 0.7085 | 0.7620 | +0.0535 (+0.0343 a +0.0799) | 0.011 | melhora | estável |
| clima | subúmido úmido | 2547 (105) | RMSE | 0.0654 | 0.0682 | +0.0028 (-0.0018 a +0.0106) | 0.502 | neutro | margem × 0,5 |
| clima | subúmido úmido | 2547 (105) | r das anomalias | 0.6247 | 0.6306 | +0.0059 (+0.0011 a +0.0110) | 0.077 | neutro | bloco 1°, BH |
| clima | úmido | 3344 (128) | |viés| (unidade) | 0.0850 | 0.0612 | -0.0238 (-0.0312 a -0.0160) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | ubRMSE | 0.0751 | 0.0698 | -0.0052 (-0.0080 a -0.0028) | 0.011 | melhora | estável |
| clima | úmido | 3343 (128) | r | 0.6067 | 0.5520 | -0.0547 (-0.0794 a -0.0277) | 0.011 | veto | estável |
| clima | úmido | 3344 (128) | RMSE | 0.1228 | 0.1016 | -0.0212 (-0.0266 a -0.0155) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | r das anomalias | 0.2429 | 0.2309 | -0.0120 (-0.0243 a -0.0022) | 0.138 | neutro | margem × 0,5 |
| clima | muito úmido | 683 (50) | |viés| (unidade) | 0.0877 | 0.0461 | -0.0416 (-0.0523 a -0.0304) | 0.011 | melhora | estável |
| clima | muito úmido | 683 (50) | ubRMSE | 0.0722 | 0.0725 | +0.0003 (-0.0031 a +0.0024) | 1.000 | neutro | estável |
| clima | muito úmido | 657 (50) | r | 0.5081 | 0.4120 | -0.1117 (-0.1778 a -0.0550) | 0.011 | veto | estável |
| clima | muito úmido | 683 (50) | RMSE | 0.1214 | 0.0915 | -0.0299 (-0.0407 a -0.0208) | 0.011 | melhora | estável |
| clima | muito úmido | 683 (50) | r das anomalias | 0.1902 | 0.1421 | -0.0481 (-0.0781 a -0.0154) | 0.040 | veto | estável |

## U2b: 0–5 cm × SMAP L3, 2024–2025 (anos do ajuste, só leitura)

**Recomendação (regra fixada; principal |viés|): volta ao atual onde há veto: Norte (r das anomalias), Norte (r), muito úmido (r das anomalias), muito úmido (r), subúmido úmido (|viés| (unidade)).**

Células com ubRMSE ≤ 0.04 m³/m³: atual 18%, SAB_V2 26% (de 7836).

**Colocação tripla** (erro de cada fonte nas anomalias, m³/m³, mediana por estrato; nenhuma é tratada como verdade):

| Estrato | Células | SMAP L3 | GLDAS 2.1 | SAB atual | SAB_V2 |
|---|---|---|---|---|---|
| Brasil | 7835 | 0.0349 | 0.0212 | 0.0185 | 0.0172 |
| Norte | 3484 | 0.0543 | 0.0176 | 0.0216 | 0.0180 |
| Nordeste | 1401 | 0.0275 | 0.0230 | 0.0154 | 0.0153 |
| Centro-Oeste | 1487 | 0.0273 | 0.0216 | 0.0175 | 0.0170 |
| Sudeste | 908 | 0.0268 | 0.0252 | 0.0143 | 0.0149 |
| Sul | 555 | 0.0349 | 0.0249 | 0.0202 | 0.0205 |
| semiárido | 766 | 0.0265 | 0.0239 | 0.0154 | 0.0154 |
| subúmido seco | 496 | 0.0319 | 0.0215 | 0.0141 | 0.0142 |
| subúmido úmido | 2547 | 0.0252 | 0.0227 | 0.0160 | 0.0161 |
| úmido | 3343 | 0.0524 | 0.0197 | 0.0215 | 0.0190 |
| muito úmido | 683 | 0.0555 | 0.0114 | 0.0213 | 0.0169 |

### Quadro do D35 (por célula; atual → SAB_V2)

| Estrato | Valor | n (blocos de 2°) | Métrica | Atual | SAB_V2 | Diferença (IC 95% por blocos) | p (Holm) | Situação | Muda com (emenda 12) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | Brasil | 7836 (215) | |viés| (unidade) | 0.0568 | 0.0478 | -0.0090 (-0.0140 a -0.0041) | 0.011 | melhora | bloco 4° |
| Brasil | Brasil | 7836 (215) | ubRMSE | 0.0594 | 0.0551 | -0.0042 (-0.0059 a -0.0028) | 0.011 | melhora | estável |
| Brasil | Brasil | 7835 (215) | r | 0.6869 | 0.7054 | +0.0184 (-0.0041 a +0.0351) | 0.264 | neutro | bloco 1° |
| Brasil | Brasil | 7836 (215) | RMSE | 0.0897 | 0.0849 | -0.0048 (-0.0096 a -0.0013) | 0.066 | neutro | bloco 1°, BH |
| Brasil | Brasil | 7836 (215) | r das anomalias | 0.5309 | 0.5210 | -0.0099 (-0.0142 a -0.0026) | 0.011 | neutro | estável |
| região | Norte | 3484 (107) | |viés| (unidade) | 0.0898 | 0.0619 | -0.0280 (-0.0385 a -0.0159) | 0.011 | melhora | estável |
| região | Norte | 3484 (107) | ubRMSE | 0.0776 | 0.0749 | -0.0028 (-0.0052 a -0.0010) | 0.030 | melhora | bloco 4° |
| região | Norte | 3483 (107) | r | 0.5619 | 0.4741 | -0.0878 (-0.1082 a -0.0700) | 0.011 | veto | estável |
| região | Norte | 3484 (107) | RMSE | 0.1262 | 0.1033 | -0.0228 (-0.0310 a -0.0147) | 0.011 | melhora | estável |
| região | Norte | 3484 (107) | r das anomalias | 0.2900 | 0.2663 | -0.0238 (-0.0334 a -0.0116) | 0.011 | veto | margem × 2 |
| região | Nordeste | 1401 (47) | |viés| (unidade) | 0.0267 | 0.0270 | +0.0004 (-0.0015 a +0.0022) | 1.000 | neutro | estável |
| região | Nordeste | 1401 (47) | ubRMSE | 0.0399 | 0.0387 | -0.0013 (-0.0022 a -0.0002) | 0.064 | neutro | bloco 1°, BH |
| região | Nordeste | 1401 (47) | r | 0.8033 | 0.8201 | +0.0168 (+0.0069 a +0.0265) | 0.016 | melhora | bloco 4° |
| região | Nordeste | 1401 (47) | RMSE | 0.0503 | 0.0493 | -0.0009 (-0.0022 a +0.0005) | 0.748 | neutro | estável |
| região | Nordeste | 1401 (47) | r das anomalias | 0.6810 | 0.6831 | +0.0021 (+0.0005 a +0.0048) | 0.060 | neutro | BH |
| região | Centro-Oeste | 1487 (47) | |viés| (unidade) | 0.0517 | 0.0534 | +0.0017 (-0.0023 a +0.0070) | 1.000 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | ubRMSE | 0.0527 | 0.0461 | -0.0066 (-0.0101 a -0.0039) | 0.011 | melhora | estável |
| região | Centro-Oeste | 1487 (47) | r | 0.7068 | 0.7457 | +0.0389 (+0.0114 a +0.0650) | 0.030 | melhora | bloco 4° |
| região | Centro-Oeste | 1487 (47) | RMSE | 0.0791 | 0.0786 | -0.0005 (-0.0035 a +0.0034) | 1.000 | neutro | estável |
| região | Centro-Oeste | 1487 (47) | r das anomalias | 0.5801 | 0.5754 | -0.0047 (-0.0122 a +0.0013) | 0.321 | neutro | estável |
| região | Sudeste | 908 (31) | |viés| (unidade) | 0.0349 | 0.0351 | +0.0001 (-0.0028 a +0.0035) | 1.000 | neutro | estável |
| região | Sudeste | 908 (31) | ubRMSE | 0.0462 | 0.0386 | -0.0075 (-0.0106 a -0.0036) | 0.011 | melhora | estável |
| região | Sudeste | 908 (31) | r | 0.6774 | 0.7674 | +0.0900 (+0.0399 a +0.1295) | 0.028 | melhora | estável |
| região | Sudeste | 908 (31) | RMSE | 0.0612 | 0.0541 | -0.0071 (-0.0098 a -0.0033) | 0.014 | melhora | bloco 4° |
| região | Sudeste | 908 (31) | r das anomalias | 0.7284 | 0.7165 | -0.0119 (-0.0168 a -0.0066) | 0.011 | neutro | margem × 0,5 |
| região | Sul | 556 (23) | |viés| (unidade) | 0.0529 | 0.0517 | -0.0012 (-0.0057 a +0.0010) | 1.000 | neutro | estável |
| região | Sul | 556 (23) | ubRMSE | 0.0618 | 0.0568 | -0.0050 (-0.0091 a -0.0009) | 0.055 | neutro | bloco 1°, BH |
| região | Sul | 556 (23) | r | 0.7069 | 0.7684 | +0.0615 (-0.0011 a +0.0918) | 0.228 | neutro | bloco 1° |
| região | Sul | 556 (23) | RMSE | 0.0892 | 0.0807 | -0.0084 (-0.0118 a -0.0040) | 0.011 | melhora | bloco 4° |
| região | Sul | 556 (23) | r das anomalias | 0.6880 | 0.6746 | -0.0134 (-0.0192 a -0.0066) | 0.011 | neutro | margem × 0,5 |
| clima | semiárido | 766 (32) | |viés| (unidade) | 0.0251 | 0.0247 | -0.0004 (-0.0031 a +0.0027) | 1.000 | neutro | estável |
| clima | semiárido | 766 (32) | ubRMSE | 0.0360 | 0.0357 | -0.0003 (-0.0015 a +0.0009) | 0.958 | neutro | estável |
| clima | semiárido | 766 (32) | r | 0.8082 | 0.8112 | +0.0031 (-0.0099 a +0.0174) | 0.547 | neutro | estável |
| clima | semiárido | 766 (32) | RMSE | 0.0457 | 0.0458 | +0.0001 (-0.0018 a +0.0013) | 1.000 | neutro | estável |
| clima | semiárido | 766 (32) | r das anomalias | 0.7280 | 0.7277 | -0.0004 (-0.0035 a +0.0026) | 1.000 | neutro | estável |
| clima | subúmido seco | 496 (42) | |viés| (unidade) | 0.0322 | 0.0321 | -0.0001 (-0.0037 a +0.0037) | 1.000 | neutro | estável |
| clima | subúmido seco | 496 (42) | ubRMSE | 0.0450 | 0.0421 | -0.0029 (-0.0057 a -0.0001) | 0.132 | neutro | bloco 1° |
| clima | subúmido seco | 496 (42) | r | 0.7715 | 0.7896 | +0.0181 (-0.0087 a +0.0526) | 0.360 | neutro | estável |
| clima | subúmido seco | 496 (42) | RMSE | 0.0591 | 0.0564 | -0.0028 (-0.0050 a +0.0012) | 0.748 | neutro | estável |
| clima | subúmido seco | 496 (42) | r das anomalias | 0.6756 | 0.6739 | -0.0017 (-0.0063 a +0.0059) | 1.000 | neutro | estável |
| clima | subúmido úmido | 2547 (105) | |viés| (unidade) | 0.0386 | 0.0486 | +0.0101 (+0.0038 a +0.0175) | 0.011 | veto | bloco 4° |
| clima | subúmido úmido | 2547 (105) | ubRMSE | 0.0461 | 0.0410 | -0.0051 (-0.0068 a -0.0037) | 0.011 | melhora | estável |
| clima | subúmido úmido | 2547 (105) | r | 0.7372 | 0.7767 | +0.0394 (+0.0236 a +0.0583) | 0.011 | melhora | estável |
| clima | subúmido úmido | 2547 (105) | RMSE | 0.0643 | 0.0694 | +0.0050 (+0.0005 a +0.0105) | 0.145 | aviso | bloco 1°, BH, margem × 2 |
| clima | subúmido úmido | 2547 (105) | r das anomalias | 0.6523 | 0.6468 | -0.0055 (-0.0110 a -0.0009) | 0.095 | neutro | estável |
| clima | úmido | 3344 (128) | |viés| (unidade) | 0.0903 | 0.0598 | -0.0305 (-0.0386 a -0.0212) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | ubRMSE | 0.0784 | 0.0736 | -0.0047 (-0.0070 a -0.0029) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | r | 0.5750 | 0.5389 | -0.0361 (-0.0616 a -0.0103) | 0.055 | aviso | bloco 1°, BH, margem × 2 |
| clima | úmido | 3344 (128) | RMSE | 0.1263 | 0.1017 | -0.0246 (-0.0309 a -0.0184) | 0.011 | melhora | estável |
| clima | úmido | 3344 (128) | r das anomalias | 0.3285 | 0.3208 | -0.0077 (-0.0185 a +0.0008) | 0.320 | neutro | estável |
| clima | muito úmido | 683 (50) | |viés| (unidade) | 0.0854 | 0.0471 | -0.0383 (-0.0507 a -0.0260) | 0.011 | melhora | estável |
| clima | muito úmido | 683 (50) | ubRMSE | 0.0746 | 0.0751 | +0.0004 (-0.0030 a +0.0032) | 0.958 | neutro | estável |
| clima | muito úmido | 682 (50) | r | 0.5448 | 0.4280 | -0.1186 (-0.1673 a -0.0692) | 0.011 | veto | estável |
| clima | muito úmido | 683 (50) | RMSE | 0.1217 | 0.0950 | -0.0267 (-0.0365 a -0.0158) | 0.011 | melhora | estável |
| clima | muito úmido | 683 (50) | r das anomalias | 0.2665 | 0.2201 | -0.0464 (-0.0719 a -0.0286) | 0.011 | veto | estável |

## U4: 0–100 cm, como está (o SAB_V2 não muda esta banda)

SMAP L4 é modelo com assimilação (não é observação independente); GLDAS 2.1 também é modelo.

| Período | Referência | Estrato | Células | Viés (m³/m³) | ubRMSE | r | r das anomalias |
|---|---|---|---|---|---|---|---|
| 2015–2023 | SMAP L4 | Brasil | 7841 | +0.0001 | 0.0220 | 0.877 | 0.609 |
| 2015–2023 | SMAP L4 | Norte | 3485 | +0.0003 | 0.0259 | 0.888 | 0.466 |
| 2015–2023 | SMAP L4 | Nordeste | 1401 | -0.0012 | 0.0163 | 0.856 | 0.673 |
| 2015–2023 | SMAP L4 | Centro-Oeste | 1487 | -0.0007 | 0.0201 | 0.895 | 0.651 |
| 2015–2023 | SMAP L4 | Sudeste | 908 | +0.0002 | 0.0176 | 0.881 | 0.768 |
| 2015–2023 | SMAP L4 | Sul | 560 | +0.0023 | 0.0271 | 0.800 | 0.730 |
| 2015–2023 | SMAP L4 | semiárido | 766 | -0.0011 | 0.0155 | 0.855 | 0.719 |
| 2015–2023 | SMAP L4 | subúmido seco | 496 | -0.0009 | 0.0179 | 0.851 | 0.709 |
| 2015–2023 | SMAP L4 | subúmido úmido | 2547 | -0.0004 | 0.0190 | 0.886 | 0.667 |
| 2015–2023 | SMAP L4 | úmido | 3349 | +0.0007 | 0.0268 | 0.889 | 0.503 |
| 2015–2023 | SMAP L4 | muito úmido | 683 | -0.0000 | 0.0241 | 0.789 | 0.470 |
| 2015–2023 | GLDAS 2.1 | Brasil | 7841 | -0.0017 | 0.0414 | 0.823 | 0.582 |
| 2015–2023 | GLDAS 2.1 | Norte | 3485 | +0.0331 | 0.0399 | 0.823 | 0.449 |
| 2015–2023 | GLDAS 2.1 | Nordeste | 1401 | -0.0256 | 0.0443 | 0.766 | 0.581 |
| 2015–2023 | GLDAS 2.1 | Centro-Oeste | 1487 | -0.0113 | 0.0460 | 0.877 | 0.650 |
| 2015–2023 | GLDAS 2.1 | Sudeste | 908 | -0.0448 | 0.0435 | 0.825 | 0.651 |
| 2015–2023 | GLDAS 2.1 | Sul | 560 | +0.0210 | 0.0281 | 0.804 | 0.760 |
| 2015–2023 | GLDAS 2.1 | semiárido | 766 | -0.0243 | 0.0397 | 0.727 | 0.580 |
| 2015–2023 | GLDAS 2.1 | subúmido seco | 496 | -0.0234 | 0.0501 | 0.809 | 0.606 |
| 2015–2023 | GLDAS 2.1 | subúmido úmido | 2547 | -0.0310 | 0.0469 | 0.859 | 0.631 |
| 2015–2023 | GLDAS 2.1 | úmido | 3349 | +0.0315 | 0.0388 | 0.833 | 0.549 |
| 2015–2023 | GLDAS 2.1 | muito úmido | 683 | +0.0404 | 0.0324 | 0.652 | 0.369 |
| 2024–2026 | SMAP L4 | Brasil | 7841 | +0.0048 | 0.0230 | 0.872 | 0.520 |
| 2024–2026 | SMAP L4 | Norte | 3485 | +0.0043 | 0.0284 | 0.892 | 0.423 |
| 2024–2026 | SMAP L4 | Nordeste | 1401 | +0.0027 | 0.0157 | 0.840 | 0.620 |
| 2024–2026 | SMAP L4 | Centro-Oeste | 1487 | +0.0073 | 0.0226 | 0.834 | 0.463 |
| 2024–2026 | SMAP L4 | Sudeste | 908 | +0.0068 | 0.0182 | 0.872 | 0.720 |
| 2024–2026 | SMAP L4 | Sul | 560 | +0.0024 | 0.0262 | 0.790 | 0.622 |
| 2024–2026 | SMAP L4 | semiárido | 766 | +0.0024 | 0.0147 | 0.846 | 0.679 |
| 2024–2026 | SMAP L4 | subúmido seco | 496 | +0.0035 | 0.0185 | 0.802 | 0.568 |
| 2024–2026 | SMAP L4 | subúmido úmido | 2547 | +0.0066 | 0.0192 | 0.873 | 0.558 |
| 2024–2026 | SMAP L4 | úmido | 3349 | +0.0051 | 0.0290 | 0.884 | 0.441 |
| 2024–2026 | SMAP L4 | muito úmido | 683 | -0.0011 | 0.0269 | 0.856 | 0.485 |
| 2024–2026 | GLDAS 2.1 | Brasil | 7840 | +0.0083 | 0.0355 | 0.895 | 0.618 |
| 2024–2026 | GLDAS 2.1 | Norte | 3485 | +0.0353 | 0.0320 | 0.916 | 0.581 |
| 2024–2026 | GLDAS 2.1 | Nordeste | 1401 | -0.0099 | 0.0399 | 0.833 | 0.646 |
| 2024–2026 | GLDAS 2.1 | Centro-Oeste | 1487 | -0.0054 | 0.0428 | 0.875 | 0.528 |
| 2024–2026 | GLDAS 2.1 | Sudeste | 908 | -0.0170 | 0.0381 | 0.903 | 0.773 |
| 2024–2026 | GLDAS 2.1 | Sul | 559 | +0.0326 | 0.0302 | 0.807 | 0.670 |
| 2024–2026 | GLDAS 2.1 | semiárido | 766 | -0.0086 | 0.0330 | 0.834 | 0.711 |
| 2024–2026 | GLDAS 2.1 | subúmido seco | 496 | -0.0066 | 0.0464 | 0.830 | 0.650 |
| 2024–2026 | GLDAS 2.1 | subúmido úmido | 2547 | -0.0144 | 0.0435 | 0.889 | 0.631 |
| 2024–2026 | GLDAS 2.1 | úmido | 3348 | +0.0362 | 0.0321 | 0.908 | 0.586 |
| 2024–2026 | GLDAS 2.1 | muito úmido | 683 | +0.0427 | 0.0280 | 0.890 | 0.610 |

## U3: 1961–2014, anomalias mensais × GLDAS (modelo; só o ritmo, não o nível)

| Período | Referência | Camada | Estrato | Células | r mediano das anomalias |
|---|---|---|---|---|---|
| 1961–1980 | GLDAS 2.0 | 0–5 cm | Brasil | 7840 | 0.506 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | Norte | 3485 | 0.354 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | Nordeste | 1401 | 0.639 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | Centro-Oeste | 1487 | 0.337 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | Sudeste | 908 | 0.613 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | Sul | 559 | 0.638 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | semiárido | 766 | 0.645 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | subúmido seco | 496 | 0.600 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | subúmido úmido | 2547 | 0.526 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | úmido | 3348 | 0.375 |
| 1961–1980 | GLDAS 2.0 | 0–5 cm | muito úmido | 683 | 0.310 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | Brasil | 7840 | 0.484 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | Norte | 3485 | 0.371 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | Nordeste | 1401 | 0.642 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | Centro-Oeste | 1487 | 0.260 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | Sudeste | 908 | 0.587 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | Sul | 559 | 0.655 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | semiárido | 766 | 0.656 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | subúmido seco | 496 | 0.575 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | subúmido úmido | 2547 | 0.481 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | úmido | 3348 | 0.403 |
| 1961–1980 | GLDAS 2.0 | 0–100 cm | muito úmido | 683 | 0.307 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | Brasil | 7840 | 0.554 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | Norte | 3485 | 0.452 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | Nordeste | 1401 | 0.668 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | Centro-Oeste | 1487 | 0.528 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | Sudeste | 908 | 0.680 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | Sul | 559 | 0.669 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | semiárido | 766 | 0.699 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | subúmido seco | 496 | 0.633 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | subúmido úmido | 2547 | 0.591 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | úmido | 3348 | 0.480 |
| 1981–2000 | GLDAS 2.0 | 0–5 cm | muito úmido | 683 | 0.414 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | Brasil | 7840 | 0.559 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | Norte | 3485 | 0.480 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | Nordeste | 1401 | 0.696 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | Centro-Oeste | 1487 | 0.508 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | Sudeste | 908 | 0.672 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | Sul | 559 | 0.685 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | semiárido | 766 | 0.736 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | subúmido seco | 496 | 0.692 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | subúmido úmido | 2547 | 0.578 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | úmido | 3348 | 0.513 |
| 1981–2000 | GLDAS 2.0 | 0–100 cm | muito úmido | 683 | 0.374 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | Brasil | 7840 | 0.556 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | Norte | 3485 | 0.473 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | Nordeste | 1401 | 0.682 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | Centro-Oeste | 1487 | 0.483 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | Sudeste | 908 | 0.662 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | Sul | 559 | 0.715 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | semiárido | 766 | 0.708 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | subúmido seco | 496 | 0.660 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | subúmido úmido | 2547 | 0.570 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | úmido | 3348 | 0.488 |
| 2001–2014 | GLDAS 2.0 | 0–5 cm | muito úmido | 683 | 0.478 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | Brasil | 7840 | 0.549 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | Norte | 3485 | 0.490 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | Nordeste | 1401 | 0.643 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | Centro-Oeste | 1487 | 0.477 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | Sudeste | 908 | 0.648 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | Sul | 559 | 0.733 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | semiárido | 766 | 0.719 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | subúmido seco | 496 | 0.649 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | subúmido úmido | 2547 | 0.561 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | úmido | 3348 | 0.509 |
| 2001–2014 | GLDAS 2.0 | 0–100 cm | muito úmido | 683 | 0.455 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | Brasil | 7840 | 0.694 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | Norte | 3485 | 0.646 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | Nordeste | 1401 | 0.744 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | Centro-Oeste | 1487 | 0.680 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | Sudeste | 908 | 0.785 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | Sul | 559 | 0.766 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | semiárido | 766 | 0.783 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | subúmido seco | 496 | 0.748 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | subúmido úmido | 2547 | 0.722 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | úmido | 3348 | 0.659 |
| 2001–2014 | GLDAS 2.1 | 0–5 cm | muito úmido | 683 | 0.630 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | Brasil | 7840 | 0.688 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | Norte | 3485 | 0.639 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | Nordeste | 1401 | 0.749 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | Centro-Oeste | 1487 | 0.659 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | Sudeste | 908 | 0.769 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | Sul | 559 | 0.788 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | semiárido | 766 | 0.792 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | subúmido seco | 496 | 0.754 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | subúmido úmido | 2547 | 0.702 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | úmido | 3348 | 0.657 |
| 2001–2014 | GLDAS 2.1 | 0–100 cm | muito úmido | 683 | 0.609 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | Brasil | 7840 | 0.601 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | Norte | 3485 | 0.487 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | Nordeste | 1401 | 0.665 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | Centro-Oeste | 1487 | 0.588 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | Sudeste | 908 | 0.681 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | Sul | 559 | 0.725 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | semiárido | 766 | 0.708 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | subúmido seco | 496 | 0.672 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | subúmido úmido | 2547 | 0.632 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | úmido | 3348 | 0.536 |
| 2015–2026 | GLDAS 2.1 | 0–5 cm | muito úmido | 683 | 0.444 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | Brasil | 7840 | 0.598 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | Norte | 3485 | 0.518 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | Nordeste | 1401 | 0.606 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | Centro-Oeste | 1487 | 0.622 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | Sudeste | 908 | 0.651 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | Sul | 559 | 0.734 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | semiárido | 766 | 0.578 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | subúmido seco | 496 | 0.613 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | subúmido úmido | 2547 | 0.629 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | úmido | 3348 | 0.589 |
| 2015–2026 | GLDAS 2.1 | 0–100 cm | muito úmido | 683 | 0.483 |

### Degrau na virada 2014 → 2016 (SAB − GLDAS 2.1, 0–5 cm, média do ano, m³/m³)

| Região | 2012–2014 | 2016–2018 | Mudança | p95 natural (anos 2001–2011) |
|---|---|---|---|---|
| Norte | +0.0096 | +0.0207 | +0.0110 | 0.0052 |
| Nordeste | -0.0528 | -0.0647 | -0.0119 | 0.0065 |
| Centro-Oeste | -0.0621 | -0.0471 | +0.0149 | 0.0035 |
| Sudeste | -0.0651 | -0.0834 | -0.0183 | 0.0039 |
| Sul | -0.0158 | -0.0124 | +0.0034 | 0.0071 |
