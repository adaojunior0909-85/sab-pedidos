# Textos prontos para gravar: pontos a) a f), i) e j) (23/12/2026)

Revisão: subagente Opus com o texto do .claude/agents/decisor-sab.md, duas voltas em 23/12/2026 sobre o commit 42dda8e. Primeira: 9 ❌, quase todos de texto, corrigidos. Segunda: nenhum ❌; as ⚠ foram aplicadas depois dela.

Para o thread da fila, o único que grava. Um commit por ponto, na ordem abaixo. O número (nº) é o próximo livre do diário.
Autorização, igual em todos (copiar): palavras do responsável (23/12/2026, 21:27:51 UTC, 18h27 de Brasília): "MODO AUTOMÁTICO DO SAB. Exceção às minhas regras 0, 0b e 9 (um "pode" por ação), até eu escrever "para" ou até 31/12/2026, só no validacoes-2: [...] (2) Nos pontos a) a f), i) e j) da lista de decisões, e nos que surgirem na fila, seguir a opção recomendada pelo decisor-sab sem me perguntar: gravar cada uma como decisão minha, com nota datada no protocolo quando for o caso, e com a marca "decidido pela recomendação (rever)". [...] Não é o meu "pode gravar" do V2."

Acrescentar uma vez, no registro: "As letras são as da lista da mensagem dele de 23/12/2026, 19:53 UTC, 16h53 de Brasília." Esta revisão cobriu só o texto: o código dos itens 4, 7 e 8 pede revisão própria do decisor-sab antes do commit.

Fecho de toda nota de protocolo, menos a do item 5, que tem fecho próprio: "**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, os testes e SHA-256 fixados, a lista congelada, as margens, as sementes e o sorteio gravado. Regra 5: a fase 1 do D39 não rodou; nenhum resultado que esta nota afeta foi visto. Nada aqui é o "pode gravar" do V2."

---

## 1) Ponto d), parte 1: homogeneidade que alterna (nº 356) — PRIMEIRO, antes de 31/12
**Onde:** nota datada no fim do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md, topo do registro, diário, CONTINUAR_AQUI. **Código:** nenhum (o de hoje já faz assim). **QV-4:** não muda.

> ## Nota datada de 23/12/2026: leituras da homogeneidade que alterna (LA-3, nº 356), confirmadas pela recomendação (rever)
> Ficam confirmadas as três primeiras leituras declaradas na nota da LA-3 (l.1393), sem mudar o código; a (4), a contagem no quadro, vem com o código do quadro:
> 1. "a mesma data" é a da última quebra confirmada, porque é ela que decide quais dias são reprovados;
> 2. "as voltas que se repetem" são as voltas depois da primeira vez da lista repetida, até a volta em que ela se repete, inclusive; a primeira vez não conta, porque pode ter saído de outra lista de estações excluídas; a estação que só teve quebra antes delas não leva nada;
> 3. o aviso "homogeneidade não concluída" é um só por estação e variável, sobre o período que sobrou do controle.
>
> Efeito: quando a lista se repete, a estação só perde dias se a quebra for a mesma em todas as voltas do ciclo; se as 10 voltas acabarem sem repetir nem estabilizar, não perde nenhum; com duas listas seguidas iguais, nada muda. A estação que fica com aviso será contada no quadro. Custo: uma quebra verdadeira que só apareça em parte das voltas fica na grade, com aviso.

## 2) Ponto d), parte 2: leituras dos nº 341 a 353, 358 e 360
**Onde:** a mesma forma, num commit só. **Código:** nenhum. **QV-4:** não muda.

