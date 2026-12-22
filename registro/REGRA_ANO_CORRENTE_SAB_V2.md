# Regra do ano corrente do SAB_V2 (gravada em 12/12/2026)

Gravada em 12/12/2026 a partir do rascunho feito a pedido do responsável ("Pode os quatro", 12/12 02h24) e revisado por um revisor separado (Opus) em 12/12, com as correções dele aplicadas. **Autorização:** "Execute de forma automática tudo que acha necessário" (12/12 02h54, Brasília), em resposta à recomendação, aceitou as escolhas em bloco; "Pode seguir a ordem então a vamos agilizar isso" (12/12 07h35) aprovou gravar os 8 itens na ordem sugerida, um por vez, com o repositório livre. Esta regra é o item 6 de 8. **Só texto:** nada roda; nada muda no SAB_V1, no motor, na fila ou no Earth Engine. Cópia do rascunho: `registro/rascunhos_2026-12-12/regras_v2/2_REGRA_ANO_CORRENTE.md`.

Referências: `sab-pedidos` ramo `validacoes-2` commit `1097302` (os números de linha são desse commit); motor = `sab-motor/05b_motor_sab_v1_7b_GRAVACAO.py`, o arquivo que rodava na leitura (`rodar_motor.py:40`; o B10 cita o nome antigo `v1_7`, com o mesmo conteúdo). **Decidido** = o que leva "decisão do responsável (12/12/2026)". PROPOSTA = ainda não decidido.

## 1. O problema

O ano corrente (hoje 2026; depois, 2027) não tinha regra única no V2 (auditoria total, alto 7: `registro/rascunhos_2026-12-12/auditoria_total/AUDITORIA_TOTAL_SAB.md:21` e `:440`).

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
- matriz do GFS contra o BR-DWGD (motor `:111` e `:170`); é da previsão (`pesquisa/PROTOCOLO_D42_PREVISAO_PROPRIA.md`);
- fonte definitiva escrita no motor: `'BR-DWGD (ERA5 só onde falta)'` (motor `:320`).

Isso não combina com o pedido do responsável para o V2: "não depender dos dados dele" (B14, `registro/SAB_V2_DECISOES.md:182`) e "se o v2 será criada do zero e as outras bases servirão de referência" (11/12 17h41–17h43, `registro/SAB_V2_DECISOES.md:12`).

## 2. Regra

Neste §2, só está decidido o que leva **decisão do responsável (12/12/2026)**; o resto continua PROPOSTA.

### 2.1 Três camadas para cada dia (como no D37, emenda 3)
1. **Previsão**: o motor já cobre com o GFS do último dia ERA5-Land até hoje + 15 dias. Regra própria no D42 (`pesquisa/PROTOCOLO_D42_PREVISAO_PROPRIA.md`).
2. **Provisório**: ERA5-Land calibrado.
3. **Definitivo**: a fonte do ano fechado.

Cada imagem guarda fonte e versão (`D37:174-175`); dias substituídos vão para backup antes (`D37:185-186`); toda gravação pede "pode gravar".

