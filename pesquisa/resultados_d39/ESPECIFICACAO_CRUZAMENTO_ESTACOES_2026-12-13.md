# D39 §2b.2: especificação do cruzamento de estações das redes novas com o INMET e a ANA (13/12/2026)

**Só texto. Nada foi rodado nem baixado; o protocolo e o registro não mudam.** Autorização: "Pode escrever, só como arquivo de texto em pesquisa/resultados_d39/ no validacoes-2, a especificação do cruzamento de estações brasileiras do GHCN-Daily, GHCNh, SONDA, BSRN e LBA com o INMET e a ANA ... sem rodar nada, sem baixar nada e sem alterar o protocolo nem o registro" (13/12). Marcas: **[protocolo]** = já fixado no D39 ou no `qc_2b2/DEFINICOES_PRE_DADOS.md` (com a linha); **[proposta]** = escolha nova, a fixar antes de rodar (regra 5), não decidida; **[não conferido]** = não li o arquivo.

**Pergunta que o cruzamento responde:** quantas estações brasileiras de cada rede nova **não** são a mesma estação do INMET ou da ANA (candidatas a verdade independente e a dado novo), e quantas são duplicatas. O resultado é só contagem e lista; não decide entrada na grade nem reprova nada (isso é o §2b.2 e a emenda 3).

## 1. Onde está cada lista de estações

| Rede | Lista de estações | Onde | Campos que a lista tem |
|---|---|---|---|
| INMET convencionais (626) | `pesquisa/resultados_decisiva/d6c/estacoes.csv` | repositório | código, nome, UF, latitude, longitude, altitude, região (FONTES.md §1.1) |
| INMET automáticas (687) | `pesquisa/dados/d24/estacoes.csv` | repositório | cadastro com altitude (FONTES.md §1.2) |
| ANA convencionais e redes hospedadas (20.847 no inventário; 10.408 com série) | `pesquisa/dados/d17/inventario.csv` | repositório | código, UF, região, latitude, longitude, responsável, operadora, início, fim; **sem altitude** (FONTES.md §1.3) |
| ANA telemétricas (5.208 consultadas; 2.991 com precipitação em 2026) | lista do LOG `v19r_baixar.txt` e `V19R_DADOS.md` | repositório | [não conferido] os campos |
| GHCN-Daily | `ghcnd-stations.txt` de 05/12/2026 (NOAA); os 5.990 arquivos `BR*.csv.gz` | pasta `SAB INMET/ghcnd` no Drive; a lista, se foi subida junto, [não conferido] | ID (`BR` + número), latitude, longitude, elevação, nome |
| GHCNh | `ghcnh-station-list.txt` (NOAA); 1.226 arquivos `GHCNh_BR…_por.psv` | pasta `SAB INMET/ghcnh` no Drive | ID (`BR` + 9 caracteres), latitude, longitude, elevação, nome; ICAO/WMO se constarem [não conferido] |
| SONDA (INPE) | 21 estações (BRB, CAI, CBA, CGR, CGU, CMS, CPA, CTB, CTS, FLN, JOI, MDS, NAT, ORN, PMA, PTR, SBR, SLZ, SMS, SPK, STM), 161 arquivos | pasta `SAB INMET/sonda` no Drive | coordenadas: no cabeçalho dos arquivos ou na página do SONDA [não conferido] |
| BSRN (PANGAEA) | 3 estações (FLO, SMS, PTR); BRB e RLM inativas | 3 ZIPs na raiz da `SAB INMET` (só no Drive; redistribuição proibida) | coordenadas e altitude nos metadados do PANGAEA (doi 10.1594/PANGAEA.974493, .987256, .987255) [não conferido] |
| LBA (ORNL DAAC 1842) | 9 torres (BAN, CAX, FNS, K34, K67, K77, K83, PDG, RJA); 36 `.txt` e 2 PDFs | pasta `SAB INMET/fluxo` no Drive | coordenadas nos 2 PDFs ou no cabeçalho dos `.txt` [não conferido] |

**Nota que corrige uma afirmação anterior desta conversa:** parte das redes estaduais **já está dentro** do inventário da ANA/Hidroweb (com série / candidatos: SPÁGUAS-SP 1.343/1.408, SUDENE 1.153/1.163, IAT-PR 732/780, FUNCEME-CE 719/728, DNOCS 503/542, AESA-PB 259/269, EMPARN-RN 141/233, INEMA-BA 118/189, COPEL 116/130, entre outras; FONTES.md §1.3). O que não foi baixado são as estaduais **fora** da Hidroweb (FONTES.md §2). O cruzamento abaixo trata esses postos como "ANA".

