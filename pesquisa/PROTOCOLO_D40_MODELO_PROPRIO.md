# D40: modelo próprio de água e energia (fase 2 do SAB_V2 base própria), rascunho registrado em 11/12/2026

**Situação:** RASCUNHO REGISTRADO. **Nada roda.** Os itens marcados **PROPOSTA** não estão fixados e só valem
depois de aceitos em emenda datada, antes de olhar qualquer dado. O D40 depende de:
- a fase 1 aprovada (D39, emenda 2, item 3);
- a aprovação na rodada única de decisões (B17, item do D40 no `registro/SAB_V2_DECISOES.md`);
- para gravar: o B9 (formato e cota do `clima-492922`) e o "pode gravar".

**Palavras do responsável:**
- "Pode pedir o rascunho" (11/12, 11h49): pesquisa dos modelos, mapas e referências e rascunho deste protocolo.
- "Pode registrar o d40" (11/12, 12h29): registro deste texto como rascunho.

**Pesquisa de apoio (só leitura, fora do repositório):** documento "Fase 2 do SAB_V2: modelos, mapas e rascunho do
protocolo D40" (claude.ai, conta principal), com a comparação dos modelos, a forçante, os mapas, as referências e a
conferência das fontes. Cada número citado aqui está lá com a fonte (DOI ou página) e com a marca "lido" ou
"não confirmado".

## §0. Pedido e base
Emenda 2 do D39, item 3: as 11 variáveis de solo, água e superfície passam a sair de um modelo próprio de balanço de
água e energia, forçado pela grade da fase 1, com protocolo próprio registrado antes de olhar qualquer dado.

Regras herdadas:
- D38 §1, com as emendas 1, 3 e 4 (item 10: blocos de 2°, Holm, estações suspeitas, regras físicas do D1 e balanço,
  degraus no tempo do D28 e nas divisas do D26);
- D39 §5 (tratamento individual onde piorar);
- padrão de nomes de 11/12/2026 (`registro/PADRAO_NOMES_SAB_V2.md`).

**Por que balanço de energia:** a temperatura do solo de 0–7 cm e a temperatura da superfície não saem de um balanço
só de água (Thornthwaite–Mather, MGB). Só um modelo com balanço de energia entrega as 11 variáveis.

## §1. Objetivo
1. Produzir, de 1961 a 2026 e a 0,1°, as 8 bandas guardadas:
   - θ de 0–5 cm e θ de 0–100 cm;
   - ETr e transpiração da vegetação;
   - Qs e Qsb;
   - temperatura do solo de 0–7 cm e temperatura da superfície.

   P − Qs, Q = Qs + Qsb e ETo − ETr são calculados na exportação, com a P e a ETo da grade da fase 1.
2. Substituir o ERA5-Land calibrado só onde o modelo melhorar ou não for inferior (§9). Onde piorar, fica o
   ERA5-Land calibrado com aviso (§10).
3. O aviso de "duas origens" de P − Qs e ETo − ETr (emenda 2 do D39, item 2) cai nos pixels em que as duas parcelas
   vierem do modelo.

## §2. Fixado antes de ver qualquer dado
1. Modelo, reserva e opções de física (§3).
2. Cadeia da forçante e fórmulas (§4).
3. Mapas e ordem de agregação (§5).
4. Divisões de calibração e conferência, com a semente (§6).
5. Referências por variável, com o papel de cada uma (§7).
6. Métricas, margens, regra e famílias de Holm (§8–§9).
7. Sensibilidade (§11).
8. Linha de base comparada: as 8 bandas do ERA5-Land calibrado aprovadas para o SAB_V2 na rodada única (emenda 2 do
   D39, item 2; emenda 4 do D38, itens 5, 8, 9 e 12). Elas são identificadas pelo SHA-256 do manifesto e congeladas
   antes do inventário do §6.1 e do sorteio do §6.3. Sem essa aprovação, nada do D40 roda.
9. Qualquer mudança depois é emenda datada, com o motivo e o aviso "escrita depois de ver X" (regra 5).

