# D6-H (pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md, seção D6-H): o degrau de 2020 nas variáveis que não são chuva, com as
# estações automáticas ESTÁVEIS do INMET (2010–2024) como verdade de chão. Só leitura. Etapas:
#   1. dados das estações: pesquisa/decisiva_d6h_dados.py (valores mensais, mesmas regras do D6 e emenda 1);
#   2. power (sem Earth Engine; pode rodar fora da fila): NASA POWER mensal no ponto de cada estação (F4);
#   3. grade (Earth Engine, pela fila): SAB (BR-DWGD), ERA5-Land (F5, DAILY_AGGR) e TerraClimate (F2) no ponto;
#   4. analise: por estação estável (emenda 2: ano válido = ≥ 9 meses; ≥ 6 anos em 2010–19 e ≥ 3 em 2020–24), salto S = média de
#      (grade − estação) em 2020–24 menos em 2010–19 (aditivas) ou média de (grade ÷ estação) 2020–24 ÷ 2010–19 − 1 (%,
#      demais); S = mediana das estações (região e Brasil; ≥ 15 e ≥ 30 estações, como no D6); IC 95% por reamostragem.
#      DADOS: |S_BR| ≥ T com IC de um lado só e ≥ 2 famílias com |S| ≤ T/2; CLIMA: |S_BR| ≤ T/2 e ≥ 2 famílias com
#      |S| ≥ T e IC de um lado só; o resto, inconclusivo. T = tolerâncias do D6. A ETo de F4 e F5 é a FAO-56 feita com
#      as variáveis mensais da própria base (a mesma função do D6); a do TerraClimate é a pet dele.
#     python pesquisa/decisiva_d6h.py power
#     python pesquisa/decisiva_d6h.py           (grade + análise)
#     python pesquisa/decisiva_d6h.py analise
import calendar
import glob
import json
import os
import sys
import time
import urllib.request

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d1 as D  # noqa: E402
import decisiva_d6 as D6  # noqa: E402

DH = os.path.join(D6.SAIDA, 'd6h')
ANOS = list(range(2010, 2025))
VARS = {k: v for k, v in D6.VARS.items() if k != 'chuva'}     # a chuva já foi decidida (D1)
FONTES = ['br', 'era5', 'terraclimate', 'power']
FAMILIA = {'era5': 'F5', 'terraclimate': 'F2', 'power': 'F4'}
REGIOES = D6.REGIOES


# ------------------------------------------------------------------ 2. NASA POWER (F4)
def power():
    arq = os.path.join(DH, 'power.csv')
    est = pd.read_csv(os.path.join(DH, 'estacoes.csv'))
    feito = pd.read_csv(arq) if os.path.exists(arq) else pd.DataFrame(columns=['codigo'])
    linhas = feito.to_dict('records')
    for k, r in enumerate(est.itertuples()):
        if r.codigo in set(feito.codigo):
            continue
        url = ('https://power.larc.nasa.gov/api/temporal/monthly/point?parameters=T2M_MAX_AVG,T2M_MIN_AVG,RH2M,WS2M,'
               f'ALLSKY_SFC_SW_DWN&community=AG&longitude={r.lon:.4f}&latitude={r.lat:.4f}&start=2010&end=2024&format=JSON')
        for t in range(4):
            try:
                with urllib.request.urlopen(url, timeout=120) as f:
                    p = json.load(f)['properties']['parameter']
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ POWER {r.codigo}: {str(e)[:80]}', flush=True)
                time.sleep(15 * (t + 1))
        else:
            continue
        for chave, v in p['T2M_MAX_AVG'].items():
            a, m = int(chave[:4]), int(chave[4:])
            if m > 12:
                continue
            val = lambda n: (lambda x: np.nan if x is None or x <= -999 else x)(p[n].get(chave))  # noqa: E731
            linhas.append({'codigo': r.codigo, 'ano': a, 'mes': m, 'tmax': val('T2M_MAX_AVG'),
                           'tmin': val('T2M_MIN_AVG'), 'ur': val('RH2M'), 'u2': val('WS2M'),
                           'rs': val('ALLSKY_SFC_SW_DWN')})
        if (k + 1) % 50 == 0:
            pd.DataFrame(linhas).to_csv(arq, index=False)
            print(f'   POWER: {k + 1} de {len(est)}', flush=True)
    pd.DataFrame(linhas).to_csv(arq, index=False)
    feitos = pd.DataFrame(linhas).codigo.nunique()
    print(f'   POWER: {feitos} de {len(est)} estações', flush=True)
    if feitos == len(est):
        open(os.path.join(DH, 'POWER_PRONTO'), 'w').write(time.strftime('%d/%m/%Y %H:%M UTC\n'))


