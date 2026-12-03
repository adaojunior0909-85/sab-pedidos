# SAB: auditoria ponta a ponta do que ainda vai rodar (02/12/2026, ~13h50 Brasília)

Só leitura: nada foi alterado, commitado ou disparado. Branch `validacoes-2` (HEAD eac1ecd) e `main` (K26). Os 3 testes sintéticos (cascata `testes.py` e `sim.py`, D10) passam aqui; os problemas abaixo estão todos no caminho real (Earth Engine, junções, caches, fila), que o teste sintético não exercita. Foi esse o padrão de hoje: cada correção só foi testada no sintético e o erro seguinte apareceu no caminho real.

## Crítico: vai quebrar ou gastar horas de fila

1. **D10 etapa 2 quebra no ano 2026.** `pesquisa/d10/d10_etapa2.py:145-148`. Dezembro de 2026 não tem ERA5-Land; `mean().rename()` de coleção vazia dá imagem sem bandas, as 4 tentativas falham, o ano 2026 nunca fecha (depois de 1961–2025 prontos), 3 rodadas e `falhou`; a análise nunca roda. Correção: em 2026 só os meses (e dias) até o último dia ERA5 (23/11 no SAB congelado) e testar só 1961 e 2026 antes de soltar.
2. **Exportação que falha é reenviada para sempre.** `pesquisa/cascata/sim.py:250-276` não olha tarefas FAILED; reenvia a cada 2 min, sai com código 3 e a fila zera as tentativas (`rotinas/conferencia/fila.py:505-506`). Foi o que custou 17 h na E2. Vale para E2–E5. Correção: contar FAILED de `SIM_<etapa>_*`; se um dia falhar 2 vezes, sair com código 1 e a mensagem do Earth Engine.
3. **Resolução: correção não testada no Earth Engine, e as próximas fontes têm o mesmo risco.** `pesquisa/sensibilidade_resolucao.py:48-72, 173-195`. Depois do MODIS Terra vêm MODIS Aqua (1 km, 72 meses) e MOD16 (500 m, 72 meses). Com timeout, cada ano custou ~47 min (2 meses pulados); Aqua e MOD16 podem consumir ~1 dia de fila. E agora o ano sem linha fica marcado como feito: a fonte some do RESULTADOS.md sem aviso. Correção: rodar 1 mês de cada fonte antes; repetir por estado (pular só o estado); o resumo listar meses pulados e não dar "irrelevante" a fonte incompleta.
4. **A fila deixa a etapa seguinte rodar quando a anterior falhou.** `rotinas/conferencia/fila.py:394` aceita `falhou` em `depois_de` (a E1 asset começou às 13h05 com a E0 testes `falhou`). Se a E0 testes falhar de novo, a E1 testes roda sem `E0/medidas.csv`: relatório sem "antes → agora" e sem ficha no VEREDITOS. Correção: testes da Ek exigem `resultados_cascata/E{k-1}/medidas.csv` (sair 3 se faltar).

## Alto: resultado errado ou perdido em silêncio

5. **Degrau 2025 → 2026 nunca sai (mesmo tipo do erro do id do dia).** `pesquisa/cascata/testes.py:225-232, 422-437`. As bandas do SAB_V1 chamam `SAB_2025_12_17_pr_mm`; `banda_data` devolve None (conferi). Erro engolido pelo `try`: "2025 → 2026: não deu" em todas as etapas, e CSVs vazios ficam no cache `grandes/cascata/v2/sab_v1_dez2025` (`extrair` grava antes de conferir, 243-258) e vão para o artefato. Correção: aceitar `SAB_AAAA_MM_DD_`, não gravar cache vazio, caso no sintético.
6. **Dias de previsão GFS dentro do teste de 2026.** `dias.json`: 327 dias ERA5 (até 23/11) + 23 GFS (24/11–16/12). `testes.py` mede todos: novembro (7 dias de previsão) entra nos meses com ≥ 28 dias e nas bacias. Parte do veredito da V1.8 seria sobre a previsão. Correção: só `data ≤ 2026-11-23` em `medir_etapa` e `bacias_mensal`.
7. **E4: fator k3 de novembro baixo.** `sim.py:127-134`: escoamento do SAB só nos 23 dias ERA5 ÷ precipitação ERA5 do mês todo disponível na hora (~26–30 dias); vale também para dezembro. Correção: ERA5 só até 23/11.
8. **Estrato "litoral × interior" errado.** `pesquisa/cascata/estratos.py` mede distância até qualquer pixel fora do Brasil: fronteira seca vira litoral. Conferido: Foz do Iguaçu, Uruguaiana, Corumbá, Tabatinga e Ponta Porã saem "litoral" (16–25 km). Correção: distância só ao mar.
9. **Defasagem fixa das estações.** `testes.py:356` (+1 dia nas automáticas) e `:359-362` (0 na ANA), enquanto D24 e D32 escolhem o lag (−1/0/+1) pela correlação. Se diferir, correlação diária e detecção pioram sem motivo (somas mensais quase não mudam). Correção: mesma escolha do D24/D32, e o lag escrito no relatório.

