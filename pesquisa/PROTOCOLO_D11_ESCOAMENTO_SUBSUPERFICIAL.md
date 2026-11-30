# Protocolo D11: escoamento subsuperficial (o fator SMAP tira ~91% da água)

Fixado em 30/11/2026, **antes** de rodar (`pesquisa/escoamento/d11_extrair.py` e `d11_metricas.py`). Nada aqui muda
depois de rodar. Faz parte do plano do SAB_V2 ("as correções devem ser analisadas em todas as variáveis").

## Por quê
- Auditoria geral (`pesquisa/auditoria_v2/AUDITORIA_GERAL.md`, seção 1): o escoamento subsuperficial gravado é, na
  mediana, **0,08 a 0,10 vezes** o do ERA5-Land bruto em todas as décadas (faixa 5–95%: 0,00 a 0,86). É o fator
  SMAP/ERA5 da calibração (média mensal do SMAP L4 ÷ média do ERA5-Land), que aqui reduz em vez de aumentar.
- Contra a vazão de 512 rios (CAMELS-BR, 1981–2018), o escoamento total do SAB fica **35% abaixo** do rio (KGE 0,31);
  o ERA5-Land puro fica 10% abaixo (KGE 0,27); o D9 escolheu o E3 para o superficial (KGE 0,35, viés −36%).
  Esses números já eram conhecidos ao escrever este protocolo; os métodos R2 e R3 abaixo ainda não foram medidos.
- A "teto2" aprovada na K26 limita o fator a 2 por cima; não mexe onde o fator é pequeno (o caso aqui).

## Métodos (escoamento subsuperficial do mês, por pixel; o superficial é sempre o E3 do D9)
- **R0, atual:** o subsuperficial entregue hoje.
- **R1, sem fator:** o ERA5-Land puro (`sub_surface_runoff_sum` do `MONTHLY_AGGR`).
- **R2, fator limitado:** ERA5-Land × fator SMAP/ERA5 do mês (o mesmo da calibração), limitado a [0,5; 2].
- **R3, coeficiente do ERA5 × chuva do SAB:** (subsuperficial ÷ chuva do ERA5-Land no mês, limitado a 0–1) × chuva do
  SAB no mês.

## Avaliação
A mesma régua do D9: 512 bacias, 1981–2018, total mensal na bacia, KGE, viés e r; escoamento total = superficial E3 +
subsuperficial do método. Relato: soma do subsuperficial por mês do ano e por região, em relação ao R0.

## Regra de decisão (o R0 fica, a menos que um candidato seja claramente melhor)
Um candidato substitui o R0 se, **nas três janelas** (1981–2018, 1981–1999, 2000–2018):
1. a mediana do KGE subir pelo menos **0,05**; e
2. a mediana do |viés| não piorar.

Se mais de um passar, fica o de maior mediana do KGE em 1981–2018. Se nenhum passar, o R0 fica e o dicionário ganha o
aviso quantitativo (o subsuperficial é ~9% do ERA5-Land e o total fica abaixo dos rios).

## O que acontece depois
O método escolhido entra na V1.8 (2026 e previsão) e no SAB_V2 (1961 em diante), com as auditorias do plano e o OK do
responsável. A chuva efetiva não muda (depende só do superficial).

## Emenda 1 (30/11/2026, antes do teste histórico): 1961–1979
O R2 vale de 1961 em diante. Teste histórico contra a vazão de 1961–1979 (CAMELS-BR m³/s → mm) em
`pesquisa/escoamento/hist_escoamento.py`; a regra está no `pesquisa/PLANO_SAB_V2.md` ("Toda a parte histórica").

## Emenda 2 (30/11/2026, antes de rodar): sensibilidade do limite (só relato)
Pela regra "só limites físicos", o limite [0,5; 2] do R2 é testado com outros limites, na mesma régua (512 bacias,
1981–2018, superficial E3): **R2a [0,25; 4]**, **R2b [0,33; 3]**, **R2c [0,5; sem teto]**, **R2d [sem piso; 2]**.
Relato: se o KGE mediano no Brasil de todos ficar a ±0,03 do R2 e o |viés| a ±5 pontos, o limite não distorce o
resultado (fica registrado). Se algum ficar mais de 0,05 acima do R2 no KGE, o caso vai ao responsável. O D12 continua
sendo o substituto preferido (correção aprendida dos rios, sem limite fixo).

## Emenda 3 (30/11/2026, antes de rodar): sem divisas no mapa — a escada de decisão
O teste histórico (1961–1979) e a régua 1981–2018 mostram que o R2 piora no semiárido (Parnaíba, São Francisco,
Nordeste ocidental). Pela literatura de regionalização (Samaniego et al., 2010 e 2017; Mizukami et al., 2017), a
correção **não** é separada por região (isso cria descontinuidades artificiais nas divisas); ela tem de ser uma
função contínua das características físicas do lugar. Decisão do responsável (30/11): a escada abaixo, nesta ordem.
1. **D12** (modelo treinado com aridez, solo e relevo, contínuo): se passar, substitui o R2.
2. **R2A, piso contínuo pela aridez** (se o D12 não passar): o fator SMAP do mês, limitado por baixo por um piso que
   varia suavemente com o índice de aridez do lugar (IA = chuva ÷ ETo média 1991–2020):
   piso(IA) = mín(1; máx(0; a + b × ln(IA))), teto 2. Os 2 números (a, b) são ajustados em **metade das bacias**
   (sorteio por região, semente 20261130), maximizando a mediana do KGE do escoamento total (superficial E3 +
   subsuperficial), e testados na **outra metade** (e em 1961–1979).
   Regra: o R2A entra se, na metade de teste, (i) a mediana do KGE no Brasil ficar ≥ a do R2 − 0,01; (ii) nas regiões do
   semiárido (Parnaíba, São Francisco, Nordeste ocidental e oriental) o KGE não ficar mais de 0,02 abaixo do R0; (iii)
   nas demais, não mais de 0,02 abaixo do R2; (iv) o mesmo em 1961–1979.
3. **Se 1 e 2 falharem:** R2 igual no Brasil todo, com aviso no dicionário (o subsuperficial tende a sair alto no
   semiárido).
