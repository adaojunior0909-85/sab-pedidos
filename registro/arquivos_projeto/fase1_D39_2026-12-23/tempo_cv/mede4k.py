"""Mede (dados sintéticos) o tempo da validação cruzada do D39 numa rede inventada, por amostra de estações.
uso: python mede.py VAR N SOLTOS METODO SEGUNDOS SAIDA   (SOLTOS = fração de dias faltando soltos)"""
import sys, os, time, json, math, random, resource
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'/tmp/w/b/sab_v2')
import numpy as np
from datetime import date
import compacto_d39 as K, cv_volume_d39 as CV, krigagem_d39 as KR, gradiente_d39 as GD, duas_etapas_d39 as DE, anomalia_d39 as AN, regras_producao_d39 as RP
R=RP.regras(); P=RP.P
var={'P':RP.P,'TX':RP.TX}[sys.argv[1]]; N=int(sys.argv[2]); soltos=float(sys.argv[3]); met=sys.argv[4]; teto=float(sys.argv[5]); saida=sys.argv[6]
rng=np.random.default_rng(7)
D0,D1=date(1961,1,1).toordinal(),date(2025,12,31).toordinal(); ND=D1-D0+1
# regiões: caixas aproximadas; proporções das contagens gerais do sorteio (nº 253)
CX={'Norte':(-12,3,-73,-47),'Nordeste':(-18,-2,-48,-35),'Centro-Oeste':(-23,-8,-60,-48),'Sudeste':(-25,-15,-52,-40),'Sul':(-33.5,-23,-57,-49)}
PR={'P':(894,3593,778,2965,1631),'TX':(131,226,152,333,183)}[sys.argv[1]]
reg=rng.choice(list(CX),N,p=np.array(PR)/sum(PR))
lat=np.array([rng.uniform(*CX[r][:2]) for r in reg]); lon=np.array([rng.uniform(*CX[r][2:]) for r in reg]); alt=np.clip(rng.gamma(1.5,300,N),1,1800)
cad=[{'rede':'X','estação':f'S{i:05d}','latitude':float(lat[i]),'longitude':float(lon[i]),'altitude':float(alt[i]),'região':str(reg[i])} for i in range(N)]
# dobras: blocos de 1 grau em 10 grupos, como a DB-3 ((lat + 3 lon) mod 10)
grupo={c['estação']:int((math.floor(c['latitude'])+3*math.floor(c['longitude']))%10) for c in cad}
t0=time.time(); nd=np.arange(ND)
ondas=[(rng.normal(0,.02),rng.uniform(0,6.28),rng.uniform(-.25,.25),rng.uniform(-.25,.25)) for _ in range(5)]
series={}; era={}; sat={}; dias_total=0
cov_era=met in('krig','sat','anom'); 
for i,c in enumerate(cad):
    dur=int(np.clip(rng.gamma(2.2,14 if var==P else 11),1,65)*365.25); dur=max(400,int(min(dur,ND)*float(os.environ.get('ENC','1')))); ini=int(rng.integers(0,ND-dur+1)) if 'ENC' not in os.environ else ND//2; d=nd[ini:ini+dur]
    tem=np.ones(dur,bool); m=(d//30); falta_m=rng.random(ND//30+2)<0.05; tem&=~falta_m[m]; tem&=rng.random(dur)>=soltos
    d=d[tem]
    f=sum(np.sin(d*0.6*(k+1)+a+la*lat[i]+lo*lon[i]).astype(np.float32) for k,(w,a,la,lo) in enumerate(ondas))
    if var==P: v=np.maximum(0,(f+rng.normal(0,1,len(d))-1.0)*6); v=np.round(v,1)
    else: v=np.round(30-alt[i]*.006+3*f+rng.normal(0,.8,len(d))-0.2*abs(lat[i]),1)
    v=v.astype(float); z=np.zeros(0,np.int16)
    series[('X',c['estação'],var)]=K.Serie((d+D0).astype(np.int32),v,z,z); dias_total+=len(d)
    if cov_era: era[c['estação']]=K.Serie((d+D0).astype(np.int32),v*.8+rng.normal(0,1,len(d)),z,z)
    if met=='sat': sat[c['estação']]=K.Serie((d+D0).astype(np.int32),v*.7+rng.normal(0,1,len(d)),z,z)
r={'var':var,'N':N,'soltos':soltos,'metodo':met,'estacao_dias':dias_total,'gera_s':round(time.time()-t0,1),'commit':'42dda8e'}
dob={'grupo':grupo,'sítios':[]}; caddic={c['estação']:c for c in cad}; ests=sorted(grupo,key=CV._oc1); gs=[grupo[e] for e in ests]
amostra=np.random.default_rng(3).permutation(N).tolist()
def salva(): 
    r['pico_GB']=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2); json.dump(r,open(saida,'w'),ensure_ascii=False,indent=1)
