# Rascunho 2: regra do ano corrente do SAB_V2

Rascunho de 12/12/2026, feito a pedido do responsável ("Pode os quatro", 12/12 05h24). **Não está gravado no repositório.** Gravar pede o "pode gravar" dele. Nada roda; nada muda no SAB_V1, no motor, na fila ou no Earth Engine. Revisado por um revisor separado (Opus) em 12/12; as correções dele estão aplicadas.

Referências: `sab-pedidos` ramo `validacoes-2` commit `1097302`; motor = `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py`, o arquivo que roda (`rodar_motor.py:40`; o B10 cita o nome antigo `v1_7`, com o mesmo conteúdo). PROPOSTA = ainda não registrado. **Prazo: antes de 01/01/2027.**

## 1. O problema

O ano corrente (hoje 2026; depois, 2027) não tem regra única no V2 (auditoria total, alto 7: `/mnt/project-files/sab_auditoria_total/AUDITORIA_TOTAL_SAB.md:21` e `:440`).

| Registro | O que diz | Onde |
|---|---|---|
| D37, emenda 3 (06/12) | Cada dia: BR-DWGD ('definitiva') > ERA5-Land calibrado > GFS; ano novo do BR-DWGD troca depois do T-troca | `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md:168-188` |
| B10 (SAB_V1) | Troca ERA5-Land → BR-DWGD desligada no motor | `registro/SAB_V2_DECISOES.md:178`; motor `:205` (`DATA_LIMITE_PROTECAO = '2025-12-31'`), `:209` (`CONVERTER_EM_DEFINITIVO = False`) |
| BR-DWGD de 2026 | "sem data" | `registro/SAB_V2_DECISOES.md:208` |
| D39 §6 | Depois de aprovado, cada ano é trocado pela grade própria do ano, "agora sem depender do autor" | `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md:140-148` |
| D38, emenda 5 | Calibração de 2026 contra o BR-DWGD (motor, fator da precipitação da V1.8, teto) fica "fora desta emenda" | `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md:321-322` |
| D38, emenda 5 | Correção por região × mês das variáveis do ar (emenda 4, item 7) "só para 2026 em diante, na parte que vem do ERA5-Land calibrado" | `D38:394-395` (item 7 em `D38:280-285`) |
| D38, emenda 4, item 4 | Precipitação de 2026 relida com o ano inteiro (λ do Sul) | `D38:265-268` |
| B7 e D38 §5 | Teste da calibração do motor: verdade = dados brutos das estações; ajuste 1986–2015, teste 2016–2025, 2026 independente | `registro/SAB_V2_DECISOES.md:175`; `D38:130-136` |

O D39 §6 não contradiz o D37, emenda 3: ele a substitui **se** o D39 for aprovado. O que falta é a calibração dos dias provisórios, que hoje é toda treinada no BR-DWGD:
- quantis do ERA5-Land contra o BR-DWGD (`SICSB_EQM_1986_2025`, motor `:36` e `:173`);
- climatologia `SICSB_1986_2025` (motor `:169`);
- teto da precipitação = 1,5 × o maior dia do BR-DWGD no pixel e mês (motor `:289-290`);
- fator da precipitação e k3 da V1.8, que só valem para 2026 (`rotinas/gravacao/v18_diario.py:6`);
- matriz do GFS contra o BR-DWGD (motor `:111` e `:170`); é da previsão (rascunho 4);
- fonte definitiva escrita no motor: `'BR-DWGD (ERA5 só onde falta)'` (motor `:320`).

Isso não combina com o pedido do responsável para o V2: "não depender dos dados dele" (B14, `registro/SAB_V2_DECISOES.md:182`) e "se o v2 será criada do zero e as outras bases servirão de referência" (11/12 17h41–17h43, `registro/SAB_V2_DECISOES.md:12`).

## 2. Regra proposta (PROPOSTA inteira)