## §3. Modelo e reserva
1. **Principal:** Noah-MP v5 (repositório NCAR/noahmp), modo HRLDAS, versão congelada pelo hash do commit. Motivo: código
   público, melhor dos três modelos contra 21 torres no Brasil (SALDAS-2; de Ávila et al., 2023) e camadas
   configuráveis.
2. Antes do teste sintético, ler e registrar o arquivo de licença do repositório (hoje não confirmado).
3. **Camadas (PROPOSTA):**
   - 0–5, 5–7, 7–28, 28–100 e 100–200 cm;
   - coluna até a profundidade radicular onde o mapa de raízes passar de 2 m.

   Alternativa fixada agora, se a camada de 2 cm falhar no teste sintético: camadas de 5 cm no topo, com a temperatura
   de 0–7 cm = (5·T₁ + 2·T₂)/7.
4. **Opções de física:** uma única combinação, escolhida só nas bacias de escolha (§6), entre no máximo 3 combinações
   listadas antes da escolha, incluindo a de aquífero não confinado.
5. **Reserva técnica:** VIC 5 em modo de energia (GPL-2). Entra só por falha técnica (licença, teste sintético, custo
   acima do limite do §13), nunca por desempenho.
6. **Reserva por pixel:** o ERA5-Land calibrado (§10).
7. **Fora:** ecLand/HTESSEL (licença aberta não verificada e mesma física da linha de base), Thornthwaite–Mather e MGB
   (sem as duas temperaturas e sem θ por camada).

## §4. Forçante (só a grade da fase 1, altitude e fórmulas fechadas)
1. **Passo:** 1 h (**PROPOSTA**; 3 h só se o piloto mostrar custo proibitivo).
2. **Temperatura:** MetSim (Bennett et al., 2020), de Tmin no nascer do sol a Tmax por polinômios de Hermite. Hora da
   máxima por região, tirada das automáticas que entram na grade da fase 1 (nunca da rede guardada, D39 §3, passo 6).
3. **Rs:** geometria solar com transmissividade diária constante.
4. **Vento:** u₂ constante no dia, levado à altura do modelo pelo perfil logarítmico do FAO-56.
5. **Umidade:**
   - ea = e°médio − DPV, com e°médio = média de es(Tmax) e es(Tmin) (FAO-56, eq. 12), como no padrão de nomes;
     a equação de es segue a pendência 5 do padrão (decisão própria);
   - ea constante no dia e limitada por es(T horária);
   - q = 0,622·ea/(pₐ − 0,378·ea).
6. **Pressão atmosférica (pₐ, para não confundir com P, a precipitação):** FAO-56, eq. 7, pela altitude:
   pₐ = 101,3·[(293 − 0,0065z)/293]^5,26 kPa.
7. **Onda longa incidente:**
   - fórmula: σ·Ta⁴·[clf + (1 − clf)·ε_claro], com ε_claro de Brutsaert (1975);
   - nebulosidade: clf = 1 − Rs/Rso, com Rso pela eq. 37 do FAO-56;
   - erro conhecido: RMSE de 17 a 26 W m⁻² na torre K34, em Manaus (Andrade et al., 2021).
8. **Precipitação:** núcleo triangular do MetSim, com duração e hora de pico climatológicas por célula. Os dois
   valores saem das automáticas do INMET de 2000–2025 que entram na grade da fase 1 (sem a rede guardada),
   interpolados e congelados.
9. **Proibido:** reanálise, satélite ou produto de modelo em qualquer forçante.
   - Se a fase 1 tiver aprovado banda com covariável do ERA5-Land (D39 §3, passo 5) ou precipitação por satélite
     (D39, emenda 1), o período e a região afetados recebem o aviso "forçante não independente do ERA5-Land".
   - Nesse período e região, a conferência vale só como sensibilidade.
   - Calibrar os coeficientes da onda longa contra reanálise também é proibido. Contra as torres do LBA é permitido
     só nas torres sorteadas para escolha (**PROPOSTA:** metade, com a semente do §6.3); o §4.10 e o §7.4 usam as
     outras.
