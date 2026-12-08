# V1.9 NA GRADE: conferência técnica e estatística da SAB_SIM/V19S antes da gravação (D35, emenda 9, fixada em
# 08/12/2026 ~13h50 de Brasília, antes de rodar). Pedido do responsável (08/12): "Faça todos os testes para a gravação
# anterior do v2 e vamos finalizar isso hoje, caso precise de ajustes pontuais já vamos fazer tbm".
# SÓ LEITURA: lê SAB_SIM/E0, V18S e V19S; nada é gravado no Earth Engine.
#   python pesquisa/cascata/v19.py tecnica       → resultados_cascata/V19_TECNICA.md (+ .json)
#   python pesquisa/cascata/v19.py estatistica   → resultados_cascata/V19_DECISAO.md (+ .json)
#   (V19_SINTETICO=1: só o teste sintético)
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import sim as S  # noqa: E402

SAIDA = S.SAIDA
ETAPA = os.environ.get('V19_ETAPA', 'V19S')          # [08/12, emenda 10] V19T: a V1.9 com os tratamentos individuais
PREF = 'V19' if ETAPA == 'V19S' else 'V19T'           # prefixo dos arquivos de saída
BRT = timezone(timedelta(hours=-3))
TOL_T1, TOL_T2, INTERIOR = 1e-3, 1e-3, 1e-4
MIN_PIX, MIN_OK = 50, 0.99
MARGEM = {'abs_vies': 3.0, 'mae': 0.1}
NOME_M = {'abs_vies': '|viés| do total (pontos de %)', 'mae': 'MAE diário (mm/dia)'}
NOME_F = {'auto': 'INMET automáticas', 'ana': 'ANA telemétricas (independente)', 'conv': 'INMET convencionais',
          'bacias': 'vazão da ANA nas bacias (independente)'}
# regiões tratadas e as fontes que decidem (as das decisões que as criaram: S7 e P8)
REGRA = {'Sul': ['auto', 'ana'], 'Nordeste': ['conv'], 'Centro-Oeste': ['conv']}
LEITURA = {'Sul': ['conv'], 'Nordeste': ['auto'], 'Centro-Oeste': ['auto'], 'Norte': ['auto', 'conv'],
           'Sudeste': ['auto', 'conv']}
SEMENTE, N_BOOT, BLOCO = 20261208, 1000, 2.0


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


# ---------------------------------------------------------------- partes puras (testadas no sintético)
def por_estacao(x, diario=True):
    """x: codigo, data, e, s, regiao, lat, lon (diário) ou codigo, mes, e, s, regiao (bacias, mensal).
    Uma linha por estação: |viés| do total nos meses completos (pontos de %) e MAE diário (mm/dia)."""
    x = x.dropna(subset=['e', 's'])
    if diario:
        g = x.groupby(['codigo', x.data.dt.month.rename('mes')])
        m = g[['e', 's']].sum()[(g.size() >= 28).to_numpy()].reset_index()
    else:
        m = x
    t = m.groupby('codigo')[['e', 's']].sum()
    out = pd.DataFrame({'abs_vies': (100 * (t.s / t.e.where(t.e > 0) - 1)).abs()})
    if diario:
        n = x.groupby('codigo').size()
        mae = x.assign(d=(x.s - x.e).abs()).groupby('codigo').d.mean()
        out['mae'] = mae.where(n >= 60)
    attrs = [c for c in ('regiao', 'lat', 'lon') if c in x]
    return out.join(x.drop_duplicates('codigo').set_index('codigo')[attrs])


