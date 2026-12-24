"""Teste da leitura do BR-DWGD do D39 (brdwgd_d39.py), com dados sintéticos e o Earth Engine de mentira.
Rodar: python3 -I -B pesquisa/sab_v2/teste_brdwgd_d39.py"""
import ast
import copy
import csv
import math
import os
import re
import shutil
import sys
import tempfile
from datetime import date, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import brdwgd_d39 as B  # noqa: E402
import grade_d39 as GR  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:500])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    except Exception as e:  # noqa: BLE001
        confere(nome, False, repr(e))
        return
    confere(nome, False, 'sem erro')


def regras():
    r = copy.deepcopy(RG.regras())
    p = r['pixel']
    r['pixel'] = dict(p, colunas=5, linhas=4, origem_oeste=p['origem_oeste'] + 220 * p['passo'], origem_norte=p['origem_norte'] - 303 * p['passo'])
    return r


# ------------------------------------------------------------------------------------------------ Earth Engine de mentira
class Img:
    def __init__(self, ee, ident, bandas=None):
        self.ee, self.ident, self.bandas, self.fill = ee, ident, bandas, None

    def select(self, b):
        padroes = [b] if isinstance(b, str) else list(b)
        todas = self.ee.nomes(self.ident)
        return Img(self.ee, self.ident, [next(t for t in todas if re.fullmatch(p, t)) for p in padroes])

    def toFloat(self):
        return self

    def unmask(self, v, mesma=True):
        assert mesma is False                                              # com True, o Earth Engine não preenche fora da imagem
        self.fill = v
        return self

    def projection(self):
        return self

    def getInfo(self):
        return {'transform': self.ee.afim.get(self.ident.split('|')[0].split('/SAB_1')[0], self.ee.afim['certo']), 'crs': 'EPSG:4326'}


class Col:
    def __init__(self, ee, ident, dia=None):
        self.ee, self.ident, self.dia = ee, ident, dia

    def filterDate(self, a, b):
        assert date.fromisoformat(b) - date.fromisoformat(a) == timedelta(days=1)
        return Col(self.ee, self.ident, date.fromisoformat(a))

    def size(self):
        return self

    def getInfo(self):
        return self.ee.quantas(self.ident, self.dia)

    def first(self):
        return Img(self.ee, f'{self.ident}|{self.dia.isoformat()}')


class EE:
    """campos: função (tipo, dia) -> {banda do autor: matriz em unidade física}; os inteiros do autor saem do inverso do decode."""

    def __init__(self, rg, valor, classe, muda=None, faltam=(), antigas=lambda d: False, um_byte=False):
        a = [rg['pixel']['passo'], 0, rg['pixel']['origem_oeste'], 0, -rg['pixel']['passo'], rg['pixel']['origem_norte']]
        self.afim, self.valor, self.classe, self.muda, self.faltam = {'certo': a}, valor, classe, muda, set(faltam)
        self.data, self.pedidos, self.antigas, self.um_byte = self, [], antigas, um_byte

    def Image(self, ident):
        return Img(self, ident)

    def ImageCollection(self, ident):
        return Col(self, ident)

    def quantas(self, ident, dia):
        return 2 if (ident, dia, 2) in self.faltam else 0 if (ident, dia) in self.faltam else 1

    def nomes(self, ident):
        if ident == B.MASCARA:
            return ['classe']
        if ident.startswith(B.BRDWGD):
            return list(B.AUTOR)
        dia = date.fromisoformat(ident.split('|')[1])
        return [B.NOMES_V1[c][1 if self.antigas(dia) else 0] for c in B.NOMES_V1] + ['tsolo_C']

    def computePixels(self, pedido):
        img, g = pedido['expression'], pedido['grid']
        self.pedidos.append(img.ident)
        n = (g['dimensions']['height'], g['dimensions']['width'])
        assert abs(g['affineTransform']['translateX'] - self.afim['certo'][2]) < 1e-9
        out = np.zeros(n, [(b, 'f8') for b in img.bandas])
        for b in img.bandas:
            if img.ident == B.MASCARA:
                v = np.array(self.classe, float)
            else:
                col, dia = img.ident.split('|')
                dia = date.fromisoformat(dia)
                campos = self.valor(dia)
                if col == B.BRDWGD:
                    e, a = B.AUTOR[b]
                    v = np.round((campos[b] - a) / e)
                    if self.um_byte and b in ('RH', 'ET', 'Rs', 'u2'):     # banda de 1 byte: o ausente vem 0, e só a precipitação o diz
                        v = np.where(np.isnan(v), 0.0, v)
                else:
                    curto = next(c for c, x in B.NOMES_V1.items() if b in x)
                    v = np.array(campos[curto], float)
                    e, a = B.AUTOR[curto]
                    v = np.round((v - a) / e) * e + a                                  # a V1.0 decodificou os mesmos inteiros
                    v = np.where(self.classe == 2, v + 5.0, v)                         # nos pixels B o SAB_V1 não é o do autor
                    if self.muda is not None:
                        v = self.muda(curto, dia, v)
            out[b] = np.where(np.isnan(v), img.fill, v)
        return out


