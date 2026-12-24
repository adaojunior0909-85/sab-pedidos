# SAB V2: relatório único da fila de código do D39

23/12/2026, ramo validacoes-2, do nº 364 ao nº 389. Para o responsável rever.

# 1. O resumo

A fila de código (itens 2 a 9), a SB-1, Fernando de Noronha, a Emenda 1 do D40, o T2 e os pontos a) a f), i) e j) estão no GitHub. São 26 commits, um por item, todos conferidos no GitHub (local = remoto).

Nada rodou com dado real. Não houve fila, Earth Engine, main, apagamento nem gasto. Nenhum resultado do V2 foi visto, e nada aqui é o seu "pode gravar" do V2.

A revisão de cada commit foi feita por um subagente Opus com o texto do decisor-sab. Nenhum commit entrou com ❌: os achados foram corrigidos antes.

# 2. Decidido pela recomendação, para você rever

Vale como decisão sua até você mudar. Para mudar uma, basta escrever "Rever a QF-4: quero…", com a sigla da tabela. Nenhuma foi escolhida depois de ver resultado.

| **Sigla**   | **O que ficou**                                                                                                                                                                                                            | **O que muda se você trocar**                                  | **nº**    |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|-----------|
| MB-1        | Pixel do Brasil é o que tem o centro dentro da malha do IBGE, só no continente.                                                                                                                                            | Só pixels da borda e do litoral.                               | 369       |
| RX-1        | A região do pixel é a da estação com UF mais próxima.                                                                                                                                                                      | Só pixels perto da divisa entre regiões.                       | 369       |
| BR-1        | Valor que só o SAB_V1 ou só o BR-DWGD tem é contado, sai vazio e não para a rodada.                                                                                                                                        | A rodada pararia nesses casos.                                 | 370       |
| BR-2        | Os ajustes do vento são os 12 já gravados no D10.                                                                                                                                                                          | Seria preciso calibrar de novo.                                | 370       |
| BR-3        | No Sul, desde 2006, os dois ajustes do vento se somam. **Atenção:** chegam a −25% em agosto, e a soma não foi validada em conjunto.                                                                                        | O vento e a evapotranspiração de referência do BR-DWGD no Sul. | 370       |
| BR-4        | Pixel que o SAB_V1 preencheu com o ERA5-Land sai vazio no quadro.                                                                                                                                                          | Entraria uma comparação que não é com o BR-DWGD.               | 370       |
| BR-5        | Pixel do Brasil sem BR-DWGD fica com a grade própria, com o aviso "sem verificação própria".                                                                                                                               | Esses pixels ficariam sem valor.                               | 370       |
| QF-1        | A validação cruzada e a rede guardada decidem juntas.                                                                                                                                                                      | Uma delas viraria só leitura.                                  | 371       |
| QF-2        | Cada pixel precisa de 365 dias distintos por período.                                                                                                                                                                      | Mais ou menos pixels no quadro.                                | 371       |
| QF-3        | As seis métricas decidem, com o \|viés\| em %, também nas temperaturas.                                                                                                                                                    | Quais células passam.                                          | 371       |
| QF-4        | Piora do \|viés\| acima da margem vai ao tratamento individual, mesmo sem ser significativa.                                                                                                                               | Seria só aviso, como nas outras métricas.                      | 371       |
| QF-5 a QF-8 | Quais pixels são testados; déficit de pressão de vapor e evapotranspiração calculados na estação pela conta da grade; os meses do CHIRPS saem de todas as estações de teste; todos os anos com par entram na reamostragem. | Detalhes do teste do pixel.                                    | 371       |
| LA-3        | Homogeneidade que alterna: o dia só cai se a quebra for a mesma em todas as voltas do ciclo. **Custo:** uma quebra verdadeira que só apareça em parte das voltas fica, com aviso.                                          | Mudaria o controle de qualidade, que congela em 31/12.         | 374       |
| Leituras    | Leituras do código dos nº 341 a 353, 358, 360, 365, 367 e 368. A lista está no fim do PROTOCOLO_D39.                                                                                                                       | Depende da leitura.                                            | 377, 381  |
| OD-2        | Par duplicado sem regra de fonte original para a rodada e vem para você. Mantida.                                                                                                                                          | O programa decidiria pares que ninguém viu.                    | 378       |
| VR-1        | O rótulo da primeira gravação é versao = "V2.0", igual em todos os dias.                                                                                                                                                   | Só o rótulo.                                                   | 380       |
| CS-1        | A coluna do CSIL (extremos baixos) sai vazia, com aviso, até a definição ser lida. Não decide nada.                                                                                                                        | Nada na decisão.                                               | 381, 383  |
| NS-1        | Fonte das camadas B e C sem nenhuma estação numa variável sai "sem estação", e não "entra com aviso".                                                                                                                      | Só o nome da situação e a contagem.                            | 382       |
| AL-F        | Altitude do SRTM: só as linhas do cadastro; as do BR-DWGD, sem licença conhecida, ficam no seu Drive.                                                                                                                      | O arquivo a publicar.                                          | 384       |
| LP-N        | As listas do CHIRPS não vão ao GitHub. Você roda uma célula do Colab, e a rodada recebe só as marcas prontas.                                                                                                              | Publicar as listas, que a autorização do CHC não cobre.        | 385       |
| P7          | A escolha dos candidatos é feita uma vez só; a validação da precipitação pode ir em pedaços, com a mesma saída; se um método falhar, para só a variável dele; as normais são contadas antes.                               | Tempo e forma de rodar; nenhum número.                         | 386 a 388 |

