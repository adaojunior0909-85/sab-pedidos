# D10, etapa 2 (pesquisa/PROTOCOLO_D10_EMENDAS.md, seções 5 a 8, fixadas em 30/11/2026 antes de qualquer resultado):
# degraus no histórico do SAB nas 8 variáveis medidas nas estações (Tmax, Tmin, UR, VPD, radiação solar, vento a 2 m,
# ETo e precipitação). Escrita em 02/12/2026 com o "pode" do responsável (12h33, Brasília). Só leitura no Earth Engine.
#   grade:   SAB, TerraClimate (F2) e ERA5-Land (F5, DAILY_AGGR) no ponto de cada estação, mês a mês:
#            convencionais (S2, BDMEP) 1961–2026 e automáticas (S1, INMET) 2000–2026 -> grandes/d10 (artefato; código 3)
#   analise: D = SAB − referência (Tmax, Tmin, UR, VPD) ou ln(SAB ÷ referência) (radiação, vento, ETo, precipitação),
#            sem o ciclo do ano; EA (2026 × os mesmos meses de 2021–2025) e EC (Pettitt + SNHT, α = 0,01, n efetivo
#            pela autocorrelação de ordem 1, as duas datas a ± 12 meses); decisão da seção 6; correção e validação
#            cruzada da seção 7 só para DADOS -> pesquisa/resultados_d10/ETAPA2.md e CSVs
#   (sem argumento: grade e depois análise)
# Fora desta etapa (ditas no relatório): as 11 variáveis sem estação (precisam das referências de grade por região),
# os pluviômetros da ANA (S3) e as famílias F1, F3, F4, F6 e F7.
import calendar
import glob
import json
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
sys.path.insert(0, PESQ)
GRANDES = os.path.join(RAIZ, 'grandes', 'd10')
SAIDA = os.path.join(PESQ, 'resultados_d10')
DEC = os.path.join(PESQ, 'resultados_decisiva')
SEMENTE = 20261130
ULTIMO_MES_ERA5_2026 = 10     # último mês inteiro de ERA5 no SAB de 2026 congelado (ERA5 até 23/11; pesquisa/resultados_cascata/dias.json)
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
# variável: (banda do SAB, aditiva?, tolerância T da seção 6; nas razões T em fração)
VARS = {'tmax': ('tmax_C', True, 0.5), 'tmin': ('tmin_C', True, 0.5), 'ur': ('RH', True, 3.0),
        'vpd': ('vpd', True, 0.1), 'rs': ('rs', False, 0.05), 'u2': ('u2', False, 0.10),
        'eto': ('et_potencial', False, 0.05), 'chuva': ('pr_mm', False, 0.05)}
NOME = {'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar', 'ur': 'umidade relativa do ar',
        'vpd': 'déficit de pressão de vapor', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
        'eto': 'evapotranspiração de referência', 'chuva': 'precipitação'}
UNID = {'tmax': '°C', 'tmin': '°C', 'ur': 'p.p.', 'vpd': 'kPa'}
FAMILIAS = {'S1': 'estações automáticas do INMET', 'S2': 'estações convencionais do INMET (BDMEP)',
            'F2': 'TerraClimate', 'F5': 'ERA5-Land'}
ALFA, JANELA_MESES, MIN_ANOS_LADO = 0.01, 12, 6


# ------------------------------------------------------------------ estações
def estacoes():
    c = pd.read_csv(os.path.join(DEC, 'd6c', 'estacoes.csv'))
    c = c.assign(codigo='c:' + c.codigo.astype(str), rede='S2')
    a = pd.concat([pd.read_csv(os.path.join(DEC, 'd6h', 'estacoes.csv')),
                   pd.read_csv(os.path.join(SAIDA, 'inmet', 'estacoes.csv'))]).drop_duplicates('codigo')
    a = a.assign(codigo='a:' + a.codigo.astype(str), rede='S1')
    e = pd.concat([c, a], ignore_index=True)[['codigo', 'rede', 'lat', 'lon', 'alt', 'regiao']]
    return e[e.regiao.isin(REGIOES) & e.lat.notna() & e.lon.notna()].reset_index(drop=True)


def mensal_estacoes():
    c = pd.read_csv(os.path.join(DEC, 'd6c', 'mensal_1961_2026.csv.gz'))
    c['codigo'] = 'c:' + c.codigo.astype(str)
    arqs = sorted(glob.glob(os.path.join(DEC, 'd6h', 'mensal_*.csv')) + glob.glob(os.path.join(SAIDA, 'inmet', 'mensal_*.csv')))
    a = pd.concat(pd.read_csv(x) for x in arqs)
    a['codigo'] = 'a:' + a.codigo.astype(str)
    return pd.concat([c, a], ignore_index=True).drop_duplicates(['codigo', 'ano', 'mes'], keep='last')


