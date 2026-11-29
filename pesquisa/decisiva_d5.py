# D5 (pesquisa/PROTOCOLO_D5_PLUVIOMETROS_2026.md): os pluviômetros da ANA de 2026 contra a V1.7 (gravada) e a V1.8
# (proposta, sab-motor#4). Só leitura (ANA; Earth Engine). Etapas (retomável; TEMPO_MAX_MIN):
#   1. inventário: HidroInventario (tipo 2), todo o Brasil, sem fim ou fim ≥ 2025, sem limite por estado;
#   2. séries: HidroSerieHistorica 2025–2026, valores diários; mês completo = todos os dias com valor e status ≠ 0 e ≠ 3
#      (roda sem Earth Engine: pode rodar fora da fila);
#   3. grade (Earth Engine): chuva do SAB_V1 (2025 = BR-DWGD; 2026 = V1.7, só meses todos provisoria_era5), dias ≥ 1 mm
#      e CHIRPS no pixel de cada posto;
#   4. análise: δ_X = (ΣX/Σposto − 1)_2026 − (ΣBR/Σposto − 1)_2025 nos mesmos meses; Δ = mediana; regra do protocolo.
#     python pesquisa/decisiva_d5.py              (tudo)
#     python pesquisa/decisiva_d5.py series       (só 1 e 2, sem Earth Engine)
#     python pesquisa/decisiva_d5.py analise      (só 4)
import calendar
import glob
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decisiva_d1 as D  # noqa: E402  (baixar, campo, REGIAO_UF, bootstrap; não inicia o Earth Engine)

SAIDA = os.path.join(AQUI, 'resultados_decisiva')
D5 = os.path.join(SAIDA, 'd5')
ANOS = (2025, 2026)
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
# A tabela da V1.8 (RAZAO_CHUVA_C3 de 05a_motor_sab_v1_8_SIMULACAO.py, sab-motor#4), copiada sem mudança
RAZAO = {
    1: {'Norte': 1.0830, 'Nordeste': 1.1414, 'Centro-Oeste': 1.0964, 'Sudeste': 0.9915, 'Sul': 1.0527},
    2: {'Norte': 1.0379, 'Nordeste': 1.1541, 'Centro-Oeste': 1.0973, 'Sudeste': 1.0551, 'Sul': 1.0432},
    3: {'Norte': 1.0273, 'Nordeste': 1.1159, 'Centro-Oeste': 1.0943, 'Sudeste': 1.1463, 'Sul': 1.0625},
    4: {'Norte': 1.0517, 'Nordeste': 1.1638, 'Centro-Oeste': 1.1666, 'Sudeste': 1.0868, 'Sul': 1.0134},
    5: {'Norte': 1.0895, 'Nordeste': 1.2155, 'Centro-Oeste': 1.4366, 'Sudeste': 1.1504, 'Sul': 1.1449},
    6: {'Norte': 1.1486, 'Nordeste': 1.1012, 'Centro-Oeste': 1.1543, 'Sudeste': 1.1742, 'Sul': 1.1795},
    7: {'Norte': 1.1855, 'Nordeste': 1.0291, 'Centro-Oeste': 1.5000, 'Sudeste': 1.2187, 'Sul': 1.1388},
    8: {'Norte': 1.2861, 'Nordeste': 1.0548, 'Centro-Oeste': 1.4241, 'Sudeste': 1.0798, 'Sul': 1.1314},
    9: {'Norte': 1.5000, 'Nordeste': 1.0708, 'Centro-Oeste': 1.5000, 'Sudeste': 1.2620, 'Sul': 1.1278},
    10: {'Norte': 1.2901, 'Nordeste': 1.1368, 'Centro-Oeste': 1.2988, 'Sudeste': 1.1057, 'Sul': 1.0502},
    11: {'Norte': 1.1310, 'Nordeste': 1.1470, 'Centro-Oeste': 1.1340, 'Sudeste': 1.1229, 'Sul': 1.0535},
    12: {'Norte': 1.0597, 'Nordeste': 1.1635, 'Centro-Oeste': 1.0477, 'Sudeste': 1.0443, 'Sul': 1.0212},
}
assert len(RAZAO) == 12 and all(0.8 <= r <= 1.5 for v in RAZAO.values() for r in v.values())