**Leituras que ninguém confirmou ainda, também para rever.** A principal é a do nº 354 (AI-1, postos da ANA operados pelo INMET): são 8 pontos, em módulo do controle de qualidade, que congela em 31/12. As outras estão nos nº 363, 369, 370, 371, 382 e 383, marcadas como leituras declaradas.

# 3. Decidido por você e gravado

| **Decisão**     | **O que ficou**                                                                                                 | **nº**   |
|-----------------|-----------------------------------------------------------------------------------------------------------------|----------|
| SB-1            | O dia de precipitação da ANA sem status entra, com aviso contado por estação e ano.                             | 372, 373 |
| NO-1            | Fernando de Noronha (BR000082400) fora da grade continental, só para conferência.                               | 375      |
| Emenda 1 do D40 | DV-1, CO-1, TK-1, MG-1 e EC-1, com a semente 20261212. Só texto.                                                | 376      |
| T2-F            | O T2 da evapotranspiração real fica fora da primeira gravação, com aviso do viés, e vai para a versão seguinte. | 379      |

# 4. O que só você pode decidir

1.  **Bucket e rastro_pacotes.** Os textos estão no fim, prontos para copiar. Nenhum dos dois trava a fase 1.

2.  **Normal da precipitação (NA-1), mais tarde.** A regra só aceita meses com todos os dias. No teste, com 2% de dias faltando ao acaso, nenhuma estação fechou a normal, e o método da anomalia não teve como ser calculado direito. A regra não mudou. Agora a rodada para numa contagem, antes de qualquer erro da validação cruzada, e você decide com ela na mão.

3.  **Emenda 1 do D40, cinco pontos a fixar em nota antes de abrir qualquer valor:** a porosidade efetiva recalculada por textura; o que é "local elegível" no item 7; a semente 20261212, que também está no sorteio de blocos da umidade do solo do D38; a linha de controle do item 11, que não tem efeito no ubRMSE; e as métricas do veto da condutividade.

4.  **CSIL.** Preciso dos artigos de 2016 e de 2022 do Xavier em PDF, ou da página que define CSIL e CSIH. Não achei os PDFs nos arquivos que você mandou nem no Drive.

5.  **T2 na versão seguinte** pede uma emenda com a regra por pixel.

# 5. O que falta antes da rodada com dado real

A ordem das idas à fila está na nota do nº 389, no fim do ROTEIRO_FASE1_D39.md. Os dois primeiros itens você autorizou às 21h24 e suspendeu às 21h29, até a sua auditoria. Nada deles foi escrito.

- O arquivo da fila (workflow) da fase 1, em três idas.

- A comparação da SB-1: a mesma rodada só com o status 1 e outra com 0, 1 e 2, lado a lado. O código aceita as três, mas ainda não monta a comparação. Se ela repetir a validação cruzada, o tempo da precipitação triplica; isso precisa ser definido antes.

- Os três campos pendentes das regras: a data da última imagem do CHIRPS, a lista dos concorrentes e o método do satélite.

- O arquivo das altitudes do SRTM, só com as linhas do cadastro. A rodada não anda sem ele, e publicá-lo pede o seu "pode".

