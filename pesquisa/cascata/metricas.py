# MÉTRICAS COMPLETAS: hoje (E0) × V1.8 estratificada (V18E e, quando existir, V18S), por variável, fonte e região.
# Pedido do responsável (03/12/2026, 10h22): "Quando falei com todas as métricas era com os erros, correlação e etc".
# SÓ LEITURA. Nada é gravado no Earth Engine.
#
# Métricas (as mesmas para cada grupo, com o n de estações e de pares):
#   viés da soma (%), |viés| mediano por estação (%), MAE, RMSE e ubRMSE (na unidade da variável), correlação
#   (r de Pearson), KGE de 2012 (Kling et al., 2012: r, β = μs/μo e γ = CVs/CVo) e NSE.
#   "conjunto" = todos os pares do grupo juntos; "mediana por estação" = a métrica em cada estação e a mediana delas.
#
# Dois modos:
#   python pesquisa/cascata/metricas.py espacial
#       sem Earth Engine e sem os artefatos grandes, a partir das somas por estação já gravadas
#       (pesquisa/resultados_cascata/E*/estacoes_*.csv): compara a MÉDIA DO PERÍODO de cada estação (métricas entre
#       estações, não no tempo). A convencional do INMET sai só no Brasil (as coordenadas dela estão nos artefatos).
#       "V1.8" = a etapa em que cada correção entra (λ do DECISAO_V18): precipitação E1, radiação E0, vento E3,
#       umidade do solo E0; ETo e escoamento ≈ E3/E4 sem o passo da radiação (E1 → E2), que não entra.
#   python pesquisa/cascata/metricas.py completas            (tarefa metricas_completas da fila)
#       com os pares diários (e mensais) estação × SAB das mesmas extrações dos testes da cascata
#       (testes.medir_etapa(etapa, pares)), para E0, V18E e V18S. Lê os caches dos testes (artefato grandes-*);
#       o que faltar no cache é lido no Earth Engine (só leitura). Saída: pesquisa/resultados_cascata/METRICAS_COMPLETAS.md
#       e METRICAS_COMPLETAS.csv.
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
CASC = os.path.join(PESQ, 'resultados_cascata')
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
NOMES = {('pr', 'conv'): ('Precipitação', 'INMET convencionais', 'mm'),
         ('pr', 'auto'): ('Precipitação', 'INMET automáticas', 'mm'),
         ('pr', 'ana'): ('Precipitação', 'ANA telemétricas no Sul (independente)', 'mm'),
         ('rs', 'conv'): ('Radiação solar', 'INMET convencionais', 'MJ/m²/dia'),
         ('u2', 'conv'): ('Vento a 2 m', 'INMET convencionais', 'm/s'),
         ('eto', 'conv'): ('ETo', 'INMET convencionais', 'mm/dia'),
         ('esc', 'bacias'): ('Escoamento', 'vazão da ANA nas bacias (independente)', 'mm/mês'),
         ('solo', 'smap'): ('Umidade do solo 0–5 cm', 'SMAP L3 (independente)', 'm³/m³')}
ORDEM = list(NOMES)
UF_REGIAO = {**{u: 'Norte' for u in ('Acre', 'Amapá', 'Amazonas', 'Pará', 'Rondônia', 'Roraima', 'Tocantins')},
             **{u: 'Nordeste' for u in ('Alagoas', 'Bahia', 'Ceará', 'Maranhão', 'Paraíba', 'Pernambuco', 'Piauí',
                                       'Rio Grande do Norte', 'Sergipe')},
             **{u: 'Centro-Oeste' for u in ('Distrito Federal', 'Goiás', 'Mato Grosso', 'Mato Grosso do Sul')},
             **{u: 'Sudeste' for u in ('Espírito Santo', 'Minas Gerais', 'Rio de Janeiro', 'São Paulo')},
             **{u: 'Sul' for u in ('Paraná', 'Rio Grande do Sul', 'Santa Catarina')}}


# ---------------------------------------------------------------- métricas (puras; testadas em testes/teste_metricas.py)
def metricas(o, s):
    """o: observado (verdade), s: SAB. Devolve o dicionário de métricas (NaN quando não dá)."""
    o, s = np.asarray(o, float), np.asarray(s, float)
    ok = np.isfinite(o) & np.isfinite(s)
    o, s = o[ok], s[ok]
    n = len(o)
    out = {'n_pares': n}
    if n == 0:
        return {**out, **{k: np.nan for k in ('vies_pct', 'mae', 'rmse', 'ubrmse', 'r', 'beta', 'gama', 'kge', 'nse')}}
    d = s - o
    mo, ms = o.mean(), s.mean()
    so, ss = o.std(), s.std()
    r = float(np.corrcoef(o, s)[0, 1]) if n > 2 and so > 0 and ss > 0 else np.nan
    beta = ms / mo if mo else np.nan
    gama = (ss / ms) / (so / mo) if mo and ms and so > 0 else np.nan
    kge = 1 - np.sqrt((r - 1) ** 2 + (beta - 1) ** 2 + (gama - 1) ** 2) if np.isfinite([r, beta, gama]).all() else np.nan
    return {**out, 'vies_pct': 100 * (s.sum() / o.sum() - 1) if o.sum() else np.nan,
            'mae': float(np.abs(d).mean()), 'rmse': float(np.sqrt((d ** 2).mean())),
            'ubrmse': float(np.sqrt(max((d ** 2).mean() - d.mean() ** 2, 0))), 'r': r, 'beta': float(beta),
            'gama': float(gama), 'kge': float(kge), 'nse': float(1 - (d ** 2).sum() / ((o - mo) ** 2).sum()) if so > 0 else np.nan}


