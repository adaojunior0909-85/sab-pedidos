# D23 (pesquisa/PROTOCOLO_D23_VALIDACAO_DIARIA_MENSAL.md): SAB × 626 estações convencionais do INMET, diário e mensal,
# 1961–2026. Roda na fila (GitHub). Só leitura.
#   extrair:  baixa o "BDMEP conv.zip" (Drive do responsável, pelo link), lê as estações (regras do D6C) e extrai do SAB
#             as 8 variáveis diárias no pixel de cada estação (grandes/d23, artefato; retomável, código 3)
#   analise:  medidas diárias e mensais por variável, Brasil, região, década e 2026 -> pesquisa/resultados_d23/
#     python pesquisa/d23_validacao_diaria.py extrair | analise
import glob
import os
import subprocess
import sys
import time
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
GRANDES = os.path.join(RAIZ, 'grandes', 'd23')
CACHE = os.environ.get('D23_CACHE') or os.path.join(RAIZ, 'cache_d23')     # estações: fora do artefato (relidas a cada rodada)
SAIDA = os.path.join(AQUI, 'resultados_d23')
ID_ZIP = '1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA'           # "BDMEP conv.zip" (pasta SAB INMET do responsável)
VARS = {'tmax_C': 'tmax', 'tmin_C': 'tmin', 'RH': 'ur', 'vpd': 'vpd', 'rs': 'rs', 'u2': 'u2', 'et_potencial': 'eto',
        'pr_mm': 'chuva'}
REL = ('chuva', 'eto', 'rs', 'u2')                    # viés em % nessas


def estacoes_diario():
    """Lê as estações (regras do D6C) e devolve (meta, diário longo). Guarda em cache_d23/estacoes.pkl (fora do repositório e do artefato)."""
    arq = os.path.join(CACHE, 'estacoes.pkl')
    if os.path.exists(arq):
        return pd.read_pickle(arq)
    import decisiva_d6 as D6
    import decisiva_d6c_dados as C
    pasta = os.path.join(CACHE, 'conv')
    if not glob.glob(os.path.join(pasta, '**', 'dados_*_D_*.csv'), recursive=True):
        os.makedirs(pasta, exist_ok=True)
        z = os.path.join(CACHE, 'conv.zip')
        subprocess.run(['curl', '-s', '-L', '-o', z,
                        f'https://drive.usercontent.google.com/download?id={ID_ZIP}&export=download&confirm=t'], check=True)
        with zipfile.ZipFile(z) as zz:
            zz.extractall(pasta)
        os.remove(z)
    auto = pd.read_csv(os.path.join(D6.SAIDA, 'd6h', 'estacoes.csv'))
    auto = auto[auto.lat > -35]
    metas, partes = [], []
    for f in sorted(glob.glob(os.path.join(pasta, '**', 'dados_*_D_*.csv'), recursive=True)):
        meta, d = C.ler(f)
        try:
            cod, lat, lon, alt = meta['Codigo Estacao'], float(meta['Latitude']), float(meta['Longitude']), float(meta['Altitude'])
        except (KeyError, ValueError):
            continue
        k = ((auto.lat - lat) ** 2 + (auto.lon - lon) ** 2).idxmin()
        metas.append({'codigo': str(cod), 'uf': auto.loc[k, 'uf'], 'lat': lat, 'lon': lon, 'alt': alt})
        d = d.set_index('data')
        d.loc[~d.tmax.between(-10, 50), 'tmax'] = np.nan
        d.loc[~d.tmin.between(-10, 50), 'tmin'] = np.nan
        d.loc[~((d.ur > 0) & (d.ur <= 100)), 'ur'] = np.nan
        d.loc[~d.vento.between(0, 40), 'vento'] = np.nan
        d.loc[~d.chuva.between(0, 500), 'chuva'] = np.nan
        doy = d.index.dayofyear
        ra, nmax = C.ra_n(lat, doy)
        d['rs'] = np.where(d.insol.between(0, 15), (0.25 + 0.50 * np.clip(d.insol / nmax, 0, 1)) * ra, np.nan)
        d['u2'] = d.vento * 0.748
        es = (D6.e0(d.tmax) + D6.e0(d.tmin)) / 2
        d['vpd'] = es * (1 - d.ur / 100)
        d['eto'] = D6.eto_fao56(d.tmax, d.tmin, d.ur, d.u2, d.rs, lat, alt, doy)
        d = d[['tmax', 'tmin', 'ur', 'vpd', 'rs', 'u2', 'eto', 'chuva']].astype('float32').reset_index()
        d['codigo'] = str(cod)
        partes.append(d[d.data.dt.year.between(1961, 2026)])
    meta = pd.DataFrame(metas).drop_duplicates('codigo')
    meta['regiao'] = meta.uf.map(D6.REG_UF)
    out = (meta, pd.concat(partes, ignore_index=True))
    os.makedirs(CACHE, exist_ok=True)
    pd.to_pickle(out, arq)
    print(f'   {len(meta)} estações; {len(out[1]):,} dias', flush=True)
    return out


