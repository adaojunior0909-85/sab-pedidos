# BR-DWGD: como cada variável foi feita, segundo o autor (07/12/2026, revisto com os artigos)

**Fontes lidas por inteiro**, todas do autor (Alexandre C. Xavier, UFES, com Scanlon, King e Alves):
- [2016] Xavier, King e Scanlon, *Int. J. Climatol.* 36:2644–2659, doi 10.1002/joc.4518. Base 1980–2013, grade de 0,25°.
- [2022] Xavier, Scanlon, King e Alves, *Int. J. Climatol.* 42:8390–8404, doi 10.1002/joc.7731. Base 1961–2020, grade de 0,1°.
- [SUP] Material suplementar do artigo de 2022 (joc7731-sup-0001).
- [REL] Relatório técnico v_3.2.4 (17/04/2026, rascunho). Base 1961–2025.

## 1. Resposta curta

Todas as variáveis **são medidas em estações** e depois **interpoladas** para a grade. Nada vem de modelo ou satélite.

Há duas exceções parciais:
- **Radiação solar:** nas estações convencionais é **estimada pela insolação**.
- **Velocidade do vento a 2 m:** é **convertida da medição a 10 m**.

A **ETo é calculada** na grade, com as outras cinco variáveis já interpoladas.

| Variável | Como sai da estação | Fórmula / regra (fonte) | Interpolação escolhida (v_3.2.4) [REL] |
|---|---|---|---|
| Precipitação | **Medida** (pluviômetros) | Automáticas: soma das horas de **10 UTC do dia anterior a 10 UTC** [SUP] | ADW · R 0,648 · RMSE 8,28 mm |
| Temperatura máxima do ar | **Medida** | Automáticas: máximo das máximas horárias, 0–24 UTC [SUP] | IDW + altitude · R 0,947 · RMSE 1,53 °C |
| Temperatura mínima do ar | **Medida** | Automáticas: mínimo das mínimas horárias, 0–24 UTC [SUP] | ADW + altitude · R 0,938 · RMSE 1,57 °C |
| Umidade relativa do ar | **Medida** (média do dia) | Automáticas: média horária, 0–24 UTC [SUP] | ADW · R 0,864 · RMSE 6,90 % |
| Radiação solar | Automáticas: **medida** (soma horária 0–24 UTC). Convencionais: **estimada pela insolação** | **Rs = (0,25 + 0,50·n/N)·Ra** (Angström; Ra e N pela FAO-56) [2016] | ADW · R 0,875 · RMSE 2,81 MJ/m² |
| Velocidade do vento a 2 m | **Medida a 10 m e convertida** | **u2 = 0,75 × u10** (FAO-56); automáticas: média horária 0–24 UTC [SUP] | ADW · R 0,548 · RMSE 0,85 m/s (a pior) |
| Evapotranspiração de referência (ETo) | **Calculada** | FAO-56 na grade; G = 0; T = (Tmax+Tmin)/2; ea pela umidade relativa média; albedo 0,23 [SUP][REL] | não é interpolada |

O artigo de 2016 calculava a ETo **na estação** e depois interpolava. A partir de 2022 ela é calculada **na grade** [2016][SUP].

## 2. Dados e estações

**Órgãos**
- 2016: INMET, ANA e DAEE-SP. Só o INMET mede as variáveis de tempo; a ANA e o DAEE fornecem só precipitação [2016].
- 2022: ANA e INMET, pelas APIs [2022].
- v_3.2.4: inclui também SPÁGUAS, SUDENE, IAT-PR, FUNCEME, DNOCS, AESA, EMPARN, COPEL e outros [REL].

**Quantidade de estações**

| Base | Pluviômetros | Estações meteorológicas |
|---|---|---|
| 2016 | 3.625 | 735 |
| 2022 | 11.473 | 1.252 (642 manuais + 610 automáticas) |
| v_3.2.4 | 15.116 (11.632 manuais + 3.484 automáticas: 2.876 ANA e 608 INMET) | — |

**Linha do tempo das estações** [2022]
- Até 2003, predominavam as manuais, com 200 a 400 estações de temperatura.
- As automáticas cresceram rápido entre 2003 e 2008.
- Hoje são mais de 600.

**Falhas conhecidas** [2016]
- As bacias do **Atlântico Sul e do Uruguai ficaram sem nenhuma estação meteorológica em 1986, 1987 e 1990**.
- No início dos anos 1990 houve queda no número de estações.

**Amazônia** [2022]
- Em 1961–1980 havia 1 pluviômetro a cada ≈150.000 km², e em geral nenhum num raio de 200 km.
- Em 1991–2020, 1 a cada ≈7.600 km².

**Fim da série**
- 2019–2020 têm poucos dados, porque os órgãos ainda não os tinham publicado [2022].

