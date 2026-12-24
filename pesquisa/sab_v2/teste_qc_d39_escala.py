# [21/12/2026] Teste da versão escalável do QC do D39 (pesquisa/sab_v2/qc_d39.py), escrito ANTES da versão nova
# (regra 5 do CLAUDE.md: teste sintético antes). NÃO substitui o pesquisa/sab_v2/teste_qc_d39.py (52 casos, SHA-256
# f3519d13…917a), que segue sem mudança e é rodado aqui por inteiro.
#
# Autorização: "pode" do responsável de 21/12/2026 05:13:09 UTC, item 3, palavras dele: "escrever e rodar, sem commit,
# a versão do qc_d39.py que aguente cerca de 22 mil estações, com teste antes, e trazer a revisão do decisor-sab."
# O commit deste teste e da versão nova pede "pode" próprio. SEM Earth Engine, sem rede, sem dado real, sem fila.
#
# Regra 5: a versão nova não muda critério, margem, número nem ordem de nada; só o caminho das contas. Por isso o
# oráculo deste teste é a própria versão de referência, a do commit 213de8e (SHA-256 51cac0a5…de8c9, a que passou nos
# 52 casos em 20/12/2026), lida com `git show 213de8e:pesquisa/sab_v2/qc_d39.py` para um diretório temporário fora do
# repositório (apagado no fim).
#
# Partes:
#   (a) os 52 casos do teste_qc_d39.py contra a versão do disco (a main() dele, sem mudança): têm de passar todos;
#   (b) dados sintéticos aleatórios, semente só de teste fixa: a saída da versão do disco tem de ser IGUAL à da
#       referência: a mesma lista de marcas, na mesma ordem, campo a campo (igualdade exata; a saída não tem número
#       de ponto flutuante, só textos e datas, então nenhuma tolerância é declarada); a entrada não pode mudar. Três
#       conjuntos: B1 (300 estações, 2 anos, todas as variáveis em 60), B2 (2.000 estações, 1 ano de precipitação e
#       100 com as variáveis do ar) e B3 (40 estações, 14 anos, com degraus para a homogeneidade, zeros falsos e
#       janelas do rank cheias). Os dados plantam casos para todos os testes do QC; o teste mostra quantas marcas de
#       cada teste e ação saíram, para se ver que cada caminho foi exercido;
#       [23/12/2026, item (2) da fila de código do D39] No B3 a homogeneidade alterna, e a LA-3 (nota datada de 23/12/2026
#       no fim do PROTOCOLO_D39, nº 356) mudou de propósito o que sai ali. Por isso, só no B3, o oráculo é a MESMA
#       referência do 213de8e com um único trecho trocado: o laço das 10 voltas do item 9 dá lugar ao laco_la3_oraculo
#       deste arquivo, escrito aqui a partir do texto da nota, sem importar nada do qc_d39.py. A troca é feita no texto
#       da referência, conferida pelo SHA-256, e para se o trecho não aparecer uma única vez. Tudo o mais continua igual
#       à referência, sem tolerância. O B3 também exige que a alternância tenha aparecido (senão a LA-3 não seria
#       exercida) e que só haja aviso "homogeneidade não concluída" onde o laço não estabilizou. O B1 e o B2 seguem
#       contra a referência pura; a regra e o qc_d39.py não mudam;
#       [24/12/2026] As notas datadas de 24/12/2026 mudaram outros trechos de propósito (lista TROCAS). Em todos os
#       conjuntos, o oráculo é a referência do 213de8e com esses trechos trocados do mesmo jeito: texto escrito aqui, a
#       partir da nota, e cada trecho antigo tem de aparecer uma única vez;
#   (c) escala: 22.000 estações sintéticas espalhadas no retângulo do Brasil (densidade de cerca de 1 estação por
#       817 km², área esférica do retângulo; menos densa que a média real, de cerca de 1 por 390 km² nos
#       8,5 milhões de km² do Brasil), 31 dias de precipitação com 1% de picos de 200 mm (cerca de 6.800 valores para a
#       volta do 4c-1), rodando qc() inteiro num processo à parte, com limite de
#       memória (RLIMIT_AS) de 8 GiB e de tempo de 900 s. Com só 31 dias, quase todo o custo é o das vizinhas (índice,
#       candidatas, escolha e voltas). Limite declarado para passar: terminar sem erro em até 600 s, com pico de memória
#       (ru_maxrss) de até 4 GiB. Também confere, em 300 estações sorteadas, que as candidatas do índice são as mesmas,
#       na mesma ordem e com a mesma distância, que as da conta de todos os pares (força bruta, como a referência).
#       A referência é rodada no mesmo caso, para registro (espera-se que estoure a memória ou o tempo).
#
# Rodar (só com "pode"): cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_qc_d39_escala.py
# Sai com 0 só se (a), (b) e (c) passarem; com 1 se algo falhar. Opções: --sem-escala (pula a parte (c)),
# --so-escala (só a parte (c)).
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import math
import os
import random
import resource
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)

REF_COMMIT = '213de8e'
REF_CAMINHO = 'pesquisa/sab_v2/qc_d39.py'
REF_SHA256 = '51cac0a53904ecbbbe5ab3506cf5fe538de0aa6b6c5bd5933c00120570cde8c9'

# Semente SÓ DE TESTE (9 dígitos, como a do teste_qc_d39.py, e diferente dela e de todas as sementes do projeto
# listadas lá). Só sorteia os dados sintéticos; não entra em nenhuma regra.
SEMENTE_DADOS = 581903274

