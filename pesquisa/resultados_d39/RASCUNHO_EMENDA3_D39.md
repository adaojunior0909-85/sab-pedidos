# RASCUNHO da emenda 3 do D39: limites numéricos do controle de qualidade (§2b.2 e §3, passos 1 e 2)

**Situação: rascunho, não gravado no protocolo.** Pedido no item 7 do "Pode tudo, se pedir cadastro não pare…" do
responsável (11/12/2026, 16h00 de Brasília): redigir o texto. Gravar a emenda em `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`
e no topo do `registro/SAB_V2_DECISOES.md` precisa de outro "pode" dele (regras 0 e 9), depois dos downloads do §2b.1.
Nada aqui reprova estação, muda dado ou roda tarefa. Revisado pelo decisor-sab em 11/12 (16 correções aplicadas nesta
versão).

Marcas de origem de cada número:
- **[protocolo]**: já fixado no D39, D38, D35, D17 ou D10, só repetido aqui, com arquivo e linha.
- **[aplicado]**: definição operacional já usada no controle parcial de 11/12 (`qc_2b2/DEFINICOES_PRE_DADOS.md`), que a
  emenda só torna oficial, sem mudar nada.
- **[literatura, a conferir]**: valor de Durre et al. (2010, *J. Appl. Meteor. Climatol.* 49:1615) escrito de memória:
  o artigo está em www.ncei.noaa.gov, que a rede desta conversa não alcança. Cada um tem de ser conferido no artigo antes
  da gravação; se o artigo disser outro número, vale o do artigo.
- **[proposta]**: número ou regra nova, escolhida agora, com o motivo ao lado. É o responsável quem fixa.

## Escolha do responsável (12/12/2026, 02h34 de Brasília; ainda rascunho, nada gravado no protocolo)

"Versão auditada" (12/12 05h34 UTC = 02h34 de Brasília), resposta à lista das 17 escolhas no chat do projeto. Com isso,
as 17 escolhas são as da tabela "Recomendação auditada" abaixo, sem as alternativas:
- item 1: janela de 10 UTC de D−1 a 10 UTC de D só para a precipitação (não 12–12); variáveis do ar em 0–24 UTC;
- item 2: sem o limite de 0,10 no r; corrige só pelo critério do IC 95% fixado sem olhar os pares (o "número da melhora"
  do §3 deixa de existir);
- item 3: INMET nos 3 pares, como decisão já vista e declarada;
- item 11: vizinhas da mesma rede completadas com outras redes, como proposta nova declarada;
- itens 16 e 17 (umidade relativa do ar e vento): escolhidos como decisões próprias, fora da emenda 3, como o D39:229-231 pede; [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "como o D39:221-222 pede".]
- demais itens como na tabela.

Continua valendo: nada entra em `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md` nem em `registro/SAB_V2_DECISOES.md` antes
dos downloads do §2b.1, da conferência dos números de Durre et al. (2010) e do teste sintético; a gravação precisa de
outro "pode" dele. Onde esta seção, a tabela abaixo e as seções 0 a 9 diferem, vale esta seção, depois a tabela.

## Recomendação auditada (11/12/2026, ~21h10 de Brasília; ainda rascunho, nada gravado no protocolo)

"Pode, as duas" (12/12 00h09 UTC = 11/12 21h09 de Brasília), respondendo à recomendação de deixar a versão auditada da
emenda 3 no rascunho até os downloads do §2b.1 e a conferência de Durre et al. (2010). Auditoria por revisor separado
das 17 escolhas recomendadas em 11/12 ~20h40 (9 mantidas, 7 ajustadas, 1 trocada). Esta seção vale sobre as seções
abaixo onde as duas diferem. Escolha final de cada número continua com o responsável.

