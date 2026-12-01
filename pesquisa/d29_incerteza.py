# D29, incerteza das decisões (pedido do responsável em 01/12/2026; método fixado ANTES de rodar). Só lê os arquivos por
# unidade que os testes gravam (bacia, pixel, estação). Para cada decisão:
#   - bootstrap por blocos: 1.000 sorteios das unidades com reposição (a série inteira de cada unidade vai junto, o que
#     preserva a autocorrelação no tempo), intervalo de 95% (percentis 2,5–97,5) da diferença candidato − atual;
#   - correção de Holm sobre a família de decisões (p bilateral do bootstrap);
#   - margem contra o limite da regra e se a decisão mudaria com o limite 50% menor ou maior;
#   - umidade do solo: o SMAP L4 contra o L3 nos mesmos pixels e dias, como o "piso" de erro possível.
# "Segura" = o intervalo de 95% (depois de Holm) fica todo do lado da decisão tomada.
#     python pesquisa/d29_incerteza.py        (D29_SINTETICO=1: só o teste sintético)
import os

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
N_BOOT = 1000
RNG = np.random.default_rng(20261201)


def boot(unidades, f):
    """unidades: lista de grupos (DataFrames); f: função do conjunto → número. Devolve (valor, amostras)."""
    v = f(pd.concat(unidades))
    n = len(unidades)
    amostras = np.array([f(pd.concat([unidades[i] for i in RNG.integers(0, n, n)])) for _ in range(N_BOOT)])
    return v, amostras


def p_bilateral(amostras, zero=0.0):
    a = amostras[np.isfinite(amostras)]
    return float(min(1.0, 2 * min((a <= zero).mean(), (a >= zero).mean()))) if len(a) else np.nan


def holm(ps):
    ordem = np.argsort(ps)
    m, adj, maior = len(ps), np.zeros(len(ps)), 0.0
    for k, i in enumerate(ordem):
        maior = max(maior, (m - k) * ps[i])
        adj[i] = min(1.0, maior)
    return adj


def casos():
    """Cada caso: (nome, unidades, função da diferença, limite, sentido, decisão tomada)."""
    C = []
    R = lambda *p: os.path.join(AQUI, *p)  # noqa: E731
    if os.path.exists(R('resultados_d12', 'v4_bacias.csv')):
        b = pd.read_csv(R('resultados_d12', 'v4_bacias.csv'))
        u = [g for _, g in b.groupby('id')]
        C.append(('D12 escoamento: KGE do Brasil, M2 − M0', u, lambda x: x.kge_M2.median() - x.kge_M0.median(), 0.05, +1, 'fica o M0 (barrado no Parnaíba)'))
        par = b[b.gauge_region == 'parnaiba']
        if len(par) >= 3:
            C.append(('D12 escoamento: |viés| no Parnaíba, M2 − M0 (pontos)', [g for _, g in par.groupby('id')],
                      lambda x: x.vies_M2.abs().median() - x.vies_M0.abs().median(), 10, -1, 'barrou o M2'))
    if os.path.exists(R('resultados_d14', 'v4_bacias.csv')):
        v = pd.read_csv(R('resultados_d14', 'v4_bacias.csv'))
        C.append(('D14 ET real: |viés| do Brasil, T2 − T0 (pontos)', [g for _, g in v.groupby('id')],
                  lambda x: x.vies_T2.abs().median() - x.vies_T0.abs().median(), -2, -1, 'entra o T2'))
    if os.path.exists(R('resultados_d13', 'v4_pixels.csv')):
        p = pd.read_csv(R('resultados_d13', 'v4_pixels.csv'))
        w = p.pivot_table(index='ponto', columns='metodo', values=['ubrmse', 'r_anom', 'acima_por']).dropna()
        w.columns = [f'{a}_{b}' for a, b in w.columns]
        u = [w.iloc[[i]] for i in range(len(w))]
        C.append(('D13 umidade: ubRMSE, U0T − U0 (m³/m³)', u, lambda x: x.ubrmse_U0T.median() - x.ubrmse_U0.median(), 0.005, -1, 'entra o U0T'))
        C.append(('D13 umidade: % acima da porosidade, U0T − U0', u, lambda x: x.acima_por_U0T.mean() - x.acima_por_U0.mean(), -1, -1, 'entra o U0T'))
        if 'ubrmse_L4' in w:
            C.append(('D13 referência: ubRMSE do SMAP L4 contra o L3 (o piso possível)', u, lambda x: x.ubrmse_L4.median(), np.nan, 0, 'referência'))
    if os.path.exists(R('resultados_d22', 'etapaB_bacia_ano.csv.gz')):
        t = pd.read_csv(R('resultados_d22', 'etapaB_bacia_ano.csv.gz'))
        t = t[t.validacao == 'V1']

        def ev(x, b):
            g = x.groupby('id')
            return (100 * (g[f'ET_{b}'].sum() / g.et_bal.sum() - 1)).abs().median()
        C.append(('D22 balanço: |viés| da ET, B1 − B0 (pontos)', [g for _, g in t.groupby('id')], lambda x: ev(x, 'B1') - ev(x, 'B0'), 2, -1, 'fica o B0'))
    if os.path.exists(R('resultados_d25', 'estacao_dia.csv.gz')):
        e = pd.read_csv(R('resultados_d25', 'estacao_dia.csv.gz'), parse_dates=['data'])
        for v, nome in (('chuva', 'precipitação'), ('rs', 'radiação solar'), ('u2', 'velocidade do vento a 2 m')):
            x = e[e.variavel == v].dropna(subset=['estacao', 'V17', 'V18', 'V18S'])     # pareado (correção de 01/12)
            if x.empty:
                continue

            def vies(z, col):
                return abs(100 * (z[col].sum() / max(z.estacao.sum(), 1e-9) - 1))
            C.append((f'D25 {nome}: |viés| 2026, V1.8 − atual (pontos)', [g for _, g in x.groupby('codigo')],
                      lambda z: vies(z, 'V18') - vies(z, 'V17'), 0, -1, 'V1.8'))
            C.append((f'D25 {nome}: |viés| 2026, V1.8 suave − V1.8 com salto (pontos)', [g for _, g in x.groupby('codigo')],
                      lambda z: vies(z, 'V18S') - vies(z, 'V18'), 1, -1, 'V1.8 suave'))
    return C


