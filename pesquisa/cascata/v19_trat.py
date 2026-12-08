# V1.9: ONDE AINDA PIORA, TRATAMENTO INDIVIDUAL (D35, emenda 10, fixada em 08/12/2026 ~14h05 de Brasília, antes dos
# resultados da V19S). Pedido do responsável: "Aonde piora vamos tratar de forma individual conforme a literatura e
# todas as métricas estatísticas respeitando as regras de número de dados diários e mensais".
# SÓ LEITURA (usa os pares estação × SAB dos testes da cascata para E0, V18S e V19S). Saída:
#   pesquisa/resultados_cascata/V19_TRATAMENTOS.md, V19_TRATAMENTOS.json (o que a V19T aplica), V19_TRAT_PIORAS.csv
#     python pesquisa/cascata/v19_trat.py          (V19T_SINTETICO=1: só o teste sintético)
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import sim as S  # noqa: E402

SAIDA = S.SAIDA
BRT = timezone(timedelta(hours=-3))
SEMENTE, N_BOOT, BLOCO = 20261208, 1000, 2.0
MIN_MESES, MIN_EST = 6, 5
MUS = (1.0, 0.75, 0.5, 0.25, 0.0)                       # ordem de simplicidade: mais perto da V1.9 primeiro
LIMIARES = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0)
# métrica: (nome, maior é pior?, margem, margem relativa?)
MET = {'abs_vies': ('|viés| do total mensal (pontos de %)', True, 3.0, False),
       'mae': ('MAE diário', True, 0.02, True), 'rmse': ('RMSE diário', True, 0.02, True),
       'ubrmse': ('ubRMSE diário', True, 0.02, True), 'r': ('r diário', False, 0.02, False),
       'kge': ('KGE diário', False, 0.05, False), 'nse': ('NSE diário', False, 0.05, False),
       'kge_m': ('KGE mensal', False, 0.05, False), 'nse_m': ('NSE mensal', False, 0.05, False),
       'r_m': ('r mensal', False, 0.02, False), 'csi': ('CSI (≥ 1 mm)', False, 0.02, False),
       'pod': ('POD (≥ 1 mm)', False, 0.02, False), 'far': ('FAR (≥ 1 mm)', True, 0.02, False),
       'p99': ('erro do p99 (pontos de %)', True, 3.0, False)}
MET_PR = ['abs_vies', 'mae', 'rmse', 'ubrmse', 'r', 'kge', 'nse', 'kge_m', 'nse_m', 'r_m', 'csi', 'pod', 'far', 'p99']
MET_U2 = ['abs_vies', 'mae', 'rmse', 'ubrmse', 'r', 'kge', 'nse', 'kge_m', 'nse_m', 'r_m']
MET_ESC = ['abs_vies', 'kge_m', 'nse_m', 'r_m']
VERS = {'E0': 'V1.7', 'V18S': 'V1.8', 'V19S': 'V1.9'}


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


# ---------------------------------------------------------------- regra de dados e métricas (puras)
def meses_validos(x, fmin=0.9, gmax=4):
    """x: codigo, data (dias com par). (codigo, mês) válidos: ≥ 90% dos dias do mês com par e no máximo 3 dias seguidos
    sem par, contando o começo e o fim do mês (a regra de d37_m1.mensal_tab, emenda 12 do D37)."""
    x = x[['codigo', 'data']].drop_duplicates().sort_values(['codigo', 'data'])
    mes = x.data.dt.to_period('M')
    dia = x.data.dt.day
    ant = dia.groupby([x.codigo, mes]).shift()
    falha = (dia - ant - 1).fillna(dia - 1)
    g = pd.DataFrame({'codigo': x.codigo, 'mes': mes, 'falha': falha, 'dia': dia}).groupby(['codigo', 'mes'])
    m = g.agg(n=('dia', 'size'), falha=('falha', 'max'), ult=('dia', 'max')).reset_index()
    dim = m.mes.dt.days_in_month.to_numpy()
    f = np.maximum(m.falha.to_numpy(), dim - m.ult.to_numpy())
    ok = (m.n.to_numpy() / dim >= fmin - 1e-9) & (f < gmax)
    return set(zip(m.codigo[ok], m.mes[ok]))


