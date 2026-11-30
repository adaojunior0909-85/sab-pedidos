# D8: correção da previsão GFS (pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md, aprovado e CONGELADO em 30/11/2026).
# Lê as fotografias da previsão (rotinas/resultados/previsao/fotografias/, inclusive conferidas/) e, para cada dia-alvo
# que já virou ERA5 no banco, o dia ERA5 (R1) relido nos mesmos 706 pontos (só leitura; guardado em d8_referencia/).
# Aplica os candidatos G0–G3 por variável de entrada × faixa de prazo × região, com 2 dobras por dia-alvo, e a regra da
# seção 6 (C1–C5). Derivadas (VPD, ETo FAO-56) recalculadas das entradas. O balde (seção 3): a réplica ainda não está
# implementada nesta versão; pela própria seção 3, as 6 variáveis do balde ficam só no relato até a réplica passar na
# conferência. C4 (veto das estações) só se aplica quando houver dados da ANA/INMET (D18); sem eles, é dito.
#     python rotinas/previsao/d8_analise.py            (relê o ERA5 que faltar; precisa da credencial)
#     python rotinas/previsao/d8_analise.py --offline  (só com as referências já guardadas)
import glob
import os
import sys
from datetime import date

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
PREV = os.path.join(RAIZ, 'rotinas', 'resultados', 'previsao')
REF = os.path.join(PREV, 'd8_referencia')
SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d8')
ENTRADAS = {'tmax_C': 'adit', 'tmin_C': 'adit', 'RH': 'adit', 'pr_mm': 'mult', 'rs': 'mult', 'u2': 'mult'}
NOMES = {'tmax_C': 'Tmax', 'tmin_C': 'Tmin', 'RH': 'UR', 'pr_mm': 'Chuva', 'rs': 'Radiação', 'u2': 'Vento',
         'vpd': 'VPD', 'eto': 'ETo'}
FAIXAS = ['L1', 'L2a5', 'L6a10', 'L11a15']
MIN_DIAS = 10
SEMENTE = 20261130
UF_REG = {'acre': 'Norte', 'amapa': 'Norte', 'amazonas': 'Norte', 'para': 'Norte', 'rondonia': 'Norte',
          'roraima': 'Norte', 'tocantins': 'Norte', 'alagoas': 'Nordeste', 'bahia': 'Nordeste', 'ceara': 'Nordeste',
          'maranhao': 'Nordeste', 'paraiba': 'Nordeste', 'pernambuco': 'Nordeste', 'piaui': 'Nordeste',
          'rio grande do norte': 'Nordeste', 'sergipe': 'Nordeste', 'distrito federal': 'Centro-Oeste',
          'goias': 'Centro-Oeste', 'mato grosso': 'Centro-Oeste', 'mato grosso do sul': 'Centro-Oeste',
          'espirito santo': 'Sudeste', 'minas gerais': 'Sudeste', 'rio de janeiro': 'Sudeste', 'sao paulo': 'Sudeste',
          'parana': 'Sul', 'rio grande do sul': 'Sul', 'santa catarina': 'Sul'}


def sem_acento(t):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', str(t)) if unicodedata.category(c) != 'Mn').lower().strip()


def faixa(prazo):
    return 'L1' if prazo <= 1 else 'L2a5' if prazo <= 5 else 'L6a10' if prazo <= 10 else 'L11a15'


# ------------------------------------------------------------------ física (as fórmulas do motor, FAO-56)
def es(t):
    return 0.6108 * np.exp(17.27 * t / (t + 237.3))


def vpd(tmax, tmin, ur):
    e = (es(tmax) + es(tmin)) / 2
    return np.maximum(e - e * ur / 100, 0)


def ra(lat, doy):
    phi = np.radians(lat)
    dr = 1 + 0.033 * np.cos(2 * np.pi * doy / 365)
    dec = 0.409 * np.sin(2 * np.pi * doy / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(dec), -1, 1))
    return 24 * 60 / np.pi * 0.0820 * dr * (ws * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(ws))