- As marcas do CHIRPS: uma ida grava o cadastro, você roda a célula do Colab, e a ida seguinte lê as marcas. Rodar a célula pede o seu "pode".

- Uma parada no programa logo depois da leitura do ERA5-Land e do CHIRPS, antes da validação em pedaços, porque os pedaços não leem o Earth Engine. Ela e os três campos das regras precisam entrar antes da primeira ida: mudar código ou regra entre as idas refaz a leitura e o controle de qualidade.

- Conferir a licença de cada fonte antes de guardar arquivos entre trabalhos, porque o repositório é público.

- Conferir o disco e a memória da máquina da fila: o BR-DWGD de 5.000 pixels pede cerca de 4 GB, a anomalia chegou a 10,4 GB e a grade diária pode ocupar até 49 GB.

- As leituras no Earth Engine: cerca de 140 mil pedidos para o ERA5-Land e o CHIRPS (nº 362) e, por conta minha, sem fonte no registro, cerca de 95 mil para o BR-DWGD. Falta também rodar a altitude do pixel (RP-1, nº 340), sem a qual não há grade.

- O hash do controle de qualidade (QV-4). Valem os 9 módulos como estiverem no último commit até 31/12/2026; o hash é gravado antes de olhar qualquer dado de estação de 2027.

- O que as 8 bandas entregam fora da malha do Brasil. Não está no protocolo.

Antes do "pode gravar", você vê ainda duas contagens: os dias em que a temperatura mínima do ar passa da máxima num pixel (nº 343) e quantos pixels do SAB_V1 ficam sem grade própria.

# 6. Tempo da validação cruzada

A medida com dados inventados deu de 190 a 280 horas de máquina, com os dois modos. As redes pequenas rodadas por inteiro levaram de 8% a 20% a mais que a conta. Some cerca de 20% de folga.

Seis partes da precipitação levariam de 20 a 42 horas cada, e um trabalho do GitHub para em 6. Agora elas se dividem: 84 trabalhos na precipitação, com cerca de 1,6 a 2,4 horas em cada pedaço da krigagem e 2,2 na anomalia, por conta. A escolha feita uma vez só também corta quase metade do tempo das partes grandes; o total novo não foi medido.

A grade diária ligada ao programa levou 51 segundos por mês num teste, perto de 11 horas nos 780 meses, sem contar a leitura no Earth Engine nem a das covariáveis nos pixels, que não foram medidas. Medir na máquina do GitHub usa a fila e pede o seu "pode".

# 7. Commits

| **nº** | **Commit** | **O que é**                                                                                         |
|--------|------------|-----------------------------------------------------------------------------------------------------|
| 364    | 0aff7966   | D39: teste grande do QC (B3) adaptado à homogeneidade que alterna (LA-3)                            |
| 365    | 479b0b9e   | D39: satélite como concorrente no programa e o teste da quebra de 1981 (SH-1)                       |
| 366    | 7d6db7dc   | D39: krigagem que cabe na memória, com a mesma saída                                                |
| 367    | be76f99a   | D39: radiação solar das convencionais no programa e conferência do dia da insolação (AN-6)          |
| 368    | 42dda8e5   | D39: erros das séries curtas (CT-1), só como leitura                                                |
| 369    | aa91f5eb   | D39: grade diária ligada ao programa, com a máscara do Brasil e a região do pixel                   |
| 370    | 0f68b986   | D39: BR-DWGD, leitura, conferência de ±0,01, degraus do vento e ETo pela FAO-56, só o código        |
| 371    | 7b4427d5   | D39: quadro final da grade própria contra o BR-DWGD, com a rede guardada e as contagens             |
| 372    | 1bda4294   | D39: dia da ANA convencional sem status entra no principal, com aviso (SB-1), só a emenda           |
| 373    | 6f34e567   | D39: SB-1 no código: status 0 e 1 da ANA convencional no controle de qualidade, com o aviso contado |
| 374    | 4bf9bc04   | D39: leituras da homogeneidade que alterna (LA-3, nº 356)                                           |
| 375    | f94ee7e0   | D39: Fernando de Noronha (BR000082400) fora da grade continental, só para conferência (NO-1)        |
| 376    | 34c47971   | D40: Emenda 1, textura do solo, condutividade hidráulica saturada e base Ksat-SSIR-DB               |
| 377    | db50fc25   | D39: leituras do código dos nº 341 a 353, 358 e 360                                                 |
| 378    | e63c2dda   | D39: par sem regra na rodada principal, mantida a OD-2                                              |
| 379    | 52bc983b   | D38: T2 da evapotranspiração real fora da primeira gravação do SAB_V2 (T2-F)                        |
| 380    | 31ee6732   | D39: versao = "V2.0" na primeira gravação do SAB_V2 (VR-1)                                          |
| 381    | 1164a2a5   | D39: leituras dos nº 365, 367 e 368 e coluna do CSIL (CS-1)                                         |
| 382    | 5d08f8c2   | Camadas da estação sem camada e na grade (NS-1)                                                     |
| 383    | 59418418   | Contagens de homogeneidade e métricas do autor no quadro final                                      |
| 384    | bb5fb7aa   | Altitudes do SRTM, só as linhas do cadastro, e o leitor (AL-F)                                      |
| 385    | 68f274cb   | Marcas prontas do CHIRPS no lugar das listas (LP-N)                                                 |
| 386    | b9129616   | P7, a escolha dos candidatos é feita uma vez só                                                     |
| 387    | 5e294079   | P7, a parada é por variável e as normais são contadas antes                                         |
| 388    | 293f34d6   | P7 em pedaços por dobra, com a mesma saída                                                          |
| 389    | e3841178   | Ordem das idas à fila da fase 1 do D39, só texto                                                    |

