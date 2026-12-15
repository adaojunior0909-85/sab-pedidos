# RASCUNHO do protocolo D43: descasamento entre as variáveis do ERA5-Land a 0,1° e as de 0,05° (15/12/2026)

**Situação:** RASCUNHO, só texto. Não é protocolo gravado. Nada roda, nada grava no Earth Engine, nada dispara a fila.
Escrito a pedido do responsável (15/12/2026, ~08h12 de Brasília, "Faça o recomendado": o rascunho do D43 do plano do
decisor-sab de 15/12), depois de ele pedir "o máximo de testes possíveis" para medir e ajustar o descasamento. Cada
disparo da fila, o commit deste rascunho e a gravação como protocolo têm "pode" próprio. Tudo o que está marcado
PROPOSTA é para o responsável decidir antes de olhar qualquer dado (regra 5).

## 1. O problema

- Se a precipitação ou a evapotranspiração de referência sair a 0,05° (D39 emenda 1), ela é entregue só a 0,05°, sem
  cópia a 0,1° (`pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` l.209, item (c)). [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "`pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` l.208".]
- O escoamento superficial e a evapotranspiração real seguem do ERA5-Land a 0,1° (D39 emenda 2 item 2,
  `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.211-217). [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.214-217".]
- O rascunho de 15/12 (`RASCUNHO_EMENDA3_D39.md` l.215) aplica a E3 em cada pixel de 0,05° com o k3 do pixel de 0,1° [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "(`RASCUNHO_EMENDA3_D39.md` l.214)".]
  que o contém, calcula P − Qs e ETo − ETr no pixel de 0,05° e repete a evapotranspiração real do pai nos 4 filhos.
- O descasamento tem duas partes, medidas em separado:
  - **(i) fonte:** o escoamento superficial e a evapotranspiração real do ERA5-Land foram calculados com a precipitação
    do próprio ERA5-Land; isso já existe a 0,1°;
  - **(ii) resolução:** a variação dentro do pixel de 0,1°. Pesa nos índices por pixel (P − Qs, ETo − ETr com mínimo
    zero, `registro/PADRAO_NOMES_SAB_V2.md` l.60 e l.142) e nos pedidos de ponto. Nas somas por bacia quase some,
    porque a soma é linear.

## 2. Definições (PROPOSTA)

- **Pai:** pixel de 0,1° da grade lida do SAB_V1. **Filhos:** os 4 pixels de 0,05° que ele contém (item (a) do
  rascunho da emenda 3 do D39, grade aninhada 2 × 2).
- **E3:** escoamento superficial = precipitação × k3, k3 = Σ escoamento ÷ máx(Σ precipitação do ERA5-Land, 1 mm),
  limitado a 0–1 (`pesquisa/PROTOCOLO_D9_ESCOAMENTO_SUPERFICIAL.md` l.48-49).
- **Variação dentro do pai:** desvio-padrão e amplitude dos 4 filhos, em valor (mm/dia) e em % da média do pai.
- **Viés do mínimo zero:** média dos 4 filhos de max(ETo − ETr, 0) menos max(ETo − ETr do pai, 0), em mm/dia e %.
- **Estratos:** os do D35 (região, clima pelo índice de aridez, altitude, litoral × interior, estação do ano, mês;
  na precipitação, a intensidade do dia), `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` l.8-26.

## 3. Testes

| Teste | O que mede | Dados | Onde roda | Custo aproximado | Depende de |
|---|---|---|---|---|---|
| T0, sintético (regra 5) | E3 por filho (escoamento ≤ precipitação do filho); P − Qs ≥ 0; média dos filhos = pai; viés do mínimo zero em ETo − ETr, com caso analítico | campos inventados | contêiner | minutos, sem cota | "pode" deste rascunho e do script |
| T1, precipitação abaixo de 0,1° | variação da precipitação nos 4 filhos e o efeito na E3 e em P − Qs, por estrato | CHIRPS a 0,05° (o repositório lê a pêntada, `pesquisa/validar_historico.py` l.29; a escolha entre pêntada e diário fica em aberto), k3 da SAB_V1 | fila, Earth Engine só leitura | horas, com parcial | T0 |
| T2, evapotranspiração real abaixo de 0,1° | erro de repetir a evapotranspiração real do pai nos filhos; viés do mínimo zero em ETo − ETr | MOD16A2GF 500 m (2001–2025); TerraClimate 1/24° (aet, def, ro) | fila, Earth Engine só leitura | horas a dias (a tarefa `resolucao` levou 32 rodadas, de 25/11 a 03/12, e foi fechada antes de terminar) | T0 |
| T3, k3 substituto | erro do k3 da média de 1991–2020 (D9 l.51-52) e do k3 "do mês até o dia" (D38 emenda 10 item 3, `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` l.593-594; `v18_diario.py` l.12-13) contra o k3 do mês fechado, no período mais longo do ERA5-Land (regra 5) | ERA5-Land mensal e diário | fila, Earth Engine só leitura | horas, com parcial | T0 |
| T4, rios | escoamento superficial pela E3 contra a vazão da ANA por bacia, com o BR-DWGD e o CHIRPS (sensibilidade) e, depois, com a grade própria; resíduo P − ETr − vazão (D22) | bacias do D12 e do D22; `d12_d14_v4` (2019–2025) | fila, Earth Engine só leitura | de minutos a cerca de 4,5 h (`d12_d14_v4`: 9 min em 30/11, com limite de 90 min na fila; `d12_extrair`: 257 min, cerca de 4,3 h, em 30/11) | T0; a parte da grade própria espera o D39 |
| T5, real a 0,05° | E3, P − Qs e ETo − ETr nos filhos contra o pai, com a precipitação e a evapotranspiração de referência do D39 | saída do D39 | fila | sem cota nova | D39 rodado (etapa 2 da R1) |
| T6, estações e torres | evapotranspiração real contra torres de fluxo (a precipitação e a evapotranspiração de referência a 0,05° contra o INMET já são o teste da emenda 1 do D39 e não se repetem) | torres LBA ou FLUXNET; INMET (D23) | fila | depende do acesso | D39; torres só "se acessíveis" sem contornar bloqueio (`pesquisa/PROTOCOLO_D14_ET_REAL.md` l.15; regra 4) |

Nenhum teste grava no Earth Engine. O SAB_SIM não é preciso. Os testes não estão na lista da etapa 1 da R1
(`registro/SAB_V2_DECISOES.md`, entrada da R1): cada disparo tem "pode" próprio.

## 4. Formas de reduzir o descasamento (só como teste)

- **R1:** escoamento superficial do filho = precipitação do filho × k3 do pai. É o rascunho de 15/12 (l.215 do rascunho [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "(l.214 do rascunho".]
  da emenda 3 do D39). Não conflita com decisão em vigor.
- **R2:** evapotranspiração real do filho = evapotranspiração real do pai × evapotranspiração de referência do filho ÷ média da evapotranspiração de referência dos 4 filhos.
  Conserva a média do pai e tira o viés do mínimo zero. Entregar conflita com o "sem interpolação" do rascunho de 15/12,
  com a D39 emenda 2 item 2 e com o V2 das 8 bandas do ERA5-Land calibrado: só como teste.
- **R3:** evapotranspiração real do filho pelo padrão espacial do MOD16 dentro do pai. Mesmos conflitos da R2; o MOD16 só
  existe desde 2001 (degrau no tempo, preocupação do D28): só como teste.
- A entrega de qualquer uma (R1 a R3) depende de emenda datada e da régua do D38 §1
  (`pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` l.26) contra uma verdade independente (bacias ou torres).
- **Fora (conflito, não testadas para entrega):** R4, o D40 a 0,05° (contra o D40 §1 a 0,1° e a cota); R5, os índices
  com a precipitação média dos 4 filhos (contra a escolha 12A e o item (c)).

## 5. Leitura dos resultados

Pelo quadro de evidências do D35 (`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` l.8-26 e emendas), com cada número em valor
(mm, mm/dia) junto com a diferença (%), por estrato, e o rótulo de independência de cada verdade. Nenhum resultado muda
regra sozinho: o responsável decide pelo quadro.

## 6. Ordem (PROPOSTA)

T0 → T1, T2 e T3 (podem ir juntos) → T4 → T5 e T6 depois do D39.

## 7. Em aberto (cada um com "pode" próprio)

- As réguas numéricas de cada teste (o que conta como descasamento pequeno), fixadas antes dos dados.
- CHIRPS pêntada ou diário no T1.
- O conflito do k3 substituto entre o D9 (média de 1991–2020) e a D38 emenda 10 (do mês até o dia), que o T3 mede.
- O commit deste rascunho, o script do T0 e a gravação como protocolo.

**NÃO decide:** nenhuma regra, margem ou classe; nada roda nem grava.
