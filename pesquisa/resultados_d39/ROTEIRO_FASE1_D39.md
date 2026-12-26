# Roteiro da fase 1 do D39 com os dados reais, por partes (22/12/2026)

Item (13) do "pode" do responsável de 21/12/2026 23:25:54 UTC: "Roteiro da fase 1 do D39 com os dados reais, dividida em partes: o que cada parte lê e grava, memória e tempo estimados, e onde retomar se cair." É só texto: nada rodou na fila nem no Earth Engine, e nada aqui muda o protocolo. Cada parte que rodar, cada código novo e cada disparo da fila pedem o "pode" dele.

## 1. O que se conclui
1. **Os dados não cabem na memória de uma vez.** Só os postos da Hidroweb são 108.929.352 linhas diárias (medida). O `encadeamento_d39.py` recebe tudo numa lista e ainda copia a entrada: seriam mais de 60 GB (conta). Uma máquina da fila do GitHub tem 16 GB (⚠ número que conheço da documentação do GitHub, não medido). A divisão em partes não é escolha, é condição.
2. **A validação cruzada, como está escrita, não termina.** O `cv_d39.py` faz uma previsão por estação e por dia, e cada uma mede a distância a todas as estações. Na precipitação isso dá cerca de 180 horas de processador para uma passada só, e cerca de 5.600 horas para um concorrente com 3 candidatos (contas da seção 3). Um trabalho da fila para em 350 minutos (`rotina_conferencia.yml` l.45).
3. **O QC cabe em tempo (cerca de 1 hora de processador), mas não em memória**, e não pode ser cortado por região sem conferir: a estação reprovada numa volta muda a volta da vizinha, até 150 km adiante, e assim por diante.
4. **Antes de rodar, a opção recomendada (R-1 (a), seção 6) pede quatro versões "de volume"** (duplicatas, QC, validação cruzada e decisão) que façam as mesmas contas com os dados em arranjos numéricos, e não em listas. As funções de hoje ficam como gabarito: a versão nova só entra se der a mesma saída em dados sintéticos, como foi feito com o QC de 22 mil estações (nº 203). Nenhum número, margem ou regra muda.

## 2. Medidas (22/12/2026, máquina de 4 núcleos e 15 GB, Python 3.13)
| O que | Dado | Resultado | Tipo |
|---|---|---|---|
| Leitura da Hidroweb inteira | real, 10.408 arquivos em 35 partes de 300 | 99 s de relógio com 4 processos; 371 s de processador; maior pico 2,4 GB numa parte de 3.932.821 linhas; nenhum arquivo recusado | medida |
| Linhas da Hidroweb | real | 108.929.352 no total; 108.475.544 até 2025; o maior ano é 1984, com 2.100.266 | medida |
| Um ZIP anual das automáticas (2018, 118 MB, o maior dos lidos) | real | 60 s; pico 0,72 GB; 596 estações | medida de 21/12 |
| Uma das 26 partes do BDMEP | real | 10,5 s | medida de 21/12 |
| 600 arquivos das telemétricas | real | 0,3 s | medida de 21/12 |
| Memória do diário, por linha | sintético, 2 milhões de linhas | 315 bytes; durante a leitura, cerca de 640 (2.397 MiB ÷ 3,93 milhões) | medida |
| Duplicatas, procura dos pares | sintético, 4.000 estações (8 milhões de pares) | 23,1 s; com 2.000, 5,6 s (cresce com o quadrado) | medida |
| Duplicatas, comparação das séries | sintético, 50 pares de 20 anos | 1,1 s | medida |
| Deslocamento (DS-1) | sintético, 16 estações com 7 vizinhas, 20 anos | 11,1 s, ou 0,7 s por estação | medida |
| QC, precipitação | sintético, 40 estações, 25 anos | 8,7 s para 365.136 linhas (24 microssegundos por linha) | medida |
| QC, precipitação e ar | sintético, 40 estações, 25 anos | 18,1 s para 1.049.883 linhas; pico 574 MB | medida |
| Uma previsão da validação cruzada | sintético, ADW | 2,4 ms com 1.500 estações; 6,5 ms com 4.000; 7,8 ms com 5.500 | medida |

