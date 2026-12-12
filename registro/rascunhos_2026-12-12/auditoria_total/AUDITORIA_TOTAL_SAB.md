# Auditoria total do SAB, do V1 ao V2 (12/12/2026)

Só leitura. Nada foi gravado no sab-pedidos nem no sab-motor, nada rodou no Earth Engine e nenhuma tarefa da fila foi disparada. Ramo lido: validacoes-2 até fdd6bed4 (emenda 5 do D38) e fad49ac6; sab-motor main dc37e5e e todos os ramos. Estado por programa (estado_sab.py, 12/12 00:12 UTC): rodando v19r_asset; pendentes d23b_refazer, k16, resolucao_modis, v19d_prova, v19r_conferir, v19r_tecnica; nenhuma falhou.

## 1. Resumo

- **Críticos: nenhum.** **Altos: 13**, depois de duas rodadas de revisor separado (Opus) e de juntar os repetidos entre as frentes. O resto é médio ou baixo (detalhe nos anexos).
- Dos **11 pontos já conhecidos** da revisão das conferências, **nenhum está corrigido por inteiro no código**. O ponto 4 (V1.9 diária) foi corrigido em boa parte em 92d4c23. A emenda 5 do D38 trata no **texto** os pontos 1, 3, 5, 6, 7, 8, 9 e 10, mas o **código não mudou** para nenhum deles (d38.py ainda lê todo `*_quadro.csv` e ainda descarta casos com n = 0).
- A **informação desencontrada** que o Adão notou tem origem nos documentos: o B13 (SAB_V2_DECISOES:181) e outros textos ainda dizem que o BR-DWGD fica como dado principal do ar, sem nota de que a emenda 5 do D38 ("Pode registrar com (c)", 11/12 21h26) e a D39 mudam isso depois do B14. Não há regra única para a fonte do ano corrente, nem protocolo para a previsão com identidade própria.

## 2. Os 13 altos (furos de método e lacunas para a meta)

| # | Achado | Onde | Novo? | Correção |
|---|---|---|---|---|
| 1 | Troca para a V1.9 não confere se a V19R aprovada é a que está gravada; gravar_v19 não depende de v19r_* nem de v19d_prova; a única trava humana é a prova OK de 11/12 17:49 (ids v3_u0b, commit 3af99ed). Vira crítico se o A11 não for corrigido | fila.py (gravar_v19), rotinas V1.9 | novo | Travar a gravação nos ids aprovados da V19R, com prova mais nova que o último v19r_asset e `depois_de_ok` |
| 2 | 34 de 80 tarefas usam `depois_de` sem `depois_de_ok`; o teste_fila.py:59 afirma isso como certo; análises do D37 seguem assim (fila.py:629–630) | rotinas/conferencia/fila.py | conhecido, não corrigido | Trocar para `depois_de_ok` e corrigir o teste |
| 3 | Regra do D37 §4 (P1 só → só 2026) não está no código; o D38 diz "executar" no histórico com P1 sozinho | d37/d38 | novo | Implementar a regra P1 × P2 antes de decidir o V2 |
| 4 | Faixa de prazo do D8 deslocada um dia em relação ao motor; sem agrupamento por mês; sem filtro de dia incompleto | main: d8_analise.py × motor faixa_prazo | novo | Usar a mesma faixa do motor e filtrar dias incompletos |
| 5 | A grade do M7REG reduz o escoamento (Sudeste −4,8%, Sul −3,6%; Norte com 26% dos pixel-mês recuados), ao contrário do teste local; a checagem de direção prometida em m7reg_sim.py:25–26 não existe | pesquisa m7reg_sim.py | novo | Escrever a checagem e testar contra vazão (CAMELS-BR, emenda 5 §6) |
| 6 | T2 marcado como "decidido" na A2:85 sem o veto do T4/T5a do D38, enquanto CLAUDE.md:82 e RESUMO_RESULTADOS:17 dizem "fica o T0" | registro/SAB_V2_DECISOES.md | novo | Nota de vigência: T2 pendente do veto |
| 7 | Fonte do ano corrente sem caminho próprio nem regra única: D37 e3 (BR-DWGD definitivo), D39 §6 (só se o D39 for aprovado), emenda 5 deixa a calibração de 2026 para depois; 2026 segue no ERA5-Land calibrado | D37, D39, D38 e5 | novo | Registrar a regra do ano corrente, incluindo a calibração de 2026 |
| 8 | Previsão com identidade própria sem protocolo: sem ensemble, sem CRPS, sem EMOS, só GFS v16; benchmarks só climatologia e persistência (D37:214–216) | protocolos | novo (pedido de 12/12) | Protocolo próprio da previsão, fixado antes de rodar (regra 5) |
| 9 | Definição do SAB_V2 velha: SAB_V2_DECISOES:44, SAB_VERSOES:22 e o PLANO não incluem D39 e D40 | registro | novo | Atualizar a definição |
| 10 | "ETr ≤ ETo" tratado como limite físico e **cortado** no código (motor :775, O0:221, balde da previsão :1246). Contraria a FAO-56 (Kc acima de 1). Não muda o `def`, mas muda ETr, transpiração, T2 e D1 | PLANO:116–118, A2:82, motor, O0 | novo no código | Tirar o corte ou trocar por limite com Kc máximo da FAO-56, registrado antes de rodar |
| 11 | Nenhum benchmark de mercado fixado para o V2 (D39:121 só BR-DWGD; D40:185–190 exclui GLEAM e SMAP L4; D23 dentro da amostra) | D39, D40, D23 | novo | Fixar benchmarks (ERA5-Land, CHIRPS, MSWEP, MERGE, GLEAM, SMAP) e amostra independente antes de rodar |
| 12 | Fase 2 (D40, água e energia próprios) só em rascunho; 8 bandas de solo e água seguem no ERA5-Land; sem verdade independente para transpiração e temperatura do solo | D40 | novo | Fechar o D40 com verdade independente |
| 13 | Previsão de solo e água é um balde SCS-CN; sem previsão de temperatura do solo e de superfície; D37:100–105 aplica M2r/T2/U0b (treinados no ERA5-Land) ao balde | motor, D37 | novo | Entrar no protocolo do item 8 |

## 3. Contradições entre documentos (o que causa informação desencontrada)

| Assunto | Registro em vigor | Textos velhos ou ambíguos |
|---|---|---|
| Papel do BR-DWGD no ar | B13 vale até o B14; depois, grade própria do D39 (emenda 5 do D38, "Pode registrar com (c)", 11/12 21h26; D39 e2:201). A precipitação continua em aberto | B13 sem essa nota (SAB_V2_DECISOES:181); CONTINUAR:195–201; D39:17–18; SAB_COMPLEMENTO:54–55/105; D37 §1; RESUMO_SAB_V2:49 |
| T2 × T0 | Pendente do veto do D38 | A2:85 diz decidido; CLAUDE.md:82 e RESUMO_RESULTADOS:17 dizem "fica o T0" |
| RESUMO_RESULTADOS | Índice gerado sozinho (11/12 18:31) | Traz resultados superados sem marca ("Entra o U0T") |
| Ano corrente | Sem regra única (item 7) | D37 e3 × D39 §6 × emenda 5 |
| Vento na emenda 5 | Grade própria se o D39 for aprovado; BR-DWGD é a reserva | Os 3 degraus do vento do B3/§4.4 ficam sem objeto (ambiguidade, não contradição) |
| Precipitação histórica | Aberta de propósito (D39 e2 item 4) | A2:79 marca F2w decidido sem período; nota de conversa disse "vira reserva" sem registro |
| Previsão | Sem protocolo | Nota de conversa: "Previsão continua de modelo (GFS)" |
| Radiação Norte ×0,941 | Candidato ×1,063 não escolhido (conhecido) | PLANO:35/37/98, RESUMO_RESULTADOS:31, CLAUDE.md:75 ainda citam |
| Definição do V2 | Inclui D39 e D40 | SAB_V2_DECISOES:44, SAB_VERSOES:22, PLANO |

Detalhe e médias/baixas: anexo F e REVISOR_2.

## 4. Dependências de terceiros e lacunas por variável e período

- **Histórico (1961–2025):** ar e precipitação vêm do BR-DWGD até o B14; via própria do ar registrada (D39), da precipitação em aberto (cerca de 9 mil postos contra 15.116 do autor do BR-DWGD). Verdade independente do ar depende de downloads bloqueados (ISD, GHCN, BSRN).
- **Ano corrente (2026):** ERA5-Land calibrado; sem caminho próprio. No D23, 2026 fica atrás do CHIRPS e do ERA5 na precipitação (amostra pequena).
- **Previsão:** GFS v16 com correções; sem ensemble nem protocolo próprio; solo e água por balde.
- **Solo, água e energia:** ERA5-Land em 8 bandas; D40 em rascunho.
- Literatura conferida: FAO-56 (Allen et al. 1998, cap. 6); Durre et al. 2010 (limite 1.828,8 mm); tabela de recordes da OMM (1.825 mm). O rascunho da emenda 3 do D39 usa os dois números (:30 e :123): usar um só, com a fonte certa. Não conferidas na fonte: Newman et al. 2015, Gneiting e Raftery 2007, Maraun 2013, licença do ECMWF ENS, data da troca GFS v16→v17.

Detalhe: anexo G.

## 5. Pontos já conhecidos (revisão das conferências, 11 pontos)

| Ponto | Texto (emenda 5) | Código hoje |
|---|---|---|
| 1 Quadros que não deviam decidir | §1 | ❌ d38.py lê todo `*_quadro.csv` |
| 2 RESUMO_SAB_V2 velho | fora | ❌ |
| 3 P1 na metade da escolha | §2.1 | ❌ |
| 4 V1.9 diária | fora | ⚠️ boa parte em 92d4c23; falta recálculo independente; prova de 2 dias |
| 5 Umidade do solo pelo mesmo SMAP | §4 | ❌ cache do d37_u.py sem versão |
| 6 ETr no mesmo P − Q | §5 | ❌ |
| 7 M7reg sem vazão | §6 | ❌ |
| 8 Automáticas do INMET como independentes | §3 | ❌ d39_evaonline.py:3 |
| 9 P2A e postos do D5 em 2026 | §2.2–2.3 | ❌ |
| 10 Casos que somem | §7 (Holm com p = 1) | ❌ d38.py descarta n = 0 |
| 11 Menores | fora | ❌ |

## 6. Médios que pedem atenção logo

- **Virada para 2027** (A9, D-03, C-A3): rotinas com 2026 fixo; capa_anomalia.py:234 filtra até '2027-06-01'. Decidir antes de 01/01/2027.
- **AUTORIZACAO_GRAVAR_V18.txt** ainda diz "pode gravar"; a rotina de voltar poderia gravar a V1.7 por cima da V1.9 (A2).
- **conferencia_gravacao** aceita só V1.6 e V1.7 e falha desde a V1.8 (A8); coluna de algoritmo vazia no CONFERENCIA.csv (A6).
- **Ramo tender-maxwell** do motor desfaria a V1.8 e a V1.9 se fosse juntado (A12).
- **Emendas depois de resultados** sem declarar (D37 e3–e5; D35 e6–e8 minutos antes dos resultados; margem 0,005 após o U_quadro) — regra 5.
- **D20** usa a banda errada do ERA5 para a transpiração (+31%) (D-06).
- **E-mail pessoal** em testes/teste_codigo_gs.js:675–678 (não copiado aqui).
- **Testes fora do Actions** (D-09, C): nenhum workflow roda os testes.

## 7. O que não deu para abrir

- Assets do Earth Engine (só leitura de código; nada rodado), incluindo as máscaras de 8 bits do BR-DWGD.
- PRs e issues pelo gh api (403); histórico raso do validacoes-2 (fronteira 0d08cdce, 11/12 05:15), por isso parte da checagem da regra 5 usou datas escritas nos textos.
- A mensagem original "Pode registrar com (c)": os 4 registros batem entre si, mas a linha do tempo não foi aberta nesta auditoria.
- Algumas referências da literatura (lista no item 4).

## 8. Ordem de correção recomendada

1. Travar a gravação da V1.9 (altos 1 e 2, mais A2 e A11) antes de qualquer "pode gravar".
2. Notas de vigência no registro (contradições do item 3 e alto 9), para parar a informação desencontrada.
3. Regra do ano corrente e decisão da virada para 2027 (alto 7 e médios do item 6), antes de 01/01.
4. Implementar no código a emenda 5 (pontos 1, 3, 5–10) e os altos 3 e 5, antes de decidir o V2.
5. Protocolos novos, fixados antes de rodar: previsão própria (altos 8 e 13), benchmarks de mercado (11), ETr ≤ ETo (10), fase 2 (12).
6. Faixa do D8 (alto 4).

## 9. Conferência das fontes

As seções "Conferência das fontes" dos dois revisores estão completas, sem resumo, nos anexos REVISOR_GRAVES (1ª rodada, §4) e REVISOR_2 (2ª rodada, §8). Conferidas por mim, agora:
- ✅ pesquisa/cascata/v19r.py:51 e :584–587 (fator da V1.8 encolhido, ×1/0,941 ≈ 1,063 com μ = 0) e sim.py:274 (λ_rs = 0 no V18S); candidato não escolhido.
- ✅ origin/validacoes-2 em fdd6bed4 traz a emenda 5 do D38; fad49ac6 traz a recomendação da emenda 3 do D39.
- ✅ estado_sab.py, 12/12 00:12 UTC (estado no topo).
- ✅ Durre et al. 2010 (PDF da NOAA), 1.828,8 mm; FAO-56 cap. 6; tabela da OMM (links no REVISOR_2).

---

# Anexos (relatórios das frentes e dos revisores, na íntegra)


---

## Anexo: REVISOR_GRAVES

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


---

## Anexo: REVISOR_2

# REVISOR SEPARADO, 2ª rodada: tentativa de derrubar os graves das frentes F e G (12/12/2026)

Só leitura. Estado lido: `origin/validacoes-2` em **fdd6bed4** (emenda 5 do D38), por `git show`; a cópia de trabalho do clone
continua em 4cadc24 e não foi tocada. `sab-motor` em `main` dc37e5e. Nada rodado no Earth Engine, nenhum commit, nenhum
`gh` de escrita, nenhuma ferramenta `mcp__hearthbot__`. Toda citação abaixo foi aberta agora (`git show … | sed -n`/`grep -n`).

Critério de "em vigor": o registro mais novo aprovado pelo responsável, com as palavras dele. Critério de lacuna alta (G):
"sem ela, não dá para dizer que o SAB é próprio ou melhor naquela variável e período".

---

## 1. Autorização e data da emenda 5 do D38

