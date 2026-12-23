"""Teste do valor do ERA5-Land e do CHIRPS no ponto (pontos_d39.py, LP-1), escrito ANTES do código (regra 5). Dados sintéticos.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_pontos_d39.py"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import limites_d39 as LIM            # noqa: E402
import pontos_d39 as PT              # noqa: E402

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
RAIO = 6371.0
OK, FALHAS = [0], [0]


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


GRADE = {'lat0': -20.0, 'lon0': -50.0, 'passo': 0.1}                       # centro do 1º ponto; linha 0 ao norte
NL, NC = 6, 7


def bilinear_a_parte(campo, lat, lon):
    i = (GRADE['lat0'] - lat) / GRADE['passo']
    j = (lon - GRADE['lon0']) / GRADE['passo']
    i0, j0 = int(math.floor(i + 1e-9)), int(math.floor(j + 1e-9))
    di, dj = i - i0, j - j0
    soma = peso = 0.0
    for a, b, w in ((i0, j0, (1 - di) * (1 - dj)), (i0, j0 + 1, (1 - di) * dj), (i0 + 1, j0, di * (1 - dj)),
                    (i0 + 1, j0 + 1, di * dj)):
        if 0 <= a < NL and 0 <= b < NC and not math.isnan(campo[a, b]):
            soma += w * campo[a, b]
            peso += w
    if peso > 1e-12:
        return soma / peso, 0.0
    melhor = None
    for a in range(NL):
        for b in range(NC):
            if not math.isnan(campo[a, b]):
                d = LIM._haversine((lat, lon), (GRADE['lat0'] - a * 0.1, GRADE['lon0'] + b * 0.1), RAIO)
                if melhor is None or d < melhor[1]:
                    melhor = (campo[a, b], d)
    return melhor if melhor else (math.nan, math.nan)


def t_bilinear():
    rng = np.random.default_rng(1)
    campo = rng.uniform(0, 30, (NL, NC))
    campo[2, 3] = np.nan
    campo[0, :3] = np.nan
    campo[1, :3] = np.nan
    lat = np.array([-20.23, -20.0, -20.05, -20.45, -20.031, -20.5, -20.2])
    lon = np.array([-49.71, -50.0, -49.95, -49.48, -49.93, -49.4, -49.6])
    v, d = PT.bilinear(campo, GRADE, lat, lon, RAIO)
    for k in range(len(lat)):
        e, ed = bilinear_a_parte(campo, lat[k], lon[k])
        confere(f'bilinear no ponto {k}', abs(v[k] - e) < 1e-9 and abs(d[k] - ed) < 1e-6, (v[k], e, d[k], ed))
    confere('plano é reproduzido', abs(PT.bilinear(np.add.outer(np.arange(NL) * 2.0, np.arange(NC) * 3.0), GRADE,
                                                  np.array([-20.17]), np.array([-49.63]), RAIO)[0][0]
                                      - (1.7 * 2 + 3.7 * 3)) < 1e-9)
    v, d = PT.bilinear(np.full((NL, NC), np.nan), GRADE, lat[:2], lon[:2], RAIO)
    confere('produto sem nenhum valor: sem covariável', np.isnan(v).all() and np.isnan(d).all())
    erro('ponto fora da área do produto é erro', lambda: PT.bilinear(campo, GRADE, np.array([-19.0]), np.array([-49.7]), RAIO),
         'fora')


def t_contas():
    cte = {'t2m_max': 303.15, 't2m_min': 293.15, 't2m': 298.15, 'td2m': 293.15, 'u10': 3.0, 'v10': 4.0, 'rs': 2.0e7,
           'pr': 0.012}
    brutos = {k: np.full((NL, NC), v) for k, v in cte.items()}
    brutos['rs'][:, :] = 2.0e7
    brutos['rs'][2, 2] = 0.0
    lat, lon = np.array([-20.22]), np.array([-49.78])
    out, dist = PT.era5_no_ponto(brutos, GRADE, lat, lon, RAIO)
    es = lambda t: 0.6108 * math.exp(17.27 * t / (t + 237.3))  # noqa: E731
    esp = {P: 12.0, TX: 30.0, TN: 20.0, VT: 5.0 * 0.748, RS: 20.0, UR: 100 * es(20.0) / es(25.0)}
    for var, e in esp.items():
        confere(f'{var}: conta da LP-1', abs(out[var][0] - e) < 1e-9, (out[var][0], e))
    confere('só as seis variáveis do SAB', sorted(out) == sorted(esp), sorted(out))
    # o vento é calculado em cada ponto do produto antes da bilinear
    brutos['u10'] = np.zeros((NL, NC))
    brutos['v10'] = np.zeros((NL, NC))
    brutos['u10'][2, 2], brutos['u10'][2, 3] = 6.0, -6.0
    brutos['u10'][3, 2], brutos['u10'][3, 3] = 6.0, -6.0
    out, _ = PT.era5_no_ponto(brutos, GRADE, np.array([-20.25]), np.array([-49.75]), RAIO)
    confere('vento: módulo antes da bilinear', abs(out[VT][0] - 6 * 0.748) < 1e-9, out[VT][0])
    # umidade pela temperatura e o ponto de orvalho já interpolados, limitada a 0–100
    brutos['td2m'] = np.full((NL, NC), 310.0)
    out, _ = PT.era5_no_ponto(brutos, GRADE, lat, lon, RAIO)
    confere('umidade limitada a 100', out[UR][0] == 100.0, out[UR][0])
    # sem a precipitação (dia sem as 24 horas): sem covariável na precipitação
    sem = {k: v for k, v in brutos.items() if k != 'pr'}
    out, _ = PT.era5_no_ponto(sem, GRADE, lat, lon, RAIO)
    confere('dia sem uma banda: sem a variável dela', P not in out and TX in out, sorted(out))


def t_posicao():
    PT.confere_posicao([0.1, 0, -180.05, 0, -0.1, 90.05], 'ERA5-Land')
    PT.confere_posicao([0.05, 0, -180.0, 0, -0.05, 50.0], 'CHIRPS')
    confere('posições esperadas passam', True)
    erro('ERA5-Land fora dos múltiplos de 0,1 para', lambda: PT.confere_posicao([0.1, 0, -180.0, 0, -0.1, 90.0], 'ERA5-Land'),
         'ERA5-Land')
    erro('CHIRPS fora das bordas de 0,05 para', lambda: PT.confere_posicao([0.05, 0, -180.025, 0, -0.05, 50.0], 'CHIRPS'),
         'CHIRPS')
    erro('passo errado para', lambda: PT.confere_posicao([0.25, 0, -180.0, 0, -0.25, 90.0], 'CHIRPS'), 'CHIRPS')


def t_janela():
    from datetime import date, datetime
    d = date(2001, 3, 1)
    h = PT.horas_da_janela(d)
    confere('24 horas', len(h) == 24 and len(set(h)) == 24, len(h))
    confere('de 11 UTC de D−1 a 10 UTC de D', h[0] == datetime(2001, 2, 28, 11) and h[-1] == datetime(2001, 3, 1, 10), h[:2])
    img = {t: np.full((2, 2), 0.001) for t in h}
    img[datetime(2001, 3, 1, 11)] = np.full((2, 2), 9.0)                     # fora da janela
    soma, faltam = PT.soma_precipitacao(img, d)
    confere('soma só as 24 horas', faltam == 0 and abs(soma[0, 0] - 0.024) < 1e-15, (soma, faltam))
    img[h[3]] = np.array([[-1.0, 0.002], [np.nan, 0.001]])
    soma, _ = PT.soma_precipitacao(img, d)
    confere('soma negativa vira zero depois de somar', soma[0, 0] == 0.0 and abs(soma[0, 1] - 0.025) < 1e-15, soma)
    confere('célula sem valor numa hora fica sem valor', np.isnan(soma[1, 0]), soma)
    del img[h[5]]
    soma, faltam = PT.soma_precipitacao(img, d)
    confere('faltando uma hora: sem ERA5-Land no dia', soma is None and faltam == 1, (soma, faltam))
    u = date(2026, 10, 31)
    confere('CHIRPS é o do dia D−1', PT.dia_do_chirps(date(2001, 3, 1), u) == date(2001, 2, 28))
    confere('D a partir de 02/01/1981', PT.dia_do_chirps(date(1981, 1, 1), u) is None
            and PT.dia_do_chirps(date(1981, 1, 2), u) == date(1981, 1, 1))
    confere('D até a data da última imagem', PT.dia_do_chirps(u, u) == date(2026, 10, 30)
            and PT.dia_do_chirps(date(2026, 11, 1), u) is None)


for t in (t_bilinear, t_contas, t_posicao, t_janela):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
