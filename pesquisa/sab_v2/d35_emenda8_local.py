# EMENDA 8 DO D35, ITENS P8 E B8 (sem Earth Engine; regras fixadas antes em pesquisa/PROTOCOLO_D35_EVIDENCIAS.md).
# Pedido do responsável (04/12/2026, 10h43): "Preciso que análise todos as outras variações que pioraram também".
#   P8: precipitação diária da V1.8 (Pλ, Pa, Pt) nas convencionais do D25, NE, CO e Sul.
#   B8: escoamento da V1.8 (Br, Bλ) nas 240 bacias de 2026, totais do período.
# Saída: pesquisa/resultados_sab_v2/E8_LOCAL.md e E8_*.csv. Nada é gravado.
#     python pesquisa/sab_v2/d35_emenda8_local.py        (E8_SINTETICO=1: só os testes sintéticos)
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
sys.path.insert(0, PESQ)
sys.path.insert(0, os.path.join(PESQ, 'cascata'))
import d35_sab_v2 as D  # noqa: E402
import d35_emenda6_local as E6  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
BRT = timezone(timedelta(hours=-3))
REG_P = ['Nordeste', 'Centro-Oeste', 'Sul']


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


def candidatos_p(c):
    """c: codigo, data (datetime), V17, V18S (diário). Devolve c com Plam, Pa, Pt."""
    c = c.copy()
    c['mes'] = c.data.dt.month
    r = np.where(c.V17 > 0, c.V18S / c.V17.where(c.V17 > 0, 1), 1.0)
    c['Plam'] = c.V17 * np.sqrt(r)
    g = c.groupby(['codigo', 'mes'])
    dm = g.V18S.transform('sum') - g.V17.transform('sum')
    nw = (c.V17 >= 1).groupby([c.codigo, c.mes]).transform('sum')
    c['Pa'] = np.where(nw > 0, np.where(c.V17 >= 1, (c.V17 + dm / nw.where(nw > 0, 1)).clip(lower=0), c.V17), c.V18S)
    s10 = c.V17.where(c.V17 >= 10, 0).groupby([c.codigo, c.mes]).transform('sum')
    rest = g.V17.transform('sum') - s10
    alvo = g.V18S.transform('sum')
    f = np.where(s10 > 0, (alvo - rest) / s10.where(s10 > 0, 1), 1.0)
    f = np.clip(f, 0, None)
    c['Pt'] = np.where(s10 > 0, np.where(c.V17 >= 10, c.V17 * f, c.V17), c.V18S)
    return c


def metr_p(x, col):
    rows = []
    for k, h in x.groupby('codigo'):
        h = h.dropna(subset=['estacao', col])
        if len(h) < 60:
            continue
        o, s = h.estacao.to_numpy(), h[col].to_numpy()
        m = h.groupby('mes')[['estacao', col]].sum()
        m = m[m.estacao > 0]
        rows.append({'codigo': k, 'mae': float(np.abs(s - o).mean()),
                     'nse': float(1 - ((s - o) ** 2).sum() / ((o - o.mean()) ** 2).sum()) if o.std() > 0 else np.nan,
                     'vies': float(100 * abs(m[col].sum() / m.estacao.sum() - 1)) if len(m) else np.nan})
    return pd.DataFrame(rows).set_index('codigo')