### 2.1 Três camadas para cada dia (como no D37, emenda 3)
1. **Previsão**: o motor já cobre com o GFS do último dia ERA5-Land até hoje + 15 dias. Regra própria no rascunho 4.
2. **Provisório**: ERA5-Land calibrado.
3. **Definitivo**: a fonte do ano fechado.

Cada imagem guarda fonte e versão (`D37:174-175`); dias substituídos vão para backup antes (`D37:185-186`); toda gravação pede "pode gravar".

### 2.2 Ramo A: depois que o D39 for aprovado (B14)
- **Definitivo = grade própria do ano**, feita como no D39 §6. **Régua da troca:** a rede guardada e as redes independentes da emenda 5 do D38 (`D38:396-401`), com a regra do D39 §4; o BR-DWGD do ano entra só como comparação quando sair. (O D39 §6 diz "com a regra do §4", e a tabela do §4 é "grade nova × BR-DWGD", `D39:124`: ao pé da letra isso esperaria o autor; ver §3f.)
- **O D37, emenda 3, vira reserva** do V2 (vale se o D39 não for aprovado). A B10 continua sendo decisão à parte do SAB_V1 enquanto ele estiver em uso.
- **Calibração do provisório contra o SAB-E**: refazer quantis, climatologia e teto da precipitação com o histórico do SAB-E. Para escolher e validar, vale o desenho do D38 §5 (ajuste 1986–2015, teste 2016–2025, 2026 independente, verdade nas estações brutas). Depois de aprovado, o ajuste final usa o período mais longo em que o ERA5-Land e o SAB-E existem juntos (regra 5); mudar o desenho do D38 §5 seria desvio declarado.
- **Correção por região × mês** (D38, emenda 4, item 7): é medida de novo depois da recalibração contra o SAB-E; as duas não se somam sem novo teste.
- **Pontos pendentes do D39 §5** (onde a grade ainda piora e fica o BR-DWGD): o provisório segue calibrado contra o BR-DWGD, com aviso, e o definitivo espera o BR-DWGD do ano; se ele não sair, o ponto fica provisório com aviso. Nesses pontos o ramo A **não** é independente, e isso vai dito.
- **T-troca em toda troca para o definitivo**, com o SAB-E do ano no lugar do BR-DWGD: (a) cada correção do V2 medida de novo na base definitiva (`D37:180-181`); (b) degrau dos 30 dias antes e depois da emenda contra o p95 natural de 1991–2020 **do SAB-E** (`D37:182-184`); (c) backup. Vale também para a emenda 2025/2026.
- **As 8 bandas que seguem no ERA5-Land calibrado na fase 1** (`D39:202-204`): a umidade do solo segue calibrada pelo SMAP (`SICSB_SOLO_2015_2025`, motor `:171`), como hoje; as outras seguem a regra delas no D38, emenda 4. Os pixels sem BR-DWGD (classes B e C e borda) seguem a correção que o motor já usa até o D39 dizer outra coisa.
- **Avaliações do ano corrente contra estações**: mês válido = ≥ 90% dos dias pareados e no máximo 3 dias seguidos sem par (`D37:445`).

### 2.3 Ramo B: antes da aprovação do D39, ou se ele não for aprovado
- O provisório continua calibrado como hoje (contra o BR-DWGD), com aviso de que depende do autor.
- O definitivo é o BR-DWGD do ano, depois do T-troca (D37, emenda 3).
- Isso fere o pedido de independência; é a transição enquanto não há grade própria.

### 2.4 Ramo C (alternativa): calibrar já contra as estações
- Calibrar o provisório direto contra as estações brutas (a verdade do D38 §5), sem esperar o D39.
- Custo: só cobre bem onde há estações; precisa de interpolação para o resto. Consequência: independente do BR-DWGD desde já.

