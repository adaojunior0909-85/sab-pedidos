# RASCUNHO dos limites do §3 do D39 que faltam: Angström, conversão do vento, interpolação e rede guardada

**Situação: rascunho, sem escolha e sem gravar no protocolo, criado pela escolha 11-1 do responsável em 15/12/2026 ~10h56 de Brasília.**
Palavras do responsável (15/12/2026, ~10h56 de Brasília, resposta à segunda lista em lote de 15/12; quebras de linha marcadas com " / "): "[...] / Item 11 (rascunhos de Angström, conversão do vento, interpolação e rede guardada), opção 11-1 (RECOMENDADO) / Pode, só texto, no validacoes-2, com conferência no GitHub. Nada grava no protocolo, roda ou vai ao Earth Engine."
Escolher cada opção é do responsável, item a item, com "pode" próprio. Gravar a emenda dos limites no `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` e no topo do `registro/SAB_V2_DECISOES.md` é item posterior, com "pode" próprio (regras 0 e 9; D39 l.227-231). Nada aqui roda, grava no Earth Engine ou muda código. Preparado pelo decisor-sab em 15/12/2026; citações conferidas no validacoes-2 em 6e7f9e4.

Marcas: **[protocolo]** já fixado, com arquivo:linha; **[escolhido]** escolha do responsável já registrada (rascunho ou registro); **[proposta]** número ou regra nova, só proposta; **⚠** não conferido.

