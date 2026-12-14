# Passagem de 14/12/2026, NOITE: LEIA ESTE ARQUIVO, depois `PASSAGEM_2026-12-14.md` (só o que continua valendo; o que muda está no §1)
Só texto. Escrita para outra conta continuar. Esta passagem **não substitui** a `PASSAGEM_2026-12-14.md`: ela traz o que mudou depois dela. Antes de citar o estado de qualquer tarefa, rode `python3 .claude/hooks/estado_sab.py` e confira o `fila_estado` e o LOG (regra 12 do CLAUDE.md).

## 1. Estado em 14/12/2026, ~16h40 de Brasília (19h36 UTC; conferido pelo `estado_sab.py`)
- `validacoes-2` em `ee1d5c5`. **Fila:** nada rodando, nada falhou. Pendentes desde 04/12, sem disparo: `d23b_refazer`, `k16`, `resolucao_modis`. Últimos `ok`: `d39_teste_b9` (14/12 15h42, Brasília) e `d39_cota_ee` (14/12 06h12). O git e o `estado_sab.py` usam UTC.
- **A `PASSAGEM_2026-12-14.md` está desatualizada nestes pontos:** diz "último ok = `d38_quadro_final`"; diz que a escolha 16A "continua sem registro"; lista como pendentes a nova leitura da cota (§2.2 item 4), o "pode gravar" do B9 (item 5) e o registro da 16A (item 3) e os itens 1, 3 e 4 do §3. Todos estão resolvidos (abaixo).

## 2. O que foi feito em 14/12 (cada item com "pode" próprio; todos só texto, exceto o B9)
- **B9 (escolha 16A) passou na 4ª versão, código `e24e2fb`** (fila, 15h41–15h42): 3 dias do SAB_V1 (01 a 03/01/2026), 8 variáveis, 24 bandas de 16 bits com escala em `SAB_SIM/TESTE_B9_16BITS` (apagado no fim). **Grade gravada 452 × 391**, igual à lida de `SAB_V1/SAB_2026_01_01`. Erro de ida e volta até a meia escala; 0 pixels cortados pelo clamp; máscara igual. sizeBytes 2.621.939; cota +0 (28.603 assets, 117,049 GB). Resultado em `pesquisa/resultados_d39/TESTE_B9.md` e `rotinas/conferencia/logs/d39_teste_b9.txt`.
- **Razão correta:** o 0,309 do B9 é contra o cru do próprio 16 bits (8.483.136 bytes, 2 bytes por valor). **Contra o float32 cru (16.966.272 bytes) é 0,155.** O B9 não mediu viés, r nem MAE contra estações, nem rodou o float32 de controle (o −56% de espaço é estimativa entre bases diferentes).
- **Histórico do B9:** falhou 6 vezes por premissa errada de grade 394 × 394 (a real é 452 × 391); a 3ª versão (`17ff3e4`) gravou 453 × 391 (região sobre a borda exata); a 4ª (`e24e2fb`) devolveu o recuo de 0,25 pixel só na exportação e passou. Desvio declarado da regra 5: critério "grade gravada = grade lida" entrou na 3ª versão.
- **DECISÃO DO RESPONSÁVEL (14/12): formato do SAB_V2 (B9) = inteiro de 16 bits com escala por banda, item da etapa 1 da R1** (`ESCALA_INTEIRO.md` §3.1 e §3.2), com **função única de decodificação** antes de qualquer leitura no painel, nos pedidos e nas exportações. Gravada no topo de `registro/SAB_V2_DECISOES.md` (`9e20a8d`). Não decide a resolução de 0,05° nem o tipo do escoamento.
- **Correções de texto:** `ec532b4` (registro do resultado do B9), `e76c5ad` (comentário de `fila.py:588`: grade 452 × 391), `dd6681e` (estimativa de armazenamento do D39 refeita: 176.732 pixels, +12,2%), `805e02b` (`DIARIO_SAB.md` linha 108), `005e932` (razão 0,309 → 0,155 e 40,2% e 394 × 394 marcados como desatualizados em `SAB_V2_DECISOES.md`, `PROTOCOLO_D39` e `ESCALA_INTEIRO.md`, sem apagar).
- **Limitação da capa** (`ee1d5c5`, topo do `CONTINUAR_AQUI.md`): a janela de `pesquisa/capa_mapa.py` (394 × 394, canto −73,9 / 5,4, igual ao `TRANSFORM` de `sab_pedido.py:105`) está deslocada 1 pixel da grade real (452 × 391, canto −74,0 / 5,3). Fica de fora a coluna oeste (ponta do Acre) e as ilhas oceânicas; os valores dos pixels desenhados não mudam. Corrigir exige a fila `capa_mapa`, ajustar `capa_normal_regioes.py` e `teste_capa.py`, regerar o `Formulario.html` e colar no Apps Script. Recomendação do decisor: deixar como está. O `TRANSFORM` de `sab_pedido.py` tem o mesmo canto; não se verificou se isso afeta pedidos na borda oeste.

