# Resumo do teste de aprovação do SAB_V2 (D37) (07/12/2026 09:03, Brasília)

> [nota de 21/12/2026, auditoria para a passagem de conta] resumo do D37, de 07/12; o M7reg e a fase 2 do D38 ficaram fora da primeira gravação do SAB_V2 (decisão de 21/12, diário nº 199). O estado de hoje está na `registro/PASSAGEM_2026-12-21_NOITE.md`; a não inferioridade, em `pesquisa/resultados_d38/NAO_INFERIORIDADE.md`.

Protocolo: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (regras e emenda 1 fixadas antes de rodar). "Atual" = SAB_V1 como é entregue hoje; "SAB_V2" = com o pacote de correções. Em cada célula: atual → SAB_V2 (diferença; situação no Brasil pelo quadro do D35), mediana por estação, posto, bacia ou ponto, sempre fora da amostra de ajuste. Só leitura: nada foi gravado no Earth Engine. Todas as métricas (viés na unidade e %, MAE, RMSE, ubRMSE, r, r², KGE, NSE, detecção, alarme falso, erro do p99), por região e clima: `pesquisa/resultados_d37/`.

## Matriz: métrica principal de cada variável, do histórico até a previsão

| Variável | Métrica | 1961–1980 | 1981–2000 | 2001–2025 | 2026 | previsão |
|---|---|---|---|---|---|---|
| precipitação | \|viés\| % | P2 ANA: 5.2 → 5.6 (+0.4; neutro) | P2 ANA: 5.2 → 5.3 (+0.2; neutro) | P2 ANA: 5.4 → 5.6 (+0.2; neutro)<br>P1 automáticas: 9.4 → 8.4 (-1.0; neutro) | P2 ANA: 18.5 → 17.4 (-1.1; neutro)<br>P1 automáticas: 15.1 → 15.0 (-0.2; neutro) | coleta da previsão a fazer (F1–F3) |
| precipitação (cauda) | erro do p99 % | P2 ANA: 35.3 → 21.6 (-13.8; melhora) | P2 ANA: 33.8 → 19.7 (-14.0; melhora) | P2 ANA: 34.3 → 19.8 (-14.5; melhora)<br>P1 automáticas: 37.6 → 23.0 (-14.6; melhora) | P1 automáticas: 42.8 → 30.6 (-12.2; neutro) | coleta da previsão a fazer (F1–F3) |
| precipitação (cauda, área) | erro do p99 % | — | — | P2A média dos postos no pixel 1961–2025: 9.5 → 11.8 (+2.2; neutro) | P2A média dos postos no pixel: — → — (+nan; pequeno) | coleta da previsão a fazer (F1–F3) |
| escoamento total | KGE | B2 vazão 1961–1979: 0.00 → 0.67 (+0.67; melhora) | B3 bacias novas: 0.04 → 0.69 (+0.66; melhora) | B3 bacias novas: 0.14 → 0.70 (+0.55; melhora)<br>B1 ANA 2019–2025: 0.13 → 0.69 (+0.56; melhora) | B4 240 bacias [\|viés\| %]: 35.9 → 25.8 (-10.0; melhora) | coleta da previsão a fazer (F1–F3) |
| evapotranspiração real | \|viés\| % | T2 balanço 1961–1979: 10.7 → 4.7 (-6.0; melhora) | T3 bacias novas: 9.9 → 5.0 (-4.9; melhora) | T3 bacias novas: 8.1 → 4.1 (-4.0; melhora)<br>T1 balanço 2020–2025: 11.2 → 5.5 (-5.7; melhora) | sem verdade até set/2027 | sem verdade |
| umidade do solo 0–5 cm | \|viés\| (unidade) | U3 (GLDAS) a fazer | U3 (GLDAS) a fazer | U2 SMAP 2015–2023: 0.070 → 0.058 (-0.012; melhora) | U1 SMAP 2026: 0.063 → 0.054 (-0.008; neutro) | coleta da previsão a fazer (F1–F3) |

## Recomendação por teste e período (regra fixada; o responsável decide)

