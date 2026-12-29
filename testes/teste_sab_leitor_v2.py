# [29/12/2026] Leitor do SAB_V2 (sab_leitor_v2.py) com dados inventados e um Earth Engine de mentira, que calcula de verdade um pixel.
# Passa pela colecao() do sab_pedido.py, para as regras da V2 serem as mesmas dos pedidos.
# Rodar: python3 testes/teste_sab_leitor_v2.py
import calendar
import datetime as dt
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
sys.path.insert(0, os.path.join(AQUI, '..', 'pesquisa', 'sab_v2'))
import sab_pedido as sp  # noqa: E402
from decodificacao_v2 import TABELA, CODIFICACAO, ErroDecodificacao  # noqa: E402

UTC = dt.timezone.utc


def ms(d):
    return int(dt.datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp() * 1000)


# ------------------------------------------------------------------------------------------------ o Earth Engine de mentira
class S(str):
    def equals(self, o): return str(self) == str(o)
    def slice(self, a, b=None): return S(self[a:b])
    def cat(self, o): return S(str(self) + str(o))
    def length(self): return len(self)


class N(int):
    def subtract(self, o): return N(self - o)


class F(float):
    def round(self): return N(round(float(self)))
    def subtract(self, o): return F(self - o)


class D:
    def __init__(self, x):
        if isinstance(x, D):
            self.d = x.d
        elif isinstance(x, str):
            self.d = dt.date.fromisoformat(x)
        else:
            self.d = dt.datetime.fromtimestamp(x / 1000, UTC).date()

    def format(self, f):
        return S(self.d.strftime(f.replace('YYYY', '%Y').replace('MM', '%m').replace('dd', '%d')))

    def advance(self, n, u):
        if u == 'day':
            return D(ms(self.d + dt.timedelta(days=n)))
        a, m = divmod(self.d.year * 12 + self.d.month - 1 + n, 12)
        return D(ms(dt.date(a, m + 1, min(self.d.day, calendar.monthrange(a, m + 1)[1]))))

    def difference(self, o, u):
        assert u == 'day'
        return F((self.d - o.d).days)

    def millis(self): return ms(self.d)
    def get(self, u): return N({'month': self.d.month, 'year': self.d.year}[u])


class L(list):
    def getInfo(self): return list(self)
    def map(self, f): return L(f(x) for x in self)
    def contains(self, x): return x in list(self)
    def get(self, i): return self[i]

    def flatten(self):
        out = L()
        for x in self:
            out.extend(x.flatten() if isinstance(x, L) else [x])
        return out

    @staticmethod
    def sequence(a, b=None, step=1, count=None):
        assert not any(isinstance(x, float) for x in (a, b, step, count)), 'o Earth Engine pede inteiro na sequência'
        return L(range(int(a), int(a) + int(count), step) if b is None else range(int(a), int(b) + 1, step))


