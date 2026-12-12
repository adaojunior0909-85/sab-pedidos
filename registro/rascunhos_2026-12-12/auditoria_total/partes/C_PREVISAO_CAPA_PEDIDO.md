# Frente C: previsão, capa e pedido (auditoria só leitura, 12/12/2026)

Base conferida: sab-pedidos `validacoes-2` @ 4cadc24b (clone, sem checkout) e `origin/main` por `git show`; sab-motor `main` @ dc37e5e. Nada foi gravado nos clones, no Earth Engine nem no GitHub. Os testes rodaram numa cópia em /tmp.

Resumo: **0 críticos, 4 altos, 12 médios, 11 baixos.**

---

## 1. Achados (por gravidade)

### ALTOS

**C-A1. A análise D8 mede o erro por faixa de prazo deslocada um dia em relação à faixa do motor, sem a dimensão "mês" e sem excluir dias incompletos e a máscara**
- Local: `origin/main:rotinas/previsao/d8_analise.py:43-44`, `:128-129`, `:198`; motor `sab-motor 05b_motor_sab_v1_7b_GRAVACAO.py:1040-1056`; protocolo `origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md` §3/§4.
- Evidência:
  - d8_analise.py:43-44: `def faixa(prazo): return 'L1' if prazo <= 1 else 'L2a5' if prazo <= 5 ...`
  - :128-129: `f['prazo'] = (data − emissao).days` e `f = f[f.prazo >= 1]`
  - :198: `for (fx, reg), cel in f.groupby(['faixa', 'regiao'])`
- Por que é falha:
  - No motor, o dia da rodada 00Z (e os dias passados) é L1, e hoje+1 já é L2a5. No código, prazo 1 vira "L1". Toda a tabela D8 fica uma faixa adiantada em relação à `Faixa_Prazo_GFS` que o motor grava e que a correção vai usar. O protocolo manda usar a faixa do motor.
  - O agrupamento não tem mês do calendário, que é uma unidade de correção no protocolo.
  - Os dias `provisoria_gfs_incompleta`/`falha_latencia` e os pontos fora da máscara não são filtrados. Até agora não houve dia incompleto nas fotografias, então o efeito ainda é zero.
  - Uma correção aprovada assim seria aplicada à faixa errada.
- Correção:
  - Ler `Faixa_Prazo_GFS` de cada fotografia em vez de recalcular.
  - Agrupar por variável × faixa × região × mês.
  - Filtrar `versao == 'provisoria_gfs'` e a máscara.
- **NOVO.**

**C-A2. A referência R1 da D8 fica em cache e nunca é relida: os dias 16–23/11 estão como V1.7 no cache, mas o SAB_V1 já está em V1.8**
- Local: `origin/main:rotinas/previsao/d8_analise.py:93-117` (cache `d8_referencia/<d>.csv.gz`, só lê o que `falta`), `:123-127`; commit 703b0b52 (cache gravado em 30/11).
- Evidência:
  - :123-127: `maioria = ref.versao_algoritmo.mode()...; f = f[f.data.isin(ok)]`
  - Todos os arquivos de cache 2026-11-16..12-02 têm `versao_algoritmo` V1.7.
  - A gravação V1.8 de 04/12 cobriu os dias até 23/11.
- Por que é falha:
  - O protocolo diz que R1 é "lido de novo na hora da análise, na versão em uso". O cache congela a versão antiga.
  - O filtro pela moda descarta dias em silêncio, sem contar. Quando a V1.9 (ou a V1.8 diária via v18_diario) passar a ser a maioria, a moda vira e muda quais emissões entram.
- Correção:
  - Reler R1 a cada análise, ou invalidar o cache quando `versao_algoritmo` mudar no SAB_V1.
  - Contar e relatar os dias excluídos por versão.
- **NOVO.**

