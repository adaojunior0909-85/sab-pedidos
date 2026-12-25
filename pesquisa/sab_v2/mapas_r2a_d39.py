"""Os mapas da porosidade e da região na grade do V2 e as séries por pixel das bacias, para o ajuste e o teste do R2A (D11, emenda 3;
D38, nota de 24/12, item 9 das leituras). Só código: a leitura real do Earth Engine tem "pode" próprio.

[25/12/2026] Item 10 do bloco do responsável (25/12/2026, 13:32:30 UTC). Escrito depois do teste
pesquisa/sab_v2/teste_mapas_r2a_d39.py. Nada é gravado no Earth Engine.

Fontes (as do protocolo e do código que ele já usou):
  porosidade  D13 §2: argila e areia do OpenLandMap e Saxton e Rawls (2006); a camada de 0 cm, a matéria orgânica de 2,5% e a
              leitura (o valor da célula de 250 m no centro do pixel) são as do código do D13 (solo/d13_extrair.py e d13_analise.py);
  região      a do D39 (mascara_d39: a malha de estados e, onde o centro não cai em nenhum estado, a da estação); '' fora da máscara;
  bacias      as do CAMELS-BR usadas no D11 (pesquisa/dados/camels/bacias.geojson), vazão de 1961–1979 e 1981–2018, superficial (E3) e
              subsuperficial de hoje (R0) de pesquisa/resultados_d11/anos, região hidrográfica do CAMELS-BR e, por pixel, o
              escoamento subsuperficial mensal do ERA5-Land e o fator SMAP da Matriz_Solo.
  aridez      precipitação ÷ evapotranspiração de referência, 1991–2020, as duas do SAB_V1 como é entregue (sab_pedido.colecao), na
              grade do V2 (nº 460; D11, nota de 25/12/2026, decisão do responsável). Sem o mapa, as séries não saem.

Leituras declaradas (⚠, para a revisão):
  ⚠ o peso do pixel na bacia é a fração da área dele dentro do contorno, contada em 10 × 10 pontos por pixel (a média do D11 também
    pesa pela fração);
  ⚠ o pixel sem o ERA5-Land ou sem o fator em algum mês sai da bacia em todos os meses, e os pesos são refeitos; a bacia leva
    quanto peso saiu ('peso_fora');
  ⚠ na aridez, a evapotranspiração de referência média anual é de no mínimo 1 mm (como no d12_tabela e no m2_pixels); o dia sem
    valor numa das duas bandas sai só da soma dela;
  ⚠ confere_r2 refaz o R2 pixel a pixel e mostra a diferença para o R2 do D11: só informa, não há limite fixado.
"""
import csv
import glob
import gzip
import json
import os
from datetime import date

import numpy as np

import agua_solo_v2 as AS
import mascara_d39 as M

MATERIA_ORGANICA = 2.5                                                                # D13
AREIA = 'OpenLandMap/SOL/SOL_SAND-WFRACTION_USDA-3A1A1A_M/v02'
ARGILA = 'OpenLandMap/SOL/SOL_CLAY-WFRACTION_USDA-3A1A1A_M/v02'
ERA5_MES = 'ECMWF/ERA5_LAND/MONTHLY_AGGR'
ANOS = tuple(range(1961, 1980)) + tuple(range(1981, 2019))                            # os dois períodos do teste do R2A
FINO = 10
ANOS_ARIDEZ = tuple(range(1991, 2021))


class ErroMapas(ValueError):
    pass


def porosidade(areia, argila):
    """Saxton e Rawls (2006), como em solo/d13_analise.porosidade; areia e argila em fração."""
    S, C, om = np.asarray(areia, float), np.asarray(argila, float), MATERIA_ORGANICA
    t33 = -0.251 * S + 0.195 * C + 0.011 * om + 0.006 * S * om - 0.027 * C * om + 0.452 * S * C + 0.299
    th33 = t33 + (1.283 * t33 ** 2 - 0.374 * t33 - 0.015)
    ts = 0.278 * S + 0.034 * C + 0.022 * om - 0.018 * S * om - 0.027 * C * om - 0.584 * S * C + 0.078
    return th33 + ts + (0.636 * ts - 0.107) - 0.097 * S + 0.043


def _grade(regras):
    rp = regras['pixel']
    return int(rp['linhas']), int(rp['colunas']), float(rp['passo']), float(rp['origem_norte']), float(rp['origem_oeste'])


def mapa_porosidade(leitor, mascara, regras):
    """(porosidade na grade, NaN fora da máscara; {'sem_textura': pixels da máscara sem argila ou areia})."""
    _nl, _nc, passo, norte, oeste = _grade(regras)
    li, co = np.nonzero(mascara)
    areia, argila = leitor.textura(norte - (li + 0.5) * passo, oeste + (co + 0.5) * passo)         # em %
    out = np.full(np.shape(mascara), np.nan)
    out[mascara] = porosidade(np.asarray(areia, float) / 100, np.asarray(argila, float) / 100)
    return out, {'sem_textura': int((mascara & np.isnan(out)).sum())}


