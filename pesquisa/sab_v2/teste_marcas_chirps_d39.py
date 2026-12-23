"""Teste das marcas prontas da VZ-1 (marcas_chirps_d39.py), com cadastro e listas inventados.
Rodar: python3 -I -B pesquisa/sab_v2/teste_marcas_chirps_d39.py"""
import copy
import hashlib
import os
import random
import shutil
import sys
import tempfile
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import marcas_chirps_d39 as M  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402
import satelite_d39 as SAT  # noqa: E402

OK, FALHAS = [0], [0]
P = 'precipitação'
REGRAS = RG.regras()
REGRAS['satélite'] = dict(REGRAS['satélite'], início=date(2001, 1, 1), fim=date(2002, 6, 10))
SO_INICIO = copy.deepcopy(REGRAS)
del SO_INICIO['satélite']['fim']


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:600])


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


def esta(rede, cod, lat, lon, **k):
    return dict({'rede': rede, 'estação': cod, 'latitude': lat, 'longitude': lon}, **k)


CAD = [esta('ANA', '2', -10.0, -50.0), esta('ANA', '1', -11.5, -51.25, guardada=True), esta('INMET', '1', -20.0, -45.0),
       esta('INMET', 'só temperatura', -20.0, -45.0), esta('INMET', 'sem lugar', None, None)]
SERIES = {('ANA', '2', P): 1, ('ANA', '1', P): 1, ('INMET', '1', P): 1, ('INMET', 'só temperatura', 'tmax'): 1, ('INMET', 'sem lugar', P): 1}
LEITURA = {'cadastro': CAD, 'séries': SERIES}


def listas_em(pasta, meses, faltam=(), ilegivel=()):
    os.makedirs(pasta)
    for (tipo, a, m), pontos in meses.items():
        if (a, m) in faltam:
            continue
        with open(os.path.join(pasta, f'{tipo}.stationsUsed.{a}.{m:02d}.csv'), 'w', encoding='utf-8') as f:
            f.write('isto não é uma lista\n' if (a, m) in ilegivel else 'latitude,longitude\n' + ''.join(f'{x},{y}\n' for x, y in pontos))