P = 'precipitação'
TX = 'temperatura máxima do ar'
TN = 'temperatura mínima do ar'
UR = 'umidade relativa do ar'
VT = 'velocidade do vento a 2 m'
RS = 'radiação solar'
REDES = ['ANA convencional', 'INMET convencional', 'INMET automática', 'CEMADEN']

LIMITE_TEMPO_S = 600.0                  # (c): a versão do disco tem de terminar em até 600 s
LIMITE_RSS_KIB = 4 * 1024 * 1024        # (c): pico de memória até 4 GiB
TETO_AS_BYTES = 8 * 1024 ** 3           # (c): teto de memória do processo à parte (RLIMIT_AS)
TETO_TEMPO_S = 900                      # (c): o processo à parte é parado aqui
N_ESCALA = 22000
DIAS_ESCALA = 31


# ================================================================================================ referência
def carrega_referencia(tmp):
    bruto = subprocess.run(['git', '-C', REPO, 'show', f'{REF_COMMIT}:{REF_CAMINHO}'], capture_output=True,
                           check=True).stdout
    sha = hashlib.sha256(bruto).hexdigest()
    if sha != REF_SHA256:
        raise RuntimeError(f'referência com SHA-256 {sha}, esperado {REF_SHA256}')
    caminho = os.path.join(tmp, 'qc_d39_referencia.py')
    with open(caminho, 'wb') as f:
        f.write(bruto)
    spec = importlib.util.spec_from_file_location('qc_d39_referencia', caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, caminho


# [23/12/2026] O trecho da referência que a LA-3 mudou, por extenso, e o que entra no lugar dele (só no oráculo do B3).
LACO_ANTIGO = '''        excl, res = set(), {}
        for _rodada in range(10):
            res = {k: confirmadas(k, excl - {(k[0], k[1])}) for k in ks}
            novo = {(k[0], k[1]) for k, q in res.items() if q}
            if novo == excl:
                break
            excl = novo
        for k, q in sorted(res.items()):
            if q:
                ini = _dias_do_mes(max(q))[0]
                for d in sorted(val[k]):
                    if d < ini:
                        tira(k, d, REPROVADO, 'homogeneidade', 'homogeneidade')
'''
LACO_LA3 = '''        saem, avisadas = LACO_LA3_ORACULO(var, ks, lambda k, fora: confirmadas(k, set(fora) - {(k[0], k[1])}))
        for k in sorted(saem):
            ini = _dias_do_mes(saem[k])[0]
            for d in sorted(val[k]):
                if d < ini:
                    tira(k, d, REPROVADO, 'homogeneidade', 'homogeneidade')
        for k in sorted(avisadas):
            dias_que_ficaram = sorted(val.get(k) or {})
            if dias_que_ficaram:
                marcas.append({'estação': k[1], 'variável': k[2], 'data_inicial': dias_que_ficaram[0],
                               'data_final': dias_que_ficaram[-1], 'teste': 'homogeneidade', 'ação': 'aviso',
                               'código': 'homogeneidade não concluída', 'marcado_por': ''})
'''


# [24/12/2026] Os trechos da referência que as notas datadas de 24/12/2026 mudaram, e o que entra no lugar deles no oráculo
# de todas as partes. Escritos à parte do qc_d39.py; cada trecho antigo tem de aparecer uma única vez.
PETTITT_ANTIGO = """    ne = _n_efetivo(y, hr['r1_mínimo'], hr['r1_máximo'], hr['n_efetivo_mínimo'])
    ke = K * (ne / n) ** hr['expoente_do_pettitt']
"""
PETTITT_NOVO = """    ne = _n_efetivo(TIRA_DEGRAUS_ORACULO(list(y)), hr['r1_mínimo'], hr['r1_máximo'], hr['n_efetivo_mínimo'])
    ke = K * (ne / n) ** 2
"""


def tira_degraus_oraculo(y):
    """A série sem os degraus candidatos do Pettitt, pela nota datada de 24/12/2026: até duas divisões, 72 meses de cada
    lado, e sai a média de cada pedaço."""
    def corta(z):
        z = np.asarray(z)
        u = [np.sign(z[:k, None] - z[None, k:]).sum() for k in range(1, len(z))]
        k = int(np.argmax(np.abs(u))) + 1
        return [z[:k], z[k:]] if k >= 72 and len(z) - k >= 72 else [z]
    pedacos = corta(y)
    if len(pedacos) > 1:
        pedacos = [q for z in pedacos for q in (corta(z) if len(z) >= 144 else [z])]
    return np.concatenate([z - np.mean(z) for z in pedacos])


MENSAL_ANTIGO = """                if md <= 0:
                    continue
                for d in _dias_do_mes(t):
                    testado.add((k, d))
                dev = abs(math.log(v / md))
                if dev > lim_ln:
"""
MENSAL_NOVO = """                if md <= 0:
                    continue
                julga, reprova = MENSAL_ORACULO(v, md)
                if not julga:
                    continue
                for d in _dias_do_mes(t):
                    testado.add((k, d))
                dev = abs(math.log(v / md))
                if reprova:
"""
SERIE_ANTIGA = """                    if v <= 0 or ref <= 0:                                # ZR-1
"""
SERIE_NOVA = """                    if v <= 0 or ref <= 0 or (var == PRECIPITACAO and round(ref, 6) < 30):
"""


def mensal_oraculo(v, md):
    """O teste mensal da precipitação pela nota datada de 24/12/2026 (B1): (é julgado?, é reprovado?)."""
    fora_do_ln = v > 2 * md or v < md / 2
    if round(md, 6) >= 30:
        return True, fora_do_ln
    alto = round(v - md, 6) >= 100
    return alto, alto and fora_do_ln


RESTO_ANTES_ANTIGO = "    # ---- precipitação diária, 4c-1 (DZ-1, DB-1, RK-1, VS-1, GL-1, NV-1)\n"
RESTO_ANTES_NOVO = RESTO_ANTES_ANTIGO + '''    INTEIROS = {k: {(d.year, d.month): sum((x.year, x.month) == (d.year, d.month) for x in val[k]) for d in val[k] if d.day == 1}
                for k in sorted(val) if k[2] == PRECIPITACAO}
'''
RESTO_ANTIGO = '    # ---- zeros falsos, MZ-1 (o mês vira "sem dado")\n'
RESTO_NOVO = '''    totais_k1 = mensais()
    for k in INTEIROS:
        for (ano, mes), havia in sorted(INTEIROS[k].items()):
            t = 12 * ano + mes - 1
            todos = _dias_do_mes(t)
            ficou = {d: val[k][d] for d in todos if d in val[k]}
            if havia == len(todos) > len(ficou) > 0:
                viz = viz_mes((k[0], k[1]), t, totais_k1)
                RESTO_ORACULO(ficou, [val[chave(o, PRECIPITACAO)] for o in viz], rv['mínimo'], lambda d: testado.add((k, d)),
                              lambda d: tira(k, d, REPROVADO, 'vizinhas', 'vizinhas'))

''' + RESTO_ANTIGO


def resto_oraculo(ficou, vizinhas, minimo, julga_dia, reprova_dia):
    """A K1 pela nota datada de 24/12/2026, com a regra mensal do mensal_oraculo, nos dias que o teste diário deixou."""
    somas = sorted(sum(z[d] for d in ficou) for z in vizinhas)
    n, soma = len(somas), sum(ficou.values())
    if n < minimo:
        return
    meio = (somas[n // 2] + somas[(n - 1) // 2]) / 2
    if soma == 0 or meio == 0:
        return
    julga, reprova = mensal_oraculo(soma, meio)
    for d in sorted(ficou) if julga else ():
        julga_dia(d)
        USOS_DA_K1[reprova] += 1
        if reprova:
            reprova_dia(d)


USOS_DA_K1 = {False: 0, True: 0}
TROCAS = [('o começo do teste diário', RESTO_ANTES_ANTIGO, RESTO_ANTES_NOVO), ('os dias que sobram do mês', RESTO_ANTIGO, RESTO_NOVO),
          ('o n efetivo do Pettitt', PETTITT_ANTIGO, PETTITT_NOVO), ('o teste mensal da precipitação', MENSAL_ANTIGO, MENSAL_NOVO),
          ('a série da homogeneidade', SERIE_ANTIGA, SERIE_NOVA)]


def laco_la3_oraculo(series, confirma, fim):
    """A LA-3 pelo texto da nota datada de 23/12/2026 (PROTOCOLO_D39), escrita de novo para servir de oráculo.
    `confirma(série, fora)`: os meses das quebras confirmadas com as estações `fora` excluídas das vizinhas.
    Devolve ({série: mês da última quebra} das reprovadas, {séries com aviso}); `fim` recebe como o laço acabou."""
    voltas = []                                   # uma por volta: (estações com quebra, {série com quebra: última quebra})
    while len(voltas) < 10:
        fora = voltas[-1][0] if voltas else frozenset()
        ultima = {}
        for s in series:
            meses = confirma(s, fora)
            if meses:
                ultima[s] = sorted(meses)[-1]
        lista = frozenset(s[:2] for s in ultima)
        if lista == fora:                         # duas listas seguidas iguais: como sempre foi
            fim.append('estável')
            return ultima, set()
        iguais = [n for n, (outra, _u) in enumerate(voltas) if outra == lista]
        voltas.append((lista, ultima))
        if iguais:                                # repete uma lista que não é a da volta anterior: o laço para
            fim.append('lista repetida')
            ciclo = [u for _l, u in voltas[iguais[-1] + 1:]]           # depois da primeira vez, até a que repete
            alguma = {s for u in ciclo for s in u}
            sempre = {s for s in alguma if all(s in u and u[s] == ciclo[0].get(s) for u in ciclo)}
            return {s: ciclo[0][s] for s in sempre}, alguma - sempre
    fim.append('10 voltas')                       # [24/12/2026] C1: as voltas 7, 8, 9 e 10, estação por estação
    quatro = [voltas[n][1] for n in (6, 7, 8, 9)]
    saem = {s: u for s, u in quatro[0].items() if all(q.get(s) == u for q in quatro[1:])}
    return saem, {s for q in quatro for s in q} - set(saem)


def carrega_oraculo(tmp, ref_caminho, com_laco):
    """A referência do 213de8e com as TROCAS e, se `com_laco`, com o laço da homogeneidade trocado (B3). Devolve (módulo,
    {variável: como o laço acabou} ou None)."""
    with open(ref_caminho, encoding='utf-8') as f:
        texto = f.read()
    for nome, antigo, troca in TROCAS + ([('o laço da homogeneidade', LACO_ANTIGO, LACO_LA3)] if com_laco else []):
        if texto.count(antigo) != 1:
            raise RuntimeError(f'o trecho antigo ({nome}) não aparece uma única vez na referência')
        texto = texto.replace(antigo, troca)
    caminho = os.path.join(tmp, f'qc_d39_oraculo_{int(com_laco)}.py')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(texto)
    spec = importlib.util.spec_from_file_location(f'qc_d39_oraculo_{int(com_laco)}', caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.TIRA_DEGRAUS_ORACULO, mod.MENSAL_ORACULO, mod.RESTO_ORACULO = tira_degraus_oraculo, mensal_oraculo, resto_oraculo
    if not com_laco:
        return mod, None
    fins = {}

    def laco(var, series, confirma):
        fim = []
        saida = laco_la3_oraculo(series, confirma, fim)
        fins[var] = fim[0]
        return saida
    mod.LACO_LA3_ORACULO = laco
    return mod, fins


def carrega_disco():
    caminho = os.path.join(AQUI, 'qc_d39.py')
    spec = importlib.util.spec_from_file_location('qc_d39_disco', caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, caminho


def sha256_arquivo(c):
    with open(c, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


# ================================================================================================ dados sintéticos
def _ra(lat, d):
    """Radiação no topo da atmosfera (FAO-56 eq. 21), só para MONTAR dados plausíveis."""
    j = d.timetuple().tm_yday
    phi = math.radians(lat)
    dr = 1 + 0.033 * math.cos(2 * math.pi * j / 365)
    dec = 0.409 * math.sin(2 * math.pi * j / 365 - 1.39)
    ws = math.acos(max(-1.0, min(1.0, -math.tan(phi) * math.tan(dec))))
    return 24 * 60 / math.pi * 0.082 * dr * (ws * math.sin(phi) * math.sin(dec)
                                              + math.cos(phi) * math.cos(dec) * math.sin(ws))


def gera(n_est, ano0, anos, n_ar, semente, lat0=-22.0, lon0=-47.0, km2_por_estacao=900.0, degraus=False,
         zeros=False, picos=None, dez_vezes=0):
    """Monta (diario, cadastro) com anomalias plantadas. Nada aqui é regra do QC: só dados para comparar versões."""
    rng = random.Random(semente)
    lado_km = math.sqrt(n_est * km2_por_estacao)
    dlat = lado_km / 111.19
    dlon = lado_km / (111.19 * math.cos(math.radians(lat0)))
    ini = date(ano0, 1, 1)
    dias = [ini + timedelta(days=i) for i in range((date(ano0 + anos, 1, 1) - ini).days)]
    cad = []
    for i in range(n_est):
        rede = rng.choices(REDES, weights=[0.5, 0.15, 0.15, 0.2])[0]
        cad.append({'estação': f'E{i:05d}', 'rede': rede, 'latitude': round(lat0 + rng.uniform(-dlat, dlat) / 2, 4),
                    'longitude': round(lon0 + rng.uniform(-dlon, dlon) / 2, 4),
                    'altitude': round(rng.uniform(0, 1500), 1), 'UF': 'XX', 'região': 'Sudeste',
                    'trocas_de_metadado': [], 'guardada': rng.random() < 0.06})
    # casos de geometria: estações a menos de 1 km (não entram como vizinhas), pares espelhados (empate de distância)
    for i in range(1, min(6, n_est)):
        cad[i]['latitude'] = round(cad[0]['latitude'] + 0.003 * i, 4)
        cad[i]['longitude'] = cad[0]['longitude']
    if n_est > 12:
        for a, b in ((8, 9), (10, 11)):
            cad[a]['latitude'] = cad[b]['latitude'] = cad[7]['latitude']
            cad[a]['longitude'] = round(cad[7]['longitude'] + 0.21, 4)
            cad[b]['longitude'] = round(cad[7]['longitude'] - 0.21, 4)
            cad[b]['rede'] = cad[a]['rede']
    ar = [i for i in range(n_est) if cad[i]['rede'].startswith('INMET')][:n_ar]
    # campo regional por célula de 1° e dia
    celulas = {}

    def cel(i):
        return (int(math.floor(cad[i]['latitude'])), int(math.floor(cad[i]['longitude'])))
    for i in range(n_est):
        celulas.setdefault(cel(i), None)
    base = {}
    anom_t = {}
    fator_cel = {c: rng.uniform(0.85, 1.15) for c in sorted(celulas)}
    for d in dias:                                # um tempo comum à região, com um fator fixo por célula
        chuvoso = d.month in (12, 1, 2, 3)
        b = rng.gammavariate(0.9, 16.0 if chuvoso else 7.0) if rng.random() < (0.65 if chuvoso else 0.35) else 0.0
        a = rng.gauss(0, 1.5)
        for c in sorted(celulas):
            base[(c, d)] = b * fator_cel[c]
            anom_t[(c, d)] = a
    diario = []

    def reg(i, d, var, v, status=None, horas=None):
        diario.append({'estação': cad[i]['estação'], 'rede': cad[i]['rede'], 'data': d, 'variável': var,
                       'valor': float(v), 'status_ana': status, 'horas_com_dado': horas})

    fator = {}
    if degraus:                                   # degraus de homogeneidade (só fora da rede guardada)
        for i in range(0, n_est, 5):
            if not cad[i]['guardada']:
                fator[i] = ano0 + anos // 2
        cad[0]['trocas_de_metadado'] = [(date(ano0 + anos // 2, 1, 1), 'troca de sensor (sintético)')]
    for i in range(n_est):
        c = cel(i)
        rede = cad[i]['rede']
        falhas = set()
        for _ in range(rng.randint(0, 3) if rede != 'INMET convencional' else 0):   # buracos de alguns dias
            d0 = rng.randrange(len(dias))
            for j in range(rng.randint(1, 4)):
                falhas.add(d0 + j)
        for j, d in enumerate(dias):
            if j in falhas:
                continue
            b = base[(c, d)]
            v = 0.0 if (b == 0.0 or rng.random() < 0.03) else round(b * math.exp(rng.gauss(0, 0.2)), 1)
            if i in fator and d.year >= fator[i]:
                v = round(v * 1.8, 1)
            st = None
            if rede == 'ANA convencional':
                st = rng.choices([1, 2, None], weights=[0.996, 0.003, 0.001])[0]
            h = None
            if rede in ('INMET automática', 'CEMADEN'):
                h = 24 if rng.random() > 0.002 else 20
            reg(i, d, P, v, st, h)
        if i in ar:
            for j, d in enumerate(dias):
                if j in falhas:
                    continue
                sazonal = 4.0 * math.cos(2 * math.pi * (d.timetuple().tm_yday - 15) / 365.25)
                tx = 27.0 + sazonal + anom_t[(c, d)] + rng.gauss(0, 0.6)
                if degraus and i in fator and d.year >= fator[i]:
                    tx += 2.5
                tn = tx - 9.0 - abs(rng.gauss(0, 1.5))
                reg(i, d, TX, round(tx, 1), None, None)
                reg(i, d, TN, round(tn, 1), None, None)
                reg(i, d, UR, round(min(100.0, max(10.0, 72 + rng.gauss(0, 9) - anom_t[(c, d)] * 3)), 1))
                reg(i, d, VT, round(max(0.0, 2.0 + rng.gauss(0, 0.7)), 1) if rng.random() > 0.03 else 0.0)
                reg(i, d, RS, round(_ra(cad[i]['latitude'], d) * rng.uniform(0.35, 0.68), 2))
    # anomalias plantadas
    por = {}
    for k, lin in enumerate(diario):
        por.setdefault((lin['estação'], lin['variável']), []).append(k)
    codigo = [e['estação'] for e in cad]

    def linhas_de(i, var):
        return por.get((codigo[i], var), [])

    def sorteia(var, n):
        cands = [i for i in range(n_est) if linhas_de(i, var)]
        return [rng.choice(cands) for _ in range(n)] if cands else []
    for i in sorteia(P, max(4, n_est // 20) if picos is None else picos):   # picos (4c-1), alguns moderados (rank)
        ls = linhas_de(i, P)
        k = rng.choice(ls)
        diario[k]['valor'] = float(rng.choice([rng.uniform(150, 450), rng.uniform(62, 120)]))
    for i in sorteia(P, 3):
        diario[rng.choice(linhas_de(i, P))]['valor'] = -1.0          # faixa: reprovado
    for i in sorteia(P, 2):
        diario[rng.choice(linhas_de(i, P))]['valor'] = 2000.0        # faixa: reprovado
    for i in sorteia(P, 3):
        diario[rng.choice(linhas_de(i, P))]['valor'] = 333.3         # faixa: verificação
    for i in sorteia(P, 2):                                          # linha reta
        ls = linhas_de(i, P)
        a = rng.randrange(max(1, len(ls) - 30))
        for k in ls[a:a + 22]:
            diario[k]['valor'] = 3.3
    apagar = set()
    for i in sorteia(P, 4):                                          # acumulado depois de dias ausentes
        ls = linhas_de(i, P)
        a = rng.randrange(5, max(6, len(ls) - 5))
        apagar |= set(ls[a - 3:a])
        diario[ls[a]]['valor'] = 140.0
    conv = [i for i in range(n_est) if cad[i]['rede'] == 'INMET convencional' and linhas_de(i, P)]
    for n_u, i in enumerate([rng.choice(conv) for _ in range(2)] if conv else []):   # unidades trocadas (÷ 10, × 10)
        ls = linhas_de(i, P)
        d0 = diario[ls[0]]['data']
        fim = date(d0.year + 1, d0.month, 1) + timedelta(days=40)
        for k in ls:
            if diario[k]['data'] < fim:
                diario[k]['valor'] = round(diario[k]['valor'] * (0.1 if n_u == 0 else 10.0), 1)
    for i in sorteia(P, 3):                                          # mês com total × 3 (AM-1)
        ls = linhas_de(i, P)
        alvo = diario[rng.choice(ls)]['data']
        for k in ls:
            dd = diario[k]['data']
            if dd.year == alvo.year and dd.month == alvo.month:
                diario[k]['valor'] = round(diario[k]['valor'] * 3.0, 1)
    if zeros:                                                        # zeros falsos: janeiro todo a 0 mm
        for i in sorteia(P, 3):
            for k in linhas_de(i, P):
                dd = diario[k]['data']
                if dd.year == ano0 + anos - 2 and dd.month == 1:
                    diario[k]['valor'] = 0.0
    for i in sorteia(TX, max(2, len(ar) // 6)):                      # AA-1: temperatura muito fora das vizinhas
        diario[rng.choice(linhas_de(i, TX))]['valor'] += 9.0
    for i in sorteia(TN, max(2, len(ar) // 8)):
        diario[rng.choice(linhas_de(i, TN))]['valor'] -= 8.0
    for i in sorteia(UR, max(2, len(ar) // 8)):
        diario[rng.choice(linhas_de(i, UR))]['valor'] = 18.0
    for i in sorteia(VT, max(2, len(ar) // 8)):
        diario[rng.choice(linhas_de(i, VT))]['valor'] = 9.5
    for i in sorteia(RS, max(2, len(ar) // 8)):
        diario[rng.choice(linhas_de(i, RS))]['valor'] *= 0.2
    for i in sorteia(TX, 2):                                         # consistência: mínima acima da máxima
        k = rng.choice(linhas_de(i, TX))
        d = diario[k]['data']
        for kn in linhas_de(i, TN):
            if diario[kn]['data'] == d:
                diario[kn]['valor'] = diario[k]['valor'] + 2.0
    for i in sorteia(TX, 1):                                         # consistência: as duas a 0 °C
        k = rng.choice(linhas_de(i, TX))
        d = diario[k]['data']
        diario[k]['valor'] = 0.0
        for kn in linhas_de(i, TN):
            if diario[kn]['data'] == d:
                diario[kn]['valor'] = 0.0
    for i in sorteia(TX, 1):                                         # consistência: 10 dias iguais num mês
        ks = linhas_de(i, TX)[40:52]
        for k in ks:
            d = diario[k]['data']
            for kn in linhas_de(i, TN):
                if diario[kn]['data'] == d:
                    diario[kn]['valor'] = diario[k]['valor']
    for i in sorteia(TX, 1):                                         # amplitude defasada
        k = rng.choice(linhas_de(i, TX)[5:-5])
        diario[k]['valor'] = 44.0
        d = diario[k]['data']
        for kn in linhas_de(i, TN):
            if abs((diario[kn]['data'] - d).days) <= 1:
                diario[kn]['valor'] = 2.0
    for i in sorteia(TX, 2):
        diario[rng.choice(linhas_de(i, TX))]['valor'] = 47.0         # faixa: verificação
    for i in sorteia(UR, 2):
        diario[rng.choice(linhas_de(i, UR))]['valor'] = 120.0        # faixa: reprovado
    for i in sorteia(VT, 1):                                         # vento: 25 zeros seguidos (linha reta)
        ls = linhas_de(i, VT)
        for k in ls[100:125]:
            diario[k]['valor'] = 0.0
    for i in sorteia(RS, 2):
        k = rng.choice(linhas_de(i, RS))
        diario[k]['valor'] = round(_ra(cad[i]['latitude'], diario[k]['data']) * 1.2, 2)   # acima de Ra
    outro = random.Random(semente + 100)                             # [24/12/2026] K1: mês chuvoso todo × 10, por um sorteio à parte
    for i in outro.sample([i for i in range(n_est) if linhas_de(i, P)], dez_vezes):
        mes_x = (ano0 + outro.randrange(anos), outro.choice((1, 2, 12)))
        for k in linhas_de(i, P):
            if (diario[k]['data'].year, diario[k]['data'].month) == mes_x:
                diario[k]['valor'] = round(diario[k]['valor'] * 10.0, 1)
    diario = [lin for k, lin in enumerate(diario) if k not in apagar]
    rng.shuffle(diario)                           # a ordem da entrada não pode importar
    return diario, cad


# ================================================================================================ partes
def parte_a():
    import teste_qc_d39 as T                       # noqa: E402  (o teste antigo, sem mudança)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = T.main()                              # importa qc_d39 do disco (a versão em teste)
    saida = buf.getvalue().splitlines()
    for lin in saida:
        if lin.startswith('FALHOU') or lin.startswith('        ') or lin.startswith('Casos') \
                or lin.startswith('RESULTADO'):
            print('   ', lin)
    return rc == 0


def resumo(marcas):
    c = {}
    for m in marcas:
        ch = (m['teste'], m['ação'])
        c[ch] = c.get(ch, 0) + 1
    return '; '.join(f'{t}/{a}: {n}' for (t, a), n in sorted(c.items()))


def parte_b(novo, regras, tmp, ref_caminho):
    ok = True
    conjuntos = [
        ('B1', dict(n_est=300, ano0=2001, anos=2, n_ar=60, semente=SEMENTE_DADOS, dez_vezes=15)),
        ('B2', dict(n_est=2000, ano0=2010, anos=1, n_ar=100, semente=SEMENTE_DADOS + 1, picos=12)),
        ('B3', dict(n_est=40, ano0=1990, anos=14, n_ar=40, semente=SEMENTE_DADOS + 2, km2_por_estacao=700.0,
                    degraus=True, zeros=True)),
    ]
    for nome, kw in conjuntos:
        diario, cad = gera(**kw)
        oraculo, fins = carrega_oraculo(tmp, ref_caminho, nome == 'B3')
        d0, c0, r0 = copy.deepcopy(diario), copy.deepcopy(cad), copy.deepcopy(regras)
        t = time.time()
        s_novo = novo.qc(diario, cad, regras)
        t_novo = time.time() - t
        t = time.time()
        s_ref = oraculo.qc(copy.deepcopy(diario), copy.deepcopy(cad), copy.deepcopy(regras))
        t_ref = time.time() - t
        probs = []
        if diario != d0 or cad != c0 or regras != r0:
            probs.append('a versão do disco alterou a entrada')
        if s_novo != s_ref:
            a, b = len(s_ref), len(s_novo)
            i = next((j for j in range(min(a, b)) if s_ref[j] != s_novo[j]), min(a, b))
            probs.append(f'saídas diferentes: referência {a} marcas, disco {b}; primeira diferença na posição {i}: '
                         f'ref={s_ref[i] if i < a else None} disco={s_novo[i] if i < b else None}')
            if sorted(map(lambda m: tuple(sorted((k, str(v)) for k, v in m.items())), s_ref)) == \
                    sorted(map(lambda m: tuple(sorted((k, str(v)) for k, v in m.items())), s_novo)):
                probs.append('(as mesmas marcas, em outra ordem)')
        if nome == 'B1' and not all(USOS_DA_K1.values()):
            probs.append(f'a K1 não foi exercida: {USOS_DA_K1}')
        if fins is not None:                      # LA-3: a alternância tem de aparecer, e aviso só onde ela apareceu
            nao = {v for v, f in fins.items() if f != 'estável'}
            com_aviso = {m['variável'] for m in s_novo if m['código'] == 'homogeneidade não concluída'}
            if not nao or not com_aviso:
                probs.append(f'a LA-3 não foi exercida: laço {fins}, avisos em {sorted(com_aviso)}')
            if com_aviso - nao:
                probs.append(f'aviso em variável com laço estável: {sorted(com_aviso - nao)}')
        nlin = len(diario)
        print(f'{"PASSOU" if not probs else "FALHOU"}  [{nome}] {kw["n_est"]} estações, {kw["anos"]} ano(s), '
              f'{nlin} linhas; {len(s_ref)} marcas; referência {t_ref:.1f} s, disco {t_novo:.1f} s')
        print(f'        marcas por teste/ação: {resumo(s_ref)}')
        print(f'        dias julgados pela K1, até aqui: {USOS_DA_K1[True]} reprovados e {USOS_DA_K1[False]} que ficam')
        if fins is not None:
            av = sorted((m['variável'], m['estação']) for m in s_novo if m['código'] == 'homogeneidade não concluída')
            print(f'        laço da homogeneidade (oráculo da LA-3): {"; ".join(f"{v}: {f}" for v, f in fins.items())}')
            print(f'        avisos "homogeneidade não concluída": {len(av)} ({", ".join(f"{e} ({v})" for v, e in av)})')
        for p in probs:
            print(f'        {p}')
        ok = ok and not probs
    return ok


FILHO = r'''
import importlib.util, json, math, random, resource, sys, time
from datetime import date, timedelta
caminho, teto, n, ndias, semente = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
resource.setrlimit(resource.RLIMIT_AS, (teto, teto))
sys.path.insert(0, sys.argv[6])
import teste_qc_d39 as T
spec = importlib.util.spec_from_file_location('qc_mod', caminho)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
rng = random.Random(semente)
redes = ['ANA convencional', 'INMET convencional', 'INMET automática', 'CEMADEN']
cad, diario = [], []
d0 = date(2020, 1, 1)
for i in range(n):
    cad.append({'estação': f'S{i:05d}', 'rede': rng.choices(redes, weights=[0.5, 0.15, 0.15, 0.2])[0],
                'latitude': round(rng.uniform(-33.75, 5.27), 4), 'longitude': round(rng.uniform(-73.99, -34.79), 4),
                'altitude': 500.0, 'UF': 'XX', 'região': 'X', 'trocas_de_metadado': [],
                'guardada': rng.random() < 0.06})
    for j in range(ndias):
        u = rng.random()                         # 1% de picos de 200 mm: exercitam a volta do 4c-1 em escala
        v = 200.0 if u < 0.01 else (0.0 if u < 0.5 else round(rng.gammavariate(0.9, 10.0), 1))
        diario.append({'estação': cad[-1]['estação'], 'rede': cad[-1]['rede'], 'data': d0 + timedelta(days=j),
                       'variável': 'precipitação', 'valor': v, 'status_ana': None, 'horas_com_dado': None})
regras = T.REGRAS
t = time.time()
saida = mod.qc(diario, cad, regras)
dt = time.time() - t
print(json.dumps({'segundos': dt, 'marcas': len(saida),
                  'maxrss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}))
'''


def roda_escala(caminho, rotulo):
    t = time.time()
    try:
        p = subprocess.run([sys.executable, '-I', '-B', '-c', FILHO, caminho, str(TETO_AS_BYTES), str(N_ESCALA),
                            str(DIAS_ESCALA), str(SEMENTE_DADOS + 9), AQUI], capture_output=True, text=True,
                           timeout=TETO_TEMPO_S, cwd='/')
    except subprocess.TimeoutExpired:
        dt = time.time() - t
        print(f'        {rotulo}: parado no teto de {TETO_TEMPO_S} s (sem terminar; {dt:.0f} s)')
        return None
    dt = time.time() - t
    if p.returncode != 0:
        err = (p.stderr.strip().splitlines() or ['(sem mensagem)'])[-1]
        print(f'        {rotulo}: saiu com código {p.returncode} em {dt:.0f} s: {err[:200]}')
        return None
    r = json.loads(p.stdout.strip().splitlines()[-1])
    print(f'        {rotulo}: qc() em {r["segundos"]:.1f} s (processo {dt:.1f} s), {r["marcas"]} marcas, '
          f'pico de memória {r["maxrss_kib"] / 1024 / 1024:.2f} GiB')
    return r


def parte_c(ref_caminho, novo, novo_caminho):
    print(f'Escala: {N_ESCALA} estações × {DIAS_ESCALA} dias de precipitação; teto do processo {TETO_AS_BYTES >> 30} '
          f'GiB e {TETO_TEMPO_S} s; limite para passar: {LIMITE_TEMPO_S:.0f} s e {LIMITE_RSS_KIB >> 20} GiB')
    ok = True
    # índice de vizinhas contra a força bruta, em 300 estações sorteadas
    if not hasattr(novo, '_indice_vizinhas'):
        print('FALHOU  [C-índice] a versão do disco não tem _indice_vizinhas (índice espacial)')
        ok = False
    else:
        rng = random.Random(SEMENTE_DADOS + 9)
        redes = REDES
        ests, coords, guard = [], [], []
        for i in range(N_ESCALA):
            rede = rng.choices(redes, weights=[0.5, 0.15, 0.15, 0.2])[0]
            ests.append((rede, f'S{i:05d}'))
            coords.append((round(rng.uniform(-33.75, 5.27), 4), round(rng.uniform(-73.99, -34.79), 4)))
            guard.append(rng.random() < 0.06)
            for _j in range(DIAS_ESCALA):        # mesmos sorteios do processo à parte (só para alinhar)
                if not rng.random() < 0.5:
                    rng.gammavariate(0.9, 10.0)
        ordem = sorted(range(N_ESCALA), key=lambda i: ests[i])
        ests = [ests[i] for i in ordem]
        coords = [coords[i] for i in ordem]
        guard = [guard[i] for i in ordem]
        t = time.time()
        mesma, outra = novo._indice_vizinhas(ests, coords, guard, 150.0, 1.0, 6371.0)
        t_idx = time.time() - t
        amostra = random.Random(SEMENTE_DADOS + 10).sample(range(N_ESCALA), 300)
        erros = 0
        for i in amostra:
            st = ests[i]
            cs = []
            for j in range(N_ESCALA):
                if j == i or guard[j]:
                    continue
                a, b = (i, j) if i < j else (j, i)
                d = novo._haversine(coords[a], coords[b], 6371.0)
                if 1.0 < d <= 150.0:
                    cs.append((d, ests[j]))
            cs.sort()
            esp_m = [x for x in cs if x[1][0] == st[0]]
            esp_o = [x for x in cs if x[1][0] != st[0]]
            if list(mesma[st]) != esp_m or list(outra[st]) != esp_o:
                erros += 1
        npares = sum(len(v) for v in mesma.values()) + sum(len(v) for v in outra.values())
        print(f'{"PASSOU" if not erros else "FALHOU"}  [C-índice] índice de {N_ESCALA} estações em {t_idx:.1f} s '
              f'({npares} candidatas até 150 km); 300 estações conferidas com a força bruta, {erros} diferente(s)')
        ok = ok and not erros
    r = roda_escala(novo_caminho, 'versão do disco')
    passou = r is not None and r['segundos'] <= LIMITE_TEMPO_S and r['maxrss_kib'] <= LIMITE_RSS_KIB
    print(f'{"PASSOU" if passou else "FALHOU"}  [C-qc] versão do disco dentro do limite declarado')
    ok = ok and passou
    if sha256_arquivo(novo_caminho) == REF_SHA256:
        print('        (registro) a versão do disco é a própria referência 213de8e; não é rodada de novo')
    else:
        print('        (registro) referência 213de8e no mesmo caso:')
        roda_escala(ref_caminho, 'referência 213de8e')
    return ok


def main():
    so_escala = '--so-escala' in sys.argv
    sem_escala = '--sem-escala' in sys.argv
    import teste_qc_d39 as T                       # noqa: E402
    regras = copy.deepcopy(T.REGRAS)
    tmp = tempfile.mkdtemp(prefix='qc_d39_ref_')
    try:
        _ref, ref_caminho = carrega_referencia(tmp)
        novo, novo_caminho = carrega_disco()
        import numpy
        print(f'Teste da versão escalável do QC do D39: {time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())} UTC; '
              f'Python {sys.version.split()[0]}; numpy {numpy.__version__}')
        print(f'  disco:      {novo_caminho} (SHA-256 {sha256_arquivo(novo_caminho)})')
        print(f'  referência: {REF_COMMIT}:{REF_CAMINHO} (SHA-256 {REF_SHA256})')
        print(f'  teste:      {os.path.abspath(__file__)} (SHA-256 {sha256_arquivo(os.path.abspath(__file__))})')
        res = {}
        if not so_escala:
            print('\n(a) os 52 casos do teste_qc_d39.py contra a versão do disco')
            res['a'] = parte_a()
            print(f'{"PASSOU" if res["a"] else "FALHOU"}  [A] 52 casos')
            print('\n(b) versão do disco = referência em dados sintéticos (lista de marcas igual, mesma ordem; a referência '
                  'com os trechos das notas datadas trocados)')
            res['b'] = parte_b(novo, regras, tmp, ref_caminho)
        if not sem_escala:
            print('\n(c) escala')
            res['c'] = parte_c(ref_caminho, novo, novo_caminho)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    falhas = [k for k, v in res.items() if not v]
    print(f'\nPartes: {", ".join(f"({k}) {"PASSOU" if v else "FALHOU"}" for k, v in res.items())}')
    print(f'RESULTADO: {"PASSOU" if not falhas else "NÃO PASSOU (" + ", ".join(falhas) + ")"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
