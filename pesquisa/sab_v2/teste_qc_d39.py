# [16/12/2026] Teste sintético do controle de qualidade (QC) da emenda 3 do D39, pela IT-1.
# Escrito ANTES do código do QC (regra 5 do CLAUDE.md; D39 l.4 e l.232-233; IT-1 em (P19),
# pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md l.466-472, escolha do responsável na l.472).
# O teste é o "oráculo": cada caso traz dados plantados pequenos e a saída esperada ESCRITA À MÃO a partir do texto do
# RASCUNHO_EMENDA3_D39.md com as escolhas do responsável; nenhuma saída esperada é calculada por código igual ao do QC.
# SEM Earth Engine, sem rede, sem dado real, sem gravar nada. Só a biblioteca padrão do Python.
#
# Autorização: "pode" do responsável de 16/12/2026, 19:13:48 UTC (16h13 de Brasília): escrever, num commit só no
# validacoes-2, este teste (IT-1) e o módulo pesquisa/sab_v2/qc_d39.py só com a função qc(diario, cadastro, regras)
# vazia, que levanta NotImplementedError; revisão do decisor-sab caso a caso antes do commit. O mesmo "pode" diz que
# NÃO roda o teste, não escreve o código do QC, não grava no protocolo, não dispara a fila nem vai ao Earth Engine.
# RODAR ESTE TESTE PEDE "PODE" PRÓPRIO DO RESPONSÁVEL. A primeira rodada é contra a função vazia (IT-1, item (c)):
# todos os casos falham com NotImplementedError, e essa rodada fica registrada.
#
# Rodar (só com "pode"): python3 pesquisa/sab_v2/teste_qc_d39.py
# Sai com código 0 só se todos os casos passarem; com código 1 se algum falhar (inclusive por NotImplementedError).
#
# ------------------------------------------------------------------------------------------------ formato (leitura)
# A IT-1 (l.467) fixa as colunas, não o tipo do contêiner nem a grafia das chaves. Leitura declarada deste teste (⚠ no
# MAPA.md, vai ao responsável):
#   diario   = lista de dicionários, um por estação × dia × variável, com as chaves
#              'estação', 'rede', 'data' (datetime.date), 'variável' (nome do dicionário do SAB), 'valor' (float),
#              'status_ana' (inteiro; None fora da ANA convencional), 'horas_com_dado' (inteiro; None nas séries
#              diárias por natureza, como as convencionais). Dia AUSENTE no arquivo da fonte = sem linha no diario.
#   cadastro = lista de dicionários com 'estação', 'rede', 'latitude', 'longitude', 'altitude', 'UF', 'região',
#              'trocas_de_metadado' (lista de (data, descrição); vazia em todos os casos daqui) e, [19/12/2026] pela
#              escolha GQ-1 de 17/12 (item (ag) do RASCUNHO_LIMITES_S3_D39.md), 'guardada' (bool: True = estação da rede
#              guardada; escrita à mão em cada caso, False nos 47 casos de antes e nas estações dos 5 novos que não a pedem; em produção
#              viria da rede_guardada(), antes de qc(); este teste não chama a rede_guardada()).
#   regras   = o dicionário REGRAS abaixo, com cada número escrito por extenso e a linha do rascunho ao lado.
#   saída    = lista de dicionários (ou tabela com .to_dict('records')) com 'estação', 'variável', 'data_inicial',
#              'data_final', 'teste', 'ação' ("reprovado", "verificação", "sem dado" ou "aviso"), 'código' (do
#              REPROVADOS.csv, D39 l.91-92), 'marcado_por'.
# Como o teste compara (para não depender de como o código agrupa as linhas):
#   - cada linha da saída é aberta em dias (de data_inicial a data_final); compara-se o conjunto de marcas
#     (estação, variável, dia, ação);
#   - "reprovado", "verificação" e "sem dado": o conjunto obtido tem de ser IGUAL ao esperado (nada a mais, nada a
#     menos), fora das janelas 'ignorar' declaradas no caso;
#   - 'código' só é comparado onde o texto o fixa (faixa, linha reta, vizinhas, homogeneidade, duplicata); onde não
#     fixa (consistência interna, zeros falsos, status da ANA, horas do dia, marca de verificação), fica QUALQUER;
#   - "aviso": só se confere que os avisos esperados ("não verificado" da VV-1) existem, e, onde o caso diz, que não
#     existem; o texto do aviso e a coluna 'teste' não são comparados (a IT-1 não fixa o vocabulário);
#   - 'marcado_por' só é conferido como preenchido nos casos da VV-1 em que o valor marcado é reprovado (P4, l.399);
#   - a ordem das linhas da saída ("na ordem do (P3)", l.467) NÃO é conferida (⚠ no MAPA.md);
#   - a entrada não pode ser alterada pela função.
#
# ------------------------------------------------------------------------------------------------ fora deste teste
# Pontos escolhidos sem efeito verificável na saída de qc(), ou que dependem de entrada que a IT-1 não dá a qc():
#   - §1 item 9 e §2b.2 item 1 (coordenada a ≤ 50 km do Brasil; D39 l.57): a máscara ou a divisa não estão na entrada.
#   - escolhas 1 e 2 (janela do dia e deslocamento por estação, l.41-44), §3 e (P10) DS-1 (l.443-450): o diario já
#     chega na janela do dia (IT-1, l.467); a correção do deslocamento muda o dado e não cabe numa tabela de marcas; a
#     semente da SE-1 ainda não está fixada (rascunho dos limites l.245). ⚠ no MAPA.md.
#   - escolha 3 e §2 (fonte original dos 3 pares), DA5-1 (l.336): o cadastro da IT-1 não tem a operadora. ⚠
#   - DA6-1 (l.342): o diario traz a velocidade do vento a 2 m; a velocidade medida não está na entrada. ⚠
#   - (P11) TR-1 (l.452-457): o passo de resolução da ficha da fonte não está na entrada. ⚠
#   - DA4-1 (l.328) e §9 (tamanho mínimo): o texto não fixa a ação nem o código da estação que não atinge o mínimo. ⚠
#   - escolha 15, §9 e (Q17) AV-1 e AZ-1 (l.532): o SRTM 30 m no ponto não está na entrada; as ilhas são da grade.
#   - escolhas 16 e 17 (definição da umidade relativa do ar e do vento, l.58-59): agregação antes do QC.
#   - escolha 7, segunda parte (sensibilidade com os status 1 e 2): é outra rodada, não uma marca.
#   - VB-1 (l.358), parte da codificação (contagem de cortes acima de 1.310,68 mm): é da gravação; a parte da faixa
#     (valor entre 1.310,68 mm e 1.828,8 mm vai para verificação) está no caso F-P.
#   - (Q6) BP-1 (l.514): pixel da estação de teste, da validação da grade, não do QC.
#   - seções "Geometria e entrega a 0,05°" e "Holm e blocos no nível do pixel" (H2, B3, PP1, l.239-241): grade e
#     validação, não QC.
#   - 4d-1 (l.283): marcação de texto no rascunho.
#   - (P13) a (P18) e (Q7) a (Q16): estão no RASCUNHO_LIMITES_S3_D39.md (grade, interpolação, rede guardada).
#     [19/12/2026, GQ-1/RG-11/HG-1: a RG-11 e a HG-1 DENTRO de qc() agora têm os casos GQ1-a a GQ1-e (abaixo). Seguem
#     FORA deste teste: (i) o passo que preenche 'guardada' a partir da rede_guardada() antes de qc() (a função está
#     vazia e é do teste dos limites); (ii) a RG-11 no Angström (§1) e na conversão do vento (§2), que não estão em
#     qc(); (iii) o sorteio da rede guardada e a semente própria dela (SE-1; ainda não escrita).]
#   - (Q18) ZR-1 (mês de 0 mm fora da série), MQ-1 nas bordas de 12 × 14 meses, SN-1 e EF-1 nas bordas de α = 0,01:
#     dependem do sorteio e de contas que não se decidem à mão; entram só pelo caso de efeito grande (HG-1) e de efeito
#     nulo por regra (HG-2), como pede a nota da l.560 ("os casos com degrau grande ou nulo dão o mesmo resultado com
#     qualquer semente").
#
# Grupo condicional (⚠ no MAPA.md): casos DUP-1 a DUP-5, das duplicatas dentro da mesma fonte (DF-1, l.367; OC-1,
# l.506; §1, l.94-110; 2B e DA2-1, l.302 e l.316). A IT-1 e a OT-1 põem o QC "depois das etapas do §2b.2 (coordenada,
# duplicatas e janela do dia)" (l.392) e não dizem se as duplicatas ficam dentro de qc(); este teste supõe que sim,
# porque a saída da IT-1 tem o código "duplicata". Se o responsável decidir que não, esses 5 casos saem do teste.
# [Nota de 17/12/2026: pela LD-1 (Q19) e pela RT-1 (Q20), escolhas do responsável de 16/12 23:35:19 UTC e 17/12
# 01:43:12 UTC, os casos DUP-1 a DUP-5 saíram deste teste e foram para pesquisa/sab_v2/teste_duplicatas_d39.py, com
# a mesma saída esperada; este teste fica com 47 casos.]
# [Nota de 19/12/2026, "pode" do responsável de 19/12/2026: acrescentados, pela escolha GQ-1 de 17/12/2026 ~03h51 de
# Brasília (06:51:21 UTC) (RASCUNHO_LIMITES_S3_D39.md, item (ag)), os casos GQ1-a a GQ1-e (RG-11, l.239, e HG-1, l.253);
# este teste fica com 52 casos (não são os 52 da rodada de D39 l.555, que tinha os DUP-1 a DUP-5 e não os GQ1). Os 47 de antes não mudaram de saída esperada; só ganharam 'guardada': False no cadastro.
# O protocolo (emenda 3 gravada, D39 l.549) ainda lista o cadastro da IT-1 sem 'guardada', e cita o SHA-256 do teste
# de 17/12 (l.558-559): a correção fica para a emenda dos limites. A assinatura qc(diario, cadastro, regras) não muda.
# Nenhuma semente verdadeira foi escrita (a da rede guardada não existe; a do bootstrap do D39 é 20261217 e não está aqui).]
import calendar
import copy
import math
import os
import random
import sys
from datetime import date, datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

# Semente SÓ DE TESTE. Não é nenhuma das sementes da SE-1 (rascunho dos limites l.245: as duas do D39 serão inteiros de
# 8 dígitos AAAAMMDD, escritos no "pode" que gravar a emenda; esta tem 9 dígitos e não pode coincidir com elas), nem
# nenhuma das já usadas no projeto (lista da nota de 15/12 na l.245 do rascunho dos limites: 20261020, 20261125,
# 20261130, 20261201, 20261204, 20261205, 20261206, 20261208, 20261209, 20261211, 20261212, 20261215 e as de outro
# formato (0, 1, 2, 3, 4, 5, 7, 9, 11, 14, 17, 21 a 26, 34, 36, 42), 1961 e 2026). Conferida em 16/12/2026: não aparece em nenhum arquivo do validacoes-2 nem no histórico
# do git (git grep -F e git log --all -S). Vai em REGRAS['semente'] para os sorteios do QC (Monte Carlo do SNHT da
# SN-1, l.553; bootstrap), só nesta rodada sintética. Os casos só esperam o que não depende dela.
SEMENTE_TESTE = 739120461

# ------------------------------------------------------------------------------------------------ nomes (regra 6)
P = 'precipitação'
TX = 'temperatura máxima do ar'
TN = 'temperatura mínima do ar'
UR = 'umidade relativa do ar'
VT = 'velocidade do vento a 2 m'
RS = 'radiação solar'
INMET_C = 'INMET convencional'
INMET_A = 'INMET automática'
ANA_C = 'ANA convencional'
REPROVADO, VERIFICACAO, SEM_DADO, AVISO = 'reprovado', 'verificação', 'sem dado', 'aviso'

