# Protocolo D5: os pluviômetros da ANA de 2026 contra a V1.7 (gravada) e a V1.8 (proposta)

**Pedido do responsável (29/11/2026):** "Não tem os dados dos pluviômetros da ANA de 2026? Foi comparado e será corrigido
conforme eles? [...] Preciso saber todas as lacunas possíveis antes de atualizar a versão 1.8" e "não conseguimos acesso a
todos os dados ou ao máximo de dados possíveis para reduzirmos o máximo os níveis de erro para a atualização 1.8?".

Congelado num commit **antes** de qualquer comparação com a grade. Antes deste commit só foi baixado um posto (771001,
jan–dez/2026) para conferir o formato da resposta da ANA (valores diários `Chuva01`…`Chuva31` e os status), sem
comparação nenhuma. Emenda só antes de rodar a etapa afetada, datada. Só leitura (ANA, Earth Engine). **Nada é gravado
no banco sem autorização do responsável.**

## Por que esta comparação responde à pergunta do ponto × 0,1°
Um pluviômetro mede um ponto; o pixel de 0,1° (~11 km) é uma média de área. O valor do pixel nunca é igual ao do posto,
nem no BR-DWGD (que é feito com esses mesmos postos). Por isso o D5 **não** compara o posto com o pixel em valor
absoluto. Para cada posto, compara:
- como o **BR-DWGD de 2025** (o banco, observado) se relacionava com aquele posto, nos meses m; e
- como a **V1.7 / V1.8 de 2026** se relacionam com o mesmo posto, nos mesmos meses m de 2026.

A diferença entre as duas relações tira o erro de representação do ponto (topografia, chuva local, posição do posto
dentro do pixel), que é o mesmo nos dois anos. O que sobra é o quanto 2026 se afasta do padrão do banco observado, que
é o que a V1.8 tenta corrigir.

## Dados (o máximo que a ANA entrega)
- **Postos:** todo o inventário de chuva da ANA (`HidroInventario`, tipo 2, todas as entidades responsáveis: ANA,
  CPRM/SGB, estados, empresas), no Brasil, sem data de fim ou com fim ≥ 2025. **Sem limite por estado** (o D1 tinha
  150) e **sem exigir série longa** (o D1 exigia 2010–2024).
- **Série:** `HidroSerieHistorica` de 01/01/2025 a 31/12/2026, valores diários e status. Nível consistido (2) quando
  houver; senão bruto (1). Em 2026 tudo deve vir bruto (relatado).
- **Mês completo:** todos os dias do mês com valor e status diferente de 0 (branco) e 3 (duvidoso). Só meses completos
  entram.
- **Par do posto:** os meses m completos **nos dois anos** (2025 e 2026), no posto e na grade. Posto entra com ≥ 3 meses
  pareados e com soma do posto ≥ 30 mm em cada ano nesses meses (evita razão explosiva só com meses secos).
- **Grade (Earth Engine, pixel do SAB que contém o posto):** chuva do banco `SAB_V1` (2025 = BR-DWGD; 2026 = V1.7
  gravada, só meses com todos os dias `provisoria_era5`); V1.8 = V1.7 × `RAZAO_CHUVA_C3[mês][região do estado do
  posto]` (a mesma tabela do motor V1.8, sab-motor#4); CHIRPS nos dois anos (relato).

## Medida
Para cada posto p e produto X, com os meses pareados M_p:
- r_X(p) = Σ X ÷ Σ posto − 1 (em %, somas nos meses M_p do ano do produto).
- δ_X(p) = r_X,2026(p) − r_BR,2025(p), para X = V1.7 e V1.8 (em pontos percentuais).
- **Δ_X** = mediana de δ_X nos postos da região (e do Brasil); IC 95% por reamostragem dos postos (2.000 vezes).

## Regra (por região e Brasil; ≥ 30 postos; fixada antes)
1. **V1.8 aprovada:** |Δ_V1.8| ≤ 5 p.p. **e** |Δ_V1.8| < |Δ_V1.7|.
2. **V1.8 piora:** |Δ_V1.8| > |Δ_V1.7| + 2 p.p. → a região fica com o fator 1 (igual à V1.7) até nova análise.
3. **Ajuste pelos pluviômetros indicado:** |Δ_V1.8| > 5 p.p. com o IC inteiro do mesmo lado de 0. Proposta de V1.9 com
   fator região × mês tirado dos postos de 2026, testado antes de gravar por validação cruzada (metade dos postos, por
   sorteio fixo, calibra; a outra metade confere; aprovado se reduzir |Δ| na metade que confere).
4. **Sem ganho:** qualquer outro caso (por ex. as duas dentro de 5 p.p. e a V1.8 sem melhorar): manter a V1.7 na região.
- **Recomendação de gravar a V1.8 (vai ao responsável):** Brasil = aprovada e nenhuma região em "piora". Se alguma
  região piorar, a V1.8 só segue com o fator 1 nela.

## Relatos (fora da regra)
- **Mês a mês** (Δ por região e mês): se as razões de 2021–2025 valem em 2026 (lacuna 2, estacionariedade).
- **Dias de chuva** (só meses com todos os dias status 1): número de dias ≥ 1 mm no pixel ÷ no posto, 2026 contra o
  BR-DWGD 2025 (lacuna 4, garoa; o C3G mexe nisso).
- **Escala:** dispersão de r_BR,2025 (erro típico ponto × pixel no próprio banco observado); pixels com ≥ 2 postos
  (média dos postos × pixel).
- **Cobertura:** postos por estado e mês; estados sem dado de 2026 (ex.: PR e PB na amostra de 29/11).
- **CHIRPS** de 2026 e 2025 pela mesma conta (testemunha independente da ERA5).

## Auditoria
Teste sintético antes dos dados reais (postos inventados sobre os pares reais, com erro de representação próprio de cada
posto: V1.7 −10% e fator 1,10 → tem de sair aprovada; V1.7 −10% e fator 1,40 → tem de sair piora); conta em dobro (outra implementação de δ); sensibilidade relatada: só postos com ≥ 6 meses;
sem os postos fora de mediana ± 5 desvios absolutos; só postos operados pela ANA/SGB.

## Limites conhecidos (vão no resultado)
- O BR-DWGD de 2025 usou esses postos (dentro da amostra); a V1.7/V1.8 de 2026, não. Isso deixa o 2025 mais perto do
  posto na dispersão, mas a mediana (o viés) é o que a regra usa.
- Os dados de 2026 da ANA são brutos e chegam com atraso (na amostra de 29/11, até junho–setembro).
- O fim de 2025 do BR-DWGD tem rede rala (relatório v_3.2.4): relatado por mês.

## Ordem
1. Inventário e séries (ANA; pode rodar fora da fila, sem Earth Engine) → 2. grade pela fila (Earth Engine) →
3. análise. Resultados em `pesquisa/resultados_decisiva/RESULTADOS_D5.md` e `pesquisa/resultados_decisiva/d5/`.
