# Passagem de 13/12/2026 (noite): LEIA ESTE ARQUIVO, depois `PASSAGEM_2026-12-13_AUDITORIA.md` e `PASSAGEM_2026-12-13_MANHA.md`
Só texto. Nada rodou na fila, nada foi baixado, nada foi gravado no Earth Engine. Escrita para outra conta continuar. Estado do `validacoes-2` antes desta passagem: `cf2e1814` (13/12, noite de Brasília). **Número de linha do registro anda a cada commit: cite por busca, nunca por número guardado aqui.**

## 1. Regras de trabalho do responsável (valem para a próxima conta)
- Português; lê no celular; respostas curtas; limite de uso curto (economizar).
- Só leitura até ele dizer "pode"; **um item por mensagem**; cada "pode" cita arquivo e ação e termina com "só isso; não vale para outros itens"; um bloco por opção; nenhum valor de exemplo.
- **O primeiro bloco de código é sempre o item que o texto da própria resposta recomenda** (regra de coerência pedida em 13/12; ainda NÃO gravada, ver §4). Outro critério (custo, limite) vai no texto e em bloco separado, rotulado "alternativa, não recomendado".
- O decisor-sab confere cada texto de "pode" que grave ou altere registro, e a "Conferência das fontes" dele é mostrada **completa**. Números sempre com valor e diferença (ex.: 1,33% (+0,33 ponto sobre 1%)).
- Exceção da regra 9 (3986b362, gravada no CLAUDE.md em 52e94aa1): só decisões só de texto **já cobertas por decisão em vigor**, listadas pelo nome. Escolha nova não entra: cada uma pede o seu "pode".

## 2. O que foi feito em 13/12 (tudo só texto, tudo conferido no GitHub)
- `52e94aa1`: exceção da regra 9 no `CLAUDE.md` e no `.claude/agents/decisor-sab.md` (linha do item 12), com entrada no topo do registro. **PR #54** (só o `decisor-sab.md`, 1 commit, 1 arquivo) **juntado** pelo responsável (13/12, 18h31 UTC); a `main` já tem a exceção.
- **PR #53** (`cabecalho-rotina-gravacao`, só o texto do cabeçalho do `rotina_gravacao.yml`) **fechado sem juntar**, sem comentar; **o ramo foi mantido**. Não há PR aberto.
- `17fbfb9e`: vento, opção (a): segue na grade própria do D39 (fase 1), com a 1b só onde o BR-DWGD fica de reserva; substitui o item 4 da entrada de seis escolhas; notas nos 5 trechos. A definição única de vento continua aberta.
- `cac123cb`: escolha 17A (`pre_gravacao_v2.py` fica em rascunho, em `registro/rascunhos/pre_gravacao_v2.py.txt`, sem commit como código) e três PENDENTE marcados RESOLVIDO.
- `aeed1d64`: escolha 12A (a E3 vale contra a precipitação entregue no V2, no mesmo pixel e dia; onde o BR-DWGD for a reserva, contra a dele; o denominador do k3 continua o do ERA5-Land do mês).
- `cf2e1814`: escolha 3A (umidade volumétrica do solo de 0–100 cm como está no SAB_V2, sem correção e com aviso, até o D40) como **desvio declarado** da regra 5 e da emenda 2 do D13; nota datada no D13 (antes da "Emenda 3") e nota na entrada das seis escolhas.
- Conferência de leitura do solo 0–100 cm (etapa A, U0, Brasil): condição 1 ❌ nas três rotas; no teto 1,33% (+0,33 ponto sobre 1%) ERA5 2026, 2,44% (+1,44) histórico, 5,51% (+4,51) GFS; parado com ≥ 10 mm 19,09% (+14,09 sobre 5%), 22,12% (+17,12), 6,91% (+1,91).

