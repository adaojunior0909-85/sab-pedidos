"""Regras da rodada da fase 1 do D39: cada número que os módulos leem de `regras`, com a fonte escrita.

[23/12/2026] "pode" do responsável de 23/12/2026 (arquivo das regras da rodada). Teste escrito antes:
pesquisa/sab_v2/teste_regras_producao_d39.py.

Uso: regras() → o `regras` da IT-1 (cópia nova); regras_leitura(raiz_dados) → o `regras_leitura` da leitura
(as escolhas registradas, a altura do anemômetro do INMET e os dois cadastros de fora, com SHA-256).

Nada aqui é novo: cada valor vem do protocolo, do registro, do código já gravado (deslocamento e leitura, chamados) ou
do sorteio gravado da rede guardada. FONTES diz o arquivo e a linha de cada um. PENDENTES não têm valor no arquivo:
'concorrentes' para a rodada com KeyError. 'satélite.fim' só dá KeyError em satelite_d39.marcados_chirps (l.37), que o
encadeamento ainda não chama: a falta dela NÃO para a rodada. 'decisão.satélite' também NÃO para: sem ela o satélite é
tratado como concorrente comum (limites_d39.py l.467, contra a MS-1). As duas entram no mesmo commit que puser o
satélite em 'concorrentes' e fizer o encadeamento passar os marcados da VZ-1. OPCIONAIS são chaves que o código
trata quando faltam.

Ficam fora daqui, porque nenhum módulo pede (entram quando o código deles for escrito): PP-10 e PP1 (10 anos, 80% dos
dias, 2.000 sorteios, blocos de 1 ano), PER-A (1961–1990 e 1991–2025), o período 1961–2025 das camadas, LC-1, VG-1 e
BRD-1. Seguem escritos no próprio código: as horas obrigatórias da radiação solar (leitura_d39.py, 10 a 21 UTC), a eq.
47 na leitura (leitura_d39.py l.380) e o N mínimo e as margens do d38.py.

Leituras declaradas (⚠):
  ⚠ janela_do_dia em horas a partir das 00 UTC do dia D: precipitação (−14, 10); as outras, (0, 24).
  ⚠ Ra_constante_solar 0,0820 é a da FAO-56 (eq. 21), a mesma do d37_t5.py; o protocolo cita a FAO-56 sem o número.
  ⚠ os três números da eq. 47 da FAO-56 (4,87; 67,8; 5,42): o protocolo cita a equação; os números são os do código
    gravado (leitura_d39.py l.380).
  ⚠ 'dias_iguais_no_mês...', 'homogeneidade.vizinhas_máximo' (XC-1, "até 5") e as siglas do IBGE seguem a letra do texto.
  ⚠ operadoras de teste com o nome da tabela das camadas; o ana_lista.csv não está no repositório para conferir. Se
    nenhuma estação casar, o encadeamento avisa.
  ⚠ 'redes_fora_da_grade' é só a RG-14; não diz que o GHCN-Daily entra na grade: ele só entra se passar no teste da
    camada B (D39 l.77 e l.741); na grade só da camada A, quem roda o acrescenta aqui.
"""
import copy
import os
from datetime import date

from deslocamento_d39 import regras_deslocamento_registradas
from leitura_d39 import regras_leitura_registradas

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
ETO = 'evapotranspiração de referência'
INMET_C, INMET_A = 'INMET convencional', 'INMET automática'
ANA_C, ANA_T, GHCN_D, GHCNH = 'ANA convencional', 'ANA telemétrica', 'GHCN-Daily', 'GHCNh'
NO, NE, CO, SE, SU = 'Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul'
REGIOES = [NO, NE, CO, SE, SU]
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']

_SIGLAS = {'AC': 'ACRE', 'AL': 'ALAGOAS', 'AP': 'AMAPA', 'AM': 'AMAZONAS', 'BA': 'BAHIA', 'CE': 'CEARA',
           'DF': 'DISTRITO FEDERAL', 'ES': 'ESPIRITO SANTO', 'GO': 'GOIAS', 'MA': 'MARANHAO', 'MT': 'MATO GROSSO',
           'MS': 'MATO GROSSO DO SUL', 'MG': 'MINAS GERAIS', 'PA': 'PARA', 'PB': 'PARAIBA', 'PR': 'PARANA',
           'PE': 'PERNAMBUCO', 'PI': 'PIAUI', 'RJ': 'RIO DE JANEIRO', 'RN': 'RIO GRANDE DO NORTE',
           'RS': 'RIO GRANDE DO SUL', 'RO': 'RONDONIA', 'RR': 'RORAIMA', 'SC': 'SANTA CATARINA', 'SP': 'SAO PAULO',
           'SE': 'SERGIPE', 'TO': 'TOCANTINS'}