def mapa_regiao(mascara, cadastro, regras, malha_de_estados, sha256):
    """(região de cada pixel, texto, '' fora da máscara; contagens da malha): a região do D39 para as contagens do agua_solo_v2."""
    pela_estacao = M.regiao_dos_pixels(mascara, cadastro, regras)
    out, conta = M.regiao_pela_malha(mascara, malha_de_estados, sha256, pela_estacao, regras)
    return np.where(np.equal(out, None), '', out).astype(str), conta


def mapa_aridez(leitor, anos=ANOS_ARIDEZ):
    """Precipitação média anual ÷ evapotranspiração de referência média anual (no mínimo 1 mm), na grade; vazio onde não há dado."""
    pr, eto = 0.0, 0.0
    for a in anos:
        p, e = leitor.pr_eto_do_ano(a)
        pr, eto = pr + np.asarray(p, float), eto + np.asarray(e, float)
    return pr / len(anos) / np.maximum(eto / len(anos), 1.0)


def fracao_dos_pixels(geometria, regras, n=FINO):
    """(índices planos dos pixels, fração de cada um dentro do contorno). `geometria`: GeoJSON Polygon ou MultiPolygon."""
    nl, nc, passo, norte, oeste = _grade(regras)
    c = geometria['coordinates']
    aneis = [np.asarray(r, float) for poligono in (c if geometria['type'] == 'MultiPolygon' else [c]) for r in poligono]
    xy = np.concatenate(aneis)
    c0, c1 = max(0, int(np.floor((xy[:, 0].min() - oeste) / passo))), min(nc, int(np.floor((xy[:, 0].max() - oeste) / passo)) + 1)
    l0, l1 = max(0, int(np.floor((norte - xy[:, 1].max()) / passo))), min(nl, int(np.floor((norte - xy[:, 1].min()) / passo)) + 1)
    if l1 <= l0 or c1 <= c0:
        return np.zeros(0, int), np.zeros(0)
    fina = {'pixel': {'linhas': (l1 - l0) * n, 'colunas': (c1 - c0) * n, 'passo': passo / n,
                      'origem_norte': norte - l0 * passo, 'origem_oeste': oeste + c0 * passo}}
    f = M.dentro([aneis], fina).reshape(l1 - l0, n, c1 - c0, n).mean(axis=(1, 3))
    li, co = np.nonzero(f)
    return (li + l0) * nc + (co + c0), f[li, co]


def _abre(caminho):
    return gzip.open(caminho, 'rt', encoding='utf-8') if caminho.endswith('.gz') else open(caminho, encoding='utf-8')


def _num(v):
    return float(v) if v not in ('', None) else np.nan


def ler_d11(pasta):
    """{(bacia, ano, mês): (SUP, R0, R2)} em mm/mês, dos CSV anuais do D11."""
    out = {}
    for caminho in sorted(glob.glob(os.path.join(pasta, '*.csv.gz'))):
        with _abre(caminho) as f:
            for x in csv.DictReader(f):
                out[(x['id'], int(x['ano']), int(x['mes']))] = (_num(x['SUP']), _num(x['R0']), _num(x['R2']))
    if not out:
        raise ErroMapas(f'{pasta}: nenhum CSV do D11')
    return out


def ler_vazao(caminhos):
    """{(bacia, ano, mês): vazão em mm/mês}; o mesmo mês em dois arquivos com valores diferentes é erro."""
    out = {}
    for caminho in caminhos:
        with _abre(caminho) as f:
            for x in csv.DictReader(f):
                k, v = (x['id'], int(x['ano']), int(x['mes'])), _num(x['q_obs_mm'])
                if k in out and not np.isclose(out[k], v, equal_nan=True):
                    raise ErroMapas(f'vazão: {k} com dois valores')
                out[k] = v
    return out


def ler_bacias(geojson, tabela):
    """([(id, geometria)], {id: região hidrográfica do CAMELS-BR})."""
    with open(geojson, encoding='utf-8') as f:
        bacias = [(str(x['properties']['id']), x['geometry']) for x in json.load(f)['features']]
    with _abre(tabela) as f:
        regiao = {x['gauge_id']: x['gauge_region'] for x in csv.DictReader(f)}
    sem = [i for i, _g in bacias if not regiao.get(i)]
    if sem:
        raise ErroMapas(f'{len(sem)} bacia(s) sem a região hidrográfica: {sem[:5]}')
    return bacias, regiao


