# RASCUNHO, sem decisão: a rotina diária do SAB_V2 (nº 508)

27/12/2026. Escrito e testado só com dados inventados. Nada foi ligado, gravado ou lido no Earth Engine. Código em `rotinas/diaria_v2/`. Linhas citadas do commit 50092c4 (os registros crescem no topo: as linhas do DEC e do CONTINUAR_AQUI descem a cada item novo). Siglas: REGRA = `registro/REGRA_ANO_CORRENTE_SAB_V2.md`; D37, D38, D39 e D42 = os `pesquisa/PROTOCOLO_D*.md`; DEC = `registro/SAB_V2_DECISOES.md`; motor = a cópia V1.7 em `entrega/base_07/automacao_motor/sab-motor/05b_motor_sab_v1_7_GRAVACAO.py` (o que roda hoje é o V1.7d, em outro repositório, não lido aqui).

## 1. O que a rotina faz cada noite

| Camada | O que é | Regra | Situação |
|---|---|---|---|
| Previsão | GFS calibrado, do dia seguinte ao último do ERA5-Land até hoje + 15 | REGRA l.37; motor l.1058-1072 (rodada e prazo) | decidido o alcance; o método no V2 está em aberto (D42 §9, itens 6 e 8) |
| Provisório | ERA5-Land calibrado; toma o lugar da previsão sozinho | D37 l.176-179 | decidido |
| Definitivo | a fonte do ano fechado; toma o lugar do provisório só depois do T-troca | D37 l.180-188; REGRA l.49 | decidido no ramo B; no ramo A, o T-troca é PROPOSTA |

Também decidido, e que o código segue:
- um dia nunca passa para uma fonte pior (D37 l.176); a previsão só é sobrescrita depois de guardada nos pontos (D37 l.178-179);
- fonte e versão em cada imagem (D37 l.177; FD-1, DEC l.713); os dias trocados vão antes para uma cópia (REGRA l.41);
- os dias sem fonte definitiva ficam em imagem diária `SAB_V2_AAAA_MM_DD`; o mês só vira imagem mensal com todos os dias definitivos (DEC l.766-768);
- a FAO-56 em todo o V2, também em 2026 (`PADRAO_NOMES_SAB_V2.md`, pendência 5): o déficit de pressão de vapor e a evapotranspiração de referência do motor, que usa outra equação (motor l.722-723), são refeitos;
- 2027 no ramo B: a tabela de 2026 do fator da precipitação, com o aviso escrito (D38, Emenda 10, l.582-605);
- nenhum dia no SAB_V1 depois de 31/12/2026 (REGRA l.73), e **nenhum dia de 2027 no SAB até o "pode gravar" da etapa 2, "sem exceção"** (dito pelo responsável em 15/12, DEC l.1058);
- a primeira gravação cobre só 1961 a 2025; 2026 entra depois, em gravação própria (DEC l.641). **O "pode gravar" da etapa 2 não vale para 2026**, que pede o dele (DEC l.641). **Que 2027 também peça um próprio é leitura minha, a confirmar:** a DEC l.1058 só diz que não há dias de 2027 até o da etapa 2.

## 2. Ramo B e ramo A

| | Ramo B (D39 não aprovado, ou variável em que não entrou) | Ramo A (D39 aprovado) |
|---|---|---|
| Provisório | calibrado como hoje, contra o BR-DWGD, com aviso (REGRA l.53-56; 2a, decidido) | recalibrado contra o SAB-E: quantis, climatologia, teto (l.46; 2a, decidido); o desenho do ajuste é PROPOSTA |
| 2026 | "fica como no V1" até o BR-DWGD de 2026, "sem data" (l.70) | recalibrado contra o SAB-E (l.69) |
| Fator da precipitação | a tabela de 2026, feita com 2021–2025 (D38, Emenda 10, item 2) | refeito contra o SAB-E, trocado só pela regra do D38 §1 (item 4) |
| Definitivo | BR-DWGD do ano, depois do T-troca | grade própria do ano (2b, decidido); régua e ano completo sem decisão (REGRA §5, itens 3 e 8) |