# ------------------------------------------------------------------ grade (Earth Engine)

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

_RESTAURADO = []


def restaurar():
    """Junta os artefatos grandes-* anteriores (só no GitHub), como a cascata."""
    if os.environ.get('GITHUB_ACTIONS') != 'true' or _RESTAURADO:
        return
    _RESTAURADO.append(1)                                       # [02/12, auditoria item 10] baixa uma vez só
    repo = os.environ['GITHUB_REPOSITORY']
    r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts?per_page=100'], capture_output=True, text=True)
    arts = [a for a in json.loads(r.stdout or '{}').get('artifacts', []) if a['name'].startswith('grandes-') and not a['expired']]
    for a in sorted(arts, key=lambda a: a['created_at'], reverse=True):
        z = os.path.join(RAIZ, 'grandes', 'art.zip')
        os.makedirs(os.path.dirname(z), exist_ok=True)
        if not baixar_artefato(repo, a['id'], z):
            print(f'artefato {a["id"]} não baixou depois de 4 tentativas; segue sem ele', flush=True)
            continue
        with zipfile.ZipFile(z) as zz:
            for nome in zz.namelist():
                if nome.split('/')[0] == 'd10' and not os.path.exists(os.path.join(RAIZ, 'grandes', nome)):
                    zz.extract(nome, os.path.join(RAIZ, 'grandes'))
        os.remove(z)


def grade():
    import ee
    import validar_2026_independente as v                       # inicializa o Earth Engine; v.sab(ini, fim)
    restaurar()
    os.makedirs(GRANDES, exist_ok=True)
    est = estacoes()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    tc_col = ee.ImageCollection('IDAHO_EPSCOR/TERRACLIMATE')
    ult_tc = int(ee.Date(tc_col.aggregate_max('system:time_start')).format('YYYY').getInfo())
    e5 = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR')

    def era_dia(i):
        t = i.select('temperature_2m').subtract(273.15)
        td = i.select('dewpoint_temperature_2m').subtract(273.15)
        tx = i.select('temperature_2m_max').subtract(273.15)
        tn = i.select('temperature_2m_min').subtract(273.15)
        ur = td.expression('100 * exp(17.625 * Td / (243.04 + Td)) / exp(17.625 * T / (243.04 + T))', {'T': t, 'Td': td})
        es = tx.expression('0.3054 * (exp(17.27 * a / (a + 237.3)) + exp(17.27 * b / (b + 237.3)))', {'a': tx, 'b': tn})
        return ee.Image.cat([tx.rename('tmax'), tn.rename('tmin'), ur.rename('ur'),
                             es.multiply(ee.Image(1).subtract(ur.divide(100))).rename('vpd'),
                             i.select('u_component_of_wind_10m').hypot(i.select('v_component_of_wind_10m'))
                             .multiply(0.748).rename('u2'),
                             i.select('surface_solar_radiation_downwards_sum').divide(1e6).rename('rs'),
                             i.select('total_precipitation_sum').multiply(1000).rename('chuva')])

    for ano in range(1961, 2027):
        arq = os.path.join(GRANDES, f'grade_{ano}.csv.gz')
        if os.path.exists(arq):
            continue
        if time.time() > limite:
            print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
            raise SystemExit(3)
        t0 = time.time()
        e_ano = est[(est.rede == 'S2') | (ano >= 2000)]
        pts = [ee.Feature(ee.Geometry.Point([float(r.lon), float(r.lat)]), {'codigo': r.codigo}) for r in e_ano.itertuples()]
        bandas = []
        for m in range(1, 13):
            ini = ee.Date.fromYMD(ano, m, 1)
            fim = ini.advance(1, 'month')
            nd = calendar.monthrange(ano, m)[1]
            sab = v.sab(ini, fim)
            for var, (b, _, _) in VARS.items():
                col = sab.select(b)
                bandas.append((col.sum() if var == 'chuva' else col.mean()).rename(f'br_{var}_{m}'))
            if ano == 2026 and m > ULTIMO_MES_ERA5_2026:
                continue                                    # [02/12, auditoria item 1] sem ERA5 inteiro: mês fora
            er = e5.filterDate(ini, fim).map(era_dia)
            for var in ('tmax', 'tmin', 'ur', 'vpd', 'u2', 'rs'):
                bandas.append(er.select(var).mean().rename(f'era5_{var}_{m}'))
            bandas.append(er.select('chuva').sum().rename(f'era5_chuva_{m}'))
            if ano <= ult_tc:
                tc = tc_col.filterDate(ini, fim).first()
                tx, tn = tc.select('tmmx').multiply(0.1), tc.select('tmmn').multiply(0.1)
                es = tx.expression('0.3054 * (exp(17.27 * a / (a + 237.3)) + exp(17.27 * b / (b + 237.3)))', {'a': tx, 'b': tn})
                bandas += [tx.rename(f'tc_tmax_{m}'), tn.rename(f'tc_tmin_{m}'),
                           tc.select('vap').multiply(0.001).divide(es).multiply(100).rename(f'tc_ur_{m}'),
                           tc.select('vpd').multiply(0.01).rename(f'tc_vpd_{m}'),
                           tc.select('vs').multiply(0.01 * 0.748).rename(f'tc_u2_{m}'),
                           tc.select('srad').multiply(0.1 * 0.0864).rename(f'tc_rs_{m}'),
                           tc.select('pet').multiply(0.1 / nd).rename(f'tc_eto_{m}'),
                           tc.select('pr').rename(f'tc_chuva_{m}')]
        img = ee.Image.cat(bandas).toFloat()
        linhas = []
        for k in range(0, len(pts), 200):
            sub = ee.FeatureCollection(pts[k:k + 200])
            for t in range(4):
                try:
                    r = img.reduceRegions(collection=sub, reducer=ee.Reducer.first(), scale=1000, tileScale=8).getInfo()
                    break
                except Exception as e:  # noqa: BLE001
                    print(f'   ⚠️ grade {ano}: {str(e)[:120]}', flush=True)
                    time.sleep(20 * (t + 1))
            else:
                raise RuntimeError(f'grade {ano}: 4 tentativas')
            for f in r['features']:
                p = f['properties']
                for m in range(1, 13):
                    linhas.append({'codigo': p['codigo'], 'ano': ano, 'mes': m,
                                   **{c[: -len(f'_{m}')]: p.get(c) for c in p if c.endswith(f'_{m}')
                                      and c.split('_')[0] in ('br', 'era5', 'tc')}})
        pd.DataFrame(linhas).to_csv(arq, index=False)
        print(f'   grade {ano}: {len(e_ano)} estações em {time.time() - t0:.0f} s', flush=True)
    print('✅ D10 etapa 2: grade pronta', flush=True)


