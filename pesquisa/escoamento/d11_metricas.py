# Métricas e decisão do protocolo D11 (../PROTOCOLO_D11_ESCOAMENTO_SUBSUPERFICIAL.md), a partir de
# pesquisa/resultados_d11/anos/ e da vazão do CAMELS-BR. Não fala com o Earth Engine. Saída: pesquisa/resultados_d11/
# (metricas_bacias.csv, RESULTADOS.md).
#     python pesquisa/escoamento/d11_metricas.py
import glob
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from escoamento_metricas import kge, DADOS, METADES  # noqa: E402

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_d11')
METODOS = ('R0', 'R1', 'R2', 'R3')
NOMES = {'R0': 'R0 atual (fator SMAP)', 'R1': 'R1 ERA5-Land sem fator', 'R2': 'R2 fator limitado a [0,5; 2]',
         'R3': 'R3 coef. do ERA5 × chuva do SAB'}
JANELAS = ['1981-2018', *METADES]
MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']


def main():
    arqs = sorted(glob.glob(os.path.join(SAIDA, 'anos', '*.csv.gz')))
    if len(arqs) < 38:
        print(f'Só {len(arqs)} de 38 anos prontos; rode antes o d11_extrair.py.')
        raise SystemExit(1)
    s = pd.concat(pd.read_csv(a, dtype={'id': str}) for a in arqs)
    for m in METODOS:
        s['T' + m] = s.SUP + s[m]
    q = pd.read_csv(os.path.join(DADOS, 'vazao_mensal.csv.gz'), dtype={'id': str})
    b = pd.read_csv(os.path.join(DADOS, 'bacias.csv'), dtype={'gauge_id': str})
    regiao = dict(zip(b.gauge_id, b.gauge_region))
    d = q.merge(s, on=['id', 'ano', 'mes']).dropna(subset=['T' + m for m in METODOS])
    partes = [d.assign(periodo='1981-2018')] + [d[d.ano.between(a, z)].assign(periodo=k) for k, (a, z) in METADES.items()]
    linhas = []
    for (gid, per), g in pd.concat(partes).groupby(['id', 'periodo']):
        x = {'id': gid, 'periodo': per, 'meses': len(g)}
        for m in METODOS:
            x[f'kge_{m}'], x[f'vies_{m}'], x[f'r_{m}'] = kge(g['T' + m].values, g.q_obs_mm.values)
        linhas.append(x)
    mt = pd.DataFrame(linhas)
    mt['regiao'] = mt.id.map(regiao)
    mt.round(4).to_csv(os.path.join(SAIDA, 'metricas_bacias.csv'), index=False)
    med = {(p, m): (mt[mt.periodo == p][f'kge_{m}'].median(), mt[mt.periodo == p][f'vies_{m}'].abs().median())
           for p in JANELAS for m in METODOS}
    L = ['# Protocolo D11: escoamento subsuperficial (resultado)', '',
         'Protocolo fixado antes de rodar: `pesquisa/PROTOCOLO_D11_ESCOAMENTO_SUBSUPERFICIAL.md`. Escoamento total '
         '(superficial E3 do D9 + subsuperficial do método) contra a vazão do CAMELS-BR, total mensal na bacia, 1981-2018.',
         '', '## Brasil (mediana entre as bacias)', '',
         '| Método | Período | Bacias | KGE | Viés (%) | |Viés| (%) | r |', '|---|---|---|---|---|---|---|']
    for p in JANELAS:
        g = mt[mt.periodo == p]
        for m in METODOS:
            L.append(f'| {NOMES[m]} | {p} | {g[f"kge_{m}"].notna().sum()} | {g[f"kge_{m}"].median():.2f} | '
                     f'{g[f"vies_{m}"].median():+.0f} | {g[f"vies_{m}"].abs().median():.0f} | {g[f"r_{m}"].median():.2f} |')
    L += ['', '## Por região hidrográfica (1981-2018, mediana do KGE / viés %)', '',
          '| Região | Bacias | ' + ' | '.join(METODOS) + ' |', '|---|---|' + '---|' * len(METODOS)]
    for reg, g in mt[mt.periodo == '1981-2018'].groupby('regiao'):
        L.append(f'| {reg} | {len(g)} | ' + ' | '.join(f'{g[f"kge_{m}"].median():.2f} / {g[f"vies_{m}"].median():+.0f}'
                                                         for m in METODOS) + ' |')
    L += ['', '## Quanto muda o subsuperficial (soma nas bacias, em relação ao R0)', '',
          '| Mês | Chuva (mm/mês) | R0 (mm/mês) | R1 | R2 | R3 |', '|---|---|---|---|---|---|']
    for mes, g in s.groupby('mes'):
        L.append(f'| {MESES[mes - 1]} | {g.P.mean():.0f} | {g.R0.mean():.1f} | ' +
                 ' | '.join(f'{g[m].sum() / g.R0.sum():.1f}×' for m in ('R1', 'R2', 'R3')) + ' |')
    L += ['', '## Regra de decisão (substitui o R0: nas 3 janelas, KGE ≥ R0 + 0,05 e |viés| ≤ R0)', '',
          '| Método | ' + ' | '.join(f'{p}: KGE / |viés|' for p in JANELAS) + ' | Passa? |', '|---|---|---|---|---|']
    aprov = []
    for m in ('R1', 'R2', 'R3'):
        cel, ok = [], True
        for p in JANELAS:
            k, v = med[(p, m)]
            k0, v0 = med[(p, 'R0')]
            c = k >= k0 + 0.05 and v <= v0
            ok &= c
            cel.append(f'{"✅" if c else "❌"} {k:.2f} ({k - k0:+.2f}) / {v:.0f} ({v - v0:+.0f})')
        if ok:
            aprov.append(m)
        L.append(f'| {NOMES[m]} | ' + ' | '.join(cel) + f' | {"**sim**" if ok else "não"} |')
    L += ['', '## Decisão', '']
    if aprov:
        esc = max(aprov, key=lambda m: med[('1981-2018', m)][0])
        L.append(f'**{NOMES[esc]}** substitui o R0 (KGE {med[("1981-2018", esc)][0]:.2f}; R0 '
                 f'{med[("1981-2018", "R0")][0]:.2f}). Entra na V1.8 (2026 e previsão) e no SAB_V2, com as auditorias e o OK '
                 'do responsável (PLANO_SAB_V2.md).')
    else:
        L.append('Nenhum candidato passou: **o R0 fica**, com aviso quantitativo no dicionário (o subsuperficial é ~9% do '
                 'ERA5-Land e o total fica abaixo dos rios).')
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    sys.exit(main())
