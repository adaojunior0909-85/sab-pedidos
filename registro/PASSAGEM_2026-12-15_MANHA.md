# Passagem de 15/12/2026, MANHÃ: LEIA ESTE ARQUIVO, depois `PASSAGEM_2026-12-14_NOITE.md` e `PASSAGEM_2026-12-14.md` (só o que continua valendo)
Só texto. Escrita para outra conta continuar. Nada rodou na fila, nada foi gravado no Earth Engine, nenhum código mudou, nenhuma regra, margem ou classe mudou. A emenda 3 do D39 **não** foi gravada no protocolo (continua rascunho). Antes de citar o estado de qualquer tarefa, rode `python3 .claude/hooks/estado_sab.py` e confira o `fila_estado` e o LOG (regra 12 do CLAUDE.md).

Autorização desta passagem (responsável, 15/12/2026, ~03h36 de Brasília): "Pode gravar, só texto, a passagem de 15/12/2026 (manhã) em registro/PASSAGEM_2026-12-15_MANHA.md (arquivo novo) e o estado de 15/12 no topo de registro/CONTINUAR_AQUI.md [...] Só isso."

**Aviso de fonte:** parte do conteúdo de 14 e 15/12 foi produzida numa conversa do Claude que não gravou no repositório. O que está marcado **[colado]** vem do texto que o responsável colou nesta conversa em 15/12 (relato do decisor-sab daquela conversa); o resto foi conferido nos arquivos do `validacoes-2`. **O quadro das 20 variáveis e as métricas daquela conversa NÃO estão no repositório nem no texto colado** (no repositório há só o quadro de 12/12, `registro/QUADRO_20_VARIAVEIS_2026-12-12.md`, anterior às decisões de 14/12; não se sabe se o da outra conversa é igual): não constam desta passagem. Se forem necessários, refazer pelo decisor-sab a partir dos arquivos.

## 1. Estado em 15/12/2026, ~03h30 de Brasília (06h31 UTC; `estado_sab.py`)
- `validacoes-2` em `9f4cd9e` (15/12 06h16 UTC, "resolução do SAB_V2 segue a emenda 1 do D39"). Depois da `PASSAGEM_2026-12-14_NOITE.md` (`898e0a1`) entraram: `f81caf7` (mrros), `6c51a8e` e `42c062c` (diário, linhas nº 22 e 23), `ece18cc` (mrrob), `e9ba4e5` (contrato da função de decodificação), `95b4b6c` (painel da fila), `754010b` (capa) e `9f4cd9e` (resolução).
- **Fila:** nada rodando, nada falhou. Pendentes desde 04/12, sem tentativa: `d23b_refazer`, `k16`, `resolucao_modis`. Últimos `ok`: `d39_teste_b9` (14/12 15h42) e `d39_cota_ee` (14/12 06h12), horas da fila.
- Não existe outra passagem de 15/12 além desta.

