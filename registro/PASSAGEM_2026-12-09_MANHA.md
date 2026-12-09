# Passagem de 09/12/2026, manhã (~09h30 Brasília): configuração de modelos do Claude

Conversa: `session_01SALJFfYZ1BEs7xgxxdGtoj`. É curta e **não** mexe na ciência do SAB. O estado da V1.9, do D37 e da fila
está em `registro/PASSAGEM_2026-12-09.md` (outra conversa, 03h).

## O que foi feito (todos com "pode" do responsável)
- Criados `.claude/settings.json` (Sonnet, esforço médio, advisor Opus, compactação 200000), `.claude/agents/decisor-sab.md`
  (subagente Opus, esforço alto, só lê) e `.claude/hooks/palavras_decisao.py` (gancho que manda assunto de decisão ao
  `decisor-sab`). Commit 9908c47e no `validacoes-2`; PR #35 para a `main` (juntado pelo responsável).
- Palavras "auditoria" e "auditar" incluídas no gancho. Push no `validacoes-2`; PR #36 aberto, **esperando o responsável juntar**.
- Auditoria do D38 delegada ao `decisor-sab` (só leitura); **resultado ainda não chegou** quando esta passagem foi escrita.

## Decisões do responsável (palavras e horário)
| Quando | Palavras | O que virou |
|---|---|---|
| 09/12 ~09h | "PODE [...] criar os 3 arquivos [...] commit e push no validacoes-2 e abrir PR para a main" | itens acima, PR #35 |
| 09/12 ~09h | "pr ativado" | PR #35 juntado |
| 09/12 ~09h | "para palavra auditoria tambem?" / "sim" | PR #36 |
| 09/12 ~09h | "faça a auditoria do D38" | `decisor-sab` chamado à mão |
Nenhuma decisão científica: `SAB_V2_DECISOES.md` **não** foi alterado.

## O que está rodando
- Só o subagente da auditoria do D38 (nesta conversa). Fila e cadeias: ver `registro/PAINEL_FILA.md`.

## O que falta
- Responsável juntar o PR #36.
- Entregar ao responsável o resultado da auditoria do D38 e, se ele quiser, registrá-lo (precisa de novo "pode").
- Abrir uma conversa **nova dentro do repositório** para o gancho e o `settings.json` valerem desde o início.

## Erros a evitar
- O gancho **não dispara** em sessão já aberta (testado: frase com "auditoria" não gerou aviso); só em sessão nova.
  Em sessão antiga, chame o `decisor-sab` à mão.
- Já existia `PASSAGEM_2026-12-09.md` de outra conversa: confira `ls registro | grep PASSAGEM` antes de gravar, para não sobrescrever.
