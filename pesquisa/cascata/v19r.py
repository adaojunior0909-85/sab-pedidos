# V1.9 REVISTA (D35, emenda 12, fixada em 09/12/2026 ~06h20 de Brasília, antes de qualquer dado novo). Pedidos do
# responsável (09/12): "Quero que revise todas as regiões para v1.9 e vamos tratar os dados onde piora de forma
# individual, nem que busquemos dados da Ana, inmet, simepar e demais estações automáticas ou não"; "Incluir todas as
# variáveis ou o máximo possível"; cinco regras de homogeneidade e peso das redes pela colocação tripla: "Pode".
# SÓ LEITURA, menos a etapa SAB_SIM/V19R (feita por sim.py). Passos (fila, nesta ordem):
#   baixar    ANA telemétricas do Brasil, 01/01 a 30/11/2026 (sem Earth Engine) + pluviômetros da ANA do D17 (Release)
#   extrair   E0, V18S e CHIRPS nos pontos de todas as redes (Earth Engine, só leitura; cache em grandes/v19r)
#   analise   regras da emenda 12 → resultados_cascata/V19R_REVISAO.md, V19R_TRATAMENTOS.json, V19R_DADOS.md, V19R_MESES.csv
#   conferir  V19R × V18S em todas as estações, por região e rede, e a guarda do Brasil → V19R_DECISAO.md
#     python pesquisa/cascata/v19r.py <passo>        (V19R_SINTETICO=1 ou passo 'sintetico': só o teste sintético)
import glob
import hashlib
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo'), os.path.join(PESQ, 'chuva'),
          os.path.join(PESQ, 'sab_v2')):
    sys.path.insert(0, p)
import sim as S  # noqa: E402
import v19_trat as VT  # noqa: E402

SAIDA = S.SAIDA
G = os.path.join(RAIZ, 'grandes', 'v19r')
CORTE = pd.Timestamp('2026-11-30')                     # regra 3: corte fixo
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
REPO = 'adaojunior0909-85/sab-pedidos'
CHIRPS = ['UCSB-CHG/CHIRPS/DAILY', 'UCSB-CHG/CHIRPS/V3/DAILY_RNL', 'UCSB-CHG/CHIRPS/V3/DAILY_SAT']
UF_REG = {**{u: 'Norte' for u in 'AC AP AM PA RO RR TO'.split()},
          **{u: 'Nordeste' for u in 'AL BA CE MA PB PE PI RN SE'.split()},
          **{u: 'Centro-Oeste' for u in 'DF GO MT MS'.split()},
          **{u: 'Sudeste' for u in 'ES MG RJ SP'.split()}, **{u: 'Sul' for u in 'PR RS SC'.split()}}
REDES = {'a': 'INMET automáticas', 'c': 'INMET convencionais', 't': 'ANA telemétricas', 'p': 'ANA convencionais (pluviômetros)'}
BANDAS_A = ['pr_mm', 'tmax_C', 'tmin_C', 'RH', 'vpd', 'rs', 'u2', 'et_potencial']
ESTACOES_ANO = {'DJF': (12, 1, 2), 'MAM': (3, 4, 5), 'JJA': (6, 7, 8), 'SON': (9, 10, 11)}
LEITURAS = {'L1': 'máximo de dados', 'L2': 'janela comum (janeiro a junho de 2026)'}
# outras variáveis: nome no SAB (banda), na estação (D37 M1), margem do |viés| (WMO-No. 8, anexo 1.A), aditiva?
OUTRAS = {'tmax': ('tmax_C', 0.2, True), 'tmin': ('tmin_C', 0.2, True), 'ur': ('RH', 3.0, True),
          'rs': ('rs', 5.0, False), 'u2': ('u2', 0.5, False)}
FATOR_V18 = {('rs', 'Norte'): S.FATOR_RS['Norte'], ('u2', 'Nordeste'): S.FATOR_U2['Nordeste']}
ORDEM_TIRAR = ['u2', 'rs', 'ur', 'tmin', 'tmax']        # se vpd/ETo piorarem (emenda 12)
NOME = {'pr': 'precipitação', 'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar',
        'ur': 'umidade relativa do ar', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
        'vpd': 'déficit de pressão de vapor', 'eto': 'evapotranspiração de referência',
        'solo': 'umidade volumétrica do solo 0–5 cm', 'esc': 'escoamento'}
UNID = {'pr': 'mm', 'tmax': '°C', 'tmin': '°C', 'ur': '%', 'rs': 'MJ/m²/dia', 'u2': 'm/s', 'vpd': 'kPa',
        'eto': 'mm/dia', 'solo': 'm³/m³'}


def log(*a):
    print(*a, flush=True)


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


# ================================================================ 1. baixar
def campo(x, k):
    m = re.search(f'<{k}>(.*?)</{k}>', x, re.S)
    return m.group(1).strip() if m else ''


def http(url, tent=4, timeout=180):
    import urllib.request
    for t in range(tent):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return None