# ------------------------------------------------------------------ 1. inventário
def inventario():
    arq = os.path.join(D5, 'inventario.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq)
    s = D.baixar(f'{D.API}/HidroInventario?codEstDE=&codEstATE=&tpEst=2&nmEst=&nmRio=&codSubBacia=&codBacia='
                 '&nmMunicipio=&nmEstado=&sgResp=&sgOper=&telemetrica=')
    linhas = []
    for x in re.findall(r'<Table[^>]*>(.*?)</Table>', s, re.S):
        uf = D.campo(x, 'nmEstado')
        fim = D.campo(x, 'PeriodoPluviometroFim')[:4]
        if uf not in D.REGIAO_UF or (fim and fim < '2025'):
            continue
        try:
            lat, lon = float(D.campo(x, 'Latitude')), float(D.campo(x, 'Longitude'))
        except ValueError:
            continue
        linhas.append({'codigo': int(D.campo(x, 'Codigo')), 'nome': D.campo(x, 'Nome'), 'uf': uf,
                       'regiao': D.REGIAO_UF[uf], 'lat': lat, 'lon': lon, 'operadora': D.campo(x, 'OperadoraSigla'),
                       'responsavel': D.campo(x, 'ResponsavelSigla'), 'telemetrica': D.campo(x, 'TipoEstacaoTelemetrica'),
                       'inicio': D.campo(x, 'PeriodoPluviometroInicio')[:4], 'fim': fim})
    d = pd.DataFrame(linhas).drop_duplicates('codigo').sort_values(['uf', 'codigo'])
    os.makedirs(D5, exist_ok=True)
    d.to_csv(arq, index=False)
    print(f'   inventário: {len(d)} postos de chuva sem fim antes de 2025', flush=True)
    return d


# ------------------------------------------------------------------ 2. séries
def serie(cod):
    s = D.baixar(f'{D.API}/HidroSerieHistorica?codEstacao={cod}&dataInicio=01/01/2025&dataFim=31/12/2026&tipoDados=2'
                 '&nivelConsistencia=')
    m = {}
    for x in re.findall(r'<SerieHistorica[^>]*>(.*?)</SerieHistorica>', s, re.S):
        data = D.campo(x, 'DataHora')[:7]
        if not data:
            continue
        a, mm = int(data[:4]), int(data[5:7])
        if a not in ANOS:
            continue
        nivel = int(D.campo(x, 'NivelConsistencia') or 1)
        nd = calendar.monthrange(a, mm)[1]
        vals, st = [], []
        for d in range(1, nd + 1):
            v, t = D.campo(x, f'Chuva{d:02d}'), D.campo(x, f'Chuva{d:02d}Status')
            vals.append(float(v) if v not in ('', None) else np.nan)
            st.append(int(t) if t not in ('', None) else 0)
        vals = np.array(vals)
        completo = bool(np.isfinite(vals).all() and all(t not in (0, 3) for t in st))
        reg = {'codigo': cod, 'ano': a, 'mes': mm, 'nivel': nivel, 'completo': completo,
               'status1': bool(completo and all(t == 1 for t in st)),
               'chuva': float(np.nansum(vals)) if completo else np.nan,
               'dias_chuva': int((vals >= 1).sum()) if completo else np.nan}
        if (a, mm) not in m or nivel > m[(a, mm)]['nivel']:
            m[(a, mm)] = reg
    return pd.DataFrame(list(m.values()))


def series(inv, limite, workers=int(os.environ.get('D5_WORKERS') or 4)):
    os.makedirs(os.path.join(D5, 'series'), exist_ok=True)
    feito = os.path.join(D5, 'consultados.csv')
    cons = pd.read_csv(feito) if os.path.exists(feito) else pd.DataFrame(columns=['codigo', 'meses_2026', 'pareados'])
    falta = [c for c in inv.codigo if c not in set(cons.codigo)]
    print(f'   séries: {len(cons)} já consultados, {len(falta)} faltam', flush=True)
    novos, seguidas = [], 0

    def um(cod):
        try:
            return cod, serie(cod)
        except RuntimeError:
            return cod, None

    with ThreadPoolExecutor(workers) as ex:
        for k in range(0, len(falta), 40):
            if time.time() > limite:
                pd.concat([cons, pd.DataFrame(novos)]).to_csv(feito, index=False)
                raise SystemExit(3)
            for cod, s in ex.map(um, falta[k:k + 40]):
                if s is None:
                    seguidas += 1
                    print(f'   ⚠️ posto {cod} sem resposta da ANA (pulado; {seguidas} seguidos)', flush=True)
                    if seguidas >= 12:
                        pd.concat([cons, pd.DataFrame(novos)]).to_csv(feito, index=False)
                        print('   ANA fora do ar: andamento guardado (rodar de novo continua).', flush=True)
                        raise SystemExit(3)
                    continue
                seguidas = 0
                n26, npar = 0, 0
                if not s.empty:
                    c = s[s.completo]
                    n26 = int((c.ano == 2026).sum())
                    npar = len(set(c[c.ano == 2025].mes) & set(c[c.ano == 2026].mes))
                    if n26:
                        s.to_csv(os.path.join(D5, 'series', f'{cod}.csv'), index=False)
                novos.append({'codigo': cod, 'meses_2026': n26, 'pareados': npar})
            pd.concat([cons, pd.DataFrame(novos)]).to_csv(feito, index=False)
            print(f'   séries: {len(cons) + len(novos)} de {len(inv)}', flush=True)
    t = pd.concat([cons, pd.DataFrame(novos)])
    t.to_csv(feito, index=False)
    return t


# ------------------------------------------------------------------ 3. grade (Earth Engine)
def grade(limite):
    import ee
    import validar_2026_independente as v
    inv = pd.read_csv(os.path.join(D5, 'inventario.csv')).set_index('codigo')
    cods = sorted(int(os.path.basename(x)[:-4]) for x in glob.glob(os.path.join(D5, 'series', '*.csv')))
    pts = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(inv.loc[c, 'lon']), float(inv.loc[c, 'lat'])]),
                                           {'codigo': c}) for c in cods])
    os.makedirs(os.path.join(D5, 'grade'), exist_ok=True)
    for ano in ANOS:
        arq = os.path.join(D5, 'grade', f'{ano}.csv')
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
            pr = col.select('pr_mm')
            bandas += [pr.sum().rename(f'sab_{m}'), pr.map(lambda i: i.gte(1)).sum().rename(f'sabdias_{m}'),
                       ee.ImageCollection('UCSB-CHG/CHIRPS/PENTAD').filterDate(ini, fim).select('precipitation').sum()
                       .rename(f'chirps_{m}')]
        print(f'   grade {ano}: meses completos {[m for m in info if info[m]]}', flush=True)
        img = ee.Image.cat(bandas).toFloat()
        linhas = []
        for k in range(0, len(cods), 500):
            sub = ee.FeatureCollection(pts.toList(500, k))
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
                                   'sab': p.get(f'sab_{m}'), 'sab_dias': p.get(f'sabdias_{m}'),
                                   'chirps': p.get(f'chirps_{m}')})
        pd.DataFrame(linhas).to_csv(arq, index=False)
        print(f'   grade {ano}: {len(cods)} postos', flush=True)


