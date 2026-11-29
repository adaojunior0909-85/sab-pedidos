# D6 (pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md): as estações automáticas do INMET (2025 e 2026) contra o banco, em todas
# as variáveis medidas. Só leitura. Etapas:
#   1. estacoes: lê os CSV horários do INMET (pasta INMET_DIR, os ZIPs do portal extraídos; não vão para o GitHub) e
#      grava os valores MENSAIS por estação (d6/estacoes.csv, d6/mensal.csv) e o SHA-256 dos ZIPs (INMET_ZIPS);
#   2. grade (Earth Engine, pela fila): média mensal do SAB_V1 no pixel de cada estação (2025 = BR-DWGD; 2026 = V1.7);
#   3. analise: δ por estação (2026 contra 2025), Δ = mediana, regra do protocolo.
#     INMET_DIR=<pasta> python pesquisa/decisiva_d6.py estacoes
#     python pesquisa/decisiva_d6.py               (grade + análise)
#     python pesquisa/decisiva_d6.py analise
import calendar
import glob
import hashlib
import os
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d1 as D  # noqa: E402  (bootstrap)
import decisiva_d5 as D5m  # noqa: E402  (RAZAO da V1.8 e a regra do D5)

SAIDA = os.path.join(AQUI, 'resultados_decisiva')
REDE = os.environ.get('D6_REDE', 'automaticas')     # emenda 3: 'convencionais' = rede convencional (d6c)
CONV = REDE == 'convencionais'
D6 = os.path.join(SAIDA, 'd6c' if CONV else 'd6')
SUF = 'C' if CONV else ''
ANOS = (2025, 2026)
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
REG_UF = {**{u: 'Norte' for u in ('AC', 'AP', 'AM', 'PA', 'RO', 'RR', 'TO')},
          **{u: 'Nordeste' for u in ('AL', 'BA', 'CE', 'MA', 'PB', 'PE', 'PI', 'RN', 'SE')},
          **{u: 'Centro-Oeste' for u in ('DF', 'GO', 'MT', 'MS')},
          **{u: 'Sudeste' for u in ('ES', 'MG', 'RJ', 'SP')}, **{u: 'Sul' for u in ('PR', 'RS', 'SC')}}
# variável: (banda do SAB, aditiva?, tolerância)
VARS = {'tmax': ('tmax_C', True, 0.5), 'tmin': ('tmin_C', True, 0.5), 'ur': ('RH', True, 3.0),
        'vpd': ('vpd', True, 0.1), 'rs': ('rs', False, 5.0), 'u2': ('u2', False, 10.0),
        'eto': ('et_potencial', False, 5.0), 'chuva': ('pr_mm', False, 5.0)}
NOME = {'tmax': 'Tmax (°C)', 'tmin': 'Tmin (°C)', 'ur': 'Umidade relativa (p.p.)', 'vpd': 'VPD (kPa)',
        'rs': 'Radiação (%)', 'u2': 'Vento a 2 m (%)', 'eto': 'ETo (%)', 'chuva': 'Chuva (%)'}


# ------------------------------------------------------------------ 1. estações (local)
def e0(t):
    return 0.6108 * np.exp(17.27 * t / (t + 237.3))


def eto_fao56(tmax, tmin, ur, u2, rs, lat, z, doy):
    tm = (tmax + tmin) / 2
    es = (e0(tmax) + e0(tmin)) / 2
    ea = es * ur / 100
    delta = 4098 * e0(tm) / (tm + 237.3) ** 2
    gama = 0.000665 * 101.3 * ((293 - 0.0065 * z) / 293) ** 5.26
    phi = np.radians(lat)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    dec = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(dec), -1, 1))
    ra = 24 * 60 / np.pi * 0.0820 * dr * (ws * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(ws))
    rso = (0.75 + 2e-5 * z) * ra
    rnl = 4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * np.sqrt(ea)) * \
        (1.35 * np.clip(rs / rso, 0, 1) - 0.35)
    rn = 0.77 * rs - rnl
    return (0.408 * delta * rn + gama * 900 / (tm + 273) * u2 * (es - ea)) / (delta + gama * (1 + 0.34 * u2))


