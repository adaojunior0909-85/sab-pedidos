# D28 (pesquisa/PROTOCOLO_D28_DEGRAUS_NO_TEMPO.md; regras fixadas antes): degraus no tempo criados pelas correções.
#   A. virada do mês (fatores mensais da precipitação, V1.8 C3) e o fator diário interpolado como remédio (sem o Earth Engine)
#   B. virada 2025 → 2026 e passagem do observado para a previsão GFS, com e sem a V1.8 (Earth Engine, só leitura)
#     python pesquisa/d28_tempo.py        (D28_SINTETICO=1: só a parte A e o teste sintético)
import datetime as dt
import os
import sys
import unicodedata

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import d26_bordas as B  # noqa: E402

LIM_SALTO, LIM_DIA, LIM_MEDIA = 0.05, 0.02, 0.01
VARS = {'pr_mm': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m', 'tmax_C': 'temperatura máxima do ar',
        'tmin_C': 'temperatura mínima do ar'}


def fatores_pr():
    f = {m: list(B.RAZAO_C3[m]) for m in range(1, 13)}
    for m in f:
        f[m][0] = f[m][3] = 1.0
    return f


def diario_preserva(f_mes, ano=2026, voltas=200):
    """Emenda 1: linear entre os dias 15, com os nós ajustados até a média de cada mês bater com o fator do mês."""
    nos = dict(f_mes)
    for _ in range(voltas):
        fd = diario_interpolado(nos, ano)
        for m in range(1, 13):
            nos[m] = nos[m] + (f_mes[m] - fd[fd.index.month == m].mean())
    return diario_interpolado(nos, ano)


def diario_interpolado(f_mes, ano=2026):
    """Fator de cada dia: o do mês no dia 15; linear entre dois dias 15 (cíclico)."""
    dias = pd.date_range(f'{ano}-01-01', f'{ano}-12-31')
    marcos = [pd.Timestamp(ano - 1, 12, 15)] + [pd.Timestamp(ano, m, 15) for m in range(1, 13)] + [pd.Timestamp(ano + 1, 1, 15)]
    val = [f_mes[12]] + [f_mes[m] for m in range(1, 13)] + [f_mes[1]]
    x = np.array([(d - marcos[0]).days for d in marcos], float)
    return pd.Series(np.interp([(d - marcos[0]).days for d in dias], x, np.log(val)), index=dias).pipe(np.exp)


def parte_a():
    f = fatores_pr()
    L, degraus, ok_rem = [], 0, {'linear': True, 'preserva': True}
    for k, reg in enumerate(B.REG):
        fm = {m: f[m][k] for m in range(1, 13)}
        saltos = [abs(np.log(fm[m % 12 + 1] / fm[m])) for m in range(1, 13)]
        n = sum(s > LIM_SALTO for s in saltos)
        degraus += n
        res = []
        for fn in (diario_interpolado, diario_preserva):
            fd = fn(fm)
            res.append((float(np.abs(np.diff(np.log(fd.to_numpy()))).max()),
                        max(abs(fd[fd.index.month == m].mean() / fm[m] - 1) for m in range(1, 13))))
        ok_rem['linear'] &= res[0][0] <= LIM_DIA and res[0][1] <= LIM_MEDIA
        ok_rem['preserva'] &= res[1][0] <= LIM_DIA and res[1][1] <= LIM_MEDIA
        pior = int(np.argmax(saltos)) + 1
        L.append(f'| {reg} | {n} de 12 | {100 * max(saltos):.0f}% ({pior:02d} → {pior % 12 + 1:02d}) | '
                 f'{100 * res[0][0]:.1f}% / {100 * res[0][1]:.1f}% | {100 * res[1][0]:.1f}% / {100 * res[1][1]:.1f}% |')
    return L, degraus, ok_rem


def sintetico():
    fm = {m: 1.0 for m in range(1, 13)}
    fm[7] = 1.5
    fd = diario_interpolado(fm)
    assert abs(np.log(fm[7] / fm[6])) > LIM_SALTO                                  # o salto existe
    assert np.abs(np.diff(np.log(fd.to_numpy()))).max() < abs(np.log(fm[7] / fm[6]))  # a interpolação o espalha
    assert abs(fd[pd.Timestamp('2026-07-15')] - 1.5) < 1e-9
    print('✅ teste sintético do D28: ok', flush=True)


