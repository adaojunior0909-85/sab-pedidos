# Métricas e decisão do protocolo D9 (../PROTOCOLO_D9_ESCOAMENTO_SUPERFICIAL.md), a partir de pesquisa/resultados_d9/anos/
# e da vazão do CAMELS-BR. Não fala com o Earth Engine. Saída: pesquisa/resultados_d9/ (metricas_bacias.csv,
# RESULTADOS.md).
#     python pesquisa/escoamento/d9_metricas.py
import glob
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from escoamento_metricas import kge, DADOS, METADES  # noqa: E402

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d9')
METODOS = ('E0', 'E1', 'E2', 'E3')
NOMES = {'E0': 'E0 atual (passa da chuva)', 'E1': 'E1 teto mín(escoamento, chuva)',
         'E2': 'E2 coef. do ERA5-Land × chuva', 'E3': 'E3 coef. do SAB × chuva'}
SUP = {'E0': 'S0', 'E1': 'S1', 'E2': 'S2', 'E3': 'S3'}
JANELAS = ['1981-2018', *METADES]
MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']


def main():
    arqs = sorted(glob.glob(os.path.join(SAIDA, 'anos', '*.csv.gz')))
    if len(arqs) < 38:
        print(f'Só {len(arqs)} de 38 anos prontos; rode antes o d9_extrair.py.')
        raise SystemExit(1)
    s = pd.concat(pd.read_csv(a, dtype={'id': str}) for a in arqs)
    for m in METODOS:
        s[m] = s[SUP[m]] + s.SUB
    q = pd.read_csv(os.path.join(DADOS, 'vazao_mensal.csv.gz'), dtype={'id': str})
    b = pd.read_csv(os.path.join(DADOS, 'bacias.csv'), dtype={'gauge_id': str})
    regiao = dict(zip(b.gauge_id, b.gauge_region))
    d = q.merge(s, on=['id', 'ano', 'mes']).dropna(subset=list(METODOS))
    partes = [d.assign(periodo='1981-2018')] + [d[d.ano.between(a, z)].assign(periodo=k) for k, (a, z) in METADES.items()]
    linhas = []
    for (gid, per), g in pd.concat(partes).groupby(['id', 'periodo']):
        x = {'id': gid, 'periodo': per, 'meses': len(g)}
        for m in METODOS:
            x[f'kge_{m}'], x[f'vies_{m}'], x[f'r_{m}'] = kge(g[m].values, g.q_obs_mm.values)
        linhas.append(x)
    mt = pd.DataFrame(linhas)
    mt['regiao'] = mt.id.map(regiao)
    mt.round(4).to_csv(os.path.join(SAIDA, 'metricas_bacias.csv'), index=False)
    med = {(p, m): (mt[mt.periodo == p][f'kge_{m}'].median(), mt[mt.periodo == p][f'vies_{m}'].abs().median())
           for p in JANELAS for m in METODOS}

    L = ['# Protocolo D9: escoamento superficial nunca acima da chuva (resultado)', '',
         'Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_D9_ESCOAMENTO_SUPERFICIAL.md`. Escoamento total '
         '(superficial do método + subsuperficial entregue) contra a vazão do CAMELS-BR, total mensal na bacia, 1981-2018.',
         '', '## Brasil (mediana entre as bacias)', '',
         '| Método | Período | Bacias | KGE | Viés (%) | |Viés| (%) | r |', '|---|---|---|---|---|---|---|']
    for p in JANELAS:
        g = mt[mt.periodo == p]
        for m in METODOS:
            L.append(f'| {NOMES[m]} | {p} | {g[f"kge_{m}"].notna().sum()} | {g[f"kge_{m}"].median():.2f} | '
                     f'{g[f"vies_{m}"].median():+.0f} | {g[f"vies_{m}"].abs().median():.0f} | {g[f"r_{m}"].median():.2f} |')
    L += ['', '## Por região hidrográfica (1981-2018, mediana do KGE)', '',
          '| Região | Bacias | E0 | E1 | E2 | E3 |', '|---|---|---|---|---|---|']
    for reg, g in mt[mt.periodo == '1981-2018'].groupby('regiao'):
        L.append(f'| {reg} | {len(g)} | ' + ' | '.join(f'{g[f"kge_{m}"].median():.2f}' for m in METODOS) + ' |')
    # quanto muda a enxurrada (soma na amostra de bacias), por mês do ano
    L += ['', '## Quanto muda o escoamento superficial (soma nas bacias, em relação ao E0)', '',
          '| Mês | Chuva (mm/mês, média) | E0 (mm/mês) | E1 | E2 | E3 |', '|---|---|---|---|---|---|']
    for mes, g in s.groupby('mes'):
        base = g.S0.sum()
        L.append(f'| {MESES[mes - 1]} | {g.P.mean():.0f} | {g.S0.mean():.1f} | ' +
                 ' | '.join(f'{100 * (g[SUP[m]].sum() / base - 1):+.0f}%' for m in ('E1', 'E2', 'E3')) + ' |')
    base = s.S0.sum()
    L.append('| **ano** | ' + f'{s.groupby(["id", "ano"]).P.sum().mean():.0f} | {s.groupby(["id", "ano"]).S0.sum().mean():.0f} | ' +
             ' | '.join(f'**{100 * (s[SUP[m]].sum() / base - 1):+.0f}%**' for m in ('E1', 'E2', 'E3')) + ' |')
    # regra
    L += ['', '## Regra de decisão (elegível: nas 3 janelas, KGE ≥ E0 − 0,05 e |viés| ≤ E0 + 5)', '',
          '| Método | ' + ' | '.join(f'{p}: KGE / |viés|' for p in JANELAS) + ' | Elegível? |', '|---|---|---|---|---|']
    eleg = []
    for m in ('E1', 'E2', 'E3'):
        cel, ok = [], True
        for p in JANELAS:
            k, v = med[(p, m)]
            k0, v0 = med[(p, 'E0')]
            c = k >= k0 - 0.05 and v <= v0 + 5
            ok &= c
            cel.append(f'{"✅" if c else "❌"} {k:.2f} ({k - k0:+.2f}) / {v:.0f} ({v - v0:+.0f})')
        if ok:
            eleg.append(m)
        L.append(f'| {NOMES[m]} | ' + ' | '.join(cel) + f' | {"**sim**" if ok else "não"} |')
    mud = {m: abs(s[SUP[m]].sum() / base - 1) for m in ('E1', 'E2', 'E3')}
    cand = eleg or ['E1', 'E2', 'E3']
    melhor = max(med[('1981-2018', m)][0] for m in cand)
    empatados = [m for m in cand if med[('1981-2018', m)][0] >= melhor - 0.01]
    esc = min(empatados, key=lambda m: mud[m])
    L += ['', '## Decisão', '']
    if eleg:
        L.append(f'**{NOMES[esc]}**: elegível e com a maior mediana do KGE em 1981-2018 '
                 f'({med[("1981-2018", esc)][0]:.2f}; E0 {med[("1981-2018", "E0")][0]:.2f}). Entra na V1.8 (2026 e '
                 'previsão) e no SAB_V2 (1961 em diante), com as auditorias e o OK do responsável (PLANO_SAB_V2.md).')
    else:
        L.append(f'Nenhum método foi elegível. Pela regra (a condição física é obrigatória) fica **{NOMES[esc]}**, o de '
                 f'maior KGE ({med[("1981-2018", esc)][0]:.2f}; E0 {med[("1981-2018", "E0")][0]:.2f}), com a perda '
                 'registrada acima e aviso no dicionário. Precisa do OK do responsável.')
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sys.exit(main())
