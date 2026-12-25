# O que do SAB ainda está fora do repositório, e onde está (02/12/2026, ~13h de Brasília)

Levantamento pedido pelo responsável em 02/12 ("verifique também no mesmo drive todas as demais coisas que são úteis
para o SAB"; "já adicione no repositório para não se perder e atualize tudo", 13h01). Feito só com leitura do Drive.

## 1. Auditorias K: situação no repositório (branch validacoes-2)

| K | Código | Resultado no repositório | Teste offline |
|---|---|---|---|
| K1–K7 (com K1d, K3a, K3b) | **fora**: `auditoria_K_decisoes.py` e `auditoria_K1d_corrigida.py` (arquivos soltos; o inventário de 22/10 mandou para `SAB_ANTIGOS_NAO_USAR`, no computador) | só em texto: `entrega/base_07/00_ROTEIRO_FINAL.md`, parte A.3 | — |
| K8, K9, K9A, K10, K11 | `entrega/base_07/validacoes/` | **fora**: `validacao_K9_*.zip`, resultados da K9A, `validacao_K11_20261022_0830.zip`, `K10_diagnostico_tmax.csv` (pasta `SAB_RESULTADOS_TESE`, no computador) | K11 |
| K12–K15, K17–K20, K19b | `entrega/base_07/validacoes/` | fora (zips que o Colab baixou) | sim |
| K16 | `validacoes/K16_validacao_identidade_email.py` (v8.1); v5, v6 em `entrega/extras/09_Versoes_anteriores/`; **v3 e v7.1 agora em `registro/drive_colab_2026-12-02/`** | v6, v7, v7.1, v8, v8.1 | sim |
| K21–K24 | `entrega/base_07/validacoes/` | sim | sim |
| K25 | `entrega/extras/K25_varredura_total.py` (v4) e `simular_K25.py` | fora | **`entrega/extras/teste_k25.py` (novo, 02/12; 32 conferências)** |
| K26 | `validacoes/K26_auditoria_final.py` (v1.12) e versões em `pesquisa/k26/` | rodadas 1–8, 12 e FINAL | sim |

Falta rodar: só a K26 (rodadas 9–11, décadas 2001–2025).

## 2. O zip `SAB_entrega_final_2026-11-29.zip` (Drive, 284 MB)

Montado à mão (não pelo `montar_entrega.sh`), então pode ter arquivos que o repositório não tem. **Não conferido:** o
conector do Drive não baixa arquivo acima de 10 MB, e o download direto foi recusado pela rede da conversa.
Link: https://drive.google.com/file/d/1KKQNVHqBN3UA8JqzFR-LI96-AHsgu4tT/view
Para conferir: abrir o zip no computador e mandar a lista de arquivos (ou subir a pasta extraída no Drive).

## 3. Colab Notebooks do Drive (lidos em 02/12)

| Notebook | O que é | Situação |
|---|---|---|
| `Cancelamento` | cancela em lote as tarefas do Earth Engine (`clima-492922`) | **copiado** para `registro/drive_colab_2026-12-02/` |
| `7-Auditoria valores` | auditoria de integridade espacial do SAB V1 ("Cloud integrity audit robot") | **copiado** |
| `NOAA RONI` | auditoria e comparação tripla do RONI 1950–2026 (asset antigo × NOAA × motor OISST), 14 células | **copiado** (as partes do código 1 do RONI e do 08 já estavam no repositório) |
| `K 16 teste` | K16 v3 (03/11) | **copiado** (versão antiga) |
| `Untitled25` | K16 v7.1 (23/11), com montagem do Drive na 1ª linha | **copiado** (o repositório tinha a v6 e a v8.1, não a v7.1) |
| `1-Banco_1961_Presente` | motor mestre V1.3 | já está: `entrega/base_07/originais_somente_registro/O1_motor_mestre_V1_3_SAB_V1.py` |
| `4 Banco SABxGFS` | script 3, matriz GFS × SICSB | já está: `originais_somente_registro/O3_matriz_GFS_V1_SICSB_MATRIZ_GFS.py` |
| `NOAA_Baselines` | normais B1.1 | já está: `originais_somente_registro/O5_baselines_normais_B1_1.py` |
| `teste k17` | K17 v4 | igual a `validacoes/K17_validacao_final_SAB.py` |
| `Untitled24` | K26 v1.9 | igual a `pesquisa/k26/K26_v1_9.py` |
| `Untitled26` | K16 v6 | igual a `extras/09_Versoes_anteriores/K16_validacao_identidade_email_v6.py` |
| `Untitled27` | K22 v2 | igual a `validacoes/K22_conferencia_v16.py` |
| `Untitled28` | K24 v1 | igual a `validacoes/K24_auditoria_tmax_gfs.py` |
| `Colab_credencial` | gera a credencial | **fora de propósito** (regra 1: credencial não vai para arquivo) |
| `Untitled8`–`Untitled22` (out–nov) | não lidos | conferir se interessarem |

Os `.ipynb` copiados são os arquivos do Drive sem mudança (com as saídas). SHA-256:

```
fe84bf498f6067b01ca4a03ede4bd9902355558073179e9c6af155d73faac458  Cancelamento.ipynb
76043f822c3627b88531f7562ce09a68d05a67c33b7ead1a9e8453dcba38fcbd  7-Auditoria_valores.ipynb
d523b0b6eafb3267296a604da4e744280bd6fa540b4c015aed041a21464801b9  NOAA_RONI.ipynb
97220caf1745d7894824471daca56a0d28dd1e5ab128e306c2aa0961f493e361  K16_v3_2026-11-03__K_16_teste.ipynb
68110d95dacb53cbb3769e221bd48be3e79d7b7cc66bd898a2c9a38080ee24a5  K16_v7.1_2026-11-23__Untitled25.ipynb
```

## 4. Outros itens do Drive

- `SAB_config/` (`SAB_municipios_GAUL2015.csv`, `GAUL2025.csv`): citados no repositório; ficam no Drive.
- `cache_validacao_K9A/`: citada no repositório; fica no Drive.
- Formulário de Solicitação de Dados SAB e a planilha de respostas: dados pessoais de quem pede; **não vão para o
  repositório**.
- Pasta "SAB INMET" (`registro/LINKS.md`): não aparece na busca do conector nesta conta.
- `desafio_cnn_grid*`, `resultados_tcc*`: outro trabalho, não é do SAB.

## 5. Atualização de 03/12/2026 (~05h30 de Brasília): varredura do Drive inteiro e saídas de outubro

- **Código da K1–K7** (`auditoria_K_decisoes.py`, `auditoria_K1d_corrigida.py`): **não existe no Drive**, com esse nome ou
  outro. Só o texto dos resultados, no `00_ROTEIRO_FINAL.md` (parte A.3). Se existir, está no computador
  (`SAB_ANTIGOS_NAO_USAR`).
- **Zips de resultado** (`validacao_K9_*`, `validacao_K11_20261022_0830.zip`, `K10_diagnostico_tmax.csv`,
  `auditoria_SAB_*.zip`): **não existem no Drive**. Se existirem, estão no computador (`SAB_RESULTADOS_TESE`).
- **Copiados agora** para `registro/drive_colab_2026-12-03/` (os .ipynb do Drive sem mudança, com as saídas, que são a
  prova dos resultados):

```
5f21036366d8a792fd5eb5bc7eae553f69015b3af4126ff9e8de65b48e0a6649  K10_diagnostico_tmax_2026-10-22__Untitled15.ipynb
9c4032a9d5e1d0ae8bc78516f43fabcf6a15ad8b92de031ee4c50b4695cfbefa  K11_K11b_escala_variancia_2026-10-22__Untitled17.ipynb
1725f3abb874f591a62f632ae2f5faf5156237d251027ef0c3a6b0272d77125c  K12_simulacao_download_estadual_2026-10-22__Untitled18.ipynb
571448265c83facf8a379eee317281d568148881478ec1ead093c3f37b3b6c93  K14_simulacao_exportacao_lote_2026-10-29__Untitled20.ipynb
be7e9b43cc7beec825d3bdf39abc48b9667fe03d82e4eb429dec27db29a7b9ba  auditoria_A3_2026-10-22__Untitled14.ipynb
8de56f6e97c82a06dde30e8a2abc875d90bc4661369a527954e866bff25a4c68  auditoria_A3_2026-10-22__Untitled16.ipynb
```

- Outros notebooks de outubro (`Untitled8` máscara 01b, `9` RONI, `10` matriz GFS V2.1, `11` motor V1.5 simulação,
  `12`/`13` normais, `22` limites do PR): o código já está no repositório; não copiados.
- `cache_validacao_K9A/` no Drive: arquivos intermediários (.pkl) da K9A, ficam no Drive.
- Ainda sem resultado guardado em lugar nenhum visto: K8, K9, K13, K15, K17–K20, K25.

## 6. Atualização de 24/12/2026 (nº 428): o que foi salvo e o que continua fora

Pedido do responsável (24/12/2026, 20:02:49 UTC, 17h02 de Brasília): "Salve tudo no GitHub e faça uma auditoria completa para sabermos se tem algo de errado, ou que ficou para trás ou algo assim de forma completa, literal e integral de tudo no repositório". Aqui só a parte de salvar; a auditoria é feita à parte, só com leitura.

**Salvo neste commit** (estava só na pasta compartilhada do projeto ou no Drive; cópias sem mudar nada, salvo nos arquivos do Cemaden, em que o identificador de cada pedido, no nome dos ZIPs, foi cortado para 6 caracteres, porque pode ser parte do link de download):

| Arquivo | SHA-256 (começo) |
|---|---|
| `registro/conferencias/CONFERENCIA_426.md` | `1cc515f8f622…` |
| `registro/conferencias/CONFERENCIA_427_marcas.md` | `a447da9a2aad…` |
| `registro/conferencias/CONFERENCIA_motor_2026-12-24.md` | `816ccda0fe98…` |
| `registro/conferencias/Conferencia_das_fontes_codigo_unico_2026-12-24.md` | `93bfe9dca3ba…` |
| `registro/documentos_2026-12/Codigo_unico_SAB_2026-12-24.txt` | `6fbba67bd865…` |
| `registro/documentos_2026-12/Conferencia_das_decisoes_2026-12-24.docx` | `aeb5a9eab167…` |
| `registro/documentos_2026-12/Escolhas_a_b_c_prazo_31-12_2026-12-24.docx` | `39742771f975…` |
| `registro/documentos_2026-12/Opcoes_d_a_j_2026-12-24.docx` | `3e64b1cd7188…` |
| `registro/cemaden_2026-12-24/INVENTARIO_CEMADEN_2.txt` | `1da1a1025a98…` |
| `registro/cemaden_2026-12-24/INVENTARIO_CEMADEN_GEO.txt` | `bd52ece6c2da…` |
| `registro/cemaden_2026-12-24/conferir_cemaden.txt` | `12f55a49fb73…` |
| `registro/cemaden_2026-12-24/celula_inventario_cemaden.py` | `9d1865488c7e…` (nº 433: a l.8 ficou com 6 caracteres; antes, `40abcce0eff4…`) |
| `pesquisa/resultados_d39/estudo_k/Estudo_k_mes_errado_por_10_2026-12-24.md` | `6028ed8f4f5c…` |
| `pesquisa/resultados_d39/estudo_k/monta.py` | `d0be1cd43e76…` |
| `pesquisa/resultados_d39/estudo_k/sim.py` | `77abdb69a351…` |
| `pesquisa/resultados_d39/estudo_k/qc_k1.py` | `c89d7fce5719…` |
| `pesquisa/resultados_d39/estudo_k/res.json` | `d207046718d2…` |
| `pesquisa/resultados_d39/estudo_k/pode_k.txt` | `1036165b8d18…` |
| `pesquisa/resultados_d39/CADASTRO_PRECIPITACAO.csv` | `25a7e871c2cf…` |
| `pesquisa/resultados_d39/BR_UF_2024.zip` | `be61a1e11bf8…` |
| `pesquisa/resultados_d39/MANIFESTO_LISTAS_CHC.csv` | `ebfd0e88c8d7…` |

- `CADASTRO_PRECIPITACAO.csv`: o da primeira ida (15.138 estações; o artefato do GitHub vence em 24/03/2027). Substitui o "não publicado neste commit" do nº 427.
- `BR_UF_2024.zip`: malha de estados do IBGE (nº 420), dado público; citar o IBGE.
- `MANIFESTO_LISTAS_CHC.csv`: nomes, tamanhos, SHA-256 e contagens das 682 listas. Não é lista do CHIRPS nem parte dela.
- `estudo_k/`: rascunhos do estudo k) (mês errado por 10), como rodaram, só com dados inventados. Não é o código de produção.
- `documentos_2026-12/` e `conferencias/`: textos entregues a ele e conferências. São registro, não decisão.

**Continua fora, de propósito:**

| O quê | Onde está | Por quê |
|---|---|---|
| Listas de estações do CHIRPS e o CHIRPS diário | Drive dele | LP-N: as listas não são publicadas |
| Dados brutos do Cemaden (ZIPs) | Drive e computador dele | dado bruto e grande demais para o GitHub |
| Dados de estação do BR-DWGD | Drive dele | sem licença conhecida |
| Prints e anexos dele | pasta compartilhada | pessoais |
| Relatório da auditoria de 23/12 (`Auditoria_SAB_V2_2026-12-23.docx`) | pasta compartilhada | aponta pontos fracos de segurança e o repositório é público; publicar pede "pode" próprio |
| Rascunhos já superados (arquivo da fila, célula preenchida, `.csv.gz` das marcas) | pasta compartilhada | a versão final já está no repositório |
| Dois documentos no claude.ai (auditoria das correções do V1; decisões × 2026) | conta dele | ficam lá: https://claude.ai/artifact/5uodX16YvUaN6UKh7jty3k e https://claude.ai/artifact/YFNKYsQCMKyaDnRbkDpiLD |