### 2.2 Ramo A: depois que o D39 for aprovado (B14)
- **Definitivo = grade própria do ano**, feita como no D39 §6 (**decisão do responsável (12/12/2026), 2b**). **Régua da troca (PROPOSTA):** a rede guardada e as redes independentes da emenda 5 do D38 (`D38:396-401`), com a regra do D39 §4; o BR-DWGD do ano entra só como comparação quando sair. (O D39 §6 diz "com a regra do §4", e a tabela do §4 é "grade nova × BR-DWGD", `D39:124`: ao pé da letra isso esperaria o autor; ver §3f.)
- **O D37, emenda 3, vira reserva** do V2 (vale antes do D39 aprovado ou se ele não for aprovado; **decisão do responsável (12/12/2026), 2b**, com nota datada no fim da emenda 3 do D37). A B10 continua sendo decisão à parte do SAB_V1.
- **Calibração do provisório contra o SAB-E** (**decisão do responsável (12/12/2026), 2a**): refazer quantis, climatologia e teto da precipitação com o histórico do SAB-E. PROPOSTA para o desenho: para escolher e validar, vale o desenho do D38 §5 (ajuste 1986–2015, teste 2016–2025, 2026 independente, verdade nas estações brutas). Depois de aprovado, o ajuste final usa o período mais longo em que o ERA5-Land e o SAB-E existem juntos (regra 5); mudar o desenho do D38 §5 seria desvio declarado.
- **Correção por região × mês** (D38, emenda 4, item 7; PROPOSTA): é medida de novo depois da recalibração contra o SAB-E; as duas não se somam sem novo teste.
- **Pontos pendentes do D39 §5** (onde a grade ainda piora e fica o BR-DWGD; PROPOSTA): o provisório segue calibrado contra o BR-DWGD, com aviso, e o definitivo espera o BR-DWGD do ano; se ele não sair, o ponto fica provisório com aviso. Nesses pontos o ramo A **não** é independente, e isso vai dito.
- **T-troca em toda troca para o definitivo** (PROPOSTA), com o SAB-E do ano no lugar do BR-DWGD: (a) cada correção do V2 medida de novo na base definitiva (`D37:180-181`); (b) degrau dos 30 dias antes e depois da emenda contra o p95 natural de 1991–2020 **do SAB-E** (`D37:182-184`); (c) backup. Vale também para a emenda 2025/2026.
- **As 8 bandas que seguem no ERA5-Land calibrado na fase 1** (`D39:202-204`; PROPOSTA): a umidade volumétrica do solo segue calibrada pelo SMAP (`SICSB_SOLO_2015_2025`, motor `:171`), como hoje; as outras seguem a regra delas no D38, emenda 4. Os pixels sem BR-DWGD (classes B e C e borda) seguem a correção que o motor já usa até o D39 dizer outra coisa.
- **Avaliações do ano corrente contra estações**: mês válido = ≥ 90% dos dias pareados e no máximo 3 dias seguidos sem par (`D37:445`).

### 2.3 Ramo B: antes da aprovação do D39, ou se ele não for aprovado
- O provisório continua calibrado como hoje (contra o BR-DWGD), com aviso nos dias de que depende do autor (**decisão do responsável (12/12/2026), 2a**).
- O definitivo é o BR-DWGD do ano, depois do T-troca (D37, emenda 3).
- Isso fere o pedido de independência; é a transição enquanto não há grade própria.

### 2.4 Ramo C: calibrar já contra as estações (fora)
- Calibrar o provisório direto contra as estações brutas (a verdade do D38 §5), sem esperar o D39.
- Custo: só cobre bem onde há estações; precisa de interpolação para o resto.
- **Fica fora** (**decisão do responsável (12/12/2026), 2a**).

### 2.5 D39 aprovado só em parte
O ramo vale **por variável** (e por ponto, via D39 §5). Exemplo: nos pontos em que a precipitação ficar no BR-DWGD tratado (escolha 1a de 12/12, na nota de vigência do B13 (`registro/SAB_V2_DECISOES.md`, linha do B13): só onde a grade própria piorar), a precipitação do ano corrente segue o ramo B, e as variáveis do ar seguem o ramo A.

### 2.6 O ano de 2026
- O V2 ainda não existe: o script que monta o V2 está planejado como "1961–2026" e "nada disso existe ainda" (`registro/SAB_V2_DECISOES.md:213-214`). [nota de 21/12/2026, item (2) da decisão de 21/12 05:13:09 UTC (topo do registro/SAB_V2_DECISOES.md): a primeira gravação do SAB_V2 cobre só 1961–2025; 2026 entra depois, em gravação própria, pelas regras já gravadas; sem apagar texto]
- A avaliação de 2026 é refeita em janeiro de 2027, com o ano fechado (`D37:440`). O responsável disse esperar o ano completo "somente em janeiro de 2027" (`D37:426`); é expectativa, não regra.
- Ramo A: 2026 entra no V2 com a calibração refeita contra o SAB-E. O definitivo sai quando houver estações de 2026 para a grade do ano; quando esses dados saem **não está registrado** (o D39 §6 diz só "quando os dados de um ano saem").
- Ramo B: 2026 fica como no V1 até o BR-DWGD de 2026, que está "sem data".

### 2.7 A partir de 01/01/2027
- **A partir de 01/01/2027, nenhum dia entra no SAB_V1** (trava de 12/12/2026 07h27: o SAB_V1 termina em 31/12/2026; topo do `registro/SAB_V2_DECISOES.md`).
- **Os dias de 2027 entram só no SAB_V2**, que segue esta regra quando o script dele existir. Até lá, não há produto do SAB atualizado depois de 31/12/2026. Isso decorre da trava; não é decisão nova.
- **2c, sem efeito:** a trava de 12/12 07h27 (SAB_V1 termina em 31/12/2026) tira os dias de 2027 do SAB_V1. (No rascunho, a 2c punha os dias de 2027 na V1.7b do motor, com aviso.) Também não há regra V1.8/V1.9 para 2027: o fator da precipitação e o k3 são de 2026 (`v18_diario.py:6`).
- Mapas de terceiros que não saem a tempo repetem o último ano com aviso, como o D40 já faz (`pesquisa/PROTOCOLO_D40_MODELO_PROPRIO.md:118`).
- **Código da virada:** conferido em 12/12, só leitura (2d). A lista está no §2.8.