def ler_estacao(arq):
    with open(arq, encoding='latin1') as f:
        cab = [next(f) for _ in range(8)]
    meta = {l.split(':')[0].strip().upper(): l.split(';', 1)[1].strip().rstrip(';') for l in cab}
    num = lambda s: float(s.replace(',', '.'))  # noqa: E731
    est = {'codigo': meta.get('CODIGO (WMO)'), 'nome': meta.get('ESTACAO'), 'uf': meta.get('UF'),
           'lat': num(meta['LATITUDE']), 'lon': num(meta['LONGITUDE']), 'alt': num(meta['ALTITUDE'])}
    d = pd.read_csv(arq, sep=';', encoding='latin1', skiprows=8, header=0, decimal=',', na_values=['', '-9999'],
                    usecols=range(19), low_memory=False)
    d.columns = ['data', 'hora', 'chuva', 'p', 'pmax', 'pmin', 'rad', 't', 'td', 'tmax', 'tmin', 'tdmax', 'tdmin',
                 'urmax', 'urmin', 'ur', 'dir', 'raj', 'vento']
    d['data'] = pd.to_datetime(d.data.astype(str).str.replace('/', '-'), errors='coerce')
    d['h'] = pd.to_numeric(d.hora.astype(str).str[:2], errors='coerce')
    d = d.dropna(subset=['data', 'h'])
    for c in ('chuva', 'rad', 't', 'tmax', 'tmin', 'ur', 'vento'):
        d[c] = pd.to_numeric(d[c], errors='coerce')
    # valores fora do físico viram falta (protocolo)
    for c in ('t', 'tmax', 'tmin'):
        d.loc[~d[c].between(-10, 50), c] = np.nan
    d.loc[~((d.ur > 0) & (d.ur <= 100)), 'ur'] = np.nan
    d.loc[~d.vento.between(0, 40), 'vento'] = np.nan
    d.loc[d.rad < 0, 'rad'] = 0.0
    d.loc[d.rad > 4500, 'rad'] = np.nan
    d.loc[~d.chuva.between(0, 150), 'chuva'] = np.nan
    return est, d


def diario(d):
    g = d.groupby('data')
    dia = pd.DataFrame({
        'tmax': g.tmax.max().where(g.tmax.count() >= 20), 'tmin': g.tmin.min().where(g.tmin.count() >= 20),
        'ur': g.ur.mean().where(g.ur.count() >= 20), 'u2': (g.vento.mean() * 0.748).where(g.vento.count() >= 20),
        'chuva': g.chuva.sum(min_count=1).where(g.chuva.count() == 24)})
    rd = d[d.h.between(10, 21)].groupby('data').rad.count()     # emenda 1: horas em branco fora de 10–21 UTC = 0
    dia['rs'] = (g.rad.sum(min_count=1) / 1000).where(rd.reindex(dia.index, fill_value=0) == 12)
    es = (e0(dia.tmax) + e0(dia.tmin)) / 2
    dia['vpd'] = es - es * dia.ur / 100
    return dia


