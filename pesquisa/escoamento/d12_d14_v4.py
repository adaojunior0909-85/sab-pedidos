# D12 emenda 7 e D14 emenda 2 (30/11/2026, autorizadas pelo responsável; regras fixadas ANTES de baixar a vazão de
# 2019–2025): teste V4 do M2 (escoamento) e do T2 (ET real) em dados nunca vistos, a vazão mensal da ANA de 2019–2025
# nos postos do CAMELS-BR. Treino com tudo do CAMELS (1961–2018), uso real (todas as regiões no treino).
# Saídas: pesquisa/resultados_d12/V4.md e pesquisa/resultados_d14/V4.md; vazão em pesquisa/dados/camels_d12/
# vazao_ana_2019_2025.csv.gz. Só leitura (serviço público da ANA; não usa o Earth Engine).
#     python pesquisa/escoamento/d12_d14_v4.py          (D12V4_SINTETICO=1: só o teste sintético das regras)
import calendar
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
MIN_MESES = 36


# ---------------------------------------------------------------- regras (fixadas nas emendas)
def regra_d12(b):
    """b: uma linha por bacia: id, gauge_region, regiao_ibge, kge_M0, kge_M2, vies_M0, vies_M2 (%)."""
    ok, motivos = True, []
    k0, k2 = b.kge_M0.median(), b.kge_M2.median()
    if k2 < k0 + 0.05:
        ok = False
        motivos.append(f'KGE do Brasil subiu só {k2 - k0:+.2f} (precisa de +0,05)')
    for q in ('gauge_region', 'regiao_ibge'):
        for r, g in b.groupby(q):
            if len(g) >= 5 and g.kge_M2.median() < g.kge_M0.median() - 0.05:
                ok = False
                motivos.append(f'{r}: KGE {g.kge_M0.median():.2f} → {g.kge_M2.median():.2f}')
    if b.vies_M2.abs().median() > b.vies_M0.abs().median():
        ok = False
        motivos.append('|viés| do Brasil piorou')
    for r, g in b.groupby('gauge_region'):
        if len(g) >= 5 and g.vies_M2.abs().median() > g.vies_M0.abs().median() + 10:
            ok = False
            motivos.append(f'{r}: |viés| piorou mais de 10 pontos')
    return ok, motivos


def regra_d14(v):
    """v: uma linha por bacia: id, gauge_region, vies_T0, vies_T2 (%)."""
    ok, motivos = True, []
    a0, a2 = v.vies_T0.abs().median(), v.vies_T2.abs().median()
    if not (a0 - a2 >= 2 and a0 - a2 >= 0.2 * a0):
        ok = False
        motivos.append(f'|viés| do Brasil {a0:.1f}% → {a2:.1f}% (precisa cair ≥ 2 pontos e ≥ 20%)')
    for r, g in v.groupby('gauge_region'):
        if len(g) >= 5 and g.vies_T2.abs().median() > g.vies_T0.abs().median() + 3:
            ok = False
            motivos.append(f'{r}: |viés| piorou mais de 3 pontos')
    return ok, motivos


def sintetico():
    rng = np.random.default_rng(1)
    n = 60
    b = pd.DataFrame({'id': range(n), 'gauge_region': np.repeat(['a', 'b', 'c'], 20),
                      'regiao_ibge': np.repeat(['Sul', 'Norte', 'Sudeste'], 20)})
    b['kge_M0'] = 0.4 + rng.normal(0, 0.05, n)
    b['vies_M0'] = 20 + rng.normal(0, 3, n)
    bom = b.assign(kge_M2=b.kge_M0 + 0.2, vies_M2=b.vies_M0 / 2)
    assert regra_d12(bom)[0], 'o M2 verdadeiro tem de passar'
    igual = b.assign(kge_M2=b.kge_M0, vies_M2=b.vies_M0)
    assert not regra_d12(igual)[0], 'o M2 igual ao M0 não pode passar'
    ruim = bom.copy()
    ruim.loc[ruim.gauge_region == 'b', 'kge_M2'] = ruim.kge_M0 - 0.1
    assert not regra_d12(ruim)[0], 'uma região pior não pode passar'
    v = pd.DataFrame({'id': range(n), 'gauge_region': np.repeat(['a', 'b', 'c'], 20), 'vies_T0': 10 + rng.normal(0, 1, n)})
    assert regra_d14(v.assign(vies_T2=v.vies_T0 / 2))[0]
    assert not regra_d14(v.assign(vies_T2=v.vies_T0 - 1))[0], 'queda de 1 ponto não passa'
    print('✅ teste sintético das regras V4: ok', flush=True)


