# D22, etapa B (pesquisa/PROTOCOLO_D22_BALANCO_HIDRICO.md; regra fixada antes): fechar o balanço hídrico anual das
# bacias, depois das correções aprovadas (ET real = T2 do D14; escoamento = M0, que já é E3 + R2).
#   B0 sem fechamento | B1 resíduo do ano repartido entre ET e escoamento pela incerteza de cada um (medida no treino),
#   mês a mês proporcional | B2 só o escoamento absorve o resíduo. Limites: ET ≤ ETo; escoamento ≥ 0 e ≤ precipitação.
# Testes: as divisões do D12/D14 (V1 bacias novas, V2 região de fora, V3 2011–2018, V5 1961–1979).
# Regra: entra o B1 ou o B2 se, em todas as divisões, (1) a mediana do |resíduo| anual cair ≥ 50%; (2) o KGE mensal
# contra os rios não cair mais de 0,02 em nenhuma região hidrográfica com ≥ 5 bacias; (3) o |viés| da ET contra o
# balanço não piorar mais de 2 pontos; (4) nenhum limite físico violado. Saída: pesquisa/resultados_d22/ETAPA_B.md.
#     python pesquisa/escoamento/d22_etapaB.py       (D22B_SINTETICO=1: só o teste sintético)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)


def fechar(t, sE, sQ):
    """t: bacia-ano com chuva, et (T2), eto, q_sim (M0), ds (variação da água do solo). Devolve ET e Q de B1 e B2."""
    r = t.chuva - t.et - t.q_sim - t.ds
    wE = (sE * t.et) / (sE * t.et + sQ * t.q_sim).replace(0, np.nan)
    wE = wE.fillna(0.5)
    et1 = np.clip(t.et + wE * r, 0, t.eto)
    q1 = np.clip(t.q_sim + (r - (et1 - t.et)), 0, t.chuva)          # o que a ET não absorveu (limite) vai ao escoamento
    q2 = np.clip(t.q_sim + r, 0, t.chuva)
    return et1, q1, t.et, q2


def regra(m):
    """m: dicionário divisão → {'res': {B0,B1,B2}, 'kge': {met: {reg: v}}, 'vies_et': {met: v}, 'fis': {met: n}}."""
    passa = {}
    for b in ('B1', 'B2'):
        mot = []
        for v, x in m.items():
            if x['res'][b] > 0.5 * x['res']['B0']:
                mot.append(f'{v}: |resíduo| {x["res"]["B0"]:.0f}% → {x["res"][b]:.0f}% (precisa cair 50%)')
            for reg, k0 in x['kge']['B0'].items():
                if x['n'].get(reg, 0) >= 5 and x['kge'][b][reg] < k0 - 0.02:
                    mot.append(f'{v}: {reg} KGE {k0:.2f} → {x["kge"][b][reg]:.2f}')
            if x['vies_et'][b] > x['vies_et']['B0'] + 2:
                mot.append(f'{v}: |viés| da ET {x["vies_et"]["B0"]:.1f}% → {x["vies_et"][b]:.1f}%')
            if x['fis'][b] > 0:
                mot.append(f'{v}: {x["fis"][b]} violações físicas')
        passa[b] = mot
    ok = [b for b in ('B1', 'B2') if not passa[b]]
    return (min(ok, key=lambda b: sum(x['res'][b] for x in m.values())) if ok else None), passa


def sintetico():
    t = pd.DataFrame({'chuva': [1500.0] * 4, 'et': [900.0] * 4, 'eto': [1300.0] * 4, 'q_sim': [400.0] * 4, 'ds': [0.0] * 4})
    et1, q1, et2, q2 = fechar(t, 0.05, 0.30)
    assert np.allclose(et1 + q1, 1500) and np.allclose(et2 + q2, 1500)       # fecha
    assert (q1 - 400).iloc[0] > (et1 - 900).iloc[0]                          # o mais incerto absorve mais
    m = {'V1': {'res': {'B0': 13, 'B1': 0, 'B2': 0}, 'kge': {'B0': {'a': .5}, 'B1': {'a': .55}, 'B2': {'a': .4}},
                'n': {'a': 10}, 'vies_et': {'B0': 5, 'B1': 6, 'B2': 5}, 'fis': {'B0': 0, 'B1': 0, 'B2': 0}}}
    esc, mot = regra(m)
    assert esc == 'B1' and mot['B2'], (esc, mot)
    print('✅ teste sintético do D22 etapa B: ok', flush=True)