# ------------------------------------------------------------------ 3. grade (Earth Engine)
def grade(limite):
    import ee
    import validar_2026_independente as v
    est = pd.read_csv(os.path.join(DH, 'estacoes.csv'))
    pts = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(r.lon), float(r.lat)]), {'codigo': r.codigo})
                                for r in est.itertuples()])
    os.makedirs(os.path.join(DH, 'grade'), exist_ok=True)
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
                             i.select('surface_solar_radiation_downwards_sum').divide(1e6).rename('rs')])

    for ano in ANOS:
        arq = os.path.join(DH, 'grade', f'{ano}.csv')
        if os.path.exists(arq):
            continue
        if time.time() > limite:
            raise SystemExit(3)
        bandas = []
        for m in range(1, 13):
            ini = ee.Date.fromYMD(ano, m, 1)
            fim = ini.advance(1, 'month')
            nd = calendar.monthrange(ano, m)[1]
            sab = v.sab(ini, fim)
            for var, (b, _, _) in VARS.items():
                bandas.append(sab.select(b).mean().rename(f'br_{var}_{m}'))
            er = e5.filterDate(ini, fim).map(era_dia).mean()
            for var in ('tmax', 'tmin', 'ur', 'vpd', 'u2', 'rs'):
                bandas.append(er.select(var).rename(f'era5_{var}_{m}'))
            tc = ee.ImageCollection('IDAHO_EPSCOR/TERRACLIMATE').filterDate(ini, fim).first()
            tx, tn = tc.select('tmmx').multiply(0.1), tc.select('tmmn').multiply(0.1)
            es = tx.expression('0.3054 * (exp(17.27 * a / (a + 237.3)) + exp(17.27 * b / (b + 237.3)))', {'a': tx, 'b': tn})
            bandas += [tx.rename(f'terraclimate_tmax_{m}'), tn.rename(f'terraclimate_tmin_{m}'),
                       tc.select('vap').multiply(0.001).divide(es).multiply(100).rename(f'terraclimate_ur_{m}'),
                       tc.select('vpd').multiply(0.01).rename(f'terraclimate_vpd_{m}'),
                       tc.select('vs').multiply(0.01 * 0.748).rename(f'terraclimate_u2_{m}'),
                       tc.select('srad').multiply(0.1 * 0.0864).rename(f'terraclimate_rs_{m}'),
                       tc.select('pet').multiply(0.1 / nd).rename(f'terraclimate_eto_{m}')]
        img = ee.Image.cat(bandas).toFloat()
        linhas = []
        for k in range(0, len(est), 200):
            sub = ee.FeatureCollection(pts.toList(200, k))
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
                                      and c.split('_')[0] in ('br', 'era5', 'terraclimate')}})
        pd.DataFrame(linhas).to_csv(arq, index=False)
        print(f'   grade {ano}: {len(est)} estações', flush=True)


