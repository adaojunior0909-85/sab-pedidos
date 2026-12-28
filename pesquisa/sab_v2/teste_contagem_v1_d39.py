"""Teste da contagem dos pixels do SAB_V1 sem a grade própria e dos vazios pela máscara (contagem_v1_d39.py), só com dados
inventados. Rodar: python3 -I -B pesquisa/sab_v2/teste_contagem_v1_d39.py"""
import csv
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import contagem_v1_d39 as CV  # noqa: E402
import mascara_d39 as M  # noqa: E402

OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:300])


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


# grade inventada de 3 × 4, encaixada na do SAB_V1 (mesma origem e mesmo passo)
REGRAS = {'pixel': {'linhas': 3, 'colunas': 4, 'passo': 0.1, 'origem_oeste': M.CAPA_OESTE, 'origem_norte': M.CAPA_NORTE}}
CURTAS = ('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')

with tempfile.TemporaryDirectory() as d:
    # SAB_V1: 6 pixels com valor dentro da grade nova e 1 fora dela (coluna 5)
    v1 = np.full((6, 6), np.nan)
    for i, j in ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 3), (1, 5)):
        v1[i, j] = 1.0
    capa = os.path.join(d, 'capa.npz')
    np.savez(capa, pr=v1)
    mascara = np.ones((3, 4), bool)
    mascara[0, 2] = False                       # pixel do SAB_V1 fora da máscara
    mascara[2, 3] = False                       # outro
    pasta = os.path.join(d, 'grades')
    os.makedirs(pasta)
    for ano, mes, nd in ((2001, 1, 2), (2001, 2, 3)):
        bandas = {c: np.ones((nd, 3, 4), np.float32) for c in CURTAS}
        for c in CURTAS:
            bandas[c][:, ~mascara] = np.nan
        bandas['pr'][:, 0, 0] = np.nan          # nunca tem precipitação
        bandas['u2'][0, 1, 1] = np.nan          # falta um dia do vento em cada mês
        np.savez(os.path.join(pasta, f'grade_d39_{ano:04d}_{mes:02d}.npz'), **bandas)

    r = CV.conta(mascara, pasta, REGRAS, capa)
    x = {(y['banda'], y['contagem']): y for y in r}
    confere('pixels do SAB_V1', x[('todas', 'pixels do SAB_V1')]['pixels'] == 7, r[:4])
    confere('vazios pela máscara: 2 dentro da grade e 1 fora dela', x[('todas', 'vazios pela máscara')]['pixels'] == 3)
    confere('com a %', x[('todas', 'vazios pela máscara')]['pct_dos_pixels_do_SAB_V1'] == f'{300 / 7:.4f}')
    confere('dentro da máscara', x[('todas', 'dentro da máscara')]['pixels'] == 4)
    confere('precipitação: um pixel sem a grade própria em dia nenhum', x[('pr', 'sem a grade própria em dia nenhum')]['pixels'] == 1)
    confere('e os pixels-dia sem valor', x[('pr', 'pixels-dia sem valor')]['pixels_dia'] == 5
            and x[('pr', 'pixels-dia sem valor')]['pct_dos_pixels_dia'] == f'{100 / 4:.4f}', x[('pr', 'pixels-dia sem valor')])
    confere('vento: falta um dia por mês, mas o pixel tem a grade em outros', x[('u2', 'sem a grade própria em dia nenhum')]['pixels'] == 0
            and x[('u2', 'pixels-dia sem valor')]['pixels_dia'] == 2)
    confere('banda inteira: zero', x[('eto', 'pixels-dia sem valor')]['pixels_dia'] == 0)
    confere('meses lidos', x[('todas', 'meses lidos')]['pixels'] == 2)
    v1b, fora = CV.pixels_do_v1(REGRAS, capa)
    blocos = [CV.soma_meses([os.path.join(pasta, f'grade_d39_2001_{m:02d}.npz')], v1b & mascara) for m in (2, 1)]
    confere('em blocos de meses, a mesma saída', CV.linhas(v1b, fora, mascara, blocos) == r)
    saida = os.path.join(d, 'saida.csv')
    CV.grava(r, saida)
    with open(saida, encoding='utf-8', newline='') as f:
        lidas = list(csv.DictReader(f))
    confere('CSV com uma linha por contagem', len(lidas) == len(r) and lidas[0]['banda'] == 'todas')
    erro('CSV que já existe não é regravado', lambda: CV.grava(r, saida), 'já existe')
    erro('máscara na forma errada', lambda: CV.conta(mascara[:2], pasta, REGRAS, capa), 'máscara')
    erro('pasta sem grades', lambda: CV.conta(mascara, d, REGRAS, capa), 'nenhum mês')
    np.savez(os.path.join(pasta, 'grade_d39_2001_03.npz'), pr=np.ones((1, 3, 4)))
    erro('mês sem uma das 8 bandas', lambda: CV.conta(mascara, pasta, REGRAS, capa), 'banda')

print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
