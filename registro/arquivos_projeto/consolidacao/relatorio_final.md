# SAB: o que foi feito, auditoria das decisões e o caminho até a V1.8 e o SAB_V2

**Como li.** Li de forma literal a conversa de início (exceto as mensagens 83 a 90, cobertas pelo registro) e a parte 1 inteira, de 25/11 até a migração de 29/11. A parte 2 tem cerca de 450 mensagens (29/11 20h até 01/12 noite). Li literalmente o começo (29/11 noite), vários blocos do meio (30/11 e 01/12) e o fim. O que ficou entre esses blocos conferi pelo registro do GitHub, que anota cada ação: `CONTINUAR_AQUI.md`, `ANDAMENTO.md`, `AUDITORIA_PROJETO.md` e `CLAUDE.md`, no branch `validacoes-2`, até o commit 91a2bab (02/12, 17h58 de Brasília). As notas brutas estão em `/mnt/project-files/consolidacao/notas_sessoes.md`. Esta leitura não alterou nada.

**Estado em uma frase.** Nada da V1.8 foi gravado: 2026 segue na V1.7. O histórico 1961–2025 segue intocado. A V1.8 virou um pacote com todas as correções de 2026, que espera a cascata de simulação (E1 a E5) e as suas decisões. O SAB_V2 está autorizado e em montagem.

## 1. O que foi feito e finalizado

### Banco e motor
- A V1.7 está em produção, e a K26 confirma 0 pixel-dias de radiação igual a zero no litoral. O motor da noite gravou 27, 28 e 29/11. Em 01/12, às 8h53, ele foi disparado à mão em modo gravar, com o seu "pode rodar", porque estava atrasado de 8 a 9 h.
- A K26 de 2026 rodou inteira (rodadas 1 a 11, até 02/12). A falha que repetia a tarefa desde 27/11 era um arquivo acima de 100 MB, e foi corrigida com compressão .gz. Padrão das rodadas: C falha (escoamento acima da precipitação), A3 e B em atenção.
- A K16 v8.1 foi aprovada em 30/11.

### Verdade de chão (protocolos congelados antes dos dados)
| Teste | Resultado |
|---|---|
| D1 (1.279 pluviômetros estáveis da ANA) | A precipitação do BR-DWGD está certa. As outras bases ficaram 7 a 11% abaixo desde 2020. |
| D3 (rede de pluviômetros) | A mudança da rede não explica o salto. |
| D5 (1.964 pluviômetros ANA, 2026) | V1.7: Brasil −5,1 pontos, Nordeste −15,8, Centro-Oeste −11,6. A V1.8 corrige, mas passa do ponto no Norte (+5,3) e no Sudeste (+9,1). Daí o fator 1 nessas duas regiões. |
| D6 (651 automáticas do INMET, 2026) | Tmax, Tmin, umidade e VPD ficam dentro da tolerância. Há desvio na radiação do Norte (+6,4%) e no vento do Nordeste (+23%). |
| D6C (convencionais) e D6-H (2010–2024) | O histórico não tem degrau em nenhuma variável, então não se corrige. |
| D7 | A V1.9 (fatores mensais) foi reprovada. |
| D32 (45 telemétricas ANA, Sul, 2026) | A V1.8 se confirma no Sul: soma −5,5% → +4,2%. |
| D33 (Parnaíba) | O veto do Parnaíba ao M2 não se sustenta. |

### Correções escolhidas pelos testes
- **D9, E3:** escoamento superficial = precipitação × k do mês.
- **D11, R2:** fator do subsuperficial limitado a [0,5; 2].
- **K26 rodada 3:** passou o vento "era_hora/variância".
- **D13 etapa A:** a umidade do solo precisa de correção, porque a previsão GFS fica no teto em cerca de 50% dos dias.
- **Ficaram como estão:** D19 (RONI estimado), D20 (janela 12–12 UTC) e o nível de 2026 do D15.

### Simulação da V1.8 revista
Ela foi rodada duas vezes, em 29/11 e em 30/11, sem gravar nada, e passou em todos os critérios. A precipitação ficou a −0,1 ponto dos pluviômetros no Brasil. O salto da Tmax na emenda com o GFS caiu de +2,3 °C para +1,5 °C.

### Previsão
- **D8 aprovado:** roda todo dia e só relata.
- **Fotografias:** a previsão passou a ser fotografada nas 14 variáveis, e as fotografias ficam guardadas.
- **Rodada 3 da previsão estendida:** 19 variáveis, e o piloto carrega 18.
- **ONI ao lado do RONI:** pela tabela de 1 casa da página v6 do CPC, só no registro.

### Produto
Já estão no ar:
- a implantação 2026.12.01, com o GAUL 2025 (5.570 municípios);
- a página de pedido com busca, logos, contador de acessos e a capa com a anomalia diária (17h37);
- o painel 2026.12.3.

A capa sobre o sul do RS foi conferida com a ANA: a seca é real e o SAB fica perto das estações.

### Dados reunidos
- 13.437 pluviômetros da ANA consultados.
- INMET automáticas de 2010 a 2026, e o BDMEP automáticas e convencionais.
- NASA POWER em 599 estações.
- Pedido ao CEMADEN feito: protocolo 01217.009278/2026-17, prazo 21/12.

