"""Teste das cópias a mais de 1 km (copias_d39.py; PROTOCOLO_D39, nota de 26/12/2026, nº 496), só com dados inventados.
Rodar: python3 -I -B pesquisa/sab_v2/teste_copias_d39.py"""
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import compacto_d39 as K  # noqa: E402
import copias_d39 as C  # noqa: E402
import duplicatas_d39 as REF  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

REGRAS = RG.regras()
P, TX, UR, VT, RS = RG.P, RG.TX, RG.UR, RG.VT, RG.RS
CONV, AUTO, ANA, TELE, GHCN = RG.INMET_C, RG.INMET_A, RG.ANA_C, RG.ANA_T, RG.GHCN_D
falhas = 0


def confere(nome, cond, extra=''):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + nome + ('' if cond else f'  {extra}'))
    falhas += not cond


def dias(ano0, ano1):
    return np.arange(date(ano0, 1, 1).toordinal(), date(ano1, 12, 31).toordinal() + 1)


def chuva(semente, d, molhados=0.3):
    g = np.random.default_rng(semente)
    v = np.where(g.random(len(d)) < molhados, np.round(g.gamma(0.8, 12.0, len(d)), 1), 0.0)
    return v


def serie(d, v, horas=None):
    n = len(d)
    return K.Serie(np.asarray(d, np.int64), np.asarray(v, float), np.full(n, K.AUSENTE, np.int16),
                   np.full(n, K.AUSENTE, np.int16) if horas is None else np.asarray(horas, np.int16))


def estacao(rede, cod, lat, lon, operadora=''):
    return {'rede': rede, 'estação': cod, 'latitude': lat, 'longitude': lon, 'operadora': operadora, 'código_OMM': '', 'código_ICAO': ''}


def mundo():
    """Duas regiões: perto de (-10, -40) as estações seguem o sinal `norte`; perto de (-25, -50), o sinal `sul`."""
    d = dias(1990, 1993)
    norte, sul = chuva(1, d), chuva(2, d)
    cad, ser = [], {}

    def poe(rede, cod, lat, lon, v, var=P, operadora='', quando=d):
        if not any(c['rede'] == rede and c['estação'] == cod for c in cad):
            cad.append(estacao(rede, cod, lat, lon, operadora))
        ser[(rede, cod, var)] = serie(quando, v)

    for base, lat, lon, sinal, nome in ((100, -10.0, -40.0, norte, 'n'), (200, -25.0, -50.0, sul, 's')):
        for i in range(6):
            g = np.random.default_rng(base + i)
            v = np.where(g.random(len(d)) < 0.1, chuva(base + 50 + i, d), sinal)     # 90% do sinal da região
            poe(ANA, f'{nome}{i}', lat + 0.2 * (i + 1), lon, v)
    return d, norte, sul, cad, ser, poe


def roda(cad, ser, vento=None, grade=None, camada=None, processos=1, fichas=()):
    grade = {(c['rede'], c['estação']) for c in cad} if grade is None else grade
    return C.copias(ser, vento or {}, cad, list(fichas), REGRAS, grade, camada=camada, processos=processos)


def t_serie_toda_acima_de_10_km():
    d, norte, _sul, cad, ser, poe = mundo()
    v = np.where(np.random.default_rng(9).random(len(d)) < 0.05, chuva(10, d), norte)
    poe(ANA, 'A', -10.0, -40.0, v)                                # a série é do norte
    poe(ANA, 'B', -25.0, -50.05, v.copy())                        # a mesma série posta no sul (posição errada)
    r = roda(cad, ser)
    confere('cópia da série toda acima de 10 km: sai a que não combina com as vizinhas', r['retirar'] == {(ANA, 'B', P): None},
            r['retirar'])
    par = r['pares'][0]
    confere('o par fica registrado com a distância, o escopo e as duas correlações',
            par['escopo'] == 'série' and par['dist_km'] > 1000 and par['fica'] == f'{ANA}:A' and par['r_fica'] > par['r_sai'], par)
    s2, _v = C.retirar(ser, {}, r['retirar'])
    confere('retirar(): a série que sai some; as outras não mudam', (ANA, 'B', P) not in s2 and (ANA, 'A', P) in s2 and len(s2) == len(ser) - 1)


def t_ate_10_km_e_ate_1_km():
    d, norte, _sul, cad, ser, poe = mundo()
    v = chuva(20, d)
    poe(CONV, 'I', -10.0, -40.0, v)
    poe(GHCN, 'G', -10.045, -40.0, v.copy())                      # 5 km: a preferência em vigor (fica a do INMET)
    w = chuva(21, d)
    poe(ANA, 'P', -25.0, -50.0, w)
    poe(ANA, 'Q', -25.003, -50.0, w.copy())                       # 0,3 km: é da etapa das duplicatas, não desta
    r = roda(cad, ser)
    confere('até 10 km vale a preferência em vigor, e até 1 km não é desta etapa', r['retirar'] == {(GHCN, 'G', P): None}, r['retirar'])


