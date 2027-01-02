# D38: não inferioridade, degraus das referências, QC das estações, homogeneidade das 20 variáveis, EQM do motor e tratamentos individuais de todas as variáveis

**Fixado em 07/12/2026, ~03h40 (Brasília), antes de rodar qualquer parte com dados reais.** Cada fase nova recebe
emenda datada antes de rodar.

**Pedidos do responsável (07/12/2026):**
- ~03h10: "Se o resultado foi neutro mas reduziu as métricas de erro não acha que é viável as correções? Se os degraus
  são dos modelos então deve ficar sem correção e com a informação para rastreabilidade futura. B5 quais os motivos de
  tirar as 28 estações. [...] B12 desativa todos os vigias. B3 isso mesmo e não somente nessa variável mas em todas as
  demais. B7 simular com o maior rigor possível, nem que seja necessário comparar novamente com os dados brutos e ou
  buscar novas fontes de dados e estatísticas. [...] Os tratamentos de forma individual tem que ser para todas as
  variáveis com o maior rigor estatístico e com o maior número de dados e conferência com a literatura."
- ~03h20: "Execute a melhor decisão possível, sempre fazendo testes, simulações e etc e pedir a minha aprovação para
  gravar e quero tudo o mais detalhado possível e rodando no GitHub para evitar gastar tokens".

**Travas, valem para todo o D38:**
- Nada é gravado no SAB_V1 nem no SAB_V2.
- As simulações gravam só no `SAB_SIM`, e com uma tarefa do Earth Engine por vez (regra de 04/12).
- Qualquer gravação de verdade pede o **"pode gravar"** do responsável.
- Tudo roda no GitHub (fila `rotina_conferencia.yml`, branch `validacoes-2`).
- Os avisos de erro e de fim saem na issue #25.
- Cada parte tem teste sintético antes dos dados reais (regra 5 do `CLAUDE.md`).

---

## §1. Não inferioridade: quando um resultado "neutro" vira correção

**Base na literatura:** testes de não inferioridade com margem fixada antes (Wellek, 2010, *Testing Statistical
Hypotheses of Equivalence and Noninferiority*; Walker e Nowacki, 2011, *J. Gen. Intern. Med.* 26:192). Comparação de
desempenho de previsões com o mesmo princípio: DelSole e Tippett (2014), *Mon. Wea. Rev.* 142:4658. Hoje o D35 só aprova
quando o IC 95% da melhora fica inteiro do lado bom (superioridade). O §1 acrescenta um caminho para a não
inferioridade.

**§1.1 Regra (por variável × período, no Brasil, na métrica principal: |viés|):**
1. **melhora:** o IC 95% fica inteiro do lado bom **e** o p ajustado por Holm é < 0,05 (emenda 4 do D37). A regra do
   D35 continua igual.
2. **não inferior:** a estimativa fica do lado bom (o erro cai) **e** o limite ruim do IC 95% fica **abaixo da
   margem**.
3. A correção é **executada** em 1 e **executada com aviso no dicionário** em 2, **desde que**:
   - nenhuma outra métrica do Brasil tenha veto;
   - nenhum estrato que decide (região, clima) tenha veto. Usa a regra do veto da emenda 2 do D35: piora acima da
     margem e IC inteiro do lado ruim.
4. O estrato com veto fica sem a correção e vai para o **tratamento individual** (§6).
   O veto também exige p de Holm < 0,05 (emenda 4 do D37).
5. Estrato com menos de 10 unidades segue a classe de clima (D35 emenda 1, item D).
6. Se a estimativa principal estiver do lado ruim, ou se houver veto no Brasil: **tratamento individual**.

**Correção de implementação (07/12, ~03h25, antes do disparo no GitHub).** O primeiro ensaio do script, no
contêiner, não exigia o p de Holm, que a emenda 4 do D37 já exigia para "melhora" e "veto". Foi corrigido para cumprir
essa regra anterior; a regra do §1 não mudou. O teste de não inferioridade usa o IC 95% do D37 sem ajuste
(limitação registrada; as margens × 0,5 e × 2 mostram a sensibilidade).

**§1.2 Margens.**
- As do D35 (emendas 1, 2, 7 e 8): |viés| 3 pontos; KGE 0,05; NSE 0,05; ubRMSE 0,005 m³/m³; |viés| da umidade do solo
  0,01 m³/m³.
- Onde o D35 não tem margem, ficam fixadas aqui: r 0,02; MAE e RMSE 5% do valor atual.
- Sensibilidade, só informação: margens × 0,5 e × 2. A decisão que muda com a margem é marcada.

**§1.3 Aplicação:** sobre os quadros do D37 (`pesquisa/resultados_d37/*_quadro.csv`), sem refazer as contas
(bootstrap por blocos de 2° e Holm são os do D37). Roda de novo a cada quadro novo do D37 (P1, P2, M1, U, T5, S,
B5, D1). Tarefa da fila: `d38_quadro`. Resultado: `pesquisa/resultados_d38/NAO_INFERIORIDADE.md`.

## §2. Degraus das referências: sem correção, só registro
- Decisão do responsável (~03h10): o degrau que está na referência (TerraClimate, ERA5-Land, GLDAS e outros modelos), e
  não no SAB, **não gera correção**.
- Ele fica registrado para rastreabilidade em `pesquisa/resultados_d38/RASTRO_DEGRAUS_REFERENCIAS.md`. Fonte: as linhas
  "REFERÊNCIA" do D10 (`pesquisa/resultados_d10/etapa2_EC.csv`) e o degrau de 2015 da umidade do solo
  (`pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md`).
- Isso encerra o B2.
- Os achados novos do §4 entram no mesmo arquivo.

## §3. Controle de qualidade das estações (substitui o "tirar as 28")
- **Problema achado em 07/12:** a marcação da emenda 7 compara cada estação com as vizinhas uma vez só. Por isso,
  estações que concordam com o SAB (A872 e 2955026, razão 0,94) foram marcadas porque as vizinhas é que tinham defeito.
  E 10 das 28 têm só 1 ou 2 meses de dados.
- **Regra:** o mesmo teste e o mesmo limite da emenda 7. O desvio é ln(SAB ÷ estação) menos a mediana das até 5
  vizinhas da mesma rede a ≤ 150 km, com pelo menos 3 vizinhas, e o limite é ln 2. A diferença é que ele passa a ser
  **iterativo** (Durre et al., 2010, *J. Appl. Meteor. Climatol.* 49:1615, QC do GHCN-Daily):
  - sai **uma** estação por vez, a de maior |desvio| acima de ln 2;
  - as vizinhas são recalculadas, e repete-se até não sobrar desvio acima de ln 2.
- **Tabelas V1.7 → V1.8** (|viés| mediano por estação, IC 95% por bootstrap das estações, 1.000 sorteios, semente
  20261201), em três conjuntos:
  - (i) todas;
  - (ii) sem as reprovadas, que é a **principal**;
  - (iii) sem as reprovadas e só com ≥ 6 meses, como sensibilidade (o mínimo do D5).
- A conclusão é robusta onde as três concordam.
- As reprovadas saem **só das tabelas de validação**; a grade não muda.
- Tarefa: `d38_qc`. Resultado: `pesquisa/resultados_d38/QC_ESTACOES.md`.
- **Fase 2** (emenda antes): o mesmo QC aplicado às séries diárias e mensais das automáticas (todas as variáveis), dos
  pluviômetros da ANA e das convencionais. Inclui os testes de limites, repetição e salto do GHCN-Daily (Durre et al.,
  2010) e a checagem espacial por regressão das vizinhas (Hubbard et al., 2005, *J. Atmos. Oceanic Technol.* 22:1520).

## §4. Homogeneidade nas 20 variáveis (D10 estendido)
- O D10 testou só as 8 variáveis com estação. Os degraus de DADOS do SAB que ele achou são todos da velocidade do vento
  a 2 m.
- **§4.1** Aplicar o mesmo método às **12 variáveis sem estação**: Pettitt + SNHT (Alexandersson, 1986), α = 0,01,
  ± 12 meses. Degrau = 5 anos depois − 5 anos antes. Só é DADOS se aparecer em **≥ 2 famílias** e se as referências
  entre si não tiverem degrau (≤ T/2). As famílias de cada variável:

  | Variável | Famílias |
  |---|---|
  | escoamento total, superficial e subsuperficial | vazão das 897 bacias (ANA, CAMELS-BR) e escoamento de base (B5) |
  | umidade do solo 0–5 e 0–100 cm | SMAP L3/L4 (2015+), GLDAS 2.0/2.1, ERA5-Land |
  | evapotranspiração real e transpiração | balanço das bacias, GLEAM 4.3a, MOD16 |
  | temperatura do solo e da folha | GLDAS, MODIS LST |
  | precipitação efetiva, déficit hídrico, amplitude térmica | herdam os degraus das variáveis de onde saem (conferido) |

- **§4.2** Correção só nos degraus de DADOS e **só se melhorar** na metade de conferência. Mesmo critério da seção 7 do
  D10: o degrau cai e o r das anomalias não piora.
- **§4.3** Os dois degraus do vento que não melhoram (Norte 1994-05: +0,1% → +0,4%; Sul 1986-02: +0,1% → +1,9%, r
  0,487 → 0,465) e o do Norte, que a seção 7 marcou "aprovado" sem melhorar, vão para o **tratamento individual**:
  - RHtests com série de referência (Wang, 2008, *J. Appl. Meteor. Climatol.* 47:2423);
  - HOMER, comparação par a par (Mestre et al., 2013, *Idöjárás* 117:47);
  - metadados de troca de anemômetro, altura ou local, quando houver;
  - separar a queda de longo prazo do vento ("stilling", McVicar et al., 2012, *J. Hydrol.* 416:182) de degrau.
- **§4.4** Os 3 degraus do vento que melhoram (Centro-Oeste 2000-10; Sul 1969-10; Sul 2006-01) **entram no SAB_V2**
  (decisão do responsável às ~03h10: "B3 isso mesmo").
- Fase 2: depois do D37, com emenda que lista as séries de cada família.

## §5. EQM no motor (B7) com o maior rigor
- **Ponto achado em 07/12:** a K19 D5 comparou o EQM com a **V1.5**, mas o motor roda a V1.7. Além disso, a umidade
  relativa do ar já usa EQM desde a V1.6, e o EQM do vento foi reprovado na K21 (viés +0,085 → +0,107 m/s).
- **§5.1** Candidatos, contra a **V1.7 atual** (média):
  - EQM (Gudmundsson et al., 2012, *HESS* 16:3383);
  - QDM, que preserva a mudança dos quantis (Cannon et al., 2015, *J. Climate* 28:6938);
  - EQM com a média corrigida à parte.
  Variáveis: temperatura máxima e mínima do ar, radiação solar e velocidade do vento a 2 m. A umidade relativa do ar
  entra para conferir a V1.6. A precipitação fica fora (o EQM piora: +6%).
- **§5.2** Verdade:
  - **dados brutos** das automáticas do INMET (horários dos ZIPs do Drive, levados ao dia com a regra do D24) e das
    convencionais (BDMEP);
  - para a radiação solar, também as estações públicas BSRN e SONDA/INPE, se o acesso aberto permitir (regra 4: nada de
    contornar bloqueio).