> ## Nota datada de 23/12/2026: leituras do código dos nº 341 a 353, 358 e 360, confirmadas pela recomendação (rever)
> Ficam confirmadas, como estão no código, as escolhas que esses registros marcaram "para ele rever" (o texto inteiro de cada uma está no registro do número):
> - **Mexem no controle de qualidade:** nº 352 (listas global e extra do CHIRPS juntas; célula de arredondamento além do 1 km; só acrescenta marcações); nº 348 (insolação: "seguidos" é a ordem das datas, sem os dias pulados; estação sem latitude fica sem insolação aprovada); nº 351 (piranômetro que perdeu dados antes de uma quebra entra como referência com o que restou; código igual nas duas redes é erro); nº 358, item 3 (na leitura sem a correção da data, o controle é refeito e só as marcas das guardadas valem; não pesa na decisão).
> - **Radiação solar:** nº 349 (piranômetro é o das automáticas do INMET; latitude da convencional; convencional sem região ou latitude não é estimada; duas automáticas a no máximo 1 km contam como dois pares).
> - **Interpolação e grade:** nº 342 (krigagem: satélite como concorrente à parte; regressão nacional do dia, sem pesos; dia sem covariável, ou com menos estações que coeficientes, sem previsão; limites físicos; alcance como no gstat, em que o alcance prático da exponencial é três vezes ele; no empate do ajuste, o maior alcance; as estações do mesmo sítio saem da regressão e das vizinhas, mas o variograma é o da dobra; em "uma estação de fora", o variograma é o da dobra de blocos dela; menos de 3 classes com pares para o processo); nº 345 (sem o gradiente fixo de 0,0060 °C/m; limites no valor final; o "coeficiente do Brasil" é o do candidato único para o Brasil); nº 346 (probabilidade igual ao limiar conta como precipitação; a quantidade usa as 5 mais próximas entre as que passaram de 0,5 mm, que podem não ser as 5 da probabilidade); nº 347 (pontos do ERA5-Land e do CHIRPS: soma negativa zerada antes da bilinear, valor mais próximo com a distância registrada e sem distância máxima, radiação solar negativa sem dado, como o 0, empate de distância sem regra fixa, ponto fora da área lida é erro, o CHIRPS vale para o dia D até a data da última imagem); nº 343 (valor interpolado não é ajustado e é contado; evapotranspiração de referência negativa vai a 0 e é contada; pixel sem vizinha, altitude ou covariável fica sem valor; na krigagem, os valores cortados pelos limites não são contados; pressão de vapor de saturação pela FAO-56, e não a do motor (nº 202); sem os outros cortes do motor, como o da radiação de ondas longas).
> - **Satélite:** nº 350 (quebra de 1981: testes como o qc_d39 os roda; mês com 0 mm na medida ou numa previsão sai; a data da quebra é o primeiro mês com valor a partir da data média; a série entra sem tirar a média de cada mês do calendário).
> - **Teste das camadas B e C:** nº 358, itens 1 e 2 (na cruzada preveem-se só as da camada A na grade, na guardada todas; métricas por estação em 1961–2025, sem mínimo de dias); nº 360 (coordenada do cadastro; estação sem coordenada para o programa; distância até o centro do pixel; no empate, o primeiro pixel).
> - **Programa, saídas e textos:** nº 344 (divisão por estação; lista dos concorrentes obrigatórios; CSV ruim num ZIP para a rodada); nº 341 (décadas de ×1 a ×0; camada A sem efeito "com e sem a fonte"; códigos a mais no REPROVADOS.csv); nº 353 ("BR-DWGD como está, com aviso", com as três exceções; fonte = definitiva em 1961–2025).
>
> **Custos declarados:** no nº 342, a vizinha do mesmo sítio ainda conta no variograma quando o sítio cruza a linha de um bloco (não medido); no nº 358, item 2, a estação com poucos dias pesa igual às outras.
>
> **Volta para ele antes do "pode gravar":** a contagem do nº 343, se houver pixel-dia com a temperatura mínima do ar maior que a máxima. O valor não é ajustado aqui, e esses pixels-dia também entram no déficit de pressão de vapor e na evapotranspiração de referência; o que fazer com eles não está decidido.

## 3) Ponto a): par de estações sem regra na rodada principal
**Onde:** só no topo do registro, no diário e no CONTINUAR_AQUI (a OD-2 já está no protocolo, l.435). **Código:** nenhum. **QV-4:** não muda.