⚠ Não medidos: a leitura do GHCN-Daily (5.990 arquivos, só no Drive), a homogeneidade em séries de 65 anos, a krigagem (sem código) e qualquer etapa com a máquina da fila. Os tempos sintéticos dependem do número de vizinhas, que nas regiões densas é maior.
As medidas de 21/12 e a soma do ar do BR-DWGD (seção 3) estão nas notas de trabalho do ZIP da passagem, não no repositório.
Para repetir: `medir_leitura.py` e `medir_etapas.py`, na pasta `roteiro_fase1/`.

## 3. Contas (não são medidas)
- **Total de linhas:** 109 milhões da Hidroweb + cerca de 41 milhões das variáveis do ar (soma dos valores dos 5 arquivos do BR-DWGD, de 21/12, como ordem de grandeza do INMET) + a precipitação do INMET e o GHCN-Daily (não contados): **150 milhões ou mais**.
- **Memória em lista:** 150 milhões × 315 bytes = 47 GB; com a cópia do encadeamento, o dobro. **Em arranjos** (data, valor, status e horas, 14 bytes por linha): cerca de 2 GB.
- **Automáticas:** 1.947 MB de ZIP × 60 s ÷ 118 MB = cerca de 17 minutos de processador. **BDMEP:** 26 × 10,5 s = cerca de 5 minutos.
- **Duplicatas:** até cerca de 24 mil séries dão 290 milhões de pares × 2,9 microssegundos = cerca de 14 minutos; as comparações somam pouco.
- **Deslocamento:** cerca de 20 mil séries de precipitação × 0,7 s = 4 horas de processador, 1 hora com 4 núcleos. As de mais de 20 anos levam mais.
- **QC:** 150 milhões × 24 microssegundos = 1 hora de processador.
- **Validação cruzada da precipitação:** uma passada prevê cerca de 100 milhões de valores (estação e dia) × 6,5 ms = 180 horas. Com K candidatos, a VA-1 pede 1 + 10 × K passadas (1 de fora, 9 × K de dentro, K para o valor da grade): com 3 candidatos, 31 passadas, cerca de 5.600 horas; com a lista da krigagem (LC-1 (v), 2 × 2 × 2 = 8 combinações), 81 passadas; com um candidato só, uma passada. Com a lista ordenada das vizinhas de cada estação guardada de antemão, tomando as 5 primeiras com dado no dia e fora da dobra e do sítio, e a conta em arranjos, a passada deve cair para minutos: é o que a versão de volume tem de mostrar, e não está medido.

## 4. As partes
Regras comuns: cada parte lê só arquivos conferidos por SHA-256; grava num nome temporário e só depois no nome final; e acrescenta uma linha ao `MANIFESTO_FASE1.csv` (parte, código e commit, entradas e saídas com SHA-256, linhas, tempo, pico de memória). **Para retomar:** rodar a mesma parte de novo; o que está no manifesto, com o SHA-256 certo e o mesmo commit, é pulado. Mudou o código ou uma entrada: as partes seguintes são refeitas.

"Memória" e "tempo" são contas da seção 3, salvo indicação; o tempo é de relógio com 4 núcleos.

