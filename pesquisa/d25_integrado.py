# D25, teste final integrado, versão nas estações (pedido do responsável em 01/12/2026; regras fixadas antes de rodar).
# Aplica a V1.8 (precipitação × razão C3 com Norte e Sudeste = 1; radiação solar × 0,941 no Norte; velocidade do vento a
# 2 m × 0,825 no Nordeste) ao SAB de 2026 no pixel das 626 estações convencionais do INMET, de duas formas:
#   V18  fator da região do pixel (com salto na divisa)
#   V18S transição suave (fator médio num raio de 1°, D26)
# e compara com o SAB atual (V17) contra as estações, diário e mensal, por região. Só leitura. Usa a extração do D23
# (grandes/d23, artefato). Ressalva: estas estações entram na calibração da V1.8 (D6); o teste confere a integração,
# o efeito da transição suave e que nada piora, mas não é independente.
# REGRAS (fixadas antes):
#   1. A V1.8 se confirma nas estações se, no mensal de 2026, o |viés| do Brasil não piorar e nenhuma região piorar mais
#      de 3 pontos (precipitação e radiação, em %; vento, em %), em cada variável.
#   2. A V18S substitui a V18 se nenhuma região piorar mais de 1 ponto de |viés| mensal e a correlação diária do Brasil
#      não cair mais de 0,01, em cada variável.
#     python pesquisa/d25_integrado.py        (D25_SINTETICO=1: só o teste sintético)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d26_bordas as B  # noqa: E402