# ------------------------------------------------------------------ 4. análise
def montar():
    inv = pd.read_csv(os.path.join(D5, 'inventario.csv'))
    se = pd.concat(pd.read_csv(x) for x in glob.glob(os.path.join(D5, 'series', '*.csv')))
    gr = pd.concat(pd.read_csv(x) for x in sorted(glob.glob(os.path.join(D5, 'grade', '*.csv'))))
    p = se.merge(gr, on=['codigo', 'ano', 'mes'], how='inner').merge(inv[['codigo', 'regiao', 'uf', 'operadora', 'lat',
                                                                          'lon']], on='codigo')
    p = p[p.completo.astype(bool) & p.grade_completa.astype(bool) & p.sab.notna()]
    return p, inv


def deltas(p, razao=None):
    """Um posto por linha: r de cada produto e δ_V17, δ_V18, δ_CHIRPS (p.p.). razao(mes, regiao) → fator da V1.8."""
    razao = razao or (lambda m, r: RAZAO[m][r])
    p = p.copy()
    p['v18'] = p.sab * [razao(m, r) for m, r in zip(p.mes, p.regiao)]
    a, b = p[p.ano == 2025], p[p.ano == 2026]
    meses = a[['codigo', 'mes']].merge(b[['codigo', 'mes']])
    a = a.merge(meses)
    b = b.merge(meses)
    sa = a.groupby('codigo')[['chuva', 'sab', 'chirps']].sum()
    sb = b.groupby('codigo')[['chuva', 'sab', 'v18', 'chirps']].sum()
    n = meses.groupby('codigo').size().rename('meses')
    t = pd.DataFrame({'meses': n, 'posto25': sa.chuva, 'posto26': sb.chuva})
    t['r_br25'] = 100 * (sa.sab / sa.chuva - 1)
    t['r_v17'] = 100 * (sb.sab / sb.chuva - 1)
    t['r_v18'] = 100 * (sb.v18 / sb.chuva - 1)
    t['r_ch25'] = 100 * (sa.chirps / sa.chuva - 1)
    t['r_ch26'] = 100 * (sb.chirps / sb.chuva - 1)
    t = t[(t.meses >= 3) & (t.posto25 >= 30) & (t.posto26 >= 30)]
    t['d_v17'] = t.r_v17 - t.r_br25
    t['d_v18'] = t.r_v18 - t.r_br25
    t['d_chirps'] = t.r_ch26 - t.r_ch25
    return t


