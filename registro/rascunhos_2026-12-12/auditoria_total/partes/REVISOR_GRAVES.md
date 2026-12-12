# Revisor separado: tentativa de derrubar os 13 achados graves (auditoria só leitura, 12/12/2026)

Base: sab-pedidos `validacoes-2` @ 4cadc24 (nada alterado; `git status` limpo; outros ramos só por `git show`), `origin/main`
@ 51a466ff; sab-motor `main` @ dc37e5e. Nada rodado no Earth Engine, nenhum gh api de escrita. Única conta feita aqui:
reclassificação local do `U_quadro.csv` com as margens 0,005 e 0,01 (função `classificar` do d38.py, só em memória).

Resumo: dos 13, **6 continuam ALTO** (A1, N2, C-A1, D-01, E-A3, e N2 só na parte da regra P1 × P2), **7 descem para MÉDIO**
(N1, C-A2, C-A3, C-A4, E-A1, E-A2, E-A4). Nenhum sobe para crítico; nenhum médio (A4, A9, E-M6) sobe para alto.
Dois achados mudam de natureza depois de abertos: o **N1** (o "Sul sem fator" do D37 foi dado como superado no registro em
10/12; o código segue a decisão nova, o protocolo é que não foi emendado; e o fator do Sul entra **uma vez só**, não duas) e o
**E-A4** (o candidato "× 1/0,941" da V19R está errado no rótulo, mas não foi escolhido e já estava registrado na nota de 11/12 09h45).

---

## 1. Achado por achado

### A1 — troca da V1.9 não confere que a SAB_SIM/V19R está pronta e é a aprovada — ✅ CONFERE · **ALTO** · NOVO
- `gravar_v18.py:114` `v18 = set(listar(ee, V18S))` e `:120` `if x['id'] not in v18: pular.append(... 'falta no SAB_SIM/...')`:
  `plano` só olha o nome; não lê `ids`. `trocar` (`:258`) copia em `:280` `ee.data.copyAsset(f'{V18S}/{x["id"]}', destino_sab(...), True)`
  e em seguida tira `ids` das propriedades (`MARCAS_SIM`, `:43`), então depois da troca nem o SAB_V1 guarda qual V19R foi copiada.
- `fila.py:591-593` `gravar_v19_backup` sem `depois_de`; `:598-601` `gravar_v19` só depende de `gravar_v19_conferir_backup`.
  Nenhuma tarefa de gravação depende de `v19r_asset`/`v19r_conferir`/`v19r_tecnica`/`v19d_prova`.
- `rotina_conferencia.yml:27` `group: rotina-conferencia-${{ github.ref_name }}-${{ inputs.so }}`: cadeias diferentes rodam juntas.
- `sim.py:645` `apagar_antigos(ee, col)` no começo da reexportação (`:477-486`: apaga tudo que não tem `ids = v4_sem_sul`).
  Estado no repositório: `v19r_asset` "rodando" desde 11/12 20:04 (`fila_estado_v19r_asset_v19r_conferir_v19r_tecnica_v19d_prova.json`).
- Tentativa de derrubar: a única trava é `AUTORIZACAO_GRAVAR_V19.txt` ("pode gravar") + backup conferido; o motor main já aceita
  V1.9. Não derruba: (i) como a reexportação já começou, as imagens `v3_u0b` (com o Sul) já devem ter sido apagadas, então o
  risco hoje é **troca parcial** (dias faltantes saem como "falta", rodada termina 0, `conferencia_v19_gravada` compara com a
  mesma V19R e dá IGUAL); (ii) se a V19R for refeita de novo (A10: veto ou guarda falha não são lidos por ninguém), a troca
  grava a versão errada sem perceber; (iii) a trava humana combinada no registro ("v19d_prova OK antes do pode gravar") pode ser
  cumprida pela linha OK de 11/12 17:49, que é de antes do 92d4c23 (A11).
- Gravidade: ALTO. Não é crítico porque depende de o "pode gravar" ser dado na hora errada; vira crítico se o A11 não for
  corrigido junto (a trava humana pode ser satisfeita por um OK velho).
