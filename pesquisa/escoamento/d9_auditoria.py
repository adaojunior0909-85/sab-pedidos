# Protocolo D9, ETAPA 0 (auditoria antes da validação): de onde vem o escoamento superficial acima da chuva?
# Compara, pixel a pixel e dia a dia, o dado BRUTO das fontes com o GRAVADO no banco SAB_V1 e com o ENTREGUE nos pedidos:
#   bruto:    BR-DWGD (chuva de 1961-2025, decodificada como na V1.0) e ERA5-Land DAILY_AGGR (chuva, escoamento
#             superficial e subsuperficial do próprio modelo, 00-24 UTC);
#   gravado:  SAB_V1 (pr_mm, runoff_sup_mm, runoff_sub_mm), sem nenhuma correção;
#   entregue: o gravado com a correção de leitura dos dias V1.0 (fator SMAP/ERA5, a mesma do painel e do sab_pedido.py)
#             e, no caso A, o próprio CSV do pedido TESTE-0015.
# Só LÊ o Earth Engine. Saída: pesquisa/resultados_d9/auditoria/ (CSVs) e pesquisa/resultados_d9/AUDITORIA.md.
#   A: os 50 pixels do TESTE-0015 (Pato Branco e Cascavel) nos dias Provisorio_ERA5 (01-21/11/2026);
#   B: 300 pontos sorteados no Brasil (semente 2026), dia 15 de cada mês de 1981-1990, 2001-2010, 2021-2025 e 2026.
#     python pesquisa/escoamento/d9_auditoria.py
import os
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402  (inicializa o Earth Engine; padronizar)

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d9')
PASTA = os.path.join(SAIDA, 'auditoria')
ENTREGUE = os.path.join(RAIZ, 'pesquisa', 'dados', 'd9', 'teste0015_entregue.csv')
ERA5D = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR')
TOL = 0.1          # mm: "passa da chuva" = escoamento > chuva + 0,1 mm (arredondamento das planilhas)
N_PONTOS, SEMENTE = 300, 2026
PERIODOS = {'1981-1990': (1981, 1990), '2001-2010': (2001, 2010), '2021-2025': (2021, 2025), '2026': (2026, 2026)}


def imagem_do_dia(data):
    """Todas as etapas de um dia num só cat: gravado (g_), entregue (e_), BR-DWGD bruto (b_) e ERA5-Land bruto (r_)."""
    d = ee.Date(data)
    vazio = ee.Image.constant([-9999.0] * 3).rename(['pr_mm', 'runoff_sup_mm', 'runoff_sub_mm']).selfMask()
    sab = ee.ImageCollection(sp.SAB).filterDate(d, d.advance(1, 'day'))
    g0 = ee.Image(ee.Algorithms.If(sab.size().gt(0), ec.padronizar(sab.first()), vazio.unmask(-9999)))
    alg = ee.String(ee.Algorithms.If(sab.size().gt(0), ee.Algorithms.If(
        sab.first().propertyNames().contains('versao_algoritmo'), sab.first().get('versao_algoritmo'), 'V1.0'), 'sem'))
    g = g0.select(['pr_mm', 'runoff_sup_mm', 'runoff_sub_mm'], ['g_pr', 'g_sup', 'g_sub'])
    seg = ee.ImageCollection(sp.SAB).filterDate(d.advance(1, 'day'), d.advance(2, 'day'))
    g_seg = ee.Image(ee.Algorithms.If(seg.size().gt(0), ec.padronizar(seg.first()).select('pr_mm'),
                                      ee.Image.constant(-9999.0))).rename('g_pr_seg')
    c = sp._correcao_mes(int(data[5:7]))
    v10 = alg.equals('V1.0')
    e = ee.Image.cat([
        ee.Image(ee.Algorithms.If(v10, g.select('g_sup').multiply(c.select('c_rsup')), g.select('g_sup'))).rename('e_sup'),
        ee.Image(ee.Algorithms.If(v10, g.select('g_sub').multiply(c.select('c_rsub')), g.select('g_sub'))).rename('e_sub'),
        c.select('c_rsup').rename('fator_leitura')])
    b = sp._brdwgd_do_dia(d).select(['pr_mm'], ['b_pr'])
    era = ERA5D.filterDate(d, d.advance(1, 'day'))
    r = ee.Image(ee.Algorithms.If(era.size().gt(0), ee.Image(era.first()).select(
        ['total_precipitation_sum', 'surface_runoff_sum', 'sub_surface_runoff_sum']).multiply(1000),
        ee.Image.constant([-9999.0] * 3))).rename(['r_pr', 'r_sup', 'r_sub'])
    return ee.Image.cat([g, g_seg, e, b.unmask(-9999), r]).toFloat().set('alg', alg)


