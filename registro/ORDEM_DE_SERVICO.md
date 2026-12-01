# Ordem de serviço: testes a escrever (autorizados pelo responsável em 30/11 e 01/12/2026)

O responsável pediu: "execute tudo no GitHub e depois só analisamos os resultados; faça todas as opções possíveis".
Rodar no GitHub não gasta tokens; escrever cada script gasta, uma vez. Esta é a lista para escrever, de uma vez, na
ordem. Para cada item:
- teste sintético antes;
- tarefa na fila (`so_disparo`), disparada em seguida;
- saída em `pesquisa/resultados_*/`, com uma seção "## Decisão" (ela entra sozinha no `registro/RESUMO_RESULTADOS.md`);
- regras do `CLAUDE.md` (regra 0: o disparo destes itens já está autorizado; gravar no Earth Engine, nunca).

| # | Teste | O que fazer | Regra (já fixada) |
|---|---|---|---|
| 1 | D25, teste final integrado | Simular o pacote (V1.8 + T2 + U0T + E3 + R2 com a escada do semiárido) em 2026 e na previsão, SÓ LEITURA (motor do sab-motor em modo simulação, PR #4). Rodar de novo, sobre os dados simulados, os testes que usam 2026 (precipitação e vento × estações, escoamento × vazão da ANA 2026, ET real × balanço, umidade × SMAP 2026, balanço hídrico). Conferir o R2 no Parnaíba e no Nordeste ocidental. | As regras de cada protocolo, sem mudar. Se algum resultado mudar de lado, vai ao resumo antes de qualquer gravação. |
| 2 | D24-A, D17 X2c | Extremos de precipitação com o total do mês conservado × estações automáticas do INMET 2000–2026 (ZIPs anuais no Drive, pasta "SAB INMET"; ids pelo conector do Drive) | `pesquisa/PROTOCOLO_D24_SEGUNDA_CHANCE.md`, item A |
| 3 | D24-B, D21 F1/F2 | Fusão com pluviômetros × INMET automáticas 2000–2026 + telemétricas da ANA 2026 | D24, item B |
| 4 | D23 emenda 1 | SAB × ERA5-Land, GLDAS 2.0/2.1, CHIRPS, IMERG, PERSIANN e NASA POWER nas 626 estações do INMET, 1961–2026 (cada base no seu período; 2026 à parte), diário e mensal | Emenda 1 do D23: tabela por base, variável, região e década |
| 5 | D22 B1/B2 | Balanço hídrico com as variáveis já corrigidas (E3, R2, T2, U0T) | Protocolo D22 |
| 6 | Estatísticas | Levar D12, D13, D14, D17, D21, D22, D23 e os V4 ao `registro/ESTATISTICAS.md`, diário e mensal, com 2026 à parte; sempre o valor junto com a diferença | — |

Já rodando ou prontos no GitHub (01/12): `d12_opcoes` (6 opções do escoamento treinado, exploratório) e `agua` (de
novo, com o erro já corrigido). A `resolucao` anda devagar sozinha (o MODIS estoura o tempo em alguns meses e ela pula).