# ------------------------------------------------------------------------------------------------ regras (IT-1: nada embutido)
REGRAS = {
    # §4 faixas físicas (l.136-144; escolha 4, l.46, com a radiação solar < 0,03 × Ra; VB-1, l.358)
    'faixa': {
        P: {'reprova_abaixo_de': 0.0, 'reprova_acima_de': 1828.8, 'verificação_acima_de': 300.0},
        TX: {'reprova_abaixo_de': -20.0, 'reprova_acima_de': 50.0, 'verificação_acima_de': 45.0},
        TN: {'reprova_abaixo_de': -20.0, 'reprova_acima_de': 40.0, 'verificação_abaixo_de': -10.0},
        UR: {'reprova_abaixo_de': 0.0, 'reprova_acima_de': 100.0, 'verificação_abaixo_de': 5.0},
        VT: {'reprova_abaixo_de': 0.0, 'reprova_acima_de': 40.0, 'verificação_acima_de': 15.0},
        RS: {'reprova_abaixo_de': 0.0, 'reprova_acima_de_fração_de_Ra': 1.0,
             'verificação_acima_de_fração_de_Rso': 1.1, 'verificação_abaixo_de_fração_de_Ra': 0.03},
    },
    # (P9) RQ-1 (l.437 e l.441): Rso = (0,75 + 2×10⁻⁵·z)·Ra, z = altitude do cadastro em metros; Ra pela FAO-56
    'Rso_coeficiente': 0.75,
    'Rso_por_metro_de_altitude': 0.00002,
    'Ra_constante_solar_MJ_m2_min': 0.0820,          # FAO-56, eq. 21
    # §5 consistência interna (l.149-153; M-3 e M-igual, l.254; 4a-2, l.261; V-1, l.288; IG-1, l.289; 4b-1, l.268;
    # AD-1, l.290)
    'consistência': {
        'mínima_acima_da_máxima_no_mesmo_dia_tolerância_C': 0.0,        # M-3: sem tolerância (D39:99)
        'máxima_abaixo_da_mínima_do_dia_vizinho_tolerância_C': 1.0,     # 4a-2: "em mais de 1 °C"
        'máxima_e_mínima_iguais_a_C': 0.0,                              # IG-1: as duas iguais a 0 °C
        'dias_iguais_no_mês_que_reprovam_o_mês': 10,                     # IG-1: 10 ou mais dias no mês
        'amplitude_defasada_C': 40.0,                                    # 4b-1 e AD-1
    },
    # §6 (l.155-168; escolhas 6 a 10, l.48-52; LR-A, l.433-434; Q1 PC-1, l.479; Q2 MZ-1, l.486; Q4 BU-1, l.500)
    'linha_reta_valores_iguais_seguidos': 20,
    'status_ana_aceitos_no_principal': [1],                               # escolha 7 (l.49): só o status 1
    'acumulado': {'dias_ausentes_logo_antes_mínimo': 2, 'percentil': 99.0,
                  'dia_com_precipitação_acima_de_mm': 0.5, 'dias_com_precipitação_mínimo': 100},
    'zeros_falsos': {'média_do_mês_da_estação_mínima_mm': 100.0, 'vizinhas_mínimo': 3, 'raio_km': 150.0,
                     'soma_mínima_de_cada_vizinha_mm': 50.0, 'anos_válidos_mínimo': 5},
    'unidades_trocadas': {'razões_centrais': [10.0, 0.1, 0.03937007874015748],   # 10, 1/10 e 1/25,4
                          'fator_de_tolerância': 1.5, 'meses_seguidos': 12},
    # §7 QC com vizinhas (l.170-181; escolhas 11 a 13, l.53-55; CV-1, l.424; 4c-1 com DZ-1, DB-1, RK-1, VS-1,
    # l.291-294; GL-1, l.382; NV-1, l.389; AA-1, l.417; AM-1, l.410)
    'vizinhas': {'raio_km': 150.0, 'máximo': 5, 'mínimo': 3, 'distância_mínima_km': 1.0},
    'precipitação_diária_contra_vizinhas': {
        'raio_km': 75.0, 'mínimo_por_dia': 3, 'máximo': 7,
        'coeficiente_do_ln_mm': -45.72, 'constante_mm': 269.24, 'delta_rank_mínimo': 1.0,
        'janela_do_rank_dias': 29, 'valores_mínimos_para_rank': 20,
    },
    'ar_diário': {'desvios_robustos': 5.0, 'fator_do_MAD': 1.4826, 'valores_mínimos_no_mês_do_calendário': 20},
    'mensal_limite_do_ln': 0.6931471805599453,                              # ln 2
    'mensal_seco': {'mediana_das_vizinhas_mm': 30.0, 'excesso_mínimo_mm': 100.0},   # [24/12/2026] B1
    'mês_válido_dias_mínimos_variáveis_do_ar': 25,                          # D6 / D10 l.51; precipitação: todos os dias
    # §8 homogeneidade (l.183-192; escolha 14, l.56; Q18: VQ-1, MQ-1, XC-1, ZR-1, SN-1, EF-1, l.562)
    'homogeneidade': {
        'alfa': 0.01, 'concordância_pettitt_snht_meses': 12, 'meses_válidos_mínimos_de_cada_lado': 72,
        'níveis_da_segmentação': 3, 'r1_mínimo': 0.0, 'r1_máximo': 0.95, 'n_efetivo_mínimo': 3,
        'expoente_do_pettitt': 2.0, 'simulações_do_snht': 1000, 'confirmação_meses': 12, 'vizinhas_máximo': 5,
        'voltas_finais': 4,                                                 # [24/12/2026] C1
    },
    'semente': SEMENTE_TESTE,                                               # SÓ DE TESTE (ver acima)
    'bootstrap_sorteios': 2000,                                             # PP1 e DS-1 (não usados nos casos)
    # §1 duplicatas (l.94-110; 2B e tolerâncias, l.302-303; DF-1, l.367; OC-1, l.506)
    'duplicatas': {
        'distância_máxima_km': 1.0, 'dias_em_comum_mínimo': 365, 'fração_de_idênticos_mínima': 0.99,
        'r_mínimo_só_precipitação': 0.99,
        'tolerância_de_idêntico': {P: 0.05, TX: 0.05, TN: 0.05, UR: 0.5, VT: 0.05},
    },
    'raio_da_terra_km': 6371.0,                                             # §1 item 8 (l.107)
    'horas_mínimas_do_dia': 22,                                             # (P12) MH-1, l.464
}

# ------------------------------------------------------------------------------------------------ ajudas (só montam dados)
LAT0, LON0 = -20.0, -45.0       # ponto de referência dos casos (MG). 0,1° de latitude = 11,12 km (haversine, R 6.371 km)
QUALQUER = '<qualquer>'          # código não fixado pelo texto: não comparado


def D(s):
    return s if isinstance(s, date) else date.fromisoformat(s)


def intervalo(a, b):
    a, b = D(a), D(b)
    return [a + timedelta(days=i) for i in range((b - a).days + 1)]


def reg(est, rede, dia, var, valor, status=None, horas=None):
    return {'estação': est, 'rede': rede, 'data': D(dia), 'variável': var, 'valor': float(valor),
            'status_ana': status, 'horas_com_dado': horas}


def serie(est, rede, var, inicio, valores, status=None, horas=None):
    """Dias seguidos a partir de 'inicio'; None = dia ausente no arquivo (sem linha)."""
    out = []
    for i, v in enumerate(valores):
        if v is None:
            continue
        st = status[i] if isinstance(status, list) else status
        h = horas[i] if isinstance(horas, list) else horas
        out.append(reg(est, rede, D(inicio) + timedelta(days=i), var, v, st, h))
    return out


def ciclo(lista, n):
    return [lista[i % len(lista)] for i in range(n)]


def estacao(cod, rede, lat, lon=LON0, alt=800.0, uf='MG', regiao='Sudeste', guardada=False):
    return {'estação': cod, 'rede': rede, 'latitude': lat, 'longitude': lon, 'altitude': alt,
            'UF': uf, 'região': regiao, 'trocas_de_metadado': [], 'guardada': guardada}


def pesos_do_mes(ano, mes):
    """Pesos diários de um mês: o dia 1 com 0 (zero de precipitação), os outros entre 1,0 e 2,0, nunca dois iguais
    seguidos (7·j mod 11 muda a cada dia). Só distribui um total mensal em dias; não é regra do QC."""
    n = calendar.monthrange(ano, mes)[1]
    return [0.0] + [1.0 + ((j * 7) % 11) / 10.0 for j in range(2, n + 1)]


def mes_diario(est, rede, ano, mes, total, var=P):
    w = pesos_do_mes(ano, mes)
    s = sum(w)
    return [reg(est, rede, date(ano, mes, j + 1), var, total * w[j] / s) for j in range(len(w))]


def M(est, var, dias, acao, codigo=QUALQUER):
    """Marcas esperadas, escritas à mão: dias = 'AAAA-MM-DD', lista, ou tupla (início, fim)."""
    if isinstance(dias, tuple):
        lista = intervalo(*dias)
    elif isinstance(dias, (str, date)):
        lista = [D(dias)]
    else:
        lista = [D(x) for x in dias]
    return [(est, var, d, acao, codigo) for d in lista]


def A(est, var, dias):
    return [(e, v, d) for (e, v, d, _a, _c) in M(est, var, dias, AVISO)]


CASOS = []


def caso(ident, pontos, diario, cadastro, esperado, avisos=(), sem_aviso=(), ignorar=(), extra=None):
    CASOS.append({'id': ident, 'pontos': pontos, 'diario': diario, 'cadastro': cadastro, 'esperado': list(esperado),
                  'avisos': list(avisos), 'sem_aviso': list(sem_aviso),
                  'ignorar': [(e, D(a), D(b)) for (e, a, b) in ignorar], 'extra': extra})


def marcado_por_preenchido(est, var, dia):
    def f(marcas):
        k = (est, var, D(dia), REPROVADO)
        m = marcas.get(k)
        if not m:
            return [f'sem a marca reprovado em {k}']
        if not any(x not in (None, '') for x in m['marcado_por']):
            return [f'(P4) VV-1: coluna marcado_por vazia na reprovação {k}']
        return []
    return f


# ================================================================================================ casos
# ------------------------------------------------------------------ §4 faixas físicas (escolha 4, l.46; l.137-144)
# Estação sozinha (sem vizinhas): o valor marcado para verificação não pode ser testado e fica, com o aviso
# "não verificado" ((P4) VV-1, l.399 e l.403).

def _faixa(ident, cod, var, inicio, base, trocas, esperado, avisos, cad):
    vals = ciclo(base, 15)
    for i, v in trocas.items():
        vals[i] = v
    caso(ident, f'§4 faixa ({var}); escolha 4, l.46; l.137-144; (P4) VV-1, l.399',
         serie(cod, cad['rede'], var, inicio, vals), [cad], esperado, avisos=avisos)


# F-P (l.139; escolha 4, l.46; VB-1, l.358): reprova < 0 mm e > 1.828,8 mm; > 300 mm vai para verificação.
# 1.500 mm fica entre 1.310,68 e 1.828,8 mm: pela VB-1, só verificação (nunca reprovação pela faixa).
_v = ciclo([3.2, 0.0, 7.5, 1.1, 12.4], 20)
_v[0] = 0.0
_v[4], _v[7], _v[10], _v[13], _v[16] = -0.5, 1900.0, 1500.0, 350.0, 300.0
caso('F-P', '§4 faixa da precipitação, l.139; escolha 4, l.46; VB-1, l.358; (P4) VV-1, l.399',
     serie('FP01', INMET_C, P, '2001-03-01', _v), [estacao('FP01', INMET_C, LAT0)],
     M('FP01', P, ['2001-03-05', '2001-03-08'], REPROVADO, 'faixa')        # −0,5 mm e 1.900 mm
     + M('FP01', P, ['2001-03-11', '2001-03-14'], VERIFICACAO),            # 1.500 mm (VB-1) e 350 mm; 300 mm não (> 300)
     avisos=A('FP01', P, ['2001-03-11', '2001-03-14']))

# F-TX (l.140): reprova < −20 °C e > 50 °C; > 45 °C vai para verificação; 45,0 °C não.
_faixa('F-TX', 'FX01', TX, '2001-01-01', [28.1, 29.4, 30.2, 27.6], {2: 51.0, 5: 46.0, 8: -21.0, 11: 45.0},
       M('FX01', TX, ['2001-01-03', '2001-01-09'], REPROVADO, 'faixa') + M('FX01', TX, '2001-01-06', VERIFICACAO),
       A('FX01', TX, '2001-01-06'), estacao('FX01', INMET_C, LAT0))

# F-TN (l.141): reprova < −20 °C e > 40 °C; < −10 °C vai para verificação; −10,0 °C não.
_faixa('F-TN', 'FN01', TN, '2001-01-01', [15.2, 16.1, 14.7, 15.9], {2: 41.0, 5: -11.0, 8: -10.0, 11: -21.0},
       M('FN01', TN, ['2001-01-03', '2001-01-12'], REPROVADO, 'faixa') + M('FN01', TN, '2001-01-06', VERIFICACAO),
       A('FN01', TN, '2001-01-06'), estacao('FN01', INMET_C, LAT0))

# F-UR (l.142): reprova < 0% e > 100%; < 5% vai para verificação; 5,0% não.
_faixa('F-UR', 'FU01', UR, '2001-01-01', [72.0, 65.5, 80.3, 77.1], {2: 101.0, 5: -1.0, 8: 4.0, 11: 5.0},
       M('FU01', UR, ['2001-01-03', '2001-01-06'], REPROVADO, 'faixa') + M('FU01', UR, '2001-01-09', VERIFICACAO),
       A('FU01', UR, '2001-01-09'), estacao('FU01', INMET_C, LAT0))

# F-VT (l.143): reprova < 0 e > 40 m s⁻¹; > 15 m s⁻¹ vai para verificação; 15,0 não.
_faixa('F-VT', 'FV01', VT, '2001-01-01', [2.1, 3.4, 1.8, 2.9], {2: 41.0, 5: 16.0, 8: -0.1, 11: 15.0},
       M('FV01', VT, ['2001-01-03', '2001-01-09'], REPROVADO, 'faixa') + M('FV01', VT, '2001-01-06', VERIFICACAO),
       A('FV01', VT, '2001-01-06'), estacao('FV01', INMET_C, LAT0))