## 0. Regra 5 e o que já está fixado
- A grade do D39 não rodou, não houve sorteio da rede guardada e não existe comparação da grade própria com o BR-DWGD (D39 l.261-262 e l.306-307). Nenhum coeficiente de Angström foi calibrado e nenhuma razão de vento entre duas alturas foi medida no SAB.
- Já vistos, declarados: os métodos e os erros publicados pelo autor do BR-DWGD (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` l.21-26 e l.92-97); a radiação solar do SAB contra 445 convencionais do INMET pela insolação, com os coeficientes genéricos (−0,08 MJ/m², −0,5%; `registro/ESTATISTICAS.md` l.50); as contagens do `qc_2b2` parcial (D39 l.306-307). Nenhum mede coeficiente calibrado, razão de vento ou erro de interpolador da grade própria.
- Fica como está e não volta aqui: a velocidade do vento [escolhido] (média escalar, eq. 47 da FAO-56, altura do metadado; `RASCUNHO_EMENDA3_D39.md` l.59; escolha 7-1, `registro/SAB_V2_DECISOES.md` l.7); a comparação das duplicatas antes da conversão [escolhido] (DA6-1, `RASCUNHO_EMENDA3_D39.md` l.333); o vento e a radiação solar na homogeneidade em ln da razão e a quebra confirmada [escolhido em 12/12 02h34] (l.56, l.186-187 e l.190-192); a faixa e a consistência da radiação solar (l.46, l.144 e l.153); estações a ≤ 1 km não são vizinhas entre si (item 11, l.53); o relevo do SAB (item 15, l.57); Holm, blocos e p do pixel [escolhido] (H2, B3, PP1; l.238-241); a semente do bootstrap do D39, a fixar no "pode" que gravar a emenda 3 (l.240); toda a etapa 2 da R1 a 0,1° [escolhido] (decisão de 15/12 ~08h53, commit cb4a080; `RASCUNHO_EMENDA_RESOLUCAO_D39.md` l.21 e l.29).
- O teste sintético já previsto cobre os quatro assuntos (`FALTA_PARA_RODAR_2026-12-13.md` l.53-55) e usa as opções que forem escolhidas.

## 1. Angström das convencionais (D39 §3, passo 3, l.106-107)
[protocolo] "coeficientes de Angström calibrados por região e mês contra os piranômetros das automáticas próximas, no lugar dos genéricos 0,25/0,50" (l.106-107). Os genéricos são os do autor: radiação solar (Rs) = (0,25 + 0,50·n/N)·Ra, com Ra e N pela FAO-56 (BRDWGD l.25). Falta fixar: o que é "região"; o que é "próximas"; como ajustar; o que fazer onde não há par; se a troca é conferida.

(AN-a) Unidade da calibração
- AN-1: as 5 regiões × 12 meses (as regiões dos estratos do D37 e do D38; D37 l.51; D38 l.475). Protege: o texto literal "por região e mês" e os mesmos estratos do quadro. Custo: coeficiente que muda na divisa dá degrau entre estações vizinhas dos dois lados (o efeito do D26, l.11-13), atenuado porque a interpolação vem depois.
- AN-2: por par (convencional × automática) e mês; a estação sem par fica com o coeficiente da sua região × mês (AN-1). Protege: o clima local (litoral, serra). Custo: muda o "por região" do l.106 (desvio declarado na emenda); coeficiente de um par só é mais ruidoso.
- AN-3: 5 climas (aridez, os do D37 e do D38) × 12 meses. Protege: agrupa por regime de nebulosidade, não por divisa política. Custo: muda o "por região" (desvio declarado); ⚠ a relação entre o clima de aridez e os coeficientes não está conferida no repositório.

(AN-b) Que pares entram ("automáticas próximas")
- AN-4: só pares co-localizados, a ≤ 1 km (o limite de co-localização da `ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md` l.34 e do item 11, l.53), com ≥ 365 dias em comum depois do QC [proposta; 365 como o mínimo da ESP l.37]. Protege: o mesmo céu nos dois instrumentos. Custo: menos pares; ⚠ quantos pares a ≤ 1 km existem por região não está conferido.
- AN-5: pares até um raio maior, a fixar pelo responsável [proposta, sem número], com o mesmo mínimo de dias. Protege: mais pares onde há poucas estações. Custo: nebulosidade diferente entre os dois pontos entra no coeficiente; é um número novo.

(AN-c) Ajuste
- AN-6: regressão linear de Rs/Ra contra n/N nos dias em comum (Rs do piranômetro, soma de 0–24 UTC, como no BR-DWGD, BRDWGD l.25; n da convencional; Ra e N pela FAO-56), só com os dias aprovados no QC da emenda 3 nas duas séries. Protege: é a forma da própria equação. Custo: ⚠ a janela do dia da insolação das convencionais não está conferida (o BR-DWGD diz que a leitura das convencionais não é informada, BRDWGD l.114).
- AN-7: a mesma regressão nas médias mensais de cada par. Protege: menos ruído de nuvem que passa entre os dois pontos. Custo: menos pontos por ajuste; o coeficiente vale para o dia, mas foi ajustado no mês.

(AN-d) Onde não há pares suficientes (com qualquer opção de AN-a)
- AN-8: a célula com menos de 3 pares válidos [proposta; 3 como o mínimo de vizinhas do D38 l.76-77] fica com os genéricos 0,25/0,50, com o aviso "Angström genérico" na ficha e no dicionário. Protege: nenhuma estação fica sem radiação solar. Custo: mistura de coeficientes; o aviso fica.
- AN-9: a célula sem pares usa o coeficiente da célula vizinha (mês vizinho da mesma região ou região vizinha do mesmo mês). Protege: evita o genérico. Custo: regra nova de vizinhança; pode criar degrau no calendário.

(AN-e) Conferência da troca
- AN-10: só leitura. Erro (viés e RMSE, em MJ m⁻² d⁻¹ e %) do coeficiente calibrado × genérico, deixando um par de fora, por região e mês; a troca vale como o l.107 diz. Protege: o texto do protocolo, sem régua nova. Custo: onde o calibrado não ajudar, ele entra igual (o §4 julga a grade inteira depois).
- AN-11: o calibrado só substitui o genérico na célula em que melhorar com significância (IC 95% inteiro do lado bom), deixando um par de fora. Protege: "sem nunca piorar o dado" (D39 l.140) também neste passo. Custo: régua nova e desvio declarado do "no lugar dos genéricos" (l.107); mais contas na fila.

Período [proposta, a declarar]: os pares só existem com as automáticas (2000–2026; `CLAUDE.md` l.100-101). Os coeficientes valem para 1961–2026 inteiros. A troca insolação → piranômetro é testada na homogeneidade (BRDWGD l.111; `RASCUNHO_EMENDA3_D39.md` l.186-187).

Fora das opções:
- Calibrar contra SONDA, LABREN ou BSRN: são a verdade independente da radiação solar e nunca entram na grade (D38, emenda 5, §3 item 3, l.397-399; D39 l.272-273 e l.292-294). Calibrar com elas tiraria a independência.
- Manter os genéricos no país inteiro: contraria o l.106-107. Fica só como recurso, em AN-8.

Recomendação do decisor-sab (só recomendação): AN-1, AN-4, AN-6, AN-8 e AN-10.
- AN-1 e AN-10 seguem o texto do l.106-107 sem régua nova.
- AN-4 usa o limite de ≤ 1 km já em uso.
- AN-6 é a forma da equação.
- AN-8 não deixa estação sem radiação solar e põe aviso.

⚠ Se AN-4 der poucos pares numa região, AN-8 manda a região aos genéricos. Isso só se vê depois, e a regra não muda por causa disso (regra 5).

## 2. Conversão do vento (D39 §3, passo 4, l.108-109)
[protocolo] "a conversão de 10 m para 2 m é conferida com as estações; os degraus de troca de rede (2003–2008) são tratados no passo 2" (l.108-109).

Já fixado [escolhido]:
- a conversão: eq. 47 da FAO-56, 0,748 a 10 m, altura do metadado de cada estação (rascunho l.59; escolha 7-1);
- os degraus de troca de rede, na homogeneidade (vento em ln da razão e quebra confirmada; l.56, l.186-187 e l.190-192). **Não há opção nova para os degraus.**

Falta: como a conversão é "conferida com as estações" e o que essa conferência muda; o que fazer com a estação sem altura no metadado.

(VC-a) Conferência da conversão
- VC-1: só leitura. Onde houver velocidade do vento medida a 2 m e a outra altura no mesmo local (mesma estação ou estações a ≤ 1 km), compara a razão medida com o fator da eq. 47 para aquela altura, por região, com IC 95% por reamostragem em blocos de 1 ano civil [proposta, como a PP1, l.241]. A conversão fica a da eq. 47. Sem nenhum par, a velocidade do vento a 2 m leva o aviso "conversão para 2 m não conferida com estações". Protege: a escolha 7-1 como está, sem número novo. Custo: um viés da conversão, se houver, fica só com aviso.
- VC-2: regra fixada agora. Na região em que a razão medida sair com IC 95% inteiro de um lado do fator da eq. 47 e a diferença passar de uma margem a fixar pelo responsável [proposta, sem número], a região usa a razão medida, com aviso. Protege: corrige um viés provado. Custo: número novo; poucos pares por região; fator por região cria degrau nas divisas (D26 l.11-13); muda o fator da 7-1 nessas regiões (é uma leitura do "sujeita à conferência com estações", rascunho l.59, a declarar).
- VC-3: sem teste próprio. A conversão é julgada só pela validação (§3, passo 6) e pelo §4, nas estações que medem a 2 m. Protege: nenhuma régua nova. Custo: não separa o erro da conversão do erro da interpolação.
- ⚠ Não conferido no repositório: quais redes da escolha 8A medem a velocidade do vento a 2 m ou em duas alturas. As torres de fluxo (LBA) medem acima da floresta (⚠ não conferido) e não servem para conferir a conversão sobre grama sem outra regra.

(VC-b) Estação sem altura no metadado
- VC-4: vale a altura da ficha da rede (§2b.4), quando a ficha a documentar (o INMET a 10 m, BRDWGD l.14 e l.26). Sem altura da estação nem da rede, a estação fica fora da velocidade do vento e segue nas outras variáveis. Protege: a "altura do metadado" da 7-1, sem chute. Custo: perde estações de redes sem altura documentada.
- VC-5: sem altura, assume 10 m, com aviso. Protege: não perde estação. Custo: ⚠ que 10 m valha para todas as redes não está conferido (só o INMET, BRDWGD l.26); erro de altura vira viés.
- VC-6: sem altura própria da estação, fica fora da velocidade do vento, mesmo que a rede documente a sua. Protege: só altura da própria estação. Custo: pode tirar redes inteiras.

Fora das opções: trocar a eq. 47 pelo 0,75 fixo do autor (BRDWGD l.26) ou pelo módulo do vetor médio do ERA5-Land. Isso mudaria a escolha 7-1 (`registro/SAB_V2_DECISOES.md` l.7; `registro/PADRAO_NOMES_SAB_V2.md` l.84-86).

Recomendação do decisor-sab (só recomendação): VC-1 e VC-4. VC-1 lê o "conferida" sem número novo e mantém a 7-1; VC-4 usa a altura documentada e não inventa altura.

## 3. Interpolação (D39 §3, passo 5, l.110-116)
[protocolo]
- Referência: IDW e ADW como o autor (5 vizinhas, potência 2) (l.111).
- Concorrentes: krigagem com covariáveis (altitude, ERA5-Land, satélite onde faltam estações); anomalia sobre a normal; ajuste pela altitude por região e estação do ano; precipitação em duas etapas (l.112-116).
- Validação: l.117-121. Troca de método só onde houver veto: §5, passo 3 (l.135).

[escolhido] Tudo a 0,1° na etapa 2 (cb4a080).

Do autor (BRDWGD l.21-26 e l.92-97):
- ADW na precipitação, na umidade relativa do ar, na radiação solar e na velocidade do vento a 2 m;
- ADW com altitude na temperatura mínima do ar; IDW com altitude na temperatura máxima do ar;
- decaimento ≈200 km (precipitação) e ≈800 km (demais variáveis); gradiente de 0,0060 °C/m;
- método escolhido por ranking de 9 métricas.

Falta: como se escolhe o interpolador; em que nível; os parâmetros; o satélite na etapa 2.

(IN-a) Como se escolhe o interpolador de cada variável
- IN-1: ranking das métricas do autor na validação cruzada que deixa uma estação de fora, como o autor fez (BRDWGD l.97). Protege: igual por igual. Custo: o ranking de 9 métricas precisa de regra de empate [proposta, a fixar]; não usa os blocos de 1°.
- IN-2: a referência de cada variável é o método que o autor usou nela (BRDWGD l.21-26). Um concorrente só a substitui se melhorar com significância (IC 95% inteiro do lado bom e p de Holm < 0,05) na validação cruzada por blocos de 1°, numa métrica principal fixada agora [proposta: RMSE, a métrica de erro que o autor publica por variável]. É a régua que a emenda 1 usa entre resoluções (l.187-189). Protege: "sem nunca piorar o dado" (l.140) e a mesma régua da emenda 1 e do §4. Custo: mais conservadora (um concorrente pouco melhor, sem significância, não entra); a métrica principal é escolha nova.
- IN-3: o concorrente de menor erro médio na validação cruzada por blocos de 1°, sem exigir significância. Protege: aproveita qualquer ganho. Custo: pode escolher ruído.

(IN-b) Nível da escolha
- IN-4: um interpolador por variável para o Brasil inteiro. Os resultados por região saem só como leitura; a troca local fica para o §5, passo 3 (l.135), só onde houver veto. Protege: sem degrau nas divisas (D26 l.11-13). Custo: uma região pode ficar com um método que não é o melhor ali, até o §5.
- IN-5: um interpolador por variável × região (5 regiões). Protege: adapta a cada região. Custo: degrau nas divisas (D26 l.11-13); mais comparações.

(IN-c) Parâmetros
- IN-6: todos fixados agora, na emenda:
  (i) referência com os parâmetros do autor (5 vizinhas, potência 2, decaimento ≈200 km e ≈800 km, 0,0060 °C/m; BRDWGD l.93-96);
  (ii) ajuste pela altitude: gradiente por região × estação do ano (DJF, MAM, JJA, SON), por regressão nas estações da grade [proposta];
  (iii) anomalia sobre a normal de 1991–2020, somada nas variáveis do ar e como razão na precipitação, como o concorrente (c) da emenda 1 (l.173-175), agora a 0,1° [proposta];
  (iv) duas etapas: dia chuvoso > 0,5 mm (l.119); ocorrência onde a probabilidade interpolada for ≥ 0,5 [proposta]; quantidade só nos dias com ocorrência;
  (v) krigagem: covariáveis altitude (relevo do SAB, l.57), ERA5-Land do mesmo dia e da mesma variável e satélite (IN-d); modelo de variograma a fixar [proposta; ⚠ literatura não conferida no repositório].
  Protege: nada se ajusta depois de olhar. Custo: valores fixos podem não ser os melhores.
- IN-7: (i) fixo como em IN-6 (a referência é a do autor). Nos concorrentes, só a lista de candidatos de cada parâmetro é fixada agora [proposta]; o valor sai da validação cruzada nas estações da grade, com a rede guardada fora, pela regra de IN-a. Protege: parâmetros ajustados aos dados sem olhar a rede guardada (l.121). Custo: muito mais contas na fila; a lista de candidatos é escolha nova.

(IN-d) Satélite na etapa 2
As condições do satélite estão na emenda 1, item 2 (l.177-184). O rascunho da emenda de resolução manda essa emenda para a etapa posterior (`RASCUNHO_EMENDA_RESOLUCAO_D39.md` l.26), mas mantém o satélite do §3, passo 5, a 0,1° (mesmo rascunho, l.29).
- IN-8: na etapa 2, o satélite entra na precipitação como no §3, passo 5, com as condições da emenda 1, item 2, por remissão: produto citado e licença respeitada; CHIRPS e IMERG final não são comparação independente; só no período de cobertura (1981 ou 2000), com o método sem satélite antes; homogeneidade testada no passo 2; contra o melhor concorrente sem satélite (l.189). Protege: o §3, passo 5, como está, com as mesmas condições. Custo: a remissão entra no texto da emenda; a série muda de método em 1981 ou 2000.
- IN-9: satélite só na etapa posterior; na etapa 2, a krigagem usa só a altitude e o ERA5-Land. Protege: grade só de estações em todo o período, sem troca de método. Custo: muda o §3, passo 5, e o item 7 do rascunho de resolução (desvio declarado); perde o satélite onde faltam estações.

Fora das opções:
- usar a rede guardada para escolher interpolador ou parâmetro (l.121, "nunca entra na grade");
- escolher 0,05° na etapa 2 (decisão de 15/12 ~08h53, cb4a080).

Recomendação do decisor-sab (só recomendação): IN-2, IN-4, IN-7 e IN-8.
- IN-2 usa a régua do protocolo e parte do método do autor.
- IN-4 evita degrau nas divisas e deixa a troca local ao §5.
- IN-7 ajusta sem olhar a rede guardada.
- IN-8 mantém o §3, passo 5, como está.

A pesar: IN-7 é a mais cara na fila; IN-6 é a alternativa barata.

## 4. Rede guardada: fração e semente (D39 §2b.3, l.80; §3, passo 6, l.121)
[protocolo] A rede guardada:
- é sorteada antes, só da camada A, estratificada por região, e nunca entra na grade (l.80, l.121);
- não é sorteada de novo; rede que chegar depois tem sorteio próprio, feito e registrado antes de qualquer comparação (l.267-270);
- avalia o pixel em que suas estações caem (l.292-294);
- na validação, aceita estação de qualquer tamanho com o QC aprovado (l.71).

Nenhuma fração nem semente estão fixadas.

(RG-a) Fração
- RG-1: 10% das estações da camada A de cada região [proposta]. Protege: 90% das estações ficam na grade, onde já faltam (D39 l.156-158). Custo: IC mais largo nas regiões com poucas estações.
- RG-2: 20% [proposta]. Protege: rede guardada maior, IC mais estreito. Custo: tira o dobro de estações da grade, justamente no Norte e no Centro-Oeste (l.158).
- RG-3: 5% [proposta]. Protege: quase toda a rede na grade. Custo: poucas estações guardadas por região; a validação cruzada carrega quase todo o peso.
⚠ Nenhuma das três frações está no protocolo nem em literatura conferida no repositório.

(RG-b) Semente, ordem e registro
- RG-4: semente própria da rede guardada, diferente da do bootstrap do D39, fixada no "pode" que gravar a emenda dos limites. É como o D38 separa a semente do bootstrap (20261211, D38 l.294) da semente da divisão (20261212, D38 l.441). Dentro de cada região, a ordem segue o SHA-256 de (código da estação + semente), como a divisão do D38 (l.441). O sorteio é feito na lista congelada antes do primeiro disparo (D39 l.263-265), antes do QC com vizinhas e de qualquer interpolação. A lista sorteada é gravada com o SHA-256 do arquivo antes de qualquer comparação (l.268). Protege: reprodutível e conferível; sorteio e reamostragem independentes. Custo: um número a mais.
- RG-5: a mesma semente do bootstrap do D39 (rascunho l.240). Protege: um número só. Custo: sorteio e reamostragem presos ao mesmo número.

⚠ Apontado, sem opções (fora do que o 11-1 pediu; cada um pede item próprio):
- a unidade do sorteio: estação × sítio de estações a ≤ 1 km, para não ficar dentro da grade a gêmea co-localizada de uma estação guardada;
- os estratos por tipo de estação: só precipitação × com variáveis do ar (o autor tem 15.116 pluviômetros e 1.252 estações meteorológicas, D39 l.93-94);
- se a estação guardada serve de vizinha no QC e na homogeneidade;
- se a emenda 5, item 10, do D38 (l.495-497) valer: SONDA, LABREN, BSRN e aeroportos ficam fora da grade como verdade independente (D38 l.397-399) e não entram no sorteio. A camada A inclui SONDA e BSRN (D39 l.75).

Fora das opções: sortear de novo, ou pôr estação da camada B ou C na rede guardada (l.80, l.269-270).

Recomendação do decisor-sab (só recomendação): RG-1 e RG-4. RG-1 tira pouco da grade onde já faltam estações. RG-4 é reprodutível e separada do bootstrap.

## 5. Ordem e o que vem depois
1. O responsável escolhe item a item (AN-a a AN-e, VC-a e VC-b, IN-a a IN-d, RG-a e RG-b), cada escolha com "pode" próprio ou pela lista em lote da regra 0b.
2. Gravar a emenda dos limites do §3 no protocolo, com a linha no topo do registro no mesmo commit: "pode" próprio (D39 l.229-231).
3. Teste sintético com as opções escolhidas, antes do código (`FALTA_PARA_RODAR_2026-12-13.md` l.53-55).

Nada aqui muda a emenda 3, a decisão de 15/12 ~08h53 nem a DECISÃO EM VIGOR.

## Fontes conferidas (15/12/2026, validacoes-2 em 6e7f9e4)
- `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`: l.71, 75, 80, 93-94, 106-121, 135, 140, 156-158, 173-189, 227-231, 261-273, 292-294, 306-307.
- `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md`: l.46, 53, 56, 57, 59, 144, 153, 186-187, 190-192, 238-241, 333.
- `pesquisa/resultados_d39/RASCUNHO_EMENDA_RESOLUCAO_D39.md`: l.21, 26, 29.
- `pesquisa/resultados_d39/ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md`: l.34, 37.
- `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md`: l.53-55.
- `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`: l.14, 21-26, 92-97, 111, 114.
- `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`: l.76-77, 294, 397-399, 441, 475, 495-497.
- `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`: l.51.
- `pesquisa/PROTOCOLO_D26_DEGRAUS_NAS_DIVISAS.md`: l.11-13.
- `registro/SAB_V2_DECISOES.md`: l.7 (escolha 7-1); entrada de 15/12 ~08h53 (commit cb4a080).
- `registro/PADRAO_NOMES_SAB_V2.md`: l.84-86.
- `registro/ESTATISTICAS.md`: l.50.
- `CLAUDE.md`: l.100-101.
