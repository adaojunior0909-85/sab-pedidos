# Protocolo D22: balanço hídrico fechado (chuva, ET, escoamento e água do solo coerentes)

Fixado em 30/11/2026, **antes** de rodar. Só leitura; o aprovado entra no SAB_V2 (1961+) e no pacote de 2026.

## Por quê
Chuva, ET real, escoamento e umidade do solo são corrigidos cada um à parte (V1.8, D9, D11, D12, D13, D14) e podem se
contradizer. Em cada pixel-mês o balanço é: **chuva = ET real + escoamento superficial + subsuperficial + variação da
água do solo (0–100 cm) + resíduo** (o resíduo inclui a água que vai abaixo de 1 m).

## Etapa A: quanto o balanço não fecha hoje (descritivo)
Resíduo mensal e anual (mm e % da chuva) nas 897 bacias (dados do D12) e no censo por estado, por região, estação e
década, com os métodos atuais e com os já aprovados (E3 + R2).

## Métodos (aplicados DEPOIS das correções de cada variável)
- **B0:** sem fechamento.
- **B1:** a chuva fica (é a observada); o resíduo do **ano** é repartido entre ET e escoamento na proporção da incerteza
  de cada um (o erro medido contra o balanço das bacias e os rios), mês a mês proporcional a cada um; respeitando os
  limites físicos (escoamento superficial ≤ chuva do dia; ET ≤ ETo).
- **B2:** só o escoamento absorve o resíduo do ano (a ET fica a do D14).

## Regra de decisão
Entra o B1 ou o B2 se, nas bacias de teste (as mesmas divisões do D12: bacias novas, região de fora, 2011–2018 e
1961–1979): (1) a mediana do |resíduo| anual cair pelo menos **50%**; (2) o KGE contra os rios não cair mais de 0,02
em nenhuma região; (3) o |viés| da ET contra o balanço das bacias não piorar mais de 2 pontos; (4) nenhum limite físico
violado. Se nenhum passar, o B0 fica e o resíduo por região vira aviso no dicionário.
