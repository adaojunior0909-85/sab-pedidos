# [16/12/2026] Teste sintético dos limites do §3 do D39 (Angström, conversão do vento, interpolação, rede guardada e
# regra de decisão), pela IF-1.
# Escrito ANTES do código (regra 5 do CLAUDE.md; D39 l.4 e l.232-233; IF-1 em (ac) (Q16) do
# pesquisa/resultados_d39/RASCUNHO_LIMITES_S3_D39.md, l.622, escolha do responsável na l.630; ordem da OR-2, l.259).
# O teste é o "oráculo": cada caso traz dados plantados pequenos e a saída esperada ESCRITA À MÃO a partir do texto do
# RASCUNHO_LIMITES_S3_D39.md com as escolhas do §7 (l.221-276) e dos sub-itens (a) a (ac) do §8 e (ad) a (af) (atualização de 19/12/2026). Nenhuma saída
# esperada é calculada por código igual ao que as funções farão: as contas estão escritas no comentário de cada caso;
# os números com casas foram feitos à mão e só a aritmética foi conferida em calculadora; os SHA-256 da TX-1 foram
# tirados com `printf '%s' "<texto>" | sha256sum` (a conta que a TX-1, l.458, diz que qualquer pessoa refaz por fora).
# SEM Earth Engine, sem rede, sem dado real, sem gravar nada. Só a biblioteca padrão do Python.
#
# Autorização: "pode" do responsável de 16/12/2026, 20:41:52 UTC (17h41 de Brasília): escrever, num commit só no
# validacoes-2, este teste (IF-1: casos plantados de cada sub-item escolhido, saída esperada escrita à mão, semente só
# de teste, diferente das da SE-1) e o módulo pesquisa/sab_v2/limites_d39.py só com as seis funções vazias, que
# levantam NotImplementedError; revisão do decisor-sab caso a caso antes do commit (com algum ❌, sem commit). O mesmo
# "pode" diz que NÃO roda o teste, não escreve o código, não grava no protocolo, não dispara a fila nem vai ao Earth
# Engine. RODAR ESTE TESTE PEDE "PODE" PRÓPRIO DO RESPONSÁVEL. A primeira rodada é contra as funções vazias (IF-1, item
# (c)): todos os casos falham com NotImplementedError, e essa rodada fica registrada.
#
# [19/12/2026] Atualização autorizada pelo "pode" do responsável de 19/12/2026 (atualizar este teste com os casos das
# escolhas DT-1, VS-1 e PC-1 de 17/12/2026, ~03h51 de Brasília (06:51:21 UTC), itens (ad), (ae) e (af) do
# RASCUNHO_LIMITES_S3_D39.md, com revisão do decisor-sab item por item e nova rodada contra as funções vazias; nada
# grava no protocolo nem vai ao Earth Engine). Casos novos: INT-DT-TN-a e INT-DT-TN-b (DT-1, ADW com altitude da
# temperatura mínima do ar, 800 km e m = 4), VEN-2 e VEN-3 (VS-1, IC 95% em blocos de 1 ano civil, número de sorteios
# lido do regras) e a conferência do % no ANG-1 (PC-1: viés = estimado − medido; % sobre a média da radiação solar
# medida nos dias conferidos da célula). Semente: continua só a de teste; nenhuma semente verdadeira foi escrita.
#
# Rodar (só com "pode"): python3 pesquisa/sab_v2/teste_limites_d39.py
# Sai com código 0 só se todos os casos passarem; com código 1 se algum falhar (inclusive por NotImplementedError).
#
# ------------------------------------------------------------------------------------------------ formato (leitura)
# A IF-1 (l.622) fixa as funções, as entradas e as colunas da saída, não o tipo do contêiner nem a grafia das chaves.
# Leitura declarada deste teste (⚠ no MAPA.md, vai ao responsável). Onde houver tabela, vale lista de dicionários ou
# objeto com .to_dict('records').
#   cadastro = o MESMO formato do teste do QC (pesquisa/sab_v2/teste_qc_d39.py, cabeçalho "formato (leitura)"): lista
#              de dicionários com 'estação', 'rede', 'latitude', 'longitude', 'altitude', 'UF', 'região',
#              'trocas_de_metadado'. Duas chaves A MAIS, só onde a função precisa e a IT-1 não dá (⚠):
#                'dias_com_valor_por_ano' = {variável: {ano: dias com valor}} na lista congelada, sem QC (TS-1, l.263);
#                'altura_do_vento_m' = altura do anemômetro no metadado da estação, None se não houver (VC-4, l.229).
#              No caso RG-RE, 'região' vem None, para a função tirar a região da UF pela RE-1 (l.261-262).
#   regras   = o dicionário REGRAS abaixo, com cada número escrito por extenso e a linha do rascunho ao lado.
#   rede_guardada(cadastro, regras) -> {'estratos': [{'região', 'tipo', 'n', 'g'}] (os 10, EG-1),
#              'guardados': [{'região', 'tipo', 'estações': [códigos], 'texto', 'sha256'}]}; 'tipo' é
#              'só precipitação' ou 'com alguma variável do ar' (RG-9, l.238).
#   dobras(cadastro, guardada, regras) -> {'grupo': {estação: 0..9} (só estações da grade),
#              'sítios': [[códigos], ...]}; o teste confere só os sítios com 2 ou mais estações.
#   angstrom(pares, guardada, regras): pares = lista de dicionários, um por par × dia, com 'convencional',
#              'automática', 'região', 'distância_km', 'data', 'Rs_MJ_m2_d' (piranômetro), 'insolação_h' (n),
#              'N_h', 'Ra_MJ_m2_d', 'qc_convencional', 'qc_automática' (True = aprovado no QC da emenda 3).
#              Ra e N chegam prontos (FAO-56 fora da função; ⚠). Saída: {'células': [{'região', 'mês', 'a', 'b',
#              'pares', 'dias', 'aviso'}] (as 60 células região × mês), 'conferência': [{'região', 'mês',
#              'coeficiente' ('calibrado' ou 'genérico'), 'viés_MJ_m2_d', 'viés_pct', 'rmse_MJ_m2_d', 'rmse_pct'}]};
#              viés = estimado − medido (PC-1, escolha de 17/12/2026); 'viés_pct' e 'rmse_pct' = o valor em MJ m⁻² d⁻¹ ÷ a
#              média da radiação solar medida nos dias conferidos da célula × 100 (PC-1); o teste compara os dois.
#   vento(pares, cadastro, guardada, regras): pares = lista de dicionários, um por par × dia, com 'estação_2m',
#              'estação_z', 'distância_km', 'data', 'velocidade_2m', 'velocidade_z' (m s⁻¹). Saída: {'regiões':
#              [{'região', 'razão_medida', 'fator_eq47', 'ic_inferior', 'ic_superior', 'aviso'}] (as 5),
#              'fora_do_vento': [códigos]}.
#   interpolar(valores, pontos, metodo, parametros, regras): valores = [{'estação', 'latitude', 'longitude',
#              'altitude', 'valor'}]; pontos = [{'ponto', 'latitude', 'longitude', 'altitude'}]; metodo = 'IDW',
#              'ADW', 'IDW com altitude' ou 'ADW com altitude'; parametros = {'variável': nome do dicionário do SAB}
#              (o decaimento e o m saem do regras pela variável). Saída: [{'ponto', 'valor'}], valor None = falta.
#   decidir(erros, regras): erros = [{'variável', 'método' ('referência' ou o nome do concorrente), 'estação',
#              'latitude', 'longitude', 'região', 'data', 'erro'}]. Saída: [{'variável', 'concorrente',
#              'diferença', 'ic_inferior', 'ic_superior', 'p', 'p_holm', 'veredito'}]; veredito 'troca' (o
#              concorrente substitui a referência) ou 'referência' (fica a referência).
#   Nenhuma função pode alterar a entrada (conferido em todos os casos).
#
# ------------------------------------------------------------------------------------------------ fora deste teste
# Pontos escolhidos sem efeito verificável nas seis funções, ou sem saída que se escreva à mão (ver MAPA.md):
#   - IN-7, LC-1, VA-1, RC-1 e RB-1 (l.233, 243, 248, 249 e 269): a escolha de dentro roda no laço da validação
#     cruzada, fora das seis funções; decidir() recebe só os erros de fora da VA-1 (IF-1).
#   - VG-1 (l.267) e a krigagem da LC-1 (v): nenhuma das seis devolve o variograma, e o valor krigado não se escreve à
#     mão.
#   - NA-1, FA-1, NG-1 e MD-1 (l.256 e l.268): a normal de 1991–2020 pede séries de 30 anos; interpolar() recebe um
#     dia de uma variável.
#   - IN-8, PS-1 e VZ-1 (l.232, 255 e 260): o satélite (CHIRPS) e as listas mensais de estações dele não estão na
#     entrada de nenhuma das seis.
#   - RP-1 (l.604), AE-1 (l.615), AV-1 e AZ-1 (RASCUNHO_EMENDA3_D39.md l.532): a altitude do pixel e a da estação
#     chegam prontas em `pontos` e `valores` (lidas no Earth Engine, fora das funções).
#   - HG-1 (l.253): a validação na rede guardada não é uma das seis funções.
#   - EG-1 (l.264), segunda parte (aviso "sem rede guardada" na célula da comparação): é da comparação na rede
#     guardada; aqui só a primeira parte (os 10 estratos com n e g, também os de n = 0).
#   - RG-4 (l.235), partes de processo: sorteio na lista congelada antes do QC e gravação da lista com o SHA-256 do
#     arquivo; SE-1 (l.245): as sementes verdadeiras só existem no "pode" que gravar a emenda.
#   - IH-1 (l.257), leitura com blocos de 1° e 4° e p de Benjamini e Hochberg: a IF-1 não põe essas colunas na saída.
#   - IN-2, parte "referência de cada variável é o método do autor" (l.230 e nota da l.87): é a escolha do `metodo`
#     na chamada; fica só no REGRAS['interpolação']['método_da_referência'].
#   - AN-6, partes "Rs soma de 0–24 UTC" e "Ra e N pela FAO-56" (l.225): montagem dos pares, fora da função.
#   - OR-2 (l.259): é a ordem do trabalho (este teste antes da emenda); não é saída.
#   - (19/12/2026) o ADW com altitude na temperatura mínima do ar saiu daqui: a escolha DT-1 de 17/12/2026 fixou o
#     decaimento em 800 km e m = 4 (Xavier et al. 2016, p.2648-2649); os casos INT-DT-TN-a e -b o conferem.
#   - O número de sorteios e o valor da semente do IC 95% do vento (VS-1): a saída não os mostra; o teste confere só
#     que o IC sai em blocos de 1 ano civil (VEN-2) e que o número de sorteios vem do `regras` (VEN-3).
#
# Semente: ver SEMENTE_REDE_GUARDADA_TESTE e SEMENTE_BOOTSTRAP_TESTE abaixo.
import copy
import os
import sys
from datetime import date, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

