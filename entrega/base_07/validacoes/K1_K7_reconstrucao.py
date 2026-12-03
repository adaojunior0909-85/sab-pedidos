# >>> K1-K7 RECONSTRUÍDAS (03/12/2026). Somente leitura. NÃO é o código original de 20/10/2026. <<<
# =========================================================================================
# K1 A K7: RECONSTRUÇÃO DAS AUDITORIAS K DE 20/10/2026 PARA REPLICAÇÃO
#
# ⚠️ ESTE ARQUIVO É UMA RECONSTRUÇÃO, ESCRITA EM 03/12/2026. NÃO É O CÓDIGO ORIGINAL.
#   O código original (auditoria_K_decisoes.py, 20/10/2026 14:57, e auditoria_K1d_corrigida.py, 15:05) se
#   perdeu: não está no repositório, no Drive, no Gmail, na lixeira nem no disco do responsável
#   (registro/INVENTARIO_FORA_DO_REPOSITORIO.md). O que sobrou é a DESCRIÇÃO e os NÚMEROS de cada K, em texto:
#     [R-A3]  entrega/base_07/00_ROTEIRO_FINAL.md, Parte A, A.3 (tabela "O que as auditorias K e K1d mediram")
#     [R-N2]  idem, A.2 nota 2 (K6)            [R-N5]  idem, A.2 nota 5 (K1a, K1c, K1d)
#     [R-N6]  idem, A.2 nota 6 (K7)            [R-N10] idem, A.2 nota 10 (K3b)
#     [CH41]  entrega/base_07/CHANGELOG_V41.md (K1a: 17 de 65 datas, IC 16% a 39%; K1d: 48 pixels C)
#     [01a]   entrega/base_07/01a_mascara_qualidade_SIMULACAO.py (K1d: centro no Brasil, em 2001-07-01)
#     [SPEC]  entrega/base_07/SPEC_V4.md (K1d: ~1.060 C com o centro fora do Brasil)
#   As peças de método que existem em código vêm de arquivos que estão no repositório:
#     composição do GFS e do BR-DWGD ......... validacoes/K9A_validacao_ampliada.py (K9A, 20/10/2026 18h46)
#     300 pontos fixos (semente 23) .......... validacoes/K8_validacao_quantis.py (K8, 20/10/2026 15h50)
#     classes A/B/C/D (receita da J1) ........ 01a_mascara_qualidade_SIMULACAO.py, classes_pixel(completo=False)
#     matriz GFS V1 e correção da V1.3 ....... originais_somente_registro/O3_... e O1_motor_mestre_V1_3_...
#     fator de chuva da V1.5 ................. 05a_motor_sab_v1_5_SIMULACAO.py (K_CHUVA_MM = 0,1, teto 5)
#     normais 1991-2020 ...................... Baselines/Normais_Operacional_1991_2020 (07a, O5)
#   Onde a descrição não diz um detalhe (datas, amostra, prazo, defasagem do HAC), a escolha feita aqui está
#   marcada no código com  [SUPOSIÇÃO]  e listada em validacoes/K1_K7_REPLICACAO.md. Uma K cujo número não
#   bater pode ter sido medida com outra escolha: isso NÃO quer dizer que a K original errou.
#
# FIDELIDADE ESPERADA (avaliação de 03/12/2026, antes de rodar)
#   ALTA  (grade inteira, sem sorteio; devem bater):          K1d, K6, K1a
#   MÉDIA (método claro, amostra desconhecida; a conclusão
#          deve se repetir, o número exato pode não bater):    K2, K3a, K3b, K5, K7
#   DEPENDE DO ACERVO (K4: lê a hora de ingestão de cada imagem do GFS no Earth Engine, `system:version`;
#          bate se as imagens de 08 a 19/10/2026 não tiverem sido reingeridas)
#   BAIXA (as datas não estão descritas em lugar nenhum):     K1c
#
# AS PARTES (mude só PARTES; cada uma grava os CSV dela e entra na tabela esperado x obtido)
#   K1d  pixels A/B/C com o centro no Brasil (2001-07-01) + efeito de tirar B e C nas normais 1991-2020 por
#        estado e mês, média ponderada pela área; calcula também a conta ERRADA da K1d original (soma
#        ponderada / contagem simples) para mostrar de onde vinham os 239% ..................... grade
#   K1a  estabilidade das classes em 65 datas de julho (1961-2025) e pixels B iguais ao BR-DWGD ..... grade
#   K1c  pixels B (diferença de precipitação SAB - BR-DWGD, p5 e p95) e pixels C (ETo máxima) ....... grade
#   K6   escoamento anual > precipitação anual, % de pixels por ano, SAB (gravado) x ERA5-Land ...... grade
#   K4   completude e atraso das rodadas 00Z do GFS em 12 dias .................................. catálogo
#   K2   erro do GFS por versão (v14, v15, v16), prazo 1, controlando o mês, erro-padrão HAC ....... pontos
#   K5   regras de correção da precipitação na seca (bruto, V1.0, V1.5) ......................... pontos
#   K3a  erro por prazo dentro de cada faixa (Friedman), L1 x L2 (Wilcoxon), média da faixa x 1 dia . pontos
#   K3b  precipitação do GFS 00-24 UTC x 12-12 UTC contra o BR-DWGD .............................. pontos
#   K7   temperatura máxima do GFS corrigida pela matriz V1 x BR-DWGD, set-nov/2025, prazos 8 e 13 . grade
#
# COMO RODAR
#   No Colab: cole o arquivo inteiro numa célula e rode (Ctrl+Enter). Deixe a aba aberta.
#   Na fila do GitHub: K1K7_PARTES=K6 python entrega/base_07/validacoes/K1_K7_reconstrucao.py
#   Tempo estimado (não medido): grade 20-60 min cada; K2+K5 ~1 h; K3a ~30 min; K3b ~30 min; K7 ~30 min.
#   No fim: K1_K7_esperado_x_obtido.csv (uma linha por número do roteiro) e um zip com tudo.
#   RODE SOZINHA: nada de outro script do projeto no Earth Engine ao mesmo tempo.
#
# NADA É GRAVADO NO EARTH ENGINE (trava de somente leitura, igual à da K26).
# VERSÕES
#   r1 03/12/2026 primeira reconstrução (ainda não rodada no Earth Engine)
# =========================================================================================
import hashlib
import json
import math
import os
import pickle
import shutil
import sys
import time
import traceback
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

VERSAO = 'K1-K7 reconstrução r1 (03/12/2026)'
PARTES = ['K1d', 'K1a', 'K1c', 'K6', 'K4', 'K2', 'K5', 'K3a', 'K3b', 'K7']
if os.environ.get('K1K7_PARTES'):
    PARTES = [p.strip() for p in os.environ['K1K7_PARTES'].split(',') if p.strip()]

# ---------------------------------------------------------------- assets e grade (os mesmos do pacote)
PROJETO = 'clima-492922'
RAIZ = f'projects/{PROJETO}/assets'
ASSET_SAB = f'{RAIZ}/SAB_V1'
ASSET_NORMAIS = f'{RAIZ}/Baselines/Normais_Operacional_1991_2020'
ASSET_MATRIZ_V1 = f'{RAIZ}/SICSB_MATRIZ_GFS'
BR_DWGD = 'projects/ee-alexandrexavier/assets/BR-DWGD'
GFS = 'NOAA/GFS0P25'
ERA5_MES = 'ECMWF/ERA5_LAND/MONTHLY_AGGR'
CRS = 'EPSG:4326'
TRANSFORM = [0.09999847412109375, 0, -73.9000015258789, 0, -0.09999847412109375, 5.400000095367432]
REGIAO_AMPLA_COORDS = [-75.0, -35.0, -28.0, 6.5]
DIA_MS = 86400000
BANDAS = ['pr_mm', 'tmax_C', 'tmin_C', 'RH', 'et_potencial', 'et_real', 'vpd', 'rs', 'u2', 'tsolo_C', 'tfolha_C',
          'transpiracao_mm', 'runoff_sup_mm', 'runoff_sub_mm', 'soil_moisture_0_5cm_m3_m3',
          'soil_moisture_0_100cm_m3_m3']
BANDAS_ANTIGAS = ['precipitation_mm', 'temp_max_C', 'temp_min_C', 'relative_humidity_pct', 'et_potential_mm',
                  'et_actual_mm', 'vpd_kpa', 'solar_radiation_mj_m2', 'wind_speed_m_s', 'soil_temperature_C',
                  'skin_temperature_C', 'transpiration_mm', 'surface_runoff_mm', 'subsurface_runoff_mm',
                  'soil_moisture_0_5cm_m3_m3', 'soil_moisture_0_100cm_m3_m3']

# ---------------------------------------------------------------- escolhas de cada K
# K1d [01a]: dia das classes e referência (pixels com o centro no polígono do Brasil, GAUL level0)
DIA_K1D = '2001-07-01'
# variáveis das normais em que o roteiro dá números [R-N5]; nomes das bandas do 07a/O5 ({var}_media)
VARS_NORMAIS = {'tmax_C': 'abs', 'tmin_C': 'abs', 'RH': 'abs', 'et_potencial': 'rel', 'pr_mm': 'rel',
                'et_real': 'rel', 'rx1day': 'rel', 'dias_chuva_1mm': 'rel'}
# K1a [R-N5, CH41]: 65 datas de julho. [SUPOSIÇÃO] dia 1º de julho de cada ano (o 01a usa 1981-07-01 e a K1d
# 2001-07-01). Classe B de referência: a do dia 2001-01-15 (dia de referência da J1 e do 01a).
DIA_MES_K1A = '07-01'
ANOS_K1A = list(range(1961, 2026))
DIA_REF_J1 = '2001-01-15'
# K1c [R-N5]: [SUPOSIÇÃO] as mesmas 65 datas da K1a mais os 5 dias do 01a (a descrição não dá as datas)
DIAS_K1C_EXTRA = ['2001-01-15', '1961-01-15', '1981-07-01', '2017-07-15', '2025-01-15']
# K6 [R-N2]: anos e o que conta como "escoamento". [SUPOSIÇÃO] a descrição diz só "escoamento": a
# reconstrução mede as três leituras (superficial, subsuperficial e total) e informa qual reproduz o número.
ANOS_K6 = list(range(1961, 2026))
# K4 [R-A3]: "últimos 12 dias" antes da auditoria (20/10/2026). [SUPOSIÇÃO] rodadas 00Z de 08 a 19/10/2026;
# a janela alternativa 09 a 20/10 também é medida.
K4_JANELAS = {'08-19/10': ('2026-10-08', '2026-10-19'), '09-20/10': ('2026-10-09', '2026-10-20')}
K4_HORAS_ESPERADAS = list(range(0, 121)) + list(range(123, 385, 3))      # 209 imagens por rodada
# Pontos (K2, K5, K3a, K3b): os 300 da K8/K9A (semente 23). [SUPOSIÇÃO] a K original pode ter usado outros.
N_PONTOS = 300
SEMENTE_PONTOS = 23
# K2 [R-A3]: χ²(2) = 3 versões. Blocos da K9A (rodadas dos dias de troca fora). [SUPOSIÇÃO] v14, v15 e v16;
# o v13 também é medido à parte (χ²(3)) porque a K9A diz que ele tem poucos dados no acervo.
BLOCOS_GFS = [('v16', '2021-03-23', '2025-12-31'), ('v15', '2019-06-13', '2021-03-21'),
              ('v14', '2017-07-20', '2019-06-11'), ('v13', '2015-07-01', '2017-07-18')]