> **23/12/2026: PAR SEM REGRA ENTRE A CAMADA A E A B OU C NA RODADA PRINCIPAL: MANTIDA A OD-2 (só texto), decidido pela recomendação (rever).** Fora do teste das camadas, o par duplicado sem regra de fonte original continua "A_DECIDIR": a rodada para antes do controle de qualidade e os pares são mostrados ao responsável. Pelo código (duplicatas_d39.py, fonte_original), seguem sem regra: INMET × ANA cuja operadora não é o INMET, fora dos 3 pares da escolha 3; ANA convencional × telemétrica (só 2026, fora de 1961–2025); e INMET convencional × automática (as duas na camada A). No controle parcial de 11/12, só da precipitação e sem o GHCN-Daily, os únicos pares "a decidir" foram os 3 da escolha 3, já resolvidos. As variáveis do ar não foram olhadas. Por isso a parada é possível, mas pouco provável na precipitação. Alternativa não seguida: estender a DC-1 à rodada principal, que decidiria pares que ninguém viu.

## 4) Ponto b): fonte da camada B sem nenhuma estação numa variável
**Onde:** nota no fim do PROTOCOLO_D39, registro, diário, CONTINUAR_AQUI, junto com o código. **Código:** camadas_d39.py (l.290, em decidir_juntas, e l.331, em entra_na_grade; a l.309, das juntas, não muda) e camadas_metricas_d39.py (l.176; e testar() passa a devolver a situação de cada fonte sozinha, que hoje não sai), com teste antes (teste_camadas_d39.py e teste_camadas_metricas_d39.py). **QV-4:** nenhum dos dois está na lista.

> ## Nota datada de 23/12/2026: fonte sem nenhuma estação na variável, no teste das camadas B e C (NS-1), decidido pela recomendação (rever)
> 1. Quando a fonte das camadas B ou C não tem nenhuma estação com dado na grade numa variável, depois do controle de qualidade, as duas grades são a mesma e a diferença é 0. Hoje isso sai "entra com aviso" na camada B.
> 2. **Regra:** essa fonte sai "sem estação": não entra, não é contada como aprovada, não chama a conferência das fontes juntas e não vai para a rodada principal. Ela continua na família de Holm, com p = 1, e o tamanho fixo da família (E2-A) não muda.
> 3. Efeito: em geral a grade fica igual, e muda só o que o quadro diz. A grade pode mudar em dois casos: onde uma estação dela, que no teste saiu como duplicata da camada A (DC-1), tiraria a da camada A na rodada principal (DF-1); e onde uma estação dela, mesmo fora da grade, serviria de vizinha no controle refeito com as fontes aprovadas (E4-A).

**Testes a escrever antes:** (i) fonte B sem estação numa variável sai "sem estação" e não "entra com aviso"; (ii) com outra fonte aprovada, as juntas não são chamadas e entra a aprovada sozinha; (iii) o p de Holm das outras fontes é igual ao de antes; (iv) fonte C sem estação sai "sem estação"; (v) com uma estação que seja, nada muda; (vi) entra_na_grade da fonte "sem estação" é False; (vii) a situação aparece na saída de testar(); (viii) o caso 1 do teste_camadas_d39.py (grades iguais, mas com estações) segue "entra com aviso", sem mudar o caso; (ix) no programa, a série da fonte sem estação não vai à rodada principal.

## 5) Ponto e): T2 da evapotranspiração real na grade
**Onde:** nota no fim do pesquisa/PROTOCOLO_D38_TRATAMENTOS.md, nota datada no item 3 da Emenda de desvio do mesmo protocolo, na escolha 6 de 13/12 (registro, l.851 no 42dda8e), na tabela A2 (l.1043) e no CONTINUAR_AQUI (l.181 e l.199); registro e diário. **Código:** nenhum. **É o primeiro da lista de revisão dele, porque reabre decisão.** **QV-4:** não muda.

