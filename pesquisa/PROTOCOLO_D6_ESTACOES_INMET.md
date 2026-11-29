# Protocolo D6: as estações automáticas do INMET contra o banco, em todas as variáveis medidas

**Pedido do responsável (29/11/2026):** "tô bem preocupado em relação às demais variáveis" e "vamos comparar com o maior
número de dados possíveis e verificar os vieses e ajustar com todos os outros dados". O INMET recusa acesso daqui;
o responsável baixou no portal do INMET (Dados Históricos) os arquivos anuais das estações automáticas de **2025**
(595 estações) e **2026 até 31/10** (634 estações), hora a hora, e os pôs no Google Drive dele (pasta SAB_INMET).

Congelado num commit **antes** de qualquer comparação com a grade. Antes deste commit só foi lido o cabeçalho de dois
arquivos para conhecer o formato. Emenda só antes de rodar a etapa afetada, datada. Só leitura. **Nada é gravado no
banco sem autorização do responsável.** Os arquivos brutos do INMET não vão para o GitHub (687 MB); vão os totais
mensais por estação que o script tira deles, com o SHA-256 dos ZIPs.

## D6-2026 (agora): 2026 (V1.7 gravada) contra as estações, com 2025 (BR-DWGD) como régua
A mesma ideia do D5: o erro ponto × pixel é o mesmo nos dois anos e se cancela.

### Dia válido na estação (hora UTC, 00–23)
- Valores fora do físico viram falta: temperatura fora de [−10; 50] °C, umidade fora de (0; 100] %, vento fora de
  [0; 40] m/s, radiação horária fora de [0; 4.500] kJ/m² (negativos da noite viram 0), chuva horária fora de [0; 150] mm.
- **Tmax, Tmin, umidade, VPD, vento:** ≥ 20 horas com valor. Tmax = maior "máxima na hora anterior"; Tmin = menor
  "mínima na hora anterior"; umidade = média horária; vento a 2 m = média horária a 10 m × 0,748 (FAO-56, perfil
  logarítmico); VPD = e_s − e_a, e_s = média de e°(Tmax) e e°(Tmin), e_a = e_s × umidade/100.
- **Radiação:** todas as horas de 09 a 22 UTC com valor; soma do dia ÷ 1.000 (MJ/m²).
- **ETo (FAO-56 Penman-Monteith diária):** dia válido em todas as anteriores; altitude da estação; Ra pela latitude e
  dia do ano; Rso = (0,75 + 2×10⁻⁵ z) Ra.
- **Chuva:** as 24 horas com valor; soma.

### Mês válido e par
- Mês da estação: ≥ 25 dias válidos (média) ou todos os dias válidos (chuva).
- Grade (Earth Engine, pixel do SAB que contém a estação): `SAB_V1`, média mensal de tmax_C, tmin_C, RH, vpd, rs, u2,
  et_potencial e soma de pr_mm; 2025 = BR-DWGD; 2026 = V1.7, só meses com todos os dias `provisoria_era5`.
- Par da estação: meses válidos nos dois anos, na estação e na grade; ≥ 3 meses.

### Medida
- Temperaturas, umidade e VPD (aditivas): δ = média(grade − estação) em 2026 − média(grade − estação) em 2025.
- Radiação, vento, ETo e chuva (multiplicativas): δ = (Σ grade ÷ Σ estação − 1)₂₀₂₆ − (Σ grade ÷ Σ estação − 1)₂₀₂₅,
  em pontos percentuais.
- **Δ** = mediana de δ nas estações da região (e do Brasil); IC 95% por reamostragem das estações (2.000 vezes).

### Regra (por variável, região e Brasil; ≥ 15 estações na região, ≥ 30 no Brasil; fixada antes)
Tolerância T: Tmax e Tmin 0,5 °C; umidade 3 p.p.; VPD 0,1 kPa; radiação 5%; vento 10%; ETo 5%; chuva 5%.
- **OK:** |Δ| ≤ T.
- **Viés em 2026 (ajuste indicado):** |Δ| > T com o IC inteiro do mesmo lado de 0. Proposta de ajuste da variável
  naquela região pelas estações, testado antes de gravar por validação cruzada (metade das estações, por sorteio fixo,
  calibra o ajuste aditivo ou multiplicativo por região; a outra metade confere; aprovado se o |Δ| na metade que confere
  cair para ≤ T).
- **Inconclusivo:** qualquer outro caso.
- **Chuva:** além da regra acima, a regra do D5 para a V1.8 (V1.8 = V1.7 × razão da tabela do motor), como segunda rede
  independente da ANA.

### Relatos (fora da regra)
Δ mês a mês por região; a diferença absoluta (grade − estação) de 2025, que é o erro de representação do próprio banco;
estações por estado e mês.

### Auditoria
Teste sintético antes dos dados reais (estações inventadas sobre os pares reais com erro de representação próprio:
2026 com +1 °C na Tmax → tem de sair "viés"; sem viés → "OK"); conta em dobro (outra implementação de δ); sensibilidade
relatada: só estações com ≥ 6 meses; sem as estações fora de mediana ± 5 desvios absolutos.

