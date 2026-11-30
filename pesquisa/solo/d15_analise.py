# D15 (pesquisa/PROTOCOLO_D15_TEMPERATURA_SOLO_FOLHA.md, emendas 1–2): temperatura do solo e da folha nos 2.000
# pixels. Lê grandes/d15/{sab,myd,mod,gldas} (artefato; d15_extrair.py). Nada no Earth Engine.
#   Etapa A: Δ = (2026 − média 2022–2024) do SAB − o mesmo da referência, nos mesmos pixel-dias, por região e mês;
#            IC 90% por reamostragem de pixels; tfolha × GLDAS superfície e MODIS (dia+noite)/2; tsolo × GLDAS 0–10 cm e
#            MODIS (relato). Ajuste aditivo só se as duas referências concordarem (sinal, |Δ| ≥ 0,5, IC sem zero).
#   Etapa B, fase 1 ("previsão perfeita"): P1 persistência × P2 regressão por pixel e mês (Tmax, Tmin, Rs, umidade
#            0–5 e o valor do dia anterior, em cadeia), treino 1981–2015, teste 2016–2025, prazos 1–15 dias.
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import decisiva_d1 as D  # noqa: E402

GRANDES = os.environ.get('D15_GRANDES') or os.path.join(RAIZ, 'grandes', 'd15')
SAIDA = os.environ.get('D15_SAIDA') or os.path.join(RAIZ, 'pesquisa', 'resultados_d15')
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
SEMENTE = 20261130
PRAZOS = {'1': [1], '2-5': [2, 3, 4, 5], '6-10': [6, 7, 8, 9, 10], '11-15': [11, 12, 13, 14, 15]}


def restaurar():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()


def ler(fonte, anos=None):
    """Tabela larga: ponto, data e uma coluna por variável (float32)."""
    partes = []
    for a in sorted(glob.glob(os.path.join(GRANDES, fonte, '*.npz'))):
        if anos and int(os.path.basename(a)[:4]) not in anos:
            continue
        z = np.load(a)
        var = np.array([b.split('_')[0] for b in z['banda']])
        dat = np.array([b.split('_')[1] for b in z['banda']])
        datas = sorted(set(dat))
        col = {d: i for i, d in enumerate(datas)}
        n, nd = len(z['ponto']), len(datas)
        out = {'ponto': np.repeat(z['ponto'], nd), 'data': np.tile(pd.to_datetime(datas).to_numpy(), n)}
        for v in np.unique(var):
            m = np.full((n, nd), np.nan, np.float32)
            j = np.flatnonzero(var == v)
            m[:, [col[dat[k]] for k in j]] = z['val'][:, j]
            out[v] = m.ravel()
        partes.append(pd.DataFrame(out))
    return pd.concat(partes, ignore_index=True).groupby(['ponto', 'data'], as_index=False).first()


def regioes():
    p = pd.DataFrame(json.load(open(os.path.join(RAIZ, 'pesquisa', 'resultados_d9b', 'pontos.json'))))
    p['regiao'] = p.uf.str.upper().map(D.REGIAO_UF)
    return p[['ponto', 'regiao']]


def delta(x, a, b):
    """Δ por pixel e mês: (2026 − média 2022–2024) de a − o mesmo de b, nos mesmos dias (os dois com valor)."""
    x = x.dropna(subset=[a, b])
    x = x.assign(ano=x.data.dt.year, mes=x.data.dt.month)
    x = x[x.ano.isin([2022, 2023, 2024, 2026])]
    g = x.groupby(['ponto', 'mes', x.ano == 2026])[[a, b]].mean().unstack(2)
    g = g.dropna()
    if (a, True) not in g.columns or (a, False) not in g.columns:
        return pd.DataFrame(columns=['ponto', 'mes', 'delta'])
    return ((g[(a, True)] - g[(a, False)]) - (g[(b, True)] - g[(b, False)])).rename('delta').reset_index()


def resumo_delta(dl, reg):
    dl = dl.merge(reg, on='ponto')
    rng = np.random.default_rng(SEMENTE)
    L = []
    for (r, m), g in list(dl.groupby(['regiao', 'mes'])) + [(('Brasil', 0), dl)]:
        v = g.delta.to_numpy()
        if len(v) < 10:
            continue
        bs = [rng.choice(v, len(v)).mean() for _ in range(1000)]
        L.append({'regiao': r, 'mes': m, 'pixels': len(v), 'delta': v.mean(), 'ic5': np.percentile(bs, 5),
                  'ic95': np.percentile(bs, 95)})
    return pd.DataFrame(L)


def etapa_a(sab, gl, md, reg):
    x = sab.merge(gl, on=['ponto', 'data'], how='left').merge(md, on=['ponto', 'data'], how='left')
    x['modis'] = (x.dia + x.noite) / 2
    out = {}
    for var, ref_g in (('tfolha', 'tsup'), ('tsolo', 'tsolo10')):
        rg = resumo_delta(delta(x, var, ref_g), reg)
        rm = resumo_delta(delta(x, var, 'modis'), reg)
        j = rg.merge(rm, on=['regiao', 'mes'], suffixes=('_gldas', '_modis'))
        j['direcao'] = (np.sign(j.delta_gldas) == np.sign(j.delta_modis)) & (j.delta_gldas.abs() >= 0.5) & \
            (j.delta_modis.abs() >= 0.5) & ((j.ic5_gldas > 0) | (j.ic95_gldas < 0)) & ((j.ic5_modis > 0) | (j.ic95_modis < 0))
        out[var] = j
    return out


