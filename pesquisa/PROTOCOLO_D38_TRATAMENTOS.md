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
4. Fase 2: §4, §5 e §6, cada um com emenda e teste sintético antes.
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