def main():
    import d12_tabela as T
    import d12_treino as TR
    import d14_d22 as D
    d = T.montar()
    d['ano_h'] = np.where(d.mes >= 10, d.ano + 1, d.ano)
    d = d.sort_values(['id', 'ano', 'mes'])
    d['ds'] = d.groupby('id').solo_0_100.diff() * 1000
    extra = d.groupby(['id', 'ano_h']).agg(q_sim=('m0_total', 'sum'), ds=('ds', 'sum')).reset_index()
    a, X = D.anual(d)
    a = a.merge(extra, on=['id', 'ano_h'], how='left')
    mens = d[['id', 'ano', 'mes', 'ano_h', 'm0_total', 'q_obs_mm']]
    M, linhas = {}, []
    for v, tr, te in D.cortes(a):
        te = te[te.avaliacao == 1].copy()
        if te.empty or tr.empty:
            continue
        mod = TR.m2().fit(tr[X].to_numpy(float), tr.alvo.to_numpy())
        te['et'] = np.minimum(te.et * np.exp(mod.predict(te[X].to_numpy(float))), te.eto)          # T2
        trp = tr.copy()
        trp['et2'] = np.minimum(trp.et * np.exp(mod.predict(trp[X].to_numpy(float))), trp.eto)
        sE = (trp.groupby('id').et2.sum() / trp.groupby('id').et_bal.sum() - 1).abs().median()
        sQ = (trp.groupby('id').q_sim.sum() / trp.groupby('id').q.sum() - 1).abs().median()
        et1, q1, et2, q2 = fechar(te, sE, sQ)
        te['ET_B0'], te['Q_B0'], te['ET_B1'], te['Q_B1'], te['ET_B2'], te['Q_B2'] = te.et, te.q_sim, et1, q1, et2, q2
        linhas.append(te.assign(validacao=v))
    t = pd.concat(linhas)
    s0 = os.path.join(T.RAIZ, 'pesquisa', 'resultados_d22')
    os.makedirs(s0, exist_ok=True)
    t[['validacao', 'id', 'ano_h', 'gauge_region', 'chuva', 'ds', 'et_bal', 'eto', 'ET_B0', 'Q_B0', 'ET_B1', 'Q_B1', 'ET_B2', 'Q_B2']] \
        .to_csv(os.path.join(s0, 'etapaB_bacia_ano.csv.gz'), index=False)      # para o bootstrap (D29)
    for v, g in t.groupby('validacao'):
        x = {'res': {}, 'kge': {}, 'vies_et': {}, 'fis': {}, 'n': {}}
        mm = mens.merge(g[['id', 'ano_h', 'Q_B0', 'Q_B1', 'Q_B2', 'gauge_region']], on=['id', 'ano_h'])
        for b in ('B0', 'B1', 'B2'):
            res = g.chuva - g[f'ET_{b}'] - g[f'Q_{b}'] - g.ds
            x['res'][b] = float((100 * res.abs() / g.chuva.clip(lower=1)).median())
            gb = g.groupby('id')
            x['vies_et'][b] = float((100 * (gb[f'ET_{b}'].sum() / gb.et_bal.sum() - 1)).abs().median())
            x['fis'][b] = int(((g[f'ET_{b}'] > g.eto + 1e-6) | (g[f'Q_{b}'] < -1e-6) | (g[f'Q_{b}'] > g.chuva + 1e-6)).sum())
            mm['sim'] = mm.m0_total * (mm[f'Q_{b}'] / mm.Q_B0.replace(0, np.nan)).fillna(1.0)
            kb = mm.dropna(subset=['q_obs_mm']).groupby('id').apply(lambda h: TR.kge(h.sim.to_numpy(), h.q_obs_mm.to_numpy()))
            reg = mm.groupby('id').gauge_region.first()
            x['kge'][b] = kb.groupby(reg).median().to_dict()
            x['n'] = kb.groupby(reg).size().to_dict()
            x['kge'][b]['Brasil'] = float(kb.median())
        M[v] = x
    esc, mot = regra(M)
    L = ['# D22, etapa B: fechar o balanço hídrico das bacias (depois das correções aprovadas)', '',
         'ET real = T2 (D14); escoamento = M0 (E3 + R2). Mediana por bacia-ano; KGE mensal contra os rios.', '',
         '| Divisão | Método | |resíduo| anual (% da precipitação) | KGE Brasil | |viés| da ET | Violações físicas |',
         '|---|---|---|---|---|---|']
    for v, x in M.items():
        for b in ('B0', 'B1', 'B2'):
            L.append(f'| {v} | {b} | {x["res"][b]:.1f}% | {x["kge"][b]["Brasil"]:.2f} | {x["vies_et"][b]:.1f}% | {x["fis"][b]} |')
    L += ['', '## Decisão (regra fixada antes)', '',
          (f'**Entra o {esc}.**' if esc else '**Fica o B0** (sem fechamento); o resíduo por região vira aviso no dicionário.'), '']
    for b in ('B1', 'B2'):
        L.append(f'- {b}: ' + ('passou' if not mot[b] else '; '.join(mot[b][:6]) + (' …' if len(mot[b]) > 6 else '')))
    s = os.path.join(T.RAIZ, 'pesquisa', 'resultados_d22')
    os.makedirs(s, exist_ok=True)
    open(os.path.join(s, 'ETAPA_B.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D22B_SINTETICO') != '1':
        main()