def amostrar(data, pontos):
    img = imagem_do_dia(data)
    for tentativa in range(4):
        try:
            fs = img.reduceRegions(collection=pontos, reducer=ee.Reducer.first(), crs=sp.CRS,
                                   crsTransform=sp.TRANSFORM, tileScale=4).getInfo()['features']
            alg = img.get('alg').getInfo()
            break
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {data}: {str(e)[:120]} | nova tentativa em {20 * (tentativa + 1)} s', flush=True)
            time.sleep(20 * (tentativa + 1))
    else:
        raise RuntimeError(f'{data}: não deu depois de 4 tentativas')
    linhas = [{'data': data, 'alg': alg, **f['properties']} for f in fs]
    return pd.DataFrame(linhas).replace(-9999.0, np.nan)


def parte_a():
    arq = os.path.join(PASTA, 'A_teste0015.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq)
    ent = pd.read_csv(ENTREGUE)
    ent = ent[ent.Tipo_Dado == 'Provisorio_ERA5']
    px = ent.drop_duplicates(['Municipio', 'N_Ponto'])
    pontos = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(x.Longitude), float(x.Latitude)]),
                                              {'Municipio': x.Municipio, 'N_Ponto': x.N_Ponto}) for x in px.itertuples()])
    partes = []
    for data in sorted(ent.Data_Completa.unique()):
        partes.append(amostrar(data, pontos))
        print(f'   A {data}', flush=True)
    a = pd.concat(partes).merge(ent, left_on=['data', 'Municipio', 'N_Ponto'],
                                right_on=['Data_Completa', 'Municipio', 'N_Ponto'])
    a.to_csv(arq, index=False)
    return a


def parte_b():
    arq = os.path.join(PASTA, 'B_amostra.csv.gz')
    feitos = pd.read_csv(arq) if os.path.exists(arq) else pd.DataFrame(columns=['data'])
    brasil = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil')).geometry()
    mascara = ee.Image(ee.ImageCollection(sp.SAB).filterDate('2001-01-15', '2001-01-16').first()).select(0).mask()
    pts = ee.FeatureCollection.randomPoints(brasil, N_PONTOS * 3, SEMENTE)
    pts = mascara.reduceRegions(collection=pts, reducer=ee.Reducer.first().setOutputs(['ok']), crs=sp.CRS,
                                crsTransform=sp.TRANSFORM).filter(ee.Filter.eq('ok', 1)).limit(N_PONTOS)
    estados = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    pts = pts.map(lambda f: f.set('uf', ee.Algorithms.If(estados.filterBounds(f.geometry()).size().gt(0),
                                                         ee.Feature(estados.filterBounds(f.geometry()).first()).get(sp.GAUL_UF),
                                                         'sem estado')))
    info = pts.getInfo()['features']                                  # fixa os pontos (mesmos todo dia)
    pts = ee.FeatureCollection([ee.Feature(ee.Geometry.Point(f['geometry']['coordinates']),
                                           {'ponto': i, 'lon': f['geometry']['coordinates'][0],
                                            'lat': f['geometry']['coordinates'][1], 'uf': f['properties'].get('uf')})
                                for i, f in enumerate(info)])
    coords = info
    print(f'   B: {len(coords)} pontos', flush=True)
    datas = [f'{a}-{m:02d}-15' for a0, a1 in PERIODOS.values() for a in range(a0, a1 + 1) for m in range(1, 13)
             if not (a == 2026 and m > 11)]
    novas = [d for d in datas if d not in set(feitos.data.astype(str))]
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    partes = [feitos] if len(feitos) else []
    for i, data in enumerate(novas):
        if time.time() > limite:
            pd.concat(partes).to_csv(arq, index=False)
            print('Tempo desta vez acabou; a próxima retoma daqui.')
            raise SystemExit(3)
        partes.append(amostrar(data, pts))
        if i % 20 == 19:
            pd.concat(partes).to_csv(arq, index=False)
            print(f'   B {data} ({i + 1}/{len(novas)})', flush=True)
    b = pd.concat(partes)
    b.to_csv(arq, index=False)
    return b


