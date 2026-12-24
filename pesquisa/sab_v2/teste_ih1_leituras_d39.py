# [24/12/2026] Teste das leituras da IH-1 (PROTOCOLO_D39 l.611: "blocos de 1° e 4° e o p de Benjamini e Hochberg só como
# leitura, com a decisão que muda marcada") na escolha do método, escrito ANTES do código (regra 5), pelo passo 3 do "pode" do
# responsável de 24/12/2026 07:41:11 UTC. Só dados inventados. O esperado sai de uma conta própria deste arquivo (numpy), que
# só usa do código o gerador de sorteios (random, a mesma semente).
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_ih1_leituras_d39.py   (saída 0 só se tudo passar)
import copy
import math
import os
import random
import sys
from datetime import date, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import decidir_volume_d39 as V                                                        # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import regras_producao_d39 as RP                                                      # noqa: E402
import teste_in4_d39 as TI                                                            # noqa: E402

PREC, TX = TI.PREC, TI.TX
DIAS = [date(2001, 1, 1) + timedelta(days=i) for i in range(4)]
FALHAS, OK = [], []
ANTIGAS = ('variável', 'concorrente', 'adversário', 'diferença', 'ic_inferior', 'ic_superior', 'p', 'p_holm', 'veredito', 'aviso', 'leitura')
NOVAS = [f'{k}_bloco_{g}' for g in (1, 4) for k in ('ic_inferior', 'ic_superior', 'p', 'p_holm', 'veredito')] + ['p_bh', 'veredito_bh', 'muda_com']


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:900])


def caso(semente, n, metodos, var=PREC, grade=0.7):
    """Erros constantes por estação (RMSE exato): a diferença de cada concorrente tem uma parte comum aos vizinhos."""
    g = np.random.default_rng(semente)
    la, lo = np.round(-20 + g.uniform(0, n ** 0.5 * grade, n), 4), np.round(-50 + g.uniform(0, n ** 0.5 * grade, n), 4)
    out = []
    dif = {}
    for m, (media, comum, propria) in metodos.items():
        zona = {}
        d = []
        for a, b in zip(la, lo):
            z = (math.floor(a / 3), math.floor(b / 3))
            zona.setdefault(z, g.normal(0, comum) if comum else 0.0)
            d.append(media + zona[z] + g.normal(0, propria))
        dif[m] = d
    for i in range(n):
        for m in ['referência', *metodos]:
            e = 10.0 if m == 'referência' else 10.0 + dif[m][i]
            for d in DIAS:
                out.append({'variável': var, 'método': m, 'estação': f'S{i:03d}', 'latitude': float(la[i]), 'longitude': float(lo[i]),
                            'região': None, 'data': d, 'erro': e})
    return out


# ---------------------------------------------------------------- a conta própria
def ic_p(dif, pos, graus, rd):
    blocos = {}
    for st in sorted(dif):
        blocos.setdefault((math.floor(round(pos[st][0] * 10 ** 6) / (graus * 10 ** 6)), math.floor(round(pos[st][1] * 10 ** 6) / (graus * 10 ** 6))),
                          []).append(dif[st])
    ch, rng = sorted(blocos), random.Random(rd['semente'])
    meds = np.array([np.median(np.concatenate([blocos[rng.choice(ch)] for _ in ch])) for _ in range(rd['sorteios'])])
    n = len(meds)
    p = min(1.0, 2 * min(((meds >= 0).sum() + 1) / (n + 1), ((meds <= 0).sum() + 1) / (n + 1)))
    return float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5)), float(p)


def holm(ps):
    o = np.argsort(ps, kind='stable')
    adj = np.minimum(1, np.maximum.accumulate([(len(ps) - k) * ps[i] for k, i in enumerate(o)]))
    out = np.empty(len(ps))
    out[o] = adj
    return out.tolist()


def bh(ps):
    return [min([1.0] + [q * len(ps) / sum(r <= q for r in ps) for q in ps if q >= p]) for p in ps]


def esperado(ls, regras, var):
    """{concorrente: {...}} sem satélite: a decisão e as três leituras."""
    rd = regras['decisão']
    pos = {x['estação']: (x['latitude'], x['longitude']) for x in ls}
    e = {(x['método'], x['estação']): abs(x['erro']) for x in ls if x['variável'] == var}
    ms = sorted({m for m, _s in e} - {'referência'})
    dif = {m: {s: e[(m, s)] - e[('referência', s)] for mm, s in e if mm == m} for m in ms}
    ordem = [c['nome'] for c in regras['concorrentes'] if c['variável'] == var]

    def decide(contas, ajusta):
        ps = ajusta([contas[m][2] for m in ms])
        passa = [m for m, p in zip(ms, ps) if contas[m][1] < 0 and p < rd['alfa_do_holm']]
        fica = min(passa, key=lambda m: (np.median(list(dif[m].values())), ordem.index(m))) if passa else None
        return dict(zip(ms, ps)), {m: 'troca' if m == fica else 'sem troca' if m in passa else 'referência' for m in ms}
    c = {g: {m: ic_p(dif[m], pos, g, rd) for m in ms} for g in (1.0, 2.0, 4.0)}
    out = {m: {'muda_com': []} for m in ms}
    base = decide(c[2.0], holm)[1]
    for nome, g, aj in (('', 2.0, holm), ('_bloco_1', 1.0, holm), ('_bloco_4', 4.0, holm), ('_bh', 2.0, bh)):
        ps, ver = decide(c[g], aj)
        for m in ms:
            if nome == '_bh':
                out[m].update({'p_bh': ps[m], 'veredito_bh': ver[m]})
            else:
                out[m].update({f'ic_inferior{nome}': c[g][m][0], f'ic_superior{nome}': c[g][m][1], f'p{nome}': c[g][m][2], f'p_holm{nome}': ps[m],
                               f'veredito{nome}': ver[m]})
            if ver[m] != base[m]:
                out[m]['muda_com'].append({'_bloco_1': 'bloco de 1°', '_bloco_4': 'bloco de 4°', '_bh': 'Benjamini e Hochberg'}[nome])
    return out


