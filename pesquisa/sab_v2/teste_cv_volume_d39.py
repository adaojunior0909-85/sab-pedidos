# [22/12/2026] Teste da versão de volume da validação cruzada do D39 (cv_volume_d39.py), escrito ANTES dela (regra 5), pelo
# "pode" do responsável de 22/12/2026 10:13:33 UTC, item (25). Critério (R-1 (a)): a saída tem de ser IGUAL à do
# cv_d39.validacao_cruzada com o limites_d39.interpolar: as mesmas linhas de erro, na mesma ordem e com os mesmos números (bit a
# bit), as mesmas escolhas e o mesmo candidato da grade. Os dois módulos de hoje são o gabarito e não mudam.
#
# [22/12/2026, nota datada] Na 1ª rodada com o código, a rede A2 (0,6° de lado) caía numa dobra só, e os casos de três
# candidatos davam o ValueError esperado nos dois lados; ela passou a 1,6° para ter mais de uma dobra. Entrou a parte p
# (processos). Na revisão do decisor-sab: os três candidatos davam os mesmos pesos (precipitação e temperatura mínima têm a mesma
# razão expoente/decaimento), tudo empatava e a escolha de dentro não era conferida; passaram a ser vento, a variável e radiação,
# com casos que exigem escolhas diferentes entre as dobras (A4) e um de candidato repetido (B12, empate da RB-1). Entraram as
# altitudes sem número (B13 a B15), em que o cv_d39 descarta a previsão NaN, e a infinita (B16), em que a previsão fica.
#
# Partes (sem argumento, todas): a (redes sintéticas pequenas, os 4 métodos, um ou mais candidatos, os 2 modos, com faltas,
# sítios de estações vizinhas, estações fora das dobras e poucas estações por dia); b (casos de borda e erros); c (escala: 1.500
# estações × 20 anos, uma passada, tempo e projeção). Sementes SÓ DE TESTE. Sem Earth Engine, sem rede, sem dado real, sem gravar.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_cv_volume_d39.py [a b p c]   (saída 0 só se tudo passar)
import copy
import os
import random
import sys
import time
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import cv_d39 as REF                                                                  # noqa: E402
import cv_volume_d39 as V                                                             # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import teste_limites_d39 as TL                                                        # noqa: E402

SEMENTE = 271828182                                   # só de teste
P, TN = 'precipitação', 'temperatura mínima do ar'
REGRAS = TL.REGRAS
RUINS = []


def diz(ident, p):
    print(f'{"FALHOU" if p else "PASSOU"}  [{ident}]' + (f'\n        {str(p)[:500]}' if p else ''), flush=True)
    if p:
        RUINS.append(ident)


def rede(semente, n, dias, lado, falta=0.15, fora=2, gemeas=0.15, var=P):
    rng = random.Random(semente)
    cad, di = [], []
    d0 = date(2003, 12, 20)
    for i in range(n):
        if cad and rng.random() < gemeas:
            p = rng.choice(cad)
            la, lo = p['latitude'] + rng.choice([0, 0.004, -0.006]), p['longitude'] + rng.choice([0, 0.003])
        else:
            la, lo = round(-15 + rng.uniform(0, lado), 4), round(-50 + rng.uniform(0, lado), 4)
        cad.append({'estação': f'{"É" if i % 11 == 3 else "E"}{rng.randrange(10 ** 5):05d}{i}', 'rede': 'ANA convencional',
                    'latitude': la, 'longitude': lo, 'altitude': round(rng.uniform(0, 1200), 1),
                    'região': rng.choice(['Norte', 'Sul', None])})
        for d in range(dias):
            x = rng.random()
            if x < falta:
                continue
            di.append({'estação': cad[-1]['estação'], 'rede': 'ANA convencional', 'variável': var, 'data': d0 + timedelta(days=d),
                       'valor': None if x > 0.995 else round(max(0.0, rng.gauss(2, 9)), 1) if var == P else round(rng.gauss(18, 4), 1),
                       'status_ana': None, 'horas_com_dado': None})
    guard = [c['estação'] for c in cad[:fora]]
    dob = LIM.dobras(cad, {'guardados': [{'estações': guard}]}, REGRAS)
    rng.shuffle(cad)
    return di, cad, dob


