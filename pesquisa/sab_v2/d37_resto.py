# D37, os testes que faltavam (pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md, emendas 2, 4, 5 e 6). Só leitura. Roda na
# fila do GitHub (pedido do responsável, 06/12: "todos os testes sejam feitos no GitHub").
#   t4:        evapotranspiração real (anual, ano hidrológico) × GLEAM do CAMELS-BR (1981–2018), × MOD16 (2002–2018) e ×
#              MGB do CAMELS-BR (1981–2014; emenda 13 do D37), nos períodos do balanço (emenda 7 do D38),
#              atual × SAB_V2 (T2, previsto fora da amostra, os mesmos cortes do T2/T3) → resultados_d37/T4.md
#   mod16:     MOD16A2GF por bacia e mês (Earth Engine, na grade do SAB), 2001–2025 → grandes/d37_resto/mod16/
#   s_extrair: médias do mês de 2001 a 2026 nas células do U: SAB temperatura do solo e da folha, GLDAS 2.1 (solo 0–10 cm
#              e superfície), MODIS MOD11A2 (dia e noite, 1 km, média da área) → grandes/d37_resto/s/
#   s:         S1 temperatura do solo × GLDAS; S2 temperatura da folha × MODIS e GLDAS (como estão) → resultados_d37/S.md
#   b5:        escoamento de base observado (vazão diária do CAMELS-BR, Zenodo, filtro de Lyne-Hollick α = 0,925 com 3
#              passagens) × escoamento subsuperficial do SAB; escolha da divisão do M2r (emenda 6) → resultados_d37/B5.md
#   d1:        regras físicas em todos os pixels e dias de cada ano de 1961 a 2026 (Earth Engine) e nas fórmulas do
#              SAB_V2 → resultados_d37/D1.md
#     python pesquisa/sab_v2/d37_resto.py <modo>          (D37R_SINTETICO=1: só o teste sintético)
import glob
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

GRANDES = os.path.join(RAIZ, 'grandes', 'd37_resto')
SAIDA = os.path.join(PESQ, 'resultados_d37')
ZENODO_Q = 'https://zenodo.org/records/3964745/files/03_CAMELS_BR_streamflow_mm_selected_catchments.zip?download=1'
ALFA, PASSES = 0.925, 3
D37.QUADRO['r_anom'] = ('r das anomalias', 0.02, False, False)


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


def restaurar():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()


def ee_ini():
    import sab_pedido as sp
    import ee
    ee.Initialize(project=sp.PROJETO)
    return ee, sp


def escrever(nome, L):
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, f'{nome}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:50]), flush=True)


# ================================================================ T4: × GLEAM e × MOD16
def t2_fora_da_amostra():
    """Os mesmos cortes do T2/T3 do D37 (bacias novas por grupo, 1981–2018; 1961–1979 treinado em 1981–2018)."""
    import d12_tabela as T
    import d12_treino as TR
    import d14_d22 as D14
    d = D37.com_estratos(T.montar())
    a, Xa = D14.anual(d)
    a['grupo'] = a.id.map(D37.grupos_d12(d))
    out = []
    for k in range(10):
        tr, tt = a[(a.grupo != k) & a.ano_h.between(1981, 2018)], a[(a.grupo == k) & a.ano_h.between(1981, 2018) & (a.avaliacao == 1)].copy()
        if tt.empty:
            continue
        mt = TR.m2().fit(tr[Xa].to_numpy(float), tr.alvo.to_numpy())
        tt['T2'] = np.minimum(tt.et * np.exp(mt.predict(tt[Xa].to_numpy(float))), tt.eto)
        out.append(tt)
    return pd.concat(out, ignore_index=True)


# [12/12/2026, emenda 7 do D38] Períodos do balanço (T3): cada referência do T4 entra no período que contém os anos dela,
# com o rótulo do balanço e os anos que cobre de fato à vista (coluna anos_cobertos). Antes: rótulos {a0}–2000 e 2001–{a1}.
PERIODOS_BALANCO = (('1981–2000', 1981, 2000), ('2001–2018', 2001, 2018))