def igual(x, y):
    return all((abs(x[k] - v) < 1e-9) if isinstance(v, float) else x[k] == v for k, v in y.items())


def main():
    # 1. contra a conta própria, em casos sorteados; cada leitura tem de mudar a decisão em algum deles
    mudam, n = set(), 0
    for semente in range(24):
        n_est = 25 + 5 * (semente % 6)
        ls = caso(semente, n_est, {'A': (-0.25, 0.5, 0.3), 'B': (-0.15, 0.2, 0.5), 'C': (-0.2, 0.0, 0.6)})
        r = TI.com_ordem(['referência', 'A', 'B', 'C'])
        r['decisão']['sorteios'] = 200
        a, b = LIM.decidir(ls, r), V.decidir(TI.objetos(ls), r)
        confere(f'1 caso {semente}: volume = listas', repr(a) == repr(b))
        esp = esperado(ls, r, PREC)
        for x in a:
            confere(f'1 caso {semente} {x["concorrente"]}: a decisão e as leituras', igual(x, esp[x['concorrente']]), (x, esp[x['concorrente']]))
            mudam |= set(x['muda_com'])
            n += 1
    confere('1 os casos cobrem as três leituras que mudam a decisão', mudam == {'bloco de 1°', 'bloco de 4°', 'Benjamini e Hochberg'}, mudam)

    # 2. colunas: as antigas na frente e iguais; as novas em toda comparação da família
    confere('2 as colunas novas', all([k for k in x if k not in ANTIGAS] == NOVAS for x in a), list(a[0]))

    # 3. só leitura: outra lista de blocos não muda nada do que decide
    r2 = copy.deepcopy(r)
    r2['decisão']['blocos_de_leitura_graus'] = [3.0]
    c = LIM.decidir(ls, r2)
    so = lambda xs: [{k: v for k, v in x.items() if k in ANTIGAS} for x in xs]                                # noqa: E731
    confere('3 a decisão não depende dos blocos de leitura', so(a) == so(c) and 'p_bloco_3' in c[0] and 'p_bloco_1' not in c[0], c[0])

    # 4. satélite (MS-1): leituras contra o mesmo adversário; a linha "só leitura" não entra na família nem leva as colunas
    r4 = TI.com_ordem(['referência', 'IDW', 'ADW', 'CHIRPS'])
    r4['decisão'].update(satélite={'variável': PREC, 'método': 'CHIRPS'}, sorteios=200)
    ls = caso(3, 40, {'IDW': (-0.5, 0.1, 0.2), 'ADW': (-0.9, 0.1, 0.2), 'CHIRPS': (-1.6, 0.1, 0.2)})
    a, b = LIM.decidir(ls, r4, marcados=[]), V.decidir(TI.objetos(ls), r4, marcados=[])
    confere('4 volume = listas', repr(a) == repr(b))
    por = {(x['concorrente'], bool(x.get('leitura'))): x for x in a}
    s = por[('CHIRPS', False)]
    confere('4 o satélite entra, e nas três leituras também', s['adversário'] == 'ADW' and {s[k] for k in ('veredito', 'veredito_bloco_1', 'veredito_bloco_4',
            'veredito_bh')} == {'troca'} and s['muda_com'] == [], s)
    confere('4 a família das leituras tem 3 comparações', abs(por[('CHIRPS', False)]['p_holm_bloco_4'] - 3 * s['p_bloco_4']) < 1e-12, s)
    confere('4 a linha só de leitura fica como era', list(por[('CHIRPS', True)]) == ['variável', 'concorrente', 'adversário', 'diferença', 'ic_inferior',
            'ic_superior', 'p', 'p_holm', 'veredito', 'leitura'], por[('CHIRPS', True)])

    # 5. concorrente sem dia em comum: p = 1 e sem IC em todas as leituras; a família conta com ele
    ls = caso(5, 30, {'A': (-1.0, 0.1, 0.2)})
    ls += [{**x, 'método': 'Z', 'data': x['data'] + timedelta(days=100)} for x in ls if x['método'] == 'A']
    r5 = TI.com_ordem(['referência', 'A', 'Z'])
    r5['decisão']['sorteios'] = 200
    a = {x['concorrente']: x for x in LIM.decidir(ls, r5)}
    z = a['Z']
    confere('5 sem dia em comum', z['ic_superior_bloco_1'] is None and z['p_bloco_4'] == z['p_bh'] == 1.0 and z['muda_com'] == [] and 'aviso' in z, z)
    confere('5 a família conta com ele', abs(a['A']['p_holm_bloco_1'] - 2 * a['A']['p_bloco_1']) < 1e-12 and abs(a['A']['p_bh'] - 2 * a['A']['p']) < 1e-12, a['A'])

    # 6. as regras de produção já trazem os blocos de leitura da l.611, e nada delas muda
    rd = RP.regras()['decisão']
    confere('6 regras de produção', rd['blocos_de_leitura_graus'] == [1.0, 4.0] and rd['bloco_graus'] == 2.0 and rd['sorteios'] == 2000, rd)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas ({n} comparações contra a conta própria)')
    return 1 if FALHAS else 0


if __name__ == '__main__':
    sys.exit(main())