def confere(ident, di, cad, dob, var, metodo, candidatos, modo, regras=REGRAS, exige=None, mistas=False):
    def f():
        s = K.compactar(di)
        antes = {k: [x.tobytes() for x in v] for k, v in s.items()}
        ent = copy.deepcopy((cad, dob, candidatos, regras))
        erros = []
        for g in (lambda: REF.validacao_cruzada(di, cad, dob, var, 'nome', metodo, candidatos, regras, modo),
                  lambda: V.validacao_cruzada(s, cad, dob, var, 'nome', metodo, candidatos, regras, modo)):
            try:
                erros.append(g())
            except NotImplementedError:
                raise
            except Exception as e:                                                    # noqa: BLE001
                erros.append(type(e))
        esp, obt = erros
        if isinstance(esp, type) or isinstance(obt, type):
            return None if esp is obt and exige is esp else f'{esp} x {obt}'
        if exige:
            return f'esperava {exige}'
        if (cad, dob, candidatos, regras) != ent or any(x.tobytes() != y for k, v in s.items() for x, y in zip(v, antes[k])):
            return 'a entrada mudou'
        if (obt['escolhas'], obt['candidato_da_grade']) != (esp['escolhas'], esp['candidato_da_grade']):
            return f"escolhas: {obt['escolhas']} {obt['candidato_da_grade']} x {esp['escolhas']} {esp['candidato_da_grade']}"
        if mistas and len({x['candidato'] for x in esp['escolhas']}) < 2:
            return f"o caso não exerce a escolha: {esp['escolhas']}"
        li = list(obt['erros'].linhas())
        if len(li) != len(obt['erros']) or li != esp['erros']:
            i = next((j for j, (a, b) in enumerate(zip(esp['erros'], li)) if a != b), min(len(li), len(esp['erros'])))
            return f"{len(li)} erros x {len(esp['erros'])}; o {i}: {esp['erros'][i:i + 1]} x {li[i:i + 1]}"
        return None
    try:
        p = f()
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    diz(ident, p)


def parte_a():
    par = lambda v: [{'variável': v}]                                                 # noqa: E731
    tres = lambda v: [{'variável': 'velocidade do vento a 2 m'}, {'variável': v}, {'variável': 'radiação solar'}]    # noqa: E731
    for i, (n, dias, lado, falta) in enumerate([(24, 25, 2.5, 0.15), (30, 12, 1.6, 0.4), (14, 20, 5.0, 0.6)]):
        for var in (P, TN):
            di, cad, dob = rede(SEMENTE + i, n, dias, lado, falta, var=var)
            for metodo in ('IDW', 'ADW', 'IDW com altitude', 'ADW com altitude'):
                confere(f'A{i + 1} {var}, {metodo}, um candidato, blocos', di, cad, dob, var, metodo, par(var), 'blocos')
            confere(f'A{i + 1} {var}, ADW, três candidatos, blocos', di, cad, dob, var, 'ADW', tres(var), 'blocos')
            confere(f'A{i + 1} {var}, ADW, três candidatos, uma estação', di, cad, dob, var, 'ADW', tres(var), 'uma estação')
        confere(f'A{i + 1} IDW, um candidato, uma estação', di, cad, dob, TN, 'IDW', par(TN), 'uma estação')

    di, cad, dob = rede(SEMENTE + 100, 24, 8, 6.0, .3, var=TN)
    for modo in ('blocos', 'uma estação'):
        confere(f'A4 escolhas diferentes entre as dobras, {modo}', di, cad, dob, TN, 'ADW', tres(TN), modo, mistas=True)


