# RASCUNHO das opções em aberto do D44: α do FDR, pontos em aberto da AC-4 e as duas anotações da seção 3.9 (22/12/2026)

**Situação:** RASCUNHO, só texto, sem decisão. Nada aqui é escolha do responsável, nada grava no protocolo, nenhum
código muda, nada baixa, roda ou vai ao Earth Engine. Escrito pelo "pode" do responsável de 22/12/2026, 17:32:50 UTC
(14h32 de Brasília): "Pode, pelo "pode" permanente de 16/12 (só texto), no validacoes-2: escrever um rascunho com as
opções, todas, para o α do FDR, para os pontos em aberto da AC-4 em pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md e para as
duas anotações da seção 3.9, com a recomendação do decisor-sab marcada só como recomendação; (...)".

Toda RECOMENDAÇÃO abaixo é só recomendação do decisor-sab. Fontes: `pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md`
(AC-4, itens (1) a (8) e "Em aberto"), `pesquisa/resultados_d44/RASCUNHO_PROTOCOLO_D44.md` (seções 3.4, 3.5 e 3.9) e
`pesquisa/piloto.py` da `main` (l.9: célula = região ou Paraná × estação do ano × alvo × variável).

**Prazo (regra 5):** os itens OP-0 a OP-9 precisam estar gravados no protocolo antes de olhar qualquer dado de estação
de 01 a 15/01/2027 (Q1 da emissão de 16/12/2026): até 31/12/2026 (vale com OP-2A ou OP-2C; com OP-2B o prazo já
passou, porque o M2 da emissão de 16/11 começa em 16/12/2026). OP-10 a OP-12 são do resto do D44 (rascunho) e só
precisam estar fixados antes do hindcast das fontes novas.

**Como escolher:** uma escolha por vez, na ordem. OP-0 a OP-9 gravam no protocolo da AC-4, por isso cada um pede um
"pode" próprio (fora do "pode" permanente de 16/12). OP-10 a OP-12 ficam no rascunho do D44 e são só texto.

## Pontos em aberto da AC-4 (gravam no protocolo; um "pode" por item)

### OP-1. Qual previsão é julgada e o tamanho da família de Holm (item (2))

- **OP-1A:** julga só o piloto de hoje (temperatura máxima e mínima do ar); a família de Holm tem tamanho fixo 9
  (3 variáveis × Q1, M2, M3) desde o início, e a precipitação conta com p = 1 enquanto não estiver no piloto.
- **OP-1B:** julga só o piloto de hoje, com família de 6 (2 variáveis × 3 alvos); a precipitação entra com família
  própria quando a PS existir.
- **OP-1C:** a família cresce de 6 para 9 quando a precipitação entrar no piloto (fixado antes).
- ⚠ A OP-1B se afasta do item (1), que fala das 3 variáveis × 3 alvos.
- Sub-escolha, as fontes novas do D44 (F1 a F6):
  - **OP-1D:** não são julgadas pela AC-4 agora; só depois de entrarem no piloto, com regra fixada antes.
  - **OP-1E:** depois de entrarem no piloto, entram na mesma família de Holm.
  - **OP-1F:** depois de entrarem no piloto, cada fonte tem família própria.
- As 16 variáveis da rodada 3 que o piloto já prevê ficam fora desta família (o item (1) só nomeia três variáveis).
- RECOMENDAÇÃO: OP-1A e OP-1D. Motivo: tamanho fixado antes dos dados e o mais rígido (o primeiro limite do Holm é α/9,
  não α/6); com a OP-1C, as decisões tomadas com 6 usariam um limite mais frouxo que o das 9 do item (1).

### OP-2. Primeira emissão que conta (item (7))

- **OP-2A:** a primeira que conta é a de 16/12/2026, em todos os alvos; as de 16/11 e 01/12/2026 ficam só como
  leitura em Q1, M2 e M3.
- **OP-2B:** contam também M2 e M3 das emissões de 16/11 e 01/12/2026 (o item (7) só exclui o Q1 delas).
- **OP-2C:** contam M2 e M3 da emissão de 01/12/2026 (começam em 01/01 e 01/02/2027, depois do prazo), mas não os de
  16/11.
- RECOMENDAÇÃO: OP-2A. Motivo: começar limpo, com todos os alvos da mesma emissão; o M2 de 16/11 começa em 16/12/2026
  (`pesquisa/piloto/previsoes/2026-11-16.csv` da `main`), antes de esta regra estar completa.

### OP-3. Como contar 24, 48 e 90 emissões e os blocos de 4 (itens (3) e (4))

