# D39 §2b: fichas das fontes de estações (levantamento iniciado em 11/12/2026)

**Situação:** levantamento só de leitura das redes **já baixadas**. Nada foi baixado, rodado, filtrado ou gravado para
fazer estas fichas. Os critérios de admissão do §2b.2 (vizinhas, homogeneidade, duplicatas entre redes, conferência da
altitude, defasagem do dia) **ainda não foram aplicados** a nenhuma rede. Por isso os campos "aprovados e reprovados",
"duplicatas removidas" e "efeito na validação" estão como "ainda não". O `REPROVADOS.csv` (§2b.4) só nasce quando o
controle do §2b.2 rodar, com "pode" próprio.

**Palavras do responsável:** "Pode os dois" (11/12, 12h42), resposta à mensagem que descrevia (1) começar o
levantamento pelo inventário e pelas fichas das redes já baixadas, só lendo, e (2) guardar numa Release os caches
diários do M1 e das telemétricas da ANA.

**Como foi feito:** leitura do repositório (`validacoes-2`), dos manifestos do rastro, dos LOGs da fila e da lista da
Release `pacotes-2026-12-07`. Cada número abaixo traz o arquivo de onde saiu. Contagens refeitas nesta data a partir
dos arquivos, não de memória.

**Camada** (§2b.3): A = redes oficiais com instrumento e manutenção documentados; B = outras institucionais; C =
privadas e cidadãs.

---

## 1. Redes já baixadas

### 1.1 INMET, estações convencionais (BDMEP)
| Campo | Valor | Fonte |
|---|---|---|
| Origem | portal BDMEP do INMET, cópia no Drive do responsável, pasta "SAB INMET": `BDMEP conv.zip`, id `1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA`, 92.348.663 bytes (conferido no Drive em 11/12) | `CLAUDE.md` l.69; `pesquisa/rastro/manifesto_inmet.jsonl` l.28 |
| Cópia guardada | Release `bruto-inmet`, `INMET_BDMEP_convencionais.zip`, SHA-256 `7915d8453fcc4539…` | manifesto l.28 |
| Data do download | arquivo criado no Drive em 29/11/2026; cópia na Release em 06/12/2026 22h12 de Brasília | Drive; manifesto l.28 |
| Licença | **não registrada no repositório** (a conferir nos termos do INMET) | — |
| Camada | A | §2b.3 |
| Variáveis | diário: temperatura máxima e mínima do ar, umidade relativa do ar, vento, insolação, precipitação (a radiação solar sai da insolação por Angström) | `pesquisa/decisiva_d6c_dados.py` l.1–3 |
| Período | 1961 a 29/11/2026 | `CLAUDE.md` l.69; FONTES_E_DOWNLOADS |
| Estações | 626 no cadastro (624 códigos no arquivo mensal, 586 com ao menos um valor mensal); 8.856.823 dias lidos pelo D23 | `pesquisa/resultados_decisiva/d6c/estacoes.csv` (626 estações e o cabeçalho); `mensal_1961_2026.csv.gz` (291.166 linhas, 624 códigos); LOG `d23_extrair.txt` l.12 |
| Metadados | código, nome, UF, latitude, longitude, altitude, região | `d6c/estacoes.csv` |
| Forma no repositório | só o mensal (`d6c/mensal_1961_2026.csv.gz`); o diário é relido do ZIP a cada rodada | `pesquisa/d23_validacao_diaria.py` |
| Controle já feito | faixas físicas e mínimo de horas e dias (D6) | `pesquisa/decisiva_d6.py` |
| Aprovados e reprovados (§2b.2) | ainda não | — |
| Duplicatas removidas | ainda não. 516 postos do INMET também têm série de precipitação na Hidroweb (1.1 × 1.3) | contagem desta data no inventário do D17 |
| Efeito na validação | ainda não | — |
| Falta para o §2b | licença; controle do §2b.2; diário em arquivo congelado; dados depois de 29/11/2026 | — |

### 1.2 INMET, estações automáticas
| Campo | Valor | Fonte |
|---|---|---|
| Origem | portal do INMET (dados históricos anuais), cópia no Drive do responsável, pasta "SAB INMET" | `pesquisa/rastro/manifesto_inmet.jsonl` l.1–27 |
| Cópia guardada | Release `bruto-inmet`: 27 ZIPs anuais (`INMET_automaticas_2000.zip` a `_2026.zip`), 1,94 GB, cada um com SHA-256 | manifesto l.1–27 |
| Data do download | cópia na Release em 07/12/2026 | manifesto |
| Licença | **não registrada no repositório** (a conferir nos termos do INMET) | — |
| Camada | A | §2b.3 |
| Variáveis | horário → diário: temperatura máxima e mínima do ar, umidade relativa do ar, DPV, radiação solar, vento a 2 m, ETo, precipitação, pressão de vapor real | `pesquisa/sab_v2/d37_m1.py` l.1–9 |
| Período | 2000 a 31/10/2026 [nota de 21/12/2026: na lista congelada (§5), até 30/11/2026, com o ZIP de 2026 do Drive] | `pesquisa/resultados_cascata/V19R_DADOS.md` ("2026 até 31/10") |
| Estações | 687 no cadastro com altitude; 686 com par no D37 M1; 633 com dado em 2026 | `pesquisa/dados/d24/estacoes.csv`; `pesquisa/resultados_d37/M1.md` l.5; LOG `d37_m1_dados.txt` |
| Cache diário | `grandes/d37_m1/estacoes/<ano>.csv.gz`, feito em 07/12/2026 18h23; guardado em 11/12/2026 na Release `pacotes-2026-12-11`, pacote `d37_m1_2026-12-11.tar.gz` (108 arquivos: 27 `estacoes/<ano>.csv.gz`, de 2000 a 2026, e 81 `sab/<ano>_0N.npz`; SHA-256 `88078375a6ad8b8d…`, igual ao do manifesto); antes estava só em artefato, fora da `pacotes-2026-12-07` | LOG `d37_m1_dados.txt`; `pesquisa/rastro/PACOTES_2026-12-11.md`; `manifesto_pacotes.jsonl` |
| Controle já feito | M1: faixas físicas e ≥ 10 dias iguais (ex.: radiação fora de 0–45: 1.726 valores retirados). D38 §3: só os totais de precipitação de 2026 | `M1.md` l.5; `pesquisa/resultados_d38/QC_ESTACOES.md` |
| Lacunas conhecidas | arquivos com "NULL" ou "F" que não foram lidos (ex.: A772 de 2026); novembro de 2026 por baixar à mão | LOG `d37_m1_dados.txt`; `V19R_DADOS.md` |
| Aprovados e reprovados (§2b.2) | ainda não | — |
| Duplicatas removidas | ainda não | — |
| Efeito na validação | ainda não | — |
| Falta para o §2b | licença; controle do §2b.2; novembro de 2026 (cache diário guardado na Release `pacotes-2026-12-11` em 11/12) | — |

### 1.3 ANA, pluviômetros convencionais (Hidroweb, série histórica)
| Campo | Valor | Fonte |
|---|---|---|
| Origem | webservice da ANA (`HidroSerieHistorica`), baixado pela fila (D17) | `registro/FONTES_E_DOWNLOADS.md`; `pesquisa/chuva/d17_postos.py` |
| Cópia guardada | Release `pacotes-2026-12-07`, pacote `d17_2026-12-07.tar.gz` (10.408 séries `d17/postos/<código>.npz`) | `pesquisa/rastro/PACOTES_2026-12-07.md`; lista da Release |
| Data do download | 30/11/2026 11h44 | LOG `d17_postos.txt` |
| Licença | **não registrada no repositório** (a conferir nos termos da ANA) | — |
| Camada | A (ANA e redes estaduais oficiais hospedadas); B (setor elétrico) [nota de 21/12/2026: vale a tabela `pesquisa/resultados_d39/CAMADAS_D39_recomendada_2026-12-21.csv`, por responsável: A 9.006 estações, B 1.345 e C 57; escolha de 23:41:05 UTC] | §2b.3 |
| Variáveis | só precipitação diária, com o status de cada dia (real, estimado, duvidoso, acumulado) e o nível de consistência | `d17_postos.py` |
| Período | 1961–2026 (2026 parcial, com atraso de meses) | FONTES_E_DOWNLOADS |
| Estações | 20.847 no inventário; 16.652 candidatos consultados; 10.408 com série | `pesquisa/dados/d17/inventario.csv`; LOG `d17_postos.txt`; lista da Release |
| Por responsável (coluna `responsavel` do inventário; com série / candidatos) | ANA 3.135/3.501; SPÁGUAS-SP 1.343/1.408; SUDENE 1.153/1.163; IAT-PR 732/780; FUNCEME-CE 719/728; INMET 516/604; DNOCS 503/542; AESA-PB 259/269; EMPARN-RN 141/233; CEMADEN 133/2.532; INEMA-BA 118/189; COPEL 116/130; INEA-RJ 96/169; EMAE 73/78; LIGHT 66/69; CEEE 64/99 (demais operadores com menos) | contagem desta data: inventário × lista da Release |
| Metadados | código, UF, região, latitude, longitude, responsável, operadora, início, fim. **Sem altitude** | `inventario.csv` |
| Controle já feito | P2: faixa 0–500 mm/dia (235 valores) e sequências ≥ 10 dias iguais e ≠ 0 (3.675 valores) | `pesquisa/resultados_d37/P2.md` |
| Aprovados e reprovados (§2b.2) | ainda não | — |
| Duplicatas removidas | ainda não (INMET e CEMADEN também aparecem aqui) | — |
| Efeito na validação | ainda não | — |
| Falta para o §2b | licença; altitude (pelo modelo de relevo ou pelo cadastro da ANA); controle do §2b.2; deduplicação com INMET e CEMADEN | — |