# 8. Conferência das fontes

| **Dado**                                     | **Fonte**                                                     | **Situação**                                            |
|----------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------|
| 26 commits, local = remoto                   | GitHub, ramo validacoes-2, até e3841178                       | ✅ lido hoje                                            |
| Testes automáticos do GitHub                 | GitHub Actions, nº 364 a 389                                  | ✅ todos passaram; nos commits só de texto não há teste |
| Módulos da QV-4                              | git diff: só mudaram na SB-1 e em Noronha, que você autorizou | ✅ conferido                                            |
| 190 a 280 horas, 20 a 42 horas, 8% a 20%     | tempo_validacao_cruzada_2026-12-23.docx                       | ✅ relido                                               |
| 1,6 a 2,4 e 2,2 horas por pedaço             | conta do decisor-sab sobre as medidas; não medido no GitHub   | ⚠ conta                                                 |
| Bucket: US\$ 0,88 por mês para 44 GB         | levantamento de 22/12, já no texto do "pode"                  | ⚠ não relido hoje                                       |
| Pares duplicados, contagens da ANA e sorteio | registro/SAB_V2_DECISOES.md e PROTOCOLO_D39                   | ✅ relido                                               |

# 9. Textos prontos para copiar

**Bucket e rastro_pacotes, num texto só:**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>Decido as duas pela recomendação, só texto, cada uma no seu commit, no validacoes-2:</p>
<p>(1) Bucket para gravar o SAB_V2, opção BK-G, que fecha a E-1: os arquivos entram no Earth Engine por um bucket do Google Cloud Storage, armazenamento padrão, região us-central1. Eu mesmo ativo o faturamento, crio o bucket e o alerta de orçamento, só quando a fase 1 estiver aprovada e antes do ensaio no SAB_SIM. Custo aceito: cerca de US$ 0,88 por mês para cerca de 44 GB, sem contar as operações, enquanto os arquivos ficarem lá. Antes de subir os arquivos, me mostrar a estimativa das operações; se a conta passar do que eu tiver visto, parar a gravação e me mostrar. Quando chegar a hora, me mandar o passo a passo. A trava do gravar_v2_ee.py continua ligada.</p>
<p>(2) rastro_pacotes, opção RT-0: o item "rodar de novo antes de 10/01/2027" está cumprido pela rodada de 16/12/2026 (Release pacotes-2026-12-16). Só roda de novo, com um "pode" meu, depois da próxima rodada da fila que guardar dados grandes e antes de os artefatos dela vencerem (30 dias). Conferir os artefatos no GitHub; se houver artefato novo fora de uma Release, parar este item e me mostrar.</p>
<p>Nas duas: revisão do decisor-sab, registro no SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI, e conferência no GitHub. Não criar nada, não gastar nada, sem fila, sem Earth Engine, sem apagar, nada na main. Não é o meu "pode gravar" do V2.</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>