def mudanca(a, b, col, margem, semente=SEMENTE, n=N_BOOT):
    """Mediana(b) − mediana(a) nas estações com a métrica nas duas versões; IC 95% por bootstrap de blocos de 2°
    (sem coordenada: cada estação é um bloco). Devolve n, med_a, med_b, d, lo, hi, classe (D38)."""
    j = a[[col]].join(b[[col]], lsuffix='_a', rsuffix='_b', how='inner').dropna()
    if len(j) < 5:
        return {'n': len(j), 'med_a': np.nan, 'med_b': np.nan, 'd': np.nan, 'lo': np.nan, 'hi': np.nan, 'classe': 'sem dados'}
    if 'lat' in a and a.lat.notna().all():
        blk = (np.floor(a.lat.reindex(j.index) / BLOCO).astype(int).astype(str) + '_' +
               np.floor(a.lon.reindex(j.index) / BLOCO).astype(int).astype(str)).to_numpy()
    else:
        blk = np.asarray(j.index.astype(str))
    va, vb = j[f'{col}_a'].to_numpy(), j[f'{col}_b'].to_numpy()
    d0 = float(np.median(vb) - np.median(va))
    ub = np.unique(blk)
    idx = {u: np.flatnonzero(blk == u) for u in ub}
    rng = np.random.default_rng(semente)
    ds = []
    for _ in range(n):
        s = np.concatenate([idx[u] for u in rng.choice(ub, len(ub))])
        ds.append(np.median(vb[s]) - np.median(va[s]))
    lo, hi = np.percentile(ds, [2.5, 97.5])
    return {'n': len(j), 'med_a': float(np.median(va)), 'med_b': float(np.median(vb)), 'd': d0, 'lo': float(lo),
            'hi': float(hi), 'classe': classe(lo, hi, margem)}


def classe(lo, hi, margem):
    if hi < 0:
        return 'melhora'
    if hi < margem:
        return 'não inferior'
    return 'pior'


def decidir(linhas):
    """linhas: dicts com lugar, fonte, metrica, n, classe. Devolve {região: (entra, motivo)} e a guarda do Brasil."""
    out = {}
    for reg, fontes in REGRA.items():
        L = [r for r in linhas if r['lugar'] == reg and r['fonte'] in fontes and r['n'] >= 5]
        if not L:
            out[reg] = (False, 'sem estações suficientes')
            continue
        piores = [f"{NOME_F[r['fonte']]}, {NOME_M[r['metrica']]}" for r in L if r['classe'] == 'pior']
        melhora = any(r['classe'] == 'melhora' for r in L)
        if piores:
            out[reg] = (False, 'pior: ' + '; '.join(piores))
        elif not melhora:
            out[reg] = (False, 'nenhuma métrica melhora (só não inferior)')
        else:
            out[reg] = (True, 'melhora ou não inferior em todas')
    G = [r for r in linhas if r['lugar'] == 'Brasil' and r['fonte'] in ('auto', 'bacias') and r['n'] >= 5]
    guarda = bool(G) and all(r['classe'] != 'pior' for r in G)
    return out, guarda


# ---------------------------------------------------------------- conferência técnica (Earth Engine, só leitura)
def dias_teste():
    dias = json.load(open(os.path.join(SAIDA, 'dias.json')))
    era = [x for x in dias if x['versao'] == 'provisoria_era5']
    por_mes = {}
    for x in era:
        por_mes.setdefault(S.ymd(x)[4:6], x)
    return [por_mes[m] for m in sorted(por_mes)]


