# Painel de controle das rotinas automáticas do SAB

Atualizado em 25/12/2026 20:26 (Brasília). Cada rotina roda sozinha no GitHub Actions deste repositório e escreve aqui o último resultado. ✅ tudo certo · 👀 conferir os números · ⚠️ atenção · ❌ falhou · ⏳ ainda não rodou.

| Rotina | Quando roda | Última execução | Situação | Resumo |
|---|---|---|---|---|
| Conferência da gravação (o motor gravou?) | toda segunda-feira, 14h29 | 21/12/2026 20:44 | ✅ | 365 dias de 2026 (346 ERA5 até 2026-12-12, 19 GFS até 2026-12-31); dia 2026-12-21 gravado há 19 h; versões {'V1.7': 7, 'V1.9': 358}; histórico intocado |
| RONI do mês (02_auditoria_roni_cpc.py) | todo dia 11, 10h23 | 12/12/2026 04:06 | ✅ | asset RONI_CPC_v6 regravado e conferido (922 estações) |
| K26, rodada 1 (2026 inteiro, só leitura) | todo dia 15, 15h41 | 16/12/2026 06:45 | ⚠️ | 364 dias de 2026 (até 2026-12-30); itens: A1 OK, B OK, C FALHA, G FALHA, H ATENCAO |
| Acerto da previsão GFS (1 a 15 dias) | todo dia, 16h13 | 25/12/2026 20:26 | 👀 | fotografia de 2026-12-25: 15 dias GFS (2026-12-17 a 2026-12-31) e a persistência (2026-12-16) |
| Conferência final (validações, escoamento e K26 de 1961 até a previsão) | de 2 em 2 horas, 10h17 a 20h17, até a fila acabar (depois desliga sozinha) | 16/12/2026 18:49 | 👀 | 17 de 17 tarefas prontas; TERMINOU: leia o CONFERENCIA_FINAL.md |
| Piloto da previsão estendida (Tmin e Tmax) | dias 3 e 17, 08h17 | 17/12/2026 15:26 | ✅ | 3 emissão(ões); a última em 2026-12-16 |

## Detalhes da última execução de cada rotina

### Conferência da gravação (o motor gravou?)

✅ 21/12/2026 20:44 (Brasília)

- 365 dias de 2026 (346 ERA5 até 2026-12-12, 19 GFS até 2026-12-31); dia 2026-12-21 gravado há 19 h; versões {'V1.7': 7, 'V1.9': 358}; histórico intocado

### RONI do mês (02_auditoria_roni_cpc.py)

✅ 12/12/2026 04:06 (Brasília)

- asset RONI_CPC_v6 regravado e conferido (922 estações)
- ONI réplica × oficial (base exata): viés +0.01 °C, maior diferença 0.46, mesma fase em 94%
- ONI: página v6 (922 trimestres) × arquivo de 2 casas: iguais dentro do arredondamento
- ONI × RONI: mesma fase em 83% de 922 trimestres; 56 trecho(s) com fase diferente
- Resultados: `rotinas/resultados/roni/2026-12-12`

### K26, rodada 1 (2026 inteiro, só leitura)

⚠️ 16/12/2026 06:45 (Brasília)

- 364 dias de 2026 (até 2026-12-30); itens: A1 OK, B OK, C FALHA, G FALHA, H ATENCAO
- Rs = 0 (pixels entregues, pixel-dias pesados pela máscara): 0 (antes 296)
- Rs abaixo de 3% de Ra: 32 (antes 280) · Rs acima do céu claro: 25 (antes 25)
- ETo gravada diferente da recalculada (G): 0 (antes 40)
- escoamento > chuva: 0 (antes 116731) · escoamento > 200 mm: 214 (antes 3823)
- C e G com FALHA são esperados (escoamento x chuva; Rs = 0 do litoral, que a leitura deixa vazio): o que importa é a tendência dos números entre uma execução e outra
- Resultados: `rotinas/resultados/k26_rodada1/2026-12-16`
- **O que fazer:** Compare com a execução anterior (colunas da tabela); me mande a pasta do resultado.

### Acerto da previsão GFS (1 a 15 dias)

👀 25/12/2026 20:26 (Brasília)

- fotografia de 2026-12-25: 15 dias GFS (2026-12-17 a 2026-12-31) e a persistência (2026-12-16)
- 22 dia(s) previsto(s) conferido(s) nesta execução
- Tmax (°C), prazo 1 d: MAE 1.33, ganho sobre a persistência +38%
- Tmax (°C), prazo 5 d: MAE 1.57, ganho sobre a persistência +29%
- Chuva (mm), prazo 1 d: MAE 4.71, ganho sobre a persistência +21%
- Chuva (mm), prazo 5 d: MAE 5.39, ganho sobre a persistência +10%
- tabelas completas em rotinas/resultados/previsao/ACERTO.md
- Resultados: `rotinas/resultados/previsao/`

### Conferência final (validações, escoamento e K26 de 1961 até a previsão)

👀 16/12/2026 18:49 (Brasília)

- 17 de 17 tarefas prontas; TERMINOU: leia o CONFERENCIA_FINAL.md
- Resultados: `rotinas/conferencia/CONFERENCIA_FINAL.md`

### Piloto da previsão estendida (Tmin e Tmax)

✅ 17/12/2026 15:26 (Brasília)

- 3 emissão(ões); a última em 2026-12-16
- conferência: ainda nenhuma (os períodos previstos ainda não terminaram ou o ERA5 não chegou)
- Resultados: `pesquisa/piloto/`

---

Se uma rotina falhar, o GitHub também manda um e-mail para quem juntou este arquivo na main. Para rodar uma rotina fora de hora: aba **Actions** → escolha a rotina na esquerda → **Run workflow**.
