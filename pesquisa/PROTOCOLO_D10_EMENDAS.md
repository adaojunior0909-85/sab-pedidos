# Protocolo D10: emendas e degraus (mudança de fonte ≠ mudança do clima)

Fixado em 30/11/2026, **antes** de qualquer resultado, a pedido do responsável: "ajustar os dados é difícil, mas
precisamos fazer isso para evitar erros grosseiros e amenizar os ruídos" e "inclua tudo". Emenda só antes de rodar a
etapa afetada, datada. Só leitura. Nada muda no banco gravado; correção aprovada entra na leitura (painel e pedidos),
com K16 e o OK do responsável.

## 1. A ideia
O clima muda de verdade (a década de 2020 não é a de 2010) e isso tem de ficar nos dados. Uma troca de fonte ou de rede
de estações também muda a série, mas é erro. Para separar os dois, olha-se a **diferença** entre o SAB e uma referência
independente, mês a mês: a mudança do clima aparece nas duas e se cancela; a troca de fonte aparece só numa e vira um
**degrau** na diferença.

## 2. As emendas
| Código | Onde | Data | Como se procura |
|---|---|---|---|
| EA | BR-DWGD → ERA5-Land calibrado (V1.7, e V1.8 se gravada) | 01/01/2026 (conhecida) | antes × depois (seção 5a) |
| EB | ERA5 → previsão GFS | todo dia | **fica no D8** (aprovado em 30/11); aqui só relato |
| EC | rede de estações dentro do BR-DWGD | desconhecida | busca de quebra (seção 5b) |
| ED | emendas das próprias referências (GLDAS-2.0 → 2.1; satélites; redes) | conhecidas | controle: um degrau que só aparece contra uma referência na data da troca dela é da referência |

## 3. Variáveis (as 19 entregues)
- **Medidas nas estações (8):** Tmax, Tmin, UR, VPD, radiação, vento, ETo (calculada da estação, FAO-56) e chuva.
- **Sem estação (11):** ET real, transpiração, escoamento superficial e subsuperficial, chuva efetiva, umidade do solo
  0-5 e 0-100 cm, temperatura do solo e da folha, amplitude, déficit. Só referências de grade (seção 4). O escoamento
  segue primeiro o D9 (escoamento ≤ chuva); aqui entra o escoamento já corrigido pelo D9, se aprovado.

## 4. Referências (tudo o que houver; "família" = fonte independente das outras)
| Família | Fonte | Período | Variáveis |
|---|---|---|---|
| S1 | INMET automáticas (ZIPs anuais do responsável, pasta SAB_INMET) | 2000–2026 | as 8 medidas |
| S2 | INMET convencionais (BDMEP, 626 estações; `resultados_decisiva/d6c/mensal_1961_2026.csv.gz`) | 1961–2026 | as 8 (radiação pela insolação, Angström) |
| S3 | pluviômetros da ANA (mesmo serviço do D1/D5) | 1961–2026 | chuva |
| F1 | GLDAS-2.0 / 2.1 / 2.2 (uma família) | 1961–2014 / 2000– / 2003– | todas as do modelo |
| F2 | TerraClimate | 1961–2024 | chuva, temperaturas, VPD, radiação, vento, ETo, ET real, escoamento, solo |
| F3 | CHIRPS, IMERG, PERSIANN, CPC (chuva) | 1981– / 2000– / 1983– / 1979– | chuva |
| F4 | NASA POWER (MERRA-2 e CERES) e MERRA-2 | 1981– / 1980– | temperaturas, UR, radiação, vento |
| F5 | ERA5-Land (não conta para variáveis do próprio ERA5-Land, nem para 2026) | 1961– | as atmosféricas |
| F6 | satélite: SMAP (2015–), ESA CCI umidade do solo (1978–, se o Earth Engine tiver), MOD16 (2001–), MODIS LST | variável | solo, ET real, folha |
| F7 | FLDAS (1982–), GRACE/GRACE-FO (2002–), vazão da ANA (1981–2025, CAMELS-BR até 2018 + HidroWeb depois) | variável | água: escoamento, solo, armazenamento |