### 2.5 D39 aprovado só em parte
O ramo vale **por variável** (e por ponto, via D39 §5). Exemplo: nos pontos em que a precipitação ficar no BR-DWGD tratado (escolha 1a de 12/12: só onde a grade própria piorar), a precipitação do ano corrente segue o ramo B, e as variáveis do ar seguem o ramo A.

### 2.6 O ano de 2026
- O V2 ainda não existe: o script que monta o V2 está planejado como "1961–2026" e "nada disso existe ainda" (`registro/SAB_V2_DECISOES.md:213-214`).
- A avaliação de 2026 é refeita em janeiro de 2027, com o ano fechado (`D37:440`). O responsável disse esperar o ano completo "somente em janeiro de 2027" (`D37:426`); é expectativa, não regra.
- Ramo A: 2026 entra no V2 com a calibração refeita contra o SAB-E. O definitivo sai quando houver estações de 2026 para a grade do ano; quando esses dados saem **não está registrado** (o D39 §6 diz só "quando os dados de um ano saem").
- Ramo B: 2026 fica como no V1 até o BR-DWGD de 2026, que está "sem data".

### 2.7 A partir de 01/01/2027
- **Até o V2 estar no ar**, os dias de 2027 entram só no SAB_V1, pelo motor V1.7b. Esta regra passa a valer quando o script do V2 for montado, já com 2027 no período.
- **Não há regra V1.8/V1.9 para 2027**: o fator da precipitação e o k3 são de 2026 (`v18_diario.py:6`). **Escolha do responsável, 12/12, a gravar (2c):** os dias de 2027 ficam na V1.7b do motor, com aviso. O código já faz isso sozinho (§2.8, "Fica desatualizado", item 1); falta o aviso.
- Mapas de terceiros que não saem a tempo repetem o último ano com aviso, como o D40 já faz (`pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:118`).
- **Código da virada:** conferido em 12/12, só leitura (escolha 2d). A lista está no §2.8.

### 2.8 O que o código faz em 01/01/2027 (conferido em 12/12, só leitura)

Lido no `sab-pedidos` e no `sab-motor` (`05b_motor_sab_v1_7b_GRAVACAO.py`). Os fluxos agendados ficam na `main`. A capa, o encadear e a coleta da previsão rodam o código do `validacoes-2`; a gravação, a K26, a fila, o acerto, o RONI e o piloto rodam o código da `main`. **Nada para de rodar em 01/01/2027.** Dois pontos quebram mais tarde, e outros ficam desatualizados sem quebrar.

**Quebra depois:**
1. **Capa da página de pedido** (`pesquisa/capa_anomalia.py:234`, código do `validacoes-2`, rotina diária): só busca dias até `2027-06-01`.
   - A partir de **18/05/2027**, a previsão (`:240`) começa a ser cortada.
   - Quando o ERA5 de 01/06/2027 for gravado (por volta de 06/06/2027), o mapa dos últimos 30 dias para em 31/05/2027.
   - O aviso que a página mostra ("Os dias de 2026 vêm do ERA5-Land calibrado...", `:262`) também envelhece.
   - **Correção pronta, sem commit:** `6_CORRECAO_CAPA.md`.
2. **Conferência semanal da gravação** (`rotinas/gravacao/conferencia_gravacao.py:28`, igual nos dois ramos): só olha até `2028-01-01`. Por volta de **22/12/2027**, a checagem da linha `:43` (a previsão tem de ir até hoje + 10 dias) passa a falhar.