10. **Conferência da forçante:** feita antes do modelo e só relatada.
    - Temperatura, UR e pressão horárias contra as automáticas da rede guardada.
    - Onda longa contra as torres com radiômetro (K34 e outras) que não foram usadas na calibração do item 9.
11. **Resolução (PROPOSTA):** banda da fase 1 a 0,05° (emenda 1 do D39) entra agregada a 0,1° pela média das 4
    células, antes da desagregação horária.

## §5. Mapas (todos de terceiros, com a licença na ficha de cada fonte)
1. **Textura até 100 cm:** MapBiomas Solo Coleção 3 (CC-BY).
   - Densidade do solo, carbono e a camada de 100–200 cm: SoilGrids 2.0 (licença a conferir).
2. **Função de pedotransferência:** Tomasella et al. (2000) ou a do HYBRAS.
   - Escolhida nos perfis do HYBRAS, nunca nas conferências.
   - Aplicada na resolução nativa e só depois agregada a 0,1°: média aritmética para θs e θr, geométrica para Ksat
     e α.
3. **Cobertura da terra:** frações da MapBiomas Coleção 11 por célula em 1985–2025.
   - 1961–1984: reconstrução para trás com a variação do LUH2/HYDE.
   - 2026 repete 2025.
4. **IAF:** GLOBMAP v3 de 1981 em diante, com a costura AVHRR/MODIS conferida por célula. Antes de 1981:
   climatologia de 1982–2000 por classe e célula, escalada pela cobertura reconstruída.
5. **Raízes:** Fan et al. (2017) na vegetação nativa e valores por classe nas classes de uso.
6. **Profundidade e pedregosidade:** MapBiomas Solo.
7. **Texto do dicionário:** "parâmetros de terceiros (lista); forçante só de estações".

## §6. Calibração × conferência (sem vazamento)
1. **Inventário prévio** dos dados que treinaram cada banda calibrada da linha de base (M2r, M7reg, E3/R2, T2 e
   variantes, U0b/U0bc e o fator do SMAP L4 do U0): bacias, anos, pontos e células, por código e com SHA-256.
2. **Bacias do CAMELS-BR agrupadas por aninhamento:** bacia que contém outra, ou está contida nela, fica no mesmo
   grupo.
3. **Sorteio:** os grupos são divididos por região hidrográfica, metade para escolha e metade para conferência, com a
   semente **20261212 (PROPOSTA)**.
4. **Os grupos do D12 (semente 20261130) não são reaproveitados**, porque não dizem se bacias aninhadas ficam juntas.
   Bacia de conferência que o M2r ou o T2 já usaram sai da decisão daquela variável e é relatada como "conferência
   já vista".
   - **PROPOSTA:** o M2 final e o T2 foram treinados com todas as bacias (D12 e D14). Se, depois dessa retirada, uma
     variável ficar com menos de 10 bacias decisivas no Brasil num período, ela decide com todas as bacias de
     conferência, com o aviso "conferência já vista" (como no item 13 da emenda 4 do D38).
5. **Calibração:** no máximo 5 multiplicadores de parâmetros por região, listados antes (Ksat, expoente de
   escoamento, profundidade radicular e outros). Só nas bacias de escolha e em 1981–2009.
6. **Conferência:**
   - nas bacias de conferência, nos quatro períodos;
   - nas bacias de escolha, só 2010–2025 e só como sensibilidade.
7. **Receitas de pós-ajuste da linha de base** (por exemplo, o U0b) podem ser aplicadas ao modelo, ajustadas só no
   lado de escolha. A decisão compara o modelo com a receita contra a linha de base. O modelo sem a receita vai como
   sensibilidade.
8. CEMADEN e torres não entram na calibração (exceto a onda longa do §4.9). As células do SMAP entram só pela
   receita do item 7, no lado de escolha (**PROPOSTA:** a metade de escolha do U0b, 2024–2025, D35); a decisão do θ
   usa os outros anos.