## 3. Escolhas do responsável JÁ FEITAS nesta conversa e AINDA NÃO GRAVADAS como decisão
Foram aceitas ao aceitar as recomendações do decisor-sab. **Nenhuma está registrada como decidida; cada uma pede o seu "pode".**
- **5A (leitura do objetivo de 11/12, 21h30):** histórico, ano atual e previsão, todos com identidade própria. Só registro no topo.
- **6A (PENDENTE de 12/12 03h33, "o que adiantar sem os downloads"):** preparar o código e o teste sintético da fase 2 do D38 e escrever as 2 emendas de desvio (rodar fora da ordem do item 11 da emenda 5; redes que chegarem depois), cada passo com "pode" próprio. Código passa pela revisão do decisor-sab.
- **7A (verdade independente do ar):** emenda trocando ISD/GSOD por GHCNh (a REDEMET só se faltar aeroporto), gravada **antes** do cruzamento (nada foi comparado, D38). Muda protocolo: entra junto com a emenda.
- **8A (rota dos downloads, emenda 5 do D38 × regra 4 do CLAUDE.md):** emenda: os downloads ficam no aparelho do responsável, para o Drive. Muda protocolo.
- **13A (D39 §5, pontos que pioram):** o quadro mostra a contagem e a porcentagem de pontos que ficam no BR-DWGD, por variável × região × período, **sem régua**, como no D35. Vira emenda ao D39; deve ser fixada antes de rodar.
- **16A (armazenamento B9):** teste de 1 a 3 dias a 16 bits no SAB_SIM, relendo a cota do Earth Engine antes (a leitura de 11/12, 114,99 de 268,44 GB, está desatualizada). Gravar no SAB_SIM pede "pode gravar" próprio.

## 4. Regra de coerência do bloco recomendado: ainda NÃO gravada
Redação conferida pelo decisor-sab, a acrescentar à regra 9 do `CLAUDE.md` do `validacoes-2` e ao fim do item 12 do `.claude/agents/decisor-sab.md` (este muda nos dois ramos: commit aqui + PR na `main` de ramo novo, só com esse arquivo; o PR é "pode" próprio e quem junta é o responsável):
"Coerência (decidida em 13/12/2026): o primeiro bloco de código, o recomendado, é sempre o item que o texto da própria resposta recomenda como próximo; nunca outro item por ser mais barato ou mais rápido. Se outro critério pesar (custo, tempo, limite de uso), diga-o no texto e ofereça esse item em bloco separado, rotulado "alternativa, não recomendado"."
Usa "primeiro" (não "final"), porque a regra 9 já pede a recomendada primeiro.

## 5. Ordem dos próximos "pode" (um por mensagem; o texto de cada um passa antes pelo decisor-sab)
1. Registro da 5A. 2. Emenda 7A (GHCNh). 3. Emenda 8A (rota dos downloads). 4. Emenda 13A (D39 §5). 5. Regra de coerência (CLAUDE.md + decisor-sab.md) e depois o PR na `main`. 6. As 2 emendas de desvio da 6A (cada uma com o seu "pode"). 7. Código e teste sintético da fase 2 do D38 (revisão item a item do decisor-sab antes do commit). 8. Registro da 16A. 9. Nova leitura da cota (só leitura). 10. "Pode gravar" do B9 no SAB_SIM.
**Sem escolha ainda (decidir antes de qualquer cruzamento ou rodada):** correções de texto 0b da auditoria (itens 2, 3, 4, 6, 7; a linha "Decisões abertas" ainda lista como abertos o T4 com o MGB e o ECMWF sem AIFS, já resolvidos); fontes SGB, AmeriFlux e LABREN; janela da precipitação (10–10 UTC é rascunho; o BR-DWGD pode ser 12–12); definição única de umidade relativa do ar e de velocidade do vento (média escalar × 0,75 no BR-DWGD contra módulo do vetor × 0,748 no ERA5-Land); calibração de 2026 contra o BR-DWGD (sem emenda); emenda 3 do D39 (rascunho; depende de downloads, do PDF de Durre et al. 2010 e do teste sintético); etapa em que entra o D40; o que ainda é PROPOSTA no D42; as 3 tarefas pendentes da fila (`d23b_refazer`, `k16`, `resolucao_modis`, desde 04/12). Etapa 1 e etapa 2 da rodada única e o "pode gravar" do SAB_V2: nenhum "pode" agora.
**Prazos:** 21/12 CEMADEN; ~23 a 26/12 D8; **31/12/2026 trava do SAB_V1**; ~06/01/2027 F1–F3; **antes de 10/01/2027 `rastro_pacotes`**; 11/01/2027 a conferência semanal falha se a defasagem do ERA5 passar de 10 dias.

