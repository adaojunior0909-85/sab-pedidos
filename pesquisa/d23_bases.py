# D23 emenda 1 (pesquisa/PROTOCOLO_D23_VALIDACAO_DIARIA_MENSAL.md; regras fixadas em 01/12/2026, antes de extrair):
# SAB × outras bases nas 626 estações convencionais do INMET, diário e mensal, cada base no seu período, sempre na
# mesma amostra (dias-estação em que o SAB e a base têm valor). Só leitura (Earth Engine e API pública da NASA POWER).
#   extrair: valores diários de cada base no ponto de cada estação → grandes/d23/<base>/<ano>_<lote>.npz (retomável)
#   analise: pesquisa/resultados_d23/BASES.md e bases_medidas.csv
#     python pesquisa/d23_bases.py extrair | analise        (D23B_SINTETICO=1: só o teste sintético das contas)
import json
import os
import sys
import time
import urllib.request

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d23_validacao_diaria as D  # noqa: E402

VARS = ['chuva', 'tmax', 'tmin', 'rs']
BASES = {'era5': (1961, 2026), 'chirps': (1981, 2026), 'persiann': (1983, 2026), 'imerg': (2001, 2026),
         'gldas20': (1961, 2014), 'gldas21': (2000, 2026), 'power': (1981, 2026)}
PERIODOS = [('1961–1980', 1961, 1980), ('1981–2000', 1981, 2000), ('2001–2025', 2001, 2025), ('2026', 2026, 2026)]


# ---------------------------------------------------------------- Earth Engine (só leitura)
def colecao_base(ee, fonte, ano):
    ini, fim = ee.Date(f'{ano}-01-01'), ee.Date(f'{ano + 1}-01-01')

    def por_dia(col, f, ate=None):
        n = (ate or fim).difference(ini, 'day').round()
        dias = ee.List.sequence(0, n.subtract(1))
        return ee.ImageCollection(dias.map(lambda k: f(col.filterDate(ini.advance(k, 'day'), ini.advance(ee.Number(k).add(1), 'day')))
                                                     .set('system:time_start', ini.advance(k, 'day').millis())))
    if fonte == 'era5':
        col = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').filterDate(ini, fim)
        return col.map(lambda i: ee.Image.cat(i.select('total_precipitation_sum').multiply(1000).rename('chuva'),
                                              i.select('temperature_2m_max').subtract(273.15).rename('tmax'),
                                              i.select('temperature_2m_min').subtract(273.15).rename('tmin'),
                                              i.select('surface_solar_radiation_downwards_sum').divide(1e6).rename('rs'))
                       .toFloat().copyProperties(i, ['system:time_start']))
    if fonte == 'chirps':
        return ee.ImageCollection('UCSB-CHG/CHIRPS/DAILY').filterDate(ini, fim).select(['precipitation'], ['chuva'])
    if fonte == 'persiann':
        return ee.ImageCollection('NOAA/PERSIANN-CDR').filterDate(ini, fim).select(['precipitation'], ['chuva'])
    if fonte == 'imerg':
        hh = ee.ImageCollection('NASA/GPM_L3/IMERG_V07').filterDate(ini, fim).select('precipitation')
        return por_dia(hh, lambda c: c.sum().multiply(0.5).rename('chuva').toFloat())
    if fonte in ('gldas20', 'gldas21'):
        # [01/12] o Earth Engine renomeou a coleção do GLDAS 2.0 (V020 → V20); e o GLDAS 2.1 sai com ~2 meses de atraso:
        # os dias depois da última imagem ficam de fora (antes, um dia sem imagem derrubava o lote inteiro)
        cid = 'NASA/GLDAS/V20/NOAH/G025/T3H' if fonte == 'gldas20' else 'NASA/GLDAS/V021/NOAH/G025/T3H'
        c3 = ee.ImageCollection(cid).filterDate(ini, fim)
        ate = ee.Date(ee.Number(c3.aggregate_max('system:time_start')).min(fim.millis().subtract(1))).advance(1, 'day')
        ate = ee.Date.fromYMD(ate.get('year'), ate.get('month'), ate.get('day'))
        return por_dia(c3, lambda c: ee.Image.cat(
            c.select('Rainf_f_tavg').sum().multiply(3 * 3600).rename('chuva'),
            c.select('Tair_f_inst').max().subtract(273.15).rename('tmax'),
            c.select('Tair_f_inst').min().subtract(273.15).rename('tmin'),
            c.select('SWdown_f_tavg').mean().multiply(86400 / 1e6).rename('rs')).toFloat(), ate)
    raise ValueError(fonte)


