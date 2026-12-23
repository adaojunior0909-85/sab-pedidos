# [21/12/2026] Teste sintético da leitura da lista congelada da fase 1 do D39 e da montagem das entradas das etapas
# (etapa 7 da varredura de 21/12/2026). Escrito ANTES do código (regra 5 do CLAUDE.md), pelo "pode" do responsável de
# 21/12/2026 05:14:50 UTC, item (6): "escrever o código de leitura dos dados da lista congelada e de montagem das
# entradas (etapa 7), rodando só com dados sintéticos", sem commit, com teste antes. O sorteio da rede guardada fica de
# fora. SEM Earth Engine, sem rede, sem dado real (só a lista congelada do repositório é aberta, para conferir as
# colunas e as redes), sem gravar nada fora de um diretório temporário. Só a biblioteca padrão do Python e o numpy
# (para escrever o .npz da Hidroweb, no formato do pesquisa/chuva/d17_postos.py l.86-155).
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_leitura_d39.py
# Sai com código 0 só se todos os casos passarem; com código 1 se algum falhar (inclusive por NotImplementedError).
#
# O que o teste fixa (o oráculo, escrito à mão a partir dos arquivos sintéticos abaixo):
#   - o SHA-256 de cada arquivo da lista é conferido ANTES de qualquer leitura; com ao_divergir='parar', um SHA-256
#     errado (ou arquivo ausente) levanta ErroSHA256 e nada é lido; com 'registrar', o arquivo é recusado (lista
#     'recusados', com o esperado e o obtido) e o resto é lido;
#   - a saída tem o `diario` do DE-1 (data nominal do arquivo, antes da janela do dia; RASCUNHO_EMENDA3_D39.md l.589),
#     o `cadastro` da IT-1 + CE-1 + as duas chaves dos limites (teste_limites_d39.py l.35-39), as `fichas` da FI-1, o
#     `vento_medido` da VM-1, a tabela da insolação das convencionais (matéria-prima da AN-6) e as listas 'lidos',
#     'recusados', 'não_lidos' e 'dependem_de_escolha';
#   - nas séries horárias (INMET automáticas), uma linha por dia com ≥ 1 hora com dado, com 'horas_com_dado'; quem
#     aplica as 22 horas (MH-1) são duplicatas() e qc() (duplicatas_d39.py l.206-208; qc_d39.py l.281-285);
#     precipitação de 12 a 12 UTC (§1 item 6, l.102-104; d24_automaticas.dia_12_12, dia D = 12 UTC de D até 11 UTC de
#     D+1), juntando as horas de dois ZIPs anuais; variáveis do ar de 0 a 24 UTC (DA3-1; 4A; D6.diario, rótulos 00 a
#     23 da data); máxima das máximas, mínima das mínimas, média da umidade relativa do ar e da velocidade medida,
#     soma da radiação solar em kJ m⁻² levada a MJ m⁻² d⁻¹ (MH-1; escolhas 16 e 17);
#   - velocidade do vento a 2 m pela eq. 47 da FAO-56 com a altura da estação ou, sem ela, a da ficha da rede (VC-4);
#     sem nenhuma, a estação fica fora da velocidade do vento a 2 m (mas a velocidade medida entra no vento_medido);
#   - o que o protocolo não fixa não é escolhido pelo código: sem a escolha no `regras_leitura`, a rede (ou a parte)
#     não é lida e o ponto sai em 'dependem_de_escolha'. Os valores do REGRAS_LEITURA abaixo são SÓ DE TESTE.
#
# [21/12/2026, nota datada] Casos LEI-1 a LEI-7 acrescentados pelo "pode" do responsável de 21/12/2026 15:22:28 UTC,
# item (d), depois da revisão do decisor-sab do item (6) (4 ❌ e 1 ⚠), ANTES de qualquer correção do código (regra 5):
#   (❌1) CSV ruim no meio do ZIP não deixa dado do ZIP no diário nem no cadastro, e o motivo sai em não_lidos
#         (LEI-1 no ZIP do BDMEP; LEI-2 num ZIP anual das automáticas, inclusive a precipitação de 12 a 12 UTC);
#   (❌2) hora repetida com valores iguais conta uma vez em todas as variáveis, inclusive na precipitação de 12 a 12
#         UTC (LEI-3, cópia do ZIP); com valores diferentes, fica sem valor (LEI-4: a hora sai sem dado em todas as
#         variáveis, como a regra da hora repetida no mesmo arquivo já declarada no leitura_d39.py);
#   (❌3) troca de metadado entre ZIPs vai para trocas_de_metadado como (data do primeiro arquivo com o metadado novo,
#         o que mudou), no formato (data, descrição) do teste_qc_d39.py l.26 (LEI-5);
#   (❌4) m_flag do GHCN-Daily pelo regras_leitura ('ghcnd_m_flag'); sem a escolha, a rede não é lida e o ponto vai
#         para dependem_de_escolha (LEI-6; 'manter' e 'descartar' SÓ DE TESTE, como o 'ghcnd_q_flag');
#   (⚠)  CSV do BDMEP fora do padrão dados_*_D_*.csv vai para avisos e não derruba o ZIP (LEI-7).
# Contra o código atual (b001bc1a…), os casos novos devem falhar. Sem dado real, sem fila, sem Earth Engine.
#
# [21/12/2026, nota datada] Casos RAD-1 a RAD-3 e ESC-1 acrescentados pelo "pode" do responsável de 21/12/2026
# 21:06:30 UTC, item (2): "sem commit, com teste antes: ajustar o pesquisa/sab_v2/leitura_d39.py para a Emenda da
# radiação solar das automáticas e para as escolhas já registradas (nomes das redes, q_flag e m_flag, código OMM vazio)",
# ANTES do código (regra 5). Fontes: a Emenda da radiação solar das automáticas no fim do
# pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md (commit ca0ad09): o dia tem valor só com todas as horas de 10 a 21 UTC com
# valor; as horas em branco fora de 10–21 UTC contam como 0, como no D6 (pesquisa/decisiva_d6.py l.100-101); a soma
# continua (MH-1); a leitura avisa o número de horas assim contadas; e as escolhas (4), (7), (8) e (11) do
# registro/SAB_V2_DECISOES.md (commit 68f942a). O esperado da radiação no esperado_diario() muda com a emenda:
# 30/12/2000 (sem a hora de 21 UTC) e 01/01/2001 (radiação vazia) saem sem valor; 31/12/2000 = 24,0 MJ m⁻², com
# horas_com_dado = 24 (12 horas com valor e 12 em branco contadas como 0). Contra o código 2700a17e…, os casos que
# dependem da emenda e da escolha (11) devem falhar. Depois da primeira rodada com o código novo, o esperado do CAD-1
# também mudou pela emenda (a radiação de 31/12/2000 passa a ter 24 horas e entra em dias_com_valor_por_ano, RS:
# {2000: 1}); faltou escrevê-lo antes, junto com o esperado_diario().
#
# [21/12/2026, nota datada] Casos GHC-1 a GHC-4 acrescentados pelo "pode" do responsável de 21/12/2026 22:27:00 UTC,
# item (3): "leitura_d39: ler o cadastro do GHCN-Daily pelo ghcnd-stations.txt (FONTES.md §7) como cadastro fora da
# lista congelada, com o SHA-256 conferido, como o inventário da ANA; teste sintético; registro e diário", com a escolha
# (c) da mesma mensagem (o ghcnd-stations.txt da NOAA entra como cadastro do GHCN-Daily fora da lista congelada; topo do
# registro/SAB_V2_DECISOES.md, commit 9bfc88d), ANTES do código (regra 5). O ghcnd-stations.txt sintético segue as
# colunas fixas do readme da NOAA (ID 1-11, LATITUDE 13-20, LONGITUDE 22-30, ELEVATION 32-37 com -999.9 ausente, STATE
# 39-40, NAME 42-71, GSN 73-75, HCN/CRN 77-79, WMO ID 81-85). Esperado à mão: a estação BR000047002 entra no cadastro
# com latitude, longitude e altitude do arquivo, UF vazia (o STATE só vale para EUA e Canadá) e região pela RE-1 (a
# estação com UF mais próxima); código OMM vazio mesmo com o WMO ID no arquivo (escolha 11, 68f942a: "código OMM e
# código ICAO vazios"); dias_com_valor_por_ano pelos dados do caso: P {1961: 1}, TX {1961: 1}, TN {1961: 1}.
#
# [21/12/2026, nota datada] Caso GHC-5 acrescentado pelo "pode" do responsável de 21/12/2026
# 23:02:35 UTC, que retoma o bloco de 22:59:19 UTC, item (2): "leitura_d39, com teste antes: o ghcnd-stations.txt da
# lista congelada não é lido como série do GHCN-Daily; registro e diário", ANTES do código (regra 5). A lista congelada
# tem a linha ghcnd/ghcnd-stations.txt na rede GHCN-Daily (FONTES.md §7, nota de correção de citação); o leitor do
# GHCN-Daily abria esse arquivo como série .csv.gz e parava com erro de gzip. Esperado à mão: o arquivo é conferido pelo
# SHA-256 como os outros, não entra no diário, não vai para não_lidos e gera um aviso.
# Revisão do decisor-sab e commit pelo "pode" de 21/12/2026 23:09:41 UTC, item (2).
#
# [21/12/2026, nota datada] Casos JAN-1 a JAN-3 acrescentados pelo "pode" do responsável de 21/12/2026 23:18:49 UTC,
# item (6): "Passar ao código a escolha (b) de 21/12: nas automáticas do INMET, o rótulo da hora marca o fim do
# intervalo; teste antes, registro e diário" (escolha (b): registro/SAB_V2_DECISOES.md, commit 9bfc88d), ANTES do código
# (regra 5). A hora rotulada H UTC cobre de H−1 a H UTC. Na janela da escolha 1 (D39 l.386-388): precipitação de 10 UTC
# de D−1 a 10 UTC de D = rótulos 11 a 23 de D−1 e 00 a 10 de D; variáveis do ar e radiação solar de 0 a 24 UTC =
# rótulos 01 a 23 de D e 00 de D+1. Radiação solar: a Emenda da radiação (rótulos 10 a 21 com valor, como no D6; fora
# disso, sem valor conta como 0). Saída nova 'janela_das_automáticas', no formato do 'diario'; o 'diario' nominal (DE-1:
# precipitação de 12 a 12 UTC, ar pelos rótulos 00 a 23) não muda e segue só para as duplicatas. Esperado à mão.
#
# [22/12/2026, nota datada] Casos MET-1 a MET-5 acrescentados pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item
# (28): "Código, com teste antes: a tolerância (6-2) na leitura das automáticas", ANTES do código (regra 5). (6-2): "a
# troca de metadado das automáticas só conta quando passa de 1 km ou de 10 m de altitude; as menores seguem anotadas no
# cadastro, sem dividir a série nem confirmar quebra"; leitura declarada na nota datada de 22/12/2026 no fim do
# PROTOCOLO_D39, item 1. A tolerância vem de regras_leitura['tolerância_da_troca_de_metadado'] = {'distância_km',
# 'altitude_m'} e o raio, do `regras`. A troca que conta fica em 'trocas_de_metadado', como antes; a menor, na chave nova
# 'trocas_de_metadado_menores' do cadastro (por isso o CAD-1 ganhou essa chave na lista das colunas; o resto dele não
# muda). Esperado à mão: 1° de latitude = 111,195 km com o raio de 6.371,0 km. Depois da revisão do decisor-sab (sem ❌),
# entraram a longitude no MET-1 e no MET-3 e o par 6,10 → 16,10 m no MET-2; o código já passava e não mudou por causa deles.
#
# [22/12/2026, nota datada] Casos REP-1 a REP-16 acrescentados pelo "pode" do responsável de 22/12/2026 23:14:11 UTC:
# "Código da OM-1 e da COD-1 (estações repetidas do GHCN-Daily)", ANTES do código (regra 5). Fontes: as notas datadas de
# 22/12/2026 da OM-1 (nº 281) e da COD-1 (nº 313) no fim do PROTOCOLO_D39. OM-1: a estação do GHCN-Daily com o número da
# OMM (posições 81-85 do ghcnd-stations.txt) igual ao código de uma convencional do INMET perde a temperatura máxima e a
# mínima do ar inteiras e a precipitação inteira, se o código dela termina com o número, ou só os valores com a marca de
# fonte S, se não termina. COD-1: a estação com o código (`BR00` e 7 algarismos, ou `BR0000` e 5, sem os zeros à
# esquerda) de um posto convencional da ANA com série na lista perde a precipitação inteira. As duas valem a qualquer
# distância. O que sai não entra no diário; cada par sai na chave nova 'repetidas_do_ghcnd' da saída do montar(), com a
# distância e os dias retirados por variável e ano. As duas escolhas entram pelo regras_leitura
# ('ghcnd_mesmo_número_da_OMM' e 'ghcnd_mesmo_código_da_ANA'), como as da q_flag e da m_flag; por isso o REGRAS_LEITURA
# abaixo ganhou as duas chaves (sem elas, o GHCN-Daily não é lido), sem mudar o que os casos de antes cobram. Depois do
# código, entraram mais conferências na REP-6 (`BR011036003`), na REP-8 (a marca diferente em dois arquivos e os dias de antes
# de 1961), na REP-9 (uma chave só em "manter") e na REP-13 (o posto sem inventário e a falta do raio da Terra), cada uma vista
# falhar com um erro posto de propósito no código.
#
# [23/12/2026, nota datada] Casos COR-1 a COR-13 acrescentados pelo "pode" do responsável de 23/12/2026 04:25:30 UTC ("Código
# das coordenadas corrigidas (Água Clara, 83615, LAT-4, e Itambacuri, 83490, LON-1)"), ANTES do código (regra 5). Fontes: as
# notas datadas da LAT-4 (22/12, nº 316) e da LON-1 (23/12, nº 324) no fim do PROTOCOLO_D39. Na leitura, a 83615 passa a
# −20,45 e −52,8833 e a 83490 a −18,0167 e −41,70 (latitude e longitude), com a altitude do INMET; a original sai na tabela
# nova 'coordenadas_corrigidas', com a marca "coordenada corrigida" e a distância, e com um aviso; se o arquivo do INMET vier
# com outra coordenada, não corrige e avisa. A correção entra pelo regras_leitura ('coordenadas_corrigidas'); sem a chave,
# nada é corrigido e o ponto vai para dependem_de_escolha. Por isso o REGRAS_LEITURA abaixo ganhou a chave com as duas
# correções decididas (nenhum dos casos de antes tem essas estações, e o que eles cobram não muda).
import copy
import csv
import gzip
import hashlib
import io
import json
import math
import os
import shutil
import sys
import tempfile
import traceback
import zipfile
from datetime import date, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REPO = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)

P = 'precipitação'
TX = 'temperatura máxima do ar'
TN = 'temperatura mínima do ar'
UR = 'umidade relativa do ar'
VT = 'velocidade do vento a 2 m'
RS = 'radiação solar'
INMET_C = 'INMET convencional'
INMET_A = 'INMET automática'
ANA_C = 'ANA convencional'
ANA_T = 'ANA telemétrica'
GHCN_D = 'GHCN-Daily'
NO, NE, CO, SE, SU = 'Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul'

REGRAS = {                                   # as chaves do `regras` da IT-1 que a montagem lê (mesmos valores dos testes)
    'raio_da_terra_km': 6371.0,
    'horas_mínimas_do_dia': 22,
    'uf': {
        'siglas': {'AC': 'ACRE', 'AL': 'ALAGOAS', 'AP': 'AMAPA', 'AM': 'AMAZONAS', 'BA': 'BAHIA', 'CE': 'CEARA',
                   'DF': 'DISTRITO FEDERAL', 'ES': 'ESPIRITO SANTO', 'GO': 'GOIAS', 'MA': 'MARANHAO',
                   'MT': 'MATO GROSSO', 'MS': 'MATO GROSSO DO SUL', 'MG': 'MINAS GERAIS', 'PA': 'PARA',
                   'PB': 'PARAIBA', 'PR': 'PARANA', 'PE': 'PERNAMBUCO', 'PI': 'PIAUI', 'RJ': 'RIO DE JANEIRO',
                   'RN': 'RIO GRANDE DO NORTE', 'RS': 'RIO GRANDE DO SUL', 'RO': 'RONDONIA', 'RR': 'RORAIMA',
                   'SC': 'SANTA CATARINA', 'SP': 'SAO PAULO', 'SE': 'SERGIPE', 'TO': 'TOCANTINS'},
        'UF_REG': {'ACRE': NO, 'AMAPA': NO, 'AMAZONAS': NO, 'PARA': NO, 'RONDONIA': NO, 'RORAIMA': NO,
                   'TOCANTINS': NO, 'ALAGOAS': NE, 'BAHIA': NE, 'CEARA': NE, 'MARANHAO': NE, 'PARAIBA': NE,
                   'PERNAMBUCO': NE, 'PIAUI': NE, 'RIO GRANDE DO NORTE': NE, 'SERGIPE': NE,
                   'DISTRITO FEDERAL': CO, 'GOIAS': CO, 'MATO GROSSO': CO, 'MATO GROSSO DO SUL': CO,
                   'ESPIRITO SANTO': SE, 'MINAS GERAIS': SE, 'RIO DE JANEIRO': SE, 'SAO PAULO': SE,
                   'PARANA': SU, 'RIO GRANDE DO SUL': SU, 'SANTA CATARINA': SU},
    },
}

# SÓ DE TESTE: cada valor abaixo é uma escolha que o protocolo não fixa (ou um dado da ficha da fonte que o FONTES.md
# ainda não traz) e que, em produção, vem do responsável. O teste só confere que o código usa o que recebe.
REGRAS_LEITURA = {
    'nome_da_rede': {'INMET convencionais': INMET_C, 'INMET automáticas 2000-2025': INMET_A,
                     'INMET automáticas 2026 até 30/11': INMET_A, 'ANA Hidroweb (pluviômetros)': ANA_C,
                     'ANA telemétricas 2026': ANA_T, 'GHCN-Daily': GHCN_D},
    'altura_do_anemômetro_da_ficha_m': {INMET_C: 10.0, INMET_A: 10.0},
    'passo_da_ficha': {},
    'ghcnd_q_flag': 'descartar',
    'ghcnd_m_flag': 'descartar',             # [21/12/2026] item (d), ❌4: SÓ DE TESTE
    'ghcnd_mesmo_número_da_OMM': 'retirar',  # [22/12/2026] OM-1 e COD-1: sem as duas chaves, o GHCN-Daily não é lido; nenhum
    'ghcnd_mesmo_código_da_ANA': 'retirar',  # dos casos de antes tem estação repetida, e o que eles cobram não muda
    'coordenadas_corrigidas': [              # [23/12/2026] LAT-4 e LON-1; nenhum caso de antes tem essas estações
        {'rede': 'INMET convencionais', 'código': '83615', 'arquivo': {'latitude': -22.45, 'longitude': -52.97},
         'vale': {'latitude': -20.45, 'longitude': -52.8833}},
        {'rede': 'INMET convencionais', 'código': '83490', 'arquivo': {'latitude': -18.02, 'longitude': -41.02},
         'vale': {'latitude': -18.0167, 'longitude': -41.70}},
    ],
    # [23/12/2026] AI-1 (nº 323), chave nova nas regras de teste; nenhum caso de antes tem posto do INMET de 1 a 10 km
    'postos_da_ANA_operados_pelo_INMET': {'distância_acima_de_km': 1.0, 'distância_até_km': 10.0, 'operadora': 'INMET'},
}