## 3. O que continua pendente (cada um com "pode" próprio, um por mensagem; o texto passa antes pelo decisor-sab)
1. **Resolução de 0,05° do SAB_V2** (D39 §4): segue a regra do D39; hoje o caso-base é 0,1° em 452 × 391. A 0,05° o 16 bits cabe (~84 GB estimados); o float32 não caberia com a SAB_V1 no Earth Engine.
2. **Tipo do escoamento** (uint16 ou int16): fica para o teste sintético antes da gravação.
3. **Função única de decodificação** dos 16 bits: não existe; código e teste sintético, com revisão do decisor-sab item a item, antes de qualquer leitura.
4. **Outros itens da etapa 1 da R1** e as etapas da fase 2 do D38 (evapotranspiração real, precipitação no histórico, umidade volumétrica do solo, escoamento total), cada uma com o seu "pode"; a "emenda só de texto do ar de 2026" e as correções "0b" (itens 2, 3, 4, 6 e 7 da `PASSAGEM_2026-12-13_AUDITORIA.md`) seguem como na `PASSAGEM_2026-12-14.md` §2.2.
5. **3 tarefas pendentes da fila** (`d23b_refazer`, `k16`, `resolucao_modis`): disparar ou retirar, cada uma com o seu "pode".
6. **`rastro_pacotes`:** as fontes discordam do prazo (ver `PASSAGEM_2026-12-14.md` §2.2 item 8).
7. **Atualização do `CONTINUAR_AQUI.md` e do `DIARIO_SAB.md`** (linhas 103 e 109 ainda dizem que o PR #55 está aberto; Parte 1 sem `eafe492` e `758ab88`); o painel `registro/PAINEL_FILA.md` está atrasado.
8. Se a janela da capa for corrigida: ver o §2 (limitação da capa).
- **Prazos:** 21/12 CEMADEN; ~23 a 26/12 D8; 28/12 a conferência semanal passa a falhar (`MIN_DIAS_PREVISAO = 10`); **31/12/2026 trava do SAB_V1**; 01/01/2027 rotina diária do SAB_V2; ~06/01/2027 F1–F3; 11/01/2027 a conferência semanal falha se a defasagem do ERA5 passar de 10 dias.

## 4. Comando de abertura do canal do SAB (colar na primeira mensagem do canal)
```
Primeiro rode git fetch origin validacoes-2 e git checkout validacoes-2. Depois leia, nesta ordem, só leitura: (1) o CLAUDE.md do ramo validacoes-2; (2) registro/SAB_V2_DECISOES.md; (3) o git log -20 --oneline do validacoes-2; (4) todas as passagens da data mais nova (registro/PASSAGEM_2026-12-14_NOITE.md primeiro, depois registro/PASSAGEM_2026-12-14.md); o registro/DIARIO_SAB.md só por busca (grep) do que o assunto pedir, não inteiro. Rode o estado_sab.py e confira o fila_estado e o LOG antes de citar o estado de qualquer tarefa. Siga as regras do CLAUDE.md: nenhuma alteração sem o meu "pode"; um item por mensagem (salvo a exceção da regra 9); todo "pode" em bloco de código, com arquivo, ação e "só isso"; o decisor-sab confere, conforme a regra 9, cada "pode" que grave, dispare a fila, rode o quadro final ou altere o registro, e eu vejo a Conferência das fontes completa. Para não perdermos informação: a cada "pode" meu, a cada commit e a cada resultado, proponha a linha correspondente do registro/DIARIO_SAB.md (data, hora, fonte) e peça o meu "pode" para gravá-la. Ao terminar, mostre só o estado e o próximo "pode", em respostas curtas.
```
O canal só herda o que está no repositório: o "pode" não passa de uma conversa para outra, e cada ação nova pede o "pode" de novo.

## 5. O que NÃO foi conferido
- `sab-motor` e `sab-previsoes` (HTTP 403 na auditoria de 13/12).
- Painel do Earth Engine, motor e previsão GFS em relação ao formato de 16 bits: nenhuma fonte lida.
- Compressão do 16 bits em outras estações do ano (o B9 usou 3 dias de verão) e a geometria de 0,05° (não conferida).
- Se o `TRANSFORM` deslocado de `sab_pedido.py` afeta pedidos na borda oeste.
- As linhas 103 e 109 do `DIARIO_SAB.md` e a Parte 1 (só o que a `PASSAGEM_2026-12-14.md` diz).