### Automação e regras
- **Encadeamento:** a cada 3 h, com painel da fila e vigia dos agendamentos.
- **Regra 0 (30/11):** nenhuma alteração sem o seu "pode".
- **Auditoria:** a `AUDITORIA_PROJETO.md` foi criada em 02/12.
- **PRs juntados:** #12, #13, #14, #15, #16, #17, #19, #20 e #21.

### Em andamento (02/12)
- Cascata de simulação D34, no asset SAB_SIM (o SAB_V1 não é tocado). A E0 está pronta, a E1 foi refeita e a E2 começou em 02/12 às 17h58.
- Resolução com amostra de 12 meses do MODIS.
- D13 etapa B.

## 2. Auditoria das decisões

Legenda: ✅ sustentada pelos números · ⚠️ sustentada com ressalva · ❌ contradição a resolver antes de gravar.

| # | Decisão | Veredito | Por quê |
|---|---|---|---|
| 1 | Não aplicar o M5 na precipitação do histórico | ✅ | D1, D3 e D6-H concordam. Ressalva: os dados da ANA são brutos e parte deles entra no próprio BR-DWGD, então não são totalmente independentes. No D1, SP teve só 15 estações estáveis, e o limite de 150 por estado deixou de fora ~400 postos em MG. |
| 2 | V1.8 da precipitação por região, com fator 1 no Norte e no Sudeste | ⚠️ | O D5 e o INMET concordam no Norte. No Sudeste e no Sul as duas redes discordaram, e a decisão foi pelo peso da ANA. Isso fura a regra que o próprio Claude escreveu: "duas redes independentes têm de concordar antes de ajustar". O Sul foi depois confirmado pelo D32. |
| 3 | Radiação do Norte × 0,941 | ❌ | O D6 aprovou pela média, com 12 a 22 estações por metade. Depois o D29 pôs a radiação "dentro do acaso", e o D36 mostrou que o fator piora estação a estação (2,5% → 6,8%). Sem correção, o erro é menor (3,2% contra 4,4%). |
| 4 | Vento do Nordeste × 0,825, mais "era_hora/variância" | ❌ | O D10 etapa 2 achou 5 degraus de dados, todos no vento a 2 m da referência (Nordeste +20,5%). A rodada 3 aprovou o vento em 60 de 60 células, e o D16 só em 8 de 60 com o ERA5. O problema pode estar na referência (rede do BR-DWGD), não no ERA5. Somar os dois ajustes também corrige duas vezes. |
| 5 | ETo do Norte e do Nordeste no pacote | ⚠️ | O D6 recomendou não ajustar a ETo à parte, só recalculá-la da radiação e do vento. A lista do pacote de 30/11 citava "ETo do Norte e do Nordeste" como correção. Ela deve entrar só como recálculo. |
| 6 | V1.8 em pacote, em vez de gravar sozinha | ⚠️ | A decisão é sua (30/11) e prevalece. Em 29/11 a recomendação era gravar logo. Custo: 2026 segue com a precipitação subestimada (Nordeste −15,8 e Centro-Oeste −11,6 pontos) até o pacote sair. |
| 7 | Troca das réguas pelo quadro de evidências (D35) e "só limites físicos" | ❌ | É o maior risco metodológico. D12, D14, D17, D21 e D25 já tinham sido decididos por regras fixadas antes, e foram reabertos depois de ver os resultados. Isso contradiz o princípio que sustentou D1 a D7. |
| 8 | D36: corrigir a precipitação melhora as estações | ❌ | O D36 diz que o erro por estação cai (19,6% → 17,8%). O D30, com estações fora da calibração, diz o contrário: 21,9% sem correção, 25,2% por região e 28,8% contínuo. Além disso, o D36 usou a definição antiga de litoral × interior, que mudou em 02/12 (8.060 pixels trocaram de grupo). |
| 9 | E3 + R2 no histórico | ⚠️ | O KGE do Brasil sobe de 0,32 para 0,43. Mas o Nordeste piora (−0,09 → −0,17), e os meses com escoamento acima da precipitação sobem de 4,6% para 7,8%, o oposto do objetivo do D9. Precisa de explicação (escoamento de base? passo mensal?). |
| 10 | D23 como validação | ⚠️ | De 1961 a 2025 o teste é circular, porque o BR-DWGD usa as mesmas estações. Só 2026 conta. Em 2026, o CHIRPS (r 0,93) e o PERSIANN ficam à frente do SAB (r 0,81–0,83) na precipitação, o que reforça a importância da V1.8 e da fusão. |
| 11 | Não corrigir o salto da Tmax na emenda com o GFS | ✅ | O salto foi de +2,3 °C para +1,5 °C, e o D8 mede o viés com regra fixada antes. |
| 12 | Resultados da cascata | ⚠️ | A E1 antiga era cópia da E0 (erro no id do dia), e o D27 rodou antes do pareamento. Os dois foram refeitos. Nenhuma decisão deve citar fichas da cascata anteriores a 02/12. |
| 13 | Previsão estendida da rodada 3 | ⚠️ | O vento em 60 de 60 é sinal de artefato. A radiação teve 9 células, o escoamento superficial 7 e a chuva efetiva 6. O piloto não deveria emitir o vento, nem variáveis com poucas células, sem um aviso claro. |
| 14 | RONI oficial do CPC e ONI só no registro | ✅ | Segue o CPC desde 02/2026, e a réplica tem r 0,99. Pendente: a estimativa pelo OISST nos meses sem CPC sai inflada (ASO 2,3 contra 2,0). |
| 15 | Processo e auditoria | ⚠️ | O commit 7576813 tem o link da conversa errado. Houve tentativas de push forçado e de reescrever commits (bloqueadas). O repositório é público, então os resultados ficam expostos antes da defesa. Há várias conversas e tarefas agendadas (a vigia das 19h43, trig_01F3KBgVSewNAju9TxZg6zab). A regra 8 pede uma conversa por vez: confirme que as tarefas das conversas antigas foram apagadas. |

