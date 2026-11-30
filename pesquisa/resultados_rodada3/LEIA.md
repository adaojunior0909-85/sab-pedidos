# Rodada 3 da previsão estendida (16 variáveis novas): como ler (30/11/2026)

Protocolo: `pesquisa/PROTOCOLO.md`, seção "Rodada 3", escrito antes de extrair os dados. Mesmos métodos e mesma regra de
aprovação da temperatura (rodada 2). O código alterado reproduz a rodada 2 sem nenhuma diferença (252 células, 4.620 métricas).

**Células aprovadas (5 regiões × 4 estações × 3 alvos = 60 por variável)**: vento 60; temperatura do solo 45; temperatura
da folha 45; umidade do solo 0–100 cm 40; VPD 38; umidade relativa 36; amplitude térmica 36; déficit hídrico 25;
transpiração 23; ET real 22; escoamento subsuperficial 21; umidade do solo 0–5 cm 20; ETo 19; radiação 9; escoamento
superficial 7; chuva efetiva 6. Detalhe em `RESULTADOS.md` e `metodo_escolhido_por_celula.csv`.

**Ressalvas (as do protocolo, escritas antes):**
- **Vento (60 de 60, MSESS mediano 0,57): suspeito.** O vento do BR-DWGD vem de poucas estações; mudanças da rede criam
  variações lentas que a persistência e a regressão "preveem". Provável previsibilidade do produto, não da atmosfera. Entra no
  piloto pela regra, mas só vale se o piloto (previsões guardadas e conferidas depois) confirmar; conferir também contra o
  vento do ERA5-Land (teste novo, com protocolo próprio).
- **Solo, folha, ET real, transpiração e escoamento** vêm do ERA5-Land (modelo): acerto = previsibilidade do modelo. A
  umidade do solo 0–100 cm tem memória longa, e o acerto alto é esperado.
- **Chuva efetiva, escoamento superficial e radiação** quase sem sinal, como a chuva (rodada 1/2).
- O teste 2011–2025 foi visto agora pela primeira vez para estas variáveis; a prova definitiva é o piloto para frente.
