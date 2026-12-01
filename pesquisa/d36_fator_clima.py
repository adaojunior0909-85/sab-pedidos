# D36 (pesquisa/PROTOCOLO_D35_EVIDENCIAS.md): o fator da V1.8 por CLIMA ou por PIXEL no lugar do fator por região?
# Precipitação (INMET convencionais e automáticas de 2026) e radiação solar (convencionais), mensal. Métodos, todos com
# validação cruzada por blocos de 5° (o bloco é corrigido só com as estações dos outros blocos):
#   F0 sem correção · FR mediana da razão estação ÷ SAB por região e mês (como a V1.8) · FK por clima (aridez) e mês ·
#   FKR por clima × região e mês (sem dado: FK) · FP contínuo (inverso do quadrado da distância, até 500 km, ≥ 3 estações)
# Saída: quadro por estrato (região, clima, altitude, costa, estação do ano), sem régua; a régua do D30 só como referência.
#     python pesquisa/d36_fator_clima.py        (D36_SINTETICO=1: só o teste sintético)
import glob
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
for p in (AQUI, RAIZ, os.path.join(AQUI, 'cascata'), os.path.join(AQUI, 'chuva')):
    sys.path.insert(0, p)
import estratos as X  # noqa: E402

METODOS = ['F0', 'FR', 'FK', 'FKR', 'FP']
CHAVES = {'FR': ['regiao', 'mes'], 'FK': ['clima', 'mes'], 'FKR': ['clima', 'regiao', 'mes']}
BLOCO, RAIO = 5.0, 500.0


def dist_km(la1, lo1, la2, lo2):
    p = np.pi / 180
    a = np.sin((la2 - la1) * p / 2) ** 2 + np.cos(la1 * p) * np.cos(la2 * p) * np.sin((lo2 - lo1) * p / 2) ** 2
    return 12742 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def prever(tr, te):
    out = {'F0': np.ones(len(te))}
    for f, ch in CHAVES.items():
        med = tr.groupby(ch).razao.median()
        out[f] = np.array([med.get(tuple(r[c] for c in ch), np.nan) for _, r in te.iterrows()])
    out['FKR'] = np.where(np.isnan(out['FKR']), out['FK'], out['FKR'])
    for f in ('FR', 'FK', 'FKR'):
        out[f] = np.where(np.isnan(out[f]), 1.0, out[f])
    fp = []
    for r in te.itertuples():
        t = tr[tr.mes == r.mes]
        d = dist_km(r.lat, r.lon, t.lat.to_numpy(), t.lon.to_numpy())
        ok = d <= RAIO
        if ok.sum() >= 3:
            w = 1 / np.maximum(d[ok], 10) ** 2
            fp.append(float(np.exp(np.sum(w * np.log(t.razao.to_numpy()[ok].clip(0.2, 5))) / w.sum())))
        else:
            fp.append(np.nan)
    out['FP'] = np.where(np.isnan(fp), out['FR'], fp)
    return out


def validar(m):
    """m: estação-mês com e, s, razao, lat, lon, regiao, clima, mes (+ estratos). Devolve m com as colunas s_<método>."""
    m = m.assign(bloco=np.floor(m.lat / BLOCO).astype(int).astype(str) + '_' + np.floor(m.lon / BLOCO).astype(int).astype(str))
    partes = []
    for b in m.bloco.unique():
        tr, te = m[m.bloco != b], m[m.bloco == b].copy()
        f = prever(tr, te)
        for k in METODOS:
            te[f's_{k}'] = te.s * f[k]
        partes.append(te)
    return pd.concat(partes)


def quadro(t):
    """Por estrato: |viés| da soma (%) e mediana do |viés| por estação (%), para cada método."""
    L = []
    t = t.assign(estacao=t.mes.map(X.ESTACAO))
    grupos = [('Brasil', 'Brasil', t)] + [(c, v, h) for c in ('regiao', 'clima', 'altitude', 'costa', 'estacao', 'fonte')
                                         if c in t for v, h in t.groupby(c)]
    for tipo, valor, h in grupos:
        r = {'estrato': tipo, 'valor': str(valor), 'estacoes': h.codigo.nunique(), 'verdade_mm': h.e.mean()}
        g = h.groupby('codigo')
        for k in METODOS:
            r[f'soma_{k}'] = 100 * (h[f's_{k}'].sum() / h.e.sum() - 1)
            r[f'mediana_{k}'] = float((100 * (g[f's_{k}'].sum() / g.e.sum().replace(0, np.nan) - 1)).abs().median())
        L.append(r)
    return pd.DataFrame(L)


