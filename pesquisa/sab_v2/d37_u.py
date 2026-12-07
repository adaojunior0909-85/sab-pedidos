# D37 U1–U4 (pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md, emendas 2, 4 e 5): umidade volumétrica do solo do SAB em
# TODAS as células de ~33 km do Brasil (3 × 3 pixels de 0,1°, alinhadas à grade do SAB; a escala do SMAP de 36 km),
# todos os dias de 31/03/2015 a 2026, e médias do mês de 1961 a 2026. Só leitura.
#   celulas:  células com ≥ 5 dos 9 pixels com dado no SAB, porosidade média (Saxton e Rawls, a mesma do U0b) e região
#   dia:      por mês e lote de células, a média na célula (regra 2: tudo levado à grade do SAB e média da área) de:
#             SAB 0–5 cm e 0–100 cm (como entregue, com a correção do mês na V1.0), SMAP L3 (manhã), SMAP L4 (superfície e
#             zona das raízes), GLDAS 2.1 (0–10 cm e 0–100 cm) → grandes/d37_u/dia/<ano>_<mês>_<lote>.npz
#   hist:     por ano e lote, média do mês: SAB 0–5 e 0–100 cm, GLDAS 2.0 (1961–2014) e 2.1 (2000–2026)
#             → grandes/d37_u/hist/<ano>_<lote>.npz
#   analise:  U1 (2026) e U2 (2015–2023): atual × SAB_V2 (U0b, viés por região e mês ajustado nos pontos de 2024–2025, a
#             metade de escolha) contra o SMAP L3, IC por blocos de 2° e Holm, r das anomalias, meta ubRMSE ≤ 0,04 m³/m³;
#             colocação tripla SMAP × GLDAS × SAB; U4 0–100 cm × SMAP L4 e GLDAS (como está); U3 1961–2014 r das
#             anomalias mensais × GLDAS 2.0 por período e o "degrau de 2015" × GLDAS 2.1
#             → pesquisa/resultados_d37/U.md, U_quadro.csv, U_celulas.csv
#     python pesquisa/sab_v2/d37_u.py celulas | dia | hist | analise        (D37U_SINTETICO=1: só o teste sintético)
import glob
import os
import sys
import time
from datetime import date, timedelta

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (RAIZ, PESQ, AQUI, os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'solo'), os.path.join(PESQ, 'cascata')):
    sys.path.insert(0, p)
import d37_aprovacao as D37  # noqa: E402

GRANDES = os.path.join(RAIZ, 'grandes', 'd37_u')
SAIDA = os.path.join(PESQ, 'resultados_d37')
CEL = os.path.join(SAIDA, 'U_celulas.csv')
LADO = 3                       # pixels de 0,1° por lado da célula
LOTE = 800
DIA_VARS = ['sm5', 'sm100', 'smap3', 'smap4s', 'smap4r', 'gl5', 'gl100']
HIST_VARS = ['sab5', 'sab100', 'ga5', 'ga100', 'gb5', 'gb100']      # ga = GLDAS 2.0, gb = GLDAS 2.1
META_UB = 0.04
D37.QUADRO['r_anom'] = ('r das anomalias', 0.02, False, False)


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


def restaurar():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()


# ---------------------------------------------------------------- Earth Engine
def ee_ini():
    import sab_pedido as sp
    import ee
    ee.Initialize(project=sp.PROJETO)
    return ee, sp


def poligonos(ee, sp, cel):
    DX, T = sp.TRANSFORM[0], sp.TRANSFORM
    return ee.FeatureCollection([ee.Feature(ee.Geometry.Rectangle(
        [T[2] + r.col0 * DX, T[5] - (r.lin0 + LADO) * DX, T[2] + (r.col0 + LADO) * DX, T[5] - r.lin0 * DX], None, False),
        {'id': int(r.id)}) for r in cel.itertuples()])


def reduzir(ee, sp, img, cel, tentativas=4):
    for k in range(tentativas):
        try:
            fs = img.reduceRegions(collection=poligonos(ee, sp, cel), reducer=ee.Reducer.mean(), crs=sp.CRS,
                                   crsTransform=sp.TRANSFORM, tileScale=4).getInfo()['features']
            return fs
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {str(e)[:150]}; de novo', flush=True)
            time.sleep(30 * (k + 1))
    raise RuntimeError('Earth Engine não respondeu')


def guardar(arq, fs, bandas):
    ids = np.array([f['properties']['id'] for f in fs], int)
    val = np.array([[f['properties'].get(b) if f['properties'].get(b) is not None else np.nan for b in bandas] for f in fs],
                   np.float32)
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    np.savez_compressed(arq, id=ids, banda=np.array(bandas), val=val)


