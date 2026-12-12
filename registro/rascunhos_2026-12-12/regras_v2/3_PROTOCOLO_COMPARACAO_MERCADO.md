# Rascunho 3: protocolo de comparação do SAB_V2 com os produtos de mercado

Rascunho de 12/12/2026, feito a pedido do responsável ("Pode os quatro", 12/12 05h24). **Não está gravado no repositório.** Gravar pede o "pode gravar" dele. Nada roda, nada é baixado, nada é comparado; nada muda no SAB_V1, no motor, na fila ou no Earth Engine. Revisado por um revisor separado (Opus) em 12/12; as correções dele estão aplicadas.

Referências: ramo `validacoes-2`, commit `1097302`. PROPOSTA = ainda não registrado. "A conferir" = fato externo ainda não lido na fonte.

## 1. Por que este protocolo

Hoje o V2 só se compara com o BR-DWGD: a fase 1 decide pela grade própria × BR-DWGD (`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:121`, `:123-128`), e o D40 tira GLEAM, SMAP L4, MOD16, GLDAS e MERRA-2 da decisão (`pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:185-190`). A auditoria total marcou isso como alto 11 (`/mnt/project-files/sab_auditoria_total/AUDITORIA_TOTAL_SAB.md:25`) e lacuna G-L2 (`partes/G_FONTES_E_LACUNAS.md:190-198`).

O D23 já comparou o SAB_V1 com CHIRPS, ERA5-Land, GLDAS, IMERG, PERSIANN e NASA POWER nas 626 convencionais do INMET (`pesquisa/resultados_d23/RESULTADOS.md:1-12`, `:110-113`), mas é descritivo e, em 1961–2025, dentro da amostra (`:4-5`).

Este protocolo mede **se o V2 é melhor, não inferior ou pior que cada produto de mercado**, por variável, região e período, com tudo fixado antes (regra 5). Se ele também decide algo no V2 ou só informa é decisão do responsável (§9, item 3). **A previsão fica fora deste protocolo** (rascunho 4).

## 2. O que se compara

**Versão do V2:** fixada antes, por variável e período. Na precipitação histórica, a escolha de 12/12 (1a, a gravar) é a grade própria, com o BR-DWGD tratado só onde ela piorar. Se um concorrente é entrada do V2 (o ERA5-Land como covariável da grade, `D39:112`; o ERA5-Land calibrado em 2026), o resultado leva o aviso "concorrente dentro do V2".

**Concorrentes (PROPOSTA):**