| # | Escolha | Recomendação auditada | Regra 5 |
|---|---|---|---|
| 1 | Janela do dia (item 3) | Só para a precipitação: 10 UTC de D−1 a 10 UTC de D, a hora da leitura da ANA (7h locais em UTC−3, lançada no dia da leitura; Cartilha do observador: pluviometria, ANA/SGB, 2024, p. 13 e 20; também `pesquisa/PROTOCOLO_D20_JANELA_DO_DIA.md:22`) e a das automáticas no BR-DWGD (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md:21`); convencionais do INMET (12 UTC) com deslocamento de 2 h declarado. Alternativa aceitável: 12–12 UTC, com as 2 h da ANA declaradas. Variáveis do ar em 0–24 UTC (BRDWGD:113-114). Declarar a troca de janela em 2026 (ERA5-Land em 00–24 UTC) e a mistura de janelas em P − Qs. | Justificar só por metadado; tirar do texto o item 0.4 como confirmação |
| 2 | Deslocamento por estação (item 3) | Sem o limite de 0,10 no r. Cada rede com o deslocamento da sua convenção documentada; corrigir uma estação só se, com ≥ 2 vizinhas de outra rede, o deslocamento alternativo vencer em todas e o IC 95% (reamostragem em blocos anuais) da diferença de r excluir 0; por trecho. Teste sintético antes. | O 0,10 foi escolhido depois de ver os pares: fere a regra 5. Se for mantido, só como desvio declarado |
| 3 | Fonte original dos 3 pares (item 2) | INMET nos 3 (82184 × 152003, 83225 × 1238029, 83867 × 2649021), por metadado; a série que sai não é vizinha da que fica. | Pares já vistos: decisão caso a caso declarada como desvio; efeito desprezível (r ≥ 0,99) |
| 4 | Faixas físicas (item 4) | Como no item 4, mais radiação solar < 0,03 × Ra → verificação (decisão de 30/11, `pesquisa/PLANO_SAB_V2.md:119`). Recorde mundial de precipitação em 24 h: 1.825 mm (OMM, conferido); 1.828,8 mm conferido no artigo de Durre et al. (2010) em 14/12/2026, Tabela 1 (`FALTA_PARA_RODAR_2026-12-13.md` l.43; marcado em 15/12). | Antes dos dados |
| 5 | Mínima acima da máxima (item 5) | Os dois valores do dia reprovados. | Antes dos dados |
| 6 | Linha reta (item 6) | 20 dias iguais também na umidade relativa do ar, no vento e na radiação; no vento, contar também as sequências de zero. | Antes dos dados |
| 7 | Status da ANA (item 6) | Só o status 1 no principal; sensibilidade com 1 e 2, como o D17 (`pesquisa/PROTOCOLO_D17_EXTREMOS_CHUVA.md:38-39`). | Decisão já gravada |
| 8 | Acumulados (item 6) | Como no item 6. | Antes dos dados |
| 9 | Zeros falsos (item 6) | Como no item 6. | Antes dos dados |
| 10 | Unidades trocadas (item 6) | Como no item 6. | Antes dos dados |
| 11 | Vizinhas (item 7) | Primeiro da mesma rede; com menos de 3, completar com outras redes, já com a defasagem corrigida. Estações a ≤ 1 km uma da outra não são vizinhas entre si. É proposta nova: muda o "mesmo do D38 §3" do D39:100 e o "com < 3, não julgada" (D38:77, D35:376). | Usou só as contagens de inventário (QC:50-53); declarar [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "do D39:99".] |
| 12 | Variáveis do ar diárias (item 7) | > 5 desvios robustos (MAD × 1,4826), por estação e mês do calendário, reprovado. | Antes dos dados |
| 13 | Precipitação mensal (item 7) | \|ln(estação ÷ mediana das vizinhas)\| > ln 2, declarado como diferente do D38. | Antes dos dados |
| 14 | Homogeneidade (item 8) | Como no item 8, com o vento em ln da razão, como o D10 (D10:49-50); vizinhas com quebra confirmada saem da referência antes de testar as outras. | Antes dos dados |
| 15 | Altitude e ilhas (item 9) | Mesmo relevo do SAB; as 4 ilhas só para conferência (A302 e 332000 ficam fora da extensão da grade). | Ilhas já vistas |
| 16 | Umidade relativa do ar (pendência 2 do PADRAO_NOMES) | Média diária como cada rede mede: convencional, a média diária do BDMEP (leituras de horário fixo); automática, média das 24 horas de 0–24 UTC; diferença entre redes declarada e testada na homogeneidade. Decisão própria, fora da emenda 3 (D39:229-231). | Sem influência de dado visto [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "(D39:221-222)".] |
| 17 | Vento (pendência 3 do PADRAO_NOMES) | Média escalar da velocidade medida, levada a 2 m pela eq. 47 da FAO-56 (0,748 a 10 m, tabela 2.9, conferido); altura do metadado de cada estação; sujeita à conferência com estações (D39:108). Decisão própria. | Sem influência de dado visto [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "(D39:107)".] |

Não conferido: todos os números de Durre et al. (2010) (ncei.noaa.gov bloqueado; nenhum outro caminho tentado), [Nota de 15/12/2026, sem apagar texto, sem decisão, modo seguir sozinho (regra 0b), sem 'pode' do responsável: conflito apontado: o pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md (l.3 e l.43-46) dá como conferidos no artigo, em 14/12/2026, os itens 1 a 4 do Durre (PDF trazido pelo responsável), e as l.46, 139 e 157 deste rascunho já estão marcadas como conferidas (commit a9b2359); as marcas "[literatura, a conferir]" que restam (l.13, 151 e 175) ficam como estão, porque mudá-las tem "pode" próprio (commit a9b2359, registro/SAB_V2_DECISOES.md, entrada de 15/12/2026 ~06h23).]
inclusive as duas regras que a recomendação não citou (máxima abaixo da mínima do dia vizinho, item 5; teste diário da
precipitação com vizinhas, item 7), que ficam como no rascunho até a conferência; o artigo do BR-DWGD de 2022 (DOI não
abriu); o guia de homogeneização da OMM (WMO-No. 1245), lido só numa cópia fora do site da OMM e por isso não contado
como conferido; a hora de leitura das convencionais do INMET fora do repositório; se a ANA seguia o horário de verão.

## 0. O que já foi visto antes desta emenda (regra 5)

A regra 5 pede critério fixado antes de ver os dados. Já foram vistos:

**No controle parcial de 11/12** (`qc_2b2/QC_2B2_PARCIAL.md`, só precipitação diária das INMET convencionais e
automáticas, ANA convencionais e telemétricas):
1. contagens por fonte e o tamanho mínimo provisório: ficam e atendem 571, 597, 9.936 e 2.044 estações (QC:50-54);
2. a reprovação da C891 por coordenada (QC:60) e as 4 ilhas pendentes;
3. pares a ≤ 1 km, n, r e fração de idênticos; 516 postos com operadora INMET na Hidroweb, 214 com convencional do
   INMET a ≤ 1 km, 302 sem par (QC:79); 378 pares ANA convencional × telemétrica com ≥ 30 dias em comum, 0 com
   r ≥ 0,99 (QC:78);
4. r em defasagem 0 e ±1 dia (QC:83): INMET convencional × automática com r em 0 de no máximo 0,3446 e mediana 0,9525
   com a convencional um dia depois, 5 pares acima de 0,99 assim; INMET automática × ANA convencional com mediana 0,2149
   em 0 e 0,78755 com a ANA um dia depois; INMET convencional × ANA convencional com 0 pares de r ≥ 0,99 em ±1 dia;
5. quase duplicatas (0,95 ≤ r < 0,99; 95% a 99% de idênticos) e os 3 pares de fonte original "a decidir" (QC:80-82);
6. o `DEFINICOES_PRE_DADOS.md` foi regravado às 13h56, depois das saídas (13h53); o carimbo interno é de 13h50. Não há
   como provar que o conteúdo não mudou (SHA-256 guardado `9d32456d…`).

**Em protocolos anteriores:** o QC mensal com vizinhas do D38 §3 (22 de 496 estações reprovadas,
`pesquisa/resultados_d38/QC_ESTACOES.md`); a busca de quebra do D10 (`pesquisa/resultados_d10/`); os extremos diários
da ANA no D17; as variáveis do ar das automáticas no D37 M1.

**Antes dos dados**, nesta emenda: as faixas físicas (item 4), a consistência interna (item 5), a linha reta, os
acumulados, os zeros falsos e as unidades (item 6), o QC diário com vizinhas (item 7, exceto o teste mensal, já rodado no
D38 §3) e os limites da homogeneidade (item 8, exceto o que repete o D10). Os itens 1, 2, 3 e 9 (tamanho mínimo e ilhas)
tratam de coisas já vistas.

## 1. Definições do controle de duplicatas [aplicado; vistas]
As 10 do `DEFINICOES_PRE_DADOS.md`, sem mudança:
1. dias em comum de um par: dias em que as duas séries têm precipitação diária presente, mesma data nominal, defasagem 0;
2. mínimo de 365 dias em comum para decidir um par; abaixo, inconclusivo;
3. r: Pearson da precipitação diária nos dias em comum, defasagem 0;
4. "idênticos": |diferença| ≤ 0,05 mm em ≥ 99% dos dias em comum (mesmo mínimo de 365 dias);
5. a ≤ 1 km: n < 365 → inconclusivo; idênticos → duplicata; senão r ≥ 0,99 (D39:59) → duplicata; senão não duplicata
   (ANA convencional × telemétrica: "co-localizado, instrumentos diferentes");
6. dia com dado (tamanho mínimo provisório): precipitação presente, sem QC; INMET convencional: campo PRECIPITACAO não
   nulo; INMET automática: coluna não vazia no cache do M1 (dia de 12 a 12 UTC com ≥ 22 horas); ANA convencional: valor ≥ 0 com qualquer status;
   ANA telemétrica: dia presente no JSON (≥ 22 horas);
7. tamanho mínimo provisório: ≥ 1 ano civil com ≥ 80% dos dias do ano civil (≥ 292 em 365, ≥ 293 em 366), denominador
   sempre o ano civil inteiro, também em 2026;
8. distância haversine, raio 6.371,0 km;
9. fora do Brasil: mais de 50 km do limite do país (D39:57). Aplicado contra a máscara de 0,1° do SAB; a divisa oficial
   do IBGE está pendente, porque o endereço foi recusado pela rede (QC:44);
10. r em ±1 dia calculado só como informação; não entra na decisão.

## 2. Fonte original [aplicado; vista]
- INMET × ANA com operadora INMET na ANA: a original é a do INMET; o registro da ANA sai como duplicata.
- ANA convencional × telemétrica: cada uma é original da sua série quando r < 0,99 (co-localizado); com r ≥ 0,99, original a decidir (QC:88-89).
- Qualquer outro caso: **a decidir pelo responsável**. Hoje são 3 pares: 82184 × 152003 (operadora DEPV), 83225 ×
  1238029 (SUDENE) e 83867 × 2649021 (IAT-PR). Nenhuma dessas operadoras é a rede de uma das duas séries, então uma regra
  por operadora não os resolve; a escolha é dele, caso a caso, e foi vista antes de qualquer regra.

## 3. Defasagem e janela do dia [vistos; escolha do responsável]
- **Pendente, escolha dele** (D39:229-230, emenda 2, item 5.2): a janela do dia da grade. Referências: [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "(D39:221, emenda 2, item 5.2)".]
  - o SAB usa 12 UTC de D−1 a 12 UTC de D até 2025 (BR-DWGD) e 00 a 24 UTC em 2026 (`entrega/JANELA_DA_PRECIPITACAO.md:8-9`);
  - a janela do BR-DWGD não está confirmada: 12 a 12 UTC (JANELA:8) ou 10 a 10 UTC nas automáticas
    (`registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md:21`); é a pendência 6 do `registro/PADRAO_NOMES_SAB_V2.md`;
  - nas automáticas do BR-DWGD, as variáveis do ar são de 0 a 24 UTC (BRDWGD_COMO_FOI_FEITO:113-114).
- O cache de validação das automáticas (D24/M1: horas de 12 UTC de D a 11 UTC de D+1, `pesquisa/chuva/d24_automaticas.py:47`)
  não é a janela do SAB.
- Os números do item 0.4 batem com a convenção de leitura da convencional: o valor lançado no dia D+1 é o lido às 12 UTC
  de D+1, que cobre de 12 UTC de D a 12 UTC de D+1.
- [proposta] Depois que ele escolher a janela, cada rede recebe um **deslocamento fixo pela sua convenção documentada**,
  calculado em relação a essa janela (por exemplo, na janela de 12 UTC de D−1 a 12 UTC de D, a convencional fica em 0
  e o cache das automáticas em +1). A correlação com as vizinhas (0 × ±1) só confere: estação cujo r melhora com
  outro deslocamento que não o da sua rede é **corrigida** para esse deslocamento se a melhora aparecer com ≥ 2 vizinhas
  de outra rede, ou **descartada** do período, como manda o D39:61-62. O número da melhora fica para ele fixar.
- Motivo de corrigir por metadado: um limite de r escolhido agora seria escolhido depois de ver o item 0.4.

## 4. Faixas físicas (diário) [antes dos dados]
| Variável | Reprova (fora do possível) | Vai para verificação pelas vizinhas | Origem |
|---|---|---|---|
| Precipitação | < 0 mm ou > 1.828,8 mm | > 300 mm | reprova: recorde mundial, [literatura, conferido no artigo em 14/12/2026, Tabela 1]; verificação: [proposta], abaixo dos maiores totais diários medidos no Brasil |
| Temperatura máxima do ar | < −20 °C ou > 50 °C | > 45 °C | [proposta], acima dos recordes do país |
| Temperatura mínima do ar | < −20 °C ou > 40 °C | < −10 °C | [proposta] |
| Umidade relativa do ar | < 0% ou > 100% | < 5% | [proposta] |
| Velocidade do vento a 2 m (média diária) | < 0 ou > 40 m s⁻¹ | > 15 m s⁻¹ | [proposta]; depende da definição de vento (pendência 3 do PADRAO_NOMES) |
| Radiação solar | < 0 ou > radiação no topo da atmosfera (Ra, FAO-56) | > 1,1 × radiação de céu claro (Rso) | Ra: [protocolo] D39:99; 1,1 × Rso: [proposta] [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "Ra: [protocolo] D39:98".] |

A umidade relativa do ar também depende da pendência 2 do PADRAO_NOMES (uma definição só para todos os períodos).

## 5. Consistência interna [antes dos dados]
- Temperatura mínima do ar > máxima no mesmo dia: inconsistente ([protocolo] D39:99); [proposta] os dois valores do dia [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "([protocolo] D39:98)".]
  são reprovados.
- [literatura, a conferir] Máxima do dia abaixo da mínima do dia anterior ou do seguinte em mais de 1 °C: os dois
  reprovados.
- Radiação solar > Ra: reprovada ([protocolo] D39:99). [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "([protocolo] D39:98)".]

## 6. Linha reta, status, acumulados, zeros falsos e unidades [antes dos dados]
- **Linha reta:** ≥ 20 dias seguidos com o mesmo valor diferente de zero (precipitação) ou com o mesmo valor (temperatura
  máxima e mínima do ar): o trecho inteiro é reprovado [literatura, conferido no artigo em 14/12/2026, Tabela 1]. Na umidade relativa do ar, no vento e
  na radiação, o mesmo limite é [proposta] (Durre et al. não cobrem essas variáveis).
- **Status da ANA:** [proposta] os status 3 (duvidoso) e 4 (acumulado de vários dias) saem da série diária; o D17 já
  usa só o status 1 ([protocolo] `pesquisa/PROTOCOLO_D17_EXTREMOS_CHUVA.md:38-39`). Se ficarem só os status 1 e 2,
  relatar a sensibilidade sem o 2 (o D17 faz o inverso: principal só com o status 1 e sensibilidade com 1 e 2).
- **Acumulados nas outras redes:** [proposta] valor depois de ≥ 2 dias sem dado e acima do percentil 99 dos dias com
  precipitação da própria estação vai para verificação pelas vizinhas.
- **Zeros falsos:** [proposta] mês com todos os dias iguais a zero, num mês cuja média da estação é ≥ 100 mm, enquanto
  ≥ 3 vizinhas a ≤ 150 km (o mesmo raio do item 7) somam ≥ 50 mm cada: o mês vira sem dado.
- **Unidades trocadas:** [proposta] razão entre a média mensal da estação e a mediana das vizinhas perto de 10, de 1/10
  ou de 1/25,4 (dentro de um fator 1,5 de cada um: 6,67 a 15; 0,0667 a 0,15; 0,0262 a 0,0591) em ≥ 12 meses seguidos:
  o trecho vai para verificação.

## 7. QC com vizinhas [antes dos dados, exceto o mensal]
- Vizinhas: as até 5 mais próximas **da mesma rede** a ≤ 150 km, com pelo menos 3; com menos de 3, não julgada;
  iterativo, uma estação por vez, a de maior desvio, recalculando as vizinhas ([protocolo] D35 emenda 7, item Q7,
  `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md:373-377`, e D38 §3, `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:76-80`). Usar
  vizinhas de outras redes da mesma variável seria [proposta].
- Precipitação diária: [literatura, a conferir] o valor sem nenhuma vizinha que o confirme em ±1 dia (a ≤ 75 km) e
  acima do percentil de corte de Durre et al. vai para verificação; o corte exato vem do artigo.
- Temperatura, umidade relativa do ar, vento e radiação diários: [proposta] anomalia da estação menos a mediana das
  anomalias das vizinhas acima de 5 desvios robustos (MAD × 1,4826 da própria diferença) é reprovada.
- Mensal, só precipitação: [proposta] |ln(total da estação ÷ mediana das vizinhas)| > ln 2, o limite do D38 com a
  mediana das vizinhas no lugar do SAB. Mês em que a estação ou a mediana das vizinhas soma 0 mm não é testado por razão;
  vai ao teste de zeros falsos do item 6. (No D38 o teste é ln(SAB ÷ estação) menos a mediana das vizinhas, D38:76-77.)

## 8. Homogeneidade [antes dos dados, exceto o que repete o D10]
- Pettitt e SNHT (Alexandersson) com α = 0,01, tamanho efetivo corrigido pela autocorrelação de ordem 1; quebra
  candidata quando os dois concordam (± 12 meses) ([protocolo] `pesquisa/PROTOCOLO_D10_EMENDAS.md:57-59`).
- [proposta] Série testada: mensal da estação contra a mediana das vizinhas do item 7, em diferença (temperatura,
  umidade relativa do ar) ou em ln da razão (precipitação, radiação, vento; correção da auditoria de 11/12), sem o ciclo do ano, como o D10 faz com o
  SAB (D10:49-50). Mês válido: regra do D6 (≥ 25 dias; precipitação com todos os dias), como no D10:51.
- [protocolo] Estação testada só com ≥ 6 anos válidos de cada lado da data testada (D10:51).
- [proposta] **Quebra confirmada**: candidata do teste que aparece também com outra combinação de vizinhas (tirando a
  vizinha mais próxima) ou coincide com troca registrada no metadado (instrumento, local, operador). O trecho anterior a
  uma quebra confirmada sai da grade e fica só para conferência; a correção do degrau é outra emenda.

## 9. Altitude, ilhas e tamanho mínimo [ilhas e tamanho mínimo já vistos]
- Altitude: diferença > 100 m contra o modelo de relevo vai para verificação ([protocolo] D39:58). [proposta] Modelo: o
  mesmo relevo já usado no SAB; a ANA convencional sem altitude no inventário fica com a altitude do modelo, marcada.
- Ilhas oceânicas (A302, 332000, A422, 1738001): [proposta] ficam fora da grade continental e só servem de conferência,
  até haver a divisa oficial do IBGE.
- Tamanho mínimo: ≥ 1 ano civil com ≥ 80% dos dias depois do QC ([protocolo] D39:70). Dia com dado depois do QC = item 6
  do `DEFINICOES_PRE_DADOS.md` sem os dias reprovados pelos itens 4 a 8 e sem os status retirados no item 6 desta emenda;
  denominador como no item 7 do `DEFINICOES_PRE_DADOS.md` ([aplicado]).

## Geometria e entrega a 0,05° (D39 l.302-303) [proposta escolhida pelo responsável em 15/12/2026; antes dos dados]
[Nota de 15/12/2026, sem apagar texto: por decisão do responsável de 15/12/2026 (~08h53; SAB_V2 primeiro todo a 0,1°), a seção inteira, itens (a) a (e) e as 4 notas de 15/12, passa para a etapa posterior do 0,05° e não vale para a etapa 2 da R1; ver `registro/SAB_V2_DECISOES.md` (topo).]
- (a) Grade de 0,05° aninhada na grade lida do SAB_V1, EPSG:4326, mesma origem (oeste −74,0; norte 5,300001621246338),
  pixel igual à metade do pixel lido (0,049999237060546875°), 904 × 782 pixels; cada pixel de 0,1° é igual a 2 × 2 de
  0,05°.
- (b) Máscara a 0,05° igual aos 4 filhos de cada pixel válido de 0,1°.
- (c) A variável que sair a 0,05° pela emenda 1 é entregue só a 0,05°, sem cópia a 0,1°.
- (d) O pixel de 0,05° que ficar em veto no §5 passo 5 recebe, sem interpolação, o valor do pixel de 0,1° do BR-DWGD que
  o contém, com aviso e motivo.
- (e) Ficam em aberto, cada um com "pode" próprio: a referência de 0,1° desse passo em 2026; a E3 da escolha 12A, P − Qs
  e ETo − ETr quando a precipitação for de 0,05° e o escoamento de 0,1°; a leitura dos pedidos e do painel a 0,05°.
  [Nota de 15/12/2026, sem apagar texto: em 2026, enquanto não houver BR-DWGD de 2026, a referência de 0,1° do §5 passo 5 é o pixel de 0,1° que contém o pixel de 0,05°, da fonte que a regra do ano corrente der em 2026 para os pontos pendentes do §5 (`registro/REGRA_ANO_CORRENTE_SAB_V2.md` §2.2, hoje PROPOSTA: provisório do ERA5-Land calibrado contra o BR-DWGD, com aviso; o BR-DWGD de 2026 entra quando sair, pela troca do ano corrente), sem interpolação, com aviso e motivo, e o pixel segue pendente. Seguem em aberto, cada um com "pode" próprio: o item 4 do §5 da regra do ano corrente; qual pixel fica em veto em 2026; a marca de fonte por pixel; a E3 da escolha 12A, P − Qs e ETo − ETr quando a precipitação for de 0,05° e o escoamento de 0,1°; a leitura dos pedidos e do painel a 0,05°.]
  [Nota de 15/12/2026, sem apagar texto: quando a precipitação sair a 0,05° e o escoamento superficial for de 0,1°, em cada pixel de 0,05° e dia o escoamento superficial é a precipitação entregue nesse pixel × o k3 do mês do pixel de 0,1° que o contém (E3 do D9; denominador do k3 a precipitação do ERA5-Land do mês, como na escolha 12A; nos meses sem ERA5-Land mensal, o k3 do mesmo mês na média de 1991–2020 desse pixel de 0,1°, como no D9), e por isso sai na resolução da precipitação entregue e vai na coleção de 0,05°; P − Qs é calculado no pixel de 0,05°; no pixel de 0,05° em veto, a E3 vale contra a precipitação que ele recebe pelo item (d) e pela nota de 15/12 sobre 2026; quando a evapotranspiração de referência sair a 0,05°, a evapotranspiração real do pixel de 0,1° vale, sem interpolação, para os 4 pixels de 0,05° que ele contém, e ETo − ETr é calculado no pixel de 0,05°; o aviso de duas origens de P − Qs e ETo − ETr (D39 emenda 2 item 2) passa a dizer também que as duas partes vêm de resoluções diferentes. Seguem em aberto, cada um com "pode" próprio: o escoamento subsuperficial e o escoamento total com o escoamento superficial a 0,05°; o teste da E3 contra os rios com a precipitação da grade própria; a leitura dos pedidos e do painel a 0,05°.]
  [Nota de 15/12/2026 (conflito, sem decisão), sem apagar texto: o trecho "nos meses sem ERA5-Land mensal, o k3 do mesmo mês na média de 1991–2020 desse pixel de 0,1°, como no D9" da nota acima conflita com a D38 emenda 10 item 3 (k3 do mês até o dia, `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` l.593-594; `rotinas/gravacao/v18_diario.py` l.12-13); a escolha 12A deixou a previsão e os dias provisórios sem decisão; o k3 substituto a 0,05° segue o que o responsável decidir sobre esse conflito, com "pode" próprio; o T3 do rascunho do D43 (`pesquisa/resultados_d43/RASCUNHO_PROTOCOLO_D43.md`) o mede.]
  [Nota de 15/12/2026 (rascunho), sem apagar texto: nos dias com ERA5-Land diário e sem o ERA5-Land mensal, o k3 do pixel de 0,1° usado a 0,05° é o do mês até o dia, como na D38 emenda 10 item 3 (`pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` l.593-594; `rotinas/gravacao/v18_diario.py` l.12-13), no lugar da média de 1991–2020 do trecho da nota do "mesmo pixel" acima; nos dias sem ERA5-Land nenhum (previsão), o k3 substituto segue em aberto, com "pode" próprio, até o T3 do rascunho do D43 (`pesquisa/resultados_d43/RASCUNHO_PROTOCOLO_D43.md`).]

## Holm e blocos no nível do pixel (D39 l.302-303)
[rascunho de 15/12/2026, sem escolha: só as opções; a escolha é do responsável, com "pode" próprio, antes do disparo e sem ver os dados ([protocolo] D39:302-303; registro/SAB_V2_DECISOES.md, entrada de 13/12/2026 "DECISÃO DO RESPONSÁVEL: unidade do ponto do D39 = o pixel da grade entregue da variável").] [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "registro/SAB_V2_DECISOES.md l.122".]
Nível do pixel aqui: o pixel da grade entregue da variável ([protocolo] D39:289). Pela fala do responsável de 15/12/2026 (~08h53; registrada no topo do registro/SAB_V2_DECISOES.md, entrada "15/12/2026: DECISÃO DO RESPONSÁVEL: SAB_V2 primeiro todo a 0,1°"), o SAB_V2 sai primeiro todo a 0,1°, e é nesse pixel que as opções abaixo se aplicam. Se o 0,05° vier numa etapa posterior, as mesmas opções valem lá, com 4 pixels de 0,05° em cada pixel de 0,1° (item (a) da seção acima), o que pesa no custo do H1.
O que já está fixado e não muda: "melhora" e "veto" exigem p ajustado por Holm < 0,05 ([protocolo] D37 emenda 4, item 3, l.206; D38 §1, l.35 e 44); o p sai do bootstrap (p = 2 × menor fração de sorteios de um lado do zero, com +1 no numerador e no denominador, D37 l.206-208); a unidade do ponto é o pixel, avaliado pelas estações de teste dentro dele ([protocolo] D39:286-303).

(1) Família de Holm (em cada variável × região × período com veto no §4, onde o §5, passos 1 a 4, decide pixel a pixel):
- H1, família = os pixels avaliados da mesma célula variável × região × período, por métrica. Protege: o número de pixels que vão ao BR-DWGD por acaso fica controlado na célula. Custo: quanto mais pixels na célula, mais exigente o Holm. Menos pixels saem com veto, e um pixel de fato pior pode ficar com a grade própria (D39:140, "sem nunca piorar o dado"). Depende de um p por pixel, que hoje nenhuma regra fixada dá (último item desta seção). Fonte: D37 emenda 4, item 3, l.206 (lá a família são os estratos de cada métrica, teste e período; aqui, por analogia, os pixels da célula); D39:295-296 (o pixel é avaliado só na célula com veto); a célula segue o §4 (D39:122 e 125).
- H2, família de um pixel só: o p ajustado do pixel é o próprio p do bootstrap do pixel, sem correção por multiplicidade dentro da célula; a célula segue o §4 com a família dos 11 estratos da fase 2 do D38 (Brasil, 5 regiões, 5 climas). Protege: cada pixel é julgado como as células do D37 e do D38, sem ficar mais exigente com o número de pixels. Custo: quanto mais pixels avaliados, mais pixels podem sair com veto só por acaso e ir ao BR-DWGD; depende do mesmo p por pixel do H1. Fonte: D38 emenda 5, item 7.2, l.475-477; D38 §1, l.44 e 60; D39:122 e 125.
- Em qualquer opção, só como leitura: o p de Benjamini e Hochberg (1995) ao lado do de Holm, com a coluna "Muda com" marcando o pixel cujo veredito mudaria; não decide (D37:483-486).

(2) Blocos da reamostragem:
- B1, blocos de 2° × 2° pela coordenada do pixel, 2.000 sorteios, semente própria do D39, a fixar nesta emenda (o D37 usa 20261206, D37:202; o D38, 20261211, D38:294). Protege: igual ao D37 e ao D38 (dependência espacial da precipitação diária em ~100–300 km). Custo: dentro de um pixel com uma ou duas estações de teste, o bloco de 2° não dá IC próprio do pixel; serve para a célula, não para o pixel sozinho. Fonte: D37 emenda 4, item 1, l.200-202; D38 emenda 4, item 10, l.294 (semente 20261211); D39:122.
- B2, blocos de 1° × 1°, a mesma escala dos blocos de 1° da validação cruzada do D39 e do D21 (lá, blocos deixados de fora, não reamostrados). Protege: a mesma escala espacial da validação. Custo: blocos menores deixam mais dependência entre blocos vizinhos, e o IC pode ficar mais estreito do que deveria. Fonte: D39:118 e 185-186; `pesquisa/PROTOCOLO_D21_FUSAO_CHUVA_PLUVIOMETROS.md` l.41; D37:482 (1° e 4° como sensibilidade, Künsch 1989; Lahiri 2003).
- B3, B1 para a decisão e os blocos de 1° e 4° só como sensibilidade, com a decisão que muda com o bloco marcada. Protege: mostra se o veredito depende do tamanho do bloco. Custo: três reamostragens por célula. Fonte: D37:482 e 486 (a decisão fica no bloco de 2°).
- Em aberto em todas: como dar IC ao pixel que tem uma só estação de teste. As métricas de cada unidade são calculadas na série inteira (D37 emenda 4, item 2), e nenhuma regra fixada reamostra o tempo dentro de um pixel; se for preciso, isso pede referência conferida e "pode" próprio.
(3) p do pixel (o "Em aberto em todas" acima) [rascunho de 15/12/2026, sem escolha, sem decisão, modo seguir sozinho (regra 0b), sem 'pode' do responsável]:
- PP1: p e IC 95% do pixel por reamostragem em blocos de 1 ano civil da série do pixel (os anos são a amostra; 2.000 sorteios; a semente do D39 do item (2)), como a "reamostragem em blocos anuais" da escolha 2 da Recomendação auditada (l.44); Holm pela opção escolhida em (1); os blocos de (2) valem para a célula (§4). Protege: o pixel como unidade ([protocolo] D39:289) e o "veto exige p ajustado por Holm < 0,05" (D37 emenda 4, item 3, l.206), sem tratar dias como independentes (D37 emenda 4, item 2, l.204-205). Custo: desvio declarado do D37 emenda 4, item 2 (lá a amostra é a unidade ou o bloco; aqui, o ano); 2.000 sorteios por pixel avaliado. ⚠ Período com menos de 1 ano civil não tem IC: [proposta] o pixel fica "sem verificação própria", como no item 4 da Emenda da unidade do ponto ([protocolo] D39:297-298). ⚠ A referência do bootstrap em blocos no tempo (Künsch, 1989, citada no D37:482) não foi conferida no artigo.
- PP2: sem p próprio: na célula com veto pelo §4, o pixel vai ao BR-DWGD se a métrica dele piorar além da margem do §4, sem IC nem Holm no pixel; a opção (1) deixa de valer no pixel. Protege: nenhuma reamostragem nova; vale em qualquer período. Custo: desvio declarado do "veto exige p ajustado por Holm < 0,05" (D37 l.206; D38 §1, l.44) no nível do pixel; pixel pode ir ao BR-DWGD por acaso.
- Fora das opções: dar ao pixel o veredito do bloco de 2° que o contém mudaria a unidade do ponto ([protocolo] D39:289, emenda de 13/12/2026); só o responsável a reabre.
- Recomendação do decisor-sab (só recomendação): H2 em (1), B3 em (2) e PP1 em (3). H2: julga o pixel como as células do D37 e do D38 ([protocolo] D39:122) e, na dúvida, manda o pixel ao BR-DWGD, o lado do "sem nunca piorar o dado" ([protocolo] D39:140). B3: é o que o D37 já faz (decisão no bloco de 2°; 1° e 4° só como leitura, D37:482-486). PP1: mantém a unidade do ponto e o p de Holm no veto. A semente do D39 é fixada no "pode" que gravar a emenda 3.
- Escolha do responsável (15/12/2026, ~10h56 de Brasília): H2 em (1) ("Item 1 (família de Holm no pixel), opção H2 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à segunda lista em lote de 15/12): família de Holm de um pixel só: o p ajustado do pixel é o próprio p do bootstrap do pixel, sem correção por multiplicidade dentro da célula; a célula segue o §4 com a família dos 11 estratos da fase 2 do D38 (Brasil, 5 regiões, 5 climas; D38 emenda 5, item 7.2, l.475-477; D38 §1, l.44 e 60; D39:122 e 125); o p de Benjamini e Hochberg ao lado, só como leitura (D37:483-486). O p do pixel que a H2 usa é o do item (3). A emenda 3 ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~10h56 de Brasília): B3 em (2) ("Item 2 (blocos da reamostragem), opção B3 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à segunda lista em lote de 15/12): a decisão usa os blocos de 2° × 2° pela coordenada do pixel do B1 (2.000 sorteios, semente própria do D39), e os blocos de 1° e 4° saem só como sensibilidade, com a decisão que muda com o bloco marcada, como o D37 já faz (D37:482 e 486; D37 emenda 4, item 1, l.200-202). A semente do D39 segue a fixar no "pode" que gravar a emenda 3 (linha da recomendação acima); o IC do pixel com uma só estação de teste segue o item (3). A emenda 3 ainda não está gravada no protocolo.
- Escolha do responsável (15/12/2026, ~10h56 de Brasília): PP1 em (3) ("Item 3 (p do pixel), opção PP1 (RECOMENDADO)"; "Pode, só texto, no validacoes-2, com conferência no GitHub. Nada grava no protocolo, roda ou vai ao Earth Engine."; resposta à segunda lista em lote de 15/12): p e IC 95% do pixel por reamostragem em blocos de 1 ano civil da série do pixel (os anos são a amostra; 2.000 sorteios; a semente do D39 do item (2)), com a família de Holm da H2 (um pixel só); os blocos da B3 valem para a célula (§4). Ficam declarados, como na linha da opção PP1: o desvio do D37 emenda 4, item 2 (l.204-205; aqui a amostra é o ano); o pixel cujo período tem menos de 1 ano civil fica "sem verificação própria" ([proposta], como no item 4 da Emenda da unidade do ponto, D39:297-298); a referência do bootstrap em blocos no tempo (Künsch, 1989, citada no D37:482) segue não conferida no artigo. Executada depois da H2 (item 1) e da B3 (item 2) da segunda lista, de que depende. A emenda 3 ainda não está gravada no protocolo.

## Opções do Durre (D39 §3; rascunho, sem escolha)
[Rascunho de 15/12/2026, sem escolha, sem decisão, modo seguir sozinho (regra 0b), sem 'pode' do responsável: só as opções, com a recomendação do decisor-sab marcada só como recomendação; a escolha de cada item é do responsável, com "pode" próprio, antes do disparo e sem ver os dados (§5 e §7 estão marcados "[antes dos dados]", l.148 e 170). Fontes: [protocolo] D39:99 (consistência interna: temperatura mínima do ar ≤ temperatura máxima do ar) e D39:100 (QC iterativo com vizinhas, Durre et al. 2010); números de Durre et al. (2010) conferidos no artigo em 14/12/2026, a partir do PDF trazido pelo responsável (`pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.3, l.43-46 e l.47; o PDF não está no repositório); as marcas "[literatura, a conferir]" que restam neste rascunho só mudam com "pode" próprio (registro/SAB_V2_DECISOES.md, entrada de 15/12/2026 "DECISÕES DO RESPONSÁVEL: forma das 16 bandas na primeira gravação do SAB_V2 e nenhum dia de 2027 até a etapa 2 da R1", item "NÃO decide"). Nada aqui muda as l.13, 47, 61, 149-152 e 175-176 nem o item 1 do §10, que ficam como estão até o "pode" de cada item.]

