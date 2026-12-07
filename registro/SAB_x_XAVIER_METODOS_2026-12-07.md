# O que o SAB fez × o que Xavier fez no BR-DWGD (07/12/2026)

**Fontes:**
- Xavier: artigos de 2016 e 2022, suplementar de 2022 e relatório v_3.2.4.
- SAB: `pesquisa/resultados_d23/RESULTADOS.md`, `resultados_d10/ETAPA2.md`, `resultados_d20/`, `resultados_d21/`,
  `resultados_d38/QC_ESTACOES.md` e o registro do SAB_V2.

## 1. Resumo

O SAB **não refez** o BR-DWGD. Ele **usa** a grade de Xavier em 1961–2025, e o que fizemos foi **conferir, corrigir e
estender**:
- Em **validação, controle de qualidade, homogeneidade e janela do dia**, fizemos **o mesmo tipo de trabalho que o
  autor**, com testes **estatísticos mais rigorosos**.
- A **montagem da grade a partir das estações** (interpolação, altitude, distância de correlação) **é só do autor**.
- A **comparação com outras bases**, as **correções por região**, 2026 (ERA5-Land) e as variáveis do solo e da água
  **são só do SAB**.

## 2. Etapa por etapa

| Etapa | Xavier (BR-DWGD) | SAB | Semelhante? |
|---|---|---|---|
| Fonte dos dados | Estações do Brasil (ANA, INMET, DAEE e outros), interpoladas | A própria grade do BR-DWGD em 1961–2025; ERA5-Land calibrado em 2026 | O SAB **herda** o trabalho do autor |
| Radiação solar das convencionais | Angström, 0,25 + 0,50·n/N | Mesma fórmula nas estações do D23 | **Igual** |
| Vento de 10 m para 2 m | u2 = 0,75 × u10 | u2 = 0,748 × u10 (fórmula da FAO-56) | **Igual** (diferença de 0,3%) |
| ETo | FAO-56 na grade, G = 0, T = média de Tmax e Tmin | FAO-56; refeita na V1.8 com as variáveis corrigidas | **Igual** |
| Controle de qualidade | Só faixas; descarta de 0,19 a 3,42% | D38 §3: iterativo com vizinhas (Durre et al. 2010): ≤ 150 km, ≥ 3 vizinhas, limite ln 2. **22 de 496 estações reprovadas** (17 marcam muito menos, 5 muito mais) | Mesmo objetivo; o SAB é **mais rigoroso** |
| Homogeneidade | Só **visual** (estação × média das vizinhas); **nenhuma na precipitação**; < 0,4% removido (2016) | D10: **Pettitt + SNHT** (α = 0,01), IC por reamostragem, várias redes. **5 degraus reais, todos no vento** (3 corrigidos no V2). Na temperatura mínima, 2 degraus são das referências | Mesmo objetivo; o SAB usa **teste estatístico** e inclui a precipitação |
| Validação contra estações | Validação cruzada, **deixando a estação de fora** | D23: SAB × 626 convencionais **sem tirar a estação** (não independente); 2026 independente | Parecido, mas **não é a mesma conta** (ver §3) |
| Interpolação ou fusão de pluviômetros | IDW e ADW, 5 vizinhas, escolhidos por ranking | D21: fusão com 8.385 postos, validação cruzada em blocos de 1°. A F2 reduz o EMA em 20–25% no Sul e Sudeste, mas foi barrada pela regra → **fica o F0** | Parecido (o SAB testou juntar de novo os postos) |
| Ajuste pela altitude | Gradiente de 0,0060 °C/m, tirado de 1.375 pares | Não refeito: usamos a grade dele | Só do autor |
| Janela do dia | Automáticas: precipitação de 10 a 10 UTC; demais de 0 a 24 UTC | D20: fica o dia como hoje (J0). D21/D23: a precipitação casa no mesmo dia (r 0,78) e não no seguinte (r 0,30) | **Coerente** com o autor |
| Comparação com outras bases | Não fez | D23 emenda 1: 7 bases (ERA5, CHIRPS, PERSIANN, IMERG, GLDAS 2.0 e 2.1, POWER); de 1961 a 2025 o SAB tem o maior r em todos os pares (precipitação diária 0,72–0,85 × 0,28–0,53) | **Só do SAB** |
| Correções por região | Não fez (não corrige viés) | V1.8: precipitação por região, radiação no Norte × 0,941, vento no Nordeste × 0,825, ETo refeita | **Só do SAB** |
| Água e solo (umidade do solo, escoamento, ET real) | Não tem | D9–D14, D22, D37 (ERA5-Land × vazão da ANA, GLEAM, SMAP etc.) | **Só do SAB** |

