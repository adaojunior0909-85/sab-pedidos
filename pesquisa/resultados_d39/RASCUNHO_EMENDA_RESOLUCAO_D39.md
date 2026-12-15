# RASCUNHO da emenda de resolução do D39: etapa 2 da R1 toda a 0,1°; emenda 1 e o 0,05° para a etapa posterior

**Situação: rascunho, sem gravar no protocolo, criado pela escolha 8-1 do responsável em 15/12/2026 ~10h56 de Brasília.**
Palavras do responsável (15/12/2026, ~10h56 de Brasília, resposta à segunda lista em lote de 15/12; quebras de linha marcadas com " / "): "[...] / Item 8 (rascunho da emenda de resolução do D39), opção 8-1 (RECOMENDADO) / [...] / Pode, só texto, no validacoes-2, com conferência no GitHub. Nada grava no protocolo, roda ou vai ao Earth Engine."
Gravar este texto em `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` e no topo do `registro/SAB_V2_DECISOES.md` é item posterior, com "pode" próprio do responsável (regras 0 e 9); até lá o PROTOCOLO_D39 fica como está. Nada aqui roda, grava no Earth Engine ou muda código. Preparado pelo decisor-sab em 15/12/2026; todas as citações conferidas no validacoes-2 em e441f23.

## De onde vem
- Decisão do responsável de 15/12/2026, ~08h53 de Brasília, nas palavras dele: "Vamos primeiro padronizar o v2 tudo para 0.1 e posteriormente acharmos um modo de fazer todos os dados padrões a 0.05 se for viável." Registrada no topo do `registro/SAB_V2_DECISOES.md`, entrada "15/12/2026: DECISÃO DO RESPONSÁVEL: SAB_V2 primeiro todo a 0,1°; o 0,05° fica para uma etapa posterior, se for viável; reabre a decisão de 14/12 "resolução do SAB_V2 segue a emenda 1 do D39 sem mudança"" (commit cb4a080; registro autorizado às ~09h01; `registro/DIARIO_SAB.md`, Parte 2, nº 36).
- Essa entrada diz: "na etapa 2 da R1 todas as bandas do SAB_V2 saem a 0,1° na grade lida 452 × 391, e a emenda 1 do D39 fica gravada para a etapa posterior, sem decidir a resolução da etapa 2" e "A emenda datada do PROTOCOLO_D39 (emenda 2 item 1, l.209; Emenda da unidade do ponto, itens 1 e 6, l.289 e l.302-303) tem "pode" próprio, e até ela o protocolo fica como está". Este rascunho é o texto dessa emenda datada.
- Ela reabre a decisão de 14/12/2026 "resolução do SAB_V2 segue a emenda 1 do D39 sem mudança; caso-base 0,1° na grade 452 x 391" (`registro/SAB_V2_DECISOES.md`, entrada de 14/12, com a nota de 15/12).