# Sementes SÓ DE TESTE (IF-1 (b), l.622). Não são nenhuma das duas sementes da SE-1 (l.245: inteiros de 8 dígitos
# AAAAMMDD, escritos no "pode" que gravar cada emenda; estas têm 9 dígitos e não podem coincidir com elas), nem
# nenhuma das já usadas no projeto (nota de 15/12 na l.245: 20261020, 20261125, 20261130, 20261201, 20261204,
# 20261205, 20261206, 20261208, 20261209, 20261211, 20261212, 20261215; as de outro formato, 0, 1, 2, 3, 4, 5, 7, 9,
# 11, 14, 17, 21 a 26, 34, 36, 42, 1961 e 2026), nem a do teste do QC (739120461, teste_qc_d39.py). Conferidas em
# 16/12/2026: não aparecem em nenhum arquivo do validacoes-2 nem no histórico do git (git grep -F e git log --all -S).
# A da rede guardada entra no texto da chave da TX-1 (os SHA-256 esperados abaixo dependem dela); a do bootstrap só
# entra em sorteios cujo resultado os casos não esperam (o lado do IC e o veredito em casos de diferença grande ou
# nula, IF-1 (b)).
SEMENTE_REDE_GUARDADA_TESTE = 582731946
SEMENTE_BOOTSTRAP_TESTE = 614093857

# ------------------------------------------------------------------------------------------------ nomes (regra 6)
P = 'precipitação'
TX = 'temperatura máxima do ar'
TN = 'temperatura mínima do ar'
UR = 'umidade relativa do ar'
VT = 'velocidade do vento a 2 m'
RS = 'radiação solar'
ETO = 'evapotranspiração de referência'
INMET_C = 'INMET convencional'
INMET_A = 'INMET automática'
ANA_C = 'ANA convencional'
SEM_FICHA = 'rede sem altura na ficha'           # rede sintética, sem altura do anemômetro documentada (VC-4)
NO, NE, CO, SE, SU = 'Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul'
REGIOES = [NO, NE, CO, SE, SU]
SO_P, COM_AR = 'só precipitação', 'com alguma variável do ar'
GENERICO = 'Angström genérico'
SEM_CONFERIR = 'conversão para 2 m não conferida com estações'

# ------------------------------------------------------------------------------------------------ regras (IF-1: nada embutido)
REGRAS = {
    'regiões': REGIOES,                                        # as 5 regiões dos estratos do D37 e do D38 (AN-1, l.223)
    'raio_da_terra_km': 6371.0,                                # haversine (RASCUNHO_EMENDA3_D39.md l.107; GE-1, l.272)
    # RE-1 (l.261) e a nota de 16/12 (l.262): normalização (sem acento, maiúscula, sem espaço nas pontas), sigla → nome
    # pela tabela das 27 siglas do IBGE, nome → região pelo UF_REG (pesquisa/sab_v2/d35_emenda6_local.py l.32).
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
    'rede_guardada': {
        'fração': 0.10,                                        # RG-1 (l.234): 10% de cada estrato
        'meia_unidade_do_arredondamento': 0.5,                 # AR-3 (l.244): ⌊0,10 × n + 0,5⌋
        'mínimo_de_guardados_se_n_ao_menos_2': 1,              # AR-3: max(1, ...) se n ≥ 2
        'n_mínimo_para_guardar': 2,                            # AR-3: g = 0 se n = 1; EG-1 (l.264): g = 0 se n = 0
        'distância_máxima_do_sítio_km': 1.0,                   # RG-6 (l.237): ≤ 1 km, ligadas em cadeia
        'redes_fora_do_sorteio': ['SONDA', 'LABREN', 'BSRN'],  # RG-14 (l.240): fora do sorteio e fora da grade
        'tipos': [SO_P, COM_AR],                               # RG-9 (l.238)
        'variáveis_do_ar': [TX, TN, UR, VT, RS],               # RG-9 e TS-1 (l.263); a precipitação não conta
        # TS-1 (l.263) com a DA4-1 (RASCUNHO_EMENDA3_D39.md l.328): ≥ 1 ano civil com ≥ 80% dos dias com valor
        'tamanho_mínimo_do_ar': {'anos_civis': 1, 'fração_de_dias': 0.80,
                                 'dias_em_ano_de_365': 292, 'dias_em_ano_de_366': 293},
        'separador_da_chave': '+',                             # OS-2 (l.246) e TX-1 (l.265)
        'semente': SEMENTE_REDE_GUARDADA_TESTE,                # SÓ DE TESTE (RG-4, l.235; SE-1, l.245)
    },
    'dobras': {
        'número_de_grupos': 10,                                # DB-3 (l.251): resto de 0 a 9 por 10
        'peso_da_longitude': 3,                                # DB-3: ⌊latitude⌋ + 3 × ⌊longitude⌋
        'casas_decimais_da_coordenada': 6,                     # BB-1 (l.266): 6 casas, conta decimal exata
        'distância_máxima_do_sítio_km': 1.0,                   # GD-1 (l.258), com o sítio da RG-6 (l.237)
    },
    'angstrom': {
        'a_genérico': 0.25, 'b_genérico': 0.50,                # D39 l.106-107; AN-8 (l.226)
        'distância_máxima_do_par_km': 1.0,                     # AN-4 (l.224)
        'dias_em_comum_mínimos': 365,                          # AN-4: ≥ 365 dias em comum depois do QC
        'pares_mínimos_por_célula': 3,                         # AN-8: menos de 3 pares válidos → genérico
        'meses': 12,                                           # AN-1 (l.223): 5 regiões × 12 meses
    },
    'vento': {
        # escolha 7-1 (eq. 47 da FAO-56: u2 = uz × 4,87 ÷ ln(67,8 z − 5,42); 0,748 a 10 m; rascunho l.57)
        'eq47_numerador': 4.87, 'eq47_coeficiente_da_altura': 67.8, 'eq47_subtraendo': 5.42,
        'altura_alvo_m': 2.0,
        'distância_máxima_do_par_km': 1.0,                     # VC-1 (l.228): mesma estação ou a ≤ 1 km
        'nível_do_ic': 0.95, 'bloco_do_bootstrap': 'ano civil',  # VC-1: blocos de 1 ano civil, como a PP1
        'sorteios': 2000,                                      # VS-1 (escolha de 17/12/2026): 2.000, como a PP1
        'semente': SEMENTE_BOOTSTRAP_TESTE,                    # SÓ DE TESTE
        'altura_da_ficha_da_rede_m': {INMET_C: 10.0, INMET_A: 10.0},   # VC-4 (l.229): o INMET a 10 m (BRDWGD l.15, l.26)
    },
    'interpolação': {
        'vizinhas': 5,                                         # D39 l.111; CH-1, MN-1 e EV-1 (l.273)
        'potência_do_idw': 2,                                  # D39 l.111; IN-7 (i) (l.233)
        'decaimento_km': {P: 200.0, RS: 800.0, UR: 800.0, VT: 800.0,    # CD-1 (l.275)
                          TN: 800.0},                            # DT-1 (17/12/2026): ADW com altitude da mínima
        'expoente_m': {P: 1, VT: 1, RS: 6, TN: 4, UR: 4, TX: 6, ETO: 6},  # ME-1 (l.275); TN: DT-1; TX e ETO sem uso
        'gradiente_C_por_m': 0.0060,                           # IN-7 (i) (l.233); Xavier 2022, p.8
        'casas_decimais_da_coordenada': 6,                     # ZD-1 (l.273): distância zero nas 6 casas da BB-1
        'método_da_referência': {P: 'ADW', RS: 'ADW', UR: 'ADW', VT: 'ADW',      # IN-2 (l.230; nota da l.87)
                                 TX: 'IDW com altitude', TN: 'IDW com altitude'},
    },
    'decisão': {
        'métrica': 'RMSE',                                     # IN-2 (l.230)
        'nível_do_ic': 0.95, 'alfa_do_holm': 0.05,             # IN-2: IC 95% inteiro do lado bom e p de Holm < 0,05
        'família_do_holm': 'por variável',                     # HF-1 (l.242)
        'bloco_graus': 2.0, 'sorteios': 2000,                  # IH-1 (l.257): blocos de 2° × 2°, 2.000 sorteios
        'soma_no_numerador_e_no_denominador_do_p': 1,          # IH-1: fórmula do D37 (l.207-208)
        'blocos_de_leitura_graus': [1.0, 4.0],                 # IH-1: só leitura
        'semente': SEMENTE_BOOTSTRAP_TESTE,                    # SÓ DE TESTE (IH-1 usa a do bootstrap do D39)
    },
}

TOL = 1e-6          # tolerância absoluta das contas exatas (coeficientes, razões, p)
TOL_INT = 1e-5      # interpolação: as distâncias dos casos saem a até 0,0001 km do número redondo do comentário


# ------------------------------------------------------------------------------------------------ ajudas (só montam dados)
def estacao(cod, rede, lat, lon, alt=500.0, uf='MG', regiao=SE, **extra):
    d = {'estação': cod, 'rede': rede, 'latitude': lat, 'longitude': lon, 'altitude': alt,
         'UF': uf, 'região': regiao, 'trocas_de_metadado': []}
    d.update(extra)
    return d


def dias_do_ano(ano):
    d, out = date(ano, 1, 1), []
    while d.year == ano:
        out.append(d)
        d += timedelta(days=1)
    return out


DIAS_DO_MES_2001 = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
SO_PRECIP = {P: {2001: 365}}            # TS-1: a precipitação não faz a estação ser "com alguma variável do ar"
AR_CHEIO = {TX: {2001: 365}}


def perto(a, b, tol=TOL):
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def registros(x):
    if hasattr(x, 'to_dict'):
        x = x.to_dict('records')
    return list(x)


CASOS = []


def caso(ident, funcao, pontos, args, confere):
    CASOS.append({'id': ident, 'função': funcao, 'pontos': pontos, 'args': args, 'confere': confere})


# ================================================================================================ rede_guardada
TODOS_ESTRATOS = [(r, t) for r in REGIOES for t in (SO_P, COM_AR)]


def estratos(**dados):
    """Os 10 estratos esperados; os não citados são n = 0, g = 0 (EG-1). Chave: 'NO_P', 'NO_A', 'NE_P' ..."""
    nome = {'NO': NO, 'NE': NE, 'CO': CO, 'SE': SE, 'SU': SU}
    out = {k: (0, 0) for k in TODOS_ESTRATOS}
    for k, v in dados.items():
        r, t = k.split('_')
        out[(nome[r], SO_P if t == 'P' else COM_AR)] = v
    return out


def confere_guardada(esp_estratos, esp_guardados, chaves=None):
    """esp_guardados = {(região, tipo): {frozenset(códigos), ...}}; chaves = {frozenset: (texto, sha256)}."""
    def f(saida):
        probs = []
        est = {(e['região'], e['tipo']): (e['n'], e['g']) for e in registros(saida['estratos'])}
        if sorted(est) != sorted(TODOS_ESTRATOS):
            probs.append(f'EG-1: os estratos devolvidos não são os 10 (5 regiões × 2 tipos): {sorted(est)}')
        for k, (n, g) in esp_estratos.items():
            if est.get(k) != (n, g):
                probs.append(f'estrato {k}: (n, g) = {est.get(k)}; esperado ({n}, {g})')
        obt = {}
        for s in registros(saida['guardados']):
            obt.setdefault((s['região'], s['tipo']), set()).add(frozenset(s['estações']))
            if chaves is not None and frozenset(s['estações']) in chaves:
                texto, sha = chaves[frozenset(s['estações'])]
                if s.get('texto') != texto:
                    probs.append(f'TX-1: texto da chave {s.get("texto")!r}; esperado {texto!r}')
                if s.get('sha256') != sha:
                    probs.append(f'TX-1: SHA-256 {s.get("sha256")!r}; esperado {sha!r}')
        for k in TODOS_ESTRATOS:
            if obt.get(k, set()) != esp_guardados.get(k, set()):
                probs.append(f'sítios guardados em {k}: {sorted(map(sorted, obt.get(k, set())))}; '
                             f'esperado {sorted(map(sorted, esp_guardados.get(k, set())))}')
        return probs
    return f


