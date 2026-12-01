# D34 (pesquisa/PROTOCOLO_D34_CASCATA.md): testes de cada etapa da cascata. Lê o asset de simulação
# (SAB_SIM/E<k>, só leitura) nos pontos e nas bacias de 2026, mede contra as verdades de chão (INMET convencionais e
# automáticas, telemétricas da ANA no Sul, vazão da ANA de 2026, SMAP L3) e escreve o veredito (regras fixadas antes).
#     python pesquisa/cascata/testes.py E1        (CASCATA_SINTETICO=1: só o teste sintético)
import glob
import json
import os
import subprocess
import sys
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import sim as S  # noqa: E402

CACHE = os.path.join(RAIZ, 'grandes', 'cascata')
SAIDA = S.SAIDA
REGS = ['Brasil'] + S.REG
ALVO = {'E1': ['pr'], 'E2': ['rs', 'eto'], 'E3': ['u2', 'eto'], 'E4': ['esc'], 'E5': ['solo']}
NOME_VAR = {'pr': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
            'eto': 'evapotranspiração de referência', 'esc': 'escoamento (superficial + subsuperficial)',
            'solo': 'umidade volumétrica do solo (0–5 cm)'}
UNID = {'pr': 'mm/mês', 'rs': 'MJ/m²/dia', 'u2': 'm/s', 'eto': 'mm/dia', 'esc': 'mm/mês', 'solo': 'm³/m³'}


# ---------------------------------------------------------------- medidas (puras, testadas no sintético)
def mensal(x, soma, minimo):
    """x: codigo, data, regiao, e, s (pareados). Meses com ≥ 'minimo' dias; soma (precipitação) ou média."""
    x = x.dropna(subset=['e', 's'])
    g = x.groupby(['codigo', 'regiao', x.data.dt.month.rename('mes')])
    m = (g[['e', 's']].sum() if soma else g[['e', 's']].mean())[(g.size() >= minimo).to_numpy()]
    return m.reset_index()


def medir_estacoes(x, soma):
    """Por lugar: média da estação e do SAB (por mês), |viés| da soma (%) e correlação diária mediana por estação."""
    m = mensal(x, soma, 28 if soma else 25)
    r = x.dropna(subset=['e', 's']).groupby('codigo').apply(
        lambda g: g.e.corr(g.s) if len(g) >= 200 and g.e.std() > 0 and g.s.std() > 0 else np.nan)
    reg_de = x.drop_duplicates('codigo').set_index('codigo').regiao
    out = {}
    for lugar in REGS:
        h = m if lugar == 'Brasil' else m[m.regiao == lugar]
        rr = r if lugar == 'Brasil' else r[reg_de.reindex(r.index).to_numpy() == lugar]
        if len(h) == 0:
            continue
        out[lugar] = {'n': int(h.codigo.nunique()), 'estacao': float(h.e.mean()), 'sab': float(h.s.mean()),
                      'vies': float(100 * (h.s.sum() / h.e.sum() - 1)) if h.e.sum() else np.nan,
                      'r': float(rr.median()) if rr.notna().any() else np.nan}
    return out


def veredito_alvo(antes, depois):
    """Regra do protocolo para a variável corrigida na etapa (antes/depois: saída de medir_*)."""
    b0, b1 = antes.get('Brasil'), depois.get('Brasil')
    if not b0 or not b1:
        return 'sem dados', []
    mot = []
    piora = abs(b1['vies']) > abs(b0['vies']) + 1
    for lugar in S.REG:
        if lugar in antes and lugar in depois and abs(depois[lugar]['vies']) > abs(antes[lugar]['vies']) + 3:
            piora = True
            mot.append(f"{lugar}: {abs(antes[lugar]['vies']):.1f}% → {abs(depois[lugar]['vies']):.1f}%")
    if piora:
        return 'piora', [f"Brasil: {abs(b0['vies']):.1f}% → {abs(b1['vies']):.1f}%"] + mot
    if abs(b1['vies']) <= abs(b0['vies']) - 1 and not (b1['r'] < b0['r'] - 0.01):
        return 'melhora', [f"Brasil: {abs(b0['vies']):.1f}% → {abs(b1['vies']):.1f}%"]
    return 'neutra', [f"Brasil: {abs(b0['vies']):.1f}% → {abs(b1['vies']):.1f}%"]