## 2. O que está decidido sobre o SAB_V2 (topo do `registro/SAB_V2_DECISOES.md`, todas de 14/12, só texto)
1. **B9 (escolha 16A) passou** na 4ª versão (`e24e2fb`): grade gravada 452 × 391 = grade lida do SAB_V1; erro de ida e volta até a meia escala; 0 cortes; máscara igual. Razão 0,309 contra o cru do próprio 16 bits; **0,155 contra o float32 cru**. O B9 não mediu viés, r nem MAE contra estações; o float32 de controle não rodou.
2. **Formato = inteiro de 16 bits com escala por banda** (`pesquisa/resultados_d39/ESCALA_INTEIRO.md` §3.1 e §3.2), com função única de decodificação antes de qualquer leitura no painel, nos pedidos e nas exportações. A tabela das bandas é a do §3.2 do `ESCALA_INTEIRO.md`, com as duas reaberturas abaixo.
3. **Escoamento superficial (mrros):** `uint16`, escala 0,02, deslocamento −10 (valor = inteiro × 0,02 − 10), faixa −10 a 1.300,68 mm, erro 0,01 mm, ausente 65535.
4. **Escoamento subsuperficial (mrrob):** `int16`, escala 0,02, deslocamento 0, faixa −655,34 a 655,34 mm, erro 0,01 mm, ausente −32768. Custo: tipo diferente do mrros (o escoamento total só soma depois de decodificar); a margem de 2,18× depende do "~300 mm" sem fonte citada.
5. **Contrato da função única de decodificação** (seis itens): valor = inteiro × escala + deslocamento; bandas `<nome curto>_AAAAMMDD` sem `_cod`, só int16/uint16, recusa imagem com `decodificada = true` e marca a saída; propriedades `escala_<curto>`, `desloc_<curto>`, `units_<curto>` e `codificacao = 'int16/uint16 escalado'`; tabela canônica única (o bloco JS do painel sai dela e é testado contra ela); erro se as propriedades divergirem da tabela; a decodificação não corta, não grampeia, não preenche ausentes e mantém a máscara. **A função não existe.**
6. **Resolução:** segue a emenda 1 do D39 sem mudança. Caso-base 0,1° na grade 452 × 391 (176.732 pixels). A 0,05° só substitui a 0,1° numa variável se melhorar com significância (IC 95% inteiro do lado bom e p de Holm < 0,05), na etapa 2 da R1. O D39 não rodou.
7. **Quadro de cota (estimativa a partir do B9 e do SAB_V1; não medido a 0,05°):** livre 151,4 GB (usado 117,05 de 268,44 GB; assets 28.603 de 50.000).
   | Cenário | 16 bits | float32 |
   |---|---|---|
   | Fase 1 (8 bandas) a 0,1° | 21,1 GB (13,9% do livre) | 48,1 GB (31,8%) |
   | Fase 1 a 0,05° | 84,3 GB (+63,2 GB; +300%; 55,7%) | 192,5 GB (não cabe; faltam 41,1 GB) |
   | Fase 1+2 (16 bandas) a 0,1° | 42,1 GB (27,8%) | 96,2 GB (63,6%) |
   | Misto: fase 1 a 0,05° + 8 bandas do ERA5-Land a 0,1° | 105,3 GB (69,6%) | 240,6 GB (não cabe) |
   | Fase 1+2 a 0,05° (só teto) | 168,5 GB (não cabe com a SAB_V1; faltam 17,1 GB) | 384,9 GB |
   Risco: V2 a 0,1° e depois a 0,05° com a SAB_V1 ainda no Earth Engine ocupa ~147,4 dos 151,4 GB livres (97%).
8. Também de 14/12: emendas 8, 9 e 10 do D38 gravadas (verdade independente; gradient boosting como 4º degrau; provisório do V2 em 2027). **Não existe script do SAB_V2 para 2027**: a emenda 10 sozinha não garante produto em 01/01/2027.

