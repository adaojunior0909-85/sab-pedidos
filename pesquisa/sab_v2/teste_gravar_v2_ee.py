"""Teste sintético do gravar_v2_ee.py (item (14) do "pode" de 21/12/2026 23:25:54 UTC). Escrito ANTES do código (regra 5).
Earth Engine e bucket de mentira: nada sai desta máquina, nada é gravado no Earth Engine. Um mês de 28 dias (fevereiro de
1961), com as 16 bandas, na grade inteira 452 × 391 e valores sorteados, montado pela montagem_v2.py.
Uso: cd / && python3 -I -B <caminho completo>/teste_gravar_v2_ee.py   (precisa de numpy e rasterio)"""
import ast
import copy
import datetime
import json
import multiprocessing
import os
import shutil
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
for p in filter(None, os.environ.get('BIBLIOTECAS_TESTE', '').split(os.pathsep)):     # onde estiver o rasterio
    sys.path.append(p)
if len(sys.argv) > 1:
    sys.path.append(sys.argv[1])

import numpy as np  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brdwgd_d39 import AVISO_DE_FONTES, AVISO_DO_SUL  # noqa: E402

import gravar_v2_ee as G  # noqa: E402
from decodificacao_v2 import TABELA, Imagem  # noqa: E402
from montagem_v2 import BANDAS_ERA5, BANDAS_GRADE, montar_mes  # noqa: E402

ok = falhas = 0


def confere(nome, cond):
    global ok, falhas
    ok, falhas = ok + bool(cond), falhas + (not cond)
    print('✅' if cond else '❌', nome)


def recusa(f, *a, contem='', **k):
    try:
        f(*a, **k)
    except G.ErroGravar as e:
        return contem.lower() in str(e).lower()
    except Exception as e:  # noqa: BLE001
        print('   outra exceção:', type(e).__name__, e)
    return False


FORMA = (391, 452)
RNG = np.random.default_rng(20261221)
TMP = tempfile.mkdtemp()
PIXEL = {'uint16': {'type': 'PixelType', 'precision': 'int', 'min': 0, 'max': 65535},
         'int16': {'type': 'PixelType', 'precision': 'int', 'min': -32768, 'max': 32767}}


class Expr:
    """Expressão de mentira: matrizes mascaradas por banda."""
    def __init__(self, ee, bandas=None, caminho=None):
        self.ee, self.b, self.caminho = ee, bandas, caminho

    def _bandas(self):
        return self.b if self.b is not None else self.ee.ativos[self.caminho]['pixels']

    def getInfo(self):
        self.ee.chamadas.append(('getInfo', self.caminho))
        if self.caminho not in self.ee.ativos:
            raise Exception('not found')
        return copy.deepcopy(self.ee.ativos[self.caminho]['info'])

    def geometry(self):
        return 'geometria'

    def select(self, nomes):
        nomes = [nomes] if isinstance(nomes, str) else list(nomes)
        b = self._bandas()
        return Expr(self.ee, {n: b[n] for n in nomes})

    def _um(self, f):
        return Expr(self.ee, {n: f(v) for n, v in self._bandas().items()})

    def _dois(self, o, f):
        return Expr(self.ee, {n: f(v, w) for (n, v), w in zip(self._bandas().items(), o._bandas().values())})

    def neq(self, o):
        return self._dois(o, lambda v, w: np.ma.array((v.data != w.data).astype('i4'),
                                                      mask=np.ma.getmaskarray(v) | np.ma.getmaskarray(w)))

    def mask(self):
        return self._um(lambda v: np.ma.array((~np.ma.getmaskarray(v)).astype('i4'), mask=False))

    def toInt32(self):
        return self._um(lambda v: v.astype('i4'))

    def unmask(self, x, sameFootprint=True):
        assert sameFootprint is False or x == 0
        return self._um(lambda v: np.ma.array(v.filled(x), mask=False))

    def Or(self, o):
        return self._dois(o, lambda v, w: np.ma.array(((v.data != 0) | (w.data != 0)).astype('i4'), mask=False))

    def addBands(self, o):
        return Expr(self.ee, {**self._bandas(), **o._bandas()})

    def reduce(self, _):
        return Expr(self.ee, {'max': np.ma.max(np.ma.stack(list(self._bandas().values())), axis=0)})


class ColecaoFalsa:
    def __init__(self, ee, itens):
        self.ee, self.itens = ee, itens

    def max(self):
        m = np.max([np.ma.max(e._bandas()['max']) for e in self.itens])

        class R:
            def reduceRegion(self, **k):
                class V:
                    def getInfo(self):
                        return {'max': int(m)}
                return V()
        return R()