**C-A3. A capa pública congela sem aviso a partir de 1/6/2027 (data de corte fixa no código)**
- Local: `pesquisa/capa_anomalia.py:234`.
- Evidência: `col26 = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-06-01')`
- Por que é falha:
  - A janela de previsão começa a ser cortada no fim de maio de 2027.
  - A partir de junho de 2027, os "últimos 30 dias" ficam parados no último dia antes de 01/06, e `datas_gfs` fica vazio, então "próximos" some.
  - `gerado_em` continua atualizando, e a página mostra "Atualizado em" de hoje com dados velhos.
- Correção: usar como fim `hoje + 16 dias` (ou sem fim) e um teste que falhe se `fim_obs` ficar mais de ~15 dias atrás de hoje.
- **NOVO.**

**C-A4. Os textos públicos dizem que a V1.8 "ainda não foi gravada" e que 2026 está "sem correção por região", mas os dias de 2026 até 23/11 já estão em V1.8**
- Local:
  - `entrega/base_07/automacao_email/apps_script/Formulario_modelo.html:700` e `:970`
  - `pesquisa/capa_anomalia.py:262-263` (aviso do resumo.json, que vai para a página) e `:42`
  - `sab_pedido.py:315` (dicionário, precipitação: "a correcao esta em teste e, quando gravada, aparece em Versao_Algoritmo")
- Evidência:
  - :700: "A V1.8, correção de 2026 em avaliação e ainda não gravada (métricas de 03/12/2026)"
  - :970: "Dados de 2026 preliminares: a precipitação ainda não tem a correção por região"
  - capa :262: "Os dias de 2026 vêm do ERA5-Land calibrado e ainda não têm as correções V1.8"
  - A tabela de validação (:680) chama a V1.7 de "versão em uso".
- Por que é falha:
  - Quem pede dados recebe uma descrição errada da versão que está no arquivo.
  - O arquivo do pedido traz `Versao_Algoritmo` = V1.8 para parte de 2026, contradizendo a página e o dicionário.
  - A decisão do usuário sobre usar 2026 é tomada com informação errada.
- Correção: atualizar os textos para "V1.8 gravada em 04/12 para os dias até 23/11; dias seguintes em V1.7 até a rotina diária" e tirar o aviso fixo da capa (ou gerá-lo a partir do inventário).
- **NOVO** (o dicionário desatualizado já tinha sido apontado em parte em AUDITORIA_UNIDADES_SAB.md quanto às unidades, mas não quanto à versão).

### MÉDIOS

**C-M1. ACERTO.md: rótulo de prazo deslocado, versões misturadas após a B11 e persistência que infla o "ganho"**
- Local: `rotinas/previsao/acerto_previsao.py:105`, `:136`; `origin/main:rotinas/resultados/previsao/ACERTO.md:5`.
- Evidência:
  - :105: `prazo = (dd - date.fromisoformat(emissao)).days`, com emissão = data da foto em Brasília
  - :136: `e = e[e.prazo >= 0]`
- Por que é falha:
  - O "1 d" do relatório não é a faixa L do motor.
  - A previsão GFS fica em V1.7 (v18_diario.py:5-6), mas a referência ERA5 já é V1.8, e será V1.8 diária ou V1.9. O "erro" passa a incluir a diferença entre versões.
  - A persistência é o último dia ERA5, com ~9–10 dias de idade, uma linha de base fraca que infla o ganho.
- Correção: usar `Faixa_Prazo_GFS`, separar por versão da referência e usar como persistência o dia anterior à emissão (ou a climatologia).
- NOVO (complementa o item já conhecido da autocomparação).

**C-M2. A capa compara 2026 (ERA5-Land calibrado) com a normal 1961–2025 (BR-DWGD), mas só a precipitação foi checada quanto à troca de fonte**
- Local: `pesquisa/resultados_capa/CHECAGEM_GRADE.md` e `pesquisa/capa_checar_grade.py` (só `pr`, 5 caixas, janela 25/10–23/11); resumo.json de 11/12, janela 04/11–03/12, que mistura V1.8 (até 23/11) e V1.7 (24/11 em diante).
- Por que é falha:
  - As anomalias de temperatura publicadas (Norte Tmax +2,9 °C; Nordeste Tmax +3,3 °C na previsão) podem conter viés de fonte (GFS e ERA5-Land vs BR-DWGD) que ninguém mediu.
  - A CLAUDE.md generaliza "a troca de fonte não distorce".
  - Detalhe: a checagem usa como El Niño 1982/1997/2015/2023, mas a regra da capa dá [1982, 1991, 1997, 2015] para novembro.
