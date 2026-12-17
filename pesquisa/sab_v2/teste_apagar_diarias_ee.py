# [17/12/2026] Teste sintético das conferências antes de apagar as diárias do SAB_V2 e do apagar, pela AD-1.
# Escrito ANTES do código (regra 5). SEM Earth Engine de verdade: um "ee" de mentira em Python, com matrizes pequenas,
# faz as contas pixel a pixel e registra cada chamada. Sem rede, sem gravar nada fora da memória.
# Rodar: python3 pesquisa/sab_v2/teste_apagar_diarias_ee.py
#
# Fontes (registro/SAB_V2_DECISOES.md, topo):
#  - 16/12 ~17h39 (commit 0c716ea6), AD-1: as diárias SAB_V2_AAAA_MM_DD de um mês saem da coleção SAB_V2 logo depois
#    de a mensal SAB_V2_AAAA_MM ser gravada e conferida, e só depois de (i) a cópia BK-2 em SAB_BACKUP_AAAA_V2
#    conferida (mesmos nomes, bandas, propriedades e inteiros) e (ii) a mensal decodificada e comparada pixel a pixel
#    com as diárias (inteiros e máscara iguais nas 16 bandas de todos os dias); o código só apaga as SAB_V2_AAAA_MM_DD
#    do mês juntado e recusa o SAB_V1 e os SAB_BACKUP_*; cada execução pede "pode" próprio (regra 3).
#  - 16/12 ~16h25 (commit 2350d8cb): CL-1 (coleção SAB_V2), BK-2 (SAB_BACKUP_AAAA_V2, mesmos nomes), TS-1 (datas),
#    SX-1 (system:*); pesquisa/sab_v2/juntar_mes_ee.py (commit c2f09d6d) e juntar_mes_v2.py (commit 7625ca41).
#
# INTERFACE esperada (pesquisa/sab_v2/apagar_diarias_ee.py):
#    ErroApagar(Exception)                                   toda recusa
#    conferir_backup_ee(ee, ano, mes)    -> dict de resumo  (i) da AD-1
#    conferir_mensal_ee(ee, ano, mes)    -> dict de resumo  (ii) da AD-1
#    lista_para_apagar(ano, mes)         -> [caminhos]      só as diárias do mês, na coleção SAB_V2
#    frase_de_confirmacao(ano, mes)      -> texto           que quem chama tem de repetir para apagar
#    apagar_diarias_ee(ee, ano, mes, confirmacao) -> [caminhos apagados]
#        refaz (i) e (ii) na hora, só então apaga as diárias, uma a uma; nunca a mensal nem o backup.
import calendar
import copy
import datetime
import os
import re
import sys
import traceback

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from decodificacao_v2 import TABELA, CODIFICACAO  # noqa: E402

CURTOS = list(TABELA)
RAIZ = 'projects/clima-492922/assets'
COL = f'{RAIZ}/SAB_V2'
FORMA = (3, 4)
GRADE = {'dimensions': [452, 391], 'crs': 'EPSG:4326',
         'crs_transform': [0.09999847412109375, 0, -74.0, 0, -0.09999847412109375, 5.300001621246338]}
PIXEL = {'uint16': {'type': 'PixelType', 'precision': 'int', 'min': 0, 'max': 65535},
         'int16': {'type': 'PixelType', 'precision': 'int', 'min': -32768, 'max': 32767}}

ok = falhas = 0


def confere(cond, msg):
    global ok, falhas
    if cond:
        ok += 1
    else:
        falhas += 1
        print('FALHA:', msg)


def ms(d):
    return int(datetime.datetime(d.year, d.month, d.day, tzinfo=datetime.timezone.utc).timestamp() * 1000)


def p_diaria(a, m, d):
    return f'{COL}/SAB_V2_{a:04d}_{m:02d}_{d:02d}'


def p_backup(a, m, d):
    return f'{RAIZ}/SAB_BACKUP_{a:04d}_V2/SAB_V2_{a:04d}_{m:02d}_{d:02d}'


def p_mensal(a, m):
    return f'{COL}/SAB_V2_{a:04d}_{m:02d}'


# ---------------------------------------------------------------- ee de mentira
class Reg:
    def __init__(self):
        self.apagados, self.proibidos, self.reduce_region = [], [], []


