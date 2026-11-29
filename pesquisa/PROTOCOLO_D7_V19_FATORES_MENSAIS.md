# Protocolo D7: V1.9, chuva de 2026 corrigida mês a mês pelos próprios pluviômetros (teste fora da amostra)

**Pedido do responsável (29/11/2026):** "Quero que faça tudo de acordo como acha melhor para que os dados fiquem os mais
precisos possíveis." Motivo técnico: o D5 mostrou que as razões fixas da V1.8 (região × mês, tiradas de 2021–2025)
acertam a média do ano, mas erram muito mês a mês em 2026 (ex.: maio CO +36 e SE +37 p.p.; julho NE −21).

Congelado num commit **antes** de rodar. Só leitura; usa os dados já baixados do D5 (ANA, séries diárias 2025–2026, e a
grade do SAB no pixel de cada posto). **Nada é gravado sem autorização do responsável.**

## Método V1.9 (candidato)
Para cada posto p e mês m com par (2025 e 2026 completos): alvo do produto em 2026 = posto₂₀₂₆ × (BR-DWGD₂₀₂₅ ÷
posto₂₀₂₅) no mesmo mês (o que o padrão do banco observado diz que o pixel deveria ter, tirando o erro ponto × pixel).
Fator do mês e da região: **f(r, m) = Σ alvo ÷ Σ V1.7₂₀₂₆** nos postos de calibração da região r no mês m (≥ 15 postos;
senão, o fator da V1.8 revista), limitado a [0,5; 2,0]. V1.9 = V1.7 × f(r, m). Só vale para os meses já cobertos pelos
pluviômetros (correção retroativa dos dias provisórios quando a ANA entrega o mês); nos meses sem pluviômetro, fica a
V1.8 revista.

## Teste (validação cruzada em 2 dobras)
Postos sorteados (semente 2026) em duas metades A e B. Calibra em A e confere em B; depois o contrário. Em cada metade
que confere, medidas do D5: Δ (mediana de δ dos postos, região e Brasil) e o **erro mensal** = média, nos meses × regiões
com ≥ 10 postos, do |razão das somas 2026 − 2025| (o relato mês a mês do D5), para V1.7, V1.8 revista e V1.9.

## Regra (fixada antes)
**V1.9 aprovada** se, **nas duas dobras**: (1) |Δ_V1.9| no Brasil ≤ |Δ_V1.8 revista| + 1 p.p. e ≤ 5 p.p.; (2) em ≥ 4 das
5 regiões, |Δ_V1.9| ≤ 5 p.p.; (3) o erro mensal da V1.9 cai ≥ 25% em relação ao da V1.8 revista. Senão, reprovada (fica
a V1.8 revista).

## Relatos
Fatores f(r, m) com todos os postos; dias de chuva (a V1.9 só multiplica: não muda a frequência de garoa, que é o C3G);
o INMET (D6) como conferência independente com os fatores tirados da ANA.
