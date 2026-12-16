# [16/12/2026] Teste sintético do adaptador do Earth Engine da função de juntar o mês do SAB_V2.
# Escrito ANTES do adaptador (regra 5). SEM Earth Engine de verdade: um "ee" de mentira em Python registra cada chamada.
# Sem rede, sem gravar no Earth Engine; só a lista de pontos pendentes de mentira numa pasta temporária, apagada no fim.
# Rodar: python3 pesquisa/sab_v2/teste_juntar_mes_ee.py
#
# Fontes (registro/SAB_V2_DECISOES.md, topo):
#  - 16/12 ~16h25 (commit 2350d8cb): (CL-1) uma ImageCollection projects/clima-492922/assets/SAB_V2 com as mensais
#    SAB_V2_AAAA_MM e as diárias SAB_V2_AAAA_MM_DD; (BK-2) cópia de segurança das diárias numa ImageCollection por ano
#    na raiz, SAB_BACKUP_AAAA_V2, com os mesmos nomes, por copyAsset, até o responsável liberar; (TS-1) diária com
#    system:time_start no dia 00:00 UTC e system:time_end no dia seguinte 00:00 UTC; mensal com system:time_start no
#    dia 1 00:00 UTC e system:time_end no dia 1 do mês seguinte 00:00 UTC; (SX-1) o adaptador tira as system:* só de
#    leitura antes da função pura, confere o time_start da diária contra a data do nome e põe ele mesmo as datas da
#    mensal; a juntar_mes_v2.py não muda.
#  - 16/12 ~16h05 (commit 0f2e8b36) e a função pura pesquisa/sab_v2/juntar_mes_v2.py (commit 7625ca41): as mesmas
#    conferências (dias do mês civil, 16 bandas <curto>_AAAAMMDD, tipo e propriedades da TABELA, fonte 'definitiva',
#    sha256_pendentes).
#  - Teste de 496 bandas (pesquisa/sab_v2/d39_teste_bandas_496.py, commit 5094fd22; COUBE): a imagem é montada com
#    ImageCollection.fromImages(...).toBands().rename(nomes), sem cadeia longa de addBands (o erro de recursão).
#  - Regra 3: nunca ler nem gravar o SAB_V1 por aqui; este adaptador só monta a imagem, sem exportar, copiar ou apagar.
#
# INTERFACE esperada (pesquisa/sab_v2/juntar_mes_ee.py):
#    COLECAO = 'projects/clima-492922/assets/SAB_V2'
#    caminho_diaria(ano, mes, dia) / caminho_mensal(ano, mes) / caminho_backup(ano, mes, dia) -> texto (só o nome)
#    montar_mes_ee(ee, ano, mes, caminho_pendentes) -> (imagem_ee, props, nomes)
#        imagem_ee: a mensal montada (não exportada); props: as propriedades que ela leva; nomes: as bandas, em ordem
#    ErroJuntar (o mesmo da juntar_mes_v2.py) em toda recusa
# O ee de mentira imita o que o adaptador usa: ee.Image(id).getInfo(), .select(lista), ee.ImageCollection.fromImages,
# .toBands(), .rename(lista), .set(dict). Toda chamada de gravação (Export, copyAsset, deleteAsset...) é registrada e
# faz o teste falhar.
import calendar
import copy
import datetime
import hashlib
import os
import shutil
import sys
import tempfile
import traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from decodificacao_v2 import TABELA, CODIFICACAO  # noqa: E402

CURTOS = list(TABELA)
COL = 'projects/clima-492922/assets/SAB_V2'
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


def ms(ano, mes, dia):
    return int(datetime.datetime(ano, mes, dia, tzinfo=datetime.timezone.utc).timestamp() * 1000)


def ms_dia_seguinte(ano, mes, dia):
    d = datetime.date(ano, mes, dia) + datetime.timedelta(days=1)
    return ms(d.year, d.month, d.day)


