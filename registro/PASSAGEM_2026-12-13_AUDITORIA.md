# Passagem de 13/12/2026 (auditoria final da manhã): LEIA ESTE ARQUIVO E DEPOIS `PASSAGEM_2026-12-13_MANHA.md`
Só texto. Nada rodou, nada foi baixado, nada foi gravado no Earth Engine. Estado do `validacoes-2` em `07855d26` (13/12, 07h06 UTC = 04h06 de Brasília), árvore limpa. Escrita para outra conta continuar.

## 1. Regras de trabalho do responsável (13/12)
- Português; lê no celular; respostas curtas. Limite semanal em **98%** às ~04h (ele avisa em 99%): economizar.
- Uma ação por mensagem; cada "pode" cita arquivo e ação e termina com "só isso; não vale para outros itens". Decisão = uma pergunta com o que muda e o que bloqueia; **RECOMENDADO** só na primeira opção, com o motivo; um bloco por opção; nunca valor de exemplo no texto pronto.
- **Exceção decidida em 13/12 (`3986b362`):** decisões só de texto, que não mudam regra, margem ou classe, não rodam a fila, não gravam no Earth Engine e já estão cobertas por decisão em vigor, podem ir num único "pode", com cada item listado pelo nome. O decisor-sab apontou que isso **conflita com a regra 9 do `CLAUDE.md`** (linha 51), que não foi alterado: ver §4, passo 5.

## 2. Commits de 13/12 (todos só texto, todos conferidos no GitHub; 40 commits entre 04h18 e 07h06 UTC)
- 04h18–04h55 UTC: itens superados, três pendências, quadro das 20 variáveis, conflito do Sul, pendente dos "pode" amplos, R1 confirmada (`8f9d9536`…`bfa8d32c`).
- 05h27–05h38 UTC: confirmadas uma a uma B10, 1a, 1b, 1c, 2a, 2b, 2c, 2d, 3a, 3b, 3c, 3d, 4a, 4b, 4c, 4d (`17d6d927`…`873846a5`).
- `3f85ad40`: conferência semanal da gravação já corrigida pelo PR #51 (commit `896c7168` só na main; mesmos 3 arquivos no validacoes-2 por `0669d492`).
- `57c9840a`, `4effe144`, `58187765`: passagem da manhã e seções 8 e 9.
- D39 (texto): `306b5206` (o que falta para rodar), `c076a19e`, `f4e11a9a`, `51623185`, `311fc212`, `eeea095d` (especificação do cruzamento de estações, incl. §2c com o BR-DWGD).
- Registro: `e146bd09` (onde a grade própria piorar, fica o BR-DWGD com aviso), `b6d1dc73` (opções A e B, pendente) e `4e9a5583` (só os tratamentos já previstos no D39; A e B fora do V2).
- `3986b362`: regra de juntar "pode" (§1). `434c7007`: seis escolhas (§3). `07855d26`: conflito do vento como PENDENTE e escolha 4 suspensa.

## 3. As seis escolhas de 13/12 (`434c7007`) e o resultado do decisor-sab
Responsável: "Escolho: 1A, 2A, 3A, 4A, 5A, 6A". Itens: (1) umidade do solo 0–100 cm como está, com aviso, até o D40; (2) temperatura do solo e da superfície sem correção, com aviso do viés; (3) sem margem em unidade física para as variáveis do ar em 2026; (4) vento pela escolha 1b, fora da emenda 5 §3.3; (5) extremos do Sul no P1 excluídos até a releitura de janeiro de 2027; (6) corte da evapotranspiração real na de referência só em 2026, T2 só em 1961–79 e 2020–25.
**Conferência do decisor-sab (13/12, só leitura):** 2, 5 e 6 ✅. **1 ❌** muda a regra do D13 (linha 53) e falta conferir as condições 1 e 3 da emenda 2 do D13. **3 ❌** deixa de fora as margens da emenda 1 do D38 (3 pontos no R95p, Rx1day e p99; 0,02 no ETS e no r das anomalias) e esbarra na margem de 0,2 °C da escolha 3d do D41. **4 ❌ conflito:** o vento está na lista "O que muda o histórico" da §3.3 (`D38:391`), na nota do B13 (`registro:298`) e no D39 emenda 2 item 1 (`D39:196-198`); a opção 4B mostrada ao responsável descrevia a §3.3 como "correção por região e mês, pelas redes", mas a §3.3 é a grade própria (erro meu; ele escolheu sobre a descrição errada). **Por isso a escolha 4 está SUSPENSA (`07855d26`) e o conflito é PENDENTE do responsável, sem recomendação.**

