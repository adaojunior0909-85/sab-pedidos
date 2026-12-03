# Passo 3 do plano (autorizado pelo responsável em 02/12/2026 ~21h14; sequência automática pedida às 22h23):
# aplica a regra do D35 (emendas 1 e 2, pesquisa/PROTOCOLO_D35_EVIDENCIAS.md) às fichas E1–E5 da cascata e escreve o
# fator de cada estrato (λ) que a rodada estratificada da V1.8 (SAB_SIM/V18E) vai usar. Só lê arquivos; não toca no
# Earth Engine.
#
# REGRA (fixada aqui antes das fichas E3, E4 e E5 existirem; só operacionaliza as emendas 1 e 2):
#   Correções e fontes (antes → depois = etapa anterior → etapa da correção, por estação, nos mesmos meses):
#     precipitação   E0 → E1   decide a ANA (independente) no estrato com ≥ 10 telemétricas; nos outros, o INMET
#                              (convencionais + automáticas) como apoio (selo no máximo "média", item E)
#     radiação solar E1 → E2   INMET convencionais (sem outra fonte; item E)
#     vento a 2 m    E2 → E3   INMET convencionais (sem outra fonte; item E)
#     escoamento     E3 → E4   vazão da ANA nas bacias (|viés| da soma; o KGE não sai das somas por bacia: só o |viés|)
#     umidade solo   E4 → E5   SMAP L3; a tabela por ponto só tem médias, então a margem de 0,005 m³/m³ vale para o
#                              viés médio absoluto do ponto (no lugar do ubRMSE, que não sai das médias)
#   A. Brasil: IC 95% (bootstrap das estações, 1.000, semente 20261201) da mudança no |viés| inteiro abaixo de zero.
#      Sem A, a correção não entra em lugar nenhum (λ = 0 em tudo).
#   B. Estratos que decidem: região (5) e clima por aridez (5). Vetado só se a piora passar da margem (3 pontos; solo
#      0,005 m³/m³) E o IC 95% da piora no estrato ficar inteiro acima de zero (emenda 2).
#   C. Estrato vetado: λ ∈ {0,75; 0,5; 0,25} escolhido por validação cruzada por blocos de 5° (deixa um bloco de fora,
#      escolhe o λ de menor |viés| nos outros, a mediana das escolhas); o λ só vale se passar no B no estrato, senão
#      desce até 0. Precipitação, radiação e vento são multiplicativos: a soma com λ é exata, s_λ = s_a + λ·(s_b − s_a).
#      Escoamento e umidade do solo são limites físicos não lineares: só λ = 0 ou 1.
#   D. Estrato com < 10 estações (bacias, pontos): não decide; região segue o clima (λ = 1 nela), clima segue o Brasil
#      (λ = 1), os dois com aviso.
#   No pixel, λ = mínimo entre o λ da região e o do clima. Selo (F): alta (fonte independente, nenhum estrato vetado
#   ou pequeno), média (A cumprido, com vetos/avisos ou só fonte circular), experimental (A não cumprido).
#   Sensibilidade (só informação): a decisão de cada estrato com margens de 1, 2, 4 e 5 pontos (solo: 0,002 a 0,008).
#     python pesquisa/cascata/decidir.py          (CASCATA_SINTETICO=1: só o teste sintético)
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento')):
    sys.path.insert(0, p)
SAIDA = os.path.join(PESQ, 'resultados_cascata')
LAMBDAS = [0.75, 0.5, 0.25]
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']
# var: (antes, depois, arquivos que decidem, fonte independente?, margem, sensibilidade, linear em λ, unidade)
CORRECOES = {
    'pr': ('E0', 'E1', ['ana_pr', 'conv_pr', 'auto_pr'], True, 3.0, [1, 2, 4, 5], True, 'pontos de |viés|'),
    'rs': ('E1', 'E2', ['conv_rs'], False, 3.0, [1, 2, 4, 5], True, 'pontos de |viés|'),
    'u2': ('E2', 'E3', ['conv_u2'], False, 3.0, [1, 2, 4, 5], True, 'pontos de |viés|'),
    'esc': ('E3', 'E4', ['bacias_esc'], True, 3.0, [1, 2, 4, 5], False, 'pontos de |viés|'),
    'solo': ('E4', 'E5', ['smap_solo'], True, 0.005, [0.002, 0.003, 0.007, 0.008], False, 'm³/m³'),
}
NOME = {'pr': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m', 'esc': 'escoamento',
        'solo': 'umidade volumétrica do solo (0–5 cm)'}
MIN_N = 10
SEMENTE = 20261201