def estacoes():
    pasta = os.environ.get('INMET_DIR') or os.path.join(os.path.dirname(AQUI), '..', 'inmet')
    arqs = sorted(glob.glob(os.path.join(pasta, '**', '*.CSV'), recursive=True))
    print(f'   INMET: {len(arqs)} arquivos em {pasta}', flush=True)
    meta, linhas = {}, []
    for k, arq in enumerate(arqs):
        try:
            est, d = ler_estacao(arq)
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {os.path.basename(arq)}: {str(e)[:100]}', flush=True)
            continue
        if est['uf'] not in REG_UF or not est['codigo']:
            continue
        meta[est['codigo']] = est
        dia = diario(d)
        dia['eto'] = eto_fao56(dia.tmax, dia.tmin, dia.ur, dia.u2, dia.rs, est['lat'], est['alt'], dia.index.dayofyear)
        dia = dia[dia.index.year.isin(ANOS)]
        for (a, m), x in dia.groupby([dia.index.year, dia.index.month]):
            nd = calendar.monthrange(a, m)[1]
            r = {'codigo': est['codigo'], 'ano': a, 'mes': m}
            for v in ('tmax', 'tmin', 'ur', 'vpd', 'rs', 'u2', 'eto'):
                r[v] = x[v].mean() if x[v].count() >= 25 else np.nan
            r['chuva'] = x.chuva.sum() if x.chuva.count() == nd else np.nan
            linhas.append(r)
        if (k + 1) % 100 == 0:
            print(f'   {k + 1} de {len(arqs)}', flush=True)
    os.makedirs(D6, exist_ok=True)
    e = pd.DataFrame(meta.values())
    e['regiao'] = e.uf.map(REG_UF)
    e.to_csv(os.path.join(D6, 'estacoes.csv'), index=False)
    pd.DataFrame(linhas).round(4).to_csv(os.path.join(D6, 'mensal.csv'), index=False)
    zips = sorted(glob.glob(os.path.join(pasta, '..', 'inmet_zip', '*.zip')) + glob.glob(os.path.join(pasta, '*.zip')))
    with open(os.path.join(D6, 'INMET_ZIPS.txt'), 'w', encoding='utf-8') as f:
        f.write('Arquivos do portal do INMET (Dados Históricos, automáticas) baixados pelo responsável em 29/11/2026\n')
        for z in zips:
            f.write(f'{hashlib.sha256(open(z, "rb").read()).hexdigest()}  {os.path.basename(z)}\n')
    print(f'   estações: {len(e)}; meses: {len(linhas)}', flush=True)


# ------------------------------------------------------------------ 2. grade (Earth Engine)
def grade(limite):
    import ee
    import validar_2026_independente as v
    est = pd.read_csv(os.path.join(D6, 'estacoes.csv'))
    pts = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(r.lon), float(r.lat)]), {'codigo': r.codigo})
                                for r in est.itertuples()])
    os.makedirs(os.path.join(D6, 'grade'), exist_ok=True)
    for ano in ANOS:
        arq = os.path.join(D6, 'grade', f'{ano}.csv')
        if os.path.exists(arq):
            continue
        if time.time() > limite:
            raise SystemExit(3)
        bandas, info = [], {}
        for m in range(1, 13):
            ini = ee.Date.fromYMD(ano, m, 1)
            fim = ini.advance(1, 'month')
            col = v.sab(ini, fim)
            nd = calendar.monthrange(ano, m)[1]
            n = col.size().getInfo()
            nprov = col.filter(ee.Filter.eq('versao', 'provisoria_era5')).size().getInfo() if ano == 2026 else n
            info[m] = (n == nd and nprov == nd)
            for var, (b, _, _) in VARS.items():
                img = col.select(b).sum() if var == 'chuva' else col.select(b).mean()
                bandas.append(img.rename(f'{var}_{m}'))
        img = ee.Image.cat(bandas).toFloat()
        linhas = []
        for k in range(0, len(est), 300):
            sub = ee.FeatureCollection(pts.toList(300, k))
            for t in range(4):
                try:
                    r = img.reduceRegions(collection=sub, reducer=ee.Reducer.first(), scale=1000, tileScale=4).getInfo()
                    break
                except Exception as e:  # noqa: BLE001
                    print(f'   ⚠️ grade {ano}: {str(e)[:120]}', flush=True)
                    time.sleep(20 * (t + 1))
            else:
                raise RuntimeError(f'grade {ano}: 4 tentativas')
            for f in r['features']:
                p = f['properties']
                for m in range(1, 13):
                    linhas.append({'codigo': p['codigo'], 'ano': ano, 'mes': m, 'grade_completa': info[m],
                                   **{f'g_{var}': p.get(f'{var}_{m}') for var in VARS}})
        pd.DataFrame(linhas).to_csv(arq, index=False)
        print(f'   grade {ano}: {len(est)} estações; meses completos {[m for m in info if info[m]]}', flush=True)