**Ponto que muda o plano (leitura minha, a confirmar):** o V2 só é gravado depois de o responsável aprovar os resultados da fase 1. Então, no dia em que a diária do V2 puder ligar, o D39 já estará aprovado ou não, e o ramo B só vale nas variáveis em que a grade própria não entrou. Nas aprovadas, a regra pede o ramo A, e a recalibração contra o SAB-E só pode ser feita com o histórico pronto. Sem uma decisão, a diária dessas variáveis espera a recalibração, não só a gravação.

**A ponte contraria a letra da regra.** Usar o ramo B, com aviso, enquanto a recalibração do ramo A não passa não é o que a decisão 2a diz: "depois que o D39 for aprovado, a calibração do provisório segue o ramo A" (REGRA §6). Por isso é escolha do responsável, e não leitura do código.

**Trocar um provisório do ramo B pelo do ramo A não está escrito.** Falta a regra da cópia (a do ramo B ocuparia o lugar da que guarda a previsão) e a da versão do dia. Até lá, o dia ERA5-Land gravado em ramo diferente do escolhido vai para `parar`, com o motivo, e aparece nos problemas da noite. A previsão não tem essa trava: ela é refeita toda noite.

**O mesmo vale para trocar uma escolha que muda os valores:** `fator_da_precipitacao`, `oito_bandas_do_era5`, `pontos_pendentes`, `janela_da_precipitacao` e, só nos dias de 2026, `conteudo_de_2026`. Cada dia provisório leva na propriedade `escolhas_provisorio` o texto com que foi gravado, e o dia ERA5-Land em que ele difere do de hoje, ou que não o tem, vai para `parar`. A comparação é do texto: escrever a mesma escolha com outras palavras também para o dia. Ela não vê uma tabela nova com o mesmo nome (o fator refeito duas vezes, a recalibração do ramo A trocada). Antes de ligar com "refeito" ou com o ramo A, a propriedade tem de levar também o SHA-256 das tabelas usadas.

**O que da Emenda 10 do D38 está no código (`calibracao_v2.py`, `imagem_v2.py`):** a janela dos últimos 5 anos completos; a razão C3 de 0,8 a 1,5; o teto de 1,5 × o maior dia; a radiação solar até a de céu claro; o aviso de 2027; a parada em 2028 (item 7). **O que NÃO está:** Norte e Sudeste com fator 1; os expoentes (Sul 0, Nordeste 0,5, Centro-Oeste 0,5); a interpolação que preserva a média do mês (D28); a transição suave de 1° entre regiões (D26); o k3 (item 3); a troca do fator só pela regra do D38 §1 (item 4). Sem isso, a conta do C3 daqui não pode ir para a precipitação.

## 3. O que já existe e foi aproveitado

- Codificação em 16 bits e limites físicos: `montagem_v2.py` (`codificar_dia`, `fora_dos_limites`), sem mudar nada lá. Ela só aceita até 2025; a rotina contorna isso de fora (declarado em `imagem_v2.py`).
- FAO-56: `grade_d39.derivadas`. Nomes e datas das imagens: `juntar_mes_ee.py`. Limites da conferência: `regras_conferencia.py`.
- As contas da calibração e a escolha da rodada do GFS: escritas de novo com numpy, iguais às da cópia V1.7 do motor.
- A lição do nº 391 (`v18_diario.py`): o dia de previsão é refeito toda noite, também com a mesma rodada.
- Para juntar o mês e apagar as diárias: `juntar_mes_v2.py`, `juntar_mes_ee.py` e `apagar_diarias_ee.py` já servem. O teste passou janeiro de 2026 definitivo pela `juntar_mes_v2.py`.

## 4. O que é escolha do responsável

O código não tem valor padrão para nenhuma: sem a escolha, para e diz qual falta (`travas_v2.py`). As recomendações são sugestão do Claude, sem revisão do decisor-sab.