class FImg:
    """Imagem de mentira: bandas = lista de (nome, MaskedArray); as contas seguem o Earth Engine (neq mascara onde
    qualquer lado está mascarado; unmask preenche; mask() devolve 1 onde há dado)."""

    def __init__(self, ee, bandas=None, caminho=None):
        self.ee, self._b, self.caminho = ee, bandas, caminho

    def _bandas(self):
        if self._b is not None:
            return self._b
        a = self.ee.ativos.get(self.caminho)
        if a is None:
            raise Exception(f"Image.load: Image asset '{self.caminho}' not found.")
        return [(n, a['dados'][n]) for n in [b['id'] for b in a['info']['bands']]]

    def getInfo(self):
        if self.caminho is None:
            raise Exception('getInfo de expressão não é usado no teste')
        a = self.ee.ativos.get(self.caminho)
        if a is None:
            raise Exception(f"Image.load: Image asset '{self.caminho}' not found.")
        return copy.deepcopy(a['info'])

    def select(self, nomes):
        b = dict(self._bandas())
        for n in nomes:
            if n not in b:
                raise Exception(f'Image.select: band {n!r} not found')
        return FImg(self.ee, [(n, b[n]) for n in nomes])

    def _par(self, outra, f):
        x, y = self._bandas(), outra._bandas()
        if len(x) != len(y):
            raise Exception('número de bandas diferente')
        return FImg(self.ee, [(nx, f(vx, vy)) for (nx, vx), (_, vy) in zip(x, y)])

    def neq(self, outra):
        def f(a, b):
            m = np.ma.getmaskarray(a) | np.ma.getmaskarray(b)
            return np.ma.MaskedArray((np.ma.getdata(a).astype(np.int64) != np.ma.getdata(b).astype(np.int64))
                                     .astype(np.int64), mask=m)
        return self._par(outra, f)

    def Or(self, outra):
        def f(a, b):
            m = np.ma.getmaskarray(a) | np.ma.getmaskarray(b)
            return np.ma.MaskedArray(((np.ma.getdata(a) != 0) | (np.ma.getdata(b) != 0)).astype(np.int64), mask=m)
        return self._par(outra, f)

    def unmask(self, valor=0):
        return FImg(self.ee, [(n, np.ma.MaskedArray(np.ma.filled(v, valor).astype(np.int64),
                                                    mask=np.zeros(v.shape, bool))) for n, v in self._bandas()])

    def mask(self):
        return FImg(self.ee, [(n, np.ma.MaskedArray((~np.ma.getmaskarray(v)).astype(np.int64),
                                                    mask=np.zeros(v.shape, bool))) for n, v in self._bandas()])

    def reduce(self, redutor):
        assert redutor == 'max'
        pilha = np.ma.stack([v for _, v in self._bandas()])
        return FImg(self.ee, [('max', pilha.max(axis=0))])

    def geometry(self):
        return ('geometria', self.caminho)

    def reduceRegion(self, reducer=None, geometry=None, crs=None, crsTransform=None, maxPixels=None,
                     bestEffort=None, scale=None, **k):
        assert reducer == 'max'
        self.ee.reg.reduce_region.append(dict(crs=crs, crsTransform=crsTransform, maxPixels=maxPixels,
                                              bestEffort=bestEffort, scale=scale))
        if self.ee.nulo_no_reduce:
            return FDict({n: None for n, _ in self._bandas()})
        out = {}
        for n, v in self._bandas():
            out[n] = None if np.ma.getmaskarray(v).all() else int(v.max())
        return FDict(out)

    def addBands(self, *a):
        self.ee.reg.proibidos.append('addBands')
        raise Exception('addBands não deve ser usado')


class FDict:
    def __init__(self, d):
        self.d = d

    def getInfo(self):
        return dict(self.d)


class FColl:
    def __init__(self, ee, imgs):
        self.ee, self.imgs = ee, list(imgs)

    def max(self):
        nomes = [n for n, _ in self.imgs[0]._bandas()]
        out = []
        for i, n in enumerate(nomes):
            out.append((n, np.ma.stack([img._bandas()[i][1] for img in self.imgs]).max(axis=0)))
        return FImg(self.ee, out)


