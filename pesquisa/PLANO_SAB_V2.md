# Plano do SAB_V2: a base corrigida, montada em paralelo

**Autorizado pelo responsável em 30/11/2026.** Regra nova (substitui "o histórico 1961–2025 nunca é regravado"):

> **O histórico 1961–2025 do `SAB_V1` nunca é regravado** (fica como registro do que já foi entregue e citado).
> Até a troca, o motor continua gravando no V1 os dias novos (2026 provisório) e a previsão, como hoje; uma versão
> nova do motor para 2026 (ex.: V1.8) continua dependendo do "pode gravar" do responsável.
> **As correções aprovadas vão para um `SAB_V2`**, gravado em paralelo de 1961 até hoje, auditado antes de valer, e
> só depois, com o OK do responsável, o painel e os pedidos passam a ler o V2.

Condição do responsável: **"as correções devem ser analisadas em todas as variáveis e a auditoria também, pois não é
somente o escoamento que está com problemas."** Nenhuma variável fica fora sem motivo escrito.

## 1. Etapas
1. **Auditoria geral (etapa 0, todas as variáveis):** `pesquisa/auditoria_v2/auditoria_geral.py`: bruto (BR-DWGD e
   ERA5-Land sem calibração) × gravado (`SAB_V1`) × entregue (leitura do painel), nas 16 bandas e nas 3 derivadas, 300
   pontos, dia 15 de cada mês de 1961 a 2026, e os invariantes físicos no que é entregue. Mais a auditoria do
   escoamento (D9, etapa 0), mais detalhada nos pixels do TESTE-0015.
2. **Protocolos de correção, todos com regra fixada antes:** D9 (escoamento ≤ chuva), D10 (emendas e degraus, 19
   variáveis, todas as referências), D8 (previsão GFS, 14 variáveis), e os já aprovados (lista da seção 2).
3. **Montagem do V2:** o motor grava num asset novo (`SAB_V2`), com todas as correções aprovadas aplicadas na gravação
   e a leitura do painel reduzida ao mínimo. Gravado uma vez, com o pacote fechado, não a cada correção.
4. **Auditoria do V2 antes de valer:** a auditoria geral de novo (agora V2), K26 completa (1961 até a previsão), K17,
   K16 (painel = pedidos), e a comparação V1 × V2 variável por variável, por região e década, com cada diferença
   explicada por uma correção aprovada (diferença sem explicação = defeito).
5. **Troca:** com o OK do responsável, painel e pedidos leem o V2; dicionário, citação e `Versao_Algoritmo` mostram a
   versão. O V1 continua disponível.

