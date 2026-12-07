# Passagem para a próxima conversa (06/12/2026, ~22h15 Brasília) — LEIA PRIMEIRO

> **Atualização 07/12 02h55:** leia antes `registro/SAB_V2_DECISOES.md` (decisões do V2 e situação da fila na madrugada; o GLEAM não estava rodando às 22h10, só começou às ~02h25).

Pedido do responsável (06/12, ~22h05): "Atualize tudo no GitHub inclusive toda essa nossa conversa de hoje para que a
outra conta consiga auditar tudo que foi feito. Que após isso irei começar uma nova chamada para economizar tokens,
então preciso de tudo bem detalhado para não perder informações".

- Conversa inteira de 06/12, com as mensagens dele e as respostas do Claude: `registro/conversas/CONVERSA_2026-12-06.md`.
  Só o texto, sem as saídas das ferramentas; e-mails trocados por [e-mail].
- Cada alteração, com a autorização literal: `registro/AUDITORIA_PROJETO.md`, linhas de 06/12 de cima para baixo.
- Passagem da tarde (continua valendo): `registro/PASSAGEM_2026-12-06.md`.
- Onde está cada dado: `registro/MAPA_DOS_DADOS.md`.
- **Regra 0 continua:** sem um "pode" do responsável na conversa, só ler, conferir e relatar.

## 1. O que foi feito à noite (horário de Brasília; autorização entre aspas)