| Parte | Lê | Grava | Memória | Tempo | Se cair, retoma em |
|---|---|---|---|---|---|
| **P0. Leitura** (`leitura_d39.py`, por arquivo ou grupo de arquivos) | os arquivos da lista congelada das 6 redes com leitor, na Release e no Drive | um arquivo compacto por parte: séries, janela das automáticas, vento medido, insolação; e o cadastro | até 2,4 GB por processo (medida na Hidroweb); 2 processos se a máquina tiver 7 GB | Hidroweb 99 s (medida); tudo, cerca de 7 min com 4 processos, cerca de 27 min com 1, mais o GHCN-Daily (não medido) e os downloads | na parte que faltou (cerca de 35 da Hidroweb, 27 das automáticas, 26 do BDMEP, 15 do GHCN-Daily, 1 das telemétricas). ⚠ O código que divide o ZIP do BDMEP só existe na célula do sorteio |
| **P1. Quem entra** (`admissao_d39.py`, `pixel_d39.py`) | cadastro da P0; rede guardada do sorteio; tabela das camadas; altitude SRTM (item (12)) | `ADMISSAO.csv`: dentro ou a até 50 km, ilhas, estações de teste, gêmeas a até 1 km das guardadas (RG-6), região (RE-1), altitude e avisos | menos de 1 GB | minutos | do começo |
| **P2. Duplicatas** (`duplicatas_d39.py`; versão de volume) | séries da P0, só as dos pares candidatos; fichas | `PAREAMENTOS`, séries retiradas, contagens | menos de 2 GB | cerca de 15 min | por variável |
| **Parada OD-2** | os pares "A_DECIDIR" | a escolha dele, no registro | | depende dele | na P2, com a escolha |
| **P3. Janela e deslocamento** (`deslocamento_d39.py`) | precipitação da P0 sem as séries retiradas | série na janela certa e os trechos corrigidos | 2 a 4 GB por processo | 1 h ou mais | por grupo de 500 estações |
| **P4. QC** (`qc_d39.py`; versão de volume) | séries da P3 e as do ar da P0; rede guardada marcada | marcas; `REPROVADOS.csv` (D39 l.91-92), que junta também o que saiu na P1, na P2 e na P3 (metadado, duplicata, defasagem) | cerca de 6 GB (país inteiro, em arranjos; a conferir) | cerca de 1 a 2 h | precipitação e ar em duas rodadas (não se cruzam no código; dois casos sintéticos deram as mesmas marcas em 22/12); dentro da rodada, do começo |
| **P5. Tamanho mínimo e dobras** (`admissao_d39.py`, `limites_d39.py`) | marcas da P4 | (estação, variável) da grade e o grupo de cada uma | menos de 1 GB por grupo de estações (de uma vez, mais de 10 GB) | minutos | por grupo de estações; as dobras, do começo |
| **P6. Angström, vento e normais** (`limites_d39.py`, `normais_d39.py`) | séries limpas; insolação; vento medido | coeficientes por região e mês; razão do vento; normais de 1991–2020 | menos de 2 GB | minutos | por etapa |
| **P7. Validação cruzada** (`cv_d39.py`; versão de volume) | séries limpas, dobras, candidatos | P7a: parâmetros de cada dobra; P7b: somas de dentro (n e soma dos quadrados) por estação, candidato e dobra; P7c: erro de fora por estação e dia | 2 a 4 GB por ano (P7b e P7c); a P7a usa todos os anos: a medir | não estimável antes da versão de volume; o código de hoje não termina | P7a: por variável × método × dobra; P7b e P7c: por variável × método × ano; a P7c só começa com a P7b completa |
| **P8. Decisão** (`limites_d39.decidir`; versão de volume) | erros da P7 | quadro com diferença, IC e Holm por variável | cabe por variável, com os erros em arranjos | minutos | por variável |
| **P9. Grade diária das 8 bandas** (sem código) | séries limpas e o método escolhido | um arquivo por mês, 452 × 391 | menos de 1 GB por mês | a medir quando houver código | por mês (780) |
| **P10. Rede guardada e quadro contra o BR-DWGD** (sem código) | grade da P9, rede guardada, BR-DWGD | quadro do D39 §4, contagem final, pontos pendentes | por variável | a medir | por variável |
| **Parada dos pontos com veto** (D39 l.126-142) | o quadro da P10 | o tratamento de cada ponto, na ordem do D39 §5 (l.132-140), com o "pode" dele, no registro | | depende dele | na P7, só ali, se trocar o método (e de novo P9 e P10); na P10, se ficar o BR-DWGD |

