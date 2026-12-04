# D35, EMENDA 5, ITEM M-GRADE: O M2 (ESCOAMENTO TREINADO) NOS PIXELS DA GRADE, ANTES DO ASSET NO SAB_SIM (ficha 6).
# Pedido do responsável (04/12/2026 01h29): "Pode, salve tudo, colocar rodar tudo no GitHub". Só LÊ o Earth Engine.
# Amostra: o pixel de 0,1° de cada um dos 2.000 pontos do SMAP (`resultados_d9b/pontos.json`), até 200 por região
# (semente 20261204). Entradas do D12 (núcleo) extraídas no pixel com a MESMA conta das bacias
# (`d12_extrair.imagem_do_mes`, `d12_estaticos`), 1991–2026 (memória de 6 meses, percentis do mês e aridez 1991–2020).
# Modelo: o M2 do teste V4 (treino com o CAMELS 1961–2018, `d12_treino.m2`). Escoamento M2 = M0 × e^previsão (limite
# ±ln 4), cortado na precipitação. Conferências da emenda 5 (fixadas antes):
#   (a) pixel-meses cortados pela física ≤ 5%; (b) fator no limite do modelo ≤ 5%; (c) direção da mudança M2 − M0
#   (mediana por região) igual à das bacias de 2026 (`resultados_d12/d33_bacias_2026.csv`).
# Retomável: um CSV por ano em pesquisa/resultados_sab_v2/m2_pixels/mensal/ (código 3 enquanto faltar ano).
# Saída: pesquisa/resultados_sab_v2/M2_PIXELS.md e m2_pixels/pixel_mes_2026.csv.
#     python pesquisa/sab_v2/m2_pixels.py        (M2PX_SINTETICO=1: só o teste sintético)
import glob
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'cascata')):
    sys.path.insert(0, p)
SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
PASTA = os.path.join(SAIDA, 'm2_pixels')
MENSAL = os.path.join(PASTA, 'mensal')
BRT = timezone(timedelta(hours=-3))
SEMENTE = 20261204
POR_REGIAO = 200
ANOS = list(range(1991, 2027))
MESES_2026 = list(range(1, 12))          # dezembro de 2026 ainda incompleto
LIM = np.log(4)
TRANSFORM = [0.09999847412109375, 0, -73.9000015258789, 0, -0.09999847412109375, 5.400000095367432]
UF_REG = {'ACRE': 'Norte', 'AMAPA': 'Norte', 'AMAZONAS': 'Norte', 'PARA': 'Norte', 'RONDONIA': 'Norte', 'RORAIMA': 'Norte',
          'TOCANTINS': 'Norte', 'ALAGOAS': 'Nordeste', 'BAHIA': 'Nordeste', 'CEARA': 'Nordeste', 'MARANHAO': 'Nordeste',
          'PARAIBA': 'Nordeste', 'PERNAMBUCO': 'Nordeste', 'PIAUI': 'Nordeste', 'RIO GRANDE DO NORTE': 'Nordeste',
          'SERGIPE': 'Nordeste', 'DISTRITO FEDERAL': 'Centro-Oeste', 'GOIAS': 'Centro-Oeste', 'MATO GROSSO': 'Centro-Oeste',
          'MATO GROSSO DO SUL': 'Centro-Oeste', 'ESPIRITO SANTO': 'Sudeste', 'MINAS GERAIS': 'Sudeste',
          'RIO DE JANEIRO': 'Sudeste', 'SAO PAULO': 'Sudeste', 'PARANA': 'Sul', 'RIO GRANDE DO SUL': 'Sul',
          'SANTA CATARINA': 'Sul'}
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']


