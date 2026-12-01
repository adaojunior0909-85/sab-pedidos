# D28: degraus no tempo criados pelas correções (virada do mês, 2025 → 2026, observado → previsão)

Fixado em 01/12/2026, a pedido e com a autorização do responsável ("não adianta de um mês para o outro aumentar valores
drasticamente"), **antes de calcular qualquer número**. Complementa o D26 (degraus no espaço) e o D10 (troca de fonte
no histórico).

## A. Virada do mês (fatores por mês da precipitação, V1.8 C3)
- Salto = |ln(fator do mês seguinte ÷ fator do mês)|, por região, nas 12 viradas.
- **Degrau artificial:** salto > 0,05 (5%). Justificativa, fixada antes: a média climatológica suavizada muda cerca de
  1% por dia ao longo do ano; 5% num único dia é 5 vezes isso.
- **Remédio candidato, fator diário interpolado:** o fator do mês vale no dia 15; entre dois dias 15, linear (cíclico de
  dezembro para janeiro). **Adotado se:**
  - (a) a maior mudança de um dia para o outro ficar ≤ 2% em todas as regiões;
  - (b) a média do fator em cada mês e região mudar no máximo 1% (para não desfazer a calibração contra as estações).

## B. Virada 2025 → 2026 e passagem do observado para a previsão
- Média regional diária do SAB (precipitação, radiação solar, velocidade do vento a 2 m, temperaturas máxima e mínima
  do ar) nos 15 dias antes e nos 15 dias depois da virada, como anomalia contra a média de 1991–2020 dos mesmos dias.
- Variação natural: a mesma diferença (15 dias depois − 15 dias antes, em anomalia) em 1º de janeiro de 1991 a 2025.
- **Degrau:** |diferença| > 2 desvios-padrão da variação natural. Medido com o SAB atual e com a V1.8 aplicada (fatores
  da região e do mês).
- **Leitura:** se a V1.8 reduzir o degrau de 1º/1/2026, ela está na direção certa; se criar um degrau que não havia, vai
  ao responsável.
- A passagem do observado para a previsão (último dia ERA5 → primeiro dia GFS) é medida do mesmo jeito, contra a
  variação natural de blocos de 15 dias em datas quaisquer de 1991–2020.

## Saída
`pesquisa/resultados_d28/TEMPO.md`, escrita sozinha pela fila (`so=d28_tempo`).

## Emenda 1 (01/12/2026, depois da parte A, que só usa as tabelas de fatores, antes de qualquer dado da parte B)
A interpolação linear tira os saltos, mas muda a média do mês em até 6,2% no Centro-Oeste (falha a condição b).
Segundo candidato, com as mesmas condições (a) e (b): **interpolação que preserva a média do mês**. É a linear com os
valores do dia 15 ajustados repetidamente (valor += fator do mês − média do mês interpolada, 200 vezes), até a média
de cada mês bater com o fator do mês. Se os dois passarem, fica o que preserva a média.
