# D33, contraprovas do veto do Parnaíba ao M2 (pedido do responsável em 01/12/2026; leitura fixada ANTES de rodar).
# No D12 V4 (vazão da ANA 2019–2025), o M2 sobe o KGE mediano do Brasil (0,45 → 0,67), mas o |viés| mediano do Parnaíba
# vai de 16% para 30% (+14 pontos; a regra veta acima de +10 em região com ≥ 5 bacias). O D29 mostrou que, com 9 bacias,
# essa piora está dentro do acaso (IC 95% de −9 a +34 pontos). Contraprovas:
#   A. tirar 1 bacia e 2 bacias de cada vez: o veto (diferença > 10 pontos) continua em todas as combinações?
#   B. regiões parecidas (semiárido e vizinhas: oeste e leste do Nordeste atlântico, São Francisco, Tocantins-Araguaia):
#      o M2 também piora o |viés| nelas? (IC 95% por bootstrap das bacias)
#   C. poder: quantas bacias seriam precisas para separar 10 pontos do acaso (α = 5%, poder de 80%, pareado)?
#   D. 2026 (ano novo, nunca visto): SAB de jan–out de 2026 nas bacias (Earth Engine, só leitura) e vazão da ANA de 2026;
#      M2 treinado como no V4 (até 2018). Bacias com ≥ 6 meses de vazão.
#   (E. mais bacias de vazão no Parnaíba, fora do CAMELS-BR, fica para depois: precisa do contorno e dos atributos de
#      cada bacia nova.)
# LEITURA (fixada antes): o veto se CONFIRMA se (A) a diferença continuar > 10 pontos em todas as retiradas de 1 bacia
# E (D) em 2026 o Parnaíba (≥ 5 bacias) também piorar > 10 pontos; NÃO SE SUSTENTA se as duas falharem; senão,
# inconclusivo. Em qualquer caso, o caso volta ao responsável (o D33 não muda decisão sozinho).
#     python pesquisa/escoamento/d33_parnaiba.py        (D33_SINTETICO=1: só o teste sintético)
import calendar
import itertools
import os
import re
import sys
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
R12 = os.path.join(RAIZ, 'pesquisa', 'resultados_d12')
GRANDES = os.path.join(RAIZ, 'grandes', 'd33')
VIZINHAS = ['parnaiba', 'western_ne_atlantic', 'eastern_ne_atlantic', 'sao_francisco', 'tocantins-araguaia']
RNG = np.random.default_rng(20261201)


def dif(g):
    """mediana do |viés| do M2 − a do M0 (pontos)."""
    return float(g.vies_M2.abs().median() - g.vies_M0.abs().median())


def retiradas(g, k):
    return [dif(g.drop(g.index[list(c)])) for c in itertools.combinations(range(len(g)), k)]


def ic(g, n=2000):
    v = [dif(g.iloc[RNG.integers(0, len(g), len(g))]) for _ in range(n)]
    return np.percentile(v, [2.5, 97.5])


def bacias_precisas(g, delta=10.0):
    d = (g.vies_M2.abs() - g.vies_M0.abs()).to_numpy()
    sd = d.std(ddof=1)
    return int(np.ceil(((1.96 + 0.8416) * sd / delta) ** 2)), float(sd)


# ---------------------------------------------------------------- 2026
def baixar(url, tent=4):
    import time
    for t in range(tent):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return ''


def vazao_2026(cod, area_km2):
    s = baixar(f'{API}/HidroSerieHistorica?codEstacao={cod}&dataInicio=01/01/2026&dataFim=30/11/2026&tipoDados=3'
               '&nivelConsistencia=')
    melhor = {}
    for x in re.findall(r'<SerieHistorica[^>]*>(.*?)</SerieHistorica>', s, re.S):
        dh = re.search(r'<DataHora>(\d{4})-(\d{2})', x)
        md = re.search(r'<Media>([^<]+)</Media>', x)
        nc = re.search(r'<NivelConsistencia>(\d)</NivelConsistencia>', x)
        if not (dh and md):
            continue
        a, m, niv = int(dh.group(1)), int(dh.group(2)), int(nc.group(1)) if nc else 1
        if a == 2026 and ((a, m) not in melhor or niv > melhor[(a, m)][0]):
            melhor[(a, m)] = (niv, float(md.group(1)))
    return [{'id': cod, 'ano': a, 'mes': m, 'q26_mm': q * calendar.monthrange(a, m)[1] * 86400 / (area_km2 * 1e6) * 1000}
            for (a, m), (niv, q) in melhor.items() if q >= 0 and area_km2 > 0]