def relatar(C):
    linhas, ps, idx = [], [], []
    for k, (nome, u, f, lim, sentido, dec) in enumerate(C):
        v, a = boot(u, f)
        lo, hi = np.nanpercentile(a, [2.5, 97.5])
        p = p_bilateral(a) if sentido != 0 else np.nan
        linhas.append({'teste': nome, 'n': len(u), 'valor': v, 'lo': lo, 'hi': hi, 'p': p, 'lim': lim, 'sentido': sentido, 'decisao': dec})
        if sentido != 0:
            ps.append(p)
            idx.append(k)
    adj = holm(np.array(ps)) if ps else []
    for k, pa in zip(idx, adj):
        linhas[k]['p_holm'] = pa
    L = ['# D29: incerteza das decisões (bootstrap por blocos, 1.000 sorteios; Holm sobre a família)', '',
         '"Segura" = o intervalo de 95% fica todo do lado de melhora (sentido da decisão) e o p de Holm < 0,05. '
         '"Limite ±50%" diz se a decisão mudaria com o limite da regra 50% menor ou maior.', '',
         '| Teste | Unidades | Diferença | IC 95% | p (Holm) | Segura? | Limite da regra | Limite ±50% muda? |', '|---|---|---|---|---|---|---|---|']
    seguras = 0
    for r in linhas:
        if r['sentido'] == 0:
            L.append(f"| {r['teste']} | {r['n']} | {r['valor']:.3f} | {r['lo']:.3f} a {r['hi']:.3f} | — | referência | — | — |")
            continue
        melhora = (r['hi'] < 0) if r['sentido'] < 0 else (r['lo'] > 0)
        ok = melhora and r.get('p_holm', 1) < 0.05
        seguras += ok
        muda = '—'
        if np.isfinite(r['lim']) and r['lim'] != 0:
            lado = lambda lim: (r['valor'] <= lim) if r['sentido'] < 0 else (r['valor'] >= lim)  # noqa: E731
            muda = 'sim' if len({lado(r['lim'] * 0.5), lado(r['lim']), lado(r['lim'] * 1.5)}) > 1 else 'não'
        L.append(f"| {r['teste']} | {r['n']} | {r['valor']:+.3f} | {r['lo']:+.3f} a {r['hi']:+.3f} | {r.get('p_holm', np.nan):.3f} | "
                 f"{'✅' if ok else '⚠️ não'} | {r['lim']} | {muda} |")
    n = sum(1 for r in linhas if r['sentido'] != 0)
    L += ['', '## Decisão (descritiva; método fixado antes)', '',
          f'**{seguras} de {n} diferenças são estatisticamente seguras** (IC 95% de um lado só, depois de Holm). As outras '
          'estão dentro do acaso: a decisão delas vale pela regra, mas deve ser dita com essa ressalva.', '']
    return '\n'.join(L) + '\n'


def sintetico():
    rng = np.random.default_rng(1)
    u = [pd.DataFrame({'a': rng.normal(0.3, 0.1, 5), 'b': rng.normal(0.0, 0.1, 5)}) for _ in range(80)]
    v, a = boot(u, lambda x: x.a.median() - x.b.median())
    assert abs(v - 0.3) < 0.05 and np.percentile(a, 2.5) > 0.2, (v, np.percentile(a, [2.5, 97.5]))
    u0 = [pd.DataFrame({'a': rng.normal(0, 0.1, 5), 'b': rng.normal(0, 0.1, 5)}) for _ in range(80)]
    _, a0 = boot(u0, lambda x: x.a.median() - x.b.median())
    assert p_bilateral(a0) > 0.05
    assert list(holm(np.array([0.01, 0.04, 0.03]))) == [0.03, 0.06, 0.06]
    print('✅ teste sintético do D29: ok (diferença real achada; diferença nula dentro do acaso; Holm certo)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D29_SINTETICO') != '1':
        txt = relatar(casos())
        os.makedirs(os.path.join(AQUI, 'resultados_d29'), exist_ok=True)
        open(os.path.join(AQUI, 'resultados_d29', 'INCERTEZA.md'), 'w', encoding='utf-8').write(txt)
        print(txt)
