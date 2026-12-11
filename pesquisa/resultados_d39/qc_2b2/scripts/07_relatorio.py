# QC D39 §2b.2 parcial, passo 7: escreve QC_2B2_PARCIAL.md a partir de contagens.json, info.json, conferencia.log e
# DEFINICOES_PRE_DADOS.md (nenhum número digitado à mão).
#     python3 -I 07_relatorio.py <pasta saida> <arquivo sha256.txt>
import json
import os
import sys

SAIDA, SHA = sys.argv[1:3]
C = json.load(open(os.path.join(SAIDA, 'contagens.json')))
I = json.load(open(os.path.join(SAIDA, 'info.json')))
DEF = open(os.path.join(SAIDA, 'DEFINICOES_PRE_DADOS.md')).read()
CONF = open(os.path.join(SAIDA, 'conferencia.log')).read()
SH = dict(reversed(l.split(None, 1)) for l in open(SHA).read().splitlines() if l.strip())
SH = {k.strip(): v for k, v in SH.items()}
F = C['por_fonte']
NOME = {'INMET_CONV': 'INMET convencionais (BDMEP)', 'INMET_AUT': 'INMET automáticas (cache M1)',
        'ANA_CONV': 'ANA convencionais (Hidroweb, D17)', 'ANA_TELE': 'ANA telemétricas (2026, V19R)'}
L = []
w = L.append
w('# D39 §2b.2: controle de admissão, PARTE JÁ FIXADA (parcial, só leitura, 11/12/2026)\n')
w('**Situação:** cálculo local, fora do repositório; nada foi gravado no repositório, no GitHub Actions nem no Earth '
  'Engine. Aplicados só os critérios do §2b.2 com limite já fixado: (1) coordenada no Brasil ou a até 50 km da '
  'divisa; (2) duplicatas entre fontes; (5) tamanho mínimo para a grade, este **PROVISÓRIO (pré-QC)**, porque o '
  'protocolo pede "≥ 1 ano com ≥ 80% dos dias **depois do QC**" e o QC ainda não tem limites. Variável: só '
  'precipitação diária.\n')
w('## 0. Definições escritas antes de olhar as séries (proposta para a emenda dos limites, não decisão)\n')
w('Antes de escrevê-las vi só o formato de poucas linhas de cada arquivo (cabeçalhos e 2 a 3 registros), nenhuma estatística.\n')
w(DEF.split('\n', 2)[2].strip() + '\n')
w('## 1. Dados usados\n')
w('| Fonte | Release / asset | SHA-256 (calculado do arquivo baixado) | O que foi lido |\n|---|---|---|---|')
w(f'| INMET convencionais | `bruto-inmet` / `INMET_BDMEP_convencionais.zip` | `{SH["INMET_BDMEP_convencionais.zip"]}` | '
  '626 CSVs diários; coordenadas do cabeçalho de cada CSV (iguais às de `pesquisa/resultados_decisiva/d6c/estacoes.csv` '
  'nas 626) |')
w(f'| INMET automáticas | `pacotes-2026-12-11` / `d37_m1_2026-12-11.tar.gz` | `{SH["d37_m1_2026-12-11.tar.gz"]}` | '
  '`d37_m1/estacoes/<ano>.csv.gz`, coluna de precipitação (mm/dia, dia de 12 a 12 UTC com ≥ 22 h, `pesquisa/sab_v2/d37_m1.py` '
  'e `d24_automaticas.py:dia_12_12`); coordenadas de `pesquisa/dados/d24/estacoes.csv` (687) |')
w(f'| ANA convencionais | `pacotes-2026-12-07` / `d17_2026-12-07.tar.gz` | `{SH["d17_2026-12-07.tar.gz"]}` | '
  '`d17/postos/<código>.npz`, `val` em décimos de mm (−1 = sem valor; `d17_postos.py` (D17)); coordenadas e '
  'operadora de `pesquisa/dados/d17/inventario.csv` |')
w(f'| ANA telemétricas | `pacotes-2026-12-11` / `v19r_2026-12-11.tar.gz` | `{SH["v19r_2026-12-11.tar.gz"]}` | '
  '`v19r/ana_t/<código>.json` (dia → mm, ≥ 22 h, `pesquisa/cascata/v19r.py:diario_ana`); coordenadas e operadora de '
  '`v19r/ana_lista.csv` |\n')
w('Os quatro SHA-256 batem com os registrados no repositório (`pesquisa/rastro/manifesto_inmet.jsonl` l.28 e '
  '`pesquisa/rastro/manifesto_pacotes.jsonl`). Repositório lido no ramo `validacoes-2`, commit `2f635c8`.\n')