- **§5.3** Desenho:
  - ajuste em 1986–2015; teste em 2016–2025 (anos nunca vistos); 2026 como independente;
  - pontos em blocos espaciais de 2°;
  - métricas: erro absoluto médio, viés, razão dos desvios, p01, p99 e r das anomalias;
  - IC por bootstrap em blocos, Holm e a regra do §1;
  - avaliação no padrão do projeto VALUE (Maraun et al., 2015, *Earth's Future* 3:1).
- **§5.4** O motor só muda com simulação 05a aprovada, PR no `sab-motor` e "pode" do responsável.
- Fase 2: código e emenda antes de rodar.

## §6. Tratamentos individuais em todas as variáveis
- **Regra geral**, para cada variável × período × estrato com veto ou "tratar individualmente" no §1:
  - candidatos da literatura escolhidos **antes**;
  - escolha na metade de escolha e conferência na outra (pontos, bacias ou blocos de 5°);
  - o máximo de dados de cada fonte, no período mais longo;
  - bootstrap por blocos, Holm e as regras A e B do D35 com o §1;
  - teste sintético antes;
  - o mais simples ganha nos empates.
- **Candidatos fixados agora:**

  | Variável e caso | Candidatos | Literatura |
  |---|---|---|
  | **evapotranspiração real (T2)**: T4 de 07/12 02h44; contra o GLEAM 1981–2000, KGE mediano por bacia 0,451 → −0,549 e r mediano 0,556 → 0,375 (o balanço continua melhorando: 11,2% → 5,5%) | **T2m**: T2 só na média de cada bacia ou pixel, mantendo as anomalias anuais do T0; **T2λ**: fator encolhido, λ ∈ {0,25; 0,5; 0,75}; T2 só onde o r não piora | correção da média preservando a variabilidade (Teutschbein e Seibert, 2012, *J. Hydrol.* 456:12); avaliação contra vários produtos (Miralles et al., 2016, *HESS* 20:823) |
  | umidade do solo 0–5 cm, Norte e muito úmido (veto no r) | **U0bc** (região × clima × mês; já passou em 2026 sem veto); casamento de distribuições | Reichle e Koster (2004), *GRL* 31:L19501; colocação tripla SMAP × GLDAS × SAB (Stoffelen, 1998, *JGR* 103:7755; Dorigo et al., 2010, *HESS* 14:2605) |
  | precipitação do Sul (automáticas × ANA discordam ~12%) | **colocação tripla** automáticas × ANA × SAB para o erro de cada rede; λ escolhido pela rede de menor erro | Roebeling et al. (2012), *J. Hydrometeor.* 13:1552; Massari et al. (2017), *HESS* 21:4347; McColl et al. (2014), *GRL* 41:6229 |
  | velocidade do vento a 2 m (KGE do conjunto 0,47 → 0,41; degraus do §4.3) | homogeneização individual (§4.3); EQM com o viés corrigido à parte (§5); fator por classe de rugosidade | McVicar et al. (2012); Azorin-Molina et al. (2014), *J. Climate* 27:3692 |
  | escoamento: NSE do Nordeste (−0,30 → −0,60) e semiárido (\|viés\| +2,2 pontos, neutro) | M7reg (já no SAB_SIM); M0 no semiárido; série mensal das bacias | Gupta et al. (2009), *J. Hydrol.* 377:80 (KGE) |
  | temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar, evapotranspiração de referência | depois do M1: correção por região × mês só onde o M1 mostrar viés fora da margem | Maraun (2016), *Curr. Clim. Change Rep.* 2:211 |
  | temperatura do solo e da folha | depois do S1/S2: sem correção se as referências discordarem no sinal (como no D15) | Wan (2014), *Remote Sens. Environ.* 140:36 (MODIS LST) |
  | transpiração; umidade do solo 0–100 cm | depois do T5 e do U4 | Miralles et al. (2011), *HESS* 15:453 (GLEAM) |
  | precipitação efetiva, déficit hídrico, amplitude térmica | herdam das variáveis de onde saem; regra física do D1 em 100% dos pares | — |

- A fase 2 de cada linha (código e emenda) roda **depois** do D37 correspondente, uma tarefa do Earth Engine por vez.

## §7. Ordem
1. Agora (sem Earth Engine): `d38_quadro` (§1 e §2) e `d38_qc` (§3).
2. Esperar o D37 inteiro (A0, P1/P2, M1, U, T5, S1/S2, B5, D1, M7reg).
3. `d38_quadro` de novo, com tudo.
4. Fase 2: §4, §5 e §6, cada um com emenda e teste sintético antes. [nota de 21/12/2026: na primeira gravação do SAB_V2, §4.1–§4.3, §5 e §6 saem e ficam para uma versão seguinte; o §4.4 segue pela nota 1b; ver a Emenda de desvio de 21/12 no fim deste arquivo; sem apagar texto]
5. Com tudo decidido: formato do SAB_V2 (B9), montagem, ensaio no SAB_SIM, conferência e pedido do **"pode gravar"**.

## Emenda 1 (09/12/2026, ~09h30 Brasília), fixada antes do `d38_quadro_final` e de qualquer número novo
Origem: auditoria do D38 em 09/12 (só leitura), autorizada pelo responsável ("faça a auditoria do D38"; "sim" para esta emenda). Nenhum
resultado foi visto para escolhê-la; só regras já fixadas antes são reaproveitadas.
1. **Margens ausentes no §1.2:** valem as que o D37 fixou antes de rodar (3 pontos para R95p, Rx1day e p99; 0,02 para ETS e para o r das
   anomalias). Nenhuma margem nova é escolhida aqui.
2. **Margem única da umidade volumétrica do solo: 0,005 m³/m³, para o |viés| e para o ubRMSE (fixada em 09/12/2026, 09h52 Brasília,
   antes do `d38_quadro_final` e sem ver número por estrato).** Palavras do responsável: "Pode: fixe 0,005 m³/m³ como margem única da
   umidade do solo (|viés| e ubRMSE) no D38 e grave na emenda 1, com data, hora e estas palavras." Substitui os 0,01 m³/m³ do §1.2
   para o |viés|; coincide com o D37 §4 e com o D13/D35 (ubRMSE). A sensibilidade (× 0,5 e × 2) continua só informativa.
3. **Quadros separados por fonte** (U antigo LOCAL/HIST e U novo de 07/12 17h38 não se juntam); decisão por **variável × período**,
   com T2 e T3 lidos junto com T4 e T5 (a mesma correção não pode sair "executar" num teste e "veto" noutro).
4. **Estrato com menos de 10 unidades** (§1.1 item 5): segue a classe de clima, como já escrito; o código passa a implementá-lo.
5. **Sensibilidade (margem × 0,5 e × 2):** compara a lista de estratos vetados, não só o rótulo da decisão.
6. **Unidades (regras 6 e 6b):** todo quadro mostra valor (mm, °C, m³/m³...) e diferença; nomes do dicionário.
7. **Desvio a registrar:** o protocolo foi fixado às 03h24 e a rodada às 03h25 de 07/12 (o texto diz ~03h40); houve ensaio com dados
   reais antes, e o código mudou depois (exigência do Holm, que já vinha da emenda 4 do D37). O critério não mudou.
8. **Pendentes de correção no registro** (não feitas nesta emenda): números do P1 de 08/12 e o veto do Norte no NSE; B1 depende do
   quadro novo.

## Emenda 2 (09/12/2026, ~11h04 Brasília): leitura do item 3 da emenda 1 (testes da mesma variável × período)
Origem: pedido do responsável ("Pode gravar ... a leitura do item 3 da emenda 1"), depois da conferência do `decisor-sab`
(leitura A). O texto do item 3 ("T2 e T3 lidos junto com T4 e T5; a mesma correção não pode sair executar num teste e veto
noutro") fica aplicado assim, sem mudar nenhum critério, margem ou regra do §1:
a. **Só a evapotranspiração real junta testes:** T2/T3 (balanço hídrico das bacias) com T4 (GLEAM e MOD16) e T5a, **do mesmo período**.
b. **Métrica principal** do grupo = |viés| do balanço (T2/T3).
c. **Veto no Brasil em T4 ou T5a** conta como veto em outra métrica do Brasil (§1.1 itens 3 e 6): a evapotranspiração real daquele
   período vai ao tratamento individual.
d. **Os estratos vetados de todos os testes do grupo se somam** (§1.1 item 4).
e. **Aviso ou neutro** em T4/T5a só dão aviso; não mudam a decisão do balanço.
f. **Período sem T4/T5a** decide pelo balanço, com aviso (por exemplo, o T2 de 1961–1979 e o T1 de 2020–2025).
g. **Não se juntam:** umidade do solo antiga (LOCAL/HIST) × nova (U); P1 × P2 × P2A; as duas etapas do B5; e o T5b (não testa a
   correção T2).
h. **Desvio a registrar:** esta leitura foi escrita **depois** de conhecido o veto do T4 (GLEAM) no Brasil, 1981–2000: KGE 0,451 →
   −0,549 (−1,000; IC −1,167 a −0,734; p de Holm 0,011). A leitura A é a de menor escolha entre as conferidas, e o resultado
   entra no quadro com este aviso.
i. **Código:** o `d38.py` do commit c57edd8a (função `consolidar` e `FAMILIA`) ainda **não** segue esta leitura (junta mais do que o
   texto, e o T2 do teste sintético está num período que não existe nos dados); a correção vai em commit próprio, com teste
   sintético e revisão do `decisor-sab`, e o `d38_quadro_final` só roda depois.

## Emenda 3 (09/12/2026, ~11h05 Brasília): aplicação do item 4 da emenda 1 (estrato com menos de 10 unidades)
Origem: pedido do responsável ("Pode gravar ... como o item 4 da emenda 1 é aplicado"), depois da conferência do `decisor-sab`
(opção A). **Nenhuma regra nova:** reaproveita a regra já fixada em `pesquisa/cascata/decidir.py` (02/12/2026, ~21h14, antes do D37 e
do D38) e a de `PROTOCOLO_D35_EVIDENCIAS.md` (emenda 1, item D). O mapa de clima é o de aridez do D35 (`pesquisa/cascata/estratos.py`);
não se cria mapa região → clima.
a. **Região com menos de 10 unidades** não decide (não aprova nem veta sozinha) e, em cada pixel, segue a decisão do **seu** clima
   (λ do pixel = o menor entre o da região e o do clima, `sim.lam_img`). Região que cruza vários climas: cada pixel segue o seu.
b. **Clima com menos de 10 unidades** não decide e segue o **Brasil**.
c. Os dois ficam **sob aviso**, com o n à vista.
d. **Efeito nas decisões:** nenhum. O código já não deixa estrato pequeno aprovar nem vetar; esta emenda só fixa a regra e o rótulo.
   Nenhuma lista de vetos muda.
e. **Código:** a legenda e a coluna dos estratos pequenos do `d38.py` ainda dizem só "sob aviso"; o ajuste vai em commit próprio, com
   teste sintético e revisão do `decisor-sab`.

## Emenda 4 (11/12/2026, ~10h35 Brasília): fase 2 (§4–§6) fixada antes de rodar
Origem: pedido do responsável (11/12, 10h20: "vamos fazer essa comparação com todo o histórico e comparar tudo de acordo
com o rigor estatístico e científico, e vamos deixar o V2 redondo para salvar as melhoras desde o histórico até a previsão")
e "Pode registrar" (11/12, 10h23) para esta emenda. **Nada roda com esta emenda:** cada parte abaixo ainda pede "pode"
próprio, teste sintético antes e um pedido do Earth Engine por vez. Escrita **depois** do `d38_quadro_final` (11/12 03h17):
os números do §1 já são conhecidos e só são citados; nenhum candidato novo foi rodado.

1. **O que entra (os 38 "tratar individualmente" do §1, mais o §4.3, o §5 e as linhas do §6 que esperavam o D37):**
   - precipitação, histórico: P2 em 1961–1980, 1981–2000, 2001–2025 e 1961–2025 (no ano e em DJF, MAM, JJA, SON; 20 casos) e
     P2A 1961–2025 (no ano e nas 4 estações do ano; 5 casos);
   - precipitação, 2026: P1 SON, P2 SON e P2A 2026 (ano, DJF, MAM, JJA) (6 casos);
   - evapotranspiração real: T4 GLEAM 1981–2000 e 2001–2018, T4 MOD16 2001–2018, T5a 1981–2000 e 2001–2018 (5 casos);
     T5b 1980–2000 e 2001–2025 (2 casos; ver item 2);
   - velocidade do vento a 2 m (§4.3); temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de
     vapor, radiação solar e evapotranspiração de referência (§6, depois do M1); umidade do solo 0–5 cm no Norte e no muito
     úmido (§6); escoamento total no Nordeste e no semiárido (§6).

2. **T5b não é tratamento.** O T5b pergunta se a banda de transpiração se parece com a evaporação do solo do GLEAM; não
   testa a correção T2 (emenda 2, item g), e a transpiração não muda no SAB_V2. Os 2 casos ficam como leitura no selo de
   confiança da transpiração, sem candidato.

3. **Precipitação no histórico (25 casos).** Candidatos fixados agora, do mais simples ao mais complexo:
   - **C0** atual (BR-DWGD);
   - **C1** só o X7reg, ajustado de novo sobre o BR-DWGD (sem a F2w). Motivo: o BR-DWGD já é interpolado dos postos da
     ANA, e a F2w junta de novo os mesmos postos (`registro/FALTA_SAB_V2.md` §2.1), o que pode contar o mesmo dado duas
     vezes (Xavier et al., 2022; Maraun e Widmann, 2018);
   - **C2** só a F2w (já lido como sensibilidade no P2: aviso de "número já visto");
   - **C3** F2w + X7reg (o SAB_V2 testado no D37).
   - Unidade de decisão: região × clima (mapa de aridez do D35), por período (1961–1980, 1981–2000, 2001–2025).
   - Ajuste do X7reg do C1: 1961–1990, metade de escolha dos postos (semente 20261206, a do P2); escolha entre C0–C3 na
     metade de escolha.
   - **Teste final em unidades nunca usadas:** os postos do inventário da ANA (20.847) que o P2 não usou, listados com
     SHA-256 pelo código antes de rodar; em 2001–2025 também as automáticas do INMET (P1). Estrato com menos de 10
     unidades segue a emenda 3. Onde não houver postos novos, o resultado sai na metade de conferência do P2 com o aviso
     "conferência já vista".
   - Aceite: §1 com Holm e as margens da emenda 1; nenhum veto em r, ETS (1, 10, 20 mm), erro do R95p e NSE; o erro do
     p99 não piora além da margem. Empate: ganha o mais simples (C0, C1, C2, C3, nessa ordem).

4. **Precipitação de 2026 (6 casos).** Todos "pequeno" ou com a estação do ano incompleta. Sem candidato novo: os mesmos
   testes são relidos com 2026 inteiro (dezembro fechado e o INMET de novembro baixado). **Sul:** colocação tripla
   automáticas × ANA × SAB (§6; Roebeling et al., 2012; McColl et al., 2014); λ ∈ {0; 0,25; 0,5; 0,75; 1} escolhido pela
   rede de menor erro na metade de escolha e conferido na outra.

5. **Evapotranspiração real (5 casos).** Candidatos do §6: **T2m** (T2 só na média de cada bacia ou pixel, mantendo as
   anomalias anuais do T0), **T2λ** (λ ∈ {0,25; 0,5; 0,75}) e T2 só onde o r não piora. Escolha nos grupos 0–4 de bacias
   (semente 20261130 do D12); conferência nos grupos 5–9. Leitura conjunta da emenda 2 (balanço + GLEAM + MOD16 do mesmo
   período). Aceite: o balanço melhora ou fica não inferior e nenhum veto no Brasil no T4 ou no T5a (KGE, r). Aviso: as
   bacias de conferência já foram vistas no D37.

6. **Velocidade do vento a 2 m (§4.3).** RHtests e HOMER com série de referência, metadados de troca de anemômetro quando
   houver, e a queda de longo prazo separada do degrau. Aceite do §4.2 na metade de conferência (o degrau cai e o r das
   anomalias não piora). Se os dois métodos discordarem no sinal, fica sem correção.

7. **Variáveis do ar do M1 (§6).** Correção por região × mês só onde o M1 (automáticas, 2000–2025) mostrar |viés mediano|
   acima da margem do D38 com IC por blocos sem o zero. Modelo mais simples primeiro: viés constante por região × mês;
   quantis só se o simples falhar (D37, emenda 7B). Ajuste em metade das estações (sorteio por região); teste final na
   outra metade e em anos inteiros não usados no ajuste (2000–2012 × 2013–2025, nos dois sentidos). **Antes de 2000**
   (sem verdade independente) a correção só vale se o viés for o mesmo nas duas metades do tempo (IC sobrepostos) e o D10
   não mostrar degrau em 2000; senão a variável fica como está antes de 2000, com aviso.

8. **Umidade do solo 0–5 cm, Norte e muito úmido (§6).** **U0bc** (região × clima × mês) e casamento de distribuições
   (Reichle e Koster, 2004). Escolha no SMAP 2024–2025 (metade de escolha); teste no SMAP 2015–2023 (metade de
   conferência) e na colocação tripla SMAP × GLDAS × SAB. Aceite: sem veto no r nem no r das anomalias.

9. **Escoamento total, Nordeste e semiárido (§6).** Sem candidato novo: M7reg e M0 relidos na série mensal das bacias do
   Nordeste (B1, 2019–2025), com o §1.

10. **Regras comuns:** teste sintético antes de cada parte; IC 95% por blocos de 2° (2.000 sorteios, semente 20261211);
    Holm por família (teste × período × métrica sobre os estratos); nomes do dicionário com valor e diferença; com e sem
    as estações suspeitas do §3; regras físicas do D1 e balanço; degraus no tempo (D28) e nas divisas (D26) em tudo o que
    muda a grade.

11. **Ordem e Earth Engine:** T5b (leitura) → variáveis do ar (pares do M1) → evapotranspiração real → precipitação no
    histórico → vento → umidade do solo → escoamento → 2026 relido no ano inteiro. Cada código diz se usa o Earth Engine;
    os que usam esperam a cadeia da V1.9 terminar e vão um por vez.
    *(Remissão de 13/12/2026: a ordem deste item foi alterada pela "Emenda da ordem da fase 2", no fim deste arquivo.)*

12. **Decisão:** o quadro do D38 é refeito com a fase 2 e o responsável decide o SAB_V2 de uma vez (decisão de 07/12).
    Gravar continua pedindo o "pode gravar". [nota de 21/12/2026, decisão do responsável de 21/12/2026 05:13:09 UTC (R1 reaberta só neste ponto): a primeira gravação do SAB_V2 não espera a fase 2; a fase 2 (com o B7), o M7reg e o B8 ficam para uma versão seguinte, com rodada, quadro e "pode gravar" próprios, e este item vale para essa versão; ver a "Emenda de desvio: fase 2 do D38, M7reg e B8 fora da primeira gravação do SAB_V2 (21/12/2026)", no fim deste arquivo; sem apagar texto]

13. **Desvios a registrar:** esta emenda vem depois do quadro final do D38; o C2 já foi lido no P2; as metades de
    conferência do P2, das bacias e do SMAP já foram vistas no D37. Por isso o teste final usa unidades novas onde elas
    existem, e o resto sai com o aviso "conferência já vista".

## Nota de auditoria (11/12/2026, ~14h17 de Brasília; nenhuma regra muda)
- A emenda 4 foi gravada no commit cc3f86c, às 10h25 de Brasília; o cabeçalho diz "~10h35". Vale a hora do commit.
- A linha da emenda 4 no topo do `registro/SAB_V2_DECISOES.md` faltava e foi acrescentada nesta data (regra 9).

## Emenda 5 (11/12/2026, ~21h35 de Brasília): correções da revisão das conferências, fixadas antes da fase 2

**Autorização do responsável:** "Pode, as duas" (11/12, 21h09), para preparar o texto; e "Pode registrar com (c)" (11/12,
21h26), em resposta a "Recomendo registrar a emenda com a (c) e o Holm com p = 1, e depois tratar a calibração de 2026
numa emenda própria" ((c) é o caminho do item 3.3 para as variáveis do ar no histórico). **Nada roda com esta emenda:** cada parte da fase 2 ainda pede "pode" próprio, teste sintético
antes e um pedido do Earth Engine por vez (emenda 4, itens 10 e 11). Base: revisão das conferências de 11/12
(`registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md`, §3, pontos 1, 3, 5, 6, 7, 8, 9 e 10; linhas citadas do commit
6aea905). Os pontos 2, 4 e 11 não tocam a fase 2. **Fora desta emenda:** a calibração de 2026 contra o BR-DWGD (motor,
fator da precipitação da V1.8 e teto da precipitação), para decisão à parte.

**Resumo.** Muda: as 25 estações do ano viram aviso (sobram 11 casos anuais); conferências já vistas e estações que o
BR-DWGD já usa deixam de contar como teste independente; no histórico, as variáveis do ar passam a ser decididas pela
grade própria do D39 contra redes independentes do BR-DWGD; o M7reg passa a ser medido contra vazão em todas as regiões;
toda tabela mostra o que saiu. Fica: nenhuma margem, métrica principal ou regra de veto do §1 muda; o balanço continua a
métrica principal da evapotranspiração real; o teste B5 continua decidindo pela regra própria.

### Regra 5: o que esta emenda pode e não pode fazer

- Os números do §1 do D38 já são conhecidos (quadro final de 11/12 03h17). Nenhuma margem, métrica, limiar ou regra de
  veto do §1 muda, e o quadro de 11/12 fica guardado como está.
- Esta emenda só (i) faz o código cumprir regras fixadas antes, (ii) acrescenta contagens e ressalvas e (iii) fixa, antes
  de qualquer caso da fase 2 rodar, de onde vem a verdade de cada teste novo.
- Tudo o que muda a emenda 4 ou uma decisão anterior está na lista de desvios no fim.

### 1. Quadros e estações do ano (ponto 1)

1. **Lista fixa dos quadros que decidem**, gravada no `d38.py` com o nome de cada arquivo. Saem da decisão, como leitura:
   - U2b: o próprio código já o marca "só leitura" (`d37_u.py`);
   - U1 e U2 antigos: superados pelo `U_quadro.csv` de 10/12 (linha B1 do `SAB_V2_DECISOES.md`, umidade do solo);
   - T5b: já é só leitura pela emenda 4, item 2.
   O **teste B5** (divisão do escoamento em superficial e subsuperficial) **continua decidindo**, pela regra própria do
   D37 (emenda 6, item 3).
2. O quadro do §1 é refeito com essa lista; o de 11/12 fica guardado ao lado, para comparação.
3. **Estações do ano viram aviso**, como o D37 já mandava (emenda 4, item 5: "só leitura; não mudam a recomendação, mas um
   veto numa estação do ano vira aviso"). Dos 38 casos "tratar individualmente", 25 são de estação do ano. Eles não abrem
   tratamento por si; o veto de cada um aparece como aviso no caso anual do mesmo teste e período.
4. **Seguem para a fase 2:**
   - 11 casos anuais: P2 em 1961–1980, 1981–2000, 2001–2025 e 1961–2025 (4); P2A em 1961–2025 e em 2026 (2); T4 GLEAM
     1981–2000 e 2001–2018 e T4 MOD16 2001–2018 (3); T5a 1981–2000 e 2001–2018 (2). O T5b (2) continua só leitura.
   - As linhas fora do §1, como na emenda 4: velocidade do vento a 2 m (§4.3), EQM no motor (§5), variáveis do ar (§6,
     pelo item 3.3), umidade volumétrica do solo 0–5 cm no Norte e no muito úmido, escoamento no Nordeste e no semiárido.
   - A colocação tripla do Sul (emenda 4, item 4) continua: ela pertence à releitura de 2026 inteiro, não a um caso de
     estação.
5. Um candidato aceito num caso anual mostra também, por estação do ano, se aparece veto novo; se aparecer, vai como aviso
   no dicionário.

### 2. Unidades de conferência já vistas (pontos 3 e 9)

1. **Automáticas do INMET.** O F2w e o X7reg foram escolhidos entre os que passavam também na metade de conferência do P1
   (`ok_ambas`, `d35_tratamentos.py`), e o X7reg foi ajustado até 2012, período também medido. Por isso as automáticas
   usadas no D35 não contam como teste final; saem com o aviso "conferência já vista". Antes de rodar, o código lista com
   SHA-256 as que nunca entraram em escolha nenhuma (na prática, quase só as instaladas depois). Se forem poucas, vale a
   emenda 3 (clima, depois Brasil); se não sobrar nenhuma, o teste fica todo como "conferência já vista".
2. **P2A.** Só contam como conferência os pixels cujos postos estão todos na metade de conferência do P2 ou entre os postos
   novos do item 3 da emenda 4. Pixel com posto da metade de escolha (inclusive os do ajuste do X7reg, 1961–1990) sai com
   o aviso "dentro da amostra". Estrato que ficar pequeno segue a emenda 3; estrato sem nenhum pixel (como o Norte em DJF
   de 2026) aparece como "sem dado", não some.
3. **P2 e P2A em 2026** (o P2A de 2026 é caso; o P2 de 2026 SON virou aviso e fica como leitura). Conferido em 11/12: os valores do fator da V1.8 (razão C3, `d26_bordas.py`) saem do BR-DWGD de
   2021–2025, mas os 1.964 postos da ANA de 2026 do D5 (`pesquisa/resultados_decisiva/D5_postos.csv`) foram usados para
   escolher o fator 1 no Norte e no Sudeste (`RESULTADOS_D5.md`). Por isso esses postos saem do teste de 2026 (levam o
   aviso "dentro da amostra"), com a emenda 3 valendo para estratos pequenos.

### 3. Independência das referências (ponto 8)

1. **O BR-DWGD é feito das mesmas estações.** A versão de 2022 usa 610 automáticas e 642 convencionais do INMET nas
   variáveis do tempo; a v_3.2.4 usa 11.632 pluviômetros manuais, 2.876 automáticos da ANA e 608 do INMET
   (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`). Comparar o SAB histórico (que é o BR-DWGD) com essas estações é
   comparação dentro da amostra, não conferência independente.
2. **Precipitação no histórico (emenda 4, item 3).** As automáticas do INMET saem do teste final de 2001–2025 e ficam como
   leitura "dentro da amostra". O teste final fica nos postos da ANA não usados pelo P2. Antes de rodar, o código procura a
   lista de postos do BR-DWGD; os que estiverem nela levam o mesmo aviso. Se a lista não existir, todos os postos do teste
   final levam o aviso "pode estar no BR-DWGD", e isso tende a favorecer o C0 (o atual), o que vai escrito no resultado.
3. **Variáveis do ar no histórico (emenda 4, item 7): o SAB_V2 não fica igual ao BR-DWGD.** O M1 de 2000–2026 já foi
   visto em 08/12 (`M1.md`; r mediano 1,000 com o BR-DWGD, usado para escolher o deslocamento do dia) e passa a ser
   leitura "dentro da amostra". Nas variáveis do tempo, as versões de 2016 e 2022 do BR-DWGD usam só o INMET; a v_3.2.4
   inclui órgãos estaduais (SPÁGUAS, SUDENE, IAT-PR, FUNCEME, DNOCS, AESA, EMPARN, COPEL e outros) sem dizer em quais
   variáveis. Caminho escolhido pelo responsável:
   - **O que muda o histórico:** temperaturas máxima e mínima do ar, umidade relativa do ar, velocidade do vento a 2 m,
     radiação solar, déficit de pressão de vapor (DPV) e evapotranspiração de referência (ETo) passam a vir da grade própria do D39 (fase 1), feita das estações com QC, homogeneização e
     interpolação com covariáveis. Até a aprovação do D39 na rodada única (B14), vale o B13; se o D39 não for aprovado, o
     histórico fica no BR-DWGD, sem a correção por região × mês, com aviso. A correção por região × mês sobre o BR-DWGD (item 7 da emenda 4) fica só para 2026 em
     diante, na parte que vem do ERA5-Land calibrado.
   - **O que decide (verdade independente do BR-DWGD):** estações que nunca entram na grade e que o BR-DWGD não usa:
     aeroportos (DECEA, METAR e SYNOP, nas cópias NOAA ISD e GSOD) para temperaturas, umidade relativa do ar e vento;
     SONDA, LABREN e BSRN para a radiação; redes estaduais e Embrapa/Agritempo onde houver. Cada estação é conferida pelo pareamento do D39
     §2b.2 (item 2), para não entrar uma cópia de estação do INMET. Rede estadual só conta como independente se o órgão
     não estiver na lista do relatório v_3.2.4 ou se o pareamento não achar a estação no INMET nem nesses órgãos; senão
     leva o aviso "pode estar no BR-DWGD".
   - **O que confirma:** validação cruzada (uma estação fora e blocos de 1°) e a rede guardada do D39. Ali o BR-DWGD está
     dentro da amostra e leva vantagem, então uma melhora da grade própria nesses pontos conta a favor dela.
   - **Regra:** a do D38 §1 e do D39 §4, com as margens do D38 §1.2 e da emenda 1, por
     variável, região e período. Melhora entra; não inferior entra com aviso; veto vai ao D39 §5; se ainda piorar, naquele
     ponto fica o BR-DWGD com aviso e marcado como pendente.
   - **Onde não há verdade independente** (antes das séries dos aeroportos e da radiação, e no DPV e na ETo fora dos
     pontos do SONDA, LABREN e BSRN, porque os aeroportos não medem radiação), decide a validação cruzada, com o aviso
     "sem verdade independente".
   - **Regra 5:** nenhuma dessas redes foi baixada nem comparada; o critério fica fixado antes.
   - **Depende de downloads bloqueados nesta rede** (conferido em 11/12): NOAA ISD e GHCN-Daily, BSRN e a pasta do
     BR-DWGD no Google Drive deram 403; SONDA/LABREN e Agritempo já estavam na lista de bloqueados de 11/12. Uma tarefa da
     fila do GitHub pode baixá-los, com "pode" próprio para cada fonte (D39, emenda 2, item 5.1); os sites não
     bloqueiam, o bloqueio é da rede desta conversa.
   - **Nota de 13/12/2026 (escolha 7A do responsável; só texto; nenhuma margem, métrica ou classe muda; nada roda nem grava):**
     onde este item 3.3 diz "NOAA ISD e GSOD" (no "O que decide") e "NOAA ISD" (no "Depende de downloads"), vale **GHCNh**
     (NOAA, horário). A **REDEMET** entra só onde faltar aeroporto no GHCNh. O GHCNh **já foi baixado para o Drive do
     responsável** (pasta `SAB INMET/ghcnh`) e **não foi comparado com nada**: a frase "nenhuma dessas redes foi baixada" da
     regra 5 acima ficou velha quanto ao GHCNh, e a regra 5 segue respeitada (o critério é fixado antes de qualquer
     cruzamento). O texto antigo acima fica como histórico. GHCN-Daily, BSRN, SONDA, LABREN e a rota dos downloads (escolha
     8A) não são tratados aqui.
   - **Nota de 13/12/2026 (escolha 8A do responsável; só texto; nenhuma margem, métrica ou classe muda; nada roda, baixa nem grava):**
     no trecho "Depende de downloads" acima, onde se lê que "uma tarefa da fila do GitHub pode baixá-los", vale: as fontes
     desse trecho são **baixadas pelo responsável, no aparelho dele**, e **sobem, por ele, para a pasta `SAB INMET` do
     Drive**; **nenhuma tarefa da fila do GitHub baixa essas fontes**; o Claude **só lê o Drive e relata**, sem alterar nada
     lá (regra 4 do CLAUDE.md). O texto antigo fica como histórico. Não muda: o D39 (emenda 2, item 5.1, com a ficha e o
     "pode" de cada passo); os downloads que a fila já faz (ANA) e o Earth Engine; a leitura futura do Drive pela fila
     (pede "pode" próprio); a rota da REDEMET (decidida só se faltar aeroporto no GHCNh); quais fontes entram; nenhum código;
     o CLAUDE.md.
   - Não escolhido: manter o BR-DWGD e aplicar a correção por região × mês também no histórico, decidida nas mesmas
     redes.
   - Este caminho segue a direção já registrada no D39 (§1 e emenda 2, item 1) e fecha, só para as variáveis do ar (item 7 da
     emenda 4), a ponta que a emenda 2, item 4, do D39 deixou fora do escopo. A relação com os itens 3, 4 e 6 da emenda 4
     (precipitação e velocidade do vento a 2 m sobre o BR-DWGD) continua decisão própria.
4. **D39 EVAonline.** Corrigir o cabeçalho de `d39_evaonline.py`, que chama a comparação de "independente" (só texto).

### 4. Umidade volumétrica do solo (ponto 5)

1. O U0b e o U0bc foram ajustados e conferidos contra o mesmo SMAP L3. Na fase 2 (emenda 4, item 8), além da divisão em
   anos (2024–2025 × 2015–2023), as células são divididas por blocos de 2° (SHA-256, semente própria 20261212): ajuste numa
   metade, conferência na outra.
2. **Referência de nível fora do SMAP (conferido em 11/12):** o ISMN não tem rede no Brasil (tabela A1 de Dorigo et al.,
   2021, HESS, versão de discussão hess-2021-2; a única da América do Sul é a LAB-net, no Chile). Há um conjunto aberto do Cemaden (Zeri et al.,
   Mendeley Data, doi 10.17632/xrk5rfcpvg.2, licença CC BY 4.0): 360 estações no semiárido, 2015–2019, a 10 e 20 cm. Ele
   entra como leitura do nível no semiárido (o semiárido não é caso da fase 2 na umidade do solo), com o aviso de camada diferente (10 cm × 0–5 cm). No Norte e no muito
   úmido, que são os estratos com veto, não foi achada sonda aberta na época do SMAP: lá o nível fica "não conferido fora do
   SMAP" e a decisão vem do r e do r das anomalias, com aviso.
3. O cache do `d37_u.py` passa a guardar a versão do asset.

### 5. Evapotranspiração real (ponto 6)

1. **A régua não muda:** o balanço continua a métrica principal (emenda 2, item b) e o aceite continua o da emenda 4, item
   5 ("o balanço melhora ou fica não inferior e nenhum veto no Brasil no T4 ou no T5a").
2. **Ressalvas no resultado e no dicionário:** o T2 foi treinado para o mesmo balanço P − Q que o confere, com a
   precipitação do SAB_V1; e o GLEAM pode usar forçante parecida com a do ERA5-Land (literatura, não conferido aqui).
3. **Leitura de sensibilidade, sem decidir:** depois que a precipitação do V2 for escolhida (item 3 da emenda 4), o balanço
   é recalculado com ela e mostrado ao lado. A ordem do item 11 da emenda 4 não muda.
4. Contar e mostrar os anos retirados (P − Q ≤ 0) e os cortados em ±ln 2.

### 6. Escoamento (ponto 7)

1. O M7reg nunca foi medido contra vazão: o `m7reg_relatorio` compara a grade com a própria tabela local. Na fase 2
   (emenda 4, item 9), o teste passa a cobrir **todas as regiões em que o M7reg muda a grade** (Norte e Sul com M2g,
   Centro-Oeste e Sudeste com M2s), não só o Nordeste.
2. Decide o teste de vazão em bacias do CAMELS-BR fora do ajuste (como o teste B3, validação cruzada em 10 grupos), com o aviso "conferência já vista" (bacias vistas no
   D37; emenda 4, item 13). A
   vazão da ANA de 2019–2025 (como o teste B1) vem das bacias do treino do M2 e fica como leitura "dentro da amostra".
3. O `M7REG_SIM.md` fica como leitura da grade; ele não decide se o M7reg entra.

### 7. Casos que somem sem aviso (ponto 10)

1. Toda tabela da fase 2 mostra quantas unidades saíram e por quê: meses com M0 = 0, bacias com menos de 36 meses,
   estações com menos de 365 pares, anos com P − Q ≤ 0, meses sem imagem, estratos com n = 0.
2. **Família do Holm na fase 2:** fixa em Brasil, 5 regiões e 5 climas (11 estratos) para cada teste × período × métrica.
   Estrato sem dado entra com p = 1 e aparece como "sem dado" (mais rigoroso). Vale só para a fase 2; o §1 já publicado
   não muda.

### Desvios declarados (regra 5)

1. Escrita depois do quadro final do D38 (11/12 03h17), da revisão de 11/12 e do M1 (08/12); nenhum caso da fase 2 rodou.
2. Muda o item 1 da emenda 4: 25 casos de estação do ano deixam de ser casos de tratamento (cumpre o D37, emenda 4, item 5,
   fixado antes).
3. Tira U1 e U2 antigos da decisão, que a emenda 1 (item 3) e a emenda 2 (item g) do D38 tratavam como fonte; base: a
   correção da linha B1 de 10/12. O quadro do §1 é refeito com a lista fixa; o de 11/12 fica guardado.
4. Muda o item 3 da emenda 4: as automáticas do INMET saem do teste final de 2001–2025.
5. Muda o item 4 da emenda 4: P2 e P2A de 2026 relidos com postos filtrados, não "os mesmos testes".
6. Muda o item 7 da emenda 4: no histórico, as variáveis do ar passam a ser decididas pela grade própria do D39 contra
   redes independentes do BR-DWGD (escrito depois de ver o M1, que fica como leitura); a correção por região × mês fica
   para 2026 em diante.
7. Muda o item 8 da emenda 4: metades por blocos de 2° nas células do SMAP e o conjunto do Cemaden como referência nova.
8. Muda o item 9 da emenda 4 e a leitura da linha "M7reg no SAB_SIM" do `SAB_V2_DECISOES.md` (que diz que o relatório
   decide se o M7reg entra).
9. A família do Holm na fase 2 inclui estratos sem dado, com p = 1 (mais rigorosa que no §1).
10. Propõe mudar o D39 §2b.3, §3.6 e §7: aeroportos e SONDA, LABREN e BSRN ficam fora da grade, como verdade
    independente, e a validação cruzada e a rede guardada passam a confirmar em vez de decidir. Vale só se o D39 for
    aprovado na rodada única (B14).

### Conferido em 11/12 e o que não abriu

- **D5:** conferido no repositório (item 2.3).
- **ISMN:** sem rede no Brasil na lista de 2021; a página atual do ISMN não foi aberta aqui. Achado o conjunto do Cemaden
  (item 4.2).
- **Lista de postos do BR-DWGD:** não está na página do autor nem no GitHub dele; a pasta do Google Drive não abriu nesta
  rede (403). Até ser aberta, vale o aviso "pode estar no BR-DWGD" do item 3.2.

## Emenda 6 (12/12/2026): casos que o §1 não cobria

Palavras do responsável: "Registrar a emenda 6" (12/12/2026 02h15 Brasília) e "Gravar quando liberar" (02h35), em resposta a "Posso gravar a emenda 6 e o d38.py corrigido num commit quando o repositório liberar?". O `d38.py` que a aplica vai no mesmo commit (revisado por Opus duas vezes; testes sintéticos ok).

Escrita depois de conhecido o quadro de 11/12; nenhuma margem,
métrica, limiar ou regra de veto muda.
1. **Brasil com menos de 10 unidades:** o grupo fica "sem decisão (amostra pequena no Brasil)", com o n à vista. Não
   abre tratamento individual por si. P2A 2026 segue para a releitura de 2026 da fase 2, como já está na emenda 5.
2. **Grupo sem dado:** aparece no quadro como "sem dado", com o número de linhas descartadas de cada grupo.
3. **P1:** aplica-se o D37 §4 ("correção que só foi medida sobre a base ERA5-Land (P1) e não melhora no P2 fica só
   para 2026 e a previsão"). Os grupos do P1 de 2000–2012 e 2013–2025 levam esse rótulo; o de 2000–2026 é só leitura,
   porque o período não foi fixado e contém os anos do ajuste do X7reg.
4. **Precipitação de 2026:** P1, P2 e P2A não se juntam (emenda 2); a decisão de 2026 fica para a releitura de 2026
   da fase 2, junto com a colocação do Sul (emenda 4, item 4).
5. Desvio declarado: os itens 1, 3 e 4 foram escritos depois de ver o quadro de 11/12; nenhuma decisão anual muda com
   eles (reclassificação de 12/12, `/mnt/project-files/sab_auditoria_d38_s1/`).

## Emenda 7 (12/12/2026): período do MGB no T4

Palavras do responsável: "Pode os dois" (12/12/2026 06h39 Brasília), para o rascunho, e "Pode gravar a emenda 7" (06h48), em resposta a "Posso gravar a emenda 7 do D38 sobre o período do MGB?". Revisada pelo decisor-sab (Opus) antes de gravar.

Escrita **antes** de existir qualquer resultado do T4 com o MGB: o `pesquisa/resultados_d37/T4_quadro.csv` tem 132 linhas
(GLEAM 1981–2000 e 2001–2018, MOD16 2001–2018) e nenhuma do MGB; do MGB só se viu a contagem "897 bacias, 376740 meses
válidos" (`rotinas/conferencia/logs/d37_e13_camels.txt:8`). Nenhuma margem, métrica, mínimo ou regra de veto muda.

**O vazio.** O D37, emenda 13, item 4, pôs o MGB do CAMELS-BR como terceira referência do T4 ("T4 MGB (CAMELS-BR)", e o
D38 passa a lê-lo). O item escreveu "1980–2018" para o CAMELS-BR, mas o próprio D37 registrou "MGB: 898 bacias,
1980–2014", e o `e13_mensal.csv.gz` tem o `et_mgb` de jan/1980 a dez/2014 (897 bacias, todos os anos com 12 meses). O
`d37_resto.py` soma o ano hidrológico (out–set) só com os 12 meses e rotula cada referência `{a0}–2000` e `2001–{a1}`:
o MGB sairia 1981–2000 (20 anos; o ano 1981 usa out–dez de 1980) e 2001–2014 (14 anos); 1980 e 2015 ficam fora pela
regra dos 12 meses. O §1 junta a evapotranspiração real "do mesmo período" (emenda 2, item a) pelo rótulo exato; o
balanço (T3) e o T5a têm 1981–2000 e 2001–2018. O MGB de 2001–2014 não casaria com nada e sairia "sem decisão (período
sem teste do balanço)". O MOD16 já tinha o mesmo descompasso sem regra: dados de 2002–2018 com o rótulo "2001–2018".

1. **O período do balanço manda.** Cada teste do T4 (GLEAM, MOD16 e MGB) entra no grupo do período do balanço que
   contém os anos dele: 1981–2000 ou 2001–2018. O MGB de 2001–2014 entra no grupo 2001–2018. O item a da emenda 2 passa a
   ler "T4 (GLEAM, MOD16 e MGB), dentro do período do balanço".
2. **Rótulo do período do balanço, cobertura real à vista.** O T4 rotula cada referência pelo período do balanço, como já
   acontece com o MOD16, e o quadro do T4 e o do §1 ganham a coluna "anos cobertos" com os anos reais (MGB 1981–2000 e
   2001–2014; MOD16 2002–2018; GLEAM 1981–2000 e 2001–2018). Cobertura menor que o período do balanço gera o aviso
   "referência cobre só AAAA–AAAA do período". Os rótulos do `d38.py` que dizem "GLEAM, MOD16" passam a incluir o MGB.
3. **A regra de decisão não muda.** Itens b a f da emenda 2 seguem iguais: veto no Brasil no T4 MGB leva ao tratamento
   individual; aviso ou neutro só dão aviso; os estratos vetados se somam. Margens, métricas (|viés| %, MAE, r, KGE) e
   mínimos (10 bacias; 3 anos por bacia) são os de sempre.
4. **Ordem, cada passo com o seu "pode":** (a) esta emenda; (b) rótulo e coluna de cobertura no `d37_resto.py` e no
   `d38.py`, com teste sintético e revisão do decisor-sab item por item; (c) rodar o `d37_t4` com o MGB; (d) rodar o §1
   de novo.
5. **Desvios declarados.** (a) Escrita depois do quadro do §1 de 12/12/2026 06h21, em que a evapotranspiração real de
   1981–2000 e de 2001–2018 já sai "tratar individualmente" (veto no Brasil em T4 GLEAM, T4 MOD16 e T5a). (b) É uma
   releitura do item a da emenda 2 ("do mesmo período"). (c) Pela regra, o MGB só pode somar vetos de estratos ou avisos:
   nenhuma decisão da evapotranspiração real muda por esta emenda; o efeito possível é mais estratos em tratamento
   individual na fase 2. (d) Vale também para o MOD16; os números dele não mudam, só ganham a coluna de cobertura e o
   aviso.

Fontes: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emenda 6, item 1; emenda 13, item 4, linhas 542 e 585);
`pesquisa/sab_v2/d37_resto.py:74, 83–87, 107, 115–120, 143`; `pesquisa/sab_v2/d38.py:259–286, 379, 393`;
`pesquisa/dados/camels_d12/e13_mensal.csv.gz`; `pesquisa/resultados_d37/T4_quadro.csv`, `HIST_quadro.csv` e
`T5_quadro.csv`. Rascunho e revisão: `/mnt/project-files/sab_auditoria_d38_s1/EMENDA_MGB_RASCUNHO.md`. [nota de 24/12/2026, nº 431: esse arquivo não está no repositório nem no histórico do git, e a pasta citada não existe na pasta do projeto atual.]

## Emenda da ordem da fase 2 (13/12/2026)
Escolha 6A do responsável (da lista de 13/12 noite; não é o item 6 da entrada das seis escolhas), primeira das 2
emendas de desvio. Só texto; nenhum código muda; nada roda nem grava.
1. As etapas da fase 2 **podem rodar fora da ordem do item 11 da emenda 4**. Podem rodar antes as que não dependem das
   redes de fora nem do D39: T5b (leitura), evapotranspiração real, precipitação no histórico (com o aviso "pode estar
   no BR-DWGD" do item 3.2 da emenda 5), umidade volumétrica do solo de 0–5 cm no Norte e no muito úmido, escoamento
   no Nordeste e no semiárido, e a parte de 2026 em diante das variáveis do ar.
2. **Esperam:** as variáveis do ar no histórico e a velocidade do vento a 2 m (grade própria do D39, opção (a) do
   vento) e a releitura de 2026 no ano inteiro (inclusive a precipitação de 2026, emenda 6, item 4).
3. **Não muda:** nenhuma margem, métrica, classe ou regra de veto; o item 10 (teste sintético antes de cada parte) e o
   item 12 (quadro refeito com a fase 2 e decidido de uma vez) da emenda 4; um pedido do Earth Engine por vez; a leitura
   de sensibilidade do item 5.3 da emenda 5 continua depois da escolha da precipitação do V2; a R1 (esta emenda não
   aprova nem roda nenhuma etapa; cada uma pede o seu "pode").
4. **Desvio declarado:** muda o item 11 da emenda 4 e a frase "A ordem do item 11 da emenda 4 não muda" do item 5.3 da
   emenda 5. Escrita depois do quadro do §1 e antes de qualquer caso da fase 2 rodar.

## Emenda 10 (14/12/2026): provisório do SAB_V2 em 2027 (fator da precipitação e k3)
Autorização: "Pode gravar a Emenda 10 do D38 (provisório do V2 em 2027) como está no rascunho 3 do decisor-sab de
14/12, itens 1 a 7" (responsável, 14/12/2026). Só texto; nenhum código muda; nada roda nem grava no Earth Engine.
Regra 5: fixada antes de rodar; nenhum dado de 2027 existe.
1. **Fica fixo o método da V1.9 gravada:** fator C3 da precipitação por região × mês, limitado a [0,8; 1,5]
   (`validar_correcao_era5.py`:12, :79, :134-139); Norte e Sudeste com fator 1; expoente: Sul 0, Nordeste 0,5,
   Centro-Oeste 0,5 (`sim.py`:33-35); interpolação que preserva a média do mês (D28); transição suave de 1° (D26);
   teto de 1,5 × o maior dia; radiação solar ≤ céu claro.
2. **Tabela e janela.** A C3 usa a janela Y−5..Y−1. Para 2027 isso pede 2022–2026, mas no ramo B não existe BR-DWGD
   de 2026. Regra: vale a janela dos **últimos 5 anos completos que existam na referência**. Até isso mudar, a tabela
   RAZAO_C3 de 2026 (`d26_bordas.py`:15-21) fica igual em 2027.
3. **k3.** Não precisa de referência: é Σ escoamento ÷ Σ precipitação do ERA5-Land do mês até o dia
   (`v18_diario.py`:12-13). A E3 segue contra a precipitação entregue (12A).
4. **Referência:** ramo B até o D39; depois, ramo A: C3 refeito contra o SAB-E 2022–2026 e trocado só pela regra do
   §1 do D38.
5. **Sem referência nova:** fica a tabela de 2026, com aviso.
6. **Aviso ao usuário:** "Dias de 2027: provisório do SAB_V2, calibrado com a tabela de 2026 (BR-DWGD 2021–2025);
   será trocado pelo definitivo."
7. **Reavaliação:** em janeiro de 2028 (PERIODOS 3.4), com 2027 contra as automáticas do INMET e a ANA, pelo §1; antes
   disso, se a referência ganhar o ano de 2026.
- **Não muda:** a trava do SAB_V1 (31/12/2026); a F2w e o X7reg (B4); a matriz do GFS; nenhuma margem, métrica ou classe.
- **Conflito declarado:** a `REGRA_ANO_CORRENTE_SAB_V2.md` (linha 75) diz que não há regra V1.8/V1.9 para 2027; esta
  emenda cria essa regra só para o SAB_V2. Ainda não existe script do SAB_V2 para 2027 (linha 74): a emenda é
  necessária, mas não basta para haver produto em 01/01/2027.

## Emenda 8 (14/12/2026): §5 (B7), verdade independente e métricas sem margem como leitura
Autorização: "Pode gravar a Emenda 8 do D38 (§5, B7: verdade independente e métricas sem margem como leitura) como está
no rascunho 1 do decisor-sab de 14/12, itens 1 a 8" (responsável, 14/12/2026). Só texto; nenhum código muda; nada roda
nem grava. Regra 5: fixada antes de rodar; nenhum candidato do §5 rodou (busca de "QDM" em resultados, logs e .py: vazia).
Correção de citação: o §5 vai da linha 120 à 141.
1. **Verdade.** No lugar das automáticas e convencionais do INMET (§5.2, L129-133), decide a verdade independente da
   emenda 5 §3.3: GHCNh (7A), e REDEMET só onde faltar aeroporto, para as temperaturas máxima e mínima do ar, a umidade
   relativa do ar e a velocidade do vento a 2 m (opção (a) do vento); SONDA, LABREN e BSRN para a radiação solar;
   GHCN-Daily só depois do pareamento. Desvio declarado do §5.2 (REGRA_ANO_CORRENTE, linha 46).
2. **Exclusão.** Fica fora toda estação que estiver na lista `brdwgd/` do Drive ou que o D39 §2b.2 item 2 parear com o
   INMET (≤ 1 km e valores idênticos ou r ≥ 0,99). Enquanto a lista não abrir, vale o aviso "pode estar no BR-DWGD".
3. **INMET.** De 2016 a 2025 entra só como "confirma", com o aviso "dentro do BR-DWGD" (favorece a referência). Em 2026
   é independente só no tempo.
4. **Teste 2016–2025 já usado.** A K21 v4 treinou em 1986–2015 e testou em 2016–2025. A frase "anos nunca vistos" do
   §5.3 passa a levar esse aviso. O veredito exige não haver veto em 2026.
5. **Razão dos desvios e p01.** Sem margem no §1.2: entram só como **leitura**, na classe 'sem_margem' do `d38.py`
   (L143-147). Nenhuma margem nova é criada.
6. **Viés em °C** das variáveis do ar: só leitura.
7. **Cuidado para o código.** O viés em °C não pode receber o rótulo '|viés| (unidade)': no `d38.py`:34 esse rótulo
   leva a margem de 0,005 da umidade do solo.
8. **Referência.** Ramo B agora: quantis contra o BR-DWGD de 1986–2015. Ramo A depois do D39 aprovado: o mesmo desenho,
   refeito contra o SAB-E, com o ajuste final no período comum mais longo; a troca só pela regra do §1.
- **Não muda:** candidatos e variáveis (L123-128); ajuste 1986–2015, teste 2016–2025 e 2026 independente; blocos de 2°;
  bootstrap em blocos com 2.000 sorteios e semente 20261206; Holm por 11 estratos (emenda 5, 7.2); margens do §1.2 e da
  emenda 1; o §5.4.
- **Conflitos declarados:** margem em °C para as variáveis do ar em 2026 contraria a escolha (3) de 13/12 e por isso
  não entra; os 0,2 °C da 3d valem só para o D41. O §5.4 fala em PR no sab-motor, mas o SAB_V1 está travado: a
  mudança vale só no SAB_V2. O p01 em % do vento perto de 0 m/s infla.

## Emenda 9 (14/12/2026): §5, 4º degrau, árvores com gradiente (gradient boosting)
Autorização: "Pode gravar a Emenda 9 do D38 (§5: gradient boosting como 4º degrau) como está no rascunho 2 do
decisor-sab de 14/12, itens 1 a 11" (responsável, 14/12/2026). Só texto; nenhum código muda; nada roda nem grava.
Regra 5: fixada antes de rodar; nenhum candidato do §5 rodou. Depende da Emenda 8 (verdade independente).
1. **Condição de entrada.** Roda só nos estratos de variável × estrato (Brasil, 5 regiões, 5 climas) em que nenhum dos
   três candidatos (EQM, QDM, EQM com a média à parte) entra pela regra do §1 (entrar = melhora ou não inferior). Ordem
   do mais simples ao mais complexo (D37 emenda 7, item B3).
2. **Alvo.** Ramo B: BR-DWGD do pixel e do dia. Ramo A: SAB-E, depois do D39 aprovado. As estações entram só como
   verdade de teste (a da Emenda 8), nunca como alvo de treino. O ramo C fica fora (2a).
3. **Entradas:** a variável do ERA5-Land cru do dia; as outras variáveis do ERA5-Land do mesmo dia; seno e cosseno do
   dia do ano; latitude, longitude e altitude; região e clima. Nada de dias futuros nem de dados das estações de teste.
4. **Hiperparâmetros fixos (os do D12 M2, D12:37-38):** 300 árvores, profundidade 6, taxa 0,05, perda absoluta,
   semente 20261130. Nenhum ajuste olhando o teste.
5. **Partição sem vazamento:** blocos de 2° em 10 grupos sorteados com a semente 20261130 (como o D12 V1); a previsão
   de cada bloco sai de um modelo treinado sem aquele bloco; ajuste 1986–2015, teste 2016–2025, 2026 independente.
6. **Física, só limites:** temperatura mínima do ar ≤ temperatura máxima do ar; radiação solar ≤ céu claro; velocidade
   do vento a 2 m ≥ 0; umidade relativa do ar entre 0 e 100%. A fração cortada é informada, sem régua.
7. **Margens:** as do §1.2 e da emenda 1, mais os itens 5 e 6 da Emenda 8 (leitura).
8. **Intervalo de confiança:** bootstrap em blocos, 2.000 sorteios, semente 20261206.
9. **Holm:** a mesma família de 11 estratos (emenda 5, 7.2). Como leitura de sensibilidade, corrige-se também com ×4
   candidatos e marca-se a decisão que mudar.
10. **Avisos:** o teste 2016–2025 já foi usado na K21 v4 e também serviu para escolher o estrato; o veredito exige não
    haver veto em 2026. Não estacionariedade: árvores não extrapolam; informar a fração dos dias de teste fora da faixa
    de treino. Risco conhecido: o M2 do D12 piorou o Norte e o Nordeste atlântico e cortou 12% dos pixel-meses.
11. **Se não passar:** naquele estrato fica a correção atual (média), com aviso, e o caso vai ao tratamento individual
    por variável e região (§6 do D38; §5 do D39 na grade própria).
- **Não muda:** os três candidatos e a ordem deles; as classes do §1; a família do Holm; a verdade (Emenda 8).
- **Conflitos declarados:** treinar contra o BR-DWGD contraria "não depender dos dados dele", mas está coberto pela
  transição 2a (ramo B). Não há artigo sobre gradient boosting citado no registro; só o precedente interno (D12 M2 e
  D14 T2).

## Emenda de desvio: fase 2 do D38, M7reg e B8 fora da primeira gravação do SAB_V2 (21/12/2026)
Palavras do responsável (21/12/2026 05:13:09 UTC, 02h13 de Brasília), item (1) de uma mensagem com três itens (texto
inteiro no topo do `registro/SAB_V2_DECISOES.md`): "Pode, cada item em commit próprio no validacoes-2, com revisão do
decisor-sab antes de cada um e conferência no GitHub: (1) reabro a R1 só neste ponto: a fase 2 do D38 (com o B7), o
M7reg e o B8 saem da primeira gravação do SAB_V2 e ficam para uma versão seguinte, com rodada, quadro e "pode gravar"
próprios, como o D40 em 15/12; as 8 bandas de solo, água e superfície seguem do ERA5-Land calibrado só com as correções
já decididas; com emenda curta de desvio no fim do PROTOCOLO_D38, notas datadas onde citam a fase 2, registro,
CONTINUAR_AQUI e diário; [...]". Só texto; nenhum código muda; nada roda nem grava. Linhas citadas: as do commit 3e07c15.

**Regra 5.** Escrita antes de qualquer resultado da fase 2: nenhum caso dela rodou (conferido em 21/12/2026 no
3e07c15: a fila, `rotinas/conferencia/fila.py` l.713-719, só tem `d38_quadro`, `d38_quadro_final` e `d38_qc`, e os LOGs
do D38 em `rotinas/conferencia/logs/` são só desses três; os `m7reg_*` são a grade no SAB_SIM de 07/12, só leitura pela
emenda 5, item 6.3). Não é regra nova: só tira itens da primeira gravação.

1. **Sai da primeira gravação e fica para uma versão seguinte, com rodada, quadro e "pode gravar" próprios:**
   (a) a fase 2: §4.1–§4.3 (l.96-115), §5 com o B7 (l.120-141 e Emendas 8 e 9, l.607-665) e §6 (l.143-165), com o que
   fixaram para ela a emenda 4 (itens 1 e 3 a 11, l.234-302), a emenda 5 (§3.2, l.383-386; a correção por região × mês
   das variáveis do ar de 2026 em diante, §3.3, l.395-396, e desvio 6, l.488-490; §4, l.438-449; §5.3, l.457-458; §7.2,
   l.475-477), a emenda 6 (item 4, a releitura de 2026 da fase 2, l.519-520) e a Emenda da ordem da fase 2 (l.566-580); da emenda 5 §3.3 sai só a correção por região × mês das variáveis do ar de 2026 em diante, e a verdade independente (escolhas 7A e 8A) fica com o D39;
   (b) o M7reg (§6, linha do escoamento, l.159; emenda 4, item 9, l.291-292; emenda 5, §6, l.461-469);
   (c) o B8 (divisão do escoamento total corrigido em superficial e subsuperficial; linha B8 do registro).
   Esse texto fica gravado como está e vale para a versão seguinte. Precedente: o D40 saiu do primeiro "pode gravar" em
   15/12/2026 (`registro/SAB_V2_DECISOES.md`, entrada de 15/12 ~06h29, l.407-411, e linha B17, l.814).
2. **Mudam por isso** (só quanto à primeira gravação): §7, itens 4 e 5 (l.171-172); emenda 4, item 12, "decide o SAB_V2
   de uma vez" (l.304-305): o quadro da primeira gravação não espera a fase 2.
3. **Fica: as 8 bandas de solo, água e superfície** (D39, emenda 2, item 2, `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`
   l.211-217) seguem do ERA5-Land calibrado só com as correções já decididas (registro, l. do 3e07c15):
   - evapotranspiração real: corte na de referência só em 2026 e T2 só em 1961–1979 e 2020–2025, com aviso (tabela A2,
     l.707; seis escolhas de 13/12, item 6, l.515; `pesquisa/resultados_d38/NAO_INFERIORIDADE.md` l.45-48); em
     1981–2000 e 2001–2018 ("tratar individualmente") fica sem o T2, com aviso; 1980 e 2019 também ficam sem o T2, como os outros anos fora de 1961–1979 e 2020–2025 (escolha 6); *(Nota de 23/12/2026, nº 379, decisão do responsável, T2-F: na primeira gravação, 1961–2025, a evapotranspiração real fica sem o T2 em todo o período, com aviso do viés; o T2 vai para a versão seguinte; nota no fim do pesquisa/PROTOCOLO_D38_TRATAMENTOS.md.)* *(Nota de 24/12/2026, nº 415, decisão do responsável, E-1: cortada na evapotranspiração de referência também em 1961–2025; nota no fim deste protocolo.)*
   - transpiração da vegetação: sem correção (emenda 4, item 2, l.244-246); *(Nota de 24/12/2026, nº 415, decisão do responsável, E-1: cortada na evapotranspiração real em 1961–2025; nota no fim deste protocolo.)*
   - escoamento superficial: E3 (tabela A2, l.708), contra a precipitação entregue no V2 (escolha 12A, l.505);
   - escoamento subsuperficial: R2 (tabela A2, l.709); *(Nota de 24/12/2026, nº 415, decisão do responsável, R-1: vale o R2A do D11, se passar no teste dele; senão, fica o R2; nota no fim deste protocolo.)*
   - temperatura do solo de 0–7 cm e temperatura da superfície: sem correção, com aviso do viés (seis escolhas, item 2,
     l.515);
   - umidade volumétrica do solo de 0–5 cm: U0b (tabela A2, l.711), onde não há veto no §1 (linha B1, l.797;
     `NAO_INFERIORIDADE.md` l.38-39); *(Nota de 24/12/2026, nº 415, decisão do responsável, U-1: sem a U0b na primeira gravação; nota no fim deste protocolo.)*
   - umidade volumétrica do solo de 0–100 cm: sem correção, com aviso, até o D40 (escolha 3A, l.503).
   Sem o M7reg, a linha do escoamento total da tabela A2 (l.710) não entra; o escoamento total é a soma das duas bandas,
   como no D39, emenda 2, item 2. Não foi achada outra correção decidida para essas 8 bandas.
4. **Fica: estrato com veto sem correção, com aviso** (§1.1, item 4, l.43; e item 6, l.46, para o veto no Brasil); o
   tratamento individual (§6) vai para a versão seguinte.
5. **Fica: as 8 bandas da grade** pela fase 1 do D39 (B14 aprovado em 21/12/2026), com a regra do D38 §1 e do D39 §4 e o
   que o D39 já usa da emenda 5, §3.3 (verdade independente, notas 7A e 8A). Onde a grade própria piorar: D39 §5, passos
   1 a 4, e, se ainda piorar, fica o BR-DWGD com aviso e o ponto pendente (D39 §5, passo 5, l.137-138). Na precipitação,
   isso vale no lugar do tratamento do BR-DWGD pelo item 3 da emenda 4 (C1 a C3): fica o BR-DWGD como está, com aviso e o
   ponto pendente (decisão 1a de 13/12, l.553, com nota de 21/12). Na velocidade do vento a 2 m, os 3 degraus que
   melhoram entram como decidido em 07/12 (§4.4, l.116-117; B3, l.799), só onde o BR-DWGD fica de reserva (nota 1b,
   l.800); os 2 do §4.3 ficam sem correção, com aviso. No ERA5-Land calibrado fica a correção atual (média), sem EQM,
   QDM nem árvores com gradiente (§5.1, l.123; §5.4, l.140).
6. **Não muda:** nenhuma margem, métrica, classe ou regra de veto (§1, §1.2 e emendas 1 a 10); o B14 aprovado; a etapa 2
   da R1 (aprovar os resultados pelas regras já fixadas e o "pode gravar"); o D40 (B17); a Emenda 10; a trava do
   SAB_V1. O período da primeira gravação é o item (2) da mesma mensagem, registrado em commit próprio; até lá segue
   1961–2026. [nota de 21/12/2026, item (2) da decisão de 21/12 05:13:09 UTC (topo do registro/SAB_V2_DECISOES.md): a primeira gravação do SAB_V2 cobre só 1961–2025; 2026 entra depois, em gravação própria, pelas regras já gravadas; sem apagar texto]
7. **Desvio declarado:** muda a etapa 1 da R1 confirmada em 13/12 (registro, l.557) quanto a estes três itens, o §7
   (itens 4 e 5) e o item 12 da emenda 4. Escrita depois do quadro final do §1 (12/12/2026 08h47) e antes de qualquer
   caso da fase 2. Efeito conhecido: os casos "tratar individualmente" do §1 ficam sem correção nova na primeira
   gravação. Já tinham sido vistos o `pesquisa/resultados_sab_v2/M7REG_SIM.md` (07/12; pela emenda 5, item 6.3, não decide) e o `pesquisa/resultados_d37/B5.md`.

## Nota datada de 23/12/2026: o T2 da evapotranspiração real sai da primeira gravação do SAB_V2 (T2-F), decisão do responsável
**Autorização do responsável** (23/12/2026, 21:48:12 UTC, 18h48 de Brasília): "Decido as duas pela recomendação, cada uma no seu commit, no validacoes-2: [...] (2) T2 da evapotranspiração real, opção T2-F: fica fora da primeira gravação do SAB_V2 (1961–2025), com aviso do viés, e vai para a versão seguinte. Reabro, só neste ponto, a minha escolha 6 de 13/12 e o item 3 da Emenda de desvio de 21/12. Pode, só texto, gravar a nota como está no item 5 do arquivo TEXTOS_PARA_GRAVAR_2026-12-23.md, dizendo que a decisão é minha."

Acrescentada no fim do protocolo, sem apagar nenhuma linha acima; só entrou uma marca datada no item 3 da Emenda de desvio.

**Reabre**, só neste ponto, a escolha 6 de 13/12 e o item 3 da Emenda de desvio de 21/12 ("T2 só em 1961–1979 e 2020–2025, com aviso"), e adia, sem revogar, a adoção do T2 no SAB_V2 (D14, emenda 2, V4.md; D38 §1). O ponto já estava em aberto no registro (22/12, l.255 no 42dda8e) e na PASSAGEM_2026-12-21_NOITE.md (l.60: "fazer o código ou deixar fora da primeira gravação, com aviso").
1. **Regra:** na primeira gravação (1961–2025), a evapotranspiração real fica sem o T2 em todo o período, com aviso do viés. O T2, o T2m e o T2λ ficam para a versão seguinte, com a fase 2 do D38.
2. **Motivos:** (i) o T2 só existe por bacia e ano; não há regra nem código para o pixel; (ii) aplicado só nas pontas, ele deixaria um degrau em 1979/1980 e em 2019/2020. O tamanho só foi medido nos anos hidrológicos de 2019/20 a 2024/25: a mediana, entre as bacias, da evapotranspiração real média anual passa de 903 para 1.155 mm no Atlântico Nordeste ocidental (+252 mm, +28%, 25 bacias), de 852 para 1.052 mm no Parnaíba (+200 mm, +23%, 9 bacias) e de 939 para 926 mm no Brasil (−13 mm, −1%, 441 bacias); (iii) o T2, testado fora da amostra, teve veto no Brasil contra o GLEAM (1981–2000 e 2001–2018) e contra o MOD16 (2001–2018).
3. **Custo:** perde-se a melhora do balanço nas pontas: |viés| de 10,7% para 4,7% em 1961–1979 e de 11,2% para 5,5% em 2020–2025 (anos hidrológicos de 2019/20 a 2024/25).
4. O corte da evapotranspiração real na de referência, só em 2026, não muda.
5. **Regra 5, desvio declarado:** os resultados do T2 já tinham sido vistos (V4 do D14; D38 §1, 12/12/2026), e nos dois períodos a regra deu "executar". O T2 sai da primeira gravação porque não existe no pixel e deixaria degraus na série, e não por reprovação. Nenhuma margem, classe ou regra muda.

**Não muda:** as linhas acima desta nota, salvo no ponto que ela diz, as margens e as sementes. Nada aqui é o "pode gravar" do V2.

## Nota datada de 24/12/2026: as 8 bandas de solo, água e superfície da primeira gravação (I-1, U-1, T-1, E-1 e R-1)
**Autorização do responsável:** o código único dele de 24/12/2026, 11:49:25 UTC (08h49 de Brasília), item 16: "i) As 8 bandas de solo, água e superfície: um módulo só (I-1); umidade do solo de 0 a 5 cm sem a correção U0b na primeira gravação (U-1; reabre a A2 e o item 3 da emenda de desvio); teto de porosidade fora, com aviso e contagem (T-1); evapotranspiração real cortada na de referência em 1961 a 2025, e a transpiração na real, com contagem e viés por região (E-1; reabre a escolha 6 de 13/12 e, na transpiração, a emenda 4, item 2, e o item 3 da Emenda de desvio do D38); R2A do D11 como já está escrito (R-1), agora só o código e o teste. Fica declarado na nota que os resultados destes itens já tinham sido vistos (desvio da regra 5)."

Acrescentada no fim do protocolo, sem apagar nenhuma linha acima; só entraram quatro marcas datadas no item 3 da Emenda de desvio.

1. **I-1, um módulo só.** O `pesquisa/sab_v2/agua_solo_v2.py` dá as 8 bandas à montagem do mês, com a leitura do SAB_V1 como ele é entregue nos pedidos.
2. **U-1. Reabre a A2 e o item 3 da Emenda de desvio.** A umidade volumétrica do solo de 0 a 5 cm fica sem a correção U0b na primeira gravação, com aviso.
3. **T-1.** O teto de porosidade fica fora. O valor não muda; saem a contagem, por região, dos dias acima da porosidade estimada, e o aviso.
4. **E-1. Reabre a escolha 6 de 13/12 e, na transpiração, a emenda 4, item 2, e o item 3 da Emenda de desvio.** Em 1961–2025, a evapotranspiração real é cortada na de referência entregue no V2 (já no passo gravado, de 0,01 mm), e a transpiração, na evapotranspiração real já cortada. Saem a contagem e o viés por região (depois − antes, em mm/dia e em %).
5. **R-1.** O escoamento subsuperficial segue o degrau 2 do D11, emenda 3 (R2A), como já está escrito. Agora só o código e o teste; rodar pede "pode" próprio. Se o R2A não passar na regra dele, vale o degrau 3: R2 no Brasil todo, com aviso.
6. **Sem mudança:** escoamento superficial pelo E3, contra a precipitação entregue no V2; temperatura do solo de 0 a 7 cm, temperatura da superfície e umidade do solo de 0 a 100 cm como são entregues, com aviso.
7. **Regra 5, desvio declarado:** os resultados destes itens já tinham sido vistos (D11, D13, D37 e o histórico). São escolhas do responsável, e não regra fixada às cegas. O R2A em si não rodou, e a regra dele é de 30/11.
8. **Leituras declaradas (⚠), para rever:** (1) onde a evapotranspiração real é negativa (orvalho), ela fica, e a transpiração vai a 0; (2) onde falta a evapotranspiração de referência, não há corte; (3) sem o ERA5-Land do dia ou sem o fator no pixel, o subsuperficial é o do SAB_V1; (4) as leituras do R2A estão na nota de hoje do PROTOCOLO_D11; (5) no escoamento superficial, o pixel sem nenhum dia do mês com o SAB_V1 e a precipitação do ERA5-Land sai sem dado, como no D9, e não com 0 mm; (6) na contagem, "Brasil" é a soma das regiões, sem o pixel sem região; (7) nem o módulo nem a montagem do mês cortam pela máscara do Brasil: fora dela, 6 bandas saem como o SAB_V1 entregar (com os cortes da E-1), o subsuperficial sai do ERA5-Land × fator, e o superficial, só onde houver precipitação do V2; se as bandas saem vazias ali, é ponto a decidir antes de gravar; (8) o limite do escoamento superficial pela precipitação vale antes do arredondamento: em casos raros, com a precipitação bem no meio do passo de 0,02 mm, o valor gravado pode ficar 0,02 mm acima dela. A leitura usa a grade do V2, que começa 1 pixel a oeste e 1 ao sul da grade do sab_pedido.
9. **O que falta antes de gravar:** os mapas da porosidade e da região na grade do V2; o mapa da aridez (precipitação ÷ evapotranspiração de referência, média de 1991–2020) e as séries por pixel das bacias, para ajustar e testar o R2A; e o ensaio de um mês com dado real, para medir o tempo. Cada leitura no Earth Engine pede "pode" próprio.
10. **Código e teste (escrito antes, só com dados inventados):** `agua_solo_v2.py` e `teste_agua_solo_v2.py`.

**Não muda:** as linhas acima desta nota, salvo nos pontos que ela diz, as margens e as sementes. Nada aqui é o "pode gravar" do V2.

## Nota datada de 25/12/2026: as 16 bandas do SAB_V2 saem vazias fora da máscara do Brasil (nº 456)
**Autorização do responsável:** o bloco único dele de 25/12/2026, 13:32:30 UTC (10h32 de Brasília), item 7: "As 16 bandas do V2 saem vazias fora da máscara do Brasil do D39 (já escolhido por mim no bloco de 14 itens)."

Na montagem do mês, o pixel fora da máscara do Brasil do D39 fica vazio nas 16 bandas, nas 8 da grade e nas 8 do ERA5-Land, antes da contagem da mínima maior que a máxima e da codificação. A montagem não roda sem a máscara. As contagens do AGUA_SOLO_CONTAGENS.csv são feitas antes da máscara: nelas, quando quem chama passa a região vazia (como o módulo pede), o pixel de fora sai à parte, em "sem região", e não entra no "Brasil".

**O que substitui:** a leitura (7) do item 8 da nota de 24/12/2026 (nº 415), que deixava este ponto a decidir. O módulo agua_solo_v2.py continua sem cortar; quem corta é a montagem.

**Não muda:** as contas dentro da máscara, os módulos da lista da QV-4, margens, classes e sementes. Nada aqui é o "pode gravar" do V2.

## Nota datada de 25/12/2026: a evapotranspiração real e a transpiração são cortadas uma vez só, na referência do SAB_V2 (nº 463)
**Autorização do responsável:** a lista dele de 4 consertos, 25/12/2026, 16:02:38 UTC (13h02 de Brasília), item 4: "Evapotranspiração real e transpiração: ler o SAB_V1 antes do corte da rotina dos pedidos e cortar só na evapotranspiração de referência do SAB_V2 (E-1)."

- As duas são lidas direto do SAB_V1, sem o corte que a rotina dos pedidos faz na evapotranspiração de referência do SAB_V1. O corte do E-1 (na de referência do V2; a transpiração na real) continua igual.
- **O que substitui:** a leitura "como é entregue" do módulo das 8 bandas (I-1), só nestas duas.
- ⚠ O efeito deve ser pequeno (dedução, não medida): o D1 achou 0 pixels-dia de 1961–2025 com a real acima da de referência no próprio SAB_V1.

**Não muda:** as outras 6 bandas, o SAB_V1, a rotina dos pedidos, as margens, as sementes e o sorteio gravado. Regra 5: a grade final ainda não foi feita com dado real. Nada aqui é o "pode gravar" do V2.

## Nota datada de 25/12/2026: conferência final de valores fisicamente impossíveis na montagem (nº 464)
**Autorização do responsável:** a lista dele de 4 consertos, 25/12/2026, 16:02:38 UTC (13h02 de Brasília), item 3: "Montagem do SAB_V2: conferência final que para e mostra os valores fisicamente impossíveis, sem corrigir nada sozinha." A primeira versão foi reprovada pelo revisor. Três pontos vêm do cartão dele de 25/12/2026, 18:02:18 UTC (15h02), "Refazer a conferência de valores impossíveis com limites mais folgados?", opção "Sim, refazer" (texto da opção: "Arredondo como no corte, solo até 0,9 m³/m³, sem máximo de 15 mm na evapotranspiração. Revisor antes de gravar; nada é disparado.").

- A montagem mensal confere cada dia, dentro da máscara, antes de codificar. Com qualquer valor impossível, o mês não sai, e a mensagem traz, por banda, quantos pixels-dia, o menor, o maior, o primeiro dia e o aceito. Nada é corrigido.
- Do cartão: a evapotranspiração real é comparada com a de referência já no passo gravado (0,01 mm), como no corte E-1; umidade volumétrica do solo de 0 a 0,9 m³/m³ (o teto do motor e da rotina dos pedidos); evapotranspiração de referência e real sem máximo, a real sem passar da de referência (onde falta a referência, não há essa comparação, como no E-1).
- ⚠ Os demais limites não estavam no texto dele nem no cartão; decididos pela recomendação (rever): precipitação 0 a 1.828,8 mm; temperatura máxima do ar −20 a 50 °C e mínima −20 a 40 °C; umidade relativa do ar 0 a 100%; velocidade do vento a 2 m 0 a 40 m/s (faixas físicas do D39, que lá valem para a estação); radiação solar 0 a 45 MJ/m²/dia; evapotranspiração real de −2 mm para cima; transpiração 0 a 12 mm; temperatura do solo −10 a 60 °C e da superfície −20 a 75 °C (faixa "plausível" do ESCALA_INTEIRO §3; o mínimo 0 da transpiração vem do "valor negativo" do D37 D1, porque o ESCALA diz −1 a 12). Escoamentos sem negativo; superficial até a precipitação, transpiração até a real (D37 D1); déficit de pressão de vapor até a pressão de saturação na maior temperatura do dia. Folga de meio passo da banda.
- ⚠ Não entra a mínima maior que a máxima: as duas do BR-DWGD ficam (nº 408).

**Não muda:** o que é gravado quando nada é impossível, as margens, as sementes e o sorteio gravado. Regra 5: a montagem nunca rodou com dado real. Nada aqui é o "pode gravar" do V2.

## Nota datada de 27/12/2026 (nº 527): limites da conferência final da montagem, revistos antes de qualquer resultado
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), que inclui os 9 pontos da auditoria e o código que falta. Fecha o ponto 1 da auditoria de 26/12 e a revisão dos limites que a nota do nº 464 marcou "recomendação (rever)". Recomendação do decisor-sab, seguida. Continua valendo: com qualquer valor impossível o mês não sai, e nada é corrigido.

**Regra 5, o que já foi visto:** nenhum erro da validação cruzada e nenhum valor da grade própria existem. Os extremos do SAB_V1 já publicados (K19 e K26) foram lidos.

1. **Déficit de pressão de vapor, limite físico:** de 0 até a pressão de saturação do vapor (FAO-56, eq. 11) na maior temperatura do ar do dia. Se falta a mínima, vale a máxima; se falta a máxima, vale só o teto fixo de 12,34 kPa, a saturação a 50 °C, que vale sempre.
2. **Déficit de pressão de vapor, conferência da conta (só na montagem):** no pixel em que ele, as temperaturas máxima e mínima do ar e a umidade relativa do ar vêm da mesma fonte, tem de ser igual à conta da FAO-56 com essas bandas, com folga de 0,0005 kPa. Valor de um lado e vazio do outro também para. Onde as fontes se misturam (ET-1), vale só o item 1. Sem a fonte de cada pixel, a montagem para.
3. **Transpiração da vegetação:** deixa de ter o máximo fixo de 12 mm; vai de 0 até a evapotranspiração real, que não passa da de referência.
4. **Confirmados, sem mudar:** precipitação, temperaturas do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar de 0 a 45 MJ/m²/dia (acima do maior valor no topo da atmosfera no Brasil, 44,3), temperaturas do solo e da superfície, evapotranspiração real a partir de −2 mm e escoamentos. A umidade volumétrica do solo até 0,9 m³/m³ e a evapotranspiração sem máximo são do cartão dele (nº 464).
5. Os itens 1 e 3 valem também na comparação SAB_V1 × SAB_V2 (nº 491; nota no protocolo dela). O item 2, não: o SAB_V1 usa outra equação de saturação.
6. **Código:** `montagem_v2.py` e `juntar_tudo_v2.py`; testes em `teste_montagem_v2.py`, `teste_juntar_tudo_v2.py`, `teste_agua_solo_v2.py` e `teste_gravar_v2_ee.py`. Nenhum módulo da conta muda (`conta_sha` igual). Só dados inventados.

Nada aqui é o "pode gravar" do V2.

## Nota datada de 02/01/2027 (nº 589): medir o corte da evapotranspiração real antes de decidir o limite (E-1)
**Autorização do responsável:** resposta dele no cartão de 02/01/2027, 11:10:55 UTC (08h10 de Brasília), "Medir quanto a evapotranspiração real foi cortada antes de decidir o limite?": "Medir e depois decidir" (texto da opção: "Uma leitura só no Earth Engine, sem gravar nada, depois da validação cruzada. Você decide com o número em mm.").

**Por que:** o histórico do SAB_V1 foi gravado já cortado na de referência do BR-DWGD (motor mestre V1.0, l.221). Por isso o "0 pixels-dia acima" do D1 não mostra o tamanho do corte, e a dedução do nº 463 ("o efeito deve ser pequeno") não se sustenta nessa prova. A FAO-56 admite valores acima da de referência (coeficiente da cultura acima de 1). O V2 lê o SAB_V1, então herda esse primeiro corte.

**Regra, escrita antes de ler (regra 5):**
1. Todos os pixels e dias de 1961 a 2025, na grade do SAB, só leitura. Entram os pixels-dia com as três bandas.
2. Sem corte: a evapotranspiração total do ERA5-Land diário (`total_evaporation_sum`), com o sinal trocado, em mm, mínimo 0 e interpolação bilinear, como no motor. Referência: a gravada no SAB_V1. Com corte: o menor dos dois.
3. Saem, por região e Brasil, em 1961–1980, 1981–2000, 2001–2025 e 1961–2025: a fração de pixels-dia cortados (diferença acima de 0,01 mm, o passo do SAB_V2; diferença menor não conta como corte), o valor com e sem corte e a diferença em mm/ano e em %. Média por pixel-dia, sem peso de área, vezes 365,25.
4. Só leitura: a fração e os mm acima de 1,2 vez a de referência (o alto da faixa de 15 a 20% que a FAO-56 dá para culturas altas).
5. Conferência: o corte refeito tem de reproduzir o valor gravado, com diferença média em módulo de até 0,05 mm/dia em cada região e ano. Se não reproduzir, o quadro não serve para decidir antes de explicar.
6. Nenhuma régua decide: o responsável decide pelo quadro (D35). O quadro não diz qual valor é o verdadeiro; para isso há o GLEAM (modelo, `pesquisa/resultados_d37/T5.md`) e o balanço das bacias (`pesquisa/resultados_d14/`), já vistos.
7. Uma ida só, depois de a validação cruzada terminar e fora da janela do motor (22h50 a 01h00 de Brasília). Falha de rede ou de máquina: a regra 0d (corrigir e repetir uma vez).

**Já visto (regra 5):** D1, D14, T5 e a parte B dos métodos de 2026; e a K17 P2 de 03/12/2026 (`rotinas/resultados/k17/2026-12-03/`): o ERA5-Land de hoje não é idêntico ao da gravação; diferença média de 0,010 a 0,019 mm/dia em 8 dias. A tolerância de 0,05 não muda. Diferença de poucos mm/ano no quadro pode ser essa revisão. O tamanho do corte não foi visto.

**Código:** `pesquisa/corte_et/medir.py`, com `teste_medir.py` (só dados inventados) e `.github/workflows/corte_et.yml`.

**Não muda:** a E-1 (nº 415 e 463) vale até ele decidir. Nada aqui é o "pode gravar" do V2.