def series_das_bacias(bacias, regiao, leitor, ia, regras, d11, vazao, anos=ANOS):
    """As bacias no formato do agua_solo_v2 (testar_r2a). `leitor`: ssro_mes(ano, mês) e fator(mês), na grade; `ia`: o mapa da aridez."""
    if ia is None:
        raise ErroMapas('aridez: passe o mapa (mapa_aridez; D11, nota de 25/12/2026)')
    nl, nc = _grade(regras)[:2]
    ia = np.asarray(ia, float).reshape(nl * nc)
    pixels = {i: fracao_dos_pixels(g, regras) for i, g in bacias}
    fora_da_grade = [i for i, (p, _f) in pixels.items() if not len(p)]
    if fora_da_grade:
        raise ErroMapas(f'bacia(s) fora da grade: {fora_da_grade[:5]}')
    todos = np.unique(np.concatenate([p for p, _f in pixels.values()]))
    meses = [(a, m) for a in anos for m in range(1, 13)]
    fator = np.stack([np.asarray(leitor.fator(m), float).reshape(nl * nc)[todos] for m in range(1, 13)])      # 12 × pixel
    ssro = np.stack([np.asarray(leitor.ssro_mes(a, m), float).reshape(nl * nc)[todos] for a, m in meses])     # mês × pixel
    tem = np.isfinite(ssro).all(axis=0) & np.isfinite(fator).all(axis=0)
    ano, mes = np.array([a for a, _m in meses]), np.array([m for _a, m in meses])
    out = []
    for i, _g in bacias:
        p, f = pixels[i]
        k = np.searchsorted(todos, p)
        usa = tem[k]
        if not usa.any():
            continue                                                                  # sem nenhum pixel com dado: fica de fora
        k, p, peso = k[usa], p[usa], f[usa]
        if not (ia[p] > 0).all():
            raise ErroMapas(f'bacia {i}: {int((~(ia[p] > 0)).sum())} pixel(s) sem a aridez')
        tres = np.array([d11.get((i, a, m), (np.nan,) * 3) for a, m in meses])
        out.append({'id': i, 'região': regiao[i], 'ano': ano, 'mês': mes, 'q': np.array([vazao.get((i, a, m), np.nan) for a, m in meses]),
                    'sup': tres[:, 0], 'r0': tres[:, 1], 'r2_d11': tres[:, 2], 'ssro': ssro[:, k], 'fator': fator[:, k], 'ia': ia[p],
                    'peso': peso / peso.sum(), 'peso_fora': float(1 - peso.sum() / f.sum())})
    return out


def confere_r2(series):
    """Por bacia, o R2 refeito pixel a pixel menos o R2 do D11 (mm/mês e %). Só informa."""
    out = []
    for b in series:
        d = AS.subsuperficial(b, None) - b['r2_d11']
        q = np.isfinite(d)
        base = float(b['r2_d11'][q].mean()) if q.any() else np.nan
        media = float(d[q].mean()) if q.any() else np.nan
        out.append({'id': b['id'], 'meses': int(q.sum()), 'R2_do_D11_mm': base, 'diferença_média_mm': media,
                    'diferença_média_%': 100 * media / base if q.any() and base else '',
                    'maior_diferença_mm': float(np.abs(d[q]).max()) if q.any() else np.nan, 'peso_fora': b['peso_fora']})
    return out


class FonteR2A(AS.FonteEE):
    """Leitura do Earth Engine na grade do V2: a textura no centro do pixel, o ERA5-Land do mês, o fator do mês e, para a aridez, o
    ano do SAB_V1 (`area`: a geometria do Brasil). Só leitura."""

    def __init__(self, ee, sp, forma=AS.FORMA, area=None):
        super().__init__(ee, sp, area, forma)

    def pr_eto_do_ano(self, ano):
        """(precipitação, evapotranspiração de referência) do ano, em mm, do SAB_V1 como é entregue."""
        if self.area is None:
            raise ErroMapas('aridez: passe a área (a geometria do Brasil) ao criar a FonteR2A')
        col = self.sp.colecao(self.area, date(ano, 1, 1).isoformat(), date(ano + 1, 1, 1).isoformat())
        a = self._pixels(col.select(['pr_mm', 'et_potencial']).sum(), ('pr', 'eto'))
        return a['pr'], a['eto']

    def textura(self, lats, lons, parte=2000):
        """(areia, argila) em %, NaN onde o OpenLandMap não tem valor; como o d13_extrair (250 m, no centro do pixel)."""
        ee = self.ee
        img = ee.Image.cat([ee.Image(AREIA).select(['b0'], ['areia']), ee.Image(ARGILA).select(['b0'], ['argila'])])
        areia, argila = np.full(len(lats), np.nan), np.full(len(lats), np.nan)
        for a in range(0, len(lats), parte):
            pontos = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(lons[i]), float(lats[i])]), {'i': i})
                                           for i in range(a, min(a + parte, len(lats)))])
            for x in img.reduceRegions(collection=pontos, reducer=ee.Reducer.first(), scale=250).getInfo()['features']:
                q = x['properties']
                i = int(q['i'])
                areia[i], argila[i] = _num(q.get('areia')), _num(q.get('argila'))
        return areia, argila

    def ssro_mes(self, ano, mes):
        fim = date(ano + (mes == 12), mes % 12 + 1, 1)
        col = self.ee.ImageCollection(ERA5_MES).filterDate(date(ano, mes, 1).isoformat(), fim.isoformat())
        img = self.ee.Image(col.first()).select(['sub_surface_runoff_sum']).multiply(1000).max(0)
        return self._pixels(img, ('ssro',))['ssro']


def grava(caminho, **campos):
    """.npz; não regrava."""
    if os.path.exists(caminho):
        raise ErroMapas(f'{caminho} já existe: não regravo')
    np.savez_compressed(caminho, **campos)
