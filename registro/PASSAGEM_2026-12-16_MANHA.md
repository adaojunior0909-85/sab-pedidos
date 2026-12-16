# Passagem de 16/12/2026, MADRUGADA e MANHÃ (de ~00h05 a ~08h55 de Brasília): LEIA ESTE ARQUIVO, depois `PASSAGEM_2026-12-15_TARDE.md` (só o que continua valendo)
Só texto. Desta conversa, rodou na fila só a medida do relevo (`d39_relevo`, só leitura; item 4). Nada foi gravado no Earth Engine. **A emenda 3 do D39 e a emenda dos limites do §3 do D39 continuam rascunho; nenhuma foi gravada no protocolo.** Antes de citar o estado de qualquer tarefa, rode `python3 .claude/hooks/estado_sab.py` e confira o `fila_estado` e o LOG (regra 12 do CLAUDE.md). Horas em Brasília (UTC−3), com a hora UTC entre parênteses onde ajuda.

Autorização desta passagem (responsável, 16/12/2026, ~08h52 de Brasília (11:52:43 UTC)): "Pode gravar a passagem desta conversa no validacoes-2 (só texto), com conferência no GitHub." O "pode" cobre só este arquivo: as linhas do diário que faltam (item 6) não entram neste commit.

## 1. Estado em 16/12/2026, ~08h53 de Brasília (`estado_sab.py`, 11:53 UTC)
- `validacoes-2` em `be28971c` antes do commit desta passagem.
- **Fila:** rodando `d39_relevo` (início 16/12 08h41, 1ª tentativa; rodada `49788190085`, `in_progress` às 11:55 UTC). Nada falhou. Pendentes desde 04/12, sem tentativa: `d23b_refazer`, `k16`, `resolucao_modis`. Último `ok`: `rastro_pacotes` (16/12 08h13).
- Outra conversa (a tarefa da auditoria) trabalha ao mesmo tempo no `validacoes-2`: pôs `dc42f5d8` (script do teste de 496 bandas e o seu teste) e `be28971c` (tarefa `d39_teste_bandas_496` na fila). Regra 8: `git fetch` e conferir HEAD = origin antes de cada commit.

## 2. Commits desta conversa em 16/12, na ordem (hora UTC do git)
- 03h08: `7843a353` nota no D41 (item C, C-1).
- 03h20: `be00a91b` registro do "pode" permanente de ~00h11 (texto inteiro na nota de 16/12 do CLAUDE.md e no diário, nº 134).
- 03h44: `401ca403` opções dos 29 pontos do teste sintético (emenda 3: seção antes do §10; limites: (q) a (z) no fim do §8).
- 03h44 a 03h48: 28 escolhas pelo "pode" permanente, um commit cada, de `80bedb14` (DS-1, P10) a `3acd6af9` (IT-1, P19). Lista: `git log --oneline 401ca403..3acd6af9`.
- 07h15 a 07h28: `94732a68` AW-1 em (P14), fórmula do ADW, com os PDFs de Xavier et al. 2016 e 2022 trazidos pelo responsável; `e0c65d11` conferência do ADW e opções (Q11) a (Q15); `6dc12a1c` GE-1, `1aa2c5c8` CH-1/MN-1/EV-1/ZD-1, `3fb31118` MP-1/DN-1, `3e5e7ecd` CD-1/ME-1, `f7ae29d9` PQ-1 (pelo "pode" permanente).
- 08h12 a 08h53: `d1941312` imagem mensal e dias provisórios (decisão de ~05h06); `f2d33ca1` item (3), `926c8bdf` item (6), `ac63dbf0` item (4) e `a8f4e9d5` item (5), passo 1, da auditoria profunda (opção (a) em cada um, "pode" de ~05h35).
- 10h11 a 10h58, depois da revisão completa pedida às ~04h32 ("Antes de qualquer reparação…"): `c10300b3` diário em dia; `5a921a2a` LR-A no lugar da LR-1 em (P8); `1b3b8885` nota da DS-1 em (P10); `273d9f29` RE-1 completada em (Q9) (27 siglas → 5 regiões do IBGE); `43159bcb` bandas `<nome curto>_AAAAMMDD`; `1b179563` regra de juntar o mês; `0baab88c` correções de citação C1, C2 e notas N1 a N4; `98c79205` nota no `PADRAO_NOMES_SAB_V2.md`.
- 11h02 a 11h25: `ac0beae9` reabre o (P16); `d6c160d3` e `1cbc19c1` nota de correção do motivo do 0,05° ("primeiro será gravado tudo em 0.1", ~08h05); `e2f1699d` NG-1 e MD-1 escolhidas pelo responsável (~08h11; a MD-1 tira 130 de 2.468 estação-meses, 5,3%); `c6388d99` temperatura mínima do ar pelo IDW com altitude na referência da IN-2 (Xavier 2022, §3.3.3 e §3.4.1 e Tabela 5; "IDW, pelo artigo de 2022" e "Pode gravar o IDW", ~08h22 e ~08h24).
- 11h35 e 11h39: `a732cc75` código só de leitura `pesquisa/sab_v2/d39_relevo.py` ("Pode escrever o código", ~08h25); `c65a5c6b` tarefa `d39_relevo` na `fila.py` ("Pode pôr na fila", ~08h38). Os dois revisados pelo decisor-sab sem ❌ (a 1ª revisão do código teve 2 ❌, corrigidos).