class Img:
    """um pixel: {banda: número ou None (mascarado)} e as propriedades"""
    def __init__(self, x=None, bandas=None, props=None, tipos=None):
        if isinstance(x, str):                       # ee.Image('pasta/coleção/nome')
            col, nome = x.rsplit('/', 1)
            x = next(i for i in COLECOES[col] if i.props['system:index'] == nome)
        self.tipos = dict(tipos or {})
        if isinstance(x, Img):
            self.tipos = x.tipos
            bandas, props = x.bandas, x.props
        elif x is not None:
            bandas = {'constant': float(x)}
        self.bandas, self.props = dict(bandas or {}), dict(props or {})

    def _novo(self, bandas): return Img(bandas=bandas, props=self.props)

    def getInfo(self):
        faixa = {'int16': (-32768, 32767), 'uint16': (0, 65535)}
        return {'id': f"{lv.COLECAO}/{self.props['system:index']}", 'properties': dict(self.props),
                'bands': [{'id': n, 'data_type': {'type': 'PixelType', 'precision': 'int', 'min': faixa[self.tipos[n]][0],
                                                  'max': faixa[self.tipos[n]][1]}} for n in self.bandas]}
    def bandNames(self): return L(self.bandas)
    def propertyNames(self): return L(self.props)
    def get(self, n): return self.props.get(str(n))
    def date(self): return D(self.props['system:time_start'])

    def set(self, *a):
        novo = a[0] if len(a) == 1 else dict(zip(a[::2], a[1::2]))
        return Img(bandas=self.bandas, props={**self.props, **{str(k): v for k, v in novo.items()}})

    def select(self, a, b=None):
        a = [a] if isinstance(a, str) else list(a)
        b = a if b is None else ([b] if isinstance(b, str) else list(b))
        if str(a[0]) == 'precipitation_mm':          # o ramo das bandas antigas da V1: no Earth Engine o If não o executa
            return self._novo({})
        falta = [n for n in a if str(n) not in self.bandas]
        assert not falta, f'banda que não existe: {falta}'
        return self._novo({str(y): self.bandas[str(x)] for x, y in zip(a, b)})

    def rename(self, *n):
        n = list(n[0]) if len(n) == 1 and isinstance(n[0], (list, tuple)) else list(n)
        assert len(n) == len(self.bandas)
        return self._novo(dict(zip(map(str, n), self.bandas.values())))

    def _op(self, o, f):
        def um(x):
            if isinstance(o, Img):
                assert len(o.bandas) == 1
                return None if x is None or next(iter(o.bandas.values())) is None else f(x, next(iter(o.bandas.values())))
            return None if x is None else f(x, o)
        return self._novo({n: um(x) for n, x in self.bandas.items()})

    def multiply(self, o): return self._op(o, lambda x, y: x * y)
    def add(self, o): return self._op(o, lambda x, y: x + y)
    def subtract(self, o): return self._op(o, lambda x, y: x - y)
    def min(self, o): return self._op(o, min)
    def max(self, o): return self._op(o, max)
    def neq(self, o): return self._op(o, lambda x, y: float(x != y))
    def gte(self, o): return self._op(o, lambda x, y: float(x >= y))
    def toFloat(self): return self

    def updateMask(self, m):
        v = next(iter(m.bandas.values()))
        return self._novo({n: (x if v else None) for n, x in self.bandas.items()})

    def addBands(self, outra, nomes=None, sobrescrever=False):
        repetidas = set(self.bandas) & set(outra.bandas)
        assert sobrescrever or not repetidas, f'banda repetida: {repetidas}'
        return self._novo({**self.bandas, **outra.bandas})

    @staticmethod
    def cat(lista):
        bandas = {}
        for i in lista:
            assert not set(bandas) & set(i.bandas)
            bandas.update(i.bandas)
        return Img(bandas=bandas)


class Col:
    def __init__(self, x): self.imgs = list(COLECOES[x]) if isinstance(x, str) else list(x.imgs if isinstance(x, Col) else x)
    def map(self, f): return Col([f(i) for i in self.imgs])
    def filter(self, f): return Col([i for i in self.imgs if f(i)])
    def filterBounds(self, g): return self
    def merge(self, o): return Col(self.imgs + o.imgs)
    def filterDate(self, a, b): return Col([i for i in self.imgs if D(a).millis() <= i.get('system:time_start') < D(b).millis()])
    def sort(self, p): return Col(sorted(self.imgs, key=lambda i: i.get(p)))
    def size(self): return len(self.imgs)
    def toList(self, n): return L(self.imgs[:n])
    def aggregate_array(self, p): return L(i.get(p) for i in self.imgs if i.get(p) is not None)

    @staticmethod
    def fromImages(lista): return Col(list(lista))


class Filtro:
    @staticmethod
    def eq(p, v): return lambda i: i.get(p) == v
    @staticmethod
    def inList(p, v): return lambda i: i.get(p) in list(v)
    @staticmethod
    def Not(f): return lambda i: not f(i)


class Algoritmos:
    @staticmethod
    def If(c, a, b): return a if c else b


class EE:
    Image, ImageCollection, List, Filter, Algorithms, Date, String = Img, Col, L, Filtro, Algoritmos, D, S


class Geo:
    def bounds(self): return self


