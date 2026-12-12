# Rascunho 1: nota de vigência do B13

Rascunho de 12/12/2026, feito a pedido do responsável ("Pode os quatro", 12/12 05h24). **Não está gravado no repositório.** Gravar pede o "pode gravar" dele (regras 0 e 8 do `CLAUDE.md`). Nada roda; nada muda no SAB_V1, no motor, na fila ou no Earth Engine. Revisado por um revisor separado (Opus) em 12/12; as correções dele estão aplicadas.

Referências de linha: ramo `validacoes-2`, commit `1097302`. PROPOSTA = ainda não registrado.

## 1. O que está registrado hoje

- **B13** (`registro/SAB_V2_DECISOES.md:181`, 07/12): o BR-DWGD é a "base principal"; só o que o autor calculou ou estimou com fórmula genérica é comparado com outras bases (C1 ETo, C2 radiação solar das convencionais por Angström, C3 velocidade do vento a 2 m por 0,75 × u10). Precipitação, temperaturas máxima e mínima do ar, umidade relativa do ar e radiação solar das automáticas "permanecem como dado principal" (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md:136-162`).
- **B14 / D39** (`registro/SAB_V2_DECISOES.md:182`): grade própria (SAB-E). Palavras do responsável: "quero igual para melhor e não depender dos dados dele e que sirva para validação para os próximos anos".
- **D39, emenda 2, item 1** (`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:196-201`): fase 1 = 8 bandas da grade própria (precipitação, temperaturas máxima e mínima do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar, DPV, ETo); "Até lá vale o B13".
- **D38, emenda 5, item 3.3** (`pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:391-409`, "Pode registrar com (c)", 11/12 21h26): temperaturas máxima e mínima do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar, DPV e ETo do histórico passam a vir da grade própria do D39, decididas por variável, região e período contra redes independentes do BR-DWGD.

**O topo do registro já diz isso**, com "valendo só com o D39 aprovado na rodada única" (`registro/SAB_V2_DECISOES.md:3`; também `registro/CONTINUAR_AQUI.md:16`). O problema é só que a **linha do B13** não acompanhou: quem lê só a tabela entende que o BR-DWGD é a base principal do V2 sem prazo.

## 2. Texto da nota (para acrescentar à linha do B13, sem apagar nada)

> **Vigência (nota de 12/12/2026):** o B13 vale até a aprovação do D39 na rodada única (B14). Se o D39 for aprovado, no histórico (até 2025, `D38:394-395`) as temperaturas máxima e mínima do ar, a umidade relativa do ar, a velocidade do vento a 2 m, a radiação solar, o DPV e a ETo passam a vir da grade própria do D39, por variável, região e período, pela regra do D38 §1 e do D39 §4, contra redes independentes do BR-DWGD; onde não houver verdade independente, decide a validação cruzada, com o aviso "sem verdade independente"; onde ainda piorar, naquele ponto fica o BR-DWGD, com aviso e marcado como pendente (`PROTOCOLO_D38_TRATAMENTOS.md:391-409`). Se o D39 não for aprovado, o histórico dessas variáveis fica no BR-DWGD, sem a correção por região × mês, com aviso, e a correção por região × mês sobre o BR-DWGD (D38, emenda 4, item 7) fica só para 2026 em diante (`:393-395`). A precipitação histórica entra pela frase da escolha 1a, no fim da nota (§6). O SAB_V1 não muda.

A nota não decide nada novo: só copia para a linha do B13 o que a emenda 5 do D38 já decidiu.

## 3. Onde o registro se contradiz ou fica em silêncio

**(a) Precipitação histórica: duas regras abertas.** O D39, emenda 2, item 1, põe a precipitação na fase 1 da grade própria (`D39:196-201`). A emenda 5 do D38 deixa a precipitação de fora de propósito: ela segue no caminho C0 a C3 sobre o BR-DWGD testado nos postos da ANA (`D38:382-385`; candidatos em `D38:248-263`), e a emenda fecha a questão "só para as variáveis do ar" (`D38:417-419`). A relação entre os dois é "decisão própria" (`D39:214-217`). Até alguém decidir, a precipitação fica no B13. **Escolha de 12/12 (1a), a gravar: §6.**

**(b) Homogeneização da velocidade do vento a 2 m e B3.** A linha 391 do D38 já põe a velocidade do vento a 2 m histórica na grade própria. As linhas 418-419 deixam como decisão própria o que acontece com o item 6 da emenda 4 (homogeneização da velocidade do vento a 2 m **sobre o BR-DWGD**, `D38:276-278`) e, por consequência, com o B3 (degraus da velocidade do vento a 2 m, decidido em 07/12, `registro/SAB_V2_DECISOES.md:171`). **O registro não diz o que acontece com o B3 se o D39 for aprovado**, por exemplo nos pontos em que o BR-DWGD fica como reserva. **Escolha de 12/12 (1b), a gravar: §6.**

**(c) C1, C2 e C3 do B13.** São as comparações da ETo, da radiação solar das convencionais e da velocidade do vento a 2 m com outras bases. Se o D39 for aprovado, essas três variáveis passam à grade própria, e o registro não diz se as comparações do B13 ainda têm objeto. Não há protocolo do B13 em `pesquisa/`. **Escolha de 12/12 (1c), a gravar: §6.**

**(d) Fonte do ano corrente.** O D37, emenda 3, põe o BR-DWGD como fonte definitiva de cada ano (`pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:174`); o D39 §6 troca pela grade própria do ano (`D39:140-148`). Tratado no rascunho 2.

**(e) Definição do V2.** `registro/SAB_V2_DECISOES.md:44` é de 30/11 e não cita o D39 nem o D40. Não contradiz ("todas as correções aprovadas" cobre o D39 se ele for aprovado); só está desatualizada.

## 4. Lugares que ainda repetem a versão antiga

Só leitura; nada foi alterado. O `origin/main` não tem "B13", "dado principal" nem "base principal".

Para atualizar (PROPOSTA de nota curta, "até a aprovação do D39; ver B13"):
1. `registro/SAB_V2_DECISOES.md:181`: a linha do B13. Nota do §2.
2. `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md:138` e §6.2 (`:155-162`): "O BR-DWGD é a base principal do SAB". Nota no começo do §6.
3. `registro/SAB_x_XAVIER_METODOS_2026-12-07.md:65-67`: repete o B13.
4. `registro/SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md:54-55` e `:105`: variáveis do ar no V2 decididas pelo M1. Superado: o M1 virou leitura "dentro da amostra" (`D38:386-388`).
5. `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:24`: "Demais variáveis: sem mudança até a decisão do D10".
6. `registro/RESUMO_SAB_V2.md:49` e `pesquisa/resultados_d37/RESUMO_SAB_V2.md:49`: o mesmo do item 5.
7. `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:22`: "V2 = tudo da V1.8 + ...".
8. `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` §2b.3, §3.6 e §7: o desvio 10 da emenda 5 do D38 propõe tirar aeroportos e SONDA/LABREN/BSRN da grade (`D38:479-481`). Não é o B13, mas é versão anterior.

Opcional (o próprio arquivo avisa ou já está certo):
9. `registro/CONTINUAR_AQUI.md:210-211`: "permanece como dado principal". O topo do arquivo (`:16`) já traz a versão nova.
10. `registro/SAB_V2_DECISOES.md:44`: definição do V2 (§3e).
11. `registro/SAB_V2_DECISOES.md:63` e `:208`, e `D37:174`: fonte do ano corrente. Tratado no rascunho 2.

Fica como está:
- `D39:17-18` ("Até o D39 decidir, a regra do B13 continua valendo"): está certo.
- `registro/PERIODOS_FONTES_2026-12-07.md:13`, `registro/INVENTARIO_PERIODOS.md:19`, as linhas do `CLAUDE.md` com "BR-DWGD 1961–2025", `registro/RASCUNHO_AVISOS_DICIONARIO.md` e `pesquisa/PLANO_SAB_V2.md:51`: descrevem o SAB_V1, e isso continua certo.
- `registro/PASSAGEM_2026-12-09.md:30`, `registro/ANDAMENTO.md:76` e `registro/conversas/`: registro do que se pensava na data.

## 5. O que só o responsável decide

1. **Gravar a nota** do §2 na linha do B13, com uma linha no topo do `registro/SAB_V2_DECISOES.md` no mesmo commit (regra 9).
2. **Precipitação histórica** depois do D39: grade própria (D39, emenda 2, item 1) ou C0 a C3 sobre o BR-DWGD (D38, emenda 4, item 3). Até decidir, fica no B13.
3. **O que acontece com o item 6 da emenda 4 e com o B3** se o D39 for aprovado (§3b).
4. **C1, C2 e C3 do B13**: se ainda valem depois do D39 (§3c).
5. **Notas curtas nos itens 2 a 8 do §4**, ou só a linha do B13.

Textos prontos (um por ação):

```
Pode gravar a nota de vigência do B13 com as escolhas 1a a 1c
```
```
Pode gravar as notas curtas nos itens 2 a 8 da lista do rascunho 1
```

## 6. Escolhas do responsável (12/12)

Ele pediu em 12/12, às 05h54: "Execute de forma automática tudo que acha necessário", em resposta à recomendação. Cada escolha abaixo está marcada **escolha do responsável, 12/12, a gravar**: vale como decisão proposta, mas só entra no registro com o "pode gravar" dele.

- **§5 item 2, precipitação histórica (1a). Escolha do responsável, 12/12, a gravar.** A precipitação histórica entra na grade própria (D39, emenda 2, item 1). O BR-DWGD tratado pelo D38, emenda 4, item 3, só entra nos pontos em que a grade própria piorar, pelo teste ponto a ponto do D39 §5. Nesses pontos, o tratamento da precipitação sobre o BR-DWGD é o que a escolha entre C0 e C3 do D38, emenda 4, item 3, der (`D38:248-263`). Esses C0 a C3 da precipitação não são os C1 a C3 do B13.
- **§5 item 3, B3 e item 6 da emenda 4 (1b). Escolha do responsável, 12/12, a gravar.** O B3 e a homogeneização da velocidade do vento a 2 m (item 6) valem só nos pontos em que o BR-DWGD fica como reserva. No resto da grade não se aplicam.
- **§5 item 4, C1 a C3 (1c). Escolha do responsável, 12/12, a gravar.** C1, C2 e C3 do B13 (comparações da ETo, da radiação solar das convencionais e da velocidade do vento a 2 m, `SAB_V2_DECISOES.md:181`) viram só comparação e não decidem nada.
- **§5 itens 1 e 5:** sem escolha nova. A nota do §2 continua esperando o "pode gravar". As notas curtas do §4 só entram se ele pedir.

**Frase para acrescentar ao fim da nota do §2, junto com ela:** "Escolhas de 12/12/2026: precipitação histórica na grade própria, com o BR-DWGD tratado só onde ela piorar; B3 e homogeneização da velocidade do vento a 2 m só nos pontos em que o BR-DWGD fica como reserva; C1 a C3 do B13 (ETo, radiação solar das convencionais, velocidade do vento a 2 m) só como comparação." Esta frase substitui, na nota do §2, a frase "A precipitação histórica não está coberta por esta nota".