## 3. Emenda 3 do D39: quadro de 15/12 (continua RASCUNHO em `pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md`)
**Não pode ser gravada hoje.** A condição de 12/12 02h34 (`SAB_V2_DECISOES.md` l.199, reafirmada na l.72; `PROTOCOLO_D39` l.279) segue em vigor: downloads do §2b.1, conferência de Durre et al. (2010), teste sintético e outro "pode". Impedimentos [colado; conferidos pelo decisor-sab desta conversa nos arquivos citados]:
- o teste sintético da emenda 3 não existe (`pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.58);
- faltam no rascunho dois itens que a emenda da unidade do ponto manda fixar na emenda 3 (`PROTOCOLO_D39` l.302–303): a família de Holm com os blocos da reamostragem no pixel, e o que se entrega quando a variável sai a 0,05° e o BR-DWGD é de 0,1°;
- o rascunho ainda não incorpora a conferência do Durre de 14/12: as marcas "[literatura, a conferir]" seguem nas linhas 13, 139, 151, 157, 175 e 204, e a l.61 ainda diz "Não conferido: todos os números de Durre".
- Desalinhamentos com o Durre [colado; conferido contra o registro da leitura do artigo de 14/12, `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.43–44; o PDF não está no repositório]: recorde de precipitação em 24 h: o rascunho dá 1.825 mm (OMM) na l.46 e 1.828,8 mm "[literatura, a conferir]" na faixa que reprova (l.139); o artigo dá 1.828,8 mm (+3,8 mm; +0,21%; efeito prático nulo, o maior medido no Brasil é 683 mm); mínima acima da máxima: o rascunho reprova os dois valores, o Durre só o de mais inconsistências; amplitude defasada (+40 °C): o Durre tem o teste, o rascunho não (regra nova, pede escolha do responsável).
- Em aberto [colado]: geometria de 0,05° não conferida (pixel real 0,09999847°; 904 colunas a 0,05° = 45,2° × 45,1993° da grade lida, +0,0007°, não encaixa 2 × 2 exato; 904 × 782 = 706.928 pixels, +300%); pixel entregue ao BR-DWGD a 0,05° (em 2026 e nos pixels sem BR-DWGD só há proposta); duplicatas das variáveis do ar (o rascunho só as define para a precipitação); downloads 8A e GHCNh (contagem do GHCNh não conferida; listas divergem); vento (definição única), umidade relativa e janela do dia escolhidos em 12/12 e não gravados; rede guardada sem fração e semente; citação errada no rascunho ("D39:223" para o teste sintético; o certo é D39:232).
- Ordem até o D39 rodar na etapa 1 da R1 [colado]: (1) geometria e entrega a 0,05°; (2) Holm e blocos; (3) itens do Durre e duplicatas do ar; (4) teste sintético, com 0 cortes (a faixa que reprova, 1.828,8 mm, passa do máximo do uint16 a 0,02, 1.310,68 mm; −518,12 mm, −28,3%); (5) downloads confirmados e `FONTES.md` congelado com SHA-256; (6) gravar a emenda 3; (7) emendas de Angström, da conversão do vento e da interpolação; (8) código com revisão do decisor-sab; (9) sorteio da rede guardada; (10) "pode" do D39.
- **Divergência entre as duas conversas sobre o próximo passo:** o decisor-sab da conversa anterior recomendou a geometria e a entrega a 0,05° (rascunho, sem gravar no protocolo), por ser a primeira da ordem acima. O decisor-sab desta conversa recomendou como próximo item desbloqueado o **teste sintético da função única de decodificação** (não depende de downloads nem de dado real; contrato já decidido), e a geometria como alternativa, só como rascunho. Os dois concordam que a geometria não pode ir ao protocolo antes da condição de 12/12 02h34. A escolha é do responsável.

## 4. Pendências (cada uma com "pode" próprio, um por mensagem; o texto passa antes pelo decisor-sab)
1. Teste sintético e depois código da função única de decodificação (revisão item a item do decisor-sab; com ❌, sem commit).
2. Itens da emenda 3 na ordem do §3 (geometria e entrega a 0,05°; Holm e blocos; Durre; duplicatas do ar; teste sintético; downloads e `FONTES.md`).
3. Downloads da 8A e GHCNh (só o responsável; conferir a lista antes, `PASSAGEM_2026-12-14.md` §2.1).
4. Float32 de controle não rodou; qualquer gravação no `SAB_SIM` pede "pode gravar" (regra 3).
5. As 3 tarefas pendentes da fila (`d23b_refazer`, `k16`, `resolucao_modis`): disparar ou retirar.
6. Script do SAB_V2 para 2027 (não existe; risco para 01/01/2027).
7. Etapas da fase 2 do D38 e correções "0b" (como na `PASSAGEM_2026-12-14.md` §2.2).
8. `DIARIO_SAB.md`: as linhas que ainda dizem que o PR #55 está aberto são **hoje as 86, 105 e 111** (as "103 e 109" da `PASSAGEM_2026-12-14_NOITE.md` l.23 andaram 2 linhas com as linhas nº 22 e 23). O PR #55 foi juntado em 14/12 00h43 UTC (`e5b5ad4`). Faltam também as linhas do diário dos commits de 14/12 depois de `42c062c` e de 15/12; a Parte 1 continua sem `eafe492` e `758ab88`.
9. Limitação da capa (janela deslocada 1 pixel): recomendação do decisor é deixar como está.
10. `rastro_pacotes`: as fontes discordam do prazo (`PASSAGEM_2026-12-14.md` §2.2 item 8; artefatos vencem em 10 e 11/01/2027).
11. Conta nova: confirmar as tarefas agendadas (`PASSAGEM_2026-12-14.md` §2.1 item 3; regra 8).