def ajustar(x, y, mes, X, lag):
    """Mínimos quadrados por mês: y = c + X·b + d·y_anterior."""
    coef = {}
    for m in range(1, 13):
        k = (mes == m) & np.isfinite(y) & np.isfinite(lag) & np.isfinite(X).all(1)
        if k.sum() < 60:
            continue
        A = np.c_[np.ones(k.sum()), X[k], lag[k]]
        coef[m] = np.linalg.lstsq(A, y[k], rcond=None)[0]
    return coef


def etapa_b(sab, var):
    """Erro médio absoluto por prazo, P1 × P2, 2016–2025, todas as partidas de cada pixel de uma vez."""
    soma = {p: {'P1': 0.0, 'P2': 0.0, 'n': 0} for p in PRAZOS}
    for pt, g in sab.groupby('ponto'):
        g = g.set_index('data').sort_index().asfreq('D')
        y = g[var].to_numpy(float)
        X = g[['tmax', 'tmin', 'rs', 'sm5']].to_numpy(float)
        mes = g.index.month.to_numpy()
        anos = g.index.year.to_numpy()
        lag = np.r_[np.nan, y[:-1]]
        tr = anos <= 2015
        coef = ajustar(X[tr], y[tr], mes[tr], X[tr], lag[tr])
        C = np.full((13, 6), np.nan)
        for m, c in coef.items():
            C[m] = c
        S = np.flatnonzero((anos >= 2016) & (anos <= 2025))
        S = S[(S + 15 < len(y)) & np.isfinite(y[S])]
        prev = y[S].copy()
        for k in range(1, 16):
            t = S + k
            c = C[mes[t]]
            prev = c[:, 0] + (X[t] * c[:, 1:5]).sum(1) + c[:, 5] * prev
            ok = np.isfinite(prev) & np.isfinite(y[t])
            for nome, ks in PRAZOS.items():
                if k in ks:
                    soma[nome]['P1'] += np.abs(y[S][ok] - y[t][ok]).sum()
                    soma[nome]['P2'] += np.abs(prev[ok] - y[t][ok]).sum()
                    soma[nome]['n'] += int(ok.sum())
    return {p: {m: d[m] / max(d['n'], 1) for m in ('P1', 'P2')} for p, d in soma.items()}


def main():
    restaurar()
    os.makedirs(SAIDA, exist_ok=True)
    reg = regioes()
    sab = ler('sab')
    gl, md = ler('gldas', range(2022, 2027)), ler('myd', range(2022, 2027))
    A = etapa_a(sab, gl, md, reg)
    for v, j in A.items():
        j.round(3).to_csv(os.path.join(SAIDA, f'etapaA_{v}.csv'), index=False)
    B = {v: etapa_b(sab[sab.data.dt.year <= 2025], v) for v in ('tfolha', 'tsolo')}
    L = ['# D15: temperatura do solo e da folha (resultado)', '', '## Etapa A: nível de 2026 (2026 − média 2022–2024, SAB − referência, °C)', '']
    for v, j in A.items():
        b = j[j.regiao == 'Brasil'].iloc[0]
        nd = int(j[j.regiao != 'Brasil'].direcao.sum())
        L.append(f'- **{v}**: Brasil Δ contra o GLDAS {b.delta_gldas:+.2f} (IC {b.ic5_gldas:+.2f} a {b.ic95_gldas:+.2f}); '
                 f'contra o MODIS {b.delta_modis:+.2f} (IC {b.ic5_modis:+.2f} a {b.ic95_modis:+.2f}). '
                 f'Células região × mês com direção confirmada pelas duas: **{nd}** de {int((j.regiao != "Brasil").sum())}.')
    L += ['', 'Onde a direção é confirmada, o ajuste aditivo por região e mês é proposto e conferido por validação '
          'cruzada (metade dos pixels calibra, metade confere) antes de entrar. Tabelas: `etapaA_tfolha.csv`, `etapaA_tsolo.csv`.', '',
          '## Etapa B, fase 1: previsão com entradas perfeitas (2016–2025), erro médio absoluto (°C)', '',
          '| Variável | Prazo | P1 persistência | P2 regressão | P2 ÷ P1 |', '|---|---|---|---|---|']
    passa = {}
    for v, r in B.items():
        ok = True
        for p, e in r.items():
            q = e['P2'] / e['P1']
            L.append(f'| {v} | {p} | {e["P1"]:.2f} | {e["P2"]:.2f} | {q:.2f} |')
            if (p in ('1', '2-5') and q > 0.9) or q > 1:
                ok = False
        passa[v] = ok
    L += ['', '## Decisão da fase 1 (regra fixada antes)', '']
    for v, ok in passa.items():
        L.append(f'- {v}: ' + ('**o P2 segue para a fase 2** (teste com as entradas da previsão GFS, quando houver ≥ 30 dias '
                               'de fotografias)' if ok else '**o P2 cai já** (nem com entradas perfeitas ganha da persistência pela regra)'))
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