class FakeEE:
    def __init__(self, ativos, falha_apagar_em=None):
        self.ativos, self.reg, self.nulo_no_reduce = ativos, Reg(), False
        ee = self

        class _Image:
            def __new__(cls, x=None, *a, **k):
                if isinstance(x, str):
                    return FImg(ee, None, x)
                raise Exception('ee.Image só com o id de um ativo no teste')

        class _IC:
            @staticmethod
            def fromImages(lista):
                return FColl(ee, lista)

        class _Reducer:
            @staticmethod
            def max():
                return 'max'

        def proibido(nome):
            def f(*a, **k):
                ee.reg.proibidos.append(nome)
                raise Exception(f'{nome} chamado no teste')
            return f

        class _Data:
            @staticmethod
            def deleteAsset(caminho):
                if falha_apagar_em is not None and len(ee.reg.apagados) == falha_apagar_em:
                    raise Exception('falha simulada ao apagar')
                ee.reg.apagados.append(caminho)
                ee.ativos.pop(caminho, None)
            copyAsset = staticmethod(proibido('data.copyAsset'))
            renameAsset = staticmethod(proibido('data.renameAsset'))
            createAsset = staticmethod(proibido('data.createAsset'))
            setAssetProperties = staticmethod(proibido('data.setAssetProperties'))

        class _Exp:
            class image:
                toAsset = staticmethod(proibido('Export.image.toAsset'))
                toDrive = staticmethod(proibido('Export.image.toDrive'))

        class _Batch:
            Export = _Exp

        self.Image, self.ImageCollection, self.Reducer, self.data = _Image, _IC, _Reducer, _Data
        self.batch, self.Export = _Batch, _Exp


# ---------------------------------------------------------------- ativos de mentira
def gera_mes(a, m, semente=1):
    """Diárias, backup e mensal coerentes (o que a juntar_mes_ee.py montaria)."""
    rnd = np.random.default_rng(semente)
    n = calendar.monthrange(a, m)[1]
    ativos, nomes_mes, dados_mes, bandas_mes = {}, [], {}, []
    props_m = {'codificacao': CODIFICACAO, 'sha256_pendentes': 'a' * 64,
               'system:time_start': ms(datetime.date(a, m, 1)),
               'system:time_end': ms(datetime.date(a + (m == 12), m % 12 + 1, 1)),
               'system:index': f'SAB_V2_{a:04d}_{m:02d}', 'system:asset_size': 999, 'system:version': 7}
    for c in CURTOS:
        props_m[f'escala_{c}'], props_m[f'desloc_{c}'], props_m[f'units_{c}'] = \
            TABELA[c]['escala'], TABELA[c]['desloc'], TABELA[c]['units']
    for d in range(1, n + 1):
        data = f'{a:04d}{m:02d}{d:02d}'
        dia = datetime.date(a, m, d)
        props = {'codificacao': CODIFICACAO, 'fonte': 'definitiva', 'versao': f'v_{d % 3}',
                 'system:time_start': ms(dia), 'system:time_end': ms(dia + datetime.timedelta(days=1)),
                 'system:index': f'SAB_V2_{a:04d}_{m:02d}_{d:02d}', 'system:asset_size': 123, 'system:version': 1}
        for c in CURTOS:
            props[f'escala_{c}'], props[f'desloc_{c}'], props[f'units_{c}'] = \
                TABELA[c]['escala'], TABELA[c]['desloc'], TABELA[c]['units']
        bandas, dados = [], {}
        for c in CURTOS:
            t = TABELA[c]['tipo']
            lim = np.iinfo(t)
            v = rnd.integers(lim.min, int(lim.max) + 1, size=FORMA).astype(t)
            mascara = rnd.random(FORMA) < 0.2
            nome = f'{c}_{data}'
            dados[nome] = np.ma.MaskedArray(v, mask=mascara)
            bandas.append(dict(id=nome, data_type=dict(PIXEL[t]), **copy.deepcopy(GRADE)))
            nomes_mes.append(nome)
            dados_mes[nome] = np.ma.MaskedArray(v.copy(), mask=mascara.copy())
            bandas_mes.append(dict(id=nome, data_type=dict(PIXEL[t]), **copy.deepcopy(GRADE)))
        props_m[f'fonte_{data}'] = 'definitiva'
        props_m[f'versao_{data}'] = f'v_{d % 3}'
        info = {'type': 'Image', 'id': p_diaria(a, m, d), 'bands': bandas, 'properties': props}
        ativos[p_diaria(a, m, d)] = {'info': info, 'dados': dados}
        info_b = copy.deepcopy(info)
        info_b['id'] = p_backup(a, m, d)
        info_b['properties']['system:version'] = 99                     # a cópia tem outra versão: ignorada
        info_b['properties']['system:asset_size'] = 124
        ativos[p_backup(a, m, d)] = {'info': info_b, 'dados': copy.deepcopy(dados)}
    ativos[p_mensal(a, m)] = {'info': {'type': 'Image', 'id': p_mensal(a, m), 'bands': bandas_mes,
                                       'properties': props_m}, 'dados': dados_mes}
    return ativos