def periodos_t4(x):
    """[Emenda 7 do D38] Fatias de x (com a coluna ano_h) pelos períodos do balanço: (rótulo, fatia, anos cobertos)."""
    for per, b0, b1 in PERIODOS_BALANCO:
        xs = x[(x.ano_h >= b0) & (x.ano_h <= b1)]
        cob = f'{int(xs.ano_h.min())}–{int(xs.ano_h.max())}' if len(xs) else ''
        yield per, xs, cob


def ano_hidrologico(df, col):
    df = df.assign(ano_h=np.where(df.mes >= 10, df.ano + 1, df.ano))
    g = df.groupby(['id', 'ano_h'])
    s = g[col].sum().where(g[col].count() == 12)
    return s.dropna().rename(col).reset_index()


def t4():
    restaurar()
    tt = t2_fora_da_amostra()
    gl = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'et_gleam_mensal.csv.gz'))
    gl = ano_hidrologico(gl, 'et_gleam_mm')
    tt['id'] = tt.id.astype(gl.id.dtype)
    L = [f'# D37 T4: evapotranspiração real × GLEAM e × MOD16 ({D37.agora()}, Brasília)', '',
         'Regras: emendas 2, 4 e 6 de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`. Só leitura. Ano hidrológico (out–set), '
         'bacias do CAMELS-BR; SAB_V2 = T2 previsto fora da amostra (bacias de outro grupo). GLEAM e MOD16 são modelos '
         '(referências, não verdade): o quadro mostra se o SAB_V2 se aproxima deles; o balanço das bacias (T1–T3) '
         'continua sendo a verdade principal.', '']
    QQ = []
    refs = [('GLEAM (CAMELS-BR)', gl, 'et_gleam_mm', (1981, 2018))]
    m16 = glob.glob(os.path.join(GRANDES, 'mod16', '*.csv'))
    if m16:
        m = pd.concat([pd.read_csv(f) for f in m16], ignore_index=True)
        m['id'] = m.id.astype(gl.id.dtype)
        refs.append(('MOD16', ano_hidrologico(m, 'et_mod16_mm'), 'et_mod16_mm', (2002, 2018)))
    else:
        L += ['MOD16: extração (`mod16`) ainda não feita.', '']
    mgb = os.path.join(PESQ, 'dados', 'camels_d12', 'e13_mensal.csv.gz')       # emenda 13: MGB do CAMELS-BR
    if os.path.exists(mgb):
        m = pd.read_csv(mgb, usecols=['id', 'ano', 'mes', 'et_mgb']).dropna()
        m['id'] = m.id.astype(gl.id.dtype)
        mh = ano_hidrologico(m, 'et_mgb')
        refs.append(('MGB (CAMELS-BR)', mh, 'et_mgb', (1981, int(mh.ano_h.max()))))
    for nome, ref, col, (a0, a1) in refs:
        x = D37.com_estratos(tt.merge(ref, on=['id', 'ano_h']).query('@a0 <= ano_h <= @a1'))
        for per, xs, cob in periodos_t4(x):                    # [12/12/2026] emenda 7 do D38
            if xs.id.nunique() < 10:
                continue
            C, PU = D37.conjunto_longo(xs, 'id', col, {'atual (SAB_V1)': 'et', 'SAB_V2 (T2)': 'T2'}, 'T4', 'anual', per, minimo=3)
            q = D37.quadro(PU['atual (SAB_V1)'], PU['SAB_V2 (T2)'], ['abs_vies_pct', 'mae', 'r', 'kge'])
            q.insert(0, 'periodo', per)
            q.insert(0, 'teste', f'T4 {nome}')
            q['anos_cobertos'] = cob
            QQ.append(q)
            parcial = f'; a referência cobre só {cob} do período' if cob != per else ''
            L += [f'## × {nome}, {per} ({xs.id.nunique()} bacias; anos cobertos {cob}{parcial})', '',
                  f'**Leitura (regra fixada; principal |viés| %): {D37.recomendar(q, "|viés| %")}.**', ''] + \
                 D37.tabela_conjunto(pd.DataFrame(C), 'mm/ano', 0) + [''] + D37.tabela_quadro(q) + ['']
    pd.concat(QQ, ignore_index=True).to_csv(os.path.join(SAIDA, 'T4_quadro.csv'), index=False) if QQ else None
    escrever('T4', L)


