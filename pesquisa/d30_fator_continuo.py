# D30, fator contínuo no espaço × fator por região (pedido do responsável em 01/12/2026; regras fixadas ANTES de rodar).
# As correções da V1.8 usam um fator por região do IBGE (administrativa). Aqui o fator vem das estações, contínuo:
#   F0 sem correção | FR fator por região (mediana das razões estação ÷ SAB das estações de treino da região, por mês)
#   | FC fator contínuo (média das razões das estações de treino ponderada pelo inverso do quadrado da distância, até
#   500 km, ≥ 3 estações; senão, o FR)
# Validação cruzada por blocos de 5° × 5°: cada bloco é previsto só com as estações dos outros blocos (as estações do
# teste nunca entram no fator que as corrige). Estações convencionais do INMET em 2026, mensal; precipitação, radiação
# solar e velocidade do vento a 2 m. Usa a extração do D23 (grandes/d23).
# REGRA: o FC substitui o FR (na V1.8 e no SAB_V2) numa variável se a mediana do |viés| mensal por estação no Brasil cair
# ≥ 10% (relativo) sobre o FR e nenhuma região piorar mais de 2 pontos. Também relata o F0 (quanto a correção ajuda).
#     python pesquisa/d30_fator_continuo.py        (D30_SINTETICO=1: só o teste sintético)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
NOME = {'chuva': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m'}
RAIO_KM, BLOCO = 500.0, 5.0


def dist_km(la1, lo1, la2, lo2):
    p = np.pi / 180
    a = np.sin((la2 - la1) * p / 2) ** 2 + np.cos(la1 * p) * np.cos(la2 * p) * np.sin((lo2 - lo1) * p / 2) ** 2
    return 12742 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def mensal(x, v):
    x = x.dropna(subset=[f'{v}_e', f'{v}_s'])          # pareado: só os dias com dado na estação e no SAB
    g = x.groupby(['codigo', x.data.dt.month.rename('mes')])
    n = g.data.count()
    agg = g[[f'{v}_e', f'{v}_s']].sum(min_count=1) if v == 'chuva' else g[[f'{v}_e', f'{v}_s']].mean()
    agg = agg[(n >= (28 if v == 'chuva' else 25)).to_numpy()].reset_index()
    agg['razao'] = agg[f'{v}_e'] / agg[f'{v}_s'].replace(0, np.nan)
    return agg.dropna(subset=['razao'])


def prever(tr, te):
    """Fator FR e FC para as linhas de teste (mesmo mês), só com as estações de treino."""
    fr = tr.groupby(['regiao', 'mes']).razao.median()
    out_r, out_c = [], []
    for r in te.itertuples():
        base = fr.get((r.regiao, r.mes), 1.0)
        t = tr[tr.mes == r.mes]
        d = dist_km(r.lat, r.lon, t.lat.to_numpy(), t.lon.to_numpy())
        ok = d <= RAIO_KM
        if ok.sum() >= 3:
            w = 1 / np.maximum(d[ok], 10) ** 2
            out_c.append(float(np.exp(np.sum(w * np.log(t.razao.to_numpy()[ok].clip(0.2, 5))) / w.sum())))
        else:
            out_c.append(base)
        out_r.append(base)
    return np.array(out_r), np.array(out_c)


def avaliar(m):
    """m: estação-mês com lat, lon, regiao, mes, razao e as colunas *_e, *_s. Validação cruzada por blocos."""
    m = m.assign(bloco=(np.floor(m.lat / BLOCO).astype(int).astype(str) + '_' + np.floor(m.lon / BLOCO).astype(int).astype(str)))
    partes = []
    for b in m.bloco.unique():
        tr, te = m[m.bloco != b], m[m.bloco == b].copy()
        te['FR'], te['FC'] = prever(tr, te)
        partes.append(te)
    t = pd.concat(partes)
    v = [c[:-2] for c in t.columns if c.endswith('_e')][0]
    res = {}
    for f in ('F0', 'FR', 'FC'):
        sim = t[f'{v}_s'] * (1.0 if f == 'F0' else t[f])
        t[f'v_{f}'] = 100 * (sim / t[f'{v}_e'].replace(0, np.nan) - 1)
    g = t.groupby('codigo')
    por_est = pd.DataFrame({f: g[f'v_{f}'].median().abs() for f in ('F0', 'FR', 'FC')}).join(g.regiao.first())
    for reg, h in [('Brasil', por_est)] + list(por_est.groupby('regiao')):
        res[reg] = {f: float(h[f].median()) for f in ('F0', 'FR', 'FC')}
    return res


def decidir(res):
    b = res['Brasil']
    mot = []
    if not b['FC'] <= 0.9 * b['FR']:
        mot.append(f"Brasil {b['FR']:.1f}% → {b['FC']:.1f}% (precisa cair 10%)")
    for r, x in res.items():
        if r != 'Brasil' and x['FC'] > x['FR'] + 2:
            mot.append(f"{r}: {x['FR']:.1f}% → {x['FC']:.1f}%")
    return not mot, mot


def sintetico():
    rng = np.random.default_rng(4)
    L = []
    for k in range(300):
        lat, lon = rng.uniform(-30, 0), rng.uniform(-70, -40)
        verdade = 1 + 0.3 * np.sin(lon / 5)               # fator que varia contínuo, sem respeitar regiões
        reg = 'A' if lon < -55 else 'B'
        for mes in range(1, 4):
            s = rng.gamma(2, 50)
            L.append({'codigo': str(k), 'lat': lat, 'lon': lon, 'regiao': reg, 'mes': mes, 'chuva_s': s,
                      'chuva_e': s * verdade * rng.normal(1, 0.05)})
    m = pd.DataFrame(L)
    m['razao'] = m.chuva_e / m.chuva_s
    res = avaliar(m)
    ok, mot = decidir(res)
    assert ok and res['Brasil']['FC'] < min(res['Brasil']['FR'], res['Brasil']['F0']), (res, mot)
    # dias sem dado na estação não podem baixar a razão do mês (erro da 1ª rodada, 01/12)
    datas = pd.date_range('2026-01-01', '2026-01-31')
    zz = pd.DataFrame({'codigo': '1', 'data': datas, 'chuva_s': 5.0, 'chuva_e': 5.0})
    zz.loc[[0, 1], 'chuva_e'] = np.nan
    r = mensal(zz, 'chuva')
    assert len(r) == 1 and abs(r.razao.iloc[0] - 1) < 1e-9, r
    print(f"✅ teste sintético do D30: ok (|viés| F0 {res['Brasil']['F0']:.1f}% → FR {res['Brasil']['FR']:.1f}% → "
          f"FC {res['Brasil']['FC']:.1f}%)", flush=True)


def main():
    import d23_validacao_diaria as D
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = D.GRANDES
        d17_pixels.restaurar()
    meta, est = D.estacoes_diario()
    sab = D.sab_diario()
    meta = meta.assign(codigo=meta.codigo.astype(str))
    est['codigo'] = est.codigo.astype(str)
    x = est[est.data.dt.year == 2026].merge(sab[sab.data.dt.year == 2026], on=['codigo', 'data'], suffixes=('_e', '_s'))
    L = ['# D30: fator contínuo no espaço × fator por região (validação cruzada por blocos de 5°, estações do INMET, 2026)', '',
         'Cada célula: mediana do |viés| mensal por estação (%), cada bloco corrigido só com as estações dos outros blocos.', '']
    decisoes = []
    for v in NOME:
        if f'{v}_s' not in x.columns:
            continue
        m = mensal(x[['codigo', 'data', f'{v}_e', f'{v}_s']], v).merge(meta[['codigo', 'lat', 'lon', 'regiao']], on='codigo')
        res = avaliar(m)
        ok, mot = decidir(res)
        decisoes.append((v, ok, mot))
        L += [f'## {NOME[v].capitalize()}', '', '| Região | Sem correção (F0) | Por região (FR) | Contínuo (FC) |', '|---|---|---|---|']
        for r, z in res.items():
            L.append(f"| {r} | {z['F0']:.1f}% | {z['FR']:.1f}% | {z['FC']:.1f}% |")
        L.append('')
    L += ['## Decisão (regra fixada antes)', '']
    for v, ok, mot in decisoes:
        L.append(f'- {NOME[v]}: ' + ('**o fator contínuo substitui o fator por região.**' if ok else '**fica o fator por região** (' + '; '.join(mot) + ').'))
    s = os.path.join(AQUI, 'resultados_d30')
    os.makedirs(s, exist_ok=True)
    open(os.path.join(s, 'CONTINUO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D30_SINTETICO') != '1':
        main()
