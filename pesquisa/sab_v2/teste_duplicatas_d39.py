# [17/12/2026] Teste sintético da etapa das duplicatas do D39 (§2b.2 item 2, emenda 3), pela TD-1 em (Q20).
# Escrito ANTES do código da etapa (regra 5 do CLAUDE.md; D39 l.4 e l.232-233; LD-1 em (Q19),
# pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md l.568, escolha do responsável na l.573; (Q20) l.577-650, com as
# escolhas MF-1, DE-1, CE-1, FI-1, VM-1, SR-1, PM-1, OD-2, CN-1, TD-1 e RT-1 do responsável de 17/12/2026 01:43:12 UTC,
# l.585 a l.646). O teste é o "oráculo": cada caso traz dados plantados pequenos e a saída esperada ESCRITA À MÃO a
# partir do texto do rascunho com as escolhas; as contas estão no comentário de cada caso; as distâncias (haversine,
# raio de 6.371,0 km) foram conferidas em calculadora fora do repositório. A etapa não sorteia nada (o §1 e as DA2-1 a
# DA6-1 não têm sorteio; TD-1, l.634): este teste NÃO usa semente.
# SEM Earth Engine, sem rede, sem dado real, sem gravar nada. Só a biblioteca padrão do Python.
#
# Autorização: "pode" do responsável de 17/12/2026, 06:09:09 UTC (03h09 de Brasília; toque em "Escrever o teste", em
# resposta ao cartão "Posso escrever o teste da etapa das duplicatas e tirar os 5 casos do teste do controle de
# qualidade?"): escrever este teste pela TD-1 em (Q20) (os casos DUP-1 a DUP-5 com a mesma saída esperada e os casos
# novos da TD-1, saída esperada escrita à mão, sem semente), o módulo pesquisa/sab_v2/duplicatas_d39.py só com a função
# duplicatas vazia, que levanta NotImplementedError (MF-1), e, pela RT-1, tirar os casos DUP-1 a DUP-5 do
# pesquisa/sab_v2/teste_qc_d39.py, com nota datada no cabeçalho dizendo para onde foram. O mesmo "pode" diz que NÃO roda
# os testes, não escreve o código, não grava no protocolo, não dispara a fila nem vai ao Earth Engine.
# RODAR ESTE TESTE PEDE "PODE" PRÓPRIO DO RESPONSÁVEL. A primeira rodada é contra a função vazia (TD-1, como a IT-1,
# item (c), l.467): todos os casos falham com NotImplementedError, e essa rodada fica registrada.
#
# Rodar (só com "pode"): python3 pesquisa/sab_v2/teste_duplicatas_d39.py
# Sai com código 0 só se todos os casos passarem; com código 1 se algum falhar (inclusive por NotImplementedError).
#
# Fontes (validacoes-2 em 45507256): RASCUNHO_EMENDA3_D39.md §1 l.94-110, §2 l.112-117, escolha 3 l.45, 2B l.302,
# tolerâncias l.303, 3A l.305, 4A l.306, DA2-1 a DA6-1 l.312-342 (escolhas nas l.316, 322, 328, 336 e 342), DF-1 l.361
# (escolha l.367), TR-1 l.453 (escolha l.457), MH-1 l.460 (escolha l.464), OC-1 l.503 (escolha l.506), (Q19) LD-1
# l.566-576, (Q20) l.577-650; ESPECIFICACAO_CRUZAMENTO_ESTACOES_2026-12-13.md l.33-38; precedente
# qc_2b2/scripts/03_pares.py (l.1-9, 72, 87, 90) e o cabeçalho do qc_2b2/PAREAMENTOS.csv (16 colunas); molde de estilo
# e de execução: pesquisa/sab_v2/teste_qc_d39.py.
#
# ------------------------------------------------------------------------------------------------ formato (leitura)
# A (Q20) fixa as entradas e as colunas das saídas, não o tipo do contêiner nem a grafia das chaves. Leitura declarada
# deste teste (⚠ no MAPA.md, vai ao responsável). Onde houver tabela, vale lista de dicionários ou objeto com
# .to_dict('records').
#   diario       = DE-1 (l.589): o MESMO formato do `diario` do teste do QC (teste_qc_d39.py, cabeçalho "formato
#                  (leitura)"): 'estação', 'rede', 'data' (datetime.date, a data NOMINAL do arquivo), 'variável' (nome
#                  do dicionário do SAB), 'valor' (float, na unidade do SAB: mm, °C, %, m/s, MJ m⁻² d⁻¹), 'status_ana',
#                  'horas_com_dado' (None nas séries diárias por natureza; nas horárias, as horas do dia). Dia ausente
#                  no arquivo = sem linha.
#   cadastro     = CE-1 (l.594): o `cadastro` do teste do QC mais 'operadora', 'código_OMM' e 'código_ICAO' (texto;
#                  '' quando a fonte não traz).
#   fichas       = FI-1 (l.599): lista de dicionários com 'rede', 'variável', 'unidade' (do valor diário no arquivo)
#                  e 'passo' (na unidade do arquivo; None se a ficha não o dá). O 'valor' do diario está na unidade do
#                  SAB; a unidade da ficha só serve para levar o passo a MJ m⁻² d⁻¹ (TR-1), pelo fator do `regras` ⚠.
#   vento_medido = VM-1 (l.604): lista de dicionários com 'estação', 'rede', 'data', 'velocidade_medida' (m/s, como
#                  no arquivo, antes da eq. 47) e 'altura_m' (None se o metadado não tem).
#   regras       = o dicionário REGRAS abaixo: as chaves de duplicatas do `regras` da IT-1 (as mesmas do REGRAS do
#                  teste_qc_d39.py, com os mesmos valores) e as chaves novas que a (Q20) lista em "Comum às opções"
#                  (l.578). ⚠ Só as chaves que a etapa lê, não o dicionário inteiro do QC.
#   saída        = ⚠ um dicionário {'séries_retiradas': ..., 'pareamento': ..., 'contagens': ...}; aceita-se também a
#                  tupla (séries retiradas, pareamento, contagens), nessa ordem.
#     séries retiradas (SR-1, l.611): 'estação', 'rede', 'variável', 'data_inicial', 'data_final', 'teste' (sempre
#                  "duplicatas"), 'ação' (sempre "reprovado"), 'código' (sempre "duplicata"), 'marcado_por'
#                  ("<rede>:<código>" da série que fica ⚠ grafia).
#     pareamento (PM-1, l.617): cada linha com exatamente 23 colunas: as 16 do PAREAMENTOS.csv com os mesmos nomes, e
#                  'variavel', 'tolerancia', 'mesma_fonte', 'altura_a', 'altura_b' e as duas colunas da fração de
#                  idênticos em +1 e em −1 dia (⚠ a PM-1 não dá o nome delas: só se confere que a linha tem 23
#                  colunas). 'fonte_a'/'fonte_b' trazem a rede como no diario ⚠; 'fonte_original' e
#                  'reprovada_por_este_par' trazem "<rede>:<código>" ⚠ (em 11/12, "INMET_CONV:83997").
#     contagens (CN-1, l.628): uma linha por rede e variável, com 'rede', 'variável', 'duplicatas', 'inconclusivas',
#                  'co_localizadas', 'novas', 'faixa_5_km', 'faixa_10_km' e 'pares_A_DECIDIR' ⚠ (a CN-1 fixa os
#                  números, não os nomes).
# Como o teste compara:
#   - séries retiradas: o conjunto de linhas (as 9 colunas) tem de ser IGUAL ao esperado (nada a mais, nada a menos);
#     a ordem das linhas não é conferida;
#   - pareamento: o conjunto de pares (as duas séries, sem ordem entre a e b, e a variável) tem de ser IGUAL ao
#     esperado; em cada par, só as colunas que as escolhas fixam: dist_km (± 0,0005 km, para aceitar o arredondamento
#     de 3 casas de 11/12), dias_comuns, r e frac_identicos (± 0,00005, para aceitar 4 casas; ou só o lado de 0,99 onde
#     o caso o diz), decisao, fonte_original (só nas duplicatas entre fontes), reprovada_por_este_par (vazia = None ou
#     ''), observacao (só nas NAO_DUPLICATA: tem de conter "co-localizado, instrumentos diferentes"), tolerancia,
#     mesma_fonte (⚠ leitura: mesma rede) e, na velocidade do vento, altura_a e altura_b de cada lado. Não comparados:
#     operadora_b (depende de qual lado é o b), regra_original (texto livre em 11/12), as colunas de ±1 dia, r e
#     frac_identicos nos pares INCONCLUSIVO;
#   - contagens: só as linhas e as colunas que o caso lista;
#   - a entrada não pode ser alterada pela função.
#
# ------------------------------------------------------------------------------------------------ fora deste teste
#   - 3A (l.305; PM-1: decisao VERIFICAR_COORDENADA no par ligado só pelo código OMM ou ICAO a mais de 1 km): não está
#     na lista de casos da TD-1 (l.634). ⚠
#   - TR-1 sem passo na ficha (menor intervalo positivo entre valores distintos da estação): não está na lista da TD-1;
#     todos os casos de radiação solar trazem o passo. ⚠
#   - OD-2, parte de quem chama (parar a rodada antes de qc() com par "A_DECIDIR"): não é saída da função; o teste só
#     confere que a função devolve as tabelas e não levanta erro (casos FO-3 e AT-2).
#   - par INMET convencional × INMET automática (⚠ da (Q20), l.624: mesma fonte ou entre fontes não está escrito):
#     nenhum caso.
#   - DA4-1 (tamanho mínimo provisório): é de outra etapa; não muda o par.
#   - status da ANA nas duplicatas (§1 item 6: "valor ≥ 0 com qualquer status"): todos os casos da ANA convencional
#     têm status 1.
#   - uma cópia reprovada uma só vez quando é duplicata de duas séries (QC_2B2_PARCIAL.md l.81): não está na TD-1.
import copy
import math
import os
import sys
from datetime import date, datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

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
ANA_T = 'ANA telemétrica'
GHCN_D = 'GHCN-Daily'
GHCNH = 'GHCNh'
COLOC = 'co-localizado, instrumentos diferentes'
A_DECIDIR = 'A_DECIDIR'