# F-RS (l.144 e escolha 4, l.46; (P9) RQ-1, l.437): estação a 15,8° S, 47,9° W, 1.160 m, 15 a 28/12/2026.
# Ra (FAO-56, eq. 21) ≈ 41,1 MJ m⁻² d⁻¹ nesses dias; Rso = (0,75 + 2×10⁻⁵ × 1.160)·Ra = 0,7732·Ra ≈ 31,8;
# 1,1 × Rso ≈ 35,0; 0,03 × Ra ≈ 1,23. Os valores do caso ficam longe das bordas (≥ 3 MJ m⁻² d⁻¹, ≥ 0,2 no de baixo):
# 50,0 > Ra: reprovado (faixa); 38,0 entre 1,1 × Rso e Ra: verificação; 1,0 < 0,03 × Ra: verificação;
# 25,0: nada; −1,0 < 0: reprovado (faixa). A radiação solar > Ra também está no §5 (l.153); sai uma vez, pela faixa.
_v = ciclo([22.3, 24.1, 19.8, 26.5], 14)
_v[2], _v[4], _v[6], _v[8], _v[10] = 50.0, 38.0, 1.0, 25.0, -1.0
_cad_bsb = estacao('FR01', INMET_C, -15.8, -47.9, 1160.0, 'DF', 'Centro-Oeste')
caso('F-RS', '§4 faixa da radiação solar, l.144; escolha 4, l.46; (P9) RQ-1, l.437; (P4) VV-1, l.399',
     serie('FR01', INMET_C, RS, '2026-12-15', _v), [_cad_bsb],
     M('FR01', RS, ['2026-12-17', '2026-12-25'], REPROVADO, 'faixa')
     + M('FR01', RS, ['2026-12-19', '2026-12-21'], VERIFICACAO),
     avisos=A('FR01', RS, ['2026-12-19', '2026-12-21']))

# ------------------------------------------------------------------ (P12) MH-1 (l.459-464): ≥ 22 horas, senão sem dado
caso('MH-1', '(P12) MH-1, l.464',
     serie('MH01', INMET_A, P, '2010-02-01', [0.0, 2.3, 0.0, 5.1, 1.4, 0.0, 8.2, 3.3, 0.0, 4.4],
           horas=[24, 24, 24, 21, 24, 22, 24, 24, 24, 24])
     + serie('MH01', INMET_A, TX, '2010-02-01', ciclo([29.1, 30.3, 28.7, 31.0, 29.8], 10),
             horas=[24, 24, 24, 24, 21, 24, 22, 24, 24, 24]),
     [estacao('MH01', INMET_A, LAT0)],
     M('MH01', P, '2010-02-04', SEM_DADO)        # 21 horas: sem dado; 22 horas (02-06) fica
     + M('MH01', TX, '2010-02-05', SEM_DADO))    # 21 horas: sem dado; 22 horas (02-07) fica

# ------------------------------------------------------------------ escolha 7 (l.49): só o status 1 da ANA no principal
# Leitura declarada (⚠): pelas l.28 e l.32 a escolha 7 vale sobre o §6 (l.159, "status 3 e 4"); o status 2 também sai.
caso('ST-1', 'escolha 7, l.49; §6, l.159-161',
     serie('AN01', ANA_C, P, '2005-04-01', [0.0, 3.1, 4.4, 0.0, 6.2, 2.5, 30.0, 0.0, 1.9, 7.7],
           status=[1, 1, 2, 1, 3, 1, 4, 1, 1, 1]),
     [estacao('AN01', ANA_C, LAT0)],
     M('AN01', P, ['2005-04-03', '2005-04-05', '2005-04-07'], SEM_DADO))


# ------------------------------------------------------------------ §5 consistência interna
def _tx_tn(cod, inicio, txs, tns):
    return serie(cod, INMET_C, TX, inicio, txs) + serie(cod, INMET_C, TN, inicio, tns)


# C-IG0 (IG-1, l.289; §5, l.150): máxima e mínima iguais a 0 °C no mesmo dia: as duas reprovadas.
_tx = ciclo([24.3, 25.1, 23.8, 26.0], 10)
_tn = ciclo([12.1, 11.4, 13.0, 12.6], 10)
_tx[4] = _tn[4] = 0.0
caso('C-IG0', 'IG-1, l.289; §5, l.150', _tx_tn('CZ01', '2002-07-01', _tx, _tn), [estacao('CZ01', INMET_C, LAT0)],
     M('CZ01', TX, '2002-07-05', REPROVADO) + M('CZ01', TN, '2002-07-05', REPROVADO))

# C-IG10 (IG-1, l.289): 10 dias de janeiro com máxima = mínima: todas as máximas e mínimas de janeiro reprovadas;
# fevereiro (1 a 5) fica. C-IG9: o mesmo com 9 dias: nada reprovado; os 9 dias vão para verificação pela M-igual
# (l.253-254), com o aviso "não verificado" (estação sem vizinhas, VV-1).
_dias_iguais = [5, 8, 11, 14, 17, 20, 23, 26, 29, 31]


def _ig(cod, n_iguais):
    tx = ciclo([30.2, 31.0, 29.5, 30.7, 31.4], 36)        # 2003-01-01 a 2003-02-05
    tn = ciclo([18.3, 19.0, 17.6, 18.8, 19.4], 36)
    for i, dia in enumerate(_dias_iguais[:n_iguais]):
        tx[dia - 1] = tn[dia - 1] = 22.1 + 0.1 * i        # 22,1 a 23,0 °C, iguais no dia, diferentes entre dias
    return _tx_tn(cod, '2003-01-01', tx, tn)


caso('C-IG10', 'IG-1, l.289 (borda de 10 dias)', _ig('CI10', 10), [estacao('CI10', INMET_C, LAT0)],
     M('CI10', TX, ('2003-01-01', '2003-01-31'), REPROVADO) + M('CI10', TN, ('2003-01-01', '2003-01-31'), REPROVADO))
_nove = [f'2003-01-{d:02d}' for d in _dias_iguais[:9]]
caso('C-IG9', 'IG-1, l.289 (borda de 9 dias); M-igual, l.253-254; (P4) VV-1, l.399', _ig('CI09', 9),
     [estacao('CI09', INMET_C, LAT0)],
     M('CI09', TX, _nove, VERIFICACAO) + M('CI09', TN, _nove, VERIFICACAO),
     avisos=A('CI09', TX, _nove) + A('CI09', TN, _nove))

# C-M3E (M-3, l.254; V-1, l.288; nota N1, l.287): em 04/05 a mínima (26,0) passa da máxima (25,0) e não contradiz os
# dias vizinhos: uma inconsistência para cada uma; empate no máximo: as duas reprovadas.
caso('C-M3E', 'M-3, l.254; V-1, l.288; N1, l.287 (empate)',
     _tx_tn('CM01', '2004-05-01', [27.0, 27.5, 26.8, 25.0, 27.2, 26.9, 27.4],
            [18.0, 18.5, 17.9, 26.0, 18.2, 18.4, 17.7]),
     [estacao('CM01', INMET_C, LAT0)],
     M('CM01', TX, '2004-05-04', REPROVADO) + M('CM01', TN, '2004-05-04', REPROVADO))

# C-M3S (M-3 com 4a-2, l.254 e l.261; V-1, l.288): mínima de 03/06 = 33,0 °C; máxima de 03/06 = 30,2 °C (1
# inconsistência); máximas de 02/06 (30,4) e 04/06 (30,3) abaixo de 33,0 − 1 = 32,0 (mais 2). A mínima tem 3, cada
# máxima 1: só a mínima de 03/06 é reprovada; na volta seguinte não sobra inconsistência.
caso('C-M3S', 'M-3, l.254; 4a-2, l.261; V-1, l.288',
     _tx_tn('CM02', '2004-06-01', [30.1, 30.4, 30.2, 30.3, 30.5], [18.0, 18.6, 33.0, 18.3, 18.1]),
     [estacao('CM02', INMET_C, LAT0)],
     M('CM02', TN, '2004-06-03', REPROVADO))

# C-4A (4a-2, l.261; §5, l.151, "em mais de 1 °C"): máxima de 02/08 = 20,0 e mínima de 03/08 = 21,0 (diferença de
# exatamente 1,0: não conta); máxima de 04/08 = 20,0 e mínima de 05/08 = 21,5 (1,5: conta; empate 1 × 1: as duas).
caso('C-4A', '4a-2, l.261; §5, l.151; V-1, l.288',
     _tx_tn('CA01', '2004-08-01', [25.5, 20.0, 26.3, 20.0, 27.1, 26.6], [14.2, 15.1, 21.0, 14.8, 21.5, 15.3]),
     [estacao('CA01', INMET_C, LAT0)],
     M('CA01', TX, '2004-08-04', REPROVADO) + M('CA01', TN, '2004-08-05', REPROVADO))

# C-4B (4b-1, l.268; §5, l.152, "≥"): máxima de 03/09 = 44,0 °C; maior mínima de 02 a 04/09 = 4,0 °C; 44,0 ≥ 4,0 + 40:
# reprovadas a máxima de 03/09 e as mínimas de 02, 03 e 04/09.
caso('C-4B', '4b-1, l.268; §5, l.152',
     _tx_tn('CB01', '2004-09-01', [30.5, 31.2, 44.0, 30.8, 31.6], [3.0, 3.5, 4.0, 2.0, 3.2]),
     [estacao('CB01', INMET_C, LAT0)],
     M('CB01', TX, '2004-09-03', REPROVADO) + M('CB01', TN, ['2004-09-02', '2004-09-03', '2004-09-04'], REPROVADO))

# C-AF (Q3 AF-1, l.493; o exemplo da l.489): máxima de 03/10 = 45,0 °C (não passa de 45: sem faixa), mínimas de 02 e
# 03/10 = 4,0 e 3,0, dia 04/10 ausente: 45 ≥ 4 + 40: reprovadas a máxima e as duas mínimas presentes.
caso('C-AF', '(Q3) AF-1, l.489 e l.493; 4b-1, l.268',
     _tx_tn('CB02', '2004-10-01', [30.3, 31.1, 45.0, None, 30.9, 31.3], [3.1, 4.0, 3.0, None, 3.4, 3.6]),
     [estacao('CB02', INMET_C, LAT0)],
     M('CB02', TX, '2004-10-03', REPROVADO) + M('CB02', TN, ['2004-10-02', '2004-10-03'], REPROVADO))

# C-AD (AD-1, l.290; §5, l.152, "≤"): mínima de 03/11 = −5,0 °C; menor máxima de 02 a 04/11 = 35,0 °C; −5,0 ≤ 35,0 − 40:
# reprovadas a mínima de 03/11 e as máximas de 02, 03 e 04/11.
caso('C-AD', 'AD-1, l.290; §5, l.152',
     _tx_tn('CD01', '2004-11-01', [36.0, 36.4, 35.0, 37.0, 36.2], [20.1, 20.5, -5.0, 20.3, 20.7]),
     [estacao('CD01', INMET_C, LAT0)],
     M('CD01', TN, '2004-11-03', REPROVADO) + M('CD01', TX, ['2004-11-02', '2004-11-03', '2004-11-04'], REPROVADO))

# ------------------------------------------------------------------ §6 linha reta ((P8) LR-A, l.433-434; escolha 6, l.48)
# L-P20: precipitação, 10 × 5,0 mm, dois dias de 0 mm (pulados), 1 dia ausente (pulado), 10 × 5,0 mm: 20 valores
# iguais seguidos: os 20 reprovados. L-P19: o mesmo com 9 + 10 = 19: nada.
_lp = [0.0] + [5.0] * 10 + [0.0, 0.0, None] + [5.0] * 10 + [3.3, 0.0]
caso('L-P20', '(P8) LR-A, l.433-434; §6, l.156', serie('LP01', INMET_C, P, '2001-05-01', _lp),
     [estacao('LP01', INMET_C, LAT0)],
     M('LP01', P, ('2001-05-02', '2001-05-11'), REPROVADO, 'linha reta')
     + M('LP01', P, ('2001-05-15', '2001-05-24'), REPROVADO, 'linha reta'))
_lp19 = [0.0] + [5.0] * 10 + [0.0, 0.0, None] + [5.0] * 9 + [3.3, 0.0]
caso('L-P19', '(P8) LR-A, l.433-434 (borda de 19)', serie('LP02', INMET_C, P, '2001-05-01', _lp19),
     [estacao('LP02', INMET_C, LAT0)], [])

