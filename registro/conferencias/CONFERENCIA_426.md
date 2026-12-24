# Conferência das fontes do nº 426 (decisor-sab, 24/12/2026)

Revisão antes do commit: 1 ❌ e 5 ⚠, todos corrigidos com o texto da revisão antes do envio.
- ❌ A nota da evapotranspiração de referência dizia que, onde fica o BR-DWGD, valia a do autor. Pela sua escolha ET-1, ela é recalculada pela FAO-56 com as variáveis do BR-DWGD. Corrigido.
- ⚠ Quando escrever a regra da comparação; texto da pendência da radiação; tratamento individual antes do BR-DWGD; de onde vem o vento em 1961–2025; origem da auditoria e resultado da revisão. Corrigidos.

| Fato | Fonte | |
|---|---|---|
| 8 bandas da grade; na precipitação, "fica o BR-DWGD como está, com aviso e o ponto pendente" | `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` l.709-717 | ✅ |
| BR-DWGD só "se ainda piorar", depois dos passos 1 a 4 | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` §5; D38 l.709-717 | ✅ |
| ET-1: recalculada pela FAO-56 com as variáveis do BR-DWGD | PROTOCOLO_D39 l.1349-1350; redação na l.1380 | ✅ |
| Usar as variáveis entregues "foi descartado"; a ET-2 (a do autor) não foi a escolhida | PROTOCOLO_D39 l.1355 | ✅ |
| Código igual à ET-1 | `pesquisa/sab_v2/brdwgd_d39.py` l.16 e 210-218 | ✅ |
| Vento do Sul como o autor publica; o ajuste do Centro-Oeste fica | PROTOCOLO_D39 l.1754-1764; SAB_V2_DECISOES l.41 (nº 407) | ✅ |
| Vento × 0,825: "2026 NE +23%" | `pesquisa/PLANO_SAB_V2.md` l.36 | ✅ |
| × 0,928 e × 0,923: "2026 N +5,5%, NE +8,7%" | PLANO_SAB_V2 l.37 | ✅ |
| Regra de 30/11: "radiação ≤ céu claro" | PLANO_SAB_V2 l.116-119 | ✅ |
| A grade só conta a radiação acima do céu claro | `pesquisa/sab_v2/grade_d39.py` l.30-31, 704 e 708 | ✅ |
| Krigagem, altitude e anomalia: radiação só ≥ 0 | `krigagem_d39.py` l.37-38; `gradiente_d39.py` l.67-72; `anomalia_d39.py` l.86-94 | ✅ |
| Leitura do nº 343 confirmada "(rever)" | PROTOCOLO_D39 l.1541 e 1549; SAB_V2_DECISOES l.99 (nº 377) e l.167 (nº 343) | ✅ |
| Seção D, item 3: quadro V1 × V2 por variável, região, clima e década. Vazão e balanço vêm do seu "pode" | SAB_V2_DECISOES l.1292-1298 | ✅ |
| O quadro final da fase 1 é das 8 bandas da grade | PROTOCOLO_D39 l.204-210 e l.1489 (QF-6) | ✅ |
| Notas da A2 | SAB_V2_DECISOES l.1151, 1152, 1155 e 1156 | ✅ |
| Diário | `registro/DIARIO_SAB.md` l.859, 860 e 1291 | ✅ |
| Auditoria "da V1.5 à V1.9" | relatada na conversa; sem arquivo no repositório | ⚠ |

Fora deste "pode", só aviso: a linha do vento na A2 ainda diz "os 3 degraus" (desde o nº 407, só o do Centro-Oeste é corrigido), e a lista única ainda mostra a primeira ida como a fazer.