def t_precipitacao_dias_com_precipitacao():
    d, _n, _s, cad, ser, poe = mundo()
    v = chuva(30, d, molhados=0.02)                               # quase tudo seco: 99% iguais mesmo sem os dias com precipitação
    w = v.copy()
    molhados = np.flatnonzero(v > 0.5)
    w[molhados[::4]] += 3.0                                       # 25% dos dias com precipitação diferentes
    poe(ANA, 'E', -12.0, -45.0, v)
    poe(ANA, 'F', -13.0, -45.0, w)
    z = np.zeros(len(d))
    poe(ANA, 'Z1', -15.0, -45.0, z)
    poe(ANA, 'Z2', -16.0, -45.0, z.copy())
    r = roda(cad, ser)
    confere('menos de 90% de iguais nos dias com precipitação não é cópia; sem dia com precipitação também não', r['retirar'] == {}, r['retirar'])


def t_anos_copiados():
    d, _n, _s, cad, ser, poe = mundo()
    anos = np.array([date.fromordinal(int(x)).year for x in d])
    v = chuva(40, d)
    w = np.where(anos == 1991, v, chuva(41, d))
    poe(ANA, 'M', -12.0, -45.0, v)
    poe(ANA, 'N', -12.5, -45.0, w, quando=d)
    r = roda(cad, ser)
    sai = [(k, x) for k, x in r['retirar'].items()]
    confere('só o ano copiado sai, e só de uma das duas', len(sai) == 1 and sai[0][1] is not None and len(sai[0][1]) == 365 and
            set(date.fromordinal(int(x)).year for x in sai[0][1]) == {1991}, [(k, None if x is None else len(x)) for k, x in sai])
    confere('o escopo diz o ano', r['pares'][0]['escopo'] == 'anos: 1991', r['pares'])
    s2, _v = C.retirar(ser, {}, r['retirar'])
    k = sai[0][0]
    confere('a série que perde fica com os outros anos', len(s2[k].dia) == len(d) - 365 and len(s2[k].valor) == len(s2[k].horas) == len(s2[k].dia))


def t_minimos_e_tolerancia():
    d, _n, _s, cad, ser, poe = mundo()
    um = dias(1991, 1991)[:300]
    v = chuva(50, um)
    poe(ANA, 'H', -12.0, -45.0, v, quando=um)
    poe(ANA, 'J', -12.5, -45.0, v.copy(), quando=um)
    r = roda(cad, ser)
    confere('300 dias num ano (menos de 365 no total, 292 ou mais no ano) é cópia pelo ano', len(r['retirar']) == 1, r['retirar'])
    d2, _n, _s, cad, ser, poe = mundo()
    v = chuva(51, d2[:280])
    poe(ANA, 'H', -12.0, -45.0, v, quando=d2[:280])
    poe(ANA, 'J', -12.5, -45.0, v.copy(), quando=d2[:280])
    confere('280 dias em comum não bastam', roda(cad, ser)['retirar'] == {})
    for delta, copia in ((0.05, True), (0.1, False)):
        d3, _n, _s, cad, ser, poe = mundo()
        v = chuva(52, d3, molhados=0.5)
        poe(ANA, 'H', -12.0, -45.0, v)
        poe(ANA, 'J', -12.5, -45.0, np.where(v > 0.5, v + delta, v))
        confere(f'precipitação: diferença de {delta} mm {"é" if copia else "não é"} idêntica', bool(roda(cad, ser)['retirar']) == copia)
    d4, _n, _s, cad, ser, poe = mundo()
    g = np.random.default_rng(53)
    u = np.round(g.uniform(30, 90, len(d4)), 1)
    poe(CONV, 'U1', -12.0, -45.0, u, var=UR)
    poe(CONV, 'U2', -13.0, -45.0, u + 0.5, var=UR)
    confere('umidade relativa do ar: 0,5 ponto é idêntico (a triagem não perde o par)', len(roda(cad, ser)['retirar']) == 1)