## 2. Chaves e tolerâncias
1. **Distância:** haversine, raio 6.371,0 km [protocolo, `DEFINICOES_PRE_DADOS.md` item 8].
2. **Duplicata (mesma estação em mais de uma fonte):** distância **≤ 1 km** e valores idênticos ou r ≥ 0,99 [protocolo, §2b.2 item 2]; o par só é decidido com **≥ 365 dias em comum**, senão "inconclusivo" [protocolo, itens 2 a 5 das definições]. Idênticos = |diferença| ≤ 0,05 mm em ≥ 99% dos dias em comum [protocolo, item 4], **definido só para precipitação**.
3. **Altitude:** diferença de mais de **100 m** contra o modelo de relevo vai para verificação [protocolo, §2b.2 item 1]. A ANA **não tem altitude**; a altitude vem do modelo de relevo ou do cadastro da ANA [protocolo, FONTES.md §1.3, fonte ainda a escolher].
4. **Fora do Brasil:** coordenada a mais de 50 km do limite do país sai [protocolo, definições item 9].
5. **Chave cadastral (só para achar candidatos mais rápido, nunca para decidir):** [proposta] código OMM (WMO) das convencionais do INMET contra o número no ID do GHCN-Daily e do GHCNh, e código ICAO dos aeroportos, **se** os arquivos o trazerem. [não conferido] se IDs e cadastro do INMET têm esses campos.
6. **Faixas de leitura (só informativas, [proposta]):** além do limite de 1 km, contar quantas estações novas têm outra estação da ANA ou do INMET a ≤ 5 km e ≤ 10 km, sem classificá-las como duplicata. Serve para saber se a "nova" cai no mesmo pixel de 0,1° (≈ 11 km) de uma estação já usada, porque isso decide se ela traz informação nova para a grade.

## 2b. Escolhas do responsável (13/12/2026) para as quatro propostas
Autorização: "Pode registrar, só como texto no arquivo pesquisa/resultados_d39/ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md no validacoes-2, que valem as escolhas 1A, 2B, 3A e 4A" (13/12). Só texto; nada roda, nada é baixado, o protocolo e o registro não mudam. **Onde esta seção e o resto do arquivo diferem, vale esta seção.** Os itens marcados [proposta] nas seções 2, 3, 4 e 5 que estas escolhas cobrem deixam de ser proposta.
- **1A, faixas informativas:** além do limite de 1 km do protocolo, contar quantas estações novas têm outra estação da ANA ou do INMET a ≤ 5 km e a ≤ 10 km; as faixas são só informativas e nunca classificam duplicata (seção 2, item 6).
- **2B, variáveis que não são chuva (temperatura, umidade, vento, radiação):** só distância ≤ 1 km e valores idênticos. Se estiver a ≤ 1 km e não for idêntica, o par é classificado como "co-localizado, instrumentos diferentes" (a mesma categoria que o protocolo usa para a ANA convencional × telemétrica), e não como duplicata. Não se usa r ≥ 0,99 nessas variáveis. **Ainda falta fixar, antes de rodar,** a tolerância de "idêntico" por variável (para a chuva é 0,05 mm em ≥ 99% dos dias, com mínimo de 365 dias em comum); a seção 3, que citava r ≥ 0,99 para as outras variáveis como [proposta], fica substituída por esta escolha.
- **3A, código OMM e ICAO:** só para achar candidatos, nunca para decidir. Um par que o código liga mas que está a mais de 1 km vira "verificar coordenada", e não duplicata. Continua **não conferido** se os arquivos do INMET, do GHCN-Daily e do GHCNh trazem esses códigos.
- **4A, janela do GHCNh (horário para diário):** as janelas já escolhidas em 12/12 (variáveis do ar em 0–24 UTC; precipitação de 10 UTC de D−1 a 10 UTC de D), com dia só quando houver pelo menos 22 horas, e conferência da defasagem de 0 e ±1 dia (protocolo, §2b.2 item 3). **Atenção:** a janela da precipitação ainda é rascunho (não gravada no protocolo); se ela mudar, esta escolha acompanha.
- **Tolerância de "idêntico" nas variáveis que não são chuva (2B), escolhida em 13/12:** metade do passo de resolução de cada fonte, como na chuva (0,05 mm, metade do passo de 0,1 mm), com o mesmo mínimo de 365 dias em comum e 99% dos dias do protocolo. **Valores provisórios, todos a conferir nos arquivos antes de rodar:** temperatura máxima e mínima do ar 0,05 °C; umidade relativa do ar 0,5 ponto percentual; velocidade do vento a 2 m 0,05 m/s; radiação solar = metade do passo da unidade do arquivo (a unidade ainda não foi conferida). Os passos de resolução por fonte (0,1 °C, 1 ponto, 0,1 m/s) vêm do conhecimento geral, **não** do repositório, e **não foram conferidos**. Autorização: "Pode registrar, só como texto no arquivo ... que a tolerância de \"idêntico\" nas variáveis que não são chuva é metade do passo de resolução de cada fonte ..." (13/12). **Efeito a ter em vista:** a mesma estação lida por duas fontes pode sair "co-localizado, instrumentos diferentes" se a fonte agregar o dia de outro jeito (por exemplo, o GHCNh agrega horas e o INMET dá a máxima das máximas horárias). **Continua sem decisão** se os pares "co-localizado, instrumentos diferentes" contam como "novas" ou numa coluna própria.
- **Pares "co-localizado, instrumentos diferentes", escolhido em 13/12:** são contados numa **coluna própria**, nem como duplicata nem como "novas". O resultado traz, por rede, **quatro números: duplicatas, inconclusivas, co-localizadas e novas**, como o protocolo já faz com a ANA convencional × telemétrica (`qc_2b2/DEFINICOES_PRE_DADOS.md`, item 5). "Novas" ficam só as estações sem nenhuma outra a ≤ 1 km. Autorização: "Pode registrar, só como texto no arquivo ... que os pares \"co-localizado, instrumentos diferentes\" são contados numa coluna própria, nem como duplicata nem como \"novas\" ..." (13/12). Isto muda o formato do resultado da seção 5 (item 3), que listava só duplicatas, inconclusivas e novas; **vale esta linha**. A contagem não decide a entrada da estação na grade nem se o par serve de verdade independente: com a tolerância escolhida, o par pode ser dois sensores ou o mesmo sensor agregado de outro jeito, e isso fica para depois do resultado.
- **O que continua aberto:** a conferência dos passos de resolução e da unidade da radiação; os campos das listas do Drive; a emenda, o teste sintético, a revisão do decisor-sab e o "pode" para rodar (seção 6).