- Correção da frente: certa no essencial. Ajustes: (1) em `plano`, ler `ids` de cada imagem da V19R **antes** de copiar
  (depois da cópia ele some) e exigir `ids == sim.ids_ok(V18S)`; (2) exigir a contagem esperada (`len(trocar) == 327`, ou o
  número do ensaio aprovado) e **parar** se faltar dia, em vez de pular e sair 0; (3) `gravar_v19_backup` com
  `depois_de: ['v19r_conferir','v19r_tecnica','v19d_prova']` e `depois_de_ok: True` — o `situacao_dep` (fila.py:804-818) já
  procura nas outras cadeias e trata "pendente sem horário" como o mais novo, então hoje isso seguraria; mas precisa do
  conserto do D-02 (dependência "ok" velha); (4) `trocar` parar sem `guarda_ok` e com `volta_v18` não vazio (A10); (5) gravar
  `ids` e commit da V19R na linha do GRAVAR_V19.md.

### N1 — "em 2026, também o Sul sem fator (λ = 0)" do D37 não está no P1/P2 — ⚠️ CONFERE EM PARTE · **MÉDIO** · NOVO
- Confere: `PROTOCOLO_D37_APROVACAO_SAB_V2.md:20` define o SAB_V2 com "em 2026, também o Sul sem fator (λ = 0)".
  `d24_automaticas.py:269` `x0 = np.where((DIAS.year == 2026)[None, :], sab, x0c)`; `:271` `raz = ... A.RAZAO[k].get(r, 1.0)`;
  `:272` `x1 = x0 * raz[...]`; `d17_analise.py:30-36` RAZAO com o Sul (ex.: `:33` `5: {... 'Sul': 1.1449}`).
  `d37_aprovacao.py:947` `F2w = (0.5 * X1 + 0.5 * F2)` e `:948` `V2 = x7reg(E, F2w, ...)`: o Sul leva o fator no "atual" e no V2.
- Não confere como furo de decisão: `registro/SAB_V2_DECISOES.md:19` (10/12 05h30) e `:78` riscam a "precipitação do Sul
  λ = 0" como **SUPERADA** ("na V1.9 original nenhuma região entrou e o Sul voltou ao fator da V1.8"). O SAB_V2 de 2026 hoje
  parte da V19R, que mantém o fator do Sul. O código do P1 avalia, portanto, o candidato **coerente com a decisão em vigor**;
  o que ficou errado é o texto: o D37:20 nunca foi emendado e a linha `SAB_V2_DECISOES.md:194` ainda diz que o P1 decide
  "Sul λ = 0". O P2 é 1961–2025 (não tem 2026); só o P2A tem 2026.
- **V1.7 ou V1.8 no `sab` de 2026?** V1.7. O D24 extraiu os pixels em `d24_pixels` de 01/12 09:36 a 09:46
  (`fila_estado_d24_dados_d24_pixels_d24_analise.json`); a V1.8 só foi gravada em 04/12 16:40 (`GRAVAR_V18.md:6`); o cabeçalho
  de `d17_pixels.py:3` diz "2026 = só os dias ERA5 gravados pela V1.7"; `um_lote` não refaz npz já existente. Logo
  `X1(2026) = V1.7 × RAZAO` ≈ V1.8: o fator do Sul entra **uma vez**, não duas.
- Gravidade: MÉDIO (protocolo × registro × código desalinhados; a leitura de "P1 2026" como teste do λ = 0 seria errada, mas
  nenhuma decisão em vigor depende do λ = 0).
- Correção: **não** refazer P1 com RAZAO = 1 no Sul (isso testaria uma decisão já superada). Emenda ao D37 declarando que o
  SAB_V2 de 2026 segue a V19R (Sul com o fator da V1.8, decisão de 10/12) e que o P1 2026 avaliou isso; corrigir
  `SAB_V2_DECISOES.md:194`. Se o responsável quiser ainda o λ = 0, rodar como sensibilidade marcada "depois do resultado".

### N2 — regra "só no P1 e sem melhora no P2 fica só para 2026" (D37 §4) não implementada; período P1 '2000–2026' — ⚠️ CONFERE EM PARTE · **ALTO** (regra) · NOVO (regra) / JÁ CONHECIDO (anos do X7reg)
- Confere a regra: `PROTOCOLO_D37:64-65` "Uma correção que só foi medida sobre a base ERA5-Land (P1) e não melhora no P2 fica
  só para 2026 e a previsão, não para o histórico." `recomendar()` (`d37_aprovacao.py:434-448`) não cruza P1 com P2; o d38.py
  também não (grep de 'P1'/'P2' só acha os testes sintéticos, `:602-604`). No D38 as linhas do P1 de histórico dizem
  "executar" (NAO_INFERIORIDADE:26 "2000–2012 … executar com aviso", :31 "2013–2025 … executar com aviso onde não há veto",
  :41 "2000–2026 … executar onde não há veto") enquanto **todas** as linhas do P2 dizem "tratar individualmente" (:51-62).
  Pela regra do D37 a precipitação do histórico 2000–2025 ficaria só para 2026; o D38 não diz isso. Agravante: a emenda do
  D38 (`PROTOCOLO_D38_TRATAMENTOS.md:204`, item g) diz "Não se juntam: … P1 × P2 × P2A", sem dizer que isso suspende o
  §4 do D37.