| Escolha | Por que está aberta | Sugestão |
|---|---|---|
| `ramos` | REGRA §2.5 é PROPOSTA; e a ponte do §2 acima | ramo por variável; o B vale de ponte, com aviso, até a recalibração do A passar |
| `conteudo_de_2026` | §2.6 não leva a marca de decidido | no ramo B, os valores do SAB_V1 (V1.9), com a FAO-56 refeita |
| `pontos_pendentes` | nos pontos em que a grade própria ainda piora (D39 §5), REGRA l.48, §2.5 e §5, item 4 são PROPOSTA | a da REGRA: provisório contra o BR-DWGD, com aviso; o definitivo espera o BR-DWGD do ano |
| `oito_bandas_do_era5` | a calibração das 8 bandas que seguem no ERA5-Land, REGRA l.50, é PROPOSTA | a da REGRA: o solo segue calibrado pelo SMAP, como hoje; as outras, pela Emenda 4 do D38 |
| `fator_da_precipitacao` | o fator refeito só entra pela regra do D38 §1 (Emenda 10, itens 4 e 5) | "tabela de 2026" até o refeito passar nessa regra |
| `versao_dos_dias` | a VR-1 só decidiu "V2.0" para a primeira gravação (DEC l.285) | "V2.0", com a origem em `fonte` |
| `janela_da_precipitacao` | REGRA §5, item 7 | 00 a 24 UTC, como hoje, até ele escolher a da grade |
| `metodo_da_previsao` | D42 §9, item 8 | o GFS com a matriz de hoje (K1), até o aceite do D42 |
| `solo_e_agua_na_previsao` | D42 §9, item 6 | o balde de hoje, com aviso |
| `aviso_2026`, `aviso_da_previsao` | só o texto de 2027 está escrito | "Dias de 2026: provisório do SAB_V2, calibrado com o BR-DWGD; será trocado pelo definitivo." e "Previsão do GFS calibrada; solo e água por conta simplificada." |
| `aviso_2027_outras` | o texto da Emenda 10 fala da tabela da precipitação; as outras variáveis do ramo B não têm texto | "Dias de 2027: temperaturas do ar, umidade relativa do ar, velocidade do vento a 2 m e radiação solar provisórias, calibradas com o BR-DWGD; serão trocadas pelo definitivo." (só as que estiverem no ramo B) |
| `copia_dos_provisorios` | ver o §5, item 1 | `SAB_BACKUP_{ano}_V2P` |
| `regua_da_troca`, `ano_completo` | só para o definitivo do ramo A (REGRA §5, itens 3 e 8) | podem esperar: só servem quando houver a grade própria de 2026 |

Fora do código: se um "pode gravar" pode valer para todas as noites (o do SAB_V1 valeu: `AUTORIZACAO_V19_DIARIO.txt`). O arquivo da rotina pede uma data de início e uma de fim; perto do fim, a noite grava só os dias cobertos e avisa dos outros.

O teste do degrau na emenda 2025/2026 (REGRA l.49, PROPOSTA) também não tem padrão: sem o resultado dele, a rotina não grava nenhum dia de 2026.

**Os passos que são só do responsável, em ordem:**
1. aprovar os resultados da fase 1;
2. o ensaio e o "pode gravar" de 1961 a 2025;
3. as escolhas deste §4, com a ponte do ramo B para o ramo A (§2), e o caminho da gravação diária (§7);
4. juntar o PR do `sab-motor`;
5. os resultados da recalibração do ramo A (com a ponte do ramo B, pode vir depois do 7 e do 8);
6. o degrau na emenda 2025/2026, se algum for acusado;
7. o "pode gravar" de 2026;
8. o "pode gravar" da diária, com início e fim, e juntar o PR da `main` que a liga;
9. quando acontecer: a troca do ano, com o degrau dela; juntar cada mês no Earth Engine e apagar as diárias dele, com "pode" próprio a cada vez (AD-1, DEC l.700); e apagar cópias.

## 5. O que o estudo achou