# ------------------------------------------------------------------ medida (seção 5)
def montar(st, gr, est):
    """Tabela longa: codigo, rede, regiao, ano, mes, var, sab, S (estação), F2, F5."""
    p = st.merge(gr, on=['codigo', 'ano', 'mes'], how='inner').merge(est[['codigo', 'rede', 'regiao']], on='codigo')
    L = []
    for var in VARS:
        cols = {'sab': f'br_{var}', 'S': var, 'F2': f'tc_{var}', 'F5': f'era5_{var}'}
        x = p[['codigo', 'rede', 'regiao', 'ano', 'mes']].copy()
        for k, c in cols.items():
            x[k] = p[c] if c in p else np.nan
        L.append(x.assign(var=var))
    return pd.concat(L, ignore_index=True)


def diferenca(sab, ref, aditiva):
    if aditiva:
        return sab - ref
    with np.errstate(divide='ignore', invalid='ignore'):
        ok = (sab > 0) & (ref > 0)
        return np.where(ok, np.log(np.where(ok, sab, 1) / np.where(ok, ref, 1)), np.nan)


def anomalias(x, ref, aditiva):
    """D sem o ciclo do ano (anomalia pela média de cada mês do calendário, por estação)."""
    d = x.assign(D=diferenca(x.sab.to_numpy(float), x[ref].to_numpy(float), aditiva))
    d = d[np.isfinite(d.D)]
    d['D'] = d.D - d.groupby(['codigo', 'mes']).D.transform('mean')
    d['t'] = d.ano * 12 + d.mes - 1
    return d[['codigo', 'regiao', 'ano', 'mes', 't', 'D']]


def serie_regional(d):
    """Mediana das estações, mês a mês (índice t = ano*12 + mes - 1)."""
    return d.groupby('t').D.median().sort_index()


# ------------------------------------------------------------------ busca de quebra (seção 5b)
def n_efetivo(y):
    y = np.asarray(y, float)
    if len(y) < 3:
        return len(y), 0.0
    r1 = np.corrcoef(y[:-1], y[1:])[0, 1]
    r1 = 0.0 if not np.isfinite(r1) else min(max(r1, 0.0), 0.95)
    return max(len(y) * (1 - r1) / (1 + r1), 3.0), r1


