import sys,runpy,time,json,os
v,n,p=sys.argv[1],sys.argv[2],int(sys.argv[3])
sys.argv=['mede.py',v,n,'0.003','krig','8',f'/tmp/w/bench/c2_{v}{n}_{p}.json','500']
g=runpy.run_path('/tmp/w/bench/mede.py'); r=g['r']; KR=g['KR']
prev=(r['preparo_nucleo_h']+r['nucleo_h_por_modo'])*3600
g['kr']=None; t=time.time(); KR.validacao_cruzada(g['series'],g['cad'],g['dob'],g['var'],'x',g['cands'],g['R'],g['cov'],'blocos',p)
print(json.dumps({'caso':[v,n,p],'previsto_nucleo_s':prev,'relogio_s':time.time()-t}))