def lista_ana():
    arq = os.path.join(G, 'ana_lista.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq, dtype={'codigo': str})
    s = http(f'{API}/ListaEstacoesTelemetricas?statusEstacoes=0&origem=', timeout=600)
    if not s:
        raise RuntimeError('ANA: a lista de estações telemétricas não respondeu')
    L = []
    for x in re.findall(r'<Table[^>]*>(.*?)</Table>', s, re.S):
        try:
            uf = campo(x, 'Municipio-UF').rsplit('-', 1)[-1].strip().upper()
            L.append({'codigo': campo(x, 'CodEstacao'), 'nome': campo(x, 'NomeEstacao'), 'uf': uf,
                      'regiao': UF_REG.get(uf), 'lat': float(campo(x, 'Latitude')), 'lon': float(campo(x, 'Longitude')),
                      'alt': pd.to_numeric(campo(x, 'Altitude'), errors='coerce'), 'origem': campo(x, 'Origem'),
                      'operadora': campo(x, 'Operadora')[:60]})
        except ValueError:
            continue
    e = pd.DataFrame(L).drop_duplicates('codigo')
    e = e[e.regiao.notna() & e.lat.between(-34, 6) & e.lon.between(-74, -28)]
    os.makedirs(G, exist_ok=True)
    e.to_csv(arq, index=False)
    log(f'   ANA: {len(e)} estações telemétricas ativas no Brasil ({e.origem.value_counts().to_dict()})')
    return e


def diario_ana(reg):
    """Mesma regra do D32 (d32_sul_ana.diario): dia com ≥ 22 horas com dado; o resto é falta. Acima de 500 mm vira
    falta na análise (regra 2, igual para todas as redes)."""
    if not reg:
        return {}
    s = pd.Series(reg)
    t = pd.to_datetime(s.index, errors='coerce')
    ok = ~t.isna()
    df = pd.DataFrame({'dia': t[ok].normalize(), 'hora': t[ok].floor('h'), 'v': s.to_numpy()[ok]})
    g = df.groupby('dia')
    soma, horas = g.v.sum(), g.hora.nunique()
    soma = soma[(horas >= 22) & (soma.index <= CORTE) & (soma.index >= pd.Timestamp('2026-01-01'))]
    return {d.strftime('%Y-%m-%d'): round(float(v), 1) for d, v in soma.items()}


def baixar_estacao(cod):
    # o serviço só responde com o código sem os zeros à esquerda (com eles: 'Sem dados'; conferido em 09/12)
    s = http(f'{API}/DadosHidrometeorologicos?codEstacao={int(cod)}&dataInicio=01/01/2026&dataFim=01/12/2026')
    if s is None:
        return None
    reg = {}
    for x in re.findall(r'<DadosHidrometereologicos[^>]*>(.*?)</DadosHidrometereologicos>', s, re.S):
        dh, ch = campo(x, 'DataHora'), campo(x, 'Chuva')
        if dh and ch:
            try:
                reg[dh[:19]] = float(ch)
            except ValueError:
                pass
    return diario_ana(reg)


def baixar_ana():
    e = lista_ana()
    pasta = os.path.join(G, 'ana_t')
    os.makedirs(pasta, exist_ok=True)
    falta = [c for c in e.codigo if not os.path.exists(os.path.join(pasta, f'{c}.json'))]
    log(f'   ANA telemétricas: {len(e) - len(falta)} prontas, {len(falta)} faltam')
    fim, q, ruins, feitos = limite(), queue.Queue(), [0], [0]
    for c in falta:
        q.put(c)
    trava = threading.Lock()

    def trabalhador():                 # 4 fios só para o serviço da ANA (nada do Earth Engine passa por aqui)
        while time.time() < fim and ruins[0] < 40:
            try:
                c = q.get_nowait()
            except queue.Empty:
                return
            d = baixar_estacao(c)
            with trava:
                if d is None:
                    ruins[0] += 1
                    continue
                ruins[0] = 0
                json.dump(d, open(os.path.join(pasta, f'{c}.json'), 'w'))
                feitos[0] += 1
                if feitos[0] % 200 == 0:
                    log(f'   ANA telemétricas: {feitos[0]} de {len(falta)}')
    fios = [threading.Thread(target=trabalhador) for _ in range(4)]
    for f in fios:
        f.start()
    for f in fios:
        f.join()
    if ruins[0] >= 40:
        log('   ANA: 40 estações seguidas sem resposta (serviço fora?); a próxima rodada continua daqui.')
        raise SystemExit(3)
    if not q.empty():
        log('Tempo desta vez acabou; a próxima rodada continua daqui (do artefato).')
        raise SystemExit(3)
    n = sum(1 for f in glob.glob(os.path.join(pasta, '*.json')) if len(json.load(open(f))) > 0)
    log(f'✅ ANA telemétricas: {len(e)} consultadas, {n} com precipitação em 2026')


def d17_postos():
    """Pluviômetros da ANA (D17): os dias de 2026 com status 1 (dado real), da Release pacotes-2026-12-07."""
    arq = os.path.join(G, 'ana_p.csv.gz')
    if os.path.exists(arq):
        return pd.read_csv(arq, dtype={'codigo': str}, parse_dates=['data'])
    pasta = os.path.join(RAIZ, 'grandes', 'd17', 'postos')
    if not glob.glob(os.path.join(pasta, '*.npz')):
        url = subprocess.run(['gh', 'api', f'repos/{REPO}/releases/tags/pacotes-2026-12-07', '--jq',
                              '.assets[]|select(.name|startswith("d17"))|.url'], capture_output=True, text=True).stdout.strip()
        os.makedirs(os.path.join(RAIZ, 'grandes'), exist_ok=True)
        cmd = (f'gh api -H "Accept: application/octet-stream" "{url}" | '
               f'tar xz -C "{os.path.join(RAIZ, "grandes")}" --wildcards "d17/postos/*"')
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        log(f'   D17: Release baixada ({r.returncode}); {len(glob.glob(os.path.join(pasta, "*.npz")))} pluviômetros')
    from datetime import date
    dia0 = date(1961, 1, 1).toordinal()
    i0, i1 = date(2026, 1, 1).toordinal() - dia0, CORTE.toordinal() - dia0
    datas = pd.date_range('2026-01-01', CORTE)
    L = []
    for f in sorted(glob.glob(os.path.join(pasta, '*.npz'))):
        z = np.load(f)
        if len(z['val']) <= i0:
            continue
        v, st = z['val'][i0:i1 + 1], z['st'][i0:i1 + 1]
        ok = (v >= 0) & (st == 1)
        if ok.sum() < 120:
            continue
        L.append(pd.DataFrame({'codigo': os.path.basename(f)[:-4], 'data': datas[:len(v)][ok], 'e': v[ok] / 10.0}))
    x = pd.concat(L, ignore_index=True) if L else pd.DataFrame(columns=['codigo', 'data', 'e'])
    os.makedirs(G, exist_ok=True)
    x.to_csv(arq, index=False)
    log(f'   D17: {x.codigo.nunique()} pluviômetros da ANA com ≥ 120 dias em 2026 (status 1)')
    import shutil
    shutil.rmtree(pasta, ignore_errors=True)            # o artefato da rodada leva só o recorte de 2026
    return x


def baixar():
    baixar_ana()
    d17_postos()


# ================================================================ 2. pontos e extração
def restaurar():
    import artefatos_grandes
    import d13_etapaB as B13
    artefatos_grandes.restaurar({'v19r', 'd23', 'd24', 'd32', 'd33', 'cascata', 'd37_m1',
                                 os.path.relpath(B13.GRANDES, os.path.join(RAIZ, 'grandes')).split('/')[0]},
                                marca=os.path.join(G, '.restaurado'))


def obs_ana_t():
    L = []
    for f in sorted(glob.glob(os.path.join(G, 'ana_t', '*.json'))):
        d = json.load(open(f))
        if d:
            L.append(pd.DataFrame({'codigo': os.path.basename(f)[:-5], 'data': pd.to_datetime(list(d)), 'e': list(d.values())}))
    return pd.concat(L, ignore_index=True) if L else pd.DataFrame(columns=['codigo', 'data', 'e'])


def pontos_r():
    """Todas as redes: a: e c: (as da cascata), t: (ANA telemétricas com dado), p: (pluviômetros da ANA com 2026)."""
    import estratos as X
    import testes as T
    base = T.pontos()
    base = base[base.codigo.str[:2].isin(['a:', 'c:'])][['codigo', 'lat', 'lon', 'alt', 'regiao']]
    lt = lista_ana()
    com = set(obs_ana_t().codigo)
    t = lt[lt.codigo.isin(com)].assign(codigo=lambda d: 't:' + d.codigo)[['codigo', 'lat', 'lon', 'alt', 'regiao']]
    inv = pd.read_csv(os.path.join(PESQ, 'dados', 'd17', 'inventario.csv'), dtype={'codigo': str})
    pp = d17_postos()
    inv = inv[inv.codigo.isin(set(pp.codigo))]
    p = inv.assign(codigo='p:' + inv.codigo, alt=np.nan)[['codigo', 'lat', 'lon', 'alt', 'regiao']]
    out = pd.concat([base, t, p], ignore_index=True).dropna(subset=['lat', 'lon']).drop_duplicates('codigo')
    out = out.sort_values('codigo').reset_index(drop=True)
    e = X.estratos(out.lat, out.lon, out.alt)
    return out.assign(clima=e['clima'])


def meses_ate_corte():
    import testes as T
    ult = min(T.ultimo_era5(), CORTE)
    dm = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return [(2026, m, 1, dm[m - 1] if m < ult.month else ult.day) for m in range(1, ult.month + 1)]


def colecao_chirps(ee):
    for c in CHIRPS:
        try:
            if ee.ImageCollection(c).filterDate('2026-01-01', '2026-12-01').size().getInfo() > 0:
                return c
        except Exception:  # noqa: BLE001
            continue
    return None


def meses_com_imagens(meses, contar):
    """[09/12/2026] Separa os meses (ano, mês, d0, d1) em (com imagens, sem imagens) da coleção. contar(mês) = nº de imagens.
    Motivo: o UCSB-CHG/CHIRPS/DAILY termina em 31/10/2026 (CHIRPS_COBERTURA.md); novembro sem imagens gravava cache vazio e
    derrubava a extração ('extração sem as bandas')."""
    com, sem = [], []
    for m in meses:
        (com if contar(m) > 0 else sem).append(m)
    return com, sem


def limpar_cache_vazio(pasta, m):
    """[09/12/2026] Apaga os arquivos de cache VAZIOS do mês m = (ano, mês, ...) em pasta: sobras de uma rodada em que o mês
    ainda não tinha imagens (o artefato sobe mesmo com a rodada falha). Sem isto, o T.extrair reaproveitava o vazio e o mês,
    já com imagens, saía sem banda. Devolve os nomes apagados."""
    apagados = []
    for f in sorted(glob.glob(os.path.join(pasta, f'*_{m[0]}{m[1]:02d}_*.csv.gz'))):
        try:
            vazio = len(pd.read_csv(f)) == 0
        except pd.errors.EmptyDataError:
            vazio = True
        if vazio:
            os.remove(f)
            apagados.append(os.path.basename(f))
    return apagados


def meses_com_chirps(x):
    """[09/12/2026] Meses (AAAA-MM) em que o peso das redes tem dias pareados com CHIRPS (estação, E0 e CHIRPS)."""
    if 'ch' not in x:
        return []
    y = x.dropna(subset=['e', 's_E0', 'ch'])
    return sorted(y.data.dt.strftime('%Y-%m').unique())


def extrair():
    """E0, V18S (e CHIRPS) nos pontos de todas as redes, mês a mês; retoma do cache."""
    import testes as T
    restaurar()
    ee = S._ee()
    pts = pontos_r()
    os.makedirs(G, exist_ok=True)
    pts.to_csv(os.path.join(G, 'pontos.csv'), index=False)
    log(f'   pontos: {pts.codigo.str[0].value_counts().to_dict()}')
    meses = meses_ate_corte()
    ch = colecao_chirps(ee)
    json.dump({'chirps': ch}, open(os.path.join(G, 'chirps.json'), 'w'))
    log(f'   CHIRPS: {ch or "nenhuma coleção com 2026 (peso 1 para todas as redes, com aviso)"}')
    pr = {g: ['pr_mm'] for g in 'ctp'}
    trab = [('E0', f'{S.SIM}/E0', {'a': BANDAS_A, **pr}), ('V18S', f'{S.SIM}/V18S', {'a': BANDAS_A, **pr})]
    if ch:
        trab.append(('CHIRPS', ch, {g: ['precipitation'] for g in 'actp'}))
    fim = limite()
    for nome, col, grupos in trab:
        ver = T.versao_asset(ee, col) if nome != 'CHIRPS' else 'v1'
        meses_nome = meses
        if nome == 'CHIRPS':                         # [09/12/2026] só os meses em que a coleção tem imagens
            def _n(m, col=col):
                ini = f'{m[0]}-{m[1]:02d}-{m[2]:02d}'
                return ee.ImageCollection(col).filterDate(ini, ee.Date.fromYMD(m[0], m[1], m[3]).advance(1, 'day')).size().getInfo()
            meses_nome, sem = meses_com_imagens(meses, _n)
            for m in meses_nome:                     # cache vazio de rodada anterior não vale para mês com imagens
                ap = limpar_cache_vazio(os.path.join(G, 'ext', nome, ver), m)
                if ap:
                    log(f'   AVISO: cache vazio de {m[0]}-{m[1]:02d} apagado ({len(ap)} arquivos); o mês agora tem imagens do CHIRPS')
            for m in sem:
                log(f'   AVISO: CHIRPS sem imagens em {m[0]}-{m[1]:02d}: mês pulado (o peso das redes usa só os meses com CHIRPS)')
        for m in meses_nome:
            if time.time() > fim:
                log('Tempo desta vez acabou; a próxima rodada continua do cache.')
                raise SystemExit(3)
            T.extrair(ee, col, os.path.join(G, 'ext', nome, ver), pts, grupos, [m])
        log(f'   {nome}: {len(meses_nome)} meses extraídos')
    log('✅ extração pronta')


def ler_ext(nome, grupos):
    import testes as T
    pasta = glob.glob(os.path.join(G, 'ext', nome, '*'))
    if not pasta:
        return None
    pasta = max(pasta, key=os.path.getmtime)
    L = []
    for g in grupos:
        for f in glob.glob(os.path.join(pasta, f'{g}_*.csv.gz')):
            d = pd.read_csv(f, dtype={'data': str})
            if len(d):                                   # [09/12/2026] cache vazio de mês sem imagens não entra
                L.append(d)
    if not L:
        return None
    x = pd.concat(L, ignore_index=True)
    x['data'] = pd.to_datetime(x.data, format='%Y%m%d', errors='coerce')
    x = x.dropna(subset=['data']).pivot_table(index=['codigo', 'data'], columns='banda', values='v').reset_index()
    x.columns.name = None
    return x[x.data <= min(T.ultimo_era5(), CORTE)]


# ================================================================ 3. análise: utilidades puras
def mediana_p(v, w):
    """Mediana ponderada."""
    v, w = np.asarray(v, float), np.asarray(w, float)
    ok = np.isfinite(v) & np.isfinite(w) & (w > 0)
    v, w = v[ok], w[ok]
    if not len(v):
        return np.nan
    o = np.argsort(v)
    c = np.cumsum(w[o])
    return float(v[o][np.searchsorted(c, c[-1] / 2.0)])


def comparar_w(a, b, met, mets=None, semente=VT.SEMENTE, n=VT.N_BOOT):
    """Como v19_trat.comparar, com a mediana ponderada pelo peso da rede (coluna 'w'; sem ela, peso 1)."""
    M = mets or VT.MET
    nome, maior_pior, margem, rel = M[met]
    j = a[[met]].join(b[[met]], lsuffix='_a', rsuffix='_b', how='inner').dropna()
    if len(j) < VT.MIN_EST:
        return {'n': len(j), 'd': np.nan, 'lo': np.nan, 'hi': np.nan, 'pior': False, 'melhor': False, 'empate': True,
                'a': np.nan, 'b': np.nan, 'p': np.nan}
    dif = (j[f'{met}_b'] - j[f'{met}_a']).to_numpy() * (1 if maior_pior else -1)
    w = a['w'].reindex(j.index).fillna(1.0).to_numpy(float) if 'w' in a else np.ones(len(j))
    blk = VT.blocos(a.reindex(j.index))
    ub = np.unique(blk)
    idx = {u: np.flatnonzero(blk == u) for u in ub}
    rng = np.random.default_rng(semente)
    ds = []
    for _ in range(n):
        k = np.concatenate([idx[u] for u in rng.choice(ub, len(ub))])
        ds.append(mediana_p(dif[k], w[k]))
    lo, hi = np.nanpercentile(ds, [2.5, 97.5])
    d = mediana_p(dif, w)
    marg = margem * (abs(mediana_p(j[f'{met}_a'], w)) if rel else 1.0)
    return {'n': len(j), 'd': d, 'lo': float(lo), 'hi': float(hi), 'pior': bool(lo > 0), 'melhor': bool(hi < 0),
            'empate': abs(d) <= abs(marg),
            # [09/12/2026, regra 6b] o valor (mediana ponderada da métrica) antes e depois, para mostrar com a diferença
            'a': float(mediana_p(j[f'{met}_a'], w)), 'b': float(mediana_p(j[f'{met}_b'], w)),
            # [09/12/2026, D37 emenda 4] p bicaudal do bootstrap: 2 × menor fração de um lado do zero, +1 em cima e embaixo
            'p': p_bicaudal(ds)}


def p_bicaudal(ds):
    ds = np.asarray(ds, float)
    ds = ds[np.isfinite(ds)]
    if not len(ds):
        return np.nan
    return float(min(1.0, 2 * (min((ds <= 0).sum(), (ds >= 0).sum()) + 1) / (len(ds) + 1)))


def holm(p):
    """p ajustado por Holm (1979), igual ao d37_aprovacao.holm."""
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    if not len(ok):
        return out
    o = ok[np.argsort(p[ok])]
    m = len(o)
    adj = np.maximum.accumulate([(m - i) * p[j] for i, j in enumerate(o)])
    out[o] = np.minimum(adj, 1.0)
    return out


# [09/12/2026] nomes das métricas no D38 (margens e classes de pesquisa/sab_v2/d38.py) e unidade de cada uma
D38_NOME = {('pr', 'abs_vies'): '|viés| %', ('pr', 'mae'): 'MAE', ('esc', 'abs_vies'): '|viés| %',
            ('solo', 'abs_vies'): '|viés| (unidade)', ('solo', 'ubrmse'): 'ubRMSE', ('solo', 'mae'): 'MAE', ('solo', 'r'): 'r'}
UNID_CONF = {('pr', 'abs_vies'): '%', ('pr', 'mae'): 'mm/dia', ('esc', 'abs_vies'): '%', ('solo', 'abs_vies'): 'm³/m³',
             ('solo', 'ubrmse'): 'm³/m³', ('solo', 'mae'): 'm³/m³', ('solo', 'r'): ''}


def linha_conf(leit, reg, rede, var, met, c, maior_pior):
    """Uma linha da conferência com a mudança bruta (V19R − V1.8) e o IC, a partir do resultado do comparar_w (+ = pior)."""
    if maior_pior:
        mud, lo, hi = c['d'], c['lo'], c['hi']
    else:
        mud, lo, hi = -c['d'], -c['hi'], -c['lo']
    return {'leitura': leit, 'regiao': reg, 'rede': rede, 'var': var, 'met': met, 'metrica': D38_NOME[(var, met)],
            'unidade': UNID_CONF[(var, met)], 'n': c['n'], 'v18': c['a'], 'v19r': c['b'], 'mud': mud, 'lo': lo, 'hi': hi,
            'p': c['p']}


def classificar_conf(L):
    """[09/12/2026] Classes do D38 (§1.1) na conferência: Holm por leitura × rede × métrica sobre os estratos (Brasil e
    regiões), como a emenda 4 do D37; a classe sai do d38.classificar (melhora e veto exigem p de Holm < 0,05)."""
    import d38
    t = pd.DataFrame(L)
    if not len(t):
        return t.assign(p_holm=[], classe=[])
    t['p_holm'] = np.nan
    for _, g in t.groupby(['leitura', 'rede', 'metrica'], sort=False):
        t.loc[g.index, 'p_holm'] = holm(g.p.to_numpy())
    t['classe'] = [d38.classificar(r.metrica, r.v18, r.mud, r.lo, r.hi, r.n, 1.0,
                                   r.p_holm if np.isfinite(r.p_holm) else 1.0) for r in t.itertuples()]
    return t


def guarda_volta(t, redes_guarda):
    """Guarda do Brasil: as redes da guarda não inferiores pelo D38 (melhora ou nao_inferior em todas as linhas do Brasil).
    Volta à V1.8: região com veto (D38 §1.1 item 4) em alguma rede ou variável."""
    g = t[(t.regiao == 'Brasil') & t.rede.isin(redes_guarda)] if len(t) else t
    guarda_ok = bool(len(g)) and bool(g.classe.isin(['melhora', 'nao_inferior']).all())
    volta = set(t[(t.regiao != 'Brasil') & (t.rede != 'todas') & (t.classe == 'veto')].regiao) if len(t) else set()
    return guarda_ok, volta


def colocacao_tripla(x, y, z):
    """R² de x com a verdade (McColl et al., 2014): Qxy·Qxz / (Qxx·Qyz)."""
    q = np.cov(np.vstack([x, y, z]))
    if q[1, 2] <= 0 or q[0, 0] <= 0:
        return np.nan
    return float(q[0, 1] * q[0, 2] / (q[0, 0] * q[1, 2]))


def pesos_tc(x):
    """x: pares da precipitação (rede, regiao, e, s_E0, ch). Peso = R²/(1 − R²), R² limitado a 0,05–0,95; sem trio
    suficiente (< 1.000 dias) ou sem CHIRPS: 1."""
    P, info = {}, []
    for (rede, reg), h in x.groupby(['rede', 'regiao']):
        h = h.dropna(subset=['e', 's_E0', 'ch']) if 'ch' in h else h.iloc[0:0]
        if len(h) < 1000:
            P[(rede, reg)] = 1.0
            info.append({'rede': rede, 'regiao': reg, 'dias': len(h), 'R2': np.nan, 'peso': 1.0, 'nota': 'sem trio: peso 1'})
            continue
        r2 = colocacao_tripla(h.e.to_numpy(float), h.s_E0.to_numpy(float), h.ch.to_numpy(float))
        r2c = float(np.clip(r2 if np.isfinite(r2) else 0.5, 0.05, 0.95))
        P[(rede, reg)] = r2c / (1 - r2c)
        info.append({'rede': rede, 'regiao': reg, 'dias': len(h), 'R2': r2, 'peso': P[(rede, reg)], 'nota': ''})
    return P, pd.DataFrame(info)


def sha_rede(x, rede):
    y = x[x.rede == rede][['codigo', 'data', 'e']].sort_values(['codigo', 'data'])
    b = y.to_csv(index=False, float_format='%.2f').encode()
    return hashlib.sha256(b).hexdigest(), len(y), y.codigo.nunique()


# ---------------------------------------------------------------- candidatos da precipitação (puros)
MUS_PR = (0.75, 0.5, 0.25, 0.0)


def cands_pr(h_esc):
    """Candidatos fixados na emenda 12, na ordem da lista (desempate pelo mais simples)."""
    w = h_esc.w.to_numpy(float)
    se = np.nansum(w * h_esc.s_E0.to_numpy(float))
    c = float(np.nansum(w * h_esc.e.to_numpy(float)) / se) if se > 0 else 1.0
    t, k = VT.garoa_param(h_esc, col='s_V18S')
    L = [('V1.8', ('v18', None))] + [(f'μ = {m:g} no fator da V1.8', ('mu', m)) for m in MUS_PR]
    L += [(f'escala linear c = {c:.3f}', ('c', c)), (f'metade da escala, √c = {np.sqrt(c):.3f}', ('c', float(np.sqrt(c)))),
          (f'garoa (t = {t:g} mm, k = {k:.3f})', ('garoa', (t, k)))]
    return L


def serie_pr(h, param):
    tipo, p = param
    if tipo == 'v18':
        return h.s_V18S.to_numpy(float)
    if tipo == 'mu':
        return VT.aplicar_mu(h, p, col_base='s_E0', col_alvo='s_V18S')
    if tipo == 'c':
        return h.s_E0.to_numpy(float) * p
    return VT.aplicar_garoa(h, *p, col='s_V18S')


# ---------------------------------------------------------------- outras variáveis (puras)
def met_outras(var):
    """Métricas e margens das outras variáveis (|viés| pela OMM; MAE, RMSE 2%; r 0,02; KGE e NSE 0,05)."""
    marg = OUTRAS[var][1] if var in OUTRAS else 0.0
    return {'abs_vies': (f'|viés| ({UNID.get(var, "")}; % na radiação)', True, marg, False),
            'mae': ('MAE diário', True, 0.02, True), 'rmse': ('RMSE diário', True, 0.02, True),
            'ubrmse': ('ubRMSE diário', True, 0.02, True), 'r': ('r diário', False, 0.02, False),
            'kge': ('KGE diário', False, 0.05, False), 'nse': ('NSE diário', False, 0.05, False)}


def tabela_outras(x, col, var, w=None):
    """Uma linha por estação (≥ 6 meses válidos pela regra 2): viés (média; % na radiação e no vento), métricas diárias."""
    x = x.dropna(subset=['e', col])
    val = VT.meses_validos(x)
    L = []
    for c, h in x.groupby('codigo'):
        mes = h.data.dt.to_period('M')
        ok = np.array([(c, p) in val for p in mes])
        if len({p for p, o in zip(mes, ok) if o}) < VT.MIN_MESES:
            continue
        h = h[ok]
        o, s = h.e.to_numpy(float), h[col].to_numpy(float)
        d = s - o
        vies = float(100 * (s.sum() / o.sum() - 1)) if var in ('rs',) and o.sum() > 0 else float(d.mean())
        kge, r = VT._kge(o, s)
        L.append({'codigo': c, 'vies': vies, 'abs_vies': abs(vies), 'mae': float(np.abs(d).mean()),
                  'rmse': float(np.sqrt((d ** 2).mean())), 'ubrmse': float(np.sqrt(max((d ** 2).mean() - d.mean() ** 2, 0))),
                  'r': r, 'kge': kge, 'nse': VT._nse(o, s)})
    if not L:
        return pd.DataFrame()
    t = pd.DataFrame(L).set_index('codigo')
    attrs = [a for a in ('regiao', 'clima', 'lat', 'lon', 'rede', 'w') if a in x]
    return t.join(x.drop_duplicates('codigo').set_index('codigo')[attrs])


def cands_outras(var, reg, h_esc):
    ad = OUTRAS[var][2]
    if ad:
        d = float((h_esc.e - h_esc.s).mean())
        L = [('V1.8', ('add', 0.0)), (f'metade da escala ({d / 2:+.3f})', ('add', d / 2)), (f'escala linear ({d:+.3f})', ('add', d))]
    else:
        f = float(h_esc.e.sum() / h_esc.s.sum()) if h_esc.s.sum() > 0 else 1.0
        L = [('V1.8', ('mult', 1.0)), (f'metade da escala (× {1 + (f - 1) / 2:.3f})', ('mult', 1 + (f - 1) / 2)),
             (f'escala linear (× {f:.3f})', ('mult', f))]
    F = FATOR_V18.get((var, reg))
    if F:
        for mu in (0.5, 0.0):
            L.append((f'fator da V1.8 encolhido (μ = {mu:g}: × {F ** (mu - 1):.3f})', ('mult', F ** (mu - 1))))
    return L


def aplicar_outras(s, param, var):
    tipo, p = param
    s = np.asarray(s, float)
    out = s + p if tipo == 'add' else s * p
    if var == 'ur':
        out = np.clip(out, 1, 100)
    elif var in ('rs', 'u2'):
        out = np.maximum(out, 0)
    return out


def es(T):
    return 0.6108 * np.exp(17.625 * T / (T + 243.04))


def vpd_fao(tmax, tmin, ur):
    e = (es(tmax) + es(tmin)) / 2
    return np.maximum(e - e * ur / 100, 0)


def eto_fao(tmax, tmin, ur, u2, rs, doy, lat_graus, z):
    """FAO-56 Penman-Monteith diária, a mesma conta de sim.eto_pm (motor V1.8)."""
    lat = np.radians(lat_graus)
    pa = 101.3 * ((293 - 0.0065 * z) / 293) ** 5.26
    gam = 0.000665 * pa
    tm = (tmax + tmin) / 2
    e_s = (es(tmax) + es(tmin)) / 2
    ea = e_s * ur / 100
    vpd = np.maximum(e_s - ea, 0)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    ds = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(lat) * np.tan(ds), -1, 1))
    ra = (24 * 60 / np.pi) * 0.0820 * dr * (ws * np.sin(lat) * np.sin(ds) + np.cos(lat) * np.cos(ds) * np.sin(ws))
    rso = (0.75 + 2e-5 * z) * ra
    rnl = 4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * np.sqrt(np.maximum(ea, 0))) \
        * (1.35 * np.clip(rs / np.where(rso > 0, rso, np.nan), 0, 1) - 0.35)
    rn = 0.77 * rs - np.maximum(rnl, 0)
    dp = 4283.58 * es(tm) / (tm + 243.04) ** 2
    num = 0.408 * dp * rn + gam * (900 / (tm + 273)) * u2 * vpd
    return np.maximum(num / (dp + gam * (1 + 0.34 * u2)), 0)


