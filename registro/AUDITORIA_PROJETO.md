# Auditoria das ações feitas pelo projeto "SAB" (Claude, outra conta)

Pedido do responsável (02/12/2026, 12h19, Brasília): toda alteração feita por esta conversa deixa aqui uma anotação,
para a auditoria pela conta principal do Claude. Uma linha por ação, a mais recente em cima. Horários de Brasília.
Leituras não alteram nada e não entram aqui, exceto quando geram um achado que precisa de conferência.

| Data e hora | Ação | Onde | Autorização do responsável | Como conferir |
|---|---|---|---|---|
| 02/12 ~14h35 BRT | Testes da E0 passaram (bbd38b2), mas com 2 lacunas; corrigidas: (1) degrau 2025 → 2026 não lia as bandas do SAB_V1 (`SAB_2025_12_17_pr_mm`) → `banda_data` aceita esse nome, cache novo `sab_v1_dez2025_v2`, extração sem banda lida não grava cache vazio; (2) SMAP L3 com 0 pontos (passa a cada 2–3 dias e o mínimo era 25 dias/mês) → mínimo de 8 dias/mês só para o SMAP | `pesquisa/cascata/testes.py` | "vamos continuar com as correções" | teste sintético ok (asserts novos de `banda_data`); E0.md refeito |
| 02/12 ~14h35 BRT | Testes da E0 refeitos com as duas correções | `rotinas/conferencia/fila_estado_cascata_e0_testes.json` (pendente, 0) + disparo `so=cascata_e0_testes` | idem | `pesquisa/resultados_cascata/E0.md` (seções Degraus e SMAP) |
| 02/12 ~13h35 BRT | ANDAMENTO atualizado com o inventário (c44fe84, feito por outra conversa) e o estado de 02/12 | `registro/ANDAMENTO.md` | pedido no chat do projeto (regra do CLAUDE.md: ANDAMENTO a cada gravação) | ler o parágrafo "02/12" no topo |
| 02/12 ~13h45 BRT | Correção dos testes da cascata: id da bacia comparado como inteiro (o geojson tem texto), cache `bacias.csv` vazio é apagado e refeito, erro claro se nada casar; download de artefatos tenta 4× (HTTP 503) e pula o artefato | `pesquisa/cascata/testes.py` (`bacias_mensal`, `baixar_artefato`, `restaurar`), commit 58d3776 | "Anote tudo o que falta e vamos continuar com as correções" | teste sintético `testes.sintetico()` ok; LOG de `cascata_e0_testes` |
| 02/12 ~13h45 BRT | Mesmo download com 4 tentativas no D10 etapa 2 (a 1ª tentativa caiu em HTTP 503) | `pesquisa/d10/d10_etapa2.py`, commit 58d3776 | idem | `D10_SINTETICO=1` ok; LOG de `d10_etapa2` |
| 02/12 ~13h45 BRT | Testes da E0 liberados numa cadeia própria (a cadeia longa está no meio da E1 e regravaria o estado antigo) | `rotinas/conferencia/fila_estado_cascata_e0_testes.json` (pendente, 0) + disparo `so=cascata_e0_testes` | idem | run no Actions; `pesquisa/resultados_cascata/E0.md` |
| 02/12 ~13h45 BRT | Lista única do que falta (19 itens: GitHub, esperando dado, decisões, fora do repositório) | `registro/CONTINUAR_AQUI.md` (topo), commit 58d3776 | idem | ler a seção "LISTA ÚNICA" |
| 02/12 13:05 | Registro do que estava fora do repositório: inventário novo, 5 notebooks do Colab copiados do Drive (Cancelamento, 7-Auditoria valores, NOAA RONI, K16 v3, K16 v7.1; sem credencial nem dado pessoal) e teste offline da K25 (32 conferências, passou) | `registro/INVENTARIO_FORA_DO_REPOSITORIO.md`, `registro/drive_colab_2026-12-02/`, `entrega/extras/teste_k25.py`, `registro/CONTINUAR_AQUI.md` (validacoes-2) | "Então já adicione no repositório para não se perder e atualize tudo" (13h01) | Este commit ("Registro: inventário do que estava fora…"); SHA-256 dos notebooks no inventário; `python3 -I entrega/extras/teste_k25.py` |
| 02/12 12:20 | Criado este arquivo de auditoria | `registro/AUDITORIA_PROJETO.md` (validacoes-2) | Pedido às 12h19 ("deixa uma anotação no GitHub para que seja feita uma auditoria") | Este commit |
| 02/12 12:00 | Disparo da cadeia da cascata: `so=cascata_e0_asset,…,cascata_e5_testes` (a E0 já pronta é pulada; começou por `cascata_e0_testes`) | GitHub Actions, `rotina_conferencia.yml`, execução 46909302396 | Cartão de decisão às 11h59: "Cancelar a rodada e disparar" | Commit 75be52e ("começou cascata_e0_testes"); `registro/PAINEL_FILA.md` |
| 02/12 11:59 | Cancelada a execução 46875420945 (E2 com o código antigo: 0 de 350 dias desde 01/12 17h58, exportações falhando por data inválida) | GitHub Actions, `rotina_conferencia.yml` | Cartão de decisão às 11h59: "Cancelar a rodada e disparar" | Aba Actions, execução 46875420945 "cancelled"; o estado da cadeia não foi regravado por ela |
| 02/12 11:58 | Commit ba40953 no validacoes-2: correção do id do dia na cascata | `pesquisa/cascata/sim.py`, `pesquisa/cascata/testes.py`, `fila_estado_cascata_e0_asset_…_cascata_e5_testes.json`, `registro/CONTINUAR_AQUI.md` | "pode" às 11h44 (procurar a causa e corrigir) e cartão às 11h47: "Corrigir, refazer E1 e seguir" | `git show ba40953`; testes sintéticos de `sim.py` e `testes.py` (`CASCATA_SINTETICO=1`) |

