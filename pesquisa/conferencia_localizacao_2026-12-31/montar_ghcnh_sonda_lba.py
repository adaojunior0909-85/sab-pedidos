# Registro do que foi rodado em 31/12/2026 e 01/01/2027; depende de arquivos intermediários que não estão no repositório.
import csv,re,glob,sys,collections
S='<trabalho>/'; R=list(csv.DictReader(open(S+'loc/indep.csv',encoding='utf-8-sig'),delimiter=';'))
R=[e for e in R if not e['rede'].startswith('Cemaden')]
R+=[dict(rede='SONDA',codigo='SPK',nome='Florianópolis Sapiens',lat='-27.431',lon='-48.441',uf_ponto='SC',municipio_ponto='Florianópolis',km_fora_do_brasil='0.0'),dict(rede='SONDA',codigo='SLZ',nome='São Luiz',lat='-2.593',lon='-44.212',uf_ponto='MA',municipio_ponto='São Luís',km_fora_do_brasil='0.0')]
def sit(e):
    c=e['codigo'].strip(); k=float(e['km_fora_do_brasil'] or 0)
    if c=='BRN0000A144': return 'PONTO ERRADO','fica a 327 km do ponto oficial do INMET (A144 Novo Aripuanã, −5,1411; −60,3806)'
    if c=='BRN0000A929': return 'CONFERIR','fica a 37,7 km do ponto oficial atual do INMET (A929 Nova Ubiratã)'
    if c in('BRU00060149','BRU00086330','BRU00060114'): return 'OUTRO PAÍS','o nome é de cidade da Argentina ou do Uruguai'
    if re.match(r'BRN0000S1\d\d$',c): return 'NOME ERRADO NA LISTA DA NOAA','o nome é de cidade de outro estado; ponto sem fonte oficial para comparar'
    if k>10: return 'NO MAR','a %s km da costa'%e['km_fora_do_brasil'].replace('.',',')
    if k>0: return 'NA BORDA','fora do contorno do IBGE por %s km (costa, rio ou divisa)'%e['km_fora_do_brasil'].replace('.',',')
    return 'sem divergência',''
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
wb=Workbook(); w=wb.active; w.title='Resumo'; t=wb.create_sheet('Todas as estações')
cab=['Rede','Código','Nome no arquivo','Latitude','Longitude','Município do ponto (IBGE)','UF do ponto','Situação','Observação']; L=[]
for e in R: s,o=sit(e); L.append([e['rede'],e['codigo'],e['nome'].strip(),float(e['lat']),float(e['lon']),e['municipio_ponto'],e['uf_ponto'],s,o])
L.sort(key=lambda x:(x[7]=='sem divergência',x[0],x[1]))
C=collections.Counter((x[0],x[7]) for x in L); w.append(['Rede','Situação','Estações'])
for (a,b),n in sorted(C.items()): w.append([a,b,n]); print(a,b,n)
w.append(['Total','',len(L)]); t.append(cab)
for x in L: t.append(x)
for s in (w,t):
    s.freeze_panes='A2'; s.auto_filter.ref=s.dimensions
    for c in s[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
    for i,col in enumerate(s.columns,1): s.column_dimensions[get_column_letter(i)].width=min(60,max(len(str(c.value or '')) for c in col)+3)
w.auto_filter.ref=None
wb.save(S+'entrega/SAB_localizacao_GHCNh_SONDA_LBA_2026-12-31.xlsx'); print(len(L)); [print(x) for x in L if x[7] not in('sem divergência','NOME ERRADO NA LISTA DA NOAA')]
