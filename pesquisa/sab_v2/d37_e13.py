# D37 emenda 13 (pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md; autorizada pelo responsável em 07/12/2026: "Sim, pode
# fazer a emenda 13 com tudo"): as variáveis das bases que já usamos e que ficaram sem conferir. Só leitura.
#   mensal:  médias do mês nas células do U (~33 km), 1961–2026, cada fonte no próprio período (mês sem imagem fica de
#            fora em silêncio, emenda 12):
#            SAB: evapotranspiração de referência, evapotranspiração real e déficit hídrico (ETo − ET real, ≥ 0; a
#                 mesma conta da rotina de pedidos), mm/mês;
#            TerraClimate (IDAHO_EPSCOR/TERRACLIMATE): déficit hídrico (def), evapotranspiração real (aet) e de
#                 referência (pet, Penman–Monteith), mm/mês;
#            SMAP L4 (NASA/SMAP/SPL4SMGP/008, modelo com assimilação): evapotranspiração (mm/mês), temperatura do
#                 solo da 1ª camada e da superfície (°C), 2015–2026;
#            MODIS Aqua MYD11A2 (13h30 e 01h30): temperatura de superfície de dia e de noite (°C), 2002–2026;
#            MOD16A2GF: evapotranspiração potencial (mm/mês; definição diferente da FAO-56: só o ritmo), 2001–2026
#            → grandes/d37_e13/mensal/<ano>_<lote>.npz
#   camels:  CAMELS-BR v1.1 (Chagas et al., 2020; doi:10.5281/zenodo.3964745; CC-BY-4.0), por bacia e mês, 1980–2018:
#            precipitação MSWEP, CPC e CHIRPS; temperaturas mínima, média e máxima do CPC; evapotranspiração real do
#            MGB. Mês vale com ≥ 90% dos dias e no máximo 3 seguidos faltando (emendas 11 e 12)
#            → pesquisa/dados/camels_d12/e13_mensal.csv.gz
#   analise: SAB (como está) × cada referência, por célula ou bacia; mediana por estrato (Brasil, regiões, climas);
#            viés, MAE, r e r das anomalias mensais → pesquisa/resultados_d37/E13.md
#     python pesquisa/sab_v2/d37_e13.py mensal | camels | analise        (D37E13_SINTETICO=1: só o teste sintético)
import calendar
import glob
import io
import os
import subprocess
import sys
import time
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (RAIZ, PESQ, AQUI, os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'solo'), os.path.join(PESQ, 'cascata'),
          os.path.join(PESQ, 'escoamento')):
    sys.path.insert(0, p)
import d37_aprovacao as D37  # noqa: E402

GRANDES = os.path.join(RAIZ, 'grandes', 'd37_e13')
SAIDA = os.path.join(PESQ, 'resultados_d37')
CAM = os.path.join(PESQ, 'dados', 'camels_d12')
ARQ_CAMELS = os.path.join(CAM, 'e13_mensal.csv.gz')
ZENODO = 'https://zenodo.org/records/3964745/files/{}?download=1'
ZIPS = {'pr_chirps': '05_CAMELS_BR_precipitation_chirps.zip', 'pr_mswep': '06_CAMELS_BR_precipitation_mswep.zip',
        'pr_cpc': '07_CAMELS_BR_precipitation_cpc.zip', 'et_mgb': '09_CAMELS_BR_evapotransp_mgb.zip',
        'tmin_cpc': '11_CAMELS_BR_temperature_min_cpc.zip', 'tmed_cpc': '12_CAMELS_BR_temperature_mean_cpc.zip',
        'tmax_cpc': '13_CAMELS_BR_temperature_max_cpc.zip'}
SOMA_CAMELS = ('pr_chirps', 'pr_mswep', 'pr_cpc', 'et_mgb')
A_VARS = ['sab_eto', 'sab_etr', 'sab_def', 'tc_def', 'tc_aet', 'tc_pet', 'l4_et', 'l4_ts', 'l4_tsup']
B_VARS = ['aqd', 'aqn', 'm16_pet']
SOMA_CEL = ('sab_eto', 'sab_etr', 'sab_def', 'tc_def', 'tc_aet', 'tc_pet', 'l4_et', 'm16_pet')


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


