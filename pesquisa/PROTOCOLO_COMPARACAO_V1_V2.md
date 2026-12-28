# Protocolo: comparação SAB_V1 × SAB_V2 nas 16 bandas (linha 10a)

Gravado em 25/12/2026 (nº 438), antes de qualquer número do SAB_V2 (regra 5). Fixado antes da validação cruzada do D39 (linha 7 da lista única do registro/CONTINUAR_AQUI.md).

**Autorização do responsável**, 25/12/2026, 07:30:05 UTC (04h30 de Brasília): "Pode, num commit só no validacoes-2, com revisão do decisor-sab e conferência no GitHub: gravar o protocolo da comparação SAB_V1 x SAB_V2 nas 16 bandas (linha 10a), do rascunho adiantar_v2/2_PROTOCOLO_COMPARACAO_V1_V2.md, com a opção 1 do item 6: o quadro informa e eu decido. Registrar no topo do SAB_V2_DECISOES e no diário. Sem rodar nada, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

## 1. Pergunta
Em cada variável, região, clima e década, o SAB_V2 é melhor, igual ou pior que o SAB_V1?

## 2. O que se compara
- As 16 bandas guardadas: precipitação; escoamento superficial; escoamento subsuperficial; temperatura máxima do ar; temperatura mínima do ar; temperatura do solo; temperatura da superfície; umidade relativa do ar; velocidade do vento a 2 m; radiação solar; déficit de pressão de vapor; evapotranspiração de referência; evapotranspiração real; transpiração; umidade volumétrica do solo de 0 a 5 cm e de 0 a 100 cm.
- 1961 a 2025, mesmos pixels, mesmos dias. Dia ou pixel que falta em um dos dois sai dos dois, com a contagem.
- Recortes: Brasil; 5 regiões; 5 classes de clima (`estratos.py`); décadas 1961–70 a 2011–20 e 2021–25.
- Sempre o valor do V1, o valor do V2 e a diferença, na unidade e em %.

## 3. Parte A: quanto mudou (vale para as 16, não diz quem é melhor)
Média, diferença média, diferença absoluta média, correlação diária, percentis 5 e 95, tendência por década, e a contagem de valores fora dos limites físicos.

**Nota de 25/12/2026 (nº 445; antes de qualquer conta):** no Sul, onde o vento a 2 m vem do BR-DWGD, a tendência por década do vento e a da evapotranspiração de referência que usa esse vento saem no quadro só com aviso (degraus de outubro de 1969 e de janeiro de 2006, que não são do clima). As outras medidas não mudam.

## 4. Parte B: quem é melhor (só onde há medida para comparar)
| Banda | Comparar com | Métrica principal e escala | Aviso |
|---|---|---|---|
| 8 bandas da grade própria (precipitação, temperaturas, umidade relativa, vento, radiação solar, déficit de pressão de vapor, evapotranspiração de referência) | **o quadro final do D39 (§4), sem conta nem classe nova** | as do D39: |viés|, nos dois períodos dele (PER-A, HOLM-1) | a década entra só como leitura; no quadro do D39, o déficit de pressão de vapor e a evapotranspiração de referência do BR-DWGD são recalculados, e não são a banda gravada no SAB_V1 |
| Escoamento total (superficial + subsuperficial) | vazão dos rios nas bacias do D12 (CAMELS-BR e ANA) | |viés| (vale o D38; o D37 usava KGE, que sai ao lado); mensal; decide em 1961–1979, 1981–2018 e 2019–2025, cada período por si (D37) | só nas bacias que não ajustaram o R2A (D11: metade é de ajuste); a outra metade, só leitura |
| Evapotranspiração real | precipitação menos vazão nas bacias (D14) | |viés|; ano hidrológico; decide em 1961–1979, 1981–2018 e 2020–2025, cada período por si (D37) | nos dois lados, decide o balanço com a precipitação do SAB_V1; com a do V2 sai ao lado, só leitura (D38, l.457). GLEAM e MOD16 saem ao lado, só leitura (⚠ no D38, l.197-203, eles podiam vetar no Brasil, mas ali era o teste do T2, que não entra na primeira gravação) |
| Umidade do solo de 0 a 5 cm | **só o SMAP L3 decide** (passagem da manhã), de 2015 em diante; o SMAP L4, que calibrou o SAB, e o ERA5-Land saem ao lado, só leitura | |viés| em m³/m³; diária; um período só, de 2015 a 2025 | a U0b está fora da primeira gravação (nº 415) |
| Escoamentos em separado, transpiração, umidade de 0 a 100 cm, temperaturas do solo e da superfície | sem medida suficiente | não há | só a parte A, com o aviso "sem verdade independente" |

