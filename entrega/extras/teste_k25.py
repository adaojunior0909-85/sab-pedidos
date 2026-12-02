# Testes offline das funções puras da K25 (varredura total das 16 variáveis).
# Escrito em 02/12/2026: o cabeçalho do simular_K25.py cita um "teste_K25.py" que não estava no repositório.
# Fica na mesma pasta do K25_varredura_total.py (a raiz da entrega). Rodar:  python3 -I teste_k25.py
# Não importa o Earth Engine: importar o K25 não roda nada (o principal() só roda com __main__).
import os, sys
from datetime import datetime, timedelta, timezone
import numpy as np, pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__))
ns = {'__name__': 'k25_teste'}
exec(compile(open(os.path.join(AQUI, 'K25_varredura_total.py'), encoding='utf-8').read(), 'k25', 'exec'), ns)
falhas = 0
def confere(c, t):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + t); falhas += 0 if c else 1
BRT = timezone(timedelta(hours=-3))

# janela do motor (22h50-24h e 00h-01h)
mj = ns['minutos_ate_janela']
confere(mj(datetime(2026, 11, 15, 22, 50, tzinfo=BRT)) == 0 and mj(datetime(2026, 11, 15, 0, 30, tzinfo=BRT)) == 0,
        'janela: 22h50 e 00h30 estão dentro')
confere(mj(datetime(2026, 11, 15, 21, 50, tzinfo=BRT)) == 60, 'janela: 21h50 faltam 60 min')
confere(mj(datetime(2026, 11, 15, 1, 0, tzinfo=BRT)) == 21 * 60 + 50, 'janela: 01h00 já saiu; a próxima é 22h50')

# meses e lotes
m = ns['meses_do_intervalo'](2024, 2025)
confere(len(m) == 24 and m[0] == '2024-01' and m[-1] == '2025-12', 'meses_do_intervalo: 24 meses, de 2024-01 a 2025-12')
confere(ns['meses_a_fazer'](m[:3], ['2024-02']) == ['2024-01', '2024-03'], 'meses_a_fazer pula os feitos')
confere(ns['lotes'](list(range(5)), 2) == [[0, 1], [2, 3], [4]], 'lotes: o último fica menor')
a, b = ns['dividir']((-75.0, -35.0, -28.0, -23.0))
confere(a == (-75.0, -35.0, -28.0, -29.0) and b == (-75.0, -29.0, -28.0, -23.0), 'dividir: corta o bloco na latitude do meio')

# rota pela propriedade 'versao'
cr = ns['classificar_rota']
confere(cr('provisoria_gfs_v1.6') == 'GFS' and cr('falha_latencia_gfs') == 'GFS', 'rota GFS')
confere(cr('provisoria_era5_v1.7') == 'ERA5' and cr('V1_brdwgd') == 'BR-DWGD' and cr(None) == 'desconhecida',
        'rotas ERA5, BR-DWGD e sem versão')

# reducer agrupado por classe e soma de blocos
bruto = {'groups': [{'classe': 1, 'sum': [10, 2]}, {'classe': 3, 'sum': 5}]}
g = ns['ler_grupos'](bruto, ['n_pix', 'x'])
confere(g == {1: {'n_pix': 10, 'x': 2}, 3: {'n_pix': 5}}, 'ler_grupos: lista e escalar')
confere(ns['ler_grupos'](None, ['n']) == {}, 'ler_grupos: resposta vazia')
t = ns['somar_grupos']([{1: {'n_pix': 10, 'x': 2}}, {1: {'n_pix': 5, 'x': None}, 2: {'n_pix': 1, 'x': 1}}], ['n_pix', 'x'])
confere(t == {1: {'n_pix': 15.0, 'x': 2.0}, 2: {'n_pix': 1.0, 'x': 1.0}}, 'somar_grupos: soma por classe e ignora None')

# histogramas
h = np.ones(100)
confere(np.array_equal(ns['juntar_hist']([h, 2 * h]), 3 * h), 'juntar_hist soma os blocos')
p = ns['percentis_de_hist'](h, 0, 100, (50, 99))
confere(abs(p['p50'] - 49.5) < 1e-9 and abs(p['p99'] - 98.5) < 1e-9, 'percentis_de_hist: uniforme em [0, 100]')
confere(all(np.isnan(v) for v in ns['percentis_de_hist'](np.zeros(10), 0, 1, (50,)).values()), 'percentis: histograma vazio = nan')
q = np.zeros(100); q[::4] = 1
n, d = ns['degrau_quantizacao'](q, 0, 100)
confere(n == 25 and abs(d - 4.0) < 1e-9, 'degrau_quantizacao: bins ocupados de 4 em 4 = degrau 4')
confere(np.isnan(ns['degrau_quantizacao'](h, 0, 100)[1]), 'degrau_quantizacao: contínuo não tem degrau')
confere(ns['fracao_fora'](h, 0, 100, (0, 100)) == (0.0, 0.0),
        'fracao_fora: o bin que contém o limite não conta como fora (defeito 5 da v3)')
