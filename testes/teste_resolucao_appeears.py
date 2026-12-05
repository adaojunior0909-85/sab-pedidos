# Testes das partes puras de pesquisa/resolucao_appeears.py (sem rede, sem Earth Engine, sem conta da NASA).
# Rodar: python testes/teste_resolucao_appeears.py
import os
import sys
import tempfile

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import resolucao_appeears as A  # noqa: E402

falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


# segredos: sem um deles, não há credencial
for k in ('EARTHDATA_USERNAME', 'EARTHDATA_PASSWORD'):
    os.environ.pop(k, None)
confere(A.credenciais() is None, 'sem os segredos: sem credencial')
os.environ['EARTHDATA_USERNAME'] = 'x'
confere(A.credenciais() is None, 'só o usuário: sem credencial')
os.environ['EARTHDATA_PASSWORD'] = 'y'
confere(A.credenciais() == ('x', 'y'), 'com os dois: credencial')
for k in ('EARTHDATA_USERNAME', 'EARTHDATA_PASSWORD'):
    os.environ.pop(k, None)

# sem segredos: pula com nota, sai com 0, sem token do GitHub não comenta (e não quebra)
with tempfile.TemporaryDirectory() as tmp:
    A.SAIDA, A.NOTA = tmp, os.path.join(tmp, 'APPEEARS.md')
    os.environ.pop('GH_TOKEN', None)
    os.environ.pop('GITHUB_TOKEN', None)
    r = A.main()
    nota = open(A.NOTA, encoding='utf-8').read()
    confere(r == 0 and 'pulado' in nota and 'EARTHDATA_USERNAME' in nota, 'sem segredos: pula com aviso e sai com 0')

# intervalos do AppEEARS
iv = A.intervalos([(2004, 2), (2003, 12)])
confere(iv == [{'startDate': '12-01-2003', 'endDate': '12-31-2003'}, {'startDate': '02-01-2004', 'endDate': '02-29-2004'}],
        'intervalos MM-DD-AAAA, do dia 1 ao último dia (bissexto e dezembro)')
c = A.corpo_tarefa('modis_mod16_et', [(2016, 1)], {'type': 'FeatureCollection', 'features': []})
confere(c['task_type'] == 'area' and c['params']['layers'] == [{'product': 'MOD16A2GF.061', 'layer': 'ET_500m'}]
        and c['params']['output']['projection'] == 'sinu_modis', 'tarefa de área, camada do MOD16, projeção nativa')
confere(A.indice_aid('aid0003') == 2 and A.indice_aid('x') is None, 'aid -> posição do estado')

# escala
confere(abs(A.escalar('modis_terra_lst', 15000, 15500)[0] - 26.85) < 1e-9, 'LST crua: ×0,02 − 273,15')
confere(abs(A.escalar('modis_terra_lst', 300.0, 310)[0] - 26.85) < 1e-9, 'LST em kelvin: − 273,15')
confere(A.escalar('modis_terra_lst', 26.0, 30)[0] == 26.0, 'LST já em °C')
confere(A.escalar('modis_mod16_et', 250, 600)[0] == 25.0, 'ET crua: ×0,1')
confere(A.escalar('modis_mod16_et', 25.0, 60)[0] == 25.0, 'ET já escalada')
confere(A.escalar('modis_mod16_et', 900, 32767)[0] is None, 'ET com códigos 327xx na média: sem valor')

# estatísticas -> mês por estado
csv = ('File Name,Dataset,aid,Date,Count,Minimum,Maximum,Range,Mean\n'
       'f,ET_500m,aid0001,2016-01-01,100,0,400,400,200\n'
       'f,ET_500m,aid0001,2016-01-09,300,0,400,400,240\n'
       'f,ET_500m,aid0002,2016-01-01,50,0,32767,32767,900\n'
       'f,ET_500m,aid0001,2016-02-02,100,0,400,400,100\n')
est = A.ler_estatisticas(csv)
m = A.mensal('modis_mod16_et', est, ['UF acre', 'UF bahia'], [(2016, 1)])
acre = m[m.estado == 'UF acre'].iloc[0]
confere(abs(acre.appeears - 44.0) < 1e-9 and acre.composicoes == 2, 'ET do mês = soma das composições do mês (fev fica de fora)')
confere(m[m.estado == 'UF bahia'].appeears.isna().all(), 'estado com códigos especiais fica sem valor')
lst = A.ler_estatisticas(csv.replace('ET_500m', 'LST_Day_1km').replace(',200\n', ',15000\n').replace(',240\n', ',15100\n'))
t = A.mensal('modis_terra_lst', lst, ['UF acre', 'UF bahia'], [(2016, 1)])
v = t[t.estado == 'UF acre'].appeears.iloc[0]
confere(abs(v - ((26.85 * 100 + 28.85 * 300) / 400)) < 1e-6, 'LST do mês = média das composições ponderada pelos pixels')

# comparação com o Earth Engine
ee_csv = pd.DataFrame([{'fonte': 'modis_mod16_et', 'variavel': 'mean', 'regiao': 'UF acre', 'ano': 2016, 'mes': 1,
                        'grade_sab': 40.0, 'nativa': 44.0}])
cmp = A.comparar('modis_mod16_et', m, ee_csv)
a = cmp[cmp.estado == 'UF acre'].iloc[0]
confere(abs(a.dif_nativa) < 1e-9 and abs(a.dif_grade_sab - 10.0) < 1e-9 and a.unid_dif == '%', 'diferença em % na ET')
cmp = A.comparar('modis_terra_lst', t, ee_csv.assign(nativa=27.0, grade_sab=28.0))
a = cmp[cmp.estado == 'UF acre'].iloc[0]
confere(abs(a.dif_nativa - (v - 27.0)) < 1e-9 and a.unid_dif == '°C', 'diferença em °C na LST')

gc = {'type': 'GeometryCollection', 'geometries': [
    {'type': 'Polygon', 'coordinates': [[[0, 0], [1, 0], [1, 1], [0, 0]]]},
    {'type': 'LineString', 'coordinates': [[0, 0], [2, 2]]},
    {'type': 'MultiPolygon', 'coordinates': [[[[5, 5], [6, 5], [6, 6], [5, 5]]]]}]}
r = A.so_poligonos(gc)
confere(r['type'] == 'MultiPolygon' and len(r['coordinates']) == 2, 'GeometryCollection vira MultiPolygon (sem a linha)')
print(f'\n{"TUDO OK" if not falhas else f"{falhas} FALHA(S)"}')
sys.exit(1 if falhas else 0)