## Médio: tempo perdido e fragilidade

10. **Cada tarefa baixa todos os artefatos:** 33 artefatos, 19,6 GB (`testes.py:188-204`; `d10_etapa2.py:81-98`, que baixa duas vezes). Mais tempo e mais HTTP 503; artefato pulado some em silêncio e o erro aparece depois como arquivo faltando. Correção: baixar só o necessário e falhar claro se faltar um arquivo exigido (ex.: `grandes/d33/vazao_2026.csv`).
11. **Cache sem versão do asset:** se uma etapa for refeita de novo (como a E1 hoje), os testes leem o cache velho (`grandes/cascata/v2/<etapa>`, `bacias.csv`). Correção: versão do asset no nome do cache; apagar o cache da etapa quando `apagar_antigos` apagar algo.
12. **Tentativas zeradas no código 3 e no timeout** (`fila.py:505-506, 583-586`): tarefa sem progresso nunca vira `falhou`. Correção: após N rodadas seguidas sem progresso, `falhou`.
13. **Cada arquivo de estado guarda cópia de todas as tarefas** (ex.: "resolucao rodando desde 25/11", "k26_rodada2 rodando, 5 tentativas"); o painel engana e a cadeia longa continuará vendo a E0 testes `falhou`. Correção: gravar só as tarefas da cadeia.
14. **VEREDITOS.md escrito por duas cadeias ao mesmo tempo:** o último push pode apagar a ficha da outra. Correção: gerar o VEREDITOS depois do `git pull`, a partir dos `E<k>.md`.
15. **K26 rodadas 9–11 (main) dependem de um agendamento que quase não dispara:** só 1 execução agendada em 02/12 (08h49) e 1 em 01/12 (00h53, fora da janela). São as únicas pendentes no main. Correção: disparo manual no main entre 7h e ~15h (3 × ~90 min antes das 20h53). Precisa do "pode".
16. **Nomes dos estados no GAUL sem conferência** (`sim.py:76-83`, `testes.py:308-313`): nome que não casar fica com fator 1 em silêncio; o FAO/GAUL/2015 está obsoleto (aviso no LOG). Correção: exigir 27 estados casados.

## Baixo

17. CONTINUAR_AQUI diz "E1 asset refeito (350/350, ids v2)", mas o estado mostra `cascata_e1_asset` rodando desde 13h05 e o LOG no repositório ainda é o de 01/12. Não confirmado.
18. `sim.py:143`: `.get(d, 1.0)` devolve fator 1 se faltar o dia (o erro original). Trocar por erro.
19. D10 análise: `set(dd.codigo)` recalculado por estação (`d10_etapa2.py:408`), ~15–20 min à toa.
20. E2/E3 refazem a ETo, mas não a evapotranspiração real nem o VPD: dizer isso no relatório.

## O que conferi e está certo

- Id do dia (`ymd`) e `banda_data` para o SAB_SIM; 350 dias congelados, ids únicos.
- Id da bacia: geojson em texto, vazão e `bacias.csv` em inteiro; com a correção de hoje as junções casam (897 bacias no geojson).
- Caminho da E0 testes até as bacias já passou com dados reais; o resto da E0 (bacias → relatório) não tem erro de tipo visível. Caminho da E1+ (comparação com a etapa anterior) lido linha a linha: sem erro de quebra visível.
- Main: só K26 9, 10 e 11 pendentes.

## Para não repetir o retrabalho

Antes de cada cadeia longa, um ensaio real e curto: 1 dia exportado numa coleção de teste do SAB_SIM + testes de 1 mês; D10 só 1961 e 2026; resolução 1 mês por fonte. Isso pegaria em minutos todos os erros de hoje. E toda junção com checagem "não vazia" e erro claro.

Ordem sugerida das correções: 2, 4, 5, 6 e 7 (antes da E2 começar); 1 (antes de redisparar o D10); 3 (antes de a resolução passar do MODIS Terra); 15 (disparo hoje); o resto depois.