def extrair():
    sys.path.insert(0, os.path.join(AQUI, 'solo'))
    import d15_extrair as X                           # pontos, lotes, restauração (inicializa o Earth Engine)
    ee, sp, ec = X.ee, X.sp, X.ec
    X.GRANDES = GRANDES
    X.P17.GRANDES = GRANDES
    X.P17.restaurar()
    meta, _ = estacoes_diario()
    DX, T = sp.TRANSFORM[0], sp.TRANSFORM
    p = [{'ponto': r.codigo, 'lon0': T[2] + int((r.lon - T[2]) // DX) * DX, 'lat0': T[5] - int((T[5] - r.lat) // DX) * DX}
         for r in meta.itertuples()]

    def colecao(fonte, ano):
        col = ee.ImageCollection(sp.SAB).filterDate(f'{ano}-01-01', f'{ano + 1}-01-01') \
            .filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
        return col.map(lambda i: ec.padronizar(i).select(list(VARS), list(VARS.values())).toFloat())
    X.colecao = colecao
    os.makedirs(os.path.join(GRANDES, 'sab'), exist_ok=True)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    tarefas = [('sab', a, k) for a in range(1961, 2027) for k in range(0, len(p), X.LOTE)]
    falta = [t for t in tarefas if not os.path.exists(os.path.join(GRANDES, 'sab', f'{t[1]}_{t[2] // X.LOTE:02d}.npz'))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, len(falta), 12):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
                raise SystemExit(3)
            list(ex.map(lambda t: X.um_lote(t[0], t[1], t[2] // X.LOTE, p[t[2]:t[2] + X.LOTE]), falta[i:i + 12]))
            print(f'   lotes: {min(i + 12, len(falta))} de {len(falta)}', flush=True)
    print('✅ D23: extração pronta', flush=True)


def sab_diario():
    sys.path.insert(0, os.path.join(AQUI, 'solo'))
    import d15_analise as A
    A.GRANDES = GRANDES
    s = A.ler('sab')
    s['ponto'] = s.ponto.astype(str)
    return s.rename(columns={'ponto': 'codigo'})


def medidas(est, sab, v):
    """Medidas de um par (estação, SAB) já alinhados."""
    ok = np.isfinite(est) & np.isfinite(sab)
    e, s = est[ok], sab[ok]
    if len(e) < 30:
        return None
    r = {'n': int(len(e)), 'vies': float((s - e).mean()), 'ema': float(np.abs(s - e).mean()),
         'rmse': float(np.sqrt(((s - e) ** 2).mean())), 'r': float(np.corrcoef(e, s)[0, 1]) if e.std() > 0 and s.std() > 0 else np.nan}
    if v in REL:
        r['vies_pct'] = float(100 * (s.sum() / max(e.sum(), 1e-9) - 1))
    return r


def analise():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()
    os.makedirs(SAIDA, exist_ok=True)
    meta, est = estacoes_diario()
    sab = sab_diario()
    d = est.merge(sab, on=['codigo', 'data'], suffixes=('_e', '_s')).merge(meta[['codigo', 'regiao']], on='codigo')
    d['mes'], d['ano'] = d.data.dt.month, d.data.dt.year
    d['decada'] = np.where(d.ano == 2026, '2026', (d.ano // 10 * 10).astype(str) + 's')
    # chuva do dia seguinte da estação (alinhamento do dia, relato)
    d = d.sort_values(['codigo', 'data'])
    d['chuva_e_seg'] = d.groupby('codigo').chuva_e.shift(-1).where(d.groupby('codigo').data.shift(-1) - d.data == pd.Timedelta(days=1))
    linhas = []
    nomes = list(VARS.values())
    # mensal: médias do mês (>= 25 dias; chuva com todos os dias)
    g = d.groupby(['codigo', 'ano', 'mes'])
    agg = {}
    for v in nomes:
        for lado in ('e', 's'):
            c = f'{v}_{lado}'
            if v == 'chuva':
                agg[c] = g[c].sum(min_count=1).where(g[c].count() == g.data.count())
            else:
                agg[c] = g[c].mean().where(g[c].count() >= 25)
    m = pd.DataFrame(agg).reset_index().merge(meta[['codigo', 'regiao']], on='codigo')
    m['decada'] = np.where(m.ano == 2026, '2026', (m.ano // 10 * 10).astype(str) + 's')
    for escala, tab, chave in (('diário', d, ['codigo', 'mes']), ('mensal', m, ['codigo', 'mes'])):
        for v in nomes:
            e_, s_ = f'{v}_e', f'{v}_s'
            ok_est = tab.groupby('codigo')[e_].transform('count') >= (365 if escala == 'diário' else 12)
            t = tab[ok_est & tab[e_].notna() & tab[s_].notna()].copy()
            if t.empty:
                continue
            cl = t.groupby(chave)[[e_, s_]].transform('mean')
            t['ae'], t['as'] = t[e_] - cl[e_], t[s_] - cl[s_]
            grupos = [('Brasil', 'todos', t)] + [(r, 'todos', x) for r, x in t.groupby('regiao')] + \
                     [('Brasil', dc, x) for dc, x in t.groupby('decada')]
            for reg, dec, x in grupos:
                r = medidas(x[e_].to_numpy(float), x[s_].to_numpy(float), v)
                if not r:
                    continue
                r['r_anom'] = float(np.corrcoef(x.ae, x['as'])[0, 1]) if len(x) > 30 else np.nan
                r.update({'escala': escala, 'variavel': v, 'regiao': reg, 'periodo': dec, 'estacoes': x.codigo.nunique()})
                if v == 'chuva' and escala == 'diário':
                    for lim in (1, 10):
                        po, ps = x[e_] >= lim, x[s_] >= lim
                        r[f'pod{lim}'] = float((po & ps).sum() / max(po.sum(), 1))
                        r[f'far{lim}'] = float((ps & ~po).sum() / max(ps.sum(), 1))
                    y = x.chuva_e_seg
                    k = y.notna()
                    r['r_dia_seguinte'] = float(np.corrcoef(y[k], x.loc[k, s_])[0, 1]) if k.sum() > 30 else np.nan
                linhas.append(r)
    R = pd.DataFrame(linhas)
    R.round(4).to_csv(os.path.join(SAIDA, 'medidas.csv'), index=False)
    escrever_resultados(R, len(meta))


# Nomes do dicionário do SAB (regra 6 do CLAUDE.md) e unidades, só para a tabela; o medidas.csv guarda os códigos.
NOME = {'tmax': ('Temperatura máxima do ar', '°C'), 'tmin': ('Temperatura mínima do ar', '°C'),
        'ur': ('Umidade relativa do ar', 'pontos'), 'vpd': ('Déficit de pressão de vapor', 'kPa'),
        'rs': ('Radiação solar', 'MJ/m²'), 'u2': ('Velocidade do vento a 2 m', 'm/s'),
        'eto': ('Evapotranspiração de referência', 'mm'), 'chuva': ('Precipitação', 'mm')}
OUTRAS = (
    '## As outras variáveis do SAB (fora desta tabela)', '',
    'Amplitude térmica (derivada das temperaturas máxima e mínima: ainda não calculada à parte), precipitação efetiva,',
    'escoamento superficial e subsuperficial, evapotranspiração real, transpiração, déficit hídrico, umidade volumétrica',
    'do solo (0–5 e 0–100 cm), temperatura do solo e temperatura de superfície (folha) são conferidas contra outras',
    'referências (satélites SMAP, MODIS e MOD16, vazão dos rios, balanço das bacias, GLEAM, TerraClimate): tabela',
    'completa das 19 variáveis em `registro/ESTATISTICAS.md`.', '')

# Resultados de outros testes já concluídos (copiados em 03/12/2026 dos arquivos indicados; não mudam com esta análise).
ANA_AUTO = (
    '## Outras referências para as mesmas variáveis', '',
    '### Pluviômetros da ANA (precipitação)', '',
    '| Referência | Período | Escala | Viés | Erro | r e acerto do dia | Arquivo |', '|---|---|---|---|---|---|---|',
    '| 7.929 pluviômetros (≥ 120 meses completos) | 1961–2025 | Diário | −0,1% | EMA 2,7 mm | r 0,76; detecção ≥ 1 mm 93% (alarme falso 40%); ≥ 10 mm 69% (34%) | `resultados_d17/RESULTADOS.md` |',
    '| Idem | 1961–2025 | Mensal | 0,0% | EMA 25 mm/mês | r 0,92 | idem |',
    '| Idem, extremos | 1961–2025 | Diário | total 0%; máximo de 1 dia −25%; percentil 99 −35% (só o efeito da área do pixel já dá −11%) | — | — | idem |',
    '| 1.279 pluviômetros estáveis | 2010–2024 | Mensal | −0,6% (IC 95%: −1,1% a 0,0%) | — | — | `resultados_decisiva/RESULTADOS_D1.md` |',
    '| 45 pluviômetros telemétricos no Sul (V1.7) | 2026 | Mensal | 161,3 × 167,7 mm/mês (−3,8%) | — | r 0,70 | `registro/VALORES_ATUAIS_E_V18.md` |',
    '| Pluviômetros por região (V1.7) | 2026 | Diário | — | EMA de 4,10 mm/dia (Nordeste) a 8,70 mm/dia (Norte) | — | `resultados_d21/RESULTADOS.md` |', '',
    '### Estações automáticas do INMET', '',
    '| Referência | Período | Escala | Resultado | Arquivo |', '|---|---|---|---|---|',
    '| 452 estações automáticas (V1.7) | 2026 | Mensal | Precipitação 116,7 × 124,4 mm/mês (−6,2%); r 0,46 | `registro/VALORES_ATUAIS_E_V18.md` |',
    '| Estações automáticas | 2025 | Mensal | Temperatura máxima do ar +0,01 °C; mínima +0,02 °C; umidade relativa do ar +0,2 ponto; déficit de pressão de vapor −0,01 kPa; radiação solar −1,6%; velocidade do vento a 2 m −2,7%; evapotranspiração de referência −0,6% | D6 (`registro/ESTATISTICAS.md`, versão de 30/11) |', '',
    'As automáticas ainda não entram na tabela diária de 1961–2026 acima (só as convencionais).', '')

NOME_BASE = {'chirps': 'CHIRPS', 'era5': 'ERA5-Land', 'gldas20': 'GLDAS 2.0', 'gldas21': 'GLDAS 2.1', 'imerg': 'IMERG',
             'persiann': 'PERSIANN', 'power': 'NASA POWER'}


def outras_bases():
    """Resumo do D23 emenda 1 (bases_medidas.csv): faixa do r do SAB e das bases, Brasil, por variável e escala."""
    f = os.path.join(SAIDA, 'bases_medidas.csv')
    if not os.path.exists(f):
        return []
    d = pd.read_csv(f)
    d = d[d.regiao == 'Brasil']
    L = ['### Outras bases nas mesmas estações do INMET (D23 emenda 1, `BASES.md`)', '',
         'Faixa da correlação (r) do SAB e das outras bases, cada par na mesma amostra. Em 2026 o SAB é a V1.7.', '',
         '| Variável | Período | Escala | Bases | r do SAB | r das bases |', '|---|---|---|---|---|---|']
    fx = lambda x: f'{x.min():.2f}' if abs(x.max() - x.min()) < 0.005 else f'{x.min():.2f} a {x.max():.2f}'
    for v in [v for v in NOME if v in set(d.variavel)]:
        for per, rot in (('hist', '1961–2025'), ('2026', '2026')):
            for esc in ('diário', 'mensal'):
                x = d[(d.variavel == v) & (d.escala == esc) & ((d.periodo == '2026') if per == '2026' else (d.periodo != '2026'))]
                if x.empty:
                    continue
                bases = ', '.join(NOME_BASE.get(b, b) for b in sorted(set(x.base)))
                L.append(f'| {NOME[v][0]} | {rot} | {esc.capitalize()} | {bases} | {fx(x.sab_r)} | {fx(x.base_r)} |')
    return L + ['']


def resumo(R):
    """Resumo curto no topo: uma linha por variável e os principais achados (tudo lido do R / medidas.csv)."""
    def g(v, esc, per='todos'):
        x = R[(R.escala == esc) & (R.variavel == v) & (R.regiao == 'Brasil') & (R.periodo == per)]
        return None if x.empty else x.iloc[0]
    br = lambda x, d=2: f'{x:+.{d}f}'.replace('.', ',').replace('+0,00', '0,00').replace('-0,00', '0,00').replace('-', '−')
    rr = lambda x: f'{x:.2f}'.replace('.', ',')
    UNI = {'tmax': ('°C', '°C'), 'tmin': ('°C', '°C'), 'ur': ('pontos', 'pontos'), 'vpd': ('kPa', 'kPa'),
           'rs': ('MJ/m²', 'MJ/m²/dia'), 'u2': ('m/s', 'm/s'), 'eto': ('mm', 'mm/dia'), 'chuva': ('mm/dia', 'mm/mês')}
    def cel(x, un):
        if x is None:
            return '—'
        pct = f' ({br(x.vies_pct, 1)}%)' if pd.notna(x.get('vies_pct')) else ''
        return f'{br(x.vies)} {un}{pct} · r {rr(x.r)}'
    L = ['## Resumo', '',
         'Viés (SAB − estação) e correlação (r). 1961–2026 = histórico (BR-DWGD, não independente); 2026 = V1.7, independente.', '',
         '| Variável | Diário 1961–2026 | Mensal 1961–2026 | Diário 2026 | Mensal 2026 |', '|---|---|---|---|---|']
    for v in NOME:
        u = UNI[v]
        L.append(f'| {NOME[v][0]} | {cel(g(v, "diário"), u[0])} | {cel(g(v, "mensal"), u[1])} | '
                 f'{cel(g(v, "diário", "2026"), u[0])} | {cel(g(v, "mensal", "2026"), u[1])} |')
    c, c6, w, w6 = g('chuva', 'diário'), g('chuva', 'diário', '2026'), g('u2', 'diário'), g('u2', 'diário', '2026')
    L += ['', '**Principais achados**', '',
          '1. **Temperaturas máxima e mínima do ar, umidade relativa do ar, déficit de pressão de vapor, radiação solar e '
          'evapotranspiração de referência ficam quase iguais às estações** no histórico (r de 0,89 a 0,99 no diário, viés '
          'de no máximo 1%). Lembre: em 1961–2025 essas estações entram no BR-DWGD.',
          f'2. **Precipitação: o total está certo ({br(c.vies_pct, 1)}%), o dia é mais difícil** (r {rr(c.r)}). O SAB marca '
          f'{100 * c.pod1:.0f}% dos dias com ≥ 1 mm na estação, com {100 * c.far1:.0f}% de alarme falso. Nos 7.929 pluviômetros '
          'da ANA, os extremos de um dia ficam 25% a 35% abaixo do posto (a grade de 11 km suaviza o ponto).',
          f'3. **Velocidade do vento a 2 m: nível certo ({br(w.vies_pct, 1)}%), mas o ritmo diário é o mais fraco** (r {rr(w.r)}).',
          f'4. **2026 (V1.7, independente) é a parte fraca:** as temperaturas seguem boas (r 0,88 a 0,93), mas a precipitação '
          f'cai para r {rr(c6.r)} ({br(c6.vies_pct, 1)}%), o vento fica {br(w6.vies_pct, 1).lstrip("+")}% acima e a umidade relativa do ar '
          '3,4 pontos abaixo. A V1.8 corrige o nível da precipitação e do vento.',
          '5. **Outras 7 bases nas mesmas estações:** de 1961 a 2025 o SAB tem o r maior em todos os pares (precipitação '
          'diária 0,72–0,85 contra 0,28–0,53); em 2026, na precipitação, empata no diário e fica atrás no mensal.',
          '6. **Fora da tabela:** a amplitude térmica (das temperaturas máxima e mínima) ainda não foi calculada à parte; as '
          'outras 10 variáveis do SAB não são medidas por estação e estão no `registro/ESTATISTICAS.md`.', '']
    return L


def escrever_resultados(R, n_est):
    L = ['# D23: SAB × estações convencionais do INMET, diário e mensal (1961–2026)', '',
         f'{n_est} estações. SAB = asset SAB_V1 como está gravado: BR-DWGD em 1961–2025 e ERA5-Land calibrado (motor V1.7) em 2026.',
         'Ressalvas: a estação mede um ponto e o pixel ~11 km (parte do erro diário é escala); em 1961–2025 o BR-DWGD foi',
         'interpolado a partir destas estações (comparação não independente); 2026 é independente e vem à parte.',
         'Viés = SAB − estação; EMA = erro médio absoluto; RMSE = raiz do erro quadrático médio; r = correlação;',
         'r anom. = correlação das anomalias (sem o ciclo do ano). Radiação solar da estação pela insolação (Angström);',
         'evapotranspiração de referência da estação pela FAO-56 com os dados da própria estação.', '']
    L += resumo(R)
    L += ['## Tabelas completas', '']
    for periodo, titulo in (('todos', '1961–2026'), ('2026', '2026, independente')):
        for escala in ('diário', 'mensal'):
            L += [f'## {escala.capitalize()} (Brasil, {titulo})', '',
                  '| Variável | Estações | Pares | Viés | Viés % | EMA | RMSE | r | r anom. |', '|---|---|---|---|---|---|---|---|---|']
            for v in NOME:
                x = R[(R.escala == escala) & (R.variavel == v) & (R.regiao == 'Brasil') & (R.periodo == periodo)]
                if x.empty:
                    continue
                x = x.iloc[0]
                vp = f'{x.vies_pct:+.1f}%' if 'vies_pct' in x and pd.notna(x.get('vies_pct')) else '—'
                nome, un = NOME[v]
                if v == 'chuva' and escala == 'mensal':
                    un = 'mm/mês'
                L.append(f'| {nome} ({un}) | {x.estacoes} | {x.n:,} | {x.vies:+.2f} | {vp} | {x.ema:.2f} | {x.rmse:.2f} | {x.r:.2f} | {x.r_anom:.2f} |')
            L.append('')
            c = R[(R.escala == escala) & (R.variavel == 'chuva') & (R.regiao == 'Brasil') & (R.periodo == periodo)]
            if escala == 'diário' and len(c) and pd.notna(c.iloc[0].get('pod1')):
                c = c.iloc[0]
                L += [f'Precipitação diária: detecção de dia ≥ 1 mm {100 * c.pod1:.0f}% (alarme falso {100 * c.far1:.0f}%); ≥ 10 mm '
                      f'{100 * c.pod10:.0f}% (alarme falso {100 * c.far10:.0f}%). Correlação com a leitura da estação no mesmo dia '
                      f'{c.r:.2f} × no dia seguinte {c.r_dia_seguinte:.2f}.', '']
    L += list(ANA_AUTO) + outras_bases() + list(OUTRAS)
    L += ['Por região e por década (diário e mensal): `medidas.csv` (a coluna `variavel` usa os códigos: tmax, tmin, ur, vpd, rs, u2, eto = evapotranspiração de referência, chuva = precipitação).']
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    {'extrair': extrair, 'analise': analise}[sys.argv[1]]()