# ------------------------------------------------------------------------------------------------ regras (nada embutido)
REGRAS = {
    'duplicatas': {
        # as mesmas chaves e valores do REGRAS['duplicatas'] do teste_qc_d39.py (§1, l.94-110; 2B e tolerâncias,
        # l.302-303; DF-1, l.367; OC-1, l.506)
        'distância_máxima_km': 1.0, 'dias_em_comum_mínimo': 365, 'fração_de_idênticos_mínima': 0.99,
        'r_mínimo_só_precipitação': 0.99,
        'tolerância_de_idêntico': {P: 0.05, TX: 0.05, TN: 0.05, UR: 0.5, VT: 0.05},     # ESP l.37 (provisórias)
        # chaves novas da (Q20), "Comum às opções" (l.578):
        'folga_de_arredondamento': 1e-6,              # "idêntico" = |diferença| ≤ tolerância + 10⁻⁶ (03_pares.py l.72)
        'texto_da_operadora_INMET': 'INMET',          # CE-1 (l.594; 03_pares.py l.87)
        # escolha 3 (l.45): os 3 pares, com o INMET como original (a primeira série de cada par é a que fica)
        'pares_da_escolha_3': [((INMET_C, '82184'), (ANA_C, '152003')),
                               ((INMET_C, '83225'), (ANA_C, '1238029')),
                               ((INMET_C, '83867'), (ANA_C, '2649021'))],
        # ⚠ leitura: as redes de cada fonte, para o §2 e a DA5-1 (l.336), escritas aqui para nada ficar no código
        'redes_do_INMET': [INMET_C, INMET_A], 'redes_da_ANA': [ANA_C, ANA_T], 'redes_do_GHCN': [GHCN_D, GHCNH],
        'faixas_informativas_km': [5.0, 10.0],        # 1A (ESP l.33), CN-1 (l.628)
        'fator_para_MJ_m2_d': {'kJ m-2': 0.001, 'MJ m-2': 1.0},   # TR-1 (l.453) ⚠ leitura: leva o passo a MJ
    },
    'raio_da_terra_km': 6371.0,                       # §1 item 8 (l.107)
    'horas_mínimas_do_dia': 22,                       # (P12) MH-1, l.464
}

# Ficha de cada fonte (FI-1): o passo só se usa na radiação solar; nas outras variáveis fica None (nenhuma ficha do
# FONTES.md traz ainda o passo; a tolerância delas vem do `regras`).
FICHAS = [
    {'rede': INMET_C, 'variável': P, 'unidade': 'mm', 'passo': None},
    {'rede': INMET_C, 'variável': TX, 'unidade': '°C', 'passo': None},
    {'rede': INMET_C, 'variável': TN, 'unidade': '°C', 'passo': None},
    {'rede': ANA_C, 'variável': P, 'unidade': 'mm', 'passo': None},
    {'rede': ANA_T, 'variável': P, 'unidade': 'mm', 'passo': None},
    {'rede': INMET_A, 'variável': TX, 'unidade': '°C', 'passo': None},
    {'rede': INMET_A, 'variável': VT, 'unidade': 'm/s', 'passo': None},
    {'rede': INMET_A, 'variável': RS, 'unidade': 'kJ m-2', 'passo': 1.0},     # TR-1: 1 kJ m⁻² = 0,001 MJ m⁻²
    {'rede': GHCNH, 'variável': TX, 'unidade': '°C', 'passo': None},
    {'rede': GHCNH, 'variável': VT, 'unidade': 'm/s', 'passo': None},
    {'rede': GHCNH, 'variável': RS, 'unidade': 'MJ m-2', 'passo': 0.01},      # TR-1: 0,01 MJ m⁻²
    {'rede': GHCN_D, 'variável': TX, 'unidade': '°C', 'passo': None},
    {'rede': GHCN_D, 'variável': TN, 'unidade': '°C', 'passo': None},
]

# Distâncias (haversine, R = 6.371,0 km; conferidas em calculadora fora do repositório). Todas as estações dos casos
# estão na mesma longitude (45° W); com Δλ = 0, a haversine dá d = R·Δφ (em radianos):
#   Δφ = 0,005°:  6.371,0 × 0,005 × π/180 = 0,555975 km (≤ 1 km: par)
#   Δφ = 0,0099°: 6.371,0 × 0,0099 × π/180 = 1,100830 km (> 1 km: não é par)
D_0005 = 0.555975
LAT0, LON0 = -20.0, -45.0
LAT1 = -20.005          # 0,555975 km ao sul de LAT0


# ------------------------------------------------------------------------------------------------ ajudas (só montam dados)
def D(s):
    return s if isinstance(s, date) else date.fromisoformat(s)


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


