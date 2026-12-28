"""Dados inventados: as três listas do item (6) das cópias (listas_copias_d39.py), contra um oráculo escrito à parte e casos plantados.
Rodar: python3 -B pesquisa/sab_v2/teste_listas_copias_d39.py"""
import calendar, copy, csv, os, sys, tempfile
from datetime import date
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import compacto_d39 as K
import listas_copias_d39 as L
import regras_producao_d39 as RG
R = RG.regras()
P, TX, VT, RS = 'precipitação', 'temperatura máxima do ar', 'velocidade do vento a 2 m', 'radiação solar'
ANA, INMET, GHCN = R['duplicatas']['redes_da_ANA'][0], R['duplicatas']['redes_do_INMET'][0], R['duplicatas']['redes_do_GHCN'][0]
falhas = 0


def confere(cond, nome, extra=''):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + nome + ('' if cond else f'  {extra}'))
    falhas += not cond


def D(a, m, d):
    return date(a, m, d).toordinal()


def serie(dias, v, status=1, horas=K.AUSENTE):
    n = len(dias)
    return K.Serie(np.asarray(dias, np.int32), np.asarray(v, float), np.full(n, status, np.int16), np.full(n, horas, np.int16))


def cadastro(ks, **mais):
    return [dict({'rede': r, 'estação': e, 'latitude': -20.0 - 0.3 * i, 'longitude': -50.0, 'guardada': False}, **mais.get(e, {})) for i, (r, e) in enumerate(ks)]


def chuva(rng, n):
    return np.where(rng.random(n) < 0.45, np.round(rng.gamma(0.8, 12, n) + 0.6, 1), 0.0)


def meses(lidas, cad, limpo=None, pares=(), processos=1):
    return L.meses_copiados(lidas, cad, lidas if limpo is None else limpo, list(pares), R, processos)


def quais(linhas):
    return {(x['ano'], x['mês'], x['estação_a'], x['estação_b']) for x in linhas}


def t_dias_minimos():
    confere([L.dias_minimos(2001, 2), L.dias_minimos(2000, 2), L.dias_minimos(2001, 4), L.dias_minimos(2001, 1)] == [23, 24, 24, 25], '80% dos dias do mês: 23, 24, 24 e 25')


def t_plantados():
    rng = np.random.default_rng(1)
    dias = np.arange(D(2001, 1, 1), D(2002, 12, 31) + 1)
    a, b = chuva(rng, len(dias)), chuva(rng, len(dias))
    mes = lambda ano, m: (dias >= D(ano, m, 1)) & (dias <= D(ano, m, calendar.monthrange(ano, m)[1]))        # noqa: E731
    b[mes(2001, 3)] = a[mes(2001, 3)]                                                  # copiado inteiro
    m = mes(2001, 5)
    b[m] = a[m]
    b[np.flatnonzero(m)[7]] += 0.2                                                      # um dia diferente: não é
    m = mes(2001, 7)
    b[m] = a[m] + np.where(a[m] > 0, 0.04, 0)                                           # dentro da tolerância
    m = mes(2001, 9)
    b[m] = a[m] = 0.0                                                                   # seco: não é cópia
    m = mes(2001, 10)
    a[m] = 0.0
    a[np.flatnonzero(m)[[2, 9]]] = 20.0, 31.4
    b[m] = a[m]                                                                         # 2 dias com precipitação: só contado
    tem = np.ones(len(dias), bool)
    for quando, faltam in ((mes(2002, 1), 6), (mes(2002, 3), 7)):                      # 25 de 31 em comum serve; 24, não
        b[quando] = a[quando]
        tem[np.flatnonzero(quando)[:faltam]] = False
    ks = [(ANA, '1'), (ANA, '2')]
    lidas = {(ANA, '1', P): serie(dias, a), (ANA, '2', P): serie(dias[tem], b[tem])}
    antes = copy.deepcopy(lidas)
    achou, poucos = meses(lidas, cadastro(ks))
    confere(quais(achou) == {(2001, 3, '1', '2'), (2001, 7, '1', '2'), (2002, 1, '1', '2')}, 'os três meses plantados, e só eles', quais(achou))
    confere(poucos == {P: 1}, 'o mês idêntico com 2 dias de precipitação só é contado; o mês seco, nem isso', poucos)
    x = achou[0]
    com = int((a[mes(2001, 3)] > 0.5).sum())
    confere(set(x) == set(L.COLUNAS_MESES) and x['dias_em_comum'] == 31 and x['dias_com_precipitação'] == com and x['faixa'] == 'mais de 10 km' and
            33 < x['distância_km'] < 34 and x['da_rede_guardada'] == 'nenhuma', 'a linha: distância, dias e guardada', x)
    confere(achou[2]['dias_em_comum'] == 25, 'com dias faltando, os em comum', achou[2])
    confere(all(np.array_equal(antes[k].valor, lidas[k].valor) for k in lidas), 'a entrada não muda')
    guard, _p = meses(lidas, cadastro(ks, **{'2': {'guardada': True}}))
    confere({x['da_rede_guardada'] for x in guard} == {'uma'}, 'com uma guardada')
    fora, _p = meses(lidas, cadastro(ks), limpo={(ANA, '1', P): 0})
    confere(fora == [], 'a série que não ficou na grade nem na rede guardada não é testada')
    negativo = lidas[(ANA, '2', P)].valor.copy()
    q = np.flatnonzero((lidas[(ANA, '2', P)].dia >= D(2001, 3, 1)))[:8]
    negativo[q] = -5.0
    neg, _p = meses({**lidas, (ANA, '2', P): lidas[(ANA, '2', P)]._replace(valor=negativo)}, cadastro(ks))
    confere((2001, 3, '1', '2') not in quais(neg), 'precipitação negativa da ANA não é dia com dado')
    perto = cadastro(ks)
    perto[1].update(latitude=-20.005)
    confere({x['faixa'] for x in meses(lidas, perto)[0]} == {'até 1 km'}, 'a faixa até 1 km')