## 2c. O BR-DWGD como mais uma lista de estações (acrescentado em 13/12/2026; só texto)
Autorização: "Pode acrescentar, só como texto no arquivo ... o BR-DWGD (arquivos pr, Tmax, Tmin, RH, u2 e Rs da pasta brdwgd do Drive: ID, lat_lon_alt e data) como mais uma lista de estações do cruzamento, para marcar em cada rede quais estações estão e quais não estão no BR-DWGD, com o que ainda não foi conferido" (13/12). Nada roda, nada é baixado; o protocolo e o registro não mudam. **Vale esta seção onde ela difere do resto.**
- **Fonte:** pasta `SAB INMET/brdwgd` do Drive (id `1PRnxFW4-aG3XW5N_wMAJX_Fc-3eoXe-k`), arquivos `pr.npz` (1.345.945.948 bytes), `Tmax.npz`, `Tmin.npz`, `RH.npz`, `u2.npz`, `Rs.npz` (cerca de 101 a 113 MB cada) e `README_Observed_Data.txt` (1.249 bytes). Os nomes já são os originais, sem o prefixo "Cópia de" (conferido na listagem do Drive em 13/12). Citar Xavier et al. (2022), doi 10.1002/joc.7731.
- **O que cada `.npz` traz, segundo o README (lido em 13/12; os `.npz` **não** foram abertos):** `data` (1 linha por dia, 01/01/1961 a 31/12/2025; 1 coluna por estação), `lat_lon_alt` (latitude, longitude e altitude de cada estação) e `ID` (identificador de cada estação). **O README não diz** que haja nome da estação, órgão de origem, instrumento nem marca de qualidade.
- **Uso no cruzamento:** o BR-DWGD entra como **mais uma lista de estações**, uma por variável (a lista de `pr` é a de pluviômetros; as outras são as estações meteorológicas). Em cada rede (INMET, ANA, GHCN-Daily, GHCNh, SONDA, BSRN, LBA), cada estação é marcada **"está no BR-DWGD"** ou **"não está no BR-DWGD"**, pela mesma regra de distância do §2 (≤ 1 km, haversine) e, onde servir, pelo `ID`; os pares marcam-se por variável, porque as listas diferem entre variáveis.
- **O que o resultado ganha:** uma coluna a mais por rede, "não está no BR-DWGD", que é a verdade que o BR-DWGD nunca viu (usada na comparação independente da emenda 5 do D38). As duplicatas, inconclusivas, co-localizadas e novas da seção 2b continuam como estão.
- **Duplicata entre BR-DWGD e uma rede:** vale a regra da seção 2 (≤ 1 km e valores idênticos); aqui o BR-DWGD é só marca, e **nenhuma estação sai da grade por estar nele**. Se uma estação nossa está no BR-DWGD, ela continua como estação nossa.
- **Não conferido:** (1) se o `ID` do BR-DWGD casa com o código do INMET ou da ANA; (2) quantas estações cada arquivo tem (o 15.116 do artigo não foi visto no arquivo); (3) se `data` traz falta de dado como NaN ou como outro valor; (4) se a ordem das colunas é igual em todas as variáveis; (5) o tamanho que cabe na memória da fila (o `pr.npz` tem 1,35 GB); (6) como a fila lê o Drive (seção 4). Nada disso foi aberto.
- **Correção de estado:** o `FONTES.md` (de 11/12) diz que a lista de estações do BR-DWGD não foi baixada; ela está no Drive desde 12/12. O `FONTES.md` não foi alterado.