**Independência.** As estações S1, S2 e S3 entraram no BR-DWGD: em 1961–2025 elas **não** são régua independente do
valor do SAB; servem para achar degrau (a diferença SAB − estação estável não deveria mudar). Em 2026 e na previsão são
independentes. Fontes que não puderem ser lidas (fora do Earth Engine, acesso bloqueado) ficam de fora e isso é dito;
nenhum bloqueio é contornado.

## 5. Medida
Série mensal de diferença por estação (pixel do SAB que a contém) ou por região (média dos pixels entregues):
D = SAB − referência (Tmax, Tmin, UR, VPD, temperaturas do modelo, umidade do solo) ou D = ln(SAB ÷ referência)
(chuva, radiação, vento, ETo, ET real, escoamento), sem o ciclo do ano (anomalia pela média de cada mês do calendário).
Estação **estável**: ≥ 6 anos válidos em cada lado da data testada; mês válido = regras do D6 (≥ 25 dias; chuva com
todos os dias).

**5a. Emenda de data conhecida (EA).** S = média de D em 2026 − média de D nos mesmos meses de 2021–2025, por estação;
Δ = mediana das estações da região; IC 95% por reamostragem (2.000, semente 20261130). É o D6 com mais referências.

**5b. Busca de quebra (EC).** Na mediana regional de D: teste de Pettitt e SNHT (Alexandersson), α = 0,01, com o
tamanho efetivo corrigido pela autocorrelação de ordem 1. Quebra candidata = data em que os dois testes concordam
(± 12 meses). Repete-se em cada família.

## 6. Decisão (por variável × região × emenda; fixada antes)
Tolerância T (a do D6): Tmax e Tmin 0,5 °C; UR 3 p.p.; VPD 0,1 kPa; radiação, vento, ETo e chuva 5% (vento 10%);
umidade do solo 0,02 m³/m³; temperaturas do modelo 0,5 °C; ET real, escoamento 10%.
- **DADOS (o SAB tem degrau):** |degrau| ≥ T com IC de um lado só contra **≥ 2 famílias independentes**, e as
  referências entre si sem degrau na mesma data (|D_ref1 − ref2| ≤ T/2).
- **CLIMA / REFERÊNCIA (o SAB está certo):** o degrau aparece em uma referência e não nas outras, ou cai na data de
  uma emenda da própria referência (ED).
- **Inconclusivo:** o resto (inclusive < 15 estações na região, < 30 no Brasil).
- **Já decidido, não se reabre:** a chuva de 2020–2025 (D1: os pluviômetros estáveis da ANA confirmam o BR-DWGD) e o
  histórico sem degrau em 2020 nas estações automáticas (D6-H), salvo se uma família **nova** marcar DADOS.

## 7. Correção (só para DADOS)
Ajuste do segmento depois do degrau para o nível de antes, **por janelas vizinhas**: a diferença média de D nos 5 anos
antes × 5 anos depois (aditiva ou multiplicativa, como em 5), por região e mês do calendário, limitada a ±2T. Assim o
ajuste só tira o degrau, sem puxar o clima de uma década para outra. **Validação cruzada:** metade das estações
(sorteio fixo) calibra, a outra metade confere; aprovado se o |degrau| na metade que confere cair para ≤ T e a
correlação das anomalias não cair mais de 0,02. Aprovado vai ao responsável como proposta (correção na leitura, K16).

## 8. Auditoria
Teste sintético antes dos dados reais (degrau inventado de 1 T na grade → DADOS; degrau inventado na referência →
REFERÊNCIA; tendência climática inventada igual nas duas → sem quebra). Conta em dobro (outra implementação de D).
Sensibilidade relatada: só estações com ≥ 10 anos de cada lado; sem estações fora de mediana ± 5 desvios absolutos.

## 9. Ordem
1. D9 (escoamento ≤ chuva): auditoria (rodando) → validação → correção.
2. D10 etapa 1: valores mensais das estações automáticas 2000–2026 (estender o `decisiva_d6h_dados.py` aos ZIPs de
   2000–2009 e 2025–2026 da pasta SAB_INMET) e do BDMEP (já pronto); referências de grade no ponto das estações.
3. D10 etapa 2: teste sintético → EA → EC → decisão → validação cruzada das correções.