def t_ja_retirado():
    """O que a regra das cópias tirou não aparece: a série toda, ou os anos."""
    rng = np.random.default_rng(2)
    dias = np.arange(D(2001, 1, 1), D(2003, 12, 31) + 1)
    a = chuva(rng, len(dias))
    b = np.where(dias < D(2003, 1, 1), a, chuva(rng, len(dias)))
    b[dias >= D(2003, 11, 1)] = a[dias >= D(2003, 11, 1)]
    ks = [(ANA, '1'), (ANA, '2'), (ANA, '3')]
    lidas = {(ANA, '1', P): serie(dias, a), (ANA, '2', P): serie(dias, b), (ANA, '3', P): serie(dias, a)}
    par = lambda x, y, escopo, sai: {'variável': P, 'fonte_a': ANA, 'codigo_a': x, 'fonte_b': ANA, 'codigo_b': y, 'escopo': escopo, 'sai': f'{ANA}:{sai}'}   # noqa: E731
    pares = [par('1', '3', 'série', '3'), par('1', '2', 'anos: 2001, 2002', '2')]
    confere(quais(meses(lidas, cadastro(ks), pares=pares)[0]) == {(2003, 11, '1', '2'), (2003, 12, '1', '2')},
            'só os meses fora do que as cópias tiraram')
    confere(len(meses(lidas, cadastro(ks))[0]) == 36 + 26 + 26, 'sem as retiradas, todos os meses dos três pares')


