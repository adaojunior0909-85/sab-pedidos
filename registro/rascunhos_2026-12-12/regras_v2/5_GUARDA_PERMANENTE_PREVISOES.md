# Rascunho 5: guarda permanente das fotografias da previsão (escolha 4d)

Rascunho de 12/12/2026. Ele pediu em 12/12, às 05h54: "Execute de forma automática tudo que acha necessário". **Nada foi gravado no repositório.** Cada um dos dois commits abaixo precisa do "pode gravar" dele (regra 9). O repositório está ocupado pela conversa da V1.9 e pela auditoria do D38 (regra 8).

Referências: `sab-pedidos`, `origin/main` (fluxo) e `validacoes-2` `1097302` (script). Conferido só por leitura.

## 1. Como é hoje

- **Quem fotografa:** o fluxo `.github/workflows/rotina_previsao_v2.yml`, que está só na **main**.
  - Roda todo dia às 16h51 de Brasília e chama `rotinas/previsao/fotografia_v2.py` do `validacoes-2`.
- **O que guarda:**
  - os 16 dados de cada dia previsto, nos 15.002 pontos e bacias (ANA telemétrica, automáticas do INMET, pontos do SMAP e bacias do CAMELS-BR);
  - mais o último dia ERA5 (persistência);
  - são de 4,86 a 5,07 milhões de valores por emissão (`COLETA.md`).
- **Onde fica:**
  - o arquivo `grandes/previsao_v2/<emissão>.csv.gz` sobe como artefato `grandes-previsao-<run>`, com `retention-days: 90`;
  - `grandes/` está no `.gitignore` e nunca entra no repositório;
  - no repositório só fica uma linha por emissão em `rotinas/resultados/previsao_v2/COLETA.md`.
- **Consequência:** a primeira emissão, de 08/12/2026, some por volta de **08/03/2027**, e daí em diante some uma por dia.
  - O F1–F3 (≥ 30 emissões) ainda cabe nos 90 dias.
  - O aceite do 4c (≥ 90 emissões) e qualquer reconferência posterior não cabem.

## 2. Proposta: release mensal do GitHub, um arquivo por emissão

- **Onde fica:** release `previsao-v2-AAAA-MM` do próprio `sab-pedidos`, com um arquivo `AAAA-MM-DD.csv.gz` por emissão.
  - Por exemplo: `previsao-v2-2026-12/2026-12-12.csv.gz`.
  - O artefato de 90 dias continua igual.
  - A fila do `validacoes-2` junta esse artefato pelo `pesquisa/artefatos_grandes.py`, mas ele lê só a primeira página da lista de artefatos (`:49`, 100 por página). Como a fila sobe um artefato por rodada, os da previsão saem dessa página bem antes dos 90 dias. **Por isso, o F1–F3 deve ler das releases.** Paginar o `artefatos_grandes.py` é opcional e pede "pode" próprio.
- **Como:** um passo novo no fim do mesmo fluxo.
  - É o último passo do fluxo e roda mesmo se um passo anterior falhar, desde que haja fotografia. Assim, uma falha da release nunca impede a linha do `COLETA.md` de subir.
  - Cria a release do mês se ela não existir, sem marcá-la como a mais recente do repositório.
  - Sobe o arquivo do dia se ele ainda não estiver lá, com até 3 tentativas. Nunca sobrescreve um arquivo que já estava lá.
  - Antes de subir, confere se o `.csv.gz` está inteiro (`gzip -t`). Além disso, o `fotografia_v2.py` passa a gravar num arquivo temporário e só o renomeia quando a escrita termina. Assim, uma fotografia cortada no meio nunca vai para a release.
- **Recuperação, uma vez:**
  - Rodar o fluxo à mão com `recuperar = sim`.
  - Ele baixa os artefatos `grandes-previsao-*` que ainda não venceram e sobe cada fotografia na release do mês dela.
  - Não fotografa, não cria artefato novo e não muda o `COLETA.md`. Se não recuperar nenhum arquivo, o passo falha com aviso, em vez de terminar "ok" vazio.
- **Arquivos prontos (sem commit):**
  - `5a_rotina_previsao_v2_main.diff`: o fluxo, na main. Pela regra 2 e pela regra 10, entra por PR de um ramo novo a partir da main atual. Conferido: aplica limpo na main de hoje e o YAML abre sem erro.
  - `5b_fotografia_v2_validacoes2.diff`: no `validacoes-2`. Muda o comentário do topo e a frase do cabeçalho do `fotografia_v2.py`, a linha 3 do `COLETA.md` que já existe, e a gravação, que passa a ser feita em arquivo temporário renomeado no fim (`.tmp` e `os.replace`). Conferido: aplica limpo, e o teste sintético do arquivo passa.

