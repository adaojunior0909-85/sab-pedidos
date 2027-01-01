# Escolhas feitas no lugar do responsável, pela opção recomendada

Lista única, criada pela regra 0e do CLAUDE.md (nº 524), a partir da mensagem dele: "Adicione que qualquer decisão futura seja da forma automática exceto gravar a versão final, pois irei dormir e quero que continue mas sempre com as decisões recomendadas" (28/12/2026, 00:06:58 UTC). A mais nova em cima. Vale o registro de cada número no `registro/SAB_V2_DECISOES.md`. Nada aqui é o "pode gravar" do V2.

| nº | O que era | Opções | Escolhida (a recomendada) | Motivo | Como desfazer |
|---|---|---|---|---|---|
| 568 | Quando corrigir a coordenada de Paratinga (83238); o texto dele dizia "na grade final" | na rodada nova; já, parando a validação cruzada | rodada nova, com a altitude do relevo | regra 5 e nº 525: mudar agora refaz leitura, camadas, covariáveis e P7 | "pode" próprio para parar a rodada e refazer as etapas |
| 545 | Ano das estações "completo" (rotina diária, item 8) | média dos 5 anos anteriores menos 10% por região; outro número | média menos 10% (convenção, sem fonte) | é o ponto de partida do texto; fixado antes de contar 2026 | trocar o número antes da primeira troca anual |
| 545 | Janela do dia do provisório (item 7) | ramo A: a da grade (JD-1); ramo B: como hoje (D20) | essa separação por ramo | precipitação 10 a 10 UTC na grade própria; variáveis do ar 0 a 24 UTC (JD-1) | mudar antes de ligar a rotina |
| 545 | Pontos em que a grade ainda piora, no ano corrente (item 4) | provisório contra o BR-DWGD com aviso; esperar | provisório com aviso | segue a escolha 1a dele; quais pontos sai do quadro final | mudar antes de ligar a rotina |
| 545 | Régua da troca anual (item 3) | rede guardada e redes independentes, regra do D39 §4; contra o BR-DWGD | rede guardada e independentes | não esperar o autor do BR-DWGD | mudar antes da primeira troca anual |
| 544 | Travas do bucket que faltavam | escrever; esperar | escrever | pedido no nº 531; nada é criado nem enviado | tirar o código |
| 533 | Estimativa do bucket sem tamanho real | medir na montagem; estimar | medir | ele vê a estimativa antes de subir | não usar a coluna |
| 532 | Como montar as unidades da parte B | PB-1 a PB-7; esperar | PB-1 a PB-7 | fixar antes de ver o V2 | nova nota antes de a comparação rodar |
| 531 | Código do bucket antes de o bucket existir | escrever já, travado; esperar | escrever já | não cria nem envia nada | deixar a trava ligada |
| 530 | Montagem sem fila | escrever já, sem ligar; esperar | escrever já | adianta sem gastar nem gravar | não ativar os arquivos da fila |
| 529 | Rodada final não cabe em 360 min | em cinco etapas; num trabalho só | em etapas | só muda a execução | não criar o PEDIDO_FINAL.json |
| 528 | Definir "mês copiado" (nº 498) | com mínimos de 5 dias e 5 valores; sem mínimos | com os mínimos | não contar sensor parado nem período seco | mudar os mínimos antes do quadro final |
| 527 | Limites físicos da montagem | manter; rever | rever antes de ver resultado | ponto 1 da auditoria de 26/12 | voltar os limites anteriores antes da montagem |
| 526 | A validação cruzada tinha falhado (nº 505) | repetir uma vez; parar | repetir uma vez | as causas foram corrigidas com teste (nº 507, 518, 519 e 521), e a ida "covariáveis" terminou bem, com o tempo e a memória cabendo | cancelar a rodada no GitHub; nada foi gravado no Earth Engine |
| 525 | Coordenada de nove postos da ANA em dúvida | a da ANA; a do GHCN-Daily; tirar os nove | a da ANA, com aviso no quadro final | a outra não foi provada por documento; mudar agora refaz as marcas do CHIRPS, o banco e as idas | trocar ou tirar numa rodada futura, com a conta refeita |
| 525 | Meses que o CHIRPS usou, na escolha de dentro do método com satélite | ficam; saem | ficam, com o limite declarado | a escolha de dentro não dá vantagem ao satélite na decisão, que já é sem esses meses | passar as marcas à escolha de dentro e refazer as idas e a validação cruzada |
| 525 | Cópia de série com um dia de diferença | contar e declarar; tirar | contar e declarar | tirar seria regra nova na conta; até 1 km a cópia não deixa a validação otimista | regra própria numa rodada futura |
| 523 | A ida "covariáveis" tinha parado (nº 516) | repetir uma vez; parar | repetir uma vez | a causa foi corrigida com teste (nº 518) | não se aplica: nada foi gravado no Earth Engine |
| 522 | As camadas prontas deixaram de servir, porque o código da conta mudou (nº 518, 519 e 521) | refazer; não seguir | refazer | sem isso, a validação cruzada não parte | não se aplica: nada foi gravado no Earth Engine |
| 521 | A anomalia da precipitação passava da memória | mudar só a execução; dividir em mais pedaços | mudar só a execução | a saída é a mesma, bit a bit, com dados inventados | voltar ao código do nº 519 e refazer as camadas; o estouro de memória volta |
| 520 | Código da rotina diária do SAB_V2 | escrever já, desligado; esperar | escrever já, desligado | a rotina do SAB_V1 acaba em 31/12/2026 | deixar desligado; tirar o código (commit 5ff799f3) só com o "pode" dele |
| 548 | Texto da coluna Tipo_Dado no V2 | os mesmos textos de hoje, conforme a fonte do dia; texto novo para o V2 (rascunho nº 458) | os mesmos textos de hoje (Historico_Observado, Provisorio_ERA5, Previsao_GFS) | quem já usa o arquivo não precisa mudar nada | mudar o mapa de textos no sab_pedido.py antes de ligar o V2 |
| 519 | O variograma estouraria o tempo da validação cruzada | usar só as estações da variável; dividir em mais trabalhos | usar só as estações da variável | mesmo resultado nos testes e na revisão, com dados inventados, em menos tempo | voltar ao código do nº 518 e refazer as camadas; o estouro de tempo volta |
| 518 | Medida que a correção da data leva para 01/01/2026 | tirar o dia; ler 2026 no banco | tirar o dia (no máximo 1 dia por série de precipitação) | a primeira gravação vai até 31/12/2025 | ler 2026 no banco (cerca de 22 h) e refazer as idas |

As escolhas de 26 e 27/12/2026, antes do nº 518, estão no topo do `registro/SAB_V2_DECISOES.md`, do nº 495 em diante.
