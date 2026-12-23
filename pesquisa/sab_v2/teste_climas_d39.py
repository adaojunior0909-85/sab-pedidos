"""Teste do climas_d39.py (camada e clima de cada estação para o teste das camadas B e C), escrito ANTES do código (regra 5).
Mapa, lista de admissão e estações inventados. Sem Earth Engine, sem rede, sem dado real; grava só em pasta temporária.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_climas_d39.py"""
import copy
import csv
import hashlib
import math
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np                                                                    # noqa: E402

import climas_d39 as CL                                                               # noqa: E402
import programa_fase1_d39 as PG                                                       # noqa: E402
import regras_producao_d39 as RG                                                      # noqa: E402

FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:700])


def levanta(tipo, f):
    try:
        f()
    except tipo as e:
        return str(e)
    except Exception as e:                                                            # noqa: BLE001
        return None and e
    return None


# mapa 4 × 4 de 1°: canto superior esquerdo em (0° N, 50° O); o pixel (i, j) tem centro em (-0,5 - i, -49,5 + j)
T = [1.0, 0, -50.0, 0, -1.0, 0.0]
M = np.full((4, 4), None, object)
M[1, 1], M[1, 2], M[3, 3] = 'úmido', 'semiárido', 'muito úmido'


def est(e, lat, lon, rede='GHCN-Daily'):
    return {'rede': rede, 'estação': e, 'latitude': lat, 'longitude': lon}


