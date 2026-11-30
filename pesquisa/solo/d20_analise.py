# D20 (pesquisa/PROTOCOLO_D20_JANELA_DO_DIA.md, emenda 1): o mesmo "dia" para tudo. Nos dias sorteados de 1961–2026
# (e o dia anterior de cada um), nos 2.000 pixels:
#   J0 = como hoje (o gravado: chuva do BR-DWGD 12–12 até 2025, o resto do ERA5 0–24);
#   J1 = o gravado levado à janela 12–12: acumuladas e umidade × (ERA5 12–12 ÷ ERA5 0–24) (a calibração de cada
#        variável é mantida); temperaturas + (ERA5 12–12 − ERA5 0–24); em 2026 a chuva também vai a 12–12.
# Regra (no Brasil e em todas as regiões): (1) correlação chuva × aumento da umidade 0–5 cm sobe ≥ 0,05; (2) dias de
# escoamento superficial > chuva caem ≥ 80%; (3) médias de cada variável mudam no máximo ±1%; (4) 2026 × pluviômetros
# não cai (avaliado no D21, que escolhe o alinhamento do dia pelos pluviômetros; aqui só relatado).
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d15_analise as A  # noqa: E402  (ler os npz, regiões)

A.GRANDES = os.environ.get('D20_GRANDES') or os.path.join(A.RAIZ, 'grandes', 'd20')
SAIDA = os.environ.get('D20_SAIDA') or os.path.join(A.RAIZ, 'pesquisa', 'resultados_d20')
MULT = {'chuva': 'chuva', 'escsup': 'escsup', 'escsub': 'escsub', 'etreal': 'evap', 'transp': 'transp', 'sm5': 'sm1'}
SOMA = {'tsolo': 'tsolo', 'tfolha': 'tpele'}


def montar():
    sab, j0, j1, jf = A.ler('sab'), A.ler('j0'), A.ler('j1'), A.ler('j1f')
    j0 = j0.rename(columns={c: c + '_0' for c in j0.columns if c not in ('ponto', 'data')})
    j1 = j1.rename(columns={c: c + '_1' for c in j1.columns if c not in ('ponto', 'data')})
    jf = jf.rename(columns={c: c + '_f' for c in jf.columns if c not in ('ponto', 'data')})
    d = sab.merge(j0, on=['ponto', 'data']).merge(j1, on=['ponto', 'data']).merge(jf, on=['ponto', 'data'], how='left')
    g = d.groupby('ponto')
    # [emenda 2] acumuladas: ERA5 12–12 × fator do pixel (Σ gravado ÷ Σ ERA5 0–24), mantém a calibração e a média
    for v, e in (('escsup', 'escsup'), ('escsub', 'escsub'), ('etreal', 'evap'), ('transp', 'transp')):
        k = g[v].transform('sum') / g[f'{e}_0'].transform(lambda x: x.abs().sum()).clip(lower=1e-6)
        d[f'{v}_J1'] = d[f'{e}_1'].abs() * k
    # [emenda 2] estado: o valor no fim da janela (12h UTC de D), na calibração do gravado; J1m = média na janela
    k = d.sm5 / d.sm1_0.clip(lower=1e-3)
    d['sm5_J1'] = d.sm1_f * k
    d['sm5_J1m'] = d.sm1_1 * k
    for v, e in SOMA.items():
        d[f'{v}_J1'] = d[v] + (d[f'{e}_f'] - d[f'{e}_0'])
    # chuva: até 2025 já é 12–12 (BR-DWGD); em 2026 vai a 12–12 pelo fator do pixel
    k = g.chuva.transform('sum') / g.chuva_0.transform('sum').clip(lower=1e-6)
    d['chuva_J1'] = np.where(d.data.dt.year == 2026, d.chuva_1 * k, d.chuva)
    for v in list(MULT) + list(SOMA):
        d[f'{v}_J0'] = d[v]
    d['chuva_J1m'] = d.chuva_J1
    return d.merge(A.regioes(), on='ponto')