_UF_REG = {**{u: NO for u in ('ACRE', 'AMAPA', 'AMAZONAS', 'PARA', 'RONDONIA', 'RORAIMA', 'TOCANTINS')},
           **{u: NE for u in ('ALAGOAS', 'BAHIA', 'CEARA', 'MARANHAO', 'PARAIBA', 'PERNAMBUCO', 'PIAUI',
                              'RIO GRANDE DO NORTE', 'SERGIPE')},
           **{u: CO for u in ('DISTRITO FEDERAL', 'GOIAS', 'MATO GROSSO', 'MATO GROSSO DO SUL')},
           **{u: SE for u in ('ESPIRITO SANTO', 'MINAS GERAIS', 'RIO DE JANEIRO', 'SAO PAULO')},
           **{u: SU for u in ('PARANA', 'RIO GRANDE DO SUL', 'SANTA CATARINA')}}

SEMENTE_BOOTSTRAP = 20261217            # SE-1 (D39 l.380)
SEMENTE_REDE_GUARDADA = 20261219        # RG-4, SE-1 (D39 l.654)

_REGRAS = {
    'raio_da_terra_km': 6371.0,
    'horas_mínimas_do_dia': 22,
    'semente': SEMENTE_BOOTSTRAP,
    'uf': {'siglas': _SIGLAS, 'UF_REG': _UF_REG},
    'regiões': REGIOES,
    'climas': CLIMAS,

    # ---------------------------------------------------------------- §1 janela e deslocamento
    'janela_do_dia': {P: (-14, 10), TX: (0, 24), TN: (0, 24), UR: (0, 24), VT: (0, 24), RS: (0, 24)},
    'agregação_do_dia': {P: 'soma', RS: 'soma', TX: 'máxima', TN: 'mínima', UR: 'média', VT: 'média'},
    # 'deslocamento': regras_deslocamento_registradas(), acrescentado em regras()

    # ---------------------------------------------------------------- admissão
    'distância_máxima_fora_do_brasil_km': 50.0,
    'diferença_máxima_de_altitude_m': 100.0,
    'ilhas_fora_da_grade': ['A302', '332000', 'A422', '1738001', 'BR000082400'],                    # a última: NO-1
    'altitude_zero_sem_altitude_se_srtm_acima_de_m': 100.0,
    'altitude_baixa_menor_que_m': 3.0,
    'altitude_baixa_sem_altitude_se_srtm_acima_de_m': 100.0,
    'tamanho_mínimo': {'dias_mínimos_no_ano': {365: 292, 366: 293}, 'anos_civis_mínimos': 1,
                       'ações_que_tiram_o_dia': ['reprovado', 'sem dado']},
    'estações_de_teste': {
        'códigos': [(ANA_T, '01547112')],
        'operadoras': {ANA_T: ['00999 - Entidade_Teste - Entidade Utilizada para Realizacao',
                               '05001 - EMP.TESTES - Empresa de Teste da Resolução 03/2010']},
    },

    # ---------------------------------------------------------------- duplicatas
    'duplicatas': {
        'distância_máxima_km': 1.0, 'dias_em_comum_mínimo': 365, 'fração_de_idênticos_mínima': 0.99,
        'r_mínimo_só_precipitação': 0.99,
        'tolerância_de_idêntico': {P: 0.05, TX: 0.05, TN: 0.05, UR: 0.5, VT: 0.05},
        'folga_de_arredondamento': 1e-6,
        'texto_da_operadora_INMET': 'INMET',
        'pares_da_escolha_3': [((INMET_C, '82184'), (ANA_C, '152003')),
                               ((INMET_C, '83225'), (ANA_C, '1238029')),
                               ((INMET_C, '83867'), (ANA_C, '2649021'))],
        'redes_do_INMET': [INMET_C, INMET_A],
        'redes_da_ANA': [ANA_C, ANA_T],
        'redes_do_GHCN': [GHCN_D, GHCNH],
        'redes_de_cópia_na_precipitação': [GHCN_D],
        'faixas_informativas_km': [5.0, 10.0],
        'fator_para_MJ_m2_d': {'kJ m-2': 0.001, 'MJ m-2': 1.0},
    },

    # ---------------------------------------------------------------- controle de qualidade
    'faixa': {
        P: {'reprova_abaixo_de': 0.0, 'reprova_acima_de': 1828.8, 'verificação_acima_de': 300.0},
        TX: {'reprova_abaixo_de': -20.0, 'reprova_acima_de': 50.0, 'verificação_acima_de': 45.0},
        TN: {'reprova_abaixo_de': -20.0, 'reprova_acima_de': 40.0, 'verificação_abaixo_de': -10.0},
        UR: {'reprova_abaixo_de': 0.0, 'reprova_acima_de': 100.0, 'verificação_abaixo_de': 5.0},
        VT: {'reprova_abaixo_de': 0.0, 'reprova_acima_de': 40.0, 'verificação_acima_de': 15.0},
        RS: {'reprova_abaixo_de': 0.0, 'reprova_acima_de_fração_de_Ra': 1.0,
             'verificação_acima_de_fração_de_Rso': 1.1, 'verificação_abaixo_de_fração_de_Ra': 0.03},
    },
    'Rso_coeficiente': 0.75,
    'Rso_por_metro_de_altitude': 0.00002,
    'Ra_constante_solar_MJ_m2_min': 0.0820,
    'consistência': {
        'mínima_acima_da_máxima_no_mesmo_dia_tolerância_C': 0.0,
        'máxima_abaixo_da_mínima_do_dia_vizinho_tolerância_C': 1.0,
        'máxima_e_mínima_iguais_a_C': 0.0,
        'dias_iguais_no_mês_que_reprovam_o_mês': 10,
        'amplitude_defasada_C': 40.0,
    },
    'linha_reta_valores_iguais_seguidos': 20,
    'status_ana_aceitos_no_principal': [0, 1],                                  # SB-1; comparação: [1]; sensibilidade: [0, 1, 2]
    'status_ana_sem_status': 0,
    'acumulado': {'dias_ausentes_logo_antes_mínimo': 2, 'percentil': 99.0,
                  'dia_com_precipitação_acima_de_mm': 0.5, 'dias_com_precipitação_mínimo': 100},
    'zeros_falsos': {'média_do_mês_da_estação_mínima_mm': 100.0, 'vizinhas_mínimo': 3, 'raio_km': 150.0,
                     'soma_mínima_de_cada_vizinha_mm': 50.0, 'anos_válidos_mínimo': 5},
    'unidades_trocadas': {'razões_centrais': [10.0, 0.1, 1 / 25.4], 'fator_de_tolerância': 1.5,
                          'meses_seguidos': 12},
    'vizinhas': {'raio_km': 150.0, 'máximo': 5, 'mínimo': 3, 'distância_mínima_km': 1.0},
    'precipitação_diária_contra_vizinhas': {
        'raio_km': 75.0, 'mínimo_por_dia': 3, 'máximo': 7, 'coeficiente_do_ln_mm': -45.72,
        'constante_mm': 269.24, 'delta_rank_mínimo': 1.0, 'janela_do_rank_dias': 29, 'valores_mínimos_para_rank': 20},
    'ar_diário': {'desvios_robustos': 5.0, 'fator_do_MAD': 1.4826, 'valores_mínimos_no_mês_do_calendário': 20},
    'mensal_limite_do_ln': 0.6931471805599453,                          # ln 2
    'mensal_seco': {'mediana_das_vizinhas_mm': 30.0, 'excesso_mínimo_mm': 100.0},                          # B1
    'mês_válido_dias_mínimos_variáveis_do_ar': 25,
    'homogeneidade': {
        'alfa': 0.01, 'concordância_pettitt_snht_meses': 12, 'meses_válidos_mínimos_de_cada_lado': 72,
        'níveis_da_segmentação': 3, 'r1_mínimo': 0.0, 'r1_máximo': 0.95, 'n_efetivo_mínimo': 3,
        'expoente_do_pettitt': 2.0, 'simulações_do_snht': 1000, 'confirmação_meses': 12, 'vizinhas_máximo': 5,
        'voltas_finais': 4,                                             # C1
    },

    # ---------------------------------------------------------------- limites do §3
    'rede_guardada': {
        'distância_máxima_do_sítio_km': 1.0, 'fração': 0.1, 'meia_unidade_do_arredondamento': 0.5,
        'mínimo_de_guardados_se_n_ao_menos_2': 1, 'n_mínimo_para_guardar': 2,
        'redes_fora_do_sorteio': ['SONDA', 'LABREN', 'BSRN'], 'semente': SEMENTE_REDE_GUARDADA,
        'separador_da_chave': '+',
        'tamanho_mínimo_do_ar': {'anos_civis': 1, 'dias_em_ano_de_365': 292, 'dias_em_ano_de_366': 293,
                                 'fração_de_dias': 0.8},
        'tipos': ['só precipitação', 'com alguma variável do ar'],
        'variáveis_do_ar': [TX, TN, UR, VT, RS],
    },
    'dobras': {'número_de_grupos': 10, 'peso_da_longitude': 3, 'casas_decimais_da_coordenada': 6,
               'distância_máxima_do_sítio_km': 1.0, 'redes_fora_da_grade': ['SONDA', 'LABREN', 'BSRN']},
    'angstrom': {'a_genérico': 0.25, 'b_genérico': 0.50, 'distância_máxima_do_par_km': 1.0,
                 'dias_em_comum_mínimos': 365, 'pares_mínimos_por_célula': 3, 'meses': 12},
    'vento': {
        'eq47_numerador': 4.87, 'eq47_coeficiente_da_altura': 67.8, 'eq47_subtraendo': 5.42, 'altura_alvo_m': 2.0,
        'distância_máxima_do_par_km': 1.0, 'nível_do_ic': 0.95, 'bloco_do_bootstrap': 'ano civil', 'sorteios': 2000,
        'semente': SEMENTE_BOOTSTRAP, 'altura_da_ficha_da_rede_m': {INMET_C: 10.0, INMET_A: 10.0},
    },
    'interpolação': {
        'vizinhas': 5, 'potência_do_idw': 2,
        'decaimento_km': {P: 200.0, TX: 800.0, TN: 800.0, UR: 800.0, VT: 800.0, RS: 800.0, ETO: 800.0},
        'expoente_m': {P: 1, TX: 6, TN: 4, UR: 4, VT: 1, RS: 6, ETO: 6},
        'gradiente_C_por_m': 0.0060, 'casas_decimais_da_coordenada': 6,
        'método_da_referência': {P: 'ADW', RS: 'ADW', UR: 'ADW', VT: 'ADW', TX: 'IDW com altitude',
                                 TN: 'IDW com altitude'},
    },
    'krigagem': {'modelos': ['exponencial', 'esférico'], 'vizinhas': [8, 16],
                 'covariáveis': [('altitude',), ('altitude', 'ERA5-Land')], 'classes': 20,
                 'alcance_máximo_em_decaimentos': 2},
    'decisão': {
        'métrica': 'RMSE', 'nível_do_ic': 0.95, 'alfa_do_holm': 0.05, 'família_do_holm': 'por variável',
        'bloco_graus': 2.0, 'sorteios': 2000, 'soma_no_numerador_e_no_denominador_do_p': 1,
        'blocos_de_leitura_graus': [1.0, 4.0], 'semente': SEMENTE_BOOTSTRAP,
    },

    # ---------------------------------------------------------------- saídas do §2b (saidas_d39)
    'saídas': {'ano_inicial': 1961, 'ano_final': 2025, 'autor_pluviômetros': 15116, 'autor_estações_meteorológicas': 1252},
    # ---------------------------------------------------------------- camadas B e C
    'sorteios': 10000,
    'bloco_graus': 2.0,
    'nível_do_ic': 0.95,
    'soma_no_numerador_e_no_denominador_do_p': 1,
    'casas_decimais_da_coordenada': 6,
    'tamanho_da_família': {P: 128, TX: 32, TN: 32},

    # ---------------------------------------------------------------- normais, pixel e satélite
    'normais': {'ano_inicial': 1991, 'ano_final': 2020, 'anos_válidos_mínimos': 24, 'dia_chuvoso_acima_de_mm': 0.5,
                'dias_chuvosos_mínimos': 20},
    'pixel': {'origem_oeste': -74.0, 'origem_norte': 5.300001621246338, 'passo': 0.09999847412109375,
              'colunas': 452, 'linhas': 391, 'casas_decimais_da_coordenada': 6},
    'satélite': {'início': date(1981, 1, 1), 'distância_máxima_km': 1.0,
                 # nota de 23/12/2026 (nº 352), item 3: célula de arredondamento das listas do CHIRPS
                 'casas_do_arredondamento_da_lista': 4, 'casas_sem_minuto': 1, 'folga_do_minuto_grau': 0.0001},
}