def estacao(cod, rede, lat, lon=LON0, alt=800.0, uf='MG', regiao='Sudeste', operadora='', omm='', icao=''):
    return {'estação': cod, 'rede': rede, 'latitude': lat, 'longitude': lon, 'altitude': alt,
            'UF': uf, 'região': regiao, 'trocas_de_metadado': [],
            'operadora': operadora, 'código_OMM': omm, 'código_ICAO': icao}


# Igual ao _ano_ciclo do teste_qc_d39.py (os dados de DUP-1 a DUP-5 saem iguais), com três argumentos a mais, que só os
# casos novos usam (fator, status e horas; com os valores padrão, nada muda).
def _ano_ciclo(cod, var, base, ano=2001, n=365, rede=INMET_C, soma=0.0, so_dias_com_precipitacao=False,
               fator=1.0, status=None, horas=None):
    vals = ciclo(base, n)
    if var == P:
        vals[0] = 0.0
    if fator != 1.0:
        vals = [v * fator for v in vals]
    if soma:
        vals = [v + soma if (not so_dias_com_precipitacao or v > 0) else v for v in vals]
    return serie(cod, rede, var, f'{ano}-01-01', vals, status=status, horas=horas)


def SR(est, rede, var, ini, fim, fica):
    """Linha esperada das séries retiradas (SR-1); 'fica' = (rede, código) da série que fica."""
    return (est, rede, var, D(ini), D(fim), 'duplicatas', 'reprovado', 'duplicata', f'{fica[0]}:{fica[1]}')


def PAR(a, b, var, **col):
    """Par esperado no pareamento (PM-1); a e b = (rede, código), sem ordem; col = só as colunas comparadas."""
    return {'chave': (frozenset([a, b]), var), 'col': col}


def rot(rede_cod):
    return f'{rede_cod[0]}:{rede_cod[1]}'


CASOS = []


def caso(ident, pontos, diario, cadastro, series, pares, contagens=None, vento=(), grupo='novo'):
    CASOS.append({'id': ident, 'pontos': pontos, 'diario': diario, 'cadastro': cadastro, 'fichas': FICHAS,
                  'vento': list(vento), 'series': set(series), 'pares': list(pares),
                  'contagens': dict(contagens or {}), 'grupo': grupo})


# ================================================================================================ casos
# ------------------------------------------------------------------ movidos do teste_qc_d39.py (RT-1, l.642)
# Mesmos dados e mesma saída esperada de teste_qc_d39.py l.737-780 (commit b5ab77b9): saem DP01, "8000", nenhuma, DR02
# e a temperatura máxima do ar de DT02; agora nas tabelas da (c) da (Q20), com o pareamento esperado de cada um.
# Pares a 0,555975 km (≤ 1 km), mesma rede (DF-1, l.367: as regras de duplicata valem dentro da mesma fonte; no par
# duplicado fica a série com mais dias com dado e, no empate, o menor código, OC-1, l.506). Nos pares da mesma fonte
# a coluna fonte_original não é comparada (a DF-1 não nomeia fonte original) ⚠.
_c10 = [4.0, 0.0, 9.5, 2.2, 0.0, 15.0, 6.8, 0.0, 11.3, 1.7]
# Contas do ciclo de 10 dias (usadas abaixo): soma 50,5; média 5,05; zeros nas posições 1, 4 e 7.
# Em 365 dias a partir de 1º/01 com o 1º dia trocado por 0: 36 ciclos (360 dias) com 3 zeros = 108; dias 360 a 364
# (posições 0 a 4: 4,0; 0,0; 9,5; 2,2; 0,0) = 2 zeros; mais o 1º dia (4,0 → 0,0) = 1: 111 zeros; 254 dias com
# precipitação.

# DUP-1 (DF-1, l.367; §1 itens 2, 4 e 5, l.97-101): DP01 e DP02 iguais em 2001 (365 dias em comum, 100% idênticos,
# r = 1); DP02 tem também janeiro de 2002 (396 dias com dado contra 365): fica DP02; DP01 sai inteira ("duplicata"),
# de 2001-01-01 a 2001-12-31.
_d = _ano_ciclo('DP01', P, _c10) + _ano_ciclo('DP02', P, _c10) + serie('DP02', INMET_C, P, '2002-01-01', ciclo(_c10, 31))
caso('DUP-1', 'DF-1, l.367; §1, l.97-101', _d,
     [estacao('DP01', INMET_C, LAT0), estacao('DP02', INMET_C, LAT1)],
     [SR('DP01', INMET_C, P, '2001-01-01', '2001-12-31', (INMET_C, 'DP02'))],
     [PAR((INMET_C, 'DP01'), (INMET_C, 'DP02'), P, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=1.0,
          decisao='DUPLICATA_IDENTICOS', reprovada_por_este_par=rot((INMET_C, 'DP01')), tolerancia=0.05,
          mesma_fonte=True)],
     grupo='movido')
# DUP-2 ((Q5) OC-1, l.506; DF-1): '15999' e '8000' iguais, mesmos 365 dias: empate; fica o menor código em texto byte a
# byte ('1' < '8': '15999'); sai '8000' (pela ordem numérica, a OC-2 não escolhida, sairia '15999').
_d = _ano_ciclo('15999', P, _c10) + _ano_ciclo('8000', P, _c10)
caso('DUP-2', '(Q5) OC-1, l.506; DF-1, l.367', _d,
     [estacao('15999', INMET_C, LAT0), estacao('8000', INMET_C, LAT1)],
     [SR('8000', INMET_C, P, '2001-01-01', '2001-12-31', (INMET_C, '15999'))],
     [PAR((INMET_C, '15999'), (INMET_C, '8000'), P, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=1.0,
          decisao='DUPLICATA_IDENTICOS', reprovada_por_este_par=rot((INMET_C, '8000')), tolerancia=0.05,
          mesma_fonte=True)],
     grupo='movido')
# DUP-3 (§1 item 2, l.97; ⚠ do (DF), l.364): iguais em só 300 dias em comum (< 365): INCONCLUSIVO: as duas ficam.
# (r e frac_identicos não comparados no par inconclusivo.)
_d = _ano_ciclo('DI01', P, _c10, n=300) + _ano_ciclo('DI02', P, _c10, n=300)
caso('DUP-3', '§1 item 2, l.97; (DF), l.364', _d,
     [estacao('DI01', INMET_C, LAT0), estacao('DI02', INMET_C, LAT1)],
     [],
     [PAR((INMET_C, 'DI01'), (INMET_C, 'DI02'), P, dist_km=D_0005, dias_comuns=300, decisao='INCONCLUSIVO',
          reprovada_por_este_par='', tolerancia=0.05, mesma_fonte=True)],
     grupo='movido')