def medidas(d):
    d = d.sort_values(['ponto', 'data'])
    ant = d.groupby('ponto').data.shift(1)
    seg = (d.data - ant).dt.days.eq(1)
    L = []
    for reg, g in list(d.groupby('regiao')) + [('Brasil', d)]:
        r = {'regiao': reg}
        for J in ('J0', 'J1', 'J1m'):
            dsm = g[f'sm5_{J}'] - g.groupby('ponto')[f'sm5_{J}'].shift(1)
            ok = seg.loc[g.index] & dsm.notna() & g[f'chuva_{J}'].notna()
            r[f'corr_chuva_dsm_{J}'] = np.corrcoef(g.loc[ok, f'chuva_{J}'], dsm[ok])[0, 1] if ok.sum() > 30 else np.nan
            if J == 'J1m':
                continue
            r[f'esc_maior_chuva_{J}_pct'] = 100 * (g[f'escsup_{J}'] > g[f'chuva_{J}'] + 0.1).mean()
            r[f'corr_chuva_esc_{J}'] = g[f'chuva_{J}'].corr(g[f'escsup_{J}'])
        for v in ('etreal', 'transp', 'escsup', 'escsub', 'sm5'):
            r[f'media_{v}_rel'] = g[f'{v}_J1'].mean() / g[f'{v}_J0'].mean() - 1
        for v in ('tsolo', 'tfolha'):
            r[f'media_{v}_dif'] = g[f'{v}_J1'].mean() - g[f'{v}_J0'].mean()
        r['pixel_dias'] = len(g)
        L.append(r)
    return pd.DataFrame(L)


def main():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(A.RAIZ, 'pesquisa', 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = A.GRANDES
        d17_pixels.restaurar()
    os.makedirs(SAIDA, exist_ok=True)
    d = montar()
    M = medidas(d)
    M.round(4).to_csv(os.path.join(SAIDA, 'medidas.csv'), index=False)
    P = []
    for dc, g in d.groupby(d.data.dt.year // 10 * 10):
        m = medidas(g)
        m['decada'] = f'{dc}s'
        P.append(m[m.regiao == 'Brasil'])
    pd.concat(P).round(4).to_csv(os.path.join(SAIDA, 'medidas_por_decada.csv'), index=False)
    c1 = (M.corr_chuva_dsm_J1 - M.corr_chuva_dsm_J0 >= 0.05).all()
    c2 = ((M.esc_maior_chuva_J0_pct == 0) | (M.esc_maior_chuva_J1_pct <= 0.2 * M.esc_maior_chuva_J0_pct)).all()
    c3 = (M[[c for c in M.columns if c.endswith('_rel')]].abs() <= 0.01).all().all()
    b = M[M.regiao == 'Brasil'].iloc[0]
    dec = '**O J1 (tudo na janela 12–12 UTC) é adotado.**' if c1 and c2 and c3 else \
        '**Fica o J0 (como hoje)**: o J1 não cumpriu todas as condições.'
    sim = lambda x: '✅' if x else '❌'  # noqa: E731
    L = ['# D20: o mesmo "dia" para todas as variáveis (resultado)', '',
         f'{len(d):,} pixel-dias sorteados de 1961 a 2026 (2.000 pixels). J0 = como hoje; J1 = tudo na janela da chuva (12–12 UTC).', '',
         '| Região | Corr. chuva × aumento da umidade J0 → J1 | Escoamento > chuva (%) J0 → J1 | Corr. chuva × escoamento J0 → J1 |',
         '|---|---|---|---|']
    for r in M.itertuples():
        L.append(f'| {r.regiao} | {r.corr_chuva_dsm_J0:.2f} → {r.corr_chuva_dsm_J1:.2f} (média na janela: {r.corr_chuva_dsm_J1m:.2f}) | {r.esc_maior_chuva_J0_pct:.1f} → '
                 f'{r.esc_maior_chuva_J1_pct:.1f} | {r.corr_chuva_esc_J0:.2f} → {r.corr_chuva_esc_J1:.2f} |')
    L += ['', 'Mudança das médias (Brasil, J1 ÷ J0 − 1): ' + ', '.join(
        f'{v} {100 * b[f"media_{v}_rel"]:+.2f}%' for v in ('etreal', 'transp', 'escsup', 'escsub', 'sm5')) +
        f'; temperatura do solo {b.media_tsolo_dif:+.2f} °C, da folha {b.media_tfolha_dif:+.2f} °C.', '',
        '| Condição | Cumpre |', '|---|---|',
        f'| 1. correlação chuva × aumento da umidade sobe ≥ 0,05 em todas as regiões | {sim(c1)} |',
        f'| 2. escoamento > chuva cai ≥ 80% em todas as regiões | {sim(c2)} |',
        f'| 3. médias mudam no máximo ±1% | {sim(c3)} |',
        '| 4. 2026 × pluviômetros não cai | avaliado no D21 (alinhamento do dia pelos pluviômetros) |', '',
        '## Decisão (regra fixada antes)', '', dec, '',
        'Observação: com o E3 aprovado no D9, o escoamento superficial do dia passa a ser chuva × k3, que já está na janela '
        'da chuva; a condição 2 mede o escoamento gravado hoje (ERA5). Por década: `medidas_por_decada.csv`.']
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