def grupo(x, minimo):
    """x: codigo, e, s. Métricas do conjunto + mediana por estação (estações com ≥ 'minimo' pares) + |viés| mediano."""
    m = metricas(x.e, x.s)
    por = [metricas(h.e, h.s) for _, h in x.groupby('codigo') if h[['e', 's']].dropna().shape[0] >= minimo]
    P = pd.DataFrame(por)
    m['n_est'] = int(x.codigo.nunique())
    m['n_est_med'] = len(P)
    for k in ('r', 'kge', 'nse', 'rmse', 'mae', 'ubrmse'):
        m[f'{k}_med'] = float(P[k].median()) if len(P) and P[k].notna().any() else np.nan
    ab = x.groupby('codigo').apply(lambda h: abs(100 * (h.s.sum() / h.e.sum() - 1)) if h.e.sum() else np.nan,
                                   include_groups=False)
    m['abs_vies_med'] = float(ab.median()) if ab.notna().any() else np.nan
    return m


# ---------------------------------------------------------------- modo espacial (somas por estação já gravadas)
def regioes():
    """Região de cada código que tem coordenada no repositório (automáticas, ANA no Sul, SMAP e bacias)."""
    a = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    reg = dict(zip('a:' + a.codigo, a.regiao))
    sp = pd.read_json(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))
    uf = {k.lower(): v for k, v in UF_REGIAO.items()}           # o arquivo escreve "Rio Grande Do Sul"
    reg.update({f's:{p}': uf.get(str(u).strip().lower(), np.nan) for p, u in zip(sp.ponto, sp.uf)})
    sys.path.insert(0, os.path.join(PESQ, 'escoamento'))
    try:
        import d12_tabela as TB
        b = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv'))
        reg.update({str(i): r for i, r in zip(b.gauge_id, TB.regiao_ibge(b))})
    except Exception as e:  # noqa: BLE001
        print('bacias sem região:', e)
    return reg


def estacoes(etapa, fonte, var):
    arq = os.path.join(CASC, etapa, f'estacoes_{fonte}_{var}.csv')
    d = pd.read_csv(arq, dtype=str).rename(columns={'id': 'codigo'})
    for c in ('e', 's', 'meses'):
        d[c] = pd.to_numeric(d[c])
    return d.set_index('codigo')


def etapa_v18(var):
    return {'pr': 'E1', 'rs': 'E0', 'u2': 'E3', 'eto': 'E3', 'esc': 'E4', 'solo': 'E0'}[var]


def espacial():
    reg = regioes()
    linhas = []
    for var, fonte in ORDEM:
        h = estacoes('E0', fonte, var)
        et = etapa_v18(var)
        v = estacoes(et, fonte, var)
        if var in ('eto', 'esc'):                 # tira o passo da radiação (E1 → E2), que não entra na V1.8
            e1, e2 = estacoes('E1', fonte, var), estacoes('E2', fonte, var)
            v = v.assign(s=v.s - (e2.s.reindex(v.index) - e1.s.reindex(v.index)))
        j = h.join(v, lsuffix='_h', rsuffix='_v', how='inner')
        j = j[j.meses_h == j.meses_v]
        j = j.assign(regiao=[('Sul' if fonte == 'ana' else reg.get(c, np.nan)) for c in j.index])
        for qual, col in (('hoje (E0)', 'h'), (f'V1.8 ({et}{"≈" if var in ("eto", "esc") else ""})', 'v')):
            x = pd.DataFrame({'codigo': j.index, 'e': j[f'e_{col}'] / j[f'meses_{col}'],
                              's': j[f's_{col}'] / j[f'meses_{col}'], 'regiao': j.regiao})
            for lugar in ['Brasil'] + REG:
                xx = x if lugar == 'Brasil' else x[x.regiao == lugar]
                if len(xx) < 3:
                    continue
                m = metricas(xx.e, xx.s)
                m['abs_vies_med'] = float((100 * (xx.s / xx.e - 1)).abs().median())
                linhas.append({'var': var, 'fonte': fonte, 'lugar': lugar, 'versao': qual, 'n_est': len(xx), **m})
    return pd.DataFrame(linhas)