# L-TX ((P3) OT-1, l.396, com LR-A): máxima de 25,0 °C em 02 a 11/06 e 13 a 22/06; 12/06 = 55,0 °C, reprovado pela
# faixa (passo 1), é pulado na linha reta (passo 3): 20 valores iguais seguidos: reprovados.
_lt = [27.3] + [25.0] * 10 + [55.0] + [25.0] * 10 + [26.1, 27.0]
caso('L-TX', '(P8) LR-A, l.433-434; (P3) OT-1, l.396; §4, l.140', serie('LT01', INMET_C, TX, '2001-06-01', _lt),
     [estacao('LT01', INMET_C, LAT0)],
     M('LT01', TX, '2001-06-12', REPROVADO, 'faixa')
     + M('LT01', TX, ('2001-06-02', '2001-06-11'), REPROVADO, 'linha reta')
     + M('LT01', TX, ('2001-06-13', '2001-06-22'), REPROVADO, 'linha reta'))

# L-VT (escolha 6, l.48; LR-A, l.433): no vento os zeros contam: 20 dias de 0,0 m s⁻¹ seguidos: reprovados.
caso('L-VT', 'escolha 6, l.48; (P8) LR-A, l.433',
     serie('LV01', INMET_C, VT, '2001-07-01', [1.5] + [0.0] * 20 + [1.2, 2.0]), [estacao('LV01', INMET_C, LAT0)],
     M('LV01', VT, ('2001-07-02', '2001-07-21'), REPROVADO, 'linha reta'))

# L-UR (escolha 6, l.48; LR-A): umidade relativa do ar de 80,0% em 9 dias, 1 ausente, mais 10 dias: 19 valores: nada.
caso('L-UR', 'escolha 6, l.48; (P8) LR-A, l.433 (borda de 19)',
     serie('LU01', INMET_C, UR, '2001-08-01', [70.2] + [80.0] * 9 + [None] + [80.0] * 10 + [75.3]),
     [estacao('LU01', INMET_C, LAT0)], [])

# L-RS (escolha 6, l.48): radiação solar de 22,0 MJ m⁻² d⁻¹ em 20 dias seguidos (a 15,8° S, sem faixa): reprovados.
caso('L-RS', 'escolha 6, l.48; (P8) LR-A, l.433',
     serie('LR01', INMET_C, RS, '2026-12-01', [20.5] + [22.0] * 20 + [21.3]),
     [estacao('LR01', INMET_C, -15.8, -47.9, 1160.0, 'DF', 'Centro-Oeste')],
     M('LR01', RS, ('2026-12-02', '2026-12-21'), REPROVADO, 'linha reta'))

# ------------------------------------------------------------------ §6 acumulados ((Q1) PC-1, l.479; escolha 8, l.50)
# AC-1: ano de 2001 com o ciclo de 10 dias abaixo (7 dias com precipitação > 0,5 mm, nenhum acima de 15,0 mm); 85,0 mm
# em 15/06 depois de 13 e 14/06 ausentes (2 dias): verificação; 85,0 mm em 10/09 depois de só 1 dia ausente (09/09):
# nada. Mais de 250 dias com precipitação, e só 2 passam de 15,0 mm: o percentil 99 fica em 15,0 mm.
_c10 = [4.0, 0.0, 9.5, 2.2, 0.0, 15.0, 6.8, 0.0, 11.3, 1.7]
_ac = ciclo(_c10, 365)
_ac[0] = 0.0
_ix = {d: (D(d) - date(2001, 1, 1)).days for d in ['2001-06-13', '2001-06-14', '2001-06-15', '2001-09-09', '2001-09-10']}
_ac[_ix['2001-06-13']] = _ac[_ix['2001-06-14']] = None
_ac[_ix['2001-06-15']] = 85.0
_ac[_ix['2001-09-09']] = None
_ac[_ix['2001-09-10']] = 85.0
caso('AC-1', '(Q1) PC-1, l.479; §6, l.162; (P4) VV-1, l.399', serie('AC01', INMET_C, P, '2001-01-01', _ac),
     [estacao('AC01', INMET_C, LAT0)],
     M('AC01', P, '2001-06-15', VERIFICACAO), avisos=A('AC01', P, '2001-06-15'))

# OT-1 ((P3) OT-1, l.396, com (Q1) PC-1): 100 dias com precipitação (≤ 15,0 mm) em 02/01 a 11/04/2003; 2.000 mm em 12 e
# 13/04 (reprovados pela faixa no passo 1); 14 e 15/04 ausentes; 85,0 mm em 16/04. Sem os reprovados, 101 dias com
# precipitação, percentil 99 = o 100º menor = 15,0 mm: 85,0 mm vai para verificação. (Se os 2.000 mm contassem, o
# percentil 99 passaria de 85 mm, e não haveria verificação: o caso separa a OT-1 da OT-2.)
_ot = [0.0] + ciclo([4.0, 9.5, 2.2, 15.0, 6.8, 11.3, 1.7], 100) + [2000.0, 2000.0, None, None, 85.0, 0.0]
caso('OT-1', '(P3) OT-1, l.391-396; (Q1) PC-1, l.479; §4, l.139', serie('OT01', INMET_C, P, '2003-01-01', _ot),
     [estacao('OT01', INMET_C, LAT0)],
     M('OT01', P, ['2003-04-12', '2003-04-13'], REPROVADO, 'faixa') + M('OT01', P, '2003-04-16', VERIFICACAO),
     avisos=A('OT01', P, '2003-04-16'))


# ------------------------------------------------------------------ §7 precipitação diária contra as vizinhas (4c-1)
# Dias 09, 10 e 11/03/2002. Sem dado em 08 e 12/03: só o dia 10 tem vizinhas nos 3 dias (NV-1). Com 3 valores por
# estação, nenhuma tem rank (RK-1: 20 ou mais valores): o limite é 269,24 mm (VS-1, l.294). A grandeza é a menor
# diferença entre o alvo e as vizinhas nos 3 dias (GL-1, l.382); só "maior que" o limite reprova.
def _trio(cod, rede, vals, status=None):
    return serie(cod, rede, P, '2002-03-09', vals, status=status)


def _caso4c(ident, pontos, est_vals, esperado, avisos=(), sem_aviso=(), extra=None):
    """est_vals: lista de (código, rede, latitude, [09, 10, 11/03]) ou, com o 5º item True, estação da rede guardada
    (GQ-1); a primeira é o alvo."""
    diario, cad = [], []
    for cod, rede, lat, vals, *resto in est_vals:
        st = 1 if rede == ANA_C else None
        diario += _trio(cod, rede, vals, st)
        cad.append(estacao(cod, rede, lat, guardada=bool(resto and resto[0])))
    caso(ident, pontos, diario, cad, esperado, avisos=avisos, sem_aviso=sem_aviso, extra=extra)


_peq = [[12.0, 20.0, 8.0], [10.0, 15.0, 6.0], [9.0, 18.0, 7.0]]    # maior valor das 3 vizinhas: 20,0 mm

# G-1 (GL-1, l.382): alvo 300,0 mm, vizinhas até 20,0 mm: diferença 280 > 269,24: reprovado ("vizinhas", N5, l.287).
_caso4c('G-1', '4c-1, l.176; (P1) GL-1, l.382; VS-1, l.294; N5, l.287',
        [('G1T', INMET_C, -20.0, [5.0, 300.0, 5.0])] + [(f'G1{c}', INMET_C, -20.0 - 0.1 * (i + 1), _peq[i])
                                                       for i, c in enumerate('ABC')],
        M('G1T', P, '2002-03-10', REPROVADO, 'vizinhas'))
# G-2 (GL-1): alvo 280,0 mm: diferença 260 < 269,24: fica.
_caso4c('G-2', '(P1) GL-1, l.382 (lado de dentro)',
        [('G2T', INMET_C, -20.0, [5.0, 280.0, 5.0])] + [(f'G2{c}', INMET_C, -20.0 - 0.1 * (i + 1), _peq[i])
                                                       for i, c in enumerate('ABC')], [])
# G-3 (4c-1 dos dois lados, l.176; GL-1): alvo 10,0 mm, vizinhas de 290,0 a 299,0 mm nos 3 dias: menor diferença =
# 290 − 10 = 280 > 269,24: reprovado.
_caso4c('G-3', '4c-1 dos dois lados, l.176; (P1) GL-1, l.382',
        [('G3T', INMET_C, -20.0, [5.0, 10.0, 5.0]), ('G3A', INMET_C, -20.1, [290.0, 295.0, 291.0]),
         ('G3B', INMET_C, -20.2, [292.0, 299.0, 293.0]), ('G3C', INMET_C, -20.3, [294.0, 296.0, 290.5])],
        M('G3T', P, '2002-03-10', REPROVADO, 'vizinhas'))
# G-4 ((P2) NV-1, l.389): como o G-1, mas a vizinha C não tem dado em 11/03: só 2 vizinhas no dia +1: não testado.
_caso4c('G-4', '(P2) NV-1, l.389',
        [('G4T', INMET_C, -20.0, [5.0, 300.0, 5.0]), ('G4A', INMET_C, -20.1, [12.0, 20.0, 8.0]),
         ('G4B', INMET_C, -20.2, [10.0, 15.0, 6.0]), ('G4C', INMET_C, -20.3, [9.0, 18.0, None])], [])
# G-5 ((P7) CV-1, l.424; escolha 11, l.53): alvo da ANA convencional com só 2 vizinhas da mesma rede; completa com a
# do INMET (15,0 mm): 3 vizinhas; diferença 300 − 15 = 285 > 269,24: reprovado.
_caso4c('G-5', '(P7) CV-1, l.424; escolha 11, l.53',
        [('G5T', ANA_C, -20.0, [5.0, 300.0, 5.0]), ('G5A', ANA_C, -20.1, [8.0, 10.0, 7.0]),
         ('G5B', ANA_C, -20.2, [6.0, 9.0, 5.5]), ('G5C', INMET_C, -20.3, [11.0, 15.0, 9.5])],
        M('G5T', P, '2002-03-10', REPROVADO, 'vizinhas'))
# G-6 (escolha 11, l.53; CV-1): a vizinha A está a 0,56 km do alvo (≤ 1 km): não é vizinha; sobram 2: não testado.
_caso4c('G-6', 'escolha 11, l.53 (≤ 1 km); (P7) CV-1, l.424',
        [('G6T', INMET_C, -20.0, [5.0, 300.0, 5.0]), ('G6A', INMET_C, -20.005, [8.0, 10.0, 7.0]),
         ('G6B', INMET_C, -20.1, [6.0, 9.0, 5.5]), ('G6C', INMET_C, -20.2, [11.0, 10.0, 9.5])], [])
# G-7 (4c-1, l.176, "havendo mais de 7, as 7 mais próximas"; NV-1): 7 vizinhas a 5,6 a 38,9 km ao sul com até 10,0 mm
# e uma 8ª a 55,6 km ao norte com até 250,0 mm: o alvo usa só as 7 mais próximas: diferença 300 − 10 = 290 > 269,24:
# reprovado. (Se usasse as 8, a diferença seria 300 − 250 = 50: ficaria; o caso separa as duas leituras.)
# A 8ª fica nos dois jeitos: com o alvo entre as suas vizinhas, diferença 0; sem ele (já reprovado), 250 − 10 = 240.
_caso4c('G-7', '4c-1, l.176 (7 mais próximas); (P2) NV-1, l.389',
        [('G7T', INMET_C, -20.0, [5.0, 300.0, 5.0])]
        + [(f'G7S{i}', INMET_C, -20.0 - 0.05 * i, [8.0, 10.0, 7.0]) for i in range(1, 8)]
        + [('G7N', INMET_C, -19.5, [240.0, 250.0, 245.0])],
        M('G7T', P, '2002-03-10', REPROVADO, 'vizinhas'))
# G-8 (4c-1, l.176, raio de 75 km): 3 vizinhas pequenas e uma com 299,0 mm a 80,06 km (0,72°): fora do raio:
# diferença 300 − 10 = 290 > 269,24: reprovado.
_caso4c('G-8', '4c-1, l.176 (raio de 75 km)',
        [('G8T', INMET_C, -20.0, [5.0, 300.0, 5.0])]
        + [(f'G8{c}', INMET_C, -20.0 - 0.1 * (i + 1), [8.0, 10.0, 7.0]) for i, c in enumerate('ABC')]
        + [('G8L', INMET_C, -19.28, [290.0, 299.0, 295.0])],
        M('G8T', P, '2002-03-10', REPROVADO, 'vizinhas'))