## 5. Regra de leitura (bandas fora do quadro do D39)
- Classes do D38 §1.1, sem classe nova: **melhora** (intervalo de 95% inteiro do lado bom e p de Holm abaixo de 0,05); **não inferior** (a estimativa cai do lado bom e o limite ruim fica abaixo da margem); **veto** (piora acima da margem, intervalo inteiro do lado ruim e p de Holm abaixo de 0,05); o resto sai como **neutro ou aviso**. Neutro não quer dizer igual.
- Margens que já existem: |viés| 3 pontos, KGE e NSE 0,05, correlação 0,02, erro absoluto médio e raiz do erro quadrático médio 5% (D38 §1.2); umidade do solo, 0,005 m³/m³ (emenda 1 do D38, que trocou o 0,01 do §1.2). Os 0,2 °C do nº 404 valem só para as temperaturas máxima e mínima do ar, dentro do quadro do D39.
- Intervalo por blocos de 2°, 2.000 sorteios, semente 20261206 (D37). Nas bacias também, pela coordenada da bacia; só a que não tiver coordenada entra por unidade, marcada na tabela.
- Família de Holm: para cada variável, métrica e período, o Brasil, as regiões e os climas. A década não entra na família e não decide.
- Recorte com menos de 10 unidades (estações, bacias ou células do SMAP) é pequeno e só leitura: a região segue a classe de clima (D38 §1.1, item 5), e o clima com menos de 10 segue o Brasil (emenda 3 do D38).

## 6. O que acontece com o resultado (decidido pelo responsável, opção 1)
O quadro informa. Todo "veto" é mostrado com o valor e a diferença, e o responsável decide pelo quadro (D35). Nenhum resultado desta comparação trava a gravação sozinho.
A opção não escolhida era um "veto" no Brasil ou em uma região travar a gravação até ele decidir aquela banda.

## 7. Já visto antes desta regra (regra 5)
- D12: KGE mediano do M0 de 0,44, 0,44, 0,44 e 0,36 (V1, V2, V3, V5); no V4, 0,45, com |viés| de 30%.
- D14: |viés| mediano anual do T0 de 8,4%, 8,4%, 8,6% e 11,0% (V1, V2, V3, V5); no V4, 939 mm por ano e 11,2%.
- D13 (umidade do solo) e os testes B e T do D37.
- Nas 6 variáveis lidas do BR-DWGD, o SAB_V1 de 1961 a 2025 é o BR-DWGD dentro da máscara. Nos pixels sem BR-DWGD (classes C e fora da máscara) ele é o ERA5-Land calibrado (BR-4). O BR-DWGD usa estações do INMET e da ANA, e comparar com elas favorece o V1.
- A comparação com as estações é entre ponto e pixel de 0,1°.

## 8. Antes de rodar
Teste com dados inventados (diferença plantada, diferença zero, buraco de dados), revisão do decisor-sab e "pode" próprio para ler o Earth Engine.

## Nota datada de 26/12/2026, 14h38 de Brasília (nº 491): quais são os limites físicos (decisão dele)

Autorização: a mensagem dele de 26/12/2026, 17:38:07 UTC (14h38 de Brasília), no chat do projeto: "Decisão 1 (licenças), opção A. Decisão 2 (o que sai), opção A. Decisão 3 (limites físicos), opção A. Decisão 4 (leitura no Earth Engine), opção A. Valem os textos completos do arquivo SUAS_DECISOES. Não é o meu "pode gravar" do V2." Texto da opção: "Decisão 3, opção A. Pode usar na comparação V1 x V2 os mesmos limites físicos da montagem (montagem_v2.py), com teste antes, revisão do decisor-sab, nota no protocolo da comparação e registro, no validacoes-2. Nada roda com dado real."

A contagem de "valores fora dos limites físicos" usa a mesma conta da conferência da montagem do SAB_V2 (`pesquisa/sab_v2/montagem_v2.py`, `fora_dos_limites`): as faixas de `LIMITES_FISICOS`, as relações (escoamento superficial até a precipitação do dia; evapotranspiração real até a de referência no passo gravado; transpiração até a evapotranspiração real; déficit de pressão de vapor até a pressão de saturação na maior temperatura do ar do dia) e a folga de meio passo da banda. Vale para o V1 e para o V2. Antes, a comparação tinha faixas próprias, mais largas. **Regra 5:** nenhum número do V2 foi visto e nada rodou com dado real.

