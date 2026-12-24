"""Confere a conta por amostra contra a rodada inteira do programa, numa rede pequena, com 1 e 4 processos."""
import sys,runpy,time,json
v,n,met=sys.argv[1:4]
sys.argv=['mede.py',v,n,'0.003','krig' if met=='krig' else met,'12',f'/tmp/w/bench/c_{v}{n}_{met}.json','1500']
g=runpy.run_path('/tmp/w/bench/mede.py'); r=g['r']
KR,DE,GD,CV,R=g['KR'],g['DE'],g['GD'],g['CV'],g['R']; var=g['var']; o={}
for p in (4,1) if met!='krig' else (4,1):
    t=time.time()
    if met=='krig': KR.validacao_cruzada(g['series'],g['cad'],g['dob'],var,'x',g['cands'],R,g['cov'],'blocos',p)
    if met=='duas': DE.validacao_cruzada(g['series'],g['cad'],g['dob'],var,'x',g['cands'],R,'blocos',p)
    if met=='grad': GD.validacao_cruzada(g['series'],g['cad'],g['dob'],var,'x',g['cands'],R,'blocos',p)
    o[p]=round(time.time()-t,1)
r['preparo_nucleo_h']=r.get('preparo_nucleo_h',0)
print(json.dumps({'caso':(v,n,met),'conta_h':r['nucleo_h_por_modo']+r.get('preparo_nucleo_h',0),'medido_1proc_h':o[1]/3600,'medido_4proc_h_relogio':o[4]/3600,'ganho_4':o[1]/o[4]}))
