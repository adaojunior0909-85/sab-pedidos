# D34/D35: testes de cada etapa da cascata com o QUADRO DE EVIDÊNCIAS (pesquisa/PROTOCOLO_D35_EVIDENCIAS.md).
# Lê o asset de simulação (SAB_SIM/E<k>, só leitura) nos pontos e nas bacias de 2026 e mede contra as verdades de chão
# (INMET convencionais e automáticas, telemétricas da ANA no Sul, vazão da ANA de 2026, SMAP L3), por estrato (região,
# clima, altitude, litoral × interior, estação do ano, mês, intensidade da precipitação), com e sem os meses marcados
# pelo controle de qualidade, estação por estação (quem melhora e quem piora), intervalo de confiança por bootstrap,
# degraus nas divisas (grade), entre dias e na passagem 2025 → 2026. A régua do D34 sai só como referência.
#     python pesquisa/cascata/testes.py E1        (CASCATA_SINTETICO=1: só o teste sintético)
import glob
import json
import os
import re
import subprocess
import time
import sys
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import estratos as X  # noqa: E402
import sim as S  # noqa: E402

ENSAIO = os.environ.get('CASCATA_ENSAIO') == '1'   # [02/12] ensaio curto: só janeiro, saída em resultados_cascata/ensaio
CACHE = os.path.join(RAIZ, 'grandes', 'cascata', 'v2')   # [02/12] v2: o cache antigo pode ter tabelas vazias
SAIDA = os.path.join(S.SAIDA, 'ensaio') if ENSAIO else S.SAIDA
ALVO = {'E1': ['pr'], 'E2': ['rs', 'eto'], 'E3': ['u2', 'eto'], 'E4': ['esc'], 'E5': ['solo'],
        'V18E': ['pr', 'rs', 'u2', 'eto', 'esc', 'solo']}   # [03/12, passo 3] comparada com a E0
NOME_VAR = {'pr': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
            'eto': 'evapotranspiração de referência', 'esc': 'escoamento (superficial + subsuperficial)',
            'solo': 'umidade volumétrica do solo (0–5 cm)'}
UNID = {'pr': 'mm/mês', 'rs': 'MJ/m²/dia', 'u2': 'm/s', 'eto': 'mm/dia', 'esc': 'mm/mês', 'solo': 'm³/m³'}
FONTE = {'conv': 'INMET convencionais (entraram na calibração da V1.8)', 'auto': 'INMET automáticas (entraram na calibração da V1.8)',
         'ana': 'telemétricas da ANA no Sul (independentes)', 'smap': 'SMAP L3 (independente)',
         'bacias': 'vazão da ANA de 2026 (independente)'}
ESTRATOS = ['regiao', 'clima', 'altitude', 'costa', 'estacao', 'mes']
BANDA = {'pr': 'pr_mm', 'rs': 'rs', 'u2': 'u2', 'eto': 'et_potencial', 'solo': 'soil_moisture_0_5cm_m3_m3'}


# ---------------------------------------------------------------- medidas (puras; testadas no sintético)
def mensal(x, soma, minimo):
    """x: codigo, data, e, s (+ atributos). Meses com ≥ 'minimo' dias com os dois; soma ou média."""
    x = x.dropna(subset=['e', 's'])
    attrs = [c for c in ('regiao', 'clima', 'altitude', 'costa') if c in x]
    g = x.groupby(['codigo', x.data.dt.month.rename('mes')])
    m = (g[['e', 's']].sum() if soma else g[['e', 's']].mean())[(g.size() >= minimo).to_numpy()].reset_index()
    if attrs:
        m = m.merge(x.drop_duplicates('codigo')[['codigo'] + attrs], on='codigo', how='left')
    m['estacao'] = m.mes.map(X.ESTACAO)
    return m


def vies(h):
    return float(100 * (h.s.sum() / h.e.sum() - 1)) if h.e.sum() else np.nan


def medir(x, soma, minimo=None):
    """Tabela longa: estrato, valor, estações, média da verdade, média do SAB, viés (%) e correlação diária mediana."""
    m = mensal(x, soma, minimo or (28 if soma else 25))
    xx = x.dropna(subset=['e', 's'])
    r = xx.groupby('codigo').apply(lambda g: g.e.corr(g.s) if len(g) >= 200 and g.e.std() > 0 and g.s.std() > 0 else np.nan)
    attrs = m.drop_duplicates('codigo').set_index('codigo')
    L = []
    grupos = [('Brasil', 'Brasil', m)] + [(t, v, h) for t in ESTRATOS if t in m for v, h in m.groupby(t) if v is not None]
    for tipo, valor, h in grupos:
        rr = r.reindex(h.codigo.unique())
        L.append({'estrato': tipo, 'valor': str(valor), 'n': int(h.codigo.nunique()), 'verdade': float(h.e.mean()),
                  'sab': float(h.s.mean()), 'vies': vies(h),
                  'r': float(rr.median()) if tipo in ('Brasil', 'regiao', 'clima', 'altitude', 'costa') and rr.notna().any() else np.nan})
    del attrs
    return pd.DataFrame(L)


def por_intensidade(x):
    """Precipitação: viés por classe de intensidade do dia da estação, e detecção / alarme falso de dia ≥ 1 mm."""
    x = x.dropna(subset=['e', 's'])
    cl = pd.cut(x.e, [-0.01, 1, 10, 30, 50, 1e9], labels=['< 1 mm', '1–10 mm', '10–30 mm', '30–50 mm', '≥ 50 mm'], right=False)
    L = [{'estrato': 'intensidade', 'valor': str(c), 'n': int(len(h)), 'verdade': float(h.e.mean()), 'sab': float(h.s.mean()),
          'vies': vies(h), 'r': np.nan} for c, h in x.groupby(cl, observed=True)]
    eo, so = x.e >= 1, x.s >= 1
    L.append({'estrato': 'dias ≥ 1 mm', 'valor': 'detecção (%)', 'n': int(eo.sum()), 'verdade': np.nan, 'sab': np.nan,
              'vies': float(100 * (eo & so).sum() / max(eo.sum(), 1)), 'r': np.nan})
    L.append({'estrato': 'dias ≥ 1 mm', 'valor': 'alarme falso (%)', 'n': int(so.sum()), 'verdade': np.nan, 'sab': np.nan,
              'vies': float(100 * (so & ~eo).sum() / max(so.sum(), 1)), 'r': np.nan})
    return pd.DataFrame(L)