def restaurar():
    """Junta os artefatos desta pasta e os do S (temperaturas do SAB e do MODIS Terra, grandes/d37_resto/s)."""
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        import artefatos_grandes
        artefatos_grandes.restaurar({'d37_e13', 'd37_resto', 'd37_u'}, marca=os.path.join(GRANDES, '.restaurado'))


def ee_ini():
    import sab_pedido as sp
    import ee
    ee.Initialize(project=sp.PROJETO)
    return ee, sp


# ================================================================ mensal (Earth Engine, só leitura)
def imagens_mes(ee, sp, U, ano, m):
    """(imagem na grade do SAB, imagem a 1 km) do mês, com os nomes de A_VARS e B_VARS (bandas mascaradas onde a
    fonte não tem o mês)."""
    d0 = ee.Date.fromYMD(ano, m, 1)
    d1 = d0.advance(1, 'month')
    dias = calendar.monthrange(ano, m)[1]

    def et(i):
        novo = i.bandNames().contains('et_potencial')
        x = ee.Image(ee.Algorithms.If(novo, i.select(['et_potencial', 'et_real'], ['eto', 'etr']),
                                      i.select(['et_potential_mm', 'et_actual_mm'], ['eto', 'etr'])))
        etr = x.select('etr').min(x.select('eto'))
        return ee.Image.cat([x.select('eto'), etr, x.select('eto').subtract(etr).max(0).rename('def')]).toFloat()
    sab = ee.ImageCollection(sp.SAB).filterDate(d0, d1).filter(
        ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not()).map(et)
    s = U.media(ee, sab, ['eto', 'etr', 'def']).multiply(dias)                     # média do dia × dias = mm/mês
    tc = U.media(ee, ee.ImageCollection('IDAHO_EPSCOR/TERRACLIMATE').filterDate(d0, d1).select(['def', 'aet', 'pet']),
                 ['def', 'aet', 'pet']).multiply(0.1)
    l4n = ['land_evapotranspiration_flux', 'soil_temp_layer1', 'surface_temp']
    l4 = U.media(ee, ee.ImageCollection('NASA/SMAP/SPL4SMGP/008').filterDate(d0, d1).select(l4n), l4n)
    a = ee.Image.cat([s, tc, l4.select(0).multiply(86400 * dias), l4.select([1, 2]).subtract(273.15)]).rename(
        [f'{v}__{ano}{m:02d}01' for v in A_VARS])
    ln = ['LST_Day_1km', 'LST_Night_1km']
    aq = U.media(ee, ee.ImageCollection('MODIS/061/MYD11A2').filterDate(d0, d1).select(ln), ln).multiply(0.02).subtract(273.15)
    m16 = ee.ImageCollection('MODIS/061/MOD16A2GF').filterDate(d0, d1).select('PET').map(
        lambda i: i.updateMask(i.lt(32700)).multiply(0.1 / 8))                      # kg/m²/8 dias → mm/dia
    pet = U.media(ee, m16, ['PET']).multiply(dias)
    b = ee.Image.cat([aq, pet]).rename([f'{v}__{ano}{m:02d}01' for v in B_VARS])
    return a, b


def pedir(img, fc, tentativas=4, **kw):
    import ee
    for k in range(tentativas):
        try:
            return img.reduceRegions(collection=fc, reducer=ee.Reducer.mean(), **kw).getInfo()['features']
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {str(e)[:150]}; de novo', flush=True)
            time.sleep(30 * (k + 1))
    raise RuntimeError('Earth Engine não respondeu')