def fileira(prefixo, n, uf, regiao, lat, dias, rede=INMET_C, lon0=-50.0):
    """n estações espaçadas de 0,05° de longitude (≈ 5 km; nenhuma a ≤ 1 km de outra), códigos prefixo01..."""
    return [estacao(f'{prefixo}{i:02d}', rede, lat, lon0 + 0.05 * i, uf=uf, regiao=regiao,
                    dias_com_valor_por_ano=copy.deepcopy(dias)) for i in range(1, n + 1)]


# RG-AR3. RG-1 (l.234) + AR-3 (l.244; opção na l.301) + EG-1 (l.264) + RG-9 (l.238) + TS-1 (l.263) + RG-14 (l.240)
# + RE-1 (l.261) + TX-1 (l.265) + RG-4 (l.235). Cada estação é um sítio (≥ 5 km uma da outra).
# g = max(1, ⌊0,10 × n + 0,5⌋) se n ≥ 2; g = 0 se n ≤ 1, à mão:
#   n = 1: g = 0;  n = 2: ⌊0,7⌋ = 0 → 1;  n = 4: ⌊0,9⌋ = 0 → 1;  n = 5: ⌊1,0⌋ = 1;  n = 14: ⌊1,9⌋ = 1;
#   n = 15: ⌊2,0⌋ = 2;  n = 25: ⌊3,0⌋ = 3;  n = 0: g = 0 (EG-1).
# TS-1 (DA4-1: ≥ 292 dias em 365, ≥ 293 em 366, em pelo menos uma variável do ar, num ano civil):
#   SE-P24: temperatura máxima do ar com 291 dias em 2001 → só precipitação;
#   SE-P25: temperatura mínima do ar com 292 dias em 2004 (bissexto, pede 293) → só precipitação;
#   SE-A01: temperatura máxima do ar 292 em 2001 → ar; SE-A02: umidade relativa do ar 293 em 2004 → ar;
#   SE-A03: radiação solar 300 em 2003 → ar; SE-A04: temperatura mínima do ar 291 em 2001 e velocidade do vento a 2 m
#   292 em 2002 → ar (pela velocidade do vento); SE-A05: temperatura máxima do ar 365 em 2005 → ar.
# RG-14: SONDA, LABREN e BSRN no Sul ficam fora: Sul "com ar" tem n = 1 (S-A01) → g = 0; se entrassem, n = 4, g = 1.
# Sítios guardados = os g primeiros em ordem crescente do SHA-256 (hexadecimal minúsculo) do texto
# "<código>+582731946" (TX-1), tirados com sha256sum:
#   NE-P: NE-P02 (05c66a19...); NE-A: NE-A04 (349ea6a8...); CO-P: CO-P12 (13f9ac9a...);
#   CO-A: CO-A14 (08ee8ffe...) e CO-A06 (0d60e240...); SE-P: SE-P21 (019b17fe...), SE-P09 (073d5775...) e
#   SE-P01 (0a628e3a...); SE-A: SE-A04 (27986a1d...).
_cad = (fileira('N-P', 1, 'AM', NO, -3.0, SO_PRECIP)
        + fileira('NE-P', 2, 'BA', NE, -12.0, SO_PRECIP)
        + fileira('NE-A', 4, 'PE', NE, -8.0, AR_CHEIO)
        + fileira('CO-P', 14, 'GO', CO, -16.0, SO_PRECIP)
        + fileira('CO-A', 15, 'MT', CO, -13.0, AR_CHEIO)
        + fileira('SE-P', 23, 'SP', SE, -22.0, SO_PRECIP)
        + [estacao('SE-P24', INMET_C, -23.0, -50.0, uf='SP', regiao=SE,
                   dias_com_valor_por_ano={P: {2001: 365}, TX: {2001: 291}}),
           estacao('SE-P25', INMET_C, -23.0, -49.9, uf='SP', regiao=SE,
                   dias_com_valor_por_ano={P: {2004: 366}, TN: {2004: 292}}),
           estacao('SE-A01', INMET_C, -24.0, -50.0, uf='SP', regiao=SE, dias_com_valor_por_ano={TX: {2001: 292}}),
           estacao('SE-A02', INMET_C, -24.0, -49.9, uf='SP', regiao=SE, dias_com_valor_por_ano={UR: {2004: 293}}),
           estacao('SE-A03', INMET_C, -24.0, -49.8, uf='SP', regiao=SE, dias_com_valor_por_ano={RS: {2003: 300}}),
           estacao('SE-A04', INMET_C, -24.0, -49.7, uf='SP', regiao=SE,
                   dias_com_valor_por_ano={TN: {2001: 291}, VT: {2002: 292}}),
           estacao('SE-A05', INMET_C, -24.0, -49.6, uf='SP', regiao=SE, dias_com_valor_por_ano={TX: {2005: 365}}),
           estacao('S-A01', INMET_A, -30.0, -51.0, uf='RS', regiao=SU, dias_com_valor_por_ano=AR_CHEIO),
           estacao('SO-01', 'SONDA', -27.6, -48.5, uf='SC', regiao=SU, dias_com_valor_por_ano={RS: {2010: 365}}),
           estacao('LB-01', 'LABREN', -25.4, -49.3, uf='PR', regiao=SU, dias_com_valor_por_ano={RS: {2012: 366}}),
           estacao('BS-01', 'BSRN', -27.5, -48.6, uf='SC', regiao=SU, dias_com_valor_por_ano={RS: {2011: 365}})])
_f = frozenset
caso('RG-AR3', 'rede_guardada',
     'RG-1 l.234; AR-3 l.244 (l.301); EG-1 l.264; RG-9 l.238; TS-1 l.263; RG-14 l.240; TX-1 l.265; RG-4 l.235',
     (_cad, REGRAS),
     confere_guardada(
         estratos(NO_P=(1, 0), NE_P=(2, 1), NE_A=(4, 1), CO_P=(14, 1), CO_A=(15, 2), SE_P=(25, 3), SE_A=(5, 1),
                  SU_A=(1, 0)),
         {(NE, SO_P): {_f(['NE-P02'])}, (NE, COM_AR): {_f(['NE-A04'])}, (CO, SO_P): {_f(['CO-P12'])},
          (CO, COM_AR): {_f(['CO-A14']), _f(['CO-A06'])},
          (SE, SO_P): {_f(['SE-P21']), _f(['SE-P09']), _f(['SE-P01'])}, (SE, COM_AR): {_f(['SE-A04'])}}))

# RG-SHA. RG-6 (l.237; cadeia ≤ 1 km) + (w)/TS-1 (sítio com os dois tipos conta como "com ar", l.263 e l.300)
# + OS-2 (l.246; opção na l.318) + TX-1 (l.265; opção na l.458) + OC-1 (EMENDA3 l.503: texto, byte a byte, em UTF-8;
# dígitos antes das maiúsculas, maiúsculas antes das minúsculas). Sudeste (MG), longitude −44°.
#   Cadeia T: B10 (−21,000000) com temperatura máxima do ar; B9 (−20,992805), a 0,80 km de B10, e b1 (−20,985610), a
#   0,80 km de B9 e 1,60 km de B10, só precipitação: um sítio só, "com ar"; ordem OC-1: "B10" < "B9" < "b1".
#   B11 (−20,974818) fica a 1,20 km de b1: sítio próprio (com ar).
#   Par: 83867 (−21,500000) e A302 (−21,495504), a 0,50 km, só precipitação: um sítio; "83867" < "A302".
#   Soltos: 0042, C4, C9 (com ar) e C2 (só precipitação), ≥ 50 km de tudo.
#   Sudeste com ar: n = 5 (T, B11, 0042, C4, C9) → g = 1; SHA-256 (sha256sum):
#     "B10+B9+b1+582731946" → 3ec48641...; "B11+582731946" → 828a3b68...; "C4+582731946" → a0d81b15...;
#     "0042+582731946" → e5186ca8...; "C9+582731946" → e900bc30... → guarda T.
#   Sudeste só precipitação: n = 2 (par, C2) → g = 1; "83867+A302+582731946" → 9a2ee72a...;
#     "C2+582731946" → ec5ca986... → guarda o par.
_cad = [estacao('B10', INMET_A, -21.000000, -44.0, dias_com_valor_por_ano=AR_CHEIO),
        estacao('B9', ANA_C, -20.992805, -44.0, dias_com_valor_por_ano=SO_PRECIP),
        estacao('b1', ANA_C, -20.985610, -44.0, dias_com_valor_por_ano=SO_PRECIP),
        estacao('B11', INMET_C, -20.974818, -44.0, dias_com_valor_por_ano=AR_CHEIO),
        estacao('83867', INMET_C, -21.500000, -44.0, dias_com_valor_por_ano=SO_PRECIP),
        estacao('A302', INMET_A, -21.495504, -44.0, dias_com_valor_por_ano=SO_PRECIP),
        estacao('0042', INMET_C, -22.000000, -44.0, dias_com_valor_por_ano=AR_CHEIO),
        estacao('C4', INMET_C, -22.500000, -44.0, dias_com_valor_por_ano=AR_CHEIO),
        estacao('C9', INMET_C, -23.000000, -44.0, dias_com_valor_por_ano=AR_CHEIO),
        estacao('C2', ANA_C, -23.500000, -44.0, dias_com_valor_por_ano=SO_PRECIP)]
_T, _PAR = _f(['B10', 'B9', 'b1']), _f(['83867', 'A302'])
caso('RG-SHA', 'rede_guardada', 'RG-6 l.237; TS-1 l.263 e (w) l.565; OS-2 l.246; TX-1 l.265; OC-1 EMENDA3 l.506',
     (_cad, REGRAS),
     confere_guardada(
         estratos(SE_A=(5, 1), SE_P=(2, 1)),
         {(SE, COM_AR): {_T}, (SE, SO_P): {_PAR}},
         chaves={_T: ('B10+B9+b1+582731946',
                      '3ec486415f5ce10c9e3c5067909c93d20e51b6448dee26f2c5c423fa48422731'),
                 _PAR: ('83867+A302+582731946',
                        '9a2ee72a5806e7bf35aa53dad6558583e7132effe733d3ebad94ab7efd526d99')}))