- Correção: repetir a checagem para tmax/tmin (2026 V1.8 vs BR-DWGD nos anos de sobreposição, ou contra estações) e marcar na resposta a janela com mistura de versões.
- NOVO.

**C-M3. A identidade rotina × painel (K16) não foi verificada para as versões em uso**
- Local: `rotinas/k16/rodar_k16.py`; fila id `k16` (`so_disparo`); último log em 04/12 16:52.
- Evidência:
  - Esse log comparou a rotina 2026.12.01 com o painel 2026.12.3, com exports parados em READY: "arquivo da rotina não apareceu".
  - fila_estado k16 = pendente.
  - Hoje: `sab_pedido.py:89` `VERSAO_ROTINA = '2026.12.06'`; painel `06_painel_sab_2026_12_6_PRONTO.js`.
- Correção: rodar a K16 com as versões atuais antes de anunciar o pedido automático como idêntico ao painel.
- NOVO.

**C-M4. Testes que nenhum workflow roda**
- Local: workflows em main (pedido_sab e converter_xlsx rodam só teste_sab_pedido.py e teste_sab_xlsx.py).
- Por que é falha:
  - `testes/teste_capa.py` (Playwright), `teste_*_gs.js` (Apps Script), `fumaca_sab_pedido.py` e a K16 não rodam em nenhum workflow. Uma regressão no Codigo.gs ou na página passa sem alarme.
  - O teste sintético da capa roda a cada execução, mas não cobre `soma()` nem a janela de datas (C-A3, C-M7).
  - O teste sintético de fotografia_v2 cobre só `longo()`.
- Nesta auditoria os 4 `*_gs.js` passaram e teste_sab_pedido/teste_sab_xlsx passaram. teste_capa e fumaca não foram rodados.
- Correção: workflow em push que roda `node testes/teste_*_gs.js` e `SAB_TESTE=1 capa_anomalia.py`.
- NOVO.

**C-M5. Virada para 2027: várias peças só tratam 2026**
- Local:
  - `rotinas/gravacao/v18_diario.py:5-6` ("Só dias de 2026"): os dias ERA5 de 2027 ficarão em V1.7.
  - `rotinas/k26/K26_auditoria_final.py:122-126` (rodadas 1–4 = `(2026, 2026)`): a auditoria mensal nunca verá 2027.
  - `06_painel_sab_2026_12_6_PRONTO.js:156` (`periodoHistoricoFim: '2025-12-31'`) e `:1235-1237`: o rótulo "Histórico 1961 a 2025 | 2026 provisório" continua igual em 2027.
  - `Codigo.gs:221` (CITACAO "(1961-2026)", "versão 2026.10").
  - `Formulario_modelo.html:669`, `:833` ("2026: ERA5-Land calibrado"; não fala de 2027).
- Por que é falha: em janeiro de 2027 a entrega descreve mal os dias novos, e a correção V1.8 não chega a eles.
- Correção: um item de checklist "virada 2027" com essas linhas e uma decisão explícita sobre o fator V1.8 em 2027.
- NOVO.

**C-M6. Os arquivos mensais misturam dias ERA5 e dias de previsão GFS sem marca própria**
- Local: `sab_pedido.py:1183-1230` (linhas_diarias/mensais).
- Por que é falha: o mês corrente sai como média ou soma de dias observados e previstos, e só `Versao_Algoritmo` deixa adivinhar isso. O usuário pode tratar o mês como observado.
- Correção: colunas `n_dias_previsao`/`n_dias_provisorio` no mensal, ou excluir os dias GFS do mensal por padrão.
- NOVO.