def efeito(antes, depois):
    """Efeito colateral: 'sem efeito' se nada mudar mais de 0,5 ponto (|viés|) ou 0,005 (correlação)."""
    ds = []
    for lugar in REGS:
        if lugar in antes and lugar in depois:
            dv = abs(depois[lugar]['vies']) - abs(antes[lugar]['vies'])
            dr = (depois[lugar]['r'] - antes[lugar]['r']) if np.isfinite(antes[lugar]['r']) and np.isfinite(depois[lugar]['r']) else 0
            if abs(dv) > 0.5 or abs(dr) > 0.005:
                ds.append(f"{lugar}: |viés| {dv:+.1f} ponto(s), r {dr:+.3f}")
    return ('sem efeito', []) if not ds else ('efeito', ds)


def maior_salto(serie):
    """Maior salto (%) de um dia para o outro numa série diária de razões (etapa ÷ anterior)."""
    s = serie.dropna()
    s = s[s > 0]
    return float(100 * np.abs(np.diff(np.log(s.to_numpy()))).max()) if len(s) > 1 else 0.0


# ---------------------------------------------------------------- dados
def restaurar(pastas):
    """Baixa os artefatos 'grandes-*' uma vez e extrai só as pastas pedidas (as que ainda não existem)."""
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        return
    repo = os.environ['GITHUB_REPOSITORY']
    r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts?per_page=100'], capture_output=True, text=True)
    arts = [a for a in json.loads(r.stdout or '{}').get('artifacts', []) if a['name'].startswith('grandes-') and not a['expired']]
    for a in sorted(arts, key=lambda a: a['created_at'], reverse=True):
        z = os.path.join(RAIZ, 'grandes', 'art.zip')
        os.makedirs(os.path.dirname(z), exist_ok=True)
        with open(z, 'wb') as f:
            subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts/{a["id"]}/zip'], stdout=f, check=True)
        with zipfile.ZipFile(z) as zz:
            for nome in zz.namelist():
                if nome.split('/')[0] in pastas and not os.path.exists(os.path.join(RAIZ, 'grandes', nome)):
                    zz.extract(nome, os.path.join(RAIZ, 'grandes'))
        os.remove(z)


def pontos():
    import d23_validacao_diaria as D
    meta, _ = D.estacoes_diario()
    c = meta.assign(codigo='c:' + meta.codigo.astype(str))[['codigo', 'lat', 'lon', 'regiao']]
    a = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    a = a.assign(codigo='a:' + a.codigo)[['codigo', 'lat', 'lon', 'regiao']]
    n = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd32', 'estacoes.csv'), dtype={'codigo': str})
    usadas = set(pd.read_csv(os.path.join(PESQ, 'resultados_d32', 'estacao_mes.csv'), dtype={'codigo': str}).codigo)
    n = n[n.codigo.isin(usadas)].assign(codigo=lambda d: 'n:' + d.codigo, regiao='Sul')[['codigo', 'lat', 'lon', 'regiao']]
    sm = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    import d13_analise as A13
    sm = sm.assign(codigo='s:' + sm.ponto.astype(str), regiao=sm.uf.str.upper().map(A13.D.REGIAO_UF)
                   if hasattr(A13, 'D') else 'Brasil')[['codigo', 'lat', 'lon', 'regiao']]
    return pd.concat([c, a, n, sm], ignore_index=True)


