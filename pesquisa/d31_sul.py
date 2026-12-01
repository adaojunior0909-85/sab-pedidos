# D31, por que a V1.8 piora a precipitação no Sul (pedido do responsável em 01/12/2026). Só diagnóstico, para conferência:
# não decide nada, só mede (nenhuma regra a fixar). Só leitura: usa a extração do D23 e do D23 emenda 1 (grandes/d23).
# No D25 (estações do INMET, 2026, só os dias com dado nos dois), a precipitação do Sul foi de −0,8% (atual) para +8,8%
# (V1.8). Causas possíveis, cada uma numa seção:
#   A. mês a mês: em que meses a V1.8 erra, e o fator que teria acertado (estação ÷ SAB atual) × o fator da V1.8;
#   B. por estado e por faixa (PR, SC, RS norte, RS sul/Campanha): a piora é geral ou de um lugar?
#   C. mês seco × úmido: o fator (multiplicativo) pesa mais nos meses úmidos?
#   D. robustez: soma do Sul × mediana por estação; quanto muda tirando uma estação; as que mais pesam;
#      qualidade (estação com 0 mm no mês com SAB ≥ 50 mm; estação acima de 3 × o SAB);
#   E. o fator muda de um ano para o outro? razão estação ÷ ERA5-Land no Sul, 1961–2026, por mês e por fase do ENSO
#      (RONI do mês: El Niño forte ≥ +1,5; El Niño ≥ +0,5; neutro; La Niña ≤ −0,5), e onde 2026 cai;
#   F. outras bases no Sul em 2026 (ERA5-Land, CHIRPS, PERSIANN, IMERG): a estação ou o SAB é que está fora?
#     python pesquisa/d31_sul.py        (D31_SINTETICO=1: só o teste sintético)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.dirname(AQUI)
SUL = 4                      # índice do Sul em d26_bordas.REG


def mensal(x, e='e', s='s', minimo=28):
    """Soma mensal por estação, só os dias com dado nos dois (pareado), meses com ≥ 'minimo' dias."""
    x = x.dropna(subset=[e, s])
    g = x.groupby(['codigo', x.data.dt.year.rename('ano'), x.data.dt.month.rename('mes')])
    m = g[[e, s]].sum()
    return m[(g.size() >= minimo).to_numpy()].reset_index()


def pct(a, b):
    return 100 * (a / b - 1) if b else np.nan


def linha(nome, m, cols):
    """Uma linha de tabela: estação (mm/mês) e cada coluna (mm/mês e diferença %)."""
    e = m.e.mean()
    return f"| {nome} | {m.codigo.nunique()} | {e:.0f} mm | " + ' | '.join(
        f"{m[c].mean():.0f} mm ({pct(m[c].sum(), m.e.sum()):+.1f}%)" for c in cols) + ' |'


def enso(roni):
    if roni >= 1.5:
        return 'El Niño forte'
    if roni >= 0.5:
        return 'El Niño'
    if roni <= -0.5:
        return 'La Niña'
    return 'neutro'


def serie_roni():
    a = os.path.join(RAIZ, 'rotinas', 'resultados', 'roni', 'd19_serie_completa.csv')
    r = pd.read_csv(a, sep=';', decimal=',')
    r = r.dropna(subset=['RONI'])
    return {(int(x.ano), int(x.mes)): float(x.RONI) for x in r.itertuples()}


def sintetico():
    datas = pd.date_range('2026-01-01', '2026-02-28')
    x = pd.DataFrame({'codigo': '1', 'data': datas, 'e': 2.0, 's': 1.0})
    x.loc[x.data == '2026-01-05', 'e'] = np.nan                    # um dia sem estação: sai dos dois lados
    m = mensal(x)
    assert len(m) == 2 and (m.e / m.s == 2).all(), m
    assert enso(1.6) == 'El Niño forte' and enso(0.6) == 'El Niño' and enso(-0.7) == 'La Niña' and enso(0.1) == 'neutro'
    assert abs(pct(110, 100) - 10) < 1e-9
    print('✅ teste sintético do D31: ok (pareado, meses completos, fases do ENSO)', flush=True)