## §7. Referências por variável
A linha de base pode chegar à rodada única com ajustes que já usaram estas referências:
- vazão: M2r nas bacias; M7reg na grade, hoje só no SAB_SIM e com a entrada pendente; E3 e R2 escolhidos contra a
  vazão do CAMELS-BR no D9 e no D11;
- balanço das bacias: T2, com o tratamento individual T2m/T2λ (emenda 4 do D38, item 5);
- SMAP L3 no θ de 0–5 cm: U0b, e U0bc no Norte e no muito úmido (emenda 4 do D38, item 8);
- SMAP L4 no θ de 0–5 cm e de 0–100 cm: fator mensal do U0 (D13 §1).

Contra essas referências ela joga em casa; por isso as decisivas são unidades e anos que nenhuma calibração viu.

1. **Q:** vazão nas bacias de conferência, mensal (principal) e diária (secundária), com roteamento acima de
   10.000 km² (**PROPOSTA**).
2. **Qs e Qsb:** escoamento de base de Lyne-Hollick (α = 0,925, 3 passagens, só trechos contínuos ≥ 30 dias e mês
   com ≥ 25 dias, como no B5 do D37, emenda 6, item 3).
3. **P − Qs:** só a regra física (P − Qs ≥ 0 em 100% dos pares) e a decisão do Qs.
4. **ETr:**
   - torres (principal);
   - balanço das bacias de conferência com duas precipitações: a da grade e uma independente dela, informada.
5. **Transpiração:** sem referência independente. **Decisão do responsável** entre:
   - (a) seguir a ETr, com transpiração ≤ ETr e a razão transpiração/ETr conferida nas torres;
   - (b) ficar o ERA5-Land calibrado.
6. **θ de 0–5 cm:**
   - CEMADEN (principal);
   - SMAP L3 só em r, r das anomalias e ubRMSE. O |viés| contra o SMAP L3 não decide, porque o θ de 0–5 cm da
     linha de base foi ajustado a ele.
7. **θ de 0–100 cm:** CEMADEN, em anomalias padronizadas.
   - **PROPOSTA:** sem acesso ao CEMADEN sem contornar bloqueio (regra 4; pedido ainda pendente), o θ de 0–5 cm
     decide só pelo SMAP L3 (r, r das anomalias e ubRMSE) e o θ de 0–100 cm segue o §9.8.
8. **Temperatura da superfície:** MODIS (MOD11/MOD21), de dia e de noite, no horário da passagem e com a mesma
   máscara de nuvem.
9. **Temperatura do solo de 0–7 cm:** geotermômetros do INMET ou perfis das torres, se existirem. Se não existirem,
   a mesma decisão do item 5.
10. **ETo − ETr:** segue a ETr. A regra física "déficit ≥ 0" do D1 vai bater no modelo, que pode dar ETr maior que
    ETo em floresta, e precisa de **decisão própria**. Hoje vale a ETr ≤ ETo em 2026 (A2 do
    `registro/SAB_V2_DECISOES.md`), e o D1 conta a ETr > ETo como quebra (D37, emenda 6, item 4).
11. **Excluídas da decisão** (só comparação):
    - SMAP L4, que ajustou o θ de 0–5 cm e de 0–100 cm da linha de base;
    - GLEAM 4.3a e 4.3b, porque o vento vem do ERA5 (`pesquisa/resultados_d37/GLEAM_DOCS.md`, l.68). Diferença
      declarada: na emenda 2 do D38 o T4 conta como veto da ETr; no D40 o GLEAM não decide;
    - MOD16: só comparação (**PROPOSTA**);
    - GLDAS e MERRA-2.
12. **Conferências já vistas no D37** (emenda 2 do D39, item 3; como no item 13 da emenda 4 do D38):
    - vazão do CAMELS-BR e da ANA 2019–2025 (D12, D24, M2r);
    - balanço das bacias (T2/T3);
    - GLEAM e MOD16 (T4, T5);
    - SMAP L3, SMAP L4 e GLDAS (U1–U4);
    - MODIS e GLDAS 2.1 nas temperaturas (S1/S2);
    - escoamento de base de Lyne-Hollick nos grupos 5–9 em 2001–2018 (B5 do D37).

    Unidade e ano já vistos entram com o aviso "conferência já vista". O D37 listou o CEMADEN e as torres só como
    fontes; o inventário do §6.1 confere se foram usados.