def corre4(f_dentro,f_fora,_min=0,k=int(os.environ.get("K4",24))):
    """4 processos (fork, como o CV._roda), com o menor MemAvailable visto; o tempo de cada estação já inclui a disputa."""
    import multiprocessing as mp, threading
    global _F
    liv=lambda:int(next(l for l in open('/proc/meminfo') if l.startswith('MemAvailable')).split()[1])/1e6
    m=[liv()]; r['livre_antes_GB']=round(m[0],2); fim=threading.Event()
    def olha():
        while not fim.wait(.25): m.append(liv())
    def _F(n):
        i=amostra[n]; h=gs[i]; g=(h+1+n%9)%10
        s=time.perf_counter(); f_dentro(i,h,g); a=time.perf_counter()-s
        s=time.perf_counter(); f_fora(i,h); return a,time.perf_counter()-s,len(series[('X',ests[i],var)].dia)
    globals()['_G']=_F; t=time.time()
    with mp.get_context('fork').Pool(4) as p:
        th=threading.Thread(target=olha,daemon=True); th.start(); x=np.array(p.map(_chama,range(k),chunksize=1)); 
    fim.set(); th.join(); a,b,w=x.T; rg=np.random.default_rng(1)
    boot=[(10*a[q].mean()+b[q].mean())*N for q in (rg.integers(0,k,k) for _ in range(1000))]
    r.update(tempos_dentro=[round(float(v),2) for v in a],processos=4,amostra=k,parede_s=round(time.time()-t,1),livre_minimo_GB=round(min(m),2),dentro_uma_dobra_s=float(a.mean()),fora_s=float(b.mean()),
        nucleo_h_por_modo=float((10*a.mean()+b.mean())*N/3600),nucleo_h_ic=[float(np.percentile(boot,p)/3600) for p in(2.5,97.5)],nucleo_h_por_modo_pelos_dias=float((10*a.sum()+b.sum())*dias_total/w.sum()/3600))
def _chama(n): return _G(n)
def corre(f_dentro,f_fora,min_n=6):
    """f_dentro(i,h,g): uma dobra de dentro com todos os candidatos; f_fora(i,h): a de fora com um candidato."""
    a=[];b=[];w=[];t=time.time()
    for n,i in enumerate(amostra):
        h=gs[i]; g=(h+1+n%9)%10
        if g==h: continue
        s=time.perf_counter(); f_dentro(i,h,g); a.append(time.perf_counter()-s)
        s=time.perf_counter(); f_fora(i,h); b.append(time.perf_counter()-s)
        w.append(len(series[('X',ests[i],var)].dia))
        if time.time()-t>teto and len(a)>=min_n: break
    a,b,w=map(np.array,(a,b,w)); q=dias_total/w.sum()          # escala pela soma de dias
    boot=[]; rg=np.random.default_rng(1)
    for _ in range(1000):
        k=rg.integers(0,len(a),len(a)); boot.append((10*a[k].mean()+b[k].mean())*N)
    r.update(amostra=len(a),dentro_uma_dobra_s=float(a.mean()),fora_s=float(b.mean()),
             nucleo_h_por_modo=float((10*a.mean()+b.mean())*N/3600),nucleo_h_ic=[float(np.percentile(boot,p)/3600) for p in(2.5,97.5)],
             nucleo_h_por_modo_pelos_dias=float((10*a.sum()+b.sum())*q/3600))
