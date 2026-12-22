"""Medidas de tempo e memória das etapas do D39 com dados SINTÉTICOS (item (13), roteiro da fase 1). Não lê dado real, não grava nada.
Uso: python3 -B medir_etapas.py <raiz do repositório> qc 40 25 0 | des 20 | dup 4000 1 | dup 100 7300 | int 4000 | mem"""
import sys,os,time,resource,random,copy,contextlib,io
from datetime import date,timedelta
sys.path.insert(0, os.path.join(sys.argv.pop(1), 'pesquisa', 'sab_v2'))
modo=sys.argv[1]; rng=random.Random(1)
def pico(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
if modo=='qc':
    import teste_qc_d39 as T, teste_qc_d39_escala as E, qc_d39 as Q
    n,anos,ar=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    d,c=E.gera(n,1990,anos,ar,123456789,km2_por_estacao=390.0); m0=pico(); t=time.time(); r=Q.qc(d,c,copy.deepcopy(T.REGRAS))
    print(f'qc: {n} estações, {anos} anos, {ar} com ar: {len(d)} linhas; {time.time()-t:.1f} s; pico {m0:.0f} -> {pico():.0f} MB; {len(r)} marcas')
elif modo=='des':
    import deslocamento_d39 as D
    anos=int(sys.argv[2]); P='precipitação'; dias=[date(1990,1,1)+timedelta(k) for k in range(365*anos)]
    base=[max(0,rng.gauss(0,8)) for _ in dias]; cad=[];di=[]
    for i in range(16):
        rede=['ANA convencional','INMET convencional'][i%2]; cad.append({'estação':f'X{i}','rede':rede,'latitude':-20+0.03*i,'longitude':-50.0,'trocas_de_metadado':[]})
        di+=[{'estação':f'X{i}','rede':rede,'data':d,'variável':P,'valor':b*rng.uniform(.5,1.5)} for d,b in zip(dias,base)]
    R={'raio_da_terra_km':6371.0,'deslocamento':D.regras_deslocamento_registradas()}
    t=time.time(); D.deslocamento(di,cad,R); print(f'deslocamento: 16 estações com 7 vizinhas, {anos} anos, {len(di)} linhas; {time.time()-t:.1f} s; pico {pico():.0f} MB')
elif modo=='dup':
    import teste_duplicatas_d39 as T, duplicatas_d39 as U
    n,nd=int(sys.argv[2]),int(sys.argv[3]); P='precipitação'; cad=[];di=[]; dias=[date(1990,1,1)+timedelta(k) for k in range(nd)]
    for i in range(n):
        k=i//2 if nd>100 else i
        la=-30+30*((k*7919)%n)/n; lo=-70+30*((k*104729)%n)/n+ (0.004 if nd>100 and i%2 else 0)
        c=T.estacao(f'S{i}',['ANA convencional','INMET convencional'][i%2],la,lo); cad.append(c)
        di+=[{'estação':f'S{i}','rede':c['rede'],'data':d,'variável':P,'valor':rng.random(),'status_ana':1 if i%2==0 else None,'horas_com_dado':None} for d in dias]
    t=time.time(); s=U.duplicatas(di,cad,T.FICHAS,[],copy.deepcopy(T.REGRAS)); print(f'duplicatas: {n} estações, {nd} dias, {len(di)} linhas, {len(s["pareamento"])} pares; {time.time()-t:.1f} s; pico {pico():.0f} MB')
elif modo=='int':
    import teste_limites_d39 as T, limites_d39 as X
    n=int(sys.argv[2]); v=[{'estação':f'S{i}','latitude':rng.uniform(-33,5),'longitude':rng.uniform(-73,-35),'altitude':500.0,'valor':1.0} for i in range(n)]
    for met in ('ADW',):
        t=time.time(); 
        for k in range(100): X.interpolar(v,[{'ponto':'a','latitude':rng.uniform(-33,5),'longitude':rng.uniform(-73,-35),'altitude':1.0}],met,{'variável':'precipitação'},T.REGRAS)
        print(f'interpolar {met}: {n} estações no treino, 1 ponto: {(time.time()-t)*10:.1f} ms por previsão')
    t=time.time(); X.interpolar(v,[{'ponto':str(k),'latitude':rng.uniform(-33,5),'longitude':rng.uniform(-73,-35),'altitude':1.0} for k in range(300)],'ADW',{'variável':'precipitação'},T.REGRAS); print(f'  300 pontos num pedido só: {(time.time()-t)/300*1000:.1f} ms por ponto')
elif modo=='mem':
    # memória por linha do diário, como o leitura_d39 devolve
    dd=[date(1961,1,1)+timedelta(k) for k in range(20000)]; m0=pico(); a=[{'estação':'1036003','rede':'ANA convencional','data':d,'variável':'precipitação','valor':rng.random(),'status_ana':1,'horas_com_dado':None} for _ in range(100) for d in dd]; print(f'diário em memória: {(pico()-m0)*2**20/len(a):.0f} bytes por linha')
