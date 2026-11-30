# Registro geral do SAB: do início do código às últimas atualizações

**SAB: Banco de Dados Agrometeorológicos Diários do Brasil (1961–2026)**. Projeto Earth Engine `clima-492922`.
Este registro junta, num lugar só, o que foi feito, por quê, como foi conferido e onde está o detalhe. A parte de
cima é escrita à mão a cada etapa; o apêndice do fim (situação das rotinas, resultados das validações e a lista de
todas as mudanças do repositório) é refeito sozinho pela fila da conferência (`registro/gerar_registro.py`).

## 1. O que é o SAB, em uma página

- **16 variáveis diárias** em grade de 0,1° (~11 km) sobre o Brasil: chuva, Tmax, Tmin, umidade relativa, VPD, ETo
  (Penman-Monteith FAO-56), radiação solar, vento a 2 m, ET real, transpiração, temperatura do solo e da folha, umidade
  do solo (0–5 e 0–100 cm), escoamento superficial e subsuperficial. A leitura acrescenta amplitude térmica, déficit
  e chuva efetiva.
- **Três períodos, três fontes:**
  - **1961–2025, histórico (definitivo e travado):** as 8 variáveis do núcleo vêm do **BR-DWGD** (Xavier et al.;
    estações interpoladas); as outras 8 vêm do **ERA5-Land**, com correção de leitura do solo e do escoamento pelo SMAP.
    Gravado pela V1.0 do motor entre 24/08 e 26/09/2026; nunca é regravado (`PROTEGER_HISTORICO`).
  - **2026, provisório:** ERA5-Land **calibrado** para parecer o BR-DWGD (correção na média por pixel e mês;
    umidade relativa por mapeamento de quantis; teto da chuva; radiação limitada ao céu claro). Motor V1.7 desde 25/11.
  - **Previsão, 16 dias:** GFS (NOAA, rodada 00Z), calibrado pela matriz `SICSB_MATRIZ_GFS_V2`.
- **Máscara de qualidade** (`SAB_MASCARA_QUALIDADE`): A (BR-DWGD puro), B (pixel do litoral/água onde o valor
  gravado não vinha do BR-DWGD; corrigido na leitura), C_interior, C_borda (não entregue).
- **Como o usuário recebe:** o painel (app do Earth Engine, link na hora) ou o e-mail (formulário → planilha + Apps
  Script → GitHub `sab-pedidos` → `sab_pedido.py` → CSV/xlsx no Drive). Os dois caminhos fazem a mesma conta; a **K16**
  prova isso a cada mudança.
- **Gravação diária:** GitHub `sab-motor` (`rodar_motor.py` confere o SHA-256 do motor e as travas antes de rodar).

## 2. Linha do tempo

| Quando (2026) | O que aconteceu | Onde está o detalhe |
|---|---|---|
| até ago | Códigos originais: motor V1.0 (histórico), V1.1 e V1.3; climatologia `SICSB_1986_2025` (O2); solo `SICSB_SOLO_2015_2025` (O4); matriz GFS V1 (O3); normais/Baselines (O5); RONI calibrado (O6) | entrega, pasta `08_Scripts_originais_somente_registro` |
| 24/08–26/09 | Histórico 1961–2025 gravado pela V1.0 (23.741 dias) | `00_LEIA_PRIMEIRO.md`, seção 2b |
| 20/10 | **Pacote v4**: máscara de qualidade (01), RONI oficial do CPC (02), matriz GFS V2.1 (03/04), motor V1.5 (05), painel 2026.10.4 (06), normais (07), auditoria completa (08). Revisões independentes A e B; **v4.1** (escala de variância na Tmax/Tmin do GFS, K7/K8); **K9A** (UR e radiação do GFS pela variância) | `CHANGELOG_01_08`, `_02_07`, `_03_04`, `_05`, `_06`, `_V41`, `_REVISAO_AB`, `_REVISAO_FINAL`, `_REVISAO_K9A`; `00_ROTEIRO_FINAL.md` |
| 20–22/10 | Auditorias **K1 a K11** (máscara, CHIRPS, normais, GFS, razão dos desvios nos prazos longos) | `00_ROTEIRO_FINAL.md`, parte A.3 |
| fim de out | **K12 a K15**: link único, limites do link na hora (~100 mil linhas), números com ponto decimal, grampo termodinâmico (K14) | `CHANGELOG_06.md` |
| 01/11 | Atualização do pacote v41 | `00_ATUALIZACAO_2026_11_01.md` |
| 03/11 | **K17** (validação final dos dados: histórico = V1.0 recalculada; 2026 = V1.5; chuva × CHIRPS r = 0,91 histórico, 0,88 em 2026), **K18** (revisão do ERA5-Land desde jul/2017; pixels B com chuva 4,8 mm/dia diferente do BR-DWGD), **K19/K19b** (controle físico de 1,67 bilhão de pixel-dias; homogeneidade; **2026: chuva × CHIRPS fora do padrão em MS, PI e GO**) | `00_LEIA_PRIMEIRO.md`, seção 9 |
| 04/11 | **Etapa 1, correção na leitura**: pixels B com o núcleo do BR-DWGD; ET real ≤ ETo; radiação dos C ≤ céu claro. Painel 2026.11.1 e `sab_pedido.py` 2026.11.03; **K20** e **K16 v4** | seção 10 do `00_LEIA` |
| 08–09/11 | **Etapa 2, motor V1.6** (UR por quantis, radiação ≤ céu claro, teto da chuva), aprovado na **K21 v4** (treino 1986–2015, teste 2016–2025, regra fixada antes); no ar em 09/11. **K23 v2** e **K24 v1** | `CHANGELOG_05.md` |
| 15/11 | GitHub `sab-pedidos` PR #1 (manutenção de versões); Apps Script `Codigo.gs` 2026.11.15 (Versão 7, teto de 30 pedidos/dia); começa a **K26** (varredura total, rodadas 2, 3, 4) | `automacao_email/CHANGELOG_EMAIL.md` |
| 16–18/11 | K26 rodadas 5 (1961–1970), 7 (1981–1990, v1.8) e 8 (1991–2000). **Pedido de uma variável só saía vazio**: corrigido (`sab_pedido.py` 2026.11.18, PRs #2 a #6); aviso do escoamento no dicionário (2026.11.19 / painel 2026.11.4); **K16 v6** aprovada; pesquisa da **previsão estendida** (temperatura com acerto até 90 dias; chuva não) e **piloto** de Tmin/Tmax (dias 3 e 17) | `00_LEIA`, atualização de 18/11; `pesquisa/resultados/RESULTADOS.md` |
| 22/11 | **K26 fechada (1961–2026)**: 1,7 bilhão de pixel-dias; 11 de 20 testes físicos sem nenhuma violação; escoamento > chuva em 14% dos pixel-dias (modelo × observação). **Radiação impossível vazia na leitura** (Rs < 3% do topo da atmosfera → Rs, ETo e déficit vazios): `sab_pedido.py` 2026.11.22 (PR #7) e painel 2026.11.5; **K16 v7.1** aprovada | `K26_FINAL_1961_2026/K26_RESULTADO_FINAL.md` |
| 24/11 | Causa do Rs = 0 no litoral (ERA5-Land com 0 no mar em 04–20/03 e 23/09–08/10/2026); **motor V1.7** (Rs 0 vira vazio; PR #3 do `sab-motor`); **rotinas automáticas** (PR #8: saúde do banco, RONI, K26 mensal, piloto, painel `rotinas/PAINEL.md`); RONI de novembro (ASO = +2,0 °C); **K22 v2** e **K24 v1** registradas | `00_LEIA`, seções de 24/11 |
| 24–25/11 | **Validações extras e conferência final automática** (PRs #9 e #10): acerto da previsão GFS por prazo (rotina diária); 2026 × CHIRPS e MODIS; solo, folha e ET real × SMAP e MODIS; escoamento × vazão dos rios (CAMELS-BR); teste das 16 variáveis (método de 2026 em 2021–2025; 2026 × GLDAS-2.1); histórico por década × TerraClimate e CHIRPS; tudo também por mês do ano. A fila `rotinas/conferencia/fila.py` roda sozinha e refaz a K26 de 1961 até a previsão | `rotinas/conferencia/CONFERENCIA_FINAL.md` e a seção 4 abaixo |
| 25/11, manhã | **Parte A pronta:** o método de 2026 subestima a chuva em todos os anos de 2021–2025 (Brasil −9,6%; Nordeste e Centro-Oeste −12%; na seca do Norte e do Centro-Oeste até −35% a −47%) e superestima ETo (+3,5%) e radiação; piora em 2023–2024 (viés não estacionário). **Parte B pronta (06h47):** 2026 × GLDAS-2.1 confirma a chuva baixa no Nordeste e no Centro-Oeste (fora da régua 2022–2024). **Protocolo da correção** dos dias ERA5 (C0 a C3, teste fora da amostra com origem móvel, regra de 4 condições; 2026 × CHIRPS só relatado) **aprovado e congelado antes de rodar**: `pesquisa/PROTOCOLO_CORRECAO_ERA5_2026.md`. Pasta de entrega remontável só pelo repositório (`entrega/`) | `registro/CONTINUAR_AQUI.md` |
| 25/11, tarde | **Protocolo da correção aprovado**, com a **emenda 1** (extremos em todos os pixels entregues e p99 em 1.500 pixels), congelado antes de rodar; **teste da correção disparado** (fila do branch de trabalho; a receita confere com o `SICSB_1986_2025` a 1,55%). **Motor V1.7** na 1ª rodada da noite (regravando 2026; histórico travado). "Saúde do banco" renomeada para **"Conferência da gravação"** (PR #11). Achado: os agendamentos do `sab-pedidos` não dispararam (o do motor dispara com 7–10 h de atraso) | `registro/CONTINUAR_AQUI.md` |
| 25/11, noite | **Fase 1 pronta**: chuva dos dias ERA5 → C3 (passa nas 4 condições); radiação/ETo ficam. **V1.8** (C3 na gravação) montada no `sab-motor` (PR #4) e aprovada pelo responsável ("Junte e aprove o V1.8"), com merge combinado para depois da prévia de 26/11. **Protocolo da fase 2** (correção de todas as variáveis; analisar antes, gravar só com autorização) congelado (9a12309) e **emenda 1** (várias referências: TerraClimate, CHIRPS, PERSIANN-CDR, IMERG, GLDAS-2.0/2.1, ERA5-Land, MOD16; confirmação em ≥ 2 independentes). M1-C3R e leva 2 (R2, T1) **não passaram**. `sab-pedidos` tornado público (minutos do GitHub) | `pesquisa/PROTOCOLO_CORRECAO_FASE2.md`, `pesquisa/resultados_fase2/` |
| 26/11 | **Merge da V1.8 suspenso** (07h15): a chuva do banco sobe de repente em **2020** contra GLDAS-2.1, IMERG, PERSIANN-CDR, TerraClimate e (no Norte/Nordeste) CHIRPS, e fica +10 a +18% até 2024; as razões da V1.8 saem justamente de 2021–2025. **Investigação do BR-DWGD**: leitura dos artigos (Xavier 2016 e 2022), do site oficial e do relatório da **v_3.2.4** (1961–2025; 15.116 pluviômetros; rede de ~5.700 em 2020–2024, densa; **fim de 2025 ralo**); IMERG, PERSIANN e GLDAS-2.1 dependem do GPCC (contam como uma família). Suspeito principal: composição da rede do BR-DWGD (não provado). `investigar_brdwgd.py` na fila (BR bruto × CHIRPS × ERA5-Land, ano a ano) | `pesquisa/resultados_brdwgd/ANALISE_DOS_ARTIGOS.md` |
| 29/11 | **Análise decisiva fechada para a chuva 2020–2025** (D1 = CLIMA: os pluviômetros estáveis da ANA confirmam o BR-DWGD; D3: a rede não explica). **Verdade de chão para 2026:** D5 (todos os pluviômetros da ANA em operação × V1.7 e V1.8) e D6 (estações automáticas do INMET 2025–2026 × todas as variáveis medidas) congelados antes dos dados. INMET recusa acesso de fora do Brasil (não se contorna): o responsável baixou os ZIPs de 2025 e 2026 e pôs no Drive. CEMADEN: CAPTCHA no download público; API pede cadastro. Pacote de entrega novo (29/11). | `registro/CONTINUAR_AQUI.md`; `pesquisa/PROTOCOLO_D5_PLUVIOMETROS_2026.md`; `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md` |

## 3. Regras que valem sempre

1. **Audite antes de mudar e simule antes de gravar** (01a antes do 01b, 05a antes do 05b). A K16 vem antes de abrir
   ao público qualquer mudança de cálculo.
2. **O histórico 1961–2025 do `SAB_V1` nunca é regravado** (os dias novos de 2026 e a previsão seguem no V1 até a troca). **[30/11/2026, autorizado pelo responsável]** as correções aprovadas vão para um **`SAB_V2`** montado em paralelo, auditado antes de valer, em **todas as variáveis** (`pesquisa/PLANO_SAB_V2.md`). Até a troca, correção urgente entra na leitura (painel e e-mail).
3. **Regra de decisão fixada ANTES de rodar** em toda pesquisa que pode mudar o banco (K21, escoamento, solo/folha,
   método de 2026, histórico por década): o resultado não muda a regra.
4. **Toda mudança no cálculo do painel exige a mesma mudança no `sab_pedido.py` e uma K16 nova.**
5. **Uma conversa por vez** mexendo no repositório; cada uma deixa o `registro/CONTINUAR_AQUI.md` em dia ao terminar.
6. Credenciais só nos segredos do GitHub e nas propriedades do Apps Script; nunca em arquivo, print ou conversa.

## 4. Validações contra referências de fora (o que cada uma mediu)

| Variável | Referência independente | Período | Resultado |
|---|---|---|---|
| Chuva | CHIRPS | histórico e 2026 (K17) | r = 0,91 (viés +0,2%) no histórico; 0,88 (−0,4%) em 2026 até out |
| Chuva | CHIRPS por região | jan–set/2026 × 2024 (régua) | 2024: todas as regiões a ±7%. **2026: Centro-Oeste −21%, Nordeste −16%** (Norte −1%, Sudeste −3%, Sul +4%); desenho espacial 0,83 (régua 0,86). Confirma o sinal da K19 (MS, PI, GO). Teste decisivo: método de 2026 em 2021–2025 e 2026 × GLDAS |
| Tmax (anomalia) | MODIS LST (Terra) | set–out/2026 × 2024 | desenho do calor 0,61–0,70 em 2026 (régua 0,33–0,38); nível do MODIS não serve (deriva da órbita do Terra) |
| Umidade do solo 0–5 cm | SMAP L3 | 2016–2021 | anomalias r = 0,89 (mediana das regiões); Norte 0,42 → mantém |
| Temperatura da folha | MODIS LST de dia (Aqua) | 2016–2021 | r = 0,80 → mantém (nível ~7 °C abaixo: horário diferente) |
| Temperatura do solo | MODIS LST de noite (Aqua) | 2016–2021 | r = 0,80 → mantém |
| ET real | MODIS MOD16 | 2016–2021 | r = 0,47 (Norte 0,06) → **mantém como índice, com aviso** |
| Escoamento total | vazão observada de 512 bacias (CAMELS-BR, ANA) | 1981–2018 | KGE mediano 0,31, viés −35% (o SAB fica abaixo do rio); nenhum dos 3 métodos alternativos passou nas 4 condições → **o atual fica, com aviso por região** |
| As 16 (parte A) | o próprio método de 2026 (rota ERA5 do motor V1.7) aplicado a 2021–2025 × o banco (BR-DWGD no núcleo) | 2021–2025 | **o método SUBESTIMA a chuva em todos os anos e regiões: Brasil −9,6% (pior ano −13%), Nordeste −12%, Centro-Oeste −12% (pior ano −16%), Norte −9%, Sul −8%, Sudeste −7%**. ETo +3,5%, radiação +0,6 MJ/m²/dia, ET real +3%, UR −0,9 p.p., Tmax +0,2 °C; Tmin, vento e as variáveis do ERA5 sem desvio relevante. Explica a maior parte da chuva baixa de 2026 × CHIRPS (Centro-Oeste −21%, Nordeste −16%); o que sobra em 2026 está perto do pior ano. Hipótese: viés não estacionário (a calibração é a média de 1986–2025; nos anos recentes o ERA5-Land fica mais seco que o BR-DWGD). **Proposta: correção da chuva (e da radiação/ETo) dos dias ERA5, com protocolo fixado antes, simulação 05a e K16; o banco não muda antes disso** |
| As 16 (parte B) | GLDAS-2.1 (NASA) com régua 2022–2024 | 2026 (meses 1–10) | **pronta (25/11, 06h47).** Chuva de 2026 FORA da régua no **Nordeste** (SAB − GLDAS = −10,8%; régua +11,6 a +18,6) e no **Centro-Oeste** (−7,3%; régua +3,9 a +14,2): a terceira fonte independente (depois da Parte A e do CHIRPS) que aponta o método de 2026, não o clima. Radiação do Nordeste acima da régua (+0,2 contra −2,4 a −1,2 MJ), coerente com a Parte A. Tmax, Tmin, UR, VPD, ETo, ET real e umidade do solo dentro da régua em quase tudo. Fora da régua também: escoamento superficial (Norte, Sudeste, Sul, Brasil, acima) e subsuperficial (Norte, Sul), temperatura do solo e da folha (Norte e Centro-Oeste, abaixo), a investigar depois (variáveis do ERA5-Land; no histórico entram com a correção de leitura dos dias V1.0). `pesquisa/resultados_metodo_2026/RESULTADOS_B.md` (na `main`) |
| Chuva, radiação e ETo (correção dos dias ERA5) | o BR-DWGD, fora da amostra (cada ano calibrado só com os anteriores; 120 meses × 5 regiões; extremos em todos os pixels entregues e p99 em 1.500 pixels) | 2016–2025 | **CHUVA: o C3 passa nas 4 condições** (C0 × razão BR-DWGD/C0 da região e do mês nos 5 anos anteriores, limitada a [0,8; 1,5]): mediana do |viés anual| 8,4% → 4,3% (−4,1 p.p.); o Brasil melhora em 9 de 10 anos (2024: −13,6% → −6,2%); r_anomalias sem queda; dias de chuva, Rx1day e p99 dentro dos limites (p99 16,8% → 13,8%). C1 e C2 reprovam só na condição 1 (−2,1 e −1,8 p.p.). **RADIAÇÃO/ETo: nenhum passa** (o C3 reduz a radiação no Brasil +0,45 → +0,25 MJ, mas a ETo só cai 0,8 p.p. (precisava 1) e piora 1,1 p.p. no Sul): o C0 fica. 2026 × CHIRPS (só relato): o C3 aproxima o Nordeste (−15,6% → −4,1%; régua +6,6%) e o Centro-Oeste (−21,3% → −10,0%; régua −1,4%) e passa do ponto no Sul (+4,1% → +15,5%; régua +3,8%). `pesquisa/resultados_correcao_era5/RESULTADOS.md` |
| 10 variáveis | TerraClimate (e chuva × CHIRPS) por década, 5 regiões + 27 estados | 1961–2025 | **pronto**: chuva com degrau em **2021–2025 em todas as regiões** × TerraClimate (Brasil +11,2%; até 2020, ±3%); × CHIRPS sem degrau na média da década (o CHIRPS também usa estações), mas +7 a +10% no Norte/Nordeste ano a ano. `pesquisa/resultados_historico/RESULTADOS.md` |
| Todas (várias referências) | TerraClimate, CHIRPS, PERSIANN-CDR, IMERG, GLDAS-2.0/2.1, ERA5-Land, MOD16 (emenda 1 da fase 2) | 1961–2025 | parcial (ERA5-Land e GLDAS-2.0 ainda na fila). **Confirmados** (≥ 2 independentes): chuva Brasil 2021–2025; UR Nordeste 1961–70; ETo Norte 2001–10; ET real Sudeste 2001–10. `pesquisa/resultados_multifonte/RESULTADOS.md` |
| Fase 2 (correção de todas) | BR-DWGD fora da amostra | 2016–2025 | M1-C3R ❌; M2-R2 ❌ (ETo +0,82 p.p., precisava 1); M3-T1 ❌; leva 1 (C3G, C3RG, R1, T2) na fila. `pesquisa/resultados_fase2/` |
| Análise decisiva (fase 4) | 1.279 pluviômetros estáveis da ANA (2010–2024) como verdade de chão | 2010–2024 | **CLIMA**: o BR-DWGD acompanha os postos (−0,6%); todas as referências ficam 7–11% abaixo deles desde 2020 → manter a chuva do BR-DWGD; V1.8 na direção certa. `pesquisa/resultados_decisiva/DECISAO_FINAL.md` |
| Auditoria profunda (fase 3) | famílias F1–F8 (GPCC, CRU, CHIRPS, NASA POWER, ERA5-Land, GLDAS, GRACE/SMAP, rios) | 1961 → previsão | protocolo congelado (`pesquisa/PROTOCOLO_AUDITORIA_PROFUNDA.md`); A1/A2: **chuva com degrau persistente desde 2020 que o El Niño/La Niña não explica** (Brasil, N, NE, CO); A7: a previsão (matriz GFS 2021–2025) e a V1.8 herdam o degrau; A3, POWER e A4 na fila. `pesquisa/resultados_auditoria/` |
| BR-DWGD bruto | CHIRPS diário, ERA5-Land bruto; artigos e site do autor | 1961–2025 | na fila; leitura dos documentos pronta: `pesquisa/resultados_brdwgd/ANALISE_DOS_ARTIGOS.md` |
| Todas as referências | a mesma referência na grade do SAB × na resolução nativa (sensibilidade ao tamanho do pixel) | todos os meses usados | na fila (resultado no apêndice) |
| Previsão GFS 1–15 dias | ERA5 do dia, com a persistência como base | diária desde 24/11 | primeira medida por prazo depois de ~1 semana de fotografias |

## 5. Onde está cada coisa

- **Código em uso e versões:** `00_LEIA_PRIMEIRO.md` da entrega (seção 2) e os cabeçalhos de cada arquivo (cada mudança
  marcada com a versão e a data).
- **Changelogs:** `07_Base_de_desenvolvimento_e_testes/CHANGELOG_*.md` e `automacao_email/CHANGELOG_EMAIL.md`.
- **Resultados das auditorias K:** `07_…/validacoes/resultados/` (um diretório por execução).
- **Rotinas automáticas:** `rotinas/PAINEL.md` (situação de cada uma) e `rotinas/resultados/`.
- **Replicação e auditoria das validações:** `pesquisa/METODOS_REPLICACAO.md` (fontes, agregação, unidades, fórmulas,
  regras) + `pesquisa/METRICAS_COMPLETAS.csv.gz` (todas as métricas, região × período × mês) +
  `pesquisa/DADOS_PAREADOS.csv.gz` (os valores mensais de que saíram).
- **Para continuar o trabalho numa conversa nova:** `registro/CONTINUAR_AQUI.md`.
- **Pesquisas e validações novas:** `pesquisa/` (protocolos `PROTOCOLO*.md`, códigos e `resultados_*`).
- **Conferência final:** `rotinas/conferencia/CONFERENCIA_FINAL.md` (e os LOG em `rotinas/conferencia/logs/`).
- **Motor:** GitHub `sab-motor` (`05a`/`05b` de cada versão, `SHA256_MOTOR.txt`, `rodar_motor.py`).

## 6. Ressalvas para a tese (o que os dados não fazem)

- O ERA5-Land do Earth Engine foi revisto desde jul/2017 (variáveis acumuladas; diferença desprezível, não corrigida).
- O início da série (1961 a ~1975) se afasta do ERA5 em UR, Tmin e chuva (rede de estações da época).
- O escoamento é do modelo, não da observação: não bate dia a dia com a chuva e fica abaixo da vazão dos rios.
- ET real ≤ ETo é escolha do modelo; ET real é índice (concorda pouco com o MOD16 no Norte).
- 2026 é provisório até o BR-DWGD cobrir 2026; a chuva de 2026 está sob investigação no Centro-Oeste e no Nordeste.
- O vento do BR-DWGD vem de poucas estações.
- **A chuva do BR-DWGD de 2020 em diante** fica 10–18% acima da relação das décadas anteriores com TerraClimate,
  GLDAS-2.1, IMERG e PERSIANN (no Norte e Nordeste também com o CHIRPS); causa sob investigação (composição da rede
  na v_3.2.4). O **fim de 2025** tem poucos pluviômetros (dados ainda não liberados pelos órgãos).

---

# Apêndice automático (refeito em 29/11/2026 19:48, Brasília)

## A. Situação das rotinas automáticas (de `rotinas/PAINEL.md`)

| Rotina | Quando roda | Última execução | Situação | Resumo |
|---|---|---|---|---|
| Conferência da gravação (o motor gravou?) | toda segunda-feira, 14h29 | 24/11/2026 20:27 | ✅ | 343 dias de 2026 (319 ERA5 até 2026-11-15, 24 GFS até 2026-12-09); dia 2026-11-24 gravado há 11 h; versões {'V1.6': 343}; histórico intocado |
| RONI do mês (02_auditoria_roni_cpc.py) | todo dia 11, 10h23 | 24/11/2026 21:14 | ✅ | asset RONI_CPC_v6 regravado e conferido (921 estações) |
| K26, rodada 1 (2026 inteiro, só leitura) | todo dia 15, 15h41 | 26/11/2026 20:02 | 👀 | 345 dias de 2026 (até 2026-12-11); itens: A1 OK, B ATENCAO, C FALHA, G FALHA, H OK |
| Acerto da previsão GFS (1 a 15 dias) | todo dia, 16h13 | 28/11/2026 21:34 | ✅ | fotografia de 2026-11-28: 23 dias GFS (2026-11-21 a 2026-12-13) e a persistência (2026-11-20) |
| Conferência final (validações, escoamento e K26 de 1961 até a previsão) | de 2 em 2 horas, 10h17 a 20h17, até a fila acabar (depois desliga sozinha) | 25/11/2026 04:02 | ⏳ | 0 de 1 tarefas prontas |
| Piloto da previsão estendida (Tmin e Tmax) | dias 3 e 17, 08h17 | 24/11/2026 20:19 | ✅ | 1 emissão(ões); a última em 2026-11-16 |

## B. Resultado de cada validação

Cada bloco é a cópia do arquivo de resultado no momento em que este registro foi refeito.

### D6C: estações convencionais do INMET 2025–2026

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D6C.md`

#### D6C. Estações convencionais do INMET (2025–2026) × o banco, em todas as variáveis medidas

Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Por estação: δ = (grade − estação) em 2026 menos a mesma diferença em 2025, nos mesmos meses (temperaturas, UR, VPD); nas demais, (grade ÷ estação − 1) em 2026 menos em 2025, em pontos percentuais. Δ = mediana das estações; IC 95% por reamostragem. **OK** = |Δ| ≤ tolerância; **viés** = |Δ| > tolerância com IC de um lado só. 2025 = BR-DWGD (régua); 2026 = V1.7 gravada.

Teste sintético (antes dos dados reais): +1 °C → viés em 2026 (ajuste indicado); sem viés → OK. **PASSOU**

Conta em dobro: 276 pares estação × variável refeitos; maior diferença 5.7e-14. **OK**

##### Resultado (Δ de 2026; mediana [IC 95%])

| Variável | Tolerância | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|---|
| Tmax (°C) | 0.5 | -0.3 [-0.5; +0.4] (8) **inconclusivo (< 15 estações)** | +0.1 [-0.1; +0.5] (12) **inconclusivo (< 15 estações)** | -0.4 [-0.6; -0.1] (7) **inconclusivo (< 15 estações)** | -0.3 [-0.7; +0.2] (9) **inconclusivo (< 15 estações)** | +0.2 (1) **inconclusivo (< 15 estações)** | -0.1 [-0.3; +0.1] (37) **OK** |
| Tmin (°C) | 0.5 | -0.1 [-0.4; +0.2] (9) **inconclusivo (< 15 estações)** | -0.2 [-0.3; +0.1] (19) **OK** | -0.7 [-1.0; -0.0] (7) **inconclusivo (< 15 estações)** | -0.4 [-0.6; -0.3] (14) **inconclusivo (< 15 estações)** | +0.2 (2) **inconclusivo (< 15 estações)** | -0.3 [-0.4; -0.1] (51) **OK** |
| Umidade relativa (p.p.) | 3.0 | -0.5 [-1.6; +1.0] (8) **inconclusivo (< 15 estações)** | -1.5 [-6.4; +0.8] (11) **inconclusivo (< 15 estações)** | -0.6 [-1.7; +0.3] (6) **inconclusivo (< 15 estações)** | -0.4 [-2.7; +0.5] (8) **inconclusivo (< 15 estações)** | -3.5 (1) **inconclusivo (< 15 estações)** | -0.7 [-1.5; -0.2] (34) **OK** |
| VPD (kPa) | 0.1 | +0.02 [-0.02; +0.04] (5) **inconclusivo (< 15 estações)** | +0.10 [-0.00; +0.27] (8) **inconclusivo (< 15 estações)** | -0.00 [-0.06; +0.01] (6) **inconclusivo (< 15 estações)** | -0.01 [-0.06; +0.10] (6) **inconclusivo (< 15 estações)** | +0.08 (1) **inconclusivo (< 15 estações)** | +0.01 [-0.01; +0.05] (26) **inconclusivo (< 30 estações)** |
| Radiação (%) | 5.0 | +5.1 [+2.7; +6.3] (7) **inconclusivo (< 15 estações)** | +1.8 [-0.2; +3.5] (12) **inconclusivo (< 15 estações)** | -1.5 (4) **inconclusivo (< 15 estações)** | -1.2 [-4.4; +4.9] (9) **inconclusivo (< 15 estações)** | +2.2 (2) **inconclusivo (< 15 estações)** | +1.3 [-0.5; +2.9] (34) **OK** |
| Vento a 2 m (%) | 10.0 | +11.7 [+0.5; +68.6] (13) **inconclusivo (< 15 estações)** | +17.0 [+7.1; +29.1] (17) **viés em 2026 (ajuste indicado)** | +19.9 [-4.8; +99.8] (6) **inconclusivo (< 15 estações)** | +8.3 [-3.6; +60.7] (10) **inconclusivo (< 15 estações)** | -2.4 (1) **inconclusivo (< 15 estações)** | +13.0 [+7.1; +22.7] (47) **viés em 2026 (ajuste indicado)** |
| ETo (%) | 5.0 | +1.0 [-0.6; +8.5] (5) **inconclusivo (< 15 estações)** | +6.7 (4) **inconclusivo (< 15 estações)** | -3.2 (3) **inconclusivo (< 15 estações)** | -4.4 (4) **inconclusivo (< 15 estações)** | - (0) **inconclusivo (< 15 estações)** | +1.0 [-3.2; +5.7] (16) **inconclusivo (< 30 estações)** |
| Chuva (%) | 5.0 | -6.8 [-10.4; +0.2] (5) **inconclusivo (< 15 estações)** | +3.9 [-13.4; +39.7] (7) **inconclusivo (< 15 estações)** | -11.3 [-20.2; +18.5] (7) **inconclusivo (< 15 estações)** | -11.7 [-19.1; -1.5] (11) **inconclusivo (< 15 estações)** | -9.2 (1) **inconclusivo (< 15 estações)** | -9.2 [-11.7; -1.5] (31) **viés em 2026 (ajuste indicado)** |

##### Chuva: V1.8 pela regra do D5 (rede do INMET, independente da ANA)

| Região | Estações | Δ V1.7 | Δ V1.8 | Decisão (regra do D5) |
|---|---|---|---|---|
| Norte | 5 | - | - | inconclusivo (< 15 estações) |
| Nordeste | 7 | - | - | inconclusivo (< 15 estações) |
| Centro-Oeste | 7 | - | - | inconclusivo (< 15 estações) |
| Sudeste | 11 | - | - | inconclusivo (< 15 estações) |
| Sul | 1 | - | - | inconclusivo (< 15 estações) |
| Brasil | 31 | -9.2 | -0.8 [-3.2; +5.6] | V1.8 aprovada |

##### Erro de representação do próprio banco em 2025 (BR-DWGD − estação; relato)

- Tmax (°C): mediana -0.08
- Tmin (°C): mediana -0.08
- Umidade relativa (p.p.): mediana -0.25
- VPD (kPa): mediana -0.03
- Radiação (%): mediana +0.19
- Vento a 2 m (%): mediana +10.40
- ETo (%): mediana +1.98
- Chuva (%): mediana -7.50

##### Mês a mês (relato): mediana de (grade − estação) 2026 menos 2025, Brasil

| Variável | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tmax (°C) | -0.22 | -0.41 | -0.19 | -0.14 | +0.08 | -0.25 | -0.32 | -0.55 | -0.45 | -0.16 | - | - |
| Tmin (°C) | -0.10 | -0.15 | -0.32 | -0.44 | -0.31 | -0.33 | -0.34 | -0.25 | -0.21 | -0.25 | - | - |
| Umidade relativa (p.p.) | -1.33 | -0.13 | -0.90 | -0.94 | -1.94 | -0.91 | -1.34 | -0.59 | -1.10 | -2.12 | - | - |
| VPD (kPa) | +0.04 | +0.02 | +0.02 | +0.04 | +0.07 | +0.02 | -0.01 | -0.02 | -0.02 | +0.07 | - | - |
| Radiação (%) | +3.28 | -1.06 | +1.68 | +2.21 | +1.16 | +1.46 | +0.89 | -1.45 | -4.60 | +2.28 | - | - |
| Vento a 2 m (%) | +14.53 | +24.55 | +11.10 | +8.54 | +21.07 | +5.46 | +10.76 | +22.46 | +4.06 | +11.16 | - | - |
| ETo (%) | +4.48 | -1.88 | -0.27 | +1.12 | +4.85 | -0.66 | -1.88 | -0.18 | -7.67 | +3.18 | - | - |
| Chuva (%) | -9.94 | +2.85 | -13.07 | -17.38 | -1.20 | -11.02 | +19.43 | -2.70 | -16.03 | -6.25 | - | - |

##### Sensibilidade (relatada)

- Tmax (°C), ≥ 6 meses: Brasil OK (Δ -0.18; 30 estações)
- Tmax (°C), sem fora de ± 5 desvios: Brasil OK (Δ -0.14; 36 estações)
- Tmin (°C), ≥ 6 meses: Brasil OK (Δ -0.31; 37 estações)
- Tmin (°C), sem fora de ± 5 desvios: Brasil OK (Δ -0.29; 49 estações)
- Umidade relativa (p.p.), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ -0.78; 27 estações)
- Umidade relativa (p.p.), sem fora de ± 5 desvios: Brasil OK (Δ -0.58; 32 estações)
- VPD (kPa), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ +0.02; 21 estações)
- VPD (kPa), sem fora de ± 5 desvios: Brasil inconclusivo (< 30 estações) (Δ +0.01; 23 estações)
- Radiação (%), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ +1.06; 24 estações)
- Radiação (%), sem fora de ± 5 desvios: Brasil OK (Δ +1.43; 33 estações)
- Vento a 2 m (%), ≥ 6 meses: Brasil viés em 2026 (ajuste indicado) (Δ +12.38; 37 estações)
- Vento a 2 m (%), sem fora de ± 5 desvios: Brasil viés em 2026 (ajuste indicado) (Δ +11.71; 41 estações)
- ETo (%), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ +1.19; 12 estações)
- ETo (%), sem fora de ± 5 desvios: Brasil inconclusivo (< 30 estações) (Δ +0.98; 16 estações)
- Chuva (%), ≥ 6 meses: Brasil inconclusivo (< 30 estações) (Δ -9.53; 19 estações)
- Chuva (%), sem fora de ± 5 desvios: Brasil inconclusivo (< 30 estações) (Δ -9.53; 27 estações)

##### Cobertura

Estações com algum mês de 2026 por estado: AC 1; AL 6; AM 7; AP 2; BA 11; CE 5; DF 2; GO 8; MA 5; MG 22; MS 1; MT 6; PA 10; PB 8; PE 7; PI 4; PR 6; RJ 8; RN 5; RR 2; RS 11; SC 1; SE 1; SP 5; TO 6

### D6-H: estações estáveis do INMET 2010–2024

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D6H.md`

#### D6-H. Estações automáticas estáveis do INMET (2010–2024): o degrau de 2020 nas variáveis que não são chuva

Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md` (seção D6-H). Salto S por estação estável: (grade − estação) em 2020–24 menos 2010–19 (Tmax, Tmin, UR, VPD) ou (grade ÷ estação) 2020–24 ÷ 2010–19 − 1 em % (radiação, vento, ETo); mediana das estações e IC 95%. **DADOS** = |S_BR| ≥ T (IC de um lado) e ≥ 2 famílias com |S| ≤ T/2; **CLIMA** = |S_BR| ≤ T/2 e ≥ 2 famílias com |S| ≥ T (IC de um lado). Famílias: F5 ERA5-Land, F2 TerraClimate, F4 NASA POWER.

Teste sintético (antes dos dados reais): grade com degrau inventado → DADOS (a grade erra); degrau real inventado → CLIMA (as referências erram). **PASSOU**

Conta em dobro (BR-DWGD): 1456 saltos refeitos; maior diferença 1.1e-13. **OK**

##### Resultado

| Variável (T) | Região | Estações | BR-DWGD | ERA5-Land (F5) | TerraClimate (F2) | NASA POWER (F4) | Decisão |
|---|---|---|---|---|---|---|---|
| Tmax (°C) (0.5) | Norte | 18 | -0.0 [-0.0; +0.0] | +0.2 [-0.1; +0.3] | -0.5 [-0.8; -0.3] | +0.5 [-0.2; +0.9] | **inconclusivo** |
| Tmax (°C) (0.5) | Nordeste | 53 | +0.0 [+0.0; +0.0] | +0.1 [-0.1; +0.2] | -0.1 [-0.2; +0.0] | +0.1 [+0.1; +0.4] | **inconclusivo** |
| Tmax (°C) (0.5) | Centro-Oeste | 40 | +0.0 [-0.0; +0.0] | -0.0 [-0.1; +0.2] | -0.7 [-0.8; -0.6] | +0.7 [+0.6; +0.9] | **CLIMA (as referências erram)** |
| Tmax (°C) (0.5) | Sudeste | 93 | -0.0 [-0.0; -0.0] | -0.1 [-0.1; -0.1] | -0.5 [-0.6; -0.4] | +0.3 [+0.2; +0.5] | **inconclusivo** |
| Tmax (°C) (0.5) | Sul | 63 | +0.0 [-0.0; +0.0] | +0.1 [+0.0; +0.1] | -0.4 [-0.5; -0.3] | +0.5 [+0.4; +0.5] | **inconclusivo** |
| Tmax (°C) (0.5) | Brasil | 267 | +0.0 [-0.0; +0.0] | +0.0 [-0.1; +0.1] | -0.4 [-0.5; -0.4] | +0.4 [+0.4; +0.5] | **inconclusivo** |
| Tmin (°C) (0.5) | Norte | 18 | +0.0 [-0.0; +0.0] | -0.1 [-0.4; +0.1] | -0.4 [-0.6; -0.1] | +0.1 [-0.0; +0.3] | **inconclusivo** |
| Tmin (°C) (0.5) | Nordeste | 53 | +0.0 [-0.0; +0.0] | -0.0 [-0.1; +0.1] | -0.2 [-0.3; -0.0] | +0.2 [+0.0; +0.3] | **inconclusivo** |
| Tmin (°C) (0.5) | Centro-Oeste | 40 | +0.0 [-0.0; +0.0] | -0.2 [-0.3; -0.1] | -0.2 [-0.4; +0.0] | +0.2 [+0.1; +0.3] | **inconclusivo** |
| Tmin (°C) (0.5) | Sudeste | 93 | -0.0 [-0.0; +0.0] | -0.1 [-0.2; -0.1] | -0.1 [-0.2; -0.1] | +0.2 [+0.1; +0.2] | **inconclusivo** |
| Tmin (°C) (0.5) | Sul | 63 | +0.0 [-0.0; +0.0] | -0.0 [-0.1; +0.0] | -0.1 [-0.2; -0.1] | +0.2 [+0.1; +0.3] | **inconclusivo** |
| Tmin (°C) (0.5) | Brasil | 267 | +0.0 [-0.0; +0.0] | -0.1 [-0.1; -0.1] | -0.1 [-0.2; -0.1] | +0.2 [+0.1; +0.2] | **inconclusivo** |
| Umidade relativa (p.p.) (3.0) | Norte | 18 | +0.4 [-0.6; +1.4] | -2.3 [-3.0; -0.7] | -2.2 [-3.8; -1.0] | -1.6 [-3.8; -0.5] | **inconclusivo** |
| Umidade relativa (p.p.) (3.0) | Nordeste | 33 | +1.1 [-0.6; +2.1] | -1.1 [-2.1; -0.3] | -1.7 [-3.3; -1.2] | -1.3 [-2.2; +0.5] | **inconclusivo** |
| Umidade relativa (p.p.) (3.0) | Centro-Oeste | 34 | -0.1 [-0.8; +0.6] | -1.5 [-2.2; -0.9] | -1.8 [-2.1; -1.0] | -3.8 [-4.5; -2.7] | **inconclusivo** |
| Umidade relativa (p.p.) (3.0) | Sudeste | 81 | +0.6 [+0.3; +0.9] | -1.0 [-1.4; -0.4] | -2.5 [-3.1; -2.0] | -1.7 [-2.3; -1.3] | **inconclusivo** |
| Umidade relativa (p.p.) (3.0) | Sul | 53 | +0.0 [-0.4; +0.7] | -1.2 [-1.9; -0.8] | -0.5 [-0.8; -0.2] | -2.1 [-2.9; -1.4] | **inconclusivo** |
| Umidade relativa (p.p.) (3.0) | Brasil | 219 | +0.4 [+0.1; +0.6] | -1.2 [-1.4; -0.9] | -1.8 [-2.0; -1.4] | -2.1 [-2.5; -1.5] | **inconclusivo** |
| VPD (kPa) (0.1) | Norte | 17 | -0.03 [-0.07; +0.02] | +0.08 [+0.01; +0.10] | -0.02 [-0.12; +0.09] | +0.11 [+0.02; +0.19] | **inconclusivo** |
| VPD (kPa) (0.1) | Nordeste | 33 | -0.04 [-0.08; +0.02] | +0.04 [+0.02; +0.08] | +0.01 [-0.02; +0.06] | +0.06 [+0.01; +0.09] | **inconclusivo** |
| VPD (kPa) (0.1) | Centro-Oeste | 34 | +0.00 [-0.02; +0.03] | +0.03 [+0.01; +0.07] | -0.02 [-0.05; +0.02] | +0.16 [+0.11; +0.21] | **inconclusivo** |
| VPD (kPa) (0.1) | Sudeste | 81 | -0.02 [-0.03; -0.01] | +0.02 [-0.00; +0.04] | +0.04 [+0.03; +0.06] | +0.08 [+0.05; +0.10] | **inconclusivo** |
| VPD (kPa) (0.1) | Sul | 52 | -0.00 [-0.02; +0.01] | +0.03 [+0.01; +0.05] | -0.00 [-0.02; +0.01] | +0.07 [+0.06; +0.09] | **inconclusivo** |
| VPD (kPa) (0.1) | Brasil | 217 | -0.01 [-0.02; -0.01] | +0.03 [+0.02; +0.04] | +0.01 [-0.00; +0.03] | +0.09 [+0.07; +0.10] | **inconclusivo** |
| Radiação (%) (5.0) | Norte | 11 | -2.4 [-3.7; +0.4] | +2.9 [+0.1; +3.8] | +2.8 [+0.4; +3.9] | -0.1 [-1.5; +1.8] | **inconclusivo (< 15 estações)** |
| Radiação (%) (5.0) | Nordeste | 37 | -1.1 [-1.8; -0.3] | +1.1 [-0.3; +3.5] | +1.8 [+0.1; +4.8] | +0.8 [-0.2; +2.0] | **inconclusivo** |
| Radiação (%) (5.0) | Centro-Oeste | 17 | -0.3 [-1.1; +1.1] | +1.1 [+0.7; +2.3] | +0.6 [-0.0; +1.7] | +0.0 [-0.4; +1.0] | **inconclusivo** |
| Radiação (%) (5.0) | Sudeste | 69 | +0.1 [-0.4; +1.0] | +1.4 [+0.8; +2.7] | +0.8 [+0.3; +2.3] | +0.4 [+0.1; +0.9] | **inconclusivo** |
| Radiação (%) (5.0) | Sul | 2 | - | - | - | - | **inconclusivo (< 15 estações)** |
| Radiação (%) (5.0) | Brasil | 136 | -0.3 [-1.0; +0.1] | +1.2 [+0.9; +2.2] | +1.1 [+0.5; +1.9] | +0.4 [+0.1; +0.8] | **inconclusivo** |
| Vento a 2 m (%) (10.0) | Norte | 15 | +8.5 [-3.9; +60.7] | +13.6 [-0.5; +90.3] | +12.9 [+1.1; +95.4] | +7.9 [-1.2; +88.8] | **inconclusivo** |
| Vento a 2 m (%) (10.0) | Nordeste | 50 | -2.1 [-4.9; +8.8] | +7.1 [+3.3; +15.3] | +4.1 [-3.6; +7.8] | +6.1 [-0.4; +14.4] | **inconclusivo** |
| Vento a 2 m (%) (10.0) | Centro-Oeste | 38 | +2.2 [-1.1; +8.4] | +8.2 [+1.9; +12.5] | +5.7 [-1.0; +9.7] | +6.2 [-0.0; +13.2] | **inconclusivo** |
| Vento a 2 m (%) (10.0) | Sudeste | 89 | +2.5 [-0.3; +5.8] | +3.6 [+0.6; +7.5] | +4.0 [+2.6; +7.5] | +4.7 [+1.4; +7.6] | **inconclusivo** |
| Vento a 2 m (%) (10.0) | Sul | 54 | -6.3 [-10.4; -0.7] | -0.5 [-7.9; +3.4] | +1.1 [-6.2; +3.8] | +0.5 [-5.0; +4.1] | **inconclusivo** |
| Vento a 2 m (%) (10.0) | Brasil | 246 | +1.1 [-1.6; +3.0] | +4.5 [+1.8; +6.9] | +3.8 [+2.7; +5.4] | +4.1 [+2.1; +6.6] | **inconclusivo** |
| ETo (%) (5.0) | Norte | 10 | +0.7 [-2.8; +3.5] | +3.4 [+2.0; +8.2] | +2.7 [-0.4; +6.7] | +6.3 [+2.7; +10.1] | **inconclusivo (< 15 estações)** |
| ETo (%) (5.0) | Nordeste | 20 | +0.1 [-2.8; +2.9] | +1.5 [-0.7; +6.8] | +2.2 [-1.9; +6.8] | +1.1 [-1.8; +5.5] | **inconclusivo** |
| ETo (%) (5.0) | Centro-Oeste | 15 | +1.0 [-0.8; +2.3] | +2.5 [+0.7; +3.9] | +1.9 [-0.5; +3.7] | +4.9 [+2.2; +8.2] | **inconclusivo** |
| ETo (%) (5.0) | Sudeste | 58 | +0.4 [-0.3; +1.4] | +1.5 [+0.2; +2.4] | +1.7 [+0.9; +2.3] | +2.1 [+1.1; +3.4] | **inconclusivo** |
| ETo (%) (5.0) | Sul | 1 | - | - | - | - | **inconclusivo (< 15 estações)** |
| ETo (%) (5.0) | Brasil | 104 | +0.5 [-0.3; +1.3] | +2.0 [+1.1; +2.6] | +1.7 [+0.9; +2.3] | +2.7 [+1.8; +4.2] | **inconclusivo** |

##### Ano a ano (relato): mediana das estações estáveis de (grade − estação) ou (grade ÷ estação − 1, %), Brasil

**Tmax (°C)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | +0.03 | +0.04 | +0.02 | +0.01 | +0.02 | +0.02 | +0.02 | +0.02 | +0.02 | +0.02 | +0.02 | +0.03 | +0.00 | +0.02 | +0.02 |
| era5 | -1.47 | -1.53 | -1.45 | -1.58 | -1.54 | -1.61 | -1.57 | -1.45 | -1.49 | -1.45 | -1.48 | -1.49 | -1.47 | -1.45 | -1.49 |
| terraclimate | -0.88 | -0.72 | -0.90 | -0.69 | -0.94 | -1.02 | -0.62 | -0.62 | -0.72 | -0.88 | -1.26 | -1.22 | -1.16 | -1.21 | -1.21 |
| power | -0.49 | -0.68 | -0.11 | -0.14 | -0.13 | -0.07 | -0.47 | -0.26 | -0.28 | -0.05 | +0.18 | +0.56 | -0.26 | +0.14 | +0.62 |

**Tmin (°C)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | +0.04 | +0.02 | +0.01 | +0.01 | +0.01 | +0.02 | +0.01 | -0.01 | +0.00 | +0.01 | +0.00 | +0.01 | +0.01 | +0.01 | +0.02 |
| era5 | +0.84 | +0.77 | +0.82 | +0.69 | +0.80 | +0.80 | +0.81 | +0.87 | +0.81 | +0.87 | +0.70 | +0.60 | +0.73 | +0.71 | +0.71 |
| terraclimate | -0.88 | -0.94 | -0.82 | -1.00 | -0.82 | -0.92 | -0.74 | -0.85 | -0.96 | -0.76 | -1.06 | -1.07 | -1.11 | -1.12 | -1.07 |
| power | +0.24 | +0.18 | +0.31 | +0.30 | +0.37 | +0.45 | +0.32 | +0.32 | +0.34 | +0.41 | +0.59 | +0.53 | +0.22 | +0.56 | +0.61 |

**Umidade relativa (p.p.)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | -0.46 | -0.44 | -0.17 | -0.25 | -0.21 | +0.22 | +0.26 | +0.33 | +0.36 | +0.35 | +0.29 | +0.37 | +0.62 | +0.50 | +0.34 |
| era5 | -1.20 | -1.13 | -1.19 | -0.65 | -0.76 | -0.34 | +0.14 | -0.68 | -0.38 | -0.55 | -1.41 | -1.32 | -2.11 | -1.94 | -2.16 |
| terraclimate | +0.73 | +0.01 | +1.23 | -0.59 | +2.16 | +0.95 | -0.47 | +1.13 | -0.21 | -2.10 | -0.37 | -2.73 | -0.98 | -1.83 | -1.85 |
| power | +2.32 | +3.24 | +0.95 | +1.37 | +0.69 | +0.19 | +1.45 | +1.63 | +1.64 | +1.07 | +0.32 | -0.64 | +1.92 | -1.00 | -2.87 |

**VPD (kPa)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | +0.02 | +0.01 | +0.01 | +0.01 | +0.01 | -0.00 | -0.00 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 |
| era5 | +0.00 | -0.01 | -0.00 | -0.02 | -0.02 | -0.03 | -0.04 | -0.01 | -0.03 | -0.02 | +0.01 | -0.01 | +0.03 | +0.02 | +0.03 |
| terraclimate | -0.07 | -0.05 | -0.11 | -0.04 | -0.10 | -0.12 | +0.00 | -0.01 | -0.03 | -0.00 | -0.08 | -0.01 | -0.04 | -0.03 | -0.02 |
| power | -0.09 | -0.12 | -0.04 | -0.06 | -0.03 | -0.02 | -0.07 | -0.06 | -0.06 | -0.05 | -0.01 | +0.04 | -0.06 | +0.06 | +0.12 |

**Radiação (%)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | -1.63 | -0.93 | -0.47 | -0.75 | -0.81 | -0.90 | -0.77 | -1.54 | -1.04 | -0.78 | -1.12 | -1.68 | -0.96 | -0.69 | -0.99 |
| era5 | +1.03 | +0.65 | +1.00 | -0.23 | +0.43 | +2.26 | +0.79 | +0.99 | +0.43 | +1.51 | +2.22 | +3.18 | +1.89 | +3.75 | +3.83 |
| terraclimate | -10.30 | -10.76 | -10.23 | -12.90 | -12.13 | -9.58 | -10.64 | -11.21 | -12.00 | -12.37 | -10.21 | -11.37 | -10.77 | -8.08 | -8.49 |
| power | +2.36 | +3.29 | +2.48 | +2.20 | +2.35 | +2.38 | +3.02 | +2.46 | +2.92 | +3.56 | +4.06 | +4.05 | +3.11 | +3.24 | +3.54 |

**Vento a 2 m (%)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | -4.88 | -5.19 | -2.99 | -2.41 | -2.24 | +0.49 | +2.88 | +0.22 | -0.02 | -1.30 | +2.37 | +1.45 | +1.87 | +0.80 | +1.10 |
| era5 | -6.07 | -4.57 | -5.17 | -1.72 | -0.17 | +2.85 | +1.67 | +1.73 | -0.56 | -3.32 | +3.67 | +9.58 | +3.88 | -0.24 | +4.98 |
| terraclimate | -5.34 | -4.11 | -1.89 | +3.13 | +0.17 | +2.31 | +5.12 | +7.41 | +5.81 | -3.79 | +6.67 | +6.79 | +12.01 | +8.84 | +13.09 |
| power | +39.75 | +39.02 | +37.47 | +38.11 | +39.91 | +42.94 | +46.13 | +48.11 | +51.23 | +44.15 | +55.47 | +46.26 | +56.85 | +49.36 | +53.74 |

**ETo (%)**

| Base | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| br | +0.07 | -0.21 | -0.05 | -0.38 | -0.24 | -0.28 | -0.32 | +0.73 | +0.15 | -0.04 | +0.74 | -0.58 | +0.29 | +1.10 | +1.24 |
| era5 | +0.32 | +0.30 | +1.36 | -0.88 | +0.76 | +1.34 | +0.63 | +1.86 | +2.01 | +1.39 | +1.78 | +1.29 | +1.62 | +2.61 | +3.68 |
| terraclimate | -10.96 | -10.43 | -11.27 | -12.33 | -12.65 | -10.64 | -9.79 | -9.02 | -9.23 | -11.27 | -9.91 | -10.67 | -9.96 | -9.34 | -8.82 |
| power | +8.14 | +6.54 | +8.62 | +8.06 | +11.46 | +11.29 | +12.09 | +12.78 | +10.21 | +13.29 | +13.34 | +13.50 | +8.60 | +13.33 | +18.34 |

##### Sensibilidade (relatada): regra estrita (≥ 11 meses; ≥ 7 anos em 2010–19 e ≥ 4 em 2020–24)

- Tmax (°C): Brasil inconclusivo (BR -0.00; 92 estações)
- Tmin (°C): Brasil inconclusivo (BR +0.00; 91 estações)
- Umidade relativa (p.p.): Brasil inconclusivo (BR +0.57; 61 estações)
- VPD (kPa): Brasil inconclusivo (BR -0.02; 61 estações)
- Radiação (%): Brasil inconclusivo (< 30 estações) (BR +0.23; 27 estações)
- Vento a 2 m (%): Brasil inconclusivo (BR +4.83; 76 estações)
- ETo (%): Brasil inconclusivo (< 30 estações) (BR +1.72; 20 estações)

### D7: V1.9 (fatores mensais)

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D7.md`

#### D7. V1.9: chuva de 2026 corrigida mês a mês pelos pluviômetros (validação cruzada, 2 dobras)

Protocolo `pesquisa/PROTOCOLO_D7_V19_FATORES_MENSAIS.md`. Δ = mediana de δ dos postos (como o D5, p.p.); erro mensal = média do |razão das somas 2026 − 2025| nos meses × regiões com ≥ 10 postos. **Aprovada** se, nas duas dobras, |Δ_V1.9| Brasil ≤ |Δ_V1.8rev| + 1 e ≤ 5; ≥ 4 regiões com |Δ| ≤ 5; erro mensal ≥ 25% menor que o da V1.8 revista.

##### Dobra: calibra em A, confere em B (982 postos)

| Produto | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil | Erro mensal (p.p.) |
|---|---|---|---|---|---|---|---|
| V1.7 | -4.2 | -15.0 | -11.1 | +2.7 | -4.2 | -5.7 | inf |
| V1.8 revista | -4.2 | -2.3 | -0.6 | +2.7 | +3.4 | -0.2 | inf |
| V1.9 | +3.6 | +52.8 | +16.4 | +23.5 | +8.4 | +19.6 | inf |

Condições: Brasil ❌; regiões ❌; erro mensal ✅ (inf → inf).

##### Dobra: calibra em B, confere em A (982 postos)

| Produto | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil | Erro mensal (p.p.) |
|---|---|---|---|---|---|---|---|
| V1.7 | +1.6 | -17.3 | -12.4 | +2.4 | -4.2 | -4.2 | 11.5 |
| V1.8 revista | +1.6 | -6.2 | -3.3 | +2.4 | +2.6 | -0.1 | 9.6 |
| V1.9 | +17.3 | +22.5 | +7.7 | +35.5 | +20.1 | +23.4 | 22.2 |

Condições: Brasil ❌; regiões ❌; erro mensal ❌ (9.6 → 22.2).

**Resultado: V1.9 REPROVADA** (vai ao responsável; nada é gravado).

##### Fatores com todos os postos (relato)

| Região | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Norte | 1.15 | 0.96 | 1.09 | 1.17 | 1.13 | 1.23 | 1.50 | 1.33 | - | - | - | - |
| Nordeste | 1.47 | 1.89 | 1.62 | 1.35 | 1.50 | 2.00 | 1.82 | 1.37 | - | - | - | - |
| Centro-Oeste | 1.28 | 1.32 | 1.26 | 1.34 | 1.40 | 1.33 | - | - | - | - | - | - |
| Sudeste | 0.99 | 1.56 | 1.26 | 1.13 | 1.23 | 1.37 | 1.93 | 1.67 | - | - | - | - |
| Sul | 1.22 | 1.65 | 1.01 | 1.10 | 1.40 | 1.09 | - | - | - | - | - | - |

### D5: pluviômetros da ANA 2026 × V1.7 e V1.8

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D5.md`

#### D5. Pluviômetros da ANA de 2026 × V1.7 (gravada) e V1.8 (proposta)

Protocolo `pesquisa/PROTOCOLO_D5_PLUVIOMETROS_2026.md`. Para cada posto: δ = (produto ÷ posto − 1) em 2026 menos (BR-DWGD ÷ posto − 1) em 2025, nos mesmos meses (tira o erro ponto × pixel, que é o mesmo nos dois anos). Δ = mediana dos postos, em pontos percentuais; IC 95% por reamostragem. **Aprovada** = |Δ_V1.8| ≤ 5 e menor que |Δ_V1.7|; **piora** = |Δ_V1.8| > |Δ_V1.7| + 2; **ajuste indicado** = |Δ_V1.8| > 5 com IC de um lado só.

Teste sintético (antes dos dados reais): fator 1,10 → V1.8 aprovada; fator 1,40 → V1.8 piora (fator 1 nesta região). **PASSOU**

Conta em dobro: 1964 postos refeitos por outra implementação; maior diferença 1.1e-13 p.p. **OK**

##### Resultado

| Região | Postos | BR-DWGD 2025 ÷ posto (mediana; desvio típico) | Δ V1.7 | Δ V1.8 | Δ CHIRPS (relato) | Decisão |
|---|---|---|---|---|---|---|
| Norte | 338 | -2.7% (±12.9) | -1.0 [-4.3; +1.7] | +5.3 [+0.8; +8.2] | +6.6 [+3.9; +11.0] | **V1.8 piora (fator 1 nesta região)** |
| Nordeste | 465 | +0.0% (±13.7) | -15.8 [-18.5; -11.1] | -4.0 [-7.1; +0.2] | +5.8 [+2.8; +7.9] | **V1.8 aprovada** |
| Centro-Oeste | 284 | -5.1% (±12.1) | -11.6 [-16.4; -8.5] | -1.9 [-7.0; +0.9] | +5.3 [+2.5; +10.6] | **V1.8 aprovada** |
| Sudeste | 567 | -4.3% (±12.2) | +2.4 [-0.2; +5.7] | +9.1 [+5.4; +11.9] | +1.9 [-0.5; +4.3] | **V1.8 piora (fator 1 nesta região)** |
| Sul | 310 | -4.1% (±9.0) | -4.2 [-7.9; -1.8] | +3.0 [-0.5; +5.4] | -8.6 [-11.0; -4.2] | **V1.8 aprovada** |
| Brasil | 1964 | -3.1% (±11.9) | -5.1 [-6.6; -3.5] | +3.1 [+1.1; +4.8] | +2.6 [+1.1; +4.0] | **V1.8 aprovada** |

**Recomendação da regra (vai ao responsável; nada é gravado):** gravar a V1.8 com fator 1 em Norte, Sudeste.

Relato: **V1.8 revista** (fator 1 em Norte, Sudeste): Norte -1.0 [-4.3; +1.7]; Nordeste -4.0 [-7.1; +0.2]; Centro-Oeste -1.9 [-7.0; +0.9]; Sudeste +2.4 [-0.2; +5.7]; Sul +3.0 [-0.5; +5.4]; Brasil -0.1 [-1.5; +1.5] p.p.

##### Mês a mês (relato): razão das somas de todos os postos, 2026 (produto) menos 2025 (BR-DWGD), p.p.

| Região | Mês | Postos | V1.7 | V1.8 | Fator V1.8 |
|---|---|---|---|---|---|
| Norte | 1 | 283 | -4.5 | +3.2 | 1.083 |
| Norte | 2 | 297 | +8.5 | +12.5 | 1.038 |
| Norte | 3 | 292 | -0.3 | +2.3 | 1.027 |
| Norte | 4 | 276 | -0.8 | +4.1 | 1.052 |
| Norte | 5 | 234 | -2.1 | +6.7 | 1.089 |
| Norte | 6 | 252 | +0.6 | +13.9 | 1.149 |
| Norte | 7 | 124 | -14.5 | -0.7 | 1.185 |
| Norte | 8 | 89 | -20.6 | +1.2 | 1.286 |
| Nordeste | 1 | 426 | -26.3 | -16.1 | 1.141 |
| Nordeste | 2 | 419 | -14.0 | -0.6 | 1.154 |
| Nordeste | 3 | 412 | -13.6 | -3.6 | 1.116 |
| Nordeste | 4 | 413 | -12.5 | +1.7 | 1.164 |
| Nordeste | 5 | 316 | -19.9 | -3.0 | 1.216 |
| Nordeste | 6 | 438 | -2.4 | +7.4 | 1.101 |
| Nordeste | 7 | 429 | -23.4 | -21.1 | 1.029 |
| Nordeste | 8 | 248 | +3.1 | +9.0 | 1.055 |
| Nordeste | 9 | 54 | -47.0 | -41.4 | 1.071 |
| Centro-Oeste | 1 | 234 | -14.6 | -6.9 | 1.096 |
| Centro-Oeste | 2 | 236 | -13.3 | -5.4 | 1.097 |
| Centro-Oeste | 3 | 238 | -9.7 | -1.5 | 1.094 |
| Centro-Oeste | 4 | 233 | -16.7 | -3.7 | 1.167 |
| Centro-Oeste | 5 | 251 | -2.4 | +36.0 | 1.437 |
| Centro-Oeste | 6 | 238 | -9.1 | +4.2 | 1.154 |
| Sudeste | 1 | 503 | +6.8 | +5.9 | 0.992 |
| Sudeste | 2 | 512 | +1.2 | +6.7 | 1.055 |
| Sudeste | 3 | 496 | -4.3 | +9.5 | 1.146 |
| Sudeste | 4 | 487 | -0.9 | +7.0 | 1.087 |
| Sudeste | 5 | 516 | +19.9 | +36.8 | 1.150 |
| Sudeste | 6 | 498 | -15.5 | -1.4 | 1.174 |
| Sudeste | 7 | 474 | -7.2 | +11.0 | 1.219 |
| Sudeste | 8 | 275 | -13.0 | -7.0 | 1.080 |
| Sul | 1 | 282 | -3.8 | +1.0 | 1.053 |
| Sul | 2 | 290 | -6.7 | -3.0 | 1.043 |
| Sul | 3 | 297 | +8.9 | +15.4 | 1.062 |
| Sul | 4 | 272 | +0.6 | +1.9 | 1.013 |
| Sul | 5 | 242 | -25.7 | -15.7 | 1.145 |
| Sul | 6 | 228 | -5.4 | +10.5 | 1.179 |

##### Dias de chuva (relato; meses com todos os dias status 1)

- Norte: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.63, 2026 = 1.73
- Nordeste: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.59, 2026 = 1.73
- Centro-Oeste: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.75, 2026 = 1.76
- Sudeste: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.38, 2026 = 1.57
- Sul: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.42, 2026 = 1.71
- Brasil: pixel ÷ posto (dias ≥ 1 mm) 2025 = 1.54, 2026 = 1.68

##### Escala ponto × pixel (relato)

- Desvio típico do BR-DWGD 2025 ÷ posto (mediana do |desvio|): 11.9% (é o erro de representação; o δ tira a parte fixa dele).
- Pixels com ≥ 2 postos: 25 (60 postos); |δ_V1.7| mediano nesses postos 19.8 p.p. × 18.7 p.p. em todos.

##### Sensibilidade (relatada)

- só postos com ≥ 6 meses: Norte V1.8 piora (fator 1 nesta região) (V1.7 -0.8, V1.8 +5.8; 181 postos); Nordeste V1.8 aprovada (V1.7 -16.1, V1.8 -4.9; 399 postos); Centro-Oeste V1.8 aprovada (V1.7 -8.8, V1.8 +0.9; 118 postos); Sudeste V1.8 piora (fator 1 nesta região) (V1.7 +2.1, V1.8 +8.7; 457 postos); Sul V1.8 aprovada (V1.7 -4.6, V1.8 +3.2; 167 postos); Brasil V1.8 aprovada (V1.7 -4.5, V1.8 +3.6; 1322 postos)
- sem os postos fora de mediana ± 5 desvios: Norte V1.8 piora (fator 1 nesta região) (V1.7 -1.7, V1.8 +4.7; 324 postos); Nordeste V1.8 aprovada (V1.7 -15.7, V1.8 -3.7; 448 postos); Centro-Oeste V1.8 aprovada (V1.7 -11.3, V1.8 -1.5; 279 postos); Sudeste V1.8 piora (fator 1 nesta região) (V1.7 +2.3, V1.8 +9.0; 558 postos); Sul V1.8 aprovada (V1.7 -4.5, V1.8 +2.4; 306 postos); Brasil V1.8 aprovada (V1.7 -5.3, V1.8 +2.9; 1915 postos)
- só da rede da ANA (operada pelo SGB-CPRM): Norte V1.8 piora (fator 1 nesta região) (V1.7 -1.0, V1.8 +5.3; 338 postos); Nordeste V1.8 aprovada (V1.7 -15.8, V1.8 -4.0; 465 postos); Centro-Oeste V1.8 aprovada (V1.7 -11.6, V1.8 -1.9; 284 postos); Sudeste V1.8 piora (fator 1 nesta região) (V1.7 +2.3, V1.8 +9.0; 566 postos); Sul V1.8 aprovada (V1.7 -4.2, V1.8 +3.0; 310 postos); Brasil V1.8 aprovada (V1.7 -5.1, V1.8 +3.1; 1963 postos)

##### Cobertura

Postos usados por estado: ACRE 11; ALAGOAS 19; AMAPÁ 13; AMAZONAS 91; BAHIA 197; CEARÁ 52; DISTRITO FEDERAL 5; ESPÍRITO SANTO 74; GOIÁS 82; MARANHÃO 93; MATO GROSSO 116; MATO GROSSO DO SUL 81; MINAS GERAIS 348; PARAÍBA 9; PARÁ 109; PERNAMBUCO 39; PIAUÍ 29; RIO DE JANEIRO 80; RIO GRANDE DO NORTE 20; RIO GRANDE DO SUL 212; RONDÔNIA 31; RORAIMA 27; SANTA CATARINA 98; SERGIPE 7; SÃO PAULO 65; TOCANTINS 56
Estados sem posto usável: PARANÁ.
Postos com mês completo em 2026, por mês: 1: 1837; 2: 1823; 3: 1832; 4: 1781; 5: 1612; 6: 1703; 7: 1051; 8: 630; 9: 54
Nível dos meses de 2026: {1: 13161} (1 = bruto, 2 = consistido).

### D6: estações do INMET 2025–2026 × todas as variáveis

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D6.md`

#### D6. Estações automáticas do INMET (2025–2026) × o banco, em todas as variáveis medidas

Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Por estação: δ = (grade − estação) em 2026 menos a mesma diferença em 2025, nos mesmos meses (temperaturas, UR, VPD); nas demais, (grade ÷ estação − 1) em 2026 menos em 2025, em pontos percentuais. Δ = mediana das estações; IC 95% por reamostragem. **OK** = |Δ| ≤ tolerância; **viés** = |Δ| > tolerância com IC de um lado só. 2025 = BR-DWGD (régua); 2026 = V1.7 gravada.

Teste sintético (antes dos dados reais): +1 °C → viés em 2026 (ajuste indicado); sem viés → OK. **PASSOU**

Conta em dobro: 2185 pares estação × variável refeitos; maior diferença 5.7e-14. **OK**

##### Resultado (Δ de 2026; mediana [IC 95%])

| Variável | Tolerância | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|---|
| Tmax (°C) | 0.5 | +0.3 [+0.1; +0.5] (42) **OK** | -0.2 [-0.4; +0.1] (50) **OK** | +0.0 [-0.2; +0.1] (63) **OK** | +0.2 [+0.2; +0.3] (126) **OK** | -0.0 [-0.1; +0.1] (55) **OK** | +0.1 [+0.0; +0.2] (336) **OK** |
| Tmin (°C) | 0.5 | +0.1 [-0.2; +0.3] (42) **OK** | -0.1 [-0.2; +0.0] (50) **OK** | -0.3 [-0.5; -0.1] (63) **OK** | -0.1 [-0.2; +0.0] (126) **OK** | -0.0 [-0.2; +0.1] (56) **OK** | -0.1 [-0.2; -0.0] (337) **OK** |
| Umidade relativa (p.p.) | 3.0 | -1.2 [-1.8; -0.4] (35) **OK** | -2.5 [-3.5; -1.5] (38) **OK** | -0.4 [-1.4; +0.1] (61) **OK** | -1.1 [-1.9; -0.7] (113) **OK** | -2.2 [-2.7; -1.8] (46) **OK** | -1.5 [-1.7; -1.1] (293) **OK** |
| VPD (kPa) | 0.1 | +0.05 [+0.02; +0.08] (35) **OK** | +0.09 [+0.03; +0.13] (36) **OK** | +0.01 [-0.02; +0.03] (60) **OK** | +0.04 [+0.02; +0.06] (112) **OK** | +0.05 [+0.03; +0.06] (46) **OK** | +0.04 [+0.03; +0.05] (289) **OK** |
| Radiação (%) | 5.0 | +6.4 [+4.4; +11.0] (36) **viés em 2026 (ajuste indicado)** | +4.8 [+3.8; +6.1] (44) **OK** | +0.4 [-0.7; +1.9] (54) **OK** | -0.1 [-0.6; +1.1] (117) **OK** | -0.1 [-1.7; +1.4] (39) **OK** | +1.4 [+0.7; +2.3] (290) **OK** |
| Vento a 2 m (%) | 10.0 | +3.2 [-2.2; +16.2] (38) **OK** | +23.2 [+14.7; +31.2] (43) **viés em 2026 (ajuste indicado)** | +1.8 [-2.9; +8.4] (59) **OK** | -0.9 [-3.1; +2.1] (111) **OK** | -2.2 [-10.2; +6.0] (49) **OK** | +3.2 [+0.4; +6.1] (300) **OK** |
| ETo (%) | 5.0 | +5.5 [+2.1; +9.7] (24) **viés em 2026 (ajuste indicado)** | +8.7 [+3.6; +10.4] (27) **viés em 2026 (ajuste indicado)** | -1.3 [-2.9; +0.4] (40) **OK** | -1.9 [-2.4; +0.3] (86) **OK** | -1.5 [-3.7; +0.7] (24) **OK** | +0.4 [-0.8; +1.0] (201) **OK** |
| Chuva (%) | 5.0 | -1.5 [-16.0; +3.6] (16) **OK** | -23.4 [-31.6; +4.3] (18) **inconclusivo** | -20.9 [-41.8; -10.7] (25) **viés em 2026 (ajuste indicado)** | -6.8 [-13.9; +0.4] (65) **inconclusivo** | +6.8 [+1.5; +38.9] (15) **viés em 2026 (ajuste indicado)** | -6.0 [-13.2; -0.8] (139) **viés em 2026 (ajuste indicado)** |

##### Chuva: V1.8 pela regra do D5 (rede do INMET, independente da ANA)

| Região | Estações | Δ V1.7 | Δ V1.8 | Decisão (regra do D5) |
|---|---|---|---|---|
| Norte | 16 | -1.5 | +8.1 [-10.2; +12.3] | V1.8 piora (fator 1 nesta região) |
| Nordeste | 18 | -23.4 | -9.6 [-21.0; +16.2] | sem ganho (manter V1.7) |
| Centro-Oeste | 25 | -20.9 | -6.1 [-15.4; +13.2] | sem ganho (manter V1.7) |
| Sudeste | 65 | -6.8 | +3.2 [-3.8; +12.6] | V1.8 aprovada |
| Sul | 15 | +6.8 | +13.4 [+7.9; +45.2] | V1.8 piora (fator 1 nesta região) |
| Brasil | 139 | -6.0 | +3.8 [-1.0; +9.8] | V1.8 aprovada |

##### Erro de representação do próprio banco em 2025 (BR-DWGD − estação; relato)

- Tmax (°C): mediana +0.01
- Tmin (°C): mediana +0.02
- Umidade relativa (p.p.): mediana +0.20
- VPD (kPa): mediana -0.01
- Radiação (%): mediana -1.62
- Vento a 2 m (%): mediana -2.70
- ETo (%): mediana -0.61
- Chuva (%): mediana -4.11

##### Mês a mês (relato): mediana de (grade − estação) 2026 menos 2025, Brasil

| Variável | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tmax (°C) | -0.02 | -0.09 | -0.09 | +0.02 | +0.37 | +0.21 | +0.07 | +0.21 | -0.04 | +0.42 | - | - |
| Tmin (°C) | +0.08 | -0.13 | -0.24 | -0.09 | -0.09 | -0.11 | -0.16 | -0.04 | -0.22 | +0.02 | - | - |
| Umidade relativa (p.p.) | -1.55 | -0.86 | -1.63 | -1.37 | -1.63 | -0.81 | -0.91 | -1.54 | -1.20 | -1.97 | - | - |
| VPD (kPa) | +0.05 | +0.02 | +0.05 | +0.04 | +0.05 | +0.02 | +0.02 | +0.04 | +0.03 | +0.06 | - | - |
| Radiação (%) | +0.98 | -1.04 | +1.23 | +2.76 | +2.16 | +3.40 | +2.50 | +1.74 | -0.12 | +3.47 | - | - |
| Vento a 2 m (%) | +4.38 | +0.70 | +3.02 | +3.67 | +8.63 | +1.94 | +3.51 | +3.32 | +0.75 | +0.74 | - | - |
| ETo (%) | +0.47 | -1.79 | +0.47 | +1.90 | +2.96 | +1.75 | +2.03 | +0.12 | -1.09 | +2.94 | - | - |
| Chuva (%) | -17.91 | -11.02 | -2.67 | -0.61 | +5.33 | -1.51 | -11.45 | -33.78 | -7.88 | +1.86 | - | - |

##### Sensibilidade (relatada)

- Tmax (°C), ≥ 6 meses: Brasil OK (Δ +0.10; 277 estações)
- Tmax (°C), sem fora de ± 5 desvios: Brasil OK (Δ +0.07; 330 estações)
- Tmin (°C), ≥ 6 meses: Brasil OK (Δ -0.13; 277 estações)
- Tmin (°C), sem fora de ± 5 desvios: Brasil OK (Δ -0.10; 332 estações)
- Umidade relativa (p.p.), ≥ 6 meses: Brasil OK (Δ -1.26; 225 estações)
- Umidade relativa (p.p.), sem fora de ± 5 desvios: Brasil OK (Δ -1.40; 291 estações)
- VPD (kPa), ≥ 6 meses: Brasil OK (Δ +0.03; 222 estações)
- VPD (kPa), sem fora de ± 5 desvios: Brasil OK (Δ +0.04; 284 estações)
- Radiação (%), ≥ 6 meses: Brasil OK (Δ +1.28; 195 estações)
- Radiação (%), sem fora de ± 5 desvios: Brasil OK (Δ +1.27; 273 estações)
- Vento a 2 m (%), ≥ 6 meses: Brasil OK (Δ +3.13; 228 estações)
- Vento a 2 m (%), sem fora de ± 5 desvios: Brasil OK (Δ +2.73; 281 estações)
- ETo (%), ≥ 6 meses: Brasil OK (Δ +0.67; 133 estações)
- ETo (%), sem fora de ± 5 desvios: Brasil OK (Δ +0.30; 194 estações)
- Chuva (%), ≥ 6 meses: Brasil OK (Δ -2.14; 49 estações)
- Chuva (%), sem fora de ± 5 desvios: Brasil viés em 2026 (ajuste indicado) (Δ -6.00; 131 estações)

##### Cobertura

Estações com algum mês de 2026 por estado: AC 6; AL 7; AM 19; AP 4; BA 43; CE 14; DF 5; ES 11; GO 26; MA 14; MG 68; MS 27; MT 60; PA 32; PB 9; PE 16; PI 21; PR 26; RJ 26; RN 7; RO 3; RR 1; RS 98; SC 23; SE 6; SP 41; TO 20

### D6: validação cruzada dos ajustes de 2026

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D6_VC.md`

#### D6, validação cruzada dos ajustes indicados (2026; só leitura)

Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Metade das estações (sorteio fixo) calibra; a outra metade confere. **Aprovado** se o |Δ| na metade que confere cair para ≤ tolerância. A chuva segue a regra do D5.

| Variável | Região | Estações (calibra / confere) | Ajuste | Δ antes (confere) | Δ depois (confere) | Tolerância | Resultado |
|---|---|---|---|---|---|---|---|
| Radiação (%) | Norte | 18 / 18 | × 0.941 | +8.12 | +1.71 [-2.02; +5.27] | 5.0 | **aprovado** |
| Vento a 2 m (%) | Nordeste | 21 / 22 | × 0.825 | +23.54 | +4.00 [-8.91; +10.58] | 10.0 | **aprovado** |
| ETo (%) | Norte | 12 / 12 | × 0.928 | +3.38 | -3.84 [-7.74; +1.00] | 5.0 | **aprovado** |
| ETo (%) | Nordeste | 13 / 14 | × 0.923 | +9.07 | -0.74 [-5.70; +3.79] | 5.0 | **aprovado** |

O ajuste aprovado vai ao responsável como proposta (correção de 2026 na gravação, nova versão do motor, com prévia de simulação); nada é gravado sem autorização.

### Conferência final (fila)

Arquivo: `rotinas/conferencia/CONFERENCIA_FINAL.md`

#### Conferência final do SAB (1961 até a previsão)

Atualizado em 25/11/2026 04:02 (Brasília) pela fila automática (`rotinas/conferencia/fila.py`). Ainda há tarefas na fila.

| Tarefa | Situação | Tentativas | Quando | Resultado |
|---|---|---|---|---|
| O histórico 1961-2025, década por década, contra TerraClimate e CHIRPS | ⏳ na fila | 1 | 25/11 04:02 | pesquisa/resultados_historico/RESULTADOS.md |

O LOG de cada tarefa fica em `rotinas/conferencia/logs/<tarefa>.txt`. ❌ = me mande esse LOG.

### 2026 × CHIRPS e MODIS

Arquivo: `pesquisa/resultados_2026/RESULTADOS.md`

#### 2026 (ERA5 calibrado) contra referências independentes do ERA5

Gerado com: CHIRPS (pêntadas) até 2026-09-26, MODIS até 2026-11-09, SAB ERA5 até 2026-11-15. A régua é 2024, quando o SAB é o BR-DWGD (observado): 2026 está bom se concordar com os satélites tanto quanto 2024 concorda.

##### Chuva mensal: SAB x CHIRPS

Meses 1 a 9; viés do TOTAL do período (os meses secos não pesam mais que os chuvosos).

| Ano | Região | Total SAB (mm) | Total CHIRPS (mm) | Viés do SAB (%) | Correlação espacial média (Brasil) |
|---|---|---|---|---|---|
| 2026 | Norte | 1629 | 1649 | -1.2 | 0.83 |
| 2026 | Nordeste | 633 | 749 | -15.6 | 0.83 |
| 2026 | Centro-Oeste | 840 | 1068 | -21.3 | 0.83 |
| 2026 | Sudeste | 885 | 911 | -2.9 | 0.83 |
| 2026 | Sul | 1252 | 1202 | +4.1 | 0.83 |
| 2026 | Brasil | 1187 | 1260 | -5.8 | 0.83 |
| 2024 | Norte | 1589 | 1552 | +2.4 | 0.86 |
| 2024 | Nordeste | 877 | 823 | +6.6 | 0.86 |
| 2024 | Centro-Oeste | 850 | 862 | -1.4 | 0.86 |
| 2024 | Sudeste | 676 | 683 | -1.1 | 0.86 |
| 2024 | Sul | 1377 | 1327 | +3.8 | 0.86 |
| 2024 | Brasil | 1201 | 1174 | +2.3 | 0.86 |

##### Calor: anomalia da Tmax do SAB x anomalia da temperatura de superfície do MODIS
Atenção: o Terra (MODIS) saiu da órbita fixa em 2022 e passa cada vez mais cedo, então a temperatura de superfície dele esfria artificialmente ano a ano; o NÍVEL da anomalia do MODIS não serve. O que vale é a CORRELAÇÃO ESPACIAL (o desenho do calor no mapa), comparada à de 2024.


| Mês | Região | Anomalia Tmax SAB (°C) | Anomalia LST MODIS (°C) | Correlação espacial (Brasil) |
|---|---|---|---|---|
| 2024-09 | Brasil | +1.78 | -0.62 | 0.33 |
| 2024-09 | Centro-Oeste | +2.22 | -0.84 | 0.33 |
| 2024-09 | Nordeste | +0.73 | -2.42 | 0.33 |
| 2024-09 | Norte | +1.65 | +0.27 | 0.33 |
| 2024-09 | Sudeste | +2.61 | -0.68 | 0.33 |
| 2024-09 | Sul | +2.65 | -0.98 | 0.33 |
| 2024-10 | Brasil | +1.20 | -1.13 | 0.38 |
| 2024-10 | Centro-Oeste | +1.22 | -1.61 | 0.38 |
| 2024-10 | Nordeste | +0.91 | -2.65 | 0.38 |
| 2024-10 | Norte | +1.43 | -0.07 | 0.38 |
| 2024-10 | Sudeste | +0.75 | -2.18 | 0.38 |
| 2024-10 | Sul | +1.21 | -1.00 | 0.38 |
| 2026-09 | Brasil | +0.91 | -4.77 | 0.61 |
| 2026-09 | Centro-Oeste | +0.08 | -6.20 | 0.61 |
| 2026-09 | Nordeste | +1.46 | -5.60 | 0.61 |
| 2026-09 | Norte | +1.77 | -2.83 | 0.61 |
| 2026-09 | Sudeste | -0.31 | -7.02 | 0.61 |
| 2026-09 | Sul | -1.59 | -7.27 | 0.61 |
| 2026-10 | Brasil | +1.09 | -4.66 | 0.70 |
| 2026-10 | Centro-Oeste | +0.05 | -5.64 | 0.70 |
| 2026-10 | Nordeste | +1.51 | -6.35 | 0.70 |
| 2026-10 | Norte | +2.25 | -2.15 | 0.70 |
| 2026-10 | Sudeste | -0.15 | -7.80 | 0.70 |
| 2026-10 | Sul | -2.42 | -8.34 | 0.70 |

### Solo, folha e ET real × SMAP e MODIS

Arquivo: `pesquisa/resultados_solo_folha/RESULTADOS.md`

#### Solo, folha e ET real do SAB contra satélites independentes (2016–2021)

Correlação das anomalias mensais (ciclo do ano retirado), por região. Regra fixada antes de rodar: mediana das 5 regiões r ≥ 0,6 mantém; 0,3–0,6 mantém como índice com aviso; < 0,3 recomendo retirar.

| Variável | Referência | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil | Mediana (5 regiões) | Viés médio (SAB − ref.) | Recomendação |
|---|---|---|---|---|---|---|---|---|---|
| umidade_0_5cm | SMAP | 0.42 | 0.93 | 0.78 | 0.89 | 0.93 | 0.61 | 0.89 | -0.02 | mantém |
| tfolha_C | LST dia | 0.80 | 0.81 | 0.71 | 0.80 | 0.53 | 0.70 | 0.80 | -7.02 | mantém |
| tsolo_C | LST noite | 0.81 | 0.74 | 0.59 | 0.80 | 0.81 | 0.76 | 0.80 | +6.75 | mantém |
| et_real | MOD16 | 0.06 | 0.67 | 0.52 | 0.47 | 0.46 | 0.25 | 0.47 | -8.07 | mantém como índice (aviso) |

### Escoamento × CAMELS-BR

Arquivo: `pesquisa/resultados_escoamento/RESULTADOS.md`

#### Escoamento do SAB contra a vazão observada (CAMELS-BR), 1981–2018

Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_ESCOAMENTO_CAMELS.md`. Total mensal na bacia; bacias com pelo menos 24 meses válidos. Fonte da vazão: CAMELS-BR v1.1 (Chagas et al., 2020, doi:10.5281/zenodo.3964745, CC-BY-4.0).

##### Brasil (mediana entre as bacias)

| Método | Período | Bacias | KGE | Viés (%) | |Viés| (%) | r |
|---|---|---|---|---|---|---|
| M0 atual (entregue) | 1981-2018 | 512 | 0.31 | -35 | 38 | 0.73 |
| M1 gravado | 1981-2018 | 512 | 0.30 | -30 | 38 | 0.71 |
| M2 ERA5-Land puro | 1981-2018 | 512 | 0.27 | -10 | 21 | 0.80 |
| M3 coef. ERA5 × chuva SAB | 1981-2018 | 512 | 0.30 | -15 | 20 | 0.86 |
| M0 atual (entregue) | 1981-1999 | 512 | 0.28 | -31 | 36 | 0.72 |
| M1 gravado | 1981-1999 | 512 | 0.28 | -27 | 37 | 0.71 |
| M2 ERA5-Land puro | 1981-1999 | 512 | 0.15 | -3 | 19 | 0.80 |
| M3 coef. ERA5 × chuva SAB | 1981-1999 | 512 | 0.22 | -12 | 18 | 0.87 |
| M0 atual (entregue) | 2000-2018 | 512 | 0.31 | -40 | 42 | 0.75 |
| M1 gravado | 2000-2018 | 512 | 0.30 | -35 | 40 | 0.73 |
| M2 ERA5-Land puro | 2000-2018 | 512 | 0.36 | -17 | 25 | 0.80 |
| M3 coef. ERA5 × chuva SAB | 2000-2018 | 512 | 0.39 | -18 | 24 | 0.87 |

##### Por região hidrográfica (1981–2018, mediana)

| Região | Bacias | KGE M0 | Viés M0 (%) | KGE M1 | KGE M2 | KGE M3 | Viés M3 (%) |
|---|---|---|---|---|---|---|---|
| amazon | 22 | 0.33 | -46 | 0.42 | 0.66 | 0.70 | -2 |
| e_atlantic | 49 | 0.01 | -55 | -0.03 | 0.11 | 0.19 | -66 |
| eastern_ne_atlantic | 6 | -0.00 | -74 | 0.10 | -0.31 | -0.18 | -86 |
| paraguay | 2 | 0.06 | -70 | 0.47 | 0.56 | 0.54 | -32 |
| parana | 145 | 0.35 | -35 | 0.35 | 0.26 | 0.28 | -18 |
| parnaiba | 9 | -0.89 | +4 | -2.86 | -2.02 | -1.39 | +46 |
| s_atlantic | 41 | 0.48 | -30 | 0.49 | 0.63 | 0.70 | -15 |
| sao_francisco | 54 | -0.20 | -22 | -0.57 | 0.20 | 0.20 | -14 |
| se_atlantic | 83 | 0.34 | -38 | 0.35 | 0.13 | 0.19 | -10 |
| tocantins-araguaia | 33 | 0.20 | -52 | -0.04 | 0.05 | 0.02 | -2 |
| uruguay | 41 | 0.55 | -27 | 0.56 | 0.69 | 0.73 | -21 |
| western_ne_atlantic | 27 | 0.03 | +27 | -0.56 | -2.28 | -2.57 | +130 |

##### Regra de decisão (as quatro condições)

| Candidato | 1. KGE +0,10 (todo) | 2. melhora em ≥ 60% | 3. vale nas duas metades | 4. |viés| não piora | Passa? |
|---|---|---|---|---|---|
| M1 gravado | ❌ (-0.01) | ❌ (57%) | ❌ | ✅ | não |
| M2 ERA5-Land puro | ❌ (-0.04) | ❌ (52%) | ❌ | ✅ | não |
| M3 coef. ERA5 × chuva SAB | ❌ (-0.01) | ❌ (58%) | ❌ | ✅ | não |

##### Decisão

Nenhum candidato passou nas quatro condições: **o M0 fica**. O dicionário ganha o aviso quantitativo (KGE e viés do M0 por região, tabela acima).

### Método de 2026 em 2021–2025

Arquivo: `pesquisa/resultados_metodo_2026/RESULTADOS_A.md`

#### Parte A: o método de 2026 aplicado a 2021–2025 (anos com BR-DWGD)

Erro do método = rota ERA5 do motor V1.7 menos o que o banco entrega no mesmo mês (somas: % do total; médias: diferença na unidade). Em cada célula: o erro dos 5 anos juntos e, entre colchetes, o menor e o maior erro de um ano só. **Nas 8 primeiras linhas a referência é a observação (BR-DWGD)**; nas outras, o próprio ERA5 do histórico (mede só a emenda).

| Variável | Unid. | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|---|
| Chuva | % | -9.18 [-15.2 a -5.6] | -12.40 [-16.9 a -9.2] | -11.90 [-16.1 a -7.8] | -6.75 [-12.8 a -3.0] | -7.53 [-12.1 a +0.2] | -9.64 [-13.3 a -7.2] |
| Tmax | °C | +0.41 [+0.2 a +0.7] | -0.10 [-0.2 a +0.0] | +0.24 [+0.1 a +0.3] | +0.17 [+0.1 a +0.2] | +0.13 [-0.1 a +0.3] | +0.24 [+0.1 a +0.4] |
| Tmin | °C | -0.05 [-0.3 a +0.2] | -0.08 [-0.1 a -0.0] | -0.13 [-0.2 a -0.1] | -0.05 [-0.1 a -0.0] | -0.02 [-0.1 a +0.0] | -0.07 [-0.2 a +0.1] |
| Umidade relativa | p.p. | -0.32 [-0.9 a +0.6] | -2.13 [-2.9 a -1.6] | -0.41 [-0.9 a -0.0] | -1.28 [-1.4 a -1.1] | -1.80 [-2.0 a -1.5] | -0.88 [-1.2 a -0.5] |
| Déficit de pressão de vapor | kPa | +0.03 [-0.0 a +0.1] | +0.08 [+0.1 a +0.1] | +0.02 [+0.0 a +0.0] | +0.05 [+0.0 a +0.1] | +0.04 [+0.0 a +0.0] | +0.04 [+0.0 a +0.1] |
| ETo | % | +5.34 [+3.3 a +7.9] | +3.93 [+3.2 a +5.0] | +2.04 [+0.7 a +3.1] | +0.53 [+0.1 a +1.5] | +0.13 [-1.0 a +1.1] | +3.53 [+2.3 a +4.7] |
| Radiação solar | MJ/m²/dia | +0.80 [+0.6 a +1.2] | +0.64 [+0.4 a +0.9] | +0.44 [+0.2 a +0.6] | +0.19 [+0.0 a +0.5] | +0.35 [+0.2 a +0.6] | +0.60 [+0.5 a +0.8] |
| Vento | m/s | +0.12 [+0.0 a +0.2] | +0.23 [+0.2 a +0.2] | +0.01 [-0.0 a +0.0] | +0.01 [-0.0 a +0.0] | -0.07 [-0.2 a +0.0] | +0.09 [+0.0 a +0.1] |
| ET real | % | +4.82 [+4.0 a +5.2] | +1.71 [+1.3 a +2.0] | +2.08 [+1.9 a +2.3] | +1.09 [+0.9 a +1.3] | +2.01 [+1.2 a +2.9] | +3.31 [+2.7 a +3.5] |
| Transpiração | % | +2.03 [+1.7 a +2.4] | +0.04 [+0.0 a +0.1] | +0.33 [+0.2 a +0.5] | +0.09 [+0.1 a +0.1] | +0.59 [+0.4 a +0.8] | +1.17 [+1.0 a +1.4] |
| Escoamento superficial | % | -0.08 [-0.1 a -0.1] | -0.09 [-0.1 a -0.0] | -0.00 [-0.0 a +0.0] | -0.00 [-0.0 a +0.0] | -0.05 [-0.1 a -0.0] | -0.06 [-0.1 a -0.0] |
| Escoamento subsuperficial | % | -0.01 [-0.0 a -0.0] | -0.02 [-0.1 a +0.1] | -0.01 [-0.0 a +0.0] | -0.00 [-0.0 a +0.0] | +0.00 [-0.0 a +0.0] | -0.01 [-0.0 a -0.0] |
| Temperatura do solo | °C | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] |
| Temperatura da folha | °C | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] |
| Umidade do solo 0-5 cm | m³/m³ | +0.00 [-0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | -0.00 [-0.0 a +0.0] | +0.00 [+0.0 a +0.0] |
| Umidade do solo 0-100 cm | m³/m³ | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [+0.0 a +0.0] | +0.00 [-0.0 a +0.0] | +0.00 [+0.0 a +0.0] |

### 2026 × GLDAS-2.1

Arquivo: `pesquisa/resultados_metodo_2026/RESULTADOS_B.md`

#### Parte B: 2026 contra o GLDAS-2.1 (NASA), com 2022–2024 como régua

Meses 1 a 10 de cada ano (GLDAS até 2026-11-16; SAB ERA5 até 2026-11-15). Em cada célula: a diferença SAB − GLDAS em 2026 e, entre colchetes, a faixa da mesma diferença em 2022–2024 (quando o SAB é o BR-DWGD). ⚠️ = 2026 fora da faixa por mais que a tolerância (regra fixada antes de rodar).

| Variável | Unid. | Tol. | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|---|---|
| Chuva | % | 5.0 | +11.90 [+9.7 a +15.9] | ⚠️ -10.83 [+11.6 a +18.6] | ⚠️ -7.31 [+3.9 a +14.2] | +0.35 [-7.4 a +5.2] | +4.62 [+0.8 a +4.0] | +4.62 [+8.0 a +12.4] |
| Tmax | °C | 0.5 | +0.66 [+0.1 a +1.0] | +0.30 [+0.2 a +0.5] | +0.56 [+0.4 a +0.8] | +1.38 [+1.1 a +1.3] | +0.88 [+0.7 a +0.9] | +0.67 [+0.4 a +0.9] |
| Tmin | °C | 0.5 | +0.71 [+0.6 a +0.8] | +0.52 [+0.3 a +0.5] | -0.47 [-0.2 a -0.1] | -0.18 [+0.0 a +0.1] | +0.51 [+0.4 a +0.5] | +0.34 [+0.3 a +0.4] |
| Umidade relativa | p.p. | 3.0 | +5.74 [+2.8 a +6.3] | +2.55 [+4.5 a +5.2] | +8.01 [+5.3 a +7.2] | +1.50 [+0.9 a +2.6] | +0.24 [-0.6 a +1.4] | +4.72 [+3.2 a +5.4] |
| Déficit de pressão de vapor | kPa | 0.1 | -0.30 [-0.3 a -0.2] | -0.13 [-0.2 a -0.2] | -0.36 [-0.3 a -0.2] | -0.05 [-0.1 a -0.0] | -0.05 [-0.1 a -0.0] | -0.24 [-0.3 a -0.2] |
| ETo | % | 5.0 | -47.52 [-51.6 a -45.0] | -50.71 [-54.6 a -53.4] | -51.21 [-53.9 a -49.8] | -49.40 [-51.8 a -47.8] | -49.65 [-48.5 a -45.2] | -49.27 [-52.6 a -48.6] |
| Radiação solar | MJ/m²/dia | 0.5 | -1.08 [-3.3 a -0.6] | ⚠️ +0.19 [-2.4 a -1.2] | -0.67 [-2.7 a -0.7] | -1.12 [-2.0 a -0.4] | -0.96 [-1.9 a -0.2] | -0.77 [-2.8 a -0.7] |
| Vento | m/s | 0.2 | +0.01 [-0.2 a -0.1] | ⚠️ -0.33 [-0.6 a -0.6] | -0.27 [-0.3 a -0.2] | -0.40 [-0.4 a -0.4] | -0.26 [-0.2 a -0.1] | -0.17 [-0.3 a -0.3] |
| ET real | % | 5.0 | -19.28 [-24.3 a -20.3] | -13.01 [-9.9 a -6.3] | -16.98 [-16.4 a -12.0] | -7.52 [-9.1 a -5.8] | -8.07 [-14.6 a -5.8] | -16.27 [-18.1 a -15.6] |
| Transpiração | % | 5.0 | -12.00 [-11.9 a -2.3] | ⚠️ -22.03 [-15.1 a -12.8] | -8.48 [-6.2 a -1.5] | +1.77 [-3.2 a +3.1] | +7.23 [+4.2 a +14.6] | -10.01 [-8.3 a -3.4] |
| Escoamento superficial | % | 5.0 | ⚠️ +351.70 [+223.6 a +322.6] | +407.25 [+330.8 a +402.3] | +86.32 [+49.0 a +231.7] | ⚠️ +194.20 [+73.2 a +131.5] | ⚠️ +146.37 [+39.2 a +65.4] | ⚠️ +271.38 [+176.3 a +235.3] |
| Escoamento subsuperficial | % | 5.0 | ⚠️ -75.69 [-82.8 a -81.0] | -92.89 [-91.6 a -89.9] | -90.30 [-89.0 a -81.6] | -82.19 [-86.1 a -70.5] | ⚠️ -60.41 [-79.4 a -77.3] | -77.45 [-83.1 a -82.2] |
| Temperatura do solo | °C | 0.5 | ⚠️ +0.60 [+1.5 a +1.7] | +1.59 [+1.6 a +1.8] | ⚠️ +1.24 [+1.9 a +2.2] | +1.21 [+1.6 a +1.9] | +1.14 [+1.5 a +1.6] | ⚠️ +1.01 [+1.7 a +1.8] |
| Temperatura da folha | °C | 0.5 | ⚠️ +0.03 [+1.0 a +1.1] | +1.05 [+1.1 a +1.3] | ⚠️ +0.73 [+1.4 a +1.6] | +0.75 [+1.2 a +1.4] | +0.62 [+1.0 a +1.1] | ⚠️ +0.47 [+1.2 a +1.2] |
| Umidade do solo 0-5 cm | m³/m³ | 0.02 | +0.02 [-0.0 a +0.0] | -0.05 [-0.1 a -0.0] | -0.05 [-0.0 a -0.0] | -0.05 [-0.1 a -0.0] | +0.00 [-0.0 a -0.0] | -0.02 [-0.0 a -0.0] |
| Umidade do solo 0-100 cm | m³/m³ | 0.02 | +0.03 [+0.0 a +0.0] | -0.01 [-0.0 a -0.0] | -0.02 [-0.0 a +0.0] | -0.02 [-0.0 a -0.0] | +0.03 [+0.0 a +0.0] | +0.01 [-0.0 a +0.0] |

**Suspeitas em 2026:** Chuva no Nordeste; Chuva no Centro-Oeste; Radiação solar no Nordeste; Vento no Nordeste; Transpiração no Nordeste; Escoamento superficial no Norte; Escoamento superficial no Sudeste; Escoamento superficial no Sul; Escoamento superficial no Brasil; Escoamento subsuperficial no Norte; Escoamento subsuperficial no Sul; Temperatura do solo no Norte; Temperatura do solo no Centro-Oeste; Temperatura do solo no Brasil; Temperatura da folha no Norte; Temperatura da folha no Centro-Oeste; Temperatura da folha no Brasil

### Histórico por década × TerraClimate e CHIRPS

Arquivo: `pesquisa/resultados_historico/RESULTADOS.md`

#### O histórico do SAB década por década (1961–2025) contra TerraClimate e CHIRPS

Em cada célula: viés da década (somas: % do total; médias: diferença na unidade) / correlação das anomalias mensais. ⚠️ = degrau (regra fixada antes de rodar, no cabeçalho do `pesquisa/validar_historico.py`). A umidade do solo do TerraClimate é em mm: só a correlação vale.

##### Chuva (TerraClimate)

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | +6.0 / 0.70 | -4.2 / 0.99 | -2.6 / 0.89 | -1.5 / 0.92 | +0.3 / 0.97 | +2.4 / 0.83 |
| 1971-1980 | +0.4 / 0.82 | -4.4 / 1.00 | +1.1 / 0.84 | +2.1 / 0.93 | +2.1 / 0.96 | +0.3 / 0.93 |
| 1981-1990 | +3.7 / 0.87 | -2.2 / 1.00 | +0.7 / 0.86 | ⚠️ +5.6 / 0.96 | +7.4 / 0.94 | +2.9 / 0.93 |
| 1991-2000 | -0.9 / 0.80 | -0.3 / 0.94 | -4.5 / 0.69 | -0.1 / 0.84 | +4.5 / 0.92 | -1.1 / 0.82 |
| 2001-2010 | -2.3 / 0.75 | -4.5 / 0.96 | -3.8 / 0.80 | -2.8 / 0.89 | +3.2 / 0.94 | -2.5 / 0.84 |
| 2011-2020 | +1.6 / 0.78 | -2.9 / 0.93 | -2.8 / 0.69 | -1.1 / 0.87 | +6.8 / 0.90 | +0.5 / 0.81 |
| 2021-2025 | ⚠️ +11.7 / 0.95 | ⚠️ +10.4 / 0.96 | ⚠️ +10.8 / 0.93 | ⚠️ +5.9 / 0.98 | ⚠️ +16.6 / 0.98 | ⚠️ +11.2 / 0.94 |

##### Chuva (CHIRPS, desde 1981)

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | - | - | - | - | - | - |
| 1971-1980 | - | - | - | - | - | - |
| 1981-1990 | -1.0 / 0.96 | -0.5 / 1.00 | -1.1 / 0.98 | +1.4 / 0.98 | +2.2 / 0.99 | -0.5 / 0.97 |
| 1991-2000 | -1.8 / 0.97 | -0.9 / 0.99 | -0.7 / 0.98 | +0.4 / 0.99 | +2.2 / 0.99 | -1.0 / 0.97 |
| 2001-2010 | -3.0 / 0.96 | -2.5 / 0.99 | -2.1 / 0.99 | +0.7 / 0.99 | +0.2 / 0.99 | -2.3 / 0.97 |
| 2011-2020 | -3.6 / 0.89 | -5.7 / 0.96 | ⚠️ -7.4 / 0.90 | -3.2 / 0.95 | -1.1 / 0.95 | -4.3 / 0.87 |
| 2021-2025 | +0.2 / 0.93 | +3.9 / 0.98 | -5.3 / 0.90 | +1.3 / 0.97 | +4.1 / 0.99 | +0.0 / 0.93 |

##### Tmax

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | +0.0 / 0.77 | +0.8 / 0.53 | +0.4 / 0.68 | +1.2 / 0.88 | +0.8 / 0.94 | +0.4 / 0.80 |
| 1971-1980 | +0.1 / 0.78 | +0.5 / 0.75 | +0.4 / 0.82 | +0.7 / 0.77 | +0.5 / 0.89 | +0.3 / 0.79 |
| 1981-1990 | +0.2 / 0.89 | +0.7 / 0.94 | +0.6 / 0.87 | +0.9 / 0.83 | +0.6 / 0.86 | +0.5 / 0.91 |
| 1991-2000 | +0.3 / 0.92 | +0.9 / 0.95 | +0.7 / 0.93 | +1.1 / 0.84 | +0.7 / 0.88 | +0.6 / 0.94 |
| 2001-2010 | +0.6 / 0.87 | +1.1 / 0.93 | +0.8 / 0.85 | +1.1 / 0.94 | +0.6 / 0.91 | +0.8 / 0.89 |
| 2011-2020 | +0.5 / 0.87 | +1.3 / 0.90 | +0.8 / 0.82 | +1.0 / 0.84 | +0.6 / 0.90 | +0.8 / 0.87 |
| 2021-2025 | +0.6 / 0.97 | ⚠️ +1.5 / 0.90 | +1.1 / 0.91 | +1.5 / 0.96 | +0.8 / 0.92 | +1.0 / 0.96 |

##### Tmin

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | ⚠️ +0.1 / 0.61 | ⚠️ +0.4 / 0.11 | ⚠️ +0.4 / 0.38 | ⚠️ +0.9 / 0.83 | +0.6 / 0.95 | ⚠️ +0.3 / 0.60 |
| 1971-1980 | +0.8 / 0.60 | +1.3 / 0.44 | +1.2 / 0.72 | +1.5 / 0.74 | +1.2 / 0.97 | +1.1 / 0.76 |
| 1981-1990 | +0.7 / 0.71 | +1.0 / 0.67 | +1.2 / 0.73 | +1.3 / 0.72 | +1.3 / 0.88 | +0.9 / 0.81 |
| 1991-2000 | +0.7 / 0.64 | +0.9 / 0.70 | +1.1 / 0.74 | +1.4 / 0.75 | +1.1 / 0.93 | +0.9 / 0.83 |
| 2001-2010 | +1.1 / 0.76 | +1.1 / 0.53 | +1.2 / 0.65 | +1.5 / 0.62 | +0.9 / 0.97 | +1.2 / 0.76 |
| 2011-2020 | +0.8 / 0.72 | +1.0 / 0.66 | +1.2 / 0.63 | +1.3 / 0.71 | +0.9 / 0.93 | +1.0 / 0.79 |
| 2021-2025 | +0.9 / 0.85 | +1.2 / 0.75 | +1.2 / 0.83 | +1.5 / 0.85 | +1.1 / 0.94 | +1.1 / 0.91 |

##### VPD

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | -0.1 / 0.55 | ⚠️ -0.1 / 0.21 | -0.1 / 0.23 | +0.0 / 0.68 | -0.1 / 0.71 | -0.1 / 0.49 |
| 1971-1980 | -0.2 / 0.57 | -0.1 / 0.46 | -0.1 / 0.65 | -0.1 / 0.69 | -0.1 / 0.72 | -0.1 / 0.63 |
| 1981-1990 | -0.1 / 0.24 | -0.0 / 0.77 | -0.1 / 0.55 | -0.0 / 0.59 | -0.1 / 0.66 | -0.1 / 0.52 |
| 1991-2000 | -0.2 / 0.73 | +0.0 / 0.68 | -0.1 / 0.65 | +0.0 / 0.57 | -0.0 / 0.67 | -0.1 / 0.75 |
| 2001-2010 | ⚠️ -0.0 / 0.35 | +0.1 / 0.60 | ⚠️ +0.0 / 0.35 | ⚠️ +0.1 / 0.62 | -0.0 / 0.65 | ⚠️ +0.0 / 0.26 |
| 2011-2020 | ⚠️ -0.0 / 0.62 | +0.1 / 0.71 | ⚠️ +0.0 / 0.71 | +0.1 / 0.59 | -0.0 / 0.74 | ⚠️ +0.0 / 0.63 |
| 2021-2025 | -0.1 / 0.98 | +0.0 / 0.95 | -0.0 / 0.90 | +0.0 / 0.98 | -0.1 / 0.98 | -0.1 / 0.97 |

##### Radiação

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | ⚠️ +2.6 / 0.01 | ⚠️ +2.5 / 0.54 | ⚠️ +3.0 / 0.28 | ⚠️ +2.6 / 0.52 | +1.3 / 0.58 | ⚠️ +2.6 / 0.32 |
| 1971-1980 | +1.8 / 0.00 | ⚠️ +2.1 / 0.33 | +2.2 / 0.28 | ⚠️ +2.4 / 0.37 | ⚠️ +1.5 / 0.40 | +2.0 / 0.09 |
| 1981-1990 | +1.3 / 0.55 | +1.8 / 0.89 | +1.8 / 0.60 | +1.8 / 0.91 | +0.8 / 0.74 | +1.5 / 0.67 |
| 1991-2000 | +1.6 / 0.47 | +1.8 / 0.81 | +2.0 / 0.72 | +1.7 / 0.86 | +1.3 / 0.84 | +1.7 / 0.68 |
| 2001-2010 | ⚠️ +2.6 / 0.60 | +1.4 / 0.86 | +1.8 / 0.60 | +1.8 / 0.91 | +1.2 / 0.76 | +2.0 / 0.71 |
| 2011-2020 | +2.1 / 0.56 | +1.8 / 0.93 | +2.1 / 0.84 | +1.9 / 0.94 | +1.0 / 0.92 | +2.0 / 0.78 |
| 2021-2025 | ⚠️ +1.1 / 0.42 | ⚠️ +1.0 / 0.80 | +1.5 / 0.73 | +1.7 / 0.83 | +0.9 / 0.76 | ⚠️ +1.2 / 0.58 |

##### Vento

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | +0.1 / 0.35 | +0.5 / 0.68 | -0.1 / 0.83 | -0.1 / 0.31 | ⚠️ -0.4 / 0.73 | +0.1 / 0.75 |
| 1971-1980 | +0.1 / 0.39 | ⚠️ +0.8 / 0.05 | -0.2 / 0.26 | +0.0 / 0.37 | ⚠️ -0.2 / 0.24 | ⚠️ +0.1 / -0.12 |
| 1981-1990 | +0.1 / 0.19 | +0.6 / 0.60 | -0.2 / 0.43 | +0.1 / 0.81 | -0.3 / 0.52 | +0.1 / 0.56 |
| 1991-2000 | +0.1 / 0.39 | +0.6 / 0.73 | -0.3 / 0.65 | -0.0 / 0.66 | -0.3 / 0.79 | +0.1 / 0.56 |
| 2001-2010 | -0.1 / 0.39 | +0.5 / 0.82 | -0.1 / 0.61 | -0.0 / 0.66 | -0.1 / 0.50 | +0.0 / 0.78 |
| 2011-2020 | ⚠️ -0.2 / 0.62 | ⚠️ +0.3 / 0.81 | -0.3 / 0.71 | -0.0 / 0.81 | -0.1 / 0.72 | -0.1 / 0.81 |
| 2021-2025 | ⚠️ -0.2 / 0.33 | ⚠️ +0.2 / 0.82 | -0.3 / 0.78 | -0.1 / 0.75 | -0.1 / 0.73 | -0.1 / 0.70 |

##### ETo

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | +12.5 / 0.30 | +16.3 / 0.63 | ⚠️ +10.6 / 0.47 | +13.4 / 0.60 | +0.9 / 0.72 | +12.2 / 0.64 |
| 1971-1980 | +7.7 / 0.34 | ⚠️ +19.6 / 0.33 | +5.9 / 0.55 | +11.4 / 0.54 | +2.6 / 0.69 | ⚠️ +9.7 / 0.47 |
| 1981-1990 | +6.2 / 0.64 | +16.4 / 0.87 | +5.0 / 0.70 | +10.4 / 0.93 | +0.3 / 0.79 | +8.1 / 0.80 |
| 1991-2000 | +7.3 / 0.67 | +17.1 / 0.82 | +5.0 / 0.79 | +9.5 / 0.90 | +2.8 / 0.88 | +8.8 / 0.81 |
| 2001-2010 | ⚠️ +14.0 / 0.72 | +15.3 / 0.90 | +8.5 / 0.74 | +11.6 / 0.93 | +3.3 / 0.84 | +12.2 / 0.85 |
| 2011-2020 | +10.4 / 0.75 | +15.8 / 0.93 | +8.1 / 0.87 | +12.2 / 0.92 | +3.4 / 0.91 | +10.8 / 0.87 |
| 2021-2025 | +3.3 / 0.79 | ⚠️ +10.4 / 0.89 | +3.6 / 0.88 | +9.5 / 0.90 | +1.6 / 0.90 | +5.3 / 0.88 |

##### ET real

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | +6.8 / 0.37 | -4.1 / 0.59 | +7.2 / 0.31 | +8.7 / 0.50 | -0.5 / -0.21 | +4.9 / 0.57 |
| 1971-1980 | +6.9 / 0.37 | +1.6 / 0.64 | +6.6 / 0.47 | +7.3 / 0.38 | +0.4 / 0.00 | +5.6 / 0.53 |
| 1981-1990 | +7.2 / 0.56 | ⚠️ +5.3 / 0.72 | +9.3 / 0.67 | +12.2 / 0.38 | +2.0 / 0.04 | +7.5 / 0.65 |
| 1991-2000 | +8.1 / 0.52 | +3.2 / 0.68 | +7.5 / 0.71 | +9.9 / 0.54 | +2.2 / 0.00 | +7.0 / 0.67 |
| 2001-2010 | +12.6 / 0.51 | -3.3 / 0.67 | +6.5 / 0.62 | +8.0 / 0.64 | +3.3 / 0.15 | +7.9 / 0.66 |
| 2011-2020 | +10.9 / 0.64 | -1.2 / 0.82 | +9.5 / 0.72 | +8.4 / 0.43 | +3.8 / 0.25 | +8.2 / 0.72 |
| 2021-2025 | +8.7 / 0.90 | +0.0 / 0.82 | +9.8 / 0.83 | +12.9 / 0.38 | ⚠️ +9.1 / 0.22 | +8.1 / 0.88 |

##### Umidade do solo 0-100 cm

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | ⚠️ -206.3 / 0.47 | -133.0 / 0.82 | -123.7 / 0.32 | -81.3 / 0.45 | -43.9 / 0.50 | -151.4 / 0.57 |
| 1971-1980 | -217.1 / 0.74 | -137.9 / 0.75 | -132.4 / 0.51 | -87.2 / 0.63 | -46.6 / 0.75 | -159.6 / 0.68 |
| 1981-1990 | -211.3 / 0.72 | -124.3 / 0.89 | -130.3 / 0.64 | -79.6 / 0.74 | -45.2 / 0.71 | -153.2 / 0.68 |
| 1991-2000 | -207.3 / 0.79 | -115.1 / 0.87 | -129.4 / 0.61 | -82.3 / 0.66 | -46.7 / 0.71 | -150.0 / 0.76 |
| 2001-2010 | -206.5 / 0.74 | -120.4 / 0.80 | -123.7 / 0.62 | -83.3 / 0.79 | -46.4 / 0.76 | -149.6 / 0.70 |
| 2011-2020 | -203.2 / 0.87 | -108.9 / 0.79 | -120.6 / 0.81 | -72.0 / 0.64 | -45.3 / 0.72 | -144.1 / 0.80 |
| 2021-2025 | -185.0 / 0.98 | -112.8 / 0.88 | -103.8 / 0.90 | -69.1 / 0.85 | -40.4 / 0.78 | -132.9 / 0.98 |

##### Escoamento total

| Década | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| 1961-1970 | ⚠️ -50.5 / 0.32 | ⚠️ -49.7 / 0.73 | ⚠️ -30.7 / 0.13 | ⚠️ -32.5 / 0.41 | -0.0 / 0.66 | -43.8 / 0.18 |
| 1971-1980 | -43.3 / 0.55 | ⚠️ -27.2 / 0.87 | -59.8 / 0.53 | -33.8 / 0.82 | +2.8 / 0.79 | -42.0 / 0.62 |
| 1981-1990 | -41.7 / 0.64 | -37.7 / 0.95 | ⚠️ -49.8 / 0.68 | ⚠️ -19.1 / 0.89 | ⚠️ +7.1 / 0.84 | -38.6 / 0.72 |
| 1991-2000 | -43.3 / 0.68 | ⚠️ -22.8 / 0.84 | -53.7 / 0.68 | ⚠️ -25.6 / 0.68 | ⚠️ +8.9 / 0.82 | -40.0 / 0.65 |
| 2001-2010 | -45.5 / 0.60 | ⚠️ -29.8 / 0.85 | -61.3 / 0.66 | ⚠️ -46.1 / 0.79 | ⚠️ -9.6 / 0.83 | -45.3 / 0.56 |
| 2011-2020 | -40.5 / 0.69 | -37.3 / 0.82 | -60.2 / 0.66 | ⚠️ -44.3 / 0.75 | ⚠️ -9.7 / 0.85 | -42.0 / 0.65 |
| 2021-2025 | -40.1 / 0.84 | -40.1 / 0.89 | -57.9 / 0.81 | ⚠️ -47.9 / 0.90 | ⚠️ -10.1 / 0.90 | -41.0 / 0.79 |

##### Degraus encontrados

Chuva (TerraClimate), Norte, 2021-2025; Chuva (TerraClimate), Nordeste, 2021-2025; Chuva (TerraClimate), Centro-Oeste, 2021-2025; Chuva (TerraClimate), Sudeste, 1981-1990; Chuva (TerraClimate), Sudeste, 2021-2025; Chuva (TerraClimate), Sul, 2021-2025; Chuva (TerraClimate), Brasil, 2021-2025; Chuva (CHIRPS, desde 1981), Centro-Oeste, 2011-2020; Tmax, Nordeste, 2021-2025; Tmin, Norte, 1961-1970; Tmin, Nordeste, 1961-1970; Tmin, Centro-Oeste, 1961-1970; Tmin, Sudeste, 1961-1970; Tmin, Brasil, 1961-1970; VPD, Norte, 2001-2010; VPD, Norte, 2011-2020; VPD, Nordeste, 1961-1970; VPD, Centro-Oeste, 2001-2010; VPD, Centro-Oeste, 2011-2020; VPD, Sudeste, 2001-2010; VPD, Brasil, 2001-2010; VPD, Brasil, 2011-2020; Radiação, Norte, 1961-1970; Radiação, Norte, 2001-2010; Radiação, Norte, 2021-2025; Radiação, Nordeste, 1961-1970; Radiação, Nordeste, 1971-1980; Radiação, Nordeste, 2021-2025; Radiação, Centro-Oeste, 1961-1970; Radiação, Sudeste, 1961-1970; Radiação, Sudeste, 1971-1980; Radiação, Sul, 1971-1980; Radiação, Brasil, 1961-1970; Radiação, Brasil, 2021-2025; Vento, Norte, 2011-2020; Vento, Norte, 2021-2025; Vento, Nordeste, 1971-1980; Vento, Nordeste, 2011-2020; Vento, Nordeste, 2021-2025; Vento, Sul, 1961-1970; Vento, Sul, 1971-1980; Vento, Brasil, 1971-1980; ETo, Norte, 2001-2010; ETo, Nordeste, 1971-1980; ETo, Nordeste, 2021-2025; ETo, Centro-Oeste, 1961-1970; ETo, Brasil, 1971-1980; ET real, Nordeste, 1981-1990; ET real, Sul, 2021-2025; Umidade do solo 0-100 cm, Norte, 1961-1970; Escoamento total, Norte, 1961-1970; Escoamento total, Nordeste, 1961-1970; Escoamento total, Nordeste, 1971-1980; Escoamento total, Nordeste, 1991-2000; Escoamento total, Nordeste, 2001-2010; Escoamento total, Centro-Oeste, 1961-1970; Escoamento total, Centro-Oeste, 1981-1990; Escoamento total, Sudeste, 1961-1970; Escoamento total, Sudeste, 1981-1990; Escoamento total, Sudeste, 1991-2000; Escoamento total, Sudeste, 2001-2010; Escoamento total, Sudeste, 2011-2020; Escoamento total, Sudeste, 2021-2025; Escoamento total, Sul, 1981-1990; Escoamento total, Sul, 1991-2000; Escoamento total, Sul, 2001-2010; Escoamento total, Sul, 2011-2020; Escoamento total, Sul, 2021-2025

### Tudo por mês do ano

Arquivo: `pesquisa/RESULTADOS_POR_MES.md`

(ainda não rodou)

### Sensibilidade à resolução

Arquivo: `pesquisa/resultados_resolucao/RESULTADOS.md`

(ainda não rodou)

### Correção dos dias ERA5 (fase 1)

Arquivo: `pesquisa/resultados_correcao_era5/RESULTADOS.md`

#### Correção da chuva, da radiação e da ETo nos dias ERA5: teste fora da amostra

Protocolo aprovado e congelado antes de rodar (`pesquisa/PROTOCOLO_CORRECAO_ERA5_2026.md`, com a emenda 1: extremos em todos os pixels). Cada ano de teste é calibrado só com os anos anteriores. Referência: o que o banco entrega (BR-DWGD no núcleo), pixels entregues. Só leitura: nada foi gravado no Earth Engine.

Conferência da receita (média 1986-2025 recalculada × `SICSB_1986_2025`, janeiro e julho, 6 regiões, chuva e radiação): maior diferença 1.55% (limite 2%).

##### Chuva: |viés anual| (mediana dos anos de teste) e r_anomalias

| Método | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil | Mediana das 5 |
|---|---|---|---|---|---|---|---|
| C0 | 6.8% (r 0.89) | 8.7% (r 0.98) | 9.8% (r 0.93) | 6.3% (r 0.98) | 8.4% (r 0.96) | 7.6% (r 0.89) | 8.39% |
| C1 | 6.3% (r 0.89) | 6.4% (r 0.98) | 7.5% (r 0.93) | 3.6% (r 0.98) | 3.1% (r 0.95) | 6.4% (r 0.89) | 6.28% |
| C2 | 6.6% (r 0.89) | 7.1% (r 0.98) | 9.2% (r 0.93) | 3.9% (r 0.98) | 4.2% (r 0.95) | 6.7% (r 0.89) | 6.59% |
| C3 | 5.5% (r 0.89) | 4.3% (r 0.98) | 5.7% (r 0.93) | 4.0% (r 0.98) | 2.6% (r 0.95) | 4.6% (r 0.90) | 4.28% |

###### Viés anual da chuva no Brasil (%)

| Ano | C0 | C1 | C2 | C3 |
|---|---|---|---|---|
| 2016 | +2.8 | +4.6 | +4.7 | +3.8 |
| 2017 | -2.2 | -2.2 | -1.4 | -1.9 |
| 2018 | -3.5 | -2.9 | -2.5 | -2.9 |
| 2019 | -7.1 | -6.5 | -6.2 | -6.2 |
| 2020 | -7.8 | -7.0 | -7.2 | -6.5 |
| 2021 | -8.6 | -7.2 | -7.8 | -5.4 |
| 2022 | -8.6 | -6.3 | -7.4 | -3.4 |
| 2023 | -13.6 | -11.1 | -12.3 | -8.1 |
| 2024 | -13.6 | -10.7 | -12.3 | -6.2 |
| 2025 | -7.3 | -2.6 | -4.7 | +3.1 |

##### Dias de chuva e maior chuva do mês, em todos os pixels entregues

Em cada célula: fração de dias com chuva (%) / erro do Rx1day (%). BR-DWGD: só a fração.

| Método | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| BR-DWGD | 64.4 | 29.7 | 41.4 | 31.7 | 36.1 | 48.0 |
| C0 | 64.1 / 48.6 | 33.3 / 53.0 | 42.3 / 44.6 | 34.1 / 43.7 | 38.5 / 39.0 | 49.1 / 46.9 |
| C1 | 64.8 / 48.8 | 33.5 / 54.0 | 42.7 / 45.4 | 34.6 / 44.5 | 39.1 / 39.9 | 49.7 / 47.5 |
| C2 | 64.7 / 48.6 | 33.4 / 53.6 | 42.7 / 45.0 | 34.6 / 44.3 | 39.0 / 39.6 | 49.6 / 47.2 |
| C3 | 64.9 / 49.3 | 33.9 / 54.0 | 43.0 / 45.1 | 34.9 / 44.1 | 39.2 / 39.5 | 49.9 / 47.6 |

##### Radiação e ETo: viés nos meses de teste

| Método | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Brasil |
|---|---|---|---|---|---|---|
| C0 | +0.55 MJ / +3.4% | +0.47 MJ / +2.2% | +0.41 MJ / +1.6% | +0.12 MJ / +0.0% | +0.48 MJ / +0.0% | +0.45 MJ / +2.2% |
| C1 | +0.54 MJ / +3.4% | +0.47 MJ / +2.1% | +0.38 MJ / +1.5% | +0.25 MJ / +0.6% | +0.45 MJ / -0.0% | +0.46 MJ / +2.2% |
| C2 | +0.66 MJ / +3.9% | +0.53 MJ / +2.3% | +0.42 MJ / +1.7% | +0.23 MJ / +0.5% | +0.48 MJ / +0.1% | +0.53 MJ / +2.5% |
| C3 | +0.32 MJ / +2.4% | +0.24 MJ / +1.4% | +0.21 MJ / +0.9% | +0.11 MJ / +0.1% | +0.15 MJ / -1.2% | +0.25 MJ / +1.4% |

##### Percentil 99 diário em 1500 pixels A (5.479.500 pixel-dias de 2016-2025)

Fração de dias com chuva no BR-DWGD nesses pixels: 40.8%.

| Método | Fração de dias com chuva (%) | Erro do percentil 99 |
|---|---|---|
| C0 | 42.9 | 16.8% |
| C1 | 43.3 | 13.7% |
| C2 | 43.3 | 14.3% |
| C3 | 43.6 | 13.8% |

##### Decisão (regra fixada antes)

###### Chuva

| Método | 1. mediana cai >= 3 p.p. | 2. Brasil melhora em >= 7 de 10 anos | 3. r_anom não cai > 0,02 | 4a. dias de chuva (todas as regiões) | 4b. Rx1day (todas as regiões) | 4c. p99 | Passa? |
|---|---|---|---|---|---|---|---|
| C1 | ❌ +2.11 p.p. | ✅ 9 | ✅ maior queda +0.003 | ✅ pior região +0.57 p.p. além do C0 | ✅ pior região +2.2% | ✅ 13.7% (C0 16.8%) | ❌ |
| C2 | ❌ +1.80 p.p. | ✅ 9 | ✅ maior queda +0.004 | ✅ pior região +0.50 p.p. além do C0 | ✅ pior região +1.5% | ✅ 14.3% (C0 16.8%) | ❌ |
| C3 | ✅ +4.11 p.p. | ✅ 9 | ✅ maior queda +0.003 | ✅ pior região +0.76 p.p. além do C0 | ✅ pior região +1.8% | ✅ 13.8% (C0 16.8%) | ✅ |

**Chuva: troca para C3.**

###### Radiação e ETo

| Método | |viés| da radiação no Brasil cai (MJ) | |viés| da ETo no Brasil cai (p.p.) | pior região (MJ / p.p.) | Passa? |
|---|---|---|---|---|
| C1 | -0.00 | -0.03 | +0.13 / +0.51 | ❌ |
| C2 | -0.08 | -0.33 | +0.11 / +0.53 | ❌ |
| C3 | +0.21 | +0.79 | -0.01 / +1.10 | ❌ |

**Radiação e ETo: nenhum método passou; o C0 (atual) fica.**

Nada é gravado por este teste. Se algum método passou, o próximo passo (com aprovação) é o motor em simulação (05a), a prévia de 2026 e a K16; uma janela de anos exige um asset novo (escrita, aprovação separada).

##### Só relatado (fora da regra): 2026 × CHIRPS

Meses 1 a 9; viés do total do período contra o CHIRPS (%). Régua: 2024, quando o SAB é o BR-DWGD. Método vencedor na chuva: C3.

| Região | 2024 (régua) | 2026 gravado | 2026 C0 | 2026 C1 | 2026 C2 | 2026 C3 |
|---|---|---|---|---|---|---|
| Norte | +2.4 | -1.2 | -1.3 | +3.5 | +0.8 | +7.1 |
| Nordeste | +6.6 | -15.6 | -15.9 | -10.8 | -12.7 | -4.1 |
| Centro-Oeste | -1.4 | -21.3 | -21.3 | -15.2 | -17.9 | -10.0 |
| Sudeste | -1.1 | -2.9 | -2.9 | +3.3 | +1.7 | +5.6 |
| Sul | +3.8 | +4.1 | +4.4 | +13.4 | +11.5 | +15.5 |
| Brasil | +2.3 | -5.8 | -5.9 | -0.4 | -2.9 | +3.6 |

### Fase 2, M1-C3R

Arquivo: `pesquisa/resultados_fase2/RESULTADOS_M1_C3R.md`

#### Fase 2, M1-C3R: a razão do C3 só onde o viés é consistente

Protocolo `pesquisa/PROTOCOLO_CORRECAO_FASE2.md` (congelado no commit 9a12309 antes de rodar). Sem Earth Engine: os dados da fase 1. Base de comparação: o C3 (a V1.8).

Razão aplicada em 312 de 600 combinações ano-alvo × mês × região (52%). Pesos do Brasil (área): Norte 0.443, Nordeste 0.180, Centro-Oeste 0.192, Sudeste 0.113, Sul 0.072 (conferência no C3: erro máx. 0.00%).

| Método | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | Mediana das 5 |
|---|---|---|---|---|---|---|
| C0 | 6.8% (r 0.89) | 8.7% (r 0.98) | 9.8% (r 0.93) | 6.3% (r 0.98) | 8.4% (r 0.96) | 8.39% |
| C3 | 5.5% (r 0.89) | 4.3% (r 0.98) | 5.7% (r 0.93) | 4.0% (r 0.98) | 2.6% (r 0.95) | 4.28% |
| C3R | 5.1% (r 0.87) | 5.3% (r 0.98) | 5.7% (r 0.93) | 3.8% (r 0.97) | 4.2% (r 0.95) | 5.09% |

| Método | Dias de chuva: afastamento somado (p.p.) | p99 (1.500 pixels) |
|---|---|---|
| C0 | 9.54 | 16.8% |
| C3 | 12.56 | 13.8% |
| C3R | 12.00 | 14.1% |

##### Regra (contra o C3)

1. mediana não piora > 0,5 p.p.: ❌ (+0.80 p.p.)
2. dias de chuva −20% (+4.5%) ou pior região (Centro-Oeste) −2 p.p. (+0.09 p.p.): ❌
3. r_anomalias não cai > 0,02: ❌ (maior queda +0.022)
4. Rx1day e p99 não crescem > 5%: ✅

**M1-C3R: não passa; o C3 (V1.8) fica.**

##### Só relato: 2026 × CHIRPS (jan–set, viés do total, %)

| Região | 2024 (régua) | 2026 C0 (V1.7) | 2026 C3 (V1.8) | 2026 C3R |
|---|---|---|---|---|
| Norte | +2.4 | -1.3 | +7.1 | +6.0 |
| Nordeste | +6.6 | -15.9 | -4.1 | -4.1 |
| Centro-Oeste | -1.4 | -21.3 | -10.0 | -10.0 |
| Sudeste | -1.1 | -2.9 | +5.6 | +5.3 |
| Sul | +3.8 | +4.4 | +15.5 | +11.6 |

### Fase 2, leva 1

Arquivo: `pesquisa/resultados_fase2/RESULTADOS_LEVA1.md`

(ainda não rodou)

### Fase 2, leva 2

Arquivo: `pesquisa/resultados_fase2/RESULTADOS_LEVA2.md`

#### Fase 2, leva 2: M2-R2 (quantis da radiação) e M3-T1 (janela de 10 anos)

Protocolo `pesquisa/PROTOCOLO_CORRECAO_FASE2.md` (congelado antes de rodar). Só leitura. Nada é gravado sem autorização do responsável.

##### M2-R2. Radiação e ETo

| Região | V1.7: radiação / ETo | R2: radiação / ETo |
|---|---|---|
| Norte | +0.55 MJ / +3.4% | +0.31 MJ / +2.3% |
| Nordeste | +0.47 MJ / +2.2% | +0.23 MJ / +1.4% |
| Centro-Oeste | +0.41 MJ / +1.6% | +0.20 MJ / +0.8% |
| Sudeste | +0.12 MJ / +0.0% | +0.13 MJ / +0.1% |
| Sul | +0.48 MJ / +0.0% | +0.27 MJ / -0.7% |
| Brasil | +0.45 MJ / +2.2% | +0.25 MJ / +1.4% |

R2: radiação no Brasil +0.21 MJ (≥ 0,2) · ETo +0.82 p.p. (≥ 1) · pior região +0.01 MJ / +0.68 p.p. · r_anom +0.039 → **❌ não passa; a V1.7 fica**

##### M3-T1. Tmax, Tmin, VPD e vento

| Variável | V1.7: viés Brasil | T1: viés Brasil | Pior região (piora) | r_anom (maior queda) | Passa? |
|---|---|---|---|---|---|
| tmax_C | +0.157 | +0.141 | -0.033 | +0.008 | ❌ |
| tmin_C | -0.034 | +0.013 | +0.001 | +0.017 | ❌ |
| vpd | +0.008 | +0.009 | +0.012 | +0.004 | ❌ |
| u2 | +0.067 | +0.040 | +0.027 | +0.045 | ❌ |

### Fase 2, M5 (ajuste do histórico)

Arquivo: `pesquisa/resultados_fase2/RESULTADOS_M5.md`

#### Fase 2, M5: ajuste dos degraus confirmados do histórico (teste, só leitura)

Protocolo `pesquisa/PROTOCOLO_CORRECAO_FASE2.md` (M5 e emenda 1). Detalhes de implementação no cabeçalho de `pesquisa/fase2_m5.py`. Ajuste: × fator (chuva, vento, radiação, somas) ou + diferença (temperaturas, UR, VPD). **Passa** = a década deixa de ser suspeita nas referências que a marcaram e nenhuma outra década passa a ser, em nenhuma fonte. Nada é gravado: o que passa vai ao responsável (correção só na leitura, com K16).

| Variável | Região | Década | Referências | Ajuste | Some nas refs? | Novas décadas suspeitas | Passa? | Nota |
|---|---|---|---|---|---|---|---|---|
| Umidade relativa | Nordeste | 1961-1970 | ERA5-Land, GLDAS | -4.677 | sim | 2001-2010 (gldas20) | ❌ |  |
| ETo | Nordeste | 1971-1980 | GLDAS, TerraClimate | × 0.963 | não | - | ❌ |  |
| ETo | Norte | 2001-2010 | GLDAS, TerraClimate | × 0.921 | sim | 1961-1970 (terraclimate) | ❌ |  |
| ET real | Sudeste | 2001-2010 | GLDAS, MOD16 | × 0.921 | sim | - | ✅ | variável do modelo: só relato (M4) |
| Chuva | Brasil | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate | × 0.890 | sim | - | ✅ |  |
| Chuva | Centro-Oeste | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate | × 0.899 | sim | - | ✅ |  |
| Chuva | Nordeste | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate | × 0.849 | sim | - | ✅ |  |
| Chuva | Norte | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate | × 0.884 | sim | 1961-1970 (terraclimate) | ❌ |  |
| Chuva | Sudeste | 1981-1990 | GLDAS, TerraClimate | × 0.958 | sim | - | ✅ |  |
| Chuva | Sudeste | 2021-2025 | ERA5-Land, TerraClimate | × 0.949 | sim | - | ✅ |  |
| Chuva | Sul | 2011-2020 | ERA5-Land, GLDAS | × 0.972 | não | - | ❌ |  |
| Chuva | Sul | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate | × 0.937 | sim | - | ✅ |  |
| Radiação | Brasil | 2021-2025 | ERA5-Land, GLDAS, TerraClimate | × 1.039 | sim | - | ✅ |  |
| Radiação | Centro-Oeste | 1961-1970 | ERA5-Land, TerraClimate | × 0.957 | não | - | ❌ |  |
| Radiação | Centro-Oeste | 2021-2025 | ERA5-Land, GLDAS | × 1.027 | não | - | ❌ |  |
| Radiação | Nordeste | 2021-2025 | ERA5-Land, GLDAS, TerraClimate | × 1.040 | sim | - | ✅ |  |
| Radiação | Norte | 2001-2010 | GLDAS, TerraClimate | × 0.954 | sim | 1961-1970 (era5); 1971-1980 (era5) | ❌ |  |
| Radiação | Norte | 2021-2025 | ERA5-Land, TerraClimate | × 1.063 | sim | 1981-1990 (terraclimate); 1991-2000 (terraclimate); 2011-2020 (gldas21) | ❌ |  |
| Escoamento total | Centro-Oeste | 1961-1970 | GLDAS, TerraClimate | × 0.557 | sim | 1981-1990 (gldas20); 1991-2000 (gldas20); 1991-2000 (terraclimate) | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Nordeste | 1961-1970 | GLDAS, TerraClimate | × 1.344 | não | 1981-1990 (gldas20); 1981-1990 (terraclimate); 2021-2025 (terraclimate) | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Nordeste | 1971-1980 | GLDAS, TerraClimate | × 0.808 | sim | 2001-2010 (gldas20) | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Nordeste | 1991-2000 | GLDAS, TerraClimate | × 0.878 | não | - | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Norte | 1961-1970 | GLDAS, TerraClimate | × 1.112 | sim | - | ✅ | variável do modelo: só relato (M4) |
| Escoamento total | Sudeste | 1961-1970 | GLDAS, TerraClimate | × 0.950 | não | - | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Sudeste | 1981-1990 | GLDAS, TerraClimate | × 0.895 | não | 1991-2000 (gldas20) | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Sudeste | 2001-2010 | GLDAS, TerraClimate | × 1.159 | sim | - | ✅ | variável do modelo: só relato (M4) |
| Escoamento total | Sudeste | 2011-2020 | GLDAS, TerraClimate | × 1.241 | não | - | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Sudeste | 2021-2025 | GLDAS, TerraClimate | × 0.801 | não | - | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Sul | 1991-2000 | GLDAS, TerraClimate | × 0.912 | sim | 1961-1970 (gldas20); 1981-1990 (gldas20) | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Sul | 2001-2010 | GLDAS, TerraClimate | × 1.110 | sim | 1971-1980 (gldas20); 2011-2020 (gldas20); 2011-2020 (gldas21) | ❌ | variável do modelo: só relato (M4) |
| Escoamento total | Sul | 2021-2025 | GLDAS, TerraClimate | × 0.954 | não | - | ❌ | variável do modelo: só relato (M4) |
| Tmin | Brasil | 1961-1970 | ERA5-Land, GLDAS, TerraClimate | +0.715 | sim | - | ✅ |  |
| Tmin | Centro-Oeste | 1961-1970 | ERA5-Land, TerraClimate | +0.639 | não | - | ❌ |  |
| Tmin | Nordeste | 1961-1970 | ERA5-Land, GLDAS, TerraClimate | +0.882 | não | - | ❌ |  |
| Tmin | Norte | 1961-1970 | ERA5-Land, GLDAS, TerraClimate | +0.776 | não | - | ❌ |  |
| Tmin | Sul | 1961-1970 | ERA5-Land, GLDAS | +0.572 | sim | - | ✅ |  |
| Vento | Nordeste | 1971-1980 | ERA5-Land, TerraClimate | × 0.852 | não | 1981-1990 (gldas20) | ❌ |  |
| Vento | Nordeste | 2011-2020 | ERA5-Land, TerraClimate | × 1.045 | sim | - | ✅ |  |
| Vento | Nordeste | 2021-2025 | ERA5-Land, TerraClimate | × 1.058 | não | 2011-2020 (gldas21) | ❌ |  |
| Vento | Sul | 1961-1970 | ERA5-Land, TerraClimate | × 1.182 | sim | - | ✅ |  |
| VPD | Brasil | 2001-2010 | GLDAS, TerraClimate | -0.083 | sim | - | ✅ |  |
| VPD | Brasil | 2011-2020 | GLDAS, TerraClimate | -0.061 | sim | - | ✅ |  |
| VPD | Centro-Oeste | 2001-2010 | GLDAS, TerraClimate | -0.142 | sim | - | ✅ |  |
| VPD | Centro-Oeste | 2011-2020 | GLDAS, TerraClimate | -0.069 | sim | - | ✅ |  |
| VPD | Nordeste | 1961-1970 | ERA5-Land, GLDAS, TerraClimate | +0.129 | sim | - | ✅ |  |
| VPD | Norte | 2001-2010 | GLDAS, TerraClimate | -0.118 | sim | - | ✅ |  |
| VPD | Norte | 2011-2020 | GLDAS, TerraClimate | -0.050 | sim | - | ✅ |  |
| VPD | Sudeste | 2001-2010 | GLDAS, TerraClimate | -0.085 | sim | - | ✅ |  |

**Passaram (variáveis do BR-DWGD): 20 de 34.** Chuva Brasil 2021-2025; Chuva Centro-Oeste 2021-2025; Chuva Nordeste 2021-2025; Chuva Sudeste 1981-1990; Chuva Sudeste 2021-2025; Chuva Sul 2021-2025; Radiação Brasil 2021-2025; Radiação Nordeste 2021-2025; Tmin Brasil 1961-1970; Tmin Sul 1961-1970; Vento Nordeste 2011-2020; Vento Sul 1961-1970; VPD Brasil 2001-2010; VPD Brasil 2011-2020; VPD Centro-Oeste 2001-2010; VPD Centro-Oeste 2011-2020; VPD Nordeste 1961-1970; VPD Norte 2001-2010; VPD Norte 2011-2020; VPD Sudeste 2001-2010

### Várias referências (multifonte)

Arquivo: `pesquisa/resultados_multifonte/RESULTADOS.md`

#### O banco contra várias referências (1961–2025)

Protocolo `pesquisa/PROTOCOLO_CORRECAO_FASE2.md`, emenda 1 (antes de rodar). Viés da década / correlação das anomalias mensais, por fonte. ⚠️ = degrau naquela fonte. **Confirmado** = degrau em ≥ 2 referências independentes (GLDAS-2.0 e 2.1 = uma; ERA5-Land não conta para as variáveis do modelo). Todas as comparações (também os 27 estados) em `TODAS_AS_COMPARACOES.csv`.

##### Fontes já comparadas

| Fonte | Variáveis | Anos com dado |
|---|---|---|
| chirps | Chuva | 1981–2024 |
| era5 | Chuva, Radiação, Tmax, Tmin, Umidade relativa, VPD, Vento | 1961–2025 |
| gldas20 | Chuva, ET real, ETo, Escoamento total, Radiação, Temperatura da folha, Temperatura do solo, Tmax, Tmin, Transpiração, Umidade do solo 0-100 cm, Umidade do solo 0-5 cm, Umidade relativa, VPD, Vento | 1961–1980 |
| gldas21 | Chuva, ET real, ETo, Escoamento total, Radiação, Temperatura da folha, Temperatura do solo, Tmax, Tmin, Transpiração, Umidade do solo 0-100 cm, Umidade do solo 0-5 cm, Umidade relativa, VPD, Vento | 2000–2025 |
| imerg | Chuva | 2000–2025 |
| mod16 | ET real, ETo | 2001–2025 |
| persiann | Chuva | 1983–2025 |
| terraclimate | Chuva, ET real, ETo, Escoamento total, Radiação, Tmax, Tmin, Umidade do solo 0-100 cm, VPD, Vento | 1961–2024 |

##### Degraus confirmados (≥ 2 referências independentes)

| Variável | Região | Década | Fontes que marcam |
|---|---|---|---|
| ETo | Norte | 2001-2010 | GLDAS, TerraClimate |
| ET real | Sudeste | 2001-2010 | GLDAS, MOD16 |
| Chuva | Brasil | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate |
| Chuva | Centro-Oeste | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate |
| Chuva | Nordeste | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate |
| Chuva | Norte | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate |
| Chuva | Sudeste | 2021-2025 | ERA5-Land, TerraClimate |
| Chuva | Sul | 2021-2025 | ERA5-Land, GLDAS, IMERG, PERSIANN, TerraClimate |
| Radiação | Brasil | 2021-2025 | ERA5-Land, GLDAS, TerraClimate |
| Radiação | Centro-Oeste | 1961-1970 | ERA5-Land, TerraClimate |
| Radiação | Centro-Oeste | 2021-2025 | ERA5-Land, GLDAS |
| Radiação | Nordeste | 2021-2025 | ERA5-Land, GLDAS, TerraClimate |
| Radiação | Norte | 2001-2010 | GLDAS, TerraClimate |
| Radiação | Norte | 2021-2025 | ERA5-Land, TerraClimate |
| Escoamento total | Sudeste | 2011-2020 | GLDAS, TerraClimate |
| Escoamento total | Sudeste | 2021-2025 | GLDAS, TerraClimate |
| Escoamento total | Sul | 2021-2025 | GLDAS, TerraClimate |
| Tmin | Brasil | 1961-1970 | ERA5-Land, TerraClimate |
| Tmin | Centro-Oeste | 1961-1970 | ERA5-Land, TerraClimate |
| Tmin | Nordeste | 1961-1970 | ERA5-Land, TerraClimate |
| Tmin | Norte | 1961-1970 | ERA5-Land, TerraClimate |
| Vento | Nordeste | 1971-1980 | ERA5-Land, TerraClimate |
| Vento | Nordeste | 2011-2020 | ERA5-Land, TerraClimate |
| Vento | Nordeste | 2021-2025 | ERA5-Land, TerraClimate |
| Vento | Sul | 1961-1970 | ERA5-Land, TerraClimate |
| VPD | Brasil | 2001-2010 | GLDAS, TerraClimate |
| VPD | Centro-Oeste | 2001-2010 | GLDAS, TerraClimate |
| VPD | Nordeste | 1961-1970 | ERA5-Land, TerraClimate |
| VPD | Norte | 2001-2010 | GLDAS, TerraClimate |
| VPD | Sudeste | 2001-2010 | GLDAS, TerraClimate |

##### Chuva

| Década | Região | chirps | era5 | gldas20 | gldas21 | imerg | persiann | terraclimate |
|---|---|---|---|---|---|---|---|---|
| 1961-1970 | Norte | - | ⚠️ +8.3 / 0.28 | +4.9 / 0.72 | - | - | - | +6.0 / 0.70 |
| 1961-1970 | Nordeste | - | ⚠️ +9.8 / 0.89 | -4.5 / 0.99 | - | - | - | -4.2 / 0.99 |
| 1961-1970 | Centro-Oeste | - | ⚠️ -17.8 / 0.34 | -8.3 / 0.89 | - | - | - | -2.6 / 0.89 |
| 1961-1970 | Sudeste | - | -4.5 / 0.77 | -4.6 / 0.91 | - | - | - | -1.5 / 0.92 |
| 1961-1970 | Sul | - | -5.0 / 0.82 | -2.8 / 0.97 | - | - | - | +0.3 / 0.97 |
| 1961-1970 | Brasil | - | ⚠️ +1.1 / 0.45 | +0.2 / 0.83 | - | - | - | +2.4 / 0.83 |
| 1971-1980 | Norte | - | -5.2 / 0.74 | +1.2 / 0.77 | - | - | - | +0.4 / 0.82 |
| 1971-1980 | Nordeste | - | ⚠️ -6.9 / 0.91 | -6.3 / 1.00 | - | - | - | -4.4 / 1.00 |
| 1971-1980 | Centro-Oeste | - | +5.4 / 0.81 | -2.2 / 0.86 | - | - | - | +1.1 / 0.84 |
| 1971-1980 | Sudeste | - | -0.7 / 0.93 | -1.2 / 0.94 | - | - | - | +2.1 / 0.93 |
| 1971-1980 | Sul | - | -5.5 / 0.89 | -2.5 / 0.96 | - | - | - | +2.1 / 0.96 |
| 1971-1980 | Brasil | - | -3.3 / 0.84 | -0.7 / 0.92 | - | - | - | +0.3 / 0.93 |
| 1981-1990 | Norte | -1.0 / 0.96 | -4.9 / 0.87 | - | - | - | -2.8 / 0.93 | +3.7 / 0.87 |
| 1981-1990 | Nordeste | -0.5 / 1.00 | -1.3 / 0.98 | - | - | - | -4.6 / 0.99 | -2.2 / 1.00 |
| 1981-1990 | Centro-Oeste | -1.1 / 0.98 | -3.9 / 0.91 | - | - | - | -3.5 / 0.96 | +0.7 / 0.86 |
| 1981-1990 | Sudeste | +1.4 / 0.98 | -5.2 / 0.97 | - | - | - | -7.2 / 0.98 | ⚠️ +5.6 / 0.96 |
| 1981-1990 | Sul | +2.2 / 0.99 | -4.9 / 0.96 | - | - | - | -8.4 / 0.98 | +7.4 / 0.94 |
| 1981-1990 | Brasil | -0.5 / 0.97 | -4.4 / 0.93 | - | - | - | -3.9 / 0.92 | +2.9 / 0.93 |
| 1991-2000 | Norte | -1.8 / 0.97 | -6.7 / 0.93 | - | - | - | -4.8 / 0.92 | -0.9 / 0.80 |
| 1991-2000 | Nordeste | -0.9 / 0.99 | -2.6 / 0.96 | - | - | - | -6.5 / 0.99 | -0.3 / 0.94 |
| 1991-2000 | Centro-Oeste | -0.7 / 0.98 | ⚠️ -4.9 / 0.93 | - | - | - | -3.9 / 0.94 | -4.5 / 0.69 |
| 1991-2000 | Sudeste | +0.4 / 0.99 | ⚠️ -6.6 / 0.96 | - | - | - | -8.9 / 0.98 | -0.1 / 0.83 |
| 1991-2000 | Sul | +2.2 / 0.99 | -9.4 / 0.95 | - | - | - | -8.9 / 0.99 | +4.5 / 0.92 |
| 1991-2000 | Brasil | -1.0 / 0.97 | -6.2 / 0.94 | - | - | - | -5.5 / 0.91 | -1.1 / 0.82 |
| 2001-2010 | Norte | -3.0 / 0.96 | -5.0 / 0.91 | - | -4.6 / 0.91 | -2.6 / 0.96 | -5.5 / 0.88 | -2.3 / 0.76 |
| 2001-2010 | Nordeste | -2.5 / 0.99 | +1.4 / 0.98 | - | -8.3 / 0.99 | -9.6 / 0.99 | -9.5 / 0.98 | -4.5 / 0.96 |
| 2001-2010 | Centro-Oeste | -2.1 / 0.98 | +1.9 / 0.93 | - | -4.0 / 0.95 | -4.4 / 0.98 | -4.5 / 0.95 | -3.8 / 0.80 |
| 2001-2010 | Sudeste | +0.7 / 0.99 | +1.5 / 0.98 | - | -7.5 / 0.97 | -6.5 / 0.99 | -10.1 / 0.98 | -2.8 / 0.89 |
| 2001-2010 | Sul | +0.2 / 0.98 | -0.8 / 0.96 | - | -8.4 / 0.98 | -7.6 / 0.98 | -10.1 / 0.98 | +3.2 / 0.94 |
| 2001-2010 | Brasil | -2.3 / 0.97 | -2.4 / 0.93 | - | -5.4 / 0.95 | -4.4 / 0.97 | -6.5 / 0.91 | -2.5 / 0.84 |
| 2011-2020 | Norte | -3.6 / 0.89 | -4.4 / 0.87 | - | -1.8 / 0.80 | -0.8 / 0.90 | -2.3 / 0.75 | +1.6 / 0.78 |
| 2011-2020 | Nordeste | -5.7 / 0.96 | +3.0 / 0.98 | - | ⚠️ -19.2 / 0.84 | -7.4 / 0.98 | -7.0 / 0.71 | -2.9 / 0.93 |
| 2011-2020 | Centro-Oeste | ⚠️ -7.4 / 0.90 | +1.1 / 0.95 | - | -7.4 / 0.91 | -2.3 / 0.94 | -2.5 / 0.62 | -2.8 / 0.69 |
| 2011-2020 | Sudeste | -3.2 / 0.95 | +2.8 / 0.98 | - | ⚠️ -24.1 / 0.74 | -7.0 / 0.99 | -5.0 / 0.71 | -1.1 / 0.87 |
| 2011-2020 | Sul | -1.1 / 0.95 | ⚠️ +3.1 / 0.96 | - | -5.0 / 0.96 | -7.6 / 0.98 | -6.3 / 0.93 | +6.8 / 0.90 |
| 2011-2020 | Brasil | -4.3 / 0.88 | -1.8 / 0.92 | - | -7.0 / 0.76 | -2.7 / 0.93 | -3.3 / 0.53 | +0.5 / 0.81 |
| 2021-2025 | Norte | +0.2 / 0.93 | ⚠️ +6.5 / 0.95 | - | ⚠️ +12.2 / 0.60 | ⚠️ +13.4 / 0.68 | ⚠️ +13.2 / 0.45 | ⚠️ +11.7 / 0.95 |
| 2021-2025 | Nordeste | +3.9 / 0.98 | ⚠️ +17.5 / 0.95 | - | ⚠️ +7.2 / 0.90 | ⚠️ +7.5 / 0.94 | ⚠️ +6.3 / 0.90 | ⚠️ +10.4 / 0.96 |
| 2021-2025 | Centro-Oeste | -5.3 / 0.91 | ⚠️ +14.1 / 0.91 | - | ⚠️ +4.6 / 0.84 | ⚠️ +4.4 / 0.83 | ⚠️ +6.8 / 0.61 | ⚠️ +10.8 / 0.93 |
| 2021-2025 | Sudeste | +1.3 / 0.97 | ⚠️ +6.7 / 0.97 | - | -5.5 / 0.93 | -4.6 / 0.98 | -4.3 / 0.84 | ⚠️ +5.9 / 0.98 |
| 2021-2025 | Sul | +4.1 / 0.99 | ⚠️ +6.2 / 0.97 | - | ⚠️ +1.0 / 0.97 | ⚠️ -0.4 / 0.98 | ⚠️ +0.9 / 0.89 | ⚠️ +16.6 / 0.98 |
| 2021-2025 | Brasil | +0.0 / 0.94 | ⚠️ +8.7 / 0.93 | - | ⚠️ +8.0 / 0.63 | ⚠️ +8.7 / 0.75 | ⚠️ +9.0 / 0.46 | ⚠️ +11.2 / 0.94 |

##### Tmax

| Década | Região | era5 | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | ⚠️ +1.2 / 0.44 | -1.0 / 0.82 | - | +0.0 / 0.77 |
| 1961-1970 | Nordeste | ⚠️ +0.5 / 0.80 | -0.5 / 0.62 | - | +0.8 / 0.53 |
| 1961-1970 | Centro-Oeste | +1.5 / 0.55 | -0.8 / 0.88 | - | +0.4 / 0.68 |
| 1961-1970 | Sudeste | +1.6 / 0.84 | +0.1 / 0.91 | - | +1.2 / 0.88 |
| 1961-1970 | Sul | +1.5 / 0.89 | -0.1 / 0.96 | - | +0.8 / 0.94 |
| 1961-1970 | Brasil | +1.2 / 0.66 | -0.7 / 0.90 | - | +0.4 / 0.80 |
| 1971-1980 | Norte | +1.7 / 0.73 | -0.8 / 0.71 | - | +0.1 / 0.78 |
| 1971-1980 | Nordeste | +0.6 / 0.80 | -0.7 / 0.44 | - | +0.5 / 0.75 |
| 1971-1980 | Centro-Oeste | +1.4 / 0.83 | -1.0 / 0.75 | - | +0.4 / 0.82 |
| 1971-1980 | Sudeste | +1.5 / 0.90 | -0.5 / 0.76 | - | +0.7 / 0.77 |
| 1971-1980 | Sul | +1.2 / 0.96 | -0.5 / 0.91 | - | +0.5 / 0.89 |
| 1971-1980 | Brasil | +1.4 / 0.76 | -0.8 / 0.67 | - | +0.3 / 0.79 |
| 1981-1990 | Norte | +1.8 / 0.91 | - | - | +0.2 / 0.89 |
| 1981-1990 | Nordeste | +0.9 / 0.97 | - | - | +0.7 / 0.94 |
| 1981-1990 | Centro-Oeste | +1.8 / 0.92 | - | - | +0.6 / 0.87 |
| 1981-1990 | Sudeste | +1.8 / 0.97 | - | - | +0.9 / 0.83 |
| 1981-1990 | Sul | +1.3 / 0.90 | - | - | +0.6 / 0.85 |
| 1981-1990 | Brasil | +1.6 / 0.95 | - | - | +0.5 / 0.91 |
| 1991-2000 | Norte | +2.0 / 0.83 | - | - | +0.3 / 0.92 |
| 1991-2000 | Nordeste | +1.1 / 0.97 | - | - | +0.9 / 0.95 |
| 1991-2000 | Centro-Oeste | +1.9 / 0.93 | - | - | +0.7 / 0.93 |
| 1991-2000 | Sudeste | +2.1 / 0.96 | - | - | +1.1 / 0.84 |
| 1991-2000 | Sul | +1.5 / 0.96 | - | - | +0.7 / 0.88 |
| 1991-2000 | Brasil | +1.8 / 0.91 | - | - | +0.6 / 0.94 |
| 2001-2010 | Norte | +2.3 / 0.85 | - | ⚠️ +2.0 / 0.58 | +0.6 / 0.87 |
| 2001-2010 | Nordeste | +1.2 / 0.96 | - | +0.9 / 0.82 | +1.1 / 0.93 |
| 2001-2010 | Centro-Oeste | +1.8 / 0.95 | - | ⚠️ +2.2 / 0.71 | +0.8 / 0.85 |
| 2001-2010 | Sudeste | +1.9 / 0.97 | - | ⚠️ +2.7 / 0.91 | +1.1 / 0.94 |
| 2001-2010 | Sul | +1.4 / 0.97 | - | +1.3 / 0.94 | +0.6 / 0.91 |
| 2001-2010 | Brasil | +1.9 / 0.93 | - | ⚠️ +1.8 / 0.73 | +0.8 / 0.89 |
| 2011-2020 | Norte | +2.0 / 0.94 | - | +0.3 / 0.78 | +0.5 / 0.87 |
| 2011-2020 | Nordeste | +1.4 / 0.96 | - | +1.1 / 0.82 | +1.3 / 0.90 |
| 2011-2020 | Centro-Oeste | +1.7 / 0.95 | - | +1.0 / 0.85 | +0.8 / 0.82 |
| 2011-2020 | Sudeste | +1.7 / 0.98 | - | +1.9 / 0.93 | +1.0 / 0.84 |
| 2011-2020 | Sul | +1.3 / 0.98 | - | +0.9 / 0.93 | +0.6 / 0.90 |
| 2011-2020 | Brasil | +1.7 / 0.96 | - | +0.8 / 0.89 | +0.8 / 0.88 |
| 2021-2025 | Norte | +1.6 / 0.98 | - | +0.5 / 0.94 | +0.6 / 0.96 |
| 2021-2025 | Nordeste | +1.3 / 0.97 | - | +0.4 / 0.96 | ⚠️ +1.5 / 0.90 |
| 2021-2025 | Centro-Oeste | +1.5 / 0.94 | - | +0.6 / 0.90 | +1.1 / 0.91 |
| 2021-2025 | Sudeste | +1.7 / 0.98 | - | ⚠️ +1.3 / 0.94 | +1.5 / 0.96 |
| 2021-2025 | Sul | +1.2 / 0.98 | - | +0.9 / 0.96 | +0.8 / 0.92 |
| 2021-2025 | Brasil | +1.5 / 0.98 | - | +0.6 / 0.96 | +1.0 / 0.96 |

##### Tmin

| Década | Região | era5 | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | ⚠️ -1.5 / 0.41 | -1.3 / 0.53 | - | ⚠️ +0.1 / 0.61 |
| 1961-1970 | Nordeste | ⚠️ -1.7 / 0.45 | -1.4 / 0.47 | - | ⚠️ +0.4 / 0.11 |
| 1961-1970 | Centro-Oeste | ⚠️ -1.9 / 0.62 | -1.3 / 0.63 | - | ⚠️ +0.4 / 0.38 |
| 1961-1970 | Sudeste | -1.5 / 0.81 | -0.9 / 0.81 | - | ⚠️ +0.9 / 0.83 |
| 1961-1970 | Sul | ⚠️ -1.3 / 0.95 | -1.1 / 0.96 | - | +0.6 / 0.95 |
| 1961-1970 | Brasil | ⚠️ -1.6 / 0.63 | -1.3 / 0.73 | - | ⚠️ +0.3 / 0.60 |
| 1971-1980 | Norte | -0.8 / 0.75 | -0.4 / 0.54 | - | +0.8 / 0.60 |
| 1971-1980 | Nordeste | -0.9 / 0.67 | -0.4 / 0.43 | - | +1.3 / 0.44 |
| 1971-1980 | Centro-Oeste | -1.4 / 0.82 | -0.8 / 0.74 | - | +1.2 / 0.72 |
| 1971-1980 | Sudeste | -1.1 / 0.88 | -0.6 / 0.74 | - | +1.5 / 0.74 |
| 1971-1980 | Sul | -0.7 / 0.98 | -0.5 / 0.97 | - | +1.2 / 0.97 |
| 1971-1980 | Brasil | -1.0 / 0.84 | -0.5 / 0.76 | - | +1.1 / 0.76 |
| 1981-1990 | Norte | -0.9 / 0.81 | - | - | +0.7 / 0.71 |
| 1981-1990 | Nordeste | -1.0 / 0.85 | - | - | +1.0 / 0.67 |
| 1981-1990 | Centro-Oeste | -1.4 / 0.86 | - | - | +1.2 / 0.72 |
| 1981-1990 | Sudeste | -1.1 / 0.96 | - | - | +1.3 / 0.72 |
| 1981-1990 | Sul | -0.4 / 0.89 | - | - | +1.3 / 0.88 |
| 1981-1990 | Brasil | -1.0 / 0.90 | - | - | +0.9 / 0.81 |
| 1991-2000 | Norte | -0.8 / 0.75 | - | - | +0.7 / 0.64 |
| 1991-2000 | Nordeste | -1.0 / 0.87 | - | - | +0.9 / 0.70 |
| 1991-2000 | Centro-Oeste | -1.4 / 0.83 | - | - | +1.1 / 0.74 |
| 1991-2000 | Sudeste | -0.9 / 0.94 | - | - | +1.4 / 0.75 |
| 1991-2000 | Sul | -0.4 / 0.98 | - | - | +1.1 / 0.93 |
| 1991-2000 | Brasil | -0.9 / 0.88 | - | - | +0.9 / 0.82 |
| 2001-2010 | Norte | -0.3 / 0.83 | - | ⚠️ +0.2 / 0.38 | +1.1 / 0.76 |
| 2001-2010 | Nordeste | -0.8 / 0.84 | - | +0.0 / 0.59 | +1.1 / 0.53 |
| 2001-2010 | Centro-Oeste | -1.3 / 0.85 | - | -0.5 / 0.80 | +1.2 / 0.65 |
| 2001-2010 | Sudeste | -0.8 / 0.93 | - | +0.2 / 0.89 | +1.5 / 0.62 |
| 2001-2010 | Sul | -0.5 / 0.99 | - | ⚠️ -0.2 / 0.95 | +0.9 / 0.97 |
| 2001-2010 | Brasil | -0.7 / 0.89 | - | +0.0 / 0.71 | +1.2 / 0.77 |
| 2011-2020 | Norte | -0.5 / 0.87 | - | +0.6 / 0.76 | +0.8 / 0.72 |
| 2011-2020 | Nordeste | -0.9 / 0.87 | - | +0.3 / 0.69 | +1.0 / 0.66 |
| 2011-2020 | Centro-Oeste | -1.3 / 0.85 | - | -0.2 / 0.80 | +1.2 / 0.63 |
| 2011-2020 | Sudeste | -1.0 / 0.93 | - | +0.1 / 0.85 | +1.3 / 0.71 |
| 2011-2020 | Sul | -0.5 / 0.99 | - | +0.3 / 0.96 | +0.9 / 0.93 |
| 2011-2020 | Brasil | -0.8 / 0.90 | - | +0.3 / 0.81 | +1.0 / 0.79 |
| 2021-2025 | Norte | -0.5 / 0.90 | - | +0.8 / 0.89 | +0.9 / 0.85 |
| 2021-2025 | Nordeste | -0.8 / 0.91 | - | +0.4 / 0.92 | +1.2 / 0.74 |
| 2021-2025 | Centro-Oeste | -1.2 / 0.92 | - | -0.1 / 0.94 | +1.2 / 0.83 |
| 2021-2025 | Sudeste | -0.9 / 0.96 | - | +0.1 / 0.97 | +1.5 / 0.85 |
| 2021-2025 | Sul | -0.4 / 0.98 | - | +0.5 / 0.99 | +1.1 / 0.94 |
| 2021-2025 | Brasil | -0.7 / 0.95 | - | +0.5 / 0.97 | +1.1 / 0.91 |

##### Umidade relativa

| Década | Região | era5 | gldas20 | gldas21 |
|---|---|---|---|---|
| 1961-1970 | Norte | ⚠️ +3.4 / 0.62 | -4.1 / 0.35 | - |
| 1961-1970 | Nordeste | ⚠️ +8.1 / 0.64 | -3.8 / 0.49 | - |
| 1961-1970 | Centro-Oeste | ⚠️ +4.9 / 0.40 | -1.2 / 0.47 | - |
| 1961-1970 | Sudeste | +2.6 / 0.77 | -7.5 / 0.60 | - |
| 1961-1970 | Sul | -0.3 / 0.71 | -9.3 / 0.54 | - |
| 1961-1970 | Brasil | ⚠️ +4.2 / 0.60 | -4.3 / 0.58 | - |
| 1971-1980 | Norte | -0.6 / 0.87 | -5.8 / 0.53 | - |
| 1971-1980 | Nordeste | +2.8 / 0.81 | -7.9 / 0.29 | - |
| 1971-1980 | Centro-Oeste | +2.3 / 0.86 | -3.4 / 0.49 | - |
| 1971-1980 | Sudeste | +2.3 / 0.94 | -8.1 / 0.51 | - |
| 1971-1980 | Sul | -1.5 / 0.94 | -11.0 / 0.65 | - |
| 1971-1980 | Brasil | +0.8 / 0.84 | -6.3 / 0.41 | - |
| 1981-1990 | Norte | ⚠️ -1.6 / 0.06 | - | - |
| 1981-1990 | Nordeste | +2.9 / 0.94 | - | - |
| 1981-1990 | Centro-Oeste | +1.3 / 0.91 | - | - |
| 1981-1990 | Sudeste | +0.9 / 0.94 | - | - |
| 1981-1990 | Sul | -0.9 / 0.86 | - | - |
| 1981-1990 | Brasil | +0.1 / 0.63 | - | - |
| 1991-2000 | Norte | -0.1 / 0.83 | - | - |
| 1991-2000 | Nordeste | +3.0 / 0.95 | - | - |
| 1991-2000 | Centro-Oeste | +2.6 / 0.92 | - | - |
| 1991-2000 | Sudeste | +0.5 / 0.96 | - | - |
| 1991-2000 | Sul | -2.3 / 0.94 | - | - |
| 1991-2000 | Brasil | +0.9 / 0.89 | - | - |
| 2001-2010 | Norte | -1.4 / 0.88 | - | ⚠️ -1.4 / 0.65 |
| 2001-2010 | Nordeste | +3.4 / 0.96 | - | -0.6 / 0.72 |
| 2001-2010 | Centro-Oeste | +2.5 / 0.94 | - | ⚠️ -4.2 / 0.76 |
| 2001-2010 | Sudeste | +0.5 / 0.98 | - | ⚠️ -10.7 / 0.82 |
| 2001-2010 | Sul | -0.5 / 0.95 | - | -4.8 / 0.78 |
| 2001-2010 | Brasil | +0.5 / 0.94 | - | -3.1 / 0.71 |
| 2011-2020 | Norte | -1.5 / 0.92 | - | +2.2 / 0.79 |
| 2011-2020 | Nordeste | +2.8 / 0.93 | - | -2.6 / 0.74 |
| 2011-2020 | Centro-Oeste | +1.5 / 0.92 | - | +0.5 / 0.74 |
| 2011-2020 | Sudeste | +1.4 / 0.98 | - | -7.6 / 0.73 |
| 2011-2020 | Sul | -0.0 / 0.97 | - | -3.6 / 0.74 |
| 2011-2020 | Brasil | +0.3 / 0.93 | - | -0.5 / 0.71 |
| 2021-2025 | Norte | +0.8 / 0.94 | - | +3.9 / 0.93 |
| 2021-2025 | Nordeste | +5.8 / 0.95 | - | ⚠️ +4.6 / 0.90 |
| 2021-2025 | Centro-Oeste | +3.4 / 0.90 | - | ⚠️ +6.1 / 0.81 |
| 2021-2025 | Sudeste | +2.8 / 0.97 | - | ⚠️ +1.0 / 0.88 |
| 2021-2025 | Sul | +1.3 / 0.97 | - | ⚠️ +0.3 / 0.88 |
| 2021-2025 | Brasil | +2.5 / 0.95 | - | ⚠️ +3.9 / 0.91 |

##### VPD

| Década | Região | era5 | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | ⚠️ -0.3 / 0.62 | +0.1 / 0.49 | - | -0.1 / 0.55 |
| 1961-1970 | Nordeste | ⚠️ -0.5 / 0.58 | +0.1 / 0.52 | - | ⚠️ -0.1 / 0.21 |
| 1961-1970 | Centro-Oeste | ⚠️ -0.3 / 0.48 | +0.0 / 0.64 | - | -0.1 / 0.23 |
| 1961-1970 | Sudeste | -0.2 / 0.77 | +0.2 / 0.71 | - | +0.0 / 0.68 |
| 1961-1970 | Sul | -0.1 / 0.69 | +0.2 / 0.64 | - | -0.1 / 0.71 |
| 1961-1970 | Brasil | ⚠️ -0.3 / 0.61 | +0.1 / 0.68 | - | -0.1 / 0.49 |
| 1971-1980 | Norte | -0.1 / 0.88 | +0.2 / 0.64 | - | -0.2 / 0.56 |
| 1971-1980 | Nordeste | -0.2 / 0.82 | +0.3 / 0.34 | - | -0.1 / 0.47 |
| 1971-1980 | Centro-Oeste | -0.2 / 0.88 | +0.1 / 0.62 | - | -0.1 / 0.65 |
| 1971-1980 | Sudeste | -0.2 / 0.95 | +0.2 / 0.61 | - | -0.1 / 0.69 |
| 1971-1980 | Sul | -0.0 / 0.94 | +0.3 / 0.72 | - | -0.1 / 0.72 |
| 1971-1980 | Brasil | -0.2 / 0.86 | +0.2 / 0.55 | - | -0.1 / 0.63 |
| 1981-1990 | Norte | ⚠️ -0.1 / 0.21 | - | - | -0.1 / 0.24 |
| 1981-1990 | Nordeste | -0.2 / 0.95 | - | - | -0.0 / 0.77 |
| 1981-1990 | Centro-Oeste | -0.2 / 0.91 | - | - | -0.1 / 0.55 |
| 1981-1990 | Sudeste | -0.1 / 0.95 | - | - | -0.0 / 0.59 |
| 1981-1990 | Sul | -0.1 / 0.86 | - | - | -0.1 / 0.66 |
| 1981-1990 | Brasil | -0.1 / 0.72 | - | - | -0.1 / 0.52 |
| 1991-2000 | Norte | -0.1 / 0.85 | - | - | -0.2 / 0.73 |
| 1991-2000 | Nordeste | -0.2 / 0.96 | - | - | +0.0 / 0.68 |
| 1991-2000 | Centro-Oeste | -0.2 / 0.93 | - | - | -0.1 / 0.66 |
| 1991-2000 | Sudeste | -0.1 / 0.96 | - | - | +0.0 / 0.56 |
| 1991-2000 | Sul | -0.0 / 0.95 | - | - | -0.0 / 0.67 |
| 1991-2000 | Brasil | -0.2 / 0.91 | - | - | -0.1 / 0.75 |
| 2001-2010 | Norte | -0.1 / 0.88 | - | ⚠️ +0.0 / 0.71 | ⚠️ -0.0 / 0.35 |
| 2001-2010 | Nordeste | -0.2 / 0.96 | - | -0.0 / 0.73 | +0.1 / 0.60 |
| 2001-2010 | Centro-Oeste | -0.2 / 0.95 | - | ⚠️ +0.1 / 0.80 | ⚠️ +0.0 / 0.34 |
| 2001-2010 | Sudeste | -0.1 / 0.98 | - | ⚠️ +0.3 / 0.86 | ⚠️ +0.1 / 0.62 |
| 2001-2010 | Sul | -0.1 / 0.95 | - | +0.1 / 0.79 | -0.0 / 0.65 |
| 2001-2010 | Brasil | -0.1 / 0.94 | - | ⚠️ +0.1 / 0.77 | ⚠️ +0.0 / 0.26 |
| 2011-2020 | Norte | -0.1 / 0.93 | - | -0.2 / 0.82 | ⚠️ -0.0 / 0.62 |
| 2011-2020 | Nordeste | -0.2 / 0.93 | - | ⚠️ +0.1 / 0.76 | +0.1 / 0.71 |
| 2011-2020 | Centro-Oeste | -0.2 / 0.94 | - | -0.1 / 0.78 | ⚠️ +0.0 / 0.71 |
| 2011-2020 | Sudeste | -0.1 / 0.98 | - | +0.2 / 0.80 | +0.1 / 0.59 |
| 2011-2020 | Sul | -0.1 / 0.98 | - | +0.1 / 0.77 | -0.0 / 0.74 |
| 2011-2020 | Brasil | -0.1 / 0.94 | - | -0.0 / 0.79 | ⚠️ +0.0 / 0.63 |
| 2021-2025 | Norte | -0.2 / 0.96 | - | -0.2 / 0.96 | -0.1 / 0.98 |
| 2021-2025 | Nordeste | -0.3 / 0.96 | - | ⚠️ -0.2 / 0.93 | +0.0 / 0.94 |
| 2021-2025 | Centro-Oeste | -0.2 / 0.92 | - | ⚠️ -0.3 / 0.86 | -0.0 / 0.90 |
| 2021-2025 | Sudeste | -0.2 / 0.98 | - | ⚠️ -0.0 / 0.92 | +0.0 / 0.98 |
| 2021-2025 | Sul | -0.1 / 0.97 | - | ⚠️ -0.0 / 0.91 | -0.1 / 0.98 |
| 2021-2025 | Brasil | -0.2 / 0.97 | - | ⚠️ -0.2 / 0.95 | -0.1 / 0.97 |

##### Radiação

| Década | Região | era5 | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | -0.0 / 0.44 | +0.0 / 0.25 | - | ⚠️ +2.6 / 0.01 |
| 1961-1970 | Nordeste | -0.5 / 0.85 | +0.0 / 0.59 | - | ⚠️ +2.5 / 0.54 |
| 1961-1970 | Centro-Oeste | ⚠️ -0.1 / 0.42 | -0.3 / 0.30 | - | ⚠️ +3.0 / 0.28 |
| 1961-1970 | Sudeste | -0.6 / 0.69 | -0.5 / 0.50 | - | ⚠️ +2.6 / 0.52 |
| 1961-1970 | Sul | -0.2 / 0.80 | +0.2 / 0.78 | - | +1.3 / 0.58 |
| 1961-1970 | Brasil | -0.2 / 0.54 | -0.1 / 0.38 | - | ⚠️ +2.6 / 0.32 |
| 1971-1980 | Norte | -0.1 / 0.57 | +0.0 / 0.35 | - | +1.8 / 0.00 |
| 1971-1980 | Nordeste | -0.1 / 0.79 | +0.2 / 0.60 | - | ⚠️ +2.1 / 0.33 |
| 1971-1980 | Centro-Oeste | -1.0 / 0.75 | -0.1 / 0.41 | - | +2.2 / 0.28 |
| 1971-1980 | Sudeste | -0.6 / 0.90 | -0.5 / 0.59 | - | ⚠️ +2.4 / 0.37 |
| 1971-1980 | Sul | -0.1 / 0.89 | +0.2 / 0.80 | - | ⚠️ +1.5 / 0.40 |
| 1971-1980 | Brasil | -0.3 / 0.71 | -0.0 / 0.52 | - | +2.0 / 0.09 |
| 1981-1990 | Norte | -0.7 / 0.69 | - | - | +1.3 / 0.55 |
| 1981-1990 | Nordeste | -0.3 / 0.94 | - | - | +1.8 / 0.89 |
| 1981-1990 | Centro-Oeste | -1.1 / 0.67 | - | - | +1.8 / 0.60 |
| 1981-1990 | Sudeste | -0.7 / 0.93 | - | - | +1.8 / 0.91 |
| 1981-1990 | Sul | -0.6 / 0.81 | - | - | +0.8 / 0.74 |
| 1981-1990 | Brasil | -0.7 / 0.77 | - | - | +1.5 / 0.67 |
| 1991-2000 | Norte | -0.7 / 0.60 | - | - | +1.6 / 0.47 |
| 1991-2000 | Nordeste | -0.2 / 0.91 | - | - | +1.8 / 0.81 |
| 1991-2000 | Centro-Oeste | -0.8 / 0.82 | - | - | +2.0 / 0.72 |
| 1991-2000 | Sudeste | -0.7 / 0.92 | - | - | +1.7 / 0.86 |
| 1991-2000 | Sul | -0.3 / 0.91 | - | - | +1.3 / 0.83 |
| 1991-2000 | Brasil | -0.6 / 0.76 | - | - | +1.7 / 0.68 |
| 2001-2010 | Norte | -0.0 / 0.78 | - | ⚠️ -0.7 / 0.50 | ⚠️ +2.6 / 0.60 |
| 2001-2010 | Nordeste | +0.1 / 0.94 | - | ⚠️ -0.3 / 0.76 | +1.4 / 0.86 |
| 2001-2010 | Centro-Oeste | -0.8 / 0.80 | - | -1.1 / 0.77 | +1.8 / 0.59 |
| 2001-2010 | Sudeste | -0.6 / 0.94 | - | -0.9 / 0.91 | +1.8 / 0.91 |
| 2001-2010 | Sul | -0.4 / 0.90 | - | -0.6 / 0.91 | +1.2 / 0.76 |
| 2001-2010 | Brasil | -0.3 / 0.81 | - | ⚠️ -0.7 / 0.56 | +2.0 / 0.71 |
| 2011-2020 | Norte | -0.4 / 0.71 | - | -1.6 / 0.64 | +2.1 / 0.56 |
| 2011-2020 | Nordeste | -0.1 / 0.95 | - | -1.3 / 0.88 | +1.8 / 0.94 |
| 2011-2020 | Centro-Oeste | -0.8 / 0.84 | - | -1.3 / 0.75 | +2.1 / 0.83 |
| 2011-2020 | Sudeste | -0.5 / 0.96 | - | -1.0 / 0.90 | +1.9 / 0.94 |
| 2011-2020 | Sul | -0.5 / 0.95 | - | -0.5 / 0.93 | +1.0 / 0.92 |
| 2011-2020 | Brasil | -0.4 / 0.82 | - | -1.4 / 0.70 | +2.0 / 0.79 |
| 2021-2025 | Norte | ⚠️ -1.3 / 0.54 | - | -2.0 / 0.18 | ⚠️ +1.1 / 0.42 |
| 2021-2025 | Nordeste | ⚠️ -0.8 / 0.93 | - | ⚠️ -2.1 / 0.63 | ⚠️ +1.0 / 0.80 |
| 2021-2025 | Centro-Oeste | ⚠️ -1.4 / 0.74 | - | ⚠️ -1.8 / 0.07 | +1.5 / 0.73 |
| 2021-2025 | Sudeste | -0.8 / 0.93 | - | ⚠️ -1.6 / 0.42 | +1.7 / 0.83 |
| 2021-2025 | Sul | -0.8 / 0.94 | - | ⚠️ -1.1 / 0.49 | +0.9 / 0.77 |
| 2021-2025 | Brasil | ⚠️ -1.1 / 0.70 | - | ⚠️ -1.9 / 0.19 | ⚠️ +1.2 / 0.58 |

##### Vento

| Década | Região | era5 | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | +0.2 / -0.00 | +0.3 / 0.21 | - | +0.1 / 0.35 |
| 1961-1970 | Nordeste | ⚠️ -0.3 / 0.64 | -0.5 / 0.65 | - | +0.5 / 0.68 |
| 1961-1970 | Centro-Oeste | +0.0 / 0.09 | +0.0 / 0.49 | - | -0.1 / 0.83 |
| 1961-1970 | Sudeste | +0.1 / 0.55 | -0.4 / 0.55 | - | -0.1 / 0.31 |
| 1961-1970 | Sul | ⚠️ -0.1 / 0.64 | -0.7 / 0.56 | - | ⚠️ -0.4 / 0.73 |
| 1961-1970 | Brasil | +0.0 / 0.17 | -0.1 / 0.56 | - | +0.1 / 0.75 |
| 1971-1980 | Norte | +0.3 / 0.04 | +0.3 / 0.43 | - | +0.1 / 0.39 |
| 1971-1980 | Nordeste | ⚠️ +0.1 / 0.32 | -0.2 / 0.18 | - | ⚠️ +0.8 / 0.05 |
| 1971-1980 | Centro-Oeste | +0.1 / 0.48 | +0.0 / 0.35 | - | -0.2 / 0.26 |
| 1971-1980 | Sudeste | +0.2 / 0.78 | -0.2 / 0.82 | - | +0.0 / 0.37 |
| 1971-1980 | Sul | +0.1 / 0.73 | -0.3 / 0.67 | - | ⚠️ -0.2 / 0.23 |
| 1971-1980 | Brasil | +0.2 / 0.46 | +0.1 / 0.30 | - | ⚠️ +0.1 / -0.12 |
| 1981-1990 | Norte | +0.2 / 0.21 | - | - | +0.1 / 0.19 |
| 1981-1990 | Nordeste | +0.0 / 0.61 | - | - | +0.6 / 0.60 |
| 1981-1990 | Centro-Oeste | +0.1 / 0.43 | - | - | -0.2 / 0.43 |
| 1981-1990 | Sudeste | +0.1 / 0.75 | - | - | +0.1 / 0.81 |
| 1981-1990 | Sul | -0.0 / 0.57 | - | - | -0.3 / 0.52 |
| 1981-1990 | Brasil | +0.1 / 0.51 | - | - | +0.1 / 0.56 |
| 1991-2000 | Norte | +0.2 / 0.41 | - | - | +0.1 / 0.39 |
| 1991-2000 | Nordeste | -0.0 / 0.76 | - | - | +0.6 / 0.72 |
| 1991-2000 | Centro-Oeste | +0.0 / 0.64 | - | - | -0.3 / 0.65 |
| 1991-2000 | Sudeste | -0.0 / 0.74 | - | - | -0.0 / 0.66 |
| 1991-2000 | Sul | -0.1 / 0.80 | - | - | -0.3 / 0.79 |
| 1991-2000 | Brasil | +0.1 / 0.59 | - | - | +0.1 / 0.56 |
| 2001-2010 | Norte | +0.2 / 0.47 | - | -0.0 / 0.48 | -0.1 / 0.40 |
| 2001-2010 | Nordeste | -0.0 / 0.82 | - | -0.5 / 0.84 | +0.5 / 0.82 |
| 2001-2010 | Centro-Oeste | +0.2 / 0.62 | - | ⚠️ -0.0 / 0.76 | -0.1 / 0.61 |
| 2001-2010 | Sudeste | +0.0 / 0.61 | - | -0.4 / 0.10 | -0.0 / 0.66 |
| 2001-2010 | Sul | +0.1 / 0.49 | - | -0.5 / 0.10 | -0.1 / 0.50 |
| 2001-2010 | Brasil | +0.1 / 0.78 | - | -0.2 / 0.73 | +0.0 / 0.78 |
| 2011-2020 | Norte | +0.1 / 0.52 | - | -0.1 / 0.58 | ⚠️ -0.2 / 0.62 |
| 2011-2020 | Nordeste | ⚠️ -0.2 / 0.86 | - | -0.8 / 0.82 | ⚠️ +0.3 / 0.81 |
| 2011-2020 | Centro-Oeste | +0.1 / 0.78 | - | -0.3 / 0.78 | -0.3 / 0.71 |
| 2011-2020 | Sudeste | +0.1 / 0.88 | - | -0.4 / 0.68 | -0.0 / 0.81 |
| 2011-2020 | Sul | +0.2 / 0.79 | - | -0.4 / 0.46 | -0.1 / 0.72 |
| 2011-2020 | Brasil | +0.1 / 0.76 | - | -0.3 / 0.79 | -0.1 / 0.81 |
| 2021-2025 | Norte | +0.1 / 0.17 | - | -0.1 / 0.47 | ⚠️ -0.2 / 0.33 |
| 2021-2025 | Nordeste | ⚠️ -0.3 / 0.91 | - | -0.6 / 0.93 | ⚠️ +0.2 / 0.82 |
| 2021-2025 | Centro-Oeste | +0.1 / 0.64 | - | -0.3 / 0.79 | -0.3 / 0.78 |
| 2021-2025 | Sudeste | +0.0 / 0.80 | - | -0.4 / 0.88 | -0.1 / 0.75 |
| 2021-2025 | Sul | +0.1 / 0.67 | - | -0.2 / 0.62 | -0.1 / 0.73 |
| 2021-2025 | Brasil | -0.0 / 0.67 | - | -0.3 / 0.82 | -0.1 / 0.70 |

##### ETo

| Década | Região | gldas20 | gldas21 | mod16 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | -29.7 / 0.45 | - | - | +12.5 / 0.30 |
| 1961-1970 | Nordeste | -42.8 / 0.53 | - | - | +16.3 / 0.63 |
| 1961-1970 | Centro-Oeste | -39.3 / 0.46 | - | - | ⚠️ +10.6 / 0.47 |
| 1961-1970 | Sudeste | -36.1 / 0.59 | - | - | +13.4 / 0.60 |
| 1961-1970 | Sul | -31.4 / 0.64 | - | - | +0.9 / 0.72 |
| 1961-1970 | Brasil | -35.5 / 0.56 | - | - | +12.2 / 0.64 |
| 1971-1980 | Norte | -25.4 / 0.57 | - | - | +7.7 / 0.34 |
| 1971-1980 | Nordeste | ⚠️ -36.4 / 0.29 | - | - | ⚠️ +19.6 / 0.33 |
| 1971-1980 | Centro-Oeste | -35.7 / 0.45 | - | - | +5.9 / 0.56 |
| 1971-1980 | Sudeste | -33.6 / 0.63 | - | - | +11.4 / 0.54 |
| 1971-1980 | Sul | -27.6 / 0.82 | - | - | +2.6 / 0.69 |
| 1971-1980 | Brasil | -31.1 / 0.53 | - | - | ⚠️ +9.7 / 0.47 |
| 1981-1990 | Norte | -27.0 / 0.41 | - | - | +6.2 / 0.64 |
| 1981-1990 | Nordeste | -36.1 / 0.83 | - | - | +16.4 / 0.87 |
| 1981-1990 | Centro-Oeste | -35.4 / 0.49 | - | - | +5.0 / 0.70 |
| 1981-1990 | Sudeste | -32.0 / 0.81 | - | - | +10.4 / 0.93 |
| 1981-1990 | Sul | -29.5 / 0.70 | - | - | +0.3 / 0.79 |
| 1981-1990 | Brasil | -31.6 / 0.62 | - | - | +8.1 / 0.80 |
| 1991-2000 | Norte | -28.5 / 0.60 | - | - | +7.3 / 0.67 |
| 1991-2000 | Nordeste | -36.0 / 0.72 | - | - | +17.1 / 0.82 |
| 1991-2000 | Centro-Oeste | -37.0 / 0.59 | - | - | +5.0 / 0.79 |
| 1991-2000 | Sudeste | -34.8 / 0.82 | - | - | +9.5 / 0.90 |
| 1991-2000 | Sul | -28.5 / 0.85 | - | - | +2.8 / 0.88 |
| 1991-2000 | Brasil | -32.7 / 0.71 | - | - | +8.8 / 0.81 |
| 2001-2010 | Norte | -25.3 / 0.60 | ⚠️ -40.4 / 0.54 | -31.5 / 0.35 | ⚠️ +14.0 / 0.72 |
| 2001-2010 | Nordeste | -41.7 / 0.77 | -50.4 / 0.86 | -30.6 / 0.50 | +15.3 / 0.90 |
| 2001-2010 | Centro-Oeste | -34.7 / 0.46 | ⚠️ -42.1 / 0.81 | -35.6 / 0.36 | +8.5 / 0.74 |
| 2001-2010 | Sudeste | -34.8 / 0.63 | -39.5 / 0.90 | -35.1 / 0.45 | +11.6 / 0.93 |
| 2001-2010 | Sul | -28.4 / 0.54 | -43.3 / 0.79 | -34.8 / 0.45 | +3.3 / 0.84 |
| 2001-2010 | Brasil | -32.5 / 0.62 | -43.2 / 0.73 | -32.8 / 0.30 | +12.2 / 0.85 |
| 2011-2020 | Norte | -24.2 / 0.31 | -47.1 / 0.86 | -28.4 / 0.32 | +10.4 / 0.75 |
| 2011-2020 | Nordeste | -40.0 / 0.77 | -51.6 / 0.88 | -29.7 / 0.48 | +15.8 / 0.93 |
| 2011-2020 | Centro-Oeste | -31.0 / 0.15 | -47.6 / 0.76 | -30.3 / 0.52 | +8.1 / 0.87 |
| 2011-2020 | Sudeste | -31.6 / 0.69 | -42.7 / 0.88 | -31.5 / 0.54 | +12.2 / 0.92 |
| 2011-2020 | Sul | -26.6 / 0.50 | -43.7 / 0.88 | -30.8 / 0.50 | +3.4 / 0.91 |
| 2011-2020 | Brasil | -30.5 / 0.46 | -47.6 / 0.86 | -29.6 / 0.34 | +10.8 / 0.87 |
| 2021-2025 | Norte | - | -48.0 / 0.64 | -31.0 / 0.51 | +3.3 / 0.79 |
| 2021-2025 | Nordeste | - | -54.2 / 0.88 | -34.2 / 0.34 | ⚠️ +10.4 / 0.89 |
| 2021-2025 | Centro-Oeste | - | -51.2 / 0.76 | -33.5 / 0.75 | +3.6 / 0.88 |
| 2021-2025 | Sudeste | - | ⚠️ -49.6 / 0.81 | -34.9 / 0.68 | +9.5 / 0.90 |
| 2021-2025 | Sul | - | -47.1 / 0.77 | -31.4 / 0.72 | +1.6 / 0.90 |
| 2021-2025 | Brasil | - | -50.2 / 0.69 | -32.7 / 0.50 | +5.3 / 0.88 |

##### ET real

| Década | Região | gldas20 | gldas21 | mod16 | terraclimate |
|---|---|---|---|---|---|
| 1961-1970 | Norte | ⚠️ -10.8 / 0.34 | - | - | +6.8 / 0.37 |
| 1961-1970 | Nordeste | ⚠️ -10.6 / 0.75 | - | - | -4.1 / 0.59 |
| 1961-1970 | Centro-Oeste | ⚠️ -11.6 / 0.37 | - | - | +7.2 / 0.31 |
| 1961-1970 | Sudeste | -2.2 / 0.46 | - | - | +8.7 / 0.50 |
| 1961-1970 | Sul | -6.0 / 0.13 | - | - | -0.5 / -0.20 |
| 1961-1970 | Brasil | ⚠️ -9.8 / 0.62 | - | - | +4.9 / 0.57 |
| 1971-1980 | Norte | -3.9 / 0.43 | - | - | +6.9 / 0.37 |
| 1971-1980 | Nordeste | -2.1 / 0.66 | - | - | +1.6 / 0.64 |
| 1971-1980 | Centro-Oeste | -4.6 / 0.30 | - | - | +6.6 / 0.47 |
| 1971-1980 | Sudeste | +0.5 / 0.44 | - | - | +7.3 / 0.38 |
| 1971-1980 | Sul | -1.8 / 0.36 | - | - | +0.4 / 0.00 |
| 1971-1980 | Brasil | -3.2 / 0.56 | - | - | +5.6 / 0.53 |
| 1981-1990 | Norte | -4.8 / 0.31 | - | - | +7.2 / 0.56 |
| 1981-1990 | Nordeste | +0.3 / 0.82 | - | - | ⚠️ +5.3 / 0.72 |
| 1981-1990 | Centro-Oeste | -1.6 / 0.68 | - | - | +9.3 / 0.67 |
| 1981-1990 | Sudeste | ⚠️ +6.1 / 0.60 | - | - | +12.2 / 0.38 |
| 1981-1990 | Sul | -2.3 / 0.48 | - | - | +2.0 / 0.04 |
| 1981-1990 | Brasil | -2.2 / 0.64 | - | - | +7.5 / 0.65 |
| 1991-2000 | Norte | -7.1 / 0.46 | - | - | +8.1 / 0.52 |
| 1991-2000 | Nordeste | -0.4 / 0.74 | - | - | +3.2 / 0.68 |
| 1991-2000 | Centro-Oeste | -5.5 / 0.47 | - | - | +7.5 / 0.71 |
| 1991-2000 | Sudeste | +2.7 / 0.68 | - | - | +9.9 / 0.54 |
| 1991-2000 | Sul | -1.8 / 0.56 | - | - | +2.2 / 0.00 |
| 1991-2000 | Brasil | -4.6 / 0.53 | - | - | +7.0 / 0.67 |
| 2001-2010 | Norte | -3.9 / 0.47 | ⚠️ -14.7 / 0.43 | -16.9 / 0.34 | +12.6 / 0.51 |
| 2001-2010 | Nordeste | -6.8 / 0.75 | -6.4 / 0.86 | -18.3 / 0.78 | -3.3 / 0.67 |
| 2001-2010 | Centro-Oeste | -8.0 / 0.44 | -9.8 / 0.79 | ⚠️ +13.2 / 0.16 | +6.5 / 0.62 |
| 2001-2010 | Sudeste | -1.6 / 0.63 | ⚠️ -2.4 / 0.85 | ⚠️ +3.5 / 0.41 | +8.0 / 0.64 |
| 2001-2010 | Sul | -1.5 / 0.45 | -9.4 / 0.70 | ⚠️ +15.3 / 0.20 | +3.3 / 0.15 |
| 2001-2010 | Brasil | -4.7 / 0.54 | ⚠️ -11.2 / 0.69 | -8.8 / 0.40 | +7.9 / 0.66 |
| 2011-2020 | Norte | -2.6 / -0.05 | -20.8 / 0.42 | -16.1 / 0.06 | +10.9 / 0.64 |
| 2011-2020 | Nordeste | -4.7 / 0.84 | -13.5 / 0.75 | -21.7 / 0.77 | -1.2 / 0.82 |
| 2011-2020 | Centro-Oeste | -4.4 / 0.14 | -12.8 / 0.72 | -1.2 / 0.47 | +9.5 / 0.72 |
| 2011-2020 | Sudeste | +0.6 / 0.37 | -10.9 / 0.59 | -3.9 / 0.40 | +8.4 / 0.43 |
| 2011-2020 | Sul | +0.8 / 0.24 | -9.2 / 0.60 | +9.7 / 0.16 | +3.8 / 0.25 |
| 2011-2020 | Brasil | -2.6 / 0.07 | -16.7 / 0.62 | -11.6 / 0.24 | +8.2 / 0.71 |
| 2021-2025 | Norte | - | -21.5 / 0.33 | -19.3 / 0.22 | +8.7 / 0.90 |
| 2021-2025 | Nordeste | - | -9.2 / 0.87 | -21.1 / 0.83 | +0.0 / 0.82 |
| 2021-2025 | Centro-Oeste | - | -16.6 / 0.59 | +1.1 / 0.56 | +9.8 / 0.83 |
| 2021-2025 | Sudeste | - | -10.0 / 0.73 | -2.5 / 0.64 | +12.9 / 0.38 |
| 2021-2025 | Sul | - | -9.0 / 0.72 | +10.2 / 0.57 | ⚠️ +9.1 / 0.22 |
| 2021-2025 | Brasil | - | -17.2 / 0.45 | -13.0 / 0.47 | +8.1 / 0.88 |

##### Transpiração

| Década | Região | gldas20 | gldas21 |
|---|---|---|---|
| 1961-1970 | Norte | ⚠️ +31.7 / 0.41 | - |
| 1961-1970 | Nordeste | +13.4 / 0.48 | - |
| 1961-1970 | Centro-Oeste | ⚠️ +27.9 / 0.33 | - |
| 1961-1970 | Sudeste | +58.1 / 0.45 | - |
| 1961-1970 | Sul | ⚠️ +61.6 / 0.74 | - |
| 1961-1970 | Brasil | ⚠️ +32.8 / 0.39 | - |
| 1971-1980 | Norte | +46.8 / 0.61 | - |
| 1971-1980 | Nordeste | ⚠️ +26.5 / 0.47 | - |
| 1971-1980 | Centro-Oeste | +50.4 / 0.54 | - |
| 1971-1980 | Sudeste | +66.4 / 0.66 | - |
| 1971-1980 | Sul | +74.3 / 0.61 | - |
| 1971-1980 | Brasil | ⚠️ +48.5 / 0.58 | - |
| 1981-1990 | Norte | +41.0 / 0.70 | - |
| 1981-1990 | Nordeste | ⚠️ +24.4 / 0.73 | - |
| 1981-1990 | Centro-Oeste | ⚠️ +55.4 / 0.56 | - |
| 1981-1990 | Sudeste | ⚠️ +72.4 / 0.77 | - |
| 1981-1990 | Sul | +72.0 / 0.73 | - |
| 1981-1990 | Brasil | +46.7 / 0.63 | - |
| 1991-2000 | Norte | ⚠️ +35.9 / 0.74 | - |
| 1991-2000 | Nordeste | +20.0 / 0.59 | - |
| 1991-2000 | Centro-Oeste | +47.3 / 0.49 | - |
| 1991-2000 | Sudeste | ⚠️ +68.4 / 0.67 | - |
| 1991-2000 | Sul | +70.5 / 0.83 | - |
| 1991-2000 | Brasil | +41.5 / 0.67 | - |
| 2001-2010 | Norte | +43.2 / 0.79 | ⚠️ +6.7 / 0.83 |
| 2001-2010 | Nordeste | +13.6 / 0.55 | ⚠️ -5.2 / 0.80 |
| 2001-2010 | Centro-Oeste | ⚠️ +41.0 / 0.52 | +8.8 / 0.77 |
| 2001-2010 | Sudeste | +59.6 / 0.65 | ⚠️ +17.9 / 0.82 |
| 2001-2010 | Sul | +70.1 / 0.66 | +15.7 / 0.75 |
| 2001-2010 | Brasil | +41.9 / 0.63 | ⚠️ +7.3 / 0.79 |
| 2011-2020 | Norte | +46.1 / 0.64 | -5.7 / 0.51 |
| 2011-2020 | Nordeste | ⚠️ +11.5 / 0.45 | -13.6 / 0.66 |
| 2011-2020 | Centro-Oeste | +46.9 / 0.26 | +5.5 / 0.55 |
| 2011-2020 | Sudeste | ⚠️ +56.4 / 0.59 | +8.7 / 0.68 |
| 2011-2020 | Sul | +69.7 / 0.65 | +14.7 / 0.73 |
| 2011-2020 | Brasil | +44.3 / 0.27 | -1.6 / 0.42 |
| 2021-2025 | Norte | - | -5.1 / 0.39 |
| 2021-2025 | Nordeste | - | -12.8 / 0.76 |
| 2021-2025 | Centro-Oeste | - | ⚠️ -4.9 / 0.70 |
| 2021-2025 | Sudeste | - | ⚠️ -1.9 / 0.76 |
| 2021-2025 | Sul | - | ⚠️ +7.9 / 0.72 |
| 2021-2025 | Brasil | - | -4.7 / 0.51 |

##### Temperatura do solo

| Década | Região | gldas20 | gldas21 |
|---|---|---|---|
| 1961-1970 | Norte | -0.8 / 0.66 | - |
| 1961-1970 | Nordeste | +0.5 / 0.69 | - |
| 1961-1970 | Centro-Oeste | -0.2 / 0.62 | - |
| 1961-1970 | Sudeste | +0.1 / 0.88 | - |
| 1961-1970 | Sul | -0.0 / 0.92 | - |
| 1961-1970 | Brasil | -0.3 / 0.76 | - |
| 1971-1980 | Norte | -1.0 / 0.79 | - |
| 1971-1980 | Nordeste | +0.4 / 0.75 | - |
| 1971-1980 | Centro-Oeste | -0.2 / 0.79 | - |
| 1971-1980 | Sudeste | -0.3 / 0.85 | - |
| 1971-1980 | Sul | -0.1 / 0.93 | - |
| 1971-1980 | Brasil | -0.4 / 0.88 | - |
| 1981-1990 | Norte | -0.9 / 0.84 | - |
| 1981-1990 | Nordeste | +0.3 / 0.89 | - |
| 1981-1990 | Centro-Oeste | -0.3 / 0.84 | - |
| 1981-1990 | Sudeste | -0.4 / 0.94 | - |
| 1981-1990 | Sul | -0.1 / 0.96 | - |
| 1981-1990 | Brasil | -0.4 / 0.92 | - |
| 1991-2000 | Norte | -0.9 / 0.84 | - |
| 1991-2000 | Nordeste | +0.2 / 0.88 | - |
| 1991-2000 | Centro-Oeste | -0.4 / 0.84 | - |
| 1991-2000 | Sudeste | -0.4 / 0.89 | - |
| 1991-2000 | Sul | -0.3 / 0.93 | - |
| 1991-2000 | Brasil | -0.5 / 0.89 | - |
| 2001-2010 | Norte | -1.2 / 0.85 | +0.3 / 0.69 |
| 2001-2010 | Nordeste | +0.1 / 0.81 | +1.0 / 0.84 |
| 2001-2010 | Centro-Oeste | -0.2 / 0.79 | +1.3 / 0.79 |
| 2001-2010 | Sudeste | -0.4 / 0.91 | +1.3 / 0.90 |
| 2001-2010 | Sul | -0.2 / 0.95 | +0.8 / 0.97 |
| 2001-2010 | Brasil | -0.6 / 0.90 | +0.8 / 0.77 |
| 2011-2020 | Norte | -1.2 / 0.68 | +0.4 / 0.69 |
| 2011-2020 | Nordeste | +0.1 / 0.92 | +1.4 / 0.84 |
| 2011-2020 | Centro-Oeste | -0.4 / 0.59 | +1.3 / 0.78 |
| 2011-2020 | Sudeste | -0.2 / 0.67 | +1.5 / 0.86 |
| 2011-2020 | Sul | -0.2 / 0.94 | +1.1 / 0.94 |
| 2011-2020 | Brasil | -0.6 / 0.73 | +0.9 / 0.79 |
| 2021-2025 | Norte | - | ⚠️ +1.2 / 0.81 |
| 2021-2025 | Nordeste | - | +1.6 / 0.92 |
| 2021-2025 | Centro-Oeste | - | ⚠️ +1.8 / 0.91 |
| 2021-2025 | Sudeste | - | +1.7 / 0.88 |
| 2021-2025 | Sul | - | +1.5 / 0.95 |
| 2021-2025 | Brasil | - | ⚠️ +1.5 / 0.90 |

##### Temperatura da folha

| Década | Região | gldas20 | gldas21 |
|---|---|---|---|
| 1961-1970 | Norte | -1.2 / 0.66 | - |
| 1961-1970 | Nordeste | +0.1 / 0.69 | - |
| 1961-1970 | Centro-Oeste | -0.6 / 0.62 | - |
| 1961-1970 | Sudeste | -0.4 / 0.88 | - |
| 1961-1970 | Sul | -0.5 / 0.93 | - |
| 1961-1970 | Brasil | -0.7 / 0.77 | - |
| 1971-1980 | Norte | -1.3 / 0.78 | - |
| 1971-1980 | Nordeste | -0.0 / 0.74 | - |
| 1971-1980 | Centro-Oeste | -0.6 / 0.80 | - |
| 1971-1980 | Sudeste | -0.7 / 0.86 | - |
| 1971-1980 | Sul | -0.6 / 0.94 | - |
| 1971-1980 | Brasil | -0.8 / 0.87 | - |
| 1981-1990 | Norte | -1.2 / 0.84 | - |
| 1981-1990 | Nordeste | -0.2 / 0.88 | - |
| 1981-1990 | Centro-Oeste | -0.8 / 0.85 | - |
| 1981-1990 | Sudeste | -0.8 / 0.94 | - |
| 1981-1990 | Sul | -0.6 / 0.96 | - |
| 1981-1990 | Brasil | -0.9 / 0.92 | - |
| 1991-2000 | Norte | -1.3 / 0.83 | - |
| 1991-2000 | Nordeste | -0.3 / 0.88 | - |
| 1991-2000 | Centro-Oeste | -0.9 / 0.84 | - |
| 1991-2000 | Sudeste | -0.8 / 0.90 | - |
| 1991-2000 | Sul | -0.8 / 0.94 | - |
| 1991-2000 | Brasil | -0.9 / 0.89 | - |
| 2001-2010 | Norte | -1.6 / 0.84 | -0.2 / 0.72 |
| 2001-2010 | Nordeste | -0.3 / 0.81 | +0.6 / 0.84 |
| 2001-2010 | Centro-Oeste | -0.7 / 0.80 | +0.7 / 0.81 |
| 2001-2010 | Sudeste | -0.9 / 0.91 | +0.8 / 0.90 |
| 2001-2010 | Sul | -0.8 / 0.95 | +0.2 / 0.97 |
| 2001-2010 | Brasil | -1.0 / 0.90 | +0.3 / 0.79 |
| 2011-2020 | Norte | -1.6 / 0.68 | -0.1 / 0.70 |
| 2011-2020 | Nordeste | -0.3 / 0.92 | +0.9 / 0.84 |
| 2011-2020 | Centro-Oeste | -0.8 / 0.61 | +0.7 / 0.78 |
| 2011-2020 | Sudeste | -0.7 / 0.70 | +1.0 / 0.87 |
| 2011-2020 | Sul | -0.7 / 0.94 | +0.5 / 0.95 |
| 2011-2020 | Brasil | -1.1 / 0.74 | +0.4 / 0.78 |
| 2021-2025 | Norte | - | ⚠️ +0.7 / 0.81 |
| 2021-2025 | Nordeste | - | +1.1 / 0.91 |
| 2021-2025 | Centro-Oeste | - | ⚠️ +1.3 / 0.92 |
| 2021-2025 | Sudeste | - | +1.2 / 0.88 |
| 2021-2025 | Sul | - | +0.9 / 0.95 |
| 2021-2025 | Brasil | - | ⚠️ +1.0 / 0.89 |

##### Umidade do solo 0-5 cm

| Década | Região | gldas20 | gldas21 |
|---|---|---|---|
| 1961-1970 | Norte | -0.0 / 0.53 | - |
| 1961-1970 | Nordeste | -0.1 / 0.82 | - |
| 1961-1970 | Centro-Oeste | -0.1 / 0.43 | - |
| 1961-1970 | Sudeste | -0.1 / 0.67 | - |
| 1961-1970 | Sul | -0.0 / 0.70 | - |
| 1961-1970 | Brasil | -0.0 / 0.68 | - |
| 1971-1980 | Norte | -0.0 / 0.69 | - |
| 1971-1980 | Nordeste | -0.1 / 0.78 | - |
| 1971-1980 | Centro-Oeste | -0.1 / 0.63 | - |
| 1971-1980 | Sudeste | -0.1 / 0.75 | - |
| 1971-1980 | Sul | -0.0 / 0.84 | - |
| 1971-1980 | Brasil | -0.0 / 0.68 | - |
| 1981-1990 | Norte | -0.0 / 0.66 | - |
| 1981-1990 | Nordeste | -0.1 / 0.86 | - |
| 1981-1990 | Centro-Oeste | -0.1 / 0.77 | - |
| 1981-1990 | Sudeste | -0.1 / 0.86 | - |
| 1981-1990 | Sul | -0.0 / 0.80 | - |
| 1981-1990 | Brasil | -0.0 / 0.75 | - |
| 1991-2000 | Norte | -0.0 / 0.73 | - |
| 1991-2000 | Nordeste | -0.1 / 0.79 | - |
| 1991-2000 | Centro-Oeste | -0.1 / 0.72 | - |
| 1991-2000 | Sudeste | -0.1 / 0.79 | - |
| 1991-2000 | Sul | -0.0 / 0.84 | - |
| 1991-2000 | Brasil | -0.0 / 0.74 | - |
| 2001-2010 | Norte | -0.0 / 0.73 | +0.0 / 0.81 |
| 2001-2010 | Nordeste | -0.1 / 0.84 | -0.1 / 0.86 |
| 2001-2010 | Centro-Oeste | -0.1 / 0.65 | -0.1 / 0.83 |
| 2001-2010 | Sudeste | -0.1 / 0.80 | -0.1 / 0.86 |
| 2001-2010 | Sul | -0.0 / 0.83 | -0.0 / 0.87 |
| 2001-2010 | Brasil | -0.0 / 0.70 | -0.0 / 0.81 |
| 2011-2020 | Norte | -0.0 / 0.74 | +0.0 / 0.68 |
| 2011-2020 | Nordeste | -0.1 / 0.88 | -0.1 / 0.86 |
| 2011-2020 | Centro-Oeste | -0.1 / 0.67 | -0.1 / 0.79 |
| 2011-2020 | Sudeste | -0.1 / 0.70 | -0.1 / 0.79 |
| 2011-2020 | Sul | -0.0 / 0.82 | -0.0 / 0.87 |
| 2011-2020 | Brasil | -0.0 / 0.75 | -0.0 / 0.81 |
| 2021-2025 | Norte | - | +0.0 / 0.78 |
| 2021-2025 | Nordeste | - | -0.1 / 0.91 |
| 2021-2025 | Centro-Oeste | - | -0.0 / 0.79 |
| 2021-2025 | Sudeste | - | -0.1 / 0.80 |
| 2021-2025 | Sul | - | -0.0 / 0.79 |
| 2021-2025 | Brasil | - | -0.0 / 0.82 |

##### Umidade do solo 0-100 cm

| Década | Região | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|
| 1961-1970 | Norte | -0.0 / 0.58 | - | ⚠️ -206.3 / 0.47 |
| 1961-1970 | Nordeste | -0.0 / 0.86 | - | -133.0 / 0.82 |
| 1961-1970 | Centro-Oeste | -0.0 / 0.29 | - | -123.7 / 0.32 |
| 1961-1970 | Sudeste | -0.0 / 0.63 | - | -81.3 / 0.45 |
| 1961-1970 | Sul | -0.0 / 0.77 | - | -43.9 / 0.50 |
| 1961-1970 | Brasil | -0.0 / 0.64 | - | -151.4 / 0.57 |
| 1971-1980 | Norte | +0.0 / 0.74 | - | -217.1 / 0.74 |
| 1971-1980 | Nordeste | -0.0 / 0.76 | - | -137.9 / 0.75 |
| 1971-1980 | Centro-Oeste | -0.1 / 0.61 | - | -132.4 / 0.51 |
| 1971-1980 | Sudeste | -0.1 / 0.78 | - | -87.2 / 0.63 |
| 1971-1980 | Sul | -0.0 / 0.88 | - | -46.6 / 0.75 |
| 1971-1980 | Brasil | -0.0 / 0.70 | - | -159.6 / 0.68 |
| 1981-1990 | Norte | +0.0 / 0.73 | - | -211.3 / 0.72 |
| 1981-1990 | Nordeste | -0.0 / 0.92 | - | -124.3 / 0.89 |
| 1981-1990 | Centro-Oeste | -0.0 / 0.73 | - | -130.3 / 0.64 |
| 1981-1990 | Sudeste | -0.0 / 0.85 | - | -79.6 / 0.74 |
| 1981-1990 | Sul | -0.0 / 0.84 | - | -45.2 / 0.71 |
| 1981-1990 | Brasil | -0.0 / 0.73 | - | -153.2 / 0.68 |
| 1991-2000 | Norte | +0.0 / 0.80 | - | -207.3 / 0.79 |
| 1991-2000 | Nordeste | -0.0 / 0.86 | - | -115.1 / 0.87 |
| 1991-2000 | Centro-Oeste | -0.0 / 0.71 | - | -129.4 / 0.61 |
| 1991-2000 | Sudeste | -0.0 / 0.79 | - | -82.3 / 0.66 |
| 1991-2000 | Sul | -0.0 / 0.85 | - | -46.7 / 0.71 |
| 1991-2000 | Brasil | -0.0 / 0.73 | - | -150.0 / 0.76 |
| 2001-2010 | Norte | +0.0 / 0.74 | +0.0 / 0.85 | -206.5 / 0.74 |
| 2001-2010 | Nordeste | -0.0 / 0.87 | -0.0 / 0.92 | -120.4 / 0.80 |
| 2001-2010 | Centro-Oeste | -0.1 / 0.70 | -0.0 / 0.81 | -123.7 / 0.62 |
| 2001-2010 | Sudeste | -0.1 / 0.83 | -0.0 / 0.89 | -83.3 / 0.79 |
| 2001-2010 | Sul | -0.0 / 0.91 | +0.0 / 0.94 | -46.4 / 0.76 |
| 2001-2010 | Brasil | -0.0 / 0.72 | -0.0 / 0.81 | -149.6 / 0.70 |
| 2011-2020 | Norte | +0.0 / 0.83 | +0.0 / 0.70 | -203.2 / 0.87 |
| 2011-2020 | Nordeste | -0.0 / 0.91 | -0.0 / 0.82 | -108.9 / 0.79 |
| 2011-2020 | Centro-Oeste | -0.1 / 0.56 | -0.0 / 0.78 | -120.6 / 0.81 |
| 2011-2020 | Sudeste | -0.1 / 0.60 | -0.0 / 0.74 | -72.0 / 0.65 |
| 2011-2020 | Sul | -0.0 / 0.81 | +0.0 / 0.91 | -45.3 / 0.72 |
| 2011-2020 | Brasil | -0.0 / 0.72 | -0.0 / 0.77 | -144.1 / 0.80 |
| 2021-2025 | Norte | - | +0.0 / 0.85 | -185.0 / 0.98 |
| 2021-2025 | Nordeste | - | -0.0 / 0.94 | -112.8 / 0.88 |
| 2021-2025 | Centro-Oeste | - | -0.0 / 0.84 | -103.8 / 0.90 |
| 2021-2025 | Sudeste | - | -0.0 / 0.80 | -69.1 / 0.85 |
| 2021-2025 | Sul | - | +0.0 / 0.84 | -40.4 / 0.78 |
| 2021-2025 | Brasil | - | +0.0 / 0.88 | -132.9 / 0.98 |

##### Escoamento total

| Década | Região | gldas20 | gldas21 | terraclimate |
|---|---|---|---|---|
| 1961-1970 | Norte | ⚠️ -40.4 / 0.24 | - | ⚠️ -50.5 / 0.32 |
| 1961-1970 | Nordeste | ⚠️ -38.8 / 0.65 | - | ⚠️ -49.7 / 0.73 |
| 1961-1970 | Centro-Oeste | ⚠️ -16.0 / 0.23 | - | ⚠️ -30.7 / 0.13 |
| 1961-1970 | Sudeste | ⚠️ -23.8 / 0.28 | - | ⚠️ -32.5 / 0.41 |
| 1961-1970 | Sul | +2.1 / 0.71 | - | -0.0 / 0.66 |
| 1961-1970 | Brasil | -33.1 / 0.09 | - | -43.8 / 0.18 |
| 1971-1980 | Norte | -35.8 / 0.40 | - | -43.3 / 0.55 |
| 1971-1980 | Nordeste | ⚠️ -24.1 / 0.86 | - | ⚠️ -27.2 / 0.87 |
| 1971-1980 | Centro-Oeste | -55.1 / 0.53 | - | -59.8 / 0.53 |
| 1971-1980 | Sudeste | -30.0 / 0.82 | - | -33.8 / 0.82 |
| 1971-1980 | Sul | -6.3 / 0.78 | - | +2.8 / 0.79 |
| 1971-1980 | Brasil | -35.8 / 0.57 | - | -42.0 / 0.62 |
| 1981-1990 | Norte | -33.9 / 0.56 | - | -41.7 / 0.64 |
| 1981-1990 | Nordeste | -33.2 / 0.86 | - | -37.7 / 0.95 |
| 1981-1990 | Centro-Oeste | -47.2 / 0.66 | - | ⚠️ -49.8 / 0.68 |
| 1981-1990 | Sudeste | ⚠️ -20.8 / 0.86 | - | ⚠️ -19.1 / 0.89 |
| 1981-1990 | Sul | +1.3 / 0.83 | - | ⚠️ +7.1 / 0.84 |
| 1981-1990 | Brasil | -32.9 / 0.64 | - | -38.6 / 0.72 |
| 1991-2000 | Norte | -34.3 / 0.65 | - | -43.3 / 0.68 |
| 1991-2000 | Nordeste | ⚠️ -23.8 / 0.72 | - | ⚠️ -22.8 / 0.84 |
| 1991-2000 | Centro-Oeste | -48.0 / 0.63 | - | -53.7 / 0.68 |
| 1991-2000 | Sudeste | -24.0 / 0.64 | - | ⚠️ -25.6 / 0.68 |
| 1991-2000 | Sul | ⚠️ +2.9 / 0.81 | - | ⚠️ +8.9 / 0.82 |
| 1991-2000 | Brasil | -32.8 / 0.56 | - | -40.0 / 0.65 |
| 2001-2010 | Norte | -36.0 / 0.51 | ⚠️ -30.0 / 0.56 | -45.5 / 0.60 |
| 2001-2010 | Nordeste | -29.8 / 0.79 | -35.1 / 0.79 | ⚠️ -29.8 / 0.85 |
| 2001-2010 | Centro-Oeste | -55.1 / 0.55 | -47.9 / 0.77 | -61.3 / 0.66 |
| 2001-2010 | Sudeste | ⚠️ -40.5 / 0.67 | -43.2 / 0.84 | ⚠️ -46.1 / 0.79 |
| 2001-2010 | Sul | ⚠️ -12.4 / 0.79 | -19.1 / 0.85 | ⚠️ -9.6 / 0.83 |
| 2001-2010 | Brasil | -37.4 / 0.50 | ⚠️ -33.0 / 0.60 | -45.3 / 0.56 |
| 2011-2020 | Norte | -31.2 / 0.75 | -15.3 / 0.60 | -40.5 / 0.69 |
| 2011-2020 | Nordeste | ⚠️ -43.5 / 0.70 | ⚠️ -56.6 / 0.56 | -37.3 / 0.82 |
| 2011-2020 | Centro-Oeste | -53.6 / 0.49 | -46.4 / 0.73 | -60.2 / 0.66 |
| 2011-2020 | Sudeste | ⚠️ -43.8 / 0.73 | ⚠️ -63.3 / 0.52 | ⚠️ -44.3 / 0.75 |
| 2011-2020 | Sul | -7.2 / 0.76 | -18.0 / 0.86 | ⚠️ -9.7 / 0.85 |
| 2011-2020 | Brasil | -34.8 / 0.77 | -27.8 / 0.54 | -42.0 / 0.66 |
| 2021-2025 | Norte | - | ⚠️ +0.4 / 0.13 | -40.1 / 0.84 |
| 2021-2025 | Nordeste | - | ⚠️ -24.2 / 0.55 | -40.1 / 0.89 |
| 2021-2025 | Centro-Oeste | - | ⚠️ -18.4 / 0.70 | -57.9 / 0.81 |
| 2021-2025 | Sudeste | - | ⚠️ -31.1 / 0.65 | ⚠️ -47.9 / 0.90 |
| 2021-2025 | Sul | - | ⚠️ -9.2 / 0.89 | ⚠️ -10.1 / 0.90 |
| 2021-2025 | Brasil | - | ⚠️ -5.9 / 0.20 | -41.0 / 0.79 |

### BR-DWGD: artigos, site e relatório

Arquivo: `pesquisa/resultados_brdwgd/ANALISE_DOS_ARTIGOS.md`

#### O excesso de chuva depois de 2020 vem do BR-DWGD? Leitura dos artigos (26/11/2026)

Pedido do responsável: "analise esses dois documentos do BR-DWGD para verificarmos realmente se é ele que está prevendo
excesso ou não, e compare com os documentos oficiais das outras bases de dados".

##### 1. O que os dois artigos do BR-DWGD dizem

| | Xavier et al. 2016 (IJC 36: 2644–2659, doi 10.1002/joc.4518) | Xavier et al. 2022 (IJC, doi 10.1002/joc.7731) |
|---|---|---|
| Período | 1/1/1980 a 31/12/2013 | **1/1/1961 a 31/7/2020** |
| Resolução | 0,25° | 0,1° |
| Rede | 3.625 pluviômetros, 735 estações | 11.473 pluviômetros, 1.252 estações (642 convencionais, 610 automáticas), ANA e INMET por API |
| Chuva | IDW (5 vizinhos) | ADW (5 vizinhos) |
| Validação cruzada da chuva | R 0,61; Amazônia R 0,36 | R 0,653; viés 0,004 mm/dia; RMSE 8,2 mm; Amazônia R 0,38 |
| O fim do período | "atribuímos a queda de **2013** à demora dos órgãos em organizar e disponibilizar os dados" | "os anos recentes, **2019 e 2020**, têm uma quantidade **muito baixa** de dados de pluviômetros (...) supomos que os órgãos ainda não disponibilizaram os dados" |
| Avisos dos autores | Amazônia com 0,1 pluviômetro/1.000 km²; onde faltam estações o campo fica "liso" | o produto tem **valor limitado onde não há estação a 50 km**; a mudança da densidade de estações no tempo pode enganar a leitura de tendências; por isso entregam os controles **Count** (estações usadas) e **dist_nearest** (distância da estação mais próxima) |

O que isso significa para o SAB:
1. **Os dois artigos mostram o mesmo padrão**: o fim de cada versão é a parte mais fraca, porque os dados dos últimos
   anos ainda não chegaram (2013 na versão de 2016; 2019–2020 na de 2022).
2. **2021–2025 não está em nenhum artigo.** O que o asset `projects/ee-alexandrexavier/assets/BR-DWGD` tem depois de
   31/7/2020 é uma **extensão sem documentação publicada**: não sabemos que rede, quantas estações, nem se o método é o
   mesmo. Exatamente o período em que as 4 referências independentes acusam o salto.
3. O salto começa em **2020**, o ano que o próprio artigo diz ter "muito poucos dados" e cujo 2º semestre já é extensão.

##### 2. O que dizem os documentos oficiais das outras bases (de onde vem a chuva de cada uma)

| Base | Como a chuva é feita (documentação oficial) | Usa os pluviômetros da ANA/INMET? | Chuva do SAB em 2020–2024 em relação a ela (×2001–2015) |
|---|---|---|---|
| **GLDAS-2.1** (Rodell et al. 2004; README GES DISC) | modelo forçado pela chuva do GPCP 1DD (satélite ajustado ao GPCC mensal) | só pelo GPCC (rede global, via GTS) | **+8 a +12%** |
| **IMERG Final** (Huffman et al., ATBD v06/v07) | satélites de micro-ondas + infravermelho, calibrados mês a mês pelo GPCC | só pelo GPCC | **+7 a +9%** |
| **PERSIANN-CDR** (Ashouri et al. 2015, BAMS) | infravermelho + rede neural, ajustado ao GPCP mensal | só pelo GPCP/GPCC | **+9 a +14%** |
| **TerraClimate** (Abatzoglou et al. 2018, Sci. Data) | climatologia WorldClim + anomalias do CRU TS (estações) e JRA-55 | só pelo CRU (rede global) | **+11%** |
| **CHIRPS v2** (Funk et al. 2015, Sci. Data) | satélite infravermelho + climatologia + **mistura com estações** (inclui redes nacionais) | **em parte** (o CHIRPS mistura estações; pode ter parte da mesma rede) | **0 a +5%** |
| **ERA5-Land** (Muñoz-Sabater et al. 2021, ESSD) | reanálise; a chuva é do modelo, **não assimila pluviômetros** | não | (é a base corrigida pela V1.8; não serve de juiz da chuva) |

O ponto decisivo: **quatro famílias de produtos feitas de jeitos completamente diferentes** (modelo de superfície,
micro-ondas, infravermelho com rede neural, interpolação de anomalias do CRU) mudam a relação com o SAB **no mesmo ano
(2020) e no mesmo sentido**, depois de 40 anos estáveis (±3%). Para o problema estar nelas, as quatro teriam de errar
juntas e para menos a partir de 2020. A única fonte que muda de natureza exatamente em 2020 é o BR-DWGD (fim do artigo,
rede rala, extensão sem documentação). O CHIRPS concordar mais é coerente: ele **também usa estações**, então pode
compartilhar parte do mesmo viés.

##### 3. Conclusão (provável, ainda não definitiva)
- **Sim, o mais provável é que o excesso venha do BR-DWGD de 2020 em diante**, não das outras bases.
- O mecanismo ainda não está provado. Rede rala no ADW tende a aumentar os dias com chuva e a reduzir a intensidade
  (o campo "espalha" a chuva de poucos pluviômetros). Uma mudança na composição da rede (mais estações automáticas ou
  telemétricas, outras regiões) também pode mudar o total. Quem responde é o `pesquisa/investigar_brdwgd.py` (rodando
  desde 26/11 10h30): total, dias ≥ 1 mm, intensidade e cobertura ano a ano contra CHIRPS e ERA5, mais as bandas e
  propriedades de cada ano (se o asset tiver Count/dist_nearest, dá para ver a rede encolher).
- **Consequência para a V1.8:** as 60 razões do C3 saem de 2021–2025, justamente o trecho suspeito. Se o BR-DWGD estiver
  ~9% alto ali, a V1.8 empurra a chuva de 2026 ~9% para cima (o Sul +15,5% × CHIRPS é coerente com isso). **A
  suspensão do merge está confirmada pela leitura dos artigos.**
- **Caminho proposto (só com autorização):** refazer as razões do C3 com anos que os artigos cobrem com rede cheia
  (ex.: 2010–2018), repetir o teste fora da amostra da fase 1 com essa janela (protocolo novo congelado antes) e só
  então decidir a V1.8. O histórico 1961–2019 não é afetado; 2020–2025 do banco passa a ter um aviso (e, no M5, é
  candidato a ajuste na leitura, se confirmado por 2 referências — já está: 4).

##### 4. Correção depois do site oficial (26/11/2026, ~11h15)
Fonte: https://sites.google.com/site/alexandrecandidoxavierufes/brazilian-daily-weather-gridded-data (texto salvo em
`fontes/site_brdwgd_26-11-2026.txt`) e o relatório da versão v_3.2.4 (rascunho de 17/04/2026, Google Drive
1BXtsNRcq3JYmO-RAIMOOIyqJI-mOpU7S; figura dos pluviômetros em `fontes/relatorio_v3_2_4_pluviometros.png`).

**Notas de versão:** v_3.1 (mar/2023: chuva de 2001–2022 com mais pluviômetros); v_3.2.1 e v_3.2.2 (2023: arquivos e
contorno); v_3.2.3 (dez/2024: até 20/03/2024, projeto Climaterna); **v_3.2.4 (abr/2026: 1961–2025; no Earth Engine em
mai/2026)**. Relatório da v_3.2.4: 15.116 pluviômetros (11.632 manuais; 3.484 automáticos: 2.876 da ANA e 608 do INMET);
ADW na chuva; validação cruzada com R 0,648 e viés 0,001 mm/dia.

**O que muda na seção 1:** a extensão depois de 2020 **está documentada** (versões e relatório). E, na v_3.2.4, a rede de
2020–2024 **não é rala**: ~5.700 pluviômetros, perto do máximo histórico (o "muito poucos dados em 2019–2020" do artigo
de 2022 valia para a versão antiga). Portanto **a explicação "rede rala" não vale para 2020–2024**. Ela vale para o
**fim de 2025**: a figura mostra a rede despencando para ~1.000–2.000 nos últimos meses (de novo, dados ainda não
liberados).

**O que o site e o relatório não respondem:** (1) o relatório é rascunho, sem texto sobre quais pluviômetros entraram
em cada versão; (2) a validação cruzada compara a grade com os próprios pluviômetros: viés ≈ 0 mostra que a
interpolação é fiel à rede, **não** que a rede está certa; um viés da própria rede (composição, sensores) não aparece
nessa conta; (3) não há comparação com fontes independentes.

**Mudança na rede que coincide com o salto:** a figura mostra a parte manual subindo de ~4.400 (2016) para ~5.000
(2020–2024) e as automáticas/mescladas mudando em 2015–2024. O salto da chuva é maior no **Norte e Nordeste** (+20%
contra GLDAS-2.1, IMERG, PERSIANN; +7 a +10% até contra o CHIRPS) e menor no Sudeste, onde a rede é densa há décadas.

**Ressalva sobre as referências:** IMERG, PERSIANN-CDR (via GPCP) e GLDAS-2.1 (via GPCP) são todos ajustados ao GPCC,
cuja versão mais completa (Full Data) termina em 2020; depois entra a de monitoramento, com menos estações. Elas podem
mudar juntas, então valem como **uma** família, não três. Ainda assim, o TerraClimate (CRU, sem GPCC) e o CHIRPS (rede
própria) também mostram o salto: são **3 famílias de pluviômetros diferentes** apontando para o mesmo lado. O ERA5-Land
(sem pluviômetro nenhum) será a 4ª, no `investigar_brdwgd.py` (BR/ERA5 ano a ano).

**Conclusão revista:** o BR-DWGD continua sendo o suspeito mais provável, **mas não está provado**, e a causa não é a rede
rala (exceto no fim de 2025). A hipótese principal passa a ser **a composição da rede** (pluviômetros que entraram nas
versões 3.1–3.2.4, sobretudo no Norte e Nordeste). Para a V1.8, a recomendação fica: razões do C3 de anos estáveis
(2010–2019) e **nunca do fim de 2025**.

##### 5. O que o BR-DWGD bruto mostrou (`investigar_brdwgd.py`, 26/11/2026, ~09h30)
- **O banco é o BR-DWGD bruto:** SAB/BR = 1,000 em todos os anos de 1961 a 2025 (Brasil e regiões).
- **Metadados iguais em todos os anos:** 7 bandas (pr, Tmax, Tmin, Rs, RH, u2, ET) com as mesmas escalas; **o asset
  não traz os controles da rede** (número de estações e distância à mais próxima): o A4 só pode ser feito com os
  arquivos `pr_Control` (NetCDF) da v_3.2.4.
- **Contra o ERA5-Land, que não usa pluviômetro nenhum** (Brasil, total anual, relativo a 2001–2015): de −5% a +2% em
  1981–2018; **+5,6% (2019), +7,5% (2020), +8,8% (2021), +9,5% (2022), +16,0% (2023), +16,1% (2024), +8,3% (2025)**.
  É a 4ª família independente (F5) com o mesmo degrau.
- **Como o excesso se forma:** contra o CHIRPS, o BR-DWGD passa a ter **chuva mais forte por dia chuvoso** (+3 a
  +14%), com dias de chuva até um pouco menos frequentes; contra o ERA5-Land, mais dias ≥ 1 mm (+8 a +15%). Os dois
  apontam para mais chuva por dia na grade nova, compatível com mudança na rede ou no tratamento dos dados, não com o
  clima (que mudaria as testemunhas também).

### BR-DWGD bruto ano a ano

Arquivo: `pesquisa/resultados_brdwgd/RESULTADOS.md`

#### O BR-DWGD bruto, ano a ano (1961–2025)

Médias regionais nos pixels entregues. total = chuva do ano (mm); dias = dias com ≥ 1 mm; int = total / dias (mm por dia de chuva); n = pixel-dias válidos no ano (cobertura). BR = BR-DWGD bruto; SAB = o que o banco entrega; CHIRPS diário e ERA5-Land bruto como comparação. Razões em relação à média de 2001–2015.

##### Metadados (1ª imagem de cada ano)

| Ano | Imagens | Bandas | Propriedades |
|---|---|---|---|
| 1961 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1962 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1963 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1964 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1965 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1966 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1967 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1968 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1969 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1970 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1971 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1972 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1973 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1974 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1975 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1976 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1977 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1978 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1979 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1980 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1981 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1982 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1983 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1984 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1985 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1986 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1987 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1988 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1989 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1990 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1991 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1992 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1993 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1994 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1995 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1996 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1997 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1998 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 1999 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2000 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2001 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2002 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2003 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2004 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2005 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2006 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2007 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2008 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2009 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2010 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2011 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2012 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2013 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2014 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2015 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2016 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2017 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2018 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2019 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2020 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2021 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2022 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2023 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2024 | 366 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |
| 2025 | 365 | u2 Tmin pr Tmax RH ET Rs | BAND_ET_ADD BAND_ET_MULT BAND_ET_UNIT BAND_RH_ADD BAND_RH_MULT BAND_RH_UNIT BAND_Rs_ADD BAND_Rs_MULT BAND_Rs_UNIT BAND_Tmax_ADD BAND_Tmax_MULT BAND_Tmax_UNIT BAND_Tmin_ADD BAND_Tmin_MULT BAND_Tmin_UNIT BAND_pr_ADD BAND_pr_MULT BAND_pr_UNIT BAND_u2_ADD BAND_u2_MULT BAND_u2_UNIT contact day month paper site system:asset_size system:band_names system:bands system:footprint system:id system:index system:time_end system:time_start system:version year |

##### Norte

| Ano | BR total | SAB/BR | BR/CHIRPS (total) | BR/CHIRPS (dias) | BR/CHIRPS (intens.) | BR/ERA5 (total) | BR/ERA5 (dias) | cobertura BR (n) |
|---|---|---|---|---|---|---|---|---|
| 1961 | 2238 | 1.000 | - | - | - | +53.1% | +30.5% | 365 |
| 1962 | 2389 | 1.000 | - | - | - | +20.5% | +11.4% | 365 |
| 1963 | 2136 | 1.000 | - | - | - | +21.3% | +13.5% | 365 |
| 1964 | 2494 | 1.000 | - | - | - | +24.3% | +14.0% | 366 |
| 1965 | 2329 | 1.000 | - | - | - | +29.9% | +14.6% | 365 |
| 1966 | 2210 | 1.000 | - | - | - | -8.5% | -3.1% | 365 |
| 1967 | 2196 | 1.000 | - | - | - | +1.6% | +0.3% | 365 |
| 1968 | 2357 | 1.000 | - | - | - | +5.3% | +6.7% | 366 |
| 1969 | 2164 | 1.000 | - | - | - | +18.2% | +6.2% | 365 |
| 1970 | 2212 | 1.000 | - | - | - | -5.1% | -0.7% | 365 |
| 1971 | 2321 | 1.000 | - | - | - | -5.0% | -6.2% | 365 |
| 1972 | 2229 | 1.000 | - | - | - | -2.0% | -3.0% | 366 |
| 1973 | 2456 | 1.000 | - | - | - | +2.6% | -1.5% | 365 |
| 1974 | 2458 | 1.000 | - | - | - | +3.1% | -4.5% | 365 |
| 1975 | 2395 | 1.000 | - | - | - | +1.3% | -4.1% | 365 |
| 1976 | 2210 | 1.000 | - | - | - | -4.7% | -6.7% | 366 |
| 1977 | 2351 | 1.000 | - | - | - | -0.4% | -4.5% | 365 |
| 1978 | 2360 | 1.000 | - | - | - | -0.5% | -6.4% | 365 |
| 1979 | 2231 | 1.000 | - | - | - | +2.2% | -6.7% | 365 |
| 1980 | 2069 | 1.000 | - | - | - | -1.4% | -9.8% | 366 |
| 1981 | 2012 | 1.000 | -1.0% | -3.8% | +0.5% | -3.8% | -9.7% | 365 |
| 1982 | 2236 | 1.000 | -0.3% | -0.3% | -2.3% | +4.3% | -7.9% | 365 |
| 1983 | 1869 | 1.000 | +1.9% | +9.9% | -9.4% | -7.0% | -13.0% | 365 |
| 1984 | 2445 | 1.000 | +3.4% | +0.5% | +0.5% | +0.6% | -7.1% | 366 |
| 1985 | 2474 | 1.000 | +4.9% | +7.6% | -4.7% | +2.2% | -7.5% | 365 |
| 1986 | 2371 | 1.000 | +6.6% | +14.9% | -9.3% | -1.9% | -7.5% | 365 |
| 1987 | 2061 | 1.000 | +4.8% | +11.6% | -8.2% | -2.0% | -8.5% | 365 |
| 1988 | 2437 | 1.000 | +6.2% | +8.2% | -4.1% | +1.4% | -4.0% | 366 |
| 1989 | 2539 | 1.000 | +3.4% | +2.3% | -1.2% | +2.2% | -1.7% | 365 |
| 1990 | 2198 | 1.000 | +3.4% | +8.4% | -6.8% | +1.5% | -4.6% | 365 |
| 1991 | 2125 | 1.000 | +3.8% | +12.9% | -10.1% | -0.7% | -4.4% | 365 |
| 1992 | 1923 | 1.000 | +1.3% | +9.9% | -9.9% | -4.8% | -5.5% | 366 |
| 1993 | 2289 | 1.000 | +2.7% | -5.3% | +6.0% | -0.8% | -2.6% | 365 |
| 1994 | 2328 | 1.000 | +3.0% | +1.3% | -0.6% | +0.5% | -3.1% | 365 |
| 1995 | 2159 | 1.000 | +3.3% | +3.5% | -2.5% | -0.4% | -3.9% | 365 |
| 1996 | 2283 | 1.000 | +2.7% | -0.5% | +0.9% | -3.0% | -5.9% | 366 |
| 1997 | 2004 | 1.000 | +1.6% | +4.7% | -5.2% | -2.7% | -4.7% | 365 |
| 1998 | 2029 | 1.000 | +2.1% | +4.5% | -4.4% | -2.1% | -7.6% | 365 |
| 1999 | 2331 | 1.000 | +1.0% | -4.6% | +3.5% | -4.9% | -6.7% | 365 |
| 2000 | 2376 | 1.000 | +3.9% | -1.6% | +3.2% | -1.7% | -6.0% | 366 |
| 2001 | 2254 | 1.000 | +3.4% | +0.7% | +0.3% | +0.5% | -4.9% | 365 |
| 2002 | 2207 | 1.000 | +3.0% | +3.4% | -2.7% | +2.5% | -3.7% | 365 |
| 2003 | 2154 | 1.000 | +2.0% | +2.1% | -2.3% | -2.4% | -5.1% | 365 |
| 2004 | 2270 | 1.000 | +3.6% | +1.2% | +0.0% | +0.9% | -3.4% | 366 |
| 2005 | 2193 | 1.000 | -0.3% | -3.9% | +1.4% | -1.5% | -2.5% | 365 |
| 2006 | 2287 | 1.000 | +0.0% | -2.8% | +0.6% | +0.1% | -0.1% | 365 |
| 2007 | 2161 | 1.000 | -0.9% | +1.0% | -4.0% | +0.0% | +0.7% | 365 |
| 2008 | 2365 | 1.000 | +0.9% | -4.4% | +3.1% | -1.1% | +0.4% | 366 |
| 2009 | 2361 | 1.000 | +1.9% | -2.4% | +2.0% | +0.3% | +0.4% | 365 |
| 2010 | 2080 | 1.000 | -1.2% | -1.9% | -1.6% | -1.2% | +0.0% | 365 |
| 2011 | 2275 | 1.000 | -0.8% | -4.9% | +2.0% | -4.4% | -0.1% | 365 |
| 2012 | 2196 | 1.000 | -0.1% | -2.7% | +0.3% | +0.6% | +1.9% | 366 |
| 2013 | 2369 | 1.000 | -1.8% | +0.0% | -4.0% | -0.1% | +1.1% | 365 |
| 2014 | 2312 | 1.000 | +0.4% | +4.7% | -6.3% | +1.1% | +2.0% | 365 |
| 2015 | 1958 | 1.000 | -0.1% | +6.5% | -8.3% | -2.8% | +1.8% | 365 |
| 2016 | 2108 | 1.000 | -1.5% | +0.2% | -4.0% | -4.0% | -2.6% | 366 |
| 2017 | 2271 | 1.000 | -1.6% | -3.2% | -0.6% | +0.1% | +0.1% | 365 |
| 2018 | 2335 | 1.000 | +1.7% | -2.2% | +1.7% | +0.8% | +1.1% | 365 |
| 2019 | 2367 | 1.000 | +2.9% | -0.4% | +0.9% | +4.8% | +3.8% | 365 |
| 2020 | 2311 | 1.000 | +7.3% | -5.4% | +10.8% | +8.5% | +8.6% | 366 |
| 2021 | 2594 | 1.000 | +5.1% | -3.4% | +6.3% | +9.4% | +8.2% | 365 |
| 2022 | 2390 | 1.000 | +3.0% | -4.2% | +5.1% | +9.4% | +10.9% | 365 |
| 2023 | 2096 | 1.000 | +3.5% | -2.8% | +4.1% | +16.0% | +16.5% | 365 |
| 2024 | 2104 | 1.000 | +7.4% | -5.0% | +10.4% | +19.6% | +18.4% | 366 |
| 2025 | 2352 | 1.000 | +7.9% | -10.0% | +17.1% | +7.5% | +9.3% | 365 |

##### Nordeste

| Ano | BR total | SAB/BR | BR/CHIRPS (total) | BR/CHIRPS (dias) | BR/CHIRPS (intens.) | BR/ERA5 (total) | BR/ERA5 (dias) | cobertura BR (n) |
|---|---|---|---|---|---|---|---|---|
| 1961 | 888 | 1.000 | - | - | - | +3.2% | +11.2% | 365 |
| 1962 | 957 | 1.000 | - | - | - | +19.1% | +18.1% | 365 |
| 1963 | 989 | 1.000 | - | - | - | +0.6% | +5.8% | 365 |
| 1964 | 1300 | 1.000 | - | - | - | +8.8% | +9.8% | 366 |
| 1965 | 956 | 1.000 | - | - | - | +21.9% | +11.4% | 365 |
| 1966 | 1017 | 1.000 | - | - | - | +6.0% | +6.2% | 365 |
| 1967 | 1132 | 1.000 | - | - | - | -1.0% | +8.7% | 365 |
| 1968 | 1070 | 1.000 | - | - | - | +6.3% | +7.4% | 366 |
| 1969 | 1019 | 1.000 | - | - | - | +25.6% | +23.5% | 365 |
| 1970 | 895 | 1.000 | - | - | - | +4.7% | +8.5% | 365 |
| 1971 | 987 | 1.000 | - | - | - | -16.3% | -4.2% | 365 |
| 1972 | 919 | 1.000 | - | - | - | -4.1% | +1.7% | 366 |
| 1973 | 1103 | 1.000 | - | - | - | -6.1% | -0.4% | 365 |
| 1974 | 1440 | 1.000 | - | - | - | -0.1% | +4.1% | 365 |
| 1975 | 1099 | 1.000 | - | - | - | +6.2% | +10.3% | 365 |
| 1976 | 850 | 1.000 | - | - | - | -4.5% | +0.5% | 366 |
| 1977 | 1135 | 1.000 | - | - | - | -6.4% | +0.5% | 365 |
| 1978 | 1126 | 1.000 | - | - | - | -11.4% | -3.8% | 365 |
| 1979 | 960 | 1.000 | - | - | - | -20.0% | -5.3% | 365 |
| 1980 | 1037 | 1.000 | - | - | - | -13.1% | -7.3% | 366 |
| 1981 | 853 | 1.000 | +2.3% | -3.5% | +5.1% | -2.4% | -4.7% | 365 |
| 1982 | 789 | 1.000 | -1.0% | +7.4% | -8.5% | -4.5% | -2.5% | 365 |
| 1983 | 740 | 1.000 | +2.3% | +6.6% | -4.8% | -5.4% | -5.3% | 365 |
| 1984 | 999 | 1.000 | +2.4% | +5.0% | -3.3% | -0.6% | +1.3% | 366 |
| 1985 | 1661 | 1.000 | +8.5% | +6.4% | +1.1% | -1.6% | +2.5% | 365 |
| 1986 | 1056 | 1.000 | +4.9% | +9.1% | -4.7% | -3.9% | -1.3% | 365 |
| 1987 | 796 | 1.000 | +2.0% | +6.5% | -5.0% | -4.6% | -4.6% | 365 |
| 1988 | 1111 | 1.000 | +5.2% | +7.0% | -2.5% | -2.5% | +0.3% | 366 |
| 1989 | 1285 | 1.000 | +5.5% | +4.0% | +0.6% | -1.1% | +3.2% | 365 |
| 1990 | 694 | 1.000 | +0.8% | +7.9% | -7.3% | +5.0% | -0.2% | 365 |
| 1991 | 867 | 1.000 | -0.1% | -0.1% | -0.8% | -6.5% | -1.8% | 365 |
| 1992 | 973 | 1.000 | +7.2% | +3.3% | +2.9% | +0.6% | +1.2% | 366 |
| 1993 | 632 | 1.000 | -3.3% | -15.8% | +13.9% | -4.9% | -2.4% | 365 |
| 1994 | 1023 | 1.000 | +4.0% | +4.3% | -1.1% | +3.2% | +4.6% | 365 |
| 1995 | 1077 | 1.000 | +5.5% | +4.7% | -0.0% | -8.4% | -2.5% | 365 |
| 1996 | 961 | 1.000 | +3.0% | +3.3% | -1.0% | -8.8% | -2.7% | 366 |
| 1997 | 989 | 1.000 | +4.6% | +5.7% | -1.8% | -1.9% | -0.1% | 365 |
| 1998 | 723 | 1.000 | -0.6% | -3.9% | +2.7% | -8.3% | -7.0% | 365 |
| 1999 | 1021 | 1.000 | +4.5% | -0.9% | +4.6% | -6.8% | -1.6% | 365 |
| 2000 | 1133 | 1.000 | +6.9% | +9.5% | -3.2% | +6.1% | +2.0% | 366 |
| 2001 | 829 | 1.000 | -0.9% | -3.3% | +1.7% | -0.3% | -0.9% | 365 |
| 2002 | 952 | 1.000 | +3.0% | +6.1% | -3.7% | -0.1% | -1.5% | 365 |
| 2003 | 852 | 1.000 | +2.4% | +3.5% | -1.9% | +1.8% | -0.5% | 365 |
| 2004 | 1144 | 1.000 | +8.0% | +6.6% | +0.5% | +4.9% | +3.8% | 366 |
| 2005 | 968 | 1.000 | +2.7% | +1.9% | +0.0% | +2.7% | +1.8% | 365 |
| 2006 | 979 | 1.000 | +0.0% | +0.0% | -0.8% | -1.6% | +0.2% | 365 |
| 2007 | 818 | 1.000 | -1.1% | +0.3% | -2.2% | +2.1% | +0.8% | 365 |
| 2008 | 1048 | 1.000 | -1.2% | -6.8% | +5.2% | -0.5% | +0.8% | 366 |
| 2009 | 1198 | 1.000 | +2.7% | -1.5% | +3.4% | -3.5% | -1.6% | 365 |
| 2010 | 876 | 1.000 | +2.6% | +6.4% | -4.3% | -0.0% | -2.0% | 365 |
| 2011 | 1064 | 1.000 | +3.4% | +1.7% | +0.9% | +1.1% | +0.3% | 365 |
| 2012 | 597 | 1.000 | -6.4% | -8.7% | +1.8% | -1.4% | +0.0% | 366 |
| 2013 | 869 | 1.000 | -0.0% | -1.8% | +1.0% | +0.0% | +1.1% | 365 |
| 2014 | 820 | 1.000 | -8.7% | -0.5% | -9.0% | +3.9% | -1.5% | 365 |
| 2015 | 649 | 1.000 | -12.3% | -2.4% | -10.8% | +1.9% | -3.9% | 365 |
| 2016 | 788 | 1.000 | -0.8% | -3.0% | +1.4% | -4.5% | -6.0% | 366 |
| 2017 | 839 | 1.000 | -3.4% | -2.4% | -1.8% | +1.6% | +1.0% | 365 |
| 2018 | 980 | 1.000 | +1.3% | -4.1% | +4.7% | +4.4% | -1.7% | 365 |
| 2019 | 873 | 1.000 | -2.0% | -5.2% | +2.5% | +3.4% | +2.6% | 365 |
| 2020 | 1199 | 1.000 | +8.0% | -5.1% | +12.9% | +7.2% | +7.1% | 366 |
| 2021 | 1041 | 1.000 | +7.0% | -2.9% | +9.3% | +14.4% | +16.2% | 365 |
| 2022 | 1162 | 1.000 | +9.8% | +2.2% | +6.5% | +13.2% | +11.9% | 365 |
| 2023 | 828 | 1.000 | +7.1% | -2.4% | +8.8% | +18.1% | +11.8% | 365 |
| 2024 | 1035 | 1.000 | +9.5% | -1.6% | +10.5% | +15.6% | +12.0% | 366 |
| 2025 | 892 | 1.000 | +9.1% | -5.6% | +14.7% | +22.9% | +20.5% | 365 |

##### Centro-Oeste

| Ano | BR total | SAB/BR | BR/CHIRPS (total) | BR/CHIRPS (dias) | BR/CHIRPS (intens.) | BR/ERA5 (total) | BR/ERA5 (dias) | cobertura BR (n) |
|---|---|---|---|---|---|---|---|---|
| 1961 | 1484 | 1.000 | - | - | - | +51.2% | +53.5% | 365 |
| 1962 | 1619 | 1.000 | - | - | - | -13.4% | -2.1% | 365 |
| 1963 | 1178 | 1.000 | - | - | - | -15.3% | -2.1% | 365 |
| 1964 | 1652 | 1.000 | - | - | - | -11.2% | +0.7% | 366 |
| 1965 | 1737 | 1.000 | - | - | - | -38.9% | -13.4% | 365 |
| 1966 | 1430 | 1.000 | - | - | - | -46.9% | -19.1% | 365 |
| 1967 | 1331 | 1.000 | - | - | - | -34.0% | -6.3% | 365 |
| 1968 | 1517 | 1.000 | - | - | - | -14.2% | +5.7% | 366 |
| 1969 | 1390 | 1.000 | - | - | - | +17.5% | +17.5% | 365 |
| 1970 | 1406 | 1.000 | - | - | - | -6.0% | +4.5% | 365 |
| 1971 | 1488 | 1.000 | - | - | - | -9.0% | -0.7% | 365 |
| 1972 | 1737 | 1.000 | - | - | - | +11.4% | +5.3% | 366 |
| 1973 | 1596 | 1.000 | - | - | - | +2.6% | -0.2% | 365 |
| 1974 | 1723 | 1.000 | - | - | - | +16.1% | +4.4% | 365 |
| 1975 | 1514 | 1.000 | - | - | - | +10.5% | +5.5% | 365 |
| 1976 | 1693 | 1.000 | - | - | - | -2.1% | -3.3% | 366 |
| 1977 | 1718 | 1.000 | - | - | - | -1.1% | -0.9% | 365 |
| 1978 | 1755 | 1.000 | - | - | - | +11.0% | +1.4% | 365 |
| 1979 | 1713 | 1.000 | - | - | - | +1.3% | -3.1% | 365 |
| 1980 | 1847 | 1.000 | - | - | - | +7.0% | -1.0% | 366 |
| 1981 | 1653 | 1.000 | +0.9% | +4.5% | -3.5% | +1.1% | -0.4% | 365 |
| 1982 | 1782 | 1.000 | +0.2% | +2.1% | -2.0% | -3.6% | -9.4% | 365 |
| 1983 | 1761 | 1.000 | +3.4% | +7.1% | -3.5% | -8.8% | -7.9% | 365 |
| 1984 | 1496 | 1.000 | -1.2% | +2.5% | -3.7% | -7.5% | -5.8% | 366 |
| 1985 | 1611 | 1.000 | +0.4% | +7.3% | -6.5% | -2.7% | -3.4% | 365 |
| 1986 | 1596 | 1.000 | +2.8% | +18.6% | -13.4% | -1.9% | -1.8% | 365 |
| 1987 | 1599 | 1.000 | +3.9% | +15.2% | -9.9% | -2.8% | -4.8% | 365 |
| 1988 | 1619 | 1.000 | +0.2% | +0.3% | -0.2% | -6.1% | -5.1% | 366 |
| 1989 | 1811 | 1.000 | +1.7% | +7.2% | -5.2% | -5.0% | -3.2% | 365 |
| 1990 | 1498 | 1.000 | +1.6% | +13.4% | -10.5% | -8.9% | -7.5% | 365 |
| 1991 | 1706 | 1.000 | +4.3% | +13.7% | -8.3% | -3.0% | -5.6% | 365 |
| 1992 | 1810 | 1.000 | +3.2% | +13.9% | -9.5% | -11.3% | -5.7% | 366 |
| 1993 | 1430 | 1.000 | +0.1% | -1.8% | +1.8% | -12.3% | -8.0% | 365 |
| 1994 | 1611 | 1.000 | +1.2% | +2.1% | -0.9% | -7.6% | -3.7% | 365 |
| 1995 | 1630 | 1.000 | +2.2% | +7.5% | -4.9% | -5.8% | -6.6% | 365 |
| 1996 | 1569 | 1.000 | +0.7% | +4.1% | -3.3% | -7.2% | -8.5% | 366 |
| 1997 | 1701 | 1.000 | +2.4% | +8.0% | -5.3% | -4.3% | -3.9% | 365 |
| 1998 | 1557 | 1.000 | +2.3% | +2.8% | -0.5% | -0.8% | -7.5% | 365 |
| 1999 | 1419 | 1.000 | -0.8% | -2.0% | +1.1% | -2.3% | -6.1% | 365 |
| 2000 | 1625 | 1.000 | +2.0% | -1.0% | +3.0% | -0.7% | -3.6% | 366 |
| 2001 | 1626 | 1.000 | +2.0% | +0.7% | +1.2% | +2.0% | -1.8% | 365 |
| 2002 | 1397 | 1.000 | +0.1% | -1.8% | +1.9% | +1.4% | -0.7% | 365 |
| 2003 | 1627 | 1.000 | +2.6% | +2.3% | +0.2% | +9.0% | +0.1% | 365 |
| 2004 | 1671 | 1.000 | +2.7% | +1.2% | +1.4% | +10.2% | +2.6% | 366 |
| 2005 | 1593 | 1.000 | +0.0% | -0.4% | +0.3% | +1.5% | +0.7% | 365 |
| 2006 | 1651 | 1.000 | +0.6% | -0.5% | +1.0% | +0.0% | +0.3% | 365 |
| 2007 | 1426 | 1.000 | -2.7% | +0.0% | -2.8% | -0.8% | +2.4% | 365 |
| 2008 | 1616 | 1.000 | -0.8% | +1.6% | -2.5% | -2.2% | -0.4% | 366 |
| 2009 | 1683 | 1.000 | +0.5% | +1.4% | -1.0% | -4.6% | -1.7% | 365 |
| 2010 | 1412 | 1.000 | -0.6% | +3.4% | -3.9% | -5.6% | -1.3% | 365 |
| 2011 | 1656 | 1.000 | +0.1% | +0.8% | -0.8% | -3.4% | +0.0% | 365 |
| 2012 | 1490 | 1.000 | -1.9% | -1.9% | +0.0% | +0.4% | +0.2% | 366 |
| 2013 | 1747 | 1.000 | -0.9% | -1.5% | +0.6% | -1.2% | -0.1% | 365 |
| 2014 | 1638 | 1.000 | -5.9% | -0.2% | -5.8% | +0.1% | +1.1% | 365 |
| 2015 | 1385 | 1.000 | -10.9% | -3.1% | -8.1% | -5.3% | -4.8% | 365 |
| 2016 | 1511 | 1.000 | -6.2% | -1.9% | -4.4% | -7.6% | -3.1% | 366 |
| 2017 | 1563 | 1.000 | -5.6% | -0.6% | -5.1% | -0.6% | +0.3% | 365 |
| 2018 | 1662 | 1.000 | -7.2% | -5.7% | -1.6% | +3.7% | +1.6% | 365 |
| 2019 | 1411 | 1.000 | -5.2% | -6.8% | +1.7% | +13.4% | +5.5% | 365 |
| 2020 | 1348 | 1.000 | -6.3% | -4.5% | -2.0% | +7.4% | +9.5% | 366 |
| 2021 | 1552 | 1.000 | -6.9% | -7.1% | +0.1% | +7.7% | +6.8% | 365 |
| 2022 | 1400 | 1.000 | -2.4% | +2.6% | -5.0% | +10.7% | +9.3% | 365 |
| 2023 | 1377 | 1.000 | -3.7% | -2.3% | -1.6% | +19.3% | +15.6% | 365 |
| 2024 | 1475 | 1.000 | +2.6% | -3.6% | +6.3% | +15.2% | +9.3% | 366 |
| 2025 | 1384 | 1.000 | -6.2% | -10.1% | +4.3% | +14.1% | +6.9% | 365 |

##### Sudeste

| Ano | BR total | SAB/BR | BR/CHIRPS (total) | BR/CHIRPS (dias) | BR/CHIRPS (intens.) | BR/ERA5 (total) | BR/ERA5 (dias) | cobertura BR (n) |
|---|---|---|---|---|---|---|---|---|
| 1961 | 1169 | 1.000 | - | - | - | +12.6% | +5.6% | 365 |
| 1962 | 1474 | 1.000 | - | - | - | -22.0% | -7.1% | 365 |
| 1963 | 697 | 1.000 | - | - | - | -30.3% | -15.3% | 365 |
| 1964 | 1461 | 1.000 | - | - | - | -20.4% | -2.4% | 366 |
| 1965 | 1471 | 1.000 | - | - | - | -8.2% | +1.9% | 365 |
| 1966 | 1322 | 1.000 | - | - | - | -2.9% | -0.8% | 365 |
| 1967 | 1257 | 1.000 | - | - | - | -5.5% | -2.0% | 365 |
| 1968 | 1119 | 1.000 | - | - | - | +0.4% | +0.9% | 366 |
| 1969 | 1194 | 1.000 | - | - | - | +21.1% | +15.2% | 365 |
| 1970 | 1202 | 1.000 | - | - | - | +17.4% | +14.3% | 365 |
| 1971 | 1235 | 1.000 | - | - | - | -2.1% | -2.1% | 365 |
| 1972 | 1380 | 1.000 | - | - | - | +4.4% | +5.8% | 366 |
| 1973 | 1318 | 1.000 | - | - | - | -6.6% | -3.6% | 365 |
| 1974 | 1221 | 1.000 | - | - | - | +14.0% | +3.1% | 365 |
| 1975 | 1197 | 1.000 | - | - | - | -2.8% | -4.6% | 365 |
| 1976 | 1401 | 1.000 | - | - | - | -2.5% | -9.5% | 366 |
| 1977 | 1216 | 1.000 | - | - | - | -3.0% | -6.0% | 365 |
| 1978 | 1376 | 1.000 | - | - | - | -5.7% | -4.7% | 365 |
| 1979 | 1541 | 1.000 | - | - | - | -10.0% | -7.6% | 365 |
| 1980 | 1382 | 1.000 | - | - | - | -3.3% | -9.2% | 366 |
| 1981 | 1378 | 1.000 | +5.0% | +6.7% | -1.4% | -7.9% | -10.0% | 365 |
| 1982 | 1411 | 1.000 | +4.0% | +2.8% | +1.3% | -9.5% | -10.3% | 365 |
| 1983 | 1884 | 1.000 | +5.2% | -0.7% | +6.0% | -2.9% | -3.2% | 365 |
| 1984 | 1087 | 1.000 | +0.0% | -0.1% | +0.3% | -10.7% | -12.0% | 366 |
| 1985 | 1413 | 1.000 | -0.6% | -3.9% | +3.5% | -6.9% | -6.0% | 365 |
| 1986 | 1220 | 1.000 | +2.3% | +1.4% | +1.1% | +1.4% | -0.6% | 365 |
| 1987 | 1275 | 1.000 | +1.6% | -2.1% | +4.0% | -7.0% | -8.3% | 365 |
| 1988 | 1223 | 1.000 | +1.1% | -4.1% | +5.6% | -6.6% | -6.8% | 366 |
| 1989 | 1394 | 1.000 | +4.3% | +0.6% | +3.9% | -9.6% | -5.3% | 365 |
| 1990 | 1044 | 1.000 | +1.3% | +7.1% | -5.4% | -9.7% | -6.9% | 365 |
| 1991 | 1444 | 1.000 | +2.4% | +6.8% | -4.0% | -10.3% | -4.5% | 365 |
| 1992 | 1595 | 1.000 | +3.8% | +6.7% | -2.6% | -5.2% | -3.4% | 366 |
| 1993 | 1127 | 1.000 | -2.0% | -17.1% | +18.4% | -9.3% | -4.8% | 365 |
| 1994 | 1217 | 1.000 | +0.5% | -3.5% | +4.4% | -8.7% | -5.6% | 365 |
| 1995 | 1324 | 1.000 | +2.8% | +9.0% | -5.6% | -14.0% | -6.8% | 365 |
| 1996 | 1264 | 1.000 | +0.5% | -0.1% | +0.7% | -10.9% | -8.0% | 366 |
| 1997 | 1363 | 1.000 | +3.2% | +5.3% | -1.9% | -9.0% | -6.7% | 365 |
| 1998 | 1268 | 1.000 | +0.7% | -0.7% | +1.6% | -6.8% | -7.2% | 365 |
| 1999 | 1165 | 1.000 | +0.3% | +3.8% | -3.2% | -6.1% | -6.2% | 365 |
| 2000 | 1372 | 1.000 | +2.4% | -0.8% | +3.4% | -1.4% | -5.0% | 366 |
| 2001 | 1161 | 1.000 | -1.6% | -5.3% | +4.2% | -2.5% | -4.8% | 365 |
| 2002 | 1229 | 1.000 | -0.3% | -8.6% | +9.3% | +0.1% | -1.1% | 365 |
| 2003 | 1164 | 1.000 | -0.1% | -1.5% | +1.5% | +0.0% | -1.2% | 365 |
| 2004 | 1466 | 1.000 | +4.2% | +6.3% | -1.8% | +1.6% | -1.1% | 366 |
| 2005 | 1419 | 1.000 | +4.4% | +9.9% | -4.9% | +2.4% | +1.6% | 365 |
| 2006 | 1362 | 1.000 | +2.4% | +4.9% | -2.2% | +0.4% | -1.9% | 365 |
| 2007 | 1121 | 1.000 | -0.0% | +1.4% | -1.3% | -1.0% | +2.1% | 365 |
| 2008 | 1396 | 1.000 | +1.9% | +3.2% | -1.1% | -3.1% | -1.4% | 366 |
| 2009 | 1575 | 1.000 | +3.8% | -0.1% | +4.0% | -1.5% | +1.1% | 365 |
| 2010 | 1245 | 1.000 | +3.3% | +11.0% | -6.8% | +0.9% | +2.7% | 365 |
| 2011 | 1370 | 1.000 | +2.2% | +1.5% | +0.8% | -1.1% | +0.0% | 365 |
| 2012 | 1140 | 1.000 | -1.2% | -5.3% | +4.5% | +1.2% | +2.3% | 366 |
| 2013 | 1373 | 1.000 | +0.0% | +0.0% | +0.2% | +1.1% | +0.0% | 365 |
| 2014 | 901 | 1.000 | -8.3% | -2.1% | -6.2% | -0.5% | +0.6% | 365 |
| 2015 | 1100 | 1.000 | -9.3% | -9.1% | +0.0% | -1.7% | -1.7% | 365 |
| 2016 | 1226 | 1.000 | -2.6% | -4.6% | +2.3% | -3.2% | -1.6% | 366 |
| 2017 | 1100 | 1.000 | -1.3% | -2.9% | +1.9% | +4.8% | +4.7% | 365 |
| 2018 | 1234 | 1.000 | -3.0% | -4.5% | +1.8% | +1.7% | +2.2% | 365 |
| 2019 | 1052 | 1.000 | -6.5% | -7.6% | +1.4% | +6.2% | +7.2% | 365 |
| 2020 | 1298 | 1.000 | +7.7% | -0.4% | +8.3% | +2.9% | +3.2% | 366 |
| 2021 | 1195 | 1.000 | +3.2% | -0.3% | +3.7% | +3.7% | +6.5% | 365 |
| 2022 | 1316 | 1.000 | +7.5% | +6.0% | +1.6% | +5.6% | +6.1% | 365 |
| 2023 | 1105 | 1.000 | -1.0% | -10.2% | +10.4% | +11.9% | +7.1% | 365 |
| 2024 | 1259 | 1.000 | +0.6% | -9.4% | +11.2% | +2.4% | +4.6% | 366 |
| 2025 | 949 | 1.000 | -4.7% | -12.6% | +9.3% | +1.1% | +1.6% | 365 |

##### Sul

| Ano | BR total | SAB/BR | BR/CHIRPS (total) | BR/CHIRPS (dias) | BR/CHIRPS (intens.) | BR/ERA5 (total) | BR/ERA5 (dias) | cobertura BR (n) |
|---|---|---|---|---|---|---|---|---|
| 1961 | 1709 | 1.000 | - | - | - | +12.9% | +14.6% | 365 |
| 1962 | 1179 | 1.000 | - | - | - | -1.3% | +6.1% | 365 |
| 1963 | 1626 | 1.000 | - | - | - | +0.2% | +3.6% | 365 |
| 1964 | 1289 | 1.000 | - | - | - | +2.5% | +9.5% | 366 |
| 1965 | 1762 | 1.000 | - | - | - | -4.6% | +1.6% | 365 |
| 1966 | 1690 | 1.000 | - | - | - | -13.9% | +0.1% | 365 |
| 1967 | 1387 | 1.000 | - | - | - | -17.4% | -4.3% | 365 |
| 1968 | 1192 | 1.000 | - | - | - | -5.4% | +4.3% | 366 |
| 1969 | 1465 | 1.000 | - | - | - | -9.6% | +6.1% | 365 |
| 1970 | 1520 | 1.000 | - | - | - | -1.4% | +6.2% | 365 |
| 1971 | 1500 | 1.000 | - | - | - | -1.0% | +8.9% | 365 |
| 1972 | 1954 | 1.000 | - | - | - | +0.5% | +6.2% | 366 |
| 1973 | 1803 | 1.000 | - | - | - | -6.7% | +2.1% | 365 |
| 1974 | 1426 | 1.000 | - | - | - | -11.4% | -5.4% | 365 |
| 1975 | 1572 | 1.000 | - | - | - | -4.6% | +1.5% | 365 |
| 1976 | 1610 | 1.000 | - | - | - | -2.0% | -0.2% | 366 |
| 1977 | 1611 | 1.000 | - | - | - | -10.2% | -1.0% | 365 |
| 1978 | 1248 | 1.000 | - | - | - | -3.0% | -1.9% | 365 |
| 1979 | 1617 | 1.000 | - | - | - | -0.0% | -1.2% | 365 |
| 1980 | 1648 | 1.000 | - | - | - | -9.6% | -1.1% | 366 |
| 1981 | 1374 | 1.000 | -2.9% | +0.7% | -3.2% | -6.2% | -3.4% | 365 |
| 1982 | 1837 | 1.000 | +2.9% | +10.5% | -6.6% | +4.3% | +3.6% | 365 |
| 1983 | 2223 | 1.000 | +1.8% | +4.6% | -2.4% | -5.0% | +1.0% | 365 |
| 1984 | 1821 | 1.000 | +2.2% | +7.8% | -4.9% | -3.2% | +1.8% | 366 |
| 1985 | 1366 | 1.000 | +0.7% | +17.2% | -13.8% | -6.4% | -3.3% | 365 |
| 1986 | 1745 | 1.000 | +1.4% | +11.1% | -8.5% | -2.7% | -0.2% | 365 |
| 1987 | 1828 | 1.000 | +1.7% | +10.8% | -7.9% | -9.4% | +3.8% | 365 |
| 1988 | 1308 | 1.000 | +0.2% | +16.8% | -13.9% | -6.7% | -2.3% | 366 |
| 1989 | 1564 | 1.000 | +3.2% | +24.3% | -16.7% | -6.8% | -0.3% | 365 |
| 1990 | 1931 | 1.000 | +2.3% | +13.3% | -9.4% | -1.3% | +7.5% | 365 |
| 1991 | 1362 | 1.000 | +3.4% | +20.8% | -14.1% | -13.6% | -2.8% | 365 |
| 1992 | 1796 | 1.000 | +2.3% | +15.5% | -11.1% | -3.6% | +3.9% | 366 |
| 1993 | 1737 | 1.000 | +0.8% | -8.6% | +10.6% | -5.6% | +1.3% | 365 |
| 1994 | 1700 | 1.000 | -0.3% | -0.9% | +0.9% | -11.1% | +0.3% | 365 |
| 1995 | 1516 | 1.000 | +1.6% | +20.7% | -15.6% | -15.5% | -0.6% | 365 |
| 1996 | 1683 | 1.000 | +2.3% | +20.0% | -14.5% | -9.6% | -1.5% | 366 |
| 1997 | 2012 | 1.000 | +2.3% | +7.4% | -4.4% | -4.1% | -4.7% | 365 |
| 1998 | 2114 | 1.000 | +2.1% | +3.5% | -1.1% | -11.6% | -3.5% | 365 |
| 1999 | 1408 | 1.000 | +0.2% | +18.2% | -15.0% | -7.9% | -4.0% | 365 |
| 2000 | 1717 | 1.000 | +0.4% | +2.0% | -1.3% | -6.3% | -1.7% | 366 |
| 2001 | 1805 | 1.000 | -0.3% | -3.0% | +3.2% | -1.0% | -3.3% | 365 |
| 2002 | 1997 | 1.000 | -1.5% | -5.3% | +4.4% | +2.8% | +1.0% | 365 |
| 2003 | 1643 | 1.000 | -1.9% | -7.4% | +6.3% | +3.6% | -1.0% | 365 |
| 2004 | 1389 | 1.000 | +0.3% | +9.7% | -8.3% | -7.4% | -2.8% | 366 |
| 2005 | 1617 | 1.000 | +0.0% | +2.8% | -2.4% | +3.1% | -0.3% | 365 |
| 2006 | 1316 | 1.000 | -4.3% | +2.1% | -5.9% | -3.3% | -1.9% | 365 |
| 2007 | 1663 | 1.000 | -3.7% | -3.4% | +0.0% | -1.8% | +2.1% | 365 |
| 2008 | 1530 | 1.000 | +5.2% | +30.5% | -19.1% | -3.9% | +3.0% | 366 |
| 2009 | 1903 | 1.000 | +0.5% | +4.6% | -3.6% | +6.1% | +3.7% | 365 |
| 2010 | 1691 | 1.000 | +0.9% | +14.2% | -11.4% | -1.1% | +3.0% | 365 |
| 2011 | 1698 | 1.000 | +0.7% | +11.9% | -9.7% | -1.2% | +1.7% | 365 |
| 2012 | 1452 | 1.000 | -4.4% | -8.1% | +4.4% | +1.3% | -0.6% | 366 |
| 2013 | 1750 | 1.000 | +1.3% | +0.0% | +1.6% | +3.3% | -0.1% | 365 |
| 2014 | 2017 | 1.000 | -4.2% | -6.6% | +2.9% | +7.0% | +5.3% | 365 |
| 2015 | 2177 | 1.000 | +1.6% | -0.7% | +2.6% | +0.0% | +0.0% | 365 |
| 2016 | 1689 | 1.000 | -6.3% | -5.8% | -0.3% | +3.8% | +3.6% | 366 |
| 2017 | 1853 | 1.000 | -3.4% | -2.8% | -0.3% | +7.5% | +5.7% | 365 |
| 2018 | 1603 | 1.000 | -2.0% | -0.6% | -1.1% | +8.7% | +4.5% | 365 |
| 2019 | 1595 | 1.000 | -2.5% | -2.6% | +0.4% | +2.4% | +4.0% | 365 |
| 2020 | 1301 | 1.000 | +2.7% | +4.4% | -1.3% | +6.2% | +4.9% | 366 |
| 2021 | 1356 | 1.000 | +1.3% | +8.8% | -6.6% | +6.2% | +4.8% | 365 |
| 2022 | 1660 | 1.000 | +4.2% | +9.1% | -4.2% | +7.4% | +6.2% | 365 |
| 2023 | 2033 | 1.000 | +4.2% | +1.6% | +2.9% | +12.2% | +8.3% | 365 |
| 2024 | 1849 | 1.000 | +3.2% | +2.0% | +1.6% | +9.5% | +7.9% | 366 |
| 2025 | 1637 | 1.000 | -2.6% | -9.6% | +8.1% | -1.5% | +1.1% | 365 |

##### Brasil

| Ano | BR total | SAB/BR | BR/CHIRPS (total) | BR/CHIRPS (dias) | BR/CHIRPS (intens.) | BR/ERA5 (total) | BR/ERA5 (dias) | cobertura BR (n) |
|---|---|---|---|---|---|---|---|---|
| 1961 | 1691 | 1.000 | - | - | - | +39.2% | +28.1% | 365 |
| 1962 | 1793 | 1.000 | - | - | - | +7.0% | +7.6% | 365 |
| 1963 | 1547 | 1.000 | - | - | - | +6.6% | +7.2% | 365 |
| 1964 | 1914 | 1.000 | - | - | - | +9.3% | +9.1% | 366 |
| 1965 | 1830 | 1.000 | - | - | - | +2.7% | +6.3% | 365 |
| 1966 | 1708 | 1.000 | - | - | - | -16.7% | -4.7% | 365 |
| 1967 | 1674 | 1.000 | - | - | - | -7.9% | -0.4% | 365 |
| 1968 | 1740 | 1.000 | - | - | - | +0.7% | +6.2% | 366 |
| 1969 | 1649 | 1.000 | - | - | - | +16.7% | +10.7% | 365 |
| 1970 | 1656 | 1.000 | - | - | - | -2.8% | +2.9% | 365 |
| 1971 | 1739 | 1.000 | - | - | - | -6.5% | -3.9% | 365 |
| 1972 | 1783 | 1.000 | - | - | - | +0.8% | +0.3% | 366 |
| 1973 | 1872 | 1.000 | - | - | - | +0.2% | -1.1% | 365 |
| 1974 | 1920 | 1.000 | - | - | - | +4.4% | -1.5% | 365 |
| 1975 | 1798 | 1.000 | - | - | - | +2.4% | -0.5% | 365 |
| 1976 | 1731 | 1.000 | - | - | - | -3.8% | -5.1% | 366 |
| 1977 | 1829 | 1.000 | - | - | - | -2.0% | -3.1% | 365 |
| 1978 | 1830 | 1.000 | - | - | - | -0.5% | -4.4% | 365 |
| 1979 | 1781 | 1.000 | - | - | - | -1.8% | -5.7% | 365 |
| 1980 | 1733 | 1.000 | - | - | - | -1.8% | -7.5% | 366 |
| 1981 | 1617 | 1.000 | -0.0% | -0.9% | +0.3% | -3.2% | -7.1% | 365 |
| 1982 | 1766 | 1.000 | +0.2% | +1.9% | -2.1% | +0.8% | -7.0% | 365 |
| 1983 | 1672 | 1.000 | +2.8% | +7.4% | -4.7% | -6.1% | -9.4% | 365 |
| 1984 | 1804 | 1.000 | +2.0% | +2.2% | -0.7% | -2.1% | -5.7% | 366 |
| 1985 | 1962 | 1.000 | +3.8% | +7.2% | -3.7% | -0.2% | -5.2% | 365 |
| 1986 | 1810 | 1.000 | +4.9% | +13.9% | -8.4% | -2.0% | -4.8% | 365 |
| 1987 | 1639 | 1.000 | +3.8% | +10.7% | -6.7% | -3.4% | -6.6% | 365 |
| 1988 | 1822 | 1.000 | +4.1% | +6.3% | -2.6% | -1.5% | -3.7% | 366 |
| 1989 | 1974 | 1.000 | +3.2% | +4.6% | -1.8% | -0.9% | -1.5% | 365 |
| 1990 | 1644 | 1.000 | +2.5% | +9.9% | -7.2% | -1.4% | -3.9% | 365 |
| 1991 | 1686 | 1.000 | +3.3% | +11.5% | -7.8% | -3.4% | -4.1% | 365 |
| 1992 | 1684 | 1.000 | +2.7% | +9.9% | -7.1% | -5.3% | -4.0% | 366 |
| 1993 | 1655 | 1.000 | +1.2% | -6.3% | +7.4% | -4.3% | -3.1% | 365 |
| 1994 | 1785 | 1.000 | +2.2% | +1.7% | -0.0% | -2.3% | -2.2% | 365 |
| 1995 | 1722 | 1.000 | +3.0% | +5.9% | -3.2% | -4.5% | -4.3% | 365 |
| 1996 | 1750 | 1.000 | +2.0% | +2.2% | -0.7% | -5.5% | -5.8% | 366 |
| 1997 | 1692 | 1.000 | +2.2% | +5.7% | -3.8% | -3.3% | -4.2% | 365 |
| 1998 | 1624 | 1.000 | +1.8% | +3.1% | -1.7% | -3.6% | -7.0% | 365 |
| 1999 | 1722 | 1.000 | +0.7% | -1.5% | +1.7% | -5.1% | -5.7% | 365 |
| 2000 | 1847 | 1.000 | +3.4% | +0.5% | +2.4% | -1.0% | -4.3% | 366 |
| 2001 | 1721 | 1.000 | +1.9% | -0.2% | +1.6% | +0.3% | -3.6% | 365 |
| 2002 | 1700 | 1.000 | +1.7% | +1.7% | -0.5% | +1.9% | -2.4% | 365 |
| 2003 | 1670 | 1.000 | +1.6% | +1.9% | -0.8% | +0.5% | -3.0% | 365 |
| 2004 | 1798 | 1.000 | +3.6% | +3.1% | +0.0% | +2.5% | -1.2% | 366 |
| 2005 | 1728 | 1.000 | +0.4% | -0.8% | +0.6% | +0.1% | -0.9% | 365 |
| 2006 | 1755 | 1.000 | -0.1% | -0.9% | +0.3% | -0.3% | -0.2% | 365 |
| 2007 | 1625 | 1.000 | -1.5% | +1.1% | -3.1% | -0.3% | +1.4% | 365 |
| 2008 | 1815 | 1.000 | +0.5% | -1.1% | +1.1% | -1.5% | +0.4% | 366 |
| 2009 | 1900 | 1.000 | +1.7% | -0.8% | +2.0% | -0.6% | +0.0% | 365 |
| 2010 | 1613 | 1.000 | -0.3% | +2.4% | -3.2% | -1.7% | +0.0% | 365 |
| 2011 | 1794 | 1.000 | +0.0% | -1.4% | +0.9% | -3.1% | +0.2% | 365 |
| 2012 | 1600 | 1.000 | -1.4% | -3.1% | +1.2% | +0.3% | +1.7% | 366 |
| 2013 | 1823 | 1.000 | -1.2% | +0.0% | -1.7% | +0.0% | +1.0% | 365 |
| 2014 | 1734 | 1.000 | -2.7% | +2.3% | -5.4% | +1.4% | +1.8% | 365 |
| 2015 | 1532 | 1.000 | -3.7% | +1.9% | -6.0% | -2.5% | -0.2% | 365 |
| 2016 | 1626 | 1.000 | -2.9% | -0.8% | -2.6% | -4.1% | -2.3% | 366 |
| 2017 | 1715 | 1.000 | -2.7% | -2.2% | -1.0% | +0.9% | +1.1% | 365 |
| 2018 | 1785 | 1.000 | -0.8% | -2.9% | +1.7% | +2.1% | +1.3% | 365 |
| 2019 | 1711 | 1.000 | -0.2% | -2.2% | +1.6% | +5.6% | +4.5% | 365 |
| 2020 | 1739 | 1.000 | +4.7% | -3.7% | +8.2% | +7.5% | +7.9% | 366 |
| 2021 | 1867 | 1.000 | +2.6% | -2.5% | +4.7% | +8.8% | +8.8% | 365 |
| 2022 | 1805 | 1.000 | +3.1% | -0.2% | +2.8% | +9.5% | +10.1% | 365 |
| 2023 | 1614 | 1.000 | +2.2% | -2.7% | +4.5% | +16.0% | +14.6% | 365 |
| 2024 | 1677 | 1.000 | +5.8% | -4.0% | +9.6% | +16.1% | +14.1% | 366 |
| 2025 | 1693 | 1.000 | +3.7% | -9.1% | +13.6% | +8.3% | +9.3% | 365 |

### Análise decisiva (fase 4): DECISÃO FINAL da chuva

Arquivo: `pesquisa/resultados_decisiva/DECISAO_FINAL.md`

#### Análise decisiva (fase 4): decisão da chuva 2020–2025 (26/11/2026, ~20h)

Protocolo `pesquisa/PROTOCOLO_ANALISE_DECISIVA.md` (congelado em d2d7dc1; emenda 1 antes de qualquer resultado do D1).

##### Resultado
- **D1 (teste central), 1.279 pluviômetros estáveis da ANA** (os mesmos de 2010 a 2024, 25 estados; São Paulo e
  Tocantins não concluídos porque a ANA saiu do ar): nos próprios postos, **o BR-DWGD acompanha os pluviômetros**
  (Brasil −0,6%; regiões entre −3,1% e +2,5%), enquanto **todas as referências ficam abaixo deles desde 2020**:
  CHIRPS −9,2%, ERA5-Land −7,1%, IMERG −10,4%, PERSIANN −8,0%, TerraClimate −10,6% (Brasil; IC 95% inteiro abaixo de
  zero). Ano a ano, o degrau das referências contra os postos aparece em **2020** (de ±3% em 2010–2019 para −8 a −15%
  em 2020–2024). Todos os dados dos postos são do mesmo nível (bruto) em todos os anos.
  **Veredito pela regra: CLIMA (as referências erram)** no Brasil, Norte, Nordeste, Centro-Oeste e Sul; Sudeste
  inconclusivo (sem SP). Sensibilidade com base 2015–2019: o mesmo (Sul passa a inconclusivo, Sudeste a CLIMA).
- **D2:** as referências F1, F2 e F5 são coerentes entre si; o CHIRPS subiu ~6% contra elas desde 2020 (Brasil,
  Norte) — mesmo assim fica 9% abaixo dos pluviômetros.
- **D3** (rede do BR-DWGD, feito em 29/11 com os controles da v_3.2.4): 298 células de 1° com rede estável × 503 com rede
  mudada (+16% de pluviômetros); o salto da chuva é o MESMO nos dois grupos (× CHIRPS +5,9% × +5,1%; × ERA5-Land
  +11,1% × +12,0%) → **a mudança da rede não explica o salto**, coerente com o D1 (a chuva subiu nos próprios postos).

##### Decisão (tabela do protocolo, saída "Manter o BR-DWGD")
| O quê | Decisão |
|---|---|
| Histórico 2020–2025 (chuva) | **manter o BR-DWGD**; o ajuste do M5 na chuva 2021–25 NÃO deve ser aplicado |
| 2026 (dias ERA5) | **a V1.8 (C3) está na direção certa**: ela leva o ERA5-Land ao nível do BR-DWGD, que concorda com os pluviômetros; o C3G (que passou na leva 1) é a versão melhorada |
| Previsão (matriz do GFS 2021–2025) | **manter**: a calibração foi feita contra uma chuva que os pluviômetros confirmam |
| Aviso no dicionário | registrar que as bases de satélite e de reanálise ficam ~8–10% abaixo dos pluviômetros desde 2020 |

##### O que isso implica para as outras conclusões
- A "chuva alta do BR-DWGD" das fases 2 e 3 era, na verdade, **as referências baixas** depois de 2020.
- Os degraus de UR (+), VPD (−), Tmax (−, Sudeste) e radiação (−) do BR-DWGD desde 2020 vêm das mesmas referências
  (ERA5-Land, GLDAS, NASA POWER, TerraClimate), que ficaram mais secas; sem estação de chão para essas variáveis (o INMET
  bloqueia o acesso automático), **não há base para corrigi-los**: aviso no dicionário, nenhuma correção.

### Análise decisiva D1 (pluviômetros estáveis)

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D1.md`

#### D1. Pluviômetros estáveis da ANA (2010–2024) como verdade de chão

Protocolo `pesquisa/PROTOCOLO_ANALISE_DECISIVA.md`. Salto = (base ÷ posto) em 2020–24 contra 2010–19, nos mesmos meses; S = mediana dos postos (IC 95% por reamostragem). **DADOS** = S_BR ≥ +4% (IC > 0) e ≥ 2 famílias com |S| ≤ 3%; **CLIMA** = |S_BR| ≤ 3% e ≥ 2 famílias com S ≤ −4% (IC < 0).

Teste sintético (antes dos dados reais): grade com salto inventado → DADOS (a grade erra); chuva real inventada → CLIMA (as referências erram). **PASSOU**

Conta em dobro: 7727 saltos posto × base refeitos por outra implementação; maior diferença 6.8e-14. **OK**

##### Resultado

| Região | Postos | BR-DWGD | CHIRPS (F3) | ERA5-Land (F5) | IMERG (F1) | PERSIANN (F1) | TerraClimate (F2) | Decisão |
|---|---|---|---|---|---|---|---|---|
| Norte | 116 | +2.5% [+0.8; +4.3] | -6.3% [-10.0; -2.6] | -7.5% [-10.6; -5.8] | -11.6% [-13.8; -7.7] | -11.3% [-15.1; -9.0] | -12.8% [-15.7; -10.2] | **CLIMA (as referências erram)** |
| Nordeste | 533 | -0.1% [-1.0; +0.9] | -12.9% [-14.6; -12.0] | -10.3% [-11.9; -8.4] | -19.0% [-20.2; -18.0] | -17.0% [-18.3; -15.8] | -12.0% [-14.5; -9.7] | **CLIMA (as referências erram)** |
| Centro-Oeste | 130 | -2.0% [-4.1; +0.2] | -5.1% [-6.9; -3.2] | -14.7% [-15.9; -12.4] | -7.1% [-8.9; -5.3] | -7.3% [-11.0; -4.9] | -18.6% [-19.7; -14.3] | **CLIMA (as referências erram)** |
| Sudeste | 264 | -3.1% [-4.0; -2.1] | -9.3% [-10.8; -7.9] | -2.7% [-4.8; -1.4] | -4.0% [-5.8; -3.1] | +0.5% [-1.3; +2.0] | -6.3% [-8.3; -5.2] | **inconclusivo** |
| Sul | 236 | +0.1% [-0.9; +1.1] | -3.7% [-5.4; -2.3] | -4.3% [-5.1; -3.1] | -5.3% [-6.3; -4.2] | -3.6% [-5.3; -1.8] | -9.5% [-10.6; -8.0] | **CLIMA (as referências erram)** |
| Brasil | 1279 | -0.6% [-1.1; -0.0] | -9.2% [-10.0; -8.5] | -7.1% [-7.7; -6.1] | -10.4% [-11.3; -9.7] | -8.0% [-8.9; -7.0] | -10.6% [-11.2; -9.6] | **CLIMA (as referências erram)** |

##### Sensibilidade (relatada)

- base 2015–2019: Norte CLIMA (as referências erram) (BR +1.8%); Nordeste CLIMA (as referências erram) (BR -0.3%); Centro-Oeste CLIMA (as referências erram) (BR -1.6%); Sudeste CLIMA (as referências erram) (BR -1.8%); Sul inconclusivo (BR +1.3%); Brasil CLIMA (as referências erram) (BR -0.2%)
- só postos com todos os meses consistidos: Norte inconclusivo (< 30 postos) (0 postos); Nordeste inconclusivo (< 30 postos) (0 postos); Centro-Oeste inconclusivo (< 30 postos) (0 postos); Sudeste inconclusivo (< 30 postos) (0 postos); Sul inconclusivo (< 30 postos) (0 postos); Brasil inconclusivo (< 30 postos) (0 postos)

##### Ano a ano (relato): mediana dos postos de (base ÷ posto) relativa à média de 2010–2019 do próprio posto, Brasil

| Ano | br | chirps | era5 | imerg | persiann | terraclimate | chuva dos postos (mediana, mm) |
|---|---|---|---|---|---|---|---|
| 2010 | -0.0% | -6.3% | +0.8% | +0.4% | +3.1% | +2.3% | 1148 |
| 2011 | -0.1% | -6.2% | +0.1% | -1.3% | +1.3% | -1.4% | 1400 |
| 2012 | -0.7% | -0.3% | -3.8% | -2.5% | -0.5% | +2.2% | 1035 |
| 2013 | -0.3% | -1.9% | -2.4% | -1.4% | +3.4% | -7.0% | 1304 |
| 2014 | -0.6% | +1.9% | -3.5% | +2.5% | +1.8% | +7.4% | 1014 |
| 2015 | -0.8% | +5.3% | -0.9% | +1.0% | +2.1% | +1.5% | 988 |
| 2016 | -1.0% | -3.0% | +3.3% | -3.2% | -23.0% | -4.7% | 1150 |
| 2017 | -1.0% | -1.6% | -0.1% | -2.1% | +2.7% | +0.8% | 1129 |
| 2018 | -1.0% | -1.7% | -3.3% | -5.0% | -1.1% | -5.6% | 1271 |
| 2019 | -1.0% | -0.4% | -3.5% | -1.9% | -2.5% | -11.0% | 1118 |
| 2020 | -1.0% | -8.9% | -3.5% | -7.5% | -8.3% | -9.1% | 1240 |
| 2021 | -1.1% | -9.2% | -8.9% | -9.1% | -6.6% | -13.0% | 1220 |
| 2022 | -1.1% | -10.7% | -8.6% | -12.6% | -8.5% | -10.7% | 1360 |
| 2023 | -1.3% | -8.7% | -12.8% | -15.4% | -13.1% | -13.9% | 1154 |
| 2024 | -2.1% | -11.8% | -8.1% | -14.6% | -11.8% | -11.6% | 1208 |

Conferência do nível dos dados: todos os meses usados são do nível 1 (bruto) em todos os anos (a ANA ainda não consistiu 2010–2024 nesses postos), então não há troca de dado consistido por bruto no meio da série.

### Análise decisiva D2 (referências entre si)

Arquivo: `pesquisa/resultados_decisiva/RESULTADOS_D2.md`

#### D2. As referências de chuva entre si (sem o BR-DWGD)

Mudança da razão anual entre famílias, 2020–2024 contra 2010–2019 (%; mediana dos pares de bases). F1 = IMERG, PERSIANN, GLDAS-2.1 e NASA POWER (GPCC/GPCP); F2 = TerraClimate; F3 = CHIRPS; F5 = ERA5-Land. Regra: uma família com ≥ 2 pares mudando mais de 5% (e os pares sem ela, não) quebrou em 2020.

| Região | F1/F2 | F1/F3 | F1/F5 | F2/F3 | F2/F5 | F3/F5 | Família que quebrou |
|---|---|---|---|---|---|---|---|
| Brasil | +0.2 | -5.4 | +0.4 | -5.8 | -0.1 | +6.1 | F3 |
| Centro-Oeste | +7.5 | -4.9 | +6.4 | -12.1 | -2.0 | +11.4 | nenhuma |
| Nordeste | -2.0 | -3.6 | -2.6 | -2.0 | -1.0 | +0.8 | nenhuma |
| Norte | -3.2 | -8.0 | -1.2 | -5.0 | +2.0 | +7.3 | F3 |
| Sudeste | +2.4 | -0.6 | -2.5 | -2.6 | -4.6 | -1.9 | nenhuma |
| Sul | +4.3 | -0.3 | -0.6 | -4.7 | -4.8 | -0.3 | nenhuma |

### Auditoria profunda: DECISÃO (seção 4)

Arquivo: `pesquisa/resultados_auditoria/DECISAO.md`

#### Auditoria profunda: decisão (seção 4 do protocolo)

Regras fixadas antes de rodar (`pesquisa/PROTOCOLO_AUDITORIA_PROFUNDA.md`, seção 4): **degrau dos dados confirmado** = A1 persistente + A2 "não explica" + (na chuva) A3 com ≥ 1 testemunha física com as referências e nenhuma com o SAB; **clima** = A2 "explica" ou (na chuva) testemunha física com o SAB; senão **inconclusivo** (aviso no dicionário, nenhuma correção). Só as linhas com degrau persistente ou decisão diferente de "sem degrau" aparecem abaixo; a tabela inteira está em `DECISAO.csv`.

| Variável | Região | A1 (anos 2020–24) | A2 | A3 (água) | Decisão |
|---|---|---|---|---|---|
| Umidade relativa | Nordeste | 4 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| Umidade relativa | Sudeste | 4 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| ETo | Brasil | 5 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| Chuva | Brasil | 5 (persistente) | não explica | GRACE: neutra, SMAP: neutra | inconclusivo → aviso no dicionário |
| Chuva | Centro-Oeste | 5 (persistente) | não explica | GRACE: neutra, SMAP: neutra | inconclusivo → aviso no dicionário |
| Chuva | Nordeste | 5 (persistente) | não explica | GRACE: neutra, SMAP: com o SAB | clima (nenhuma correção) |
| Chuva | Norte | 5 (persistente) | não explica | GRACE: neutra, SMAP: neutra | inconclusivo → aviso no dicionário |
| Chuva | Sul | 5 (persistente) | inconclusivo | GRACE: neutra, SMAP: neutra | inconclusivo → aviso no dicionário |
| Radiação | Brasil | 5 (persistente) | inconclusivo | (não se aplica) | inconclusivo → aviso no dicionário |
| Radiação | Nordeste | 4 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| Radiação | Norte | 5 (persistente) | inconclusivo | (não se aplica) | inconclusivo → aviso no dicionário |
| Radiação | Sudeste | 1 | explica | (não se aplica) | clima (nenhuma correção) |
| Radiação | Sul | 1 | explica | (não se aplica) | clima (nenhuma correção) |
| Tmax | Centro-Oeste | 3 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| Tmax | Sudeste | 3 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| Tmin | Brasil | 0 | explica | (não se aplica) | clima (nenhuma correção) |
| Tmin | Nordeste | 0 | explica | (não se aplica) | clima (nenhuma correção) |
| Tmin | Sul | 0 | explica | (não se aplica) | clima (nenhuma correção) |
| Vento | Centro-Oeste | 0 | explica | (não se aplica) | clima (nenhuma correção) |
| Vento | Sudeste | 0 | explica | (não se aplica) | clima (nenhuma correção) |
| VPD | Brasil | 5 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| VPD | Centro-Oeste | 4 (persistente) | inconclusivo | (não se aplica) | inconclusivo → aviso no dicionário |
| VPD | Nordeste | 3 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| VPD | Norte | 5 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| VPD | Sudeste | 3 (persistente) | não explica | (não se aplica) | **DEGRAU DOS DADOS CONFIRMADO** |
| VPD | Sul | 5 (persistente) | inconclusivo | (não se aplica) | inconclusivo → aviso no dicionário |

### Auditoria profunda A1/A2/A6 (degrau ano a ano; El Niño/La Niña)

Arquivo: `pesquisa/resultados_auditoria/RESULTADOS_A1_A2.md`

#### Auditoria profunda: A1 (degrau ano a ano), A2 (El Niño / La Niña), A6 e conferências

Protocolo `pesquisa/PROTOCOLO_AUDITORIA_PROFUNDA.md` (congelado em `a6ecac8`; emendas 1 e 2, antes de rodar), regras fixadas antes de rodar. Sinal: + = o SAB acima da testemunha em relação a 2001–2015. Famílias: F1 GPCC (IMERG, PERSIANN, GLDAS-2.1 chuva), F2 TerraClimate, F3 CHIRPS, F4 NASA POWER, F5 ERA5-Land, F6 GLDAS.

##### 5.4 Teste sintético (antes dos dados reais)

- SAB inventado com degrau de +10% desde 2020: persistente = True, A2 = não explica (esperado: True, não explica)
- SAB inventado só com efeito do ENSO: persistente = False, A2 = explica (esperado: False, explica)
- **PASSOU**

##### Testemunhas usadas (anos com dado)

| Variável | Base | Família | Anos |
|---|---|---|---|
| Umidade relativa | era5 | F5 | 1961–2025 |
| Umidade relativa | gldas20 | F6 | 1961–2014 |
| Umidade relativa | gldas21 | F6 | 2000–2025 |
| Umidade relativa | power | F4 | 1981–2025 |
| ETo | gldas20 | F6 | 1961–2014 |
| ETo | gldas21 | F6 | 2000–2025 |
| ETo | mod16 | só relato | 2001–2025 |
| ETo | terraclimate | F2 | 1961–2024 |
| Chuva | chirps | F3 | 1981–2024 |
| Chuva | era5 | F5 | 1961–2025 |
| Chuva | gldas20 | só relato | 1961–2014 |
| Chuva | gldas21 | F1 | 2000–2025 |
| Chuva | imerg | F1 | 2000–2025 |
| Chuva | persiann | F1 | 1983–2025 |
| Chuva | power | F1 | 1981–2025 |
| Chuva | terraclimate | F2 | 1961–2024 |
| Radiação | era5 | F5 | 1961–2025 |
| Radiação | gldas20 | F6 | 1961–2014 |
| Radiação | gldas21 | F6 | 2000–2025 |
| Radiação | power | F4 | 1984–2025 |
| Radiação | terraclimate | F2 | 1961–2024 |
| Tmax | era5 | F5 | 1961–2025 |
| Tmax | gldas20 | F6 | 1961–2014 |
| Tmax | gldas21 | F6 | 2000–2025 |
| Tmax | power | F4 | 1981–2025 |
| Tmax | terraclimate | F2 | 1961–2024 |
| Tmin | era5 | F5 | 1961–2025 |
| Tmin | gldas20 | F6 | 1961–2014 |
| Tmin | gldas21 | F6 | 2000–2025 |
| Tmin | power | F4 | 1981–2025 |
| Tmin | terraclimate | F2 | 1961–2024 |
| Vento | era5 | F5 | 1961–2025 |
| Vento | gldas20 | F6 | 1961–2014 |
| Vento | gldas21 | F6 | 2000–2025 |
| Vento | power | F4 | 1981–2025 |
| Vento | terraclimate | F2 | 1961–2024 |
| VPD | era5 | F5 | 1961–2025 |
| VPD | gldas20 | F6 | 1961–2014 |
| VPD | gldas21 | F6 | 2000–2025 |
| VPD | power | F4 | 1981–2025 |
| VPD | terraclimate | F2 | 1961–2024 |

##### 5.2 Conta em dobro

A1 refeito por uma segunda implementação (numpy puro): 10284 valores família × ano comparados; maior diferença 8.88e-14; chaves só numa das duas: 0. **OK**

##### A1. Degrau ano a ano (2015–2025)

Em cada célula: o valor da família no ano; ⚠️ = degrau (|valor| > máx(3 × MAD de 2001–2019; tolerância)). Linha "confirmado": ≥ 2 famílias com degrau do mesmo sinal.

###### Chuva (%)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | +3.9% | ⚠️ +11.7% | ⚠️ +7.0% | +2.9% | +2.7% | ⚠️ +14.3% | ⚠️ +11.8% | ⚠️ +14.8% | ⚠️ +20.1% | ⚠️ +20.8% | ⚠️ +29.8% |
| F2 | +4.8% | +1.1% | +8.6% | +0.5% | -3.7% | +9.5% | +9.7% | +9.3% | ⚠️ +15.5% | ⚠️ +19.3% | - |
| F3 | -0.1% | -1.5% | -1.6% | +1.7% | +2.9% | ⚠️ +7.3% | ⚠️ +5.1% | +3.0% | +3.5% | ⚠️ +7.3% | - |
| F5 | -2.8% | -4.0% | +0.1% | +0.8% | +4.8% | ⚠️ +8.5% | ⚠️ +9.4% | ⚠️ +9.4% | ⚠️ +16.0% | ⚠️ +19.6% | ⚠️ +7.5% |
| confirmado |  |  |  |  |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | -2.3% | ⚠️ +5.3% | -4.5% | ⚠️ +6.2% | +2.8% | ⚠️ +19.9% | ⚠️ +9.9% | ⚠️ +17.9% | ⚠️ +26.6% | ⚠️ +21.5% | ⚠️ +25.1% |
| F2 | -1.7% | +6.5% | +2.4% | ⚠️ +9.7% | ⚠️ +12.9% | ⚠️ +11.6% | ⚠️ +17.7% | ⚠️ +13.2% | ⚠️ +17.9% | ⚠️ +18.6% | - |
| F3 | ⚠️ -12.5% | -0.9% | -3.6% | +1.2% | -2.1% | ⚠️ +8.2% | +7.0% | ⚠️ +10.0% | +6.8% | ⚠️ +9.7% | - |
| F5 | +1.9% | -4.5% | +1.6% | +4.4% | +3.4% | ⚠️ +7.2% | ⚠️ +14.4% | ⚠️ +13.2% | ⚠️ +18.1% | ⚠️ +15.6% | ⚠️ +22.9% |
| confirmado |  |  |  | ✅ + |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | -2.2% | ⚠️ +6.2% | -0.5% | +1.7% | +1.4% | ⚠️ +5.3% | ⚠️ +5.2% | ⚠️ +5.2% | ⚠️ +15.7% | ⚠️ +17.4% | ⚠️ +19.4% |
| F2 | ⚠️ -11.2% | -7.4% | -3.0% | -2.3% | ⚠️ +14.7% | ⚠️ +10.6% | ⚠️ +10.6% | ⚠️ +11.4% | ⚠️ +19.4% | ⚠️ +15.9% | - |
| F3 | ⚠️ -10.8% | ⚠️ -6.2% | -5.7% | ⚠️ -7.1% | -5.2% | ⚠️ -6.2% | ⚠️ -7.0% | -2.5% | -3.7% | +2.5% | - |
| F5 | -5.3% | ⚠️ -7.6% | -0.6% | +3.7% | ⚠️ +13.4% | ⚠️ +7.4% | ⚠️ +7.7% | ⚠️ +10.7% | ⚠️ +19.3% | ⚠️ +15.2% | ⚠️ +14.1% |
| confirmado | ✅ − | ✅ − |  |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | -2.1% | -0.1% | -1.1% | -2.5% | +1.4% | +1.1% | ⚠️ +5.2% | ⚠️ +7.9% | +1.9% | +2.8% | ⚠️ +16.5% |
| F2 | -1.4% | +7.1% | -4.6% | +1.3% | ⚠️ +17.0% | +11.3% | +10.9% | +9.0% | +14.7% | +6.1% | - |
| F3 | ⚠️ -9.3% | -2.6% | -1.5% | -3.0% | -6.5% | ⚠️ +7.7% | +3.0% | ⚠️ +7.4% | -1.1% | +0.5% | - |
| F5 | -1.7% | -3.2% | +4.8% | +1.7% | ⚠️ +6.2% | +2.9% | +3.7% | ⚠️ +5.6% | ⚠️ +11.9% | +2.4% | +1.1% |
| confirmado |  |  |  |  | ✅ + |  |  | ✅ + |  |  |  |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | +1.3% | +4.5% | +4.6% | +3.0% | +0.8% | ⚠️ +5.7% | ⚠️ +5.5% | ⚠️ +9.8% | ⚠️ +9.2% | ⚠️ +11.8% | ⚠️ +23.7% |
| F2 | +0.9% | -2.6% | +2.5% | +1.1% | +7.9% | ⚠️ +13.9% | ⚠️ +10.5% | ⚠️ +12.2% | ⚠️ +17.4% | ⚠️ +12.1% | - |
| F3 | +1.6% | -6.3% | -3.4% | -2.1% | -2.5% | +2.7% | +1.3% | +4.2% | +4.2% | +3.2% | - |
| F5 | +0.0% | +3.8% | +7.5% | +8.7% | +2.5% | +6.2% | +6.2% | +7.4% | ⚠️ +12.2% | +9.5% | -1.5% |
| confirmado |  |  |  |  |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |  |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | +0.5% | ⚠️ +6.3% | +1.3% | +2.5% | +2.2% | ⚠️ +13.3% | ⚠️ +9.9% | ⚠️ +12.3% | ⚠️ +16.8% | ⚠️ +17.5% | ⚠️ +28.3% |
| F2 | +1.0% | +0.8% | +5.0% | +1.5% | +3.1% | ⚠️ +10.8% | ⚠️ +11.4% | ⚠️ +10.8% | ⚠️ +17.3% | ⚠️ +17.5% | - |
| F3 | -3.7% | -2.9% | -2.7% | -0.8% | -0.2% | +4.7% | +2.5% | +3.1% | +2.1% | ⚠️ +5.7% | - |
| F5 | -2.5% | -4.1% | +0.9% | +2.2% | ⚠️ +5.6% | ⚠️ +7.5% | ⚠️ +8.8% | ⚠️ +9.5% | ⚠️ +16.0% | ⚠️ +16.1% | ⚠️ +8.3% |
| confirmado |  |  |  |  |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |

###### Tmax (°C)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.02 | +0.02 | -0.03 | -0.12 | ⚠️ -0.34 | +0.06 | -0.12 | +0.01 | +0.04 | +0.08 | - |
| F4 | ⚠️ -1.47 | ⚠️ -1.25 | -0.93 | -0.81 | -0.93 | -0.52 | -0.46 | -0.06 | ⚠️ -1.15 | ⚠️ -2.08 | ⚠️ -1.73 |
| F5 | -0.21 | -0.09 | -0.36 | -0.24 | -0.31 | -0.37 | -0.33 | -0.38 | ⚠️ -0.75 | ⚠️ -0.89 | ⚠️ -0.56 |
| F6 | -1.17 | -1.33 | -1.38 | -1.41 | -1.58 | -1.19 | -0.90 | -0.68 | -1.38 | -1.56 | -1.19 |
| confirmado |  |  |  |  |  |  |  |  | ✅ − | ✅ − | ✅ − |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | ⚠️ +0.35 | +0.06 | +0.09 | +0.10 | -0.06 | +0.08 | +0.06 | +0.13 | ⚠️ +0.50 | ⚠️ +0.44 | - |
| F4 | -0.22 | -0.02 | +0.06 | +0.08 | -0.04 | -0.08 | ⚠️ -0.42 | ⚠️ +0.39 | -0.20 | ⚠️ -0.50 | ⚠️ -0.48 |
| F5 | +0.19 | +0.24 | +0.19 | +0.20 | +0.13 | +0.08 | -0.11 | +0.09 | +0.04 | +0.05 | +0.04 |
| F6 | +0.00 | +0.08 | -0.04 | +0.21 | +0.11 | +0.06 | -0.44 | -0.40 | ⚠️ -0.69 | ⚠️ -0.52 | -0.43 |
| confirmado |  |  |  |  |  |  |  |  |  | ✅ − |  |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | ⚠️ +0.34 | -0.28 | -0.28 | -0.14 | +0.01 | ⚠️ +0.45 | +0.31 | +0.25 | ⚠️ +0.39 | ⚠️ +0.39 | - |
| F4 | -0.66 | -0.76 | -0.53 | -0.18 | -0.69 | -1.10 | -1.01 | -0.21 | -1.07 | ⚠️ -1.61 | ⚠️ -1.80 |
| F5 | +0.08 | -0.10 | -0.20 | -0.12 | ⚠️ -0.31 | -0.23 | -0.16 | ⚠️ -0.36 | ⚠️ -0.31 | -0.30 | -0.23 |
| F6 | ⚠️ -1.19 | ⚠️ -1.19 | ⚠️ -1.17 | ⚠️ -1.28 | ⚠️ -1.47 | -0.88 | ⚠️ -1.15 | ⚠️ -1.18 | ⚠️ -1.52 | ⚠️ -1.34 | ⚠️ -1.40 |
| confirmado |  |  |  |  | ✅ − |  |  | ✅ − | ✅ − | ✅ − | ✅ − |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -0.01 | ⚠️ -0.54 | ⚠️ -0.77 | -0.47 | -0.15 | +0.12 | +0.25 | +0.16 | +0.36 | +0.32 | - |
| F4 | ⚠️ -0.61 | -0.08 | -0.44 | -0.06 | -0.43 | -0.49 | ⚠️ -0.91 | -0.27 | ⚠️ -0.74 | ⚠️ -1.28 | ⚠️ -1.62 |
| F5 | -0.28 | -0.19 | ⚠️ -0.39 | -0.26 | ⚠️ -0.34 | -0.32 | -0.24 | -0.27 | -0.23 | -0.12 | -0.19 |
| F6 | ⚠️ -0.97 | ⚠️ -0.66 | ⚠️ -0.89 | ⚠️ -0.94 | ⚠️ -0.74 | ⚠️ -0.59 | ⚠️ -1.11 | ⚠️ -1.21 | ⚠️ -1.37 | ⚠️ -1.21 | ⚠️ -1.51 |
| confirmado | ✅ − | ✅ − | ✅ − |  | ✅ − |  | ✅ − |  | ✅ − | ✅ − | ✅ − |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.01 | -0.14 | -0.07 | -0.15 | +0.01 | ⚠️ +0.60 | ⚠️ +0.36 | +0.12 | +0.08 | +0.07 | - |
| F4 | -0.02 | +0.53 | +0.41 | -0.07 | -0.11 | ⚠️ -0.78 | ⚠️ -0.75 | -0.38 | -0.48 | -0.36 | ⚠️ -0.78 |
| F5 | -0.01 | +0.04 | -0.14 | -0.15 | -0.15 | -0.11 | -0.01 | -0.20 | -0.26 | -0.25 | +0.08 |
| F6 | ⚠️ -0.69 | ⚠️ -0.66 | ⚠️ -0.81 | ⚠️ -0.70 | -0.33 | -0.13 | -0.27 | -0.30 | -0.36 | ⚠️ -0.54 | ⚠️ -0.45 |
| confirmado |  |  |  |  |  |  |  |  |  |  | ✅ − |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.12 | -0.12 | -0.16 | -0.14 | -0.19 | +0.17 | +0.06 | +0.09 | +0.22 | +0.22 | - |
| F4 | -0.97 | -0.75 | -0.60 | -0.47 | -0.69 | -0.65 | -0.71 | -0.13 | -0.95 | ⚠️ -1.57 | ⚠️ -1.51 |
| F5 | -0.06 | -0.01 | -0.20 | -0.11 | -0.20 | -0.22 | -0.21 | -0.24 | ⚠️ -0.41 | ⚠️ -0.45 | -0.28 |
| F6 | ⚠️ -0.93 | ⚠️ -0.95 | ⚠️ -1.03 | ⚠️ -1.02 | ⚠️ -1.10 | ⚠️ -0.79 | ⚠️ -0.87 | ⚠️ -0.78 | ⚠️ -1.23 | ⚠️ -1.24 | ⚠️ -1.10 |
| confirmado |  |  |  |  |  |  |  |  | ✅ − | ✅ − | ✅ − |

###### Tmin (°C)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -0.45 | -0.17 | -0.22 | -0.10 | -0.30 | -0.06 | +0.17 | -0.13 | -0.35 | -0.43 | - |
| F4 | ⚠️ -0.49 | ⚠️ -0.46 | -0.31 | -0.20 | -0.35 | -0.21 | -0.04 | -0.04 | ⚠️ -0.45 | ⚠️ -0.76 | ⚠️ -0.44 |
| F5 | -0.19 | -0.21 | -0.28 | -0.14 | -0.19 | -0.12 | +0.09 | -0.13 | ⚠️ -0.33 | ⚠️ -0.46 | -0.14 |
| F6 | +0.21 | +0.16 | -0.04 | -0.10 | +0.02 | +0.18 | ⚠️ +0.43 | +0.28 | +0.16 | +0.16 | +0.32 |
| confirmado |  |  |  |  |  |  |  |  | ✅ − | ✅ − |  |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -0.26 | -0.06 | +0.11 | -0.08 | ⚠️ -0.53 | +0.12 | +0.00 | +0.19 | +0.04 | +0.06 | - |
| F4 | -0.22 | -0.13 | +0.04 | -0.18 | ⚠️ -0.31 | ⚠️ -0.33 | ⚠️ -0.37 | +0.02 | ⚠️ -0.31 | ⚠️ -0.47 | ⚠️ -0.32 |
| F5 | -0.09 | -0.10 | -0.04 | -0.17 | -0.21 | -0.03 | -0.03 | +0.04 | -0.03 | -0.10 | +0.02 |
| F6 | +0.30 | +0.26 | +0.10 | -0.13 | +0.32 | +0.27 | +0.32 | +0.23 | ⚠️ +0.41 | +0.33 | ⚠️ +0.57 |
| confirmado |  |  |  |  | ✅ − |  |  |  |  |  |  |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -0.01 | +0.07 | +0.05 | +0.34 | -0.26 | -0.14 | -0.07 | -0.05 | +0.10 | -0.00 | - |
| F4 | ⚠️ -0.51 | ⚠️ -0.41 | -0.25 | -0.14 | ⚠️ -0.47 | ⚠️ -0.55 | ⚠️ -0.54 | +0.08 | ⚠️ -0.47 | ⚠️ -0.61 | ⚠️ -0.64 |
| F5 | -0.11 | -0.16 | -0.08 | +0.14 | -0.13 | +0.03 | +0.04 | +0.12 | +0.13 | +0.05 | +0.20 |
| F6 | +0.02 | +0.09 | -0.20 | -0.34 | -0.06 | +0.17 | +0.08 | +0.28 | +0.09 | +0.24 | +0.23 |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.01 | -0.25 | -0.22 | -0.08 | -0.52 | +0.09 | -0.11 | +0.11 | +0.07 | +0.04 | - |
| F4 | -0.30 | -0.20 | -0.10 | -0.26 | -0.37 | -0.29 | -0.41 | -0.14 | -0.41 | -0.49 | -0.45 |
| F5 | -0.21 | -0.33 | -0.25 | -0.20 | -0.31 | -0.01 | -0.07 | -0.01 | -0.04 | -0.02 | -0.00 |
| F6 | +0.08 | -0.01 | -0.29 | ⚠️ -0.82 | ⚠️ -0.47 | -0.29 | -0.11 | -0.15 | -0.21 | -0.10 | +0.01 |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.04 | +0.00 | +0.02 | +0.02 | +0.24 | -0.29 | +0.02 | -0.03 | +0.18 | ⚠️ +0.35 | - |
| F4 | -0.02 | -0.04 | +0.06 | -0.17 | -0.10 | -0.24 | -0.21 | -0.10 | -0.26 | -0.07 | -0.16 |
| F5 | +0.05 | +0.11 | +0.02 | -0.03 | -0.05 | -0.13 | +0.13 | +0.06 | +0.05 | +0.09 | +0.04 |
| F6 | +0.17 | +0.22 | -0.01 | -0.23 | -0.01 | +0.15 | +0.39 | +0.39 | +0.35 | +0.44 | +0.42 |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -0.19 | -0.05 | -0.04 | +0.06 | -0.26 | +0.01 | +0.11 | +0.03 | -0.05 | -0.09 | - |
| F4 | ⚠️ -0.41 | ⚠️ -0.35 | -0.21 | -0.20 | ⚠️ -0.37 | ⚠️ -0.33 | -0.27 | -0.04 | ⚠️ -0.43 | ⚠️ -0.62 | ⚠️ -0.46 |
| F5 | -0.15 | -0.17 | -0.18 | -0.10 | -0.19 | -0.07 | +0.04 | -0.03 | -0.13 | -0.21 | -0.02 |
| F6 | +0.11 | +0.09 | -0.13 | ⚠️ -0.30 | -0.06 | +0.08 | +0.22 | +0.17 | +0.11 | +0.14 | +0.26 |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

###### Radiação (%)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | ⚠️ -4.6% | ⚠️ -3.9% | ⚠️ -3.6% | +0.4% | -1.2% | ⚠️ -7.9% | ⚠️ -6.5% | ⚠️ -8.1% | ⚠️ -10.0% | ⚠️ -11.1% | - |
| F4 | -1.4% | -1.0% | -2.2% | -2.2% | -2.1% | ⚠️ -3.8% | ⚠️ -4.1% | ⚠️ -3.8% | ⚠️ -3.9% | ⚠️ -3.1% | ⚠️ -3.9% |
| F5 | -2.6% | -0.6% | -3.0% | -1.9% | -2.0% | ⚠️ -5.5% | ⚠️ -6.1% | ⚠️ -6.5% | ⚠️ -7.9% | ⚠️ -8.9% | ⚠️ -6.1% |
| F6 | -4.1% | -1.6% | -2.4% | +0.2% | +4.6% | -0.0% | +2.9% | +1.8% | +4.0% | ⚠️ -12.7% | ⚠️ -12.9% |
| confirmado |  |  |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.6% | +1.7% | +1.7% | +1.6% | +1.3% | +0.9% | -3.2% | -1.6% | -3.4% | -1.8% | - |
| F4 | -0.9% | -0.7% | -1.3% | -2.1% | -2.4% | ⚠️ -2.7% | ⚠️ -4.3% | ⚠️ -2.7% | ⚠️ -3.1% | -2.3% | -2.4% |
| F5 | -1.3% | -0.9% | -1.1% | -2.0% | -1.6% | -1.6% | ⚠️ -6.0% | ⚠️ -3.8% | ⚠️ -5.2% | ⚠️ -3.6% | ⚠️ -4.7% |
| F6 | -4.0% | -6.0% | -6.7% | -4.2% | -3.8% | -4.4% | -5.1% | -4.4% | -3.9% | ⚠️ -11.5% | ⚠️ -12.9% |
| confirmado |  |  |  |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -2.3% | -2.0% | -1.9% | +0.1% | -1.9% | -5.5% | -1.2% | -6.0% | -4.6% | -5.9% | - |
| F4 | -1.2% | -0.6% | -2.1% | -1.7% | -2.3% | ⚠️ -2.8% | ⚠️ -3.0% | -2.0% | +0.3% | -0.7% | -0.2% |
| F5 | -1.2% | +0.4% | -1.5% | -1.0% | -3.1% | -3.3% | -2.6% | ⚠️ -3.6% | -2.1% | ⚠️ -3.8% | -1.8% |
| F6 | -1.9% | -2.9% | ⚠️ -4.1% | -0.3% | -1.3% | -3.0% | -0.6% | -2.2% | +2.9% | ⚠️ -11.3% | ⚠️ -8.2% |
| confirmado |  |  |  |  |  |  |  |  |  | ✅ − |  |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -2.0% | +0.4% | -0.8% | +1.7% | +1.1% | -1.4% | +0.1% | -1.2% | -1.7% | -1.8% | - |
| F4 | +0.8% | +0.6% | +0.1% | +0.0% | -0.2% | -1.3% | ⚠️ -3.0% | -0.1% | +0.7% | -0.2% | +0.2% |
| F5 | -0.4% | +0.7% | +0.0% | +0.3% | -0.5% | -1.5% | ⚠️ -3.1% | -1.2% | -1.2% | -1.7% | -1.0% |
| F6 | +1.3% | -2.0% | -2.3% | +0.1% | +0.5% | -1.6% | -1.2% | +0.2% | ⚠️ +3.2% | ⚠️ -9.9% | ⚠️ -8.6% |
| confirmado |  |  |  |  |  |  | ✅ − |  |  |  |  |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -1.4% | -0.2% | -0.1% | +1.6% | -1.2% | -3.0% | ⚠️ +3.6% | -2.5% | -2.3% | -3.2% | - |
| F4 | -0.3% | -0.8% | -0.6% | -1.0% | -0.7% | -1.1% | -2.2% | -0.4% | +1.1% | +0.5% | -0.7% |
| F5 | +0.3% | -0.7% | -1.5% | -1.2% | -2.3% | -2.8% | -2.7% | -2.5% | -2.7% | ⚠️ -4.1% | -1.5% |
| F6 | -0.2% | -0.4% | -0.7% | +0.9% | +0.9% | +0.2% | +0.5% | +0.9% | +2.1% | ⚠️ -11.2% | ⚠️ -8.0% |
| confirmado |  |  |  |  |  |  |  |  |  | ✅ − |  |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -1.3% | -0.4% | -0.4% | +2.1% | +0.7% | ⚠️ -3.5% | -2.2% | ⚠️ -4.0% | ⚠️ -5.0% | ⚠️ -5.5% | - |
| F4 | -0.7% | -0.4% | -1.4% | -1.6% | -1.7% | ⚠️ -2.7% | ⚠️ -3.5% | -2.4% | -1.9% | -1.7% | -2.0% |
| F5 | -1.8% | -0.5% | -2.0% | -1.6% | -2.1% | ⚠️ -3.9% | ⚠️ -5.0% | ⚠️ -4.7% | ⚠️ -5.3% | ⚠️ -5.9% | ⚠️ -4.2% |
| F6 | -2.7% | -2.6% | -3.3% | -0.6% | +1.1% | -1.5% | +0.2% | -0.3% | +2.2% | ⚠️ -11.6% | ⚠️ -11.0% |
| confirmado |  |  |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |

###### Umidade relativa (p.p.)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | ⚠️ +4.83 | +2.98 | +2.02 | +1.30 | +1.72 | +0.46 | +0.67 | -0.81 | +3.05 | ⚠️ +6.11 | ⚠️ +4.13 |
| F5 | +0.55 | -0.92 | +0.11 | -0.39 | -0.00 | +1.54 | +1.13 | +1.76 | ⚠️ +3.50 | ⚠️ +3.77 | +0.95 |
| F6 | ⚠️ +3.25 | ⚠️ +3.34 | ⚠️ +4.17 | ⚠️ +4.46 | ⚠️ +4.47 | ⚠️ +4.00 | ⚠️ +3.89 | ⚠️ +3.42 | ⚠️ +6.22 | ⚠️ +6.63 | ⚠️ +3.80 |
| confirmado | ✅ + |  |  |  |  |  |  |  | ✅ + | ✅ + | ✅ + |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | +0.95 | +0.22 | -0.11 | +0.39 | +1.11 | +1.74 | ⚠️ +3.97 | +0.67 | ⚠️ +2.57 | ⚠️ +4.00 | ⚠️ +4.20 |
| F5 | -0.97 | -1.48 | -0.97 | -0.99 | -0.13 | +1.33 | ⚠️ +3.11 | ⚠️ +2.35 | ⚠️ +2.20 | ⚠️ +2.09 | ⚠️ +2.92 |
| F6 | -0.51 | -0.75 | -0.09 | -0.75 | -0.70 | +1.26 | ⚠️ +5.54 | ⚠️ +6.10 | ⚠️ +6.27 | ⚠️ +5.57 | ⚠️ +5.31 |
| confirmado |  |  |  |  |  |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | +3.38 | +2.79 | +2.06 | +0.89 | +3.47 | +3.92 | +4.40 | -0.07 | +4.99 | ⚠️ +6.75 | ⚠️ +8.22 |
| F5 | -1.42 | -1.36 | -0.92 | -1.17 | +0.67 | +1.33 | +0.85 | +1.82 | +1.87 | +1.33 | +0.96 |
| F6 | +5.41 | +4.69 | ⚠️ +5.73 | ⚠️ +7.72 | ⚠️ +8.26 | +5.32 | ⚠️ +8.76 | ⚠️ +8.25 | ⚠️ +10.89 | ⚠️ +9.14 | ⚠️ +9.60 |
| confirmado |  |  |  |  |  |  |  |  |  | ✅ + | ✅ + |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | ⚠️ +2.36 | +0.21 | +0.72 | +0.93 | ⚠️ +2.02 | +1.45 | ⚠️ +4.12 | +1.32 | ⚠️ +3.99 | ⚠️ +6.99 | ⚠️ +7.26 |
| F5 | +0.41 | +0.40 | +0.65 | +0.84 | +1.47 | +1.65 | ⚠️ +2.08 | ⚠️ +2.01 | ⚠️ +2.23 | ⚠️ +2.21 | ⚠️ +2.26 |
| F6 | ⚠️ +3.50 | +2.58 | ⚠️ +3.60 | ⚠️ +6.24 | ⚠️ +5.76 | ⚠️ +6.06 | ⚠️ +10.17 | ⚠️ +10.74 | ⚠️ +12.11 | ⚠️ +11.94 | ⚠️ +12.20 |
| confirmado | ✅ + |  |  |  | ✅ + |  | ✅ + | ✅ + | ✅ + | ✅ + | ✅ + |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | +0.67 | ⚠️ -2.76 | -2.52 | -0.25 | -0.23 | +2.21 | +2.54 | +0.86 | +1.89 | +1.33 | ⚠️ +4.15 |
| F5 | +0.11 | -0.04 | +0.44 | +0.51 | +0.66 | +1.81 | +1.57 | +1.93 | +1.83 | +1.90 | +1.46 |
| F6 | ⚠️ +4.47 | +3.39 | ⚠️ +3.65 | ⚠️ +3.74 | +2.43 | +2.50 | ⚠️ +5.15 | ⚠️ +4.70 | ⚠️ +5.63 | ⚠️ +6.55 | ⚠️ +6.69 |
| confirmado |  |  |  |  |  |  |  |  |  |  | ✅ + |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F4 | ⚠️ +3.37 | +1.82 | +1.26 | +1.00 | +1.93 | +1.69 | +2.60 | +0.06 | ⚠️ +3.45 | ⚠️ +5.70 | ⚠️ +5.38 |
| F5 | -0.18 | -0.93 | -0.24 | -0.48 | +0.28 | +1.45 | +1.54 | +1.88 | ⚠️ +2.65 | ⚠️ +2.65 | +1.46 |
| F6 | +3.07 | +2.75 | +3.56 | ⚠️ +4.26 | ⚠️ +4.23 | +3.84 | ⚠️ +5.88 | ⚠️ +5.71 | ⚠️ +7.70 | ⚠️ +7.47 | ⚠️ +6.30 |
| confirmado |  |  |  |  |  |  |  |  | ✅ + | ✅ + | ✅ + |

###### Vento (%)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -14.9% | -10.7% | -10.4% | -3.7% | -7.2% | -9.0% | -7.4% | ⚠️ -17.0% | ⚠️ -16.7% | -13.8% | - |
| F4 | -4.0% | -0.3% | -4.5% | -2.4% | -7.7% | -7.9% | -7.1% | ⚠️ -11.6% | -7.7% | -2.3% | +0.9% |
| F5 | -8.7% | -4.6% | -4.7% | -4.0% | -8.7% | ⚠️ -11.0% | -9.2% | ⚠️ -15.4% | ⚠️ -15.6% | ⚠️ -13.5% | -1.2% |
| F6 | -8.7% | -6.1% | -2.9% | -0.4% | -5.2% | -4.9% | -6.3% | -9.5% | -9.7% | -5.6% | +3.3% |
| confirmado |  |  |  |  |  |  |  | ✅ − | ✅ − |  |  |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -12.7% | -13.8% | -17.7% | -18.7% | -9.1% | -9.9% | -10.6% | -15.2% | -16.5% | -16.4% | - |
| F4 | -8.3% | -9.8% | -10.0% | -12.2% | -12.0% | -15.1% | -14.0% | -15.1% | -14.7% | -14.6% | -13.6% |
| F5 | -7.8% | -9.6% | -9.6% | -9.2% | -9.7% | -13.4% | -13.1% | -16.3% | -16.0% | -16.1% | -14.7% |
| F6 | ⚠️ -16.8% | ⚠️ -19.0% | -11.3% | -3.6% | -1.7% | -6.2% | -7.3% | -9.9% | -8.6% | -8.4% | -6.7% |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -9.9% | -11.1% | ⚠️ -14.3% | -7.4% | -1.2% | -9.8% | -10.0% | -8.3% | -8.6% | -10.9% | - |
| F4 | -9.1% | -10.8% | ⚠️ -12.8% | -6.4% | -7.8% | -9.3% | -8.8% | -3.0% | -6.2% | -7.2% | -6.9% |
| F5 | -4.4% | -7.7% | -8.1% | -1.0% | -3.0% | -10.0% | -8.9% | -5.6% | -4.9% | -10.2% | -5.4% |
| F6 | -16.0% | -15.5% | -18.6% | -14.6% | -15.7% | -15.9% | -17.4% | -12.9% | -14.9% | -15.6% | -14.2% |
| confirmado |  |  | ✅ − |  |  |  |  |  |  |  |  |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +5.2% | +1.5% | +0.2% | -0.1% | ⚠️ +12.1% | +1.4% | -1.9% | -2.1% | -2.0% | -1.9% | - |
| F4 | +3.2% | +2.3% | +1.5% | +2.7% | +2.0% | -2.1% | -1.8% | +1.0% | +0.3% | -0.0% | -1.7% |
| F5 | +4.9% | +1.8% | +0.7% | +4.6% | +5.7% | +0.0% | -1.5% | -0.4% | +1.0% | -0.6% | -2.0% |
| F6 | +3.8% | +3.6% | -1.4% | -7.6% | -0.5% | -2.2% | -4.1% | -2.0% | -2.0% | -2.8% | -2.8% |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.0% | -1.8% | +0.4% | -1.8% | +3.7% | -4.8% | -7.4% | -3.9% | +1.1% | -3.5% | - |
| F4 | +0.8% | -1.3% | +2.5% | +2.1% | +5.0% | -4.7% | -7.5% | -1.6% | +1.4% | -0.4% | -3.5% |
| F5 | +0.0% | -1.9% | +1.3% | +4.4% | +7.0% | -3.6% | -7.5% | -1.7% | +5.4% | -1.0% | -1.6% |
| F6 | +0.0% | +0.5% | +10.9% | +22.5% | ⚠️ +27.1% | +17.6% | +14.5% | +19.8% | ⚠️ +25.7% | +21.5% | +18.6% |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -9.8% | -9.4% | -10.4% | -7.5% | -3.4% | -8.6% | -8.5% | -12.5% | -12.2% | -12.2% | - |
| F4 | -4.0% | -4.5% | -6.1% | -3.8% | -5.6% | -7.6% | -7.7% | -6.8% | -6.1% | -4.5% | -4.4% |
| F5 | -5.9% | -6.1% | -6.2% | -3.5% | -5.2% | -9.6% | -9.5% | ⚠️ -10.8% | ⚠️ -10.1% | ⚠️ -11.0% | -6.3% |
| F6 | -9.4% | -9.1% | -6.1% | -1.9% | -1.8% | -3.8% | -5.5% | -5.4% | -5.1% | -4.2% | -1.0% |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

###### ETo (%)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -4.0% | -3.2% | -3.0% | +0.4% | -3.0% | ⚠️ -7.2% | ⚠️ -6.2% | ⚠️ -8.2% | ⚠️ -10.1% | ⚠️ -10.6% | - |
| F6 | -10.0% | -7.1% | -7.5% | -6.0% | -2.3% | -4.8% | -0.7% | -1.7% | -4.3% | ⚠️ -15.8% | ⚠️ -14.1% |
| confirmado |  |  |  |  |  |  |  |  |  | ✅ − |  |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.0% | +0.4% | -0.3% | -1.2% | -2.0% | -2.8% | ⚠️ -5.5% | ⚠️ -4.8% | ⚠️ -5.2% | ⚠️ -3.8% | - |
| F6 | -4.7% | -4.2% | -1.3% | +3.1% | +4.1% | +1.6% | -4.3% | -2.9% | -4.2% | ⚠️ -7.6% | ⚠️ -9.3% |
| confirmado |  |  |  |  |  |  |  |  |  | ✅ − |  |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -1.3% | -2.4% | -3.0% | -0.2% | -2.1% | -3.7% | -4.0% | ⚠️ -6.2% | -4.3% | -5.7% | - |
| F6 | ⚠️ -9.5% | ⚠️ -9.8% | ⚠️ -11.0% | ⚠️ -10.6% | ⚠️ -12.6% | ⚠️ -10.6% | ⚠️ -12.0% | ⚠️ -12.2% | ⚠️ -11.0% | ⚠️ -17.6% | ⚠️ -15.4% |
| confirmado |  |  |  |  |  |  |  | ✅ − |  |  |  |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.0% | -0.6% | -1.6% | -1.0% | -0.3% | -1.2% | -3.0% | -2.1% | -2.0% | -2.1% | - |
| F6 | -4.2% | -3.6% | -6.3% | -7.1% | -6.4% | ⚠️ -8.5% | ⚠️ -14.3% | ⚠️ -13.2% | ⚠️ -11.9% | ⚠️ -18.8% | ⚠️ -19.5% |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -2.3% | +0.7% | +1.1% | +1.3% | +1.6% | +1.1% | +0.7% | -2.0% | -1.1% | -1.3% | - |
| F6 | -5.9% | -6.1% | -4.6% | -2.1% | +1.2% | -4.4% | -6.6% | -5.4% | -2.3% | ⚠️ -11.7% | ⚠️ -12.7% |
| confirmado |  |  |  |  |  |  |  |  |  |  |  |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -1.6% | -1.3% | -1.6% | +0.3% | -1.6% | ⚠️ -4.1% | ⚠️ -4.5% | ⚠️ -5.8% | ⚠️ -6.2% | ⚠️ -6.5% | - |
| F6 | ⚠️ -9.1% | ⚠️ -7.8% | ⚠️ -7.6% | ⚠️ -5.9% | -4.4% | ⚠️ -6.0% | ⚠️ -6.8% | ⚠️ -6.7% | ⚠️ -7.4% | ⚠️ -15.4% | ⚠️ -14.8% |
| confirmado |  |  |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |  |

###### VPD (kPa)

**Norte**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.060 | -0.057 | -0.078 | -0.032 | -0.096 | -0.092 | ⚠️ -0.114 | -0.092 | ⚠️ -0.125 | ⚠️ -0.129 | - |
| F4 | ⚠️ -0.317 | ⚠️ -0.202 | -0.149 | -0.098 | -0.124 | -0.052 | -0.048 | +0.029 | ⚠️ -0.222 | ⚠️ -0.416 | ⚠️ -0.276 |
| F5 | -0.032 | +0.035 | -0.023 | +0.010 | -0.009 | ⚠️ -0.063 | -0.047 | ⚠️ -0.073 | ⚠️ -0.160 | ⚠️ -0.177 | -0.048 |
| F6 | ⚠️ -0.143 | ⚠️ -0.140 | ⚠️ -0.181 | ⚠️ -0.188 | ⚠️ -0.193 | ⚠️ -0.167 | ⚠️ -0.141 | ⚠️ -0.126 | ⚠️ -0.289 | ⚠️ -0.300 | ⚠️ -0.157 |
| confirmado | ✅ − | ✅ − |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |

**Nordeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.111 | -0.046 | -0.064 | -0.061 | -0.091 | ⚠️ -0.135 | ⚠️ -0.128 | -0.080 | -0.042 | -0.046 | - |
| F4 | -0.081 | -0.031 | +0.007 | -0.020 | -0.077 | -0.077 | ⚠️ -0.191 | +0.009 | ⚠️ -0.148 | ⚠️ -0.222 | ⚠️ -0.217 |
| F5 | +0.045 | +0.066 | +0.053 | +0.048 | +0.005 | -0.047 | ⚠️ -0.118 | -0.075 | -0.082 | -0.080 | ⚠️ -0.106 |
| F6 | +0.059 | +0.069 | +0.030 | +0.043 | +0.053 | -0.033 | ⚠️ -0.205 | ⚠️ -0.219 | ⚠️ -0.241 | ⚠️ -0.207 | ⚠️ -0.188 |
| confirmado |  |  |  |  |  |  | ✅ − |  | ✅ − | ✅ − | ✅ − |

**Centro-Oeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.050 | -0.052 | -0.075 | -0.026 | -0.083 | +0.037 | -0.090 | -0.082 | -0.070 | -0.045 | - |
| F4 | -0.201 | -0.150 | -0.121 | -0.038 | -0.195 | ⚠️ -0.255 | ⚠️ -0.249 | -0.015 | ⚠️ -0.325 | ⚠️ -0.387 | ⚠️ -0.449 |
| F5 | +0.045 | +0.042 | +0.018 | +0.040 | -0.046 | -0.053 | -0.030 | -0.071 | ⚠️ -0.089 | -0.065 | -0.041 |
| F6 | ⚠️ -0.254 | ⚠️ -0.197 | ⚠️ -0.256 | ⚠️ -0.317 | ⚠️ -0.348 | ⚠️ -0.222 | ⚠️ -0.331 | ⚠️ -0.308 | ⚠️ -0.476 | ⚠️ -0.362 | ⚠️ -0.377 |
| confirmado |  |  |  |  |  | ✅ − | ✅ − |  | ✅ − | ✅ − | ✅ − |

**Sudeste**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.058 | -0.082 | -0.090 | -0.110 | -0.136 | -0.040 | -0.132 | -0.096 | -0.077 | -0.076 | - |
| F4 | ⚠️ -0.133 | -0.019 | -0.058 | -0.031 | ⚠️ -0.109 | -0.088 | ⚠️ -0.199 | -0.059 | ⚠️ -0.215 | ⚠️ -0.343 | ⚠️ -0.362 |
| F5 | -0.030 | -0.027 | -0.030 | -0.035 | -0.068 | -0.060 | -0.067 | -0.065 | ⚠️ -0.085 | ⚠️ -0.071 | -0.068 |
| F6 | -0.114 | -0.081 | ⚠️ -0.133 | ⚠️ -0.214 | ⚠️ -0.180 | ⚠️ -0.194 | ⚠️ -0.319 | ⚠️ -0.343 | ⚠️ -0.405 | ⚠️ -0.376 | ⚠️ -0.388 |
| confirmado |  |  |  |  | ✅ − |  | ✅ − |  | ✅ − | ✅ − | ✅ − |

**Sul**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | -0.058 | +0.002 | +0.005 | +0.030 | +0.021 | ⚠️ +0.080 | -0.010 | -0.026 | -0.027 | -0.007 | - |
| F4 | -0.008 | +0.097 | +0.080 | +0.003 | -0.001 | ⚠️ -0.142 | ⚠️ -0.130 | -0.069 | -0.081 | -0.050 | ⚠️ -0.189 |
| F5 | +0.001 | +0.007 | -0.019 | -0.015 | -0.026 | ⚠️ -0.053 | -0.037 | ⚠️ -0.053 | ⚠️ -0.061 | ⚠️ -0.058 | -0.037 |
| F6 | ⚠️ -0.121 | ⚠️ -0.099 | ⚠️ -0.114 | ⚠️ -0.105 | -0.062 | -0.060 | ⚠️ -0.124 | ⚠️ -0.138 | ⚠️ -0.161 | ⚠️ -0.179 | ⚠️ -0.198 |
| confirmado |  |  |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |

**Brasil**

| Família | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2 | +0.065 | -0.046 | -0.064 | -0.034 | -0.082 | -0.051 | -0.100 | -0.077 | -0.081 | -0.077 | - |
| F4 | ⚠️ -0.209 | -0.121 | -0.097 | -0.066 | -0.129 | -0.124 | -0.154 | -0.014 | ⚠️ -0.225 | ⚠️ -0.348 | ⚠️ -0.311 |
| F5 | -0.000 | +0.033 | -0.002 | +0.016 | -0.021 | ⚠️ -0.057 | ⚠️ -0.058 | ⚠️ -0.070 | ⚠️ -0.117 | ⚠️ -0.117 | ⚠️ -0.058 |
| F6 | ⚠️ -0.129 | -0.109 | ⚠️ -0.153 | ⚠️ -0.174 | ⚠️ -0.173 | ⚠️ -0.154 | ⚠️ -0.213 | ⚠️ -0.208 | ⚠️ -0.326 | ⚠️ -0.300 | ⚠️ -0.239 |
| confirmado | ✅ − |  |  |  |  | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − | ✅ − |

##### A2. O clima (El Niño / La Niña) explica?

Por família: regressão da anomalia mensal contra o RONI (1981–2019, defasagem 0–3 com o maior |r|), resíduo médio de 2020–2024 (condição a: < tolerância ou < 2 erros-padrão); análogos (condição b: diferença entre os episódios de agora e os do passado < tolerância, nas fases avaliáveis).

| Variável | Região | Família | defas. | r | resíduo 2020–24 | 2 EP | (a) | La Niña agora − passado | El Niño agora − passado | (b) | veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Umidade relativa | Brasil | F4 | 3 | +0.27 | +2.44 | +1.26 | ❌ | +0.73 | +3.29 | ❌ | não explica |
| Umidade relativa | Brasil | F5 | 3 | +0.19 | +2.22 | +0.62 | ❌ | +1.58 | +3.00 | ❌ | não explica |
| Umidade relativa | Brasil | F6 | 0 | +0.15 | +5.31 | +1.19 | ❌ | +4.76 | +5.99 | ❌ | não explica |
| Umidade relativa | Centro-Oeste | F4 | 3 | +0.12 | +3.65 | +1.76 | ❌ | +1.20 | +6.26 | ❌ | não explica |
| Umidade relativa | Centro-Oeste | F5 | 3 | +0.04 | +1.60 | +0.77 | ✅ | +0.66 | +2.78 | ❌ | inconclusivo |
| Umidade relativa | Centro-Oeste | F6 | 3 | +0.07 | +7.15 | +1.95 | ❌ | +6.67 | +8.46 | ❌ | não explica |
| Umidade relativa | Nordeste | F4 | 3 | +0.30 | +3.29 | +0.96 | ❌ | +2.98 | +2.59 | ❌ | não explica |
| Umidade relativa | Nordeste | F5 | 1 | +0.10 | +2.58 | +0.52 | ❌ | +2.93 | +2.72 | ❌ | não explica |
| Umidade relativa | Nordeste | F6 | 3 | -0.04 | +6.45 | +2.02 | ❌ | +6.59 | +5.44 | ❌ | não explica |
| Umidade relativa | Norte | F4 | 3 | +0.32 | +1.36 | +2.05 | ✅ | -1.03 | +1.54 | ✅ | explica |
| Umidade relativa | Norte | F5 | 2 | +0.22 | +2.42 | +1.36 | ❌ | +1.17 | +3.51 | ❌ | não explica |
| Umidade relativa | Norte | F6 | 0 | +0.14 | +3.14 | +1.79 | ❌ | +2.04 | +4.75 | ❌ | não explica |
| Umidade relativa | Sudeste | F4 | 3 | -0.03 | +3.30 | +1.01 | ❌ | +2.07 | +4.81 | ❌ | não explica |
| Umidade relativa | Sudeste | F5 | 2 | +0.08 | +1.98 | +0.50 | ✅ | +2.15 | +1.90 | ❌ | inconclusivo |
| Umidade relativa | Sudeste | F6 | 0 | +0.16 | +9.46 | +1.26 | ❌ | +9.51 | +9.92 | ❌ | não explica |
| Umidade relativa | Sul | F4 | 3 | -0.23 | +2.35 | +1.20 | ❌ | +2.64 | +3.51 | ❌ | não explica |
| Umidade relativa | Sul | F5 | 3 | -0.11 | +2.24 | +0.75 | ❌ | +2.03 | +2.60 | ❌ | não explica |
| Umidade relativa | Sul | F6 | 1 | +0.15 | +5.27 | +1.44 | ❌ | +5.45 | +2.80 | ❌ | não explica |
| ETo | Brasil | F2 | 1 | -0.33 | -4.4% | +1.3% | ❌ | -4.8% | -2.9% | ❌ | não explica |
| ETo | Brasil | F6 | 2 | -0.08 | -8.1% | +2.4% | ❌ | -6.3% | -1.8% | ❌ | não explica |
| ETo | Centro-Oeste | F2 | 3 | -0.18 | -3.0% | +1.8% | ❌ | -3.5% | -0.5% | ❌ | não explica |
| ETo | Centro-Oeste | F6 | 0 | +0.03 | -10.1% | +3.4% | ❌ | -9.2% | -6.1% | ❌ | não explica |
| ETo | Nordeste | F2 | 0 | -0.18 | -5.1% | +1.5% | ❌ | -6.3% | -4.3% | ❌ | não explica |
| ETo | Nordeste | F6 | 1 | -0.05 | -8.7% | +4.4% | ❌ | -6.9% | -1.7% | ❌ | não explica |
| ETo | Norte | F2 | 1 | -0.29 | -5.9% | +2.5% | ❌ | -6.0% | -4.0% | ❌ | não explica |
| ETo | Norte | F6 | 0 | -0.14 | -3.9% | +3.5% | ❌ | -1.2% | +1.8% | ✅ | inconclusivo |
| ETo | Sudeste | F2 | 3 | -0.16 | -1.4% | +1.1% | ✅ | -2.0% | +0.3% | ✅ | explica |
| ETo | Sudeste | F6 | 0 | -0.04 | -12.7% | +2.3% | ❌ | -11.8% | -8.2% | ❌ | não explica |
| ETo | Sul | F2 | 3 | -0.26 | -1.4% | +1.4% | ✅ | -1.8% | +1.2% | ✅ | explica |
| ETo | Sul | F6 | 3 | -0.02 | -5.0% | +2.9% | ❌ | -5.6% | +3.1% | ❌ | não explica |
| Chuva | Brasil | F1 | 0 | -0.07 | +13.2% | +2.4% | ❌ | +13.1% | +14.7% | ❌ | não explica |
| Chuva | Brasil | F2 | 0 | +0.07 | +17.4% | +2.3% | ❌ | +16.1% | +33.9% | ❌ | não explica |
| Chuva | Brasil | F3 | 1 | +0.14 | +3.4% | +1.5% | ✅ | +3.5% | +5.5% | ❌ | inconclusivo |
| Chuva | Brasil | F5 | 1 | +0.02 | +19.3% | +3.7% | ❌ | +15.5% | +35.5% | ❌ | não explica |
| Chuva | Centro-Oeste | F1 | 0 | +0.02 | +11.4% | +3.4% | ❌ | +10.6% | +19.9% | ❌ | não explica |
| Chuva | Centro-Oeste | F2 | 0 | +0.06 | +35.1% | +7.1% | ❌ | +37.5% | +56.7% | ❌ | não explica |
| Chuva | Centro-Oeste | F3 | 0 | +0.12 | +6.2% | +6.0% | ❌ | +6.5% | +9.0% | ❌ | não explica |
| Chuva | Centro-Oeste | F5 | 3 | -0.10 | +24.4% | +7.9% | ❌ | +17.0% | +42.2% | ❌ | não explica |
| Chuva | Nordeste | F1 | 3 | +0.08 | +16.8% | +3.4% | ❌ | +14.3% | +26.9% | ❌ | não explica |
| Chuva | Nordeste | F2 | 3 | +0.01 | +12.7% | +4.4% | ❌ | +11.3% | +21.6% | ❌ | não explica |
| Chuva | Nordeste | F3 | 3 | -0.05 | +6.8% | +4.1% | ❌ | +9.7% | +15.0% | ❌ | não explica |
| Chuva | Nordeste | F5 | 0 | +0.05 | +15.1% | +3.9% | ❌ | +16.0% | +25.4% | ❌ | não explica |
| Chuva | Norte | F1 | 3 | -0.04 | +15.7% | +3.5% | ❌ | +16.5% | +15.1% | ❌ | não explica |
| Chuva | Norte | F2 | 0 | +0.03 | +20.8% | +3.3% | ❌ | +16.2% | +49.3% | ❌ | não explica |
| Chuva | Norte | F3 | 1 | +0.12 | +4.0% | +1.6% | ✅ | +4.4% | +5.1% | ❌ | inconclusivo |
| Chuva | Norte | F5 | 1 | +0.04 | +24.2% | +3.4% | ❌ | +17.0% | +52.0% | ❌ | não explica |
| Chuva | Sudeste | F1 | 0 | -0.03 | +8.1% | +2.3% | ❌ | +8.2% | +7.1% | ❌ | não explica |
| Chuva | Sudeste | F2 | 1 | +0.07 | +14.5% | +6.8% | ❌ | +16.7% | +19.3% | ❌ | não explica |
| Chuva | Sudeste | F3 | 3 | +0.05 | +6.4% | +4.6% | ❌ | +9.3% | +7.3% | ❌ | não explica |
| Chuva | Sudeste | F5 | 3 | -0.02 | +14.3% | +6.0% | ❌ | +15.2% | +18.6% | ❌ | não explica |
| Chuva | Sul | F1 | 1 | -0.12 | +9.0% | +1.6% | ❌ | +7.7% | +8.6% | ❌ | não explica |
| Chuva | Sul | F2 | 0 | +0.07 | +12.6% | +4.0% | ❌ | +13.5% | +15.4% | ❌ | não explica |
| Chuva | Sul | F3 | 2 | -0.02 | +3.0% | +2.0% | ✅ | +3.0% | +3.7% | ✅ | explica |
| Chuva | Sul | F5 | 0 | +0.09 | +12.3% | +4.2% | ❌ | +13.5% | +14.9% | ❌ | não explica |
| Radiação | Brasil | F2 | 2 | -0.33 | -4.2% | +1.4% | ❌ | -4.0% | -2.5% | ❌ | não explica |
| Radiação | Brasil | F4 | 1 | -0.06 | -1.8% | +1.1% | ✅ | -2.2% | -0.2% | ✅ | explica |
| Radiação | Brasil | F5 | 1 | -0.22 | -3.8% | +1.1% | ❌ | -4.2% | -2.4% | ❌ | não explica |
| Radiação | Brasil | F6 | 1 | +0.05 | -1.8% | +1.3% | ✅ | +0.6% | +3.9% | ❌ | inconclusivo |
| Radiação | Centro-Oeste | F2 | 3 | -0.10 | -3.6% | +2.1% | ❌ | -2.5% | -2.0% | ✅ | inconclusivo |
| Radiação | Centro-Oeste | F4 | 1 | -0.01 | -2.1% | +1.3% | ✅ | -2.2% | +1.6% | ✅ | explica |
| Radiação | Centro-Oeste | F5 | 0 | -0.07 | -2.9% | +1.4% | ❌ | -3.2% | -0.5% | ❌ | não explica |
| Radiação | Centro-Oeste | F6 | 0 | +0.04 | -1.0% | +2.0% | ✅ | +1.0% | +6.5% | ❌ | inconclusivo |
| Radiação | Nordeste | F2 | 2 | -0.27 | -3.9% | +1.5% | ❌ | -4.2% | -3.4% | ❌ | não explica |
| Radiação | Nordeste | F4 | 0 | -0.12 | -2.4% | +0.9% | ✅ | -2.9% | -2.3% | ❌ | inconclusivo |
| Radiação | Nordeste | F5 | 2 | -0.29 | -3.2% | +0.8% | ❌ | -4.2% | -2.8% | ❌ | não explica |
| Radiação | Nordeste | F6 | 3 | +0.06 | -5.8% | +2.4% | ❌ | -3.7% | -3.5% | ❌ | não explica |
| Radiação | Norte | F2 | 1 | -0.32 | -5.9% | +2.8% | ❌ | -6.2% | -2.5% | ❌ | não explica |
| Radiação | Norte | F4 | 0 | -0.04 | -2.0% | +1.7% | ✅ | -2.5% | -1.0% | ✅ | explica |
| Radiação | Norte | F5 | 1 | -0.23 | -5.2% | +1.6% | ❌ | -5.5% | -3.2% | ❌ | não explica |
| Radiação | Norte | F6 | 3 | +0.05 | -0.1% | +2.1% | ✅ | +2.8% | +7.0% | ❌ | inconclusivo |
| Radiação | Sudeste | F2 | 3 | -0.04 | -1.2% | +1.2% | ✅ | -0.7% | -0.1% | ✅ | explica |
| Radiação | Sudeste | F4 | 3 | -0.14 | -0.5% | +0.9% | ✅ | -0.8% | +1.7% | ✅ | explica |
| Radiação | Sudeste | F5 | 0 | -0.09 | -1.6% | +0.9% | ✅ | -2.1% | -0.0% | ✅ | explica |
| Radiação | Sudeste | F6 | 3 | -0.03 | -0.6% | +1.3% | ✅ | +1.1% | +4.1% | ❌ | inconclusivo |
| Radiação | Sul | F2 | 3 | -0.07 | -2.1% | +1.6% | ✅ | -1.4% | -3.6% | ❌ | inconclusivo |
| Radiação | Sul | F4 | 3 | -0.05 | -0.2% | +1.5% | ✅ | +0.1% | +1.8% | ✅ | explica |
| Radiação | Sul | F5 | 0 | +0.03 | -2.9% | +1.4% | ✅ | -2.7% | -4.7% | ❌ | inconclusivo |
| Radiação | Sul | F6 | 3 | -0.08 | -0.2% | +2.2% | ✅ | +2.2% | +2.2% | ✅ | explica |
| Tmax | Brasil | F2 | 2 | +0.04 | +0.31 | +0.11 | ❌ | +0.20 | +0.28 | ✅ | inconclusivo |
| Tmax | Brasil | F4 | 3 | -0.36 | -0.68 | +0.24 | ❌ | -0.37 | -0.75 | ❌ | não explica |
| Tmax | Brasil | F5 | 2 | -0.30 | -0.29 | +0.11 | ✅ | -0.30 | -0.37 | ❌ | inconclusivo |
| Tmax | Brasil | F6 | 3 | +0.04 | -0.75 | +0.31 | ❌ | -0.65 | -0.98 | ❌ | não explica |
| Tmax | Centro-Oeste | F2 | 1 | +0.04 | +0.47 | +0.16 | ❌ | +0.28 | +0.37 | ❌ | não explica |
| Tmax | Centro-Oeste | F4 | 3 | -0.13 | -1.14 | +0.29 | ❌ | -0.75 | -1.57 | ❌ | não explica |
| Tmax | Centro-Oeste | F5 | 3 | -0.04 | -0.30 | +0.12 | ❌ | -0.33 | -0.42 | ❌ | não explica |
| Tmax | Centro-Oeste | F6 | 3 | +0.02 | -1.00 | +0.37 | ❌ | -0.99 | -1.42 | ❌ | não explica |
| Tmax | Nordeste | F2 | 3 | +0.05 | +0.47 | +0.22 | ❌ | +0.24 | +0.58 | ❌ | não explica |
| Tmax | Nordeste | F4 | 3 | -0.36 | -0.28 | +0.22 | ✅ | -0.22 | -0.13 | ✅ | explica |
| Tmax | Nordeste | F5 | 2 | -0.21 | +0.13 | +0.18 | ✅ | +0.02 | +0.08 | ✅ | explica |
| Tmax | Nordeste | F6 | 3 | +0.10 | -0.30 | +0.24 | ✅ | -0.35 | -0.58 | ❌ | inconclusivo |
| Tmax | Norte | F2 | 3 | +0.05 | +0.16 | +0.13 | ✅ | +0.10 | +0.17 | ✅ | explica |
| Tmax | Norte | F4 | 3 | -0.41 | -0.64 | +0.42 | ❌ | -0.18 | -0.56 | ❌ | não explica |
| Tmax | Norte | F5 | 2 | -0.33 | -0.49 | +0.19 | ❌ | -0.42 | -0.54 | ❌ | não explica |
| Tmax | Norte | F6 | 3 | +0.04 | -0.81 | +0.55 | ❌ | -0.60 | -1.00 | ❌ | não explica |
| Tmax | Sudeste | F2 | 3 | -0.09 | +0.41 | +0.19 | ❌ | +0.22 | +0.30 | ❌ | não explica |
| Tmax | Sudeste | F4 | 0 | +0.09 | -0.90 | +0.32 | ❌ | -0.65 | -1.20 | ❌ | não explica |
| Tmax | Sudeste | F5 | 2 | -0.10 | -0.25 | +0.15 | ✅ | -0.38 | -0.21 | ❌ | inconclusivo |
| Tmax | Sudeste | F6 | 3 | -0.02 | -0.98 | +0.26 | ❌ | -0.94 | -1.35 | ❌ | não explica |
| Tmax | Sul | F2 | 0 | +0.14 | +0.33 | +0.17 | ❌ | +0.46 | -0.11 | ❌ | não explica |
| Tmax | Sul | F4 | 3 | +0.17 | -0.44 | +0.31 | ❌ | -0.55 | -0.70 | ❌ | não explica |
| Tmax | Sul | F5 | 0 | +0.02 | -0.18 | +0.15 | ✅ | -0.12 | -0.36 | ❌ | inconclusivo |
| Tmax | Sul | F6 | 3 | -0.02 | -0.25 | +0.20 | ✅ | -0.19 | +0.17 | ✅ | explica |
| Tmin | Brasil | F2 | 3 | -0.15 | +0.04 | +0.10 | ✅ | +0.07 | +0.02 | ✅ | explica |
| Tmin | Brasil | F4 | 3 | -0.36 | -0.27 | +0.15 | ✅ | -0.16 | -0.30 | ✅ | explica |
| Tmin | Brasil | F5 | 3 | -0.32 | +0.06 | +0.13 | ✅ | +0.08 | +0.04 | ✅ | explica |
| Tmin | Brasil | F6 | 3 | +0.08 | +0.28 | +0.12 | ✅ | +0.37 | +0.21 | ❌ | inconclusivo |
| Tmin | Centro-Oeste | F2 | 3 | -0.06 | -0.01 | +0.16 | ✅ | +0.14 | +0.06 | ✅ | explica |
| Tmin | Centro-Oeste | F4 | 3 | -0.25 | -0.44 | +0.18 | ❌ | -0.28 | -0.59 | ❌ | não explica |
| Tmin | Centro-Oeste | F5 | 3 | -0.19 | +0.08 | +0.13 | ✅ | +0.18 | +0.17 | ✅ | explica |
| Tmin | Centro-Oeste | F6 | 0 | +0.04 | +0.17 | +0.17 | ✅ | +0.34 | +0.08 | ❌ | inconclusivo |
| Tmin | Nordeste | F2 | 3 | -0.27 | +0.12 | +0.13 | ✅ | +0.07 | +0.28 | ✅ | explica |
| Tmin | Nordeste | F4 | 3 | -0.26 | -0.27 | +0.13 | ✅ | -0.24 | -0.25 | ✅ | explica |
| Tmin | Nordeste | F5 | 2 | -0.28 | +0.06 | +0.12 | ✅ | +0.01 | +0.07 | ✅ | explica |
| Tmin | Nordeste | F6 | 0 | -0.01 | +0.29 | +0.14 | ✅ | +0.36 | +0.35 | ❌ | inconclusivo |
| Tmin | Norte | F2 | 3 | -0.15 | +0.04 | +0.19 | ✅ | +0.07 | -0.18 | ✅ | explica |
| Tmin | Norte | F4 | 3 | -0.38 | -0.19 | +0.22 | ✅ | -0.03 | -0.17 | ✅ | explica |
| Tmin | Norte | F5 | 3 | -0.33 | +0.05 | +0.27 | ✅ | +0.09 | -0.04 | ✅ | explica |
| Tmin | Norte | F6 | 3 | +0.01 | +0.43 | +0.17 | ❌ | +0.50 | +0.34 | ❌ | não explica |
| Tmin | Sudeste | F2 | 3 | +0.06 | +0.10 | +0.18 | ✅ | +0.06 | +0.21 | ✅ | explica |
| Tmin | Sudeste | F4 | 0 | -0.07 | -0.40 | +0.12 | ❌ | -0.34 | -0.43 | ❌ | não explica |
| Tmin | Sudeste | F5 | 1 | -0.10 | +0.05 | +0.11 | ✅ | -0.01 | +0.11 | ✅ | explica |
| Tmin | Sudeste | F6 | 3 | +0.19 | -0.07 | +0.15 | ✅ | -0.00 | -0.35 | ❌ | inconclusivo |
| Tmin | Sul | F2 | 0 | +0.10 | -0.06 | +0.21 | ✅ | -0.04 | +0.49 | ❌ | inconclusivo |
| Tmin | Sul | F4 | 1 | +0.08 | -0.12 | +0.19 | ✅ | -0.15 | -0.24 | ✅ | explica |
| Tmin | Sul | F5 | 0 | +0.14 | +0.05 | +0.17 | ✅ | +0.06 | +0.00 | ✅ | explica |
| Tmin | Sul | F6 | 1 | +0.15 | +0.23 | +0.23 | ✅ | +0.28 | +0.18 | ✅ | explica |
| Vento | Brasil | F2 | 1 | -0.03 | -12.9% | +4.9% | ❌ | -10.6% | -7.0% | ❌ | não explica |
| Vento | Brasil | F4 | 0 | +0.15 | -5.6% | +2.6% | ✅ | -6.0% | -1.8% | ✅ | explica |
| Vento | Brasil | F5 | 1 | -0.07 | -9.9% | +2.8% | ✅ | -8.8% | -4.1% | ✅ | explica |
| Vento | Brasil | F6 | 3 | +0.12 | -4.1% | +4.3% | ✅ | -3.9% | +1.5% | ✅ | explica |
| Vento | Centro-Oeste | F2 | 3 | -0.07 | -3.1% | +4.6% | ✅ | -1.8% | +4.2% | ✅ | explica |
| Vento | Centro-Oeste | F4 | 3 | -0.12 | +0.5% | +6.6% | ✅ | +0.4% | +6.4% | ✅ | explica |
| Vento | Centro-Oeste | F5 | 3 | -0.12 | -2.4% | +4.9% | ✅ | -1.0% | +5.5% | ✅ | explica |
| Vento | Centro-Oeste | F6 | 2 | -0.09 | -4.5% | +7.6% | ✅ | -6.0% | +1.4% | ✅ | explica |
| Vento | Nordeste | F2 | 1 | -0.09 | -19.5% | +7.9% | ❌ | -18.2% | -14.2% | ❌ | não explica |
| Vento | Nordeste | F4 | 0 | -0.03 | -14.6% | +5.7% | ❌ | -15.5% | -8.8% | ❌ | não explica |
| Vento | Nordeste | F5 | 0 | -0.11 | -16.9% | +5.6% | ❌ | -17.4% | -11.9% | ❌ | não explica |
| Vento | Nordeste | F6 | 3 | +0.08 | -10.1% | +10.0% | ❌ | -9.7% | +0.5% | ✅ | inconclusivo |
| Vento | Norte | F2 | 3 | +0.10 | -20.9% | +14.7% | ❌ | -15.9% | -13.7% | ❌ | não explica |
| Vento | Norte | F4 | 3 | +0.29 | -9.2% | +7.4% | ✅ | -7.2% | -8.2% | ✅ | explica |
| Vento | Norte | F5 | 3 | +0.06 | -16.9% | +8.4% | ❌ | -13.6% | -10.1% | ❌ | não explica |
| Vento | Norte | F6 | 3 | +0.19 | -10.1% | +10.7% | ✅ | -8.6% | -6.6% | ✅ | explica |
| Vento | Sudeste | F2 | 0 | +0.03 | -4.2% | +3.6% | ✅ | +0.0% | -1.3% | ✅ | explica |
| Vento | Sudeste | F4 | 1 | -0.05 | +0.2% | +4.3% | ✅ | +1.5% | +1.7% | ✅ | explica |
| Vento | Sudeste | F5 | 3 | -0.04 | -1.9% | +3.4% | ✅ | +0.6% | +2.0% | ✅ | explica |
| Vento | Sudeste | F6 | 0 | -0.05 | -2.1% | +7.0% | ✅ | +0.1% | -0.9% | ✅ | explica |
| Vento | Sul | F2 | 3 | -0.26 | +0.6% | +6.1% | ✅ | -3.8% | +7.9% | ✅ | explica |
| Vento | Sul | F4 | 0 | -0.14 | +2.5% | +8.3% | ✅ | -1.4% | +6.8% | ✅ | explica |
| Vento | Sul | F5 | 3 | -0.21 | +3.1% | +7.7% | ✅ | -1.6% | +10.4% | ❌ | inconclusivo |
| Vento | Sul | F6 | 1 | -0.16 | +20.0% | +12.9% | ❌ | +14.8% | +28.8% | ❌ | não explica |
| VPD | Brasil | F2 | 0 | -0.06 | -0.012 | +0.061 | ✅ | -0.035 | -0.092 | ❌ | inconclusivo |
| VPD | Brasil | F4 | 3 | -0.29 | -0.156 | +0.061 | ❌ | -0.058 | -0.207 | ❌ | não explica |
| VPD | Brasil | F5 | 3 | -0.24 | -0.085 | +0.024 | ❌ | -0.058 | -0.130 | ❌ | não explica |
| VPD | Brasil | F6 | 0 | -0.12 | -0.197 | +0.047 | ❌ | -0.167 | -0.286 | ❌ | não explica |
| VPD | Centro-Oeste | F2 | 3 | -0.14 | +0.039 | +0.092 | ✅ | -0.013 | -0.044 | ✅ | explica |
| VPD | Centro-Oeste | F4 | 3 | -0.11 | -0.241 | +0.082 | ❌ | -0.103 | -0.436 | ❌ | não explica |
| VPD | Centro-Oeste | F5 | 3 | -0.07 | -0.065 | +0.030 | ❌ | -0.025 | -0.125 | ❌ | não explica |
| VPD | Centro-Oeste | F6 | 0 | -0.06 | -0.276 | +0.077 | ❌ | -0.244 | -0.424 | ❌ | não explica |
| VPD | Nordeste | F2 | 3 | +0.17 | -0.018 | +0.064 | ✅ | -0.080 | -0.081 | ❌ | inconclusivo |
| VPD | Nordeste | F4 | 3 | -0.34 | -0.166 | +0.052 | ❌ | -0.142 | -0.140 | ❌ | não explica |
| VPD | Nordeste | F5 | 2 | -0.17 | -0.087 | +0.024 | ❌ | -0.102 | -0.104 | ❌ | não explica |
| VPD | Nordeste | F6 | 3 | +0.08 | -0.240 | +0.078 | ❌ | -0.246 | -0.257 | ❌ | não explica |
| VPD | Norte | F2 | 3 | -0.01 | -0.030 | +0.078 | ✅ | -0.020 | -0.141 | ❌ | inconclusivo |
| VPD | Norte | F4 | 3 | -0.34 | -0.118 | +0.109 | ❌ | +0.025 | -0.135 | ❌ | não explica |
| VPD | Norte | F5 | 2 | -0.24 | -0.102 | +0.052 | ❌ | -0.048 | -0.161 | ❌ | não explica |
| VPD | Norte | F6 | 0 | -0.13 | -0.140 | +0.074 | ❌ | -0.083 | -0.263 | ❌ | não explica |
| VPD | Sudeste | F2 | 3 | -0.12 | -0.014 | +0.057 | ✅ | -0.072 | -0.067 | ❌ | inconclusivo |
| VPD | Sudeste | F4 | 3 | +0.05 | -0.179 | +0.049 | ❌ | -0.110 | -0.271 | ❌ | não explica |
| VPD | Sudeste | F5 | 2 | -0.13 | -0.069 | +0.019 | ❌ | -0.078 | -0.078 | ❌ | não explica |
| VPD | Sudeste | F6 | 0 | -0.10 | -0.297 | +0.043 | ❌ | -0.294 | -0.392 | ❌ | não explica |
| VPD | Sul | F2 | 0 | -0.18 | -0.009 | +0.027 | ✅ | -0.021 | -0.005 | ✅ | explica |
| VPD | Sul | F4 | 3 | +0.27 | -0.087 | +0.057 | ❌ | -0.111 | -0.132 | ❌ | não explica |
| VPD | Sul | F5 | 3 | +0.16 | -0.060 | +0.023 | ❌ | -0.057 | -0.090 | ❌ | não explica |
| VPD | Sul | F6 | 1 | -0.12 | -0.137 | +0.035 | ❌ | -0.144 | -0.069 | ❌ | não explica |

##### Síntese por variável × região (A1 persistente × A2)

| Variável | Região | A1: anos confirmados 2020–24 (sinal) | A1 persistente | A2 | Leitura parcial (sem A3) |
|---|---|---|---|---|---|
| Umidade relativa | Brasil | 2 (+) | não | não explica | sem degrau persistente |
| Umidade relativa | Centro-Oeste | 1 (+) | não | não explica | sem degrau persistente |
| Umidade relativa | Nordeste | 4 (+) | sim | não explica | **degrau dos dados** |
| Umidade relativa | Norte | 2 (+) | não | inconclusivo | sem degrau persistente |
| Umidade relativa | Sudeste | 4 (+) | sim | não explica | **degrau dos dados** |
| Umidade relativa | Sul | 0 | não | não explica | sem degrau persistente |
| ETo | Brasil | 5 (−) | sim | não explica | **degrau dos dados** |
| ETo | Centro-Oeste | 1 (−) | não | não explica | sem degrau persistente |
| ETo | Nordeste | 1 (−) | não | não explica | sem degrau persistente |
| ETo | Norte | 1 (−) | não | inconclusivo | sem degrau persistente |
| ETo | Sudeste | 0 | não | inconclusivo | sem degrau persistente |
| ETo | Sul | 0 | não | inconclusivo | sem degrau persistente |
| Chuva | Brasil | 5 (+) | sim | não explica | degrau dos dados (falta o A3 na chuva) |
| Chuva | Centro-Oeste | 5 (+) | sim | não explica | degrau dos dados (falta o A3 na chuva) |
| Chuva | Nordeste | 5 (+) | sim | não explica | degrau dos dados (falta o A3 na chuva) |
| Chuva | Norte | 5 (+) | sim | não explica | degrau dos dados (falta o A3 na chuva) |
| Chuva | Sudeste | 1 (+) | não | não explica | sem degrau persistente |
| Chuva | Sul | 5 (+) | sim | inconclusivo | inconclusivo |
| Radiação | Brasil | 5 (−) | sim | inconclusivo | inconclusivo |
| Radiação | Centro-Oeste | 1 (−) | não | inconclusivo | sem degrau persistente |
| Radiação | Nordeste | 4 (−) | sim | não explica | **degrau dos dados** |
| Radiação | Norte | 5 (−) | sim | inconclusivo | inconclusivo |
| Radiação | Sudeste | 1 (−) | não | explica | clima |
| Radiação | Sul | 1 (−) | não | explica | clima |
| Tmax | Brasil | 2 (−) | não | não explica | sem degrau persistente |
| Tmax | Centro-Oeste | 3 (−) | sim | não explica | **degrau dos dados** |
| Tmax | Nordeste | 1 (−) | não | inconclusivo | sem degrau persistente |
| Tmax | Norte | 2 (−) | não | inconclusivo | sem degrau persistente |
| Tmax | Sudeste | 3 (−) | sim | não explica | **degrau dos dados** |
| Tmax | Sul | 0 | não | inconclusivo | sem degrau persistente |
| Tmin | Brasil | 0 | não | explica | clima |
| Tmin | Centro-Oeste | 0 | não | inconclusivo | sem degrau persistente |
| Tmin | Nordeste | 0 | não | explica | clima |
| Tmin | Norte | 2 (−) | não | inconclusivo | sem degrau persistente |
| Tmin | Sudeste | 0 | não | inconclusivo | sem degrau persistente |
| Tmin | Sul | 0 | não | explica | clima |
| Vento | Brasil | 0 | não | inconclusivo | sem degrau persistente |
| Vento | Centro-Oeste | 0 | não | explica | clima |
| Vento | Nordeste | 0 | não | não explica | sem degrau persistente |
| Vento | Norte | 2 (−) | não | inconclusivo | sem degrau persistente |
| Vento | Sudeste | 0 | não | explica | clima |
| Vento | Sul | 0 | não | inconclusivo | sem degrau persistente |
| VPD | Brasil | 5 (−) | sim | não explica | **degrau dos dados** |
| VPD | Centro-Oeste | 4 (−) | sim | inconclusivo | inconclusivo |
| VPD | Nordeste | 3 (−) | sim | não explica | **degrau dos dados** |
| VPD | Norte | 5 (−) | sim | não explica | **degrau dos dados** |
| VPD | Sudeste | 3 (−) | sim | não explica | **degrau dos dados** |
| VPD | Sul | 5 (−) | sim | inconclusivo | inconclusivo |

##### A6. Os outros saltos da lista (anos confirmados por década)

| Variável | Região | 1961–70 | 2001–10 |
|---|---|---|---|
| Umidade relativa | Nordeste | 3 de 10 | 0 de 10 |
| ETo | Norte | 0 de 10 | 0 de 10 |
| Tmin | Brasil | 10 de 10 | 0 de 10 |
| VPD | Brasil | 9 de 10 | 0 de 10 |
| Radiação | Brasil | 1 de 10 | 0 de 10 |
| Vento | Brasil | 0 de 10 | 0 de 10 |
| VPD | Norte | 9 de 10 | 0 de 10 |
| Radiação | Norte | 0 de 10 | 0 de 10 |

Nota: 2001–2010 fica dentro da base 2001–2015; um degrau nessa década tende a ser subestimado (limitação registrada; a sensibilidade com base 1991–2019 abaixo mostra o efeito).

##### 5.3 Sensibilidade (relatada; não muda a regra)

| Variante | Chuva: regiões com degrau persistente | Todas as variáveis: séries persistentes |
|---|---|---|
| regra | Brasil, Centro-Oeste, Nordeste, Norte, Sul | 19 |
| base 1991–2019 | Brasil, Centro-Oeste, Nordeste, Norte, Sul | 18 |
| tolerância × 0,5 | Brasil, Centro-Oeste, Nordeste, Norte, Sul | 23 |
| tolerância × 2 | Brasil, Centro-Oeste, Nordeste | 9 |
| A2 sem os meses de |RONI| > 2 | chuva "não explica" em: Brasil, Centro-Oeste, Nordeste, Sudeste | - |

### Auditoria profunda A3 (GRACE e SMAP)

Arquivo: `pesquisa/resultados_agua/RESULTADOS_A3.md`

#### A3. Testemunhas físicas da água (GRACE e SMAP)

Protocolo `pesquisa/PROTOCOLO_AUDITORIA_PROFUNDA.md`, A3. Erro = RMSE da previsão da testemunha pela chuva de cada base (regressão linear; no período de treino, deixar-um-de-fora; no teste, fora da amostra). REF = mediana, ano a ano (ou mês a mês), das anomalias das referências F1, F2 e F3. A testemunha fica **com as referências** se o erro com o SAB crescer > 25% do treino ao teste e o da REF ≤ 10%; **com o SAB** no caso inverso; senão neutra.

- GRACE: `NASA/GRACE/MASS_GRIDS_V04/MASCON_CRI`, 238 imagens, de 2002-04 a 2024-09
- SMAP: `NASA/SMAP/SPL3SMP_E/006` (soil_moisture_am), de 2015-03-31 a 2026-11-24
- acesso em 26/11/2026

##### GRACE: variação anual do armazenamento × chuva do ano hidrológico

| Região | erro SAB treino → teste | erro REF treino → teste | testemunha |
|---|---|---|---|
| Norte | 9.3 → 8.9 cm | 9.5 → 5.0 cm | neutra |
| Nordeste | 8.6 → 6.0 cm | 9.5 → 2.0 cm | neutra |
| Centro-Oeste | 5.4 → 7.0 cm | 5.4 → 11.0 cm | neutra |
| Sudeste | 8.1 → 8.1 cm | 8.2 → 9.7 cm | neutra |
| Sul | 8.8 → 10.1 cm | 8.4 → 11.6 cm | neutra |
| Brasil | 5.9 → 4.4 cm | 6.1 → 4.3 cm | neutra |

##### SMAP: anomalia mensal da umidade do solo 0–5 cm × chuva do mês e do anterior

| Região | erro SAB treino → teste | erro REF treino → teste | testemunha |
|---|---|---|---|
| Norte | 0.0138 → 0.0252 | 0.0140 → 0.0241 | neutra |
| Nordeste | 0.0140 → 0.0150 | 0.0143 → 0.0198 | com o SAB |
| Centro-Oeste | 0.0150 → 0.0266 | 0.0151 → 0.0264 | neutra |
| Sudeste | 0.0142 → 0.0196 | 0.0142 → 0.0210 | neutra |
| Sul | 0.0204 → 0.0220 | 0.0203 → 0.0222 | neutra |
| Brasil | 0.0093 → 0.0122 | 0.0097 → 0.0111 | neutra |

### Auditoria profunda A7 (cadeia: 2026 e previsão)

Arquivo: `pesquisa/resultados_auditoria/RESULTADOS_A7.md`

#### A7. A cadeia (2026 e a previsão) herdou o degrau de 2020–2025?

Protocolo `pesquisa/PROTOCOLO_AUDITORIA_PROFUNDA.md`, A7. Regra: mudança > tolerância do A1 em ≥ 2 regiões = a cadeia herdou o degrau.

##### Quais anos entram em cada calibração

| Calibração | Asset / objeto | Anos | Onde está no código |
|---|---|---|---|
| Fator de clima dos dias ERA5 (2026 em diante, V1.7/V1.8) | `SICSB_1986_2025` | 1986–2025 (6 de 40 anos no trecho) | sab-motor 05a_motor_sab_v1_8_SIMULACAO.py, ASSET_CLIMATOLOGIA (l. 179) |
| UR por quantis (EQM) dos dias ERA5 | `SICSB_EQM_1986_2025` | 1986–2025 (6 de 40) | 05a v1_8, ASSET_EQM (l. 183) |
| Razões da chuva da V1.8 (C3) | `RAZAO_CHUVA_C3` | 2021–2025 (todos no trecho) | 05a v1_8, cabeçalho (l. 12–14) |
| Previsão GFS 1–15 dias (matriz V2.1) | `SICSB_MATRIZ_GFS_V2` | rodadas de 23/03/2021 a 31/12/2025 (todos no trecho) | entrega/base_07/03_matriz_gfs_v2_1.py, INICIO_RODADAS/FIM_DIAS (l. 97–98) |
| Umidade do solo (fator SMAP/ERA5) | `SICSB_SOLO_2015_2025` | 2015–2025 (não usa o BR-DWGD: fora do degrau) | 05a v1_8, ASSET_SOLO (l. 181) |
| Normais 1991–2020 (painel) | `07a_normais_CONFERIR_1991_2020.py` | 1991–2020 (1 de 30) | entrega/base_07/07a |

##### Fator de clima (SICSB_1986_2025) refeito sem 2020–2025

Mudança média do fator nos 12 meses (maior mês entre parênteses); + = o fator sem 2020–2025 seria maior.

| Variável | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | regiões acima da tolerância |
|---|---|---|---|---|---|---|
| Umidade relativa | -0.25 (-0.60) | -0.38 (-0.50) | -0.21 (-0.62) | -0.30 (-0.47) | -0.34 (-0.43) | 0  |
| Chuva | -2.2% (-5.4%) | -2.1% (-3.4%) | -2.4% (-4.6%) | -1.4% (-2.9%) | -1.3% (-2.7%) | 0  |
| Radiação | +0.8% (+1.6%) | +0.5% (+0.7%) | +0.5% (+0.8%) | +0.2% (+0.6%) | +0.4% (+0.9%) | 0  |
| Tmax | +0.07 (+0.12) | -0.02 (-0.04) | +0.04 (+0.10) | +0.03 (+0.06) | +0.02 (+0.05) | 0  |
| Tmin | -0.01 (-0.03) | -0.01 (-0.03) | -0.02 (-0.07) | -0.01 (-0.03) | +0.00 (-0.03) | 0  |
| Vento | +2.2% (+3.3%) | +2.3% (+2.8%) | +0.2% (+1.8%) | +0.1% (+0.8%) | -0.7% (-1.4%) | 0  |
| VPD | +0.011 (+0.029) | +0.012 (+0.018) | +0.008 (+0.029) | +0.010 (+0.014) | +0.010 (+0.014) | 0  |

##### Matriz do GFS e razões da V1.8 (feitas só com 2021–2025)

Não há como refazê-las sem esses anos (o GFS v16 começa em 2021). A herança é o degrau do A1 em 2021–2025: mediana das famílias, média dos anos, **só onde o A1 confirmou degrau persistente** (célula com "·" = sem degrau confirmado no A1: o valor de uma família só é relato e não conta para a regra).

| Variável | Norte | Nordeste | Centro-Oeste | Sudeste | Sul | regiões acima da tolerância |
|---|---|---|---|---|---|---|
| Chuva | **+14.5%** | **+16.9%** | **+12.8%** | · +6.1% | **+9.4%** | 4 → herdou |
| Tmax | · -0.80 | · -0.18 | **-0.76** | **-0.70** | · -0.29 | 2 → herdou |
| Tmin | · -0.18 | · +0.02 | · +0.08 | · -0.07 | · +0.09 | 0  |
| Radiação | **-6.4%** | **-3.8%** | · -2.5% | · -1.1% | · -1.6% | 2 → herdou |
| Umidade relativa | · +3.26 | **+3.42** | · +5.24 | **+4.88** | · +2.48 | 2 → herdou |
| Vento | · -8.4% | · -14.3% | · -8.2% | · -1.4% | · -1.6% | 0  |
| ETo | · -8.6% | · -5.7% | · -10.4% | · -10.6% | · -5.5% | 0  |
| VPD | **-0.150** | **-0.137** | **-0.209** | **-0.193** | **-0.091** | 5 → herdou |

### NASA POWER (fonte)

Arquivo: `pesquisa/resultados_power/FONTE.md`

#### NASA POWER: de onde vieram os números

- API mensal regional, https://power.larc.nasa.gov/api/temporal/monthly/regional, comunidade AG, 1981–2025; acesso em 26/11/2026; versões da API: ['v2.10.1'].
- Média regional ponderada pelo número de pixels entregues do SAB em cada célula (pesos_celulas.csv; a radiação, na grade nativa de 1°: pesos_celulas_1grau.csv).
- Mês com menos de 90% do peso com dado fica de fora.

### Previsão estendida (pesquisa)

Arquivo: `pesquisa/resultados/RESULTADOS.md`

#### Resultados: previsão estendida de chuva e temperatura

Protocolo: `pesquisa/PROTOCOLO.md`. 989 pontos classe A. Treino 1982-2010; teste 2011 em diante. MSESS > 0 = melhor que a média histórica; acerto de tercil: 33% = acaso.

##### 1. Quantas células têm previsão aprovada (5 regiões x 4 estações = 20 por linha)

| Variável | Alvo | Aprovadas | Métodos escolhidos nas aprovadas |
|---|---|---|---|
| Chuva (mm) | M2 (dias ~31-60) | 3 de 20 | ENS_raiz (3) |
| Chuva (mm) | M3 (dias ~61-90) | 2 de 20 | ENS_raiz (2) |
| Chuva (mm) | Q1 (dias ~16-31) | 1 de 20 | ENS (1) |
| Tmin (°C) | M2 (dias ~31-60) | 11 de 20 | R2 (4), ENS (4), C1 (1), P1 (1), E2t (1) |
| Tmin (°C) | M3 (dias ~61-90) | 12 de 20 | ENS (7), R2 (2), R2t (1), E1t (1), C1 (1) |
| Tmin (°C) | Q1 (dias ~16-31) | 13 de 20 | R2 (5), ENS (5), P1 (1), R1t (1), E2t (1) |
| Tmax (°C) | M2 (dias ~31-60) | 7 de 20 | ENSt (2), R2t (2), ENS (2), E2t (1) |
| Tmax (°C) | M3 (dias ~61-90) | 6 de 20 | R1t (2), R2t (2), E2t (1), ENSt (1) |
| Tmax (°C) | Q1 (dias ~16-31) | 10 de 20 | ENSt (5), R2t (2), ENS (2), C1 (1) |

##### 2. Paraná: método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Chuva (mm) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 30% | +0.00 | sem sinal: média histórica |
| Chuva (mm) | M2 | JJA | R2_raiz | -0.14 (-0.36 a +0.01) | 32% | -0.09 | sem sinal: média histórica |
| Chuva (mm) | M2 | MAM | E2_raiz | +0.01 (-0.12 a +0.17) | 35% | -0.00 | sem sinal: média histórica |
| Chuva (mm) | M2 | SON | E2_raiz | +0.04 (-0.06 a +0.12) | 35% | +0.03 | sem sinal: média histórica |
| Chuva (mm) | M3 | DJF | R2_raiz | -0.14 (-0.29 a +0.03) | 32% | -0.09 | sem sinal: média histórica |
| Chuva (mm) | M3 | JJA | R1_raiz | +0.00 (-0.06 a +0.06) | 33% | -0.02 | sem sinal: média histórica |
| Chuva (mm) | M3 | MAM | E2_raiz | +0.00 (-0.07 a +0.11) | 34% | -0.01 | sem sinal: média histórica |
| Chuva (mm) | M3 | SON | E2_raiz | +0.04 (-0.06 a +0.12) | 36% | +0.01 | sem sinal: média histórica |
| Chuva (mm) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 28% | +0.00 | sem sinal: média histórica |
| Chuva (mm) | Q1 | JJA | R1_raiz | -0.01 (-0.04 a +0.02) | 36% | -0.04 | sem sinal: média histórica |
| Chuva (mm) | Q1 | MAM | E2_raiz | +0.03 (-0.06 a +0.14) | 36% | +0.01 | sem sinal: média histórica |
| Chuva (mm) | Q1 | SON | R2_raiz | -0.01 (-0.14 a +0.08) | 38% | -0.04 | sem sinal: média histórica |
| Tmin (°C) | M2 | DJF | E2t | -0.06 (-0.35 a +0.15) | 43% | -0.01 | sem sinal: média histórica |
| Tmin (°C) | M2 | JJA | C1 | +0.18 (+0.09 a +0.24) | 41% | +0.14 | C1 |
| Tmin (°C) | M2 | MAM | E1t | +0.16 (-0.03 a +0.28) | 45% | +0.14 | sem sinal: média histórica |
| Tmin (°C) | M2 | SON | E2t | +0.25 (+0.05 a +0.42) | 51% | +0.20 | E2t |
| Tmin (°C) | M3 | DJF | E1t | -0.04 (-0.47 a +0.22) | 45% | -0.01 | sem sinal: média histórica |
| Tmin (°C) | M3 | JJA | E1t | +0.23 (+0.11 a +0.29) | 46% | +0.18 | E1t |
| Tmin (°C) | M3 | MAM | C1 | +0.17 (+0.06 a +0.25) | 43% | +0.16 | C1 |
| Tmin (°C) | M3 | SON | E2t | +0.12 (-0.05 a +0.29) | 48% | +0.12 | sem sinal: média histórica |
| Tmin (°C) | Q1 | DJF | ENSt | +0.04 (-0.12 a +0.18) | 44% | +0.04 | sem sinal: média histórica |
| Tmin (°C) | Q1 | JJA | R1t | +0.17 (+0.08 a +0.24) | 36% | +0.10 | R1t |
| Tmin (°C) | Q1 | MAM | E1t | +0.01 (-0.19 a +0.16) | 40% | -0.01 | sem sinal: média histórica |
| Tmin (°C) | Q1 | SON | E2t | +0.19 (+0.10 a +0.27) | 44% | +0.17 | E2t |
| Tmax (°C) | M2 | DJF | C1 | +0.15 (-0.10 a +0.36) | 51% | +0.08 | sem sinal: média histórica |
| Tmax (°C) | M2 | JJA | ENSt | +0.26 (+0.04 a +0.38) | 51% | +0.21 | sem sinal: média histórica |
| Tmax (°C) | M2 | MAM | C1 | -0.00 (-0.46 a +0.29) | 45% | +0.00 | sem sinal: média histórica |
| Tmax (°C) | M2 | SON | ENSt | +0.03 (-0.35 a +0.24) | 44% | -0.05 | sem sinal: média histórica |
| Tmax (°C) | M3 | DJF | C1 | +0.07 (-0.44 a +0.34) | 48% | +0.02 | sem sinal: média histórica |
| Tmax (°C) | M3 | JJA | ENSt | +0.22 (-0.08 a +0.36) | 47% | +0.14 | sem sinal: média histórica |
| Tmax (°C) | M3 | MAM | P1t | -0.06 (-0.51 a +0.29) | 46% | +0.01 | sem sinal: média histórica |
| Tmax (°C) | M3 | SON | C1 | +0.03 (-0.40 a +0.30) | 47% | -0.01 | sem sinal: média histórica |
| Tmax (°C) | Q1 | DJF | R1t | +0.13 (-0.03 a +0.29) | 47% | +0.07 | sem sinal: média histórica |
| Tmax (°C) | Q1 | JJA | C1 | +0.14 (+0.02 a +0.23) | 42% | +0.08 | C1 |
| Tmax (°C) | Q1 | MAM | E1t | -0.12 (-0.47 a +0.11) | 38% | -0.07 | sem sinal: média histórica |
| Tmax (°C) | Q1 | SON | R2t | +0.13 (-0.09 a +0.28) | 43% | +0.04 | sem sinal: média histórica |

##### 3. Cascavel (pixel): método escolhido (pelo treino) e escore no teste

| Variável | Alvo | Estação | Método | MSESS (IC 95%) | Acerto tercil | RPSS | Produto |
|---|---|---|---|---|---|---|---|
| Chuva (mm) | M2 | DJF | E1 | -0.22 (-0.41 a +0.01) | 42% | -0.10 | sem sinal: média histórica |
| Chuva (mm) | M2 | JJA | R2_raiz | -0.34 (-0.87 a +0.03) | 31% | -0.12 | sem sinal: média histórica |
| Chuva (mm) | M2 | MAM | ENS | -0.05 (-0.17 a +0.14) | 38% | -0.03 | sem sinal: média histórica |
| Chuva (mm) | M2 | SON | E2_raiz | +0.04 (-0.08 a +0.13) | 44% | +0.04 | sem sinal: média histórica |
| Chuva (mm) | M3 | DJF | E1 | -0.11 (-0.30 a +0.07) | 38% | -0.07 | sem sinal: média histórica |
| Chuva (mm) | M3 | JJA | R2_raiz | -0.24 (-0.70 a -0.00) | 32% | -0.19 | sem sinal: média histórica |
| Chuva (mm) | M3 | MAM | R1 | -0.04 (-0.11 a +0.11) | 32% | -0.01 | sem sinal: média histórica |
| Chuva (mm) | M3 | SON | E2_raiz | +0.03 (-0.11 a +0.14) | 45% | +0.03 | sem sinal: média histórica |
| Chuva (mm) | Q1 | DJF | P1_raiz | -0.29 (-0.53 a -0.09) | 30% | -0.11 | sem sinal: média histórica |
| Chuva (mm) | Q1 | JJA | C0 | +0.00 (+0.00 a +0.00) | 41% | -0.03 | sem sinal: média histórica |
| Chuva (mm) | Q1 | MAM | R1_raiz | -0.02 (-0.11 a +0.06) | 47% | -0.03 | sem sinal: média histórica |
| Chuva (mm) | Q1 | SON | ENS_raiz | +0.07 (-0.03 a +0.13) | 40% | -0.04 | sem sinal: média histórica |
| Tmin (°C) | M2 | DJF | C0 | +0.00 (+0.00 a +0.00) | 30% | -0.02 | sem sinal: média histórica |
| Tmin (°C) | M2 | JJA | C0 | +0.00 (+0.00 a +0.00) | 27% | -0.02 | sem sinal: média histórica |
| Tmin (°C) | M2 | MAM | E1 | -0.03 (-0.20 a +0.09) | 31% | -0.00 | sem sinal: média histórica |
| Tmin (°C) | M2 | SON | E2 | +0.12 (-0.10 a +0.30) | 30% | +0.08 | sem sinal: média histórica |
| Tmin (°C) | M3 | DJF | E1 | -0.10 (-0.34 a +0.05) | 34% | -0.04 | sem sinal: média histórica |
| Tmin (°C) | M3 | JJA | E1 | +0.06 (-0.01 a +0.12) | 22% | +0.03 | sem sinal: média histórica |
| Tmin (°C) | M3 | MAM | C0 | +0.00 (+0.00 a +0.00) | 28% | +0.05 | sem sinal: média histórica |
| Tmin (°C) | M3 | SON | E2 | +0.09 (-0.05 a +0.21) | 28% | +0.04 | sem sinal: média histórica |
| Tmin (°C) | Q1 | DJF | C0 | +0.00 (+0.00 a +0.00) | 25% | -0.00 | sem sinal: média histórica |
| Tmin (°C) | Q1 | JJA | C0 | +0.00 (+0.00 a +0.00) | 18% | -0.04 | sem sinal: média histórica |
| Tmin (°C) | Q1 | MAM | E1 | -0.11 (-0.29 a -0.00) | 37% | -0.10 | sem sinal: média histórica |
| Tmin (°C) | Q1 | SON | E1 | -0.01 (-0.17 a +0.15) | 39% | +0.04 | sem sinal: média histórica |
| Tmax (°C) | M2 | DJF | C1 | +0.08 (-0.17 a +0.32) | 50% | +0.13 | sem sinal: média histórica |
| Tmax (°C) | M2 | JJA | R2t | +0.05 (-0.32 a +0.34) | 33% | +0.01 | sem sinal: média histórica |
| Tmax (°C) | M2 | MAM | E1t | -0.10 (-0.40 a +0.11) | 37% | -0.06 | sem sinal: média histórica |
| Tmax (°C) | M2 | SON | ENSt | -0.09 (-0.48 a +0.10) | 36% | -0.19 | sem sinal: média histórica |
| Tmax (°C) | M3 | DJF | E1t | -0.21 (-0.73 a +0.16) | 41% | -0.14 | sem sinal: média histórica |
| Tmax (°C) | M3 | JJA | ENSt | +0.17 (-0.15 a +0.32) | 43% | +0.07 | sem sinal: média histórica |
| Tmax (°C) | M3 | MAM | C1 | -0.03 (-0.29 a +0.20) | 49% | +0.01 | sem sinal: média histórica |
| Tmax (°C) | M3 | SON | C1 | -0.09 (-0.56 a +0.22) | 44% | -0.07 | sem sinal: média histórica |
| Tmax (°C) | Q1 | DJF | C1 | +0.11 (-0.07 a +0.28) | 44% | +0.01 | sem sinal: média histórica |
| Tmax (°C) | Q1 | JJA | C1 | +0.07 (-0.08 a +0.18) | 43% | +0.05 | sem sinal: média histórica |
| Tmax (°C) | Q1 | MAM | E1t | -0.21 (-0.51 a -0.02) | 37% | -0.18 | sem sinal: média histórica |
| Tmax (°C) | Q1 | SON | R2t | +0.09 (-0.15 a +0.26) | 43% | +0.00 | sem sinal: média histórica |

##### 4. Média de cada método no Brasil (sem escolha; MSESS médio das 20 células, teste)

| Variável | Alvo | C0 | C1 | C1_raiz | E1 | E1_raiz | E1t | E1t_raiz | E2 | E2_raiz | E2t | E2t_raiz | ENS | ENS_raiz | ENSt | ENSt_raiz | P1 | P1_raiz | P1t | P1t_raiz | R1 | R1_raiz | R1t | R1t_raiz | R2 | R2_raiz | R2t | R2t_raiz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chuva (mm) | Q1 | +0.00 | -0.03 | -0.01 | -0.04 | -0.04 | -0.07 | -0.05 | -0.02 | -0.02 | -0.05 | -0.03 | +0.01 | -0.14 | -0.02 | -0.08 | -0.07 | -1.35 | -0.11 | -1.34 | +0.01 | +0.01 | -0.03 | -0.01 | +0.00 | -0.03 | -0.04 | -0.04 |
| Chuva (mm) | M2 | +0.00 | -0.05 | -0.02 | -0.05 | -0.04 | -0.10 | -0.07 | -0.02 | -0.02 | -0.08 | -0.05 | +0.02 | -0.20 | -0.04 | -0.12 | -0.09 | -1.59 | -0.14 | -1.57 | +0.02 | +0.01 | -0.04 | -0.02 | -0.00 | -0.06 | -0.07 | -0.08 |
| Chuva (mm) | M3 | +0.00 | -0.06 | -0.03 | -0.05 | -0.05 | -0.11 | -0.08 | -0.02 | -0.02 | -0.08 | -0.05 | +0.00 | -0.03 | -0.05 | -0.04 | -0.11 | -0.38 | -0.16 | -0.40 | +0.00 | +0.00 | -0.06 | -0.03 | -0.03 | -0.02 | -0.09 | -0.06 |
| Tmax (°C) | Q1 | +0.00 | +0.08 | +nan | -0.03 | +nan | +0.08 | +nan | -0.01 | +nan | +0.11 | +nan | +0.22 | +nan | +0.15 | +nan | +0.19 | +nan | +0.09 | +nan | +0.21 | +nan | +0.12 | +nan | +0.27 | +nan | +0.13 | +nan |
| Tmax (°C) | M2 | +0.00 | +0.09 | +nan | -0.02 | +nan | +0.12 | +nan | -0.01 | +nan | +0.13 | +nan | +0.22 | +nan | +0.15 | +nan | +0.18 | +nan | +0.09 | +nan | +0.24 | +nan | +0.14 | +nan | +0.28 | +nan | +0.12 | +nan |
| Tmax (°C) | M3 | +0.00 | +0.09 | +nan | -0.01 | +nan | +0.12 | +nan | -0.01 | +nan | +0.14 | +nan | +0.18 | +nan | +0.14 | +nan | +0.11 | +nan | +0.07 | +nan | +0.20 | +nan | +0.13 | +nan | +0.23 | +nan | +0.11 | +nan |
| Tmin (°C) | Q1 | +0.00 | +0.11 | +nan | -0.03 | +nan | +0.13 | +nan | -0.00 | +nan | +0.16 | +nan | +0.31 | +nan | +0.19 | +nan | +0.31 | +nan | +0.13 | +nan | +0.24 | +nan | +0.17 | +nan | +0.37 | +nan | +0.18 | +nan |
| Tmin (°C) | M2 | +0.00 | +0.13 | +nan | -0.02 | +nan | +0.16 | +nan | +0.00 | +nan | +0.18 | +nan | +0.33 | +nan | +0.21 | +nan | +0.32 | +nan | +0.15 | +nan | +0.26 | +nan | +0.20 | +nan | +0.39 | +nan | +0.19 | +nan |
| Tmin (°C) | M3 | +0.00 | +0.13 | +nan | -0.02 | +nan | +0.16 | +nan | +0.00 | +nan | +0.18 | +nan | +0.28 | +nan | +0.19 | +nan | +0.26 | +nan | +0.13 | +nan | +0.22 | +nan | +0.18 | +nan | +0.34 | +nan | +0.17 | +nan |

##### Parâmetros escolhidos no treino

- R1 mm: lambda 100.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 1000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 1000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 1000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 1000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 raiz: lambda 100.0
- R2 raiz: lambda 1000.0
- R1t raiz: lambda 100.0
- R2t raiz: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 30.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0
- R1 mm: lambda 100.0
- R2 mm: lambda 1000.0
- R1t mm: lambda 100.0
- R2t mm: lambda 1000.0

### Acerto da previsão GFS

Arquivo: `rotinas/resultados/previsao/ACERTO.md`

#### Acerto da previsão GFS do SAB

Erro médio absoluto (MAE) da previsão gravada pelo motor contra o ERA5 calibrado que depois substitui o dia, nos 706 pontos da grade de 1 grau, por prazo (dias entre a fotografia da previsão e o dia previsto). "Ganho" = quanto a previsão erra menos que a persistência (repetir o último dia ERA5): +30% = erra 30% menos; negativo = pior que repetir o último dia. Viés = previsão − ERA5.

Dias previstos conferidos: 0 (de 0 fotografia(s), nan a nan).

##### Brasil: MAE (ganho sobre a persistência)

| Variável |  |
|---|
| Chuva (mm) |  |
| Tmax (°C) |  |
| Tmin (°C) |  |
| UR (%) |  |
| Vento (m/s) |  |
| Radiação (MJ/m²) |  |
| ETo (mm) |  |

##### Brasil: viés (previsão − ERA5)

| Variável |  |
|---|
| Chuva (mm) |  |
| Tmax (°C) |  |
| Tmin (°C) |  |
| UR (%) |  |
| Vento (m/s) |  |
| Radiação (MJ/m²) |  |
| ETo (mm) |  |

##### Por região, prazos de 1 a 5 dias: MAE (ganho sobre a persistência)

| Região | Chuva (mm) | Tmax (°C) | Tmin (°C) | UR (%) | Vento (m/s) | Radiação (MJ/m²) | ETo (mm) |
|---|---|---|---|---|---|---|---|

## C. Todas as mudanças do repositório `sab-pedidos` (da mais nova para a mais antiga)

As do `sab-motor` ficam no GitHub dele (Commits); as anteriores ao GitHub, nos changelogs da entrega.

| Quando | Mudança |
|---|---|
| 29/11/2026 22:46 | Registro e LEIA_PRIMEIRO: resumo de 29/11 ~20h para continuar numa conversa nova (verdade de chão concluída, V1.8 revista à espera do 'pode gravar', vigia 1x por dia) |
| 29/11/2026 22:15 | Registro: D6C (estações convencionais) confirma as automáticas e a V1.8 revista |
| 29/11/2026 22:15 | Conferência: decisiva_d6c (ok)  |
| 29/11/2026 22:14 | Conferência: começou decisiva_d6c  |
| 29/11/2026 22:13 | D6, emenda 3: estações convencionais do INMET (BDMEP, 626 estações, 1961–2026) como segunda rede; valores mensais e tarefa decisiva_d6c na fila |
| 29/11/2026 21:10 | D7: V1.9 (fatores mensais pelos pluviômetros) reprovada na validação cruzada; fica a V1.8 revista |
| 29/11/2026 21:09 | D7 congelado: protocolo da V1.9 (chuva de 2026 corrigida mês a mês pelos pluviômetros), antes de rodar |
| 29/11/2026 21:08 | Dicionário: avisos da verdade de chão (chuva do histórico confirmada pelos pluviômetros; referências 7–11% abaixo desde 2020; desvios de 2026 da V1.7); registro do D6-H (histórico sem degrau em nenhuma variável) |
| 29/11/2026 21:06 | Conferência: decisiva_d6h (ok)  |
| 29/11/2026 21:05 | Conferência: começou decisiva_d6h  |
| 29/11/2026 21:05 | Conferência: decisiva_d6h (pendente)  |
| 29/11/2026 20:56 | D6-H, etapa 2: NASA POWER mensal no ponto das 599 estações (2010–2024, completo) |
| 29/11/2026 20:52 | Registro: 1ª entrega do BDMEP (só automáticas); falta pedir as convencionais |
| 29/11/2026 20:52 | Registro: simulação da V1.8 revista (prévia passou nos dias ERA5; único aviso é o salto da Tmax na emenda GFS, já presente na V1.7) |
| 29/11/2026 20:52 | Conferência: começou decisiva_d6h  |
| 29/11/2026 20:51 | D6-H: a análise espera a POWER completa (baixada fora da fila); a grade pode começar antes |
| 29/11/2026 20:51 | D6-H: emenda 2 (estação estável = ≥ 6 anos válidos em 2010–19 e ≥ 3 em 2020–24, antes de comparar), script e tarefa na fila; D5: sensibilidade da rede da ANA corrigida (sigla SGB-CPRM) e relato da V1.8 revista (Brasil −0,1 p.p.) |
| 29/11/2026 20:41 | Registro: pedidos de dados em andamento (CEMADEN, Informa.BR protocolo 01217.009278/2026-17, prazo 21/12/2026; INMET convencionais pelo BDMEP) |
| 29/11/2026 20:14 | D6-H, etapa 1: valores mensais das estações automáticas do INMET 2010–2024 (ZIPs do responsável; SHA-256 em d6h/INMET_ZIPS.txt), com as regras do D6 |
| 29/11/2026 20:05 | Registro: pastas do Google Drive do responsável (entregas: atualizar só quando ele pedir; SAB_INMET 2010–2026); script do D6-H (dados do INMET 2010–2024) |
| 29/11/2026 19:55 | D6 pronto e validação cruzada (radiação N, vento NE, ETo N e NE aprovados); registro atualizado |
| 29/11/2026 19:54 | Conferência: decisiva_d6 (ok)  |
| 29/11/2026 19:53 | Conferência: começou decisiva_d6  |
| 29/11/2026 19:53 | Registro: D5 pronto (V1.8 aprovada no Brasil; piora no Norte e no Sudeste → fator 1 lá) |
| 29/11/2026 19:53 | D6: emenda 1 (radiação em branco no amanhecer/anoitecer = 0), script e valores mensais de 651 estações do INMET (2025–2026; ZIPs do responsável, SHA-256 em d6/INMET_ZIPS.txt); tarefa decisiva_d6 na fila |
| 29/11/2026 19:51 | Conferência: decisiva_d5 (ok)  |
| 29/11/2026 19:51 | Conferência: começou decisiva_d5  |
| 29/11/2026 19:50 | D5, etapas 1 e 2: inventário (13.437 pluviômetros da ANA em operação) e séries diárias 2025–2026 (2.262 postos com 2026; 1.983 com ≥ 3 meses pareados), baixados fora da fila |
| 29/11/2026 19:38 | Registro de 29/11: INMET (bloqueio e ZIPs do responsável), D5 e D6 congelados, CEMADEN, pacotes conferidos; seção nova no LEIA_PRIMEIRO da entrega |
| 29/11/2026 19:38 | Junta a main no validacoes-2 (resultados da fila e da previsão até 29/11); painéis gerados ficam com a versão deste branch (são refeitos na próxima rodada) |
| 29/11/2026 19:37 | D6 congelado: protocolo das estações do INMET (2025–2026, todas as variáveis medidas), antes de qualquer comparação; D5 com número de conexões ajustável |
| 29/11/2026 19:00 | D5 congelado: protocolo e script (pluviômetros da ANA de 2026 x V1.7 e V1.8), antes de qualquer comparação |
| 29/11/2026 18:19 | D3 registrado (a rede não explica o salto) e plano reorganizado de 26–29/11 no registro |
| 29/11/2026 18:18 | Conferência: começou k26_rodada2  |
| 29/11/2026 18:16 | Conferência: decisiva_d3 (ok)  |
| 29/11/2026 18:15 | Conferência: começou decisiva_d3  |
| 29/11/2026 18:15 | Conferência: começou resolucao  |
| 29/11/2026 18:14 | Registro: vigia de 29/11 (motor OK; resolucao corrigida e disparada; D3 de novo) |
| 29/11/2026 18:14 | resolucao: mês que o Earth Engine não fecha (MODIS Terra 09/2003) é pulado e registrado em vez de parar a tarefa; resolucao e decisiva_d3 zeradas para rodar de novo |
| 29/11/2026 02:06 | Conferência: situação da fila  |
| 29/11/2026 00:34 | Rotina: acerto da previsão (2026-11-29) |
| 28/11/2026 20:56 | Conferência: começou k26_rodada2  |
| 28/11/2026 04:44 | Conferência: situação da fila  |
| 28/11/2026 01:57 | Rotina: acerto da previsão (2026-11-28) |
| 27/11/2026 21:58 | Conferência: começou k26_rodada2  |
| 27/11/2026 10:11 | Conferência: resolucao (falhou)  |
| 27/11/2026 09:47 | Conferência: começou resolucao  |
| 27/11/2026 09:47 | Conferência: resolucao (pendente)  |
| 27/11/2026 09:23 | Conferência: começou resolucao  |
| 27/11/2026 09:23 | Conferência: resolucao (pendente)  |
| 27/11/2026 06:27 | Conferência: começou resolucao  |
| 27/11/2026 06:26 | Conferência: resolucao (pendente)  |
| 27/11/2026 05:04 | Conferência: situação da fila  |
| 27/11/2026 02:09 | Rotina: acerto da previsão (2026-11-27) |
| 27/11/2026 01:11 | Conferência: começou resolucao  |
| 27/11/2026 01:10 | Conferência: resolucao (pendente)  |
| 26/11/2026 23:02 | Conferência: começou k26_rodada2  |
| 26/11/2026 23:02 | Conferência: k26_rodada1 (ok)  |
| 26/11/2026 23:01 | Análise decisiva: D1 = CLIMA (1.279 pluviômetros estáveis: o BR-DWGD acompanha os postos; todas as referências 7–11% abaixo desde 2020); decisão final: manter a chuva do BR-DWGD, V1.8 na direção certa |
| 26/11/2026 22:59 | Conferência: decisiva_d1 (ok)  |
| 26/11/2026 22:45 | Conferência: começou decisiva_d1  |
| 26/11/2026 22:45 | Conferência: decisiva_d1 (pendente)  |
| 26/11/2026 22:23 | Conferência: começou k26_rodada1  |
| 26/11/2026 22:02 | Conferência: começou decisiva_d1  |
| 26/11/2026 22:02 | Conferência: decisiva_d1 (pendente)  |
| 26/11/2026 21:37 | Análise decisiva: emenda 1 (antes de qualquer resultado do D1): com a ANA fora do ar, o D1 segue com os 1.248 postos estáveis já coletados e lista os estados que faltam |
| 26/11/2026 21:03 | Conferência: começou decisiva_d1  |
| 26/11/2026 21:03 | Conferência: decisiva_d1 (pendente)  |
| 26/11/2026 20:40 | Conferência: começou decisiva_d1  |
| 26/11/2026 20:40 | Conferência: decisiva_d1 (pendente)  |
| 26/11/2026 20:15 | Rotina: acerto da previsão (2026-11-26) |
| 26/11/2026 20:03 | Conferência: começou resolucao  |
| 26/11/2026 20:03 | Conferência: resolucao (pendente)  |
| 26/11/2026 18:43 | D1: posto sem resposta da ANA é pulado; 3 seguidos = serviço fora → guarda o andamento e retoma; andamento salvo a cada 20 postos |
| 26/11/2026 18:40 | Conferência: começou decisiva_d1  |
| 26/11/2026 18:40 | Conferência: decisiva_d1 (pendente)  |
| 26/11/2026 17:41 | Conferência: decisiva_d3 (falhou)  |
| 26/11/2026 17:41 | Conferência: começou decisiva_d3  |
| 26/11/2026 17:41 | Conferência: decisiva_d3 (pendente)  |
| 26/11/2026 17:41 | Conferência: começou decisiva_d3  |
| 26/11/2026 17:41 | Conferência: decisiva_d3 (pendente)  |
| 26/11/2026 17:41 | Conferência: começou decisiva_d3  |
| 26/11/2026 17:41 | Registro: análise decisiva (fase 4) em andamento |
| 26/11/2026 17:40 | Análise decisiva D3: código (controles da chuva da v_3.2.4 baixados da pasta pública do autor; rede estável x mudada; salto × CHIRPS e ERA5) na fila |
| 26/11/2026 17:40 | Conferência: começou decisiva_d1  |
| 26/11/2026 17:39 | Análise decisiva D1: código (inventário e séries da ANA, amostragem no Earth Engine, regra, sintético, conta em dobro) na fila; nenhum dado olhado |
| 26/11/2026 17:35 | Análise decisiva D2: F1, F2 e F5 coerentes entre si (±0,4% no Brasil); o CHIRPS subiu ~6% contra as outras desde 2020 (Brasil, Norte) e sai das conclusões nessas regiões |
| 26/11/2026 17:35 | Protocolo da análise decisiva (fase 4), congelado ANTES de qualquer dado: pluviômetros estáveis da ANA como verdade de chão (D1), referências entre si (D2), rede do BR-DWGD (D3), vazão (D4, relato) |
| 26/11/2026 16:16 | Fase 2, M5: 20 de 34 ajustes dos degraus confirmados passam (chuva 2021–25 em 5 regiões, Tmin 1961–70, VPD, radiação); leva 1: C3G passa; nada gravado, espera autorização |
| 26/11/2026 16:15 | Fase 2, M5: código do teste do ajuste (detalhes de implementação no cabeçalho), antes de rodar |
| 26/11/2026 16:15 | Auditoria profunda refeita com o ERA5-Land até 2025: a 4ª família (sem pluviômetro) confirma a chuva (+7,5 a +16%); degrau dos dados confirmado também em UR NE/SE, VPD Brasil/N/NE/SE, ETo Brasil, radiação NE, Tmax CO/SE; chuva segue inconclusiva pelo A3; fator de clima 1986–2025 quase não muda sem 2020–25 |
| 26/11/2026 14:48 | Conferência: começou resolucao  |
| 26/11/2026 14:47 | Conferência: resolucao (pendente)  |
| 26/11/2026 14:22 | Conferência: multifonte_era5 (ok)  |
| 26/11/2026 14:14 | Várias referências: resumo refeito com o GLDAS-2.0 completo (1961–2014) |
| 26/11/2026 13:52 | Registro: prévia da V1.8 com 2026 inteiro passou (chuva +12%); merge não feito; motor refeito em modo gravar |
| 26/11/2026 12:53 | Conferência: multifonte_gldas20 (ok)  |
| 26/11/2026 12:45 | Auditoria profunda: A3 (GRACE neutro; SMAP neutro, NE com o SAB) e decisão provisória da seção 4: chuva inconclusiva (NE: clima), UR/VPD NE-SE e Tmax SE = degrau dos dados confirmado |
| 26/11/2026 12:43 | Conferência: agua (falhou)  |
| 26/11/2026 12:43 | Conferência: começou agua  |
| 26/11/2026 12:43 | Conferência: agua (pendente)  |
| 26/11/2026 12:43 | Conferência: começou agua  |
| 26/11/2026 12:43 | Conferência: agua (pendente)  |
| 26/11/2026 12:39 | BR-DWGD bruto: banco = bruto; sem controles da rede no asset; contra o ERA5-Land (sem pluviômetro) o degrau de 2020 aparece (+7,5 a +16%) |
| 26/11/2026 12:38 | Conferência: brdwgd (ok)  |
| 26/11/2026 12:34 | Registro: auditoria profunda com o NASA POWER |
| 26/11/2026 12:33 | Auditoria profunda: A1/A2 e A7 refeitos com o NASA POWER (receita conferida: extração = API de ponto, dif. 4e-16). Chuva: degrau dos dados em Brasil, N, NE, CO; novos degraus confirmados: UR+/VPD− no NE e SE, Tmax− no SE, radiação− no Norte |
| 26/11/2026 12:31 | Conferência: power (ok)  |
| 26/11/2026 12:19 | Conferência: começou power  |
| 26/11/2026 12:18 | NASA POWER: radiação na grade nativa de 1° (pesos próprios); tarefa power zerada para rodar de novo |
| 26/11/2026 12:17 | Conferência: power (falhou)  |
| 26/11/2026 12:17 | Conferência: começou power  |
| 26/11/2026 12:17 | Conferência: power (pendente)  |
| 26/11/2026 12:17 | Conferência: começou power  |
| 26/11/2026 12:17 | Conferência: power (pendente)  |
| 26/11/2026 12:14 | Registro: motor da noite de 26/11 falhou (troca do temporário SAB_2026_04_27) |
| 26/11/2026 12:05 | Registro: auditoria profunda em andamento (A1/A2 e A7 prontos; POWER e A3 na fila) |
| 26/11/2026 12:05 | Auditoria profunda A7 (cadeia): a matriz do GFS V2.1 e as razões da V1.8 foram calibradas só com 2021–2025; na chuva a previsão herda o degrau (4 regiões); fator de clima aguarda o ERA5-Land até 2025 |
| 26/11/2026 12:04 | Conferência: começou power  |
| 26/11/2026 12:03 | Conferência: começou agua  |
| 26/11/2026 12:03 | Auditoria profunda: emenda 3 (antes de rodar), coleta do NASA POWER e do A3 (GRACE, SMAP) na fila |
| 26/11/2026 11:59 | Auditoria profunda: A1/A2/A6 com os dados que já subiram (sintético passa; conta em dobro OK). Chuva: degrau persistente 2020–24 e o ENSO não explica (Brasil, N, NE, CO); Sul inconclusivo; demais variáveis sem degrau persistente |
| 26/11/2026 11:58 | Auditoria profunda: emenda 2 (série completa do RONI do CPC) e o código do A1/A2/A6; teste sintético passa; ainda sem olhar os dados reais |
| 26/11/2026 11:56 | Auditoria profunda: emenda 1 (detalhes de implementação), antes de rodar |
| 26/11/2026 11:55 | Protocolo da auditoria profunda (fase 3), congelado ANTES de rodar: banco inteiro 1961→previsão, famílias de testemunhas (com NASA POWER), teste do El Niño/La Niña, GRACE/SMAP, rede do BR-DWGD, cadeia |
| 26/11/2026 11:14 | Registro: análise profunda proposta (todo o banco) com o NASA POWER como testemunha, a pedido do responsável |
| 26/11/2026 11:10 | Registro em dia (26/11): investigação do BR-DWGD (artigos, site, relatório v_3.2.4), V1.8 suspensa esperando decisão, resultados da fase 2 e do multifonte no REGISTRO_GERAL |
| 26/11/2026 11:05 | BR-DWGD: análise revista com o site oficial e o relatório da v_3.2.4 (rede densa em 2020–2024; fim de 2025 ralo; referências GPCC contam como uma) |
| 26/11/2026 10:44 | Leitura dos artigos do BR-DWGD (2016, 2022) × documentação das outras bases: excesso de chuva pós-2020 provavelmente do BR-DWGD |
| 26/11/2026 10:30 | Conferência: começou brdwgd  |
| 26/11/2026 10:29 | Investigação do BR-DWGD bruto (salto da chuva em 2020): metadados por ano, decomposição da chuva (total, dias, intensidade, cobertura) × CHIRPS e ERA5, banco = bruto? |
| 26/11/2026 10:15 | Registro: leva 2 sem aprovação; merge da V1.8 suspenso (4 fontes indicam chuva do BR-DWGD 2021-25 ~9% alta) |
| 26/11/2026 10:14 | Várias referências: resumo refeito (chuva por satélite completa; ERA5-Land e GLDAS-2.0 parciais) |
| 26/11/2026 09:53 | Conferência: começou multifonte_gldas20  |
| 26/11/2026 09:52 | Conferência: multifonte_gldas20 (pendente)  |
| 26/11/2026 09:46 | Conferência: começou multifonte_era5  |
| 26/11/2026 09:45 | Conferência: multifonte_era5 (pendente)  |
| 26/11/2026 09:32 | Conferência: começou resolucao  |
| 26/11/2026 09:31 | Conferência: resolucao (pendente)  |
| 26/11/2026 08:53 | Conferência: multifonte_chuva (ok)  |
| 26/11/2026 06:13 | Fila: o corte por tempo (com progresso salvo) não conta como tentativa |
| 26/11/2026 05:59 | Várias referências: resumo refeito com todas as fontes prontas (MOD16 entrou) |
| 26/11/2026 05:50 | Conferência: multifonte_gldas21 (ok)  |
| 26/11/2026 05:14 | Conferência: multifonte_mod16 (ok)  |
| 26/11/2026 05:06 | Conferência: situação da fila  |
| 26/11/2026 04:55 | Conferência: começou multifonte_mod16  |
| 26/11/2026 04:55 | Conferência: multifonte_mod16 (pendente)  |
| 26/11/2026 04:37 | Conferência: começou multifonte_gldas20  |
| 26/11/2026 04:37 | Conferência: começou multifonte_era5  |
| 26/11/2026 04:37 | Conferência: multifonte_gldas20 (pendente)  |
| 26/11/2026 04:37 | Conferência: multifonte_era5 (pendente)  |
| 26/11/2026 04:35 | Conferência: começou multifonte_gldas21  |
| 26/11/2026 04:35 | Conferência: multifonte_gldas21 (pendente)  |
| 26/11/2026 04:29 | Conferência: começou multifonte_chuva  |
| 26/11/2026 04:29 | Conferência: multifonte_chuva (pendente)  |
| 26/11/2026 04:16 | Conferência: começou resolucao  |
| 26/11/2026 04:16 | Registro: leva 2 disparada; parcial da leva 1 |
| 26/11/2026 04:16 | Conferência: resolucao (pendente)  |
| 26/11/2026 02:10 | Rotina: acerto da previsão (2026-11-26) |
| 25/11/2026 23:40 | Registro: o que será corrigido e a etapa final automática (recomendações, PR, pacote) |
| 25/11/2026 23:40 | Conferência: começou multifonte_mod16  |
| 25/11/2026 23:39 | Várias referências: MOD16A2GF (2001-; o MOD16A2 061 só começa em 2021) e mês vazio sem erro; mod16 volta à fila |
| 25/11/2026 23:22 | Conferência: começou multifonte_chuva  |
| 25/11/2026 23:22 | Conferência: multifonte_mod16 (falhou)  |
| 25/11/2026 23:22 | Conferência: começou multifonte_mod16  |
| 25/11/2026 23:22 | Conferência: multifonte_mod16 (pendente)  |
| 25/11/2026 23:22 | Conferência: começou multifonte_mod16  |
| 25/11/2026 23:22 | Conferência: multifonte_mod16 (pendente)  |
| 25/11/2026 23:22 | Conferência: começou multifonte_gldas20  |
| 25/11/2026 23:22 | Registro: várias referências (emenda 1 da fase 2) disparadas |
| 25/11/2026 23:22 | Conferência: começou multifonte_gldas21  |
| 25/11/2026 23:22 | Conferência: começou multifonte_mod16  |
| 25/11/2026 23:22 | Conferência: começou multifonte_era5  |
| 25/11/2026 23:21 | Várias referências contra o banco (fase 2, emenda 1): ERA5-Land bruto, GLDAS-2.0 e 2.1, PERSIANN-CDR, IMERG, MOD16; 5 cadeias na fila |
| 25/11/2026 23:10 | Registro: historico pronto; décadas com degrau e o que a 2ª referência precisa confirmar (M5) |
| 25/11/2026 23:01 | Conferência: começou resolucao  |
| 25/11/2026 23:00 | Conferência: resolucao (pendente)  |
| 25/11/2026 22:52 | Conferência: historico (ok)  |
| 25/11/2026 22:52 | Conferência: começou historico  |
| 25/11/2026 22:52 | Conferência: historico (pendente)  |
| 25/11/2026 22:48 | Fase 2: protocolo, M1-C3R (não passou), leva 1 rodando; registro |
| 25/11/2026 22:34 | Conferência: situação da fila  |
| 25/11/2026 22:20 | Registro: V1.8 aprovada; PR sab-motor#4 junta depois da prévia com 2026 inteiro |
| 25/11/2026 22:18 | Rotina: acerto da previsão (2026-11-25) |
| 25/11/2026 22:17 | Registro: a vigia dispara as rotinas por relógio do sab-pedidos (o agendamento do GitHub não dispara) |
| 25/11/2026 22:14 | Registro: K26 rodada 7 pronta |
| 25/11/2026 21:25 | Conferência: k26_rodada7 (ok)  |
| 25/11/2026 21:03 | Correção ERA5: relato 2026 x CHIRPS (o C3 aproxima NE e CO; passa do ponto no Sul); teste completo |
| 25/11/2026 20:35 | Registro: prévia da V1.8 passou (1 dia); refazer depois do motor da noite |
| 25/11/2026 20:16 | Registro: vigia automática e mapa do que é verificado (variável x referência x período) |
| 25/11/2026 20:08 | Registro: motor V1.8 etapa A (simulação disparada) e fila da main disparada |
| 25/11/2026 20:06 | Conferência: começou k26_rodada7  |
| 25/11/2026 20:01 | Registro: sab-pedidos público (minutos do Actions deixam de faltar) |
| 25/11/2026 18:29 | Correção ERA5: resultado (chuva → C3; radiação/ETo → C0 fica), dados e registro; minutos do Actions esgotados |
| 25/11/2026 17:53 | Conferência: começou resolucao  |
| 25/11/2026 17:53 | Conferência: resolucao (pendente)  |
| 25/11/2026 17:39 | Conferência: começou historico  |
| 25/11/2026 17:38 | Conferência: historico (pendente)  |
| 25/11/2026 16:30 | Fila: repete a chamada da próxima execução se o GitHub responder erro (500 em 25/11 parou uma cadeia) |
| 25/11/2026 15:55 | Registro em dia (25/11, ~13h): o que roda, decisões, lista do que falta auditar e corrigir; script e teste da correção também no validacoes-2 |
| 25/11/2026 12:45 | Merge pull request #11 from adaojunior0909-85/renomear-conferencia-gravacao |
| 25/11/2026 15:43 | Registro: rotina de saúde renomeada para conferência da gravação (PR #11); agendamentos atrasados |
| 25/11/2026 15:42 | Rotinas: "saúde do banco" passa a se chamar "conferência da gravação" |
| 25/11/2026 15:34 | Registro: resolucao roda completa (decisão do responsável); ritmo das cadeias |
| 25/11/2026 12:38 | Conferência: começou resolucao  |
| 25/11/2026 12:37 | Conferência: resolucao (pendente)  |
| 25/11/2026 12:23 | Conferência: começou historico  |
| 25/11/2026 12:22 | Conferência: historico (pendente)  |
| 25/11/2026 10:48 | Protocolo da correção: emenda 1 (antes de rodar) e registro do teste disparado |
| 25/11/2026 10:05 | Registro: script do teste da correção pronto (branch de trabalho), esperando autorização do disparo |
| 25/11/2026 09:56 | Registro: Parte B pronta (2026 x GLDAS confirma a chuva baixa no Nordeste e no Centro-Oeste); protocolo da correção aprovado e congelado |
| 25/11/2026 09:56 | Protocolo da correção dos dias ERA5: APROVADO e congelado antes de rodar (2026 x CHIRPS só como relato) |
| 25/11/2026 09:50 | Registro: linha de 25/11 dentro da tabela da linha do tempo |
| 25/11/2026 09:50 | Registro: branches das conversas (claude/*), decisões esperando o responsável, protocolo da correção em rascunho e comando de retomada que busca todos os branches |
| 25/11/2026 09:47 | Conferência: metodo_2026_B (ok)  |
| 25/11/2026 09:33 | Entrega: a base de montagem (pasta 07), os extras e um script que remonta o zip só com o repositório |
| 25/11/2026 08:33 | Registro: resultado da Parte A (o método de 2026 subestima a chuva ~10% em 2021-2025) e o próximo trabalho |
| 25/11/2026 07:43 | Conferência: começou metodo_2026_B  |
| 25/11/2026 07:43 | Conferência: metodo_2026_A (ok)  |
| 25/11/2026 07:33 | Conferência: começou resolucao  |
| 25/11/2026 07:32 | Resolução: as duas médias voltam numa coleção só (o dicionário não trazia as features); fila limpa os campos da tentativa anterior; ponto de continuação revisto depois do teste de retomada |
| 25/11/2026 07:32 | Conferência: resolucao (falhou)  |
| 25/11/2026 07:26 | Conferência: começou resolucao  |
| 25/11/2026 07:26 | Conferência: resolucao (pendente)  |
| 25/11/2026 07:22 | Conferência: começou resolucao  |
| 25/11/2026 07:22 | Conferência: resolucao (pendente)  |
| 25/11/2026 07:20 | Registro: ponto de continuação para uma conversa nova e o registro geral em dia |
| 25/11/2026 07:15 | Conferência: começou resolucao  |
| 25/11/2026 07:15 | Conferência: começou historico  |
| 25/11/2026 07:14 | Mais pontos e o peso deles: 27 estados, intervalo de confiança e sensibilidade à resolução na fila |
| 25/11/2026 07:05 | Métodos: resolução de cada fonte, como entra na grade do SAB e por que pesa pouco nas médias regionais |
| 25/11/2026 07:04 | Conferência: começou historico  |
| 25/11/2026 07:04 | Validar histórico: a chuva do SAB é a banda pr_mm (a do TerraClimate é pr); nomes conferidos dos dois lados |
| 25/11/2026 07:02 | Conferência: começou historico  |
| 25/11/2026 07:02 | Conferência: historico (pendente)  |
| 25/11/2026 07:01 | Replicação: métodos completos e todas as métricas (região x período x mês) num arquivo só |
| 25/11/2026 06:58 | Conferência: começou historico  |
| 25/11/2026 06:57 | Validar histórico: a chuva do TerraClimate é a banda pr (não ppt); a tarefa volta para a fila |
| 25/11/2026 06:57 | Conferência: historico (falhou)  |
| 25/11/2026 06:53 | Conferência: começou historico  |
| 25/11/2026 06:53 | Conferência: historico (pendente)  |
| 25/11/2026 06:50 | Conferência: começou historico  |
| 25/11/2026 06:50 | Conferência: historico (pendente)  |
| 25/11/2026 06:48 | Registro geral do SAB: do início do código às últimas atualizações (refeito sozinho pela fila) |
| 25/11/2026 06:46 | Conferência: começou historico  |
| 25/11/2026 06:46 | Validação do histórico 1961-2025 por década (TerraClimate e CHIRPS) e resumo por mês do ano |
| 25/11/2026 06:41 | Conferência: começou metodo_2026_A  |
| 25/11/2026 03:39 | Merge pull request #10 from adaojunior0909-85/teste-metodo-2026 |
| 25/11/2026 06:39 | Teste das 16 variáveis de 2026: o método do motor em 2021-2025 e 2026 contra o GLDAS-2.1 (na fila) |
| 25/11/2026 06:36 | Conferência: escoamento_metricas (ok)  |
| 25/11/2026 06:36 | Conferência: começou escoamento_metricas  |
| 25/11/2026 06:36 | Conferência: escoamento_extrair (ok)  |
| 25/11/2026 06:33 | Conferência: começou escoamento_extrair  |
| 25/11/2026 06:33 | Conferência: solo_folha (ok)  |
| 25/11/2026 06:28 | Conferência: começou solo_folha  |
| 25/11/2026 06:28 | Conferência: validar_2026 (ok)  |
| 25/11/2026 06:19 | Conferência: começou validar_2026  |
| 25/11/2026 03:17 | Merge pull request #9 from adaojunior0909-85/validacoes-extra |
| 25/11/2026 02:42 | Validar 2026: viés da chuva pelo total do período (não pela média dos meses) |
| 25/11/2026 01:28 | Conferência final automática: fila no GitHub (validações, escoamento x CAMELS-BR, K26 de 1961 até a previsão) |
| 25/11/2026 01:20 | Pesquisa: protocolo do escoamento contra a vazão do CAMELS-BR, fixado antes de rodar  |
| 25/11/2026 01:17 | Pesquisa: validação de 2026 contra IMERG (chuva) e MODIS (calor), com 2024 como régua |
| 25/11/2026 01:16 | Rotina: acerto da previsão (2026-11-25) |
| 25/11/2026 01:15 | Rotina diária: acerto da previsão GFS por prazo (fotografa e confere) |
| 25/11/2026 01:13 | K26 à mão: rodar outra rodada (ex.: 7 = 1981-1990) pelo Run workflow, sem mexer no painel  |
| 25/11/2026 00:14 | Rotina: RONI do mês (2026-11-25) |
| 24/11/2026 21:11 | Merge pull request #8 from adaojunior0909-85/rotinas-automaticas |
| 25/11/2026 00:04 | Rotinas: LEIA com a V1.7  |
| 25/11/2026 00:04 | Rotinas: K26 e saúde à tarde, depois do motor (que tem rodado de manhã)  |
| 24/11/2026 23:56 | Rotina: K26 rodada 1 (2026-11-24) |
| 24/11/2026 23:27 | Rotina: saúde do banco (2026-11-24) |
| 24/11/2026 23:27 | Saúde do banco: aceita V1.6 e V1.7 durante a troca e mostra quantos dias há em cada versão |
| 24/11/2026 23:26 | Verificação da V1.7: mede os pixels vizinhos contaminados pelo 0 do mar |
| 24/11/2026 23:25 | Pesquisa: verificação prévia (só leitura) da mudança do motor V1.7 no Rs |
| 24/11/2026 23:22 | Rotina: RONI do mês (2026-11-24) |
| 24/11/2026 23:21 | Rotina: saúde do banco (2026-11-24) |
| 24/11/2026 23:21 | Rotinas: uma fila por rotina e painel refeito na hora de subir (sem perder a atualização de outra rotina) |
| 24/11/2026 23:20 | Rotinas automáticas: RONI do mês, K26 rodada 1, saúde do banco e painel de controle |
| 23/11/2026 07:41 | Merge pull request #7: sab_pedido 2026.11.22, radiação impossível sai vazia (K16 v7.1 aprovada em 22/11, 22h40) |
| 23/11/2026 00:09 | sab_pedido 2026.11.22: cabeçalho com a contagem em pixels inteiros |
| 23/11/2026 00:07 | sab_pedido 2026.11.22: a regra também esvazia a ETo e o déficit do dia |
| 23/11/2026 00:04 | Pesquisa: diagnóstico (só leitura) do Rs = 0 no litoral em 2026 |
| 23/11/2026 00:00 | Verificação da radiação: vazios por classe da máscara de qualidade |
| 22/11/2026 23:59 | Verificação da radiação: contagem em pixels inteiros (sem o peso da borda) |
| 22/11/2026 23:57 | sab_pedido 2026.11.22: radiação abaixo de 3% de Ra sai vazia |
| 18/11/2026 19:30 | Merge pull request #6 from adaojunior0909-85/k26-v1-10 |
| 18/11/2026 22:30 | K26 v1.10: rodada 12 = 2001-2025 de uma vez |
| 18/11/2026 19:27 | Merge pull request #5 from adaojunior0909-85/pesquisa-escoamento |
| 18/11/2026 22:17 | Pesquisa: K26 v1.9 conta "tem valor" no item H e recomendações corrigidas |
| 18/11/2026 22:16 | Pesquisa: teste 2 do escoamento (não recomendado), K26 v1.9 e checagem do item H |
| 18/11/2026 22:14 | Pesquisa: verificação da K26 |
| 18/11/2026 22:04 | Pesquisa: teste 2 do escoamento (coeficiente do ERA5 na chuva observada) |
| 18/11/2026 19:01 | Merge pull request #4 from adaojunior0909-85/pesquisa-previsao-estendida |
| 18/11/2026 18:59 | Merge pull request #3 from adaojunior0909-85/aviso-escoamento-dicionario |
| 18/11/2026 21:30 | Piloto: previsão e conferência (2026-11-18) |
| 18/11/2026 21:17 | Pesquisa: recomendações da K26 e primeira emissão do piloto |
| 18/11/2026 21:15 | Piloto da previsão estendida de temperatura (emissão e conferência)  |
| 18/11/2026 21:15 | Dicionário: aviso de que escoamento e chuva efetiva de 1961-2025 não batem dia a dia com a chuva |
| 18/11/2026 21:14 | Pesquisa: resultado do teste do escoamento (alinhamento rejeitado pela regra; causa é a fonte da chuva) |
| 18/11/2026 21:04 | Pesquisa: verificação da K26 |
| 18/11/2026 21:00 | Pesquisa: corrige o nome do passo do workflow da K26 (dois-pontos no YAML) |
| 18/11/2026 20:59 | Pesquisa: hipótese e teste do escoamento maior que a chuva (achado C da K26) |
| 18/11/2026 20:53 | Pesquisa: resultados da rodada 2 e comparação com a rodada 1 |
| 18/11/2026 20:52 | Pesquisa: verificação da K26 |
| 18/11/2026 20:44 | Pesquisa: verificação da K26 com uma soma por dia (limite de agregações do Earth Engine) |
| 18/11/2026 20:43 | Pesquisa: verificação da K26 no que o usuário recebe (só leitura) |
| 18/11/2026 20:31 | Pesquisa: comparador da rodada 1 x rodada 2 (critério de aceite só com anos de treino) |
| 18/11/2026 20:31 | Pesquisa: regras e código da rodada 2 (antes de rodar com os dados reais) |
| 18/11/2026 19:39 | Pesquisa: resultados da rodada 1 (protocolo pré-registrado) |
| 18/11/2026 19:21 | Ignora o cache do Python (__pycache__) |
| 18/11/2026 19:20 | Pesquisa: hindcast e teste com dados artificiais (antes dos dados reais) |
| 18/11/2026 19:12 | Pesquisa: dados extraídos do Earth Engine |
| 18/11/2026 19:04 | Pesquisa: protocolo e extrator da previsão estendida de chuva e temperatura |
| 18/11/2026 15:50 | Merge pull request #2 from adaojunior0909-85/correcao-pedido-uma-variavel |
| 18/11/2026 18:35 | Corrige pedido de uma variável só saindo com a coluna vazia |
| 15/11/2026 20:32 | Merge pull request #1 from adaojunior0909-85/manutencao-versoes |
| 15/11/2026 20:29 | Manutenção: versões fixas das bibliotecas e actions no Node 24 |
| 04/11/2026 08:17 | sab_pedido.py |
| 04/11/2026 08:14 | sab_pedido.py |
| 03/11/2026 22:58 | sab_pedido.py |
| 01/11/2026 17:52 | Delete .github/workflows/motor_05b.yml |
| 01/11/2026 17:52 | Delete testes/teste_rodar_motor.py |
| 01/11/2026 17:49 | Add files via upload |
| 01/11/2026 17:48 | Add files via upload |
| 01/11/2026 17:14 | Add files via upload |
| 01/11/2026 17:14 | Add files via upload |
| 01/11/2026 17:13 | Add files via upload |
| 01/11/2026 17:11 | Add files via upload |
| 01/11/2026 17:08 | pedido_sab.yml |
| 01/11/2026 17:06 | README.md |
| 01/11/2026 17:05 | requirements.txt |
| 01/11/2026 17:04 | fumaca_sab_pedido.py |
| 01/11/2026 17:03 | teste_sab_pedido.py |
| 01/11/2026 17:01 | sab_pedido.py |
| 01/11/2026 08:47 | sab_pedido.py |
| 01/11/2026 08:18 | pedido_sab.yml |
| 01/11/2026 08:11 | pedido_sab.yml |
| 01/11/2026 07:11 | sab_pedido.py |
| 01/11/2026 01:53 | sab_pedido.py |
| 01/11/2026 01:29 | sab_pedido.py |
| 01/11/2026 01:19 | Rename sab_pedido_v2.py to sab_pedido.py |
| 01/11/2026 01:17 | Delete sab_pedido.py |
| 01/11/2026 01:16 | Add files via upload |
| 01/11/2026 00:33 | sab_pedido.py |