def avaliar_t2(df, fpr, d, expo, trat=None):
    """df: e0, v18, v19, reg (1..5 na ordem de S.UFS) e, na V19T, cli (clima 0..4). Por região: pixels longe das
    divisas e % com V19 ÷ E0 = a conta (f^e; na V19T, com o tratamento da célula: μ, fator da V1.8 ou garoa)."""
    nomes = list(S.UFS)
    df = df[(df.e0 >= 0.5) & (df.reg >= 1)].copy()
    df['regiao'] = [nomes[int(k) - 1] for k in df.reg]
    df['f'] = [fpr[r][d] for r in df.regiao]
    df['fe'] = [fpr[r][d] ** expo.get(r, 1.0) for r in df.regiao]
    esperado = df.e0 * df.fe
    if trat:
        cel = [S.CODIGO_REG[r] * 10 + int(c) for r, c in zip(df.regiao, df.get('cli', pd.Series(-1, index=df.index)))]
        mu = np.array([trat['mu_pr'].get(c, 1.0) for c in cel])
        v18 = np.array([c in trat['v18_pr'] for c in cel])
        gt = np.array([trat['garoa_t'].get(c, -1.0) for c in cel])
        gk = np.array([trat['garoa_k'].get(c, 1.0) for c in cel])
        esperado = np.where(v18, df.e0 * df.f, df.e0 * df.fe.to_numpy() ** mu)
        esperado = np.where(gt > 0, np.where(esperado < gt, 0.0, esperado * gk), esperado)
        esperado = pd.Series(esperado, index=df.index)
    dentro = (df.v18 / df.e0 - df.f).abs() <= INTERIOR * np.maximum(1, df.f)
    ok = (df.v19 / df.e0 - esperado / df.e0).abs() <= TOL_T2          # a regra da emenda 9: na razão ao E0
    return {r: (int((dentro & (df.regiao == r)).sum()), int((ok & dentro & (df.regiao == r)).sum())) for r in nomes}


def tecnica():
    ee = S._ee()
    import testes as T
    expo = dict(S.EXP_PR_V19)
    fpr = S.fatores_pr_diarios()
    geo = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil')).geometry()
    iguais = [b for b in S.ORDEM if b not in ('pr_mm', 'runoff_sup_mm', 'runoff_sub_mm')
              + (('u2', 'et_potencial') if ETAPA == 'V19T' else ())]
    reg = T.grade_regiao(ee)
    trat, cli = None, None
    if ETAPA == 'V19T':
        arq = os.path.join(SAIDA, 'V19_TRATAMENTOS.json')
        trat = S.tratamentos_tab(json.load(open(arq))['aceitos'] if os.path.exists(arq) else [])
        cli = S.clima_img(ee).rename('cli')
    t1, t3, cont = {}, {}, {r: [0, 0] for r in S.UFS}
    for x in dias_teste():
        i, d = x['id'], S.ymd(x)
        e0, v18, v19 = (ee.Image(f'{S.SIM}/{e}/{i}') for e in ('E0', 'V18S', ETAPA))
        prop = v19.get('exp_pr').getInfo()
        if prop and json.loads(prop) != expo:
            raise RuntimeError(f'V19S/{i} foi feita com outro expoente ({prop}); esperado {expo}')
        dif = v19.select(iguais).subtract(v18.select(iguais)).abs().reduceRegion(
            ee.Reducer.max(), geo, crs='EPSG:4326', crsTransform=S.TRANSFORM, maxPixels=1e10, tileScale=4).getInfo()
        t1[i] = max((v or 0.0) for v in dif.values())
        cnt = ee.Image.cat(v18.select('pr_mm').mask().rename('a'), v19.select('pr_mm').mask().rename('b')).reduceRegion(
            ee.Reducer.sum(), geo, crs='EPSG:4326', crsTransform=S.TRANSFORM, maxPixels=1e10, tileScale=4).getInfo()
        t3[i] = (cnt['a'], cnt['b'])
        img = ee.Image.cat(e0.select('pr_mm').rename('e0'), v18.select('pr_mm').rename('v18'),
                           v19.select('pr_mm').rename('v19'), reg, *([cli] if cli is not None else []))
        amostra = img.sample(region=geo, scale=11132, numPixels=5000, seed=SEMENTE, geometries=False).getInfo()
        df = pd.DataFrame([f['properties'] for f in amostra['features']])
        for r, (n_, ok_) in avaliar_t2(df, fpr, d, expo, trat).items():
            cont[r][0] += n_
            cont[r][1] += ok_
        print(f'   {i}: T1 maior diferença {t1[i]:.2e}; T3 pixels {t3[i][0]:.0f} × {t3[i][1]:.0f}; amostra {len(df)}', flush=True)
    ok1 = all(v <= TOL_T1 for v in t1.values())
    ok3 = all(abs(a - b) < 0.5 for a, b in t3.values())
    ok2 = all(n_ >= MIN_PIX and ok_ >= MIN_OK * n_ for n_, ok_ in cont.values())
    passou = ok1 and ok2 and ok3
    L = [f'# V1.9 (SAB_SIM/{ETAPA}): conferência técnica ({agora()}, Brasília)', '',
         'Regras fixadas antes (D35, emenda 9). Só leitura. Expoente do fator da precipitação usado: '
         + ', '.join(f'{r} {e:g}' for r, e in expo.items()) + ' (as outras regiões: 1).', '',
         f'- **T1** (bandas que não dependem da precipitação{" nem do vento" if ETAPA == "V19T" else ""} iguais à V18S, ≤ {TOL_T1}): {"ok" if ok1 else "FALHOU"}; '
         f'maior diferença {max(t1.values()):.2e} em {len(t1)} dias.',
         f'- **T2** (longe das divisas, com E0 ≥ 0,5 mm: V19S ÷ E0 = f^e a {TOL_T2}; ≥ 99% e ≥ {MIN_PIX} pixels por região): '
         f'{"ok" if ok2 else "FALHOU"}.',
         f'- **T3** (mesmo número de pixels com dado que a V18S): {"ok" if ok3 else "FALHOU"}.', '',
         '| Região | Expoente | Pixels conferidos | Iguais à conta | % |', '|---|---|---|---|---|']
    for r, (n_, ok_) in cont.items():
        L.append(f'| {r} | {expo.get(r, 1.0):g} | {n_} | {ok_} | {100 * ok_ / n_ if n_ else 0:.2f}% |')
    L += ['', f'**Resultado: {"PASSOU" if passou else "NÃO PASSOU (parar e consertar a conta)"}.**', '']
    open(os.path.join(SAIDA, f'{PREF}_TECNICA.md'), 'w', encoding='utf-8').write('\n'.join(L))
    json.dump({'passou': passou, 't1': t1, 't3': t3, 't2': cont, 'expo': expo},
              open(os.path.join(SAIDA, f'{PREF}_TECNICA.json'), 'w'), indent=1)
    print('\n'.join(L), flush=True)
    return 0 if passou else 1