def main():
    import d23_validacao_diaria as D
    import d23_bases as DB
    import d26_bordas as B
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = D.GRANDES
        d17_pixels.restaurar()
    meta, est = D.estacoes_diario()
    sab = D.sab_diario()
    meta = meta.assign(codigo=meta.codigo.astype(str))
    est['codigo'] = est.codigo.astype(str)
    sab['codigo'] = sab.codigo.astype(str)
    ms = meta[meta.regiao == 'Sul'].copy()
    ms['zona'] = np.where(ms.uf != 'RS', ms.uf, np.where(ms.lat < -30.0, 'RS sul (Campanha e sul)', 'RS norte'))
    cods = set(ms.codigo)
    e = est[est.codigo.isin(cods)][['codigo', 'data', 'chuva']].rename(columns={'chuva': 'e'})
    s = sab[sab.codigo.isin(cods)][['codigo', 'data', 'chuva']].rename(columns={'chuva': 's'})
    x = e.merge(s, on=['codigo', 'data'])
    m = mensal(x[x.data.dt.year == 2026])
    m['fator'] = m.mes.map(lambda k: B.RAZAO_C3[k][SUL])
    m['V17'], m['V18'] = m.s, m.s * m.fator
    m = m.merge(ms[['codigo', 'uf', 'zona', 'lat', 'lon']], on='codigo')
    L = ['# D31: por que a V1.8 piora a precipitação no Sul (diagnóstico, só conferência)', '',
         'Estações convencionais do INMET no Sul, 2026, só os dias com dado na estação e no SAB, meses com ≥ 28 dias. '
         'Cada célula: média por estação-mês (mm/mês) e, entre parênteses, a diferença da soma contra a estação.', '',
         f'Total: {linha("Sul", m, ["V17", "V18"])}', '']

    # A. mês a mês
    L += ['## A. Mês a mês', '',
          '| Mês | Estações | Estação | Atual (V1.7) | V1.8 | Fator da V1.8 | Fator que acertaria (estação ÷ atual) |',
          '|---|---|---|---|---|---|---|']
    for k, g in m.groupby('mes'):
        L.append(linha(f'{k:02d}', g, ['V17', 'V18']) + f" {g.fator.iloc[0]:.3f} | {g.e.sum() / g.V17.sum():.3f} |")
    # B. estado e faixa
    L += ['', '## B. Por estado e faixa', '', '| Lugar | Estações | Estação | Atual (V1.7) | V1.8 |', '|---|---|---|---|---|']
    for z, g in m.groupby('zona'):
        L.append(linha(z, g, ['V17', 'V18']))
    # C. seco × úmido
    m['classe'] = pd.qcut(m.e.rank(method='first'), 3, labels=['seco (terço de baixo)', 'médio', 'úmido (terço de cima)'])
    L += ['', '## C. Mês seco × úmido (terços da precipitação da estação no Sul)', '',
          '| Classe | Estações | Estação | Atual (V1.7) | V1.8 |', '|---|---|---|---|---|']
    for c, g in m.groupby('classe', observed=True):
        L.append(linha(str(c), g, ['V17', 'V18']))
    # D. robustez e qualidade
    por = m.groupby('codigo').agg(e=('e', 'sum'), V17=('V17', 'sum'), V18=('V18', 'sum'), uf=('uf', 'first'),
                                  zona=('zona', 'first'), lat=('lat', 'first'), lon=('lon', 'first'), meses=('mes', 'size'))
    por['excesso_mm'] = por.V18 - por.e
    v17 = 100 * (por.V17 / por.e - 1)
    v18 = 100 * (por.V18 / por.e - 1)
    loo = [pct(por.V18.drop(c).sum(), por.e.drop(c).sum()) for c in por.index]
    L += ['', '## D. Robustez e qualidade', '',
          f'- Soma do Sul: atual {pct(por.V17.sum(), por.e.sum()):+.1f}%, V1.8 {pct(por.V18.sum(), por.e.sum()):+.1f}%.',
          f'- Mediana por estação: atual {v17.median():+.1f}%, V1.8 {v18.median():+.1f}% ({len(por)} estações).',
          f'- Tirando uma estação por vez, o viés da V1.8 fica entre {min(loo):+.1f}% e {max(loo):+.1f}%.',
          f'- Estações em que a V1.8 piora: {(v18.abs() > v17.abs()).sum()} de {len(por)}.', '',
          'As 8 estações que mais pesam no excesso da V1.8 (soma de 2026):', '',
          '| Estação | Lugar | Lat, lon | Meses | Estação | Atual (V1.7) | V1.8 |', '|---|---|---|---|---|---|---|']
    for c, r in por.sort_values('excesso_mm', ascending=False).head(8).iterrows():
        L.append(f'| {c} | {r.zona} | {r.lat:.2f}, {r.lon:.2f} | {r.meses} | {r.e:.0f} mm | {r.V17:.0f} mm ({pct(r.V17, r.e):+.0f}%) | '
                 f'{r.V18:.0f} mm ({pct(r.V18, r.e):+.0f}%) |')
    zero = m[(m.e < 1) & (m.V17 >= 50)]
    alto = m[m.e > 3 * m.V17.clip(lower=10)]
    L += ['', f'- Meses com a estação em ~0 mm e o SAB ≥ 50 mm (dado faltando como zero?): {len(zero)} de {len(m)}'
          + (f" ({', '.join(f'{r.codigo} {r.mes:02d}' for r in zero.head(10).itertuples())})" if len(zero) else '') + '.',
          f'- Meses com a estação acima de 3 × o SAB: {len(alto)} de {len(m)}.',
          f'- Sem esses meses: atual {pct(m.drop(zero.index.union(alto.index)).V17.sum(), m.drop(zero.index.union(alto.index)).e.sum()):+.1f}%, '
          f'V1.8 {pct(m.drop(zero.index.union(alto.index)).V18.sum(), m.drop(zero.index.union(alto.index)).e.sum()):+.1f}%.']

    # E. o fator muda de ano para ano? (estação ÷ ERA5-Land bruto, 1961–2026)
    roni = serie_roni()
    era = DB.ler_base('era5')
    L += ['', '## E. A razão estação ÷ ERA5-Land no Sul muda de um ano para o outro? (1961–2026)', '']
    if era.empty:
        L.append('ERA5-Land da extração do D23 não encontrado.')
    else:
        era['codigo'] = era.codigo.astype(str)
        h = e.merge(era[era.codigo.isin(cods)][['codigo', 'data', 'chuva']].rename(columns={'chuva': 's'}),
                    on=['codigo', 'data'])
        hm = mensal(h)
        a = hm.groupby(['ano', 'mes'])[['e', 's']].sum().reset_index()
        a = a[a.s > 0]
        a['razao'] = a.e / a.s
        a['fase'] = [enso(roni.get((r.ano, r.mes), np.nan)) if (r.ano, r.mes) in roni else 'sem RONI' for r in a.itertuples()]
        L += ['Razão da soma do Sul (estação ÷ ERA5-Land bruto) por mês do ano: mediana e faixa de 10–90% entre os anos, e 2026.', '',
              '| Mês | Anos | Mediana | 10–90% | 2026 | 2026 fora da faixa? |', '|---|---|---|---|---|---|']
        for k, g in a.groupby('mes'):
            hist = g[g.ano < 2026].razao
            r26 = g[g.ano == 2026].razao
            q10, q50, q90 = hist.quantile([0.1, 0.5, 0.9])
            t26 = f'{r26.iloc[0]:.2f}' if len(r26) else '—'
            fora = ('sim' if len(r26) and not (q10 <= r26.iloc[0] <= q90) else 'não') if len(r26) else '—'
            L.append(f'| {k:02d} | {len(hist)} | {q50:.2f} | {q10:.2f}–{q90:.2f} | {t26} | {fora} |')
        L += ['', 'Por fase do ENSO (RONI do mês), todos os meses de 1981 em diante:', '',
              '| Fase | Meses | Mediana da razão | 10–90% |', '|---|---|---|---|']
        for f in ('El Niño forte', 'El Niño', 'neutro', 'La Niña'):
            g = a[(a.fase == f) & (a.ano < 2026)].razao
            if len(g):
                L.append(f'| {f} | {len(g)} | {g.median():.2f} | {g.quantile(0.1):.2f}–{g.quantile(0.9):.2f} |')
        g26 = a[a.ano == 2026]
        if len(g26):
            L.append(f'| 2026 (fases: {", ".join(sorted(set(g26.fase)))}) | {len(g26)} | {g26.razao.median():.2f} | '
                     f'{g26.razao.quantile(0.1):.2f}–{g26.razao.quantile(0.9):.2f} |')

    # F. outras bases no Sul em 2026
    L += ['', '## F. Outras bases nas mesmas estações do Sul, 2026 (mesma amostra de cada par)', '',
          '| Base | Estações | Estação | Base | SAB atual (V1.7) | SAB V1.8 |', '|---|---|---|---|---|---|']
    for b in ('era5', 'chirps', 'persiann', 'imerg'):
        z = DB.ler_base(b) if b != 'era5' else era
        if z.empty or 'chuva' not in z:
            L.append(f'| {b} | — | sem dados de 2026 | | | |')
            continue
        z = z.assign(codigo=z.codigo.astype(str))
        y = x[x.data.dt.year == 2026].merge(z[['codigo', 'data', 'chuva']].rename(columns={'chuva': 'b'}), on=['codigo', 'data'])
        y = y.dropna(subset=['e', 's', 'b'])
        g = y.groupby(['codigo', y.data.dt.month.rename('mes')])
        q = g[['e', 's', 'b']].sum()[(g.size() >= 28).to_numpy()].reset_index()
        if q.empty:
            L.append(f'| {b} | — | sem meses completos em 2026 | | | |')
            continue
        q['V18'] = q.s * q.mes.map(lambda k: B.RAZAO_C3[k][SUL])
        L.append(f"| {b} | {q.codigo.nunique()} | {q.e.mean():.0f} mm | {q.b.mean():.0f} mm ({pct(q.b.sum(), q.e.sum()):+.1f}%) | "
                 f"{q.s.mean():.0f} mm ({pct(q.s.sum(), q.e.sum()):+.1f}%) | {q.V18.mean():.0f} mm ({pct(q.V18.sum(), q.e.sum()):+.1f}%) |")
    L += ['', '## Como ler', '',
          '- A: se o "fator que acertaria" ficar perto de 1 nos meses em que o fator da V1.8 é > 1, a V1.8 corrige um erro que '
          'em 2026 não existiu no Sul.',
          '- B e D: se a piora vier de um estado, de poucas estações ou de meses suspeitos, a causa é local ou de dado.',
          '- E: se a razão varia muito entre os anos (faixa larga) ou muda com o ENSO, um fator fixo por mês não acerta um '
          'ano qualquer; se 2026 cai fora da faixa, o ano é atípico.',
          '- F: se as outras bases também ficam acima da estação, a estação pode estar subestimando (e o contrário).', '']
    sa = os.path.join(AQUI, 'resultados_d31')
    os.makedirs(sa, exist_ok=True)
    open(os.path.join(sa, 'SUL.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D31_SINTETICO') != '1':
        main()
