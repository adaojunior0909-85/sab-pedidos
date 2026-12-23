"""Teste da ligação do satélite com a decisão da precipitação e com o teste da quebra de 1981 (satelite_1981_d39.py; MS-1,
SH-1), escrito ANTES do código (regra 5). Dados sintéticos.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_satelite_1981_d39.py"""
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import cv_volume_d39 as CV                                                            # noqa: E402
import regras_producao_d39 as REG                                                     # noqa: E402
import satelite_1981_d39 as S8                                                        # noqa: E402

P = 'precipitação'
OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:500])


def o(a, m=1, d=1):
    return date(a, m, d).toordinal()


def mes(a, m=1):
    return a * 12 + m - 1


def serie(dias, valores):
    n = len(dias)
    return K.Serie(np.array(dias, np.int32), np.array(valores, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


def linha(c, veredito, **mais):
    return dict({'variável': P, 'concorrente': c, 'diferença': -1.0, 'veredito': veredito}, **mais)


# ---------------------------------------------------------------------------------------------- o que o quadro da P8 diz
def t_escolha():
    q = [linha('krigagem', 'sem troca'), linha('anomalia', 'troca'),
         linha('satélite', 'troca', adversário='krigagem'),
         linha('satélite', 'só leitura', adversário='referência', leitura=True)]
    confere('sem satélite = o concorrente que passou (4-A), e não o adversário da MS-1', S8.sem_satelite(q, P) == 'anomalia')
    confere('satélite que passou', S8.satelite_que_passou(q, P) == 'satélite')
    q2 = [linha('krigagem', 'referência'), linha('satélite', 'sem troca', adversário='referência'),
          linha('satélite', 'só leitura', adversário='referência', leitura=True)]
    confere('nenhum passou: a referência', S8.sem_satelite(q2, P) == 'referência')
    confere('satélite que não passou', S8.satelite_que_passou(q2, P) is None)
    confere('outra variável não conta', S8.sem_satelite(q, 'temperatura máxima do ar') == 'referência'
            and S8.satelite_que_passou(q, 'temperatura máxima do ar') is None)
    try:
        S8.sem_satelite([linha('a', 'troca'), linha('b', 'troca')], P)
        confere('duas trocas na mesma variável: erro (4-A)', False)
    except ValueError:
        confere('duas trocas na mesma variável: erro (4-A)', True)


# ---------------------------------------------------------------------------------------------- os totais mensais, à mão
def t_mensais():
    dias = [x for a, b in ((o(1980, 12), o(1981, 3, 1)), (o(1981, 4), o(1981, 5))) for x in range(a, b)]    # dez, jan, fev e abr
    dias.remove(o(1981, 4, 10))                                                  # abril sem um dia medido
    med = {d: 2.0 for d in dias}
    limpo = {('INMET convencional', 'E1', P): serie(dias, [med[d] for d in dias])}
    sem = CV.Erros(P, 'krigagem', {}, {'E1': (np.array(dias, np.int32), np.full(len(dias), 1.0))})          # prevê 3
    com_sat = [d for d in dias if d not in (o(1981, 1, 1), o(1981, 2, 5))]        # a de 1980 existe e não pode ser usada
    sat = CV.Erros(P, 'satélite', {}, {'E1': (np.array(com_sat, np.int32), np.full(len(com_sat), -1.0))})   # prevê 1
    m, a, b, n = S8.mensais(limpo, sem, sat, P)
    confere('medida: só os meses com todos os dias', m['E1'] == {mes(1980, 12): 62.0, mes(1981, 1): 62.0, mes(1981, 2): 56.0}, m)
    confere('(b): sem satélite no período inteiro', {t: b['E1'][t] for t in m['E1']}
            == {mes(1980, 12): 93.0, mes(1981, 1): 93.0, mes(1981, 2): 84.0}, b)
    confere('(a): sem satélite até 31/12/1980; satélite desde 01/01/1981; no dia sem previsão dele, o sem satélite',
            {t: a['E1'][t] for t in m['E1']} == {mes(1980, 12): 93.0, mes(1981, 1): 33.0, mes(1981, 2): 30.0}, a)
    confere('conta os dias desde 1981 sem previsão do satélite', n == {'total': 2, 'em_1981_01_01': 1, 'estações': 1}, n)
    # dia sem previsão nenhuma: o mês sai das duas contas
    falta = np.array([d for d in dias if d != o(1981, 2, 5)], np.int32)
    sem2 = CV.Erros(P, 'krigagem', {}, {'E1': (falta, np.full(len(falta), 1.0))})
    m, a, b, n = S8.mensais(limpo, sem2, sat, P)
    confere('mês com dia sem nenhuma previsão não entra', mes(1981, 2) not in a['E1'] and mes(1981, 2) not in b['E1']
            and mes(1981, 1) in a['E1'], (a, b))
    m, a, b, n = S8.mensais(limpo, sem, CV.Erros(P, 'satélite', {}, {}), P)
    confere('estação sem nenhuma previsão do satélite: (a) = (b)', a['E1'] == b['E1'] and n['total'] == 28 + 31 + 29, (a, b, n))
    try:
        S8.mensais(limpo | {('ANA convencional', 'E1', P): limpo[('INMET convencional', 'E1', P)]}, sem, sat, P)
        confere('código repetido entre redes: erro', False)
    except ValueError:
        confere('código repetido entre redes: erro', True)


# ---------------------------------------------------------------------------------------------- a decisão inteira
def rede(n_degrau, n_limpa, degrau=0.8):
    """Precipitação diária de 1961 a 2025; a previsão com satélite de n_degrau estações salta em 1981."""
    rng = np.random.default_rng(11)
    rg = REG.regras()
    dias = np.arange(o(1961), o(2026), dtype=np.int32)
    limpo, cad, e_sem, e_sat = {}, [], {}, {}
    desde = dias > o(1981, 1, 1)
    nm = (dias - o(1961)) // 30
    for i in range(n_degrau + n_limpa):
        st = f'E{i:02d}'
        v = np.where(rng.random(len(dias)) < 0.4, rng.gamma(1.0, 9.0, len(dias)), 0.0)
        r1, r2 = (np.exp(rng.normal(0, 0.1, nm[-1] + 1))[nm] for _ in range(2))
        limpo[('INMET convencional', st, P)] = serie(dias, v)
        e_sem[st] = (dias, v * r1 - v)
        f = np.exp(degrau) if i < n_degrau else 1.0
        e_sat[st] = (dias[desde], (v * r2 * f - v)[desde])
        cad.append({'estação': st, 'rede': 'INMET convencional', 'região': rg['regiões'][i % 2], 'latitude': -10.0 - i,
                    'longitude': -50.0})
    fase = {'limpo': limpo, 'cadastro': cad, 'marcados': [], 'etapas': {'dobras': {'grupo': {c['estação']: 0 for c in cad}}}}
    c = {x['estação']: x for x in cad}
    erros = {'referência': CV.Erros(P, 'referência', c, {st: (d, e + 1.0) for st, (d, e) in e_sem.items()}),
             'krigagem': CV.Erros(P, 'krigagem', c, e_sem), 'satélite': CV.Erros(P, 'satélite', c, e_sat)}
    return fase, erros, rg


QUADRO = [linha('krigagem', 'troca'), linha('satélite', 'troca', adversário='krigagem'),
          linha('satélite', 'só leitura', adversário='referência', leitura=True)]


def t_testar():
    fase, erros, rg = rede(8, 2)
    # uma guardada na limpo não pode entrar
    k = ('INMET convencional', 'G1', P)
    fase['limpo'][k] = fase['limpo'][('INMET convencional', 'E00', P)]
    r = S8.testar(fase, erros, QUADRO, rg)
    confere('8 degraus em 1981 só com o satélite: não entra', r['entra'] is False and r['só_em_a'] == 8 and r['testadas'] == 10, r)
    confere('diz o método que fica no período inteiro', r['sem_satélite'] == 'krigagem' and r['satélite'] == 'satélite', r)
    confere('conta os dias sem o satélite desde 1981', r['dias_sem_satélite'] == {'total': 10, 'em_1981_01_01': 10,
            'estações': 10}, r['dias_sem_satélite'])
    # os marcados da VZ-1 saem: marcando tudo até 1980, nenhuma estação é testável
    fase['marcados'] = [(f'E{i:02d}', (a, m)) for i in range(10) for a in range(1961, 1981) for m in range(1, 13)]
    r = S8.testar(fase, erros, QUADRO, rg)
    confere('os marcados da VZ-1 saem das contas; sem estação testável, não entra', r['entra'] is False and r['testadas'] == 0, r)
    for desde, testadas in ((1966 * 12 + 12, 10), (1966 * 12 + 11, 0)):       # com 72 e com 71 meses antes de 1981 (SH-1)
        fase['marcados'] = [(f'E{i:02d}', (t // 12, t % 12 + 1)) for i in range(10) for t in range(desde, 1981 * 12)]
        confere(f'VZ-1: o mês exato ({desde - 1961 * 12} meses sem marca)',
                S8.testar(fase, erros, QUADRO, rg)['testadas'] == testadas)
    fase, erros, rg = rede(2, 5)
    r = S8.testar(fase, erros, QUADRO, rg)
    confere('2 degraus não bastam: entra', r['entra'] is True and r['só_em_a'] == 2 and math.isclose(r['p'], 0.25), r)
    confere('contagens por região', sum(x['testadas'] for x in r['por_região'].values()) == 7, r['por_região'])
    confere('o satélite que não passou na MS-1 não é testado', S8.testar(fase, erros, [linha('krigagem', 'troca')], rg) is None)


for t in (t_escolha, t_mensais, t_testar):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