RAIZ = os.path.dirname(os.path.dirname(AQUI))
CLASSE = np.array([[1, 1, 2, 1, 3], [1, 1, 1, 1, 1], [1, 2, 1, 1, 0], [4, 1, 1, 1, 1]])


def campos(dia):
    """BR-DWGD inventado; sem valor onde a classe é 3, 4 ou 0."""
    rng = np.random.default_rng(dia.toordinal())
    s = rng.normal(0, 1, (4, 5))
    out = {'pr': np.maximum(0, 10 * s), 'Tmax': 28 + s, 'Tmin': 17 + s, 'RH': 70 + 3 * s, 'u2': 2 + 0.3 * np.abs(s), 'Rs': 18 + s,
           'ET': 4 + 0.2 * s}
    return {k: np.where(np.isin(CLASSE, (1, 2)), v, np.nan) for k, v in out.items()}


def t_constantes():
    fonte = open(os.path.join(RAIZ, 'sab_pedido.py'), encoding='utf-8').read()
    trecho = fonte[fonte.index('def _brdwgd_do_dia'):fonte.index('def _radiacao_ceu_claro')]
    achados = {b: (float(e), float(a)) for b, e, a in re.findall(r"dec\('(\w+)', ([-\d.]+), ([-\d.]+)\)", trecho)}
    confere('as escalas do autor são as do sab_pedido', achados == B.AUTOR and len(achados) == 7, (achados, B.AUTOR))
    pega = lambda nome: ast.literal_eval(re.search(rf'^{nome} = (\[.*?\])', fonte, re.S | re.M).group(1))       # noqa: E731
    novas, velhas = pega('BANDAS_SAB'), pega('BANDAS_ANTIGAS')
    confere('os nomes das bandas do SAB_V1, novos e antigos', {x[0]: x[1] for x in B.NOMES_V1.values()} ==
            {n: v for n, v in zip(novas, velhas) if n in {x[0] for x in B.NOMES_V1.values()}} and len(B.NOMES_V1) == 7, B.NOMES_V1)
    confere('as coleções', f"BRDWGD = '{B.BRDWGD}'" in fonte and "SAB = f'projects/{PROJETO}/assets/SAB_V1'" in fonte
            and "PROJETO = 'clima-492922'" in fonte and B.SAB_V1 == 'projects/clima-492922/assets/SAB_V1'
            and B.MASCARA == 'projects/clima-492922/assets/SAB_MASCARA_QUALIDADE')


