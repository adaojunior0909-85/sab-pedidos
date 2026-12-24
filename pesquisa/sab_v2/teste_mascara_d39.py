"""Teste da máscara do Brasil e da região de cada pixel (mascara_d39.py), com malhas inventadas.
Rodar: python3 -I -B pesquisa/sab_v2/teste_mascara_d39.py"""
import copy
import hashlib
import os
import shutil
import struct
import sys
import tempfile
import zipfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import limites_d39 as LIM  # noqa: E402
import mascara_d39 as M  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

OK, FALHAS = [0], [0]
REGRAS = RG.regras()


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:400])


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


def shp(registros, tipo=5):
    """Os bytes de um .shp de polígonos: registros = [[anel, ...], ...], anel = [(lon, lat), ...] fechado."""
    corpo = b''
    for k, aneis in enumerate(registros):
        pts = [p for a in aneis for p in a]
        ini, n = [], 0
        for a in aneis:
            ini.append(n)
            n += len(a)
        x, y = [p[0] for p in pts], [p[1] for p in pts]
        c = struct.pack('<i4d2i', tipo, min(x), min(y), max(x), max(y), len(aneis), len(pts))
        c += struct.pack(f'<{len(ini)}i', *ini) + b''.join(struct.pack('<2d', *p) for p in pts)
        corpo += struct.pack('>2i', k + 1, len(c) // 2) + c
    return (struct.pack('>7i', 9994, 0, 0, 0, 0, 0, (100 + len(corpo)) // 2) + struct.pack('<2i', 1000, tipo) + b'\0' * 64 + corpo)


def dbf(linhas, campos=(('CD_UF', 2), ('NM_UF', 50), ('SIGLA_UF', 2))):
    """Os bytes de um .dbf com campos de texto; linhas = [{campo: texto}]."""
    tam = 1 + sum(n for _c, n in campos)
    cab = struct.pack('<B3BIHH20x', 3, 124, 1, 1, len(linhas), 33 + 32 * len(campos), tam)
    cab += b''.join(c.encode().ljust(11, b'\0') + b'C' + b'\0' * 4 + bytes([n]) + b'\0' * 15 for c, n in campos) + b'\r'
    return cab + b''.join(b' ' + b''.join(x.get(c, '').encode('latin-1').ljust(n) for c, n in campos) for x in linhas) + b'\x1a'


def malha_uf(pasta, siglas, registros, nome='uf.zip', **k):
    """(caminho, SHA-256) de um ZIP como o BR_UF_2024 do IBGE, com o .shp e o .dbf."""
    cam = os.path.join(pasta, nome)
    with zipfile.ZipFile(cam, 'w') as z:
        z.writestr('BR_UF_2024.shp', shp(registros))
        z.writestr('BR_UF_2024.dbf', dbf([{'CD_UF': str(i), 'NM_UF': 'Pará', 'SIGLA_UF': u} for i, u in enumerate(siglas)], **k))
    with open(cam, 'rb') as f:
        return cam, hashlib.sha256(f.read()).hexdigest()


def malha(pasta, registros, nome='m.zip', membros=('BR.shp',), dados=None):
    cam = os.path.join(pasta, nome)
    with zipfile.ZipFile(cam, 'w') as z:
        for m in membros:
            z.writestr(m, shp(registros) if dados is None else dados)
        z.writestr('BR.prj', 'x')
    with open(cam, 'rb') as f:
        return cam, hashlib.sha256(f.read()).hexdigest()


def quadrado(o, s, l, n):
    return [(o, n), (l, n), (l, s), (o, s), (o, n)]


def pequenas(nl=12, nc=15):
    r = copy.deepcopy(REGRAS)
    r['pixel'] = dict(r['pixel'], linhas=nl, colunas=nc, passo=0.1, origem_oeste=-50.0, origem_norte=-10.0)
    return r


def t_leitura():
    pasta = tempfile.mkdtemp()
    try:
        fora, furo = quadrado(-50, -11, -49, -10), quadrado(-49.7, -10.7, -49.3, -10.3)[::-1]
        cam, sha = malha(pasta, [[fora, furo], [quadrado(-48.8, -10.2, -48.6, -10.0)]])
        r = M.ler_malha(cam, sha)
        confere('dois registros, com os anéis de cada um', [len(x) for x in r] == [2, 1] and r[0][0].tolist() == [list(p) for p in fora]
                and r[0][1].tolist() == [list(p) for p in furo], r)
        erro('SHA-256 diferente: não abre', lambda: M.ler_malha(cam, '0' * 64), 'SHA-256')
        erro('sem dizer o SHA-256, vale o do FONTES.md §7', lambda: M.ler_malha(cam), 'e84c4d4ab199e646')
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'resultados_d39', 'FONTES.md'), encoding='utf-8') as f:
            linha = [x for x in f if x.startswith('| `BR_Pais_2024.zip`')]
        confere('o SHA-256 da malha é o do FONTES.md', len(linha) == 1 and M.MALHA['sha256'] in linha[0], linha)
        cam2, sha2 = malha(pasta, [[fora]], 'dois.zip', ('A.shp', 'B.shp'))
        erro('dois .shp no ZIP', lambda: M.ler_malha(cam2, sha2), '2 arquivos .shp')
        cam3, sha3 = malha(pasta, None, 'curto.zip', dados=shp([[fora]])[:-8])
        erro('.shp cortado', lambda: M.ler_malha(cam3, sha3), 'cortado')
        cam4, sha4 = malha(pasta, None, 'linha.zip', dados=shp([[fora]], 3))
        erro('registro que não é polígono', lambda: M.ler_malha(cam4, sha4), 'esperado polígono')
        cam5, sha5 = malha(pasta, None, 'vazio.zip', dados=shp([]))
        erro('nenhum polígono', lambda: M.ler_malha(cam5, sha5), 'nenhum polígono')
    finally:
        shutil.rmtree(pasta)


def t_dentro():
    rg = pequenas()
    fora, furo = quadrado(-50, -11, -49, -10), quadrado(-49.7, -10.7, -49.3, -10.3)[::-1]
    m = M.dentro([[np.array(fora, float), np.array(furo, float)], [np.array(quadrado(-48.8, -10.2, -48.6, -10.0), float)]], rg)
    quer = np.zeros((12, 15), bool)
    quer[:10, :10] = True
    quer[3:7, 3:7] = False                                              # o buraco não é Brasil
    quer[:2, 12:14] = True
    confere('centro dentro, com buraco e dois registros', (m == quer).all(), m.astype(int))
    # o que decide é o centro: o polígono cobre 40% do pixel sem o centro, e 60% com ele
    m = M.dentro([[np.array(quadrado(-50.0, -10.1, -49.96, -10.0), float)]], rg)
    confere('pixel coberto só no lado oeste, sem o centro: fora', not m.any())
    m = M.dentro([[np.array(quadrado(-50.0, -10.1, -49.94, -10.0), float)]], rg)
    confere('com o centro dentro: dentro', m.sum() == 1 and m[0, 0])
    # polígono torto, contra a conta de um ponto de cada vez
    rng = np.random.default_rng(4)
    ang = np.sort(rng.uniform(0, 2 * np.pi, 60))
    r = rng.uniform(0.2, 0.7, 60)
    p = np.stack([-49.25 + r * np.cos(ang), -10.6 + 0.8 * r * np.sin(ang)], 1)
    p = np.vstack([p, p[:1]])
    m = M.dentro([[p]], rg)

    def ponto(x, y):
        n = 0
        for (x1, y1), (x2, y2) in zip(p, p[1:]):
            if (y1 > y) != (y2 > y) and x1 + (y - y1) * (x2 - x1) / (y2 - y1) < x:
                n += 1
        return n % 2 == 1
    quer = np.array([[ponto(-50 + (j + 0.5) * 0.1, -10 - (i + 0.5) * 0.1) for j in range(15)] for i in range(12)])
    confere('polígono torto: igual ao ponto a ponto', (m == quer).all() and 10 < m.sum() < 170, m.sum())
    try:
        from rasterio import features, transform
    except ImportError:
        return
    rio = features.geometry_mask([{'type': 'Polygon', 'coordinates': [p.tolist()]}], (12, 15),
                                 transform.Affine(0.1, 0, -50, 0, -0.1, -10), invert=True)
    confere('polígono torto: igual ao rasterio (centro do pixel)', (m == rio).all(), int((m != rio).sum()))


def t_continental():
    m = np.zeros((8, 10), bool)
    m[1:5, 1:5] = True
    m[5, 5] = True                                                       # encosta só na diagonal: fica
    m[0, 9] = m[7, 8] = True                                             # ilhas: saem
    f, n = M.continental(m)
    quer = m.copy()
    quer[0, 9] = quer[7, 8] = False
    confere('ilhas fora, diagonal dentro, com a contagem', (f == quer).all() and n == 2, (n, f.astype(int)))
    confere('a entrada não muda', m[0, 9])
    erro('nenhum pixel', lambda: M.continental(np.zeros((3, 3), bool)), 'nenhum pixel')


def t_grade_de_verdade():
    """A grade de 452 × 391 e a máscara do SAB_V1, que está no repositório."""
    v1 = np.isfinite(np.load(M.CAPA)['pr'])
    m = np.zeros((391, 452), bool)
    li, co = np.nonzero(v1)
    m[li - 1, co + 1] = True                                             # as duas grades: 1 linha e 1 coluna de diferença
    c = M.compara(m, REGRAS)
    confere('a máscara do SAB_V1 encaixa na grade do SAB_V2', c == {'pixels_do_SAB_V1': 72042, 'só_nesta': 0, 'só_no_SAB_V1': 0}, c)
    k = int(np.flatnonzero(m[200])[0])
    m[200, k] = False
    m[0, 0] = m[0, 1] = True
    c = M.compara(m, REGRAS)
    confere('as diferenças são contadas dos dois lados', (c['só_nesta'], c['só_no_SAB_V1']) == (2, 1), c)
    # Brasília dentro e o pixel dela no lugar da BP-1
    import pixel_d39 as PX
    col, lin = PX.pixel(-15.78, -47.93, REGRAS)
    m = M.dentro([[np.array(quadrado(-48.0, -16.0, -47.8, -15.6), float)]], REGRAS)
    confere('o pixel é o da BP-1', m[lin, col] and m.sum() in (6, 8), (lin, col, m.sum()))
    outra = copy.deepcopy(REGRAS)
    outra['pixel']['origem_oeste'] = -74.04
    erro('grades que não se encaixam', lambda: M.compara(m, outra), 'não se encaixam')
    pasta = tempfile.mkdtemp()
    try:
        cam, sha = malha(pasta, [[quadrado(-60, -20, -50, -10)], [quadrado(-32.6, -4.0, -32.3, -3.7)]])
        m, rel = M.mascara_do_brasil(cam, REGRAS, sha)
        confere('mascara_do_brasil: tudo junto, ilha fora', m.shape == (391, 452) and rel['pixels'] == int(m.sum()) and
                9900 < rel['pixels'] < 10100 and rel['fora_da_grade_continental'] in (9, 6, 12) and
                rel['só_nesta'] + rel['pixels_do_SAB_V1'] - rel['só_no_SAB_V1'] == rel['pixels'], rel)
    finally:
        shutil.rmtree(pasta)


def t_regiao():
    rg = pequenas()
    rng = np.random.default_rng(8)
    cad = []
    for k, uf in enumerate(['PR', 'São Paulo', None, 'BA', 'DF', 'pará', 'XX', 'PR', 'MG', 'RS', 'TO', 'GO']):
        cad.append({'estação': f'E{k:02d}', 'latitude': float(rng.uniform(-11.3, -9.9)), 'longitude': float(rng.uniform(-50.1, -48.4)),
                    'UF': uf, 'guardada': k == 0})
    m = np.ones((12, 15), bool)
    m[3, 4] = False
    r = M.regiao_dos_pixels(m, cad, rg)
    confere('fora da máscara: None', r[3, 4] is None and all(x is not None for x in r[m]))
    ruins = 0
    for lin, col in np.argwhere(m):
        e = {'estação': 'pixel', 'latitude': -10 - (lin + 0.5) * 0.1, 'longitude': -50 + (col + 0.5) * 0.1, 'UF': None}
        ruins += LIM._regioes(cad + [e], rg)['pixel'] != r[lin, col]
    confere('igual à RE-1 do limites_d39 numa estação sem UF no centro do pixel', ruins == 0 and len(set(r[m])) >= 4, (ruins, set(r[m])))
    dois = [dict(cad[0], estação='B', latitude=-10.05, longitude=-49.95, UF='PR'),
            dict(cad[0], estação='A', latitude=-10.05, longitude=-49.95, UF='BA')]
    confere('empate: a primeira na ordem OC-1', set(M.regiao_dos_pixels(m, dois, rg)[m]) == {'Nordeste'})
    erro('ninguém com UF', lambda: M.regiao_dos_pixels(m, [dict(cad[2])], rg), 'nenhuma estação com UF')


def t_estados():
    """[24/12/2026] item 13 do código único (RX-1): a região pela malha de estados do IBGE."""
    rg = pequenas()
    ufs = sorted(rg['uf']['siglas'])
    caixa = {}
    for k, u in enumerate(ufs):                                          # 27 retângulos: 9 colunas × 3 linhas, sem sobra entre eles
        o, n = -50 + (k % 9) / 6, -10 - 0.4 * (k // 9)
        caixa[u] = [quadrado(o, n - 0.4, o + 1 / 6, n)]
    ultima = ufs[-1]
    caixa[ultima] = [quadrado(-50 + 8 / 6, -11.1, -48.5, -10.8)]         # o último deixa um vão no sul
    m = np.ones((12, 15), bool)
    m[0, 0] = False
    rx = np.full((12, 15), 'Sul', object)
    rx[0, 0] = None
    pasta = tempfile.mkdtemp()
    try:
        ordem = ufs[::-1]                                                 # a ordem do arquivo não importa
        cam, sha = malha_uf(pasta, ordem, [caixa[u] for u in ordem])
        r, conta = M.regiao_pela_malha(m, cam, sha, rx, rg)
        quer = rx.copy()
        for u in ufs:
            for lin, col in np.argwhere(m & M.dentro([[np.array(a, float) for a in caixa[u]]], rg)):
                quer[lin, col] = rg['uf']['UF_REG'][rg['uf']['siglas'][u]]
        vao = int((np.isin(np.arange(12), [11])[:, None] & (np.arange(15) >= 13) & m).sum())
        confere('a região de cada pixel é a do estado em que o centro cai', (r[m] == quer[m]).all() and r[0, 0] is None and len(set(r[m])) == 5, set(r[m]))
        muda = int((r[m] != rx[m]).sum())
        confere('contagens: quantos mudam, em número e em %, e de onde para onde', conta['pixels_com_outra_região'] == muda > 0 and
                conta['pixels_com_outra_região_%'] == round(100 * muda / 179, 2) and sum(v for k, v in conta.items() if '→' in k) == muda, conta)
        confere('o pixel que não cai em nenhum estado fica com a região de antes, contado', conta['pixels_fora_de_todos_os_estados'] == vao == 2 and r[11, 14] == 'Sul', conta)
        confere('a entrada não muda', (rx[m] == 'Sul').all())
        erro('SHA-256 diferente', lambda: M.regiao_pela_malha(m, cam, '0' * 64, rx, rg), 'SHA-256')
        cam, sha = malha_uf(pasta, ufs[:-1], [caixa[u] for u in ufs[:-1]], 'falta.zip')
        erro('falta um estado', lambda: M.regiao_pela_malha(m, cam, sha, rx, rg), '26 siglas')
        cam2, sha2 = malha_uf(pasta, ['XX'] + ufs[1:], [caixa[u] for u in ufs], 'xx.zip')
        erro('sigla desconhecida', lambda: M.regiao_pela_malha(m, cam2, sha2, rx, rg), 'XX')
        cam3, sha3 = malha_uf(pasta, ufs, [caixa[u] for u in ufs], 'sem.zip', campos=(('CD_UF', 2), ('NM_UF', 50)))
        erro('sem o campo da sigla', lambda: M.regiao_pela_malha(m, cam3, sha3, rx, rg), 'SIGLA_UF')
        cam4, sha4 = malha_uf(pasta, ufs, [caixa[ufs[1]]] + [caixa[u] for u in ufs[1:]], 'dobra.zip')
        erro('dois estados no mesmo pixel', lambda: M.regiao_pela_malha(m, cam4, sha4, rx, rg), 'mais de um estado')
    finally:
        shutil.rmtree(pasta)


if __name__ == '__main__':
    for t in (t_leitura, t_dentro, t_continental, t_grade_de_verdade, t_regiao, t_estados):
        t()
    print(f'{OK[0]} ok, {FALHAS[0]} falhas')
    sys.exit(1 if FALHAS[0] else 0)