- Confere em parte o "fora do protocolo": o período 2000–2026 é o vão do P1 em `PROTOCOLO_D37:33` e aparece como "os mesmos
  períodos (2000–2012, 2013–2025, 2026, 2000–2026)" na emenda 10 (`:360`, 07/12 10h05); só não está na lista de estratos do
  §3 (`:51`). O problema real é o que a REVISAO já disse: o X7reg foi ajustado em 2000–2012 (`:948`, `DIAS.year <= 2012`) e
  esses anos entram no 2000–2026 (REVISAO_CONFERENCIAS §1c, P1).
- Gravidade: ALTO na regra (o D38 mostra "executar" para o histórico com base só no P1). O período 2000–2026: médio/já conhecido.
- Correção: certa. Implementar a regra P1 × P2 no D38 (texto e código), com emenda declarando a relação com o item g;
  marcar o 2000–2026 como descritivo (não decide); contar só 2013–2025 e 2026 como fora da amostra do X7reg.

### C-A1 — D8 mede o erro na faixa de prazo deslocada — ✅ CONFERE · **ALTO** · NOVO
- `origin/main:rotinas/previsao/d8_analise.py:43-44` `faixa(prazo)`: `'L1' if prazo <= 1 ...`; `:128-129`
  `f['prazo'] = (data − emissao).days` e `f = f[f.prazo >= 1]`; `:198` `groupby(['faixa', 'regiao'])` (sem mês).
- Motor: `05b_motor_sab_v1_7b_GRAVACAO.py:1040-1043` `prazo_L` = dia que termina 24·L h depois da rodada; `:1045-1056`
  `faixa_prazo`: L ≤ 1 → L1, ≤ 5 → L2a5…
- Conferido na fotografia real `origin/main:rotinas/resultados/previsao/fotografias/2026-12-11.csv.gz` (coluna `faixa_prazo`,
  rodada 10/12 00Z): 11/12 = L2a5, 12/12 = L2a5, 15/12 = L6a10, 20/12 = L11a15. No D8: 11/12 tem prazo 0 (fora), 12/12 → "L1",
  15/12 → "L2a5", 20/12 → "L6a10". A tabela fica adiantada uma faixa (e o L1 do D8 nunca é o L1 do motor). O protocolo
  (`origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:35-36` e `:60`) manda usar a faixa **do motor** e "só no mês do calendário".
- Tentativa de derrubar: o D8 ainda não decidiu nada (RESULTADOS_D8: 8 dias-alvo, "nada é decidido") e o motor não lê o
  `fatores.csv` (grep no sab-motor sem nada). Não derruba: a decisão "sai sozinha" pelo workflow
  (`origin/main:.github/workflows/rotina_previsao.yml:53-56`) e sairia na faixa errada com certeza.
- Gravidade: ALTO (decisão errada certa quando sair; ainda sem efeito no banco).
- Correção: certa, com um detalhe: a coluna na fotografia chama-se `faixa_prazo` (não `Faixa_Prazo_GFS`, que é o nome da
  propriedade no asset). Ler `faixa_prazo` e `rodada_gfs_ms`; agrupar por variável × faixa × região × mês.

### C-A2 — cache R1 da D8 nunca relido — ✅ CONFERE · **MÉDIO** · NOVO
- `origin/main:d8_analise.py:93-117` só lê o que `falta` (arquivo ausente); `:123-127` filtra pela moda de `versao_algoritmo`.
  Conferido: `d8_referencia/2026-11-16`, `-11-23`, `-11-24`, `-12-02` têm 706 linhas `V1.7`; os dias até 23/11 estão V1.8 no
  SAB_V1 desde 04/12 16:40. O protocolo (`:38-40`) manda reler na versão em vigor.