def parte_b():
    import ee
    import sab_pedido as sp
    sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
    import escoamento_camels as ec
    sem = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()  # noqa: E731
    uf = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    nomes = uf.aggregate_array(sp.GAUL_UF).getInfo()
    regioes = ee.FeatureCollection([ee.Feature(uf.filter(ee.Filter.inList(sp.GAUL_UF, [n for n in nomes if sem(n) in
                                    {sem(e) for e in sp.ESTADOS[r]}])).geometry(1000), {'regiao': r}) for r in B.REG])

    def janela(centro):
        ini, fim = centro - dt.timedelta(days=15), centro + dt.timedelta(days=15)
        col = ee.ImageCollection(sp.SAB).filterDate(str(ini), str(fim)).map(lambda i: ec.padronizar(i).select(list(VARS)))
        fc = col.map(lambda i: i.reduceRegions(regioes, ee.Reducer.mean(), 11132).map(
            lambda f: f.set('data', ee.Date(i.get('system:time_start')).format('YYYY-MM-dd')))).flatten()
        for t in range(4):
            try:
                x = pd.DataFrame([f['properties'] for f in fc.getInfo()['features']])
                break
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {centro}: {str(e)[:100]}', flush=True)
        else:
            return None
        x['data'] = pd.to_datetime(x.data)
        x['lado'] = np.where(x.data < pd.Timestamp(centro), 'antes', 'depois')
        x['dia'] = x.data.dt.strftime('%m-%d')
        return x

    def degrau(centro_mes_dia, atual_centro, ano0=1991):
        hist = []
        for a in range(ano0 + 1, 2026):
            c = dt.date(a, *centro_mes_dia)
            x = janela(c)
            if x is not None:
                hist.append(x.assign(ano=a))
        h = pd.concat(hist)
        clima = h[h.ano.between(1991, 2020)].groupby(['regiao', 'dia'])[list(VARS)].mean()
        cur = janela(atual_centro)
        L = []
        for v in VARS:
            for reg in B.REG:
                def dif(x):
                    y = x[x.regiao == reg].set_index('dia')
                    an = y[v] - clima.loc[reg][v].reindex(y.index).to_numpy()
                    return an[y.lado == 'depois'].mean() - an[y.lado == 'antes'].mean(), y
                nat = np.array([dif(g)[0] for _, g in h.groupby('ano')])
                d0, y = dif(cur)
                cur18 = cur.copy()
                m = atual_centro.month
                k = B.REG.index(reg)
                f = {'pr_mm': fatores_pr()[m][k], 'rs': B.FATOR_RS[k], 'u2': B.FATOR_U2[k]}.get(v, 1.0)
                depois_2026 = (cur18.regiao == reg) & (cur18.data >= pd.Timestamp(atual_centro)) if centro_mes_dia == (1, 1) \
                    else (cur18.regiao == reg)
                cur18.loc[depois_2026, v] = cur18.loc[depois_2026, v] * f
                d1, _ = dif(cur18)
                sd = float(np.nanstd(nat))
                L.append({'variavel': VARS[v], 'regiao': reg, 'atual': d0, 'v18': d1, 'sd': sd,
                          'degrau_atual': abs(d0) > 2 * sd, 'degrau_v18': abs(d1) > 2 * sd})
        return pd.DataFrame(L)
    jan = degrau((1, 1), dt.date(2026, 1, 1))
    col26 = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-01-01')
    ult = ee.Date(col26.filter(ee.Filter.neq('fonte', 'NOAA/GFS0P25 (rodada 00Z)')).aggregate_max('system:time_start')).format('YYYY-MM-dd').getInfo()
    u = dt.date.fromisoformat(ult) + dt.timedelta(days=1)
    gfs = degrau((u.month, u.day), u)
    return jan, gfs, u


def tabela_b(t):
    L = ['| Variável | Região | Salto atual | Salto com V1.8 | Natural (2 DP) | Degrau atual? | Degrau com V1.8? |', '|---|---|---|---|---|---|---|']
    for r in t.itertuples():
        L.append(f'| {r.variavel} | {r.regiao} | {r.atual:+.2f} | {r.v18:+.2f} | ±{2 * r.sd:.2f} | {"⚠️" if r.degrau_atual else "—"} | {"⚠️" if r.degrau_v18 else "—"} |')
    return L


def main():
    la, degraus, ok_rem = parte_a()
    L = ['# D28: degraus no tempo criados pelas correções', '', '## A. Virada do mês (precipitação, fatores mensais da V1.8)', '',
         '| Região | Viradas com salto > 5% | Maior salto | Linear: maior mudança de um dia / média do mês muda | Preserva a média: idem |',
         '|---|---|---|---|---|'] + la
    B_ok = True
    if os.environ.get('D28_SO_A') != '1':
        jan, gfs, u = parte_b()
        novos_jan = jan[jan.degrau_v18 & ~jan.degrau_atual]
        novos_gfs = gfs[gfs.degrau_v18 & ~gfs.degrau_atual]
        B_ok = novos_jan.empty and novos_gfs.empty
        L += ['', '## B1. Virada 2025 → 2026 (anomalia dos 15 dias depois − 15 dias antes; unidades da variável)', ''] + tabela_b(jan)
        L += ['', f'## B2. Observado → previsão GFS ({u:%d/%m/%Y})', ''] + tabela_b(gfs)
    L += ['', '## Decisão (regras fixadas antes)', '']
    if degraus == 0:
        L.append('- Virada do mês: **nenhum salto acima de 5%**; os fatores mensais ficam.')
    else:
        esc = 'preserva' if ok_rem['preserva'] else ('linear' if ok_rem['linear'] else None)
        nome = {'preserva': 'a interpolação que preserva a média do mês (emenda 1)', 'linear': 'a interpolação linear'}
        L.append(f'- Virada do mês: **{degraus} saltos acima de 5%.** ' + (f'**{nome[esc].capitalize()} resolve e entra na V1.8 e no SAB_V2** '
                 '(mudança diária ≤ 2% e média do mês mantida em 1%).' if esc else 'Nenhuma interpolação resolve tudo: vai ao responsável.'))
    if os.environ.get('D28_SO_A') != '1':
        L.append('- Virada 2025 → 2026 e passagem para a previsão: ' + ('**a V1.8 não cria degrau novo.**' if B_ok else
                 '**a V1.8 cria degrau novo** em: ' + ', '.join(f'{r.variavel} {r.regiao}' for r in pd.concat([novos_jan, novos_gfs]).itertuples()) + '.'))
    s = os.path.join(AQUI, 'resultados_d28')
    os.makedirs(s, exist_ok=True)
    open(os.path.join(s, 'TEMPO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D28_SINTETICO') == '1':
        os.environ['D28_SO_A'] = '1'
        print('\n'.join(parte_a()[0]))
    else:
        main()