try:
    import apagar_diarias_ee as ad
except Exception:  # noqa: BLE001
    traceback.print_exc()
    print('FALHA: não foi possível importar apagar_diarias_ee')
    print('RESULTADO: FALHOU (0 OK, 1 FALHA)')
    sys.exit(1)


def bloco(nome, fn):
    global falhas
    try:
        fn()
    except Exception:  # noqa: BLE001
        falhas += 1
        print(f'FALHA: bloco {nome} interrompido por erro')
        traceback.print_exc()


def tenta(f, *a, **k):
    try:
        return f(*a, **k), None
    except Exception as e:  # noqa: BLE001
        return None, e


def recusa(nome, ee, f, *a):
    _, e = tenta(f, ee, *a)
    confere(isinstance(e, ad.ErroApagar), f'{nome}: esperado ErroApagar, veio {type(e).__name__ if e else "sem erro"}: {e}')
    confere(not ee.reg.apagados, f'{nome}: apagou {ee.reg.apagados[:2]}')
    confere(not ee.reg.proibidos, f'{nome}: chamou {ee.reg.proibidos}')


A, M = 2001, 1
N = 31


# 1. Lista e frase de confirmação.
def b1():
    lista = ad.lista_para_apagar(A, M)
    confere(lista == [p_diaria(A, M, d) for d in range(1, N + 1)], 'lista_para_apagar = as 31 diárias, em ordem')
    confere(all(re.fullmatch(rf'{re.escape(COL)}/SAB_V2_2001_01_\d\d', x) for x in lista), 'só SAB_V2_AAAA_MM_DD')
    confere(p_mensal(A, M) not in lista, 'a mensal nunca está na lista')
    confere(len(ad.lista_para_apagar(2004, 2)) == 29 and len(ad.lista_para_apagar(2001, 4)) == 30, '29 e 30 dias')
    f = ad.frase_de_confirmacao(A, M)
    confere(isinstance(f, str) and 'SAB_V2_2001_01' in f, f'frase: {f!r}')
    confere(ad.frase_de_confirmacao(A, 2) != f, 'frase muda com o mês')
    for a, m in ((A, 13), (A, 0), (0, 1), (True, 1)):
        _, e = tenta(ad.lista_para_apagar, a, m)
        confere(isinstance(e, ad.ErroApagar), f'lista_para_apagar({a}, {m}) recusa')


bloco('1 lista e frase', b1)