def mensal():
    restaurar()
    ee, sp = ee_ini()
    import d37_u as U
    cel = pd.read_csv(U.CEL)
    fim = limite()
    pasta = os.path.join(GRANDES, 'mensal')
    os.makedirs(pasta, exist_ok=True)
    tarefas = [(a, k) for a in range(1961, 2027) for k in range(0, len(cel), U.LOTE)]
    arq = lambda a, k: os.path.join(pasta, f'{a}_{k // U.LOTE:02d}.npz')  # noqa: E731
    falta = [t for t in tarefas if not os.path.exists(arq(*t))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    for n, (a, k) in enumerate(falta):                     # um pedido por vez; meio ano por pedido (memória)
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
            raise SystemExit(3)
        fc = U.poligonos(ee, sp, cel.iloc[k:k + U.LOTE])
        fs_all, bandas = {}, []
        for meses in (range(1, 7), range(7, 13)):
            ims = [imagens_mes(ee, sp, U, a, m) for m in meses]
            A = ee.Image.cat([x[0] for x in ims]).toFloat()
            B = ee.Image.cat([x[1] for x in ims]).toFloat()
            fa = pedir(A, fc, crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=4)
            fb = pedir(B, fc, scale=1000, tileScale=8)                          # média da área a 1 km (regra 2)
            for f in fa + fb:
                fs_all.setdefault(f['properties']['id'], {}).update(f['properties'])
            bandas += [f'{v}__{a}{m:02d}01' for m in meses for v in A_VARS + B_VARS]
        U.guardar(arq(a, k), [{'properties': p} for p in fs_all.values()], bandas)
        print(f'   mensal: {n + 1} de {len(falta)} ({a}, lote {k // U.LOTE})', flush=True)
    print('✅ E13: extração mensal pronta', flush=True)


# ================================================================ CAMELS-BR (Zenodo, sem Earth Engine)
def mes_valido(g, fmin=0.9, gmax=4):
    """Regra das emendas 11 e 12 num mês de série diária: ≥ 90% dos dias e menos de gmax dias seguidos faltando."""
    v = g.to_numpy(float)
    ok = np.isfinite(v)
    if ok.mean() < fmin - 1e-9:
        return False
    seq = maior = 0
    for o in ok:
        seq = 0 if o else seq + 1
        maior = max(maior, seq)
    return maior < gmax


def mensal_de_diario(d, col, soma):
    """d: year, month, day, valor (dias faltando como NaN ou ausentes) → mensal com a regra do mês."""
    d = d.rename(columns={'year': 'ano', 'month': 'mes', 'day': 'dia'})
    d['data'] = pd.to_datetime(d[['ano', 'mes', 'dia']].rename(columns={'ano': 'year', 'mes': 'month', 'dia': 'day'}),
                               errors='coerce')
    d = d.dropna(subset=['data']).set_index('data')[col]
    d = d.reindex(pd.date_range(f'{d.index.min():%Y-%m}-01', d.index.max() + pd.offsets.MonthEnd(0)))
    g = d.groupby([d.index.year, d.index.month])
    val = g.mean() * g.size() if soma else g.mean()          # total = média dos dias com dado × dias do mês
    ok = g.apply(mes_valido)
    out = val[ok.reindex(val.index).fillna(False).astype(bool)]
    out.index.names = ['ano', 'mes']
    return out.rename(col)


def camels():
    tmp = os.path.join(RAIZ, 'grandes', 'tmp_e13_camels')
    os.makedirs(tmp, exist_ok=True)
    partes = {}
    for col, nome in ZIPS.items():
        z = os.path.join(tmp, nome)
        if not os.path.exists(z):
            subprocess.run(['curl', '-sL', '--retry', '4', '--max-time', '900', '-o', z, ZENODO.format(nome)], check=True)
        series = []
        with zipfile.ZipFile(z) as f:
            for nm in f.namelist():
                if not nm.endswith('.txt'):
                    continue
                gid = int(os.path.basename(nm).split('_')[0])
                d = pd.read_csv(io.BytesIO(f.read(nm)), sep=r'\s+')
                d = d.rename(columns={d.columns[-1]: col})
                d.loc[d[col] < (-50 if col.startswith('t') else 0), col] = np.nan     # faltas e valores impossíveis
                s = mensal_de_diario(d, col, col in SOMA_CAMELS).reset_index()
                s.insert(0, 'id', gid)
                series.append(s)
        partes[col] = pd.concat(series, ignore_index=True)
        print(f'   {col}: {partes[col].id.nunique()} bacias, {len(partes[col])} meses válidos', flush=True)
    out = None
    for col, x in partes.items():
        out = x if out is None else out.merge(x, on=['id', 'ano', 'mes'], how='outer')
    out = out.sort_values(['id', 'ano', 'mes']).round(2)
    os.makedirs(CAM, exist_ok=True)
    out.to_csv(ARQ_CAMELS, index=False)
    print(f'✅ E13: CAMELS-BR mensal pronto ({out.id.nunique()} bacias, {len(out)} linhas) → {ARQ_CAMELS}', flush=True)


# ================================================================ análise
def anomalia_mensal(M, mes):
    """Matriz unidade × mês: tira a média do mesmo mês do ano em cada linha."""
    out = np.full_like(M, np.nan, dtype=np.float64)
    for m in range(1, 13):
        k = mes == m
        if k.any():
            with np.errstate(all='ignore'):
                out[:, k] = M[:, k] - np.nanmean(M[:, k], 1, keepdims=True)
    return out


def tabela_celulas(L, info, var, ref, O, S, mes, per, minimo, so_ritmo=False, un='mm/mês'):
    P = D37.metricas_de_somas(D37.somas(O, S), minimo)
    Pa = D37.metricas_de_somas(D37.somas(anomalia_mensal(O, mes), anomalia_mensal(S, mes)), minimo)
    for tipo, valor, s_ in D37.estratos_de(info):
        x = P[s_]
        if x.r.notna().sum() < 10:
            continue
        if so_ritmo:
            L.append(f'| {var} | {ref} | {per} | {valor} | {int(x.r.notna().sum())} | — (só ritmo) | — | {x.r.median():.3f} | '
                     f'{Pa[s_].r.median():.3f} |')
        else:
            vp = f' ({x.vies_pct.median():+.1f}%)' if un.startswith('mm') else ''
            L.append(f'| {var} | {ref} | {per} | {valor} | {int(x.r.notna().sum())} | {x.media_obs.median():.2f} → '
                     f'{x.media_sab.median():.2f}: {x.vies.median():+.2f}{vp} | {x.mae.median():.2f} | {x.r.median():.3f} | '
                     f'{Pa[s_].r.median():.3f} |')


def analise_celulas(L):
    import d37_u as U
    U.GRANDES = GRANDES
    H, ids, datas = U.ler('mensal', A_VARS + B_VARS)
    if not H:
        L += ['## Células (TerraClimate, SMAP L4, MODIS Aqua, MOD16)', '', 'Extração (`mensal`) ainda não feita.', '']
        return
    U.GRANDES = os.path.join(RAIZ, 'grandes', 'd37_resto')
    S_, sid, sdat = U.ler('s', ['tsolo', 'tfolha', 'lstd', 'lstn'])
    for k, M in S_.items():                                    # temperaturas do SAB e do Terra (do S), mesma ordem
        H[k] = U.alinhar(M, sid, sdat, ids, datas)
    cel = pd.read_csv(U.CEL).set_index('id').reindex(ids).reset_index()
    info = cel[['regiao', 'clima', 'lat', 'lon']]
    mes, ano = datas.month.to_numpy(), datas.year.to_numpy()
    with np.errstate(all='ignore'):
        if 'aqd' in H and 'aqn' in H:
            H['aqm'] = np.nanmean(np.stack([H['aqd'], H['aqn']]), 0)
        if all(k in H for k in ('lstd', 'lstn', 'aqd', 'aqn')):
            H['m4'] = np.nanmean(np.stack([H['lstd'], H['lstn'], H['aqd'], H['aqn']]), 0)
    L += ['## Células de ~33 km (média do mês; SAB como está)', '',
          'Viés = SAB − referência, mediana por célula. As referências são modelos ou satélite, não medição no chão: '
          'dizem o quanto o SAB concorda com elas. MOD16 (evapotranspiração potencial) tem outra definição: só o ritmo '
          '(r das anomalias mensais). As temperaturas do MODIS são de um instante (a hora da passagem); cada horário é '
          'comparado separado e a média dos 4 horários (Terra 10h30/22h30 + Aqua 13h30/01h30) vem ao lado.', '',
          '| Variável | Referência | Período | Estrato | Células | Média ref. → SAB: viés | MAE | r | r das anomalias |',
          '|---|---|---|---|---|---|---|---|---|']
    per_h = (('1961–1990', (ano >= 1961) & (ano <= 1990)), ('1991–2025', (ano >= 1991) & (ano <= 2025)), ('2026', ano == 2026))
    per_s = (('2001–2025', (ano >= 2001) & (ano <= 2025)), ('2026', ano == 2026))
    casos = [('déficit hídrico', 'TerraClimate (def)', 'sab_def', 'tc_def', per_h, False, 'mm/mês'),
             ('evapotranspiração real', 'TerraClimate (aet)', 'sab_etr', 'tc_aet', per_h, False, 'mm/mês'),
             ('evapotranspiração real', 'SMAP L4', 'sab_etr', 'l4_et', per_s, False, 'mm/mês'),
             ('evapotranspiração de referência', 'TerraClimate (pet, Penman–Monteith)', 'sab_eto', 'tc_pet', per_h, False, 'mm/mês'),
             ('evapotranspiração de referência', 'MOD16 (potencial)', 'sab_eto', 'm16_pet', per_s, True, 'mm/mês'),
             ('temperatura do solo', 'SMAP L4 (1ª camada)', 'tsolo', 'l4_ts', per_s, False, '°C'),
             ('temperatura do solo', 'MODIS Aqua (01h30)', 'tsolo', 'aqn', per_s, False, '°C'),
             ('temperatura da folha', 'SMAP L4 (superfície)', 'tfolha', 'l4_tsup', per_s, False, '°C'),
             ('temperatura da folha', 'MODIS Aqua (13h30)', 'tfolha', 'aqd', per_s, False, '°C'),
             ('temperatura da folha', 'MODIS Aqua (01h30)', 'tfolha', 'aqn', per_s, False, '°C'),
             ('temperatura da folha', 'MODIS Aqua (média dia e noite)', 'tfolha', 'aqm', per_s, False, '°C'),
             ('temperatura da folha', 'MODIS Terra + Aqua (4 horários)', 'tfolha', 'm4', per_s, False, '°C')]
    for var, ref, ks, ko, pers, ritmo, un in casos:
        if ks not in H or ko not in H:
            continue
        for per, sel in pers:
            if not sel.any():
                continue
            tabela_celulas(L, info, var, ref, H[ko][:, sel], H[ks][:, sel], mes[sel], per,
                           6 if per == '2026' else 24, ritmo, un)
    L.append('')


def analise_bacias(L):
    if not os.path.exists(ARQ_CAMELS):
        L += ['## Bacias do CAMELS-BR', '', 'Preparação (`camels`) ainda não feita.', '']
        return
    import d12_tabela as TB
    import estratos as X
    c = pd.read_csv(ARQ_CAMELS)
    sab = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(PESQ, 'resultados_d12', 'mensal', '*.csv.gz')))],
                    ignore_index=True)[['id', 'ano', 'mes', 'chuva', 'tmax', 'tmin', 'et_real']]
    b = pd.read_csv(os.path.join(CAM, 'bacias.csv'))
    b['regiao'] = TB.regiao_ibge(b)
    b['clima'] = X.estratos(b.gauge_lat.values, b.gauge_lon.values)['clima']
    b = b.rename(columns={'gauge_id': 'id'})[['id', 'regiao', 'clima', 'gauge_lat', 'gauge_lon']]
    x = sab.merge(c, on=['id', 'ano', 'mes']).merge(b, on='id')
    x['tmed_sab'] = (x.tmax + x.tmin) / 2
    L += ['## Bacias do CAMELS-BR (897 bacias, média da bacia, mês; SAB como está)', '',
          'Mês da referência válido com ≥ 90% dos dias e no máximo 3 seguidos faltando (emendas 11 e 12). Independência: '
          'o CPC usa estações do GTS (parte delas também está no BR-DWGD) e o MSWEP mistura satélite, reanálise e '
          'estações; o CHIRPS mistura satélite e estações; o MGB é modelo hidrológico. Viés = SAB − referência.', '',
          '| Variável | Referência | Período | Estrato | Bacias | Média ref. → SAB: viés | MAE | r | r das anomalias |',
          '|---|---|---|---|---|---|---|---|---|']
    casos = [('precipitação', 'MSWEP', 'chuva', 'pr_mswep', 'mm/mês'), ('precipitação', 'CPC', 'chuva', 'pr_cpc', 'mm/mês'),
             ('precipitação', 'CHIRPS (CAMELS-BR)', 'chuva', 'pr_chirps', 'mm/mês'),
             ('temperatura máxima do ar', 'CPC', 'tmax', 'tmax_cpc', '°C'),
             ('temperatura mínima do ar', 'CPC', 'tmin', 'tmin_cpc', '°C'),
             ('temperatura média do ar ((máx + mín)/2)', 'CPC (média)', 'tmed_sab', 'tmed_cpc', '°C'),
             ('evapotranspiração real', 'MGB (modelo)', 'et_real', 'et_mgb', 'mm/mês')]
    for var, ref, ks, ko, un in casos:
        if ko not in x:
            continue
        for per, a0, a1 in (('1980–2000', 1980, 2000), ('2001–2018', 2001, 2018), ('1980–2018', 1980, 2018)):
            y = x[x.ano.between(a0, a1)].dropna(subset=[ks, ko]).copy()
            if y.id.nunique() < 10:
                continue
            cl = y.groupby(['id', 'mes'])[[ks, ko]].transform('mean')
            y['ao'], y['as'] = y[ko] - cl[ko], y[ks] - cl[ks]
            pu = D37.por_unidade(y, 'id', ko, ks, minimo=24).merge(b, on='id')
            pa = D37.por_unidade(y, 'id', 'ao', 'as', minimo=24)[['id', 'r']].rename(columns={'r': 'r_anom'})
            pu = pu.merge(pa, on='id', how='left')
            for tipo, valor, s_ in D37.estratos_de(pu):
                g = pu[s_]
                if len(g) < 10:
                    continue
                vp = f' ({g.vies_pct.median():+.1f}%)' if un.startswith('mm') else ''
                L.append(f'| {var} | {ref} | {per} | {valor} | {len(g)} | {g.media_obs.median():.2f} → {g.media_sab.median():.2f}: '
                         f'{g.vies.median():+.2f}{vp} | {g.mae.median():.2f} | {g.r.median():.3f} | {g.r_anom.median():.3f} |')
    L.append('')


