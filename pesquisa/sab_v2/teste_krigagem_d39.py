"""Teste sintético do concorrente de krigagem com covariáveis (LC-1 (v) e VG-1), escrito ANTES do código (regra 5). Campos
simulados de variograma conhecido; sementes e tolerâncias SÓ DESTE TESTE. Sem Earth Engine, sem rede, sem dado real.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Código da krigagem"): "escrever o concorrente de krigagem
com covariáveis pela LC-1 (v) e pelo VG-1 (D39 l.604 e rascunho l.532: resíduos da regressão das covariáveis em cada dia,
por variável, mês e dobra, 20 classes, mínimos quadrados com peso pelo número de pares e os limites gravados), com o teste
de um campo de variograma conhecido, e o satélite como covariável só na precipitação (IN-8)."

Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_krigagem_d39.py   (saída 0 só se tudo passar)
"""
import copy
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import cv_volume_d39 as CV                                                            # noqa: E402
import krigagem_d39 as KR                                                             # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import regras_producao_d39 as RP                                                      # noqa: E402

P, TX = 'precipitação', 'temperatura máxima do ar'
REGRAS = RP.regras()
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:500])


def gama_verdadeiro(h, c0, c, a, modelo):
    h = np.asarray(h, float)
    f = 1 - np.exp(-h / a) if modelo == 'exponencial' else np.where(h < a, 1.5 * h / a - 0.5 * (h / a) ** 3, 1.0)
    return np.where(h > 0, c0 + c * f, 0.0)


def pontos(n, semente, lado=9.0):
    rng = np.random.default_rng(semente)
    return np.stack([-25 + lado * rng.random(n), -55 + lado * rng.random(n)], axis=1)


def distancias(pos):
    return np.array([[LIM._haversine(tuple(a), tuple(b), REGRAS['raio_da_terra_km']) for b in pos] for a in pos])


def campo(pos, ndias, c0, c, a, semente):
    """ndias realizações de um campo gaussiano com o variograma exponencial c0, c, a (km)."""
    d = distancias(pos)
    cov = c * np.exp(-d / a) + c0 * np.eye(len(pos))
    L = np.linalg.cholesky(cov + 1e-10 * np.eye(len(pos)))
    return (L @ np.random.default_rng(semente).standard_normal((len(pos), ndias))).T


def serie(dias, valores):
    d = np.array(dias, np.int32)
    v = np.array(valores, float)
    n = len(d)
    return K.Serie(d, v, np.full(n, K.AUSENTE, np.int16), np.full(n, K.AUSENTE, np.int16))


# ---------------------------------------------------------------------------------------------- candidatos (LC-1 (v))
def t_candidatos():
    c = KR.candidatos(REGRAS, P)
    confere('8 candidatos, na ordem da LC-1: modelo × vizinhas × covariáveis',
            [(x['modelo'], x['vizinhas'], x['covariáveis']) for x in c]
            == [(m, n, cv) for m in ('exponencial', 'esférico') for n in (8, 16)
                for cv in (('altitude',), ('altitude', 'ERA5-Land'))], c)
    s = KR.candidatos(REGRAS, P, satélite=True)
    confere('com o satélite: as mesmas listas, com o CHIRPS', [x['covariáveis'] for x in s][:2]
            == [('altitude', 'CHIRPS'), ('altitude', 'ERA5-Land', 'CHIRPS')] and len(s) == 8, s[:2])
    try:
        KR.candidatos(REGRAS, TX, satélite=True)
        confere('satélite fora da precipitação: ValueError', False, 'não levantou')
    except ValueError:
        confere('satélite fora da precipitação: ValueError', True)


# ---------------------------------------------------------------------------------------------- ajuste do variograma
def t_ajuste():
    rk = REGRAS['krigagem']
    lim = rk['alcance_máximo_em_decaimentos'] * REGRAS['interpolação']['decaimento_km'][P]
    h = (np.arange(rk['classes']) + 0.5) * lim / rk['classes']
    n = np.full(len(h), 100.0)
    for modelo in ('exponencial', 'esférico'):
        c0, c, a = KR.ajusta(h, gama_verdadeiro(h, 0.2, 0.8, 120.0, modelo), n, modelo, h[0], h[-1])
        confere(f'{modelo}: pontos exatos, parâmetros exatos', abs(c0 - 0.2) < 1e-4 and abs(c - 0.8) < 1e-4
                and abs(a - 120.0) < 1e-2, (c0, c, a))
    c0, c, a = KR.ajusta(h, np.linspace(1.0, 0.4, len(h)), n, 'exponencial', h[0], h[-1])
    confere('limites: pepita e patamar ≥ 0, alcance entre o menor e o maior centro', c0 >= 0 and c >= 0
            and h[0] - 1e-9 <= a <= h[-1] + 1e-9, (c0, c, a))


