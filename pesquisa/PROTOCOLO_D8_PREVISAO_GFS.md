# D8. Correção da previsão GFS (1 a 15 dias) em todas as variáveis que a previsão grava

**Situação: APROVADO pelo responsável em 30/11/2026 ("aprove o D8 conforme recomendou") e CONGELADO neste commit, antes de qualquer resultado.** Na hora do congelamento, `rotinas/resultados/previsao/erros.csv` (main, 29/11) só tinha linhas de prazo negativo (dias já passados na fotografia, de -8 a -5), nenhum dia PREVISTO conferido (`ACERTO.md`: 0 dias). Nada desta regra muda depois de ver erros; emenda só antes de rodar a etapa afetada, datada. Falta escrever o script da análise (`rotinas/previsao/d8_analise.py`), antes dos primeiros dias conferidos (~03/12).
Escrito sem olhar nenhum erro da previsão: em 29/11 o `rotinas/resultados/previsao/erros.csv` tinha 0 dias conferidos
(o ERA5 só chegou até 21/11 e as fotografias começaram em 24/11). Quando aprovado, o commit que congela este arquivo
vem antes de qualquer resultado, como nos protocolos D1–D7.

Pedido do responsável (29/11): "o ajuste deve ser para o maior número de variáveis possíveis, não algumas específicas".

## 0. Por que

- A prévia do motor acusa um salto da Tmax máxima nacional na emenda ERA5 → GFS de +2,3 °C (limite ±2; +2,4 na
  auditoria J5 da V1.5, em outubro). Isso olha só um pixel e uma variável: não diz se a previsão tem viés.
- A matriz do GFS (V2.1) foi calibrada contra o BR-DWGD de 2021–2025. Os dias ERA5 que substituem a previsão são
  calibrados de outro jeito e têm vieses próprios, medidos em 2026 (D5, D6): radiação do Norte e vento do Nordeste
  acima das estações, chuva abaixo dos pluviômetros na V1.7. Se a V1.8 revista for gravada, os dias ERA5 mudam, a rota
  GFS não, e a emenda pode crescer na chuva, na radiação e no vento.
- Objetivo: a previsão (a) emendar sem degrau com o dia que vai substituí-la e (b) não ficar pior que as estações.

## 1. As variáveis

| Grupo | Variáveis | Como entram no teste |
|---|---|---|
| Entradas do GFS (6) | chuva, Tmax, Tmin, UR, radiação, vento | correção direta (candidatos da seção 4) |
| Derivadas (2) | VPD, ETo | recalculadas das entradas corrigidas, com as fórmulas do motor (`vpd_e_ea`, `eto_penman_monteith`); nunca ajuste à parte |
| Balde do solo (6) | ET real, transpiração, escoamento superficial e subsuperficial, umidade do solo 0–5 e 0–100 cm | recalculadas pela réplica do balde do motor (seção 3); se a réplica não passar na conferência, só relato |
| Sem previsão hoje (2) | temperatura do solo e da folha | vazias nos dias GFS (o GFS não tem essas grandezas); módulo D8-c, separado e opcional |

As 14 que a rota GFS grava são testadas; as 2 vazias têm módulo próprio. Nenhuma fica de fora sem motivo escrito.

## 2. Dados

- **Previsão:** as fotografias diárias da rotina "acerto da previsão" (`rotinas/previsao/acerto_previsao.py`), nos 706
  pontos da grade de 1°: as 14 bandas desde a primeira execução com a versão de 30/11 (de 24 a 29/11, só 7: chuva, Tmax,
  Tmin, UR, vento, radiação, ETo). Cada fotografia guarda também a rodada do GFS, a faixa de prazo do motor
  (`Faixa_Prazo_GFS`: L1, L2a5, L6a10, L11a15), a versão do algoritmo e o método da temperatura. As fotografias
  conferidas ficam guardadas em `fotografias/conferidas/` (antes eram apagadas).
- **R1, referência de continuidade:** o dia ERA5 do SAB que substitui o dia previsto, **lido de novo na hora da
  análise** (só leitura), na versão do motor em vigor naquele momento. Se a V1.8 revista for gravada antes da análise,
  todos os dias de referência são lidos na V1.8; a análise não mistura versões (dia de referência com versão diferente
  da maioria fica de fora e é contado).
- **R2, verdade de chão (veto, não alvo):** pluviômetros da ANA (telemetria, chuva diária; mesmo serviço do D1 e do D5)
  e, se o responsável baixar do portal do INMET os dados de dezembro, as estações automáticas (Tmax, Tmin, UR,
  radiação, vento), com a mesma leitura e os mesmos filtros do D6. Sem R2 para uma variável, a condição C4 não se aplica
  e isso é dito no resultado.
