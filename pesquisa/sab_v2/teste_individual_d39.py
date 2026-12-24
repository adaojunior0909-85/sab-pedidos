"""Teste do tratamento individual das células com veto (individual_d39.py; F-1 e P-0, item 6 do código único), só com dados inventados.
Rodar: python3 -I -B pesquisa/sab_v2/teste_individual_d39.py"""
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import compacto_d39 as CP  # noqa: E402
import individual_d39 as ID  # noqa: E402

TX, P = ID.TX, ID.P
OK, FALHAS = [0], [0]
PER = (('A', 1961, 1990), ('B', 1991, 2025))


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:700])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    confere(nome, False, 'sem erro')


def serie(dias, v):
    n = len(dias)
    return CP.Serie(np.asarray(dias, np.int32), np.asarray(v, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


VAZIO = {'Brasil': False, 'região': set(), 'clima': set()}
DIAS = np.arange(date(1980, 1, 1).toordinal(), date(2002, 1, 1).toordinal(), dtype=np.int32)
ANTES = DIAS < date(1991, 1, 1).toordinal()


def t_celula():
    v = {'Brasil': True, 'região': {'Sul'}, 'clima': {'Cfa', 'Af'}}
    confere('região e clima pedindo: vale a região', ID.celula('Sul', 'Cfa', v) == ('região', 'Sul'))
    confere('só o clima pede: vale o clima (também na região com menos de 10 unidades, que nunca pede por si)', ID.celula('Norte', 'Af', v) == ('clima', 'Af'))
    confere('só o Brasil pede: vale o Brasil', ID.celula('Norte', 'Aw', v) == ('Brasil', 'Brasil'))
    confere('nada pede: fica o método nacional', ID.celula('Sul', 'Cfa', VAZIO) is None)


def caso(viés_de, n=20, dobras=10, base=20.0, dias=DIAS):
    """n estações, uma por pixel, dobra i % 10; viés de cada método por estação dado por viés_de(nome, i)."""
    med = {f'E{i:02d}': serie(dias, np.full(len(dias), base)) for i in range(n)}
    erros = {m: {f'E{i:02d}': (dias, np.full(len(dias), float(viés_de(m, i)))) for i in range(n)} for m in ('ref', 'kri', 'ano')}
    pixel_de = {f'E{i:02d}': (i, 0) for i in range(n)}
    onde = {(i, 0): {'região': 'Sul' if i < 15 else 'Norte', 'clima': 'Cfa' if i % 2 else 'Af'} for i in range(n)}
    grupo = {f'E{i:02d}': i % dobras for i in range(n)}
    return med, erros, pixel_de, onde, grupo


def t_escolha():
    med, erros, pd, onde, grupo = caso(lambda m, i: {'ref': 1.0, 'kri': -0.4, 'ano': 0.6}[m])
    veto = {'A': {**VAZIO, 'região': {'Sul'}}, 'B': VAZIO}
    e = ID.escolher(TX, med, erros, pd, onde, grupo, veto, 'ref', PER)
    x = e['A'][('região', 'Sul')]
    confere('só as células com veto, no período do veto', list(e['A']) == [('região', 'Sul')] and e['B'] == {}, e)
    confere('o de menor |viés| (sem o sinal), nas dez e em cada dobra', x['dez'] == 'kri' and set(x['dobras'].values()) == {'kri'} and sorted(x['dobras']) == list(range(10)), x)
    confere('o |viés| de cada método, em °C na temperatura', abs(x['viés']['kri'] - 0.4) < 1e-9 and abs(x['viés']['ref'] - 1.0) < 1e-9 and x['unidades'] == 15, x)
    p = ID.escolher(P, med, erros, pd, onde, grupo, veto, 'ref', PER)['A'][('região', 'Sul')]
    confere('nas outras variáveis, em % da média medida', abs(p['viés']['kri'] - 2.0) < 1e-9, p)
    # a dobra 3 (E03 e E13) decide o contrário das outras: não entra na própria escolha
    med, erros, pd, onde, grupo = caso(lambda m, i: {'ref': 1.0, 'kri': 0.0 if i % 10 == 3 else 0.9, 'ano': 5.0 if i % 10 == 3 else 0.8}[m], n=20)
    veto = {'A': {**VAZIO, 'Brasil': True}, 'B': VAZIO}
    x = ID.escolher(TX, med, erros, pd, onde, grupo, veto, 'ref', PER)['A'][('Brasil', 'Brasil')]
    confere('mediana entre os pixels', x['dez'] == 'ano' and set(x['dobras'].values()) == {'ano'}, x)
    med, erros, pd, onde, grupo = caso(lambda m, i: {'ref': 1.0, 'kri': 0.1 if i < 11 else 2.0, 'ano': 0.5}[m], n=20)
    x = ID.escolher(TX, med, erros, pd, onde, {k: 0 if int(k[1:]) < 2 else 1 for k in grupo}, veto, 'ref', PER)['A'][('Brasil', 'Brasil')]
    confere('em cada dobra, só as outras: sem a dobra 0, a krigagem perde a maioria', x['dez'] == 'kri' and x['dobras'] == {0: 'ano', 1: 'kri'}, x)
    med, erros, pd, onde, grupo = caso(lambda m, i: 0.5)
    x = ID.escolher(TX, med, erros, pd, onde, grupo, veto, 'kri', PER)['A'][('Brasil', 'Brasil')]
    confere('empate: fica o nacional', x['dez'] == 'kri' and set(x['dobras'].values()) == {'kri'}, x)
    x = ID.escolher(TX, med, {**erros, 'ref': {k: (d, v + 0.1) for k, (d, v) in erros['ref'].items()}, 'kri': {k: (d, v + 0.2) for k, (d, v) in erros['kri'].items()},
                              'zzz': erros['ano']}, pd, onde, grupo, veto, 'kri', PER)['A'][('Brasil', 'Brasil')]
    confere('empate sem o nacional: a ordem da lista', x['dez'] == 'ano', x)


def t_dias():
    # os dias em comum: a krigagem só parece melhor nos dias em que as outras não previram
    med, erros, pd, onde, grupo = caso(lambda m, i: {'ref': 0.5, 'kri': 0.9, 'ano': 0.7}[m])
    for st, (d, v) in erros['kri'].items():
        v = v.copy()
        v[4000:] = -3.0                                                        # sozinha, a média ficaria perto de zero ou negativa
        erros['kri'][st] = (d, v)
        for m in ('ref', 'ano'):
            erros[m][st] = (erros[m][st][0][:4000], erros[m][st][1][:4000])
    veto = {'A': {**VAZIO, 'Brasil': True}, 'B': VAZIO}
    x = ID.escolher(TX, med, erros, pd, onde, grupo, veto, 'ref', PER)['A'][('Brasil', 'Brasil')]
    confere('a escolha usa os dias em comum dos métodos', x['dez'] == 'ref' and abs(x['viés']['kri'] - 0.9) < 1e-9, x)
    alt = {m: {st: (DIAS[6000:], np.ones(len(DIAS) - 6000)) if m != 'kri' else (DIAS[:6000], np.zeros(6000)) for st in med} for m in erros}
    x = ID.escolher(TX, med, alt, pd, onde, grupo, {'A': VAZIO, 'B': veto['A']}, 'ref', PER)['B'][('Brasil', 'Brasil')]
    confere('sem dia em comum no período: fica o nacional', x['dez'] == 'ref' and x['unidades'] == 0 and set(x['dobras'].values()) == {'ref'}, x)
    so = {m: {st: (d[:364], v[:364]) for st, (d, v) in y.items()} for m, y in erros.items()}
    x = ID.escolher(TX, med, so, pd, onde, grupo, veto, 'ano', PER)['A'][('Brasil', 'Brasil')]
    confere('QF-2: o pixel com menos de 365 dias não entra na escolha', x['unidades'] == 0 and x['dez'] == 'ano', x)
    sem = {**erros, 'nada': {}}
    x = ID.escolher(TX, med, sem, pd, onde, grupo, veto, 'ref', PER)['A'][('Brasil', 'Brasil')]
    confere('método sem nenhuma previsão na célula: fora da lista dela, sem derrubar os outros', x['unidades'] == 20 and 'nada' not in x['viés'], x)
    # duas estações no mesmo pixel: juntas, e só uma quando a outra é da dobra de fora
    med, erros, pd, onde, grupo = caso(lambda m, i: {'ref': 0.5, 'kri': [3.0, -3.0][i % 2], 'ano': 0.6}[m], n=2)
    pd = {'E00': (0, 0), 'E01': (0, 0)}
    x = ID.escolher(TX, med, erros, pd, onde, grupo, veto, 'ref', PER)['A'][('Brasil', 'Brasil')]
    confere('o pixel junta as estações dele; na dobra de uma, só a outra', x['unidades'] == 1 and x['dez'] == 'kri' and x['viés']['kri'] < 1e-9 and x['dobras'] == {0: 'ref', 1: 'ref'}, x)


def t_trocar():
    med, erros, pd, onde, grupo = caso(lambda m, i: {'ref': 1.0, 'kri': 0.25, 'ano': 0.5}[m], n=3)
    esc = {'A': {('Brasil', 'Brasil'): {'dez': 'kri', 'dobras': {0: 'kri', 1: 'ano', 2: 'ref'}}}, 'B': {}}
    veto = {'A': {**VAZIO, 'Brasil': True}, 'B': VAZIO}
    qual = ID.metodo_por_estacao(esc, veto, pd, onde, grupo)
    r = ID.trocar(erros['ref'], erros, qual, 'ref', PER)
    confere('por dobra: cada estação com o método que as outras nove escolheram, só no período com veto', [set(r[f'E0{i}'][1][ANTES].tolist()) for i in range(3)] ==
            [{0.25}, {0.5}, {1.0}] and all(set(r[k][1][~ANTES].tolist()) == {1.0} and np.array_equal(r[k][0], DIAS) for k in r), r)
    confere('a entrada não muda', set(erros['ref']['E00'][1].tolist()) == {1.0})
    r = ID.trocar(erros['ref'], erros, ID.metodo_por_estacao(esc, veto, pd, onde, None), 'ref', PER)
    confere('na rede guardada: o método das dez dobras', all(set(r[k][1][ANTES].tolist()) == {0.25} for k in r))


def t_mapa():
    reg = np.array([['Sul', 'Sul', None], ['Norte', 'Norte', 'Sul']], object)
    cli = np.array([['Cfa', 'Af', None], ['Af', 'Cfa', 'Cfa']], object)
    veto = {'A': {**VAZIO, 'região': {'Sul'}, 'clima': {'Af'}}, 'B': {**VAZIO, 'clima': {'Af'}}}
    esc = {'A': {('região', 'Sul'): {'dez': 'kri'}, ('clima', 'Af'): {'dez': 'ano'}}, 'B': {('clima', 'Af'): {'dez': 'ref'}}}
    cand = {n: {'nome': n, 'método': f'm{n}', 'candidato': {'c': n}} for n in ('ref', 'kri', 'ano')}
    t = ID.trocas(TX, esc, veto, reg, cli, 'ref', cand, PER)
    confere('uma troca por método e período, com os pixels dela; o nacional não é troca', [(x['nome'], x['método'], x['anos'], x['máscara'].tolist()) for x in t] ==
            [('ano', 'mano', (1961, 1990), [[False, False, False], [True, False, False]]), ('kri', 'mkri', (1961, 1990), [[True, True, False], [False, False, True]])], t)


def t_causas():
    confere('a lista das causas é a do §5, passo 1', ID.CAUSAS == ('falta de estações', 'serra', 'litoral', 'anos antigos', 'defeito de estação que o controle de qualidade não pegou'))
    ID.confere_causas({(TX, 'A', 'região', 'Sul'): 'serra'})
    erro('causa fora da lista: para', lambda: ID.confere_causas({(TX, 'A', 'região', 'Sul'): 'azar'}), 'azar')


for t in (t_celula, t_escolha, t_dias, t_trocar, t_mapa, t_causas):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU:', t.__name__, traceback.format_exc()[-900:])
print(f'{OK[0]} ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