## 3. Variável a comparar em cada par
- **GHCN-Daily e GHCNh × INMET:** temperaturas máxima e mínima do ar, umidade, vento e precipitação, quando a rede traz a variável; a regra de "idênticos" e r ≥ 0,99 vale para a precipitação [protocolo]; para as demais variáveis, o critério (por exemplo r ≥ 0,99 da temperatura diária) é [proposta].
- **GHCN-Daily e GHCNh × ANA:** só precipitação.
- **GHCNh:** é horário. Para comparar com o dia do INMET, é preciso agregar na janela do dia da variável (0–24 UTC no ar; precipitação, escolha de 12/12 ainda rascunho). [proposta] usar só dias com ≥ 22 horas, como o cache do M1.
- **SONDA, BSRN e LBA × INMET automáticas:** só **radiação solar**, por distância (≤ 1 km para duplicata); a comparação por correlação [proposta]. Pelo cadastro, não se espera sobreposição com a ANA.
- **SONDA, BSRN e LBA × ANA e INMET convencionais:** só distância; essas redes não medem chuva na lista conhecida, então o resultado esperado é "nova" quando não há estação a ≤ 1 km.

## 4. O que a fila precisa ler
- Os cadastros do repositório (INMET convencionais e automáticas, inventário da ANA, telemétricas).
- As listas de estações do GHCN-Daily e do GHCNh e as coordenadas de SONDA, BSRN e LBA, **hoje só no Drive** (o container da conversa não baixa artefatos nem os arquivos grandes, e o BSRN não pode ser redistribuído). Opção: uma tarefa de fila lê o Drive, ou o responsável sobe só as listas pequenas ao repositório. [proposta; pede "pode" próprio]
- Para a decisão de duplicata (item 2 de §2): as séries diárias de precipitação já em cache (`grandes-*`/pacotes) do INMET e da ANA, e as das redes novas. O `qc_2b2/scripts/` (`01_ler_fontes.py` a `07_relatorio.py`) já faz o pareamento de precipitação entre INMET e ANA com este critério; a especificação é **reaproveitá-lo** e estendê-lo, e não escrever outro. [proposta]
- Earth Engine: **não é usado**; só leitura de arquivos.

## 5. Resultado esperado (formato)
Um arquivo `CRUZAMENTO_REDES_NOVAS.md` e um CSV `cruzamento_redes_novas.csv` em `pesquisa/resultados_d39/`, com, por rede:
1. total de estações no Brasil (dentro do limite do item 4 de §2);
2. quantas têm **dado suficiente** (≥ 1 ano com ≥ 80% dos dias [protocolo, §2b.2 item 5]);
3. quantas são **duplicatas** de uma estação do INMET ou da ANA (por tipo: idênticos, r ≥ 0,99), quantas **inconclusivas** (< 365 dias em comum) e quantas **novas**;
4. das novas, quantas têm outra estação a ≤ 5 km e ≤ 10 km (item 6 de §2);
5. altitude: quantas com diferença > 100 m do relevo;
6. por região e UF, e uma lista de cada estação com o par escolhido e o motivo (rastro, §2b.4).
Cada contagem sai **com a regra usada ao lado**, e a regra de cada coluna é a de §2.

## 6. Antes de rodar
1. Fixar a especificação em emenda (regra 5), com os itens [proposta] decididos pelo responsável, e conferir os [não conferido].
2. Teste sintético do pareamento (estações inventadas a 0,5 km, 1,5 km e 3 km; séries idênticas, r = 0,995, r = 0,9 e curtas).
3. Revisão do decisor-sab item por item antes do commit do código; qualquer ❌ = sem commit.
4. "Pode" próprio do responsável para rodar na fila (Earth Engine só leitura; este cruzamento nem usa).
5. A contagem alimenta o §2b.2 e a ficha de cada rede (§2b.4); **não** dá aprovação ao D39.

## 7. O que este arquivo não é
Não é decisão, não muda o protocolo nem o registro, e não autoriza baixar, rodar ou gravar nada.
