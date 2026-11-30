# Protocolo D9-B, Etapa A (../PROTOCOLO_D9B_SATURACAO.md): o k do E3 em solo encharcado × seco, nos 2.000 pixels.
# Não fala com o Earth Engine. Entrada: pesquisa/resultados_d9b/anos/ e pontos.json. Saída: RESULTADOS_A.md.
#     python pesquisa/escoamento/d9b_analise.py
import glob
import json
import os
import sys
import unicodedata

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d9b')
REGIOES = {'Norte': ['Acre', 'Amapá', 'Amazonas', 'Pará', 'Rondônia', 'Roraima', 'Tocantins'],
           'Nordeste': ['Alagoas', 'Bahia', 'Ceará', 'Maranhão', 'Paraíba', 'Pernambuco', 'Piauí', 'Rio Grande do Norte',
                        'Sergipe'],
           'Centro-Oeste': ['Distrito Federal', 'Goiás', 'Mato Grosso', 'Mato Grosso do Sul'],
           'Sudeste': ['Espírito Santo', 'Minas Gerais', 'Rio de Janeiro', 'São Paulo'],
           'Sul': ['Paraná', 'Rio Grande do Sul', 'Santa Catarina']}
sa = lambda t: ''.join(c for c in unicodedata.normalize('NFD', str(t)) if unicodedata.category(c) != 'Mn').lower().strip()
REG = {sa(e): r for r, es in REGIOES.items() for e in es}
LIMIARES = (0.6, 0.8, 0.99)