**Por que cada corte dá o mesmo resultado que a rodada inteira:**
- P0: a série de cada arquivo não depende dos outros, menos nas automáticas: a janela do dia, as horas repetidas e as trocas de metadado precisam dos ZIPs dos anos vizinhos. As 27 partes guardam as horas, e um passo final junta por estação antes de fechar os dias 31/12 (variáveis do ar) e 01/01 (precipitação) (⚠ a célula do sorteio aceitou essa perda, porque o sorteio não conta a precipitação; a fase 1 não pode aceitar). A região da estação sem UF (BDMEP e GHCN-Daily) não sai da P0: sai da P1, com o cadastro de todas as redes (RE-1).
- P2: um par só depende das duas séries dele; as contagens a 5 e 10 km só dependem das coordenadas e de quais séries existem.
- P3: a correção de uma estação usa a série original das vizinhas a até 75 km, com o deslocamento da rede, e não a corrigida; e o sorteio dos anos recomeça da semente em cada estação (cabeçalho do `deslocamento_d39.py`). Cada grupo leva junto as vizinhas a até 75 km; a função também calcula essas vizinhas, e esse resultado é descartado (o tempo sobe).
- P4: não corta por região (seção 1, item 3).
- P5: o tamanho mínimo de cada (estação, variável) não depende das outras.
- P7: três passos. **P7a**, com todos os anos: ajusta e grava, por dobra de fora e de dentro, os parâmetros que usam mais de um dia (gradiente, variograma, normal a 0,1°; D39 l.603, 604, 612 e 613); na referência (IDW ou ADW com os números do autor, IN-7) não há P7a; no concorrente com gradiente ajustado (LC-1 (ii)), há. **P7b**, por ano: somas de dentro (n e soma dos quadrados) por estação, candidato e dobra. **Escolha pela regra, sem decisão dele:** com todos os anos da P7b prontos, o código escolhe o candidato de cada dobra e o da grade (VA-1, RC-1, RB-1). **P7c**, por ano: erro de fora com o candidato escolhido. Com os parâmetros fixos, o erro de um dia não depende de outro dia; as somas por ano dão o mesmo RMSE, a menos do arredondamento.

⚠ **Ordem que o protocolo não fixa:** a radiação solar das convencionais só existe depois da P6 (Angström); o QC e o tamanho mínimo dela vêm depois.

**Fora destas partes, e que o protocolo também manda:**
- a validação "uma estação de fora" (l.118; `cv_d39.py`, modo 'uma estação'), com os candidatos já escolhidos pela P7;
- o teste das camadas B e C, fonte a fonte, com e sem a fonte (l.77, 78 e 90): repete as passadas da P7 e usa a rede guardada;
- as entradas dos concorrentes (ERA5-Land do dia, altitude e CHIRPS) e o código da krigagem e da anomalia a 0,1° (l.601, 603, 604 e 613), que não existem.

## 5. O que falta antes de disparar
1. O sorteio da rede guardada (item (5)), conferido e gravado (item (17)).
2. As decisões 1, 2, 3, 5 e 6 da lista do `CONTINUAR_AQUI.md` (precipitação repetida, camada B, tolerâncias do ar, séries curtas, trocas de metadado).
3. O código do passo 5 do `CONTINUAR_AQUI.md` (RG-6, estações de teste, camadas B e C, grade diária, `REPROVADOS.csv`, quadro) e as versões de volume daqui, se ele escolher a R-1 (a).
4. **Os arquivos que só estão no Drive** (automáticas de 2026, 90 MB; GHCN-Daily, 222 MB; e o BR-DWGD, 1,9 GB, para a P10). O BDMEP e as automáticas de 2000 a 2025 já estão na Release `bruto-inmet`. A fila do GitHub não entra no Drive dele. Ou vão para uma Release, com o SHA-256 conferido, ou a P0 dessas redes roda no Colab.
5. O arquivo único com os números do `regras` da rodada real.
6. Antes do primeiro disparo: as listas do CHIRPS com o SHA-256 (VZ-1; item (10)) e a última data do CHIRPS lida no Earth Engine e registrada (PS-1); D39 l.614-615.
7. A nota datada no fim do D39 com as decisões de 20 e 21/12 (passo 6 do `CONTINUAR_AQUI.md`), com "pode" próprio.
8. O `ALTITUDE_SRTM_estacoes.csv` (item (12)), que ele gera no Colab e a P1 lê; e a escolha dele sobre a estação sem valor no SRTM, se houver.

