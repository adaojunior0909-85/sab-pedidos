# D13 emenda 5 (30/11/2026, autorizada pelo responsável; regra fixada ANTES de olhar 2026): teste V4 da umidade
# volumétrica do solo (0–5 cm) nos dias de 2026 contra o SMAP L3. Calibração 2015–2025 (SMAP L4). Candidatos U0T
# (atual com teto na porosidade), UF e U1; referência U0. Saída: pesquisa/resultados_d13/V4.md. Nada no Earth Engine.
#     python pesquisa/solo/d13_v4.py        (D13V4_SINTETICO=1: só o teste sintético da regra)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
ORDEM = ['U0T', 'UF', 'U1']                 # do mais simples ao mais complexo (desempate)


def parado_livre(t, col, lim):
    """% de dias com precipitação ≥ 10 mm em que a umidade não mudou, só nos dias abaixo do limite − 0,02."""
    t = t.assign(_lim=np.asarray(lim, float)).sort_values(['ponto', 'data'])   # o limite anda junto com a linha
    seg = t.groupby('ponto').data.diff().dt.days.eq(1)
    dlt = t.groupby('ponto')[col].diff().where(seg)
    livre = t[col] < t._lim - 0.02
    m = (t.chuva >= 10) & livre & dlt.notna()
    return pd.Series(100 * (dlt[m].abs() < 0.001).groupby(t.loc[m, 'regiao']).mean()).to_dict() | \
        {'Brasil': 100 * (dlt[m].abs() < 0.001).mean()}


def regra(T):
    """T: dicionário método → dicionário região → medidas (vies, ubrmse, r_anom, acima_por_%, parado_livre_%)."""
    u0 = T['U0']
    regs = [r for r in u0 if r != 'Brasil']
    passou, motivos = [], {}
    for m in ORDEM:
        t, mot = T[m], []
        if t['Brasil']['acima_por_%'] > 1:
            mot.append(f"acima da porosidade em {t['Brasil']['acima_por_%']:.1f}% dos dias")
        if t['Brasil']['ubrmse'] > u0['Brasil']['ubrmse'] + 0.005:
            mot.append(f"ubRMSE {u0['Brasil']['ubrmse']:.3f} → {t['Brasil']['ubrmse']:.3f}")
        if t['Brasil']['r_anom'] < u0['Brasil']['r_anom'] - 0.02:
            mot.append(f"r das anomalias {u0['Brasil']['r_anom']:.2f} → {t['Brasil']['r_anom']:.2f}")
        for r in regs:
            if r in t and t[r]['r_anom'] < u0[r]['r_anom'] - 0.05:
                mot.append(f"{r}: r das anomalias cai mais de 0,05")
        if t['Brasil']['parado_livre_%'] > u0['Brasil']['parado_livre_%'] + 2:
            mot.append(f"parado com precipitação {u0['Brasil']['parado_livre_%']:.1f}% → {t['Brasil']['parado_livre_%']:.1f}%")
        motivos[m] = mot
        if not mot:
            passou.append(m)
    if not passou:
        return None, motivos
    melhor = min(T[m]['Brasil']['ubrmse'] for m in passou)
    return next(m for m in ORDEM if m in passou and T[m]['Brasil']['ubrmse'] <= melhor + 0.002), motivos


def sintetico():
    base = {'Brasil': {'ubrmse': 0.12, 'r_anom': 0.4, 'acima_por_%': 5, 'parado_livre_%': 8},
            'Sul': {'ubrmse': 0.1, 'r_anom': 0.5, 'acima_por_%': 5, 'parado_livre_%': 8}}
    bom = {k: dict(v, **{'acima_por_%': 0}) for k, v in base.items()}
    T = {'U0': base, 'U0T': bom, 'UF': bom, 'U1': {k: dict(v, ubrmse=0.2) for k, v in bom.items()}}
    assert regra(T)[0] == 'U0T', regra(T)
    T['U0T'] = base                                       # acima da porosidade: não passa
    assert regra(T)[0] == 'UF'
    T['UF'] = {k: dict(v, r_anom=0.3) for k, v in bom.items()}
    assert regra(T)[0] is None
    print('✅ teste sintético da regra do D13 V4: ok', flush=True)