def eto(tmax, tmin, ur, u2, rs, lat, alt, doy):
    t = (tmax + tmin) / 2
    esm = (es(tmax) + es(tmin)) / 2
    ea = esm * ur / 100
    delta = 4098 * es(t) / (t + 237.3) ** 2
    p = 101.3 * ((293 - 0.0065 * alt) / 293) ** 5.26
    gama = 0.000665 * p
    rso = (0.75 + 2e-5 * alt) * ra(lat, doy)
    rns = 0.77 * rs
    rnl = 4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * np.sqrt(np.maximum(ea, 0))) * \
        (1.35 * np.minimum(rs / np.maximum(rso, 0.1), 1) - 0.35)
    rn = rns - rnl
    return np.maximum((0.408 * delta * rn + gama * 900 / (t + 273) * u2 * (esm - ea)) / (delta + gama * (1 + 0.34 * u2)), 0)


# ------------------------------------------------------------------ dados
def fotografias():
    arqs = sorted(glob.glob(os.path.join(PREV, 'fotografias', '*.csv.gz')) +
                  glob.glob(os.path.join(PREV, 'fotografias', 'conferidas', '*.csv.gz')))
    out = []
    for a in arqs:
        f = pd.read_csv(a, dtype={'id': str})
        f = f[f.tipo == 'previsao'].copy()
        f['emissao'] = os.path.basename(a)[:10]
        out.append(f)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def referencias(datas, offline):
    os.makedirs(REF, exist_ok=True)
    falta = [d for d in datas if not os.path.exists(os.path.join(REF, f'{d}.csv.gz'))]
    if falta and not offline:
        sys.path.insert(0, AQUI)
        import ee
        import acerto_previsao as ap
        ee.Initialize(project=ap.sp.PROJETO)
        hoje = date.today()
        inv = ap.inventario(hoje)
        pts = ap.pontos()
        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon, r.lat]), {'id': r.id}) for r in pts.itertuples()])
        for d in falta:
            if inv.get(date.fromisoformat(d)) != 'provisoria_era5':
                continue
            a = ap.amostrar(ap.imagem(date.fromisoformat(d)), fc)
            a['versao_algoritmo'] = ap.extras(date.fromisoformat(d)).get('versao_algoritmo')
            a.round(4).to_csv(os.path.join(REF, f'{d}.csv.gz'), index=False)
            print(f'   R1 {d}: {len(a)} pontos', flush=True)
    out = []
    for a in glob.glob(os.path.join(REF, '*.csv.gz')):
        r = pd.read_csv(a, dtype={'id': str})
        r['data'] = os.path.basename(a)[:10]
        out.append(r)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def montar(fot, ref, pts):
    cols = list(ENTRADAS)
    f = fot[['emissao', 'data', 'id'] + cols].merge(ref[['data', 'id'] + cols], on=['data', 'id'], suffixes=('', '_r1'))
    if 'versao_algoritmo' in ref:            # a análise não mistura versões (seção 2)
        maioria = ref.versao_algoritmo.mode().iloc[0] if ref.versao_algoritmo.notna().any() else None
        if maioria:
            ok = set(ref.loc[ref.versao_algoritmo == maioria, 'data'])
            f = f[f.data.isin(ok)]
    f['prazo'] = (pd.to_datetime(f.data) - pd.to_datetime(f.emissao)).dt.days
    f = f[f.prazo >= 1]
    f['faixa'] = f.prazo.map(faixa)
    f = f.merge(pts[['id', 'lat', 'alt', 'regiao']], on='id', how='left')
    f['doy'] = pd.to_datetime(f.data).dt.dayofyear
    return f


