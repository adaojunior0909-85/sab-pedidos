"""Leitura da lista congelada da fase 1 do D39 e montagem das entradas das etapas (etapa 7 da varredura de 21/12/2026).

[21/12/2026] Código escrito pelo "pode" do responsável de 21/12/2026 05:14:50 UTC, item (6): "escrever o código de
leitura dos dados da lista congelada e de montagem das entradas (etapa 7), rodando só com dados sintéticos", sem
commit, com teste antes (pesquisa/sab_v2/teste_leitura_d39.py, escrito e rodado contra a função vazia antes deste
código). O sorteio da rede guardada fica de fora. Sem fila, sem Earth Engine, sem rede, sem baixar nada.

[21/12/2026, nota datada] Corrigido pelo "pode" do responsável de 21/12/2026 17:03:32 UTC, item (1): "sem commit,
corrigir o pesquisa/sab_v2/leitura_d39.py para passar os 21 casos do teste_leitura_d39.py e atualizar o cabeçalho".
Fecha os 4 ❌ e o ⚠ da revisão do decisor-sab do item (6), pelos casos LEI-1 a LEI-7 do teste (escritos antes, item (d)
de 15:22:28 UTC): (❌1) arquivo com um CSV de dados ruim sai inteiro; (❌2) as automáticas são lidas por estação,
juntando os ZIPs, com a regra da hora repetida valendo também entre arquivos; (❌3) trocas_de_metadado preenchido;
(❌4) m_flag do GHCN-Daily pelo 'ghcnd_m_flag'; (⚠) no BDMEP, só os dados_*_D_*.csv.

[21/12/2026, nota datada] Ajustado pelo "pode" do responsável de 21/12/2026 21:06:30 UTC, item (2): "sem commit, com
teste antes: ajustar o pesquisa/sab_v2/leitura_d39.py para a Emenda da radiação solar das automáticas e para as
escolhas já registradas (nomes das redes, q_flag e m_flag, código OMM vazio)". Casos RAD-1 a RAD-3 e ESC-1 do
teste_leitura_d39.py, escritos antes. (1) Radiação solar das automáticas pela Emenda da radiação solar das
automáticas (fim do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md, commit ca0ad09), como no D6 (pesquisa/decisiva_d6.py
l.100-101). (2) regras_leitura_registradas(): as escolhas (4), (7) e (8) do registro/SAB_V2_DECISOES.md (commit
68f942a); a (11), código OMM e ICAO vazios, já era o que o cadastro fazia e saiu de 'dependem_de_escolha'.

[21/12/2026, nota datada] Cadastro do GHCN-Daily pelo "pode" do responsável de 21/12/2026 22:27:00 UTC, item (3):
"leitura_d39: ler o cadastro do GHCN-Daily pelo ghcnd-stations.txt (FONTES.md §7) como cadastro fora da lista
congelada, com o SHA-256 conferido, como o inventário da ANA; teste sintético; registro e diário", com a escolha (c) da
mesma mensagem (registro/SAB_V2_DECISOES.md, commit 9bfc88d). Casos GHC-1 a GHC-4 do teste_leitura_d39.py, escritos
antes. O ghcnd-stations.txt entra como o inventário da ANA: pelo chamador, em
cadastros_fora_da_lista['GHCN-Daily'] = {'caminho', 'sha256'} (SHA-256 gravado em pesquisa/resultados_d39/FONTES.md
§7), conferido antes de ler qualquer arquivo; lido pelas colunas fixas do readme da NOAA (ID 1-11, LATITUDE 13-20,
LONGITUDE 22-30, ELEVATION 32-37, -999.9 = ausente). Só as estações com série lida entram no cadastro.

[21/12/2026, nota datada] Pelo "pode" do responsável de 21/12/2026 23:02:35 UTC, que
retoma o bloco de 22:59:19 UTC, item (2): "leitura_d39, com teste antes: o ghcnd-stations.txt da lista congelada não é
lido como série do GHCN-Daily". A lista congelada tem a linha ghcnd/ghcnd-stations.txt na rede GHCN-Daily (FONTES.md
§7, nota de correção de citação); ela é conferida pelo SHA-256 como as outras, mas o leitor do GHCN-Daily não a abre
como série: vai para os avisos (caso GHC-5 do teste, escrito antes). O cadastro continua vindo de
cadastros_fora_da_lista (escolha (c)). Revisão do decisor-sab e commit pelo "pode" de 21/12/2026 23:09:41 UTC, item (2).

[21/12/2026, nota datada] Pelo "pode" do responsável de 21/12/2026 23:18:49 UTC, item (6): "Passar ao código a escolha
(b) de 21/12: nas automáticas do INMET, o rótulo da hora marca o fim do intervalo; teste antes, registro e diário"
(registro/SAB_V2_DECISOES.md, commit 9bfc88d). A hora rotulada H UTC cobre de H−1 a H UTC. A saída nova
'janela_das_automáticas' traz o valor diário das automáticas na janela da escolha 1 (D39 l.386-388); o 'diario' (dia
nominal, DE-1) não muda e serve às duplicatas; a troca de um pelo outro, depois das duplicatas, é do
encadeamento_d39.py. Casos JAN-1 a JAN-3 do teste, escritos antes.

[22/12/2026, nota datada] Pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item (29): o montar() aceita `tabela` (onde as
linhas ficam) e a região saiu para _regiao_do_cadastro(), para o leitura_volume_d39.py; sem `tabela`, nada muda.

[22/12/2026, nota datada] Estações repetidas do GHCN-Daily, pelo "pode" do responsável de 22/12/2026 23:14:11 UTC ("Código da
OM-1 e da COD-1 (estações repetidas do GHCN-Daily)"): "tira do GHCN-Daily, na leitura e antes das duplicatas, o que as notas
da OM-1 e da COD-1 no PROTOCOLO_D39 mandam tirar, e registra cada par com a distância e os dias retirados". Casos REP-1 a
REP-16 do teste_leitura_d39.py e R1 a R5 do teste_leitura_volume_d39.py, escritos antes. As duas regras estão abaixo, em
"Regras seguidas"; entram pelo regras_leitura, como o q_flag, e estão em regras_leitura_registradas(). O duplicatas_d39.py não
muda.

[23/12/2026, nota datada] Coordenadas corrigidas, pelo "pode" do responsável de 23/12/2026 04:25:30 UTC ("Código das
coordenadas corrigidas (Água Clara, 83615, LAT-4, e Itambacuri, 83490, LON-1)"): as notas datadas da LAT-4 (22/12, nº 316) e da
LON-1 (23/12, nº 324) no fim do PROTOCOLO_D39. Casos COR-1 a COR-13 do teste_leitura_d39.py e K1 a K4 do
teste_leitura_volume_d39.py, escritos antes. No cadastro, antes da região e da distância dos pares, a 83615 passa a −20,45 e
−52,8833 e a 83490 a −18,0167 e −41,70; a altitude do INMET não muda. Só quando o arquivo traz a coordenada original; com
outra, não corrige e avisa.

O que faz (montar):
  1. recebe a lista congelada (ler_lista: pesquisa/resultados_d39/LISTA_CONGELADA_FASE1_D39.csv.gz; FONTES.md §5;
     D39 l.263-265) e a pasta onde cada arquivo está como raiz/<coluna arquivo>;
  2. separa os arquivos das redes com leitor e com nome no `regras_leitura`; os das outras vão para 'não_lidos', com o
     motivo, sem calcular o SHA-256 (só o GHCNh tem 53 GB);
  3. confere o SHA-256 de TODOS os arquivos que vai ler (e dos cadastros fora da lista que receber) ANTES de ler
     qualquer um; com ao_divergir='parar' (padrão), o primeiro que não bate (ou falta) levanta ErroSHA256 e nada é lido;
     com 'registrar', o arquivo vai para 'recusados' (esperado e obtido) e não é lido;
  4. lê cada arquivo pelo formato da rede e monta as entradas de duplicatas() (duplicatas_d39.py), de qc() (qc_d39.py,
     menos a janela do dia, que só sai para as automáticas, em 'janela_das_automáticas') e dos limites (limites_d39.py: as duas chaves a mais do cadastro).

Saída (dicionário):
  'diario'        DE-1 (RASCUNHO_EMENDA3_D39.md l.589; D39 l.434): estação, rede, data (datetime.date, a data NOMINAL do
                  arquivo, antes da janela do dia e do deslocamento da DS-1), variável (nome do dicionário do SAB),
                  valor (unidade do SAB: mm, °C, %, m/s, MJ m⁻² d⁻¹), status_ana (só na ANA convencional),
                  horas_com_dado (só nas horárias). Dia ausente no arquivo = sem linha. Nas horárias, uma linha por dia
                  com ≥ 1 hora com dado na variável: as 22 horas (MH-1) são aplicadas por duplicatas() e qc()
                  (duplicatas_d39.py l.206-208; qc_d39.py l.281-285), não aqui; na janela das automáticas, pelo
                  encadeamento, antes do deslocamento.
  'janela_das_automáticas' [21/12/2026, item (6)] as automáticas do INMET na janela da escolha 1, no formato do 'diario':
                  precipitação de 10 UTC de D−1 a 10 UTC de D (rótulos 11 a 23 de D−1 e 00 a 10 de D); variáveis do ar
                  e radiação solar de 0 a 24 UTC (rótulos 01 a 23 de D e 00 de D+1). Lista vazia sem automáticas.
  'cadastro'      IT-1 (estação, rede, latitude, longitude, altitude, UF, região, trocas_de_metadado, guardada) + CE-1
                  (operadora, código_OMM, código_ICAO) + as chaves dos limites (dias_com_valor_por_ano, sem QC, TS-1;
                  altura_do_vento_m, do metadado da estação, VC-4). 'guardada' sai None: quem a preenche é a
                  rede_guardada(), antes de qc() (GQ-1), fora desta etapa. 'região' pela RE-1 (limites_d39._regioes).
                  [22/12/2026] mais trocas_de_metadado_menores, no formato de trocas_de_metadado, só como anotação.
  'fichas'        FI-1: rede, variável, unidade do valor diário no arquivo, passo (do `regras_leitura`; None sem ficha).
  'vento_medido'  VM-1: estação, rede, data, velocidade_medida (m/s, como no arquivo, antes da eq. 47), altura_m (do
                  metadado da estação; None se não houver).
  'insolação'     estação, rede, data, insolação_h: a insolação das convencionais do INMET, na data nominal (matéria-
                  prima dos pares da AN-6; os pares não são montados aqui).
  'repetidas_do_ghcnd' [22/12/2026] uma linha por estação do GHCN-Daily e regra (OM-1 ou COD-1), mesmo sem nada retirado e
                  mesmo quando a estação perde tudo e sai do cadastro: estação, rede, latitude, longitude (as do GHCN-Daily),
                  regra, rede_do_par, estação_do_par (a que fica), distância_km (None sem uma das coordenadas; vai para os
                  avisos), precipitação_que_sai ('inteira' ou 'marca de fonte S') e dias_retirados {variável: {ano: dias}}.
  'coordenadas_corrigidas' [23/12/2026] uma linha por estação corrigida: estação, rede, latitude_original,
                  longitude_original, latitude, longitude, distância_km (None sem o raio da Terra), marca "coordenada corrigida".
  'lidos', 'recusados', 'não_lidos', 'dependem_de_escolha', 'avisos': o rastro de cada arquivo e de cada ponto.

Regras seguidas (fonte entre parênteses):
  - dia das duplicatas (DE-1; §1 item 6 do RASCUNHO_EMENDA3_D39.md l.102-104; DA3-1 l.322; 4A l.306): INMET
    convencional, ANA convencional e GHCN-Daily, o dia do arquivo; INMET automáticas, precipitação de 12 a 12 UTC como
    no cache do M1 (d24_automaticas.dia_12_12: dia D = horas de 12 a 23 UTC de D e de 0 a 11 UTC de D+1, juntando os
    ZIPs anuais), variáveis do ar de 0 a 24 UTC (rótulos 00 a 23 da data, como D6.diario); ANA telemétrica, o dia
    presente no JSON (já com ≥ 22 horas, v19r.diario_ana).
  - valor do dia nas horárias (MH-1, D39 l.396-399; escolhas 16 e 17 do RASCUNHO_EMENDA3_D39.md l.58-59): soma na
    precipitação e na radiação solar (kJ m⁻² → MJ m⁻² d⁻¹, ÷ 1.000), máxima das máximas horárias, mínima das mínimas
    horárias, média das 24 horas da umidade relativa do ar e média escalar da velocidade medida.
  - [21/12/2026] radiação solar das automáticas (Emenda da radiação solar das automáticas, PROTOCOLO_D39, fim do
    arquivo; D6, decisiva_d6.py l.100-101): o dia (0 a 24 UTC, rótulos 00 a 23) tem valor só com as 12 horas de 10 a
    21 UTC com valor; as horas sem valor fora de 10–21 UTC contam como 0; o valor é a soma ÷ 1.000; horas_com_dado =
    24 (as 24 horas têm valor: medido ou 0 pela emenda), para que a MH-1 das outras variáveis (≥ 22 horas, aplicada
    em duplicatas() e qc()) não tire o dia; um aviso por estação dá as horas contadas como 0 e em quantos dias.
  - [21/12/2026] regras_leitura_registradas(): as escolhas do responsável que entram pelo regras_leitura (nomes das
    redes, (4); ghcnd_q_flag e ghcnd_m_flag 'descartar', (7) e (8); registro/SAB_V2_DECISOES.md, commit 68f942a). O
    chamador acrescenta o que ainda não está registrado (altura do anemômetro da ficha, passo da ficha, cadastros fora
    da lista); montar() continua sem nada embutido.
  - velocidade do vento a 2 m (escolha 17; escolha 7-1; VC-4, D39 l.594): eq. 47 da FAO-56, u2 = uz·4,87/ln(67,8z−5,42),
    com a altura do metadado da estação ou, sem ela, a da ficha da rede (`regras_leitura`); sem nenhuma, a estação fica
    fora da velocidade do vento a 2 m (a velocidade medida entra no vento_medido assim mesmo, VM-1).
  - nenhuma faixa física, nenhum filtro de qualidade: valores fora do físico ficam para qc() (D39 item 5). Só os
    códigos de ausência do arquivo viram ausência ('', 'null', '-9999'; na Hidroweb, -1 do .npz).
  - [21/12/2026] arquivo ruim (❌1): cada arquivo da lista (cada ZIP) é conferido inteiro antes de entrar; se um CSV de
    dados (ou uma linha) dele estiver fora do formato, o arquivo inteiro vai para 'não_lidos' com o motivo e nada dele
    entra no diário, no cadastro, no vento medido nem na insolação. No ZIP do BDMEP, só os membros dados_*_D_*.csv
    são de dados; os outros .csv vão para os avisos e não derrubam o ZIP.
  - [21/12/2026] GHCN-Daily: q_flag ('ghcnd_q_flag') e m_flag ('ghcnd_m_flag') pelo regras_leitura ('manter' ou
    'descartar'); sem uma das duas escolhas, a rede não é lida e o ponto vai para 'dependem_de_escolha'.
  - [21/12/2026, 22:27:00 UTC, item (3)] cadastro do GHCN-Daily (escolha (c), 9bfc88d): latitude, longitude e
    altitude do ghcnd-stations.txt; sem o arquivo em cadastros_fora_da_lista, ou com o SHA-256 recusado, as séries
    ficam sem cadastro e o ponto vai para 'dependem_de_escolha' (como antes); estação sem linha, ou com latitude ou
    longitude ilegível, vai para os avisos e fica fora do cadastro.
  - [22/12/2026] OM-1 (PROTOCOLO_D39, nota datada de 22/12/2026, nº 281; 'ghcnd_mesmo_número_da_OMM': 'retirar'): a estação do
    GHCN-Daily com o número da OMM (posições 81-85 do ghcnd-stations.txt) igual ao código de uma convencional do INMET, a
    qualquer distância, perde a temperatura máxima e a mínima do ar inteiras; a precipitação sai inteira se o código da
    estação termina com o número e, se não termina, só nos valores com a marca de fonte S (7º campo da série).
  - [22/12/2026] COD-1 (a mesma emenda, nota do nº 313; 'ghcnd_mesmo_código_da_ANA': 'retirar'): a estação do GHCN-Daily com o
    código `BR00` e 7 algarismos (o que inclui `BR0000` e 5) que, sem os zeros à esquerda, é o de um posto convencional da ANA
    com série na lista, também sem os zeros à esquerda, perde a precipitação inteira, a qualquer distância; as temperaturas não
    mudam por ela. Nas estações das duas regras, a OM-1 vem primeiro e cada dia retirado conta uma vez.
    Com 'manter', a regra não é aplicada; sem uma das duas chaves, a rede não é lida, como no q_flag. As duas saem antes de o
    valor entrar no diário, isto é, antes das duplicatas; o que o q_flag, o m_flag ou o -9999 já tiravam não conta.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ nome da rede no diário: vem do `regras_leitura` ('nome_da_rede'), nada embutido; os nomes dos testes são
    'INMET convencional', 'INMET automática', 'ANA convencional', 'ANA telemétrica', 'GHCN-Daily'.
  ⚠ [22/12/2026] OM-1 e COD-1: os códigos das convencionais do INMET são os dos nomes dados_<código>_D_*.csv do ZIP, e os dos
    postos, os dos nomes dos arquivos da lista (o par conta mesmo que a série que fica não seja lida; vai para os avisos). Sem o
    ghcnd-stations.txt ou sem o ZIP (ausente ou recusado pelo SHA-256), a OM-1 não é aplicada; sem nenhum posto na lista, a
    COD-1 não é aplicada; o ponto vai para 'dependem_de_escolha'. Linha sem o campo da marca de fonte numa estação repetida:
    o arquivo não é lido.
  ⚠ linha repetida com valores diferentes nas séries diárias (dois arquivos para a mesma estação e dia): o dia sai sem
    valor, com aviso; nenhum dos dois é escolhido; com o mesmo valor, conta uma vez.
  ⚠ [21/12/2026] automáticas: a mesma hora em dois lugares (no mesmo arquivo ou em arquivos diferentes) com os mesmos
    valores conta uma vez; com valores diferentes em qualquer variável, a hora sai sem dado em todas as variáveis, com
    aviso (a regra da hora repetida no mesmo arquivo, estendida aos arquivos diferentes; caso LEI-4).
  ⚠ [21/12/2026] metadado diferente entre os CSVs da mesma automática (latitude, longitude, altitude ou UF): vai para
    trocas_de_metadado como (primeira data do arquivo com o metadado novo, texto com o que mudou), no formato
    (data, descrição) do teste_qc_d39.py l.26; o cadastro fica com o metadado do arquivo mais recente.
  ⚠ [21/12/2026] a troca de metadado é comparada sem tolerância: qualquer diferença de casas em latitude, longitude
    ou altitude entre os CSVs vira troca; uma quebra que coincide com uma troca fica confirmada no QC (qc_d39.py
    l.676-679; PROTOCOLO_D39 l.520) e a DS-1 divide a série nas trocas (l.392). Contar as trocas nos dados reais antes
    da rodada; a tolerância, se houver, é escolha do responsável. [Superado pela nota de 22/12/2026, abaixo; sem apagar
    texto.]
  ⚠ [22/12/2026, item (28) do "pode" de 11:16:35 UTC] tolerância (6-2): a troca só conta (vai para trocas_de_metadado) quando
    passa de regras_leitura['tolerância_da_troca_de_metadado'], 1 km ('distância_km', haversine com o raio do `regras`) ou 10
    m ('altitude_m'); a menor vai para a chave trocas_de_metadado_menores do cadastro, que nenhuma outra etapa lê: não divide
    a série na DS-1 (l.392) nem confirma quebra (l.520). Leitura declarada no item 1 da nota de 22/12/2026 do D39: cada
    arquivo contra o anterior, sem somar mudanças pequenas; a troca só da UF não conta; com latitude, longitude ou altitude
    faltando num só dos lados, a troca conta. A diferença de altitude é comparada com 6 casas, para o erro do ponto flutuante
    não fazer 10 m passar de 10 m. Sem a tolerância, ou sem o raio, toda diferença conta, como antes, e o ponto vai para
    'dependem_de_escolha'.
  ⚠ [21/12/2026] hora vazia num arquivo e com valor em outro conta como valores diferentes: a hora sai em todas as
    variáveis (pesa onde dois ZIPs cobrem o mesmo período, como o de 2026 do Drive e um anual de 2026).
  ⚠ [21/12/2026] CSV das automáticas sem nenhuma hora: a estação entra no cadastro e o metadado dele entra na
    comparação sem registrar troca; linha sem ';' (IndexError) ainda para a leitura inteira, como antes.
  ⚠ [21/12/2026, item (3)] GHCN-Daily: a UF fica vazia (o STATE do ghcnd-stations.txt só vale para EUA e Canadá; a
    região sai pela RE-1, a estação com UF mais próxima) e a operadora também; o código OMM fica vazio mesmo com o WMO
    ID na coluna 81-85, pela escolha (11) como registrada ("código OMM e código ICAO vazios", 68f942a); usar o WMO ID
    é escolha do responsável. A altitude é a do arquivo (ELEVATION, m), sem conferir contra o modelo de relevo.
    [22/12/2026: escolhido na OM-1, só para achar a estação repetida; o código OMM do cadastro segue vazio.]
  ⚠ [21/12/2026, item (6)] o rótulo no fim do intervalo (escolha (b), 9bfc88d) vale para todas as colunas lidas das
    automáticas: a escolha fala da "hora rotulada", sem separar variável; nas colunas sem "NA HORA ANT." (umidade
    relativa do ar e velocidade do vento horárias) o INMET não diz se o valor é da hora ou do instante. Na radiação
    solar da janela, as 12 horas exigidas pela Emenda da radiação são os rótulos 10 a 21, como no D6 (decisiva_d6.py
    l.100-101), e as horas sem valor fora deles contam como 0, com aviso próprio da janela.
    dias_com_valor_por_ano (TS-1) segue contado no 'diario' nominal.
  ⚠ [21/12/2026] as automáticas são lidas duas vezes (conferência do ZIP e leitura por estação) e o diário inteiro fica
    na memória, como antes; o tempo e a memória com os dados reais não foram medidos.
  - código_OMM e código_ICAO vazios em todas as redes lidas (CE-1: "vazios quando a fonte não os traz"; escolha (11)
    do responsável, 68f942a): o BDMEP traz "Codigo Estacao" e as automáticas "CODIGO (WMO)" com o código do INMET (ex.:
    A001), que não entram como código OMM.
  ⚠ [21/12/2026] radiação solar das automáticas: a emenda fala das horas "em branco" fora de 10–21 UTC; a leitura conta
    como 0 também a hora sem linha no CSV e a hora tirada por estar repetida com valores diferentes (como o D6, cuja
    soma pula toda hora sem valor); o aviso separa as horas em branco das outras. A hora fora de 10–21 UTC com valor
    entra na soma (como no D6).
  ⚠ [21/12/2026] radiação solar das automáticas: horas_com_dado = 24 em todo dia com valor, mesmo com horas contadas
    como 0; o número dessas horas fica só no aviso por estação.
  ⚠ ANA telemétrica: horas_com_dado sai None (o JSON só guarda o dia já com ≥ 22 horas, sem a contagem).
  ⚠ cadastro de uma estação sai mesmo sem nenhum dia com valor (dias_com_valor_por_ano = {}).

SEM Earth Engine, sem rede, sem gravar nada. Biblioteca padrão do Python e numpy (só para o .npz da Hidroweb).
A função não muda a entrada.
"""
import csv
import fnmatch
import gzip
import hashlib
import json
import math
import os
import re
import sys
import unicodedata
import zipfile
from datetime import date, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
if AQUI not in sys.path:
    sys.path.insert(0, AQUI)