## 3. O que se aprendeu na revisão (pedido "Como você me sugere algo que não conferiu?")
- Recomendação só com a fonte aberta; sem fonte, sem recomendação (❓).
- Temperatura mínima do ar: o artigo de 2022 (§3.3.3) diz "To avoid using different interpolation methods for Tmax and Tmin, we selected IDWElAdj", embora a Tabela 5 favoreça o ADW com altitude (posto médio 1,429 × 1,571). O site do autor diz que o relatório da v_3.2.4 está "under construction" e manda ao artigo de 2022. Não há frase do autor sobre o método da v_3.2.4.
- O GMTED antigo do catálogo (`USGS/GMTED2010`) está obsoleto; o que vale é `USGS/GMTED2010_FULL`, banda `mea`.

## 4. Medida do relevo (pendências 6 e 7 da auditoria)
- Disparada às ~08h40 ("Pode disparar"), rodada `49788190085`. Mede o relevo do pixel de 0,1° (GMTED `mea` e `be75`, SRTM 90 m e 30 m) e o da estação (cadastro do INMET × SRTM 30 m no ponto e em 500 m). Só leitura; tempo estimado ~1h30.
- Resultado: `pesquisa/resultados_d39/RELEVO.md`, `RELEVO_pixel.json` e `RELEVO_estacoes.csv`; LOG `rotinas/conferencia/logs/d39_relevo.txt`.
- Não escolhe nada: as classes de altitude e o corte de 50 m são só descritivos; o corte de 100 m é o do D39 l.58. Depois do resultado, as opções das pendências 6 e 7 se escrevem com os números, e a recomendação só com a fonte conferida.
- ⚠ da revisão: `cache_d39_relevo/` não está no `.gitignore`; `min 90` é estimativa; o SRTM 30 m no Brasil inteiro pode estourar o tempo.

## 5. O que falta até a gravação do SAB_V2 (ordem da passagem anterior, §5; cada passo com "pode" próprio)
1. ~~Item C (nota no D41)~~: feito em `7843a353` (16/12 ~00h08; item 2 acima).
2. **Teste sintético** dos limites e da emenda 3: as opções e as escolhas dos 29 pontos estão feitas (item 2 acima); o código do teste ainda não existe.
3. **Gravar a emenda 3 do D39** no protocolo, com as sementes do bootstrap escritas pelo responsável (SE-1).
4. **Gravar a emenda dos limites do §3 do D39**, com a semente da rede guardada e o desvio da ordem do D39 l.229-232 declarado (OR-2).
5. **Código** do D39 (revisão do decisor-sab item por item, regra 9).
6. **Etapa 2 da R1** (aprovar os resultados pelas regras já fixadas).
7. **"pode gravar"** do SAB_V2 (regra 3).
Antes do teste sintético: o resultado do relevo (item 4) e as escolhas das pendências 6 e 7.
Fora da ordem, do responsável (sem mudança desde a passagem anterior): `cookies.txt` das torres LBA no Drive; 5 rodadas presas desde 04 a 06/12; ECMWF de 14/12.

## 6. Linhas do diário que faltam (pedem "pode" próprio)
- Parte 1: `c6388d9`, `a732cc7`, `c65a5c6` e o commit desta passagem.
- Parte 2: os "pode" de ~08h25 ("Pode escrever o código"), ~08h38 ("Pode pôr na fila"), ~08h40 ("Pode disparar") e ~08h52 (esta passagem). A última linha da Parte 2 é a nº 153.
- Os commits `dc42f5d8` e `be28971c` são da outra conversa; as linhas deles cabem a ela.

## 7. Prazos (sem mudança)
- 21/12: resposta do CEMADEN ao pedido 01217.009278/2026-17.
- ~23 a 26/12: resultado do D8.
- 31/12/2026: trava do SAB_V1.
- 01/01/2027: o SAB fica sem dias novos até o "pode gravar" do V2 (decisão de 15/12).
- 10 e 11/01/2027: vencem artefatos da fila.

## 8. Erros a evitar (desta conversa)
- Nunca recomendar o que não foi conferido na fonte, na hora (pedido do responsável na madrugada de 16/12, antes das ~05h55).
- Uma escolha feita pelo "pode" permanente depois de dizer ao responsável que voltaria a ele é falha de processo: perguntar antes (caso do P16).
- Num pedido que contradiz commit já feito, apontar o conflito e não escrever (caso da NG-4, ~08h03).
- No Earth Engine, com imagem de uma banda, `reduceRegions` dá à saída o nome do redutor: usar `setOutputs([...])`.
- O clone é raso: `git fetch --deepen=150` antes de contar commits antigos.
- Toque numa opção do cartão é a escolha, não o "pode" de escrever.
