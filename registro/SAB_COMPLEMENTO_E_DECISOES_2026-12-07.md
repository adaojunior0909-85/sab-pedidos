# SAB: conferência das 20 variáveis e mapa das decisões (07/12/2026, Brasília)

Só leitura. Fontes novas desta conferência: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emenda 2: as 20 variáveis),
`pesquisa/resultados_d37/LOCAL.md` (seção O1), `pesquisa/resultados_d15/RESULTADOS.md`, `pesquisa/resultados_d10/ETAPA2.md`,
`registro/CONTINUAR_AQUI.md`.

## 1. Conferência: as 20 variáveis do dicionário

O resumo das versões cobria só 11 das 20 variáveis. Faltavam 9: o déficit de pressão de vapor, a temperatura do solo,
a temperatura da folha, a transpiração, a umidade do solo de 0 a 100 cm, o escoamento superficial e o subsuperficial em
separado, e três derivadas (precipitação efetiva, déficit hídrico, amplitude térmica). Elas estão na tabela abaixo.

| # | Variável | No resumo das versões? | Métrica que existe | O que falta |
|---|---|---|---|---|
| 1 | precipitação | sim | V1.0 a V2 | P1/P2 ⏳ |
| 2 | temperatura máxima do ar | sim, curta | ver 2.1 | M1 ⏳ |
| 3 | temperatura mínima do ar | sim, curta | ver 2.1 | M1 ⏳ |
| 4 | umidade relativa do ar | sim | ver 2.1 | M1 ⏳ |
| 5 | **déficit de pressão de vapor** | **não** | ver 2.1 | M1 ⏳ |
| 6 | radiação solar | sim | V1.6 a V1.9 | M1 ⏳ |
| 7 | velocidade do vento a 2 m | sim | V1.6 a V2 | M1 ⏳ |
| 8 | evapotranspiração de referência | sim | V1.7 × V1.8 | M1 ⏳ |
| 9 | evapotranspiração real | sim | T0 × T2 | T4/T5 ⏳ |
| 10 | **transpiração** | **não** | nenhuma | T5 (GLEAM, download rodando) ⏳ |
| 11 | umidade do solo 0–5 cm | sim | U0 × U0b × U0bc | U ⏳ |
| 12 | **umidade do solo 0–100 cm** | **não** | nenhuma | U4 (SMAP L4 e GLDAS) ⏳ |
| 13 | escoamento total | sim | V1 × V1.8 × V2 | M7reg ⏳ |
| 14 | **escoamento superficial** (separado) | **só a etapa E3** | KGE 0,31 → 0,35 (+0,04) | B5 ⏳ |
| 15 | **escoamento subsuperficial** (separado) | **só a etapa R2** | com o E3: KGE 0,35 → 0,44 (+0,09) | B5 ⏳ |
| 16 | **temperatura do solo** | **não** | ver 2.2 | S1 ⏳ |
| 17 | **temperatura da folha** | **não** | ver 2.2 | S2 ⏳ |
| 18 | **precipitação efetiva** | **não** | nenhuma (calculada) | D1 ⏳ |
| 19 | **déficit hídrico** | **não** | nenhuma (calculada) | D1 ⏳ |
| 20 | **amplitude térmica** | **não** | nenhuma (calculada) | D1 ⏳ |

### 2.1 Variáveis do ar sem correção nova (SAB_V1 × 626 convencionais do INMET, D23)
1961–2025 **não é independente** (o BR-DWGD usa essas estações). 2026 é independente.