# ---------------------------------------------------------------- conferência estatística
def pares_de(etapa):
    import testes as T
    pares = {}
    T.medir_etapa(etapa, pares)
    return pares


def estatistica():
    import metricas as M
    if not os.path.exists(os.path.join(SAIDA, f'{ETAPA}.md')):
        print(f'Falta {ETAPA}.md (testes da {ETAPA}): a decisão espera.', flush=True)
        raise SystemExit(3)
    tec = os.path.join(SAIDA, f'{PREF}_TECNICA.json')
    if not os.path.exists(tec) or not json.load(open(tec))['passou']:
        raise SystemExit('A conferência técnica da V19S não passou (ou não rodou): sem decisão estatística.')
    P18, P19 = pares_de('V18S'), pares_de(ETAPA)
    linhas, leitura = [], []
    for fonte in ('auto', 'ana', 'conv', 'bacias'):
        var = 'esc' if fonte == 'bacias' else 'pr'
        if (fonte, var) not in P18 or (fonte, var) not in P19:
            print(f'   {fonte}: sem pares', flush=True)
            continue
        x18, x19 = P18[(fonte, var)][0], P19[(fonte, var)][0]
        chave = ['codigo', 'mes'] if fonte == 'bacias' else ['codigo', 'data']
        j = x18.merge(x19[chave + ['s']], on=chave, suffixes=('', '_19')).dropna(subset=['e', 's', 's_19'])
        a = por_estacao(j, diario=fonte != 'bacias')
        b = por_estacao(j.assign(s=j.s_19), diario=fonte != 'bacias')
        if fonte == 'ana':
            a['regiao'] = b['regiao'] = 'Sul'
        for lugar in ['Brasil'] + S.REG:
            aa = a if lugar == 'Brasil' else a[a.regiao == lugar]
            bb = b.reindex(aa.index)
            if len(aa) < 3:
                continue
            for met in (('abs_vies',) if fonte == 'bacias' else ('abs_vies', 'mae')):
                linhas.append({'lugar': lugar, 'fonte': fonte, 'metrica': met, **mudanca(aa, bb, met, MARGEM[met])})
            jj = j if lugar == 'Brasil' else j[j.codigo.isin(aa.index)]
            for versao, col in (('V1.8', 's'), ('V1.9', 's_19')):
                leitura.append({'lugar': lugar, 'fonte': fonte, 'versao': versao,
                                **M.grupo(jj.assign(s=jj[col])[['codigo', 'e', 's']], 6 if fonte == 'bacias' else 200)})
    dec, guarda = decidir(linhas)
    expo = dict(S.EXP_PR_V19)
    ajuste = {r: 1.0 for r, (ok, _) in dec.items() if not ok}
    L = [f'# V1.9 ({ETAPA}) × V1.8 (2026, dias ERA5): decisão pela regra da emenda 9 do D35 ({agora()}, Brasília)', '',
         'Regras fixadas antes de rodar (D35, emenda 9; classes e margens do D38: |viés| 3 pontos, MAE 0,1 mm/dia). '
         'Mudança = mediana V1.9 − mediana V1.8 por estação (mesmos pares), IC 95% por bootstrap de blocos de 2°. '
         'Negativo = o erro caiu. Nada é gravado.', '',
         '## Decisão', '']
    for r, (ok, motivo) in dec.items():
        L.append(f'- **{r}** (expoente {expo.get(r, 1.0):g}): {"**entra na V1.9**" if ok else "**não entra: volta ao fator da V1.8 (ajuste pontual)**"} — {motivo}.')
    L += [f'- **Guarda do Brasil** (automáticas e bacias não inferiores): {"ok" if guarda else "**FALHOU: vai ao responsável**"}.', '']
    if guarda and not ajuste:
        L += ['**A V1.9 passa como foi proposta.** Próximo passo (emenda 9): prova da V1.9 diária e motor aceitando a V1.9; '
              'depois, o "pode gravar" do responsável.', '']
    elif guarda:
        L += [f'**Ajuste pontual (fixado antes):** refazer a V19S com expoente 1 em {", ".join(ajuste)} e repetir a conferência técnica.', '']
    L += ['## Quadro (decide: as fontes de cada região; Brasil: a guarda; o resto é leitura)', '',
          '| Lugar | Referência | Métrica | Estações | V1.8 | V1.9 | Mudança (IC 95%) | Classe | Papel |', '|---|---|---|---|---|---|---|---|---|']
    for r in linhas:
        papel = ('decide' if r['fonte'] in REGRA.get(r['lugar'], []) else
                 'guarda' if r['lugar'] == 'Brasil' and r['fonte'] in ('auto', 'bacias') else 'leitura')
        nd = 2
        L.append(f"| {r['lugar']} | {NOME_F[r['fonte']]} | {NOME_M[r['metrica']]} | {r['n']} | {r['med_a']:.{nd}f} | "
                 f"{r['med_b']:.{nd}f} | {r['d']:+.{nd}f} ({r['lo']:+.{nd}f} a {r['hi']:+.{nd}f}) | {r['classe']} | {papel} |")
    L += ['', '## Todas as métricas (leitura; conjunto e mediana por estação)', '',
          '| Lugar | Referência | Versão | Estações | Pares | Viés | |viés| mediano | MAE | RMSE | r | KGE | NSE |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|']
    f = M.f
    for r in leitura:
        L.append(f"| {r['lugar']} | {NOME_F[r['fonte']]} | {r['versao']} | {r['n_est']} | {r['n_pares']} | {r['vies_pct']:+.1f}% | "
                 f"{f(r['abs_vies_med'], 1)}% | {f(r['mae'])} | {f(r['rmse'])} | {f(r['r'])} | {f(r['kge'])} | {f(r['nse'])} |")
    L.append('')
    open(os.path.join(SAIDA, f'{PREF}_DECISAO.md'), 'w', encoding='utf-8').write('\n'.join(L))
    pd.DataFrame(linhas).to_csv(os.path.join(SAIDA, f'{PREF}_QUADRO.csv'), index=False)
    json.dump({'regioes': {r: ok for r, (ok, _) in dec.items()}, 'guarda': guarda, 'expo': expo, 'ajuste': ajuste,
               'passou': bool(guarda and not ajuste)}, open(os.path.join(SAIDA, f'{PREF}_DECISAO.json'), 'w'), indent=1)
    print('\n'.join(L[:20]), flush=True)
    return 0


