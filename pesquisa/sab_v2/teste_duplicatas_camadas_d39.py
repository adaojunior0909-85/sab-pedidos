"""Teste sintético da DC-1 (duplicatas_camadas_d39.py): no teste das camadas B e C, entre a camada A e a B ou C, fica a A."""
import copy
from datetime import date, timedelta

import numpy as np

import duplicatas_camadas_d39 as DC
import duplicatas_d39 as REF
import teste_duplicatas_d39_precipitacao as TD

falhas = 0


def confere(nome, cond, extra=''):
    global falhas
    falhas += not cond
    print(('ok    ' if cond else 'FALHA ') + nome + ('' if cond else f'  {extra}'), flush=True)


class S:
    def __init__(self, dias):
        self.dia = np.array([d.toordinal() for d in dias])


CONV, TEL = REF_REDES = TD.REGRAS['duplicatas']['redes_da_ANA']
P = 'precipitação'
INI = date(2000, 1, 1)


def cenario(estacoes):
    """estacoes: [(rede, código, longitude, dias, fator)] -> (dup da função de hoje, series)."""
    diario, cad, series = [], [], {}
    for rede, cod, lon, n, fator in estacoes:
        cad.append({'rede': rede, 'estação': cod, 'latitude': -10.0, 'longitude': lon, 'operadora': ''})
        dias = [INI + timedelta(i) for i in range(n)]
        series[(rede, cod, P)] = S(dias)
        diario += [{'estação': cod, 'rede': rede, 'data': d, 'variável': P, 'valor': fator * float((i * 7) % 13),
                    'status_ana': '', 'horas_com_dado': None} for i, d in enumerate(dias)]
    return REF.duplicatas(diario, cad, [], [], TD.REGRAS), series


def saem(dup):
    return sorted((r['rede'], r['estação']) for r in dup['séries_retiradas'])


# 1. mesma rede: a B tem mais dias (a DF-1 tira a A); a DC-1 tira a B
dup, series = cenario([(CONV, 'A1', -50.0, 500, 1), (CONV, 'B1', -50.001, 800, 1)])
antes = copy.deepcopy(dup)
confere('gabarito: pela DF-1 sai a da camada A', saem(dup) == [(CONV, 'A1')], saem(dup))
camada = {(CONV, 'A1'): 'A', (CONV, 'B1'): 'B'}
out = DC.preferir_camada_a(dup, series, camada)
confere('DC-1: sai a B e fica a A, mesmo com menos dias', saem(out) == [(CONV, 'B1')], out['séries_retiradas'])
r = out['séries_retiradas'][0]
confere('retirada com as datas da série que sai e quem marcou',
        (r['data_inicial'], r['data_final'], r['marcado_por'], r['código']) ==
        (INI, INI + timedelta(799), f'{CONV}:A1', 'duplicata'), r)
p = out['pareamento'][0]
confere('pareamento com a regra DC-1', p['fonte_original'] == f'{CONV}:A1' and p['reprovada_por_este_par'] == f'{CONV}:B1'
        and p['regra_original'].startswith('DC-1'), p)
e = out['entre_camadas']
confere('número de casos: 1 par, 1 mudado', (e['pares'], e['mudados']) == (1, 1), e)
confere('não muda a entrada', dup == antes)

# 2. a A já tem mais dias: nada muda, o caso é contado
dup, series = cenario([(CONV, 'A1', -50.0, 800, 1), (CONV, 'B1', -50.001, 500, 1)])
out = DC.preferir_camada_a(dup, series, camada)
confere('A com mais dias: mesma retirada da DF-1, caso contado e não mudado',
        out['séries_retiradas'] == dup['séries_retiradas'] and
        (out['entre_camadas']['pares'], out['entre_camadas']['mudados']) == (1, 0), out['entre_camadas'])

# 3. convencional B × telemétrica A: hoje "A_DECIDIR"; no teste das camadas fica a A
dup, series = cenario([(CONV, 'B1', -50.0, 800, 1), (TEL, 'A2', -50.001, 500, 1)])
confere('gabarito: A_DECIDIR', dup['pareamento'][0]['fonte_original'] == REF.A_DECIDIR, dup['pareamento'])
out = DC.preferir_camada_a(dup, series, {(CONV, 'B1'): 'B', (TEL, 'A2'): 'A'})
confere('A_DECIDIR entre A e B: fica a A', saem(out) == [(CONV, 'B1')] and
        out['pareamento'][0]['fonte_original'] == f'{TEL}:A2', out['pareamento'])
confere('contagens sem o par A_DECIDIR', sum(c['pares_A_DECIDIR'] for c in out['contagens']) == 0, out['contagens'])

# 4. B × C e A × A: a DC-1 não toca
dup, series = cenario([(CONV, 'B1', -50.0, 500, 1), (CONV, 'C1', -50.001, 800, 1),
                       (CONV, 'A1', -40.0, 500, 1), (CONV, 'A2', -40.001, 800, 1)])
out = DC.preferir_camada_a(dup, series, {(CONV, 'B1'): 'B', (CONV, 'C1'): 'C', (CONV, 'A1'): 'A', (CONV, 'A2'): 'A'})
confere('B × C e A × A ficam como na DF-1', out['séries_retiradas'] == dup['séries_retiradas']
        and out['entre_camadas']['pares'] == 0, out['séries_retiradas'])

# 5. uma B duplicada de duas A: sai uma vez só; a C também sai
dup, series = cenario([(CONV, 'A1', -50.0, 500, 1), (CONV, 'B1', -50.001, 800, 1), (CONV, 'C1', -50.002, 900, 1)])
out = DC.preferir_camada_a(dup, series, {(CONV, 'A1'): 'A', (CONV, 'B1'): 'B', (CONV, 'C1'): 'C'})
confere('B e C saem uma vez cada; a A fica', saem(out) == [(CONV, 'B1'), (CONV, 'C1')], out['séries_retiradas'])

print('falhas:', falhas)
raise SystemExit(1 if falhas else 0)
