"""Teste sintético da celula_marcas_vz1.py: cadastro e listas inventados, com o código desta cópia do repositório.
Uso: python3 teste_celula_marcas_vz1.py. Sem internet, sem Drive, sem Earth Engine."""
import contextlib, hashlib, importlib.util, io, json, os, shutil, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CODIGO = os.path.join(os.path.dirname(AQUI), 'sab_v2')
sp = importlib.util.spec_from_file_location('cel', os.path.join(AQUI, 'celula_marcas_vz1.py'))
C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
R = tempfile.mkdtemp(); ok = True


def conf(nome, cond):
    global ok
    ok &= bool(cond); print('✅' if cond else '❌', nome)


def para(f, *a):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            f(*a)
        return ''
    except SystemExit as e:
        return str(e)


try:
    cad, listas, saida = os.path.join(R, 'cad.csv'), os.path.join(R, 'listas'), os.path.join(R, 'marcas')
    open(cad, 'w', encoding='utf-8').write('rede,estação,latitude,longitude\nANA,1,-10.0,-50.0\nANA,2,-20.0,-45.0\n')
    os.makedirs(listas)
    for m in (1, 2):
        with open(os.path.join(listas, f'global.stationsUsed.1981.{m:02d}.csv'), 'w') as f:
            f.write('latitude,longitude\n' + ('-10.001,-50.001\n' if m == 2 else '-33,-60\n'))
    conf('sem o commit: para', 'COMMIT' in para(C.main))
    C.COMMIT = 'a' * 40
    conf('a data final vem preenchida com a da primeira rodada', C.FIM_PS1 == '2025-12-31')         # nota de 24/12/2026
    C.FIM_PS1 = ''
    conf('sem a data final da PS-1: para', 'PS-1' in para(C.main))
    conf('as listas são lidas da subpasta v2.0', C.LISTAS == '/content/drive/MyDrive/SAB_CHIRPS/listas/v2.0')
    conf('data final em outro formato: para', 'PS-1' in para(C.rodar, CODIGO, cad, listas, '31/03/1981', saida))
    conf('sem o cadastro: para', 'cad2' in para(C.rodar, CODIGO, cad + '2', listas, '1981-03-31', saida) or 'não achei' in para(C.rodar, CODIGO, cad + '2', listas, '1981-03-31', saida))
    conf('nenhuma parada deixa arquivo', not os.path.exists(saida))
    t = io.StringIO()
    with contextlib.redirect_stdout(t):
        f = C.rodar(CODIGO, cad, listas, '1981-03-31', saida)
    texto = open(os.path.join(saida, 'MARCAS_CHIRPS.csv'), encoding='utf-8').read()
    conf('as marcas: a de fevereiro e as do mês sem lista', texto == 'rede,estação,ano,mês\nANA,1,1981,2\nANA,1,1981,3\nANA,2,1981,3\n')
    conf('a ficha tem os três SHA-256 e a regra', json.load(open(os.path.join(saida, 'MARCAS_CHIRPS.json'), encoding='utf-8')) == f and
         f['sha256'] == hashlib.sha256(texto.encode()).hexdigest() and f['cadastro_sha256'] == hashlib.sha256(open(cad, 'rb').read()).hexdigest())
    conf('o RESUMO mostra os SHA-256 e o mês sem lista, e nada das listas', f['sha256'] in t.getvalue() and '1981-03' in t.getvalue() and '-33' not in t.getvalue())
    conf('rodar de novo não regrava', 'já existe' in para(C.rodar, CODIGO, cad, listas, '1981-03-31', saida))
finally:
    shutil.rmtree(R)
print('TUDO CERTO' if ok else 'HÁ FALHA')
sys.exit(0 if ok else 1)
