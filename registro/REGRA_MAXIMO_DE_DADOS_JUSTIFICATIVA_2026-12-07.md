> **Nota (07/12/2026, ~18h, Brasília):** adotada pela emenda 12 do D37, com uma mudança: a falha máxima ficou em **3 dias seguidos** (antes, "nenhuma falha de 5 ou mais"), para cumprir também a regra "3/5" da OMM.

# A regra "máximo de dados por variável + mês válido com ≥ 90%" está correta? Justificativa estatística e da literatura (07/12/2026)

**Resposta curta:** sim, é correta, desde que cinco cuidados sejam cumpridos. Três já estão no SAB e dois são novos
(itens 3.4 e 3.5), propostos aqui.

## 1. A regra
1. Cada variável usa **todo o período** de cada fonte, do início ao último mês publicado.
2. **Mês válido:** ≥ 90% dos dias com fonte e SAB e nenhuma falha de 5 ou mais dias seguidos. A comparação é
   **pareada**: fonte e SAB são somados ou médios nos mesmos dias.
3. O mês que não passa ou ainda não existe fica de fora, sem quebrar nada. 2026 entra com os meses válidos, e o ano
   inteiro entra em janeiro de 2027.

## 2. Por que é correta

### 2.1 Usar o máximo de dados
- **Poder estatístico.** O erro do estimador cai com a raiz do número de unidades independentes. Mais anos e mais
  estações estreitam o intervalo de confiança e reduzem o risco de perder uma piora real.
- **Variabilidade do clima.** Um período curto pode pegar só anos de El Niño ou só anos secos. A OMM recomenda a série
  mais longa possível e homogênea (WMO-No. 100, *Guide to Climatological Practices*, 2018; WMO-No. 1203, 2017).
- **Erros raros e extremos** (p99, Rx1day, R95p) precisam de muitos anos para ter amostra.

### 2.2 Por que fontes com fins diferentes não distorcem a decisão
- A decisão do SAB_V2 é **atual × versão nova**. As duas versões são comparadas **nos mesmos pares** (mesma
  estação, mesmo dia, mesma fonte). Isso é um **desenho pareado**: tudo o que é comum às duas versões (o período, a
  estação, o clima daquele ano) se cancela na diferença.
- Por isso a fonte A terminar em 2014 e a fonte B em 2026 **não enviesa** a comparação. Cada uma é uma verdade
  independente, avaliada só no período dela.

### 2.3 A regra do mês com ≥ 90%
- **Referência da OMM** (WMO-No. 1203, 2017, valores mensais a partir de diários): o mês é descartado com 11 ou mais
  dias faltando ou 5 ou mais seguidos (regra "11/5"). A regra antiga era a "3/5" (WMO-No. 341, 1989).
- **A nossa** (≥ 90%: no máximo 3 dias faltando num mês de 30; nenhuma falha de 5 seguidos) é **mais exigente que a
  atual da OMM** e quase igual à antiga.
- **Sem preencher dias faltantes.** Na comparação pareada não é preciso imputar: o total ou a média são calculados nos
  dias que as duas séries têm. Imputar acrescentaria erro do método de preenchimento (Little e Rubin, *Statistical
  Analysis with Missing Data*, 2019).
- **Sensibilidade obrigatória** com 100% e ≥ 80% (emenda 11). Se a conclusão muda com a regra, o caso é marcado.

### 2.4 2026 parcial
- Na comparação pareada (atual × V2), 2026 com 11 meses é válido: as duas versões são vistas nos mesmos meses.
- O ano completo só existe em janeiro de 2027. Refazer nessa data é o procedimento correto, com teste independente
  que cresce com o tempo, como no teste em amostra separada de Klemeš (1986).

## 3. Os cuidados (onde a regra pode falhar e como evitar)

