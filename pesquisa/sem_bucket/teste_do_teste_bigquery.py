"""Teste local do teste_bigquery.py: sem rede, sem BigQuery e sem Earth Engine (tudo de mentira)."""
import gzip
import io
import os
import sys
import tempfile
from contextlib import redirect_stdout
from types import SimpleNamespace as NS

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teste_bigquery as t  # noqa: E402

n_ok = 0


def ok(cond, nome):
    global n_ok
    assert cond, nome
    n_ok += 1


def recusa(f, classe, trecho, nome):
    try:
        with redirect_stdout(io.StringIO()):
            f()
    except classe as e:
        ok(trecho in str(e), f'{nome}: {e}')
    else:
        raise AssertionError(f'{nome}: não recusou')


# números inventados
lin, col, b = t.inventa(1)
ok(60000 < lin.size < 80000, f'pixels {lin.size}')
ok(len(b) == 16, 'bandas')
ok(len({int((v == t.TABELA[n.split('_')[0]]['ausente']).sum()) for n, v in b.items()}) > 5, 'máscaras diferentes por banda')
for n, v in b.items():
    q = t.TABELA[n.split('_')[0]]
    lo, hi = t.FAIXA[q['tipo']]
    ok(v.min() >= lo and v.max() <= hi, f'faixa {n}')
    ok({lo, hi} - {q['ausente']} <= set(v.tolist()), f'extremos {n}')

# o centro cai no pixel certo
lon, lat = t.centro(lin, col)
ok((np.floor((lon - t.TRANSFORM[2]) / t.TRANSFORM[0]) == col).all()
   and (np.floor((lat - t.TRANSFORM[5]) / t.TRANSFORM[4]) == lin).all(), 'centro no pixel')

# CSV ida e volta
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, 'a.csv.gz')
    t.escreve_csv(p, lin, col, b)
    with gzip.open(p, 'rt') as f:
        cab = f.readline().strip().replace('"', '').split(',')
        linhas = [x.rstrip('\n').replace('"', '').split(',') for x in f]
ok(cab == ['geo'] + list(b), 'cabeçalho')
ok(len(linhas) == lin.size, 'linhas')
lido = np.array([x[1:] for x in linhas], 'i8')
ok(all((lido[:, k] == b[n]).all() for k, n in enumerate(b)), 'valores do CSV')
x, y = (float(v) for v in linhas[100][0][6:-1].split())
ok(abs(x - lon[100]) < 1e-9 and abs(y - lat[100]) < 1e-9, 'ponto do CSV')

# comparação: igual passa; um pixel, a máscara e a forma são pegos
nomes = list(b)
certas = {n: t.matriz(lin, col, b[n], t.TABELA[n.split('_')[0]]['ausente']) for n in nomes}
ok(t.compara(nomes, certas, {n: v.astype('i4') for n, v in certas.items()}) == {}, 'iguais')
for (i, j), novo in (((lin[5], col[5]), 7), ((1, 1), 0)):
    ruim = {n: v.copy() for n, v in certas.items()}
    ruim[nomes[3]][i, j] = novo
    ok(t.compara(nomes, certas, ruim) == {nomes[3]: 1}, 'um pixel diferente')
ok(t.compara(nomes, certas, {**certas, nomes[0]: certas[nomes[0]][:, ::-1]}).keys() == {nomes[0]}, 'grade virada')
ok(t.compara(nomes, certas, {**certas, nomes[0]: certas[nomes[0]].T}) == {nomes[0]: t.ALTURA * t.LARGURA}, 'forma')


# conferência antes de criar
class Sessao:
    def __init__(self, cobranca, status=200, estado='ENABLED', projeto=t.PROJETO):
        self.a = (cobranca, status, estado, projeto)
        self.urls = []

    def get(self, url):
        self.urls.append(url)
        cobranca, status, estado, projeto = self.a
        if 'billing' in url:
            corpo = {'projectId': projeto, **cobranca} if status == 200 else \
                {'error': {'status': 'PERMISSION_DENIED', 'message': 'SEGREDO', 'details': [{'reason': 'SERVICE_DISABLED'}]}}
            return NS(status_code=status, json=lambda: corpo)
        return NS(status_code=200, json=lambda: {'state': estado})


with redirect_stdout(io.StringIO()):
    s = Sessao({'billingEnabled': False})
    t.confere(s)
ok(len(s.urls) == 3, 'confere as três coisas')
recusa(lambda: t.confere(Sessao({'billingEnabled': True, 'billingAccountName': 'x'})), t.Parou, 'tem conta', 'cobrança ligada')
recusa(lambda: t.confere(Sessao({'billingEnabled': False, 'billingAccountName': 'x'})), t.Parou, 'tem conta', 'conta sem estar ligada')
recusa(lambda: t.confere(Sessao({}, 403)), t.Parou, 'SERVICE_DISABLED', 'sem como saber')
recusa(lambda: t.confere(Sessao({}, projeto='outro')), t.Parou, 'não é deste', 'outro projeto')
recusa(lambda: t.confere(Sessao({}, estado='DISABLED')), t.Parou, 'desligada', 'API desligada')
recusa(lambda: t.confere(Sessao({}, 403, 'DISABLED')), t.Parou, 'desligada', 'mostra tudo de uma vez')
try:
    t.confere(Sessao({}, 403))
