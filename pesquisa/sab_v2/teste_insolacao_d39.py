"""Teste dos controles da insolação das convencionais (insolacao_d39.py, BI-1), escrito ANTES do código (regra 5). Dados
sintéticos. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_insolacao_d39.py"""
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import insolacao_d39 as IN            # noqa: E402
import leitura_volume_d39 as LV       # noqa: E402

OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:400])


RG = {'linha_reta_valores_iguais_seguidos': 20}
C = 'INMET convencional'
CAD = [{'estação': '83001', 'rede': C, 'latitude': -25.0},
       {'estação': '83002', 'rede': C, 'latitude': 0.0, 'guardada': True},
       {'estação': '83003', 'rede': C, 'latitude': None}]
K1, K2, K3 = [(c['rede'], c['estação']) for c in CAD]


def serie(inicio, valores, pulos=()):
    d0 = date.fromisoformat(inicio).toordinal()
    dias, v = [], []
    i = 0
    for x in valores:
        while i in pulos:
            i += 1
        dias.append(d0 + i)
        v.append(x)
        i += 1
    return LV.Insolacao(np.array(dias, np.int32), np.array(v, float))


def linhas_de(linhas, est):
    return [(l['data_inicial'], l['data_final'], l['dias'], l['código']) for l in linhas if l['estação'] == est]


def t_duracao():
    # FAO-56, eq. 34 (exemplo 9: 20° S em 3 de setembro → N = 11,7 h)
    confere('exemplo 9 da FAO-56', abs(IN.duracao_do_dia(-20.0, date(2001, 9, 3)) - 11.7) < 0.05,
            IN.duracao_do_dia(-20.0, date(2001, 9, 3)))
    j = date(2001, 1, 1).timetuple().tm_yday
    d = 0.409 * math.sin(2 * math.pi * j / 365 - 1.39)
    esp = 24 / math.pi * math.acos(-math.tan(math.radians(-25.0)) * math.tan(d))
    confere('eq. 34 na latitude e na data', abs(IN.duracao_do_dia(-25.0, date(2001, 1, 1)) - esp) < 1e-12)
    d0 = date(2000, 1, 1).toordinal()
    anos = IN._duracoes(-25.0, np.arange(d0, d0 + 800))
    confere('o dia do ano em cada ano (bissexto também)',
            all(abs(anos[i] - 24 / math.pi * math.acos(-math.tan(math.radians(-25.0)) * math.tan(0.409 * math.sin(
                2 * math.pi * date.fromordinal(d0 + i).timetuple().tm_yday / 365 - 1.39)))) < 1e-12 for i in range(800)))


def t_faixa():
    n = IN.duracao_do_dia(-25.0, date(2001, 1, 1))
    s = serie('2001-01-01', [n, n + 0.1, -0.1, 0.0, 5.0, np.nan])
    apr, linhas, resumo = IN.controla({K1: s}, CAD, RG)
    confere('igual a N fica; 0 fica; a falta fica', list(apr[K1].dia - s.dia[0]) == [0, 3, 4, 5], apr[K1].dia - s.dia[0])
    confere('acima de N e abaixo de 0 reprovados por faixa', linhas_de(linhas, '83001') == [('2001-01-02', '2001-01-03', 2,
                                                                                                'faixa')], linhas)
    l = linhas[0]
    confere('linha nas colunas do REPROVADOS', l['etapa'] == 'insolação' and l['variável'] == 'insolação'
            and l['rede'] == C and 'duração do dia' in l['motivo'], l)


def t_linha_reta():
    # 19 iguais passam; 20 reprovam; falta, 0 e reprovado são pulados (não quebram nem contam)
    s = serie('2001-03-01', [7.0] * 19 + [6.0])
    apr, linhas, _ = IN.controla({K1: s}, CAD, RG)
    confere('19 iguais ficam', not linhas and len(apr[K1].dia) == 20, linhas)
    valores = [7.0] * 10 + [0.0, np.nan, -1.0, 99.0] + [7.0] * 10 + [6.0, 7.0]
    s = serie('2001-03-01', valores, pulos={3})
    apr, linhas, _ = IN.controla({K1: s}, CAD, RG)
    ficou = [float(x) for x in apr[K1].valor]
    confere('20 iguais com 0, falta, reprovado e dia sem linha no meio: todos reprovados',
            ficou[0] == 0.0 and math.isnan(ficou[1]) and ficou[2:] == [6.0, 7.0], ficou)
    cods = {c for _a, _b, _n, c in linhas_de(linhas, '83001')}
    confere('códigos faixa e linha reta', cods == {'faixa', 'linha reta'}, linhas_de(linhas, '83001'))
    confere('contagem dos dias de linha reta', sum(n for _a, _b, n, c in linhas_de(linhas, '83001') if c == 'linha reta') == 20,
            linhas_de(linhas, '83001'))
    # 0 nunca é reprovado por este teste
    apr, linhas, _ = IN.controla({K1: serie('2001-03-01', [0.0] * 40)}, CAD, RG)
    confere('sequência de zeros fica', not linhas and len(apr[K1].dia) == 40, linhas)


def t_guardada_e_coordenada():
    s = serie('2001-01-01', [13.0, 5.0])
    apr, linhas, resumo = IN.controla({K2: s, K3: s}, CAD, RG)
    confere('a guardada passa pelo mesmo controle', linhas_de(linhas, '83002') == [('2001-01-01', '2001-01-01', 1, 'faixa')]
            and len(apr[K2].dia) == 1, linhas)
    confere('sem latitude: sem insolação aprovada, contada no resumo', K3 not in apr and resumo['sem_latitude'] == [K3], resumo)
    antes = s.valor.copy()
    confere('a entrada não muda', np.array_equal(antes, s.valor) and len(s.dia) == 2)


for t in (t_duracao, t_faixa, t_linha_reta, t_guardada_e_coordenada):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
