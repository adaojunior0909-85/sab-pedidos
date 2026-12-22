# D39: o que falta para a fase 1 poder rodar (lista de leitura, 13/12/2026)

> [nota de 21/12/2026, auditoria para a passagem de conta] lista de 13/12, superada; a de hoje está no §3 da `registro/PASSAGEM_2026-12-21_NOITE.md`.

**Só texto.** Não grava nada no protocolo nem no registro; nada foi baixado nem rodado. Autorização: "Pode escrever, só como arquivo de texto em pesquisa/resultados_d39/ no validacoes-2 ... a lista exata do que falta para o D39 poder rodar" (13/12). Fontes: `PROTOCOLO_D39_GRADE_PROPRIA.md` (§2b.1, §3, emendas 1 e 2, nota de auditoria), `resultados_d39/RASCUNHO_EMENDA3_D39.md`, `registro/ESTADO_DOWNLOADS_2026-12-12.md` (17h43 de 12/12). **Não conferido hoje:** o estado atual dos downloads no Drive; o resultado de qualquer teste de resolução (não existe; ver §4). **Conferido em 14/12/2026:** os números de Durre et al. (2010), no artigo (PDF trazido pelo responsável; ver §3).

## 1. Ordem de dependência (cada passo pede "pode" próprio; o 5 só depois da aprovação do D39 na rodada única)
1. Downloads e fichas das redes (§2b.1, seção 2 abaixo).
2. Conferir no artigo os números de Durre et al. (seção 3 abaixo). Feito em 14/12/2026: o artigo foi lido (PDF trazido pelo responsável); itens 2 e 4 corrigidos, itens 1 e 3 conferidos (Tabela 1).
3. Teste sintético (seção 4 abaixo), escrito **antes** do código.
4. Gravar a emenda 3 (limites do controle de qualidade) no protocolo e no topo do `SAB_V2_DECISOES.md`: depende de 1, 2 e 3 e de "pode" próprio.
5. Emendas dos demais limites do §3 (homogeneidade, Angström, vento, interpolação), a janela do dia e as definições de umidade relativa e vento (pendências 2 e 3 do `PADRAO_NOMES_SAB_V2.md`, cada uma com decisão própria).
6. Código, com teste antes e revisão do decisor-sab item por item antes do commit (qualquer ❌ = sem commit).
7. Execução por partes na fila do GitHub, Earth Engine só leitura, só depois da aprovação do D39 (B14, etapa 1 da rodada única).
8. Teste de resolução 0,1° × 0,05° por variável (emenda 1) e as etapas 1 a 7 do §3.
9. Gravação no Earth Engine só com "pode gravar", depois de fechados o formato e a cota (B9: 28.114 de 50.000 assets e 114,99 de 268,44 GB usados em 11/12).

## 2. Downloads do §2b.1: estado registrado em 12/12 17h43 e o que falta
"Alcança" = se o host está na lista de hosts permitidos desta sessão (não testei; não baixei). Hoje os arquivos vêm do computador do responsável para o Drive.

| Fonte | Estado registrado | Tamanho | O que falta | Alcança |
|---|---|---|---|---|
| INMET convencionais e automáticas (histórico) | guardado na Release `pacotes-2026-12-11` | — | trocar o id das automáticas 2026 no código (d24, d10) pelo arquivo `2026 até 30-11-2026.zip`; pede "pode" | sim (GitHub); site do INMET: não está na lista |
| INMET automáticas 2026 até 30/11 | subido ao Drive | 90.261.887 bytes | automáticas de dezembro, quando houver | não listado |
| ANA Hidroweb e telemetria | histórico guardado (Release `pacotes-2026-12-11`) | — | telemetria atual não consta nesta lista; não conferido | não listado (só `www.gov.br`) |
| CEMADEN | pedido protocolo 01217.009278/2026-17, **não aparece** em "Meus pedidos" nem no Gmail da UTFPR | — | conferir a resposta em 21/12/2026 | não listado |
| SGB/CPRM | sem registro de download | — | decidir se entra e baixar | não listado |
| Estaduais (DAEE, IAC, IDR-PR, EPAGRI, Emater-RS, FUNCEME, AESA, EMPARN, APAC, INEMA, IGAM, INCAPER, SEMARH, SEMAR-PI, SIMEHGO e outras) | **sem registro de download** (só o GHCN e o INMET/ANA foram feitos); Agritempo e Simepar abandonados em 12/12 09h22 | — | levantar quais têm rede aberta, ficha e download | `www.parana.pr.gov.br` e `seti.pr.gov.br` estão na lista; os demais não |
| GHCN-Daily (NOAA) | baixado e subido: 5.990 arquivos | 0,21 GB | nada | — |
| GHCNh (NOAA, horário) | baixado: 1.226 arquivos; upload ao Drive terminou segundo o responsável | ~49,6 GB | conferir a contagem final no Drive (esperado 1.226 / ~49,7 GB) | `ncei.noaa.gov` não listado |
| SONDA (INPE) | baixado e subido: 161 arquivos, 21 estações | 1,02 GB | nada | — |
| BSRN (PANGAEA) | subido ao Drive: FLO, SMS, PTR (3 estações) | 149,4 + 79,3 + 80,9 MB | nada; **só no Drive** (redistribuição proibida) | — |
| Torres de fluxo LBA v2 (ORNL DAAC) | baixado e subido: 9 torres | 2,02 GB (38 arquivos) | apagar `cookies.txt` do Drive e do disco local; hash das torres que repetem tamanho | — |
| AmeriFlux/FLUXNET no Brasil | sem registro | — | decidir se entra | não listado |
| REDEMET (METAR) | chave `REDEMET_API_KEY` guardada como segredo do repositório | — | só se faltar aeroporto no GHCNh (comparar as listas); script no repo e "pode" | não listado |
| NASA POWER | teste de 12/12 aprovado (16 parâmetros); download completo feito localmente: 2.063 arquivos, 6,03 GB; upload ao Drive em curso (1.685 de 2.063 às 19h38 de 12/12) | 6,03 GB | upload até 2.063 arquivos; **só então apagar a cópia local**; registrar a regra de comparação por célula antes de olhar | não listado |
| BR-DWGD (estações, Xavier/UFES) | subido ao Drive: 7 arquivos, 1,76 GB, com o prefixo "Cópia de" | 1,76 GB | tirar o "Cópia de" dos nomes, só se o código esperar o original | — |
| LABREN, piranômetros das automáticas do INMET | sem registro à parte (os do INMET vêm com as automáticas) | — | LABREN: decidir | não listado |
| Redes privadas e cidadãs | sem registro | — | só entram se passarem no §2b.3 (camada C) | — |