def _kge(o, s):
    if len(o) < 3 or o.std() == 0 or s.std() == 0 or o.mean() == 0 or s.mean() == 0:
        return np.nan, np.nan
    r = np.corrcoef(o, s)[0, 1]
    b = s.mean() / o.mean()
    g = (s.std() / s.mean()) / (o.std() / o.mean())
    return float(1 - np.sqrt((r - 1) ** 2 + (b - 1) ** 2 + (g - 1) ** 2)), float(r)


def _nse(o, s):
    return float(1 - ((s - o) ** 2).sum() / ((o - o.mean()) ** 2).sum()) if len(o) > 2 and o.std() > 0 else np.nan


def metricas_estacao(h, col, val, precip=True, mensal_pronto=False):
    """h: pares de uma estação (codigo, data|mes, e, <col>); val: meses válidos. Todas as métricas da emenda 10."""
    o_all, s_all = h.e.to_numpy(float), h[col].to_numpy(float)
    out = {}
    if mensal_pronto:                                   # bacias: já vêm por mês
        m = h
    else:
        mes = h.data.dt.to_period('M')
        ok = np.array([(c, p) in val for c, p in zip(h.codigo, mes)])
        if ok.sum() == 0:
            return None
        m = h[ok].groupby(mes[ok])[['e', col]].sum() if precip else h[ok].groupby(mes[ok])[['e', col]].mean()
    if len(m) < MIN_MESES:
        return None
    om, sm = m.e.to_numpy(float), m[col].to_numpy(float)
    out['abs_vies'] = abs(100 * (sm.sum() / om.sum() - 1)) if om.sum() else np.nan
    out['kge_m'], out['r_m'] = _kge(om, sm)
    out['nse_m'] = _nse(om, sm)
    out['meses'] = len(m)
    if mensal_pronto:
        return out
    d = s_all - o_all
    out['mae'] = float(np.abs(d).mean())
    out['rmse'] = float(np.sqrt((d ** 2).mean()))
    out['ubrmse'] = float(np.sqrt(max((d ** 2).mean() - d.mean() ** 2, 0)))
    out['kge'], out['r'] = _kge(o_all, s_all)
    out['nse'] = _nse(o_all, s_all)
    if precip:
        we, ws = o_all >= 1, s_all >= 1
        a, b, c = (we & ws).sum(), (~we & ws).sum(), (we & ~ws).sum()
        out['pod'] = a / (a + c) if a + c else np.nan
        out['far'] = b / (a + b) if a + b else np.nan
        out['csi'] = a / (a + b + c) if a + b + c else np.nan
        out['p99'] = abs(100 * (np.percentile(s_all, 99) / np.percentile(o_all, 99) - 1)) \
            if len(o_all) >= 100 and np.percentile(o_all, 99) > 0 else np.nan
    return out


def tabela(x, col, precip=True, mensal_pronto=False):
    """Uma linha por estação com as métricas de 'col' (só as que cumprem a regra de dados)."""
    val = set() if mensal_pronto else meses_validos(x)
    L = []
    for c, h in x.groupby('codigo'):
        m = metricas_estacao(h, col, val, precip, mensal_pronto)
        if m:
            L.append({'codigo': c, **m})
    t = pd.DataFrame(L).set_index('codigo') if L else pd.DataFrame()
    attrs = [a for a in ('regiao', 'clima', 'lat', 'lon') if a in x]
    return t.join(x.drop_duplicates('codigo').set_index('codigo')[attrs]) if len(t) else t


def blocos(t):
    if 'lat' in t and t.lat.notna().all():
        return (np.floor(t.lat / BLOCO).astype(int).astype(str) + '_' + np.floor(t.lon / BLOCO).astype(int).astype(str)).to_numpy()
    return np.asarray(t.index.astype(str))


def comparar(a, b, met, semente=SEMENTE, n=N_BOOT):
    """Mudança de 'met' de a (referência) para b, orientada para + = pior: mediana das diferenças por estação, IC 95%
    por bootstrap de blocos de 2°. Devolve n, d, lo, hi, pior (IC inteiro > 0), empate (|d| ≤ margem)."""
    nome, maior_pior, margem, rel = MET[met]
    j = a[[met]].join(b[[met]], lsuffix='_a', rsuffix='_b', how='inner').dropna()
    if len(j) < MIN_EST:
        return {'n': len(j), 'd': np.nan, 'lo': np.nan, 'hi': np.nan, 'pior': False, 'empate': True}
    dif = (j[f'{met}_b'] - j[f'{met}_a']).to_numpy() * (1 if maior_pior else -1)
    blk = blocos(a.reindex(j.index))
    ub = np.unique(blk)
    idx = {u: np.flatnonzero(blk == u) for u in ub}
    rng = np.random.default_rng(semente)
    ds = [np.median(dif[np.concatenate([idx[u] for u in rng.choice(ub, len(ub))])]) for _ in range(n)]
    lo, hi = np.percentile(ds, [2.5, 97.5])
    d = float(np.median(dif))
    marg = margem * (float(np.median(j[f'{met}_a'])) if rel else 1.0)
    return {'n': len(j), 'd': d, 'lo': float(lo), 'hi': float(hi), 'pior': bool(lo > 0), 'empate': abs(d) <= abs(marg)}