PENDENTES = {
    'satélite.fim': 'PS-1 (D39 l.614): a última imagem do UCSB-CHG/CHIRPS/DAILY lida antes do primeiro disparo; '
                    'ainda não foi lida, e a data vai para a ficha da fonte. Sem a chave a rodada NÃO para: o encadeamento '
                    'ainda não chama marcados_chirps.',
    'concorrentes': 'as listas de candidatos têm fonte (LC-1, D39 l.603; DT-1, l.624), mas faltam o código da '
                    'krigagem, da anomalia e da ocorrência e as escolhas de gradiente e ocorrência; lista parcial '
                    'mudaria a família de Holm.',
    'decisão.satélite': 'MS-1: o nome do método do satélite é o do concorrente dele, que ainda não tem código. Sem a '
                        'chave o código NÃO para: entra no mesmo commit que puser o satélite em concorrentes. Precisa também que o '
                        'encadeamento passe os marcados da VZ-1; com a chave e sem eles, ValueError (limites_d39.py l.473-474).',
}

OPCIONAIS = {
    '§L.passo_da_ficha': 'sem ficha de fonte escrita com o passo; o código usa o menor intervalo entre valores '
                         'distintos (TR-1, D39 l.422-423).',
}

_P = 'pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md'
_D37 = 'pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md'
_F = 'pesquisa/resultados_d39/FONTES.md'
_C = 'pesquisa/resultados_d39/CAMADAS_D39_recomendada_2026-12-21.csv'

