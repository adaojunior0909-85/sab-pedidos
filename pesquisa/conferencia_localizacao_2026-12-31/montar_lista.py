# Registro do que foi rodado em 31/12/2026 e 01/01/2027; depende de arquivos intermediários que não estão no repositório.
import sys,csv,re,collections,pickle,io,contextlib,math
S='<trabalho>/'; sys.path.insert(0,S+'entrega'); import celula_localizacao_estacoes_v2 as c
with contextlib.redirect_stdout(io.StringIO()): g3={}; exec(open(S+'loc/lista3.py').read(),g3)
m=c.Mapa(S+'loc/in/mun/BR_Municipios_2024')
R=list(csv.DictReader(open('<saida_do_colab>/SAB_LOCALIZACAO_ESTACOES.csv',encoding='utf-8-sig'),delimiter=';'))
O=pickle.load(open(S+'loc/final.pkl','rb')); antes={(e['rede'],str(e['codigo'])):e for e in O}
OK='sem divergência'; L=[]
def linha(rede,cod,nome,la,lo,mun,uf,sit,obs=''): L.append([rede,str(cod),str(nome).strip(),round(float(la),6),round(float(lo),6),mun,uf,sit,obs])
tem=lambda nome,mun: len(c.limpo(mun))>=4 and f' {c.limpo(mun)} ' in f' {c.limpo(nome)} '
# ANA
for e in R:
    if not e['rede'].startswith('ANA'): continue
    la,lo=float(e['lat']),float(e['lon']); a=antes.get((e['rede'],e['codigo']))
    ds=[float(e['km_do_municipio_declarado'])] if e['km_do_municipio_declarado'] else []
    j=m.por.get((c.limpo(e['municipio']),e['uf']))
    if j is not None: ds.append(m.km(j,lo,la))
    d=min(ds) if ds else None
    ant=a['sit'] if a and a['motivo'] else ''
    decl=f"inventário: {e['municipio']}/{e['uf']}" if e['municipio'] else 'sem município no inventário'
    pm=e['municipio_ponto']; fora=float(e['km_fora_do_brasil'] or 0)
    if d is not None and d>10:
        obs=f'{decl}; o ponto fica a {d:.0f} km desse município'
        quad=a and e['rede']=='ANA convencional' and e['codigo'].zfill(8)[0]=='0' and (a['cod_km'] or 0)>11
        if pm and tem(e['nome'],pm): sit='ANA: município do inventário errado (o nome do posto é o do ponto)'
        elif quad: sit='ANA: COORDENADA SUSPEITA (também fora do quadrado do código)'
        elif tem(e['nome'],e['municipio']): sit='ANA: COORDENADA SUSPEITA (o nome do posto é o do município declarado)'
        else: sit='ANA: não dá para decidir (inventário e coordenada discordam)'
    elif ant: sit=ant; obs=a['motivo']+'; '+decl
    elif d is not None and d>0: sit='Perto da divisa do município (até 10 km)'; obs=f'{decl}; a {d:.1f} km'
    elif d is None and fora>1: sit='Fora do contorno do Brasil'; obs=decl
    else: sit=OK; obs=''
    linha(e['rede'],e['codigo'],e['nome'],la,lo,pm,e['uf_ponto'],sit,obs)
# Cemaden: uma linha por estação
G=collections.defaultdict(list)
for e in R:
    if e['rede']=='Cemaden' and e not in G[e['codigo']]: G[e['codigo']].append(e)
def km(a,b): return math.hypot((float(a['lon'])-float(b['lon']))*math.cos(math.radians(float(a['lat'])))*111.32,(float(a['lat'])-float(b['lat']))*110.9)
for cod,v in G.items():
    U=list({(e['lat'],e['lon']):e for e in v}.values()); dk=lambda e: float(e['km_do_municipio_declarado'] or 9e9)
    best=min(U,key=dk); boas=[e for e in U if dk(e)<=10]; ruins=[e for e in U if dk(e)>10]
    sp=max(km(a,b) for a in boas or U for b in boas or U)
    pts=' | '.join(f"{e['lat']} {e['lon']}" for e in U) if len(U)>1 else ''
    if not boas: sit='Cemaden: coordenada fora do município, sem outra no arquivo'; obs=f"{best['municipio']}/{best['uf']}; o ponto fica a {dk(best):.0f} km"
    elif ruins: sit='Cemaden: tem coordenada errada no arquivo (há outra certa)'; obs='coordenadas: '+pts
    elif len(U)==1: sit=OK if dk(best)==0 else 'Perto da divisa do município (até 10 km)'; obs='' if sit==OK else f'a {dk(best):.1f} km de {best["municipio"]}'
    else:
        faixa='até 1 km' if sp<=1 else '1 a 5 km' if sp<=5 else 'mais de 5 km'
        sit=f'Cemaden: coordenada muda no tempo ({faixa})'; obs=f'afastamento máximo {sp:.1f} km; coordenadas: {pts}'
    linha('Cemaden',cod,best['nome'],best['lat'],best['lon'],best['municipio_ponto'],best['uf_ponto'],sit,obs)