# ---------------------------------------------------------------- modo completo (pares diários; fila)
def completas(etapas=('E0', 'V18E', 'V18S')):
    sys.path.insert(0, AQUI)
    import testes as T
    linhas = []
    for etapa in etapas:
        if etapa != 'E0' and not os.path.exists(os.path.join(CASC, f'{etapa}.md')):
            print(f'{etapa}: sem os testes ({etapa}.md); fica de fora', flush=True)
            continue
        pares = {}
        T.medir_etapa(etapa, pares)
        for (fonte, var), (x, soma) in pares.items():
            x = x.dropna(subset=['e', 's'])
            if fonte == 'bacias':                   # já vem por bacia e mês
                escalas = [('mensal', x, 6)]
            else:
                escalas = [('diária', x, 20 if fonte == 'smap' else 200),
                           ('mensal', T.mensal(x, soma, 28 if soma else (8 if fonte == 'smap' else 25)), 6)]
            for escala, d, minimo in escalas:
                for lugar in ['Brasil'] + REG:
                    dd = d if lugar == 'Brasil' else d[d.regiao == lugar]
                    if dd.codigo.nunique() < 3:
                        continue
                    linhas.append({'var': var, 'fonte': fonte, 'escala': escala, 'lugar': lugar, 'versao': etapa,
                                   **grupo(dd[['codigo', 'e', 's']], minimo)})
        print(f'{etapa}: {len(pares)} fontes/variáveis medidas', flush=True)
    return pd.DataFrame(linhas)


# ---------------------------------------------------------------- relatório
def f(x, nd=2):
    return '—' if x is None or (isinstance(x, float) and not np.isfinite(x)) else f'{x:.{nd}f}'


def tabela_espacial(D):
    L = ['| Variável (referência) | Lugar | Versão | Estações | Viés | |viés| mediano | MAE | RMSE | ubRMSE | r | β | γ | KGE | NSE |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for (var, fonte), g in D.groupby(['var', 'fonte'], sort=False):
        nome, ref, un = NOMES[(var, fonte)]
        nd = 4 if var == 'solo' else 2
        for _, r in g.iterrows():
            L.append(f'| {nome} ({ref}; {un}) | {r.lugar} | {r.versao} | {r.n_est} | {r.vies_pct:+.1f}% | '
                     f'{f(r.abs_vies_med, 1)}% | {f(r.mae, nd)} | {f(r.rmse, nd)} | {f(r.ubrmse, nd)} | {f(r.r)} | '
                     f'{f(r.beta)} | {f(r.gama)} | {f(r.kge)} | {f(r.nse)} |')
    return L


def tabela_completa(D):
    L = ['| Variável (referência) | Escala | Lugar | Versão | Estações | Pares | Viés | |viés| mediano | MAE | RMSE | ubRMSE | '
         'r (conjunto · mediana) | β | γ | KGE (conjunto · mediana) | NSE (conjunto · mediana) |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    D = D.assign(o=D.apply(lambda r: (ORDEM.index((r['var'], r.fonte)), r.escala, (['Brasil'] + REG).index(r.lugar)), axis=1))
    for _, r in D.sort_values(['o', 'versao']).iterrows():
        nome, ref, un = NOMES[(r['var'], r.fonte)]
        nd = 4 if r['var'] == 'solo' else 2
        L.append(f'| {nome} ({ref}; {un}) | {r.escala} | {r.lugar} | {r.versao} | {r.n_est} | {r.n_pares} | '
                 f'{r.vies_pct:+.1f}% | {f(r.abs_vies_med, 1)}% | {f(r.mae, nd)} | {f(r.rmse, nd)} | {f(r.ubrmse, nd)} | '
                 f'{f(r.r)} · {f(r.r_med)} | {f(r.beta)} | {f(r.gama)} | {f(r.kge)} · {f(r.kge_med)} | {f(r.nse)} · {f(r.nse_med)} |')
    return L


def main(modo):
    if modo == 'espacial':
        D = espacial()
        D.to_csv(os.path.join(CASC, 'METRICAS_ESPACIAIS.csv'), index=False)
        print('\n'.join(tabela_espacial(D)))
        return 0
    D = completas()
    D.to_csv(os.path.join(CASC, 'METRICAS_COMPLETAS.csv'), index=False)
    cab = ['# Métricas completas: hoje (E0) × V1.8 estratificada (V18E, V18S), 2026, por variável, fonte, escala e região', '',
           'Gerado por `pesquisa/cascata/metricas.py completas` com os mesmos pares estação × SAB dos testes da cascata '
           '(depois do controle de qualidade da precipitação; só dias ERA5). Viés = viés da soma; |viés| mediano = mediana '
           'por estação; MAE, RMSE e ubRMSE na unidade da variável (por dia ou por mês); r de Pearson; KGE de 2012 '
           '(r, β = μ SAB/μ verdade, γ = CV SAB/CV verdade); NSE. "Conjunto" junta todos os pares do grupo; "mediana" é a '
           'mediana das estações com pares suficientes (≥ 200 dias, ≥ 20 no SMAP, ≥ 6 meses). Escoamento só mensal.', '']
    texto = '\n'.join(cab + ['## Resumo (Brasil)', ''] + tabela_completa(D[D.lugar == 'Brasil']) +
                      ['', '## Por região', ''] + tabela_completa(D) + [''])
    open(os.path.join(CASC, 'METRICAS_COMPLETAS.md'), 'w', encoding='utf-8').write(texto)
    print(texto[:4000])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'espacial'))