def t_empate():
    """Esférico com o alcance entre o 1º e o 2º centro: a soma dos quadrados é igual numa faixa de alcances, e o último dígito
    da entrada não pode escolher o resultado."""
    h = (np.arange(20) + 0.5) * 80.0
    g = np.r_[.85, np.random.default_rng(1).normal(1, .02, 19)]
    n = np.full(20, 1000.0)
    r = [KR.ajusta(h, g * (1 + e * 1e-15), n, 'esférico', h[0], h[-1]) for e in range(4)]
    confere('empate do alcance: o mesmo resultado com a entrada mudada no 15º dígito',
            max(abs(a - b) for x in r[1:] for a, b in zip(x, r[0])) < 1e-9, r)


def t_campo_conhecido():
    pos = pontos(220, 1)
    ests = [f'S{i:03d}' for i in range(len(pos))]
    dias = [date(2001, 1, 1).toordinal() + i for i in range(31)] + [date(2002, 1, 1).toordinal() + i for i in range(31)]
    verdade = campo(pos, len(dias), 0.2, 0.8, 100.0, 2)
    alt = np.random.default_rng(3).uniform(0, 900, len(pos))
    y = verdade + 0.01 * alt + 20
    y_est = {(st): y[:, i] for i, st in enumerate(ests)}
    v = KR.variograma_empirico(y_est, {st: tuple(pos[i]) for i, st in enumerate(ests)},
                               {st: alt[i] for i, st in enumerate(ests)}, {}, ('altitude',), dias, P, REGRAS)
    h, g, n = v[1]                                                                    # janeiro
    confere('20 classes até o dobro do decaimento', len(h) == 20 and abs(h[0] - 10) < 1e-9 and abs(h[-1] - 390) < 1e-9,
            h[[0, -1]])
    confere('os pares contam todos os dias do mês', n.sum() % len(dias) == 0 and n.sum() > 0, n.sum())
    c0, c, a = KR.ajusta(h, g, n, 'exponencial', h[0], h[-1])
    confere('campo conhecido (resíduos padronizados, soma perto de 1): alcance ±30% e pepita/total ±0,08',
            abs(a - 100.0) <= 30.0 and abs(c0 / (c0 + c) - 0.2) <= 0.08 and 0.8 <= c0 + c <= 1.25, (c0, c, a))
    confere('só o mês com dias tem variograma', set(v) == {1}, set(v))


# ---------------------------------------------------------------------------------------------- previsão
def t_previsao():
    pos = pontos(30, 4, lado=3.0)
    alt = np.random.default_rng(5).uniform(0, 900, len(pos))
    tend = 2 + 0.005 * alt                                                            # só a tendência da altitude
    viz = [(tuple(pos[i]), float(tend[i]), [float(alt[i])]) for i in range(1, len(pos))]
    beta = KR.regressao(np.array([x[1] for x in viz]), np.array([x[2] for x in viz]))
    v = KR.preve(viz[:8], tuple(pos[0]), [float(alt[0])], beta, ('exponencial', 0.0, 1.0, 100.0), REGRAS)
    confere('tendência exata da altitude: previsão exata', abs(v - tend[0]) < 1e-9, (v, tend[0]))
    y = tend + np.random.default_rng(6).normal(0, 1, len(pos))
    viz = [(tuple(pos[i]), float(y[i]), [float(alt[i])]) for i in range(len(pos))]
    beta = KR.regressao(y, alt[:, None])
    v = KR.preve(viz[:8], tuple(pos[2]), [float(alt[2])], beta, ('exponencial', 0.0, 1.0, 100.0), REGRAS)
    confere('sem pepita, no próprio ponto a krigagem devolve o valor', abs(v - y[2]) < 1e-6, (v, y[2]))


# ---------------------------------------------------------------------------------------------- validação cruzada
def rede(var=TX, n=40, ndias=62, semente=7, precipitacao=False, era=False):
    pos = pontos(n, semente, lado=6.0)
    rng = np.random.default_rng(semente + 1)
    alt = rng.uniform(0, 900, n)
    d0 = date(2001, 1, 1).toordinal()
    dias = [d0 + i for i in range(ndias)]
    e = campo(pos, ndias, 0.1, 0.9, 150.0, semente + 2)
    sinal = rng.normal(0, 2, (ndias, 1)) + rng.normal(0, 3, (ndias, n))              # o ERA5 "vê" parte do sinal
    y = 25 - 0.006 * alt + e + (sinal if era else 0.0)
    if precipitacao:
        y = np.round(np.maximum(0.0, e * 4), 1)
    ests = [f'E{i:02d}' for i in range(n)]
    cad = [{'estação': st, 'rede': 'R', 'latitude': float(pos[i, 0]), 'longitude': float(pos[i, 1]), 'altitude': float(alt[i]),
            'região': 'Sul'} for i, st in enumerate(ests)]
    series = {('R', st, var): serie(dias, y[:, i]) for i, st in enumerate(ests)}
    cov = {'ERA5-Land': {st: serie(dias, sinal[:, i]) for i, st in enumerate(ests)}}
    dob = LIM.dobras(cad, None, REGRAS)
    return series, cad, dob, cov, dias