def pct(x):
    return f'{100 * x:.2f}%' if pd.notna(x) else '-'


def tabela_etapas(d, nome):
    """% de pixel-dias com escoamento > chuva + TOL em cada etapa da cadeia."""
    def passa(sup, pr, extra=TOL):
        ok = d[sup].notna() & d[pr].notna()
        return (d.loc[ok, sup] > d.loc[ok, pr] + extra).mean() if ok.any() else np.nan
    return (f'| {nome} | {len(d)} | {pct(passa("r_sup", "r_pr"))} | {pct(passa("r_sup", "g_pr"))} | '
            f'{pct(passa("g_sup", "g_pr"))} | {pct(passa("e_sup", "g_pr"))} | {pct(passa("e_sup", "g_pr", 10))} |')


def identidade(d, a, b):
    ok = d[a].notna() & d[b].notna()
    x, y = d.loc[ok, a], d.loc[ok, b]
    if not len(x):
        return '-', '-', '-'
    dif = (x - y).abs()
    razao = (x / y.where(y > 0.5)).dropna()
    return pct((dif <= 0.01).mean()), f'{dif.max():.2f}', (f'{razao.median():.2f} ({razao.quantile(0.05):.2f}–'
                                                          f'{razao.quantile(0.95):.2f})' if len(razao) else '-')


REGIOES = {'Norte': ['Acre', 'Amapá', 'Amazonas', 'Pará', 'Rondônia', 'Roraima', 'Tocantins'],
           'Nordeste': ['Alagoas', 'Bahia', 'Ceará', 'Maranhão', 'Paraíba', 'Pernambuco', 'Piauí', 'Rio Grande do Norte',
                        'Sergipe'],
           'Centro-Oeste': ['Distrito Federal', 'Goiás', 'Mato Grosso', 'Mato Grosso do Sul'],
           'Sudeste': ['Espírito Santo', 'Minas Gerais', 'Rio de Janeiro', 'São Paulo'],
           'Sul': ['Paraná', 'Rio Grande do Sul', 'Santa Catarina']}


def _sem_acento(t):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', str(t)) if unicodedata.category(c) != 'Mn').lower().strip()


REGIAO_DA_UF = {_sem_acento(e): r for r, es in REGIOES.items() for e in es}
CAUSAS = ['o ERA5 sozinho já passa da própria chuva', 'o fator SMAP/calibração (o ERA5 cru caberia na chuva)',
          'janela 12-12 UTC (a chuva entrou no dia seguinte do SAB)', 'o modelo choveu e o pluviômetro não (fonte)',
          'outra']