def info_diaria(ano, mes, dia, fonte='definitiva', versao='v_teste'):
    data = f'{ano:04d}{mes:02d}{dia:02d}'
    props = {'codificacao': CODIFICACAO, 'fonte': fonte, 'versao': versao,
             'system:time_start': ms(ano, mes, dia), 'system:time_end': ms_dia_seguinte(ano, mes, dia),
             'system:index': f'SAB_V2_{ano:04d}_{mes:02d}_{dia:02d}', 'system:asset_size': 12345,
             'system:footprint': {'type': 'LinearRing'}, 'system:version': 1}
    for c in CURTOS:
        props[f'escala_{c}'], props[f'desloc_{c}'], props[f'units_{c}'] = \
            TABELA[c]['escala'], TABELA[c]['desloc'], TABELA[c]['units']
    bandas = [dict(id=f'{c}_{data}', data_type=dict(PIXEL[TABELA[c]['tipo']]), **copy.deepcopy(GRADE)) for c in CURTOS]
    return {'type': 'Image', 'id': f'{COL}/SAB_V2_{ano:04d}_{mes:02d}_{dia:02d}', 'bands': bandas, 'properties': props}


# ---------------------------------------------------------------- ee de mentira
class Registro:
    def __init__(self):
        self.lidos, self.gravacoes, self.getinfo = [], [], 0


class FImg:
    """Expressão de imagem de mentira: guarda a árvore e as bandas (nome -> (id de origem, banda de origem))."""

    def __init__(self, ee, bandas, props=None, prof=1, origem=None):
        self.ee, self.bandas, self.props, self.prof, self.origem = ee, bandas, dict(props or {}), prof, origem

    def getInfo(self):
        self.ee.reg.getinfo += 1
        if self.origem is None:
            raise RuntimeError('getInfo de expressão composta não é usado no teste')
        info = self.ee.ativos.get(self.origem)
        if info is None:
            raise Exception(f'Image.load: Image asset \'{self.origem}\' not found.')
        return copy.deepcopy(info)

    def select(self, lista, novos=None):
        lista = list(lista)
        for b in lista:
            if b not in self.bandas:
                raise Exception(f'Image.select: band {b!r} not found')
        novos = list(novos) if novos is not None else lista
        return FImg(self.ee, {n: self.bandas[b] for b, n in zip(lista, novos)}, self.props, self.prof + 1)

    def rename(self, lista):
        lista = list(lista)
        if len(lista) != len(self.bandas):
            raise Exception('Image.rename: número de nomes diferente do de bandas')
        return FImg(self.ee, dict(zip(lista, self.bandas.values())), self.props, self.prof + 1)

    def set(self, *args):
        p = dict(self.props)
        if len(args) == 1 and isinstance(args[0], dict):
            p.update(args[0])
        elif len(args) % 2 == 0:
            p.update(dict(zip(args[::2], args[1::2])))
        else:
            raise Exception('set: argumentos inválidos')
        return FImg(self.ee, self.bandas, p, self.prof + 1)

    def addBands(self, outra):
        b = dict(self.bandas)
        b.update(outra.bandas)
        return FImg(self.ee, b, self.props, max(self.prof, outra.prof) + 1)

    @staticmethod
    def cat(*imgs):
        raise Exception('ee.Image.cat não deve ser usado (cadeia longa de addBands)')


class FColl:
    def __init__(self, ee, imgs):
        self.ee, self.imgs = ee, list(imgs)

    def toBands(self):
        b = {}
        for i, img in enumerate(self.imgs):
            for n, v in img.bandas.items():
                b[f'{i}_{n}'] = v
        return FImg(self.ee, b, {}, max(i.prof for i in self.imgs) + 1)