# ------------------------------------------------------------------ candidatos
def ajustar(treino, v, tipo, cand, rng):
    """Parâmetro do candidato na célula (deslocamento ou fator), estimado no treino; None = neutro."""
    x, r = treino[v], treino[v + '_r1']
    ok = x.notna() & r.notna()
    x, r, dias = x[ok], r[ok], treino.loc[ok, 'data']
    if cand == 'G0' or len(x) == 0:
        return None
    if tipo == 'adit':
        par = float((x - r).mean())
    else:
        if v == 'pr_mm' and r.groupby(dias).mean().mean() < 1:
            return None
        par = float(np.clip(r.sum() / max(x.sum(), 1e-6), 0.80, 1.25))
    if cand == 'G3':      # só onde o viés do treino tem IC 95% sem o zero (bootstrap por dia-alvo)
        dd = sorted(dias.unique())
        g = pd.DataFrame({'d': dias.values, 'e': (x - r).values})
        por = g.groupby('d').e.mean().reindex(dd).values
        bs = [rng.choice(por, len(por)).mean() for _ in range(1000)]
        lo, hi = np.percentile(bs, [2.5, 97.5])
        if lo <= 0 <= hi:
            return None
    return par


def aplicar(df, v, tipo, par):
    out = df[v].copy()
    if par is None:
        return out
    return out - par if tipo == 'adit' else out * par


def fisica(df):
    """[C5] Física depois da correção (como no motor): amplitude mínima de 1 °C, UR 0–100, nada negativo, Rs ≤ céu claro."""
    d = df.copy()
    d['tmax_C'] = np.maximum(d['tmax_C'], d['tmin_C'] + 1)
    d['RH'] = d['RH'].clip(0, 100)
    for v in ('pr_mm', 'rs', 'u2'):
        d[v] = d[v].clip(lower=0)
    d['rs'] = np.minimum(d['rs'], (0.75 + 2e-5 * d.alt) * ra(d.lat, d.doy))
    return d


def derivadas(d, suf=''):
    g = lambda v: d[v + suf]  # noqa: E731
    return vpd(g('tmax_C'), g('tmin_C'), g('RH')), eto(g('tmax_C'), g('tmin_C'), g('RH'), g('u2'), g('rs'), d.lat, d.alt, d.doy)


def mae(a, b):
    m = a.notna() & b.notna()
    return float((a[m] - b[m]).abs().mean()) if m.any() else np.nan


def vies(a, b):
    m = a.notna() & b.notna()
    return float((a[m] - b[m]).mean()) if m.any() else np.nan


