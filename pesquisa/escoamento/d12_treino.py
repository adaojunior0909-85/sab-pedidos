# D12, Etapa B (pesquisa/PROTOCOLO_D12_ESCOAMENTO_TREINADO.md): treino e validação do fator c do escoamento.
# Modelos: M0 (sem treino), M1 ridge, M2 gradient boosting (300 árvores, profundidade 6, taxa 0,05, perda absoluta,
# semente 20261130), M4 = média de M1 e M2 (em log), M2r = um M2 por região do IBGE (V1, V3, V5).
# Validações: V1 bacias novas (10 grupos), V2 região hidrográfica inteira de fora, V3 1981–2010 → 2011–2018,
# V5 1981–2018 → 1961–1979 (V4, vazão da ANA 2019–2025: sem acesso nesta rodada, dito no resultado).
# Treino com todas as bacias (897, marca de interferência como entrada); avaliação só nas de avaliação (512).
# Ablação: núcleo × nível 1 (o nível 1 só fica se subir o KGE do Brasil em V2 em ≥ 0,02). Regra da seção 7.
#     python pesquisa/escoamento/d12_treino.py            (dados reais; só depois da extração completa)
#     D12_SINTETICO=1 python pesquisa/escoamento/d12_treino.py   (teste sintético da seção 8)
import os
import sys

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d12_tabela as T  # noqa: E402

SEMENTE = 20261130
SAIDA = os.environ.get('D12_SAIDA') or os.path.join(T.R12, 'treino')
EST = {12: 'DJF', 1: 'DJF', 2: 'DJF', 3: 'MAM', 4: 'MAM', 5: 'MAM', 6: 'JJA', 7: 'JJA', 8: 'JJA', 9: 'SON', 10: 'SON',
       11: 'SON'}


def kge(s, o):
    if len(o) < 12 or np.std(o) == 0 or np.std(s) == 0:
        return np.nan
    r = np.corrcoef(s, o)[0, 1]
    return 1 - np.sqrt((r - 1) ** 2 + (np.std(s) / np.std(o) - 1) ** 2 + (np.mean(s) / np.mean(o) - 1) ** 2)


def m1():
    return make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), Ridge(alpha=1.0))


def m2():
    return HistGradientBoostingRegressor(max_iter=300, max_depth=6, learning_rate=0.05, loss='absolute_error',
                                         random_state=SEMENTE)


def prever(tr, te, X):
    """Previsões em log de cada modelo para as linhas de teste."""
    a, b = tr[X].to_numpy(float), tr.alvo.to_numpy()
    xt = te[X].to_numpy(float)
    out = {'M0': np.zeros(len(te))}
    out['M1'] = m1().fit(a, b).predict(xt)
    out['M2'] = m2().fit(a, b).predict(xt)
    out['M4'] = (out['M1'] + out['M2']) / 2
    r = np.full(len(te), np.nan)
    for reg in te.regiao_ibge.dropna().unique():
        i, j = (tr.regiao_ibge == reg).to_numpy(), (te.regiao_ibge == reg).to_numpy()
        if i.sum() >= 500:
            r[j] = m2().fit(a[i], b[i]).predict(xt[j])
    out['M2r'] = np.where(np.isnan(r), out['M2'], r)
    return out


def validar(d, X, nome):
    """Devolve as linhas de teste (só bacias de avaliação) com a vazão simulada de cada modelo, por validação."""
    rng = np.random.default_rng(SEMENTE)
    ids = d[['id', 'regiao_ibge']].drop_duplicates('id')
    grupo = {}
    for reg, g in ids.groupby('regiao_ibge'):
        v = g.id.to_numpy().copy()
        rng.shuffle(v)
        grupo.update({x: k % 10 for k, x in enumerate(v)})
    d = d.assign(grupo=d.id.map(grupo))
    com = d[d.alvo.notna()]
    cortes = []
    if nome in ('V1', 'todas'):
        for k in range(10):
            cortes.append(('V1', com[(com.grupo != k) & com.ano.between(1981, 2018)],
                           com[(com.grupo == k) & com.ano.between(1981, 2018)]))
    if nome in ('V2', 'todas'):
        for reg in sorted(com.gauge_region.dropna().unique()):
            cortes.append(('V2', com[(com.gauge_region != reg) & com.ano.between(1981, 2018)],
                           com[(com.gauge_region == reg) & com.ano.between(1981, 2018)]))
    if nome in ('V3', 'todas'):
        cortes.append(('V3', com[com.ano.between(1981, 2010)], com[com.ano.between(2011, 2018)]))
    if nome in ('V5', 'todas'):
        cortes.append(('V5', com[com.ano.between(1981, 2018)], com[com.ano.between(1961, 1979)]))
    partes = []
    for v, tr, te in cortes:
        te = te[te.avaliacao == 1]
        assert not set(tr.id) & set(te.id) or v in ('V3', 'V5'), 'vazamento de bacia'
        if te.empty or tr.empty:
            continue
        p = prever(tr, te, X)
        t = te[['id', 'ano', 'mes', 'q_obs_mm', 'm0_total', 'gauge_region', 'regiao_ibge', 'classe', 'area_gsim', 'aridez']].copy()
        t['validacao'] = v
        for m, y in p.items():
            t[f'sim_{m}'] = t.m0_total * np.exp(np.clip(y, -T.LIM, T.LIM))
        partes.append(t)
    return pd.concat(partes, ignore_index=True)