## §8. Métricas e margens
1. **Já fixadas no projeto:**
   - |viés| 3 pontos;
   - KGE 0,05; NSE 0,05; r 0,02;
   - MAE e RMSE 5% do valor atual;
   - θ: |viés| e ubRMSE de 0,005 m³ m⁻³ (emenda 1 do D38, item 2);
   - r das anomalias 0,02 (emenda 1 do D38, item 1).
2. **Métrica principal (PROPOSTA; o D38 §1.1 usa o |viés|):**
   - Q: KGE mensal (como no D12), com r, α e β relatados;
   - ETr: |viés| %;
   - θ: ubRMSE (como no D13 §4);
   - temperaturas: |viés|.

   O |viés| segue em todas, com veto (§9.4).
3. **PROPOSTA:** margem de 0,5 °C para o |viés| das duas temperaturas; o ubRMSE delas usa 5% do valor atual, como
   o MAE e o RMSE do D38 §1.2 (extensão, também PROPOSTA).
4. **Unidades:** m³ m⁻³, mm d⁻¹, °C e W m⁻², com o valor e a diferença em cada quadro.

## §9. Regra de decisão (D38 §1, por variável × região × período)
Os períodos são 1961–1980, 1981–2000, 2001–2025 e 2026.

1. **Melhora:** IC 95% inteiro do lado bom e p de Holm < 0,05.
2. **Não inferior:** estimativa do lado bom e limite ruim do IC abaixo da margem; entra com aviso.
3. **Veto:** piora acima da margem, IC inteiro do lado ruim e p de Holm < 0,05. Vai ao tratamento individual (§10).
4. Para entrar, nenhuma outra métrica do Brasil e nenhum estrato que decide pode ter veto.
5. **Estrato pequeno:** com menos de 10 unidades, segue o clima e depois o Brasil (emenda 3 do D38).
6. **IC:** reamostragem em blocos de 2°, 2.000 sorteios, semente 20261211.
7. **Holm:** por família = variável × referência × período × métrica, sobre os estratos (emenda 4 do D38, item 10).
8. **PROPOSTA, período sem referência** (por exemplo, θ e temperaturas antes de 2000):
   - o modelo só entra se a decisão do período com referência for favorável e o D10 e o D28 não mostrarem degrau na
     emenda dos períodos (como no item 7 da emenda 4 do D38);
   - senão, fica o ERA5-Land calibrado, com aviso.
9. **Degraus:** D28 (no tempo) e D26 (nas divisas) em tudo o que muda a grade, inclusive na divisa entre pixels do
   modelo e pixels que ficam com o ERA5-Land calibrado (emenda 4 do D38, item 10).

## §10. Tratamento individual onde piorar
Na ordem do D39 §5:
1. ver a causa;
2. buscar mais dados;
3. trocar, só ali, o parâmetro, o mapa ou a opção de física, escolhido no lado de escolha;
4. testar de novo com a mesma regra.

Se ainda piorar, fica o ERA5-Land calibrado naquele estrato, com aviso e o ponto pendente.

## §11. Sensibilidade
São só informação. A decisão que mudar com uma delas é marcada.
- margens × 0,5 e × 2;
- precipitação horária uniforme × triangular;
- onda longa de Brutsaert × Prata, e coeficientes originais × ajustados;
- cobertura antes de 1985 reconstruída × congelada em 1985;
- IAF do GLOBMAP × GLASS;
- pedotransferência de Tomasella × HYBRAS × Rosetta;
- raízes até 2 m × mapa de Fan;
- modelo sem a receita × com a receita;
- com e sem as estações suspeitas do D38 §3.

## §12. Teste sintético (antes de qualquer dado real)
1. **Fechamento do balanço de água** por célula e ano: P = ETr + Q + ΔS, com tolerância de 0,1 mm ano⁻¹
   (**PROPOSTA**).