# DUP-4 (§1 item 5, l.100-101; DF-1): DR02 = DR01 + 0,3 mm nos dias com precipitação (254 dias): não idênticos
# (0,3 > 0,05 mm); idênticos só os 111 dias de 0 mm: frac_identicos = 111/365 = 0,304110 < 0,99.
# r à mão, num ciclo de 10 dias (A = o ciclo; I = 1 nos dias com precipitação, média 0,7, variância 0,21;
# B = A + 0,3·I): var(A) = 512,91/10 − 5,05² = 25,7885; cov(A, I) = E[A] − E[A]·E[I] = 5,05 × 0,3 = 1,515;
# cov(A, B) = 25,7885 + 0,3 × 1,515 = 26,2430; var(B) = 25,7885 + 2 × 0,3 × 1,515 + 0,09 × 0,21 = 26,7164;
# r = 26,2430 / √(25,7885 × 26,7164) = 26,2430 / 26,2484 = 0,99980. Os 365 dias (36,5 ciclos e o 1º dia em 0) mudam
# pouco esse número: r ≥ 0,99 com folga (só o lado de 0,99 é comparado): DUPLICATA_R; mesmos dias: fica o menor
# código, DR01; sai DR02.
_d = _ano_ciclo('DR01', P, _c10) + _ano_ciclo('DR02', P, _c10, soma=0.3, so_dias_com_precipitacao=True)
caso('DUP-4', '§1 item 5, l.100-101; DF-1, l.367; (Q5) OC-1, l.506', _d,
     [estacao('DR01', INMET_C, LAT0), estacao('DR02', INMET_C, LAT1)],
     [SR('DR02', INMET_C, P, '2001-01-01', '2001-12-31', (INMET_C, 'DR01'))],
     [PAR((INMET_C, 'DR01'), (INMET_C, 'DR02'), P, dist_km=D_0005, dias_comuns=365, r=('>=', 0.99),
          frac_identicos=111 / 365, decisao='DUPLICATA_R', reprovada_por_este_par=rot((INMET_C, 'DR02')),
          tolerancia=0.05, mesma_fonte=True)],
     grupo='movido')
# DUP-5 (DA2-1, l.316; 2B, l.302; DF-1): temperatura máxima do ar idêntica nas duas (365 dias): DUPLICATA_IDENTICOS;
# empate de dias: fica DT01, o menor código; sai só a temperatura máxima do ar de DT02. Temperatura mínima do ar de
# DT02 = DT01 + 0,3 °C em todos os dias: frac_identicos = 0 (0,3 > 0,05 °C); r = 1 (soma constante), mas o r ≥ 0,99
# não vale nas variáveis do ar (2B; PM-1: o r é calculado em todas as variáveis, só decide na precipitação):
# NAO_DUPLICATA, "co-localizado, instrumentos diferentes"; a mínima das duas fica.
_txc = [28.1, 29.4, 30.2, 27.6, 31.0, 29.9, 28.8]
_tnc = [16.2, 17.0, 15.4, 18.1, 16.8]
_d = (_ano_ciclo('DT01', TX, _txc) + _ano_ciclo('DT02', TX, _txc)
      + _ano_ciclo('DT01', TN, _tnc) + _ano_ciclo('DT02', TN, _tnc, soma=0.3))
caso('DUP-5', 'DA2-1, l.316; 2B, l.302; DF-1, l.367', _d,
     [estacao('DT01', INMET_C, LAT0), estacao('DT02', INMET_C, LAT1)],
     [SR('DT02', INMET_C, TX, '2001-01-01', '2001-12-31', (INMET_C, 'DT01'))],
     [PAR((INMET_C, 'DT01'), (INMET_C, 'DT02'), TX, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=1.0,
          decisao='DUPLICATA_IDENTICOS', reprovada_por_este_par=rot((INMET_C, 'DT02')), tolerancia=0.05,
          mesma_fonte=True),
      PAR((INMET_C, 'DT01'), (INMET_C, 'DT02'), TN, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=0.0,
          decisao='NAO_DUPLICATA', observacao=COLOC, reprovada_por_este_par='', tolerancia=0.05, mesma_fonte=True)],
     grupo='movido')

# ------------------------------------------------------------------ casos novos da TD-1 (l.634)
# FO-1 (§2, l.113; CE-1, l.594): IA01 (INMET convencional) e 1900001 (ANA convencional, operadora "INMET"), a
# 0,555975 km, precipitação igual em 2001 (365 dias em comum, 100% idênticos, r = 1): DUPLICATA_IDENTICOS; original =
# a do INMET; sai a da ANA, MESMO com mais dias (a ANA tem também janeiro de 2002: 396 dias; a regra entre fontes é a
# da fonte original, não a da DF-1). A série que sai vai de 2001-01-01 a 2002-01-31.
# Contagens (CN-1): na ANA convencional × precipitação, 1 duplicata e 0 nova (tem outra a ≤ 1 km).
_d = (_ano_ciclo('IA01', P, _c10)
      + _ano_ciclo('1900001', P, _c10, rede=ANA_C, status=1)
      + serie('1900001', ANA_C, P, '2002-01-01', ciclo(_c10, 31), status=1))
caso('FO-1', '§2, l.113; CE-1, l.594; SR-1, l.611; PM-1, l.617; CN-1, l.628', _d,
     [estacao('IA01', INMET_C, LAT0), estacao('1900001', ANA_C, LAT1, operadora='INMET')],
     [SR('1900001', ANA_C, P, '2001-01-01', '2002-01-31', (INMET_C, 'IA01'))],
     [PAR((INMET_C, 'IA01'), (ANA_C, '1900001'), P, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=1.0,
          decisao='DUPLICATA_IDENTICOS', fonte_original=rot((INMET_C, 'IA01')),
          reprovada_por_este_par=rot((ANA_C, '1900001')), tolerancia=0.05, mesma_fonte=False)],
     contagens={(ANA_C, P): {'duplicatas': 1, 'novas': 0}})

# FO-2 (escolha 3, l.45; §2, l.114-117; CE-1): um dos 3 pares da escolha 3, 82184 (INMET convencional) × 152003 (ANA
# convencional, operadora "DEPV", que não é a rede de nenhuma das duas): dados sintéticos, precipitação igual em 2001
# (365 dias em comum, 100% idênticos, r = 1): DUPLICATA_IDENTICOS; pela escolha 3 (no `regras`), original = 82184;
# sai 152003, mesmo com mais dias (janeiro de 2002 a mais): de 2001-01-01 a 2002-01-31.
_d = (_ano_ciclo('82184', P, _c10)
      + _ano_ciclo('152003', P, _c10, rede=ANA_C, status=1)
      + serie('152003', ANA_C, P, '2002-01-01', ciclo(_c10, 31), status=1))
caso('FO-2', 'escolha 3, l.45; §2, l.114-117; CE-1, l.594', _d,
     [estacao('82184', INMET_C, LAT0), estacao('152003', ANA_C, LAT1, operadora='DEPV')],
     [SR('152003', ANA_C, P, '2001-01-01', '2002-01-31', (INMET_C, '82184'))],
     [PAR((INMET_C, '82184'), (ANA_C, '152003'), P, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=1.0,
          decisao='DUPLICATA_IDENTICOS', fonte_original=rot((INMET_C, '82184')),
          reprovada_por_este_par=rot((ANA_C, '152003')), tolerancia=0.05, mesma_fonte=False)])

# FO-3 (§2, l.114; OD-2, l.623; DA5-1, l.336 "qualquer outro caso"): IB01 (INMET convencional) × 1900002 (ANA
# convencional, operadora "SGB-CPRM", fora da escolha 3): a da ANA = 2 × a do INMET em todos os dias de 2001: r = 1
# (múltiplo); idênticos só os 111 dias de 0 mm: frac_identicos = 111/365 = 0,304110: DUPLICATA_R; sem regra de fonte
# original: fonte_original "A_DECIDIR"; nenhuma série sai; a função devolve as tabelas (quem a chama é que para a
# rodada, OD-2; não conferido aqui).
_d = _ano_ciclo('IB01', P, _c10) + _ano_ciclo('1900002', P, _c10, rede=ANA_C, fator=2.0, status=1)
caso('FO-3', '§2, l.114; OD-2, l.623; DA5-1, l.336', _d,
     [estacao('IB01', INMET_C, LAT0), estacao('1900002', ANA_C, LAT1, operadora='SGB-CPRM')],
     [],
     [PAR((INMET_C, 'IB01'), (ANA_C, '1900002'), P, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=111 / 365,
          decisao='DUPLICATA_R', fonte_original=A_DECIDIR, reprovada_por_este_par='', tolerancia=0.05,
          mesma_fonte=False)])