def main():
    import d13_etapaB as B
    B.restaurar()
    d, _ = B.carregar()
    d = d.merge(B.pontos(), on='ponto', how='left')
    d['mes'] = d.data.dt.month
    cal = d[d.data.dt.year.between(2015, 2025)]
    tes = d[d.data.dt.year == 2026].copy()
    if tes.empty or tes.smap3.notna().sum() < 1000:
        print(f'2026: só {tes.smap3.notna().sum()} dias-pixel com SMAP L3; espera mais dados.')
        raise SystemExit(3)
    par = B.calibrar(cal, 'era5_sm5', 'smap4_sm5')
    out = B.aplicar(tes, par, 'era5_sm5', tes.porosidade.to_numpy())
    tes['U0'] = tes.sm5
    tes['U0T'] = np.minimum(tes.sm5, tes.porosidade)
    tes['UF'], tes['U1'] = out['UF'], out['U1']
    T = {}
    for m in ['U0'] + ORDEM:
        med = B.medir(tes.rename(columns={m: 'x'}), 'x')
        lim = tes.porosidade if m != 'U0' else np.minimum(tes.porosidade, tes.teto5)
        pl = parado_livre(tes.rename(columns={m: 'x'}), 'x', lim)
        T[m] = {r: dict(v, **{'parado_livre_%': pl.get(r, np.nan)}) for r, v in med.items()}
    esc, mot = regra(T)
    # por pixel, para o bootstrap (D29), e a referência do que é possível: o próprio SMAP L4 contra o L3
    tes['L4'] = tes.smap4_sm5
    P = []
    for m in ['U0'] + ORDEM + ['L4']:
        x = tes[tes.smap3.notna() & tes[m].notna()]
        cl = x.groupby(['ponto', 'mes'])[[m, 'smap3']].transform('mean')
        x = x.assign(a=x[m] - cl[m], b=x.smap3 - cl.smap3, e=x[m] - x.smap3)
        for p, g in x.groupby('ponto'):
            if len(g) >= 30:
                P.append({'metodo': m, 'ponto': p, 'regiao': g.regiao.iloc[0], 'ubrmse': float(g.e.std()),
                          'r_anom': float(g.a.corr(g.b)), 'acima_por': float(100 * (g[m] > g.porosidade + 1e-6).mean())})
    pd.DataFrame(P).to_csv(os.path.join(B.R13, 'v4_pixels.csv'), index=False)
    L = ['# D13, teste V4: umidade volumétrica do solo (0–5 cm) em 2026 contra o SMAP L3 (emenda 5)', '',
         f'{tes.ponto.nunique()} pixels, {tes.data.min():%d/%m} a {tes.data.max():%d/%m/%Y}; calibração 2015–2025 (SMAP L4).', '',
         '| Método | Viés | ubRMSE | r anomalias | Acima da porosidade | Parado com precipitação ≥ 10 mm (fora da saturação) |',
         '|---|---|---|---|---|---|']
    for m in ['U0'] + ORDEM:
        b = T[m]['Brasil']
        L.append(f"| {m} | {b['vies']:+.3f} m³/m³ | {b['ubrmse']:.3f} | {b['r_anom']:.2f} | {b['acima_por_%']:.1f}% | "
                 f"{b['parado_livre_%']:.1f}% |")
    L += ['', '## Decisão (regra da emenda 5, fixada antes)', '',
          (f'**Entra o {esc} no SAB_V2.**' if esc else '**Fica o U0** (nenhum candidato cumpriu tudo).'), '']
    for m in ORDEM:
        L.append(f"- {m}: " + ('passou' if not mot[m] else '; '.join(mot[m])))
    open(os.path.join(B.R13, 'V4.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D13V4_SINTETICO') != '1':
        main()