2. **Fechamento do balanço de energia** por passo.
3. **Desagregação:** a média diária volta ao valor da grade.
4. **Unidades e nomes** do padrão.
5. **Regras físicas:** Qs ≤ P, Q ≥ 0, transpiração ≤ ETr, θ entre θr e θs.
6. **Decisor:** dados plantados com melhora, empate e piora conhecidos. O código recupera os três rótulos.
7. **Estabilidade** da camada de 2 cm.

## §13. Piloto de custo (antes da rodada completa)
1. **Blocos:** 2° × 2° em seis biomas (Amazônia, Cerrado, Caatinga, Mata Atlântica, Pampa e Pantanal), em
   2015–2019, mais o aquecimento do modelo.
2. **O que medir:** tempo de relógio por célula-ano, memória, fração de E/S e espaço da forçante.
3. **Extrapolação:** para as 70.982 células com valor no SAB_V1 (`pesquisa/K26_RECOMENDACOES.md`, linha H) × 66
   anos.
4. **Limite da reserva técnica:** o limite de custo que aciona a reserva (§3.5) é fixado antes do piloto, com
   "pode" próprio.
5. **Forçante horária:** gerada na memória, por bloco, e não guardada. Guardada, ocuparia cerca de 360 GB por
   variável (cálculo próprio).

## §14. Armazenamento
Mesmos números do D39, emenda 1, item 5 (float32, sem compressão, 394 × 394 células, 24.106 dias):
- cerca de 15 GB por banda;
- as 8 bandas da fase 2 somam cerca de 120 GB;
- em inteiro de 16 bits com fator de escala, cerca da metade.

Formato e cota do `clima-492922` seguem no B9. A cota não foi conferida.

## §15. Cada passo com "pode" próprio
1. Registrar este protocolo (feito como rascunho em 11/12/2026).
2. Baixar mapas e referências, com a ficha de cada fonte (licença e SHA-256).
3. Inventário do §6.1 e sorteio do §6.3.
4. Emendas com os números marcados PROPOSTA.
5. Teste sintético.
6. Piloto.
7. Código, com teste antes e revisão antes do commit.
8. Rodada completa por partes na fila do GitHub, fora do Earth Engine.
9. Quadro de decisão.
10. Gravação, só com o "pode gravar".

## §16. Pendências que o responsável decide antes de valer
1. Referência da transpiração (§7.5).
2. Referência da temperatura do solo de 0–7 cm (§7.9).
3. A regra física "déficit ≥ 0" do D1 com o modelo (§7.10).
4. Números marcados PROPOSTA:
   - camadas e passo de 1 h (§3.3 e §4.1);
   - semente 20261212 (§6.3);
   - roteamento acima de 10.000 km² (§7.1);
   - margem de 0,5 °C (§8.3);
   - regra do período sem referência (§9.8);
   - tolerância de 0,1 mm ano⁻¹ (§12.1);
   - menos de 10 bacias decisivas (§6.4);
   - lado de escolha do SMAP (§6.8);
   - torres de escolha da onda longa (§4.9);
   - agregação da fase 1 a 0,05° (§4.11);
   - métrica principal e extensão do ubRMSE das temperaturas (§8.2 e §8.3);
   - MOD16 só como comparação e θ sem CEMADEN (§7.11 e §7.7).
5. Limite de custo do piloto (§13.4).
6. Contra qual precipitação vale a E3 nos pixels que ficam com o ERA5-Land calibrado (emenda 2 do D39, item 4;
   decisão própria, fora do D40).

## Nota de auditoria (11/12/2026, ~14h17 de Brasília; nenhuma regra muda)
- §13, item 5: "cerca de 360 GB por variável" é o retângulo de 394 × 394 células (359 GB, float32, 24.106 dias ×
  24 h); só nas 70.982 células com valor (§13, item 3) seriam cerca de 164 GB.
- Onde o texto usa os símbolos `Tmax` e `Tmin` em texto corrido, leia temperatura máxima e mínima do ar (regra 6).

