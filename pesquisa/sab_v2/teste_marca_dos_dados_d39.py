"""Teste da marca dos dados depois do controle de qualidade (pedacos_d39.impressao), que impede juntar partes feitas de dados diferentes.
Rodar: python3 -I -B pesquisa/sab_v2/teste_marca_dos_dados_d39.py"""
import copy
import os
import shutil
import subprocess
import sys
import tempfile
import types

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_c = os.path.join(AQUI, 'teste_programa_fase1_d39.py')                   # os ajudantes e os dados inventados, sem rodar os testes dele
T = types.ModuleType('T')
T.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_p0,')[0], _c, 'exec'), T.__dict__)
PG, TF, PD = T.PG, T.TF, T.PG.PD
falhas = 0
pastas = []


def confere(nome, cond, extra=''):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + nome + ('' if cond else f'  {str(extra)[:300]}'))
    falhas += not cond


def nova():
    pastas.append(tempfile.mkdtemp(prefix='marca_'))
    return pastas[-1]


def entradas():
    leitura, extras, _ev = T.leitura_e_extras()
    extras = dict(extras, camadas=T.aprova_tudo(leitura), camada_da_estação=T.camadas_de(leitura), covariaveis_estacao={'precipitação': {}})
    return leitura, extras


def uma(pasta, **mais):
    leitura, extras = entradas()
    return T.rodar(leitura, dict(extras, até='normais', **mais), TF.REGRAS, pasta)[0]


def tudo():
    a = nova()
    uma(a)
    fase = PG.carrega(a, 'P1-P6')
    marca = PG.carrega(a, PG.MARCA_DOS_DADOS)
    confere('a rodada guarda a marca dos dados numa parte pequena', marca == PD.impressao(fase) and len(marca) == 64)
    outro = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), 'marca'], capture_output=True, text=True,
                           env=dict(os.environ, PYTHONHASHSEED='123')).stdout.split()
    confere('a mesma em outro processo, com outra ordem dos conjuntos', outro[-1:] == [marca], outro[-1:])

    def muda(f):
        x = copy.deepcopy(fase)
        f(x)
        return PD.impressao(x)

    def primeira_serie(x):
        return x['séries_da_grade'][sorted(x['séries_da_grade'], key=repr)[0]]

    def soma(x, v):
        primeira_serie(x).valor[0] += v
    confere('muda se um valor de uma série mudar', muda(lambda x: soma(x, 0.5)) != marca)
    confere('a última casa de um número não muda a marca', muda(lambda x: soma(x, 1e-12)) == marca)

    def outra_marca(x):
        q = x['etapas']['qc']
        m = next(v for v in (q.values() if isinstance(q, dict) else [q]) if hasattr(v, 'linhas')) if not hasattr(q, 'linhas') else q
        um = next(m.linhas())
        m.append(dict(um, data_inicial=um['data_final'], data_final=um['data_final'], código='INVENTADO'))
    confere('muda se o controle de qualidade marcar um dia a mais', muda(outra_marca) != marca)
    confere('as mensagens de aviso não entram', muda(lambda x: x['avisos'].append('outro aviso')) == marca)
    try:
        PD.impressao({'x': object()})
        confere('tipo que não se sabe ler: para', False)
    except TypeError:
        confere('tipo que não se sabe ler: para', True)

    # o mesmo pedido, noutra máquina, em que o controle de qualidade dá outra coisa
    b = nova()
    real = PG.V.fase1

    def outra_maquina(*x, **k):
        out = real(*x, **k)
        primeira_serie(out).valor[0] += 0.5
        return out
    PG.V.fase1 = outra_maquina
    try:
        uma(b)
    finally:
        PG.V.fase1 = real
    junta = nova()
    so = lambda nome: nome == PG.MARCA_DOS_DADOS                                                                   # noqa: E731
    PG.junta_manifestos(junta, [a], so=so)
    try:
        PG.junta_manifestos(junta, [b], so=so)
        confere('juntar partes de dados diferentes: para', False)
    except ValueError as e:
        confere('juntar partes de dados diferentes: para', PG.MARCA_DOS_DADOS in str(e), e)
    c = nova()
    PG.junta_manifestos(c, [b], so=so)
    r = uma(c)
    confere('rodada com marca trazida que não é a dos seus dados: para na P1-P6', r['parou_em'] == 'P1-P6' and 'controle de qualidade' in r['paradas'][0],
            (r['parou_em'], r['paradas']))
    d = nova()
    PG.junta_manifestos(d, [a], so=so)
    r = uma(d)
    confere('com a marca certa, segue', r['parou_em'] == 'normais', (r['parou_em'], r['paradas']))


if sys.argv[1:] == ['marca']:
    p = nova()
    uma(p)
    print(PG.carrega(p, PG.MARCA_DOS_DADOS))
    shutil.rmtree(p)
    sys.exit(0)
try:
    tudo()
except Exception as e:  # noqa: BLE001
    import traceback
    confere('exceção', False, repr(e))
    traceback.print_exc()
finally:
    for x in pastas:
        shutil.rmtree(x, ignore_errors=True)
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