def analise():
    restaurar()
    L = [f'# D37 emenda 13: variáveis das bases que já usamos e ficaram sem conferir ({D37.agora()}, Brasília)', '',
         'Regras: emenda 13 de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`. Só leitura. Estas conferências medem o SAB '
         '**como está** (as variáveis daqui não mudam no SAB_V2, salvo a evapotranspiração real, cujo quadro atual × '
         'SAB_V2 com o MGB está no T4). Entram no quadro único como evidência; não decidem nada sozinhas.', '']
    analise_celulas(L)
    analise_bacias(L)
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, 'E13.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:80]), flush=True)
    print('✅ E13: análise pronta', flush=True)


def sintetico():
    # regra do mês numa série diária: 3 dias seguidos faltando vale, 4 não; < 90% não
    s = pd.Series(np.ones(30))
    s3 = s.copy(); s3[10:13] = np.nan
    s4 = s.copy(); s4[10:14] = np.nan
    sp_ = s.copy(); sp_[[1, 5, 9, 20]] = np.nan
    assert mes_valido(s3) and not mes_valido(s4) and not mes_valido(sp_), 'regra do mês'
    # mensal de diário: total = média × dias; mês com falha longa sai; dia ausente conta como falta
    d = pd.DataFrame({'year': 2001, 'month': [1] * 31 + [2] * 28, 'day': list(range(1, 32)) + list(range(1, 29)), 'v': 2.0})
    d.loc[[3], 'v'] = np.nan                                  # janeiro: 1 dia faltando → vale, total 62
    d = d.drop(index=range(40, 45))                           # fevereiro: 5 dias ausentes seguidos → sai
    m = mensal_de_diario(d, 'v', True)
    assert list(m.index) == [(2001, 1)] and abs(m.iloc[0] - 62) < 1e-9, m
    # anomalia mensal
    M = np.array([[1.0, 2.0, 3.0, 5.0]])
    am = anomalia_mensal(M, np.array([1, 2, 1, 2]))
    assert np.allclose(am, [[-1, -1.5, 1, 1.5]]), am
    print('D37 E13 sintético: ok (regra do mês na série diária, total do mês, anomalia mensal)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D37E13_SINTETICO') == '1':
        sys.exit(0)
    sys.exit({'mensal': mensal, 'camels': camels, 'analise': analise}[sys.argv[1]]() or 0)