## 3. Métricas lado a lado (diário)

Para cada variável estão as métricas do BR-DWGD contra as estações, medidas de duas formas:
- **Xavier:** validação cruzada (o método escolhido), **sem a estação**.
- **SAB D23:** a mesma grade (o SAB 1961–2025 é o BR-DWGD) contra 626 convencionais do INMET, 1961–2026, **com a estação na grade**.

| Variável | Xavier R | SAB D23 r | Xavier RMSE | SAB D23 RMSE | Viés no SAB D23 |
|---|---|---|---|---|---|
| Precipitação | 0,648 | 0,78 | 8,28 mm | 6,87 mm | −0,12 mm/dia (−2,9%) |
| Temperatura máxima do ar | 0,947 | 0,99 | 1,53 °C | 0,71 °C | −0,11 °C |
| Temperatura mínima do ar | 0,938 | 0,98 | 1,57 °C | 0,85 °C | 0,00 °C |
| Radiação solar | 0,875 | 0,91 | 2,81 MJ/m² | 2,27 MJ/m² | −0,08 MJ/m² (−0,5%) |
| Umidade relativa do ar | 0,864 | 0,89 | 6,90 pontos | 6,03 pontos | −0,52 pontos |
| Velocidade do vento a 2 m | 0,548 | 0,69 | 0,85 m/s | 0,78 m/s | +0,01 m/s (+0,9%) |
| Evapotranspiração de referência | não validou | 0,93 | — | 0,52 mm | +0,03 mm (+0,8%) |

**Como ler:**
- Os nossos números são **melhores** porque a estação conferida **entrou na grade**. A conta de Xavier é a mais justa
  para medir o erro onde não há estação.
- **A ordem das variáveis é a mesma nas duas:** temperaturas > radiação ≈ umidade > precipitação > vento. As duas
  análises concordam que **o vento e a precipitação diária são os pontos fracos**.
- **2026** (V1.7, independente), no D23:
  - precipitação r 0,42 (−15,5%);
  - vento +22,7%;
  - umidade relativa −3,4 pontos;
  - temperaturas r 0,88–0,93.

  Essa é a parte que o SAB corrige (V1.8 / V2). Xavier não tem 2026.

## 4. O que o autor fez que o SAB não precisa refazer
- A interpolação das estações, o gradiente com a altitude e a escolha IDW × ADW: são análises com os dados do Brasil e
  **permanecem como dado principal** (decisão de 07/12, B13).

## 5. O que o SAB fez a mais
1. Controle de qualidade com vizinhas e homogeneidade estatística: D38 §3 e D10.
2. Comparação com 7 bases e com 8.385 postos da ANA.
3. Correções por região com intervalo de confiança e Holm (D29, D37).
4. Teste independente em 2026.
5. Balanço hídrico das bacias e as variáveis do solo.

## 6. Ainda falta (B13)
Comparar com outras bases o que o autor **calculou ou estimou com fórmula genérica**:
- ETo;
- radiação das convencionais por Angström com coeficientes fixos;
- vento convertido por 0,75.

Entra na rodada única, com "pode".