def extrair(ee, etapa, pts):
    """Valores diários do asset da etapa nos pontos (cache em grandes/cascata/<etapa>/)."""
    pasta = os.path.join(CACHE, etapa)
    os.makedirs(pasta, exist_ok=True)
    grupos = {'c': ['pr_mm', 'rs', 'u2', 'et_potencial', 'runoff_sup_mm'], 'a': ['pr_mm'], 'n': ['pr_mm'],
              's': ['soil_moisture_0_5cm_m3_m3']}
    col = ee.ImageCollection(f'{S.SIM}/{etapa}')
    partes = []
    for g, bandas in grupos.items():
        p = pts[pts.codigo.str.startswith(g + ':')].reset_index(drop=True)
        for mes in range(1, 13):
            for k in range(0, len(p), 400):
                arq = os.path.join(pasta, f'{g}_{mes:02d}_{k // 400:02d}.csv.gz')
                if not os.path.exists(arq):
                    ini = ee.Date.fromYMD(2026, mes, 1)
                    c = col.filterDate(ini, ini.advance(1, 'month')).select(bandas)
                    if c.size().getInfo() == 0:
                        pd.DataFrame(columns=['codigo', 'data', 'banda', 'v']).to_csv(arq, index=False)
                        continue
                    fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon, r.lat]), {'codigo': r.codigo})
                                               for r in p.iloc[k:k + 400].itertuples()])
                    res = c.toBands().reduceRegions(collection=fc, reducer=ee.Reducer.first(), crs='EPSG:4326',
                                                    crsTransform=S.TRANSFORM, tileScale=4).getInfo()['features']
                    L = []
                    for f in res:
                        pr = f['properties']
                        for nome, v in pr.items():
                            if nome == 'codigo' or v is None:
                                continue
                            dia, banda = nome[:8], nome[9:]
                            L.append((pr['codigo'], dia, banda, float(v)))
                    pd.DataFrame(L, columns=['codigo', 'data', 'banda', 'v']).to_csv(arq, index=False)
                partes.append(pd.read_csv(arq, dtype={'data': str}))
        print(f'   {etapa} {g}: pronto', flush=True)
    x = pd.concat(partes, ignore_index=True)
    x['data'] = pd.to_datetime(x.data, format='%Y%m%d', errors='coerce')
    return x.dropna(subset=['data']).pivot_table(index=['codigo', 'data'], columns='banda', values='v').reset_index()


