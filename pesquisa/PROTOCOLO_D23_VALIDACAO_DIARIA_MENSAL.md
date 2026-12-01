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

## Emenda 1 (01/12/2026, autorizada pelo responsável; ANTES de extrair qualquer outra base): SAB × outras bases
Mesmas 626 estações e mesmos dias. Bases, cada uma no seu período:
- ERA5-Land diário (1961–2026): precipitação, temperatura máxima e mínima do ar, radiação solar;
- CHIRPS (1981–2026) e PERSIANN-CDR (1983–2026): precipitação;
- IMERG V07 (2001–2026): precipitação (soma diária das meias-horas);
- GLDAS 2.0 (1961–2014) e GLDAS 2.1 (2000–2026): precipitação, temperatura máxima e mínima do ar (dos 8 horários),
  radiação solar;
- NASA POWER (1981–2026, pela API pública, se acessível): as mesmas quatro variáveis.

Regras fixadas aqui:
1. **Mesma amostra:** cada base é comparada com o SAB só nos dias-estação em que as duas têm valor (o SAB do mesmo
   pixel), para o SAB e a base competirem nas mesmas condições.
2. **Dia da precipitação:** as outras bases usam o dia UTC (0–24 h) e a estação lê das 12 às 12 UTC. Para cada base,
   fica a defasagem (0 ou −1 dia) de maior correlação mediana em 1981–2000 (ou no primeiro decênio da base); o relato
   diz qual ficou. O mensal não depende disso.
3. **Medidas:** viés (valor e %), EMA, RMSE e correlação, diário e mensal (mês com ≥ 25 dias; precipitação com o mês
   completo), no Brasil, por região, por período (1961–1980, 1981–2000, 2001–2025, 2026) e para 2026 à parte (o único
   independente do BR-DWGD).
4. **Decisão descritiva:** em cada variável, o SAB "fica à frente" de uma base se a correlação for maior e o |viés|
   não for maior em mais de 2 pontos (ou 0,2 °C), diário e mensal. A tabela diz quantas bases o SAB supera em cada
   período, com destaque para 2026.

Ressalva no resultado: em 1961–2025, o BR-DWGD (a base do SAB) foi feito com estas estações; a comparação justa entre
as bases é a de 2026.