class FakeEE:
    def __init__(self, ativos):
        self.ativos = ativos
        self.reg = Registro()
        ee = self

        class _Image:
            def __new__(cls, x=None, *a, **k):
                if isinstance(x, str):
                    ee.reg.lidos.append(x)
                    info = ee.ativos.get(x)
                    bandas = {b['id']: (x, b['id']) for b in info['bands']} if info else {}
                    return FImg(ee, bandas, {}, 1, origem=x)
                raise Exception('ee.Image só com o id de um ativo no teste')
            cat = staticmethod(FImg.cat)

        class _IC:
            @staticmethod
            def fromImages(lista):
                return FColl(ee, lista)

            def __init__(self, *a, **k):
                raise Exception('ImageCollection(id) não é usado: as diárias são lidas pelo id')

        def gravou(nome):
            def f(*a, **k):
                ee.reg.gravacoes.append(nome)
                raise Exception(f'{nome} chamado num teste sem gravação')
            return f

        class _Exp:
            class image:
                toAsset = staticmethod(gravou('Export.image.toAsset'))
                toDrive = staticmethod(gravou('Export.image.toDrive'))
                toCloudStorage = staticmethod(gravou('Export.image.toCloudStorage'))

        class _Batch:
            Export = _Exp

        class _Data:
            copyAsset = staticmethod(gravou('data.copyAsset'))
            deleteAsset = staticmethod(gravou('data.deleteAsset'))
            renameAsset = staticmethod(gravou('data.renameAsset'))
            createAsset = staticmethod(gravou('data.createAsset'))
            setAssetProperties = staticmethod(gravou('data.setAssetProperties'))

        self.Image, self.ImageCollection, self.batch, self.data = _Image, _IC, _Batch, _Data
        self.Export = _Exp


def ativos_do_mes(ano, mes, mexe=None):
    n = calendar.monthrange(ano, mes)[1]
    a = {}
    for d in range(1, n + 1):
        info = info_diaria(ano, mes, d, versao=f'v_teste_{d % 2}')
        if mexe:
            mexe(d, info)
        if info is not None:
            a[info['id']] = info
    return a


TMP = tempfile.mkdtemp(prefix='teste_juntar_mes_ee_')


def pendentes(ano, conteudo=b'curto,lat,lon\n'):
    c = os.path.join(TMP, f'PONTOS_PENDENTES_{ano:04d}.csv')
    with open(c, 'wb') as f:
        f.write(conteudo)
    return c


try:
    import juntar_mes_ee as je
    from juntar_mes_v2 import ErroJuntar
except Exception:  # noqa: BLE001
    traceback.print_exc()
    print('FALHA: não foi possível importar juntar_mes_ee')
    print('RESULTADO: FALHOU (0 OK, 1 FALHA)')
    shutil.rmtree(TMP, ignore_errors=True)
    sys.exit(1)


def bloco(nome, fn):
    global falhas
    try:
        fn()
    except Exception:  # noqa: BLE001
        falhas += 1
        print(f'FALHA: bloco {nome} interrompido por erro')
        traceback.print_exc()


def roda(ativos, ano, mes, cam, **k):
    ee = FakeEE(ativos)
    try:
        return ee, je.montar_mes_ee(ee, ano, mes, cam, **k), None
    except Exception as e:  # noqa: BLE001
        return ee, None, e


def recusa(nome, ativos, ano, mes, cam, **k):
    ee, _, e = roda(ativos, ano, mes, cam, **k)
    confere(isinstance(e, ErroJuntar), f'{nome}: esperado ErroJuntar, veio {type(e).__name__ if e else "sem erro"}: {e}')
    confere(not ee.reg.gravacoes, f'{nome}: chamou gravação {ee.reg.gravacoes}')


# 1. Nomes (CL-1 e BK-2).
def b1():
    confere(je.COLECAO == COL, f'COLECAO = {je.COLECAO!r}')
    confere(je.caminho_diaria(2001, 1, 5) == f'{COL}/SAB_V2_2001_01_05', 'caminho_diaria')
    confere(je.caminho_mensal(2001, 1) == f'{COL}/SAB_V2_2001_01', 'caminho_mensal')
    confere(je.caminho_backup(2001, 1, 5) == 'projects/clima-492922/assets/SAB_BACKUP_2001_V2/SAB_V2_2001_01_05',
            'caminho_backup (BK-2: uma coleção por ano, mesmos nomes)')
    confere(je.caminho_backup(2026, 12, 31) == 'projects/clima-492922/assets/SAB_BACKUP_2026_V2/SAB_V2_2026_12_31',
            'caminho_backup em 2026')


