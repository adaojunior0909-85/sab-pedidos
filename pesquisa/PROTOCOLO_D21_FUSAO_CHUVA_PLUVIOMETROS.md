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