### Limites conhecidos
- As estações do INMET entram no BR-DWGD de 2025 (dentro da amostra); em 2026 são independentes da V1.7.
- O dia da estação é o dia UTC; o do BR-DWGD segue as observações convencionais. A parte fixa dessa diferença sai no δ.
- 2026 vai até 31/10 (o arquivo do INMET) e a ERA5-Land até onde estiver gravada.
- Umidade do solo, ET real, escoamento, temperatura do solo e da folha não são medidas nas estações: ficam fora.

## D6-H (quando chegarem os anos 2010–2024): o degrau de 2020 nas outras variáveis
O mesmo teste do D1 com estações estáveis do INMET (≥ 11 meses válidos em cada ano de 2010 a 2024): salto de
(grade − estação) ou (grade ÷ estação) em 2020–24 contra 2010–19, para BR-DWGD, ERA5-Land, TerraClimate e NASA POWER.
- **DADOS (a grade erra):** |S_BR| ≥ T com IC de um lado só, e ≥ 2 famílias com |S| ≤ T/2.
- **CLIMA (as referências erram):** |S_BR| ≤ T/2, e ≥ 2 famílias com |S| ≥ T e IC de um lado só.
- **Inconclusivo:** o resto. Mesma auditoria do D1.

## Ordem e saída
1. Estações (local, dos ZIPs) → 2. grade pela fila → 3. análise. `pesquisa/resultados_decisiva/RESULTADOS_D6.md` e
`pesquisa/resultados_decisiva/d6/`.

## Emenda 1 (29/11/2026, ~17h30, ANTES de qualquer comparação com a grade; só o formato dos arquivos foi lido)
O INMET deixa a radiação horária **em branco** quando não há sol (de noite e, em parte dos dias, às 09 e às 22 UTC, no
amanhecer e no anoitecer): na estação A001, a hora 09 UTC tem valor em 25% dos dias e a 22 UTC em 54%, as de 10 a 21 UTC
em ~100%. A regra "todas as horas de 09 a 22 UTC" jogaria fora ~3/4 dos dias por falta que não é falta. Fica: **dia
válido na radiação = todas as horas de 10 a 21 UTC com valor; as horas em branco fora disso contam como 0**. O resto do
protocolo não muda.

## Emenda 2 (29/11/2026, ~18h30, ANTES de qualquer comparação do D6-H com a grade; só a disponibilidade das estações foi contada)
Com a regra "≥ 11 meses válidos em cada ano de 2010 a 2024", só 2 a 11 estações automáticas do INMET ficam estáveis por
variável (as automáticas têm falhas frequentes): o D6-H sairia inconclusivo por falta de estação, não pelos dados.
Fica: **ano válido = ≥ 9 meses válidos; estação estável = ≥ 6 anos válidos em 2010–2019 e ≥ 3 em 2020–2024** (Tmax 267
estações, UR 219, vento 246, radiação 136, ETo 104). O salto usa só os anos válidos. A regra antiga mais estrita (≥ 11
meses; ≥ 7 e ≥ 4 anos) é relatada como sensibilidade. Detalhes de implementação, escritos antes de rodar: mínimo de 15
estações por região e 30 no Brasil (como no D6); NASA POWER mensal no ponto (T2M_MAX_AVG, T2M_MIN_AVG, RH2M, WS2M,
ALLSKY_SFC_SW_DWN; VPD e ETo FAO-56 feitos com elas); ERA5-Land pelo DAILY_AGGR (média do mês dos valores diários; UR do
ponto de orvalho; vento das componentes × 0,748, como o motor; ETo FAO-56 com as médias mensais); TerraClimate (tmmx,
tmmn, vpd, vs × 0,748, srad, pet; UR = vap ÷ e_s). A chuva não entra (decidida no D1).

## Emenda 3 (29/11/2026, ~19h20, ANTES de qualquer comparação das convencionais com a grade): a rede CONVENCIONAL
O responsável obteve no BDMEP os diários das **estações convencionais** do INMET (626 estações, 1961 → 29/11/2026;
Drive SAB_INMET/"BDMEP conv.zip"). Entram no D6 como **segunda rede, independente das automáticas** (sensibilidade
relatada; a decisão continua a das automáticas, salvo se as duas redes discordarem, o que vai ao responsável).
Mesmas regras do D6 (mês válido com ≥ 25 dias; chuva com todos os dias; δ de 2026 contra 2025; tolerâncias), com:
Tmax, Tmin, UR média e chuva do próprio diário; vento médio a 10 m × 0,748; **radiação pela insolação (Angström,
FAO-56: Rs = (0,25 + 0,50 n/N) Ra)**; VPD e ETo FAO-56 como no D6. O histórico 1961–2025 das convencionais fica
guardado (valores mensais) para um teste futuro, com a ressalva de que essas estações são a base do BR-DWGD (dentro da
amostra).
