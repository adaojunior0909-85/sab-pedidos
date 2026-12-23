"""Teste do leitor das altitudes do SRTM das estações (altitude_srtm_d39.py), com arquivos inventados.
Rodar: python3 -I -B pesquisa/sab_v2/teste_altitude_srtm_d39.py"""
import csv
import hashlib
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import admissao_d39 as ADM  # noqa: E402
import altitude_srtm_d39 as A  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

OK, FALHAS = [0], [0]
CAD, BR = 'cadastro do sorteio', 'BR-DWGD (pr.npz)'


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:500])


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


LINHAS = [(CAD, 'INMET convencional', '83001', '-10.0', '-50.0', '300', '305.5', '-5.5', 'confere'),
          (CAD, 'INMET convencional', '83490', '-18.02', '-41.02', '237', '700', '', 'confere'),
          (CAD, 'INMET convencional', '83615', '-20.45', '-50.75', '316', '245', '', 'confere'),
          (CAD, 'ANA convencional', '83490', '-9', '-45', '', '120', '', 'altitude do modelo'),
          (CAD, 'GHCNh', 'BRX1', '-3.8', '-32.4', '50', '', '', 'sem SRTM'),
          (BR, 'BR-DWGD chuva', '0', '-10', '-50', '', '111', '', 'altitude do modelo'),
          (BR, 'BR-DWGD chuva', '1', '-11', '-50', '', '112', '', 'altitude do modelo')]


def grava(pasta, linhas, nome='a.csv', campos=A.CAMPOS):
    cam = os.path.join(pasta, nome)
    with open(cam, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(campos)
        w.writerows(linhas)
    return cam, hashlib.sha256(open(cam, 'rb').read()).hexdigest()


pasta = tempfile.mkdtemp(prefix='srtm_')
try:
    cam, sha = grava(pasta, LINHAS)
    srtm, rel = A.ler(cam, sha)
    confere('só as linhas do cadastro, por rede e estação', set(srtm) == {(x[1], x[2]) for x in LINHAS if x[0] == CAD}, srtm)
    confere('as do BR-DWGD não entram e são contadas', rel == {'lidas': 5, 'ignoradas_BR-DWGD': 2, 'sem_SRTM': 1, 'pontos_corrigidos': 2}, rel)
    confere('o valor do arquivo', srtm[('INMET convencional', '83001')] == 305.5)
    confere('83490 e 83615 do INMET com o SRTM do ponto corrigido', srtm[('INMET convencional', '83490')] == 463.0 and srtm[('INMET convencional', '83615')] == 296.0, srtm)
    confere('o mesmo código em outra rede não muda', srtm[('ANA convencional', '83490')] == 120.0)
    confere('"sem SRTM" vira sem valor', srtm[('GHCNh', 'BRX1')] is None)
    x = ADM.altitude([{'estação': 'BRX1', 'altitude': 50.0}], {'BRX1': srtm[('GHCNh', 'BRX1')]}, RG.regras())[0]
    confere('e a estação segue com a altitude do cadastro e o aviso (ALT-1A)', x['altitude'] == 50.0 and x['aviso'] == 'altitude não verificada', x)
    erro('SHA-256 diferente: para', lambda: A.ler(cam), 'SHA-256')
    confere('o SHA-256 fixado é o do FONTES.md §11', A.SHA256 == 'c23ab2cca6e943ad7aa483c7a626535477ccf781c8fa23ce7453f250ee661277')
    f = lambda linhas, **k: A.ler(*grava(pasta, linhas, 'b.csv', **k))                                          # noqa: E731
    erro('fonte desconhecida: para', lambda: f(LINHAS + [('outra', 'X', '1', '', '', '', '3', '', 'confere')]), 'fonte')
    erro('estação repetida: para', lambda: f(LINHAS + [LINHAS[0]]), 'repetida')
    erro('coluna faltando: para', lambda: f([x[:-1] for x in LINHAS], campos=A.CAMPOS[:-1]), 'coluna')
    erro('valor que não é número: para', lambda: f([LINHAS[0][:6] + ('abc', '', 'confere')]), 'número')
    erro('sem valor, mas sem a situação "sem SRTM": para', lambda: f([LINHAS[0][:6] + ('', '', 'confere')]), 'sem SRTM')
    erro('com valor e a situação "sem SRTM": para', lambda: f([LINHAS[4][:6] + ('7', '', 'sem SRTM')]), 'sem SRTM')
    novo = os.path.join(pasta, 'so_cadastro.csv')
    s2 = A.so_do_cadastro(cam, novo, sha)
    texto = open(novo, encoding='utf-8').read()
    confere('o arquivo só com as linhas do cadastro dá o mesmo, com SHA-256 próprio', 'BR-DWGD' not in texto and A.ler(novo, s2)[0] == srtm and s2 != sha
            and A.ler(novo, s2)[1]['ignoradas_BR-DWGD'] == 0, texto[:200])
    erro('não regrava por cima', lambda: A.so_do_cadastro(cam, novo, sha), 'já existe')
finally:
    shutil.rmtree(pasta)
print(f'{OK[0]} ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
