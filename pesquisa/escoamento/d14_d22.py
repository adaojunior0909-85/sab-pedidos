# D14 (ET real; pesquisa/PROTOCOLO_D14_ET_REAL.md, emenda 1) e D22 Etapa A (balanço hídrico;
# pesquisa/PROTOCOLO_D22_BALANCO_HIDRICO.md), nas bacias do CAMELS-BR, com a tabela do D12 (d12_tabela.montar).
#   Balanço da bacia no ano hidrológico (out–set, 12 meses de vazão): ET_bal = chuva do SAB − vazão.
#   T0 = ET real do SAB; T1 = T0 × fator da região hidrográfica (Σ ET_bal ÷ Σ ET_SAB no treino, limitado a [0,5; 1,5]),
#   depois ET ≤ ETo; T2 = gradient boosting (como o M2 do D12) no log(ET_bal ÷ ET_SAB) anual, mesmas entradas do D12.
#   Testes: V1 (bacias novas), V2 (região de fora), V3 (2011–2018), V5 (1961–1979). Ritmo: anomalias mensais × GLEAM.
#   D22 A: resíduo = chuva − ET real − escoamento M0 − variação da água do solo 0–100 cm (× 1.000 mm), mês e ano.
#     python pesquisa/escoamento/d14_d22.py
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d12_tabela as T  # noqa: E402
import d12_treino as TR  # noqa: E402

SAIDA14 = os.environ.get('D14_SAIDA') or os.path.join(T.RAIZ, 'pesquisa', 'resultados_d14')
SAIDA22 = os.environ.get('D22_SAIDA') or os.path.join(T.RAIZ, 'pesquisa', 'resultados_d22')


def anual(d):
    d = d.assign(ano_h=np.where(d.mes >= 10, d.ano + 1, d.ano))
    g = d.groupby(['id', 'ano_h'])
    a = g.agg(chuva=('chuva', 'sum'), q=('q_obs_mm', 'sum'), nq=('q_obs_mm', 'count'), et=('et_real', 'sum'),
              eto=('eto', 'sum'), meses=('mes', 'count')).reset_index()
    a = a[(a.meses == 12) & (a.nq == 12)].copy()
    a['et_bal'] = a.chuva - a.q
    fixos = d.drop_duplicates('id').set_index('id')[['gauge_region', 'regiao_ibge', 'avaliacao']]
    a = a.join(fixos, on='id')
    Xm = [c for c in T.entradas(d, 'nucleo') if c not in a.columns]       # as do ano já somadas ficam (chuva, eto)
    med = d.assign(ano_h=np.where(d.mes >= 10, d.ano + 1, d.ano)).groupby(['id', 'ano_h'])[Xm].mean().reset_index()
    a = a.merge(med, on=['id', 'ano_h'], how='left')
    X = Xm + ['chuva', 'eto', 'et']
    a['alvo'] = np.log(a.et_bal.clip(lower=1) / a.et.clip(lower=1)).clip(-np.log(2), np.log(2))
    return a[a.et_bal > 0], X


def cortes(a):
    rng = np.random.default_rng(TR.SEMENTE)
    ids = a.drop_duplicates('id')[['id', 'regiao_ibge']]
    gr = {}
    for _, g in ids.groupby('regiao_ibge'):
        v = g.id.to_numpy().copy()
        rng.shuffle(v)
        gr.update({x: k % 10 for k, x in enumerate(v)})
    a = a.assign(grupo=a.id.map(gr))
    c = [('V1', a[(a.grupo != k) & a.ano_h.between(1981, 2018)], a[(a.grupo == k) & a.ano_h.between(1981, 2018)]) for k in range(10)]
    c += [('V2', a[(a.gauge_region != r) & a.ano_h.between(1981, 2018)], a[(a.gauge_region == r) & a.ano_h.between(1981, 2018)])
          for r in sorted(a.gauge_region.dropna().unique())]
    c += [('V3', a[a.ano_h.between(1981, 2010)], a[a.ano_h.between(2011, 2018)]),
          ('V5', a[a.ano_h.between(1981, 2018)], a[a.ano_h.between(1961, 1979)])]
    return c


def d14(d):
    a, X = anual(d)
    linhas = []
    for v, tr, te in cortes(a):
        te = te[te.avaliacao == 1]
        if te.empty or tr.empty:
            continue
        f = (tr.groupby('gauge_region').et_bal.sum() / tr.groupby('gauge_region').et.sum()).clip(0.5, 1.5)
        t1 = np.minimum(te.et * te.gauge_region.map(f).fillna(1.0), te.eto)
        m = TR.m2().fit(tr[X].to_numpy(float), tr.alvo.to_numpy())
        t2 = np.minimum(te.et * np.exp(m.predict(te[X].to_numpy(float))), te.eto)
        linhas.append(te[['id', 'ano_h', 'gauge_region', 'regiao_ibge', 'et_bal']].assign(validacao=v, T0=te.et, T1=t1, T2=t2))
    t = pd.concat(linhas)
    R = []
    for (v, met), _ in t.melt(id_vars=['validacao'], value_vars=['T0', 'T1', 'T2']).groupby(['validacao', 'variable']):
        g = t[t.validacao == v]
        vb = 100 * (g.groupby('id')[met].sum() / g.groupby('id').et_bal.sum() - 1)
        reg = g.groupby('id').gauge_region.first()
        R.append({'validacao': v, 'metodo': met, 'regiao': 'Brasil', 'vies_abs': vb.abs().median(), 'bacias': len(vb)})
        for r, idx in vb.groupby(reg).groups.items():
            R.append({'validacao': v, 'metodo': met, 'regiao': r, 'vies_abs': vb[idx].abs().median(), 'bacias': len(idx)})
    R = pd.DataFrame(R)
    # ritmo: anomalias mensais × GLEAM (T1 e T2 mudam o nível; o ritmo do T0 é o que conta; relato por região)
    gl = pd.read_csv(os.path.join(T.CAM, 'et_gleam_mensal.csv.gz'))
    x = d.merge(gl, on=['id', 'ano', 'mes'])
    x = x[x.avaliacao == 1]
    cl = x.groupby(['id', 'mes'])[['et_real', 'et_gleam_mm']].transform('mean')
    x['a'], x['b'] = x.et_real - cl.et_real, x.et_gleam_mm - cl.et_gleam_mm
    ritmo = x.groupby('regiao_ibge').apply(lambda g: g.a.corr(g.b)).rename('r_anomalias_gleam')
    return R, ritmo, t


