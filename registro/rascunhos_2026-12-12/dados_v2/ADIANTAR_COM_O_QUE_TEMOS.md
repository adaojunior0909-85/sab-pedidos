# O que dá para adiantar no SAB_V2 com os dados que já temos (12/12/2026, só leitura)

Dados que já temos: INMET convencionais e automáticas, ANA (pluviômetros, telemétricas, vazão), CAMELS-BR, GLEAM 4.3a,
grade do BR-DWGD, SMAP e demais coleções do Earth Engine (só leitura). Lido em: D39 (§3, §4, §7, emendas 1 e 2),
rascunho da emenda 3 do D39, D38 emendas 4 e 5, D40 (rascunho), B14 e B17 do `registro/SAB_V2_DECISOES.md`.

## D38, fase 2 (ordem do item 11 da emenda 4)
| Etapa | (a) roda com o que temos? | (b) espera redes de fora? | (c) pede emenda? |
|---|---|---|---|
| T5b (leitura, GLEAM) | sim | não | não |
| Variáveis do ar | só a parte de 2026 em diante (ERA5-Land calibrado × automáticas do INMET) | o histórico espera o D39 aprovado; a verdade independente são aeroportos, SONDA e BSRN | sim, se pular o histórico e seguir a ordem (desvio declarado) |
| Evapotranspiração real (T4, balanço) | sim (GLEAM, MOD16, CAMELS, ANA) | não | só pela ordem, se o ar ficar para depois |
| Precipitação no histórico (P2, P2A) | sim (postos da ANA não usados) | a lista de estações do BR-DWGD só tira o aviso "pode estar no BR-DWGD"; a regra já diz o que fazer sem ela | não |
| Velocidade do vento a 2 m | não | depende de decisão própria (emenda 5, §3.3: relação com o item 6 continua em aberto) | decisão própria |
| Umidade do solo | sim (SMAP, GLDAS; Cemaden do Zeri como leitura) | não | não |
| Escoamento | sim (CAMELS, ANA) | não | não |
| 2026 no ano inteiro | não | espera 2026 completo (janeiro de 2027) | não |

Cada etapa ainda precisa de código e teste sintético antes (item 10), com "pode" próprio. As que leem o Earth Engine
esperam a cadeia da V1.9 e vão uma por vez. Rodar parte por parte não quebra a regra 5, porque os limites já estão
fixados; o quadro final continua sendo decidido de uma vez (item 12).

## D39 (fase 1, grade própria)
- (a) Com o que temos: controle de qualidade e homogeneidade nas 4 redes já baixadas, como o controle parcial de 11/12.
  Para isso a emenda 3 tem de ser gravada antes, e o rascunho diz que ela espera os downloads, a conferência de Durre
  et al. (2010) e o teste sintético. Esperar os downloads é escolha sua no rascunho, não regra do protocolo.
- (b) A grade e a comparação com o BR-DWGD só rodam depois da aprovação do D39 na rodada única (B14). Nas variáveis do
  ar, a decisão precisa das redes de fora; sem elas, decide a validação cruzada com o aviso "sem verdade independente"
  (emenda 5, §3.3).
- (c) Seguir sem todas as redes pede uma emenda que diga que redes que chegarem depois entram numa rodada nova, pelas
  mesmas regras, com sorteio próprio da rede guardada (como a emenda 12 do D35 fez com o corte de 30/11).

## D40 (fase 2, modelo próprio)
- Nada roda: a forçante é a grade da fase 1 (D39), e o D40 só vale aprovado na rodada única (B17).
- Dá para preparar: fixar os itens PROPOSTA em emenda, compilar o Noah-MP com teste sintético, baixar os mapas de
  terceiros (MapBiomas Solo, GLOBMAP) e sortear os grupos de bacias do CAMELS-BR antes de ver qualquer resultado.

## Só preparar agora, sem rodar contra a verdade das estações
- Código e teste sintético das etapas da fase 2 do D38, na ordem.
- Teste sintético e código do QC, da homogeneidade e da interpolação do D39.
- Conferir os números de Durre et al. (2010) no artigo.
- Rascunho da emenda de redes por etapas do D39 e da linha de desvio da ordem do D38.
- Itens PROPOSTA do D40 e o teste sintético do Noah-MP.

Observação: a emenda 5 do D38 registra que as redes de fora podem ser baixadas por uma tarefa da fila do GitHub, com
"pode" próprio para cada fonte, porque o bloqueio é da rede da conversa e não dos sites. Isso não foi testado.