bloco('1 nomes', b1)


# 2. Caminho feliz: janeiro de 2001.
def b2():
    ano, mes = 2001, 1
    at = ativos_do_mes(ano, mes)
    cam = pendentes(ano, b'curto,lat,lon\nP1,-30.05,-51.15\n')
    ee, res, e = roda(at, ano, mes, cam)
    confere(e is None, f'caminho feliz deu erro: {e!r}')
    if res is None:
        return
    img, props, nomes = res
    esperados = [f'{c}_{ano:04d}{mes:02d}{d:02d}' for d in range(1, 32) for c in CURTOS]
    confere(nomes == esperados, 'nomes e ordem (dia a dia, variáveis na ordem da TABELA)')
    confere(list(img.bandas) == esperados, 'bandas da imagem montada')
    for n in esperados:
        d = int(n[-2:])
        confere(img.bandas[n] == (f'{COL}/SAB_V2_{ano:04d}_{mes:02d}_{d:02d}', n),
                f'{n}: vem da banda de mesmo nome da diária do próprio dia')
    confere(sorted(set(ee.reg.lidos)) == sorted(at), 'lê só as diárias do mês, pelo caminho da CL-1')
    confere(all('SAB_V1' not in x for x in ee.reg.lidos), 'não lê o SAB_V1')
    confere(not ee.reg.gravacoes, f'sem gravação: {ee.reg.gravacoes}')
    confere(img.prof <= 6, f'profundidade da expressão {img.prof} (sem cadeia longa de addBands)')
    # Propriedades: as da função pura mais as datas da mensal (TS-1); nenhuma system:* das diárias (SX-1).
    confere(props.get('system:time_start') == ms(2001, 1, 1), 'time_start da mensal no dia 1 00:00 UTC')
    confere(props.get('system:time_end') == ms(2001, 2, 1), 'time_end da mensal no dia 1 do mês seguinte')
    sys_ = {k for k in props if k.startswith('system:')}
    confere(sys_ == {'system:time_start', 'system:time_end'}, f'system:* na mensal: {sorted(sys_)}')
    confere(img.props == props, 'a imagem leva exatamente as propriedades devolvidas')
    confere(props.get('sha256_pendentes') == hashlib.sha256(b'curto,lat,lon\nP1,-30.05,-51.15\n').hexdigest(),
            'sha256_pendentes')
    confere(props.get('codificacao') == CODIFICACAO, 'codificacao')
    for c in CURTOS:
        confere(props.get(f'escala_{c}') == TABELA[c]['escala'] and props.get(f'units_{c}') == TABELA[c]['units'],
                f'escala/units de {c}')
    for d in range(1, 32):
        data = f'2001{1:02d}{d:02d}'
        confere(props.get(f'fonte_{data}') == 'definitiva', f'fonte_{data}')
        confere(props.get(f'versao_{data}') == f'v_teste_{d % 2}', f'versao_{data}')


bloco('2 caminho feliz', b2)


# 2b. Diárias com as bandas fora da ordem da TABELA: cada nome da mensal tem de vir da banda de mesmo nome.
def b2b():
    import random
    rnd = random.Random(7)
    ano, mes = 2001, 3
    at = ativos_do_mes(ano, mes, lambda d, i: rnd.shuffle(i['bands']))
    ee, res, e = roda(at, ano, mes, pendentes(ano))
    confere(e is None and res is not None, f'bandas embaralhadas deram erro: {e!r}')
    if res is None:
        return
    img, _, nomes = res
    confere(nomes == [f'{c}_{ano:04d}{mes:02d}{d:02d}' for d in range(1, 32) for c in CURTOS], 'ordem dos nomes')
    for n in nomes:
        confere(img.bandas[n] == (f'{COL}/SAB_V2_{ano:04d}_{mes:02d}_{int(n[-2:]):02d}', n),
                f'{n}: vem da banda de mesmo nome (bandas embaralhadas)')