def t_outras_variaveis():
    rng = np.random.default_rng(3)
    dias = np.arange(D(2001, 1, 1), D(2001, 6, 30) + 1)
    n = len(dias)
    t = np.round(rng.normal(28, 3, n), 1)
    t2 = np.round(rng.normal(28, 3, n), 1)
    fev, mai = (dias >= D(2001, 2, 1)) & (dias < D(2001, 3, 1)), (dias >= D(2001, 5, 1)) & (dias < D(2001, 6, 1))
    t2[fev] = t[fev]
    t[mai] = t2[mai] = 25.0                                                              # sensor parado nos dois
    rad = np.round(rng.uniform(8, 28, n), 1)
    rad2 = np.where(fev, rad + 0.04, np.round(rng.uniform(8, 28, n), 1))                 # metade do passo de 0,1 da outra
    lidas = {(INMET, 'A', TX): serie(dias, t), (GHCN, 'B', TX): serie(dias, t2), (INMET, 'A', VT): serie(dias, np.round(t / 10, 2)),
             (GHCN, 'B', VT): serie(dias, np.round(t2 / 10, 2)), (INMET, 'A', RS): serie(dias, rad), (GHCN, 'B', RS): serie(dias, rad2)}
    achou, poucos = meses(lidas, cadastro([(INMET, 'A'), (GHCN, 'B')]))
    confere({(x['variável'], x['mês']) for x in achou} == {(TX, 2), (VT, 2), (RS, 2)} and not poucos, 'nas outras variáveis; o sensor parado não entra',
            [(x['variável'], x['mês']) for x in achou])
    confere(all(x['dias_com_precipitação'] == '' for x in achou), 'sem dias de precipitação nas outras')
    nome = {(INMET, f'{INMET}|7', TX): 0, (GHCN, f'{GHCN}|7', TX): 0}
    dois = {(INMET, '7', TX): serie(dias, t), (GHCN, '7', TX): serie(dias, t2)}
    cad = cadastro([(INMET, f'{INMET}|7'), (GHCN, f'{GHCN}|7')])
    confere([(x['rede_a'], x['estação_a'], x['rede_b'], x['estação_b']) for x in meses(dois, cad, nome)[0]] == [tuple(sorted([(INMET, '7'), (GHCN, '7')])[0] + sorted([(INMET, '7'), (GHCN, '7')])[1])],
            'código repetido entre redes: o nome único volta ao código da rede', meses(dois, cad, nome)[0])


def oraculo(lidas):
    """Por força bruta, com dicionários."""
    val = {k[1]: dict(zip(s.dia.tolist(), s.valor.tolist())) for k, s in lidas.items()}
    es, out, poucos = sorted(val), set(), 0
    for i, a in enumerate(es):
        for b in es[i + 1:]:
            por = {}
            for d in val[a].keys() & val[b].keys():
                x = date.fromordinal(d)
                por.setdefault((x.year, x.month), []).append((val[a][d], val[b][d]))
            for (ano, m), v in por.items():
                nd = calendar.monthrange(ano, m)[1]
                if ano < 1961 or 10 * len(v) < 8 * nd or sum(abs(x - y) <= 0.05 + 1e-9 for x, y in v) < 0.99 * len(v):
                    continue
                com = sum(x > 0.5 or y > 0.5 for x, y in v)
                if com >= 5:
                    out.add((ano, m, a, b))
                elif com:
                    poucos += 1
    return out, poucos


def t_oraculo():
    rng = np.random.default_rng(4)
    dias = np.arange(D(1959, 11, 1), D(1963, 12, 31) + 1)
    mes_de = np.array([date.fromordinal(d).year * 12 + date.fromordinal(d).month for d in dias.tolist()])
    base = [chuva(rng, len(dias)) for _ in range(4)]
    for m in np.unique(mes_de)[::7]:                                                     # a 4ª base: meses com 1 a 4 dias de precipitação
        q = np.flatnonzero(mes_de == m)
        base[3][q] = 0.0
        base[3][rng.choice(q, rng.integers(1, 7), replace=False)] = np.round(rng.uniform(0.4, 9, 1), 1)
    base[3] = np.where(mes_de % 7 == mes_de[0] % 7, base[3], base[0])
    lidas = {}
    for e in range(28):
        v = chuva(rng, len(dias))
        for m in np.unique(mes_de):
            if rng.random() < 0.6:
                q = mes_de == m
                v[q] = base[rng.integers(3) if m % 7 != mes_de[0] % 7 else 3][q]
                if rng.random() < 0.3:                                                   # ruído em volta da tolerância
                    v[q] = np.maximum(0, v[q] + rng.choice([0, 0.04, 0.0499] if rng.random() < 0.7 else [0, 0, 0, 0.06], q.sum()))
        fica = rng.random(len(dias)) > rng.choice([0.0, 0.05, 0.2])
        lidas[(ANA, f'{e:02d}', P)] = serie(dias[fica], v[fica])
    cad = cadastro([k[:2] for k in lidas])
    certo, poucos = oraculo(lidas)
    um, p1 = meses(lidas, cad)
    confere(quais(um) == certo and p1.get(P, 0) == poucos and len(certo) > 300 and poucos > 0, f'igual ao oráculo ({len(certo)} meses-par, {poucos} com pouca precipitação)',
            (len(quais(um) ^ certo), p1, poucos))
    dois, p2 = meses(lidas, cad, processos=3)
    confere(dois == um and p1 == p2, 'com vários processos, a mesma lista na mesma ordem')