lo, hi = ns['fracao_fora'](h, 0, 100, (10, 90))
confere(abs(lo - 0.10) < 1e-9 and abs(hi - 0.10) < 1e-9, 'fracao_fora: 10% abaixo e 10% acima')

# razão dos desvios e viés (parte F)
rng = np.random.default_rng(1)
datas = pd.date_range('2026-01-01', '2026-01-31').strftime('%Y-%m-%d')
sab = pd.DataFrame({'pid': [1] * 31, 'data': datas, 'tmax_C': 30 + 2 * rng.standard_normal(31)})
sd_real = sab['tmax_C'].std()
ref = pd.DataFrame({'pid': [1], 'mes': [1], 'tmax_C_sd': [sd_real], 'tmax_C_m': [sab['tmax_C'].mean() - 0.5]})
r, v, n = ns['razao_e_vies'](sab, ref, 'tmax_C')
confere(abs(r - 1.0) < 1e-9 and abs(v - 0.5) < 1e-9 and n == 1, 'razao_e_vies: razão 1 e viés +0,5 °C')
r, v, n = ns['razao_e_vies'](sab.iloc[:5], ref, 'tmax_C')
confere(n == 0 and np.isnan(r), 'razao_e_vies: mês com menos de 10 dias não entra na razão')

# estatística (parte Z)
confere(ns['bootstrap_blocos']([2.0] * 20) == (2.0, 2.0), 'bootstrap: série constante, IC = a constante')
confere(all(np.isnan(x) for x in ns['bootstrap_blocos']([1.0] * 5)), 'bootstrap: série curta demais = nan')
dif, pv, na, nb = ns['permutacao'](np.zeros(10) + 5, np.zeros(10), n_rep=999)
confere(dif == 5.0 and abs(pv - 1 / 1000) < 1e-12 and (na, nb) == (10, 10), 'permutação: grupos separados, p = 1/(n+1)')
_, pv, _, _ = ns['permutacao']([1.0, 2.0, 3.0], [1.0, 2.0, 3.0], n_rep=999)
confere(pv == 1.0, 'permutação: grupos iguais, p = 1')
mod, ext, lim = ns['outliers_tukey']([1, 2, 3, 4, 5, 6, 7, 8, 100])
confere(mod == 1 and ext == 1 and lim == (-3.0, 13.0), 'Tukey: 100 é extremo; limites de 1,5 IQR')

# ETo FAO-56 em numpy (parte G)
eto, vpd = ns['eto_fao56_numpy'](np.array([32.0, 25.0]), np.array([20.0, 25.0]), np.array([60.0, 100.0]),
                                 np.array([2.0, 2.0]), np.array([22.0, 10.0]), np.array([38.0, 38.0]), 500.0)
es = (0.6108 * np.exp(17.625 * 32 / (32 + 243.04)) + 0.6108 * np.exp(17.625 * 20 / (20 + 243.04))) / 2
confere(abs(vpd[0] - es * 0.4) < 1e-9 and vpd[1] == 0.0, 'ETo: déficit de pressão de vapor = es (1 - UR/100); UR 100% dá 0')
confere(4.0 < eto[0] < 8.0 and 0.0 < eto[1] < eto[0], 'ETo: dia quente e seco entre 4 e 8 mm; dia úmido e nublado menor')

# veredito dos invariantes (parte C)
st, tx = ns['decidir_invariantes']({1: {'n_pix': 100, 'tmax_lt_tmin': 0, 'i_sm5_gt_sm100': 3}})
confere(st == 'OK' and 'informativos' in tx, 'invariantes: só informativo (i_) não reprova')
st, tx = ns['decidir_invariantes']({1: {'n_pix': 100, 'tmax_lt_tmin': 2}, 2: {'n_pix': 50, 'tmax_lt_tmin': 1}})
confere(st == 'FALHA' and '150 pixel-dias' in tx and 'tmax_lt_tmin 3' in tx, 'invariantes: soma as classes e reprova')

# emenda e detecção do simulador
confere(ns['folga_seam'](2.0, 3.0) == 1.5 and np.isnan(ns['folga_seam'](0, 1)) and np.isnan(ns['folga_seam'](None, 1)),
        'folga_seam: razão, e nan com zero ou ausente')
class Falso: SIMULADO = True
confere(not ns['ee_e_de_verdade'](Falso()) and ns['ee_e_de_verdade'](os), 'ee_e_de_verdade: recusa o simulador')

print('\nTODOS OS TESTES PASSARAM' if not falhas else f'\n{falhas} FALHA(S)'); sys.exit(1 if falhas else 0)