def metades(t, semente=SEMENTE):
    """Duas metades de estações por blocos de 2° (sorteio fixo). Devolve (escolha, conferência) como listas de códigos."""
    blk = blocos(t)
    ub = np.unique(blk)
    rng = np.random.default_rng(semente)
    ub = ub[rng.permutation(len(ub))]
    a = set(ub[::2])
    esc = [c for c, b in zip(t.index, blk) if b in a]
    con = [c for c, b in zip(t.index, blk) if b not in a]
    return esc, con


# ---------------------------------------------------------------- candidatos (puros)
def aplicar_mu(x, mu, col_base='s_E0', col_alvo='s_V19S', modo='mult'):
    """Efeito da V1.9 encolhido: multiplicativo x = E0 × (V1.9/E0)^μ (dia a dia); aditivo x = E0 + μ (V1.9 − E0)."""
    b, v = x[col_base].to_numpy(float), x[col_alvo].to_numpy(float)
    if modo == 'mult':
        r = np.where(b > 0, v / np.where(b > 0, b, 1), 1.0)
        return np.where(b > 0, b * np.power(np.clip(r, 1e-6, None), mu), v)
    return b + mu * (v - b)


def garoa_param(x, col='s_V19S'):
    """Limiar t (da lista fixada) que iguala a frequência de dias ≥ t do SAB à de dias ≥ 1 mm da estação, e o fator k
    que conserva o total nos dias ≥ t."""
    alvo = (x.e >= 1).mean()
    s = x[col].to_numpy(float)
    t = min(LIMIARES, key=lambda t_: abs((s >= t_).mean() - alvo))
    k = s.sum() / s[s >= t].sum() if s[s >= t].sum() > 0 else 1.0
    return float(t), float(k)


def aplicar_garoa(x, t, k, col='s_V19S'):
    s = x[col].to_numpy(float)
    return np.where(s >= t, s * k, 0.0)


# ---------------------------------------------------------------- etapas
def pares_todos():
    import testes as T
    out = {}
    for etapa in ('E0', 'V18S', 'V19S'):
        P = {}
        T.medir_etapa(etapa, P)
        out[etapa] = P
    return out


def juntar(P, fonte, var):
    """Os mesmos pares das três versões numa tabela: e, s_E0, s_V18S, s_V19S (+ atributos)."""
    chave = ['codigo', 'mes'] if fonte == 'bacias' else ['codigo', 'data']
    base = None
    for etapa in ('E0', 'V18S', 'V19S'):
        if (fonte, var) not in P[etapa]:
            return None
        x = P[etapa][(fonte, var)][0].dropna(subset=['e', 's'])
        x = x.rename(columns={'s': f's_{etapa}'})
        if base is None:
            base = x
        else:
            base = base.merge(x[chave + [f's_{etapa}']], on=chave)
    reprov = set(pd.read_csv(os.path.join(PESQ, 'resultados_d38', 'qc_estacoes_reprovadas.csv')).codigo)
    base = base[~base.codigo.astype(str).isin(reprov)]
    if fonte == 'ana':
        base = base.assign(regiao='Sul')
    return base


def estratos_piora(T3, mets):
    """T3: {'E0': tab, 'V18S': tab, 'V19S': tab}. Estratos região × clima (≥ 5 estações) em que a V1.9 piora com IC
    inteiro contra a V1.8 ou a V1.7, em alguma métrica."""
    t19 = T3['V19S']
    L = []
    for (reg, cli), h in t19.groupby(['regiao', 'clima']):
        if len(h) < MIN_EST:
            continue
        for ref in ('V18S', 'E0'):
            a = T3[ref].reindex(h.index)
            for met in mets:
                if met not in h:
                    continue
                c = comparar(a, h, met)
                if c['pior']:
                    L.append({'regiao': reg, 'clima': cli, 'ref': VERS[ref], 'metrica': met, **c})
    return pd.DataFrame(L)