# ---------------------------------------------------------------- escolha e conferência de uma célula (as duas leituras)
def metades(t):
    """Duas metades por blocos de 2°: cada bloco vai para uma metade pelo SHA-256 de 'semente_bloco' (a mesma metade em
    todas as variáveis e nas duas leituras, qualquer que seja o conjunto de estações). Devolve (escolha, conferência)."""
    blk = VT.blocos(t)
    lado = {u: int(hashlib.sha256(f'{VT.SEMENTE}_{u}'.encode()).hexdigest(), 16) % 2 for u in set(blk)}
    esc = [c for c, b in zip(t.index, blk) if lado[b] == 0]
    con = [c for c, b in zip(t.index, blk) if lado[b] == 1]
    return esc, con


def decidir_celula(h, cands_de, serie_de, tab_de, mets, principal, leitura):
    """h: pares da célula numa leitura (com 'w'). Devolve (nome escolhido, parâmetro, entra?, motivo)."""
    t0 = tab_de(h.assign(s_c=serie_de(h, cands_de(h)[0][1])), 's_c')
    if len(t0) < 2 * VT.MIN_EST:
        return None, None, False, f'{leitura}: {len(t0)} estações (menos de {2 * VT.MIN_EST})', -1
    esc, con = metades(t0)
    if min(len(esc), len(con)) < VT.MIN_EST:
        return None, None, False, f'{leitura}: menos de {VT.MIN_EST} estações em cada metade ({len(esc)} e {len(con)})', -1
    he = h[h.codigo.isin(esc)]
    cands = cands_de(he)
    tabs = {n: tab_de(h.assign(s_c=serie_de(h, p)), 's_c') for n, p in cands}
    ref = tabs[cands[0][0]]
    ok = []
    for n, _ in cands:
        te = tabs[n].reindex(esc).dropna(how='all')
        if n != cands[0][0] and any(comparar_w(ref.reindex(esc), te, m, mets)['pior'] for m in mets if m != principal and m in te):
            continue
        ok.append((n, mediana_p(te[principal], te.w if 'w' in te else np.ones(len(te)))))
    melhor = min(v for _, v in ok)
    marg = mets[principal][2] * (abs(melhor) if mets[principal][3] else 1.0)
    nome = next(n for n, v in ok if v - melhor <= marg)
    param = dict(cands)[nome]
    k = [n for n, _ in cands].index(nome)
    if k == 0:
        return nome, param, False, f'{leitura}: a V1.8 é a melhor na escolha', 0
    tc, rc = tabs[nome].reindex(con).dropna(how='all'), ref.reindex(con).dropna(how='all')
    falhas = []
    c = comparar_w(rc, tc, principal, mets)
    if not c['melhor']:
        falhas.append(f'{mets[principal][0]} não melhora ({c["d"]:+.3f}; IC {c["lo"]:+.3f} a {c["hi"]:+.3f})')
    for m in mets:
        if m in tc and m != principal and comparar_w(rc, tc, m, mets)['pior']:
            falhas.append(f'{mets[m][0]} piora')
    if 'rede' in tc:
        for rede, g in tc.groupby('rede'):
            if len(g) >= VT.MIN_EST:
                for m in ('abs_vies', 'mae'):
                    if m in g and comparar_w(rc.reindex(g.index), g, m, mets)['pior']:
                        falhas.append(f'{REDES.get(rede, rede)}: {mets[m][0]} piora')
    return nome, param, not falhas, f'{leitura}: ' + ('; '.join(falhas) if falhas else 'passa (a, b, c)'), k