# G-9 e G-10 (RK-1, l.293; DZ-1, l.291; DB-1, l.292; VS-1, l.294): ranks.
# Alvo T e vizinhas A e C: 1 a 30/01 de 2001 e de 2002 (janeiro sem o dia 31: o mês não é válido e o teste mensal não
# roda), S = 100,0 + 3,2·(dia − 1) em 2001 e 101,6 + 3,2·(dia − 1) em 2002 (valores todos diferentes); T em 16/01/2002
# = 150,0 mm; A e C em 15, 16 e 17/01/2002 = 1,0 mm. Vizinha B: só 15, 16 e 17/01/2002 (1,0 mm) e o histórico em 2000 e
# 2003 (1 a 30/01, sem as outras estações, então nunca testado). Só o alvo em 16/01/2002 tem 3 vizinhas nos 3 dias.
# Rank do alvo (janela 02 a 30/01, 58 valores): 29 menores que 150 → rank 30 → 100 × 30/58 = 51,7.
# Ranks de A e C nos 3 dias: os três 1,0 são os menores (rank médio 2): 100 × 2/58 ≈ 3,4 (3,6 em 17/01).
# G-9: B com histórico de 100,8 a 195,2 mm: o 1,0 é o menor: rank ≈ 3,3. Todos os ranks das vizinhas ≤ 3,6:
#   Δrank = 51,7 − 3,6 ≈ 48 (DZ-1, fora do intervalo) → limite = −45,72·ln 48 + 269,24 ≈ 92 mm;
#   diferença 150 − 1 = 149 mm > 92: reprovado. (Com Δrank de 30 a 70, o limite fica entre 75 e 114 mm: margem larga.)
# G-10: B com histórico de 0,504 a 0,976 mm (o de G-9 ÷ 200): o 1,0 é o maior: rank ≈ 98,4. O rank do alvo (51,7) fica
#   entre o menor (≈ 3,4) e o maior (≈ 98,4) das vizinhas: Δrank = 0 (DZ-1) → tratado como 1 (DB-1) → limite 269,24 mm;
#   diferença 149 < 269,24: fica. (Pela DZ-2, não escolhida, o Δrank seria ≈ 47 e o total sairia.)
def _S(ano, k):
    return {2000: 100.8, 2001: 100.0, 2002: 101.6, 2003: 102.4}[ano] + (k - 1) * 3.2


def _caso_rank(ident, b_escala, esperado):
    t, a, c, b = f'{ident}T', f'{ident}A', f'{ident}C', f'{ident}B'
    diario = []
    for ano in (2001, 2002):
        for k in range(1, 31):
            dia = date(ano, 1, k)
            vt = 150.0 if (ano, k) == (2002, 16) else _S(ano, k)
            vv = 1.0 if (ano == 2002 and k in (15, 16, 17)) else _S(ano, k)
            diario += [reg(t, INMET_C, dia, P, vt), reg(a, INMET_C, dia, P, vv), reg(c, INMET_C, dia, P, vv)]
    for ano in (2000, 2003):
        for k in range(1, 31):
            diario.append(reg(b, INMET_C, date(ano, 1, k), P, _S(ano, k) * b_escala))
    for k in (15, 16, 17):
        diario.append(reg(b, INMET_C, date(2002, 1, k), P, 1.0))
    cad = [estacao(t, INMET_C, -20.0), estacao(a, INMET_C, -20.1), estacao(b, INMET_C, -20.2),
           estacao(c, INMET_C, -20.3)]
    return diario, cad


_d, _c = _caso_rank('RK1', 1.0, None)
caso('G-9', 'RK-1, l.293; DZ-1, l.291; VS-1, l.294; (P1) GL-1, l.382', _d, _c,
     M('RK1T', P, '2002-01-16', REPROVADO, 'vizinhas'))
_d, _c = _caso_rank('RK2', 1.0 / 200.0, None)
caso('G-10', 'DZ-1, l.291; DB-1, l.292; RK-1, l.293', _d, _c, [])

# ------------------------------------------------------------------ (P4) VV-1 (l.398-403): verificação dos marcados
# V-1: alvo 350,0 mm (verificação pela faixa, > 300) com vizinhas de 300,0 mm no mesmo dia (sem passar de 300: sem
# marca própria): diferença 50 < 269,24: fica, só com a marca de verificação e sem o aviso "não verificado".
_caso4c('V-1', '(P4) VV-1, l.399 (confirmado pelas vizinhas); §4, l.139',
        [('V1T', INMET_C, -20.0, [5.0, 350.0, 5.0]), ('V1A', INMET_C, -20.1, [290.0, 300.0, 280.0]),
         ('V1B', INMET_C, -20.2, [285.0, 300.0, 270.0]), ('V1C', INMET_C, -20.3, [295.0, 300.0, 288.0])],
        M('V1T', P, '2002-03-10', VERIFICACAO),
        sem_aviso=A('V1T', P, '2002-03-10'))
# V-2: alvo 350,0 mm com vizinhas até 10,0 mm, sem rank: diferença 340 > 269,24: reprovado com o código "vizinhas" e a
# coluna marcado_por preenchida (o teste que o marcou: a faixa).
_caso4c('V-2', '(P4) VV-1, l.399 (desmentido pelas vizinhas); §4, l.139',
        [('V2T', INMET_C, -20.0, [5.0, 350.0, 5.0]), ('V2A', INMET_C, -20.1, [8.0, 10.0, 7.0]),
         ('V2B', INMET_C, -20.2, [6.0, 9.0, 5.5]), ('V2C', INMET_C, -20.3, [9.5, 10.0, 6.5])],
        M('V2T', P, '2002-03-10', VERIFICACAO) + M('V2T', P, '2002-03-10', REPROVADO, 'vizinhas'),
        extra=marcado_por_preenchido('V2T', P, '2002-03-10'))


# VA-1 e VA-2 ((P6) AA-1, l.417; escolha 12, l.54; VV-1): temperatura máxima do ar de janeiro de 2003 (31 dias).
# Vizinhas A, B e C (mesma rede, 11 a 33 km) iguais a b(k) = 30,0 + 0,3·(k mod 5). Alvo = b(k) + e(k), com
# e(k) = 0,2·((k mod 3) − 1) (−0,2, 0 ou +0,2), menos no dia 10. Como as vizinhas são iguais, d − mediana de d = e −
# mediana de e. Nos 30 dias comuns: 10 × −0,2, 10 × 0, 10 × +0,2.
# VA-1: alvo em 10/01 = 46,0 (e = 16,0): mediana de e = 0; |e − 0| tem 10 zeros, 20 × 0,2 e 16,0: MAD = 0,2;
#   5 × 1,4826 × 0,2 = 1,48; 16,0 > 1,48: reprovado ("vizinhas"); e 46,0 > 45 já foi para verificação (faixa).
#   Nas vizinhas, d = 0 em todos os dias: MAD = 0: não julgadas.
# VA-2: alvo em 10/01 = 31,3 (e = 1,3): mediana de e = 0, MAD = 0,2; 1,3 < 1,48: fica.
def _caso_ar(ident, valor_dia10, esperado, extra=None):
    t = f'{ident}T'
    diario = []
    for k in range(1, 32):
        b = 30.0 + 0.3 * (k % 5)
        e = 0.2 * ((k % 3) - 1)
        diario.append(reg(t, INMET_C, date(2003, 1, k), TX, valor_dia10 if k == 10 else b + e))
        for c in 'ABC':
            diario.append(reg(f'{ident}{c}', INMET_C, date(2003, 1, k), TX, b))
    cad = [estacao(t, INMET_C, -20.0)] + [estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1))
                                         for i, c in enumerate('ABC')]
    caso(ident, '(P6) AA-1, l.417; escolha 12, l.54; (P4) VV-1, l.399; §4, l.140', diario, cad, esperado,
         extra=extra)


_caso_ar('VA-1', 46.0, M('VA-1T', TX, '2003-01-10', VERIFICACAO) + M('VA-1T', TX, '2003-01-10', REPROVADO, 'vizinhas'),
         extra=marcado_por_preenchido('VA-1T', TX, '2003-01-10'))
_caso_ar('VA-2', 31.3, [])


# ------------------------------------------------------------------ §7 mensal ((P5) AM-1, l.410; escolha 13, l.55)
# Janeiro de 2001 inteiro (mês válido) em 4 estações a 11 a 33 km. MS-1: alvo com 300 mm, vizinhas com 100 mm:
# |ln 3| = 1,10 > ln 2 = 0,69: todos os 31 dias do alvo reprovados ("vizinhas"). Nas vizinhas, a mediana de
# {300, 100, 100} é 100: razão 1. MS-2: alvo com 190 mm: |ln 1,9| = 0,64 < 0,69: nada.
# (Valores diários de até ~13 mm: o 4c-1 nunca chega ao limite, que é ≥ 58,7 mm em qualquer Δrank.)
def _caso_mensal(ident, total_alvo, esperado):
    t = f'{ident}T'
    diario = mes_diario(t, INMET_C, 2001, 1, total_alvo)
    cad = [estacao(t, INMET_C, -20.0)]
    for i, c in enumerate('ABC'):
        diario += mes_diario(f'{ident}{c}', INMET_C, 2001, 1, 100.0)
        cad.append(estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1)))
    caso(ident, '(P5) AM-1, l.410; escolha 13, l.55; §7, l.179-181', diario, cad, esperado)


_caso_mensal('MS-1', 300.0, M('MS-1T', P, ('2001-01-01', '2001-01-31'), REPROVADO, 'vizinhas'))
_caso_mensal('MS-2', 190.0, [])


# [24/12/2026] Mês seco (nota datada de 24/12/2026, opção B1). A mediana das vizinhas é a do mês; o limite de ln 2 vale 2 vezes.
# MB-1: vizinhas 29 mm e alvo 70 mm (2,4 vezes, 41 mm a mais): abaixo de 30 mm, sem 100 mm a mais: não é reprovado.
# MB-2: vizinhas 31 mm e alvo 70 mm (2,3 vezes): vale a regra de antes: reprovado.
# MB-3: vizinhas 20 mm e alvo 125 mm (105 a mais): reprovado. MB-4: alvo 115 mm (95 a mais): fica.
# MB-5: vizinhas 20 mm e alvo 5 mm (um quarto): fica (antes, saía). MB-6: vizinhas 40 mm e alvo 10 mm: reprovado, como antes.
# MB-7 e MB-8, nas bordas exatas: valores diários de 0,1 em 0,1 mm, 30,0 mm nas vizinhas e 61,0 mm no alvo (vale a regra de
# antes: reprovado), e 28,2 mm nas vizinhas com 128,2 mm no alvo ("100 mm ou mais": reprovado). Em ponto flutuante,
# 128,2 − 28,2 dá menos de 100, e a soma comum (Python até 3.11) dá 29,999999999999996 no lugar de 30: o resto não pode decidir.
def _caso_mensal_seco(ident, total_viz, total_alvo, esperado):
    t = f'{ident}T'
    diario = mes_diario(t, INMET_C, 2001, 7, total_alvo)
    cad = [estacao(t, INMET_C, -20.0)]
    for i, c in enumerate('ABC'):
        diario += mes_diario(f'{ident}{c}', INMET_C, 2001, 7, total_viz)
        cad.append(estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1)))
    caso(ident, 'AM-1 com a B1 (nota de 24/12/2026)', diario, cad, esperado)


def _mes_todo(ident):
    return M(f'{ident}T', P, ('2001-07-01', '2001-07-31'), REPROVADO, 'vizinhas')


_caso_mensal_seco('MB-1', 29.0, 70.0, [])
_caso_mensal_seco('MB-2', 31.0, 70.0, _mes_todo('MB-2'))
_caso_mensal_seco('MB-3', 20.0, 125.0, _mes_todo('MB-3'))
_caso_mensal_seco('MB-4', 20.0, 115.0, [])
_caso_mensal_seco('MB-5', 20.0, 5.0, [])
_caso_mensal_seco('MB-6', 40.0, 10.0, _mes_todo('MB-6'))


def _caso_borda(ident, dias_viz, dias_alvo):
    t = f'{ident}T'
    diario = serie(t, INMET_C, P, '2001-07-01', dias_alvo + [0.0] * (31 - len(dias_alvo)))
    cad = [estacao(t, INMET_C, -20.0)]
    for i, c in enumerate('ABC'):
        diario += serie(f'{ident}{c}', INMET_C, P, '2001-07-01', dias_viz + [0.0] * (31 - len(dias_viz)))
        cad.append(estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1)))
    caso(ident, 'AM-1 com a B1 (nota de 24/12/2026), borda exata', diario, cad, _mes_todo(ident))


_caso_borda('MB-7', [4.5, 1.1, 2.8, 0.5, 9.9, 0.4, 1.0, 2.3, 3.6, 0.6, 1.4, 1.9],
            [3.1, 1.4, 12.8, 0.2, 14.1, 8.8, 7.7, 2.1, 9.1, 1.5, 0.2])
_caso_borda('MB-8', [0.7, 2.7, 3.3, 5.3, 1.3, 5.7, 5.1, 0.2, 3.6, 0.3],
            [30.9, 0.2, 16.4, 33.9, 15.0, 1.2, 9.6, 3.6, 1.8, 15.6])