t=time.time()
if met in('ref','duas','grad'):
    m=R['interpolação']['método_da_referência'][var]
    cands={'ref':[{'variável':var}],'duas':DE.candidatos(R,var) if met=='duas' else 0,'grad':GD.candidatos(R,var) if met=='grad' else 0}[met]
    minhas={k[1]:s for k,s in series.items()}
    rede=(DE._Rede if met=='duas' else CV._Rede)(ests,caddic,minhas,grupo,{},m,cands,R)
    if met=='grad': rede.ajuste=GD._Ajuste(rede,var)
    r['monta_s']=round(time.time()-t,1); r['candidatos']=len(cands)
    if met=='grad':
        t=time.time(); rede.ajuste.reg._treino(frozenset([0,1])); r['regressao_uma_dobra_s']=time.time()-t
        for h in range(10): rede.ajuste.reg._treino.__func__ if False else None
    if len(cands)==1:
        corre(lambda i,h,g:None,lambda i,h:rede.erros(i,rede._corda2(i),[h],[cands[0]]))
        r['nucleo_h_por_modo']=r['fora_s']*N/3600
    else:
        if met=='grad':                                         # a regressão de cada dobra é feita antes, fora do cronômetro
            am=amostra[:]; amostra=[i for i in am if gs[i]==0]; g1=1; rede.ajuste.reg._treino(frozenset([0]))
            corre(lambda i,h,g:[CV._rmse(e) for e in rede.erros(i,rede._corda2(i),[0,1],cands)[1]],lambda i,h:rede.erros(i,rede._corda2(i),[h],[cands[-1]]))
        else: corre(lambda i,h,g:[CV._rmse(e) for e in rede.erros(i,rede._corda2(i),[h,g],cands)[1]],lambda i,h:rede.erros(i,rede._corda2(i),[h],[cands[-1]]))
else:
    cands=KR.candidatos(R,var,satélite=(met=='sat')); cov={'ERA5-Land':era,**({'CHIRPS':sat} if met=='sat' else {})}
    if met=='anom':
        par={'krigagem':cands[-1],'estrato':'região × estação do ano','limiar':0.5}
        A=AN._Rede(series,caddic,dob,var,R,{g:par for g in [None]+list(range(10))},cov); kr=A._krig(par['krigagem']); usados=[tuple(par['krigagem']['covariáveis'])]
    else: kr=KR._Rede(series,caddic,dob,var,cands,cov,R); usados=list(kr._valido)
    r['monta_s']=round(time.time()-t,1); r['candidatos']=2 if met=='anom' else len(cands); salva()
    amostra=[i for i in amostra if gs[i]==0]; NK=len(kr.dias); pref=min(NK,int(sys.argv[7]) if len(sys.argv)>7 else 800); vg=0; rg_=0
    for covs in usados:
        for fora in(frozenset([0]),frozenset([0,1])):
            t=time.time(); beta=kr.regressoes(fora,covs)[3]; rg_=max(rg_,time.time()-t)
            js=kr._treino(fora); sd=np.full(NK,np.nan)
            for ds in kr._pedacos():
                y,x1,v=kr._bloco(covs,js,ds); sd[ds]=KR._desvio(KR._residuo(y,x1,v,beta[ds]),y,v)
            q0=(NK-pref)//2
            def col(ds,covs=covs,js=js,beta=beta,sd=sd):
                ds=ds+q0; y,x1,v=kr._bloco(covs,js,ds); return KR._residuo(y,x1,v,beta[ds])/sd[ds]
            t=time.time(); pos=[kr.ponto[i] for i in js.tolist()]; e=KR._empirico(col,pos,kr.mes[q0:q0+pref],var,R); dt=time.time()-t
            kr._vg[(fora,covs)]=e; vg=max(vg,dt)
    lim=R['krigagem']['alcance_máximo_em_decaimentos']*R['interpolação']['decaimento_km'][var]
    r.update(regressao_uma_dobra_s=rg_,variograma_prefixo_s=vg,prefixo_dias=pref,variograma_uma_dobra_s=vg*NK/pref,pares=int(len(KR._pares(pos,lim,R['raio_da_terra_km'])[0])))
    r['preparo_dobras']=55*len(usados) if met!='anom' else 100
    r['preparo_nucleo_h']=r['preparo_dobras']*(rg_*2+r['variograma_uma_dobra_s'])/3600
    salva()
    if os.environ.get('MEM4'): corre=corre4
    if met=='anom': corre(lambda i,h,g:[CV._rmse(A.erros(i,[0,1],[0,1],par,x)[1]) for x in('autor','krigagem')],lambda i,h:A.erros(i,[0],[0],par,'krigagem'),3)
    else: corre(lambda i,h,g:[CV._rmse(e) for _d,e in kr.erros(i,[0,1],[0,1],kr.cands)],lambda i,h:kr.erros(i,[0],[0],[kr.cands[-1]]),3)
r['relogio_s']=round(time.time()-t0,1); salva(); print(json.dumps(r,ensure_ascii=False))