def marcar_qualidade(x, viz_km=50):
    """Meses suspeitos da ESTAÇÃO (só pelos dados dela e dos vizinhos, nunca pelo SAB), fixados antes:
    parada (todos os dias 0 com ≥ 25 dias), persistência (mesmo valor ≥ 1 mm em ≥ 5 dias seguidos) e pico (total do
    mês > 5 × a mediana dos vizinhos a até 50 km + 20 mm, com ≥ 3 vizinhos)."""
    from scipy.spatial import cKDTree
    x = x.dropna(subset=['e']).copy()
    x['mes'] = x.data.dt.month
    flag = set()
    for (c, m), g in x.groupby(['codigo', 'mes']):
        e = g.sort_values('data').e.to_numpy()
        if len(e) >= 25 and (e == 0).all():
            flag.add((c, m))
        run = 1
        for a, b in zip(e[:-1], e[1:]):
            run = run + 1 if (a == b and a >= 1) else 1
            if run >= 5:
                flag.add((c, m))
                break
    tot = x.groupby(['codigo', 'mes']).e.sum().reset_index()
    pos = x.drop_duplicates('codigo').set_index('codigo')[['lat', 'lon']]
    for m, g in tot.groupby('mes'):
        p = pos.reindex(g.codigo).to_numpy()
        ok = np.isfinite(p).all(1)
        g, p = g[ok], p[ok]
        if len(g) < 4:
            continue
        t = cKDTree(np.c_[p[:, 0] * 111, p[:, 1] * 111 * np.cos(np.radians(p[:, 0]))])
        for k, viz in enumerate(t.query_ball_point(t.data, viz_km)):
            viz = [v for v in viz if v != k]
            if len(viz) >= 3 and g.e.iloc[k] > 5 * np.median(g.e.iloc[viz]) + 20:
                flag.add((g.codigo.iloc[k], m))
    return flag


def por_estacao(x, soma, minimo=None):
    """Uma linha por estação: Σ verdade e Σ SAB nos meses completos (para quem melhora e quem piora)."""
    m = mensal(x, soma, minimo or (28 if soma else 25))
    return m.groupby('codigo').agg(e=('e', 'sum'), s=('s', 'sum'), meses=('mes', 'size'))


def ic_mudanca(a, b, n=1000, semente=20261201):
    """IC 95% da mudança no |viés| (pontos) do conjunto, sorteando estações; a, b: por_estacao de duas etapas."""
    j = a.join(b, lsuffix='_a', rsuffix='_b', how='inner')
    j = j[j.meses_a == j.meses_b]
    if len(j) < 5:
        return np.nan, np.nan, np.nan
    f = lambda h: abs(100 * (h.s_b.sum() / h.e_b.sum() - 1)) - abs(100 * (h.s_a.sum() / h.e_a.sum() - 1))  # noqa: E731
    rng = np.random.default_rng(semente)
    v = [f(j.iloc[rng.integers(0, len(j), len(j))]) for _ in range(n)]
    return f(j), *np.percentile(v, [2.5, 97.5])


def maior_salto(serie):
    s = serie.dropna()
    s = s[s > 0]
    return float(100 * np.abs(np.diff(np.log(s.to_numpy()))).max()) if len(s) > 1 else 0.0


def degrau_divisas(razao, regiao):
    """Mediana de |Δ log| entre pixels vizinhos de regiões diferentes ÷ a de vizinhos da mesma região (≈ 1: sem degrau)."""
    a = np.log(np.where(razao > 0, razao, np.nan))
    d_h, d_v = np.abs(a[:, 1:] - a[:, :-1]), np.abs(a[1:, :] - a[:-1, :])
    b_h, b_v = regiao[:, 1:] != regiao[:, :-1], regiao[1:, :] != regiao[:-1, :]
    ok_h = (regiao[:, 1:] > 0) & (regiao[:, :-1] > 0) & np.isfinite(d_h)
    ok_v = (regiao[1:, :] > 0) & (regiao[:-1, :] > 0) & np.isfinite(d_v)
    borda = np.r_[d_h[b_h & ok_h], d_v[b_v & ok_v]]
    dentro = np.r_[d_h[~b_h & ok_h], d_v[~b_v & ok_v]]
    return float(100 * np.median(borda)) if len(borda) else np.nan, float(100 * np.median(dentro)) if len(dentro) else np.nan


def pares_conv(v_c, est):
    """[01/12] SAB × estação convencional por variável. As colunas da estação ganham o prefixo 'est_' antes de juntar:
    radiação solar e vento têm o mesmo nome nos dois lados (a 1ª versão trocava um pelo outro e falhava)."""
    e = est.rename(columns={c: f'est_{c}' for c in est.columns if c not in ('codigo', 'data')})
    c = v_c.merge(e, on=['codigo', 'data'])
    out = {}
    for var, cs, ce, soma in (('pr', 'pr_mm', 'chuva', True), ('rs', 'rs', 'rs', False), ('u2', 'u2', 'u2', False),
                              ('eto', 'et_potencial', 'eto', False)):
        if cs in c and f'est_{ce}' in c:
            x = c.drop(columns=[k for k in ('e', 's') if k in c]).rename(columns={f'est_{ce}': 'e', cs: 's'})
            out[var] = (x, soma)
    return out


# ---------------------------------------------------------------- dados

def baixar_artefato(repo, art_id, z, tentativas=4):
    """Baixa o zip de um artefato; o GitHub às vezes responde 503, então tenta de novo com espera."""
    for k in range(tentativas):
        with open(z, 'wb') as f:
            r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts/{art_id}/zip'], stdout=f)
        if r.returncode == 0 and zipfile.is_zipfile(z):
            return True
        time.sleep(15 * (k + 1))
    if os.path.exists(z):
        os.remove(z)
    return False