# MB-9 (VV-1): 2001 inteiro; as quatro estações a 76 km ou mais umas das outras (fora do teste diário, até 75 km, e dentro
# do mensal, até 150 km); vizinhas com 20 mm e alvo com 2 mm em todo mês (razão 1/10): unidades trocadas, os 365 dias vão
# para verificação; nenhum teste os julga (mês seco sem 100 mm a mais): ficam, com o aviso "não verificado".
# MB-10: o mesmo com 100 mm nas vizinhas e 10 mm no alvo: o mensal julga e reprova.
def _caso_seco_verificacao(ident, total_viz, esperado, avisos):
    pos = [(-20.0, LON0), (-20.8, LON0), (-19.2, LON0), (-20.0, LON0 + 0.8)]
    nomes = [f'{ident}{c}' for c in 'TABC']
    diario, cad = [], [estacao(n, INMET_C, la, lon=lo) for n, (la, lo) in zip(nomes, pos)]
    for mes in range(1, 13):
        for n in nomes:
            diario += mes_diario(n, INMET_C, 2001, mes, total_viz / 10 if n == nomes[0] else total_viz)
    ano = (nomes[0], P, ('2001-01-01', '2001-12-31'))
    caso(ident, 'AM-1 com a B1 (nota de 24/12/2026); (Q4) BU-1; (P4) VV-1', diario, cad, M(*ano, VERIFICACAO) + esperado,
         avisos=A(*ano) if avisos else (), sem_aviso=() if avisos else A(*ano))


_caso_seco_verificacao('MB-9', 20.0, [], True)
_caso_seco_verificacao('MB-10', 100.0, M('MB-10T', P, ('2001-01-01', '2001-12-31'), REPROVADO, 'vizinhas'), False)


# [24/12/2026] Mês que o teste diário deixa incompleto (nota datada de 24/12/2026, opção K1). Julho de 2001; as vizinhas A, B e C, com o
# mês completo, a 11 km ou mais do alvo. O dia 10 do alvo tem 290 mm (as vizinhas têm até 20: diferença > 269,24): sai no teste diário.
# KB-1: vizinhas 100 mm e o resto do alvo 10 vezes: saem também os dias que sobraram. KB-2: o resto igual ao das vizinhas: só o dia 10.
# KB-3: o resto é um décimo: sai (o ln 2 vale dos dois lados). KB-4: falta o dia 20 no arquivo: só o dia 10. KB-5: o dia 20 já saiu na
# faixa (−5 mm), antes do teste diário: só ele e o dia 10. KB-6, a B1: vizinhas com 20 mm e o resto com 90: fica; KB-7: com 200: sai.
# KB-8: o resto em 0 mm: fica. KB-9: a vizinha C sem o dia 25: só duas com o mês completo: fica.
# KB-10: as vizinhas têm 20 mm no dia 10 e 32 mm no resto; o resto do alvo tem 75 mm: 2,3 vezes nos mesmos dias (sai), 1,4 no mês todo.
# KB-15: vizinhas com 0 mm nos outros dias (a mediana deles é 0 mm) e o resto do alvo com 120 mm: fora da conta, só o dia 10.
# KB-11: nada saiu no teste diário, e o arquivo não tem o dia 20: o mês 10 vezes maior continua fora.
_sem10 = [d for d in intervalo('2001-07-01', '2001-07-31') if d.day != 10]


def _resto(cod, total, dia10, falta=None, troca=None):
    """Julho de 2001 com `total` mm nos outros 30 dias, na proporção dos pesos, e `dia10` mm no dia 10."""
    w = pesos_do_mes(2001, 7)
    w[9] = 0.0
    v = [total * x / sum(w) for x in w]
    v[9] = dia10
    if falta:
        v[falta - 1] = None
    if troca:
        v[troca[0] - 1] = troca[1]
    return serie(cod, INMET_C, P, '2001-07-01', v)


def _caso_resto(ident, viz, alvo, dias_a_mais, falta=None, troca=None, dia10=290.0, viz10=5.0, falta_c=None, extra=()):
    t = f'{ident}T'
    diario, cad = _resto(t, alvo, dia10, falta, troca), [estacao(t, INMET_C, -20.0)]
    for i, c in enumerate('ABC'):
        diario += _resto(f'{ident}{c}', viz, viz10, falta_c if c == 'C' else None)
        cad.append(estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1)))
    dia = M(t, P, '2001-07-10', REPROVADO, 'vizinhas') if dia10 > 280 else []
    caso(ident, 'AM-1 com a K1 (nota de 24/12/2026)', diario, cad, dia + M(t, P, dias_a_mais, REPROVADO, 'vizinhas') + list(extra))


_caso_resto('KB-1', 100.0, 1000.0, _sem10)
_caso_resto('KB-2', 100.0, 100.0, [])
_caso_resto('KB-3', 100.0, 10.0, _sem10)
_caso_resto('KB-4', 100.0, 1000.0, [], falta=20)
_caso_resto('KB-5', 100.0, 1000.0, [], troca=(20, -5.0), extra=M('KB-5T', P, '2001-07-20', REPROVADO, 'faixa'))
_caso_resto('KB-6', 20.0, 90.0, [])
_caso_resto('KB-7', 20.0, 200.0, _sem10)
_caso_resto('KB-8', 100.0, 0.0, [])
_caso_resto('KB-9', 100.0, 1000.0, [], falta_c=25)
_caso_resto('KB-10', 32.0, 75.0, _sem10, viz10=20.0)
_caso_resto('KB-11', 100.0, 1000.0, [], dia10=50.0, falta=20)
_caso_resto('KB-15', 0.0, 120.0, [])


# KB-12 (VV-1): o alvo tem 310 mm no dia 20 (vai para verificação, VB-1) e 290 mm no dia 10. As vizinhas A, B e C, a 22 km ou menos, não têm o dia 20;
# D, E e F, a 89 km ou mais (fora do teste diário, até 75 km), têm o mês completo com 300 mm. O teste diário não julga o dia 20; o dos dias que sobraram
# julga (425 mm contra 300 mm): fica, sem o aviso "não verificado". KB-13: sem o dia de 290 mm o mês está completo, e o teste mensal já o
# julga, como antes. KB-14: falta o dia 25 no alvo: ninguém julga o dia 20, e o aviso sai.
def _caso_resto_verificacao(ident, dia10, falta, aviso):
    t = f'{ident}T'
    diario, cad = _resto(t, 120.0, dia10, falta, (20, 310.0)), [estacao(t, INMET_C, -20.0)]
    for c, la, viz in (('A', -20.1, 120.0), ('B', -20.2, 120.0), ('C', -19.9, 120.0), ('D', -20.8, 300.0), ('E', -20.9, 300.0), ('F', -19.2, 300.0)):
        diario += _resto(f'{ident}{c}', viz, 5.0, 20 if viz == 120.0 else None)
        cad.append(estacao(f'{ident}{c}', INMET_C, la))
    dia = (t, P, '2001-07-20')
    caso(ident, 'AM-1 com a K1 (nota de 24/12/2026); VB-1, l.358; (P4) VV-1', diario, cad,
         M(*dia, VERIFICACAO) + (M(t, P, '2001-07-10', REPROVADO, 'vizinhas') if dia10 > 280 else []),
         avisos=A(*dia) if aviso else (), sem_aviso=() if aviso else A(*dia))


_caso_resto_verificacao('KB-12', 290.0, None, False)
_caso_resto_verificacao('KB-13', 5.0, None, False)
_caso_resto_verificacao('KB-14', 290.0, 25, True)


# ------------------------------------------------------------------ §6 zeros falsos ((Q2) MZ-1, l.486; escolha 9, l.51)
# Janeiros de 2001 a 2006 inteiros em 4 estações. ZF-1: alvo com 120 mm nos janeiros de 2001 a 2005 (média sem o mês
# testado = 120 ≥ 100, com 5 anos) e 0 mm em todos os dias de janeiro de 2006; vizinhas com 120 mm em 2001-2005 e 60,
# 55 e 80 mm em 2006 (todas ≥ 50): janeiro de 2006 do alvo vira "sem dado". No teste mensal de 2006 o alvo (0 mm) não é
# testado por razão (l.180-181), e as vizinhas ficam a razão ≤ 1,46 da mediana. ZF-2: alvo com 95 mm em 2001-2005
# (média 95 < 100): fica.
def _caso_zeros(ident, total_alvo, esperado):
    t = f'{ident}T'
    diario, cad = [], [estacao(t, INMET_C, -20.0)]
    for ano in range(2001, 2007):
        diario += mes_diario(t, INMET_C, ano, 1, 0.0 if ano == 2006 else total_alvo)
    for i, (c, v2006) in enumerate(zip('ABC', (60.0, 55.0, 80.0))):
        cad.append(estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1)))
        for ano in range(2001, 2007):
            diario += mes_diario(f'{ident}{c}', INMET_C, ano, 1, v2006 if ano == 2006 else 120.0)
    caso(ident, '(Q2) MZ-1, l.486; escolha 9, l.51; §6, l.164-165', diario, cad, esperado)


_caso_zeros('ZF-1', 120.0, M('ZF-1T', P, ('2006-01-01', '2006-01-31'), SEM_DADO))
_caso_zeros('ZF-2', 95.0, [])


# ------------------------------------------------------------------ §6 unidades trocadas ((Q4) BU-1, l.500)
# Ano de 2001 inteiro em 4 estações; vizinhas com 100 mm em todo mês; alvo com 666,8 mm (razão 6,668, dentro da faixa
# exata de 10 ÷ 1,5 = 6,6667 a 15, com as bordas dentro). UT-1: 12 meses seguidos: os 365 dias do alvo vão para
# verificação; a verificação (VV-1, l.399) é o teste mensal, que reprova cada mês (|ln 6,668| = 1,90 > ln 2) com o
# código "vizinhas". UT-2: o alvo sem nenhum dia de junho (mês inválido interrompe a sequência: 5 + 6 meses): sem
# verificação; o teste mensal ainda reprova os 11 meses presentes.
def _caso_unidades(ident, sem_junho, esperado):
    t = f'{ident}T'
    diario, cad = [], [estacao(t, INMET_C, -20.0)]
    for mes in range(1, 13):
        if not (sem_junho and mes == 6):
            diario += mes_diario(t, INMET_C, 2001, mes, 666.8)
    for i, c in enumerate('ABC'):
        cad.append(estacao(f'{ident}{c}', INMET_C, -20.0 - 0.1 * (i + 1)))
        for mes in range(1, 13):
            diario += mes_diario(f'{ident}{c}', INMET_C, 2001, mes, 100.0)
    caso(ident, '(Q4) BU-1, l.500; escolha 10, l.52; (P4) VV-1, l.399; (P5) AM-1, l.410', diario, cad, esperado)


_caso_unidades('UT-1', False, M('UT-1T', P, ('2001-01-01', '2001-12-31'), VERIFICACAO)
               + M('UT-1T', P, ('2001-01-01', '2001-12-31'), REPROVADO, 'vizinhas'))
_caso_unidades('UT-2', True, M('UT-2T', P, ('2001-01-01', '2001-05-31'), REPROVADO, 'vizinhas')
               + M('UT-2T', P, ('2001-07-01', '2001-12-31'), REPROVADO, 'vizinhas'))


# ------------------------------------------------------------------ §8 homogeneidade ((Q18), l.562; escolha 14, l.56)
# HG-1: precipitação diária de 1991 a 2010 (240 meses, todos válidos) no alvo T e em 4 vizinhas N1 a N4 (mesma rede,
# 11 a 44 km). Mês k = 0 a 239; padrão periódico p(k) = (0, 1, −1, 0,5, −0,5)[k mod 5] (média zero em cada mês do
# calendário nos 20 anos). Vizinha i: total = clima do mês × exp(a_i·p), a = 0,01; 0,02; 0,03; 0,04. Alvo: total =
# clima do mês × 1,5 × exp(0,1·p + 0,1·[k ≥ 120]): degrau de +0,1 no ln da razão em janeiro de 2001.
# O alvo fica sempre acima das 4 vizinhas (fora da mediana delas); a série do alvo é o padrão periódico (≈ 0,075·p) mais o
# degrau: r1 ≈ 0,1 (n efetivo ≈ 196 de 240); Pettitt: K ≈ 0,76 × 120 × 120 = 10.944, p ≈ 10⁻¹²; SNHT: T ≈ 113, muito
# acima de qualquer valor crítico a 0,01 com 1.000 simulações, qualquer que seja a semente. As duas datas caem a poucos
# meses de janeiro de 2001 (bem dentro de ± 12 meses). A outra combinação (XC-1: sem N1, ficam N2 a N4) tem o mesmo
# degrau: quebra confirmada. Cada lado (120 meses) não tem 72 + 72 meses para uma segunda busca (VQ-1).
# Nas vizinhas, a série é periódica sem degrau (o alvo nunca entra na mediana): nenhuma quebra.
# Saída esperada: todos os dias do alvo de 1991-01-01 a 1999-12-31 reprovados ("homogeneidade", l.191-192); nada no
# alvo de 2002 a 2010; nada nas vizinhas. A janela 2000-01-01 a 2001-12-31 do alvo não é conferida (a data exata da
# quebra depende de contas que não se fazem à mão). Razões mensais do alvo ≤ e^0,58 < 2: o teste mensal não reprova.
# HG-2: o mesmo em 2001 a 2010 (120 meses), com o degrau em janeiro de 2006: não há 72 meses válidos de cada lado
# (l.189; VQ-1): nenhuma marca.
_CLIMA = [180.0, 160.0, 150.0, 90.0, 60.0, 40.0, 30.0, 35.0, 60.0, 110.0, 140.0, 170.0]
_PADRAO = [0.0, 1.0, -1.0, 0.5, -0.5]