- Por que desce: hoje todos os 17 dias do cache são V1.7 e a moda não descarta nada; 8 dos dias (16–23/11) estão errados
  (V1.7 em vez de V1.8), mas não há decisão ainda. Vira alto quando a V1.9 for gravada antes da decisão: os dias novos sairão
  V1.9, a moda vira e descarta os antigos em silêncio.
- Correção: certa (reler sempre, ou invalidar quando a versão no SAB_V1 mudar; contar os dias descartados).

### C-A3 — capa congela a partir de 1/6/2027 — ✅ CONFERE · **MÉDIO** · NOVO
- `capa_anomalia.py:234` `col26 = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-06-01')`; `:236-241` último dia
  não-GFS e previsão saem dessa coleção. A rotina roda do `validacoes-2` (`origin/main:.github/workflows/rotina_capa.yml:26`).
- Por que desce: falha em ~5,5 meses, é visível (o `resumo.json` leva `janelas.ultimos30.inicio/fim`, então a página mostra a
  data parada), não toca SAB_V1 nem a decisão do V2; conserto de uma linha.
- Correção: certa (fim = hoje + 16 dias, ou sem fim; teste que falhe se `fim_obs` ficar > 15 dias atrás).

### C-A4 — textos públicos dizem que a V1.8 não foi gravada — ✅ CONFERE · **MÉDIO** · NOVO
- `Formulario_modelo.html:700` "A V1.8, correção de 2026 em avaliação e ainda não gravada"; `:970` "a precipitação ainda não
  tem a correção por região"; `:680` chama a V1.7 de "versão em uso"; `capa_anomalia.py:262-263` (aviso do resumo.json) e o
  `pesquisa/dados/capa_anomalia/resumo.json` publicado em 11/12 20:05 com o mesmo aviso, sobre a janela 04/11–03/12, metade
  dela V1.8; `sab_pedido.py:315` "a correcao esta em teste e, quando gravada, aparece em Versao_Algoritmo".