def celulas():
    if os.path.exists(CEL):
        print('células já prontas', flush=True)
        return 0
    ee, sp = ee_ini()
    import d13_censo as C
    import d35_emenda6_local as E6
    import estratos as X
    DX, T = sp.TRANSFORM[0], sp.TRANSFORM
    nl, nc = int(round((T[5] + 34.0) / DX)), int(round((-28.5 - T[2]) / DX))
    cand = pd.DataFrame([(i, j) for i in range(0, nl, LADO) for j in range(0, nc, LADO)], columns=['lin0', 'col0'])
    cand['id'] = np.arange(len(cand))
    mask = ee.Image(ee.ImageCollection(sp.SAB).filterDate('2025-06-01', '2025-06-02').first()).select('pr_mm').mask()
    img = ee.Image.cat([mask.rename('validos'), C.POR.rename('porosidade')])
    partes = []
    for k in range(0, len(cand), 2000):
        c = cand.iloc[k:k + 2000]
        fs = img.reduceRegions(collection=poligonos(ee, sp, c), reducer=ee.Reducer.mean(), crs=sp.CRS,
                               crsTransform=sp.TRANSFORM, tileScale=4).getInfo()['features']
        partes.append(pd.DataFrame([f['properties'] for f in fs]))
        print(f'   candidatas: {min(k + 2000, len(cand))} de {len(cand)}', flush=True)
    v = pd.concat(partes)
    cel = cand.merge(v, on='id')
    cel = cel[cel.validos >= 5 / 9].copy()
    cel['lat'] = T[5] - (cel.lin0 + LADO / 2) * DX
    cel['lon'] = T[2] + (cel.col0 + LADO / 2) * DX
    p = E6.pontos()                                         # região pela UF do ponto do SMAP mais perto
    dd = (cel.lat.to_numpy()[:, None] - p.lat.to_numpy()[None]) ** 2 + \
         ((cel.lon.to_numpy()[:, None] - p.lon.to_numpy()[None]) * np.cos(np.radians(cel.lat.to_numpy()))[:, None]) ** 2
    cel['regiao'] = p.regiao.to_numpy()[dd.argmin(1)]
    cel['clima'] = X.estratos(cel.lat.values, cel.lon.values)['clima']
    os.makedirs(SAIDA, exist_ok=True)
    cel.to_csv(CEL, index=False)
    print(f'✅ {len(cel)} células de {LADO}×{LADO} pixels com dado', flush=True)


def img_dia(ee, sp, D13, dia):
    img, _ = D13.imagem(dia)
    d = ee.Date(dia.isoformat())
    g = D13_GLDAS21(ee).filterDate(d, d.advance(1, 'day'))
    gl = ee.Image(ee.Algorithms.If(g.size().gt(0), g.mean(), D13.vazio(['SoilMoi0_10cm_inst', 'SoilMoi10_40cm_inst',
                                                                         'SoilMoi40_100cm_inst'])))
    g5 = gl.select('SoilMoi0_10cm_inst').divide(100)
    g100 = gl.select(['SoilMoi0_10cm_inst', 'SoilMoi10_40cm_inst', 'SoilMoi40_100cm_inst']).reduce(ee.Reducer.sum()).divide(1000)
    out = ee.Image.cat([img.select(['sm5', 'sm100', 'smap3', 'smap4_sm5', 'smap4_raiz']), g5, g100]).rename(DIA_VARS)
    out = out.updateMask(out.gt(-9000).And(out.gt(-0.5)))
    return out.rename([f'{v}__{dia:%Y%m%d}' for v in DIA_VARS])


def D13_GLDAS21(ee):
    return ee.ImageCollection('NASA/GLDAS/V021/NOAH/G025/T3H')


def ultimo_dia(ee, sp):
    c = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-01-01') \
        .filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
    return date.fromtimestamp(c.aggregate_max('system:time_start').getInfo() / 1000)


