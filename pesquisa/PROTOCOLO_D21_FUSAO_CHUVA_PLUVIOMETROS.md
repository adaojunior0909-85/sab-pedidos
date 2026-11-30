# Protocolo D21: chuva de 2026 juntada aos pluviômetros, dia a dia

Fixado em 30/11/2026, **antes** de rodar. Só leitura; o aprovado entra no pacote de 2026 (V1.8) e no motor diário.

## Por quê
Hoje a chuva de 2026 é o ERA5-Land corrigido por um fator do mês (V1.8 revista). Os produtos oficiais de chuva
(ex.: MERGE do CPTEC; CHIRPS) **juntam o modelo ou satélite com os pluviômetros todos os dias**, o que reduz muito o erro
diário. Temos acesso diário aos pluviômetros da ANA (telemetria, o mesmo serviço do D5: 1.964 postos em 2026).

## Método
- **F0:** V1.8 revista (sem pluviômetro).
- **F1, fusão pela razão:** em cada dia, razão pluviômetro ÷ grade nos postos (com 0,1 mm somado aos dois), interpolada
  por distância inversa (potência 2, raio de 50 km, mínimo 3 postos), aplicada à grade; fora do raio, a grade fica.
- **F2, fusão pela diferença:** o mesmo com a diferença pluviômetro − grade (limitada a não dar chuva negativa).
- Em ambos: chuva da grade = 0 e posto > 0 vira chuva só se ≥ 2 postos no raio concordarem; limite físico apenas ≥ 0.

## Teste (2026 até a data mais recente com posto; e 2021–2025 como réplica)
Validação cruzada **deixando postos de fora**: os postos são sorteados em 10 grupos espacialmente separados (blocos de
1°); cada grupo é retirado da fusão e serve de verdade. Medidas diárias por região: erro médio absoluto, correlação,
acerto de dia chuvoso (≥ 1, ≥ 10, ≥ 30 mm: probabilidade de detecção e de alarme falso); total mensal (regra do D5);
extremos (regra do D17).

## Regra de decisão
Entra o F1 ou o F2 (o de menor erro) se, nos postos deixados de fora, em todas as regiões com ≥ 15 postos: o erro
médio absoluto diário cair pelo menos **10%**; a detecção de dias ≥ 10 mm não piorar e o alarme falso não subir mais de
2 pontos; o total mensal continuar dentro da regra do D5. Operação: o motor diário passa a baixar os postos da ANA do
dia; sem posto disponível no dia, fica o F0 (e isso vai numa coluna).

## Emenda 1 (30/11/2026, antes de rodar): 1981–2026
A fusão é testada em **todos os anos de 1981 a 2026** (chuva do ERA5-Land calibrada como na V1.8, calculada para o
passado, juntada aos pluviômetros da ANA de cada dia), com a mesma validação deixando postos de fora; a regra vale em
cada década e em 2026. Assim a fusão também serve de alternativa para preencher falhas do histórico.

## Emenda 2 (30/11/2026, antes de rodar e de abrir os dados): detalhes da conta
Usa os dados do D17 (séries diárias da ANA 1961–2026 e a chuva nos pixels); a grade F0 é o X1 do D17 (V1.8 revista
calculada de 1981 a 2025; em 2026, a chuva gravada × razão).
- **Dia válido do posto:** status 1, como no D17. Entram todos os postos baixados com dado no dia.
- **Alinhamento do dia:** o pluviômetro lê às 7h (hora local) e o ERA5-Land soma de 0 a 24 h UTC. Antes de tudo, em
  1981–2010, mede-se a correlação diária posto × grade com o posto no mesmo dia (lag 0) e com a leitura do posto
  atribuída ao dia anterior (lag −1); fica o lag de **maior correlação mediana** entre os postos, para tudo (relatado).
- **Grupos da validação cruzada:** blocos de 1° × 1° sorteados em 10 grupos (semente 20261130); um posto só usa vizinhos
  de outros grupos (o grupo dele fica de fora) — é o mesmo que retirar o grupo inteiro. Distância mínima 1 km.
- **Chuva onde a grade é zero (< 0,1 mm):** a fusão só põe chuva se ≥ 2 vizinhos usados tiverem ≥ 1 mm; senão fica 0.
- **Células da regra:** região × período (1981–90, 1991–2000, 2001–10, 2011–20, 2021–25, 2026), com ≥ 15 postos
  avaliados. Em cada célula, contra o F0, nos postos deixados de fora:
  1. erro médio absoluto diário ≥ 10% menor;
  2. detecção de dias ≥ 10 mm (POD) ≥ a do F0 − 0,5 ponto; alarme falso (FAR) ≤ o do F0 + 2 pontos;
  3. total mensal (meses completos do posto): |Σ fusão ÷ Σ posto − 1| ≤ |Σ F0 ÷ Σ posto − 1| + 4 pontos;
  4. extremos: |Rx1day médio da fusão ÷ do posto − 1| ≤ o mesmo do F0 + 2 pontos.
  Passando F1 e F2, fica o de menor erro médio absoluto em 2011–2025.
