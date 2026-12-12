# Painel de controle das rotinas automáticas do SAB

Atualizado em 12/12/2026 07:07 (Brasília). Cada rotina roda sozinha no GitHub Actions deste repositório e escreve aqui o último resultado. ✅ tudo certo · 👀 conferir os números · ⚠️ atenção · ❌ falhou · ⏳ ainda não rodou.

| Rotina | Quando roda | Última execução | Situação | Resumo |
|---|---|---|---|---|
| Conferência da gravação (o motor gravou?) | toda segunda-feira, 14h29 | 08/12/2026 02:44 | ❌ | dias de 2026 com outra versão do algoritmo: ['V1.8'] |
| RONI do mês (02_auditoria_roni_cpc.py) | todo dia 11, 10h23 | 12/12/2026 04:06 | ✅ | asset RONI_CPC_v6 regravado e conferido (922 estações) |
| K26, rodada 1 (2026 inteiro, só leitura) | todo dia 15, 15h41 | 26/11/2026 20:02 | 👀 | 345 dias de 2026 (até 2026-12-11); itens: A1 OK, B ATENCAO, C FALHA, G FALHA, H OK |
| Acerto da previsão GFS (1 a 15 dias) | todo dia, 16h13 | 12/12/2026 07:07 | 👀 | fotografia de 2026-12-12: 23 dias GFS (2026-12-04 a 2026-12-26) e a persistência (2026-12-03) |
| Conferência final (validações, escoamento e K26 de 1961 até a previsão) | de 2 em 2 horas, 10h17 a 20h17, até a fila acabar (depois desliga sozinha) | 12/12/2026 03:32 | 👀 | 17 de 17 tarefas prontas; TERMINOU: leia o CONFERENCIA_FINAL.md |
| Piloto da previsão estendida (Tmin e Tmax) | dias 3 e 17, 08h17 | 04/12/2026 05:34 | ✅ | 2 emissão(ões); a última em 2026-12-01 |

## Detalhes da última execução de cada rotina

### Conferência da gravação (o motor gravou?)

❌ 08/12/2026 02:44 (Brasília)

- dias de 2026 com outra versão do algoritmo: ['V1.8']
- 356 dias de 2026 (334 ERA5 até 2026-11-30, 22 GFS até 2026-12-22); dia 2026-12-08 gravado há 18 h; versões {'V1.7': 29, 'V1.8': 327}; histórico intocado
- **O que fazer:** Abra o Actions do sab-motor: a rodada da noite deu erro? Me mande o log.

### RONI do mês (02_auditoria_roni_cpc.py)

✅ 12/12/2026 04:06 (Brasília)

- asset RONI_CPC_v6 regravado e conferido (922 estações)
- ONI réplica × oficial (base exata): viés +0.01 °C, maior diferença 0.46, mesma fase em 94%
- ONI: página v6 (922 trimestres) × arquivo de 2 casas: iguais dentro do arredondamento
- ONI × RONI: mesma fase em 83% de 922 trimestres; 56 trecho(s) com fase diferente
- Resultados: `rotinas/resultados/roni/2026-12-12`

### K26, rodada 1 (2026 inteiro, só leitura)

👀 26/11/2026 20:02 (Brasília)

- 345 dias de 2026 (até 2026-12-11); itens: A1 OK, B ATENCAO, C FALHA, G FALHA, H OK
- Rs = 0 (pixels entregues, pixel-dias pesados pela máscara): 296 (antes 1150)
- Rs abaixo de 3% de Ra: 280 (antes 827) · Rs acima do céu claro: 25 (antes 19)
- ETo gravada diferente da recalculada (G): 40 (antes 693)
- escoamento > chuva: 116731 (antes 116517) · escoamento > 200 mm: 3823 (antes 3823)
- C e G com FALHA são esperados (escoamento x chuva; Rs = 0 do litoral, que a leitura deixa vazio): o que importa é a tendência dos números entre uma execução e outra
- Resultados: `rotinas/resultados/k26_rodada1/2026-11-26`

### Acerto da previsão GFS (1 a 15 dias)

👀 12/12/2026 07:07 (Brasília)

- fotografia de 2026-12-12: 23 dias GFS (2026-12-04 a 2026-12-26) e a persistência (2026-12-03)
- 17 dia(s) previsto(s) conferido(s) nesta execução
- Tmax (°C), prazo 1 d: MAE 1.33, ganho sobre a persistência +41%
- Tmax (°C), prazo 5 d: MAE 1.47, ganho sobre a persistência +36%
- Chuva (mm), prazo 1 d: MAE 4.25, ganho sobre a persistência +30%
- Chuva (mm), prazo 5 d: MAE 4.99, ganho sobre a persistência +27%
- tabelas completas em rotinas/resultados/previsao/ACERTO.md
- Resultados: `rotinas/resultados/previsao/`

### Conferência final (validações, escoamento e K26 de 1961 até a previsão)

👀 12/12/2026 03:32 (Brasília)

- 17 de 17 tarefas prontas; TERMINOU: leia o CONFERENCIA_FINAL.md
- Resultados: `rotinas/conferencia/CONFERENCIA_FINAL.md`

### Piloto da previsão estendida (Tmin e Tmax)

✅ 04/12/2026 05:34 (Brasília)

- 2 emissão(ões); a última em 2026-12-01
- conferência: ainda nenhuma (os períodos previstos ainda não terminaram ou o ERA5 não chegou)
- Resultados: `pesquisa/piloto/`

---

Se uma rotina falhar, o GitHub também manda um e-mail para quem juntou este arquivo na main. Para rodar uma rotina fora de hora: aba **Actions** → escolha a rotina na esquerda → **Run workflow**.