## 6. Escolhas do responsável
**(R-1) Como fazer a fase 1 caber:**
- **(a) RECOMENDADO:** escrever as quatro versões de volume (duplicatas, QC, validação cruzada e decisão), cada uma aceita só se der a mesma saída que a função de hoje nos testes e em dados sintéticos. Protege o protocolo, que não muda; custa quatro códigos novos com teste e revisão.
- **(b)** manter o código e cortar por região com uma faixa de vizinhas em volta: acelera a validação cruzada (conta: com cerca de 200 estações por bloco, perto de 10 h de processador por passada e 300 h nas 31), mas só dá o mesmo resultado se a faixa garantir as 5 vizinhas de cada dia; o QC pode dar marca diferente perto dos cortes.
- **(c)** validar só uma amostra dos dias: resolve o tempo, mas muda o protocolo (emenda) depois de tudo fixado.

**(R-2) Onde rodar a P0 das redes que só estão no Drive:**
- **(a) RECOMENDADO:** copiar os arquivos para uma Release do repositório, e a fila lê tudo de lá. Antes, conferir a licença de cada fonte, porque o repositório é público.
- **(b)** rodar essa leitura no Colab dele e guardar só o arquivo compacto; o compacto também iria para uma Release pública, para a fila ler, com a mesma conferência de licença.

## Nota datada de 23/12/2026: na P7, a escolha dos candidatos é feita uma vez só, decidido pela recomendação (rever)

Autorização: modo automático do responsável (23/12/2026, 21:27:51 UTC, 18h27 de Brasília; texto inteiro no registro/SAB_V2_DECISOES.md, nº 369). Só a execução muda; nenhuma regra, número ou margem do protocolo muda. A validação de dentro (VA-1, RC-1 e RB-1) não usa o modo da validação de fora. Na krigagem, no satélite e na anomalia, que levam quase todo o tempo, ela é feita numa parte própria ("P7 … escolha"), e os dois modos ("blocos" e "uma estação") usam a mesma. Nos outros concorrentes segue como estava, com a escolha repetida em cada modo. Nos testes sintéticos, a escolha e os erros dos dois modos são os mesmos de antes, número por número.

Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Rodar na fila pede "pode" próprio. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: na P7, a parada é por variável, e as normais são contadas antes, decidido pela recomendação (rever)

Autorização: modo automático do responsável (23/12/2026, 21:27:51 UTC, 18h27 de Brasília; texto inteiro no registro/SAB_V2_DECISOES.md, nº 369). Nenhuma regra, número ou margem do protocolo muda.

1. **Parada por variável.** Se um concorrente obrigatório não puder ser calculado, a variável dele para, sem decisão, e as outras seguem. Antes, o programa inteiro parava. Tirar um concorrente continua pedindo emenda do responsável.
2. **Contagem das normais, antes de qualquer erro da P7.** O NORMAIS_CONTAGEM.csv diz, por variável, região e mês, quantas estações das dobras têm normal e quantas ficam fora pela NA-1, pela MD-1 ou por não ter dado no período da normal. Com extras['até'] = 'normais', a rodada para depois dele. A primeira ida à fila para ali, para o responsável ver a contagem.
3. **Contagem dos dias da P7.** O CONTAGENS_P7.csv diz, por variável, concorrente e modo, os dias com medida, os previstos e os sem previsão. ⚠ A comparação usa só os dias em comum (AL-1): se a anomalia da precipitação ficar sem previsão em muitos dias de precipitação, ela é comparada quase só nos dias secos, e é este arquivo que mostra.
4. **A NA-1 e a MD-1 não mudam.** Mudar a regra dos meses completos é decisão de método, do responsável, por emenda, antes de ver qualquer erro da P7 na precipitação. ⚠ O teste das camadas B e C (E1-A) roda antes desta contagem e mostra erros da referência na precipitação, por fonte; nenhum é da anomalia.

Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Rodar na fila pede "pode" próprio. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: P7 em pedaços por dobra, decidido pela recomendação (rever)

