# Frente A: gravação, rotinas diárias e motor (auditoria só de leitura, 12/12/2026)

Clones lidos: sab-pedidos `validacoes-2` 4cadc24 (nada alterado; testes sintéticos rodados com `python3 -B` em /tmp, sem
Earth Engine, `git status` limpo depois); sab-motor `main` dc37e5e e `origin/claude/tender-maxwell-6ka6dt` (lido por
`git show`). Nada rodado no Earth Engine, nenhum gh api de escrita.

Resumo: 0 crítico, 1 alto, 12 médios, 11 baixos. Nada foi gravado errado até agora (a conferência semanal de 08/12 mostra
`{'V1.7': 29, 'V1.8': 327}` no SAB_V1, sem V1.9). O 92d4c23 fecha o furo de origem da V1.9 diária (pulo de dia e conta
saindo da previsão), mas a conferência final continua sendo cópia × origem, a prova não exercita o caminho que grava, e a
primeira rodada da diária vai parar num erro antes de gravar (A4). O furo mais perigoso é o A1: nada no código impede a
troca dos 327 dias a partir de uma V19R velha ou incompleta.

## 1. Achados, do mais grave ao menos grave

### A1 (ALTO, NOVO): a troca da V1.9 não confere que a SAB_SIM/V19R está pronta e é a versão aprovada
- Onde: rotinas/gravacao/gravar_v18.py:111-130 (`plano`) e :258-293 (`trocar`); rotinas/conferencia/fila.py:591-601;
  .github/workflows/rotina_conferencia.yml:27; pesquisa/cascata/sim.py:645 e :477-486.
- Evidência: `plano` só lista os nomes da coleção: `v18 = set(listar(ee, V18S))` (:114) e `if x['id'] not in v18: pular...`
  (:120-122); `trocar` copia `ee.data.copyAsset(f'{V18S}/{x["id"]}', destino_sab(x['origem']), True)` (:280) sem olhar a
  propriedade `ids` (que hoje deve ser `v4_sem_sul`, sim.py:456). Na fila, `gravar_v19_backup` não tem `depois_de` (:591-593) e
  `gravar_v19` só depende de `gravar_v19_conferir_backup` (:600); nenhuma das tarefas de gravação depende de `v19r_asset`,
  `v19r_conferir`, `v19r_tecnica` ou `v19d_prova` ok. O grupo de concorrência é por cadeia
  (`group: rotina-conferencia-${{ github.ref_name }}-${{ inputs.so }}`, yml:27), então a cadeia da gravação pode rodar
  junto com a cadeia que está refazendo a V19R. Hoje `v19r_asset` está "rodando" desde 11/12 20:04
  (fila_estado_v19r_asset_v19r_conferir_v19r_tecnica_v19d_prova.json), e o `sim.py V19R` começa apagando as imagens antigas
  (`apagar_antigos`, sim.py:645) e reexporta aos poucos.
- Por que é furo: com o "pode gravar" dado nesse intervalo, a troca grava só os dias que já existirem (os outros saem como
  "falta no SAB_SIM/V19R" e a rodada termina com código 0), ou grava imagens de uma V19R anterior (por exemplo `v3_u0b`, com o
  Sul) se a reexportação não tiver começado. A conferência seguinte (`conferencia_v19_gravada`) compara o SAB_V1 com a mesma
  V19R e daria IGUAL. A única trava é humana (texto no registro: "o v19d_prova precisa dar OK antes de qualquer pode gravar").
- Mitigação atual: precisa de `rotinas/gravacao/AUTORIZACAO_GRAVAR_V19.txt` com "pode gravar" (não existe em nenhum ramo,
  `git log --all`) e do backup conferido.
- Correção sugerida: em `plano`, exigir `ids == sim.ids_ok(V18S)` em cada imagem e o número esperado de dias (327); em
  `trocar`, parar se `V19R_DECISAO.json` não tiver `guarda_ok` e se a última linha "PROVA" do GRAVAR_V19.md não for posterior ao
  último `v19r_asset` ok; na fila, `depois_de: ['v19r_conferir','v19r_tecnica','v19d_prova']` com `depois_de_ok` em
  `gravar_v19_backup`.