# ------------------------------------------------------------------ teste fora da amostra
def avaliar(f):
    rng = np.random.default_rng(SEMENTE)
    linhas, fatores = [], []
    for (fx, reg), cel in f.groupby(['faixa', 'regiao']):
        dias = sorted(cel.data.unique())
        metade = len(dias) // 2
        dobras = [(dias[:metade], dias[metade:]), (dias[metade:], dias[:metade])]
        suficiente = all(len(tr) >= MIN_DIAS and len(te) >= MIN_DIAS for tr, te in dobras)
        vpd_r1, eto_r1 = derivadas(cel, '_r1')
        base = fisica(cel)
        vpd0, eto0 = derivadas(base)
        for v, tipo in ENTRADAS.items():
            cands = ['G0', 'G1' if tipo == 'adit' else 'G2', 'G3']
            res = {}
            for cand in cands:
                por_dobra = []
                for k, (tr, te) in enumerate(dobras):
                    if not suficiente:
                        por_dobra.append(None)
                        continue
                    par = ajustar(cel[cel.data.isin(tr)], v, tipo, cand, rng)
                    teste = cel[cel.data.isin(te)].copy()
                    corr = teste.copy()
                    corr[v] = aplicar(teste, v, tipo, par)
                    corr = fisica(corr)
                    t0 = fisica(teste)
                    v_c, e_c = derivadas(corr)
                    v_0, e_0 = derivadas(t0)
                    vr, er = vpd_r1.loc[teste.index], eto_r1.loc[teste.index]
                    viol = int(((corr.tmin_C > corr.tmax_C) | (corr.RH < 0) | (corr.RH > 100) |
                                (corr[['pr_mm', 'rs', 'u2']] < 0).any(axis=1)).sum())
                    por_dobra.append({'par': par, 'mae0': mae(t0[v], teste[v + '_r1']), 'mae': mae(corr[v], teste[v + '_r1']),
                                      'vies0': vies(t0[v], teste[v + '_r1']), 'vies': vies(corr[v], teste[v + '_r1']),
                                      'mae_vpd0': mae(v_0, vr), 'mae_vpd': mae(v_c, vr),
                                      'mae_eto0': mae(e_0, er), 'mae_eto': mae(e_c, er), 'viol': viol})
                res[cand] = por_dobra
            # regra C1–C5 (C3 só com as derivadas; o balde fica no relato; C4 sem estações não se aplica)
            passa = {}
            for cand in cands[1:]:
                ok = suficiente
                for r in (res[cand] if suficiente else []):
                    if r['par'] is None:
                        ok = False
                        break
                    queda = r['mae0'] - r['mae']
                    c1 = (queda >= 0.05 * r['mae0']) or (v in ('tmax_C', 'tmin_C') and queda >= 0.1) or (v == 'RH' and queda >= 0.5)
                    c2 = abs(r['vies']) < abs(r['vies0']) and not (np.sign(r['vies']) != np.sign(r['vies0'])
                                                                    and abs(r['vies']) > abs(r['vies0']) / 2)
                    c3 = r['mae_vpd'] <= r['mae_vpd0'] * 1.02 and r['mae_eto'] <= r['mae_eto0'] * 1.02
                    c5 = r['viol'] == 0
                    ok = ok and c1 and c2 and c3 and c5
                passa[cand] = ok
            aprov = [c for c in cands[1:] if passa.get(c)]
            if aprov:
                esc = min(aprov, key=lambda c: (np.mean([r['mae'] for r in res[c]]), 0 if c == 'G3' else 1))
            else:
                esc = 'G0'
            r0 = res['G0']
            linhas.append({'variavel': NOMES[v], 'faixa': fx, 'regiao': reg, 'dias_alvo': len(dias),
                           'suficiente': suficiente, 'escolhido': esc,
                           **{f'{c}_passa': passa.get(c) for c in cands[1:]},
                           'mae_G0': np.nan if not suficiente else np.mean([r['mae'] for r in r0]),
                           'mae_escolhido': np.nan if not suficiente else np.mean([r['mae'] for r in res[esc]]),
                           'vies_G0': np.nan if not suficiente else np.mean([r['vies'] for r in r0])})
            if esc != 'G0':
                par_tudo = ajustar(cel, v, tipo, esc, rng)        # seção 7, passo 1: reestimado com todos os dias
                fatores.append({'variavel': v, 'faixa': fx, 'regiao': reg, 'candidato': esc, 'parametro': par_tudo,
                                'tipo': 'deslocamento' if tipo == 'adit' else 'fator'})
    return pd.DataFrame(linhas), pd.DataFrame(fatores)