# AT-1 (§2, l.113-114; §1 item 5, l.100-101): 1900003 (ANA convencional) × 01900004 (ANA telemétrica), 372 dias a
# partir de 2025-01-01 (93 ciclos de 4 dias). Ciclos: x = [0, 0, 10, 10] mm e y = [0, 10, 0, 10] mm.
# Médias 5 e 5; Σ(x − 5)(y − 5) por ciclo = 25 − 25 − 25 + 25 = 0: r = 0 < 0,99. Iguais nas posições 0 e 3:
# frac_identicos = 186/372 = 0,5 < 0,99: NAO_DUPLICATA, "co-localizado, instrumentos diferentes"; as duas ficam.
# Contagens (CN-1): em cada rede (precipitação), 1 co-localizada, 0 duplicata, 0 inconclusiva, 0 nova.
_d = (serie('1900003', ANA_C, P, '2025-01-01', ciclo([0.0, 0.0, 10.0, 10.0], 372), status=1)
      + serie('01900004', ANA_T, P, '2025-01-01', ciclo([0.0, 10.0, 0.0, 10.0], 372), horas=24))
caso('AT-1', '§2, l.113-114; §1 item 5, l.100-101; PM-1, l.617; CN-1, l.628', _d,
     [estacao('1900003', ANA_C, LAT0), estacao('01900004', ANA_T, LAT1)],
     [],
     [PAR((ANA_C, '1900003'), (ANA_T, '01900004'), P, dist_km=D_0005, dias_comuns=372, r=0.0, frac_identicos=0.5,
          decisao='NAO_DUPLICATA', observacao=COLOC, reprovada_por_este_par='', tolerancia=0.05, mesma_fonte=False)],
     contagens={(ANA_C, P): {'duplicatas': 0, 'inconclusivas': 0, 'co_localizadas': 1, 'novas': 0},
                (ANA_T, P): {'duplicatas': 0, 'inconclusivas': 0, 'co_localizadas': 1, 'novas': 0}})

# AT-2 (§2, l.114: "com r ≥ 0,99, original a decidir"): 1900005 (ANA convencional) × 01900006 (ANA telemétrica),
# 372 dias, y = 2·x (x = [0, 0, 10, 10], y = [0, 0, 20, 20]): r = 1 (múltiplo); iguais só os dias de 0 mm:
# frac_identicos = 186/372 = 0,5: DUPLICATA_R; fonte_original "A_DECIDIR"; nenhuma sai.
_d = (serie('1900005', ANA_C, P, '2025-01-01', ciclo([0.0, 0.0, 10.0, 10.0], 372), status=1)
      + serie('01900006', ANA_T, P, '2025-01-01', ciclo([0.0, 0.0, 20.0, 20.0], 372), horas=24))
caso('AT-2', '§2, l.114; OD-2, l.623', _d,
     [estacao('1900005', ANA_C, LAT0), estacao('01900006', ANA_T, LAT1)],
     [],
     [PAR((ANA_C, '1900005'), (ANA_T, '01900006'), P, dist_km=D_0005, dias_comuns=372, r=1.0, frac_identicos=0.5,
          decisao='DUPLICATA_R', fonte_original=A_DECIDIR, reprovada_por_este_par='', tolerancia=0.05,
          mesma_fonte=False)])

# KM-1 (§1 item 5, l.100; item 8, l.107; 1A, ESP l.33; CN-1): KM01 e KM02 (INMET convencional) com a precipitação igual
# em 2001, a 1,100830 km (Δφ = 0,0099°): > 1 km: NÃO é par; nenhuma linha no pareamento; nenhuma série sai.
# Contagens (CN-1), INMET convencional × precipitação: as duas são "novas" (nenhuma outra a ≤ 1 km); cada uma tem
# outra estação do INMET a ≤ 5 km e a ≤ 10 km (1,1 km; ⚠ leitura: as duas faixas acumulam, "a ≤ 10 km" inclui
# "a ≤ 5 km"): 2 e 2; 0 duplicata, 0 inconclusiva, 0 co-localizada, 0 par "A_DECIDIR".
_d = _ano_ciclo('KM01', P, _c10) + _ano_ciclo('KM02', P, _c10)
caso('KM-1', '§1 itens 5 e 8, l.100 e l.107; 1A, ESP l.33; CN-1, l.628', _d,
     [estacao('KM01', INMET_C, LAT0), estacao('KM02', INMET_C, -20.0099)],
     [], [],
     contagens={(INMET_C, P): {'duplicatas': 0, 'inconclusivas': 0, 'co_localizadas': 0, 'novas': 2,
                               'faixa_5_km': 2, 'faixa_10_km': 2, 'pares_A_DECIDIR': 0}})

# RS-1 e RS-2 (TR-1, l.453 e l.457; FI-1, l.599; DA5-1, l.336): radiação solar, A901/A902 (INMET automática, ficha em
# kJ m⁻² com passo 1 = 0,001 MJ m⁻²) × BRM00099001/BRM00099002 (GHCNh, ficha em MJ m⁻² com passo 0,01; ⚠ radiação
# solar no GHCNh só sintética), 365 dias de 2010, 24 horas. Tolerância = metade do maior dos dois passos, em MJ:
# 0,5 × max(0,001; 0,01) = 0,005 MJ m⁻² d⁻¹ (o exemplo da TR-1).
# Valores do diario em MJ m⁻² d⁻¹ (unidade do SAB). GHCNh: ciclo [18,0; 20,5; 22,25; 15,75; 19,0].
# RS-1: INMET = GHCNh + 0,004 em todos os dias (0,004 ≤ 0,005 + 10⁻⁶): frac_identicos = 1: DUPLICATA_IDENTICOS; pela
# rede (INMET × GHCNh, DA5-1 e CE-1), original = INMET; sai a radiação solar do GHCNh, de 2010-01-01 a 2010-12-31.
# r = 1 (soma constante).
_rg = [18.0, 20.5, 22.25, 15.75, 19.0]
_d = (serie('A901', INMET_A, RS, '2010-01-01', ciclo([18.004, 20.504, 22.254, 15.754, 19.004], 365), horas=24)
      + serie('BRM00099001', GHCNH, RS, '2010-01-01', ciclo(_rg, 365), horas=24))
caso('RS-1', 'TR-1, l.453 e l.457 (0,004: idêntico); FI-1, l.599; DA5-1, l.336', _d,
     [estacao('A901', INMET_A, LAT0), estacao('BRM00099001', GHCNH, LAT1)],
     [SR('BRM00099001', GHCNH, RS, '2010-01-01', '2010-12-31', (INMET_A, 'A901'))],
     [PAR((INMET_A, 'A901'), (GHCNH, 'BRM00099001'), RS, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=1.0, decisao='DUPLICATA_IDENTICOS', fonte_original=rot((INMET_A, 'A901')),
          reprovada_por_este_par=rot((GHCNH, 'BRM00099001')), tolerancia=0.005, mesma_fonte=False)])
# RS-2: INMET = GHCNh + 0,006 em todos os dias (0,006 > 0,005 + 10⁻⁶): frac_identicos = 0; r = 1, mas o r não decide
# nas variáveis do ar (2B): NAO_DUPLICATA, "co-localizado, instrumentos diferentes"; as duas ficam.
_d = (serie('A902', INMET_A, RS, '2010-01-01', ciclo([18.006, 20.506, 22.256, 15.756, 19.006], 365), horas=24)
      + serie('BRM00099002', GHCNH, RS, '2010-01-01', ciclo(_rg, 365), horas=24))