## 5. Prazos (corrigidos)
- 21/12 CEMADEN; ~23 a 26/12 D8; **31/12/2026 trava do SAB_V1**; 01/01/2027 rotina diária do SAB_V2 (o script não existe); ~06/01/2027 F1–F3.
- **Correção:** a conferência semanal **não** falha em 28/12. `rotinas/gravacao/regras_conferencia.py` l.26 usa meta = menor entre hoje + 10 dias e 31/12/2026; `SAB_V2_DECISOES.md` l.123: nada falha em 22/12, 28/12 nem 04/01/2027. Só pode falhar a partir de 11/01/2027, se a defasagem do ERA5 passar de 10 dias. A `PASSAGEM_2026-12-14_NOITE.md` l.25 está errada nesse ponto.

## 6. O que NÃO foi medido nem conferido
- Compressão a 0,05°; geometria 904 × 782 e encaixe na grade 452 × 391; 248 bandas numa imagem da grade inteira (só 11 × 11 pixels); tempos de gravação, leitura e exportação; ganho de qualidade a 0,05° por variável (o D39 não rodou); compressão do 16 bits fora do verão (o B9 usou 01 a 03/01/2026).
- O artigo de Durre et al. (2010) não foi reconferido aqui (o PDF não está no repositório); a leitura de 14/12 está em `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` §3 (l.41–47).
- O quadro das 20 variáveis e as métricas da conversa anterior (não estão no repositório; o único gravado é o de 12/12, `registro/QUADRO_20_VARIAVEIS_2026-12-12.md`).
- `sab-motor` e `sab-previsoes`; painel do Earth Engine, motor e previsão GFS em relação ao formato de 16 bits; se o `TRANSFORM` de `sab_pedido.py` afeta pedidos na borda oeste.

## 7. Comando de abertura para outra conta (colar na primeira mensagem)
```
Primeiro rode git fetch origin validacoes-2 e git checkout validacoes-2 (e git pull --ff-only). Depois leia, nesta ordem, só leitura: (1) o CLAUDE.md do ramo validacoes-2, inteiro; (2) registro/SAB_V2_DECISOES.md (o topo, com as entradas de 14/12, e as seções DECISÃO EM VIGOR); (3) registro/PASSAGEM_2026-12-15_MANHA.md, depois registro/PASSAGEM_2026-12-14_NOITE.md e registro/PASSAGEM_2026-12-14.md, só no que continua valendo; (4) git log -20 --oneline do validacoes-2. Rode python3 .claude/hooks/estado_sab.py e confira o fila_estado e o LOG antes de citar o estado de qualquer tarefa. O registro/DIARIO_SAB.md, o registro/CONTINUAR_AQUI.md, os protocolos e os resultados só por busca (grep), não inteiros. Siga as regras do CLAUDE.md: nenhuma alteração sem o meu "pode"; um item por mensagem (salvo a exceção da regra 9); todo "pode" em bloco de código, com arquivo, ação e "só isso"; o decisor-sab confere cada "pode" que grave, dispare a fila, rode o quadro final ou altere o registro, e eu vejo a Conferência das fontes completa; assunto de decisão vai ao decisor-sab. Antes de gravar, pergunte se há outra conversa mexendo no SAB (regra 8). A cada "pode", commit e resultado, proponha a linha do registro/DIARIO_SAB.md e peça o meu "pode" para gravá-la. Responda em português, curto (leio no celular): mostre só o estado e o próximo "pode".
```
O canal novo só herda o que está no repositório: o "pode" não passa de uma conversa para outra.