| Variável (mensal) | 1961–2026: viés; MAE; r | 2026: viés; MAE; r | 2026 − histórico |
|---|---|---|---|
| temperatura máxima do ar | −0,12 °C; 0,31 °C; 0,989 | −0,20 °C; 0,61 °C; 0,980 | MAE +0,30 °C (≈ 2×) |
| temperatura mínima do ar | −0,00 °C; 0,35 °C; 0,984 | −0,17 °C; 0,83 °C; 0,923 | MAE +0,49 °C (≈ 2,4×) |
| umidade relativa do ar | −0,51 p.p.; 3,28 p.p.; 0,908 | −3,07 p.p.; 4,85 p.p.; 0,864 | viés −2,56 p.p. |
| **déficit de pressão de vapor** | +0,004 kPa; 0,108 kPa; 0,941 | +0,069 kPa; 0,185 kPa; 0,891 | viés +0,065 kPa |
| radiação solar | −0,5%; 0,74 MJ/m²/dia; 0,958 | +1,2%; 0,95 MJ/m²/dia; 0,920 | viés +1,7 pontos |
| velocidade do vento a 2 m | +0,8%; 0,42 m/s; 0,749 | +20,9% (V1.7); 0,49 m/s; 0,644 | viés +20,1 pontos (V1.8: +11,3%) |
| evapotranspiração de referência | +0,7%; 0,22 mm/dia; 0,957 | +4,5% (V1.7); 0,31 mm/dia; 0,935 | viés +3,8 pontos (V1.8: +3,4%) |

Leitura: em 2026 (ERA5-Land calibrado) o erro é maior que no histórico, como esperado (o histórico não é independente).
O ar de 2026 está mais seco que as estações: umidade relativa do ar −3,07 p.p. e déficit de pressão de vapor
+0,069 kPa. D10 (passagem 2021–2025 → 2026, Brasil): déficit de pressão de vapor +0,04 kPa nas automáticas e +0,03 kPa
nas convencionais, sem degrau.

Nenhuma dessas variáveis muda da V1.7 para a V1.8. Quem decide a correção delas no V2 é o **M1** (automáticas
2000–2026, independentes) ⏳.

### 2.2 Temperatura do solo e da folha (D15, 2026; sem correção em nenhuma versão)
| Variável | Contra o GLDAS | Contra o MODIS | Células região × mês confirmadas pelas duas |
|---|---|---|---|
| temperatura do solo | −0,74 °C (IC −0,75 a −0,73) | +1,61 °C (IC +1,59 a +1,63) | 1 de 54 |
| temperatura da folha | −0,78 °C (IC −0,79 a −0,77) | +1,65 °C (IC +1,63 a +1,67) | 1 de 54 |

As duas referências apontam para lados opostos, então não há direção para corrigir. Decisão D15: o nível de 2026 fica;
a previsão vai para a fase 2. Resolução (AppEEARS): o MODIS de superfície − SAB tem mediana de +0,10 °C (maior 0,97 °C).
Erro médio na previsão (dias 1, 2–5, 6–10, 11–15), temperatura do solo: 0,54; 1,00; 1,24; 1,33 °C; temperatura da folha:
0,77; 1,27; 1,50; 1,58 °C. O S1/S2 do D37 refaz a conta para 1961–2026 ⏳.

### 2.3 Outras conferências
- **D10:** os degraus de DADOS no histórico são **só da velocidade do vento a 2 m**. Nas temperaturas, na umidade relativa
  do ar, no déficit de pressão de vapor e na radiação solar, os degraus achados estão na referência (TerraClimate ou
  ERA5-Land), não no SAB. A frase do `SAB_V2_DECISOES.md` (B3: "temperaturas, umidade relativa, DPV") está errada.
- **B7:** o EQM da umidade relativa do ar já está no motor desde a V1.6, e o do vento foi reprovado na K21. Novidade
  real: só a temperatura máxima do ar (−0,07 °C, −6%), a mínima (−0,01 °C, −1%, neutro) e a radiação solar
  (−0,15 MJ/m²/dia, −7%). A base do teste é a V1.5, não a V1.7 que roda hoje.
- **Degrau do vento no Norte em 1994:** o protocolo marcou "aprovado", mas o degrau vai de +0,1% para +0,4% e o r de
  0,571 para 0,570. Não melhora.

---