def deltas_loop(p):
    """A mesma conta escrita de novo (conta em dobro): só δ_V17 e δ_V18."""
    s = {}
    for r in p[['codigo', 'ano', 'mes', 'chuva', 'sab', 'regiao']].itertuples(index=False):
        s.setdefault(r.codigo, {}).setdefault(r.ano, {})[r.mes] = (r.chuva, r.sab, r.regiao)
    out = {}
    for c, anos in s.items():
        ms = sorted(set(anos.get(2025, {})) & set(anos.get(2026, {})))
        if len(ms) < 3:
            continue
        g25 = sum(anos[2025][m][0] for m in ms)
        b25 = sum(anos[2025][m][1] for m in ms)
        g26 = sum(anos[2026][m][0] for m in ms)
        b26 = sum(anos[2026][m][1] for m in ms)
        v18 = sum(anos[2026][m][1] * RAZAO[m][anos[2026][m][2]] for m in ms)
        if g25 < 30 or g26 < 30:
            continue
        out[c] = (100 * (b26 / g26 - b25 / g25), 100 * (v18 / g26 - b25 / g25))
    return out


def regra(d17, d18, ic18):
    if abs(d18) <= 5 and abs(d18) < abs(d17):
        return 'V1.8 aprovada'
    if abs(d18) > abs(d17) + 2:
        return 'V1.8 piora (fator 1 nesta região)'
    if abs(d18) > 5 and (ic18[0] > 0 or ic18[1] < 0):
        return 'ajuste pelos pluviômetros indicado (V1.9)'
    return 'sem ganho (manter V1.7)'


