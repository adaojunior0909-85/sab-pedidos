"""[02/01/2027, nº 589] Quanto a evapotranspiração real foi cortada na de referência no histórico do SAB_V1.
Regra: nota de 02/01/2027 do pesquisa/PROTOCOLO_D38_TRATAMENTOS.md, escrita antes de ler. Earth Engine SÓ LEITURA: nada é
gravado lá. Todos os pixels e dias de 1961 a 2025, na grade do SAB.

Uso: python3 -B medir.py le <ano inicial> <ano final> <saída.csv>      (um bloco de anos)
     python3 -B medir.py junta <pasta com os csv> <pasta de saída>      (quadro e relatório)"""
import glob
import os
import sys
import time
import unicodedata

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REGIOES = {1: 'Norte', 2: 'Nordeste', 3: 'Centro-Oeste', 4: 'Sudeste', 5: 'Sul'}
_UFS = {1: 'acre amapa amazonas para rondonia roraima tocantins',
        2: 'alagoas bahia ceara maranhao paraiba pernambuco piaui sergipe rio_grande_do_norte',
        3: 'goias mato_grosso mato_grosso_do_sul distrito_federal', 4: 'espirito_santo minas_gerais rio_de_janeiro sao_paulo',
        5: 'parana santa_catarina rio_grande_do_sul'}
UF_REGIAO = {u.replace('_', ' '): r for r, t in _UFS.items() for u in t.split()}
PERIODOS = [('1961–1980', 1961, 1980), ('1981–2000', 1981, 2000), ('2001–2025', 2001, 2025), ('1961–2025', 1961, 2025)]
PASSO = 0.01            # mm: o passo do SAB_V2; diferença menor não conta como corte
VEZES = 1.2             # só leitura: 20% acima da referência, o alto da faixa que a FAO-56 dá para cultura alta
TOLERANCIA = 0.05       # mm/dia: o corte refeito tem de reproduzir o que está gravado
COLUNAS = ['n', 'n_corte', 'n_12', 'era', 'cortada', 'gravada', 'corte', 'corte_12', 'dif_conta']


def sem(t):
    return unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()


def medidas(era, ref, real):
    """As somas de um dia. era: evapotranspiração real do ERA5-Land em mm (sinal do SAB); ref: a de referência gravada; real: a
    real gravada. Serve para ee.Image e para o teste. O motor corta em 0 por baixo (orvalho), e aqui também."""
    era = era.max(0)
    corte = era.subtract(ref).max(0)
    return {'n': era.multiply(0).add(ref.multiply(0)).add(real.multiply(0)).add(1), 'n_corte': corte.gt(PASSO),
            'n_12': era.subtract(ref.multiply(VEZES)).gt(PASSO), 'era': era, 'cortada': era.min(ref), 'gravada': real,
            'corte': corte, 'corte_12': era.subtract(ref.multiply(VEZES)).max(0), 'dif_conta': era.min(ref).subtract(real).abs()}


def le(a0, a1, saida):
    sys.path.insert(0, RAIZ)
    import ee
    import sab_pedido as sp
    ee.Initialize(project=sp.PROJETO)
    uf = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    nomes = uf.aggregate_array('ADM1_NAME').getInfo()
    codigo = {n: UF_REGIAO.get(sem(n), 0) for n in nomes}
    falta = set(UF_REGIAO) - {sem(n) for n in nomes}
    if falta:
        raise SystemExit(f'estados sem nome igual no mapa: {sorted(falta)}')
    reg = ee.Image(0).paint(uf.map(lambda f: f.set('r', ee.Dictionary(codigo).get(f.get('ADM1_NAME')))), 'r').rename('reg').toInt()
    geo = ee.Geometry.Rectangle([sp.TRANSFORM[2], -34.0, -28.5, sp.TRANSFORM[5]], None, False)
    era5 = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').select('total_evaporation_sum')

    def dia(i):
        i = ee.Image(i)
        s = ee.Image(ee.Algorithms.If(i.bandNames().contains('pr_mm'), i.select(['et_potencial', 'et_real']),
                                      i.select(['et_potential_mm', 'et_actual_mm'], ['et_potencial', 'et_real'])))
        d = ee.Date(i.date().format('YYYY-MM-dd'))
        e = ee.Image(era5.filterDate(d, d.advance(1, 'day')).first()).multiply(-1000).max(0).resample('bilinear')     # como no motor
        m = medidas(e, s.select('et_potencial'), s.select('et_real'))
        v = ee.Image.cat([m[k].rename(k).toDouble() for k in COLUNAS])
        return v.updateMask(v.mask().reduce(ee.Reducer.min()))
    linhas = []
    for ano in range(a0, a1 + 1):
        t = time.time()
        col = ee.ImageCollection(sp.SAB).filterDate(f'{ano}-01-01', f'{ano + 1}-01-01')
        dias = col.size().getInfo()
        esperado = 366 if ano % 4 == 0 else 365                 # 1961 a 2025: não há século que fuja da regra
        if dias != esperado:
            raise SystemExit(f'{ano}: {dias} dias no SAB_V1, e não {esperado}')
        img = col.map(dia).sum().addBands(reg)
        r = img.reduceRegion(reducer=ee.Reducer.sum().repeat(len(COLUNAS)).group(len(COLUNAS), 'reg'), geometry=geo, crs=sp.CRS,
                             crsTransform=sp.TRANSFORM, maxPixels=1e11, tileScale=8).getInfo()
        for g in r['groups']:
            linhas.append({'ano': ano, 'reg': g['reg']} | dict(zip(COLUNAS, g['sum'])))
        pd.DataFrame(linhas).to_csv(saida, index=False)
        print(f'{ano}: {len(r["groups"])} regiões, {time.time() - t:.0f} s', flush=True)