Autorização: modo automático do responsável (23/12/2026, 21:27:51 UTC, 18h27 de Brasília; texto inteiro no registro/SAB_V2_DECISOES.md, nº 369). Só a execução muda; nenhuma regra, número ou margem do protocolo muda. Vale no lugar da divisão da P7 por ano, na tabela e no texto da seção 4.

1. **Pedaços.** A escolha dos candidatos da krigagem, do satélite e da anomalia, e o erro de fora deles quando for preciso, podem ser feitos em n pedaços. n é múltiplo do número de dobras, e cada pedaço leva as estações de uma dobra só, ou uma fração delas em ordem de código. Todo pedaço lê a rede, os dias e as séries inteiras; só as estações previstas são divididas. O corte é por dobra porque a estação de uma dobra só usa os treinos sem ela e sem ela e mais uma, e cada pedaço prepara só esses.
2. **Um trabalho, uma parcela.** extras['parcela'] = {'parte', 'k', 'n'}: o trabalho faz só aquela parte da P7, ou o pedaço k de n dela. Se faltar uma parte anterior (leitura, P1-P6, covariáveis, escolha), ele para e diz qual; não a calcula nem lê o Earth Engine.
3. **Juntar.** Só com todos os pedaços, da mesma chave, com o SHA-256 certo, sem estação faltando nem repetida, e com o mesmo Python e o mesmo numpy. Se faltar algum, ou se forem de outra rodada, a variável para com a lista, e a conta inteira não é refeita calada. A escolha pela mediana é feita ao juntar.
4. **Mesma saída.** Nos testes sintéticos, dividido = inteiro, bit a bit, na mesma máquina. Entre processadores diferentes, as últimas casas podem mudar (num teste sintético do revisor, até 8 × 10⁻⁸ mm, com as mesmas escolhas). Por isso cada pedaço registra o processador e as opções numéricas, e o trabalho da fila deve fixar OPENBLAS_NUM_THREADS, OPENBLAS_CORETYPE e NPY_DISABLE_CPU_FEATURES.
5. **Tempo, por conta e não medido no GitHub.** Com 20 pedaços, a escolha da krigagem da precipitação ficaria em 1,6 a 2,4 h por pedaço, e a da anomalia, em cerca de 2,2 h, contra o limite de 6 h de um trabalho. O tamanho das dobras varia, e o maior pedaço demora mais. Na precipitação são 84 trabalhos: 60 das três escolhas (3 × 20), 20 do erro de fora da anomalia (2 modos × 10) e 4 do erro de fora da krigagem e do satélite, inteiros.
6. **Ordem na fila:** (a) escolha da krigagem e do satélite, e as duas etapas; (b) erro de fora da krigagem e do satélite, e escolha da anomalia; (c) erro de fora da anomalia; (d) juntar e P8.
7. **Falta:** o arquivo da fila (workflow), que não foi escrito; medir o tamanho do que cada trabalho baixa e o tempo da P0 repetida em cada um (o rodar() confere de novo o SHA-256 dos arquivos brutos e divide os ZIPs antes da parcela); e conferir a licença de cada fonte antes de guardar as partes em artefato, porque o repositório é público (R-2).

Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Rodar na fila pede "pode" próprio. Nada aqui é o "pode gravar" do V2.

## Nota datada de 23/12/2026: a ordem das primeiras idas à fila (corrige as notas dos nº 385, 387 e 388)

