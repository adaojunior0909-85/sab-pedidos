# Revisão das conferências que vão decidir o SAB_V2 (decisor-sab, Opus; só leitura; 11/12/2026)

Clone lido: sab-pedidos, ramo validacoes-2, commit 6aea905. Nenhum arquivo alterado, nada rodado na fila nem no Earth Engine.
Depois desta revisão, a outra conversa gravou 92d4c23, que corrige o item 4 (V1.9 diária) em boa parte.
Os números de linha citados (arquivo:linha) são do commit 6aea905; arquivos mudados depois podem ter deslocado as linhas.

Resumo: o ponto cego da V1.9 diária se confirma (23 dias GFS dentro da SAB_SIM/V19R). Há cinco pontos parecidos que podem
levar a aprovar o V2 errado: o D38 lê quadros velhos e fora do protocolo; o RESUMO está velho e incompleto; o P1 usou a
metade de conferência para escolher o F2w e o X7reg; a umidade volumétrica do solo é corrigida e conferida pelo mesmo SMAP; e as
automáticas do INMET são tratadas como independentes do BR-DWGD.

## 1. Conferência por conferência

### a) Escoamento
- **B1** (d37_aprovacao.py:536 treino, :542 teste): M2r mensal 2019–2025 × vazão ANA 2019–2025. ⚠️ anos novos, bacias do
  treino (d12_tabela.py:75-76); recuo do Parnaíba escolhido nesta amostra. Pula sem aviso meses com m0_total = 0 (esconde
  meses em que o modelo dá zero e o rio corre) e bacias com < 36 meses. Mudar: contar e mostrar o retirado; B3 principal.
- **B2** (:536-538): M2r 1961–1979 × CAMELS-BR. ⚠️ treino 1981–2018, mesmas bacias. Mesmos filtros.
- **B3** (:724-731): M2r em bacias novas × CAMELS, validação cruzada em 10 grupos. ✅ Pula meses m0 = 0 (:729).
- **B4** (:748-757): |viés| 2026 em 240 bacias, de `d33_bacias_2026.csv` (cache do D33). ⚠️ não se sabe com que M2.
  Bacia sem coordenada leva o bootstrap a ser por unidade (:282-284). Mudar: registrar commit e modelo do CSV.
- **M7reg** (m7reg_sim.py:25-26; d35_emenda7_local.py:147): grade × a própria tabela local do E7, só a direção.
  ❌ autocomparação; o M7reg (M2g, M2s, Nordeste no M0) nunca foi medido contra vazão. Etapas prontas reaproveitadas (:572).
  Mudar: teste próprio contra vazão antes de decidir se entra.

### b) Evapotranspiração real
- **T1, T2, T3** (d37_aprovacao.py:573, 714-790; d14_d22.py:30, :38): T2 × balanço P − Q. ❌ treinado para o mesmo P − Q que
  o valida, com a precipitação do SAB_V1; o V2 muda a precipitação. Pula anos com P − Q ≤ 0; alvo cortado em ±ln 2.
  Mudar: peso ao T4/T5a (já no D38 emenda 2), refazer o balanço com a precipitação do V2, contar anos retirados.
- **T4, T5a** (d37_resto.py:65-77, 123; d37_t5.py:256-267): × GLEAM 4.3a e MOD16. ⚠️ modelos; o GLEAM pode ter forçante
  parecida com a do ERA5-Land (literatura, não conferido). Mudar: escrever a ressalva.

### c) Precipitação
- **P1** (d37_aprovacao.py:937-958; d35_tratamentos.py:631-632): F2w + X7reg × automáticas INMET, metade de conferência
  (semente 20261204). ❌ para a seleção: F2w e X7reg escolhidos entre os que passam também nessa metade (`ok_ambas`); o
  X7reg foi ajustado em 2000–2012, período também medido. Estações com < 365 pares (150 em 2026) saem sem contagem.
  Mudar: estações nunca usadas, ou marcar "conferência já vista"; contar estações retiradas.
- **P2** (:1061-1073, :1095-1107; d21_fusao.py:89): × pluviômetros ANA. ❌ no histórico (BR-DWGD usa esses postos;
  ressalva já no protocolo). ⚠️ em 2026: o fator da V1.8 foi calibrado no D5 com postos ANA de 2026, e o protocolo não diz.
- **P2A** (:1073, :1075-1093): média de ≥ 3 postos ANA no pixel. ❌ usa todos os postos, também os da escolha do X7reg
  (1961–1990). Norte DJF com n = 0 some no D38. Mudar: só pixels da metade de conferência, ou "dentro da amostra".
- **Fusão F1/F2 (D24)** (d24_automaticas.py:158-188): ✅ fusão com ANA, verdade INMET. ⚠️ posto ANA a 0–1 km entra.
  Mudar: informar quantas estações têm posto a < 2 km.