P = 'precipitação'
TX = 'temperatura máxima do ar'
TN = 'temperatura mínima do ar'
UR = 'umidade relativa do ar'
VT = 'velocidade do vento a 2 m'
RS = 'radiação solar'

COLUNAS_LISTA = ('rede', 'guardado_em', 'pacote', 'arquivo', 'bytes', 'sha256', 'fonte_do_sha256')

# leitor de cada rede da lista congelada (pelo nome na coluna 'rede')
LEITORES = {
    'INMET convencionais': 'inmet_convencional',
    'INMET automáticas 2000-2025': 'inmet_automatica',
    'INMET automáticas 2026 até 30/11': 'inmet_automatica',
    'ANA Hidroweb (pluviômetros)': 'ana_convencional',
    'ANA telemétricas 2026': 'ana_telemetrica',
    'GHCN-Daily': 'ghcn_daily',
}

# redes da lista sem leitor nesta etapa, com o motivo (depende de escolha do responsável ou de formato não conferido)
NAO_LIDAS = {
    'GHCNh': 'sem leitor: horárias sem máxima e mínima da hora (a MH-1 fala em máxima das máximas), vários relatórios '
             'por hora, códigos de qualidade e precipitação nas duplicatas não fixados (depende de escolha do '
             'responsável); formato dos .psv não conferido no repositório',
    'SONDA': 'sem leitor: papel da rede nas entradas desta etapa (grade, validação ou verdade independente, D38 '
             'emenda 5 item 3.3) e janela do dia da radiação solar não fixados para a leitura (depende de escolha do '
             'responsável)',
    'BSRN': 'sem leitor: como o SONDA (papel e janela da radiação solar não fixados para a leitura)',
    'Torres LBA': 'sem leitor: papel das torres e agregação das séries de fluxo não fixados para a leitura (depende de '
                  'escolha do responsável)',
    'BR-DWGD (estações)': 'sem leitor: os .npz do BR-DWGD (pr.npz com 1,35 GB) ainda não foram abertos (ids, faltas, '
                          'colunas, memória; varredura de 21/12, etapa 7) e o papel deles nas entradas não está fixado',
    'NASA POWER': 'sem leitor: produto em grade, não estação; papel nas entradas desta etapa não fixado',
}