### 1.4 ANA, estações telemétricas
| Campo | Valor | Fonte |
|---|---|---|
| Origem | webservice da ANA, baixado pela fila (`v19r_baixar`) | FONTES_E_DOWNLOADS; `pesquisa/cascata/v19r.py` |
| Cópia guardada | Release `pacotes-2026-12-11`, pacote `v19r_2026-12-11.tar.gz` (5.991 arquivos de `grandes/v19r/`, entre eles `ana_t/*.json` e `ana_lista.csv`; SHA-256 `f35dc410c2bca24c…`, igual ao do manifesto), guardado em 11/12/2026; antes estava só em artefato | `pesquisa/rastro/PACOTES_2026-12-11.md`; `manifesto_pacotes.jsonl` |
| Data do download | 09/12/2026 06h41 | LOG `v19r_baixar.txt` |
| Licença | **não registrada no repositório** | — |
| Camada | A [nota de correção, 21/12/2026, escolha do responsável de 23:41:05 UTC: não vale para todas; a camada é a da operadora de cada estação, na tabela `pesquisa/resultados_d39/CAMADAS_D39_recomendada_2026-12-21.csv` (SHA-256 `9354cd72…6b50`): A 1.924 estações, B 3.240, C 26 e 5 de teste fora; a 01547112, de teste, sai pelo código] | §2b.3 |
| Variáveis | precipitação (de 15 em 15 min ou de hora em hora → dia) | FONTES_E_DOWNLOADS |
| Período | 01/01 a 30/11/2026 | FONTES_E_DOWNLOADS |
| Estações | 5.208 consultadas; 2.991 com precipitação em 2026; 2.985 usadas na V19R | LOG `v19r_baixar.txt`; `V19R_DADOS.md` |
| Controle já feito | controle mensal da V19R (4.384 meses retirados, todas as redes juntas) | `V19R_DADOS.md` |
| Aprovados e reprovados (§2b.2) | ainda não | — |
| Falta para o §2b | série antes de 2026; licença; controle do §2b.2 (cópia guardada na Release `pacotes-2026-12-11` em 11/12) | — |

### 1.5 Vazão (ANA e CAMELS-BR), para a fase 2 e as conferências
| Campo | Valor | Fonte |
|---|---|---|
| Origem | CAMELS-BR v1.1 (doi:10.5281/zenodo.3964745; vazão da ANA) e webservice da ANA | `pesquisa/dados/camels/LEIA.md` |
| Licença | CAMELS-BR: CC-BY-4.0; ANA: não registrada | `camels/LEIA.md` |
| Arquivos | `pesquisa/dados/camels_d12/vazao_mensal.csv.gz` (897 bacias), `vazao_mensal_1961_1979.csv.gz`, `vazao_ana_2019_2025.csv.gz`; `pesquisa/dados/camels/vazao_mensal.csv.gz` (512 bacias) | pasta `pesquisa/dados/` |
| Controle já feito | mês com ≥ 25 dias observados | `camels/LEIA.md` |
| Observação | não entra na grade da fase 1; serve ao D40 e às conferências | — |

---

## 2. Redes do §2b.1 ainda não baixadas
| Rede | Situação | Fonte |
|---|---|---|
| CEMADEN (pluviômetros automáticos) | pedido pelo Informa.BR, protocolo 01217.009278/2026-17; resposta esperada até 21/12/2026. Só 133 dos 2.532 postos do CEMADEN no inventário da Hidroweb têm série baixada | `registro/FONTES_E_DOWNLOADS.md`; contagem desta data |
| Simepar | sem acesso aberto conhecido; pedido a fazer | FONTES_E_DOWNLOADS |
| Estaduais fora da Hidroweb (DAEE próprio, IAC/CIIAGRO, IDR-PR, EPAGRI/CIRAM e outras) | não baixadas; da Hidroweb só vem precipitação | — |
| NOAA GHCN-Daily, GSOD, ISD; DECEA/REDEMET | não baixadas [Correção de 15/12/2026, escolha 9-1 do responsável (~10h56 de Brasília), sem apagar texto (o que era: o texto antes desta nota), pelo `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md`, estado registrado em 12/12 17h43, não conferido no Drive: GHCN-Daily baixado e subido ao Drive, 5.990 arquivos, 0,21 GB (l.27); GHCNh baixado, 1.226 arquivos, ~49,6 GB, upload ao Drive terminado segundo o responsável, contagem final no Drive a conferir (l.28). GSOD, ISD e DECEA/REDEMET ficam fora desta correção (escolha 7A de 13/12 e FALTA l.33). Sem SHA-256.] [Nota de 20/12/2026, "pode" do responsável de 20:01 de Brasília (23:01:08 UTC), sem apagar texto: GHCN-Daily e GHCNh conferidos no Drive pela API em 20/12/2026, com o SHA-256 de cada arquivo; GHCN-Daily 5.990 arquivos, 221.547.089 bytes (0,21 GiB); GHCNh 1.226 arquivos, 53.354.368.091 bytes (49,7 GiB); ver §4.] | — |
| SONDA, BSRN, LABREN | não baixadas [Correção de 15/12/2026, escolha 9-1 do responsável (~10h56 de Brasília), sem apagar texto (o que era: o texto antes desta nota), pelo `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md`, estado registrado em 12/12 17h43, não conferido no Drive: SONDA baixado e subido, 161 arquivos, 21 estações, 1,02 GB (l.29); BSRN subido ao Drive, FLO, SMS e PTR (3 estações), 149,4 + 79,3 + 80,9 MB, só no Drive (redistribuição proibida) (l.30). LABREN fica fora desta correção (FALTA l.36: sem registro à parte). Sem SHA-256.] [Nota de 20/12/2026, "pode" do responsável de 20:01 de Brasília (23:01:08 UTC), sem apagar texto: SONDA (161 arquivos, 1.095.518.003 bytes, 1,02 GiB) e BSRN (3 ZIPs, 324.640.947 bytes) conferidos no Drive pela API em 20/12/2026, com o SHA-256 de cada arquivo; ver §4. A lista dos SHA-256 não traz dado do BSRN, só nome, tamanho e SHA-256.] | — |
| Torres de fluxo (LBA, AmeriFlux, FLUXNET) | não baixadas [Correção de 15/12/2026, escolha 9-1 do responsável (~10h56 de Brasília), sem apagar texto (o que era: o texto antes desta nota), pelo `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md`, estado registrado em 12/12 17h43, não conferido no Drive: torres LBA v2 (ORNL DAAC) baixadas e subidas, 9 torres, 2,02 GB (38 arquivos); falta apagar o `cookies.txt` do Drive e do disco local e o hash das torres que repetem tamanho (l.31); conflito apontado, sem escolher: o `registro/ESTADO_DOWNLOADS_2026-12-12.md` l.16 conta 39 arquivos, com o `cookies.txt`. AmeriFlux e FLUXNET ficam fora desta correção (FALTA l.32: sem registro). Sem SHA-256.] [Nota de 20/12/2026, "pode" do responsável de 20:01 de Brasília (23:01:08 UTC), sem apagar texto: torres LBA conferidas no Drive pela API em 20/12/2026, 38 arquivos, 2.164.345.955 bytes (2,02 GiB), com o SHA-256 de cada arquivo (isso resolve o hash das torres que repetem tamanho); o `cookies.txt` não estava mais em `fluxo` no Drive na rodada, e a contagem de 38 é sem ele; o disco local não foi conferido; ver §4.] | — |
| Embrapa Agritempo | não baixada (26 postos da Embrapa candidatos na Hidroweb) | contagem do inventário |
| Lista de estações do BR-DWGD (Xavier) | não baixada; necessária para medir o ganho contra os 15.116 pluviômetros e as 1.252 estações (§2b.4) [Correção de 15/12/2026, escolha 9-1 do responsável (~10h56 de Brasília), sem apagar texto (o que era: o texto antes desta nota), pelo `pesquisa/resultados_d39/FALTA_PARA_RODAR_2026-12-13.md` l.35, estado registrado em 12/12 17h43, não conferido no Drive: BR-DWGD das estações (Xavier/UFES) subido ao Drive, 7 arquivos, 1,76 GB, com o prefixo "Cópia de"; tirar o "Cópia de" dos nomes só se o código esperar o original. Se os arquivos trazem a lista das estações não foi conferido nesta correção; o `registro/ESTADO_DOWNLOADS_2026-12-12.md` l.11 registra os arrays `data`, `lat_lon_alt` e `ID`. Sem SHA-256.] [Nota de 20/12/2026, "pode" do responsável de 20:01 de Brasília (23:01:08 UTC), sem apagar texto: BR-DWGD conferido no Drive pela API em 20/12/2026, 7 arquivos (`README_Observed_Data.txt`, `RH.npz`, `Rs.npz`, `Tmax.npz`, `Tmin.npz`, `pr.npz`, `u2.npz`; nenhum com "Cópia de" no nome), 1.894.864.631 bytes (1,76 GiB), com o SHA-256 de cada arquivo; se os arquivos trazem a lista das estações segue não conferido; ver §4.] | `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` |