def dia():
    restaurar()
    ee, sp = ee_ini()
    import d13_extrair as D13
    cel = pd.read_csv(CEL)
    fim_dia = ultimo_dia(ee, sp)
    meses = pd.period_range('2015-04', f'{fim_dia:%Y-%m}', freq='M')
    fim = limite()
    tarefas = [(m, k) for m in meses for k in range(0, len(cel), LOTE)]
    arq = lambda m, k: os.path.join(GRANDES, 'dia', f'{m.year}_{m.month:02d}_{k // LOTE:02d}.npz')  # noqa: E731
    falta = [t for t in tarefas if not os.path.exists(arq(*t))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos ({len(cel)} células, até {fim_dia})', flush=True)
    for n, (m, k) in enumerate(falta):                       # um pedido por vez (regra do responsável, 04/12)
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
            raise SystemExit(3)
        dias = [d.date() for d in pd.date_range(m.start_time, m.end_time) if d.date() <= fim_dia and d.date() >= date(2015, 3, 31)]
        img = ee.Image.cat([img_dia(ee, sp, D13, d) for d in dias]).toFloat()
        bandas = [f'{v}__{d:%Y%m%d}' for d in dias for v in DIA_VARS]
        guardar(arq(m, k), reduzir(ee, sp, img, cel.iloc[k:k + LOTE]), bandas)
        print(f'   dia: {n + 1} de {len(falta)} ({m}, lote {k // LOTE})', flush=True)
    print('✅ U: extração diária pronta', flush=True)


def hist():
    restaurar()
    ee, sp = ee_ini()
    import sab_pedido as spp
    cel = pd.read_csv(CEL)
    fim = limite()
    arq = lambda a, k: os.path.join(GRANDES, 'hist', f'{a}_{k // LOTE:02d}.npz')  # noqa: E731
    tarefas = [(a, k) for a in range(1961, 2027) for k in range(0, len(cel), LOTE)]
    falta = [t for t in tarefas if not os.path.exists(arq(*t))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    GA = ee.ImageCollection('NASA/GLDAS/V20/NOAH/G025/T3H')
    GB = ee.ImageCollection('NASA/GLDAS/V021/NOAH/G025/T3H')
    for n, (a, k) in enumerate(falta):
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
            raise SystemExit(3)
        imgs, bandas = [], []
        for mes in range(1, 13):
            d0 = ee.Date(f'{a}-{mes:02d}-01')
            d1 = d0.advance(1, 'month')
            c = spp._correcao_mes(mes)

            def corr(i, c=c):
                alg = ee.String(ee.Algorithms.If(i.propertyNames().contains('versao_algoritmo'), i.get('versao_algoritmo'), 'V1.0'))
                ip = sm_padrao(ee, i)
                s5 = ee.Image(ee.Algorithms.If(alg.equals('V1.0'), ip.select('s5').multiply(c.select('c_ssur')).min(c.select('teto_ssur')),
                                               ip.select('s5')))
                s100 = ee.Image(ee.Algorithms.If(alg.equals('V1.0'), ip.select('s100').multiply(c.select('c_swat')).min(c.select('teto_swat')),
                                                 ip.select('s100')))
                return ee.Image.cat([s5, s100]).rename(['sab5', 'sab100'])
            sab = media(ee, ee.ImageCollection(sp.SAB).filterDate(d0, d1).filter(
                ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not()).map(corr), ['sab5', 'sab100'])
            partes = [sab]
            for nome, G, ok in (('ga', GA, a <= 2014), ('gb', GB, a >= 2000)):
                if ok:
                    gn = ['SoilMoi0_10cm_inst', 'SoilMoi10_40cm_inst', 'SoilMoi40_100cm_inst']
                    g = media(ee, G.filterDate(d0, d1).select(gn), gn)
                    partes += [g.select(0).divide(100).rename(f'{nome}5'), g.reduce(ee.Reducer.sum()).divide(1000).rename(f'{nome}100')]
            img = ee.Image.cat(partes)
            nomes = ['sab5', 'sab100'] + (['ga5', 'ga100'] if a <= 2014 else []) + (['gb5', 'gb100'] if a >= 2000 else [])
            imgs.append(img.rename([f'{v}__{a}{mes:02d}01' for v in nomes]))
            bandas += [f'{v}__{a}{mes:02d}01' for v in nomes]
        guardar(arq(a, k), reduzir(ee, sp, ee.Image.cat(imgs).toFloat(), cel.iloc[k:k + LOTE]), bandas)
        print(f'   hist: {n + 1} de {len(falta)} ({a}, lote {k // LOTE})', flush=True)
    print('✅ U: extração mensal pronta', flush=True)


def media(ee, col, nomes):
    """Média da coleção; mês sem imagem (2026 ainda não fechado, MODIS que falta) vira bandas mascaradas com os mesmos
    nomes em vez de imagem sem banda, que derrubava o pedido inteiro (07/12/2026, emenda 12: meses sem dado ficam de
    fora, em silêncio, e não param a extração)."""
    vazia = ee.Image.constant([0] * len(nomes)).rename(nomes).updateMask(ee.Image.constant(0)).toFloat()
    return ee.Image(ee.Algorithms.If(col.size().gt(0), col.mean().toFloat(), vazia))


# ---------------------------------------------------------------- emenda 13: SMAP L3 da tarde (18h, passagem ascendente)
SMAP3_ID = 'NASA/SMAP/SPL3SMP_E/006'


def img_pm(ee, dia):
    d = ee.Date(dia.isoformat())
    c = ee.ImageCollection(SMAP3_ID).filterDate(d, d.advance(1, 'day')).select('soil_moisture_pm')
    m = media(ee, c, ['soil_moisture_pm'])
    return m.updateMask(m.gt(-0.5).And(m.lt(1))).rename(f'smap3p__{dia:%Y%m%d}')


def dia_pm():
    """Emenda 13: a passagem da tarde do SMAP L3 nas mesmas células e dias do `dia` (3 meses por pedido)."""
    restaurar()
    ee, sp = ee_ini()
    cel = pd.read_csv(CEL)
    fim_dia = ultimo_dia(ee, sp)
    tri = pd.period_range('2015Q2', pd.Period(fim_dia, 'Q'), freq='Q')
    fim = limite()
    arq = lambda q, k: os.path.join(GRANDES, 'dia_pm', f'{q.year}_T{q.quarter}_{k // LOTE:02d}.npz')  # noqa: E731
    tarefas = [(q, k) for q in tri for k in range(0, len(cel), LOTE)]
    falta = [t for t in tarefas if not os.path.exists(arq(*t))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos (tarde do SMAP, até {fim_dia})', flush=True)
    for n, (q, k) in enumerate(falta):
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
            raise SystemExit(3)
        dias = [d.date() for d in pd.date_range(q.start_time, q.end_time.normalize()) if date(2015, 3, 31) <= d.date() <= fim_dia]
        img = ee.Image.cat([img_pm(ee, d) for d in dias]).toFloat()
        guardar(arq(q, k), reduzir(ee, sp, img, cel.iloc[k:k + LOTE]), [f'smap3p__{d:%Y%m%d}' for d in dias])
        print(f'   tarde: {n + 1} de {len(falta)} ({q}, lote {k // LOTE})', flush=True)
    print('✅ U: tarde do SMAP pronta', flush=True)


def alinhar(M, ids_m, datas_m, ids, datas):
    """Põe a matriz M (ids_m × datas_m) na ordem de ids × datas (NaN onde falta)."""
    out = np.full((len(ids), len(datas)), np.nan, np.float32)
    li = pd.Index(ids_m).get_indexer(ids)
    cj = pd.Index(datas_m).get_indexer(datas)
    r, c = np.flatnonzero(li >= 0), np.flatnonzero(cj >= 0)
    out[np.ix_(r, c)] = M[np.ix_(li[r], cj[c])]
    return out


def manha_tarde(am, pm):
    """Média das passagens que existem no dia (uma ou as duas)."""
    with np.errstate(all='ignore'):
        return np.where(np.isfinite(am) & np.isfinite(pm), (am + pm) / 2, np.where(np.isfinite(am), am, pm)).astype(np.float32)


def tarde():
    """Emenda 13: o U1/U2 com a tarde e com manhã + tarde como referência (a manhã segue a principal; a decisão não
    muda por aqui: se a recomendação mudar, o caso é marcado). Saída: U_SMAP_TARDE.md (não é *_quadro.csv)."""
    restaurar()
    cel, D, ids, datas, doy, mes, anos, U0, U0b, A, info = preparar()
    P, pid, pdat = ler('dia_pm', ['smap3p'])
    if not P:
        open(os.path.join(SAIDA, 'U_SMAP_TARDE.md'), 'w', encoding='utf-8').write('# U: tarde do SMAP\n\nExtração ainda não feita.\n')
        return 1
    pm = alinhar(P['smap3p'], pid, pdat, ids, datas)
    refs = {'manhã (principal)': D['smap3'], 'tarde': pm, 'manhã + tarde': manha_tarde(D['smap3'], pm)}
    AR = {k: anomalias(v, doy) for k, v in refs.items()}
    L = [f'# D37 U, emenda 13: SMAP L3 da manhã, da tarde e das duas ({D37.agora()}, Brasília)', '',
         'Só leitura. A manhã (6h) é a referência principal: perto das 6h o solo e a planta estão quase na mesma temperatura '
         'e a medida erra menos (O\'Neill et al., guia do SMAP L3). A tarde (18h) dobra as amostras e erra mais. Mesmas '
         'células, regras e métricas do `U.md`; IC por blocos de 2° e Holm.', '',
         '| Teste | Período | Referência | Células | Dias com SMAP (mediana por célula) | |viés| atual → SAB_V2 (m³/m³) | '
         'ubRMSE atual → SAB_V2 | r das anomalias atual → SAB_V2 | Recomendação | Muda em relação à manhã? |',
         '|---|---|---|---|---|---|---|---|---|---|']
    linhas = []
    for nome, per, sel in (('U2', '2015–2023', anos <= 2023), ('U1', '2026', anos == 2026),
                           ('U2b', '2024–2025 (anos do ajuste, só leitura)', (anos >= 2024) & (anos <= 2025))):
        mn = 30 if per == '2026' else 100
        base = None
        for ref, O in refs.items():
            Pa = metricas_celula(O[:, sel], U0[:, sel], AR[ref][:, sel], A['sm5'][:, sel], mn)
            Pb = metricas_celula(O[:, sel], U0b[:, sel], AR[ref][:, sel], A['U0b'][:, sel], mn)
            q = D37.quadro(Pa.join(info), Pb.join(info), ['abs_vies', 'ubrmse', 'r', 'rmse', 'r_anom'])
            rec = D37.recomendar(q, '|viés| (unidade)')
            base = rec if base is None else base
            nd = np.isfinite(O[:, sel]).sum(1)
            L.append(f'| {nome} | {per} | {ref} | {int(Pa.n.notna().sum())} | {np.median(nd[nd > 0]) if (nd > 0).any() else 0:.0f} | '
                     f'{np.nanmedian(Pa.abs_vies):.4f} → {np.nanmedian(Pb.abs_vies):.4f} | {np.nanmedian(Pa.ubrmse):.4f} → '
                     f'{np.nanmedian(Pb.ubrmse):.4f} | {np.nanmedian(Pa.r_anom):.3f} → {np.nanmedian(Pb.r_anom):.3f} | {rec} | '
                     f'{"—" if ref.startswith("manhã (") else ("não" if rec == base else "**sim**")} |')
            q.insert(0, 'referencia', ref)
            q.insert(0, 'periodo', per)
            q.insert(0, 'teste', nome)
            linhas.append(q)
            tc = colocacao_tripla(AR[ref][:, sel], A['gl5'][:, sel], A['U0b'][:, sel])
            if np.isfinite(tc[:, 0]).sum() >= 10:
                L[-1] = L[-1][:-2] + f' Colocação tripla (erro mediano): SMAP {np.nanmedian(tc[:, 0]):.4f}, SAB_V2 {np.nanmedian(tc[:, 2]):.4f}. |'
    pd.concat(linhas, ignore_index=True).to_csv(os.path.join(SAIDA, 'U_tarde_sens.csv'), index=False)
    open(os.path.join(SAIDA, 'U_SMAP_TARDE.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    print('✅ U: tarde do SMAP analisada', flush=True)


def sm_padrao(ee, i):
    """Bandas de umidade do solo com os nomes novos ou antigos (são os mesmos nos dois dicionários)."""
    return i.select(['soil_moisture_0_5cm_m3_m3', 'soil_moisture_0_100cm_m3_m3'], ['s5', 's100'])


# ---------------------------------------------------------------- análise
def ler(pasta, vars_):
    """→ {var: matriz células × datas (float32)}, ids das células, datas. Monta direto nas matrizes (pouca memória)."""
    arqs = sorted(glob.glob(os.path.join(GRANDES, pasta, '*.npz')))
    if not arqs:
        return {}, None, None
    ids, datas = set(), set()
    for a in arqs:
        z = np.load(a)
        ids.update(z['id'].tolist())
        datas.update(str(b).split('__')[1] for b in z['banda'])
    ids, datas = np.array(sorted(ids)), sorted(datas)
    li, cj = {v: i for i, v in enumerate(ids)}, {d: j for j, d in enumerate(datas)}
    out = {v: np.full((len(ids), len(datas)), np.nan, np.float32) for v in vars_}
    for a in arqs:
        z = np.load(a)
        rows = np.array([li[i] for i in z['id']])
        for j, b in enumerate(z['banda']):
            v, d = str(b).split('__')
            if v in out:
                out[v][rows, cj[d]] = z['val'][:, j]
    out = {v: m for v, m in out.items() if np.isfinite(m).any()}
    return out, ids, pd.to_datetime(datas, format='%Y%m%d')


def anomalias(M, doy, janela=31):
    """Tira o ciclo do ano de cada linha: média do dia do ano suavizada por média móvel circular de 31 dias."""
    doy = np.clip(np.asarray(doy), 1, 365) - 1
    ok = np.isfinite(M)
    s = np.zeros((len(M), 365))
    n = np.zeros((len(M), 365))
    for k in range(365):
        c = doy == k
        if c.any():
            s[:, k] = np.where(ok[:, c], M[:, c], 0).sum(1)
            n[:, k] = ok[:, c].sum(1)
    h = janela // 2
    sp_, np_ = np.concatenate([s[:, -h:], s, s[:, :h]], 1), np.concatenate([n[:, -h:], n, n[:, :h]], 1)
    cs, cn = np.cumsum(np.c_[np.zeros(len(M)), sp_], 1), np.cumsum(np.c_[np.zeros(len(M)), np_], 1)
    clim = (cs[:, janela:] - cs[:, :-janela]) / np.maximum(cn[:, janela:] - cn[:, :-janela], 1)
    clim[(cn[:, janela:] - cn[:, :-janela]) < 10] = np.nan
    return M - clim[:, doy]


def anomalias_mensais(M, meses):
    meses = np.asarray(meses) - 1
    out = np.full(M.shape, np.nan, np.float32)
    for m in range(12):
        c = meses == m
        if c.any():
            out[:, c] = M[:, c] - np.nanmean(M[:, c], 1, keepdims=True)
    return out


def colocacao_tripla(X, Y, Z, minimo=100):
    """Erro (desvio padrão) de cada uma de três séries com erros independentes (Stoffelen 1998; Gruber et al. 2016),
    pela covariância, por linha. X, Y, Z: anomalias."""
    ok = np.isfinite(X) & np.isfinite(Y) & np.isfinite(Z)
    n = ok.sum(1)
    out = np.full((len(X), 3), np.nan)
    for k in np.flatnonzero(n >= minimo):
        x, y, z = X[k, ok[k]], Y[k, ok[k]], Z[k, ok[k]]
        Q = np.cov(np.vstack([x, y, z]))
        with np.errstate(all='ignore'):
            ex = Q[0, 0] - Q[0, 1] * Q[0, 2] / Q[1, 2]
            ey = Q[1, 1] - Q[0, 1] * Q[1, 2] / Q[0, 2]
            ez = Q[2, 2] - Q[0, 2] * Q[1, 2] / Q[0, 1]
        out[k] = np.sqrt(np.clip([ex, ey, ez], 0, None))
    return out


def metricas_celula(O, S, AO, AS, minimo):
    pu = D37.metricas_de_somas(D37.somas(O, S), minimo)
    pa = D37.metricas_de_somas(D37.somas(AO, AS), minimo)
    pu['r_anom'] = pa.r.to_numpy()
    return pu


def preparar():
    """Dados do dia, U0 (atual), U0b (SAB_V2) e anomalias (comum à análise e à da tarde, emenda 13)."""
    import d35_emenda6_local as E6
    cel = pd.read_csv(CEL)
    D, ids, datas = ler('dia', DIA_VARS)
    cel = cel.set_index('id').reindex(ids).reset_index()
    doy = datas.dayofyear.to_numpy()
    mes = datas.month.to_numpy()
    anos = datas.year.to_numpy()
    # U0b: viés por região e mês ajustado nos pontos de 2024–2025 (metade de escolha), como no U1 e na decisão
    t = E6.carregar_u()
    p = t.drop_duplicates('ponto')[['ponto', 'regiao']]
    esc_p = dict(zip(p.ponto, E6.dividir(p.regiao.to_numpy())))
    cal = t[t.ponto.map(esc_p) & t.ano.isin([2024, 2025])].assign(U0=lambda x: x.sm5)
    b = E6.vies_regiao_mes(cal, 'U0')
    tab = np.zeros((len(D37.REG), 13))
    for (rg, ms), v in b.items():
        if rg in D37.REG:
            tab[D37.REG.index(rg), int(ms)] = v
    ri = np.array([D37.REG.index(r) if r in D37.REG else -1 for r in cel.regiao])
    U0 = D['sm5']
    U0b = np.empty_like(U0)
    por = cel.porosidade.to_numpy(float)
    for k in range(len(U0)):
        c = tab[ri[k], mes] if ri[k] >= 0 else 0.0
        U0b[k] = np.clip(U0[k] - c, 0.02, por[k] if np.isfinite(por[k]) else 0.6)
    U0b[~np.isfinite(U0)] = np.nan
    A = {k: anomalias(D[k], doy) for k in ('smap3', 'gl5', 'sm5', 'sm100', 'smap4r', 'gl100')}
    A['U0b'] = anomalias(U0b, doy)
    info = cel[['regiao', 'clima', 'lat', 'lon']].reset_index(drop=True)
    return cel, D, ids, datas, doy, mes, anos, U0, U0b, A, info


def analise():
    restaurar()
    cel, D, ids, datas, doy, mes, anos, U0, U0b, A, info = preparar()
    L = [f'# D37 U1–U4: umidade volumétrica do solo em todas as células do Brasil ({D37.agora()}, Brasília)', '',
         f'Regras: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emendas 2, 4 e 5). Só leitura. {len(cel)} células de '
         f'{LADO}×{LADO} pixels (~33 km, a escala do SMAP), média da área de cada fonte na grade do SAB. Dias: '
         f'{datas.min():%d/%m/%Y} a {datas.max():%d/%m/%Y}. SAB_V2 = U0b (viés por região e mês ajustado nos pontos de '
         '2024–2025; aqui medido em anos que o ajuste não viu). IC 95% por blocos de 2°, Holm entre os estratos. '
         f'Meta do SMAP: ubRMSE ≤ {META_UB} m³/m³.', '']
    QQ, recs = [], {}
    for nome, per, sel in (('U2', '2015–2023', anos <= 2023), ('U1', '2026', anos == 2026),
                           ('U2b', '2024–2025 (anos do ajuste, só leitura)', (anos >= 2024) & (anos <= 2025))):
        mn = 30 if per == '2026' else 100
        Pa = metricas_celula(D['smap3'][:, sel], U0[:, sel], A['smap3'][:, sel], A['sm5'][:, sel], mn)
        Pb = metricas_celula(D['smap3'][:, sel], U0b[:, sel], A['smap3'][:, sel], A['U0b'][:, sel], mn)
        q = D37.quadro(Pa.join(info), Pb.join(info), ['abs_vies', 'ubrmse', 'r', 'rmse', 'r_anom'])
        q.insert(0, 'periodo', per)
        q.insert(0, 'teste', nome)
        QQ.append(q)
        recs[nome] = D37.recomendar(q, '|viés| (unidade)')
        tc_a = colocacao_tripla(A['smap3'][:, sel], A['gl5'][:, sel], A['sm5'][:, sel])
        tc_b = colocacao_tripla(A['smap3'][:, sel], A['gl5'][:, sel], A['U0b'][:, sel])
        L += [f'## {nome}: 0–5 cm × SMAP L3, {per}', '', f'**Recomendação (regra fixada; principal |viés|): {recs[nome]}.**', '',
              f'Células com ubRMSE ≤ {META_UB} m³/m³: atual {100 * np.nanmean(Pa.ubrmse <= META_UB):.0f}%, SAB_V2 '
              f'{100 * np.nanmean(Pb.ubrmse <= META_UB):.0f}% (de {int(Pa.ubrmse.notna().sum())}).', '',
              '**Colocação tripla** (erro de cada fonte nas anomalias, m³/m³, mediana por estrato; nenhuma é tratada como verdade):', '',
              '| Estrato | Células | SMAP L3 | GLDAS 2.1 | SAB atual | SAB_V2 |', '|---|---|---|---|---|---|']
        for tipo, valor, s in D37.estratos_de(info):
            k = s & np.isfinite(tc_a[:, 0])
            if k.sum() < 10:
                continue
            L.append(f'| {valor} | {k.sum()} | {np.nanmedian(tc_a[k, 0]):.4f} | {np.nanmedian(tc_a[k, 1]):.4f} | '
                     f'{np.nanmedian(tc_a[k, 2]):.4f} | {np.nanmedian(tc_b[k, 2]):.4f} |')
        L += ['', '### Quadro do D35 (por célula; atual → SAB_V2)', ''] + D37.tabela_quadro(q, 4) + ['']
    # U4: 0–100 cm (como está; o SAB_V2 não muda esta banda)
    L += ['## U4: 0–100 cm, como está (o SAB_V2 não muda esta banda)', '',
          'SMAP L4 é modelo com assimilação (não é observação independente); GLDAS 2.1 também é modelo.', '',
          '| Período | Referência | Estrato | Células | Viés (m³/m³) | ubRMSE | r | r das anomalias |', '|---|---|---|---|---|---|---|---|']
    for per, sel in (('2015–2023', anos <= 2023), ('2024–2026', anos >= 2024)):
        for ref, k_o in (('SMAP L4', 'smap4r'), ('GLDAS 2.1', 'gl100')):
            P = metricas_celula(D[k_o][:, sel], D['sm100'][:, sel], A[k_o][:, sel], A['sm100'][:, sel], 100)
            for tipo, valor, s in D37.estratos_de(info):
                x = P[s]
                if x.n.notna().sum() < 10:
                    continue
                L.append(f'| {per} | {ref} | {valor} | {int(x.r.notna().sum())} | {x.vies.median():+.4f} | '
                         f'{x.ubrmse.median():.4f} | {x.r.median():.3f} | {x.r_anom.median():.3f} |')
    L.append('')
    # U3: histórico mensal
    H, hid, hdat = ler('hist', HIST_VARS)
    if H:
        celh = pd.read_csv(CEL).set_index('id').reindex(hid).reset_index()
        infh = celh[['regiao', 'clima', 'lat', 'lon']]
        hm, ha = hdat.month.to_numpy(), hdat.year.to_numpy()
        L += ['## U3: 1961–2014, anomalias mensais × GLDAS (modelo; só o ritmo, não o nível)', '',
              '| Período | Referência | Camada | Estrato | Células | r mediano das anomalias |', '|---|---|---|---|---|---|']
        for per, a0, a1, g in (('1961–1980', 1961, 1980, 'ga'), ('1981–2000', 1981, 2000, 'ga'),
                               ('2001–2014', 2001, 2014, 'ga'), ('2001–2014', 2001, 2014, 'gb'), ('2015–2026', 2015, 2026, 'gb')):
            sel = (ha >= a0) & (ha <= a1)
            for cam in ('5', '100'):
                if f'{g}{cam}' not in H:
                    continue
                O, S = H[f'{g}{cam}'][:, sel], H[f'sab{cam}'][:, sel]
                P = D37.metricas_de_somas(D37.somas(anomalias_mensais(O, hm[sel]), anomalias_mensais(S, hm[sel])), 60)
                for tipo, valor, s in D37.estratos_de(infh):
                    if P[s].r.notna().sum() < 10:
                        continue
                    L.append(f'| {per} | GLDAS {"2.0" if g == "ga" else "2.1"} | {"0–5" if cam == "5" else "0–100"} cm | '
                             f'{valor} | {int(P[s].r.notna().sum())} | {P[s].r.median():.3f} |')
        # degrau de 2015: diferença média SAB − GLDAS 2.1 por ano (0–5 cm), por região
        L += ['', '### Degrau na virada 2014 → 2016 (SAB − GLDAS 2.1, 0–5 cm, média do ano, m³/m³)', '',
              '| Região | 2012–2014 | 2016–2018 | Mudança | p95 natural (anos 2001–2011) |', '|---|---|---|---|---|']
        if 'gb5' in H:
            dif = H['sab5'] - H['gb5']
            for r in D37.REG:
                s = (infh.regiao == r).to_numpy()
                serie = pd.Series(np.nanmean(dif[s], 0), index=ha).groupby(level=0).mean()
                antes, depois = serie.loc[2012:2014].mean(), serie.loc[2016:2018].mean()
                nat = [abs(serie.loc[a + 4:a + 6].mean() - serie.loc[a:a + 2].mean()) for a in range(2001, 2006)]
                L.append(f'| {r} | {antes:+.4f} | {depois:+.4f} | {depois - antes:+.4f} | {np.percentile(nat, 95):.4f} |')
    else:
        L += ['## U3', '', 'Extração mensal (hist) ainda não feita.']
    Q = pd.concat(QQ, ignore_index=True)
    os.makedirs(SAIDA, exist_ok=True)
    Q.to_csv(os.path.join(SAIDA, 'U_quadro.csv'), index=False)
    pd.DataFrame([{'teste': k, 'recomendacao': v} for k, v in recs.items()]).to_csv(
        os.path.join(SAIDA, 'U_recomendacoes.csv'), index=False)
    open(os.path.join(SAIDA, 'U.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:60]), flush=True)
    print('✅ U: análise pronta', flush=True)


def sintetico():
    rng = np.random.default_rng(5)
    n, nd = 40, 3 * 365
    doy = np.tile(np.arange(1, 366), 3)
    ciclo = 0.25 + 0.08 * np.sin(2 * np.pi * doy / 365)
    sinal = np.cumsum(rng.normal(0, 0.01, (n, nd)), 1) * 0.3
    verd = ciclo + sinal
    X = verd + rng.normal(0, 0.03, (n, nd))      # erro 0,03
    Y = verd + rng.normal(0, 0.02, (n, nd))      # erro 0,02
    Z = 1.3 * verd + rng.normal(0, 0.01, (n, nd))  # escala diferente, erro 0,01
    ax, ay, az = anomalias(X, doy), anomalias(Y, doy), anomalias(Z, doy)
    assert abs(np.nanmean(ax)) < 0.01
    tc = colocacao_tripla(ax, ay, az)
    med = np.nanmedian(tc, 0)
    assert abs(med[0] - 0.03) < 0.006 and abs(med[1] - 0.02) < 0.006 and abs(med[2] - 0.01) < 0.006, med
    m = anomalias_mensais(np.array([[1.0, 2, 3, 5]]), [1, 1, 2, 2])
    assert np.allclose(m, [[-0.5, 0.5, -1, 1]])
    # emenda 13: alinhar e juntar manhã e tarde
    M = np.arange(6, dtype=np.float32).reshape(2, 3)
    al = alinhar(M, [10, 20], pd.to_datetime(['2020-01-01', '2020-01-02', '2020-01-03']), np.array([20, 30]),
                 pd.to_datetime(['2020-01-02', '2020-01-05']))
    assert al[0, 0] == 4 and np.isnan(al[0, 1]) and np.isnan(al[1]).all(), al
    mt = manha_tarde(np.array([0.2, np.nan, 0.2, np.nan]), np.array([0.4, 0.3, np.nan, np.nan]))
    assert np.allclose(mt[:3], [0.3, 0.3, 0.2]) and np.isnan(mt[3]), mt
    print(f'D37 U sintético: ok (colocação tripla recupera os erros 0,03 / 0,02 / 0,01: {med.round(4)}; manhã + tarde)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D37U_SINTETICO') == '1':
        sys.exit(0)
    sys.exit({'celulas': celulas, 'dia': dia, 'hist': hist, 'analise': analise, 'dia_pm': dia_pm,
              'tarde': tarde}[sys.argv[1]]() or 0)