# FI-1: unidade do valor diário no arquivo, por leitor
UNIDADES = {
    'inmet_convencional': {P: 'mm', TX: '°C', TN: '°C', UR: '%', VT: 'm s-1'},
    'inmet_automatica': {P: 'mm', TX: '°C', TN: '°C', UR: '%', VT: 'm s-1', RS: 'kJ m-2'},
    'ana_convencional': {P: 'mm'},
    'ana_telemetrica': {P: 'mm'},
    'ghcn_daily': {P: '0,1 mm', TX: '0,1 °C', TN: '0,1 °C'},
}

AUSENTES = ('', 'null', 'NULL', '-9999', '-9999.0', '-9999,0')

# [21/12/2026] escolhas do responsável que entram pelo regras_leitura (registro/SAB_V2_DECISOES.md, item (A) do bloco
# de 21/12, commit 68f942a): (4) nomes das redes no diário; (7) q_flag e (8) m_flag do GHCN-Daily: descartar
_REGISTRADAS = {
    'nome_da_rede': {
        'INMET convencionais': 'INMET convencional',
        'INMET automáticas 2000-2025': 'INMET automática',
        'INMET automáticas 2026 até 30/11': 'INMET automática',
        'ANA Hidroweb (pluviômetros)': 'ANA convencional',
        'ANA telemétricas 2026': 'ANA telemétrica',
        'GHCN-Daily': 'GHCN-Daily',
    },
    'ghcnd_q_flag': 'descartar',
    'ghcnd_m_flag': 'descartar',
    # [22/12/2026, item (28)] escolha (6-2) de 22/12/2026 11:16:35 UTC (PROTOCOLO_D39, nota datada de 22/12/2026, item 1)
    'tolerância_da_troca_de_metadado': {'distância_km': 1.0, 'altitude_m': 10.0},
    # [22/12/2026] OM-1 (17:44:21 UTC, nº 281) e COD-1 (23:05:06 UTC, nº 313): notas datadas no fim do PROTOCOLO_D39
    'ghcnd_mesmo_número_da_OMM': 'retirar',
    'ghcnd_mesmo_código_da_ANA': 'retirar',
    # [23/12/2026] LAT-4 (22/12, nº 316) e LON-1 (23/12, nº 324): coordenada corrigida, notas datadas no fim do PROTOCOLO_D39
    'coordenadas_corrigidas': [
        {'rede': 'INMET convencionais', 'código': '83615', 'arquivo': {'latitude': -22.45, 'longitude': -52.97},
         'vale': {'latitude': -20.45, 'longitude': -52.8833}},
        {'rede': 'INMET convencionais', 'código': '83490', 'arquivo': {'latitude': -18.02, 'longitude': -41.02},
         'vale': {'latitude': -18.0167, 'longitude': -41.70}},
    ],
    # [23/12/2026] AI-1 (04:16:11 UTC, nº 323): nota datada no fim do PROTOCOLO_D39. Par de um posto convencional da ANA com
    # essa operadora e a convencional do INMET mais próxima: acima de 'distância_acima_de_km' e até 'distância_até_km'
    'postos_da_ANA_operados_pelo_INMET': {'distância_acima_de_km': 1.0, 'distância_até_km': 10.0, 'operadora': 'INMET'},
}

# [21/12/2026] Emenda da radiação solar das automáticas: horas que precisam de valor
HORAS_RAD_OBRIGATORIAS = tuple(range(10, 22))


def regras_leitura_registradas():
    """Cópia nova das escolhas registradas do regras_leitura (nomes das redes, q_flag e m_flag; [22/12/2026] a tolerância
    da troca de metadado, a OM-1 e a COD-1; [23/12/2026] as coordenadas corrigidas e a AI-1). O chamador acrescenta 'altura_do_anemômetro_da_ficha_m', 'passo_da_ficha' e 'cadastros_fora_da_lista'."""
    return json.loads(json.dumps(_REGISTRADAS))


class ErroSHA256(Exception):
    """SHA-256 de um arquivo não bate com a lista congelada (ou o arquivo falta)."""


class DependeDeEscolha(Exception):
    """Ponto que o protocolo não fixa: a leitura não escolhe."""


class FormatoInesperado(Exception):
    """O arquivo não tem o formato que o leitor da rede espera."""


# ------------------------------------------------------------------------------------------------ utilidades
def sha256_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for bloco in iter(lambda: f.read(1 << 20), b''):
            h.update(bloco)
    return h.hexdigest()


def ler_lista(caminho):
    """A lista congelada (.csv ou .csv.gz) como lista de dicionários, com as 7 colunas."""
    abre = gzip.open if caminho.endswith('.gz') else open
    with abre(caminho, 'rt', encoding='utf-8', newline='') as f:
        linhas = list(csv.DictReader(f))
    if linhas and set(linhas[0]) != set(COLUNAS_LISTA):
        raise FormatoInesperado(f'colunas da lista: {sorted(linhas[0])}')
    return linhas


def cobertura(redes):
    """Para cada rede: 'lida' (tem leitor) ou o motivo de não ser lida."""
    return {r: ('lida' if r in LEITORES else NAO_LIDAS.get(r, 'sem leitor: rede fora da lista conhecida'))
            for r in redes}


def _norm(txt):
    t = unicodedata.normalize('NFKD', str(txt))
    return ''.join(c for c in t if not unicodedata.combining(c)).upper().strip()


def _num(s):
    s = ('' if s is None else str(s)).strip()
    if s in AUSENTES:
        return None
    try:
        v = float(s.replace(',', '.'))
    except ValueError:
        return None
    return None if v == -9999 else v


def _data(s):
    s = s.strip()
    for sep in ('-', '/'):
        p = s.split(sep)
        if len(p) == 3 and all(x.isdigit() for x in p):
            if len(p[0]) == 4:
                return date(int(p[0]), int(p[1]), int(p[2]))
            if len(p[2]) == 4:
                return date(int(p[2]), int(p[1]), int(p[0]))
    if len(s) == 8 and s.isdigit():
        return date(int(s[:4]), int(s[4:6]), int(s[6:]))
    raise FormatoInesperado(f'data {s!r}')


def _u2(v, z):
    """Eq. 47 da FAO-56 (escolha 7-1): velocidade a 2 m a partir da medida a z metros."""
    return v * 4.87 / math.log(67.8 * z - 5.42)


def _ordem(x):
    return tuple(str(v).encode('utf-8') for v in x)