def t_graus_e_postos():
    ks = [(ANA, '1'), (ANA, '2'), (GHCN, '3')]
    cad = cadastro(ks, **{'2': {'latitude': -10.0, 'longitude': -50.0, 'guardada': True}, '3': {'latitude': -11.0, 'longitude': -51.0}})
    limpo = {(ANA, '2', P): 0, (GHCN, '3', TX): 0, (GHCN, '3', P): 0}
    g = L.graus_inteiros([(ANA, '1'), (ANA, '2'), (GHCN, '3'), (ANA, 'saiu')], cad, limpo)
    confere([(x['estação'], x['da_rede_guardada'], x['variáveis']) for x in g] == [('2', 'sim', P), ('3', 'não', f'{P}; {TX}')], 'graus inteiros: só as que ficaram', g)
    posto = lambda p, f, km: {'rede': ANA, 'posto': p, 'rede_do_par': INMET, 'convencional': '83', 'distância_km': km, 'faixa': f, 'dias_que_ficam': 900,      # noqa: E731
                              'dias_retirados': 0, 'dias_retirados_por_ano': {}}
    postos = [posto('1', 'mais de 10 km', 12.5), posto('2', 'mais de 10 km', 30.0), posto('4', 'mais de 10 km', 11.0), posto('5', 'de 1 a 10 km', 3.0), posto('6', 'mais de 10 km', 40.0)]
    pares = [{'variável': P, 'sai': f'{ANA}:2', 'escopo': 'anos: 1999'}, {'variável': P, 'sai': f'{ANA}:4', 'escopo': 'série'}, {'variável': TX, 'sai': f'{ANA}:1', 'escopo': 'série'}]
    r = L.postos_longe(postos, {(ANA, '1', P): 0, (ANA, '2', P): 0}, pares)
    confere([(x['posto'], x['situação']) for x in r] == [('1', 'fica'), ('2', 'saíram anos: 1999, pela regra das cópias'), ('4', 'saiu a série, pela regra das cópias'),
                                                         ('6', 'saiu por outro motivo')], 'AI-1 a mais de 10 km: a situação de cada posto', r)


def t_avisos_e_arquivos():
    rng = np.random.default_rng(5)
    dias = np.arange(D(2001, 1, 1), D(2001, 12, 31) + 1)
    a = chuva(rng, len(dias))
    lidas = {(ANA, 'SEGREDO1', P): serie(dias, a), (ANA, 'SEGREDO2', P): serie(dias, a)}
    cad = cadastro([(ANA, 'SEGREDO1'), (ANA, 'SEGREDO2')], SEGREDO2={'guardada': True, 'latitude': -10.0})
    fase = {'cadastro': cad, 'limpo': lidas, 'etapas': {'cópias': {'pares': [], 'graus_inteiros': [(ANA, 'SEGREDO2')]}}}
    l = L.listas(fase, lidas, None, R)
    av = L.avisos(l)
    confere([(x['conjunto'], x['contagem']) for x in av] == [(f'{P}, mais de 10 km', 12), (f'{P}, com uma da rede guardada', 12), ('', 1)], 'os avisos só com contagens', av)
    confere('SEGREDO' not in repr(av) and all(set(x) == {'assunto', 'conjunto', 'contagem', 'valor'} for x in av), 'sem código de estação nos avisos')
    pasta = tempfile.mkdtemp()
    L.grava(l, pasta)
    confere(sorted(os.listdir(pasta)) == ['LISTA_GRAUS_INTEIROS.csv', 'LISTA_MESES_COPIADOS.csv', 'LISTA_POSTOS_AI1_LONGE.csv'], 'os três arquivos, fora do prefixo QUADRO_')
    with open(os.path.join(pasta, 'LISTA_MESES_COPIADOS.csv'), encoding='utf-8', newline='') as f:
        confere(len(list(csv.DictReader(f))) == 12, 'com as linhas')
    vazia = L.listas({'cadastro': cad, 'limpo': lidas, 'etapas': {}}, {}, None, R)
    confere(L.avisos(vazia) == [] and vazia['meses'] == [], 'sem a etapa das cópias e sem séries: vazio, sem erro')


for t in (t_dias_minimos, t_plantados, t_ja_retirado, t_outras_variaveis, t_oraculo, t_graus_e_postos, t_avisos_e_arquivos):
    print(t.__name__)
    t()
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