def t_vento_e_radiacao():
    d, _n, _s, cad, ser, poe = mundo()
    g = np.random.default_rng(60)
    vel = np.round(g.uniform(0.5, 6, len(d)), 1)
    vento = {}
    for cod, lat in (('W1', -12.0), ('W2', -13.0)):
        poe(CONV, cod, lat, -45.0, vel * 0.75, var=VT)
        vento[(CONV, cod)] = K.Vento(d.astype(np.int64), vel.copy(), np.full(len(d), 10.0))
    r = roda(cad, ser, vento=vento)
    confere('velocidade do vento: compara a medida', len(r['retirar']) == 1, r['retirar'])
    (k, x), = r['retirar'].items()
    s2, v2 = C.retirar(ser, vento, r['retirar'])
    confere('retirar(): a série e a velocidade medida saem juntas', k not in s2 and k[:2] not in v2 and len(v2) == 1 and x is None)
    d, _n, _s, cad, ser, poe = mundo()
    rad = np.round(np.random.default_rng(61).uniform(5, 28, len(d)), 3)
    poe(CONV, 'R1', -12.0, -45.0, rad, var=RS)
    poe(CONV, 'R2', -13.0, -45.0, rad + 0.0004, var=RS)
    fichas = [{'rede': CONV, 'variável': RS, 'unidade': 'kJ m-2', 'passo': 1.0}]
    confere('radiação solar: tolerância pela metade do passo (TR-1)', len(roda(cad, ser, fichas=fichas)['retirar']) == 1)


def t_preferencia_no_vento_conta_o_diario():
    """Item (3), DF-1: "mais dias com dado" no vento são os do diário (22 horas ou mais), como nas duplicatas, não os da velocidade medida."""
    d = dias(1990, 1993)
    vel = np.round(np.random.default_rng(62).uniform(0.5, 6, len(d)), 1)
    alt = np.full(len(d), 10.0)

    def caso(diario_a, diario_b):
        _d, _n, _s, cad, ser, poe = mundo()
        vento = {(AUTO, 'A1'): K.Vento(d[100:].astype(np.int64), vel[100:].copy(), alt[100:]),
                 (AUTO, 'B1'): K.Vento(d.astype(np.int64), vel.copy(), alt)}                    # a B1 tem mais dias medidos
        cad += [estacao(AUTO, 'A1', -12.0, -45.0), estacao(AUTO, 'B1', -12.045, -45.0)]         # 5 km
        for cod, horas in (('A1', diario_a), ('B1', diario_b)):
            if horas is not None:
                ser[(AUTO, cod, VT)] = serie(d, vel * 0.75, horas)
        return roda(cad, ser, vento=vento)['retirar']
    cheias, falhas_b = np.full(len(d), 24), np.where(np.arange(len(d)) < 400, 20, 24)
    confere('vento: fica a de mais dias no diário com 22 horas ou mais', caso(cheias, falhas_b) == {(AUTO, 'B1', VT): None}, caso(cheias, falhas_b))
    confere('vento: série sem velocidade a 2 m no diário não tira a que tem', caso(cheias, None) == {(AUTO, 'B1', VT): None}, caso(cheias, None))


def t_correlacao_na_copia_de_um_ano():
    """Item (4), leitura do nº 498: a vizinha serve com 365 dias em comum com a série toda; o r usa os dias copiados, com 292 (293) ou mais."""
    def caso(tirar):
        d, norte, sul, cad, ser, poe = mundo()
        anos = np.array([date.fromordinal(int(x)).year for x in d])
        for k in list(ser):                                                                 # vizinhas com falhas em 1991
            furos = np.flatnonzero(anos == 1991)[:tirar]
            ser[k] = serie(np.delete(d, furos), np.delete(ser[k].valor, furos))
        em91 = anos == 1991
        poe(ANA, 'A', -10.0, -40.0, norte[anos < 1993].copy(), quando=d[anos < 1993])       # a do norte, com menos dias
        poe(ANA, 'B', -25.0, -50.05, np.where(em91, norte, sul))                            # o 1991 dela é o do norte
        return roda(cad, ser)
    r = caso(4)
    confere('cópia de um ano: 1% de falhas nas vizinhas não desliga a correlação', [k[1] for k in r['retirar']] == ['B'] and
            r['pares'][0]['regra'] == 'correlação com as 5 vizinhas da grade', (r['retirar'].keys(), r['pares']))
    r = caso(74)
    confere('cópia de um ano: vizinha com menos de 292 dos dias copiados não serve (vale o item 3)',
            r['pares'][0]['r_fica'] is None and [k[1] for k in r['retirar']] == ['A'], (r['retirar'].keys(), r['pares']))


