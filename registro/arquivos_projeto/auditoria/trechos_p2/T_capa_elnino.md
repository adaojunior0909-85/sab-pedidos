## Trecho "capa com El Niño" (parte 2, depois de ~01/12; janela de dados 25/10–23/11)
- Proposta do Claude (página nova / capa): linha "como ler" sob cada mapa; caixa "Agora" com tabela por região: 2026 × "El Niño fortes do passado"; linha de contexto do RONI.
- REGRA fixada antes: "ano de El Niño forte" = ano 1961–2025 com RONI do mês central da janela ≥ +1,5 °C; mesma janela e mesmos dias do ano. Resultado: 1982, 1991, 1997, 2015 (em dezembro entra 2009); 2023 não chega a "forte" pelo RONI.
- → INCONSISTÊNCIA: a linha de contexto aparece como "RONI +2,0 °C em setembro de 2026" na proposta e "+2,3 °C em setembro" na implementação. Nas notas da parte 2 (D19, rodada 2 real) ASO/2026 RONI = +2,0 (ONI +2,5). Conferir qual valor está no painel/página.
- "Checagem da grade" (emenda 5): anomalia de 2026 é real; 4 fontes independentes confirmam. Campanha e sul do RS: El Niño forte costuma trazer muito mais precipitação, em 2026 aconteceu o contrário; Norte segue o padrão (mais seco).
- A tabela-exemplo da proposta ("Norte −43%, Sul +16%") era ilustrativa; não usar como dado.
- RONI na capa: primeiro ligado a uma tabela do D19 gerada uma vez (ficaria parada em setembro) → corrigido para serie_roni() (CPC oficial + estimativa do SAB nos meses não publicados). Atualização diária às 17h37; RONI mensal (rotina do dia 11).
- Versão enxuta pedida pelo usuário ("didático mas direto"): "como ler" em 1 linha; cores marrom/verde (precipitação) e azul/vermelho (temperaturas); marca "fora do padrão" só se sinais opostos e ambos ≥ 10% (precipitação) ou ≥ 0,5 °C (temperaturas) — regra fixada.
- Claude: link para colar no Apps Script só depois de a auditoria passar.