def serie_de(h, c, var):
    tipo, p = c
    if tipo == 'mu':
        return aplicar_mu(h, p, modo='add' if var == 'esc' else 'mult')
    if tipo == 'v18':
        return h.s_V18S.to_numpy(float)
    return aplicar_garoa(h, *p)


def tratar(x, pioras, mets, var, modo, ana=None):
    """Para cada estrato que piora: escolha na metade de escolha, conferência na outra (emenda 10)."""
    dec = []
    for (reg, cli), pp in pioras.groupby(['regiao', 'clima']):
        h = x[(x.regiao == reg) & (x.clima == cli)]
        cands = [(f'μ = {m:g}', ('mu', m)) for m in MUS]
        if var == 'pr':
            cands.append(('fator inteiro da V1.8', ('v18', None)))
        tab0 = tabela(h, 's_V19S', var == 'pr', modo == 'mensal')
        esc, con = metades(tab0)
        if len(set(esc) & set(tab0.index)) < MIN_EST or len(set(con) & set(tab0.index)) < MIN_EST:
            dec.append({'regiao': reg, 'clima': cli, 'var': var, 'escolhido': None, 'entra': False,
                        'motivo': f'menos de {MIN_EST} estações em cada metade (escolha {len(esc)}, conferência {len(con)}): aviso'})
            continue
        if var == 'pr':
            t, k = garoa_param(h[h.codigo.isin(esc)])
            cands.append((f'garoa (t = {t:g} mm, k = {k:.3f})', ('garoa', (t, k))))

        tabs = {nome: tabela(h.assign(s_c=serie_de(h, c, var)), 's_c', var == 'pr', modo == 'mensal') for nome, c in cands}
        principal = 'abs_vies' if var == 'esc' else 'mae'
        ref19 = tabs['μ = 1']
        ok_esc = []
        for nome, _ in cands:
            te = tabs[nome].reindex(esc).dropna(how='all')
            if any(comparar(ref19.reindex(esc), te, m)['pior'] for m in mets if m in te and m != principal):
                continue
            ok_esc.append((nome, float(te[principal].median())))
        if not ok_esc:
            dec.append({'regiao': reg, 'clima': cli, 'var': var, 'escolhido': None, 'entra': False,
                        'motivo': 'nenhum candidato sem piora na metade de escolha: aviso'})
            continue
        melhor = min(v for _, v in ok_esc)
        marg = MET[principal][2] * (abs(melhor) if MET[principal][3] else 1.0)
        nome = next(n for n, v in ok_esc if v - melhor <= marg)          # o mais simples dentro da margem
        if nome == 'μ = 1':
            dec.append({'regiao': reg, 'clima': cli, 'var': var, 'escolhido': nome, 'entra': False,
                        'motivo': 'a própria V1.9 é a melhor na escolha: fica com aviso'})
            continue
        tc = tabs[nome].reindex(con).dropna(how='all')
        falhas = []
        c_esc = next(c for n_, c in cands if n_ == nome)
        for _, r in pp.iterrows():                                        # (a) a piora que acusou some
            ref = 'V18S' if r.ref == 'V1.8' else 'E0'
            if r.get('fonte') == 'ana':                                   # acusada pela ANA: confere na ANA
                if ana is None:
                    continue
                ha = ana[ana.clima == cli].copy()
                ha['s_c'] = serie_de(ha, c_esc, var)
                tr, tcx = tabela(ha, f's_{ref}'), tabela(ha, 's_c')
            else:
                tr = tabela(h.assign(s_r=h[f's_{ref}']), 's_r', var == 'pr', modo == 'mensal').reindex(con)
                tcx = tc
            if comparar(tr, tcx, r.metrica)['pior']:
                falhas.append(f"{MET[r.metrica][0]} ainda pior que a {r.ref}" + (' (ANA)' if r.get('fonte') == 'ana' else ''))
        for m in mets:                                                    # (b) nada piora contra a V1.9
            if m in tc and comparar(ref19.reindex(con), tc, m)['pior']:
                falhas.append(f'{MET[m][0]} pior que a V1.9')
        if ana is not None and reg == 'Sul':                              # (c) ANA no Sul
            ha = ana[ana.clima == cli]
            if ha.codigo.nunique() >= MIN_EST:
                hh = ha.copy()
                hh['s_c'] = serie_de(hh, c_esc, var)
                ta, tb = tabela(hh, 's_V19S'), tabela(hh, 's_c')
                for m in mets:
                    if m in tb and comparar(ta, tb, m)['pior']:
                        falhas.append(f'ANA: {MET[m][0]} pior que a V1.9')
        dec.append({'regiao': reg, 'clima': cli, 'var': var, 'escolhido': nome, 'param': next(c for n_, c in cands if n_ == nome),
                    'entra': not falhas, 'motivo': '; '.join(falhas) if falhas else 'passa na conferência (a, b, c)'})
    return dec