def dados():
    import d23_validacao_diaria as D
    import d24_automaticas as A24
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        import testes as TT
        TT.restaurar({'d23', 'd24'})
    meta, est = D.estacoes_diario()
    sab = D.sab_diario()
    meta = meta.assign(codigo=meta.codigo.astype(str))
    est['codigo'], sab['codigo'] = est.codigo.astype(str), sab.codigo.astype(str)
    x = est[est.data.dt.year == 2026].merge(sab[sab.data.dt.year == 2026], on=['codigo', 'data'], suffixes=('_e', '_s'))
    conv = {}
    for v in ('chuva', 'rs'):
        y = x[['codigo', 'data', f'{v}_e', f'{v}_s']].dropna()
        g = y.groupby(['codigo', y.data.dt.month.rename('mes')])
        agg = (g[[f'{v}_e', f'{v}_s']].sum() if v == 'chuva' else g[[f'{v}_e', f'{v}_s']].mean())
        agg = agg[(g.size() >= (28 if v == 'chuva' else 25)).to_numpy()].reset_index()
        conv[v] = agg.rename(columns={f'{v}_e': 'e', f'{v}_s': 's'}).merge(meta[['codigo', 'lat', 'lon', 'alt', 'regiao']], on='codigo') \
            .assign(fonte='convencionais')
    # automáticas: estação D ↔ SAB D+1 (D24); SAB V1.7 de 2026 nos pixels (grandes/d24/sab)
    m24, _ = A24.pixels_das_estacoes()
    L = []
    for arq in sorted(glob.glob(os.path.join(A24.GRANDES, 'sab', '2026_*.npz'))):
        z = np.load(arq)
        for i, p in enumerate(z['pid']):
            L.append(pd.DataFrame({'pid': p, 'data': pd.to_datetime(z['data']), 's': np.where(z['val'][i] >= 0, z['val'][i] / 10, np.nan)}))
    sa = pd.concat(L) if L else pd.DataFrame(columns=['pid', 'data', 's'])
    au = pd.read_csv(os.path.join(A24.GRANDES, 'estacoes', '2026.csv.gz'), dtype={'codigo': str}, parse_dates=['data'])
    au = au.merge(m24[['codigo', 'pid', 'lat', 'lon', 'alt', 'regiao']], on='codigo')
    au['data'] = au.data + pd.Timedelta(days=1)
    y = au.merge(sa, on=['pid', 'data']).rename(columns={'chuva': 'e'}).dropna(subset=['e', 's'])
    g = y.groupby(['codigo', y.data.dt.month.rename('mes')])
    ag = g[['e', 's']].sum()[(g.size() >= 28).to_numpy()].reset_index().merge(
        m24[['codigo', 'lat', 'lon', 'alt', 'regiao']].drop_duplicates('codigo'), on='codigo').assign(fonte='automáticas')
    ag['codigo'] = 'A' + ag.codigo
    pr = pd.concat([conv['chuva'], ag], ignore_index=True)
    out = {}
    for v, m in (('precipitação', pr), ('radiação solar', conv['rs'])):
        m = m[(m.e > 0) & (m.s > 0)].copy()
        m['razao'] = m.e / m.s
        e = X.estratos(m.lat, m.lon, m.alt)
        out[v] = m.assign(clima=e['clima'], costa=e['costa'], altitude=e['altitude'])
    return out


def sintetico():
    rng = np.random.default_rng(36)
    L = []
    for k in range(400):
        lat, lon = rng.uniform(-30, -3), rng.uniform(-65, -38)
        clima = 'semiárido' if (lat > -16 and lon > -45) else 'úmido'
        reg = 'Nordeste' if lon > -45 else 'Norte'
        verdade = 1.3 if clima == 'semiárido' else 0.9                    # o erro segue o CLIMA, não a região
        for mes in range(1, 4):
            s = rng.gamma(3, 30)
            L.append({'codigo': str(k), 'lat': lat, 'lon': lon, 'regiao': reg, 'clima': clima, 'mes': mes, 's': s,
                      'e': s * verdade * rng.normal(1, 0.05)})
    m = pd.DataFrame(L)
    m['razao'] = m.e / m.s
    q = quadro(validar(m))
    b = q[q.estrato == 'Brasil'].iloc[0]
    assert b.mediana_FK < b.mediana_FR < b.mediana_F0, b
    print(f"✅ teste sintético do D36: ok (erro por clima: F0 {b.mediana_F0:.1f}% → FR {b.mediana_FR:.1f}% → FK {b.mediana_FK:.1f}%)",
          flush=True)


def main():
    out = dados()
    L = ['# D36: fator por clima ou por pixel × fator por região (validação cruzada por blocos de 5°, 2026)', '',
         'Cada célula: |viés| (%) da soma do estrato · mediana do |viés| por estação, com o bloco corrigido só pelas estações '
         'dos outros blocos. F0 sem correção · FR por região (V1.8) · FK por clima · FKR por clima × região · FP contínuo.', '']
    sa = os.path.join(AQUI, 'resultados_d36')
    os.makedirs(sa, exist_ok=True)
    for v, m in out.items():
        q = quadro(validar(m))
        q.round(3).to_csv(os.path.join(sa, f"quadro_{v.split()[0]}.csv"), index=False)
        L += [f'## {v.capitalize()} ({m.codigo.nunique()} estações, {len(m)} estação-meses)', '',
              '| Estrato | Valor | Estações | Verdade | ' + ' | '.join(METODOS) + ' |', '|---|---|---|---|' + '---|' * len(METODOS)]
        for r in q.itertuples():
            un = 'mm/mês' if v == 'precipitação' else 'MJ/m²/dia'
            L.append(f'| {r.estrato} | {r.valor} | {r.estacoes} | {r.verdade_mm:.1f} {un} | '
                     + ' | '.join(f"{abs(getattr(r, f'soma_{k}')):.1f} · {getattr(r, f'mediana_{k}'):.1f}" for k in METODOS) + ' |')
        b = q[q.estrato == 'Brasil'].iloc[0]
        melhor = min(METODOS, key=lambda k: b[f'mediana_{k}'])
        L += ['', f'Menor mediana do |viés| por estação no Brasil: **{melhor}** ({b[f"mediana_{melhor}"]:.1f}%; '
              f'F0 {b.mediana_F0:.1f}%, FR {b.mediana_FR:.1f}%). Régua do D30, só como referência: o FK '
              + ('cairia ≥ 10% sobre o FR' if b.mediana_FK <= 0.9 * b.mediana_FR else 'não cairia 10% sobre o FR') + '.', '']
    open(os.path.join(sa, 'FATOR_CLIMA.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D36_SINTETICO') != '1':
        main()