- O texto "Pode registrar com (c)" (11/12, 21h26 de Brasília), em resposta a "Recomendo registrar a emenda com a (c) e o Holm
  com p = 1, e depois tratar a calibração de 2026 numa emenda própria", aparece em quatro lugares coerentes entre si:
  `PROTOCOLO_D38_TRATAMENTOS.md:316–318`, `SAB_V2_DECISOES.md:3`, a linha nova de `AUDITORIA_PROJETO.md` e a mensagem do
  commit fdd6bed4 (00:32:33 UTC de 12/12 = 21h32 de Brasília). "(c)" está definido na própria emenda (`:318`: "é o caminho do
  item 3.3 para as variáveis do ar no histórico"). As notas da conversa (`.task-notes/…G2KB8…/working-notes.md`) trazem
  "Pode, as duas" (21h09) e "Recomendo (c)", mas **não** a frase de 21h26 nem a hora dela.
- **Limite desta conferência:** as quatro fontes foram escritas pelo Claude. A mensagem original do responsável está na
  linha do tempo do projeto, que não pude abrir (as ferramentas `mcp__hearthbot__` estão vetadas). Fica "conferido no
  registro; não conferido na fonte primária".
- Detalhes de hora (baixo): o cabeçalho diz "~21h35" (`:314`), mas o commit é de 21h32; pela nota de auditoria do próprio
  D38 (`:311`), vale a hora do commit. As notas G2KB8 põem a seção "pedido 'confira tudo'" em "12/12 ~00h30 UTC (21h30 BRT)",
  depois do "pode" de 21h26, mas o conteúdo dessa seção (D5, ISMN, opção (c)) é o que levou à recomendação. A hora da nota
  está trocada.

**A emenda 5 põe mesmo o ar na grade própria?** Sim, com condição. Em `:391–395`: temperaturas máxima e mínima do ar,
umidade relativa do ar, velocidade do vento a 2 m, radiação solar, DPV e ETo "passam a vir da grade própria do D39 (fase 1)".
Na mesma frase: "Até a aprovação do D39 na rodada única (B14), vale o B13; se o D39 não for aprovado, o histórico fica no
BR-DWGD, sem a correção por região × mês, com aviso". Isso confirma a direção que já estava no D39, emenda 2, item 1
(`PROTOCOLO_D39:196–201`, 11/12 11h46: "Cada banda substitui o BR-DWGD só pela regra do §4 … Até lá vale o B13"). A
**precipitação não** está na lista do item 3.3.

---

## 2. F-A1 a F-A9

| Id | Lado velho (aberto) | Lado novo (aberto) | Em vigor | O texto velho levaria a decisão diferente? | Veredito |
|---|---|---|---|---|---|
| **F-A1** B13 sem nota | `SAB_V2_DECISOES.md:181` (B13, 07/12): "precipitação, temperaturas …, umidade relativa e radiação das automáticas **permanecem como dado principal**"; `PROTOCOLO_D39:17–18`: "Até o D39 decidir, a regra do B13 continua valendo" | Emenda 5 `:391–395` (11/12 21h26); D39 e2 `:200–201` | **B13 continua em vigor até o B14.** Depois, grade própria se o D39 for aprovado; BR-DWGD é reserva. A emenda 5 **não supera** o B13: ela o mantém como regra provisória. | Em parte. Quem lê só o B13 conclui "BR-DWGD para sempre". Mas a linha seguinte da mesma tabela (B14, `:182`) já diz, desde 07/12, "se ainda piorar, fica o BR-DWGD", e o topo do arquivo (`:3`) traz a emenda 5. | ⚠️ Confere a falta de nota. A correção sugerida está **errada** ("superado pela emenda 5"). O certo é anotar: "vale até o B14; depois, grade própria (D39 e2 item 1; D38 e5 3.3), BR-DWGD só como reserva. A precipitação segue em aberto (F-A6)". Gravidade: **médio** (fica alto só se o B13 for lido sozinho, o que a leitura inicial do `CLAUDE.md:10–14` não faz). |
| **F-A2** T2 "decidido" | `SAB_V2_DECISOES.md:85` (A2: "**T2** (por bacia e ano)", na tabela "Correções que entram … (decididas)"); `CLAUDE.md:82` ("fica o T0"); `RESUMO_RESULTADOS.md:17–18` (T0 fica; T2 adotado) | D38 §6 `:155` e emenda 4 item 5 `:270–275` (T2m/T2λ); emenda 2 item c `:199–200` (veto do T4 no Brasil manda o período para tratamento individual); seção C do mesmo arquivo, `:200` ("tratamento individual (T2m, T2λ; D38 §6)") | D38 §1 com emendas 2 e 4: o T2 tal como está **não entra** nos períodos com veto; decidem T2m/T2λ na fase 2. | Sim. A A2 está no arquivo de leitura obrigatória e põe o T2 vetado como "decidido". A seção C do mesmo arquivo desmente, mas sem remissão. | ✅ **alto**, NOVO quanto à A2. Correção certa: nota datada na A2:85 apontando o veto e o caso da fase 2. CLAUDE.md:82 e RESUMO_RESULTADOS são de 30/11 e índice, não registro (ver F-A3). |
| **F-A3** RESUMO_RESULTADOS | `registro/RESUMO_RESULTADOS.md:1–3`: "gerado sozinho a cada 3 h … Cada linha é a seção 'Decisão' de um arquivo de resultado"; `:16` "**Entra o U0T no SAB_V2**" (D13 V4); `:13–14`, `:17`, `:20`, `:22`, `:31`, `:39` | A2 `:89` (U0b) e A3 `:91–93` (U0T fora) | A2/A3. O RESUMO é **índice de resultados por arquivo**, não registro de decisão. | Pouco provável: a leitura inicial (`CLAUDE.md:10–14`) não inclui o RESUMO. Mas ele lista resultados opostos lado a lado (`:17` T0 fica × `:18` T2 adotado) e o título "Decisão" engana. | ⚠️ Confere o conteúdo; gravidade **médio**, não alto. Correção certa: cabeçalho gerado dizendo "não é registro de decisão; ver SAB_V2_DECISOES", ou "superado por …" nas linhas com decisão posterior. |
| **F-A4** fonte de 2026 | D37 e3 `:174–175` ("BR-DWGD ('definitiva') > ERA5-Land calibrado > GFS"); B10 `SAB_V2_DECISOES:178`; C `:208` | D39 §6 `:140–148` ("troca pelo SAB-E … A troca segue a mesma lógica da emenda 3 …, agora sem depender do autor"); emenda 5 `:321–322` (calibração de 2026 contra o BR-DWGD "para decisão à parte") e `:394–395` (região × mês sobre o BR-DWGD "só para 2026 em diante, na parte que vem do ERA5-Land calibrado") | Hoje, D37 e3. O D39 §6 o substitui **só se** o D39 for aprovado; ele cita a mesma lógica, não a contradiz. O que falta é a **calibração do ano corrente**: a emenda 5 deixou isso aberto. | Sim, quanto ao degrau: histórico da grade própria e 2026 calibrado contra a climatologia do BR-DWGD deixam um degrau em 2025/2026, e nenhum registro diz qual referência calibra o ano corrente. "Lados opostos" é exagero: é sucessão condicional. | ⚠️ Confere a lacuna, não a contradição. **alto** (o responsável pede o ano corrente próprio). Correção certa: abrir a "referência do ano corrente" junto com a emenda própria da calibração de 2026 que a própria emenda 5 prometeu (`:317–318`), e anotar no D37 e3 que ele vira reserva se o D39 §6 valer. |
| **F-A5** vento na emenda 5 | `:418–419`: "A relação com os itens 3, 4 e 6 da emenda 4 (precipitação e velocidade do vento a 2 m sobre o BR-DWGD) continua decisão própria"; `:353` (vento §4.3 segue na fase 2) | `:391–392`: vento a 2 m entre as variáveis que "passam a vir da grade própria" | A **fonte** do vento no histórico é a grade própria se o D39 for aprovado, e o BR-DWGD se não for (`:393–394`). O item 6 da emenda 4 (`:276–278`, RHtests/HOMER nos degraus do vento **do BR-DWGD**) é o tratamento da reserva e fica sem decisão. | Não quanto à fonte: as duas frases cabem juntas (fonte condicional × tratamento da reserva). É **ambiguidade**, não contradição. O que fica de fato sem resposta: (i) o item 6 roda antes do B14 ou só se o D39 cair; (ii) os 3 degraus do vento aprovados no B3/§4.4 (`SAB_V2_DECISOES:171`, `D38:116–117`, "entram no SAB_V2") valem sobre o BR-DWGD, e com o vento da grade própria perdem o objeto. Item 7 da emenda 4 (`:280`) não tinha vento; a emenda 5 o acrescentou sem dizer. | ⚠️ Leitura parcialmente errada da frente F. Gravidade **médio**. Correção certa: emenda curta dizendo que o item 6 e os degraus do B3 valem só para a reserva BR-DWGD (ou para a homogeneização da própria grade, D39 §3 passo 2), e que o vento entrou no 3.3 além do item 7. |
| **F-A6** precipitação histórica | A2 `:79` (F2w "decidido", sem período); `T3Xr/working-notes.md:32` ("itens 3 … e 7 … viram reserva (D39 §5)") | D39 e2 item 1 `:196–201` (P na grade própria, pela regra do §4) e item 4 `:214–217` (relação com os itens 3 e 4 "fora do escopo … decisão própria"); emenda 5 `:418–419`; B4 `:172` (F2w no histórico pendente) | Duas vias **registradas como abertas de propósito**: D39 (grade própria) e D38 e4 item 3 (C0–C3 sobre o BR-DWGD). Nenhuma ordem decidida. | Sim, mas só pela A2:79 (que mostra o F2w como decidido sem dizer "2026") e pela nota T3Xr:32 (que afirmou "reserva" sem registro). O registro em vigor diz que está aberto. | ⚠️ Confere, mas é **decisão aberta declarada**, não contradição. Gravidade **médio**. Correção certa: anotar na A2:79 "2026 em diante; histórico em B4"; registrar a ordem C0–C3 × D39 antes de qualquer caso da fase 2 rodar. |
| **F-A7** previsão própria | `PLANO_SAB_V2.md:114` ("previsão por conjunto (GEFS) a abrir"); `PROTOCOLO.md:74–77` (GEFS fora do escopo); D37 `:100–102` (X7reg sobre a grade GFS; M2r/T2/U0b nos dias previstos); D39 e2 `:214` (previsão fora do escopo); `T3Xr:29` ("Previsão continua de modelo (GFS) com calibração própria") | Nenhum registro novo. `git grep` por "identidade própria", "previsão própria", "CRPS" no `origin/validacoes-2`: nada. | GFS calibrado pela matriz (V1) e D37 e1. | Sim: toda conversa nova repete "GFS calibrado". O pedido do responsável é de 12/12 00h30 (relatado), **depois** de fdd6bed4, então é lacuna nova e não contradição de texto. | ✅ **alto**. Correção certa: registrar o pedido e abrir protocolo de previsão fixado antes de ver dados (ver G-L1). |
| **F-A8** Rs Norte × 0,941 | A2 `:82` e `:84`; `CLAUDE.md:75`; `PLANO` | `SAB_VERSOES:247–259` (11/12 09h45: a V1.8 gravada não tem o × 0,941; λ = 0); `RESUMO_RESULTADOS:31` (D30) | A nota de 11/12: o × 0,941 não está no V1 e o Norte segue no §6 do D38. | Sim, para quem lê a A2. Já conhecido. A nota de 11/12 cita "SAB_V2_DECISOES.md l.62", mas hoje a linha é a 82 (deslocou). Se a ETo N × 0,928 (A2:84) foi feita com a Rs corrigida, ela também fica sob suspeita (não conferido). | ✅ Mesmo assunto do E-A4. Mantenho **médio**, como a 1ª rodada. JÁ CONHECIDO. |
| **F-A9** "O que é o SAB_V2" | `SAB_V2_DECISOES.md:44–47` ("histórico corrigido de 1961 até hoje … com todas as correções aprovadas", decisão de 30/11); `SAB_VERSOES:22` ("tudo da V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10") | Topo `:3`, `:16`, `:20` (D39 e2: fase 1 = 8 bandas da grade própria; D40 fase 2); emenda 5 | D39 e2 e emenda 5 (o D40 ainda é rascunho). | Sim. `:44` é o parágrafo de definição do arquivo de leitura obrigatória e descreve o V2 como o V1 corrigido. O `SAB_VERSOES:22` está desatualizado. É uma fonte provável da "informação batida". | ✅ **alto**. NOVO. Correção certa: nota na `:44` e no `SAB_VERSOES:22`: "desde 11/12: fase 1 = grade própria (D39, aprovação no B14), fase 2 = D40 (rascunho), BR-DWGD e ERA5-Land como reserva". |

---

## 3. G-F1: "ETr ≤ ETo" como limite físico

- **Onde está fixado (aberto):** `pesquisa/PLANO_SAB_V2.md:116–119` ("só limites físicos: … ET real ≤ ETo; transpiração ≤ ET
  real"); `SAB_V2_DECISOES.md:85` (A2: "≤ evapotranspiração de referência (2026)").
- **O que o código faz: trunca. Não é só aviso.**
  - `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py:771–776` (`finalizar`):
    `et_real_l = et_real.min(et_pot.unmask(et_real))` e `transp_l = transp.min(et_real_l)`.
  - Histórico: `entrega/base_07/originais_somente_registro/O0_motor_mestre_V1_0_SAB_V1_historico.py:220–222`, a mesma
    operação. Ali a ETo é a banda `ET` do **BR-DWGD** (`:182–183`) e a ETr é a `total_evaporation_sum` do **ERA5-Land**
    (`:185`): o corte compara duas fontes diferentes.
  - Previsão: o balde também trunca, `et_real = … .min(et_potencial)` (motor `:1246`).
  - Também: a ETr do ERA5-Land passa por `.max(0)` (`O0:185`; motor `:845`), o que zera o orvalho e a condensação (efeito menor).
- **Literatura (FAO-56, Allen et al. 1998, cap. 6, aberta em fao.org/3/X0490E/x0490e0a.htm):** "Kc … often 5–10% higher than
  the reference (where Kc = 1.0)", "even 15–20% greater for some tall crops such as maize, sorghum or sugar cane"; com solo
  molhado "Kc may exceed 1"; picos de evaporação do solo molhado chegam a "1.0–1.2". Logo ETr > ETo (grama) é físico. Na
  floresta úmida isso é ainda mais comum, porque a evaporação da água interceptada não está no Kc de cultura; **esse ponto
  não foi conferido em artigo aqui**. O próprio D40 já admite o problema (`PROTOCOLO_D40:182–184`: "o modelo … pode dar ETr
  maior que ETo em floresta, e precisa de decisão própria").
- **Efeito no déficit: a frente G erra aqui.** `def` é definido como `max(ETo − ETr, 0)` (`PADRAO_NOMES_SAB_V2.md:142`,
  como o `def` do TerraClimate). Com isso, `max(ETo − min(ETr, ETo), 0) = max(ETo − ETr, 0)`: **o corte não muda o `def`**.
  O `def ≥ 0` vem da definição, não do furo. O corte muda a **ETr** e a **transpiração** (T ≤ ETr truncada), e tudo o que
  usa a ETr: T2/balanço e a leitura do D1, que conta ETr > ETo como quebra (D37 emenda 6 item 4, citado em `D40:184`).
- **Veredito:** ✅ o furo existe, no texto e no código. A gravidade **alta** se sustenta para as bandas ETr e transpiração,
  porque o dado gravado no V1 está truncado e a A2 o leva ao V2. É JÁ CONHECIDO em parte (D40 §16, l.182–184; B17) e NOVO
  quanto ao código e ao PLANO. A correção da frente está quase certa: tirar a regra dos "limites físicos" do PLANO e
  decidir antes de rodar. O teto alternativo deve citar uma regra da literatura: Kc_max da FAO-56 (eq. 72; não conferi os
  números da eq. aqui), ou energia disponível. A afirmação sobre o `def` deve ser retirada.

---

## 4. G-L1 a G-L7 (lacunas altas)

| Id | Evidência citada | Conferido agora | Alto se sustenta? | Veredito |
|---|---|---|---|---|
| **G-L1** previsão sem protocolo, conjunto, verificação probabilística ou benchmark | D39 `:214`; `PLANO:114`; `PROTOCOLO.md:74–77`; matriz `03_matriz_gfs_v2_1.py:2, 19–21, 90–99`; D8 `origin/main:…D8…:38–45`; D37 `:214–217` | ✅ tudo confere. A matriz é "GFS v16 x BR-DWGD", rodadas de 2021-03-23 a 2025-12-31. O D37 e4 item 8 mede só viés, MAE, RMSE, r, ETS e ganho sobre a climatologia SAB 1991–2020 e a persistência. Não há CRPS, confiabilidade nem GFS bruto/ECMWF/GEFS. A data do GFS v17 não foi conferida. | Sim. Sem isso não dá para dizer "própria" nem "melhor" na previsão, que é justamente o que o responsável pediu. | ✅ **alto**. Mesmo assunto do F-A7 (contar uma vez); NOVO quanto ao método e ao benchmark. |
| **G-L2** nenhum benchmark de mercado fixado | D39 `:121, 123–128` (só o BR-DWGD); D40 `:185–190` (GLEAM, SMAP L4, MOD16, GLDAS, MERRA-2 excluídos); D23 `:27–50` (descritivo) | ✅ Ressalva: o D39 e1 (`:172–184`) admite satélite como **concorrente** de interpolação, não como benchmark. O D23 só tem decisão "descritiva" e reconhece que 1961–2025 está dentro da amostra. | Sim, **se** "é melhor com tudo [que] já temos no mercado" quer dizer "melhor que o mercado". Se quer dizer "feito com o mercado", cai para médio. A frente G já registrou a ambiguidade. | ✅ **alto (condicional)**. NOVO. Correção certa: fixar, antes de rodar, uma comparação por variável em rede guardada conferida contra as listas de estações dos próprios produtos. |
| **G-L3** ano corrente sem caminho próprio | motor `:169, :792–873`; e5 `:321–322`; D40 `:118`; B10 `:178`; `BASES.md:14–15, 22–23` | ✅ Números do D23 em 2026: P diária r 0,42 (SAB) × 0,45 (CHIRPS) e 0,45 × 0,46 (ERA5); mensal 0,83 × 0,93 (CHIRPS). Tmax 2026: 0,93 × 0,90 (`:61`). Ressalvas: amostra pequena em 2026 (19.642 dias-estação; 322 estação-meses no CHIRPS mensal) e versão do SAB da época do D23 (não conferida; provavelmente V1.7). | Sim: o ano corrente é ERA5-Land calibrado pela climatologia do BR-DWGD; nada nele é próprio, e o D23 mostra que não é melhor na precipitação. | ✅ **alto**. Junta com F-A4 (contar uma vez). |
| **G-L4** fase 2 só rascunho; 8 bandas ERA5-Land | motor `:845–851` (ETr, T, Ts brutos; banda trocada da transpiração anotada); D39 e2 `:202–208`; D40 `:168–170` (transpiração sem referência independente), `:178–181` | ✅ | Sim, para "próprio" nas 8 bandas de solo e água. "3 de 8 sem verdade para dizer 'melhor'": transpiração e temperatura do solo confirmadas; a terceira não está nomeada no texto da frente. | ✅ **alto** (médio na leitura (c) da frente G). Parte JÁ CONHECIDA (F-M10). |
| **G-L5** verdade do ar depende de downloads bloqueados | e5 `:407–414`, `:486–489` | ✅ | Não totalmente. O desenho da emenda 5 já prevê a falta: decide a validação cruzada com o aviso "sem verdade independente" (`:407–409`). Nos pontos de validação cruzada o BR-DWGD está dentro da amostra e leva vantagem (`:402–403`), então uma vitória da grade própria ali é conservadora. A falta impede "melhor em verdade independente", não "melhor que o BR-DWGD". | ⚠️ **médio**. Registrado na própria emenda (JÁ CONHECIDO, F-M2). |
| **G-L6** precipitação histórica: via própria não decidida | D39 `:151–152`, `:130–138` | ✅ as linhas. Mas a via própria **está registrada** (D39 e2 item 1, `:196–201`); o que está aberto é a ordem com o C0–C3 (F-A6) e a própria aprovação do D39 (B14). | Em parte. A rede menor (≈ 9 mil × 15.116 do autor) e o §5 devolvendo ao BR-DWGD onde piorar são riscos reais de a P ficar parcialmente de terceiros. | ⚠️ **médio**, mesmo assunto do F-A6 (não contar duas vezes). |
| **G-L7** previsão de solo e água sem modelo próprio; Ts e Tsup sem previsão | motor `:1230–1257` (balde SCS-CN, CN 60 + 35 × saturação), `:1258–1259` (Ts e Tsup mascaradas); D40 sem "previs" (`grep`) | ✅ | Sim, para "previsão própria" nessas bandas. | ✅ **alto**. NOVO. Liga com G-F2 (correções treinadas no ERA5-Land aplicadas ao balde, D37 `:100–102`). |

---

## 5. G-L16: recorde de precipitação

- **O rascunho** (`origin/validacoes-2:pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md`) usa **os dois**, em lugares diferentes:
  `:30` "Recorde mundial de precipitação em 24 h: 1.825 mm (OMM, conferido); 1.828,8 mm fica 'a conferir'"; `:123` "< 0 mm
  ou > 1.828,8 mm … reprova: recorde mundial, [literatura, a conferir]". A frente G cita ":18–43"; a linha exata é a 30.
- **Durre et al. 2010** (PDF aberto em ncei.noaa.gov/pub/data/ghcn/daily/papers/durre-menne-etal2010.pdf, tabela 1, "world
  record exceedance check"): PRCP < 0 ou > **1828,8 mm** (= 72 polegadas). Na mesma tabela: temperatura < −89,4 °C ou
  > 57,7 °C; neve > 1925 mm; altura de neve > 11.460 mm.
- **OMM** (tabela de recordes de 25/07/2025, public.wmo.int): maior precipitação em 24 h = **1.825 mm**, Foc-Foc, La Réunion,
  7–8/01/1966.
- **Qual está certo para quê:** os dois estão certos. 1.825 mm é o **recorde medido** (OMM). 1.828,8 mm é o **limite do teste
  de QC** de Durre et al., arredondado para 72 polegadas, um pouco acima do recorde. Para um limiar de reprovação citado como
  "Durre et al. 2010", o número é 1.828,8 mm. Se o texto disser "recorde mundial (OMM)", é 1.825 mm. A correção certa é usar
  **um só** número, com a fonte certa, nas linhas 30 e 123 (por exemplo, "> 1.828,8 mm, limite de Durre et al. 2010, logo
  acima do recorde da OMM de 1.825 mm"), e trocar "a conferir" por conferido.
- **Veredito:** ✅ (o valor do artigo é 1.828,8 mm). Gravidade **baixo**. NOVO quanto à inconsistência interna do rascunho.

---

## 6. Os 11 pontos da revisão das conferências × emenda 5 (texto) × código em fdd6bed4

Pontos de `REVISAO_CONFERENCIAS.md` §3 (cópia em `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md`). Código: `git log` e
`git diff 6aea905 origin/validacoes-2` mostram que **nenhum** dos arquivos de conferência mudou desde a revisão
(d38.py, d37_aprovacao.py, d37_u.py, d37_m1.py, d39_evaonline.py, d35_tratamentos.py, m7reg_sim.py, d29_incerteza.py,
acerto_previsao.py, conferir_gravacao_v18.py). Só mudaram v18_diario.py e v19r.py (92d4c23, ponto 4) e fila.py (4cadc24, só a
tarefa `d39_teste_bandas`). A emenda 5 é "só protocolo e registro" (commit; `:318–319`).

| # | Ponto | Emenda 5 trata no TEXTO? | CÓDIGO em fdd6bed4 |
|---|---|---|---|
| 1 | D38 decide com quadros que não deviam; estações do ano como grupos | ✅ §1 (`:338–358`): lista fixa; U2b, U1/U2 antigos e T5b fora; 25 estações do ano viram aviso; B5 continua | ❌ `d38.py` ainda lê `glob(…'resultados_d37', '*_quadro.csv')` (`ler_quadros`, l.~129–131), sem lista fixa. `NAO_INFERIORIDADE.md` de 11/12 ainda mostra os 38 casos, sem nota |
| 2 | RESUMO_SAB_V2 velho e incompleto | ❌ fora (`:320–321`, "não tocam a fase 2") | ❌ `d37_aprovacao.py` sem mudança |
| 3 | P1 confere na metade da escolha | ✅ §2.1 (`:362–366`): "conferência já vista"; lista SHA-256 das nunca usadas | ❌ |
| 4 | V1.9 diária confere contra a própria origem | ❌ fora da emenda | ⚠️ corrigido em boa parte em 92d4c23 (`v18_diario.py`, V19RD); falta o recálculo independente (B18) |
| 5 | Umidade do solo pelo mesmo SMAP L3 | ✅ §4 (`:424–433`): blocos de 2° com semente 20261212; Cemaden no semiárido; cache com versão | ❌ `d37_u.py` sem mudança (cache por mês e lote sem versão, l.~155–160) |
| 6 | ETr T1/T2/T3 no mesmo P − Q | ✅ §5 (`:437–443`): ressalvas, sensibilidade com a P do V2, contagem dos anos retirados | ❌ |
| 7 | M7reg sem teste contra vazão | ✅ §6 (`:447–453`): CAMELS-BR em todas as regiões; `M7REG_SIM` não decide | ❌ `m7reg_sim.py` sem mudança |
| 8 | Automáticas do INMET como independentes do BR-DWGD | ✅ §3 (`:378–420`): M1 vira "dentro da amostra"; ar decidido em redes fora do BR-DWGD; §3.4 manda corrigir o cabeçalho do `d39_evaonline.py` | ❌ `d39_evaonline.py:3` ainda diz "independente" |
| 9 | P2A com todos os postos; P2 2026 com postos do D5 | ✅ §2.2 e §2.3 (`:367–374`) | ❌ |
| 10 | Casos que somem em silêncio | ✅ §7 (`:457–461`): contagens; Holm da fase 2 com p = 1 para estrato sem dado | ❌ `d38.py` ainda descarta linhas com n = 0 (`if not (n > 0) … continue`); o §1 publicado não muda, por regra |
| 11 | Menores (D29, LOCAL 1.000 × 2.000 sorteios, ACERTO) | ❌ fora | ❌ |

Resumo: **a emenda 5 trata no texto os pontos 1, 3, 5, 6, 7, 8, 9 e 10** (8 de 11), como ela mesma diz em `:320`. **O código
não mudou para nenhum deles.** O único com código novo é o ponto 4, por outro commit (92d4c23) e só em parte. A emenda diz
que o código será feito antes de cada parte da fase 2, com "pode" e teste sintético (`:318–319`). Hoje o `d38_quadro` ainda
leria todos os `*_quadro.csv` se fosse rodado de novo. Fora da lista dos 11, mas na mesma revisão: a fila ainda dispara
análises do D37 só com `depois_de`, sem `depois_de_ok` (por exemplo, `d37_p2` em `fila.py:629–630`; D-01 da 1ª rodada). Não
foi tratado.

---

## 7. Tabela final

| Achado | Veredito | Gravidade final | Novo ou já conhecido | Correção certa? |
|---|---|---|---|---|
| F-A1 B13 sem nota | ⚠️ (o B13 **continua em vigor** até o B14, pela própria emenda 5) | médio | NOVO | ❌ "superado" está errado; anotar "vale até o B14; depois, grade própria; P em aberto" |
| F-A2 T2 "decidido" na A2 | ✅ | alto | NOVO (A2); RESUMO_SAB_V2 = ponto 2 da revisão | ✅ |
| F-A3 RESUMO_RESULTADOS | ⚠️ (é índice, fora da leitura inicial) | médio | NOVO | ✅ (cabeçalho "não é registro de decisão") |
| F-A4 fonte do ano corrente | ⚠️ (lacuna real; "lados opostos" é exagero: o D39 §6 sucede o D37 e3 se aprovado) | alto | NOVO (junta com G-L3) | ⚠️ falta incluir a calibração de 2026 que a emenda 5 adiou |
| F-A5 vento na emenda 5 | ⚠️ (ambiguidade, não contradição; o ponto real é o item 6 e o B3/§4.4 perdendo o objeto) | médio | NOVO | ⚠️ trocar por "item 6 e B3 só na reserva BR-DWGD; vento entrou além do item 7" |
| F-A6 P histórica em duas vias | ⚠️ (aberta de propósito no D39 e2 item 4 e na e5 `:418–419`) | médio | NOVO (A2:79 e nota T3Xr) | ✅ |
| F-A7 previsão própria sem registro | ✅ | alto | NOVO (o pedido é posterior a fdd6bed4) | ✅ |
| F-A8 Rs Norte × 0,941 | ✅ | médio | JÁ CONHECIDO (E-A4) | ✅ (+ conferir se a ETo N/NE dependia dele) |
| F-A9 definição do SAB_V2 velha | ✅ | alto | NOVO | ✅ |
| G-F1 ETr ≤ ETo como limite físico | ✅ furo; código **trunca** (`min`), no histórico com ETo do BR-DWGD e ETr do ERA5-Land | alto (ETr e transpiração) | NOVO (código e PLANO); em parte conhecido (D40 `:182–184`, B17) | ⚠️ retirar "afeta o `def`": `def = max(ETo−ETr,0)` não muda com o corte |
| G-L1 previsão sem método nem benchmark | ✅ | alto | parte F-A7; NOVO no método | ✅ |
| G-L2 sem benchmark de mercado | ✅ | alto (se "melhor que o mercado") | NOVO | ✅ |
| G-L3 ano corrente sem caminho próprio | ✅ (números do D23 conferidos; amostra pequena) | alto | parte F-A4; NOVO no desempenho | ✅ |
| G-L4 fase 2 só rascunho | ✅ | alto | parte F-M10 | ✅ |
| G-L5 verdade do ar bloqueada | ⚠️ (a validação cruzada conservadora já está no desenho) | médio | JÁ CONHECIDO (F-M2; a própria e5) | ✅ |
| G-L6 P histórica | ⚠️ (a via própria está registrada; aberta é a ordem) | médio | JÁ CONHECIDO (= F-A6) | ✅ |
| G-L7 previsão de solo e água | ✅ | alto | NOVO | ✅ |
| G-L16 1.828,8 × 1.825 mm | ✅ (Durre = 1.828,8 mm, limite de QC; OMM = 1.825 mm, recorde medido); o rascunho usa os dois (`:30` e `:123`) | baixo | NOVO | ✅ (usar um número, com a fonte certa) |
| Autorização "Pode registrar com (c)" 11/12 21h26 | ⚠️ coerente em 4 registros; fonte primária não aberta | — | — | — |

**Contagem depois da revisão:** dos 9 F-A, ficam altos F-A2, F-A4, F-A7 e F-A9 (4); caem para médio F-A1, F-A3, F-A5, F-A6
e F-A8 (5). Do lado G, ficam altos G-F1, G-L1, G-L2 (condicional), G-L3, G-L4 e G-L7 (6); caem para médio G-L5 e G-L6. Sem
contar em dobro (F-A7 = G-L1 na falta de protocolo; F-A4 = G-L3; F-A6 = G-L6), sobram **8 altos distintos**: T2 na A2;
ano corrente; previsão própria (protocolo e método); definição do V2; ETr ≤ ETo; benchmark de mercado; fase 2 em rascunho;
previsão de solo e água.

---

## 8. Conferência das fontes

| Citação | Conferida |
|---|---|
| `origin/validacoes-2:pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:116–117, 155, 160, 199–200, 248–285, 311, 314–489` (em especial :316–322, :338–358, :353, :362–374, :378–420, :391–395, :402–410, :418–419, :424–461, :465–481, :486–489) | ✅ |
| `origin/validacoes-2:registro/SAB_V2_DECISOES.md:3, 16, 20, 44–47, 51–89, 91–93, 126–130, 169–185, 200–208` | ✅ |
| `git show fdd6bed4` (mensagem, diff de SAB_V2_DECISOES, CONTINUAR_AQUI, AUDITORIA_PROJETO) | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:17–18, 28–29, 96–155, 170–188, 190–235` | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:94–124, 160–200`; grep "previs" (sem ocorrência de previsão) | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:96–107, 168–189, 207–208, 210–217` | ✅ |
| `origin/validacoes-2:pesquisa/PLANO_SAB_V2.md:108–122` | ✅ |
| `origin/validacoes-2:pesquisa/PROTOCOLO.md:72–77` | ✅ |
| `origin/validacoes-2:CLAUDE.md:8–16, 70–93` | ✅ |
| `origin/validacoes-2:registro/RESUMO_RESULTADOS.md:1–40` | ✅ |
| `origin/validacoes-2:registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:18–23, 245–259` | ✅ |
| `origin/validacoes-2:registro/PADRAO_NOMES_SAB_V2.md:49, 53, 69–70, 138, 142, 160–163` | ✅ |
| `origin/validacoes-2:pesquisa/resultados_d23/BASES.md:1–30, 55–65, 118–126`; `PROTOCOLO_D23…:27–50` | ✅ |
| `origin/validacoes-2:pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md:13, 21, 30, 45, 123, 142, 160, 188` | ✅ |
| `origin/validacoes-2:pesquisa/sab_v2/d38.py` (`ler_quadros`, glob `*_quadro.csv`, descarte n = 0) | ✅ |
| `origin/validacoes-2:pesquisa/sab_v2/d39_evaonline.py:1–4` ("independente") | ✅ |
| `origin/validacoes-2:pesquisa/sab_v2/d37_u.py:~155–160` (cache sem versão) | ✅ |
| `origin/validacoes-2:rotinas/conferencia/fila.py:613–650` (d37_* com `depois_de`, sem `depois_de_ok`) e diff 6aea905 → origin | ✅ |
| `git log`/`git diff --stat 6aea905 origin/validacoes-2` dos arquivos de conferência | ✅ |
| `git ls-tree origin/validacoes-2 pesquisa/resultados_d37/` (9 `*_quadro.csv`) | ✅ |
| `entrega/base_07/originais_somente_registro/O0_motor_mestre_V1_0_SAB_V1_historico.py:115, 180–224` | ✅ |
| `entrega/base_07/03_matriz_gfs_v2_1.py:1–3, 17–21, 88–100` | ✅ |
| `origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:36–46` | ✅ |
| `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py:760–782, 843–852, 1228–1260` | ✅ |
| `.task-notes/…G2KB8…/working-notes.md` (inteiro); `.task-notes/…T3Xr…/working-notes.md:20–40` | ✅ |
| `sab_v2_preparo/REVISAO_CONFERENCIAS.md` (inteiro); `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md:1–5` | ✅ |
| Frase do responsável "Pode registrar com (c)" na linha do tempo do projeto | ❌ não aberta (ferramentas vetadas); só nos registros |
| Durre et al. 2010, JAMC 49:1615, tabela 1 (PRCP > 1828,8 mm) — PDF em ncei.noaa.gov/pub/data/ghcn/daily/papers/durre-menne-etal2010.pdf | ✅ |
| OMM, tabela de recordes de 25/07/2025: 1.825 mm em 24 h, Foc-Foc, 7–8/01/1966 — public.wmo.int/sites/default/files/2025-07/Table_Records_25Jul2025.pdf | ✅ |
| Allen et al. 1998, FAO-56, cap. 6 (Kc 5–10% e 15–20% acima da referência; Kc > 1 com solo molhado; picos 1,0–1,2) — fao.org/3/X0490E/x0490e0a.htm | ✅ |
| FAO-56 eq. 72 (Kc_max 1,05–1,30) | ❌ não aberta |
| Interceptação em floresta úmida com ETr > ETo (artigo específico) | ❌ não conferido |
| Zeri et al., Mendeley Data doi 10.17632/xrk5rfcpvg.2: CC BY 4.0, 360 estações, ago/2015–abr/2019, 0,1 e 0,2 m — data.mendeley.com/datasets/xrk5rfcpvg/2 | ✅ |
| Dorigo et al. 2021 (ISMN sem rede no Brasil) | ❌ não reaberto nesta rodada |
| Data da troca GFS v16 → v17 | ❌ não conferida |


---

## Anexo: A_GRAVACAO_MOTOR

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


---

## Anexo: B_DECISAO_V2

# Frente B: código que decide o SAB_V2 e a V1.9, comparado com os protocolos

Auditoria só de leitura. Feita em 12/12/2026 sobre o sab-pedidos no ramo validacoes-2, commit 4cadc24b (11/12/2026 23:35 UTC).
Nenhum arquivo dos clones foi alterado. Nada foi rodado no Earth Engine.

Limite importante: o clone é raso. O validacoes-2 tem só 60 commits, e a fronteira é 0d08cdce (11/12 05:15 UTC).
Os outros ramos têm histórico até 07/12. O intervalo de 07/12 a 11/12 05:15 não pôde ser lido no git, e o `gh api` foi recusado (403).
Por isso, a regra 5 (seção 1, achado N7) foi conferida pelas datas escritas nos protocolos, nos registros e nos cabeçalhos dos resultados, e não pelo git log.

Contagem: 0 crítico, 2 altos, 7 médios e 10 baixos.

---

## 1. Achados, em ordem de gravidade

### N1: em 2026, o "Sul sem fator (λ = 0)" do SAB_V2 não está no código do P1 nem do P2
- **Gravidade:** Alto
- **Onde:**
  - PROTOCOLO_D37*.md:20, que define o SAB_V2;
  - pesquisa/sab_v2/d37_aprovacao.py:947–948 (parte_p1);
  - pesquisa/chuva/d24_automaticas.py:269–272;
  - pesquisa/chuva/d17_analise.py:30–36.
- **Evidência:**
  - Protocolo, linha 20: "F2w (...) e, por cima, o X7reg (...); em 2026, também o Sul sem fator (λ = 0)".
  - d37_aprovacao.py:947: `F2w = (0.5 * X1 + 0.5 * F2)` e, na 948, `V2 = x7reg(E, F2w, ...)`.
  - X1 vem de d24_automaticas.py:269: `x0 = np.where((DIAS.year == 2026)[None, :], sab, x0c)`.
  - Na 271: `raz = ... A.RAZAO[k].get(r, 1.0)`. Na 272: `x1 = x0 * raz[:, DIAS.month...]`.
  - Em d17_analise.py:30–36, a RAZAO tem o Sul (por exemplo, 5: 'Sul': 1.1449). O fator do Sul fica aplicado também em 2026.
  - `grep -n "lambda\|λ"` em d37_aprovacao.py só acha funções lambda, nas linhas 1051, 1329 e 1330.
  - Nenhum quadro nem texto (P1.md, P2.md, RESUMO) fala em λ.
- **Por que é furo:** o D38 decide a precipitação de 2026 no Sul, e a do Brasil, que contém o Sul, sobre um candidato diferente do SAB_V2 que o protocolo definiu. A linha "2026" do P1 e o quadro do D38 que vem dela (NAO_INFERIORIDADE.md, P1 2026) avaliam outra correção.
  - Se o `sab` de 2026 extraído pelo D24 já era V1.8 (já com a RAZAO), o fator do Sul entra duas vezes em 2026. Isso não foi conferido; ver seção 3.
- **Correção sugerida:** no P1 e no P2, para 2026 e região Sul, usar RAZAO = 1 em X1 antes de montar o F2w (ou o candidato definido). Refazer P1 e P2 de 2026 e o quadro do D38. Declarar em emenda.
- **Status:** NOVO.

### N2: a regra "medida só sobre o P1 e sem melhora no P2 fica só para 2026" (D37 §4) não está no código, e o P1 tem um período "2000–2026" fora do protocolo
- **Gravidade:** Alto
- **Onde:**
  - PROTOCOLO_D37*.md:64–65 e :51;
  - d37_aprovacao.py:952–953 (períodos do P1) e 434–448 (recomendar);
  - resultados_d38/NAO_INFERIORIDADE.md, linhas da tabela do P1.
- **Evidência:**
  - Protocolo, linhas 64–65: "Uma correção que só foi medida sobre a base ERA5-Land (P1) e não melhora no P2 fica só para 2026 e a previsão, não para o histórico."
  - Linha 51: estratos do P1 "2000–2012, 2013–2025, 2026".
  - Código, 952–953: `periodos = {'2000–2012': ..., '2013–2025': ..., '2026': ..., '2000–2026': np.ones(len(anos), bool)}`.
  - recomendar() (434–448) não cruza P1 com P2.
  - O D38 lista o P1 2000–2012, 2013–2025 e 2000–2026 como decisões ("executar…") do histórico.
- **Por que é furo:**
  - Uma melhora vista só no P1 pode aprovar a correção para o histórico, o que o protocolo proíbe.
  - O período 2000–2026 não foi fixado e contém 2000–2012, os anos em que o X7reg foi ajustado (o `DIAS.year <= 2012` da linha 948). A conferência mistura anos de ajuste.
- **Correção sugerida:**
  - Tirar o período '2000–2026' do P1 ou marcá-lo como descritivo, sem entrar no D38.
  - Implementar a regra P1 × P2 em recomendar() e na consolidação do D38.
  - No P1, só os anos 2013–2025 e 2026 contam como teste fora da amostra.
- **Status:** NOVO.

### N3: o D38 ignora os vetos de detecção (POD) e de alarme falso (FAR) que o D37 fixou
- **Gravidade:** Médio
- **Onde:**
  - d38.py:30–33 (MARGEM_ABS);
  - d37_aprovacao.py:43;
  - NAO_INFERIORIDADE.md:1970, 2026 e 2082.
- **Evidência:**
  - d37_aprovacao.py:43 tem `'pod': ('detecção ≥ 1 mm %', 3.0, ...)` e `'far': (..., 3.0, ...)`.
  - MARGEM_ABS do D38 não tem essas métricas, e o resultado sai 'sem_margem'.
  - NAO_INFERIORIDADE.md:1970: "P2A 1961–2025 região Nordeste detecção ≥ 1 mm % ... -3.160 pontos (IC -3.691 a -2.010) | 0.011 | veto | sem_margem". O mesmo acontece no semiárido (2026) e no muito úmido (2082).
- **Por que é furo:** a emenda 1, item 1 do D38 diz que valem as margens que o D37 fixou. Três vetos do D37 somem no D38. Hoje não mudam nenhuma decisão, porque o P2A não decide sozinho, mas a regra escrita não é a executada.
- **Correção sugerida:** pôr 'detecção ≥ 1 mm %' e 'alarme falso ≥ 1 mm %' com 3,0 em MARGEM_ABS (FAR em MENOR_MELHOR) e refazer o quadro.
- **Status:** NOVO.

### N4: o T4 contra o MGB (emenda 13 do D37) não está no T4_quadro.csv nem no D38
- **Gravidade:** Médio
- **Onde:**
  - d37_resto.py:110–115;
  - resultados_d37/T4_quadro.csv;
  - dados/camels_d12/e13_mensal.csv.gz.
- **Evidência:**
  - O código, nas linhas 110–114, acrescenta `('MGB (CAMELS-BR)', ...)` se o arquivo existir, e ele existe hoje (`find` acha pesquisa/dados/camels_d12/e13_mensal.csv.gz).
  - O T4_quadro.csv tem só "T4 GLEAM (CAMELS-BR)" (88 linhas) e "T4 MOD16" (44 linhas).
  - O T4.md é de 08/12 15:12, anterior à extração da emenda 13.
- **Por que é furo:** a emenda 13, item 4 manda o T4 MGB entrar no T4_quadro e ser lido pelo D38. A decisão da evapotranspiração real no D38 foi tomada sem essa referência.
- **Correção sugerida:** refazer o T4 (pedido `T4` na fila) e depois o D38.
- **Status:** NOVO.

### N5: as metades de conferência do P2 são sorteadas de novo a cada execução, sobre um conjunto que depende dos dados
- **Gravidade:** Médio
- **Onde:** d37_aprovacao.py:1005–1012 e 1060–1065 (parte_p2).
- **Evidência:**
  - O sorteio por região é feito sobre os postos com ≥ 3 × 365 dias até NDIAS.
  - Não há lista congelada nem SHA dos postos de escolha e de conferência. Já o P1 usa a lista fixa de dados/d24/estacoes.csv, em d35_tratamentos.py:102–110.
- **Por que é furo:**
  - Se o número de postos válidos muda (mais dias, novo recorte), os postos trocam de metade.
  - A emenda 4, item 3 do D38 pede "postos nunca usados" na fase 2, e isso não pode ser garantido sem a lista gravada.
- **Correção sugerida:** gravar a lista dos postos de conferência do P2 (CSV com SHA-256) e lê-la nas próximas execuções.
- **Status:** NOVO.

### N6: o QC §3 do D38 reprova estações pela discordância com a V1.7, que é uma das versões comparadas
- **Gravidade:** Médio
- **Onde:** d38.py:378, com o QC nas linhas 328–465.
- **Evidência:** o desvio é `ln(s17/e)` menos a mediana das vizinhas. As estações que mais discordam da V1.7 saem, e depois a tabela principal compara V1.7 → V1.8 sobre as restantes.
- **Por que é furo:** é uma autocomparação parcial: as estações são escolhidas pela própria base da comparação. O efeito tende a favorecer a V1.7 na comparação. O próprio protocolo D38 §3 prescreve isso, então o código segue o texto e o furo está no desenho.
- **Correção sugerida:** fazer o QC contra as vizinhas observadas (posto contra postos) ou contra uma referência que não entre na comparação. Ou declarar a limitação e mostrar a sensibilidade sem o QC.
- **Status:** NOVO. Não está nos 11 pontos.

### N7: regra 5, limiares e métricas mudados depois de haver resultado gravado
- **Gravidade:** Médio
- **Onde:**
  - D38 §1.1 (métrica principal = |viés| para todas as variáveis, contra o KGE do escoamento no D37 §4 e no B5 da emenda 6 do D37);
  - D38, emenda 1, item 2 (umidade do solo 0,01 → 0,005);
  - registro/SAB_V2_DECISOES.md:166;
  - d38.py:28–29.
- **Evidência:**
  - d38.py:28 diz "0,005 m³/m³ (...) no lugar dos 0,01 m³/m³ do §1.2 (fixada em 09/12/2026, 09h52)".
  - O registro B1 (linha 166) cita "D38 §1 (já rodado)" com os números de U2 e U1 antes dessa emenda.
  - A emenda diz "sem ver número por estrato". Mas o resultado do Brasil já tinha sido visto: U2 |viés| 0,0582 → 0,0524 (−0,0058), U1 2026 −0,0078 (U_quadro.csv).
  - Com 0,01, a mudança no Brasil fica dentro da margem nos dois sentidos. Com 0,005, a decisão pode mudar de classe nos estratos.
  - A troca do KGE por |viés| no escoamento (07/12) veio depois dos quadros B de 06/12 e não foi declarada como desvio.
- **Situação dos números:**
  - Conferi que, no B5 do Brasil, o KGE também melhora, então a troca de métrica principal não muda o resultado de hoje.
  - Para a margem do solo, não refiz a classificação com 0,01 para saber se algum estrato mudou.
- **Outras mudanças feitas depois de haver resultado, todas declaradas como desvio no texto:**
  - D38, emenda 2, item h;
  - D38, emenda 4 (fase 2, depois do quadro final);
  - D35, emenda 12 (o Sul volta à V1.8, `sim.FORA_V19R`);
  - D37, emenda 11 (sensibilidades).
- **Por que é furo:** a regra 5 manda fixar antes de rodar. As duas primeiras mudanças acima foram feitas depois de haver números e não estão marcadas como desvio.
- **Correção sugerida:** registrar as duas como desvio declarado e mostrar no D38 a classificação com a margem e a métrica originais ao lado das novas.
- **Status:** NOVO. O histórico git de 07/12 a 11/12 não pôde ser lido (clone raso).

### N8: a guarda e o veto da V1.9 revista usam o N_MIN 10 do D38, mas a emenda 12 do D35 decide com ≥ 5 estações
- **Gravidade:** Médio
- **Onde:** cascata/v19r.py:468–469 (d38.classificar com r.n); d38.py:49 (`N_MIN = 10`); PROTOCOLO_D35, emenda 12 (MIN_EST 5).
- **Evidência:** `t['classe'] = [d38.classificar(r.metrica, r.v18, r.mud, r.lo, r.hi, r.n, ...)]`. Com n de 5 a 9, a classe é 'pequeno'. guarda_volta (473–479) só volta região com `classe == 'veto'`.
- **Por que é furo:** uma rede com 5 a 9 estações numa região entra na decisão da célula (MIN_EST 5), mas nunca veta. Uma piora real nessas redes passa sem voltar à V1.8.
- **Correção sugerida:** usar o mesmo mínimo nos dois lados, ou declarar que estratos de 5 a 9 estações não vetam. Mostrar quantos (região, rede) caíram em 'pequeno'.
- **Status:** NOVO. Relacionado ao ponto 10 da revisão (a guarda passa com qualquer número de redes), mas é outro mecanismo.

### N9: pesos por colocação tripla da V19R com R² ausente viram peso 1 sem aviso, e são estimados com as duas metades
- **Gravidade:** Médio
- **Onde:** cascata/v19r.py:490–504 (pesos_tc) e 634–641 (metades).
- **Evidência:** quando o R² sai NaN, o peso cai em 1 sem registro. Os pesos usam todas as estações, inclusive as da metade de conferência.
- **Por que é furo:** a metade de conferência entra, em parte, na escolha (vazamento pequeno). Um peso que falha vira peso cheio sem aparecer em nenhum relatório.
- **Correção sugerida:** estimar os pesos só na metade de escolha, contar e listar os NaN, e decidir antes o que fazer com eles.
- **Status:** NOVO.

### N10: casos que somem em silêncio fora da lista da revisão
- **Gravidade:** Baixo
- **Onde:**
  - d37_m1.py:150–152 (arquivo ilegível pulado só com print);
  - m7reg_sim.py:170–171 (`except: pass`);
  - m7reg_sim.py:271–272 (`except ... continue` na leitura do MapBiomas);
  - d38.py:136–137 (linhas com n = 0 ou NaN saem; ver ponto 10).
- **Por que é furo:** a perda não é contada no relatório, então um quadro pode decidir sobre menos estações do que diz.
- **Correção sugerida:** contar e escrever o número de casos descartados em cada saída.
- **Status:** NOVO (exceto d38.py:136, que é o ponto 10).

### N11: o D38 rotula a evapotranspiração real anual como mm/mês
- **Gravidade:** Baixo
- **Onde:** d38.py:47 (`UNIDADE_VAR = {... 'T': 'mm/mês' ...}`); NAO_INFERIORIDADE.md:354 e 596; LOCAL.md:215.
- **Evidência:** T1 a T5a são anuais (ano hidrológico). O NAO_INFERIORIDADE mostra MAE 139,476 "mm/mês", e o LOCAL.md diz mm/ano.
- **Correção sugerida:** 'T': 'mm/ano' (e conferir 'B').
- **Status:** NOVO.

### N12: o rótulo VARIAVEL['T5'] está errado
- **Gravidade:** Baixo
- **Onde:** d38.py:39–40.
- **Evidência:** `'T5': 'evapotranspiração real × balanço hídrico'`, mas o T5 do D37 compara com o GLEAM (PROTOCOLO_D37:317–320 e 349: T5a, evapotranspiração real anual × E; T5b, transpiração × Et e Eb). O balanço hídrico é o do T1 ao T3.
- **Correção sugerida:** corrigir o texto.
- **Status:** NOVO.

### N13: o texto diz "falha de 5 dias" e o código usa no máximo 3 dias seguidos
- **Gravidade:** Baixo
- **Onde:** d37_aprovacao.py:141 (REGRAS_MES 'mensal' (0.9, 4)) contra 915–916 e 976.
- **Correção sugerida:** alinhar o texto ao código (ou o código ao protocolo, se o protocolo diz 5).
- **Status:** NOVO.

### N14: o deslocamento de dia do P2 testa só {0, −1}, e o protocolo diz −1, 0 e +1; o de 2026 é aplicado por cima do histórico
- **Gravidade:** Baixo
- **Onde:** d37_aprovacao.py:1042 (`def desloca`), 1051 (`desloca(P26[am26], k)`) e 1055 (`P[:, i26] = desloca(P26, lag26)`).
- **Por que é furo:** um teste a menos do que o fixado. O rótulo do deslocamento de 2026 sugere absoluto, mas ele é relativo ao do histórico.
- **Correção sugerida:** testar os três e explicar o rótulo.
- **Status:** NOVO.

### N15: a classificação 'nao_inferior' do D38 inclui mudança = 0
- **Gravidade:** Baixo
- **Onde:** d38.py:92–110 (classificar).
- **Por que é furo:** o §1 do D38 pede a estimativa "do lado bom". Com zero exato, uma variável sem nenhuma mudança conta como não inferior. É de efeito pequeno.
- **Status:** NOVO.

### N16: anos 2026/2027 fixos no código
- **Gravidade:** Baixo
- **Onde:** m2_pixels.py (ANOS até 2027 e MESES_2026).
- **Por que é furo:** em 2027, o código não acompanha o ano sem edição manual.
- **Status:** NOVO.

### N17: o período do MOD16 é rotulado '2001–2018', mas os dados começam em 2002
- **Gravidade:** Baixo
- **Onde:** d37_resto.py:107 (`(2002, 2018)`) e o rótulo f'2001–{a1}' na linha 118.
- **Status:** NOVO.

### N18: o comentário do erro da umidade do solo em decidir.py descreve outra coisa
- **Gravidade:** Baixo
- **Onde:** cascata/decidir.py, função erro().
- **Evidência:** o comentário diz "viés médio absoluto do ponto". O código calcula |viés médio do conjunto|.
- **Status:** NOVO.

### N19: o RESUMO do D37 mostra números de U que não batem com o U_quadro.csv atual
- **Gravidade:** Baixo (é sintoma do ponto 2)
- **Onde:** resultados_d37/RESUMO_SAB_V2.md:14 contra U_quadro.csv (Brasil).
- **Evidência:**
  - RESUMO: "U2 SMAP 2015–2023: 0.070 → 0.058 (-0.012; melhora)" e "U1 SMAP 2026: 0.063 → 0.054 (-0.008; neutro)".
  - CSV: U2 0,0582 → 0,0524 (−0,0058; neutro) e U1 0,0567 → 0,0489 (−0,0078; melhora).
  - A classe se inverte nos dois.
  - O RESUMO_SAB_V2.md:43 diz que a umidade do solo em 2026 "não aprovada (... neutro)", mas o quadro atual dá 'melhora' no U1 do Brasil.
- **Status:** JÁ CONHECIDO, ponto 2. Acrescento a evidência numérica.

---

## 2. Status dos já conhecidos

Os 11 pontos são os de /mnt/project-files/sab_v2_preparo/REVISAO_CONFERENCIAS.md, revisados em 6aea905.

Depois daquele commit, só mudaram sim.py, v19r.py (+1 linha perto da 1332), v18_diario.py, fila.py, PROTOCOLO_D35 (desvio do Sul) e d39_teste_bandas.py (novo). As linhas abaixo foram reabertas agora em 4cadc24.

| # | Ponto | Status | Linha atual |
|---|---|---|---|
| 1 | D38 lê quadros que não devia (todo `*_quadro.csv`) | não corrigido | d38.py:131 (`glob ... '*_quadro.csv'`) |
| 2 | RESUMO do D37 velho e incompleto | não corrigido | d37_aprovacao.py:1121–1157; RESUMO linha 1 "07/12/2026 09:03"; ver N19 |
| 3 | ok_ambas no P1 (escolha usa a conferência) | não corrigido | d35_tratamentos.py:631–632 |
| 4 | V1.9 diária | corrigido em boa parte em 92d4c23 (v18_diario.py); não reconferido | — |
| 5 | U: mesmo SMAP, todas as células, cache sem versão | não corrigido | d37_u.py:158 (cache), 395–443 |
| 6 | T1/T2/T3 com o mesmo P − Q | não corrigido | FAMILIA em d38.py:44–45 junta os três |
| 7 | M7reg sem teste contra vazão (conferência compara direção com o próprio modelo) | não corrigido | m7reg_sim.py:25–26; o mesmo padrão aparece na conferência (c) de m2_pixels.py, que compara com d33_bacias_2026 |
| 8 | INMET tratado como independente | não corrigido | d39_evaonline.py:3 |
| 9 | P2A com todos os postos | não corrigido | d37_aprovacao.py:1075 |
| 10 | Casos que somem em silêncio; Holm; guarda | não corrigido | d38.py:136–137; v19r.py:1074, 1085, 1104 (`except Exception`); guarda em v19r.py:477 passa com qualquer número de redes (`bool(len(g)) and ...all()`) |
| 11 | D29 e menores | não corrigido | d29_incerteza.py:17 (semente fixa 20261201), 24, 30 |

Os já conhecidos das auditorias de unidades e da emenda 3 do D39 não são retomados aqui. Nesta frente não achei nada no código de decisão que os contradiga.

---

## 3. O que não deu para abrir ou conferir

- **Histórico git de 07/12 a 11/12 05:15 UTC:** o clone é raso e o `gh api` foi recusado (403). Por isso, o N7 não tem hash de commit; usei as datas escritas nos textos.
- **Se o `sab` de 2026 extraído pelo D24 era V1.7 ou V1.8:** isso decide se, no N1, o fator do Sul em 2026 entra uma ou duas vezes.
- **Margem do solo:** não refiz a classificação de U com 0,01 por estrato (N7).
- **sab-motor:** não aberto nesta frente.
- **Não lidos em detalhe:**
  - cascata/testes.py, historico.py, alternativas.py, metricas.py, estratos.py e v19.py;
  - pesquisa/d30*;
  - sab_v2/gleam_sonda.py e d39_cota_ee;
  - resultados_cascata/V19R_TECNICA.md.
- **V19R:** a V19R_DECISAO.md (11/12 18:30) foi conferida contra a V19R_CONFERENCIA.csv e bate.
  - Brasil: todas as linhas 'nao_inferior', guarda ok.
  - Sul no SMAP: L2 MAE 0,0810 → 0,0781, Holm 0,036, a única 'melhora'. Isso confere com o texto do desvio do Sul na emenda 12 do D35.

---

## 4. Conferência das fontes

Cada citação foi reaberta agora com sed -n ou grep -n, em 4cadc24, exceto onde indicado.

| Citação | Conferida |
|---|---|
| PROTOCOLO_D37:20 "em 2026, também o Sul sem fator (λ = 0)" | ✅ |
| PROTOCOLO_D37:51 (períodos do P1) e 64–65 (regra P1 × P2) | ✅ |
| d37_aprovacao.py:947–948 (F2w e V2) e 952–953 (período 2000–2026) | ✅ |
| d37_aprovacao.py:43 (pod/far 3,0) | ✅ |
| d37_aprovacao.py:141, 915–916 e 976 (3 contra 5 dias) | ✅ (lido na sessão anterior, mesmo commit) |
| d37_aprovacao.py:1005–1012, 1060–1065 e 1075 (metades e P2A) | ✅ (1075 reaberta agora; as outras lidas na sessão anterior, mesmo commit) |
| d37_aprovacao.py:1051 (desloca de 2026) | ✅ |
| d24_automaticas.py:269–272 (x0 de 2026 = sab; x1 = x0 × RAZAO) | ✅ |
| d17_analise.py:30–36 (RAZAO com o Sul) | ✅ |
| d38.py:28–33 (MARGEM_UMIDADE e MARGEM_ABS sem POD/FAR) | ✅ |
| d38.py:39–40 (VARIAVEL T5), 47 (UNIDADE_VAR) e 49 (N_MIN 10) | ✅ |
| d38.py:131–142 (leitura dos quadros, n > 0, split do estrato) | ✅ |
| d38.py:378 (ln(s17/e)) | ✅ (lido na sessão anterior, mesmo commit) |
| NAO_INFERIORIDADE.md:1970, 2026 e 2082 (vetos de detecção como sem_margem) | ✅ |
| NAO_INFERIORIDADE.md:354 e 596 (mm/mês) e LOCAL.md:215 (mm/ano) | ✅ (sessão anterior) |
| T4_quadro.csv só com GLEAM e MOD16; d37_resto.py:107–118; e13_mensal.csv.gz existe | ✅ |
| U_quadro.csv (Brasil) e RESUMO_SAB_V2.md:14 e 43 | ✅ |
| registro/SAB_V2_DECISOES.md:166 (B1 cita o D38 já rodado) | ✅ (sessão anterior) |
| d35_tratamentos.py:631–632 (ok_ambas) | ✅ |
| m7reg_sim.py:25–26 | ✅ |
| m7reg_sim.py:170–171 e 271–272 | ✅ (sessão anterior) |
| d37_u.py:158 (cache) | ✅ |
| d39_evaonline.py:3 | ✅ |
| v19r.py:466–479 (Holm, classificar, guarda) | ✅ |
| v19r.py:1074, 1085 e 1104 (except) | ✅ |
| v19r.py:490–504 (pesos_tc) | ✅ (sessão anterior) |
| d29_incerteza.py:17, 24 e 30 | ✅ |
| d37_m1.py:150–152 | ✅ (sessão anterior) |
| decidir.py, função erro() | ✅ (sessão anterior; linha exata não anotada) |
| m2_pixels.py (ANOS e MESES_2026 fixos) | ✅ (sessão anterior; linha exata não anotada) |
| Histórico git das margens entre 07/12 e 11/12 | ❌ não conferido (clone raso, gh 403) |
| Versão do `sab` de 2026 no D24 | ❌ não conferido |


---

## Anexo: C_PREVISAO_CAPA_PEDIDO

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


---

## Anexo: D_HISTORICO_FILA_TESTES

# Frente D — dados históricos 1961–2025, 2026 (pesquisa fora do sab_v2), fila e testes

Auditoria só de leitura. Clones:
- sab-pedidos: ramo validacoes-2, 4cadc24.
- sab-motor: main dc37e5e; origin/claude/tender-maxwell-6ka6dt para a V1.8.

Nada foi alterado nos clones. Os testes rodaram numa cópia em /tmp, feita com `git archive HEAD`. Nada rodou no Earth Engine.

Resumo dos achados: **crítico 0 · alto 1 · médio 8 · baixo 8**.

---

## 1. Achados, por gravidade

### ALTO

#### D-01 — Análises do D37 sem `depois_de_ok` rodam sobre extração que falhou (JÁ CONHECIDO, NÃO CORRIGIDO)
- **Onde:**
  - `rotinas/conferencia/fila.py:879-893` (pode);
  - tarefas em `fila.py:629` (d37_p2), `:638` (d37_m1_analise), `:648` (d37_u_analise), `:672` (d37_t5), `:686` (d37_t4), `:702` (d37_e13), `:705` (d37_s_extrair), `:708` (d37_s);
  - também `:367` (d29_incerteza), `:200` (por_mes), `:203` (metricas).
  - Em `REVISAO_CONFERENCIAS.md` o problema estava citado como fila.py:642 e :702; as linhas mudaram.
- **Evidência:**
  - `fila.py:888` `falta = [x for x in antes if sit[x] not in ('ok', 'falhou')]`
  - `fila.py:891-893` `falhou = [...]` / `if falhou and t.get('depois_de_ok'): return False, ...`
  - `fila.py:708-709`: d37_s tem `'depois_de': 'd37_s_extrair'` e nenhum `depois_de_ok`.
  - Contagem no TAREFAS atual: 34 tarefas têm `depois_de` sem `depois_de_ok`.
  - O caso já aconteceu, no estado `fila_estado_d37_u_celulas_d37_s_extrair_d37_s.json`:
    - d37_s_extrair: `falhou`, 07/12 04:19;
    - d37_s: `ok`, 07/12 04:20.
    - Foi refeito em 09/12, no arquivo `fila_estado_d37_s_extrair_d37_s.json`, as duas `ok`.
- **Por que é falha:** uma análise que alimenta a aprovação da V2 termina "ok" sobre dados incompletos. O resumo e o painel mostram ok.
- **Agravante:** `testes/teste_fila.py:59` consagra o comportamento: `confere(f.pode(b, {'a': {'situacao': 'falhou'}}, ...)[0], 'depois_de: anterior falhou também libera')`. Nenhum teste confere que as análises reais do TAREFAS têm `depois_de_ok`.
- **Correção sugerida:**
  - tornar `depois_de_ok` o padrão (falhou segura). Deixar uma marca explícita (`aceita_falha: True`) só nas poucas tarefas que de fato toleram falha.
  - Acrescentar ao teste_fila uma verificação sobre o TAREFAS real: toda tarefa cujo cmd contém `analise` ou cujo `resultado` é `.md` precisa ter `depois_de_ok`.

### MÉDIO

#### D-02 — `depois_de_ok` aceita dependência "ok" que ficou velha: a etapa de antes foi refeita depois dela (NOVO)
- **Onde:** `fila.py:879-893` e `fila.py:804-818` (situacao_dep). Cadeia v19r em `fila.py:544-552`.
- **Evidência:**
  - `fila.py:546-552`: v19r_ensaio `'depois_de': 'v19r_analise', 'depois_de_ok': True`; v19r_asset `'depois_de': 'v19r_ensaio', 'depois_de_ok': True`.
  - Estados atuais:
    - v19r_ensaio: `ok`, fim 09/12 15:27 (arquivo `..._v19r_baixar_..._v19r_conferir.json`);
    - v19r_analise: refeita `ok`, fim 11/12 04:46 (arquivo `..._v19r_analise_v19r_asset_...json`);
    - v19r_asset: rodou de novo, ok 11/12 17:44 e depois `rodando` desde 11/12 20:04.
  - O asset foi liberado por um ensaio que conferiu a análise antiga.
- **Por que é falha:** pode() olha só a situação da dependência, não se ela terminou depois da dependência dela. Uma etapa refeita não invalida as etapas seguintes que já estavam ok.
- **Gravidade:** médio. O asset é só SAB_SIM; para SAB_V1 vale o "pode" do responsável.
- **Correção sugerida:** em pode(), exigir `_quando(dep) >= _quando(dep_da_dep)` ao longo da cadeia. Ou, ao refazer uma tarefa, voltar para `pendente` as que dependem dela.

#### D-03 — Gancho `estado_sab.py` na main ainda fixa o ano 2026 (NOVO)
- **Onde:** `origin/main:.claude/hooks/estado_sab.py:20-27`. Último commit desse arquivo na main: de0fab21, 09/12. No validacoes-2 já existe `quando(e, agora)` (`.claude/hooks/estado_sab.py:21-29`).
- **Evidência (main):** `return datetime.strptime(f"2026/{e[k]}", "%Y/%d/%m %H:%M")`.
- **Por que é falha:**
  - O SessionStart roda a cópia do ramo aberto, que por padrão é a main.
  - A partir de janeiro de 2027, uma marca "03/01" vira 03/01/2026 e perde para "28/12". O resumo inicial, em que a regra 12 se apoia, mostra o estado velho como o mais novo.
  - O commit b450588 e o teste_virada_ano.py corrigiram só o validacoes-2.
- **Correção sugerida:** levar o `quando` novo do gancho para a main antes de 01/01/2027, e também o workflow `rotina_conferencia.yml`: na main ele não tem a entrada `so`, como confirmado com `git show origin/main:...`.

#### D-04 — `ler()` junta os arquivos de estado em ordem arbitrária e ignora JSON corrompido em silêncio (NOVO)
- **Onde:** `fila.py:770-777`.
- **Evidência:**
  - `for arq in sorted(glob.glob(...'fila_estado*.json')), key=lambda a: a == ARQ_ESTADO):` — a chave só põe o arquivo da própria cadeia por último. Entre os outros, vale a ordem do glob, não o horário.
  - `except (OSError, ValueError): pass`.
  - `situacao_dep` (`:804-818`) só corrige a ordem para arquivos cujo nome contém o id da dependência (`x not in os.path.basename(arq)`).
  - Hoje há 13 tarefas com situações diferentes entre arquivos: cascata_e0_testes, v18e_ensaio, k26_rodada2 (`rodando` velho em fila_estado.json, de 29/11), d37_s_extrair, d37_u_hist, m7reg_asset, v19r_*, entre outras.
- **Por que é falha:**
  - Uma dependência que não dá nome a nenhuma cadeia pode ser lida de um arquivo velho: ok ou falhou de outra rodada.
  - Um arquivo corrompido, por exemplo num conflito de merge, some sem aviso, e a tarefa volta a parecer "sem situação".
- **Correção sugerida:** juntar entrada por entrada pelo `_quando` mais novo, como já faz `situacao_dep`, e registrar no LOG o arquivo que não abriu.

#### D-05 — `subir()` usa `pull --rebase -X theirs` com `ok=True`: falha silenciosa, e o lado do robô ganha os conflitos (NOVO)
- **Onde:** `fila.py:866` (`git('pull', '-q', '--rebase', '-X', 'theirs', 'origin', ramo, ok=True)`). O mesmo padrão aparece em `fila.py:951` e `:980` e em `rotinas/conferencia/vigia_fila.py:154` (estes três sem reabrir a linha agora; ver parte 4).
- **Evidência:**
  - Num rebase, "theirs" são os commits locais que estão sendo reaplicados. Num conflito em `registro/` ou `REGISTRO_GERAL.md`, vence a versão do job.
  - Se os 5 pushes falham, o laço (`:865-876`) termina sem erro nem aviso.
- **Por que é falha:**
  - Uma edição manual do registro pode ser sobrescrita por um job.
  - Um resultado pode não subir, sem alerta: o estado fica ok no runner e pendente no repositório.
- **Correção sugerida:**
  - Fora de `rotinas/conferencia/fila_estado*`, não usar `-X theirs`.
  - Após o 5º push falho, sair com erro, ou abrir aviso pela issue de alertas.

#### D-06 — D20 usou a banda errada do ERA5-Land para a transpiração (NOVO)
- **Onde:** `pesquisa/solo/d20_extrair.py:19-20`.
- **Evidência:**
  - `'transp': 'evaporation_from_vegetation_transpiration'`.
  - Pela convenção do próprio projeto (`registro/PADRAO_NOMES_SAB_V2.md:65-67`: "Transpiração da vegetação: vem da banda evaporation_from_bare_soil_sum ... três componentes ... estão trocados"), essa banda é a evaporação de águas abertas.
  - `pesquisa/resultados_d20/RESULTADOS.md:14`: "transp +31.33%". As outras variáveis mudam menos de 0,5%.
- **Por que é falha:** a condição 3 do D20 (médias mudam ≤ ±1%) falhou por causa de uma variável que não é a transpiração.
- **Gravidade:** médio. A decisão final ("fica J0") não muda, porque as condições 1 e 2 também falharam (`RESULTADOS.md`, tabela de condições). Mas o número +31% está registrado como se fosse da transpiração.
- **Correção sugerida:** trocar para `evaporation_from_bare_soil`, refazer só a linha da transpiração e anotar no RESULTADOS.

#### D-07 — MOD16 mensal somado pelo início do composto de 8 dias (NOVO; inferência)
- **Onde:** `pesquisa/validar_multifonte.py:133-141` (ref_mod16), chamado em `:170-180` com `ini` = dia 1 do mês e `fim` = dia 1 do mês seguinte.
- **Evidência:**
  - `c = ee.ImageCollection('MODIS/061/MOD16A2GF').filterDate(ini, fim)` e `.multiply(0.1)).sum()`.
  - filterDate pega os compostos que começam no mês. Cada um cobre 8 dias, o último do ano 5 ou 6.
- **Por que é falha (inferência, sem rodar no EE):**
  - O "mês" do MOD16 cobre de 24 a 32 dias, conforme caiam 3 ou 4 inícios no mês, e invade o mês seguinte.
  - O SAB, somado no mês civil, é comparado com um total de até ±25% de diferença de duração.
- **Correção sugerida:** ponderar cada composto pela fração de dias dentro do mês, ou converter para mm/dia (÷ dias do composto) e multiplicar pelos dias do mês.

#### D-08 — BR-DWGD: máscara só pela chuva; nas bandas de 8 bits o valor cru 0 vira negativo ou UR 0% (NOVO; não conferido no EE)
- **Onde:**
  - `sab_pedido.py:1014-1034` (`_brdwgd_do_dia`; a cópia antiga em `entrega/extras/.../sab_pedido.py:889-910` é igual);
  - os mesmos coeficientes em `rotinas/k26/K26_auditoria_final.py:1068-1069` e `:1158-1159` e em `pesquisa/extrair_dados.py:114-115`.
- **Evidência:**
  - `ok = br.select('pr').gt(-32768)` e `dec(b, e, a)` = `updateMask(ok).multiply(e).add(a)`.
  - `rh = dec('RH', 0.39370079, -0.393701).clamp(0, 100)`.
  - Nos metadados do asset (`pesquisa/resultados_brdwgd/metadados.csv`), ADD = −MULT para ET, RH e u2: o cru 1 vale 0, o que sugere o cru 0 reservado para "sem dado".
- **Por que é falha (risco):**
  - Se o asset não marcar o cru 0 como mascarado e a chuva for válida, o pixel sai com:
    - ET = −0,051;
    - u2 = −0,059;
    - Rs = −0,057;
    - UR = 0% (após o clamp), daí VPD = es.
  - Isso não foi conferido: não abri um pixel cru no EE.
- **Correção sugerida:** conferir no EE se há cru 0 nas bandas de 8 bits com pr válido. Se houver, mascarar cada banda pelo próprio valor sem dado.

#### D-09 — Testes da fila e da virada do ano não rodam em nenhum workflow (NOVO)
- **Onde:** `.github/workflows/*.yml`.
  - Só `testes/teste_sab_xlsx.py` (converter_xlsx.yml:48) e `testes/teste_sab_pedido.py` (pedido_sab.yml:47, verificar_correcao.yml:29, verificar_rs_impossivel.yml:30) rodam.
  - Rodam também os dois `verificar_*_ee.py`.
- **Evidência:** `grep` por teste_fila, teste_virada_ano, teste_sequencia_v18s, teste_m7reg_sim, teste_tipos_v18e, teste_gravar_v18, teste_um_por_vez e teste_metricas em `.github/` não acha nada.
- **Por que é falha:** mudanças na fila, por exemplo no `_quando`, no pode() ou nos estados, podem quebrar os testes sem que ninguém veja. A correção da virada do ano depende de alguém rodar o teste à mão.
- **Correção sugerida:** um job leve (sem EE) que roda os testes sem dependência pesada a cada push em `rotinas/` ou `testes/`.

### BAIXO

#### D-10 — `_quando` só distingue um ano (NOVO)
- **Onde:** `fila.py:788-801`. O mesmo vale para `rodando_em_outra` (`fila.py:933-935`).
- **Evidência:**
  - `for ano in (agora.year, agora.year - 1)`.
  - Uma marca "dd/mm" sem ano com mais de um ano de idade é lida como do ano anterior.
- **Por que é falha:** num estado guardado por mais de 12 meses, a ordem fica errada. É improvável hoje.
- **Correção sugerida:** gravar o ano nas marcas novas (`%d/%m/%Y %H:%M`) e ler os dois formatos.

#### D-11 — `situacao_dep` filtra arquivos pelo nome contendo o id, por substring (NOVO)
- **Onde:** `fila.py:810`, `if arq == ARQ_ESTADO or x not in os.path.basename(arq): continue`.
- **Por que é falha:**
  - `d37_s` casa com `fila_estado_d37_s_extrair_...json`. Não faz mal ali, mas mostra que o filtro é por texto.
  - Um arquivo de cadeia sem o id no nome nunca entra na comparação: ver D-04.
- **Correção sugerida:** abrir todos os arquivos e comparar pelo `_quando`.

#### D-12 — Vazão mensal da ANA sem conferir se o mês está completo nem o status (NOVO)
- **Onde:** `pesquisa/escoamento/d12_d14_v4.py:92-109`. O mesmo padrão aparece em `pesquisa/escoamento/d33_parnaiba.py`, linhas 71-85 segundo a leitura anterior, sem reabrir agora.
- **Evidência:** `md = re.search(r'<Media>([^<]+)</Media>', x)` e `q * seg / (area_km2 * 1e6) * 1000`. A conversão está certa. Não se usa `MediaStatus` nem dias com dado.
- **Correção sugerida:** exigir status consistido ou um mínimo de dias no mês.

#### D-13 — `fim_sequencia.py` com texto fixo desatualizado (NOVO)
- **Onde:** `rotinas/conferencia/fim_sequencia.py:22` (`ESPERA_PODE = ('gravar a V1.8 no SAB_V1 ("pode gravar")', ...`) e `:107` (`'Nada foi gravado no SAB_V1; ...'`).
- **Por que é falha:** a V1.8 já foi gravada (04/12), e a frase "Nada foi gravado" é afirmada sem checagem. Um relatório gerado pode dizer o contrário do que aconteceu.
- **Correção sugerida:** tirar o item já feito e gerar a frase a partir do estado real, ou remover a frase.

#### D-14 — Exceções engolidas no K26 (NOVO)
- **Onde:** `pesquisa/k26/K26_v1_10.py:314-317` (`except Exception: pass` → `return pd.DataFrame()`) e `:1474-1478` (`except Exception: return None` na data do inventário).
- **Por que é falha:** um CSV ilegível vira tabela vazia, e datas ilegíveis viram None, sem aviso. A conferência pode concluir "nada a apontar".
- **Correção sugerida:** registrar no LOG e contar as linhas perdidas no relatório.

#### D-15 — `decisiva_d1.py`: cobertura por UF depende da ordem e do limite (NOVO)
- **Onde:** `pesquisa/decisiva_d1.py:28` (`MAX_UF = 150`) e `:114` (`if n_ok >= MAX_UF:`).
- **Por que é falha:**
  - As UFs com muitos postos param em 150 na ordem do código.
  - Com a ANA fora do ar, o script segue com as UFs que já leu, em ordem alfabética.
  - Em consultados.csv (leitura anterior): AC e RO com 0 postos estáveis. O "Brasil" fica pesado para algumas UFs.
- **Correção sugerida:** sortear dentro da UF e parar com erro se alguma UF não respondeu.

#### D-16 — O gancho lista "rodando" sem filtro de idade e corta a saída em 9500 caracteres (NOVO)
- **Onde:** `.claude/hooks/estado_sab.py:64` e `:81` (grupos rodando e falhou) e `:110` (`saida("\n".join(linhas)[:9500])`).
- **Por que é falha:**
  - Um `rodando` velho, como o k26_rodada2 de 29/11 em fila_estado.json, aparece como em andamento. A fila usa VELHO_H = 6 (`fila.py:916`), mas o gancho não.
  - O corte pode esconder o fim da lista. A simulação de hoje deu cerca de 6300 caracteres, então hoje não corta.
- **Correção sugerida:** aplicar o mesmo VELHO_H no gancho e avisar quando cortar.

#### D-17 — `rotinas/estado.py`: `e['resumo'][0]` com resumo vazio (NOVO, menor)
- **Onde:** `rotinas/estado.py`. Linha não reaberta nesta passagem; ver parte 4.
- **Por que é falha:** um resumo vazio derruba a geração do PAINEL.
- **Correção sugerida:** `(e.get('resumo') or [''])[0]`.

---

## 2. Situação dos itens já conhecidos desta frente

| Item conhecido | Fonte | Situação | Onde está agora |
|---|---|---|---|
| Análises do D37 sem depois_de_ok rodam sobre extração que falhou | REVISAO_CONFERENCIAS.md (fila.py:642, :702) | **Não corrigido** | `fila.py:629-709` e pode() `:879-893`; teste_fila.py:59 consagra o comportamento (D-01) |
| Escala inteira do BR-DWGD (fator certo por variável) | AUDITORIA_UNIDADES_SAB.md | **Correto no código**: os coeficientes batem com BAND_*_MULT/ADD dos 65 anos 1961–2025 | `sab_pedido.py:1027-1034`; `K26_auditoria_final.py:1158-1159`; `extrair_dados.py:114-115`. Fica o risco D-08 (valor sem dado) |
| Sinal da evaporação do ERA5-Land | AUDITORIA_UNIDADES_SAB.md | **Correto** onde conferi | `pesquisa/escoamento/d12_extrair.py:101` (`multiply(-1000)`) |
| GLDAS W m-2 → mm e umidade do solo kg m-2 → m3 m-3 | AUDITORIA_UNIDADES_SAB.md | **Correto** | `pesquisa/validar_metodo_2026.py:185` (`0.0864 / 2.45`), `:195`, `:199-200` |
| Vento: média escalar (BR-DWGD) × módulo do vetor médio (ERA5) — pendência 3 | PADRAO_NOMES_SAB_V2.md:83-84; AUDITORIA_E3_D39 | **Aberto** | `validar_multifonte.py:108`, `d10/d10_etapa2.py:93-94`, `decisiva_d6h.py:97-98` |
| Janela da chuva das automáticas (10–10 × 12–12) e ANA 7h = 10 UTC — pendência 6 | AUDITORIA_E3_D39 | **Aberto**. d24_automaticas usa 12–12 de forma coerente com a grade 00–24 e uma defasagem única | ver parte 4 para o que não reabri |
| Item 2 do E3 (0,10 escolhido depois, regra 5) e defasagem dos pares ANA D+1 | AUDITORIA_E3_D39 | **Não reconferido** nesta passagem; os scripts QC do D39 são iguais aos do repositório, salvo 07_relatorio.py:49 (hash do commit) | — |
| Tabela RAZAO da V1.8 | — | **Igual** entre `pesquisa/decisiva_d5.py:30-43` e `sab-motor origin/claude/tender-maxwell-6ka6dt:05b_motor_sab_v1_8_GRAVACAO.py:955-975` | — |
| Virada do ano nas marcas dd/mm (commit b450588) | — | **Corrigido no validacoes-2**: fila `_quando`, encadear e gancho. **Não corrigido na main** (D-03) | teste_virada_ano.py passa, mas não testa `rodando_em_outra` nem a cópia da main |

Testes rodados (cópia em /tmp, sem EE):
- Passaram:
  - teste_fila;
  - teste_virada_ano;
  - teste_gravar_v18;
  - teste_um_por_vez;
  - teste_metricas;
  - teste_artefatos_grandes;
  - teste_resolucao_appeears;
  - teste_resolucao_modis;
  - teste_sequencia_v18s;
  - teste_sab_xlsx;
  - teste_sab_pedido.
- Não rodaram: teste_tipos_v18e (falta scipy) e teste_m7reg_sim (falta sklearn).
- `pesquisa/cascata/testes.py` não é teste de unidade: são as conferências E0–E3 no EE, chamadas pela fila (`fila.py:252`, `:277`, `:283`, `:290`, `:297`).

---

## 3. O que não consegui abrir ou conferir

- **Valor sem dado das bandas de 8 bits do BR-DWGD no EE** (D-08). Exige ler um pixel cru; a regra é não rodar nada no EE.
- **Convenção de acúmulo horário do ERA5-Land na janela J1 do D20.** O `filterDate` t−12h a t+12h pode estar defasado de 1 h.
- **Janela de leitura da ANA telemétrica** (ANA_TELE, `01_ler_fontes` do QC D39).
- **teste_tipos_v18e e teste_m7reg_sim.** Faltam scipy e sklearn, e a regra é não instalar pacotes.
- **Scripts que precisam do EE:** fumaca_sab_pedido.py, verificar_uma_variavel_ee.py, verificar_rs_impossivel_ee.py e as E0–E3 da cascata.
- **Revisão em profundidade ainda não feita:**
  - escoamento d9, d11 e hist (só conferi as conversões: ×1000 do ERA5 em `d9_extrair.py:49-51`, `d11_extrair.py:53-54`, `escoamento_camels.py:54-55`, todas corretas);
  - solo d15 e conferir_porosidade_gldas;
  - decisiva_d6c e d7;
  - d17_postos e d17_pixels.
- **Linhas citadas da leitura anterior e não reabertas nesta passagem:** fila.py:951 e :980, vigia_fila.py:154, d33_parnaiba.py:71-85 e a linha exata de estado.py (D-17).

---

## 4. Conferência das fontes

| Citação | Conferida agora |
|---|---|
| fila.py:770-777 (ler) | ✅ |
| fila.py:788-801 (_quando) | ✅ |
| fila.py:804-818 (situacao_dep), :810 | ✅ |
| fila.py:855-876 (subir), :866 | ✅ |
| fila.py:879-893 (pode), :888, :891-893 | ✅ |
| fila.py:916 (VELHO_H), :933-935 | ✅ |
| fila.py:25-26 (MAX_TENTATIVAS, MAX_PARCIAIS), :1099-1110 (rodar) | ✅ |
| fila.py:200, :203, :367, :544-552, :629, :638, :648, :672, :686, :702, :705, :708 | ✅ |
| fila.py:252, :277, :283, :290, :297 (cascata/testes.py) | ✅ |
| fila.py:951, :980; vigia_fila.py:154 | ❌ não reaberto |
| Estados v19r e d37_s nos fila_estado_*.json | ✅ |
| teste_fila.py:59 | ✅ |
| .claude/hooks/estado_sab.py:21, :29, :64, :81, :110 | ✅ |
| origin/main:.claude/hooks/estado_sab.py:20-27; commit de0fab21 | ✅ |
| origin/main:.github/workflows/rotina_conferencia.yml sem `so` | ✅ |
| .github/workflows (quais testes rodam) | ✅ |
| pesquisa/solo/d20_extrair.py:19-20 | ✅ |
| pesquisa/resultados_d20/RESULTADOS.md:14 e tabela de condições | ✅ |
| registro/PADRAO_NOMES_SAB_V2.md:65-67, :83-84 | ✅ |
| pesquisa/validar_multifonte.py:108, :133-141, :170-180 | ✅ |
| pesquisa/d10/d10_etapa2.py:93-94; pesquisa/decisiva_d6h.py:97-98 | ✅ |
| sab_pedido.py:1014-1034; cópia antiga :889-910 | ✅ |
| pesquisa/resultados_brdwgd/metadados.csv (MULT/ADD, 65 anos) | ✅ |
| rotinas/k26/K26_auditoria_final.py:1068-1069, :1158-1159; pesquisa/extrair_dados.py:114-115 | ✅ |
| pesquisa/validar_metodo_2026.py:185, :195, :199-200 | ✅ |
| pesquisa/escoamento/d12_extrair.py:101; d9_extrair.py:49-51; d11_extrair.py:53-54; escoamento_camels.py:54-55 | ✅ |
| pesquisa/escoamento/d12_d14_v4.py:92-109 | ✅ |
| pesquisa/escoamento/d33_parnaiba.py:71-85 | ❌ não reaberto |
| rotinas/conferencia/fim_sequencia.py:22, :107 | ✅ |
| pesquisa/k26/K26_v1_10.py:314-317, :1474-1478 | ✅ |
| pesquisa/decisiva_d1.py:28, :114 | ✅ |
| pesquisa/decisiva_d5.py:30-43 × sab-motor 05b_motor_sab_v1_8_GRAVACAO.py:955-975 | ✅ (leitura anterior, diff por regex: iguais) |
| rotinas/estado.py (resumo[0]) | ❌ linha não reaberta |


---

## Anexo: E_REGISTRO_DECISOES

# FRENTE E: registro de decisões e coerência texto × decisões × histórico (V1.0 → SAB_V2)

Auditoria só de leitura, 12/12/2026. Nada foi alterado nos clones; nenhum commit, PR, checkout ou chamada ao Earth Engine.
Fontes: clone `sab-pedidos` (ramo `validacoes-2`, HEAD `4cadc24`, raso: só 60 commits), clone `sab-motor` (`main`
`dc37e5e`) e, para o histórico, um clone completo à parte em `/tmp/e_audit/sp` (sem checkout; mesmo HEAD `4cadc24`,
1.998 commits; refs `refs/pull/35..44/head` buscadas só para leitura). Horários de commit em Brasília (BRT).
`gh api` de leitura foi recusado (HTTP 403), por isso o estado aberto/fechado dos PRs não foi lido pela API.

Resumo: **0 crítico, 4 alto, 12 médio, 8 baixo** (24 achados).

---

## 1. Achados por gravidade

### ALTO

#### E-A1. "B1 reavaliado" registrado com os quadros superados do U (HIST/LOCAL), não com o `U_quadro` novo
- **Onde:** `registro/AUDITORIA_PROJETO.md:28`; `registro/CONTINUAR_AQUI.md:91`; `registro/PASSAGEM_2026-12-09_TARDE.md:14`;
  `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:223`; × `pesquisa/resultados_d38/NAO_INFERIORIDADE.md:17,21,83,84`.
- **Evidência:** AUDITORIA:28 (11/12 03h17): "B1 reavaliado: U2 2015–2023 |viés| 0,070 → 0,058 m³/m³ (−0,012), executar
  onde não há veto (veto Norte e muito úmido, r); U1 2026 0,063 → 0,054 (−0,008), com aviso." Esses números são das
  linhas 17 (`HIST_quadro.csv`, U2) e 21 (`LOCAL_quadro.csv`, U1) do NAO_INFERIORIDADE. As linhas do quadro novo
  (`U_quadro.csv`, correção de 10/12) dizem outra coisa: linha 83, U2 2015–2023 "**executar com aviso onde não há veto**"
  (0,058 → 0,052; p Holm 0,140) e a lista de vetos muda com a sensibilidade; linha 84, U1 2026 "**executar onde não há
  veto**" (0,057 → 0,049; p 0,016). O próprio B1 (`SAB_V2_DECISOES.md:166`) manda "REAVALIAR NO `d38_quadro_final` COM O
  `U_quadro.csv` NOVO" e lista 6 vetos para o U2 (Norte r e r das anomalias, subúmido úmido |viés|, úmido r, muito úmido
  r e r das anomalias), não 2.
- **Por que é furo:** quem decide o B1 pela AUDITORIA ou pelo CONTINUAR lê "melhora, 2 vetos, U1 com aviso", quando o
  quadro que vale dá "neutro/não inferior, 6 vetos no U2, U1 sem aviso". Decisão provável errada sobre onde a umidade do
  solo muda no SAB_V2.
- **Correção:** emendar AUDITORIA:28 e CONTINUAR:91 (riscar o "B1 reavaliado" e apontar NAO_INFERIORIDADE:83–85);
  atualizar o B1 com o resultado do `d38_quadro_final`; tirar U1/U2 antigos do D38 (já pedido na REVISAO).
- **Situação:** JÁ CONHECIDO em parte (REVISAO_CONFERENCIAS ponto 1 e seção d: "U1, U2 antigos … ainda entram no D38 e
  no RESUMO"). **NOVO**: o registro (AUDITORIA, CONTINUAR, VERSOES:223) trata os números antigos como o B1 reavaliado.

#### E-A2. Teste de bandas confere 248 bandas; a forma registrada da imagem mensal tem até 496
- **Onde:** `registro/PADRAO_NOMES_SAB_V2.md:100,109–110`; `pesquisa/sab_v2/d39_teste_bandas.py:9,12,181`;
  `registro/SAB_V2_DECISOES.md:174` (B9); `encadeamento.json` (motivo "248 = 8 variáveis x 31 dias").
- **Evidência:** PADRAO:109–110 "Uma imagem por mês, `SAB_V2_AAAA_MM`; cada banda `<nome curto>_AAAAMMDD` (16 bandas
  guardadas × até 31 dias = até 496 bandas por imagem)", "decidido em 11/12/2026, ~19h30" (linha 100). O teste:
  d39_teste_bandas.py:9 "Monta UMA imagem com 248 bandas (8 x 31)"; :181 "CABE: 248 bandas gravadas e lidas de volta".
- **Por que é furo:** o teste autorizado (11/12 20h22) não cobre a forma registrada. Um "CABE" com 248 pode ser lido como
  prova de que a imagem de 496 bandas cabe (limite de bandas e tamanho por imagem), e o plano B (uma imagem por dia) não
  seria acionado a tempo.
- **Correção:** antes de ler o resultado, registrar que o teste vale só para 8 × 31; rodar (com "pode") um teste com 16 ×
  31 = 496 ou declarar a forma mensal "não testada" no B9/PADRAO.
- **Situação:** NOVO.

#### E-A3. M7reg na grade muda na direção oposta à do teste local e o relatório não faz a conferência que promete
- **Onde:** `pesquisa/resultados_sab_v2/M7REG_SIM.md:7–11`; `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md:15,34–36`;
  `pesquisa/sab_v2/m7reg_sim.py:25–26,633–662`; `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:198`; `SAB_V2_DECISOES.md:202`.
- **Evidência:** COMPARATIVO:34–36 "M7reg na metade de conferência (mm/mês, mediana do pixel-mês): Norte +2,0 (21% dos
  pixels recuados, 1,4% do volume cortado); Centro-Oeste +0,8 …; Sudeste +1,3 …; Sul +4,3 … Bacias de 2026 na mesma
  direção". Na grade (M7REG_SIM:7–11, 10/12 23:47): Norte 78,2 → 78,1 (−0,2%, **26%** pixels-mês recuados), CO 25,4 →
  25,3 (−0,3%), **SE 27,1 → 25,8 (−4,8%)**, **Sul 87,6 → 84,5 (−3,6%)**. O cabeçalho do script (m7reg_sim.py:25–26) diz
  que o relatório "confere com a tabela da emenda 7 (mesma direção da mudança por região)", mas `parte_relatorio()`
  (linhas 633–662) só escreve médias; não há comparação de direção (grep de "direç" no arquivo só acha a linha 26).
  O registro C (linha 202) diz que o relatório decide se o M7reg entra; nenhuma leitura ou decisão foi registrada.
  VERSOES:198 segue com "cortado ≤ 3,0%".
- **Por que é furo:** o M7reg está em A2 como "decidido" (SAB_V2_DECISOES:85). Na grade ele **reduz** o escoamento em
  todas as regiões tratadas, quando o teste local e as bacias diziam aumento (viés M2 − M0 Sul +9,3). Pode ser diferença
  de média × mediana ou de período, mas ninguém leu; o critério prometido no código não existe.
- **Correção:** registrar a leitura do M7REG_SIM com a comparação de direção feita à mão (ou com código novo, com
  "pode"); explicar o sinal ou tirar o M7reg do A2 até o teste contra vazão (REVISAO ponto 7).
- **Situação:** JÁ CONHECIDO em parte (REVISAO ponto 7: "M7reg sem teste contra vazão", "grade × a própria tabela local,
  só a direção"). **NOVO**: a direção está invertida no resultado e a conferência de direção nem roda.

#### E-A4. Radiação do Norte × 0,941 e ETo N × 0,928 / NE × 0,923 continuam como "decididos", mas a V1.8 gravada não tem o fator da radiação; há duas "V1.8"
- **Onde:** `registro/SAB_V2_DECISOES.md:79,81`; `CLAUDE.md:75`; `pesquisa/cascata/v19r.py:51`;
  `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md:603–604`; `pesquisa/resultados_cascata/DECISAO_V18.md` e `V18E_DECISAO.json`
  (rs λ = 0); `sab-motor` ramo `claude/tender-maxwell-6ka6dt` (`1d1e675`, 29/11, nunca juntado; PR #4 não juntado) ×
  `REGISTRO_GERAL.md:48`.
- **Evidência:** SAB_V2_DECISOES:79 "| radiação solar | Norte × 0,941 (D6) | … | 30/11 |"; :81 "refeita com as correções
  (N × 0,928, NE × 0,923)". CLAUDE.md:75 "D5/D6 (V1.8 revista: … radiação N × 0,941, vento NE × 0,825, ETo refeita)".
  v19r.py:51 `FATOR_V18 = {('rs', 'Norte'): S.FATOR_RS['Norte'], ('u2', 'Nordeste'): …}`. D35:603–604 "onde a V1.8 já tem
  fator (radiação no Norte × 0,941 …)". Já DECISAO_V18/V18E_DECISAO dão rs λ = 0 em todas as regiões ("A não
  cumprido"), e a nota de 11/12 09h45 em SAB_VERSOES diz que a V1.8 gravada não tem o × 0,941. No motor, a "V1.8
  revista" com × 0,941 existe só no ramo não juntado; REGISTRO_GERAL:48 chama de aprovada ("Junte e aprove o V1.8").
- **Por que é furo:** a V1.9 (v19r.py) e a emenda 12 partem de uma V1.8 com fator de radiação que a V1.8 gravada não tem;
  se o FATOR_V18 for usado para "desfazer" ou "encolher" o fator, a radiação/ETo do Norte da V19R fica errada. A tabela A2
  manda levar ao SAB_V2 fatores de radiação e ETo que não estão em nenhum dado gravado. Duas definições de "V1.8"
  (motor × cascata) levam a decisão errada sobre o que o SAB_V2 herda.
- **Correção:** confirmar no código da V19R o que `FATOR_V18` faz com rs Norte; corrigir A2:79/81, CLAUDE.md:75 e
  D35:603–604 (nota de emenda, não reescrita); registrar no REGISTRO_GERAL que a V1.8 do motor (PR #4) não foi a gravada.
- **Situação:** JÁ CONHECIDO em parte (nota de 11/12 09h45 em SAB_VERSOES lista os mesmos lugares e diz "não
  corrigido"). **NOVO**: as duas definições de V1.8 (ramo do motor não juntado × V18S gravada) e a ETo N/NE da A2.

### MÉDIO

#### E-M1. "DECISÃO EM VIGOR: esperar tudo e decidir de uma vez" continua no registro, mas várias decisões foram tomadas uma a uma antes do fim do D37
- **Onde:** `SAB_V2_DECISOES.md:123–130` × linhas 97 (P1, 08/12 ~14h), 111 (V1.9 última do SAB_V1, 08/12 ~14h15),
  3 (V1.9 Sul, 11/12 20h05), entrada de 11/12 17h44 (SAB_V1 sai do EE), PADRAO:100 (forma da imagem "decidido" 11/12 19h30).
- **Evidência:** l.125–126 "Nenhuma decisão do B e nenhuma fase 2 do D38 antes do fim do D37. Nada é programado nem
  gravado enquanto isso". O D37 terminou em 10/12 23:47 (`m7reg_relatorio` ok no fila_estado); P1 e V1.9 foram
  decididos em 08/12; o B1 "nada a decidir" (commit `ff786a8d`, 09/12) foi revertido depois. B9 diz que o formato se
  decide na rodada única; PADRAO diz que a forma mensal está "decidida".
- **Por que é furo:** o responsável pode mudar de ideia, mas a seção não diz que foi superada nem quais decisões saíram
  antes; "nada é gravado" contradiz SAB_SIM gravado (V19R, M7reg, teste de bandas).
- **Correção:** marcar a seção como encerrada em 10/12 23:47 e listar as decisões tomadas fora da rodada única.
- **Situação:** NOVO.

#### E-M2. AUDITORIA_PROJETO sem nenhuma linha entre 07/12 ~21h15 e 09/12 ~18h58; PRs #37–#43 fora do registro
- **Onde:** `registro/AUDITORIA_PROJETO.md:39–40`; RETOMADA_POS_E5 item 11 (toda mudança tem linha na AUDITORIA).
- **Evidência:** nesse intervalo houve, por commit: P1 decidido (`ac65ded2`), emendas 9–11a do D35 (`9faed766`,
  `a5e5d942`, `3d60a18d`, `a70d61d1`), código V1.9 e `a8bf8fd2` (v19r), B1 "nada a decidir" (`ff786a8d`), emendas 1–3
  do D38 (`684648af`, `b4ec7620`, `fe471819`), margem 0,005 (`a7d9fa73`), código do D38 (`c57edd8a`, `c0d31c2d`),
  regras do CLAUDE.md (`8f4e8f60`, `f709c8cb`, `6d25a483`, `751ebbf9`, `45f4b418`, `771b5b6b`), PRs #35–#43 do
  sab-pedidos e PR #6 do sab-motor (V1.7c). Só PASSAGEM_2026-12-09_MANHA cita #35 e #36; #37–#43 não aparecem no
  registro; #40 e #41 não aparecem em lugar nenhum.
- **Por que é furo:** a trilha de "quem mudou o quê, com que 'pode'" some justamente no dia das regras novas.
- **Correção:** completar a AUDITORIA com uma linha por commit acima (hash, autorização, palavras).
- **Situação:** NOVO.

#### E-M3. PR #40 aberto a partir do `validacoes-2` (regra 2 violada pelo próprio commit que a criou); #40 e #41 fechados sem registro
- **Onde:** `refs/pull/40/head` = `6d25a483` ("CLAUDE.md: regras 2 (PR de ramo novo), 10 e 11"), contido em
  `origin/validacoes-2`; `refs/pull/41/head` = `f709c8cb` (ramo `claude/regra9-decisor`).
- **Evidência:** `git rev-list --count main..6d25a483` = 1.697 commits; `git diff --stat` = 6.443 arquivos. Os PRs
  juntados #35, #36, #37, #38, #42, #43 têm 1 commit cada e base = main anterior (ok); #39 tem 2 commits, um deles
  `a282525d` "Atualiza do main (PR #38)" (antes da regra). #44 (`4d2c2fdf`, ramo novo do main `51a466ff`, só
  `.claude/hooks/estado_sab.py`) está pendente (estado não confirmado; API recusada).
- **Por que é furo:** a regra 2 nasceu num PR que a fere; nenhum registro diz por que #40/#41 não foram juntados nem se o
  conteúdo de #41 (regra 9 decisor) entrou por outro PR.
- **Correção:** linha na AUDITORIA para #40 (fechado: aberto do ramo errado) e #41; conferir se o texto de `f709c8cb`
  está no main (o diff main × validacoes-2 em `.claude/` só mostra `estado_sab.py`, então parece que sim, via #42/#43).
- **Situação:** NOVO.

#### E-M4. Emenda 4 do D37 vale para partes já rodadas (B, T, U, O) sem ser declarada desvio da regra 5
- **Onde:** `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:193`; commit `c40e0408` (06/12 17:54) × `9082ff8a` (LOCAL.md e
  LOCAL_quadro, 16:31) e `3b97e5e6` (HIST.md, 16:43).
- **Evidência:** l.193 "partes do D37, inclusive as já rodadas (B, T, U, O são refeitas com estas regras)". A emenda saiu
  71 e 83 min depois dos resultados que ela refaz, sem a frase de desvio que as emendas 11 do D37 e 4/5 do D35 usam.
- **Por que é furo:** regra 5 (regra fixada antes do dado). Mesmo que refazer seja mais rigoroso, o texto precisa dizer
  que foi escrita depois.
- **Correção:** nota de emenda declarando a ordem.
- **Situação:** NOVO.

#### E-M5. Emenda 12 do D37 diz "fixada antes dos resultados que ela afeta", mas o U já tinha saído
- **Onde:** `PROTOCOLO_D37_APROVACAO_SAB_V2.md:429`; commit `2ba9582f` (07/12 18:06) × `e55a75e7` (U.md/U_quadro, 07/12
  17:38).
- **Evidência:** l.429 "Fixada antes dos resultados que ela afeta (M1 ainda não rodou; U histórico 2026 e S 2026 refeitos
  depois desta emenda)". O U foi refeito em 09/12 09:32 (`2dddabf4`), mas o U de 17:38 já estava no repositório 28 min antes.
- **Por que é furo:** a afirmação só é verdadeira se o U de 17:38 for descartado por inteiro; o texto não diz isso.
- **Correção:** nota dizendo que o U de 07/12 17:38 foi visto e que vale só o de 09/12.
- **Situação:** NOVO.

#### E-M6. Margem 0,005 do D38 registrada "sem ver número por estrato" 20 min depois do `U_quadro` por estrato
- **Onde:** `PROTOCOLO_D38_TRATAMENTOS.md:180`; `SAB_V2_DECISOES.md:29`; commit `a7d9fa73` (09/12 09:52) × `2dddabf4`
  (U_quadro.csv com estratos, 09:32; e já em `e55a75e7`, 07/12 17:38).
- **Evidência:** D38:180 "antes do `d38_quadro_final` e sem ver número por estrato". Conferi: o único estrato perto da
  margem (subúmido úmido, |viés| U2 +0,0101) é veto com 0,005 e com 0,01; a troca não muda nenhum veto.
- **Por que é furo:** a frase é falsa quanto ao arquivo existir; sem efeito no resultado.
- **Correção:** nota: "o U_quadro por estrato já estava no repositório; a troca não muda veto (conferido)".
- **Situação:** NOVO.

#### E-M7. DECISAO_V18 não declara que E1/E2 foram decididos com regra escrita depois (exigência da emenda 1 do D35)
- **Onde:** `pesquisa/resultados_cascata/DECISAO_V18.md` (commit `5dcdf4b4`, 03/12 05:36); D35 emenda 1 (`f02dbbf1`,
  02/12 21:05) × E1.md (`f7317f16`, 17:58) e E2.md (`6cf2c8b5`, 20:50).
- **Evidência:** a emenda 1 do D35 reconhece que E0/E1/E2 vieram antes e pede a declaração; o cabeçalho do DECISAO_V18 só
  diz que a regra foi escrita antes de E3–E5.
- **Correção:** nota no DECISAO_V18.
- **Situação:** NOVO.

#### E-M8. Emendas 6, 7 e 8 do D35 gravadas 2 a 5 minutos antes dos resultados que decidem (rodados no local)
- **Onde:** D35 emenda 6 `ee82b983` (04/12 07:15) → E6 `054215f6` (07:18); emenda 7 `67fec455` (10:32) → E7_LOCAL
  `07a69231` (10:37), COMPARATIVO `3855cbe8` (10:39), decisão Sul λ = 0 (10:42); emenda 8 `b76a7838` (10:44) → E8_LOCAL
  `063b8796` (10:46). Emenda 6 depois de `f9f64b11` (M2_PIXELS, 06:41); emenda 8 diz "varredura feita antes".
- **Por que é furo:** com conta local de minutos, a ordem de commit não prova que o resultado não foi visto antes; a
  emenda 8 admite varredura anterior. Cabeçalhos com hora posterior ao commit (emenda 7 "10h45" × commit 10:32).
- **Correção:** declarar, em cada uma, o que já tinha sido visto (como a emenda 5 faz).
- **Situação:** NOVO (a emenda 8 declara a varredura; as 6 e 7 não).

#### E-M9. V1.9 Sul: "desvio da regra 5" apoiado em palavras ambíguas; o veto do D37 no Sul já justificaria a volta
- **Onde:** `SAB_V2_DECISOES.md:3`; D35:633 (desvio declarado, commit `92d4c23`, 11/12 20:03) × `V19R_DECISAO.md`
  (`9f18d3db`, 18:30); PASSAGEM_2026-12-09_NOITE (adendo: veto D37 no Sul, r das anomalias, U1).
- **Evidência:** l.3 "'Pode corrigir os dois' (11/12 19h50), em resposta à auditoria do pacote de encerramento". A
  pergunta tratava de "volta à V1.8 × fica com aviso"; "os dois" se refere aos dois pontos (Sul e rotina diária), não
  escolhe explicitamente a volta. V19R_DECISAO: Sul sem veto, 1 de 8 métricas melhora (MAE 0,0810 → 0,0781, Holm 0,036).
  O V19R_conferir não testa o r das anomalias, onde o D37 tinha veto no Sul.
- **Correção:** registrar a pergunta exata e a resposta; dizer se a volta se apoia no veto do D37 (regra já fixada) ou é
  escolha nova (desvio).
- **Situação:** NOVO (REVISAO ponto 4 cobre a parte diária).

#### E-M10. Seções B e C (e "Estado em 10/12") desatualizadas: tudo que C espera já rodou
- **Onde:** `SAB_V2_DECISOES.md:117–121, 169, 173, 176, 187–208, 220`.
- **Evidência:** C: "Situação às 02h50 de 07/12" (l.188); l.202 "refeito em 5 pedaços por mês". fila_estado: `d37_a0` ok
  07/12 18:12, `p1` 07:59, `p2` 09:03, `u_analise` 09/12 09:32, `t5` 07/12 06:07, `s` 09/12 04:40, `b5` 07/12 13:37,
  `t4` 08/12 15:12, `e13` 08/12 13:32, `m1_analise` 08/12 09:41, `u_pm` 09/12 15:28, `m7reg_relatorio` 10/12 23:47,
  `d38_quadro_final` 11/12 03:16. B4 (P2 saiu), B8 ("quando o B5 sair": saiu 07/12 13:37), B11 (superado pela emenda 9 /
  V1.9 diária) sem atualização. l.119–120 ainda dão `m7reg_asset` e `d38_quadro_final` como pendentes. CONTINUAR (10/12
  14h) já anotou "linha ~183 ainda fala em '5 pedaços por mês'".
- **Correção:** fechar C, atualizar B4/B8/B11 e substituir o "Estado em 10/12".
- **Situação:** NOVO (só o "5 pedaços" já tinha sido notado).

#### E-M11. Seção A promete "a data e as palavras do responsável", mas a maioria das linhas não tem as palavras
- **Onde:** `SAB_V2_DECISOES.md:48–95`.
- **Evidência:** cabeçalho l.48 "Decisões já tomadas (com a data e as palavras do responsável)". Das ~28 linhas de A1/A2,
  só ~8 têm citação; em A2 só a do M7reg ("pode usar o escoamento por regiao", 04/12 21h26). V1.0–V1.7 também não têm
  palavras no REGISTRO_GERAL.
- **Correção:** acrescentar coluna "palavras/fonte" ou marcar "palavras não registradas".
- **Situação:** NOVO.

#### E-M12. CLAUDE.md (validacoes-2) "Decididos" contradiz a A2: "fica o M0", "fica o T0", "fica o F0", "X1"
- **Onde:** `CLAUDE.md:74–89` × `SAB_V2_DECISOES.md:72–87`.
- **Evidência:** CLAUDE.md:78 "D12 (…): **fica o M0**"; :82 "D14 (…): **fica o T0**"; :86 "D17 (extremos: fica o X1 com
  aviso)"; :89 "D21 (…): fica o F0, sem fusão". A A2 leva M2r/M7reg, T2, F2w e X7reg ao SAB_V2.
- **Por que é furo:** CLAUDE.md é lido primeiro por toda conversa; "situação 30/11" não diz que vale só para o SAB_V1.
- **Correção:** acrescentar "(SAB_V1; no SAB_V2 vale a A2)" em cada item. A G (l.258+) também diz que o CLAUDE.md do main é
  de 06/12 18h29; desde o PR #42 o main tem só um apontador.
- **Situação:** NOVO.

### BAIXO

- **E-B1.** Hora do cabeçalho de emendas posterior à do commit: D35 emendas 4 (06h15 × 06:08), 5 (01h45 × 01:33), 6
  (07h40 × 07:15), 7 (10h45 × 10:32), 10 (14h05 × 14:01); D37 E2 (17h05 × 17:39, anterior), E3–E5 (18h00 × 17:54), E6
  (19h00 × 18:18), E11 (10h40 × 11:59); D38 emenda 4 (10h35 × 10:25). NOVO.
- **E-B2.** Cabeçalho do D38 "Fixado em 07/12/2026, ~03h40 … antes de rodar qualquer parte com dados reais" (l.3), mas
  commit `ce77f8c0` 03:24 e `d38_quadro` `54374169` 03:25; o ensaio com dados reais no contêiner foi declarado depois na
  emenda 1 item 7. JÁ declarado.
- **E-B3.** `SAB_V2_DECISOES.md:29` liga "PR #36 juntado" à margem 0,005; o PR #36 (`565ee388`) é um ajuste de
  configuração em `.claude/`, sem relação. NOVO.
- **E-B4.** l.27 (09/12 11h04) "código ainda não a segue" — já corrigido por `c0d31c2d`; falta nota. NOVO.
- **E-B5.** SAB_VERSOES: linha da V1.9 ainda "testada 04/12"; a V1.9 foi decidida em 08/12 e refeita em 11/12 (V19R). NOVO.
- **E-B6.** D35 L2 = "janela comum janeiro a junho de 2026" (l.584–586) e a V19R_DECISAO usa o mesmo período: ok, mas
  os textos da V1.9 dizem "de janeiro a junho" sem indicar que é a L2 da emenda 12. Só clareza. NOVO.
- **E-B7.** Janela da precipitação do BR-DWGD: `entrega/JANELA_DA_PRECIPITACAO.md:8` (12–12 UTC) ×
  `BRDWGD_COMO_FOI_FEITO_2026-12-07.md` (automáticas 10–10 UTC) × `SAB_x_XAVIER_METODOS:31`. JÁ CONHECIDO
  (PADRAO_NOMES:88; RASCUNHO_EMENDA3_D39:72–73), ainda aberto.
- **E-B8.** U0b 2026 "−13%" em B1/PASSAGEM × −14% pela conta de 0,063 → 0,054 com mais casas (0,0567 → 0,0487 no quadro
  novo); arredondamento. NOVO.

---

## 1A. Linha do tempo V1.0 → SAB_V2 (tarefa 1)

| Versão | O que foi decidido | Quem / palavras / data | Commit | Código e asset batem? |
|---|---|---|---|---|
| V1.0 | base (BR-DWGD + ERA5) | sem palavras registradas | anterior ao histórico do motor | não conferido |
| V1.5 | pacote v4 (20/10) | REGISTRO_GERAL; sem palavras | não conferido | não conferido |
| V1.6 | K21 (08–09/11) | REGISTRO_GERAL; sem palavras | não conferido | não conferido |
| V1.7 | motor PRs #1–#3 (24/11 21:11) | REGISTRO_GERAL; sem palavras | sab-motor `main` | sim (main tem #1–#3, #5 V1.7b 04/12, #6 V1.7c 08/12, #7 01h Apps Script 11/12) |
| V1.8 (motor) | etapa B + "revista" (rs N × 0,941, u2 NE × 0,825, ETo) | "Junte e aprove o V1.8" (REGISTRO_GERAL:48) | `0b13fda` 25/11, `1d1e675` 29/11, ramo `claude/tender-maxwell-6ka6dt`, PR #4 **não juntado** | **não**: nunca entrou no main (E-A4) |
| V1.8 (gravada) | cascata V18S (rs λ = 0, pr/u2/esc λ = 1, solo λ = 0) | "pode gravar" 04/12 13h56 (`AUTORIZACAO_GRAVAR_V18.txt`) | `5dcdf4b4` DECISAO_V18 03/12; gravada 04/12 16h40 | sim com V18E_DECISAO; não com A2:79/81 (E-A4) |
| V1.8 diária (B11) | prova V18D | prova 07/12 01:31 "OK (maior diferença 0.00e+00)" | — | autocomparação (JÁ CONHECIDO, REVISAO 4) |
| V1.9 | última do SAB_V1 (08/12 ~14h15); emenda 12 D35; V19R; Sul volta à V1.8 (11/12) | "Pode corrigir os dois" 11/12 19h50 | `6d03d777`, `7c364fa5`, `9f18d3db`, `92d4c23` | código: `gravar_v18.py:30–40` exige `AUTORIZACAO_GRAVAR_V19.txt` (ausente ✅); `GRAVAR_SIM=V19R` em `fila.py` ✅; `v19r_asset` rodando desde 11/12 20:04 |
| SAB_V2 | A2 (M2r/M7reg, T2, F2w, X7reg, U0b…), D37/D38/D39/D40, nomes e forma 11/12 | 07/12 03h30 "esperar tudo"; nomes "Pode registrar" 11/12 19h26 | ver E-M1 | nada gravado no SAB_V2 ✅; M7reg e bandas só no SAB_SIM; E-A2, E-A3 |

Decisões no código e não no registro: `FATOR_V18` com rs Norte (E-A4). Decisões registradas que o código não cumpre:
conferência de direção do M7reg (E-A3); forma de 496 bandas (E-A2).

## 1B. Regra 5: emendas × resultados (tarefa 2)

| Emenda | Commit da emenda | Resultado afetado (commit) | Ordem | Declarada? |
|---|---|---|---|---|
| D35 e1 | `f02dbbf1` 02/12 21:05 | E1 `f7317f16` 17:58; E2 `6cf2c8b5` 20:50 | depois de E1/E2, antes de E3–E5 | sim no D35; não no DECISAO_V18 (E-M7) |
| D35 e2 | `d212a50b` 21:10 | E3 `9c3e8790` 23:39 | antes | — |
| D35 e3 | `2b785bb8` 23:06 | E3 23:39 | antes | — |
| D35 e4 | `656377be` 03/12 06:08 | E4 `93e4df5b` 02:28, E5 `3ba88cc1` 04:58 | depois | sim ("depois de ver") |
| D35 e5 | `475a1c34` 04/12 01:33 | D35_SAB_V2 `7d52da97` 01:00 / `a2287839` 01:17 | depois | sim (M2/F2 após resultado) |
| D35 e6 | `ee82b983` 07:15 | M2_PIXELS `f9f64b11` 06:41; E6 `054215f6` 07:18 | depois de M2_PIXELS; 3 min antes do E6 | não (E-M8) |
| D35 e7 | `67fec455` 10:32 | E7_LOCAL `07a69231` 10:37 | 5 min antes | não (E-M8) |
| D35 e8 | `b76a7838` 10:44 | E8_LOCAL `063b8796` 10:46 | 2 min antes; varredura anterior | em parte |
| D35 e9–11a | `9faed766` 08/12 13:49; `a5e5d942` 14:01; `3d60a18d` 14:10; `a70d61d1` 14:14 | P1 decidido `ac65ded2` 08/12 | não conferido em detalhe | — |
| D35 e12 | `6d03d777` 09/12 06:19 | V19_DECISAO `7c364fa5` 05:18 | depois (declarado ponto de partida) | sim |
| D35 desvio Sul | `92d4c23` 11/12 20:03 | V19R_DECISAO `9f18d3db` 18:30 | depois | sim (E-M9) |
| D37 e1 | `8a30339e` 06/12 16:37 | LOCAL `9082ff8a` 16:31 | depois | sim ("não muda") |
| D37 e2 | `ab9e2a36` 17:39 | HIST `3b97e5e6` 16:43 | depois | não conferido |
| D37 e3–e5 | `c40e0408` 17:54 | LOCAL 16:31, HIST 16:43 | depois | **não** (E-M4) |
| D37 e6–e10 | `5300fb3a` 18:18; `60675bac` 20:53; `3884d61e` 21:23; `32ff1a3d` 21:36; `5dca30fc` 07/12 10:04 | — | não conferido por item | — |
| D37 e11 | `bacbf910` 07/12 11:59 | P1 `7d4fea31` 07:59; P2 `de0c5eec` 09:03 | depois | sim ("depois do resultado") |
| D37 e12 | `2ba9582f` 18:06 | U `e55a75e7` 17:38 | depois | **diz o contrário** (E-M5) |
| D37 e13 | `6cf0fb5a` 18:26 | — | não conferido | — |
| D38 cabeçalho | `ce77f8c0` 07/12 03:24 | d38_quadro `54374169` 03:25; ensaio no contêiner | ensaio antes | sim, na e1 item 7 (E-B2) |
| D38 e1 | `684648af` 09/12 09:31 | U_quadro `2dddabf4` 09:32 | 1 min antes | — |
| D38 margem 0,005 | `a7d9fa73` 09:52 | U_quadro 09:32 | depois | diz "sem ver" (E-M6) |
| D38 e2 | `b4ec7620` 11:04 | veto T4 (t4 08/12 15:12) | depois | sim |
| D38 e3 | `fe471819` 11:05 | — | não conferido | — |
| D38 e4 | `cc3f86c6` 11/12 10:25 | quadro final `26cac4a0` 03:16 | depois | sim (item 13) |
| D39 e1–e2 | 11/12 ~11h46 (registro) | — | não conferido por commit | AUDITORIA_E3_D39 (JÁ CONHECIDO) |
| D39 rascunho e3 | não juntado | — | rascunho | JÁ CONHECIDO (item 2: 0,10 fere regra 5) |

## 1C. Números conferidos na fonte (tarefa 3) — 38 números

Todos ✅ salvo indicação: P1 (P1_quadro.csv e P1.md:15,17,1143,1145, 6 números); B1 novo (U_quadro: 0,0582 → 0,0524,
−0,0058, IC −0,0107 a −0,0009, Holm 0,140; U1 0,0567, lista de 6 vetos); D38 (77 testes; 14, 5, 16, 4, 38; P2 21, P2A 9,
T4 3, T5a 2, T5b 2, P1 2026 SON 1); COTA_EE (28.114 / 50.000; 114,99 / 268,44 GB; 24.101; 96,20); 21.886; 24.106 dias;
2.220; 792; 40,2% / 45,7% (ESCALA_INTEIRO:246, 395–396); ~240 GB (conta: 239,5); 120 / 479 GB (ESCALA:221–222);
EVAonline (EVAONLINE.md:15–21: 14 cidades, 53.064 dias, MAE 0,37 × 0,91, PBIAS +0,4% × +15,8%, KGE 0,897 × 0,663);
V19R Sul (0,0810 → 0,0781; −0,0105; IC −0,0118 a −0,0051; Holm 0,036); B3 (D10 ETAPA2:153–157); T4 (T4.md:11–12, 38–39;
KGE 0,451 → −0,549); B2 0,0043; QC 22 e 6 (QC_ESTACOES:5, 32); M7REG_SIM (5 regiões). ❌ só os usos: B1 antigo como novo
(E-A1) e "≤ 3,0%" × 26% recuados (E-A3). Arredondamento −13%/−14% (E-B8).

## 1D. "conferido / ok / feito" × LOG e fila_estado (tarefa 5)

- "B1 reavaliado" (AUDITORIA:28): ❌ (E-A1).
- B11 "prova ok … diferença 0,00": verdadeiro no LOG, mas é autocomparação (JÁ CONHECIDO, REVISAO 4).
- "M7reg passa … cortado ≤ 3,0%" (VERSOES:198): ❌ na grade (26% recuados no Norte; E-A3).
- `m7reg_relatorio` "confere com a tabela da emenda 7": ❌, não confere (E-A3).
- "Nada gravado no SAB_V1 pela V1.9": ✅ (`AUTORIZACAO_GRAVAR_V19.txt` ausente; `GRAVAR_SIM=V19R`).
- `d38_quadro_final` ok 11/12 03:16 (0 min, só leitura) ✅; `d39_evaonline` ok 03:16 ✅; `v19r_asset` rodando desde
  20:04, `v19r_conferir`/`tecnica`/`v19d_prova` pendentes ✅ como dito no CONTINUAR; `d39_teste_bandas` encadeado
  (autorizado 20h22), ainda sem estado ✅.
- "Estado em 10/12": `m7reg_asset` e `d38_quadro_final` pendentes ❌ (já rodaram; E-M10).

---

## 2. Itens já conhecidos desta frente: situação em 12/12

| Item conhecido | Fonte | Situação |
|---|---|---|
| D38 decide com quadros que não deviam (U1/U2 antigos, U2b) | REVISAO 1 e d | **aberto**; e o registro repete os antigos (E-A1) |
| RESUMO velho e incompleto | REVISAO 2 | aberto (não reconferido aqui) |
| P1 na metade da escolha | REVISAO 3 | aberto |
| V1.9 diária autocomparação | REVISAO 4 | corrigido em parte em `92d4c23`; conferência final contra recálculo ainda não feita |
| M7reg sem teste contra vazão | REVISAO 7 | aberto; agravado (direção invertida; E-A3) |
| Radiação N × 0,941 ainda citada | nota 11/12 09h45 (SAB_VERSOES) | **aberto** nos 4 lugares listados (E-A4) |
| D39 emenda 3: 0,10 fere regra 5; janela do dia | AUDITORIA_E3_D39 2; RASCUNHO_EMENDA3 | aberto (rascunho não juntado) |
| Janela BR-DWGD 12–12 × 10–10 UTC | PADRAO_NOMES:88 | aberto (E-B7) |
| "5 pedaços por mês" na C | CONTINUAR 10/12 14h | aberto (E-M10) |

## 3. O que não consegui abrir ou conferir

- Estado aberto/fechado/juntado dos PRs #40, #41, #44 (API `gh` recusada, 403); só os refs.
- Conversas de 11/12 com as palavras exatas da pergunta "volta × aviso" (não estão no repositório além do resumo da l.3).
- SAB_COMPLEMENTO_E_DECISOES, FALTA_SAB_V2, PERIODOS_FONTES e BRDWGD_COMO_FOI_FEITO lidos só por busca, não por inteiro.
- AUDITORIA_UNIDADES_SAB_V2 não lida em detalhe.
- Emendas 6–10 e 13 do D37 e 3 do D38: ordem por commit não cruzada com o resultado afetado.
- V1.0–V1.6: commits e assets não conferidos.
- O que `FATOR_V18` faz exatamente na conta da V19R (só a linha 51 foi lida).
- "17 marcam menos, 5 mais" (não localizado).

## 4. Conferência das fontes (aberto na hora)

| Citação | Arquivo:linha / commit | ✅/❌ |
|---|---|---|
| "B1 reavaliado: U2 … 0,070 → 0,058 …" | registro/AUDITORIA_PROJETO.md:28 | ✅ |
| U2 HIST 0,070 → 0,058 / U1 LOCAL 0,063 → 0,054 | NAO_INFERIORIDADE.md:17, 21 | ✅ |
| U_quadro U2/U1/U2b e vetos | NAO_INFERIORIDADE.md:83–85 | ✅ |
| B1 "REAVALIAR NO d38_quadro_final…" | SAB_V2_DECISOES.md:166 | ✅ |
| Old B1 em CONTINUAR / PASSAGEM TARDE / VERSOES | CONTINUAR_AQUI.md:91; PASSAGEM_2026-12-09_TARDE.md:14; SAB_VERSOES:223 | ✅ |
| "16 bandas … até 496" / "decidido 11/12 ~19h30" | PADRAO_NOMES_SAB_V2.md:109–110, 100 | ✅ |
| "248 bandas (8 x 31)" / "CABE: 248" | d39_teste_bandas.py:9, 12, 181 | ✅ |
| M7REG_SIM por região | M7REG_SIM.md:7–11 | ✅ |
| M7reg local +2,0 … +4,3; "mesma direção" | COMPARATIVO_TRATAMENTOS_2026-12-04.md:34–36 | ✅ |
| "cortado ≤ 3,0%" | COMPARATIVO:15; SAB_VERSOES:198 | ✅ |
| relatório "confere … mesma direção" sem código | m7reg_sim.py:25–26, 633–662 | ✅ |
| radiação N × 0,941 / ETo N × 0,928, NE × 0,923 | SAB_V2_DECISOES.md:79, 81 | ✅ |
| "D5/D6 … radiação N × 0,941" | CLAUDE.md:75 | ✅ |
| FATOR_V18 | pesquisa/cascata/v19r.py:51 | ✅ |
| fator na V1.8 (emenda 12) | PROTOCOLO_D35_EVIDENCIAS.md:603–604 | ✅ |
| "fica o M0/T0/X1/F0" | CLAUDE.md:78, 82, 86, 89 | ✅ |
| DECISÃO EM VIGOR | SAB_V2_DECISOES.md:123–126 | ✅ |
| "PR #36 juntado" | SAB_V2_DECISOES.md:29 | ✅ |
| "código ainda não a segue" | SAB_V2_DECISOES.md:27 | ✅ |
| V1.9 Sul, "Pode corrigir os dois" | SAB_V2_DECISOES.md:3 | ✅ |
| desvio declarado da emenda 12 | PROTOCOLO_D35_EVIDENCIAS.md:633 | ✅ |
| D38 "Fixado em 07/12 ~03h40" | PROTOCOLO_D38_TRATAMENTOS.md:3 | ✅ |
| "sem ver número por estrato" | PROTOCOLO_D38_TRATAMENTOS.md:180 | ✅ |
| D37 "Fixada antes dos resultados que ela afeta" | PROTOCOLO_D37_APROVACAO_SAB_V2.md:429 | ✅ |
| D37 "inclusive as já rodadas" | PROTOCOLO_D37_APROVACAO_SAB_V2.md:193 | ✅ |
| seções A/C e "Situação às 02h50" | SAB_V2_DECISOES.md:48, 188, 202 | ✅ |
| janela 12–12 × 10–10 | JANELA_DA_PRECIPITACAO.md:8; BRDWGD_COMO_FOI_FEITO (tabela); PADRAO_NOMES:88 | ✅ |
| REVISAO pontos 1, 4, 7 e seção d | REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md:45–52, 102, 107, 110 | ✅ |
| Commits e horários das emendas (tabela 1B) | `git log` no clone completo `/tmp/e_audit/sp` | ✅ (os marcados "não conferido" não) |
| PRs #35–#44 (heads, contagens) | `refs/pull/*/head`, `git rev-list`, `git diff --stat` | ✅ refs; ❌ estado pela API |
| REGISTRO_GERAL:48 "Junte e aprove o V1.8" | REGISTRO_GERAL.md:48 | ✅ (lido antes da compactação, não reaberto agora) |
| V18E_DECISAO rs λ = 0 | V18E_DECISAO.json; DECISAO_V18.md | ✅ (lido antes da compactação, não reaberto agora) |


---

## Anexo: F_CONTRADICOES

# FRENTE F: contradições entre documentos e decisões (SAB_V1 → SAB_V2)

Auditoria só de leitura. Estado lido: `origin/validacoes-2` em **fdd6bed4** (12/12/2026, 00:32 UTC), exportado com `git archive` para /tmp (fora do clone). O clone local continua em 4cadc24b; nada foi alterado.

`git log` no início e no fim (12/12): a ponta é **fdd6bed4** "D38: emenda 5 gravada", e antes dela fad49ac6 "D39: recomendação auditada da emenda 3 no rascunho". Nenhum commit depois de fdd6bed4. Os dois commits novos em relação ao clone estão na tabela (assuntos 1, 2, 3, 11 e 18).

Critério de "em vigor": o registro mais novo aprovado pelo responsável, com as palavras dele. Gravidade **alto** quando o texto velho pode levar a uma decisão errada.

Ids da frente E citados quando o assunto é o mesmo (não repetidos como novos): E-A1, E-A2, E-A3, E-A4, E-M1, E-M10, E-M12, E-B5, E-B7.

---

## 1. Tabela de consistência (uma linha por assunto)

| # | Assunto | O que cada documento diz (arquivo:linha, data) | EM VIGOR (palavras e data) | Textos velhos que pedem nota | Nota de conversa que disse o contrário | Grav. |
|---|---|---|---|---|---|---|
| 1 | Histórico 1961–2025, variáveis do ar (P, Tmax, Tmin, UR, Rs, u2, ETo, DPV) | `SAB_V2_DECISOES.md:181` B13: P, temperaturas, UR e radiação das automáticas "permanecem como dado principal" (BR-DWGD; 07/12). `CONTINUAR_AQUI.md:195–201`: o mesmo. `PROTOCOLO_D39:17–18`: "Até o D39 decidir, a regra do B13 continua valendo". `D39:21` e emenda 2 (`:190–227`, 11/12): fase 1 = 8 bandas da grade própria. `D38` emenda 5 3.3 (`:391–394`, 11/12): Tmax, Tmin, UR, u2, Rs, DPV e ETo "passam a vir da grade própria do D39"; até o B14 vale o B13; se o D39 for reprovado, BR-DWGD sem correção região × mês, com aviso. `D38` emenda 4 item 7 (`:~290`): região × mês sobre o BR-DWGD. `SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md:54–55, 105`: "quem decide … é o M1 (automáticas 2000–2026, independentes)". `D37 §1:27` e `RESUMO_SAB_V2.md:49`: "demais variáveis sem mudança até o D10". `FALTA_SAB_V2.md:33–36`: dependem do D10. `PERIODOS_FONTES:13`: "7 variáveis do BR-DWGD". | **Emenda 5 do D38** (fdd6bed4), autorizada com "Pode registrar com (c)" (11/12 21h26 BRT). Ar do histórico = grade própria (D39, fase 1). BR-DWGD = provisório até o B14 e reserva se o D39 for reprovado. Antes dela: D39 e2, "Grava a emenda…" (11/12 ~11h46). | B13 (`SAB_V2_DECISOES:181`), `CONTINUAR:195–201`, `D39:17–18` (sem dizer o que vale depois), `SAB_COMPLEMENTO:54–55/105`, `D37 §1:27`, `RESUMO_SAB_V2:49` (as duas cópias), `FALTA:33–36`, `PERIODOS:13`, `D38` e4 item 7 (sem nota de que ficou só para 2026 em diante). | `.task-notes/…T3Xr…/working-notes.md:29` (11/12 ~10h40): "Hoje: 1961–2025 dessas 7 = grade BR-DWGD". Era correto como "hoje", mas sem dizer que a decisão já era grade própria. O B13 sem nota é a fonte provável da recomendação "deixar o ar no BR-DWGD". | **alto** (F-A1) |
| 2 | Histórico 1961–2025, precipitação | `D38` e4 item 3 (`:~250–265`): C0 BR-DWGD / C1 X7reg / C2 F2w / C3 F2w+X7reg sobre o BR-DWGD, decidido em postos da ANA. `D38` emenda 5 (`:418–419`): a relação com os itens 3, 4 e 6 "continua decisão própria". `D39` e2: P na grade própria; a relação com o D38 e4 fica "fora do escopo". `SAB_V2_DECISOES:79` (A2): F2w "decidido" (04/12). `:172` (B4): F2w no histórico "pendente". | **Nenhuma decisão final.** Duas vias abertas em paralelo: D38 e4 item 3 (sobre o BR-DWGD) e D39 fase 1 (grade própria). A emenda 5 não incluiu a precipitação na lista do item 3.3. | A2 `:79` (mostra o F2w como decidido para o histórico), `PLANO_SAB_V2.md` (V2 = BR-DWGD corrigido). | `T3Xr:32`: "itens 3 (precip histórico sobre BR-DWGD) e 7 … viram reserva (D39 §5)". **Não registrado**: a emenda 5 mantém o item 3 como decisão própria. | **alto** (F-A6) |
| 3 | Histórico, vento a 2 m | `D38` emenda 5 `:391`: vento na grade própria. A mesma emenda, `:418–419`: a relação com o item 6 (vento sobre o BR-DWGD) "continua decisão própria". `:353`: o vento §4.3 segue na fase 2. | A emenda 5 (11/12 21h26), mas **ela se contradiz**. | — | — | **alto** (F-A5) |
| 4 | Histórico, solo e água (umidade do solo sm05/sm100, escoamentos, ET real, transpiração, temperaturas do solo e da superfície) | `PERIODOS:14`: ERA5-Land. `SAB_V2_DECISOES` A2: ERA5-Land com fator SMAP. `D39` e2: na fase 1, as outras 8 vêm do ERA5-Land calibrado. `D40` (rascunho, 11/12 12h38): fase 2 com Noah-MP v5 1961–2026 a 0,1°; reservas VIC 5 e, por pixel, ERA5-Land calibrado. `SAB_COMPLEMENTO`: "temperatura da folha" × `PADRAO` "temperatura da superfície". | Fase 1: ERA5-Land calibrado (D39 e2). Fase 2: **D40 ainda é RASCUNHO**, não aprovado. | `PLANO_SAB_V2` (não fala em fase 2). | — | médio (F-M10) |
| 5 | Fonte de 2026 e do ano corrente | `D37` e3 (`:168–189`): prioridade BR-DWGD ("definitiva") > ERA5-Land calibrado > GFS, com teste T-troca. `SAB_V2_DECISOES:178` (B10): troca ERA5 → BR-DWGD desligada no motor. `:208` (C): BR-DWGD 2026 e teste de troca. `D39 §6` (`:140–148`): troca anual pelo SAB-E, "sem depender do autor". `D39:24–25`: refeito todo ano. `D38` emenda 5 3.3: correção região × mês sobre o BR-DWGD "fica só para 2026 em diante"; a calibração de 2026 contra o BR-DWGD fica "decisão à parte". `REGISTRO_MANUAL.md:108`: "2026 provisório até o BR-DWGD cobrir 2026". | **Sem regra única.** D37 e3 (BR-DWGD) e D39 §6 (SAB-E) apontam para lados opostos. A emenda 5 deixa a calibração de 2026 "à parte". | `D37` e3, B10, linha C `:208`, `REGISTRO_MANUAL:108`. | `G2KB8:36–39`: "em aberto: calibração de 2026". É coerente, mas não aponta o conflito. | **alto** (F-A4) |
| 6 | Previsão | `PLANO_SAB_V2` D8: GFS calibrado; `:114` "previsão por conjunto (GEFS) a abrir". `D37` e1 (`:78–107`): X7reg sobre o GFS; M2r/T2/U0b nos dias previstos. `D39` e2 item 4: previsão "fora do escopo". `D40`: não trata a previsão do solo. `SAB_V2_DECISOES:206–207` (C): F1–F3 ~06/01/2027, D8 ~23–26/12. `CLAUDE.md:24` e `PERIODOS:16`: 15 dias. `REGISTRO_GERAL:20`: 16 dias. | GFS calibrado pela matriz (V1; D37 e1). **Não há registro** de previsão com identidade própria. | Todos os textos acima tratam o GFS calibrado como destino final. | `T3Xr:29`: "Previsão continua de modelo (GFS) com calibração própria". | **alto** (F-A7) |
| 7 | O que é o SAB_V2 | `SAB_V2_DECISOES:44` ("decisão de 30/11, PLANO"): "todas as correções aprovadas", sem D39/D40. `SAB_VERSOES_V1_A_V2:22`: "V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10". `PLANO_SAB_V2`: BR-DWGD corrigido. Topo do `SAB_V2_DECISOES:16–20` e `D39` e2: fase 1 = D39; fase 2 = D40. | D39 e2 (11/12 ~11h46) e D40 (rascunho, 11/12 12h38), confirmados pela emenda 5 (11/12 21h26). | `SAB_V2_DECISOES:44`, `SAB_VERSOES:22`, `PLANO`, `RESUMO_SAB_V2`. | — | **alto** (F-A9) |
| 8 | Papel do BR-DWGD | B13 (`:181`): "base principal". `D37` e3: fonte "definitiva" de 2026. `D38` e4: base dos tratamentos C0–C3 e do item 7. `D39` e emenda 5: comparação no histórico, provisório até o B14 e reserva se o D39 for reprovado. `D39 §6`: troca anual sem o autor. | Ar do histórico: **reserva e provisório** (emenda 5). Precipitação e 2026: ainda abertos (linhas 2 e 5). | B13, `D37` e3, `CONTINUAR:195–201`. | `T3Xr:29` (ver linha 1). | **alto**, contado em F-A1/F-A4 |
| 9 | M0 × M2r/M7reg | `SAB_V2_DECISOES:88` (A2): M2r/M7reg "só no SAB_SIM; entrar no V2 depende do relatório (ver C)". `:205` (C): M7reg em "5 pedaços"; o relatório decide. `CLAUDE.md:78`: "fica o M0". `RESUMO_RESULTADOS.md:13–14, 37`: "O M0 fica". `SAB_VERSOES:198`: "cortado ≤ 3,0%". `D38` emenda 5 §6: o M7REG_SIM não decide; o M7reg é decidido pela vazão (CAMELS-BR) em todas as regiões. | Emenda 5 §6 (11/12 21h26). | `SAB_V2_DECISOES:88` e `:205`, `CLAUDE.md:78`, `RESUMO_RESULTADOS:13–14/37`, `SAB_VERSOES:198` (E-A3). | `T3Xr:6`: "recuo Norte 26% passa (≤30%)". Velho frente à emenda 5. | médio (F-M5; parte é E-A3) |
| 10 | T0 × T2 | `SAB_V2_DECISOES:85` (A2): T2 listado como decidido. `D38` (T4/T5a): veto, tratar individualmente (T2m/T2λ). `CLAUDE.md:82`: "fica o T0". `RESUMO_RESULTADOS:17`: "O T0 fica". `RESUMO_SAB_V2`: sem o veto do T4 (REVISAO ponto 2). | Regra do D38 §1: veto leva a tratamento individual; ainda decide-se na rodada única (B14). | A2 `:85`, `CLAUDE.md:82`, `RESUMO_RESULTADOS:17`, `RESUMO_SAB_V2`. | — | **alto** (F-A2) |
| 11 | F0 × F2w | `SAB_V2_DECISOES:79` (A2): F2w decidido 04/12. A3: F0 substituído pelo F2w. `:172` (B4): F2w no histórico pendente. `CLAUDE.md:89`: "fica o F0". `RESUMO_RESULTADOS:22, 25`: "Fica o F0". | F2w em 2026 decidido (04/12). No histórico, pendente (B4 e D38 e4 item 3). | `CLAUDE.md:89`, `RESUMO_RESULTADOS:22/25`. | — | médio (F-M6) |
| 12 | X1 × X7reg | `SAB_V2_DECISOES:80` (A2): X7reg. `D37` e1: X7reg sobre o GFS. `CLAUDE.md:86`: "fica o X1". `RESUMO_RESULTADOS:20, 25`: "Fica o X1". | X7reg (A2). | `CLAUDE.md:86`, `RESUMO_RESULTADOS:20/25` (E-M12). | — | médio (F-M6) |
| 13 | U0b | `SAB_V2_DECISOES:89` (A2): U0b decidido. A3: U0T/U0Tn de fora. `:169` (B1): reavaliar com o U_quadro novo. `RESUMO_RESULTADOS:16`: "**Entra o U0T no SAB_V2**" (conferido em `pesquisa/resultados_d13/V4.md:14`). `COMPARATIVO_TRATAMENTOS_2026-12-04:18, 78–80`: o U0b entra pela regra; o U0bc tem viés menor. `D38` emenda 5 §4: fase 2 por blocos de 2° (semente 20261212). V1.9: o Sul volta à V1.8. | U0b em A2, com B1 aberto e o teste da emenda 5 §4 pendente. | `RESUMO_RESULTADOS:16` (diz o contrário da A3), `CONTINUAR:100` (E-A1). | — | **alto**, contado em F-A3 (U0T); o resto é E-A1 |
| 14 | Radiação Norte × 0,941 e ETo N/NE | `SAB_V2_DECISOES:82, 84` (A2): × 0,941; ETo × 0,928 / × 0,923. `PLANO:35, 37, 98`: aprovada (D6). `CLAUDE.md:75`. `RESUMO_RESULTADOS:31` (D30): "o fator contínuo substitui o fator por região". `SAB_VERSOES:247–259` (nota de 11/12 09h45): a V1.8 gravada **não** tem o × 0,941. `D35:603–604`: premissa. | Sem registro novo. A nota de 11/12 09h45 diz que o V1 gravado não aplica o fator, e o D30 diz que o fator contínuo substitui o regional. | A2 `:82/84`, `PLANO:35/37/98`, `CLAUDE.md:75` (E-A4). | — | **alto** (F-A8 = E-A4, com lugares extras) |
| 15 | V1.9 como última do SAB_V1 | `D35` emenda 11-a (`:540–550`). `SAB_V2_DECISOES:114` (08/12 ~14h15). `CONTINUAR:155–158`: sem V1.10. `REGISTRO_GERAL.md:350–378`: "V1.9 REPROVADA" (D7, 29/11). `SAB_VERSOES:21`: "testada 04/12, Sul λ = 0" (E-B5). `FALTA:18`: o λ = 0 no Sul "vai na V1.9". `RESUMO_RESULTADOS:39`: "S7 entra λ = 0 no Sul". | V1.9 é a última (08/12). O Sul volta à V1.8 (92d4c237). | `REGISTRO_GERAL:350–378` (o mesmo nome para outra versão), `SAB_VERSOES:21`, `FALTA:18`, `RESUMO_RESULTADOS:39`. | — | médio (F-M4) |
| 16 | SAB_V1 sai do Earth Engine depois do V2 | `SAB_V2_DECISOES:12` (11/12 17h41–43, "Deixe tudo isso registrado então blz"). `CONTINUAR:26–27` coerente. `PLANO:5, 27`: "o V1 continua disponível", "nunca é regravado". `FALTA:59` e `SAB_V2_DECISOES:220`: "escolher se o usuário pode pedir V1 ou V2". | `SAB_V2_DECISOES:12` (11/12). | `PLANO:5/27`, `FALTA:59`, `SAB_V2_DECISOES:220` (ficam sem sentido se o V1 sai). | — | baixo (F-B6) |
| 17 | Janela da precipitação | `CLAUDE.md:88`: "D20 (janela do dia fica como hoje)". `JANELA_DA_PRECIPITACAO.md:8–13`: 12–12 UTC até 2025, 00–24 em 2026 e na previsão. `PLANO:111`: 12–12. `PROTOCOLO_D20:22`: ANA às 10 UTC. `BRDWGD_COMO_FOI_FEITO:21`: automáticas 10–10 UTC. `PADRAO:81–89` (pendência 6) e `D39` e2 5.2: pendente. fad49ac6 (rascunho da emenda 3 do D39): recomenda 10–10, com 12–12 como alternativa. | **Nada decidido.** Pendência 6 do PADRAO e emenda 3 do D39 em rascunho. | `CLAUDE.md:88`, `JANELA:13`, `PLANO:111` (E-B7). | `T3Xr:134` (11/12 ~20h40): recomendou **12–12 UTC**. `ESCOLHAS_E3_D39.md:3`: 12–12. Às ~21h15 (fad49ac6) a recomendação virou **10–10 UTC**. O responsável recebeu duas recomendações opostas em ~35 min. | médio (F-M1) |
| 18 | Formato do asset (imagem por mês, bandas, inteiro com escala) | `PADRAO:100–113`: `SAB_V2_AAAA_MM`, banda `<nome>_AAAAMMDD`, "16 × até 31 = até 496 bandas"; plano B, uma imagem por dia. `PADRAO:117–118`: inteiro com escala "decide-se na rodada única". `SAB_V2_DECISOES:177` (B9): proposta, inteiro de 16 bits, 248 bandas. | B9 é **proposta** (11/12 16h16, "NÃO é decisão"). | `PADRAO:100/109` escrito como se estivesse decidido (E-A2). | — | médio (F-M8; parte é E-A2) |
| 19 | Resolução 0,1° × 0,05° | `D39` e1 (`:157+`): teste 0,1° × 0,05°; "cota não foi conferida". `D40:106`: banda da fase 1 a 0,05° agregada a 0,1° (proposta). `D40 §1`: 0,1°. `PADRAO`: grade única 394 × 394. | Sem decisão. O teste do D39 e1 é pendente. | `PADRAO` (não trata bandas de 0,05° e 0,1° na mesma imagem), `D39` e1 item 5 (a cota foi lida em 11/12). | — | médio (F-M7) |
| 20 | "Esperar tudo e decidir de uma vez" | `SAB_V2_DECISOES:126`: "DECISÃO EM VIGOR (07/12 ~03h30)", sem marca de encerrada. `D38` e4 item 12: decide de uma vez. `CONTINUAR:102, 105`. Na prática, decisões entram uma a uma (D39 e1/e2, nomes, emenda 5). | Rodada única B14 (`:182`). | `:126` (E-M1). | — | médio (E-M1, não contado de novo) |
| 21 | Rodada única (B14) | `SAB_V2_DECISOES:182`. `D38` emenda 5 `:393, 481`. `PASSAGEM_2026-12-09_NOITE:65`. | B14 (coerente). | — | — | sem contradição |
| 22 | Nomes das bandas (cwd × def, sm05/sm100) | `PADRAO:142–144`. Topo do `SAB_V2_DECISOES:8` (11/12 20h30). O texto de 19h30 (`:10`) ainda diz "cwd", corrigido às 20h30. | `PADRAO` e `SAB_V2_DECISOES:8` (11/12 20h30). | — | — | sem contradição |
| 23 | Downloads das redes (ISD/GHCN, BSRN…) | `D38` emenda 5: uma tarefa da fila do GitHub "pode" baixar, com "pode" por fonte ("o bloqueio é da rede desta conversa"). `CONTINUAR:39`: downloads "esperam o responsável liberar os sites". | Emenda 5 (11/12 21h26). | `CONTINUAR:39`. | `T3Xr:96`: o responsável respondeu "**Pode, pelo GitHub**" e a conversa **recusou** ("seria outro caminho… regra 4"). Depois a emenda 5 registrou esse mesmo caminho. | médio (F-M2) |
| 24 | Leitura inicial de uma conversa nova | `CLAUDE.md:10–15` (validacoes-2): ler CLAUDE + SAB_V2_DECISOES + a passagem mais nova. A mais nova é `PASSAGEM_2026-12-09_NOITE`; não há passagem de 10 nem de 11/12. `CLAUDE.md:73–93` "Decididos (situação 30/11)". `origin/main:CLAUDE.md`: só um ponteiro. `SAB_V2_DECISOES` seção G: o CLAUDE da main "é de 06/12". `ANDAMENTO.md`: cabeçalho de 02/12, última entrada de 09/12 13h30. | — | `CLAUDE.md:73–93` (E-M12), seção G, `ANDAMENTO`. | — | médio (F-M3) |
| 25 | Registros gerais | `REGISTRO_GERAL.md` e `REGISTRO_MANUAL.md` param em 29/11 (o apêndice automático "refeito em 29/11 19:48" também). `REGISTRO_GERAL:56`: regra 2 com o SAB_V2 paralelo. | — | Os dois arquivos, sem aviso de que pararam. | — | médio (F-M9) |
| 26 | Semente 20261212 | `D38` emenda 5 §4: blocos de 2° do SMAP. `D40`: a mesma semente para outra coisa (proposta). | — | — | — | baixo (F-B4) |

---

## 2. Achados por gravidade

### ALTO (9)

**F-A1. B13 sem nota de superação: o ar do histórico aparece como BR-DWGD "principal".** NOVO.
- Onde: `registro/SAB_V2_DECISOES.md:181`, `registro/CONTINUAR_AQUI.md:195–201`, `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:17–18`; também `SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md:54–55, 105`, `PROTOCOLO_D37 §1:27`, `RESUMO_SAB_V2.md:49` (as duas cópias), `FALTA_SAB_V2.md:33–36`, `PERIODOS_FONTES:13`.
- Evidência: B13 "… permanecem como dado principal". A emenda 5 do D38 (fdd6bed4, `:391–394`; "Pode registrar com (c)", 11/12 21h26) diz que Tmax, Tmin, UR, u2, Rs, DPV e ETo "passam a vir da grade própria do D39", e que o BR-DWGD é só provisório até o B14 e reserva se o D39 for reprovado. O SAB_COMPLEMENTO diz que o M1 "independente" decide, e a emenda 5 trata o M1 como dentro da amostra (o BR-DWGD usa as automáticas).
- Por que é furo: quem lê o B13 ou o CONTINUAR (a leitura inicial) conclui que o ar fica no BR-DWGD. É a origem provável da recomendação que o responsável recebeu.
- Correção: nota datada no B13, no CONTINUAR:195 e no D39:17 ("superado pela emenda 5 do D38, 11/12 21h26: ar = grade própria; BR-DWGD só provisório até o B14 e reserva"). Marcar o SAB_COMPLEMENTO:54–55/105, o D37 §1, o RESUMO_SAB_V2:49 e o FALTA:33–36 como velhos.

**F-A2. T2 aparece como decidido em A2, sem o veto do D38.** NOVO (o RESUMO_SAB_V2 já era o ponto 2 da REVISAO).
- Onde: `SAB_V2_DECISOES.md:85`; `CLAUDE.md:82` ("fica o T0"); `RESUMO_RESULTADOS.md:17`.
- Evidência: A2 lista o T2 entre as "correções que entram (decididas)". O D38 (T4/T5a) vetou o T2 e mandou tratar individualmente (T2m/T2λ). O CLAUDE.md e o RESUMO_RESULTADOS ainda dizem T0.
- Por que é furo: três documentos dão três respostas (T2, T0, individual). Uma decisão tomada com a A2 levaria o T2 vetado ao V2.
- Correção: nota na A2:85 com o veto e o que fica pendente na rodada única; marcar o CLAUDE.md:82 e o RESUMO_RESULTADOS:17.

**F-A3. RESUMO_RESULTADOS (automático, 11/12 18:31) lista resultados superados sem marca, entre eles "Entra o U0T no SAB_V2".** NOVO.
- Onde: `registro/RESUMO_RESULTADOS.md:13–14, 16, 17, 20, 22, 25, 31, 37, 39` (a origem do l.16 foi conferida em `pesquisa/resultados_d13/V4.md:14`).
- Evidência: l.16 "Entra o U0T no SAB_V2" contra A2:89 (U0b) e A3 (U0T fora); M0, T0, X1 e F0 "ficam"; D30 "fator contínuo substitui o regional"; S7 "λ = 0 no Sul".
- Por que é furo: o arquivo é regerado e tem data recente, então parece atual. Quem o lê acha que o U0T entra.
- Correção: o gerador deve marcar "superado por …" em cada resultado com decisão posterior, ou o arquivo ganha um cabeçalho dizendo que não é registro de decisão.

**F-A4. A fonte de 2026 e do ano corrente não tem regra única.** NOVO.
- Onde: `PROTOCOLO_D37` e3 `:168–189`; `SAB_V2_DECISOES.md:178` (B10) e `:208`; `PROTOCOLO_D39 §6:140–148`; `D38` emenda 5 3.3 (`:391–394`); `REGISTRO_MANUAL.md:108`.
- Evidência: o D37 e3 prioriza o BR-DWGD como "definitiva" para 2026. O D39 §6 faz a troca anual pelo SAB-E "sem depender do autor". A emenda 5 empurra a correção região × mês sobre o BR-DWGD para 2026 em diante e deixa a calibração de 2026 contra o BR-DWGD como "decisão à parte".
- Por que é furo: com o histórico vindo da grade própria e 2026 calibrado para parecer o BR-DWGD, sobra um degrau em 2025/2026. O responsável quer histórico e ano atual próprios, e nenhum registro diz qual referência calibra o ano corrente.
- Correção: abrir uma decisão "referência do ano corrente" (grade própria do ano × BR-DWGD) e anotar no D37 e3 e no B10 que dependem dela.

**F-A5. A emenda 5 do D38 se contradiz no vento a 2 m.** NOVO (commit fdd6bed4).
- Onde: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:391` × `:418–419` × `:353`.
- Evidência: l.391 põe o vento na grade própria. l.418–419: "A relação com os itens 3, 4 e 6 da emenda 4 (precipitação e velocidade do vento a 2 m sobre o BR-DWGD) continua decisão própria". l.353 mantém o vento §4.3 na fase 2.
- Por que é furo: o mesmo texto, gravado há poucas horas, dá duas fontes para o vento do histórico.
- Correção: na própria emenda (por nova emenda, já que a 5 foi gravada), dizer se o item 6 da emenda 4 vira reserva ou continua teste.

**F-A6. A precipitação do histórico tem duas vias em paralelo, e uma conversa disse que uma delas "virou reserva".** NOVO.
- Onde: `D38` e4 item 3; emenda 5 `:418–419`; `D39` e2 (fora do escopo); `SAB_V2_DECISOES.md:79` × `:172`; `.task-notes/…T3Xr…/working-notes.md:32`.
- Evidência: o D38 e4 item 3 testa C0–C3 sobre o BR-DWGD e a emenda 5 o mantém como "decisão própria". O D39 e2 põe a P na grade própria. A A2:79 mostra o F2w como decidido, e a B4:172 como pendente. A nota T3Xr:32 disse ao responsável que o item 3 "vira reserva (D39 §5)", o que não está em nenhum registro.
- Por que é furo: o responsável pode achar que a P já é da grade própria, ou aprovar o C1–C3 sem ver que concorre com ela.
- Correção: registrar a ordem (grade própria primeiro; C0–C3 como reserva, ou o contrário) e corrigir a A2:79 para "2026 em diante".

**F-A7. A previsão com identidade própria não tem protocolo; todos os textos tratam o GFS calibrado como destino.** NOVO.
- Onde: `PLANO_SAB_V2` D8 e `:114` ("GEFS a abrir"); `D37` e1 `:78–107`; `D39` e2 item 4 (fora do escopo); `D40` (não trata a previsão do solo); `SAB_V2_DECISOES.md:206–207`; `.task-notes/…T3Xr…/working-notes.md:29`.
- Evidência: o em vigor é X7reg/matriz sobre o GFS. A nota T3Xr:29 disse "Previsão continua de modelo (GFS) com calibração própria". O pedido do responsável (previsão "com identidade própria minha e com o maior rigor estatístico e literário possível") não está registrado em lugar nenhum.
- Por que é furo: sem registro, cada conversa repete "GFS calibrado". As variáveis de solo da fase 2 (D40) não têm previsão definida.
- Correção: registrar o pedido como pendência com protocolo próprio, antes de ver os dados (regra 5): base de modelos ou conjunto, pós-processamento, verificação e previsão das variáveis do D40.

**F-A8. Radiação Norte × 0,941 e ETo N/NE como decididos.** JÁ CONHECIDO (E-A4); lugares extras.
- Onde: além do E-A4, `PLANO_SAB_V2.md:35, 37, 98`, `RESUMO_RESULTADOS.md:31` (D30), `CLAUDE.md:75`.
- Evidência: A2:82/84 dizem decidido. A nota de 11/12 09h45 (`SAB_VERSOES:247–259`) diz que a V1.8 gravada não tem o × 0,941. O D30 diz que o fator contínuo substitui o regional.
- Correção: a do E-A4, estendida a esses lugares.

**F-A9. "O que é o SAB_V2" está desatualizado na seção de decisões.** NOVO.
- Onde: `SAB_V2_DECISOES.md:44`; `SAB_VERSOES_V1_A_V2_2026-12-07.md:22`; `PLANO_SAB_V2.md`; `RESUMO_SAB_V2.md`.
- Evidência: "todas as correções aprovadas" e "V1.8 + F2w, X7reg, M2r/M7reg, T2, U0b, D10", sem a fase 1 (D39) nem a fase 2 (D40).
- Por que é furo: é o primeiro parágrafo de definição que uma conversa nova lê. Ele descreve o V2 como o V1 corrigido (BR-DWGD + ERA5-Land), o oposto da base própria.
- Correção: nota em `:44` e `SAB_VERSOES:22`: "SAB_V2 = fase 1 (D39, grade própria do ar) + fase 2 (D40, rascunho, modelo próprio de solo e água) + correções aprovadas em 2026 em diante; ver a emenda 5 do D38".

### MÉDIO (10)

- **F-M1. Janela da precipitação: recomendações opostas em ~35 min.** `CLAUDE.md:88` e `JANELA:13` ("fica como hoje", 12–12), `PLANO:111` (12–12), `BRDWGD_COMO_FOI_FEITO:21` (automáticas 10–10). A nota T3Xr:134 (~20h40) e `ESCOLHAS_E3_D39.md:3` recomendaram 12–12. fad49ac6 (~21h15, `AUDITORIA_E3_D39.md:8, 15, 42`) passou a recomendar 10–10. Nada decidido. A parte do CLAUDE/JANELA é E-B7; a troca da recomendação é NOVA.
- **F-M2. Downloads: o pedido do responsável foi recusado e depois registrado.** `.task-notes/…T3Xr…:96`: "Pode, pelo GitHub", recusado pela conversa. A emenda 5 registra esse caminho. `CONTINUAR:39` ainda diz "esperam liberar os sites". NOVO.
- **F-M3. Leitura inicial sem passagem de 10–11/12.** `CLAUDE.md:10–15` manda ler a passagem mais nova, que é de 09/12. D39 e2, D40 e a emenda 5 só aparecem no topo do SAB_V2_DECISOES. Junto: `CLAUDE.md:73–93` (E-M12), seção G, `ANDAMENTO` parado em 09/12. NOVO na parte das passagens.
- **F-M4. Duas versões com o nome V1.9.** `REGISTRO_GERAL.md:350–378` ("V1.9 REPROVADA", D7, 29/11) × V1.9/V19R atual. Também `SAB_VERSOES:21` (E-B5), `FALTA:18`, `RESUMO_RESULTADOS:39`. NOVO quanto ao nome duplicado.
- **F-M5. M7reg: "depende do relatório" × "o relatório não decide".** `SAB_V2_DECISOES:88, 205` e `CLAUDE.md:78` × emenda 5 §6 (vazão CAMELS-BR). Nota T3Xr:6 ("26% passa"). Parte é E-A3; NOVO quanto à emenda 5.
- **F-M6. F0/X1 "ficam" em textos velhos.** `CLAUDE.md:86, 89`, `RESUMO_RESULTADOS:20, 22, 25` × A2/A3. E-M12 em parte.
- **F-M7. Resolução mista sem formato.** O D39 e1 (0,05°) e o D40:106 (0,1°) contra o `PADRAO` (grade única 394 × 394) e o B9. NOVO.
- **F-M8. Formato escrito como decidido.** `PADRAO:100/109` × B9 `:177` e `PADRAO:117` ("rodada única"). Parte é E-A2.
- **F-M9. REGISTRO_GERAL e REGISTRO_MANUAL param em 29/11, sem aviso.** NOVO.
- **F-M10. Fase 2 (solo e água) ainda em rascunho, sem nota nos textos que descrevem o V2.** O D40 não foi aprovado e o `PLANO` não o cita. Ligado ao F-A9.

### BAIXO (6)

- **F-B1.** Horizonte da previsão: 15 dias (`CLAUDE.md:24`, `PERIODOS:16`, `D37` e1) × 16 dias (`REGISTRO_GERAL:20`).
- **F-B2.** `PERIODOS:13` "7 variáveis" × 8 (PADRAO/D39, com o DPV).
- **F-B3.** `SAB_COMPLEMENTO` "temperatura da folha" × `PADRAO` "temperatura da superfície".
- **F-B4.** Semente 20261212 para duas coisas (emenda 5 §4 e D40).
- **F-B5.** `D39` e1 item 5 "cota não conferida" (lida em 11/12, B9).
- **F-B6.** `PLANO:5, 27`, `FALTA:59` e `SAB_V2_DECISOES:220` supõem o V1 disponível ou escolhível, contra `SAB_V2_DECISOES:12` (o V1 sai do Earth Engine depois do V2).

**Total: 9 altas, 10 médias, 6 baixas** (o F-A8 é o mesmo assunto do E-A4, contado aqui pelos lugares extras).

---

## 3. Status dos já conhecidos (frente E e REVISAO_CONFERENCIAS)

| Id | Assunto | Status em fdd6bed4 |
|---|---|---|
| E-A1 | B1 antigo (U) | Continua aberto (`CONTINUAR:100`, `SAB_VERSOES:223–226`). A emenda 5 §4 acrescenta o teste por blocos e não anota o B1. |
| E-A2 | 248 × 496 bandas | Continua aberto (`PADRAO:100–113` × B9 `:177`). |
| E-A3 | M7reg "cortado ≤ 3,0%" | Continua aberto. A emenda 5 §6 muda o critério (vazão) e a linha C `:205` não foi anotada (F-M5). |
| E-A4 | × 0,941 | Continua aberto; lugares extras em F-A8. |
| E-M1 | "Esperar tudo" sem marca | Continua aberto (`:126`). |
| E-M10 | Seções B/C velhas | Continua aberto. Somam-se B13 (F-A1) e C `:205/:208` (F-M5, F-A4). |
| E-M12 | CLAUDE.md "Decididos" de 30/11 | Continua aberto (`CLAUDE.md:73–93`). |
| E-B5 | `SAB_VERSOES:21` | Continua aberto. |
| E-B7 | Janela no CLAUDE/JANELA | Continua aberto, agravado pela troca da recomendação (F-M1). |
| REVISAO ponto 2 | RESUMO_SAB_V2 sem o veto do T4 | Continua aberto (F-A2). |
| REVISAO ponto 8 | M1 dentro da amostra | Corrigido na versão gravada da emenda 5. O `SAB_COMPLEMENTO:54–55/105` ainda diz "independente" (F-A1). |

---

## 4. O que não consegui abrir ou conferir

- O texto exato da conversa que recomendou "deixar o histórico do ar no BR-DWGD" não foi localizado. As notas abertas (G2KB8, T3Xr) não trazem essa frase. A origem provável é o B13 sem nota (F-A1). **Não conferido.**
- As linhas exatas dos itens 3 e 7 da emenda 4 do D38 estão marcadas como "~" (lidas por trecho, sem o número exato). O conteúdo foi conferido.
- Não abri o estado dos PRs nem outros ramos além de `origin/validacoes-2` e `origin/main:CLAUDE.md`.
- Não abri o artigo original do BR-DWGD. A janela das automáticas (10–10 UTC) vem só de `BRDWGD_COMO_FOI_FEITO:21`.
- As decisões dadas só em conversa, sem nota, não puderam ser vistas.
- `.task-notes/…RfGs…` é de outro assunto (NEXUS-RURAL); ignorado.

---

## 5. Conferência das fontes

| Fonte | Aberta | Observação |
|---|---|---|
| `registro/SAB_V2_DECISOES.md` (fdd6bed4) | ✅ | linhas atuais conferidas |
| `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` (emenda 5) | ✅ | `:353`, `:391–394`, `:418–419`, `:481` conferidas |
| `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` | ✅ | |
| `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md` | ✅ | |
| `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` | ✅ | |
| `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` | ✅ | |
| `pesquisa/PLANO_SAB_V2.md` | ✅ | |
| `registro/CONTINUAR_AQUI.md` | ✅ | |
| `registro/RESUMO_RESULTADOS.md` + `resultados_d13/V4.md` | ✅ | |
| `registro/RESUMO_SAB_V2.md` (2 cópias) | ✅ | |
| `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md` | ✅ | |
| `registro/SAB_COMPLEMENTO_E_DECISOES_2026-12-07.md` | ✅ | |
| `registro/PADRAO_NOMES_SAB_V2.md` | ✅ | |
| `registro/PERIODOS_FONTES_2026-12-07.md` | ✅ | |
| `registro/FALTA_SAB_V2.md` | ✅ | |
| `registro/REGISTRO_MANUAL.md`, `REGISTRO_GERAL.md` | ✅ | |
| `registro/ANDAMENTO.md`, `AUDITORIA_PROJETO.md` | ✅ | |
| `registro/PASSAGEM_2026-12-09_NOITE.md` | ✅ | |
| `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` | ✅ | |
| `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md` | ✅ | |
| `entrega/JANELA_DA_PRECIPITACAO.md`, `PROTOCOLO_D20`, `resultados_d20` | ✅ | |
| `CLAUDE.md` (validacoes-2 e main) | ✅ | |
| `.task-notes` G2KB8, T3Xr, RfGs | ✅ | |
| `sab_v2_preparo/` (RASCUNHO_EMENDA5, REVISAO_CONFERENCIAS) | ✅ | |
| `ESCOLHAS_E3_D39.md`, `AUDITORIA_E3_D39.md` | ✅ | |
| Conversa da recomendação "ar no BR-DWGD" | ❌ | não localizada |
| PRs e outros ramos | ❌ | fora do que foi aberto |
| Artigo do BR-DWGD | ❌ | não aberto |

---

## 6. Commits novos

- **fdd6bed4** (emenda 5 do D38, 12/12 00:32 UTC). Em vigor para o ar do histórico. Contradiz:
  - a si mesmo no vento (F-A5);
  - o B13, a l.44 e a A2 do SAB_V2_DECISOES, que não foram anotados (F-A1, F-A9, F-A2);
  - o `CONTINUAR:39` sobre os downloads (F-M2);
  - a linha C `:205` do M7reg (F-M5).

  Deixa abertos a precipitação (F-A6) e 2026 (F-A4).
- **fad49ac6** (rascunho da emenda 3 do D39). Recomenda 10–10 UTC depois de a conversa ter recomendado 12–12 meia hora antes (F-M1). Não muda nenhum protocolo.
- `git log` final (12/12): nenhum commit depois de fdd6bed4.


---

## Anexo: G_FONTES_E_LACUNAS

# FRENTE G: fontes de cada variável e lacunas para a meta (SAB_V1 → SAB_V2)

Só leitura. Clones: `sab-pedidos` ramo `validacoes-2` HEAD 4cadc24, mais `origin/validacoes-2` com fad49ac6 (rascunho
da emenda 3 do D39, auditado) e fdd6bed4 (emenda 5 do D38), lidos por `git show`; `sab-motor` `main` dc37e5e.
Citações "arquivo:linha" foram abertas com `sed -n`/`grep -n` nesta frente. Linhas do D38 com "e5" são da versão
de `origin/validacoes-2` (emenda 5, cabeçalho em :314).

## 0. Critério e leituras da frase do responsável

Frase (12/12 00h30): "quero fazer toda base histórica e ano atual, mas somente a previsão com identidade própria minha
e com o maior rigor estatístico e literário possível, é melhor com tudo já temos no mercado".

- **(a)** tudo próprio, inclusive a previsão; **(b)** histórico e ano atual próprios, previsão própria também. Como
  escritas pelo coordenador, (a) e (b) dizem a mesma coisa e dão **a mesma tabela**.
- **(c) leitura literal** (acrescentada por esta frente): "fazer toda a base histórica e o ano atual" (pode ser com o
  melhor do mercado) "mas somente a previsão com identidade própria". Nessa leitura, as lacunas de **"ser próprio"**
  no histórico e no ano corrente caem de alto para médio; as de **"melhor que o mercado"** e todas as da previsão
  continuam como estão. A tabela marca com "(c↓)" o que muda.
- **Ambiguidade de "é melhor com tudo [o que] já temos no mercado":** "melhor *que* o mercado" (meta de benchmark)
  ou "feito *com* o mercado" (usar os produtos como insumo). As duas pedem o mesmo teste: só dá para afirmar uma ou
  outra comparando o V2 com os produtos de mercado em verdade independente (lacuna G-L2). **Pergunta ao responsável
  recomendada**, sem bloquear nada.

Legenda de gravidade: **alto** = sem fechar a lacuna não dá para dizer que o SAB é próprio ou melhor naquela variável
e período. Categorias: **[DEP]** dependência de terceiros (fato), **[LAC]** lacuna para a meta, **[FURO]** algo
fixado que contraria a literatura.

## 1. Legenda das fontes (o que cada sigla da tabela quer dizer)

| Sigla | O que é | Onde |
|---|---|---|
| V1-hist | SAB_V1 1961–2025 = BR-DWGD v_3.2.4 nas 7 variáveis do ar; solo e água do ERA5-Land "calibrado" | `registro/PERIODOS_FONTES_2026-12-07.md:13–14`; motor histórico `entrega/base_07/originais_somente_registro/O0_motor_mestre_V1_0_SAB_V1_historico.py:2` |
| V1-ano | 2026 = ERA5-Land DAILY_AGGR calibrado contra médias mensais BR-DWGD × ERA5 1986–2025 (motor V1.7/V1.8) | `PERIODOS:15`; `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py:169, 792–873`; `O2_climatologia_SICSB_1986_2025.py:66–69` |
| V1-prev | GFS 0,25° 00Z, +15 d, matriz por prazo (média e variância) contra o BR-DWGD 2021–2025, só GFS v16 | `PERIODOS:16`; motor `:170, :215, :258, :277`; `entrega/base_07/03_matriz_gfs_v2_1.py:2, 19, 90–99` |
| CAL-P | P multiplicativa por mês + teto 1,5 × máx. BR-DWGD | motor `:290, :827` |
| CAL-ar | Tmax/Tmin aditivas (`:840–841`), UR por EQM (`:831`, asset `:173`), u2 multiplicativa sobre média vetorial × 0,748 (`:812–813, :831–838`), Rs multiplicativa ≤ Rso (`:839`) | motor |
| CAL-solo | θ e escoamento × fator SMAP L4/ERA5 2015–2025 (`:171, :853–872`); o fator do escoamento usa overland_runoff_flux e baseflow_flux do SMAP L4 | motor; `O4_solo_SICSB_SOLO_2015_2025.py:53–57, 69–71`; `O0:153–167` |
| BRUTO | ETr, T (banda trocada), Ts (soil_temperature_level_1), Tsup (skin) do ERA5-Land sem calibração | motor `:845–851`; `O0:185–188` |
| LIM | ETr ≤ ETo e T ≤ ETr | motor `:771–776`; `O0:217–222` |
| BALDE | previsão de solo/água: balde SCS-CN com P e ETo do GFS calibrado | motor `:1230–1257` (CN `:1239`, ETr `:1246`); Ts/Tsup mascaradas `:1258–1259` |
| A2 | correções "decididas" do V2: P V1.8 (`:75`), F2w (`:76`), X7reg (`:77`), Rs N × 0,941 (`:79`), u2 NE × 0,825 (`:80`), ETo N × 0,928 / NE × 0,923 (`:81`), ETr ≤ ETo em 2026 e T2 (`:82`), E3 (`:83`), R2 (`:84`), M2r/M7reg (`:85`), U0b (`:86`) | `registro/SAB_V2_DECISOES.md:72–86` |
| D39-f1 | grade própria das estações, fase 1, 8 bandas (P, Tmax, Tmin, UR, Rs, u2, ETo, DPV); IDW/ADW de referência e concorrentes (krigagem com covariáveis incl. ERA5-Land e satélite, anomalia, altitude, P em duas etapas); comparação **só com o BR-DWGD**; refazer todo ano | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:21–29, 110–115, 121, 140–148`; emenda 2 `:196–201` |
| D39-fora | fora da emenda 2: previsão; itens 3, 4, 6 e 7 da e4 do D38; E3 com P própria | D39 `:214–217` |
| D38-e5 | ar do histórico passa à grade do D39 (`:391–395`); verdade independente = ISD/GSOD, SONDA/LABREN/BSRN, estaduais, Agritempo (`:396–401`), downloads 403 (`:411–414`); P e vento sobre o BR-DWGD seguem decisão própria (`:418–419`); calibração de 2026 contra o BR-DWGD fora da emenda (`:321–322`) | `origin/validacoes-2:pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` |
| D40 | rascunho: Noah-MP v5 para as 8 bandas de solo e água, 1961–2026 (`:32–42, :58–60`); reservas VIC 5 e ERA5-Land calibrado (`:70–74`); forçante só da fase 1, sem reanálise nem satélite (`:76–108`, `:96`); mapas de terceiros (`:109–123`), **"2026 repete 2025"** (`:118`); T sem referência independente (`:168–170`); θ por CEMADEN/SMAP (`:171–177`); Ts/Tsup (`:178–181`); ETr > ETo pede decisão (`:182–184`); SMAP L4, GLEAM, MOD16, GLDAS, MERRA-2 excluídos da decisão (`:185–190`) | `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md` |
| D37 | prev. no V2: X7reg sobre o GFS; M2r, T2, U0b nos dias previstos; ≥ 30 emissões (`:100–105`); e3 prioridade BR-DWGD > ERA5-Land > GFS (`:168–187`); e4 previsão: ganho sobre climatologia SAB 1991–2020 e persistência (`:214–216`) | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` |
| D23 | comparação descritiva, dentro da amostra, 626 convencionais, só P/Tmax/Tmin/Rs, contra ERA5-Land, CHIRPS, PERSIANN, IMERG, GLDAS, POWER | `pesquisa/PROTOCOLO_D23_VALIDACAO_DIARIA_MENSAL.md:27–50`; `pesquisa/resultados_d23/BASES.md` |

## 2. Tabela variável × período

Nomes curtos de `registro/PADRAO_NOMES_SAB_V2.md:123–144`. "Fixado?" = o teste contra o produto de mercado está em
protocolo com linha. Referências [Rn] na seção 7.

### 2.1 Precipitação — `pr`

| Período | (1) Hoje no V1 | (2) Decidido para o V2 | (3) Ainda de terceiros | (4) Falta para próprio e melhor | (5) Benchmark de mercado / fixado? |
|---|---|---|---|---|---|
| Histórico 1961–2025 | BR-DWGD v_3.2.4 (`PERIODOS:13`) | D39-f1 na grade própria (`D39:196–201`), mas a relação com C0–C3 sobre o BR-DWGD segue "decisão própria" (`D38-e5:418–419`; `D39:214–217`). Duas vias em paralelo = F-A6 | Se o D39 piorar, fica o BR-DWGD (`D39:130–138`); rede menor que a do autor, ~9 mil × 15.116 (`D39:151–152`); covariável ERA5-Land/satélite na krigagem (`D39:110–115`, `:172–184`) | Decidir a via (F-A6); QC Durre [R9] (já citado em `D39:99`); homogeneização WMO-1245 [R10] (D39 usa Pettitt/SNHT `:101–103`); ensemble de incerteza [R11][R12]; validação por rede guardada + blocos (já em `D39:116–120`) | MSWEP [R5], CHIRPS [R4], MERGE/CPTEC [R6] (1998–), IMERG, BR-DWGD [R1][R2]. **Fixado só o BR-DWGD** (`D39:121`). Os outros: só o D23, descritivo e dentro da amostra |
| Ano corrente 2026 → 2027 | ERA5-Land × fator mensal + teto 1,5 (motor `:806, :827, :290`) | A2:75–77 (V1.8, F2w, X7reg); D37 e3 põe BR-DWGD > ERA5 > GFS (`:168–187`), D39 §6 troca anual (`:140–148`): sem regra única = F-A4; calibração de 2026 fora da e5 (`D38-e5:321–322`); B10 troca desligada (`SAB_V2_DECISOES:175`) | Forçante ERA5-Land; fator e teto treinados no BR-DWGD; F2w usa produto de satélite/estação do dia (A2:76) | Grade de estações em tempo quase real (INMET automáticas, ANA telemétricas) com fusão satélite à maneira do MERGE [R6] — **nenhum protocolo** (G-L3) | D23: em 2026 o SAB fica **atrás** do CHIRPS (r diário 0,42 × 0,45; mensal 0,83 × 0,93) e do ERA5 (0,45 × 0,46) (`BASES.md:14–15, 22`). Benchmark contra MERGE/IMERG Late/CHIRPS-prelim **não fixado** |
| Previsão 15 d | GFS × matriz por prazo (`:1188`) | X7reg sobre o GFS (`D37:100–102`); F2w não existe na previsão | GFS (modelo único, v16 na matriz) | Protocolo próprio (F-A7): conjunto (GEFS [R19], ECMWF ENS), pós-processamento probabilístico (EMOS/CSGD [R16][R17]), CRPS [R15], diagrama de confiabilidade, Brier por limiar | **Só climatologia e persistência** (`D37:214–216`). GFS bruto, ECMWF e GEFS **não fixados** |

### 2.2 Tmax, Tmin e amplitude — `tasmax`, `tasmin`, `dtr`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | BR-DWGD (`PERIODOS:13`); `dtr` derivado | Grade própria D39 (`D38-e5:391–395`); BR-DWGD provisório até o B14 e reserva | Verdade independente depende de ISD/GSOD etc. com 403 (`D38-e5:411–414`); sem ela, decide a validação cruzada (`:407–410`) | Baixar e travar a rede independente antes de rodar (G-L5); ensemble [R11][R12]; homogeneização [R10] | BR-DWGD (fixado, `D39:121`); ERA5-Land [R3] **não fixado** |
| Ano corrente | ERA5-Land + aditiva mensal (motor `:840–841`) | Sem decisão própria (F-A4) | ERA5-Land; climatologia do BR-DWGD | Grade de estações em tempo quase real (G-L3) | D23 2026: SAB r 0,93 × ERA5 0,90 (Tmax) (`BASES.md:61`); não fixado |
| Previsão | GFS por variância, meia-amplitude (motor `:1189–1200`) | Matriz GFS (pendência 4, `PADRAO:81–89`) | GFS | Como em `pr` | Só clima/persistência (`D37:214–216`) |

### 2.3 Umidade relativa — `hurs`; DPV — `vpd`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | UR do BR-DWGD; DPV calculado das Tmax/Tmin/UR do BR-DWGD com es 17,625 (`sab_pedido.py:1020–1035`) | Grade própria D39 (`D38-e5:391–395`); UR "como cada rede mede" no rascunho e3 (`RASCUNHO_EMENDA3_D39.md:18–43`) | Pendências 2 e 5 (UR e equação de es) (`PADRAO:81–89`) | Rede independente (G-L5) | BR-DWGD (fixado); ERA5-Land não |
| Ano corrente | UR pelo ponto de orvalho do ERA5-Land + EQM (motor `:819–821, :831`); DPV `:842–843` | F-A4 | ERA5-Land; EQM treinado no BR-DWGD | G-L3 | D23 não cobre UR; `RESULTADOS.md` dá −3,4 pontos em 2026 |
| Previsão | GFS + matriz (`:1203–1209`) | Matriz | GFS | Como em `pr` | Clima/persistência |

### 2.4 Vento a 2 m — `u2`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | BR-DWGD | Contraditório: grade própria (`D38-e5:391`) × "decisão própria" (`:418–419`) = F-A5 | Conversão × 0,748 de 10 m para 2 m (rascunho e3); u2 NE × 0,825 (A2:80) | Fechar F-A5; rede independente | BR-DWGD (fixado); ERA5-Land não |
| Ano corrente | |média vetorial| × 0,748 × fator mensal (motor `:812–813, :831–838`) | A2:80 (NE × 0,825) | ERA5-Land; fator do BR-DWGD | G-L3 | `RESULTADOS.md` 2026: +22,7%; não fixado |
| Previsão | GFS × 0,748 + matriz (`:1163, :1202`) | Matriz | GFS | Como em `pr` | Clima/persistência |

### 2.5 Radiação solar — `rsds`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | BR-DWGD | Grade própria D39 (Angström, `D39:105–106`) | Angström precisa de insolação; verdade SONDA/LABREN/BSRN bloqueada (`D38-e5:411–414`) | Rede de piranômetros independente; satélite como concorrente (`D39:172–184`) | BR-DWGD (fixado); ERA5-Land, POWER, produtos de satélite não |
| Ano corrente | ERA5-Land × fator ≤ Rso (motor `:815–816, :839`) | A2:79 Rs N × 0,941 (E-A4; λ 0 em `V18E_DECISAO.json`; a V1.8 gravada não tem o fator, `SAB_VERSOES:249–259`) | ERA5-Land | G-L3 | D23 2026: SAB r 0,83 × ERA5 0,83 (`BASES.md:123`); não fixado |
| Previsão | GFS + matriz | Matriz | GFS | Como em `pr` | Clima/persistência |

### 2.6 ETo — `eto`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | PM FAO-56 das variáveis BR-DWGD (motor `:738`) | Grade própria D39 (8ª banda) | As das entradas | As das entradas | BR-DWGD; EVAonline (ajustado ao BR-DWGD, `EVAONLINE.md`); não fixado além do BR-DWGD |
| Ano corrente | PM das entradas calibradas (`:842`) | A2:81 ETo N × 0,928, NE × 0,923 | ERA5-Land | G-L3 | Não fixado |
| Previsão | PM das entradas GFS calibradas | Matriz | GFS | Previsão probabilística da ETo a partir do conjunto | Clima/persistência |

### 2.7 ET real — `evspsbl`; transpiração — `tran`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land bruto (`O0:185–188`), T pela banda trocada evaporation_from_bare_soil_sum (`PADRAO:62–74`; D-06); LIM ETr ≤ ETo e T ≤ ETr (`O0:217–222`) | Fase 2 D40 (Noah-MP), **rascunho** (F-M10); até lá ERA5-Land calibrado (`D39:202–208`) | ERA5-Land; no D40 forçante da fase 1 + mapas de terceiros (`D40:109–123`) | **[FURO G-F1]** ETr ≤ ETo; T sem referência independente, decisão (a)/(b) pendente (`D40:168–170`); verdade por fluxo turbulento (torres, `de Ávila 2023` [R21]) | GLEAM [R7][R8], MOD16: **excluídos da decisão** (`D40:185–190`); nenhum teste de "melhor que" fixado |
| Ano corrente | ERA5-Land bruto + LIM (motor `:845–851, :771–776`) | A2:82 ETr ≤ ETo em 2026 e T2 (T2 vetado no D38: F-A2) | ERA5-Land | D40 `:118` "2026 repete 2025" só para mapas; forçante própria do ano depende da fase 1 anual | Não fixado |
| Previsão | Balde SCS-CN (`:1246`) | T2 aplicado aos dias previstos (`D37:100–105`) | GFS | **[FURO G-F2]** | Clima/persistência |

### 2.8 Escoamento — `mrros` (Qs), `mrrob` (Qsb), `mrro` (Q)

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land × fator SMAP L4/ERA5 2015–2025 (`O0:153–167`; alvo = overland_runoff_flux e baseflow_flux do SMAP L4, `O4:69–71`) | D40 (rascunho); M2r/M7reg (A2:85); E3 Qs ≤ P (A2:83), com P própria fora do escopo (`D39:214–217`) | ERA5-Land; fator do SMAP L4 (modelo Catchment, não observação) | **[FURO G-F3]**; validação contra vazão (CAMELS-BR, `D38-e5:447–452`) com bacias guardadas | GloFAS/GLDAS/ERA5-Land contra vazão: não fixado; só M7reg contra vazão |
| Ano corrente | Idem com ERA5-Land do ano (motor `:853–872`) | A2:85 | Idem | Idem | Não fixado |
| Previsão | Balde SCS-CN (`:1230–1257`) | M2r nos dias previstos (`D37:100–105`) | GFS; CN de tabela | **[FURO G-F2]**; previsão por conjunto hidrológico | Clima/persistência; vazão ANA telemétrica para coleta (`D37:103`) |

### 2.9 Umidade do solo — `sm05` (0–5 cm), `sm100` (0–100 cm)

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land camada 1 (e 0–100) × fator SMAP L4 (`PADRAO:62–74`; `O0:153–167`) | D40 Noah-MP (rascunho); U0b (A2:86); limite θ ≤ porosidade (`PLANO:116–118`) | SMAP L4 ajustou a linha de base (`D40:185–187`); mapas de solo de terceiros (`D40:109–123`) | Verdade in situ: CEMADEN semiárido 2015–2019 a 10/20 cm (`D38-e5:427–432`) — cobre pouco espaço e só desde 2015; ISMN sem rede no Brasil | ESA CCI SM, SMAP L3/L4, ERA5-Land: **não fixados** (SMAP L4 excluído da decisão, `D40:185`) |
| Ano corrente | Idem com o ano | U0b | Idem | Idem | Não fixado |
| Previsão | Balde SCS-CN | U0b nos dias previstos (`D37:100–105`) | GFS | **[FURO G-F2]** | Clima/persistência |

### 2.10 Temperatura do solo — `tsl`; temperatura da superfície — `ts`

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Histórico | ERA5-Land bruto, soil_temperature_level_1 e skin (`O0:185–188`) | D40 (rascunho) | ERA5-Land | Ts sem rede de geotermômetros decidida; Tsup só MODIS desde 2000 (`D40:178–181`) | MODIS LST (Tsup): não fixado; Ts: nenhum |
| Ano corrente | ERA5-Land bruto (motor `:848–851`) | — | ERA5-Land | Idem | Não fixado |
| Previsão | **Sem valor**: mascaradas (motor `:1258–1259`; D8 deixa vazias) | Nada decidido | — | Previsão inexistente | — |

### 2.11 Derivadas de exportação — `pmqs` (P − Qs), `def` (ETo − ETr)

| Período | (1) | (2) | (3) | (4) | (5) |
|---|---|---|---|---|---|
| Todos | `pmqs` = max(pr − Qs, 0) (`sab_pedido.py:1127`); `def` = ETo − ETr ≥ 0 por causa do LIM | Herdam pr, Qs, ETo e ETr | Herdam | `def ≥ 0` é consequência do **[FURO G-F1]**; com P própria e Qs do ERA5-Land, E3 fica sem regra (`D39:216`) | Nenhum produto de mercado direto |

## 3. Furos de método (algo fixado que contraria a literatura)

**G-F1. "ET real ≤ ETo" tratado como limite físico.** ALTO. NOVO quanto ao código e à regra (o D40 já pede decisão,
`:182–184`).
- Onde: `pesquisa/PLANO_SAB_V2.md:116–118` ("só limites físicos ... ET real ≤ ETo"); `SAB_V2_DECISOES.md:82` (A2);
  motor `05b_motor_sab_v1_7b_GRAVACAO.py:771–776`; `O0_motor_mestre_V1_0_SAB_V1_historico.py:217–222`.
- Por que é furo: a FAO-56 [R20] define Kc = ETc/ETo e diz que Kc fica 5–10% acima da referência e até 15–20% em
  culturas altas, e pode passar de 1 com solo molhado. ETr > ETo é físico (floresta, irrigação, logo após a chuva). O
  corte trunca a ETr na Amazônia e faz `def` nunca negativo por construção. Com isso a ETr do SAB não pode ser dita
  melhor que GLEAM/MOD16, que não cortam.
- O que fazer: tirar a regra da lista de "limites físicos" do PLANO; decidir no D40 item 10 antes de rodar (regra 5),
  com teto físico (energia disponível) e não ETo.

**G-F2. Correções treinadas na saída do ERA5-Land aplicadas a outra fonte (balde do GFS).** MÉDIO. NOVO.
- Onde: `D37:100–105` (M2r, T2, U0b "aplicados aos dias previstos"); a fonte dos dias previstos é o balde SCS-CN
  (motor `:1230–1257`), não o ERA5-Land.
- Por que é furo: uma correção estatística vale para o sistema em que foi treinada (princípio do MOS; Wilks [R14],
  cap. de pós-processamento). Aplicar uma função ajustada ao ERA5-Land a um balde de CN tabelado não tem suporte; o
  erro do balde tem outra estrutura. Mede-se só depois de ≥ 30 emissões (`D37:103–104`), mas a regra já está fixada.
- O que fazer: treinar cada correção na fonte em que é aplicada, ou trocar o balde pelo modelo da fase 2 rodado com a
  previsão (tudo dentro do protocolo de previsão, G-L1).

**G-F3. Escoamento do SAB_V1 escalado para o escoamento modelado do SMAP L4.** MÉDIO. NOVO.
- Onde: `O4_solo_SICSB_SOLO_2015_2025.py:69–71` (overland_runoff_flux, baseflow_flux como alvo); `O0:153–167`;
  motor `:853–872`.
- Por que é furo: o escoamento do SMAP L4 é saída do modelo Catchment, não medida; o fator troca o viés de um modelo
  pelo de outro e o rótulo "calibrado" sugere ajuste a observação. Não há validação contra vazão na construção do
  fator. Vale para todo o histórico 1961–2025 (fator de 2015–2025 aplicado a 1961).
- O que fazer: documentar no registro como "ajuste a produto modelado"; na fase 2, verdade = vazão (CAMELS-BR,
  `D38-e5:447–452`) com bacias guardadas. O D40 já exclui o SMAP L4 da decisão (`:185`), mas não diz nada do fator
  que está no SAB_V1.

## 4. Lacunas para a meta, em ordem de importância

### ALTO (7)

**G-L1. Previsão própria: sem protocolo, sem conjunto, sem verificação probabilística e sem benchmark de mercado.**
[LAC] JÁ CONHECIDO quanto à falta de protocolo (**F-A7**); NOVO quanto ao benchmark e ao método. Vale em (a), (b) e (c).
- Fato: a previsão fica fora do D39 (`:214–217`); GEFS "a abrir" (`PLANO:114`) e fora do escopo do protocolo geral
  (`pesquisa/PROTOCOLO.md:74–77`); a matriz é só GFS v16 2021-03-23 a 2025-12-31 contra o BR-DWGD
  (`03_matriz_gfs_v2_1.py:19, 90–99`), enquanto o alvo do D8 é o dia ERA5 do SAB (`origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:38–45`).
- NOVO: o único teste fixado é ganho sobre climatologia do SAB e persistência (`D37:214–216`), métricas
  determinísticas (viés, MAE, RMSE, r, ETS). Não há CRPS [R15], confiabilidade, nem comparação com GFS bruto, GEFS ou
  ECMWF. Sem isso não dá para dizer "melhor que o mercado" na previsão.
- Falta: protocolo próprio fixado antes de rodar com (i) base de modelos (GEFS reforecast [R19]; ECMWF open data,
  membros ENS e licença **não conferidos**); (ii) pós-processamento EMOS/NGR [R16] e, para P, distribuição censurada;
  (iii) verificação por CRPS/CRPSS, Brier por limiar, confiabilidade e ETS, por prazo e região, com IC em blocos;
  (iv) benchmark obrigatório contra GFS bruto, GFS-matriz atual e ECMWF; (v) troca para o GFS v17 (data **não
  conferida**) prevista no protocolo, porque a matriz é de v16.

**G-L2. Nenhum benchmark contra produtos de mercado fixado em protocolo para o V2.** [LAC] NOVO. Vale em (a), (b) e
(c) (é o "melhor que o mercado").
- Fato: a fase 1 compara só com o BR-DWGD (`D39:121, 123–128`); o D40 exclui GLEAM, SMAP L4, MOD16, GLDAS e MERRA-2
  da decisão (`D40:185–190`); o D23, que compara com ERA5-Land, CHIRPS, PERSIANN, IMERG, GLDAS e POWER, é descritivo,
  dentro da amostra, nas 626 convencionais e só P/Tmax/Tmin/Rs (`D23:27–50`).
- Falta, por variável: P × MSWEP [R5], MERGE [R6], CHIRPS [R4], IMERG; ar × ERA5-Land [R3]; θ × ESA CCI e SMAP; ETr ×
  GLEAM [R7][R8] e MOD16; Qs/Q × vazão observada. Sempre em rede guardada independente das redes que os produtos
  usaram (MSWEP e MERGE assimilam pluviômetros, então a rede guardada precisa ser checada contra as listas deles).
  "Excluir da decisão" pode continuar, mas o resultado comparativo precisa estar fixado antes de rodar (regra 5).

**G-L3. Ano corrente (2026, depois 2027) sem caminho próprio.** [LAC] Parte JÁ CONHECIDA (**F-A4**: sem regra única);
NOVO quanto ao desempenho e ao método. Em (c): "próprio" cai para médio; "melhor" continua alto.
- Fato: ERA5-Land calibrado contra a climatologia do BR-DWGD (motor `:169, :792–873`); calibração de 2026 fora da
  emenda 5 (`D38-e5:321–322`); revisão anual da calibração não adotada (`PERIODOS:1`); D40 "2026 repete 2025"
  (`:118`); B10 pendente (`SAB_V2_DECISOES:175`).
- NOVO: o próprio D23 mostra o SAB de 2026 atrás do CHIRPS e do ERA5-Land na precipitação diária e mensal
  (`BASES.md:14–15, 22–23`). Não há protocolo de grade de estações em tempo quase real (INMET automáticas, ANA
  telemétricas, CEMADEN) com fusão de satélite, que é o que o MERGE [R6] faz desde 1998.
- Falta: decidir a referência do ano corrente (F-A4) e abrir um protocolo "D39 em tempo quase real" (mesmo QC e
  interpolação da fase 1, rodado todo dia, com provisório → definitivo).

**G-L4. Fase 2 (solo e água, 8 bandas) só em rascunho; até lá as 8 bandas são ERA5-Land, parte bruta.** [LAC] Parte
JÁ CONHECIDA (**F-M10**). Em (c) cai para médio no histórico.
- Fato: ETr, T, Ts, Tsup brutos do ERA5-Land (motor `:845–851`); θ e escoamento × fator SMAP L4; o D39 e2 deixa as 8
  bandas no ERA5-Land calibrado (`D39:202–208`).
- NOVO: mesmo aprovado, o D40 não tem verdade independente para T (`:168–170`) nem para Ts (`:178–181`); θ in situ só
  no semiárido 2015–2019 (`D38-e5:427–432`). Para 3 das 8 bandas não dá para dizer "melhor" com nenhum teste.

**G-L5. Verdade independente das variáveis do ar depende de downloads bloqueados.** [DEP]/[LAC] Parte JÁ CONHECIDA
(**F-M2**, o caminho pelo GitHub). Vale em (a), (b) e (c) para "melhor".
- Fato: ISD/GHCN-Daily, BSRN e a pasta do BR-DWGD deram 403 (`D38-e5:411–414`); sem verdade independente decide a
  validação cruzada (`:407–410`); a lista de postos do BR-DWGD não foi achada (`:488`), então não dá para garantir que
  a rede guardada não entrou no BR-DWGD.
- Falta: baixar pela fila do GitHub com "pode" por fonte e **travar** a lista de estações guardadas antes de rodar.

**G-L6. Precipitação histórica: via própria não decidida.** [LAC] JÁ CONHECIDO (**F-A6**). Em (c) cai para médio.
Só id; acrescento o risco do `D39:151–152` (rede ~9 mil × 15.116 do autor; SP, PR e CE podem piorar) e que o §5
devolve ao BR-DWGD onde piorar (`D39:130–138`), o que deixa a P parcialmente de terceiros por desenho.

**G-L7. Previsão das bandas de solo e água sem modelo próprio; Ts e Tsup sem previsão.** [LAC] NOVO. Vale em (a), (b)
e (c).
- Fato: balde SCS-CN com CN tabelado (motor `:1230–1257`); Ts/Tsup mascaradas (`:1258–1259`); o D40 não trata
  previsão (F-A7 cita isso de passagem). Ver também G-F2.
- Falta: rodar o modelo da fase 2 com a forçante prevista (conjunto), com estado inicial do próprio SAB, e verificar
  contra θ in situ e vazão.

### MÉDIO (6)

- **G-L8. Sem conjunto de incerteza da grade.** [LAC] NOVO. Newman et al. 2015 [R11] e Cornes et al. 2018 [R12]
  entregam membros ou incerteza por célula; o D39 tem "faixa de incerteza" só como item "a abrir" (`PLANO:114`).
  Sem isso a comparação com produtos que trazem incerteza fica só na média.
- **G-L9. Interpolação: krigagem com ERA5-Land como covariável na fase 1.** [DEP] NOVO. `D39:110–115`. Se vencer,
  a grade "própria" do ar terá ERA5-Land dentro; o D40 já pede aviso (`:97–99`). Literatura (Hofstra et al. 2008
  [R13]) sustenta a krigagem; o ponto é registrar o que fica de terceiros.
- **G-L10. Revisão anual da calibração não adotada × D39 refeito todo ano.** [LAC] NOVO como ligação: `PERIODOS:1`
  × `D39:140–148`. Ligado a F-A4.
- **G-L11. Janela do dia da precipitação (12–12 × 10–10).** JÁ CONHECIDO (**F-M1**, E-B7). Só id.
- **G-L12. Virada para 2027.** JÁ CONHECIDO (**A9**, **C-M5**). Só id.
- **G-L13. Matriz presa ao GFS v16.** [DEP] NOVO. `03_matriz_gfs_v2_1.py:19` (2021-03-23 a 2025-12-31). Uma troca
  de versão do GFS invalida a matriz sem aviso; a data da troca para o v17 **não foi conferida**.

### BAIXO (3)

- **G-L14. Mapas e relevo de terceiros no D40** (MapBiomas, SoilGrids, HYBRAS, LUH2/HYDE, GLOBMAP, Fan 2017;
  `D40:109–123`). [DEP] NOVO. É prática corrente e não tira a identidade; registrar como dependência declarada.
- **G-L15. Equação de es e DPV do histórico** (17,625 de Alduchov-Eskridge, `sab_pedido.py:1020–1035`, motor `:731`;
  pendência 5 em `PADRAO:81–89`). JÁ CONHECIDO como pendência.
- **G-L16. Durre et al. 2010 está conferido** e pode virar ✅ no rascunho da emenda 3 do D39
  (`RASCUNHO_EMENDA3_D39.md:45–49, 123`): no PDF, recorde 1828,8 mm, ≥ 20 valores iguais, tolerância 1 °C entre dias
  vizinhos, corroboração a ≤ 75 km, ±1 dia, ≥ 3 vizinhas. Nota: o rascunho usa 1.825 mm (`:18–43`) e a faixa 1.828,8 mm
  "a conferir" (`:123`); o valor do artigo é 1828,8 mm. NOVO.

## 5. Dependências de terceiros que ficam mesmo depois das decisões (fato)

| Onde | Dependência | Linha |
|---|---|---|
| Ar, histórico | BR-DWGD como provisório até o B14 e reserva; onde a grade própria piorar, fica o BR-DWGD | `D38-e5:391–395`; `D39:130–138` |
| Ar, histórico | ERA5-Land/satélite como covariável candidata | `D39:110–115, 172–184` |
| u2 | 0,748 (10 → 2 m) e NE × 0,825 | motor `:812–813`; A2:80 |
| Rs | N × 0,941 (não gravado na V1.8) | A2:79; `SAB_VERSOES:249–259` |
| P, ano corrente | fator mensal e teto 1,5 × máx. BR-DWGD | motor `:290, :827`; `D38-e5:321–322` |
| 8 bandas de solo/água | ERA5-Land até a fase 2; fator SMAP L4 | `D39:202–208`; `O4:69–71` |
| D40 | mapas de terceiros; reserva ERA5-Land calibrado | `D40:70–74, 109–123` |
| Previsão | GFS v16 (matriz); BR-DWGD 2021–2025 como alvo da matriz | `03_matriz_gfs_v2_1.py:19, 90–99` |
| Verdade | ISD/GHCN/BSRN/SONDA/Agritempo (bloqueados); CEMADEN (Mendeley) | `D38-e5:396–401, 411–414, 427–432` |

## 6. Situação dos já conhecidos tocados por esta frente

| Id | Situação nesta frente |
|---|---|
| F-A4 | Confirmado; G-L3 acrescenta o desempenho do D23 e a falta de grade em tempo quase real |
| F-A5 | Confirmado (vento); citado em 2.4 |
| F-A6 | Confirmado; G-L6 |
| F-A7 | Confirmado; G-L1 acrescenta benchmark e método probabilístico |
| F-M1 / E-B7 | Aberto; G-L11 |
| F-M2 | Aberto; G-L5 |
| F-M10 | Aberto; G-L4 |
| E-A4 / F-A8 | Aberto (Rs N × 0,941); citado em 2.5 |
| F-A2 | Aberto (T2); citado em 2.7 |
| D-06 | Banda trocada da transpiração: confirmada também no motor histórico (`O0:185–188`) e no `PADRAO:62–74` |
| A9, C-M5 | Aberto; G-L12 |
| Rascunho e3 do D39, item Durre | Pode passar a ✅ (G-L16) |

Nenhuma frente anterior tratou ETr ≤ ETo como furo (G-F1), M2r/T2/U0b no balde (G-F2), o fator SMAP L4 no escoamento
(G-F3), benchmark de mercado (G-L2) nem previsão das bandas de solo (G-L7).

## 7. Referências (conferidas na web nesta frente)

| Id | Referência | Conferência |
|---|---|---|
| R1 | Xavier, King e Scanlon 2016, Int. J. Climatol., "Daily gridded meteorological variables in Brazil (1980–2013)", doi 10.1002/joc.4518 | título ✅; DOI só pela URL (parcial) |
| R2 | Xavier, Scanlon, King e Alves 2022, Int. J. Climatol. 42(16):8390–8404, doi 10.1002/joc.7731 | ✅ |
| R3 | Muñoz-Sabater et al. 2021, ESSD 13:4349–4383, doi 10.5194/essd-13-4349-2021 (não assimila observações diretamente) | ✅ |
| R4 | Funk et al. 2015, Sci. Data 2:150066, doi 10.1038/sdata.2015.66 (CHIRPS) | ✅ |
| R5 | Beck et al. 2019, BAMS 100(3):473–500, doi 10.1175/BAMS-D-17-0138.1 (MSWEP v2) | ✅ |
| R6 | Rozante, Moreira, de Gonçalves e Vila 2010, Wea. Forecasting 25(3):885–894, doi 10.1175/2010WAF2222325.1 (MERGE; o README do CPTEC confirma IMERG V07B + pluviômetros, 1998–) | ✅ |
| R7 | Martens et al. 2017, GMD 10:1903, doi 10.5194/gmd-10-1903-2017 (GLEAM v3) | ✅ pela URL |
| R8 | Miralles et al. 2011, HESS 15:453, doi 10.5194/hess-15-453-2011 (GLEAM) | ✅ pela URL |
| R9 | Durre, Menne, Gleason, Houston e Vose 2010, JAMC 49:1615–1633, doi 10.1175/2010JAMC2375.1 | ✅ PDF aberto |
| R10 | WMO-No. 1245, Guidelines on Homogenization, 2020, ISBN 978-92-63-11245-3, doi 10.25607/OBP-1920 | ✅ |
| R11 | Newman et al. 2015, J. Hydrometeor. 16(6):2481–2500 (ensemble de grade, EUA) | **não conferido** (autores e DOI não exibidos) |
| R12 | Cornes, van der Schrier, van den Besselaar e Jones 2018, JGR Atmos., doi 10.1029/2017JD028200 (E-OBS ensemble) | DOI ✅; volume não exibido |
| R13 | Hofstra, Haylock, New, Jones e Frei 2008, JGR 113:D21110 (comparação de interpolações; krigagem melhor) | ✅; DOI não exibido |
| R14 | Wilks, Statistical Methods in the Atmospheric Sciences, 4ª ed., Elsevier, 2019, ISBN 978-0-12-815823-4 | ✅ (o D37:214 cita a ed. 2011) |
| R15 | Hersbach 2000, Wea. Forecasting 15(5):559–570, doi 10.1175/1520-0434(2000)015<0559:DOTCRP>2.0.CO;2 (CRPS) | ✅ |
| R16 | Gneiting, Raftery, Westveld e Goldman 2005, MWR 133(5):1098–1118 (EMOS/NGR) | ✅; DOI não exibido |
| R17 | Gneiting e Raftery 2007, JASA (regras de escore próprias) | **não conferido** |
| R18 | Maraun 2013, J. Climate, "Bias correction, quantile mapping, and downscaling: revisiting the inflation issue" | **não conferido** (página bloqueada; DOI provável 10.1175/JCLI-D-12-00821.1 só pelo nome do PDF) |
| R19 | Hamill et al. 2022, MWR 150(1):59–79 (reanálise/reforecast GEFSv12) | ✅; DOI não exibido |
| R20 | Allen et al. 1998, FAO Irrigation and Drainage Paper 56, cap. 5–6 (Kc > 1; ETc 5–10% e até 15–20% acima da referência) | ✅ |
| R21 | de Ávila et al. 2023, Atmosphere 14(6):959, doi 10.3390/atmos14060959 (SALDAS-2; Noah-MP melhor em 21 torres) | ✅ |
| R22 | Niu et al. 2011, JGR 116:D12109 (Noah-MP) | ✅; DOI 10.1029/2010JD015139 só pelo nome do PDF |
| R23 | Liang, Lettenmaier, Wood e Burges 1994, JGR 99(D7):14415–14428, doi 10.1029/94JD00483 (VIC) | ✅ |

## 8. O que não consegui abrir ou conferir

- `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`: não aberto diretamente nesta frente.
- Mudança de `SAB_V2_DECISOES.md` em `origin/validacoes-2` (+5/−3): não lida; as linhas citadas são do HEAD 4cadc24.
- ECMWF open data: membros do ENS e licença não conferidos. Data de troca do GFS v16 → v17 não conferida.
- R11, R17, R18 não conferidos (ver seção 7).
- Nenhum número novo foi calculado; o desempenho de 2026 é o que o D23 gravou.

## 9. Conferência das fontes do repositório

| Fonte | Aberta | Observação |
|---|---|---|
| `registro/PADRAO_NOMES_SAB_V2.md:34–55, 62–74, 81–89, 123–144` | ✅ | |
| `registro/PERIODOS_FONTES_2026-12-07.md:1, 13–16` | ✅ | |
| `registro/SAB_VERSOES_V1_A_V2_2026-12-07.md:16–22, 249–259` | ✅ | |
| `registro/SAB_V2_DECISOES.md:72–86, 163–183` (HEAD) | ✅ | origin com +5/−3 não lida |
| `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:21–29, 96–155, 157–227` | ✅ | igual em HEAD e origin |
| `origin:pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md:18–49, 123` | ✅ | |
| `pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:32–123, 150–200` | ✅ | |
| `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:64–65, 100–105, 168–187, 214–216` | ✅ | |
| `origin:pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:314–322, 391–419, 427–452, 488` | ✅ | |
| `pesquisa/PROTOCOLO_D23_VALIDACAO_DIARIA_MENSAL.md:27–50`; `resultados_d23/BASES.md`, `RESULTADOS.md` | ✅ | |
| `pesquisa/resultados_d39_evaonline/EVAONLINE.md` | ✅ | |
| `pesquisa/PLANO_SAB_V2.md:114–118`; `pesquisa/PROTOCOLO.md:74–77` | ✅ | |
| `origin/main:pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md:14, 22–27, 38–45` | ✅ | |
| `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py` (linhas citadas) | ✅ | |
| `entrega/base_07/originais_somente_registro/O0_…historico.py`, `O2_…`, `O4_…` | ✅ | |
| `entrega/base_07/03_matriz_gfs_v2_1.py:2, 19, 90–99` | ✅ | |
| `pesquisa/cascata/sim.py:52–69, 240–300, 461`; `resultados_cascata/V18E_DECISAO.json` | ✅ | |
| `sab_pedido.py:202–219, 1020–1035, 1127` | ✅ | |
| Frentes A–F e `REVISOR_GRAVES.md` | ✅ | para não repetir; ids citados |