- Nota: `Formulario_modelo.html` e `capa_anomalia.py` não existem na `origin/main`; a página lê do `validacoes-2`.
- Por que desce: o dado entregue está certo e traz `Versao_Algoritmo`; o erro é de texto para o usuário (pela régua, "baixo =
  texto"; fica médio por ser público e por levar o usuário a decidir com informação errada).
- Correção: certa; melhor gerar o aviso a partir do inventário (versões presentes na janela) do que trocar por outro texto fixo,
  porque a V1.9 vai desatualizá-lo de novo.

### D-01 — tarefas com `depois_de` sem `depois_de_ok` — ✅ CONFERE · **ALTO** · JÁ CONHECIDO, NÃO CORRIGIDO
- `fila.py:888` `falta = [x for x in antes if sit[x] not in ('ok', 'falhou')]`; `:892` `if falhou and t.get('depois_de_ok')`.
  Contagem refeita agora: 80 tarefas com `depois_de`, **34 sem** `depois_de_ok` (bate com a frente). Exemplos no trecho
  `:629-709`: d37_p2, d37_m1_analise, d37_u_analise, d37_t5, d37_t4, d37_e13, d37_s. `testes/teste_fila.py:59`
  `'depois_de: anterior falhou também libera'` consagra o comportamento.
- Já aconteceu (d37_s ok sobre d37_s_extrair falhou, 07/12), refeito em 09/12. Está na REVISAO ("Fila", fila.py:642, :702).
- Gravidade: ALTO mantido (análises que alimentam o D38 podem sair "ok" sobre extração falha; a fase 2 vai rodar de novo).
- Correção: certa; o teste deve varrer o TAREFAS real.

### E-A1 — "B1 reavaliado" com os números antigos — ✅ CONFERE · **MÉDIO** · NOVO em parte
- `AUDITORIA_PROJETO.md:28` e `CONTINUAR_AQUI.md:91` dão "U2 0,070 → 0,058 … executar onde não há veto (Norte e muito úmido)"
  = NAO_INFERIORIDADE:17 (HIST_quadro) e :21 (LOCAL_quadro). O `U_quadro` novo dá :83 U2 0,058 → 0,052 (p Holm 0,140,
  não inferior, "executar com aviso onde não há veto", mais vetos) e :84 U1 0,057 → 0,049 (p 0,016, melhora).
- Por que desce: a linha que vale do registro, `SAB_V2_DECISOES.md:166` (B1), já diz "REAVALIAR … COM O U_quadro.csv NOVO",
  traz os números novos e marca o 0,070 → 0,058 como "superado". Ficaram velhos só o diário de bordo e o CONTINUAR.
  O uso de U1/U2 antigos no D38 é o ponto 1 da REVISAO.
- Correção: certa (nota em AUDITORIA:28 e CONTINUAR:91 apontando para NAO_INFERIORIDADE:83-85 e para o B1).

### E-A2 — teste de bandas com 248; forma registrada até 496 — ✅ CONFERE · **MÉDIO** · NOVO
- `PADRAO_NOMES_SAB_V2.md:100` (decidido 11/12 ~19h30) e `:109-110` "16 bandas guardadas × até 31 dias = até 496 bandas";
  `d39_teste_bandas.py:9` "UMA imagem com 248 bandas (8 x 31)"; `:181` "CABE: 248 bandas gravadas…". Também é 10 × 10 pixels
  (`:7-8`), então não testa o tamanho da imagem da grade inteira.
- Por que desce: 248 é a forma da **fase 1** do D39 (8 variáveis, `:7`), não um erro de conta; nada é gravado fora do teste e
  há plano B escrito. O risco é ler "CABE" como prova da forma final.
- Correção: certa; acrescentar: registrar antes de ler o resultado que o teste vale para 8 × 31 em 10 × 10 pixels e que a forma
  16 × 31 na grade inteira fica "não testada".

### E-A3 — M7reg na grade muda no sentido oposto e a conferência de direção não existe — ✅ CONFERE · **ALTO** · NOVO em parte
- `m7reg_sim.py:25-26` promete "confere com a tabela da emenda 7 (mesma direção da mudança por região)"; `parte_relatorio()`
  (`:633-662`) só calcula médias e escreve a tabela; grep de "direç" só acha a linha 26. `M7REG_SIM.md:7-11` (10/12 23:47):
  Norte −0,2%, CO −0,3%, SE −4,8%, Sul −3,6%. `COMPARATIVO_TRATAMENTOS_2026-12-04.md:34-36`: mediana do pixel-mês Norte +2,0,
  CO +0,8, SE +1,3, Sul +4,3 mm/mês; bacias de 2026 no mesmo sentido.
- Tentativa de derrubar: as duas medidas não são a mesma (mediana do pixel-mês na metade de conferência × média de todos os
  pixels em 2026 jan–nov), então o sinal pode diferir sem erro. Não derruba: ninguém leu nem explicou, o critério prometido não
  roda, e o D37:21 diz "o M7reg entra no lugar quando a conferência dele terminar" — o relatório "terminou" e pode ser lido
  como liberação (`SAB_V2_DECISOES.md:85` "entrar no V2 depende do relatório"; `:202` "se o M7reg entra no V2").
- Gravidade: ALTO (escoamento do V2 nunca medido contra vazão, com sinal contrário ao teste local). Já conhecido em parte
  (REVISAO ponto 7, autocomparação/sem teste contra vazão); novo: o sinal invertido e a conferência inexistente.
- Correção: certa; o mais seguro é tirar o M7reg da A2 até o teste contra vazão (REVISAO ponto 7) e registrar a leitura do
  M7REG_SIM com a comparação de direção na **mesma estatística** (mediana do pixel-mês) e no mesmo período.

### E-A4 — radiação Norte × 0,941 "decidida", V1.8 gravada com rs λ = 0 — ⚠️ CONFERE EM PARTE · **MÉDIO** · JÁ CONHECIDO em boa parte
- Confere: `SAB_V2_DECISOES.md:79` "radiação solar | Norte × 0,941 (D6) | … | 30/11"; `:81` ETo "N × 0,928, NE × 0,923";
  `CLAUDE.md:75` "radiação N × 0,941"; `PROTOCOLO_D35_EVIDENCIAS.md:603-604`; `V18E_DECISAO.json` rs λ = 0 em todas as
  regiões e climas; `sim.py:274` `b['rs'] = b['rs'].multiply(aux['f_rs'].subtract(1).multiply(L['rs']).add(1))` → fator 1.
  O caminho E2 (`sim.py:198`, × f_rs cheio) não é usado na V18S.
- Contribuição do coordenador, conferida: `v19r.py:51` `FATOR_V18 = {('rs', 'Norte'): S.FATOR_RS['Norte'], ...}` (0,941,
  `sim.py:52`); `:584-587` acrescenta `('mult', F ** (mu - 1))` para μ ∈ {0,5; 0} = × 1,031 e × 1,063 — "desfaz" um fator que a
  V18S não aplicou. **Não foi escolhido:** `V19R_REVISAO.md:133` (rs, Norte, úmido) escolheu "escala linear (× 0,944)" em L1 e
  "metade da escala (× 0,976)" em L2, e não entrou (L1: MAE não melhora); as outras células do rs Norte ficam na V1.8 ou com
  menos de 10 estações; `V19R_TRATAMENTOS.json` só aceita solo SE e Sul. O vento NE (`L['u2'] = 1`, fator aplicado) está
  certo. E mais: **isso já está registrado** — `SAB_VERSOES_V1_A_V2_2026-12-07.md:249-258` (nota de 11/12 09h45) diz que a V1.8
  gravada não tem o × 0,941, que os candidatos foram × 1,031 e × 1,063 e que nenhum entrou, e lista como não corrigidos a
  emenda 12, o `FATOR_V18` e a tabela A2.
- Achado lateral útil: a escala linear da V19R no Norte úmido saiu × 0,944, praticamente o × 0,941 do D6, sobre a V18S sem
  o fator; as estações continuam pedindo a correção da radiação do Norte (§6 do D38).
- Gravidade: MÉDIO. A V19R não foi afetada; o que fica é a tabela A2 e o CLAUDE.md levando ao SAB_V2 fatores de radiação e
  ETo que não estão em nenhum dado gravado (risco ao montar o V2). Novo de fato: só a ETo N/NE da A2 e as "duas V1.8"
  (ramo do motor não juntado, já no A12 da frente A).
- Correção: certa (nota de emenda na A2:79/81 e no CLAUDE.md:75); acrescentar: tirar `('rs','Norte')` do `FATOR_V18` ou
  rotular o candidato como "× 1/0,941 (a V18S não tem o fator)" se a V19R for refeita.

## 2. Médios que poderiam subir

- **A4 (V1.9 diária para antes de gravar)** — ✅ confere: `v18_diario.py:51` `BACKUP_D = .../SAB_BACKUP_2026_V17D` fora do
  SAB_SIM; `:242` `S.garantir(ee, BACKUP_D, ...)`; `sim.py:85-88` `destino_ok` recusa fora do SAB_SIM; `ensaio` engole
  (`:153-154` `except Exception: return {}`). Fica **MÉDIO**: falha fechada (nada é gravado). Efeito colateral: depois da troca,
  os dias a partir de 24/11 ficam V1.7 ao lado de V1.9 até alguém consertar, como hoje com a V1.8.
- **A9 (virada para 2027)** — ✅ confere: `gravar_v18.py:46` `ID_OK = ^SAB_2026_...`; `v18_diario.py:72-75` manda o resto para
  `fora`; `sim.py:67` `T.diario_preserva(f_mes, 2026)`; `:177` `ee.Date.fromYMD(2026, mes, 1)`. Fica **MÉDIO** (a trava segura
  e o dado de 2027 será o V1.7 do motor, não um dado errado), mas é **urgente**: em 19 dias o SAB_V1 passa de V1.8/V1.9 (31/12)
  para V1.7 (01/01) sem decisão registrada e com os avisos públicos (C-A4) já errados. Precisa de decisão antes de 01/01.
- **E-M6 (margem 0,005 depois do U_quadro)** — ✅ confere: `U_quadro.csv` por estrato no commit 2dddabf4 (09/12 12:32 UTC =
  09:32 BRT); margem no a7d9fa73 (12:52 UTC = 09:52 BRT); `PROTOCOLO_D38:180` "sem ver número por estrato". Reclassifiquei as
  66 linhas de |viés| e ubRMSE do `U_quadro.csv` com `classificar` do d38.py: **0 mudam** entre 0,005 e 0,01. Fica **MÉDIO**
  (frase falsa sobre regra 5, sem efeito); pode até ser baixo.

## 3. O que não deu para conferir
- Earth Engine: se a V19R já está completa com `v4_sem_sul`, se `SAB_BACKUP_2026_V17D` existe (A4), e o asset de onde o D24
  leu 2026 (só pelas datas da fila e pelo cabeçalho do d17_pixels).
- Se o Apps Script em produção usa o `Formulario_modelo.html` do repositório (C-A4).
- Se a fotografia de novembro usava rodada do mesmo dia (o deslocamento do C-A1 pode ser 1 ou 2 dias conforme a rodada;
  conferi só a de 11/12, rodada 10/12 00Z).
- Clone raso: commits a7d9fa73 e 2dddabf4 abertos; histórico anterior a ~1780 commits não.

## 4. Conferência das fontes (aberto agora)
| Citação | Conferida |
|---|---|
| gravar_v18.py:43, :46, :111, :114, :120-122, :258, :262-265, :280-284 | ✅ |
| fila.py:588-609 (gravar_v19_*, v19d_rodar) | ✅ |
| fila.py:804-818 (situacao_dep), :788-799 (_quando), :879-893 (pode), :888, :892 | ✅ |
| fila.py:629-709 (d37_* sem depois_de_ok); contagem 80/34 | ✅ |
| rotina_conferencia.yml:27 | ✅ |
| sim.py:52-53, :64-68, :85-88, :174-178, :198, :248-274, :445-486, :489-494, :498-503, :645 | ✅ |
| fila_estado_v19r_asset_…_v19d_prova.json (v19r_asset rodando 11/12 20:04; v19d_prova pendente) e …_v19r_analise_… (v19d_prova ok 11/12 17:49) | ✅ |
| PROTOCOLO_D37:20, :33, :51-52, :64-65, :360 | ✅ |
| d37_aprovacao.py:434-448, :937-958 (:947, :948, :953), :1073 | ✅ |
| d24_automaticas.py:115-131, :249-274 (:269, :271, :272) | ✅ |
| d17_analise.py:30-36 (:33 Sul 1.1449); d17_pixels.py:3, :80-89 | ✅ |
| d35_tratamentos.py:216-242 (carregar) | ✅ |
| fila_estado_d24_dados_d24_pixels_d24_analise.json (01/12 09:36–09:46); GRAVAR_V18.md:6 (04/12 16:40) | ✅ |
| SAB_V2_DECISOES.md:19, :78, :79, :81, :85, :166, :174, :194, :202 | ✅ |
| PROTOCOLO_D38_TRATAMENTOS.md:176-182, :196-212 (item g :204) | ✅ |
| NAO_INFERIORIDADE.md:17, :21, :26, :31, :37-41, :51-62, :83, :84, :85 | ✅ |
| d38.py:25-35, :88-112, :602-604 | ✅ |
| V18E_DECISAO.json (pr λ 1; rs λ 0; u2 λ 1) | ✅ |
| origin/main d8_analise.py:1-33, :43-44, :85-131 (:93-117, :123-127, :128-129), :193-205 (:198), :294 | ✅ |
| origin/main PROTOCOLO_D8:3, :30-40, :58-62 | ✅ |
| origin/main fotografias/2026-12-11.csv.gz (faixa_prazo × data, rodada 10/12 00Z) | ✅ |
| origin/main d8_referencia 2026-11-16, -11-23, -11-24, -12-02 (todos V1.7) | ✅ |
| origin/main RESULTADOS_D8.md (8 dias-alvo, nada decidido); rotina_previsao.yml:50-56 | ✅ |
| sab-motor 05b_v1_7b:1040-1056, :1615-1625 | ✅ |
| sab-motor: nenhum .py lê fatores.csv / resultados_d8 | ✅ |
| capa_anomalia.py:38-42, :234-243, :258-263, :278, :307 | ✅ |
| pesquisa/dados/capa_anomalia/resumo.json (gerado 11/12 20:05, aviso V1.8, janela 04/11–03/12) | ✅ |
| origin/main rotina_capa.yml:26, :46 (roda do validacoes-2) | ✅ |
| Formulario_modelo.html:680, :700, :970 | ✅ |
| sab_pedido.py:315 | ✅ |
| Formulario_modelo.html e capa_anomalia.py na origin/main | ❌ não existem lá (só no validacoes-2) |
| testes/teste_fila.py:55-62 (:59) | ✅ |
| AUDITORIA_PROJETO.md:28; CONTINUAR_AQUI.md:91 | ✅ |
| PADRAO_NOMES_SAB_V2.md:100, :109-110 | ✅ |
| d39_teste_bandas.py:1-20 (:7-9), :175-181 | ✅ |
| m7reg_sim.py:20-26, :630-665; grep "direç" (só :26) | ✅ |
| M7REG_SIM.md:1-11 | ✅ |
| COMPARATIVO_TRATAMENTOS_2026-12-04.md:30-37 (:34-36) | ✅ |
| CLAUDE.md:75 | ✅ |
| PROTOCOLO_D35_EVIDENCIAS.md:603-604 | ✅ |
| v19r.py:51, :575-588 (:584-587) | ✅ |
| V19R_TRATAMENTOS.json (aceitos: solo SE e Sul); V19R_REVISAO.md:123-145 (:133 rs Norte úmido) | ✅ |
| SAB_VERSOES_V1_A_V2_2026-12-07.md:138, :247-258 (nota 11/12 09h45) | ✅ |
| v18_diario.py:48-53, :70-76, :148-158, :236-246, :285-290 | ✅ |
| commits a7d9fa73 (09/12 12:52 UTC) e 2dddabf4 (09/12 12:32 UTC, U_quadro.csv por estrato) | ✅ |
| U_quadro.csv reclassificado com 0,005 × 0,01 (0 de 66 linhas mudam) | ✅ |
| Earth Engine (assets e ids da V19R) | ❌ não conferido (proibido nesta auditoria) |

## 5. Tabela final

| Achado | Veredito | Gravidade da frente | Gravidade final | Novo? | Correção da frente |
|---|---|---|---|---|---|
| A1 troca V1.9 sem conferir a V19R | ✅ confere | ALTO | **ALTO** (crítico se o A11 não for corrigido junto) | NOVO | certa, + ler `ids` antes de copiar, parar se faltar dia, D-02 |
| N1 "Sul λ = 0" fora do P1/P2 | ⚠️ em parte (superado no registro em 10/12; fator do Sul entra 1 vez, `sab` 2026 = V1.7) | ALTO | **MÉDIO** | NOVO | outra: emenda no D37 e no registro:194, não refazer o P1 |
| N2 regra P1 × P2 do D37 §4; período 2000–2026 | ⚠️ em parte (regra ausente confere; 2000–2026 está no D37:33/:360) | ALTO | **ALTO** (regra); médio/já conhecido (anos do X7reg) | NOVO (regra) | certa, + emenda sobre o item g do D38 |
| C-A1 D8 com faixa deslocada | ✅ confere (fotografia de 11/12) | ALTO | **ALTO** | NOVO | certa; a coluna é `faixa_prazo` |
| C-A2 cache R1 do D8 velho | ✅ confere | ALTO | **MÉDIO** (alto se a V1.9 entrar antes da decisão) | NOVO | certa |
| C-A3 capa congela em 1/6/2027 | ✅ confere | ALTO | **MÉDIO** | NOVO | certa |
| C-A4 textos públicos "V1.8 não gravada" | ✅ confere | ALTO | **MÉDIO** | NOVO | certa; gerar o aviso do inventário |
| D-01 `depois_de` sem `depois_de_ok` | ✅ confere (34 de 80) | ALTO | **ALTO** | JÁ CONHECIDO, não corrigido | certa |
| E-A1 "B1 reavaliado" com números velhos | ✅ confere (o B1 do registro já está certo) | ALTO | **MÉDIO** | NOVO em parte | certa |
| E-A2 teste de 248 bandas × forma de 496 | ✅ confere (248 = fase 1) | ALTO | **MÉDIO** | NOVO | certa, + "10 × 10 pixels, não testa a grade" |
| E-A3 M7reg com sinal oposto, sem conferência | ✅ confere | ALTO | **ALTO** | NOVO em parte (REVISAO 7) | certa; comparar na mesma estatística |
| E-A4 rs Norte × 0,941 / candidato × 1,063 | ⚠️ em parte (candidato não escolhido; já na nota de 11/12 09h45) | ALTO | **MÉDIO** | JÁ CONHECIDO em boa parte | certa, + tirar rs Norte do FATOR_V18 |
| A4 diária V1.9 para antes de gravar | ✅ confere | MÉDIO | **MÉDIO** (não sobe) | NOVO | certa |
| A9 virada 2027 | ✅ confere | MÉDIO | **MÉDIO, urgente** (decidir antes de 01/01) | NOVO | certa |
| E-M6 margem 0,005 depois do U_quadro | ✅ confere (0 de 66 classes mudam) | MÉDIO | **MÉDIO** (ou baixo) | NOVO | certa |