1. **Duas cópias com o mesmo nome.** A BK-2 (DEC l.708) põe na `SAB_BACKUP_AAAA_V2`, com o nome do dia, a cópia das diárias antes de juntar o mês; a AD-1 (DEC l.700) exige que ela seja igual às definitivas. O D37 (l.187-188) manda guardar também os dias ERA5-Land trocados. Na mesma coleção, uma ocuparia o nome da outra. Por isso a cópia dos provisórios precisa de coleção própria.
2. **O motor lê o próprio SAB_V1 para prever.** O estado do solo da previsão sai dos últimos 15 dias ERA5-Land do SAB_V1 (motor l.1548-1562), e a máscara, do dia 31/12/2025 (l.396). Como o SAB_V1 para em 31/12/2026, o motor não serve para 2027 só trocando o destino: tem de ler o estado no SAB_V2.
3. **A página e os pedidos.** O `sab_pedido.py` tira a origem do dia da propriedade `versao` (l.1194-1197). No V2 a origem está em `fonte`; sem mudar isso, um dia provisório do V2 sairia como "Desconhecido". É parte do "leitor do V2" (linha 8 da lista do `CONTINUAR_AQUI.md`).
4. **A fotografia da previsão** (`rotinas/previsao/fotografia_v2.py`) lê o SAB_V1. Para a regra do D37 (guardar antes de sobrescrever) valer no V2, ela tem de ler o V2.
5. **A lista de correções do T-troca (a) envelheceu.** O D37 l.182 cita F2w, X7reg, M2r, T2 e U0b; as cinco ficaram fora da primeira gravação. As que valem hoje no provisório são outras (o fator da precipitação, o E3, o R2 ou R2A e os cortes E-1). O código pede a lista a quem chama.
6. **Temperatura mínima do ar maior que a máxima no provisório:** a regra do nº 408 fala do histórico. A rotina só conta.
7. **Na previsão, as temperaturas do solo e da superfície saem vazias** (motor l.1258): é assim hoje e continua assim no V2.
8. **O aviso dos pontos pendentes do D39 §5 não sai na imagem.** O aviso é do dia inteiro; quais são os pontos só a lista `PONTOS_PENDENTES_AAAA.csv` diz.
9. **Uma gravação que falha no meio.** O dia é anotado antes da escrita, e a anotação só sai depois da leitura de volta igual. A noite seguinte grava de novo o dia anotado, sem copiar por cima da cópia boa. Se o que falhou era a troca para o definitivo, a noite não o refaz com o ERA5-Land (seria uma fonte pior): avisa, e a troca do ano o refaz.
10. **Uma cópia ERA5-Land que fica estragada trava a troca do ano naquele dia e nos seguintes.** A rotina nunca sobrescreve cópia de dia ERA5-Land, nem a que ela mesma gravou errada. A troca só segue depois de o responsável liberar apagar essa cópia; o dia em si fica como estava.
11. **A junção do mês não conhece o registro das gravações não conferidas.** `juntar_mes_v2.py` e `juntar_mes_ee.py` não sabem que um dia está anotado. Antes de juntar, é preciso conferir que o mês não tem dia no registro; isso ainda não está escrito. Depois de junto, a rotina recusa gravar qualquer dia do mês.

## 6. O código

| Arquivo | O que faz |
|---|---|
| `plano_v2.py` | que dias gravar, trocar, manter ou parar, com a rodada do GFS de cada um |
| `travas_v2.py` | trava ligada, parada em 2028, arquivo do "pode gravar" (não existe), histórico de 780 meses completo, destinos permitidos, escolhas sem padrão |
| `imagem_v2.py` | FAO-56, cortes, máscara, limites físicos, 16 bits, fonte, versão e avisos |
| `troca_v2.py` | o T-troca: correções medidas, degrau dos 30 dias, troca do ano |
| `calibracao_v2.py` | a recalibração do ramo A, só nos pixels do Brasil com as duas bases, e parte do fator da precipitação (§2) |
| `diaria_v2.py` | a noite inteira (ensaio por padrão), cópia antes, leitura de volta, conferência do período |
| `teste_diaria_v2.py` | o teste, com o Earth Engine e o motor de mentira |

## 7. O que falta escrever

**Já dá para escrever, sem gravar nada:** a mudança do motor para entregar os 16 campos do dia e ler o estado no V2 (PR no `sab-motor`, que o responsável junta); a porta do Earth Engine (listar, com as propriedades `ramo_b` e `escolhas_provisorio`; ler, copiar, gravar) e o registro das gravações não conferidas, guardado fora da memória, depois de escolher entre exportar de dentro do Earth Engine e passar pelo bucket (para o histórico, o nº 503 já escolheu "bucket só de passagem", `CONTINUAR_AQUI.md` l.109; para a diária, nada foi escolhido); a fotografia e o leitor do V2; o resto da Emenda 10 no fator da precipitação (§2).

**Só depois da gravação de 1961 a 2025:** a recalibração contra o SAB-E e o teste dela (com o SAB-E pronto); a entrada de 2026; o teste do degrau na emenda 2025/2026; ligar a noite.

**Só com 2026 fechado:** a avaliação de 2026 (D37 l.446), a grade própria de 2026 e a troca para o definitivo.
