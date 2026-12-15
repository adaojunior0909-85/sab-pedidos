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

## 6. Os 4 pontos apontados no §4 (rede guardada): opções, sem escolha
[Seção acrescentada em 15/12/2026 pela escolha 1-1 do responsável (~11h50 de Brasília; "Item 1 (pontos apontados da rede guardada), opção 1-1 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12). Rascunho, sem escolha: cada sub-item abaixo é escolhido pelo responsável, item a item, com "pode" próprio, antes do sorteio e sem ver os dados (regra 5: a grade do D39 não rodou e não houve sorteio da rede guardada, D39 l.261-262 e l.306-307). Gravar no protocolo é o mesmo item posterior do §5, passo 2 (D39 l.229-231). Valem as marcas da l.7. Cada opção vale com qualquer opção da (RG-a) e da (RG-b). Preparado pelo decisor-sab em 15/12/2026; citações conferidas no validacoes-2 em 38e4092.]

(RG-c) Unidade do sorteio (l.149)
Contexto: estações a ≤ 1 km uma da outra que não são duplicatas ficam as duas na rede, contadas como "co-localizadas" (`ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md` l.34 e l.38), e já não são vizinhas entre si (item 11 da emenda 3, `RASCUNHO_EMENDA3_D39.md` l.53). Se só uma delas for sorteada, a outra fica na grade, no mesmo pixel de 0,1° (≈ 11 km; mesma especificação, l.29).
- RG-6: sorteio por sítio. Sítio = a estação da camada A com todas as da camada A a ≤ 1 km dela, ligadas em cadeia [proposta]; o sítio inteiro é sorteado junto, e a fração da (RG-a) conta sítios. Protege: nenhuma gêmea a ≤ 1 km de estação guardada fica na grade; a rede guardada não é validada contra quase o seu próprio dado. Custo: regra nova; sítio com várias estações tira mais estações da grade; a cadeia pode juntar estações a mais de 1 km entre si (⚠ quantos sítios assim existem não está conferido).
- RG-7: sorteio por estação, como a (RG-a) conta; a gêmea a ≤ 1 km de uma estação guardada sai da grade e não entra na rede guardada (fica só de fora). Protege: a contagem por estação; nenhuma gêmea na grade. Custo: perde estações da grade sem ganhar validação; regra nova.
- RG-8: sorteio por estação, sem regra para as gêmeas (a D39 l.80 como está). Protege: nenhuma regra nova. Custo: a estação guardada pode ter na grade uma gêmea a ≤ 1 km, no mesmo pixel; ali o erro da rede guardada sai otimista, o vazamento que a validação quer evitar (`FALTA_PARA_RODAR_2026-12-13.md` l.55).
Recomendação do decisor-sab (só recomendação): RG-6. Fecha o vazamento pela gêmea e deixa a rede guardada inteira fora da grade (D39 l.80 e l.121).

(RG-d) Estratos por tipo de estação (l.150)
Contexto: a D39 l.80 e a l.121 estratificam só por região. O autor tem 15.116 pluviômetros e 1.252 estações meteorológicas (D39 l.93-94): as estações só de precipitação são a maioria, e um sorteio só por região pode guardar poucas estações com variáveis do ar numa região.
- RG-9: estratos região × tipo (só precipitação; com alguma variável do ar), com a fração da (RG-a) em cada estrato; o arredondamento é fixado na emenda [proposta]. Protege: rede guardada para as variáveis do ar em todas as regiões; segue "estratificada por região" (é estrato dentro da região). Custo: mais um estrato; no Norte e no Centro-Oeste, onde faltam estações (D39 l.156-158), sai da grade uma parte das poucas estações do ar.
- RG-10: só por região (a D39 l.80 como está); o número de estações do ar guardadas por região sai do sorteio e é só contado e publicado. Protege: o texto do protocolo, sem estrato novo. Custo: por acaso, uma região pode ficar com poucas ou nenhuma estação do ar guardada, e a validação dessas variáveis ali fica só com a validação cruzada.
⚠ Estação do ar sem todas as variáveis (ex.: sem radiação solar) conta como "com alguma variável do ar"; estratificar por variável multiplicaria os estratos e fica fora das opções.
Recomendação do decisor-sab (só recomendação): RG-9. Garante rede guardada para as variáveis do ar em cada região sem sair do "estratificada por região".

(RG-e) A estação guardada como vizinha no QC e na homogeneidade (l.151)
Contexto: o QC iterativo e a homogeneidade usam vizinhas (D39 l.100 e l.102-105). A D39 l.80 e a l.121 dizem que a rede guardada "nunca entra na grade", sem dizer se ela serve de vizinha. Para validar, a estação guardada precisa do QC aprovado (D39 l.71).
- RG-11: não serve de vizinha de nenhuma estação da grade: nem no QC, nem na homogeneidade, nem como par na calibração de Angström (§1), nem na conferência da conversão do vento (§2) [proposta]; o QC da própria estação guardada usa as vizinhas da grade. Protege: nenhum valor guardado mexe no dado que forma a grade; leitura estrita do "nunca entra na grade". Custo: menos vizinhas e menos pares, sobretudo onde faltam estações (D39 l.156-158).
- RG-12: serve de vizinha só no QC (que aprova ou reprova, sem corrigir), e não na homogeneidade, nem no Angström, nem na conferência do vento. Protege: mais vizinhas no QC. Custo: a estação guardada decide que dado das vizinhas sai da grade (vazamento pequeno, de seleção).
- RG-13: serve de vizinha no QC e na homogeneidade como qualquer estação; só não entra na interpolação. Protege: o máximo de vizinhas. Custo: a homogeneização ajusta as estações da grade com a estação guardada na referência, e a grade fica puxada para ela; o erro da rede guardada sai otimista.
⚠ Se a estação guardada é homogeneizada antes de validar não está fixado; fica fora deste item.
Recomendação do decisor-sab (só recomendação): RG-11. É a única em que nada da rede guardada entra, por nenhum caminho, no dado da grade.

(RG-f) SONDA, LABREN, BSRN e aeroportos no sorteio (l.152)
Contexto (conferido em 15/12):
- a camada A inclui SONDA e BSRN, que "entra se passar no §2b.2" (D39 l.76; ⚠ a l.152 cita "D39 l.75", que é o separador da tabela);
- os aeroportos estão na camada B (D39 l.77): o sorteio é só da camada A (D39 l.80), e eles não entram nele em nenhuma opção abaixo;
- o LABREN não aparece na tabela das camadas (D39 l.74-78) ⚠;
- o D38 trata aeroportos, SONDA, LABREN e BSRN como verdade independente, "estações que nunca entram na grade" (D38 l.397-399); a emenda 5, item 10, do D38 só propõe mudar o D39 §2b.3, §3.6 e §7 nesse sentido e vale só se o D39 for aprovado na rodada única (D38 l.495-497);
- o §1 deste rascunho já deixa fora das opções a calibração de Angström contra SONDA, LABREN ou BSRN (l.41-42), e a Emenda da unidade do ponto avalia o pixel também pelas estações de verdade independente (D39 l.292-294).
- RG-14: SONDA, LABREN e BSRN ficam fora do sorteio e fora da grade, só como verdade independente da radiação solar (D38 l.397-399; D39 l.292-294); a fração da (RG-a) conta as outras estações da camada A. Protege: a verdade independente da radiação solar continua independente, como o §1 deste rascunho já supõe (l.41-42). Custo: desvio declarado da D39 l.76 ("entra se passar no §2b.2"), que antecipa na fase 1 a proposta da emenda 5, item 10, do D38; a grade perde as poucas estações com piranômetro de referência.
- RG-15: seguem a D39 l.76: entram no sorteio como as outras da camada A; as sorteadas ficam na rede guardada, e as outras entram na grade se passarem no §2b.2. Protege: o texto da D39 l.76 e da l.80 como está. Custo: onde entrarem na grade, deixam de ser verdade independente, o que conflita com a D38 l.397-399 e com o §1 deste rascunho (l.41-42); o conflito com a emenda 5, item 10, do D38 fica para o responsável.
⚠ Se os aeroportos (camada B) entram na grade pelo teste fonte a fonte (D39 l.77) ou ficam só como verdade independente (D38 l.397-399) é a mesma questão da emenda 5, item 10, do D38, fora deste item.
Recomendação do decisor-sab (só recomendação): RG-14. Mantém a independência que o D38 e o §1 deste rascunho já supõem; o desvio da D39 l.76 fica declarado na emenda.

Fora das opções (como no §4, l.154): sortear de novo, ou pôr estação da camada B ou C na rede guardada (D39 l.80 e l.269-270).

Fontes desta seção (conferidas em 15/12/2026, validacoes-2 em 38e4092): `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.71, 74-80, 93-94, 100, 102-105, 121, 156-158, 229-231, 261-262, 269-270, 292-294, 306-307; `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` l.397-399, 495-497; `pesquisa/resultados_d39/ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md` l.29, 34, 38; `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` l.53; `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.55; este rascunho, l.7, 41-42, 139-145 e 148-154.

## 7. Escolhas do responsável (15/12/2026, terceira lista em lote)
[Seção acrescentada em 15/12/2026 pela escolha AN-1 (item 2 da terceira lista de 15/12). A resposta do responsável de ~11h50 de Brasília (14:50 UTC) à terceira lista em lote de 15/12 é gravada um item por commit, na ordem dos números. Cada linha abaixo registra só a opção nomeada no sub-item dela; os outros sub-itens dos §1 a §4 e as opções do §6 seguem sem escolha, e a l.3 ("rascunho, sem escolha") descreve o arquivo como a escolha 11-1 o criou. Gravar a emenda dos limites no protocolo segue item posterior, com "pode" próprio (§5, passo 2; D39 l.229-231). Nada roda nem grava.]
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): AN-1 em (AN-a) ("Item 2 (Angström: por onde calibrar), opção AN-1 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): a calibração de Angström das convencionais (D39 l.106-107) é feita por região × mês: as 5 regiões dos estratos do D37 e do D38 (D37 l.51; D38 l.475) × os 12 meses (§1, (AN-a), l.19); o degrau na divisa que a l.19 aponta (D26 l.11-13) fica como custo declarado, atenuado porque a interpolação vem depois. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): AN-4 em (AN-b) ("Item 3 (Angström: que pares entram), opção AN-4 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): entram só pares convencional × automática co-localizados, a ≤ 1 km (`ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md` l.34; item 11 da emenda 3, `RASCUNHO_EMENDA3_D39.md` l.53), com ≥ 365 dias em comum depois do QC (o mínimo da mesma especificação, l.37) (§1, (AN-b), l.24); ⚠ quantos pares a ≤ 1 km existem por região segue não conferido (l.24); se forem poucos, decide a regra de onde faltam pares, (AN-d), sem mudar esta (l.51; regra 5). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): AN-6 em (AN-c) ("Item 4 (Angström: como ajustar), opção AN-6 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): o ajuste é a regressão linear de Rs/Ra contra n/N nos dias em comum: Rs do piranômetro, soma de 0–24 UTC, como no BR-DWGD (BRDWGD l.25); n da convencional; Ra e N pela FAO-56; só os dias aprovados no QC da emenda 3 nas duas séries (§1, (AN-c), l.28); ⚠ a janela do dia da insolação das convencionais segue não conferida (l.28; BRDWGD l.114). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): AN-8 em (AN-d) ("Item 5 (Angström: onde faltam pares), opção AN-8 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): com a AN-1 (item 2 desta lista), a célula é região × mês; a célula com menos de 3 pares válidos (3 como o mínimo de vizinhas do D38 l.76-77) fica com os genéricos 0,25/0,50, com o aviso "Angström genérico" na ficha e no dicionário (§1, (AN-d), l.32); a AN-9 não vale. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): AN-10 em (AN-e) ("Item 6 (Angström: conferir a troca), opção AN-10 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): a troca é conferida só como leitura: viés e RMSE (em MJ m⁻² d⁻¹ e %) do coeficiente calibrado × genérico, deixando um par de fora, por região e mês; a troca vale como a D39 l.107 diz ("no lugar dos genéricos"), sem régua nova (§1, (AN-e), l.36); o §4 julga a grade inteira depois. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): VC-1 em (VC-a) ("Item 7 (vento: conferir a conversão), opção VC-1 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): a conversão para 2 m é conferida só como leitura: onde houver velocidade do vento medida a 2 m e a outra altura no mesmo local (mesma estação ou estações a ≤ 1 km), a razão medida é comparada com o fator da eq. 47 para aquela altura, por região, com IC 95% por reamostragem em blocos de 1 ano civil (como a PP1, `RASCUNHO_EMENDA3_D39.md` l.241); a conversão fica a da escolha 7-1 (eq. 47 da FAO-56, 0,748 a 10 m, altura do metadado; `RASCUNHO_EMENDA3_D39.md` l.59); sem nenhum par, a velocidade do vento a 2 m leva o aviso "conversão para 2 m não conferida com estações" (§2, (VC-a), l.63); ⚠ quais redes medem a velocidade do vento a 2 m ou em duas alturas segue não conferido (l.66). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): VC-4 em (VC-b) ("Item 8 (vento: estação sem altura), opção VC-4 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): a estação sem altura no metadado usa a altura documentada na ficha da rede (§2b.4), quando a ficha a documentar (o INMET a 10 m, BRDWGD l.15 e l.26); sem altura da estação nem da rede, a estação fica fora da velocidade do vento e segue nas outras variáveis (§2, (VC-b), l.69); ⚠ a l.69 cita "BRDWGD l.14", e o vento a 10 m está na l.15 (a l.14 é a radiação solar). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): IN-2 em (IN-a) ("Item 9 (interpolação: como escolher), opção IN-2 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): a referência de cada variável é o método que o autor usou nela (BRDWGD l.21-26); um concorrente só a substitui se melhorar com significância (IC 95% inteiro do lado bom e p de Holm < 0,05) na validação cruzada por blocos de 1°, com o RMSE como métrica principal (§3, (IN-a), l.95), a régua que a emenda 1 usa entre resoluções (D39 l.187-189); ⚠ a família do Holm desta régua não está definida na l.95 nem na emenda 1, que diz "como no D38 §1" (D39 l.188): fica a fixar antes de gravar a emenda dos limites, com "pode" próprio. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): IN-4 em (IN-b) ("Item 10 (interpolação: nível), opção IN-4 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): um interpolador por variável para o Brasil inteiro; os resultados por região saem só como leitura, e a troca local fica para o §5, passo 3 (D39 l.135), só onde houver veto (§3, (IN-b), l.99); com a IN-2 (item 9 desta lista), a significância é julgada no Brasil (⚠ a família do Holm, como no item 9). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): IN-8 em (IN-d) ("Item 11 (satélite na etapa 2), opção IN-8 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): na etapa 2, o satélite entra na precipitação como no §3, passo 5 (D39 l.113), com as condições da emenda 1, item 2 (D39 l.177-184), por remissão: produto citado e licença respeitada; CHIRPS e IMERG final não são comparação independente; só no período de cobertura (1981 ou 2000), com o método sem satélite antes; homogeneidade testada no passo 2; e, pela IN-2 (item 9 desta lista), só entra se melhorar com significância contra o melhor concorrente sem satélite (D39 l.188-189) (§3, (IN-d), l.114); fica como o rascunho da emenda de resolução manda (`RASCUNHO_EMENDA_RESOLUCAO_D39.md` l.26 e l.29); a IN-9 não vale. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): IN-7 em (IN-c) ("Item 12 (interpolação: parâmetros), opção IN-7 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): na referência, os parâmetros do autor, como no IN-6 (i) (l.104: 5 vizinhas, potência 2, decaimento ≈200 km e ≈800 km, 0,0060 °C/m; BRDWGD l.93-96), sem escolher o resto do IN-6; nos concorrentes, só a lista de candidatos de cada parâmetro é fixada na emenda [proposta], e o valor sai da validação cruzada nas estações da grade, com a rede guardada fora (D39 l.121), pela regra da IN-2 (item 9 desta lista) (§3, (IN-c), l.110); ⚠ a lista de candidatos ainda não está escrita; ⚠ escolher o valor e comparar com a referência na mesma validação cruzada favorece o concorrente, e a rede guardada, fora de tudo, é a conferência independente; se a validação cruzada que escolhe o valor é aninhada fica a fixar na emenda; é a opção mais cara na fila (l.127). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): RG-1 em (RG-a) ("Item 13 (rede guardada: quantas), opção RG-1 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): a rede guardada são 10% das estações da camada A de cada região (§4, (RG-a), l.139); ⚠ o arredondamento por região não está fixado, e a base da contagem (estação ou sítio; com ou sem SONDA, LABREN e BSRN) segue as opções do §6, sem escolha; ⚠ nenhuma fração está no protocolo nem em literatura conferida no repositório (l.142). A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~11h50 de Brasília): RG-4 em (RG-b) ("Item 14 (rede guardada: sorteio), opção RG-4 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub, cada item num commit só e na ordem dos números. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à terceira lista em lote de 15/12): semente própria da rede guardada, diferente da semente do bootstrap do D39 (`RASCUNHO_EMENDA3_D39.md` l.230 e l.240), fixada no "pode" que gravar a emenda dos limites; dentro de cada região, a ordem segue o SHA-256 de (código da estação + semente), como a divisão do D38 (l.441); o sorteio é feito na lista congelada antes do primeiro disparo (D39 l.263-265), antes do QC com vizinhas e de qualquer interpolação; a lista sorteada é gravada com o SHA-256 do arquivo antes de qualquer comparação (D39 l.268) (§4, (RG-b), l.145); a RG-5 não vale; ⚠ se a RG-6 (sítio) ou a RG-9 (estratos por tipo) do §6 for escolhida, a ordem passa a ser por sítio ou por estrato, a fixar com elas. A emenda dos limites ainda não está gravada no protocolo.
[Linhas acrescentadas em 15/12/2026 pelo "pode" do responsável de 13h54 de Brasília (16:54 UTC), lista de 15/12 ~13h54, itens 9 a 12, um item por commit, na ordem dos números ("Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."). Cada linha registra só a opção nomeada no sub-item dela do §6; as outras opções do §6 ficam como estavam. Gravar a emenda dos limites no protocolo segue item posterior, com "pode" próprio (§5, passo 2; D39 l.229-231). Nada roda nem grava.]
- Escolha do responsável (15/12/2026, 13h54 de Brasília (16:54 UTC)): RG-6 em (RG-c) ("9. Item RG-c (rede guardada: unidade do sorteio), opção RG-6 (RECOMENDADO), no §7 do RASCUNHO_LIMITES_S3_D39.md, no topo do registro e no diário."; "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."; item 9 da lista de 15/12 ~13h54): sorteio por sítio: sítio = a estação da camada A com todas as da camada A a ≤ 1 km dela, ligadas em cadeia [proposta]; o sítio inteiro é sorteado junto, e a fração da RG-1 (l.234) conta sítios (§6, (RG-c), l.185); nenhuma gêmea a ≤ 1 km de estação guardada fica na grade (D39 l.80 e l.121). Custos declarados: regra nova; sítio com várias estações tira mais estações da grade; a cadeia pode juntar estações a mais de 1 km entre si (⚠ quantos sítios assim existem segue não conferido, l.185). Com a RG-4 (l.235), a ordem por SHA-256 passa a ser por sítio, como a linha da RG-4 aponta; a chave do sítio nessa ordem fica a fixar antes da emenda. A RG-7 e a RG-8 não valem. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, 13h54 de Brasília (16:54 UTC)): RG-9 em (RG-d) ("10. Item RG-d (rede guardada: estratos), opção RG-9 (RECOMENDADO), nos mesmos três lugares."; "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."; item 10 da lista de 15/12 ~13h54): estratos região × tipo (só precipitação; com alguma variável do ar), com a fração da RG-1 em cada estrato; o arredondamento é fixado na emenda [proposta] (§6, (RG-d), l.192). Com a RG-6 (item 9 desta lista, linha acima), a unidade em cada estrato é o sítio, e o tipo do sítio com estações dos dois tipos fica a fixar com o arredondamento. Segue o ⚠ da l.194: estação do ar sem todas as variáveis conta como "com alguma variável do ar". Custo declarado: no Norte e no Centro-Oeste, onde faltam estações (D39 l.156-158), sai da grade uma parte das poucas estações do ar. A RG-10 não vale. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, 13h54 de Brasília (16:54 UTC)): RG-11 em (RG-e) ("11. Item RG-e (rede guardada: estação guardada como vizinha), opção RG-11 (RECOMENDADO), nos mesmos três lugares."; "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."; item 11 da lista de 15/12 ~13h54): a estação guardada não serve de vizinha de nenhuma estação da grade: nem no QC, nem na homogeneidade, nem como par na calibração de Angström (§1), nem na conferência da conversão do vento (§2) [proposta]; o QC da própria estação guardada usa as vizinhas da grade (§6, (RG-e), l.199). Custo declarado: menos vizinhas e menos pares, sobretudo onde faltam estações (D39 l.156-158). Segue o ⚠ da l.202: se a estação guardada é homogeneizada antes de validar não está fixado. A RG-12 e a RG-13 não valem. A emenda dos limites ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, 13h54 de Brasília (16:54 UTC)): RG-14 em (RG-f) ("12. Item RG-f (rede guardada: SONDA, LABREN e BSRN), opção RG-14 (RECOMENDADO), nos mesmos três lugares, com o desvio da D39 l.76 escrito como custo declarado."; "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."; item 12 da lista de 15/12 ~13h54): SONDA, LABREN e BSRN ficam fora do sorteio e fora da grade, só como verdade independente da radiação solar (D38 l.397-399; D39 l.292-294); a fração da RG-1 conta os outros sítios da camada A (com a RG-6, item 9 desta lista) (§6, (RG-f), l.212). Custo declarado: desvio da D39 l.76 (a camada A inclui SONDA e BSRN, que "entra se passar no §2b.2"), que antecipa na fase 1 a proposta da emenda 5, item 10, do D38 (D38 l.495-497); a emenda dos limites escreve o desvio, com "pode" próprio; a grade perde as poucas estações com piranômetro de referência. Seguem os ⚠ das l.209 (o LABREN não aparece na tabela das camadas, D39 l.74-78) e l.214 (os aeroportos, camada B, ficam fora deste item). A RG-15 não vale. A emenda dos limites ainda não está gravada no protocolo.
