"""Extrapola a P7 da fase 1 a partir das medidas (o_*.json), em horas de uma máquina de 4 núcleos. As medidas com 4 processos já têm
a disputa entre eles (divide por 4); as de 1 processo e o preparo dividem por 3,6 (rendimento medido). Uso: python conta.py PASTA"""
import json,sys,csv
from pathlib import Path
D=Path(sys.argv[1]); L=lambda n: json.loads((D/f'o_{n}.json').read_text())
def m(n):
    r=L(n); q=4 if r.get('processos')==4 else 3.6
    prep=r.get('preparo_nucleo_h',55*r['regressao_uma_dobra_s']/3600 if 'regressao_uma_dobra_s' in r else 0)/3.6
    ic=r['nucleo_h_ic']; return dict(v=r['nucleo_h_por_modo']/q,p=prep,lo=ic[0]/q,hi=ic[1]/q)
kr,kr2,an=m('P9000_krig4'),m('P9000_krig4_02'),m('P9000_anom4_005')
s=lambda k: (m('P3000_sat')[k]/m('P3000_krig')[k])
sat=lambda x: dict(v=x['v']*s('v'),p=x['p']*s('p'),lo=x['lo']*s('v'),hi=x['hi']*s('v'))
F=[('P','referência',m('P9000_ref'),m('P9000_ref')),('P','duas etapas',m('P9000_duas'),m('P9000_duas_02')),('P','krigagem',kr,kr2),
 ('P','satélite',sat(kr),sat(kr2)),('P','anomalia',an,an),
 ('ar','krigagem',m('TX1000_krig'),m('TX1000_krig_02')),('ar','anomalia',m('TX1000_anom'),m('TX1000_anom_02')),('ar','gradiente',m('TX1000_grad'),m('TX1000_grad_02'))]
w=csv.writer(open(D/'extrapolacao.csv','w',newline='',encoding='utf-8')); w.writerow(['variavel','concorrente','h_por_parte_poucas_falhas','h_por_parte_muitas_falhas','minimo','maximo'])
T={'P':[0,0],'ar':[0,0]}
for v,n,a,b in F:
    x,y=a['v']+a['p'],b['v']+b['p']; lo,hi=min(a['lo']+a['p'],b['lo']+b['p']),max(a['hi']+a['p'],b['hi']+b['p'])
    w.writerow([v,n]+[round(z,2) for z in(x,y,lo,hi)]); print(f'{v:3s}{n:12s}{x:7.2f}{y:7.2f}   faixa {lo:6.2f}-{hi:6.2f}  preparo {a["p"]:.2f}')
    T[v][0]+=2*x; T[v][1]+=2*y
print('dois modos (h de máquina): P',[round(x) for x in T['P']],'ar, cada variável',[round(x,1) for x in T['ar']],'tudo',[round(T['P'][k]+5*T['ar'][k]) for k in(0,1)])
for n,x,f in(('krigagem',kr2,2/11),('satélite',sat(kr2),2/11),('anomalia',an,.1)):
    print('dividida por grupo de estações:',n,{k:round(x['v']/k+x['p']*f,1) for k in(10,20,30)},'no máximo da faixa',{k:round(x['hi']/k+x['p']*f,1) for k in(10,20,30)})