except t.Parou as e:
    ok('SEGREDO' not in str(e), 'mensagem do Google fora do LOG')


m = t.limpo('de a.b@gmail.com projeto 123456789012 conta 01ABCD-234567-89ABCD token ya29.x-Y_z 403')
ok(m == 'de <e-mail> projeto <número> conta <conta> token <chave> 403', m)

# a limpeza só apaga o que esta execução criou, e reclama se a tabela ficar
from google.api_core.exceptions import NotFound  # noqa: E402


class Cliente:
    def __init__(self, fica=False):
        self.fica, self.apagadas, self.conjuntos = fica, [], []

    def delete_table(self, ref, not_found_ok):
        self.apagadas.append(ref)

    def get_table(self, ref):
        if not self.fica:
            raise NotFound('x')

    def delete_dataset(self, ref, delete_contents, not_found_ok):
        assert delete_contents is False
        self.conjuntos.append(ref)


c = Cliente()
with redirect_stdout(io.StringIO()):
    t.limpa(c, 'p.meu', ['p.meu.a'])
ok(c.apagadas == ['p.meu.a'] and c.conjuntos == ['p.meu'], 'apaga só o seu')
c = Cliente()
with redirect_stdout(io.StringIO()):
    t.limpa(c, None, [])
ok(c.apagadas == [] and c.conjuntos == [], 'sem criar, não apaga')
with redirect_stdout(io.StringIO()):
    ok(t.limpa(Cliente(True), 'p.meu', ['p.meu.a']) == ['p.meu.a'], 'tabela que ficou')


class Teimoso(Cliente):
    def delete_table(self, ref, not_found_ok):
        if ref.endswith('a'):
            raise RuntimeError('rede')
        super().delete_table(ref, not_found_ok)


c = Teimoso()
with redirect_stdout(io.StringIO()):
    ok(t.limpa(c, 'p.meu', ['p.meu.a', 'p.meu.b']) == ['p.meu.a'], 'diz o que sobrou')
ok(c.apagadas == ['p.meu.b'] and c.conjuntos == ['p.meu'], 'uma falha não impede as outras limpezas')

# interrompido de verdade (TERM e INT) no meio da leitura: a limpeza roda, e a causa aparece
import signal  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402

FILHO = '''
import sys, time
sys.path.insert(0, %r)
import teste_bigquery as t, teste_do_teste_dubles as d
import google.auth.transport.requests as g, google.cloud.bigquery as bq, ee
t.le_credencial = lambda: None
t.confere = lambda s: None
g.AuthorizedSession = lambda c: None
ee.Initialize = lambda *a, **k: None
bq.Client = lambda **k: d.Cliente()
t.carrega = lambda c, b, conj, nome, cam, ba, n, criadas: (criadas.append(conj + '.' + nome), 0)
t.escreve_csv = lambda cam, *a: open(cam, 'w').close()
def dorme(*a):
    print('LENDO', flush=True); time.sleep(60)
t.confere_tabela = dorme
sys.exit(t.main('testar', sys.argv[1]))
''' % os.path.dirname(os.path.abspath(__file__))
for sinal in (signal.SIGINT, signal.SIGTERM):
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, 'm'))
        with open(os.path.join(d, 'm', 'teste_do_teste_dubles.py'), 'w') as f:
            f.write('''
from google.api_core.exceptions import NotFound
class Cliente:
    def create_dataset(self, ds, exists_ok): print('CRIOU', flush=True)
    def delete_table(self, ref, not_found_ok): print('APAGOU TABELA', flush=True)
    def get_table(self, ref): raise NotFound('x')
    def delete_dataset(self, ref, delete_contents, not_found_ok): print('APAGOU CONJUNTO', flush=True)
''')
        p = subprocess.Popen([sys.executable, '-B', '-c', FILHO, d], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                             env={**os.environ, 'PYTHONPATH': os.path.join(d, 'm')})
        antes = ''
        while 'LENDO' not in antes:
            linha = p.stdout.readline()
            assert linha, antes
            antes += linha
        time.sleep(0.2)
        p.send_signal(sinal)
        saida, _ = p.communicate(timeout=20)
        ok(p.returncode == 1 and 'APAGOU TABELA' in saida and 'APAGOU CONJUNTO' in saida and 'interrompido' in saida, saida)

# nada no programa grava no Earth Engine
fonte = open(t.__file__, encoding='utf-8').read()
ok(not any(p in fonte for p in ('Export.', 'startIngestion', 'createAsset', 'copyAsset', 'deleteAsset', 'exportImage')), 'sem gravação')
print(f'{n_ok} conferências, todas certas')
