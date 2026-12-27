# RASCUNHO: tempo e memória da grade diária da rodada final (nº 518 a 520 do rascunho)

Medido em 27/12/2026 com valores inventados, no tamanho real: 71.000 pixels, 31 dias, 9.473 estações de precipitação e 1.036 de cada uma das outras (4.797 a 6.722 e 512 a 762 com valor no mês). 3 meses ao mesmo tempo, numa máquina de 4 processadores e 16 GB. Sem a leitura do Earth Engine.

| Caso | Tempo por mês | Pico da máquina | Arquivo do mês |
|---|---|---|---|
| Mais simples: o método de referência nas seis variáveis | 0,4 a 0,5 min | 5,9 GB | 60 MB |
| Mais pesado: anomalia com krigagem nas seis e o satélite na precipitação | 4,2 a 5,2 min | 8,1 GB | 61 MB |

- Os 780 meses, no caso mais pesado: perto de 23 h de máquina (780 × 5,2 ÷ 3), fora a preparação de cada trabalho.
- Conta por trabalho do GitHub: limite de 325 min, menos 129 a 211 min da leitura e do controle de qualidade e perto de 25 min do banco. Sobram perto de 90 min. Com uma máquina 1,5 vez mais lenta (7,8 min por mês), cabem perto de 34 meses; com a leitura do Earth Engine, que não foi medida, menos.
- **Sugestão para o PEDIDO_FINAL.json: 40 blocos**, de 19 ou 20 meses (perto de 52 min no caso mais pesado e na máquina lenta), com folga para a leitura do Earth Engine. O máximo do código é 60.
- Não medido: a leitura do Earth Engine por mês, o tempo com dado real e o fecho com os 780 meses.