def parte_2026():
    import d12_extrair as E
    import d12_tabela as T
    import d12_treino as TR
    os.makedirs(GRANDES, exist_ok=True)
    arq = os.path.join(GRANDES, '2026.csv.gz')
    if not os.path.exists(arq):
        feats = E.bacias()
        pd.concat([E.extrair(2026, m, feats) for m in range(1, 11)]).round(4).to_csv(arq, index=False)
        print('   SAB de 2026 nas bacias: pronto', flush=True)
    tmp = tempfile.mkdtemp()                                   # a tabela do D12 + 2026, sem mexer na pasta do D12
    os.makedirs(os.path.join(tmp, 'mensal'))
    for f in os.listdir(os.path.join(R12, 'mensal')):
        os.symlink(os.path.join(R12, 'mensal', f), os.path.join(tmp, 'mensal', f))
    os.symlink(arq, os.path.join(tmp, 'mensal', '2026.csv.gz'))
    for f in ('estaticos.csv', 'uso_terra.csv.gz'):
        os.symlink(os.path.join(R12, f), os.path.join(tmp, f))
    T.R12 = tmp
    d = T.montar()
    X = T.entradas(d, 'nucleo')
    com = d[d.alvo.notna() & (d.ano <= 2018)]
    mod = TR.m2().fit(com[X].to_numpy(float), com.alvo.to_numpy())
    b = pd.read_csv(os.path.join(T.CAM, 'bacias.csv'))
    alvo = b[b.avaliacao == 1]
    arq_q = os.path.join(GRANDES, 'vazao_2026.csv')
    if not os.path.exists(arq_q):
        with ThreadPoolExecutor(3) as ex:
            res = list(ex.map(lambda r: vazao_2026(int(r.gauge_id), float(r.area_gsim)), alvo.itertuples()))
        pd.DataFrame([x for L in res for x in L], columns=['id', 'ano', 'mes', 'q26_mm']).to_csv(arq_q, index=False)
    q = pd.read_csv(arq_q)
    te = d[(d.ano == 2026) & (d.avaliacao == 1) & (d.m0_total > 0)].merge(q, on=['id', 'ano', 'mes'])
    te['sim_M0'] = te.m0_total
    te['sim_M2'] = np.minimum(te.m0_total * np.exp(np.clip(mod.predict(te[X].to_numpy(float)), -T.LIM, T.LIM)),
                              te.chuva.clip(lower=0))
    L = []
    for i, g in te.groupby('id'):
        if len(g) >= 6:
            o = g.q26_mm.sum()
            L.append({'id': i, 'gauge_region': g.gauge_region.iloc[0], 'regiao_ibge': g.regiao_ibge.iloc[0], 'meses': len(g),
                      **{f'vies_{k}': 100 * (g[f'sim_{k}'].sum() / max(o, 1e-9) - 1) for k in ('M0', 'M2')}})
    return pd.DataFrame(L), q.id.nunique()


def sintetico():
    rng = np.random.default_rng(3)
    g = pd.DataFrame({'vies_M0': rng.normal(15, 5, 9), 'vies_M2': rng.normal(15, 5, 9)})
    g.loc[0, 'vies_M2'] = 200                              # uma bacia só puxa a piora
    r1 = retiradas(g, 1)
    assert min(r1) < 10 < max(r1) or max(r1) < 10, r1     # tirando a bacia 0, a piora some
    n, sd = bacias_precisas(pd.DataFrame({'vies_M0': np.full(400, 100.0), 'vies_M2': 100 + rng.normal(0, 20, 400)}))
    assert 20 <= n <= 60, (n, sd)                          # ((1,96 + 0,84) × 20 ÷ 10)² ≈ 31
    print('✅ teste sintético do D33: ok (retiradas, poder)', flush=True)