## Nota datada de 27/12/2026 (nº 527): dois limites físicos mudam, antes de qualquer conta
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d). Os limites são os da montagem (nº 491), revistos na nota do nº 527 do PROTOCOLO_D38: o déficit de pressão de vapor ganha o teto fixo de 12,34 kPa e, quando falta a mínima, usa a máxima; a transpiração perde o máximo fixo de 12 mm e vai até a evapotranspiração real. Valem para o SAB_V1 e para o SAB_V2. A conferência da conta do déficit de pressão de vapor é só da montagem. **Regra 5:** a comparação não rodou; os extremos do SAB_V1 já publicados (K19 e K26) foram lidos.

## Nota datada de 27/12/2026 (nº 532): como as unidades da parte B são montadas (PB-1 a PB-7)
**Autorização:** a autorização ampliada dele (nº 495, regra 0d) e o modo automático (nº 524, regra 0e). Regra 5: as regras estão no código enviado ao GitHub em 28/12/2026, 00:21:21 UTC, antes da validação cruzada em curso e de qualquer número do SAB_V2.

- PB-1 vazão do mês: como está guardada no repositório. 1961 a 2018 (CAMELS-BR): só mês com 25 dias observados ou mais. 2019 a 2025 (ANA): a média mensal publicada, a consistida quando existe; o serviço não diz quantos dias ela tem;
- PB-2 mês do SAB na bacia: o pixel vale se V1 e V2 têm todos os dias do mês nas bandas da conta; a bacia vale com 90% ou mais do peso, e a média é dos mesmos pixels nos dois, com os pesos refeitos; senão, o mês sai dos dois. ⚠ Escolha nova: nenhum protocolo fixa a cobertura espacial; e pede todos os dias do mês, mais do que os 90% dos dias das emendas 11 e 12 do D37 (a 12 reviu a 11);
- PB-3 mínimo por unidade e período: 36 meses no escoamento (D12, V4, e D37), 3 anos hidrológicos na evapotranspiração real (T3 do D37) e 100 dias no solo (U2 do D37); abaixo disso, a unidade sai do período. ⚠ No D37, o teste de 2020–2025 aceitava 1 ano; aqui são 3, porque num ano só a água guardada na bacia pesa no balanço;
- PB-4 ano hidrológico: outubro a setembro, com os 12 meses, levado para o ano em que termina (D14 e D37): 1961–1979 começa em 1961/62; 1981–2018, em 1980/81; 2020–2025, em 2019/20. O balanço é a precipitação do SAB_V1 menos a vazão, nos dois lados; com a do SAB_V2 e o GLEAM (até 2018), só leitura. O ano com balanço de 0 ou menos sai (D14). ⚠ O §4 do protocolo põe o MOD16 ao lado; o dado por bacia não está no repositório, e ele fica fora (só leitura, não muda decisão);
- PB-5 bacias: as 512 de avaliação do CAMELS-BR, as mesmas do R2A; as da metade de ajuste do R2A (agua_solo_v2.metades) saem só como leitura no escoamento;
- PB-6 região, clima e bloco da bacia: os do posto dela; se ele cai fora da máscara, os do pixel da máscara mais perto. ⚠ Escolha nova: no D37, a região era a do pluviômetro da ANA mais perto, e o clima, o do estratos.py na coordenada do posto;
- PB-7 solo: as 7.841 células de 3 × 3 pixels do D37 (U_celulas.csv), com a região e o clima de lá; por dia, a média dos pixels em que V1, V2 e SMAP L3 da manhã têm valor, com 5 dos 9 ou mais; de 31/03/2015 a 31/12/2025. O SMAP L3 entra sem filtro de qualidade, como no D13 e no D37. O SMAP L4 e o ERA5-Land (0 a 7 cm) saem ao lado, nos mesmos pixels e dias. ⚠ No D37, cada fonte tinha a média dos seus próprios pixels; aqui os pixels são os comuns às três. Valor de satélite ou de modelo fora de −0,5 a 1 m³/m³ sai.

**Escolhas novas, sem protocolo anterior:** a cobertura de 90% da bacia, todos os dias do mês, a região pelo pixel do posto e "5 dos 9 pixels" por dia no solo (no D37, 5 de 9 escolhia a célula, não o dia).
**Mudança no §4:** o MOD16 sai da tabela, porque o dado por bacia não está no repositório. Era só leitura e não decidia.
Nada aqui é o "pode gravar" do V2.