caso('RS-2', 'TR-1, l.453 e l.457 (0,006: não idêntico); 2B, l.302', _d,
     [estacao('A902', INMET_A, LAT0), estacao('BRM00099002', GHCNH, LAT1)],
     [],
     [PAR((INMET_A, 'A902'), (GHCNH, 'BRM00099002'), RS, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=0.0, decisao='NAO_DUPLICATA', observacao=COLOC, reprovada_por_este_par='',
          tolerancia=0.005, mesma_fonte=False)])

# VT-1 (DA6-1, l.339 e l.342; VM-1, l.604): A903 (INMET automática, anemômetro a 10 m) × BRM00099003 (GHCNh, metadado
# com 2 m), 365 dias de 2011, 24 horas. Velocidade MEDIDA igual nas duas (vento_medido): ciclo [2,0; 3,5; 1,5; 4,0;
# 2,5] m/s. No diario, a velocidade do vento a 2 m difere pela conversão: INMET = 0,748 × medida (eq. 47 a 10 m:
# 1,496; 2,618; 1,122; 2,992; 1,87); GHCNh = medida (2 m). Comparando o diario, a diferença (0,378 a 1,008 m/s) nunca
# é idêntica; comparando a medida (VM-1), é idêntica em todos os dias: frac_identicos = 1, r = 1: DUPLICATA_IDENTICOS;
# original = INMET (rede); sai a "velocidade do vento a 2 m" do GHCNh, de 2011-01-01 a 2011-12-31. A altura entra só
# no pareamento: 10,0 m do lado do INMET e 2,0 m do lado do GHCNh.
_vm = [2.0, 3.5, 1.5, 4.0, 2.5]
_d = (serie('A903', INMET_A, VT, '2011-01-01', ciclo([1.496, 2.618, 1.122, 2.992, 1.87], 365), horas=24)
      + serie('BRM00099003', GHCNH, VT, '2011-01-01', ciclo(_vm, 365), horas=24))
_vento = ([{'estação': 'A903', 'rede': INMET_A, 'data': date(2011, 1, 1) + timedelta(days=i),
            'velocidade_medida': v, 'altura_m': 10.0} for i, v in enumerate(ciclo(_vm, 365))]
          + [{'estação': 'BRM00099003', 'rede': GHCNH, 'data': date(2011, 1, 1) + timedelta(days=i),
              'velocidade_medida': v, 'altura_m': 2.0} for i, v in enumerate(ciclo(_vm, 365))])
caso('VT-1', 'DA6-1, l.339 e l.342; VM-1, l.604; DA5-1, l.336', _d,
     [estacao('A903', INMET_A, LAT0), estacao('BRM00099003', GHCNH, LAT1)],
     [SR('BRM00099003', GHCNH, VT, '2011-01-01', '2011-12-31', (INMET_A, 'A903'))],
     [PAR((INMET_A, 'A903'), (GHCNH, 'BRM00099003'), VT, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=1.0, decisao='DUPLICATA_IDENTICOS', fonte_original=rot((INMET_A, 'A903')),
          reprovada_por_este_par=rot((GHCNH, 'BRM00099003')), tolerancia=0.05, mesma_fonte=False,
          alturas={(INMET_A, 'A903'): 10.0, (GHCNH, 'BRM00099003'): 2.0})],
     vento=_vento)

# VT-2 (VM-1, RASCUNHO_EMENDA3_D39.md l.604: "A estação sem altura, que fica fora da velocidade do vento a 2 m (VC-4),
# ainda tem o par decidido"; DA6-1, l.339 e l.342): A905 (INMET automática, anemômetro a 10 m, com a velocidade do
# vento a 2 m no diario) × BRM00099006 (GHCNh SEM altura: altura_m vazia no vento_medido e NENHUMA linha de
# velocidade do vento a 2 m no diario). Velocidade medida igual nas duas, 365 dias de 2012 (ciclo de VT-1). O par é
# decidido pela velocidade medida: dias_comuns = 365, frac_identicos = 1, r = 1: DUPLICATA_IDENTICOS; original =
# INMET (rede, DA5-1). Como a velocidade do vento a 2 m da BRM00099006 não existe no diario da etapa, não há série a
# retirar: séries retiradas vazias; reprovada_por_este_par vazia (nada sai). Contagens da linha GHCNh × velocidade do
# vento a 2 m: duplicatas 1, novas 0, faixa_5_km 0, faixa_10_km 0 ⚠ (leitura do VT-3, l.476 antes deste reforço e
# l.483 depois: o par conta 1 em duplicatas; a estação sem a variável no diario não é série dela, não entra em novas
# nem nas faixas; o CN-1, l.628, não diz se a rede de um par sem série no diario ganha linha, e este teste declara que
# ganha, com o par contado). [20/12/2026, "pode" do responsável de 19/12/2026 17:58:20 UTC, refeito em 20/12 porque a
# mudança de 19/12 ficou sem commit: reforço de reprovada_por_este_par e das contagens, depois do commit e96d632; a
# rodada de 17:50 UTC daquele commit veio antes da nota do SHA pedida na l.675 do PROTOCOLO_D39.]
# A altura do lado do INMET entra no pareamento (10,0 m); a do lado sem altura fica vazia.
_d = serie('A905', INMET_A, VT, '2012-01-01', ciclo([1.496, 2.618, 1.122, 2.992, 1.87], 365), horas=24)
_vento = ([{'estação': 'A905', 'rede': INMET_A, 'data': date(2012, 1, 1) + timedelta(days=i),
            'velocidade_medida': v, 'altura_m': 10.0} for i, v in enumerate(ciclo(_vm, 365))]
          + [{'estação': 'BRM00099006', 'rede': GHCNH, 'data': date(2012, 1, 1) + timedelta(days=i),
              'velocidade_medida': v, 'altura_m': None} for i, v in enumerate(ciclo(_vm, 365))])
caso('VT-2', 'VM-1, l.604 (VC-4); DA6-1, l.339 e l.342; DA5-1, l.336', _d,
     [estacao('A905', INMET_A, LAT0), estacao('BRM00099006', GHCNH, LAT1)],
     [],
     [PAR((INMET_A, 'A905'), (GHCNH, 'BRM00099006'), VT, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=1.0, decisao='DUPLICATA_IDENTICOS', fonte_original=rot((INMET_A, 'A905')),
          tolerancia=0.05, mesma_fonte=False, alturas={(INMET_A, 'A905'): 10.0}, reprovada_por_este_par='')],
     contagens={(GHCNH, VT): {'duplicatas': 1, 'novas': 0, 'faixa_5_km': 0, 'faixa_10_km': 0}},
     vento=_vento)