def extrair():
    sys.path.insert(0, os.path.join(AQUI, 'solo'))
    import d15_extrair as X
    ee, sp = X.ee, X.sp
    X.GRANDES = D.GRANDES
    X.P17.GRANDES = D.GRANDES
    X.P17.restaurar()
    meta, _ = D.estacoes_diario()
    DX, T = sp.TRANSFORM[0], sp.TRANSFORM
    p = [{'ponto': r.codigo, 'lon0': T[2] + int((r.lon - T[2]) // DX) * DX, 'lat0': T[5] - int((T[5] - r.lat) // DX) * DX}
         for r in meta.itertuples()]
    X.colecao = lambda fonte, ano: colecao_base(ee, fonte, ano)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    pulados = os.path.join(D.GRANDES, 'PULADOS.txt')
    feito = set(open(pulados).read().split()) if os.path.exists(pulados) else set()
    feito = {c for c in feito if not c.startswith('gldas')} | {c[:-3] for c in feito if c.endswith('_v3')}
    if os.environ.get('D23_REFAZER_PULADOS') == '1':
        # [05/12, "todo os outros que estouraram nao daria para refazer?"] os lotes pulados por memória ou tempo voltam,
        # agora um ponto por pedido (UM_POR_VEZ na fila); o que já tem arquivo .npz não é pedido de novo
        print(f'   refazendo {len(feito)} lotes pulados antes, um ponto por pedido', flush=True)
        feito = set()
    tarefas = [(b, a, k) for b, (a0, a1) in BASES.items() if b != 'power' for a in range(a0, a1 + 1)
               for k in range(0, len(p), X.LOTE)]
    for b in BASES:
        os.makedirs(os.path.join(D.GRANDES, b), exist_ok=True)
    falta = [t for t in tarefas if f'{t[0]}_{t[1]}_{t[2] // X.LOTE}' not in feito and
             not os.path.exists(os.path.join(D.GRANDES, t[0], f'{t[1]}_{t[2] // X.LOTE:02d}.npz'))]
    print(f'   bases no Earth Engine: {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    from concurrent.futures import ThreadPoolExecutor

    def um(t):
        try:
            X.um_lote(t[0], t[1], t[2] // X.LOTE, p[t[2]:t[2] + X.LOTE])
        except Exception as e:  # noqa: BLE001   (lote que estoura o tempo: anotado e pulado, como na resolução)
            with open(pulados, 'a') as fo:
                # [01/12] GLDAS com a coleção corrigida: os pulados antigos (sem _v3) não valem mais
                fo.write(f'{t[0]}_{t[1]}_{t[2] // X.LOTE}' + ('_v3' if t[0].startswith('gldas') else '') + '\n')
            print(f'   ⚠️ pulado {t}: {str(e)[:100]}', flush=True)
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, len(falta), 12):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
                raise SystemExit(3)
            list(ex.map(um, falta[i:i + 12]))
            print(f'   lotes: {min(i + 12, len(falta))} de {len(falta)}', flush=True)
    power(meta, limite)
    print('✅ D23 emenda 1: extração pronta', flush=True)


def power(meta, limite):
    """NASA POWER (API pública), um pedido por estação, 1981–2026. Se a API não responder, o relato diz."""
    pasta = os.path.join(D.GRANDES, 'power')
    os.makedirs(pasta, exist_ok=True)
    for r in meta.itertuples():
        arq = os.path.join(pasta, f'{r.codigo}.csv')
        if os.path.exists(arq):
            continue
        if time.time() > limite:
            raise SystemExit(3)
        url = ('https://power.larc.nasa.gov/api/temporal/daily/point?parameters=PRECTOTCORR,T2M_MAX,T2M_MIN,'
               f'ALLSKY_SFC_SW_DWN&community=AG&longitude={r.lon:.4f}&latitude={r.lat:.4f}&start=19810101&end=20261130&format=JSON')
        for t in range(3):
            try:
                with urllib.request.urlopen(url, timeout=180) as h:
                    j = json.load(h)['properties']['parameter']
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ POWER {r.codigo}: {str(e)[:80]}', flush=True)
                time.sleep(10 * (t + 1))
        else:
            continue
        d = pd.DataFrame({'chuva': j['PRECTOTCORR'], 'tmax': j['T2M_MAX'], 'tmin': j['T2M_MIN'],
                          'rs': j['ALLSKY_SFC_SW_DWN']})
        d.index = pd.to_datetime(d.index, format='%Y%m%d')
        d = d.where(d > -900)
        d.rename_axis('data').reset_index().to_csv(arq, index=False)


# ---------------------------------------------------------------- análise
def ler_base(b):
    if b == 'power':
        import glob
        L = []
        for a in glob.glob(os.path.join(D.GRANDES, 'power', '*.csv')):
            x = pd.read_csv(a, parse_dates=['data'])
            x['codigo'] = os.path.basename(a)[:-4]
            L.append(x)
        return pd.concat(L) if L else pd.DataFrame(columns=['codigo', 'data'] + VARS)
    sys.path.insert(0, os.path.join(AQUI, 'solo'))
    import d15_analise as A
    A.GRANDES = D.GRANDES
    try:
        x = A.ler(b)
    except ValueError:                      # [01/12] base sem nenhum lote extraído: pula, em vez de derrubar a análise
        return pd.DataFrame(columns=['codigo', 'data'])
    x['codigo'] = x.ponto.astype(str)
    return x.drop(columns='ponto')


def medidas(e, s):
    ok = np.isfinite(e) & np.isfinite(s)
    e, s = e[ok], s[ok]
    if len(e) < 30 or e.std() == 0 or s.std() == 0:
        return None
    return {'n': int(len(e)), 'vies': float((s - e).mean()), 'vies_pct': float(100 * (s.sum() / max(e.sum(), 1e-9) - 1)),
            'ema': float(np.abs(s - e).mean()), 'r': float(np.corrcoef(e, s)[0, 1])}


def defasagem(x, v, a0, a1):
    """0 ou −1 dia: a de maior correlação mediana por estação no primeiro período (regra 2)."""
    best, rb = 0, -9
    for lag in (0, -1):
        y = x.sort_values(['codigo', 'data']).copy()
        y['b'] = y.groupby('codigo')[f'{v}_b'].shift(lag)
        y = y[y.data.dt.year.between(a0, a1)]
        r = y.groupby('codigo').apply(lambda g: g[f'{v}_e'].corr(g.b)).median()
        if r > rb:
            best, rb = lag, r
    return best


def mensal(x, v, cols):
    g = x.groupby(['codigo', x.data.dt.year.rename('ano'), x.data.dt.month.rename('mes')])
    n = g.data.count()
    if v == 'chuva':
        m = g[cols].sum(min_count=1)
        return m[(n >= 28).to_numpy()].reset_index()
    m = g[cols].mean()
    return m[(n >= 25).to_numpy()].reset_index()


def comparar(est, sab, base, b, v, regiao):
    x = est[['codigo', 'data', v]].rename(columns={v: f'{v}_e'}).merge(
        sab[['codigo', 'data', v]].rename(columns={v: f'{v}_s'}), on=['codigo', 'data']).merge(
        base[['codigo', 'data', v]].rename(columns={v: f'{v}_b'}), on=['codigo', 'data'])
    if x.empty:
        return [], None
    lag = 0
    if v == 'chuva':
        a0 = max(1981, BASES[b][0])
        lag = defasagem(x, v, a0, a0 + 19)
        x = x.sort_values(['codigo', 'data'])
        x[f'{v}_b'] = x.groupby('codigo')[f'{v}_b'].shift(lag)
    x = x.dropna()
    x = x.merge(regiao, on='codigo')
    L = []
    mm = mensal(x, v, [f'{v}_e', f'{v}_s', f'{v}_b']).merge(regiao, on='codigo')
    for escala, t in (('diário', x.assign(ano=x.data.dt.year)), ('mensal', mm)):
        for per, a0, a1 in PERIODOS:
            tt = t[t.ano.between(a0, a1)]
            for reg, g in [('Brasil', tt)] + list(tt.groupby('regiao')):
                ms, mb = medidas(g[f'{v}_e'].to_numpy(), g[f'{v}_s'].to_numpy()), medidas(g[f'{v}_e'].to_numpy(), g[f'{v}_b'].to_numpy())
                if ms and mb:
                    L.append({'base': b, 'variavel': v, 'escala': escala, 'periodo': per, 'regiao': reg, 'n': ms['n'],
                              **{f'sab_{k}': ms[k] for k in ('vies', 'vies_pct', 'ema', 'r')},
                              **{f'base_{k}': mb[k] for k in ('vies', 'vies_pct', 'ema', 'r')}})
    return L, lag


def a_frente(r, v):
    """Regra 4: correlação maior e |viés| não maior em mais de 2 pontos (precipitação, radiação: %) ou 0,2 °C."""
    if v in ('chuva', 'rs'):
        return r.sab_r > r.base_r and abs(r.sab_vies_pct) <= abs(r.base_vies_pct) + 2
    return r.sab_r > r.base_r and abs(r.sab_vies) <= abs(r.base_vies) + 0.2


NOME = {'chuva': 'precipitação', 'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar', 'rs': 'radiação solar'}


def analise():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = D.GRANDES
        d17_pixels.restaurar()
    meta, est = D.estacoes_diario()
    est = est.rename(columns={'chuva': 'chuva'})
    sab = D.sab_diario()
    regiao = meta[['codigo', 'regiao']].astype({'codigo': str})
    est['codigo'] = est.codigo.astype(str)
    L, lags = [], {}
    for b in BASES:
        base = ler_base(b)
        if base.empty:
            print(f'   {b}: sem dados (pulado)', flush=True)
            continue
        for v in VARS:
            if v not in base.columns or base[v].notna().sum() == 0:
                continue
            l, lag = comparar(est, sab, base, b, v, regiao)
            L += l
            if v == 'chuva':
                lags[b] = lag
            print(f'   {b} {v}: {len(l)} linhas', flush=True)
    R = pd.DataFrame(L)
    os.makedirs(D.SAIDA, exist_ok=True)
    R.round(4).to_csv(os.path.join(D.SAIDA, 'bases_medidas.csv'), index=False)
    txt = relato(R, lags)
    open(os.path.join(D.SAIDA, 'BASES.md'), 'w', encoding='utf-8').write(txt)
    print(txt)


def relato(R, lags):
    L = ['# D23 emenda 1: SAB × outras bases nas 626 estações do INMET (mesma amostra em cada par)', '',
         'Ressalva: em 1961–2025 o BR-DWGD (a base do SAB) foi feito com estas estações; a comparação justa é a de 2026.',
         f'Defasagem do dia da precipitação (regra 2): {", ".join(f"{b} {l:+d}" for b, l in lags.items())}.', '']
    B = R[R.regiao == 'Brasil']
    for v in VARS:
        x = B[B.variavel == v]
        if x.empty:
            continue
        L += [f'## {NOME[v].capitalize()}', '', '| Base | Período | Escala | Dias/meses | r SAB | r base | viés SAB | viés base | SAB à frente? |',
              '|---|---|---|---|---|---|---|---|---|']
        for r in x.sort_values(['base', 'periodo', 'escala']).itertuples():
            vs = f'{r.sab_vies_pct:+.0f}%' if v in ('chuva', 'rs') else f'{r.sab_vies:+.2f} °C'
            vb = f'{r.base_vies_pct:+.0f}%' if v in ('chuva', 'rs') else f'{r.base_vies:+.2f} °C'
            L.append(f'| {r.base} | {r.periodo} | {r.escala} | {r.n} | {r.sab_r:.2f} | {r.base_r:.2f} | {vs} | {vb} | '
                     f'{"✅" if a_frente(r, v) else "❌"} |')
        L.append('')
    L += ['## Decisão (regra 4 da emenda 1, fixada antes; descritiva)', '']
    for v in VARS:
        x = B[(B.variavel == v) & (B.periodo == '2026')]
        if x.empty:
            continue
        for esc in ('diário', 'mensal'):
            y = x[x.escala == esc]
            n = sum(a_frente(r, v) for r in y.itertuples())
            L.append(f'- {NOME[v]}, {esc}, 2026: o SAB fica à frente de {n} de {len(y)} bases '
                     f'({", ".join(r.base for r in y.itertuples() if a_frente(r, v)) or "nenhuma"}).')
    return '\n'.join(L) + '\n'


def sintetico():
    rng = np.random.default_rng(3)
    n = 400
    datas = pd.date_range('2026-01-01', periods=n)
    e = pd.DataFrame({'codigo': '1', 'data': datas, 'chuva': rng.gamma(0.5, 8, n)})
    s = e.assign(chuva=e.chuva * 1.0 + rng.normal(0, 1, n))
    b = e.assign(chuva=e.chuva.shift(1).fillna(0) * 1.3 + rng.normal(0, 3, n))   # dia trocado, +30% e mais ruído
    reg = pd.DataFrame({'codigo': ['1'], 'regiao': ['Sul']})
    BASES['teste'] = (2026, 2026)
    l, lag = comparar(e, s, b, 'teste', 'chuva', reg)
    assert lag == -1, lag                                      # recupera a defasagem
    r = pd.DataFrame(l)
    r = r[(r.regiao == 'Brasil') & (r.escala == 'diário')].iloc[0]
    assert abs(r.base_vies_pct - 30) < 8 and r.base_r > 0.8, r   # +30% plantado (± ruído de ~4%), r alto
    assert a_frente(r, 'chuva')                                 # o SAB (sem viés) fica à frente
    del BASES['teste']
    # [01/12] base sem nenhum lote extraído não derruba a análise
    import tempfile
    g0 = D.GRANDES
    D.GRANDES = tempfile.mkdtemp()
    assert ler_base('gldas20').empty
    D.GRANDES = g0
    print('✅ teste sintético do D23 emenda 1: ok (defasagem recuperada; viés de +30% medido; base vazia pulada)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D23B_SINTETICO') != '1':
        {'extrair': extrair, 'analise': analise}[sys.argv[1]]()