bloco('2b bandas fora da ordem', b2b)


# 3. Meses de 28, 29 e 30 dias e virada do ano (time_end em 1º de janeiro do ano seguinte).
def b3():
    for ano, mes, n, fim in ((2001, 2, 28, (2001, 3, 1)), (2004, 2, 29, (2004, 3, 1)), (2001, 4, 30, (2001, 5, 1)),
                             (2025, 12, 31, (2026, 1, 1))):
        _, res, e = roda(ativos_do_mes(ano, mes), ano, mes, pendentes(ano))
        confere(e is None and res is not None and len(res[2]) == 16 * n
                and res[1]['system:time_start'] == ms(ano, mes, 1) and res[1]['system:time_end'] == ms(*fim),
                f'{ano}-{mes:02d}: {16 * n} bandas e datas ({e!r})')


bloco('3 meses e virada do ano', b3)


# 4. Recusas pelas datas das diárias (TS-1, SX-1).
def b4():
    ano, mes = 2001, 1
    cam = pendentes(ano)

    def com(f, nome):
        recusa(nome, ativos_do_mes(ano, mes, lambda d, i: f(i) if d == 10 else None), ano, mes, cam)

    com(lambda i: i['properties'].__setitem__('system:time_start', ms(2001, 1, 11)), 'time_start de outro dia')
    com(lambda i: i['properties'].__setitem__('system:time_start', ms(2001, 1, 10) + 3600 * 1000),
        'time_start fora de 00:00 UTC')
    com(lambda i: i['properties'].pop('system:time_start'), 'sem time_start')
    com(lambda i: i['properties'].__setitem__('system:time_end', ms(2001, 1, 10)), 'time_end igual ao início')
    com(lambda i: i['properties'].pop('system:time_end'), 'sem time_end')
    com(lambda i: i['properties'].__setitem__('system:time_start', '2001-01-10'), 'time_start em texto')


bloco('4 recusas: datas', b4)


# 5. Recusas pela forma das bandas no Earth Engine.
def b5():
    ano, mes = 2001, 1
    cam = pendentes(ano)

    def com(f, nome, dia=12):
        recusa(nome, ativos_do_mes(ano, mes, lambda d, i: f(i) if d == dia else None), ano, mes, cam)

    com(lambda i: i['bands'][0].__setitem__('data_type', {'type': 'PixelType', 'precision': 'float'}), 'banda float')
    com(lambda i: i['bands'][0].__setitem__('data_type', {'type': 'PixelType', 'precision': 'int', 'min': 0,
                                                          'max': 255}), 'banda uint8')
    com(lambda i: i['bands'][3].__setitem__('data_type', dict(PIXEL['uint16'])), 'tasmax uint16 (a TABELA diz int16)')
    com(lambda i: i['bands'][0].__setitem__('dimensions', [452, 390]), 'dimensões diferentes')
    com(lambda i: i['bands'][0].__setitem__('crs_transform', [0.1, 0, -74.0, 0, -0.1, 5.3]),
        'crs_transform diferente')
    com(lambda i: i['bands'][0].__setitem__('crs', 'EPSG:3857'), 'crs diferente')
    com(lambda i: i['bands'][0].__setitem__('origin', [1, 0]), 'origin diferente (grade deslocada)')
    com(lambda i: i['bands'][0].__setitem__('data_type', {'type': 'PixelType', 'precision': 'double',
                                                          'min': 0, 'max': 65535}), 'double com a faixa de uint16 (pr)')
    com(lambda i: i['bands'].pop(), 'falta uma banda')
    com(lambda i: i['bands'].append(dict(id='pr_20010113', data_type=dict(PIXEL['uint16']), **copy.deepcopy(GRADE))),
        'banda de outro dia')
    com(lambda i: i['bands'][0].__setitem__('id', 'pr'), 'banda sem data')
    com(lambda i: i.__setitem__('bands', []), 'diária sem bandas')
    # dimensões iguais dentro do dia, diferentes dos outros dias
    def todo_dia(i):
        for b in i['bands']:
            b['dimensions'] = [400, 391]
    com(todo_dia, 'grade de um dia diferente da dos outros')