- **OP-3A:** conta só as emissões com pelo menos uma célula aprovada naquela variável × alvo; os blocos de 4 são de
  emissões seguidas dessa mesma contagem.
- **OP-3B:** conta todas as emissões, desde a primeira que conta; emissão sem célula aprovada entra vazia no bloco.
- **OP-3C:** conta só as emissões com célula aprovada, mas os blocos de 4 seguem o calendário das emissões (4 emissões
  seguidas do calendário, com as vazias dentro do bloco).
- ⚠ Com OP-3A ou OP-3C, cada variável × alvo chega a 24, 48 e 90 numa data diferente (a temperatura máxima do ar em
  M2 e M3 não tem célula de dezembro a fevereiro). Sub-escolha de quando o Holm é aplicado: **OP-3D**, a cada
  variável × alvo quando ela chega a 48, com a família inteira (as que ainda não chegaram contam p = 1); **OP-3E**,
  uma vez só, quando a última chega a 48.
- RECOMENDAÇÃO: OP-3C e OP-3D. Motivo: emissão sem célula não tem previsão a julgar, e o bloco pelo calendário
  preserva a dependência entre emissões próximas, que é para isso que os blocos existem; a OP-3D não segura todas
  pela mais lenta e continua conservadora.

### OP-4. Como o p de cada variável × alvo sai das duas comparações (item (2))

- **OP-4A:** p = o maior dos dois (contra 1/3 e contra C1), pelo teste de interseção-união: passa só se as duas
  passarem, sem correção entre as duas. Cada p é unilateral (RPSS > 0) e sai do mesmo bootstrap do item (3).
- **OP-4B:** p = 2 × o menor dos dois (Bonferroni entre as duas). ⚠ Isso testa "pelo menos uma das duas", o contrário
  do "também" do item (2).
- RECOMENDAÇÃO: OP-4A. Motivo: o item (2) exige as duas comparações; o teste de interseção-união é o que corresponde
  a "as duas" e mantém o nível α (Berger, 1982; não conferido).

### OP-5. Como a climatologia com tendência (C1) vira probabilidade por tercil (item (2))

- **OP-5A:** em cada estação, tendência linear ajustada só com os anos antes da emissão; os resíduos desses anos,
  somados à tendência no ano da emissão, dão a distribuição; a probabilidade de cada tercil é a fração dela em cada
  tercil fixado em OP-7.
- **OP-5B:** os mesmos resíduos, mas a probabilidade sai de uma normal (média = tendência, desvio dos resíduos); na
  precipitação, uma gama.
- **OP-5C:** C1 calculada pelo próprio piloto no ponto previsto (pede mudança de código com "pode" próprio).
- RECOMENDAÇÃO: OP-5A. Motivo: não supõe forma de distribuição (a precipitação tem muitos zeros) e usa só dados
  anteriores à emissão.

### OP-6. Redes de estações e controle de qualidade (item (6))

- **OP-6A:** as mesmas redes e o mesmo controle de qualidade do D39 (já decididos para o SAB_V2), fixados na versão do
  dia da gravação desta regra.
- **OP-6B:** só as convencionais e automáticas do INMET, com o controle de qualidade do D39.
- RECOMENDAÇÃO: OP-6A. Motivo: reaproveita o que já foi decidido e testado; mais estações por região × estação do ano.
  ⚠ Os dados de estação de 2027 ainda precisam chegar (a conferência espera a fonte publicar), e baixá-los e passar
  o controle de qualidade do D39 (`qc_d39.py`) exige código e "pode" próprio.

### OP-7. Limites dos tercis de cada estação (item (6))

- **OP-7A:** normal climatológica 1991-2020 da própria estação, na mesma janela do alvo (Q1 = a quinzena; M2 e M3 = as
  quinzenas 2-3 e 4-5 depois da emissão, por exemplo de 16/01 a 15/02, `hindcast.py` l.21 da `main`), com pelo menos
  20 anos válidos; estação com menos fica fora.
- **OP-7B:** todos os anos da estação até 2025, com pelo menos 20 anos.
- **OP-7C:** os 30 anos antes de cada emissão.
- Sub-escolha, precipitação com muitos zeros (quando o limite do tercil de baixo é 0 mm, as probabilidades de clima
  deixam de ser 1/3 e a comparação "contra 1/3" do item (2) fica viciada):
  - **OP-7D:** a estação × janela onde isso acontece fica fora.
  - **OP-7E:** os zeros são desempatados por sorteio, com semente fixa.
  - **OP-7F:** usam-se as frequências reais de clima (foge da letra do item (2), que diz 1/3).