# ------------------------------------------------------------------ 4. análise
def montar():
    est = pd.read_csv(os.path.join(DH, 'estacoes.csv'))
    st = pd.concat(pd.read_csv(x) for x in sorted(glob.glob(os.path.join(DH, 'mensal_*.csv'))))
    gr = pd.concat(pd.read_csv(x) for x in sorted(glob.glob(os.path.join(DH, 'grade', '*.csv'))))
    pw = pd.read_csv(os.path.join(DH, 'power.csv')).rename(columns=lambda c: c if c in ('codigo', 'ano', 'mes')
                                                           else f'power_{c}')
    p = st.merge(gr, on=['codigo', 'ano', 'mes'], how='left').merge(pw, on=['codigo', 'ano', 'mes'], how='left')
    p = p.merge(est[['codigo', 'regiao', 'lat', 'alt']], on='codigo')
    doy = pd.to_datetime(dict(year=p.ano, month=p.mes, day=15)).dt.dayofyear
    for f in ('era5', 'power'):          # ETo FAO-56 com as variáveis mensais da própria base
        if f == 'power':
            es = (D6.e0(p.power_tmax) + D6.e0(p.power_tmin)) / 2
            p['power_vpd'] = es * (1 - p.power_ur / 100)
        p[f'{f}_eto'] = D6.eto_fao56(p[f'{f}_tmax'], p[f'{f}_tmin'], p[f'{f}_ur'], p[f'{f}_u2'], p[f'{f}_rs'], p.lat,
                                     p.alt, doy)
    return p, est


ESTAVEL = (9, 6, 3)          # emenda 2: ano válido = ≥ 9 meses; ≥ 6 anos em 2010–19 e ≥ 3 em 2020–24
ESTAVEL_ESTRITO = (11, 7, 4)  # sensibilidade


def estaveis(p, var, crit=None):
    mm, a, b = crit or ESTAVEL
    c = p.dropna(subset=[var]).groupby(['codigo', 'ano']).mes.nunique().unstack().reindex(columns=ANOS).fillna(0)
    ok = ((c.loc[:, 2010:2019] >= mm).sum(axis=1) >= a) & ((c.loc[:, 2020:2024] >= mm).sum(axis=1) >= b)
    return set(ok[ok].index)


def anos_validos(p, var, crit=None):
    """Pares (código, ano) com ≥ mm meses válidos: só eles entram no salto."""
    mm = (crit or ESTAVEL)[0]
    c = p.dropna(subset=[var]).groupby(['codigo', 'ano']).mes.nunique()
    return set(c[c >= mm].index)


def filtrar(p, var, crit=None):
    x = p[p.codigo.isin(estaveis(p, var, crit))]
    ok = anos_validos(p, var, crit)
    return x[[(c, a) in ok for c, a in zip(x.codigo, x.ano)]]


def saltos(p, var, crit=None):
    _, adit, _ = VARS[var]
    x = filtrar(p, var, crit)
    out = {}
    for f in FONTES:
        col = f'{f}_{var}'
        if col not in x:
            continue
        y = x.dropna(subset=[var, col])
        if adit:
            a = (y[col] - y[var]).groupby([y.codigo, y.ano]).mean().unstack()
            s = a.loc[:, 2020:2024].mean(axis=1) - a.loc[:, 2010:2019].mean(axis=1)
        else:
            y = y[y[var] > 0]
            q = (y.groupby(['codigo', 'ano'])[col].sum() / y.groupby(['codigo', 'ano'])[var].sum()).unstack()
            s = 100 * (q.loc[:, 2020:2024].mean(axis=1) / q.loc[:, 2010:2019].mean(axis=1) - 1)
        out[f] = s
    return pd.DataFrame(out)


def saltos_loop(p, var):
    """A mesma conta escrita de novo (conta em dobro), só para o BR-DWGD."""
    _, adit, _ = VARS[var]
    ok, anos = estaveis(p, var), anos_validos(p, var)
    d = {}
    for r in p[['codigo', 'ano', var, f'br_{var}']].itertuples(index=False):
        if r.codigo not in ok or (r.codigo, r.ano) not in anos or r[2] != r[2] or r[3] != r[3] or (not adit and r[2] <= 0):
            continue
        g = d.setdefault(r.codigo, {}).setdefault(r.ano, [0.0, 0.0, 0])
        g[0] += r[2]
        g[1] += r[3]
        g[2] += 1
    out = {}
    for c, an in d.items():
        val = {a: ((g[1] - g[0]) / g[2] if adit else g[1] / g[0]) for a, g in an.items()}
        b = [val[a] for a in range(2010, 2020) if a in val]
        dp = [val[a] for a in range(2020, 2025) if a in val]
        if b and dp:
            out[c] = (np.mean(dp) - np.mean(b)) if adit else 100 * (np.mean(dp) / np.mean(b) - 1)
    return out