# VT-3 (VM-1, RASCUNHO_EMENDA3_D39.md l.604; DF-1, l.367; VC-4, RASCUNHO_LIMITES_S3_D39.md l.69): par na MESMA fonte
# (GHCNh). BRM00099008 (X1) tem altura (2,0 m) e a velocidade do vento a 2 m no diario, 365 dias de 2013.
# BRM00099007 (X2) não tem altura e não tem nenhuma linha de velocidade do vento a 2 m no diario; no vento_medido tem
# 400 dias (os mesmos 365 de X1 mais 35, de 2014-01-01 a 2014-02-04), velocidade medida igual à de X1 nos dias comuns.
# O par é decidido pela velocidade medida: dias_comuns = 365, frac_identicos = 1, r = 1: DUPLICATA_IDENTICOS, mesma
# fonte. No DF-1 fica a série com mais dias com dado: X2 tem 0 dias com dado da velocidade do vento a 2 m (a VC-4 a
# deixa fora da variável) e X1 tem 365: fica X1. Mesmo que o desempate pelo menor código (OC-1) favorecesse X2
# ('...007' < '...008'), a contagem de dias decide antes. Não há série de X2 a retirar e X1 não sai: séries retiradas
# vazias; reprovada_por_este_par vazia. Contagens: o par conta 1 em duplicatas; X1 está em par e X2 não é série
# da variável: novas = 0; sem estação INMET/ANA por perto: faixa_5_km = 0 e faixa_10_km = 0.
_d = serie('BRM00099008', GHCNH, VT, '2013-01-01', ciclo([1.5, 2.2, 0.9, 3.1, 2.0], 365), horas=24)
_vento = ([{'estação': 'BRM00099008', 'rede': GHCNH, 'data': date(2013, 1, 1) + timedelta(days=i),
            'velocidade_medida': v, 'altura_m': 2.0} for i, v in enumerate(ciclo([1.5, 2.2, 0.9, 3.1, 2.0], 365))]
          + [{'estação': 'BRM00099007', 'rede': GHCNH, 'data': date(2013, 1, 1) + timedelta(days=i),
              'velocidade_medida': v, 'altura_m': None}
             for i, v in enumerate(ciclo([1.5, 2.2, 0.9, 3.1, 2.0], 400))])
caso('VT-3', 'VM-1, l.604; DF-1, l.367 (VC-4, RASCUNHO_LIMITES_S3_D39.md l.69); OC-1, l.506; CN-1, l.628', _d,
     [estacao('BRM00099008', GHCNH, LAT0), estacao('BRM00099007', GHCNH, LAT1)],
     [],
     [PAR((GHCNH, 'BRM00099008'), (GHCNH, 'BRM00099007'), VT, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=1.0, decisao='DUPLICATA_IDENTICOS', reprovada_por_este_par='', mesma_fonte=True,
          alturas={(GHCNH, 'BRM00099008'): 2.0})],
     contagens={(GHCNH, VT): {'duplicatas': 1, 'novas': 0, 'faixa_5_km': 0, 'faixa_10_km': 0}},
     vento=_vento)

# MH-1 (l.460 e l.464; DE-1, l.589; §1 item 2, l.97): A904 (INMET automática) × BRM00099004 (GHCNh), temperatura
# máxima do ar igual nos 365 dias de 2013 (ciclo de 7 dias do DUP-5). No GHCNh, 2013-04-11 (dia 100 a partir de 0)
# tem só 21 horas: sem dado. No INMET, 2013-07-20 (dia 200) tem 22 horas: tem dado. Dias em comum = 365 − 1 = 364 <
# 365: INCONCLUSIVO; nenhuma sai. (Contando o dia de 21 horas, seriam 365 dias idênticos e sairia a do GHCNh.)
_h_ghcnh = [24] * 365
_h_ghcnh[100] = 21
_h_inmet = [24] * 365
_h_inmet[200] = 22
_d = (serie('A904', INMET_A, TX, '2013-01-01', ciclo(_txc, 365), horas=_h_inmet)
      + serie('BRM00099004', GHCNH, TX, '2013-01-01', ciclo(_txc, 365), horas=_h_ghcnh))
caso('MH-1', '(P12) MH-1, l.460 e l.464; DE-1, l.589; §1 item 2, l.97', _d,
     [estacao('A904', INMET_A, LAT0), estacao('BRM00099004', GHCNH, LAT1)],
     [],
     [PAR((INMET_A, 'A904'), (GHCNH, 'BRM00099004'), TX, dist_km=D_0005, dias_comuns=364, decisao='INCONCLUSIVO',
          reprovada_por_este_par='', tolerancia=0.05, mesma_fonte=False)])

# BD-1 ((Q20) "Comum às opções", l.578: |diferença| ≤ tolerância + 10⁻⁶; 03_pares.py l.72): BT01 (INMET convencional)
# × BR000099005 (GHCN-Daily), 365 dias de 2014.
# Temperatura máxima do ar: GHCN-Daily = INMET + 0,05 °C, escrito em decimal (ciclo do DUP-5: 28,1 → 28,15; 29,4 →
# 29,45; ...): a diferença é EXATAMENTE a tolerância (0,05 °C). Em ponto flutuante, ela sai 0,04999999999999716 em 2
# das 7 posições e 0,05000000000000071 nas outras 5 (acima de 0,05, abaixo de 0,05 + 10⁻⁶): com a folga, idêntica em
# todos os dias: frac_identicos = 1; r = 1: DUPLICATA_IDENTICOS; original = INMET (rede, DA5-1); sai a temperatura
# máxima do ar do GHCN-Daily, de 2014-01-01 a 2014-12-31. (Sem a folga, ~71% dos dias não seriam idênticos.)
# Temperatura mínima do ar: GHCN-Daily = INMET + 0,06 °C (> 0,05 + 10⁻⁶): frac_identicos = 0; r = 1:
# NAO_DUPLICATA, "co-localizado, instrumentos diferentes" (DA2-1: cada variável é um par).
_d = (serie('BT01', INMET_C, TX, '2014-01-01', ciclo(_txc, 365))
      + serie('BR000099005', GHCN_D, TX, '2014-01-01', ciclo([28.15, 29.45, 30.25, 27.65, 31.05, 29.95, 28.85], 365))
      + serie('BT01', INMET_C, TN, '2014-01-01', ciclo(_tnc, 365))
      + serie('BR000099005', GHCN_D, TN, '2014-01-01', ciclo([16.26, 17.06, 15.46, 18.16, 16.86], 365)))
caso('BD-1', '(Q20) l.578 (borda: diferença igual à tolerância); 2B e tolerâncias, l.302-303; DA2-1, l.316', _d,
     [estacao('BT01', INMET_C, LAT0), estacao('BR000099005', GHCN_D, LAT1)],
     [SR('BR000099005', GHCN_D, TX, '2014-01-01', '2014-12-31', (INMET_C, 'BT01'))],
     [PAR((INMET_C, 'BT01'), (GHCN_D, 'BR000099005'), TX, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=1.0, decisao='DUPLICATA_IDENTICOS', fonte_original=rot((INMET_C, 'BT01')),
          reprovada_por_este_par=rot((GHCN_D, 'BR000099005')), tolerancia=0.05, mesma_fonte=False),
      PAR((INMET_C, 'BT01'), (GHCN_D, 'BR000099005'), TN, dist_km=D_0005, dias_comuns=365, r=1.0,
          frac_identicos=0.0, decisao='NAO_DUPLICATA', observacao=COLOC, reprovada_por_este_par='',
          tolerancia=0.05, mesma_fonte=False)])


# ================================================================================================ comparação
COLUNAS_PM = ['fonte_a', 'codigo_a', 'fonte_b', 'codigo_b', 'operadora_b', 'dist_km', 'dias_comuns', 'r',
              'frac_identicos', 'r_info_A(t+1)xB(t)', 'r_info_A(t)xB(t+1)', 'decisao', 'fonte_original', 'observacao',
              'reprovada_por_este_par', 'regra_original',                      # as 16 de 11/12 (PAREAMENTOS.csv)
              'variavel', 'tolerancia', 'mesma_fonte', 'altura_a', 'altura_b']  # + 5 nomeadas pela PM-1 (+ 2 sem nome)
N_COLUNAS_PM = 23
TOL_DIST = 0.0005
TOL_NUM = 0.00005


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


