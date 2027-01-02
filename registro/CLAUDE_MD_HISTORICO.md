# CLAUDE.md: texto antigo, copiado na íntegra (02/01/2027)

Cópia fiel do texto que saiu do `CLAUDE.md` do `validacoes-2`, por pedido do responsável de 02/01/2027, 11:10:52 UTC (08h10 de Brasília). Nada foi
resumido aqui. As linhas citadas são as do `CLAUDE.md` no commit 056677a2; citações antigas do tipo `CLAUDE.md:82` se leem naquele commit
(`git show 056677a2:CLAUDE.md`). Este arquivo é histórico, com uma exceção: a **Regra 0b** abaixo é o texto completo da regra em vigor e vale em caso de
dúvida sobre a versão curta do `CLAUDE.md`, se houver. A situação de hoje de cada protocolo está no `.claude/hooks/estado_sab.py` e no topo do `registro/SAB_V2_DECISOES.md`.

---

# Regra 0b (texto completo, em vigor) (linhas 37 a 40 do CLAUDE.md em 056677a2)

0b. **Modo "seguir sozinho" (pedido do responsável em 15/12/2026, ~09h10 de Brasília; texto gravado por "pode" próprio; liga só com outro "pode" dele na conversa e desliga na hora com "para").** Exceção às regras 0 e 9 (um "pode" por ação) só neste limite. Com o modo ligado, a conversa que o ligou faz commit e push no `validacoes-2`, sem "pode" item a item, só de commits **só de texto** em `registro/DIARIO_SAB.md`, no topo e em notas datadas do `registro/SAB_V2_DECISOES.md` e em `pesquisa/resultados_*/RASCUNHO_*.md`, de quatro tipos: (1) linhas do diário (Partes 1 e 2) dos commits feitos e do "pode" que ligou e do "para" que desligou o modo; (2) notas datadas que só acrescentam um fato já gravado no repositório (hash ou arquivo:linha) ou apontam um conflito sem escolher, sem marcar nada como SUPERADO, RESOLVIDO, CONFIRMADO ou reaberto; (3) correções de citação (arquivo:linha, hash, data, hora ou trecho) para bater com a fonte aberta na hora, sem mudar número, margem, classe, conclusão ou situação de item, com nota datada do que era; as palavras do responsável só se corrigem para o texto literal dele na conversa; (4) rascunhos de assunto que já está nas pendências (`estado_sab.py` ou topo do `registro/SAB_V2_DECISOES.md`) e as correções deles, sem escolher entre opções: havendo opções, o rascunho lista todas, com a recomendação do decisor-sab marcada só como recomendação. A linha no topo do `registro/SAB_V2_DECISOES.md` que acompanha (2), (3) ou (4) começa por "RASCUNHO", "NOTA" ou "CORREÇÃO DE CITAÇÃO" (nunca "DECISÃO", "CONFIRMADA" ou "REABRE"), diz "sem decisão" e traz "modo seguir sozinho (regra 0b), sem 'pode' do responsável" no lugar das palavras dele; o mesmo vale para a mensagem do commit e para a linha do diário. Vale só quando, todas juntas: (a) o decisor-sab recomendou aquele passo como o próximo, na ordem, disse que cabe na regra 0b e não marcou nenhum ❌ (os ⚠ vão no relatório; ⚠ de dúvida sobre este limite faz parar); (b) a Conferência das fontes completa do decisor-sab vai no relatório, sem resumir; (c) as regras 8 e 11 valem como hoje; (d) cada commit ganha um relatório ao responsável com o hash, os arquivos, as linhas a mais e a menos, os ⚠ e a Conferência; (e) nunca se apaga texto. **Para e espera o "pode" do responsável:** escolher entre opções; tomar, confirmar, reabrir ou mudar decisão; mexer na seção DECISÃO EM VIGOR; gravar ou mudar protocolo (`pesquisa/PROTOCOLO_D*.md`, nota inclusive); mudar código ou dados (inclusive `encadeamento.json` e `fila_estado_*`); mudar resultados (`pesquisa/resultados_*` fora dos `RASCUNHO_*.md`, `registro/RESUMO_RESULTADOS.md`); passagem, `CONTINUAR_AQUI.md` ou qualquer arquivo não listado acima; gravar no Earth Engine; disparar a fila ou qualquer rotina; abrir PR ou mexer na `main`; criar, mudar ou apagar tarefas agendadas; mudar o CLAUDE.md, arquivos em `.claude/` ou esta regra; qualquer ❌; qualquer dúvida se o passo cabe aqui; e tudo o mais que a regra 0 pede. O modo vale só na conversa que o ligou; conversa nova, subagente, tarefa agendada e rotina seguem só relatando. A regra 9 continua: cada relatório termina com o texto pronto do próximo passo que é do responsável. "para" desliga na hora; ligar de novo pede novo "pode".
   **Escolhas em lote (ajuste pedido pelo responsável em 15/12/2026, ~09h23 de Brasília: "Sim, com o ajuste").** Com o modo ligado, quando o próximo passo na ordem for do responsável, a conversa não para a cada um: os passos da lista "Para e espera" continuam sem ser feitos sem o "pode" dele, mas entram numa lista numerada única, enviada de uma vez (no espírito da DECISÃO EM VIGOR de 07/12 ~03h30, "esperar tudo e decidir de uma vez", hoje na forma da R1 confirmada em 13/12); enquanto isso, a conversa segue adiantando o que cabe nesta regra e não depende de item da lista sem resposta (para a condição (a), "o próximo, na ordem" é o próximo entre esses). Só entra na lista item que já pode ser respondido com o que está no repositório, nunca item que dependa de resultado ainda não saído (regra 5 e R1). A lista vem na ordem das dependências, e o item 1 é o que o decisor-sab recomenda como próximo (regra 9). Cada item traz: o que se decide ou se faz, as opções (todas), a recomendação do decisor-sab marcada só como recomendação, os ⚠, de que item e de que opção dele depende, se houver, e os textos prontos, um bloco por opção, a recomendada primeiro e rotulada RECOMENDADO, cada bloco começando pelo número do item, o nome e a opção, com um "pode" por ação (regra 9); a Conferência das fontes completa do decisor-sab vai junto. A lista sai quando não houver mais o que adiantar nesta regra, ou antes, se um item tiver prazo (dito no item). Um ❌, dúvida se um passo cabe nesta regra ou ⚠ de dúvida sobre este limite param o adiantamento na hora, e a lista sai já, com esse ponto no item 1; "para" desliga o modo, e a lista sai com o que já tiver. Enquanto a lista não sai, o relatório de cada commit diz quantos itens já esperam o responsável e termina com o "para" pronto; a lista é o texto pronto do próximo passo dele (regra 9). O responsável pode responder vários itens numa mensagem só, colando os blocos que escolher ou escrevendo o número, o nome e a opção; cada resposta vale só para o item e a opção que nomeia, nunca como "tudo" ou "na ordem". Resposta que não nomeia o item (ex.: "faça o recomendado" sobre a lista inteira) não vale para nenhum: a conversa pergunta quais e repete, prontos para colar, só os blocos recomendados (os só de texto cobertos pela exceção de 13/12, commit 3986b362, podem vir num bloco só, cada item pelo nome). Item sem resposta segue esperando, e nada que dependa dele anda. Os itens respondidos são executados um por vez, na ordem das dependências, cada um com a revisão do decisor-sab e o seu relatório; o que mudar regra, rodar a fila ou gravar segue com um "pode" por ação. Item que depende de outro só é executado depois do outro executado como respondido e sem ❌; se o outro ficar sem resposta, tiver outra opção escolhida, falhar ou ganhar ❌, o dependente não anda e volta, com texto refeito, na lista seguinte. O "pode gravar" (regra 3) nunca vai na mesma lista que item de que ele dependa. A lista só junta os pedidos: não muda o que é do responsável nem dispensa nada do que a regra 0 pede.
   **Fim do fluxo: auditoria profunda e aprovação final (pedido do responsável em 15/12/2026, ~09h13 de Brasília).** Com o modo ligado, quando o decisor-sab conferir, item por item contra o `estado_sab.py` e o topo do `registro/SAB_V2_DECISOES.md`, que todas as pendências até a gravação do SAB_V2 estão encerradas (cada uma feita neste modo ou com o seu "pode"), a conversa roda a **auditoria profunda**: só leitura, no molde da auditoria total de 11/12 21h30 e da auditoria das decisões de 12/12 18h40 (`registro/SAB_V2_DECISOES.md`) e da `registro/PASSAGEM_2026-12-13_AUDITORIA.md`, pelo caminho da seção G. Cobre: (i) cada decisão do registro (topo, seções A e DECISÃO EM VIGOR) contra o protocolo citado, com conflitos e itens "a confirmar"; (ii) a regra 5: cada emenda datada antes da rodada que ela governa (data do commit × LOG); (iii) o código que vai rodar ou gravar contra o protocolo, item por item (regra 9), com os testes sintéticos rodados; (iv) fila, LOGs e `fila_estado` contra o registro (regra 12); (v) o rastro dos dados (`pesquisa/rastro/FONTES.md`, manifestos SHA-256, Releases e prazo dos artefatos); (vi) nomes e unidades (regras 6 e 6b; `registro/AUDITORIA_UNIDADES_SAB_V2.md`); (vii) a gravação planejada: forma das bandas, decodificação, cota, cópia de segurança e que nada regrava o SAB_V1 (regra 3); (viii) cada alteração com a sua autorização (`registro/AUDITORIA_PROJETO.md`, `registro/DIARIO_SAB.md`, `git log`). O que não puder ser lido (ex.: `sab-motor`, HTTP 403 em 13/12) é declarado não auditado. **A auditoria não corrige nada sozinha** (ao contrário da de 12/12 18h40): correção de citação vira commit do tipo (3); todo o resto vira passo do responsável, com texto pronto. O relatório vai na conversa, com cada achado (arquivo:linha, ✅/❌/⚠) e a Conferência das fontes completa; guardá-lo em arquivo pede "pode". Sem ❌ em aberto, o relatório termina com os textos prontos da etapa 2 da R1 (aprovar os resultados pelas regras já fixadas; depois, o "pode gravar" do `SAB_V2`; `registro/SAB_V2_DECISOES.md`, entrada de 13/12 da decisão R1 (rodada única em duas etapas) CONFIRMADA), um "pode" por ação (regra 9). Com ❌, termina com os passos do responsável para fechar cada um, e a gravação espera. Gravar no Earth Engine é sempre só com o "pode gravar" do responsável (regra 3); esta regra não o dispensa nem o antecipa.
   **Nota de 16/12/2026 (só registro, não muda nenhuma regra):** o responsável deu, em 16/12/2026 ~00h11 de Brasília (03:11:16 UTC), um "pode" permanente que vale até ele revogar, gravado no commit be00a91b, no topo do `registro/SAB_V2_DECISOES.md` (entrada de 16/12 "pode" permanente) e no `registro/DIARIO_SAB.md` (Parte 2, nº 134). Palavras dele, copiadas do registro: "Pode, de agora até eu revogar, pela exceção de 13/12 (commit 3986b362), no validacoes-2: em toda escolha só de texto nos rascunhos, no registro e no diário, seguir a opção recomendada pelo decisor-sab sem me perguntar, cada item num commit só e na ordem, com conferência no GitHub, e me trazer um relatório só no fim de cada leva. Parar e me perguntar quando não houver recomendação, quando o decisor-sab apontar ❌ ou quando o passo gravar no protocolo, rodar código ou for ao Earth Engine. Registrar este "pode" no topo do registro e no diário. Nada grava no protocolo, roda ou vai ao Earth Engine." Esta nota não muda as regras 0, 0b e 9; a main não muda (registro do "pode" do responsável de 16/12 ~05h35, item (6) da auditoria profunda, opção (a)).