def main():
    P = pares_todos()
    todas, decisoes = [], []
    blocos_var = [('pr', ['conv', 'auto'], MET_PR, 'diario'), ('u2', ['conv'], MET_U2, 'diario'),
                  ('esc', ['bacias'], MET_ESC, 'mensal')]
    ana = juntar(P, 'ana', 'pr')
    for var, fontes, mets, modo in blocos_var:
        xs = [juntar(P, f, var) for f in fontes]
        xs = [x for x in xs if x is not None]
        if not xs:
            continue
        x = pd.concat(xs, ignore_index=True)
        T3 = {e: tabela(x, f's_{e}', var == 'pr', modo == 'mensal') for e in ('E0', 'V18S', 'V19S')}
        pi = estratos_piora(T3, mets)
        if var == 'pr' and ana is not None:                    # a ANA também acusa piora (independente)
            TA = {e: tabela(ana, f's_{e}') for e in ('E0', 'V18S', 'V19S')}
            pa = estratos_piora(TA, MET_PR)
            if len(pa):
                pi = pd.concat([pi, pa.assign(fonte='ana')], ignore_index=True)
        if len(pi):
            if 'fonte' not in pi:
                pi['fonte'] = 'inmet' if var != 'esc' else 'bacias'
            pi['fonte'] = pi.fonte.fillna('inmet' if var != 'esc' else 'bacias')
            todas.append(pi.assign(var=var))
            decisoes += tratar(x, pi, mets, var, modo, ana if var == 'pr' else None)
        print(f'   {var}: {len(pi)} pioras; {sum(d["var"] == var for d in decisoes)} estratos avaliados', flush=True)
    escrever(todas, decisoes)
    return 0


def escrever(todas, decisoes):
    pi = pd.concat(todas, ignore_index=True) if todas else pd.DataFrame()
    pi.to_csv(os.path.join(SAIDA, 'V19_TRAT_PIORAS.csv'), index=False)
    nome_var = {'pr': 'precipitação', 'u2': 'velocidade do vento a 2 m', 'esc': 'escoamento'}
    L = [f'# V1.9: onde ainda piora e o tratamento individual (D35, emenda 10; {agora()}, Brasília)', '',
         'Regras fixadas antes dos resultados. Meses válidos: ≥ 90% dos dias com par e no máximo 3 dias seguidos sem par; '
         f'estação com ≥ {MIN_MESES} meses válidos; estrato com ≥ {MIN_EST} estações; sem as 22 estações reprovadas no D38. '
         'Piora = IC 95% inteiro do lado ruim (bootstrap de blocos de 2°). Nada é gravado.', '',
         '## Onde a V1.9 piora (contra a V1.8 ou a V1.7)', '']
    if len(pi):
        L += ['| Variável | Região | Clima | Referência | Métrica | Estações | Mudança (+ = pior) | IC 95% |', '|---|---|---|---|---|---|---|---|']
        for _, r in pi.iterrows():
            ref = r.ref + (' (ANA)' if r.get('fonte') == 'ana' else '')
            L.append(f"| {nome_var[r['var']]} | {r.regiao} | {r.clima} | {ref} | {MET[r.metrica][0]} | {r.n} | "
                     f"{r.d:+.3f} | {r.lo:+.3f} a {r.hi:+.3f} |")
    else:
        L.append('Nenhum estrato piora com IC inteiro do lado ruim.')
    L += ['', '## Tratamento por estrato', '']
    if decisoes:
        L += ['| Variável | Região | Clima | Candidato escolhido | Entra? | Motivo |', '|---|---|---|---|---|---|']
        for d in decisoes:
            L.append(f"| {nome_var[d['var']]} | {d['regiao']} | {d['clima']} | {d['escolhido'] or '—'} | "
                     f"{'**sim**' if d['entra'] else 'não (aviso)'} | {d['motivo']} |")
    L.append('')
    open(os.path.join(SAIDA, 'V19_TRATAMENTOS.md'), 'w', encoding='utf-8').write('\n'.join(L))
    aceitos = [{k: v for k, v in d.items() if k in ('regiao', 'clima', 'var', 'param')} for d in decisoes if d['entra']]
    json.dump({'aceitos': aceitos, 'quando': agora()}, open(os.path.join(SAIDA, 'V19_TRATAMENTOS.json'), 'w'),
              indent=1, ensure_ascii=False, default=float)
    print('\n'.join(L), flush=True)