> ## Nota datada de 23/12/2026: o T2 da evapotranspiração real sai da primeira gravação do SAB_V2 (T2-F), decidido pela recomendação (rever)
> **Reabre**, só neste ponto, a escolha 6 de 13/12 e o item 3 da Emenda de desvio de 21/12 ("T2 só em 1961–1979 e 2020–2025, com aviso"), e adia, sem revogar, a adoção do T2 no SAB_V2 (D14, emenda 2, V4.md; D38 §1). O ponto já estava em aberto no registro (22/12, l.255) e na PASSAGEM_2026-12-21_NOITE.md (l.60: "fazer o código ou deixar fora da primeira gravação, com aviso").
> 1. **Regra:** na primeira gravação (1961–2025), a evapotranspiração real fica sem o T2 em todo o período, com aviso do viés. O T2, o T2m e o T2λ ficam para a versão seguinte, com a fase 2 do D38.
> 2. **Motivos:** (i) o T2 só existe por bacia e ano; não há regra nem código para o pixel; (ii) aplicado só nas pontas, ele deixaria um degrau em 1979/1980 e em 2019/2020. O tamanho só foi medido nos anos hidrológicos de 2019/20 a 2024/25: a mediana, entre as bacias, da evapotranspiração real média anual passa de 903 para 1.155 mm no Atlântico Nordeste ocidental (+252 mm, +28%, 25 bacias), de 852 para 1.052 mm no Parnaíba (+200 mm, +23%, 9 bacias) e de 939 para 926 mm no Brasil (−13 mm, −1%, 441 bacias); (iii) o T2, testado fora da amostra, teve veto no Brasil contra o GLEAM (1981–2000 e 2001–2018) e contra o MOD16 (2001–2018).
> 3. **Custo:** perde-se a melhora do balanço nas pontas: |viés| de 10,7% para 4,7% em 1961–1979 e de 11,2% para 5,5% em 2020–2025 (anos hidrológicos de 2019/20 a 2024/25).
> 4. O corte da evapotranspiração real na de referência, só em 2026, não muda.
> 5. **Regra 5, desvio declarado:** os resultados do T2 já tinham sido vistos (V4 do D14; D38 §1, 12/12/2026), e nos dois períodos a regra deu "executar". O T2 sai da primeira gravação porque não existe no pixel e deixaria degraus na série, e não por reprovação. Nenhuma margem, classe ou regra muda.
>
> **Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, as margens e as sementes. Nada aqui é o "pode gravar" do V2.

**Alternativa (T2-D):** manter a escolha 6 e escrever o T2 na grade; pede antes uma emenda com a regra do pixel (entradas, pixel fora das bacias, transição nos anos de virada).

## 6) Ponto f): rótulo da versão
**Onde:** nota no fim do PROTOCOLO_D39 (fecha o item 4 da nota (c)), registro, diário, CONTINUAR_AQUI. **Código:** nenhum (a montagem_v2 recebe o rótulo de quem chama). **QV-4:** não muda.

> ## Nota datada de 23/12/2026: valor de `versao` na primeira gravação do SAB_V2 (VR-1), decidido pela recomendação (rever)
> 1. **Regra:** `versao` = "V2.0", igual em todos os dias de 1961 a 2025 da primeira gravação (e em `versao_AAAAMMDD` da imagem mensal, FD-1).
> 2. **Motivo:** segue o rótulo que o projeto já usa no algoritmo do SAB_V1 ("V1.7", "V1.8", "V1.9"). A origem do dado fica em `fonte`.
> 3. **Atenção no dicionário:** no SAB_V1, `versao` guarda a origem do dia (por exemplo, "provisoria_gfs...") e o algoritmo fica em `versao_algoritmo`; no SAB_V2, `versao` é a versão e `fonte` é a origem.
> 4. O rótulo das gravações seguintes (2026, fase 2) não é decidido aqui.

## 7) Ponto i): arquivo das altitudes com postos do BR-DWGD
**Onde:** nota no §11 do pesquisa/resultados_d39/FONTES.md, registro, diário, CONTINUAR_AQUI. **Código:** o leitor do CSV do SRTM, que ainda não existe (nº 344, "Falta"); módulo novo, com teste antes. **QV-4:** não muda.

> **[Nota de 23/12/2026, decidido pela recomendação (rever), AL-F]** O ALTITUDE_SRTM_estacoes.csv tem 22.922 linhas do cadastro e 14.170 de postos de precipitação do BR-DWGD, para os quais não foi achada licença. (1) O arquivo inteiro continua só no Drive do responsável e não vai ao repositório nem a uma Release. (2) A fase 1 usa só as 22.922 linhas do cadastro; o leitor ignora as do BR-DWGD e diz quantas ignorou. (3) Se a fila precisar do arquivo, vai um arquivo novo, só com as linhas do cadastro e com SHA-256 próprio; publicar esse arquivo pede "pode" próprio. (4) Na 83490 e na 83615 vale o SRTM do ponto corrigido (463 m e 296 m, lidos nos postos 1841014 e 2052001), e não o do arquivo, que foi lido nos pontos antigos.