**C-M7. Na capa, a média de tmax/tmin usa a contagem de dias com chuva válida**
- Local: `pesquisa/capa_anomalia.py:207-209`.
- Evidência: `col.sum().addBands(col.select('pr_mm').count().rename('n'))`
- Por que é falha:
  - Num dia `provisoria_gfs_incompleta`, `pr` fica mascarado e a temperatura não. A soma de tmax inclui o dia, mas `n` não, e a média sai inflada.
  - Hoje não há dias incompletos no banco, então o risco é latente.
- Correção: um `count` por banda.
- NOVO.

**C-M8. A página pública lê o resumo da capa do ramo de pesquisa**
- Local: `Formulario_modelo.html:719`.
- Evidência: `var ANOM = 'https://raw.githubusercontent.com/adaojunior0909-85/sab-pedidos/validacoes-2/pesquisa/dados/capa_anomalia/'`
- Por que é falha: um rebase, renomeação ou exclusão do `validacoes-2` derruba a capa pública.
- Correção: publicar em main (ou num ramo `publico`) pelo workflow rotina_capa.
- NOVO.

**C-M9. fotografia_v2 (base de F1–F3) guarda artefatos só por 90 dias e inclui dias incompletos**
- Local: `origin/main:.github/workflows/rotina_previsao_v2.yml:59` (`retention-days: 90`); `rotinas/previsao/fotografia_v2.py:145` (`startswith('provisoria_gfs')`, que também pega `_incompleta`).
- Por que é falha:
  - F1–F3 precisam de ≥30 emissões, e cada fotografia só vale depois de os 15 dias previstos virarem ERA5 (~25 dias).
  - Se o commit do COLETA falhar, as cópias do artefato expiram.
  - Dias incompletos entram na fotografia, e o filtro fica para a análise.
- Correção: confirmar que cada fotografia é commitada no repositório (COLETA.md lista 4 emissões, 08–11/12) e marcar ou filtrar os dias incompletos.
- NOVO.

**C-M10. O dicionário e o manifesto entregues descrevem versões antigas**
- Local: `sab_pedido.py:270` (Versao_Algoritmo descreve até V1.5) e `sab_pedido.py:90`.
- Evidência: :90 `VERSAO_PAINEL = '2026.10.4 (revisao 18h30 de 22/10/2026)'`; esse valor vai para o manifesto.
- Por que é falha: o usuário recebe V1.7/V1.8 nos dados sem explicação no dicionário, e o manifesto diz que o painel de referência é de outubro.
- Correção: acrescentar V1.6–V1.9 ao texto e atualizar VERSAO_PAINEL para 2026.12.6.
- NOVO.

**C-M11. Números públicos de umidade relativa em 2026 não batem**
- Local: `sab_pedido.py:345` vs `Formulario_modelo.html:685`.
- Evidência: o dicionário diz "Em 2026 (V1.7), cerca de 1,5 ponto abaixo das estacoes"; a página diz "−3,1 pontos · r 0,86".
- Correção: usar um único número, com a fonte (data das métricas).
- NOVO.

**C-M12. A coluna "2026 com a V1.8" da página pode não ser independente** (a confirmar)
- Local: `Formulario_modelo.html:700` ("2026 é a comparação independente"); `PROTOCOLO_D6_ESTACOES_INMET.md:43-48` (metade das estações calibra).
- Por que pode ser falha: os fatores V1.8 de radiação e vento foram ajustados com estações INMET. Se a métrica da coluna V1.8 usa as mesmas estações (ESTATISTICAS:107 cita 61 convencionais para vento), parte dela é dentro da amostra.
- Não confirmei quais estações entram na coluna. Ver a seção 3.
- Correção: informar a métrica só na metade de teste.
- NOVO.

### BAIXOS