# ------------------------------------------------------------------------------------------------ acumulador
class _Acumulador:
    def __init__(self, regras_leitura, tabela=dict):
        self.rl = regras_leitura
        self.dia = tabela()                 # (estação, rede, data, variável) -> (valor, status, horas)
        self.conflito = set()
        self.vento = tabela()         # (estação, rede, data) -> (velocidade_medida, altura_m)
        self.insol = tabela()
        self.meta = {}                # (rede, estação) -> dados do cadastro
        self.meta_fim = {}            # (rede, estação) -> última data do arquivo que deu o metadado
        self.auto = []                # INMET automática: índice dos CSVs dos ZIPs conferidos ([21/12/2026])
        self.janela = tabela()        # janela da escolha 1 das automáticas, chave como a de self.dia ([21/12/2026])
        self.trocas = {}              # (rede, estação) -> [(data, o que mudou)] ([21/12/2026], ❌3)
        self.trocas_menores = {}      # o mesmo, das que não passam da tolerância (6-2) ([22/12/2026], item (28))
        self.raio = None              # raio da Terra (km) do `regras`, para a distância da troca ([22/12/2026])
        self.leitores_rede = {}       # rede do diário -> leitor
        self.ana_t_lista = None       # cadastro das telemétricas (ana_lista.csv)
        self.estacoes = {}            # leitor -> {(rede, estação)} lidas (ANA e GHCN)
        self.repetidas = {}           # o que repetidas_do_ghcnd() deu ([22/12/2026])
        self.pares = {}               # (rede, estação do GHCN-Daily) -> [(regra, par)] ([22/12/2026])
        self.retiradas = tabela()     # chave como a de self.dia -> posição da regra em REGRAS_DAS_REPETIDAS ([22/12/2026])
        self.avisos = []
        self.dependem = []

    def depende(self, item, rede='', onde=''):
        x = {'item': item, 'rede': rede or '', 'onde': onde}
        if x not in self.dependem:
            self.dependem.append(x)

    def aviso(self, texto):
        if texto not in self.avisos:
            self.avisos.append(texto)

    def add(self, est, rede, d, var, valor, status=None, horas=None):
        k = (est, rede, d, var)
        if k in self.conflito:
            return
        novo = (float(valor), status, horas)
        velho = self.dia.get(k)
        if velho is not None:
            if abs(velho[0] - novo[0]) <= 1e-9 and velho[1:] == novo[1:]:
                return
            del self.dia[k]
            self.conflito.add(k)
            self.aviso(f'linha repetida com valores diferentes: {rede}:{est} {var} {d}; o dia sai sem valor (⚠)')
            return
        self.dia[k] = novo

    def vento_medido(self, est, rede, d, v, altura_estacao, horas=None):
        k = (est, rede, d)
        if k in self.vento:
            if abs(self.vento[k][0] - v) > 1e-9:
                self.aviso(f'velocidade medida repetida com valores diferentes: {rede}:{est} {d}')
            return
        self.vento[k] = (v, altura_estacao)
        z = self.altura_do_vento(rede, altura_estacao)
        if z is None:
            self.depende('altura do anemômetro: sem altura no metadado da estação nem na ficha da rede (VC-4); a '
                         'estação fica fora da velocidade do vento a 2 m', rede)
            return
        self.add(est, rede, d, VT, _u2(v, float(z)), horas=horas)

    def altura_do_vento(self, rede, altura_estacao):
        """A altura da estação ou, sem ela, a da ficha da rede (VC-4); None sem nenhuma."""
        if altura_estacao is not None:
            return altura_estacao
        return (self.rl.get('altura_do_anemômetro_da_ficha_m') or {}).get(rede)

    def metadado(self, rede, est, dados, fim):
        k = (rede, est)
        if k in self.meta and self.meta[k] != dados:
            self.aviso(f'metadado diferente entre arquivos da mesma estação {rede}:{est} (⚠ fica o do arquivo mais '
                       'recente)')
            if fim is not None and self.meta_fim.get(k) is not None and fim < self.meta_fim[k]:
                return
        self.meta[k] = dados
        self.meta_fim[k] = fim


# ------------------------------------------------------------------------------------------------ repetidas do GHCN-Daily
# [22/12/2026] OM-1 e COD-1; regra: (chave do regras_leitura, rede da lista do par, o que é o par, para o aviso)
REGRAS_DAS_REPETIDAS = {
    'OM-1': ('ghcnd_mesmo_número_da_OMM', 'INMET convencionais', 'com o número da OMM de uma convencional do INMET'),
    'COD-1': ('ghcnd_mesmo_código_da_ANA', 'ANA Hidroweb (pluviômetros)', 'com o código de um posto convencional da ANA'),
}
_CODIGO_DA_ANA = re.compile(r'BR00([0-9]{7})')
_NOME_BDMEP = re.compile(r'dados_([^_]+)_D_.*\.csv', re.IGNORECASE)


def repetidas_do_ghcnd(lista, raiz, regras_leitura):
    """O que as duas regras precisam saber da lista inteira antes de ler o GHCN-Daily: 'número_da_OMM' {estação do GHCN-Daily:
    número, igual ao código de uma convencional do INMET}, 'postos_da_ANA' {código sem os zeros à esquerda: código do posto com
    série na lista} e 'dependem' [o que faltou]. Confere o SHA-256 do que abre; não lê nenhuma série."""
    rl = regras_leitura or {}
    nomes = rl.get('nome_da_rede') or {}
    out = {'número_da_OMM': {}, 'postos_da_ANA': {}, 'dependem': []}
    da_rede = {leitor: [l for l in lista if LEITORES.get(l['rede']) == leitor and l['rede'] in nomes]
               for leitor in ('ghcn_daily', 'inmet_convencional', 'ana_convencional')}
    if not da_rede['ghcn_daily']:
        return out
    if rl.get('ghcnd_mesmo_número_da_OMM') == 'retirar':
        zips = [(os.path.join(raiz, l['arquivo']), l['sha256']) for l in da_rede['inmet_convencional']]
        x = (rl.get('cadastros_fora_da_lista') or {}).get(nomes[da_rede['ghcn_daily'][0]['rede']])
        estacoes = [(x['caminho'], x['sha256'])] if x else []
        faltam = [nome for nome, arquivos in (('o ghcnd-stations.txt', estacoes), ('o ZIP das convencionais do INMET', zips))
                  if not arquivos or not all(os.path.isfile(c) and sha256_arquivo(c) == str(s).strip().lower() for c, s in arquivos)]
        if faltam:
            out['dependem'].append(f'OM-1: sem {" e ".join(faltam)} (ausente ou recusado pelo SHA-256), as estações do GHCN-Daily com '
                                   'o número da OMM de uma convencional do INMET não são conhecidas, e nada saiu por ela')
        else:
            convencionais = set()
            for caminho, _s in zips:
                with zipfile.ZipFile(caminho) as z:
                    achados = (_NOME_BDMEP.fullmatch(os.path.basename(n)) for n in z.namelist())
                    convencionais |= {m.group(1) for m in achados if m}
            with open(estacoes[0][0], encoding='utf-8', errors='replace') as f:
                for linha in f:
                    if linha[80:85].strip() in convencionais:
                        out['número_da_OMM'][linha[0:11].strip()] = linha[80:85].strip()
    if rl.get('ghcnd_mesmo_código_da_ANA') == 'retirar':
        for cod in sorted((os.path.basename(l['arquivo'])[:-4] for l in da_rede['ana_convencional']), reverse=True):
            if cod.lstrip('0'):
                out['postos_da_ANA'][cod.lstrip('0')] = cod
        if not da_rede['ana_convencional']:
            out['dependem'].append('COD-1: sem nenhum posto convencional da ANA na lista, as estações do GHCN-Daily com o código de '
                                   'um deles não são conhecidas, e nada saiu por ela')
    return out


def _pares_da_repetida(est, repetidas):
    """[(regra, código da estação que fica)] de uma estação do GHCN-Daily, a OM-1 primeiro."""
    m = _CODIGO_DA_ANA.fullmatch(est)
    pares = (('OM-1', repetidas['número_da_OMM'].get(est)),
             ('COD-1', repetidas['postos_da_ANA'].get(m.group(1).lstrip('0')) if m else None))
    return [(regra, par) for regra, par in pares if par]


def _precipitacao_que_sai(regra, est, par):
    return 'inteira' if regra == 'COD-1' or est.endswith(par) else 'marca de fonte S'


def _regra_que_tira(pares, est, var, marca):
    """A primeira regra que tira o valor, ou None."""
    for regra, par in pares:
        if var == P:
            if _precipitacao_que_sai(regra, est, par) == 'inteira' or marca == 'S':
                return regra
        elif regra == 'OM-1' and var in (TX, TN):
            return regra
    return None


def _tabela_das_repetidas(ac, nomes, fora):
    """A chave 'repetidas_do_ghcnd' da saída, ainda sem a distância, que depende do cadastro das outras redes."""
    dias = {}
    for (est, rede, d, var), i in ac.retiradas.items():
        x = dias.setdefault((rede, est, int(i)), {}).setdefault(var, {})
        x[d.year] = x.get(d.year, 0) + 1
    coord = {rede: _ghcnd_stations(fora[rede], {e for r, e in ac.pares if r == rede}, ac)
             for rede in {r for r, _e in ac.pares} if rede in fora}
    out = []
    for (rede, est), pares in sorted(ac.pares.items(), key=lambda kv: _ordem(kv[0])):
        lat, lon, _alt = coord.get(rede, {}).get(est, (None, None, None))
        for regra, par in pares:
            i = list(REGRAS_DAS_REPETIDAS).index(regra)
            out.append({'estação': est, 'rede': rede, 'latitude': lat, 'longitude': lon, 'regra': regra,
                        'rede_do_par': nomes[REGRAS_DAS_REPETIDAS[regra][1]], 'estação_do_par': par, 'distância_km': None,
                        'precipitação_que_sai': _precipitacao_que_sai(regra, est, par),
                        'dias_retirados': {v: dict(sorted(a.items())) for v, a in sorted(dias.get((rede, est, i), {}).items())}})
    return out


def _distancia_das_repetidas(repetidas, cadastro, raio, ac):
    """Preenche a distância de cada par e põe a contagem nos avisos. Separada do montar() para a leitura por partes usar as
    mesmas linhas depois de juntar, com o cadastro de todas as redes."""
    from limites_d39 import _haversine
    onde = {(c['rede'], c['estação']): (c['latitude'], c['longitude']) for c in cadastro}
    for x in repetidas:
        aqui, la = (x['latitude'], x['longitude']), onde.get((x['rede_do_par'], x['estação_do_par']))
        if la is None:
            ac.aviso(f'{x["regra"]}: {x["rede"]}:{x["estação"]} repete {x["rede_do_par"]}:{x["estação_do_par"]}, que está fora do '
                     'cadastro lido; a distância sai vazia, e o que a regra tira saiu do mesmo jeito (⚠)')
        elif raio is None or None in aqui + la:
            ac.aviso(f'{x["regra"]}: sem o raio da Terra ou sem a coordenada de uma das duas estações, há par do GHCN-Daily sem a '
                     'distância; o que a regra tira saiu do mesmo jeito (⚠)')
        else:
            x['distância_km'] = 0.0 if aqui == la else _haversine(aqui, la, raio)
    for regra, (_chave, _rede, texto) in REGRAS_DAS_REPETIDAS.items():
        dela = [x for x in repetidas if x['regra'] == regra]
        dias = {}
        for x in dela:
            for var, anos in x['dias_retirados'].items():
                dias[var] = dias.get(var, 0) + sum(anos.values())
        if dela:
            ac.aviso(f'{regra}: {len(dela)} {"estação" if len(dela) == 1 else "estações"} do GHCN-Daily {texto}; {sum(dias.values())} '
                     f'dias retirados ({", ".join(f"{n} de {v}" for v, n in sorted(dias.items())) or "nenhum"})')


# ------------------------------------------------------------------------------------------------ leitores
def _membros_csv(caminho, padrao=None, ac=None):
    """Membros .csv do ZIP, em ordem. Com `padrao` (fnmatch, sem diferença de maiúsculas), os que não casam vão para
    os avisos e não são lidos ([21/12/2026] ⚠ da revisão do item 6: BDMEP só dados_*_D_*.csv)."""
    with zipfile.ZipFile(caminho) as z:
        for nome in sorted(z.namelist()):
            if not nome.lower().endswith('.csv'):
                continue
            if padrao and not fnmatch.fnmatch(os.path.basename(nome).lower(), padrao.lower()):
                if ac is not None:
                    ac.aviso(f'{os.path.basename(caminho)}: {nome} fora do padrão {padrao}; não lido (⚠)')
                continue
            yield nome, z.read(nome).decode('latin1')


def _meta_cad(lat, lon, alt, uf, operadora=''):
    return {'latitude': lat, 'longitude': lon, 'altitude': alt, 'UF': uf, 'operadora': operadora,
            'código_OMM': '', 'código_ICAO': '', 'altura_do_vento_m': None}


_PADRAO_BDMEP = 'dados_*_D_*.csv'