### A2 (MÉDIO, NOVO): a autorização "pode gravar" não vence e o `voltar` não confere o que vai sobrescrever
- Onde: gravar_v18.py:70-77, :296-308; rotinas/gravacao/AUTORIZACAO_GRAVAR_V18.txt:1.
- Evidência: `autorizado()` lê só a 1ª linha (`readline().strip().lower() == FRASE`, :76); o arquivo da V1.8 continua com
  "pode gravar" (de 04/12). A variável `GRAVAR_V18` vale para as duas versões (:73). `voltar` copia por cima sem olhar a versão
  atual: `ee.data.copyAsset(f'{BACKUP}/{o}', destino_sab(o), True)` (:303).
- Por que é furo: qualquer `gravar_v18.py voltar` (V1.8, sem `GRAVAR_VERSAO`) rodado depois da gravação da V1.9 põe a V1.7 de
  04/12 por cima dos 327 dias V1.9, sem pedir nada (a autorização da V1.8 continua valendo). O escopo escrito no arquivo
  ("conforme PLANO_GRAVACAO_V18 §6") não é lido pelo código.
- Correção: autorização com data de validade e passo (ex.: 2ª linha `passos: trocar` e `valida_ate`), apagar o arquivo da
  V1.8 depois do uso; `voltar` só restaura dia cujo `versao_algoritmo` atual seja `ALG_NOVO`.

### A3 (MÉDIO, NOVO): o `voltar` da V1.9 não desfaz os dias da diária
- Onde: gravar_v18.py:301-305; v18_diario.py:280-286.
- Evidência: `voltar` restaura só `st.get('trocados', [])` do estado da troca (:301); a diária troca dias V1.7→V1.9 e não
  escreve nesse estado (só anota no GRAVAR_V19.md, :287-289); a cópia V1.7 desses dias está em `SAB_BACKUP_2026_V17D`, que o
  `voltar` não lê.
- Por que é furo: desfazer a V1.9 deixaria 1/1–23/11 na V1.8 e 24/11 em diante na V1.9 (o motor aceita as duas,
  05b:191), sem aviso. `voltar` também zera `trocados` mesmo que algum dia não esteja no backup (:301, :305).
- Correção: a diária grava a lista dos dias que trocou num estado próprio; `voltar` restaura os dois conjuntos (backup V18 e
  BACKUP_D) e lista o que não achou.

### A4 (MÉDIO, NOVO): a primeira rodada da V1.9 diária para antes de gravar (coleção da cópia fora do SAB_SIM)
- Onde: v18_diario.py:51, :242; pesquisa/cascata/sim.py:85-88 e :489-494.
- Evidência: `BACKUP_D = f'projects/{G.PROJETO}/assets/SAB_BACKUP_2026_V17D'` (:51) e `S.garantir(ee, BACKUP_D, ...)` (:242);
  `garantir` cria com `destino_ok(path)` (sim.py:493), que recusa tudo fora do SAB_SIM
  (`if not asset_id.startswith(SIM + '/') ... raise RuntimeError('destino recusado (fora do SAB_SIM)')`, sim.py:86-87).
  Nenhum outro código cria essa coleção (busca por `SAB_BACKUP_2026_V17D` no repositório). O `ensaio` esconde o problema:
  `except Exception: return {}` (:153-154). O teste sintético não chama `garantir`.
- Por que é furo: falha fechada (nada é gravado), mas a rotina diária aprovada não funciona e o ensaio diz que está tudo certo.
  Não conferido no Earth Engine se a coleção já existe.
- Correção: criar a coleção com `ee.data.createAsset` direto (é cópia de segurança, não SAB_SIM) com trava própria de caminho;
  o ensaio dizer "coleção não existe".

### A5 (MÉDIO, JÁ CONHECIDO, parcialmente corrigido): a prova da diária não testa o caminho que grava e não é independente
- Onde: v18_diario.py:41, :174-200, :223-228, :261.
- Evidência: continua com 2 dias de novembro (`DIAS_PROVA = ('SAB_2026_11_10', 'SAB_2026_11_20')`, :41), base
  `BACKUP_V17` (:179) e k3 forçado ao último dia do congelamento (`aux['k3'] = {m: S.k3_do_mes(ee, base, m, ultimo_v18s)...}`,
  :183). O `rodar` usa outra base para o k3 (`base_k3`, que junta BACKUP_V17 até 23/11 com o BACKUP_D, :223-228, :261) e meses
  novos (dezembro). As duas contas usam o mesmo `sim.corrigir_v18e`/`montar_aux`/`revisao_img` que fizeram a V19R.