## Detalhe do commit ba40953

- **Causa:** o id dos dias no `SAB_SIM` é `26_01_01` (fim de `SAB_2026_01_01`), mas o código esperava `20260101`.
  - Testes da E0 e da E1: o leitor de bandas só aceitava 8 dígitos seguidos, não leu nenhum valor do SAB e quebrou com
    `KeyError 's'` (3 tentativas cada, até 02/12 02h55).
  - E2: a data virava `26_0-1_-01` e todas as exportações falhavam no Earth Engine.
  - **E1 antiga sem a correção:** o fator da precipitação de cada dia não era achado e ficava 1,0. Os 350 dias da E1
    eram cópia da E0.
- **Correção:** `ymd()` em `sim.py` (id → AAAAMMDD), `banda_data()` e checagem de bandas em `testes.py`, cache novo
  `grandes/cascata/v2`, testes sintéticos que pegam o erro.
- **Earth Engine (só no SAB_SIM, nunca no SAB_V1):** a partir da E1, imagens sem a propriedade `ids = v2` são apagadas
  (`apagar_antigos`) e refeitas. Isso apaga os 350 dias antigos da E1 quando a `cascata_e1_asset` rodar. A E0 não é
  tocada.
- **Estado da fila:** `cascata_e0_testes`, `cascata_e1_asset`, `cascata_e1_testes` e `cascata_e2_asset` gravados como
  `{"situacao": "pendente", "tentativas": 0}` no arquivo da cadeia longa.

## Achados de leitura que pedem conferência

- 02/12 12:15: o D27 (`pesquisa/resultados_d27/CASCATA.md`) rodou em 01/12 às 03h48, antes da correção do pareamento
  (06h30). Os valores (ex.: radiação solar |viés| 174,9%) parecem ter o mesmo defeito do D25 antigo. Não usar antes de
  conferir. Confirmado: o D27 usa `d25_integrado.metricas`, que só passou a parear os dias às 06h30 (o LOG do D27 mostra o
  commit b18ea34, anterior). Refeito com autorização às 12h36 (acima).

- 02/12 12:25: a `resolucao` estava presa num ciclo desde 25/11. O pedido único a 1 km (Brasil, 5 regiões e 27
  estados) estourava o tempo do Earth Engine em todo mês do MODIS Terra (169 meses pulados, 2003-09 a 2009-09), e o ano
  sem nenhuma linha não era gravado, então cada rodada recomeçava em 2003. Corrigido no commit de 12h28 (acima). A
  correção não foi testada no Earth Engine antes do disparo (só o teste sintético da média ponderada).

- 02/12 12:50: a etapa 2 do D10 cobre só as 8 variáveis medidas nas estações e as famílias S1, S2, F2 e F5. Ficam para
  depois as 11 variáveis sem estação, os pluviômetros da ANA (S3) e as famílias F1, F3, F4, F6 e F7.

## Fora do GitHub (para registro)

- Relatório de todos os resultados (só leitura), num documento do Claude: "SAB: todos os resultados (02/12/2026)".
- Patches guardados nos arquivos do projeto: `cascata/correcao_ids_cascata.patch` e `cascata/correcao_resolucao.patch`.
- Tarefa agendada desta conversa: conferir os testes da E0 às 14h35 de 02/12 (só leitura).
