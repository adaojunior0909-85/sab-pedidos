# Gravar o SAB_V2 como inteiro com fator de escala (D39/D40, B9)

Pedido do responsável (11/12/2026 13h44): "no Google earth engine é possível trabalhar os dados para redução do tamanho da informação, igual como está no repositório do BRDWGD, que para chegarmos ao valor correto seja aplicado um ajuste de escala numérico". Só estudo; nada decidido (o formato segue no B9, na rodada única).

Estudo técnico só de leitura e pesquisa, feito em 11/12/2026 sobre o ramo `validacoes-2` do `sab-pedidos`
(commit 2f635c8). Nada foi gravado, disparado ou lido no Earth Engine. As contas estão em
`pesquisa/resultados_d39/escala/contas_escala.py`, e a saída, em `pesquisa/resultados_d39/escala/saida_contas.txt`.

## 1. Resposta direta

**Sim.** No Earth Engine dá para gravar cada banda como inteiro de 16 bits (`int16` ou `uint16`) e guardar a escala e o
deslocamento como propriedades da imagem. Na leitura, o valor físico sai de `valor = inteiro × escala + deslocamento`.
O BR-DWGD faz isso hoje, e o SAB já decodifica o BR-DWGD assim: `sab_pedido.py`, `_brdwgd_do_dia`, linhas 1014–1037.

O valor recuperado não é o número em ponto flutuante exato. É esse número arredondado ao passo da escala, com erro de no
máximo meio passo. Com as escalas da tabela do §3, esse erro fica de 10 a 600 vezes abaixo da incerteza de medição da
OMM e mais de 100 vezes abaixo do erro de interpolação do próprio BR-DWGD.

**Como fazer:**

1. Calcular tudo em ponto flutuante: a grade, a ETo e o DPV.
2. Na gravação, em cada banda:
   - `round()` e depois `clamp()` à faixa válida;
   - em seguida, `toInt16()` ou `toUint16()`, mantendo a máscara.
3. Gravar com `Export.image.toAsset`, com as propriedades `escala_<banda>`, `desloc_<banda>`, `unidade_<banda>` e
   `codificacao = 'int16 escalado'`.
4. Ler sempre por uma função única de decodificação, que aplica a escala uma vez só.

**O que isso resolve na cota:**

- A cota de armazenamento é de **250 GB por projeto**, ajustável. Na página oficial de cotas, revista em 09/12/2026,
  aparece como "Max asset storage space | 250 GB".
- Gravar em 16 bits corta os bytes crus pela metade. A fase 1 inteira a 0,1° cabe (59,9 GB). A 0,05°, a fase 1
  sozinha (239,5 GB) só cabe sem compressão se nada mais ocupar o projeto. Na prática, depende da compressão e da
  ocupação atual, que não foram conferidas (§5).

**Há um limite que pesa mais que os bytes:** o máximo de **10.000 assets por projeto**, na mesma tabela oficial.

> **Lido em 11/12 ~16h11 (`COTA_EE.md`, tarefa `d39_cota_ee`):** o limite do `clima-492922` é de **50.000 assets**, não 10.000, e as imagens das coleções contam nele. Detalhes na nota do fim.

> **Não confirmado (revisão do decisor-sab, 11/12):** o próprio SAB_V1 tem 24.050 imagens diárias de 16 bandas no mesmo projeto `clima-492922` (auditoria de 22/10, `registro/drive_colab_2026-12-03/auditoria_A3_2026-10-22__Untitled16.ipynb`). Ou as imagens de uma coleção não contam nesse limite, ou o limite é outro. O agrupamento de dias por imagem fica em aberto até a leitura da cota e da ocupação do projeto no Earth Engine (pede "pode" próprio). *(Lida em 11/12: ver o ponteiro acima e a nota do fim.)*

- Com uma imagem por dia, os 24.106 dias de 1961–2026 passam desse limite numa coleção só.
- O SAB_V2 precisaria juntar vários dias por imagem: um mês por imagem dá 792 imagens com as 8 bandas da fase 1 (com as 16 bandas: 792 e 1.056); um ano por variável dá 528.
- Isso vale para qualquer tipo de pixel, float32 ou inteiro.

## 2. Como o BR-DWGD faz (a referência citada pelo responsável)

**Coeficientes que o SAB já usa.** Saem do asset do autor, `projects/ee-alexandrexavier/assets/BR-DWGD`: `sab_pedido.py`,
linhas 1014–1037, e `entrega/base_07/03_matriz_gfs_v2_1.py`, linhas 207–217.