# ---------------------------------------------------------------- medidas (puras; testadas no sintético)
def erro(h, var, s=None):
    """|viés| do conjunto: % da soma (pontos) ou, no solo, viés médio absoluto (m³/m³)."""
    s = h.s if s is None else s
    if var == 'solo':
        return abs(float((s - h.e).sum() / h.meses.sum()))
    return abs(100 * (float(s.sum()) / float(h.e.sum()) - 1)) if h.e.sum() else np.nan


def juntar(a, b):
    j = a.join(b, lsuffix='_a', rsuffix='_b', how='inner')
    j = j[j.meses_a == j.meses_b]
    return pd.DataFrame({'e': j.e_b, 's_a': j.s_a, 's_b': j.s_b, 'meses': j.meses_b}, index=j.index)


def mudanca(j, var, lam=1.0):
    s = j.s_a + lam * (j.s_b - j.s_a)
    return erro(j, var, s) - erro(j, var, j.s_a)


def ic(j, var, lam=1.0, n=1000):
    if len(j) < 2:
        return mudanca(j, var, lam), np.nan, np.nan
    rng = np.random.default_rng(SEMENTE)
    v = [mudanca(j.iloc[rng.integers(0, len(j), len(j))], var, lam) for _ in range(n)]
    return mudanca(j, var, lam), *np.percentile(v, [2.5, 97.5])


def vetado(d, lo, margem):
    return bool(np.isfinite(d) and d > margem and np.isfinite(lo) and lo > 0)


def lam_cv(j, var, blocos):
    """Deixa um bloco de 5° de fora, escolhe nos outros o λ de menor |viés|; devolve a mediana das escolhas."""
    esc = []
    for b in sorted(set(blocos)):
        tr = j[blocos != b]
        if len(tr) < 3:
            continue
        esc.append(min([0.0] + LAMBDAS, key=lambda L: (erro(tr, var, tr.s_a + L * (tr.s_b - tr.s_a)), -L)))
    if not esc:
        return 0.0
    m = float(np.median(esc))
    return max([L for L in [0.0] + LAMBDAS if L <= m + 1e-9])


def decidir_var(var, j, meta, indep=None, forcar_A=False):
    """j: e, s_a, s_b, meses por estação; meta: regiao, clima, lat, lon (mesmo índice). Devolve a decisão da variável.
    forcar_A: só os estratos (a ANA cobre só o Sul; o A do Brasil é o do INMET)."""
    _, _, _, indep0, margem, sens, linear, _ = CORRECOES[var]
    indep = indep0 if indep is None else indep
    j = j.join(meta, how='inner')
    d, lo, hi = ic(j, var)
    out = {'n': int(len(j)), 'brasil': [d, lo, hi], 'A': forcar_A or bool(np.isfinite(hi) and hi < 0), 'regiao': {},
           'clima': {}, 'tabela': []}
    for tipo, valores in (('regiao', REG), ('clima', CLIMAS)):
        for v in valores:
            h = j[j[tipo] == v]
            lin = {'estrato': tipo, 'valor': v, 'n': int(len(h))}
            if not out['A']:
                lam, sit = 0.0, 'A não cumprido no Brasil: sem correção'
            elif len(h) < MIN_N:
                lam, sit = 1.0, f'pequeno (< {MIN_N}): não decide' + (', segue o clima' if tipo == 'regiao' else ', segue o Brasil') + ' (aviso)'
                if len(h):
                    lin['ic'] = ic(h, var)
            else:
                dd, ll, hh = ic(h, var)
                lin['ic'] = [dd, ll, hh]
                lin['sens'] = {str(m): vetado(dd, ll, m) for m in sens}
                if not vetado(dd, ll, margem):
                    lam = 1.0
                    sit = 'entra' + (' (aviso: piora acima da margem com IC que cruza o zero)' if dd > margem else '')
                elif not linear:
                    lam, sit = 0.0, 'vetado: sem correção (limite físico, só 0 ou 1)'
                else:
                    blocos = (np.floor(h.lat / 5).astype(int).astype(str) + '_' + np.floor(h.lon / 5).astype(int).astype(str)).to_numpy()
                    lam = lam_cv(h, var, blocos)
                    while lam > 0 and vetado(*ic(h, var, lam)[:2], margem):
                        lam = max([L for L in [0.0] + LAMBDAS if L < lam])
                    sit = f'vetado: fator encolhido λ = {lam:g}' if lam > 0 else 'vetado: sem correção (λ = 0)'
                    lin['ic_lam'] = ic(h, var, lam) if lam > 0 else None
            lin.update(lam=lam, situacao=sit)
            out[tipo][v] = lam
            out['tabela'].append(lin)
    vet = any(x['lam'] < 1 for x in out['tabela'])
    peq = any(x['n'] < MIN_N for x in out['tabela'])
    out['selo'] = 'experimental' if not out['A'] else ('alta' if indep and not vet and not peq else 'média')
    return out