| Hora | O quê | Autorização |
|---|---|---|
| ~21h05 | Segredos `GLEAM_USUARIO`/`GLEAM_SENHA` (criados por ele no GitHub) ligados no passo "Fila da conferência" do `rotina_conferencia.yml` | "Pronto adicionados e agora?" (continuação do T5 já autorizado na emenda 2) |
| ~21h10 | `pesquisa/sab_v2/gleam_sonda.py`: só entra no SFTP e lista. 1ª tentativa com `hydras.ugent.be` → "Authentication failed" (o aviso de falha das 21h09 na issue #25 é este) | idem |
| ~21h15 | Servidor trocado para **aether.ugent.be:2225**, o do e-mail do GLEAM que ele colou → conectou. Árvore em `pesquisa/resultados_d37/GLEAM_SONDA.md`: GLEAM 4.3a, 1980–2025, 0,1°, diário/mensal/anual, 14 variáveis | e-mail do GLEAM colado por ele |
| ~21h16 | PR #33 juntado **por ele** (00h16 UTC de 07/12). A coleta `rotina_previsao_v2.yml` está ativa | ele |
| 21h23 | **Emenda 8 do D37 (T5)** fixada antes de baixar; `pesquisa/sab_v2/d37_t5.py` (sintético e ensaio com o SAB real ok); tarefas `d37_gleam` e `d37_t5`; `d37_t5` entra na lista do aviso final; cadeia `so=d37_gleam,d37_t5` disparada | "Pode t5" |
| 21h29 | Documentação oficial do GLEAM lida do servidor (tarefa `gleam_docs`): `pesquisa/resultados_d37/GLEAM_DOCS.md` (README, Log e atributos de cada variável) | "Confira bem certo as fórmulas e dados" |
| 21h36 | **Emenda 9 do D37 (T5d)**: Ep, Ep_rad, Ep_aero, S, Ei, Ew, Es, Ec. A fórmula FAO-56 com as médias do mês do SAB reproduz a ETo gravada (r 0,999; viés −0,7%) | "Pode emenda 9" |
| 21h50 | **Rastreabilidade e Releases** (ver seção 3) | "Pode release e rastreabilidade" |
| 22h04 | Tentativa de **cancelar** a rodada repetida 47451376347 (`resolucao_modis`) → o GitHub recusou (409) | "As repetidas pode cancelar mas as outras sem realmente saber o que são não dá" |
| 22h06 | Tentativa de **apagar** a mesma rodada → o GitHub recusou (403). Ela segue "queued", sem dado nenhum | "Pode apagar a repetida" |
| ~22h10 | `min` das tarefas `d37_gleam`, `d37_t5`, `rastro_drive` e `rastro_pacotes` baixado para 200. Com 300/330 a fila recusava ("não cabe no tempo deste job": min × 1,5 > ~335 min). `rastro_drive` e `rastro_pacotes` disparados de novo | correção para cumprir o "pode release e rastreabilidade" |
| ~22h15 | Esta passagem; a conversa exportada; CONTINUAR_AQUI, ANDAMENTO, FALTA_SAB_V2 e CLAUDE.md atualizados | "Atualize tudo no GitHub…" |

Horários conferidos pelo horário de cada commit (`git log`); na auditoria, as linhas de 21h36 a 22h06 tinham sido
escritas com horários errados e foram corrigidas.

Também à noite, só leitura e relato:
- Explicação de todos os próximos passos.
- As 14 variáveis do GLEAM e o que confere com o quê.
- O mapa de pastas e tamanhos.
- Os dois vigias: a tarefa agendada do Claude foi apagada; o `vigia_fila.py` do GitHub, sem IA, continua.
- As rodadas "queued".

## 2. O que está rodando ou esperando (só leitura; nada grava no SAB_V1)

**Na fila** (uma tarefa por vez, exceto as `sem_vez`):
1. M7reg: rodando (`m7reg_asset`), só no SAB_SIM.
2. `d23b_refazer`, `resolucao_modis`, `k16` e `v18d_ensaio/prova`, esperando a vez.
3. Todo o D37, esperando a vez: `d37_a0`, `d37_p1,d37_p2`, `d37_m1_*`, `d37_u_*`, `d37_mod16,d37_t4`, `d37_u_celulas,d37_s_extrair,d37_s`, `d37_b5`, `d37_d1`.

**Sem esperar a vez** (não usam o Earth Engine):
- `d37_gleam,d37_t5`: rodada 47722123040 em andamento desde 00h24 UTC. **Conferir:** se terminou sem rodar ("não cabe no tempo", por causa do min 300 antigo), redisparar `so=d37_gleam,d37_t5`.
- `rastro_drive` e `rastro_pacotes`: redisparados às ~22h10.

**Aviso final:** a fila comenta **uma vez** na issue #25 quando as 10 tarefas da `D37_FINAIS` terminarem (agora inclui `d37_t5`).

**Rodadas presas em "queued"** (o GitHub não deixa cancelar nem apagar enquanto esperam; não têm dado):

| Rodada | Desde (UTC) | Cadeia |
|---|---|---|
| 47346430222 | 04/12 13h42 | **não identificada** (ele NÃO autorizou mexer) |
| 47451376347 | 05/12 00h02 | `resolucao_modis`, repetida; tentativas de cancelar e apagar recusadas |
| 47572919382 | 05/12 21h44 | `d23b_refazer`, única chamada |
| 47623172195 | 06/12 07h30 | `resolucao_modis`, a chamada que fica |
| 47708196496 | 06/12 22h08 | `conferencia_v18_gravada,k16` |

O `vigia_fila.py` manda e-mail sobre elas a cada 3 h ("[vigia-fila] … está há X h").

**Proposta pendente:** avisar uma vez só por rodada. Espera o "pode ajustar o vigia".

## 3. Rastreabilidade (novo; ver `registro/MAPA_DOS_DADOS.md` e `pesquisa/rastro/FONTES.md`)

**`pesquisa/rastro.py`**
- `registrar()`: uma linha no `pesquisa/rastro/manifesto_<fonte>.jsonl`, com fonte, versão, origem exata, data UTC, bytes, SHA-256, commit e rodada.
- Com `guardar_como` + `tag`, sobe o arquivo para uma **Release** do GitHub (permanente; 2 GiB por arquivo, 1.000 por Release).

**GLEAM (`d37_t5.py baixar`)**
- SHA-256 do arquivo global original.
- O **recorte do Brasil**, sem alterar os valores, vai para a Release `bruto-gleam-v4.3a`.
- Os anos já baixados sem recorte são refeitos sozinhos.

**`pesquisa/rastro_tarefas.py drive`**
- Os ZIPs do INMET lidos do Drive dele (só leitura): automáticas 2000–2026 (ids em `decisiva_d6h_dados.IDS` e `d24_automaticas.IDS`) e "BDMEP conv.zip".
- Vão para a Release `bruto-inmet`, partidos em 1,9 GB se precisar.

**`pesquisa/rastro_tarefas.py pacotes`**
- Junta todos os artefatos `grandes-*` válidos (45 GB em 59 artefatos; **vencem de 30/12/2026 a 04/01/2027**, retenção de 30 dias).
- Lista cada arquivo com SHA-256 (`pesquisa/rastro/pacotes_<data>_arquivos.csv.gz`).
- Guarda na Release `pacotes-<data>` só o que é novo ou mudou (um `.tar.gz` por pasta), com o índice em `pesquisa/rastro/PACOTES_<data>.md`.
- **Rodar de novo antes de 30/12** e depois do fim do D37, para pegar o que entrou depois.

**Earth Engine**
- Só a lista de coleções com versão, em `pesquisa/rastro/FONTES.md`; não há como tirar SHA-256.
- O SAB_V1 é o asset do próprio projeto.

**Zenodo (DOI imutável):** na publicação, não agora.

## 4. GLEAM: o que a documentação diz (base das emendas 8 e 9)

- E = Et + Eb + Ew + Ei + Es + Ec, e S = E/Ep.
- Ep pela equação de Penman, com uma parte radiativa (Ep_rad) e uma aerodinâmica (Ep_aero).
- Camadas do solo de 5 cm e 95 cm desde a 4.3. **Correção:** o Claude tinha dito "a zona das raízes não é 0–100 cm" sem conferir; a documentação mostra que é.
- Forçantes da 4.3a: MSWX (radiação, temperatura do ar, DPV), ERA5 (vento), MSWEP (precipitação), ESA CCI (umidade do solo assimilada). Por isso o GLEAM é referência, não verdade.
- Unidades: anual em mm/ano. O mensal vem do atributo do arquivo; o código converte se disser mm/dia.
- **Fora da comparação:** H (fluxo de calor sensível), porque o SAB não tem saldo de radiação da superfície.

**T5b (regra):** a banda `Transpiracao_Planta_mm` "se comporta como evaporação do solo" se o r com Eb for maior que com Et (quadro "melhora", p Holm < 0,05) no Brasil, sem veto regional. O dicionário diz que ela vem do `evaporation_from_bare_soil_sum` do ERA5-Land.

**T5d:** as divisões (ET real − transpiração) × (E − Et) e × (E − Eb) servem de segunda evidência.

## 5. Pendências do responsável

- Colar o **painel 2026.12.6** (`entrega/base_07/06_painel_sab_2026_12_6_PRONTO.js`) e a **página nova** (`Formulario.html`): ele ainda não colou, porque está no celular.
- Decidir depois dos resultados do D37: M7reg no SAB_V2, V1.9, D10, degrau de 2015 da umidade do solo, motor V1.8 antes de 2027, armazenamento do SAB_V2 (~240 GB) e "pode gravar" (lista em `registro/FALTA_SAB_V2.md`).
- "pode ajustar o vigia" (seção 2).
- Lembrete do CEMADEN: tarefa agendada em 21/12 às 09h37 (a única ativa da conta).

## 6. Próximos passos da próxima conversa, nesta ordem (economizar tokens)

1. Ler o `registro/PAINEL_FILA.md`.
2. Conferir que `d37_gleam` está baixando:
   - LOG `rotinas/conferencia/logs/d37_gleam.txt`, linhas "MB em … s";
   - Release `bruto-gleam-v4.3a` crescendo: `gh api repos/adaojunior0909-85/sab-pedidos/releases`.
   - Se a rodada 47722123040 terminou sem rodar, redisparar `so=d37_gleam,d37_t5` (já autorizado no "Pode t5").
3. Conferir `rastro_drive` (Release `bruto-inmet`, `manifesto_inmet.jsonl`) e `rastro_pacotes` (`PACOTES_<data>.md`). Se falharem, a issue #25 avisa.
4. Conferir a 1ª linha de `rotinas/resultados/previsao_v2/COLETA.md` (a coleta do PR #33 roda às 19h51).
5. **Não acompanhar por conversa.** Esperar o aviso único do D37 na issue #25. Depois:
   - ler `pesquisa/resultados_d37/` (A0, P1, P2, P2A, M1, U, T4, T5, S, B5, D1);
   - estender o `resumo()` (CÉLULAS) e refazer `registro/RESUMO_SAB_V2.md`;
   - apresentar a ele o resultado final, sempre com valor e diferença.
6. Antes de 30/12: rodar `rastro_pacotes` de novo.

## 7. Erros desta noite (não repetir)

- Uma resposta saiu em **inglês**; ele fala só português.
- Afirmei sem conferir que a zona das raízes do GLEAM "não é 0–100 cm". Ele pediu "confira bem certo" e a documentação mostrou o contrário. **Ler a documentação da fonte antes de afirmar.**
- Pus o `d23b_refazer` como "repetido" sem ser. **Analisar antes de propor cancelar** (ele: "Cancelar sem analisar não é certo").
- A linha da auditoria foi escrita **antes** do resultado: o cancelamento constou como feito e foi recusado. Corrigido. **Registrar só depois do resultado.**
- `min` 300/330 em tarefas novas: a fila recusa acima de ~220 (min × 1,5 ≤ ~335). Ver o `pode()` em `fila.py`.
- Horários: o relógio de Brasília é UTC−3. Conferir com `date -u` antes de escrever a hora.