## 3. Quanto custa

- **Tamanho:** cerca de **34 MB por emissão**, que dá cerca de **12 GB por ano**. É uma estimativa por cima.
  - É uma estimativa, porque não abri uma fotografia real (os artefatos não estão ao meu alcance daqui).
  - Montei um arquivo sintético no mesmo formato: 5,52 milhões de linhas (23 dias × 16 dados × 15.002 pontos), valores com 4 casas e ruído aleatório. Ele deu 36,7 MB em `csv.gz`.
  - O `COLETA.md` mostra 5,07 milhões de valores por emissão, o que dá cerca de 34 MB pela mesma conta. O ruído aleatório comprime pior que o dado real, mas isso não foi conferido.
- **Dinheiro:** nenhum.
  - A página do GitHub sobre releases diz: "Each file included in a release must be under 2 GiB. There is no limit on the total size of a release, nor bandwidth usage." (docs.github.com, "About releases", lida em 12/12).
  - Cada arquivo tem cerca de 34 MB, bem abaixo dos 2 GiB.
- **Tempo:** cerca de 1 minuto a mais por dia de fluxo, para subir os 34 MB.
- **Quem pode ver:** os arquivos da release têm a mesma visibilidade do repositório.
  - Não consegui conferir daqui se o `sab-pedidos` é público ou privado.
  - Se for público, as fotografias ficam abertas a qualquer pessoa.
  - Elas são a previsão do SAB_V1 nos pontos de estação: dado do próprio SAB, sem dado pessoal.
- **O que muda no repositório:**
  - Nenhum arquivo grande entra no git.
  - Cada mês ganha uma tag `previsao-v2-AAAA-MM`, que aponta para o `validacoes-2`.

## 4. Outras opções que ficaram de fora

| Opção | Por que ficou de fora |
|---|---|
| Commit no `validacoes-2` | Daria cerca de 12 GB por ano dentro do git. O GitHub recomenda repositório pequeno, e cada `clone` ficaria pesado. |
| Tabela no Earth Engine (`SAB_SIM` ou asset novo) | A regra 3 diz que o Earth Engine é só leitura. |
| Google Drive ou bucket do Google Cloud | Pede uma credencial de escrita nova nos segredos do GitHub e, no bucket, custo mensal. A release não pede nada disso. |
| Só aumentar a retenção do artefato | O GitHub deixa até 90 dias em repositório público e até 400 em privado. Nos dois casos, o artefato some depois. |

## 5. Testes antes de ligar (regra 5)

1. **Rodada à mão sem `recuperar`:** confere se a release do mês nasce com o arquivo do dia e se o `COLETA.md` ganha a linha de sempre.
2. **Rodar de novo no mesmo dia:** como o runner começa vazio, a fotografia é refeita, sobe um segundo artefato e o `COLETA.md` ganha uma linha repetida, como já acontece hoje. A release guarda só o primeiro arquivo e avisa "já está na release".
3. **`recuperar = sim`:** confere se as emissões de 08/12 em diante aparecem nas releases de dezembro, com o mesmo tamanho do artefato.
4. **Leitura de volta:** baixar um arquivo da release e conferir que o número de linhas é a coluna "Valores" do `COLETA.md` mais 1 (o cabeçalho).

## 6. O que isto não cobre

- Guarda só a fotografia do SAB_V1 nos pontos de verdade, que é o K1 do protocolo da previsão própria.
- Os membros do GEFS e do ECMWF (§8 do rascunho 4) precisam de outra rotina, de download e guarda. Essa rotina fica para depois, com "pode" próprio. As 90 emissões do aceite (4c) só começam a contar quando ela existir.

## 7. Prazo

- **Ligar antes de 08/03/2027**, quando vence o primeiro artefato.
- Quanto mais cedo, menos depende da recuperação.
- O ideal é ligar quando o repositório estiver livre.

## 8. Textos prontos (um por ação, nesta ordem)

```
Pode gravar a guarda permanente das fotografias da previsão (PR na main com o fluxo rotina_previsao_v2.yml)
```
```
Pode gravar a guarda permanente no fotografia_v2.py e no COLETA.md do validacoes-2
```
```
Pode rodar a recuperação das fotografias antigas (rotina_previsao_v2 com recuperar = sim)
```