def relatorio(tab, fat, f, ref):
    L = ['# D8: correção da previsão GFS (resultado)', '',
         'Protocolo aprovado e congelado: `pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md`. R1 = o dia ERA5 que substitui o dia '
         'previsto, relido no banco. Duas dobras por dia-alvo; mínimo de 10 dias-alvo por dobra (abaixo disso, G0).', '',
         f'- Emissões: {f.emissao.nunique()}; dias-alvo conferidos: {f.data.nunique()} ({f.data.min()} a {f.data.max()}); '
         f'pares ponto × dia: {len(f):,}'.replace(',', '.'),
         '- **C4 (veto das estações):** sem dados da ANA/INMET no período ainda (D18): não se aplica nesta rodada.',
         '- **Balde (6 variáveis):** réplica ainda não implementada; pela seção 3, ficam só no relato.', '']
    if not tab.suficiente.any():
        L += ['**Relato prévio:** nenhuma célula tem ainda 10 dias-alvo por dobra; nada é decidido. A decisão vem quando '
              'L1, L2a5 e L6a10 tiverem dias suficientes em todas as regiões (seção 9).', '']
    L += ['## Por variável × faixa × região', '',
          '| Variável | Faixa | Região | Dias-alvo | Suficiente | Escolhido | MAE G0 | MAE escolhido | Viés G0 |',
          '|---|---|---|---|---|---|---|---|---|']
    for r in tab.sort_values(['variavel', 'faixa', 'regiao']).itertuples():
        L.append(f'| {r.variavel} | {r.faixa} | {r.regiao} | {r.dias_alvo} | {"sim" if r.suficiente else "não"} | '
                 f'{r.escolhido} | {r.mae_G0:.3f} | {r.mae_escolhido:.3f} | {r.vies_G0:+.3f} |')
    # emenda: salto entre o último dia ERA5 e o L1 (média de cada região), antes da correção
    L += ['', '## Emenda: salto na emenda ERA5 → L1 (relato)', '']
    l1 = f[f.prazo == 1]
    if len(l1):
        for reg, g in l1.groupby('regiao'):
            L.append(f'- {reg}: Tmax L1 − R1 médio {(g.tmax_C - g.tmax_C_r1).mean():+.2f} °C; '
                     f'Tmin {(g.tmin_C - g.tmin_C_r1).mean():+.2f} °C; chuva {(g.pr_mm - g.pr_mm_r1).mean():+.2f} mm')
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, 'RESULTADOS_D8.md'), 'w', encoding='utf-8') as fo:
        fo.write('\n'.join(L) + '\n')
    tab.round(4).to_csv(os.path.join(SAIDA, 'tabela_d8.csv'), index=False)
    fat.round(5).to_csv(os.path.join(SAIDA, 'fatores.csv'), index=False)
    print('\n'.join(L[:12]))


def pontos_com_altitude(offline):
    arq = os.path.join(REF, 'pontos_altitude.csv')
    p = pd.read_csv(os.path.join(RAIZ, 'pesquisa', 'dados', 'pontos.csv'), dtype={'id': str})
    p = p[p.grupo == 'BR_1grau'].copy()
    p['regiao'] = p.uf.map(lambda u: UF_REG.get(sem_acento(u), ''))
    if os.path.exists(arq):
        return p.merge(pd.read_csv(arq, dtype={'id': str}), on='id', how='left')
    if offline:
        p['alt'] = 500.0
        return p
    import ee
    sys.path.insert(0, AQUI)
    import acerto_previsao as ap
    ee.Initialize(project=ap.sp.PROJETO)
    fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([r.lon, r.lat]), {'id': r.id}) for r in p.itertuples()])
    fs = ee.Image('USGS/SRTMGL1_003').rename('alt').reduceRegions(collection=fc, reducer=ee.Reducer.mean(), scale=1000).getInfo()
    a = pd.DataFrame([{'id': x['properties']['id'], 'alt': x['properties'].get('mean')} for x in fs['features']])
    os.makedirs(REF, exist_ok=True)
    a.to_csv(arq, index=False)
    return p.merge(a, on='id', how='left')


def main():
    offline = '--offline' in sys.argv
    fot = fotografias()
    if fot.empty:
        print('Nenhuma fotografia.')
        return 0
    pts = pontos_com_altitude(offline)
    pts['alt'] = pts.alt.fillna(500.0)
    ref = referencias(sorted(fot.data.unique()), offline)
    if ref.empty:
        print('Nenhum dia previsto virou ERA5 ainda.')
        return 0
    f = montar(fot, ref, pts)
    if f.empty:      # nenhum dia previsto (prazo >= 1) já virou ERA5: só o relato de espera
        os.makedirs(SAIDA, exist_ok=True)
        with open(os.path.join(SAIDA, 'RESULTADOS_D8.md'), 'w', encoding='utf-8') as fo:
            fo.write('# D8: correção da previsão GFS (relato)\n\nNenhum dia previsto já foi substituído pelo ERA5 '
                     f'(fotografias de {fot.emissao.min()} a {fot.emissao.max()}; último dia ERA5 relido: '
                     f'{ref.data.max()}). A conferência começa quando o ERA5 alcançar os dias previstos.\n')
        print('Nenhum dia previsto conferido ainda.')
        return 0
    tab, fat = avaliar(f)
    relatorio(tab, fat, f, ref)
    return 0


if __name__ == '__main__':
    sys.exit(main())