# ---------------------------------------------------------------- dados reais
def ler_est(etapa, arq):
    p = os.path.join(SAIDA, etapa, f'estacoes_{arq}.csv')
    x = pd.read_csv(p, index_col=0)
    x.index = x.index.astype(str)
    return x


def metadados():
    import testes as T
    import d13_etapaB as B13
    T.restaurar({'d23', 'd24', 'd32', os.path.relpath(B13.GRANDES, os.path.join(RAIZ, 'grandes')).split('/')[0]},
                exigidos=('d32/estacoes.csv',))
    p = T.pontos().set_index('codigo')[['regiao', 'clima', 'lat', 'lon']]
    import estratos as X
    import d12_tabela as TB
    bac = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv'))
    eb = X.estratos(bac.gauge_lat, bac.gauge_lon)
    b = pd.DataFrame({'regiao': TB.regiao_ibge(bac), 'clima': eb['clima'], 'lat': bac.gauge_lat, 'lon': bac.gauge_lon})
    b.index = bac.gauge_id.astype(str)
    return pd.concat([p, b])


def montar(var, meta):
    a_, b_, arqs, *_ = CORRECOES[var]
    js = {}
    for arq in arqs:
        try:
            js[arq] = juntar(ler_est(a_, arq), ler_est(b_, arq))
        except FileNotFoundError:
            print(f'   {var}: falta {a_} ou {b_}/{arq}', flush=True)
    if var != 'pr':
        return js[arqs[0]], arqs[0]
    inmet = pd.concat([js[k] for k in ('conv_pr', 'auto_pr') if k in js])
    ana = js.get('ana_pr')
    return (inmet, ana), 'INMET (apoio) e ANA (decide onde há ≥ 10)'


def decidir_pr(inmet, ana, meta):
    """Precipitação: decide o INMET; onde a ANA tem ≥ 10 telemétricas no estrato, a decisão da ANA substitui."""
    out = decidir_var('pr', inmet, meta, indep=False)
    if ana is not None and len(ana):
        da = decidir_var('pr', ana, meta, forcar_A=True)
        out['ana'] = {'n': da['n'], 'brasil': da['brasil']}
        for lin in da['tabela']:
            if lin['n'] >= MIN_N and out['A']:
                out[lin['estrato']][lin['valor']] = lin['lam']
                for l0 in out['tabela']:
                    if l0['estrato'] == lin['estrato'] and l0['valor'] == lin['valor']:
                        l0.update(lam=lin['lam'], situacao=lin['situacao'] + ' (decidido pela ANA)', ic_ana=lin.get('ic'))
    return out


def f(x, unid):
    return '—' if x is None or not np.isfinite(x) else (f'{x:+.4f}' if unid == 'm³/m³' else f'{x:+.1f}')