# RG-RE. RE-1 (l.261) e a nota de 16/12 (l.262): região pela UF do cadastro, normalizada e com a sigla → nome; sem UF,
# a região da estação com UF mais próxima (haversine). 'região' vem None em todas. Todas só precipitação.
#   RE-RO 'RO' → Norte; RE-RON 'Rondônia' → RONDONIA → Norte; RE-SEMUF sem UF, a 10,0 km de RE-RO e a 30,0 km de
#   RE-MT → Norte; RE-MT 'MT' → Centro-Oeste; RE-mt ' mt ' → MT → Centro-Oeste; RE-SP 'São Paulo' → SAO PAULO →
#   Sudeste. Norte: n = 3 → g = 1: "RE-RON+582731946" → 39aa1bae... < "RE-RO+..." → 41100551... <
#   "RE-SEMUF+..." → b87ff7e6... → guarda RE-RON. Centro-Oeste: n = 2 → g = 1: "RE-MT+..." → 3a909806... <
#   "RE-mt+..." → f1c766b9... → guarda RE-MT. Sudeste: n = 1 → g = 0.
_cad = [estacao('RE-RO', ANA_C, -10.000000, -62.000000, uf='RO', regiao=None, dias_com_valor_por_ano=SO_PRECIP),
        estacao('RE-SEMUF', ANA_C, -10.000000, -61.908673, uf=None, regiao=None, dias_com_valor_por_ano=SO_PRECIP),
        estacao('RE-MT', ANA_C, -10.000000, -61.634713, uf='MT', regiao=None, dias_com_valor_por_ano=SO_PRECIP),
        estacao('RE-mt', ANA_C, -14.000000, -56.000000, uf=' mt ', regiao=None, dias_com_valor_por_ano=SO_PRECIP),
        estacao('RE-RON', ANA_C, -9.000000, -63.000000, uf='Rondônia', regiao=None,
                dias_com_valor_por_ano=SO_PRECIP),
        estacao('RE-SP', ANA_C, -23.500000, -46.600000, uf='São Paulo', regiao=None,
                dias_com_valor_por_ano=SO_PRECIP)]
caso('RG-RE', 'rede_guardada', 'RE-1 l.261 e nota da l.262; (y) l.578', (_cad, REGRAS),
     confere_guardada(estratos(NO_P=(3, 1), CO_P=(2, 1), SE_P=(1, 0)),
                      {(NO, SO_P): {_f(['RE-RON'])}, (CO, SO_P): {_f(['RE-MT'])}}))

# RG-SD. SD-1 (l.254; opção na l.371): sítio que cruza a divisa fica na região com mais estações; no empate, na região
# da primeira estação na ordem OC-1. Todas só precipitação, longitude −47°.
#   Sítio X: X1 (−19,000000, MG), X2 (−18,992805, MG, 0,80 km), X3 (−18,985610, GO, 0,80 km de X2) → 2 × 1 → Sudeste.
#   Sítio Y: Y1 (−18,000000, GO) e Y2 (−17,995504, MG, 0,50 km) → 1 × 1; "Y1" < "Y2" → Centro-Oeste.
#   Sudeste só precipitação: n = 1, g = 0; Centro-Oeste só precipitação: n = 1, g = 0.
_cad = [estacao('X1', ANA_C, -19.000000, -47.0, uf='MG', regiao=SE, dias_com_valor_por_ano=SO_PRECIP),
        estacao('X2', ANA_C, -18.992805, -47.0, uf='MG', regiao=SE, dias_com_valor_por_ano=SO_PRECIP),
        estacao('X3', ANA_C, -18.985610, -47.0, uf='GO', regiao=CO, dias_com_valor_por_ano=SO_PRECIP),
        estacao('Y2', ANA_C, -17.995504, -47.0, uf='MG', regiao=SE, dias_com_valor_por_ano=SO_PRECIP),
        estacao('Y1', ANA_C, -18.000000, -47.0, uf='GO', regiao=CO, dias_com_valor_por_ano=SO_PRECIP)]
caso('RG-SD', 'rede_guardada', 'SD-1 l.254 (l.371); RG-6 l.237; OC-1 EMENDA3 l.506', (_cad, REGRAS),
     confere_guardada(estratos(SE_P=(1, 0), CO_P=(1, 0)), {}))


# ================================================================================================ dobras
def confere_dobras(esp_grupo, esp_sitios):
    def f(saida):
        probs = []
        grupo = {k: int(v) for k, v in dict(saida['grupo']).items()}
        if set(grupo) != set(esp_grupo):
            probs.append(f'estações da grade: a mais {sorted(set(grupo) - set(esp_grupo))}, '
                         f'faltando {sorted(set(esp_grupo) - set(grupo))}')
        for k, g in esp_grupo.items():
            if k in grupo and grupo[k] != g:
                probs.append(f'DB-3/BB-1: grupo de {k} = {grupo[k]}; esperado {g}')
        sit = {frozenset(s) for s in saida['sítios'] if len(s) >= 2}
        if sit != esp_sitios:
            probs.append(f'GD-1: sítios com 2 ou mais estações {sorted(map(sorted, sit))}; '
                         f'esperado {sorted(map(sorted, esp_sitios))}')
        return probs
    return f


# DOB-1. DB-3 (l.251; opção na l.351): grupo = resto, de 0 a 9, de (⌊latitude⌋ + 3 × ⌊longitude⌋) por 10; BB-1
# (l.266; opção na l.560): piso matemático com 6 casas (sobre o grau inteiro, o bloco ao norte ou a leste); GD-1
# (l.258; opção na l.413); RG-11 (l.239) e RG-14 (l.240): as estações guardadas e SONDA, LABREN e BSRN não entram na
# grade. Contas à mão (o resto é sempre de 0 a 9: −145 = −15 × 10 + 5):
#   D-01 (−15,500000; −47,900000): −16 + 3 × (−48) = −160 → 0
#   D-02 (−10,000000; −45,000000): −10 + 3 × (−45) = −145 → 5   (grau inteiro: bloco −10, ao norte; BB-1)
#   D-03 (−10,000001; −46,500000): −11 + 3 × (−47) = −152 → 8   (−10,000001 fica no bloco −11; BB-1)
#   D-04 (−12,300000; −45,000001): −13 + 3 × (−46) = −151 → 9   (−45,000001 fica no bloco −46)
#   D-05 (−3,123456; −60,654321): −4 + 3 × (−61) = −187 → 3
#   D-06 (−29,999999; −51,000000): −30 + 3 × (−51) = −183 → 7
#   D-07 (2,500000; −60,000000): 2 + 3 × (−60) = −178 → 2
#   D-08 (−22,900000; −43,200000): −23 + 3 × (−44) = −155 → 5   (truncar com int() daria −22 e −43: fora das opções)
#   D-09 (−8,050000; −34,900000): −9 + 3 × (−35) = −114 → 6
#   G-1 (−19,997750; −45,500000): −20 + 3 × (−46) = −158 → 2;  G-2 (−20,002250; −45,500000): −21 − 138 = −159 → 1;
#     G-1 e G-2 a 0,50 km, dos dois lados da linha de −20°: um sítio (GD-1), em grupos diferentes.
#   H-1 (−25,000000; −49,000000), H-2 (−24,992805), H-3 (−24,985610): −25 + 3 × (−49) = −172 → 8; cadeia de 0,80 km:
#     um sítio. H-4 (−24,974818), a 1,20 km de H-3: grupo 8, sítio próprio.
#   Fora da grade: K-1 e o sítio K-2/K-3 (guardados), SO-1 (SONDA).
_cad = [estacao('D-01', INMET_C, -15.500000, -47.900000), estacao('D-02', INMET_C, -10.000000, -45.000000),
        estacao('D-03', INMET_C, -10.000001, -46.500000), estacao('D-04', INMET_C, -12.300000, -45.000001),
        estacao('D-05', INMET_C, -3.123456, -60.654321), estacao('D-06', INMET_C, -29.999999, -51.000000),
        estacao('D-07', INMET_C, 2.500000, -60.000000), estacao('D-08', INMET_C, -22.900000, -43.200000),
        estacao('D-09', INMET_C, -8.050000, -34.900000),
        estacao('G-1', INMET_A, -19.997750, -45.500000), estacao('G-2', ANA_C, -20.002250, -45.500000),
        estacao('H-1', ANA_C, -25.000000, -49.000000), estacao('H-2', ANA_C, -24.992805, -49.000000),
        estacao('H-3', ANA_C, -24.985610, -49.000000), estacao('H-4', ANA_C, -24.974818, -49.000000),
        estacao('K-1', ANA_C, -18.500000, -48.500000), estacao('K-2', ANA_C, -17.500000, -48.500000),
        estacao('K-3', INMET_C, -17.495504, -48.500000), estacao('SO-1', 'SONDA', -27.600000, -48.500000)]
_guardada = {'estratos': [], 'guardados': [
    {'região': CO, 'tipo': SO_P, 'estações': ['K-1'], 'texto': '(não usado neste caso)', 'sha256': ''},
    {'região': CO, 'tipo': SO_P, 'estações': ['K-2', 'K-3'], 'texto': '(não usado neste caso)', 'sha256': ''}]}
caso('DOB-1', 'dobras', 'DB-3 l.251 (l.351); BB-1 l.266 (l.560); GD-1 l.258 (l.413); RG-11 l.239; RG-14 l.240',
     (_cad, _guardada, REGRAS),
     confere_dobras({'D-01': 0, 'D-02': 5, 'D-03': 8, 'D-04': 9, 'D-05': 3, 'D-06': 7, 'D-07': 2, 'D-08': 5,
                     'D-09': 6, 'G-1': 2, 'G-2': 1, 'H-1': 8, 'H-2': 8, 'H-3': 8, 'H-4': 8},
                    {frozenset(['G-1', 'G-2']), frozenset(['H-1', 'H-2', 'H-3'])}))


# ================================================================================================ angstrom
def par_angstrom(conv, auto, regiao, anos, a, b, dist=0.3, falha_qc=()):
    """Um par × dia; Rs = (a + b × n/N) × Ra exato; n/N = 0,2 nos dias ímpares do mês e 0,8 nos pares; Ra = 40 MJ
    m⁻² d⁻¹ e N = 12 h em todos os dias (sintético). falha_qc = dias reprovados no QC da convencional."""
    out = []
    for ano in anos:
        for d in dias_do_ano(ano):
            x = 0.2 if d.day % 2 == 1 else 0.8
            out.append({'convencional': conv, 'automática': auto, 'região': regiao, 'distância_km': dist,
                        'data': d, 'Rs_MJ_m2_d': (a + b * x) * 40.0, 'insolação_h': x * 12.0, 'N_h': 12.0,
                        'Ra_MJ_m2_d': 40.0, 'qc_convencional': d not in falha_qc, 'qc_automática': True})
    return out


def confere_angstrom(esp_celulas, esp_conf):
    """esp_celulas = {(região, mês): (a, b, pares ou None, dias ou None, genérico?)};
    esp_conf = {(região, mês, coeficiente): (viés, rmse, viés %, rmse %)}: viés e RMSE em MJ m⁻² d⁻¹ e em % da média
    medida (PC-1)."""
    def f(saida):
        probs = []
        cel = {(c['região'], int(c['mês'])): c for c in registros(saida['células'])}
        if len(cel) != 60:
            probs.append(f'AN-1: {len(cel)} células região × mês; esperado 60 (5 × 12)')
        for k, (a, b, pares, dias, gen) in esp_celulas.items():
            c = cel.get(k)
            if c is None:
                probs.append(f'célula {k} não saiu')
                continue
            if not (perto(c['a'], a) and perto(c['b'], b)):
                probs.append(f'célula {k}: a = {c["a"]}, b = {c["b"]}; esperado a = {a}, b = {b}')
            if pares is not None and c['pares'] != pares:
                probs.append(f'célula {k}: {c["pares"]} pares; esperado {pares}')
            if dias is not None and c['dias'] != dias:
                probs.append(f'célula {k}: {c["dias"]} dias; esperado {dias}')
            tem = bool(c.get('aviso')) and GENERICO in str(c.get('aviso'))
            if tem != gen:
                probs.append(f'AN-8: célula {k} com aviso {c.get("aviso")!r}; esperado '
                             f'{GENERICO + " (com aviso)" if gen else "sem aviso"}')
        conf = {(c['região'], int(c['mês']), c['coeficiente']): c for c in registros(saida['conferência'])}
        for k, (vies, rmse, vies_pct, rmse_pct) in esp_conf.items():
            c = conf.get(k)
            if c is None:
                probs.append(f'AN-10: linha {k} não saiu')
                continue
            if not (perto(c['viés_MJ_m2_d'], vies) and perto(c['rmse_MJ_m2_d'], rmse)):
                probs.append(f'AN-10 {k}: viés {c["viés_MJ_m2_d"]}, RMSE {c["rmse_MJ_m2_d"]} MJ m⁻² d⁻¹; '
                             f'esperado viés {vies}, RMSE {rmse}')
            if not (perto(c['viés_pct'], vies_pct) and perto(c['rmse_pct'], rmse_pct)):
                probs.append(f'PC-1 {k}: viés {c["viés_pct"]} %, RMSE {c["rmse_pct"]} % da média medida; '
                             f'esperado viés {vies_pct} %, RMSE {rmse_pct} %')
        return probs
    return f


