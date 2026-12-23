"""Teste dos pares de Angström e da radiação solar estimada (angstrom_d39.py; OQ-1, passos 2 e 3), escrito ANTES do código
(regra 5). Dados sintéticos. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_angstrom_d39.py"""
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import angstrom_d39 as AG              # noqa: E402
import grade_d39 as GR                 # noqa: E402
import insolacao_d39 as IN             # noqa: E402
import leitura_volume_d39 as LV        # noqa: E402
import regras_producao_d39 as REG      # noqa: E402

OK, FALHAS = [0], [0]
C, A = 'INMET convencional', 'INMET automática'
RS = 'radiação solar'


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:400])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    except Exception as e:  # noqa: BLE001
        confere(nome, False, repr(e))
        return
    confere(nome, False, 'sem erro')


RG = REG.regras()
REGIÃO = RG['regiões'][0]
D0 = date(2001, 1, 1).toordinal()
ND = 1100                                                                     # três anos: todos os meses, > 365 dias
A_V, B_V = 0.20, 0.55


def cad(est, rede, lat, lon, guardada=False, região=REGIÃO):
    return {'estação': est, 'rede': rede, 'latitude': lat, 'longitude': lon, 'região': região, 'guardada': guardada}


def monta():
    rng = np.random.default_rng(3)
    cadastro, insol, rs = [], {}, {}
    for i, lat in enumerate((-10.0, -12.0, -14.0, -16.0)):
        c, a = f'C{i}', f'A{i}'
        cadastro += [cad(c, C, lat, -50.0, guardada=(i == 3)), cad(a, A, lat + 0.005, -50.0)]   # ~0,56 km
        dias = np.arange(D0, D0 + ND, dtype=np.int32)
        n = IN._duracoes(lat, dias)
        h = rng.uniform(0, 1, ND) * n
        insol[(C, c)] = LV.Insolacao(dias, h)
        ra = np.array([GR.ra(lat, date.fromordinal(int(d)).timetuple().tm_yday) for d in dias])
        v = (A_V + B_V * h / n) * ra
        if i == 3:                                                            # par guardado com outra reta: não entra
            v = (0.6 + 0.1 * h / n) * ra
        rs[(A, a)] = LV.Insolacao(dias, v)
    cadastro.append(cad('A9', A, -10.0, -49.9))                               # a 11 km de C0: não é par
    dias = np.arange(D0, D0 + ND, dtype=np.int32)
    rs[(A, 'A9')] = LV.Insolacao(dias, np.full(ND, 15.0))
    cadastro.append(cad('C8', C, -20.0, -45.0))                               # sem piranômetro perto: só estimada
    insol[(C, 'C8')] = LV.Insolacao(np.array([D0, D0 + 40], np.int32), np.array([5.0, 0.0]))
    cadastro.append(cad('C7', C, -21.0, -45.0, região=None))
    insol[(C, 'C7')] = LV.Insolacao(np.array([D0], np.int32), np.array([5.0]))
    return cadastro, insol, rs


def t_pares():
    cadastro, insol, rs = monta()
    p = AG.pares(insol, rs, cadastro, RG)
    nomes = sorted({(x['convencional'], x['automática']) for x in p})
    confere('só os pares a ≤ 1 km, sem o guardado', nomes == [(f'{C}|C{i}', f'{A}|A{i}') for i in range(3)], nomes)
    x = p[0]
    d = x['data'].toordinal()
    confere('campos do par', x['região'] == REGIÃO and x['qc_convencional'] and x['qc_automática']
            and abs(x['distância_km'] - 0.556) < 0.01, x)
    i = d - D0
    confere('n, N e Ra do dia', x['insolação_h'] == insol[(C, 'C0')].valor[i]
            and x['N_h'] == IN.duracao_do_dia(-10.0, x['data'])
            and x['Ra_MJ_m2_d'] == GR.ra(-10.0, x['data'].timetuple().tm_yday)
            and x['Rs_MJ_m2_d'] == rs[(A, 'A0')].valor[i], x)
    confere('um registro por dia em comum', len(p) == 3 * ND, len(p))
    rs2 = dict(rs)
    s = rs[(A, 'A0')]
    v = s.valor.copy()
    v[:10] = np.nan
    rs2[(A, 'A0')] = LV.Insolacao(s.dia[:-5], v[:-5])
    confere('só dias com as duas séries', len(AG.pares(insol, rs2, cadastro, RG)) == 3 * ND - 15)


def t_estima():
    cadastro, insol, rs = monta()
    out = AG.calibra_e_estima(insol, rs, cadastro, RG, 'data nominal')
    cel = {(c['região'], c['mês']): c for c in out['células']}
    confere('a e b recuperados nas células com 3 pares', all(abs(cel[(REGIÃO, m)]['a'] - A_V) < 1e-9
                                                             and abs(cel[(REGIÃO, m)]['b'] - B_V) < 1e-9
                                                             for m in range(1, 13)), cel[(REGIÃO, 1)])
    e = out['estimada']
    confere('estimada para as convencionais com região, inclusive a guardada', sorted(e) == [(C, f'C{i}') for i in (0, 1, 2)]
            + [(C, 'C3'), (C, 'C8')], sorted(e))
    s = e[(C, 'C8')]
    n = IN.duracao_do_dia(-20.0, date.fromordinal(D0))
    esp = (A_V + B_V * 5.0 / n) * GR.ra(-20.0, 1)
    confere('Rs = (a + b n/N) Ra', abs(s.valor[0] - esp) < 1e-9 and list(s.dia) == [D0, D0 + 40], (s.valor, esp))
    confere('sem região: fora, contada', out['resumo']['sem_região'] == [(C, 'C7')], out['resumo'])
    erro('dia da insolação não conferido para', lambda: AG.calibra_e_estima(insol, rs, cadastro, RG, None), 'AN-6')
    erro('dia diferente do nominal para', lambda: AG.calibra_e_estima(insol, rs, cadastro, RG, 'dia anterior'), 'AN-6')
    outra = dict(rs)
    outra[(C, 'C0')] = rs[(A, 'A0')]
    confere('piranômetro é só o das automáticas', len(AG.pares(insol, outra, cadastro, RG)) == 3 * ND)


for t in (t_pares, t_estima):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