# ------------------------------------------------------------------ 3. análise
def montar():
    est = pd.read_csv(os.path.join(D6, 'estacoes.csv'))
    me = pd.read_csv(os.path.join(D6, 'mensal.csv'))
    gr = pd.concat(pd.read_csv(x) for x in sorted(glob.glob(os.path.join(D6, 'grade', '*.csv'))))
    p = me.merge(gr, on=['codigo', 'ano', 'mes']).merge(est[['codigo', 'regiao', 'uf']], on='codigo')
    return p[p.grade_completa.astype(bool)], est


def deltas(p, var, razao=None):
    """Uma linha por estação: δ de 2026 contra 2025 nos meses válidos dos dois anos (≥ 3)."""
    b, adit, _ = VARS[var]
    x = p.dropna(subset=[var, f'g_{var}'])
    if razao is not None:
        x = x.copy()
        x[f'g_{var}'] = np.where(x.ano == 2026, x[f'g_{var}'] * [razao(m, r) for m, r in zip(x.mes, x.regiao)],
                                 x[f'g_{var}'])
    a, c = x[x.ano == 2025], x[x.ano == 2026]
    meses = a[['codigo', 'mes']].merge(c[['codigo', 'mes']])
    a, c = a.merge(meses), c.merge(meses)
    n = meses.groupby('codigo').size()
    if adit:
        d = (c.groupby('codigo').apply(lambda y: (y[f'g_{var}'] - y[var]).mean())
             - a.groupby('codigo').apply(lambda y: (y[f'g_{var}'] - y[var]).mean()))
        ref = a.groupby('codigo').apply(lambda y: (y[f'g_{var}'] - y[var]).mean())
    else:
        sa, sc = a.groupby('codigo')[[var, f'g_{var}']].sum(), c.groupby('codigo')[[var, f'g_{var}']].sum()
        ok = (sa[var] > 0) & (sc[var] > 0)
        ref = 100 * (sa[f'g_{var}'] / sa[var] - 1)
        d = (100 * (sc[f'g_{var}'] / sc[var] - 1) - ref)[ok]
    t = pd.DataFrame({'meses': n, 'delta': d, 'ref2025': ref}).dropna()
    return t[t.meses >= 3]


def deltas_loop(p, var):
    """A mesma conta escrita de novo (conta em dobro)."""
    _, adit, _ = VARS[var]
    s = {}
    for r in p[['codigo', 'ano', 'mes', var, f'g_{var}']].itertuples(index=False):
        if r[3] == r[3] and r[4] == r[4]:
            s.setdefault(r.codigo, {}).setdefault(r.ano, {})[r.mes] = (r[3], r[4])
    out = {}
    for c, an in s.items():
        ms = sorted(set(an.get(2025, {})) & set(an.get(2026, {})))
        if len(ms) < 3:
            continue
        if adit:
            f = lambda y: sum(an[y][m][1] - an[y][m][0] for m in ms) / len(ms)  # noqa: E731
            out[c] = f(2026) - f(2025)
        else:
            e5, g5 = sum(an[2025][m][0] for m in ms), sum(an[2025][m][1] for m in ms)
            e6, g6 = sum(an[2026][m][0] for m in ms), sum(an[2026][m][1] for m in ms)
            if e5 > 0 and e6 > 0:
                out[c] = 100 * (g6 / e6 - g5 / e5)
    return out


def regra(delta, ic, tol):
    if abs(delta) <= tol:
        return 'OK'
    if ic[0] > 0 or ic[1] < 0:
        return 'viés em 2026 (ajuste indicado)'
    return 'inconclusivo'


def avaliar(t, est, var):
    t = t.join(est.set_index('codigo')[['regiao']])
    tol = VARS[var][2]
    linhas = []
    for reg in REGIOES + ['Brasil']:
        g = t if reg == 'Brasil' else t[t.regiao == reg]
        n, minimo = len(g), (30 if reg == 'Brasil' else 15)
        med = float(g.delta.median()) if n else np.nan
        ic = D.bootstrap(g.delta) if n >= 5 else (np.nan, np.nan)
        dec = regra(med, ic, tol) if n >= minimo else f'inconclusivo (< {minimo} estações)'
        linhas.append({'variavel': var, 'regiao': reg, 'estacoes': n, 'delta': med, 'ic': ic,
                       'ref2025': float(g.ref2025.median()) if n else np.nan, 'decisao': dec})
    return pd.DataFrame(linhas)