### d) Umidade do solo
- **U1, U2** (d37_u.py:417-422 ajuste, :451-458 teste): U0b × SMAP L3, a mesma referência do ajuste. ❌ anos novos, mesma
  referência; todas as 7.841 células, inclusive as da escolha; a colocação tripla nas anomalias não testa o nível.
  Cache por mês e lote sem a versão do SAB (:158). Mudar: excluir células da escolha; referência de nível independente
  (umidade medida no chão); versão do asset no cache.
- **U2b** (:451-452): anos do ajuste; o código marca "só leitura", mas o D38 o lê como decisão. Mudar: tirar do D38.
- **U1, U2 antigos** (d37_aprovacao.py:588-608, 794-826): superados (B1, 10/12) mas ainda entram no D38 e no RESUMO.
- **U4, U3, E13** (d37_u.py:477-510; d37_e13.py:258, 305-307): × SMAP L4, GLDAS, TerraClimate, MODIS. ⚠️ modelos,
  declarado. Mês sem imagem sai em silêncio (permitido em D37:433). Mudar: contar meses retirados.

### e) Outras variáveis e previsão
- **M1** (d37_m1.py:1-5, :450): × automáticas INMET. ❌ 2000–2025 (BR-DWGD usa 610/608 automáticas,
  BRDWGD_COMO_FOI_FEITO:43-44), sem aviso; ✅ 2026. Cache sem versão. Mudar: ressalva como no O1; separar 2026.
- **O1** (d37_aprovacao.py:615-618; D37:39): × 626 convencionais. ⚠️ declarado. Nada a mudar.
- **D39 EVAonline** (d39_evaonline.py:3): cabeçalho diz "independente"; ❌ é falso (BR-DWGD usa as automáticas; EVAonline
  ajustado ao BR-DWGD). Mudar: corrigir a afirmação.
- **Previsão ACERTO** (acerto_previsao.py:10): GFS × ERA5 calibrado do próprio SAB. ❌ autocomparação declarada. Não usar
  para aprovar; o F1–F3 (fotografia_v2, contra estações) é o certo, falta ≥ 30 emissões.

### f) Estatística
- **Bootstrap** (d37_aprovacao.py:277-340): ✅ blocos de 2°, 2.000 sorteios, semente 20261206, p com +1. Se falta
  coordenada, o estrato inteiro vai a bootstrap por unidade (:282-284), IC mais estreito. Mudar: avisar no texto.
- **Holm** (:411): ✅ como a emenda 4 item 3. Estrato ausente/n = 0 sai da família (Holm mais frouxo); "sem dados"
  ignorado no `recomendar` (:441). Mudar: contar estratos sem dado (p = 1) e listar.
- **D29** (d29_incerteza.py:17, 24, 30, 46-75): ⚠️ "blocos" são unidades; gerador global; p sem +1 pode dar 0; caso sem
  arquivo sai do Holm sem aviso.

### g/h) Caminho de decisão e gravação
- **D38 leitura** (d38.py:131-142): ❌ entram U2b, U1/U2 antigos, T5b, B5; estações do ano viram grupos de decisão
  (D37 emenda 4 item 5, :207, diz "só leitura; veto vira aviso"). Linhas com n = 0 ou número vazio saem (:136) sem
  "sem dado". Mudar: lista fixa dos quadros que decidem; estações do ano só aviso.
- **RESUMO_SAB_V2** (d37_aprovacao.py:1121-1145, :1157): ❌ de 07/12 09:03; U1/U2 antigos; sem T4, T5, M1, S, B5, D1, E13;
  evapotranspiração real "pronta com aviso" com o T4 vetando no Brasil.
- **Fila** (fila.py:642, :702): ❌ análises do D37 sem `depois_de_ok` rodam sobre extração que falhou (já aconteceu: d37_s
  ok sem 2026, registro:132-133).
- **V1.9 diária, rodar** (v18_diario.py:199-203, 214, 219; gravar_v18.py:33-34): ❌ pula dia que já está na V19R e confere
  contra a mesma origem; 23 dias GFS (24/11 a 16/12). *Corrigido em boa parte em 92d4c23 (outra conversa).*
- **V1.9 diária, prova** (v18_diario.py:41, 149, 163, 165): ⚠️ só 2 dias ERA5 (10/11, 20/11). *92d4c23: a prova refaz sempre.*
- **Conferência da gravação** (conferir_gravacao_v18.py:4, 41, 72, 75): ⚠️ confere a integridade da cópia, não a correção.
  Mudar: chamar de "integridade da cópia".