def por_bacia(t, m, chaves=()):
    L = []
    for k, g in t.groupby(['validacao', 'id', *chaves]):
        s, o = g[f'sim_{m}'].to_numpy(), g.q_obs_mm.to_numpy()
        L.append({**dict(zip(['validacao', 'id', *chaves], k if isinstance(k, tuple) else (k,))), 'kge': kge(s, o),
                  'vies': 100 * (s.sum() / max(o.sum(), 1e-9) - 1),
                  'lnerro': np.median(np.abs(np.log(np.clip(s, 1e-3, None) / np.clip(o, 1e-3, None))))})
    return pd.DataFrame(L)


def quebras(t, modelos):
    t = t.assign(estacao=t.mes.map(EST), decada=(t.ano // 10 * 10).astype(str) + 's',
                 tamanho=pd.cut(t.area_gsim, [0, 2000, 10000, 50000, 1e9], labels=['500-2 mil', '2-10 mil', '10-50 mil', '>50 mil']),
                 aridez_cl=pd.cut(t.aridez, [0, 0.65, 1.0, 1e9], labels=['semiárido', 'subúmido', 'úmido']))
    L = []
    for m in modelos:
        base = por_bacia(t, m).merge(t[['id', 'gauge_region', 'regiao_ibge', 'tamanho', 'aridez_cl']].drop_duplicates('id'), on='id')
        for v, g in base.groupby('validacao'):
            L.append({'modelo': m, 'validacao': v, 'quebra': 'Brasil', 'grupo': 'Brasil', 'bacias': len(g),
                      'kge': g.kge.median(), 'vies_abs': g.vies.abs().median()})
            for q in ('gauge_region', 'regiao_ibge', 'tamanho', 'aridez_cl'):
                for k, h in g.groupby(q, observed=True):
                    L.append({'modelo': m, 'validacao': v, 'quebra': q, 'grupo': k, 'bacias': len(h),
                              'kge': h.kge.median(), 'vies_abs': h.vies.abs().median()})
        for q in ('estacao', 'mes', 'decada', 'classe'):
            b = por_bacia(t, m, (q,))
            for (v, k), h in b.groupby(['validacao', q]):
                L.append({'modelo': m, 'validacao': v, 'quebra': q, 'grupo': k, 'bacias': len(h),
                          'kge': h.kge.median(), 'vies_abs': h.vies.abs().median(), 'lnerro': h.lnerro.median()})
    return pd.DataFrame(L)


def decidir(Q, modelos):
    res = {}
    for m in modelos:
        if m == 'M0':
            continue
        ok = True
        motivos = []
        for v in ('V2', 'V3', 'V5'):
            a = Q[(Q.modelo == m) & (Q.validacao == v)]
            z = Q[(Q.modelo == 'M0') & (Q.validacao == v)]
            if a.empty:
                continue
            j = a.merge(z, on=['quebra', 'grupo'], suffixes=('', '_0'))
            br = j[j.quebra == 'Brasil'].iloc[0]
            if v != 'V5' and br.kge - br.kge_0 < 0.05:
                ok = False
                motivos.append(f'{v}: KGE Brasil +{br.kge - br.kge_0:.2f} (< 0,05)')
            rg = j[(j.quebra == 'gauge_region') & (j.bacias >= 5)]
            if (rg.kge < rg.kge_0 - 0.02).any():
                ok = False
                motivos.append(f'{v}: região pior ({", ".join(rg[rg.kge < rg.kge_0 - 0.02].grupo)})')
            es = j[j.quebra == 'estacao']
            if (es.kge < es.kge_0 - 0.02).any():
                ok = False
                motivos.append(f'{v}: estação pior')
            if br.vies_abs > br.vies_abs_0 or (rg.vies_abs > rg.vies_abs_0 + 5).any():
                ok = False
                motivos.append(f'{v}: |viés| pior')
            en = j[(j.quebra == 'classe') & (j.grupo == 'encharcado')]
            if len(en) and en.lnerro.iloc[0] > en.lnerro_0.iloc[0]:
                ok = False
                motivos.append(f'{v}: encharcado pior')
        res[m] = (ok, motivos)
    return res


def sintetico():
    """Seção 8: rios = M0 × fator conhecido que depende da umidade (o modelo tem de recuperar); e rios = M0."""
    rng = np.random.default_rng(1)
    L = []
    for i in range(240):
        reg = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul'][i % 5]
        hreg = f'h{i % 8}'
        for a in range(1961, 2019):
            for m in range(1, 13):
                sol = rng.random()
                ch = rng.gamma(2, 60)
                m0 = 0.2 * ch + 1
                L.append({'id': i, 'ano': a, 'mes': m, 'chuva': ch, 'solo_0_100': sol, 'm0_total': m0,
                          'gauge_region': hreg, 'regiao_ibge': reg, 'classe': 'encharcado' if sol > 0.8 else 'normal',
                          'area_gsim': 1000.0, 'aridez': 1.2, 'avaliacao': 1, 'ruido': rng.standard_normal()})
    d = pd.DataFrame(L)
    out = {}
    for caso, fator in (('fator', lambda s: np.exp(1.2 * (s - 0.5))), ('igual', lambda s: np.ones_like(s))):
        x = d.copy()
        x['q_obs_mm'] = x.m0_total * fator(x.solo_0_100) * np.exp(0.05 * x.ruido)
        x['alvo'] = np.log(x.q_obs_mm / x.m0_total).clip(-T.LIM, T.LIM)
        t = validar(x, ['chuva', 'solo_0_100'], 'V2')
        Q = quebras(t, ['M0', 'M2'])
        br = Q[(Q.quebra == 'Brasil')].set_index('modelo').kge
        out[caso] = (br['M0'], br['M2'])
    print('sintético (KGE M0 → M2): fator conhecido', out['fator'], '| rios = M0', out['igual'])
    assert out['fator'][1] > out['fator'][0] + 0.1, 'não recuperou o fator'
    assert out['igual'][1] >= out['igual'][0] - 0.02, 'piorou onde não havia o que corrigir'
    print('✅ teste sintético do D12 ok')


def main():
    if os.environ.get('D12_SINTETICO'):
        return sintetico()
    import glob
    anos = len(glob.glob(os.path.join(T.R12, 'mensal', '*.csv.gz')))
    if anos < 65:
        print(f'A extração tem {anos} de 65 anos (1961–2025): o treino só roda com ela completa.')
        raise SystemExit(3)
    os.makedirs(SAIDA, exist_ok=True)
    d = T.montar()
    modelos = ['M0', 'M1', 'M2', 'M4', 'M2r']
    # ablação em V2: núcleo × nível 1
    kg = {}
    for conj in ('nucleo', 'nivel1'):
        t = validar(d, T.entradas(d, conj), 'V2')
        kg[conj] = por_bacia(t, 'M2').kge.median()
    conj = 'nivel1' if kg['nivel1'] - kg['nucleo'] >= 0.02 else 'nucleo'
    X = T.entradas(d, conj)
    t = validar(d, X, 'todas')
    t.to_csv(os.path.join(SAIDA, 'simulado_teste.csv.gz'), index=False)
    Q = quebras(t, modelos)
    Q.round(4).to_csv(os.path.join(SAIDA, 'quebras.csv'), index=False)
    res = decidir(Q, modelos)
    ok = [m for m, (b, _) in res.items() if b]
    br = Q[(Q.quebra == 'Brasil')].pivot(index='modelo', columns='validacao', values='kge')
    if ok:
        esc = max(ok, key=lambda m: br.loc[m, 'V2'])
        dec = f'**Entra o {esc}** no lugar do M0 (passa a regra em V2, V3 e V5; maior KGE em V2).'
    else:
        dec = '**O M0 fica**: nenhum modelo passou a regra em V2, V3 e V5. As tabelas viram o aviso por região e período.'
    L = ['# D12: escoamento corrigido por modelo treinado com a vazão dos rios (resultado)', '',
         f'Entradas: **{conj}** ({len(X)}; ablação em V2: núcleo KGE {kg["nucleo"]:.2f} × nível 1 {kg["nivel1"]:.2f}). '
         f'Treino com {d.id.nunique()} bacias; avaliação nas de avaliação. V4 (vazão da ANA 2019–2025): fora nesta rodada.', '',
         '| Modelo | V1 | V2 | V3 | V5 (1961–1979) |', '|---|---|---|---|---|']
    for m in modelos:
        L.append(f'| {m} | ' + ' | '.join(f'{br.loc[m, v]:.2f}' if v in br.columns else '—' for v in ('V1', 'V2', 'V3', 'V5')) + ' |')
    L += ['', 'KGE mediano por bacia no Brasil.', '', '## Regra da seção 7', '']
    for m, (b, mot) in res.items():
        L.append(f'- {m}: {"✅ passa" if b else "❌ " + "; ".join(mot[:4])}')
    L += ['', '## Decisão', '', dec, '', 'Quebras por região, estação, mês, década, classe, tamanho e aridez: `treino/quebras.csv`.']
    with open(os.path.join(T.R12, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