def restaurar(pastas, exigidos=()):
    """Junta os artefatos grandes-* (só no GitHub). [02/12, auditoria item 10] No fim confere os arquivos exigidos e
    falha com a lista do que falta e dos artefatos que não baixaram (antes o erro aparecia depois, sem causa)."""
    pulados = []
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        _restaurar_github(pastas, pulados)
    falta = [e for e in exigidos if not glob.glob(os.path.join(RAIZ, 'grandes', e))]
    if falta:
        raise RuntimeError(f'faltam arquivos grandes: {falta}; artefatos que não baixaram: {pulados or "nenhum"}')


def _restaurar_github(pastas, pulados):
    repo = os.environ['GITHUB_REPOSITORY']
    r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts?per_page=100'], capture_output=True, text=True)
    arts = [a for a in json.loads(r.stdout or '{}').get('artifacts', []) if a['name'].startswith('grandes-') and not a['expired']]
    for a in sorted(arts, key=lambda a: a['created_at'], reverse=True):
        z = os.path.join(RAIZ, 'grandes', 'art.zip')
        os.makedirs(os.path.dirname(z), exist_ok=True)
        if not baixar_artefato(repo, a['id'], z):
            print(f'artefato {a["id"]} não baixou depois de 4 tentativas; segue sem ele', flush=True)
            pulados.append(a['name'])
            continue
        with zipfile.ZipFile(z) as zz:
            for nome in zz.namelist():
                if nome.split('/')[0] in pastas and not os.path.exists(os.path.join(RAIZ, 'grandes', nome)):
                    zz.extract(nome, os.path.join(RAIZ, 'grandes'))
        os.remove(z)


def pontos():
    import d23_validacao_diaria as D
    import d13_etapaB as B13
    meta, _ = D.estacoes_diario()
    c = meta.assign(codigo='c:' + meta.codigo.astype(str))[['codigo', 'lat', 'lon', 'alt', 'regiao']]
    a = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    a = a.assign(codigo='a:' + a.codigo)[['codigo', 'lat', 'lon', 'alt', 'regiao']]
    n = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd32', 'estacoes.csv'), dtype={'codigo': str})
    usadas = set(pd.read_csv(os.path.join(PESQ, 'resultados_d32', 'estacao_mes.csv'), dtype={'codigo': str}).codigo)
    n = n[n.codigo.isin(usadas)].assign(codigo=lambda d: 'n:' + d.codigo, regiao='Sul', alt=np.nan)[['codigo', 'lat', 'lon', 'alt', 'regiao']]
    sp_ = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    sp_ = sp_.merge(B13.pontos(), on='ponto', how='left')
    sm = sp_.assign(codigo='s:' + sp_.ponto.astype(str), alt=np.nan)[['codigo', 'lat', 'lon', 'alt', 'regiao']]
    p = pd.concat([c, a, n, sm], ignore_index=True)
    e = X.estratos(p.lat, p.lon, p.alt)
    return p.assign(clima=e['clima'], costa=e['costa'], altitude=e['altitude'])


def banda_data(nome):
    """[02/12] Nome da banda do toBands() → (AAAAMMDD, banda). O SAB_SIM usa ids '26_01_01' (a 1ª versão só aceitava
    8 dígitos seguidos, não lia nenhuma banda e os testes da E0 e da E1 falhavam com KeyError 's')."""
    m_ = re.match(r'^(?:.*?_)?((?:19|20)\d{2})_(\d{2})_(\d{2})_(.+)$', nome)   # [02/12] SAB_V1: 'SAB_2025_12_17_pr_mm'
    if m_:
        return m_.group(1) + m_.group(2) + m_.group(3), m_.group(4)
    m_ = re.match(r'^(\d{2})_(\d{2})_(\d{2})_(.+)$', nome)
    if m_:
        return '20' + m_.group(1) + m_.group(2) + m_.group(3), m_.group(4)
    m_ = re.match(r'.*?(\d{8})_(.+)$', nome)
    return (m_.group(1), m_.group(2)) if m_ else None


def extrair(ee, colecao, pasta, pts, grupos, anos_meses):
    os.makedirs(pasta, exist_ok=True)
    col = ee.ImageCollection(colecao) if isinstance(colecao, str) else colecao
    partes = []
    for g, bandas in grupos.items():
        p = pts[pts.codigo.str.startswith(g + ':')].reset_index(drop=True)
        for (ano, mes, d0, d1) in anos_meses:
            for k in range(0, len(p), 400):
                arq = os.path.join(pasta, f'{g}_{ano}{mes:02d}_{k // 400:02d}.csv.gz')
                if not os.path.exists(arq):
                    c = col.filterDate(f'{ano}-{mes:02d}-{d0:02d}', ee.Date.fromYMD(ano, mes, d1).advance(1, 'day')).select(bandas)
                    L = []
                    if c.size().getInfo() > 0:
                        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon, r.lat]), {'codigo': r.codigo})
                                                   for r in p.iloc[k:k + 400].itertuples()])
                        res = c.toBands().reduceRegions(collection=fc, reducer=ee.Reducer.first(), crs='EPSG:4326',
                                                        crsTransform=S.TRANSFORM, tileScale=4).getInfo()['features']
                        for f in res:
                            pr = f['properties']
                            for nome, v in pr.items():
                                db = banda_data(nome)
                                if nome != 'codigo' and v is not None and db:
                                    L.append((pr['codigo'], db[0], db[1], float(v)))
                        if not L:                                # [02/12] não guarda cache vazio (nome de banda não lido)
                            print(f'   aviso: nenhuma banda lida ({ano}-{mes:02d}, {g}); nomes como '
                                  f'{list(res[0]["properties"])[:3] if res else "?"}; sem cache', flush=True)
                            continue
                    pd.DataFrame(L, columns=['codigo', 'data', 'banda', 'v']).to_csv(arq, index=False)
                partes.append(pd.read_csv(arq, dtype={'data': str}))
    x = pd.concat(partes, ignore_index=True)
    x['data'] = pd.to_datetime(x.data, format='%Y%m%d', errors='coerce')
    x = x.dropna(subset=['data']).pivot_table(index=['codigo', 'data'], columns='banda', values='v').reset_index()
    falta = sorted({b for bs in grupos.values() for b in bs} - set(x.columns))
    if falta:                                                    # [02/12] falha clara em vez de seguir sem o SAB
        raise RuntimeError(f'extração sem as bandas {falta} ({colecao}): confira o nome das bandas e o cache em {pasta}')
    return x