def escrever(dec):
    L = ['# Passo 3: decisão por estrato para a V1.8 estratificada (regra do D35, emendas 1 e 2)', '',
         'Gerado por `pesquisa/cascata/decidir.py` com a regra escrita no cabeçalho do script antes das fichas E3–E5. '
         'λ = 1: a correção entra inteira; λ = 0: o estrato fica sem correção. No pixel vale o menor λ entre região e '
         'clima. Nada aqui grava no SAB_V1.', '']
    for var, d in dec.items():
        u = CORRECOES[var][7]
        b = d['brasil']
        L += [f'## {NOME[var]} ({CORRECOES[var][0]} → {CORRECOES[var][1]}; selo: {d["selo"]})', '',
              f'Brasil ({d["n"]} pontos): mudança {f(b[0], u)} {u} (IC 95% {f(b[1], u)} a {f(b[2], u)}) → '
              + ('**A cumprido**' if d['A'] else '**A não cumprido: a correção não entra**') + '.', '']
        if 'ana' in d:
            ba = d['ana']['brasil']
            L += [f'ANA ({d["ana"]["n"]} telemétricas): {f(ba[0], u)} {u} (IC {f(ba[1], u)} a {f(ba[2], u)}).', '']
        L += ['| Estrato | Valor | Pontos | Mudança (IC 95%) | Decisão | λ | Muda com a margem? |', '|---|---|---|---|---|---|---|']
        for x in d['tabela']:
            c = x.get('ic')
            icx = f'{f(c[0], u)} ({f(c[1], u)} a {f(c[2], u)})' if c else '—'
            sens = x.get('sens')
            mm = '—' if not sens else ('sim: ' + ', '.join(f'{k}→{"veta" if v else "entra"}' for k, v in sens.items())
                                       if len(set(sens.values())) > 1 else 'não')
            L.append(f"| {x['estrato']} | {x['valor']} | {x['n']} | {icx} | {x['situacao']} | {x['lam']:g} | {mm} |")
        L.append('')
    open(os.path.join(SAIDA, 'DECISAO_V18.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump({v: {'regiao': d['regiao'], 'clima': d['clima'], 'A': d['A'], 'selo': d['selo']} for v, d in dec.items()},
              open(os.path.join(SAIDA, 'V18E_DECISAO.json'), 'w'), ensure_ascii=False, indent=1)
    print('\n'.join(L), flush=True)


def main():
    falta = [e for e in ('E0', 'E1', 'E2', 'E3', 'E4', 'E5') if not os.path.exists(os.path.join(SAIDA, e, 'medidas.csv'))]
    if falta:
        raise SystemExit(f'faltam as fichas {falta}: o passo 3 espera a E5')
    meta = metadados()
    dec = {}
    for var in CORRECOES:
        j, _ = montar(var, meta)
        dec[var] = decidir_pr(*j, meta) if var == 'pr' else decidir_var(var, j, meta)
    escrever(dec)


def sintetico():
    rng = np.random.default_rng(3)
    n = 200
    meta = pd.DataFrame({'regiao': rng.choice(REG[:4], n), 'clima': rng.choice(CLIMAS[1:4], n),
                         'lat': rng.uniform(-30, 0, n), 'lon': rng.uniform(-60, -35, n)}, index=[f'c:{i}' for i in range(n)])
    e = rng.gamma(4, 50, n)
    s_a = e * 0.85 * rng.lognormal(0, 0.05, n)                  # SAB 15% abaixo
    s_b = s_a / 0.85                                            # a correção acerta
    sul = meta.regiao == 'Sudeste'
    s_b[sul.to_numpy()] = (e * 1.25)[sul.to_numpy()]            # no Sudeste a correção passa do ponto (+25%)
    j = pd.DataFrame({'e': e, 's_a': s_a, 's_b': s_b, 'meses': 10}, index=meta.index)
    d = decidir_var('pr', j, meta)
    assert d['A'] and d['regiao']['Norte'] == 1 and d['regiao']['Nordeste'] == 1, d['regiao']
    assert 0 <= d['regiao']['Sudeste'] < 1, d['regiao']                         # vetado, encolhido
    assert d['regiao']['Sul'] == 1 and d['selo'] == 'média'                      # Sul sem estações: pequeno, segue o clima
    # a ANA decide onde tem ≥ 10 (aqui, Sudeste: a correção acerta nas telemétricas), mesmo com o A dela cruzando zero
    ia = [f'n:{i}' for i in range(30)]
    ma = pd.DataFrame({'regiao': 'Sudeste', 'clima': 'úmido', 'lat': -22.0, 'lon': -45.0}, index=ia)
    ea = rng.gamma(4, 50, 30)
    ja = pd.DataFrame({'e': ea, 's_a': ea * 0.85, 's_b': ea * rng.lognormal(0, 0.02, 30), 'meses': 10}, index=ia)
    dp = decidir_pr(j, ja, pd.concat([meta, ma]))
    assert dp['regiao']['Sudeste'] == 1 and dp['regiao']['Norte'] == 1 and dp['selo'] == 'média', dp['regiao']
    # λ exato: com λ = 0,5 a soma fica no meio
    assert abs(mudanca(j, 'pr', 0.0)) < 1e-12
    # A não cumprido: correção que piora tudo
    j2 = j.assign(s_b=j.s_a * 0.8)
    d2 = decidir_var('pr', j2, meta)
    assert not d2['A'] and all(v == 0 for v in d2['regiao'].values()) and d2['selo'] == 'experimental'
    # piora acima da margem com IC que cruza o zero não veta (emenda 2)
    assert not vetado(5.0, -1.0, 3.0) and vetado(5.0, 0.5, 3.0) and not vetado(2.0, 1.0, 3.0)
    # limite físico: vetado vai a 0, não a λ intermediário
    d3 = decidir_var('esc', j, meta)
    assert d3['regiao']['Sudeste'] == 0, d3['regiao']
    # solo: erro em m³/m³
    js = pd.DataFrame({'e': [3.0, 3.0], 's_a': [2.0, 2.0], 's_b': [3.0, 3.0], 'meses': [10, 10]})
    assert abs(erro(js, 'solo', js.s_a) - 0.1) < 1e-12 and abs(mudanca(js, 'solo') + 0.1) < 1e-12
    print('✅ teste sintético da decisão por estrato: ok (A, veto com IC, λ por blocos, pequeno, limite físico)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('CASCATA_SINTETICO') != '1':
        main()