for e in R:
    if e['rede']=='BSRN': linha('BSRN',e['codigo'],e['codigo'],e['lat'],e['lon'],e['municipio_ponto'],e['uf_ponto'],OK)
for x in g3['L']: linha(x[0],x[1],x[2],x[3],x[4],x[5],x[6],x[7],x[8])
for o in O:
    if o['rede'].startswith('ANA'): continue
    linha(o['rede'],o['codigo'],o['nome'],o['lat'],o['lon'],o['mun_ponto'] if o['fora_km']==0 else '',o['uf_ponto'] if o['fora_km']==0 else 'fora do Brasil',o['sit'] if o['motivo'] else OK,o['motivo'])
pickle.dump(L,open(S+'loc/L4.pkl','wb'))
C=collections.Counter((x[0],x[7]) for x in L)
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as col
wb=Workbook(); w=wb.active; w.title='Resumo'; f=wb.create_sheet('Marcadas'); t=wb.create_sheet('Todas as estações')
cab=['Rede','Código','Nome','Latitude','Longitude','Município do ponto (IBGE)','UF do ponto','Situação','Observação']
redes=['ANA convencional','ANA telemétrica','Cemaden','INMET automática','INMET convencional','GHCN-Daily','GHCNh','SONDA','LBA','BSRN']
assert len(redes)==len({x[0] for x in L}), {x[0] for x in L}
w.append(['Situação']+redes+['Total']); n=lambda s: [sum(v for (r,s2),v in C.items() if r==rd and s(s2)) for rd in redes]
for nome,s in [('Estações conferidas',lambda s:True),(OK,lambda s:s==OK)]+[(k,lambda s,k=k:s==k) for k,_ in collections.Counter(x[7] for x in L).most_common() if k!=OK]:
    q=n(s); w.append([nome]+q+[sum(q)])
for x in [cab]: f.append(x); t.append(x)
for x in sorted(L,key=lambda x:(x[7],x[0],x[1])):
    if x[7]!=OK: f.append(x)
for x in sorted(L,key=lambda x:(x[0],x[1])): t.append(x)
for s,lar in ((w,[68]+[13]*11),(f,[20,13,34,11,11,28,9,62,90]),(t,[20,13,34,11,11,28,9,62,90])):
    for i,v in enumerate(lar,1): s.column_dimensions[col(i)].width=v
    s.freeze_panes='B2'
    for cel in s[1]: cel.font=Font(bold=True,color='FFFFFF'); cel.fill=PatternFill('solid',fgColor='1F4E79'); cel.alignment=Alignment(wrap_text=True,vertical='center')
    if s is not w: s.auto_filter.ref=s.dimensions
wb.save(S+'entrega/SAB_localizacao_TODAS_2026-12-31.xlsx')
for row in w.iter_rows(values_only=True): print(row[0],'|',' '.join(str(v) for v in row[1:-1]),'| total',row[-1])
print('mun. inventário errado etc.: total LONGE ANA', sum(x[7].startswith('ANA:') for x in L))
mapa={(o['rede'],str(o['codigo'])):o['mapa'] for o in O}
for k in sorted({x[7] for x in L if x[7].startswith('ANA:')}): print(k,'no mapa',sum(bool(mapa.get((x[0],x[1]))) for x in L if x[7]==k))
for x in L:
    if 'SUSPEITA' in x[7] and 'quadrado' not in x[7]: print(x[0][4:8],x[1],x[2][:30],x[5],x[6],'|',x[8][:110],'| mapa',mapa.get((x[0],x[1])))
for x in L:
    if x[7].startswith('Cemaden: coordenada fora'): print(x)