- **Fora:** dias `provisoria_gfs_incompleta` e `falha_latencia_gfs`; pontos fora da máscara entregue (classes 1–3).

## 3. Réplica do balde nos pontos (para as 6 variáveis do solo)

O balde do motor é aritmética pura (curva-número, ET real = ETo × k_et × g(umidade), drenagem 4%, tetos), ancorado no
último período ERA5 de cada pixel. A réplica em Python usa: as entradas fotografadas; o estado inicial = a umidade do
último dia ERA5 (a linha "persistência" da fotografia); e k_et, f_transp e a umidade de referência dos 15 dias ERA5
anteriores, lidos do banco (só leitura), como o motor faz.
**Conferência da réplica, antes de usá-la:** com as entradas SEM correção, a réplica tem de reproduzir os valores
fotografados das 6 variáveis do balde (mediana da diferença relativa ≤ 1% e p95 ≤ 5%, por variável). Se não
reproduzir, aquela variável do balde fica só no relato (erro da previsão contra R1, sem regra) e isso é dito.

## 4. Candidatos (fixados antes)

Unidade de correção: **variável de entrada × faixa de prazo do motor (4) × região (5)**, só no mês do calendário que
tiver dados; os outros meses ficam neutros (fator 1 ou deslocamento 0) até terem dados próprios.

| Código | O que faz | Variáveis |
|---|---|---|
| G0 | nada (a previsão atual) | todas |
| G1 | aditivo: x − viés médio do treino (previsão − R1) | Tmax, Tmin, UR; depois a amplitude mínima de 1 °C e o limite 0–100 da UR, como no motor |
| G2 | multiplicativo: x × (Σ R1 ÷ Σ previsão) do treino, limitado a [0,80; 1,25] | chuva, radiação, vento; na chuva, fator 1 se a média do treino na região for < 1 mm/dia (lição do D7: denominador pequeno explode); na radiação, depois o limite do céu claro |
| G3 | G1 ou G2 só onde o viés do treino tem IC 95% sem o zero (bootstrap por dia-alvo, 1000 reamostragens, semente 20261130) | as 6 |

VPD, ETo e o balde são sempre recalculados das entradas (corrigidas ou não), nunca ajustados à parte.

## 5. Teste fora da amostra

Os dias-alvo (o dia previsto, não a fotografia) são ordenados no tempo e divididos em duas metades. **Dobra 1:**
estima na 1ª metade e confere na 2ª; **dobra 2:** o inverso. Todas as fotografias de um mesmo dia-alvo ficam na mesma
metade (um dia não aparece no treino e no teste). Mínimo de **10 dias-alvo por dobra** em cada faixa × região; abaixo
disso, aquela célula fica em G0 e é contada.

## 6. Regra de decisão (por variável de entrada × faixa × região; todas as condições, nas duas dobras)

- **C1:** o MAE contra R1 cai pelo menos 5% (na Tmax, na Tmin e na UR, ou pelo menos 0,1 °C / 0,5 p.p.).
- **C2:** o |viés| contra R1 cai, e não troca de sinal com tamanho maior que a metade do viés original (não passar do
  ponto, como a V1.9 no D7).
- **C3:** nenhuma derivada (VPD, ETo) e nenhuma variável do balde (as que passarem na conferência da seção 3) piora o
  MAE contra R1 em mais de 2% na mesma faixa × região.
- **C4 (veto das estações):** onde há pelo menos 30 estações ou postos da R2 na região para aquela variável, o MAE
  contra elas não piora mais de 2%.
- **C5 (física):** nenhum caso novo de Tmin > Tmax, UR fora de 0–100, radiação acima do céu claro ou valor negativo.

**Escolha:** entre os candidatos que passam, o de menor MAE médio nas duas dobras (empate: G3, o mais conservador);
nenhum passa → G0. **Brasil** e o **ganho sobre a persistência** são relatados, não decidem. **Emenda:** relato do salto
entre o último dia ERA5 e o dia L1 (máxima nacional da Tmax, como na prévia, e a média de cada região nas 14
variáveis), antes e depois da correção.

## 7. Depois de aprovado pela regra (cada passo com o responsável)

1. Fatores e deslocamentos reestimados com todos os dias-alvo, na mesma unidade (variável × faixa × região × mês).
2. Rota GFS nova no `sab-motor` (branch próprio): os fatores entram depois da matriz V2.1 e antes da ETo e do balde. O
   histórico e os dias ERA5 não mudam.