def mod16():
    restaurar()
    ee, sp = ee_ini()
    import json
    gj = json.load(open(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.geojson'), encoding='utf-8'))
    feats = [ee.Feature(ee.Geometry(f['geometry']), {'id': str(f['properties'].get('id'))}) for f in gj['features']]
    os.makedirs(os.path.join(GRANDES, 'mod16'), exist_ok=True)
    fim = limite()
    col = ee.ImageCollection('MODIS/061/MOD16A2GF').select('ET')
    for ano in range(2001, 2026):
        arq = os.path.join(GRANDES, 'mod16', f'{ano}.csv')
        if os.path.exists(arq):
            continue
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            raise SystemExit(3)
        img = ee.Image.cat([col.filterDate(f'{ano}-{m:02d}-01', ee.Date(f'{ano}-{m:02d}-01').advance(1, 'month'))
                            .sum().multiply(0.1).rename(f'm{m:02d}') for m in range(1, 13)])     # composto pelo dia de início
        linhas = []
        for k in range(0, len(feats), 100):                     # um pedido por vez
            fs = img.reduceRegions(collection=ee.FeatureCollection(feats[k:k + 100]), reducer=ee.Reducer.mean(),
                                   crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=8).getInfo()['features']
            for f in fs:
                pr = f['properties']
                linhas += [{'id': pr['id'], 'ano': ano, 'mes': m, 'et_mod16_mm': pr.get(f'm{m:02d}')} for m in range(1, 13)]
        pd.DataFrame(linhas).to_csv(arq, index=False)
        print(f'   MOD16 {ano}: {len(linhas) // 12} bacias', flush=True)
    print('✅ MOD16 por bacia pronto', flush=True)


# ================================================================ S1/S2: temperaturas do solo e da folha
S_VARS = ['tsolo', 'tfolha', 'gsolo', 'gsup', 'lstd', 'lstn']


def s_extrair():
    restaurar()
    ee, sp = ee_ini()
    import d37_u as U
    cel = pd.read_csv(U.CEL)
    G = ee.ImageCollection('NASA/GLDAS/V021/NOAH/G025/T3H')
    MO = ee.ImageCollection('MODIS/061/MOD11A2')
    fim = limite()
    os.makedirs(os.path.join(GRANDES, 's'), exist_ok=True)
    for ano in range(2001, 2027):
        for k in range(0, len(cel), U.LOTE):
            arq = os.path.join(GRANDES, 's', f'{ano}_{k // U.LOTE:02d}.npz')
            if os.path.exists(arq):
                continue
            if time.time() > fim:
                print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
                raise SystemExit(3)
            a, b, nomes_a, nomes_b = [], [], [], []
            for m in range(1, 13):
                d0 = ee.Date(f'{ano}-{m:02d}-01')
                d1 = d0.advance(1, 'month')
                sab = ee.ImageCollection(sp.SAB).filterDate(d0, d1).filter(
                    ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
                sab = sab.map(lambda i: ee.Image(ee.Algorithms.If(i.bandNames().contains('tsolo_C'),
                                                                      i.select(['tsolo_C', 'tfolha_C'], ['tsolo', 'tfolha']),
                                                                      i.select(['soil_temperature_C', 'skin_temperature_C'],
                                                                               ['tsolo', 'tfolha']))))
                sab = U.media(ee, sab, ['tsolo', 'tfolha'])          # mês sem imagem: bandas mascaradas (emenda 12)
                gn = ['SoilTMP0_10cm_inst', 'AvgSurfT_inst']
                g = U.media(ee, G.filterDate(d0, d1).select(gn), gn).subtract(273.15)
                a.append(ee.Image.cat([sab, g.rename(['gsolo', 'gsup'])]).rename([f'{v}__{ano}{m:02d}01' for v in S_VARS[:4]]))
                nomes_a += [f'{v}__{ano}{m:02d}01' for v in S_VARS[:4]]
                ln = ['LST_Day_1km', 'LST_Night_1km']
                lst = U.media(ee, MO.filterDate(d0, d1).select(ln), ln).multiply(0.02).subtract(273.15)
                b.append(lst.rename([f'{v}__{ano}{m:02d}01' for v in S_VARS[4:]]))
                nomes_b += [f'{v}__{ano}{m:02d}01' for v in S_VARS[4:]]
            c = cel.iloc[k:k + U.LOTE]
            fa = ee.Image.cat(a).toFloat().reduceRegions(collection=U.poligonos(ee, sp, c), reducer=ee.Reducer.mean(),
                                                         crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=4).getInfo()['features']
            fb = ee.Image.cat(b).toFloat().reduceRegions(collection=U.poligonos(ee, sp, c), reducer=ee.Reducer.mean(),
                                                         scale=1000, tileScale=8).getInfo()['features']   # média da área (regra 2)
            pb = {f['properties']['id']: f['properties'] for f in fb}
            fs = [{'properties': {**f['properties'], **pb.get(f['properties']['id'], {})}} for f in fa]
            U.guardar(arq, fs, nomes_a + nomes_b)
            print(f'   S: {ano}, lote {k // U.LOTE}', flush=True)
    print('✅ S: extração pronta', flush=True)


def s():
    restaurar()
    import d37_u as U
    U.GRANDES = GRANDES
    H, ids, datas = U.ler('s', S_VARS)
    if not H:
        escrever('S', ['# D37 S1/S2', '', 'Extração ainda não feita.'])
        return
    cel = pd.read_csv(U.CEL).set_index('id').reindex(ids).reset_index()
    info = cel[['regiao', 'clima', 'lat', 'lon']]
    mes, ano = datas.month.to_numpy(), datas.year.to_numpy()
    H['lstm'] = np.nanmean(np.stack([H['lstd'], H['lstn']]), 0) if 'lstd' in H and 'lstn' in H else None
    L = [f'# D37 S1/S2: temperatura do solo e da folha, médias do mês 2001–2026 ({D37.agora()}, Brasília)', '',
         f'Regras: emendas 2, 4 e 5. Só leitura. {len(cel)} células de ~33 km. As duas variáveis não mudam no SAB_V2 '
         '(como estão). MODIS: média da área a 1 km (dia, noite e a média dos dois); GLDAS 2.1: modelo.', '',
         '| Variável | Referência | Período | Estrato | Células | Viés (°C) | MAE | r | r das anomalias |', '|---|---|---|---|---|---|---|---|---|']
    for var, ref, kv, kr in (('temperatura do solo', 'GLDAS 2.1 (0–10 cm)', 'tsolo', 'gsolo'),
                             ('temperatura da folha', 'MODIS (média dia e noite)', 'tfolha', 'lstm'),
                             ('temperatura da folha', 'MODIS (dia)', 'tfolha', 'lstd'),
                             ('temperatura da folha', 'GLDAS 2.1 (superfície)', 'tfolha', 'gsup')):
        if H.get(kr) is None or kv not in H:
            continue
        for per, sel in (('2001–2025', ano <= 2025), ('2026', ano == 2026)):
            O, S = H[kr][:, sel], H[kv][:, sel]
            P = D37.metricas_de_somas(D37.somas(O, S), 6 if per == '2026' else 60)
            Pa = D37.metricas_de_somas(D37.somas(U.anomalias_mensais(O, mes[sel]), U.anomalias_mensais(S, mes[sel])),
                                       6 if per == '2026' else 60)
            for tipo, valor, s_ in D37.estratos_de(info):
                x = P[s_]
                if x.r.notna().sum() < 10:
                    continue
                L.append(f'| {var} | {ref} | {per} | {valor} | {int(x.r.notna().sum())} | {x.vies.median():+.2f} | '
                         f'{x.mae.median():.2f} | {x.r.median():.3f} | {Pa[s_].r.median():.3f} |')
    escrever('S', L)


# ================================================================ B5: escoamento de base
def lyne_hollick(q, alfa=ALFA, passes=PASSES):
    """Escoamento de base diário (Lyne e Hollick 1979; Nathan e McMahon 1990): 3 passagens (ida, volta, ida)."""
    q = np.asarray(q, float)
    b = q.copy()
    for k in range(passes):
        x = b if k == 0 else b
        y = x[::-1] if k % 2 else x
        f = np.zeros_like(y)
        for t in range(1, len(y)):
            f[t] = alfa * f[t - 1] + (1 + alfa) / 2 * (y[t] - y[t - 1])
        f = np.clip(f, 0, None)
        base = np.clip(y - f, 0, y)
        b = base[::-1] if k % 2 else base
    return b


def base_mensal(arq):
    q = pd.read_csv(arq, sep=r'\s+')
    q['data'] = pd.to_datetime(dict(year=q.year, month=q.month, day=q.day))
    q = q.set_index('data').streamflow_mm.astype(float)
    ok = q.notna()
    seg = (ok != ok.shift()).cumsum()
    base = pd.Series(np.nan, index=q.index)
    for _, g in q[ok].groupby(seg[ok]):
        if len(g) >= 30:
            base.loc[g.index] = lyne_hollick(g.to_numpy())
    d = pd.DataFrame({'q': q, 'b': base})
    # [07/12, "Pode B5"] ano e mês com nomes próprios: os dois vinham do índice 'data' e o reset_index recusava
    g = d.groupby([d.index.year.rename('ano'), d.index.month.rename('mes')])
    n = g.b.count()
    dias = pd.to_datetime(dict(year=n.index.get_level_values(0), month=n.index.get_level_values(1), day=1)).dt.days_in_month.to_numpy()
    out = pd.DataFrame({'base_obs_mm': g.b.mean() * dias, 'q_dia_mm': g.q.mean() * dias, 'dias': n}).reset_index()
    out.columns = ['ano', 'mes', 'base_obs_mm', 'q_dia_mm', 'dias']
    return out[out.dias >= 25]


def b5():
    restaurar()
    arq_b = os.path.join(GRANDES, 'base_mensal.csv.gz')
    if not os.path.exists(arq_b):
        tmp = os.path.join(RAIZ, 'grandes', 'tmp_b5')
        os.makedirs(tmp, exist_ok=True)
        z = os.path.join(tmp, 'q.zip')
        subprocess.run(['curl', '-sL', '--retry', '4', '--max-time', '1200', '-o', z, ZENODO_Q], check=True)
        with zipfile.ZipFile(z) as f:
            f.extractall(tmp)
        partes = []
        for a in glob.glob(os.path.join(tmp, '**', '*_streamflow_mm.txt'), recursive=True):
            x = base_mensal(a)
            x.insert(0, 'id', os.path.basename(a).split('_')[0])
            partes.append(x)
        os.makedirs(GRANDES, exist_ok=True)
        pd.concat(partes).to_csv(arq_b, index=False)
        print(f'   escoamento de base: {len(partes)} bacias', flush=True)
    bo = pd.read_csv(arq_b, dtype={'id': str})
    import d12_tabela as T
    import d12_treino as TR
    d = D37.com_estratos(T.montar())
    d['id'] = d.id.astype(str)
    Xc = T.entradas(d, 'nucleo')
    d['grupo'] = d.id.map(D37.grupos_d12(d))
    partes = []
    for k in range(10):                                         # M2r fora da amostra, como no B3
        tr = d[(d.grupo != k) & d.ano.between(1981, 2018) & d.alvo.notna()]
        te = d[(d.grupo == k) & d.ano.between(1981, 2018) & (d.m0_total > 0)].copy()
        if te.empty:
            continue
        m = TR.m2().fit(tr[Xc].to_numpy(float), tr.alvo.to_numpy())
        m2 = np.minimum(te.m0_total * np.exp(np.clip(m.predict(te[Xc].to_numpy(float)), -T.LIM, T.LIM)), te.chuva.clip(lower=0))
        te['v2'] = np.where(te.gauge_region == 'parnaiba', te.m0_total, m2)
        partes.append(te)
    x = pd.concat(partes).merge(bo, on=['id', 'ano', 'mes'], how='inner')
    x = x[x.base_obs_mm.notna() & (x.esc_sup + x.esc_sub > 0)]
    x['frac_sub'] = x.esc_sub / (x.esc_sup + x.esc_sub)
    x['S0'] = x.v2 * x.frac_sub                                     # mantém a proporção do M0 (E3 + R2)
    # S1: fração de base observada mediana por região e mês, das bacias dos grupos 0–4 em 1981–2000 (ajuste)
    aj = x[(x.grupo <= 4) & (x.ano <= 2000) & (x.q_dia_mm > 0)]
    bfi = (aj.base_obs_mm / aj.q_dia_mm).clip(0, 1).groupby([aj.regiao, aj.mes]).median()
    x['S1'] = x.v2 * bfi.reindex(pd.MultiIndex.from_arrays([x.regiao, x.mes])).fillna(x.frac_sub).to_numpy()
    te = x[(x.grupo >= 5) & (x.ano >= 2001)]                        # bacias e anos nunca vistos no ajuste
    n = te.groupby('id').size()
    te = te[te.id.isin(n[n >= 36].index)]
    C, PU = D37.conjunto_longo(te, 'id', 'base_obs_mm', {'atual (subsuperficial do SAB_V1)': 'esc_sub', 'S0 (proporção do M0)': 'S0',
                                                         'S1 (fração de base por região e mês)': 'S1'}, 'B5', 'mensal', '2001–2018', minimo=36)
    q0 = D37.quadro(PU['atual (subsuperficial do SAB_V1)'], PU['S0 (proporção do M0)'], ['kge', 'abs_vies_pct', 'r', 'rmse'])
    q1 = D37.quadro(PU['S0 (proporção do M0)'], PU['S1 (fração de base por região e mês)'], ['kge', 'abs_vies_pct', 'r', 'rmse'])
    r1 = D37.recomendar(q1, 'KGE')
    escolha = 'S1' if r1.startswith('pronta') else 'S0'
    L = [f'# D37 B5: escoamento de base observado × escoamento subsuperficial ({D37.agora()}, Brasília)', '',
         f'Regras: emenda 6 de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (fixada antes). Só leitura. Vazão diária do '
         f'CAMELS-BR v1.1 (Zenodo 3964745, CC-BY-4.0), filtro de Lyne-Hollick (α = {ALFA}, {PASSES} passagens). M2r previsto '
         f'fora da amostra (grupos de bacias, como o B3). Teste: grupos 5–9 em 2001–2018 ({te.id.nunique()} bacias); a S1 '
         'foi ajustada nos grupos 0–4 em 1981–2000.', '',
         f'**Divisão escolhida para o SAB_V2 (regra fixada): {escolha}** ({"S1 passa sobre a S0" if escolha == "S1" else "S1 não passa: fica a proporção do M0"}; leitura S1 × S0: {r1}).', '',
         '## Conjunto (mm/mês)', ''] + D37.tabela_conjunto(pd.DataFrame(C), 'mm/mês', 1) + \
        ['', '## Atual → S0 (o que o SAB_V2 entregaria mantendo a proporção)', ''] + D37.tabela_quadro(q0) + \
        ['', '## S0 → S1', ''] + D37.tabela_quadro(q1) + ['']
    pd.concat([q0.assign(teste='B5 atual→S0'), q1.assign(teste='B5 S0→S1')]).to_csv(os.path.join(SAIDA, 'B5_quadro.csv'), index=False)
    escrever('B5', L)


# ================================================================ D1: regras físicas
REGRAS = {
    'evapotranspiração real > de referência': lambda b: b('et_real').gt(b('et_potencial').add(0.01)),
    'temperatura máxima < mínima do ar': lambda b: b('tmax_C').lt(b('tmin_C')),
    'escoamento superficial > precipitação': lambda b: b('runoff_sup_mm').gt(b('pr_mm').add(0.01)),
    'umidade relativa do ar fora de 0–100%': lambda b: b('RH').lt(0).Or(b('RH').gt(100)),
    'umidade do solo fora de 0–0,6 m³/m³': lambda b: b('soil_moisture_0_5cm_m3_m3').lt(0).Or(b('soil_moisture_0_5cm_m3_m3').gt(0.6))
    .Or(b('soil_moisture_0_100cm_m3_m3').lt(0)).Or(b('soil_moisture_0_100cm_m3_m3').gt(0.6)),
    'valor negativo (precipitação, ET, radiação, vento, DPV, transpiração, escoamentos)': lambda b: b('pr_mm').lt(0)
    .Or(b('et_real').lt(0)).Or(b('et_potencial').lt(0)).Or(b('rs').lt(0)).Or(b('u2').lt(0)).Or(b('vpd').lt(0))
    .Or(b('transpiracao_mm').lt(0)).Or(b('runoff_sup_mm').lt(0)).Or(b('runoff_sub_mm').lt(0)),
    'transpiração > evapotranspiração real': lambda b: b('transpiracao_mm').gt(b('et_real').add(0.01)),
}


def d1():
    restaurar()
    ee, sp = ee_ini()
    arq = os.path.join(GRANDES, 'd1.csv')
    feitos = pd.read_csv(arq) if os.path.exists(arq) else pd.DataFrame(columns=['ano'])
    fim = limite()
    nomes = list(REGRAS)
    geo = ee.Geometry.Rectangle([sp.TRANSFORM[2], -34.0, -28.5, sp.TRANSFORM[5]], None, False)
    for ano in range(1961, 2027):
        if ano in set(feitos.ano):
            continue
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            raise SystemExit(3)

        def viol(i):
            i = ee.Image(ee.Algorithms.If(i.bandNames().contains('pr_mm'), i.select(sp.BANDAS_SAB),
                                          i.select(sp.BANDAS_ANTIGAS, sp.BANDAS_SAB)))
            b = i.select
            v = ee.Image.cat([REGRAS[n](b).rename(f'r{k}') for k, n in enumerate(nomes)])
            return v.unmask(0).updateMask(i.select('pr_mm').mask()).addBands(i.select('pr_mm').mask().rename('n'))
        col = ee.ImageCollection(sp.SAB).filterDate(f'{ano}-01-01', f'{ano + 1}-01-01') \
            .filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not()).map(viol).sum()
        r = col.reduceRegion(reducer=ee.Reducer.sum(), geometry=geo, crs=sp.CRS, crsTransform=sp.TRANSFORM,
                             maxPixels=1e11, tileScale=8).getInfo()
        linha = {'ano': ano, 'pixel_dias': r.get('n')} | {nomes[k]: r.get(f'r{k}') for k in range(len(nomes))}
        feitos = pd.concat([feitos, pd.DataFrame([linha])], ignore_index=True)
        os.makedirs(GRANDES, exist_ok=True)
        feitos.to_csv(arq, index=False)
        print(f'   D1 {ano}: {linha}', flush=True)
    f = feitos.sort_values('ano')
    L = [f'# D37 D1: regras físicas em todos os pixels e dias, 1961–2026 ({D37.agora()}, Brasília)', '',
         'Regras: emenda 2 (D1) e 4. Só leitura. SAB_V1 como gravado (dias de previsão fora). Contagem de pixel-dias que '
         'quebram cada regra e a fração do total.', '',
         '| Regra | 1961–1980 | 1981–2000 | 2001–2025 | 2026 | Total |', '|---|---|---|---|---|---|']
    for n in nomes:
        cel = []
        for a0, a1 in ((1961, 1980), (1981, 2000), (2001, 2025), (2026, 2026), (1961, 2026)):
            x = f[f.ano.between(a0, a1)]
            v, t = x[n].sum(), x.pixel_dias.sum()
            cel.append(f'{int(v):,} ({100 * v / t:.4f}%)' if t else '—')
        L.append(f'| {n} | ' + ' | '.join(cel) + ' |')
    L += ['', '## Fórmulas do SAB_V2 (conferidas no teste sintético de `d37_aprovacao.py` e deste arquivo)', '',
          '- escoamento M2r ≤ precipitação do mês (mínimo no código); T2 ≤ evapotranspiração de referência (mínimo no código);',
          '- U0b entre 0,02 m³/m³ e a porosidade (corte no código); X7reg conserva o total do mês (teste sintético);',
          '- precipitação efetiva, déficit hídrico e amplitude térmica saem das variáveis corrigidas pelas mesmas fórmulas '
          'da rotina de pedidos, então herdam estas regras.']
    escrever('D1', L)


# ================================================================ teste sintético
def sintetico():
    q = np.r_[np.full(30, 1.0), np.full(5, 10.0), np.linspace(10, 1, 30)]
    b = lyne_hollick(q)
    assert (b <= q + 1e-9).all() and (b >= 0).all() and b[:30].mean() > 0.6 and b[30:35].mean() < 6, (b[:5], b[30:35])
    df = pd.DataFrame({'id': 1, 'ano': [2000] * 3 + [2001] * 9 + [2001] * 2, 'mes': [10, 11, 12] + list(range(1, 10)) + [10, 11],
                       'v': 1.0})
    a = ano_hidrologico(df, 'v')
    assert len(a) == 1 and a.ano_h.iloc[0] == 2001 and a.v.iloc[0] == 12, a
    # [12/12/2026, emenda 7 do D38] MGB até 2014 entra em 2001–2018 com os anos cobertos à vista; GLEAM inteiro; MOD16 sem 1981–2000
    def fatias(a0, a1):
        return [(p, len(xs), c) for p, xs, c in periodos_t4(pd.DataFrame({'ano_h': range(a0, a1 + 1)}))]
    assert fatias(1981, 2014) == [('1981–2000', 20, '1981–2000'), ('2001–2018', 14, '2001–2014')], fatias(1981, 2014)
    assert fatias(1981, 2018) == [('1981–2000', 20, '1981–2000'), ('2001–2018', 18, '2001–2018')]
    assert fatias(2002, 2018) == [('1981–2000', 0, ''), ('2001–2018', 17, '2002–2018')]
    print('D37 resto sintético: ok (Lyne-Hollick: base ≤ vazão e cai nos picos; ano hidrológico out–set; '
          'períodos do T4 pela emenda 7 do D38)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D37R_SINTETICO') == '1':
        sys.exit(0)
    sys.exit({'t4': t4, 'mod16': mod16, 's_extrair': s_extrair, 's': s, 'b5': b5, 'd1': d1}[sys.argv[1]]() or 0)
