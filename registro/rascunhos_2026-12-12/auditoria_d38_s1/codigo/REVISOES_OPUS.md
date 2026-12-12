# Revisões Opus (decisor-sab) da correção do d38.py, 12/12/2026

## 1ª revisão: não vai para commit (2 ❌)
- ❌ contagem de linhas sem dado por grupo faltava nas tabelas de estações e de leitura → corrigido;
- ❌ EMENDA_6_D38_PRONTA.md cortado no item 5 → corrigido (texto igual ao item D do parecer);
- ⚠️ faltavam testes (grupo anual sem dado, aviso de estação sem caso anual, cópia de 11/12 que não sobrescreve) → acrescentados;
- ⚠️ unidade do T5b (mensal) → corrigida;
- ⚠️ ficam para o commit e o registro: aviso de estação inclui resultados além do veto (P38:349 × 357–358); rótulo do T4 sem o MGB;
  B5 rotulado "escoamento total" (já vinha do original); detecção e alarme falso entram por "valem as que o D37 fixou";
- ⚠️ MGB termina em 2014 (e13_mensal.csv.gz; rótulo em d37_resto.py:115–118): o período 2001–2014 não casa com o T3 2001–2018 e a
  consolidação daria "sem decisão"; precisa de regra própria antes da rodada do T4 com o MGB, não de código.

## 2ª revisão: pode ir para commit junto com a emenda 6, quando o repositório estiver livre
Conferência das fontes (do revisor):
- ✅ d38_original.py = HEAD:pesquisa/sab_v2/d38.py (cmp)
- ✅ d38_correcao.diff = diff original → corrigido; d38_ajuste_revisao1.diff = ajuste desta rodada
- ✅ d38_corrigido.py:113–114 (T5b → mm/mês); :61 (UNIDADE_VAR T = mm/ano)
- ✅ d38_corrigido.py:401, 405, 408, 410, 414, 417 (linhas sem dado nas estações, na leitura e no csv extra)
- ✅ d38_corrigido.py:802, 810, 812, 827, 837–841, 852, 853 (testes novos)
- ✅ resultados_d37/T5.md:179 ("Transpiração mensal") e :187 (mm/mês)
- ✅ cascata/v19r.py:461 e 468 (import d38; d38.classificar), assinatura igual
- ✅ EMENDA_6_D38_PRONTA.md:5–16 = PARECER_D38_S1.md:188–199
- ✅ PROTOCOLO_D38_TRATAMENTOS.md: última emenda gravada é a 5 (linha 314)
- ❌ d38_corrigido.py:51: comentário dizia T em mm/mês → corrigido depois (só comentário; sintéticos ok de novo)
- ✅ Sintéticos em /tmp/rev38b: "testes sintéticos ok", saída 0

Depois da 2ª revisão: comentário da linha 51 corrigido e título da emenda 6 posto no formato "## Emenda 6 (...)" das emendas 1 a 5.
SHA-256 do d38_corrigido.py final: 59855b00b591ccf4f9c430e1498fcefd4fdc8514bdf5b1815ddbbc9e809d1493