3. Simulação (05a, modo simular, nada gravado) com critérios fixados antes: só as variáveis aprovadas mudam (mais as
   derivadas e o balde); o deslocamento ou a razão observada em cada região e faixa = a esperada (±2%); 0 incoerência
   física; recorde do INMET; o salto da emenda relatado.
4. Gravar **só com o "pode gravar"** do responsável. O painel e o `sab_pedido.py` não mudam (a correção é na
   gravação), mas a conferência da leitura (K16) roda de novo.
5. Reavaliação mensal pelo mesmo protocolo: cada mês novo começa neutro até ter os 10 dias-alvo por dobra.

## 8. D8-c (opcional): temperatura do solo e da folha nos dias de previsão

Hoje ficam vazias nos dias GFS: usar a temperatura do ar criava degrau na emenda. Candidato único: por região e mês,
tsolo (e tfolha) = a + b·Tmédia + c·amplitude + d·radiação, ajustado nos dias ERA5 do banco de 2016–2023 e conferido
fora da amostra em 2024–2025 (só leitura, nos mesmos 706 pontos).
**Aprovar só se:** MAE ≤ 1,5 °C e correlação das anomalias ≥ 0,6 nas 5 regiões, e salto médio regional na emenda ≤ 1 °C
(com as entradas do GFS). Se não passar, continuam vazias, como hoje. Entrar na previsão exige o mesmo passo 7.

## 9. Quando

- **Coleta das 14 variáveis:** começa quando a versão nova da rotina estiver na `main` (precisa do PR). Cada dia sem
  ela perde, para sempre, a previsão das outras 7 variáveis daquele dia.
- **Relato prévio, sem decisão:** com ~10 dias-alvo conferidos (começo de dezembro).
- **Decisão:** quando as faixas L1, L2a5 e L6a10 tiverem 10 dias-alvo por dobra em todas as regiões (previsão: fim de
  dezembro, junto com o M6 do `PROTOCOLO_CORRECAO_FASE2.md`, que este D8 amplia de 3 para 14 variáveis). L11a15 decide
  depois, se demorar mais.

## 10. O que este protocolo não faz

Não refaz a matriz V2.1 (uma recalibração completa com o arquivo do GFS é outro trabalho, com protocolo próprio). Não
toca no histórico nem nos dias ERA5. R1 é o próprio SAB (ERA5 calibrado): mede a continuidade, não a verdade. Por isso
as estações têm veto (C4) e a versão do motor em vigor importa (seção 2).

## 11. Saídas

`pesquisa/resultados_d8/RESULTADOS_D8.md` (tabelas por variável × faixa × região, as duas dobras, o veto, a emenda);
`pesquisa/resultados_d8/fatores.csv`; o LOG em `rotinas/conferencia/logs/`.

## Nota de 24/12/2026 (nº 395): D8 encerrado sem decisão

Decisão do responsável de 24/12/2026, 11:26:49 UTC (08h26 de Brasília): "Decido: o D8 fica encerrado sem decisão, por misturar V1.7 e V1.9."

- **O que quer dizer:** nenhuma das regras acima foi aplicada até o fim. O D8 não aprovou nem reprovou nenhuma correção da previsão, e o
  `pesquisa/resultados_d8/` (na main) fica como o relato do que havia, sem valer como decisão.
- **Por quê:** a referência foi guardada em V1.7 até o dia 02/12/2026 e em V1.9 de 03/12 em diante, e as fotografias da previsão também mudam de versão a
  partir de 13/12. O `rotinas/previsao/d8_analise.py` escolhe a versão só pela referência. Perto de 31/12 ele poderia publicar uma aprovação
  com versões misturadas (conta pelas datas; `registro/SAB_V2_DECISOES.md`, nº 394, letra (o)). Nada do que grava no banco lê o `fatores.csv` dele.
- **O que muda na rotina:** o passo "D8 (correção da previsão, relato e decisão)" sai do `rotina_previsao.yml` por um PR na main, que o responsável
  junta. Até ele juntar, o passo continua rodando. As fotografias da previsão continuam sendo guardadas, e nada é apagado.
  Efeito a mais: só esse passo guardava a referência (`rotinas/resultados/previsao/d8_referencia/`, os dias do ERA5 em 706 pontos). Ela para
  de crescer; os dias já guardados (16/11 a 14/12/2026 na data desta nota) ficam.
- **Lugar deste arquivo:** o protocolo só existia na main. Esta cópia do validacoes-2 é igual à de lá até a seção 11; só esta nota é nova.