def _caso_homog(ident, ano0, anos, k_degrau, esperado, ignorar, climas=_CLIMA):
    t = f'{ident}T'
    viz = [(f'{ident}N{i}', 0.01 * i, -20.0 - 0.1 * i) for i in range(1, 5)]
    diario, cad = [], [estacao(t, INMET_C, -20.0)] + [estacao(c, INMET_C, lat) for c, _a, lat in viz]
    for ano in range(ano0, ano0 + anos):
        for mes in range(1, 13):
            k = 12 * (ano - ano0) + (mes - 1)
            p = _PADRAO[k % 5]
            clima = climas[mes - 1]
            diario += mes_diario(t, INMET_C, ano, mes, clima * 1.5 * math.exp(0.1 * p + (0.1 if k >= k_degrau else 0.0)))
            for c, a, _lat in viz:
                diario += mes_diario(c, INMET_C, ano, mes, clima * math.exp(a * p))
    caso(ident, '(Q18) VQ-1, MQ-1, XC-1, ZR-1, SN-1, EF-1, l.562; §8, l.183-192; escolha 14, l.56', diario, cad,
         esperado, ignorar=ignorar)


_caso_homog('HG-1', 1991, 20, 120, M('HG-1T', P, ('1991-01-01', '1999-12-31'), REPROVADO, 'homogeneidade'),
            ignorar=[('HG-1T', '2000-01-01', '2001-12-31')])
_caso_homog('HG-2', 2001, 10, 60, [], ignorar=[])
# [24/12/2026] HB-1 (nota de 24/12/2026, B1, que muda a ZR-1): os dados do HG-1 com 5 meses do ano a 15 mm: as vizinhas ficam
# abaixo de 30 mm e esses meses não entram na série; sobram 7 × 10 = 70 meses de cada lado do degrau, menos que os 72 da
# VQ-1: nada. HB-2: 4 meses a 15 mm: 80 meses de cada lado: o degrau é achado, como no HG-1.
_SECO5 = [180.0, 160.0, 150.0, 90.0, 15.0, 15.0, 15.0, 15.0, 15.0, 110.0, 140.0, 170.0]
_SECO4 = [180.0, 160.0, 150.0, 90.0, 60.0, 15.0, 15.0, 15.0, 15.0, 110.0, 140.0, 170.0]
_caso_homog('HB-1', 1991, 20, 120, [], ignorar=[], climas=_SECO5)
_caso_homog('HB-2', 1991, 20, 120, M('HB-2T', P, ('1991-01-01', '1999-12-31'), REPROVADO, 'homogeneidade'),
            ignorar=[('HB-2T', '2000-01-01', '2001-12-31')], climas=_SECO4)


# ================================================================================================ GQ-1: rede guardada
# [19/12/2026] Escolha GQ-1 de 17/12/2026 (item (ag) do RASCUNHO_LIMITES_S3_D39.md): a chave 'guardada' no cadastro diz
# quais estações são da rede guardada. Casos escritos à mão ANTES do código. Leituras declaradas (⚠ vão ao responsável):
#  (1) RG-11 (l.239): "a estação guardada não serve de vizinha de nenhuma estação da grade: nem no QC, nem na
#      homogeneidade"; "o QC da própria estação guardada usa as vizinhas da grade". Lida assim: a guardada nunca conta
#      como vizinha (GQ1-a, GQ1-e), nem de outra guardada (GQ1-c, leitura declarada: o texto diz "as vizinhas da grade",
#      não "as vizinhas guardadas"); ela própria é testada pelo QC (GQ1-b).
#  (2) HG-1 (l.253): "a estação da rede guardada não é homogeneizada antes de validar: passa só pelo QC e entra na
#      validação com a série inteira". Lida assim: nenhuma marca "homogeneidade" na guardada (GQ1-d).
#  (3) GQ1-e: a homogeneidade pede as vizinhas do item 8 (D39 l.497 e l.517: com menos de 3,
#      não julgada). Leitura declarada: vale também na homogeneidade (o rascunho diz "vizinhas do item 8", D39 l.517).
#  O caso G-1 (acima) é o contraste de GQ1-a: os mesmos dados com as 3 vizinhas da grade reprovam o alvo.
# GQ1-a: alvo da grade de 300,0 mm em 10/03/2002; 2 vizinhas da grade (até 20,0 mm) e 1 guardada (até 18,0 mm): só 2
#   vizinhas da grade: o alvo não é testado (4c-1, l.176; NV-1): nada reprovado. Se a guardada contasse, seriam 3 e a
#   diferença 300 − 20 = 280 > 269,24 reprovaria o alvo (como no G-1). A guardada C (18,0 mm no dia), testada com as 3 da grade
#   (alvo, A, B), fica: 18 está entre o menor e o maior valor das vizinhas, então a grandeza é 0 mm (GL-1, D39 l.503-504),
#   abaixo de 269,24 mm.
_caso4c('GQ1-a', 'GQ-1 (ag); RG-11, l.239; 4c-1, l.176; (P2) NV-1, l.389',
        [('GQ1aT', INMET_C, -20.0, [5.0, 300.0, 5.0]), ('GQ1aA', INMET_C, -20.1, _peq[0]),
         ('GQ1aB', INMET_C, -20.2, _peq[1]), ('GQ1aC', INMET_C, -20.3, _peq[2], True)], [])
# GQ1-b: o QC da própria guardada: ela tem 300,0 mm em 10/03/2002 e 3 vizinhas da grade (até 20,0 mm): diferença
#   300 − 20 = 280 > 269,24: reprovada ("vizinhas"). As da grade (cada uma só com 2 vizinhas da grade, porque a guardada
#   não conta) não são testadas e ficam. É o controle positivo do QC da guardada: não distingue a RG-11 (com a guardada
#   contando, A, B e C teriam grandeza 0 e a saída seria a mesma); só pega um código que pule o QC da guardada.
_caso4c('GQ1-b', 'GQ-1 (ag); RG-11, l.239 (o QC da guardada usa as vizinhas da grade); 4c-1, l.176',
        [('GQ1bT', INMET_C, -20.0, [5.0, 300.0, 5.0], True), ('GQ1bA', INMET_C, -20.1, _peq[0]),
         ('GQ1bB', INMET_C, -20.2, _peq[1]), ('GQ1bC', INMET_C, -20.3, _peq[2])],
        M('GQ1bT', P, '2002-03-10', REPROVADO, 'vizinhas'))
# GQ1-c (leitura declarada (1)): a guardada de 300,0 mm tem 2 vizinhas da grade e 1 outra guardada: só 2 da grade:
#   não é testada: nada reprovado. (Se a outra guardada contasse, seriam 3 e a diferença 280 reprovaria.)
_caso4c('GQ1-c', 'GQ-1 (ag); RG-11, l.239 ("as vizinhas da grade"), leitura declarada; 4c-1, l.176',
        [('GQ1cT', INMET_C, -20.0, [5.0, 300.0, 5.0], True), ('GQ1cA', INMET_C, -20.1, _peq[0]),
         ('GQ1cB', INMET_C, -20.2, _peq[1]), ('GQ1cC', INMET_C, -20.3, _peq[2], True)], [])


def _caso_homog_g(ident, ano0, anos, k_degrau, guardada_alvo, n_grade, n_guard, pontos, esperado):
    """Como _caso_homog (mesmos dados e mesma conta do alvo e das vizinhas), com 'guardada' à mão: o alvo, e as
    vizinhas i = 1..n_grade da grade e n_grade+1..n_grade+n_guard guardadas."""
    t = f'{ident}T'
    viz = [(f'{ident}N{i}', 0.01 * i, -20.0 - 0.1 * i, i > n_grade) for i in range(1, n_grade + n_guard + 1)]
    diario = []
    cad = [estacao(t, INMET_C, -20.0, guardada=guardada_alvo)] + [estacao(c, INMET_C, lat, guardada=g)
                                                                  for c, _a, lat, g in viz]
    for ano in range(ano0, ano0 + anos):
        for mes in range(1, 13):
            k = 12 * (ano - ano0) + (mes - 1)
            p = _PADRAO[k % 5]
            clima = _CLIMA[mes - 1]
            diario += mes_diario(t, INMET_C, ano, mes, clima * 1.5 * math.exp(0.1 * p + (0.1 if k >= k_degrau else 0.0)))
            for c, a, _lat, _g in viz:
                diario += mes_diario(c, INMET_C, ano, mes, clima * math.exp(a * p))
    caso(ident, pontos, diario, cad, esperado)


# GQ1-d (HG-1, l.253): os mesmos dados do HG-1 (degrau de +0,1 no ln da razão em janeiro de 2001, 4 vizinhas da grade),
#   mas o alvo é da rede guardada: não é homogeneizada: nenhuma marca "homogeneidade" nele. No HG-1 ele sai reprovado
#   de 1991-01-01 a 1999-12-31. As 4 vizinhas (da grade) ficam com 3 vizinhas da grade cada (o alvo guardada não conta) e
#   sem degrau: nada. O QC do alvo guardada com as vizinhas da grade: razões mensais ≤ e^0,58 < 2: fica.
_caso_homog_g('GQ1-d', 1991, 20, 120, True, 4, 0,
              'GQ-1 (ag); HG-1, l.253 (a guardada não é homogeneizada); (Q18) VQ-1, MQ-1, XC-1, SN-1, EF-1, l.562', [])
# GQ1-e (leitura declarada (3)): o alvo da grade, com o mesmo degrau do HG-1, tem 2 vizinhas da grade e 3 guardadas (as
#   guardadas seguem o mesmo padrão sem degrau): só 2 vizinhas da grade: não julgado: nada reprovado. Se as guardadas
#   contassem, seriam 5 vizinhas e o alvo sairia reprovado como no HG-1. As guardadas não são homogeneizadas (HG-1).
#   As 2 vizinhas da grade também ficam sem marca (cada uma com 1 outra da grade mais o alvo = 2: não julgada).
_caso_homog_g('GQ1-e', 1991, 20, 120, False, 2, 3, 'GQ-1 (ag); RG-11, l.239 (a guardada não entra na homogeneidade); '
              'D39 l.497 e l.517 (vizinhas do item 8, mínimo 3)', [])


# [23/12/2026] homogeneidade que alterna (LA-3, nota datada de 23/12/2026), pelo comando do responsável de 23/12/2026
# 10:33:19 UTC. LA-1: 5 estações, degraus em LA0 e LA3 em janeiro de 1999; a lista das quebras alterna entre {LA0, LA1,
# LA2, LA3} e vazia. Antes, depois de 10 voltas, nada saía e nada era avisado; agora ninguém perde dia e LA0 a LA3 levam o
# aviso "homogeneidade não concluída" sobre a série; LA4 (fora das listas) não leva nada.
def _caso_alterna():
    degrau = {3: (96, 0.3), 0: (96, 0.15)}
    diario, cad = [], []
    for i in range(5):
        c = f'LA{i}'
        cad.append(estacao(c, INMET_C, -20.0 - 0.1 * i))
        for ano in range(1991, 2011):
            for mes in range(1, 13):
                k = 12 * (ano - 1991) + mes - 1
                kb, d = degrau.get(i, (10 ** 9, 0.0))
                diario += mes_diario(c, INMET_C, ano, mes, _CLIMA[mes - 1]
                                     * math.exp(0.01 * i * _PADRAO[k % 5] + (d if k >= kb else 0.0)))

    def confere_aviso(marcas):
        probs = []
        for i in range(4):
            for d in ('1991-01-01', '2000-06-15', '2010-12-31'):
                m = marcas.get((f'LA{i}', P, D(d), AVISO))
                if not m or m['códigos'] != {'homogeneidade não concluída'}:
                    probs.append(f'LA{i} {d}: {m}')
        if any(k[0] == 'LA4' for k in marcas):
            probs.append('marca em LA4')
        return probs
    caso('LA-1', 'LA-3: a lista alterna; ninguém perde dia; aviso "homogeneidade não concluída"', diario, cad, [],
         extra=confere_aviso)


_caso_alterna()