| Variável | Período | Teste | Verdade | Recomendação |
|---|---|---|---|---|
| precipitação | 1961–1980 | P2 | ANA | não aprovada (o Brasil não melhora no \|viés\| %: neutro) |
| precipitação | 1981–2000 | P2 | ANA | não aprovada (o Brasil não melhora no \|viés\| %: neutro) |
| precipitação | 2001–2025 | P2 | ANA | não aprovada (o Brasil não melhora no \|viés\| %: neutro) |
| precipitação | 2001–2025 | P1 | automáticas | não aprovada (o Brasil não melhora no \|viés\| %: neutro) |
| precipitação | 2026 | P2 | ANA | não aprovada (o Brasil não melhora no \|viés\| %: neutro) |
| precipitação | 2026 | P1 | automáticas | não aprovada (o Brasil não melhora no \|viés\| %: neutro) |
| precipitação (cauda) | 1961–1980 | P2 | ANA | volta ao atual onde há veto: Centro-Oeste (ETS ≥ 20 mm), Centro-Oeste (NSE), Centro-Oeste (erro do R95p %), Centro-Oeste (r), Nordeste (ETS ≥ 10 mm), Nordeste (ETS ≥ 20 mm), Nordeste (NSE), Nordeste (erro do R95p %), Nordeste (r), Sudeste (ETS ≥ 20 mm), Sudeste (erro do R95p %), Sul (ETS ≥ 20 mm), Sul (erro do R95p %), muito úmido (ETS ≥ 20 mm), semiárido (ETS ≥ 10 mm), semiárido (ETS ≥ 20 mm), semiárido (NSE), semiárido (erro do R95p %), semiárido (r), subúmido seco (ETS ≥ 10 mm), subúmido seco (ETS ≥ 20 mm), subúmido seco (erro do R95p %), subúmido úmido (ETS ≥ 20 mm), subúmido úmido (erro do R95p %), úmido (ETS ≥ 20 mm), úmido (erro do R95p %) |
| precipitação (cauda) | 1981–2000 | P2 | ANA | volta ao atual onde há veto: Centro-Oeste (ETS ≥ 20 mm), Centro-Oeste (erro do R95p %), Centro-Oeste (r), Nordeste (ETS ≥ 20 mm), Nordeste (erro do R95p %), Sudeste (erro do R95p %), Sul (ETS ≥ 20 mm), Sul (erro do R95p %), muito úmido (ETS ≥ 20 mm), semiárido (ETS ≥ 20 mm), semiárido (erro do R95p %), subúmido seco (ETS ≥ 10 mm), subúmido seco (ETS ≥ 20 mm), subúmido seco (erro do R95p %), subúmido úmido (ETS ≥ 20 mm), subúmido úmido (erro do R95p %), úmido (ETS ≥ 20 mm), úmido (erro do R95p %) |
| precipitação (cauda) | 2001–2025 | P2 | ANA | volta ao atual onde há veto: Centro-Oeste (ETS ≥ 20 mm), Centro-Oeste (erro do R95p %), Centro-Oeste (r), Nordeste (ETS ≥ 10 mm), Nordeste (ETS ≥ 20 mm), Nordeste (erro do R95p %), Norte (erro do R95p %), Sudeste (ETS ≥ 20 mm), Sudeste (erro do R95p %), Sudeste (r), Sul (ETS ≥ 10 mm), Sul (ETS ≥ 20 mm), Sul (MAE), Sul (erro do R95p %), semiárido (ETS ≥ 10 mm), semiárido (ETS ≥ 20 mm), semiárido (erro do R95p %), semiárido (r), subúmido seco (ETS ≥ 20 mm), subúmido seco (erro do R95p %), subúmido úmido (ETS ≥ 20 mm), subúmido úmido (erro do R95p %), subúmido úmido (r), úmido (ETS ≥ 20 mm), úmido (erro do R95p %), úmido (r) |
| precipitação (cauda) | 2001–2025 | P1 | automáticas | volta ao atual onde há veto: Norte (NSE) |
| precipitação (cauda) | 2026 | P1 | automáticas | não aprovada (o Brasil não melhora no erro do p99 %: neutro) |
| precipitação (cauda, área) | 2001–2025 | P2A | média dos postos no pixel 1961–2025 | não aprovada (o Brasil não melhora no erro do p99 %: neutro) |
| precipitação (cauda, área) | 2026 | P2A | média dos postos no pixel | não aprovada (o Brasil não melhora no erro do p99 %: pequeno) |
| escoamento total | 1961–1980 | B2 | vazão 1961–1979 | pronta com aviso em muito úmido |
| escoamento total | 1981–2000 | B3 | bacias novas | pronta com aviso em muito úmido |
| escoamento total | 2001–2025 | B3 | bacias novas | pronta com aviso em muito úmido |
| escoamento total | 2001–2025 | B1 | ANA 2019–2025 | pronta com aviso em muito úmido |
| escoamento total | 2026 | B4 | 240 bacias | pronta com aviso em muito úmido |
| evapotranspiração real | 1961–1980 | T2 | balanço 1961–1979 | pronta com aviso em muito úmido |
| evapotranspiração real | 1981–2000 | T3 | bacias novas | pronta com aviso em muito úmido |
| evapotranspiração real | 2001–2025 | T3 | bacias novas | pronta com aviso em muito úmido |
| evapotranspiração real | 2001–2025 | T1 | balanço 2020–2025 | pronta com aviso em muito úmido |
| umidade do solo 0–5 cm | 2001–2025 | U2 | SMAP 2015–2023 | volta ao atual onde há veto: Norte (r), muito úmido (r) |
| umidade do solo 0–5 cm | 2026 | U1 | SMAP 2026 | não aprovada (o Brasil não melhora no \|viés\| (unidade): neutro) |

## Leitura pela regra da emenda 1 (item 6)

Uma correção é "pronta" no SAB_V2 só se for "pronta" (ou "com aviso") em **todos** os períodos que têm verdade; onde há veto, ela fica sem efeito naquele estrato e período e o motivo fica escrito.

- **Demais variáveis** (temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar, velocidade do vento a 2 m, evapotranspiração de referência): sem mudança no SAB_V2 até o D10; como estão hoje, por período: seção O1 de `pesquisa/resultados_d37/LOCAL.md`.
- **Previsão (F1–F3):** precisa da coleta diária da previsão nos pontos de verdade (≥ 30 emissões).
- **Não coberto** (depende da grade montada): integridade (K17, K19, K26), degraus nas divisas e no tempo (D26, D28), D10 e as passagens 2025 → 2026 → previsão (`registro/FALTA_SAB_V2.md`).