# 2. Caminho feliz: as duas conferências passam e o apagar remove só as diárias.
def b2():
    ee = FakeEE(gera_mes(A, M))
    r, e = tenta(ad.conferir_backup_ee, ee, A, M)
    confere(e is None and isinstance(r, dict), f'conferir_backup_ee: {e!r}')
    r, e = tenta(ad.conferir_mensal_ee, ee, A, M)
    confere(e is None and isinstance(r, dict), f'conferir_mensal_ee: {e!r}')
    confere(not ee.reg.apagados, 'conferir não apaga')
    rr = ee.reg.reduce_region
    confere(len(rr) >= 2, f'conferências pixel a pixel no servidor: {len(rr)} reduceRegion')
    confere(all(x['crs'] == GRADE['crs'] and x['crsTransform'] == GRADE['crs_transform'] for x in rr),
            'reduceRegion na grade da imagem (crs e crsTransform)')
    confere(all((x['maxPixels'] or 0) >= 452 * 391 and x['bestEffort'] is False and x['scale'] is None for x in rr),
            'reduceRegion sem amostrar (maxPixels >= grade, bestEffort=False, sem scale)')
    apag, e = tenta(ad.apagar_diarias_ee, ee, A, M, ad.frase_de_confirmacao(A, M))
    confere(e is None, f'apagar: {e!r}')
    confere(ee.reg.apagados == [p_diaria(A, M, d) for d in range(1, N + 1)], 'apagou só as 31 diárias, em ordem')
    confere(apag == ee.reg.apagados, 'devolve o que apagou')
    confere(p_mensal(A, M) in ee.ativos, 'a mensal fica')
    confere(all(p_backup(A, M, d) in ee.ativos for d in range(1, N + 1)), 'o backup fica')
    confere(not ee.reg.proibidos, f'nada além de apagar: {ee.reg.proibidos}')
    # depois de apagadas, conferir de novo recusa (não há o que conferir)
    ee.reg.apagados.clear()
    recusa('conferir sem as diárias', ee, ad.conferir_backup_ee, A, M)


bloco('2 caminho feliz', b2)


# 3. Meses de 28, 29 e 30 dias e dezembro.
def b3():
    for a, m in ((2001, 2), (2004, 2), (2001, 4), (2025, 12)):
        ee = FakeEE(gera_mes(a, m, semente=a + m))
        _, e = tenta(ad.apagar_diarias_ee, ee, a, m, ad.frase_de_confirmacao(a, m))
        n = calendar.monthrange(a, m)[1]
        confere(e is None and len(ee.reg.apagados) == n, f'{a}-{m:02d}: apagou {len(ee.reg.apagados)} de {n} ({e!r})')


bloco('3 meses', b3)


# 4. Confirmação.
def b4():
    for nome, frase in (('sem frase', None), ('frase vazia', ''), ('frase de outro mês', ad.frase_de_confirmacao(A, 2)),
                        ('frase com espaço a mais', ad.frase_de_confirmacao(A, M) + ' '), ('True', True)):
        recusa(f'confirmação: {nome}', FakeEE(gera_mes(A, M)), ad.apagar_diarias_ee, A, M, frase)
    _, e = tenta(ad.apagar_diarias_ee, FakeEE(gera_mes(A, M)), A, M, ad.frase_de_confirmacao(A, M),
                 colecao='projects/clima-492922/assets/SAB_V1')
    confere(isinstance(e, TypeError), 'apagar não aceita outra coleção')


bloco('4 confirmação', b4)


def mexe(ativos, caminho, f):
    f(ativos[caminho])
    return ativos


def troca_inteiro(arr, xor):
    """Muda o inteiro de um pixel com dado (sob a máscara o Earth Engine não tem valor a comparar)."""
    i, j = map(int, np.argwhere(~np.ma.getmaskarray(arr))[0])
    arr.data[i, j] ^= xor


def recusa_apagar(nome, f_mexe):
    at = gera_mes(A, M)
    f_mexe(at)
    recusa(nome, FakeEE(at), ad.apagar_diarias_ee, A, M, ad.frase_de_confirmacao(A, M))