def bacias_mensal(ee, etapa, ids):
    arq = os.path.join(CACHE, etapa, 'bacias.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq)
    g = json.load(open(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.geojson')))['features']
    feats = [ee.Feature(ee.Geometry(f['geometry']), {'id': f['properties']['id']}) for f in g if f['properties']['id'] in ids]
    col = ee.ImageCollection(f'{S.SIM}/{etapa}')
    L = []
    for mes in range(1, 13):
        ini = ee.Date.fromYMD(2026, mes, 1)
        c = col.filterDate(ini, ini.advance(1, 'month'))
        if c.size().getInfo() == 0:
            continue
        img = c.select(['pr_mm', 'runoff_sup_mm', 'runoff_sub_mm']).sum()
        for i in range(0, len(feats), 50):
            res = img.reduceRegions(collection=ee.FeatureCollection(feats[i:i + 50]), reducer=ee.Reducer.mean(),
                                    crs='EPSG:4326', crsTransform=S.TRANSFORM, tileScale=8).getInfo()['features']
            L += [{'id': f['properties']['id'], 'mes': mes, **{k: f['properties'].get(k) for k in
                                                                ('pr_mm', 'runoff_sup_mm', 'runoff_sub_mm')}} for f in res]
    b = pd.DataFrame(L)
    b.to_csv(arq, index=False)
    return b


# ---------------------------------------------------------------- etapa
def medir_etapa(etapa):
    ee = S._ee()
    restaurar({'d23', 'd24', 'd32', 'd33', 'cascata'})
    import d23_validacao_diaria as D
    pts = pontos()
    reg = pts.set_index('codigo').regiao
    v = extrair(ee, etapa, pts)
    v['regiao'] = v.codigo.map(reg)
    M = {}
    # INMET convencionais
    meta, est = D.estacoes_diario()
    est = est[est.data.dt.year == 2026].assign(codigo='c:' + est.codigo.astype(str))
    c = v[v.codigo.str.startswith('c:')].merge(est, on=['codigo', 'data'], how='inner')
    for var, col_s, col_e, soma in (('pr', 'pr_mm', 'chuva', True), ('rs', 'rs', 'rs', False), ('u2', 'u2', 'u2', False),
                                    ('eto', 'et_potencial', 'eto', False)):
        if col_s in c and col_e in c:
            M[f'conv:{var}'] = medir_estacoes(c.rename(columns={col_e: 'e', col_s: 's'})[['codigo', 'data', 'regiao', 'e', 's']], soma)
    # INMET automáticas (estação D ↔ grade D+1, D24)
    au = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd24', 'estacoes', '2026.csv.gz'), dtype={'codigo': str}, parse_dates=['data'])
    au = au.assign(codigo='a:' + au.codigo, data=au.data + pd.Timedelta(days=1)).rename(columns={'chuva': 'e'})
    a = v[v.codigo.str.startswith('a:')].merge(au, on=['codigo', 'data']).rename(columns={'pr_mm': 's'})
    M['auto:pr'] = medir_estacoes(a[['codigo', 'data', 'regiao', 'e', 's']], True)
    # telemétricas da ANA no Sul (D32; sai o mês de estação parada)
    L = []
    for arq in glob.glob(os.path.join(RAIZ, 'grandes', 'd32', 'ana', '*.json')):
        cod = os.path.basename(arq).split('_')[0]
        L += [('n:' + cod, d, x) for d, x in json.load(open(arq)).items()]
    an = pd.DataFrame(L, columns=['codigo', 'data', 'e'])
    an['data'] = pd.to_datetime(an.data)
    n = v[v.codigo.str.startswith('n:')].merge(an, on=['codigo', 'data']).rename(columns={'pr_mm': 's'})
    mm = n.groupby(['codigo', n.data.dt.month])[['e', 's']].sum()
    parada = {k for k, r in mm.iterrows() if r.e < 1 and r.s >= 50}
    n = n[[(cc, d.month) not in parada for cc, d in zip(n.codigo, n.data)]]
    M['ana:pr'] = medir_estacoes(n[['codigo', 'data', 'regiao', 'e', 's']], True)
    # bacias × vazão de 2026 (D33)
    q = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd33', 'vazao_2026.csv'))
    bac = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv'))
    import d12_tabela as T
    bac['regiao'] = T.regiao_ibge(bac)
    b = bacias_mensal(ee, etapa, set(q.id.astype(int))).merge(q, on=['id', 'mes']) \
        .merge(bac[['gauge_id', 'regiao']].rename(columns={'gauge_id': 'id'}), on='id')
    b['esc'] = b.runoff_sup_mm + b.runoff_sub_mm
    por = b.groupby('id').filter(lambda g: len(g) >= 6).groupby('id').agg(
        e=('q26_mm', 'sum'), s=('esc', 'sum'), regiao=('regiao', 'first'))
    M['bacias:esc'] = {}
    for lugar in REGS:
        h = por if lugar == 'Brasil' else por[por.regiao == lugar]
        if len(h):
            vb = 100 * (h.s / h.e.replace(0, np.nan) - 1)
            M['bacias:esc'][lugar] = {'n': int(len(h)), 'estacao': float(h.e.mean()), 'sab': float(h.s.mean()),
                                      'vies': float(vb.abs().median()), 'r': np.nan}
    M['bacias:esc_acima_pr_%'] = float(100 * (b.esc > b.pr_mm + 0.01).mean())
    # SMAP L3 de 2026 (D13) e porosidade
    try:
        import d13_etapaB as B13
        d, _ = B13.carregar()
        d = d[d.data.dt.year == 2026].assign(codigo='s:' + d.ponto.astype(str))
        s = v[v.codigo.str.startswith('s:')].merge(d[['codigo', 'data', 'smap3', 'porosidade']], on=['codigo', 'data'])
        s = s.dropna(subset=['smap3', 'soil_moisture_0_5cm_m3_m3'])
        ub = s.groupby('codigo').apply(lambda g: (g.soil_moisture_0_5cm_m3_m3 - g.soil_moisture_0_5cm_m3_m3.mean()
                                                  - (g.smap3 - g.smap3.mean())).std() if len(g) >= 20 else np.nan)
        M['smap:solo'] = {'Brasil': {'n': int(ub.notna().sum()), 'estacao': float(s.smap3.mean()),
                                     'sab': float(s.soil_moisture_0_5cm_m3_m3.mean()),
                                     'vies': float(100 * (s.soil_moisture_0_5cm_m3_m3.mean() / s.smap3.mean() - 1)),
                                     'r': float('nan')}}
        M['smap:ubrmse_m3m3'] = float(ub.median())
        M['smap:acima_porosidade_%'] = float(100 * (s.soil_moisture_0_5cm_m3_m3 > s.porosidade + 1e-6).mean())
    except Exception as e:  # noqa: BLE001
        M['smap:erro'] = str(e)[:200]
    # degraus no tempo (razão etapa ÷ anterior, média diária por região, nos pontos das convencionais)
    k = S.ETAPAS.index(etapa)
    if k >= 1:
        ant = pd.concat([pd.read_csv(a_, dtype={'data': str}) for a_ in glob.glob(os.path.join(CACHE, S.ETAPAS[k - 1], 'c_*.csv.gz'))])
        ant['data'] = pd.to_datetime(ant.data, format='%Y%m%d', errors='coerce')
        ant = ant.pivot_table(index=['codigo', 'data'], columns='banda', values='v').reset_index()
        j = v[v.codigo.str.startswith('c:')].merge(ant, on=['codigo', 'data'], suffixes=('', '_ant'))
        M['degraus'] = {}
        for banda in ('pr_mm', 'rs', 'u2', 'et_potencial'):
            if banda in j and banda + '_ant' in j:
                for lugar, h in j.groupby('regiao'):
                    serie = h.groupby('data')[banda].mean() / h.groupby('data')[banda + '_ant'].mean()
                    M['degraus'][f'{banda}|{lugar}'] = maior_salto(serie)
    return M


def relatar(etapa, M):
    os.makedirs(SAIDA, exist_ok=True)
    json.dump(M, open(os.path.join(SAIDA, f'metricas_{etapa}.json'), 'w'), indent=1, default=float)
    k = S.ETAPAS.index(etapa)
    ant = json.load(open(os.path.join(SAIDA, f'metricas_{S.ETAPAS[k - 1]}.json'))) if k >= 1 else None
    L = [f'# D34, etapa {etapa}: {S.NOMES[etapa]} (asset `{S.SIM}/{etapa}`, 2026)', '']
    for chave, x in M.items():
        if not isinstance(x, dict) or chave == 'degraus' or not x:
            continue
        fonte, var = chave.split(':')
        L += [f'## {NOME_VAR.get(var, var).capitalize()} × {fonte}', '',
              f'| Lugar | Pontos | Verdade | SAB nesta etapa | |viés| antes → agora | Correlação antes → agora |',
              '|---|---|---|---|---|---|']
        for lugar, z in x.items():
            a0 = ant.get(chave, {}).get(lugar) if ant else None
            u = UNID.get(var, '')
            L.append(f"| {lugar} | {z['n']} | {z['estacao']:.2f} {u} | {z['sab']:.2f} {u} ({z['vies']:+.1f}%) | "
                     + (f"{abs(a0['vies']):.1f}% → {abs(z['vies']):.1f}%" if a0 else '—') + ' | '
                     + (f"{a0['r']:.3f} → {z['r']:.3f}" if a0 and np.isfinite(a0['r']) and np.isfinite(z['r']) else '—') + ' |')
        L.append('')
    nomes = {'bacias:esc_acima_pr_%': 'bacia-meses com escoamento acima da precipitação (%)',
             'smap:acima_porosidade_%': 'dias-ponto com umidade do solo acima da porosidade (%)',
             'smap:ubrmse_m3m3': 'ubRMSE mediano da umidade do solo contra o SMAP L3 (m³/m³)'}
    for chave, nome in nomes.items():
        if chave in M:
            L.append(f"- {nome}: {M[chave]:.3f}" + (f" (antes {ant[chave]:.3f})" if ant and chave in ant else ''))
    if M.get('degraus'):
        alertas = {k_: v_ for k_, v_ in M['degraus'].items() if v_ > 5}
        L += ['', '## Degraus no tempo (razão etapa ÷ anterior, maior salto de um dia para o outro)', '',
              (f'⚠️ {len(alertas)} alerta(s) acima de 5%: ' + '; '.join(f'{k_} {v_:.1f}%' for k_, v_ in alertas.items())
               if alertas else f"Sem salto acima de 5% (maior: {max(M['degraus'].values()):.2f}%).")]
    ver = []
    if ant:
        for chave, x in M.items():
            if not isinstance(x, dict) or chave == 'degraus' or chave not in ant:
                continue
            var = chave.split(':')[1]
            if var in ALVO.get(etapa, []):
                v_, mot = veredito_alvo(ant[chave], x)
                ver.append(f"- **{NOME_VAR[var]} × {chave.split(':')[0]} (corrigida): {v_}** — " + '; '.join(mot))
            else:
                v_, mot = efeito(ant[chave], x)
                ver.append(f"- {NOME_VAR.get(var, var)} × {chave.split(':')[0]}: {v_}" + (' — ' + '; '.join(mot[:4]) if mot else ''))
    L += ['', '## Veredito (regras fixadas antes; a decisão é do responsável)', ''] + (ver or ['- E0 é a base: sem veredito.'])
    open(os.path.join(SAIDA, f'{etapa}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    # VEREDITOS.md: todas as etapas prontas
    V = ['# D34: vereditos da cascata (uma variável por vez; 2026; simulação, nada no SAB_V1)', '']
    for e in S.ETAPAS[1:]:
        arq = os.path.join(SAIDA, f'{e}.md')
        if os.path.exists(arq):
            t = open(arq, encoding='utf-8').read()
            V += [f'## {e}: {S.NOMES[e]}', '', t.split('## Veredito')[1].split('\n', 2)[2].strip(), '']
    open(os.path.join(SAIDA, 'VEREDITOS.md'), 'w', encoding='utf-8').write('\n'.join(V) + '\n')
    print('\n'.join(L), flush=True)


def sintetico():
    rng = np.random.default_rng(34)
    datas = pd.date_range('2026-01-01', '2026-06-30')
    L = []
    for k in range(20):
        e = rng.gamma(0.6, 8, len(datas))
        L.append(pd.DataFrame({'codigo': str(k), 'data': datas, 'regiao': 'Sul' if k < 10 else 'Norte', 'e': e,
                               's': e * 0.8 + rng.normal(0, 1, len(datas)).clip(0)}))
    x = pd.concat(L)
    a = medir_estacoes(x, True)
    b = medir_estacoes(x.assign(s=x.e), True)
    assert -25 < a['Brasil']['vies'] < -5 and abs(b['Brasil']['vies']) < 1e-9, (a['Brasil'], b['Brasil'])
    assert veredito_alvo(a, b)[0] == 'melhora' and veredito_alvo(b, a)[0] == 'piora'
    assert efeito(a, a)[0] == 'sem efeito' and efeito(a, b)[0] == 'efeito'
    s = pd.Series([1.0, 1.0, 1.10, 1.10])
    assert abs(maior_salto(s) - 100 * np.log(1.1)) < 1e-9
    x2 = x.copy()
    x2.loc[x2.data.dt.day == 3, 'e'] = np.nan                      # dia sem estação: fora dos dois lados
    assert abs(medir_estacoes(x2.assign(s=x2.e), True)['Brasil']['vies']) < 1e-9
    print('✅ teste sintético dos testes da cascata: ok (medidas pareadas, veredito, efeito colateral, degrau)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('CASCATA_SINTETICO') != '1':
        e = sys.argv[1]
        relatar(e, medir_etapa(e))