Baixar qualquer rede desta seção pede "pode" próprio.

---

## 3. Contagem por variável (redes já baixadas, antes do §2b.2)
| Variável | Redes | Estações |
|---|---|---|
| Precipitação | INMET convencionais, INMET automáticas, ANA convencionais (com estaduais e setor elétrico), ANA telemétricas (só 2026) | 626 (cadastro) + 687 (cadastro) + 10.408 (com série) + 2.991 (com precipitação em 2026); bases diferentes, **com duplicatas ainda não removidas** |
| Temperaturas, umidade, vento, radiação | INMET convencionais e automáticas | 626 + 687 |

A contagem por região e década, antes e depois do §2b.2, entra aqui quando o controle rodar.

## Controle parcial do §2b.2 (11/12/2026, "Pode começar o controle", 13h31)
Só a parte com número já fixado, na precipitação diária das quatro redes já baixadas: coordenada (Brasil ou até 50 km da divisa, pela máscara da grade do SAB, porque o limite do IBGE foi recusado pela rede da conversa), duplicatas entre fontes (≤ 1 km e idênticos ou r ≥ 0,99) e tamanho mínimo provisório (pré-QC, não reprova). Resultado em `pesquisa/resultados_d39/qc_2b2/QC_2B2_PARCIAL.md`.
- Reprovada pelo critério fixado: 1 automática (C891, coordenada errada). Pendentes de ilha oceânica: 4.
- Duplicatas propostas: 124 postos da ANA que repetem convencionais do INMET (valem só depois da emenda 3 fixar as definições operacionais como foram aplicadas). 3 pares com fonte original "a decidir".
- Pares com as telemétricas: todos inconclusivos (só 2026, menos de 365 dias em comum).
- Não aplicado (limites ainda não fixados): faixas, vizinhas, homogeneidade, defasagem, altitude, linha reta, acumulados, zeros falsos, unidades. O `REPROVADOS.csv` do §2b.4 ainda não existe; a lista parcial é `qc_2b2/REPROVADOS_PARCIAL.csv`.

---

## 4. SHA-256 das redes que estão só no Drive (20/12/2026)
**Palavras do responsável (20/12/2026, horas UTC, tiradas da conversa):** "Ler os SHA-256" (14:34:41); "Escrever a célula" (18:20:52); "Incluir o cookies.txt" (19:12:03); "Rodar as 7 agora" (19:14:14); "Sim" (22:58:07, a célula só do GHCNh); "Faça o recomendado" (23:12:52, no canal principal: ids do Drive do BSRN em branco no CSV e a frase a mais no CONTINUAR_AQUI); e o "pode" deste registro (23:01:08): "Pode, no validacoes-2, num commit só, com revisão do decisor-sab antes e conferência no GitHub: registrar no pesquisa/resultados_d39/FONTES.md os SHA-256 das 8 redes do Drive (rodadas de 20/12/2026 22:54, 22:56 e 22:59 UTC), pôr os 2 CSVs em pesquisa/resultados_d39/sha256_drive/, fazer as 2 correções do registro/CONTINUAR_AQUI.md e pôr o 715e77b na Parte 1 e a linha nº 196 no registro/DIARIO_SAB.md."

**Como foi feito:** célula do Google Colab (Python 3.13.18) pela API do Google Drive v3, na pasta "SAB INMET" do Drive do responsável (de outra conta Google dele, compartilhada com a conta do Colab em 20/12/2026). O SHA-256 de cada arquivo é o `sha256Checksum` que o próprio Drive guarda; nenhum arquivo foi baixado nem calculado aqui (0 calculados, 0 erros em todas as redes). A célula não apagou nem gravou nada no Drive: as rodadas das 7 redes tinham o passo de mandar o `fluxo/cookies.txt` para a lixeira, mas ele já não estava na pasta (a saída da rodada de 22:54 diz isso; a de 22:56 veio depois); a rodada do GHCNh estava com esse passo desligado. O "SHA-256 da lista" é o SHA-256 do texto com uma linha `<sha256>  <caminho>` por arquivo (formato do `sha256sum`), em ordem dos bytes UTF-8 do caminho, e foi recalculado a partir dos CSVs, fora do Colab, com o mesmo resultado. Os tamanhos antes registrados neste arquivo (0,21, 1,02, 2,02 e 1,76 GB e ~49,6 GB) estavam em GiB e batem com os bytes abaixo (o ~49,6 GB do GHCNh dá 49,7 GiB).

**Rodadas:** 20261220T225422Z (as 7 redes menores; o RESUMO foi colado na conversa, sem o CSV); 20261220T225620Z (as mesmas 7 de novo, com o CSV; os 7 SHA-256 da lista iguais aos da rodada anterior); 20261220T225929Z (só o GHCNh, com o CSV).

| Rede | Item na pasta "SAB INMET" | Arquivos (registro) | Bytes | SHA-256 da lista | CSV |
|---|---|---|---|---|---|
| INMET automáticas 2026 até 30/11 | `2026 até 30-11-2026.zip` | 1 (1) | 90.261.887 | `a0ef153268db9c52433b395d6c60a2cee942c24b8da18d2581891bae7b61c88a` | 225620Z |
| GHCN-Daily | pasta `ghcnd` | 5.990 (5.990) | 221.547.089 | `c47670d39aec58eabc1de3e81188dc29297d7e902d481b697d1d6d9588cf43ec` | 225620Z |
| GHCNh | pasta `ghcnh` | 1.226 (1.226) | 53.354.368.091 | `992ec59173e1b35874e79102c9d0454d9554d35097c5d5e98ff69f5d6bf528d1` | 225929Z |
| SONDA | pasta `sonda` | 161 (161) | 1.095.518.003 | `a1df5423e7663a4265c0ab785e9c6eaaa961a7e3116f8812b852dd6997dfc610` | 225620Z |
| BSRN (FLO, SMS, PTR) | 3 ZIPs na raiz | 3 (3) | 324.640.947 | `7b551f8345944618c333d1d543f3d816df53031a6e13083e1ceaab7db12d7a92` | 225620Z |
| Torres LBA | pasta `fluxo`, sem o `cookies.txt` | 38 (38) | 2.164.345.955 | `3c423c07caf78c05ed892e578b4c82de045717c57c54b6db3fb3342e1e388b36` | 225620Z |
| BR-DWGD (estações) | pasta `brdwgd` | 7 (7) | 1.894.864.631 | `74c6cb3f6bdbd0df42fa589f48e19d0125696b89d5c6e14478e6d19dbd24d643` | 225620Z |
| NASA POWER | pasta `nasa_power` | 2.063 (2.063) | 6.474.092.580 | `bdefaa8ce6f4ef84b299dabc55e65fe1f51785df1167aeeb3b4b69f39a16e77a` | 225620Z |