# ANG-1. AN-1 (l.223), AN-4 (l.224), AN-6 (l.225), AN-8 (l.226), AN-10 (l.227), RA-1 (l.270; opção na l.586), RG-11
# (l.239). Contas à mão:
#   Sul: 4 pares, 2001, a = 0,30 e b = 0,45 sem ruído → em cada mês a = 0,30, b = 0,45 (a RA-1 devolve a reta exata,
#     l.586); pares = 4; dias = 4 × dias do mês (janeiro 124, fevereiro 112, ...).
#   Sudeste: pares A (2001 e 2002, a = 0,20), B (0,30), C (0,40) e D (0,30), só 2001, b = 0,50 em todos; o mesmo
#     desenho de n/N em cada par e mês, então a inclinação sai 0,50 e o intercepto é a média dos a pesada pelos dias
#     (RA-1: todos os dias juntos, sem pesos): (2 × 0,20 + 0,30 + 0,40 + 0,30) ÷ 5 = 0,28. A RA-2 (peso igual por
#     par) daria 0,30 e a RA-3 (mediana dos pares) daria 0,30. dias = 5 × dias do mês (janeiro 155).
#   Nordeste: N1 e N2 válidos; N3 a 1,5 km (AN-4: > 1 km), N4 com 1 dia reprovado no QC da convencional (364 dias em
#     comum < 365) e N5 com a automática guardada (RG-11) não entram → 2 pares válidos < 3 → genérico 0,25/0,50 com
#     o aviso "Angström genérico" nos 12 meses (com qualquer um dos três aceito, seriam 3 pares e haveria calibração).
#   Norte e Centro-Oeste: sem par → genérico, com aviso, pares = 0.
#   AN-10, janeiro (viés = estimado − medido, PC-1, em MJ m⁻² d⁻¹; Ra = 40):
#     Sul calibrado: cada par de fora é previsto pelos outros 3, com a reta exata → viés 0, RMSE 0.
#     Sul genérico: erro = (0,25 + 0,50 x − 0,30 − 0,45 x) × 40 = −2 + 2x → −1,6 nos 16 dias ímpares (x = 0,2) e −0,4
#       nos 15 pares (x = 0,8): viés = (16 × −1,6 + 15 × −0,4) ÷ 31 = −31,6 ÷ 31 = −1,0193548;
#       RMSE = √((16 × 2,56 + 15 × 0,16) ÷ 31) = √(43,36 ÷ 31) = 1,1826706.
#     Sudeste calibrado, um par de fora (os outros 3 ficam, ≥ 3; inclinação 0,50 em todos):
#       sem A: a = (0,30 + 0,40 + 0,30) ÷ 3 = 1/3 → erro em A = (1/3 − 0,20) × 40 = +16/3 (62 dias);
#       sem B: a = (2 × 0,20 + 0,40 + 0,30) ÷ 4 = 0,275 → erro em B = −1,0 (31 dias);
#       sem C: a = (0,40 + 0,30 + 0,30) ÷ 4 = 0,25 → erro em C = −6,0 (31 dias);
#       sem D: a = (0,40 + 0,30 + 0,40) ÷ 4 = 0,275 → erro em D = −1,0 (31 dias);
#       viés = (62 × 16/3 − 31 − 186 − 31) ÷ 155 = 248/465 = 0,5333333;
#       RMSE = √((62 × 256/9 + 31 + 31 × 36 + 31) ÷ 155) = √(26.474 ÷ 1.395) = 4,3563491.
#     Sudeste genérico: erro = (0,25 − a do par) × 40 → A +2,0, B −2,0, C −6,0, D −2,0:
#       viés = (62 × 2 − 31 × 2 − 31 × 6 − 31 × 2) ÷ 155 = −186 ÷ 155 = −1,2;
#       RMSE = √((62 × 4 + 31 × 4 + 31 × 36 + 31 × 4) ÷ 155) = √(1.612 ÷ 155) = √10,4 = 3,2249031.
#   PC-1, o % (base = média da radiação solar medida nos dias conferidos da célula, janeiro; Rs = (a + b x) × 40;
#     janeiro tem 16 dias ímpares (x = 0,2) e 15 pares (x = 0,8), então a média de x é (16 × 0,2 + 15 × 0,8) ÷ 31 =
#     15,2 ÷ 31):
#     Sul: a = 0,30 e b = 0,45 em todos os pares → média medida = (0,30 + 0,45 × 15,2 ÷ 31) × 40 = 645,6 ÷ 31 =
#       20,825806 MJ m⁻² d⁻¹. Calibrado: 0 % e 0 %. Genérico: viés = −31,6 ÷ 31 → −31,6 ÷ 645,6 × 100 = −4,894672 %;
#       RMSE = 1,1826706 ÷ 20,825806 × 100 = 5,678870 %.
#     Sudeste: média medida = (média dos a pesada pelos dias, 0,28 + 0,50 × 15,2 ÷ 31) × 40 = 651,2 ÷ 31 =
#       21,006452 MJ m⁻² d⁻¹. Calibrado: viés = 0,5333333 ÷ 21,006452 × 100 = 2,538903 %; RMSE = 4,3563491 ÷
#       21,006452 × 100 = 20,738149 %. Genérico: viés = −1,2 ÷ 21,006452 × 100 = −5,712531 %; RMSE = 3,2249031 ÷
#       21,006452 × 100 = 15,351965 %.
#     Com a PC-2 (base = média ESTIMADA pelo genérico), o Sul genérico daria −1,0193548 ÷ (20,825806 − 1,019355) ×
#       100 = −5,146 %, e este caso a rejeitaria.
_pares = []
for _i in range(1, 5):
    _pares += par_angstrom(f'S-C{_i}', f'S-A{_i}', SU, [2001], 0.30, 0.45)
_pares += par_angstrom('SE-C1', 'SE-A1', SE, [2001, 2002], 0.20, 0.50)
_pares += par_angstrom('SE-C2', 'SE-A2', SE, [2001], 0.30, 0.50)
_pares += par_angstrom('SE-C3', 'SE-A3', SE, [2001], 0.40, 0.50)
_pares += par_angstrom('SE-C4', 'SE-A4', SE, [2001], 0.30, 0.50)
_pares += par_angstrom('NE-C1', 'NE-A1', NE, [2001], 0.35, 0.40)
_pares += par_angstrom('NE-C2', 'NE-A2', NE, [2001], 0.35, 0.40)
_pares += par_angstrom('NE-C3', 'NE-A3', NE, [2001], 0.35, 0.40, dist=1.5)
_pares += par_angstrom('NE-C4', 'NE-A4', NE, [2001], 0.35, 0.40, falha_qc=(date(2001, 6, 15),))
_pares += par_angstrom('NE-C5', 'NE-A5', NE, [2001], 0.35, 0.40)
_guardada = {'estratos': [], 'guardados': [
    {'região': NE, 'tipo': COM_AR, 'estações': ['NE-A5'], 'texto': '(não usado neste caso)', 'sha256': ''}]}
_cel = {}
for _m in range(1, 13):
    _dm = DIAS_DO_MES_2001[_m - 1]
    _cel[(SU, _m)] = (0.30, 0.45, 4, 4 * _dm, False)
    _cel[(SE, _m)] = (0.28, 0.50, 4, 5 * _dm, False)
    _cel[(NE, _m)] = (0.25, 0.50, 2, None, True)
    _cel[(NO, _m)] = (0.25, 0.50, 0, None, True)
    _cel[(CO, _m)] = (0.25, 0.50, 0, None, True)
caso('ANG-1', 'angstrom', 'AN-1 l.223; AN-4 l.224; AN-6 l.225; AN-8 l.226; AN-10 l.227; RA-1 l.270 (l.586); RG-11 l.239',
     (_pares, _guardada, REGRAS),
     confere_angstrom(_cel, {(SU, 1, 'calibrado'): (0.0, 0.0, 0.0, 0.0),
                             (SU, 1, 'genérico'): (-1.0193548387, 1.1826705701, -4.8946716233, 5.6788704574),
                             (SE, 1, 'calibrado'): (0.5333333333, 4.3563491341, 2.5389025389, 20.7381485192),
                             (SE, 1, 'genérico'): (-1.2, 3.2249030993, -5.7125307125, 15.3519649997)}))


# ================================================================================================ vento
def par_vento(e2, ez, razao, dist=0.4, anos=(2001, 2002, 2003)):
    """Um par × dia; velocidade a z em ciclo 2, 3, 4, 5 m s⁻¹; a 2 m = razão × a de z, exata em todos os dias."""
    out, i = [], 0
    for ano in anos:
        for d in dias_do_ano(ano):
            uz = [2.0, 3.0, 4.0, 5.0][i % 4]
            out.append({'estação_2m': e2, 'estação_z': ez, 'distância_km': dist, 'data': d,
                        'velocidade_2m': razao * uz, 'velocidade_z': uz})
            i += 1
    return out


def confere_vento(esp_regioes, esp_fora):
    """esp_regioes = {região: (razão, fator)} ou {região: None} para a região só com o aviso."""
    def f(saida):
        probs = []
        reg = {r['região']: r for r in registros(saida['regiões'])}
        for r, esp in esp_regioes.items():
            x = reg.get(r)
            if x is None:
                probs.append(f'região {r} não saiu')
                continue
            tem = bool(x.get('aviso')) and SEM_CONFERIR in str(x.get('aviso'))
            if esp is None:
                if not tem:
                    probs.append(f'VC-1: {r} sem par devia levar o aviso "{SEM_CONFERIR}"; veio {x.get("aviso")!r}')
                continue
            razao, fator = esp
            if tem:
                probs.append(f'VC-1: {r} tem par e saiu com o aviso {x.get("aviso")!r}')
            if not perto(x['razão_medida'], razao):
                probs.append(f'VC-1: {r} razão medida {x["razão_medida"]}; esperado {razao}')
            if not perto(x['fator_eq47'], fator):
                probs.append(f'VC-1: {r} fator da eq. 47 {x["fator_eq47"]}; esperado {fator}')
            if not (perto(x['ic_inferior'], razao) and perto(x['ic_superior'], razao)):
                probs.append(f'VC-1: {r} IC 95% [{x["ic_inferior"]}, {x["ic_superior"]}]; esperado [{razao}, {razao}]'
                             ' (razão igual em todos os anos)')
        fora = set(saida['fora_do_vento'])
        if fora != esp_fora:
            probs.append(f'VC-4: fora da velocidade do vento {sorted(fora)}; esperado {sorted(esp_fora)}')
        return probs
    return f