def ultimo_era5():
    """[02/12, auditoria item 6] Último dia ERA5 do 2026 congelado (depois dele são dias de previsão GFS, fora dos testes)."""
    dias = json.load(open(os.path.join(S.SAIDA, 'dias.json')))
    era = [S.ymd(x) for x in dias if x['versao'] == 'provisoria_era5']
    u = max(era)
    return pd.Timestamp(f'{u[:4]}-{u[4:6]}-{u[6:]}')


def meses_completos_era5():
    """Meses de 2026 inteiros dentro dos dias ERA5 (para as bacias, cuja vazão é do mês todo)."""
    u = ultimo_era5()
    if ENSAIO:
        return [1]
    return [m for m in range(1, 13) if (pd.Timestamp(2026, m, 1) + pd.offsets.MonthEnd(0)) <= u]


def versao_asset(ee, col):
    """[02/12, auditoria item 11] Versão da coleção = última atualização das imagens; entra no nome do cache, para
    uma etapa refeita não ser lida do cache velho."""
    ult, tok = '', None
    while True:
        r = ee.data.listAssets({'parent': col, 'pageSize': 1000, **({'pageToken': tok} if tok else {})})
        for a in r.get('assets', []):
            ult = max(ult, a.get('updateTime', ''))
        tok = r.get('nextPageToken')
        if not tok:
            break
    if not ult:
        raise RuntimeError(f'{col}: coleção vazia')
    return re.sub(r'\D', '', ult)[:14]


def escolher_defasagem(v_sub, verdade, fixa=None):
    """[02/12, auditoria item 9] Junta SAB e estação com a defasagem (−1, 0, +1 dia na data da estação) de maior
    correlação diária mediana, como no D24/D32. 'fixa': usa a da E0, para as etapas serem comparáveis."""
    cor = {}
    for lag in ([fixa] if fixa is not None else (-1, 0, 1)):
        y = v_sub.merge(verdade.assign(data=verdade.data + pd.Timedelta(days=lag)), on=['codigo', 'data'])
        yy = y.dropna(subset=['e', 'pr_mm'])
        cor[lag] = (float(yy.groupby('codigo').apply(lambda g: g.e.corr(g.pr_mm) if len(g) >= 200 else np.nan).median())
                    if len(yy) else np.nan, y)
    lag = max(cor, key=lambda k_: -9 if not np.isfinite(cor[k_][0]) else cor[k_][0])
    return lag, cor[lag][1], {k_: c_[0] for k_, c_ in cor.items()}