## 6. O que NÃO foi conferido
- Se a V1.8 ou a V1.9 mudaram a umidade volumétrica do solo de 0–100 cm (só indício: `pesquisa/cascata/sim.py` altera só a 0–5 cm; o código gravado em `rotinas/gravacao` não foi lido).
- A fração acima da porosidade da 0–100 cm nunca foi medida; o "parado" da 0–100 cm por estado não existe no censo.
- Rodada `rotina_membros_v2.yml` (06h23) do D42: sem nenhuma execução registrada no GitHub às ~18h; release `previsao-v2-2026-12` do `sab-previsoes` tem 2026-12-13.csv.gz e 2026-12-13_v17g.csv.gz novos e **nenhum arquivo de membros**. Reconferir pelo `gh api`.
- A cópia V17G de 16h51: não conferida.
- O texto do "pode" desta passagem não foi conferido pelo decisor-sab (por economia de limite).

## 7. Erros a evitar (do dia)
- **Número de linha anda a cada commit** (cada commit de texto no topo do registro desloca tudo). Cite por busca. As citações "REG:3", "REG:5", "REG:9" etc. dos pedidos de hoje estavam 2 a 4 linhas fora.
- **Cite o protocolo pela seção certa:** o ponto da E3 está na **emenda 2, item 4, do D39** (e no §16, item 6, do D40), e não "no §3".
- **O bloco final tem de ser o item que o texto recomenda.** Hoje o texto dizia que o 3A pesava mais e o bloco oferecia o 5A.
- **Não registrar escolhas numa entrada só antes de conferir cada uma** (`434c7007` gravou seis juntas e três saíram com ❌).
- **O decisor-sab também erra estado:** afirmou que o PR da exceção esperava "pode" quando o #54 já estava juntado. Conferir PR, fila e `main` pelo `gh api` e `estado_sab.py` na hora.
- Uma escolha dada "só como escolha" **não é "pode" de gravar**.

## 8. Comando para abrir a próxima conta
Colar na conta nova:
```
Leia o CLAUDE.md do ramo validacoes-2 do repositório adaojunior0909-85/sab-pedidos (git fetch origin validacoes-2 e git checkout validacoes-2) e, depois, só estes arquivos: registro/SAB_V2_DECISOES.md (topo e seção DECISÃO EM VIGOR), registro/PASSAGEM_2026-12-13_NOITE.md, registro/PASSAGEM_2026-12-13_AUDITORIA.md e registro/PASSAGEM_2026-12-13_MANHA.md. Rode python3 .claude/hooks/estado_sab.py para o estado da fila e git log -20 --oneline do validacoes-2. Regras: só leitura até eu dizer "pode"; um item por mensagem; "pode" sempre com arquivo, ação e "só isso; não vale para outros itens"; um bloco por opção; nenhum valor de exemplo; o primeiro bloco é sempre o item que o texto da resposta recomenda; números sempre com valor e diferença; o decisor-sab confere cada texto de pode e eu vejo a Conferência das fontes completa; número de linha muda a cada commit, então confira por busca na hora. Meu limite de uso é curto: respostas curtas. Primeiro passo: mostre só o estado (último commit do validacoes-2, fila, PRs abertos e as escolhas minhas já feitas e ainda não gravadas). Depois mostre o próximo pode da ordem da seção 5 da passagem de 13/12 noite.
```
