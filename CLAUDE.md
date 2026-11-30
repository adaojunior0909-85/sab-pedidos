# SAB (Sistema Agrometeorológico Brasileiro): instruções para qualquer conversa do Claude

Este arquivo é lido sozinho pelo Claude Code ao abrir o repositório. **Leia-o inteiro antes de agir.** Depois leia,
nesta ordem (branch `validacoes-2`): `registro/ANDAMENTO.md` (o que está feito, rodando, esperando),
`registro/CONTINUAR_AQUI.md` (seções do topo = o mais recente), `registro/ESTATISTICAS.md`, `registro/LINKS.md`,
`pesquisa/PLANO_SAB_V2.md`.

## Quem e o quê
- Responsável: Adão Alves Rodrigues Junior (UTFPR Pato Branco). Fala **só português**; quer passo a passo clique a
  clique quando tiver de agir; lê no celular (respostas curtas e diretas). Está com pouco limite de uso: economize.
- O SAB é uma grade diária de 0,1° do Brasil no Google Earth Engine (projeto `clima-492922`, asset `SAB_V1`):
  BR-DWGD 1961–2025, ERA5-Land calibrado em 2026 (motor V1.7), previsão GFS de 15 dias. Pedidos de dados por e-mail
  (Apps Script + GitHub Actions), painel no Earth Engine.
- Repositórios: `adaojunior0909-85/sab-pedidos` (este) e `adaojunior0909-85/sab-motor` (o motor diário).
  Branches de trabalho: `validacoes-2` (pesquisa, protocolos, fila, registro, página de pedido) e
  `claude/vigilant-newton-7vpy3m` (código que vai para a `main` por PR).

## Regras (não negociáveis)
1. **Nunca** pôr credencial em arquivo ou conversa (a do Earth Engine fica só no segredo `EE_CREDENCIAL` do GitHub).
2. **Nada na `main` sem o responsável:** abrir PR (`gh api -X POST repos/.../pulls`), ele junta.
3. **Earth Engine só leitura** nas validações. **Nunca gravar** no EE nem rodar o motor em modo gravar sem o
   "pode gravar" explícito. O histórico 1961–2025 do SAB_V1 nunca é regravado; correções vão para o SAB_V2 (paralelo).
4. Não contornar sites que bloqueiam acesso (ex.: INMET). Google Drive do responsável: só ler; alterar só se ele pedir.
5. **Toda regra de decisão é fixada antes de rodar** (protocolo + emendas datadas antes de olhar os dados). Teste
   sintético antes dos dados reais. Sempre o **período mais longo** disponível.
6. Nomes das variáveis sempre os do dicionário do SAB (precipitação, temperatura máxima/mínima do ar, umidade relativa
   do ar, velocidade do vento a 2 m, radiação solar, déficit de pressão de vapor, evapotranspiração de referência,
   evapotranspiração real, umidade volumétrica do solo...), nunca "chuva", "Tmax", "ET".
6b. Em qualquer número mostrado ao público ou ao responsável: **sempre o valor (mm, °C...) junto com a diferença
   (%, °C)**, nunca só a porcentagem (pedido do responsável, 30/11/2026).
7. GitHub: só `gh api` (REST). Disparar a fila:
   `gh api -X POST repos/adaojunior0909-85/sab-pedidos/actions/workflows/rotina_conferencia.yml/dispatches -f ref=validacoes-2 -f "inputs[so]=<tarefas separadas por vírgula>"`
8. Uma conversa por vez mexendo no repositório.

## Como a fila funciona (`rotinas/conferencia/fila.py`, workflow `rotina_conferencia.yml`)
- Cada tarefa tem `id`, `cmd`, `min`, `parcial` (código 3 = continua na próxima rodada), `depois_de`, `so_disparo`
  (dados grandes: só roda disparada pelo nome). Com `inputs[so]`, a cadeia se redispara sozinha até acabar.
- Estado: `rotinas/conferencia/fila_estado_<so>.json`; **a leitura junta todos os arquivos** (o da cadeia por último).
  Para rodar de novo uma tarefa "falhou" ou "ok": gravar `{"situacao": "pendente", "tentativas": 0}` **no arquivo da
  cadeia** que vai rodá-la (apagar a entrada não basta).
- Dados grandes ficam em `grandes/` e sobem como artefato `grandes-<run>`; a rodada seguinte junta todos os artefatos
  (`d17_pixels.restaurar`). O contêiner da conversa **não** consegue baixar artefatos: rode as análises na fila.
