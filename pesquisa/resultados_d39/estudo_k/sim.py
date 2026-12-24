import sys,math,json,time,importlib
import numpy as np
from datetime import date,timedelta
import teste_qc_d39 as T
P='precipitação'; R='INMET convencional'
D0=date(2001,1,1); ND=(date(2009,1,1)-D0).days
DIAS=[D0+timedelta(days=i) for i in range(ND)]; MES=np.array([(d.year-2001)*12+d.month-1 for d in DIAS])
def rede(rng,media,p,n=8):
    lat=-20+rng.uniform(-.55,.55,n); lon=-45+rng.uniform(-.55,.55,n)
    d=np.hypot((lat[:,None]-lat)*111,(lon[:,None]-lon)*104)
    L=np.linalg.cholesky(np.exp(-d/150)+1e-9*np.eye(n))
    z=L@rng.standard_normal((n,ND))
    from math import erf
    u=0.5*(1+np.vectorize(erf)(z/math.sqrt(2)))
    esc=media/30.4/p/math.gamma(1+1/.8)
    x=np.where(u>1-p,esc*(-np.log(np.clip((1-u)/p,1e-12,1)))**(1/.8),0)
    return lat,lon,np.round(x,1)
def roda(media,p,seed):
    rng=np.random.default_rng(seed); lat,lon,x=rede(rng,media,p); y=x.copy(); ruim=np.zeros_like(x,bool)
    m10=[5,29,53,77]; mt=[14,38,62,86]
    for m in m10:
        q=MES==m; y[0,q]=np.round(x[0,q]*10,1); ruim[0,q&(x[0]>0)]=True
    for m in mt:
        i=np.where(MES==m)[0]; j=i[np.argmax(x[1,i])]; y[1,j]=max(round(x[1,j]*10,1),350); ruim[1,j]=True
    cad=[T.estacao(f'S{i}',R,float(lat[i]),lon=float(lon[i])) for i in range(len(lat))]
    di=[T.reg(f'S{i}',R,DIAS[j],P,y[i,j],None,None) for i in range(len(lat)) for j in range(ND)]
    rg=dict(T.REGRAS,homogeneidade=dict(T.REGRAS['homogeneidade'],**{'níveis_da_segmentação':0}))
    out={}
    for nome in ('qc_d39','qc_k1','qc_k2','qc_k3'):
        M=importlib.import_module(nome); marcas=M.qc(di,cad,rg)
        fora=np.zeros_like(x,bool)
        for k in marcas:
            if k['ação'] in ('reprovado','sem dado','retirado'):
                fora[int(k['estação'][1:]),(k['data_inicial']-D0).days]=True
        r={'erro10':[], 'tipo':[]}
        for m in m10:
            q=(MES==m)&ruim[0]; 
            if q.any(): r['erro10'].append([int(q.sum()),int((q&~fora[0]).sum()),float((y[0]-x[0])[q&~fora[0]].sum()),float(x[0,MES==m].sum()),int((q&fora[0]).sum())])
        for m in mt:
            q=(MES==m)&~ruim[1]; j=(MES==m)&ruim[1]
            r['tipo'].append([int(q.sum()),int((q&fora[1]).sum()),int((j&fora[1]).any())])
        lim=np.ones_like(x,bool); lim[0,np.isin(MES,m10)]=False; lim[1,np.isin(MES,mt)]=False
        r['bons']=[int(lim.sum()),int((lim&fora).sum())]
        out[nome]=r
    return media,out
if __name__=='__main__':
    from multiprocessing import Pool
    cl=[(250,.6),(120,.4),(60,.25),(20,.12)]; N=int(sys.argv[1])
    t=time.time()
    with Pool(3) as pool: res=pool.starmap(roda,[(m,p,1000*i+m) for m,p in cl for i in range(N)])
    json.dump(res,open('res.json','w'))
    for m,_ in cl:
        rs=[o for a,o in res if a==m]
        for nome in ('qc_d39','qc_k1','qc_k2','qc_k3'):
            e=[x for o in rs for x in o[nome]['erro10']]; tp=[x for o in rs for x in o[nome]['tipo']]
            parc=sum(1 for x in e if x[1]>0 and x[4]>0)
            print(m,nome,'meses x10',len(e),'incompletos com erro',parc,'inteiros com erro',sum(1 for x in e if x[1]>0 and x[4]==0),'dias errados %d/%d'%(sum(x[1] for x in e),sum(x[0] for x in e)),'mm a mais/mes %.0f'%(sum(x[2] for x in e)/len(e)),
              '| digitação: bons perdidos %d/%d, erro tirado %d/%d'%(sum(x[1] for x in tp),sum(x[0] for x in tp),sum(x[2] for x in tp),len(tp)),
              '| bons perdidos %d/%d'%(sum(o[nome]['bons'][1] for o in rs),sum(o[nome]['bons'][0] for o in rs)))
    print(time.time()-t)