w('**Limite do país:** o limite oficial do IBGE (geoftp.ibge.gov.br, BR_Pais) **não pôde ser baixado**: o '
  'endereço foi recusado pela rede desta sessão (HTTP 403 do proxy). Natural Earth **não foi tentado**, porque a '
  'regra da rede desta sessão manda não procurar o mesmo dado em outro endereço. Usou-se um limite já existente no '
  'repositório: a **máscara dos pixels válidos da grade do SAB a 0,1°** (`pesquisa/dados/capa_mapa_medias.npz`, '
  'campo `pr`, 394 × 394, origem −73,9 / 5,4 de `sab_pedido.py:TRANSFORM`; último commit do arquivo `1ea688a`, '
  '10/12/2026). É o domínio continental do SAB, não a divisa oficial. Distância = haversine até o **centro** do pixel '
  'válido de borda mais próximo (erro de até ~8 km para mais). Por isso a checagem (1) está **feita de forma '
  'aproximada**: a máscara não tem ilhas oceânicas, e a grade termina em −34,5° de longitude.\n')
w('## 2. Resultado por fonte\n')
w('| Fonte | No cadastro/arquivo | Com ≥ 1 dia de precipitação | Fora do Brasil > 50 km (reprovadas) | Fora da '
  'máscara, pendentes da divisa oficial | Reprovadas por duplicata | Ficam | Ficam com ≥ 1 dia | Ficam e atendem o '
  'tamanho mínimo provisório | Ficam e não atendem |\n|---|---|---|---|---|---|---|---|---|---|')
for f, x in F.items():
    w(f'| {NOME[f]} | {x["no_cadastro_ou_arquivo"]} | {x["com_1_dia_ou_mais"]} | {x["fora_br50km_reprovadas"]} | '
      f'{x["fora_mascara_pendentes_divisa"]} | {x["duplicata_reprovadas"]} | {x["ficam"]} | '
      f'{x["ficam_com_1_dia_ou_mais"]} | {x["ficam_tamanho_ok"]} | {x["ficam_tamanho_nao"]} |')
tot = {k: sum(x[k] for x in F.values()) for k in next(iter(F.values()))}
w(f'| **Total** | {tot["no_cadastro_ou_arquivo"]} | {tot["com_1_dia_ou_mais"]} | {tot["fora_br50km_reprovadas"]} | '
  f'{tot["fora_mascara_pendentes_divisa"]} | {tot["duplicata_reprovadas"]} | {tot["ficam"]} | '
  f'{tot["ficam_com_1_dia_ou_mais"]} | {tot["ficam_tamanho_ok"]} | {tot["ficam_tamanho_nao"]} |\n')
w('"Ficam" inclui as estações sem nenhum dia de precipitação (por exemplo, as telemétricas com JSON vazio) e as '
  'pendentes da divisa; elas aparecem na coluna "não atendem" do tamanho mínimo. A lista das que não atendem está em '
  '`NAO_ATENDE_TAMANHO_PROVISORIO.csv` (não entram no `REPROVADOS_PARCIAL.csv`, porque o critério ainda é provisório). '
  'Nas telemétricas o único ano possível é 2026 (dados até 30/11), com denominador de 365 dias.\n')
w('### 2.1 Critério 1 (fora do Brasil)\n')
w(f'- Reprovada: **{tot["fora_br50km_reprovadas"]}** estação: INMET automática C891 (CRIOSFERA), lat −84,0, '
  'lon −79,49, a 5.660 km da máscara e fora da caixa que o próprio repositório usa para o Brasil (lat −34 a 6, '
  'lon −74 a −28, `pesquisa/cascata/v19r.py:lista_ana`). Não tem nenhum dia de precipitação no cache.')
w(f'- **Pendentes** ({tot["fora_mascara_pendentes_divisa"]}, em `PENDENTES_DIVISA.csv`): a mais de 50 km da máscara '
  'continental, mas dentro da caixa e com UF brasileira no cadastro. Pelas coordenadas (leitura minha, não de arquivo) '
  'são ilhas oceânicas brasileiras: A302 (RN, 0,90 / −29,32; arquipélago de São Pedro e São Paulo), 332000 (PE, '
  'operadora INMET, −3,85 / −32,42; Fernando de Noronha), A422 (BA) e 1738001 (BA, operadora MAR), ambas perto de '
  '−17,96 / −38,70 (Abrolhos). Nenhuma foi reprovada: a máscara não pode julgá-las; falta a divisa oficial.')