def causa(x, ate_2025):
    """Por que, neste pixel-dia, o escoamento entregue passou da chuva (a primeira que explica, nesta ordem)."""
    if pd.notna(x.r_sup) and pd.notna(x.r_pr) and x.r_sup > x.r_pr + TOL:
        return CAUSAS[0]
    if pd.notna(x.r_sup) and x.r_sup <= x.g_pr + TOL:
        return CAUSAS[1]
    if ate_2025 and pd.notna(x.g_pr_seg) and x.e_sup <= x.g_pr + x.g_pr_seg + TOL:
        return CAUSAS[2]
    if pd.notna(x.r_pr) and x.r_pr > x.g_pr + TOL:
        return CAUSAS[3]
    return CAUSAS[4]


def secao_causas(a, b):
    L = ['', '## 4. Por que passa (cada pixel-dia em que o entregue passa da chuva + 0,1 mm)', '',
         '| Amostra | Casos | ' + ' | '.join(CAUSAS) + ' |', '|---|---|' + '---|' * len(CAUSAS)]
    for nome, g, ate in [('A: TESTE-0015', a, False)] + [(f'B: {p}', x, p != '2026') for p, x in b.groupby('periodo', sort=False)]:
        ex = g[(g.e_sup > g.g_pr + TOL) & g.e_sup.notna() & g.g_pr.notna()]
        cs = ex.apply(lambda x: causa(x, ate), axis=1).value_counts()
        L.append(f'| {nome} | {len(ex)} | ' + ' | '.join(pct(cs.get(c, 0) / len(ex)) if len(ex) else '-' for c in CAUSAS) + ' |')
    return L


def secao_regioes(b):
    L = ['', '## 5. Onde passa (amostra B, 1961-2025 e 2026 juntos, por região)', '',
         '| Região | Pontos | Pixel-dias | Passa da chuva | Excesso médio quando passa (mm) | Chuva média nesses dias (mm) |',
         '|---|---|---|---|---|---|']
    b = b.assign(regiao=b.uf.map(lambda u: REGIAO_DA_UF.get(_sem_acento(u), 'sem estado')))
    for reg, g in b.groupby('regiao'):
        ok = g.e_sup.notna() & g.g_pr.notna()
        g = g[ok]
        ex = g[g.e_sup > g.g_pr + TOL]
        L.append(f'| {reg} | {g.ponto.nunique()} | {len(g)} | {pct(len(ex) / len(g)) if len(g) else "-"} | '
                 f'{(ex.e_sup - ex.g_pr).mean():.1f} | {ex.g_pr.mean():.1f} |')
    return L


NOTA_ALAGAMENTO = ['', '## 6. Isso indica alagamento?', '',
    'Não. No ERA5-Land, o escoamento de cada pixel nasce só da chuva que cai **nele mesmo** (o que não infiltra ou '
    'transborda do solo). O modelo não tem rios nem leva água de um pixel para outro: não existe "água que veio de '
    'cima" no escoamento de um pixel. Por isso, escoamento maior que a chuva do mesmo pixel e dia não é enchente nem '
    'alagamento; é mistura de fontes ou de janelas de horário (tabela 4). Alagamento e cheia pedem um modelo de '
    'propagação nos rios (por exemplo, o GloFAS) ou a vazão medida (ANA), que é a régua da validação (CAMELS-BR).']