def t_dc1_e_grade():
    d, _n, _s, cad, ser, poe = mundo()
    v = chuva(70, d)
    poe(CONV, 'I', -10.0, -40.0, v)
    poe(GHCN, 'G', -10.045, -40.0, v.copy())
    camada = {(CONV, 'I'): 'B', (GHCN, 'G'): 'A'}
    r = roda(cad, ser, camada=camada)
    confere('DC-1: no teste das camadas fica a da camada A', r['retirar'] == {(CONV, 'I', P): None}, r['retirar'])
    confere('DC-1: o caso é contado', r['entre_camadas']['pares'] == 1 and r['entre_camadas']['mudados'] == 1, r['entre_camadas'])
    d, norte, _s, cad, ser, poe = mundo()
    poe(ANA, 'A', -10.0, -40.0, norte.copy())
    poe(ANA, 'B', -25.0, -50.05, norte.copy())
    r = roda(cad, ser, grade=set())
    confere('sem vizinha da grade não há correlação: vale a regra até 10 km (mais dias; no empate, o menor código)',
            (ANA, 'B', P) in r['retirar'] and r['pares'][0]['r_fica'] is None, (r['retirar'], r['pares'][:1]))


def t_regra_ate_10_km_igual_a_das_duplicatas():
    """A preferência desta etapa é a mesma das duplicatas (duplicatas_d39), par a par, onde ela decide."""
    d = dias(1991, 1992)
    v = chuva(80, d)
    casos = [((ANA, '1', ''), (ANA, '2', ''), 0), ((ANA, '1', ''), (ANA, '2', ''), 30), ((CONV, '1', ''), (ANA, '2', 'INMET'), 0),
             ((AUTO, '1', ''), (GHCN, '2', ''), 0), ((ANA, '1', ''), (GHCN, '2', ''), 0), ((ANA, '1', ''), (TELE, '2', ''), 0),
             ((CONV, '82184', ''), (ANA, '152003', ''), 0)]
    for var, val in ((P, v), (TX, np.round(20 + v / 10, 1))):
        for (ra, ea, oa), (rb, eb, ob), corte in casos:
            if var == TX and TELE in (ra, rb):
                continue
            cad = [estacao(ra, ea, -10.0, -40.0, oa), estacao(rb, eb, -10.0, -40.0, ob)]
            ser = {(ra, ea, var): serie(d[corte:], val[corte:]), (rb, eb, var): serie(d, val)}
            diario = [x for k, s in ser.items() for x in K.linhas_da_serie(k, s)]
            ref = REF.duplicatas(diario, cad, [], [], REGRAS)['pareamento'][0]['fonte_original']
            obtido = C.preferida((ra, ea), (rb, eb), var, {(ra, ea): len(d) - corte, (rb, eb): len(d)},
                                 {(c['rede'], c['estação']): c for c in cad}, REGRAS)[0]
            esperado = REF._rot(obtido) if ref != REF.A_DECIDIR else REF.A_DECIDIR
            confere(f'preferência igual à das duplicatas: {ra} × {rb}, {var}, corte {corte}', ref == esperado,
                    (ref, REF._rot(obtido)))


def t_processos_e_entrada():
    d, norte, _sul, cad, ser, poe = mundo()
    poe(ANA, 'A', -10.0, -40.0, norte.copy())
    poe(ANA, 'B', -25.0, -50.05, norte.copy())
    antes = {k: s.valor.copy() for k, s in ser.items()}
    a, b = roda(cad, ser), roda(cad, ser, processos=3)
    confere('o mesmo resultado com 1 e com 3 processos', a['retirar'] == b['retirar'] and a['pares'] == b['pares'])
    confere('a entrada não muda', all(np.array_equal(antes[k], s.valor) for k, s in ser.items()))


def t_saida():
    d, norte, _sul, cad, ser, poe = mundo()
    poe(ANA, 'A', -10.0, -40.0, norte.copy())
    poe(ANA, 'B', -25.0, -50.0, norte.copy())
    r = roda(cad, ser)
    x, = r['séries_retiradas']
    confere('a tabela das retiradas, como a SR-1, com o número de dias', (x['estação'], x['rede'], x['variável'], x['teste'], x['dias']) ==
            ('B', ANA, P, 'cópias', len(d)) and x['data_inicial'] == date(1990, 1, 1) and x['data_final'] == date(1993, 12, 31), x)
    confere('estações com as duas coordenadas em graus inteiros, para o aviso', (ANA, 'B') in r['graus_inteiros'] and (ANA, 'A') in r['graus_inteiros'])


for t in (t_serie_toda_acima_de_10_km, t_ate_10_km_e_ate_1_km, t_precipitacao_dias_com_precipitacao, t_anos_copiados, t_minimos_e_tolerancia,
          t_vento_e_radiacao, t_preferencia_no_vento_conta_o_diario, t_correlacao_na_copia_de_um_ano, t_dc1_e_grade, t_regra_ate_10_km_igual_a_das_duplicatas, t_processos_e_entrada, t_saida):
    try:
        print(t.__name__)
        t()
    except Exception as e:  # noqa: BLE001
        confere(t.__name__, False, repr(e))
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