def d22(d):
    x = d.sort_values(['id', 'ano', 'mes']).copy()
    x['dsolo'] = x.groupby('id').solo_0_100.diff() * 1000
    x['residuo'] = x.chuva - x.et_real - x.m0_total - x.dsolo
    x['ano_h'] = np.where(x.mes >= 10, x.ano + 1, x.ano)
    a = x.groupby(['id', 'ano_h']).agg(chuva=('chuva', 'sum'), residuo=('residuo', 'sum'), n=('mes', 'count')).reset_index()
    a = a[a.n == 12].join(x.drop_duplicates('id').set_index('id')[['gauge_region', 'regiao_ibge']], on='id')
    a['residuo_pct'] = 100 * a.residuo / a.chuva.clip(lower=1)
    a['decada'] = (a.ano_h // 10 * 10).astype(str) + 's'
    R = []
    for q in ('regiao_ibge', 'gauge_region', 'decada'):
        for k, g in a.groupby(q):
            R.append({'quebra': q, 'grupo': k, 'bacia_anos': len(g), 'residuo_mm_mediana': g.residuo.median(),
                      'residuo_pct_mediana': g.residuo_pct.median(), 'residuo_abs_pct_mediana': g.residuo_pct.abs().median()})
    R.append({'quebra': 'Brasil', 'grupo': 'Brasil', 'bacia_anos': len(a), 'residuo_mm_mediana': a.residuo.median(),
              'residuo_pct_mediana': a.residuo_pct.median(), 'residuo_abs_pct_mediana': a.residuo_pct.abs().median()})
    return pd.DataFrame(R)


def main():
    import glob
    if len(glob.glob(os.path.join(T.R12, 'mensal', '*.csv.gz'))) < 65 and not os.environ.get('D14_SINTETICO'):
        print('A extração do D12 ainda não tem os 65 anos; o D14 e o D22 esperam.')
        raise SystemExit(3)
    for s in (SAIDA14, SAIDA22):
        os.makedirs(s, exist_ok=True)
    d = T.montar()
    R, ritmo, t = d14(d)
    R.round(3).to_csv(os.path.join(SAIDA14, 'vies_por_validacao.csv'), index=False)
    B = R[R.regiao == 'Brasil'].pivot(index='metodo', columns='validacao', values='vies_abs')
    passa = {}
    for m in ('T1', 'T2'):
        passa[m] = all(B.loc['T0', v] - B.loc[m, v] >= 5 for v in B.columns)
    ok = [m for m in passa if passa[m]]
    dec = (f'**Entra o {min(ok, key=lambda m: B.loc[m].mean())}**' if ok else '**O T0 fica**') + \
        ' (regra: |viés| anual contra o balanço cai ≥ 5 pontos em V1, V2, V3 e V5; o ritmo não muda com o fator).'
    L = ['# D14: ET real contra o balanço hídrico das bacias (resultado)', '',
         '|viés| mediano do ET anual (ano hidrológico) contra chuva − vazão, nas bacias de avaliação (%):', '',
         '| Método | ' + ' | '.join(B.columns) + ' |', '|---|' + '---|' * len(B.columns)]
    for m in B.index:
        L.append(f'| {m} | ' + ' | '.join(f'{B.loc[m, v]:.1f}' for v in B.columns) + ' |')
    L += ['', 'Ritmo (correlação das anomalias mensais do SAB × GLEAM, por região): ' +
          ', '.join(f'{k} {v:.2f}' for k, v in ritmo.items()) + '. MOD16 fica para a etapa seguinte (extração à parte).',
          '', '## Decisão (regra fixada antes)', '', dec]
    with open(os.path.join(SAIDA14, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    Q = d22(d)
    Q.round(2).to_csv(os.path.join(SAIDA22, 'etapaA_residuo.csv'), index=False)
    b = Q[Q.quebra == 'Brasil'].iloc[0]
    L = ['# D22, Etapa A: quanto o balanço hídrico não fecha hoje (bacias)', '',
         f'Resíduo anual = chuva − ET real − escoamento (M0: E3 + R2) − variação da água do solo 0–100 cm. Brasil: mediana '
         f'{b.residuo_mm_mediana:.0f} mm/ano ({b.residuo_pct_mediana:+.0f}% da chuva; |resíduo| mediano {b.residuo_abs_pct_mediana:.0f}%).', '',
         '| Quebra | Grupo | Bacia-anos | Resíduo (mm) | % da chuva | |%| |', '|---|---|---|---|---|---|']
    for r in Q.itertuples():
        L.append(f'| {r.quebra} | {r.grupo} | {r.bacia_anos} | {r.residuo_mm_mediana:.0f} | {r.residuo_pct_mediana:+.0f} | {r.residuo_abs_pct_mediana:.0f} |')
    L += ['', 'Os métodos B1 e B2 rodam depois das decisões do D12 e do D14 (o fechamento usa as variáveis já corrigidas).']
    with open(os.path.join(SAIDA22, 'ETAPA_A.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