def t_degraus():
    d = B.degraus()
    s = B.degraus(B.SO_LEITURA)
    confere('o degrau do Centro-Oeste entra; os 2 do Sul, só na leitura (item 8 do código único)', [(x['região'], x['desde']) for x in d] == [('Centro-Oeste', (2000, 10))] and
            [(x['região'], x['desde']) for x in s] == [('Centro-Oeste', (2000, 10)), ('Sul', (1969, 10)), ('Sul', (2006, 1))], (d, s))
    with open(os.path.join(RAIZ, B.CSV_DEGRAUS), encoding='utf-8') as f:
        linhas = {(r['regiao'], r['data']): ast.literal_eval(r['ajuste_por_mes']) for r in csv.DictReader(f)}
    confere('com os 12 ajustes de cada um, do D10', all(x['ajuste'] == linhas[(x['região'], '%d-%02d' % x['desde'])] for x in s))
    u = np.full((1, 4), 2.0)
    reg = np.array(['Sul', 'Centro-Oeste', 'Norte', 'Nordeste'], object)
    a = {k: v for k, v in linhas.items()}
    confere('no Sul, o vento como o autor publica, antes e depois das duas datas', all(B.vento_com_degraus(u, [x], reg)[0][0] == 2 for x in (date(1969, 9, 30), date(1969, 10, 1), date(2006, 1, 1), date(2025, 7, 5))))
    f = lambda dia: B.vento_com_degraus(u, [dia], reg, B.SO_LEITURA)[0]                                                    # noqa: E731
    confere('antes de qualquer degrau: igual', (f(date(1969, 9, 30)) == 2).all())
    confere('Sul desde 01/10/1969', abs(f(date(1969, 10, 1))[0] - 2 * math.exp(-a[('Sul', '1969-10')][10])) < 1e-12
            and (f(date(1969, 10, 1))[1:] == 2).all(), f(date(1969, 10, 1)))
    confere('Centro-Oeste desde 01/10/2000', (f(date(2000, 9, 30))[1], round(f(date(2000, 10, 1))[1], 12)) ==
            (2.0, round(2 * math.exp(-a[('Centro-Oeste', '2000-10')][10]), 12)))
    confere('no Sul os dois degraus se somam a partir de 2006', abs(f(date(2010, 7, 5))[0] - 2 * math.exp(
        -a[('Sul', '1969-10')][7] - a[('Sul', '2006-01')][7])) < 1e-12)
    confere('a entrada não muda', (u == 2).all())
    erro('região desconhecida: para', lambda: B.vento_com_degraus(u, [date(2010, 1, 1)], np.array(['Sul', 'X', 'Norte', None], object)), 'região')
    real = B.SHA_DEGRAUS
    try:
        B.SHA_DEGRAUS = '0' * 64
        erro('arquivo dos ajustes mudado: para', B.degraus, 'SHA-256')
    finally:
        B.SHA_DEGRAUS = real


def silencio(f):
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        return f()