## 3. Controle de qualidade (o do autor é simples)

**1. Faixas** [2016][2022]: o valor é descartado se estiver fora delas.

| Variável | Faixa aceita |
|---|---|
| Precipitação | 0 a 450 mm |
| Temperaturas | −30 a 50 °C |
| Umidade relativa | 0 a 100 % |
| Radiação solar | 0,03·Ra a Ra |
| Vento | 0 a 100 m/s |

**2. Homogeneidade só visual**
- O autor compara cada estação com a média das vizinhas (pelo menos 5) e remove os trechos que destoam.
- **Sem teste estatístico**, porque não havia metadados.
- **A precipitação não passou por teste de homogeneidade** [2016].

**3. Dados descartados** [2022]

| Variável | Descartado |
|---|---|
| Precipitação | 0,54 % |
| Temperatura máxima | 0,94 % |
| Temperatura mínima | 0,75 % |
| Radiação solar | 1,43 % |
| Umidade relativa | 0,19 % |
| Vento | **3,42 %** |

## 4. Interpolação [2016][2022]

- **Métodos:** em 2016 foram testados 6 (média, spline, vizinho natural, IDW, ADW e krigagem). IDW e ADW foram os melhores, e só eles ficaram.
- **Estações usadas:** as **5 mais próximas** em cada ponto.
- **IDW:** potência 2.
- **ADW:** distância de decaimento da correlação de ≈200 km para a precipitação e ≈800 km para as demais variáveis.
- **Temperaturas:** cada estação é levada à altitude do pixel com o **gradiente de 0,0060 °C/m**, calculado com 1.375 pares de estações próximas.
- **Escolha do método:** por ranking de R, viés, RMSE, MAE, CRE, PC, CSI, CSIL e CSIH na validação cruzada (deixa uma estação de fora).
- **Dia chuvoso:** precipitação > 0,5 mm.
- **Arquivos "_Control":** para cada pixel e dia, trazem o número de estações e a distância até a estação mais próxima.
- **Dados de estação:** o autor também publica os dados de estação usados.

## 5. O que isso significa para o SAB

1. **1961–2025 não é independente** das estações do INMET e da ANA, porque são as mesmas. A ressalva do D23 está certa.
2. **Degrau do Sul em 1986 (D38 §4):** coincide com o período **sem nenhuma estação meteorológica no Atlântico Sul e no
   Uruguai em 1986, 1987 e 1990**. A grade desses anos foi interpolada de estações distantes. É uma causa
   documentada, e não um defeito do SAB.
3. **Degraus do vento:** o vento de 10 m é convertido para 2 m com fator fixo, a fonte passa das convencionais para as
   automáticas entre 2003 e 2008, e o vento tem a maior taxa de descarte (3,42 %) e o pior R (0,55). Isso explica
   degraus e reforça o aviso do D16.
4. **Radiação solar:** a fonte muda de insolação para piranômetro com a entrada das automáticas. Possível degrau a
   conferir nos anos 2000.
5. **Janela do dia (D20):** nas automáticas, a precipitação vai de 10 UTC a 10 UTC, e as temperaturas, a umidade, o
   vento e a radiação vão de 0 a 24 UTC. A leitura das convencionais não é informada.
6. **Homogeneidade:** o autor fez só a verificação visual e nenhuma na precipitação. O teste estatístico do D38 §4 é
   mais rigoroso que o do autor, e a escolha de não corrigir os degraus que vêm do próprio BR-DWGD, deixando o
   rastro, é coerente.
7. **Mapa de confiança:** os arquivos "_Control" podem virar um mapa de confiança do SAB 1961–2025, sobretudo para a
   Amazônia antes de 1991. É uma sugestão para a rodada única de decisões.
8. **A ETo do BR-DWGD segue a mesma FAO-56 do SAB:** corrigir qualquer uma das cinco variáveis exige recalcular a
   ETo, como na V1.8.