def linhas(tab):
    if hasattr(tab, 'to_dict'):
        tab = tab.to_dict('records')
    return [dict(x) for x in tab]


def tres_tabelas(saida):
    if isinstance(saida, dict):
        return (linhas(saida['séries_retiradas']), linhas(saida['pareamento']), linhas(saida['contagens']))
    if isinstance(saida, (tuple, list)) and len(saida) == 3:
        return tuple(linhas(t) for t in saida)
    raise ValueError('a saída não é o dicionário das três tabelas nem a tupla (séries, pareamento, contagens)')


def vazio(x):
    return x is None or (isinstance(x, str) and x.strip() == '') or (isinstance(x, float) and math.isnan(x))


def verdade(x):
    if isinstance(x, str):
        return x.strip().lower() in ('true', 'sim', 's', '1', 'verdadeiro')
    return bool(x)


def num_ok(obt, esp, tol):
    if vazio(obt):
        return False
    v = float(obt)
    if isinstance(esp, tuple):
        op, lim = esp
        return v >= lim if op == '>=' else v < lim
    return abs(v - esp) <= tol


def compara_series(c, sr):
    probs = []
    obt = set()
    for lin in sr:
        obt.add((str(lin['estação']), str(lin['rede']), str(lin['variável']), para_data(lin['data_inicial']),
                 para_data(lin['data_final']), str(lin['teste']), str(lin['ação']), str(lin['código']),
                 str(lin['marcado_por'])))
    if len(obt) != len(sr):
        probs.append(f'séries retiradas: {len(sr) - len(obt)} linha(s) repetida(s)')
    falta, sobra = c['series'] - obt, obt - c['series']
    for x in sorted(falta, key=str):
        probs.append(f'série retirada esperada não saiu: {x}')
    for x in sorted(sobra, key=str):
        probs.append(f'série retirada a mais: {x}')
    return probs


def compara_pares(c, pm):
    probs = []
    obt = {}
    for lin in pm:
        falta_col = [k for k in COLUNAS_PM if k not in lin]
        if falta_col:
            probs.append(f'pareamento: faltam colunas {falta_col}')
            return probs
        if len(lin) != N_COLUNAS_PM:
            probs.append(f'pareamento: linha com {len(lin)} colunas (PM-1: {N_COLUNAS_PM})')
            return probs
        a, b = (str(lin['fonte_a']), str(lin['codigo_a'])), (str(lin['fonte_b']), str(lin['codigo_b']))
        k = (frozenset([a, b]), str(lin['variavel']))
        if k in obt:
            probs.append(f'pareamento: par repetido {sorted(k[0])} {k[1]}')
        obt[k] = lin
    esp = {p['chave']: p['col'] for p in c['pares']}
    for k in sorted(set(esp) - set(obt), key=str):
        probs.append(f'par esperado não saiu: {sorted(k[0])} {k[1]}')
    for k in sorted(set(obt) - set(esp), key=str):
        probs.append(f'par a mais: {sorted(k[0])} {k[1]} ({obt[k].get("decisao")})')
    for k in sorted(set(esp) & set(obt), key=str):
        lin, col, nome = obt[k], esp[k], f'{sorted(k[0])} {k[1]}'
        for campo, v in col.items():
            if campo == 'dist_km':
                ok = num_ok(lin['dist_km'], v, TOL_DIST)
            elif campo in ('r', 'frac_identicos', 'tolerancia'):
                ok = num_ok(lin[campo], v, TOL_NUM)
            elif campo == 'dias_comuns':
                ok = not vazio(lin[campo]) and int(float(lin[campo])) == v
            elif campo in ('decisao', 'fonte_original'):
                ok = str(lin[campo]) == v
            elif campo == 'reprovada_por_este_par':
                ok = vazio(lin[campo]) if v == '' else str(lin[campo]) == v
            elif campo == 'observacao':
                ok = not vazio(lin[campo]) and v in str(lin[campo])
            elif campo == 'mesma_fonte':
                ok = verdade(lin[campo]) == v
            elif campo == 'alturas':
                lados = {(str(lin['fonte_a']), str(lin['codigo_a'])): lin['altura_a'],
                         (str(lin['fonte_b']), str(lin['codigo_b'])): lin['altura_b']}
                ok = all(not vazio(lados.get(e)) and abs(float(lados[e]) - h) <= 1e-9 for e, h in v.items())
                if not ok:
                    probs.append(f'{nome}: alturas {lados} em vez de {v}')
                continue
            else:
                raise ValueError(f'coluna esperada desconhecida: {campo}')
            if not ok:
                probs.append(f'{nome}: {campo} = {lin.get(campo)!r} em vez de {v!r}')
    return probs


def compara_contagens(c, cn):
    probs = []
    obt = {}
    for lin in cn:
        obt.setdefault((str(lin['rede']), str(lin['variável'])), []).append(lin)
    for k, cols in c['contagens'].items():
        ls = obt.get(k, [])
        if len(ls) != 1:
            probs.append(f'contagens: {len(ls)} linha(s) para {k} (esperada 1)')
            continue
        for col, v in cols.items():
            x = ls[0].get(col)
            if vazio(x) or int(float(x)) != v:
                probs.append(f'contagens {k}: {col} = {x!r} em vez de {v}')
    return probs


def compara(c, saida):
    sr, pm, cn = tres_tabelas(saida)
    return compara_series(c, sr) + compara_pares(c, pm) + compara_contagens(c, cn)


# ================================================================================================ execução
def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        from duplicatas_d39 import duplicatas          # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import duplicatas_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético da etapa das duplicatas do D39 (TD-1): {len(CASOS)} casos '
          f'({sum(c["grupo"] == "movido" for c in CASOS)} movidos do teste do QC pela RT-1, '
          f'{sum(c["grupo"] == "novo" for c in CASOS)} novos)\n')
    for c in CASOS:
        diario, cad = copy.deepcopy(c['diario']), copy.deepcopy(c['cadastro'])
        fichas, vento, regras = copy.deepcopy(c['fichas']), copy.deepcopy(c['vento']), copy.deepcopy(REGRAS)
        rotulo = f'[{c["id"]}] {c["pontos"]}' + (' (movido do teste do QC)' if c['grupo'] == 'movido' else '')
        try:
            saida = duplicatas(diario, cad, fichas, vento, regras)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rotulo}\n        duplicatas levantou NotImplementedError ({e}): função vazia (TD-1)')
            continue
        except (Exception, SystemExit) as e:
            falhas.append(c['id'])
            print(f'FALHOU  {rotulo}\n        duplicatas levantou {type(e).__name__}: {e}')
            continue
        try:
            probs = compara(c, saida)
        except (Exception, SystemExit) as e:
            probs = [f'saída fora do formato da (Q20): {type(e).__name__}: {e}']
        if diario != c['diario'] or cad != c['cadastro'] or fichas != c['fichas'] or vento != c['vento']:
            probs.append('a função alterou a entrada (diario, cadastro, fichas ou vento_medido)')
        if regras != REGRAS:
            probs.append('a função alterou o dicionário regras')
        if probs:
            falhas.append(c['id'])
            print(f'FALHOU  {rotulo}')
            for p in probs:
                print(f'        {p}')
        else:
            passou += 1
            print(f'PASSOU  {rotulo}')
    print()
    print(f'Casos: {len(CASOS)}; passaram: {passou}; falharam: {len(falhas)}'
          + (f' (NotImplementedError em {nao_impl}: rodada contra a função vazia, TD-1, como a IT-1 item (c))'
             if nao_impl else ''))
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