## 2. As 19 variáveis: o que se sabe e o que vai ser analisado
| Variável | Problema conhecido | Correção | Situação |
|---|---|---|---|
| Chuva | 2026 (ERA5) −9,6% no Brasil (pior: NE, CO); 2021–2025 confirmada pelos pluviômetros (D1) | C3 (janela de 5 anos) | aprovada no teste; falta motor |
| Tmax, Tmin | Tmin 1961–70 com degrau contra 2 referências; salto na emenda GFS (+2,3 °C na máxima nacional) | D10; D8 | protocolos |
| UR, VPD | VPD 2001–10 e NE 1961–70 com degrau; VPD coerente com T e UR? | D10; auditoria geral | protocolo |
| Radiação | 2026 Norte +6% (estações); 2021–25 degrau contra 3 referências; Rs impossível (já vazio na leitura) | D6 ×0,941 Norte; D10 | aprovada (D6); protocolo |
| Vento | 2026 NE +23%; vento dos dias ERA5 subestimado (componentes médias); "previsível demais" na rodada 3; degraus no NE | D6 ×0,825 NE; "era_hora/variância"; D10 | aprovadas; protocolo |
| ETo | 2026 N +5,5%, NE +8,7%; 2001–10 Norte degrau | D6 ×0,928 / ×0,923; D10 | aprovada; protocolo |
| ET real, transpiração | ET real r = 0,47 com MOD16 (Norte 0,06); ET real ≤ ETo e transpiração ≤ ET real (hoje só na leitura) | D10 + invariantes no V2 | protocolo |
| Escoamento superficial | acima da chuva em 5–9% dos pixel-dias (1961–2025) e 0,5% em 2026 (auditoria geral); causa: fator SMAP (~50%), janela 12–12 UTC (~32%), fonte (~16%) | **D9 → E3 (coef. do SAB × chuva)**: KGE 0,31 → 0,35, r 0,73 → 0,79, enxurrada −5% no total | **aprovado pela regra (30/11)**; D9-B (30/11): k ≥ 0,8 em só 0,55% dos pixel-meses, 72% deles em mês encharcado e 11% em seco/normal → **o E3 fica** (faixa intermediária da regra; decisão confirmada com o responsável); D12 ajusta o nível |
| Escoamento subsuperficial | o gravado é ~9% do ERA5-Land (fator SMAP 0,08–0,10); total 35% abaixo dos rios | **D11 → R2 (fator limitado a [0,5; 2])**: com o E3, total contra os rios KGE 0,35 → 0,44, viés −36% → −17%; subsuperficial ~2,3× o atual. Ressalva: piora no Nordeste ocidental e no Parnaíba (viés +95% e +33%) | **aprovado pela regra (30/11)**; ressalva regional vai à auditoria do V2 |
| Chuva efetiva | herda o escoamento (zerada à força) | recalculada após o D9 | depende do D9 |
| Umidade do solo 0–5 / 0–100 cm | fator SMAP + teto: na previsão GFS a 0–5 cm fica travada no teto e a 0–100 cm não responde à chuva (TESTE-0015); o teto pode achatar o solo encharcado; calibração 2015–2025 aplicada a 1961–2014 | **D13**: auditoria (2.000 pixels, todos os dias 2024–2026, SMAP L3/L4, porosidade) → CDF matching × média-desvio × atual; balde da previsão sem travar | protocolo D13 rodando |
| Temperatura do solo / da folha | vazias na previsão; abaixo do GLDAS em 2026 no N e CO | D10; D8-c (módulo opcional) | protocolo |
| Amplitude, déficit | derivadas: recalculadas das corrigidas | automático | — |

**Escoamento treinado com a vazão dos rios (D12, `pesquisa/PROTOCOLO_D12_ESCOAMENTO_TREINADO.md`):** modelo que aprende o fator de correção mensal do escoamento (Brasil todo, por região hidrográfica e IBGE, mês, estação, década, umidade, tamanho e aridez), testado em bacias novas, regiões inteiras de fora e período novo; só substitui o E3 + R2 se melhorar sem piorar nenhuma região nem estação.

A auditoria geral pode achar problemas novos; cada um entra nesta tabela com protocolo próprio antes de corrigir.

**Auditoria geral (30/11, `pesquisa/auditoria_v2/AUDITORIA_GERAL.md`, 300 pontos, dia 15 de cada mês, 1961–2026):**
- o núcleo gravado (chuva, Tmax, Tmin, UR, ETo, radiação, vento, VPD) é **100% igual ao BR-DWGD** em todas as décadas
  de 1961–2025: nenhum defeito de gravação;
- das 17 regras físicas, **só uma falha: escoamento superficial > chuva** (8,8% em 1961–70 → 5,1% em 2021–25 → 0,5% em
  2026); ET real ≤ ETo, transpiração ≤ ET real, Tmin ≤ Tmax, UR, solo abaixo do teto, VPD coerente e derivadas: 0%;
- calibração de 2026 sobre o ERA5-Land bruto: Tmax +1,8 °C, Tmin −0,7 °C, vento ×1,10, chuva ×0,97, radiação ×0,97
  (o D6 conferiu contra as estações); umidade do solo −0,08 m³/m³ (calibração SMAP, de propósito);