K2_VERSOES = ['v14', 'v15', 'v16']
K2_VARS = ['pr', 'tmax', 'tmin', 'rh', 'u2', 'rs']
# K5 [R-A3]: [SUPOSIÇÃO] seca = junho a setembro; prazo 1; GFS v16 (2021-2025); matriz V1 (a V2.1 ainda não
# existia às 14:57 de 20/10/2026). Usa o mesmo download da K2.
K5_MESES_SECA = [6, 7, 8, 9]
K5_LIMIAR_FORTE_MM = 20.0
K_CHUVA_MM, FATOR_MAX = 0.1, 5.0              # V1.5 (05a)
# K3a [R-A3]: 95 dias pareados, prazos 1 a 15. [SUPOSIÇÃO] 95 dias igualmente espaçados no GFS v16, entre o
# primeiro dia em que o prazo 15 sai de uma rodada v16 (2021-04-06) e 2025-12-31.
K3A_N_DIAS = 95
K3A_INICIO, K3A_FIM = '2021-04-06', '2025-12-31'
FAIXAS = {'1': [1], '2-5': [2, 3, 4, 5], '6-10': [6, 7, 8, 9, 10], '11-15': [11, 12, 13, 14, 15]}
REPRESENTATIVO = {'2-5': 3, '6-10': 8, '11-15': 13}   # os dias que a matriz V1/V2 antiga usava
# K3b [R-N10]: 93.896 pares; bootstrap por dia. [SUPOSIÇÃO] prazo 2 (o prazo 1 não tem as 12 h da véspera
# na mesma rodada) e todos os dias de 2025.
K3B_PRAZOS = [2]
K3B_INICIO, K3B_FIM = '2025-01-01', '2025-12-31'
# K7 [R-N6]: set-nov/2025, prazos 8 e 13, matriz V1 (correção aditiva da V1.3), teste t com gl = 30.
# [SUPOSIÇÃO] 31 dias = 1 a cada 3 de 01/09 a 30/11/2025 (passo da K8); amplitude mínima de 1 °C (V1.3).
K7_INICIO, K7_FIM, K7_PASSO = '2025-09-01', '2025-11-30', 3
K7_PRAZOS = [8, 13]
AMPLITUDE_MIN_C = 1.0
N_BOOT = 1000
ALFA = 0.05

# ---------------------------------------------------------------- números do roteiro (o que tem de reproduzir)
# Cada linha: (K, chave, valor esperado, tolerância, tipo, fonte). tipo 'abs' = |obtido - esperado| <= tol;
# 'rel' = |obtido - esperado| <= tol x |esperado|; 'max' = obtido <= valor; 'min' = obtido >= valor;
# 'faixa' = esperado é (lo, hi) e o obtido tem de cair dentro (com a tolerância absoluta tol).
# As tolerâncias foram fixadas em 03/12/2026, antes de rodar (regra 5 do CLAUDE.md).
ESPERADO = [
    ('K1d', 'pixels_A_centro_BR', 70524, 0.0, 'abs', 'R-N5 / 01a'),
    ('K1d', 'pixels_B_centro_BR', 241, 0.0, 'abs', 'R-N5 / 01a'),
    ('K1d', 'pixels_C_centro_BR', 48, 0.0, 'abs', 'R-N5 / 01a'),
    ('K1d', 'pixels_C_centro_fora', 1060, 0.05, 'rel', 'SPEC / 01a (~1.060)'),
    ('K1d', 'max_dif_temperaturas_C', 0.1, 0.0, 'max', 'R-N5 (< 0,1 °C)'),
    ('K1d', 'max_dif_UR_pontos', 0.2, 0.0, 'max', 'R-N5 (< 0,2 ponto)'),
    ('K1d', 'max_dif_UR_pct', 0.31, 0.02, 'abs', 'R-A3 (no máximo 0,31% na UR)'),
    ('K1d', 'max_dif_ETo_pct', 0.3, 0.0, 'max', 'R-N5 (< 0,3%)'),
    ('K1d', 'max_dif_pr_pct_anual_estado', 2.2, 0.1, 'abs', 'R-N5 (até 2,2%, MA)'),
    ('K1d', 'max_dif_pr_pct_anual_BR', 0.7, 0.1, 'max', 'R-N5 (Brasil, no máximo 0,7%)'),
    ('K1d', 'area_BC_RJ_pct', 4.5, 0.1, 'abs', 'R-N5'),
    ('K1d', 'area_BC_RN_pct', 3.3, 0.1, 'abs', 'R-N5'),
    ('K1d', 'area_BC_RS_pct', 3.3, 0.1, 'abs', 'R-N5'),
    ('K1d', 'area_BC_MG_pct', 0.0, 0.05, 'abs', 'R-N5'),
    ('K1d', 'conta_errada_max_pct', 239.0, 0.10, 'rel', 'R-A3 (K1d original: até 239%)'),
    ('K1d', 'conta_errada_UR_pct', 9.2, 0.10, 'rel', 'R-A3 (K1d original: 9,2% na UR)'),
    ('K1a', 'n_datas', 65, 0.0, 'abs', 'R-N5 / CH41'),
    ('K1a', 'datas_estrutura_diferente', 0, 0.0, 'abs', 'R-N5 (conjunto igual de 1961 a 2025)'),
    ('K1a', 'datas_com_B_igual', 17, 0.0, 'abs', 'R-N5 / CH41 (17 de 65)'),
    ('K1a', 'max_B_iguais_ponderado', 7.5, 0.5, 'abs', 'R-N5 (até 7,5 pixels)'),
    ('K1c', 'B_dif_pr_p5_mm', -24.0, 2.0, 'abs', 'R-N5'),
    ('K1c', 'B_dif_pr_p95_mm', 21.0, 2.0, 'abs', 'R-N5'),
    ('K1c', 'C_ETo_max_mm', 14.6, 0.5, 'abs', 'R-N5'),
    ('K6', 'pct_pixels_1981', 1.16, 0.05, 'abs', 'R-N2'),
    ('K6', 'pct_pixels_outros_anos', (0.05, 0.3), 0.02, 'faixa', 'R-N2'),
    ('K6', 'pct_pixels_ERA5_max', 0.0, 0.005, 'abs', 'R-N2'),
    ('K6', 'razao_escoamento_pr_SAB_pct', (26.0, 32.0), 1.0, 'faixa', 'R-N2'),
    ('K6', 'razao_escoamento_pr_ERA5_pct', (33.0, 43.0), 1.0, 'faixa', 'R-N2'),
    ('K4', 'pct_rodadas_completas', 100.0, 0.0, 'abs', 'R-A3'),
    ('K4', 'atraso_mediano_h', 5.7, 0.1, 'abs', 'R-A3 (02h42 de Brasília)'),
    ('K4', 'atraso_max_h', 12.3, 0.1, 'abs', 'R-A3 (09h18 de Brasília)'),
    ('K2', 'chi2_versao_pr', 169.8, 0.10, 'rel', 'R-A3 (χ²(2) = 169,8)'),
    ('K2', 'gl_chi2', 2, 0.0, 'abs', 'R-A3'),
    ('K2', 'p_versao_pr', 1.4e-37, 0.0, 'max_log', 'R-A3 (p = 1,4e-37; confere a ordem de grandeza)'),
    ('K2', 'pr_antigas_pct_maior', (25.0, 30.0), 3.0, 'faixa', 'R-A3 (25% a 30% maior)'),
    ('K2', 'rh_antigas_pontos', 2.9, 0.5, 'abs', 'R-A3 (+2,9 pontos)'),
    ('K2', 'rs_antigas_MJ', 1.1, 0.3, 'abs', 'R-A3 (+1,1 MJ)'),
    ('K2', 'tmin_antigas_C', 0.39, 0.1, 'abs', 'R-A3 (+0,39 °C)'),
    ('K2', 'tmax_antigas_C', 0.1, 0.1, 'abs', 'R-A3 (+0,1 °C, sem efeito prático)'),
    ('K5', 'n_pares', 79376, 0.05, 'rel', 'R-A3'),
    ('K5', 'volume_antes', 0.64, 0.03, 'abs', 'R-A3 (0,64)'),
    ('K5', 'volume_V15', 0.78, 0.03, 'abs', 'R-A3 (0,78)'),
    ('K5', 'dif_ETS_V15', 0.019, 0.005, 'abs', 'R-A3 (+0,019; IC +0,013 a +0,025)'),
    ('K5', 'dif_MAE_V15_mm', 0.06, 0.02, 'abs', 'R-A3 (+0,06 mm)'),
    ('K3a', 'n_dias', 95, 0.0, 'abs', 'R-A3'),
    ('K3a', 'friedman_pr_2a5', 60.8, 0.15, 'rel', 'R-A3 (χ²(3) = 60,8)'),
    ('K3a', 'friedman_rs_2a5', 41.7, 0.15, 'rel', 'R-A3 (χ²(3) = 41,7)'),
    ('K3a', 'wilcoxon_L1_L2_p', 1e-7, 0.0, 'max', 'R-A3 (p < 1e-7)'),
    ('K3b', 'n_pares', 93896, 0.05, 'rel', 'R-N10'),
    ('K3b', 'spearman_0024', 0.675, 0.02, 'abs', 'R-N10'),
    ('K3b', 'spearman_1212', 0.711, 0.02, 'abs', 'R-N10'),
    ('K3b', 'dif_spearman', 0.035, 0.01, 'abs', 'R-N10 (IC +0,027 a +0,045)'),
    ('K3b', 'ETS1_0024', 0.370, 0.02, 'abs', 'R-N10'),
    ('K3b', 'ETS1_1212', 0.415, 0.02, 'abs', 'R-N10'),
    ('K3b', 'dif_ETS1', 0.045, 0.01, 'abs', 'R-N10 (IC +0,035 a +0,056)'),
    ('K7', 'n_dias', 31, 0.0, 'abs', 'R-N6 (gl = 30)'),
    ('K7', 'p_vies_medio_L8', 0.92, 0.0, 'min_p', 'R-N6 (p = 0,92: sem viés)'),
    ('K7', 'p_vies_medio_L13', 0.80, 0.0, 'min_p', 'R-N6 (p = 0,80: sem viés)'),
    ('K7', 'dif_max_nacional_L8_C', 2.9, 0.3, 'abs', 'R-N6 (+2,9 °C)'),
    ('K7', 'dif_max_nacional_L13_C', 2.6, 0.3, 'abs', 'R-N6 (+2,6 °C)'),
    ('K7', 'p_max_nacional', 1e-9, 0.0, 'max', 'R-N6 (p < 1e-9)'),
    ('K7', 'razao_area_40C', 6.0, 1.0, 'abs', 'R-N6 (6 vezes)'),
]

