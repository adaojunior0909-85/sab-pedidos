# D39 §2b.2: controle de admissão, PARTE JÁ FIXADA (parcial, só leitura, 11/12/2026)

**Situação:** cálculo local, fora do repositório; nada foi gravado no repositório, no GitHub Actions nem no Earth Engine (o relatório foi gravado depois no repositório, commit 352af42). Aplicados só os critérios do §2b.2 com limite já fixado: (1) coordenada no Brasil ou a até 50 km da divisa; (2) duplicatas entre fontes; (5) tamanho mínimo para a grade, este **PROVISÓRIO (pré-QC)**, porque o protocolo pede "≥ 1 ano com ≥ 80% dos dias **depois do QC**" e o QC ainda não tem limites. Variável: só precipitação diária.

## 0. Definições escritas antes de olhar as séries (proposta para a emenda dos limites, não decisão)

Antes de escrevê-las vi só o formato de poucas linhas de cada arquivo (cabeçalhos e 2 a 3 registros), nenhuma estatística.

Status: **proposta para a emenda dos limites**, não decisão. Leitura operacional do executor para os pontos do §2b.2
que o protocolo deixa sem número.

1. Dias em comum de um par: dias em que as DUAS séries têm precipitação diária presente (dia a dia, mesma data
   nominal, defasagem 0).
2. Mínimo de dias em comum para decidir um par: **365**. Com menos de 365 o par não é decidido nem por r nem por
   "idênticos": fica **inconclusivo**.