(M) Temperatura mínima do ar acima da temperatura máxima do ar no mesmo dia (conflito, sem escolha). Hoje: escolha do responsável de 12/12/2026 02h34 (l.18-21; tabela, item 5, l.47) e §5 (l.149-150, [proposta]): os dois valores do dia reprovados, sem tolerância ("Tmin ≤ Tmax", D39:99). Durre (Tabela 3 e apêndice A; `FALTA_PARA_RODAR_2026-12-13.md` l.44, item 2(a)): a máxima abaixo da mínima do mesmo dia em mais de 1 °C entra no teste iterativo, e em cada volta é reprovado o valor com mais inconsistências.
- M-1: fica a escolha de 12/12 (os dois valores do dia reprovados, sem tolerância); o teste do 4a vale só para o dia anterior e o seguinte. Protege: a escolha do responsável e o D39:99 sem mudança. Custo: reprova também o valor bom do par; a diferença do método do artigo fica declarada.
- M-2: o mesmo dia entra no teste iterativo do artigo, com a tolerância de 1 °C. Protege: o método do artigo inteiro; menos valores bons reprovados. Custo: muda a escolha de 12/12 e o critério "Tmin ≤ Tmax" do D39:99 (mínima até 1 °C acima da máxima passaria); a emenda 3 tem de declarar essa mudança.
- M-3: o mesmo dia sem tolerância (D39:99), contado como inconsistência no teste iterativo (em cada volta, reprovado o valor com mais inconsistências). Protege: o D39:99 sem mudança; menos valores bons reprovados. Custo: muda a escolha de 12/12 ("os dois" passa a "o de mais inconsistências"); mistura o critério do D39 com o método do artigo, declarado.
- Empate (M-2 e M-3): o `FALTA_PARA_RODAR_2026-12-13.md` não diz o que o artigo faz quando dois valores têm o mesmo número de inconsistências; conferir no PDF antes do "pode"; se o artigo não fixar, [proposta] os dois valores empatados reprovados, como na escolha de 12/12.
- M-2 e M-3 só funcionam com a opção 4a-2 (teste iterativo).
- Recomendação do decisor-sab (só recomendação): M-3.
- M-igual (opção nova, 15/12/2026, ~10h24 de Brasília, pedida pelo responsável; não é alternativa às M-1 a M-3: cobre outro caso e vale junto com a opção escolhida; não é recomendação do decisor-sab, que não a tinha listado): temperatura mínima do ar igual à temperatura máxima do ar no mesmo dia: [proposta] a mínima e a máxima do dia vão para verificação pelas vizinhas (§7: vizinhas da escolha 11, l.53; teste das variáveis do ar diárias, l.177-178, escolha 12, l.54), sem reprovação automática. A igualdade fica fora do teste iterativo da M-3, que conta só a mínima acima da máxima, e fora do da 4a-2. Protege: nenhum valor sai só por ser igual; o critério "Tmin ≤ Tmax" do D39:99 fica sem mudança (a igualdade passa na consistência interna e só vai para verificação); a escolha de 12/12, item 5 (l.47), trata só da mínima acima da máxima e não é tocada por esta opção. Custo: mais estrita que o artigo, declarado (Durre aponta só a máxima abaixo da mínima do mesmo dia em mais de 1 °C, `FALTA_PARA_RODAR_2026-12-13.md` l.44; lá a igualdade não é inconsistência); com menos de 3 vizinhas, mesmo completando com outras redes (escolha 11, l.53), a estação não é julgada (l.171) e os dois valores ficam; o rascunho não dá à verificação pelas vizinhas regra própria além do teste do §7 (l.177-178), que já vale para todo valor diário, e isso se define na troca do texto, como nos outros casos "vai para verificação pelas vizinhas" (§4, l.137-142; opção 4a-3); um caso a mais no teste sintético (igualdade exata, que não pode ser reprovada nem entrar no teste iterativo). De onde veio: dúvida do responsável (~10h23: "Mas não tem como a mínima ser igual ou maior que a máxima, isso tem que ser corrigido") e recomendação do coordenador (~10h24: "mandar para verificação pelas vizinhas, em vez de reprovar direto. É raríssimo e quase sempre é erro, mas pode acontecer de verdade, num dia muito nublado e úmido com leitura arredondada. A checagem com as vizinhas separa um caso do outro."; argumento não conferido em literatura). Regra 5: fixada antes dos dados (§5 e §7 "[antes dos dados]", l.148 e 170); nenhuma série de temperatura de estação foi vista (§0, l.67-92) e não há contagem de mínima igual à máxima no repositório. Fontes: [protocolo] D39:99; rascunho l.47, 53, 54, 171, 177-178; `FALTA_PARA_RODAR_2026-12-13.md` l.44.
- Escolha do responsável (15/12/2026, ~10h21 e ~10h24 de Brasília): M-3 e M-igual. Palavras: ~10h21, "Item 2 (M), opção M-3 (RECOMENDADO)" (resposta à lista em lote); ~10h24, "Item 2 (M), opção M-3 (RECOMENDADO), mais a opção nova para mínima igual à máxima (vai para verificação pelas vizinhas, sem reprovação automática): pode colocar a opção nova no rascunho da emenda 3 do D39 com a Conferência do decisor-sab e, se não houver ❌, registrar as duas no rascunho, no topo do registro e no diário, junto com o item 5 (4d-1), num commit só no validacoes-2. Só texto." Executadas depois da 4a-2 (item 1, d265c88), como pede a linha "M-2 e M-3 só funcionam com a opção 4a-2". M-3: a mínima acima da máxima no mesmo dia, sem tolerância (D39:99), conta como inconsistência no teste iterativo da 4a-2, e em cada volta é reprovado o valor com mais inconsistências. Neste ponto muda, por ser escolha posterior do responsável, a escolha de 12/12/2026 02h34 (tabela, item 5, l.47; §5, l.149-150: "os dois valores do dia reprovados"); a emenda 3 declara a mistura do critério do D39:99 com o método do artigo. O empate segue em aberto, como no parágrafo "Empate" acima (quando o valor errado só contradiz o próprio dia, a mínima e a máxima têm uma inconsistência cada e empatam; quando contradiz também os dias vizinhos, tem mais inconsistências e sai sozinho). M-igual: a mínima igual à máxima vai para verificação pelas vizinhas (§7), sem reprovação automática e fora do teste iterativo, como na linha da opção acima. As l.47 e 149-150 ficam como estão até o "pode" da troca do texto, com o qual vão a marcação da 4d-1 e a linha da M-igual no §5, como [proposta]; a emenda 3 ainda não está gravada no protocolo.