def _bdmep_csv(nome, texto):
    """Um CSV do BDMEP → (estação, metadado, última data, [(data, variável, valor)]); FormatoInesperado se ruim."""
    nomes = {'PRECIPITACAO': P, 'TEMPERATURA MAXIMA': TX, 'TEMPERATURA MINIMA': TN,
             'UMIDADE RELATIVA DO AR, MEDIA': UR, 'VENTO, VELOCIDADE MEDIA': 'vento', 'INSOLACAO': 'insolação'}
    linhas = texto.splitlines()
    k = next((i for i, l in enumerate(linhas) if l.startswith('Data Medicao')), None)
    if k is None:
        raise FormatoInesperado(f'{nome}: sem a linha "Data Medicao"')
    meta = {}
    for l in linhas[:k]:
        if ':' in l:
            a, b = l.split(':', 1)
            meta[_norm(a)] = b.strip().rstrip(';').strip()
    est = meta.get('CODIGO ESTACAO')
    if not est:
        raise FormatoInesperado(f'{nome}: sem "Codigo Estacao"')
    col = {}
    for i, c in enumerate(linhas[k].split(';')):
        cn = _norm(c)
        for chave, var in nomes.items():
            if cn.startswith(chave) and var not in col.values():
                col[i] = var
                break
    fim, vals = None, []
    for l in linhas[k + 1:]:
        if not l.strip():
            continue
        x = l.split(';')
        d = _data(x[0])
        fim = d if fim is None or d > fim else fim
        for i, var in col.items():
            v = _num(x[i]) if i < len(x) else None
            if v is not None:
                vals.append((d, var, v))
    m = _meta_cad(_num(meta.get('LATITUDE')), _num(meta.get('LONGITUDE')), _num(meta.get('ALTITUDE')), None)
    return est, m, fim, vals


def _inmet_convencional(caminho, rede, ac):
    """BDMEP (decisiva_d6c_dados.ler): 'Chave: valor' no cabeçalho, depois 'Data Medicao;...', separador ';'.
    [21/12/2026] ❌1: todo o ZIP é conferido antes; um CSV de dados ruim tira o ZIP inteiro (nada dele entra)."""
    n = 0
    for nome, texto in _membros_csv(caminho, _PADRAO_BDMEP, ac):      # 1ª passada: só confere
        _bdmep_csv(nome, texto)
        n += 1
    if n == 0:
        raise FormatoInesperado('ZIP sem CSV de dados')
    for nome, texto in _membros_csv(caminho, _PADRAO_BDMEP):           # 2ª passada: lê
        est, m, fim, vals = _bdmep_csv(nome, texto)
        for d, var, v in vals:
            if var == 'vento':
                ac.vento_medido(est, rede, d, v, None)
            elif var == 'insolação':
                ac.insol[(est, rede, d)] = v
            else:
                ac.add(est, rede, d, var, v)
        ac.metadado(rede, est, m, fim)


# colunas das automáticas do INMET (posição, como decisiva_d6.ler_estacao l.76-77, e o começo do nome conferido)
_COL_AUTO = {2: ('PRECIPITA', 'chuva'), 6: ('RADIACAO GLOBAL', 'rad'), 9: ('TEMPERATURA MAXIMA NA HORA', 'tmax'),
             10: ('TEMPERATURA MINIMA NA HORA', 'tmin'), 15: ('UMIDADE RELATIVA DO AR, HORARIA', 'ur'),
             18: ('VENTO, VELOCIDADE HORARIA', 'vento')}


def _auto_csv(nome, texto):
    """Um CSV das automáticas → (estação, metadado, {(data, hora): valores}, horas repetidas com valores diferentes no
    mesmo arquivo); FormatoInesperado se ruim."""
    linhas = texto.splitlines()
    if len(linhas) < 9:
        raise FormatoInesperado(f'{nome}: menos de 9 linhas')
    meta = {}
    for l in linhas[:8]:
        if ':' in l:
            a, b = l.split(':', 1)
            meta[_norm(a)] = b.lstrip(';').strip().rstrip(';').strip()
    est = meta.get('CODIGO (WMO)')
    if not est:
        raise FormatoInesperado(f'{nome}: sem "CODIGO (WMO)"')
    cab = [_norm(c) for c in linhas[8].split(';')]
    for i, (comeco, _) in _COL_AUTO.items():
        if i >= len(cab) or not cab[i].startswith(comeco):
            raise FormatoInesperado(f'{nome}: coluna {i} não é "{comeco}"')
    horas, ruins = {}, set()
    for l in linhas[9:]:
        if not l.strip():
            continue
        x = l.split(';')
        d = _data(x[0])
        hs = x[1].strip()
        if not hs[:2].isdigit():
            raise FormatoInesperado(f'{nome}: hora {hs!r}')
        vals = {var: (_num(x[i]) if i < len(x) else None) for i, (_, var) in _COL_AUTO.items()}
        k = (d, int(hs[:2]))
        if k in horas and horas[k] != vals:
            ruins.add(k)
        horas[k] = vals
    m = _meta_cad(_num(meta.get('LATITUDE')), _num(meta.get('LONGITUDE')), _num(meta.get('ALTITUDE')),
                  meta.get('UF') or None)
    return est, m, horas, ruins


def _inmet_automatica(caminho, rede, ac):
    """[21/12/2026] Só confere o ZIP inteiro (❌1: um CSV ruim tira o ZIP) e guarda o índice (ZIP, membro, estação,
    metadado, primeira e última data); as horas são lidas por estação, juntando os ZIPs, em _automaticas_por_estacao()."""
    indice = []
    for nome, texto in _membros_csv(caminho):
        est, m, horas, _ = _auto_csv(nome, texto)
        d0 = min(k[0] for k in horas) if horas else None
        d1 = max(k[0] for k in horas) if horas else None
        indice.append({'zip': caminho, 'membro': nome, 'estação': est, 'rede': rede, 'meta': m, 'd0': d0, 'd1': d1})
    if not indice:
        raise FormatoInesperado('ZIP sem CSV')
    ac.auto.extend(indice)


_NOMES_META = {'latitude': 'latitude', 'longitude': 'longitude', 'altitude': 'altitude', 'UF': 'UF'}


def _troca_conta(antes, depois, tol, raio):
    """(6-2) → (conta?, tamanho em texto): passa de tol['distância_km'] ou de tol['altitude_m']."""
    from limites_d39 import _haversine
    p, q = ((m['latitude'], m['longitude']) for m in (antes, depois))
    za, zb = antes['altitude'], depois['altitude']
    km = 0.0 if p == q else None if None in p + q else _haversine(p, q, raio)
    m = 0.0 if za == zb else None if None in (za, zb) else round(abs(zb - za), 6)
    texto = ('distância sem valor em um dos lados' if km is None else f'{km:.3f} km') + ' e ' + (
        'altitude sem valor em um dos lados' if m is None else f'{m:g} m')
    return km is None or m is None or km > tol['distância_km'] or m > tol['altitude_m'], texto


def _janela_da_estacao(horas, est, rede, ac):
    """[21/12/2026, item (6)] Valor diário de uma automática na janela da escolha 1 (D39 l.386-388), com o rótulo da
    hora no fim do intervalo (escolha (b), 9bfc88d): a hora rotulada H de um dia cobre de H−1 a H UTC. Precipitação:
    10 UTC de D−1 a 10 UTC de D = rótulos 11 a 23 de D−1 e 00 a 10 de D. Variáveis do ar e radiação solar: 0 a 24 UTC de
    D = rótulos 01 a 23 de D e 00 de D+1. Agregação da MH-1 (soma, máxima, mínima, média); as 22 horas são
    aplicadas pelo encadeamento, antes do deslocamento."""
    um = timedelta(days=1)
    chuva, ar = {}, {}
    for (d, hh), vals in horas.items():
        if vals['chuva'] is not None:
            chuva.setdefault(d + um if hh > 10 else d, []).append(vals['chuva'])
        ar.setdefault(d if hh >= 1 else d - um, {})[hh] = vals       # cada rótulo aparece uma vez no dia
    for d, vs in chuva.items():
        ac.janela[(est, rede, d, P)] = (math.fsum(vs), None, len(vs))
    z = ac.altura_do_vento(rede, None)
    zeros = dias_rad = 0
    for d, por_h in ar.items():
        def col(c):
            return [v[c] for _, v in sorted(por_h.items()) if v[c] is not None]
        tmax, tmin, ur, ve = col('tmax'), col('tmin'), col('ur'), col('vento')
        if tmax:
            ac.janela[(est, rede, d, TX)] = (max(tmax), None, len(tmax))
        if tmin:
            ac.janela[(est, rede, d, TN)] = (min(tmin), None, len(tmin))
        if ur:
            ac.janela[(est, rede, d, UR)] = (math.fsum(ur) / len(ur), None, len(ur))
        if ve and z is not None:                                     # sem altura, o ponto já está em 'dependem' (VC-4)
            ac.janela[(est, rede, d, VT)] = (_u2(math.fsum(ve) / len(ve), float(z)), None, len(ve))
        if all(hh in por_h and por_h[hh]['rad'] is not None for hh in HORAS_RAD_OBRIGATORIAS):
            rad = col('rad')
            ac.janela[(est, rede, d, RS)] = (math.fsum(rad) / 1000.0, None, 24)
            zeros += 24 - len(rad)
            dias_rad += 1
    if zeros:                                                        # Emenda da radiação, item 1: o aviso com as horas
        ac.aviso(f'radiação solar das automáticas {rede}:{est}, janela da escolha 1: {zeros} horas sem valor fora dos '
                 f'rótulos 10–21 contadas como 0 em {dias_rad} dia(s) com valor')