def duas_leituras(h, *args):
    """Regra 4: só entra se L1 e L2 aprovarem o mesmo candidato (o parâmetro é o da L1, máximo de dados)."""
    r1 = decidir_celula(h, *args, 'L1')
    r2 = decidir_celula(h[h.data.dt.month <= 6], *args, 'L2')
    entra = bool(r1[2] and r2[2] and r1[4] == r2[4])          # o mesmo candidato da lista (posição)
    motivo = f'{r1[3]} | {r2[3]}'
    if r1[2] and r2[2] and not entra:
        motivo += ' | as leituras escolheram candidatos diferentes: tratamento individual com aviso'
    return {'escolhido_L1': r1[0], 'escolhido_L2': r2[0], 'param': r1[1], 'entra': entra, 'motivo': motivo}


# ================================================================ 3. análise
def pares_pr():
    """Precipitação de todas as redes com E0, V18S e CHIRPS, regras 1 a 3."""
    import d23_validacao_diaria as D
    import testes as T
    pts = pd.read_csv(os.path.join(G, 'pontos.csv'))
    e0, v18 = ler_ext('E0', 'actp'), ler_ext('V18S', 'actp')
    ch = ler_ext('CHIRPS', 'actp')
    sab = e0[['codigo', 'data', 'pr_mm']].merge(v18[['codigo', 'data', 'pr_mm']].rename(columns={'pr_mm': 's_V18S'}),
                                                on=['codigo', 'data'])
    if ch is not None:
        sab = sab.merge(ch[['codigo', 'data', 'precipitation']].rename(columns={'precipitation': 'ch'}), on=['codigo', 'data'], how='left')
    obs = {}
    _, est = D.estacoes_diario()
    obs['c'] = est[est.data.dt.year == 2026].assign(codigo='c:' + est.codigo.astype(str))[['codigo', 'data', 'chuva']] \
        .rename(columns={'chuva': 'e'})
    au = pd.read_csv(os.path.join(RAIZ, 'grandes', 'd24', 'estacoes', '2026.csv.gz'), dtype={'codigo': str}, parse_dates=['data'])
    obs['a'] = au.assign(codigo='a:' + au.codigo).rename(columns={'chuva': 'e'})[['codigo', 'data', 'e']]
    t = obs_ana_t()
    obs['t'] = t.assign(codigo='t:' + t.codigo)
    p = d17_postos()
    obs['p'] = p.assign(codigo='p:' + p.codigo)
    partes, lags = [], {}
    for rede, o in obs.items():
        o = o[(o.data <= CORTE) & o.e.notna()]
        o = o.assign(e=o.e.where(o.e <= 500))                  # regra 2: > 500 mm vira falta
        lag, j, cor = T.escolher_defasagem(sab[sab.codigo.str.startswith(rede + ':')], o.dropna(subset=['e']))
        lags[rede] = (lag, cor)
        partes.append(j.assign(rede=rede))
        log(f'   {REDES[rede]}: estação D ↔ SAB D{lag:+d} (correlação mediana {cor})')
    x = pd.concat(partes, ignore_index=True).rename(columns={'pr_mm': 's_E0'}).dropna(subset=['e', 's_E0', 's_V18S'])
    x = x.merge(pts[['codigo', 'lat', 'lon', 'regiao', 'clima']], on='codigo', how='left').dropna(subset=['regiao'])
    flag = T.marcar_qualidade(x)                               # regra 2: o mesmo controle, todas as redes juntas
    x = x[[(c, d.month) not in flag for c, d in zip(x.codigo, x.data)]]
    reprov = set(pd.read_csv(os.path.join(PESQ, 'resultados_d38', 'qc_estacoes_reprovadas.csv')).codigo.astype(str))
    x = x[~x.codigo.isin(reprov)].reset_index(drop=True)
    return x, lags, len(flag)


def tab_pr(h, col):
    t = VT.tabela(h, col, True, False)
    if len(t):
        t = t.join(h.drop_duplicates('codigo').set_index('codigo')[['rede', 'w']])
    return t


def analisar_pr(x):
    dec = []
    for (reg, cli), h in x.groupby(['regiao', 'clima']):
        r = duas_leituras(h, cands_pr, serie_pr, tab_pr, {m: VT.MET[m] for m in VT.MET_PR}, 'abs_vies')
        dec.append({'var': 'pr', 'regiao': reg, 'clima': cli, 'estacoes': h.codigo.nunique(), **r})
        log(f"   precipitação · {reg} · {cli}: {'entra ' + str(r['escolhido_L1']) if r['entra'] else 'fica a V1.8'}")
    return dec


def pares_outras():
    """Automáticas (D37 M1, todas as variáveis) × V18S, e as convencionais na radiação e no vento (cascata)."""
    import d37_m1 as M
    pts = pd.read_csv(os.path.join(G, 'pontos.csv'))
    v18 = ler_ext('V18S', 'a')
    f = os.path.join(M.GRANDES, 'estacoes', '2026.csv.gz')
    est = pd.read_csv(f, dtype={'codigo': str}, parse_dates=['data'])
    est, _ = M.qc(est)
    est = est.assign(codigo='a:' + est.codigo)
    est = est[est.data <= CORTE]
    ren = {b: f'{v}_s' for v, (b, _, _) in OUTRAS.items()}
    ren.update({'vpd': 'vpd_s', 'et_potencial': 'eto_s'})
    d = est.rename(columns={v: f'{v}_e' for v in list(OUTRAS) + ['vpd', 'eto']}).merge(
        v18.rename(columns=ren), on=['codigo', 'data']).sort_values(['codigo', 'data']).reset_index(drop=True)
    for v in list(OUTRAS) + ['vpd', 'eto']:                    # regra 2: deslocamento do dia por variável (como o D37)
        lag, _ = M.melhor_desloc(d[['codigo', 'data', f'{v}_e', f'{v}_s']], v)
        if lag:
            d[f'{v}_s'] = d.groupby('codigo')[f'{v}_s'].shift(-lag)
    d = d.merge(pts[['codigo', 'lat', 'lon', 'alt', 'regiao', 'clima']], on='codigo', how='left').dropna(subset=['regiao'])
    reprov = set(pd.read_csv(os.path.join(PESQ, 'resultados_d38', 'qc_estacoes_reprovadas.csv')).codigo.astype(str))
    d = d[~d.codigo.isin(reprov)].reset_index(drop=True)
    d['z'] = d.alt.fillna(0)
    return d


def analisar_outras(d, conv=None):
    dec = []
    for var, (banda, _, _) in OUTRAS.items():
        mets = met_outras(var)
        x = d[['codigo', 'data', 'regiao', 'clima', 'lat', 'lon', f'{var}_e', f'{var}_s']].rename(
            columns={f'{var}_e': 'e', f'{var}_s': 's'}).dropna(subset=['e', 's']).assign(rede='a', w=1.0)
        if conv is not None and var in conv:
            x = pd.concat([x, conv[var].assign(rede='c', w=1.0)], ignore_index=True)
        for (reg, cli), h in x.groupby(['regiao', 'clima']):
            r = duas_leituras(h, lambda he, v=var, rg=reg: cands_outras(v, rg, he),
                              lambda hh, p, v=var: aplicar_outras(hh.s, p, v),
                              lambda hh, col, v=var: tabela_outras(hh, col, v), mets, 'mae')
            dec.append({'var': var, 'regiao': reg, 'clima': cli, 'estacoes': h.codigo.nunique(), **r})
        log(f"   {NOME[var]}: {sum(1 for q in dec if q['var'] == var and q['entra'])} células entram")
    return dec


def derivadas(d, mud=None):
    g = {v: (mud[v] if mud and v in mud else d[f'{v}_s'].to_numpy(float)) for v in OUTRAS}
    vpd = vpd_fao(g['tmax'], g['tmin'], g['ur'])
    eto = eto_fao(g['tmax'], g['tmin'], g['ur'], g['u2'], g['rs'], d.data.dt.dayofyear.to_numpy(),
                  d.lat.to_numpy(float), d.z.to_numpy(float))
    return vpd, eto


def conferir_derivadas(d, dec):
    """(b) déficit de pressão de vapor e ETo refeitos com as correções aceitas da célula não podem piorar (metade de
    conferência, as duas leituras); se piorarem, tira na ordem vento, radiação, umidade, mínima, máxima."""
    for (reg, cli), h in d.groupby(['regiao', 'clima']):
        aceitas = {q['var']: q for q in dec if q['regiao'] == reg and q['clima'] == cli and q['entra'] and q['var'] in OUTRAS}
        if not aceitas:
            continue
        h = h.reset_index(drop=True)
        t0 = tabela_outras(h.rename(columns={'tmax_e': 'e', 'tmax_s': 's'}).assign(w=1.0), 's', 'tmax')
        _, con = metades(t0) if len(t0) else ([], list(h.codigo.unique()))
        for _ in range(len(ORDEM_TIRAR) + 1):
            mud = {v: aplicar_outras(h[f'{v}_s'], q['param'], v) for v, q in aceitas.items()}
            vb, eb = derivadas(h)
            vc, ec = derivadas(h, mud)
            piora = []
            for leit, sel in (('L1', np.ones(len(h), bool)), ('L2', (h.data.dt.month <= 6).to_numpy())):
                for dv, base, cand in (('vpd', vb, vc), ('eto', eb, ec)):
                    if f'{dv}_e' not in h:
                        continue
                    xb = h[['codigo', 'data', 'regiao', 'clima', 'lat', 'lon']].assign(e=h[f'{dv}_e'], s=base, s_c=cand)[sel]
                    xb = xb[xb.codigo.isin(con)]
                    ta, tb = tabela_outras(xb, 's', dv), tabela_outras(xb, 's_c', dv)
                    for m in ('mae', 'abs_vies', 'r'):
                        if m in tb and comparar_w(ta, tb, m, met_outras(dv))['pior']:
                            piora.append(f'{NOME[dv]} {m} ({leit})')
            if not piora:
                break
            tirar = next(v for v in ORDEM_TIRAR if v in aceitas)
            q = aceitas.pop(tirar)
            q['entra'] = False
            q['motivo'] += f" | sai: {', '.join(sorted(set(piora)))} piora com ela"
            if not aceitas:
                break
    return dec


def texto_solo(leit, c, pi=()):
    """[09/12/2026, regra 6b] Uma leitura da umidade do solo no relatório: valor antes → depois e a diferença, sempre com a unidade
    (m³/m³), mais o IC de 95%. O p de Holm não é calculado nesta análise (a regra da emenda 12 usa o IC de 95% por blocos de
    2° e a margem), por isso o texto diz isso em vez de inventar um número."""
    u = 'm³/m³'
    return (f"{leit}: MAE {c['a']:.4f} → {c['b']:.4f} {u} (diferença mediana por ponto {c['d']:+.4f} {u}; IC 95% {c['lo']:+.4f} a {c['hi']:+.4f} {u}; "
            f"{c['n']} pontos; p de Holm: não calculado nesta análise)" + (f"; piora {', '.join(pi)}" if pi else ''))