**Fica desatualizado, sem quebrar:**
1. **Gravação da V1.8/V1.9** (`v18_diario.py`): não é agendada; são tarefas que a fila só faz quando alguém dispara (`fila.py:488-496`, `:617-620`). `escolher()` (`:68-75`) deixa de fora tudo o que não é `SAB_2026_*` (`gravar_v18.py:46`), e o teste da linha 298 confirma isso com `SAB_2027_01_02`. Os dias de 2027 ficam na V1.7b, e o log diz "fora de 2026" (`:239`, `:289`). Isso é a escolha 2c, mas **sem aviso nos dados nem na página**. O `gravar_v18.py:105` só deixa de listar dias de 2028.
2. **K26 mensal** (dia 15): a rodada 1 é só 2026 (`K26_auditoria_final.py:123`, `RODADAS 1: (2026, 2026, ...)`; filtro na `:1468`). Os dias de 2027 não são auditados por ela.
3. **Fila da conferência** (`main`, `fila.py:160-164`; no `validacoes-2`, `:1094`): continua olhando só 2026 e ignora 2027. Hoje ela já diz "faltam N dias", porque a V1.8 regravou dias de 2026. Esse problema já existe e não vem da virada.
4. **Correção por pixel nos pedidos** (`sab_pedido.py:99`, `FIM_HISTORICO_CORRECAO = '2026-01-01'`, igual nos dois ramos): continua só no histórico até 2025. 2026 fechado não ganha a correção. Isso combina com a escolha 2b: a fonte definitiva do ano fechado é a grade própria.
5. **Piloto da temperatura** (`main`, `pesquisa/piloto.py:183`): anda com o ano, mas a primeira emissão de 2027 (03/01/2027) roda `extrair_sab(2027, ...)` com zero dias de 2027 antes da emissão. Esse caso nunca foi testado.

**Sem efeito:**
- No motor, `DATA_LIMITE_PROTECAO = '2025-12-31'` (`:205`), `CONVERTER_EM_DEFINITIVO = False` (`:209`) e `DIA_MASCARA_CANONICA = '2025-12-31'` (`:325`) não dependem do ano corrente. Os dias de 2027 entram como provisórios ERA5 pela V1.7b, com as mesmas matrizes de 1986–2025.
- Os dias de 2026 **não ficam travados** em 01/01: o motor ainda pode reescrevê-los, salvo os provisórios V1.8 e V1.9 que ele mantém (`:191`, `ALGORITMOS_PROVISORIOS_ACEITOS`). Travar 2026 é decisão à parte, ligada à 2b.
- `pesquisa/capa_checar_grade.py` e o resto do `K26_auditoria_final.py` são leituras de 2026 e não precisam mudar.

**Mexer em qualquer um destes pede "pode" próprio** (regra 0). Nada foi mudado no repositório.

## 3. Onde o registro se contradiz ou fica em silêncio

**(a) Janela do dia da precipitação.** 1961–2025: 12 a 12 UTC (BR-DWGD); 2026: 00 a 24 UTC (ERA5-Land), sem ajuste (`entrega/JANELA_DA_PRECIPITACAO.md:8-12`); o D20 decidiu "a janela do dia fica como hoje" (`:13`). O rascunho da emenda 3 do D39 recomenda, só para a precipitação da grade, 10 a 10 UTC (`pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md:27`); a escolha está pendente (`:103-104`; D39, emenda 2, item 5.2). Se a grade mudar de janela, o provisório pode ser somado na mesma janela, porque o ERA5-Land é horário (PROPOSTA).

**(b) Precipitação histórica:** escolhida em 12/12 (1a, a gravar; rascunho 1, §6): grade própria, com o BR-DWGD tratado só onde ela piorar. A calibração da precipitação do ano corrente segue a mesma divisão por ponto.

**(c) A emenda da calibração de 2026 ainda não existe.** O "Pode registrar com (c)" respondeu a uma recomendação que dizia "depois tratar a calibração de 2026 numa emenda própria" (`D38:317-318`). Este rascunho pode ser o texto dela.

**(d) Atraso do ERA5-Land.** O motor já cobre o buraco com o GFS, do último dia ERA5-Land até hoje + 15. Só não está registrado de quantos dias é o atraso.

**(e) Ano das estações "completo".** Não há regra. PROPOSTA: a grade do ano só é feita quando cada região tiver pelo menos a média de estações válidas dos 5 anos anteriores menos 10%; abaixo disso, o ano fica provisório com aviso. O número não tem fonte; é ponto de partida para ele decidir.

