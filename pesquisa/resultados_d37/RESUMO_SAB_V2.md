# Resumo do teste de aprovação do SAB_V2 (D37) (06/12/2026 16:29, Brasília)

Protocolo: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (regras fixadas antes de rodar). "Atual" = SAB_V1 como é entregue hoje; "SAB_V2" = com o pacote de correções. Valores na unidade e a diferença; detalhe completo em `pesquisa/resultados_d37/`. Só leitura: nada foi gravado no Earth Engine.

## Quadro final (métrica principal de cada variável, Brasil, mediana por unidade)

| Variável | Teste | Verdade e período | Métrica | Atual | SAB_V2 | Diferença (IC 95%) | Situação | Recomendação |
|---|---|---|---|---|---|---|---|---|
| precipitação (base de 2026 e da previsão) | P1 | automáticas do INMET | |viés| % | ⏳ | ⏳ | rodando na fila | — | — |
| precipitação (base de 2026, cauda) | P1 | automáticas do INMET | erro do p99 % | ⏳ | ⏳ | rodando na fila | — | — |
| precipitação (histórico BR-DWGD) | P2 | pluviômetros da ANA | |viés| % | ⏳ | ⏳ | rodando na fila | — | — |
| precipitação (histórico, cauda) | P2 | pluviômetros da ANA | erro do p99 % | ⏳ | ⏳ | rodando na fila | — | — |
| escoamento total | B1 | vazão da ANA 2019–2025 | KGE | 0.130 | 0.690 | +0.560 (+0.504 a +0.602) | melhora | pronta com aviso em muito úmido |
| escoamento total | B2 | vazão do CAMELS 1961–1979 | KGE | 0.004 | 0.675 | +0.671 (+0.631 a +0.723) | melhora | pronta com aviso em muito úmido |
| evapotranspiração real | T1 | balanço das bacias 2020–2025 | |viés| % | 11.202 | 5.505 | -5.697 (-6.956 a -4.494) | melhora | pronta com aviso em muito úmido |
| umidade do solo 0–5 cm | U1 | SMAP L3 2026 | |viés| (unidade) | 0.0631 | 0.0537 | -0.0082 (-0.0145 a -0.0023) | melhora | volta ao atual onde há veto: Norte (r), muito úmido (r), úmido (r) |

- Demais variáveis (temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar, velocidade do vento a 2 m, evapotranspiração de referência): **sem mudança no SAB_V2** até o D10; as métricas atuais estão na seção O1 de `pesquisa/resultados_d37/LOCAL.md`.
- **Não coberto por este teste** (depende da grade montada): integridade (K17, K19, K26), degraus nas divisas e no tempo no histórico (D26, D28), D10 e a passagem 2025 → 2026 (`registro/FALTA_SAB_V2.md`).

Ainda rodando na fila: P1, P2. Este resumo se refaz quando terminarem.

---

(Detalhe: `pesquisa/resultados_d37/LOCAL.md`)