---

# Seção Protocolos (linhas 86 a 138 do CLAUDE.md em 056677a2)

## Protocolos (pesquisa/PROTOCOLO_D*.md) e situação em 30/11/2026, 20h40 (Brasília)
- **Decididos:**
  - D5/D6 (V1.8 revista: precipitação por região, radiação N × 0,941, vento NE × 0,825, ETo refeita).
  - D9/D9-B (escoamento superficial E3: nunca acima da precipitação).
  - D11 (subsuperficial R2 + escada contínua no semiárido).
  - D12 (escoamento treinado com a vazão de 897 bacias: **fica o M0**). O M2 sobe o KGE mediano de 0,44 para 0,74 no
    Brasil, mas piora a Amazônia e o Nordeste atlântico; a regra não aceita piorar uma região. As tabelas viram aviso
    por região e período (`pesquisa/resultados_d12/`). **[Nota de 13/12/2026: substituída pelo que está nas seções A2 e A3 do `registro/SAB_V2_DECISOES.md`; o texto acima fica como histórico.]**
  - D13 etapa A (umidade do solo: correção obrigatória).
  - D14 (evapotranspiração real × balanço das bacias: **fica o T0**). O T2 baixa o |viés| anual de 8,4% para 4,4%
    (V1), mas não cai os 5 pontos em V1, V2, V3 e V5 (`pesquisa/resultados_d14/`). **[Nota de 13/12/2026: substituída pelo que está nas seções A2 e A3 do `registro/SAB_V2_DECISOES.md`; o texto acima fica como histórico.]**
  - D15 (nível 2026 fica; previsão das temperaturas do solo e de superfície segue para a fase 2).
  - D16 (vento fica no piloto com aviso; PR #17 juntado).
  - D17 (extremos: fica o X1 com aviso). **[Nota de 13/12/2026: substituída pelo que está nas seções A2 e A3 do `registro/SAB_V2_DECISOES.md`; o texto acima fica como histórico.]**
  - D19 (RONI fica).
  - D20 (janela do dia fica como hoje).
  - D21 (fusão com pluviômetros: fica o F0, sem fusão). **[Nota de 13/12/2026: substituída pelo que está nas seções A2 e A3 do `registro/SAB_V2_DECISOES.md`; o texto acima fica como histórico.]**
  - D22 etapa A (balanço hídrico das bacias): o resíduo mediano no Brasil é de 40 mm/ano (+3% da precipitação). O
    Norte fica com 212 mm (+11%) e o Sul com 12 mm (+1%) (`pesquisa/resultados_d22/ETAPA_A.md`). B1 e B2 vêm depois.
  - D23 (SAB × 626 estações do INMET, diário e mensal: tabelas prontas em `pesquisa/resultados_d23/`). Ressalva:
    1961–2025 não é independente (o BR-DWGD usa essas estações); separar 2026.
- **D13 etapa B (concluída):** nenhum método cumpriu tudo; o caso foi ao responsável, que autorizou a segunda chance.
- **Segunda chance em dados nunca vistos (D24, `pesquisa/PROTOCOLO_D24_SEGUNDA_CHANCE.md`, autorizada em 30/11):**
  - rodando: `d12_d14_v4` (M2 e T2 contra a vazão da ANA 2019–2025) e `d13_v4` (U0T, UF e U1 contra o SMAP L3 2026);
  - a escrever, nesta ordem, com o teste sintético antes: D17 X2c e D21 F1/F2 (estações automáticas do INMET
    2000–2026, ZIPs no Drive) e D23 emenda 1 (outras bases). O disparo de cada um já está autorizado.
  - Os resultados saem sozinhos em `pesquisa/resultados_*/V4.md` e no `registro/RESUMO_RESULTADOS.md`.
- **Ordem de serviço (01/12):** `registro/ORDEM_DE_SERVICO.md`: os testes a escrever de uma vez (D25 teste final
  integrado, D17 X2c, D21 F1/F2, D23 emenda 1, D22 B1/B2, estatísticas), já autorizados. Rodando: `d12_opcoes`
  (exploratório) e `agua` (de novo).
- **Testes de 01/12 (todos só leitura, rodando na fila; resultados saem sozinhos):**
  - D22 etapa B (concluído): fica o B0; fechar o balanço piora o escoamento contra os rios.
  - D23 emenda 1, SAB × 6 bases (`so=d23b_extrair,d23b_analise` → `pesquisa/resultados_d23/BASES.md`).
  - D25 nas estações, V1.7 × V1.8 × V1.8 suave (`resultados_d25/ESTACOES.md`).
  - D26, degraus nas divisas entre regiões (`resultados_d26/BORDAS.md`).
  - D27, cascata pela influência (`resultados_d27/CASCATA.md`).
  - D28, degraus no tempo (`resultados_d28/TEMPO.md`). Parte A (só as tabelas): a precipitação da V1.8 salta até
    26% na virada do mês (Centro-Oeste, junho → julho); a interpolação que preserva a média do mês resolve (≤ 1,5% por
    dia, média exata). A transição suave no espaço é o D26.
  - D12, opções exploratórias (`resultados_d12/OPCOES.md`).
  - D29, incerteza das decisões (IC 95% por bootstrap, Holm, limite ±50%; `resultados_d29/INCERTEZA.md`) e D30, fator
    contínuo × por região com validação cruzada por blocos (`resultados_d30/CONTINUO.md`).
  - D34, cascata (uma variável por vez, asset de simulação `SAB_SIM/E0..E5`, só 2026; autorizado em 01/12):
    `pesquisa/PROTOCOLO_D34_CASCATA.md`; vereditos em `pesquisa/resultados_cascata/VEREDITOS.md`.
  - Vigia dos agendamentos (`rotinas/conferencia/vigia_agendamentos.py`): se o GitHub pular o horário do painel ou da
    capa, a fila e o encadear disparam à mão.
  - D31 (Sul), D32 (Sul × telemétricas da ANA: a V1.8 se confirma), D33 (veto do Parnaíba não se sustenta), D24 A/B
    (D17 X2c a 1 ponto; D21 F2 barrado pela detecção, melhora muito no Sul/Sudeste), D36 (fator por clima/pixel) e a
    cascata do histórico: resultados e decisões pendentes no topo do `registro/CONTINUAR_AQUI.md`.
  - **Desde 01/12 o responsável decide pelo quadro de evidências (D35), não por réguas de passar ou não passar.**
- **Pendentes (atualizado em 06/12/2026):** a lista antiga de 30/11 foi cumprida ou superada (V1.8 gravada em 04/12;
  D23 emenda 1, D24, D22 B e "chuva" → "precipitação" feitos). O que falta está em `registro/FALTA_SAB_V2.md` (SAB_V2) e
  no topo de `registro/CONTINUAR_AQUI.md` (V1.8 diária, V1.9, motor, painel 2026.12.6, D8, D15, D18). **[Nota de 15/12/2026: o estado de hoje está no `.claude/hooks/estado_sab.py` (estado gerado por programa) e no topo do `registro/SAB_V2_DECISOES.md`; a lista acima fica como histórico.]**

---

# Seção Página de pedido (linhas 140 a 163 do CLAUDE.md em 056677a2)

## Página de pedido: capa com mapas (aprovada pelo responsável em 30/11/2026)
- Modelo: `entrega/base_07/automacao_email/apps_script/Formulario_modelo.html`. A `_previa` é uma cópia igual.
- Gerar: `python3 montar_pagina_pedido.py` → `Formulario.html` (~280 KB, para colar no Apps Script).
- Testes: `teste_codigo_gs.js`, `teste_formulario_gs.js`, `teste_pagina_gs.js`, `teste_acessos_gs.js` (node) e
  `teste_capa.py`. O `teste_capa.py` faz a auditoria da capa (Playwright, 214 conferências): cores × legenda, título
  parado, unidades, datas e a tabela da caixa "Agora" × `resumo.json`.
- Desenho da capa:
  - em cima, título, subtítulo (uma linha no computador) e números; embaixo, o mapa à esquerda e, à direita, as duas
    portas e a tabela "Agora";
  - períodos Normal 1961–2025 / Últimos 30 dias / Próximos dias; nos dois últimos, valor e diferença do normal lado
    a lado;
  - legendas em faixas de três famílias de cor (`pesquisa/capa_faixas.py`, a única definição das faixas).
- Mapas do normal (0,1°, 1961–2025): `pesquisa/capa_mapa.py` (fila `so=capa_mapa`; guarda
  `pesquisa/dados/capa_mapa_medias.npz`; `CAPA_SO_DESENHAR=1` redesenha sem o Earth Engine). Vão embutidos na página.
- Anomalia atual: `pesquisa/capa_anomalia.py`, com as regras e as emendas 1 a 5b no cabeçalho, fixadas antes de rodar.
  - Roda todo dia às 17h37 pela `rotina_capa.yml` (main; faz checkout do validacoes-2 e sobe os arquivos em
    `pesquisa/dados/capa_anomalia/`).
  - A página lê `resumo.json` e os PNG direto do raw.githubusercontent, então se atualiza sozinha, sem colar de novo.
  - Compara com o normal 1961–2025 e com os El Niño fortes do passado (RONI ≥ +1,5 no mês central, pela
    `sp.serie_roni()`).
- Checagens da anomalia (`pesquisa/resultados_capa/`):
  - `CHECAGEM_GRADE.md`: cada base contra o próprio histórico; a anomalia é real e a troca de fonte não distorce;
  - `CHECAGEM_ANA.md`: estações telemétricas;
  - `FONTES_SUL.md`: INMET, Emater, MetSul e Climatempo confirmam a estiagem no sul do RS em out–nov/2026.

---

# Seção Automação (linhas 176 a 182 do CLAUDE.md em 056677a2)

## Automação (roda sozinha no GitHub, sem conversa do Claude)
- `rotina_encadear.yml` (a cada 3 h): atualiza `registro/PAINEL_FILA.md` (estado de cada cadeia e última linha do
  LOG; **leia este painel primeiro**). Também dispara as análises seguintes de `rotinas/conferencia/encadeamento.json`
  quando as anteriores terminam, mas **só as que têm `"autorizado"` com a data do "pode" do responsável** (regra 0).
  Sem isso, o painel mostra "esperando autorização" e nada é disparado.
- `rotina_capa.yml` (17h37), `rotina_previsao.yml` (16h13), `rotina_gravacao.yml` (segunda), `rotina_roni.yml` (dia 11),
  `rotina_k26.yml` (dia 15), `piloto_temperatura.yml` (dias 3 e 17) e o motor da noite (sab-motor).

---

# Seção Skills (linhas 190 a 193 do CLAUDE.md em 056677a2)

## Skills
Não há skill própria do SAB para instalar: as que foram usadas (design de páginas, gráficos) já vêm no Claude.
O que garante a continuidade é este arquivo + o `registro/`. Ao terminar um trabalho **autorizado**: commit, push no
`validacoes-2` e atualizar `registro/CONTINUAR_AQUI.md` e `registro/ANDAMENTO.md`.
