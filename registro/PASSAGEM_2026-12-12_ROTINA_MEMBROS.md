# Passagem 12/12/2026 (17h): rotina dos membros do GEFS e do ECMWF (D42 §8 e §10 4d)

**Situação:** rascunho pronto, testado e revisado, **guardado só no ramo `rascunho-rotina-membros-v2` (commit `3ad72a0`)**. Nada foi ligado, nada foi para a `main`, nenhum PR. **Espera o "pode gravar" do responsável.** As 90 emissões do 4c só começam a contar quando a rotina estiver ligada (D42 §7).

**Onde está (no ramo):** `rotinas/previsao/membros_v2.py` (script) e `registro/rascunhos_2026-12-12/membros_v2/` (`rotina_membros_v2.yml`, `LEIA_ME.md` com tudo, saída do teste sintético).

**Resumo:** guarda todo dia a rodada 00Z do GEFS (31 membros, 0,5°, 16 dias, AWS `noaa-gefs-pds`) e do ECMWF IFS ENS (50 + controle do `oper`, 0,25°, 15 dias, AWS `ecmwf-forecasts`, CC BY 4.0; AIFS fora), em janelas de 6 h, nas 4 células em volta das telemétricas da ANA (precipitação) e das automáticas do INMET (todas as variáveis); release `membros-v2-AAAA-MM` no `sab-previsoes` (`PREVISOES_TOKEN`). Teste sintético ok; teste real pequeno (11/12, 3 membros, 24 h) ok nos dois modelos; revisão Opus com 1 ❌ (memória) corrigido. Volume medido: ~103 MB por dia, ~3,1 GB por mês, ~37 GB por ano.

**Escolhas abertas antes de ligar** (o que não for guardado agora se perde): (1) janela de 6 h não serve ao dia 10–10 UTC (pendente); (2) ficam fora as convencionais do INMET, os pluviômetros da ANA, o CEMADEN e os METAR.

**Para continuar, copie uma das opções:**
```
Pode gravar a rotina dos membros como está: membros_v2.py do ramo rascunho-rotina-membros-v2 no validacoes-2 e PR para a main com o rotina_membros_v2.yml (antes, revisão rápida do Opus e conferência da fila). Nenhuma conversa do Claude Code está mexendo no SAB agora.
```
```
Pode ampliar o rascunho antes de gravar: precipitação de 3 h onde existe e os pontos das convencionais do INMET, dos pluviômetros da ANA, do CEMADEN e dos METAR, com a nova estimativa de volume. Sem gravar.
```