def pettitt(y):
    y = np.asarray(y, float)
    n = len(y)
    s = np.sign(y[:, None] - y[None, :])
    u = np.array([s[:k + 1, k + 1:].sum() for k in range(n - 1)])
    k = int(np.argmax(np.abs(u)))
    K = abs(u[k])
    ne, _ = n_efetivo(y)
    Ke = K * (ne / n) ** 1.5                                   # K escala com n^1,5 sob H0
    p = min(1.0, 2 * np.exp(-6 * Ke ** 2 / (ne ** 3 + ne ** 2)))
    return k + 1, p                                            # primeiro índice do segmento novo


_SNHT_CRIT = {}


def snht(y):
    y = np.asarray(y, float)
    n = len(y)
    z = (y - y.mean()) / (y.std(ddof=1) or 1.0)
    cs = np.cumsum(z)
    k = np.arange(1, n)
    T = k * (cs[:-1] / k) ** 2 + (n - k) * ((cs[-1] - cs[:-1]) / (n - k)) ** 2
    kk = int(np.argmax(T))
    ne, _ = n_efetivo(y)
    ne_i = int(round(ne))
    if ne_i not in _SNHT_CRIT:                                 # valor crítico por simulação (ruído branco, n efetivo)
        rng = np.random.default_rng(SEMENTE)
        sims = []
        for _ in range(1000):
            w = rng.standard_normal(ne_i)
            zw = (w - w.mean()) / w.std(ddof=1)
            c = np.cumsum(zw)
            kw = np.arange(1, ne_i)
            sims.append((kw * (c[:-1] / kw) ** 2 + (ne_i - kw) * ((c[-1] - c[:-1]) / (ne_i - kw)) ** 2).max())
        _SNHT_CRIT[ne_i] = np.array(sims)
    Te = T[kk]
    p = float((_SNHT_CRIT[ne_i] >= Te).mean())
    return kk + 1, p


def quebras(serie, min_lado=MIN_ANOS_LADO * 12, prof=3):
    """Segmentação binária: quebra onde Pettitt e SNHT concordam (± 12 meses) com p < α; até 3 níveis."""
    out = []

    def busca(s, nivel):
        if nivel > prof or len(s) < 2 * min_lado:
            return
        y = s.to_numpy(float)
        kp, pp = pettitt(y)
        ks, ps = snht(y)
        if pp < ALFA and ps < ALFA and abs(kp - ks) <= JANELA_MESES:
            k = int(round((kp + ks) / 2))
            if k < min_lado or len(s) - k < min_lado:
                return
            out.append(int(s.index[k]))
            busca(s.iloc[:k], nivel + 1)
            busca(s.iloc[k:], nivel + 1)
    busca(serie.dropna(), 1)
    return sorted(out)


def degrau(d, tq, anos=5, n_boot=1000, semente=SEMENTE):
    """Degrau na data tq: mediana das estações estáveis (≥ 6 anos válidos de cada lado) de (média de D 5 anos depois −
    5 anos antes); IC 95% por reamostragem das estações."""
    lado_a = d[(d.t < tq)]
    lado_d = d[(d.t >= tq)]
    na = lado_a.groupby('codigo').ano.nunique()
    nd = lado_d.groupby('codigo').ano.nunique()
    estaveis = na[na >= MIN_ANOS_LADO].index.intersection(nd[nd >= MIN_ANOS_LADO].index)
    a = lado_a[(lado_a.t >= tq - anos * 12) & lado_a.codigo.isin(estaveis)].groupby('codigo').D.mean()
    b = lado_d[(lado_d.t < tq + anos * 12) & lado_d.codigo.isin(estaveis)].groupby('codigo').D.mean()
    s = (b - a).dropna().to_numpy()
    if len(s) == 0:
        return np.nan, (np.nan, np.nan), 0
    rng = np.random.default_rng(semente)
    bs = np.median(rng.choice(s, (n_boot, len(s))), axis=1)
    return float(np.median(s)), (float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975))), len(s)


# ------------------------------------------------------------------ decisão (seção 6)
def um_lado(ic):
    return np.isfinite(ic[0]) and (ic[0] > 0 or ic[1] < 0)


def minimo(reg):
    return 30 if reg == 'Brasil' else 15