**Sobre a regra 7:** a decisão de usar o quadro de evidências é sua e é legítima. Para não parecer escolha depois de ver os números, recomendo três coisas:
1. Registrar a mudança como emenda metodológica datada (01/12, 12h30), com a justificativa.
2. Mostrar, em cada decisão final, o que a régua antiga dizia ao lado do que o quadro diz.
3. Fixar agora, antes das fichas da E2 à E5, a lista de critérios objetivos que tornam um caso "fora do padrão".

## 3. Caminho até a V1.8 e o SAB_V2

### A. Bloqueios técnicos (no GitHub, sem gravar nada)
1. Terminar a cascata E1 → E5 no SAB_SIM, com as fichas refeitas pelo pacote da auditoria de 02/12. São cerca de 18 h.
2. Refazer o D36 e a cascata do histórico com a definição nova de litoral × interior.
3. Fechar a radiação do Norte: retirar o fator, ou trocá-lo pelo contínuo do D30. Fechar o vento: decidir se o D10 aponta erro do ERA5 ou da referência, antes de qualquer fator.
4. Explicar o aumento de meses com escoamento acima da precipitação no histórico (E3 + R2).
5. Resultado do D13 etapa B (umidade do solo, U0T).
6. Terminar a resolução (amostra de 12 meses). Depois, o PR `validacoes-2` → `main`.
7. Triar as falhas antigas: decisiva_d3, d12_extrair, d12_opcoes, d13_v4, d15_analise e d33.

### B. Suas decisões (lista C do registro), com a minha recomendação
| Decisão | Recomendação |
|---|---|
| D36: precipitação por região ou contínua | Por região (a V1.8 já simulada). O contínuo piora as estações novas no D30. |
| D12: adotar o M2 (escoamento treinado)? | Só se a E4 da cascata não piorar o semiárido. Senão, M0 + R2. |
| D21: fusão F2 no Sul e no Sudeste | Fora da V1.8. Testar no SAB_V2. |
| D17: X2c ou X1 | X1 com aviso nos extremos. |
| E3 + R2 no histórico | Só depois do item A4. |
| D26: degraus nas bordas | Aviso no dicionário. |
| "chuva" → "precipitação" | Trocar os textos. Manter a coluna `Chuva_Efetiva_mm` por uma versão, com aviso. |

### C. Pacote V1.8 (2026 e previsão)
- **Entra:** precipitação (V1.8 com fator 1 no Norte e no Sudeste), E3, R2, U0T se aprovado, e a ETo recalculada. A radiação do Norte e o vento só entram depois do item A3.
- **Antes de gravar:** uma simulação final de tudo junto, a conferência contra a ANA e o INMET (D5/D6), uma K16 nova, e a versão coordenada do `sab_pedido.py`, do guia e do painel. Nela entram os avisos do dicionário, a marca de "estimativa" nos 2 últimos trimestres do RONI e o aviso ONI × RONI.
- **Por fim:** o seu "pode gravar", que é juntar o PR #4 do sab-motor já atualizado.

### D. SAB_V2 (1961 até hoje, asset novo)
- As correções aprovadas valem para todo o período, com teste no período antigo (regra de 30/11).
- Auditoria geral das 19 variáveis, K26 rodada sobre o V2, e métodos de replicação atualizados.

### E. Esperando dados ou calendário
- **03/12 e 17/12:** piloto.
- **11/12:** RONI.
- **15/12:** K26 mensal.
- **21/12:** CEMADEN.
- **~23/12:** primeira conferência do piloto.
- **~24/12:** M6 e D15 fase 2.
- **Janeiro:** INMET de dezembro (D18) e conferência do uso das APIs do Workspace.

### F. Fora do repositório
- Conferir o `SAB_entrega_final_2026-11-29.zip` (284 MB).
- O código da K1–K7 está no computador, e os resultados da K8–K25 estão no Drive.
- Os notebooks Untitled8 a 22 não foram lidos.

**Ordem que recomendo:** A1 → A2/A3 → as decisões da seção B → simulação final do pacote → "pode gravar" da V1.8 → SAB_V2.
