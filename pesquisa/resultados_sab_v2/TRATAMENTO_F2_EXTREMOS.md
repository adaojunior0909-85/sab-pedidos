# Tratamento individual do F2 e dos extremos (D35, emenda 5, itens F e X) (04/12/2026 02:36, Brasília)

687 automáticas do INMET; metade de escolha 342, de conferência 345 (sorteio por região, semente 20261204). **D35 adotado depois de ver os resultados** (emenda 4): pela régua antiga (D24) ficariam o F0 e o X1. Nada foi gravado no Earth Engine.

## F. Fusão com a ANA

F2r: recuo para o F0 em nenhuma região (veto na detecção, metade de escolha).

### Escolha

| Candidato | Passa? | Veredito | Correlação mediana |
|---|---|---|---|
| F2 | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.593 |
| F2o | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.582 |
| F2r | não | não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom) | 0.593 |

**Decisão F (regra fixada antes):** **Nenhum candidato passa na escolha: fica o F0 com aviso.**

## X. Extremos (ajuste: metade de escolha, 2000–2012; medida: metade de conferência, 2013–2026)

| Candidato | Erro do p99: X1 → candidato | Queda relativa | Correlação: X1 → candidato | Veredito D35 | Passa? |
|---|---|---|---|---|---|
| QM | 37.2% → 11.2% | 70.0% | 0.432 → 0.430 | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Norte (|viés| %), Nordeste (|viés| %), Centro-Oeste (|viés| %), Sudeste (|viés| %), Sul (|viés| %), semiárido (|viés| %), subúmido seco (|viés| %), subúmido úmido (|viés| %), úmido (|viés| %), muito úmido (|viés| %) | não |
| QMc | 37.2% → 31.6% | 15.2% | 0.432 → 0.432 | entra | sim |
| LOCI | 37.2% → 16.4% | 56.0% | 0.432 → 0.402 | entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: Norte (|viés| %), Centro-Oeste (|viés| %), subúmido úmido (|viés| %) | não |

**Decisão X (regra fixada antes):** **Entra o QMc.**

Quadros completos por estrato: `TRATAMENTO_X_<candidato>.csv` e `TRATAMENTO_F2_conferencia.csv`.

