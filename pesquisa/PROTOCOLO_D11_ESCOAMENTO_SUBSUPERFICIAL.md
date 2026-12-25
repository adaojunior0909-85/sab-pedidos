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

## Nota datada de 24/12/2026: código do degrau 2 (R2A), sem rodar
**Autorização do responsável:** item 16 do código único de 24/12/2026, 11:49:25 UTC: "R2A do D11 como já está escrito (R-1), agora só o código e o teste." (texto inteiro no fim do PROTOCOLO_D38 e no registro/SAB_V2_DECISOES.md, nº 415)

A emenda 3 não muda. O código está no `pesquisa/sab_v2/agua_solo_v2.py` (piso, ajustar_piso e testar_r2a), com teste antes e só dados inventados. Leituras do que a emenda não diz (⚠), fixadas antes de rodar:

1. **Metades:** sorteio com a semente 20261130, por região hidrográfica do CAMELS-BR em ordem de nome; com número ímpar, a bacia a mais fica no ajuste.
2. **Ajuste:** com 1981–2018, o período do D11. O (a, b) sai de uma grade de 0,05 (a de 0 a 1, b de −1 a 1), refinada em 0,01; no empate, o piso mais perto do 0,5 do R2. Se o (a, b) escolhido cair na borda da busca, isso sai escrito no resultado.
3. **Teste:** só na outra metade, em 1981–2018 e em 1961–1979, com pelo menos 24 meses de vazão, como no D9. A regra vale em toda região com bacia na metade de teste, com o número de bacias ao lado: há regiões com poucas (Paraguai, 2; Nordeste oriental, 6; Parnaíba, 9).
4. **Fator:** entre o piso e 2, por pixel; o piso usa a aridez do pixel, e a bacia é a média dos pixels pelo peso.

Regra 5: o R2A não rodou. O que já foi visto e motivou a escada são os números do R0 e do R2 por região. Nada aqui é o "pode gravar" do V2.

## Nota datada de 25/12/2026: a base da aridez do R2A (nº 460)
**Decisão do responsável:** o toque dele em 25/12/2026, 15:10:19 UTC (12h10 de Brasília), na opção "Sim, o recomendado" do cartão "Gravar os itens 7, 9 e 12 e usar o SAB_V1 na aridez?". O texto da opção era: "Gravo 7, 9 e 12 já corrigidos. A aridez usa o SAB atual, 1991 a 2020 (precipitação ÷ evapotranspiração de referência)."

A aridez de cada pixel é a soma da precipitação dividida pela soma da evapotranspiração de referência de 1991 a 2020, as duas do SAB_V1 como é entregue nos pedidos (`sab_pedido.colecao`), na grade do V2. Fixa o que a emenda 3 não dizia: de que base saem as duas.

- ⚠ Decidido pela recomendação (rever), não estava no cartão; como o D12 já faz no código: a evapotranspiração de referência média anual é de no mínimo 1 mm.
- ⚠ No Sul, os degraus do vento do BR-DWGD (outubro de 1969 e janeiro de 2006) entram na evapotranspiração de referência; o de 2006 está dentro de 1991–2020.
- ⚠ O degrau do vento do Centro-Oeste (outubro de 2000) também está dentro de 1991–2020; o SAB_V1 não o corrige.
- ⚠ O dia sem valor numa das duas sai só da soma dela.

**Não muda:** o ajuste, os limites, a regra, a semente e os períodos da emenda 3. Regra 5: o R2A não rodou; os números do R0 e do R2 por região já tinham sido vistos. Nada aqui é o "pode gravar" do V2.
