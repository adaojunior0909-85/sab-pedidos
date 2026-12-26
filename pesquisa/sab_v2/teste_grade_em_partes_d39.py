"""Teste da grade em partes (grade_meses_d39.partes_dos_meses e junta_grade), com os dados inventados do teste_grade_meses_d39.
Rodar: python3 -I -B pesquisa/sab_v2/teste_grade_em_partes_d39.py"""
import csv
import hashlib
import os
import shutil
import sys
import tempfile
import types

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_c = os.path.join(AQUI, 'teste_grade_meses_d39.py')                      # os ajudantes e os dados inventados, sem rodar os testes dele
T = types.ModuleType('T')
T.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_tudo')[0], _c, 'exec'), T.__dict__)
GM, PG, LC, TL, TM, np = T.GM, T.PG, T.LC, T.TL, T.TM, T.np
MESES = [(1980, 11), (1980, 12), (1981, 1), (1981, 2)]      # o satélite inventado acaba em 20/02/1981
pastas = []


def nova():
    pastas.append(tempfile.mkdtemp(prefix='partes_'))
    return pastas[-1]


def manifesto(pasta):
    cam = os.path.join(pasta, PG.MANIFESTO)
    if not os.path.exists(cam):
        return []
    with open(cam, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def confere_tudo():
    T.confere('os meses em blocos seguidos, cada um uma vez', GM.partes_dos_meses(MESES, 2) == [MESES[:2], MESES[2:]] and
              GM.partes_dos_meses(MESES, 9) == [[m] for m in MESES] and GM.partes_dos_meses(MESES, 1) == [MESES], GM.partes_dos_meses(MESES, 2))
    g = GM.partes_dos_meses(GM.MESES, 13)
    T.confere('os 780 meses em 13 blocos de 5 anos', len(g) == 13 and {len(x) for x in g} == {60} and [m for x in g for m in x] == list(GM.MESES))

    rg = T.regras()
    fase, cov = T.fase_e_covariaveis(rg)
    esc = T.escolhas(rg)
    base = nova()
    malha, sha = TM.malha(base, [[TM.quadrado(-51.97, -25.5, -51.42, -25.01)]], 'BR.zip')
    alt = np.random.default_rng(2).uniform(300, 900, (6, 7))
    entrada = {'malha': malha, 'sha256_da_malha': sha, 'altitude_pixel': alt, 'meses': MESES}

    def faz(pasta, ee=None, **mais):
        return T.silencio(lambda: GM.rodar(fase, esc, dict(entrada, **mais), rg, cov, LC.FonteEE(ee or TL.EE()), pasta, PG.parte, PG.chave, 'k1'))
    inteira = faz(nova())
    a, b, junta = nova(), nova(), nova()
    blocos = GM.partes_dos_meses(MESES, 2)
    faz(a, meses=blocos[0])
    faz(b, meses=blocos[1])
    T.erro('só juntar com mês faltando: para e diz quais', lambda: faz(junta, só_juntar=True), '1980-11, 1980-12, 1981-01, 1981-02')
    GM.junta_grade(junta, [a, b])
    T.confere('a junta traz os arquivos dos meses', sorted(os.listdir(os.path.join(junta, os.path.dirname(inteira['meses'][0]['arquivo'])))) ==
              [f'grade_d39_{y}_{m:02d}.npz' for y, m in MESES])
    ee = TL.EE()
    r = faz(junta, ee=ee, só_juntar=True)
    T.confere('a grade juntada é igual à rodada inteira, sem ler o Earth Engine de novo', r['meses'] == inteira['meses'] and not ee.pedidos,
              ([x['sha256'][:8] for x in r['meses']], [x['sha256'][:8] for x in inteira['meses']], len(ee.pedidos)))
    n = len(manifesto(junta))
    GM.junta_grade(junta, [a, b])
    T.confere('juntar de novo não duplica', len(manifesto(junta)) == n)

    estragada, outra = nova(), nova()
    shutil.copytree(b, estragada, dirs_exist_ok=True)
    mes = os.path.join(estragada, inteira['meses'][3]['arquivo'])
    with open(mes, 'ab') as f:
        f.write(b'x')
    T.erro('arquivo do mês trocado na origem: para antes de escrever', lambda: GM.junta_grade(outra, [a, estragada]), 'SHA-256')
    T.confere('e nada fica na pasta de destino', not manifesto(outra) and not os.path.isdir(os.path.join(outra, 'grade')))
    os.remove(mes)
    T.erro('mês sem o arquivo na origem: para', lambda: GM.junta_grade(outra, [estragada]), 'arquivo do mês')


try:
    confere_tudo()
except Exception as e:  # noqa: BLE001
    import traceback
    T.FALHAS[0] += 1
    print('FALHOU (exceção)', repr(e))
    traceback.print_exc()
finally:
    for x in pastas:
        shutil.rmtree(x, ignore_errors=True)
print(f'{T.OK[0]} conferências ok, {T.FALHAS[0]} falhas')
sys.exit(1 if T.FALHAS[0] else 0)