## Regra 5 (o que já foi visto)
- A grade do D39 não rodou: não existe grade própria nem comparação dela com o BR-DWGD (`pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` l.306-307, Emenda da unidade do ponto, item 8). O teste de resolução da emenda 1 não existe (`pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.3).
- Visto depois de 13/12: o teste de gravação `d39_teste_b9` (14/12; `pesquisa/resultados_d39/TESTE_B9.md`), que grava e relê 3 dias do SAB_V1 em 16 bits e mede a grade e o erro de ida e volta, não a qualidade de nenhuma resolução.
- A decisão de 15/12 ~08h53 foi tomada sem nenhum resultado de qualidade a 0,1° nem a 0,05°.

## Texto proposto da emenda (a gravar no fim do PROTOCOLO_D39, com a data do "pode")

### Emenda da resolução da etapa 2 da R1 (data do "pode")
Fixada antes de qualquer disparo da grade do D39 (regra 5). Só texto; nenhuma margem, métrica ou classe muda; nada roda nem grava.
1. **Resolução na etapa 2 da R1:** todas as bandas do SAB_V2 saem a 0,1°, na grade lida do SAB_V1: 452 × 391 pixels, transformação afim [0,09999847412109375; 0; −74,0; 0; −0,09999847412109375; 5,300001621246338] (lida de `SAB_V1/SAB_2026_01_01`, `pesquisa/resultados_d39/TESTE_B9.md` l.8). Vale para as 8 bandas da grade própria (emenda 2, item 1) e para as 8 do ERA5-Land calibrado (emenda 2, item 2).
2. **Emenda 2, item 1 (l.209), "A resolução de cada banda sai do teste da emenda 1":** na etapa 2 da R1, a resolução de cada banda é 0,1°, pelo item 1 desta emenda; o teste da emenda 1 fica para a etapa posterior (item 4).
3. **Emenda da unidade do ponto:**
   - item 1 (l.289), "na resolução que sair do teste da emenda 1": na etapa 2 da R1, o pixel de 0,1° da grade do item 1 desta emenda;
   - item 6 (l.302-303): a primeira parte, "a família de Holm e os blocos da reamostragem no nível do pixel", continua fixada na emenda 3, antes do disparo, e vale no pixel de 0,1°; a segunda parte, "o que se entrega quando a variável sai a 0,05° e o BR-DWGD é de 0,1°", passa para a etapa posterior, porque na etapa 2 nenhuma variável sai a 0,05°.
4. **Emenda 1 (l.162-197) para a etapa posterior:** o teste de resolução 0,1° × 0,05° por variável, com os concorrentes (a), (b) e (c), as covariáveis do item 2 dela e a regra do item 4 dela, fica gravado como está e não roda na etapa 2 da R1. Quando a etapa posterior rodar, ela usa a regra da emenda 1 como foi fixada em 11/12/2026. Se a etapa posterior é viável, quando roda e como grava ainda não está decidido; cada passo pede "pode" próprio do responsável (regra 0).
5. **Regra 5 na etapa posterior:** quando o teste da emenda 1 rodar, os resultados da grade a 0,1° da etapa 2 já terão sido vistos. Isso fica declarado agora, e a regra da emenda 1 não muda por causa deles.
6. **Passam para a etapa posterior, sem apagar texto, como já decidido em 15/12/2026 ~08h53:** a seção "Geometria e entrega a 0,05° (D39 l.302-303)" do `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md` (itens (a) a (e) e as 4 notas de 15/12); a decisão das duas coleções de 15/12 ~07h40; a nota do "mesmo pixel" da 12A a 0,05°; o rascunho do D43 (`pesquisa/resultados_d43/RASCUNHO_PROTOCOLO_D43.md`).
7. **Não muda:** o §3, passo 5 (interpoladores e covariáveis, inclusive altitude, ERA5-Land e satélite), que vale a 0,1°; o §4 e os passos do §5; a emenda 2 fora do item 1; a Emenda do §5; a Emenda das redes que chegarem depois; a Emenda da unidade do ponto fora dos itens 1 e 6; o rascunho da emenda 3 (inclusive a seção "Holm e blocos no nível do pixel (D39 l.302-303)" e as escolhas do responsável registradas nela, que valem no pixel de 0,1°); as escolhas 1a, 1b, 5A e 12A (a 12A a 0,1° não muda); a R1. Não aprova nem roda nada.

## Em aberto (cada um com "pode" próprio do responsável)
- Gravar a emenda acima no PROTOCOLO_D39, com a linha no topo do `registro/SAB_V2_DECISOES.md` no mesmo commit (regra 9).
- A etapa posterior do 0,05° (nas palavras do responsável, "se for viável"): se roda, quando e como grava.

## Fontes conferidas (15/12/2026, validacoes-2 em e441f23)
- `registro/SAB_V2_DECISOES.md`, entrada de 15/12 "SAB_V2 primeiro todo a 0,1°" (palavras de ~08h53; l.209, l.289 e l.302-303 citadas; commit cb4a080).
- `registro/DIARIO_SAB.md`, Parte 2, nº 36 (mesmas palavras).
- `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`: emenda 1, l.162-197; emenda 2, item 1, l.209; §3, passo 5, l.110-116; Emenda da unidade do ponto, l.286-310 (item 1, l.289; item 6, l.302-303; item 8, l.306-307).
- `pesquisa/resultados_d39/TESTE_B9.md` l.8 (grade lida 452 × 391 e transformação afim).
- `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.3 (teste de resolução não existe).