# VEN-1. VC-1 (l.228), VC-4 (l.229), RG-11 (l.239); escolha 7-1 (eq. 47; rascunho l.57). Contas à mão:
#   fator(10 m) = 4,87 ÷ ln(67,8 × 10 − 5,42) = 4,87 ÷ ln 672,58 = 4,87 ÷ 6,511120 = 0,747951;
#   fator(3 m) = 4,87 ÷ ln(67,8 × 3 − 5,42) = 4,87 ÷ ln 197,98 = 4,87 ÷ 5,288164 = 0,920924.
#   Sudeste: V2-SE (2 m) × VZ-SE (10 m), 0,4 km, razão 0,70 em todos os dias → razão 0,70, fator 0,747951, IC [0,70;
#     0,70] (todo ano civil sorteado dá 0,70).
#   Centro-Oeste: VZ-CO sem altura, rede INMET convencional → altura da ficha, 10 m (VC-4) → fator 0,747951; razão 0,75.
#   Nordeste: VZ-NE a 3 m → fator 0,920924; razão 0,90.
#   Norte: VZ-NO sem altura e a rede sem altura na ficha → fora da velocidade do vento (VC-4) → sem par → aviso.
#   Sul: o par a 1,5 km não entra (> 1 km) e o outro tem V2-SU2 guardada (RG-11) → sem par → aviso.
#   Fora da velocidade do vento (VC-4): VZ-NO e VX-1 (sem altura, rede sem ficha); VX-2 (sem altura, INMET automática)
#   fica, com 10 m.
_cad = [estacao('V2-SE', INMET_A, -20.0, -44.0, uf='MG', regiao=SE, altura_do_vento_m=2.0),
        estacao('VZ-SE', INMET_C, -20.003597, -44.0, uf='MG', regiao=SE, altura_do_vento_m=10.0),
        estacao('V2-CO', INMET_A, -16.0, -49.0, uf='GO', regiao=CO, altura_do_vento_m=2.0),
        estacao('VZ-CO', INMET_C, -16.003597, -49.0, uf='GO', regiao=CO, altura_do_vento_m=None),
        estacao('V2-NE', INMET_A, -12.0, -39.0, uf='BA', regiao=NE, altura_do_vento_m=2.0),
        estacao('VZ-NE', INMET_C, -12.003597, -39.0, uf='BA', regiao=NE, altura_do_vento_m=3.0),
        estacao('V2-NO', INMET_A, -3.0, -60.0, uf='AM', regiao=NO, altura_do_vento_m=2.0),
        estacao('VZ-NO', SEM_FICHA, -3.003597, -60.0, uf='AM', regiao=NO, altura_do_vento_m=None),
        estacao('V2-SU', INMET_A, -30.0, -51.0, uf='RS', regiao=SU, altura_do_vento_m=2.0),
        estacao('VZ-SU', INMET_C, -30.013490, -51.0, uf='RS', regiao=SU, altura_do_vento_m=10.0),
        estacao('V2-SU2', INMET_A, -29.0, -53.0, uf='RS', regiao=SU, altura_do_vento_m=2.0),
        estacao('VZ-SU2', INMET_C, -29.002698, -53.0, uf='RS', regiao=SU, altura_do_vento_m=10.0),
        estacao('VX-1', SEM_FICHA, -23.0, -47.0, uf='SP', regiao=SE, altura_do_vento_m=None),
        estacao('VX-2', INMET_A, -23.5, -47.5, uf='SP', regiao=SE, altura_do_vento_m=None)]
_pares = (par_vento('V2-SE', 'VZ-SE', 0.70) + par_vento('V2-CO', 'VZ-CO', 0.75) + par_vento('V2-NE', 'VZ-NE', 0.90)
          + par_vento('V2-NO', 'VZ-NO', 0.80) + par_vento('V2-SU', 'VZ-SU', 0.60, dist=1.5)
          + par_vento('V2-SU2', 'VZ-SU2', 0.60, dist=0.3))
_guardada = {'estratos': [], 'guardados': [
    {'região': SU, 'tipo': COM_AR, 'estações': ['V2-SU2'], 'texto': '(não usado neste caso)', 'sha256': ''}]}
caso('VEN-1', 'vento', 'VC-1 l.228; VC-4 l.229; escolha 7-1 (l.57); RG-11 l.239', (_pares, _cad, _guardada, REGRAS),
     confere_vento({SE: (0.70, 0.747951), CO: (0.75, 0.747951), NE: (0.90, 0.920924), NO: None, SU: None},
                   {'VZ-NO', 'VX-1'}))


def confere_vento_ic(razao, ic_inf, ic_sup, esp_fora=frozenset(), unico=False):
    """Uma região (Sudeste) com par: razão medida, IC 95% e fora do vento. unico = o IC tem de sair com os dois lados
    iguais (um só sorteio) e igual a um dos valores possíveis do sorteio em ic_inf (lista)."""
    def f(saida):
        probs = []
        reg = {r['região']: r for r in registros(saida['regiões'])}
        x = reg.get(SE)
        if x is None:
            return ['região SE não saiu']
        if not perto(x['razão_medida'], razao):
            probs.append(f'VC-1: razão medida {x["razão_medida"]}; esperado {razao}')
        if unico:
            if not perto(x['ic_inferior'], x['ic_superior']):
                probs.append(f'VS-1: com 1 sorteio o IC devia ter os dois lados iguais; veio [{x["ic_inferior"]}, '
                             f'{x["ic_superior"]}]')
            if not any(perto(x['ic_inferior'], e) for e in ic_inf):
                probs.append(f'VS-1: com 1 sorteio o IC devia cair em um de {ic_inf}; veio {x["ic_inferior"]}')
        elif not (perto(x['ic_inferior'], ic_inf) and perto(x['ic_superior'], ic_sup)):
            probs.append(f'VS-1: IC 95% [{x["ic_inferior"]}, {x["ic_superior"]}]; esperado [{ic_inf}, {ic_sup}]')
        fora = set(saida['fora_do_vento'])
        if fora != set(esp_fora):
            probs.append(f'VC-4: fora da velocidade do vento {sorted(fora)}; esperado {sorted(esp_fora)}')
        return probs
    return f


# VEN-2. VS-1 (escolha de 17/12/2026, item (ae)), VC-1 (l.228): IC 95% por reamostragem em blocos de 1 ano civil, com
# 2.000 sorteios. Um par V2-SE × VZ-SE a 0,4 km em dois anos civis, 2001 com a razão 0,60 e 2002 com 0,80 (365 dias
# cada; a velocidade a z em ciclo 2, 3, 4, 5 em cada ano, então os dois anos têm a mesma soma: 1.276 m s⁻¹; a razão
# medida do conjunto é (0,60 + 0,80) ÷ 2 = 0,70). Cada sorteio escolhe 2 anos, com reposição: (2001, 2001) → 0,60
# (probabilidade 1/4), (2001, 2002) ou (2002, 2001) → 0,70 (1/2) e (2002, 2002) → 0,80 (1/4). Com 2.000 sorteios, o
# percentil 2,5% e o 97,5% caem em sorteios (2001, 2001) e (2002, 2002) (cerca de 500 de cada) e valem 0,60 e 0,80
# em qualquer semente e em qualquer regra de interpolação do percentil: IC 95% = [0,60; 0,80]. Leitura declarada: IC
# por percentil, como a DS-1 (D39 l.394); a VC-1 e a PP1 não fixam o método do IC (⚠). Reamostrar DIAS em vez
# de anos daria um IC estreito em volta de 0,70 (e não o que a VC-1 pede). Fator da eq. 47 e região como no VEN-1.
_cad2 = [estacao('V2-SE', INMET_A, -20.0, -44.0, uf='MG', regiao=SE, altura_do_vento_m=2.0),
         estacao('VZ-SE', INMET_C, -20.003597, -44.0, uf='MG', regiao=SE, altura_do_vento_m=10.0)]
_pares2 = par_vento('V2-SE', 'VZ-SE', 0.60, anos=(2001,)) + par_vento('V2-SE', 'VZ-SE', 0.80, anos=(2002,))
_guardada2 = {'estratos': [], 'guardados': []}
caso('VEN-2', 'vento', 'VS-1 (ae); VC-1 l.228: IC 95% em blocos de 1 ano civil, 2.000 sorteios',
     (_pares2, _cad2, _guardada2, REGRAS), confere_vento_ic(0.70, 0.60, 0.80))

# VEN-3. VS-1: o número de sorteios vem do `regras` (REGRAS['vento']['sorteios']), não de um número escrito no código.
# Os mesmos dados do VEN-2 com 1 sorteio: o IC sai com os dois lados iguais (um só valor) e esse valor é um dos três
# possíveis de um sorteio de 2 anos: 0,60, 0,70 ou 0,80 (qualquer semente).
_regras3 = copy.deepcopy(REGRAS)
_regras3['vento']['sorteios'] = 1
caso('VEN-3', 'vento', 'VS-1 (ae); IF-1 (a) l.622 (nada embutido no código): sorteios lidos do regras (1 sorteio)',
     (_pares2, _cad2, _guardada2, _regras3), confere_vento_ic(0.70, [0.60, 0.70, 0.80], None, unico=True))


# ================================================================================================ interpolar
D1 = 0.899322       # 0,899322° de arco = 100,0000 km (haversine, raio 6.371,0 km): 6.371 × 0,899322 × π ÷ 180
D2 = 1.798644       # 200,0001 km


def v(cod, lat, lon, valor, alt=500.0):
    return {'estação': cod, 'latitude': lat, 'longitude': lon, 'altitude': alt, 'valor': valor}


def pt(nome, lat=0.0, lon=0.0, alt=500.0):
    return {'ponto': nome, 'latitude': lat, 'longitude': lon, 'altitude': alt}


def confere_valores(esp):
    """esp = {ponto: valor esperado (None = falta)}."""
    def f(saida):
        probs = []
        if isinstance(saida, dict):
            obt = dict(saida)
        else:
            obt = {r['ponto']: r['valor'] for r in registros(saida)}
        for k, e in esp.items():
            if k not in obt:
                probs.append(f'ponto {k} não saiu')
            elif e is None:
                if obt[k] is not None:
                    probs.append(f'MN-1: ponto {k} = {obt[k]}; esperado falta (None)')
            elif not perto(obt[k], e, TOL_INT):
                probs.append(f'ponto {k} = {obt[k]}; esperado {e}')
        return probs
    return f


def interp(ident, pontos_txt, valores, pontos, metodo, variavel, esperado):
    caso(ident, 'interpolar', pontos_txt, (valores, pontos, metodo, {'variável': variavel}, REGRAS),
         confere_valores(esperado))


# Vizinhas equidistantes no equador: N (D1, 0), S (−D1, 0), L (0, D1) e O (0, −D1) ficam exatamente à mesma distância
# do ponto (0, 0) na haversine (o termo de cada uma é sin²(D1/2)). Azimute do ponto para N = 0°, para L = 90°, para
# S = 180°: θ(N, L) = 90° (1 − cos θ = 1), θ(N, S) = 180° (1 − cos θ = 2), θ entre duas no mesmo lugar = 0.
# PQ-1 (l.276): em todos os casos o valor é o do ponto dado (sem média de sub-pontos de 0,05° na precipitação).

