"""Teste sintético da celula_altitude_srtm.py: partes, pr.npz e SRTM de mentira. Uso: python3 teste_celula_altitude_srtm.py"""
import csv, importlib.util, io, json, os, pickle, shutil, sys, tempfile
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('cel', os.path.join(AQUI, 'celula_altitude_srtm.py'))
C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
C.ESPERA = 0; ok = True; T = tempfile.mkdtemp()
def conf(n, c):
    global ok
    ok &= bool(c); print('✅' if c else '❌', n)
def para(f, *a):
    try: f(*a); return ''
    except SystemExit as e: return str(e)
def est(rede, cod, la, lo, al): return {'rede': rede, 'estação': cod, 'latitude': la, 'longitude': lo, 'altitude': al, 'UF': None}
try:
    P = f'{T}/partes'; os.makedirs(P)
    def parte(arq, nome, cad): json.dump({'nome': nome, 'cadastro': cad}, open(f'{P}/{arq}.json', 'w'))
    parte('z', 'INMET automáticas 2000-2025|a/INMET_automaticas_2005.zip', [est('INMET automática', 'A1', -10.0, -50.0, 90.0)])
    parte('a', 'INMET automáticas 2026 até 30/11|b.zip', [est('INMET automática', 'A1', -10.5, -50.0, 100.0)])
    parte('m', 'ANA Hidroweb (pluviômetros)|000', [est('ANA Hidroweb', 'H1', -20.0, -45.0, 700.0), est('ANA Hidroweb', 'H2', -21.0, -45.0, None),
                                                    est('ANA Hidroweb', 'H3', None, -45.0, 5), est('ANA Hidroweb', 'H4', -99.0, -45.0, 5)])
    r, n = C.cadastro_das_partes(P)
    conf('partes: automática repetida vale a mais recente', n == 3 and len(r) == 5 and [e['lat'] for e in r if e['estação'] == 'A1'] == [-10.5])
    parte('n', 'ANA Hidroweb (pluviômetros)|001', [est('ANA Hidroweb', 'H1', -20.0, -45.0, 700.0)])
    conf('estação em duas partes de outra rede: para', 'duas partes' in para(C.cadastro_das_partes, P)); os.remove(f'{P}/n.json')
    ids = np.array([[1], ['02047'], ['A5']], dtype=object)
    np.savez(f'{T}/pr.npz', ID=ids, lat_lon_alt=np.array([[-5.0, -40.0, np.nan], [-6.0, -40.0, 350.0], [-7.0, -29.35, 0.0]]), data=np.zeros((4, 3)))
    b = C.postos_brdwgd(f'{T}/pr.npz')
    conf('pr.npz: códigos como texto e altitude ausente', [e['estação'] for e in b] == ['1', '02047', 'A5'] and b[0]['alt'] is None and b[1]['alt'] == 350)
    class Mau:
        def __reduce__(self): return (os.getcwd, ())
    try: C.LeitorRestrito(io.BytesIO(pickle.dumps(Mau()))).load(); mau = False
    except pickle.UnpicklingError: mau = True
    conf('pickle com outra coisa: recusado', mau)
    verdade = {(-10.5, -50.0): 200, (-20.0, -45.0): 800.5, (-21.0, -45.0): 640, (-5.0, -40.0): 123, (-6.0, -40.0): 350, (-7.0, -29.35): None}
    ped = []
    def consulta(cs):
        ped.append(len(cs)); return [verdade[c] for c in cs]
    pt = {}; g = []
    C.ler_srtm(r + b, pt, consulta, lambda: g.append(len(pt)))
    L = {x['estação']: x for x in (C.linha(e, pt) for e in r + b)}
    conf('só os 6 pontos com coordenada foram pedidos', sum(ped) == 6 and g == [6])
    conf('100 m exatos conferem; 100,5 m vão para verificação', L['A1']['situação'] == 'confere' and L['A1']['diferença_m'] == 100
         and L['H1']['situação'] == 'altitude não verificada' and L['H1']['diferença_m'] == 100.5)
    conf('sem altitude no cadastro: altitude do modelo', L['H2']['situação'] == L['1']['situação'] == 'altitude do modelo' and L['1']['altitude_srtm_m'] == 123)
    conf('sem SRTM e sem coordenada', (L['A5']['situação'], L['H3']['situação'], L['H4']['situação']) == ('sem SRTM', 'sem coordenada', 'sem coordenada'))
    ped.clear(); C.ler_srtm(r + b, pt, consulta, lambda: None)
    conf('segunda rodada não pede nada', not ped)
    muitos = [dict(b[0], lat=-i / 100, lon=-50.0) for i in range(600)]
    def curta(cs):
        if len(cs) > 100: raise RuntimeError('memory')
        return [c[0] for c in cs]
    q = {}; C.ler_srtm(muitos, q, curta, lambda: None)
    conf('lote grande demais é dividido, cada ponto com o seu valor', len(q) == 600 and all(q[C.chave_ponto(e)] == e['lat'] for e in muitos))
    g.clear(); conf('sem resposta: guarda o que leu e para', 'não respondeu' in para(C.ler_srtm, muitos, {}, lambda cs: 1 / 0, lambda: g.append(1)) and g)
    conf('resposta com ponto a menos: para', 'respostas para' in para(C.ler_srtm, muitos, {}, lambda cs: [1], lambda: None))
    v = {C.chave_ponto(e): None for e in muitos}; v.update({k: 1 for k in list(v)[:500]}); g.clear()
    conf('100 de 600 sem SRTM: para e não guarda os vazios', 'mais de 5%' in para(C.confere_vazios, muitos, v, lambda: g.append(len(v))) and g == [500])
    v = {C.chave_ponto(e): 1 for e in muitos}; v[C.chave_ponto(muitos[0])] = None
    conf('1 de 600 sem SRTM: segue', para(C.confere_vazios, muitos, v, lambda: None) == '')
    json.dump({'commit': 'outro'}, open(f'{T}/rede_guardada_1.json', 'w')); a1 = C.sorteio_terminou(T)
    json.dump({'commit': 'b2ac3a18f'}, open(f'{T}/rede_guardada_2.json', 'w'))
    conf('sorteio terminado só com o resultado do commit certo', not a1 and C.sorteio_terminou(T))
    class F:                                                    # ee de mentira, para a consulta
        def __init__(s, *a): s.a = a
        def select(s, _): return s
        def reduceRegions(s, collection, reducer, tileScale):
            fs = [{'properties': {'k': f.a[1]['k'], **({} if f.a[0][1] == -7.0 else {'v': f.a[0][1] * -10})}} for f in collection.a[0]]
            return type('R', (), {'getInfo': lambda _s: {'features': fs[::-1]}})()
    class ee: Image = FeatureCollection = Feature = F; Geometry = type('G', (), {'Point': staticmethod(lambda c: c)}); Reducer = type('Rd', (), {'first': staticmethod(lambda: type('O', (), {'setOutputs': lambda s, x: x})())})
    conf('consulta: ordem pela chave, longitude antes da latitude, ausente como None', C.consulta_ee(ee)([(-3.0, -40.0), (-7.0, -40.0)]) == [30.0, None])
    sha = C.escrever(list(L.values()), f'{T}/s.csv')
    x = list(csv.DictReader(open(f'{T}/s.csv', encoding='utf-8')))
    t = '\n'.join(C.resumo(list(L.values()), sha, 0, False))
    conf('CSV e RESUMO', len(x) == 8 and sha in t and 'altitude do modelo: 1' in t and 'altitude não verificada (mais de 100 m): 1' in t and 'altitude 0 no cadastro: 1' in t and 'ainda não gravou' in t)
finally:
    shutil.rmtree(T)
print('RESULTADO:', 'PASSOU' if ok else 'NÃO PASSOU'); sys.exit(0 if ok else 1)