**CSVs** (um arquivo por linha: rede, caminho, bytes, SHA-256, fonte do SHA-256, id no Drive, hora UTC):
- `pesquisa/resultados_d39/sha256_drive/sha256_redes_D39_20261220T225620Z.csv`: 8.263 arquivos das 7 redes menores; SHA-256 do CSV no repositório `84c7b2dbde9a925c80b137c903c1a5c07692fa12fcabcaccc6f21a5679718b3e`. Este CSV não é exatamente o que saiu do Colab (SHA-256 `8781b196ae37ec714347dc33077f4857a7afa614c17cbf12b751a8169ebeca32`): a coluna `id_no_drive` ficou em branco nas 3 linhas do BSRN, porque o repositório é público e a redistribuição dos dados do BSRN é proibida; o resto do arquivo é igual, e o SHA-256 da lista do BSRN não muda (ele não usa o id).
- `pesquisa/resultados_d39/sha256_drive/sha256_redes_D39_20261220T225929Z.csv`: 1.226 arquivos do GHCNh; SHA-256 do CSV `e5fdde3cb3db412d2931894daff34ca6d407f5346d2a5157ed7caf47253640b4`.

**O que isto não é:** não é a lista congelada da emenda das redes que chegarem depois (PROTOCOLO_D39 l.263-265) [Nota de 20/12/2026, sem apagar texto: a lista foi congelada na §5, no commit do nº 197]. Ela continua aberta: falta decidir se o CEMADEN entra antes do congelamento (resposta do pedido esperada até 21/12/2026) e qual versão das telemétricas da ANA entra (`pacotes-2026-12-11` ou `pacotes-2026-12-16`). Estas 8 redes seguem só no Drive, sem cópia numa Release; o SHA-256 fixa o conteúdo de cada arquivo, não guarda o arquivo. Nada foi baixado, rodado na fila ou gravado no Earth Engine.

---

## 5. Lista congelada da fase 1 do D39 (20/12/2026; PROTOCOLO_D39 l.263-265)
**Situação: CONGELADA em 20/12/2026 (Brasília), antes do primeiro disparo da fase 1** (a grade do D39 não rodou, só as medidas declaradas na regra 5, PROTOCOLO_D39 l.306 e l.581; a rede guardada não foi sorteada). Rede de estações, ou arquivo dessas redes, que não está nesta lista não entra nesta execução: entra pela rodada nova da Emenda das redes que chegarem depois (l.266-271). O CHIRPS (PS-1), as listas mensais da VZ-1, os modelos de relevo (RP-1, AE-1) e as grades lidas no Earth Engine não entram nesta lista, não são barrados por ela e seguem as suas próprias regras.

**Palavras do responsável (20/12/2026, 23:51:30 UTC, 20h51 de Brasília):** "Pode, só texto, no validacoes-2, num commit só, com revisão do decisor-sab antes e conferência no GitHub: (1) registrar no topo do registro/SAB_V2_DECISOES.md as minhas decisões: o CEMADEN não entra na lista congelada da fase 1 do D39 e entra depois pela rodada nova, como na escolha 5-a de 15/12/2026; as telemétricas da ANA entram pela Release pacotes-2026-12-11; as automáticas do INMET de 2026 entram pelo ZIP do Drive até 30/11/2026; (2) congelar no pesquisa/resultados_d39/FONTES.md a lista das redes e arquivos da fase 1 com o SHA-256 de cada um (PROTOCOLO_D39 l.263-265); (3) atualizar o registro/CONTINUAR_AQUI.md e pôr no registro/DIARIO_SAB.md o 02a2ad4 na Parte 1 e a linha nº 197. Sem mudar o protocolo nem código, sem baixar nada, sem fila e sem Earth Engine."

**Decisões do responsável que fixam a lista** (topo do `registro/SAB_V2_DECISOES.md`, mesma data): o CEMADEN não entra e vem depois pela rodada nova, como na escolha 5-a de 15/12/2026; as telemétricas da ANA entram pela Release `pacotes-2026-12-11` (a `pacotes-2026-12-16` só tem extrações do `SAB_SIM/V19R`, sem medição); as automáticas do INMET de 2026 entram pelo ZIP do Drive até 30/11/2026, no lugar do `INMET_automaticas_2026.zip` da Release `bruto-inmet` (até 31/10/2026), que fica fora. Esclarecimento da decisão do CEMADEN, palavras do responsável de 21/12/2026 00:03:51 UTC (20/12, 21h03 de Brasília): "Pode, no mesmo commit do nº 197: os 133 postos do CEMADEN que já estão na série da Hidroweb ficam na lista congelada, como as estaduais hospedadas nela; fica fora e entra pela rodada nova só o CEMADEN do pedido 01217.009278/2026-17. A lista não muda. Registrar isso no SAB_V2_DECISOES.md, no FONTES.md §5 e na nº 197, com nova revisão do decisor-sab e conferência no GitHub." Na lista, esses 133 postos (responsável CEMADEN no `pesquisa/dados/d17/inventario.csv`; 96.123 bytes nos 133 `.npz`) estão dentro dos 10.408 da ANA Hidroweb.

**Quais redes:** as redes que já estavam no repositório (Releases) ou no Drive (escolha 5-a, com a escolha 8A; `FALTA_PARA_RODAR_2026-12-13.md` l.21-35). São 12 linhas de 11 fontes (as automáticas do INMET em 2 linhas); o NASA POWER (produto de modelo) e o BR-DWGD (feito das mesmas estações do INMET e da ANA) entram como arquivos guardados, não como redes de estações. Esta lista não decide o papel de cada fonte (grade, verdade independente, comparação por célula): isso segue o D38 (emenda 5, item 3.3), o D39 e as escolhas 7A e 8A, sem mudança.

**Arquivo da lista:** `pesquisa/resultados_d39/LISTA_CONGELADA_FASE1_D39.csv.gz` (gzip sem data; colunas `rede`, `guardado_em`, `pacote`, `arquivo`, `bytes`, `sha256`, `fonte_do_sha256`; 25.120 arquivos, um por linha, em 12 linhas de rede). SHA-256 do `.csv.gz`: `6421dae441353a3b90e1219dfa440027bff0f07a4e080ed09cd2ede6529a0728`; SHA-256 do CSV descompactado: `de7151000542b37706c6765cf8862e0d1ad0d6b9b786342afa3a5379ac00d326`. Sem ids do Drive.

| Rede | Guardada em | Arquivos | Bytes | SHA-256 da lista |
|---|---|---|---|---|
| INMET convencionais (BDMEP) | Release `bruto-inmet`, `INMET_BDMEP_convencionais.zip` | 1 | 92.348.663 | `76e65175733886dbe24aafd8690de6a91a813beda83d821e7699eec789fbd46d` |
| INMET automáticas 2000–2025 | Release `bruto-inmet`, `INMET_automaticas_2000.zip` a `_2025.zip` | 26 | 1.857.001.958 | `e774feb181b9967f6ca2f7cf7acd09211b7ea0922af05e345950b06bd462de41` |
| INMET automáticas 2026 até 30/11 | Drive, `2026 até 30-11-2026.zip` | 1 | 90.261.887 | `a0ef153268db9c52433b395d6c60a2cee942c24b8da18d2581891bae7b61c88a` |
| ANA Hidroweb (pluviômetros) | Release `pacotes-2026-12-07`, `d17_2026-12-07.tar.gz`, membros `d17/postos/*.npz` | 10.408 | 75.181.857 | `d64699db3b6747e3ccdcf6083571d63869aba668056a2346e05eef25ef767413` |
| ANA telemétricas 2026 | Release `pacotes-2026-12-11`, `v19r_2026-12-11.tar.gz`, membros `v19r/ana_t/*` e `v19r/ana_lista.csv` | 5.196 | 16.428.680 | `03e0e54e2b676c07a925efe8644aa2e8c53b5d9a454352a4d3a8f4ff20e7231d` |
| GHCN-Daily | Drive, pasta `ghcnd` | 5.990 | 221.547.089 | `c47670d39aec58eabc1de3e81188dc29297d7e902d481b697d1d6d9588cf43ec` |
| GHCNh | Drive, pasta `ghcnh` | 1.226 | 53.354.368.091 | `992ec59173e1b35874e79102c9d0454d9554d35097c5d5e98ff69f5d6bf528d1` |
| SONDA | Drive, pasta `sonda` | 161 | 1.095.518.003 | `a1df5423e7663a4265c0ab785e9c6eaaa961a7e3116f8812b852dd6997dfc610` |
| BSRN (FLO, SMS, PTR) | Drive, 3 ZIPs na raiz | 3 | 324.640.947 | `7b551f8345944618c333d1d543f3d816df53031a6e13083e1ceaab7db12d7a92` |
| Torres LBA | Drive, pasta `fluxo`, sem o `cookies.txt` | 38 | 2.164.345.955 | `3c423c07caf78c05ed892e578b4c82de045717c57c54b6db3fb3342e1e388b36` |
| BR-DWGD (estações) | Drive, pasta `brdwgd` | 7 | 1.894.864.631 | `74c6cb3f6bdbd0df42fa589f48e19d0125696b89d5c6e14478e6d19dbd24d643` |
| NASA POWER | Drive, pasta `nasa_power` | 2.063 | 6.474.092.580 | `bdefaa8ce6f4ef84b299dabc55e65fe1f51785df1167aeeb3b4b69f39a16e77a` |