- **V19R conferir** (v19r.py:477, 638, 1059, 1067, 1074, 1085, 1104): ⚠️ usa as duas metades; escoamento e SMAP saem
  em silêncio se der exceção; a guarda passa com qualquer número de redes. Mudar: só a metade de conferência; exigir as 3 redes.
- **Testes da cascata** (testes.py:376, 269-282): ✅ dias GFS fora; cache com versão.

## 2. Está certo
- B3, T3 e T4: validação cruzada por 10 grupos de bacias (fora da amostra de verdade). B2: treino 1981–2018, teste 1961–1979.
- Fusão no P2: vizinho do mesmo grupo de blocos de 1° fica de fora; no P1 a fusão usa a ANA e a verdade é o INMET.
- Bootstrap e Holm batem com a emenda 4 do D37. D38: p de Holm vazio vira 1,0; estrato "pequeno" não veta.
- Testes da cascata: só dias ERA5 e cache com a versão do asset.
- O1, E13, U4 e ACERTO declaram que não são independentes ou que são modelos.
- V19R: escolha por célula com metades por blocos de 2° (SHA-256). F1–F3 da previsão montado contra estações, ANA, SMAP, CAMELS.

## 3. Precisa mudar (do mais grave ao menos grave) e regra 5
Todos os resultados do D37 já foram vistos e o d38_quadro_final rodou em 11/12 03h17: nenhuma régua do D37/D38 pode mudar.
Possível: (i) o código cumprir o que já estava fixado; (ii) ressalvas e contagens; (iii) testes novos com emenda antes.
A decisão em vigor ("esperar tudo e decidir de uma vez") manda tudo para a rodada única; cada item pede "pode" e revisão.

1. D38 decide com quadros que não deviam. Regra 5: respeita (cumpre D37 emenda 4 item 5, o "só leitura" do U2b e o B1 de
   10/12). Conflito: D38 emenda 4 item 1 já tratou estações do ano como "tratar individualmente" → emenda de correção.
2. RESUMO velho e incompleto. Respeita; não esbarra.
3. P1 confere na metade da escolha. Nova conferência em estações nunca usadas respeita se fixada antes; a decisão do P1 já
   vista fica com ressalva. Mudar a metade só por emenda (D37 §2).
4. V1.9 diária (corrigido em boa parte em 92d4c23; falta revisar a conferência final contra recálculo independente).
5. Umidade do solo pelo mesmo SMAP L3. Excluir células muda resultado visto → só sensibilidade; teste novo de nível respeita.
6. Evapotranspiração real T1/T2/T3 no mesmo P − Q. Ressalva respeita; não esbarra (D38 emenda 2).
7. M7reg sem teste contra vazão. Teste novo respeita. Conflito: registro C diz que o m7reg_relatorio "decide se o M7reg entra".
8. Automáticas INMET como independentes do BR-DWGD (M1, d39_evaonline, D38 emenda 4 item 3). Fase 2 não rodou → emenda antes
   respeita. Conflito: altera a D38 emenda 4.
9. P2A com todos os postos; P2 2026 com postos do D5. Sensibilidade/ressalva respeita.
10. Casos que somem em silêncio. Contar e mostrar respeita; pôr estrato sem dado no Holm muda régua aplicada → só sensibilidade,
    salvo emenda antes da fase 2.
11. Menores (D29; LOCAL.md 1.000 × 2.000 sorteios; ACERTO). Textos; respeita.

## 4. O que não foi conferido
sab-motor (calibração do GFS); forçante do GLEAM (literatura); código do D6 e veredito E2/E3; scripts d12_d14_v4, d13_v4,
d23, d25, qc_precipitacao, d35_sab_v2, gleam_sonda, m2_pixels, d37_a0, d39_cota_ee; modelo do d33_bacias_2026.csv; LOGs e
fila_estado; se as telemétricas da ANA de 2026 entraram no D5.

## 5. Conferência das fontes (aberto na hora, arquivo:linha)
Gravação e prova da V1.9 diária
- ✅ rotinas/conferencia/fila.py:509-510: v19d_prova → v18_diario.py prova19, GRAVAR_SIM=V19R.
- ✅ rotinas/gravacao/v18_diario.py:41: DIAS_PROVA = 10/11 e 20/11.
- ✅ rotinas/gravacao/v18_diario.py:149: a prova19 compara com G.V18S.
- ✅ rotinas/gravacao/v18_diario.py:163 e :165: `prontos` e `if x['id'] not in prontos`.
- ✅ rotinas/gravacao/v18_diario.py:199 e :203: `if x['id'] in prontos or desc in ativos: continue`.
- ✅ rotinas/gravacao/v18_diario.py:214 e :219: copyAsset da V19R ao SAB_V1 e maior_dif contra a mesma V19R.
- ✅ rotinas/gravacao/gravar_v18.py:33-34: V18S = SAB_SIM/{GRAVAR_SIM}.
- ✅ pesquisa/resultados_cascata/dias.json: 350 dias, 23 provisoria_gfs, de 26_11_24 a 26_12_16.
- ✅ pesquisa/conferencias/conferir_gravacao_v18.py:4, :41, :72 e :75.