class EE:
    """Earth Engine de mentira: guarda ativos, registra cada chamada e 'ingere' os GeoTIFF do bucket de mentira."""
    def __init__(self, balde, estraga=None, estado='COMPLETED', livres=(10000, 10**11)):
        self.ativos, self.colecoes, self.chamadas, self.balde = {}, set(), [], balde
        self.estraga, self.estado, self.livres = estraga, estado, livres
        ee = self

        class Data:
            def getAsset(self, c):
                ee.chamadas.append(('getAsset', c))
                if c in ee.colecoes:
                    return {'type': 'IMAGE_COLLECTION', 'name': c}
                if c in ee.ativos:
                    return {'type': 'IMAGE', 'name': c}
                raise Exception(f"Asset '{c}' does not exist or doesn't allow this operation.")

            def createAsset(self, v, c):
                ee.chamadas.append(('createAsset', c))
                ee.colecoes.add(c)

            def getAssetRootQuota(self, _r):
                ee.chamadas.append(('getAssetRootQuota', _r))
                return {'asset_count': {'usage': 50000 - ee.livres[0], 'limit': 50000},
                        'asset_size': {'usage': 268435456000 - ee.livres[1], 'limit': 268435456000}}

            def startIngestion(self, rid, m, allow_overwrite=False):
                ee.chamadas.append(('startIngestion', m['name'], allow_overwrite))
                json.dumps(m)
                if ee.estado == 'COMPLETED':
                    ee._ingere(m)
                return {'id': 'T1', 'name': 'operations/T1', 'started': 'OK'}

            def getTaskStatus(self, t):
                return [{'id': t, 'state': ee.estado, 'error_message': 'erro de mentira'}]

            def copyAsset(self, a, b, allowOverwrite=False):
                ee.chamadas.append(('copyAsset', a, b, allowOverwrite))
                x = copy.deepcopy(ee.ativos[a])
                x['info']['id'] = b
                if ee.estraga == 'copia':
                    n = next(iter(x['pixels']))
                    x['pixels'][n].data[0, 0] += 1
                ee.ativos[b] = x

            def deleteAsset(self, c):
                ee.chamadas.append(('deleteAsset', c))

            def computePixels(self, p):
                ee.chamadas.append(('computePixels',))
                g = p['grid']
                assert (g['dimensions']['height'], g['dimensions']['width']) == FORMA and g['crsCode'] == 'EPSG:4326'
                assert p['fileFormat'] == 'NUMPY_NDARRAY'
                b = p['expression']._bandas()
                a = np.zeros(FORMA, dtype=[(n, 'i4') for n in b])
                for n, v in b.items():
                    a[n] = v.filled(0)
                return a
        self.data = Data()

        class Red:
            @staticmethod
            def max():
                return 'max'
        self.Reducer = Red

        class IC:
            def __new__(cls, *a):
                raise AssertionError('não usado')

            @staticmethod
            def fromImages(x):
                return ColecaoFalsa(ee, list(x))
        self.ImageCollection = IC

    def Image(self, c):
        return Expr(self, caminho=c)

    def _ingere(self, m):
        import rasterio
        por_ts = {}
        for ts in m['tilesets']:
            (uri,) = ts['sources'][0]['uris']
            assert uri.startswith('gs://')
            with rasterio.open(self.balde[uri]) as r:
                assert r.crs.to_epsg() == 4326 and (r.height, r.width) == FORMA
                por_ts[ts['id']] = (r.read(), r.transform, r.dtypes[0])
        pix, bandas = {}, []
        for b in m['bands']:
            mat, t, tipo = por_ts[b['tilesetId']]
            v = mat[b['tilesetBandIndex']]
            (aus,) = b['missingData']['values']
            pix[b['id']] = np.ma.array(v, mask=v == aus)
            bandas.append({'id': b['id'], 'data_type': dict(PIXEL[tipo]), 'dimensions': [FORMA[1], FORMA[0]],
                           'crs': 'EPSG:4326', 'crs_transform': [t.a, t.b, t.c, t.d, t.e, t.f]})
        if self.estraga == 'pixel':
            alvo = pix[bandas[100]['id']]                  # [25/12/2026] o primeiro pixel COM dado (o fixo podia ser vazio)
            alvo.data[np.unravel_index(np.flatnonzero(~np.ma.getmaskarray(alvo).ravel())[0], alvo.shape)] += 1
        if self.estraga == 'grade':
            bandas[3]['crs_transform'][2] += 0.05

        if self.estraga == 'mascara':                      # o ausente reservado entra como dado, sem máscara
            pix = {n: np.ma.array(v.data, mask=False) for n, v in pix.items()}
        if self.estraga == 'tipo':
            bandas[0]['data_type'] = dict(PIXEL['int16'])

        def ms(s):
            return int(datetime.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp() * 1000)
        props = {**m['properties'], 'system:time_start': ms(m['startTime']), 'system:time_end': ms(m['endTime']),
                 'system:asset_size': 1}
        if self.estraga == 'propriedade':
            props['versao_19610201'] = 'outra'
        if self.estraga == 'data':
            props['system:time_end'] += 86400000
        self.ativos[m['name']] = {'info': {'type': 'Image', 'id': m['name'], 'bands': bandas, 'properties': props},
                                  'pixels': pix}

    def escritas(self):
        return [c for c in self.chamadas if c[0] in ('createAsset', 'startIngestion', 'copyAsset', 'deleteAsset')]