(4a) Temperatura máxima do ar abaixo da temperatura mínima do ar do dia anterior ou do seguinte. Hoje: l.151-152 ([literatura, a conferir]): em mais de 1 °C, os dois reprovados. Durre (Tabela 3 e apêndice A; `FALTA_PARA_RODAR_2026-12-13.md` l.44, item 2(a)): o 1 °C confere; o teste é iterativo, e em cada volta é reprovado o valor com mais inconsistências.
- 4a-1: como na l.151-152 (os dois reprovados, sem iteração). Protege: código simples. Custo: reprova valores bons; diverge do artigo no que se reprova.
- 4a-2: como no artigo: iterativo, em cada volta reprovado o valor com mais inconsistências; empate como em (M). Protege: o método do artigo; menos valores bons perdidos. Custo: código iterativo e teste sintético com cadeias de dias.
- 4a-3: só manda para verificação pelas vizinhas (§7), sem reprovar. Protege: nenhum valor sai só por este teste. Custo: diverge do artigo; com menos de 3 vizinhas, mesmo completando com outras redes (escolha 11, l.53), a estação não é julgada (l.171).
- Recomendação do decisor-sab (só recomendação): 4a-2.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): 4a-2 ("Item 1 (4a), opção 4a-2 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): a máxima abaixo da mínima do dia anterior ou do seguinte em mais de 1 °C entra no teste iterativo do artigo, e em cada volta é reprovado o valor com mais inconsistências. O empate segue em aberto, como no parágrafo "Empate" do item (M) (conferir no PDF de Durre et al. (2010); se o artigo não fixar, [proposta] os dois valores empatados reprovados). As l.151-152 ficam como estão até o "pode" da troca do texto (com o qual vai a marcação da 4d-1); a emenda 3 ainda não está gravada no protocolo.

(4b) Amplitude defasada (+40 °C). Hoje: não está no rascunho. Durre (Tabela 3; `FALTA_PARA_RODAR_2026-12-13.md` l.44, item 2(b)): temperatura máxima do ar do dia ≥ a maior temperatura mínima do ar do dia anterior, do mesmo dia e do seguinte + 40 °C: reprovadas a máxima do dia e as mínimas dos três dias.
- 4b-1: incluir como no artigo. Protege: pega erro grosseiro que as faixas físicas deixam passar (as faixas das l.140-141 aceitam máxima até 50 °C e mínima desde −20 °C: até 70 °C de diferença). Custo: um teste a mais no código e no teste sintético (a borda de 40 °C já está no teste sintético proposto, `FALTA_PARA_RODAR_2026-12-13.md` l.51).
- 4b-2: incluir, só para verificação pelas vizinhas. Protege: nada sai só por ele. Custo: diverge do artigo.
- 4b-3: não incluir; declarar a ausência na emenda. Protege: nada a codificar. Custo: fica de fora um teste do artigo citado no D39:100.
- Recomendação do decisor-sab (só recomendação): 4b-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): 4b-1 ("Item 3 (4b), opção 4b-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): a amplitude defasada entra como no artigo (Tabela 3): temperatura máxima do ar do dia ≥ a maior temperatura mínima do ar do dia anterior, do mesmo dia e do seguinte + 40 °C: reprovadas a máxima do dia e as mínimas dos três dias. O texto do §5 ganha o teste no "pode" da troca do texto; a emenda 3 ainda não está gravada no protocolo.

(4c) Precipitação diária contra as vizinhas. Hoje: l.175-176 ([literatura, a conferir]): valor sem nenhuma vizinha que o confirme em ±1 dia (a ≤ 75 km) e acima do "percentil de corte" de Durre vai para verificação. Durre (apêndice C; `FALTA_PARA_RODAR_2026-12-13.md` l.46): raio de 75 km, 3 a 7 vizinhas, defasagens de −1, 0 e +1 dia; limite = −45,72·ln(Δrank) + 269,24 mm; sem ranks, 269,24 mm; não é percentil. ⚠ O `FALTA_PARA_RODAR_2026-12-13.md` não transcreve a definição de Δrank nem o que o artigo faz com o valor acima do limite: conferir no PDF antes do "pode".
- 4c-1: como no artigo (raio, número de vizinhas, defasagens, limite e ação do apêndice C), com as vizinhas na ordem da escolha 11 (mesma rede primeiro, completar com outras; l.53). Protege: a regra publicada inteira. Custo: depende de conferir Δrank e a ação no PDF; 3 a 7 vizinhas a ≤ 75 km difere das "até 5 a ≤ 150 km" do §7 (l.171), declarado como regra própria deste teste.
- 4c-2: limite, raio e defasagens do artigo, mas o valor vai para verificação (como na l.175-176) e as vizinhas seguem o §7 e a escolha 11. Protege: a estrutura do rascunho. Custo: mistura; o valor acima do limite só sai depois da verificação.
- 4c-3: manter "percentil" (l.175-176). Protege: nada muda no texto. Custo: o artigo não tem percentil (`FALTA_PARA_RODAR_2026-12-13.md` l.46); contraria o "se o artigo disser outro número, vale o do artigo" (l.15). Não recomendado.
- Nota: a verificação acima de 300 mm (§4, l.139, [proposta]) é outro teste; o limite sem ranks de Durre, 269,24 mm, fica 30,76 mm (−10,3%) abaixo dos 300 mm; os dois convivem, declarado.
- Recomendação do decisor-sab (só recomendação): 4c-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): 4c-1 ("Item 4 (4c), opção 4c-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): a precipitação diária contra as vizinhas segue o apêndice C do artigo (raio de 75 km, 3 a 7 vizinhas, defasagens de −1, 0 e +1 dia, limite −45,72·ln(Δrank) + 269,24 mm, sem ranks 269,24 mm, e a ação do artigo), com as vizinhas na ordem da escolha 11 (l.53), declarada como regra própria deste teste. Executar (escrever a regra nas l.175-176) depende de conferir no PDF de Durre et al. (2010) a definição de Δrank e o que o artigo faz com o valor acima do limite (⚠ do item (4c)); o PDF não está no repositório e tem de ser trazido de novo pelo responsável. As l.175-176 ficam como estão até o "pode" da troca do texto; a emenda 3 ainda não está gravada no protocolo.

(4d) Marcar como conferidos os números restantes (l.151, l.175-176, nota na l.61, item 1 do §10; a l.13 é a legenda e fica). Depende de (M), 4a, 4b e 4c.
- 4d-1: depois de escolhidos (M), 4a, 4b e 4c, no mesmo "pode" da troca do texto, marcar a l.151 "[literatura, conferido no artigo em 14/12/2026, Tabela 3 e apêndice A]" e a l.175 "[literatura, conferido no artigo em 14/12/2026, apêndice C]", com o texto da opção escolhida, nota datada na l.61 e o item 1 do §10 marcado como feito, sem apagar texto. Protege: "conferido" só onde o texto bate com o artigo. Custo: espera (M) e 4a a 4c.
- 4d-2: com "pode" próprio, antes de (M) e 4a a 4c, marcar só os números que já batem (1 °C na l.151; 75 km na l.175), com nota das diferenças de método. Protege: adianta. Custo: "conferido" numa linha cujo método ainda diverge do artigo.
- 4d-3: não marcar até a gravação da emenda 3. Protege: nada muda agora. Custo: o rascunho segue dizendo "a conferir" o que já foi conferido (conflito da nota da l.61).
- Recomendação do decisor-sab (só recomendação): 4d-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): 4d-1 ("Item 5 (4d), opção 4d-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."), registrada no mesmo commit do item 2, a pedido de ~10h24 ("[...] junto com o item 5 (4d-1), num commit só no validacoes-2. Só texto."), depois dos itens 1 a 4 (4a-2, d265c88; M-3 e M-igual, neste commit; 4b-1, 49f5a3a; 4c-1, f225036). Nada é marcado agora: a marcação "[literatura, conferido no artigo em 14/12/2026, ...]" da l.151 e da l.175, a nota datada na l.61 e o item 1 do §10 marcado como feito vão no mesmo "pode" da troca do texto, como a opção diz; a da l.175 depende também da conferência de Δrank e da ação no PDF (item (4c)). A M-igual é [proposta], não número de Durre et al. (2010), e não ganha marca de "conferido". A emenda 3 ainda não está gravada no protocolo.