D37: estatística e testes
- ✅ pesquisa/sab_v2/d37_aprovacao.py:282-284: bootstrap por unidade se faltar coordenada.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:359-361: "pequeno" e "sem dados".
- ✅ pesquisa/sab_v2/d37_aprovacao.py:411: família de Holm.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:441-442: `recomendar`.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:536 e :542: treino do B1 e filtro m0_total > 0.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:573: treino do T1.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:595-596: U1.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:642: "Bootstrap das unidades, 1.000".
- ✅ pesquisa/sab_v2/d37_aprovacao.py:729: B3 com m0_total > 0.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:943 e :948: P1 com a metade da semente 20261204 e o X7reg em 2000–2012.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:1073 e :1075: X7reg do P2 até 1990 e P2A com todos os postos.
- ✅ pesquisa/sab_v2/d37_aprovacao.py:1121-1145 e :1157: CELULAS e leitura dos CSVs.
- ✅ pesquisa/escoamento/d14_d22.py:30 e :38: et_bal = chuva − q; P − Q > 0.
- ✅ pesquisa/escoamento/d12_tabela.py:75-76: alvo em todas as bacias com vazão.
- ✅ pesquisa/sab_v2/d37_u.py:158 (cache por mês e lote), :417-422 (ajuste) e :451-452 (U2b).

D38
- ✅ pesquisa/sab_v2/d38.py:131, :136, :139 e :142.
- ✅ pesquisa/resultados_d37/: U_quadro.csv com U1, U2 e U2b; LOCAL_quadro.csv com B1, B2, T1 e U1; HIST_quadro.csv com B3,
  B4, T2, T3 e U2; T5_quadro.csv com T5b; B5_quadro.csv.
- ✅ pesquisa/resultados_d38/NAO_INFERIORIDADE.md:17, :21, :22-24, :83, :84 e :85.
- ✅ pesquisa/resultados_d37/RESUMO_SAB_V2.md: linha 1 (07/12/2026 09:03), :12-14 e :42-43.

Escolha e montagem das correções
- ✅ pesquisa/sab_v2/d35_tratamentos.py:631-632: `ok_ambas` usa a conferência na escolha.
- ✅ pesquisa/sab_v2/d35_emenda7_local.py:147: "a grade só confere a física e a direção".
- ✅ pesquisa/sab_v2/m7reg_sim.py:25-26: o relatório confere com a tabela do E7.
- ✅ pesquisa/chuva/d24_automaticas.py:158-188: fusão no ponto, raio de 50 km.
- ✅ pesquisa/chuva/d21_fusao.py:89: vizinho do mesmo grupo fica de fora.

V19R, cascata, D29, D39, M1 e previsão
- ✅ pesquisa/cascata/v19r.py:477 (guarda), :638 (metades), :1059 (L1 com todas as estações), :1067, :1074, :1085 e :1104.
- ✅ pesquisa/cascata/testes.py:376 (só dias ERA5) e :269-282 (versão do asset no cache).
- ✅ pesquisa/d29_incerteza.py:17, :24, :30 e :46-75.
- ✅ pesquisa/sab_v2/d39_evaonline.py:3: diz "independente".
- ✅ pesquisa/sab_v2/d37_m1.py:450: base BR-DWGD em 2000–2025, sem ressalva de independência.
- ✅ rotinas/previsao/acerto_previsao.py:10: a referência é o ERA5 calibrado do próprio SAB.
- ✅ rotinas/conferencia/fila.py:642 e :702: `depois_de` sem `depois_de_ok`.

Protocolos e registro
- ✅ registro/SAB_V2_DECISOES.md:119: DECISÃO EM VIGOR.
- ✅ registro/SAB_V2_DECISOES.md:132-133: o d37_s saiu ok sem 2026.
- ✅ registro/SAB_V2_DECISOES.md:162: B1, reavaliar com o U_quadro novo.
- ✅ registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md:43-44: 610 e 608 automáticas do INMET no BR-DWGD.
- ✅ pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:39 e :41, :207, :433.
- ✅ pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:50, :250 e :259.
- ✅ pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md:60: o INMET entra no BR-DWGD de 2025.

Não conferido
- ❌ GLEAM com forçante parecida com a do ERA5: literatura, não está no repositório.
- ❌ Calibração do GFS no sab-motor: não clonado.