# [25/12/2026] valores sorteados dentro do fisicamente possível (a montagem passou a conferir): {banda: (menor, maior)}
FAIXA = {'pr': (1, 60), 'tasmax': (22, 35), 'tasmin': (10, 20), 'hurs': (20, 100), 'u2': (1, 10), 'rsds': (5, 30), 'vpd': (0.1, 1),
         'eto': (5, 10), 'mrros': (0, 0.9), 'mrrob': (1, 30), 'tsl': (10, 40), 'ts': (10, 50), 'evspsbl': (1, 4), 'tran': (0.1, 1),
         'sm05': (0.05, 0.5), 'sm100': (0.05, 0.5)}


def campos(bandas):
    def f(_d):
        out = {}
        for c in bandas:
            t = TABELA[c]
            lo, hi = FAIXA[c]
            base = RNG.integers(round(lo / t['escala']), round(hi / t['escala']), FORMA).astype('f8') * t['escala']
            base[RNG.random(FORMA) < 0.3] = np.nan
            out[c] = base
        if 'vpd' in out:                                              # [27/12/2026] a montagem confere: o da FAO-56 com as outras três
            es = [0.6108 * np.exp(17.27 * out[c] / (out[c] + 237.3)) for c in ('tasmax', 'tasmin')]
            out['vpd'] = sum(es) / 2 * (1 - out['hurs'] / 100)
        return out
    return f