**De onde vem cada SHA-256:** INMET da Release `bruto-inmet`: `pesquisa/rastro/manifesto_inmet.jsonl` (l.1-26 e l.28), conferido em 20/12/2026 contra o `digest` que o GitHub dá para cada asset da Release (28 de 28 iguais). ANA: `pesquisa/rastro/pacotes_2026-12-07_arquivos.csv.gz` e `pacotes_2026-12-11_arquivos.csv.gz` (SHA-256 de cada membro do pacote); SHA-256 dos pacotes, iguais ao `digest` do GitHub: `d17_2026-12-07.tar.gz` `05c55ebdcaa0e43a245d982d8c4df3938a00c6bc72e1b4c3895810a618e73d36` e `v19r_2026-12-11.tar.gz` `f35dc410c2bca24c1b095db3efac9d3c0b44b58ce8e6e4c11ae62cae695cbe9e`. Drive: `sha256Checksum` do próprio Drive (§4 e os 2 CSVs de `sha256_drive/`). O "SHA-256 da lista" segue a regra da §4 (`<sha256>  <caminho>` por linha, em ordem dos bytes UTF-8 do caminho).

**Fica fora desta execução:** do pacote `d17`, o que não é série de posto (`d17/sab`, `d17/era5`, `d17/d17_posto_mes.pkl`, `d17/sem_dados.txt`); do pacote `v19r`, o que não é a telemetria baixada (`v19r/ext`, `v19r/ana_p.csv.gz`, `v19r/chirps.json`, `v19r/pontos.csv`); o `INMET_automaticas_2026.zip` da Release; o que está no Drive e não é das 8 redes da §4 (o `BDMEP.zip` das automáticas diárias, o ZIP de 2026 até 31/10 e as cópias anuais dos ZIPs das automáticas); a vazão (§1.5), que não entra na grade da fase 1; e, pela rodada nova, o CEMADEN do pedido 01217.009278/2026-17 (os 133 postos do CEMADEN que já estão na Hidroweb ficam), as estaduais fora da Hidroweb, o SGB/CPRM, a Embrapa Agritempo, o Simepar, o LABREN, o AmeriFlux/FLUXNET, a REDEMET e qualquer dado depois das datas acima (por exemplo, as automáticas e a telemetria de dezembro).

**O que isto não é:** não aprova o D39 (B14), não sorteia a rede guardada (RG-4, semente 20261219), não aplica o §2b.2 nem cria o `REPROVADOS.csv`. Nada foi baixado, rodado na fila ou gravado no Earth Engine; o protocolo e o código não mudaram.

## 6. Cadastros fora da lista congelada (21/12/2026)
**Decisão do responsável de 21/12/2026 20:37:43 UTC, item (A), escolha (5)** (topo do `registro/SAB_V2_DECISOES.md`): o cadastro da ANA convencional vem do inventário da Hidroweb, que não está na lista congelada (§5). A leitura confere o SHA-256 antes de ler (`cadastros_fora_da_lista` do `pesquisa/sab_v2/leitura_d39.py`).

| Rede | Arquivo | Bytes | Linhas | SHA-256 | Guardado em |
|---|---|---|---|---|---|
| ANA convencional (Hidroweb) | `pesquisa/dados/d17/inventario.csv` | 1.659.759 | 20.848 (cabeçalho e 20.847 postos) | `8dd8750244238e16fa71d6cdbfb87743ebb83a265edc2c311660ca3a0c72f680` | este repositório, commit 0741651 (17/12/2026) |

Colunas: código, UF, região, latitude, longitude, responsável, operadora, início, fim, candidato, coluna e linha; sem altitude (§1.3). A lista congelada (§5) não muda.

## 7. Cadastro do GHCN-Daily e divisa do país: arquivos baixados pelo Colab (21/12/2026)
Baixados pelo responsável numa célula do Colab (item (G) do bloco aprovado em 21/12/2026 20:37:43 UTC), porque a rede desta sessão recusa `www.ncei.noaa.gov` e `geoftp.ibge.gov.br`. Guardados no Drive da conta do Colab do responsável, pasta `MyDrive/SAB_downloads_D39`; não estão no repositório nem na lista congelada (§5), que não muda. O uso de cada um (cadastro do GHCN-Daily na leitura, escolha 6; divisa do país no §2b.2, escolha 18) segue com "pode" próprio. [nota de 21/12/2026: o uso dos dois foi decidido em 21/12, escolhas (c) e (d), commit 9bfc88d, e (D1), commit 095c6d9; nesta linha, o texto anterior fica como histórico]

| Arquivo | Endereço | Bytes | SHA-256 | Conteúdo | Baixado em |
|---|---|---|---|---|---|
| `ghcnd-stations.txt` (NOAA, lista de estações do GHCN-Daily) | https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt | 11.441.526 | `c0269123866a93632092b211a78aa8263a48ebcf8636e361b80351d1b6822056` | 133.041 linhas | 21/12/2026 20:55 UTC |
| `BR_Pais_2024.zip` (IBGE, malha do país de 2024) | https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/municipio_2024/Brasil/BR_Pais_2024.zip | 7.000.265 | `e84c4d4ab199e646b5a180e0f5b7a991fe4c3d424dff8ae3dcf4495992c128d5` | membros: `BR_Pais_2024.cpg` (5 bytes), `.dbf` (121), `.prj` (151), `.shp` (9.676.932), `.shx` (108) | 21/12/2026 20:55 UTC |

Fonte destes números: o RESUMO da célula, colado pelo responsável na conversa em 21/12/2026 20:56:45 UTC (17h56 de Brasília). Os arquivos não foram abertos nesta sessão.

**Correção de citação (21/12/2026, pedida pelo responsável às 22:59:19 UTC, item (1)):** o `ghcnd-stations.txt` está, sim, na lista congelada (§5): é a linha `ghcnd/ghcnd-stations.txt` da rede GHCN-Daily (Drive, pasta "SAB INMET"), com 11.441.526 bytes e o mesmo SHA-256 `c0269123…2056` (fonte `sha256_redes_D39_20261220T225620Z.csv`); as 5.990 linhas do GHCN-Daily da lista são 5.989 séries e esse arquivo. No texto acima ("não estão no repositório nem na lista congelada"), a parte "nem na lista congelada" vale só para o `BR_Pais_2024.zip`; no repositório não está nenhum dos dois. O arquivo baixado pelo Colab e o da lista são o mesmo arquivo (mesmo SHA-256); a lista congelada não muda, e a escolha (c) de 21/12 ("cadastro do GHCN-Daily fora da lista congelada") segue valendo como cadastro: o arquivo é usado como cadastro, não como série.

**[Nota de 24/12/2026, nº 420: malha de estados do IBGE (BR_UF_2024)]** Autorização do responsável (24/12/2026, 17:56:39 UTC, 14h56 de Brasília): "Trouxe a malha de estados do IBGE (BR_UF_2024.zip) antes da primeira ida. Pode, só texto, num commit só no validacoes-2, com conferência no GitHub: conferir o arquivo, registrar o SHA-256 dele no FONTES.md e anotar que ele chegou antes da primeira ida com dado real, como diz a RX-1 (nº 412). Sem fila, sem Earth Engine, nada na main. Não é o meu "pode gravar" do V2."
- `BR_UF_2024.zip` (IBGE, malha dos estados de 2024), 14.674.008 bytes, SHA-256 `be61a1e11bf86b265098b5a0b02eb836237421ad73354b1f0892fb6be4598866`. Anexado por ele nesta conversa; a origem é o mesmo geoftp do IBGE da linha do `BR_Pais_2024.zip` (endereço terminado em `municipio_2024/Brasil/BR_UF_2024.zip`), e o endereço não foi conferido daqui.
- Conferido, só lendo o arquivo: `BR_UF_2024.cpg` (5 bytes), `.dbf` (2.688), `.prj` (151), `.shp` (19.990.852) e `.shx` (316); SIRGAS 2000 em graus; 27 registros com as 27 siglas das unidades da federação, lidos pelo `ler_malha` do `mascara_d39.py`; longitude de −73,99 a −28,85 e latitude de −33,75 a 5,27.
- **Chegou antes da primeira ida com dado real** (RX-1, nº 412): a região de cada pixel passa a ser a do estado em que o centro dele cai. Quem roda a grade informa `antes_da_primeira_ida: True`.
- O arquivo não vai ao repositório; a cópia está nos arquivos do projeto e com ele.

