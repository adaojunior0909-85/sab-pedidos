"""Teste do programa que junta tudo (juntar_tudo_v2.py), com dados inventados (grade 2 x 3). Rodar: python3 -I -B pesquisa/sab_v2/teste_juntar_tudo_v2.py"""
import copy
import csv
import hashlib
import json
import os
import shutil
import sys
import tempfile
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import agua_solo_v2 as A  # noqa: E402
import brdwgd_d39 as BR  # noqa: E402
import grade_d39 as GR  # noqa: E402
import juntar_tudo_v2 as J  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402
from decodificacao_v2 import TABELA  # noqa: E402

FORMA = (2, 3)
BASE = {'pr': 4.0, 'tasmax': 30.0, 'tasmin': 20.0, 'hurs': 70.0, 'u2': 2.0, 'rsds': 18.0, 'vpd': 1.0, 'eto': 4.0}
DO_BR = {'pr': 1.0, 'tasmax': 31.0, 'tasmin': 21.0, 'hurs': 57.0, 'u2': 3.0, 'rsds': 19.0, 'vpd': 1.5, 'eto': 1.5}
for _x in (BASE, DO_BR):                                       # [27/12/2026] a montagem confere o déficit com a conta da FAO-56 de cada fonte
    _media = sum(0.6108 * np.exp(17.27 * _x[t] / (_x[t] + 237.3)) for t in ('tasmax', 'tasmin')) / 2
    _x['vpd'] = float(_media * (1 - _x['hurs'] / 100))
mascara = np.array([[True, True, True], [True, True, False]])
lat = np.array([[-10.05] * 3, [-28.05] * 3])
lon = np.array([[-50.05, -49.95, -49.85]] * 2)
sul = np.array([[False] * 3, [True] * 3])
regiao = np.array([['Norte'] * 3, ['Sul', 'Sul', '']], dtype=object)       # '' fora da máscara
falhas = 0


def confere(nome, cond, extra=''):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + nome + ('' if cond else f'  {extra}'))
    falhas += not cond


def erro(nome, f, texto):
    try:
        f()
    except ValueError as e:
        confere(nome, texto in str(e), str(e))
        return
    except Exception as e:  # noqa: BLE001
        confere(nome, texto in str(e), repr(e))
        return
    confere(nome, False, 'não parou')


def cheio(v):
    return np.full(FORMA, v, float)


def grade(d):
    g = {c: cheio(v) for c, v in BASE.items()}
    g['hurs'][0, 2] = g['vpd'][0, 2] = np.nan                                   # a grade própria sem valor onde o BR-DWGD tem
    return g


def br_dwgd(d):
    return {c: cheio(v) for c, v in DO_BR.items()}


class Solo:
    def v1(self, d):
        return {k: cheio(v) for k, v in dict(evspsbl=2.0, tran=1.0, mrros=3.0, mrrob=0.5, tsl=25.0, ts=27.0, sm05=0.3, sm100=0.3).items()}

    def era5(self, d):
        return {'pr': cheio(3.0), 'mrrob': cheio(0.4)}

    def fator(self, mes):
        return cheio(1.0)


def agua(campos_grade):
    return A.Campos(campos_grade, Solo(), cheio(0.5), regiao)


antes, depois = (p for p, _a, _b in J.Q.PERIODOS)
fontes = {c: {antes: {}, depois: {}} for c in J.Q.VARIAVEIS}
fontes['pr'][antes] = {(0, 1): 'BR-DWGD', (1, 2): 'BR-DWGD'}            # (1, 2) está fora da máscara
fontes['rsds'][depois] = {(0, 0): 'BR-DWGD', (0, 1): 'própria'}
fontes['vpd'][depois] = {(0, 0): 'BR-DWGD'}
fontes['eto'][depois] = {(1, 1): 'BR-DWGD'}                              # veto só na evapotranspiração de referência
fontes['u2'][depois] = {(1, 0): 'BR-DWGD'}                               # no Sul


def valor(img, curto, data, p):
    _tipo, q = img.bandas[f'{curto}_{data}']
    if np.ma.getmaskarray(q)[p]:
        return np.nan
    return float(q.data[p]) * TABELA[curto]['escala'] + TABELA[curto]['desloc']