Também falta o `REPROVADOS.csv` completo (§2b.4): hoje só existe o parcial de precipitação, `qc_2b2/REPROVADOS_PARCIAL.csv`, com os critérios (1) coordenada, (2) duplicatas e (5) tamanho mínimo provisório. Faltam as variáveis do ar.

## 3. Números de Durre et al. (2010, *J. Appl. Meteor. Climatol.* 49:1615) conferidos no artigo em 14/12/2026 (antes de gravar a emenda 3)
O rascunho os escreveu de memória e os marcou "[literatura, a conferir]". Se o artigo disser outro valor, vale o do artigo.
1. **Precipitação diária máxima possível: 1.828,8 mm** (recorde mundial) como faixa que reprova (rascunho §4, linha 139); **conferido no artigo em 14/12/2026 (Tabela 1)**. A verificação pelas vizinhas acima de 300 mm é proposta, não do artigo.
2. **Dois testes de temperatura do Durre (2010), conferidos no artigo em 14/12/2026:** (a) consistência interna iterativa (Tabela 3 e apêndice A): máxima abaixo da mínima do mesmo dia, do anterior ou do seguinte em mais de 1 °C; em cada volta é reprovado o valor com mais inconsistências (§5); (b) amplitude defasada (Tabela 3): máxima do dia ≥ a maior mínima do dia anterior, do mesmo dia e do seguinte + 40 °C; são reprovadas a máxima do dia e as mínimas dos três dias.
3. **Linha reta: ≥ 20 dias seguidos com o mesmo valor** (precipitação diferente de zero; temperatura máxima e mínima): o trecho inteiro reprovado (§6); **conferido no artigo em 14/12/2026 (Tabela 1)**. Para umidade relativa, vento e radiação o limite de 20 dias é proposta, porque Durre não cobre essas variáveis.
4. **Precipitação diária contra as vizinhas** (Durre 2010, apêndice C, conferido em 14/12/2026): raio de 75 km, 3 a 7 vizinhas, defasagens −1/0/+1 dia; limite = −45,72·ln(Δrank) + 269,24 mm; sem ranks vale 269,24 mm (não é percentil).
Marcadas como [proposta] (escolhidas pelo responsável em 12/12 02h34, não do artigo): as demais faixas físicas, o limite de 5 desvios robustos nas vizinhas, o limite mensal ln 2, o status 3 e 4 da ANA fora da série. O artigo (Durre et al. 2010) foi lido em 14/12/2026 a partir do PDF trazido pelo responsável; o PDF está no upload da sessão, não no repositório.

## 4. Teste sintético a escrever (PROPOSTA de conteúdo; o protocolo só exige "teste sintético antes", D39:4 e D39:223)
Série e campo inventados, com resposta conhecida, rodando sem Earth Engine e sem dado real:
1. **Controle de qualidade:** plantar erros de cada regra da emenda 3 (fora da faixa, Tmin > Tmax, os dois testes de temperatura do §3 item 2 (consistência interna iterativa: máxima abaixo da mínima do mesmo dia, do anterior ou do seguinte em mais de 1 °C, com valores dentro e fora da borda de 1 °C; amplitude defasada: máxima ≥ maior mínima de −1/0/+1 dia + 40 °C, com a borda em 40 °C, reprovando a máxima e as três mínimas), linha reta de 19 e de 20 dias, precipitação contra as vizinhas do §3 item 4 (limite em mm = −45,72·ln(Δrank) + 269,24, com um valor logo abaixo e outro logo acima do limite, e o caso sem ranks, 269,24 mm), anomalia acima de 5 desvios robustos, mensal fora de ln 2, status 3 e 4 da ANA) e conferir que só os de fato errados são reprovados, incluindo a borda (19 × 20 dias).
2. **Homogeneidade:** degrau conhecido (Pettitt e SNHT) e verificar que o degrau é achado e que série sem degrau não é cortada.
3. **Radiação (Angström) e vento (10 m → 2 m):** coeficientes conhecidos recuperados.
4. **Interpolação:** campo conhecido, estações sorteadas; erro da grade a 0,1°, a 0,05° e pela normal mais anomalia (emenda 1) contra o campo verdadeiro.
5. **Validação sem vazamento:** a rede guardada, sorteada antes, **nunca** entra na grade; uma estação fora e blocos de 1°.
6. **Regra de decisão:** IC 95% e Holm acertam o lado em casos com melhora, empate e piora conhecidos.
7. **Janela do dia:** 10 UTC de D−1 a 10 UTC de D para a precipitação, 0–24 UTC para as variáveis do ar (escolha de 12/12 02h34, ainda rascunho).
O teste não existe ainda; precisa de revisão do decisor-sab item por item.

## 5. O que este arquivo NÃO é
Não é decisão. Não muda o protocolo nem o registro. Não autoriza baixar, rodar nem gravar nada.