# 5. (i) Cópia BK-2.
def b5():
    pb, d = p_backup(A, M, 9), 9
    nb = f'tasmin_200101{d:02d}'
    recusa_apagar('backup ausente', lambda at: at.pop(pb))
    recusa_apagar('backup com id de outro dia', lambda at: at[pb]['info'].__setitem__('id', p_backup(A, M, 8)))
    recusa_apagar('backup: um inteiro diferente', lambda at: troca_inteiro(at[pb]['dados'][nb], 1))

    def mascara(at):
        m = np.ma.getmaskarray(at[pb]['dados'][nb]).copy()
        m[0, 0] = not m[0, 0]
        at[pb]['dados'][nb] = np.ma.MaskedArray(at[pb]['dados'][nb].data, mask=m)
    recusa_apagar('backup: máscara diferente', mascara)
    recusa_apagar('backup: versao diferente', lambda at: at[pb]['info']['properties'].__setitem__('versao', 'outra'))
    recusa_apagar('backup: propriedade a mais', lambda at: at[pb]['info']['properties'].__setitem__('x', 1))
    recusa_apagar('backup: propriedade a menos', lambda at: at[pb]['info']['properties'].pop('fonte'))
    recusa_apagar('backup: time_start diferente',
                  lambda at: at[pb]['info']['properties'].__setitem__('system:time_start', 0))
    recusa_apagar('backup: time_end diferente',
                  lambda at: at[pb]['info']['properties'].__setitem__('system:time_end', 0))
    recusa_apagar('backup: tipo de banda diferente',
                  lambda at: at[pb]['info']['bands'][4].__setitem__('data_type', dict(PIXEL['uint16'])))
    recusa_apagar('backup: grade diferente',
                  lambda at: at[pb]['info']['bands'][0].__setitem__('crs_transform', [0.1, 0, -74, 0, -0.1, 5.3]))
    recusa_apagar('backup: bandas em outra ordem',
                  lambda at: at[pb]['info'].__setitem__('bands', at[pb]['info']['bands'][::-1]))
    recusa_apagar('backup: banda a menos', lambda at: at[pb]['info']['bands'].pop())
    # a diária original também passa pelas conferências da juntar_mes_ee.py (TS-1, tipos)
    pd_ = p_diaria(A, M, 12)
    recusa_apagar('diária com time_start fora da TS-1',
                  lambda at: (at[pd_]['info']['properties'].__setitem__('system:time_start', 5),
                              at[p_backup(A, M, 12)]['info']['properties'].__setitem__('system:time_start', 5)))
    recusa_apagar('diária ausente', lambda at: at.pop(pd_))


bloco('5 recusas: backup', b5)


# 6. (ii) Mensal contra as diárias.
def b6():
    pm = p_mensal(A, M)
    nb = 'tsl_20010117'
    recusa_apagar('mensal ausente', lambda at: at.pop(pm))
    recusa_apagar('mensal com id de outro mês', lambda at: at[pm]['info'].__setitem__('id', p_mensal(A, 2)))
    recusa_apagar('mensal: um inteiro diferente', lambda at: troca_inteiro(at[pm]['dados'][nb], 4))

    def mascara(at):
        m = np.ma.getmaskarray(at[pm]['dados'][nb]).copy()
        m[1, 1] = not m[1, 1]
        at[pm]['dados'][nb] = np.ma.MaskedArray(at[pm]['dados'][nb].data, mask=m)
    recusa_apagar('mensal: máscara diferente', mascara)
    recusa_apagar('mensal: bandas fora de ordem',
                  lambda at: at[pm]['info']['bands'].insert(0, at[pm]['info']['bands'].pop(5)))
    recusa_apagar('mensal: banda a menos', lambda at: at[pm]['info']['bands'].pop())
    recusa_apagar('mensal: tipo diferente',
                  lambda at: at[pm]['info']['bands'][20].__setitem__('data_type', {'type': 'PixelType',
                                                                                   'precision': 'double'}))
    recusa_apagar('mensal: grade diferente',
                  lambda at: at[pm]['info']['bands'][3].__setitem__('dimensions', [452, 390]))
    pr = lambda at: at[pm]['info']['properties']  # noqa: E731
    recusa_apagar('mensal: fonte de um dia diferente', lambda at: pr(at).__setitem__('fonte_20010105', 'provisoria_gfs'))
    recusa_apagar('mensal: versao de um dia diferente', lambda at: pr(at).__setitem__('versao_20010105', 'outra'))
    recusa_apagar('mensal: sem fonte de um dia', lambda at: pr(at).pop('fonte_20010131'))
    recusa_apagar('mensal: escala diferente', lambda at: pr(at).__setitem__('escala_pr', 0.5))
    recusa_apagar('mensal: codificacao diferente', lambda at: pr(at).__setitem__('codificacao', 'float'))
    recusa_apagar('mensal: sem sha256_pendentes', lambda at: pr(at).pop('sha256_pendentes'))
    recusa_apagar('mensal: sha256_pendentes vazio', lambda at: pr(at).__setitem__('sha256_pendentes', ''))
    recusa_apagar('mensal: propriedade a mais', lambda at: pr(at).__setitem__('decodificada', True))
    recusa_apagar('mensal: time_start errado', lambda at: pr(at).__setitem__('system:time_start', 0))
    recusa_apagar('mensal: time_end errado', lambda at: pr(at).__setitem__('system:time_end', 0))
    # o dia com fonte provisória não poderia ter sido juntado
    pd_ = p_diaria(A, M, 3)
    recusa_apagar('diária provisória', lambda at: (at[pd_]['info']['properties'].__setitem__('fonte', 'provisoria_era5'),
                                                   at[p_backup(A, M, 3)]['info']['properties'].__setitem__(
                                                       'fonte', 'provisoria_era5'),
                                                   pr(at).__setitem__('fonte_20010103', 'provisoria_era5')))

    # A diária fora da TABELA (igual no backup): a comparação nos inteiros só equivale à decodificada se diárias e
    # mensal tiverem codificacao, escala_, desloc_ e units_ da TABELA e só as propriedades decididas.
    def dia_e_backup(at, d, k, v):
        for c in (p_diaria(A, M, d), p_backup(A, M, d)):
            if v is None:
                at[c]['info']['properties'].pop(k)
            else:
                at[c]['info']['properties'][k] = v
    for k, v in (('escala_pr', 0.5), ('desloc_mrros', 0), ('units_tasmax', 'K'), ('codificacao', 'float'),
                 ('decodificada', True), ('x', 1), ('versao', ''), ('escala_pr', None)):
        recusa_apagar(f'diária e backup fora da TABELA: {k}={v!r}', lambda at, k=k, v=v: dia_e_backup(at, 4, k, v))
        at = gera_mes(A, M)
        dia_e_backup(at, 4, k, v)
        recusa(f'conferir_backup recusa diária fora da TABELA: {k}={v!r}', FakeEE(at), ad.conferir_backup_ee, A, M)