def main():
    os.makedirs(PASTA, exist_ok=True)
    a = parte_a()
    b = parte_b()
    b['periodo'] = b.data.astype(str).str[:4].astype(int).map(
        lambda y: next(k for k, (a0, a1) in PERIODOS.items() if a0 <= y <= a1))
    L = ['# Protocolo D9, etapa 0: auditoria do escoamento (bruto × gravado × entregue)', '',
         'Feita ANTES da validação, a pedido do responsável (30/11/2026). Só leitura. Script: '
         '`pesquisa/escoamento/d9_auditoria.py`.', '',
         '- **bruto:** BR-DWGD (chuva de 1961-2025) e ERA5-Land `DAILY_AGGR` (chuva e escoamento do próprio modelo);',
         '- **gravado:** o asset `SAB_V1`, sem correção nenhuma;',
         '- **entregue:** o gravado com a correção de leitura dos dias V1.0 (fator SMAP/ERA5, como no painel e nos pedidos).',
         '', f'"Passa da chuva" = escoamento superficial maior que a chuva do dia + {TOL} mm.', '',
         '## 1. Em que etapa o escoamento passa a chuva', '',
         '| Amostra | Pixel-dias | ERA5 bruto: escoamento > chuva do ERA5 | ERA5 bruto × chuva do SAB | Gravado | '
         'Entregue | Entregue > chuva + 10 mm |', '|---|---|---|---|---|---|---|',
         tabela_etapas(a, 'A: TESTE-0015, 01-21/11/2026')]
    for per, g in b.groupby('periodo', sort=False):
        L.append(tabela_etapas(g, f'B: {per} (dia 15, {g.ponto.nunique()} pontos)'))
    L += ['', 'Leitura: se a coluna "ERA5 bruto: escoamento > chuva do ERA5" é ~0 e as seguintes não, o problema '
          'nasce quando o escoamento do modelo é juntado com outra chuva (a observada ou a calibrada) e/ou '
          'multiplicado pelo fator SMAP.', '',
          '## 2. Cada etapa reproduz a anterior?', '',
          '| Amostra | Comparação | Iguais (±0,01 mm) | Maior diferença (mm) | Razão mediana (5%–95%) |', '|---|---|---|---|---|']
    comps = [('g_pr', 'b_pr', 'chuva gravada = BR-DWGD bruto'), ('g_pr', 'r_pr', 'chuva gravada ÷ chuva do ERA5'),
             ('g_sup', 'r_sup', 'escoamento gravado ÷ ERA5 bruto'), ('e_sup', 'g_sup', 'entregue ÷ gravado')]
    for per, g in [('A: TESTE-0015', a)] + [(f'B: {p}', x) for p, x in b.groupby('periodo', sort=False)]:
        for c1, c2, nome in comps:
            if per.startswith('A') and c1 == 'g_pr' and c2 == 'b_pr':
                continue
            L.append(f'| {per} | {nome} | ' + ' | '.join(identidade(g, c1, c2)) + ' |')
    L += ['', '## 3. TESTE-0015: o entregue bate com o gravado?', '',
          '| Coluna do CSV | Coluna do banco | Iguais (±0,01 mm) | Maior diferença (mm) |', '|---|---|---|---|']
    for c1, c2 in [('Precipitacao_mm', 'g_pr'), ('Runoff_Superficial_mm', 'e_sup'), ('Runoff_Subsuperficial_mm', 'e_sub')]:
        i = identidade(a, c1, c2)
        L.append(f'| {c1} | {c2} | {i[0]} | {i[1]} |')
    piores = a.assign(excesso=a.Runoff_Superficial_mm - a.Precipitacao_mm).sort_values('excesso', ascending=False).head(10)
    L += ['', '### Os 10 piores pixel-dias do TESTE-0015', '',
          '| Data | Município | Ponto | Chuva entregue | Escoamento entregue | Gravado | ERA5 bruto: escoamento | '
          'ERA5 bruto: chuva | Escoamento gravado ÷ ERA5 |', '|---|---|---|---|---|---|---|---|---|']
    for x in piores.itertuples():
        L.append(f'| {x.data} | {x.Municipio} | {x.N_Ponto} | {x.Precipitacao_mm:.1f} | {x.Runoff_Superficial_mm:.1f} | '
                 f'{x.g_sup:.1f} | {x.r_sup:.1f} | {x.r_pr:.1f} | {x.g_sup / x.r_sup if x.r_sup else float("nan"):.2f} |')
    L += secao_causas(a, b) + secao_regioes(b) + NOTA_ALAGAMENTO
    with open(os.path.join(SAIDA, 'AUDITORIA.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sys.exit(main())
