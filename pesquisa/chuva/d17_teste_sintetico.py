# D17: teste sintético da análise (resposta conhecida). BR = 0,8 × chuva-base, ERA5 = 0,7 ×, fator 1,2 => H em -20%,
# X0 em +5% da régua, X1 = X0 × razão da região, conferência de 2026 com erro 0, fator de área ~1 (postos do mesmo pixel
# com ruído independente). Uso: python pesquisa/chuva/d17_teste_sintetico.py <pasta vazia>
import os,sys,numpy as np,pandas as pd
from datetime import date
T=sys.argv[1]; [os.makedirs(f"{T}/{d}", exist_ok=True) for d in ("postos", "g/sab", "g/era5", "dados", "saida")]; rng=np.random.default_rng(1)
DIA0=date(1961,1,1).toordinal(); N=date(2026,12,31).toordinal()-DIA0+1
datas=[date.fromordinal(DIA0+i) for i in range(N)]
regs=['Norte','Nordeste','Centro-Oeste','Sudeste','Sul']
inv=[];px=[]
for k in range(100):
    reg=regs[k%5]; pid=f'{k//2}_{k//2}'   # 2 postos por pixel
    inv.append(dict(codigo=k,uf='X',regiao=reg,lat=0,lon=0,responsavel='',operadora='',inicio=1961,fim=2026,candidato=True,lin=k//2,col=k//2))
pids=sorted({f'{k//2}_{k//2}' for k in range(100)})
pd.DataFrame(inv).to_csv(f'{T}/dados/inventario.csv',index=False)
pd.DataFrame(dict(pid=pids,lin=0,col=0,lon=0,lat=0,postos=2)).to_csv(f'{T}/dados/pixels.csv',index=False)
e={'pid':pids}
for m in range(1,13): e[f'fator_{m:02d}']=[1.2]*len(pids); e[f'teto_{m:02d}']=[9999]*len(pids)
pd.DataFrame(e).to_csv(f'{T}/dados/estatico.csv.gz',index=False)
base={}
for i,p in enumerate(pids):
    wet=rng.random(N)<0.3; base[p]=np.where(wet,rng.gamma(0.8,15,N),0)
sab=np.zeros((len(pids),N)); era=np.zeros((len(pids),N))
for k in range(100):
    p=f'{k//2}_{k//2}'; v=base[p]*(1+0.1*rng.standard_normal(N)).clip(0.5)
    st=np.ones(N,np.int8); st[rng.random(N)<0.001]=2
    np.savez_compressed(f'{T}/postos/{k}.npz',val=np.round(v*10).astype(np.int16),st=st,meses=np.zeros((1,3),np.int16))
for i,p in enumerate(pids):
    sab[i]=base[p]*0.8; era[i]=base[p]*0.7
anos=np.array([d.year for d in datas])
for a in range(1961,2027):
    sel=anos==a; ds=np.array([d.strftime('%Y%m%d') for d,s in zip(datas,sel) if s])
    v=np.round(sab[:,sel]*10).astype(np.int16)
    if a==2026: v=np.round(era[:,sel]*1.2*10).astype(np.int16)
    np.savez_compressed(f'{T}/g/sab/{a}_000.npz',pid=np.array(pids),data=ds,val=v)
    if a>=1981: np.savez_compressed(f'{T}/g/era5/{a}_000.npz',pid=np.array(pids),data=ds,val=np.round(era[:,sel]*10).astype(np.int16))
import subprocess
env = dict(os.environ, D17_LOCAL=T, D17_GRANDES=f'{T}/g', D17_DADOS=f'{T}/dados', D17_SAIDA=f'{T}/saida')
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd17_analise.py')], env=env,
               check=True, capture_output=True)
h = pd.read_csv(f'{T}/saida/h_br_sobre_posto.csv')
b = h[(h.regiao == 'Brasil') & (h.periodo == '1961-2025')].iloc[0]
assert abs(b.rx1 - 0.8) < 0.02 and abs(b.p99 - 0.8) < 0.02 and abs(b.tot - 0.8) < 0.02, b
c = pd.read_csv(f'{T}/saida/m_celulas.csv')
w = c[(c.periodo == '2011-2025')]
assert (w[w.metodo == 'x0'].rx1_rel - 0.05).abs().max() < 0.03, w
assert (w[(w.metodo == 'x1') & w.regiao.isin(['Norte', 'Sudeste'])].rx1_rel - 0.05).abs().max() < 0.03
assert w[(w.metodo == 'x1') & (w.regiao == 'Centro-Oeste')].rx1_rel.mean() > 0.2
assert 'mediana do |erro| = 0.0' in open(f'{T}/saida/RESULTADOS.md').read()
dia = pd.read_csv(f'{T}/saida/estatisticas_diarias.csv')
bd = dia[(dia.fonte == 'br') & (dia.regiao == 'Brasil') & (dia.periodo == '1961-2026')].iloc[0]
assert bd.r > 0.95 and abs(bd.vies_pct + 20) < 1, bd     # diário: posto e pixel alinhados dia a dia
men = pd.read_csv(f'{T}/saida/estatisticas_mensais.csv')
bm = men[(men.fonte == 'br') & (men.regiao == 'Brasil') & (men.periodo == '1961-2026')].iloc[0]
assert bm.r > 0.95 and abs(bm.vies_pct + 20) < 1, bm
print('✅ teste sintético do D17 ok')