def testa_laco():
    """[23/12/2026] LA-3: o laço do item 9 com listas inventadas. `regra`: {excluídas -> {estação: quebras}}. Devolve os
    problemas."""
    from qc_d39 import _laco_homogeneidade
    X, Y, A, B, Z = (('R', n, 'v') for n in 'XYABZ')
    e = lambda *ks: frozenset((k[0], k[1]) for k in ks)                                     # noqa: E731

    def roda(regra, ks=(X, Y)):
        return _laco_homogeneidade(list(ks), lambda k, excl: regra.get(frozenset(excl), {}).get(k, []),
                                   REGRAS['homogeneidade']['voltas_finais'])
    casos = [
        ('estável: nada muda', roda({e(): {X: [5]}, e(X): {X: [5]}}), ({X: 5}, [])),
        ('nenhuma quebra', roda({}), ({}, [])),
        ('para com duas listas seguidas iguais depois de mudar', roda({e(): {X: [5]}, e(X): {X: [5], Y: [8]},
                                                                      e(X, Y): {X: [6], Y: [8]}}), ({X: 6, Y: 8}, [])),
        ('alterna com vazia: só aviso', roda({e(): {X: [5]}, e(X): {}}), ({}, [X])),
        ('todas as voltas, mesma data: reprovada; só em algumas: aviso',
         roda({e(): {X: [5], Y: [3]}, e(X, Y): {X: [5]}, e(X): {X: [2, 5], Y: [3]}}), ({X: 5}, [Y])),
        ('todas as voltas, data diferente: aviso',
         roda({e(): {X: [5], Y: [3]}, e(X, Y): {X: [5]}, e(X): {X: [7], Y: [3]}}), ({}, [X, Y])),
        ('o que só aparece antes das voltas que se repetem não leva nada',
         roda({e(): {Z: [1]}, e(Z): {A: [2]}, e(A): {B: [3]}, e(B): {A: [2]}}, (Z, A, B)), ({}, [A, B])),
    ]
    nomes = [('R', f'S{i:02d}', 'v') for i in range(12)]
    cresce = {e(*nomes[:n]): {k: [n] for k in nomes[:n + 1]} for n in range(12)}
    casos.append(('10 voltas sem repetir nem parar, datas que mudam: ninguém perde dia, aviso', roda(cresce, nomes),
                  ({}, nomes[:10])))
    # [24/12/2026] C1 (nota datada de 24/12/2026): fim das 10 voltas, estação por estação, pelas 4 últimas (7ª a 10ª)
    fim = ('R', 'T', 'v')

    def dez(quebras):
        """A lista cresce em todas as voltas (nunca repete); `quebras`: {volta: meses} da estação T, que entra na lista."""
        regra, excl = {}, frozenset()
        for volta in range(1, 11):
            regra[excl] = {k: [30 + i] for i, k in enumerate(nomes[:volta])}
            if volta in quebras:
                regra[excl][fim] = quebras[volta]
            excl = e(*regra[excl])
        reprova, avisa = roda(regra, nomes + [fim])
        return reprova.get(fim), fim in avisa
    todas = range(1, 11)
    for nome, quebras, esperado in (
            ('a mesma data nas 4 últimas', {v: [9] for v in range(7, 11)}, (9, False)),
            ('a mesma última quebra, com outra antes só numa volta', {**{v: [9] for v in todas}, 8: [3, 9]}, (9, False)),
            ('outra data antes das 4 últimas não conta', {v: [5 if v < 7 else 9] for v in todas}, (9, False)),
            ('data diferente numa das 4 últimas', {v: [5 if v == 7 else 9] for v in todas}, (None, True)),
            ('só em 3 das 4 últimas, inclusive a 10ª', {8: [9], 9: [9], 10: [9]}, (None, True)),
            ('só na 7ª', {7: [9]}, (None, True)),
            ('em todas menos na 10ª', {v: [9] for v in range(1, 10)}, (None, True)),
            ('só antes das 4 últimas', {v: [9] for v in range(1, 7)}, (None, False)),
            ('nunca', {}, (None, False))):
        casos.append((f'10 voltas, C1: {nome}', (dez(quebras), []), (esperado, [])))
    rep, avi = roda({excl: {k: [7] for k in ks} for excl, ks in
                     ((e(*nomes[:n]), nomes[:n + 1]) for n in range(12))}, nomes)
    casos.append(('10 voltas, C1: quem entrou até a 7ª volta sai; quem entrou depois leva o aviso', (rep, avi),
                  ({k: 7 for k in nomes[:7]}, nomes[7:10])))
    return [f'{nome}: {got} em vez de {esp}' for nome, got, esp in casos if (got[0], sorted(got[1])) != esp]


def testa_pettitt():
    """[24/12/2026] Pettitt com o expoente 2 e a autocorrelação medida depois de tirar o degrau candidato (nota datada de
    24/12/2026; muda a EF-1). A conta do p é refeita aqui, à parte; as séries são inventadas, com semente só de teste.
    Devolve os problemas."""
    from qc_d39 import _pettitt, _quebras
    hr, probs = REGRAS['homogeneidade'], []

    def candidato(y):
        us = [abs(sum((a > b) - (a < b) for a in y[:k] for b in y[k:])) for k in range(1, len(y))]
        return us.index(max(us)) + 1, max(us)

    def corta(y):                                 # 72 meses de cada lado, ou não divide
        k = candidato(y)[0]
        return [y[:k], y[k:]] if 72 <= k <= len(y) - 72 else [y]

    def oraculo(y):
        n = len(y)
        k, maior = candidato(y)
        lados = corta(y)
        if len(lados) == 2:
            lados = [z for lado in lados for z in (corta(lado) if len(lado) >= 144 else [lado])]
        res = [x - sum(lado) / len(lado) for lado in lados for x in lado]
        a, b = res[:-1], res[1:]
        ma, mb = sum(a) / len(a), sum(b) / len(b)
        r1 = sum((i - ma) * (j - mb) for i, j in zip(a, b)) / math.sqrt(sum((i - ma) ** 2 for i in a)
                                                                       * sum((j - mb) ** 2 for j in b))
        r1 = min(max(r1, 0.0), 0.95)
        ne = max(n * (1 - r1) / (1 + r1), 3.0)
        return k, min(1.0, 2 * math.exp(-6 * (maior * (ne / n) ** 2) ** 2 / (ne ** 3 + ne ** 2)))

    def ar1(rng, r1, n, degraus):
        """`degraus`: [(primeiro mês, tamanho em desvios somado dali em diante)]."""
        x = [rng.gauss(0, 1)]
        for _ in range(n - 1):
            x.append(r1 * x[-1] + math.sqrt(1 - r1 * r1) * rng.gauss(0, 1))
        return [v + sum(d for ini, d in degraus if i >= ini) for i, v in enumerate(x)]
    rng = random.Random(SEMENTE_TESTE)
    for r1, n, degraus in ((0.0, 150, []), (0.3, 160, [(80, 1.0)]), (0.6, 160, [(20, 5.0)]), (0.6, 300, [(100, 5.0), (200, -5.0)]),
                           (0.6, 300, [(150, 5.0)])):
        y = ar1(rng, r1, n, degraus)
        (k, p), (ko, po) = _pettitt(y, hr), oraculo(y)
        if k != ko or not math.isclose(p, po, rel_tol=1e-9, abs_tol=1e-300):
            probs.append(f'p do Pettitt (r1 {r1}, {n} meses, degraus {degraus}): {(k, p)} em vez de {(ko, po)}')
    cache = {}

    def acusadas(r1, n, degraus):
        return sum(bool(_quebras(dict(enumerate(ar1(rng, r1, n, degraus))), hr, REGRAS['semente'], cache)) for _ in range(100))
    falsas = acusadas(0.6, 252, [])
    if falsas > 5:
        probs.append(f'sem degrau, autocorrelação 0,6: {falsas} de 100 séries acusadas (até 5)')
    # a quebra muito grande não pode sumir pela própria correção; nem o período ruim que volta ao normal. Neste, as duas pontas
    # são iguais, e o Pettitt e o SNHT às vezes escolhem uma cada (> 12 meses): já era assim com o expoente 1,5
    for nome, r1, n, degraus, minimo in (('degrau de 5 desvios', 0.3, 252, [(126, 5.0)], 95),
                                         ('degrau de 5 desvios', 0.6, 252, [(126, 5.0)], 95),
                                         ('período ruim de 5 desvios que volta ao normal', 0.6, 360, [(120, 5.0), (240, -5.0)], 80)):
        achadas = acusadas(r1, n, degraus)
        if achadas < minimo:
            probs.append(f'{nome}, autocorrelação {r1}: {achadas} de 100 séries acusadas ({minimo} ou mais)')
    return probs


# ================================================================================================ comparação
def para_data(x):
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    if isinstance(x, str):
        return date.fromisoformat(x[:10])
    if hasattr(x, 'date'):                      # pandas.Timestamp e semelhantes
        return x.date()
    raise ValueError(f'data não reconhecida: {x!r}')


def linhas_da_saida(saida):
    if hasattr(saida, 'to_dict'):
        saida = saida.to_dict('records')
    return list(saida)


def marcas_por_dia(linhas):
    marcas = {}
    for lin in linhas:
        a = para_data(lin['data_inicial'])
        fim = lin.get('data_final')
        b = para_data(fim) if fim not in (None, '') else a
        for d in intervalo(a, b):
            k = (lin['estação'], lin['variável'], d, lin['ação'])
            m = marcas.setdefault(k, {'códigos': set(), 'marcado_por': set()})
            m['códigos'].add(lin.get('código'))
            m['marcado_por'].add(lin.get('marcado_por'))
    return marcas


def _mostra(conj, n=6):
    lista = sorted(conj, key=lambda k: (k[0], k[1], k[2], k[3]))
    txt = '; '.join(f'{e} | {v} | {d.isoformat()} | {a}' for e, v, d, a in lista[:n])
    return txt + (f' ... (+{len(lista) - n})' if len(lista) > n else '')


def compara(c, saida):
    probs = []
    marcas = marcas_por_dia(linhas_da_saida(saida))

    def ignorado(k):
        return any(k[0] == e and a <= k[2] <= b for e, a, b in c['ignorar'])

    obtidas = {k for k in marcas if k[3] != AVISO and not ignorado(k)}
    esperadas = {}
    for e, v, d, a, cod in c['esperado']:
        esperadas[(e, v, d, a)] = cod
    falta = set(esperadas) - obtidas
    sobra = obtidas - set(esperadas)
    if falta:
        probs.append(f'{len(falta)} marca(s) esperada(s) não saíram: {_mostra(falta)}')
    if sobra:
        probs.append(f'{len(sobra)} marca(s) a mais: {_mostra(sobra)}')
    errados = {k for k, cod in esperadas.items() if cod != QUALQUER and k in marcas and marcas[k]['códigos'] != {cod}}
    if errados:
        k0 = sorted(errados, key=lambda k: (k[0], k[1], k[2], k[3]))[0]
        probs.append(f'{len(errados)} marca(s) com código errado; ex.: {k0[0]} {k0[1]} {k0[2]} {k0[3]}: '
                     f'{sorted(map(str, marcas[k0]["códigos"]))} em vez de {esperadas[k0]!r}')
    avisos = {k for k in marcas if k[3] == AVISO}
    faltam_av = {(e, v, d, AVISO) for e, v, d in c['avisos']} - avisos
    if faltam_av:
        probs.append(f'{len(faltam_av)} aviso(s) "não verificado" esperado(s) não saíram: {_mostra(faltam_av)}')
    proibidos = {(e, v, d, AVISO) for e, v, d in c['sem_aviso']} & avisos
    if proibidos:
        probs.append(f'aviso que não devia sair: {_mostra(proibidos)}')
    if c['extra']:
        probs += c['extra'](marcas)
    return probs


# ================================================================================================ execução
def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        from qc_d39 import qc                    # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import qc_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético do QC da emenda 3 do D39 (IT-1): {len(CASOS)} casos\n')
    try:                                                              # [23/12/2026] LA-3
        ruins = testa_laco()
    except (Exception, SystemExit) as e:
        ruins = [f'{type(e).__name__}: {e}']
    print(('PASSOU' if not ruins else 'FALHOU') + '  [LA-laço] o laço do item 9 com listas inventadas'
          + ''.join(f'\n        {x}' for x in ruins))
    if ruins:
        falhas.append('LA-laço')
    try:                                                              # [24/12/2026] Pettitt da nota de 24/12/2026
        ruins = testa_pettitt()
    except (Exception, SystemExit) as e:
        ruins = [f'{type(e).__name__}: {e}']
    print(('PASSOU' if not ruins else 'FALHOU') + '  [PT-1] Pettitt: a conta do p, alarme falso e quebra muito grande'
          + ''.join(f'\n        {x}' for x in ruins))
    if ruins:
        falhas.append('PT-1')
    for c in CASOS:
        diario, cad, regras = copy.deepcopy(c['diario']), copy.deepcopy(c['cadastro']), copy.deepcopy(REGRAS)
        rot = f'[{c["id"]}] {c["pontos"]}'
        try:
            saida = qc(diario, cad, regras)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        qc levantou NotImplementedError ({e}): função vazia (IT-1, item (c))')
            continue
        except (Exception, SystemExit) as e:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        qc levantou {type(e).__name__}: {e}')
            continue
        try:
            probs = compara(c, saida)
        except (Exception, SystemExit) as e:
            probs = [f'saída fora do formato da IT-1: {type(e).__name__}: {e}']
        if diario != c['diario'] or cad != c['cadastro']:
            probs.append('a função alterou a entrada (diario ou cadastro)')
        if regras != REGRAS:
            probs.append('a função alterou o dicionário regras')
        if probs:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}')
            for p in probs:
                print(f'        {p}')
        else:
            passou += 1
            print(f'PASSOU  {rot}')
    print()
    print(f'Casos: {len(CASOS)}; passaram: {passou}; falharam: {len(falhas)}'
          + (f' (NotImplementedError em {nao_impl}: rodada contra a função vazia, IT-1 item (c))' if nao_impl else ''))
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