- ⚠ As estações automáticas raramente têm 20 anos dentro de 1991-2020.
- RECOMENDAÇÃO: OP-7A e OP-7D. Motivo: é a normal padrão da OMM, igual à do piloto (`piloto.py` l.14 da `main`), e fica
  igual em todas as emissões; a OP-7D mantém o 1/3 do item (2) sem inventar dados.

### OP-8. Como ligar cada estação ao ponto previsto e o peso de cada uma (item (1))

- **OP-8A:** cada estação liga ao ponto previsto mais próximo da mesma célula (região ou Paraná), até a metade da
  distância entre pontos vizinhos; todos os pontos com estação pesam igual, e as estações de um mesmo ponto dividem
  o peso dele.
- **OP-8B:** cada estação pesa igual.
- **OP-8C:** a previsão é interpolada até a estação (inverso da distância).
- RECOMENDAÇÃO: OP-8A. Motivo: evita que as áreas com muitas estações dominem o resultado.

### OP-9. Veto da região × estação do ano (item (5))

- **OP-9A:** dispara se o IC 95% ficar inteiro abaixo de zero contra 1/3 ou contra C1 (qualquer das duas).
- **OP-9B:** dispara só contra C1.
- **OP-9C:** dispara só se ficar abaixo de zero contra as duas.
- Sub-escolha: **OP-9D**, o veto vale por variável × alvo (a região × estação do ano sai só daquela variável × alvo);
  **OP-9E**, vale para todas as variáveis × alvos da região × estação do ano.
- RECOMENDAÇÃO: OP-9A e OP-9D. Motivo: é o mais protetor; a AC-4 já admite que o veto será fraco com 48 emissões.

### OP-0. Semente do bootstrap (item (3))

- **OP-0A:** 20261222 (data da decisão da AC-4), a mesma para todas as variáveis e alvos.
- **OP-0B:** os 8 primeiros dígitos hexadecimais do SHA-256 do arquivo `pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md` no
  commit decd9578, convertidos para inteiro.
- RECOMENDAÇÃO: OP-0A. Motivo: simples, reproduzível e fixada antes de qualquer conferência.

## α do FDR (rascunho do D44, seção 3.5; só texto)

### OP-10. α do FDR na RG-2

- **OP-10A:** α = 0,05.
- **OP-10B:** α = 0,10 (Wilks sugere α_FDR = 2α sob correlação espacial; não conferido).
- RECOMENDAÇÃO: OP-10A. Motivo: o Benjamini-Hochberg com q = 0,05 controla o FDR sob dependência positiva (Benjamini e
  Yekutieli, 2001; não conferido); os 2α de Wilks servem para a significância do campo inteiro, que é outra pergunta.

## As duas anotações da seção 3.9 (rascunho do D44; só texto)

### OP-11. Verdade do hindcast × estações da AC-4

- **OP-11A:** o hindcast aprova a célula contra o BR-DWGD/SAB, como em 18/11, e uma conferência contra estações com
  controle de qualidade entra como evidência no quadro (D35); para frente, decide a AC-4 (estações).
- **OP-11B:** o hindcast aprova a célula só contra estações.
- **OP-11C:** só o BR-DWGD/SAB, sem estações.
- RECOMENDAÇÃO: OP-11A. Motivo: o BR-DWGD cobre todo o período e o país; as estações completam sem refazer 18/11.
  ⚠ Ressalva do D23: o BR-DWGD usa as mesmas estações, então as duas não são independentes.

### OP-12. FDR das células × Holm da AC-4

- **OP-12A:** duas famílias separadas: o FDR conta a lista fechada de fontes × métodos × células do hindcast (ponto 5
  de 3.4); o Holm da AC-4 conta as variáveis × alvos do piloto para frente (OP-1).
- **OP-12B:** uma correção única sobre as duas.
- RECOMENDAÇÃO: OP-12A. Motivo: são testes de fases diferentes (hindcast e piloto) com perguntas diferentes, e os
  dados do piloto são novos e independentes do hindcast.

## Texto de "pode" de cada escolha (modelo; um "pode" por item)

- OP-0 a OP-9 (gravam no protocolo): "Pode gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md, item <número do OP>,
  a opção <letra ou letras>, como está no RASCUNHO_OPCOES_ABERTAS_D44.md, com linha no topo do registro e no diário,
  um commit só na vez da coordenação, com conferência no GitHub. Só texto: nenhum código muda, nada baixa, roda nem
  vai ao Earth Engine."
- OP-10 a OP-12 (rascunho do D44): o mesmo texto, trocando "gravar no pesquisa/PROTOCOLO_D44_REGRA_DE_ACEITE.md" por
  "escrever no RASCUNHO_PROTOCOLO_D44.md, pelo "pode" permanente de 16/12 (só texto)".