def decidir(reg, var, tq, por_familia, entre_refs):
    """por_familia: {fam: (degrau, ic, n)} na data tq; entre_refs: |degrau de ref1 − ref2| na data (o maior)."""
    T = VARS[var][2]
    fortes = [f for f, (s, ic, n) in por_familia.items() if n >= minimo(reg) and np.isfinite(s) and abs(s) >= T and um_lado(ic)]
    validas = [f for f, (s, ic, n) in por_familia.items() if n >= minimo(reg) and np.isfinite(s)]
    if len(validas) < 2:
        return 'inconclusivo', fortes
    if len(fortes) >= 2 and (entre_refs is None or entre_refs <= T / 2):
        return 'DADOS', fortes
    if len(fortes) == 1:
        return 'REFERÊNCIA', fortes
    return 'inconclusivo' if fortes else 'sem degrau', fortes


# ------------------------------------------------------------------ correção (seção 7)
def correcao_cv(d, tq, var, bruto=None, ref='S', semente=SEMENTE):
    """Ajuste por janelas vizinhas (5 anos antes × depois, por mês do calendário, limitado a ±2T), calibrado com
    metade das estações (sorteio fixo) e conferido na outra metade: |degrau| ≤ T e a correlação das anomalias
    (SAB × referência) não cai mais de 0,02."""
    T, aditiva = VARS[var][2], VARS[var][1]
    cods = np.array(sorted(d.codigo.unique()))
    rng = np.random.default_rng(semente)
    cal = set(rng.choice(cods, len(cods) // 2, replace=False))
    dc, dv = d[d.codigo.isin(cal)], d[~d.codigo.isin(cal)]
    jan = dc[(dc.t >= tq - 60) & (dc.t < tq + 60)]
    aj = (jan[jan.t >= tq].groupby('mes').D.median() - jan[jan.t < tq].groupby('mes').D.median()).clip(-2 * T, 2 * T)
    dv2 = dv.copy()
    depois = dv2.t >= tq
    dv2.loc[depois, 'D'] = dv2.loc[depois, 'D'] - dv2.loc[depois, 'mes'].map(aj).fillna(0).to_numpy()
    s0, _, _ = degrau(dv, tq)
    s1, _, _ = degrau(dv2, tq)
    r0 = r1 = np.nan
    if bruto is not None:
        b = bruto[bruto.codigo.isin(set(dv.codigo))].dropna(subset=['sab', ref]).copy()
        b['t'] = b.ano * 12 + b.mes - 1
        a_ = b.mes.map(aj).fillna(0).where(b.t >= tq, 0).to_numpy()
        b['sab2'] = b.sab - a_ if aditiva else b.sab * np.exp(-a_)

        def r(col):
            sa = b[col] - b.groupby(['codigo', 'mes'])[col].transform('mean')
            sr = b[ref] - b.groupby(['codigo', 'mes'])[ref].transform('mean')
            ok = np.isfinite(sa) & np.isfinite(sr)
            return float(np.corrcoef(sa[ok], sr[ok])[0, 1]) if ok.sum() > 2 else np.nan
        r0, r1 = r('sab'), r('sab2')
    ok_r = not np.isfinite(r0) or r1 >= r0 - 0.02
    return {'ajuste_por_mes': aj.round(4).to_dict(), 'degrau_confere_antes': s0, 'degrau_confere_depois': s1,
            'r_antes': r0, 'r_depois': r1, 'aprovada': bool(np.isfinite(s1) and abs(s1) <= T and ok_r)}


# ------------------------------------------------------------------ análise
def fmt(var, x, ic=None):
    if x is None or not np.isfinite(x):
        return '—'
    if VARS[var][1]:
        s = f'{x:+.2f} {UNID[var]}'
        return s + (f' ({ic[0]:+.2f} a {ic[1]:+.2f})' if ic and np.isfinite(ic[0]) else '')
    s = f'{100 * (np.exp(x) - 1):+.1f}%'
    return s + (f' ({100 * (np.exp(ic[0]) - 1):+.1f} a {100 * (np.exp(ic[1]) - 1):+.1f}%)' if ic and np.isfinite(ic[0]) else '')


def data_t(t):
    return f'{t // 12}-{t % 12 + 1:02d}'


def analise():
    restaurar()
    est = estacoes()
    st = mensal_estacoes()
    gr = pd.concat(pd.read_csv(a) for a in sorted(glob.glob(os.path.join(GRANDES, 'grade_*.csv.gz'))))
    tab = montar(st, gr, est)
    # [02/12, auditoria item 1] 2026 só nos meses inteiros de ERA5: o SAB congelado tem ERA5 até 23/11 e previsão GFS
    # depois (novembro e dezembro ficam fora do EA e das séries)
    tab = tab[~((tab.ano == 2026) & (tab.mes > ULTIMO_MES_ERA5_2026))]
    os.makedirs(SAIDA, exist_ok=True)
    L = ['# D10, etapa 2: degraus no histórico do SAB (8 variáveis medidas nas estações)', '',
         f'Protocolo `pesquisa/PROTOCOLO_D10_EMENDAS.md` (fixado em 30/11/2026). Rodado em {time.strftime("%d/%m/%Y %H:%M")} UTC. '
         'D = SAB − referência (temperaturas, UR, VPD) ou ln(SAB ÷ referência) (radiação, vento, ETo, precipitação), sem o '
         'ciclo do ano. Famílias: ' + '; '.join(f'{k} = {v}' for k, v in FAMILIAS.items()) + '. As estações entram no '
         'BR-DWGD: em 1961–2025 servem para achar degrau, não como régua independente. Valores com o degrau na unidade '
         'da variável (°C, p.p., kPa) ou em % (razões).', '',
         'Fora desta etapa: as 11 variáveis sem estação, os pluviômetros da ANA (S3) e as famílias F1, F3, F4, F6 e F7.', '']
    linhas_ea, linhas_ec, cvs = [], [], []
    for var, (_, aditiva, T) in VARS.items():
        x = tab[tab['var'] == var]
        # ---------- EA: 2026 × os mesmos meses de 2021–2025 (famílias de estação; F5 não conta em 2026; F2 sem 2026)
        for fam in ('S1', 'S2'):
            d = anomalias(x[x.rede == fam], 'S', aditiva)
            m26 = d[d.ano == 2026].groupby('codigo').agg(D=('D', 'mean'), meses=('mes', lambda s: set(s)))
            for reg in REGIOES + ['Brasil']:
                dd = d if reg == 'Brasil' else d[d.regiao == reg]
                cods = set(dd.codigo)                       # [02/12, auditoria item 19] uma vez por região
                vals = []
                for cod, r in m26.iterrows():
                    if cod not in cods:
                        continue
                    base = dd[(dd.codigo == cod) & dd.ano.between(2021, 2025) & dd.mes.isin(r.meses)]
                    if base.ano.nunique() >= 3:
                        vals.append(r.D - base.D.mean())
                vals = np.array(vals)
                if len(vals) == 0:
                    continue
                rng = np.random.default_rng(SEMENTE)
                bs = np.median(rng.choice(vals, (2000, len(vals))), axis=1)
                ic = (float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975)))
                linhas_ea.append({'var': var, 'familia': fam, 'regiao': reg, 'estacoes': len(vals),
                                  'delta': float(np.median(vals)), 'ic_lo': ic[0], 'ic_hi': ic[1]})
        # ---------- EC: busca de quebra na mediana regional de D, em cada família
        anos_fam = {'S1': (2000, 2026), 'S2': (1961, 2026), 'F2': (1961, 2025), 'F5': (1961, 2025)}
        for reg in REGIOES + ['Brasil']:
            xr = x if reg == 'Brasil' else x[x.regiao == reg]
            dfam = {}
            for fam in ('S1', 'S2', 'F2', 'F5'):
                ref = 'S' if fam in ('S1', 'S2') else fam
                base = xr if fam in ('F2', 'F5') else xr[xr.rede == fam]
                a0, a1 = anos_fam[fam]
                dfam[fam] = anomalias(base[base.ano.between(a0, a1)], ref, aditiva)
            datas = {fam: quebras(serie_regional(d)) for fam, d in dfam.items() if len(d)}
            todas = sorted({t for v_ in datas.values() for t in v_})
            usadas = []
            for tq in todas:
                if any(abs(tq - u) <= JANELA_MESES for u in usadas):
                    continue
                usadas.append(tq)
                por = {fam: degrau(d, tq) for fam, d in dfam.items() if len(d)}
                # referências entre si: degrau de F2 − F5 na mesma data (D_ref1 − D_ref2 = ref2 − ref1)
                r12 = None
                if len(dfam.get('F2', [])) and len(dfam.get('F5', [])):
                    m = dfam['F2'].merge(dfam['F5'], on=['codigo', 'regiao', 'ano', 'mes', 't'], suffixes=('_2', '_5'))
                    s12, _, n12 = degrau(m.assign(D=m.D_2 - m.D_5), tq)
                    r12 = abs(s12) if n12 and np.isfinite(s12) else None
                dec, fortes = decidir(reg, var, tq, por, r12)
                achada = ', '.join(f for f, v_ in datas.items() if any(abs(tq - q) <= JANELA_MESES for q in v_))
                linhas_ec.append({'var': var, 'regiao': reg, 'data': data_t(tq), 'achada_em': achada,
                                  **{f'{f}_degrau': por[f][0] for f in por}, **{f'{f}_n': por[f][2] for f in por},
                                  **{f'{f}_ic': por[f][1] for f in por}, 'entre_refs': r12, 'decisao': dec,
                                  'familias_fortes': ','.join(fortes)})
                if dec == 'DADOS':
                    fam_cv = 'S2' if len(dfam.get('S2', [])) else 'S1'
                    cvs.append({'var': var, 'regiao': reg, 'data': data_t(tq), 'familia': fam_cv,
                                **correcao_cv(dfam[fam_cv], tq, var, xr[xr.rede == fam_cv])})
    ea = pd.DataFrame(linhas_ea)
    ec = pd.DataFrame(linhas_ec)
    ea.to_csv(os.path.join(SAIDA, 'etapa2_EA.csv'), index=False)
    ec.drop(columns=[c for c in ec.columns if c.endswith('_ic')]).to_csv(os.path.join(SAIDA, 'etapa2_EC.csv'), index=False)
    pd.DataFrame(cvs).to_csv(os.path.join(SAIDA, 'etapa2_correcao_cv.csv'), index=False)
    # ---------- relatório
    L += ['## EA: 2026 (ERA5-Land calibrado) × os mesmos meses de 2021–2025 (BR-DWGD)', '',
          'Δ = mediana das estações (IC 95%, 2.000 reamostragens). DADOS se |Δ| ≥ T com IC de um lado só nas duas redes.', '',
          '| Variável | Região | S1: estações | S1: Δ | S2: estações | S2: Δ | Decisão |', '|---|---|---|---|---|---|---|']
    for var in VARS:
        T = VARS[var][2]
        for reg in REGIOES + ['Brasil']:
            r = {f: ea[(ea['var'] == var) & (ea.regiao == reg) & (ea.familia == f)] for f in ('S1', 'S2')}
            cel, fortes, validas = [], 0, 0
            for f in ('S1', 'S2'):
                if len(r[f]):
                    q = r[f].iloc[0]
                    ok = q.estacoes >= minimo(reg)
                    validas += ok
                    fortes += ok and abs(q.delta) >= T and um_lado((q.ic_lo, q.ic_hi))
                    cel += [str(int(q.estacoes)), fmt(var, q.delta, (q.ic_lo, q.ic_hi))]
                else:
                    cel += ['0', '—']
            dec = 'DADOS' if fortes >= 2 else ('inconclusivo' if validas < 2 or fortes == 1 else 'sem degrau')
            L.append(f'| {NOME[var]} | {reg} | ' + ' | '.join(cel) + f' | {dec} |')
    L += ['', '## EC: quebras de data desconhecida (Pettitt + SNHT, α = 0,01, ± 12 meses)', '',
          'Degrau = mediana das estações estáveis (≥ 6 anos de cada lado) de (5 anos depois − 5 anos antes). DADOS: '
          '|degrau| ≥ T com IC de um lado só em ≥ 2 famílias e as referências de grade entre si sem degrau (≤ T/2).', '']
    if len(ec):
        L += ['| Variável | Região | Data | Achada em | S1 | S2 | F2 | F5 | Decisão |', '|---|---|---|---|---|---|---|---|---|']
        for r in ec.itertuples():
            cel = []
            for f in ('S1', 'S2', 'F2', 'F5'):
                s, n, ic = getattr(r, f'{f}_degrau', np.nan), getattr(r, f'{f}_n', 0), getattr(r, f'{f}_ic', None)
                cel.append('—' if not n or not np.isfinite(s) else f'{fmt(r.var, s, ic)} [{int(n)}]')
            L.append(f'| {NOME[r.var]} | {r.regiao} | {r.data} | {r.achada_em} | ' + ' | '.join(cel) + f' | {r.decisao} |')
    else:
        L.append('Nenhuma quebra em que os dois testes concordam.')
    L += ['', '## Correção (seção 7) e validação cruzada, só para DADOS', '']
    if cvs:
        L += ['| Variável | Região | Data | Família | Degrau na metade que confere: antes → depois | r das anomalias: antes → depois | Aprovada |', '|---|---|---|---|---|---|---|']
        for c in cvs:
            L.append(f"| {NOME[c['var']]} | {c['regiao']} | {c['data']} | {c['familia']} | "
                     f"{fmt(c['var'], c['degrau_confere_antes'])} → {fmt(c['var'], c['degrau_confere_depois'])} | "
                     f"{c['r_antes']:.3f} → {c['r_depois']:.3f} | "
                     f"{'sim' if c['aprovada'] else 'não'} |")
    else:
        L.append('Nenhum caso DADOS: nada a corrigir.')
    n_dados = int((ec.decisao == 'DADOS').sum()) if len(ec) else 0
    L += ['', '## Decisão (seção 6, fixada antes)', '',
          f'**{n_dados} degrau(s) de DADOS** nas quebras de data desconhecida; as correções aprovadas vão ao responsável '
          'como proposta (correção na leitura, K16). Já decidido e não reaberto: a precipitação de 2020–2025 (D1) e o '
          'histórico sem degrau em 2020 nas automáticas (D6-H), salvo família nova marcando DADOS.']
    with open(os.path.join(SAIDA, 'ETAPA2.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L[-3:]), flush=True)


# ------------------------------------------------------------------ teste sintético (seção 8)
def sintetico():
    rng = np.random.default_rng(1)
    meses = [(a, m) for a in range(1981, 2021) for m in range(1, 13)]

    def tabela(degrau_sab=0.0, degrau_ref=0.0, tendencia=0.0, n=40):
        L = []
        for i in range(n):
            for a, m in meses:
                clima = 25 + 3 * np.sin(m) + tendencia * (a - 1981)
                ruido = rng.normal(0, 0.3)
                sab = clima + ruido + (degrau_sab if a >= 2001 else 0)
                L.append({'codigo': f's{i}', 'regiao': 'Sul', 'ano': a, 'mes': m, 'sab': sab,
                          'S': clima + rng.normal(0, 0.3), 'F2': clima + rng.normal(0, 0.3) + (degrau_ref if a >= 2001 else 0),
                          'F5': clima + rng.normal(0, 0.3)})
        return pd.DataFrame(L)

    def caso(**kw):
        x = tabela(**kw)
        d = {f: anomalias(x, f, True) for f in ('S', 'F2', 'F5')}
        qs = {f: quebras(serie_regional(d[f])) for f in d}
        tq = 2001 * 12
        por = {f: degrau(d[f], tq, n_boot=300) for f in d}
        m = d['F2'].merge(d['F5'], on=['codigo', 'regiao', 'ano', 'mes', 't'], suffixes=('_2', '_5'))
        s12, _, _ = degrau(m.assign(D=m.D_2 - m.D_5), tq, n_boot=300)
        return qs, decidir('Sul', 'tmax', tq, por, abs(s12))[0]

    qs, dec = caso(degrau_sab=0.5)                              # degrau de 1 T na grade -> DADOS
    assert all(any(abs(q - 2001 * 12) <= 12 for q in v_) for v_ in qs.values()), qs
    assert dec == 'DADOS', dec
    qs, dec = caso(degrau_ref=0.5)                              # degrau na referência -> REFERÊNCIA
    assert any(abs(q - 2001 * 12) <= 12 for q in qs['F2']) and not qs['S'] and not qs['F5'], qs
    assert dec == 'REFERÊNCIA', dec
    qs, dec = caso(tendencia=0.03)                              # clima mudando igual nas duas -> sem quebra
    assert not any(qs.values()), qs
    assert dec == 'sem degrau', dec
    # conta em dobro: D por outra implementação (média regional do SAB − média regional da referência)
    x = tabela(degrau_sab=0.5)
    a1 = serie_regional(anomalias(x, 'S', True))
    xs = x.assign(t=x.ano * 12 + x.mes - 1)
    sa = xs.groupby('t').sab.mean() - xs.groupby('t').S.mean()
    sa = sa - sa.groupby((sa.index % 12)).transform('mean')
    assert abs(np.corrcoef(a1.to_numpy(), sa.reindex(a1.index).to_numpy())[0, 1]) > 0.9
    # razões: ln(SAB ÷ ref) e o formato em %
    assert abs(diferenca(np.array([1.05]), np.array([1.0]), False)[0] - np.log(1.05)) < 1e-12
    assert fmt('chuva', np.log(1.05)) == '+5.0%'
    print('✅ teste sintético do D10 etapa 2: ok (degrau na grade = DADOS; na referência = REFERÊNCIA; '
          'tendência igual = sem quebra; conta em dobro; razões)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D10_SINTETICO') != '1':
        modo = sys.argv[1] if len(sys.argv) > 1 else 'tudo'
        if modo in ('grade', 'tudo'):
            grade()
        if modo in ('analise', 'tudo'):
            analise()
