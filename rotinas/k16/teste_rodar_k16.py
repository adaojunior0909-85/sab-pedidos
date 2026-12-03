# Teste offline do embrulho da K16 no GitHub (rodar_k16.py): sem Earth Engine e sem Drive de verdade.
#     python3 -I rotinas/k16/teste_rodar_k16.py
import os
import sys
import tempfile
import urllib.parse
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rodar_k16 as r  # noqa: E402

falhas = 0


def confere(c, t):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + t)
    falhas += 0 if c else 1


# 1. a troca da pasta do Drive é de uma linha só e não mexe em mais nada
src = r.fonte_k16('/tmp/x/drive/MyDrive')
orig = open(r.K16, encoding='utf-8').read()
confere("DRIVE = '/tmp/x/drive/MyDrive'\n" in src and r.LINHA_DRIVE not in src, 'DRIVE trocado pela pasta local')
dif = [(a, b) for a, b in zip(orig.splitlines(), src.splitlines()) if a != b]
confere(len(dif) == 1 and len(orig.splitlines()) == len(src.splitlines()), 'só uma linha muda na memória')
confere("versao: '2026.12.3'" in src, 'a K16 embute o painel 2026.12.3 (o que está no ar)')

# 2. o Colab falso
d = tempfile.mkdtemp()
m = r.colab_falso(os.path.join(d, 'drive', 'MyDrive'))
sys.modules.update(m)
from google.colab import drive, files  # noqa: E402
drive.mount('/content/drive')
confere(os.path.isdir(os.path.join(d, 'drive', 'MyDrive')), 'drive.mount cria a pasta local')
confere(files.download('qualquer.zip') is None, 'files.download não faz nada')

# 3. o vigia do Drive (API simulada, com duas páginas)
desde = datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc)
q = r.consulta_k16(desde)
confere("name contains 'K16_'" in q and "createdTime > '2026-12-03T12:00:00'" in q and 'trashed = false' in q,
        'busca: só CSV K16_ desta execução, fora da lixeira')
paginas = {None: {'files': [{'id': 'a', 'name': 'K16_x_A1__P.csv', 'parents': ['p1']}], 'nextPageToken': 't2'},
           't2': {'files': [{'id': 'b', 'name': 'K16_x_E1__Q.csv', 'parents': ['p2']},
                            {'id': 'c', 'name': '../K16_fuga.csv', 'parents': ['p2']}]}}
pastas = {'p1': 'K16_teste_2026.12.01', 'p2': 'K16_teste_2026.12.01'}
chamadas = {'pasta': 0, 'bytes': 0}


def get_json(url):
    u = urllib.parse.urlparse(url)
    if u.path.endswith('/files'):
        tok = urllib.parse.parse_qs(u.query).get('pageToken', [None])[0]
        return paginas[tok]
    chamadas['pasta'] += 1
    return {'name': pastas[u.path.rsplit('/', 1)[1]]}


def get_bytes(url):
    chamadas['bytes'] += 1
    return ('conteudo ' + urllib.parse.urlparse(url).path.rsplit('/', 1)[1]).encode()


local = os.path.join(d, 'drive', 'MyDrive')
cache = {}
n = r.espelhar(get_json, get_bytes, desde, local, cache)
alvo = os.path.join(local, 'K16_teste_2026.12.01')
confere(n == 3 and sorted(os.listdir(alvo)) == ['K16_fuga.csv', 'K16_x_A1__P.csv', 'K16_x_E1__Q.csv'],
        'copia as duas páginas para MeuDrive/<pasta>/ (nome sem caminho, nada sai da pasta)')
confere(open(os.path.join(alvo, 'K16_x_A1__P.csv')).read() == 'conteudo a', 'conteúdo do arquivo do Drive')
confere(chamadas['pasta'] == 2, 'nome da pasta lido uma vez por pasta')
n2 = r.espelhar(get_json, get_bytes, desde, local, cache)
confere(n2 == 0 and chamadas['bytes'] == 3 and chamadas['pasta'] == 2, 'segunda passada não baixa de novo')
confere(not any(f.endswith('.parcial') for f in os.listdir(alvo)), 'nenhum arquivo pela metade fica na pasta')

# 4. guardar no repositório: sem zip e sem arquivo grande demais
t = tempfile.mkdtemp()
p = os.path.join(t, 'validacao_K16_20261203_1200')
os.makedirs(p)
for nome, tam in (('LOG_K16.txt', 10), ('K16_resultados.csv', 10), ('validacao.zip', 10), ('grande.csv', 0)):
    with open(os.path.join(p, nome), 'wb') as h:
        h.write(b'x' * tam)
limite = r.LIMITE_MB
r.LIMITE_MB = 0
with open(os.path.join(p, 'grande.csv'), 'wb') as h:
    h.write(b'x' * 2048)
dest = os.path.join(tempfile.mkdtemp(), 'k16', '2026-12-03')
cop = r.guardar(t, dest)
r.LIMITE_MB = limite
confere(cop == [], 'com limite 0 MB nada com conteúdo é copiado')
cop = r.guardar(t, dest)
confere(sorted(cop) == ['K16_resultados.csv', 'LOG_K16.txt', 'grande.csv'] and 'validacao.zip' not in os.listdir(dest),
        'guarda LOG e CSV, deixa o zip de fora')

print('\nTODOS OS TESTES PASSARAM' if not falhas else f'\n{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