- LOG de cada tarefa: `rotinas/conferencia/logs/<id>.txt`; resultados em `pesquisa/resultados_*`.

## Dados do Drive do responsável (só leitura, pela pasta "SAB INMET", compartilhada por link)
- "BDMEP conv.zip" (626 estações convencionais do INMET, diário 1961–2026): id `1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA`,
  baixa com `curl -L "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`.
- ZIPs anuais das automáticas (2000–2026) e "BDMEP.zip" na mesma pasta (ids pelo conector do Drive).

## Protocolos (pesquisa/PROTOCOLO_D*.md) e situação em 30/11/2026, 16h
- **Decididos:** D5/D6 (V1.8 revista: precipitação por região, radiação N × 0,941, vento NE × 0,825, ETo refeita),
  D9/D9-B (escoamento superficial E3: nunca acima da precipitação), D11 (subsuperficial R2 + escada contínua no
  semiárido), D13 etapa A (umidade do solo: correção obrigatória), D15 (nível 2026 fica; previsão das temperaturas do
  solo e de superfície segue para a fase 2), D16 (vento fica no piloto com aviso; PR #17 juntado), D19 (RONI fica),
  D20 (janela do dia fica como hoje).
- **Rodando na fila:** `d17_postos,d17_analise,d21` (pluviômetros ANA 1961–2026; extremos e fusão),
  `d13_diario` → depois `so=d13_etapaB`, `d12_estaticos,d12_extrair` → quando houver 65 anos em
  `pesquisa/resultados_d12/mensal`: `so=d12_treino` e `so=d14_d22`, `d23_extrair,d23_analise` (diário e mensal × 626
  estações do INMET).
- **Pendentes (próximos passos, nesta ordem):**
  1. Prévia do novo visual da página de pedido: `entrega/base_07/automacao_email/apps_script/Formulario_modelo_previa.html`
     (mapa da capa com `pesquisa/dados/capa_mapa.csv`; gerar com `SAB_MODELO=Formulario_modelo_previa.html
     SAB_SAIDA=/tmp/previa.html python3 .../montar_pagina_pedido.py`), capturas no computador e no celular, ajustar até
     o responsável aprovar. Não mexer no `Formulario_modelo.html` antes da aprovação.
  2. D23 emenda 1 (antes de rodar): comparar também ERA5-Land, GLDAS 2.0/2.1, NASA POWER (se acessível), CHIRPS,
     IMERG e PERSIANN contra as mesmas estações, diário e mensal; seção "SAB × outras bases" no ESTATISTICAS.
  3. Ler e contar os resultados de D17, D21, D23, D12, D13, D14, D22 (decisão pela regra de cada protocolo) e trocar
     os ⏳ do `registro/ESTATISTICAS.md`; manter `registro/ANDAMENTO.md` em dia.
  4. D15: tabela diária contra o MODIS; fase 2 com as fotografias da previsão (≥ 30 dias).
  5. D10 (degraus no histórico), D18 (UR/DPV da previsão × INMET, dados de janeiro), D22 B1/B2.
  6. Pacote V1.8 (todas as correções de 2026 numa gravação, com o "pode gravar") e SAB_V2 (histórico corrigido,
     auditado, montado à parte).

## O que está no ar (o responsável já implantou)
- Página de pedido (Apps Script, `Formulario.html` com logos e as duas portas; `Codigo.gs` 2026.12.02 com o contador
  de acessos na aba "Acessos"). Link: ver `registro/LINKS.md`.
- Painel 2026.12.3 (gráficos) no Code Editor do Earth Engine.

## Tarefas agendadas (ficam presas à conversa que as criou)
Uma conversa nova **não herda** os agendamentos. Se a conversa antiga parar, recrie com `create_trigger` / `send_later`
(nomes em português; chamar de "tarefas agendadas"): vigia diária às 19h43 (Brasília), conferência da fila a cada
~3 h enquanto houver algo rodando, D8 em 01/12 13h07 UTC, CEMADEN em 21/12 (protocolo Informa.BR 01217.009278/2026-17).

## Skills
Não há skill própria do SAB para instalar: as que foram usadas (design de páginas, gráficos) já vêm no Claude.
O que garante a continuidade é este arquivo + o `registro/`. Ao terminar qualquer trabalho: commit, push no
`validacoes-2` e atualizar `registro/CONTINUAR_AQUI.md` e `registro/ANDAMENTO.md`.