## 8. Artigos do BR-DWGD (PDFs trazidos pelo responsável em 21/12/2026)
Registrados pelo "pode" do responsável de 21/12/2026 23:25:00 UTC (20h25 de Brasília): "Pode, no validacoes-2, só texto, com revisão do decisor-sab antes e commit próprio conferido no GitHub: registrar no FONTES.md e no diário os três arquivos do BR-DWGD que mandei em 21/12 (Xavier et al. 2015, Xavier et al. 2022 e o suplemento do 2022), com a citação, o DOI, o SHA-256 de cada PDF e um resumo, em palavras próprias, do que o SAB usa de cada um. Os PDFs não entram no repositório." Os PDFs ficam com o responsável (direito da editora; este repositório é público). O resumo é em palavras próprias; o detalhe por variável já estava em `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`, e as escolhas, no `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`: nada aqui muda regra.

| Arquivo | Citação | DOI | Páginas do PDF; bytes | SHA-256 |
|---|---|---|---|---|
| `Xavier_2015_IJC_joc4518.pdf` | Xavier, A. C.; King, C. W.; Scanlon, B. R. Daily gridded meteorological variables in Brazil (1980–2013). *International Journal of Climatology*, v. 36, n. 6, p. 2644–2659, 2016 (publicado on-line em 08/10/2015; por isso o SAB o cita ora como 2015, ora como 2016) | 10.1002/joc.4518 | 16; 6.223.327 | `849d366f0643f73bc42f8584e3d6d891414d5bf1b2cf119292a679d8e4def232` |
| `Xavier_2022_IJC_joc7731.pdf` | Xavier, A. C.; Scanlon, B. R.; King, C. W.; Alves, A. I. New improved Brazilian daily weather gridded data (1961–2020). *International Journal of Climatology*, v. 42, n. 16, p. 8390–8404, 2022 (o PDF é a versão on-line, com páginas 1 a 15; volume, número e páginas vêm do `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md` e da `AUDITORIA_TOTAL_SAB.md`, não do PDF) | 10.1002/joc.7731 | 15; 4.954.994 | `70077b99dcac56e0f4ce5cc23ddba2adf43154211dc7f9ee58c302a4b1a9b5da` |
| `Xavier_2022_IJC_joc7731_suplemento.pdf` | Material suplementar do artigo de 2022, datado de 02/05/2022 | o do artigo: 10.1002/joc.7731 | 22; 3.824.317 | `d661e9cf19439676e24ce2e83670356836f040a14f1778ffa35563708a2661fd` |

**O que o SAB usa do artigo de 2015 (base 1980–2013, 0,25°; 3.625 pluviômetros e 735 estações):**
- a fórmula do ADW (distância e ângulo) e a do IDW com expoente 2, com as 5 estações mais próximas, e os números do decaimento e do expoente por variável: é a base da referência da IN-2 (D39 l.598, com a AW-1, a CD-1 e a ME-1, l.618-622) e do concorrente ADW com altitude na temperatura mínima do ar (DT-1, l.624);
- os limites simples de aceitação dos dados (Tabela 2) e a homogeneidade só visual, sem teste na precipitação: o SAB os toma como ponto de comparação do seu controle de qualidade, que tem regras próprias;
- a validação cruzada que deixa uma estação de fora, que o D39 também faz (l.118), ao lado da de blocos de 1°. Os dois indicadores por célula do autor (quantas estações e a distância à mais próxima) só estão previstos no item D3 do `pesquisa/PROTOCOLO_ANALISE_DECISIVA.md` (l.36-42); o D39 não os mede.

**O que o SAB usa do artigo de 2022 (base 01/01/1961 a 31/07/2020, 0,1°; 11.473 pluviômetros e 1.252 estações, das quais 642 manuais e 610 automáticas):**
- o método escolhido por variável: ADW na precipitação, na radiação solar, na umidade relativa do ar e na velocidade do vento a 2 m; IDW com ajuste pela altitude nas temperaturas máxima e mínima do ar (seções 3.3.3 e 3.4). É a referência contra a qual os outros interpoladores concorrem (D39, IN-2, l.598 e l.623);
- o gradiente de 0,0060 °C por metro, tirado de 1.375 pares de estações próximas, e o relevo GMTED2010 a 0,1°;
- as métricas da validação cruzada, para pôr lado a lado com as do SAB. Na precipitação com o ADW: correlação de 0,653, raiz do erro quadrático médio de 8,227 mm e erro médio absoluto de 3,231 mm (Tabela 2; ⚠ o texto da p.5 traz 0,642 e 8,822 mm para a mesma versão, sem explicar); na temperatura máxima do ar com o IDW ajustado: 0,943, 1,557 °C e 1,101 °C;
- como contexto, sem regra: o aviso de que a grade vale pouco onde não há nenhuma estação num raio de 50 km e a densidade muito baixa de pluviômetros na Amazônia entre 1961 e 1980. Ajuda a ver a causa onde a grade própria piorar (D39 §5, passo 1: falta de estações e anos antigos).

**O que o SAB usa do suplemento:**
- a evapotranspiração de referência calculada na grade pela Penman-Monteith da FAO-56, com o fluxo de calor no solo igual a zero, a temperatura média das duas extremas e a pressão de vapor pela umidade relativa média (seção 10): o D39 também a calcula na grade pela FAO-56 (l.28-29). A equação da pressão de vapor de saturação do SAB_V2 (17,27 e 237,3) é decisão própria de 21/12 (diário nº 202); o suplemento não escreve esses coeficientes;
- a janela do dia das automáticas (precipitação de 10 a 10 UTC; as outras de 0 a 24 UTC), base da escolha 1 do D39 (l.386-388);
- a validação cruzada da radiação solar, da umidade relativa do ar e da velocidade do vento a 2 m (Tabelas S2 a S4): correlação de 0,873, 0,858 e 0,534, e raiz do erro quadrático médio de 2,821 MJ m⁻² d⁻¹, 6,971 pontos percentuais e 0,897 m/s. A velocidade do vento tem a menor correlação da base do autor;
- só para consulta: o padrão de nome dos arquivos NetCDF (da v 3.0) e o fluxo de geração (Figura S12).

⚠ O SAB_V1 usa a versão mais nova do autor (v_3.2.4, até 31/12/2025), com 15.116 pluviômetros, mais que os do artigo; os `.npz` das estações (Drive, pasta `brdwgd`, §5) também vão até 31/12/2025. Os números acima são os dos artigos.

## 9. Cópia em Release de duas redes que estavam só no Drive: `pacotes-2026-12-22` (item (31), 22/12/2026)
Registrada pelo "pode" do responsável de 22/12/2026 17:19:41 UTC (14h19 de Brasília): "Pode, só texto, no validacoes-2, num commit só, com revisão do decisor-sab antes e conferência no GitHub: registrar no pesquisa/resultados_d39/FONTES.md, no topo do SAB_V2_DECISOES e no diário a Release pacotes-2026-12-22 (item (31)), com os três arquivos, o tamanho e o SHA-256 de cada um, conferidos contra o que o GitHub mostra. A lista congelada, o protocolo e o código não mudam; sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

Release `pacotes-2026-12-22` do `sab-pedidos`, publicada em 22/12/2026 17:14:23 UTC (marca no commit `134ece3`), pela célula do Colab que o responsável rodou (cópia de duas das redes da §5 que estavam só no Drive, as automáticas do INMET de 2026 até 30/11 e o GHCN-Daily; as outras redes do Drive não entraram; decisão R-2 b de 22/12/2026 11:16:35 UTC e item (C) de 14:17:25 UTC).

| Arquivo da Release | Bytes | SHA-256 |
|---|---|---|
| `redes_drive_2026-12-22.tar.gz` | 259.806.444 | `18f2f93b26f5b964a99e79d252cb670926fa6ce49c162c258945fca3db1485b6` |
| `MANIFESTO_redes_drive_2026-12-22.csv` | 646.827 | `2ef5a84f35fd11fb3fd7b27e6f72d8419a77abe73bddee09aa884626f269b42e` |
| `CITACAO_redes_drive_2026-12-22.txt` | 1.565 | `0377cc37cbd7c4b84a5a9088c06e3bdd702287c6bff98d0b57b1fa7b3f52c361` |