### 2.8 O que o código faz em 01/01/2027 (conferido em 12/12, só leitura)

Lido no `sab-pedidos` e no `sab-motor` (`05b_motor_sab_v1_7b_GRAVACAO.py`), **antes da trava de 12/12 07h27**. Depois dela, o motor passou à V1.7d (`DATA_LIMITE_FIM = '2026-12-31'`) e a diária tem `FIM_SAB_V1 = '2026-12-31'`. Onde a lista abaixo diz que dias de 2027 entram no SAB_V1 pela V1.7b, vale a trava: nenhum dia de 2027 entra no SAB_V1. Os fluxos agendados ficam na `main`. A capa, o encadear e a coleta da previsão rodam o código do `validacoes-2`; a gravação, a K26, a fila, o acerto, o RONI e o piloto rodam o código da `main`. **Nada para de rodar em 01/01/2027.** Dois pontos quebravam mais tarde (a capa já foi corrigida), e outros ficam desatualizados sem quebrar.

**Quebra depois:**
1. **Capa da página de pedido** (`pesquisa/capa_anomalia.py:234`, código do `validacoes-2`, rotina diária): na leitura, só buscava dias até `2027-06-01`.
   - A partir de **18/05/2027**, a previsão (`:240`) começaria a ser cortada.
   - Quando o ERA5 de 01/06/2027 fosse gravado (por volta de 06/06/2027), o mapa dos últimos 30 dias pararia em 31/05/2027.
   - O aviso que a página mostra ("Os dias de 2026 vêm do ERA5-Land calibrado...", `:262`) também envelhece.
   - **Corrigido em 12/12/2026, commit 203b08c** (item 4 de 8): a coleção do ano corrente vai de 2026-01-01 até hoje + 20 dias (`janela_atual(hoje)`), com teste sintético em 12/12/2026, 20/05/2027 e 31/12/2028. O 29/02/2028 (`:297`) e o aviso da página (`:262`) ficaram como estavam. Texto da correção: `registro/rascunhos_2026-12-12/regras_v2/6_CORRECAO_CAPA.md`.
2. **Conferência semanal da gravação** (`rotinas/gravacao/conferencia_gravacao.py:28`, igual nos dois ramos): só olha até `2028-01-01`. Por volta de **22/12/2026**, a checagem da linha `:43` (a previsão tem de ir até hoje + 10 dias) passaria a falhar na versão anterior ao PR #51; **nota de 13/12/2026:** já corrigida pelo PR #51 (commit 896c7168 na `main`; os mesmos arquivos, byte a byte, no `validacoes-2` pelo commit 0669d492; `teste_conferencia_gravacao: ok`, conferido em 13/12): a meta da previsão é o menor entre hoje + 10 dias e 31/12/2026, e nada falha em 22/12, 28/12 ou 04/01/2027; só o atraso do ERA5 acima de 10 dias passa a falhar, a partir de 11/01/2027.