- **novo:** escoamento subsuperficial ~9% do ERA5-Land → protocolo D11.

## 3. O que não muda
- Regra de decisão fixada antes de rodar, em todo protocolo.
- Toda conta do painel igual à dos pedidos (K16).
- Nada é gravado no Earth Engine sem o "pode gravar" do responsável; as auditorias são só leitura.

## Toda a parte histórica (30/11/2026, pedido do responsável)
"Preciso que faça em toda parte histórica também todas essas correções." **Todas as correções aprovadas valem de 1961
até hoje** no SAB_V2 (escoamento superficial E3, subsuperficial R2, umidade do solo D13, emendas D10, modelo do D12,
ajustes de 2026 e a previsão D8 nos dias futuros). E **cada uma tem de provar que funciona também no período antigo**,
não só onde há satélite ou rio recente:
- **Escoamento (D9, D11, D12):** vazão do CAMELS-BR em m³/s de 1961–1979 convertida para mm (365 das 512 bacias de
  avaliação com ≥ 5 anos; conversão conferida igual ao arquivo oficial): `pesquisa/escoamento/hist_escoamento.py`;
  regra: o método escolhido não pode ficar mais de 0,02 abaixo do atual no KGE, nem 5 pontos acima no |viés|, no Brasil
  e em cada região; se ficar, o caso vai ao responsável.
- **Umidade do solo (D13):** sem satélite antes de 2015; o método é calibrado em 2015–2020 e aplicado de 1961 em diante;
  teste histórico contra o GLDAS-2.0 (1961–2014) e o 2.1 (2000–2025), por década e região, e sem degrau em 2015 (D10).
- **Emendas e degraus (D10):** é o próprio teste do histórico (estações BDMEP 1961–2026, automáticas 2000–2026).
- **Auditoria do V2:** a auditoria geral, a K26 e a comparação V1 × V2 cobrem 1961 até hoje, década por década.

## Confirmação no censo (30/11/2026, pedido do responsável)
"Se os dados melhorarem, aumentar esse valor de pixels para outras regiões e verificar se realmente melhora ou não."
**Toda decisão tomada com amostra** (300 pontos da auditoria geral, 2.000 pixels do D9-B e do D13, 512 bacias) **é
confirmada num censo de TODOS os pixels entregues** (~70 mil), resumido por estado (27), região e grade de 0,5°, antes
de entrar no SAB_V2. O censo confere, em cada estado com ≥ 30 pixels:
1. as condições físicas obrigatórias (escoamento ≤ chuva; umidade sem travar, reagindo à chuva, abaixo da porosidade);
2. o tamanho da mudança que a correção faz (quanto ela tira ou põe de água, por mês e estado): mudança fora da faixa
   vista na amostra (p5–p95 dos estados da amostra) em algum estado → a decisão volta para análise daquele estado;
3. onde houver verdade de chão no estado (rios, SMAP, estações), que a melhora vista na amostra se repete.
Se o censo discordar da amostra em algum estado, o caso vai ao responsável antes do SAB_V2. O censo é refeito com o
SAB_V2 pronto (auditoria final, 1961 até hoje).

## Decisão de 30/11/2026, 08h: a V1.8 vai no pacote completo
O responsável decidiu **não gravar a V1.8 revista sozinha**: ela entra junto com as demais correções de 2026
(escoamento E3 + R2, umidade do solo D13 e o que mais for aprovado), numa gravação só, com uma simulação e as
auditorias do pacote inteiro. A simulação de 30/11 08h (sab-motor run 46405222961) fica como referência.

