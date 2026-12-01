# D24: segunda chance em dados nunca vistos, para todos os testes (do histórico à previsão)

Fixado em 30/11/2026, 21h30, a pedido e com a autorização do responsável, **antes de olhar qualquer dado novo**.

## Por quê
Vários testes terminaram com "fica o atual" porque a regra, fixada antes, era rígida, mesmo quando o candidato
melhorava o Brasil (ex.: D12, KGE 0,44 → 0,74). As decisões antigas **não mudam**. Cada candidato promissor passa por
um teste novo:
- em dados que ninguém olhou;
- com a regra pensada para o uso real, fixada aqui ou na emenda do próprio protocolo;
- com o período mais longo disponível, do histórico (1961) a 2026 e à previsão.

O resultado sai sozinho no GitHub (fila → `pesquisa/resultados_*/V4.md` → `registro/RESUMO_RESULTADOS.md`). Um
candidato aprovado entra no SAB_V2 só com o "pode gravar" do responsável.

## Regras comuns
- Treino ou calibração com todo o histórico de referência disponível (uso real); teste só em dados nunca usados.
- Relatar sempre por período (1961–1980, 1981–2000, 2001–2025, 2026 e previsão, quando houver dados), por região do
  IBGE e por região hidrográfica, diário e mensal, sempre o valor junto com a diferença.
- Teste sintético da regra antes dos dados reais. Física obrigatória (ex.: escoamento ≤ precipitação; umidade ≤
  porosidade; ET real ≤ ETo).

## Testes

| Teste | Candidato | Dados nunca vistos | Regra | Situação |
|---|---|---|---|---|
| D12 escoamento | M2 | vazão da ANA 2019–2025 (897 postos do CAMELS) | emenda 7 do D12 | rodando (`so=d12_d14_v4`) |
| D14 evapotranspiração real | T2 | balanço com a vazão da ANA, anos 2019/20–2024/25 | emenda 2 do D14 | rodando (`so=d12_d14_v4`) |
| D13 umidade volumétrica do solo | U0T, UF, U1 | SMAP L3 de 2026 (calibração 2015–2025) | emenda 5 do D13 | rodando (`so=d13_v4`) |
| D17 extremos de precipitação | X2c (X2 com o total do mês conservado) | estações automáticas do INMET 2000–2026 (não usadas no D17, que usou a ANA) | abaixo, item A | script a escrever |
| D21 precipitação com pluviômetros | F1, F2 | estações automáticas do INMET 2000–2026 + telemétricas da ANA 2026 | abaixo, item B | script a escrever |
| D23 SAB × outras bases | ERA5-Land, GLDAS 2.0/2.1, CHIRPS, IMERG, PERSIANN, NASA POWER | 626 estações do INMET, 1961–2026, cada base no seu período; 2026 à parte | emenda 1 do D23 | script a escrever |
| D15 temperaturas do solo e de superfície (previsão) | P2 | fotografias da previsão GFS (≥ 30 dias) | fase 2 do D15 | esperando as fotografias |
| D20 janela do dia | J1 | sem dado novo que mude a conclusão | — | não reabre (diferença pequena demais) |

### A. D17, X2c (fixado agora)
O X2 caiu porque muda o total do mês (> ±2%). O X2c redistribui os extremos dentro do mês, mantendo o total mensal do
SAB. É adotado se, nas estações automáticas do INMET (2000–2026; dia de 12 a 12 UTC; dias com ≥ 90% das horas):
1. o erro mediano do p99 diário por estação cair ≥ 10% sobre o X1;
2. a correlação diária no Brasil não cair mais de 0,02, nem em nenhuma região mais de 0,05;
3. o total mensal ficar igual ao do SAB (por construção; conferido).

### B. D21, F1/F2 (fixado agora)
É adotado se, nas estações automáticas do INMET que não entram na fusão (2000–2026) e nas telemétricas da ANA de 2026:
1. a correlação diária no Brasil subir ≥ 0,03 sobre o F0;
2. o |viés| mensal não piorar mais de 3 pontos em nenhuma região;
3. a detecção de dia com ≥ 1 mm não cair, e o alarme falso não subir mais de 3 pontos.

## Emenda 1 (01/12/2026, antes de baixar ou abrir os dados das automáticas): detalhes da conta dos itens A e B
- **Dados:** ZIPs anuais do portal do INMET (2000–2026; 2026 até 31/10), na pasta "SAB INMET" do Drive do responsável
  (só leitura). Precipitação horária de cada estação automática (valores fora de 0–150 mm/h viram falta, como no D6).
- **Dia da estação:** soma das horas de 12 UTC do dia D até 11 UTC do dia D+1; vale se tiver ≥ 22 das 24 horas (90%).
- **Grade no ponto:** pixel do SAB que contém a estação. X1 = como no D17 (1981–2025: ERA5-Land × fator da média,
  limitado pelo teto do dia; 2026: a precipitação gravada pela V1.7) × razão da V1.8 (C3, Norte e Sudeste = 1). X2 = X1 ×
  r(X1), com a calibração do D17 (`resultados_d17/x2_calibracao_1981_2010.csv`, emenda 3 do D17). **X2c = X2 × (Σ X1 ÷
  Σ X2) em cada mês do pixel** (o total do mês volta ao do X1; o formato do X2 fica).
- **Alinhamento:** entre "estação D ↔ grade D−1, D ou D+1", fica o de maior correlação diária mediana entre as estações em
  2000–2010 (relatado), para tudo.
- **Medidas (item A):** por estação, p99 dos dias com ≥ 1 mm (cada série nos próprios dias, só os dias com estação e
  grade), com ≥ 100 dias com ≥ 1 mm; erro = |p99 do método ÷ p99 da estação − 1|; "erro mediano" = mediana entre as
  estações. Correlação diária = mediana das correlações por estação (≥ 365 dias). Vale em 2000–2026 e, à parte, em
  2011–2026 (fora da calibração do X2).
- **Item B:** os pluviômetros que entram na fusão são os da ANA do D17/D21 (com o alinhamento escolhido no D21); as
  automáticas do INMET ficam todas de fora (verdade independente). A fusão no ponto da estação usa os postos da ANA a até
  50 km (peso 1 ÷ distância², ≥ 3 postos, como no D21; senão fica o F0). |viés| mensal: soma dos meses com ≥ 28 dias, por
  região. Detecção e alarme falso: dias com ≥ 1 mm. As telemétricas da ANA de 2026 não entram nesta rodada (a série
  diária delas não está guardada); o relato diz isso.

## Automação
- Cada teste vira uma tarefa da fila (`so_disparo`); o resultado vai para `pesquisa/resultados_*/V4.md`.
- O `registro/RESUMO_RESULTADOS.md` junta as decisões a cada 3 h (`rotina_encadear`).
- A ordem segue os itens da tabela. Cada script novo passa pelo teste sintético antes do disparo, e o disparo vale pela
  autorização de 30/11 (regra 0).