**Fica desatualizado, sem quebrar:**
1. **Gravação da V1.8/V1.9** (`v18_diario.py`): não é agendada; são tarefas que a fila só faz quando alguém dispara (`fila.py:488-496`, `:617-620`). `escolher()` (`:68-75`) deixa de fora tudo o que não é `SAB_2026_*` (`gravar_v18.py:46`), e o teste da linha 298 confirma isso com `SAB_2027_01_02`. Na leitura, os dias de 2027 ficariam na V1.7b, e o log diz "fora de 2026" (`:239`, `:289`); o rascunho chamava isso de escolha 2c, hoje sem efeito pela trava. O `gravar_v18.py:105` só deixa de listar dias de 2028.
2. **K26 mensal** (dia 15): a rodada 1 é só 2026 (`K26_auditoria_final.py:123`, `RODADAS 1: (2026, 2026, ...)`; filtro na `:1468`). Os dias de 2027 não são auditados por ela.
3. **Fila da conferência** (`main`, `fila.py:160-164`; no `validacoes-2`, `:1094`): continua olhando só 2026 e ignora 2027. Hoje ela já diz "faltam N dias", porque a V1.8 regravou dias de 2026. Esse problema já existe e não vem da virada.
4. **Correção por pixel nos pedidos** (`sab_pedido.py:99`, `FIM_HISTORICO_CORRECAO = '2026-01-01'`, igual nos dois ramos): continua só no histórico até 2025. 2026 fechado não ganha a correção. Isso combina com a decisão 2b: a fonte definitiva do ano fechado é a grade própria.
5. **Piloto da temperatura** (`main`, `pesquisa/piloto.py:183`): anda com o ano, mas a primeira emissão de 2027 (03/01/2027) roda `extrair_sab(2027, ...)` com zero dias de 2027 antes da emissão. Esse caso nunca foi testado. **[Nota de 22/12/2026, "pode" do responsável de 17/12/2026 18:39:03 UTC: o piloto não ficava só desatualizado, ele quebrava. O teste sintético de 17/12 (`pesquisa/teste_piloto_virada_ano.py`, commit 351d9ca no `validacoes-2`) mostrou que a emissão de 03/01/2027 falhava em `piloto.py:90` (`ee.Image.cat` de lista vazia), e que depois dela a tabela vazia da rodada 3 quebrava o `hindcast.py:93` e os dias GFS da persistência eram contados no ano errado; o passo "Conferir" daquele dia também não rodaria. Corrigido pelo PR #56 (commit c6c8edd, só `pesquisa/piloto.py`), juntado na `main` em 17/12/2026 18:35:25 UTC (merge badd698e); o teste com a correção dá 17 OK e 0 falha. Texto acima mantido como histórico.]**

**Sem efeito:**
- No motor, `DATA_LIMITE_PROTECAO = '2025-12-31'` (`:205`), `CONVERTER_EM_DEFINITIVO = False` (`:209`) e `DIA_MASCARA_CANONICA = '2025-12-31'` (`:325`) não dependem do ano corrente. Na leitura, os dias de 2027 entrariam como provisórios ERA5 pela V1.7b, com as mesmas matrizes de 1986–2025; pela trava, não entram.
- Os dias de 2026 **não ficam travados** em 01/01: o motor ainda pode reescrevê-los, salvo os provisórios V1.8 e V1.9 que ele mantém (`:191`, `ALGORITMOS_PROVISORIOS_ACEITOS`). Travar 2026 é decisão à parte, ligada à 2b.
- `pesquisa/capa_checar_grade.py` e o resto do `K26_auditoria_final.py` são leituras de 2026 e não precisam mudar.

**Mexer em qualquer um destes pede "pode" próprio** (regra 0).

## 3. Onde o registro se contradiz ou fica em silêncio

**(a) Janela do dia da precipitação.** 1961–2025: 12 a 12 UTC (BR-DWGD); 2026: 00 a 24 UTC (ERA5-Land), sem ajuste (`entrega/JANELA_DA_PRECIPITACAO.md:8-12`); o D20 decidiu "a janela do dia fica como hoje" (`:13`). O rascunho da emenda 3 do D39 recomenda, só para a precipitação da grade, 10 a 10 UTC (`pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md:27`); a escolha está pendente (`:103-104`; D39, emenda 2, item 5.2). Se a grade mudar de janela, o provisório pode ser somado na mesma janela, porque o ERA5-Land é horário (PROPOSTA).

**(b) Precipitação histórica:** decidida em 12/12 (1a, na nota de vigência do B13 (`registro/SAB_V2_DECISOES.md`, linha do B13)): grade própria, com o BR-DWGD tratado só onde ela piorar. A calibração da precipitação do ano corrente segue a mesma divisão por ponto.

**(c) A emenda da calibração de 2026 ainda não existe.** O "Pode registrar com (c)" respondeu a uma recomendação que dizia "depois tratar a calibração de 2026 numa emenda própria" (`D38:317-318`). Esta regra pode servir de texto para ela; não foi gravada como emenda ao D38.

**(d) Atraso do ERA5-Land.** O motor já cobre o buraco com o GFS, do último dia ERA5-Land até hoje + 15. Só não está registrado de quantos dias é o atraso.

**(e) Ano das estações "completo".** Não há regra. PROPOSTA: a grade do ano só é feita quando cada região tiver pelo menos a média de estações válidas dos 5 anos anteriores menos 10%; abaixo disso, o ano fica provisório com aviso. O número não tem fonte; é ponto de partida para ele decidir.

**(f) Régua da troca anual ambígua.** O D39 §6, item 3, compara com o ERA5-Land calibrado (`D39:144`); o item 4 troca "com a regra do §4" (`D39:145`), cuja tabela é contra o BR-DWGD (`D39:124`). O §2.2 propõe a rede guardada e as redes independentes (PROPOSTA).

## 4. Teste antes de valer (regra 5)
- Sintético 1: ano inventado com degrau conhecido na emenda; o teste (b) do T-troca tem de acusar.
- Sintético 2: ERA5-Land com viés conhecido; a recalibração contra o SAB-E tem de recuperá-lo.
- Primeiro uso real: 2026, refeito em janeiro de 2027.

## 5. Pontos de decisão e situação em 12/12/2026

1. **Referência da calibração do provisório (inclui 2026 no V2):** decidido (2a): ramo A (SAB-E) depois do D39 aprovado; ramo B (BR-DWGD, com aviso) até lá; ramo C fora.
2. **Fonte definitiva do ano fechado no V2:** decidido (2b): grade própria do ano (D39 §6), com nota no D37, emenda 3, dizendo que o BR-DWGD vira reserva.
3. **Régua da troca anual** (§3f): PROPOSTA, sem decisão (rede guardada e redes independentes, com o BR-DWGD só como comparação).
4. **Pontos pendentes do D39 §5** no ano corrente (ficam dependentes do BR-DWGD, com aviso): PROPOSTA, sem decisão.
5. **Dias de 2027 no SAB_V1:** resolvido pela trava de 12/12 07h27; a 2c ficou sem efeito (§2.7).
6. **B10** (ligar a troca no motor do V1 quando o BR-DWGD publicar 2026): segue como decisão à parte.
7. **Janela do dia** do provisório: sem decisão (a mesma que ele escolher para a grade).
8. **Ano das estações completo** (§3e): sem decisão.
9. **Conferir o código da virada** (§2.8): feito em 12/12, só leitura (2d). Mexer pede "pode" próprio.

## 6. Decisões do responsável (12/12/2026)

"Execute de forma automática tudo que acha necessário" (12/12 02h54), em resposta à recomendação, e "Pode seguir a ordem então a vamos agilizar isso" (12/12 07h35), que aprovou a gravação (item 6 de 8).

- **§5 item 1, referência da calibração (2a). Decisão do responsável (12/12/2026).** Depois que o D39 for aprovado, a calibração do provisório segue o ramo A (grade própria). Até lá vale o ramo B (BR-DWGD), com aviso nos dias. O ramo C (calibrar direto nas estações) fica fora.
- **§5 item 2, fonte definitiva do ano fechado (2b). Decisão do responsável (12/12/2026).** A fonte é a grade própria do ano (D39 §6). Junto vai uma nota no D37, emenda 3: o BR-DWGD vira reserva (`pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`, fim da emenda 3).
- **§5 item 5, dias de 2027 no SAB_V1 (2c). Sem efeito:** a trava de 12/12 07h27 (SAB_V1 termina em 31/12/2026) tira os dias de 2027 do SAB_V1.
- **§5 item 9, conferir o código da virada (2d).** Feito em 12/12, só leitura (§2.8). Nada para em 01/01/2027, mas a conferência semanal da gravação passa a falhar já em 22/12/2026 (com a trava, a previsão acaba em 31/12/2026; corrigido em 12/12/2026, auditoria). A capa começaria a falhar em 18/05/2027 e foi corrigida em 12/12 (commit 203b08c); a conferência semanal da gravação, que se dizia falhar por volta de 22/12/2026 (não corrigida), está já corrigida pelo PR #51 (commit 896c7168 na `main`; os mesmos arquivos, byte a byte, no `validacoes-2` pelo commit 0669d492; `teste_conferencia_gravacao: ok`, conferido em 13/12): a meta da previsão é o menor entre hoje + 10 dias e 31/12/2026, e nada falha em 22/12, 28/12 ou 04/01/2027; só o atraso do ERA5 acima de 10 dias passa a falhar, a partir de 11/01/2027.
- **§5 item 6, B10 (12/12/2026). Sem efeito no SAB_V1** (trava de 12/12 07h27; D35, emenda 11-a): `CONVERTER_EM_DEFINITIVO = False` fica; a troca para o definitivo vale só no SAB_V2 e segue a 2b.
- **§5 itens 3, 4, 7 e 8:** sem decisão nova. Seguem como PROPOSTA ou como decisão à parte, como está no §5.