VARS = {'chuva': 'pr', 'rs': 'rs', 'u2': 'u2'}
NOME = {'chuva': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m'}


def metricas(x, v, col):
    """|viés| mensal (%) por região e Brasil, e r diário do Brasil. Só os dias com dado na estação e no SAB (pareado)."""
    x = x.dropna(subset=[f'{v}_e', col])
    g = x.groupby(['codigo', x.data.dt.month])
    n = g.data.count()
    if v == 'chuva':
        m = g[[f'{v}_e', col]].sum(min_count=1)[(n >= 28).to_numpy()]
    else:
        m = g[[f'{v}_e', col]].mean()[(n >= 25).to_numpy()]
    m = m.reset_index().merge(x[['codigo', 'regiao']].drop_duplicates(), on='codigo')
    out = {}
    for reg, h in [('Brasil', m)] + list(m.groupby('regiao')):
        out[reg] = abs(100 * (h[col].sum() / max(h[f'{v}_e'].sum(), 1e-9) - 1))
    ok = x[[f'{v}_e', col]].dropna()
    out['r_diario'] = float(ok[f'{v}_e'].corr(ok[col]))
    return out


def regras(M):
    """M: variável → versão → métricas. Devolve (V1.8 confirmada?, V18S adotada?, motivos)."""
    mot18, mots = [], []
    for v, x in M.items():
        a, b, s = x['V17'], x['V18'], x['V18S']
        if b['Brasil'] > a['Brasil']:
            mot18.append(f'{NOME[v]}: |viés| do Brasil {a["Brasil"]:.1f}% → {b["Brasil"]:.1f}%')
        for r in a:
            if r not in ('Brasil', 'r_diario') and b.get(r, 0) > a[r] + 3:
                mot18.append(f'{NOME[v]}, {r}: {a[r]:.1f}% → {b[r]:.1f}%')
            if r not in ('Brasil', 'r_diario') and s.get(r, 0) > b.get(r, 0) + 1:
                mots.append(f'{NOME[v]}, {r}: suave {s[r]:.1f}% × com salto {b[r]:.1f}%')
        if s['r_diario'] < b['r_diario'] - 0.01:
            mots.append(f'{NOME[v]}: r diário {b["r_diario"]:.2f} → {s["r_diario"]:.2f}')
    return not mot18, not mots, mot18, mots


def sintetico():
    rng = np.random.default_rng(7)
    datas = pd.date_range('2026-01-01', '2026-03-31')
    L = []
    for k, reg in enumerate(['Norte', 'Sul'] * 5):
        e = rng.gamma(0.6, 10, len(datas))
        L.append(pd.DataFrame({'codigo': str(k), 'data': datas, 'regiao': reg, 'chuva_e': e,
                               'V17': e * (0.8 if reg == 'Norte' else 1.0), 'V18': e, 'V18S': e * 1.001}))
    x = pd.concat(L)
    M = {'chuva': {k: metricas(x, 'chuva', k) for k in ('V17', 'V18', 'V18S')}}
    ok18, oks, m1, m2 = regras(M)
    assert ok18 and oks, (m1, m2)
    M['chuva']['V18'] = metricas(x.assign(V18=x.chuva_e * 1.3), 'chuva', 'V18')
    assert not regras(M)[0]
    # dias sem dado na estação não podem entrar (erro da 1ª rodada, 01/12): 2 dias vazios por mês não mudam o viés
    y = x.assign(V18=x.chuva_e).copy()
    y.loc[y.data.dt.day.isin([10, 20]), 'chuva_e'] = np.nan
    assert abs(metricas(y, 'chuva', 'V18')['Brasil']) < 1e-9, metricas(y, 'chuva', 'V18')
    print('✅ teste sintético do D25 (estações): ok', flush=True)


def main():
    import d23_validacao_diaria as D
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = D.GRANDES
        d17_pixels.restaurar()
    import ee
    import sab_pedido as sp
    sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
    import escoamento_camels as ec  # noqa: F401
    import unicodedata
    DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
    G = {'dimensions': {'width': 394, 'height': 394}, 'crsCode': 'EPSG:4326',
         'affineTransform': {'scaleX': DX, 'shearX': 0, 'translateX': X0, 'shearY': 0, 'scaleY': -DX, 'translateY': Y0}}
    sem = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()  # noqa: E731
    reg_de = {sem(e): B.REG.index(r) + 1 for r, l in sp.ESTADOS.items() for e in l}
    uf = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    cod = ee.Dictionary({n: reg_de.get(sem(n), 0) for n in uf.aggregate_array(sp.GAUL_UF).getInfo()})
    a = ee.data.computePixels({'expression': ee.Image(0).paint(uf.map(lambda f: f.set('r', cod.get(f.get(sp.GAUL_UF)))), 'r')
                               .rename('r').toFloat(), 'fileFormat': 'NUMPY_NDARRAY', 'grid': G})
    reg = np.array(a['r'], float).astype(int)
    terra = reg > 0
    meta, est = D.estacoes_diario()
    sab = D.sab_diario()
    meta = meta.assign(codigo=meta.codigo.astype(str), i=((Y0 - meta.lat) / DX).astype(int), j=((meta.lon - X0) / DX).astype(int))
    est['codigo'] = est.codigo.astype(str)
    x = est[est.data.dt.year == 2026].merge(sab[sab.data.dt.year == 2026], on=['codigo', 'data'], suffixes=('_e', '_s')) \
        .merge(meta[['codigo', 'regiao', 'i', 'j']], on='codigo')
    M, partes = {}, []
    for v, var in VARS.items():
        if f'{v}_s' not in x.columns:
            continue
        f18 = np.zeros(len(x))
        f18s = np.zeros(len(x))
        for mes in range(1, 13):
            sel = (x.data.dt.month == mes).to_numpy()
            if not sel.any():
                continue
            f = B.fator_mapa(reg, var, mes)
            fs = B.suavizar(f, terra)
            ii, jj = x.i.to_numpy()[sel].clip(0, 393), x.j.to_numpy()[sel].clip(0, 393)
            f18[sel], f18s[sel] = np.nan_to_num(f[ii, jj], nan=1.0), np.nan_to_num(fs[ii, jj], nan=1.0)
        y = x[['codigo', 'data', 'regiao', f'{v}_e']].assign(V17=x[f'{v}_s'], V18=x[f'{v}_s'] * f18, V18S=x[f'{v}_s'] * f18s)
        M[v] = {k: metricas(y, v, k) for k in ('V17', 'V18', 'V18S')}
        partes.append(y.rename(columns={f'{v}_e': 'estacao'}).assign(variavel=v))
    ok18, oks, m18, ms = regras(M)
    os.makedirs(os.path.join(AQUI, 'resultados_d25'), exist_ok=True)
    pd.concat(partes).to_csv(os.path.join(AQUI, 'resultados_d25', 'estacao_dia.csv.gz'), index=False)   # bootstrap (D29)
    L = ['# D25, teste final integrado nas estações (2026): atual × V1.8 × V1.8 com transição suave', '',
         'Ressalva: estas estações entram na calibração da V1.8 (D6); o teste confere a integração e a transição suave, '
         'não é independente. Cada célula: |viés| mensal (%), sempre o SAB contra a estação.', '']
    for v, x_ in M.items():
        regs = [r for r in x_['V17'] if r != 'r_diario']
        L += [f'## {NOME[v].capitalize()}', '', '| Região | Atual (V1.7) | V1.8 | V1.8 suave |', '|---|---|---|---|']
        for r in regs:
            L.append(f'| {r} | {x_["V17"][r]:.1f}% | {x_["V18"].get(r, np.nan):.1f}% | {x_["V18S"].get(r, np.nan):.1f}% |')
        L += [f'| r diário (Brasil) | {x_["V17"]["r_diario"]:.2f} | {x_["V18"]["r_diario"]:.2f} | {x_["V18S"]["r_diario"]:.2f} |', '']
    L += ['## Decisão (regras fixadas antes)', '',
          ('**A V1.8 se confirma nas estações.**' if ok18 else '**A V1.8 piora em algum ponto:** ' + '; '.join(m18)),
          ('**A transição suave (V1.8 suave) substitui o salto na divisa.**' if oks else '**A transição suave não passa:** ' + '; '.join(ms)), '']
    s = os.path.join(AQUI, 'resultados_d25')
    os.makedirs(s, exist_ok=True)
    open(os.path.join(s, 'ESTACOES.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D25_SINTETICO') != '1':
        main()