**(f) Régua da troca anual ambígua.** O D39 §6, item 3, compara com o ERA5-Land calibrado (`D39:144`); o item 4 troca "com a regra do §4" (`D39:145`), cuja tabela é contra o BR-DWGD (`D39:124`). O §2.2 propõe a rede guardada e as redes independentes.

## 4. Teste antes de valer (regra 5)
- Sintético 1: ano inventado com degrau conhecido na emenda; o teste (b) do T-troca tem de acusar.
- Sintético 2: ERA5-Land com viés conhecido; a recalibração contra o SAB-E tem de recuperá-lo.
- Primeiro uso real: 2026, refeito em janeiro de 2027.

## 5. O que só o responsável decide

1. **Referência da calibração do provisório (inclui 2026 no V2):** A (SAB-E, depois do D39), B (BR-DWGD, como hoje) ou C (estações direto, já). Recomendo A, com B como transição até a aprovação do D39.
2. **Fonte definitiva do ano fechado no V2:** grade própria do ano (D39 §6) ou BR-DWGD (D37, emenda 3). Recomendo a grade própria, com nota no D37, emenda 3, dizendo que vira reserva.
3. **Régua da troca anual** (§3f): rede guardada e redes independentes, com o BR-DWGD só como comparação.
4. **Pontos pendentes do D39 §5** no ano corrente: aceitar que ficam dependentes do BR-DWGD, com aviso.
5. **Dias de 2027 no SAB_V1**: ficar na V1.7b do motor ou abrir regra V1.8/V1.9 para 2027.
6. **B10** (ligar a troca no motor do V1 quando o BR-DWGD publicar 2026): segue como decisão à parte.
7. **Janela do dia** do provisório: a mesma que ele escolher para a grade.
8. **Ano das estações completo** (§3e).
9. **Conferir o código da virada** (§2.8) antes de 01/01/2027. Só leitura; mexer pede "pode" próprio.

Textos prontos (um por ação):

```
Pode gravar a regra do ano corrente com as escolhas 2a a 2c
```
A conferência do código foi feita em 12/12, só leitura: §2.8.

## 6. Escolhas do responsável (12/12)

Ele pediu em 12/12, às 05h54: "Execute de forma automática tudo que acha necessário", em resposta à recomendação. Cada escolha abaixo está marcada **escolha do responsável, 12/12, a gravar**: vale como decisão proposta, mas só entra no registro com o "pode gravar" dele.

- **§5 item 1, referência da calibração (2a). Escolha do responsável, 12/12, a gravar.** Depois que o D39 for aprovado, a calibração do provisório segue o ramo A (grade própria). Até lá vale o ramo B (BR-DWGD), com aviso nos dias. O ramo C (calibrar direto nas estações) fica fora.
- **§5 item 2, fonte definitiva do ano fechado (2b). Escolha do responsável, 12/12, a gravar.** A fonte é a grade própria do ano (D39 §6). Junto vai uma nota no D37, emenda 3: o BR-DWGD vira reserva.
- **§5 item 5, dias de 2027 no SAB_V1 (2c). Escolha do responsável, 12/12, a gravar.** Os dias ficam na V1.7b do motor, com aviso. O código já deixa 2027 de fora da V1.8/V1.9 (§2.8). O que falta é o aviso: uma propriedade nos dias, ou uma linha na capa e nos pedidos. Qualquer das duas pede "pode" próprio.
- **§5 item 9, conferir o código da virada (2d).** Feito em 12/12, só leitura (§2.8). Nada para em 01/01/2027. A capa começa a falhar em 18/05/2027 (correção pronta no rascunho 6), e a conferência semanal da gravação por volta de 22/12/2027.
- **§5 itens 3, 4, 6, 7 e 8:** sem escolha nova. Seguem como estão, com as recomendações do §5.