def bacias_mensal(ee, etapa, ids, pasta):
    arq = os.path.join(pasta, 'bacias_ensaio.csv' if ENSAIO else 'bacias.csv')
    ids = {int(i) for i in ids}
    if os.path.exists(arq):
        try:
            b = pd.read_csv(arq)
            if len(b):
                return b[b.mes.isin(meses_completos_era5())]
        except pd.errors.EmptyDataError:
            pass
        os.remove(arq)                                      # cache vazio de rodada anterior: refaz
    g = json.load(open(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.geojson')))['features']
    # o id no geojson é texto ('10500000') e na vazão é número: compara sempre como inteiro
    feats = [ee.Feature(ee.Geometry(f['geometry']), {'id': int(f['properties']['id'])}) for f in g
             if int(f['properties']['id']) in ids]
    if not feats:
        raise RuntimeError(f'nenhuma bacia do geojson casa com os {len(ids)} ids da vazão de 2026')
    col = ee.ImageCollection(f'{S.SIM}/{etapa}')
    L = []
    for mes in meses_completos_era5():                     # [02/12] só meses inteiros de ERA5 (sem previsão GFS)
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
    if b.empty:
        raise RuntimeError(f'{etapa}: nenhuma média de bacia saiu do Earth Engine')
    b['id'] = b.id.astype(int)
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    b.to_csv(arq, index=False)
    return b


def grade_regiao(ee):
    est = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    img = ee.Image(0).toFloat()
    for k, (reg, ufs) in enumerate(S.UFS.items(), 1):
        img = img.paint(est.filter(ee.Filter.inList('ADM1_NAME', ufs)), k)
    return img.rename('reg')


def pixels(ee, img):
    G = {'dimensions': {'width': 394, 'height': 394}, 'crsCode': 'EPSG:4326',
         'affineTransform': {'scaleX': S.TRANSFORM[0], 'shearX': 0, 'translateX': S.TRANSFORM[2], 'shearY': 0,
                             'scaleY': S.TRANSFORM[4], 'translateY': S.TRANSFORM[5]}}
    a = ee.data.computePixels({'expression': img, 'fileFormat': 'NUMPY_NDARRAY', 'grid': G})
    return {n: np.array(a[n], float) for n in a.dtype.names}


# ---------------------------------------------------------------- etapa
def medir_etapa(etapa):
    ee = S._ee()
    import d13_etapaB as B13
    restaurar({'d23', 'd24', 'd32', 'd33', 'cascata', os.path.relpath(B13.GRANDES, os.path.join(RAIZ, 'grandes')).split('/')[0]},
              exigidos=('d33/vazao_2026.csv', 'd24/estacoes/2026.csv.gz', 'd32/estacoes.csv', 'd32/ana/*.json'))
    import d23_validacao_diaria as D
    pts = pontos()
    meses = [(2026, m, 1, [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]) for m in range(1, 13)]
    grupos = {'c': ['pr_mm', 'rs', 'u2', 'et_potencial'], 'a': ['pr_mm'], 'n': ['pr_mm'], 's': ['soil_moisture_0_5cm_m3_m3']}
    ant = S.anterior(etapa)          # [03/12] a V18E compara com a E0
    if ENSAIO:
        meses = meses[:1]
    elif ant and not os.path.exists(os.path.join(SAIDA, ant, 'medidas.csv')):
        # [02/12, auditoria item 4] sem a etapa anterior o relatório sairia sem "antes → agora" e sem ficha
        print(f'Falta {ant}/medidas.csv: os testes da {etapa} esperam os da etapa anterior.', flush=True)
        raise SystemExit(3)
    ver = versao_asset(ee, f'{S.SIM}/{etapa}')
    pasta_cache = os.path.join(CACHE, etapa, ver)
    print(f'   {etapa}: versão do asset {ver}; dias ERA5 até {ultimo_era5():%d/%m} (previsão GFS fora)', flush=True)
    v = extrair(ee, f'{S.SIM}/{etapa}', pasta_cache, pts, grupos, meses)
    v = v[v.data <= ultimo_era5()]                         # [02/12, auditoria item 6] só dias ERA5
    v = v.merge(pts, on='codigo', how='left')
    T, EST, QC = [], {}, {}

    def juntar(fonte, var, x, soma):
        x = x.dropna(subset=['e', 's'])
        if fonte in ('conv', 'auto', 'ana') and var == 'pr':
            flag = marcar_qualidade(x)
            QC[fonte] = len(flag)
            limpo = x[[(c, d.month) not in flag for c, d in zip(x.codigo, x.data)]]
            t = medir(limpo, soma).assign(qc='sem os meses marcados')
            T.append(pd.concat([t, por_intensidade(limpo).assign(qc='sem os meses marcados')]).assign(fonte=fonte, var=var))
            T.append(medir(x, soma).query("estrato == 'Brasil'").assign(qc='com tudo', fonte=fonte, var=var))
            x = limpo
        else:
            # [02/12] o SMAP L3 passa a cada 2–3 dias: com o mínimo de 25 dias/mês a tabela saía vazia (E0: 0 pontos)
            mn = 8 if fonte == 'smap' else None
            T.append(medir(x, soma, mn).assign(qc='com tudo', fonte=fonte, var=var))
            EST[f'{fonte}:{var}'] = por_estacao(x, soma, mn)
            return
        EST[f'{fonte}:{var}'] = por_estacao(x, soma)

    meta, est = D.estacoes_diario()
    est = est[est.data.dt.year == 2026].assign(codigo='c:' + est.codigo.astype(str))
    for var, (x_, soma) in pares_conv(v[v.codigo.str.startswith('c:')], est).items():
        juntar('conv', var, x_, soma)
    au = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd24', 'estacoes', '2026.csv.gz'), dtype={'codigo': str}, parse_dates=['data'])
    au = au.assign(codigo='a:' + au.codigo).rename(columns={'chuva': 'e'})
    lags_e0 = {}
    arq_e0 = os.path.join(SAIDA, 'E0', 'outros.json')
    if etapa != 'E0' and os.path.exists(arq_e0):
        lags_e0 = json.load(open(arq_e0)).get('defasagem', {})
    DEF = {}
    lag, j_, cor = escolher_defasagem(v[v.codigo.str.startswith('a:')], au[['codigo', 'data', 'e']], lags_e0.get('auto'))
    DEF['auto'] = lag
    print(f'   automáticas: estação D ↔ SAB D{lag:+d} (correlação mediana {cor})', flush=True)
    juntar('auto', 'pr', j_.rename(columns={'pr_mm': 's'}), True)
    L = []
    for arq in glob.glob(os.path.join(RAIZ, 'grandes', 'd32', 'ana', '*.json')):
        L += [('n:' + os.path.basename(arq).split('_')[0], d, x) for d, x in json.load(open(arq)).items()]
    an = pd.DataFrame(L, columns=['codigo', 'data', 'e']).assign(data=lambda d: pd.to_datetime(d.data))
    lag, j_, cor = escolher_defasagem(v[v.codigo.str.startswith('n:')], an, lags_e0.get('ana'))
    DEF['ana'] = lag
    print(f'   ANA: estação D ↔ SAB D{lag:+d} (correlação mediana {cor})', flush=True)
    juntar('ana', 'pr', j_.rename(columns={'pr_mm': 's'}), True)
    extra = {f'defasagem {k_} (dias somados à data da estação)': float(v_) for k_, v_ in DEF.items()}
    try:
        d13, _ = B13.carregar()
        d13 = d13[d13.data.dt.year == 2026].assign(codigo='s:' + d13.ponto.astype(str)).merge(B13.pontos(), on='ponto', how='left')
        s = v[v.codigo.str.startswith('s:')].merge(d13[['codigo', 'data', 'smap3', 'porosidade']], on=['codigo', 'data'])
        juntar('smap', 'solo', s.rename(columns={'smap3': 'e', 'soil_moisture_0_5cm_m3_m3': 's'}), False)
        s = s.dropna(subset=['smap3', 'soil_moisture_0_5cm_m3_m3'])
        ub = s.groupby('codigo').apply(lambda g: ((g.soil_moisture_0_5cm_m3_m3 - g.soil_moisture_0_5cm_m3_m3.mean())
                                                  - (g.smap3 - g.smap3.mean())).std() if len(g) >= 20 else np.nan)
        extra['ubRMSE mediano da umidade do solo contra o SMAP L3 (m³/m³)'] = float(ub.median())
        extra['dias-ponto com umidade do solo acima da porosidade (%)'] = float(100 * (s.soil_moisture_0_5cm_m3_m3 > s.porosidade + 1e-6).mean())
    except Exception as e:  # noqa: BLE001
        extra['SMAP: não deu'] = str(e)[:150]
    # bacias × vazão de 2026
    q = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd33', 'vazao_2026.csv'))
    bac = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv'))
    import d12_tabela as TB
    bac['regiao'] = TB.regiao_ibge(bac)
    eb = X.estratos(bac.gauge_lat, bac.gauge_lon)
    bac = bac.assign(clima=eb['clima'], costa=eb['costa'])
    b = bacias_mensal(ee, etapa, set(q.id.astype(int)), pasta_cache).merge(q, on=['id', 'mes']) \
        .merge(bac[['gauge_id', 'regiao', 'clima', 'costa', 'gauge_region']].rename(columns={'gauge_id': 'id'}), on='id')
    b['esc'] = b.runoff_sup_mm + b.runoff_sub_mm
    por = b.groupby('id').filter(lambda g: len(g) >= 6).groupby('id').agg(
        e=('q26_mm', 'sum'), s=('esc', 'sum'), regiao=('regiao', 'first'), clima=('clima', 'first'),
        costa=('costa', 'first'), bacia=('gauge_region', 'first'), meses=('mes', 'size'))
    LB = []
    for tipo in ('Brasil', 'regiao', 'clima', 'costa', 'bacia'):
        for valor, h in ([('Brasil', por)] if tipo == 'Brasil' else por.groupby(tipo)):
            vb = 100 * (h.s / h.e.replace(0, np.nan) - 1)
            LB.append({'estrato': tipo, 'valor': str(valor), 'n': int(len(h)), 'verdade': float(h.e.mean()),
                       'sab': float(h.s.mean()), 'vies': float(vb.median()), 'r': np.nan})
    T.append(pd.DataFrame(LB).assign(qc='com tudo', fonte='bacias', var='esc'))
    EST['bacias:esc'] = por[['e', 's', 'meses']]
    extra['bacia-meses com escoamento acima da precipitação (%)'] = float(100 * (b.esc > b.pr_mm + 0.01).mean())
    # degraus: entre dias (pontos), nas divisas (grade) e na passagem 2025 → 2026 (pontos)
    deg = {}
    if ant:
        v_ant = extrair(ee, f'{S.SIM}/{ant}', os.path.join(CACHE, ant, versao_asset(ee, f'{S.SIM}/{ant}')), pts,
                        {'c': grupos['c']}, meses)
        j = v[v.codigo.str.startswith('c:')].merge(v_ant, on=['codigo', 'data'], suffixes=('', '_ant'))
        for banda in grupos['c']:
            for lugar, h in j.groupby('regiao'):
                sr = h.groupby('data')[banda].mean() / h.groupby('data')[banda + '_ant'].mean()
                deg[f'dia a dia · {banda} · {lugar}'] = maior_salto(sr)
        try:
            fim_era = (ultimo_era5() + pd.Timedelta(days=1)).strftime('%Y-%m-%d')      # só dias ERA5
            col_a = ee.ImageCollection(f'{S.SIM}/{ant}').filterDate('2026-01-01', fim_era)
            col_b = ee.ImageCollection(f'{S.SIM}/{etapa}').filterDate('2026-01-01', fim_era)
            bandas = ['pr_mm', 'rs', 'u2', 'et_potencial', 'runoff_sup_mm', 'runoff_sub_mm', 'soil_moisture_0_5cm_m3_m3']
            img = col_b.select(bandas).mean().divide(col_a.select(bandas).mean().max(1e-6)).addBands(grade_regiao(ee))
            px = pixels(ee, img)
            for banda in bandas:
                borda, dentro = degrau_divisas(px[banda], px['reg'].astype(int))
                deg[f'divisas · {banda}'] = (borda, dentro)
        except Exception as e:  # noqa: BLE001
            deg['divisas: não deu'] = str(e)[:150]
    try:
        import sab_pedido as sp
        import escoamento_camels as ec
        dez = extrair(ee, ee.ImageCollection(sp.SAB).filterDate('2025-12-17', '2026-01-01').map(ec.padronizar),
                      os.path.join(CACHE, 'sab_v1_dez2025_v2'), pts, {'c': grupos['c']}, [(2025, 12, 17, 31)])
        jan = v[v.codigo.str.startswith('c:') & (v.data <= '2026-01-15')]
        e25 = D.estacoes_diario()[1]
        e25 = e25.assign(codigo='c:' + e25.codigo.astype(str))
        for banda, ce in (('pr_mm', 'chuva'), ('rs', 'rs'), ('u2', 'u2'), ('et_potencial', 'eto')):
            for lugar in ['Brasil'] + S.REG:
                sel = (lambda d: d) if lugar == 'Brasil' else (lambda d, L_=lugar: d[d.regiao == L_])
                a_ = sel(dez.merge(pts, on='codigo'))[banda].mean()
                b_ = sel(jan)[banda].mean()
                ee_a = sel(e25[e25.data.between('2025-12-17', '2025-12-31')].merge(pts, on='codigo'))[ce].mean()
                ee_b = sel(e25[e25.data.between('2026-01-01', '2026-01-15')].merge(pts, on='codigo'))[ce].mean()
                if all(np.isfinite([a_, b_, ee_a, ee_b])) and min(a_, b_, ee_a, ee_b) > 0:
                    deg[f'2025 → 2026 · {banda} · {lugar}'] = float(100 * (np.log(b_ / a_) - np.log(ee_b / ee_a)))
    except Exception as e:  # noqa: BLE001
        deg['2025 → 2026: não deu'] = str(e)[:150]
    return pd.concat(T, ignore_index=True), EST, extra, deg, QC


def relatar(etapa, T, EST, extra, deg, QC):
    os.makedirs(SAIDA, exist_ok=True)
    pasta = os.path.join(SAIDA, etapa)
    os.makedirs(pasta, exist_ok=True)
    T.to_csv(os.path.join(pasta, 'medidas.csv'), index=False)
    for k_, e_ in EST.items():
        e_.to_csv(os.path.join(pasta, f"estacoes_{k_.replace(':', '_')}.csv"))
    defas = {k_.split()[1]: int(v_) for k_, v_ in extra.items() if k_.startswith('defasagem ')}
    json.dump({'extra': extra, 'degraus': deg, 'qc': QC, 'defasagem': defas}, open(os.path.join(pasta, 'outros.json'), 'w'), indent=1, default=str)
    ant = S.anterior(etapa)
    TA = pd.read_csv(os.path.join(SAIDA, ant, 'medidas.csv')) if ant and os.path.exists(os.path.join(SAIDA, ant, 'medidas.csv')) else None
    L = [f'# D34/D35, etapa {etapa}: {S.NOMES[etapa]} (asset `{S.SIM}/{etapa}`, 2026)', '',
         'Cada célula: média da verdade e do SAB (com unidade) e o viés da soma (%); "antes" = etapa anterior. '
         'Sem régua de passar ou não passar: o quadro é para a decisão do responsável.', '']
    ficha = []
    for (fonte, var), h in T.groupby(['fonte', 'var'], sort=False):
        u = UNID.get(var, '')
        L += [f'## {NOME_VAR.get(var, var).capitalize()} × {FONTE.get(fonte, fonte)}', '',
              '| Estrato | Valor | Pontos | Verdade | SAB agora | |viés| antes → agora | Correlação antes → agora |',
              '|---|---|---|---|---|---|---|']
        melhora = piora = 0
        pior = (None, 0)
        for r in h.itertuples():
            a0 = None
            if TA is not None:
                a0 = TA[(TA.fonte == fonte) & (TA['var'] == var) & (TA.estrato == r.estrato) & (TA.valor == r.valor) & (TA.qc == r.qc)]
                a0 = a0.iloc[0] if len(a0) else None
            muda = (abs(r.vies) - abs(a0.vies)) if a0 is not None and np.isfinite(a0.vies) else np.nan
            conta = np.isfinite(muda) and r.estrato not in ('Brasil', 'dias ≥ 1 mm') and \
                (fonte not in ('conv', 'auto', 'ana') or var != 'pr' or r.qc == 'sem os meses marcados')
            if conta:
                melhora += muda < -0.5
                piora += muda > 0.5
                if muda > pior[1]:
                    pior = (f'{r.estrato} {r.valor}', muda)
            tag = ' (com os meses marcados)' if (r.qc == 'com tudo' and fonte in ('conv', 'auto', 'ana') and var == 'pr') else ''
            u = 'mm/dia' if r.estrato == 'intensidade' else UNID.get(var, '')
            ver = f"{r.verdade:.2f} {u}" if np.isfinite(r.verdade) else '—'
            sab = f"{r.sab:.2f} {u} ({r.vies:+.1f}%)" if np.isfinite(r.sab) else f'{r.vies:.1f}'
            L.append(f"| {r.estrato}{tag} | {r.valor} | {r.n} | {ver} | {sab} | "
                     + (f"{abs(a0.vies):.1f}% → {abs(r.vies):.1f}%" if a0 is not None and np.isfinite(a0.vies) else '—') + ' | '
                     + (f"{a0.r:.3f} → {r.r:.3f}" if a0 is not None and np.isfinite(a0.r) and np.isfinite(r.r) else '—') + ' |')
        # estação por estação e intervalo de confiança
        chave = f'{fonte}:{var}'
        txt = ''
        arq_a = os.path.join(SAIDA, ant, f"estacoes_{chave.replace(':', '_')}.csv") if ant else None
        if arq_a and os.path.exists(arq_a) and chave in EST:
            a = pd.read_csv(arq_a, index_col=0)
            a.index = a.index.astype(str)
            b = EST[chave].copy()
            b.index = b.index.astype(str)
            j = a.join(b, lsuffix='_a', rsuffix='_b', how='inner')
            va, vb = (100 * (j.s_a / j.e_a.replace(0, np.nan) - 1)).abs(), (100 * (j.s_b / j.e_b.replace(0, np.nan) - 1)).abs()
            d, lo, hi = ic_mudanca(a, b)
            piores = (vb - va).sort_values(ascending=False).head(8)
            txt = (f"Pontos: {int(((vb - va) < -0.5).sum())} melhoram, {int(((vb - va) > 0.5).sum())} pioram (> 0,5 ponto), de {len(j)}. "
                   f"Mudança no |viés| do conjunto: {d:+.1f} pontos (IC 95% {lo:+.1f} a {hi:+.1f})."
                   + (' Os que mais pioram: ' + ', '.join(f'{i} ({x_:+.1f})' for i, x_ in piores.items() if x_ > 0.5) + '.'
                      if (piores > 0.5).any() else ''))
        L += ['', txt, ''] if txt else ['']
        if TA is not None:
            ficha.append(f"- **{NOME_VAR.get(var, var)} × {fonte}**" + (' (corrigida nesta etapa)' if var in ALVO.get(etapa, []) else '')
                         + f": estratos que melhoram {melhora}, que pioram {piora}"
                         + (f"; o pior: {pior[0]} (+{pior[1]:.1f} pontos)" if pior[0] else '') + '. ' + txt)
    if extra:
        L += ['## Outras medidas', ''] + [f'- {k_}: {v_:.3f}' if isinstance(v_, float) else f'- {k_}: {v_}' for k_, v_ in extra.items()] + ['']
    if QC:
        L += [f"Controle de qualidade (só pela estação e seus vizinhos): meses marcados — "
              + ', '.join(f'{k_} {v_}' for k_, v_ in QC.items()) + '.', '']
    if deg:
        L += ['## Degraus', '', '| Onde | Medida |', '|---|---|']
        for k_, v_ in deg.items():
            if isinstance(v_, (list, tuple)):
                L.append(f'| {k_} | borda {v_[0]:.2f}% × dentro {v_[1]:.2f}% (mediana do salto entre vizinhos) |')
            elif isinstance(v_, float):
                L.append(f'| {k_} | {v_:+.2f}% |' if '2025' in k_ else f'| {k_} | {v_:.2f}% |')
            else:
                L.append(f'| {k_} | {v_} |')
        L.append('')
    if etapa in ('E2', 'E3'):     # [02/12, auditoria item 20]
        L += ['Nota: esta etapa refaz a evapotranspiração de referência (ETo), mas **não** refaz a evapotranspiração '
              'real nem o VPD, que seguem os da etapa anterior.', '']
    L += [f'Dias medidos: só os de ERA5 (até {ultimo_era5():%d/%m/%Y}); os dias de previsão GFS ficam fora. '
          'Bacias: só os meses inteiros de ERA5.', '']
    L += ['## Ficha da etapa (para a decisão)', ''] + (ficha or ['- E0 é a base.'])
    open(os.path.join(SAIDA, f'{etapa}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    if not ENSAIO:
        escrever_vereditos()
    print('\n'.join(L), flush=True)


def escrever_vereditos():
    """[02/12, auditoria item 14] Refaz o VEREDITOS.md a partir dos E<k>.md do disco; a fila chama de novo depois do
    git pull, para duas cadeias não apagarem a ficha uma da outra."""
    V = ['# D34/D35: fichas da cascata (2026; simulação, nada no SAB_V1)', '',
         'Uma ficha por etapa: em quantos estratos cada variável melhora ou piora, o pior caso, quantos pontos melhoram e '
         'pioram e a mudança do conjunto com intervalo de confiança. O detalhe está em `E<k>.md`.', '']
    for e in S.ETAPAS[1:] + ['V18E']:
        arq = os.path.join(SAIDA, f'{e}.md')
        if os.path.exists(arq):
            t = open(arq, encoding='utf-8').read()
            V += [f'## {e}: {S.NOMES[e]}', '', t.split('## Ficha da etapa (para a decisão)')[1].strip(), '']
    open(os.path.join(SAIDA, 'VEREDITOS.md'), 'w', encoding='utf-8').write('\n'.join(V) + '\n')


def sintetico():
    rng = np.random.default_rng(34)
    datas = pd.date_range('2026-01-01', '2026-06-30')
    L = []
    for k in range(30):
        e = rng.gamma(0.6, 8, len(datas))
        L.append(pd.DataFrame({'codigo': str(k), 'data': datas, 'regiao': 'Sul' if k < 15 else 'Norte', 'clima': 'úmido',
                               'altitude': '< 200 m', 'costa': 'interior', 'lat': -25 - k * 0.1, 'lon': -50.0,
                               'e': e, 's': e * 0.8 + rng.normal(0, 1, len(datas)).clip(0)}))
    x = pd.concat(L)
    t = medir(x, True)
    b = t[t.estrato == 'Brasil'].iloc[0]
    assert -25 < b.vies < -5 and {'regiao', 'clima', 'estacao', 'mes'} <= set(t.estrato), t
    assert abs(medir(x.assign(s=x.e), True).query("estrato == 'Brasil'").vies.iloc[0]) < 1e-9
    x2 = x.copy()
    x2.loc[x2.data.dt.day == 3, 'e'] = np.nan
    assert abs(medir(x2.assign(s=x2.e), True).query("estrato == 'Brasil'").vies.iloc[0]) < 1e-9
    pi = por_intensidade(x)
    assert {'< 1 mm', '≥ 50 mm', 'detecção (%)'} <= set(pi.valor), pi
    y = x.copy()
    y.loc[(y.codigo == '0') & (y.data.dt.month == 2), 'e'] = 0.0                  # estação parada em fevereiro
    y.loc[(y.codigo == '1') & (y.data.dt.month == 3), 'e'] = 600.0                # pico absurdo em março
    f = marcar_qualidade(y)
    assert ('0', 2) in f and ('1', 3) in f, f
    a, bb = por_estacao(x, True), por_estacao(x.assign(s=x.e), True)
    d, lo, hi = ic_mudanca(a, bb)
    assert d < 0 and hi < 0, (d, lo, hi)
    assert abs(maior_salto(pd.Series([1.0, 1.0, 1.1])) - 100 * np.log(1.1)) < 1e-9
    reg = np.ones((10, 10), int)
    reg[:, 5:] = 2
    raz = np.where(reg == 1, 1.0, 1.2)
    borda, dentro = degrau_divisas(raz, reg)
    assert borda > 15 and dentro < 1e-9, (borda, dentro)
    vc = pd.DataFrame({'codigo': ['c:1'] * 3, 'data': datas[:3], 'pr_mm': [1.0, 2, 3], 'rs': [10.0, 11, 12], 'u2': [2.0, 2, 2],
                       'et_potencial': [4.0, 4, 4]})
    es = pd.DataFrame({'codigo': ['c:1'] * 3, 'data': datas[:3], 'chuva': [1.5, 2, 3], 'rs': [20.0, 21, 22], 'u2': [1.0, 1, 1],
                       'eto': [5.0, 5, 5]})
    pc = pares_conv(vc, es)
    assert set(pc) == {'pr', 'rs', 'u2', 'eto'}, pc.keys()
    assert list(pc['rs'][0].e) == [20.0, 21, 22] and list(pc['rs'][0].s) == [10.0, 11, 12], pc['rs'][0]
    assert list(pc['u2'][0].e) == [1.0, 1, 1] and list(pc['u2'][0].s) == [2.0, 2, 2]
    assert banda_data('26_01_01_pr_mm') == ('20260101', 'pr_mm')
    assert banda_data('26_12_16_soil_moisture_0_5cm_m3_m3') == ('20261216', 'soil_moisture_0_5cm_m3_m3')
    assert banda_data('20260101_pr_mm') == ('20260101', 'pr_mm') and banda_data('codigo') is None
    assert banda_data('SAB_2025_12_17_pr_mm') == ('20251217', 'pr_mm')
    assert banda_data('SAB_2025_12_31_et_potencial') == ('20251231', 'et_potencial')
    # defasagem: a estação anotada 1 dia antes do SAB tem de sair com +1
    dd = pd.date_range('2026-01-01', periods=300)
    rng = np.random.default_rng(1)
    pr = rng.gamma(0.5, 8, 300)
    vs = pd.DataFrame({'codigo': 'a:1', 'data': dd, 'pr_mm': pr})
    ve = pd.DataFrame({'codigo': 'a:1', 'data': dd - pd.Timedelta(days=1), 'e': pr})
    lag_, j_, _ = escolher_defasagem(vs, ve)
    assert lag_ == 1 and np.allclose(j_.e, j_.pr_mm), lag_
    assert escolher_defasagem(vs, ve, fixa=0)[0] == 0
    if os.path.exists(os.path.join(SAIDA, 'dias.json')):
        assert ultimo_era5() == pd.Timestamp('2026-11-23') and (ENSAIO or meses_completos_era5() == list(range(1, 11)))
    print('✅ teste sintético dos testes da cascata: ok (estratos, intensidade, qualidade, IC, degraus, estação × SAB)', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--vereditos']:
        escrever_vereditos()
        raise SystemExit(0)
    sintetico()
    if os.environ.get('CASCATA_SINTETICO') != '1':
        e = sys.argv[1]
        relatar(e, *medir_etapa(e))