def t_leitura():
    import programa_fase1_d39 as PG
    rg = regras()
    alt = np.random.default_rng(1).uniform(200, 900, (4, 5))
    reg = np.full((4, 5), 'Sul', object)
    reg[:, 3:] = 'Sudeste'
    pix = [(0, 0), (0, 2), (0, 4), (1, 3), (2, 1), (3, 4)]                       # A, B, C, A, B, A
    dias = [date(2010, 7, 5), date(2010, 7, 6)]
    ee = EE(rg, campos, CLASSE, antigas=lambda d: d.day == 6)
    r = B.ler_dias(pix, dias, B.FonteBR(ee, rg), alt, reg, rg)
    v = r['valores']
    li, co = np.array(pix).T
    perto = lambda x, y, t=0.01: np.allclose(x, y, atol=t, equal_nan=True)                                   # noqa: E731
    quer = {k: np.stack([campos(d)[k][li, co] for d in dias]) for k in B.AUTOR}
    confere('as 8 variáveis, um valor por dia e pixel', set(v) == {'pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto'}
            and all(x.shape == (2, 6) for x in v.values()), v.keys())
    confere('fora dos pixels B o do SAB_V1, nos B o do autor (iguais ao do autor até o passo do inteiro)',
            perto(v['pr'], quer['pr']) and perto(v['tasmax'], quer['Tmax']) and perto(v['tasmin'], quer['Tmin'])
            and perto(v['hurs'], quer['RH'], 0.2) and perto(v['rsds'], quer['Rs'], 0.08), v['pr'] - quer['pr'])
    confere('sem BR-DWGD (classes C e fora da máscara): vazio', np.isnan(np.stack([x[:, 2] for x in v.values()])).all()
            and not np.isnan(np.stack([x[:, [0, 1, 3, 4, 5]] for x in v.values()])).any())
    a = {(x['região'], x['desde']): x['ajuste'][7] for x in B.degraus(B.SO_LEITURA)}
    k = math.exp(-a[('Sul', (1969, 10))] - a[('Sul', (2006, 1))])
    u = np.round((quer['u2'] - B.AUTOR['u2'][1]) / B.AUTOR['u2'][0]) * B.AUTOR['u2'][0] + B.AUTOR['u2'][1]
    confere('o vento do Sul como publicado', perto(v['u2'][:, [0, 1, 3, 4, 5]], u[:, [0, 1, 3, 4, 5]], 1e-6), v['u2'] / u)
    w = r['leitura']
    confere('a versão com os ajustes ao lado, só no Sul', set(w) == {'u2', 'eto'} and perto(w['u2'][:, [0, 1, 4]], u[:, [0, 1, 4]] * k, 1e-6)
            and perto(w['u2'][:, [3, 5]], u[:, [3, 5]], 1e-6) and perto(w['eto'][:, [3, 5]], v['eto'][:, [3, 5]], 1e-9) and
            (np.abs(w['eto'] - v['eto'])[:, [0, 1, 4]] > 1e-4).all(), w['u2'] / u)
    do_co = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE), rg), alt, np.full((4, 5), 'Centro-Oeste', object), rg)
    kc = math.exp(-a[('Centro-Oeste', (2000, 10))])
    confere('o ajuste do Centro-Oeste fica, nos dois', perto(do_co['valores']['u2'][:, [0, 3]], u[:, [0, 3]] * kc, 1e-6) and np.array_equal(do_co['valores']['u2'], do_co['leitura']['u2'], equal_nan=True))
    lat = GR.centros(np.array(pix), rg)[0]
    pior = 0
    for t, d in enumerate(dias):
        e = GR.derivadas(v['tasmax'][t].astype(float), v['tasmin'][t].astype(float), v['hurs'][t].astype(float), v['u2'][t].astype(float),
                         v['rsds'][t].astype(float), lat, alt[li, co], d.timetuple().tm_yday)
        pior = max(pior, np.nanmax(np.abs(v['vpd'][t] - e[0])), np.nanmax(np.abs(v['eto'][t] - np.maximum(e[1], 0))))
    confere('déficit de pressão de vapor e ETo recalculados pela FAO-56, com o vento que é entregue', pior < 1e-4, pior)
    confere('a conferência deu igual nas 7 variáveis, só fora dos pixels B', [x['variável'] for x in r['conferência']] == list(B.AUTOR) and
            all((x['comparados'], x['diferentes']) == (6, 0) for x in r['conferência']) and not r['diferenças'], r['conferência'])
    confere('os valores do autor nos pixels B ficam guardados', set(r['autor_nos_B']) == set(B.AUTOR) | {'pixels'} and
            r['autor_nos_B']['pixels'] == [(0, 2), (2, 1)] and perto(r['autor_nos_B']['Tmax'], quer['Tmax'][:, [1, 4]]), r['autor_nos_B'])
    um = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE, um_byte=True), rg), alt, reg, rg)
    buracos = lambda d: {k: np.where(np.arange(20).reshape(4, 5) == 2, np.nan, x) for k, x in campos(d).items()}   # noqa: E731
    dois = B.ler_dias(pix, dias, B.FonteBR(EE(rg, buracos, CLASSE, um_byte=True), rg), alt, reg, rg)
    confere('sem a precipitação do autor, nenhuma variável do pixel vale (como no motor), nem dá diferença falsa',
            all(np.array_equal(um['valores'][q], v[q], equal_nan=True) for q in v) and not um['diferenças']
            and np.isnan(np.stack([x[:, 1] for x in dois['valores'].values()])).all() and not dois['diferenças']
            and all(x['pixels_B_sem_valor'] == 2 for x in dois['conferência']), dois['conferência'])
    real = B.GR.derivadas
    try:
        B.GR.derivadas = lambda *x: (real(*x)[0], real(*x)[1] - 3.9)
        x = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE), rg), alt, reg, rg)['valores']['eto']
    finally:
        B.GR.derivadas = real
    confere('evapotranspiração de referência negativa vai a 0', (v['eto'][:, [0, 1, 3, 4, 5]] < 3.9).any() and
            perto(x, np.maximum(v['eto'] - 3.9, 0), 1e-5), x)
    alem = lambda d: dict(campos(d), RH=np.where(CLASSE < 3, 100.4, np.nan))   # noqa: E731
    f = B.FonteBR(EE(rg, alem, CLASSE), rg).autor(dias[0])
    negativa = lambda d: dict(campos(d), RH=np.where(CLASSE < 3, -0.39, np.nan))   # noqa: E731
    g = B.FonteBR(EE(rg, negativa, CLASSE), rg).autor(dias[0])
    confere('umidade de 0 a 100%', np.nanmax(f['RH']) == 100.0 and np.nanmin(g['RH']) == 0.0,
            (np.nanmax(f['RH']), np.nanmin(g['RH'])))
    erro('duas imagens no mesmo dia: para', lambda: B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE, faltam=[(B.BRDWGD, dias[0], 2)]), rg),
                                                          alt, reg, rg), '2 imagens')
    # diferença acima e abaixo da tolerância, para os dois lados
    muda = lambda c, d, x: x + (0.02 if c == 'Rs' and d.day == 6 else 0.005) * (np.arange(20).reshape(4, 5) == 8)      # noqa: E731
    r = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE, muda=muda), rg), alt, reg, rg)
    x = r['diferenças']
    confere('acima de ±0,01: aparece com o dia, o pixel e os dois valores; abaixo, não', len(x) == 1 and x[0]['variável'] == 'Rs'
            and x[0]['dia'] == '2010-07-06' and (x[0]['linha'], x[0]['coluna']) == (1, 3) and abs(x[0]['diferença'] - 0.02) < 1e-6, x)
    muda = lambda c, d, x: x - (0.02 if c == 'ET' else 0) * (np.arange(20).reshape(4, 5) == 8)                    # noqa: E731
    menos = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE, muda=muda), rg), alt, reg, rg)
    confere('a diferença para menos também para', len(menos['diferenças']) == 2 and menos['diferenças'][0]['diferença'] < 0, menos['diferenças'])
    real = B.LISTA_MAXIMA
    try:
        B.LISTA_MAXIMA = 1
        menos = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE, muda=muda), rg), alt, reg, rg)
    finally:
        B.LISTA_MAXIMA = real
    confere('lista cortada: a contagem segue inteira', len(menos['diferenças']) == 1 and sum(c['diferentes'] for c in menos['conferência']) == 2)
    confere('a conferência é antes dos degraus do vento', not [y for y in x if y['variável'] == 'u2'])
    # um lado sem valor
    muda = lambda c, d, x: np.where((c == 'pr') & (np.arange(20).reshape(4, 5) == 0), np.nan, x)                 # noqa: E731
    r = B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE, muda=muda), rg), alt, reg, rg)
    c = {y['variável']: y for y in r['conferência']}
    confere('valor só de um lado: contado e vazio', c['pr']['só_no_autor'] == 2 and c['pr']['comparados'] == 4 and
            np.isnan(r['valores']['pr'][:, 0]).all() and not np.isnan(r['valores']['tasmax'][:, 0]).any(), c['pr'])
    # faltam imagens
    ee = EE(rg, campos, CLASSE, faltam=[(B.BRDWGD, dias[0])])
    r = B.ler_dias(pix, dias, B.FonteBR(ee, rg), alt, reg, rg)
    confere('dia sem imagem do autor: vazio nos dois, e contado', np.isnan(r['valores']['pr'][0]).all() and r['dias_sem_imagem'] ==
            {'SAB_V1': 0, 'BR-DWGD': 1} and all(c['só_no_SAB_V1'] == 0 for c in r['conferência']), r['dias_sem_imagem'])
    ee = EE(rg, campos, CLASSE)
    ee.afim[B.BRDWGD] = [0.1, 0, -74.0, 0, -0.1, 5.3]
    erro('grade do autor diferente: para', lambda: B.ler_dias(pix, dias, B.FonteBR(ee, rg), alt, reg, rg), 'grade')
    ee = EE(rg, campos, np.where(CLASSE == 1, 7, CLASSE))
    erro('classe desconhecida: para', lambda: B.ler_dias(pix, dias, B.FonteBR(ee, rg), alt, reg, rg), 'classe')
    erro('pixel sem altitude', lambda: B.ler_dias(pix, dias, B.FonteBR(EE(rg, campos, CLASSE), rg), np.full((4, 5), np.nan), reg, rg), 'altitude')

    # por partes, com o programa
    pasta = tempfile.mkdtemp(prefix='br_')
    try:
        per = [(date(2010, 12, 30), date(2010, 12, 31)), (date(2011, 1, 1), date(2011, 1, 2))]
        ee = EE(rg, campos, CLASSE)
        faz = lambda e, muda_=None: silencio(lambda: B.rodar(pix, B.FonteBR(e, rg), alt, reg, rg, pasta, PG.parte, PG.chave, per))   # noqa: E731
        r = faz(ee)
        n = len(ee.pedidos)
        confere('as partes juntas, na ordem dos dias', [d.isoformat() for d in r['dias']] == ['2010-12-30', '2010-12-31', '2011-01-01',
                                                                                              '2011-01-02']
                and r['leitura']['u2'].shape == r['valores']['pr'].shape == (4, 6) and perto(r['valores']['pr'][2], campos(date(2011, 1, 1))['pr'][li, co]), r['dias'])
        with open(os.path.join(pasta, PG.MANIFESTO), encoding='utf-8') as f:
            man = list(csv.DictReader(f))
        confere('cada parte no manifesto, com o SHA-256 (os valores do autor ficam nela)', [m['parte'] for m in man] ==
                ['P11 BR-DWGD quadro 2010-12-30 a 2010-12-31', 'P11 BR-DWGD quadro 2011-01-01 a 2011-01-02'] and all(len(m['sha256']) == 64 for m in man), man)
        guardado = PG.carrega(pasta, man[0]['parte'])
        confere('os valores lidos da coleção do autor estão na parte guardada', guardado['autor_nos_B']['Rs'].shape == (2, 2))
        ee2 = EE(rg, campos, CLASSE)
        faz(ee2)
        confere('na retomada nada é lido de novo', not ee2.pedidos and n > 0, ee2.pedidos)
        with open(os.path.join(pasta, 'CONFERENCIA_BRDWGD_quadro.csv'), encoding='utf-8') as f:
            tab = list(csv.DictReader(f))
        confere('a conferência sai num CSV, por variável', [t['variável'] for t in tab] == list(B.AUTOR) and
                all(t['comparados'] == '12' and t['diferentes'] == '0' for t in tab), tab)
        pix2 = pix[:4]
        muda = lambda c, d, x: x + (1.0 if c == 'Tmax' and d.year == 2011 else 0) * (np.arange(20).reshape(4, 5) == 0)   # noqa: E731
        ee3 = EE(rg, campos, CLASSE, muda=muda)
        erro('valor fora da tolerância: a rodada para', lambda: silencio(lambda: B.rodar(pix2, B.FonteBR(ee3, rg), alt, reg, rg, pasta, PG.parte,
             PG.chave, per)), '±0,01')
        with open(os.path.join(pasta, 'DIFERENCAS_BRDWGD_quadro.csv'), encoding='utf-8') as f:
            tab = list(csv.DictReader(f))
        confere('e mostra cada diferença num CSV', len(tab) == 2 and {t['dia'] for t in tab} == {'2011-01-01', '2011-01-02'}
                and tab[0]['variável'] == 'Tmax', tab)
        confere('todas as partes são conferidas antes de parar', len([i for i in ee3.pedidos if i.startswith(B.SAB_V1)]) == 4, ee3.pedidos)
        anos = B.anos()
        confere('sem dizer os períodos, os 65 anos de 1961 a 2025', len(anos) == 65 and anos[0] == (date(1961, 1, 1), date(1961, 12, 31))
                and anos[-1] == (date(2025, 12, 31).replace(month=1, day=1), date(2025, 12, 31)))
        erro('período fora de 1961–2025', lambda: B.rodar(pix, None, alt, reg, rg, pasta, PG.parte, PG.chave,
                                                          [(date(2026, 1, 1), date(2026, 1, 2))]), '1961')
    finally:
        shutil.rmtree(pasta)


if __name__ == '__main__':
    for t in (t_constantes, t_degraus, t_leitura):
        try:
            t()
        except Exception as e:  # noqa: BLE001
            import traceback
            FALHAS[0] += 1
            print('FALHOU (exceção) em', t.__name__, repr(e))
            traceback.print_exc()
    print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
    sys.exit(1 if FALHAS[0] else 0)