def t_validacao():
    series, cad, dob, cov, dias = rede()
    cands = KR.candidatos(REGRAS, TX)
    r = KR.validacao_cruzada(series, cad, dob, TX, 'krigagem', cands[:2], REGRAS, cov, 'blocos')
    confere('saída como a do cv_volume: erros, escolhas e candidato da grade', isinstance(r['erros'], CV.Erros)
            and len(r['escolhas']) == len(set(dob['grupo'].values())) and r['candidato_da_grade'] in (0, 1), r.keys())
    confere('todas as estações e todos os dias previstos', len(r['erros']) == len(cad) * len(dias), len(r['erros']))
    rmse = math.sqrt(np.mean([e * e for _st, (d, es) in r['erros'].por_estacao.items() for e in es.tolist()]))
    confere('erro menor que o desvio do campo (a krigagem usa as vizinhas)', rmse < 1.0, rmse)
    r2 = KR.validacao_cruzada(series, cad, dob, TX, 'krigagem', cands[:2], REGRAS, cov, 'blocos')
    confere('repete igual', all(np.array_equal(a[1], b[1]) for a, b in zip(r['erros'].por_estacao.values(),
                                                                          r2['erros'].por_estacao.values())))
    u = KR.validacao_cruzada(series, cad, dob, TX, 'krigagem', cands[:2], REGRAS, cov, 'uma estação')
    confere('uma estação de fora: todas previstas', len(u['erros']) == len(cad) * len(dias) and u['escolhas'] == r['escolhas'])


def t_sitio_e_faltas():
    series, cad, dob, cov, dias = rede(n=25, ndias=40)
    g = dict(cad[0], estação='Z9', latitude=cad[0]['latitude'] + 0.001)              # gêmea de E00, a ~0,1 km
    cad2 = cad + [g]
    series2 = dict(series)
    series2[('R', 'Z9', TX)] = series[('R', 'E00', TX)]
    dob2 = LIM.dobras(cad2, None, REGRAS)
    r = KR.validacao_cruzada(series2, cad2, dob2, TX, 'k', KR.candidatos(REGRAS, TX)[:1], REGRAS, cov, 'uma estação')
    e00 = np.abs(r['erros'].por_estacao['E00'][1]).mean()
    confere('GD-1: a gêmea do sítio não serve de treino (senão o erro seria quase 0)', e00 > 0.05, e00)
    cov3 = {'ERA5-Land': {st: serie(s.dia[:20], s.valor[:20]) for st, s in cov['ERA5-Land'].items()}}
    r = KR.validacao_cruzada(series, cad, dob, TX, 'k', [KR.candidatos(REGRAS, TX)[1]], REGRAS, cov3, 'blocos')
    confere('dia sem a covariável fica sem previsão', len(r['erros']) == len(cad) * 20, len(r['erros']))


def t_era_e_precipitacao():
    series, cad, dob, cov, dias = rede(era=True)
    cands = KR.candidatos(REGRAS, TX)
    r = KR.validacao_cruzada(series, cad, dob, TX, 'k', cands[:2], REGRAS, cov, 'blocos')
    confere('quando o ERA5-Land explica o sinal, a escolha de dentro usa a covariável', r['candidato_da_grade'] == 1,
            r['candidato_da_grade'])
    series, cad, dob, cov, dias = rede(var=P, precipitacao=True)
    r = KR.validacao_cruzada(series, cad, dob, P, 'k', KR.candidatos(REGRAS, P)[:1], REGRAS, cov, 'blocos')
    estimados = np.concatenate([es + np.array([series[('R', st, P)].valor[dias.index(int(x))] for x in d])
                                for st, (d, es) in r['erros'].por_estacao.items()])
    confere('precipitação nunca negativa', estimados.min() >= -1e-9 and (np.abs(estimados) < 1e-9).any(), estimados.min())


def main():
    for t in (t_candidatos, t_ajuste, t_empate, t_campo_conhecido, t_previsao, t_validacao, t_sitio_e_faltas, t_era_e_precipitacao):
        try:
            t()
        except Exception as e:                                                        # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('ERRO:', t.__name__, type(e).__name__, str(e)[:300])
            traceback.print_exc(limit=3)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