FONTES = [
    ('raio_da_terra_km', _P, 408, '6.371,0 km'),
    ('horas_mínimas_do_dia', _P, 397, '≥ 22 horas'),
    ('semente', _P, 380, '20261217'),
    ('semente', _P, 526, 'semente 20261217'),
    ('uf.siglas', _P, 641, 'API de localidades do IBGE'),
    ('uf.UF_REG', _P, 641, 'UF_REG'),
    ('uf.UF_REG', 'pesquisa/sab_v2/d35_emenda6_local.py', 32, 'UF_REG = {'),
    ('regiões', 'pesquisa/sab_v2/d38_fase2_comum.py', 32, "'Centro-Oeste'"),
    ('climas', 'pesquisa/sab_v2/d38_fase2_comum.py', 33, "'subúmido seco'"),
    ('janela_do_dia', _P, 386, '10 UTC de D−1 a 10 UTC de D'),
    ('janela_do_dia', _P, 387, 'de 0 a 24 UTC'),
    ('janela_do_dia', _P, 586, 'soma de 0–24 UTC'),
    ('agregação_do_dia', _P, 398, 'soma (precipitação, radiação solar)'),

    ('deslocamento.alternativas', _P, 392, '−1 e +1 dia'),
    ('deslocamento.dias_em_comum_mínimos', _P, 393, '≥ 365 dias'),
    ('deslocamento.anos_civis_mínimos', _P, 394, '≥ 2 anos civis'),
    ('deslocamento.sorteios', _P, 394, '2.000 sorteios'),
    ('deslocamento.nível_do_ic', _P, 394, 'IC 95%'),
    ('deslocamento.semente', _P, 394, '20261217'),
    ('deslocamento.vizinhas_mínimas', _P, 395, 'com ≥ 2'),
    ('deslocamento.raio_km', _P, 771, 'até 75 km'),
    ('deslocamento.distância_mínima_km', _P, 771, 'sem as a até 1 km'),
    ('deslocamento.máximo_de_vizinhas', _P, 771, 'até 7'),
    ('deslocamento.tabela', _P, 718, 'ANA convencional'),
    ('deslocamento.tabela', _P, 721, 'ANA telemétrica'),

    ('distância_máxima_fora_do_brasil_km', _P, 408, 'mais de 50 km'),
    ('diferença_máxima_de_altitude_m', _P, 529, 'mais de 100 m'),
    ('ilhas_fora_da_grade', _P, 533, 'A302, 332000, A422 e 1738001'),
    ('ilhas_fora_da_grade', _P, 1534, 'A302, 332000, A422, 1738001 e BR000082400'),
    ('altitude_zero_sem_altitude_se_srtm_acima_de_m', _P, 970, '100 m para o 0'),
    ('altitude_baixa_menor_que_m', _P, 985, 'menor que 3 m'),
    ('altitude_baixa_sem_altitude_se_srtm_acima_de_m', _P, 985, 'SRTM acima de 100 m'),
    ('tamanho_mínimo', _P, 534, '≥ 1 ano civil com ≥ 80% dos dias, sem os dias reprovados'),
    ('tamanho_mínimo.dias_mínimos_no_ano', _P, 420, '≥ 292 em 365 e ≥ 293 em 366'),
    ('tamanho_mínimo.ações_que_tiram_o_dia', _P, 535, 'sem os status retirados'),
    ('estações_de_teste.operadoras', _C, None, 'Entidade_Teste'),
    ('estações_de_teste.operadoras', _C, None, 'EMP.TESTES'),
    ('estações_de_teste.códigos', _F, 88, '01547112'),

    ('duplicatas.distância_máxima_km', _P, 406, 'a ≤ 1 km'),
    ('duplicatas.dias_em_comum_mínimo', _P, 404, '≥ 365'),
    ('duplicatas.fração_de_idênticos_mínima', _P, 405, '≥ 99%'),
    ('duplicatas.r_mínimo_só_precipitação', _P, 406, 'r ≥ 0,99'),
    ('duplicatas.tolerância_de_idêntico', _P, 405, '0,05 mm'),
    ('duplicatas.tolerância_de_idêntico', _P, 904, '0,5 ponto percentual'),
    ('duplicatas.folga_de_arredondamento', _P, 437, '10⁻⁶'),
    ('duplicatas.texto_da_operadora_INMET', _P, 432, '"INMET"'),
    ('duplicatas.pares_da_escolha_3', _P, 440, '82184 × 152003'),
    ('duplicatas.redes_do_INMET', _P, 441, 'INMET ×'),
    ('duplicatas.redes_da_ANA', _P, 439, 'convencional × telemétrica'),
    ('duplicatas.redes_do_GHCN', _P, 442, 'GHCNh'),
    ('duplicatas.redes_de_cópia_na_precipitação', _P, 733, 'sai a do GHCN-Daily'),
    ('duplicatas.faixas_informativas_km', _P, 414, 'faixas de 5 e 10 km'),
    ('duplicatas.fator_para_MJ_m2_d', _P, 422, 'MJ m⁻² d⁻¹'),

    ('faixa', _P, 453, '< 0 mm ou > 1.828,8 mm'),
    ('faixa', _P, 454, '< −20 °C ou > 50 °C'),
    ('faixa', _P, 455, '< 0 ou > 40 m'),
    ('faixa', _P, 456, 'precipitação > 300 mm'),
    ('faixa', _P, 457, '1,1 × Rso ou < 0,03 × Ra'),
    ('Rso_coeficiente', _P, 458, '0,75'),
    ('Rso_por_metro_de_altitude', _P, 458, '2×10⁻⁵'),
    ('Ra_constante_solar_MJ_m2_min', 'pesquisa/sab_v2/d37_t5.py', 359, '0.0820'),
    ('consistência.máxima_e_mínima_iguais_a_C', _P, 465, 'iguais a 0 °C'),
    ('consistência.dias_iguais_no_mês_que_reprovam_o_mês', _P, 465, '10 ou mais dias'),
    ('consistência.mínima_acima_da_máxima_no_mesmo_dia_tolerância_C', _P, 468, 'sem tolerância'),
    ('consistência.máxima_abaixo_da_mínima_do_dia_vizinho_tolerância_C', _P, 469, 'mais de 1 °C'),
    ('consistência.amplitude_defasada_C', _P, 472, '+ 40 °C'),
    ('linha_reta_valores_iguais_seguidos', _P, 477, 'Tabela 1]: 20'),
    ('status_ana_aceitos_no_principal', _P, 1504, 'entra junto com o status 1'),
    ('status_ana_sem_status', _P, 1504, 'guardado como 0 na série'),
    ('acumulado.dias_ausentes_logo_antes_mínimo', _P, 484, '≥ 2 dias ausentes'),
    ('acumulado.percentil', _P, 485, 'percentil 99'),
    ('acumulado.dia_com_precipitação_acima_de_mm', _P, 485, '> 0,5 mm'),
    ('acumulado.dias_com_precipitação_mínimo', _P, 486, '< 100 dias'),
    ('zeros_falsos.média_do_mês_da_estação_mínima_mm', _P, 487, '≥ 100 mm'),
    ('zeros_falsos.anos_válidos_mínimo', _P, 488, '≥ 5 anos'),
    ('zeros_falsos.vizinhas_mínimo', _P, 488, '≥ 3 vizinhas'),
    ('zeros_falsos.raio_km', _P, 488, '150 km'),
    ('zeros_falsos.soma_mínima_de_cada_vizinha_mm', _P, 488, '≥ 50 mm'),
    ('unidades_trocadas', _P, 491, 'fator 1,5 de 10, de 1/10 ou de 1/25,4'),
    ('unidades_trocadas.meses_seguidos', _P, 491, '≥ 12 meses'),
    ('vizinhas', _P, 495, '5 a'),
    ('vizinhas.raio_km', _P, 496, '150 km'),
    ('vizinhas.mínimo', _P, 496, 'com menos de 3'),
    ('vizinhas.distância_mínima_km', _P, 497, '≤ 1 km'),
    ('precipitação_diária_contra_vizinhas', _P, 502, '≤ 75 km'),
    ('precipitação_diária_contra_vizinhas.máximo', _P, 502, 'até 7 por dia, ≥ 3'),
    ('precipitação_diária_contra_vizinhas.delta_rank_mínimo', _P, 504, 'abaixo de 1'),
    ('precipitação_diária_contra_vizinhas.janela_do_rank_dias', _P, 505, '29 dias'),
    ('precipitação_diária_contra_vizinhas.valores_mínimos_para_rank', _P, 505, '≥ 20 valores'),
    ('precipitação_diária_contra_vizinhas.coeficiente_do_ln_mm', _P, 506, '−45,72'),
    ('precipitação_diária_contra_vizinhas.constante_mm', _P, 506, '269,24'),
    ('ar_diário', _P, 510, '5 × 1,4826 × MAD'),
    ('ar_diário.valores_mínimos_no_mês_do_calendário', _P, 510, '≥ 20 valores'),
    ('mensal_limite_do_ln', _P, 512, 'ln 2'),
    ('mensal_seco.mediana_das_vizinhas_mm', _P, 1631, 'mediana das vizinhas de 30 mm'),            # nota de 24/12/2026
    ('mensal_seco.excesso_mínimo_mm', _P, 1631, 'excesso de 100 mm'),
    ('mês_válido_dias_mínimos_variáveis_do_ar', _P, 612, '≥ 25 dias'),
    ('homogeneidade.alfa', _P, 515, 'α = 0,01'),
    ('homogeneidade.concordância_pettitt_snht_meses', _P, 516, '± 12 meses'),
    ('homogeneidade.níveis_da_segmentação', _P, 522, 'até 3 níveis'),
    ('homogeneidade.meses_válidos_mínimos_de_cada_lado', _P, 523, '≥ 72 meses'),
    ('homogeneidade.confirmação_meses', _P, 524, '± 12 meses'),
    ('homogeneidade.vizinhas_máximo', _P, 525, 'até 5'),
    ('homogeneidade.simulações_do_snht', _P, 526, '1.000 séries'),
    ('homogeneidade.r1_mínimo', _P, 527, '0 a 0,95'),
    ('homogeneidade.r1_máximo', _P, 527, '0 a 0,95'),
    ('homogeneidade.n_efetivo_mínimo', _P, 527, 'mínimo 3'),
    ('homogeneidade.expoente_do_pettitt', _P, 1616, '^2, no lugar de 1,5'),                    # nota de 24/12/2026 (era a l.527)
    ('homogeneidade.voltas_finais', _P, 1645, 'as 4 últimas voltas'),                                  # nota de 24/12/2026

    ('rede_guardada.fração', _P, 630, '10%'),
    ('rede_guardada.distância_máxima_do_sítio_km', _P, 632, '≤ 1 km'),
    ('rede_guardada.tipos', _P, 633, 'só precipitação'),
    ('rede_guardada.variáveis_do_ar', _P, 642, 'Q7'),
    ('rede_guardada.meia_unidade_do_arredondamento', _P, 635, '0,5'),
    ('rede_guardada.mínimo_de_guardados_se_n_ao_menos_2', _P, 635, 'max(1'),
    ('rede_guardada.n_mínimo_para_guardar', _P, 635, 'g = 0 se n = 1'),
    ('rede_guardada.separador_da_chave', _P, 636, '"+"'),
    ('rede_guardada.tamanho_mínimo_do_ar', _P, 420, '≥ 292 em 365 e ≥ 293 em 366'),
    ('rede_guardada.redes_fora_do_sorteio', _P, 647, 'SONDA, LABREN e BSRN'),
    ('rede_guardada.semente', _P, 654, '20261219'),

    ('dobras.número_de_grupos', _P, 608, '10 dobras'),
    ('dobras.peso_da_longitude', _P, 608, '3 ×'),
    ('dobras.casas_decimais_da_coordenada', _P, 546, '6 casas'),
    ('dobras.distância_máxima_do_sítio_km', _P, 632, '≤ 1 km'),
    ('dobras.redes_fora_da_grade', _P, 647, 'fora da grade'),
    ('angstrom.a_genérico', _P, 107, '0,25/0,50'),
    ('angstrom.b_genérico', _P, 107, '0,25/0,50'),
    ('angstrom.distância_máxima_do_par_km', _P, 585, '≤ 1 km'),
    ('angstrom.dias_em_comum_mínimos', _P, 585, '≥ 365 dias'),
    ('angstrom.pares_mínimos_por_célula', _P, 587, 'menos de 3 pares'),
    ('angstrom.meses', _P, 584, '12 meses'),
    ('vento.eq47_numerador', _P, 593, 'eq. 47'),
    ('vento.eq47_numerador', 'pesquisa/sab_v2/leitura_d39.py', 380, '4.87'),
    ('vento.eq47_coeficiente_da_altura', _P, 593, 'eq. 47'),
    ('vento.eq47_coeficiente_da_altura', 'pesquisa/sab_v2/leitura_d39.py', 380, '67.8'),
    ('vento.eq47_subtraendo', _P, 593, 'eq. 47'),
    ('vento.eq47_subtraendo', 'pesquisa/sab_v2/leitura_d39.py', 380, '5.42'),
    ('vento.altura_alvo_m', _P, 593, '2 m'),
    ('vento.distância_máxima_do_par_km', _P, 593, '≤ 1 km'),
    ('vento.nível_do_ic', _P, 593, 'IC 95%'),
    ('vento.bloco_do_bootstrap', _P, 593, 'blocos de 1 ano civil'),
    ('vento.sorteios', _P, 595, '2.000 sorteios'),
    ('vento.semente', _P, 595, '20261217'),
    ('vento.altura_da_ficha_da_rede_m', _P, 594, 'INMET a 10 m'),

    ('interpolação.vizinhas', _P, 111, '5 vizinhas'),
    ('interpolação.potência_do_idw', _P, 111, 'potência 2'),
    ('interpolação.decaimento_km', _P, 622, '200 km exatos'),
    ('interpolação.decaimento_km', _P, 622, '800 km exatos'),
    ('interpolação.decaimento_km', _P, 624, '800 km'),
    ('interpolação.expoente_m', _P, 627, 'm = 1'),
    ('interpolação.gradiente_C_por_m', _P, 600, '0,0060'),
    ('interpolação.casas_decimais_da_coordenada', _P, 546, '6 casas'),
    ('interpolação.método_da_referência', _P, 598, 'o método que o autor usou'),
    ('interpolação.método_da_referência', _P, 623, 'IDW com altitude'),
    ('decisão.métrica', _P, 598, 'RMSE'),
    ('decisão.nível_do_ic', _P, 598, 'IC 95%'),
    ('decisão.alfa_do_holm', _P, 598, 'p de Holm < 0,05'),
    ('decisão.família_do_holm', _P, 602, 'uma família de Holm por variável'),
    ('decisão.bloco_graus', _P, 611, '2° × 2°'),
    ('decisão.sorteios', _P, 611, '2.000 sorteios'),
    ('decisão.soma_no_numerador_e_no_denominador_do_p', _D37, 207, '+1 no'),
    ('decisão.blocos_de_leitura_graus', _P, 611, 'blocos de 1° e 4°'),
    ('decisão.semente', _P, 380, '20261217'),

    ('sorteios', _P, 809, '10.000 sorteios'),
    ('bloco_graus', _D37, 201, 'blocos de 2° × 2°'),
    ('nível_do_ic', _D37, 201, 'IC 95%'),
    ('soma_no_numerador_e_no_denominador_do_p', _D37, 207, '+1 no'),
    ('casas_decimais_da_coordenada', _P, 546, '6 casas'),
    ('tamanho_da_família', _P, 820, '128 e 32'),

    ('krigagem.modelos', _P, 603, 'exponencial; esférico'),
    ('krigagem.vizinhas', _P, 603, '{8; 16}'),
    ('krigagem.covariáveis', _P, 603, 'ERA5-Land do mesmo dia'),
    ('krigagem.classes', _P, 604, '20 classes'),
    ('krigagem.alcance_máximo_em_decaimentos', _P, 604, 'dobro do decaimento'),
    ('saídas.ano_inicial', _P, 807, '1961–2025'),
    ('saídas.ano_final', _P, 807, '1961–2025'),
    ('saídas.autor_pluviômetros', _P, 93, '15.116'),
    ('saídas.autor_estações_meteorológicas', _P, 94, '1.252'),
    ('normais.ano_inicial', _P, 612, '1991–2020'),
    ('normais.ano_final', _P, 612, '1991–2020'),
    ('normais.anos_válidos_mínimos', _P, 612, '24 dos 30'),
    ('normais.dia_chuvoso_acima_de_mm', _P, 119, '> 0,5 mm'),
    ('normais.dias_chuvosos_mínimos', _P, 613, '≥ 20 dias chuvosos'),
    ('pixel', _P, 545, '5,300001621246338'),
    ('pixel.colunas', _P, 327, '452'),
    ('pixel.linhas', _P, 327, '391'),
    ('pixel.casas_decimais_da_coordenada', _P, 546, '6 casas'),
    ('satélite.início', _P, 614, '01/01/1981'),
    ('satélite.distância_máxima_km', _P, 615, '≤ 1 km'),
    ('satélite.casas_do_arredondamento_da_lista', _P, None, 'antes arredondadas a 4 casas'),
    ('satélite.casas_sem_minuto', _P, None, '(a) d ≤ 1: h = 0,5'),
    ('satélite.folga_do_minuto_grau', _P, None, 'a até 0,0001° de um múltiplo de 1/60'),
]