def _automaticas_por_estacao(ac):
    """Lê as horas de cada estação das automáticas juntando todos os seus CSVs (dos ZIPs que passaram na conferência):
    ❌2: a mesma hora com os mesmos valores conta uma vez; com valores diferentes (no mesmo arquivo ou entre arquivos),
    a hora sai sem dado em todas as variáveis, com aviso; ❌3: a troca de metadado entre arquivos vai para
    trocas_de_metadado como (primeira data do arquivo com o metadado novo, o que mudou); o cadastro fica com o metadado
    do arquivo mais recente."""
    grupos = {}
    for x in ac.auto:
        grupos.setdefault((x['rede'], x['estação']), []).append(x)
    for (rede, est), xs in sorted(grupos.items(), key=lambda kv: _ordem(kv[0])):
        xs.sort(key=lambda x: (x['d0'] is None, x['d0'] or date.min, _ordem((x['zip'], x['membro']))))
        horas, ruins, repetidas = {}, set(), False
        meta_ant = None
        trocas, menores = [], []
        tol = ac.rl.get('tolerância_da_troca_de_metadado')                      # (6-2) ([22/12/2026], item (28))
        for x in xs:
            with zipfile.ZipFile(x['zip']) as z:
                _, m, h, r = _auto_csv(x['membro'], z.read(x['membro']).decode('latin1'))
            for k in r:
                ac.aviso(f'hora repetida com valores diferentes no mesmo arquivo: {rede}:{est} {k[0]} {k[1]:02d} UTC; '
                         'a hora sai sem dado (⚠)')
            ruins |= r
            for k, vals in h.items():
                if k in horas:
                    repetidas = True
                    if horas[k] != vals:
                        ruins.add(k)
                        ac.aviso(f'hora repetida com valores diferentes entre arquivos: {rede}:{est} {k[0]} '
                                 f'{k[1]:02d} UTC; a hora sai sem dado (⚠)')
                else:
                    horas[k] = vals
            if meta_ant is not None and m != meta_ant and x['d0'] is not None:
                mud = [f'{_NOMES_META[c]}: {meta_ant[c]} → {m[c]}' for c in _NOMES_META if m[c] != meta_ant[c]]
                texto, lista, onde = 'metadado do arquivo: ' + '; '.join(mud), trocas, 'trocas_de_metadado'
                if tol is None or ac.raio is None:
                    ac.depende('troca de metadado das automáticas: sem a tolerância no regras_leitura '
                               '(tolerância_da_troca_de_metadado) ou sem regras["raio_da_terra_km"], toda diferença conta', rede)
                else:
                    conta, tamanho = _troca_conta(meta_ant, m, tol, ac.raio)
                    texto += f' ({tamanho})'
                    if not conta:
                        lista, onde = menores, 'trocas_de_metadado_menores (não passa da tolerância)'
                lista.append((x['d0'], texto))
                ac.aviso(f'metadado diferente entre arquivos da mesma estação {rede}:{est}; troca registrada em '
                         f'{onde}; fica o do arquivo mais recente (⚠)')
            meta_ant = m
        if repetidas:
            ac.aviso(f'horas repetidas entre arquivos na estação {rede}:{est}: as iguais contam uma vez (⚠)')
        for k in ruins:
            horas.pop(k, None)
        mais_recente = max(xs, key=lambda x: (x['d1'] or date.min, _ordem((x['zip'], x['membro']))))
        ac.metadado(rede, est, mais_recente['meta'], mais_recente['d1'])
        if trocas:
            ac.trocas[(rede, est)] = trocas
        if menores:
            ac.trocas_menores[(rede, est)] = menores
        # variáveis do ar e radiação solar: dia de 0 a 24 UTC (rótulos 00 a 23 da data)
        por_dia, p12 = {}, {}
        for (d, hh), vals in horas.items():
            por_dia.setdefault(d, []).append(vals)
            if vals['chuva'] is not None:          # precipitação: dia 12–12 UTC (cache do M1)
                dia = d if hh >= 12 else d - timedelta(days=1)
                s = p12.setdefault(dia, [0.0, 0])
                s[0] += vals['chuva']
                s[1] += 1
        zeros_branco = zeros_outros = dias_rad = 0
        for d, vs in sorted(por_dia.items()):
            def col(c):
                return [v[c] for v in vs if v[c] is not None]
            tmax, tmin, ur, ve = col('tmax'), col('tmin'), col('ur'), col('vento')
            # [21/12/2026] Emenda da radiação solar das automáticas: as 12 horas de 10 a 21 UTC com valor; as horas
            # sem valor fora disso contam como 0 (D6, decisiva_d6.py l.100-101)
            rad = None
            if all((d, hh) in horas and horas[(d, hh)]['rad'] is not None for hh in HORAS_RAD_OBRIGATORIAS):
                rad = [horas[(d, hh)]['rad'] for hh in range(24)
                       if (d, hh) in horas and horas[(d, hh)]['rad'] is not None]
                for hh in range(24):
                    if (d, hh) in horas and horas[(d, hh)]['rad'] is not None:
                        continue
                    if (d, hh) in horas:
                        zeros_branco += 1
                    else:
                        zeros_outros += 1
                dias_rad += 1
            if tmax:
                ac.add(est, rede, d, TX, max(tmax), horas=len(tmax))
            if tmin:
                ac.add(est, rede, d, TN, min(tmin), horas=len(tmin))
            if ur:
                ac.add(est, rede, d, UR, sum(ur) / len(ur), horas=len(ur))
            if rad is not None:
                ac.add(est, rede, d, RS, sum(rad) / 1000.0, horas=24)
            if ve:
                ac.vento_medido(est, rede, d, sum(ve) / len(ve), None, horas=len(ve))
        for dia, (s, n) in sorted(p12.items()):
            ac.add(est, rede, dia, P, s, horas=n)
        _janela_da_estacao(horas, est, rede, ac)                    # [21/12/2026, item (6)] janela da escolha 1
        if zeros_branco + zeros_outros:
            ac.aviso(f'radiação solar das automáticas {rede}:{est}: {zeros_branco + zeros_outros} horas sem valor fora '
                     f'de 10–21 UTC contadas como 0 em {dias_rad} dia(s) com valor ({zeros_branco} em branco, '
                     f'{zeros_outros} sem linha ou com hora repetida diferente) (Emenda da radiação solar das '
                     'automáticas, 21/12/2026)')


def _ana_convencional(caminho, rede, ac):
    """Hidroweb (d17_postos.serie): val em décimos de mm (-1 = sem valor), st = status, de 01/01/1961 a 31/12/2026."""
    import numpy as np
    dia0 = date(1961, 1, 1).toordinal()
    ndias = date(2026, 12, 31).toordinal() - dia0 + 1
    with np.load(caminho, allow_pickle=False) as z:
        if 'val' not in z or 'st' not in z:
            raise FormatoInesperado('npz sem val ou st')
        val, st = z['val'], z['st']
    if len(val) != ndias or len(st) != ndias:
        raise FormatoInesperado(f'npz com {len(val)} dias (esperado {ndias})')
    est = os.path.basename(caminho)[:-4]
    for i in np.flatnonzero(val >= 0):
        ac.add(est, rede, date.fromordinal(dia0 + int(i)), P, int(val[i]) / 10.0, status=int(st[i]))
    ac.estacoes.setdefault('ana_convencional', set()).add((rede, est))


def _ana_telemetrica(caminho, rede, ac):
    nome = os.path.basename(caminho)
    if nome == 'ana_lista.csv':
        with open(caminho, encoding='utf-8', newline='') as f:
            ac.ana_t_lista = {x['codigo']: x for x in csv.DictReader(f)}
        return
    if not nome.endswith('.json'):
        raise FormatoInesperado(f'arquivo {nome}')
    with open(caminho, encoding='utf-8') as f:
        d = json.load(f)
    if not isinstance(d, dict):
        raise FormatoInesperado('JSON não é um dicionário data → valor')
    est = nome[:-5]
    vals = [(_data(k), float(v)) for k, v in d.items() if v is not None]    # [21/12/2026] confere tudo antes (❌1)
    for dd, v in vals:
        ac.add(est, rede, dd, P, v)
    ac.estacoes.setdefault('ana_telemetrica', set()).add((rede, est))


def _ghcn_daily(caminho, rede, ac):
    """by_station do GHCN-Daily (ID,AAAAMMDD,ELEMENTO,VALOR,M,Q,S,HORA; valores em décimos).
    [21/12/2026] ❌4: o m_flag (M) segue o 'ghcnd_m_flag' do regras_leitura, como o q_flag; ❌1: o arquivo é conferido
    inteiro antes de entrar."""
    if os.path.basename(caminho) == 'ghcnd-stations.txt':          # [21/12/2026, 23:02:35 UTC, item (2)]
        ac.aviso('GHCN-Daily: ghcnd/ghcnd-stations.txt da lista congelada é o cadastro, não uma série; não lido '
                 'como série (o cadastro vem de cadastros_fora_da_lista)')
        return
    pol = ac.rl.get('ghcnd_q_flag')
    if pol not in ('manter', 'descartar'):
        raise DependeDeEscolha('ghcnd_q_flag: o que fazer com os valores com q_flag do GHCN-Daily (manter ou '
                               'descartar) não está fixado')
    pol_m = ac.rl.get('ghcnd_m_flag')
    if pol_m not in ('manter', 'descartar'):
        raise DependeDeEscolha('ghcnd_m_flag: o que fazer com os valores com m_flag do GHCN-Daily (manter ou '
                               'descartar; por exemplo P, faltante presumido zero) não está fixado')
    for regra, (chave, _rede, texto) in REGRAS_DAS_REPETIDAS.items():                 # [22/12/2026]
        if ac.rl.get(chave) not in ('manter', 'retirar'):
            raise DependeDeEscolha(f'{chave}: o que fazer com as estações do GHCN-Daily {texto} (manter ou retirar, {regra}) não está '
                                   'fixado')
    elems = {'PRCP': P, 'TMAX': TX, 'TMIN': TN}
    vals, saem, pares = [], [], {}
    with gzip.open(caminho, 'rt', encoding='utf-8', newline='') as f:
        for x in csv.reader(f):
            if not x or x[0] == 'ID':
                continue
            if len(x) < 6:
                raise FormatoInesperado(f'linha com {len(x)} campos')
            if x[0] not in pares:                                                     # [22/12/2026] OM-1 e COD-1
                pares[x[0]] = _pares_da_repetida(x[0], ac.repetidas)
            if pares[x[0]] and len(x) < 7:
                raise FormatoInesperado('linha sem o campo da marca de fonte numa estação repetida (OM-1 e COD-1)')
            if x[2] not in elems:
                continue
            v = _num(x[3])
            if v is None or (x[5].strip() and pol == 'descartar') or (x[4].strip() and pol_m == 'descartar'):
                continue
            regra = _regra_que_tira(pares[x[0]], x[0], elems[x[2]], x[6].strip()) if pares[x[0]] else None
            if regra:
                saem.append(((x[0], rede, _data(x[1]), elems[x[2]]), list(REGRAS_DAS_REPETIDAS).index(regra)))
                continue
            vals.append((x[0], _data(x[1]), elems[x[2]], v / 10.0))
    ac.pares.update({(rede, est): p for est, p in pares.items() if p})
    for k, i in saem:                                                                 # cada dia conta uma vez, na primeira regra
        ac.retiradas[k] = min(i, ac.retiradas.get(k, i))
    for est, d, var, v in vals:
        ac.add(est, rede, d, var, v)
        ac.estacoes.setdefault('ghcn_daily', set()).add((rede, est))


def _ghcnd_stations(caminho, estacoes, ac):
    """[21/12/2026, item (3)] ghcnd-stations.txt (colunas fixas do readme da NOAA): {ID: (lat, lon, alt)} só das
    `estacoes`; ELEVATION -999.9 = ausente; linha com latitude ou longitude ilegível fica de fora (o chamador avisa)."""
    out = {}
    with open(caminho, encoding='utf-8', errors='replace') as f:
        for linha in f:
            ident = linha[0:11].strip()
            if ident not in estacoes:
                continue
            lat, lon, alt = _num(linha[12:20]), _num(linha[21:30]), _num(linha[31:37])
            if lat is None or lon is None:
                continue
            out[ident] = (lat, lon, None if alt is None or alt <= -999 else alt)
    return out


_FUNCOES = {'inmet_convencional': _inmet_convencional, 'inmet_automatica': _inmet_automatica,
            'ana_convencional': _ana_convencional, 'ana_telemetrica': _ana_telemetrica, 'ghcn_daily': _ghcn_daily}


def ler_arquivo(linha, caminho, rede, ac):
    """Lê um arquivo já conferido pelo SHA-256, pelo leitor da rede da lista."""
    leitor = LEITORES[linha['rede']]
    ac.leitores_rede.setdefault(rede, leitor)
    _FUNCOES[leitor](caminho, rede, ac)