def amostra():
    import unicodedata
    p = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    p['regiao'] = p.uf.map(lambda u: unicodedata.normalize('NFKD', str(u)).encode('ascii', 'ignore').decode()
                           .upper().strip()).map(UF_REG)
    dx, x0, y0 = TRANSFORM[0], TRANSFORM[2], TRANSFORM[5]
    p['col'] = ((p.lon - x0) // dx).astype(int)
    p['lin'] = ((y0 - p.lat) // dx).astype(int)
    p = p.dropna(subset=['regiao']).drop_duplicates(['lin', 'col'])
    rng = np.random.default_rng(SEMENTE)
    out = []
    for r in REG:
        g = p[p.regiao == r]
        out.append(g.iloc[rng.permutation(len(g))[:POR_REGIAO]])
    a = pd.concat(out, ignore_index=True)
    a['id'] = a.lin * 10000 + a.col
    a['x0'], a['y1'] = x0 + a.col * dx, y0 - a.lin * dx
    return a[['id', 'regiao', 'lat', 'lon', 'lin', 'col', 'x0', 'y1']]


def feats(ee, a):
    dx = TRANSFORM[0]
    return [ee.Feature(ee.Geometry.Rectangle([r.x0, r.y1 - dx, r.x0 + dx, r.y1], 'EPSG:4326', False), {'id': int(r.id)})
            for r in a.itertuples()]


def extrair_tudo(a):
    import ee
    import d12_extrair as E          # inicia o Earth Engine (via escoamento_camels)
    import d12_estaticos as S
    os.makedirs(MENSAL, exist_ok=True)
    fs = feats(ee, a)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    arq_e = os.path.join(PASTA, 'estaticos.csv')
    if not os.path.exists(arq_e):
        tab = None
        for nome, f in S.fontes():
            try:
                df = S.media(f(), fs)
                tab = df if tab is None else tab.merge(df, on='id', how='outer')
                print(f'   ✅ {nome}', flush=True)
            except Exception as x:  # noqa: BLE001
                print(f'   ❌ {nome}: {str(x)[:150]}', flush=True)
        tab.round(4).to_csv(arq_e, index=False)
    arq_u = os.path.join(PASTA, 'uso_terra.csv.gz')
    if not os.path.exists(arq_u):
        ut, msg = S.uso_terra(fs)
        print('   ' + msg, flush=True)
        if ut is not None:
            ut.round(4).to_csv(arq_u, index=False)
    for ano in ANOS:
        arq = os.path.join(MENSAL, f'{ano}.csv.gz')
        if os.path.exists(arq):
            continue
        t0, partes = time.time(), []
        for m in (MESES_2026 if ano == 2026 else range(1, 13)):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (o ano incompleto é refeito).', flush=True)
                raise SystemExit(3)
            partes.append(E.extrair(ano, m, fs))
        pd.concat(partes).round(4).to_csv(arq, index=False)
        print(f'   {ano}: {len(fs)} pixels em {time.time() - t0:.0f} s', flush=True)


def montar_pixels(d, est, uso):
    """Mesmas entradas do núcleo do D12 (d12_tabela.montar), sem nada da vazão."""
    d = d.sort_values(['id', 'ano', 'mes']).copy()
    d['t'] = d.ano * 12 + d.mes
    g = d.groupby('id')
    for v in ('chuva', 'eto', 'deficit'):
        s = g[v].shift(1)
        for k in (1, 2, 3, 6, 12):
            d[f'{v}_m{k}'] = s.groupby(d.id).rolling(k, min_periods=k).sum().reset_index(level=0, drop=True)
    for v in ('solo_0_5', 'solo_0_100'):
        d[f'{v}_ant'] = g[v].shift(1)
    d.loc[g.t.diff().ne(1), [c for c in d.columns if c.endswith(('_m1', '_ant'))]] = np.nan
    gm = d.groupby(['id', 'mes'])
    d['p_chuva'] = gm.chuva.rank(pct=True)
    d['p_antecedente'] = gm.chuva_m3.rank(pct=True)
    d['p_solo'] = gm.solo_0_100.rank(pct=True)
    d['k3'] = d.m0_sup / d.chuva.clip(lower=0.1)
    clim = d[d.ano.between(1991, 2020)].groupby('id')[['chuva', 'eto']].mean() * 12
    d = d.merge((clim.chuva / clim.eto.clip(lower=1)).rename('aridez'), on='id', how='left')
    d['mes_sen'], d['mes_cos'] = np.sin(2 * np.pi * d.mes / 12), np.cos(2 * np.pi * d.mes / 12)
    d = d.merge(est, on='id', how='left')
    if uso is not None:
        d['ano_uso'] = d.ano.clip(lower=uso.ano.min(), upper=uso.ano.max())
        d = d.merge(uso.rename(columns={'ano': 'ano_uso'}), on=['id', 'ano_uso'], how='left')
    return d


def prever(d):
    import d12_tabela as T
    import d12_treino as TR
    cam = T.montar()
    X = T.entradas(cam, 'nucleo')
    com = cam[cam.alvo.notna() & (cam.ano <= 2018)]
    mod = TR.m2().fit(com[X].to_numpy(float), com.alvo.to_numpy())
    for c in X:
        if c not in d.columns:
            d[c] = np.nan
    te = d[(d.ano == 2026) & (d.m0_total > 0)].copy()
    lp = mod.predict(te[X].to_numpy(float))
    te['ln_fator'] = np.clip(lp, -LIM, LIM)
    te['no_limite'] = np.abs(lp) >= LIM - 1e-9
    te['m2_sem_corte'] = te.m0_total * np.exp(te.ln_fator)
    te['cortado'] = te.m2_sem_corte > te.chuva.clip(lower=0)
    te['m2_total'] = np.minimum(te.m2_sem_corte, te.chuva.clip(lower=0))
    return te, X


def conferir(te, a, bacias26):
    if 'regiao' not in te.columns:
        te = te.merge(a[['id', 'regiao']], on='id', how='left')
    L, ok = [], True
    pc, pl = 100 * te.cortado.mean(), 100 * te.no_limite.mean()
    ok &= pc <= 5 and pl <= 5
    L += ['| Região | Pixels | Pixel-meses | M0 (mm/mês, mediana) | M2 | Mudança M2 − M0 | Bacias 2026: M2 − M0 (viés %) | Mesma direção? | Cortados | No limite |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for r in REG:
        g = te[te.regiao == r]
        if not len(g):
            continue
        dpx = float((g.m2_total - g.m0_total).median())
        b = bacias26[bacias26.regiao_ibge == r]
        dbac = float((b.vies_M2 - b.vies_M0).median()) if len(b) else np.nan
        mesma = (np.sign(dpx) == np.sign(dbac)) if np.isfinite(dbac) and dpx != 0 else True
        ok &= bool(mesma)
        L.append(f'| {r} | {g.id.nunique()} | {len(g)} | {g.m0_total.median():.1f} | {g.m2_total.median():.1f} | {dpx:+.1f} | '
                 f'{dbac:+.1f} | {"sim" if mesma else "não"} | {100 * g.cortado.mean():.1f}% | {100 * g.no_limite.mean():.1f}% |')
    return ok, pc, pl, L


def main():
    a = amostra()
    os.makedirs(PASTA, exist_ok=True)
    a.to_csv(os.path.join(PASTA, 'amostra.csv'), index=False)
    extrair_tudo(a)
    d = pd.concat([pd.read_csv(x) for x in sorted(glob.glob(os.path.join(MENSAL, '*.csv.gz')))], ignore_index=True)
    est = pd.read_csv(os.path.join(PASTA, 'estaticos.csv'))
    arq_u = os.path.join(PASTA, 'uso_terra.csv.gz')
    uso = pd.read_csv(arq_u) if os.path.exists(arq_u) else None
    te, X = prever(montar_pixels(d, est, uso))
    te[['id', 'ano', 'mes', 'chuva', 'm0_total', 'ln_fator', 'no_limite', 'cortado', 'm2_total']].round(4) \
        .to_csv(os.path.join(PASTA, 'pixel_mes_2026.csv'), index=False)
    b26 = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'd33_bacias_2026.csv'))
    ok, pc, pl, tab = conferir(te, a, b26)
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    L = [f'# M2 nos pixels da grade, 2026 (D35, emenda 5, item M-grade) ({agora}, Brasília)', '',
         f'{a.id.nunique()} pixels de 0,1° (até {POR_REGIAO} por região), meses de 2026: {", ".join(map(str, MESES_2026))}. '
         f'Entradas do núcleo do D12 ({len(X)}) com a mesma conta das bacias; M2 treinado com o CAMELS 1961–2018. '
         'Só leitura do Earth Engine; nada gravado.', '', *tab, '',
         f'- (a) Pixel-meses cortados pela física (M2 > precipitação): {pc:.1f}% (limite 5%).',
         f'- (b) Fator no limite do modelo (|ln| = ln 4): {pl:.1f}% (limite 5%).',
         '- (c) Direção da mudança por região igual à das bacias de 2026: ver a tabela.', '',
         '## Decisão (regra fixada antes, emenda 5)', '',
         ('**Passa: a próxima rodada é o asset do M2 no SAB_SIM** (área de teste; o SAB_V1 e o SAB_V2 não são tocados).'
          if ok else '**Não passa em alguma conferência: vai ao responsável com esta tabela.**'), '']
    open(os.path.join(SAIDA, 'M2_PIXELS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


def sintetico():
    rng = np.random.default_rng(0)
    ids, anos = [1, 2], range(1991, 2027)
    d = pd.DataFrame([{'id': i, 'ano': y, 'mes': m} for i in ids for y in anos for m in range(1, 13)
                      if not (y == 2026 and m == 12)])
    for c in ('chuva', 'eto', 'deficit', 'solo_0_5', 'solo_0_100', 'm0_sup', 'm0_total'):
        d[c] = rng.gamma(2, 50, len(d))
    est = pd.DataFrame({'id': ids, 'altitude_m': [100, 900]})
    m = montar_pixels(d, est, None)
    assert {'chuva_m6', 'p_chuva', 'p_solo', 'k3', 'aridez', 'mes_sen'} <= set(m.columns)
    assert m.groupby('id').aridez.nunique().max() == 1
    te = pd.DataFrame({'id': [1, 1, 2], 'regiao': 'Sul', 'm0_total': [10, 10, 10], 'm2_total': [12, 12, 12],
                       'cortado': [False] * 3, 'no_limite': [False] * 3})
    ok, *_ = conferir(te, pd.DataFrame({'id': [1, 2], 'regiao': ['Sul', 'Sul']}),
                      pd.DataFrame({'regiao_ibge': ['Sul'], 'vies_M0': [-20.0], 'vies_M2': [-5.0]}))
    assert ok
    a = amostra()
    assert a.id.is_unique and a.groupby('regiao').size().max() <= POR_REGIAO
    print(f'sintético do M2 nos pixels: ok ({len(a)} pixels na amostra)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('M2PX_SINTETICO') != '1':
        sys.exit(main())