def sha(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def u2(v, z):
    """Eq. 47 da FAO-56: u2 = uz · 4,87 / ln(67,8 z − 5,42)."""
    return v * 4.87 / math.log(67.8 * z - 5.42)


# ------------------------------------------------------------------------------------------------ arquivos sintéticos
def conv_csv():
    cab = ['Nome: TESTE CONV', 'Codigo Estacao: 83997', 'Latitude: -30.5', 'Longitude: -53.25', 'Altitude: 120.5',
           'Situacao: Operante', 'Data Inicial: 1961-01-01', 'Data Final: 2026-11-30',
           'Periodicidade da Medicao: Diaria',
           'Data Medicao;EVAPORACAO DO PICHE, DIARIA(mm);INSOLACAO TOTAL, DIARIO(h);PRECIPITACAO TOTAL, DIARIO(mm);'
           'TEMPERATURA MAXIMA, DIARIA(°C);TEMPERATURA MEDIA COMPENSADA, DIARIA(°C);TEMPERATURA MINIMA, DIARIA(°C);'
           'UMIDADE RELATIVA DO AR, MEDIA DIARIA(%);UMIDADE RELATIVA DO AR, MINIMA DIARIA(%);'
           'VENTO, VELOCIDADE MEDIA DIARIA (m/s);']
    lin = ['1961-01-01;null;8.5;12.3;30.1;24;18.2;75.5;null;2;',
           '1961-01-02;1.2;null;0;null;23;17.9;null;null;null;',
           '1961-01-03;null;null;null;null;null;null;null;null;null;']
    return ('\n'.join(cab + lin) + '\n').encode('latin1')


def auto_csv(formato_novo, horas):
    """horas: lista de (data, hora, chuva, rad, tmax, tmin, ur, vento), '' = vazio; 19 colunas como no INMET."""
    cab = ['REGIAO:;CO', 'UF:;DF', 'ESTACAO:;BRASILIA', 'CODIGO (WMO):;A001', 'LATITUDE:;-15,78944444',
           'LONGITUDE:;-47,92583332', 'ALTITUDE:;1160,96', 'DATA DE FUNDACAO:;07/05/00',
           'Data;Hora UTC;PRECIPITAÇÃO TOTAL, HORÁRIO (mm);PRESSAO ATMOSFERICA AO NIVEL DA ESTACAO, HORARIA (mB);'
           'PRESSÃO ATMOSFERICA MAX.NA HORA ANT. (AUT) (mB);PRESSÃO ATMOSFERICA MIN. NA HORA ANT. (AUT) (mB);'
           'RADIACAO GLOBAL (Kj/m²);TEMPERATURA DO AR - BULBO SECO, HORARIA (°C);TEMPERATURA DO PONTO DE ORVALHO (°C);'
           'TEMPERATURA MÁXIMA NA HORA ANT. (AUT) (°C);TEMPERATURA MÍNIMA NA HORA ANT. (AUT) (°C);'
           'TEMPERATURA ORVALHO MAX. NA HORA ANT. (AUT) (°C);TEMPERATURA ORVALHO MIN. NA HORA ANT. (AUT) (°C);'
           'UMIDADE REL. MAX. NA HORA ANT. (AUT) (%);UMIDADE REL. MIN. NA HORA ANT. (AUT) (%);'
           'UMIDADE RELATIVA DO AR, HORARIA (%);VENTO, DIREÇÃO HORARIA (gr) (° (gr));VENTO, RAJADA MAXIMA (m/s);'
           'VENTO, VELOCIDADE HORARIA (m/s);']
    out = []
    for d, h, ch, rad, tmax, tmin, ur, ve in horas:
        if formato_novo:
            dt, hr = d.strftime('%Y/%m/%d'), f'{h:02d}00 UTC'
        else:
            dt, hr = d.isoformat(), f'{h:02d}:00'
        f = lambda x: '' if x == '' else str(x).replace('.', ',')  # noqa: E731
        col = [dt, hr, f(ch), '900,1', '', '', f(rad), '22,0', '15,0', f(tmax), f(tmin), '', '', '', '', f(ur), '90',
               '5,0', f(ve)]
        out.append(';'.join(col) + ';')
    return ('\n'.join(cab + out) + '\n').encode('latin1')


def horas_auto():
    d29, d30, d31 = date(2000, 12, 29), date(2000, 12, 30), date(2000, 12, 31)
    a = []
    # 2000-12-30: só as horas 0 a 20 (21 horas); chuva 0; tmax = 20 + h; tmin = 10 + h; ur 50; vento 1; rad 1000 kJ de
    # 10 a 20 UTC (11 horas), vazia nas outras
    for h in range(21):
        a.append((d30, h, 0.0, 1000 if 10 <= h <= 20 else '', 20.0 + h, 10.0 + h, 50, 1.0))
    # 2000-12-31: 24 horas; chuva 1,0 de 0 a 11 UTC (vai para o dia 12–12 de 30/12) e 0,2 de 12 a 23 UTC; tmax 30 às
    # 15 h e 25 nas outras; tmin 15 às 6 h e 20 nas outras; ur 60 nas horas pares e 80 nas ímpares, -9999 às 23 h;
    # vento 4 às 0 h e 2 nas outras; rad 2000 kJ de 10 a 21 UTC (12 horas), vazia nas outras
    for h in range(24):
        a.append((d31, h, 1.0 if h < 12 else 0.2, 2000 if 10 <= h <= 21 else '', 30.0 if h == 15 else 25.0,
                  15.0 if h == 6 else 20.0, -9999 if h == 23 else (60 if h % 2 == 0 else 80), 4.0 if h == 0 else 2.0))
    b = []
    d1 = date(2001, 1, 1)
    # 2001-01-01 (outro ZIP, formato novo): 24 horas; chuva 0,5 de 0 a 11 UTC (vai para o dia 12–12 de 31/12) e 0 de
    # 12 a 23 UTC; tmax 28,5; tmin 18,5; ur 90; vento 3; rad vazia
    for h in range(24):
        b.append((d1, h, 0.5 if h < 12 else 0.0, '', 28.5, 18.5, 90, 3.0))
    return a, b, d29, d30, d31, d1


def zip_com(caminho, nome_interno, conteudo):
    with zipfile.ZipFile(caminho, 'w') as z:
        z.writestr(nome_interno, conteudo)


def montar_arquivos(raiz):
    """Escreve os arquivos sintéticos em `raiz`, com os mesmos nomes da lista congelada, e devolve a mini lista."""
    lista = []

    def add(rede, pacote, arquivo, fonte):
        cam = os.path.join(raiz, arquivo)
        lista.append({'rede': rede, 'guardado_em': 'sintético', 'pacote': pacote, 'arquivo': arquivo,
                      'bytes': str(os.path.getsize(cam)), 'sha256': sha(cam), 'fonte_do_sha256': fonte})

    zip_com(os.path.join(raiz, 'INMET_BDMEP_convencionais.zip'), 'dados_83997_D_1961-01-01_2026-11-30.csv',
            conv_csv())
    add('INMET convencionais', '', 'INMET_BDMEP_convencionais.zip', 'manifesto_inmet.jsonl')
    a, b, *_ = horas_auto()
    zip_com(os.path.join(raiz, 'INMET_automaticas_2000.zip'),
            '2000/INMET_CO_DF_A001_BRASILIA_07-05-2000_A_31-12-2000.CSV', auto_csv(False, a))
    add('INMET automáticas 2000-2025', '', 'INMET_automaticas_2000.zip', 'manifesto_inmet.jsonl')
    zip_com(os.path.join(raiz, 'INMET_automaticas_2001.zip'),
            'INMET_CO_DF_A001_BRASILIA_01-01-2001_A_31-12-2001.CSV', auto_csv(True, b))
    add('INMET automáticas 2000-2025', '', 'INMET_automaticas_2001.zip', 'manifesto_inmet.jsonl')
    # Hidroweb (d17_postos.py l.86-155): val em décimos de mm (-1 = sem valor), st = status, de 01/01/1961 a 31/12/2026
    dia0 = date(1961, 1, 1).toordinal()
    n = date(2026, 12, 31).toordinal() - dia0 + 1
    val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
    for d, v, s in ((date(1961, 1, 1), 123, 1), (date(1961, 1, 2), 0, 2), (date(1961, 1, 3), 10, 0),
                    (date(2026, 11, 30), 55, 1)):
        val[d.toordinal() - dia0], st[d.toordinal() - dia0] = v, s
    os.makedirs(os.path.join(raiz, 'd17', 'postos'))
    np.savez_compressed(os.path.join(raiz, 'd17', 'postos', '1036003.npz'), val=val, st=st,
                        meses=np.array([[1961, 1, 2]], np.int16))
    add('ANA Hidroweb (pluviômetros)', 'd17_2026-12-07.tar.gz', 'd17/postos/1036003.npz',
        'pacotes_2026-12-07_arquivos.csv.gz')
    os.makedirs(os.path.join(raiz, 'v19r', 'ana_t'))
    with open(os.path.join(raiz, 'v19r', 'ana_lista.csv'), 'w', encoding='utf-8') as f:
        f.write('codigo,nome,uf,regiao,lat,lon,alt,origem,operadora\n'
                '00047008,POSTO X,PA,Norte,-1.2,-48.3,15.0,ANA,INMET\n'
                '00048007,POSTO Y,AM,Norte,-3.1,-60.0,,ANA,CPRM\n')
    add('ANA telemétricas 2026', 'v19r_2026-12-11.tar.gz', 'v19r/ana_lista.csv', 'pacotes_2026-12-11_arquivos.csv.gz')
    with open(os.path.join(raiz, 'v19r', 'ana_t', '00047008.json'), 'w') as f:
        json.dump({'2026-01-05': 3.4, '2026-01-06': 0.0}, f)
    add('ANA telemétricas 2026', 'v19r_2026-12-11.tar.gz', 'v19r/ana_t/00047008.json',
        'pacotes_2026-12-11_arquivos.csv.gz')
    with open(os.path.join(raiz, 'v19r', 'ana_t', '00048007.json'), 'w') as f:
        f.write('{}')
    add('ANA telemétricas 2026', 'v19r_2026-12-11.tar.gz', 'v19r/ana_t/00048007.json',
        'pacotes_2026-12-11_arquivos.csv.gz')
    os.makedirs(os.path.join(raiz, 'ghcnd'))
    with gzip.open(os.path.join(raiz, 'ghcnd', 'BR000047002.csv.gz'), 'wt') as f:
        f.write('BR000047002,19610101,PRCP,123,,,X,\nBR000047002,19610101,TMAX,301,,,X,\n'
                'BR000047002,19610101,TMIN,-12,,G,X,\nBR000047002,19610102,PRCP,-9999,,,X,\n'
                'BR000047002,19610102,SNOW,0,,,X,\nBR000047002,19610102,TMIN,105,,,X,\n')
    add('GHCN-Daily', '', 'ghcnd/BR000047002.csv.gz', 'sha256_redes_D39_20261220T225620Z.csv')
    os.makedirs(os.path.join(raiz, 'sonda'))
    with open(os.path.join(raiz, 'sonda', 'BRB_2004_SD.zip'), 'wb') as f:
        f.write(b'qualquer')
    add('SONDA', '', 'sonda/BRB_2004_SD.zip', 'sha256_redes_D39_20261220T225620Z.csv')
    # inventário da Hidroweb (fora da lista congelada; pesquisa/dados/d17/inventario.csv, mesmo cabeçalho)
    inv = os.path.join(raiz, 'fora', 'inventario.csv')
    os.makedirs(os.path.dirname(inv))
    with open(inv, 'w', encoding='utf-8') as f:
        f.write('codigo,uf,regiao,lat,lon,responsavel,operadora,inicio,fim,candidato,col,lin\n'
                '1036003,PARANÁ,Sul,-25.5,-52.1,COPEL,INMET,1970,,True,1,1\n'
                '1036004,PARANÁ,Sul,-25.6,-52.2,ANA,ANA,1970,,True,1,1\n')
    return lista, inv


# ------------------------------------------------------------------------------------------------ esperado (à mão)
def esperado_diario():
    _, _, d29, d30, d31, d1 = horas_auto()
    f10 = u2(1.0, 10.0)
    E = {}

    def e(est, rede, d, var, v, st=None, h=None):
        E[(est, rede, d, var)] = (v, st, h)

    # INMET convencional (data nominal do BDMEP; sem horas)
    e('83997', INMET_C, date(1961, 1, 1), P, 12.3)
    e('83997', INMET_C, date(1961, 1, 1), TX, 30.1)
    e('83997', INMET_C, date(1961, 1, 1), TN, 18.2)
    e('83997', INMET_C, date(1961, 1, 1), UR, 75.5)
    e('83997', INMET_C, date(1961, 1, 1), VT, 2.0 * f10)
    e('83997', INMET_C, date(1961, 1, 2), P, 0.0)
    e('83997', INMET_C, date(1961, 1, 2), TN, 17.9)
    # INMET automática: precipitação de 12 a 12 UTC (dia D = 12 UTC de D até 11 UTC de D+1)
    e('A001', INMET_A, d29, P, 0.0, h=12)                    # 0 a 11 UTC de 30/12: 12 horas, chuva 0
    e('A001', INMET_A, d30, P, 12 * 1.0, h=21)               # 12–20 UTC de 30/12 (9 h, 0) + 0–11 UTC de 31/12 (12 h, 1,0)
    e('A001', INMET_A, d31, P, 12 * 0.2 + 12 * 0.5, h=24)    # 12–23 UTC de 31/12 (0,2) + 0–11 UTC de 01/01 (0,5), 2 ZIPs
    e('A001', INMET_A, d1, P, 0.0, h=12)                     # 12–23 UTC de 01/01 (sem o dia seguinte)
    # variáveis do ar, de 0 a 24 UTC
    e('A001', INMET_A, d30, TX, 40.0, h=21)
    e('A001', INMET_A, d30, TN, 10.0, h=21)
    e('A001', INMET_A, d30, UR, 50.0, h=21)
    e('A001', INMET_A, d30, VT, 1.0 * f10, h=21)
    # [21/12/2026] Emenda da radiação: 30/12 sem a hora de 21 UTC → sem valor de radiação
    e('A001', INMET_A, d31, TX, 30.0, h=24)
    e('A001', INMET_A, d31, TN, 15.0, h=24)
    e('A001', INMET_A, d31, UR, (12 * 60 + 11 * 80) / 23, h=23)
    e('A001', INMET_A, d31, VT, (4.0 + 23 * 2.0) / 24 * f10, h=24)
    e('A001', INMET_A, d31, RS, 12 * 2000 / 1000, h=24)      # [21/12/2026] 10–21 UTC com valor + 12 em branco = 0
    e('A001', INMET_A, d1, TX, 28.5, h=24)
    e('A001', INMET_A, d1, TN, 18.5, h=24)
    e('A001', INMET_A, d1, UR, 90.0, h=24)
    e('A001', INMET_A, d1, VT, 3.0 * f10, h=24)
    # ANA convencional (status de cada dia, qualquer status)
    e('1036003', ANA_C, date(1961, 1, 1), P, 12.3, st=1)
    e('1036003', ANA_C, date(1961, 1, 2), P, 0.0, st=2)
    e('1036003', ANA_C, date(1961, 1, 3), P, 1.0, st=0)
    e('1036003', ANA_C, date(2026, 11, 30), P, 5.5, st=1)
    # ANA telemétrica (dia presente no JSON)
    e('00047008', ANA_T, date(2026, 1, 5), P, 3.4)
    e('00047008', ANA_T, date(2026, 1, 6), P, 0.0)
    # GHCN-Daily (décimos; TMIN com q_flag G descartado pela escolha SÓ DE TESTE; SNOW fora)
    e('BR000047002', GHCN_D, date(1961, 1, 1), P, 12.3)
    e('BR000047002', GHCN_D, date(1961, 1, 1), TX, 30.1)
    e('BR000047002', GHCN_D, date(1961, 1, 2), TN, 10.5)
    return E


def esperado_vento():
    _, _, d29, d30, d31, d1 = horas_auto()
    return {('83997', INMET_C, date(1961, 1, 1)): 2.0,
            ('A001', INMET_A, d30): 1.0, ('A001', INMET_A, d31): (4.0 + 23 * 2.0) / 24, ('A001', INMET_A, d1): 3.0}


# ------------------------------------------------------------------------------------------------ casos
FALHAS = []


def confere(cond, msg):
    if not cond:
        raise AssertionError(msg)


def perto(a, b, tol=1e-9):
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def caso(nome):
    def deco(fn):
        def roda():
            try:
                fn()
                print(f'  ok    {nome}')
            except Exception as e:  # noqa: BLE001
                FALHAS.append(nome)
                print(f'  FALHA {nome}: {type(e).__name__}: {str(e)[:300]}')
                if not isinstance(e, (AssertionError, NotImplementedError)):
                    traceback.print_exc(limit=3)
        roda.__name__ = fn.__name__
        CASOS.append(roda)
        return roda
    return deco


CASOS = []


def preparar():
    raiz = tempfile.mkdtemp(prefix='teste_leitura_d39_')
    lista, inv = montar_arquivos(raiz)
    return raiz, lista, inv


def regras_leitura_com(inv, **mais):
    rl = copy.deepcopy(REGRAS_LEITURA)
    rl['cadastros_fora_da_lista'] = {ANA_C: {'caminho': inv, 'sha256': sha(inv)}}
    rl.update(mais)
    return rl


def montar(lista, raiz, rl, **kw):
    import leitura_d39 as L
    return L.montar(lista, raiz, rl, regras=REGRAS, **kw)


@caso('LC-1 lista congelada do repositório: 25.120 linhas, 7 colunas, 12 redes; cada rede lida ou listada como não lida')
def lc1():
    import leitura_d39 as L
    lst = L.ler_lista(os.path.join(RAIZ_REPO, 'pesquisa', 'resultados_d39', 'LISTA_CONGELADA_FASE1_D39.csv.gz'))
    confere(len(lst) == 25120, f'{len(lst)} linhas')
    confere(set(lst[0]) == {'rede', 'guardado_em', 'pacote', 'arquivo', 'bytes', 'sha256', 'fonte_do_sha256'},
            f'colunas {sorted(lst[0])}')
    redes = {x['rede'] for x in lst}
    confere(len(redes) == 12, f'{len(redes)} redes')
    cob = L.cobertura(redes)
    confere(set(cob) == redes, 'cobertura não cobre todas as redes')
    for r in ('INMET convencionais', 'INMET automáticas 2000-2025', 'INMET automáticas 2026 até 30/11',
              'ANA Hidroweb (pluviômetros)', 'ANA telemétricas 2026', 'GHCN-Daily'):
        confere(cob[r] == 'lida', f'{r}: {cob[r]}')
    for r in ('GHCNh', 'SONDA', 'BSRN', 'Torres LBA', 'BR-DWGD (estações)', 'NASA POWER'):
        confere(cob[r] != 'lida' and cob[r], f'{r}: {cob[r]}')


@caso('SHA-1 SHA-256 errado com ao_divergir="parar": ErroSHA256 antes de ler qualquer arquivo')
def sha1():
    import leitura_d39 as L
    raiz, lista, inv = preparar()
    try:
        ruim = copy.deepcopy(lista)
        ruim[-2]['sha256'] = '0' * 64                       # o GHCN-Daily (penúltimo)
        lidos = []
        orig = L.ler_arquivo

        def espia(*a, **k):
            lidos.append(a)
            return orig(*a, **k)
        L.ler_arquivo = espia
        try:
            montar(ruim, raiz, regras_leitura_com(inv))
            confere(False, 'não levantou ErroSHA256')
        except L.ErroSHA256 as e:
            confere('BR000047002' in str(e), f'mensagem sem o arquivo: {e}')
        finally:
            L.ler_arquivo = orig
        confere(lidos == [], f'{len(lidos)} arquivos lidos antes da recusa')
    finally:
        shutil.rmtree(raiz)


@caso('SHA-2 SHA-256 errado com ao_divergir="registrar": só aquele arquivo recusado, com esperado e obtido; o resto lido')
def sha2():
    raiz, lista, inv = preparar()
    try:
        ruim = copy.deepcopy(lista)
        k = next(i for i, x in enumerate(ruim) if x['arquivo'] == 'v19r/ana_t/00047008.json')
        certo = ruim[k]['sha256']
        ruim[k]['sha256'] = 'f' * 64
        s = montar(ruim, raiz, regras_leitura_com(inv), ao_divergir='registrar')
        rec = s['recusados']
        confere(len(rec) == 1 and rec[0]['arquivo'] == 'v19r/ana_t/00047008.json', f'recusados {rec}')
        confere(rec[0]['sha256_esperado'] == 'f' * 64 and rec[0]['sha256_obtido'] == certo, f'{rec[0]}')
        confere(not any(l['rede'] == ANA_T for l in s['diario']), 'leu o arquivo recusado')
        confere(any(l['rede'] == INMET_C for l in s['diario']), 'não leu os outros')
    finally:
        shutil.rmtree(raiz)


@caso('SHA-3 arquivo ausente: recusado ("parar" levanta; "registrar" lista)')
def sha3():
    import leitura_d39 as L
    raiz, lista, inv = preparar()
    try:
        os.remove(os.path.join(raiz, 'v19r', 'ana_t', '00048007.json'))
        try:
            montar(lista, raiz, regras_leitura_com(inv))
            confere(False, 'não levantou')
        except L.ErroSHA256:
            pass
        s = montar(lista, raiz, regras_leitura_com(inv), ao_divergir='registrar')
        confere([r['arquivo'] for r in s['recusados']] == ['v19r/ana_t/00048007.json'], f'{s["recusados"]}')
        confere(s['recusados'][0]['sha256_obtido'] is None, 'obtido deveria ser None')
    finally:
        shutil.rmtree(raiz)


@caso('SHA-4 cadastro fora da lista com SHA-256 errado: recusado e a falta do cadastro listada; a série é lida')
def sha4():
    raiz, lista, inv = preparar()
    try:
        rl = regras_leitura_com(inv)
        rl['cadastros_fora_da_lista'][ANA_C]['sha256'] = '1' * 64
        s = montar(lista, raiz, rl, ao_divergir='registrar')
        confere(any(r['arquivo'] == inv for r in s['recusados']), f'{s["recusados"]}')
        confere(not any(c['rede'] == ANA_C for c in s['cadastro']), 'cadastro da ANA convencional montado')
        confere(any(l['rede'] == ANA_C for l in s['diario']), 'série da ANA convencional não lida')
        confere(any(d['rede'] == ANA_C and 'cadastro' in d['item'] for d in s['dependem_de_escolha']),
                f'{s["dependem_de_escolha"]}')
    finally:
        shutil.rmtree(raiz)


@caso('DIA-1 diário (DE-1): o conjunto de linhas, valores, status e horas, igual ao esperado (nada a mais, nada a menos)')
def dia1():
    raiz, lista, inv = preparar()
    try:
        ent = copy.deepcopy(lista)
        s = montar(ent, raiz, regras_leitura_com(inv))
        confere(ent == lista, 'a lista de entrada foi alterada')
        confere(s['recusados'] == [], f'{s["recusados"]}')
        E = esperado_diario()
        got = {}
        for l in s['diario']:
            confere(set(l) == {'estação', 'rede', 'data', 'variável', 'valor', 'status_ana', 'horas_com_dado'},
                    f'colunas {sorted(l)}')
            confere(type(l['data']) is date, f'data {l["data"]!r}')
            k = (l['estação'], l['rede'], l['data'], l['variável'])
            confere(k not in got, f'linha repetida {k}')
            got[k] = (l['valor'], l['status_ana'], l['horas_com_dado'])
        falta = sorted(set(E) - set(got), key=str)
        sobra = sorted(set(got) - set(E), key=str)
        confere(not falta and not sobra, f'faltam {falta[:5]}; sobram {sobra[:5]}')
        for k, (v, st, h) in E.items():
            gv, gst, gh = got[k]
            confere(perto(gv, v, 1e-6), f'{k}: valor {gv} ≠ {v}')
            confere(gst == st and gh == h, f'{k}: status/horas {gst}/{gh} ≠ {st}/{h}')
    finally:
        shutil.rmtree(raiz)


@caso('VEN-1 vento_medido (VM-1): velocidade medida antes da eq. 47 e altura do metadado da estação (vazia)')
def ven1():
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv))
        E = esperado_vento()
        got = {}
        for l in s['vento_medido']:
            confere(set(l) == {'estação', 'rede', 'data', 'velocidade_medida', 'altura_m'}, f'colunas {sorted(l)}')
            got[(l['estação'], l['rede'], l['data'])] = l
        confere(set(got) == set(E), f'{sorted(got, key=str)}')
        for k, v in E.items():
            confere(perto(got[k]['velocidade_medida'], v, 1e-9), f'{k}: {got[k]}')
            confere(got[k]['altura_m'] is None, f'{k}: altura {got[k]["altura_m"]}')
    finally:
        shutil.rmtree(raiz)