def hav(a, b, c, d):
    p, q = math.radians(a), math.radians(c)
    h = math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin(math.radians(d - b) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


def t_climas():
    cad = [est('dentro', -1.2, -48.9), est('outra', -1.9, -47.1), est('semvalor', -0.4, -48.4), est('foranorte', 0.3, -47.4),
           est('foraoeste', -1.5, -50.3), est('longe', -30.0, -10.0), est('semcoord', None, -48.0), est('nan', float('nan'), -48.0)]
    antes = copy.deepcopy(cad)
    c, fora = CL.climas(cad, M, T)
    f = {x['estação']: x for x in fora}
    k = 'GHCN-Daily'
    confere('pixel que contém a coordenada', c[(k, 'dentro')] == 'úmido' and c[(k, 'outra')] == 'semiárido', c)
    confere('estação no próprio pixel não entra na lista', 'dentro' not in f and 'outra' not in f, fora)
    confere('pixel sem valor: o com valor mais próximo', c[(k, 'semvalor')] == 'úmido', c)
    confere('com a distância em km', abs(f['semvalor']['distância_km'] - hav(-0.4, -48.4, -1.5, -48.5)) < 1e-9, f['semvalor'])
    confere('fora do mapa pelo norte não encosta na borda', c[(k, 'foranorte')] == 'semiárido' and 'foranorte' in f, (c, f))
    confere('fora do mapa a menos de um pixel a oeste (o int() truncaria para dentro)',
            'foraoeste' in f and c[(k, 'foraoeste')] == 'úmido', f)
    confere('sem limite de distância', c[(k, 'longe')] == 'muito úmido' and f['longe']['distância_km'] > 3000, f.get('longe'))
    confere('sem coordenada: sem clima, e listada sem distância', (k, 'semcoord') not in c and (k, 'nan') not in c
            and f['semcoord']['distância_km'] is None and f['nan']['clima'] is None, f)
    confere('o cadastro não muda', str(cad) == str(antes))
    confere('mapa sem nenhum valor: erro', levanta(ValueError, lambda: CL.climas([est('a', -1, -49)],
                                                                             np.full((4, 4), None, object), T)) is not None)
    confere('as classes do mapa são as das regras', list(CL.ES.CLIMAS) == list(RG.CLIMAS), (CL.ES.CLIMAS, RG.CLIMAS))


def lista(pasta, linhas):
    cam = os.path.join(pasta, 'admissao.csv')
    with open(cam, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['rede', 'estação', 'camada'])
        w.writerows(linhas)
    with open(cam, 'rb') as f:
        return cam, hashlib.sha256(f.read()).hexdigest()


def t_camadas():
    pasta = tempfile.mkdtemp(prefix='climas_')
    try:
        cam, sha = lista(pasta, [['GHCN-Daily', 'A1', 'B'], ['ANA convencional', '00047000', 'C'], ['ANA telemétrica', '9', 'FORA']])
        x = CL.camadas(cam, sha)
        confere('camada como gravada, com o código em texto', x == {('GHCN-Daily', 'A1'): 'B', ('ANA convencional', '00047000'): 'C',
                                                                    ('ANA telemétrica', '9'): 'FORA'}, x)
        confere('SHA-256 diferente para', levanta(ValueError, lambda: CL.camadas(cam, '0' * 64)) is not None)
        for nome, linhas in (('camada vazia', [['GHCN-Daily', 'A1', '']]), ('camada estranha', [['GHCN-Daily', 'A1', 'D']]),
                             ('estação repetida', [['GHCN-Daily', 'A1', 'A'], ['GHCN-Daily', 'A1', 'B']])):
            c2, s2 = lista(pasta, linhas)
            confere(f'{nome}: para', levanta(ValueError, lambda: CL.camadas(c2, s2)) is not None)
        confere('lista ausente: para', levanta((ValueError, OSError), lambda: CL.camadas(cam + '.x', sha)) is not None)
    finally:
        shutil.rmtree(pasta)


def t_ligacao():
    pasta = tempfile.mkdtemp(prefix='climas_')
    real = (CL.ADMISSAO, CL.SHA_ADMISSAO, CL.mapa_de_aridez, PG.p0, PG.depois_da_leitura, CL.ES.TRANSFORM)
    visto = []
    try:
        cam, sha = lista(pasta, [['GHCN-Daily', 'dentro', 'B'], ['GHCN-Daily', 'semvalor', 'A']])
        CL.ADMISSAO, CL.SHA_ADMISSAO, CL.mapa_de_aridez, CL.ES.TRANSFORM = cam, sha, lambda: M, T
        leitura = {'cadastro': [est('dentro', -1.2, -48.9), est('semvalor', -0.4, -48.4), est('nova', -3.5, -46.5)]}
        PG.p0 = lambda *a, **k: leitura
        PG.depois_da_leitura = lambda l, extras, *a, **k: (visto.append(extras), {'parou_em': None, 'paradas': [], 'quadros': {}})[1]
        saida = os.path.join(pasta, 'saida')
        entrada = {'srtm': 1}
        r = PG.rodar([], '', {}, {}, entrada, saida)
        e = visto[0]
        confere('o programa recebe a camada da lista', e['camada_da_estação'] == CL.camadas(cam, sha), e)
        confere('estação fora da lista fica sem camada (o _camadas para nela)', ('GHCN-Daily', 'nova') not in e['camada_da_estação'])
        confere('e o clima de cada estação do cadastro', e['climas'] == {('GHCN-Daily', 'dentro'): 'úmido',
                                                                         ('GHCN-Daily', 'semvalor'): 'úmido',
                                                                         ('GHCN-Daily', 'nova'): 'muito úmido'}, e['climas'])
        confere('as outras entradas ficam e o dicionário de quem chamou não muda', e['srtm'] == 1 and entrada == {'srtm': 1})
        confere('a lista sai no resultado', [x['estação'] for x in r['clima_fora_do_pixel']] == ['semvalor'], r)
        with open(os.path.join(saida, CL.LISTA_FORA), encoding='utf-8', newline='') as f:
            g = list(csv.DictReader(f))
        confere('e num CSV na pasta, com a distância', [x['estação'] for x in g] == ['semvalor'] and float(g[0]['distância_km']) > 0, g)
        for chave_ in ('camada_da_estação', 'climas'):
            confere(f'quem chama não troca {chave_}', levanta(ValueError, lambda: PG.rodar([], '', {}, {}, {chave_: {}}, saida))
                    is not None)
    finally:
        CL.ADMISSAO, CL.SHA_ADMISSAO, CL.mapa_de_aridez, PG.p0, PG.depois_da_leitura, CL.ES.TRANSFORM = real
        shutil.rmtree(pasta)


def t_codigo():
    nomes = PG.arquivos_do_codigo()
    confere('o código do manifesto inclui o mapa de clima e este módulo', 'estratos.py' in nomes and 'climas_d39.py' in nomes, nomes)


for t in (t_climas, t_camadas, t_ligacao, t_codigo):
    try:
        t()
    except Exception as e:                                                            # noqa: BLE001
        import traceback
        FALHAS.append(t.__name__)
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
sys.exit(1 if FALHAS else 0)
