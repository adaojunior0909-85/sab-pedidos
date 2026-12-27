## Nota datada de 27/12/2026 (nº 519): o que é "mês copiado" e as três listas do item (6) da nota do nº 496
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), com a recomendação do decisor-sab. A nota do nº 498 mandava definir "mês copiado" antes de o quadro final rodar. Só aviso e lista: nada sai da grade e nenhuma conta do quadro muda.

**Regra 5:** nenhum erro da validação cruzada existe, e nenhuma lista foi feita com dado real.

1. **Mês copiado:** duas séries da mesma variável, de estações diferentes, a qualquer distância, num mês civil de 1961 a 2025, com 80% ou mais dos dias em comum (23 de 28; 24 de 29 ou 30; 25 de 31) e 99% ou mais deles idênticos (num mês, todos), nas tolerâncias das duplicatas. Dia com dado como nas cópias; datas e valores da leitura, antes do deslocamento.
2. **Precipitação:** 5 dias ou mais em comum em que uma das duas passa de 0,5 mm. Com 1 a 4, o mês idêntico só é contado à parte; sem nenhum, não é cópia. **Outras variáveis:** 5 valores diferentes ou mais, contados na primeira estação do par, nos dias em comum, para não contar sensor parado. ⚠ Os mínimos de 5 dias e de 5 valores são proposta, sem fonte no projeto.
3. **Quem entra:** os pares em que as duas séries ficaram na grade ou na rede guardada. Fica fora o que a regra das cópias já tirou. O vento é comparado a 2 m. ⚠ Na radiação solar, a tolerância é metade do maior dos menores intervalos das duas séries, e a estimada pela insolação não entra.
4. **Cada linha traz:** as duas estações, a distância (até 1 km, de 1 a 10 km, mais de 10 km), os dias em comum, os dias com precipitação e se uma das duas é da rede guardada. Este último caso é destacado a ele, porque a estação guardada deixaria de ser independente naquele mês.
5. **Coordenadas em graus inteiros:** as da etapa das cópias que têm série na grade ou na rede guardada.
6. **Postos da AI-1 a mais de 10 km:** posto, convencional, distância, dias que ficam e o que houve (fica; saiu a série ou anos pela regra das cópias; saiu por outro motivo).
7. **O que sai (nº 489):** as três listas têm código de estação e só saem cifradas (LISTA_MESES_COPIADOS.csv, LISTA_GRAUS_INTEIROS.csv e LISTA_POSTOS_AI1_LONGE.csv). No QUADRO_AVISOS vão só contagens.
8. **Código:** `listas_copias_d39.py` (novo) e a chamada no `quadro_d39.py`, com `teste_listas_copias_d39.py` e `teste_quadro_d39.py`. Nenhum módulo da conta muda. ⚠ Tempo e memória só medidos com dados inventados (9.000 estações, 1 ano, 2 processos: 4 s e 201 MB).

Nada aqui é o "pode gravar" do V2.