⚠ Ponto para o teste sintético: a faixa que reprova é > 1.828,8 mm (l.139); a banda de precipitação guarda no máximo 1.310,68 mm (inteiro sem sinal de 16 bits, escala 0,02: 65534 × 0,02; `ESCALA_INTEIRO.md` l.133 e 373): 518,12 mm a menos (−28,3%). Um valor de estação entre 1.310,68 mm e 1.828,8 mm passa na faixa física (vai só para verificação, pelos > 300 mm da l.139) e, se chegar à grade, não cabe na banda. [proposta] O teste sintético inclui um valor nessa faixa e confere o que a exportação faz com ele (corte, máscara ou erro), com 0 cortes (`registro/PASSAGEM_2026-12-15_MANHA.md` l.38); o que fazer com esse valor é escolha do responsável, com "pode" próprio.

[Nota de conferência de 15/12/2026, sem decisão (item 1 (conferência do PDF de Durre) da lista de 15/12 ~13h54; "1. Gravar a conferência do PDF de Durre, opção única (RECOMENDADO)."; "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."). Durre et al. (2010), J. Appl. Meteor. Climatol. 49:1615-1633, conferido pelo decisor-sab em 15/12/2026 no PDF trazido pelo responsável (SHA-256 f7fabcf2860783b421911fc4c00414c79e3ac635b8ce6780117c78676bbf8378; o PDF não está no repositório); páginas da revista; os sinais foram conferidos na imagem das p.1623, 1630 e 1631. N1, empate: o artigo não tem desempate. No apêndice A, passo 2 (p.1630): "Having proceeded through the entire time series, the values with the largest number of violations are flagged"; na Tabela 3 (p.1623): "In each iteration, values with the most inconsistencies". Todos os valores empatados no máximo são reprovados, como a [proposta] do parágrafo "Empate" acima (l.250); o exemplo da l.254 (o valor errado que só contradiz o próprio dia empata, e saem os dois) confere. Na leitura literal, o máximo é o da série inteira em cada volta; a leitura "o maior de cada conflito" dá outro resultado em cadeias de dias (item 2 da mesma lista). N2, passo 4 do apêndice A (p.1630): os dias em que, depois das voltas, a máxima ainda fica abaixo da mínima têm as duas reprovadas, "regardless of the magnitude of the difference"; nas voltas a tolerância é de 1 °C (passo 1). O resumo do artigo no item (M) (l.246) e o `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.44, item 2(a), não trazem o passo 4. O custo da M-2 escrito na l.248 ("mínima até 1 °C acima da máxima passaria") não confere com o artigo: pelo passo 4, as duas são reprovadas. A M-2 não muda, e a escolha M-3 (entrada de 15/12 "escolhas M-3 e M-igual" do topo do registro/SAB_V2_DECISOES.md) fica como está; reabrir é só do responsável. Na M-3 o passo 4 não é preciso (toda mínima acima da máxima no mesmo dia já conta nas voltas): no caso isolado o resultado é o do artigo, e num caso misto a M-3 pode reprovar menos valores (teste sintético do decisor-sab, fora do repositório). N3, igualdade: nas voltas a igualdade não é violação ("<" estrito, passo 1, p.1630), mas a Tabela 1 (p.1619; texto na p.1618) reprova a máxima e a mínima iguais em dois casos: as duas iguais a 0 °C (o zero usado como código de falta) e a máxima igual à mínima em 10 ou mais dias do mês (todas as máximas e mínimas do mês). A frase da M-igual (l.253) "lá a igualdade não é inconsistência" está incompleta (item 3 da mesma lista). N4, Δrank (apêndice C, p.1631-1632): passo 1, a menor diferença absoluta entre o total do alvo e os das vizinhas nos 3 dias, e zero se o alvo fica entre a menor e a maior vizinha ("otherwise, it is set to zero"); passo 2, a mesma diferença a partir dos ranks percentuais (rank em porcentagem entre os totais diferentes de zero da estação em todos os anos, na janela de 29 dias centrada no dia, com pelo menos 20 valores diferentes de zero); passo 3, limite = −45,72·ln(Δrank) + 269,24 mm (o "−" conferido na imagem), ajustado nas faixas de Δrank de 0% a 5%, 40% a 60% e 90% a 99%; passo 4, sem rank do alvo ou de vizinhas em número suficiente, o limite é "the maximum of the above function, or 269.24 mm". A Fig. 7 (p.1627) confere o sinal e a unidade: Δrank 26 (pontos percentuais) dá 120,3 mm (a conta dá 120,28 mm), e o total reprovado é de 146,5 mm (26,2 mm acima do limite, +21,8%). O artigo não fixa: se o zero do passo 1 vale para os ranks, o Δrank abaixo de 1, a fórmula do rank e quantas vizinhas com rank bastam (itens 5 a 8 da mesma lista). N5, ação do 4c: o total do alvo é reprovado ("the target total is flagged", passo 3, p.1631), de forma automática (resumo, p.1615, "fully automated"; p.1616, "ignore values flagged by preceding checks"); sai só a precipitação do dia na estação alvo ("PRCP(0) at target", Tabela 4, p.1624). O teste é dos dois lados (o alvo acima da maior ou abaixo da menor vizinha, passo 1, p.1631), e as l.175-176 falam só de "acima". Vizinhas no artigo: a ≤ 75 km, defasagens de −1, 0 e +1 dia, pelo menos 3 em cada um dos 3 dias e, se houver mais de 7, as 7 mais próximas (p.1625); a ordem da escolha 11 (l.53) segue como desvio declarado da 4c-1. "Percentile based" é o nome desta variante na Tabela 4 (p.1624): a frase "o artigo não tem percentil" (l.273) e o "não é percentil" do `FALTA_PARA_RODAR_2026-12-13.md` l.46 querem dizer que não há percentil de corte. Nenhuma linha acima muda; as marcas "[literatura, a conferir]" das l.151 e l.175 ficam até o "pode" da troca do texto (4d-1); o `FALTA_PARA_RODAR_2026-12-13.md` não muda; a emenda 3 ainda não está gravada no protocolo.]
- Escolha do responsável (15/12/2026, 13h54 de Brasília (16:54 UTC)): V-1 em (V), volta do teste iterativo ("2. Volta do teste iterativo, opção V-1 (RECOMENDADO)."; "Pode, só texto, pela exceção de 13/12 (commit 3986b362), no validacoes-2, cada item num commit só e na ordem dos números, com conferência no GitHub depois de cada um. [...] Nada grava no protocolo, nada roda na fila, nada vai ao Earth Engine."; item 2 da lista de 15/12 ~13h54; opções da conferência de Durre et al. (2010) feita pelo decisor-sab em 15/12/2026, com a recomendação V-1 marcada só como recomendação): em cada volta do teste iterativo da 4a-2 e da M-3, percorrida a série inteira, são reprovados todos os valores com o maior número de inconsistências da série naquela volta, empates incluídos (apêndice A, passo 2, p.1630; Tabela 3, p.1623; nota de conferência acima, N1). Não escolhida: V-2 (em cada conflito, reprovado o valor com mais inconsistências, os dois no empate; desvio declarado do apêndice A). Com esta escolha, o "empate em aberto" das linhas das escolhas 4a-2 (l.261) e M-3 (l.254) fica fechado pelo texto do artigo (todos os empatados no máximo reprovados), sem mudar essas linhas. Regra 5: fixada antes dos dados (§5 "[antes dos dados]", l.148); nenhuma contagem dos testes de Durre et al. (2010) foi feita; já vistas, sem esses testes, as variáveis do ar das automáticas no D37 M1 (§0, l.85-87). A emenda 3 ainda não está gravada no protocolo.

Ordem: (M) e 4a juntos (mesmo código iterativo); 4b e 4c independentes; 4d por último.

## Duplicatas das variáveis do ar (D39 §2b.2 item 2; rascunho, sem escolha)
[Rascunho de 15/12/2026, sem escolha, sem decisão, modo seguir sozinho (regra 0b), sem 'pode' do responsável: só as opções, com a recomendação do decisor-sab marcada só como recomendação; a escolha de cada item é do responsável, com "pode" próprio, antes de rodar e sem ver os pares das variáveis do ar. Regra 5: nenhum par das variáveis do ar foi calculado (o controle parcial de 11/12 é só de precipitação, l.71-72 e `FALTA_PARA_RODAR_2026-12-13.md` l.39; o GHCNh não foi comparado com nada, registro/SAB_V2_DECISOES.md, entrada de 13/12/2026 da escolha 7A); já vistas: as variáveis do ar das automáticas no D37 M1 (l.87). Fontes: [protocolo] D39:59-60 (duplicatas: ≤ 1 km e valores idênticos ou r ≥ 0,99; fica a da fonte original, "o caso comum entre INMET, GHCN e ISD"), D39:61-62 (defasagem 0 × ±1 dia) e D39:69-70 (tamanho mínimo); escolhas do responsável de 13/12/2026 em `pesquisa/resultados_d39/ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md` (ESP), l.32-38 ("onde esta seção e o resto do arquivo diferem, vale esta seção", l.32). Nada aqui muda o §1 (l.94-111), o §2 (l.112-117) nem o ESP.]

Já escolhido pelo responsável em 13/12 (transcrito, sem opção):
- 2B (ESP l.34): na temperatura máxima e mínima do ar, na umidade relativa do ar, na velocidade do vento a 2 m e na radiação solar, duplicata só com ≤ 1 km e valores idênticos; a ≤ 1 km e não idêntica, "co-localizado, instrumentos diferentes"; o r ≥ 0,99 não se usa.
- Tolerância de "idêntico" (ESP l.37): metade do passo de resolução de cada fonte, com ≥ 365 dias em comum e ≥ 99% dos dias: temperatura máxima e mínima do ar 0,05 °C; umidade relativa do ar 0,5 ponto percentual; velocidade do vento a 2 m 0,05 m/s; radiação solar, metade do passo da unidade do arquivo. ⚠ Provisórios: os passos (0,1 °C, 1 ponto, 0,1 m/s) não vêm do repositório e não foram conferidos; a unidade da radiação solar também não (ESP l.37 e l.39).
- Co-localizados numa coluna própria; por rede, duplicatas, inconclusivas, co-localizadas e novas (ESP l.38).
- 3A (ESP l.35): código OMM e ICAO só para achar candidatos, nunca para decidir; ⚠ não conferido se os arquivos os trazem.
- 4A (ESP l.36): GHCNh agregado na janela de 0–24 UTC das variáveis do ar, dia só com ≥ 22 horas, defasagem 0 e ±1 dia conferida. A janela de 0–24 UTC é escolha de 12/12 ainda não gravada no protocolo (l.22; `registro/PASSAGEM_2026-12-15_MANHA.md` l.37).
- BR-DWGD só como marca; nenhuma estação sai por estar nele (ESP l.47).

(DA1) Conflito, sem escolha. O D39:59 admite "valores idênticos ou r ≥ 0,99" para toda variável; a 2B (ESP l.34) tira o r ≥ 0,99 das variáveis do ar. O próprio ESP ainda traz r ≥ 0,99 sem distinguir a variável nas l.24 (§2, item 2) e l.68 (§5, item 3); dentro do ESP vale a l.34, pela l.32. Para a emenda 3 seguir a 2B, ela precisa trazer a 2B como mudança datada do D39:59 nas variáveis do ar, com a autorização de 13/12. Aplicar o r ≥ 0,99 nas variáveis do ar reabriria a 2B: não é opção deste rascunho; só o responsável a reabre.

(DA2) Unidade da decisão do par.
- DA2-1: por variável: cada variável com ≥ 365 dias em comum é um par próprio, com a tolerância dela; sai só a série da variável duplicada; a mesma estação pode ser duplicata numa variável e co-localizada noutra. Protege: não perde uma variável que só uma das fontes tem; segue a tolerância por variável (ESP l.37) e a marcação por variável do BR-DWGD (ESP l.45). Custo: o rastro (REPROVADOS.csv, D39:91-92) passa a ter uma linha por variável; uma estação pode juntar variáveis de fontes diferentes.
- DA2-2: por estação, exigindo todas: o par é duplicata só se todas as variáveis com ≥ 365 dias em comum saírem idênticas; aí sai a estação da fonte não original, menos as variáveis que só ela tem. Protege: uma origem só por estação. Custo: uma variável agregada de outro jeito (efeito apontado na ESP l.37) deixa a estação inteira como co-localizada, e as variáveis copiadas entram duas vezes na grade.
- DA2-3: por estação, bastando uma: a estação é duplicata se uma variável sair idêntica. Protege: pega a cópia mesmo com agregação diferente noutra variável. Custo: pode tirar variáveis que a outra fonte mede de outro jeito; ⚠ a 2B não diz qual variável decide, então é regra nova.
- Recomendação do decisor-sab (só recomendação): DA2-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): DA2-1 ("Item 6 (DA2), opção DA2-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): nas variáveis do ar, a decisão do par é por variável (cada variável com ≥ 365 dias em comum é um par próprio, com a tolerância dela; sai só a série da variável duplicada; a mesma estação pode ser duplicata numa variável e co-localizada noutra). A emenda 3 ainda não está gravada no protocolo.

(DA3) Dia com dado e dias em comum nas variáveis do ar (os itens 1 e 6 do §1, l.96 e l.102-104, só tratam da precipitação).
- DA3-1: como os itens 1 e 6, por variável: valor diário da variável presente nas duas séries, mesma data nominal, defasagem 0, sem QC; nas séries horárias, dia só com ≥ 22 horas na janela de 0–24 UTC (GHCNh pela 4A, ESP l.36; INMET automática pelo mesmo critério, [proposta]); a fração de idênticos e o r em ±1 dia só como informação, como no item 10 (l.110). Protege: o molde já fixado para a precipitação e a 4A. Custo: ⚠ a janela das leituras das convencionais do INMET nas variáveis do ar não está conferida no repositório; se não for 0–24 UTC, a mesma estação pode sair co-localizada (efeito da ESP l.37).
- DA3-2: como DA3-1, mas o par é decidido na defasagem (0 ou ±1 dia) com a maior fração de idênticos, quando ela chegar a 99%. Protege: reconhece a cópia lançada com a data deslocada. Custo: muda, só nas variáveis do ar, o item 10 (±1 dia só como informação) e a defasagem 0 dos itens 1 e 3; regra nova, a declarar na emenda.
- Recomendação do decisor-sab (só recomendação): DA3-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): DA3-1 ("Item 7 (DA3), opção DA3-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): dia com dado e dias em comum nas variáveis do ar como os itens 1 e 6 do §1, por variável (mesma data nominal, defasagem 0, sem QC); nas séries horárias, dia só com ≥ 22 horas na janela de 0–24 UTC (GHCNh pela 4A; INMET automática pelo mesmo critério, o [proposta] da opção); fração de idênticos e r em ±1 dia só como informação, como no item 10. Segue o ⚠ do item: a janela das leituras das convencionais do INMET nas variáveis do ar não está conferida no repositório. A emenda 3 ainda não está gravada no protocolo.

(DA4) Tamanho mínimo provisório nas variáveis do ar (o item 7 do §1, l.105-106, é da precipitação; ⚠ o D39:69-70 não diz se é por variável).
- DA4-1: por variável: ≥ 1 ano civil com ≥ 80% dos dias com o valor da variável (≥ 292 em 365, ≥ 293 em 366), denominador sempre o ano civil inteiro, como no item 7. Protege: o molde já fixado. Custo: uma estação pode atender numa variável e não noutra.
- DA4-2: por estação: atende se qualquer variável do ar atender. Protege: menos estações fora. Custo: entram variáveis com poucos dias.
- Recomendação do decisor-sab (só recomendação): DA4-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): DA4-1 ("Item 8 (DA4), opção DA4-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): tamanho mínimo provisório nas variáveis do ar por variável: ≥ 1 ano civil com ≥ 80% dos dias com o valor da variável (≥ 292 em 365, ≥ 293 em 366), denominador sempre o ano civil inteiro, como no item 7 do §1. Segue o ⚠ do item: o D39:69-70 não diz se é por variável; a emenda 3 declara a leitura. A emenda 3 ainda não está gravada no protocolo.

(DA5) Fonte original nas variáveis do ar (o §2, l.112-117, só trata da precipitação).
- DA5-1: a rede que opera a estação é a original, como no §2: estação do INMET também no GHCN-Daily ou no GHCNh, a original é a do INMET e o registro do GHCN sai como duplicata; qualquer outro caso, a decidir pelo responsável. Protege: o molde do §2 e o "fica ... a da fonte original" (D39:59-60). Custo: ⚠ não conferido se os arquivos do GHCN trazem o operador ou o código OMM (ESP l.35); a operadora sai do cadastro do INMET a ≤ 1 km.
- DA5-2: ordem fixa de fontes para qualquer par (INMET; depois as estaduais e as de pesquisa; por último as cópias internacionais). Protege: nenhum par fica a decidir. Custo: regra nova; pode ficar com a cópia quando quem opera é outra rede.
- DA5-3: todo par das variáveis do ar a decidir pelo responsável, caso a caso. Protege: nada decidido por regra. Custo: o número de pares só se conhece depois de rodar; a rodada espera a escolha; os pares seriam vistos antes de escolher (como os 3 pares do §2, l.115-117).
- Nota: pela 7A (registro, entrada de 13/12/2026 da escolha 7A), a REDEMET só entra se o aeroporto faltar no GHCNh; não se espera par REDEMET × GHCNh.
- Recomendação do decisor-sab (só recomendação): DA5-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): DA5-1 ("Item 9 (DA5), opção DA5-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): nas variáveis do ar, a rede que opera a estação é a fonte original, como no §2 (estação do INMET também no GHCN-Daily ou no GHCNh: fica a do INMET, e o registro do GHCN sai como duplicata); qualquer outro caso vai ao responsável. Segue o ⚠ do item: não conferido se os arquivos do GHCN trazem o operador ou o código OMM (ESP l.35). A emenda 3 ainda não está gravada no protocolo.

(DA6) Velocidade do vento a 2 m: em que altura se compara. ⚠ A tolerância de 0,05 m/s (ESP l.37) vem com o nome do dicionário; a fonte não diz se a comparação é da velocidade medida ou da já levada a 2 m (item 17, l.59: eq. 47 da FAO-56, com a altura do metadado de cada estação; D39:108).
- DA6-1: velocidade medida, antes da conversão, com a tolerância de metade do passo da fonte. Protege: reconhece a cópia mesmo quando as duas fontes trazem alturas de metadado diferentes. Custo: lê a ESP l.37 como tolerância da variável, não "a 2 m"; a emenda declara essa leitura.
- DA6-2: velocidade já levada a 2 m (item 17), com 0,05 m/s. Protege: a leitura literal da ESP l.37. Custo: a mesma série com alturas de metadado diferentes nas duas fontes sai co-localizada; a duplicata passa a depender da conversão, ainda a conferir com estações (D39:108).
- Recomendação do decisor-sab (só recomendação): DA6-1.
- Escolha do responsável (15/12/2026, ~10h21 de Brasília): DA6-1 ("Item 10 (DA6), opção DA6-1 (RECOMENDADO)"; "Pode registrar cada escolha no rascunho da emenda 3 do D39, no topo do registro e no diário, [...] no validacoes-2. Só texto."): na velocidade do vento, a comparação de "idêntico" é da velocidade medida, antes da conversão para 2 m (item 17, l.59), com a tolerância de metade do passo da fonte; a emenda 3 declara essa leitura da ESP l.37. A emenda 3 ainda não está gravada no protocolo.

⚠ Fora deste rascunho: duplicatas dentro da mesma fonte (QC:128; o D39:59 fala de "mais de uma fonte") valem para todas as variáveis e seguem sem regra.

Ordem: DA2, DA3 e DA4 (DA3 e DA4 valem com qualquer opção do DA2); DA5 e DA6 independentes; a nota DA1 não pede escolha. Tudo antes do teste sintético (`registro/PASSAGEM_2026-12-15_MANHA.md` l.38, item 4).

## 10. Para gravar (fora deste rascunho)
1. Conferir no artigo de Durre et al. (2010) cada número marcado [literatura, a conferir].
2. ~~O responsável escolhe os números [proposta], a fonte original dos 3 pares, a janela do dia (item 3) e as definições
   de umidade relativa do ar e de vento (pendências 2 e 3 do PADRAO_NOMES).~~ Escolhido em 12/12 02h34 ("Versão
   auditada"; seção "Escolha do responsável").
3. Teste sintético antes do código (D39:4 e D39:232-233). [Nota de 15/12/2026, correção de citação, modo seguir sozinho (regra 0b), sem 'pode' do responsável: era "D39:223".]