# ---------------------------------------------------------------- saída
AGORA = datetime.now(timezone(timedelta(hours=-3)))
if os.environ.get('K1K7_SAIDA'):
    PASTA = os.environ['K1K7_SAIDA']
else:
    _BASE = '/content' if os.path.isdir('/content') else '.'
    PASTA = os.path.join(_BASE, f'K1_K7_reconstrucao_{AGORA:%Y%m%d_%H%M}')
CACHE = os.environ.get('K1K7_CACHE') or os.path.join(os.path.dirname(os.path.abspath(PASTA)), 'cache_K1_K7')
LOG = None


def log(*p):
    t = ' '.join(str(x) for x in p)
    print(t, flush=True)
    if LOG:
        with open(LOG, 'a', encoding='utf-8') as f:
            f.write(t + '\n')


def tabela(df, titulo):
    log(f'\n   {titulo}')
    with pd.option_context('display.width', 250, 'display.max_columns', 40, 'display.max_rows', 400):
        for linha in df.to_string().splitlines():
            log('   ' + linha)


def salvar(df, nome, index=False):
    df.to_csv(os.path.join(PASTA, nome), sep=';', decimal=',', encoding='utf-8-sig', index=index)


# =========================================================================================
# PARTE 1. CONTAS PURAS (sem Earth Engine; testadas em testes/teste_K1_K7_reconstrucao.py)
# =========================================================================================
def ets(prev, obs, limiar):
    """Equitable threat score (Gilbert skill score) para o evento >= limiar. NaN se não há acertos possíveis."""
    p = np.asarray(prev) >= limiar
    o = np.asarray(obs) >= limiar
    n = p.size
    if n == 0:
        return float('nan')
    a = float(np.sum(p & o))
    b = float(np.sum(p & ~o))
    c = float(np.sum(~p & o))
    aleat = (a + b) * (a + c) / n
    den = a + b + c - aleat
    return float((a - aleat) / den) if den > 0 else float('nan')


def spearman(x, y):
    from scipy.stats import spearmanr
    return float(spearmanr(x, y).correlation)


def bootstrap_por_dia(df, coluna_dia, estatistica, n_boot=N_BOOT, semente=20261020):
    """IC 95% de uma estatística sorteando DIAS inteiros com reposição (os pares de um dia ficam juntos).
    estatistica(df) -> float. Devolve (valor, lo, hi)."""
    valor = estatistica(df)
    grupos = {d: g for d, g in df.groupby(coluna_dia)}
    dias = np.array(list(grupos))
    rng = np.random.default_rng(semente)
    vals = []
    for _ in range(n_boot):
        amostra = rng.choice(dias, size=len(dias), replace=True)
        vals.append(estatistica(pd.concat([grupos[d] for d in amostra], ignore_index=True)))
    vals = np.array([v for v in vals if np.isfinite(v)])
    if len(vals) == 0:
        return valor, float('nan'), float('nan')
    return valor, float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def lag_newey_west(n):
    """Defasagem padrão de Newey e West (1994): floor(4 (n/100)^(2/9)). [SUPOSIÇÃO] a K2 não registrou a sua."""
    return int(math.floor(4 * (n / 100.0) ** (2.0 / 9.0)))


def wald_versao(serie, base='v16'):
    """K2: erro diário médio ~ versão + mês (MQO), erro-padrão HAC; Wald conjunto dos efeitos de versão.
    serie: DataFrame com colunas 'erro', 'versao', 'mes', em ordem de data. Devolve dict com coeficientes,
    chi2, gl e p."""
    import statsmodels.formula.api as smf
    d = serie.dropna(subset=['erro']).copy()
    d['versao'] = pd.Categorical(d['versao'])
    nl = lag_newey_west(len(d))
    m = smf.ols(f"erro ~ C(versao, Treatment('{base}')) + C(mes)", data=d).fit(
        cov_type='HAC', cov_kwds={'maxlags': nl})
    nomes = [n for n in m.params.index if n.startswith('C(versao')]
    if not nomes:
        return {'chi2': float('nan'), 'gl': 0, 'p': float('nan'), 'coef': {}, 'lags': nl, 'n': len(d)}
    R = np.zeros((len(nomes), len(m.params)))
    for i, n in enumerate(nomes):
        R[i, list(m.params.index).index(n)] = 1.0
    w = m.wald_test(R, scalar=True)
    coef = {n.split('[T.')[-1].rstrip(']'): float(m.params[n]) for n in nomes}
    return {'chi2': float(w.statistic), 'gl': len(nomes), 'p': float(w.pvalue), 'coef': coef, 'lags': nl,
            'n': len(d)}


def friedman(matriz):
    """matriz: linhas = dias (blocos), colunas = prazos. Devolve (chi2, gl, p) do teste de Friedman."""
    from scipy.stats import friedmanchisquare
    m = np.asarray(matriz, dtype=float)
    m = m[~np.isnan(m).any(axis=1)]
    r = friedmanchisquare(*[m[:, j] for j in range(m.shape[1])])
    return float(r.statistic), m.shape[1] - 1, float(r.pvalue)


def wilcoxon_pareado(a, b):
    from scipy.stats import wilcoxon
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = ~(np.isnan(a) | np.isnan(b))
    return float(wilcoxon(a[ok], b[ok]).pvalue)


def fator_v10(m_alvo, m_modelo):
    """Fator de chuva da V1.0 a V1.4 (O1_motor_mestre_V1_3): m_alvo / max(m_modelo, 1e-3), teto 5."""
    return np.minimum(np.asarray(m_alvo) / np.maximum(np.asarray(m_modelo), 1e-3), FATOR_MAX)


def fator_v15(m_alvo, m_modelo):
    """Fator de chuva da V1.5 (05a): (m_alvo + 0,1) / (m_modelo + 0,1), teto 5."""
    return np.minimum((np.asarray(m_alvo) + K_CHUVA_MM) / (np.asarray(m_modelo) + K_CHUVA_MM), FATOR_MAX)


def correcao_tmax_v13(tmax_g, tmin_g, m_tx_o, m_tx_g, m_tn_o, m_tn_g):
    """Correção aditiva da V1.3 (O1, linhas 604-610): soma a diferença das médias e garante amplitude >= 1 °C
    preservando a média. Devolve (tmax, tmin)."""
    tx = np.asarray(tmax_g) + (np.asarray(m_tx_o) - np.asarray(m_tx_g))
    tn = np.asarray(tmin_g) + (np.asarray(m_tn_o) - np.asarray(m_tn_g))
    med = (tx + tn) / 2
    meia = np.maximum(tx - tn, AMPLITUDE_MIN_C) / 2
    return med + meia, med - meia


def media_ponderada(soma_vw, soma_w):
    return float(soma_vw / soma_w) if soma_w else float('nan')


def media_conta_errada(soma_vw, contagem):
    """A conta da K1d ORIGINAL (R-A3): soma ponderada pela área dividida pela contagem simples de pixels."""
    return float(soma_vw / contagem) if contagem else float('nan')


def efeito_normais(linhas):
    """K1d: linhas = dicts com estado, mes, var, todos_vw, todos_w, todos_n, A_vw, A_w, A_n (somas de
    valor x área, área e contagem; 'todos' = A+B+C, 'A' = só A). Devolve DataFrame com a diferença 'só A' -
    'todos' na conta correta (ponderada) e na conta errada (soma ponderada / contagem)."""
    out = []
    for r in linhas:
        todos = media_ponderada(r['todos_vw'], r['todos_w'])
        so_a = media_ponderada(r['A_vw'], r['A_w'])
        todos_err = media_conta_errada(r['todos_vw'], r['todos_n'])
        so_a_err = media_conta_errada(r['A_vw'], r['A_n'])
        out.append({'estado': r['estado'], 'mes': r['mes'], 'var': r['var'], 'todos': todos, 'so_A': so_a,
                    'dif': so_a - todos, 'dif_pct': 100 * (so_a - todos) / todos if todos else float('nan'),
                    'dif_pct_conta_errada': (100 * (so_a_err - todos_err) / todos_err if todos_err
                                             else float('nan'))})
    return pd.DataFrame(out)


def resumo_efeito_normais(df):
    """K1d: os números que o roteiro registra, a partir da tabela de efeito_normais."""
    r = {}
    est = df[df['estado'] != 'Brasil']
    t = est[est['var'].isin(['tmax_C', 'tmin_C'])]
    r['max_dif_temperaturas_C'] = float(t['dif'].abs().max())
    u = est[est['var'] == 'RH']
    r['max_dif_UR_pontos'] = float(u['dif'].abs().max())
    r['max_dif_UR_pct'] = float(u['dif_pct'].abs().max())
    r['max_dif_ETo_pct'] = float(est[est['var'] == 'et_potencial']['dif_pct'].abs().max())
    # precipitação, ET real e precipitação máxima de 1 dia: diferença do valor ANUAL do estado (soma dos 12
    # meses; na máxima de 1 dia, média dos 12 meses), em % do anual. [SUPOSIÇÃO] o roteiro diz "até 2,2% da
    # média anual do estado na chuva (MA), na ET real (RN) e na chuva máxima de 1 dia"; a mensal fica no CSV.
    anuais = []
    for var, red in (('pr_mm', 'sum'), ('et_real', 'sum'), ('rx1day', 'mean')):
        a = df[df['var'] == var].groupby('estado')[['todos', 'so_A']].agg(red)
        a['dif_pct'] = 100 * (a['so_A'] - a['todos']) / a['todos']
        a['var'] = var
        anuais.append(a.reset_index())
    anual = pd.concat(anuais, ignore_index=True)
    a_est = anual[anual['estado'] != 'Brasil']
    a_br = anual[anual['estado'] == 'Brasil']
    i = a_est['dif_pct'].abs().idxmax() if len(a_est) else None
    r['max_dif_pr_pct_anual_estado'] = float(a_est['dif_pct'].abs().max()) if len(a_est) else float('nan')
    r['onde_max_dif_anual'] = f"{a_est.loc[i, 'estado']} ({a_est.loc[i, 'var']})" if i is not None else ''
    r['max_dif_pr_pct_anual_BR'] = float(a_br['dif_pct'].abs().max()) if len(a_br) else float('nan')
    r['conta_errada_max_pct'] = float(df['dif_pct_conta_errada'].abs().max())
    r['conta_errada_UR_pct'] = float(df[df['var'] == 'RH']['dif_pct_conta_errada'].abs().max())
    return r