| Variável | Concorrentes | O que já se sabe |
|---|---|---|
| Precipitação | MERGE (CPTEC), MSWEP, CHIRPS, IMERG, ERA5-Land, PERSIANN | MERGE: diário desde 01/01/1998, satélite IMERG-GPM V07B, pluviômetros do INMET, ANA, CEMADEN, SIMEPAR, IAC, DAEE, ONS, INEMA, FUNCEME e CEMTEC, sem lista de estações publicada (leia-me oficial do CPTEC, lido em 12/12). CHIRPS, IMERG, ERA5-Land e PERSIANN já lidos no D23. MSWEP: licença e acesso a conferir |
| Temperaturas máxima e mínima do ar | ERA5-Land, NASA POWER, GLDAS 2.1, AgERA5 | os três primeiros já lidos no D23; AgERA5 a conferir |
| Umidade relativa do ar e DPV | ERA5-Land, NASA POWER, AgERA5 | a conferir |
| Velocidade do vento a 2 m | ERA5-Land, MERRA-2, NASA POWER (WS2M) | já citados no B13 C3 (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md:153`). No ERA5-Land, a velocidade é calculada hora a hora antes da média do dia, e levada a 2 m pela FAO-56 (eq. 47; a 10 m dá 0,748) |
| Radiação solar | ERA5-Land, NASA POWER, GLDAS 2.1, CERES | já citados no B13 C2. A radiação da NASA POWER vem do CERES: não são concorrentes independentes |
| ETo | ETo FAO-56 do ERA5-Land, AgERA5, NASA POWER; GLEAM Ep e MOD16 PET só como leitura (outra grandeza, B13 C1) | — |
| ETr | GLEAM 4.3, MOD16, ERA5-Land | GLEAM fora da decisão do D40 (`D40:187-188`); aqui é concorrente, não verdade |
| Umidade volumétrica do solo | ESA CCI SM, SMAP L3, SMAP L4, ERA5-Land | SMAP L3 já usado na V19R; ESA CCI a conferir |
| Escoamentos | ERA5-Land, GLDAS | verdade: vazão observada (§3) |

A lista fecha antes de rodar. Um produto que não puder ser lido sai com o motivo registrado; não entra outro no lugar depois de ver resultados.

## 3. Verdade

A verdade tem de ser independente **do V2 e do concorrente**.

1. **O que decide, nas variáveis do ar** (`pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:396-401`): aeroportos (ISD/GSOD) para temperaturas, umidade relativa do ar e velocidade do vento a 2 m; SONDA, LABREN e BSRN para a radiação solar; redes estaduais e Embrapa/Agritempo com o pareamento do D39 §2b.2. **Condição:** aeroporto só é verdade se não entrou na grade do V2. Hoje o D39 admite aeroportos na grade (camada B, `D39:77`); tirá-los é proposta do desvio 10 da emenda 5 do D38, que só vale com o D39 aprovado (`D38:479-481`).
2. **Precipitação:** o item acima é das variáveis do ar (`D38:386`). Para a precipitação, a verdade são postos da ANA e de redes que não entraram na grade (PROPOSTA, no molde do teste final do D38, `D38:382-385`).
3. **Corte por concorrente:** para cada concorrente, decide só a verdade que o pareamento do D39 §2b.2 (≤ 1 km e valores idênticos ou r ≥ 0,99, `D39:59-60`) **não** encontra na lista de entrada publicada dele. **Sem lista publicada, a comparação com aquele concorrente é só leitura** e não entra na frase do §5. Hoje isso pega o MERGE (sem lista) e, até conferir, MSWEP, CHIRPS e o ERA5 (que assimila observações de superfície; efeito indireto no ERA5-Land, a conferir em Hersbach et al., 2020, e Muñoz-Sabater et al., 2021).
4. **Rede guardada do D39:** independente do V2, mas sorteada da camada A (INMET, ANA, CEMADEN, estaduais, `D39:76`, `:80`), que são redes de entrada do MERGE. **Só confirma**, como já diz o D38 (`D38:402-403`), com o aviso "a verdade pode estar dentro do concorrente".
5. **ETr:** torres de fluxo como principal (`D40:165-166`; LBA e outras abertas, `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:242`), se públicas e não usadas na calibração; e o balanço das bacias de conferência com uma precipitação independente do V2 e do concorrente (`D40:167`). O balanço feito com a precipitação do próprio V2 favorece o V2 e não decide.
6. **Vazão:** só as bacias de conferência do D40 §6 que nenhuma calibração viu (`D40:125-137`), com a mesma agregação e o mesmo roteamento para todos os produtos. A linha de base do V2 já usou a vazão do CAMELS-BR (`D40:151-153`), então as outras bacias favorecem o V2.
7. **Umidade volumétrica do solo:** as 360 estações do Cemaden no semiárido, ago/2015 a abr/2019, 10 e 20 cm (Zeri et al., Mendeley Data, doi 10.17632/xrk5rfcpvg.2, CC BY 4.0; `D38:426-430`, onde entram só como leitura, com o aviso de camada 10 cm × 0–5 cm). A colocação tripla com SMAP e ERA5-Land **não vale para o V2** (V2 = ERA5-Land ajustado ao SMAP: erros correlacionados); fica só como leitura.
8. **Não contam como independentes:** automáticas do INMET, postos do BR-DWGD e conferências já vistas (`registro/SAB_V2_DECISOES.md:3`).
9. **Controle de qualidade da verdade** antes de medir, como no D37 (`D37:218-221`).

**Downloads:** NOAA ISD, GHCN-Daily, BSRN e a pasta do BR-DWGD no Drive deram 403 nesta rede; SONDA/LABREN e Agritempo já estavam bloqueados (`D38:411-413`). O D38 cita uma tarefa da fila do GitHub como caminho, mas a conversa da V1.9 recusou esse caminho pela regra 4, por ser outra rota até um site bloqueado. Por isso esses dados só entram se o responsável os baixar no aparelho dele. Até lá, a variável fica "sem verdade independente". **Custo prático:** sem esses dados, a frase do §5 não pode ser usada em nenhuma variável do ar.

## 4. Métricas e classificação (PROPOSTA, no molde do D37 e do D38 §1)

- **Diferença pareada por estação:** d = métrica(V2) − métrica(concorrente), nos mesmos dias válidos dos três (verdade, V2, concorrente). Mediana, bootstrap por blocos de 2° com os mesmos sorteios para os dois produtos (2.000 sorteios, semente própria), p bicaudal como no D37 (`D37:200-203`).
- **Holm como no D37:** para cada métrica, teste e período, a família são os estratos (Brasil, regiões, climas). "Melhor que cada concorrente" é um teste de interseção-união (Berger, 1982) e não precisa de ajuste entre concorrentes. Estrato com menos de 10 estações segue a classe de clima (`D38:46`).
- **Sensibilidade:** Diebold-Mariano com variância robusta à autocorrelação na série diária (DelSole e Tippett, 2014, já citado no D38).

| Classe | Condição |
|---|---|
| **melhor** | IC 95% inteiro do lado bom e p de Holm < 0,05 |
| **não inferior** | estimativa do lado bom e limite ruim do IC dentro da margem |
| **pior** | piora acima da margem, IC inteiro do lado ruim e p de Holm < 0,05 (regra do veto, `D38:40-43`) |
| **inconclusivo** | o resto |

**Margens:** as do D38 §1 e da emenda 1 (r 0,02; KGE/NSE 0,05; |viés| 3 pontos percentuais; MAE/RMSE 5%; ETS 0,02; r das anomalias 0,02; 3 pontos para R95p, Rx1day e p99; umidade volumétrica do solo 0,005 m³/m³ no |viés| e no ubRMSE; `D38:177-182`). **O registro não tem margem em °C** para as temperaturas. Escolha de 12/12 (3d, a gravar): 0,2 °C, conferida na OMM (§10).

**Métricas principais (PROPOSTA):**
- precipitação: KGE' diário (Kling et al., 2012) e ETS nos limiares do D37 (1, 10, 20 e 50 mm/dia, `D37:204-205`); o p95 com limiar tirado da estação, o mesmo para todos os produtos;
- temperaturas máxima e mínima do ar, umidade relativa do ar, velocidade do vento a 2 m e radiação solar: RMSE e |viés|, com o valor na unidade e a diferença (regra 6b);
- umidade volumétrica do solo: ubRMSE e r das anomalias;
- vazão: KGE.

"Melhor" na variável exige "melhor" em todas as métricas principais; qualquer "pior" vale como "pior".

**Escala:** as regras do D37, emenda 2: pixel que contém o ponto, verdade em grade levada pela média de área, e representatividade com a média dos postos do mesmo pixel (`D37:119-125`, `:222-223`). Mais uma comparação numa escala comum grossa (todos agregados à resolução do concorrente mais grosso). "Melhor" vale nas duas escalas ou é escrito por escala.

**Janela do dia:** a regra do D37 (`D37:134-137`), por base e período. Sem alinhamento possível, o diário leva aviso e vale o mensal.

## 5. Frase permitida no fim (PROPOSTA)
- "**melhor que o mercado** na variável X": melhor que **cada** concorrente com verdade independente, no Brasil, e sem nenhum "pior" em região;
- "**não inferior ao melhor do mercado**": nenhum "pior" no Brasil e pelo menos "não inferior" ao melhor concorrente. "O melhor" = o de menor erro na métrica principal no Brasil, escolhido pela mesma régua, antes;
- qualquer "pior" fica escrito como está, sem frase de resumo.

## 6. Períodos (PROPOSTA)
- Os blocos do D37, emenda 1 (`D37:84-90`): 1961–1980 (o ERA5-Land cobre), 1981–2000, 2001–2025 e 2026 à parte.
- Cada produto no período comum dele com a verdade; bloco parcial é marcado (o MERGE começa em 1998). Anos de início dos outros: a conferir antes de fixar.
- 2026 refeito em janeiro de 2027 (`D37:440`).

## 7. Conferências já vistas
O D23, o T4 (GLEAM na ETr) e o SMAP L3 da V19R já foram vistos. Não decidem aqui e são citados com o aviso "já visto antes do protocolo".

## 8. Teste sintético antes (regra 5)
1. Caso nulo (todos iguais): "melhor" ou "pior" falsos ≤ 5% depois do Holm.
2. V2 melhor numa região e igual em outra: o protocolo devolve "melhor" e "não inferior" ali.
3. Erros com correlação espacial: conferir a cobertura do bootstrap por blocos.
4. Verdade dentro do concorrente: conferir que o aviso sai.

## 9. O que só o responsável decide

1. **A frase que o V2 pode usar** (§5). Ele disse "melhor com tudo já temos no mercado" (relatado em `G_FONTES_E_LACUNAS.md:10-11`), que pode ler "melhor que" ou "melhor, usando tudo".
2. **Lista fechada de concorrentes** (§2), antes de qualquer download.
3. **Decide ou só informa?** Recomendo só informar (não muda a aprovação do V2), para não reabrir D37 a D40.
4. **Onde o V2 perder**: só registrar, ou abrir o tratamento individual (D39 §5). Se abrir, as estações da verdade não podem entrar na grade.
5. **Cemaden**: decide no semiárido com o aviso de camada, ou só leitura.
6. **Margem em °C** das temperaturas: escolhida em 12/12, 0,2 °C (§10).
7. **Verdades bloqueadas nesta rede** (aeroportos, BSRN, SONDA/LABREN, Agritempo): se ele vai baixá-las no aparelho dele, ou se essas variáveis ficam "sem verdade independente".

Textos prontos (um por ação, nesta ordem):

A conferência de licença, acesso, lista e ano de início foi feita em 12/12, só leitura: §10.
```
Pode gravar o protocolo de comparação com o mercado com as escolhas 3a, 3c e 3d
```

## 10. Escolhas do responsável (12/12) e o que foi conferido

Ele pediu em 12/12, às 05h54: "Execute de forma automática tudo que acha necessário", em resposta à recomendação. Cada escolha abaixo está marcada **escolha do responsável, 12/12, a gravar**: vale como decisão proposta, mas só entra no registro com o "pode gravar" dele.

- **§9 item 1, frase (3a). Escolha do responsável, 12/12, a gravar.** A frase permitida é "não inferior ao melhor do mercado", só onde o teste do §5 a sustentar. "Melhor" só vale na variável, região e métrica em que o teste der a classe "melhor". Hoje isso deixa de fora as variáveis do ar, porque as verdades delas estão bloqueadas nesta rede (§3). Na precipitação, "o melhor" é só entre os produtos que decidem, sem MERGE, MSWEP e CHIRPS, que ficam só leitura (abaixo); a frase tem de dizer isso.
- **§9 item 3, decide ou informa (3c). Escolha do responsável, 12/12, a gravar.** A comparação só informa e não muda a aprovação do V2.
- **§9 item 6, margem em °C (3d). Escolha do responsável, 12/12, a gravar.** A margem é 0,2 °C nas temperaturas máxima e mínima do ar.
  - **Fonte:** OMM, guia de instrumentos (WMO-No. 8), volume I, capítulo 1, anexo 1.A, linha 1.1, "Air temperature", edição preliminar de 2018 (lida em 12/12).
  - **O que a fonte diz:** incerteza exigida de 0,1 K entre −40 °C e +40 °C (0,3 K fora disso) e **incerteza alcançável de 0,2 K**. A nota diz que o abrigo do sensor pode mudar isso.
  - **Conclusão:** 0,2 °C é o que um termômetro bom alcança, não o que a OMM exige. As edições de 2021 a 2024 não foram abertas.
  - **PROPOSTA:** aplicar a margem ao |viés| e ao MAE/RMSE em °C. As margens em % do D38 §1 continuam valendo para o resto.
- **3b, licença, acesso e lista de estações** (páginas oficiais, lidas em 12/12):

| Produto | Licença | Começa em | Lista de estações publicada | Efeito pela regra 3 do §3 |
|---|---|---|---|---|
| MERGE | CC BY 4.0 (catálogo do INPE) | 1998 no leia-me; 2000-06-01 no catálogo STAC | não | só leitura |
| MSWEP | CC BY-NC 4.0 (não comercial), cadastro com e-mail institucional | 1979 | não | só leitura |
| CHIRPS | v2 domínio público (CC0), produção termina depois de dez/2026; v3 CC BY 4.0 | 1981 | não | só leitura; de 2027 em diante, v3 |
| IMERG V07 | livre; no Earth Engine | 1998 | — | a conferir que pluviômetros entram |
| PERSIANN-CDR | CC0; no Earth Engine | 1983 | — | a conferir que pluviômetros entram |
| ERA5-Land | CC BY; no Earth Engine | 1950 | — | reanálise; a conferir pela regra 3 do §3 |
| AgERA5 | CC BY; no CDS (no Earth Engine só cópia da comunidade) | 1979 | — | reanálise corrigida |
| NASA POWER | sem restrição, CC BY 4.0 | meteorologia 1981, radiação 1984 | — | modelo |
| GLDAS 2.1 e MERRA-2 | abertos; no Earth Engine | 2000 e 1980 | — | modelo |
| GLEAM 4.3 | livre; uso comercial só com aprovação; cadastro e SFTP | 1980 (4.3a até 2024), 2003 (4.3b até 2025) | — | modelo |
| MOD16 | sem restrição; no Earth Engine | 2000 | — | satélite |
| ESA CCI SM | "só para fins científicos" | 1978 a 2024 | — | satélite |
| SMAP L3 e L4 | domínio público; no Earth Engine | 2015-03-31 | — | satélite |

  - **O que muda:** MERGE, MSWEP e CHIRPS não publicam lista de estações. Pela regra 3 do §3, a comparação com eles na precipitação é só leitura. Na precipitação, decidem só os produtos em que a verdade fica fora da entrada.
  - **Uso comercial:** se a frase do 3a for usada em material comercial, MSWEP (não comercial), ESA CCI SM (só científico) e GLEAM (pede aprovação) ficam de fora dessa frase ou pedem autorização.
- **§9 itens 2, 4, 5 e 7:** sem escolha nova. As verdades bloqueadas (item 7) continuam com ele, no aparelho dele.
