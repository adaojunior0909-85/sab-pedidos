# Protocolo D23: validação diária e mensal do histórico e de 2026 contra as estações do INMET (1961–2026)

Fixado em 30/11/2026, **antes** de rodar. Pedido do responsável: "quero todos os valores separados por diário e mensal,
tudo salvo". Só leitura (Earth Engine e o Drive do responsável). É relato (não muda o banco); alimenta o
`registro/ESTATISTICAS.md`, o D10 e o SAB_V2.

## Dados
- **Estações:** as 626 convencionais do INMET (BDMEP, diários 1961–2026; arquivo "BDMEP conv.zip" na pasta SAB INMET do
  Drive do responsável, lido pelo link). Leitura e controle de qualidade iguais aos do D6C (`decisiva_d6c_dados.py`):
  Tmax e Tmin entre −10 e 50 °C, UR entre 0 e 100, vento entre 0 e 40 m/s, chuva entre 0 e 500 mm; radiação pela
  insolação (Angström, 0,25 + 0,50 n/N); vento a 2 m = vento × 0,748; VPD e ETo FAO-56 com os dados da estação.
- **SAB:** os valores gravados no pixel de 0,1° que contém a estação, todos os dias de 1961 a 2026 (sem os dias de
  previsão): pr_mm, tmax_C, tmin_C, RH, vpd, rs, u2, et_potencial.

## Medidas (por variável; Brasil, região, década e 2026 à parte)
- **Diário:** pares estação-dia com os dois valores. Viés (média de SAB − estação; % na chuva e na ETo), EMA, RMSE,
  correlação dos valores e correlação das anomalias (menos a média do mês do calendário da própria estação).
  Chuva também: acerto de dia chuvoso (≥ 1 mm e ≥ 10 mm: detecção e alarme falso) e a correlação com a leitura da
  estação no mesmo dia e no dia seguinte (relato do alinhamento do dia: a convencional lê às 12 UTC).
- **Mensal:** médias do mês (≥ 25 dias válidos; chuva só com todos os dias), com as mesmas medidas.
- Estações com < 365 dias válidos de uma variável ficam fora dela.

## Ressalva (dita no resultado)
Estação mede um ponto; o pixel representa ~11 km. Parte do erro diário é essa diferença de escala, não erro do SAB;
por isso o número que importa para comparar é o mensal, e o diário mostra o quanto se pode confiar dia a dia.