def main():
    b = pd.read_csv(os.path.join(R12, 'v4_bacias.csv'))
    par = b[b.gauge_region == 'parnaiba'].reset_index(drop=True)
    L = ['# D33: contraprovas do veto do Parnaíba ao M2 (D12)', '',
         f'Parnaíba no V4 (2019–2025): {len(par)} bacias; |viés| mediano M0 {par.vies_M0.abs().median():.1f}% → M2 '
         f'{par.vies_M2.abs().median():.1f}% (diferença {dif(par):+.1f} pontos; o veto é acima de +10).', '']
    r1, r2 = retiradas(par, 1), retiradas(par, 2)
    L += ['## A. Tirando bacias', '',
          f'- Tirando 1 bacia ({len(r1)} combinações): a diferença fica entre {min(r1):+.1f} e {max(r1):+.1f} pontos; '
          f'acima de 10 em {sum(x > 10 for x in r1)} de {len(r1)}.',
          f'- Tirando 2 bacias ({len(r2)} combinações): entre {min(r2):+.1f} e {max(r2):+.1f}; acima de 10 em '
          f'{sum(x > 10 for x in r2)} de {len(r2)}.', '',
          '| Bacia | |viés| M0 | |viés| M2 | Diferença sem ela |', '|---|---|---|---|']
    for k, r in par.iterrows():
        L.append(f'| {r.id} | {abs(r.vies_M0):.1f}% | {abs(r.vies_M2):.1f}% | {r1[k]:+.1f} |')
    L += ['', '## B. Regiões parecidas (V4, 2019–2025)', '',
          '| Região | Bacias | |viés| M0 | |viés| M2 | Diferença | IC 95% | KGE M0 → M2 |', '|---|---|---|---|---|---|---|']
    for reg in VIZINHAS:
        g = b[b.gauge_region == reg]
        if len(g) >= 3:
            lo, hi = ic(g)
            L.append(f'| {reg} | {len(g)} | {g.vies_M0.abs().median():.1f}% | {g.vies_M2.abs().median():.1f}% | {dif(g):+.1f} | '
                     f'{lo:+.1f} a {hi:+.1f} | {g.kge_M0.median():.2f} → {g.kge_M2.median():.2f} |')
    semi = b[b.gauge_region.isin(VIZINHAS[:4])]
    lo, hi = ic(semi)
    L.append(f'| semiárido junto (4 primeiras) | {len(semi)} | {semi.vies_M0.abs().median():.1f}% | '
             f'{semi.vies_M2.abs().median():.1f}% | {dif(semi):+.1f} | {lo:+.1f} a {hi:+.1f} | '
             f'{semi.kge_M0.median():.2f} → {semi.kge_M2.median():.2f} |')
    n, sd = bacias_precisas(par)
    L += ['', '## C. Poder', '', f'Desvio da diferença por bacia no Parnaíba: {sd:.1f} pontos. Para separar 10 pontos do acaso '
          f'(α = 5%, poder de 80%), seriam precisas ~{n} bacias (há {len(par)}).', '']
    L += ['## D. 2026 (ano nunca visto)', '']
    ok_d = None
    try:
        b26, n_q = parte_2026()
        L.append(f'Vazão da ANA de 2026: {n_q} postos com algum mês; {len(b26)} bacias com ≥ 6 meses.')
        if len(b26):
            L += ['', '| Lugar | Bacias | |viés| M0 | |viés| M2 | Diferença |', '|---|---|---|---|---|']
            for lugar, g in [('Brasil', b26)] + list(b26.groupby('gauge_region')):
                L.append(f'| {lugar} | {len(g)} | {g.vies_M0.abs().median():.1f}% | {g.vies_M2.abs().median():.1f}% | {dif(g):+.1f} |')
            p26 = b26[b26.gauge_region == 'parnaiba']
            ok_d = (dif(p26) > 10) if len(p26) >= 5 else None
            b26.round(3).to_csv(os.path.join(R12, 'd33_bacias_2026.csv'), index=False)
    except Exception as e:  # noqa: BLE001
        L.append(f'Não deu para montar 2026: {str(e)[:200]}')
    ok_a = all(x > 10 for x in r1)
    if ok_a and ok_d:
        ver = '**O veto se confirma** (continua sem qualquer bacia e também em 2026).'
    elif not ok_a and ok_d is False:
        ver = '**O veto não se sustenta** (some ao tirar uma bacia e não aparece em 2026).'
    else:
        ver = ('**Inconclusivo**: ' + ('o veto resiste a tirar bacias' if ok_a else 'o veto some ao tirar alguma bacia')
               + '; em 2026 ' + ('também piora' if ok_d else 'não piora' if ok_d is False else 'não há ≥ 5 bacias do Parnaíba')
               + '.')
    L += ['', '## Leitura (fixada antes)', '', ver, 'O caso volta ao responsável; o D33 não muda a decisão do D12 sozinho.', '',
          'E (mais bacias no Parnaíba fora do CAMELS-BR) fica para depois: precisa do contorno e dos atributos de cada bacia nova.']
    open(os.path.join(R12, 'D33_PARNAIBA.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D33_SINTETICO') != '1':
        main()