| Banda | Escala | Deslocamento | Tipo deduzido | Faixa representável | Erro máximo (meia escala) |
|---|---|---|---|---|---|
| pr (mm) | 0,00686666 | 225 | int16, ausente −32768 | 0,0002 a 450,0 | 0,0034 mm |
| Tmax, Tmin (°C) | 0,00106815 | 15 | int16, ausente −32768 | −20,0 a 50,0 | 0,0005 °C |
| RH (%) | 0,39370079 | −0,393701 | 8 bits (1–255) | 0 a 100 | 0,20 % |
| ET (mm) | 0,05118110 | −0,0511811 | 8 bits (1–255) | 0 a 13,0 | 0,026 mm |
| Rs (MJ m⁻²) | 0,15708661 | −0,057087 | 8 bits (1–255) | 0,1 a 40,0 | 0,079 MJ m⁻² |
| u2 (m s⁻¹) | 0,05905512 | −0,059055 | 8 bits (1–255) | 0 a 15,0 | 0,030 m s⁻¹ |

**Como os tipos foram deduzidos (sem confirmação no cabeçalho do netCDF):**

- As escalas fecham exatamente com 65.534 passos em 16 bits e com 254 passos em 8 bits:
  - pr: 450/65534;
  - temperaturas: 70/65534;
  - RH: 100/254;
  - ET: 13/254;
  - Rs: 39,9/254;
  - u2: 15/254.
- A auditoria do SAB trata assim os valores ausentes: −32768 em pr, Tmax e Tmin, e 0 como possível ausente nas
  "bandas de 8 bits" (`entrega/base_07/08_auditoria_completa_SAB.py`, linhas 966–999).

**O que não foi possível confirmar:**

- O tipo, o `scale_factor`, o `add_offset` e o `_FillValue` de cada variável no netCDF não aparecem na página do autor,
  no README nem no repositório do GitHub (clonado só para leitura).
- O notebook `apresentacao_UFRN_UFSM.ipynb` imprime `var.encoding['scale_factor']`, mas foi salvo sem as saídas.
- A página do autor registra, na versão v_3.2.2 (jun/2023), "correções no ganho e offset" para abrir no QGIS, sem dar
  os valores.

**Catálogo da comunidade (sat-io, `projects/sat-io/open-datasets/BR-DWGD/...`):**

- Os netCDF foram convertidos em um GeoTIFF por dia, com uma coleção por variável.
- Os valores ficam **codificados**: a página diz que a escala e o deslocamento "devem ser aplicados", mas não dá a
  fórmula.
- Os coeficientes publicados lá são estes:

  | Variável | Deslocamento | Escala |
  |---|---|---|
  | pr | 225 | 0,006866665 |
  | Tmax, Tmin | 15 | 0,001068148 |
  | RH | 0 | 0,393700787 |
  | Rs | 0 | 0,157086614 |
  | U2 | 0 | 0,059055118 |
  | ET | 0 | 0,051181102 |

- Os deslocamentos de RH, Rs, U2 e ET (0) diferem dos que o SAB usa (−1 passo; −0,057 no Rs). A diferença é de um passo
  de quantização na umidade relativa, no vento a 2 m e na evapotranspiração de referência (0,39 % de umidade relativa do ar, 0,06 m s⁻¹
  e 0,05 mm); no Rs é de 0,057 MJ m⁻², cerca de 1/3 do passo de 0,157 MJ m⁻².
- Essa versão vai só até 2020/2022.
- O SAB lê o asset do autor, e não o do sat-io.

**Duas lições do BR-DWGD para o SAB_V2:**

- A base de referência atual já é quantizada, e de forma grosseira em 4 variáveis (8 bits). Com as escalas propostas
  no §3, o SAB_V2 em 16 bits fica de 5 a 40 vezes mais fino que o BR-DWGD em umidade relativa do ar, ETo, Rs e u2.
- A codificação do BR-DWGD corta a precipitação em 450 mm d⁻¹, que também é o limite do controle de qualidade do autor.
  O SAB_V2 não deve herdar esse teto (§3).

## 3. Codificação proposta por variável

**Regras usadas para escolher:**

- **Erro máximo:** meia escala, no máximo 1/10 da resolução de registro da OMM (WMO-No. 8, Anexo 1.A) e muito abaixo
  da incerteza.
- **Faixa:** o máximo representável fica com margem de pelo menos 1,8× sobre o máximo plausível no Brasil (1,87× na precipitação e no escoamento superficial: 1.310,68 ÷ 700).
- **Deslocamento 0:** o zero é exato e o inteiro bruto se lê de cabeça. Por exemplo, temperatura máxima do ar 2534 = 25,34 °C.
- **Unidade:** a do `registro/PADRAO_NOMES_SAB_V2.md`. Decodificado, o valor já sai na unidade do padrão, sem nenhuma
  conversão.
- **Tipo:** `uint16` para o que nunca é negativo e `int16` para o que pode ser.
- **Valor de ausente reservado:** −32768 (`int16`) e 65535 (`uint16`). Esse valor nunca é usado como dado. No Earth
  Engine o ausente fica na máscara; o valor reservado só serve para downloads crus, com `formatOptions.noData`.