def _csv_linhas(arquivo, trecho):
    """Linha (1, 2, …) da primeira linha do arquivo que traz o trecho (só para a tabela das camadas)."""
    raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    with open(os.path.join(raiz, arquivo), encoding='utf-8') as f:
        for n, linha in enumerate(f, 1):
            if trecho in linha:
                return n
    raise ValueError(f'{trecho!r} não está em {arquivo}')


FONTES = [(c, a, _csv_linhas(a, t) if n is None else n, t) for c, a, n, t in FONTES]


def regras():
    """Cópia nova do `regras` da rodada da fase 1 (IT-1)."""
    r = copy.deepcopy(_REGRAS)
    r['deslocamento'] = regras_deslocamento_registradas()
    return r


def regras_leitura(raiz_dados):
    """Cópia nova do `regras_leitura`: as escolhas registradas, a altura do anemômetro do INMET (VC-4) e os dois
    cadastros fora da lista (inventário da ANA, do repositório; ghcnd-stations.txt, da pasta de dados). Entre as escolhas
    registradas vão as coordenadas corrigidas (LAT-4 e LON-1) e a AI-1 (postos da ANA operados pelo INMET), notas datadas
    no fim do PROTOCOLO_D39."""
    repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    rl = regras_leitura_registradas()
    rl['altura_do_anemômetro_da_ficha_m'] = {INMET_C: 10.0, INMET_A: 10.0}
    rl['cadastros_fora_da_lista'] = {
        ANA_C: {'caminho': os.path.join(repo, 'pesquisa/dados/d17/inventario.csv'),        # FONTES.md l.203
                'sha256': '8dd8750244238e16fa71d6cdbfb87743ebb83a265edc2c311660ca3a0c72f680'},
        GHCN_D: {'caminho': os.path.join(raiz_dados, 'ghcnd/ghcnd-stations.txt'),          # FONTES.md l.212
                 'sha256': 'c0269123866a93632092b211a78aa8263a48ebcf8636e361b80351d1b6822056'},
    }
    return rl