def resumo_k1a(linhas):
    """linhas: dicts com dia, estrutura_diferente, B_iguais (ponderado pela área de borda) e B_iguais_n."""
    d = pd.DataFrame(linhas)
    com = d[d['B_iguais_n'] > 0]
    n = len(d)
    k = len(com)
    from scipy.stats import beta
    lo = float(beta.ppf(0.025, k, n - k + 1)) if k > 0 else 0.0
    hi = float(beta.ppf(0.975, k + 1, n - k)) if k < n else 1.0
    return {'n_datas': n, 'datas_estrutura_diferente': int((d['estrutura_diferente'] > 0).sum()),
            'datas_com_B_igual': k, 'pct_datas_com_B_igual': 100 * k / n if n else float('nan'),
            'IC95_lo_pct': 100 * lo, 'IC95_hi_pct': 100 * hi,
            'max_B_iguais_ponderado': float(d['B_iguais'].max()) if n else float('nan'),
            'max_B_iguais_n': int(d['B_iguais_n'].max()) if n else 0}


def resumo_k6(anos):
    """anos: DataFrame com ano, fonte ('SAB'/'ERA5'), leitura ('sup'/'sub'/'total'), pct_pixels, razao_pct."""
    r = {}
    for leitura in ('sup', 'sub', 'total'):
        s = anos[(anos['fonte'] == 'SAB') & (anos['leitura'] == leitura)].set_index('ano')
        e = anos[(anos['fonte'] == 'ERA5') & (anos['leitura'] == leitura)].set_index('ano')
        if not len(s):
            continue
        r[f'{leitura}:pct_pixels_1981'] = float(s.loc[1981, 'pct_pixels']) if 1981 in s.index else float('nan')
        outros = s.drop(index=1981, errors='ignore')['pct_pixels']
        r[f'{leitura}:pct_pixels_outros_anos'] = (float(outros.min()), float(outros.max()))
        r[f'{leitura}:pct_pixels_ERA5_max'] = float(e['pct_pixels'].max()) if len(e) else float('nan')
        r[f'{leitura}:razao_escoamento_pr_SAB_pct'] = (float(s['razao_pct'].min()), float(s['razao_pct'].max()))
        r[f'{leitura}:razao_escoamento_pr_ERA5_pct'] = ((float(e['razao_pct'].min()), float(e['razao_pct'].max()))
                                                        if len(e) else (float('nan'), float('nan')))
    return r


def atraso_rodada(criacao_ms, versoes_us):
    """K4: horas entre a criação da rodada (00Z) e a ingestão da ÚLTIMA imagem dela no Earth Engine.
    `system:version` é a hora da ingestão em microssegundos desde 1970."""
    if not versoes_us:
        return float('nan')
    return (max(versoes_us) / 1000.0 - criacao_ms) / 3.6e6


def hora_brasilia(criacao_ms, atraso_h):
    t = datetime.fromtimestamp(criacao_ms / 1000.0, tz=timezone.utc) + timedelta(hours=atraso_h)
    return t.astimezone(timezone(timedelta(hours=-3))).strftime('%Hh%M')


def metricas_chuva(prev, obs):
    prev, obs = np.asarray(prev, float), np.asarray(obs, float)
    return {'volume': float(prev.sum() / obs.sum()) if obs.sum() else float('nan'),
            'ETS1': ets(prev, obs, 1.0), 'ETS10': ets(prev, obs, 10.0),
            'MAE': float(np.mean(np.abs(prev - obs))),
            'freq_forte_prev_pct': 100 * float(np.mean(prev >= K5_LIMIAR_FORTE_MM)),
            'freq_forte_obs_pct': 100 * float(np.mean(obs >= K5_LIMIAR_FORTE_MM))}


def t_pareado(a, b):
    from scipy.stats import ttest_rel
    r = ttest_rel(np.asarray(a, float), np.asarray(b, float))
    return float(np.mean(np.asarray(a) - np.asarray(b))), len(a) - 1, float(r.pvalue)


def t_uma_amostra(x):
    from scipy.stats import ttest_1samp
    r = ttest_1samp(np.asarray(x, float), 0.0)
    return float(np.mean(x)), len(x) - 1, float(r.pvalue)


def comparar(k, chave, obtido, esperado, tol, tipo, fonte):
    """Uma linha da tabela esperado x obtido. 'bate' = o número reproduz dentro da tolerância fixada antes."""
    def _f(v):
        if isinstance(v, (tuple, list)):
            return ' a '.join(f'{x:.4g}' for x in v)
        try:
            return f'{float(v):.4g}'
        except Exception:
            return str(v)
    bate = None
    try:
        if obtido is None or (not isinstance(obtido, (tuple, list)) and not np.isfinite(float(obtido))):
            bate = None
        elif tipo == 'abs':
            bate = abs(float(obtido) - float(esperado)) <= tol + 1e-12
        elif tipo == 'rel':
            bate = abs(float(obtido) - float(esperado)) <= tol * abs(float(esperado)) + 1e-12
        elif tipo == 'max':
            bate = float(obtido) <= float(esperado) + 1e-12
        elif tipo == 'min_p':
            bate = float(obtido) >= ALFA          # "sem viés": p acima de 0,05, como o 0,92 e o 0,80
        elif tipo == 'max_log':
            bate = float(obtido) > 0 and abs(math.log10(float(obtido)) - math.log10(float(esperado))) <= 5
        elif tipo == 'faixa':
            lo, hi = esperado
            o = obtido if isinstance(obtido, (tuple, list)) else (obtido, obtido)
            bate = (o[0] >= lo - tol) and (o[1] <= hi + tol)
    except Exception:
        bate = None
    return {'K': k, 'numero': chave, 'esperado': _f(esperado), 'obtido': _f(obtido), 'tolerancia': tol,
            'tipo': tipo, 'bate': {True: 'sim', False: 'NÃO', None: 'não medido'}[bate], 'fonte': fonte}


def tabela_esperado_obtido(obtidos):
    """obtidos: {(K, chave): valor}. Uma linha por número do roteiro das partes rodadas."""
    linhas = []
    for k, chave, esp, tol, tipo, fonte in ESPERADO:
        if k not in PARTES:
            continue
        linhas.append(comparar(k, chave, obtidos.get((k, chave)), esp, tol, tipo, fonte))
    return pd.DataFrame(linhas)


# =========================================================================================
# PARTE 2. EARTH ENGINE (somente leitura)
# =========================================================================================
TRANSITORIOS = ('Too many concurrent', 'Internal error', '503', '429', 'deadline', 'Connection', 'temporarily',
                'Remote end closed')
PESADOS = ('Computation timed out', 'memory limit', 'User memory', 'capacity exceeded', 'aborted after accumulating',
           'Request payload size', 'too large')


def gi(obj, rot='', n=6):
    for t in range(n):
        try:
            return obj.getInfo()
        except Exception as e:
            if 'Too many concurrent' in str(e) and t >= 1:
                raise
            if t < n - 1 and any(k in str(e) for k in TRANSITORIOS) and not any(k in str(e) for k in PESADOS):
                espera = min(30 * (t + 1), 180)
                log(f'   ↻ {rot}: servidor ocupado ({str(e)[:40]}); nova tentativa em {espera} s')
                time.sleep(espera)
                continue
            raise


def buscar(lote, construir, rot, insistencias=3):
    try:
        fc = gi(construir(lote), rot)
        return [f['properties'] for f in fc['features']]
    except Exception as e:
        recusa = any(k in str(e) for k in PESADOS + ('Too many concurrent',))
        if recusa and len(lote) > 1:
            meio = len(lote) // 2
            log(f'   ↘ {rot}: pedido recusado ({str(e)[:40]}); dividindo o lote')
            return buscar(lote[:meio], construir, rot + 'a') + buscar(lote[meio:], construir, rot + 'b')
        if recusa and insistencias > 0:
            log(f'   ⏸️ {rot}: Earth Engine ocupado; esperando 5 min')
            time.sleep(300)
            return buscar(lote, construir, rot, insistencias - 1)
        raise


def em_lotes(nome, itens, construir, tam):
    chave = hashlib.md5(f'{nome}|{N_PONTOS}|{len(itens)}|{itens[:1]}|{itens[-1:]}'.encode()).hexdigest()[:8]
    lotes = [itens[i:i + tam] for i in range(0, len(itens), tam)]
    partes, t0, feitos = [], time.time(), 0
    log(f'   {nome}: {len(itens)} itens em {len(lotes)} lotes (cache em {CACHE})')
    for k, lote in enumerate(lotes):
        arq = os.path.join(CACHE, f'{nome}_{chave}_{k:05d}.pkl')
        if os.path.exists(arq):
            with open(arq, 'rb') as f:
                partes.append(pickle.load(f))
            continue
        df = pd.DataFrame(buscar(lote, construir, f'{nome} lote {k + 1}/{len(lotes)}'))
        with open(arq, 'wb') as f:
            pickle.dump(df, f)
        partes.append(df)
        feitos += 1
        if feitos in (1, 3) or feitos % 25 == 0 or k + 1 == len(lotes):
            dec = time.time() - t0
            log(f'   … lote {k + 1}/{len(lotes)} | {dec / 60:.1f} min | '
                f'faltam ~{dec / feitos * (len(lotes) - k - 1) / 60:.0f} min')
    partes = [p for p in partes if len(p)]
    return pd.concat(partes, ignore_index=True) if partes else pd.DataFrame()


def bloco_da_rodada(rodada_str):
    for nome, ini, fim in BLOCOS_GFS:
        if ini <= rodada_str <= fim:
            return nome
    return None


def ee_e_de_verdade(ee):
    return getattr(ee, '__file__', None) is not None and not bool(getattr(ee, 'SIMULADO', False))