def analisar_solo(P18):
    """U0b fora do Norte e do clima muito úmido, conferido no SMAP L3 de 2026 (independente), nas duas leituras.
    Mês válido do SMAP: ≥ 8 passagens (regra do satélite, testes.py desde 02/12; o SMAP não passa todo dia)."""
    import d35_emenda6_local as E6
    t = E6.carregar_u()
    p = t.drop_duplicates('ponto')[['ponto', 'regiao']]
    esc_p = dict(zip(p.ponto, E6.dividir(p.regiao.to_numpy())))
    cal = t[t.ponto.map(esc_p) & t.ano.isin([2024, 2025])].assign(U0=lambda x: x.sm5)
    b = E6.vies_regiao_mes(cal, 'U0')
    u0b = {f'{rg}|{int(ms)}': float(v) for (rg, ms), v in b.items()}
    if ('smap', 'solo') not in P18:
        return u0b, [{'var': 'solo', 'regiao': '—', 'clima': '—', 'entra': False, 'motivo': 'sem pares do SMAP de 2026'}], None
    x = P18[('smap', 'solo')][0].dropna(subset=['e', 's'])
    x = x[x.data <= CORTE]
    x['s_c'] = np.clip(x.s - [u0b.get(f'{r}|{m}', 0.0) for r, m in zip(x.regiao, x.data.dt.month)], 0.02,
                       x.porosidade.fillna(1.0) if 'porosidade' in x else 1.0)
    dec = []
    for reg, h in x.groupby('regiao'):
        if reg == 'Norte':
            dec.append({'var': 'solo', 'regiao': reg, 'clima': 'todos', 'entra': False, 'motivo': 'veto do D38 (r): fica'})
            continue
        h = h[h.clima != 'muito úmido']
        res = []
        for leit, hh in (('L1', h), ('L2', h[h.data.dt.month <= 6])):
            ta, tb = solo_tab(hh, 's'), solo_tab(hh, 's_c')
            mets = met_outras('solo')
            c = comparar_w(ta, tb, 'mae', mets)
            pi = [m for m in ('abs_vies', 'ubrmse', 'r') if m in tb and comparar_w(ta, tb, m, mets)['pior']]
            res.append((c['melhor'] and not pi, texto_solo(leit, c, pi)))
        dec.append({'var': 'solo', 'regiao': reg, 'clima': 'menos o muito úmido', 'entra': all(r for r, _ in res),
                    'param': ('u0b', reg), 'motivo': ' | '.join(m for _, m in res)})
    return u0b, dec, x


def por_mes_solo(xs, dec):
    """[09/12/2026] Regra 5 da emenda 12 para a umidade do solo: cada célula tratada mês a mês e por estação do ano
    (média do SMAP, da V1.8 e da tratada, viés e MAE em m³/m³; só leitura, não decide)."""
    L = []
    if xs is None:
        return pd.DataFrame(L)
    for q in dec:
        if not q['entra'] or q['var'] != 'solo':
            continue
        h = xs[(xs.regiao == q['regiao']) & (xs.clima != 'muito úmido')]
        grupos = [(f'{m:02d}', h.data.dt.month == m) for m in sorted(h.data.dt.month.unique())]
        grupos += [(k, h.data.dt.month.isin(v)) for k, v in ESTACOES_ANO.items()]
        for nome, sel in grupos:
            g = h[sel]
            if not len(g):
                continue
            L.append({'variavel': 'umidade volumétrica do solo 0–5 cm', 'unidade': 'm³/m³', 'regiao': q['regiao'],
                      'clima': q['clima'], 'periodo': nome, 'pontos': g.codigo.nunique(), 'smap': g.e.mean(),
                      'v18': g.s.mean(), 'trat': g.s_c.mean(), 'v18_vies': g.s.mean() - g.e.mean(),
                      'trat_vies': g.s_c.mean() - g.e.mean(), 'v18_mae': float(np.abs(g.s - g.e).mean()),
                      'trat_mae': float(np.abs(g.s_c - g.e).mean())})
    return pd.DataFrame(L)


COLS_MESES = ['variavel', 'unidade', 'regiao', 'clima', 'periodo', 'estacoes', 'pontos', 'estacao_mm', 'v18_mm', 'trat_mm',
              'v18_vies_pct', 'trat_vies_pct', 'smap', 'v18', 'trat', 'v18_vies', 'trat_vies', 'v18_mae', 'trat_mae']


def juntar_meses(mpr, msolo):
    """Uma tabela só (V19R_MESES.csv), com cabeçalho mesmo vazia."""
    partes = [d for d in (mpr.assign(variavel='precipitação', unidade='mm') if len(mpr) else mpr, msolo) if len(d)]
    return pd.concat(partes, ignore_index=True).reindex(columns=COLS_MESES) if partes else pd.DataFrame(columns=COLS_MESES)


def solo_tab(x, col):
    L = []
    for c, h in x.groupby('codigo'):
        mes = h.data.dt.to_period('M')
        n = mes.value_counts()
        h = h[mes.isin(n[n >= 8].index)]
        if h.data.dt.to_period('M').nunique() < VT.MIN_MESES:
            continue
        o, s = h.e.to_numpy(float), h[col].to_numpy(float)
        d = s - o
        L.append({'codigo': c, 'abs_vies': abs(float(d.mean())), 'mae': float(np.abs(d).mean()),
                  'ubrmse': float(np.sqrt(max((d ** 2).mean() - d.mean() ** 2, 0))), 'r': VT._kge(o, s)[1]})
    t = pd.DataFrame(L).set_index('codigo') if L else pd.DataFrame()
    return t.join(x.drop_duplicates('codigo').set_index('codigo')[['lat', 'lon']]) if len(t) else t


def por_mes(x, dec):
    """Regra 5: cada célula da precipitação tratada, mês a mês e por estação do ano (V1.8 × tratamento; só leitura)."""
    L = []
    for q in dec:
        if not q['entra'] or q['var'] != 'pr':
            continue
        h = x[(x.regiao == q['regiao']) & (x.clima == q['clima'])].copy()
        h['s_c'] = serie_pr(h, q['param'])
        grupos = [(f'{m:02d}', h.data.dt.month == m) for m in sorted(h.data.dt.month.unique())]
        grupos += [(k, h.data.dt.month.isin(v)) for k, v in ESTACOES_ANO.items()]
        for nome, sel in grupos:
            g = h[sel]
            if not len(g):
                continue
            e, a, b = g.e.sum(), g.s_V18S.sum(), g.s_c.sum()
            L.append({'regiao': q['regiao'], 'clima': q['clima'], 'periodo': nome, 'estacoes': g.codigo.nunique(),
                      'estacao_mm': e, 'v18_mm': a, 'trat_mm': b, 'v18_vies_pct': 100 * (a / e - 1) if e else np.nan,
                      'trat_vies_pct': 100 * (b / e - 1) if e else np.nan,
                      'v18_mae': float(np.abs(g.s_V18S - g.e).mean()), 'trat_mae': float(np.abs(g.s_c - g.e).mean())})
    return pd.DataFrame(L)


def analise():
    import testes as T
    restaurar()
    x, lags, n_flag = pares_pr()
    P, tc = pesos_tc(x)
    x['w'] = [P.get((r, g), 1.0) for r, g in zip(x.rede, x.regiao)]
    dados = [(REDES[r], *sha_rede(x, r)) for r in REDES]
    dec = analisar_pr(x)
    d = pares_outras()
    conv = {}
    try:
        P18 = {}
        T.medir_etapa('V18S', P18)
        for v in ('rs', 'u2'):
            if ('conv', v) in P18:
                cx = P18[('conv', v)][0].dropna(subset=['e', 's'])
                conv[v] = cx[cx.data <= CORTE][['codigo', 'data', 'regiao', 'clima', 'lat', 'lon', 'e', 's']]
    except Exception as e:  # noqa: BLE001
        log('   convencionais (radiação, vento) e SMAP: não deu', str(e)[:200])
        P18 = {}
    dec += conferir_derivadas(d, analisar_outras(d, conv))
    u0b, dsolo, xs = analisar_solo(P18)
    dec += dsolo
    meses = por_mes(x, dec)
    msolo = por_mes_solo(xs, dec)
    juntar_meses(meses, msolo).to_csv(os.path.join(SAIDA, 'V19R_MESES.csv'), index=False)
    tc.to_csv(os.path.join(SAIDA, 'V19R_PESOS.csv'), index=False)
    escrever(x, d, dec, u0b, lags, n_flag, tc, dados, meses, msolo)
    return 0


def escrever(x, d, dec, u0b, lags, n_flag, tc, dados, meses, msolo=None):
    ch = json.load(open(os.path.join(G, 'chirps.json'))).get('chirps') if os.path.exists(os.path.join(G, 'chirps.json')) else None
    L = [f'# V1.9 revista: todas as regiões e variáveis, máximo de dados (D35, emenda 12; {VT.agora()}, Brasília)', '',
         'Regras fixadas antes (emenda 12, 09/12 ~06h20). Referência: a V1.8 (no ar). Corte: 30/11/2026. Nada é gravado: '
         'os tratamentos aceitos vão ao SAB_SIM/V19R e voltam a ser conferidos antes do "pode gravar".', '',
         '## Dados (regra 3: arquivo congelado de cada rede)', '',
         '| Rede | Estações | Dias com par | SHA-256 | Dia da estação ↔ SAB |', '|---|---|---|---|---|']
    for (nome, sha, n, ne), r in zip(dados, REDES):
        lag = lags.get(r, (np.nan, None))
        L.append(f'| {nome} | {ne} | {n} | `{sha[:16]}…` | D{lag[0]:+d} |' if np.isfinite(lag[0]) else f'| {nome} | {ne} | {n} | `{sha[:16]}…` | — |')
    L += ['', f'Meses retirados pelo controle de qualidade (todas as redes juntas): {n_flag}. '
          f'Outras variáveis: {d.codigo.nunique()} automáticas do INMET (D37 M1, 2026 até {d.data.max():%d/%m}). '
          'Simepar, Cemaden e redes estaduais: sem acesso aberto sem cadastro; ficam como pedido a fazer (aviso). '
          'INMET de novembro: download manual pendente (aviso).', '',
          f'## Peso das redes (colocação tripla estação × V1.7 × {ch or "sem CHIRPS"})', '',
          f'Meses do CHIRPS que entraram no peso das redes (dias pareados estação × E0 × CHIRPS): '
          f'{", ".join(meses_com_chirps(x)) or "nenhum (peso 1 para todas as redes)"}. Meses sem imagens do CHIRPS ficam fora do '
          'peso, com aviso; E0 e V18S e os candidatos usam todos os dias.', '',
          '| Rede | Região | Dias | R² | Peso | Nota |', '|---|---|---|---|---|---|']
    for _, r in tc.iterrows():
        L.append(f"| {REDES.get(r.rede, r.rede)} | {r.regiao} | {r.dias} | {r.R2:.2f} | {r.peso:.2f} | {r.nota} |")
    L += ['', '## Decisão por célula (as duas leituras precisam aprovar o mesmo candidato)', '',
          '| Variável | Região | Clima | Estações | Escolhido (L1) | Escolhido (L2) | Entra? | Motivo |', '|---|---|---|---|---|---|---|---|']
    for q in dec:
        L.append(f"| {NOME[q['var']]} | {q['regiao']} | {q['clima']} | {q.get('estacoes', '—')} | {q.get('escolhido_L1') or '—'} | "
                 f"{q.get('escolhido_L2') or '—'} | {'**sim**' if q['entra'] else 'não'} | {q['motivo']} |")
    if len(meses):
        L += ['', '## Precipitação tratada, mês a mês e por estação do ano (regra 5; só leitura)', '',
              '| Região | Clima | Período | Estações | Estação (mm) | V1.8 (mm; viés) | Tratada (mm; viés) | MAE V1.8 → tratada (mm/dia) |',
              '|---|---|---|---|---|---|---|---|']
        for _, r in meses.iterrows():
            L.append(f'| {r.regiao} | {r.clima} | {r.periodo} | {r.estacoes} | {r.estacao_mm:,.0f} | {r.v18_mm:,.0f} ({r.v18_vies_pct:+.1f}%) | '
                     f'{r.trat_mm:,.0f} ({r.trat_vies_pct:+.1f}%) | {r.v18_mae:.2f} → {r.trat_mae:.2f} |')
    if msolo is not None and len(msolo):
        L += ['', '## Umidade do solo tratada, mês a mês e por estação do ano (regra 5; só leitura; SMAP L3 2026)', '',
              '| Região | Clima | Período | Pontos | SMAP (m³/m³) | V1.8 (m³/m³; viés) | Tratada (m³/m³; viés) | MAE V1.8 → tratada (m³/m³) |',
              '|---|---|---|---|---|---|---|---|']
        for _, r in msolo.iterrows():
            L.append(f'| {r.regiao} | {r.clima} | {r.periodo} | {r.pontos} | {r.smap:.4f} | {r.v18:.4f} ({r.v18_vies:+.4f}) | '
                     f'{r.trat:.4f} ({r.trat_vies:+.4f}) | {r.v18_mae:.4f} → {r.trat_mae:.4f} |')
    if not len(meses) and (msolo is None or not len(msolo)):
        L += ['', 'Mês a mês (regra 5): nenhuma célula tratada; `V19R_MESES.csv` só com o cabeçalho.']
    L += ['', 'Sem verdade de chão em 2026 que decida (ficam como na V1.8, com aviso): evapotranspiração real, temperaturas '
          'do solo e da folha, transpiração, umidade do solo 0–100 cm. Escoamento: refeito da precipitação nova e conferido '
          'nas bacias (guarda).', '']
    open(os.path.join(SAIDA, 'V19R_REVISAO.md'), 'w', encoding='utf-8').write('\n'.join(L))
    open(os.path.join(SAIDA, 'V19R_DADOS.md'), 'w', encoding='utf-8').write('\n'.join(L[:8 + len(REDES)] + ['', L[9 + len(REDES)], '']))
    aceitos = [{k: q.get(k) for k in ('var', 'regiao', 'clima', 'param')} for q in dec if q['entra']]
    json.dump({'aceitos': aceitos, 'u0b': u0b, 'quando': VT.agora()}, open(os.path.join(SAIDA, 'V19R_TRATAMENTOS.json'), 'w'),
              indent=1, ensure_ascii=False, default=float)
    log('\n'.join(L))