- Status: o 92d4c23 fez a prova sempre refazer (apaga os dias antigos da prova, :185-186) ✅; continua não independente e não
  exercita `base_k3`, o BACKUP_D nem um mês fora do congelamento.
- Correção: provar também um dia de dezembro pelo `rodar` numa coleção de prova, contra um recálculo feito por outro caminho
  (por exemplo, o `sim.py V19R` estendido àquele dia a partir da E0 de hoje).

### A6 (MÉDIO, JÁ CONHECIDO + parte NOVA): conferências da gravação continuam sendo cópia × origem; a coluna de versão sai vazia
- Onde: v18_diario.py:285; pesquisa/conferencias/conferir_gravacao_v18.py:66, :75.
- Evidência: a diária confere `maior_dif(ee, G.destino_sab(x['origem']), f'{DIARIA}/{x["id"]}')` (:285), ou seja, o SAB_V1
  contra a coleção de onde acabou de copiar. O texto da conferência da gravação ainda diz "IGUAL ao ... (as métricas de ...md
  valem para a versão gravada)" (:75). NOVO: a coluna `algoritmo` lê `props.get('alg') or props.get('algoritmo') or
  props.get('Versao_Algoritmo')` (:66), mas a propriedade é `versao_algoritmo`; no CONFERENCIA.csv da V1.8 as 327 linhas têm
  `algoritmo` vazio (conferido: `awk` na 5ª coluna = 327 vazias). A conferência nunca checou que o dia gravado ficou marcado
  como V1.8/V1.9.
- Status: não corrigido (REVISAO item "Conferência da gravação" e item 4, "falta revisar a conferência final").
- Correção: chamar de "integridade da cópia"; ler `versao_algoritmo` e exigir `== ALG_NOVO`; para a correção, A5.

### A7 (MÉDIO, NOVO): a janela do motor só é conferida no início da tarefa, e o motor pode rodar fora dela
- Onde: fila.py:752-753, :896-897, :1082-1083; sab-motor .github/workflows/motor_05b.yml:8-12, :18, :48-50;
  05b_motor_sab_v1_7b_GRAVACAO.py:1556-1570, :1597-1602, :1630-1636.
- Evidência: `JANELAS_MOTOR = [((0, 50), (3, 30))]` (:753); `fora_motor_min` só decide se a tarefa começa (:896-897); a tarefa
  parcial recebe `TEMPO_MAX_MIN = sobra_min - 15` do job (:1083), não o tempo até a janela, então `v19d_rodar`
  (`fora_motor_min: 120`) pode continuar esperando exportações e trocar dias dentro da janela do motor. Do lado do motor, o
  cron reserva é 02h07 UTC (yml:18) e o próprio workflow diz que o GitHub atrasa 7 a 22 h (yml:8-9); a guarda só pula se houve
  gravação nas últimas 20 h (yml:48). O Apps Script dispara às 01h BRT = 04h UTC; um cron que comece entre 02h07 e 04h UTC
  (atraso pequeno) ou ~22 h atrasado fica fora das 20 h e roda o motor fora da janela que a fila conhece. A cadeia GFS lê os
  15 últimos dias ERA5 do SAB_V1 e o solo do último (`referencia_balde`, 05b:1556-1570; `base = ee.Image(...d_ant)`, :1632).
- Por que é furo: uma troca da diária no meio da cadeia GFS deixa a previsão daquela noite calculada a partir do dia V1.7
  enquanto o dia ERA5 vira V1.9 (degrau de umidade do solo até a noite seguinte). Não grava o histórico; o efeito é limitado.
- Correção: `TEMPO_MAX_MIN = min(sobra, minutos_ate_motor - 15)` nas tarefas com `fora_motor_min`; a diária e a troca
  conferirem, antes de cada cópia, se há rodada do workflow do motor em andamento (API de leitura).

### A8 (MÉDIO, NOVO): a conferência semanal da gravação acusa falha desde a V1.8 e não protege o histórico de V1.8/V1.9
- Onde: rotinas/gravacao/conferencia_gravacao.py:19, :47-50, :57-58; rotinas/estado/gravacao.json (origin/main).
- Evidência: `VERSOES_ACEITAS = ('V1.6', 'V1.7')` (:19); `fora = ... if a not in VERSOES_ACEITAS` vira problema (:47-50). Em
  08/12/2026 02:44 a rotina deu "falhou": "dias de 2026 com outra versão do algoritmo: ['V1.8']". A trava do histórico só
  procura `inList('versao_algoritmo', list(VERSOES_ACEITAS))` antes de 2026 (:57-58): um dia de 1961–2025 com V1.8 ou V1.9 passaria.
- Por que é furo: alarme permanente esconde um alarme real (buraco, motor parado); a proteção do histórico não cobre as duas
  versões que gravam por cópia.
- Correção: aceitar V1.8/V1.9 nos provisórios ERA5 de 2026; no histórico, falhar com qualquer `versao_algoritmo` de V1.6 em diante.

### A9 (MÉDIO, NOVO): virada para 2027, os dias novos ficam na V1.7 sem aviso ao usuário
- Onde: v18_diario.py:72-75, :287-289; gravar_v18.py:46; sim.py:67, :176-178.
- Evidência: só `SAB_2026_..` passa (`ID_OK = re.compile(r'^SAB_2026_\d{2}_\d{2}$')`, gravar_v18.py:46; `escolher` manda o
  resto para `fora`, v18_diario.py:74); o fator da precipitação só existe para 2026 (`T.diario_preserva(f_mes, 2026)`,
  sim.py:67) e o k3 usa `ee.Date.fromYMD(2026, mes, 1)` (sim.py:177). O registro só diz "N fora de 2026" (v18_diario.py:289).
  O motor (main) não tem ano fixo nas contas (busca por `2026|2027` só acha comentários e `DATA_LIMITE_PROTECAO`).
- Por que é furo: a partir de 01/01/2027 o SAB_V1 passa de V1.9 (31/12) para V1.7 (01/01) em precipitação, radiação do Norte,
  vento do Nordeste, escoamento e umidade do solo, sem marca para quem pede dados. Não grava errado (a trava segura), mas é
  degrau de versão não decidido.
- Correção: decisão registrada antes de 01/01 (manter V1.7 em 2027 até o motor V1.9, ou recalcular os fatores para 2027) e
  aviso na leitura/painel; teste sintético com um dia de 2027.

### A10 (MÉDIO, NOVO): a regra "região com veto volta à V1.8" não é aplicada pelo código
- Onde: pesquisa/cascata/v19r.py:473-479, :1119-1121; sim.py (nenhuma leitura).
- Evidência: `conferir` grava `{'volta_v18': sorted(volta), 'guarda_ok': guarda_ok}` em V19R_DECISAO.json (:1120); nenhum
  arquivo lê `volta_v18` nem `guarda_ok` (busca no repositório só acha a escrita). Hoje `"volta_v18": [], "guarda_ok": true`.
- Por que é furo: se a conferência refeita (sem o Sul) der veto em alguma região ou guarda falha, a V19R que vai para o SAB_V1
  continua com o tratamento; depende de alguém ler o .md. Ligado ao A1.
- Correção: `sim.aceitos_v19r` tirar as regiões de `volta_v18`; `gravar_v18.trocar` parar sem `guarda_ok`.

### A11 (MÉDIO, NOVO): o registro da prova da V1.9 que vale como trava é de antes do 92d4c23
- Onde: rotinas/gravacao/GRAVAR_V19.md:3; rotinas/conferencia/logs/v19d_prova.txt:1-2; registro/AUDITORIA_PROJETO.md:29.
- Evidência: a única linha "PROVA V1.9 (V19R) diária: OK" é de 11/12 17:49, rodada no commit 3af99ed (log :2), quando a V19R
  tinha `ids = v3_u0b` com o Sul. O 92d4c23 (20h03) mudou para `v4_sem_sul`; a nova `v19d_prova` está pendente. A linha não
  diz o `ids` nem o commit da V19R comparada.
- Por que é furo: a trava combinada ("o v19d_prova precisa dar OK em GRAVAR_V19.md antes de qualquer pode gravar",
  AUDITORIA_PROJETO:29) pode ser cumprida lendo um OK de outra V19R.
- Correção: a linha da prova trazer `ids` e o commit; o texto de "pode gravar" exigir uma prova posterior ao último `v19r_asset` ok.

### A12 (MÉDIO, NOVO): o ramo `claude/tender-maxwell-6ka6dt` do motor (V1.8) desfaria a V1.8/V1.9 se fosse juntado
- Onde: origin/claude/tender-maxwell-6ka6dt: 05b_motor_sab_v1_8_GRAVACAO.py:197, :1489, :992-999; rodar_motor.py:46.
- Evidência: `VERSAO_ALGORITMO = 'V1.8'` e `status_dia` com `if alg != VERSAO_ALGORITMO: return 'precisa_upgrade'` (:1489),
  sem `ALGORITMOS_PROVISORIOS_ACEITOS`; `razao_chuva_c3(mes)` usa só o mês (:992-999), embora o cabeçalho diga "Para 2027, as
  razões são recalculadas com 2022-2026, nunca antes"; o ramo é anterior ao V1.7b/V1.7c e ao disparo das 01h (diff contra a
  main: motor_05b.yml −37 linhas, testes −8). Os hashes do ramo conferem com o SHA256_MOTOR.txt do ramo.
- Por que é furo: juntado, o motor refaria na noite seguinte os 327 dias V1.9 (e os da diária) com a conta do motor V1.8, que
  não é a da V19R, e voltaria ao cron das 23h07.
- Correção: fechar ou marcar o ramo como obsoleto. Não conferido se há PR aberto (gh api sem acesso nesta sessão).

### A13 (MÉDIO, já declarado no registro): o Sul saiu da V19R depois de ver o resultado
- Onde: 92d4c23, sim.py:453-466; registro/SAB_V2_DECISOES.md:3; V19R_DECISAO.md:132-135, :156-159.
- Evidência: `FORA_V19R = (('solo', 'Sul'),)`; os números citados conferem (Sul, SMAP L3, 124 pontos: só L2 MAE 0,0810 → 0,0781
  m³/m³ "melhora", p 0,036; as outras 7 linhas não inferior ou neutro). É escolha feita depois de ver os dados (regra 5),
  declarada como desvio e no sentido conservador (volta à V1.8). O filtro é aplicado em todos os leitores da lista
  (sim.py:387, :408, :629; v19r.py:1332; v18_diario.py:109 lê `aux['rev']['aceitos']` já filtrado).
- Status: declarado; sem correção de código a fazer. Registrar no D38/D37 como "decisão vista".

### Baixos
- **B1 (NOVO)** v18_diario.py:140: `maior_dif` troca `None` por `0.0` (`v if v is not None else 0.0`); banda toda mascarada de um
  lado passa como igual na prova, no "mudou" e na conferência da diária. Correção: `None` = falha.
- **B2 (NOVO)** v18_diario.py:259-261 com sim/montar_aux :94: se todos os dias novos caírem em `parar`, `montar_aux(ee, [], ...)`
  faz `max()` de lista vazia e a rodada quebra. Correção: sair com aviso quando `validos_` vazio.
- **B3 (NOVO)** v18_diario.py:207-213, :277-279: dia que "mudou depois da cópia" nunca é refeito (o BACKUP_D não é sobrescrito e
  a DIARIA mantém o dia com o mesmo `ids`); fica V1.7 e a mensagem se repete todo dia. Hoje improvável (o motor não refaz dia
  ERA5 V1.7: 05b:1409-1411). Correção: apagar cópia e dia da DIARIA quando "mudou".
- **B4 (NOVO)** fila.py:907, :1059-1062: `motor_v17_pronto` exige todos os ERA5 de 2026 em `V1.7`; com 327 dias V1.8 as rodadas
  1–4 da K26 (2026) ficam bloqueadas para sempre ("o motor V1.7 ainda não regravou 2026").
- **B5 (JÁ CONHECIDO, item "Fila")** fila.py:488-493: `v18d_prova` depende de `v18d_ensaio` sem `depois_de_ok` e `v18d_rodar` não
  depende de nada (nem da prova). As tarefas da V1.9 têm `depois_de_ok` ✅, mas `v19d_rodar` não depende da `v19d_prova` (:606-609).
- **B6 (NOVO)** Testes que não rodam na CI: `gravar_v18.sintetico` só com `GRAVAR_SINTETICO=1` (:414) e
  `teste_virada_ano.py` não estão em nenhum workflow (busca em .github/workflows). O de `v18_diario` roda no começo de cada
  execução (:326) ✅. Rodei os três sintéticos de gravação aqui: passaram.
- **B7 (NOVO, declarado no código)** 05b:810-813 × :1149: vento ERA5 pela norma das componentes médias do dia (subestima em dia
  de direção variável, "limitação conhecida") e vento GFS pela média das velocidades horárias; os dois × 0,748 (10 m → 2 m,
  correto pela FAO-56). Dias ERA5 e GFS não são comparáveis no vento; o fator NE × 0,825 da V1.8 foi ajustado em cima disso.
- **B8 (NOVO, declarado)** 05b:321-322, :929, :944, :1300: precipitação 12–12 UTC no histórico (BR-DWGD) e 00–24 UTC nos dias
  ERA5 e GFS; está na propriedade `janela_chuva_utc`, mas não no aviso ao usuário.
- **B9 (NOVO)** 05b:1556-1570: as âncoras da previsão (`k_et = et_real/et_potencial` dos 15 últimos dias ERA5) misturam
  `et_real` V1.7 com `et_potencial` refeito na V1.8/V1.9 depois da troca.
- **B10 (NOVO)** rotinas/conferencia/cancelar_ee.py:21-22: com prefixo vazio na linha de comando, `startswith('')` cancela todas
  as tarefas ativas (motor e pedidos). A fila passa os prefixos fixos (fila.py:720), então só por uso à mão.
- **B11 (NOVO)** Textos velhos: rodar_motor.py:1 e :5 (23h07, 05b v1_6) e `VERSAO = '2026.12.04'` (:38) depois da mudança de
  11/12; conferencia_gravacao.py:5 e rotina_gravacao.yml:3 ("V1.6 ou V1.7"); encadear.py:5-6 diz "nunca grava no Earth Engine",
  mas encadeia `d39_teste_bandas` e assets do SAB_SIM; o gatilho `autorizado` é só texto não vazio (:126).

### Conferido sem furo
- `destino_sab` (gravar_v18.py:80-84) e `dia_protegido` (05b:556-560): nada de 1961–2025 pode ser escrito por esses caminhos;
  os deletes do v18_diario passam por `S.destino_ok` (só SAB_SIM: :186, :254). Sem `overwrite`/`delete` fora disso.
- Backup SAB_BACKUP_2026_V18: `backup` não sobrescreve (`copyAsset` sem `allowOverwrite`, :188, e pula nomes já copiados,
  :183-184); nenhum outro código escreve nele. Risco oposto: cópia velha nunca é refeita, mas `conferir_backup` (:198-228)
  compara propriedades e valores e bloqueia a troca.
- Troca dos 327 dias e 23 dias GFS: `plano` pula `versao != 'provisoria_era5'` do dias.json (:117-119: 350 dias, 23
  `provisoria_gfs` de 26_11_24 a 26_12_16, último ERA5 26_11_23) e exige o dia atual V1.8 ERA5 (:126). Não toca 1961–2025 nem os
  23 dias. A diária calcula esses 23 dias a partir da cópia feita no dia (BACKUP_D), não da V19R nem do BACKUP_V17 ✅.
- Funções em dobro: nenhuma no nível do módulo em gravar_v18, v18_diario, sim, v19r, fila, encadear, conferencia_gravacao,
  conferir_gravacao_v18 (conferido com `ast`); o v18_diario tem a trava no próprio teste (:317-320).
- `voltar()` restaura certo os dias da troca (cópia inteira, propriedades incluídas; sintético :401-402 passou), com as
  ressalvas A2 e A3.
- Motor (main): SHA-256 dos 8 arquivos confere com SHA256_MOTOR.txt (`sha256sum -c`: todos OK; 05b v1_7b = 394786ca…);
  travas `PROTEGER_HISTORICO = True`, `DATA_LIMITE_PROTECAO = '2025-12-31'`, `SIMULAR = False` (05b:180, :204-205);
  `ALGORITMOS_PROVISORIOS_ACEITOS = (VERSAO_ALGORITMO, 'V1.8', 'V1.9')` (05b:191) e `status_dia` usa a lista (:1409); o teste
  do lançador sai com erro se falhar (teste_rodar_motor.py:52) e roda antes do motor (motor_05b.yml:73-74).
- O que o motor sobrescreve: dias GFS até o último ERA5 (viram ERA5 V1.7), a previsão de cada noite e provisórios ERA5 fora da
  lista aceita; nunca os ERA5 V1.7/V1.8/V1.9 de 2026 (`limite_def` = min(BR-DWGD, 2025-12-31), 05b:418, :455). Sobra de
  `SAB_V1_TMP` só é promovida se for V1.7 (05b:524-526), e só existe para dia que o motor reexporta (GFS→ERA5), que a diária não toca.
- Unidades no motor: precipitação m × 1000; K − 273,15; radiação ERA5 J m⁻² ÷ 10⁶ e GFS W m⁻² × 0,0864 → MJ m⁻² d⁻¹; vento × 0,748;
  evaporação e transpiração × −1000 com `.max(0)` e a troca de bandas do ERA5-Land declarada; umidade 0–100 cm por pesos
  7/21/72 cm; balde GFS em mm (÷ 50 e ÷ 1000) (05b:806-871, :1161-1163, :1268-1269). Tudo bate com a AUDITORIA_UNIDADES.
- Calibração do GFS: pela matriz `SICSB_MATRIZ_GFS_V2` (médias e desvios do SICSB/BR-DWGD × GFS por faixa de prazo,
  05b:1165-1185), ou seja, pelo histórico do próprio SAB, não por dias de 2026; ET real, transpiração e solo dos dias GFS
  ancorados nos 15 últimos dias ERA5 do SAB_V1 (:1556-1570). Confirma a autocomparação do ACERTO (já conhecida).
- Janela do dia: o motor usa a data UTC (05b:332-333), ERA5 `DAILY_AGGR` por dia UTC (:793-799); às 01h BRT (04h UTC) a data é a
  mesma de Brasília.
- Virada no motor: sem ano fixo nas contas e nos nomes (`id_dia`, `_NOME_DIA = ^SAB_\d{4}_...`); nada muda em 01/01/2027 além do A9.
  A fila e o encadeamento leem marcas `dd/mm` com o ano corrigido (encadear.py:52-64; teste_virada_ano.py).

## 2. Status dos já conhecidos desta frente (REVISAO_CONFERENCIAS.md)
| Item | Status | Onde |
|---|---|---|
| V1.9 diária, rodar: pulava dia já na V19R e conferia contra a mesma origem; 23 dias GFS | **Parcialmente corrigido.** Pulo e origem da conta corrigidos (coleções próprias, cópia do dia, `plano_diario`, conferência SAB_V1 = cópia antes de trocar). Conferência final ainda cópia × origem. | v18_diario.py:203-220, :246-256, :277-279 ✅; :285 ❌ |
| V1.9 diária, prova (só 2 dias ERA5) | **Parcialmente.** Refaz sempre ✅; continua 2 dias, mesmo código, k3 por outro caminho (A5). | :41, :183, :185-186 |
| Conferência da gravação (integridade da cópia, não correção) | **Não corrigido** + coluna de versão vazia (A6). | conferir_gravacao_v18.py:66, :75 |
| Fila: `depois_de` sem `depois_de_ok` | **Não corrigido** nas tarefas da V1.8 diária; V1.9 ok, mas sem depender da prova (B5). | fila.py:488-493, :606-609 |
| V19R conferir: duas metades, exceções em silêncio, guarda com qualquer rede | **Não corrigido** (92d4c23 só filtrou o Sul na técnica). | v19r.py:1059, :1074, :1085, :1104, :476-477 |
| Previsão ACERTO = autocomparação; calibração do GFS no motor "não conferida" | **Conferido agora:** GFS calibrado pelo histórico do SAB (SICSB) e ancorado nos últimos dias do SAB_V1. Autocomparação continua. | 05b:1165-1185, :1556-1570 |
| AUDITORIA_UNIDADES (radiação, vento 10→2 m, sinal da evaporação) | **Correto no motor**; vento ERA5 × GFS com cálculos diferentes (B7). | 05b:806-871, :1161-1163 |

## 3. Não consegui abrir ou conferir
- Earth Engine (proibido nesta auditoria): se `SAB_BACKUP_2026_V17D`, `SAB_BACKUP_2026_V18` e `SAB_SIM/V19RD` já existem; o
  `ids` das imagens atuais da V19R; se há sobra em `SAB_V1_TMP`.
- PRs abertos no sab-motor e no sab-pedidos (gh api sem acesso a estes repositórios nesta sessão: HTTP 403).
- Apps Script em produção (li só `entrega/base_07/automacao_email/apps_script/Codigo.gs` do repositório).
- Matrizes `SICSB_MATRIZ_GFS_V2`, `SICSB_1986_2025`, `SICSB_EQM_1986_2025` (assets): só pelo código que as lê.
- AUDITORIA_E3_D39.md: lida por busca; nada desta frente.

## 4. Conferência das fontes (aberto na hora)
- ✅ gravar_v18.py:46 (ID_OK 2026), :70-77, :80-84, :111-130, :114, :120-122, :126, :183-188, :198-228, :258-293, :280, :296-308, :414
- ✅ v18_diario.py:41, :50-53, :72-75, :94, :140, :153-154, :174-200, :183, :185-186, :203-220, :223-228, :242, :259-261, :277-289, :317-320, :326
- ✅ sim.py:67, :85-88, :176-181, :387, :408, :453-466, :477-486, :489-494, :629, :645
- ✅ v19r.py:36 (CORTE 2026-11-30), :473-479, :1059, :1074, :1085, :1104, :1119-1121, :1331-1332
- ✅ conferir_gravacao_v18.py:38-42, :66, :75; resultados_gravacao_v18/CONFERENCIA.csv (327 linhas com `algoritmo` vazio)
- ✅ conferencia_gravacao.py:5, :19, :47-50, :57-58; rotinas/estado/gravacao.json na origin/main (08/12 02:44, falhou com 'V1.8')
- ✅ fila.py:488-493, :509-512, :588-609, :720, :752-753, :896-897, :907, :1059-1062, :1082-1083
- ✅ rotina_conferencia.yml:27; rotina_gravacao.yml:3, :10; rotina_encadear.yml:9
- ✅ encadear.py:5-6, :52-64, :122-126; encadeamento.json (última regra: d39_teste_bandas, autorizado 11/12 20h22)
- ✅ cancelar_ee.py:21-22, :44
- ✅ GRAVAR_V18.md (04/12: 327 trocados, backup 352 conferido); GRAVAR_V19.md:3 (PROVA OK 11/12 17:49); logs/v19d_prova.txt:1-2 (commit 3af99ed)
- ✅ AUTORIZACAO_GRAVAR_V18.txt:1 ("pode gravar"); nenhum AUTORIZACAO_*V19* em `git log --all`
- ✅ estado_gravar_v18.json (trocados 327, backup_ok true); fila_estado_v19r_asset_…_v19d_prova.json (v19r_asset rodando desde 11/12 20:04)
- ✅ pesquisa/resultados_cascata/dias.json (350 dias; 23 provisoria_gfs 26_11_24 a 26_12_16; último ERA5 26_11_23)
- ✅ V19R_TRATAMENTOS.json (aceitos: solo Sudeste e Sul); V19R_DECISAO.json (volta_v18 [], guarda_ok true); V19R_DECISAO.md:132-135, :156-159
- ✅ git show 92d4c23 (sim.py, v19r.py, v18_diario.py; 8 arquivos)
- ✅ sab-motor main: SHA256_MOTOR.txt (sha256sum -c, 8 OK); rodar_motor.py:1, :5, :38, :40, :62-72; 05b:175, :180, :190-191, :204-205, :321-322, :332-333, :415-418, :455, :524-547, :556-560, :793-871, :810-813, :1149, :1161-1185, :1268-1269, :1398-1415, :1556-1570, :1597-1636
- ✅ motor_05b.yml:8-12, :18, :48-50, :73-74; testes/teste_rodar_motor.py:29-36, :52
- ✅ origin/claude/tender-maxwell-6ka6dt: 05b_motor_sab_v1_8_GRAVACAO.py:197, :992-999, :1489; rodar_motor.py:46; SHA do ramo confere
- ✅ entrega/base_07/automacao_email/apps_script/Codigo.gs (`dispararMotorDiario`, ref main, modo gravar)
- ❌ Earth Engine (assets e tarefas) e PRs abertos: não conferidos (ver seção 3)
