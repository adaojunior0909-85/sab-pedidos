# Protocolo D20: o mesmo "dia" para todas as variáveis (janela 12–12 UTC)

Fixado em 30/11/2026, **antes** de rodar. Só leitura; o aprovado entra no SAB_V2 (1961 em diante) e na V1.8 (2026).

## Por quê
- 1961–2025: a chuva é a do BR-DWGD, acumulada das **12h UTC de D−1 às 12h UTC de D**; as variáveis do ERA5-Land
  (ET real, transpiração, escoamentos, umidade e temperaturas do solo e da folha) são do dia **0–24h UTC**.
- 2026: a chuva também passa a 0–24h UTC (ERA5): a janela da chuva **muda** em 01/01/2026.
- A defasagem de 12 h explicou ~32% dos casos de escoamento acima da chuva (auditoria do D9) e é ruído dia a dia entre
  chuva, escoamento, umidade e ET.

## Método
Com o **ERA5-Land horário** (`ECMWF/ERA5_LAND/HOURLY`), recalcular as variáveis do ERA5 na janela da chuva:
acumuladas (ET, transpiração, escoamentos; e a chuva de 2026) = soma das 12h UTC de D−1 às 11h59 UTC de D; de estado
(umidade e temperaturas do solo e da folha) = média na mesma janela. A calibração de cada variável é refeita nessa
janela (mesmos métodos já aprovados: E3, R2 ou o que vier, D13).

## Teste (amostra dos 2.000 pixels do D9-B, todos os dias de 2001–2005 e 2021–2026, e censo por estado)
- **J0:** como hoje (0–24). **J1:** tudo em 12–12.
- Medidas: correlação diária chuva × aumento da umidade 0–5 cm; casos de escoamento > chuva pela causa "janela";
  correlação diária chuva × escoamento; soma mensal de cada variável (não pode mudar além de ±1%, a janela só desloca);
  em 2026, chuva diária × pluviômetros da ANA (que leem às 7h locais = 10h UTC; relato do desvio de 2 h).

## Regra de decisão
O J1 é adotado se, no Brasil e em todas as regiões: (1) a correlação chuva × aumento da umidade 0–5 cm subir pelo menos
0,05; (2) os casos de escoamento > chuva pela janela caírem pelo menos 80%; (3) as somas mensais mudarem no máximo ±1%;
(4) em 2026 a correlação diária com os pluviômetros não cair. O custo (ERA5 horário, ~24× mais imagens) é relatado.

## Emenda 1 (30/11/2026, antes de rodar): 1961–2026
A amostra de dias passa a cobrir **todos os anos de 1961 a 2026** (12 dias sorteados por ano e por estação do ano, semente
20261130, nos 2.000 pixels; o ERA5 horário custa ~24× o diário, então se sorteiam dias, não anos).

## Emenda 2 (30/11/2026, antes de rodar a análise nos dados reais): estado no fim da janela; fator por pixel
O teste sintético da análise (chuva hora a hora conhecida) mostrou dois defeitos do método J1 como escrito:
1. **Variáveis de estado** (umidade, temperaturas): a **média** na janela 12–12 responde à chuva com meio dia de
   atraso (a correlação chuva × aumento da umidade CAIU de 0,85 para 0,61 no sintético). Passam a usar o **valor no fim
   da janela** (12h UTC do dia D, ERA5-Land horário); a média na janela fica como variante relatada (J1m).
2. **Acumuladas** (ET, transpiração, escoamentos; chuva de 2026): a razão dia a dia ERA5 12–12 ÷ 0–24 divide por quase
   zero e perde água (−25% no sintético). Passam a ser: ERA5 12–12 × **fator do pixel** (Σ gravado ÷ Σ ERA5 0–24 nos
   dias sorteados daquele pixel e variável), o que mantém a calibração e a média.
A regra de decisão não muda.