def parte_b():
    di, cad, dob = rede(SEMENTE + 7, 12, 10, 1.5, 0.2)
    c = [{'variável': P}]
    confere('B1 variável sem nenhum dado', di, cad, dob, TN, 'IDW', [{'variável': TN}], 'blocos')
    confere('B2 nenhum candidato: ValueError', di, cad, dob, P, 'IDW', [], 'blocos', exige=ValueError)
    confere('B3 modo desconhecido: ValueError', di, cad, dob, P, 'IDW', c, 'outro', exige=ValueError)
    confere('B4 estação das dobras sem cadastro: ValueError', di, cad[1:] if cad[0]['estação'] in dob['grupo'] else cad[:-1],
            {**dob, 'grupo': {**dob['grupo'], 'ZZ': 1}}, P, 'IDW', c, 'blocos', exige=ValueError)
    um = {'grupo': {k: 0 for k in dob['grupo']}, 'sítios': dob['sítios']}
    confere('B5 uma dobra só: nada é previsto nos blocos', di, cad, um, P, 'IDW', c, 'blocos')
    confere('B6 uma dobra só e dois candidatos: ValueError', di, cad, um, P, 'IDW', c * 2, 'blocos', exige=ValueError)
    confere('B7 sem sítios', di, cad, {'grupo': dob['grupo']}, P, 'ADW', c, 'blocos')
    r = copy.deepcopy(REGRAS)
    r['interpolação']['vizinhas'] = 2
    confere('B8 duas vizinhas', di, cad, dob, P, 'ADW', c, 'blocos', regras=r)
    igual = [{**x, 'latitude': -15.0 + (i % 4) * 0.5, 'longitude': -50.0 + (i // 4) * 0.5, 'altitude': 10.0 * i}
             for i, x in enumerate(cad)]
    d2 = LIM.dobras(igual, {'guardados': []}, REGRAS)
    confere('B9 malha regular: empates de distância', di, igual, d2, P, 'ADW', c, 'blocos')
    confere('B10 malha regular, IDW com altitude, uma estação', di, igual, d2, P, 'IDW com altitude', c, 'uma estação')
    junta = [{**x, 'latitude': -15.0, 'longitude': -50.0 + (i // 3) * 0.7} for i, x in enumerate(cad)]
    confere('B11 mesma coordenada sem sítio (ZD-1)', di, junta, {'grupo': {x['estação']: i % 3 for i, x in enumerate(junta)},
                                                                    'sítios': []}, P, 'IDW com altitude', c, 'blocos')

    confere('B12 candidato repetido: empate, ganha o primeiro', di, cad, dob, P, 'ADW', c * 2, 'blocos')
    for k, (alt, met, cs) in enumerate([(float('nan'), 'IDW com altitude', c), ('nan', 'ADW com altitude', c + [{'variável': TN}]),
                                        (float('nan'), 'ADW com altitude', c + [{'variável': 'velocidade do vento a 2 m'}]),
                                        (float('inf'), 'ADW com altitude', c)]):
        meio = next(j for j, x in enumerate(cad) if x['estação'] in dob['grupo'])
        ruim = [{**x, 'altitude': alt} if j == meio else x for j, x in enumerate(cad)]
        confere(f'B{13 + k} altitude {alt!r} numa estação, {met}, {len(cs)} candidato(s)', di, ruim, dob, P, met, cs, 'blocos')


def parte_p():
    di, cad, dob = rede(SEMENTE + 3, 20, 10, 2.0)
    s, c = K.compactar(di), [{'variável': P}, {'variável': TN}]
    a, b = (V.validacao_cruzada(s, cad, dob, P, 'n', 'ADW', c, REGRAS, processos=n) for n in (1, 3))
    diz('PROCESSOS: 3 processos dão a mesma saída que 1', None if list(a['erros'].linhas()) == list(b['erros'].linhas())
        and len(a['erros']) and a['escolhas'] == b['escolhas'] and a['candidato_da_grade'] == b['candidato_da_grade'] else 'diferente')


def parte_c():
    def f():
        rng = np.random.default_rng(SEMENTE)
        n, dias = 1500, 20 * 365
        cad = [{'estação': f'{i:06d}', 'latitude': float(a), 'longitude': float(b), 'altitude': 100.0, 'região': 'Sul'}
               for i, (a, b) in enumerate(zip(rng.uniform(-30, -17, n).round(5), rng.uniform(-57, -44, n).round(5)))]
        s = {}
        dia = np.arange(728000, 728000 + dias, dtype=np.int32)
        for c in cad:
            q = rng.random(dias) > 0.1
            if rng.random() < 0.5:
                q[:rng.integers(dias // 2)] = False
            m = int(q.sum())
            s[('R', c['estação'], P)] = K.Serie(dia[q], rng.gamma(0.5, 10, m).round(1), np.full(m, K.AUSENTE, np.int16),
                                                np.full(m, K.AUSENTE, np.int16))
        dob = LIM.dobras([{**c, 'rede': 'R'} for c in cad], {'guardados': []}, REGRAS)
        t = time.time()
        o = V.validacao_cruzada(s, cad, dob, P, 'n', 'ADW', [{'variável': P}], REGRAS)
        dt = time.time() - t
        por = 1e6 * dt / len(o['erros'])
        print(f'        {len(o["erros"])} valores previstos em {dt:.1f} s: {por:.2f} microssegundos por valor; '
              f'100 milhões de valores: {por * 100 / 60:.1f} min de processador por passada')
        return None if por < 20 else f'{por:.1f} microssegundos por valor'
    try:
        p = f()
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    diz('ESCALA', p)


def main():
    pedidas = sys.argv[1:] or ['a', 'b', 'p', 'c']
    for x in pedidas:
        {'a': parte_a, 'b': parte_b, 'p': parte_p, 'c': parte_c}[x]()
    print(f'RESULTADO ({" ".join(pedidas)}): {"PASSOU" if not RUINS else f"NÃO PASSOU: {len(RUINS)} caso(s)"}')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