@caso('VEN-2 sem altura da estação nem da ficha (VC-4): fora da velocidade do vento a 2 m, mas no vento_medido')
def ven2():
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv, **{'altura_do_anemômetro_da_ficha_m': {INMET_C: 10.0}}))
        confere(not any(l['rede'] == INMET_A and l['variável'] == VT for l in s['diario']), 'vento a 2 m da automática')
        confere(any(l['rede'] == INMET_A for l in s['vento_medido']), 'vento medido da automática sumiu')
        confere(any(l['rede'] == INMET_C and l['variável'] == VT for l in s['diario']), 'vento a 2 m da convencional')
    finally:
        shutil.rmtree(raiz)


@caso('CAD-1 cadastro (IT-1 + CE-1 + guardada vazia + dias_com_valor_por_ano + altura_do_vento_m)')
def cad1():
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv))
        cad = {(c['rede'], c['estação']): c for c in s['cadastro']}
        chaves = {'estação', 'rede', 'latitude', 'longitude', 'altitude', 'UF', 'região', 'trocas_de_metadado',
                  'operadora', 'código_OMM', 'código_ICAO', 'guardada', 'dias_com_valor_por_ano', 'altura_do_vento_m',
                  'trocas_de_metadado_menores'}                                    # [22/12/2026] item (28)
        for c in s['cadastro']:
            confere(set(c) == chaves, f'colunas {sorted(c)}')
            confere(c['guardada'] is None and c['trocas_de_metadado'] == [] and c['trocas_de_metadado_menores'] == [], f'{c}')
        confere(set(cad) == {(INMET_C, '83997'), (INMET_A, 'A001'), (ANA_C, '1036003'), (ANA_T, '00047008'),
                             (ANA_T, '00048007')}, f'{sorted(cad)}')
        a = cad[(INMET_A, 'A001')]
        confere(perto(a['latitude'], -15.78944444) and perto(a['longitude'], -47.92583332)
                and perto(a['altitude'], 1160.96), f'{a}')
        confere(a['UF'] == 'DF' and a['região'] == CO and a['operadora'] == '' and a['código_OMM'] == ''
                and a['código_ICAO'] == '' and a['altura_do_vento_m'] is None, f'{a}')
        confere(a['dias_com_valor_por_ano'] == {P: {2000: 1}, TX: {2000: 1, 2001: 1}, TN: {2000: 1, 2001: 1},
                                                 UR: {2000: 1, 2001: 1}, VT: {2000: 1, 2001: 1},
                                                 RS: {2000: 1}},   # [21/12/2026] Emenda da radiação: 31/12 com 24 horas
                f'{a["dias_com_valor_por_ano"]}')
        c = cad[(INMET_C, '83997')]
        confere(perto(c['latitude'], -30.5) and perto(c['longitude'], -53.25) and perto(c['altitude'], 120.5)
                and c['UF'] is None, f'{c}')
        confere(c['região'] == SU, f'RE-1 pela estação com UF mais próxima: {c["região"]}')   # mais perto: 1036003 (PR)
        confere(c['dias_com_valor_por_ano'] == {P: {1961: 2}, TX: {1961: 1}, TN: {1961: 2}, UR: {1961: 1},
                                                 VT: {1961: 1}}, f'{c["dias_com_valor_por_ano"]}')
        h = cad[(ANA_C, '1036003')]
        confere(h['UF'] == 'PARANÁ' and h['região'] == SU and h['operadora'] == 'INMET' and h['altitude'] is None
                and perto(h['latitude'], -25.5), f'{h}')
        confere(h['dias_com_valor_por_ano'] == {P: {1961: 3, 2026: 1}}, f'{h["dias_com_valor_por_ano"]}')
        t = cad[(ANA_T, '00047008')]
        confere(t['UF'] == 'PA' and t['região'] == NO and t['operadora'] == 'INMET' and perto(t['altitude'], 15.0), f'{t}')
        confere(cad[(ANA_T, '00048007')]['dias_com_valor_por_ano'] == {} and cad[(ANA_T, '00048007')]['altitude'] is None,
                f'{cad[(ANA_T, "00048007")]}')
        confere(any(d['rede'] == GHCN_D and 'cadastro' in d['item'] for d in s['dependem_de_escolha']),
                'falta do cadastro do GHCN-Daily não listada')
    finally:
        shutil.rmtree(raiz)


@caso('FIC-1 fichas (FI-1): unidade do valor diário no arquivo e passo da ficha (vazio sem ficha)')
def fic1():
    raiz, lista, inv = preparar()
    try:
        rl = regras_leitura_com(inv, passo_da_ficha={(INMET_A, RS): 1.0})
        s = montar(lista, raiz, rl)
        f = {(x['rede'], x['variável']): (x['unidade'], x['passo']) for x in s['fichas']}
        for x in s['fichas']:
            confere(set(x) == {'rede', 'variável', 'unidade', 'passo'}, f'colunas {sorted(x)}')
        confere(f[(INMET_A, RS)] == ('kJ m-2', 1.0), f'{f.get((INMET_A, RS))}')
        confere(f[(INMET_C, P)] == ('mm', None) and f[(ANA_C, P)] == ('mm', None), f'{f}')
        confere(f[(INMET_A, VT)] == ('m s-1', None), f'{f.get((INMET_A, VT))}')
        confere(f[(GHCN_D, P)] == ('0,1 mm', None), f'{f.get((GHCN_D, P))}')
        confere(set(r for r, _ in f) == {INMET_C, INMET_A, ANA_C, ANA_T, GHCN_D}, f'{sorted(f)}')
    finally:
        shutil.rmtree(raiz)


@caso('INS-1 insolação das convencionais (matéria-prima da AN-6), na data nominal')
def ins1():
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv))
        got = [(x['estação'], x['rede'], x['data'], x['insolação_h']) for x in s['insolação']]
        confere(got == [('83997', INMET_C, date(1961, 1, 1), 8.5)], f'{got}')
    finally:
        shutil.rmtree(raiz)


@caso('DEP-1 sem a escolha da q_flag do GHCN-Daily: a rede não é lida e o ponto vai para dependem_de_escolha')
def dep1():
    raiz, lista, inv = preparar()
    try:
        rl = regras_leitura_com(inv)
        del rl['ghcnd_q_flag']
        s = montar(lista, raiz, rl)
        confere(not any(l['rede'] == GHCN_D for l in s['diario']), 'leu o GHCN-Daily')
        confere(any(n['arquivo'] == 'ghcnd/BR000047002.csv.gz' for n in s['não_lidos']), f'{s["não_lidos"]}')
        confere(any('ghcnd_q_flag' in d['item'] for d in s['dependem_de_escolha']), f'{s["dependem_de_escolha"]}')
        rl['ghcnd_q_flag'] = 'manter'
        s = montar(lista, raiz, rl)
        confere(any(l['rede'] == GHCN_D and l['variável'] == TN and l['data'] == date(1961, 1, 1)
                    and perto(l['valor'], -1.2) for l in s['diario']), 'q_flag "manter" não manteve o TMIN')
    finally:
        shutil.rmtree(raiz)


@caso('DEP-2 rede sem nome no regras_leitura e rede sem leitor (SONDA): não lidas, com o motivo; nada inventado')
def dep2():
    raiz, lista, inv = preparar()
    try:
        rl = regras_leitura_com(inv)
        del rl['nome_da_rede']['ANA telemétricas 2026']
        s = montar(lista, raiz, rl)
        nl = {n['arquivo']: n['motivo'] for n in s['não_lidos']}
        confere('sonda/BRB_2004_SD.zip' in nl and nl['sonda/BRB_2004_SD.zip'], f'{nl}')
        confere('v19r/ana_t/00047008.json' in nl, f'{nl}')
        confere(not any(l['rede'] == ANA_T for l in s['diario']), 'leu a rede sem nome')
        lid = {x['arquivo'] for x in s['lidos']}
        confere('INMET_BDMEP_convencionais.zip' in lid and 'sonda/BRB_2004_SD.zip' not in lid, f'{lid}')
    finally:
        shutil.rmtree(raiz)


@caso('ENC-1 a saída entra em duplicatas() sem erro (diário, cadastro, fichas e vento_medido montados)')
def enc1():
    import duplicatas_d39 as D
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv))
        rd = {'duplicatas': {'distância_máxima_km': 1.0, 'dias_em_comum_mínimo': 365, 'fração_de_idênticos_mínima': 0.99,
                             'r_mínimo_só_precipitação': 0.99,
                             'tolerância_de_idêntico': {P: 0.05, TX: 0.05, TN: 0.05, UR: 0.5, VT: 0.05},
                             'folga_de_arredondamento': 1e-6, 'texto_da_operadora_INMET': 'INMET',
                             'pares_da_escolha_3': [], 'redes_do_INMET': [INMET_C, INMET_A],
                             'redes_da_ANA': [ANA_C, ANA_T], 'redes_do_GHCN': [GHCN_D, 'GHCNh'],
                             'faixas_informativas_km': [5.0, 10.0], 'fator_para_MJ_m2_d': {'kJ m-2': 0.001, 'MJ m-2': 1.0}},
              'raio_da_terra_km': 6371.0, 'horas_mínimas_do_dia': 22}
        out = D.duplicatas(s['diario'], s['cadastro'], s['fichas'], s['vento_medido'], rd)
        out = out if isinstance(out, dict) else dict(zip(('séries_retiradas', 'pareamento', 'contagens'), out))
        confere(out['séries_retiradas'] == [] and out['pareamento'] == [], f'{out}')
    finally:
        shutil.rmtree(raiz)


# ------------------------------------------------------------------------------------------------ [21/12/2026] item (d)
def regrava(raiz, lista, arquivo, conteudo):
    """Troca o conteúdo de um arquivo da mini lista e atualiza o SHA-256 e os bytes da linha."""
    cam = os.path.join(raiz, arquivo)
    with open(cam, 'wb') as f:
        f.write(conteudo)
    for l in lista:
        if l['arquivo'] == arquivo:
            l['sha256'], l['bytes'] = sha(cam), str(os.path.getsize(cam))


def acrescenta(raiz, lista, rede, arquivo, conteudo):
    cam = os.path.join(raiz, arquivo)
    with open(cam, 'wb') as f:
        f.write(conteudo)
    lista.append({'rede': rede, 'guardado_em': 'sintético', 'pacote': '', 'arquivo': arquivo,
                  'bytes': str(os.path.getsize(cam)), 'sha256': sha(cam), 'fonte_do_sha256': 'sintético'})


def zip_bytes(membros):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        for nome, conteudo in membros:
            z.writestr(nome, conteudo)
    return b.getvalue()


def diario_de(s):
    got = {}
    for l in s['diario']:
        k = (l['estação'], l['rede'], l['data'], l['variável'])
        confere(k not in got, f'linha repetida {k}')
        got[k] = (l['valor'], l['status_ana'], l['horas_com_dado'])
    return got


def confere_diario(got, E):
    falta = sorted(set(E) - set(got), key=str)
    sobra = sorted(set(got) - set(E), key=str)
    confere(not falta and not sobra, f'faltam {falta[:6]}; sobram {sobra[:6]}')
    for k, (v, st, h) in E.items():
        gv, gst, gh = got[k]
        confere(perto(gv, v, 1e-6), f'{k}: valor {gv} ≠ {v}')
        confere(gst == st and gh == h, f'{k}: status/horas {gst}/{gh} ≠ {st}/{h}')


BDMEP = 'INMET_BDMEP_convencionais.zip'
AUTO01 = 'INMET_automaticas_2001.zip'
NOME01 = 'INMET_CO_DF_A001_BRASILIA_01-01-2001_A_31-12-2001.CSV'
CSV_RUIM_BDMEP = ('Nome: RUIM\nCodigo Estacao: 83998\nLatitude: -10\nLongitude: -50\n'
                  'sem a linha do cabeçalho dos dados\n1961-01-01;1;2;3;\n').encode('latin1')


@caso('LEI-1 (❌1) CSV ruim no meio do ZIP do BDMEP: nada do ZIP no diário, no cadastro, no vento nem na insolação; '
      'o ZIP sai em não_lidos com o motivo')