def regra(S, ic, tol):
    fam = {}
    for f, fa in FAMILIA.items():
        if f in S and pd.notna(S[f]):
            fam[fa] = (S[f], ic[f])
    if 'br' not in S or pd.isna(S['br']):
        return 'inconclusivo'
    br, (blo, bhi) = S['br'], ic['br']
    perto = sum(abs(v) <= tol / 2 for v, _ in fam.values())
    longe = sum(abs(v) >= tol and (lo > 0 or hi < 0) for v, (lo, hi) in fam.values())
    if abs(br) >= tol and (blo > 0 or bhi < 0) and perto >= 2:
        return 'DADOS (a grade erra)'
    if abs(br) <= tol / 2 and longe >= 2:
        return 'CLIMA (as referências erram)'
    return 'inconclusivo'


def avaliar(sal, est, var):
    sal = sal.join(est.set_index('codigo')[['regiao']], how='left')
    tol = VARS[var][2]
    linhas = []
    for reg in REGIOES + ['Brasil']:
        g = sal if reg == 'Brasil' else sal[sal.regiao == reg]
        n, minimo = int(g.br.notna().sum()) if 'br' in g else 0, (30 if reg == 'Brasil' else 15)
        S = {f: float(g[f].median()) for f in FONTES if f in g and g[f].notna().sum() >= 5}
        ic = {f: D.bootstrap(g[f]) for f in S}
        dec = regra(S, ic, tol) if n >= minimo else f'inconclusivo (< {minimo} estações)'
        linhas.append({'variavel': var, 'regiao': reg, 'estacoes': n, **{f'S_{f}': S.get(f) for f in FONTES},
                       **{f'IC_{f}': ic.get(f) for f in FONTES}, 'decisao': dec})
    return pd.DataFrame(linhas)


def sintetico(p, est):
    """Tmax inventada sobre os pares reais: (1) estação = ERA5 + ruído, sem degrau real; BR com +1 °C desde 2020 e as
    referências sem degrau → DADOS; (2) estação com +1 °C real desde 2020, BR acompanha, referências sem degrau → CLIMA."""
    rng = np.random.default_rng(11)
    res = {}
    for caso in ('dados', 'clima'):
        q = p.copy()
        base = q.era5_tmax + rng.normal(0, 0.3, len(q))
        deg = np.where(q.ano >= 2020, 1.0, 0.0)
        q['tmax'] = base + (deg if caso == 'clima' else 0)
        for f in ('era5', 'terraclimate', 'power'):
            q[f'{f}_tmax'] = base + rng.normal(0, 0.3, len(q))
        q['br_tmax'] = q.tmax + (deg if caso == 'dados' else 0) + rng.normal(0, 0.1, len(q))
        res[caso] = avaliar(saltos(q, 'tmax'), est, 'tmax').set_index('regiao').loc['Brasil', 'decisao']
    return res['dados'].startswith('DADOS') and res['clima'].startswith('CLIMA'), res