# ------------------------------------------------------------------------------------------------ coordenadas corrigidas
def _corrige_coordenadas(cad, nomes, rl, raio, ac):
    """[23/12/2026] Troca, no cadastro montado {(rede, código): metadado}, a latitude e a longitude das estações do
    regras_leitura['coordenadas_corrigidas'] (LAT-4 e LON-1), só quando o arquivo traz a coordenada original; devolve a tabela
    'coordenadas_corrigidas', com o original ao lado."""
    correcoes = rl.get('coordenadas_corrigidas')
    if correcoes is None:
        rede = nomes.get('INMET convencionais')
        if any(r == rede for r, _e in cad):
            ac.depende('coordenadas_corrigidas: sem a chave no regras_leitura, as coordenadas corrigidas (LAT-4 e LON-1) não '
                       'são aplicadas', rede)
        return []
    out = []
    for x in correcoes:
        rede, est = nomes.get(x['rede']), x['código']
        m = cad.get((rede, est))
        if m is None:
            continue
        lat0, lon0, velho = m['latitude'], m['longitude'], x['arquivo']
        if lat0 is None or lon0 is None or abs(lat0 - velho['latitude']) > 1e-9 or abs(lon0 - velho['longitude']) > 1e-9:
            ac.aviso(f'coordenada não corrigida: {rede}:{est} veio com ({lat0}; {lon0}) no arquivo, e a correção é para '
                     f'({velho["latitude"]}; {velho["longitude"]})')
            continue
        lat, lon = x['vale']['latitude'], x['vale']['longitude']
        m['latitude'], m['longitude'] = lat, lon
        km = None
        if raio is None:
            ac.aviso(f'{rede}:{est}: sem o raio da Terra, a distância da coordenada corrigida sai vazia')
        else:
            from limites_d39 import _haversine
            km = _haversine((lat0, lon0), (lat, lon), raio)
        ac.aviso(f'coordenada corrigida: {rede}:{est} passa de ({lat0}; {lon0}) para ({lat}; {lon}); o original fica na tabela '
                 'coordenadas_corrigidas')
        out.append({'estação': est, 'rede': rede, 'latitude_original': lat0, 'longitude_original': lon0, 'latitude': lat,
                    'longitude': lon, 'distância_km': km, 'marca': 'coordenada corrigida'})
    return sorted(out, key=lambda x: _ordem((x['rede'], x['estação'])))


# ------------------------------------------------------------------------------------------------ postos do INMET (AI-1)
FAIXAS_DOS_POSTOS = ('até 1 km', 'de 1 a 10 km', 'mais de 10 km', 'empate')


def postos_do_inmet(cadastro, nomes, rl, raio, ac):
    """[23/12/2026] AI-1: para cada posto convencional da ANA com a operadora da regra, a convencional do INMET mais próxima
    (haversine com o raio do `regras`) e a faixa. `cadastro` é a lista montada. Devolve {posto: linha}, com os dias ainda por
    contar (fecha_linha_do_posto); {} sem posto operado ou quando falta entrada (o ponto vai para "depende de escolha")."""
    ana, inmet = nomes.get('ANA Hidroweb (pluviômetros)'), nomes.get('INMET convencionais')
    regra = (rl or {}).get('postos_da_ANA_operados_pelo_INMET')
    postos = [c for c in cadastro if c['rede'] == ana]
    if regra is None:
        if postos:
            ac.depende('AI-1: sem a chave postos_da_ANA_operados_pelo_INMET no regras_leitura, nenhum dia é retirado dos '
                       'postos da ANA operados pelo INMET', ana)
        return {}
    operados = [c for c in postos if str(c.get('operadora') or '').strip() == regra['operadora']]
    if not operados:
        return {}
    conv = [c for c in cadastro if c['rede'] == inmet]
    falta = ('sem o raio da Terra no `regras`' if raio is None else
             'sem as convencionais do INMET no cadastro' if not conv else
             'há convencional do INMET sem coordenada' if any(c['latitude'] is None or c['longitude'] is None
                                                              for c in conv) else None)
    if falta:
        ac.depende(f'AI-1: {falta}; nenhum dia é retirado dos postos da ANA operados pelo INMET', ana)
        return {}
    from limites_d39 import _haversine
    out = {}
    for c in operados:
        if c['latitude'] is None or c['longitude'] is None:
            ac.depende(f'AI-1: posto {c["estação"]} sem coordenada no inventário; nenhum dia dele é retirado', ana)
            continue
        aqui = (c['latitude'], c['longitude'])
        dist = [(0.0 if aqui == (k['latitude'], k['longitude']) else _haversine(aqui, (k['latitude'], k['longitude']), raio),
                 k['estação']) for k in conv]
        km = min(d for d, _ in dist)
        perto = sorted((e for d, e in dist if d == km), key=_ordem)
        faixa = ('até 1 km' if km <= regra['distância_acima_de_km'] else
                 'de 1 a 10 km' if km <= regra['distância_até_km'] else 'mais de 10 km')
        est = perto[0]
        if len(perto) > 1:
            if faixa == 'de 1 a 10 km':
                faixa, est = 'empate', None
                ac.depende(f'AI-1: posto {c["estação"]} à mesma distância de {", ".join(perto)}; nenhum dia dele é retirado',
                           ana)
        out[c['estação']] = {'rede': ana, 'posto': c['estação'], 'rede_do_par': inmet, 'convencional': est, 'distância_km': km, 'faixa': faixa,
                             'dias_retirados_por_ano': {}, 'dias_retirados': 0, 'dias_que_ficam': 0}
    return out


def fecha_linha_do_posto(linha, dias_do_posto, dias_da_convencional):
    """Preenche os dias da linha e devolve os dias (com valor no posto ou não) a retirar: os que a convencional tem com
    valor, só na faixa de 1 a 10 km. `dias_do_posto` = {data: tem valor}."""
    fora = {d for d in dias_do_posto if d in dias_da_convencional} if linha['faixa'] == 'de 1 a 10 km' else set()
    por_ano = {}
    for d in sorted(fora):
        if dias_do_posto[d]:
            por_ano[d.year] = por_ano.get(d.year, 0) + 1
    linha.update(dias_retirados_por_ano=por_ano, dias_retirados=sum(por_ano.values()),
                 dias_que_ficam=sum(1 for d, tem in dias_do_posto.items() if tem and d not in fora))
    return fora


def avisa_postos_do_inmet(linhas, ac):
    if linhas:
        n = {f: sum(1 for x in linhas if x['faixa'] == f) for f in FAIXAS_DOS_POSTOS}
        ac.aviso(f'AI-1: {len(linhas)} postos da ANA operados pelo INMET; da convencional mais próxima, '
                 + ', '.join(f'{n[f]} a {f}' if f != 'empate' else f'{n[f]} com empate' for f in FAIXAS_DOS_POSTOS if n[f])
                 + f'; {sum(x["dias_retirados"] for x in linhas)} dias retirados dos postos, {sum(1 for x in linhas if x["dias_retirados"] and not x["dias_que_ficam"])} deles sem nenhum dia')


def _tira_dos_postos_do_inmet(cad, nomes, rl, raio, ac):
    """AI-1 na leitura inteira: tira de ac.dia os dias dos postos; devolve a tabela 'postos_da_ANA_do_INMET'."""
    ana, inmet = nomes.get('ANA Hidroweb (pluviômetros)'), nomes.get('INMET convencionais')
    cadastro = [{'rede': r, 'estação': e, **m} for (r, e), m in cad.items()]
    pares = postos_do_inmet(cadastro, nomes, rl, raio, ac)
    if not pares:
        return []
    dos_postos, das_conv = {}, {}
    querem = {x['convencional'] for x in pares.values()}
    for (est, rede, d, var), (v, _st, _h) in ac.dia.items():
        if var != P:
            continue
        tem = v is not None and v == v
        if rede == ana and est in pares:
            dos_postos.setdefault(est, {})[d] = tem
        elif rede == inmet and est in querem and tem:
            das_conv.setdefault(est, set()).add(d)
    for est, linha in pares.items():
        for d in fecha_linha_do_posto(linha, dos_postos.get(est, {}), das_conv.get(linha['convencional'], set())):
            del ac.dia[(est, ana, d, P)]
    linhas = [pares[e] for e in sorted(pares, key=_ordem)]
    avisa_postos_do_inmet(linhas, ac)
    return linhas


# ------------------------------------------------------------------------------------------------ montagem
def _regiao_do_cadastro(cadastro, regras, ac):
    """Preenche a 'região' do cadastro inteiro (RE-1). [22/12/2026, item (29)] Separada do montar() para a leitura por partes
    usar as mesmas linhas depois de juntar; nada mudou nela."""
    if regras and 'uf' in regras and 'raio_da_terra_km' in regras:
        import limites_d39                              # RE-1 (D39 l.640): pela UF; sem UF, a da estação mais próxima
        com_coord = [c for c in cadastro if c['latitude'] is not None and c['longitude'] is not None]
        unicos = len({c['estação'] for c in com_coord}) == len(com_coord)
        if not unicos:
            ac.aviso('códigos repetidos entre redes: o desempate da RE-1 usa "(rede, código)" no lugar do código (⚠)')
        reg = limites_d39._regioes([dict(c, estação=(c['estação'] if unicos else (c['rede'], c['estação'])))
                                    for c in com_coord], regras)
        for c in com_coord:
            c['região'] = reg.get(c['estação'] if unicos else (c['rede'], c['estação']))
    else:
        ac.depende('região do cadastro: sem regras["uf"] e regras["raio_da_terra_km"] (RE-1) a região fica vazia')