## Emenda 1 (23/12/2026, 21:09:55 UTC, 18h09 de Brasília, "pode" do responsável): textura do solo, condutividade hidráulica saturada e conferência com a base Ksat-SSIR-DB

**Aviso (regra 5): escrita depois de ver** os erros publicados do MapBiomas Solo (Tabela 7 do documento de método da Coleção 4) e as estatísticas publicadas da Ksat-SSIR-DB (Ottoni et al., 2025, p. 4 a 26, Tabelas 1, 2, 3 e 7, com as médias por uso da terra e a dispersão). TK-1 e MG-1 foram escritas sabendo dessa dispersão. Nenhum registro da base foi aberto e nenhum ponto foi comparado com os mapas.

**O que muda:** o §5, itens 1 e 2; o §7, com uma referência nova, a Ksat-SSIR-DB; e, só para este teste, o §8, item 2. Tudo só no que está escrito aqui. O resto do D40 fica igual. Nada roda com esta emenda: valem as dependências do D40 e o "pode" próprio de cada passo (§15).

1. **Textura (§5, item 1).** A Coleção 3 do MapBiomas Solo continua sendo a prevista. A Coleção 4 (beta) entra como concorrente, na versão identificada pelo nome do arquivo e pela data. Os RMSE publicados das duas não entram na decisão, porque as validações não são comparáveis: a Coleção 3 usou como preditoras as camadas de areia, silte e argila da Coleção 2, e a Coleção 4 deixou de usá-las.
2. **Função para a condutividade hidráulica saturada (Ksat; §5, item 2).** O §5, item 2, agrega a Ksat, mas não nomeia uma função que a calcule: Tomasella et al. (2000) dá só a retenção de água, e o artigo do HYBRAS avalia só funções de retenção. Candidatas, em lista fechada: (i) Saxton e Rawls (2006), que já está no código do Noah-MP; (ii) Ottoni et al. (2019), pela porosidade efetiva; (iii) Rosetta, já citada no §11. A candidata cuja equação não puder ser lida na fonte sai da lista, com registro, antes de abrir os dados. A escolha da função de retenção continua nos perfis do HYBRAS. **Diferença declarada do §5, item 2:** a função da Ksat é escolhida na Ksat-SSIR-DB, não no HYBRAS. As entradas que não são textura são iguais no item 10 e nas três aplicações do item 11: densidade e carbono do SoilGrids 2.0, e porosidade efetiva pela função de retenção já escolhida. A versão da Rosetta e o fator de carbono para matéria orgânica ficam como PROPOSTA, fixados em nota datada antes de abrir os valores.
3. **Base de medidas.** Ksat-SSIR-DB (Serviço Geológico do Brasil, arquivo 2024_v3). A base e os mapas entram com SHA-256 e ficha de fonte. Kslab (laboratório), Kfs (campo) e SSIR (taxa de infiltração básica) nunca são misturadas.
4. **Inventário antes dos valores.** Primeiro se abrem só estas colunas: identificação, fonte, coordenada e qualidade dela, profundidade e método. Saem do inventário a contagem de locais por região hidrográfica, bioma, profundidade e tipo de medida, e a lista de sobreposição do item 6. As colunas de Ksat, Kfs, SSIR e textura só são abertas depois do sorteio do item 7.
5. **Unidade.** A unidade é o local. Em cada local e intervalo de profundidade amostrado, a textura entra pela média aritmética e a condutividade pela média geométrica (média do log10). O mapa é levado ao intervalo da amostra, a partir das camadas de 10 cm do MapBiomas Solo, pela média ponderada pela espessura; a SSIR medida na superfície é casada com a camada de 0–10 cm. Amostra com limite inferior abaixo de 100 cm sai. Cada local pesa 1, dividido entre os seus intervalos.
6. **Sem vazamento.**
   - DV-1: sai da conferência todo local a até 1 km de uma amostra que treinou a Coleção 2, a 3 ou a 4 (conjuntos de treino do SoilData), ou que venha do mesmo trabalho e perfil de uma delas. Se faltar o conjunto de treino de alguma coleção, a conferência não roda sem emenda nova.
   - Local que também está no HYBRAS nunca entra na conferência. Em bloco de escolha, serve só à linha de controle do item 11, porque a função (ii) foi ajustada com amostras do HYBRAS.