# ---------------------------------------------------------------- teste sintético
def sintetico():
    rng = np.random.default_rng(1)
    datas = pd.date_range('2026-01-01', '2026-06-30')
    L = []
    for k in range(40):
        e = rng.gamma(0.6, 8, len(datas))
        L.append(pd.DataFrame({'codigo': f'a:{k}', 'data': datas, 'regiao': 'Sul' if k < 20 else 'Nordeste',
                               'lat': -20 - k * 0.5, 'lon': -50.0 + (k % 4), 'e': e,
                               's': e * 1.15 + rng.normal(0, 0.5, len(datas)).clip(0)}))
    x = pd.concat(L, ignore_index=True)
    a = por_estacao(x)
    assert a.abs_vies.between(10, 25).all() and (a.mae > 0).all(), a.describe()
    b = por_estacao(x.assign(s=x.e * 1.02))                  # V1.9 quase sem viés: melhora
    m = mudanca(a, b, 'abs_vies', 3.0)
    assert m['classe'] == 'melhora' and m['hi'] < 0 and m['n'] == 40, m
    m = mudanca(a, a.assign(abs_vies=a.abs_vies + 0.5), 'abs_vies', 3.0)
    assert m['classe'] == 'não inferior' and 0 < m['lo'] and m['hi'] < 3, m
    m = mudanca(a, a.assign(abs_vies=a.abs_vies + 5), 'abs_vies', 3.0)
    assert m['classe'] == 'pior', m
    assert classe(-1, -0.1, 3) == 'melhora' and classe(-1, 2.9, 3) == 'não inferior' and classe(-1, 3.0, 3) == 'pior'
    # bacias (mensal, sem coordenada: bloco = bacia)
    bm = pd.DataFrame({'codigo': np.repeat(np.arange(10), 6), 'mes': np.tile(np.arange(1, 7), 10), 'e': 10.0, 's': 12.0,
                       'regiao': 'Sul'})
    pb = por_estacao(bm, diario=False)
    assert np.allclose(pb.abs_vies, 20) and 'mae' not in pb
    assert mudanca(pb, pb, 'abs_vies', 3.0)['classe'] == 'não inferior'
    # decisão
    lin = [{'lugar': 'Sul', 'fonte': 'auto', 'metrica': 'abs_vies', 'n': 50, 'classe': 'melhora'},
           {'lugar': 'Sul', 'fonte': 'auto', 'metrica': 'mae', 'n': 50, 'classe': 'não inferior'},
           {'lugar': 'Sul', 'fonte': 'ana', 'metrica': 'abs_vies', 'n': 45, 'classe': 'não inferior'},
           {'lugar': 'Sul', 'fonte': 'ana', 'metrica': 'mae', 'n': 45, 'classe': 'não inferior'},
           {'lugar': 'Sul', 'fonte': 'conv', 'metrica': 'abs_vies', 'n': 8, 'classe': 'pior'},       # leitura
           {'lugar': 'Nordeste', 'fonte': 'conv', 'metrica': 'mae', 'n': 15, 'classe': 'melhora'},
           {'lugar': 'Nordeste', 'fonte': 'conv', 'metrica': 'abs_vies', 'n': 15, 'classe': 'pior'},
           {'lugar': 'Centro-Oeste', 'fonte': 'conv', 'metrica': 'mae', 'n': 5, 'classe': 'não inferior'},
           {'lugar': 'Centro-Oeste', 'fonte': 'conv', 'metrica': 'abs_vies', 'n': 5, 'classe': 'não inferior'},
           {'lugar': 'Brasil', 'fonte': 'auto', 'metrica': 'abs_vies', 'n': 500, 'classe': 'não inferior'},
           {'lugar': 'Brasil', 'fonte': 'bacias', 'metrica': 'abs_vies', 'n': 240, 'classe': 'melhora'}]
    dec, guarda = decidir(lin)
    assert dec['Sul'][0] and not dec['Nordeste'][0] and not dec['Centro-Oeste'][0] and guarda, dec
    assert 'pior' in dec['Nordeste'][1] and 'nenhuma' in dec['Centro-Oeste'][1]
    assert not decidir(lin[:-1] + [{**lin[-1], 'classe': 'pior'}])[1]
    # T2: pixels longe das divisas
    fpr = {r: {'20260115': v} for r, v in zip(S.REG, (1.0, 1.21, 1.44, 1.0, 1.1))}
    expo = {'Sul': 0.0, 'Nordeste': 0.5, 'Centro-Oeste': 0.5}
    ordem = list(S.UFS)
    df = pd.DataFrame({'e0': [2.0] * 5 + [2.0, 0.1], 'reg': [1, 2, 3, 4, 5, 2, 3]})
    fr = [fpr[ordem[k - 1]]['20260115'] for k in df.reg]
    df['v18'] = df.e0 * np.array(fr)
    df.loc[5, 'v18'] = 2.0 * 1.15                            # pixel na divisa (suavizado): fica fora
    df['v19'] = [e * fpr[ordem[k - 1]]['20260115'] ** expo.get(ordem[k - 1], 1.0) for e, k in zip(df.e0, df.reg)]
    c = avaliar_t2(df, fpr, '20260115', expo)
    assert c == {'Norte': (1, 1), 'Nordeste': (1, 1), 'Centro-Oeste': (1, 1), 'Sudeste': (1, 1), 'Sul': (1, 1)}, c
    df.loc[4, 'v19'] = df.loc[4, 'v18']                      # Sul ainda com o fator da V1.8: erro de conta
    assert avaliar_t2(df, fpr, '20260115', expo)['Sul'] == (1, 0)
    assert ordem == S.REG, ordem
    # V19T: célula Sul × úmido (clima 3) com μ = 0,5 no fator da V1.9 (no Sul o fator da V1.9 é 1: fica igual)
    tr = S.tratamentos_tab([{'regiao': 'Nordeste', 'clima': 'úmido', 'var': 'pr', 'param': ['mu', 0.5]},
                            {'regiao': 'Centro-Oeste', 'clima': 'úmido', 'var': 'pr', 'param': ['garoa', [3.0, 1.1]]}])
    dt = pd.DataFrame({'e0': [2.0, 2.0, 2.0], 'reg': [2, 3, 3], 'cli': [3, 3, 1]})
    dt['v18'] = dt.e0 * [1.21, 1.44, 1.44]
    dt['v19'] = [2.0 * 1.21 ** 0.25, 0.0, 2.0 * 1.2]                     # NE μ 0,5 de √f; CO úmido: 2,4 < 3 → 0
    c2 = avaliar_t2(dt, fpr, '20260115', expo, tr)
    assert c2['Nordeste'] == (1, 1) and c2['Centro-Oeste'] == (2, 2), c2
    print('✅ teste sintético da V1.9 (v19.py): ok (métricas por estação, IC por blocos, classes do D38, decisão, T2)', flush=True)


if __name__ == '__main__':
    sintetico()
    if ETAPA == 'V19T' and S.sem_tratamentos():
        print('V19T: nenhum tratamento aceito na emenda 10; nada a conferir (a V1.9 é a V19S).', flush=True)
        sys.exit(0)
    if os.environ.get('V19_SINTETICO') != '1':
        sys.exit({'tecnica': tecnica, 'estatistica': estatistica}[sys.argv[1]]())
