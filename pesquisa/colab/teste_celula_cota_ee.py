"""Teste sintético da celula_cota_ee.py, com Earth Engine de mentira. Uso: python3 teste_celula_cota_ee.py"""
import ast, importlib.util, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('cel', os.path.join(AQUI, 'celula_cota_ee.py'))
C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
ok = True
def conf(n, c):
    global ok
    ok &= bool(c); print('✅' if c else '❌', n)
R = C.RAIZ
ARV = {R: [{'name': f'{R}/B', 'type': 'FOLDER'}, {'name': f'{R}/A', 'type': 'IMAGE_COLLECTION'}, {'name': f'{R}/t', 'type': 'TABLE'},
           {'name': f'{R}/Z', 'type': 'IMAGE_COLLECTION'}, {'name': f'{R}/ZZ', 'type': 'FOLDER'}],
       f'{R}/A': [{'name': f'{R}/A/{i}', 'type': 'IMAGE', 'sizeBytes': '10'} for i in range(2500)],
       f'{R}/B': [{'name': f'{R}/B/C', 'type': 'IMAGE_COLLECTION'}], f'{R}/B/C': [{'name': 'x', 'type': 'IMAGE'}]}
class ee:
    class data:
        @staticmethod
        def listAssets(q):
            if q['parent'] not in ARV: raise Exception('sem acesso')
            i = int(q.get('pageToken', 0)); l = ARV[q['parent']]
            r = {'assets': l[i:i + q['pageSize']]}
            if i + q['pageSize'] < len(l): r['nextPageToken'] = str(i + q['pageSize'])
            return r
c = C.contar(ee)
conf('conta com páginas, pasta e coleção que não abre', c[0] == ('A', 2500, 25000) and c[1] == ('B/C', 1, 0) and c[2][:2] == ('Z', None) and c[3][:2] == ('ZZ (pasta)', None))
def q(n, b): return {'asset_count': {'usage': n, 'limit': 50000}, 'asset_size': {'usage': b, 'limit': 268435456000}}
t = '\n'.join(C.quadro(q(28603, 117048703685), c, 'agora'))
conf('780 meses; 23.741 dias dão 43,66 GB', C.MESES == 780 and abs(C.BYTES_V2 - 57005100 / 31 * 23741) < 1)
conf('com a leitura do COTA_EE, cabe com a cópia das mensais', 'com uma cópia de cada mensal (ainda sem decisão): 1.626 assets e cerca de 87,31 GB: cabe' in t)
conf('com diárias e a cópia de todas: 24.618 assets não cabem', 'guardada: 24.618 assets e cerca de 87,37 GB: NÃO CABE, faltam 3.221 assets' in t)
conf('livres certos', 'livres 21.397' in t and 'livres 151,39 GB' in t)
t = '\n'.join(C.quadro(q(28603, 268435456000 - 50 * 10**9), c, 'agora'))
conf('50 GB livres: cabe sem a cópia, não cabe com ela', 'cerca de 43,66 GB: cabe' in t and '87,31 GB: NÃO CABE, faltam 37,31 GB' in t)
nomes = {n.attr for n in ast.walk(ast.parse(open(C.__file__, encoding='utf-8').read())) if isinstance(n, ast.Attribute)}
conf('nenhuma função de escrita do Earth Engine no código', not {x for x in nomes if x.startswith(('create', 'delete', 'copy', 'rename', 'update', 'start', 'set', 'export', 'Export', 'batch'))})
print('RESULTADO:', 'PASSOU' if ok else 'NÃO PASSOU'); sys.exit(0 if ok else 1)