sp._ee = lambda: EE
sp._correcao_mes = lambda m: Img(bandas={'c_rsup': 2.0, 'c_rsub': 2.0, 'c_ssur': 2.0, 'c_swat': 2.0, 'teto_ssur': 1e9, 'teto_swat': 1e9})
sp.area_tem_pixels_bc = lambda g: True            # a área tem pixel a corrigir: o V2 não pode passar pela correção
sp.corrigir_pixels_b = lambda im: im.addBands(im.select('pr_mm').multiply(100), None, True)
sp._radiacao_topo = lambda d: Img(bandas={'ra': 40.0})

import sab_leitor_v2 as lv  # noqa: E402


# ------------------------------------------------------------------------------------------------ valores inventados
def fisico(k):
    """valores do dia k (0, 1, 2...), em unidade física"""
    return {'pr': 10.0 + k, 'mrros': 2.0, 'mrrob': 1.5, 'tasmax': 30.0 + k / 10, 'tasmin': 18.0, 'tsl': 24.0, 'ts': 26.0,
            'hurs': 70.0, 'u2': 2.0, 'rsds': 20.0, 'vpd': 1.25, 'eto': 4.0, 'evspsbl': 4.5, 'tran': 4.2, 'sm05': 0.25,
            'sm100': 0.3}


def bruto(c, v):
    t = TABELA[c]
    return t['ausente'] if v is None else round((v - t['desloc']) / t['escala'])


def codificacao():
    return {'codificacao': CODIFICACAO, **{f'{q}_{c}': t[k] for c, t in TABELA.items()
                                           for q, k in (('escala', 'escala'), ('desloc', 'desloc'), ('units', 'units'))}}


def mensal(ano, mes, base=0, ausente=()):
    bandas, props = {}, {'system:time_start': ms(dt.date(ano, mes, 1)), 'system:index': f'SAB_V2_{ano}_{mes:02d}'}
    for dia in range(1, calendar.monthrange(ano, mes)[1] + 1):
        suf = f'{ano}{mes:02d}{dia:02d}'
        for c, v in fisico(base + dia - 1).items():
            bandas[f'{c}_{suf}'] = bruto(c, None if (suf, c) in ausente else v)
        props.update({f'versao_{suf}': 'V2.0', f'fonte_{suf}': 'definitiva'})
    return Img(bandas=bandas, props={**props, **codificacao()}, tipos={n: TABELA[n.split('_')[0]]['tipo'] for n in bandas})


def diaria(d, fonte, k):
    suf = d.strftime('%Y%m%d')
    return Img(bandas={f'{c}_{suf}': bruto(c, v) for c, v in fisico(k).items()},
               props={'system:time_start': ms(d), 'system:index': d.strftime('SAB_V2_%Y_%m_%d'), 'versao': 'V2.0', 'fonte': fonte,
                      **codificacao()}, tipos={f'{c}_{suf}': TABELA[c]['tipo'] for c in TABELA})


COLECOES = {lv.COLECAO: [
    mensal(2026, 1, ausente={('20260102', 'rsds'), ('20260103', 'pr')}),
    diaria(dt.date(2026, 1, 31), 'provisoria_era5', 500),          # sobra de um mês já juntado: a mensal vale
    diaria(dt.date(2026, 2, 1), 'provisoria_era5', 100),
    diaria(dt.date(2026, 2, 2), 'provisoria_gfs', 101),
]}

falhas = []


def confere(nome, veio, esperado):
    ok = (abs(veio - esperado) < 1e-6) if isinstance(esperado, float) and veio is not None else veio == esperado
    print(('ok   ' if ok else 'FALHA'), nome, '' if ok else f'veio {veio!r}, esperado {esperado!r}')
    if not ok:
        falhas.append(nome)


col = lv.colecao_v2(Geo(), '2026-01-01', '2026-03-01')
dias = {i.date().d.isoformat(): i for i in col.imgs}
confere('um dia por data, sem repetir o mês juntado', (col.size(), len(dias)), (33, 33))
confere('em ordem de data', [i.date().d for i in col.imgs] == sorted(i.date().d for i in col.imgs), True)

