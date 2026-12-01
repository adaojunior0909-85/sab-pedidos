# Protocolo D35: quadro de evidências (no lugar da régua de passar ou não passar)

Pedido do responsável em 01/12/2026: analisar os dados como um todo, com o máximo de informação, e decidir no fim.
Base: a avaliação de produtos de precipitação e reanálises é feita por estrato climático, estação do ano, altitude e
intensidade (MSWEP, Beck et al. 2019; CHIRPS, Funk et al. 2015; correção de viés, Teutschbein e Seibert 2012, Maraun
2016), e os erros da reanálise dependem do regime de tempo (convectivo × frontal × orográfico), não de fronteira política.

## O que sai para cada correção (fixado antes de olhar os resultados)
1. **Conjunto (Brasil):** média da verdade e do SAB (com unidade), viés da soma (%), correlação diária mediana por
   estação; mudança no |viés| com **IC 95%** (bootstrap das estações, 1.000 sorteios, semente 20261201).
2. **Estratos:** região; clima pelo índice de aridez do SAB (precipitação ÷ ETo de Hargreaves, normal 1961–2025;
   semiárido < 0,5 · subúmido seco 0,5–0,65 · subúmido úmido 0,65–1,0 · úmido 1,0–1,5 · muito úmido ≥ 1,5; UNEP, Middleton
   e Thomas 1997); altitude (< 200, 200–500, 500–800, ≥ 800 m); litoral (< 100 km do mar) × interior; estação do ano;
   mês; e, na precipitação, a intensidade do dia (< 1, 1–10, 10–30, 30–50, ≥ 50 mm), a detecção e o alarme falso.
3. **Independência:** cada fonte com o rótulo de se entrou ou não na calibração (INMET entrou na V1.8; ANA, vazão e SMAP não).
4. **Quem melhora e quem piora:** estação por estação (e bacia por bacia), quantas melhoram e pioram (> 0,5 ponto) e as
   que mais pioram.
5. **Casos fora do padrão, só por critério objetivo e independente do resultado** (OMM, guia n.º 8): mês da estação
   *parado* (todos os dias 0, com ≥ 25 dias), *persistência* (mesmo valor ≥ 1 mm em ≥ 5 dias seguidos) e *pico* (total
   do mês > 5 × a mediana dos vizinhos a até 50 km + 20 mm, com ≥ 3 vizinhos). Nunca pelo SAB. Os resultados saem
   **com e sem** esses meses.
6. **Degraus:** entre dias (razão etapa ÷ anterior, por região), nas divisas entre regiões (salto entre pixels vizinhos
   de lados diferentes × do mesmo lado, na grade do asset) e na passagem 2025 → 2026 (salto do SAB menos o salto das
   estações, 17–31/12/2025 × 1–15/01/2026).
7. **A régua antiga** (D34) fica só como referência.

## Testes novos ligados a este quadro
- **D36:** fator da precipitação (e da radiação solar) por clima, por clima × região e contínuo por pixel, contra o
  fator por região e contra não corrigir, com validação cruzada por blocos de 5° (estações do INMET convencionais e
  automáticas de 2026), no mesmo quadro de estratos.
- **Cascata do histórico (1961–2025):** escoamento (E3 + R2), evapotranspiração real (T2) e umidade do solo (U0T), nas
  bacias e nos pontos do SMAP, no mesmo quadro.

A decisão final é do responsável, olhando as fichas de cada variável.