def perto(x, y):
    return abs(x - y) < 0.06


def linhas(caminho):
    with open(caminho, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


SERIE = [(1990, 11), (1990, 12), (1991, 1)]                             # a série do teste, no lugar dos 780 meses
CONFERIDO = {'meses': [list(x) for x in SERIE], 'pixels': [[0, 0], [0, 1], [1, 0], [1, 1]], 'diferentes': 0, 'autor_nos_B': []}


def monta(pasta, lista, saidas, f=fontes, **kw):
    kw.setdefault('conferido', CONFERIDO)
    kw.setdefault('serie', SERIE)
    return J.montar(lista, f, grade, br_dwgd, agua, 'V2.0', pasta, FORMA, mascara, lat, lon, sul,
                    lambda m: saidas.__setitem__(m.id, m), **kw)


def t_montagem(pasta):
    saidas = {}
    r = monta(pasta, [(1990, 12), (1991, 1)], saidas)
    a, b = saidas['SAB_V2_1990_12'], saidas['SAB_V2_1991_01']
    confere('precipitação do BR-DWGD só no pixel e no período do quadro', perto(valor(a, 'pr', '19901201', (0, 1)), 1) and
            perto(valor(a, 'pr', '19901201', (0, 0)), 4) and perto(valor(b, 'pr', '19910101', (0, 1)), 4))
    confere('ET-1: evapotranspiração de referência do BR-DWGD onde o quadro manda, sem refazer da mistura',
            perto(valor(b, 'eto', '19910101', (1, 1)), 1.5), valor(b, 'eto', '19910101', (1, 1)))
    confere('evapotranspiração de referência da grade onde o quadro fica com a própria, mesmo com radiação solar do BR-DWGD',
            perto(valor(b, 'rsds', '19910101', (0, 0)), 19) and perto(valor(b, 'eto', '19910101', (0, 0)), 4))
    confere('déficit de pressão de vapor pela fonte do quadro', perto(valor(b, 'vpd', '19910101', (0, 0)), 1.5) and
            perto(valor(b, 'vpd', '19910101', (0, 1)), 1))
    confere('o solo recebe a precipitação entregue: o escoamento não passa dela', perto(valor(a, 'mrros', '19901201', (0, 1)), 1) and
            perto(valor(a, 'mrros', '19901201', (0, 0)), 4), (valor(a, 'mrros', '19901201', (0, 1)), valor(a, 'mrros', '19901201', (0, 0))))
    confere('o corte da evapotranspiração real usa a de referência entregue', perto(valor(b, 'evspsbl', '19910101', (1, 1)), 1.5) and
            perto(valor(b, 'evspsbl', '19910101', (0, 0)), 2), valor(b, 'evspsbl', '19910101', (1, 1)))
    lin = lambda ano: [list(x.values()) for x in linhas(os.path.join(pasta, f'PONTOS_PENDENTES_{ano}.csv'))]     # noqa: E731
    confere('pendentes de 1990: só o pixel dentro da máscara', lin(1990) == [['pr', '-10.0500', '-49.9500']], lin(1990))
    confere('pendentes de 1991, com o déficit de pressão de vapor e a evapotranspiração de referência', lin(1991) == [
        ['u2', '-28.0500', '-50.0500'], ['rsds', '-10.0500', '-50.0500'], ['vpd', '-10.0500', '-50.0500'], ['eto', '-28.0500', '-49.9500']], lin(1991))
    sha = hashlib.sha256(open(os.path.join(pasta, 'PONTOS_PENDENTES_1990.csv'), 'rb').read()).hexdigest()
    confere('propriedades da mensal', a.props['sha256_pendentes'] == sha and a.props['fonte_19901231'] == 'definitiva' and a.props['versao_19901201'] == 'V2.0')
    confere('o aviso do vento no Sul vai em todos os meses (a série inteira)', 'aviso_u2' in a.props and 'aviso_u2' in b.props)
    confere('ET-1: o aviso das fontes misturadas vai em todos os meses', a.props.get('aviso_fontes') == BR.AVISO_DE_FONTES == b.props.get('aviso_fontes'))
    vazio = {(x['ano'], x['mês'], x['variável']): x for x in linhas(os.path.join(pasta, 'PIXELS_VAZIOS.csv'))}
    confere('o pixel vazio da grade própria continua vazio e é contado', np.isnan(valor(a, 'hurs', '19901201', (0, 2))) and
            vazio['1990', '12', 'hurs']['vazios_na_própria_com_BR_DWGD'] == '31' and vazio['1990', '12', 'pr']['vazios_na_própria_com_BR_DWGD'] == '0' and
            vazio['1990', '12', 'hurs']['pixels_dia'] == str(31 * 5) and len(vazio) == 16, vazio.get(('1990', '12', 'hurs')))
    confere('o total de vazios volta para quem chamou', r['vazios']['hurs']['vazios_na_própria_com_BR_DWGD'] == 62, r['vazios']['hurs'])
    confere('contagem do solo e da água, um arquivo por mês', sorted(os.listdir(os.path.join(pasta, 'agua_solo'))) ==
            ['AGUA_SOLO_1990_12.csv', 'AGUA_SOLO_1991_01.csv'])
    n = len(saidas)
    saidas2 = {}
    monta(pasta, [(1990, 12), (1991, 1)], saidas2, feitos={(1990, 12)})
    confere('retoma sem refazer o mês já entregue', sorted(saidas2) == ['SAB_V2_1991_01'] and n == 2)
    confere('refazer o mês não soma as contagens duas vezes', len(linhas(os.path.join(pasta, 'PIXELS_VAZIOS.csv'))) == 16)


def t_paradas(pasta):
    erro('variável sem fonte no quadro: para', lambda: J.do_brdwgd({c: v for c, v in fontes.items() if c != 'eto'}, 1961, FORMA),
         'não traz a fonte de eto')
    confere('780 meses, de 1961 a 2025', len(J.meses()) == 780 and J.meses()[0] == (1961, 1) and J.meses()[-1] == (2025, 12))
    monta(pasta, [(1990, 12)], {})
    outra = copy.deepcopy(fontes)
    outra['pr'][antes] = {}
    erro('lista de pendentes já escrita com outro conteúdo: para', lambda: monta(pasta, [(1990, 11)], {}, f=outra), 'outro conteúdo')


def t_junta(pasta):
    a, b, d = (os.path.join(pasta, x) for x in ('a', 'b', 'junta'))
    for x in (a, b, d):
        os.makedirs(x)
    monta(a, [(1990, 11)], {})
    monta(b, [(1990, 12)], {})
    J.junta_contagens(d, [a, b])
    confere('junta: contagens dos dois trabalhos', len(linhas(os.path.join(d, 'PIXELS_VAZIOS.csv'))) == 16 and
            len(linhas(os.path.join(d, 'MINIMA_MAIOR_CONTAGENS.csv'))) == 2 and len(os.listdir(os.path.join(d, 'agua_solo'))) == 2 and
            os.path.exists(os.path.join(d, 'PONTOS_PENDENTES_1990.csv')))
    J.junta_contagens(d, [a])
    confere('juntar de novo não duplica', len(linhas(os.path.join(d, 'PIXELS_VAZIOS.csv'))) == 16)
    t = J.tabela_agua(d)
    um = [x for x in t if x['banda'] == 'evspsbl' and x['região'] == 'Brasil']
    confere('tabela do solo e da água somando os meses', len(um) == 1 and um[0]['pixels_dia'] == 61 * 5 and perto(um[0]['média_antes'], 2), um)
    with open(os.path.join(b, 'PIXELS_VAZIOS.csv'), encoding='utf-8') as f:
        texto = f.read().replace(',31,0,0', ',30,0,0')
    with open(os.path.join(b, 'PIXELS_VAZIOS.csv'), 'w', encoding='utf-8') as f:
        f.write(texto)
    erro('o mesmo mês com outra contagem: para', lambda: J.junta_contagens(d, [b]), 'diferente')


def t_brd1(pasta):
    """BRD-1: SAB_V1 x coleção do autor conferidos, na série inteira e nos pixels que recebem o BR-DWGD, antes do 1º mês."""
    regras = copy.deepcopy(RG.regras())
    regras['pixel'] = dict(regras['pixel'], colunas=3, linhas=2)
    base = dict(pr=5.0, Tmax=31.0, Tmin=21.0, RH=60.0, ET=4.0, Rs=20.0, u2=2.0)

    class Fonte:
        def __init__(self, classe=1, muda=None, sem_autor=(), tira=None):
            self.classe_de, self.muda, self.sem_autor, self.tira = classe, muda, sem_autor, tira

        def classe(self):
            c = np.ones(FORMA, int)
            c[0, 1] = self.classe_de
            return c

        def sab_v1(self, dia):
            return {v: cheio(x) for v, x in base.items()}

        def autor(self, dia):
            if dia in self.sem_autor:
                return None
            g = self.sab_v1(dia)
            if self.muda and dia == self.muda[0]:
                g['pr'][self.muda[1]] += 1.0
            if self.tira and dia == self.tira[0]:
                g['pr'][self.tira[1]] = np.nan
            return g

    alt = cheio(500.0)
    conf = lambda f, sub: J.confere_br(f, fontes, alt, regiao, regras, mascara, os.path.join(pasta, sub), serie=SERIE)   # noqa: E731
    for sub in ('passa', 'para', 'fora', 'b'):
        os.makedirs(os.path.join(pasta, sub))
    px = J.pixels_do_brdwgd(fontes, FORMA, mascara)
    confere('pixels que recebem o BR-DWGD: a união das bandas e dos períodos, dentro da máscara',
            np.argwhere(px).tolist() == [[0, 0], [0, 1], [1, 0], [1, 1]], np.argwhere(px).tolist())
    r = conf(Fonte(sem_autor={date(1990, 12, 5)}), 'passa')
    tab = {x['variável']: x for x in linhas(os.path.join(pasta, 'passa', 'CONFERENCIA_BRDWGD_montagem.csv'))}
    confere('conferência sem diferença: tabela das 7 variáveis, a série inteira', len(tab) == 7 and r['diferentes'] == 0 and
            r['meses'] == [list(x) for x in SERIE] and tab['pr']['comparados'] == str((30 + 31 + 31 - 1) * 4), tab.get('pr'))
    confere('BR-1: o dia sem imagem é contado', r['dias_sem_imagem'] == {'SAB_V1': 0, 'BR-DWGD': 1}, r.get('dias_sem_imagem'))
    erro('diferença maior que 0,01 num pixel que recebe o BR-DWGD: para', lambda: conf(Fonte(muda=(date(1991, 1, 7), (0, 1))), 'para'), 'BRD-1')
    dif = linhas(os.path.join(pasta, 'para', 'DIFERENCAS_BRDWGD_montagem.csv'))
    confere('a lista das diferenças fica escrita, com os dois valores', len(dif) == 1 and (float(dif[0]['SAB_V1']), float(dif[0]['autor'])) == (5.0, 6.0) and
            (dif[0]['linha'], dif[0]['coluna']) == ('0', '1'), dif)
    erro('a conferência que parou não serve para montar',
         lambda: monta(os.path.join(pasta, 'para'), [(1990, 12)], {}, conferido=json.load(open(os.path.join(pasta, 'para', 'CONFERENCIA_BRDWGD_montagem.json')))),
         'BRD-1')
    confere('diferença só num pixel que não recebe o BR-DWGD: não para', conf(Fonte(muda=(date(1991, 1, 7), (0, 2))), 'fora')['diferentes'] == 0)
    r = conf(Fonte(classe=2), 'b')
    g = r['autor_nos_B']
    cam = os.path.join(pasta, 'b', g[0]['arquivo'])
    confere('pixels B: os valores lidos do autor guardados com SHA-256, um arquivo por mês', len(g) == 3 and
            hashlib.sha256(open(cam, 'rb').read()).hexdigest() == g[0]['sha256'])
    pb = os.path.join(pasta, 'b')
    le = J.ler_br(Fonte(classe=2), mascara, alt, regiao, regras, r, pb)
    confere('a montagem lê nos pixels B o mesmo valor guardado na conferência', le(date(1990, 12, 3))['pr'][0, 1] == 5.0)
    muda = J.ler_br(Fonte(classe=2, muda=(date(1990, 12, 3), (0, 1))), mascara, alt, regiao, regras, r, pb)
    erro('a coleção do autor mudou depois da conferência: para', lambda: muda(date(1990, 12, 3)), 'BRD-1')
    sem_um = dict(r, autor_nos_B=r['autor_nos_B'][1:])                  # conferência sem o arquivo de 1990-11
    erro('mês sem o arquivo dos pixels B e o autor mudou: para', lambda: J.ler_br(Fonte(classe=2, muda=(date(1990, 11, 3), (0, 1))), mascara, alt, regiao,
                                                                                 regras, sem_um, pb)(date(1990, 11, 3)), 'BRD-1')
    ra = conf(Fonte(), 'passa')
    pa = os.path.join(pasta, 'passa')
    confere('a montagem sem mudança no autor passa', J.ler_br(Fonte(), mascara, alt, regiao, regras, ra, pa)(date(1990, 12, 3))['pr'][0, 1] == 5.0)
    erro('o autor retirou um valor num pixel conferido depois da conferência: para',
         lambda: J.ler_br(Fonte(tira=(date(1990, 12, 3), (0, 1))), mascara, alt, regiao, regras, ra, pa)(date(1990, 12, 3)), 'BRD-1')
    erro('conferência sem o resumo dos valores de cada mês: não monto',
         lambda: J.ler_br(Fonte(), mascara, alt, regiao, regras, {k: v for k, v in ra.items() if k != 'valores_sha256'}, pa)(date(1990, 12, 3)), 'BRD-1')
    with open(cam, 'ab') as f:                                      # cam é o do primeiro mês da série (1990-11)
        f.write(b'x')
    erro('arquivo guardado dos pixels B trocado: para', lambda: J.ler_br(Fonte(classe=2), mascara, alt, regiao, regras, r, pb)(date(1990, 11, 1)),
         'SHA-256')
    erro('montar sem a conferência: para', lambda: monta(os.path.join(pasta, 'passa'), [(1990, 12)], {}, conferido=None), 'BRD-1')
    curto = dict(CONFERIDO, meses=CONFERIDO['meses'][:2])
    erro('conferência que não cobre a série inteira: para', lambda: monta(os.path.join(pasta, 'passa'), [(1990, 12)], {}, conferido=curto), 'BRD-1')
    menos = dict(CONFERIDO, pixels=CONFERIDO['pixels'][:3])
    erro('conferência que não cobre um pixel que recebe o BR-DWGD: para', lambda: monta(os.path.join(pasta, 'passa'), [(1990, 12)], {}, conferido=menos),
         'BRD-1')
    so_eto = {c: {antes: {}, depois: {}} for c in J.Q.VARIAVEIS}
    so_eto['eto'][depois] = {(1, 1): 'BR-DWGD'}
    s = {}
    monta(os.path.join(pasta, 'fora'), [(1990, 12)], s, f=so_eto)
    confere('nº 407: a evapotranspiração de referência do BR-DWGD no Sul também leva o aviso do vento', 'aviso_u2' in s['SAB_V2_1990_12'].props)


def t_aviso_fontes(pasta):
    """ET-1: o aviso só quando, no mesmo pixel, a conta e as variáveis entregues têm fontes diferentes."""
    def com(*curtos):
        f = {c: {antes: {}, depois: {}} for c in J.Q.VARIAVEIS}
        for c in curtos:
            f[c][depois] = {(0, 0): 'BR-DWGD'}
        return J.misturam_fontes([J.do_brdwgd(f, a, FORMA) for _n, a, _b in J.Q.PERIODOS], mascara)
    ar = ('tasmax', 'tasmin', 'hurs')
    confere('tudo da grade própria: sem aviso', com() is False)
    confere('só a precipitação do BR-DWGD: sem aviso', com('pr') is False)
    confere('tudo do BR-DWGD no pixel: sem aviso', com(*ar, 'u2', 'rsds', 'vpd', 'eto') is False)
    confere('só a evapotranspiração de referência do BR-DWGD: aviso', com('eto') is True)
    confere('só a radiação solar do BR-DWGD: aviso', com('rsds') is True)
    confere('só a velocidade do vento a 2 m do BR-DWGD: aviso', com('u2') is True)
    confere('déficit de pressão de vapor de outra fonte que a temperatura e a umidade: aviso', com('vpd') is True)
    confere('pixel fora da máscara não conta', J.misturam_fontes([{c: ~mascara & (c == 'eto') for c in J.Q.VARIAVEIS}], mascara) is False)


def t_leitores(pasta):
    meses = []
    for ano, mes, n in ((1990, 12, 31), (1991, 1, 31)):
        dias = np.array([date(ano, mes, k).toordinal() for k in range(1, n + 1)], np.int32)
        bandas = {c: np.arange(n, dtype=np.float32)[:, None, None] + i + np.zeros((n,) + FORMA, np.float32) for i, c in enumerate(J.Q.VARIAVEIS)}
        arq = f'grade_d39_{ano}_{mes:02d}.npz'
        np.savez_compressed(os.path.join(pasta, arq), dias=dias, **bandas)
        sha = hashlib.sha256(open(os.path.join(pasta, arq), 'rb').read()).hexdigest()
        meses.append({'mês': f'{ano}-{mes:02d}', 'arquivo': arq, 'sha256': sha})
    le = J.ler_grade(pasta, meses)
    g = le(date(1991, 1, 3))
    confere('a grade própria lida do arquivo do mês, por dia', sorted(g) == sorted(J.Q.VARIAVEIS) and g['pr'].shape == FORMA and
            g['pr'][0, 0] == 2 and g['eto'][0, 0] == 9)
    erro('dia sem o mês gravado: para', lambda: le(date(1991, 2, 1)), 'sem a grade do mês 1991-02')
    with open(os.path.join(pasta, meses[0]['arquivo']), 'ab') as f:
        f.write(b'x')
    erro('arquivo do mês trocado: para', lambda: J.ler_grade(pasta, meses)(date(1990, 12, 1)), 'SHA-256')

    regras = copy.deepcopy(RG.regras())
    regras['pixel'] = dict(regras['pixel'], colunas=3, linhas=2)

    class Fonte:
        pedidos = []

        def classe(self):
            return np.ones(FORMA, int)

        def sab_v1(self, dia):
            self.pedidos.append(dia)
            return {v: cheio(x) for v, x in dict(pr=5.0, Tmax=31.0, Tmin=21.0, RH=60.0, ET=4.0, Rs=20.0, u2=2.0).items()}

        autor = sab_v1

    alt = cheio(500.0)
    lido = J.confere_br(Fonte(), fontes, alt, regiao, regras, mascara, pasta, serie=SERIE)
    Fonte.pedidos.clear()
    br = J.ler_br(Fonte(), mascara, alt, regiao, regras, lido, pasta)
    x = br(date(1991, 1, 2))
    confere('o BR-DWGD nas 8 bandas, só na máscara', sorted(x) == sorted(J.Q.VARIAVEIS) and np.isnan(x['pr'][1, 2]) and
            x['pr'][0, 0] == 5 and x['tasmax'][0, 0] == 31, {c: v[0, 0] for c, v in x.items()})
    la = GR.centros(np.argwhere(mascara), regras)[0]
    _vpd, eto = GR.derivadas(*(np.full(5, float(x[c][0, 0])) for c in ('tasmax', 'tasmin', 'hurs')), x['u2'][mascara], np.full(5, float(x['rsds'][0, 0])),
                             la, np.full(5, 500.0), date(1991, 1, 2).timetuple().tm_yday)
    confere('com a evapotranspiração de referência calculada das variáveis do BR-DWGD (ET-1)', np.allclose(x['eto'][mascara], eto, atol=1e-4))
    n = len(Fonte.pedidos)
    br(date(1991, 1, 20))
    confere('cada mês é lido uma vez só', len(Fonte.pedidos) == n)


for t in (t_montagem, t_paradas, t_junta, t_brd1, t_aviso_fontes, t_leitores):
    pasta = tempfile.mkdtemp(prefix='junta_')
    try:
        print(t.__name__)
        t(pasta)
    except Exception as e:  # noqa: BLE001
        confere(t.__name__, False, repr(e))
    finally:
        shutil.rmtree(pasta)
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
