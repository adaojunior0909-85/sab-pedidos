# Testes da rotina única que junta os artefatos 'grandes-*' (pesquisa/artefatos_grandes.py), sem rede: um 'gh' falso
# no PATH responde a lista de artefatos e entrega zips feitos aqui. Rodar: python testes/teste_artefatos_grandes.py
import json
import os
import shutil
import stat
import sys
import tempfile
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'pesquisa'))
import artefatos_grandes as ag  # noqa: E402

falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


T = tempfile.mkdtemp(prefix='teste_grandes_')
try:
    zips = os.path.join(T, 'zips')
    os.makedirs(zips)
    for nome, arquivos in {'1': {'d17/a.npz': 'novo', 'd23/b.npz': 'b'}, '2': {'d17/a.npz': 'velho', 'd17/c.npz': 'c'}}.items():
        with zipfile.ZipFile(os.path.join(zips, nome + '.zip'), 'w') as z:
            for k, v in arquivos.items():
                z.writestr(k, v)
    lista = {'artifacts': [
        {'id': 1, 'name': 'grandes-1', 'expired': False, 'created_at': '2026-12-03T10:00:00Z'},
        {'id': 2, 'name': 'grandes-2', 'expired': False, 'created_at': '2026-12-02T10:00:00Z'},
        {'id': 3, 'name': 'grandes-3', 'expired': False, 'created_at': '2026-12-01T10:00:00Z'},   # nunca baixa
        {'id': 4, 'name': 'grandes-4', 'expired': True, 'created_at': '2026-12-04T10:00:00Z'},
        {'id': 5, 'name': 'outro-5', 'expired': False, 'created_at': '2026-12-04T10:00:00Z'}]}
    json.dump(lista, open(os.path.join(T, 'lista.json'), 'w'))
    bin_ = os.path.join(T, 'bin')
    os.makedirs(bin_)
    gh = os.path.join(bin_, 'gh')
    open(gh, 'w').write(f'''#!{sys.executable}
import sys, os
url = sys.argv[2]
open({os.path.join(T, 'chamadas.txt')!r}, 'a').write(url + '\\n')
if 'per_page' in url:
    sys.stdout.write(open({os.path.join(T, 'lista.json')!r}).read())
else:
    i = url.split('/')[-2]
    p = os.path.join({zips!r}, i + '.zip')
    if not os.path.exists(p):
        sys.exit(1)
    sys.stdout.buffer.write(open(p, 'rb').read())
''')
    os.chmod(gh, os.stat(gh).st_mode | stat.S_IEXEC)
    os.environ['PATH'] = bin_ + os.pathsep + os.environ['PATH']
    os.environ['GITHUB_REPOSITORY'] = 'dono/repo'
    ag.time.sleep = lambda s: None
    ag.GRANDES = os.path.join(T, 'grandes')

    print('[fora do GitHub não faz nada]')
    os.environ.pop('GITHUB_ACTIONS', None)
    confere(ag.restaurar({'d17'}) == [] and not os.path.exists(ag.GRANDES), 'sem GITHUB_ACTIONS: não baixa nada')

    print('[no GitHub]')
    os.environ['GITHUB_ACTIONS'] = 'true'
    marca = os.path.join(ag.GRANDES, 'd17', '.restaurado')
    pulados = ag.restaurar('d17', marca=marca)
    g = ag.GRANDES
    confere(open(os.path.join(g, 'd17', 'a.npz')).read() == 'novo', 'arquivo repetido: fica o do artefato mais novo')
    confere(os.path.exists(os.path.join(g, 'd17', 'c.npz')), 'junta os arquivos de todos os artefatos')
    confere(not os.path.exists(os.path.join(g, 'd23')), 'só as pastas pedidas')
    confere(pulados == ['grandes-3'], 'o artefato que não baixa é pulado e listado')
    chamadas = open(os.path.join(T, 'chamadas.txt')).read()
    confere('/4/zip' not in chamadas and '/5/zip' not in chamadas, 'ignora vencidos e os que não são grandes-*')
    confere(chamadas.count('/3/zip') == 4, 'tenta 4 vezes antes de pular')
    confere(os.path.exists(marca) and not os.path.exists(os.path.join(g, 'art.zip')), 'grava a marca e apaga o zip')

    open(os.path.join(g, 'd17', 'a.npz'), 'w').write('local')
    open(os.path.join(T, 'chamadas.txt'), 'w').close()
    ag.restaurar({'d17'}, marca=marca)
    confere(open(os.path.join(T, 'chamadas.txt')).read() == '', 'com a marca: não baixa de novo')
    ag.restaurar({'d17', 'd23'})
    confere(open(os.path.join(g, 'd17', 'a.npz')).read() == 'local', 'nunca sobrescreve um arquivo que já existe')
    confere(os.path.exists(os.path.join(g, 'd23', 'b.npz')), 'sem marca: baixa de novo e junta a pasta nova')

    print('[arquivos exigidos]')
    confere(ag.restaurar({'d23'}, exigidos=['d23/*.npz']) == ['grandes-3'], 'exigido presente: segue')
    try:
        ag.restaurar({'d23'}, exigidos=['d99/*.npz'])
        confere(False, 'exigido faltando deveria parar')
    except RuntimeError as e:
        confere('d99/*.npz' in str(e) and 'grandes-3' in str(e), 'exigido faltando: para com o que falta e o que não baixou')
finally:
    shutil.rmtree(T, ignore_errors=True)

print()
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} TESTE(S) FALHARAM')
sys.exit(1 if falhas else 0)