try:
    pend = f'{TMP}/PONTOS_PENDENTES_1961.csv'
    open(pend, 'w').write('curto,latitude,longitude\n')
    img = montar_mes(1961, 2, campos(BANDAS_GRADE), campos(BANDAS_ERA5), lambda d: 'definitiva', 'V2.0', pend, FORMA, u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=np.ones(FORMA, bool), caminho_contagens=f'{TMP}/c.csv',
                     propria=lambda _d: {v: np.ones(FORMA, bool) for v in ('tasmax', 'tasmin', 'hurs', 'vpd')}, contagens={})    # valores sorteados
    balde = {}

    def enviar(local, objeto):
        uri = f'gs://balde-de-mentira/{objeto}'
        balde[uri] = f'{TMP}/balde_{os.path.basename(objeto)}'
        shutil.copy(local, balde[uri])
        return uri

    def autoriza(**k):
        d = {'destino': 'SAB_V2', 'anos': [1961, 2025], 'palavras': 'Pode gravar o SAB_V2 (teste)',
             'palavras_copia': 'Pode gravar a cópia (teste)', 'quando_utc': '2026-12-21T00:00:00Z', **k}
        cam = f'{TMP}/aut_{len(os.listdir(TMP))}.json'
        json.dump(d, open(cam, 'w'))
        return cam
    REAL, boa = G.AUTORIZACAO, autoriza()
    G.AUTORIZACAO = boa                                    # só no teste: no código, o caminho é fixo
    trab = f'{TMP}/trab'
    os.makedirs(trab)

    # GV-1: a trava. No arquivo do repositório ela está ligada, e ligada nada é escrito, mesmo com autorização.
    arv = ast.parse(open(G.__file__, encoding='utf-8').read())
    fixos = [n.value.value for n in arv.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'TRAVA_LIGADA']
    confere('GV-1a a trava está ligada no arquivo, uma vez só', fixos == [True] and G.TRAVA_LIGADA is True)
    ee = EE(balde)
    confere('GV-1b trava ligada: gravar_mes recusa antes de qualquer chamada',
            recusa(G.gravar_mes, ee, img, 'SAB_V2', enviar, trab, contem='trava') and not ee.chamadas and not balde)
    confere('GV-1c trava ligada: copiar_bk2 recusa antes de qualquer chamada',
            recusa(G.copiar_bk2, ee, img, contem='trava') and not ee.chamadas)
    confere('GV-1d não existe arquivo de autorização no repositório', REAL == os.path.join(AQUI, 'AUTORIZACAO_GRAVAR_SAB_V2.json')
            and not os.path.exists(REAL))
    escreve = {'createAsset', 'startIngestion', 'copyAsset', 'deleteAsset', 'renameAsset', 'updateAsset', 'setAssetAcl',
               'toAsset', 'startProcessing', 'setAssetProperties', 'upload_from_filename'}
    ruins = []
    for f in [n for n in ast.walk(arv) if isinstance(n, ast.FunctionDef)]:
        usa = {n.attr for n in ast.walk(f) if isinstance(n, ast.Attribute)} & escreve
        if usa:
            corpo = [x for x in f.body if not (isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant))]
            p = corpo[0]
            if not (isinstance(p, ast.Expr) and isinstance(p.value, ast.Call)
                    and getattr(p.value.func, 'id', '') == 'exigir_pode_gravar'):
                ruins.append((f.name, usa))
    confere(f'GV-1e toda função que escreve começa pela trava {ruins}', not ruins)
    confere('GV-1f o código não apaga nem sobrescreve', not {'deleteAsset', 'renameAsset', 'toAsset', 'updateAsset'}
            & {n.attr for n in ast.walk(arv) if isinstance(n, ast.Attribute)})

    # GV-2: com a trava desligada (só aqui, no teste), a autorização é conferida.
    G.TRAVA_LIGADA = False
    ee = EE(balde)
    for nome, cam in (('sem arquivo', f'{TMP}/nada.json'), ('palavras sem "pode gravar"', autoriza(palavras='Pode')),
                      ('frase que só cita o "pode gravar"', autoriza(palavras='Nada aqui é o meu "pode gravar" do V2')),
                      ('destino outro', autoriza(destino='ENSAIO')), ('ano fora', autoriza(anos=[1970, 2025])),
                      ('anos de 2026', autoriza(anos=[1961, 2026])), ('campo a mais', autoriza(extra=1)), ('data fora do formato', autoriza(quando_utc='ontem'))):
        G.AUTORIZACAO = cam
        confere(f'GV-2 autorização recusada: {nome}',
                recusa(G.gravar_mes, ee, img, 'SAB_V2', enviar, trab) and not ee.chamadas)
    G.AUTORIZACAO = boa
    confere('GV-2 nenhuma função aceita outro arquivo de autorização por parâmetro',
            not any('autorizacao' in a.arg.lower() for f in ast.walk(arv) if isinstance(f, ast.FunctionDef) for a in f.args.args))
    G.AUTORIZACAO = autoriza(palavras_copia='')
    confere('GV-2 cópia sem palavras próprias: recusada', recusa(G.copiar_bk2, ee, img, contem='bk-2') and not ee.chamadas)
    G.AUTORIZACAO = boa

    # GV-3: destino
    confere('GV-3a caminhos', G.caminho_destino('SAB_V2', 1961, 2) == 'projects/clima-492922/assets/SAB_V2/SAB_V2_1961_02'
            and G.caminho_copia(1961, 2) == 'projects/clima-492922/assets/SAB_BACKUP_1961_V2/SAB_V2_1961_02'
            and G.caminho_destino('ENSAIO', 1961, 2).startswith('projects/clima-492922/assets/SAB_SIM/'))
    confere('GV-3b 2026, 1960, mês 13 e destino estranho: recusados',
            all(recusa(G.caminho_destino, *a) for a in (('SAB_V2', 2026, 1), ('SAB_V2', 1960, 1), ('SAB_V2', 1961, 13),
                                                        ('SAB_V1', 1961, 1), ('SAB_V2', True, 1))))

    # GV-3c: a versão escrita exatamente "V2.0" (VR-1), em todos os dias [25/12/2026]
    def outra(valor, dias=None):
        dias = dias or [f'196102{d:02d}' for d in range(1, 29)]
        return type(img)(id=img.id, props={**img.props, **{f'versao_{d}': valor for d in dias}}, bandas=img.bandas)
    ee = EE(balde)
    confere('GV-3c versão diferente de "V2.0": recusada antes de qualquer chamada',
            all(recusa(G.gravar_mes, ee, outra(x), 'SAB_V2', enviar, trab, espera=0, contem='V2.0')
                for x in ('v2.0', 'V2', 'V1.9', 'V2.0 ', 'V2.1', 'sintetico', 2.0, None)) and not ee.chamadas and not os.listdir(trab))
    confere('GV-3d um dia só com outra versão: recusada',
            recusa(G.gravar_mes, ee, outra('v2.0', ['19610214']), 'SAB_V2', enviar, trab, espera=0, contem='V2.0') and not ee.chamadas)

    # GV-4: o caminho inteiro
    ee = EE(balde)
    r = G.gravar_mes(ee, img, 'SAB_V2', enviar, trab, espera=0)
    C = 'projects/clima-492922/assets/SAB_V2/SAB_V2_1961_02'
    g = ee.ativos[C]
    igual = all(np.array_equal(np.ma.getmaskarray(g['pixels'][n]), np.ma.getmaskarray(m))
                and np.array_equal(g['pixels'][n].compressed(), np.ma.asarray(m).compressed())
                for n, (_t, m) in img.bandas.items())
    confere('GV-4a 448 bandas gravadas, na ordem, iguais pixel a pixel e na máscara',
            [b['id'] for b in g['info']['bands']] == list(img.bandas) and len(img.bandas) == 448 and igual)
    confere('GV-4b datas da TS-1', (g['info']['properties']['system:time_start'], g['info']['properties']['system:time_end'])
            == (-281318400000, -278899200000))
    confere('GV-4c propriedades da mensal, sem tirar nem pôr',
            {k: v for k, v in g['info']['properties'].items() if not k.startswith('system:')} == img.props)
    confere('GV-4d só criou a coleção e uma ingestão, sem sobrescrever', ee.escritas() ==
            [('createAsset', 'projects/clima-492922/assets/SAB_V2'), ('startIngestion', C, False)])
    confere('GV-4e conferida pixel a pixel nos 28 dias', r['conferida'] and r['dias'] == 28
            and sum(c[0] == 'computePixels' for c in ee.chamadas) == 28)
    confere('GV-4f os GeoTIFF locais foram apagados', os.listdir(trab) == [])
    n = len(ee.escritas())
    confere('GV-4g mês que já existe: recusa, não sobrescreve',
            recusa(G.gravar_mes, ee, img, 'SAB_V2', enviar, trab, contem='já existe') and len(ee.escritas()) == n)

    # GV-5: a cópia BK-2
    r = G.copiar_bk2(ee, img)
    B = 'projects/clima-492922/assets/SAB_BACKUP_1961_V2/SAB_V2_1961_02'
    confere('GV-5a cópia feita e conferida', r['conferida'] and B in ee.ativos and ee.escritas()[-1] == ('copyAsset', C, B, False))
    confere('GV-5b cópia que já existe: recusa', recusa(G.copiar_bk2, ee, img, contem='já existe'))
    e2 = EE(balde, estraga='copia')
    G.gravar_mes(e2, img, 'SAB_V2', enviar, trab, espera=0)
    confere('GV-5c cópia diferente num pixel: erro', recusa(G.copiar_bk2, e2, img, contem='diferente'))
    e2 = EE(balde)
    confere('GV-5d cópia de mês que não existe: recusa sem escrever', recusa(G.copiar_bk2, e2, img) and not e2.escritas())
    e2 = EE(balde, estraga='pixel')
    recusa(G.gravar_mes, e2, img, 'SAB_V2', enviar, trab, espera=0)
    n = len(e2.escritas())
    confere('GV-5e mensal que não confere não é copiada', recusa(G.copiar_bk2, e2, img) and len(e2.escritas()) == n)

    # GV-6: falhas
    def caso_estragado(c):                                 # cada caso num processo, com pasta própria
        pasta = f'{trab}_{c[0]}'
        os.makedirs(pasta)
        return recusa(G.gravar_mes, EE(balde, estraga=c[0]), img, 'SAB_V2',
                      lambda local, objeto: enviar(local, f'{c[0]}_{os.path.basename(objeto)}'), pasta, espera=0, contem=c[1])
    casos = (('pixel', 'diferente'), ('mascara', 'diferente'), ('grade', 'grade'), ('tipo', 'gravada como'),
             ('propriedade', 'propriedades'), ('data', 'datas'))
    with multiprocessing.get_context('fork').Pool(min(4, os.cpu_count() or 1)) as pool:
        for (est, _), certo in zip(casos, pool.map(caso_estragado, casos, chunksize=1)):
            confere(f'GV-6 gravada com {est} trocado: erro', certo)
    confere('GV-6 ingestão que falha: erro com a mensagem', recusa(G.gravar_mes, EE(balde, estado='FAILED'), img, 'SAB_V2',
                                                                  enviar, trab, espera=0, contem='erro de mentira'))
    for livres in ((1, 10**11), (1000, 10**6)):
        e3 = EE(balde, livres=livres)
        confere(f'GV-6 cota curta {livres}: recusa sem escrever',
                recusa(G.gravar_mes, e3, img, 'SAB_V2', enviar, trab, espera=0, contem='cota') and not e3.escritas())
    confere('GV-6 endereço fora de gs://: recusa', recusa(G.gravar_mes, EE(balde), img, 'SAB_V2',
                                                          lambda a, b: 'https://x/' + b, trab, espera=0, contem='gs://'))

    com = Imagem(id=img.id, props=dict(img.props, aviso_u2=AVISO_DO_SUL), bandas=dict(img.bandas))
    confere('GV-7 o aviso do vento no Sul, com o texto certo, passa', G.preparar_mes(com, 'SAB_V2', tempfile.mkdtemp(dir=TMP))[0]['properties']['aviso_u2'] == AVISO_DO_SUL)
    com = Imagem(id=img.id, props=dict(img.props, aviso_fontes=AVISO_DE_FONTES), bandas=dict(img.bandas))
    confere('GV-7 o aviso das fontes misturadas, com o texto certo, passa', G.preparar_mes(com, 'SAB_V2', tempfile.mkdtemp(dir=TMP))[0]['properties']['aviso_fontes'] == AVISO_DE_FONTES)

    # GV-7: a imagem de entrada
    def muda(f):
        i = Imagem(id=img.id, props=dict(img.props), bandas=dict(img.bandas))
        f(i)
        return i
    n0 = next(iter(img.bandas))

    def reservado(i):
        t, m = i.bandas[n0]
        m = m.copy()
        m[0, 0] = np.ma.nomask
        m.mask[0, 0] = False
        m.data[0, 0] = TABELA[n0.split('_')[0]]['ausente']
        i.bandas[n0] = (t, m)
    casos = {'banda faltando': lambda i: i.bandas.pop(n0), 'id de diária': lambda i: setattr(i, 'id', 'SAB_V2_1961_02_01'),
             'forma errada': lambda i: i.bandas.__setitem__(n0, (i.bandas[n0][0], i.bandas[n0][1][:10])),
             'ausente reservado sem máscara': reservado,
             'propriedade a mais': lambda i: i.props.__setitem__('outra', 1),
             'aviso do vento com outro texto': lambda i: i.props.__setitem__('aviso_u2', 'outro'),
             'aviso das fontes misturadas com outro texto': lambda i: i.props.__setitem__('aviso_fontes', 'outro'),
             'fonte provisória': lambda i: i.props.__setitem__('fonte_19610203', 'provisoria_era5'),
             'sem sha256_pendentes': lambda i: i.props.pop('sha256_pendentes')}
    for nome, f in casos.items():
        e4 = EE(balde)
        confere(f'GV-7 {nome}: recusa sem escrever',
                recusa(G.gravar_mes, e4, muda(f), 'SAB_V2', enviar, trab, espera=0) and not e4.escritas())

    # GV-8: preparar sem gravar (vale com a trava ligada)
    G.TRAVA_LIGADA = True
    m, arqs = G.preparar_mes(img, 'SAB_V2', trab)
    confere('GV-8 preparar_mes: manifesto e GeoTIFF locais, sem Earth Engine, com a trava ligada',
            m['name'] == C and len(m['bands']) == 448 and len(arqs) == 2 and all(os.path.isfile(a['local']) for a in arqs)
            and m['startTime'] == '1961-02-01T00:00:00Z' and m['endTime'] == '1961-03-01T00:00:00Z'
            and all(b['pyramidingPolicy'] == 'MEAN' for b in m['bands']))
    print('   tamanho dos GeoTIFF do mês sintético:', [f"{a['tipo']} {os.path.getsize(a['local']) / 1e6:.1f} MB" for a in arqs])
finally:
    shutil.rmtree(TMP)
print(f'RESULTADO: {ok} OK, {falhas} falhas')
sys.exit(1 if falhas or not ok else 0)