def _validas(d):
    return d[d.reg.isin(REGIOES)]


def quadro(d):
    L, d = [], _validas(d)
    for nome, a0, a1 in PERIODOS:
        p = d[d.ano.between(a0, a1)]
        for r in [0] + list(REGIOES):
            x = (p if r == 0 else p[p.reg == r])[COLUNAS].sum()
            if not x.n:
                continue
            ano = 365.25 / x.n
            L.append({'periodo': nome, 'regiao': REGIOES.get(r, 'Brasil'), 'dias_cortados_pct': 100 * x.n_corte / x.n,
                      'acima_de_12_pct': 100 * x.n_12 / x.n, 'com_corte': x.cortada * ano, 'sem_corte': x.era * ano, 'dif_mm': x.corte * ano,
                      'dif_pct': 100 * x.corte / x.cortada, 'sobra_acima_de_12_mm': x.corte_12 * ano, 'gravada': x.gravada * ano})
    return pd.DataFrame(L)


def conferencia(d):
    """O corte refeito aqui tem de dar o que está gravado; senão, o quadro não mede o corte do motor."""
    x = _validas(d)
    m = x.dif_conta / x.n
    ruim = x[~(m <= TOLERANCIA)]                         # região-ano sem nenhum pixel-dia também para aqui
    if len(ruim):
        return (f'❌ O corte refeito não reproduz o gravado: diferença média acima de {TOLERANCIA} mm/dia em {len(ruim)} de {len(x)} '
                f'região-ano (anos {sorted(set(ruim.ano))}). O quadro não serve para decidir antes de explicar.')
    return f'✅ O corte refeito reproduz o gravado: diferença média de no máximo {m.max():.4f} mm/dia em {len(x)} região-ano.'


def relatorio(d):
    falta = [a for a in range(1961, 2026) if set(REGIOES) - set(d[d.ano == a].reg)]
    if falta:
        raise ValueError(f'faltam anos ou regiões: {falta}')
    if d.duplicated(['ano', 'reg']).any():
        raise ValueError('ano e região repetidos')
    v = lambda x, c=1: f'{x:,.{c}f}'.replace(',', ' ').replace('.', ',')
    por_ano = _validas(d).groupby('ano').n.sum()
    L = ['# Corte da evapotranspiração real na de referência, SAB_V1, 1961 a 2025', '',
         'Regra: nota de 02/01/2027 do `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md` (nº 589), escrita antes de ler. Só leitura. Todos os pixels e '
         'dias. ERA5-Land original contra a de referência gravada no SAB_V1. Nenhuma régua decide: o responsável decide pelo quadro (D35).', '',
         conferencia(d), '',
         '| Período | Região | Dias cortados | Com corte (mm/ano) | Sem corte (mm/ano) | Diferença (mm/ano) | Diferença (%) | Dias acima de 1,2 vez | '
         'Parte acima de 1,2 vez (mm/ano) |', '|---|---|---|---|---|---|---|---|---|']
    for x in quadro(d).itertuples():
        L.append(f'| {x.periodo} | {x.regiao} | {v(x.dias_cortados_pct)}% | {v(x.com_corte, 0)} | {v(x.sem_corte, 0)} | +{v(x.dif_mm)} | '
                 f'+{v(x.dif_pct)}% | {v(x.acima_de_12_pct)}% | {v(x.sobra_acima_de_12_mm)} |')
    return L + ['', 'A parte acima de 1,2 vez é só leitura: diz quanto ainda sairia se o limite fosse 20% acima da de referência.',
                'O corte compara duas fontes (ERA5-Land e BR-DWGD): parte dele pode ser desacordo entre elas, e não cultura alta ou mata.',
                'O ERA5-Land de hoje não é idêntico ao da gravação (K17): diferença de poucos mm/ano pode ser essa revisão.',
                f'Pixels-dia por ano: de {v(por_ano.min(), 0)} a {v(por_ano.max(), 0)} (o D1 contou 25 841 071 em ano de 365 dias).']


def junta(pasta, saida):
    d = pd.concat([pd.read_csv(a) for a in sorted(glob.glob(os.path.join(pasta, '**', '*.csv'), recursive=True))], ignore_index=True)
    L = relatorio(d)
    os.makedirs(saida, exist_ok=True)
    d.sort_values(['ano', 'reg']).to_csv(os.path.join(saida, 'somas.csv'), index=False)
    quadro(d).round(4).to_csv(os.path.join(saida, 'quadro.csv'), index=False)
    with open(os.path.join(saida, 'CORTE_ET.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    if sys.argv[1:2] == ['le'] and len(sys.argv) == 5:
        le(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif sys.argv[1:2] == ['junta'] and len(sys.argv) == 4:
        junta(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