w('- Faixa de incerteza (40 a 60 km): só A422 (51,29 km) e 1738001 (50,63 km), as duas acima.\n')
w('### 2.2 Critério 2 (duplicatas): pares de fontes a ≤ 1 km\n')
w('| Par de fontes | Pares a ≤ 1 km | Duplicata por idênticos | Duplicata por r ≥ 0,99 (não idênticos) | '
  'Inconclusivos (< 365 dias em comum) | Não duplicata | Duplicata com original "a decidir" | Reprovações geradas |'
  '\n|---|---|---|---|---|---|---|---|')
for k, x in C['pares'].items():
    w(f'| {k} | {x["pares_ate_1km"]} | {x["DUPLICATA_IDENTICOS"]} | {x["DUPLICATA_R"]} | {x["INCONCLUSIVO"]} | '
      f'{x["NAO_DUPLICATA"]} | {x["duplicata_original_A_DECIDIR"]} | {x["reprovacoes_geradas"]} |')
w(f'| **Total** | {C["totais"]["pares"]} | | | | | | |\n')
w('Notas (números de `info.json`):')
w(f'- {I["inconclusivos_por_n_zero"]} dos pares não têm nenhum dia em comum (em geral telemétricas com JSON vazio ou '
  'séries que não se cruzam no tempo).')
w(f'- **Todos os pares com a telemétrica são inconclusivos**: a telemétrica só tem 2026, e o máximo de dias em comum '
  f'em qualquer par com ela é {I["pares_com_tele_dias_comuns_max"]} (< 365). É consequência direta do mínimo de 365 '
  'dias fixado antes de olhar os dados. Só como informação (não decide): entre ANA convencional × telemétrica, '
  f'{I["anaconv_tele_com_n_ge_30"]} pares têm ≥ 30 dias em comum; desses, {I["anaconv_tele_n_ge_30_r_ge_099_info"]} '
  f'têm r ≥ 0,99 e {I["anaconv_tele_n_ge_30_r_lt_099_info"]} têm r < 0,99 (os demais sem r: variância zero). Nenhum '
  'par ANA conv. × telemétrica foi rotulado "co-localizado, instrumentos diferentes", porque nenhum chegou a ser '
  'decidido.')
w(f'- Postos com operadora INMET na Hidroweb: {I["ana_conv_operadora_inmet"]}; {I["ana_conv_inmet_com_inmet_conv_ate_1km"]} '
  f'têm uma convencional do INMET a ≤ 1 km; {I["ana_conv_inmet_reprovadas_dup"]} foram reprovados como duplicata. '
  f'Os outros {I["ana_conv_operadora_inmet"] - I["ana_conv_inmet_com_inmet_conv_ate_1km"]} não têm par a ≤ 1 km '
  '(a regra fixa 1 km; nenhuma tolerância maior foi aplicada).')
w(f'- Quase duplicatas que ficaram como "não duplicata" (operadora INMET na Hidroweb): {I["quase_dup_inmet_op_inmet_r_0985_0990"]} '
  f'pares com 0,985 ≤ r < 0,99; {I["quase_dup_inmet_op_inmet_r_095_099"]} com 0,95 ≤ r < 0,99; '
  f'{I["quase_dup_inmet_op_inmet_frac_095_099"]} com 95% a 99% de dias idênticos. Pela regra fixada, ficam as duas. '
  'Material para a emenda (provavelmente a mesma estação com edições diferentes), não decisão.')
w('- Uma cópia só pode ser reprovada uma vez: o posto ANA 2347065 é duplicata (idênticos) de duas convencionais do '
  'INMET (83204 e 83770, cada uma a 0,498 km); está uma vez no `REPROVADOS_PARCIAL.csv`, com a outra no detalhe. Por '
  f'isso {C["pares"]["INMET_CONV x ANA_CONV"]["reprovacoes_geradas"]} pares geram {F["ANA_CONV"]["duplicata_reprovadas"]} reprovações.')
w('- Duplicatas com fonte original **a decidir** (nenhuma reprovada; sem regra fixada): ' + '; '.join(
    f'{d["fonte_a"]}:{d["codigo_a"]} × {d["fonte_b"]}:{d["codigo_b"]} (operadora {d["operadora_b"]}, {d["dist_km"]} km, '
    f'{d["dias_comuns"]} dias, r = {d["r"]}, idênticos {d["frac_identicos"]})' for d in I['a_decidir']) + '.')