def lei1():
    raiz, lista, inv = preparar()
    try:
        bom = conv_csv()
        outro = bom.replace(b'Codigo Estacao: 83997', b'Codigo Estacao: 83999')
        regrava(raiz, lista, BDMEP, zip_bytes([('dados_83997_D_1961-01-01_2026-11-30.csv', bom),
                                               ('dados_83998_D_1961-01-01_2026-11-30.csv', CSV_RUIM_BDMEP),
                                               ('dados_83999_D_1961-01-01_2026-11-30.csv', outro)]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        nl = {n['arquivo']: n['motivo'] for n in s['não_lidos']}
        confere(BDMEP in nl and nl[BDMEP], f'ZIP fora de não_lidos: {nl}')
        confere(BDMEP not in {x['arquivo'] for x in s['lidos']}, 'ZIP em lidos')
        confere(not any(l['rede'] == INMET_C for l in s['diario']), 'dado do ZIP ficou no diário')
        confere(not any(c['rede'] == INMET_C for c in s['cadastro']), 'estação do ZIP ficou no cadastro')
        confere(not any(l['rede'] == INMET_C for l in s['vento_medido']), 'vento do ZIP ficou')
        confere(not any(l['rede'] == INMET_C for l in s['insolação']), 'insolação do ZIP ficou')
        confere_diario(diario_de(s), {k: v for k, v in esperado_diario().items() if k[1] != INMET_C})
    finally:
        shutil.rmtree(raiz)


@caso('LEI-2 (❌1) CSV ruim no meio de um ZIP anual das automáticas: nada do ZIP no diário, inclusive na '
      'precipitação de 12 a 12 UTC; o ZIP sai em não_lidos')
def lei2():
    raiz, lista, inv = preparar()
    try:
        _, b, d29, d30, d31, d1 = horas_auto()
        ruim = 'REGIAO:;CO\nUF:;DF\nESTACAO:;OUTRA\nCODIGO (WMO):;A002\n'.encode('latin1')
        regrava(raiz, lista, AUTO01, zip_bytes([(NOME01, auto_csv(True, b)),
                                                ('INMET_CO_DF_A002_OUTRA_01-01-2001_A_31-12-2001.CSV', ruim)]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        nl = {n['arquivo']: n['motivo'] for n in s['não_lidos']}
        confere(AUTO01 in nl and nl[AUTO01], f'ZIP fora de não_lidos: {nl}')
        E = {k: v for k, v in esperado_diario().items() if not (k[1] == INMET_A and k[2] == d1)}
        E[('A001', INMET_A, d31, P)] = (12 * 0.2, None, 12)        # só 12–23 UTC de 31/12, do ZIP de 2000
        confere_diario(diario_de(s), E)
        confere(not any(l['rede'] == INMET_A and l['data'] == d1 for l in s['vento_medido']), 'vento do ZIP ficou')
    finally:
        shutil.rmtree(raiz)


@caso('LEI-3 (❌2) ZIP anual repetido com as mesmas horas e os mesmos valores: conta uma vez em todas as '
      'variáveis, inclusive na precipitação de 12 a 12 UTC')
def lei3():
    raiz, lista, inv = preparar()
    try:
        _, b, *_ = horas_auto()
        acrescenta(raiz, lista, 'INMET automáticas 2000-2025', 'INMET_automaticas_2001_copia.zip',
                   zip_bytes([(NOME01, auto_csv(True, b))]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        confere('INMET_automaticas_2001_copia.zip' in {x['arquivo'] for x in s['lidos']}, 'cópia não lida')
        confere_diario(diario_de(s), esperado_diario())
        Ev = esperado_vento()
        gv = {(l['estação'], l['rede'], l['data']): l['velocidade_medida'] for l in s['vento_medido']}
        confere(set(gv) == set(Ev) and all(perto(gv[k], v) for k, v in Ev.items()), f'{gv}')
    finally:
        shutil.rmtree(raiz)


@caso('LEI-4 (❌2) a mesma hora em dois ZIPs com valores diferentes: a hora sai sem dado em todas as variáveis; o '
      'resto do dia fica, inclusive na precipitação de 12 a 12 UTC')
def lei4():
    raiz, lista, inv = preparar()
    try:
        _, b, d29, d30, d31, d1 = horas_auto()
        b2 = [(d, h, (0.7 if h == 5 else ch), rad, tx, tn, ur, ve) for d, h, ch, rad, tx, tn, ur, ve in b]
        acrescenta(raiz, lista, 'INMET automáticas 2000-2025', 'INMET_automaticas_2001_outra.zip',
                   zip_bytes([(NOME01, auto_csv(True, b2))]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        E = esperado_diario()
        f10 = u2(1.0, 10.0)
        E[('A001', INMET_A, d31, P)] = (12 * 0.2 + 11 * 0.5, None, 23)   # 5 UTC de 01/01 fora
        E[('A001', INMET_A, d1, TX)] = (28.5, None, 23)
        E[('A001', INMET_A, d1, TN)] = (18.5, None, 23)
        E[('A001', INMET_A, d1, UR)] = (90.0, None, 23)
        E[('A001', INMET_A, d1, VT)] = (3.0 * f10, None, 23)
        confere_diario(diario_de(s), E)
    finally:
        shutil.rmtree(raiz)


@caso('LEI-5 (❌3) latitude diferente no ZIP de 2001: trocas_de_metadado = [(data do primeiro arquivo com o '
      'metadado novo, o que mudou)]')
def lei5():
    raiz, lista, inv = preparar()
    try:
        _, b, d29, d30, d31, d1 = horas_auto()
        novo = auto_csv(True, b).replace(b'LATITUDE:;-15,78944444', b'LATITUDE:;-15,80000000')
        confere(novo != auto_csv(True, b), 'troca da latitude não aplicada no arquivo sintético')
        regrava(raiz, lista, AUTO01, zip_bytes([(NOME01, novo)]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        cad = {(c['rede'], c['estação']): c for c in s['cadastro']}
        t = cad[(INMET_A, 'A001')]['trocas_de_metadado']
        confere(isinstance(t, list) and len(t) == 1, f'trocas {t}')
        confere(len(t[0]) == 2 and t[0][0] == d1 and type(t[0][0]) is date, f'data da troca {t}')
        confere(isinstance(t[0][1], str) and 'latitude' in t[0][1].lower(), f'o que mudou {t}')
        confere(cad[(INMET_C, '83997')]['trocas_de_metadado'] == [], 'troca inventada no BDMEP')
        confere_diario(diario_de(s), esperado_diario())
    finally:
        shutil.rmtree(raiz)


@caso('LEI-6 (❌4) m_flag do GHCN-Daily: sem "ghcnd_m_flag" a rede não é lida e o ponto vai para '
      'dependem_de_escolha; "descartar" tira e "manter" mantém os valores com m_flag')
def lei6():
    raiz, lista, inv = preparar()
    try:
        arq = 'ghcnd/BR000047002.csv.gz'
        txt = ('BR000047002,19610101,PRCP,123,,,X,\nBR000047002,19610101,TMAX,301,,,X,\n'
               'BR000047002,19610101,TMIN,-12,,G,X,\nBR000047002,19610102,PRCP,-9999,,,X,\n'
               'BR000047002,19610102,SNOW,0,,,X,\nBR000047002,19610102,TMIN,105,,,X,\n'
               'BR000047002,19610103,PRCP,0,P,,X,\nBR000047002,19610104,TMAX,250,L,,X,\n')
        regrava(raiz, lista, arq, gzip.compress(txt.encode('utf-8'), mtime=0))
        base = {k: v for k, v in esperado_diario().items() if k[1] == GHCN_D}
        rl = regras_leitura_com(inv)
        del rl['ghcnd_m_flag']
        s = montar(lista, raiz, rl)
        nl = {n['arquivo']: n['motivo'] for n in s['não_lidos']}
        confere(arq in nl and 'ghcnd_m_flag' in nl[arq], f'não_lidos {nl}')
        confere(any('ghcnd_m_flag' in d['item'] for d in s['dependem_de_escolha']), f'{s["dependem_de_escolha"]}')
        confere(not any(l['rede'] == GHCN_D for l in s['diario']), 'leu o GHCN-Daily sem a escolha do m_flag')
        s = montar(lista, raiz, regras_leitura_com(inv, ghcnd_m_flag='descartar'))
        confere_diario({k: v for k, v in diario_de(s).items() if k[1] == GHCN_D}, base)
        s = montar(lista, raiz, regras_leitura_com(inv, ghcnd_m_flag='manter'))
        E = dict(base)
        E[('BR000047002', GHCN_D, date(1961, 1, 3), P)] = (0.0, None, None)
        E[('BR000047002', GHCN_D, date(1961, 1, 4), TX)] = (25.0, None, None)
        confere_diario({k: v for k, v in diario_de(s).items() if k[1] == GHCN_D}, E)
    finally:
        shutil.rmtree(raiz)


@caso('LEI-7 (⚠) CSV do BDMEP fora do padrão dados_*_D_*.csv: vai para avisos e não derruba o ZIP')
def lei7():
    raiz, lista, inv = preparar()
    try:
        regrava(raiz, lista, BDMEP, zip_bytes([('dados_83997_D_1961-01-01_2026-11-30.csv', conv_csv()),
                                               ('leiame.csv', 'texto qualquer;sem dados\n'.encode('latin1'))]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        confere(BDMEP in {x['arquivo'] for x in s['lidos']}, f'ZIP não lido: {s["não_lidos"]}')
        confere(BDMEP not in {n['arquivo'] for n in s['não_lidos']}, 'ZIP em não_lidos')
        confere(any('leiame.csv' in a for a in s['avisos']), f'avisos {s["avisos"]}')
        confere_diario(diario_de(s), esperado_diario())
    finally:
        shutil.rmtree(raiz)


# ------------------------------------------------------------------------------------------------ [21/12/2026] item (2)
AUTO00 = 'INMET_automaticas_2000.zip'
NOME00 = '2000/INMET_CO_DF_A001_BRASILIA_07-05-2000_A_31-12-2000.CSV'


@caso('RAD-1 (Emenda da radiação) dia com as 12 horas de 10 a 21 UTC com valor e as outras em branco: soma, '
      'horas_com_dado = 24, aviso com 12 horas contadas como 0; dia sem uma hora de 10–21 UTC fica sem valor; o '
      'ponto da radiação saiu de dependem_de_escolha')
def rad1():
    raiz, lista, inv = preparar()
    try:
        _, _, d29, d30, d31, d1 = horas_auto()
        s = montar(lista, raiz, regras_leitura_com(inv))
        g = diario_de(s)
        confere(('A001', INMET_A, d31, RS) in g, 'sem a radiação de 31/12')
        v, st, h = g[('A001', INMET_A, d31, RS)]
        confere(perto(v, 24.0) and h == 24, f'radiação de 31/12: {v} com {h} horas')
        confere(('A001', INMET_A, d30, RS) not in g, '30/12 (sem a hora de 21 UTC) saiu com radiação')
        confere(('A001', INMET_A, d1, RS) not in g, '01/01 (radiação vazia) saiu com radiação')
        av = [a for a in s['avisos'] if 'Emenda da radiação' in a]
        confere(len(av) == 1 and 'A001' in av[0] and '12 horas' in av[0] and '1 dia' in av[0], f'avisos {av}')
        confere(not any('radiação solar das automáticas' in d['item'] for d in s['dependem_de_escolha']),
                f'{s["dependem_de_escolha"]}')
    finally:
        shutil.rmtree(raiz)


@caso('RAD-2 (Emenda da radiação) radiação em branco às 15 UTC de 31/12: o dia sai sem radiação; as outras '
      'variáveis do dia ficam')
def rad2():
    raiz, lista, inv = preparar()
    try:
        a, _, d29, d30, d31, d1 = horas_auto()
        a2 = [(d, h, ch, ('' if (d == d31 and h == 15) else rad), tx, tn, ur, ve) for d, h, ch, rad, tx, tn, ur, ve in a]
        regrava(raiz, lista, AUTO00, zip_bytes([(NOME00, auto_csv(False, a2))]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        E = esperado_diario()
        del E[('A001', INMET_A, d31, RS)]
        confere_diario(diario_de(s), E)
        confere(not any('Emenda da radiação' in a for a in s['avisos']), f'{s["avisos"]}')
    finally:
        shutil.rmtree(raiz)


@caso('RAD-3 (Emenda da radiação) 31/12 sem a linha das 23 UTC: a radiação fica (24,0, horas_com_dado = 24); o '
      'aviso separa 11 horas em branco e 1 sem linha')
def rad3():
    raiz, lista, inv = preparar()
    try:
        a, _, d29, d30, d31, d1 = horas_auto()
        a2 = [x for x in a if not (x[0] == d31 and x[1] == 23)]
        regrava(raiz, lista, AUTO00, zip_bytes([(NOME00, auto_csv(False, a2))]))
        s = montar(lista, raiz, regras_leitura_com(inv))
        g = diario_de(s)
        confere(('A001', INMET_A, d31, RS) in g, 'sem a radiação de 31/12')
        v, st, h = g[('A001', INMET_A, d31, RS)]
        confere(perto(v, 24.0) and h == 24, f'radiação de 31/12: {v} com {h} horas')
        av = [a for a in s['avisos'] if 'Emenda da radiação' in a]
        confere(len(av) == 1 and '12 horas' in av[0] and '11 em branco' in av[0] and '1 sem linha' in av[0],
                f'avisos {av}')
    finally:
        shutil.rmtree(raiz)


@caso('ESC-1 escolhas registradas (68f942a): regras_leitura_registradas() traz os nomes das redes (4), q_flag e '
      'm_flag "descartar" (7, 8); com elas a leitura lê as 5 redes; código OMM e ICAO vazios (11) e fora de '
      'dependem_de_escolha')
def esc1():
    import leitura_d39 as L
    r = L.regras_leitura_registradas()
    confere(r['nome_da_rede'] == {'INMET convencionais': 'INMET convencional',
                                  'INMET automáticas 2000-2025': 'INMET automática',
                                  'INMET automáticas 2026 até 30/11': 'INMET automática',
                                  'ANA Hidroweb (pluviômetros)': 'ANA convencional',
                                  'ANA telemétricas 2026': 'ANA telemétrica',
                                  'GHCN-Daily': 'GHCN-Daily'}, f'nome_da_rede {r["nome_da_rede"]}')
    confere(r['ghcnd_q_flag'] == 'descartar' and r['ghcnd_m_flag'] == 'descartar', f'{r}')
    r['nome_da_rede'].clear()
    confere(L.regras_leitura_registradas()['nome_da_rede'], 'a cópia devolvida não é independente')
    raiz, lista, inv = preparar()
    try:
        rl = L.regras_leitura_registradas()
        rl['altura_do_anemômetro_da_ficha_m'] = dict(REGRAS_LEITURA['altura_do_anemômetro_da_ficha_m'])
        rl['passo_da_ficha'] = {}
        rl['cadastros_fora_da_lista'] = {ANA_C: {'caminho': inv, 'sha256': sha(inv)}}
        s = montar(lista, raiz, rl)
        confere({l['rede'] for l in s['diario']} == {INMET_C, INMET_A, ANA_C, ANA_T, GHCN_D},
                f'redes {sorted({l["rede"] for l in s["diario"]})}')
        confere_diario(diario_de(s), esperado_diario())
        confere(all(c['código_OMM'] == '' and c['código_ICAO'] == '' for c in s['cadastro']), 'OMM/ICAO não vazios')
        confere(not any('código_OMM' in d['item'] for d in s['dependem_de_escolha']), f'{s["dependem_de_escolha"]}')
    finally:
        shutil.rmtree(raiz)


def linha_ghcnd(ident, lat, lon, elev, state='', nome='', gsn='', hcn='', wmo=''):
    """Uma linha do ghcnd-stations.txt nas colunas fixas do readme da NOAA ([21/12/2026], casos GHC)."""
    return f'{ident:<11} {lat:>8.4f} {lon:>9.4f} {elev:>6.1f} {state:<2} {nome:<30} {gsn:<3} {hcn:<3} {wmo:<5}'


def ghcnd_stations(raiz, linhas):
    cam = os.path.join(raiz, 'fora', 'ghcnd-stations.txt')
    with open(cam, 'w', encoding='utf-8') as f:
        f.write('\n'.join(linhas) + '\n')
    return cam


@caso('GHC-1 cadastro do GHCN-Daily pelo ghcnd-stations.txt (fora da lista, SHA-256 conferido): latitude, longitude, '
      'altitude, UF vazia, região pela RE-1, OMM vazio (escolha 11), dias_com_valor_por_ano; só as estações lidas; '
      'a falta do cadastro do GHCN-Daily sai de dependem_de_escolha  [21/12/2026, 22:27:00 UTC, item (3)]')
def ghc1():
    raiz, lista, inv = preparar()
    try:
        cam = ghcnd_stations(raiz, [
            linha_ghcnd('AE000041196', 25.333, 55.517, 34.0, nome='SHARJAH INTER. AIRP', gsn='GSN', wmo='41196'),
            linha_ghcnd('BR000047002', -25.4, -52.0, 812.5, nome='ESTACAO TESTE', gsn='GSN', wmo='83811'),
            linha_ghcnd('BR000099999', -10.0, -50.0, -999.9, nome='SEM SERIE')])
        rl = regras_leitura_com(inv)
        rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': sha(cam)}
        s = montar(lista, raiz, rl)
        cad = {(c['rede'], c['estação']): c for c in s['cadastro']}
        confere((GHCN_D, 'BR000047002') in cad, f'{sorted(cad)}')
        confere(not any(r == GHCN_D and e != 'BR000047002' for r, e in cad), f'{sorted(cad)}')
        g = cad.get((GHCN_D, 'BR000047002'), {})
        confere(perto(g.get('latitude'), -25.4) and perto(g.get('longitude'), -52.0) and perto(g.get('altitude'), 812.5),
                f'{g}')
        confere(g.get('UF') is None and g.get('região') == SU and g.get('operadora') == '' and g.get('código_OMM') == ''
                and g.get('código_ICAO') == '' and g.get('guardada') is None
                and g.get('trocas_de_metadado') == [] and g.get('altura_do_vento_m') is None, f'{g}')
        confere(g.get('dias_com_valor_por_ano') == {P: {1961: 1}, TX: {1961: 1}, TN: {1961: 1}},
                f'{g.get("dias_com_valor_por_ano")}')
        confere(not any(d['rede'] == GHCN_D and 'cadastro' in d['item'] for d in s['dependem_de_escolha']),
                f'{s["dependem_de_escolha"]}')
        confere(any(c['rede'] == ANA_C for c in s['cadastro']), 'cadastro da ANA convencional sumiu')
    finally:
        shutil.rmtree(raiz)


@caso('GHC-2 ghcnd-stations.txt com SHA-256 errado: "parar" levanta ErroSHA256 antes de ler; "registrar" recusa, a '
      'série é lida e a falta do cadastro do GHCN-Daily fica listada  [21/12/2026, 22:27:00 UTC, item (3)]')
def ghc2():
    import leitura_d39 as L
    raiz, lista, inv = preparar()
    try:
        cam = ghcnd_stations(raiz, [linha_ghcnd('BR000047002', -25.4, -52.0, 812.5)])
        rl = regras_leitura_com(inv)
        rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': '2' * 64}
        try:
            montar(lista, raiz, rl)
            confere(False, 'não levantou ErroSHA256')
        except L.ErroSHA256:
            pass
        s = montar(lista, raiz, rl, ao_divergir='registrar')
        confere(any(r['arquivo'] == cam for r in s['recusados']), f'{s["recusados"]}')
        confere(not any(c['rede'] == GHCN_D for c in s['cadastro']), 'cadastro do GHCN-Daily montado')
        confere(any(l['rede'] == GHCN_D for l in s['diario']), 'série do GHCN-Daily não lida')
        confere(any(d['rede'] == GHCN_D and 'cadastro' in d['item'] for d in s['dependem_de_escolha']),
                f'{s["dependem_de_escolha"]}')
    finally:
        shutil.rmtree(raiz)


@caso('GHC-3 estação sem linha no ghcnd-stations.txt, ou com latitude ilegível: aviso e fora do cadastro; altitude '
      '-999.9 vira vazia  [21/12/2026, 22:27:00 UTC, item (3)]')
def ghc3():
    raiz, lista, inv = preparar()
    try:
        for linhas, ficha in (([linha_ghcnd('BR000011111', -25.4, -52.0, 812.5)], 'sem linha'),
                              ([linha_ghcnd('BR000047002', -25.4, -52.0, 812.5).replace(' -25.4000', '      abc')],
                               'ilegível')):
            cam = ghcnd_stations(raiz, linhas)
            rl = regras_leitura_com(inv)
            rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': sha(cam)}
            s = montar(lista, raiz, rl)
            confere(not any(c['rede'] == GHCN_D for c in s['cadastro']), f'{ficha}: cadastro do GHCN-Daily montado')
            confere(any('BR000047002' in a for a in s['avisos']), f'{ficha}: sem aviso {s["avisos"]}')
            confere(any(l['rede'] == GHCN_D for l in s['diario']), f'{ficha}: série não lida')
        cam = ghcnd_stations(raiz, [linha_ghcnd('BR000047002', -25.4, -52.0, -999.9)])
        rl = regras_leitura_com(inv)
        rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': sha(cam)}
        s = montar(lista, raiz, rl)
        g = [c for c in s['cadastro'] if c['rede'] == GHCN_D]
        confere(len(g) == 1 and g[0]['altitude'] is None and perto(g[0]['latitude'], -25.4), f'{g}')
    finally:
        shutil.rmtree(raiz)


@caso('GHC-4 o ghcnd-stations.txt sem o caminho no regras_leitura: a falta do cadastro do GHCN-Daily segue listada '
      '(como hoje); o arquivo de cadastro não entra no diário  [21/12/2026, 22:27:00 UTC, item (3)]')
def ghc4():
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv))
        confere(any(d['rede'] == GHCN_D and 'cadastro' in d['item'] for d in s['dependem_de_escolha']),
                f'{s["dependem_de_escolha"]}')
        confere(not any(c['rede'] == GHCN_D for c in s['cadastro']), 'cadastro do GHCN-Daily sem o arquivo')
        confere_diario(diario_de(s), esperado_diario())
    finally:
        shutil.rmtree(raiz)


@caso('GHC-5 a linha ghcnd/ghcnd-stations.txt da lista congelada (rede GHCN-Daily) não é lida como série: SHA-256 '
      'conferido, nada no diário, fora de não_lidos, com aviso; as séries do GHCN-Daily seguem iguais  [21/12/2026, '
      '23:02:35 UTC, item (2)]')
def ghc5():
    raiz, lista, inv = preparar()
    try:
        cam = os.path.join(raiz, 'ghcnd', 'ghcnd-stations.txt')
        with open(cam, 'w', encoding='utf-8') as f:
            f.write(linha_ghcnd('BR000047002', -25.4, -52.0, 812.5) + '\n')
        lista = lista + [{'rede': 'GHCN-Daily', 'guardado_em': 'sintético', 'pacote': '',
                          'arquivo': 'ghcnd/ghcnd-stations.txt', 'bytes': str(os.path.getsize(cam)),
                          'sha256': sha(cam), 'fonte_do_sha256': 'sha256_redes_D39_20261220T225620Z.csv'}]
        s = montar(lista, raiz, regras_leitura_com(inv))
        confere(not any(n['arquivo'] == 'ghcnd/ghcnd-stations.txt' for n in s['não_lidos']), f'{s["não_lidos"]}')
        confere(any('ghcnd-stations.txt' in a for a in s['avisos']), f'sem aviso: {s["avisos"]}')
        confere_diario(diario_de(s), esperado_diario())
        ruim = [dict(l) for l in lista]
        ruim[-1]['sha256'] = '3' * 64
        s = montar(ruim, raiz, regras_leitura_com(inv), ao_divergir='registrar')
        confere(any(r['arquivo'] == 'ghcnd/ghcnd-stations.txt' for r in s['recusados']), f'{s["recusados"]}')
    finally:
        shutil.rmtree(raiz)


def esperado_janela():
    """Janela da escolha 1 com o rótulo no fim do intervalo, à mão, para as horas de horas_auto()."""
    _, _, d29, d30, d31, d1 = horas_auto()
    f10 = u2(1.0, 10.0)
    E = {}

    def e(d, var, v, h):
        E[('A001', INMET_A, d, var)] = (v, None, h)
    e(d30, P, 0.0, 11)                                   # rótulos 00–10 de 30/12 (não há 29/12)
    e(d31, P, 11 * 1.0, 21)                              # 11–20 de 30/12 (10 h, 0) + 00–10 de 31/12 (11 h, 1,0)
    e(d1, P, 1.0 + 12 * 0.2 + 11 * 0.5, 24)              # 11 (1,0) e 12–23 (0,2) de 31/12 + 00–10 de 01/01 (0,5)
    e(date(2001, 1, 2), P, 0.5, 13)                      # 11 (0,5) e 12–23 (0) de 01/01
    e(d29, TX, 20.0, 1)                                  # rótulo 00 de 30/12 = 23 a 24 UTC de 29/12
    e(d29, TN, 10.0, 1)
    e(d29, UR, 50.0, 1)
    e(d29, VT, 1.0 * f10, 1)
    e(d30, TX, 40.0, 21)                                 # rótulos 01–20 de 30/12 e 00 de 31/12
    e(d30, TN, 11.0, 21)                                 # o rótulo 00 de 30/12 (10 °C) é de 29/12
    e(d30, UR, (20 * 50 + 60) / 21, 21)
    e(d30, VT, (20 * 1.0 + 4.0) / 21 * f10, 21)          # o vento 4 do rótulo 00 de 31/12 é de 30/12
    e(d31, TX, 30.0, 24)                                 # rótulos 01–23 de 31/12 e 00 de 01/01
    e(d31, TN, 15.0, 24)
    e(d31, UR, (11 * 80 + 11 * 60 + 90) / 23, 23)
    e(d31, VT, (23 * 2.0 + 3.0) / 24 * f10, 24)
    e(d31, RS, 24.0, 24)                                 # rótulos 10–21 com 2.000 kJ; 30/12 sem o rótulo 21: sem valor
    e(d1, TX, 28.5, 23)                                  # rótulos 01–23 de 01/01 (não há 02/01)
    e(d1, TN, 18.5, 23)
    e(d1, UR, 90.0, 23)
    e(d1, VT, 3.0 * f10, 23)
    return E


@caso('JAN-1 (escolha (b): rótulo = fim do intervalo) janela das automáticas à mão: precipitação de 10 UTC de D−1 a 10 '
      'UTC de D (rótulos 11–23 e 00–10); ar e radiação de 0 a 24 UTC (rótulos 01–23 e 00 do dia seguinte), juntando '
      'dois ZIPs; o diário nominal não muda  [21/12/2026, 23:18:49 UTC, item (6)]')
def jan1():
    raiz, lista, inv = preparar()
    try:
        s = montar(lista, raiz, regras_leitura_com(inv))
        for l in s['janela_das_automáticas']:
            confere(set(l) == {'estação', 'rede', 'data', 'variável', 'valor', 'status_ana', 'horas_com_dado'},
                    f'colunas da janela: {sorted(l)}')
        confere_diario(diario_de({'diario': s['janela_das_automáticas']}), esperado_janela())
        confere_diario(diario_de(s), esperado_diario())
        # [depois da revisão] Emenda da radiação, item 1: aviso com as horas contadas como 0 (31/12: 24 − 12 = 12)
        confere(any('janela da escolha 1: 12 horas' in a and 'em 1 dia(s)' in a for a in s['avisos']), f'{s["avisos"]}')
        confere(not any('rótulo' in d['item'] for d in s['dependem_de_escolha']),
                f'o rótulo segue em aberto: {s["dependem_de_escolha"]}')
    finally:
        shutil.rmtree(raiz)


@caso('JAN-2 a janela é a de janela_d39.diario_de_horarias() com início = rótulo − 1 hora (dias com ≥ 22 horas; '
      'precipitação e variáveis do ar), com falhas de horas  [21/12/2026, 23:18:49 UTC, item (6)]')
def jan2():
    import datetime as dt
    import janela_d39
    raiz, lista, inv = preparar()
    try:
        hs = []
        d0 = date(2001, 3, 1)
        for i in range(24 * 6):                          # 6 dias; faltam 1 hora no 2º, 2 no 3º e 3 no 4º
            d, h = d0 + dt.timedelta(days=i // 24), i % 24
            if (i // 24, h) in {(1, 5), (2, 5), (2, 13), (3, 2), (3, 3), (3, 4)}:
                continue
            hs.append((d, h, ((i * 7) % 11) / 10, '', 20.0 + (i * 5) % 13, 10.0 + (i * 3) % 7, 40 + (i * 11) % 37,
                       1.0 + (i * 2) % 5))
        zip_com(os.path.join(raiz, 'INMET_automaticas_2001.zip'),
                'INMET_CO_DF_A001_BRASILIA_01-01-2001_A_31-12-2001.CSV', auto_csv(True, hs))
        ls = [dict(l) for l in lista if l['arquivo'] == 'INMET_automaticas_2001.zip']
        ls[0]['sha256'] = sha(os.path.join(raiz, ls[0]['arquivo']))
        s = montar(ls, raiz, regras_leitura_com(inv))
        fv = u2(1.0, 10.0)
        horarias = []
        for d, h, ch, _, tx, tn, ur, ve in hs:
            ini = dt.datetime(d.year, d.month, d.day, h) - dt.timedelta(hours=1)
            for var, v in ((P, ch), (TX, tx), (TN, tn), (UR, ur), (VT, ve * fv)):
                horarias.append({'estação': 'A001', 'variável': var, 'início': ini, 'valor': float(v)})
        reg = {'janela_do_dia': {P: (-14, 10), TX: (0, 24), TN: (0, 24), UR: (0, 24), VT: (0, 24)},
               'horas_mínimas_do_dia': 22,
               'agregação_do_dia': {P: 'soma', TX: 'máxima', TN: 'mínima', UR: 'média', VT: 'média'}}
        esp = {('A001', INMET_A, l['data'], l['variável']): (l['valor'], None, l['horas'])
               for l in janela_d39.diario_de_horarias(horarias, reg)}
        got = {k: v for k, v in diario_de({'diario': s['janela_das_automáticas']}).items() if v[2] >= 22}
        confere(len(esp) >= 15, f'poucos dias no esperado: {len(esp)}')
        confere_diario(got, esp)
    finally:
        shutil.rmtree(raiz)


@caso('JAN-3 sem automáticas na lista, a janela sai vazia; a hora repetida com valores diferentes também sai da janela '
      ' [21/12/2026, 23:18:49 UTC, item (6)]')
def jan3():
    raiz, lista, inv = preparar()
    try:
        s = montar([l for l in lista if not l['rede'].startswith('INMET automáticas')], raiz, regras_leitura_com(inv))
        confere(s['janela_das_automáticas'] == [], f'{s["janela_das_automáticas"][:2]}')
        a, *_ = horas_auto()
        d31 = date(2000, 12, 31)
        a = a + [(d31, 5, 9.0, '', 25.0, 20.0, 80, 2.0)]                   # 05 UTC de novo, com outra chuva
        zip_com(os.path.join(raiz, 'INMET_automaticas_2000.zip'),
                '2000/INMET_CO_DF_A001_BRASILIA_07-05-2000_A_31-12-2000.CSV', auto_csv(False, a))
        ls = [dict(l) for l in lista if l['arquivo'] == 'INMET_automaticas_2000.zip']
        ls[0]['sha256'] = sha(os.path.join(raiz, ls[0]['arquivo']))
        g = diario_de({'diario': montar(ls, raiz, regras_leitura_com(inv))['janela_das_automáticas']})
        v = g[('A001', INMET_A, d31, P)]
        confere(abs(v[0] - 10.0) < 1e-9 and v[2] == 20, f'31/12: {v} (esperado 10,0 mm em 20 horas)')
    finally:
        shutil.rmtree(raiz)


TOL = {'distância_km': 1.0, 'altitude_m': 10.0}


def le_trocas(arquivos, regras=None, **mais):
    """arquivos: [(ano, {campo: texto novo no cabeçalho})], cada um num ZIP próprio, com 24 horas em 1º de janeiro; o ZIP de 2000 é
    o do preparar(), com o metadado de sempre. Devolve (trocas que contam, trocas menores, a saída) da A001."""
    import leitura_d39 as L
    raiz, lista, inv = preparar()
    try:
        _, b, *_ = horas_auto()
        velho = {'latitude': b'LATITUDE:;-15,78944444', 'longitude': b'LONGITUDE:;-47,92583332', 'altitude': b'ALTITUDE:;1160,96', 'UF': b'UF:;DF'}
        for ano, muda in arquivos:
            csv_ = auto_csv(True, [(date(ano, 1, 1),) + x[1:] for x in b])
            for campo, texto in muda.items():
                novo = velho[campo].split(b':;')[0] + b':;' + texto.encode('latin1')
                confere(csv_.count(velho[campo]) == 1, f'cabeçalho sintético sem {campo}')
                csv_ = csv_.replace(velho[campo], novo)
            conteudo = zip_bytes([(NOME01.replace('2001', str(ano)), csv_)])
            if ano == 2001:
                regrava(raiz, lista, AUTO01, conteudo)
            else:
                acrescenta(raiz, lista, 'INMET automáticas 2000-2025', f'INMET_automaticas_{ano}.zip', conteudo)
        s = L.montar(lista, raiz, regras_leitura_com(inv, **mais), regras=REGRAS if regras is None else regras)
        c = [c for c in s['cadastro'] if (c['rede'], c['estação']) == (INMET_A, 'A001')][0]
        return c['trocas_de_metadado'], c['trocas_de_metadado_menores'], s
    finally:
        shutil.rmtree(raiz)


@caso('MET-1 (6-2): só conta a troca que passa de 1 km ou de 10 m; igual a 10 m não passa; a menor fica anotada, com a data, o '
      'que mudou e o tamanho  [22/12/2026, item (28)]')
def met1():
    d1 = date(2001, 1, 1)
    # 0,0089° = 0,990 km; 0,0091° = 1,012 km; altitude 1160,96 ± 10,00 e ± 10,01; em longitude, 1° = 111,195 × cos(15,789°) =
    # 107,0 km: 0,005° = 0,535 km e 0,02° = 2,140 km
    for muda, conta in (({'latitude': '-15,79834444'}, False), ({'latitude': '-15,79854444'}, True),
                        ({'latitude': '-15,78034444'}, True), ({'altitude': '1170,96'}, False),
                        ({'altitude': '1150,96'}, False), ({'altitude': '1170,97'}, True), ({'altitude': '1150,95'}, True),
                        ({'latitude': '-15,79834444', 'altitude': '1170,96'}, False),
                        ({'latitude': '-15,78954444', 'altitude': '1171,00'}, True), ({'UF': 'GO'}, False),
                        ({'longitude': '-47,93083332'}, False), ({'longitude': '-47,94583332'}, True)):
        t, men, s = le_trocas([(2001, muda)], **{'tolerância_da_troca_de_metadado': TOL})
        x, vazio = (t, men) if conta else (men, t)
        confere(len(x) == 1 and vazio == [], f'{muda}: contam {t}; menores {men}')
        confere(len(x[0]) == 2 and x[0][0] == d1 and type(x[0][0]) is date, f'{muda}: {x}')
        confere(all(c in x[0][1] for c in muda), f'{muda}: o que mudou: {x}')
        confere('km' in x[0][1] and ' m' in x[0][1], f'{muda}: sem o tamanho: {x}')
        confere(not any('tolerância' in d['item'] for d in s['dependem_de_escolha']), f'{s["dependem_de_escolha"]}')
        confere_diario(diario_de(s), esperado_diario())                      # nenhum valor do diário muda


@caso('MET-2 (6-2): cada arquivo é comparado com o anterior, e mudanças pequenas seguidas não se somam; numa série com as duas, '
      'cada troca vai para a sua lista  [22/12/2026, item (28)]')
def met2():
    # 2001: +6 m; 2002: +12 m (6 m do anterior); 2003: +30 m (18 m do anterior); 2004: igual ao de 2003
    t, men, _ = le_trocas([(2001, {'altitude': '1166,96'}), (2002, {'altitude': '1172,96'}), (2003, {'altitude': '1190,96'}),
                           (2004, {'altitude': '1190,96'})], **{'tolerância_da_troca_de_metadado': TOL})
    confere([x[0] for x in t] == [date(2003, 1, 1)], f'contam {t}')
    confere([x[0] for x in men] == [date(2001, 1, 1), date(2002, 1, 1)], f'menores {men}')
    # 16,10 − 6,10 dá 10,000000000000002 no ponto flutuante: são 10 m, e não passa
    t, men, _ = le_trocas([(2001, {'altitude': '6,10'}), (2002, {'altitude': '16,10'})], **{'tolerância_da_troca_de_metadado': TOL})
    confere([x[0] for x in t] == [date(2001, 1, 1)] and [x[0] for x in men] == [date(2002, 1, 1)], f'{t}; {men}')


@caso('MET-3 (6-2): com a altitude, a latitude ou a longitude faltando num dos lados, a troca conta  [22/12/2026, item (28)]')
def met3():
    for muda in ({'altitude': ''}, {'latitude': ''}, {'longitude': ''}):
        t, men, _ = le_trocas([(2001, muda), (2002, {})], **{'tolerância_da_troca_de_metadado': TOL})
        confere([x[0] for x in t] == [date(2001, 1, 1), date(2002, 1, 1)] and men == [], f'{muda}: {t}; {men}')


@caso('MET-4: sem a tolerância no regras_leitura, ou sem o raio no regras, toda diferença conta, como antes, e o ponto vai para '
      'dependem_de_escolha  [22/12/2026, item (28)]')
def met4():
    for mais, regras in (({}, None), ({'tolerância_da_troca_de_metadado': TOL},
                                      {k: v for k, v in REGRAS.items() if k != 'raio_da_terra_km'})):
        t, men, s = le_trocas([(2001, {'latitude': '-15,78944445'})], regras=regras, **mais)
        confere(len(t) == 1 and men == [], f'contam {t}; menores {men}')
        confere(any('troca de metadado' in d['item'] and d['rede'] == INMET_A for d in s['dependem_de_escolha']),
                f'{s["dependem_de_escolha"]}')


@caso('MET-5 (6-2): regras_leitura_registradas() traz 1 km e 10 m, em cópia nova; a troca menor não divide a série na DS-1 '
      '(deslocamento_d39.py), e a que conta divide  [22/12/2026, item (28)]')
def met5():
    import deslocamento_d39 as DS
    import leitura_d39 as L
    r = L.regras_leitura_registradas()
    confere(r['tolerância_da_troca_de_metadado'] == TOL, f'{r}')
    r['tolerância_da_troca_de_metadado']['altitude_m'] = 99
    confere(L.regras_leitura_registradas()['tolerância_da_troca_de_metadado'] == TOL, 'a cópia não é independente')
    for alt, n in (('1165,96', 1), ('1190,96', 2)):
        _, _, s = le_trocas([(2001, {'altitude': alt})], **{'tolerância_da_troca_de_metadado': TOL})
        di = [l for l in s['janela_das_automáticas'] if l['variável'] == P]
        confere({l['data'].year for l in di} == {2000, 2001}, f'{di}')
        ts = DS.deslocamento(di, s['cadastro'], {'raio_da_terra_km': 6371.0,
                                                 'deslocamento': DS.regras_deslocamento_registradas()})['trechos']
        confere(len(ts) == n, f'altitude {alt}: {ts}')


# ------------------------------------------------------------------------------------------------ [22/12/2026] OM-1 e COD-1
REGRAS_DUP = {'duplicatas': {'distância_máxima_km': 1.0, 'dias_em_comum_mínimo': 365, 'fração_de_idênticos_mínima': 0.99,
                        'r_mínimo_só_precipitação': 0.99,
                        'tolerância_de_idêntico': {P: 0.05, TX: 0.05, TN: 0.05, UR: 0.5, VT: 0.05},
                        'folga_de_arredondamento': 1e-6, 'texto_da_operadora_INMET': 'INMET',
                        'pares_da_escolha_3': [], 'redes_do_INMET': [INMET_C, INMET_A],
                        'redes_da_ANA': [ANA_C, ANA_T], 'redes_do_GHCN': [GHCN_D, 'GHCNh'],
                        'faixas_informativas_km': [5.0, 10.0], 'fator_para_MJ_m2_d': {'kJ m-2': 0.001, 'MJ m-2': 1.0}},
         'raio_da_terra_km': 6371.0, 'horas_mínimas_do_dia': 22}


# A convencional do INMET dos arquivos sintéticos é a 83997 (-30,5; -53,25); o posto da ANA com série, o 1036003
# (-25,5; -52,1). 1° de latitude = 111,195 km com o raio de 6.371,0 km.
def ghcnd_csv(ident, linhas):
    """linhas: (data AAAAMMDD, elemento, valor em décimos, marca de fonte[, m_flag, q_flag])."""
    return gzip.compress(''.join(f'{ident},{d},{e},{v},{(x + ["", ""])[0]},{(x + ["", ""])[1]},{s},\n'
                                 for d, e, v, s, *x in linhas).encode('utf-8'), mtime=0)


def le_repetidas(series, estacoes, postos=(), nomes_ghcnd=None, prepara=None, sem_estacoes=False, **mais):
    """series {ID: linhas}; estacoes [(ID, lat, lon, número da OMM)]; postos [(código, lat, lon)] da ANA com série na lista.
    Devolve a saída do montar()."""
    raiz, lista, inv = preparar()
    try:
        n = date(2026, 12, 31).toordinal() - date(1961, 1, 1).toordinal() + 1
        for cod, lat, lon in postos:
            val = np.full(n, -1, np.int16)
            val[:3] = [10, 20, 30]
            b = io.BytesIO()
            np.savez_compressed(b, val=val, st=np.ones(n, np.int8))
            acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', f'd17/postos/{cod}.npz', b.getvalue())
            with open(inv, 'a', encoding='utf-8') as f:
                f.write(f'{cod},BAHIA,Nordeste,{lat},{lon},ANA,ANA,1970,,True,1,1\n')
        for ident, linhas in series.items():
            acrescenta(raiz, lista, 'GHCN-Daily', f'ghcnd/{ident}.csv.gz', ghcnd_csv(ident, linhas))
        rl = regras_leitura_com(inv, **mais)
        if not sem_estacoes:
            cam = ghcnd_stations(raiz, [linha_ghcnd(i, la, lo, 100.0, nome='X', wmo=w) for i, la, lo, w in estacoes])
            rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': sha(cam)}
        kw = (prepara(raiz, lista, rl) if prepara else None) or {}
        import leitura_d39 as L
        return L.montar(lista, raiz, rl, **{'regras': REGRAS, **kw})
    finally:
        shutil.rmtree(raiz)


def linhas_de(s, ident):
    return {(l['data'].isoformat(), l['variável']): round(l['valor'], 6) for l in s['diario'] if l['estação'] == ident}


def repetida(s, ident, regra):
    x = [r for r in s['repetidas_do_ghcnd'] if r['estação'] == ident and r['regra'] == regra]
    confere(len(x) == 1, f'{ident} {regra}: {len(x)} linha(s) em {s["repetidas_do_ghcnd"]}')
    return x[0]


def do_cadastro(s, ident):
    return [c for c in s['cadastro'] if c['estação'] == ident]


SERIE_REP = [('19800101', 'PRCP', 11, 'I'), ('19800102', 'PRCP', 12, 'S'), ('19810103', 'PRCP', 13, 'S'), ('19810104', 'PRCP', 14, 'I'),
             ('19800101', 'TMAX', 301, 'I'), ('19800102', 'TMAX', 302, 'S'), ('19810101', 'TMIN', 101, 'I'), ('19810102', 'TMIN', 102, 'S')]


@caso('REP-1 (OM-1) código terminado com o número da OMM de uma convencional do INMET: saem a precipitação e as temperaturas '
      'inteiras, com qualquer marca de fonte; a estação sai do cadastro e fica na tabela, com o par, a distância e os dias por '
      'variável e ano; o código OMM do cadastro segue vazio  [22/12/2026]')
def rep1():
    s = le_repetidas({'BRM00083997': SERIE_REP}, [('BRM00083997', -30.5 + 5 / 111.19492664455873, -53.25, '83997')])
    confere(linhas_de(s, 'BRM00083997') == {}, f'{linhas_de(s, "BRM00083997")}')
    confere(do_cadastro(s, 'BRM00083997') == [], 'a estação sem nenhum dia ficou no cadastro')
    x = repetida(s, 'BRM00083997', 'OM-1')
    confere(set(x) == {'estação', 'rede', 'latitude', 'longitude', 'regra', 'rede_do_par', 'estação_do_par', 'distância_km',
                       'precipitação_que_sai', 'dias_retirados'}, f'colunas {sorted(x)}')
    confere(x['rede'] == GHCN_D and x['rede_do_par'] == INMET_C and x['estação_do_par'] == '83997'
            and x['precipitação_que_sai'] == 'inteira', f'{x}')
    confere(perto(x['distância_km'], 5.0, 0.01), f'{x["distância_km"]}')             # a latitude do arquivo tem 4 casas
    confere(x['dias_retirados'] == {P: {1980: 2, 1981: 2}, TX: {1980: 2}, TN: {1981: 2}}, f'{x["dias_retirados"]}')
    confere(len(s['repetidas_do_ghcnd']) == 1, f'{s["repetidas_do_ghcnd"]}')
    confere(all(c['código_OMM'] == '' for c in s['cadastro']), 'código OMM preenchido')
    confere(any('OM-1' in a and '1 estação' in a and '8 dia' in a for a in s['avisos']), f'sem o aviso da contagem: {s["avisos"]}')
    confere(linhas_de(s, 'BR000047002'), 'a outra estação do GHCN-Daily sumiu')


@caso('REP-2 (OM-1) código que não termina com o número: saem as temperaturas inteiras e só a precipitação com a marca S; a de '
      'outra fonte fica igual, a estação fica no cadastro e os dias por ano são os que restaram  [22/12/2026]')
def rep2():
    s = le_repetidas({'BR0D5-0001A': SERIE_REP}, [('BR0D5-0001A', -30.6, -53.25, '83997')])
    confere(linhas_de(s, 'BR0D5-0001A') == {('1980-01-01', P): 1.1, ('1981-01-04', P): 1.4}, f'{linhas_de(s, "BR0D5-0001A")}')
    c = do_cadastro(s, 'BR0D5-0001A')
    confere(len(c) == 1 and c[0]['dias_com_valor_por_ano'] == {P: {1980: 1, 1981: 1}} and c[0]['código_OMM'] == '', f'{c}')
    x = repetida(s, 'BR0D5-0001A', 'OM-1')
    confere(x['precipitação_que_sai'] == 'marca de fonte S', f'{x}')
    confere(x['dias_retirados'] == {P: {1980: 1, 1981: 1}, TX: {1980: 2}, TN: {1981: 2}}, f'{x["dias_retirados"]}')


@caso('REP-3 a distância não muda o resultado: a 0,5 km, a 5 km e a 200 km saem os mesmos dias, nas duas regras  [22/12/2026]')
def rep3():
    for km in (0.5, 5.0, 200.0):
        g = km / 111.19492664455873
        s = le_repetidas({'BRM00083997': SERIE_REP, 'BR001036003': SERIE_REP},
                         [('BRM00083997', -30.5 + g, -53.25, '83997'), ('BR001036003', -25.5 + g, -52.1, '')])
        confere(linhas_de(s, 'BRM00083997') == {}, f'{km} km: OM-1')
        confere(set(v for _d, v in linhas_de(s, 'BR001036003')) == {TX, TN}, f'{km} km: COD-1')
        for i, r in (('BRM00083997', 'OM-1'), ('BR001036003', 'COD-1')):
            confere(perto(repetida(s, i, r)['distância_km'], km, 0.01), f'{km} km: {repetida(s, i, r)}')


@caso('REP-4 (OM-1) número da OMM vazio, de uma estação que não é convencional do INMET ou só de uma automática: nada sai e '
      'nenhum par é registrado  [22/12/2026]')
def rep4():
    ids = [('BR0D5-0002A', ''), ('BRM00082000', '82000'), ('BR0D5-0003A', 'A001')]
    s = le_repetidas({i: SERIE_REP for i, _w in ids}, [(i, -30.5, -53.25, w) for i, w in ids])
    for i, _w in ids:
        confere(len(linhas_de(s, i)) == 8, f'{i}: {linhas_de(s, i)}')
    confere(s['repetidas_do_ghcnd'] == [], f'{s["repetidas_do_ghcnd"]}')


@caso('REP-5 (COD-1) código de um posto da ANA com série na lista, com 7 e com 5 algarismos: a precipitação sai inteira, as '
      'temperaturas ficam com a coordenada do GHCN-Daily, e o par sai na tabela  [22/12/2026]')
def rep5():
    s = le_repetidas({'BR001036003': SERIE_REP, 'BR000048001': SERIE_REP},
                     [('BR001036003', -25.6, -52.1, ''), ('BR000048001', -0.5, -48.0, '')], postos=[('48001', -0.6, -48.0)])
    for i, posto, lat in (('BR001036003', '1036003', -25.6), ('BR000048001', '48001', -0.5)):
        confere(linhas_de(s, i) == {('1980-01-01', TX): 30.1, ('1980-01-02', TX): 30.2, ('1981-01-01', TN): 10.1,
                                    ('1981-01-02', TN): 10.2}, f'{i}: {linhas_de(s, i)}')
        c = do_cadastro(s, i)
        confere(len(c) == 1 and perto(c[0]['latitude'], lat) and set(c[0]['dias_com_valor_por_ano']) == {TX, TN}, f'{c}')
        x = repetida(s, i, 'COD-1')
        confere(x['rede_do_par'] == ANA_C and x['estação_do_par'] == posto and x['precipitação_que_sai'] == 'inteira'
                and x['dias_retirados'] == {P: {1980: 2, 1981: 2}} and perto(x['distância_km'], 11.119, 0.01), f'{x}')
    confere(linhas_de(s, '1036003') and linhas_de(s, '48001'), 'a série da ANA sumiu')


@caso('REP-6 (COD-1) código no inventário da ANA sem série na lista, código com letra, `BR0` e 8 algarismos ou só com zeros: nada '
      'sai e nenhum par é registrado  [22/12/2026]')
def rep6():
    ids = ['BR001036004', 'BR0D1036003', 'BR011036005', 'BR011036003', 'BR000000000']
    s = le_repetidas({i: SERIE_REP for i in ids}, [(i, -25.5, -52.1, '') for i in ids],
                     postos=[('11036005', -25.5, -52.1), ('0000000', -25.5, -52.1)])
    for i in ids:
        confere(len(linhas_de(s, i)) == 8, f'{i}: {linhas_de(s, i)}')
    confere(s['repetidas_do_ghcnd'] == [], f'{s["repetidas_do_ghcnd"]}')


@caso('REP-7 as duas regras na mesma estação: a OM-1 leva as temperaturas e a marca S, e a COD-1, o resto da precipitação; cada '
      'dia retirado conta uma vez só  [22/12/2026]')
def rep7():
    s = le_repetidas({'BR001036003': SERIE_REP}, [('BR001036003', -25.6, -52.1, '83997')])
    confere(linhas_de(s, 'BR001036003') == {} and do_cadastro(s, 'BR001036003') == [], f'{linhas_de(s, "BR001036003")}')
    confere(repetida(s, 'BR001036003', 'OM-1')['dias_retirados'] == {P: {1980: 1, 1981: 1}, TX: {1980: 2}, TN: {1981: 2}},
            f'{s["repetidas_do_ghcnd"]}')
    confere(repetida(s, 'BR001036003', 'COD-1')['dias_retirados'] == {P: {1980: 1, 1981: 1}}, f'{s["repetidas_do_ghcnd"]}')


@caso('REP-8 o valor que já não entra (q_flag, m_flag, -9999) não conta como retirado; o par sem nada retirado também sai na '
      'tabela; o mesmo dia em dois arquivos conta uma vez  [22/12/2026]')
def rep8():
    ruins = [('19800101', 'PRCP', 11, 'S', 'P', ''), ('19800102', 'PRCP', 12, 'S', '', 'G'), ('19800103', 'PRCP', -9999, 'S'),
             ('19800104', 'PRCP', 14, 'I')]
    s = le_repetidas({'BR0D5-0001A': ruins}, [('BR0D5-0001A', -30.6, -53.25, '83997')])
    confere(repetida(s, 'BR0D5-0001A', 'OM-1')['dias_retirados'] == {}, f'{s["repetidas_do_ghcnd"]}')
    confere(linhas_de(s, 'BR0D5-0001A') == {('1980-01-04', P): 1.4}, f'{linhas_de(s, "BR0D5-0001A")}')

    def outra_pasta(raiz, lista, rl):
        os.makedirs(os.path.join(raiz, 'outra'))
        acrescenta(raiz, lista, 'GHCN-Daily', 'outra/BR001036003.csv.gz',
                   ghcnd_csv('BR001036003', SERIE_REP + [('19820101', 'PRCP', 9, 'I')]))
    s = le_repetidas({'BR001036003': SERIE_REP}, [('BR001036003', -25.6, -52.1, '')], prepara=outra_pasta)
    confere(repetida(s, 'BR001036003', 'COD-1')['dias_retirados'] == {P: {1980: 2, 1981: 2, 1982: 1}}, f'{s["repetidas_do_ghcnd"]}')

    def outra_marca(raiz, lista, rl):                         # as duas regras: o dia com a marca S num arquivo é da OM-1
        os.makedirs(os.path.join(raiz, 'outra'))
        acrescenta(raiz, lista, 'GHCN-Daily', 'outra/BR001036003.csv.gz', ghcnd_csv('BR001036003', [('19800102', 'PRCP', 12, 'I')]))
    s = le_repetidas({'BR001036003': SERIE_REP}, [('BR001036003', -25.6, -52.1, '83997')], prepara=outra_marca)
    confere([repetida(s, 'BR001036003', x)['dias_retirados'][P] for x in ('OM-1', 'COD-1')] == [{1980: 1, 1981: 1}] * 2,
            f'{s["repetidas_do_ghcnd"]}')
    s = le_repetidas({'BR001036003': [('19591231', 'PRCP', 5, 'I'), ('19601231', 'PRCP', 6, 'I')] + SERIE_REP},
                     [('BR001036003', -25.6, -52.1, '')])                                 # os dias de antes de 1961 também saem
    confere(repetida(s, 'BR001036003', 'COD-1')['dias_retirados'] == {P: {1959: 1, 1960: 1, 1980: 2, 1981: 2}}
            and set(v for _d, v in linhas_de(s, 'BR001036003')) == {TX, TN}, f'{s["repetidas_do_ghcnd"]}')


@caso('REP-9 com as duas escolhas em "manter" nada sai; com uma só, sai só o da outra; em "retirar", todas as outras séries, linhas do cadastro, vento medido e '
      'insolação saem iguais, valor por valor  [22/12/2026]')
def rep9():
    ent = ({'BRM00083997': SERIE_REP, 'BR001036003': SERIE_REP, 'BR0D5-0002A': SERIE_REP},
           [('BRM00083997', -30.4, -53.25, '83997'), ('BR001036003', -25.6, -52.1, ''), ('BR0D5-0002A', -20.0, -45.0, '')])
    a = le_repetidas(*ent, **{'ghcnd_mesmo_número_da_OMM': 'manter', 'ghcnd_mesmo_código_da_ANA': 'manter'})
    b = le_repetidas(*ent)
    confere(all(len(linhas_de(a, i)) == 8 for i in ent[0]) and a['repetidas_do_ghcnd'] == [], '"manter" tirou alguma linha')
    fora = ('BRM00083997', 'BR001036003')
    for k in ('diario', 'cadastro', 'vento_medido', 'insolação', 'janela_das_automáticas'):
        x, y = ([l for l in s[k] if l['estação'] not in fora] for s in (a, b))
        confere(x == y and x, f'{k} mudou nas outras estações')
    for chave, fica, sai in (('ghcnd_mesmo_número_da_OMM', 'BRM00083997', 'BR001036003'),
                             ('ghcnd_mesmo_código_da_ANA', 'BR001036003', 'BRM00083997')):
        s = le_repetidas(*ent, **{chave: 'manter'})
        confere(len(linhas_de(s, fica)) == 8 and [x['estação'] for x in s['repetidas_do_ghcnd']] == [sai]
                and len(linhas_de(s, sai)) == (4 if sai == 'BR001036003' else 0), f'{chave}: {s["repetidas_do_ghcnd"]}')


@caso('REP-10 sem uma das duas escolhas no regras_leitura, o GHCN-Daily não é lido e o ponto vai para dependem_de_escolha  '
      '[22/12/2026]')
def rep10():
    for chave in ('ghcnd_mesmo_número_da_OMM', 'ghcnd_mesmo_código_da_ANA'):
        s = le_repetidas({'BRM00083997': SERIE_REP}, [('BRM00083997', -30.4, -53.25, '83997')],
                         prepara=lambda raiz, lista, rl: rl.pop(chave) and None)
        confere(not any(l['rede'] == GHCN_D for l in s['diario']), f'leu o GHCN-Daily sem {chave}')
        confere(any(chave in d['item'] for d in s['dependem_de_escolha']), f'{s["dependem_de_escolha"]}')
        confere(any(chave in n['motivo'] for n in s['não_lidos']), f'{s["não_lidos"]}')


@caso('REP-11 sem o ghcnd-stations.txt, ou com ele ou o ZIP das convencionais recusado pelo SHA-256: a série é lida como antes, a '
      'OM-1 não é aplicada e o ponto vai para dependem_de_escolha; a COD-1, que só usa os códigos, vale  [22/12/2026]')
def rep11():
    def recusa_estacoes(raiz, lista, rl):
        rl['cadastros_fora_da_lista'][GHCN_D]['sha256'] = '2' * 64
        return {'ao_divergir': 'registrar'}

    def recusa_zip(raiz, lista, rl):
        next(l for l in lista if l['arquivo'] == BDMEP)['sha256'] = '3' * 64
        return {'ao_divergir': 'registrar'}
    for kw in ({'sem_estacoes': True}, {'prepara': recusa_estacoes}, {'prepara': recusa_zip}):
        s = le_repetidas({'BRM00083997': SERIE_REP, 'BR001036003': SERIE_REP},
                         [('BRM00083997', -30.4, -53.25, '83997'), ('BR001036003', -25.6, -52.1, '')], **kw)
        confere(len(linhas_de(s, 'BRM00083997')) == 8, f'{kw}: {linhas_de(s, "BRM00083997")}')
        confere(any('OM-1' in d['item'] and d['rede'] == GHCN_D for d in s['dependem_de_escolha']), f'{kw}: {s["dependem_de_escolha"]}')
        confere([(x['estação'], x['regra']) for x in s['repetidas_do_ghcnd']] == [('BR001036003', 'COD-1')], f'{kw}: {s["repetidas_do_ghcnd"]}')
        confere(set(v for _d, v in linhas_de(s, 'BR001036003')) == {TX, TN}, f'{kw}: {linhas_de(s, "BR001036003")}')


@caso('REP-12 lista sem posto da ANA: a COD-1 não é aplicada e o ponto vai para dependem_de_escolha  [22/12/2026]')
def rep12():
    def sem_ana(raiz, lista, rl):
        lista[:] = [l for l in lista if l['rede'] != 'ANA Hidroweb (pluviômetros)']
    s = le_repetidas({'BR001036003': SERIE_REP}, [('BR001036003', -25.6, -52.1, '')], prepara=sem_ana)
    confere(len(linhas_de(s, 'BR001036003')) == 8 and s['repetidas_do_ghcnd'] == [], f'{s["repetidas_do_ghcnd"]}')
    confere(any('COD-1' in d['item'] and d['rede'] == GHCN_D for d in s['dependem_de_escolha']), f'{s["dependem_de_escolha"]}')


@caso('REP-13 a série que devia ficar não foi lida (ZIP das convencionais com um CSV ruim; posto sem linha no inventário): sai um '
      'aviso com o par, sem a distância; sem o raio da Terra no `regras`, a distância também sai vazia, com aviso  [22/12/2026]')
def rep13():
    def zip_ruim(raiz, lista, rl):
        regrava(raiz, lista, BDMEP, zip_bytes([('dados_83997_D_x.csv', conv_csv()), ('dados_83998_D_x.csv', CSV_RUIM_BDMEP)]))
    s = le_repetidas({'BRM00083997': SERIE_REP}, [('BRM00083997', -30.4, -53.25, '83997')], prepara=zip_ruim)
    confere(repetida(s, 'BRM00083997', 'OM-1')['distância_km'] is None, f'{s["repetidas_do_ghcnd"]}')
    confere(any('OM-1' in a and '83997' in a and 'BRM00083997' in a and 'fora do cadastro' in a for a in s['avisos']), f'{s["avisos"]}')

    def sem_inventario(raiz, lista, rl):
        acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', 'd17/postos/1036009.npz',
                   open(os.path.join(raiz, 'd17/postos/1036003.npz'), 'rb').read())
    s = le_repetidas({'BR001036009': SERIE_REP}, [('BR001036009', -25.6, -52.1, '')], prepara=sem_inventario)
    x = repetida(s, 'BR001036009', 'COD-1')
    confere(x['distância_km'] is None and x['dias_retirados'] == {P: {1980: 2, 1981: 2}}, f'{x}')
    confere(any('COD-1' in a and 'BR001036009' in a and 'fora do cadastro' in a for a in s['avisos']), f'{s["avisos"]}')
    s = le_repetidas({'BRM00083997': SERIE_REP}, [('BRM00083997', -30.4, -53.25, '83997')], prepara=lambda *a: {'regras': None})
    confere(repetida(s, 'BRM00083997', 'OM-1')['distância_km'] is None and any('OM-1' in a and 'raio da Terra' in a for a in s['avisos']),
            f'{s["avisos"]}')


@caso('REP-14 regras_leitura_registradas() traz as duas escolhas em "retirar" (nº 281 e nº 313)  [22/12/2026]')
def rep14():
    import leitura_d39 as L
    r = L.regras_leitura_registradas()
    confere(r['ghcnd_mesmo_número_da_OMM'] == 'retirar' and r['ghcnd_mesmo_código_da_ANA'] == 'retirar', f'{r}')


@caso('REP-16 estação repetida com uma linha sem o campo da marca de fonte: o arquivo não é lido (formato inesperado), sem adivinhar '
      'a fonte; na estação sem repetição, a linha vale como antes  [22/12/2026]')
def rep16():
    curta = gzip.compress(b'BR0D5-0001A,19800101,PRCP,11,,\n', mtime=0)

    def troca(raiz, lista, rl):
        for i in ('BR0D5-0001A', 'BR0D5-0002A'):
            regrava(raiz, lista, f'ghcnd/{i}.csv.gz', gzip.compress(gzip.decompress(curta).replace(b'BR0D5-0001A', i.encode()), mtime=0))
    s = le_repetidas({'BR0D5-0001A': SERIE_REP, 'BR0D5-0002A': SERIE_REP},
                     [('BR0D5-0001A', -30.6, -53.25, '83997'), ('BR0D5-0002A', -30.6, -53.25, '')], prepara=troca)
    confere([n['arquivo'] for n in s['não_lidos'] if 'marca de fonte' in n['motivo']] == ['ghcnd/BR0D5-0001A.csv.gz'], f'{s["não_lidos"]}')
    confere(linhas_de(s, 'BR0D5-0001A') == {} and linhas_de(s, 'BR0D5-0002A') == {('1980-01-01', P): 1.1}, 'linhas')


@caso('REP-15 a saída entra em duplicatas() sem o par repetido: a mesma série no GHCN-Daily e no posto da ANA a 5 km não é '
      'comparada nem retirada de novo, e o que sai não aparece no pareamento  [22/12/2026]')
def rep15():
    import duplicatas_d39 as D
    s = le_repetidas({'BR001036003': SERIE_REP, 'BRM00083997': SERIE_REP},
                     [('BR001036003', -25.5, -52.1, ''), ('BRM00083997', -30.5, -53.25, '83997')])
    out = D.duplicatas(s['diario'], s['cadastro'], s['fichas'], s['vento_medido'], REGRAS_DUP)
    pares = [p for p in out['pareamento'] if any(str(v) in ('BR001036003', 'BRM00083997') for v in p.values())
             and p.get('variável', P) == P]
    confere(out['séries_retiradas'] == [] and pares == [], f'{out["séries_retiradas"]} {pares}')


# ------------------------------------------------------------------------------------------------ coordenadas corrigidas
# [23/12/2026] LAT-4 (Água Clara, 83615) e LON-1 (Itambacuri, 83490). Séries inventadas; as coordenadas são as das notas.
CHAVES_COR = {'estação', 'rede', 'latitude_original', 'longitude_original', 'latitude', 'longitude', 'distância_km', 'marca'}
CHUVA_COR = [(date(1975, 1, 1) + timedelta(days=i), (i * 7) % 53 / 10) for i in range(400)]


def bdmep_est(cod, lat, lon, alt, valores):
    cab = ['Nome: X', f'Codigo Estacao: {cod}', f'Latitude: {lat}', f'Longitude: {lon}', f'Altitude: {alt}',
           'Situacao: Desativada', 'Data Medicao;PRECIPITACAO TOTAL, DIARIO(mm);']
    return ('\n'.join(cab + [f'{d.isoformat()};{v};' for d, v in valores]) + '\n').encode('latin1')


AGUA = ('83615', '-22.45', '-52.97', '316')
ITAM = ('83490', '-18.02', '-41.02', '285')
POSTOS_COR = [('2052001', -20.45, -52.8833, 'MATO GROSSO DO SUL', 'INMET'),
              ('1841014', -18.0167, -41.70, 'MINAS GERAIS', 'INMET'),
              ('2252000', -22.50, -52.90, 'SÃO PAULO', 'DAEE')]     # vizinha do ponto antigo da 83615


def le_coords(conv=(AGUA, ITAM), postos=POSTOS_COR, chuva_postos=CHUVA_COR, ghcnd=None, auto=None, prepara=None,
              so_montar=True, **mais):
    """conv [(código, latitude, longitude, altitude)] no ZIP do BDMEP (mais a 83997 de hoje), todas com CHUVA_COR; postos da
    ANA [(código, lat, lon, UF, operadora)]; ghcnd {ID: (lat, lon, número da OMM)}; auto (código, 'lat', 'lon')."""
    raiz, lista, inv = preparar()
    try:
        regrava(raiz, lista, BDMEP, zip_bytes([('dados_83997_D_x.csv', conv_csv())]
                                              + [(f'dados_{c}_D_x.csv', bdmep_est(c, la, lo, al, CHUVA_COR))
                                                 for c, la, lo, al in conv]))
        d0 = date(1961, 1, 1).toordinal()
        n = date(2026, 12, 31).toordinal() - d0 + 1
        for cod, lat, lon, uf, op in postos:
            val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
            for d, v in chuva_postos:
                val[d.toordinal() - d0], st[d.toordinal() - d0] = round(v * 10), 1
            b = io.BytesIO()
            np.savez_compressed(b, val=val, st=st)
            acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', f'd17/postos/{cod}.npz', b.getvalue())
            with open(inv, 'a', encoding='utf-8') as f:
                f.write(f'{cod},{uf},X,{lat},{lon},{op},{op},1970,,True,1,1\n')
        if auto:
            cod, lat, lon = auto
            _, b, *_ = horas_auto()
            c = (auto_csv(True, b).replace(b'CODIGO (WMO):;A001', f'CODIGO (WMO):;{cod}'.encode())
                 .replace(b'-15,78944444', lat.encode()).replace(b'-47,92583332', lon.encode()))
            acrescenta(raiz, lista, 'INMET automáticas 2000-2025', 'INMET_automaticas_x.zip', zip_bytes([(NOME01, c)]))
        rl = regras_leitura_com(inv, **mais)
        if ghcnd:
            for ident, _ in ghcnd.items():
                acrescenta(raiz, lista, 'GHCN-Daily', f'ghcnd/{ident}.csv.gz', ghcnd_csv(ident, SERIE_REP))
            cam = ghcnd_stations(raiz, [linha_ghcnd(i, la, lo, 100.0, wmo=w) for i, (la, lo, w) in ghcnd.items()])
            rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': sha(cam)}
        kw = (prepara(raiz, lista, rl) if prepara else None) or {}
        import leitura_d39 as L
        return L.montar(lista, raiz, rl, **{'regras': REGRAS, **kw})
    finally:
        shutil.rmtree(raiz)


def cad_de(s, rede, est):
    x = [c for c in s['cadastro'] if c['rede'] == rede and c['estação'] == est]
    confere(len(x) == 1, f'{rede}:{est} {x}')
    return x[0]


def corrigida(s, est):
    x = [r for r in s.get('coordenadas_corrigidas', []) if r['estação'] == est]
    confere(len(x) == 1, f'{est}: {s.get("coordenadas_corrigidas")}')
    return x[0]


@caso('COR-1 (LAT-4) a 83615 sai com a latitude −20,45 E a longitude −52,8833; a altitude segue 316 m  [23/12/2026]')
def cor1():
    c = cad_de(le_coords(), INMET_C, '83615')
    confere(perto(c['latitude'], -20.45), f'latitude {c["latitude"]}')
    confere(perto(c['longitude'], -52.8833), f'longitude {c["longitude"]}')
    confere(perto(c['altitude'], 316.0), f'altitude {c["altitude"]}')


@caso('COR-2 a tabela traz os dois valores originais, os dois novos, a marca "coordenada corrigida" e a distância (222,6 km na '
      '83615; 71,9 km na 83490), e sai um aviso por estação  [23/12/2026]')
def cor2():
    s = le_coords()
    for est, lat0, lon0, lat, lon, km in (('83615', -22.45, -52.97, -20.45, -52.8833, 222.6),
                                          ('83490', -18.02, -41.02, -18.0167, -41.70, 71.9)):
        x = corrigida(s, est)
        confere(set(x) == CHAVES_COR, f'colunas {sorted(x)}')
        confere(x['rede'] == INMET_C and perto(x['latitude_original'], lat0) and perto(x['longitude_original'], lon0)
                and perto(x['latitude'], lat) and perto(x['longitude'], lon) and x['marca'] == 'coordenada corrigida', f'{x}')
        confere(perto(x['distância_km'], km, 0.05), f'{est}: {x["distância_km"]}')
        confere(sum(est in a and 'coordenada corrigida' in a for a in s['avisos']) == 1, f'{est}: {s["avisos"]}')
    confere(len(s['coordenadas_corrigidas']) == 2, f'{s["coordenadas_corrigidas"]}')


def pares_de(s, a, b):
    import duplicatas_d39 as D
    out = D.duplicatas(s['diario'], s['cadastro'], s['fichas'], s['vento_medido'], REGRAS_DUP)
    par = [p for p in out['pareamento'] if {p['codigo_a'], p['codigo_b']} == {a, b} and p['variavel'] == P]
    return out, par


@caso('COR-3 par 83615 × 2052001 e par 83490 × 1841014 a até 1 km: entram nas duplicatas; séries iguais, INMET operadora e ≥ 365 '
      'dias dão "duplicata" e fica a do INMET; com 300 dias, inconclusivo; com a coordenada antiga, o par não era comparado  '
      '[23/12/2026]')
def cor3():
    for conv, posto in (('83615', '2052001'), ('83490', '1841014')):
        out, par = pares_de(le_coords(), conv, posto)
        confere(len(par) == 1 and par[0]['dist_km'] <= 1.0 and par[0]['decisao'] == 'DUPLICATA_IDENTICOS', f'{conv}: {par}')
        confere([(r['rede'], r['estação']) for r in out['séries_retiradas'] if r['estação'] in (conv, posto)]
                == [(ANA_C, posto)], f'{conv}: {out["séries_retiradas"]}')
        _, par = pares_de(le_coords(chuva_postos=CHUVA_COR[:300]), conv, posto)
        confere(len(par) == 1 and par[0]['decisao'] == 'INCONCLUSIVO', f'{conv} com 300 dias: {par}')
        _, par = pares_de(le_coords(coordenadas_corrigidas=[]), conv, posto)
        confere(par == [], f'{conv} sem correção: {par}')


@caso('COR-4 a automática A756 também fica a até 1 km da 83615 (0,99 km)  [23/12/2026]')
def cor4():
    from limites_d39 import _haversine
    s = le_coords(auto=('A756', '-20,4444', '-52,8758'))
    a, c = cad_de(s, INMET_A, 'A756'), cad_de(s, INMET_C, '83615')
    d = _haversine((a['latitude'], a['longitude']), (c['latitude'], c['longitude']), 6371.0)
    confere(perto(d, 0.99, 0.01), f'{d}')


@caso('COR-5 na tabela da OM-1, o par 83615 × BR002052002 sai com 0,03 km  [23/12/2026]')
def cor5():
    s = le_coords(ghcnd={'BR002052002': (-20.45, -52.883, '83615')})
    x = repetida(s, 'BR002052002', 'OM-1')
    confere(x['estação_do_par'] == '83615' and perto(x['distância_km'], 0.03, 0.005), f'{x}')


@caso('COR-6 a região da 83615 passa a ser a da vizinha certa, Centro-Oeste (no ponto antigo era a da vizinha de SP); a da 83490 '
      'segue Sudeste  [23/12/2026]')
def cor6():
    s = le_coords()
    confere(cad_de(s, INMET_C, '83615')['região'] == CO, f'{cad_de(s, INMET_C, "83615")}')
    confere(cad_de(s, INMET_C, '83490')['região'] == SE, f'{cad_de(s, INMET_C, "83490")}')
    antigo = le_coords(coordenadas_corrigidas=[])
    confere(cad_de(antigo, INMET_C, '83615')['região'] == SE, 'o caso não exerce a troca de região')


@caso('COR-7 nenhuma outra estação muda: nem outra com a mesma coordenada antiga, nem o código 83615 em outra rede; as séries e '
      'os dias por ano saem iguais  [23/12/2026]')
def cor7():
    conv = (AGUA, ITAM, ('83616', '-22.45', '-52.97', '316'))
    postos = POSTOS_COR + [('83615', -22.45, -52.97, 'SÃO PAULO', 'DAEE')]
    a, b = le_coords(conv, postos, coordenadas_corrigidas=[]), le_coords(conv, postos)
    for k in ('diario', 'janela_das_automáticas', 'vento_medido', 'insolação', 'fichas'):
        confere(a[k] == b[k], f'{k} mudou')
    confere(perto(cad_de(b, INMET_C, '83615')['latitude'], -20.45), 'o caso não exerce a correção')
    fora = {(INMET_C, '83615'), (INMET_C, '83490')}
    for x, y in zip(a['cadastro'], b['cadastro']):
        if (x['rede'], x['estação']) in fora:
            x, y = (dict(c, latitude=None, longitude=None, região=None) for c in (x, y))
        confere(x == y, f'{x} x {y}')
    confere(len(a['cadastro']) == len(b['cadastro']), 'linhas do cadastro')
    confere(perto(cad_de(b, ANA_C, '83615')['latitude'], -22.45) and perto(cad_de(b, INMET_C, '83616')['latitude'], -22.45),
            'outra estação corrigida')


@caso('COR-8 arquivo do INMET com outra latitude, outra longitude ou sem coordenada: não corrige e avisa; o mesmo número escrito '
      'de outro jeito (−22,450) corrige  [23/12/2026]')
def cor8():
    for lat, lon in (('-22.46', '-52.97'), ('-22.45', '-52.98'), ('null', '-52.97'), ('-22.45', '')):
        for conv, est in (((('83615', lat, lon, '316'),), '83615'),):
            s = le_coords(conv)
            c = cad_de(s, INMET_C, est)
            confere(c['latitude'] != -20.45 and c['longitude'] != -52.8833, f'{lat};{lon}: corrigiu {c}')
            confere(s['coordenadas_corrigidas'] == [], f'{lat};{lon}: {s["coordenadas_corrigidas"]}')
            confere(any(est in a and 'não corrigida' in a for a in s['avisos']), f'{lat};{lon}: {s["avisos"]}')
    s = le_coords((('83490', '-18.02', '-41.03', '285'),))
    confere(perto(cad_de(s, INMET_C, '83490')['longitude'], -41.03) and s['coordenadas_corrigidas'] == []
            and any('83490' in a and 'não corrigida' in a for a in s['avisos']), f'{s["avisos"]}')
    s = le_coords((('83615', '-22,450', '-52,970', '316'),))
    confere(perto(cad_de(s, INMET_C, '83615')['latitude'], -20.45), 'não corrigiu o mesmo número')


@caso('COR-9 estação da correção fora do arquivo: a tabela sai sem linha para ela, sem aviso de erro, e nada para  [23/12/2026]')
def cor9():
    s = le_coords((AGUA,))
    confere([x['estação'] for x in s['coordenadas_corrigidas']] == ['83615'], f'{s["coordenadas_corrigidas"]}')
    confere(not any('83490' in a for a in s['avisos']), f'{s["avisos"]}')


@caso('COR-10 sem a chave no regras_leitura: nada é corrigido e o ponto vai para dependem_de_escolha  [23/12/2026]')
def cor10():
    s = le_coords(prepara=lambda raiz, lista, rl: rl.pop('coordenadas_corrigidas') and None)
    confere(perto(cad_de(s, INMET_C, '83615')['latitude'], -22.45) and s['coordenadas_corrigidas'] == [], 'corrigiu')
    confere(any('coordenadas_corrigidas' in d['item'] and d['rede'] == INMET_C for d in s['dependem_de_escolha']),
            f'{s["dependem_de_escolha"]}')
    confere(not any('coordenadas_corrigidas' in d['item'] for d in le_coords()['dependem_de_escolha']), 'depende com a chave')


@caso('COR-11 regras_leitura_registradas() traz as duas correções decididas, com os valores das notas, e nenhuma a mais; a '
      'cópia é independente  [23/12/2026]')
def cor11():
    import leitura_d39 as L
    r = L.regras_leitura_registradas()['coordenadas_corrigidas']
    confere(r == REGRAS_LEITURA['coordenadas_corrigidas'], f'{r}')
    r[0]['vale']['latitude'] = 0.0
    confere(L.regras_leitura_registradas()['coordenadas_corrigidas'][0]['vale']['latitude'] == -20.45, 'cópia dependente')


@caso('COR-12 (LON-1) a 83490 sai com a latitude −18,0167 E a longitude −41,70; a altitude segue 285 m; o 1841014 fica a 0 km  '
      '[23/12/2026]')
def cor12():
    s = le_coords()
    c = cad_de(s, INMET_C, '83490')
    confere(perto(c['latitude'], -18.0167), f'latitude {c["latitude"]}')
    confere(perto(c['longitude'], -41.70), f'longitude {c["longitude"]}')
    confere(perto(c['altitude'], 285.0), f'altitude {c["altitude"]}')
    p = cad_de(s, ANA_C, '1841014')
    confere((p['latitude'], p['longitude']) == (c['latitude'], c['longitude']), f'{p}')


@caso('COR-13 sem o raio da Terra no `regras`: corrige do mesmo jeito, e a distância sai vazia, com aviso  [23/12/2026]')
def cor13():
    s = le_coords((AGUA,), prepara=lambda *a: {'regras': None})
    x = corrigida(s, '83615')
    confere(perto(x['latitude'], -20.45) and x['distância_km'] is None, f'{x}')
    confere(any('83615' in a and 'raio da Terra' in a for a in s['avisos']), f'{s["avisos"]}')


# ------------------------------------------------------------------------------------------------ AI-1
# [23/12/2026] postos da ANA operados pelo INMET que repetem a convencional (nota datada de 23/12/2026, nº 323). Dados e
# coordenadas inventados. A 0,045° de latitude do ponto, o posto fica a 5 km.
CHAVE_AI = 'postos_da_ANA_operados_pelo_INMET'
AI = {'distância_acima_de_km': 1.0, 'distância_até_km': 10.0, 'operadora': 'INMET'}
D0 = date(1980, 12, 29)
DIAS6 = [D0 + timedelta(days=i) for i in range(6)]                       # 3 em 1980 e 3 em 1981
CONV_AI = list(zip(DIAS6[:4], [3.0, 0.0, 'null', 7.5]))                  # DIAS6[4:] não aparecem no arquivo
POSTO_AI = list(zip(DIAS6, [9.9, 1.0, 2.0, 7.5, 4.0, 5.0]))              # valores diferentes: o que conta é a data
PONTO = (-20.0, -50.0)


def km_entre(a, b):
    from limites_d39 import _haversine
    return _haversine(a, b, REGRAS['raio_da_terra_km'])


def conv_ai(cod, lat, lon, valores=CONV_AI):
    return (cod, lat, lon, valores)


def posto_ai(cod, lat, lon=-50.0, valores=POSTO_AI, operadora='INMET', uf='MATO GROSSO DO SUL'):
    return (cod, lat, lon, uf, operadora, valores)


def le_ai(conv, postos, ghcnd=None, prepara=None, sem_inventario=False, **mais):
    """conv [(código, lat, lon, [(data, mm ou 'null')])]; postos [(código, lat, lon, UF, operadora, [(data, mm)])]; ghcnd
    {ID: (lat, lon, número da OMM, linhas)}. A 83997 de hoje (em −30,5 e −53,25) vai junto."""
    raiz, lista, inv = preparar()
    try:
        regrava(raiz, lista, BDMEP, zip_bytes([('dados_83997_D_x.csv', conv_csv())]
                                              + [(f'dados_{c}_D_x.csv', bdmep_est(c, la, lo, 300, v))
                                                 for c, la, lo, v in conv]))
        d0 = date(1961, 1, 1).toordinal()
        n = date(2026, 12, 31).toordinal() - d0 + 1
        for cod, lat, lon, uf, op, valores in postos:
            val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
            for d, v in valores:
                val[d.toordinal() - d0], st[d.toordinal() - d0] = round(v * 10), 2
            b = io.BytesIO()
            np.savez_compressed(b, val=val, st=st)
            acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', f'd17/postos/{cod}.npz', b.getvalue())
            with open(inv, 'a', encoding='utf-8') as f:
                f.write(f'{cod},{uf},X,{lat},{lon},{op},{op},1970,,True,1,1\n')
        rl = regras_leitura_com(inv, **mais)
        if sem_inventario:
            del rl['cadastros_fora_da_lista'][ANA_C]
        if ghcnd:
            for ident, (_la, _lo, _w, linhas) in ghcnd.items():
                acrescenta(raiz, lista, 'GHCN-Daily', f'ghcnd/{ident}.csv.gz', ghcnd_csv(ident, linhas))
            cam = ghcnd_stations(raiz, [linha_ghcnd(i, la, lo, 100.0, wmo=w) for i, (la, lo, w, _) in ghcnd.items()])
            rl['cadastros_fora_da_lista'][GHCN_D] = {'caminho': cam, 'sha256': sha(cam)}
        kw = (prepara(raiz, lista, rl) if prepara else None) or {}
        import leitura_d39 as L
        return L.montar(lista, raiz, rl, **{'regras': REGRAS, **kw})
    finally:
        shutil.rmtree(raiz)


def precip(s, rede, est):
    """{data: (valor, status)} das linhas de precipitação da estação no diário."""
    return {l['data']: (l['valor'], l['status_ana']) for l in s['diario']
            if l['rede'] == rede and str(l['estação']) == est and l['variável'] == P}


def linha_ai(s, posto):
    x = [r for r in s.get('postos_da_ANA_do_INMET', []) if r['posto'] == posto]
    confere(len(x) == 1, f'{posto}: {s.get("postos_da_ANA_do_INMET")}')
    return x[0]


def ficam_de(s, posto):
    return sorted(precip(s, ANA_C, posto))


def depende_ai(s):
    return [d for d in s['dependem_de_escolha'] if 'AI-1' in d['item']]


@caso('AI-1 posto do INMET a 5 km: saem só os dias em que a convencional tem valor (o zero conta; dia vazio ou ausente, não; '
      'valor diferente, sai do mesmo jeito), e os outros ficam com o mesmo valor e status  [23/12/2026]')
def ai1():
    s = le_ai([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045)])
    antes = le_ai([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045)], **{CHAVE_AI: None})
    q = precip(antes, ANA_C, '2050001')
    confere(sorted(q) == DIAS6, f'{sorted(q)}')
    fica = precip(s, ANA_C, '2050001')
    confere(sorted(fica) == [DIAS6[2], DIAS6[4], DIAS6[5]], f'{sorted(fica)}')
    confere(all(fica[d] == q[d] for d in fica), f'{fica} {q}')


@caso('AI-2 a faixa decide: até 1 km nada sai; de 1 a 10 km sai; acima de 10 km nada sai; e os limites são exatos (1 km ainda '
      'é das regras antigas, 10 km ainda é da AI-1)  [23/12/2026]')
def ai2():
    for dlat, faixa, sai in ((0.0089, 'até 1 km', False), (0.0091, 'de 1 a 10 km', True), (0.0899, 'de 1 a 10 km', True),
                             (0.0900, 'mais de 10 km', False)):
        s = le_ai([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.0 - dlat)])
        x = linha_ai(s, '2050001')
        km = km_entre((-20.0 - dlat, -50.0), PONTO)
        confere(x['faixa'] == faixa and perto(x['distância_km'], km) and (len(ficam_de(s, '2050001')) < 6) == sai,
                f'{dlat}: {km} {x} {ficam_de(s, "2050001")}')
    km = km_entre((-20.045, -50.0), PONTO)
    for regra, faixa, sai in (({**AI, 'distância_acima_de_km': km}, 'até 1 km', False),
                              ({**AI, 'distância_até_km': km}, 'de 1 a 10 km', True)):
        s = le_ai([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045)], **{CHAVE_AI: regra})
        confere(linha_ai(s, '2050001')['faixa'] == faixa and (len(ficam_de(s, '2050001')) < 6) == sai, f'{regra} {s["postos_da_ANA_do_INMET"]}')


@caso('AI-3 só vale a convencional mais próxima: com uma a até 1 km e outra a 5 km, nada sai; com a mais próxima (a 3 km) sem '
      'nenhum dia de precipitação, a tabela registra o par com zero dia e a segunda não é usada  [23/12/2026]')
def ai3():
    s = le_ai([conv_ai('83001', -20.045, -50.0), conv_ai('83002', -20.0005, -50.0)], [posto_ai('2050001', -20.0)])
    x = linha_ai(s, '2050001')
    confere(x['convencional'] == '83002' and x['faixa'] == 'até 1 km' and ficam_de(s, '2050001') == DIAS6, f'{x}')
    vazia = [(d, 'null') for d in DIAS6]
    s = le_ai([conv_ai('83001', -20.045, -50.0), conv_ai('83002', -20.027, -50.0, vazia)], [posto_ai('2050001', -20.0)])
    x = linha_ai(s, '2050001')
    confere(x['convencional'] == '83002' and x['faixa'] == 'de 1 a 10 km' and x['dias_retirados'] == 0
            and ficam_de(s, '2050001') == DIAS6, f'{x}')


@caso('AI-4 empate exato de distância entre duas convencionais, de 1 a 10 km: nada sai, e o ponto vai para "depende de '
      'escolha"  [23/12/2026]')
def ai4():
    s = le_ai([conv_ai('83001', -20.045, -50.0), conv_ai('83002', -20.045, -50.0)], [posto_ai('2050001', -20.0)])
    x = linha_ai(s, '2050001')
    confere(x['faixa'] == 'empate' and x['convencional'] is None and x['dias_retirados'] == 0
            and ficam_de(s, '2050001') == DIAS6 and depende_ai(s), f'{x} {s["dependem_de_escolha"]}')


@caso('AI-5 outra operadora e automática do INMET por perto: nada sai, e a tabela só traz postos do INMET  [23/12/2026]')
def ai5():
    s = le_ai([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045, operadora='ANA'),
                                           posto_ai('2050002', -20.045, operadora='DAEE')])
    na_tabela = {r['posto'] for r in s['postos_da_ANA_do_INMET']}            # o 1036003 das fontes de teste é do INMET
    confere(ficam_de(s, '2050001') == DIAS6 and ficam_de(s, '2050002') == DIAS6 and not na_tabela & {'2050001', '2050002'},
            f'{s["postos_da_ANA_do_INMET"]}')
    s = le_ai([], [posto_ai('2050001', -15.8, -47.93)],
              prepara=lambda raiz, lista, rl: acrescenta_auto(raiz, lista, 'A001', '-15,78944444', '-47,92583332'))
    x = linha_ai(s, '2050001')
    confere(x['convencional'] == '83997' and x['faixa'] == 'mais de 10 km' and x['dias_retirados'] == 0, f'{x}')


def acrescenta_auto(raiz, lista, cod, lat, lon):
    _, b, *_ = horas_auto()
    c = (auto_csv(True, b).replace(b'CODIGO (WMO):;A001', f'CODIGO (WMO):;{cod}'.encode())
         .replace(b'-15,78944444', lat.encode()).replace(b'-47,92583332', lon.encode()))
    acrescenta(raiz, lista, 'INMET automáticas 2000-2025', 'INMET_automaticas_x.zip', zip_bytes([(NOME01, c)]))


@caso('AI-6 a distância usa a coordenada corrigida: o posto a 5 km do ponto novo da 83615 perde os dias (com a antiga, ficaria '
      'a mais de 10 km)  [23/12/2026]')
def ai6():
    s = le_ai([conv_ai('83615', '-22.45', '-52.97')], [posto_ai('2052001', -20.495, -52.8833)])
    x = linha_ai(s, '2052001')
    confere(x['convencional'] == '83615' and x['faixa'] == 'de 1 a 10 km' and x['dias_retirados'] == 3, f'{x}')
    confere(perto(x['distância_km'], km_entre((-20.495, -52.8833), (-20.45, -52.8833))), f'{x}')


@caso('AI-7 o que a COD-1 tirou do GHCN-Daily não volta quando o posto perde os dias  [23/12/2026]')
def ai7():
    linhas = [(f'{d:%Y%m%d}', 'PRCP', 99, '', '', 'S') for d in DIAS6]
    s = le_ai([conv_ai('83001', *PONTO, [(d, 1.0) for d in DIAS6])], [posto_ai('2050001', -20.045)],
              ghcnd={'BR002050001': (-20.045, -50.0, '', linhas)})
    confere(ficam_de(s, '2050001') == [] and not precip(s, GHCN_D, 'BR002050001'),
            f'{ficam_de(s, "2050001")} {precip(s, GHCN_D, "BR002050001")}')
    confere([r['estação'] for r in s['repetidas_do_ghcnd']] == ['BR002050001'], f'{s["repetidas_do_ghcnd"]}')


@caso('AI-8 dois postos com a mesma convencional: cada um perde os seus dias, na sua linha; tabela conferida à mão (distância, '
      'faixa, dias por ano e dias que ficam); e os dias por ano do cadastro saem sem os retirados  [23/12/2026]')
def ai8():
    s = le_ai([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045), posto_ai('2050002', -19.955, valores=POSTO_AI[:2])])
    a, b = linha_ai(s, '2050001'), linha_ai(s, '2050002')
    confere(a['convencional'] == b['convencional'] == '83001' and a['faixa'] == b['faixa'] == 'de 1 a 10 km', f'{a} {b}')
    confere(a['dias_retirados_por_ano'] == {1980: 2, 1981: 1} and a['dias_retirados'] == 3 and a['dias_que_ficam'] == 3, f'{a}')
    confere(b['dias_retirados_por_ano'] == {1980: 2} and b['dias_retirados'] == 2 and b['dias_que_ficam'] == 0, f'{b}')
    confere(cad_de(s, ANA_C, '2050001')['dias_com_valor_por_ano'] == {P: {1980: 1, 1981: 2}},
            f'{cad_de(s, ANA_C, "2050001")["dias_com_valor_por_ano"]}')
    c = cad_de(s, ANA_C, '2050002')                                      # perde tudo: fica no cadastro, sem série
    confere(c['dias_com_valor_por_ano'] == {} and ficam_de(s, '2050002') == [], f'{c}')
    confere(any('AI-1' in x and '5 dias' in x for x in s['avisos']), f'{s["avisos"]}')


@caso('AI-9 as outras séries saem iguais, valor por valor: a convencional, o posto de outra operadora e o resto  [23/12/2026]')
def ai9():
    ent = ([conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045), posto_ai('2050002', -20.045, operadora='ANA')])
    s, a = le_ai(*ent), le_ai(*ent, **{CHAVE_AI: None})
    fora = lambda x: [l for l in x['diario'] if not (l['rede'] == ANA_C and l['estação'] == '2050001')]
    confere(fora(s) == fora(a), 'mudou outra série')
    confere(s['insolação'] == a['insolação'] and s['vento_medido'] == a['vento_medido'], 'mudou vento ou insolação')


@caso('AI-10 sem a chave, sem o raio da Terra, sem as convencionais ou sem o inventário da ANA: nada sai, e o ponto vai para '
      '"depende de escolha"  [23/12/2026]')
def ai10():
    conv, postos = [conv_ai('83001', *PONTO)], [posto_ai('2050001', -20.045)]

    def sem_chave(raiz, lista, rl):
        rl.pop(CHAVE_AI)
    for nome, s in (('chave', le_ai(conv, postos, prepara=sem_chave)),
                    ('raio', le_ai(conv, postos, prepara=lambda *a: {'regras': None})),
                    ('convencional', le_ai([], postos, prepara=lambda raiz, lista, rl:
                                           regrava(raiz, lista, BDMEP, zip_bytes([]))))):
        confere(ficam_de(s, '2050001') == DIAS6 and depende_ai(s), f'{nome}: {s["dependem_de_escolha"]}')
    s = le_ai(conv, postos, sem_inventario=True)
    confere(ficam_de(s, '2050001') == DIAS6 and depende_ai(s), f'inventário: {s["dependem_de_escolha"]}')
    confere(not depende_ai(le_ai(conv, postos)), 'depende com tudo presente')


@caso('AI-11 regras_leitura_registradas() traz a AI-1 com 1 e 10 km e a operadora "INMET", em cópia independente  [23/12/2026]')
def ai11():
    import leitura_d39 as L
    r = L.regras_leitura_registradas()
    confere(r.get(CHAVE_AI) == AI, f'{r.get(CHAVE_AI)}')
    r[CHAVE_AI]['distância_até_km'] = 0
    confere(L.regras_leitura_registradas()[CHAVE_AI] == AI, 'cópia dependente')


def main():
    print('teste_leitura_d39: casos sintéticos')
    for c in CASOS:
        c()
    print(f'{len(CASOS) - len(FALHAS)} de {len(CASOS)} casos passaram')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