**Conferido em 22/12/2026, só leitura, baixando os três arquivos:** tamanho e SHA-256 iguais ao `digest` que o GitHub mostra e ao resumo da célula; o manifesto é igual, linha por linha (nome, rede, bytes e SHA-256), às linhas das duas redes na lista congelada (`LISTA_CONGELADA_FASE1_D39.csv.gz`, commit `29c1136`, SHA-256 `6421dae441353a3b…`); os 5.991 membros do pacote têm os nomes, os tamanhos e os SHA-256 do manifesto: INMET automáticas 2026 até 30/11 (1 arquivo, 90.261.887 bytes) e GHCN-Daily (5.990 arquivos, 221.547.089 bytes). Nenhum arquivo do BR-DWGD entrou (o ZIP do INMET tem uma estação chamada "Porto Xavier", que não é o BR-DWGD).

**Não muda:** a lista congelada da §5 (a origem continua sendo o Drive), o protocolo e o código. Nada aqui é o "pode gravar" do V2.

## 10. Autorização do CHC para baixar as listas de estações do CHIRPS (VZ-1; 22/12/2026)
Registrada pelo "pode" do responsável de 22/12/2026, 18:51:46 UTC, 15h51 de Brasília: "CHIRPS, autorização do CHC. Pode, só texto, no validacoes-2, num commit só, com revisão do decisor-sab antes e conferência no GitHub: registrar no pesquisa/resultados_d39/FONTES.md, no topo do SAB_V2_DECISOES e no diário a autorização do CHC de 22/12/2026 (e-mail de Will Turner, 18:11 UTC, 15h11 de Brasília) para baixar por rsync as listas mensais de estações do CHIRPS v2.0 e v3.0, citando Funk et al. (2015), e o artigo do CHIRPS3 se usar a v3.0, com o caminho novo CHIRPS/v2.0/. Sem código, sem fila e sem Earth Engine. Não é o meu "pode gravar" do V2."

- **Pedido:** e-mail do responsável ao chc-help@geog.ucsb.edu, 22/12/2026, 17:41 UTC, para baixar uma vez, com um script, um pedido por vez, as listas mensais de estações (global.stationsUsed e extra.stationsUsed), perguntando também se valia para a v3.0.
- **Resposta:** Will Turner (Climate Hazards Center, UC Santa Barbara), 22/12/2026, 18:11 UTC, com cópia para chc-help: "You may download these station lists. Please cite Funk et al. (2015), and the CHIRPS3 paper if you use the v3.0 lists." Sobre a v3.0: "Does this cover v3.0? -- Yes."
- **Como o e-mail indica baixar** ("The easiest way is rsync"): `data.chc.ucsb.edu::chc/products/CHIRPS/v2.0/diagnostics/list_of_stations_used/monthly/` e `data.chc.ucsb.edu::chc/products/CHIRPS/v3.0/diagnostics/list_of_stations_used/monthly/`. O caminho antigo da v2 (`CHIRPS-2.0/`) mudou para `CHIRPS/v2.0/`. Os arquivos da v3.0 têm ".v3." no nome.
- **Sobre o futuro:** o CHC diz que vai manter uma versão arquivada do CHIRPS v2, que pode ser reorganizada, e que as listas do v2 não mudam depois do fim da produção.
- **Citação pedida:** Funk, C. et al. (2015), The climate hazards infrared precipitation with stations: a new environmental record for monitoring extremes, Scientific Data 2, 150066, https://doi.org/10.1038/sdata.2015.66. Se usar a v3.0: Funk, C. et al. (2026), The Climate Hazards Center Infrared Precipitation with Stations, version 3, Scientific Data, https://doi.org/10.1038/s41597-026-07096-4.
- A autorização vale para essas listas. O robots.txt do site continua recusando leitura automática do resto (rascunho dos limites, l.445), e nada mais se baixa dele sem outra autorização.
- Este registro não traz arquivo nenhum: os arquivos baixados, o meio usado e os SHA-256 (VZ-1) entram noutro registro, com "pode" próprio.

**Não muda:** a lista congelada da §5, o protocolo (PS-1 e VZ-1) e o código. Nada aqui é o "pode gravar" do V2.

**Registro do download (23/12/2026, ficha da VZ-1).** Pelo "pode" do responsável de 23/12/2026, 04:33:25 UTC, 01h33 de Brasília: "CHIRPS, resultado do download. Pode, só texto, no validacoes-2, num commit só, com revisão do decisor-sab antes e conferência no GitHub: registrar no §10 do pesquisa/resultados_d39/FONTES.md (ficha da VZ-1), no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI, antes do primeiro disparo, que as listas mensais de estações do CHIRPS v2.0 foram baixadas por https, um pedido por vez, de 22/12/2026 18:55 a 23/12/2026 03:30 UTC, porque o rsync sugerido pelo CHC não conectou. O e-mail de 22/12 diz "You may download these station lists" e apresenta o rsync como "the easiest way"; não cita o https, e entender que ele está coberto é leitura do projeto. O robots.txt do site recusa leitura automática, e a autorização vale só para essas listas. O site respondeu HTTP 429 na primeira tentativa, a 1 pedido por segundo; as rodadas seguintes foram a 1 pedido a cada 30 s ou mais, com outro 429 perto do fim, respeitado com espera de 5 minutos. São 682 arquivos, 551 global de 1981-01 a 2026-11 e 131 extra de 2016-01 a 2026-11, todos legíveis; MANIFESTO_LISTAS_CHC.csv, no meu Drive, pasta SAB_CHIRPS, SHA-256 ebfd0e88c8d74d097d80592281989113fa474df6a6136a9258e443b115d2bd19, e o conjunto a346e2d7d30870cffc01aa0365efa385c083096874332de1e87c40b3d6a5f48f; citar Funk et al. (2015); a v3.0 não foi baixada. Apontar como pendentes, sem decidir: a data da última imagem do CHIRPS (PS-1), a precisão das coordenadas e o uso das listas global e extra juntas. No mesmo commit, pôr na Parte 1 do diário o hash do nº 324. Os arquivos não vão para o GitHub. Sem código, sem fila e sem Earth Engine; não é o meu "pode gravar" do V2."

Conferido no Drive e no manifesto antes do registro: 682 listas na pasta SAB_CHIRPS (551 global sem mês faltando, 131 extra), todas legíveis e sem linha sem coordenada; 46 listas extra sem estação na janela do SAB, nenhuma global. **Pendentes, sem decisão:** a data da última imagem do CHIRPS (PS-1), a precisão das coordenadas das listas e o uso das listas global e extra juntas. Guardar a célula usada é opcional e pede outro "pode".

**[Nota de 23/12/2026, decidido pela recomendação (rever), LP-N]** As listas não são publicadas, nem inteiras nem em parte: a autorização do CHC fala em baixar, não em republicar. Elas ficam no Drive do responsável, e a rodada recebe só as marcas prontas (rede, estação, ano e mês), feitas numa célula do Colab com o código do repositório. A nota inteira está no fim do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md. Autorização: modo automático do responsável (23/12/2026, 21:27:51 UTC, 18h27 de Brasília; texto inteiro no registro/SAB_V2_DECISOES.md, nº 369).

**[Nota de 24/12/2026, nº 427: primeira ida da fase 1 e marcas da VZ-1, publicadas]** Autorização do responsável (24/12/2026, 19:58:10 UTC, 16h58 de Brasília): "Pode, num commit só no validacoes-2, com revisão do decisor-sab antes e conferência no GitHub: publicar em pesquisa/resultados_d39/ (1) o MARCAS_CHIRPS.csv, descompactado do .csv.gz que anexei, porque o programa lê o CSV aberto (89,6 MB, SHA-256 a2c27ffdd5106d044115dcff8511b70b5c6493f5c619a9d7b2be6266dfd9eaef); (2) a ficha MARCAS_CHIRPS.json que a célula gravou no meu Drive; (3) o resumo da primeira ida (run 51639503012), com o nome RESUMO_RODADA_1a_ida_51639503012.json, que passa a ficar permanente. No mesmo commit, registrar a primeira ida e as marcas no FONTES (§10, citando Funk et al. 2015), no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI (linhas 3 e 4 da lista única como feitas, e nota no "Nada rodou com dado real"), anotando: que eu mesmo rodei a célula, com as listas em listas/v2.0; o SHA-256 do cadastro; e por que o SHA-256 do conjunto das listas na ficha é diferente do que está no FONTES (a conta é outra). Antes do commit, conferir, só lendo o manifesto no meu Drive, que as listas usadas são as 682 do download; se não bater, parar e me mostrar. As listas do CHIRPS não vão ao GitHub. Sem apagar texto, sem mudar código, sem tocar no PEDIDO.json, sem fila, sem Earth Engine, nada na main. Não vale para a segunda ida. Não é o meu "pode gravar" do V2."