def avaliar(t, reg_de):
    t = t.join(reg_de, how='left')
    linhas = []
    for reg in REGIOES + ['Brasil']:
        g = t if reg == 'Brasil' else t[t.regiao == reg]
        n = len(g)
        if n < 30:
            linhas.append({'regiao': reg, 'postos': n, 'decisao': 'inconclusivo (< 30 postos)',
                           **{k: (float(g[k].median()) if n else np.nan) for k in ('d_v17', 'd_v18', 'd_chirps')}})
            continue
        ic = {k: D.bootstrap(g[k]) for k in ('d_v17', 'd_v18', 'd_chirps')}
        d17, d18 = float(g.d_v17.median()), float(g.d_v18.median())
        linhas.append({'regiao': reg, 'postos': n, 'd_v17': d17, 'ic_v17': ic['d_v17'], 'd_v18': d18,
                       'ic_v18': ic['d_v18'], 'd_chirps': float(g.d_chirps.median()), 'ic_chirps': ic['d_chirps'],
                       'r_br25': float(g.r_br25.median()), 'mad_br25': float((g.r_br25 - g.r_br25.median()).abs().median()),
                       'decisao': regra(d17, d18, ic['d_v18'])})
    return pd.DataFrame(linhas)


def sintetico(p, reg_de):
    """Postos inventados sobre os pares reais: cada posto tem um erro de representação próprio k (igual nos dois anos);
    2025: BR = posto × k; 2026: V1.7 = posto × k × 0,90. Fator 1,10 → aprovada; fator 1,40 → piora."""
    rng = np.random.default_rng(5)
    k = pd.Series(np.exp(rng.normal(0, 0.15, p.codigo.nunique())), index=p.codigo.unique())
    q = p.copy()
    ruido = 1 + rng.normal(0, 0.03, len(q))
    q['sab'] = q.chuva * q.codigo.map(k) * np.where(q.ano == 2026, 0.90, 1.0) * ruido
    res = {}
    for nome, f in (('aprova', 1.10), ('piora', 1.40)):
        t = deltas(q, razao=lambda m, r, f=f: f)
        res[nome] = avaliar(t, reg_de).set_index('regiao').loc['Brasil', 'decisao']
    ok = res['aprova'] == 'V1.8 aprovada' and res['piora'].startswith('V1.8 piora')
    return ok, res


def fmt(v, ic=None):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return '-'
    s = f'{v:+.1f}'
    if ic is not None and isinstance(ic, tuple) and not np.isnan(ic[0]):
        s += f' [{ic[0]:+.1f}; {ic[1]:+.1f}]'
    return s