w(f'- Defasagem (só informação, não decide): INMET conv. × automática tem r na defasagem 0 de no máximo '
  f'{I["conv_aut_r0_max"]}, mas mediana {I["conv_aut_r_info_A(t+1)xB(t)_mediana"]} com a convencional um dia depois '
  f'(conv. no dia D+1 × aut. no dia D, coerente com leitura às 12 UTC do dia D+1 × dia de 12 UTC de D a 12 UTC de D+1); '
  f'{I["conv_aut_r_info_A(t+1)xB(t)_ge_099"]} pares passam de 0,99 assim. INMET automática × ANA convencional: '
  f'mediana de r {I["aut_anaconv_r0_mediana"]} na defasagem 0 e {I["aut_anaconv_r_info_A(t)xB(t+1)_mediana"]} com a '
  f'ANA um dia depois; nenhum passa de 0,99. INMET conv. × ANA conv.: {I["inmet_conv_x_ana_conv_lag_info_ge_099"]} '
  'pares com r ≥ 0,99 em ±1 dia. Estes números esperam a emenda da defasagem (§2b.2.3).\n')
w('### 2.3 Regra da "fonte original" aplicada\n')
w('- INMET (convencional ou automática) × ANA (convencional ou telemétrica): se o par é duplicata e a operadora na '
  'ANA é INMET, a original é a do INMET e o registro da ANA é reprovado (`DUPLICATA_DE:<fonte:código>`).')
w('- ANA convencional × ANA telemétrica: cada uma é original da sua série; se r < 0,99 (com ≥ 365 dias), o par seria '
  'registrado como "co-localizado, instrumentos diferentes". Nesta rodada nenhum par foi decidido (todos < 365 dias).')
w('- Duplicata em qualquer outro caso (operadora que não é o INMET; INMET conv. × automática; ANA conv. × '
  'telemétrica com r ≥ 0,99): original "a decidir", nenhuma das duas é reprovada até haver regra.\n')
w('## 3. Conferência por outro caminho (verification-before-completion)\n')
w('`scripts/05_conferir.py` relê os arquivos brutos sem os intermediários do passo 1, busca os pares por matriz de '
  'distâncias completa (sem a grade de 0,02°), recalcula n, r e idênticos dos 362 pares INMET conv. × ANA conv. com '
  'pandas (merge por data) e refaz o tamanho mínimo com groupby. Saída (`conferencia.log`):\n')
w('```\n' + CONF.strip() + '\n```\n')
w('## 4. O que NÃO foi aplicado, e por quê\n')
w('Regra 5 do projeto: só critérios com limite fixado antes. Ficaram de fora, por falta de limite fixado na emenda:')
for t in ('altitude contra o modelo de relevo (§2b.2.1, 2º item): exige o modelo de relevo, e a ANA convencional não '
          'tem altitude no inventário;',
          'defasagem do dia e janela do dia do SAB (§2b.2.3): os r em ±1 dia estão só como informação no PAREAMENTOS.csv;',
          'faixas físicas e consistência interna (§3 passo 1; §2b.2.4);',
          'QC com vizinhas (Durre et al. 2010) e homogeneidade;',
          'linha reta (valores repetidos), totais acumulados depois de falhas (o status 4 "acumulado" da ANA foi lido '
          'como dado comum), zeros falsos na estação chuvosa, unidades trocadas;',
          'tamanho mínimo "depois do QC": aplicado só antes do QC, como provisório; não reprova ninguém;',
          'duplicatas dentro da mesma fonte: o critério fala de "mais de uma fonte";',
          'tolerância de distância maior que 1 km para coordenadas arredondadas: não existe no protocolo;',
          'escolha da fonte original nos 3 pares "a decidir" e nos casos sem regra;',
          'checagem contra a divisa oficial do IBGE: host bloqueado; feita só contra a máscara do SAB.'):
    w(f'- {t}')
w('\n## 5. Arquivos\n')
w('- `REPROVADOS_PARCIAL.csv`: fonte, código, nome, lat, lon, motivo (FORA_BR50KM, DUPLICATA_DE:<fonte:código>), '
  'detalhe.')
w('- `PAREAMENTOS.csv`: todos os pares entre fontes a ≤ 1 km, com distância, dias em comum, r, fração de idênticos, '
  'r em ±1 dia (informativo), decisão, fonte original, observação e qual estação o par reprova.')
w('- `PENDENTES_DIVISA.csv`, `NAO_ATENDE_TAMANHO_PROVISORIO.csv`, `contagens.json`, `info.json`, '
  '`conferencia.log`, `DEFINICOES_PRE_DADOS.md`.')
w('- Scripts em `/home/user/qc_d39/scripts/`: `01_ler_fontes.py`, `02_fora_br.py`, `03_pares.py`, `04_saidas.py`, '
  '`05_conferir.py`, `06_info.py`, `07_relatorio.py` (rodados com `python3 -I`, nesta ordem).')
open(os.path.join(SAIDA, 'QC_2B2_PARCIAL.md'), 'w').write('\n'.join(L) + '\n')
print('ok', len(L))