bloco('5 recusas: bandas', b5)


# 6. Recusas pelas mesmas conferências da função pura (propriedades, fonte, dias, SAB_V1).
def b6():
    ano, mes = 2001, 1
    cam = pendentes(ano)

    def com(f, nome, dia=15):
        recusa(nome, ativos_do_mes(ano, mes, lambda d, i: f(i) if d == dia else None), ano, mes, cam)

    com(lambda i: i['properties'].__setitem__('fonte', 'provisoria_era5'), 'um dia provisório')
    com(lambda i: i['properties'].__setitem__('fonte', 'provisoria_gfs'), 'último dia provisório', dia=31)
    com(lambda i: i['properties'].__setitem__('escala_pr', 0.01), 'escala diferente da TABELA')
    com(lambda i: i['properties'].__setitem__('decodificada', True), 'diária decodificada')
    com(lambda i: i['properties'].__setitem__('outra', 1), 'propriedade não decidida')
    com(lambda i: i['properties'].pop('versao'), 'sem versao')
    # falta um dia (o ativo não existe)
    at = ativos_do_mes(ano, mes)
    at.pop(f'{COL}/SAB_V2_2001_01_20')
    recusa('falta o dia 20 (ativo inexistente)', at, ano, mes, cam)
    # id da diária diferente do caminho pedido
    at = ativos_do_mes(ano, mes)
    at[f'{COL}/SAB_V2_2001_01_22']['id'] = f'{COL}/SAB_V2_2001_01_21'   # o ativo do dia 22 diz ser o do dia 21
    recusa('getInfo devolve id de outro dia', at, ano, mes, cam)
    # mês inválido, lista de pendentes de outro ano
    recusa('mês 13', ativos_do_mes(ano, mes), ano, 13, cam)
    recusa('pendentes de outro ano', ativos_do_mes(ano, mes), ano, mes, pendentes(2002))
    # a coleção não pode ser mudada para o SAB_V1 (regra 3)
    for col in ('projects/clima-492922/assets/SAB_V1', 'projects/clima-492922/assets/SAB_BACKUP_2001_V2'):
        ee = FakeEE(ativos_do_mes(ano, mes))
        try:
            je.montar_mes_ee(ee, ano, mes, cam, colecao=col)
            confere(False, f'colecao={col}: aceitou')
        except ErroJuntar:
            confere(True, '')
        except TypeError:
            confere(True, '')  # sem parâmetro colecao: também não deixa mudar
        confere(not any('SAB_V1' in x or 'BACKUP' in x for x in ee.reg.lidos), f'colecao={col}: leu {ee.reg.lidos[:2]}')


bloco('6 recusas: conferências da função pura', b6)


# 7. O módulo não grava, não exporta, não copia, não apaga e não usa cadeia de addBands.
def b7():
    fonte = open(os.path.join(AQUI, 'juntar_mes_ee.py'), encoding='utf-8').read()
    for proibido in ('Export', 'toAsset', 'copyAsset', 'deleteAsset', 'renameAsset', 'createAsset',
                     'setAssetProperties', 'addBands', 'Image.cat', '.start(', 'Initialize', 'Authenticate',
                     "'w'", '"w"', "'wb'", '"wb"', 'os.remove', 'unlink', 'rmtree', 'subprocess', 'requests', 'urllib'):
        confere(proibido not in fonte, f'o módulo contém {proibido!r}')
    confere('juntar_mes(' in fonte, 'o módulo chama a função pura juntar_mes')


bloco('7 sem gravar', b7)

shutil.rmtree(TMP, ignore_errors=True)
confere(not os.path.exists(TMP), 'pasta temporária apagada')
print(f'RESULTADO: {"TUDO OK" if falhas == 0 else "FALHOU"} ({ok} OK, {falhas} FALHA)')
sys.exit(0 if falhas == 0 else 1)