def parte_p():
    d = pd.read_csv(os.path.join(PESQ, 'resultados_d25', 'estacao_dia.csv.gz'), parse_dates=['data'])
    c = d[(d.variavel == 'chuva') & d.regiao.isin(REG_P)].copy()
    c = candidatos_p(c)
    est = c.drop_duplicates('codigo').sort_values('codigo')[['codigo', 'regiao']]
    esc = dict(zip(est.codigo, E6.dividir(est.regiao.to_numpy())))
    c['esc'] = c.codigo.map(esc)
    L = ['## P8. Precipitação diária da V1.8 (convencionais do D25, 2026; Nordeste, Centro-Oeste, Sul)', '',
         '| Candidato | Metade | MAE diário V18S → cand. (mm/dia) | NSE diário | \\|viés\\| mensal | Veredito D35 (MAE) | Passa? |',
         '|---|---|---|---|---|---|---|']
    res, quad = {}, []
    for metade, sel in (('escolha', c.esc), ('conferência', ~c.esc)):
        x = c[sel]
        b0 = metr_p(x, 'V18S')
        b17 = metr_p(x, 'V17')
        L.append(f'| V1.7 (leitura) | {metade} | {b0.mae.median():.2f} → {b17.mae.median():.2f} | {b0.nse.median():.2f} → '
                 f'{b17.nse.median():.2f} | {b0.vies.median():.1f}% → {b17.vies.median():.1f}% | — | — |')
        for k in ('Plam', 'Pa', 'Pt'):
            bk = metr_p(x, k)
            w = b0.join(bk, lsuffix='_a', rsuffix='_d', how='inner').join(est.set_index('codigo'))
            w['clima'] = 'todos'
            q = D.quadro(w.reset_index(), [('MAE mm/dia', 'mae_a', 'mae_d', 0.1, True), ('NSE', 'nse_a', 'nse_d', 0.05, False),
                                           ('|viés| %', 'vies_a', 'vies_d', 3.0, True)], ['regiao'])
            a, vetos, _, txt = D.veredito(q, 'MAE mm/dia')
            ok = bool(a and not len(vetos))
            res.setdefault(k, {})[metade] = (ok, float(bk.mae.median()))
            q.assign(teste=k, metade=metade).to_csv(os.path.join(SAIDA, f'E8_P_{k}_{metade[:4]}.csv'), index=False)
            quad.append((k, metade, txt, q))
            L.append(f'| {k} | {metade} | {b0.mae.median():.2f} → {bk.mae.median():.2f} | {b0.nse.median():.2f} → '
                     f'{bk.nse.median():.2f} | {b0.vies.median():.1f}% → {bk.vies.median():.1f}% | {txt} | {"sim" if ok else "não"} |')
    ordem = ('Plam', 'Pa', 'Pt')
    passam = [(res[k]['conferência'][1], k) for k in ordem if res[k]['escolha'][0] and res[k]['conferência'][0]]
    if passam:
        mel = min(passam)[0]
        dec = f'**Entra o {next(k for k in ordem if k in [x for _, x in passam] and res[k]["conferência"][1] <= mel + 0.02)}** (para a V1.9).'
    else:
        dec = '**Nenhum candidato passa nas duas metades: fica a V1.8.**'
    L += ['', f'**Decisão P8 (regra fixada antes; Plam = Pλ):** {dec}', '']
    for k, metade, txt, q in quad:
        if metade == 'conferência':
            L += [f'### {k} (conferência)', '', f'Veredito: {txt}.', ''] + D.tabela_md(q) + ['']
    return L, dec