7. **Sorteio.** Blocos de 2° inteiros, metade para escolha e metade para conferência, por região hidrográfica, com a semente 20261212, aceita aqui só para este sorteio. Só entram blocos com local elegível (itens 6 e 8). O bloco fica na região com mais locais; com número ímpar, o bloco a mais vai para a conferência. O sorteio é gravado com SHA-256 antes de abrir os valores.
8. **Coordenada, CO-1.** Na escolha e na conferência, decidem só os locais com a coordenada do trabalho original (campo de qualidade igual a 1). Os de coordenada estimada entram só como sensibilidade.
9. **Passo A, textura.** Nos locais de conferência, compara-se a textura medida com a da Coleção 3 e a da Coleção 4, nos mesmos locais e intervalos.
10. **Passo B, função.** No lado de escolha, a função da Ksat é escolhida com a textura medida, pelo menor ubRMSE do log10 da Kslab, e congelada.
11. **Passo C, condutividade.** Nos locais de conferência, a função congelada é aplicada à textura medida, à da Coleção 3 e à da Coleção 4. Linha de controle: a média geométrica da Kslab do lado de escolha, igual em todos os locais. Se nenhuma coleção tiver ubRMSE menor que o da linha de controle, com o IC 95% da diferença inteiro do lado bom, o relatório diz que o mapa de textura não mostrou melhorar a condutividade.
12. **Quem decide, TK-1.** A coleção é decidida pela textura (RMSE da argila e da areia); a Kslab tem veto. Kfs e SSIR só informam.
13. **Margens, MG-1.** RMSE e ubRMSE: 5% do valor atual; r: 0,02 (RMSE e r do D38 §1.2; ubRMSE por extensão, como no §8, item 3). O |viés| é relatado com o valor e não decide, porque, na Ksat, o §6, item 5, já prevê multiplicador regional e, na textura, o RMSE já inclui o viés. É uma diferença declarada do §8, item 2.
14. **Regra, EC-1.** A do §9, com a Coleção 3 como base: a Coleção 4 só entra se a argila e a areia forem, cada uma, "melhora" ou "não inferior" no Brasil, sem veto da argila, da areia, do silte nem da Kslab no Brasil e nos estratos que decidem (regiões e classes de clima do D38 §1.1, item 3; com menos de 10 locais, vale o §9, item 5). A escolha é uma só para o Brasil: sem misturar coleções por região e sem o §10. Senão, fica a Coleção 3. IC 95% por blocos de 2°, 2.000 sorteios, semente 20261211; Holm por família = variável × métrica, sobre os estratos. Com menos de 10 locais com textura na conferência, não há decisão e fica a Coleção 3, com aviso. Com menos de 10 locais com Kslab na escolha ou na conferência, ela não veta, com aviso. O relatório informa também o número de blocos de 2° de cada lado.
15. **Sensibilidade (só informação).** Mediana de 3 × 3 pixels no lugar do pixel do ponto; textura agregada a 0,1°; locais com coordenada estimada; DV-1 sem a distância de 1 km; margens × 0,5 e × 2.
16. **Passo D, efeito na infiltração.** Só no piloto do §13, com tudo igual e só a coleção mudando: diferença, em mm e em %, do escoamento superficial, da precipitação não escoada (P − Qs), do escoamento subsuperficial e, em m³ m⁻³ e em %, da umidade volumétrica do solo de 0–5 e de 0–100 cm. Só informa. O Qs continua decidido pela vazão (§7, item 2, e §9). O relatório diz quais das combinações listadas no §3, item 4, usam a Ksat na infiltração.
17. **Não decide:** o modelo e as opções de física (§3), a densidade do solo, o carbono e a camada de 100–200 cm (§5, item 1), a profundidade e a pedregosidade (§5, item 6) e o uso da terra na condutividade. A precipitação não escoada segue como índice não validado.