# INT-MP. MP-1 (l.274; opção na l.502), IDW (potência 2): 4 vizinhas a 100 km com 10 mm e 1 a 100 km com 0 mm:
# pesos iguais → (4 × 10 + 0) ÷ 5 = 8,0 mm (o exemplo da l.502).
interp('INT-MP', 'MP-1 l.274 (l.502); IDW, D39 l.111; GE-1 l.272',
       [v('N', D1, 0, 10.0), v('S', -D1, 0, 10.0), v('L', 0, D1, 10.0), v('O', 0, -D1, 10.0), v('N2', D1, 0, 0.0)],
       [pt('p')], 'IDW', P, {'p': 8.0})

# INT-DN. DN-1 (l.274; opção na l.505), ADW da precipitação: 4 vizinhas a 100 km ao norte com 10 mm e 1 a 100 km ao
# sul com 0 mm; w iguais (mesma distância). Norte: a = (w × 2) ÷ (4 w) = 0,5 (as outras 3 do norte têm θ = 0) →
# W = 1,5 w; sul: a = (4 × 2 w) ÷ (4 w) = 2,0 → W = 3 w. Valor = (4 × 1,5 × 10 + 3 × 0) ÷ (4 × 1,5 + 3) = 60 ÷ 9 =
# 6,666667 mm (o exemplo da l.505; a DN-2 daria 6,829 mm).
interp('INT-DN', 'DN-1 l.274 (l.505); MP-1 l.274; ADW, (r) l.463 (eq. 6 a 9)',
       [v('N1', D1, 0, 10.0), v('N2', D1, 0, 10.0), v('N3', D1, 0, 10.0), v('N4', D1, 0, 10.0),
        v('S1', -D1, 0, 0.0)],
       [pt('p')], 'ADW', P, {'p': 60.0 / 9.0})

# INT-GE. GE-1 (l.272; opção na l.477), ângulo pelos azimutes: N (10 mm), L (0 mm) e S (10 mm) a 100 km; w iguais.
# N: a = (1 × w + 2 × w) ÷ (2 w) = 1,5; L: a = (1 + 1) ÷ 2 = 1,0; S: 1,5 → W = 2,5 w, 2 w e 2,5 w.
# Valor = (2,5 × 10 + 2 × 0 + 2,5 × 10) ÷ 7 = 50 ÷ 7 = 7,142857 mm (o IDW daria 20 ÷ 3 = 6,667 mm).
interp('INT-GE', 'GE-1 l.272 (l.477); DN-1 l.274; ADW, (r) l.463',
       [v('N', D1, 0, 10.0), v('L', 0, D1, 0.0), v('S', -D1, 0, 10.0)], [pt('p')], 'ADW', P, {'p': 50.0 / 7.0})

# INT-CD. CD-1 e ME-1 (l.275; opções nas l.512 e l.514), ADW: N a 100 km (D1 ao norte) e S a 200 km (D2 ao sul);
# θ(N, S) = 180° → a = 2 nas duas → W = 3 w, e o valor fica Σ w z ÷ Σ w, com w = e^(−m x ÷ decaimento):
#   precipitação (200 km, m = 1): w = e^−0,5 = 0,6065307 e e^−1 = 0,3678794; 10 e 0 mm → 6,065307 ÷ 0,974410 =
#     6,224593 mm (o IDW daria 8,0 mm);
#   radiação solar (800 km, m = 6): w = e^−0,75 = 0,4723666 e e^−1,5 = 0,2231302; 20 e 10 MJ m⁻² d⁻¹ →
#     (9,447331 + 2,231302) ÷ 0,6954967 = 16,791787;
#   velocidade do vento a 2 m (800 km, m = 1): w = e^−0,125 = 0,8824969 e e^−0,25 = 0,7788008; 4 e 2 m s⁻¹ →
#     (3,529988 + 1,557602) ÷ 1,661298 = 3,062419;
#   umidade relativa do ar (800 km, m = 4): w = e^−0,5 e e^−1 (como a precipitação); 80 e 60% →
#     (48,52245 + 22,07276) ÷ 0,974410 = 72,449187.
for _var, _zn, _zs, _esp in [(P, 10.0, 0.0, 6.224593), (RS, 20.0, 10.0, 16.791787), (VT, 4.0, 2.0, 3.062419),
                             (UR, 80.0, 60.0, 72.449187)]:
    interp(f'INT-CD-{_var}', f'CD-1 e ME-1 l.275 (l.512 e l.514); ADW de {_var}',
           [v('N', D1, 0, _zn), v('S', -D2, 0, _zs)], [pt('p')], 'ADW', _var, {'p': _esp})

# INT-CH. CH-1 (l.273; opção na l.485): o ponto (0, 0) fica fora do casco das estações (todas ao norte, no mesmo
# meridiano); entram as 5 mais próximas, sem exceção. Estações a 0,1° a 0,6° ao norte (distâncias na razão 1 a 6),
# com 10, 20, 30, 40, 50 e 1.000 mm; IDW: Σ(z ÷ k²) ÷ Σ(1 ÷ k²), k = 1 a 5 =
# (10 + 20/4 + 30/9 + 40/16 + 50/25) ÷ (1 + 1/4 + 1/9 + 1/16 + 1/25) = (137/6) ÷ (5.269/3.600) = 82.200 ÷ 5.269 =
# 15,600683 mm (a 6ª, com 1.000 mm, fica fora; a CH-2 daria 10,0 mm).
interp('INT-CH', 'CH-1 l.273 (l.485); 5 vizinhas, D39 l.111; IDW',
       [v(f'M{k}', 0.1 * k, 0, z) for k, z in zip(range(1, 7), [10.0, 20.0, 30.0, 40.0, 50.0, 1000.0])],
       [pt('p')], 'IDW', P, {'p': 82200.0 / 5269.0})

# INT-MN. MN-1 (l.273; opção na l.488): menos de 5 vizinhas com dado.
#   (a) ADW, duas a 100 km em lados opostos com 10 e 0 mm: a = 2 nas duas, w iguais → 5,0 mm (o exemplo da l.488);
#   (b) ADW, uma só, com 7,3 mm → 7,3 mm (a = 0); (c) IDW, a mesma → 7,3 mm; (d) nenhuma → falta (None).
interp('INT-MN-a', 'MN-1 l.273 (l.488); ADW', [v('N', D1, 0, 10.0), v('S', -D1, 0, 0.0)], [pt('p')], 'ADW', P,
       {'p': 5.0})
interp('INT-MN-b', 'MN-1 l.273 (l.488); ADW com uma vizinha', [v('U', 0.3, 0.2, 7.3)], [pt('p')], 'ADW', P,
       {'p': 7.3})
interp('INT-MN-c', 'MN-1 l.273 (l.488); IDW com uma vizinha', [v('U', 0.3, 0.2, 7.3)], [pt('p')], 'IDW', P,
       {'p': 7.3})
interp('INT-MN-d', 'MN-1 l.273 (l.488); sem vizinha: falta', [], [pt('p')], 'IDW', P, {'p': None})

# INT-EV. EV-1 (l.273; opção na l.491): seis estações no MESMO lugar (100 km ao norte; empate exato na distância, sem
# depender de arredondamento), códigos "0", "A", "B", "C", "D" e "E" (ordem OC-1); entram as 5 primeiras, e "E" fica
# fora: as 5 com 10 mm → IDW 10,0 mm (com "E", que tem 1.000 mm, no lugar de uma delas, seria 208,0 mm). A lista de
# entrada vem na ordem inversa, de "E" a "0", para a ordem da entrada não decidir.
interp('INT-EV', 'EV-1 l.273 (l.491); OC-1 EMENDA3 l.506; IDW',
       [v('E', D1, 0, 1000.0), v('D', D1, 0, 10.0), v('C', D1, 0, 10.0), v('B', D1, 0, 10.0), v('A', D1, 0, 10.0),
        v('0', D1, 0, 10.0)],
       [pt('p')], 'IDW', P, {'p': 10.0})

# INT-ZD. ZD-1 (l.273; opção na l.495): estação a distância zero (mesmas 6 casas) dá o valor dela; as outras não
# entram.
#   (a) IDW: Z0 no ponto com 7,0 mm e N, S, L, O com 10, 10, 10 e 0 mm → 7,0 mm (o exemplo da l.495);
#   (b) ADW: o mesmo → 7,0 mm;
#   (c) IDW: duas no ponto, com 6,0 e 8,0 mm, e N, S, L com 10 mm → a média delas, 7,0 mm;
#   (d) IDW com altitude, temperatura máxima do ar: Z0 no ponto a 1.100 m com 20,0 °C, ponto a 1.000 m, as outras a
#       1.000 m com 30,0 °C → 20,0 + (1.100 − 1.000) × 0,0060 = 20,6 °C.
_viz = [v('N', D1, 0, 10.0), v('S', -D1, 0, 10.0), v('L', 0, D1, 10.0), v('O', 0, -D1, 0.0)]
interp('INT-ZD-a', 'ZD-1 l.273 (l.495); IDW', [v('Z0', 0.0, 0.0, 7.0)] + _viz, [pt('p')], 'IDW', P, {'p': 7.0})
interp('INT-ZD-b', 'ZD-1 l.273 (l.495); ADW', [v('Z0', 0.0, 0.0, 7.0)] + _viz, [pt('p')], 'ADW', P, {'p': 7.0})
interp('INT-ZD-c', 'ZD-1 l.273 (l.495); duas no ponto: a média',
       [v('Z1', 0.0, 0.0, 6.0), v('Z2', 0.0, 0.0, 8.0)] + _viz[:3], [pt('p')], 'IDW', P, {'p': 7.0})
interp('INT-ZD-d', 'ZD-1 l.273 (l.495) com o ajuste pela altitude; IN-7 (i) l.233 (0,0060 °C/m)',
       [v('Z0', 0.0, 0.0, 20.0, alt=1100.0), v('N', D1, 0, 30.0, alt=1000.0), v('S', -D1, 0, 30.0, alt=1000.0),
        v('L', 0, D1, 30.0, alt=1000.0), v('O', 0, -D1, 30.0, alt=1000.0)],
       [pt('p', alt=1000.0)], 'IDW com altitude', TX, {'p': 20.6})

# INT-AL. IDW com altitude nas temperaturas (IN-2 l.230 e a escolha de 16/12 na nota da l.87; IN-7 (i) l.233:
# 0,0060 °C/m; PQ-1 l.276: a altitude do ponto é a do pixel; Xavier 2022, p.8: valor ajustado = valor da estação +
# (altitude da estação − altitude do ponto) × 0,006). Cinco vizinhas a 100 km (pesos iguais): N 20,0 °C a 1.500 m;
# S 22,0, L 21,0, O 24,0 e N2 22,0 °C a 1.000 m.
#   ponto p1 a 1.000 m: N → 20 + 500 × 0,006 = 23,0 → (23 + 22 + 21 + 24 + 22) ÷ 5 = 22,4 °C (sem ajuste: 21,8 °C);
#   ponto p2 a 500 m: N → 20 + 1.000 × 0,006 = 26; as outras + 3 → (26 + 25 + 24 + 27 + 25) ÷ 5 = 25,4 °C.
# O mesmo vale para a temperatura mínima do ar, que na referência também vai pelo IDW com altitude.
_alt = [v('N', D1, 0, 20.0, alt=1500.0), v('S', -D1, 0, 22.0, alt=1000.0), v('L', 0, D1, 21.0, alt=1000.0),
        v('O', 0, -D1, 24.0, alt=1000.0), v('N2', D1, 0, 22.0, alt=1000.0)]