def montar(lista, raiz, regras_leitura, regras=None, ao_divergir='parar', tabela=dict, repetidas=None):
    """Confere o SHA-256 e lê os arquivos da lista congelada que estão em `raiz` (raiz/<coluna arquivo>); monta as
    entradas. `regras_leitura` (o que o protocolo não fixa ou a ficha ainda não traz; vem do responsável):
      'nome_da_rede' {rede da lista: rede no diário}; 'altura_do_anemômetro_da_ficha_m' {rede: m} (VC-4);
      'passo_da_ficha' {(rede, variável): passo} (FI-1); 'ghcnd_q_flag' ('manter' ou 'descartar');
      'ghcnd_m_flag' ('manter' ou 'descartar'; [21/12/2026]);
      'tolerância_da_troca_de_metadado' {'distância_km', 'altitude_m'} (6-2; [22/12/2026]);
      'ghcnd_mesmo_número_da_OMM' e 'ghcnd_mesmo_código_da_ANA' ('manter' ou 'retirar'; OM-1 e COD-1; [22/12/2026]);
      'coordenadas_corrigidas' [{'rede' (da lista), 'código', 'arquivo' {latitude, longitude}, 'vale' {latitude,
      longitude}}] (LAT-4 e LON-1; [23/12/2026]);
      'cadastros_fora_da_lista' {rede: {'caminho', 'sha256'}} (inventário da Hidroweb; [21/12/2026] ghcnd-stations.txt
      do GHCN-Daily).
    `regras`: o da IT-1 (usa 'horas_mínimas_do_dia', 'raio_da_terra_km' e 'uf').
    `tabela`: [22/12/2026, item (29)] onde as linhas ficam enquanto são lidas: dict (a saída acima) ou a Tabela do
      leitura_volume_d39.py; com ela, 'diario', 'janela_das_automáticas', 'vento_medido' e 'insolação' saem como as próprias
      tabelas, sem virar listas.
    `repetidas`: [22/12/2026] só para a leitura por partes: o repetidas_do_ghcnd() da lista inteira, quando `lista` é uma parte;
      a distância dos pares e a contagem nos avisos ficam para o juntar(), que tem o cadastro de todas as redes."""
    if ao_divergir not in ('parar', 'registrar'):
        raise ValueError("ao_divergir deve ser 'parar' ou 'registrar'")
    rl = regras_leitura or {}
    nomes = rl.get('nome_da_rede') or {}
    ac = _Acumulador(rl, tabela)
    ac.raio = (regras or {}).get('raio_da_terra_km')
    recusados, nao_lidos, lidos = [], [], []

    # (1) quais arquivos serão lidos
    a_ler = []
    for linha in lista:
        r = linha['rede']
        if r not in LEITORES:
            nao_lidos.append({'arquivo': linha['arquivo'], 'rede': r, 'motivo': cobertura([r])[r]})
        elif r not in nomes:
            nao_lidos.append({'arquivo': linha['arquivo'], 'rede': r,
                              'motivo': 'depende de escolha do responsável: nome da rede no diário (nome_da_rede)'})
            ac.depende('nome_da_rede: nome da rede no diário', r)
        else:
            a_ler.append(linha)

    # (2) SHA-256 de todos os que serão lidos, e dos cadastros fora da lista, antes de ler qualquer um
    def confere(arquivo, rede, caminho, esperado):
        obtido = sha256_arquivo(caminho) if os.path.isfile(caminho) else None
        if obtido is not None and obtido == str(esperado).strip().lower():
            return True
        rec = {'arquivo': arquivo, 'rede': rede, 'sha256_esperado': esperado, 'sha256_obtido': obtido,
               'motivo': 'arquivo ausente' if obtido is None else 'SHA-256 não bate'}
        if ao_divergir == 'parar':
            raise ErroSHA256(f'{arquivo} ({rede}): {rec["motivo"]}; esperado {esperado}, obtido {obtido}')
        recusados.append(rec)
        return False

    conferidos = [(linha, os.path.join(raiz, linha['arquivo'])) for linha in a_ler]
    conferidos = [(linha, cam) for linha, cam in conferidos
                  if confere(linha['arquivo'], linha['rede'], cam, linha['sha256'])]
    fora = {}
    for rede, x in (rl.get('cadastros_fora_da_lista') or {}).items():
        if confere(x['caminho'], rede, x['caminho'], x['sha256']):
            fora[rede] = x['caminho']
        else:
            ac.depende(f'cadastro de {rede}: o arquivo fora da lista foi recusado pelo SHA-256', rede)

    ac.repetidas = repetidas_do_ghcnd(lista, raiz, rl) if repetidas is None else repetidas        # [22/12/2026] OM-1 e COD-1
    for item in ac.repetidas['dependem']:
        ac.depende(item, nomes['GHCN-Daily'])

    # (3) leitura
    for linha, cam in conferidos:
        rede = nomes[linha['rede']]
        try:
            ler_arquivo(linha, cam, rede, ac)
        except DependeDeEscolha as e:
            nao_lidos.append({'arquivo': linha['arquivo'], 'rede': linha['rede'],
                              'motivo': f'depende de escolha do responsável: {e}'})
            ac.depende(str(e), rede)
            continue
        except FormatoInesperado as e:
            nao_lidos.append({'arquivo': linha['arquivo'], 'rede': linha['rede'], 'motivo': f'formato inesperado: {e}'})
            continue
        lidos.append({'arquivo': linha['arquivo'], 'rede': linha['rede'], 'sha256': linha['sha256']})

    # automáticas: horas de cada estação juntando os ZIPs conferidos (depois de todos os ZIPs; [21/12/2026] ❌1-❌3)
    _automaticas_por_estacao(ac)

    # (4) cadastro
    cad = {k: dict(m) for k, m in ac.meta.items()}
    for rede, est in sorted(ac.estacoes.get('ana_convencional', ()), key=_ordem):
        if rede not in fora:
            ac.depende('cadastro da ANA convencional: o inventário (pesquisa/dados/d17/inventario.csv) não está na '
                       'lista congelada; entra só com o caminho e o SHA-256 em cadastros_fora_da_lista', rede)
            continue
        if not hasattr(ac, 'inventario'):
            with open(fora[rede], encoding='utf-8', newline='') as f:
                ac.inventario = {str(x['codigo']).strip(): x for x in csv.DictReader(f)}
            ac.depende('altitude da ANA convencional: o inventário não traz altitude (modelo de relevo, fora desta '
                       'etapa)', rede)
        x = ac.inventario.get(est)
        if x is None:
            ac.aviso(f'{rede}:{est} sem linha no inventário; fica fora do cadastro')
            continue
        cad[(rede, est)] = _meta_cad(_num(x.get('lat')), _num(x.get('lon')), None, x.get('uf') or None,
                                     x.get('operadora') or '')
    for rede, est in sorted(ac.estacoes.get('ana_telemetrica', ()), key=_ordem):
        if ac.ana_t_lista is None:
            ac.depende('cadastro da ANA telemétrica: o ana_lista.csv não foi lido', rede)
            continue
        x = ac.ana_t_lista.get(est)
        if x is None:
            ac.aviso(f'{rede}:{est} sem linha no ana_lista.csv; fica fora do cadastro')
            continue
        cad[(rede, est)] = _meta_cad(_num(x.get('lat')), _num(x.get('lon')), _num(x.get('alt')), x.get('uf') or None,
                                     x.get('operadora') or '')
    for rede in sorted({r for r, _ in ac.estacoes.get('ghcn_daily', ())}):
        if rede not in fora:
            ac.depende('cadastro do GHCN-Daily: as coordenadas não estão nas séries, e o ghcnd-stations.txt da '
                       'lista congelada não é lido daqui; entra só com o caminho e o SHA-256 em '
                       'cadastros_fora_da_lista; as séries ficam sem cadastro', rede)
            continue
        estacoes = {e for r, e in ac.estacoes['ghcn_daily'] if r == rede}      # [21/12/2026, item (3)]
        lidas = _ghcnd_stations(fora[rede], estacoes, ac)
        for est in sorted(estacoes):
            x = lidas.get(est)
            if x is None:
                ac.aviso(f'{rede}:{est} sem linha legível no ghcnd-stations.txt; fica fora do cadastro')
                continue
            cad[(rede, est)] = _meta_cad(x[0], x[1], x[2], None, '')

    # [23/12/2026] antes da região e da distância dos pares da OM-1 e da COD-1
    corrigidas = _corrige_coordenadas(cad, nomes, rl, ac.raio, ac)

    # [23/12/2026] AI-1: depois da OM-1, da COD-1 e das coordenadas corrigidas, antes da contagem de dias e das duplicatas. Na
    # leitura por partes (repetidas dadas), o posto e a convencional caem em partes diferentes: a retirada é no juntar()
    rede_ana = nomes.get('ANA Hidroweb (pluviômetros)')
    if rl.get('postos_da_ANA_operados_pelo_INMET') is not None and rede_ana not in fora and ac.estacoes.get('ana_convencional'):
        ac.depende('AI-1: sem o inventário da ANA, os postos operados pelo INMET não são conhecidos, e nenhum dia deles é '
                   'retirado', rede_ana)
    do_inmet = _tira_dos_postos_do_inmet(cad, nomes, rl, ac.raio, ac) if repetidas is None else []

    horas_min = (regras or {}).get('horas_mínimas_do_dia')
    if horas_min is None:
        ac.aviso('sem regras["horas_mínimas_do_dia"]: dias_com_valor_por_ano conta só as séries diárias')
    dias = {}
    for (est, rede, d, var), (v, st, h) in ac.dia.items():
        if h is not None and (horas_min is None or h < horas_min):
            continue
        x = dias.setdefault((rede, est), {}).setdefault(var, {})
        x[d.year] = x.get(d.year, 0) + 1
    cadastro = []
    for (rede, est), m in sorted(cad.items(), key=lambda kv: _ordem(kv[0])):
        cadastro.append({'estação': est, 'rede': rede, 'latitude': m['latitude'], 'longitude': m['longitude'],
                         'altitude': m['altitude'], 'UF': m['UF'], 'região': None, 'trocas_de_metadado': list(ac.trocas.get((rede, est), [])),
                         'trocas_de_metadado_menores': list(ac.trocas_menores.get((rede, est), [])),
                         'operadora': m['operadora'], 'código_OMM': m['código_OMM'], 'código_ICAO': m['código_ICAO'],
                         'guardada': None, 'dias_com_valor_por_ano': dias.get((rede, est), {}),
                         'altura_do_vento_m': m['altura_do_vento_m']})
    _regiao_do_cadastro(cadastro, regras, ac)
    tabela_das_repetidas = _tabela_das_repetidas(ac, nomes, fora)                                 # [22/12/2026] OM-1 e COD-1
    if repetidas is None:
        _distancia_das_repetidas(tabela_das_repetidas, cadastro, ac.raio, ac)

    # (5) diário, fichas, vento medido, insolação
    if tabela is not dict:                                                     # [22/12/2026, item (29)]
        pares_da_ficha = {(rede, var) for rede, _est, var in ac.dia.chaves()}
    else:
        pares_da_ficha = {(rede, var) for _est, rede, _d, var in ac.dia}

    def chave(kv):
        (est, rede, d), resto = kv[0][:3], kv[0][3:]
        return _ordem((rede, est) + tuple(resto) + (d.isoformat(),))
    diario = ac.dia if tabela is not dict else [
              {'estação': est, 'rede': rede, 'data': d, 'variável': var, 'valor': v, 'status_ana': st,
               'horas_com_dado': h} for (est, rede, d, var), (v, st, h) in sorted(ac.dia.items(), key=chave)]
    janela = ac.janela if tabela is not dict else [
              {'estação': est, 'rede': rede, 'data': d, 'variável': var, 'valor': v, 'status_ana': st,
               'horas_com_dado': h} for (est, rede, d, var), (v, st, h) in sorted(ac.janela.items(), key=chave)]
    passos = rl.get('passo_da_ficha') or {}
    fichas = [{'rede': rede, 'variável': var, 'unidade': UNIDADES[ac.leitores_rede[rede]].get(var),
               'passo': passos.get((rede, var))}
              for rede, var in sorted(pares_da_ficha, key=_ordem)]
    vento = ac.vento if tabela is not dict else [
             {'estação': est, 'rede': rede, 'data': d, 'velocidade_medida': v, 'altura_m': z}
             for (est, rede, d), (v, z) in sorted(ac.vento.items(), key=chave)]
    insol = ac.insol if tabela is not dict else [
             {'estação': est, 'rede': rede, 'data': d, 'insolação_h': v}
             for (est, rede, d), v in sorted(ac.insol.items(), key=chave)]
    if any(c['UF'] is None for c in cadastro):
        ac.aviso('estações sem UF no arquivo (BDMEP): região pela estação com UF mais próxima (RE-1); a coordenada '
                 '(§2b.2 item 1, ≤ 50 km do Brasil) não é desta etapa')
    ac.depende('janela do dia de qc() (escolha 1) e deslocamento DS-1: etapa seguinte; a janela das automáticas sai em '
               "'janela_das_automáticas' (escolha (b), 9bfc88d); na ANA telemétrica o JSON já vem agregado por data")
    return {'diario': diario, 'janela_das_automáticas': janela, 'cadastro': cadastro, 'fichas': fichas, 'vento_medido': vento, 'insolação': insol,
            'repetidas_do_ghcnd': tabela_das_repetidas, 'coordenadas_corrigidas': corrigidas,
            'postos_da_ANA_do_INMET': do_inmet,
            'lidos': lidos, 'recusados': recusados, 'não_lidos': nao_lidos, 'dependem_de_escolha': ac.dependem,
            'avisos': ac.avisos}