def sintetico(p, est):
    """Estações inventadas sobre os pares reais da Tmax, com erro de representação próprio de cada estação (igual nos
    dois anos): 2026 com +1 °C → viés; sem viés → OK."""
    rng = np.random.default_rng(7)
    x = p.dropna(subset=['tmax']).copy()
    k = pd.Series(rng.normal(0, 1.0, x.codigo.nunique()), index=x.codigo.unique())
    res = {}
    for nome, vies in (('vies', 1.0), ('ok', 0.0)):
        y = x.copy()
        y['g_tmax'] = y.tmax + y.codigo.map(k) + np.where(y.ano == 2026, vies, 0) + rng.normal(0, 0.2, len(y))
        res[nome] = avaliar(deltas(y, 'tmax'), est, 'tmax').set_index('regiao').loc['Brasil', 'decisao']
    return res['vies'].startswith('viés') and res['ok'] == 'OK', res


def fmt(v, ic=None, nd=1):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return '-'
    s = f'{v:+.{nd}f}'
    if isinstance(ic, tuple) and not np.isnan(ic[0]):
        s += f' [{ic[0]:+.{nd}f}; {ic[1]:+.{nd}f}]'
    return s


def analise():
    p, est = montar()
    ok, res = sintetico(p, est)
    L = [f'# D6{SUF}. Estações {"convencionais" if CONV else "automáticas"} do INMET (2025–2026) × o banco, em todas as variáveis medidas', '',
         'Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md`. Por estação: δ = (grade − estação) em 2026 menos a mesma '
         'diferença em 2025, nos mesmos meses (temperaturas, UR, VPD); nas demais, (grade ÷ estação − 1) em 2026 menos '
         'em 2025, em pontos percentuais. Δ = mediana das estações; IC 95% por reamostragem. **OK** = |Δ| ≤ tolerância; '
         '**viés** = |Δ| > tolerância com IC de um lado só. 2025 = BR-DWGD (régua); 2026 = V1.7 gravada.', '',
         f'Teste sintético (antes dos dados reais): +1 °C → {res["vies"]}; sem viés → {res["ok"]}. '
         f'**{"PASSOU" if ok else "FALHOU: resultados reais não olhados"}**', '']
    if not ok:
        open(os.path.join(SAIDA, f'RESULTADOS_D6{SUF}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        raise SystemExit('sintético falhou')
    todos, dif, nd = [], 0.0, 0
    for var in VARS:
        t = deltas(p, var)
        dd = deltas_loop(p, var)
        dif = max([dif] + [abs(t.loc[c, 'delta'] - v) for c, v in dd.items() if c in t.index])
        nd += len(dd)
        a = avaliar(t, est, var)
        todos.append(a)
        t.join(est.set_index('codigo')[['uf', 'regiao', 'lat', 'lon']]).to_csv(os.path.join(D6, f'delta_{var}.csv'))
    L += [f'Conta em dobro: {nd} pares estação × variável refeitos; maior diferença {dif:.1e}. '
          f'**{"OK" if dif < 1e-6 else "DIFERENÇA"}**', '', '## Resultado (Δ de 2026; mediana [IC 95%])', '',
          '| Variável | Tolerância | ' + ' | '.join(REGIOES + ['Brasil']) + ' |', '|---|---|' + '---|' * 6]
    tab = pd.concat(todos)
    tab.to_csv(os.path.join(SAIDA, f'D6{SUF}_decisao.csv'), index=False)
    for var in VARS:
        x = tab[tab.variavel == var].set_index('regiao')
        nd_ = 2 if var == 'vpd' else 1
        cel = []
        for reg in REGIOES + ['Brasil']:
            r = x.loc[reg]
            cel.append(f'{fmt(r.delta, r.ic, nd_)} ({r.estacoes}) **{r.decisao}**')
        L.append(f'| {NOME[var]} | {VARS[var][2]} | ' + ' | '.join(cel) + ' |')
    # chuva com a V1.8 (regra do D5, segunda rede independente)
    L += ['', '## Chuva: V1.8 pela regra do D5 (rede do INMET, independente da ANA)', '',
          '| Região | Estações | Δ V1.7 | Δ V1.8 | Decisão (regra do D5) |', '|---|---|---|---|---|']
    t17 = deltas(p, 'chuva').join(est.set_index('codigo')[['regiao']])
    t18 = deltas(p, 'chuva', razao=lambda m, r: D5m.RAZAO[m][r]).join(est.set_index('codigo')[['regiao']])
    for reg in REGIOES + ['Brasil']:
        g17 = t17 if reg == 'Brasil' else t17[t17.regiao == reg]
        g18 = t18 if reg == 'Brasil' else t18[t18.regiao == reg]
        if len(g18) < 15:
            L.append(f'| {reg} | {len(g18)} | - | - | inconclusivo (< 15 estações) |')
            continue
        d17, d18, ic18 = float(g17.delta.median()), float(g18.delta.median()), D.bootstrap(g18.delta)
        L.append(f'| {reg} | {len(g18)} | {d17:+.1f} | {fmt(d18, ic18)} | {D5m.regra(d17, d18, ic18)} |')
    # relatos
    L += ['', '## Erro de representação do próprio banco em 2025 (BR-DWGD − estação; relato)', '']
    for var in VARS:
        x = tab[(tab.variavel == var) & (tab.regiao == 'Brasil')].iloc[0]
        L.append(f'- {NOME[var]}: mediana {fmt(x.ref2025, nd=2)}')
    L += ['', '## Mês a mês (relato): mediana de (grade − estação) 2026 menos 2025, Brasil', '',
          '| Variável | ' + ' | '.join(str(m) for m in range(1, 13)) + ' |', '|---|' + '---|' * 12]
    for var in VARS:
        b, adit, _ = VARS[var]
        x = p.dropna(subset=[var, f'g_{var}'])
        dif_m = (x[f'g_{var}'] - x[var]) if adit else 100 * (x[f'g_{var}'] / x[var].where(x[var] > 0) - 1)
        x = x.assign(d=dif_m)
        w = x.pivot_table(index=['codigo', 'mes'], columns='ano', values='d').dropna()
        if w.empty or 2025 not in w or 2026 not in w:
            continue
        mm = (w[2026] - w[2025]).groupby(level='mes').median()
        L.append(f'| {NOME[var]} | ' + ' | '.join(fmt(mm.get(m, np.nan), nd=2) for m in range(1, 13)) + ' |')
    L += ['', '## Sensibilidade (relatada)', '']
    for var in VARS:
        t = deltas(p, var)
        for nome, sel in (('≥ 6 meses', t.meses >= 6),
                          ('sem fora de ± 5 desvios', (t.delta - t.delta.median()).abs()
                           <= 5 * (t.delta - t.delta.median()).abs().median())):
            a = avaliar(t[sel], est, var).set_index('regiao').loc['Brasil']
            L.append(f'- {NOME[var]}, {nome}: Brasil {a.decisao} (Δ {fmt(a.delta, nd=2)}; {a.estacoes} estações)')
    c = p[p.ano == 2026].groupby('uf').codigo.nunique()
    L += ['', '## Cobertura', '', 'Estações com algum mês de 2026 por estado: ' + '; '.join(f'{u} {n}' for u, n in c.items())]
    with open(os.path.join(SAIDA, f'RESULTADOS_D6{SUF}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


def main():
    etapa = (sys.argv[1:] or [''])[0]
    if etapa == 'estacoes':
        return estacoes()
    if etapa == 'analise':
        return analise()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    grade(limite)
    analise()


if __name__ == '__main__':
    main()
