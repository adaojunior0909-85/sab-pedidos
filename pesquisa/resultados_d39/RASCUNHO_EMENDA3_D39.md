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
- **Pendente, escolha dele** (D39:221, emenda 2, item 5.2): a janela do dia da grade. Referências:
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
| Precipitação | < 0 mm ou > 1.828,8 mm | > 300 mm | reprova: recorde mundial, [literatura, a conferir]; verificação: [proposta], abaixo dos maiores totais diários medidos no Brasil |
| Temperatura máxima do ar | < −20 °C ou > 50 °C | > 45 °C | [proposta], acima dos recordes do país |
| Temperatura mínima do ar | < −20 °C ou > 40 °C | < −10 °C | [proposta] |
| Umidade relativa do ar | < 0% ou > 100% | < 5% | [proposta] |
| Velocidade do vento a 2 m (média diária) | < 0 ou > 40 m s⁻¹ | > 15 m s⁻¹ | [proposta]; depende da definição de vento (pendência 3 do PADRAO_NOMES) |
| Radiação solar | < 0 ou > radiação no topo da atmosfera (Ra, FAO-56) | > 1,1 × radiação de céu claro (Rso) | Ra: [protocolo] D39:98; 1,1 × Rso: [proposta] |

A umidade relativa do ar também depende da pendência 2 do PADRAO_NOMES (uma definição só para todos os períodos).

## 5. Consistência interna [antes dos dados]
- Temperatura mínima do ar > máxima no mesmo dia: inconsistente ([protocolo] D39:98); [proposta] os dois valores do dia
  são reprovados.
- [literatura, a conferir] Máxima do dia abaixo da mínima do dia anterior ou do seguinte em mais de 1 °C: os dois
  reprovados.
- Radiação solar > Ra: reprovada ([protocolo] D39:98).

## 6. Linha reta, status, acumulados, zeros falsos e unidades [antes dos dados]
- **Linha reta:** ≥ 20 dias seguidos com o mesmo valor diferente de zero (precipitação) ou com o mesmo valor (temperatura
  máxima e mínima do ar): o trecho inteiro é reprovado [literatura, a conferir]. Na umidade relativa do ar, no vento e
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
  umidade relativa do ar, vento) ou em ln da razão (precipitação, radiação), sem o ciclo do ano, como o D10 faz com o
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

## 10. Para gravar (fora deste rascunho)
1. Conferir no artigo de Durre et al. (2010) cada número marcado [literatura, a conferir].
2. O responsável escolhe os números [proposta], a fonte original dos 3 pares, a janela do dia (item 3) e as definições
   de umidade relativa do ar e de vento (pendências 2 e 3 do PADRAO_NOMES).
3. Teste sintético antes do código (D39:4 e D39:223).