A nota do nº 385 (fim do PROTOCOLO_D39_GRADE_PROPRIA.md) diz que a primeira ida à fila grava o cadastro e para nas marcas do CHIRPS; a do nº 387 (acima) diz que a primeira ida para na contagem das normais. As duas não podem ser a primeira: com o satélite nas regras (decisão.satélite), o encadeamento para sem as marcas, antes do controle de qualidade e, portanto, antes das normais. A ordem é esta. Antes da primeira ida, ficam prontos e não mudam mais: o código, as regras com a lista dos concorrentes, a decisão.satélite e a data final do CHIRPS (PS-1, lida no Earth Engine com "pode" próprio), e o arquivo das altitudes do SRTM. A chave de cada parte leva o código e as regras: se um deles mudar entre as idas, a P0 e a P1-P6 são refeitas.

1. **Primeira ida:** a leitura (P0) e o CADASTRO_PRECIPITACAO.csv; a rodada para porque faltam as marcas.
2. **Fora da fila:** o responsável roda a celula_marcas_vz1.py no Colab, com esse cadastro, e leva o MARCAS_CHIRPS.csv e a ficha à rodada.
3. **Segunda ida,** com extras['arquivo_marcas_chirps'] e extras['até'] = 'normais': o teste das camadas B e C, a P1-P6 e o NORMAIS_CONTAGEM.csv; a rodada para ali, e o responsável vê a contagem. Nada das covariáveis nem do Earth Engine é pedido. Outra trava do protocolo (OD-2 ou BI-1) pode parar a rodada antes.
4. **Terceira ida:** só as covariáveis (ERA5-Land e CHIRPS), lidas no Earth Engine, porque uma parcela não o lê. ⚠ Hoje o programa não tem como parar logo depois delas: extras['até'] só aceita 'normais', extras['parcela'] só aceita partes da P7, e sem parcela a rodada segue para a P7 inteira. Falta escrever essa parada (extras['até'] = 'covariáveis'), com teste antes, num item próprio, e antes da primeira ida, por causa da chave.
5. **Da quarta em diante:** a P7 em parcelas, na ordem do item 6 da nota do nº 388; depois a P8 e as seguintes. ⚠ A ida que junta e decide roda sem parcela e lê de novo, no Earth Engine, os anos que ficaram com dia sem produto.

Cada ida, a célula do Colab e a leitura no Earth Engine pedem "pode" próprio. Esta nota não muda nenhum código, regra ou número. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2.

## Nota datada de 26/12/2026: não mudar o que entra na chave do banco das covariáveis (nº 478)

Enquanto o banco das covariáveis for usado, não mudar `leitor_covariaveis_d39.py`, `pontos_d39.py` nem `compacto_d39.py`, nem os pontos (cadastros), a data final ou o raio: a chave do banco inclui o SHA desses módulos e esses valores (`banco_covariaveis_d39.py`, `chave_do_ano`), e a leitura (cerca de 22 h) teria de ser refeita. O arquivo cifrado das camadas (rodada 51845092509) já não serve com o código de hoje (nº 474). Recomendação: juntar o código que falta antes da próxima ida, para refazer o teste das camadas uma vez só. Nenhuma regra, número ou código muda com esta nota.

## Nota datada de 26/12/2026: até a P7, "o mesmo commit" passa a ser "o mesmo código da conta" (nº 485)

Autorização: a mensagem dele de 26/12/2026, 14:58:30 UTC (11h58 de Brasília), no chat do projeto (texto no registro/SAB_V2_DECISOES.md, nº 485). Muda, só nisto, a regra comum da seção 4: nas partes até a P7, o que está no manifesto com o SHA-256 certo é pulado quando o código que faz a conta é o mesmo (o `programa_fase1_d39.py` e o que ele importa, menos o que só é usado depois da P7). Da P8 em diante vale o código inteiro, como antes. Entradas e regras diferentes continuam refazendo as partes. O detalhe está na nota de mesma data no PROTOCOLO_D39. Nada roda. Nada aqui é o "pode gravar" do V2.