def preparar(d, pts):
    d = d.merge(pts, on='ponto', how='left')
    d['regiao'] = d.uf.map(lambda u: REG.get(sa(u), 'sem estado'))
    d = d.sort_values(['ponto', 'ano', 'mes']).reset_index(drop=True)
    d['k3'] = (d.S0 / d.TP.clip(lower=1)).clip(0, 1)
    d['k2'] = (d.SRO / d.TP.clip(lower=1)).clip(0, 1)
    d['P_ant'] = d.groupby('ponto').P.shift(1) + d.groupby('ponto').P.shift(2)
    d['pP'] = d.groupby(['ponto', 'mes']).P.rank(pct=True)
    d['pA'] = d.groupby(['ponto', 'mes']).P_ant.rank(pct=True)
    d['solo'] = d.SM / d.groupby('ponto').SM.transform(lambda x: x.quantile(0.99))
    d['encharcado'] = ((d.pP >= 0.67) & (d.pA >= 0.67)) | (d.solo >= 0.95)
    d['seco_normal'] = (d.pP <= 0.67) & (d.pA <= 0.67) & (d.solo < 0.95)
    d['classe'] = np.select([d.encharcado, d.seco_normal], ['encharcado', 'seco ou normal'], 'intermediário')
    d['decada'] = (d.ano // 10 * 10).astype(str) + 's'
    return d[(d.P > 5) & d.TP.notna() & d.S0.notna()]


def freq(g):
    return ' | '.join(f'{100 * (g.k3 >= x).mean():.2f}%' for x in LIMIARES)


def main():
    arqs = sorted(glob.glob(os.path.join(SAIDA, 'anos', '*.csv.gz')))
    if len(arqs) < 66:
        print(f'Só {len(arqs)} de 66 anos prontos; rode antes o d9b_extrair.py.')
        raise SystemExit(1)
    pts = pd.DataFrame(json.load(open(os.path.join(SAIDA, 'pontos.json'))))
    d = preparar(pd.concat(pd.read_csv(a) for a in arqs), pts)
    alto = d[d.k3 >= 0.8]
    f_ench = alto.encharcado.mean() if len(alto) else np.nan
    f_seco = alto.seco_normal.mean() if len(alto) else np.nan
    L = ['# Protocolo D9-B, Etapa A: o k do E3 em solo encharcado × seco (2.000 pixels, 1961–10/2026)', '',
         'Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_D9B_SATURACAO.md`. Pixel-meses com chuva > 5 mm. '
         'k3 = coeficiente de escoamento superficial do E3; k2 = o do próprio ERA5-Land. Encharcado = (chuva do mês ≥ p67 '
         'e chuva dos 2 meses anteriores ≥ p67) ou umidade 0–100 cm ≥ 95% do máximo do pixel.', '',
         f'Pixel-meses analisados: {len(d):,}'.replace(',', '.'), '',
         '## 1. Com que frequência o k3 é alto, por classe de umidade', '',
         '| Classe | Pixel-meses | k3 mediano | k2 (ERA5) mediano | k3 ≥ 0,6 | k3 ≥ 0,8 | k3 ≥ 0,99 |', '|---|---|---|---|---|---|---|']
    for c, g in d.groupby('classe'):
        L.append(f'| {c} | {len(g):,} | {g.k3.median():.2f} | {g.k2.median():.2f} | {freq(g)} |'.replace(',', '.'))
    L += ['', '## 2. Por região (todas as classes) e no encharcado', '',
          '| Região | k3 ≥ 0,6 | k3 ≥ 0,8 | k3 ≥ 0,99 | k3 ≥ 0,8 no encharcado | k3 ≥ 0,8 no seco/normal |', '|---|---|---|---|---|---|']
    for r, g in d.groupby('regiao'):
        e, s = g[g.encharcado], g[g.seco_normal]
        L.append(f'| {r} | {freq(g)} | {100 * (e.k3 >= 0.8).mean():.2f}% | {100 * (s.k3 >= 0.8).mean():.2f}% |')
    L += ['', '## 3. Por década', '', '| Década | k3 ≥ 0,6 | k3 ≥ 0,8 | k3 ≥ 0,99 |', '|---|---|---|---|']
    for dec, g in d.groupby('decada'):
        L.append(f'| {dec} | {freq(g)} |')
    a26 = d[d.ano == 2026]
    L += ['', '## 4. 2026 (até outubro)', '', '| Mês | Pixel-meses | k3 mediano | k3 ≥ 0,8 | encharcados |', '|---|---|---|---|---|']
    for m, g in a26.groupby('mes'):
        L.append(f'| {m:02d}/2026 | {len(g)} | {g.k3.median():.2f} | {100 * (g.k3 >= 0.8).mean():.1f}% | {100 * g.encharcado.mean():.0f}% |')
    fat = (alto.S0 / alto.SRO.clip(lower=0.1))
    L += ['', '## 5. Os pixel-meses com k3 ≥ 0,8', '',
          f'- quantos: {len(alto):,} ({100 * len(alto) / len(d):.2f}% do total)'.replace(',', '.'),
          f'- em mês encharcado: **{100 * f_ench:.1f}%**; em mês seco ou normal: **{100 * f_seco:.1f}%**; o resto intermediário',
          f'- escoamento entregue ÷ escoamento do ERA5 nesses meses (o fator): mediana {fat.median():.1f} (5% a 95%: '
          f'{fat.quantile(.05):.1f} a {fat.quantile(.95):.1f})',
          f'- k2 (o próprio ERA5) nesses meses: mediana {alto.k2.median():.2f}']
    L += ['', '## Decisão (regra fixada antes)', '']
    if len(alto) == 0 or f_ench >= 0.80:
        L.append(f'**O E3 fica como está**: {100 * f_ench:.0f}% dos k3 ≥ 0,8 estão em mês encharcado (≥ 80%). A '
                 'saturação explica o k alto, como mostram os rios.')
    elif f_seco > 0.20:
        L.append(f'**Indicado o E3L** (limite só fora do encharcado): {100 * f_seco:.0f}% dos k3 ≥ 0,8 estão em mês seco '
                 'ou normal (> 20%). O E3L vai à régua dos rios (Etapa B) antes de valer.')
    else:
        L.append(f'Entre as duas faixas da regra ({100 * f_ench:.0f}% encharcado, {100 * f_seco:.0f}% seco/normal): '
                 '**o E3 fica**, e o caso vai ao responsável com estes números.')
    with open(os.path.join(SAIDA, 'RESULTADOS_A.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sys.exit(main())