**Incerteza de comparação:**

- OMM: WMO-No. 8, Anexo 1.A, colunas "exigida" e "alcançável".
- Interpolação: a RMSE da validação cruzada do BR-DWGD v_3.2.4 (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`).

### 3.1 Fase 1: as 8 bandas da grade das estações (D39)

| Nº | Variável (unidade do padrão) | Tipo | Escala | Desl. | Faixa representável | Faixa plausível no Brasil | Ausente | Erro máx. de quantização | Incerteza OMM (exigida / alcançável) | RMSE de interpolação do BR-DWGD | Erro ÷ incerteza alcançável |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Precipitação (mm d⁻¹) | uint16 | 0,02 | 0 | 0 a 1.310,68 | 0 a ~700 (683 mm em 24 h em Bertioga, fev/2023) | 65535 | 0,01 mm | 0,1 mm até 5 mm; 2 % acima / o maior entre 5 % e 0,1 mm | 8,28 mm | ≤ 1/10 |
| 6 | Temperatura máxima do ar (°C) | int16 | 0,01 | 0 | −327,67 a 327,67 | −15 a 50 | −32768 | 0,005 °C | 0,1 K / 0,2 K | 1,53 °C | 1/40 |
| 7 | Temperatura mínima do ar (°C) | int16 | 0,01 | 0 | −327,67 a 327,67 | −15 a 40 | −32768 | 0,005 °C | 0,1 K / 0,2 K | 1,57 °C | 1/40 |
| 11 | Umidade relativa do ar (%) | uint16 | 0,01 | 0 | 0 a 655,34 | 0 a 100 | 65535 | 0,005 % | 1 % / 3 % | 6,90 % | 1/600 |
| 12 | Velocidade do vento a 2 m (m s⁻¹) | uint16 | 0,01 | 0 | 0 a 655,34 | 0 a 25 | 65535 | 0,005 m s⁻¹ | 0,5 m s⁻¹ até 5; 10 % acima | 0,85 m s⁻¹ | 1/100 |
| 13 | Radiação solar global (MJ m⁻² d⁻¹) | uint16 | 0,01 | 0 | 0 a 655,34 | 0 a 45 (Ra < 44) | 65535 | 0,005 MJ m⁻² d⁻¹ | 2 % / 5 % do total diário (≈ 1 MJ a 20 MJ) | 2,81 MJ m⁻² | ~1/200 |
| 14 | Déficit de pressão de vapor do ar (kPa) | uint16 | 0,001 | 0 | 0 a 65,534 | 0 a ~8 | 65535 | 0,0005 kPa | derivada: ≈ 0,10 kPa (umidade relativa do ar ± 3 %, T ± 0,2 K, a 25 °C e 60 %) | ≈ 0,22 kPa (umidade relativa do ar com RMSE de 6,9 %) | 1/200 |
| 15 | Evapotranspiração de referência (mm d⁻¹) | uint16 | 0,01 | 0 | 0 a 655,34 | 0 a 15 | 65535 | 0,005 mm | derivada (herda as 5 entradas) | não interpolada; o passo do BR-DWGD é de 0,051 mm | ≤ 1/20 da resolução de 0,1 mm |
| 8 | Amplitude térmica diária do ar (°C) | não se grava | — | — | — | — | — | ≤ 0,01 °C (soma dos dois erros) | — | — | — |

**Notas:**

- **Precipitação:**
  - O `uint16` com escala 0,01 cobriria só até 655,34 mm, abaixo dos 683 mm de Bertioga. Um pixel com o posto
    dominante na interpolação pode chegar perto disso. Por isso a escala é 0,02.
  - O erro de 0,01 mm é 1/10 da resolução com que o pluviômetro registra (0,1 mm). A resolução fina extra seria
    espúria.
  - Escala 0,1 mm (máximo de 6.553 mm) também serviria pela regra da OMM, mas tem viés maior perto de zero (§4).
- **Temperaturas:** para ficar com a mesma resolução do BR-DWGD (0,001 °C), a opção é `int16` com escala 0,002. Cobre
  ±65,5 °C, com erro de 0,001 °C. A escala 0,01 é suficiente pela OMM e se lê melhor.
- **DPV e ETo:** devem ser calculados em ponto flutuante, com as entradas ainda sem arredondar, e só depois codificados.
  Calcular a partir das entradas já quantizadas soma os erros. Mesmo assim, o erro ficaria em ~0,001 kPa e ~0,01 mm.
- **Amplitude:** é calculada na exportação a partir das temperaturas máxima e mínima do ar decodificadas.

### 3.2 Demais variáveis (fase 1 ERA5-Land calibrado / fase 2 modelo próprio, D40)

| Nº | Variável (unidade) | Tipo | Escala | Desl. | Faixa representável | Plausível | Ausente | Erro máx. | Incerteza típica (comparação) |
|---|---|---|---|---|---|---|---|---|---|
| 3 | Escoamento superficial (mm d⁻¹) | uint16* | 0,02 | 0 | 0 a 1.310,68 | 0 a ~700 (≤ P) | 65535 | 0,01 mm | índice não validado; erro de modelo de dezenas de % |
| 4 | Escoamento subsuperficial (mm d⁻¹) | uint16* | 0,02 | 0 | 0 a 1.310,68 | 0 a ~300 | 65535 | 0,01 mm | idem |
| 9 | Temperatura do solo de 0–7 cm (°C) | int16 | 0,01 | 0 | ±327,67 | −10 a 60 | −32768 | 0,005 °C | modelo: da ordem de 1 °C (não conferido nesta sessão) |
| 10 | Temperatura da superfície (°C) | int16 | 0,01 | 0 | ±327,67 | −20 a 75 | −32768 | 0,005 °C | idem |
| 16 | Evapotranspiração real (mm d⁻¹) | int16 | 0,001 | 0 | ±32,767 | −2 a 15 (orvalho < 0) | −32768 | 0,0005 mm | modelo: da ordem de 10–30 % |
| 17 | Transpiração da vegetação (mm d⁻¹) | int16 | 0,001 | 0 | ±32,767 | −1 a 12 | −32768 | 0,0005 mm | idem |
| 19 | Umidade volumétrica do solo de 0–5 cm (m³ m⁻³) | uint16 | 0,0001 | 0 | 0 a 6,5534 | 0 a 0,8 | 65535 | 0,00005 | meta do SMAP: 0,04 m³ m⁻³ (não conferida nesta sessão) |
| 20 | Umidade volumétrica do solo de 0–100 cm (m³ m⁻³) | uint16 | 0,0001 | 0 | 0 a 6,5534 | 0 a 0,8 | 65535 | 0,00005 | idem |
| 2 | Precipitação não escoada (P − Qs) | não se grava (exportação); se gravar: uint16, 0,02 | | | | | | 0,02 mm (soma de dois erros) | |
| 5 | Escoamento total (Qs + Qsb) | não se grava (painel/exportação); se gravar: uint16, 0,02 | | | | | | 0,02 mm | |
| 18 | Déficit de evapotranspiração (ETo − ETr) | não se grava (exportação); se gravar: int16, 0,01 | | | | | | ≤ 0,0055 mm | |

\* **Escoamento:** usar `int16` com escala 0,02 (±655,34) se a série calibrada tiver valores negativos. Nas acumulações
do ERA5-Land isso pode ocorrer por ruído numérico. A conferência entra no teste sintético, antes de gravar. Cortar em
zero muda o dado.

## 4. Erro acumulado nas somas mensais e anuais

**Teoria.** Arredondar ao mais próximo dá, por dia, um erro uniforme em [−q/2, q/2]. A média é zero, sem viés, e o
desvio é q/√12. Numa soma de n dias, o desvio cresce com √n. O pior caso, com todos os erros no mesmo sentido, é
q/2 × n.

| Variável e passo | Desvio da soma mensal (31 d) | Desvio da soma anual (365 d) | Pior caso mensal / anual |
|---|---|---|---|
| P, q = 0,02 mm | 0,032 mm | 0,110 mm | 0,31 / 3,65 mm |
| P, q = 0,01 mm | 0,016 mm | 0,055 mm | 0,155 / 1,82 mm |
| P, q = 0,1 mm | 0,161 mm | 0,552 mm | 1,55 / 18,25 mm |
| ETo, q = 0,01 mm | 0,016 mm | 0,055 mm | 0,155 / 1,82 mm |
| ETr, q = 0,001 mm | 0,0016 mm | 0,0055 mm | 0,015 / 0,18 mm |

**Simulação** (semente 20261211; 20.000 pixels × 365 dias):

- **ETo** (≈ 1.643 mm ano⁻¹), q = 0,01:
  - viés médio por dia de +5 × 10⁻⁸ mm, ou seja, nenhum;
  - desvio da soma anual de 0,055 mm, máximo de 0,22 mm (0,013 %).
- **Precipitação** com 45 % de zeros, 25 % de valores pequenos de interpolação (exponencial de média 0,15 mm) e 30 % de
  gama (≈ 1.242 mm ano⁻¹). O arredondamento **puxa o total levemente para baixo**, porque há mais valores logo acima
  de zero do que logo abaixo do passo seguinte:

  | Passo | Viés anual | Desvio | Dias que trocam de classe no limiar de 0,5 mm (dia com precipitação) |
  |---|---|---|---|
  | 0,1 mm | −0,26 mm (−0,021 %) | 0,41 mm | 0,42 % |
  | 0,02 mm | −0,010 mm (−0,0008 %) | 0,08 mm | 0,09 % |
  | 0,01 mm | −0,003 mm | 0,04 mm | 0,04 % |

  O limite teórico desse viés é −q/2 por dia com precipitação positiva abaixo de q/2. Com q = 0,02, dá no máximo
  −3,65 mm ano⁻¹ num pixel com valor positivo minúsculo em todos os dias, o que não ocorre na prática.
- **Escrita sem `round()`:** se o inteiro for gravado truncando, sem arredondar, o erro vira viés: −q/2 por dia, ou
  −1,82 mm ano⁻¹ na ETo com q = 0,01. É o principal cuidado de implementação (§6).

**Conclusão:** com `round()`, o arredondamento não cria viés nas médias e nas somas das variáveis contínuas. Na
precipitação, o viés perto de zero é de cerca de 0,001 % do total anual com q = 0,02. É desprezível diante da incerteza
do pluviômetro (5 %).

## 5. Tamanho e cota

**Contas** (24.106 dias = 1961-01-01 a 2026-12-31, conferido; GB = 10⁹ bytes; retângulo inteiro da grade):

| Grade | Por banda, float32 | Por banda, 16 bits | 8 bandas, float32 | 8 bandas, 16 bits | 16 bandas, float32 | 16 bandas, 16 bits |
|---|---|---|---|---|---|---|
| 0,1° (394 × 394) *(desatualizado em 14/12/2026: a grade real é 452 × 391, 176.732 pixels, +12,2%; ver `PROTOCOLO_D39_GRADE_PROPRIA.md`)* | 14,97 GB | 7,48 GB | 119,7 GB | **59,9 GB** | 239,5 GB | 119,7 GB |
| 0,05° (788 × 788) | 59,87 GB | 29,94 GB | 479,0 GB | **239,5 GB** | 958,0 GB | 479,0 GB |

| Cenário | float32 | 16 bits | Cabe em 250 GB sem compressão? |
|---|---|---|---|
| Fase 1, 8 bandas a 0,1° | 119,7 | 59,9 | sim |
| Fase 1 com temperatura máxima e mínima do ar, DPV e ETo a 0,05° e 4 bandas a 0,1° | 299,4 | 149,7 | sim |
| Fase 1 (0,1°) + fase 2 (0,1°) | 239,5 | 119,7 | sim |
| Fase 1 (4 a 0,05° + 4 a 0,1°) + fase 2 (0,1°) | 419,1 | 209,6 | sim, apertado |
| Fase 1, 8 bandas a 0,05° | 479,0 | 239,5 | só se o projeto estiver vazio |
| Fase 1 (0,05°) + fase 2 (0,1°) | 598,7 | 299,4 | não |

Os números conferem com a emenda 1 do D39 (15,0 GB por banda a 0,1° e 59,9 GB a 0,05°) e com o B9 (~240 GB para
16 bandas).

**Como o Earth Engine conta (sem fonte oficial):**

- A página de cotas diz só que "cada asset tem um tamanho de armazenamento em bytes" e que conta contra o limite do
  dono. Não diz se o tamanho é comprimido.
- A página de COG diz que o asset registrado a partir de um COG no Cloud Storage "conta na cota de número de assets,
  não na de armazenamento".
- O campo `sizeBytes` existe no recurso REST de assets, mas a descrição dele não pôde ser lida nesta sessão.
- Não há fonte oficial sobre a compressão interna dos assets ingeridos. Por isso o tamanho contado fica em três
  hipóteses explícitas:
  - **H1, conta os bytes crus do retângulo:** 16 bits é exatamente a metade dos números acima.
  - **H2, conta só os pixels válidos, sem compressão:** as células com valor são 45,7 % da grade (70.982 de 155.236 no
    SAB_V1). A fase 1 em 16 bits fica em ~27 GB a 0,1° e ~109 GB a 0,05°.
  - **H3, conta o tamanho comprimido** (DEFLATE ou equivalente). Em campos **sintéticos** (contas, §4 do script), o
    16 bits comprimido ficou em 3–14 % do float32 cru, e o float32 comprimido em 16–39 %. O inteiro comprime melhor,
    porque a mantissa do float32 é ruído quase incompressível. Dados reais são mais ruidosos que o sintético. Com uma
    hipótese prudente de 10–35 % do float32 cru, a fase 1 em 16 bits ocuparia ~12–42 GB a 0,1° e ~48–168 GB a 0,05°.
    É uma faixa, não uma medida.
- **Para saber de fato:** gravar 1 a 3 dias de teste em 16 bits e em float32 no `SAB_SIM` e ler `sizeBytes` e
  `ee.data.getAssetRootQuota`. É uma gravação no Earth Engine e precisa do "pode gravar"; não foi feita.
- A cota dos 250 GB vale para o projeto inteiro. O que `clima-492922` já ocupa (`SAB_V1`, `SICSB_*`, `SAB_SIM` e
  outros) **não foi conferido**. Também não se sabe se o "GB" da página é 10⁹ ou 2³⁰ bytes: a diferença é de 7 %.
> Lido em 11/12: ver a nota da cota no fim deste arquivo (50.000 assets; uso e compressão medidos).
- **Limite de número de assets:** 10.000 por projeto, como no §1. A página não diz com todas as letras que cada imagem
  de uma ImageCollection conta como um asset, mas cada imagem gravada é um asset próprio. O número máximo de bandas por
  imagem não aparece nas páginas oficiais lidas, e precisa ser conferido antes de escolher "um mês por imagem"
  (248 bandas) ou "um ano por variável" (até 366 bandas).
- **Alternativa fora da cota:** COG no Cloud Storage registrado como asset, que conta só no número de assets. Exige
  faturamento no Google Cloud (custo de armazenamento) e um bucket em `us-central1` ou `us`. Fica como opção para o B9.

## 6. Como o usuário recebe o valor correto

1. **No Earth Engine (painel e rotinas):**
   - uma função única, `decodificar(img)`, lê `escala_<banda>` e `desloc_<banda>` das propriedades e confere com as
     constantes do código; se divergirem, para;
   - aplica `img.select(b).multiply(escala).add(desloc)`, renomeia a banda codificada `<nome>_cod` para o nome do
     padrão e marca `decodificada = true`;
   - o resultado sai em ponto flutuante, porque a multiplicação por um número fracionário já promove o tipo;
   - nenhum cálculo usa a banda `_cod` direto. As reduções (média, soma, `reduceRegion`) são feitas depois de
     decodificar.
2. **Downloads** (`getDownloadURL`, `Export.image.toDrive`, CSV do `sab_pedido.py`):
   - exportado sem decodificar, sai o inteiro cru. O tipo segue o da imagem: o guia de exportação manda fixar o
     `PixelType` com `toShort()` ou `toInt()`, e há erro de "tipos incompatíveis" quando as bandas misturam `UInt16`
     e `Byte`;
   - o SAB sempre decodifica antes de exportar. O usuário recebe o valor físico em float32 ou o número escrito no CSV,
     com as casas decimais do passo (2 casas; 3 no DPV; 4 em θ);
   - inteiro cru só sai em exportação técnica, com `formatOptions.noData` igual ao ausente reservado e com a escala
     escrita no nome do arquivo e no dicionário.
3. **Página do SAB:** recebe sempre o valor decodificado. O dicionário diz o passo de cada variável ("resolução de
   gravação: 0,01 °C") e que o valor está arredondado a esse passo.

## 7. Riscos e como evitar

| Risco | Efeito | Prevenção |
|---|---|---|
| Truncar em vez de arredondar | viés de −q/2 por dia (ETo −1,8 mm ano⁻¹ com q = 0,01) | `round()` antes de `toInt16`/`toUint16`; teste sintético compara com o float32 (média do erro ≈ 0) |
| Estouro ou saturação no cast | valor acima da faixa vira o máximo e o extremo se perde | `clamp` explícito à faixa válida (sem o ausente) e contagem de pixels cortados por dia, que deve ser 0; escalas com margem ≥ 1,8× |
| Valor ausente confundido com dado | −32768 vira −327,68 °C; 65535 vira 1.310,7 mm | no Earth Engine usar a máscara; nunca `unmask()` sem valor (o padrão é 0, que vira 0 °C ou 0 mm falsos); nos downloads, declarar `noData` |
| Dupla aplicação da escala | valor multiplicado duas vezes (25,34 °C vira 0,2534) | banda codificada com sufixo `_cod`; função única que exige `_cod` e marca `decodificada`; teste que compara o decodificado com uma faixa física |
| Escala esquecida (nenhuma aplicação) | 2534 lido como °C | o mesmo sufixo; o painel só lê pela função |
| Coeficiente diferente entre fontes | um passo de diferença (como sat-io × autor no BR-DWGD) | escala na propriedade do asset e no código, conferidas uma contra a outra |
| Média ou soma de inteiros fora do EE | em `int16`, soma direta estoura (32767) ou a média trunca | decodificar para float antes; em numpy, nunca `dtype=int16` no acumulador; tirar o ausente antes de reduzir |
| Pirâmides (`MEAN`) em inteiro | os níveis grosseiros ficam inteiros, com erro de até meio passo a mais | ler na escala nativa (0,1° ou 0,05°); `pyramidingPolicy` `MEAN` para variáveis contínuas |
| Mistura `int16`/`uint16` numa exportação | erro de tipos incompatíveis ou promoção a 32 bits | decodificar para float antes de exportar várias bandas juntas |
| Limiar de 0,5 mm | 0,09 % dos dias trocam de classe com q = 0,02 | o limiar em inteiro (k > 25) é o mesmo após decodificar; diferença desprezível diante da resolução do pluviômetro (0,1 mm) |
| Limite de assets (10.000 na página; 50.000 lidos no projeto em 11/12) | gravação diária não cabe nos 21.886 livres | vários dias por imagem (mês ou ano), decidido no B9 |

## 8. O que ficou sem confirmação

1. O tipo, o `scale_factor`, o `add_offset` e o `_FillValue` de cada variável **no netCDF** do BR-DWGD. Os tipos (16 e
   8 bits) e os ausentes foram deduzidos dos coeficientes e da auditoria do SAB. Para confirmar: `ncdump -h` num
   arquivo do autor.
2. Se a cota de 250 GB conta bytes **comprimidos** ou crus, e o que `sizeBytes` mede: não há texto oficial (§5,
   H1–H3).
3. A ocupação atual de `clima-492922` (armazenamento e número de assets) e se o projeto tem cota diferente da
   padrão: só com leitura de `getAssetRootQuota`, que precisa do Earth Engine.
4. O comportamento exato de `toInt16`/`toUint16` em valores fracionários e fora da faixa (truncar ou arredondar;
   saturar). A documentação da função não pôde ser lida nesta sessão. A recomendação (`round` + `clamp` antes) vale
   nos dois casos e deve ser conferida no teste sintético.
5. O número máximo de bandas por imagem de asset.
6. A incerteza do SMAP (0,04 m³ m⁻³) e as do ERA5-Land citadas na §3.2 são valores de referência conhecidos, não
   conferidos na fonte nesta sessão. Elas não mudam a escolha: o passo fica centenas de vezes abaixo.
7. Se a série do escoamento calibrado tem valores negativos, o que decide entre `uint16` e `int16`.

## 9. Fontes

**Earth Engine:**

- Cotas, revista em 09/12/2026 (250 GB e 10.000 assets por projeto, na página; o `clima-492922` tem 50.000, lido em 11/12; o projeto não comercial começa no nível
  Community): https://developers.google.com/earth-engine/guides/usage
- Níveis não comerciais (Community 150, Contributor 1.000 e Partner até 100.000 EECU-hora; não traz limite de
  armazenamento): https://developers.google.com/earth-engine/guides/noncommercial_tiers
- Exportação de imagens (`PixelType` por `toShort()`/`toInt()`, `noData` em `formatOptions`, `pyramidingPolicy`):
  https://developers.google.com/earth-engine/guides/exporting_images
- Upload por manifesto (tipos INT8 a FLOAT64, pirâmides MEAN/MODE/SAMPLE, `missingData`):
  https://developers.google.com/earth-engine/guides/image_manifest
- COG no Earth Engine ("conta na cota de número de assets, não na de armazenamento"):
  https://developers.google.com/earth-engine/guides/cog_overview
- Assets a partir de COG no Cloud Storage (bucket em `us-central1`/`us`; faturamento):
  https://developers.google.com/earth-engine/Earth_Engine_asset_from_cloud_geotiff
- Recurso REST de assets (campo `sizeBytes`; descrição não lida):
  https://developers.google.com/earth-engine/reference/rest/v1/projects.locations.assets
- Erro "Exported bands must have compatible data types" (fonte secundária):
  https://developer.aliyun.com/article/902739

**BR-DWGD:**

- Catálogo da comunidade (escala e deslocamento por variável; GeoTIFF diários codificados):
  https://gee-community-catalog.org/projects/br_dwgd/
- Página do autor (assets `projects/ee-alexandrexavier/assets/BR-DWGD`, nota da v_3.2.2 sobre ganho e offset):
  https://sites.google.com/site/alexandrecandidoxavierufes/brazilian-daily-weather-gridded-data
- Repositório do autor: https://github.com/AlexandreCandidoXavier/BR-DWGD
- Xavier et al. (2022), Int. J. Climatol. 42:8390–8404, doi 10.1002/joc.7731:
  https://rmets.onlinelibrary.wiley.com/doi/abs/10.1002/joc.7731
- No SAB: `sab_pedido.py` (linhas 97 e 1014–1037), `entrega/base_07/03_matriz_gfs_v2_1.py` (207–217),
  `entrega/base_07/08_auditoria_completa_SAB.py` (966–999) e `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` (RMSE
  da v_3.2.4).

**Incerteza e empacotamento:**

- WMO-No. 8 (CIMO), vol. I, cap. 1, Anexo 1.A:
  https://old.wmo.int/extranet/pages/prog/www/IMOP/publications/CIMO-Guide/Prelim_2018_ed/8_I_1_en_MR_tc.pdf
- ECMWF, netCDF empacotado em inteiros de 16 bits com `scale_factor`/`add_offset`:
  https://confluence.ecmwf.int/spaces/CKB/pages/55121920/What+are+NetCDF+files+and+how+can+I+read+them

**Extremo diário:**

- Revista Pesquisa FAPESP nº 326 (mar/2023), pp. 50–53: 683 mm em Bertioga e 627 mm em São Sebastião (Cemaden), em
  cerca de 24 h, em 18–19/02/2023 (PDF no site revistapesquisa.fapesp.br).

## 10. Segunda conferência das contas

- 394² × 24.106 × 4 = 14.968.476.064 B (14,97 GB).
- 788² × 24.106 × 4 = 59.873.904.256 B (59,87 GB).
- 16 bits: metade de cada valor.
- 8 bandas a 0,1° em 16 bits: 59,9 GB.
- Cenário misto com a fase 2: 4 × 29,94 + 12 × 7,48 = 209,6 GB (em float32: 4 × 59,87 + 12 × 14,97 = 419,1 GB).
- Faixas:
  - 65534 × 0,02 = 1.310,68;
  - 32767 × 0,01 = 327,67;
  - 65534 × 0,001 = 65,534;
  - 65534 × 0,0001 = 6,5534.
- Os coeficientes do BR-DWGD reproduzem as faixas da auditoria do SAB (0–450 mm; −20 a 50 °C; 0–100 %; 0–13 mm;
  0,1–40 MJ m⁻²; 0–15 m s⁻¹).
- O script foi rodado do início ao fim; a saída está em `saida_contas.txt`.

## Nota de auditoria (11/12/2026, ~14h17 de Brasília)
- Nos trechos sobre o BR-DWGD, `pr`, `Tmax`, `Tmin`, `RH`, `u2`/`U2`, `Rs` e `ET` são os nomes das bandas do asset do autor (`ET` = evapotranspiração de referência), não os nomes do SAB (regra 6).
- Os tipos de pixel do BR-DWGD no Earth Engine (pr, Tmax e Tmin em 16 bits; RH, u2, Rs e ET de 0 a 255) estão confirmados pela auditoria de 22/10 citada acima.
- Correções da auditoria do dia aplicadas: diferença no Rs (0,057 MJ m⁻²), margem mínima 1,8×, faixa plausível do DPV até ~8 kPa, contagem de imagens com 16 bandas e a ressalva do limite de assets.

## Nota da cota lida no Earth Engine (11/12/2026, ~16h17 de Brasília; nenhuma regra muda)
Leitura só de consulta, tarefa `d39_cota_ee` (item 8 do "Pode tudo" de 16h00; rodada de 16h09 a 16h11),
resultado em `pesquisa/resultados_d39/COTA_EE.md`. Responde aos itens 2 e 3 do §8 e corrige o §1 e o §5:
- **Cota do projeto** (`getAssetRootQuota`): 28.114 de **50.000 assets** (56,2%) e 114,99 GB de **268,44 GB**
  (42,8%). Os 268.435.456.000 bytes são 250 × 2³⁰: o "250 GB" da página é em GiB. Livres: **21.886 assets** e
  **153,44 GB**.
- **As imagens das coleções contam como assets:** os 28.114 são os 13 assets da raiz, as 19 coleções dentro de pastas e 28.082 imagens (SAB_V1 sozinha tem 24.101).
  O limite de 10.000 do §1 não é o deste projeto.
- **A cota conta o `sizeBytes`, e há sinal de compressão (H3 do §5):** a soma dos `sizeBytes` lidos (114,99 GB) é o uso da cota. A SAB_V1
  (16 bandas float32, 394 × 394) ocupa 96,20 GB em 24.101 imagens, em média 3,99 MB por imagem, **40,2%** *(desatualizado em 14/12/2026: medido na grade 394 × 394 da época; na grade real de 452 × 391 fica ~35,3%)* dos 9,94 MB
  crus, abaixo dos 45,7% da H2 (só pixels válidos), o que indica compressão. Medida só para float32; o 16 bits não foi medido.
- **Consequências para o B9 (proposta, não decisão):**
  - uma imagem por dia em 1961–2026 (24.106) não cabe nos 21.886 assets livres; vários dias por imagem (por mês: 792
    imagens) resolvem, e o número máximo de bandas por imagem continua sem confirmação (§8);
  - fase 1 a 0,1° (8 bandas): com a taxa medida do float32, ~48 GB mesmo em float32; em 16 bits, no máximo isso
    (provavelmente menos, §5). Cabe nos 153,44 GB livres;
  - fase 1 a 0,05°: ~192 GB em float32 com a mesma taxa (não cabe); em 16 bits, entre ~48 e ~96 GB se o inteiro
    ficar entre 20% e 40% dos seus 239,5 GB crus (o float32 medido ficou em 40%), faixa não medida. Só um teste de 1 a 3 dias em 16 bits no `SAB_SIM` mede,
    e isso precisa do "pode gravar".