## Fontes
- Os três PDFs enviados pelo responsável (artigos de 2016 e 2022 e o suplementar de 2022).
- Relatório técnico v_3.2.4, no Drive do autor.
- [Site do autor](https://sites.google.com/site/alexandrecandidoxavierufes/brazilian-daily-weather-gridded-data)
- [GitHub do autor](https://github.com/AlexandreCandidoXavier/BR-DWGD)
- [Catálogo GEE](https://gee-community-catalog.org/projects/br_dwgd/)
- [Artigo 2022](https://rmets.onlinelibrary.wiley.com/doi/abs/10.1002/joc.7731)
- [Artigo 2016](https://rmets.onlinelibrary.wiley.com/doi/abs/10.1002/joc.4518)

## 6. REGISTRADO PARA O V2 (pedido do responsável, 07/12/2026)
Palavras do responsável: "Pode salvar tudo, e aonde tudo foi calculado vamos comparar com os dados de outras bases para
o v2 e aonde foi realizado análises, deixa isso registrado já que a base principal dos nossos dados é o BRDWGD".

Por isso, e porque o BR-DWGD é a base principal do SAB, entra no V2 o item **B13**.

**O que o item B13 cobre:** tudo o que o autor **calculou ou estimou** é comparado com outras bases, e tudo o que ele
**analisou** é refeito ou conferido com o nosso rigor.

**Regras:**
- O protocolo é fixado antes de rodar, com teste sintético antes, no período mais longo e com o Earth Engine só leitura.
- O disparo entra na **rodada única de decisões**, depois do D37, e precisa do "pode" do responsável.

### 6.1 O que o autor calculou ou estimou → comparar com outras bases
| # | Variável | O que o autor fez | Comparar com (as já baixadas no SAB estão em **negrito**) | Atenção |
|---|---|---|---|---|
| C1 | Evapotranspiração de referência (ETo) | FAO-56 na grade com as 5 variáveis interpoladas (G = 0) | **ETo das estações do INMET** (convencionais e automáticas, D23 e M1); **GLEAM Ep**; **MOD16 PET**; AgERA5; NASA POWER; ETo FAO-56 calculada com o ERA5-Land | O GLEAM Ep (Priestley-Taylor) e o MOD16 PET não são a mesma grandeza: comparar a correlação e a anomalia, não o valor absoluto |
| C2 | Radiação solar | Convencionais: Angström com coeficientes fixos (0,25 + 0,50·n/N)·Ra; automáticas: medida | **BSRN/SONDA** (medida); **piranômetros das automáticas do INMET**; **ERA5-Land**; **GLDAS**; **NASA POWER**; CERES SYN1deg | Coeficientes de Angström calibrados por região do Brasil; possível degrau na troca para as automáticas (2003–2008) |
| C3 | Velocidade do vento a 2 m | u2 = 0,75 × u10 (fator fixo); 3,42 % descartado; R 0,55 | **ERA5-Land** (u10 → u2 com o mesmo fator); MERRA-2; NASA POWER (WS2M); automáticas do INMET a 10 m | Ligar com os degraus do D10/B3 e com a troca de estações em 2003–2008 |
| C4 | Temperatura máxima e mínima do ar | Gradiente vertical fixo de 0,0060 °C/m; 5 vizinhas | **ERA5-Land**; **GLDAS**; **NASA POWER**; CHIRTS-daily (1983–2016); estações de altitude | Conferir nas serras (Mantiqueira, Serra Geral, Planalto) e onde a estação mais próxima está longe |
| C5 | Umidade relativa do ar (e o déficit de pressão de vapor derivado) | Média do dia; nas automáticas, média horária 0–24 UTC | **ERA5-Land** (ponto de orvalho); AgERA5; NASA POWER | A forma da média muda entre convencional e automática |

### 6.2 O que o autor analisou → refazer ou conferir com o nosso rigor
| # | O que o autor fez | O que o SAB faz | Onde |
|---|---|---|---|
| A1 | Controle de qualidade só por faixas | QC iterativo com vizinhas (Durre et al. 2010) | D38 §3 (já rodou para as medidas) |
| A2 | Homogeneidade **só visual**; **nenhuma na precipitação** | Teste estatístico nas 20 variáveis, **incluindo a precipitação** | D38 §4 (fase 2) |
| A3 | Interpolação com as 5 estações mais próximas, sem estações em áreas vazias (Amazônia antes de 1991: em geral nenhum pluviômetro num raio de 200 km) | Comparar a precipitação com **CHIRPS** (1981+), **ERA5-Land**, **GLDAS**, **PERSIANN**, **IMERG**, MSWEP e GPCC onde a estação mais próxima está longe; mapa de confiança pelos arquivos "_Control" | novo (B13) |
| A4 | Sul (Atlântico Sul e Uruguai) **sem estação meteorológica em 1986, 1987 e 1990** | Comparar esses anos com o **ERA5-Land** e com a **ANA** (precipitação); tratar individualmente o degrau Sul 1986 | D38 §6 + B3 |
| A5 | Janela do dia: precipitação das automáticas de 10 a 10 UTC; demais variáveis de 0 a 24 UTC; janela das convencionais não informada | Conferir a defasagem contra as outras bases e as estações | D20 + B13 |
| A6 | O fim da série tem menos dados (órgãos atrasam a publicação) | Conferir pelo "_Control" quantas estações entraram em 2024–2025 | novo (B13) |
| A7 | Validação cruzada (deixa uma estação de fora) com as mesmas estações | A comparação SAB × INMET/ANA em 1961–2025 **não é independente**; independentes só 2026 e as bases externas | ressalva do D23 |