a = dias['2026-01-01'].bandas
confere('precipitação decodificada', a['pr_mm'], 10.0)
confere('escoamento superficial (deslocamento −10) e sem correção da V1', a['runoff_sup_mm'], 2.0)
confere('escoamento subsuperficial', a['runoff_sub_mm'], 1.5)
confere('escoamento total = superficial + subsuperficial', a['runoff_total_mm'], 3.5)
confere('precipitação não escoada', a['chuva_efetiva'], 8.0)
confere('amplitude', a['amplitude_diaria'], 12.0)
confere('ETr limitada à ETo, como nos pedidos', a['et_real'], 4.0)
confere('transpiração como gravada (E-1)', a['transpiracao_mm'], 4.2)
confere('déficit', a['deficit_diario'], 0.0)
confere('umidade do solo 0 a 5 cm', a['soil_moisture_0_5cm_m3_m3'], 0.25)
confere('as 20 variáveis têm banda', sorted(v[2] for v in lv.VARIAVEIS_V2 if v[2] not in a), [])
confere('são 20 variáveis', len(lv.VARIAVEIS_V2), 20)
confere('nomes das colunas do padrão', [v[1] for v in lv.VARIAVEIS_V2][:5],
        ['Precipitacao_mm', 'Precipitacao_Nao_Escoada_mm', 'Escoamento_Superficial_mm', 'Escoamento_Subsuperficial_mm',
         'Escoamento_Total_mm'])

confere('radiação ausente fica vazia', dias['2026-01-02'].bandas['rs'], None)
p = dias['2026-01-03'].bandas
confere('precipitação ausente fica vazia', (p['pr_mm'], p['chuva_efetiva']), (None, None))
confere('o total de escoamento não depende da precipitação', p['runoff_total_mm'], 3.5)

confere('dia 31/01 vem da mensal', dias['2026-01-31'].bandas['pr_mm'], 40.0)
confere('tipo do dado vai em versao (como o sab_pedido lê)',
        [dias[d].get('versao') for d in ('2026-01-31', '2026-02-01', '2026-02-02')],
        ['definitiva', 'provisoria_era5', 'provisoria_gfs'])
confere('versão do algoritmo', sorted({i.get('versao_algoritmo') for i in col.imgs}), ['V2.0'])
confere('diária decodificada', dias['2026-02-02'].bandas['pr_mm'], 111.0)

meio = lv.colecao_v2(Geo(), '2026-01-30', '2026-02-02')
confere('período no meio do mês (fim de fora)', [i.date().d.isoformat() for i in meio.imgs],
        ['2026-01-30', '2026-01-31', '2026-02-01'])

confere('o total de escoamento soma no mensal', 'runoff_total_mm' in sp.BANDAS_SOMA_V2, True)
confere('o pedido da V1 segue com as 19 variáveis de antes', len(sp.VARIAVEIS), 19)

# a codificação é conferida contra a TABELA antes de decodificar (contrato de 14/12, itens 2, 3 e 5)
def recusa(nome, estraga):
    boas = COLECOES[lv.COLECAO]
    img = diaria(dt.date(2026, 3, 1), 'provisoria_era5', 1)
    estraga(img)
    COLECOES[lv.COLECAO] = [img]
    try:
        lv.colecao_v2(Geo(), '2026-03-01', '2026-03-02')
        confere(nome, 'aceitou', 'recusou')
    except ErroDecodificacao:
        confere(nome, 'recusou', 'recusou')
    finally:
        COLECOES[lv.COLECAO] = boas


recusa('escala diferente da TABELA', lambda i: i.props.update(escala_pr=0.05))
recusa('propriedade de deslocamento faltando', lambda i: i.props.pop('desloc_mrros'))
recusa('codificação de outro tipo', lambda i: i.props.update(codificacao='outra'))
recusa('banda com tipo trocado', lambda i: i.tipos.update(pr_20260301='int16'))
recusa('imagem já decodificada', lambda i: i.props.update(decodificada=True))
confere('período sem imagem nenhuma', lv.colecao_v2(Geo(), '2027-05-01', '2027-06-01').size(), 0)

print(f'\n{len(falhas)} falha(s)')
sys.exit(1 if falhas else 0)