| # | Risco | Por que importa | Como o SAB trata |
|---|---|---|---|
| 3.1 | **Dependência entre dias e entre estações vizinhas** | Dias seguidos e estações próximas não são independentes. Contar cada par como independente dá IC falsamente estreito (Wilks, *Statistical Methods in the Atmospheric Sciences*, 2019) | ✅ já feito: bootstrap por blocos de 2° com todos os dias de cada estação juntos (Künsch 1989; emenda 4) |
| 3.2 | **Muitos testes ao mesmo tempo** (regiões × climas × métricas × períodos) | Com 100 testes a 5%, cerca de 5 "significativos" aparecem por acaso | ✅ já feito: correção de Holm (1979) |
| 3.3 | **Muito dado acha diferença minúscula "significativa"** | Com milhões de pares, p < 0,05 mesmo para diferenças sem importância prática | ✅ já feito: margens de não inferioridade do D38 (r 0,02; KGE 0,05; MAE 5%; \|viés\| 3 pontos), como nos testes de equivalência (Wellek, *Testing Statistical Hypotheses of Equivalence and Noninferiority*, 2010) |
| 3.4 | **Falta de dado que não é por acaso** | Se a estação falha justamente nos dias de chuva forte ou de calor extremo, o mês "válido" fica sem os extremos e a comparação fica otimista. A regra de 90% supõe que a falta é aleatória (MCAR; Little e Rubin 2019) | 🆕 **proposta:** como o SAB é completo, dá para testar. Em cada estação e mês, compara-se o SAB nos dias em que a estação falhou com o SAB nos dias em que ela mediu. Se a diferença for sistemática (bootstrap por blocos + Holm), a falta é "informativa": o mês sai e a estação é marcada. Assim o pressuposto vira teste |
| 3.5 | **2026 parcial × períodos completos** | Comparar a média de 2026 (jan–nov) com a de 1991–2020 (jan–dez) mistura estações do ano: dezembro, chuvoso no Centro-Sul, falta. O viés anual de 2026 sai distorcido | 🆕 **proposta:** quando 2026 for comparado com outro período, usam-se **os mesmos meses do calendário** nos dois (ou as anomalias sem o ciclo do ano). Na comparação atual × V2 isso não é preciso, porque já é pareada |
| 3.6 | **1 ano não é clima** | 2026 é um só ano (El Niño forte, estiagem no Sul). Bom para confirmar, fraco para decidir sozinho | ✅ regra já escrita: 2026 é teste **confirmatório**; a decisão usa todos os períodos com verdade (emenda 7) |
| 3.7 | **Troca da rede de estações** (automáticas a partir de 2000–2008) | A composição da amostra muda ao longo do tempo | ✅ estratos por período (1961–1980, 1981–2000, 2001–2025, 2026) e homogeneidade (D10, D38 §4) |
| 3.8 | **Ponto × pixel** (a estação mede um ponto; o pixel tem ~11 km) | Parte do erro diário é escala, não defeito | ✅ métricas também nas anomalias e no mensal; colocação tripla na umidade do solo (Stoffelen 1998) |
| 3.9 | **Verdade que não é independente** (as estações do INMET e da ANA estão dentro do BR-DWGD) | Em 1961–2025 a métrica fica otimista para o BR-DWGD | ✅ ressalva do D23 e do P2; independentes são 2026, as automáticas fora da grade e as bases externas |
| 3.10 | **Balanço anual com ano incompleto** (ET real = P − Q − ΔS) | Sem o ano hidrológico inteiro, a variação do armazenamento não fecha | ✅ espera: 2026 do balanço só com o ano completo (e a vazão consolidada da ANA, que atrasa: set/2027 na emenda 7) |

## 4. Conclusão
- A regra é **correta e mais rigorosa que a da OMM** para os valores mensais. Ela usa o máximo de dados de cada
  fonte e não enviesa a decisão atual × V2, porque a comparação é pareada.
- Ela fica **completa** com dois acréscimos:
  - o **teste de falta informativa** (3.4), que transforma o pressuposto "a falta é por acaso" em teste;
  - a **comparação de 2026 nos mesmos meses do calendário** (3.5) sempre que 2026 for posto ao lado de outro período.

## Referências
- Durre, I. et al. (2010). Comprehensive automated quality assurance of daily surface observations. *J. Appl. Meteor. Climatol.* 49.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scand. J. Statist.* 6.
- Klemeš, V. (1986). Operational testing of hydrological simulation models. *Hydrol. Sci. J.* 31.
- Künsch, H. R. (1989). The jackknife and the bootstrap for general stationary observations. *Ann. Statist.* 17.
- Little, R. J. A.; Rubin, D. B. (2019). *Statistical Analysis with Missing Data*, 3ª ed. Wiley.
- Maraun, D.; Widmann, M. (2018). *Statistical Downscaling and Bias Correction for Climate Research*. Cambridge.
- Stoffelen, A. (1998). Toward the true near-surface wind speed: error modeling and calibration using triple collocation. *J. Geophys. Res.* 103.
- Wellek, S. (2010). *Testing Statistical Hypotheses of Equivalence and Noninferiority*, 2ª ed. CRC.
- Wilks, D. S. (2019). *Statistical Methods in the Atmospheric Sciences*, 4ª ed. Elsevier.
- WMO (2017). *WMO Guidelines on the Calculation of Climate Normals* (WMO-No. 1203).
- WMO (2018). *Guide to Climatological Practices* (WMO-No. 100).