bloco('6 recusas: mensal', b6)


# 7. Resultado do servidor ilegível; falha no meio do apagar.
def b7():
    ee = FakeEE(gera_mes(A, M))
    ee.nulo_no_reduce = True
    recusa('reduceRegion sem valor', ee, ad.apagar_diarias_ee, A, M, ad.frase_de_confirmacao(A, M))
    ee = FakeEE(gera_mes(A, M), falha_apagar_em=5)
    _, e = tenta(ad.apagar_diarias_ee, ee, A, M, ad.frase_de_confirmacao(A, M))
    confere(isinstance(e, ad.ErroApagar), f'falha ao apagar vira ErroApagar: {e!r}')
    confere(len(ee.reg.apagados) == 5, f'para na primeira falha: {len(ee.reg.apagados)}')
    confere(e is not None and 'SAB_V2_2001_01_05' in str(e) and 'SAB_V2_2001_01_06' in str(e),
            'a mensagem diz o último apagado e o que falhou')


bloco('7 servidor e falha no meio', b7)


# 8. O módulo: só apaga por deleteAsset, uma vez no código; sem gravar, exportar ou copiar.
def b8():
    fonte = open(os.path.join(AQUI, 'apagar_diarias_ee.py'), encoding='utf-8').read()
    confere(fonte.count('deleteAsset') == 1, f'deleteAsset aparece {fonte.count("deleteAsset")} vezes')
    for proibido in ('Export', 'toAsset', 'copyAsset', 'renameAsset', 'createAsset', 'setAssetProperties',
                     'addBands', 'Image.cat', '.start(', 'Initialize', 'Authenticate', "'w'", '"w"', "'wb'",
                     'os.remove', 'unlink', 'rmtree', 'subprocess', 'requests', 'urllib', 'bestEffort=True'):
        confere(proibido not in fonte, f'o módulo contém {proibido!r}')
    confere('caminho_backup' in fonte and 'caminho_diaria' in fonte and 'caminho_mensal' in fonte,
            'usa os caminhos da juntar_mes_ee.py (CL-1, BK-2)')


bloco('8 módulo', b8)

print(f'RESULTADO: {"TUDO OK" if falhas == 0 else "FALHOU"} ({ok} OK, {falhas} FALHA)')
sys.exit(0 if falhas == 0 else 1)