## Quadro de todos os protocolos de correção (30/11/2026)
| Protocolo | Variável | Situação |
|---|---|---|
| V1.8 revista | chuva, radiação N, vento NE, ETo, ET real ≤ ETo (2026) | aprovada nos testes; grava no pacote completo |
| D8 | previsão GFS, 14 variáveis | aprovado e congelado; resultado ~23–26/12 |
| D9 / D9-B | escoamento superficial (E3) | decidido; histórico 1961–1979 e censo rodando |
| D10 | degraus e emendas, 19 variáveis | protocolo; etapa 1 (estações) em andamento |
| D11 | escoamento subsuperficial (R2) | decidido; histórico e censo rodando |
| D12 | escoamento treinado com os rios | extração rodando |
| D13 | umidade do solo 0–5 e 0–100 cm | auditoria e censo rodando |
| **D14** | ET real e transpiração (balanço das bacias, GLEAM, MOD16) | protocolo fixado |
| **D15** | temperatura do solo e da folha (nível 2026 e previsão) | protocolo fixado |
| **D16** | vento "previsível demais" (artefato da rede?) | protocolo fixado |
| **D17** | extremos de chuva em 2026 | protocolo fixado |
| **D18** | UR e VPD da previsão × estações (veto do D8) | protocolo fixado; espera dados de dezembro do INMET |
| **D19** | RONI estimado nos meses sem CPC | protocolo fixado |
| **D20** | o mesmo "dia" (12–12 UTC) para todas as variáveis | protocolo fixado |
| **D21** | chuva de 2026 juntada aos pluviômetros da ANA, dia a dia | protocolo fixado |
| **D22** | balanço hídrico fechado (chuva = ET + escoamentos + água do solo) | protocolo fixado; etapa A usa os dados do D12 |
| (próximos) | correção pela altitude; conferência diária de picos isolados; faixa de incerteza; previsão por conjunto (GEFS) | a abrir |

## Regra: só limites físicos (30/11/2026, decisão do responsável)
"Como limitar algo climático e físico?" No SAB_V2 **nenhuma variável física tem limite estatístico arbitrário**; só
limites físicos: escoamento superficial ≤ chuva do dia; umidade do solo ≤ porosidade (textura do solo); ET real ≤ ETo;
transpiração ≤ ET real; radiação ≤ céu claro (e ≥ 3% do topo da atmosfera); UR entre 0 e 100; Tmin ≤ Tmax. Fatores de
calibração (razões entre modelos) só podem ter limite se o limite for justificado por uma régua independente (rios,
satélite, estações) e testado em sensibilidade; o preferido é aprender a correção da verdade de chão (D12, D14).
Consequência imediata: o fator limitado do D11 (R2, [0,5; 2]) fica como passo intermediário até o D12, com o teste de
sensibilidade abaixo; o teto estatístico da umidade sai (D13, emenda 2).

## Teste histórico 1961–1979 (30/11/2026): resultado
E3 melhora o Brasil (KGE 0,26 → 0,30) com alertas pequenos no Atlântico Sul (|viés| +6) e Tocantins-Araguaia (KGE −0,03).
R2 melhora o Brasil (KGE 0,30 → 0,36; viés −39% → −19%) mas **piora no semiárido** (Parnaíba, São Francisco, Nordeste
ocidental), como em 1981–2018. Vai ao responsável antes do SAB_V2.

## Escoamento subsuperficial: escada de decisão (30/11/2026, decisão do responsável)
Sem divisas no mapa (literatura de regionalização: correção contínua pelas características físicas). Ordem: (1) D12;
(2) R2A, piso do fator contínuo pela aridez, ajustado em metade das bacias e testado na outra (D11, emenda 3);
(3) R2 igual no Brasil todo, com aviso no semiárido.

## Regra: sempre o período mais longo disponível (30/11/2026, cobrança do responsável)
"Já não foi decidido que quanto mais robusto melhor, indiferente se irá demorar?" Todo teste usa **o período mais
longo em que a referência existe**, não uma janela curta por conveniência; o custo e o tempo são relatados, não decidem.
Janela curta só onde a própria referência é curta (SMAP desde 2015, MODIS desde 2000/2002, GRACE desde 2002, INMET
automáticas desde 2000), e isso é dito. Emendas nos protocolos D15, D17, D20 e D21 (30/11).