3. r: correlação de Pearson da precipitação diária nos dias em comum (defasagem 0).
4. "Valores idênticos": |diferença| ≤ 0,05 mm em **≥ 99%** dos dias em comum (mesmo mínimo de 365 dias).
5. Decisão de um par a ≤ 1 km: n < 365 → inconclusivo; idênticos → duplicata (idênticos); senão r ≥ 0,99 →
   duplicata (r); senão → não duplicata (para ANA convencional × telemétrica: "co-localizado, instrumentos
   diferentes").
6. Dia com dado (para o tamanho mínimo): precipitação presente, sem nenhum controle de qualidade (o QC ainda não tem
   limites). INMET convencional: campo PRECIPITACAO não nulo; INMET automática: coluna de precipitação não vazia no cache do M1
   (dia de 12 a 12 UTC com ≥ 22 horas, regra do próprio cache); ANA convencional: valor ≥ 0 com qualquer status;
   ANA telemétrica: dia presente no JSON (≥ 22 horas, regra do próprio cache).
7. Tamanho mínimo PROVISÓRIO (pré-QC): ≥ 1 ano civil com dias com dado ≥ 80% dos dias do ano civil (≥ 292 em 365,
   ≥ 293 em 366). O denominador é sempre o ano civil inteiro, também em 2026.
8. Distância: haversine, raio 6.371,0 km.
9. Fora do Brasil: distância da coordenada ao limite do país > 50 km.
10. r em defasagem ±1 dia é calculado só como informação; NÃO entra na decisão (a defasagem do §2b.2.3 não tem limite
    fixado).
Fri Dec 11 16:50:22 UTC 2026

## 1. Dados usados

| Fonte | Release / asset | SHA-256 (calculado do arquivo baixado) | O que foi lido |
|---|---|---|---|
| INMET convencionais | `bruto-inmet` / `INMET_BDMEP_convencionais.zip` | `7915d8453fcc4539f935126f4a3ae14714c77da0cad0b978e6573efce034bf1c` | 626 CSVs diários; coordenadas do cabeçalho de cada CSV (iguais às de `pesquisa/resultados_decisiva/d6c/estacoes.csv` nas 626) |
| INMET automáticas | `pacotes-2026-12-11` / `d37_m1_2026-12-11.tar.gz` | `88078375a6ad8b8de7938d989491fabae399d756dbc57afec3e5dc9cf9247c4f` | `d37_m1/estacoes/<ano>.csv.gz`, coluna de precipitação (mm/dia, dia de 12 a 12 UTC com ≥ 22 h, `pesquisa/sab_v2/d37_m1.py` e `d24_automaticas.py:dia_12_12`); coordenadas de `pesquisa/dados/d24/estacoes.csv` (687) |
| ANA convencionais | `pacotes-2026-12-07` / `d17_2026-12-07.tar.gz` | `05c55ebdcaa0e43a245d982d8c4df3938a00c6bc72e1b4c3895810a618e73d36` | `d17/postos/<código>.npz`, `val` em décimos de mm (−1 = sem valor; `d17_postos.py` (D17)); coordenadas e operadora de `pesquisa/dados/d17/inventario.csv` |
| ANA telemétricas | `pacotes-2026-12-11` / `v19r_2026-12-11.tar.gz` | `f35dc410c2bca24c1b095db3efac9d3c0b44b58ce8e6e4c11ae62cae695cbe9e` | `v19r/ana_t/<código>.json` (dia → mm, ≥ 22 h, `pesquisa/cascata/v19r.py:diario_ana`); coordenadas e operadora de `v19r/ana_lista.csv` |

Os quatro SHA-256 batem com os registrados no repositório (`pesquisa/rastro/manifesto_inmet.jsonl` l.28 e `pesquisa/rastro/manifesto_pacotes.jsonl`). Repositório lido no ramo `validacoes-2`, commit `2f635c8`.

**Limite do país:** o limite oficial do IBGE (geoftp.ibge.gov.br, BR_Pais) **não pôde ser baixado**: o endereço foi recusado pela rede desta sessão (HTTP 403 do proxy). Natural Earth **não foi tentado**, porque a regra da rede desta sessão manda não procurar o mesmo dado em outro endereço. Usou-se um limite já existente no repositório: a **máscara dos pixels válidos da grade do SAB a 0,1°** (`pesquisa/dados/capa_mapa_medias.npz`, campo `pr`, 394 × 394, origem −73,9 / 5,4 de `sab_pedido.py:TRANSFORM`; último commit do arquivo `1ea688a`, 10/12/2026). É o domínio continental do SAB, não a divisa oficial. Distância = haversine até o **centro** do pixel válido de borda mais próximo (erro de até ~8 km para mais). Por isso a checagem (1) está **feita de forma aproximada**: a máscara não tem ilhas oceânicas, e a grade termina em −34,5° de longitude.

## 2. Resultado por fonte

| Fonte | No cadastro/arquivo | Com ≥ 1 dia de precipitação | Fora do Brasil > 50 km (reprovadas) | Fora da máscara, pendentes da divisa oficial | Reprovadas por duplicata | Ficam | Ficam com ≥ 1 dia | Ficam e atendem o tamanho mínimo provisório | Ficam e não atendem |
|---|---|---|---|---|---|---|---|---|---|
| INMET convencionais (BDMEP) | 626 | 587 | 0 | 0 | 0 | 626 | 587 | 571 | 55 |
| INMET automáticas (cache M1) | 687 | 684 | 1 | 2 | 0 | 686 | 684 | 597 | 89 |
| ANA convencionais (Hidroweb, D17) | 10408 | 10408 | 0 | 2 | 124 | 10284 | 10284 | 9936 | 348 |
| ANA telemétricas (2026, V19R) | 5195 | 2991 | 0 | 0 | 0 | 5195 | 2991 | 2044 | 3151 |
| **Total** | 16916 | 14670 | 1 | 4 | 124 | 16791 | 14546 | 13148 | 3643 |

"Ficam" inclui as estações sem nenhum dia de precipitação (por exemplo, as telemétricas com JSON vazio) e as pendentes da divisa; elas aparecem na coluna "não atendem" do tamanho mínimo. A lista das que não atendem está em `NAO_ATENDE_TAMANHO_PROVISORIO.csv` (não entram no `REPROVADOS_PARCIAL.csv`, porque o critério ainda é provisório). Nas telemétricas o único ano possível é 2026 (dados até 30/11), com denominador de 365 dias.

### 2.1 Critério 1 (fora do Brasil)

- Reprovada: **1** estação: INMET automática C891 (CRIOSFERA), lat −84,0, lon −79,49, a 5.660 km da máscara e fora da caixa que o próprio repositório usa para o Brasil (lat −34 a 6, lon −74 a −28, `pesquisa/cascata/v19r.py:lista_ana`). Não tem nenhum dia de precipitação no cache.
- **Pendentes** (4, em `PENDENTES_DIVISA.csv`): a mais de 50 km da máscara continental, mas dentro da caixa e com UF brasileira no cadastro. Pelas coordenadas (leitura minha, não de arquivo) são ilhas oceânicas brasileiras: A302 (RN, 0,90 / −29,32; arquipélago de São Pedro e São Paulo), 332000 (PE, operadora INMET, −3,85 / −32,42; Fernando de Noronha), A422 (BA) e 1738001 (BA, operadora MAR), ambas perto de −17,96 / −38,70 (Abrolhos). Nenhuma foi reprovada: a máscara não pode julgá-las; falta a divisa oficial.
- Faixa de incerteza (40 a 60 km): só A422 (51,29 km) e 1738001 (50,63 km), as duas acima.

### 2.2 Critério 2 (duplicatas): pares de fontes a ≤ 1 km

| Par de fontes | Pares a ≤ 1 km | Duplicata por idênticos | Duplicata por r ≥ 0,99 (não idênticos) | Inconclusivos (< 365 dias em comum) | Não duplicata | Duplicata com original "a decidir" | Reprovações geradas |
|---|---|---|---|---|---|---|---|
| ANA_CONV x ANA_TELE | 2023 | 0 | 0 | 2023 | 0 | 0 | 0 |
| INMET_AUT x ANA_CONV | 142 | 0 | 0 | 98 | 44 | 0 | 0 |
| INMET_AUT x ANA_TELE | 49 | 0 | 0 | 49 | 0 | 0 | 0 |
| INMET_CONV x ANA_CONV | 362 | 110 | 18 | 56 | 178 | 3 | 125 |
| INMET_CONV x ANA_TELE | 48 | 0 | 0 | 48 | 0 | 0 | 0 |
| INMET_CONV x INMET_AUT | 118 | 0 | 0 | 24 | 94 | 0 | 0 |
| **Total** | 2742 | | | | | | |

Notas (números de `info.json`):
- 1852 dos pares não têm nenhum dia em comum (em geral telemétricas com JSON vazio ou séries que não se cruzam no tempo).
- **Todos os pares com a telemétrica são inconclusivos**: a telemétrica só tem 2026, e o máximo de dias em comum em qualquer par com ela é 303 (< 365). É consequência direta do mínimo de 365 dias fixado antes de olhar os dados. Só como informação (não decide): entre ANA convencional × telemétrica, 378 pares têm ≥ 30 dias em comum; desses, 0 têm r ≥ 0,99 e 369 têm r < 0,99 (os demais sem r: variância zero). Nenhum par ANA conv. × telemétrica foi rotulado "co-localizado, instrumentos diferentes", porque nenhum chegou a ser decidido.
- Postos com operadora INMET na Hidroweb: 516; 214 têm uma convencional do INMET a ≤ 1 km; 124 foram reprovados como duplicata. Os outros 302 não têm par a ≤ 1 km (a regra fixa 1 km; nenhuma tolerância maior foi aplicada).
- Quase duplicatas que ficaram como "não duplicata" (operadora INMET na Hidroweb): 8 pares com 0,985 ≤ r < 0,99; 48 com 0,95 ≤ r < 0,99; 42 com 95% a 99% de dias idênticos. Pela regra fixada, ficam as duas. Material para a emenda (provavelmente a mesma estação com edições diferentes), não decisão.
- Uma cópia só pode ser reprovada uma vez: o posto ANA 2347065 é duplicata (idênticos) de duas convencionais do INMET (83204 e 83770, cada uma a 0,498 km); está uma vez no `REPROVADOS_PARCIAL.csv`, com a outra no detalhe. Por isso 125 pares geram 124 reprovações.
- Duplicatas com fonte original **a decidir** (nenhuma reprovada; sem regra fixada): INMET_CONV:82184 × ANA_CONV:152003 (operadora DEPV, 0.342 km, 4638 dias, r = 1.0, idênticos 1.0); INMET_CONV:83225 × ANA_CONV:1238029 (operadora SUDENE, 0.367 km, 2916 dias, r = 0.9907, idênticos 0.9787); INMET_CONV:83867 × ANA_CONV:2649021 (operadora IAT-PR, 0.0 km, 6757 dias, r = 0.9921, idênticos 0.9888).
- Defasagem (só informação, não decide): INMET conv. × automática tem r na defasagem 0 de no máximo 0.3446, mas mediana 0.9525 com a convencional um dia depois (conv. no dia D+1 × aut. no dia D, coerente com leitura às 12 UTC do dia D+1 × dia de 12 UTC de D a 12 UTC de D+1); 5 pares passam de 0,99 assim. INMET automática × ANA convencional: mediana de r 0.2149 na defasagem 0 e 0.78755 com a ANA um dia depois; nenhum passa de 0,99. INMET conv. × ANA conv.: 0 pares com r ≥ 0,99 em ±1 dia. Estes números esperam a emenda da defasagem (§2b.2.3).

### 2.3 Regra da "fonte original" aplicada

- INMET (convencional ou automática) × ANA (convencional ou telemétrica): se o par é duplicata e a operadora na ANA é INMET, a original é a do INMET e o registro da ANA é reprovado (`DUPLICATA_DE:<fonte:código>`).
- ANA convencional × ANA telemétrica: cada uma é original da sua série; se r < 0,99 (com ≥ 365 dias), o par seria registrado como "co-localizado, instrumentos diferentes". Nesta rodada nenhum par foi decidido (todos < 365 dias).
- Duplicata em qualquer outro caso (operadora que não é o INMET; INMET conv. × automática; ANA conv. × telemétrica com r ≥ 0,99): original "a decidir", nenhuma das duas é reprovada até haver regra.

## 3. Conferência por outro caminho (verification-before-completion)

`scripts/05_conferir.py` relê os arquivos brutos sem os intermediários do passo 1, busca os pares por matriz de distâncias completa (sem a grade de 0,02°), recalcula n, r e idênticos dos 362 pares INMET conv. × ANA conv. com pandas (merge por data) e refaz o tamanho mínimo com groupby. Saída (`conferencia.log`):

```
OK  INMET_CONV arquivos: 626 | 626
OK  INMET_CONV com ≥1 dia: 587 | 587
OK  INMET_AUT com ≥1 dia (cache M1): 684 | 684
OK  ANA_CONV arquivos .npz: 10408 | 10408
OK  ANA_TELE arquivos .json: 5195 | 5195
OK  ANA_TELE com ≥1 dia: 2991 | 2991
OK  pares ≤1 km INMET_CONV x INMET_AUT: 118 | 118
OK  pares ≤1 km INMET_CONV x ANA_CONV: 362 | 362
OK  pares ≤1 km INMET_CONV x ANA_TELE: 48 | 48
OK  pares ≤1 km INMET_AUT x ANA_CONV: 142 | 142
OK  pares ≤1 km INMET_AUT x ANA_TELE: 49 | 49
OK  pares ≤1 km ANA_CONV x ANA_TELE: 2023 | 2023
OK  pares ≤1 km total: 2742 | 2742
OK  INMET_CONV x ANA_CONV: decisões diferentes (pandas × numpy): 0 | 0
OK  INMET_CONV x ANA_CONV: n ou r diferentes: 0 | 0
OK  INMET_CONV x ANA_CONV duplicatas: 128 | 128
OK  INMET_CONV com ≥1 ano ≥80% (todas; nenhuma reprovada): 571 | 571
OK  ANA_TELE com ≥1 ano ≥80% (nenhuma reprovada): 2044 | 2044
OK  reprovadas por duplicata (conjunto): True | True
OK  reprovadas por duplicata (número): 124 | 124
TUDO CONFERE
```

## 4. O que NÃO foi aplicado, e por quê

Regra 5 do projeto: só critérios com limite fixado antes. Ficaram de fora, por falta de limite fixado na emenda:
- altitude contra o modelo de relevo (§2b.2.1, 2º item): exige o modelo de relevo, e a ANA convencional não tem altitude no inventário;
- defasagem do dia e janela do dia do SAB (§2b.2.3): os r em ±1 dia estão só como informação no PAREAMENTOS.csv;
- faixas físicas e consistência interna (§3 passo 1; §2b.2.4);
- QC com vizinhas (Durre et al. 2010) e homogeneidade;
- linha reta (valores repetidos), totais acumulados depois de falhas (o status 4 "acumulado" da ANA foi lido como dado comum), zeros falsos na estação chuvosa, unidades trocadas;
- tamanho mínimo "depois do QC": aplicado só antes do QC, como provisório; não reprova ninguém;
- duplicatas dentro da mesma fonte: o critério fala de "mais de uma fonte";
- tolerância de distância maior que 1 km para coordenadas arredondadas: não existe no protocolo;
- escolha da fonte original nos 3 pares "a decidir" e nos casos sem regra;
- checagem contra a divisa oficial do IBGE: host bloqueado; feita só contra a máscara do SAB.

## 5. Arquivos

- `REPROVADOS_PARCIAL.csv`: fonte, código, nome, lat, lon, motivo (FORA_BR50KM, DUPLICATA_DE:<fonte:código>), detalhe.
- `PAREAMENTOS.csv`: todos os pares entre fontes a ≤ 1 km, com distância, dias em comum, r, fração de idênticos, r em ±1 dia (informativo), decisão, fonte original, observação e qual estação o par reprova.
- `PENDENTES_DIVISA.csv`, `NAO_ATENDE_TAMANHO_PROVISORIO.csv`, `contagens.json`, `info.json`, `conferencia.log`, `DEFINICOES_PRE_DADOS.md`.
- Scripts em `pesquisa/resultados_d39/qc_2b2/scripts/` (rodados em `/home/user/qc_d39/` na conversa; para rodar de novo, ajustar as pastas): `01_ler_fontes.py`, `02_fora_br.py`, `03_pares.py`, `04_saidas.py`, `05_conferir.py`, `06_info.py`, `07_relatorio.py` (rodados com `python3 -I`, nesta ordem).

## Nota de auditoria e de autorização (11/12/2026, ~14h17 de Brasília; acrescentada à mão depois da geração pelo `07_relatorio.py`)
- **Autorização:** "Pode começar o controle" (Adão, 11/12/2026 13h31), em resposta à proposta de começar o controle de qualidade do INMET e da ANA. Só a parte do §2b.2 com número já fixado; nada no Earth Engine.
- **Reprovações:** só a C891 sai pelo critério já fixado no protocolo (coordenada). As 124 duplicatas dependem das definições operacionais (365 dias em comum; idênticos = |diferença| ≤ 0,05 mm em ≥ 99% dos dias; INMET como fonte original dos postos que ele opera). Por isso são **reprovações propostas**, que só valem depois da emenda 3 do D39 fixar essas definições exatamente como foram aplicadas.
- **Ordem das definições (regra 5):** o `DEFINICOES_PRE_DADOS.md` traz o carimbo interno de 13h50 (antes do `01`, 13h50m52), mas o arquivo foi regravado às 13h56, depois das saídas (13h53). Não há como provar daqui que o conteúdo não mudou; o SHA-256 do arquivo guardado é `9d32456d2db6efe8a12553703a3b3d716e3da4f9fa2b59597cefd27f1b9d2b01`. A emenda 3 deve declarar isso entre as conferências já vistas.
- **ANA telemétricas:** 5.195 lidas, de 5.208 na `ana_lista.csv`; 13 códigos não têm JSON no cache.
- **Horas:** os carimbos "Fri Dec 11 16:50:22 UTC 2026" correspondem a 11/12/2026 13h50 de Brasília.
- **Limites do código, sem efeito hoje:** coordenada vazia daria distância indefinida (0 casos nas 4 fontes); dias antes de 1961 são descartados na leitura.
- **Revisão do decisor-sab** (só na conversa): todos os itens (1), (2) e (5) ✅; o único ❌ (hash do commit da máscara, `84698d6` → `1ea688a`) foi corrigido e o relatório gerado de novo.