def analise():
    p, inv = montar()
    reg_de = inv.set_index('codigo')[['regiao']]
    ok, res = sintetico(p, reg_de)
    L = ['# D5. Pluviômetros da ANA de 2026 × V1.7 (gravada) e V1.8 (proposta)', '',
         'Protocolo `pesquisa/PROTOCOLO_D5_PLUVIOMETROS_2026.md`. Para cada posto: δ = (produto ÷ posto − 1) em 2026 menos '
         '(BR-DWGD ÷ posto − 1) em 2025, nos mesmos meses (tira o erro ponto × pixel, que é o mesmo nos dois anos). '
         'Δ = mediana dos postos, em pontos percentuais; IC 95% por reamostragem. **Aprovada** = |Δ_V1.8| ≤ 5 e menor que '
         '|Δ_V1.7|; **piora** = |Δ_V1.8| > |Δ_V1.7| + 2; **ajuste indicado** = |Δ_V1.8| > 5 com IC de um lado só.', '',
         f'Teste sintético (antes dos dados reais): fator 1,10 → {res["aprova"]}; fator 1,40 → {res["piora"]}. '
         f'**{"PASSOU" if ok else "FALHOU: resultados reais não olhados"}**', '']
    if not ok:
        open(os.path.join(SAIDA, 'RESULTADOS_D5.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        raise SystemExit('sintético falhou')
    t = deltas(p)
    dd = deltas_loop(p)
    dif = max(max(abs(t.loc[c, 'd_v17'] - a), abs(t.loc[c, 'd_v18'] - b)) for c, (a, b) in dd.items() if c in t.index)
    L += [f'Conta em dobro: {len(dd)} postos refeitos por outra implementação; maior diferença {dif:.1e} p.p. '
          f'**{"OK" if dif < 1e-6 and len(dd) == len(t) else "DIFERENÇA"}**', '']
    a = avaliar(t, reg_de)
    t.join(inv.set_index('codigo')[['uf', 'regiao', 'lat', 'lon', 'operadora']]).to_csv(
        os.path.join(SAIDA, 'D5_postos.csv'))
    a.to_csv(os.path.join(SAIDA, 'D5_decisao.csv'), index=False)
    L += ['## Resultado', '',
          '| Região | Postos | BR-DWGD 2025 ÷ posto (mediana; desvio típico) | Δ V1.7 | Δ V1.8 | Δ CHIRPS (relato) | Decisão |',
          '|---|---|---|---|---|---|---|']
    for r in a.itertuples():
        L.append(f'| {r.regiao} | {r.postos} | {fmt(getattr(r, "r_br25", np.nan))}% '
                 f'(±{getattr(r, "mad_br25", np.nan):.1f}) | {fmt(r.d_v17, getattr(r, "ic_v17", None))} | '
                 f'{fmt(r.d_v18, getattr(r, "ic_v18", None))} | {fmt(r.d_chirps, getattr(r, "ic_chirps", None))} | '
                 f'**{r.decisao}** |')
    br = a.set_index('regiao')
    piora = [r for r in REGIOES if str(br.loc[r, 'decisao']).startswith('V1.8 piora')]
    rec = ('gravar a V1.8' if br.loc['Brasil', 'decisao'] == 'V1.8 aprovada' and not piora else
           ('gravar a V1.8 com fator 1 em ' + ', '.join(piora) if br.loc['Brasil', 'decisao'] == 'V1.8 aprovada'
            else 'não gravar a V1.8 como está'))
    L += ['', f'**Recomendação da regra (vai ao responsável; nada é gravado):** {rec}.', '']
    # relato: a V1.8 revista (29/11) = razão de 25/11 com fator 1 nas regiões em "piora"
    if piora:
        tr = deltas(p, razao=lambda m, r: 1.0 if r in piora else RAZAO[m][r])
        ar = avaliar(tr, reg_de).set_index('regiao')
        L += [f'Relato: **V1.8 revista** (fator 1 em {", ".join(piora)}): ' + '; '.join(
            f'{reg} {fmt(ar.loc[reg, "d_v18"], ar.loc[reg].get("ic_v18"))}' for reg in REGIOES + ['Brasil']) + ' p.p.', '']

    # relatos
    L += ['## Mês a mês (relato): razão das somas de todos os postos, 2026 (produto) menos 2025 (BR-DWGD), p.p.', '',
          '| Região | Mês | Postos | V1.7 | V1.8 | Fator V1.8 |', '|---|---|---|---|---|---|']
    q = p.copy()
    q['v18'] = q.sab * [RAZAO[m][r] for m, r in zip(q.mes, q.regiao)]
    q = q[q.codigo.isin(t.index)]
    for reg in REGIOES:
        for m in range(1, 13):
            x = q[(q.regiao == reg) & (q.mes == m)]
            a5, a6 = x[x.ano == 2025], x[x.ano == 2026]
            comuns = set(a5.codigo) & set(a6.codigo)
            if len(comuns) < 10:
                continue
            a5, a6 = a5[a5.codigo.isin(comuns)], a6[a6.codigo.isin(comuns)]
            base = a5.sab.sum() / a5.chuva.sum()
            L.append(f'| {reg} | {m} | {len(comuns)} | {100 * (a6.sab.sum() / a6.chuva.sum() - base):+.1f} | '
                     f'{100 * (a6.v18.sum() / a6.chuva.sum() - base):+.1f} | {RAZAO[m][reg]:.3f} |')
    L += ['', '## Dias de chuva (relato; meses com todos os dias status 1)', '']
    w = p[p.status1.astype(bool) & p.sab_dias.notna() & p.codigo.isin(t.index)]
    lin = []
    for reg in REGIOES + ['Brasil']:
        x = w if reg == 'Brasil' else w[w.regiao == reg]
        f = {}
        for ano in ANOS:
            y = x[x.ano == ano]
            f[ano] = y.sab_dias.sum() / max(y.dias_chuva.sum(), 1)
        lin.append(f'{reg}: pixel ÷ posto (dias ≥ 1 mm) 2025 = {f[2025]:.2f}, 2026 = {f[2026]:.2f}')
    L += ['- ' + x for x in lin] + ['']
    L += ['## Escala ponto × pixel (relato)', '',
          f'- Desvio típico do BR-DWGD 2025 ÷ posto (mediana do |desvio|): {(t.r_br25 - t.r_br25.median()).abs().median():.1f}% '
          '(é o erro de representação; o δ tira a parte fixa dele).']
    inv2 = inv.set_index('codigo').loc[t.index]
    pix = (np.floor((inv2.lon + 73.9) / 0.1)).astype(int).astype(str) + '_' + (np.floor((5.4 - inv2.lat) / 0.1)).astype(int).astype(str)
    multi = pix[pix.duplicated(keep=False)]
    L.append(f'- Pixels com ≥ 2 postos: {multi.nunique()} ({len(multi)} postos); |δ_V1.7| mediano nesses postos '
             f'{t.loc[multi.index].d_v17.abs().median():.1f} p.p. × {t.d_v17.abs().median():.1f} p.p. em todos.')
    L += ['', '## Sensibilidade (relatada)', '']
    for nome, sel in (('só postos com ≥ 6 meses', t.meses >= 6),
                      ('sem os postos fora de mediana ± 5 desvios', (t.d_v17 - t.d_v17.median()).abs()
                       <= 5 * (t.d_v17 - t.d_v17.median()).abs().median()),
                      ('só da rede da ANA (operada pelo SGB-CPRM)', t.index.isin(inv[inv.operadora.isin(['ANA', 'CPRM', 'SGB', 'SGB-CPRM']) | (inv.responsavel == 'ANA')].codigo))):
        tt = avaliar(t[sel], reg_de)
        L.append(f'- {nome}: ' + '; '.join(f'{r.regiao} {r.decisao} (V1.7 {fmt(r.d_v17)}, V1.8 {fmt(r.d_v18)}; '
                                            f'{r.postos} postos)' for r in tt.itertuples()))
    L += ['', '## Cobertura', '']
    c = t.join(inv.set_index('codigo')[['uf']]).groupby('uf').size()
    L.append('Postos usados por estado: ' + '; '.join(f'{u} {n}' for u, n in c.items()))
    sem = sorted(set(D.REGIAO_UF) - set(c.index))
    L.append(f'Estados sem posto usável: {", ".join(sem) or "nenhum"}.')
    m26 = p[(p.ano == 2026) & p.codigo.isin(t.index)].groupby('mes').codigo.nunique()
    L.append('Postos com mês completo em 2026, por mês: ' + '; '.join(f'{m}: {n}' for m, n in m26.items()))
    niv = p[p.ano == 2026].nivel.value_counts().to_dict()
    L.append(f'Nível dos meses de 2026: {niv} (1 = bruto, 2 = consistido).')
    with open(os.path.join(SAIDA, 'RESULTADOS_D5.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


def main():
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    etapa = (sys.argv[1:] or [''])[0]
    if etapa == 'analise':
        return analise()
    inv = inventario()
    if not glob.glob(os.path.join(D5, 'SERIES_PRONTAS')):
        series(inv, limite)
        open(os.path.join(D5, 'SERIES_PRONTAS'), 'w').write(time.strftime('%d/%m/%Y %H:%M UTC\n'))
    if etapa == 'series':
        return
    grade(limite)
    analise()


if __name__ == '__main__':
    main()