def analise():
    p, est = montar()
    ok, res = sintetico(p, est)
    L = ['# D6-H. Estações automáticas estáveis do INMET (2010–2024): o degrau de 2020 nas variáveis que não são chuva', '',
         'Protocolo `pesquisa/PROTOCOLO_D6_ESTACOES_INMET.md` (seção D6-H). Salto S por estação estável: (grade − estação) '
         'em 2020–24 menos 2010–19 (Tmax, Tmin, UR, VPD) ou (grade ÷ estação) 2020–24 ÷ 2010–19 − 1 em % (radiação, '
         'vento, ETo); mediana das estações e IC 95%. **DADOS** = |S_BR| ≥ T (IC de um lado) e ≥ 2 famílias com |S| ≤ T/2; '
         '**CLIMA** = |S_BR| ≤ T/2 e ≥ 2 famílias com |S| ≥ T (IC de um lado). Famílias: F5 ERA5-Land, F2 TerraClimate, '
         'F4 NASA POWER.', '',
         f'Teste sintético (antes dos dados reais): grade com degrau inventado → {res["dados"]}; degrau real inventado → '
         f'{res["clima"]}. **{"PASSOU" if ok else "FALHOU: resultados reais não olhados"}**', '']
    if not ok:
        open(os.path.join(D6.SAIDA, 'RESULTADOS_D6H.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        raise SystemExit('sintético falhou')
    todas, dif, n2 = [], 0.0, 0
    for var in VARS:
        s = saltos(p, var)
        dd = saltos_loop(p, var)
        dif = max([dif] + [abs(s.loc[c, 'br'] - v) for c, v in dd.items() if c in s.index and pd.notna(s.loc[c, 'br'])])
        n2 += len(dd)
        todas.append(avaliar(s, est, var))
        s.join(est.set_index('codigo')[['uf', 'regiao', 'lat', 'lon']]).to_csv(os.path.join(DH, f'saltos_{var}.csv'))
    t = pd.concat(todas)
    t.to_csv(os.path.join(D6.SAIDA, 'D6H_decisao.csv'), index=False)
    L += [f'Conta em dobro (BR-DWGD): {n2} saltos refeitos; maior diferença {dif:.1e}. **{"OK" if dif < 1e-6 else "DIFERENÇA"}**',
          '', '## Resultado', '',
          '| Variável (T) | Região | Estações | BR-DWGD | ERA5-Land (F5) | TerraClimate (F2) | NASA POWER (F4) | Decisão |',
          '|---|---|---|---|---|---|---|---|']
    for r in t.itertuples():
        nd = 2 if r.variavel == 'vpd' else 1
        cel = [D6.fmt(getattr(r, f'S_{f}'), getattr(r, f'IC_{f}'), nd) for f in FONTES]
        L.append(f'| {D6.NOME[r.variavel]} ({VARS[r.variavel][2]}) | {r.regiao} | {r.estacoes} | ' + ' | '.join(cel) +
                 f' | **{r.decisao}** |')
    L += ['', '## Ano a ano (relato): mediana das estações estáveis de (grade − estação) ou (grade ÷ estação − 1, %), Brasil', '']
    for var in VARS:
        _, adit, _ = VARS[var]
        x = filtrar(p, var)
        lin = []
        for f in FONTES:
            y = x.dropna(subset=[var, f'{f}_{var}'])
            if y.empty:
                continue
            if adit:
                a = (y[f'{f}_{var}'] - y[var]).groupby([y.codigo, y.ano]).mean()
            else:
                y = y[y[var] > 0]
                a = 100 * (y.groupby(['codigo', 'ano'])[f'{f}_{var}'].sum() / y.groupby(['codigo', 'ano'])[var].sum() - 1)
            m = a.groupby(level='ano').median()
            lin.append(f'| {f} | ' + ' | '.join(f'{m.get(ano, np.nan):+.2f}' for ano in ANOS) + ' |')
        L += [f'**{D6.NOME[var]}**', '', '| Base | ' + ' | '.join(str(a) for a in ANOS) + ' |',
              '|---|' + '---|' * len(ANOS)] + lin + ['']
    L += ['## Sensibilidade (relatada): regra estrita (≥ 11 meses; ≥ 7 anos em 2010–19 e ≥ 4 em 2020–24)', '']
    for var in VARS:
        a = avaliar(saltos(p, var, ESTAVEL_ESTRITO), est, var).set_index('regiao').loc['Brasil']
        L.append(f'- {D6.NOME[var]}: Brasil {a.decisao} (BR {D6.fmt(a.S_br, nd=2)}; {a.estacoes} estações)')
    with open(os.path.join(D6.SAIDA, 'RESULTADOS_D6H.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


def main():
    etapa = (sys.argv[1:] or [''])[0]
    if etapa == 'power':
        return power()
    if etapa == 'analise':
        return analise()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    grade(limite)
    if not os.path.exists(os.path.join(DH, 'POWER_PRONTO')):      # a POWER é baixada fora da fila (etapa 2)
        print('   POWER ainda não está completa: análise na próxima rodada.', flush=True)
        raise SystemExit(3)
    analise()


if __name__ == '__main__':
    main()