- **C-B1. Regra 6 (nomes) em textos publicados:** `acerto_previsao.py:34-35` ('Chuva (mm)', 'Tmax (°C)', 'UR (%)', 'ETo (mm)'), que vai para ACERTO.md (main:11, :23); RESULTADOS_D8.md usa os mesmos rótulos. NOVO.
- **C-B2. Unidades no dicionário:** precipitação descrita como "Volume total" (`sab_pedido.py:315`; o PADRAO_NOMES_SAB_V2 diz nunca "volume"); radiação `'MJ/m2'` sem "por dia" (:352), embora o mensal seja média de diários. A grandeza está certa e o PADRAO é meta da V2. JÁ CONHECIDO em parte (AUDITORIA_UNIDADES_SAB.md).
- **C-B3. Ano bissexto:** `capa_anomalia.py:297` `date(y, d0.month, d0.day)` quebra se d0 = 29/02 (2028). A normal por `day_of_year` desloca um dia após fevereiro em anos bissextos. NOVO.
- **C-B4. Documentação divergente:**
  - o comentário de `validar_2026.yml` diz "branch leitura-rs-impossivel", mas o gatilho é `validacoes-extra`;
  - a docstring de `montar_pagina_pedido.py:49` diz "média 1991–2020", mas o mapa é 1961–2025.
  - NOVO.
- **C-B5. Pontos fora da grade:** a validação aceita lat até 6 (`sab_pedido.py` validar), mas a grade termina antes. Pontos com lat entre ~5,5 e 6 saem vazios. NOVO.
- **C-B6. Dado pessoal em teste:** `testes/teste_codigo_gs.js:675-678` tem um endereço com o primeiro nome do responsável no domínio de alunos da UTFPR (possivelmente real; valor não copiado). Os demais são fictícios. Trocar por um fictício. NOVO.
- **C-B7. Robôs empurram resultados direto para main:** `rotina_previsao.yml` faz push em main com `git pull --rebase -X theirs` (pode sobrescrever edição manual de ACERTO.md e RESULTADOS_D8.md). NOVO.
- **C-B8. Médias regionais da capa sem peso de área:** `capa_anomalia.py:74-90`. O efeito é pequeno na grade de 0,1° entre −34° e 6°. NOVO.
- **C-B9. capa_mapa.py:68 mascara só `pr` quando n < 50 anos:** tmax/tmin vão sem máscara para o npz da normal anual. NOVO.
- **C-B10. acerto_previsao.py:121-123 apaga a fotografia após 45 dias mesmo com dias não conferidos** (no validacoes-2). Main a move para `conferidas`. Divergência entre ramos. NOVO.
- **C-B11. Anos de El Niño da CHECAGEM_GRADE ≠ regra da capa** (ver C-M2). NOVO.

---

## 2. Situação dos itens já conhecidos

| Item | Situação | Linha |
|---|---|---|
| Previsão ACERTO: GFS × ERA5 calibrado do próprio SAB (autocomparação) | **Não corrigido.** O texto continua declarando. A D8 também usa R1 = o próprio SAB, e o veto C4 (estações) não se aplica ("sem dados da ANA/INMET no período ainda") | `acerto_previsao.py:10-11`; `main:d8_analise.py:272` |
| F1–F3 (fotografia_v2) é o caminho certo; faltam ≥30 emissões | **Parcialmente:** coleta rodando (cron 19h51 UTC); 4 emissões em COLETA.md (08–11/12); a fotografia de 07/12 falta; RESULTADOS_D8 tem 8 emissões, nenhuma célula suficiente, nada decidido | `main:rotina_previsao_v2.yml:11`; COLETA.md |
| Janela da precipitação 12–12 UTC (BR-DWGD) × 00–24 UTC (2026/GFS); ANA lê às 7h local = 10 UTC (E3_D39, pendência 6) | **Não corrigido:** a coluna Janela saiu do CSV em 2026.12.06 e a informação ficou só em `entrega/JANELA_DA_PRECIPITACAO.md`; o dicionário do pedido não fala de janela nem de fuso | `sab_pedido.py:265-381` |
| Unidades (AUDITORIA_UNIDADES_SAB.md) | **Parcialmente:** a grandeza está certa (mm, °C, %, m/s, MJ/m2, kPa, m3/m3), mas sem "por dia" e sem unidade mensal; "Volume" continua | `sab_pedido.py:315`, `:352` |
| Fuso / "hoje" | Coerente dentro de cada peça, mas misturado entre elas: motor = data UTC; fotografia e ACERTO = data de Brasília (`estado.py:36-37`, `fotografia_v2.py:139`); d8 = `date.today()` UTC no runner (`d8_analise.py:101`); Apps Script = Brasília, limite hoje+15 (`Codigo.gs:1272-1273`). Entre 21h e 24h de Brasília, o "prazo" das peças difere em 1 dia (contribui para C-A1 e C-M1) | idem |