**Testes do leitor:** linha do BR-DWGD não entra e é contada; valor desconhecido na coluna `fonte` para (a que fica é "cadastro do sorteio"); "sem SRTM" vira sem valor, e a estação segue com a altitude do cadastro e o aviso, ou para se não tiver nenhuma (ALT-1A); a 83490 e a 83615 saem com 463 e 296; estação do cadastro sem linha para, como já faz o encadeamento; SHA-256 conferido.

## 8) Ponto j): listas de estações do CHIRPS
**Onde:** nota no §10 do FONTES.md, nota no fim do PROTOCOLO_D39 (VZ-1), registro, diário, CONTINUAR_AQUI. **Código:** célula do Colab que calcula as marcas e entrada nova no encadeamento_volume_d39.py e no programa_fase1_d39.py, com teste antes. **QV-4:** nenhum dos dois está na lista.

> ## Nota datada de 23/12/2026: as listas de estações do CHIRPS não são publicadas; a VZ-1 usa as marcas prontas (LP-N), decidido pela recomendação (rever)
> 1. A autorização do CHC (22/12/2026) diz "You may download these station lists". Ela não fala em republicar. O CHIRPS v2 é de domínio público (PROTOCOLO_D41, l.126), mas isso não é dito das listas.
> 2. **Regra:** as listas, inteiras ou em parte, não vão ao repositório, a uma Release nem a artefato do GitHub. Elas ficam no Drive do responsável.
> 3. Hoje a fila não entra no Drive do responsável (ROTEIRO_FASE1_D39.md, l.80) e só baixa de lá arquivo compartilhado por link, e compartilhar as listas assim seria publicá-las. Ler com a credencial, como faz o converter_xlsx.yml, é outro caminho, não avaliado aqui. Por isso a marcação da VZ-1 é feita numa célula do Colab, que o responsável roda, com o mesmo código (satelite_d39.marcados_chirps e unir_listas) e o cadastro da leitura da rodada, com as coordenadas corrigidas (LAT-4 e LON-1). Entram todas as estações do cadastro com precipitação, inclusive as guardadas (VZ-1 (b)), em todos os meses da PS-1. A data final da PS-1 é entrada da célula, que para sem ela. Sai um CSV só com a rede, a estação, o ano e o mês marcados das nossas estações, com o SHA-256 do CSV, do cadastro (lista de rede, estação, latitude e longitude) e do conjunto das listas. O programa lê esse CSV no lugar das listas, e para se o SHA-256 do cadastro não for o da rodada.
> 4. Leitura declarada: a marca é resultado nosso, e não a lista; ela diz que há uma estação do CHIRPS a até 1 km (ou na célula de arredondamento), e a publicação cita Funk et al. (2015).
> 5. Pedir ao CHC para republicar as listas é opcional e fica com o responsável. Rodar a célula, e levar o CSV das marcas ao repositório ou a uma Release, pedem "pode" próprio dele.

**Testes a escrever antes:** as marcas lidas do CSV dão a mesma decisão que as listas, nos casos sintéticos; cadastro diferente para; mês sem lista legível sai marcado, como hoje; a estação guardada é marcada; sem a data da PS-1, para. **Depende de outro ponto:** a data da PS-1 (`regras['satélite']['fim']`) ainda não existe no regras_producao_d39.py, que é da lista da QV-4.

---

## Não gravar: pontos que esperam o "pode" dele
- **c) Noronha (BR000082400):** a recomendação é tirar, mas o código está no regras_producao_d39.py (l.81), que é da lista da QV-4.
- **g) bucket** e **h) rastro_pacotes:** proibidos sem "pode" próprio. No h), a recomendação é encerrar o item: a rodada de 16/12 já cumpriu o prazo.

## Para a lista final do thread da fila (não estão em d))
As leituras dos nº 365, 367 e 368 e a definição do CSIL também estão marcadas "para ele rever". As leituras declaradas do nº 354 (AI-1) não estavam na lista dele, e o código é da QV-4.