## 3. Decisões que podem ser tomadas agora (o resultado está pronto e não depende de nada)
| # | Decisão | Base | Sugestão pela regra |
|---|---|---|---|
| 1 | **Regra do "neutro"**: conta como melhora? | vale para o B1 em 2026, o X7reg e outros | executar com aviso se nenhuma região piorar |
| 2 | **B2**: degrau de 2015 na umidade do solo | +0,0043 m³/m³, comum, do lado do GLDAS | encerrar sem correção |
| 3 | **B5**: tirar as 28 estações das medidas | defeito de dados (ex.: 0 mm contra 282 mm) | aprovar |
| 4 | **B11**: gravar a V1.8 diária no SAB_V1 | prova: diferença 0,00 | "pode gravar" |
| 5 | **B12**: vigia avisa uma vez por rodada | e-mail a cada 3 h | aprovar |
| 6 | **B3**: os 3 degraus do vento que melhoram (CO 2000, Sul 1969, Sul 2006) entram no V2 | degrau −3,1 a −13,1 pontos; r melhora | aprovar |
| 7 | **B3**: os 2 que não melhoram (Norte 1994, Sul 1986) vão para tratamento individual | +0,3 e +1,8 ponto | autorizar o protocolo |
| 8 | **B7**: EQM no motor para a temperatura máxima do ar e a radiação solar | −6% e −7% | autorizar a simulação 05a (teste contra a V1.7 atual) antes de mudar o motor |
| 9 | **B9**: formato do V2 | ~240 GB sem compressão | escolher "só as bandas que mudam" ou "um arquivo por ano" |
| 10 | **Tratamentos individuais**: autorizar escrever e rodar os protocolos (U0bc no Norte e no muito úmido; colocação tripla na precipitação do Sul; homogeneização do vento) | pioras da seção 11 do resumo | autorizar (regra fixada antes de rodar) |

## 4. O que depende de testes ou downloads (na fila ou a fazer)
| Decisão | Espera | Situação |
|---|---|---|
| B1 umidade do solo 0–5 cm (antes de 2015 e em 2026) | teste U (SMAP diário, GLDAS) + regra do neutro | células prontas; resto na fila |
| umidade do solo 0–100 cm | U4 (SMAP L4 e GLDAS) | na fila |
| B4 F2w no histórico; X7reg antes de 2000 | P2/P2A (ANA 1961–2025) | na fila |
| B6 Sul (λ) | P1 e P2 + colocação tripla (a autorizar) | na fila |
| B8 divisão superficial × subsuperficial | B5 (fluxo de base) | na fila |
| escoamento total na grade (M7reg) | relatório do SAB_SIM | na fila |
| evapotranspiração real na grade (T2) | T4 (MOD16) e T5 | rodando |
| transpiração | T5 (GLEAM 4.3a) | download rodando |
| temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar, velocidade do vento a 2 m, evapotranspiração de referência no V2 | M1 (automáticas 2000–2026) | na fila |
| temperatura do solo e da folha | S1/S2 | na fila |
| precipitação efetiva, déficit hídrico, amplitude térmica | D1 | na fila |
| todas as comparações por ponto | A0 (alinhamento) | na fila |
| previsão no V2 | F1–F3 (≥ 30 emissões, ~06/01/2027); D8 (~23–26/12) | coletando |
| B10 troca ERA5-Land → BR-DWGD | o BR-DWGD publicar 2026 | sem data |

## 5. O que depende de outras decisões
| Decisão | Depende de |
|---|---|
| B6 Sul | B5 (QC das estações) e a colocação tripla (item 10 da seção 3) |
| B7 vento | conciliar com a K21 (viés +0,085 → +0,107 m/s) |
| B1 em 2026 | a regra do "neutro" (item 1) |
| construção do V2 (script, ensaio, conferência, "pode gravar") | todos os itens B, a fila do D37 e o B9 (formato) |
| entrega (painel, pedidos, Zenodo) | o V2 gravado |