# ---------------------------------------------------------------- vazão da ANA 2019–2025
def baixar(url, tent=4):
    for t in range(tent):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return ''


def vazao_posto(cod, area_km2):
    s = baixar(f'{API}/HidroSerieHistorica?codEstacao={cod}&dataInicio=01/01/2019&dataFim=31/12/2025&tipoDados=3'
               '&nivelConsistencia=')
    melhor = {}
    for x in re.findall(r'<SerieHistorica[^>]*>(.*?)</SerieHistorica>', s, re.S):
        dh = re.search(r'<DataHora>(\d{4})-(\d{2})', x)
        md = re.search(r'<Media>([^<]+)</Media>', x)
        nc = re.search(r'<NivelConsistencia>(\d)</NivelConsistencia>', x)
        if not (dh and md):
            continue
        a, m, niv = int(dh.group(1)), int(dh.group(2)), int(nc.group(1)) if nc else 1
        if (a, m) not in melhor or niv > melhor[(a, m)][0]:
            melhor[(a, m)] = (niv, float(md.group(1)))
    L = []
    for (a, m), (niv, q) in melhor.items():
        if 2019 <= a <= 2025 and q >= 0 and area_km2 > 0:
            seg = calendar.monthrange(a, m)[1] * 86400
            L.append({'id': cod, 'ano': a, 'mes': m, 'q_v4_mm': q * seg / (area_km2 * 1e6) * 1000, 'nivel': niv})
    return L


def vazao_v4(b):
    import d12_tabela as T
    arq = os.path.join(T.CAM, 'vazao_ana_2019_2025.csv.gz')
    if os.path.exists(arq):
        return pd.read_csv(arq)
    alvo = b[b.avaliacao == 1]
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(lambda r: vazao_posto(int(r.gauge_id), float(r.area_gsim)), alvo.itertuples()))
    v = pd.DataFrame([x for L in res for x in L])
    v.to_csv(arq, index=False)
    print(f'   vazão da ANA: {v.id.nunique()} postos, {len(v)} meses', flush=True)
    return v


# ---------------------------------------------------------------- testes
def tabela(linhas, cab):
    return '\n'.join(['| ' + ' | '.join(cab) + ' |', '|' + '---|' * len(cab)] + ['| ' + ' | '.join(map(str, l)) + ' |' for l in linhas])


