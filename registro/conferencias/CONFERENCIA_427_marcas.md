# Conferência do texto para publicar as marcas do CHIRPS (24/12/2026, só leitura)

Revisão feita pelo decisor-sab. Nenhum ❌. Nada foi alterado: sem commit, fila ou Earth Engine.

## Conferências
- ✅ Ordem: 1ª ida, célula no Colab, 2ª ida (PROTOCOLO_D39 l.1864-1866 e l.1607). Publicar as marcas é o próximo passo.
- ✅ A LP-N, item 5 (l.1606), pede "pode" próprio para levar o CSV ao repositório.
- ✅ O commit não dispara nada (não toca no PEDIDO.json nem em pesquisa/sab_v2/**).
- ✅ Regra 5: a regra da VZ-1 e a data final (31/12/2025) foram fixadas antes. Nada da P1 em diante foi calculado.
- ⚠ A LP-N, item 5, também pede "pode" para rodar a célula. Quem rodou foi o próprio responsável; o registro diz isso, sem inventar palavras dele.
- ✅ CSV: só rede, estação, ano e mês; sem coordenada, sem linha das listas do CHC, sem BR-DWGD. 2.840.028 linhas, 0 de fora do cadastro, 0 repetidas.

| Rede | Estações marcadas | No cadastro |
|---|---|---|
| ANA convencional | 8.164 | 10.373 |
| GHCN-Daily | 2.966 | 3.531 |
| INMET automática | 582 | 647 |
| INMET convencional | 397 | 587 |

- ⚠ LP-N, item 2 ("inteiras ou em parte"): o CSV mostra quais das nossas estações têm uma do CHIRPS a até 1 km (ou na célula de arredondamento), mês a mês. O item 4 declara que isso é resultado nosso, e não a lista (confirmado no nº 417). É leitura do projeto, não resposta do CHC.
- ✅ Ficha: só SHA-256, regra e contagens. Resumo: só tempos, memória, contagens e o "pode" da 1ª ida.
- ⚠ O "pode" da 1ª ida dizia resumos "por 90 dias". No repositório o resumo fica permanente; o texto novo diz isso.
- ✅ A 2ª ida pede exatamente "marcas": {"arquivo", "ficha"}. O CSV tem de ir descompactado (com .gz o programa para).
- ✅ 89.635.728 bytes, abaixo do limite de 100 MB do GitHub (acima de 50 MB há aviso). No git soma cerca de 7 MB.
- ⚠ A 2ª ida refaz o cadastro e para se o SHA-256 não for 25a7e871…
- ⚠ O FONTES §10 traz a346e2d7… e a ficha traz 58c9e408… para o conjunto das listas: as fórmulas são outras. Precisa de nota.
- ⚠ Não confirmado: que listas/v2.0 tem os mesmos 682 arquivos do download (a contagem bate, 551 + 131). Conferir pelo manifesto antes do commit.
- ⚠ CONTINUAR_AQUI l.6 ainda diz "Nada rodou com dado real": nota datada, sem apagar.
- ⚠ A célula do repositório segue apontando para listas/: só anotar; corrigir pede outro "pode".

## Conferência das fontes
- ✅ HEAD f8b87ff1 (nº 426); origin/validacoes-2 em 9ac656e3, que só muda PAINEL_FILA.md e RESUMO_RESULTADOS.md (git)
- ✅ Run 51639503012: success, 18:00:18 a 18:57:55 UTC, no commit c9ca80df; artefato até 24/03/2027 (gh api)
- ✅ 1ª ida parou em "cadastro", uma parada só, terminou_onde_devia: true (RESUMO_RODADA.json)
- ✅ Cadastro: SHA-256 25a7e871…, 15.138 estações; igual no arquivo, no resumo e na ficha
- ✅ Marcas descompactadas: 89.635.728 bytes, 2.840.028 linhas mais o cabeçalho, SHA-256 a2c27ffd…, igual ao da ficha
- ✅ Ficha: 664 bytes, listas 58c9e408…, 682 arquivos, 0 ilegíveis, 0 meses sem lista, 540 meses
- ✅ Regra da ficha igual a MC._regra(regras_da_rodada()) (rodado)
- ✅ Célula v2: contra a do repositório, só mudam COMMIT e LISTAS (diff)
- ✅ Código de hoje: SHA-256 c25ca4d0…; no PEDIDO.json ainda está o da 1ª ida, 5ac5f950…
- ✅ LP-N: pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md, l.1598-1607; confirmada no nº 417, registro/SAB_V2_DECISOES.md, l.21
- ✅ Três idas: mesmo protocolo, l.1863-1870; resumos por 90 dias, l.1869
- ✅ Campos das marcas: pesquisa/sab_v2/rodada_fase1_d39.py, l.120-124 e l.228-230
- ✅ Data final 31/12/2025: pesquisa/sab_v2/programa_fase1_d39.py, l.117
- ✅ FONTES §10: pesquisa/resultados_d39/FONTES.md, l.268; download, 682 listas e a346e2d7…, l.281; contagem 551 + 131, l.283
- ✅ Fórmula do a346e2d7…: pesquisa/colab/celula_chirps_vz1.py, l.354; a do 58c9e408… está em sha_das_listas, pesquisa/sab_v2/marcas_chirps_d39.py
- ✅ Lista única: registro/CONTINUAR_AQUI.md, l.27 (linha 3), l.28 (linha 4), l.29 (linha 5); "Nada rodou com dado real", l.6
- ✅ Testes sintéticos: teste_marcas_chirps_d39.py 23 ok, 0 falhas; teste_celula_marcas_vz1.py TUDO CERTO
- ⚠ Não conferidos pelo revisor: a cópia da ficha no Drive, a hora da célula (~19:35 UTC) e o conteúdo de listas/v2.0
- ⚠ Os limites de 50 MB e 100 MB do GitHub são conhecimento geral, não lidos agora. O maior arquivo do repositório hoje tem 82 MB