## 4. Correções de texto ainda NÃO feitas (achados do decisor; cada uma espera "pode"; podem ir juntas se ele listar cada item pelo nome)
1. Nota datada no `pesquisa/PROTOCOLO_D13_UMIDADE_SOLO.md` (sem apagar a linha 53) sobre a 0–100 cm; dizer na entrada das seis escolhas que o item 1 muda o texto do D13.
2. Item 3: acrescentar que as margens fixadas são as do D38 §1.2 **e** da emenda 1 do D38 (`D38:177-178` e `:404`), que o item vale só para a correção das variáveis do ar do D38 (emenda 4, item 7) e que a margem de 0,2 °C da 3d do D41 não muda.
3. Registro: devolver as palavras apagadas por `434c7007` ("PENDENTE do responsável" na linha 49 e "do responsável" na 53); marcar resolvida pela escolha 6 a evapotranspiração real cortada na ETo (linhas 109 e 236); marcar o vento nas linhas 39 e 97 conforme a decisão do vento; corrigir a nota da entrada das seis escolhas: o texto da pendência da evapotranspiração real está em `PROTOCOLO_D42_PREVISAO_PROPRIA.md:24` e `:37`, não na emenda 1 do D42.
4. Passagem da manhã, §9: horário certo é 03h28 a 03h44 de Brasília; acrescentar `51623185`, `311fc212` e `4e9a5583`, que resolvem as pendências (a) e (b) do §8; trocar "combinado com o responsável" por "proposto pelo responsável; conferência do decisor-sab feita em 13/12".
5. Regra 9 × juntar "pode": ou acrescentar a exceção ao `CLAUDE.md` do validacoes-2 (decisor recomenda), ou revogar `3986b362`.
6. Item 6: não fecha 1981–2018 ("não está decidido" na A2) nem diz como fica a previsão do D42 (balde corta a evapotranspiração real, `D42:24`).
7. §2c da especificação do cruzamento: a marca "está no BR-DWGD" (≤ 1 km ou `ID`) difere das escolhas 2B e 3A; marcar como proposta antes de qualquer emenda.

## 5. Pendências do responsável (sem recomendação gravada)
Vento (escolha 4 × §3.3 × D39); leitura do objetivo de 11/12 21h30; rota dos downloads (emenda 5 × regra 4); GHCNh; calibração de 2026 contra o BR-DWGD; D40/D41/D42; janela da precipitação (rascunho); detalhe de quantos pontos pioram no D39 §5. As outras decisões desta manhã estão confirmadas.

## 6. O que falta para o SAB_V2 ficar finalizado (esqueleto, **sem auditoria completa**; o levantamento de 06/12 em `registro/FALTA_SAB_V2.md` está em parte superado)
Rodada única em duas etapas (nenhum item da etapa 1 aprovado: D38 fase 2 incl. B7, D39 fase 1, B8, M7reg no V2); D39 (emenda 3 em rascunho, teste sintético, teste de resolução 0,1° × 0,05°, verdades independentes, downloads, armazenamento 120 GB × cota de 250 GiB com 115 GB usados); D40 (rascunho) para as 11 variáveis de solo, água e superfície; script que monta o V2, ensaio, conferência do V2, "pode gravar", entrega (pedidos, painel, selo, Zenodo). **Pedir ao decisor-sab o levantamento auditado numa conversa nova.**

## 7. Prazos e verificações
- 13/12 depois das 07h15 (Brasília): ver se `rotina_membros_v2.yml` (06h23) apareceu na main e se há arquivo novo na release `previsao-v2-2026-12` do `sab-previsoes` (hoje só 5 fotografias de 08 a 12/12; só leitura). Às 17h15: cópia V17G (16h51; se falhar, consertar antes de ~01h de 14/12).
- 21/12 resposta do CEMADEN; ~23–26/12 D8; **31/12/2026 trava do SAB_V1**; ~06/01/2027 F1–F3; antes de 10/01/2027 `rastro_pacotes` (pede "pode"); 11/01/2027 a conferência semanal falha se a defasagem do ERA5 passar de 10 dias; 01/2027 releitura de 2026 (Sul); 29/02/2028 quebra a capa.
- Ações do responsável: juntar o PR #53 (não apagar o ramo `cabecalho-rotina-gravacao`); sab-motor PR #4 está superado, não juntar; laço do PowerShell para apagar 45 ramos; apagar `cookies.txt` local; conferir 2.063 arquivos / 6,03 GB da pasta `nasa_power` do Drive.
- Fila pendente sem disparo: `d23b_refazer`, `k16`, `resolucao_modis`. Não apagar nem alterar o `sab-previsoes`.

## 8. TEXTO PARA COLAR EM OUTRA CONVERSA
```
Leia o CLAUDE.md do ramo validacoes-2 do repositório adaojunior0909-85/sab-pedidos e, depois, só estes dois arquivos: registro/PASSAGEM_2026-12-13_AUDITORIA.md e registro/PASSAGEM_2026-12-13_MANHA.md. Rode python3 .claude/hooks/estado_sab.py para o estado da fila. Regras: só leitura até eu dizer "pode"; um item por mensagem; "pode" sempre com arquivo, ação e "só isso; não vale para outros itens"; opção RECOMENDADA só na primeira, com o motivo; um bloco por opção; nenhum valor de exemplo. Meu limite de uso está quase no fim: respostas curtas. Primeiro passo: mostre só o estado (último commit do validacoes-2, fila, e se a rodada dos membros do D42 de 06h23 apareceu na main e se há arquivo novo na release previsao-v2-2026-12 do sab-previsoes). Depois, mostre a pergunta do vento (escolha 4 suspensa) para eu decidir.
```