# ================================================================ 4. conferência depois da V19R (estatística)
def conferir():
    """V19R × V18S nas mesmas estações e dias (regra 1), por região e rede, nas duas leituras; guarda do Brasil."""
    import testes as T
    restaurar()
    ee = S._ee()
    pts = pd.read_csv(os.path.join(G, 'pontos.csv'))
    pts['codigo'] = pts.codigo.astype(str)
    ver = T.versao_asset(ee, f'{S.SIM}/V19R')
    fim = limite()
    for m in meses_ate_corte():
        if time.time() > fim:
            log('Tempo desta vez acabou; a próxima rodada continua do cache.')
            raise SystemExit(3)
        T.extrair(ee, f'{S.SIM}/V19R', os.path.join(G, 'ext', 'V19R', ver), pts,
                  {'a': BANDAS_A, **{g: ['pr_mm'] for g in 'ctp'}}, [m])
    x, _, _ = pares_pr()
    v19 = ler_ext('V19R', 'actp')
    x = x.merge(v19[['codigo', 'data', 'pr_mm']].rename(columns={'pr_mm': 's_V19R'}), on=['codigo', 'data'])
    P, _ = pesos_tc(x)
    x['w'] = [P.get((r, g), 1.0) for r, g in zip(x.rede, x.regiao)]
    L = []
    for leit, xx in (('L1', x), ('L2', x[x.data.dt.month <= 6])):
        ta, tb = tab_pr(xx, 's_V18S'), tab_pr(xx, 's_V19R')
        for reg in S.REG + ['Brasil']:
            for rede in list(REDES) + ['todas']:
                sa = ta if reg == 'Brasil' else ta[ta.regiao == reg]
                sa = sa if rede == 'todas' else sa[sa.rede == rede]
                for m in ('abs_vies', 'mae'):
                    c = comparar_w(sa, tb.reindex(sa.index), m)
                    if np.isfinite(c['d']):
                        L.append(linha_conf(leit, reg, REDES.get(rede, rede), 'pr', m, c, VT.MET[m][1]))
    # escoamento (bacias) e umidade do solo × SMAP L3 2026, pelos testes da cascata (mesmos pares da V18S)
    try:
        P19, P18 = {}, {}
        T.medir_etapa('V19R', P19)
        T.medir_etapa('V18S', P18)
    except Exception as e:  # noqa: BLE001
        log('   testes da cascata (bacias, SMAP): não deu', str(e)[:200])
        P19, P18 = {}, {}
    try:
        b18, b19 = P18[('bacias', 'esc')][0], P19[('bacias', 'esc')][0]
        j = b18[['codigo', 'mes', 'e', 's']].merge(b19[['codigo', 'mes', 's']], on=['codigo', 'mes'], suffixes=('_18', '_19'))
        j = j.merge(b18.drop_duplicates('codigo')[['codigo', 'regiao']], on='codigo')
        tb18 = VT.tabela(j.rename(columns={'s_18': 's'}).assign(data=pd.NaT), 's', True, True)
        tb19 = VT.tabela(j.rename(columns={'s_19': 's'}).assign(data=pd.NaT), 's', True, True)
        c = comparar_w(tb18, tb19, 'abs_vies')            # peso 1: igual ao VT.comparar, com o p bicaudal
        L.append(linha_conf('L1', 'Brasil', 'bacias (vazão da ANA)', 'esc', 'abs_vies', c, True))
    except Exception as e:  # noqa: BLE001
        log('   bacias: não deu', str(e)[:200])
    try:                                                   # [09/12/2026] a umidade do solo é a correção que entra: conferida
        k = ['codigo', 'data']
        s18 = P18[('smap', 'solo')][0].dropna(subset=['e', 's'])
        s19 = P19[('smap', 'solo')][0].dropna(subset=['e', 's'])[k + ['s']].rename(columns={'s': 's_19'})
        xs = s18.merge(s19, on=k)
        xs = xs[xs.data <= CORTE]
        mets = met_outras('solo')
        for leit, hh in (('L1', xs), ('L2', xs[xs.data.dt.month <= 6])):
            for reg in S.REG + ['Brasil']:
                h = hh if reg == 'Brasil' else hh[hh.regiao == reg]
                ta, tb = solo_tab(h, 's'), solo_tab(h, 's_19')
                for m in ('abs_vies', 'ubrmse', 'mae', 'r'):
                    if m not in ta or m not in tb:
                        continue
                    c = comparar_w(ta, tb, m, mets)
                    if np.isfinite(c['d']):
                        L.append(linha_conf(leit, reg, 'SMAP L3', 'solo', m, c, mets[m][1]))
    except Exception as e:  # noqa: BLE001
        log('   SMAP: não deu', str(e)[:200])
    t = classificar_conf(L)
    t.to_csv(os.path.join(SAIDA, 'V19R_CONFERENCIA.csv'), index=False)
    guarda_ok, volta = guarda_volta(t, [REDES['a'], REDES['t'], 'bacias (vazão da ANA)'])
    M = [f'# V1.9 revista: conferência V19R × V1.8 (D35, emenda 12; {VT.agora()}, Brasília)', '',
         f"Guarda do Brasil (automáticas, ANA telemétricas, bacias): {'ok' if guarda_ok else '**falhou: vai ao responsável**'}. "
         f"Regiões com veto (D38) em alguma rede ou variável, que voltam à V1.8 (uma vez): {', '.join(sorted(volta)) or 'nenhuma'}.", '',
         'Classes do D38 (§1.1): melhora e veto exigem p de Holm < 0,05 (Holm por leitura × rede × métrica sobre os estratos, emenda 4 '
         'do D37); guarda = melhora ou não inferior no Brasil. Mudança = V19R − V1.8 (mediana das diferenças por estação ou ponto).', '',
         '| Leitura | Região | Rede | Métrica | Unidade | Estações/pontos | V1.8 | V19R | Mudança | IC 95% | p de Holm | Classe |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for _, r in t.iterrows():
        M.append(f'| {r.leitura} | {r.regiao} | {r.rede} | {r.metrica} | {r.unidade} | {r.n} | {r.v18:.4f} | {r.v19r:.4f} | '
                 f'{r.mud:+.4f} | {r.lo:+.4f} a {r.hi:+.4f} | {r.p_holm:.3f} | {r.classe} |')
    open(os.path.join(SAIDA, 'V19R_DECISAO.md'), 'w', encoding='utf-8').write('\n'.join(M + ['']))
    json.dump({'volta_v18': sorted(volta), 'guarda_ok': guarda_ok, 'quando': VT.agora()},
              open(os.path.join(SAIDA, 'V19R_DECISAO.json'), 'w'), ensure_ascii=False)
    log('\n'.join(M))


# ================================================================ teste sintético
def sintetico():
    assert abs(mediana_p([1, 2, 3, 100], [1, 1, 1, 1]) - 2) < 1e-9 or mediana_p([1, 2, 3, 100], [1, 1, 1, 1]) in (2, 3)
    assert mediana_p([1, 2, 3], [10, 1, 1]) == 1
    rng = np.random.default_rng(7)
    v = rng.normal(0, 1, 20000)
    a, b, c = v + rng.normal(0, 0.3, 20000), 2 * v + rng.normal(0, 1, 20000), v + rng.normal(0, 2, 20000)
    r2 = colocacao_tripla(a, b, c)
    assert abs(r2 - 1 / (1 + 0.09)) < 0.03, r2
    assert diario_ana({'2026-01-01 %02d:00:00' % h: 1.0 for h in range(24)}) == {'2026-01-01': 24.0}
    assert diario_ana({'2026-01-01 %02d:00:00' % h: 1.0 for h in range(20)}) == {}
    assert diario_ana({'2026-12-01 %02d:00:00' % h: 1.0 for h in range(24)}) == {}          # depois do corte
    # células sintéticas: Sul úmido, V1.8 passa do ponto (+30%), E0 seco (−10%); duas redes, a ANA mais ruidosa
    datas = pd.date_range('2026-01-01', '2026-10-31')
    L = []
    for k in range(40):
        e = rng.gamma(0.5, 10, len(datas)) * (rng.random(len(datas)) < 0.5)
        e0 = e * 0.9 + rng.gamma(0.3, 0.5, len(datas))
        rede = 'a' if k % 2 else 't'
        L.append(pd.DataFrame({'codigo': f'{rede}:{k}', 'data': datas, 'regiao': 'Sul', 'clima': 'úmido', 'rede': rede,
                               'lat': -24 - (k % 8) * 2.1, 'lon': -54 + (k // 8) * 2.1, 'e': e, 's_E0': e0,
                               's_V18S': e0 * 1.3, 'ch': e + rng.normal(0, 3, len(datas)), 'w': 1.0}))
    x = pd.concat(L, ignore_index=True)
    P, tc = pesos_tc(x)
    assert set(P) == {('a', 'Sul'), ('t', 'Sul')} and all(p > 0 for p in P.values())
    dec = analisar_pr(x)
    assert len(dec) == 1 and dec[0]['entra'], dec
    assert dec[0]['param'][0] in ('mu', 'c'), dec
    assert abs(serie_pr(x, dec[0]['param']).sum() / x.e.sum() - 1) < 0.12
    m = por_mes(x, dec)
    assert set(m.periodo) >= {'01', '10', 'DJF', 'SON'}
    # a V1.8 já boa: nada entra
    y = x.assign(s_V18S=x.e * 1.0 + rng.gamma(0.3, 0.2, len(x)))
    assert not analisar_pr(y)[0]['entra']
    # outras variáveis: 2026 quente +1 °C → a escala aditiva entra; derivadas recalculadas
    L = []
    for k in range(30):
        t = 25 + 5 * np.sin(2 * np.pi * datas.dayofyear / 365) + rng.normal(0, 1.5, len(datas))
        L.append(pd.DataFrame({'codigo': f'a:{k}', 'data': datas, 'regiao': 'Sul', 'clima': 'úmido',
                               'lat': -24 - (k % 6) * 2.1, 'lon': -54 + (k // 6) * 2.1, 'z': 500.0, 'tmax_e': t,
                               'tmax_s': t + 1.0 + rng.normal(0, 0.5, len(datas)), 'tmin_e': 15.0, 'tmin_s': 15.0,
                               'ur_e': 70.0, 'ur_s': 70.0, 'rs_e': 18.0, 'rs_s': 18.0, 'u2_e': 2.0, 'u2_s': 2.0}))
    d = pd.concat(L, ignore_index=True)
    dec = analisar_outras(d)
    q = next(q for q in dec if q['var'] == 'tmax')
    assert q['entra'] and q['param'][0] == 'add' and abs(q['param'][1] + 1.0) < 0.15, q
    assert not next(q for q in dec if q['var'] == 'tmin')['entra']
    ur = 100 * 1.409 / ((es(21.5) + es(12.3)) / 2)                      # FAO-56, exemplo 18: ETo ≈ 3,9 mm/dia
    eto = eto_fao(np.array([21.5]), np.array([12.3]), np.array([ur]), np.array([2.078]), np.array([22.07]),
                  np.array([187]), np.array([50.8]), np.array([100.0]))[0]
    assert 3.6 < eto < 4.2, eto
    assert aplicar_outras(np.array([99.0]), ('add', 5.0), 'ur')[0] == 100
    assert cands_outras('rs', 'Norte', d.rename(columns={'rs_e': 'e', 'rs_s': 's'}))[-1][1][1] == 1 / S.FATOR_RS['Norte']
    # [09/12/2026, regra 6b] a umidade do solo mostra o valor em m³/m³ com a diferença
    ja = pd.DataFrame({'mae': [0.060, 0.062, 0.058, 0.061, 0.059, 0.063], 'lat': [-20.0, -20.1, -25.0, -25.1, -10.0, -10.1],
                       'lon': [-45.0, -45.1, -50.0, -50.1, -40.0, -40.1]}, index=list('abcdef'))
    jb = ja.assign(mae=ja.mae - 0.006)
    cc = comparar_w(ja, jb, 'mae', met_outras('solo'))
    assert abs(cc['a'] - 0.0605) < 0.002 and abs(cc['b'] - (cc['a'] - 0.006)) < 0.0015 and abs(cc['d'] + 0.006) < 1e-9, cc
    tx = texto_solo('L1', cc, ['r'])
    assert 'm³/m³' in tx and '→' in tx and 'diferença mediana por ponto -0.0060 m³/m³' in tx and 'p de Holm: não calculado' in tx and '; piora r' in tx, tx
    assert comparar_w(ja.iloc[:2], jb.iloc[:2], 'mae', met_outras('solo'))['a'] != comparar_w(ja.iloc[:2], jb.iloc[:2], 'mae', met_outras('solo'))['a']   # NaN
    # [09/12/2026] diferença mediana por ponto ≠ b − a (as medianas não se subtraem): o rótulo diz "mediana por ponto"
    jc = ja.assign(mae=ja.mae + np.array([-0.010, 0.0, 0.0, 0.0, 0.0, 0.020]))
    c2 = comparar_w(ja, jc, 'mae', met_outras('solo'))
    assert abs(c2['d'] - (c2['b'] - c2['a'])) > 1e-6 and 'diferença mediana por ponto' in texto_solo('L1', c2), c2
    # p bicaudal e Holm (emenda 4 do D37)
    assert p_bicaudal([1.0] * 999) == 2 / 1000 and p_bicaudal([-1.0, 1.0] * 500) == 1.0
    assert np.allclose(holm([0.01, 0.04, 0.03]), [0.03, 0.06, 0.06])
    # classes do D38 na conferência: melhora com Holm; veto de região → volta; guarda só com melhora/não inferior
    cb = {'n': 50, 'd': -2.0, 'lo': -3.0, 'hi': -1.0, 'a': 10.0, 'b': 8.0, 'p': 0.002}
    cv = {'n': 30, 'd': 5.0, 'lo': 2.0, 'hi': 8.0, 'a': 10.0, 'b': 15.0, 'p': 0.002}
    cn = {'n': 30, 'd': 1.0, 'lo': -1.0, 'hi': 2.0, 'a': 10.0, 'b': 11.0, 'p': 0.4}
    Lc = [linha_conf('L1', 'Brasil', 'automáticas', 'pr', 'abs_vies', cb, True),
          linha_conf('L1', 'Sul', 'automáticas', 'pr', 'abs_vies', cv, True),
          linha_conf('L1', 'Norte', 'automáticas', 'pr', 'abs_vies', cn, True)]
    tc_ = classificar_conf(Lc)
    assert list(tc_.classe) == ['melhora', 'veto', 'neutro_pior'], list(tc_.classe)
    assert guarda_volta(tc_, ['automáticas']) == (True, {'Sul'})
    tc2 = classificar_conf([linha_conf('L1', 'Brasil', 'automáticas', 'pr', 'abs_vies', cn, True)])
    assert guarda_volta(tc2, ['automáticas']) == (False, set())           # neutro_pior no Brasil: a guarda não passa
    # r (maior é melhor): mudança bruta com o sinal de volta; queda de 0,05 com Holm < 0,05 = veto
    cr = {'n': 30, 'd': 0.05, 'lo': 0.03, 'hi': 0.07, 'a': 0.70, 'b': 0.65, 'p': 0.002}
    lr = linha_conf('L1', 'Sul', 'SMAP L3', 'solo', 'r', cr, False)
    assert lr['mud'] == -0.05 and lr['lo'] == -0.07 and lr['unidade'] == '' and classificar_conf([lr]).classe[0] == 'veto'
    assert linha_conf('L1', 'Sul', 'SMAP L3', 'solo', 'mae', cb, True)['unidade'] == 'm³/m³'
    # regra 5 para a umidade do solo e tabela com cabeçalho mesmo vazia
    xs_ = pd.DataFrame({'codigo': ['a', 'a', 'b'], 'data': pd.to_datetime(['2026-01-05', '2026-07-05', '2026-01-06']),
                        'regiao': ['Sul'] * 3, 'clima': ['úmido'] * 3, 'e': [0.30, 0.20, 0.32], 's': [0.36, 0.26, 0.38],
                        's_c': [0.31, 0.22, 0.33]})
    ms_ = por_mes_solo(xs_, [{'var': 'solo', 'regiao': 'Sul', 'clima': 'menos o muito úmido', 'entra': True}])
    jan = ms_[ms_.periodo == '01'].iloc[0]
    assert abs(jan.v18_vies - 0.06) < 1e-9 and abs(jan.trat_vies - 0.01) < 1e-9 and jan.pontos == 2, jan
    assert set(ms_.periodo) >= {'01', '07', 'DJF', 'JJA'}
    vazio = juntar_meses(pd.DataFrame(), pd.DataFrame())
    assert list(vazio.columns) == COLS_MESES and len(vazio) == 0
    assert por_mes_solo(None, []).empty and len(juntar_meses(pd.DataFrame(), ms_)) == len(ms_)
    # [09/12/2026] mês sem imagens do CHIRPS (novembro) é pulado; os com imagens ficam, na ordem
    mm = [(2026, k, 1, 30) for k in range(1, 12)]
    com, sem = meses_com_imagens(mm, lambda m: 0 if m[1] == 11 else 30)
    assert sem == [(2026, 11, 1, 30)] and len(com) == 10 and com[-1][1] == 10, (com, sem)
    assert meses_com_imagens(mm, lambda m: 30)[1] == [] and meses_com_imagens(mm, lambda m: 0)[0] == []
    import gzip
    import tempfile

    def _gz(f, txt):
        with gzip.open(f, 'wt') as h:
            h.write(txt)
    tmp = tempfile.mkdtemp()
    cab = 'codigo,data,banda,v\n'
    _gz(os.path.join(tmp, 'a_202611_00.csv.gz'), cab)                       # vazio (mês sem imagens na rodada antiga)
    _gz(os.path.join(tmp, 'a_202610_00.csv.gz'), cab + 'a:1,20261001,precipitation,3.0\n')
    _gz(os.path.join(tmp, 't_202611_00.csv.gz'), '')                        # sem nem cabeçalho
    assert limpar_cache_vazio(tmp, (2026, 10, 1, 31)) == []                              # outubro tem dados: fica
    assert limpar_cache_vazio(tmp, (2026, 11, 1, 30)) == ['a_202611_00.csv.gz', 't_202611_00.csv.gz']
    assert sorted(os.listdir(tmp)) == ['a_202610_00.csv.gz']
    # ler_ext com cache vazio: ignora o vazio; só vazio → None (peso 1)
    g_ant = globals()['G']
    try:
        globals()['G'] = tmp
        pe = os.path.join(tmp, 'ext', 'CHIRPS', 'v1')
        os.makedirs(pe)
        _gz(os.path.join(pe, 'a_202611_00.csv.gz'), cab)
        assert ler_ext('CHIRPS', 'a') is None
        _gz(os.path.join(pe, 'a_202610_00.csv.gz'), cab + 'a:1,20261001,precipitation,3.0\n')
        lx = ler_ext('CHIRPS', 'a')
        assert list(lx.columns) == ['codigo', 'data', 'precipitation'] and len(lx) == 1, lx
    finally:
        globals()['G'] = g_ant
    xx = pd.DataFrame({'data': pd.to_datetime(['2026-10-03', '2026-11-05', '2026-01-02']), 'e': [1.0, 1, 1],
                       's_E0': [1.0, 1, 1], 'ch': [2.0, np.nan, 3.0]})
    assert meses_com_chirps(xx) == ['2026-01', '2026-10'] and meses_com_chirps(xx.drop(columns='ch')) == []
    log('✅ teste sintético da V1.9 revista (mediana ponderada, colocação tripla, dia da ANA, candidatos, duas leituras, '
        'mês a mês, outras variáveis, FAO-56): ok')


# ================================================================ 6. conferência técnica (emenda 12)
# [10/12, "Pode escrever a conferência técnica da V19R (bandas não tratadas iguais à V18S a 0,001, U0b só no Sudeste e
# Sul fora do muito úmido, olhando as divisas) ... e rodá-la só lendo o SAB_SIM/V19R que já existe" do responsável,
# 17h04] Emenda 12 do D35: "conferência técnica (bandas não tratadas iguais à V18S a 0,001; razões iguais às da tabela
# nos pixels longe das divisas)". Mesmos limiares da técnica da V19S (v19.py): T1 ≤ 0,001 no Brasil todo; T2 longe das
# divisas, ≥ 99% dos pixels iguais à conta e ≥ 50 pixels por grupo; T3 mesmo número de pixels com dado. Só lê.
TOL_TEC, MIN_PIX_TEC, MIN_OK_TEC = 1e-3, 50, 0.99
SOLO_B = 'soil_moisture_0_5cm_m3_m3'
BANDAS_VAR = {'pr': ('pr_mm', 'runoff_sup_mm', 'runoff_sub_mm'), 'tmax': ('tmax_C', 'tmin_C', 'vpd', 'et_potencial'),   # a mínima é limitada pela máxima (sim.py)
              'tmin': ('tmin_C', 'vpd', 'et_potencial'), 'ur': ('RH', 'vpd', 'et_potencial'),
              'rs': ('rs', 'et_potencial'), 'u2': ('u2', 'et_potencial'), 'solo': (SOLO_B,)}
NOME_B = {'pr_mm': ('precipitação', 'mm'), 'tmax_C': ('temperatura máxima do ar', '°C'),
          'tmin_C': ('temperatura mínima do ar', '°C'), 'RH': ('umidade relativa do ar', '%'),
          'et_potencial': ('evapotranspiração de referência', 'mm'), 'et_real': ('evapotranspiração real', 'mm'),
          'vpd': ('déficit de pressão de vapor', 'kPa'), 'rs': ('radiação solar', 'MJ/m²/dia'),
          'u2': ('velocidade do vento a 2 m', 'm/s'), 'tsolo_C': ('temperatura do solo', '°C'),
          'tfolha_C': ('temperatura da folha', '°C'), SOLO_B: ('umidade volumétrica do solo 0–5 cm', 'm³/m³'),
          'runoff_sup_mm': ('escoamento superficial', 'mm'), 'runoff_sub_mm': ('escoamento subsuperficial', 'mm')}


def bandas_tratadas(aceitos):
    """Bandas que a V19R pode mudar, pelos tratamentos aceitos (o resto tem de ser igual à V18S)."""
    out = set()
    for a in aceitos:
        out.update(BANDAS_VAR.get(a['var'], ()))
    return out


def esperado_solo(df, u, solo):
    """df: reg (1..5 na ordem de S.UFS), cli (0..4), mes, v18, poro. A conta da emenda 12 (protocolo): U0b só nas
    regiões aceitas e fora do muito úmido (clima 4), limitado a 0,02 e à porosidade; no resto, igual à V18S."""
    nomes = list(S.UFS)
    reg = [nomes[int(k) - 1] for k in df.reg]
    trat = np.array([r in solo for r in reg]) & (df.cli.to_numpy() != 4)
    ub = np.array([u.get(int(m), {}).get(r, 0.0) for m, r in zip(df.mes, reg)])
    conta = np.minimum(np.maximum(df.v18.to_numpy() - ub, 0.02), df.poro.to_numpy())
    return pd.Series(np.where(trat, conta, df.v18.to_numpy()), index=df.index), pd.Series(trat, index=df.index)


def avaliar_solo(df, u, solo):
    """Por região × grupo (tratado / não tratado) × lugar (longe / perto das divisas): pixels, iguais à conta (a 0,001)
    e, entre os diferentes, quantos têm a V18S fora de 0,02–porosidade (o sinal do limite aplicado fora do U0b)."""
    nomes = list(S.UFS)
    df = df[df.reg >= 1].dropna(subset=['v18', 'v19', 'poro', 'cli']).copy()
    df['regiao'] = [nomes[int(k) - 1] for k in df.reg]
    esp, trat = esperado_solo(df, u, solo)
    df['grupo'] = np.where(trat, 'tratado', 'não tratado')
    df['lugar'] = np.where(df.borda > 0, 'perto', 'longe')
    df['ok'] = (df.v19 - esp).abs() <= TOL_TEC
    df['fora'] = ~df.ok & ((df.v18 < 0.02) | (df.v18 > df.poro))
    df['dif'] = df.v19 - df.v18
    g = df.groupby(['regiao', 'grupo', 'lugar'])
    return pd.DataFrame({'n': g.size(), 'ok': g.ok.sum(), 'fora': g.fora.sum(), 'v18_med': g.v18.median(),
                         'v19_med': g.v19.median(), 'dif_med': g.dif.median()}).reset_index()


def julgar_solo(tab, solo):
    """Passa se, longe das divisas, todo grupo com ≥ 50 pixels tem ≥ 99% iguais à conta e cada região aceita tem
    ≥ 50 pixels tratados conferidos."""
    longe = tab[tab.lugar == 'longe']
    grandes = longe[longe.n >= MIN_PIX_TEC]
    ok_grupos = bool((grandes.ok >= MIN_OK_TEC * grandes.n).all())
    ok_trat = all(longe[(longe.regiao == r) & (longe.grupo == 'tratado')].n.sum() >= MIN_PIX_TEC for r in solo)
    return ok_grupos and ok_trat


def tecnica():
    import testes as T
    import v19 as V19
    ee = S._ee()
    j = json.load(open(os.path.join(SAIDA, 'V19R_TRATAMENTOS.json')))
    j['aceitos'] = S.aceitos_v19r(j)                 # [11/12 ~19h50] sem o Sul (sim.FORA_V19R), como a V19R
    t, u = S.revisao_tab(j['aceitos'], j.get('u0b', {}))
    solo = sorted({a['regiao'] for a in j['aceitos'] if a['var'] == 'solo'})
    mudam = bandas_tratadas(j['aceitos'])
    iguais = [b for b in S.ORDEM if b not in mudam]
    geo = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil')).geometry()
    proj = ee.Projection('EPSG:4326', S.TRANSFORM)
    reg = T.grade_regiao(ee).reproject(proj)
    terra = reg.updateMask(reg.gt(0))
    k = ee.Kernel.circle(radius=S.RAIO_SUAVE, units='pixels', normalize=False)
    borda = terra.reduceNeighborhood(ee.Reducer.max(), k).neq(terra.reduceNeighborhood(ee.Reducer.min(), k)) \
        .unmask(0).rename('borda')                    # região diferente a até 1° (o raio do D26)
    cli = S.clima_img(ee).rename('cli')
    poro = S.porosidade(ee)
    log(f'   tratamentos aceitos: {[(a["var"], a["regiao"], a["clima"]) for a in j["aceitos"]]}; '
        f'U0b nas regiões {solo}; bandas que podem mudar: {sorted(mudam)}')
    t1, t3, partes = {}, {}, []
    for x in V19.dias_teste():
        i, d = x['id'], S.ymd(x)
        v18, v19 = (ee.Image(f'{S.SIM}/{e}/{i}') for e in ('V18S', 'V19R'))
        dif = v19.select(iguais).subtract(v18.select(iguais)).abs().reduceRegion(
            ee.Reducer.max(), geo, crs='EPSG:4326', crsTransform=S.TRANSFORM, maxPixels=1e10, tileScale=4).getInfo()
        t1[i] = {b: (v or 0.0) for b, v in dif.items()}
        cnt = ee.Image.cat(v18.select(SOLO_B).mask().rename('a'), v19.select(SOLO_B).mask().rename('b')).reduceRegion(
            ee.Reducer.sum(), geo, crs='EPSG:4326', crsTransform=S.TRANSFORM, maxPixels=1e10, tileScale=4).getInfo()
        t3[i] = (cnt['a'], cnt['b'])
        img = ee.Image.cat(v18.select(SOLO_B).rename('v18'), v19.select(SOLO_B).rename('v19'),
                           poro.rename('poro'), reg, cli, borda)
        am = img.sample(region=geo, projection=proj, numPixels=5000, seed=VT.SEMENTE, geometries=False,
                        tileScale=4).getInfo()
        df = pd.DataFrame([f['properties'] for f in am['features']])
        if df.empty:
            log(f'   {i}: amostra vazia (dia pulado, com aviso)')
            continue
        df['mes'] = int(d[4:6])
        partes.append(df)
        log(f'   {i}: T1 maior diferença {max(t1[i].values()):.2e}; T3 pixels {t3[i][0]:.0f} × {t3[i][1]:.0f}; '
            f'amostra {len(df)}')
    tab = avaliar_solo(pd.concat(partes, ignore_index=True), u, solo)
    ok1 = all(v <= TOL_TEC for dd in t1.values() for v in dd.values())
    ok3 = all(abs(a - b) < 0.5 for a, b in t3.values())
    ok2 = julgar_solo(tab, solo)
    passou = ok1 and ok2 and ok3
    pior = max(((b, v) for dd in t1.values() for b, v in dd.items()), key=lambda z: z[1])
    L = [f'# V1.9 revista (SAB_SIM/V19R): conferência técnica ({agora_brt()}, Brasília)', '',
         'Regras da emenda 12 do D35 (bandas não tratadas iguais à V18S a 0,001; a conta da tabela longe das divisas), '
         'com os limiares da técnica da V19S (≥ 99% dos pixels e ≥ 50 por grupo). Só leitura do SAB_SIM/V19R e da V18S, '
         f'um dia ERA5 por mês ({len(t1)} dias). Divisa = outra região a até 1° (o raio da transição suave do D26).', '',
         f'- **T1** (bandas não tratadas iguais à V18S, ≤ {TOL_TEC}; {len(iguais)} bandas): {"ok" if ok1 else "FALHOU"}; '
         f'maior diferença {pior[1]:.2e} {NOME_B.get(pior[0], (pior[0], ""))[1]} ({NOME_B.get(pior[0], (pior[0], ""))[0]}).',
         f'- **T2** (umidade volumétrica do solo 0–5 cm: U0b só em {", ".join(solo)}, fora do muito úmido, limitado a '
         f'0,02 e à porosidade; no resto igual à V18S a {TOL_TEC}): {"ok" if ok2 else "FALHOU"}.',
         f'- **T3** (mesmo número de pixels com dado que a V18S): {"ok" if ok3 else "FALHOU"}.', '',
         '| Região | Grupo | Divisa | Pixels | Iguais à conta | % | Diferentes com a V1.8 fora de 0,02–porosidade | '
         'Mediana V1.8 (m³/m³) | Mediana V19R (m³/m³) | Mediana de V19R − V1.8 por pixel (m³/m³) |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for _, r in tab.sort_values(['regiao', 'grupo', 'lugar']).iterrows():
        L.append(f'| {r.regiao} | {r.grupo} | {r.lugar} | {int(r.n)} | {int(r.ok)} | {100 * r.ok / r.n:.2f}% | '
                 f'{int(r.fora)} | {r.v18_med:.4f} | {r.v19_med:.4f} | {r.dif_med:+.4f} |')
    if tab.fora.sum() > 0:
        L += ['', f'**Aviso:** {int(tab.fora.sum())} pixels diferentes da conta têm a V1.8 fora de 0,02–porosidade: o '
              'limite do U0b está sendo aplicado onde o U0b não entra (mesmo que o T2 passe pelos 99%).']
    L += ['', 'Leitura: "não tratado" com pixels diferentes e a V18S fora de 0,02–porosidade indica o limite do '
          '`sim.py` aplicado fora do U0b. "Perto" das divisas é só leitura (o U0b é pintado por estado, sem a '
          'transição suave do D26).', '',
          f'**Resultado: {"PASSOU" if passou else "NÃO PASSOU (parar e consertar a conta antes de qualquer gravação)"}.**', '']
    open(os.path.join(SAIDA, 'V19R_TECNICA.md'), 'w', encoding='utf-8').write('\n'.join(L))
    json.dump({'passou': passou, 't1': t1, 't3': t3, 't2': tab.to_dict('records'), 'solo': solo},
              open(os.path.join(SAIDA, 'V19R_TECNICA.json'), 'w'), indent=1, default=float)
    log('\n'.join(L))
    return 0                                          # relatório: o resultado está no arquivo (sem retentativas)


def agora_brt():
    from datetime import datetime, timedelta, timezone
    return datetime.now(timezone(timedelta(hours=-3))).strftime('%d/%m/%Y %H:%M')


def sintetico_tecnica():
    u = {1: {'Sudeste': 0.03, 'Sul': -0.02}}
    solo = ['Sudeste', 'Sul']
    # reg: 1 Norte, 4 Sudeste, 5 Sul; cli 4 = muito úmido
    df = pd.DataFrame({'reg': [1, 1, 4, 4, 5, 5, 4], 'cli': [3, 3, 3, 4, 2, 2, 3], 'mes': 1,
                       'v18': [0.30, 0.50, 0.25, 0.40, 0.30, 0.47, 0.035], 'poro': [0.45, 0.45, 0.45, 0.45, 0.46, 0.46, 0.45],
                       'borda': [0, 0, 0, 0, 0, 1, 0]})
    esp, trat = esperado_solo(df, u, solo)
    assert list(trat) == [False, False, True, False, True, True, True]
    assert np.allclose(esp, [0.30, 0.50, 0.22, 0.40, 0.32, 0.46, 0.02]), list(esp)
    # V19R correta: igual à conta; V19R com o limite em todo pixel: o Norte (0,50 > porosidade) muda
    certa = df.assign(v19=esp.to_numpy())
    errada = df.assign(v19=np.where(trat, esp, np.minimum(np.maximum(df.v18, 0.02), df.poro)))
    tc, te = avaliar_solo(certa, u, solo), avaliar_solo(errada, u, solo)
    assert tc.ok.sum() == len(df) and tc.fora.sum() == 0
    ln = te[(te.regiao == 'Norte') & (te.grupo == 'não tratado')]
    assert int(ln.n.sum()) == 2 and int(ln.ok.sum()) == 1 and int(ln.fora.sum()) == 1
    assert set(bandas_tratadas([{'var': 'solo'}])) == {SOLO_B}
    assert {'pr_mm', 'runoff_sup_mm'} <= bandas_tratadas([{'var': 'pr'}])
    assert 'tmin_C' in bandas_tratadas([{'var': 'tmax'}])
    # julgamento: 60 pixels por grupo longe das divisas
    big = pd.concat([df.iloc[[0, 2, 4]]] * 60, ignore_index=True).assign(borda=0)
    assert julgar_solo(avaliar_solo(big.assign(v19=esperado_solo(big, u, solo)[0].to_numpy()), u, solo), solo)
    bad = big.assign(v19=esperado_solo(big, u, solo)[0].to_numpy())
    bad.loc[bad.reg == 1, 'v19'] += 0.01
    assert not julgar_solo(avaliar_solo(bad, u, solo), solo)
    assert not julgar_solo(avaliar_solo(big[big.reg != 5].assign(v19=esperado_solo(big[big.reg != 5], u, solo)[0].to_numpy()), u, solo), solo)
    log('✅ teste sintético da conferência técnica da V19R (conta do U0b, limite fora do U0b detectado, julgamento): ok')


if __name__ == '__main__':
    passo = sys.argv[1] if len(sys.argv) > 1 else 'sintetico'
    sintetico()
    sintetico_tecnica()
    if os.environ.get('V19R_SINTETICO') == '1' or passo == 'sintetico':
        sys.exit(0)
    sys.exit({'baixar': baixar, 'extrair': extrair, 'analise': analise, 'conferir': conferir, 'tecnica': tecnica}[passo]() or 0)