raiz = tempfile.mkdtemp(prefix='marcas_')
try:
    # ---- o cadastro
    cam = os.path.join(raiz, 'cad.csv')
    sha = M.grava_cadastro(LEITURA, cam, P)
    texto = open(cam, encoding='utf-8').read()
    confere('o cadastro das marcas: só rede, código e coordenada das estações com precipitação, em ordem',
            texto == 'rede,estação,latitude,longitude\nANA,1,-11.5,-51.25\nANA,2,-10.0,-50.0\nINMET,1,-20.0,-45.0\nINMET,sem lugar,,\n', texto)
    confere('o SHA-256 do cadastro é o do arquivo', sha == hashlib.sha256(open(cam, 'rb').read()).hexdigest() == M.sha_do_cadastro(LEITURA, P))
    mudada = dict(LEITURA, cadastro=[dict(c, latitude=-10.0001) if c['estação'] == '2' else c for c in CAD])
    confere('coordenada mudada, SHA-256 diferente; o que não é da precipitação não muda', M.sha_do_cadastro(mudada, P) != sha and
            M.sha_do_cadastro(dict(LEITURA, cadastro=[c for c in CAD if c['estação'] != 'só temperatura']), P) == sha)
    confere('a ordem do cadastro não importa', M.sha_do_cadastro(dict(LEITURA, cadastro=CAD[::-1]), P) == sha)

    # ---- as marcas
    meses = [(a, m) for a in (2001, 2002) for m in range(1, 13)]
    dados = {('global', a, m): [(-33.0, -60.0)] for a, m in meses}
    dados[('global', 2001, 2)] = [(-10.003, -50.002), (-33.0, -60.0)]                   # a ANA 2, a menos de 1 km
    dados[('extra', 2001, 3)] = [(-11.5, -51.25)]                                       # a ANA 1 (guardada), pela extra
    dados[('global', 2001, 4)] = [(-20.4, -45.4)]                                       # uma casa: célula de 0,05°, longe da INMET 1
    dados[('global', 2001, 5)] = [(-20, -45)]                                           # sem casa: célula de meio grau
    dados[('global', 2002, 6)] = [(-20.0021, -45.0011)]                                 # o mês do fim da PS-1 entra
    dados[('global', 2002, 7)] = [(-20.0021, -45.0011)]                                 # o seguinte não
    pl = os.path.join(raiz, 'listas')
    listas_em(pl, dados, faltam=[(2001, 9)], ilegivel=[(2001, 10)])
    saida = os.path.join(raiz, 'saida')
    ficha = M.fazer(cam, pl, SO_INICIO, '2002-06-10', saida)
    marcas = M.ler(dict(ficha, caminho=os.path.join(saida, M.ARQUIVO)), LEITURA, REGRAS, P)
    m = set(marcas)
    todas = {('ANA', '1'), ('ANA', '2'), ('INMET', '1')}
    esperado = {(k, am) for k in todas for am in [(2001, 9), (2001, 10)]} | {(('ANA', '2'), (2001, 2)), (('ANA', '1'), (2001, 3)),
                                                                             (('INMET', '1'), (2001, 5)), (('INMET', '1'), (2002, 6))}
    confere('marcada a ≤ 1 km, pela célula, a guardada pela lista extra, e todas no mês sem lista legível', m == esperado, m ^ esperado)
    confere('a ficha conta', (ficha['linhas'], ficha['estações'], ficha['sem_coordenada'], ficha['meses'], ficha['meses_sem_lista']) ==
            (len(esperado), 4, 1, 18, ['2001-09', '2001-10']), ficha)
    csv_ = open(os.path.join(saida, M.ARQUIVO), encoding='utf-8').read()
    confere('o CSV só tem rede, estação, ano e mês', csv_.splitlines()[0] == 'rede,estação,ano,mês' and all(len(x.split(',')) == 4 for x in csv_.splitlines()))
    confere('nada das listas na ficha, só o SHA-256 do conjunto', '60' not in str({k: v for k, v in ficha.items() if 'sha' not in k}) and len(ficha['listas_sha256']) == 64, ficha)

    # ---- o mesmo que o satelite_d39 com as listas, em sorteio
    rnd = random.Random(7)
    cad = [esta('R', str(i), round(rnd.uniform(-12, -10), 4), round(rnd.uniform(-52, -50), 4)) for i in range(60)]
    listas = {}
    for i, (a, mm) in enumerate(meses[:18]):
        ps = []
        for _ in range(30):
            c = rnd.choice(cad)
            casas = rnd.choice((0, 1, 2, 3, 4))
            ps.append({'latitude': round(c['latitude'] + rnd.uniform(-.02, .02), casas), 'longitude': round(c['longitude'] + rnd.uniform(-.02, .02), casas)})
        listas[f'{a}-{mm:02d}'] = ps if i != 3 else None
    a = M.marcas(cad, listas, REGRAS)
    b = SAT.marcados_chirps([{'estação': c['estação'], 'mês': am} for c in cad for am in meses], cad, listas, REGRAS)
    confere('as mesmas marcas do satelite_d39.marcados_chirps', {(k[1], am) for k, am in a} == set(b) and 60 < len(b) < 60 * 18, (len(a), len(b)))
    sul = [esta('R', 's', -33.5, -53.0)]
    x = {'2001-01': [{'latitude': -33.5001, 'longitude': -53.0 + d} for d in (0.01071,)]}
    b = SAT.marcados_chirps([{'estação': 's', 'mês': (2001, 1)}], sul, x, REGRAS)
    confere('no extremo sul, 1 km de longitude é mais grau: a busca prévia não perde', len(b) == 1 and (('R', 's'), (2001, 1)) in M.marcas(sul, x, REGRAS), b)

    # ---- as paradas
    certo = dict(ficha, caminho=os.path.join(saida, M.ARQUIVO))
    erro('cadastro diferente do da rodada: para', lambda: M.ler(certo, mudada, REGRAS, P), 'cadastro')
    erro('SHA-256 do CSV diferente: para', lambda: M.ler(dict(certo, sha256='0' * 64), LEITURA, REGRAS, P), 'SHA-256')
    r2 = copy.deepcopy(REGRAS)
    r2['satélite']['fim'] = date(2002, 7, 1)
    erro('outra data final da PS-1: para', lambda: M.ler(certo, LEITURA, r2, P), 'fim')
    r2 = copy.deepcopy(REGRAS)
    r2['satélite']['distância_máxima_km'] = 2.0
    erro('outra distância: para', lambda: M.ler(certo, LEITURA, r2, P), 'distância_máxima_km')
    erro('regras sem a data final: para', lambda: M.ler(certo, LEITURA, SO_INICIO, P), 'PS-1')
    for v in (None, '', '10/06/2002'):
        erro(f'a célula sem a data final da PS-1 ({v!r}): para', lambda v=v: M.fazer(cam, pl, SO_INICIO, v, os.path.join(raiz, 'x')), 'PS-1')
    erro('data final antes do início: para', lambda: M.fazer(cam, pl, SO_INICIO, '1999-01-01', os.path.join(raiz, 'x')), 'PS-1')
    erro('pasta sem listas: para', lambda: M.fazer(cam, raiz, SO_INICIO, '2002-06-10', os.path.join(raiz, 'x')), 'nenhuma lista')
    erro('não regrava por cima', lambda: M.fazer(cam, pl, SO_INICIO, '2002-06-10', saida), 'já existe')
    confere('e nenhuma parada deixa arquivo', not os.path.exists(os.path.join(raiz, 'x')))
    erro('estação repetida no cadastro: para', lambda: M.sha_do_cadastro(dict(LEITURA, cadastro=CAD + [CAD[0]]), P), 'repetida')
finally:
    shutil.rmtree(raiz)
print(f'{OK[0]} ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
