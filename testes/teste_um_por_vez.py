import sys, os, tempfile; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pesquisa'))
import um_por_vez as U
arq=os.path.join(tempfile.mkdtemp(),'x.csv'); chamadas=[]
def pedir(it):
    chamadas.append(it['id'])
    if it['id']==3 and chamadas.count(3)==1: raise RuntimeError('memória')
    return {'v': it['id']*2}
U.ESPERAS=(0,0,0,0)
d=U.baixar([{'id':i} for i in range(5)], pedir, arq, chave=lambda it:{'id':it['id']}, log=lambda *a:None)
assert list(d.v)==[0,2,4,6,8] and chamadas==[0,1,2,3,3,4], chamadas
chamadas.clear(); d=U.baixar([{'id':i} for i in range(6)], pedir, arq, chave=lambda it:{'id':it['id']}, log=lambda *a:None)
assert chamadas==[5] and len(d)==6, chamadas
print('ok')