def parte_b():
    CASC = os.path.join(PESQ, 'resultados_cascata')
    e0 = pd.read_csv(os.path.join(CASC, 'E0', 'estacoes_bacias_esc.csv'))
    v8 = pd.read_csv(os.path.join(CASC, 'V18S', 'estacoes_bacias_esc.csv'))
    b = e0.rename(columns={'s': 's17'}).merge(v8[['id', 's']].rename(columns={'s': 's18'}), on='id')
    meta = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'd33_bacias_2026.csv'))[['id', 'gauge_region', 'regiao_ibge']]
    b = b.merge(meta, on='id', how='left').dropna(subset=['regiao_ibge'])
    b = b[(b.e > 0) & (b.s17 > 0)].sort_values('id').reset_index(drop=True)
    b['esc'] = E6.dividir(b.regiao_ibge.to_numpy())
    b['a17'], b['a18'] = 100 * np.abs(b.s17 / b.e - 1), 100 * np.abs(b.s18 / b.e - 1)
    be = b[b.esc]
    rec = []
    for r, g in be.groupby('gauge_region'):
        if len(g) >= 3 and g.a18.median() - g.a17.median() > 3:
            rec.append((r, len(g), g.a17.median(), g.a18.median()))
    nomes = [r for r, *_ in rec]
    b['aBr'] = np.where(b.gauge_region.isin(nomes), b.a17, b.a18)
    sl = b.s17 * np.sqrt(b.s18 / b.s17)
    b['aBl'] = np.where(b.gauge_region.isin(nomes), 100 * np.abs(sl / b.e - 1), b.a18)
    L = ['## B8. Escoamento da V1.8 (240 bacias de 2026, total do período; metades por região)', '',
         'Regiões hidrográficas que pioram na metade de escolha (|viés| mediano V1.7 → V1.8): '
         + ('; '.join(f'{r} ({n} bacias: {a:.1f}% → {c:.1f}%)' for r, n, a, c in rec) or 'nenhuma') + '.', '']
    bc = b[~b.esc]
    tr = bc[bc.gauge_region.isin(nomes)]
    L += ['| Candidato | Bacias tratadas na conferência | |viés| mediano V18S → cand. (tratadas) | Mudança (IC 95%) | Situação | Brasil: mudança (IC 95%) | Situação Brasil |',
          '|---|---|---|---|---|---|---|']
    ok_c = []
    for k, col in (('Br', 'aBr'), ('Bλ', 'aBl')):
        if not len(tr):
            L.append(f'| {k} | 0 | — | — | — | — | — |')
            continue
        m, lo, hi = D.ic_dif_medianas(tr.a18.values, tr[col].values)
        s = D.julgar(m, lo, hi, 3.0, True, len(tr))
        mb, lb, hb = D.ic_dif_medianas(bc.a18.values, bc[col].values)
        sb = D.julgar(mb, lb, hb, 3.0, True, len(bc))
        L.append(f'| {k} | {len(tr)} | {tr.a18.median():.1f}% → {tr[col].median():.1f}% | {m:+.1f} ({lo:+.1f} a {hi:+.1f}) | {s} | '
                 f'{mb:+.1f} ({lb:+.1f} a {hb:+.1f}) | {sb} |')
        if s == 'melhora' and sb != 'veto':
            ok_c.append((float(tr[col].median()), k))
    b.to_csv(os.path.join(SAIDA, 'E8_B_bacias.csv'), index=False)
    dec = (f'**Entra o {min(ok_c)[1]}** nas regiões {", ".join(nomes)} (para a V1.9).' if ok_c
           else '**Nenhum candidato passa: fica a V1.8.**')
    L += ['', f'**Decisão B8 (regra fixada antes):** {dec}', '',
          'O NSE mensal do Nordeste (−0,30 → −0,60) pede a série mensal das bacias (cache da fila): fica registrado.', '']
    return L, dec


def sintetico():
    dd = pd.date_range('2026-01-01', periods=10)
    c = pd.DataFrame({'codigo': 1, 'data': dd, 'V17': [0, 2, 12, 0, 1, 0, 20, 0, 0, 5.0]})
    c['V18S'] = c.V17 * 1.2
    x = candidatos_p(c)
    assert np.isclose(x.Pa.sum(), x.V18S.sum()) and np.isclose(x.Pt.sum(), x.V18S.sum())
    assert np.allclose(x.Pt[x.V17 < 10], x.V17[x.V17 < 10])
    assert np.allclose(x.Plam, x.V17 * np.sqrt(1.2))
    print('sintético da emenda 8 (Pλ, Pa, Pt): ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('E8_SINTETICO') != '1':
        L = [f'# Emenda 8 do D35: as outras pioras (P8 e B8) ({agora()}, Brasília)', '',
             'Regras fixadas antes de rodar (emenda 8). Sem Earth Engine; nada gravado.', '']
        Lp, dp = parte_p()
        Lb, db = parte_b()
        L += ['## Decisões', '', f'- **P8:** {dp}', f'- **B8:** {db}', ''] + Lp + Lb
        open(os.path.join(SAIDA, 'E8_LOCAL.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        print('\n'.join(L), flush=True)
