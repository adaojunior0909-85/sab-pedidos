# Protocolo D16: o vento "previsível demais" na previsão estendida (artefato da rede de estações?)

Fixado em 30/11/2026, **antes** de rodar. Só leitura.

## Por quê
Na rodada 3 o vento teve 60 de 60 combinações aprovadas (MSESS mediano 0,57), mais que a temperatura. Hipótese: o vento
do BR-DWGD vem de poucas estações e as mudanças da rede criam variações lentas que um método de tendência "prevê".

## Teste
Refazer o hindcast da rodada 3 só para o vento, com os **mesmos métodos, pontos, alvos e regra**, trocando o alvo:
(a) vento do SAB (como foi); (b) **vento do ERA5-Land** no mesmo ponto (independente da rede de estações); (c) vento do
SAB **sem tendência** (removida a regressão linear de 1981–2010 em cada ponto).

## Regra de decisão
- Se em (b) **e** (c) o número de combinações aprovadas cair para no máximo **metade** de (a): é artefato → o vento sai
  do piloto da previsão estendida e o D10 procura os degraus do vento no histórico.
- Se em (b) ficar com pelo menos 80% das aprovadas de (a): o sinal é real → o vento fica no piloto.
- Entre os dois: o vento fica no piloto com aviso, e a conferência para frente decide.