def main():
    import d12_tabela as T
    import d12_treino as TR
    import d14_d22 as D
    b = pd.read_csv(os.path.join(T.CAM, 'bacias.csv'))
    v4 = vazao_v4(b)
    d = T.montar()
    X = T.entradas(d, 'nucleo')
    d = d.merge(v4[['id', 'ano', 'mes', 'q_v4_mm']], on=['id', 'ano', 'mes'], how='left')
    # ---- D12 V4
    com = d[d.alvo.notna() & (d.ano <= 2018)]
    m = TR.m2().fit(com[X].to_numpy(float), com.alvo.to_numpy())
    te = d[d.ano.between(2019, 2025) & (d.avaliacao == 1) & d.q_v4_mm.notna() & (d.m0_total > 0)].copy()
    te['sim_M0'] = te.m0_total
    te['sim_M2'] = te.m0_total * np.exp(np.clip(m.predict(te[X].to_numpy(float)), -T.LIM, T.LIM))
    cortados = int((te.sim_M2 > te.chuva).sum())
    te['sim_M2'] = np.minimum(te.sim_M2, te.chuva.clip(lower=0))
    L = []
    for i, g in te.groupby('id'):
        if len(g) < MIN_MESES:
            continue
        o = g.q_v4_mm.to_numpy()
        L.append({'id': i, 'gauge_region': g.gauge_region.iloc[0], 'regiao_ibge': g.regiao_ibge.iloc[0],
                  **{f'kge_{k}': TR.kge(g[f'sim_{k}'].to_numpy(), o) for k in ('M0', 'M2')},
                  **{f'vies_{k}': 100 * (g[f'sim_{k}'].sum() / max(o.sum(), 1e-9) - 1) for k in ('M0', 'M2')}})
    bb = pd.DataFrame(L).dropna(subset=['kge_M0', 'kge_M2'])
    ok12, mot12 = regra_d12(bb)
    lin = [['Brasil', len(bb), f'{bb.kge_M0.median():.2f}', f'{bb.kge_M2.median():.2f}',
            f'{bb.kge_M2.median() - bb.kge_M0.median():+.2f}', f'{bb.vies_M0.abs().median():.0f}%',
            f'{bb.vies_M2.abs().median():.0f}%']]
    for q in ('regiao_ibge', 'gauge_region'):
        for r, g in bb.groupby(q):
            lin.append([r, len(g), f'{g.kge_M0.median():.2f}', f'{g.kge_M2.median():.2f}',
                        f'{g.kge_M2.median() - g.kge_M0.median():+.2f}', f'{g.vies_M0.abs().median():.0f}%',
                        f'{g.vies_M2.abs().median():.0f}%'])
    txt12 = ('# D12, teste V4 (vazão da ANA 2019–2025, nunca vista; emenda 7)\n\n'
             f'{len(bb)} bacias de avaliação com ≥ {MIN_MESES} meses de vazão; M2 treinado com o CAMELS 1961–2018; '
             f'{cortados} meses cortados pela física (total ≤ precipitação).\n\n'
             + tabela(lin, ['Região', 'Bacias', 'KGE M0', 'KGE M2', 'Diferença', '|viés| M0', '|viés| M2'])
             + '\n\n## Decisão (regra da emenda 7, fixada antes)\n\n'
             + ('**O M2 é adotado no SAB_V2.**' if ok12 else '**Fica o M0.** ' + '; '.join(mot12)) + '\n')
    os.makedirs(os.path.join(T.R12), exist_ok=True)
    bb.to_csv(os.path.join(T.R12, 'v4_bacias.csv'), index=False)          # por bacia, para o bootstrap (D29)
    open(os.path.join(T.R12, 'V4.md'), 'w', encoding='utf-8').write(txt12)
    print(txt12, flush=True)
    # ---- D14 V4
    dd = d.copy()
    novo = dd.ano.between(2019, 2025)
    dd.loc[novo, 'q_obs_mm'] = dd.loc[novo, 'q_v4_mm']
    a, Xa = D.anual(dd)
    tr = a[a.ano_h <= 2018]
    tt = a[a.ano_h.between(2020, 2025) & (a.avaliacao == 1)].copy()
    mt = TR.m2().fit(tr[Xa].to_numpy(float), tr.alvo.to_numpy())
    tt['T2'] = np.minimum(tt.et * np.exp(mt.predict(tt[Xa].to_numpy(float))), tt.eto)
    g = tt.groupby('id')
    vb = pd.DataFrame({'vies_T0': 100 * (g.et.sum() / g.et_bal.sum() - 1), 'vies_T2': 100 * (g.T2.sum() / g.et_bal.sum() - 1),
                       'et_bal': g.et_bal.mean(), 'T0': g.et.mean(), 'T2': g.T2.mean(),
                       'gauge_region': g.gauge_region.first()}).reset_index()
    ok14, mot14 = regra_d14(vb)
    lin = [['Brasil', len(vb), f'{vb.et_bal.median():.0f} mm', f'{vb.T0.median():.0f} mm', f'{vb.T2.median():.0f} mm',
            f'{vb.vies_T0.abs().median():.1f}%', f'{vb.vies_T2.abs().median():.1f}%']]
    for r, h in vb.groupby('gauge_region'):
        lin.append([r, len(h), f'{h.et_bal.median():.0f} mm', f'{h.T0.median():.0f} mm', f'{h.T2.median():.0f} mm',
                    f'{h.vies_T0.abs().median():.1f}%', f'{h.vies_T2.abs().median():.1f}%'])
    txt14 = ('# D14, teste V4 (anos hidrológicos 2019/20–2024/25 com vazão da ANA, nunca vistos; emenda 2)\n\n'
             f'{len(vb)} bacias de avaliação; T2 treinado com o CAMELS 1961–2018; ET ≤ ETo.\n\n'
             + tabela(lin, ['Região', 'Bacias', 'ET do balanço (ano)', 'T0 (ano)', 'T2 (ano)', '|viés| T0', '|viés| T2'])
             + '\n\n## Decisão (regra da emenda 2, fixada antes)\n\n'
             + ('**O T2 é adotado no SAB_V2.**' if ok14 else '**Fica o T0.** ' + '; '.join(mot14)) + '\n')
    s14 = os.path.join(T.RAIZ, 'pesquisa', 'resultados_d14')
    os.makedirs(s14, exist_ok=True)
    vb.to_csv(os.path.join(s14, 'v4_bacias.csv'), index=False)            # por bacia, para o bootstrap (D29)
    open(os.path.join(s14, 'V4.md'), 'w', encoding='utf-8').write(txt14)
    print(txt14, flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D12V4_SINTETICO') != '1':
        main()