## 3. O que não consegui abrir ou conferir

- Valores ao vivo no Earth Engine (proibido rodar): a versão de cada dia de 2026 hoje no SAB_V1 foi inferida do log da gravação de 04/12 e do v18_diario, não lida.
- Se a coluna "2026 com a V1.8" da página usa só estações de teste (C-M12): não conferido.
- `testes/teste_capa.py` (Playwright) e `testes/fumaca_sab_pedido.py`: não rodados.
- `rotinas/municipios/comparar_gaul.py`: não conferido.
- `pesquisa/piloto.py` (main): parcialmente conferido.
  - Treina em BR-DWGD 1982–2025 e confere contra o SAB provisório ERA5 (cabeçalho :1-14; `conferir` :255-295): mistura de fonte e também autorreferência, não avaliado em profundidade.
  - O laço de anos (:183) e `extrair_sab` por ano parecem tratar 2027.
- Logs reais das rodadas da rotina_capa e da rotina_previsao_v2 no GitHub Actions (só li os arquivos commitados).

## 4. Conferência das fontes

| Citação | Conferida |
|---|---|
| acerto_previsao.py:10-11, :34-35, :70, :105, :121-123, :136 | ✅ |
| fotografia_v2.py:139, :145 | ✅ |
| main:d8_analise.py:43-44, :101, :123-129, :198, :272 | ✅ |
| main:d8_analise.py:93-117 (cache) e arquivos d8_referencia todos V1.7 | ✅ (conferido antes, nesta sessão) |
| main:ACERTO.md:5, :11, :23 | ✅ |
| main:rotina_previsao_v2.yml:11, :28, :59 | ✅ |
| capa_anomalia.py:42, :68, :207-209, :234, :262-263, :297 | ✅ |
| capa_anomalia.py:74-90, :215-223 | ✅ (conferido antes, nesta sessão) |
| capa_mapa.py:68 | ✅ |
| montar_pagina_pedido.py:49 | ✅ |
| Formulario_modelo.html:669, :680, :685, :700, :719, :833, :970 | ✅ |
| Codigo.gs:221-225, :1272-1273 | ✅ |
| sab_pedido.py:89-90, :270, :315, :345, :352 (main idêntico ao validacoes-2) | ✅ |
| sab_pedido.py:1183-1230, validar (lat −34..6) | ✅ (conferido antes, nesta sessão) |
| v18_diario.py:1-6, :79 | ✅ |
| 06_painel_sab_2026_12_6_PRONTO.js:156, :1235-1237 | ✅ |
| K26_auditoria_final.py:122-126 | ✅ |
| teste_codigo_gs.js:675-678 | ✅ (valor não copiado) |
| motor 05b…:318, :332, :1040-1056 | ✅ (conferido antes, nesta sessão) |
| PROTOCOLO_D8 §2–§4; PROTOCOLO_D6:43-48 | ✅ (conferido antes, nesta sessão) |
| K16 log de 04/12 e fila_estado k16 = pendente | ✅ (conferido antes, nesta sessão) |
| validar_2026.yml (comentário × gatilho); rotina_previsao.yml (push em main) | ✅ (conferido antes, nesta sessão) |
| Valores do resumo.json de 11/12 (Sul, Norte, Nordeste, RONI) | ✅ (conferido antes, nesta sessão) |
| Testes: teste_sab_pedido, teste_sab_xlsx, capa SAB_TESTE=1, 4 × *_gs.js passaram | ✅ (rodados em cópia /tmp) |
| Varredura de credenciais e CPF: nenhuma credencial real (só modelos de cabeçalho PEM no código) | ✅ |