# ---------------------------------------------------------------- teste sintético
def sintetico():
    rng = np.random.default_rng(3)
    datas = pd.date_range('2026-01-01', '2026-10-31')
    L = []
    for k in range(24):
        e = rng.gamma(0.5, 10, len(datas)) * (rng.random(len(datas)) < 0.5)
        e0 = e * 0.9 + rng.gamma(0.3, 0.5, len(datas))                  # V1.7: seca, com garoa
        v19 = e0 * 1.25                                                   # V1.9: passa do ponto
        L.append(pd.DataFrame({'codigo': f'a:{k}', 'data': datas, 'regiao': 'Sul', 'clima': 'úmido',
                               'lat': -24 - (k % 6) * 2.1, 'lon': -54 + (k // 6) * 2.1, 'e': e,
                               's_E0': e0, 's_V18S': e0 * 1.3, 's_V19S': v19}))
    x = pd.concat(L, ignore_index=True)
    # regra de dados: tirar 4 dias seguidos de um mês invalida o mês; 3 dias não
    y = x[x.codigo == 'a:0']
    v = meses_validos(y)
    assert len(v) == 10
    y2 = y[~y.data.between('2026-03-10', '2026-03-13')]
    assert (('a:0', pd.Period('2026-03', 'M')) not in meses_validos(y2)) and len(meses_validos(y2)) == 9
    y3 = y[~y.data.between('2026-03-10', '2026-03-12')]
    assert ('a:0', pd.Period('2026-03', 'M')) in meses_validos(y3)
    y4 = y[~y.data.between('2026-01-01', '2026-01-04')]                  # 4 dias no começo do mês: inválido
    assert ('a:0', pd.Period('2026-01', 'M')) not in meses_validos(y4)
    t19, t17 = tabela(x, 's_V19S'), tabela(x, 's_E0')
    assert len(t19) == 24 and t19.abs_vies.median() > 10 and {'csi', 'p99', 'kge_m'} <= set(t19)
    c = comparar(t17, t19, 'abs_vies')
    assert c['pior'] or c['d'] > 0
    assert aplicar_mu(x.head(3), 1.0).tolist() == x.head(3).s_V19S.tolist()
    assert np.allclose(aplicar_mu(x.head(50), 0.0), x.head(50).s_E0)
    assert np.allclose(aplicar_mu(x.head(50), 0.5), np.sqrt(x.head(50).s_E0 * x.head(50).s_V19S))
    t, k = garoa_param(x)
    g = aplicar_garoa(x, t, k)
    assert t in LIMIARES and abs(g.sum() / x.s_V19S.sum() - 1) < 1e-9
    assert abs((g >= t).mean() - (x.e >= 1).mean()) < 0.1
    pi = estratos_piora({'E0': t17, 'V18S': tabela(x, 's_V18S'), 'V19S': t19}, MET_PR)
    assert len(pi) and 'Sul' in set(pi.regiao)
    dec = tratar(x, pi, MET_PR, 'pr', 'diario')
    assert len(dec) == 1 and dec[0]['escolhido'] is not None and dec[0]['escolhido'] != 'μ = 1', dec
    # V1.9 passou do ponto: o escolhido tem de encolher o efeito (μ < 1) ou tirar a garoa
    assert dec[0]['escolhido'].startswith('μ') or dec[0]['escolhido'].startswith('garoa'), dec
    esc, con = metades(t19)
    assert set(esc).isdisjoint(con) and len(esc) + len(con) == 24
    print('✅ teste sintético do tratamento individual da V1.9 (regra de dados, métricas, piora, candidatos, metades): ok',
          flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('V19T_SINTETICO') != '1':
        sys.exit(main())