for _var in (TX, TN):
    interp(f'INT-AL-{_var}', f'IDW com altitude ({_var}): IN-2 l.230, nota da l.87; IN-7 (i) l.233; PQ-1 l.276',
           copy.deepcopy(_alt), [pt('p1', alt=1000.0), pt('p2', alt=500.0)], 'IDW com altitude', _var,
           {'p1': 22.4, 'p2': 25.4})


# INT-DT. DT-1 (escolha de 17/12/2026, item (ad); Xavier et al. 2016, p.2648-2649): ADW com altitude na temperatura
# mínima do ar, decaimento 800 km e m = 4, com o ajuste pela altitude da IN-7 (i) (0,0060 °C/m; valor da estação +
# (altitude da estação − altitude do ponto) × 0,006). N a 100 km ao norte (D1) com 20,0 °C a 1.500 m e S a 200 km ao
# sul (D2) com 10,0 °C a 1.000 m; θ(N, S) = 180° → a = 2 nas duas → W = 3 w; w = e^(−m x ÷ decaimento) = e^−0,5 =
# 0,6065307 (N) e e^−1 = 0,3678794 (S); peso de N = 0,6065307 ÷ 0,9744101 = 0,6224593 e o de S = 0,3775407.
#   ponto p a 1.000 m: N → 20 + (1.500 − 1.000) × 0,006 = 23,0; S fica em 10,0 → 10 + 13 × 0,6224593 = 18,091971 °C
#     (sem o ajuste seria 16,224593 °C);
#   ponto q a 500 m: N → 20 + 1.000 × 0,006 = 26,0; S → 10 + 500 × 0,006 = 13,0 → 13 + 13 × 0,6224593 =
#     21,091971 °C.
# Os mesmos pesos saem do decaimento de 200 km com m = 1 (a razão m ÷ decaimento é a mesma); com os valores da
# radiação solar (800 km, m = 6) seria w = e^−0,75 e e^−1,5, e o resultado outro (peso de N = 0,6791787).
_alt_dt = [v('N', D1, 0, 20.0, alt=1500.0), v('S', -D2, 0, 10.0, alt=1000.0)]
interp('INT-DT-TN-a', 'DT-1 (ad); CD-1 e ME-1 l.275; IN-7 (i) l.233; ADW com altitude da mínima, ponto a 1.000 m',
       copy.deepcopy(_alt_dt), [pt('p', alt=1000.0)], 'ADW com altitude', TN, {'p': 18.0919713056})
interp('INT-DT-TN-b', 'DT-1 (ad); ajuste pela altitude nas duas estações, ponto a 500 m',
       copy.deepcopy(_alt_dt), [pt('q', alt=500.0)], 'ADW com altitude', TN, {'q': 21.0919713056})


# ================================================================================================ decidir
# 20 blocos de 2° × 2° (IH-1: bloco pela coordenada, ⌊latitude ÷ 2⌋ e ⌊longitude ÷ 2⌋, como o D37 l.200-202), duas
# estações por bloco; as duas ficam no mesmo bloco de 2° com borda em grau par ou ímpar, e no mesmo bloco de 1°.
LATS = [(-21.4, -21.2), (-23.4, -23.2), (-25.4, -25.2), (-27.4, -27.2)]
LONS = [(-41.3, -41.2), (-43.3, -43.2), (-45.3, -45.2), (-47.3, -47.2), (-49.3, -49.2)]
BLOCOS_SE = [(la, lo) for la in LATS for lo in LONS]                      # 20 blocos
BLOCOS_NO = [((-3.4, -3.2), (-60.3, -60.2)), ((-5.4, -5.2), (-62.3, -62.2))]
DIAS_DEC = [date(2001, 1, 1) + timedelta(days=i) for i in range(10)]


def erros_da(variavel, metodo, blocos, ampl_por_bloco, regiao_por_bloco=None):
    """Erro de cada estação em 10 dias, +e e −e alternados: o RMSE da estação é e, exato."""
    out = []
    for k, ((la1, la2), (lo1, lo2)) in enumerate(blocos):
        for j, (la, lo) in enumerate([(la1, lo1), (la2, lo2)]):
            e = ampl_por_bloco[k]
            reg = regiao_por_bloco[k] if regiao_por_bloco else SE
            for i, d in enumerate(DIAS_DEC):
                out.append({'variável': variavel, 'método': metodo, 'estação': f'{variavel[:4]}-{k:02d}{j}',
                            'latitude': la, 'longitude': lo, 'região': reg, 'data': d,
                            'erro': e if i % 2 == 0 else -e})
    return out


# DEC-1. IN-2 (l.230), IN-4 (l.231), HF-1 (l.242), IH-1 (l.257; opção na l.404). Diferença = RMSE do concorrente −
# RMSE da referência, por estação; lado bom = negativo. p = 2 × a menor fração de sorteios de um lado do zero, com +1
# no numerador e no denominador (D37 l.207-208), 2.000 sorteios.
#   temperatura máxima do ar, família da HF-1 com 2 concorrentes (A e B):
#     A: referência ±2,0 (RMSE 2,0) e A ±1,0 (RMSE 1,0) nas 40 estações → diferença −1,0 em todas → mediana −1,0;
#        todo sorteio dá −1,0 → IC [−1,0; −1,0]; nenhum sorteio ≥ 0 → p = 2 × (0 + 1) ÷ (2.000 + 1) = 2 ÷ 2.001 =
#        0,0009995; Holm com 2 na família, A com o menor p → p de Holm = 2 × 2 ÷ 2.001 = 4 ÷ 2.001 = 0,0019990 (com uma
#        família só para as 4 comparações, HF-2, seria 8 ÷ 2.001); veredito: troca.
#     B: 10 blocos com B ±2,5 (diferença +0,5) e 10 com B ±1,5 (−0,5) → a mediana de cada sorteio é −0,5, 0 ou +0,5,
#        conforme o número de blocos de cada lado (cerca de 41% dos sorteios de cada lado): o IC 95% contém o zero
#        e p de Holm > 0,05 → veredito: referência.
#   umidade relativa do ar, família de 1 (D): 18 blocos com a referência ±2,0 e D ±1,0 (−1,0) e 2 blocos no Norte com
#     D ±3,0 (+1,0): mediana −1,0 (36 de 40 estações); um sorteio só passa de −1,0 com 10 ou mais dos 20 blocos no
#     Norte (chance de cada bloco 0,1) → IC superior < 0 → veredito: troca. Pela IN-4 (l.231), só o Brasil decide; o
#     Norte, que piora, sai só como leitura.
#   radiação solar, família de 1 (E): referência ±1,0 e E ±2,0 → diferença +1,0 em todas → IC [1,0; 1,0]; p = 2 ÷ 2.001
#     = 0,0009995 = p de Holm; o IC está inteiro do lado ruim → veredito: referência (significância do lado errado não
#     troca).
_erros = (erros_da(TX, 'referência', BLOCOS_SE, [2.0] * 20)
          + erros_da(TX, 'A', BLOCOS_SE, [1.0] * 20)
          + erros_da(TX, 'B', BLOCOS_SE, [2.5] * 10 + [1.5] * 10)
          + erros_da(UR, 'referência', BLOCOS_SE[:18] + BLOCOS_NO, [2.0] * 20, [SE] * 18 + [NO] * 2)
          + erros_da(UR, 'D', BLOCOS_SE[:18] + BLOCOS_NO, [1.0] * 18 + [3.0] * 2, [SE] * 18 + [NO] * 2)
          + erros_da(RS, 'referência', BLOCOS_SE, [1.0] * 20)
          + erros_da(RS, 'E', BLOCOS_SE, [2.0] * 20))


def confere_decisao(saida):
    probs = []
    dec = {(r['variável'], r['concorrente']): r for r in registros(saida)}
    if set(dec) != {(TX, 'A'), (TX, 'B'), (UR, 'D'), (RS, 'E')}:
        probs.append(f'comparações devolvidas: {sorted(dec)}; esperado (TX, A), (TX, B), (UR, D), (RS, E)')

    def ver(k, campo, esperado, tol=TOL):
        r = dec.get(k)
        if r is not None and not perto(r[campo], esperado, tol):
            probs.append(f'{k[0]} × {k[1]}: {campo} = {r[campo]}; esperado {esperado}')

    def veredito(k, esperado):
        r = dec.get(k)
        if r is not None and r['veredito'] != esperado:
            probs.append(f'{k[0]} × {k[1]}: veredito {r["veredito"]!r}; esperado {esperado!r}')

    a, b, d, e = (TX, 'A'), (TX, 'B'), (UR, 'D'), (RS, 'E')
    for campo, x in [('diferença', -1.0), ('ic_inferior', -1.0), ('ic_superior', -1.0), ('p', 2.0 / 2001.0),
                     ('p_holm', 4.0 / 2001.0)]:
        ver(a, campo, x)
    veredito(a, 'troca')
    if dec.get(b) is not None:
        r = dec[b]
        if not (r['ic_inferior'] < 0.0 < r['ic_superior']):
            probs.append(f'{TX} × B: IC [{r["ic_inferior"]}, {r["ic_superior"]}] devia conter o zero')
        if not r['p_holm'] > 0.05:
            probs.append(f'{TX} × B: p de Holm {r["p_holm"]} devia passar de 0,05')
    veredito(b, 'referência')
    ver(d, 'diferença', -1.0)
    if dec.get(d) is not None and not dec[d]['ic_superior'] < 0.0:
        probs.append(f'{UR} × D: IC superior {dec[d]["ic_superior"]} devia ser < 0')
    veredito(d, 'troca')
    for campo, x in [('diferença', 1.0), ('ic_inferior', 1.0), ('ic_superior', 1.0), ('p', 2.0 / 2001.0),
                     ('p_holm', 2.0 / 2001.0)]:
        ver(e, campo, x)
    veredito(e, 'referência')
    return probs


caso('DEC-1', 'decidir', 'IN-2 l.230; IN-4 l.231; HF-1 l.242; IH-1 l.257 (l.404); D37 l.200-208', (_erros, REGRAS),
     confere_decisao)


# ================================================================================================ execução
def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        import limites_d39                         # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import limites_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    por_funcao = {}
    for c in CASOS:
        por_funcao[c['função']] = por_funcao.get(c['função'], 0) + 1
    print(f'Teste sintético dos limites do §3 do D39 (IF-1): {len(CASOS)} casos ('
          + ', '.join(f'{k}: {n}' for k, n in por_funcao.items()) + ')\n')
    for c in CASOS:
        args = copy.deepcopy(c['args'])
        rot = f'[{c["id"]}] {c["função"]}(): {c["pontos"]}'
        try:
            fn = getattr(limites_d39, c['função'])
            saida = fn(*args)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        {c["função"]} levantou NotImplementedError ({e}): função vazia '
                  '(IF-1, item (c))')
            continue
        except (Exception, SystemExit) as e:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        {c["função"]} levantou {type(e).__name__}: {e}')
            continue
        try:
            probs = c['confere'](saida)
        except (Exception, SystemExit) as e:
            probs = [f'saída fora do formato lido no cabeçalho: {type(e).__name__}: {e}']
        if args != c['args']:
            probs.append('a função alterou a entrada')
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
          + (f' (NotImplementedError em {nao_impl}: rodada contra as funções vazias, IF-1 item (c))' if nao_impl else ''))
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