class EE:
    """Tudo o que fala com o Earth Engine. Criado só depois da trava de somente leitura."""

    def __init__(self, ee):
        self.ee = ee
        self.GAUL0 = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
        self.GEOM_BR = self.GAUL0.geometry()
        self.UF = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
        self.REGIAO = ee.Geometry.Rectangle(REGIAO_AMPLA_COORDS, None, False)
        self.PROJ = ee.Projection(CRS, TRANSFORM)
        self.MASC_BR = ee.Image.constant(1).clipToCollection(self.UF).mask()
        self._pontos = None

    # ------------------------------------------------------------ básicos
    def rr(self, img, reducer, rot, geom=None):
        return gi(img.reduceRegion(reducer=reducer, geometry=geom or self.REGIAO, crs=CRS, crsTransform=TRANSFORM,
                                   maxPixels=1e10, tileScale=4), rot)

    def dia(self, col, d):
        ee = self.ee
        return ee.Image(ee.ImageCollection(col).filterDate(d, ee.Date(d).advance(1, 'day')).first())

    def padronizar(self, img):
        ee = self.ee
        return ee.Image(ee.Algorithms.If(img.bandNames().contains('precipitation_mm'),
                                         img.select(BANDAS_ANTIGAS, BANDAS), img.select(BANDAS)))

    def br_fis(self, img):
        """BR-DWGD em unidades físicas (escalas do motor, da J1 e da K9A)."""
        return self.ee.Image.cat([
            img.select('pr').multiply(0.00686666).add(225.0).max(0).rename('pr_mm'),
            img.select('ET').multiply(0.05118110).add(-0.0511811).rename('et_potencial')])

    def classes(self, d):
        """Receita da J1 (01a, classes_pixel com completo=False): A, B, C e D do dia d."""
        sab = self.padronizar(self.dia(ASSET_SAB, d))
        br = self.br_fis(self.dia(BR_DWGD, d))
        sab_ok = sab.select('et_potencial').mask().gt(0)
        br_ok = br.select('et_potencial').mask().gt(0)
        igual = (sab.select('et_potencial').subtract(br.select('et_potencial')).abs().lte(0.01)
                 .And(sab.select('pr_mm').subtract(br.select('pr_mm')).abs().lte(0.01))).unmask(0)
        return {'A': sab_ok.And(br_ok).And(igual), 'B': sab_ok.And(br_ok).And(igual.Not()),
                'C': sab_ok.And(br_ok.Not()), 'D': sab_ok.Not().And(br_ok)}, sab, br

    def pontos(self):
        """Os 300 pontos da K8/K9A: sorteio com semente 23 entre os pixels com BR-DWGD em 2001-01-15."""
        if self._pontos is not None:
            return self._pontos
        ee = self.ee
        arq = os.path.join(CACHE, f'pontos_v2_{N_PONTOS}.pkl')
        candidatos = [arq, '/content/cache_validacao_K9A/pontos_v2_300.pkl',
                      '/content/drive/MyDrive/cache_validacao_K9A/pontos_v2_300.pkl',
                      '/content/cache_validacao_K8/pontos_v2_300.pkl']
        achou = next((c for c in candidatos if os.path.exists(c)), None)
        if achou:
            with open(achou, 'rb') as f:
                coords = pickle.load(f)
        else:
            validos = self.dia(BR_DWGD, '2001-01-15').select('pr').gt(-32768).unmask(0).gt(0)
            fc = gi(ee.Image.constant(1).updateMask(validos).updateMask(self.MASC_BR).sample(
                region=self.UF.geometry().bounds(), projection=self.PROJ, numPixels=int(N_PONTOS * 4),
                seed=SEMENTE_PONTOS, geometries=True, tileScale=4), 'sorteio dos pontos')
            coords = [f['geometry']['coordinates'] for f in fc['features']][:N_PONTOS]
        with open(arq, 'wb') as f:
            pickle.dump(coords, f)
        self.coords = coords
        self._pontos = ee.FeatureCollection([ee.Feature(ee.Geometry.Point(c), {'pid': i})
                                             for i, c in enumerate(coords)])
        log(f'   {len(coords)} pontos fixos (semente {SEMENTE_PONTOS}, os mesmos da K8/K9A)')
        return self._pontos

    def br_dia(self, d):
        """BR-DWGD do dia d (cópia da br_dia da K9A)."""
        ee = self.ee
        img = self.dia(BR_DWGD, d)
        valido = img.select('pr').gt(-32768)
        return ee.Image.cat([
            img.select('pr').multiply(0.00686666).add(225.0).max(0).rename('o_pr'),
            img.select('Tmax').multiply(0.00106815).add(15.0).rename('o_tmax'),
            img.select('Tmin').multiply(0.00106815).add(15.0).rename('o_tmin'),
            img.select('RH').multiply(0.39370079).add(-0.393701).clamp(0, 100).rename('o_rh'),
            img.select('u2').multiply(0.05905512).add(-0.059055).rename('o_u2'),
            img.select('Rs').multiply(0.15708661).add(-0.057087).rename('o_rs'),
        ]).toFloat().updateMask(valido)

    def gfs_dia(self, d, L, janela='0024', so_chuva=False):
        """GFS do dia d previsto L dias antes (rodada 00Z), composto como a K9A e o motor V1.5.
        janela '0024' = 00-24 UTC do dia (blocos de 6 h que terminam em h0+6..h0+24);
        janela '1212' = 12 UTC da véspera às 12 UTC do dia, na MESMA rodada (blocos que terminam em
        h0-6, h0, h0+6 e h0+12; exige L >= 2). Devolve (imagem, ok)."""
        ee = self.ee
        criacao = int(pd.Timestamp(d).value // 10 ** 6) - (L - 1) * DIA_MS
        h0 = 24 * (L - 1)
        dt = ee.Date(criacao)
        rod = (ee.ImageCollection(GFS).filterDate(dt, dt.advance(1, 'hour'))
               .filter(ee.Filter.eq('creation_time', criacao)))
        if janela == '1212':
            horas_chuva = [h0 - 6, h0, h0 + 6, h0 + 12]
        else:
            horas_chuva = [h0 + 6, h0 + 12, h0 + 18, h0 + 24]
        if min(horas_chuva) <= 0:
            raise ValueError('janela 12-12 na mesma rodada exige prazo >= 2')
        chuva_b = ee.ImageCollection(rod.filter(ee.Filter.inList('forecast_hours', horas_chuva))
                                     .distinct('forecast_hours'))

        def seguro(col, banda, redutor):
            vazia = ee.Image.constant(0).rename(banda).toFloat().updateMask(ee.Image.constant(0))
            return col.select(banda).map(lambda i: i.toFloat()).merge(ee.ImageCollection([vazia])) \
                .reduce(redutor).rename(banda)

        ch = chuva_b.map(lambda i: i.resample('bilinear'))
        pr = seguro(ch, 'total_precipitation_surface', ee.Reducer.sum()).max(0).rename('g_pr')
        if so_chuva:
            ok = chuva_b.size().eq(len(horas_chuva))
            vazia = ee.Image.constant(0).rename('g_pr').toFloat().updateMask(ee.Image.constant(0))
            return ee.Image(ee.Algorithms.If(ok, pr.toFloat(), vazia)), ok
        horas = [h for h in range(h0 + 1, h0 + 25) if h <= 120 or h % 3 == 0]
        bruta = ee.ImageCollection(rod.filter(ee.Filter.gt('forecast_hours', h0))
                                   .filter(ee.Filter.lte('forecast_hours', h0 + 24)).distinct('forecast_hours'))
        ok = bruta.size().eq(len(horas)).And(chuva_b.size().eq(len(horas_chuva)))
        b = bruta.map(lambda i: i.resample('bilinear'))

        def u2_de(img):
            return img.select('u_component_of_wind_10m_above_ground') \
                .hypot(img.select('v_component_of_wind_10m_above_ground')).multiply(0.748).rename('u2')

        cheia = ee.Image.cat([
            pr,
            seguro(b, 'temperature_2m_above_ground', ee.Reducer.max()).rename('g_tmax'),
            seguro(b, 'temperature_2m_above_ground', ee.Reducer.min()).rename('g_tmin'),
            seguro(b, 'relative_humidity_2m_above_ground', ee.Reducer.mean()).clamp(0, 100).rename('g_rh'),
            seguro(b.map(u2_de), 'u2', ee.Reducer.mean()).rename('g_u2'),
            seguro(ch, 'downward_shortwave_radiation_flux', ee.Reducer.mean()).multiply(0.0864).max(0)
            .rename('g_rs')]).toFloat()
        nomes = ['g_pr', 'g_tmax', 'g_tmin', 'g_rh', 'g_u2', 'g_rs']
        vazia = ee.Image.constant([0] * 6).rename(nomes).toFloat().updateMask(ee.Image.constant(0))
        return ee.Image(ee.Algorithms.If(ok, cheia, vazia)), ok

    def baixar_pontos(self, nome, itens, janela='0024', so_chuva=False, extra=None):
        """itens = [(dia, prazo)]. Devolve DataFrame ponto x dia x prazo com o_* e g_*."""
        ee = self.ee
        pts = self.pontos()

        def construir(lote):
            fcs = []
            for d, L in lote:
                g, ok = self.gfs_dia(d, L, janela=janela, so_chuva=so_chuva)
                img = ee.Image.cat([self.br_dia(d), g])
                if extra is not None:
                    img = img.addBands(extra(d))
                fcs.append(img.reduceRegions(collection=pts, reducer=ee.Reducer.first(), crs=CRS,
                                             crsTransform=TRANSFORM, tileScale=4)
                           .map(lambda f: ee.Feature(None, f.toDictionary()).set({'dia': d, 'L': L, 'ok': ok})))
            return ee.FeatureCollection(fcs).flatten()

        df = em_lotes(nome, itens, construir, 6)
        if len(df):
            num = [c for c in df.columns if c.startswith(('o_', 'g_', 'm_'))]
            df[num] = df[num].apply(pd.to_numeric, errors='coerce')
            df = df[df['ok'].astype(float) > 0]
        return df


# =========================================================================================
# PARTE 3. AS K
# =========================================================================================
def k1d(E, obt):
    ee = E.ee
    log('\n' + '=' * 100 + '\nK1d (corrigida): pixels A/B/C com o centro no Brasil e efeito de tirar B e C nas normais')
    cl, _, _ = E.classes(DIA_K1D)
    img = ee.Image.cat([cl['A'].rename('A'), cl['B'].rename('B'), cl['C'].rename('C')]).toFloat()
    # reduceRegion NÃO ponderado conta o pixel cujo CENTRO cai no polígono (01a, REGIAO_AMPLA_COORDS)
    dentro = E.rr(img, ee.Reducer.sum().unweighted(), 'K1d contagem no Brasil', geom=E.GEOM_BR)
    total = E.rr(img, ee.Reducer.sum().unweighted(), 'K1d contagem total')
    for k in 'ABC':
        obt[('K1d', f'pixels_{k}_centro_BR')] = round(dentro[k])
    obt[('K1d', 'pixels_C_centro_fora')] = round(total['C'] - dentro['C'])
    salvar(pd.DataFrame([{'classe': k, 'centro_no_Brasil': dentro[k], 'total_regiao': total[k]} for k in 'ABC']),
           'K1d_contagens.csv')
    log(f'   centro no Brasil: A {dentro["A"]:.0f} | B {dentro["B"]:.0f} | C {dentro["C"]:.0f}; '
        f'C fora: {total["C"] - dentro["C"]:.0f}')

    # área de B+C por estado (soma ponderada pela área do pixel e pela fração dentro do estado)
    area = ee.Image.pixelArea()
    sab_ok = cl['A'].Or(cl['B']).Or(cl['C'])
    a_img = ee.Image.cat([area.updateMask(sab_ok).rename('a_todos'),
                          area.updateMask(cl['B'].Or(cl['C'])).rename('a_BC')])
    feats = E.UF.map(lambda f: f.select(['ADM1_NAME'])).merge(
        ee.FeatureCollection([ee.Feature(E.GEOM_BR, {'ADM1_NAME': 'Brasil'})]))
    fa = gi(a_img.reduceRegions(collection=feats, reducer=ee.Reducer.sum(), crs=CRS, crsTransform=TRANSFORM,
                                tileScale=4), 'K1d área B+C por estado')
    area_uf = {f['properties']['ADM1_NAME']: 100 * f['properties'].get('a_BC', 0) / f['properties']['a_todos']
               for f in fa['features'] if f['properties'].get('a_todos')}
    siglas = {'Rio De Janeiro': 'RJ', 'Rio de Janeiro': 'RJ', 'Rio Grande Do Norte': 'RN',
              'Rio Grande do Norte': 'RN', 'Rio Grande Do Sul': 'RS', 'Rio Grande do Sul': 'RS',
              'Minas Gerais': 'MG'}
    for nome, pct in area_uf.items():
        if nome in siglas:
            obt[('K1d', f'area_BC_{siglas[nome]}_pct')] = pct
    salvar(pd.DataFrame(sorted(area_uf.items(), key=lambda x: -x[1]), columns=['estado', 'area_BC_pct']),
           'K1d_area_BC_por_estado.csv')

    # normais 1991-2020: médias por estado e mês com todos os pixels (A+B+C) e só com A
    linhas = []
    col = ee.ImageCollection(ASSET_NORMAIS)
    for mes in range(1, 13):
        n = ee.Image(col.filter(ee.Filter.eq('mes', mes)).first())
        bandas = [f'{v}_media' for v in VARS_NORMAIS]
        vals = n.select(bandas, list(VARS_NORMAIS))
        partes = []
        for grupo, m in (('todos', sab_ok), ('A', cl['A'])):
            v = vals.updateMask(m)
            tem = v.mask().gt(0)
            partes += [v.multiply(area).rename([f'{grupo}_vw_{x}' for x in VARS_NORMAIS]),
                       tem.multiply(area).updateMask(tem).rename([f'{grupo}_w_{x}' for x in VARS_NORMAIS]),
                       tem.selfMask().rename([f'{grupo}_n_{x}' for x in VARS_NORMAIS])]
        im = ee.Image.cat(partes).toFloat()
        red = ee.Reducer.sum().combine(ee.Reducer.count().unweighted(), sharedInputs=True)
        fc = gi(im.reduceRegions(collection=feats, reducer=red, crs=CRS, crsTransform=TRANSFORM, tileScale=4),
                f'K1d normais mês {mes}')
        for f in fc['features']:
            p = f['properties']
            for x in VARS_NORMAIS:
                linhas.append({'estado': p['ADM1_NAME'], 'mes': mes, 'var': x,
                               'todos_vw': p.get(f'todos_vw_{x}_sum', 0), 'todos_w': p.get(f'todos_w_{x}_sum', 0),
                               'todos_n': p.get(f'todos_n_{x}_count', 0), 'A_vw': p.get(f'A_vw_{x}_sum', 0),
                               'A_w': p.get(f'A_w_{x}_sum', 0), 'A_n': p.get(f'A_n_{x}_count', 0)})
    ef = efeito_normais(linhas)
    salvar(ef, 'K1d_efeito_normais_estado_mes.csv')
    r = resumo_efeito_normais(ef)
    for k, v in r.items():
        obt[('K1d', k)] = v
    log(f'   efeito nas normais: {json.dumps(r, ensure_ascii=False, default=str)}')


def k1a(E, obt):
    ee = E.ee
    log('\n' + '=' * 100 + '\nK1a: estabilidade das classes em 65 datas de julho')
    ref, _, _ = E.classes(DIA_REF_J1)
    est_ref = ee.Image(0).where(ref['A'].Or(ref['B']), 1).where(ref['C'], 3).where(ref['D'], 5)
    linhas = []
    for ano in ANOS_K1A:
        d = f'{ano}-{DIA_MES_K1A}'
        cl, _, _ = E.classes(d)
        est = ee.Image(0).where(cl['A'].Or(cl['B']), 1).where(cl['C'], 3).where(cl['D'], 5)
        img = ee.Image.cat([est.neq(est_ref).rename('estrutura'),
                            ref['B'].And(cl['A']).rename('B_igual')]).toFloat()
        n = E.rr(img, ee.Reducer.sum().unweighted(), f'K1a {d}')
        w = E.rr(img.select('B_igual'), ee.Reducer.sum(), f'K1a {d} ponderado', geom=E.GEOM_BR)
        linhas.append({'dia': d, 'estrutura_diferente': n['estrutura'], 'B_iguais_n': n['B_igual'],
                       'B_iguais': w['B_igual']})
    d = pd.DataFrame(linhas)
    salvar(d, 'K1a_datas.csv')
    r = resumo_k1a(linhas)
    for k, v in r.items():
        obt[('K1a', k)] = v
    log(f'   {json.dumps(r, ensure_ascii=False)}')


def k1c(E, obt):
    ee = E.ee
    log('\n' + '=' * 100 + '\nK1c: valores dos pixels B e C  [SUPOSIÇÃO nas datas]')
    dias = [f'{a}-{DIA_MES_K1A}' for a in ANOS_K1A] + DIAS_K1C_EXTRA
    ref, _, _ = E.classes(DIA_REF_J1)
    linhas, valores = [], []
    for d in dias:
        _, sab, br = E.classes(d)
        dif = sab.select('pr_mm').subtract(br.select('pr_mm')).updateMask(ref['B']).rename('dif')
        eto_c = sab.select('et_potencial').updateMask(ref['C']).rename('eto')
        r1 = E.rr(dif, ee.Reducer.toList(), f'K1c B {d}')        # ~300 valores por dia
        r2 = E.rr(eto_c, ee.Reducer.max(), f'K1c C {d}')
        v = np.array(r1.get('dif') or [], dtype=float)
        valores.append(v)
        linhas.append({'dia': d, 'B_n': len(v), 'B_p5': np.percentile(v, 5) if len(v) else np.nan,
                       'B_p95': np.percentile(v, 95) if len(v) else np.nan, 'C_eto_max': r2.get('eto')})
    df = pd.DataFrame(linhas)
    salvar(df, 'K1c_datas.csv')
    # [SUPOSIÇÃO] p5 e p95 de TODOS os pixel-dias juntos (a K1c não diz se era de um dia ou de todos; os
    # percentis de cada dia ficam no CSV)
    todos = np.concatenate(valores) if valores else np.array([])
    obt[('K1c', 'B_dif_pr_p5_mm')] = float(np.percentile(todos, 5)) if len(todos) else float('nan')
    obt[('K1c', 'B_dif_pr_p95_mm')] = float(np.percentile(todos, 95)) if len(todos) else float('nan')
    obt[('K1c', 'C_ETo_max_mm')] = float(np.nanmax(df['C_eto_max'].astype(float)))


def k6(E, obt):
    ee = E.ee
    log('\n' + '=' * 100 + '\nK6: escoamento anual maior que a precipitação anual (valor gravado, sem a leitura)')
    area = ee.Image.pixelArea()
    linhas = []
    for ano in ANOS_K6:
        ini, fim = f'{ano}-01-01', f'{ano + 1}-01-01'
        s = (ee.ImageCollection(ASSET_SAB).filterDate(ini, fim).map(E.padronizar)
             .select(['pr_mm', 'runoff_sup_mm', 'runoff_sub_mm']).sum())
        e = (ee.ImageCollection(ERA5_MES).filterDate(ini, fim)
             .select(['total_precipitation_sum', 'surface_runoff_sum', 'sub_surface_runoff_sum']).sum()
             .multiply(1000).rename(['pr_mm', 'runoff_sup_mm', 'runoff_sub_mm']))
        for fonte, img in (('SAB', s), ('ERA5', e)):
            tot = img.select('runoff_sup_mm').add(img.select('runoff_sub_mm'))
            pr = img.select('pr_mm')
            leit = {'sup': img.select('runoff_sup_mm'), 'sub': img.select('runoff_sub_mm'), 'total': tot}
            bandas = []
            for k, r in leit.items():
                bandas += [r.gt(pr).rename(f'gt_{k}'), r.multiply(area).rename(f'q_{k}')]
            bandas += [pr.multiply(area).rename('p'), pr.mask().gt(0).rename('n')]
            im = ee.Image.cat(bandas).updateMask(pr.mask()).toFloat()
            n = E.rr(im.select([f'gt_{k}' for k in leit] + ['n']), ee.Reducer.sum().unweighted(),
                     f'K6 {fonte} {ano} contagem', geom=E.GEOM_BR)
            q = E.rr(im.select([f'q_{k}' for k in leit] + ['p']), ee.Reducer.sum(), f'K6 {fonte} {ano} área',
                     geom=E.GEOM_BR)
            for k in leit:
                linhas.append({'ano': ano, 'fonte': fonte, 'leitura': k,
                               'pct_pixels': 100 * n[f'gt_{k}'] / n['n'] if n['n'] else float('nan'),
                               'razao_pct': 100 * q[f'q_{k}'] / q['p'] if q['p'] else float('nan')})
        if ano % 10 == 0:
            log(f'   … {ano}')
    d = pd.DataFrame(linhas)
    salvar(d, 'K6_anos.csv')
    r = resumo_k6(d)
    # a leitura que entra na tabela é a 'total' [SUPOSIÇÃO]; as outras ficam no CSV e no log
    for k, v in r.items():
        leitura, chave = k.split(':')
        if leitura == 'total':
            obt[('K6', chave)] = v
    log(f'   {json.dumps(r, ensure_ascii=False, default=str)}')
    salvar(pd.DataFrame([{'leitura_numero': k, 'valor': v} for k, v in r.items()]), 'K6_resumo_por_leitura.csv')


def k4(E, obt):
    ee = E.ee
    log('\n' + '=' * 100 + '\nK4: completude e atraso das rodadas 00Z do GFS (hora de ingestão no Earth Engine)')
    linhas = []
    for nome, (ini, fim) in K4_JANELAS.items():
        for d in pd.date_range(ini, fim):
            criacao = int(d.value // 10 ** 6)
            col = ee.ImageCollection(GFS).filterDate(ee.Date(criacao), ee.Date(criacao).advance(1, 'hour')) \
                .filter(ee.Filter.eq('creation_time', criacao))
            info = gi(ee.Dictionary({'horas': col.aggregate_array('forecast_hours'),
                                     'versoes': col.aggregate_array('system:version')}), f'K4 {d:%Y-%m-%d}')
            horas = set(int(h) for h in info['horas'])
            completa = set(K4_HORAS_ESPERADAS) <= horas
            atraso = atraso_rodada(criacao, [int(v) for v in info['versoes']])
            linhas.append({'janela': nome, 'rodada': f'{d:%Y-%m-%d} 00Z', 'n_imagens': len(info['horas']),
                           'completa': completa, 'atraso_h': atraso,
                           'pronta_brasilia': hora_brasilia(criacao, atraso) if np.isfinite(atraso) else ''})
    df = pd.DataFrame(linhas)
    salvar(df, 'K4_rodadas.csv')
    tabela(df, 'K4 por rodada:')
    j = df[df['janela'] == list(K4_JANELAS)[0]]
    obt[('K4', 'pct_rodadas_completas')] = 100 * float(j['completa'].mean())
    obt[('K4', 'atraso_mediano_h')] = float(j['atraso_h'].median())
    obt[('K4', 'atraso_max_h')] = float(j['atraso_h'].max())


def _dados_prazo1(E):
    """Download do prazo 1 nos 300 pontos, todos os dias dos blocos v13 a v16 (K2 e K5), com as médias da
    matriz V1 do mês do dia nos pontos (K5)."""
    ee = E.ee
    itens = []
    for x in pd.date_range(BLOCOS_GFS[-1][1], BLOCOS_GFS[0][2]):
        if bloco_da_rodada(x.strftime('%Y-%m-%d')):
            itens.append((x.strftime('%Y-%m-%d'), 1))

    def matriz(d):
        m = ee.Image(f'{ASSET_MATRIZ_V1}/Matriz_GFS_{pd.Timestamp(d).month:02d}')
        return m.select(['pr_m_sicsb', 'pr_m_gfs'], ['m_pr_o', 'm_pr_g'])

    return E.baixar_pontos('K1K7_prazo1', itens, extra=matriz)


def k2(E, obt, dados=None):
    log('\n' + '=' * 100 + '\nK2: erro do GFS por versão (prazo 1, Brasil, controlando o mês, HAC)')
    df = dados if dados is not None else _dados_prazo1(E)
    df = df.copy()
    df['versao'] = df['dia'].map(bloco_da_rodada)
    df['data'] = pd.to_datetime(df['dia'])
    linhas = []
    resultados = {}
    for conjunto, versoes in (('v14-v16', K2_VERSOES), ('v13-v16', ['v13'] + K2_VERSOES)):
        sub = df[df['versao'].isin(versoes)]
        for v in K2_VARS:
            diario = sub.groupby(['data', 'versao']).agg(g=(f'g_{v}', 'mean'), o=(f'o_{v}', 'mean')).reset_index()
            diario = diario.sort_values('data')
            diario['erro'] = diario['g'] - diario['o']
            diario['mes'] = diario['data'].dt.month
            w = wald_versao(diario)
            g16 = diario[diario['versao'] == 'v16']['g'].mean()
            lin = {'conjunto': conjunto, 'var': v, 'chi2': w['chi2'], 'gl': w['gl'], 'p': w['p'], 'lags_HAC': w['lags'],
                   'n_dias': w['n'], **{f'coef_{k}': c for k, c in w['coef'].items()},
                   **{f'pct_{k}': 100 * c / g16 for k, c in w['coef'].items()}}
            linhas.append(lin)
            resultados[(conjunto, v)] = lin
    t = pd.DataFrame(linhas)
    salvar(t, 'K2_versoes.csv')
    tabela(t.round(4), 'K2 (coef = erro da versão menos o erro do v16, controlando o mês):')
    r = resultados
    obt[('K2', 'chi2_versao_pr')] = r[('v14-v16', 'pr')]['chi2']
    obt[('K2', 'gl_chi2')] = r[('v14-v16', 'pr')]['gl']
    obt[('K2', 'p_versao_pr')] = r[('v14-v16', 'pr')]['p']
    pcts = [r[('v14-v16', 'pr')].get(f'pct_{k}') for k in ('v14', 'v15')]
    obt[('K2', 'pr_antigas_pct_maior')] = (min(pcts), max(pcts))
    for v, chave in (('rh', 'rh_antigas_pontos'), ('rs', 'rs_antigas_MJ'), ('tmin', 'tmin_antigas_C'),
                     ('tmax', 'tmax_antigas_C')):
        cs = [r[('v14-v16', v)].get(f'coef_{k}') for k in ('v14', 'v15')]
        obt[('K2', chave)] = float(np.mean(cs))      # [SUPOSIÇÃO] o roteiro dá um número só para as duas
    return df


def k5(E, obt, dados=None):
    log('\n' + '=' * 100 + '\nK5: correção da precipitação da previsão na seca  [SUPOSIÇÃO: jun-set, prazo 1, v16]')
    df = dados if dados is not None else _dados_prazo1(E)
    df = df.copy()
    df['versao'] = df['dia'].map(bloco_da_rodada)
    df['mes'] = pd.to_datetime(df['dia']).dt.month
    s = df[(df['versao'] == 'v16') & df['mes'].isin(K5_MESES_SECA)].dropna(
        subset=['g_pr', 'o_pr', 'm_pr_o', 'm_pr_g']).copy()
    s['V10'] = s['g_pr'] * fator_v10(s['m_pr_o'], s['m_pr_g'])
    s['V15'] = s['g_pr'] * fator_v15(s['m_pr_o'], s['m_pr_g'])
    res = []
    for nome, col in (('bruto', 'g_pr'), ('V1.0-V1.4', 'V10'), ('V1.5', 'V15')):
        res.append({'regra': nome, **metricas_chuva(s[col], s['o_pr'])})
    t = pd.DataFrame(res).set_index('regra')
    salvar(t, 'K5_regras.csv', index=True)
    tabela(t.round(4), f'K5 ({len(s):,} pares):')
    ic = {}
    for base in ('g_pr', 'V10'):
        v, lo, hi = bootstrap_por_dia(s, 'dia', lambda x, b=base: ets(x['V15'], x['o_pr'], 1.0) -
                                      ets(x[b], x['o_pr'], 1.0))
        ic[base] = (v, lo, hi)
    salvar(pd.DataFrame([{'comparacao': f'V1.5 - {b}', 'dif_ETS1': v, 'IC95_lo': lo, 'IC95_hi': hi}
                         for b, (v, lo, hi) in ic.items()]), 'K5_ETS_bootstrap.csv')
    obt[('K5', 'n_pares')] = len(s)
    # [SUPOSIÇÃO] o "antes" de 0,64 é o GFS bruto (o roteiro diz "recupera o volume" e "o menor erro sem calibrar")
    obt[('K5', 'volume_antes')] = t.loc['bruto', 'volume']
    obt[('K5', 'volume_V15')] = t.loc['V1.5', 'volume']
    obt[('K5', 'dif_ETS_V15')] = ic['g_pr'][0]
    obt[('K5', 'dif_MAE_V15_mm')] = t.loc['V1.5', 'MAE'] - t.loc['bruto', 'MAE']
    log(f'   V1.5 - bruto: ETS {ic["g_pr"][0]:+.3f} (IC {ic["g_pr"][1]:+.3f} a {ic["g_pr"][2]:+.3f})')


def k3a(E, obt):
    log('\n' + '=' * 100 + f'\nK3a: erro por prazo dentro de cada faixa ({K3A_N_DIAS} dias pareados)  [SUPOSIÇÃO nos dias]')
    dias = pd.to_datetime(np.linspace(pd.Timestamp(K3A_INICIO).value, pd.Timestamp(K3A_FIM).value,
                                      K3A_N_DIAS)).normalize().strftime('%Y-%m-%d').tolist()
    itens = [(d, L) for d in dias for L in range(1, 16)]
    df = E.baixar_pontos('K1K7_K3a', itens)
    df['dia'] = df['dia'].astype(str)
    linhas = []
    for v in ('pr', 'rs', 'tmax', 'tmin', 'rh', 'u2'):
        df[f'ae_{v}'] = (df[f'g_{v}'] - df[f'o_{v}']).abs()
        mat = df.pivot_table(index='dia', columns='L', values=f'ae_{v}', aggfunc='mean')
        # só os dias com os 15 prazos (pareados)
        mat = mat.dropna()
        for fx, prazos in FAIXAS.items():
            if len(prazos) < 2:
                continue
            c2, gl, p = friedman(mat[prazos].values)
            linhas.append({'var': v, 'faixa': fx, 'teste': 'Friedman', 'estatistica': c2, 'gl': gl, 'p': p,
                           'n_dias': len(mat)})
        p12 = wilcoxon_pareado(mat[1].values, mat[2].values)
        linhas.append({'var': v, 'faixa': '1x2', 'teste': 'Wilcoxon', 'estatistica': float('nan'), 'gl': 0,
                       'p': p12, 'n_dias': len(mat)})
        # média da faixa x 1 dia representativo: correção da média (aditiva; razão na chuva, radiação e vento)
        # estimada nos dias pares e testada nos ímpares, por ponto e faixa. [SUPOSIÇÃO] desenho da comparação.
        ordem = {d: i for i, d in enumerate(sorted(df['dia'].unique()))}
        df['par'] = df['dia'].map(ordem) % 2 == 0
        mult = v in ('pr', 'rs', 'u2')
        for fx, rep in REPRESENTATIVO.items():
            prazos = FAIXAS[fx]
            sub = df[df['L'].isin(prazos)]
            tr, te = sub[sub['par']], sub[~sub['par']]
            out = {}
            for nome, base in (('media_faixa', tr), ('dia_representativo', tr[tr['L'] == rep])):
                g = base.groupby('pid').agg(mg=(f'g_{v}', 'mean'), mo=(f'o_{v}', 'mean'))
                t2 = te.join(g, on='pid')
                if mult:
                    corr = t2[f'g_{v}'] * (t2['mo'] / t2['mg'].where(t2['mg'] > 1e-3)).clip(upper=FATOR_MAX)
                else:
                    corr = t2[f'g_{v}'] + (t2['mo'] - t2['mg'])
                out[nome] = float((corr - t2[f'o_{v}']).abs().mean())
            linhas.append({'var': v, 'faixa': fx, 'teste': 'MAE media_faixa x dia_representativo',
                           'estatistica': out['media_faixa'] - out['dia_representativo'], 'gl': 0, 'p': float('nan'),
                           'n_dias': len(mat), **{f'MAE_{k}': x for k, x in out.items()}})
    t = pd.DataFrame(linhas)
    salvar(t, 'K3a_testes.csv')
    tabela(t.round(5), 'K3a:')
    f = t[(t['teste'] == 'Friedman') & (t['faixa'] == '2-5')].set_index('var')
    obt[('K3a', 'n_dias')] = int(f['n_dias'].iloc[0]) if len(f) else 0
    obt[('K3a', 'friedman_pr_2a5')] = float(f.loc['pr', 'estatistica'])
    obt[('K3a', 'friedman_rs_2a5')] = float(f.loc['rs', 'estatistica'])
    w = t[(t['teste'] == 'Wilcoxon')].set_index('var')
    obt[('K3a', 'wilcoxon_L1_L2_p')] = float(w['p'].max())    # o mais fraco das 6 variáveis [SUPOSIÇÃO]


def k3b(E, obt):
    log('\n' + '=' * 100 + '\nK3b: janela da precipitação do GFS, 00-24 UTC x 12-12 UTC, mesma rodada')
    itens = [(x.strftime('%Y-%m-%d'), L) for x in pd.date_range(K3B_INICIO, K3B_FIM) for L in K3B_PRAZOS]
    a = E.baixar_pontos('K1K7_K3b_0024', itens, janela='0024', so_chuva=True)
    b = E.baixar_pontos('K1K7_K3b_1212', itens, janela='1212', so_chuva=True)
    m = a[['pid', 'dia', 'L', 'o_pr', 'g_pr']].merge(b[['pid', 'dia', 'L', 'g_pr']], on=['pid', 'dia', 'L'],
                                                       suffixes=('_0024', '_1212')).dropna()
    res = {}
    for nome, f in (('spearman', lambda x, c: spearman(x[c], x['o_pr'])),
                    ('ETS1', lambda x, c: ets(x[c], x['o_pr'], 1.0)),
                    ('ETS10', lambda x, c: ets(x[c], x['o_pr'], 10.0))):
        v, lo, hi = bootstrap_por_dia(m, 'dia', lambda x, f=f: f(x, 'g_pr_1212') - f(x, 'g_pr_0024'))
        res[nome] = {'0024': f(m, 'g_pr_0024'), '1212': f(m, 'g_pr_1212'), 'dif': v, 'IC95_lo': lo, 'IC95_hi': hi}
    t = pd.DataFrame(res).T
    salvar(t, 'K3b_janelas.csv', index=True)
    tabela(t.round(4), f'K3b ({len(m):,} pares):')
    obt[('K3b', 'n_pares')] = len(m)
    obt[('K3b', 'spearman_0024')] = res['spearman']['0024']
    obt[('K3b', 'spearman_1212')] = res['spearman']['1212']
    obt[('K3b', 'dif_spearman')] = res['spearman']['dif']
    obt[('K3b', 'ETS1_0024')] = res['ETS1']['0024']
    obt[('K3b', 'ETS1_1212')] = res['ETS1']['1212']
    obt[('K3b', 'dif_ETS1')] = res['ETS1']['dif']


def k7(E, obt):
    ee = E.ee
    log('\n' + '=' * 100 + '\nK7: temperatura máxima do GFS corrigida pela matriz V1 x BR-DWGD (set-nov/2025)')
    dias = [x.strftime('%Y-%m-%d') for x in pd.date_range(K7_INICIO, K7_FIM, freq=f'{K7_PASSO}D')]
    linhas = []
    area = ee.Image.pixelArea()
    for L in K7_PRAZOS:
        for d in dias:
            g, ok = E.gfs_dia(d, L)
            br = E.br_dia(d)
            m = ee.Image(f'{ASSET_MATRIZ_V1}/Matriz_GFS_{pd.Timestamp(d).month:02d}')
            tx = g.select('g_tmax').add(m.select('Tmax_m_sicsb').subtract(m.select('Tmax_m_gfs')))
            tn = g.select('g_tmin').add(m.select('Tmin_m_sicsb').subtract(m.select('Tmin_m_gfs')))
            med = tx.add(tn).divide(2)
            tx = med.add(tx.subtract(tn).max(AMPLITUDE_MIN_C).divide(2))
            o = br.select('o_tmax')
            valido = o.mask().And(tx.mask()).And(E.MASC_BR)
            img = ee.Image.cat([tx.rename('p'), o.rename('o'), tx.subtract(o).rename('e'),
                                tx.gt(40).multiply(area).rename('p40'), o.gt(40).multiply(area).rename('o40')]
                               ).updateMask(valido)
            r = E.rr(img.select(['p', 'o']), ee.Reducer.max(), f'K7 L{L} {d} máximo', geom=E.GEOM_BR)
            r2 = E.rr(img.select(['e']), ee.Reducer.mean(), f'K7 L{L} {d} viés', geom=E.GEOM_BR)
            r3 = E.rr(img.select(['p40', 'o40']), ee.Reducer.sum(), f'K7 L{L} {d} área 40', geom=E.GEOM_BR)
            linhas.append({'L': L, 'dia': d, 'ok': gi(ok, 'ok'), 'max_prev': r.get('p'), 'max_obs': r.get('o'),
                           'vies_medio': r2.get('e'), 'area40_prev': r3.get('p40'), 'area40_obs': r3.get('o40')})
    df = pd.DataFrame(linhas)
    salvar(df, 'K7_dias.csv')
    res = []
    for L in K7_PRAZOS:
        s = df[(df['L'] == L) & df['ok'].astype(bool)].dropna(subset=['max_prev', 'max_obs', 'vies_medio'])
        mv, glv, pv = t_uma_amostra(s['vies_medio'])
        dm, glm, pm = t_pareado(s['max_prev'], s['max_obs'])
        razao = s['area40_prev'].sum() / s['area40_obs'].sum() if s['area40_obs'].sum() else float('nan')
        res.append({'L': L, 'n_dias': len(s), 'vies_medio_C': mv, 'p_vies': pv, 'dif_max_nacional_C': dm, 'gl': glm,
                    'p_max': pm, 'razao_area_40C': razao})
    t = pd.DataFrame(res).set_index('L')
    salvar(t, 'K7_resumo.csv', index=True)
    tabela(t.round(4), 'K7:')
    obt[('K7', 'n_dias')] = int(t['n_dias'].min())
    obt[('K7', 'p_vies_medio_L8')] = float(t.loc[8, 'p_vies'])
    obt[('K7', 'p_vies_medio_L13')] = float(t.loc[13, 'p_vies'])
    obt[('K7', 'dif_max_nacional_L8_C')] = float(t.loc[8, 'dif_max_nacional_C'])
    obt[('K7', 'dif_max_nacional_L13_C')] = float(t.loc[13, 'dif_max_nacional_C'])
    obt[('K7', 'p_max_nacional')] = float(t['p_max'].max())
    a = df[df['ok'].astype(bool)]
    obt[('K7', 'razao_area_40C')] = (a['area40_prev'].sum() / a['area40_obs'].sum()
                                     if a['area40_obs'].sum() else float('nan'))


# =========================================================================================
# PARTE 4. EXECUÇÃO
# =========================================================================================
def principal():
    global LOG
    import ee
    if not ee_e_de_verdade(ee):
        raise RuntimeError('O módulo `ee` desta sessão não é o Earth Engine (simulador?). Reinicie a sessão.')
    os.makedirs(PASTA, exist_ok=True)
    os.makedirs(CACHE, exist_ok=True)
    LOG = os.path.join(PASTA, 'LOG_K1_K7.txt')
    T0 = time.time()
    log('=' * 100)
    log(f'{VERSAO}: RECONSTRUÇÃO das auditorias K de 20/10/2026 (somente leitura) | {AGORA:%Y-%m-%d %H:%M} (BRT)')
    log('⚠️ NÃO é o código original (perdido). Veja o cabeçalho e validacoes/K1_K7_REPLICACAO.md.')
    log(f'   partes: {PARTES}')
    log('=' * 100)
    try:
        ee.Initialize(project=PROJETO)
    except Exception:
        ee.Authenticate()
        ee.Initialize(project=PROJETO)

    def _bloqueado(*a, **k):
        raise RuntimeError('K1-K7 é somente leitura: escrita bloqueada')
    for n in ('createAsset', 'deleteAsset', 'renameAsset', 'copyAsset', 'updateAsset', 'setAssetAcl',
              'setAssetProperties', 'createFolder', 'startProcessing', 'exportImage', 'exportTable',
              'startIngestion', 'cancelTask'):
        if hasattr(ee.data, n):
            setattr(ee.data, n, _bloqueado)
    ee.batch.Task.start = _bloqueado
    log('🔒 Trava de somente leitura ativa.\n')

    E = EE(ee)
    obt = {}
    falhas = {}
    dados_p1 = None
    funcs = {'K1d': k1d, 'K1a': k1a, 'K1c': k1c, 'K6': k6, 'K4': k4, 'K3a': k3a, 'K3b': k3b, 'K7': k7}
    for parte in PARTES:
        t0 = time.time()
        try:
            if parte in ('K2', 'K5'):
                if dados_p1 is None:
                    dados_p1 = _dados_prazo1(E)
                (k2 if parte == 'K2' else k5)(E, obt, dados_p1)
            else:
                funcs[parte](E, obt)
            log(f'   ✅ {parte} em {(time.time() - t0) / 60:.1f} min')
        except Exception as e:
            falhas[parte] = f'{type(e).__name__}: {str(e)[:300]}'
            log(f'   ❌ {parte} quebrou: {falhas[parte]}')
            log(traceback.format_exc())
        comp = tabela_esperado_obtido(obt)
        salvar(comp, 'K1_K7_esperado_x_obtido.csv')
    comp = tabela_esperado_obtido(obt)
    tabela(comp, 'ESPERADO (roteiro de 20/10/2026) x OBTIDO (reconstrução):')
    resumo = comp.groupby(['K', 'bate']).size().unstack(fill_value=0)
    tabela(resumo, 'Quantos números de cada K reproduzem:')
    with open(os.path.join(PASTA, 'K1_K7_falhas.json'), 'w', encoding='utf-8') as f:
        json.dump(falhas, f, ensure_ascii=False, indent=1)
    log(f'\nTempo: {(time.time() - T0) / 60:.0f} min. Nada foi gravado no Earth Engine (trava de somente leitura).')
    if not os.environ.get('K1K7_SAIDA'):
        z = shutil.make_archive(PASTA, 'zip', PASTA)
        log(f'📦 {z}')
        try:
            from google.colab import files
            files.download(z)
        except Exception:
            pass
    return 1 if falhas else 0


if __name__ == '__main__':
    codigo = principal()
    if os.environ.get('K1K7_SAIDA'):
        sys.exit(codigo)