- **Primeira ida** (run 51639503012, workflow `fase1_d39.yml`, commit c9ca80df, nº 421): sucesso, 24/12/2026, 18:00:18 a 18:57:55 UTC (15h00 a 15h58 de Brasília). Parou no cadastro, a única parada, a prevista. 110 partes, 39,0 min de cálculo somado, pico de memória de 3.906 MB. Python 3.12.16 e numpy 2.3.5. Sem Earth Engine.
- **Cadastro** (`CADASTRO_PRECIPITACAO.csv`, não publicado neste commit), SHA-256 `25a7e871c2cfd00b2a422c4c1170f805917daac31b1ca43645b8209ac0b3b2b8`: 15.138 estações de precipitação (ANA convencional 10.373, GHCN-Daily 3.531, INMET automática 647, INMET convencional 587), nenhuma sem coordenada. Da rodada: 3.046 estações só com dado depois de 31/12/2025 e 17 com o clima lido fora do próprio pixel.
- **Resumo da rodada:** `RESUMO_RODADA_1a_ida_51639503012.json`, SHA-256 `77a2bef104271de0f2cca668e51f088e0394e89b5a6b245b735c077aa00f0ac6`. O artefato do GitHub vence em 24/03/2027; este arquivo fica.
- **Célula das marcas:** quem rodou foi o responsável, no Colab, em 24/12/2026 (arquivos gravados no Drive dele às 19:34:58 UTC, 16h34 de Brasília), com o commit c9ca80df, a data final 31/12/2025 e `LISTAS` apontando para `SAB_CHIRPS/listas/v2.0`. A célula do repositório aponta para `listas/`, onde só está a subpasta `v2.0`: a primeira tentativa parou com "nenhuma lista do CHIRPS", sem gravar nada. Só essa linha e o commit mudaram. Corrigir a célula do repositório é código e pede outro "pode".
- **Marcas:** `MARCAS_CHIRPS.csv`, 89.635.728 bytes, SHA-256 `a2c27ffdd5106d044115dcff8511b70b5c6493f5c619a9d7b2be6266dfd9eaef`, e a ficha `MARCAS_CHIRPS.json`, SHA-256 `4286ca4a332582d8c27296c594c95f865348729d19197220ff2e523b25737244`. 2.840.028 marcas (estação e mês) de 8.174.520 possíveis (15.138 estações × 540 meses, 34,7%; contam os meses com e sem dado), de 1981-01 a 2025-12, em 12.109 estações (ANA convencional 8.164, GHCN-Daily 2.966, INMET automática 582, INMET convencional 397). Nenhum mês sem lista legível.
- **As listas usadas são as do download:** o `MANIFESTO_LISTAS_CHC.csv` do Drive dele, lido em 24/12/2026, tem o SHA-256 `ebfd0e88…` registrado acima e 682 arquivos (551 global e 131 extra, v2.0). A conta da ficha (uma linha "nome,SHA-256" por arquivo, `sha_das_listas`) feita sobre o manifesto dá `58c9e4080626d7bf1e3eabe8b66522d2078fa129deeb6065b246ea10d7f3d449`, o mesmo da ficha; a conta registrada acima (uma linha "SHA-256  nome", `celula_chirps_vz1.py`, sem quebra de linha no fim) dá `a346e2d7…`. São os mesmos arquivos; só a fórmula é outra.
- **O que se publica (LP-N, itens 2, 4 e 5):** só a rede, a estação, o ano e o mês das nossas estações; nenhuma lista do CHIRPS, inteira ou em parte, vai ao GitHub. A marca é resultado nosso: diz que há uma estação do CHIRPS a até 1 km (ou na célula de arredondamento). Isso é leitura do projeto, não resposta do CHC. Citar: Funk, C., Peterson, P., Landsfeld, M., Pedreros, D., Verdin, J., Shukla, S., Husak, G., Rowland, J., Harrison, L., Hoell, A., & Michaelsen, J. (2015). The climate hazards infrared precipitation with stations: a new environmental record for monitoring extremes. Scientific Data, 2, 150066. https://doi.org/10.1038/sdata.2015.66

## 11. Arquivo das altitudes SRTM das estações: `ALTITUDE_SRTM_estacoes.csv`
Registrado pelo "pode" do responsável de 22/12/2026, 23:32:41 UTC, 20h32 de Brasília (nº 317 do diário).

- Arquivo: `ALTITUDE_SRTM_estacoes.csv`, no Drive do responsável (pasta `SAB_D39_altitude`), 3.457.072 bytes, SHA-256 `c23ab2cca6e943ad7aa483c7a626535477ccf781c8fa23ce7453f250ee661277`.
- 37.092 linhas: 22.922 do cadastro do sorteio e 14.170 postos de precipitação do BR-DWGD. Situações: 20.150 confere; 13.322 altitude do modelo; 3.616 altitude não verificada; 4 sem SRTM.
- Feito pela célula do nº 237, `pesquisa/colab/celula_altitude_srtm.py` (só leitura no Earth Engine, `USGS/SRTMGL1_003`), rodada pelo responsável em 22/12/2026.
- Fica fora do repositório e fora da lista congelada, que não muda. As regras ALT-1A, ALT-2A e ALT-3A foram escolhidas depois de vistas estas altitudes.

**[Nota de 23/12/2026, decidido pela recomendação (rever), AL-F; modo automático do responsável, 23/12/2026, 21:27:51 UTC, 18h27 de Brasília, texto inteiro no registro/SAB_V2_DECISOES.md, nº 369]** O ALTITUDE_SRTM_estacoes.csv tem 22.922 linhas do cadastro e 14.170 de postos de precipitação do BR-DWGD, para os quais não foi achada licença. (1) O arquivo inteiro continua só no Drive do responsável e não vai ao repositório nem a uma Release. (2) A fase 1 usa só as 22.922 linhas do cadastro; o leitor ignora as do BR-DWGD e diz quantas ignorou. (3) Se a fila precisar do arquivo, vai um arquivo novo, só com as linhas do cadastro e com SHA-256 próprio; publicar esse arquivo pede "pode" próprio. (4) Na 83490 e na 83615 vale o SRTM do ponto corrigido (463 m e 296 m, lidos nos postos 1841014 e 2052001), e não o do arquivo, que foi lido nos pontos antigos. (5) Código: pesquisa/sab_v2/altitude_srtm_d39.py, com teste_altitude_srtm_d39.py, ligado no programa_fase1_d39.py pela entrada arquivo_srtm.

**[Nota de 24/12/2026, nº 419: arquivo só do cadastro, publicado]** Autorização do responsável (24/12/2026, 17:34:16 UTC, 14h34 de Brasília): "Pode, num commit só no validacoes-2, com conferência no GitHub: publicar em pesquisa/resultados_d39/ALTITUDE_SRTM_cadastro.csv as altitudes do SRTM só das 22.922 estações do cadastro, sem nenhuma linha do BR-DWGD, com SHA-256 76874e39293ca1503851a58089fb630a2c41c99d8865a561b1ef5ec3432605a0, e registrar no FONTES, no topo do SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI. Sem fila, sem Earth Engine, nada na main. Não é o meu "pode gravar" do V2."
- Arquivo: `pesquisa/resultados_d39/ALTITUDE_SRTM_cadastro.csv`, 1.982.658 bytes, 22.922 estações, SHA-256 `76874e39293ca1503851a58089fb630a2c41c99d8865a561b1ef5ec3432605a0`. É o arquivo novo do ponto (3) da AL-F, acima.
- Origem: o `ALTITUDE_SRTM_estacoes.csv` do Drive dele, com o SHA-256 conferido (`c23ab2cc…`), pela função `so_do_cadastro` do `altitude_srtm_d39.py`. Nenhuma linha do BR-DWGD entrou, e nenhum valor mudou.
- Por rede: ANA convencional 10.408; ANA telemétrica 5.195; GHCN-Daily 5.989; INMET automática 704; INMET convencional 626.
- Situações: 9.878 confere; 10.428 altitude do modelo; 2.614 altitude não verificada; 2 sem SRTM (A302 e C891, com altitude no cadastro).
- Na 83490 e na 83615, o arquivo traz a leitura dos pontos antigos; quem lê usa 463 m e 296 m, como diz o ponto (4), acima.
