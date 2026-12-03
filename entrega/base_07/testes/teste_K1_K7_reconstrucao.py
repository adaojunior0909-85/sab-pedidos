# Teste SINTÉTICO (sem Earth Engine) das contas da reconstrução K1-K7 (validacoes/K1_K7_reconstrucao.py).
# Regra 5 do CLAUDE.md: teste sintético antes dos dados reais. Cada conferência usa dados com a resposta conhecida.
#     python3 testes/teste_K1_K7_reconstrucao.py
import importlib.util
import math
import os
import sys
import tempfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
os.environ['K1K7_SAIDA'] = tempfile.mkdtemp(prefix='k1k7_')
spec = importlib.util.spec_from_file_location('k1k7', os.path.join(AQUI, '..', 'validacoes', 'K1_K7_reconstrucao.py'))
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)          # __name__ != '__main__': nada roda, nada fala com o Earth Engine
os.makedirs(K.PASTA, exist_ok=True)

falhas = []
n_ok = 0


def confere(cond, msg):
    global n_ok
    if cond:
        n_ok += 1
    else:
        falhas.append(msg)
        print('FALHA:', msg)


rng = np.random.default_rng(1)

# ---- ETS: valor conhecido. a=2 acertos, b=1 falso alarme, c=1 perda, d=6 → aleat=0,9; ETS=(2-0,9)/(4-0,9)
prev = np.array([5, 5, 5, 0, 0, 0, 0, 0, 0, 0])
obs = np.array([5, 5, 0, 5, 0, 0, 0, 0, 0, 0])
confere(abs(K.ets(prev, obs, 1.0) - (2 - 0.9) / (4 - 0.9)) < 1e-12, 'ETS de referência')
confere(abs(K.ets(obs, obs, 1.0) - 1.0) < 1e-12, 'ETS perfeito = 1')

# ---- fatores de chuva: V1.0 explode com o GFS seco, V1.5 não; os dois com teto 5
confere(abs(float(K.fator_v10(2.0, 0.0)) - 5.0) < 1e-12, 'V1.0 com GFS seco bate no teto 5')
confere(abs(float(K.fator_v15(0.2, 0.0)) - 3.0) < 1e-12, 'V1.5: (0,2+0,1)/(0+0,1) = 3')
confere(abs(float(K.fator_v15(1.0, 1.0)) - 1.0) < 1e-12, 'V1.5 neutro')

# ---- correção da V1.3: aditiva e amplitude mínima de 1 °C preservando a média
tx, tn = K.correcao_tmax_v13(np.array([30.0, 20.2]), np.array([20.0, 20.0]), 1.0, 0.0, 1.0, 0.0)
confere(abs(tx[0] - 31) < 1e-12 and abs(tn[0] - 21) < 1e-12, 'V1.3 soma a diferença das médias')
confere(abs((tx[1] - tn[1]) - 1.0) < 1e-12 and abs((tx[1] + tn[1]) / 2 - 21.1) < 1e-12, 'V1.3 amplitude mínima')

# ---- K1d: a conta certa (ponderada) x a conta errada (soma ponderada / contagem simples)
# Estado com 10 pixels A de área 1 e valor 20, e 1 pixel B de área 0,1 (borda) e valor 40.
lin = [{'estado': 'X', 'mes': 1, 'var': 'RH', 'todos_vw': 10 * 20 + 0.1 * 40, 'todos_w': 10.1, 'todos_n': 11,
        'A_vw': 200.0, 'A_w': 10.0, 'A_n': 10}]
ef = K.efeito_normais(lin)
certo = 20 - (204 / 10.1)
confere(abs(ef['dif'].iloc[0] - certo) < 1e-12, 'K1d diferença na conta ponderada')
errado = 100 * ((200 / 10) - (204 / 11)) / (204 / 11)
confere(abs(ef['dif_pct_conta_errada'].iloc[0] - errado) < 1e-9, 'K1d reproduz a conta errada da original')
confere(abs(ef['dif_pct_conta_errada'].iloc[0]) > abs(ef['dif_pct'].iloc[0]), 'conta errada infla a diferença')

# resumo com estados, Brasil e as variáveis anuais
linhas = []
for est in ('MA', 'RN', 'Brasil'):
    for mes in range(1, 13):
        for var in K.VARS_NORMAIS:
            base = {'tmax_C': 30, 'tmin_C': 20, 'RH': 70, 'et_potencial': 4, 'pr_mm': 100, 'et_real': 80,
                    'rx1day': 30, 'dias_chuva_1mm': 10}[var]
            fator = 1.022 if (est == 'MA' and var == 'pr_mm') else 1.001
            linhas.append({'estado': est, 'mes': mes, 'var': var, 'todos_vw': base * 100, 'todos_w': 100,
                           'todos_n': 100, 'A_vw': base * fator * 95, 'A_w': 95, 'A_n': 95})
r = K.resumo_efeito_normais(K.efeito_normais(linhas))
confere(abs(r['max_dif_pr_pct_anual_estado'] - 2.2) < 1e-6 and r['onde_max_dif_anual'].startswith('MA'),
        'K1d máximo anual no MA')
confere(abs(r['max_dif_pr_pct_anual_BR'] - 0.1) < 1e-6, 'K1d Brasil separado dos estados')

# ---- K1a: 17 de 65 datas → IC 95% (Clopper-Pearson) de 16% a 39%, como no CHANGELOG_V41
lk = [{'dia': f'{1961 + i}-07-01', 'estrutura_diferente': 0, 'B_iguais_n': (3 if i < 17 else 0),
       'B_iguais': (7.5 if i == 0 else (2.0 if i < 17 else 0.0))} for i in range(65)]
ra = K.resumo_k1a(lk)
confere(ra['datas_com_B_igual'] == 17 and ra['n_datas'] == 65, 'K1a contagem de datas')
confere(round(ra['IC95_lo_pct']) == 16 and round(ra['IC95_hi_pct']) == 39, f'K1a IC 16% a 39% ({ra})')
confere(ra['max_B_iguais_ponderado'] == 7.5, 'K1a máximo ponderado')

# ---- K4: atraso e hora de Brasília (05,7 h depois de 00Z = 02h42; 12,3 h = 09h18)
cri = int(pd.Timestamp('2026-10-08').value // 10 ** 6)
confere(abs(K.atraso_rodada(cri, [int((cri + 5.7 * 3.6e6) * 1000), int((cri + 1.0 * 3.6e6) * 1000)]) - 5.7) < 1e-9,
        'K4 atraso = última imagem')
confere(K.hora_brasilia(cri, 5.7) == '02h42' and K.hora_brasilia(cri, 12.3) == '09h18', 'K4 hora de Brasília')
confere(math.isnan(K.atraso_rodada(cri, [])), 'K4 rodada vazia')

# ---- K6: resumo por leitura
k6 = []
for ano in range(1961, 2026):
    for fonte, pct, raz in (('SAB', 1.16 if ano == 1981 else 0.1, 30.0), ('ERA5', 0.0, 40.0)):
        k6.append({'ano': ano, 'fonte': fonte, 'leitura': 'total', 'pct_pixels': pct, 'razao_pct': raz})
r6 = K.resumo_k6(pd.DataFrame(k6))
confere(r6['total:pct_pixels_1981'] == 1.16 and r6['total:pct_pixels_outros_anos'] == (0.1, 0.1), 'K6 resumo')

# ---- K2 e K5 de ponta a ponta com dados sintéticos de pontos (sem Earth Engine)
dias = pd.date_range('2017-07-20', '2025-12-31')
dias = [d for d in dias if K.bloco_da_rodada(d.strftime('%Y-%m-%d'))]
n_p = 20
reg = []
for d in dias:
    v = K.bloco_da_rodada(d.strftime('%Y-%m-%d'))
    antigo = v != 'v16'
    sazonal = 3 + 2 * math.sin(2 * math.pi * d.month / 12)
    for pid in range(n_p):
        o_pr = rng.gamma(0.4, 6.0) * (0.2 if d.month in (6, 7, 8, 9) else 1)
        g_pr = max(0.0, o_pr * (1.27 if antigo else 1.0) * rng.lognormal(0, 0.3) + rng.normal(0, 0.3))
        o_rh = 70 + rng.normal(0, 5)
        reg.append({'pid': pid, 'dia': d.strftime('%Y-%m-%d'), 'L': 1, 'ok': 1,
                    'o_pr': o_pr, 'g_pr': g_pr,
                    'o_tmax': 30 + rng.normal(0, 2), 'g_tmax': 30 + rng.normal(0, 2) + sazonal * 0.1,
                    'o_tmin': 20 + rng.normal(0, 2), 'g_tmin': 20 + rng.normal(0, 2) + (0.39 if antigo else 0),
                    'o_rh': o_rh, 'g_rh': o_rh + rng.normal(0, 3) + (2.9 if antigo else 0),
                    'o_u2': 2 + rng.normal(0, 0.3), 'g_u2': 2 + rng.normal(0, 0.3),
                    'o_rs': 18 + rng.normal(0, 2), 'g_rs': 18 + rng.normal(0, 2) + (1.1 if antigo else 0),
                    'm_pr_o': 0.6, 'm_pr_g': 0.4})
dados = pd.DataFrame(reg)
obt = {}
K.PARTES = ['K2', 'K5']
K.k2(None, obt, dados)
confere(obt[('K2', 'gl_chi2')] == 2, 'K2 gl = 2 com v14, v15 e v16')
confere(obt[('K2', 'p_versao_pr')] < 1e-6, 'K2 detecta a precipitação maior nas versões antigas')
confere(abs(obt[('K2', 'rh_antigas_pontos')] - 2.9) < 0.3, f'K2 UR +2,9 ({obt[("K2", "rh_antigas_pontos")]:.2f})')
confere(abs(obt[('K2', 'tmin_antigas_C')] - 0.39) < 0.15, 'K2 Tmin +0,39')
confere(abs(obt[('K2', 'tmax_antigas_C')]) < 0.15, 'K2 Tmax sem efeito')
lo, hi = obt[('K2', 'pr_antigas_pct_maior')]
confere(15 < lo and hi < 40, f'K2 precipitação ~27% maior ({lo:.1f} a {hi:.1f})')
K.N_BOOT = 50
K.k5(None, obt, dados)
confere(obt[('K5', 'volume_V15')] > obt[('K5', 'volume_antes')], 'K5 V1.5 aumenta o volume (fator 1,4)')
confere(obt[('K5', 'n_pares')] > 0, 'K5 pares na seca')

# ---- Friedman e Wilcoxon: prazo pior detectado; prazos iguais não
base = rng.normal(1, 0.1, size=(95, 1))
m_dif = base + np.array([0, 0.05, 0.1, 0.15]) + rng.normal(0, 0.02, size=(95, 4))
m_ig = base + rng.normal(0, 0.02, size=(95, 4))
c2, gl, p = K.friedman(m_dif)
confere(gl == 3 and p < 1e-10, 'Friedman detecta diferença entre prazos')
confere(K.friedman(m_ig)[2] > 0.001, 'Friedman sem diferença')
confere(K.wilcoxon_pareado(m_dif[:, 0], m_dif[:, 1]) < 1e-7, 'Wilcoxon L1 x L2')

# ---- bootstrap por dia: o IC contém o valor
df_b = pd.DataFrame({'dia': np.repeat(np.arange(100), 10), 'x': rng.normal(1, 1, 1000)})
v, lo, hi = K.bootstrap_por_dia(df_b, 'dia', lambda d: d['x'].mean(), n_boot=200)
confere(lo < v < hi and lo < 1 < hi, 'bootstrap por dia')

# ---- tabela esperado x obtido
c = K.comparar('K6', 'pct_pixels_1981', 1.17, 1.16, 0.05, 'abs', 't')
confere(c['bate'] == 'sim', 'comparar abs')
c = K.comparar('K6', 'x', (0.04, 0.35), (0.05, 0.3), 0.02, 'faixa', 't')
confere(c['bate'] == 'NÃO', 'comparar faixa fora')
c = K.comparar('K2', 'p', 3e-40, 1.4e-37, 0, 'max_log', 't')
confere(c['bate'] == 'sim', 'comparar ordem de grandeza do p')
c = K.comparar('K7', 'p', 0.5, 0.92, 0, 'min_p', 't')
confere(c['bate'] == 'sim', 'comparar p sem viés')
c = K.comparar('K7', 'p', float('nan'), 0.92, 0, 'min_p', 't')
confere(c['bate'] == 'não medido', 'comparar não medido')
K.PARTES = list({e[0] for e in K.ESPERADO})
t = K.tabela_esperado_obtido(obt)
confere(len(t) == len(K.ESPERADO), 'uma linha por número do roteiro')
confere(set(t['K']) == {'K1d', 'K1a', 'K1c', 'K6', 'K4', 'K2', 'K5', 'K3a', 'K3b', 'K7'}, 'as 10 K na tabela')

print(f'\n{n_ok} conferências ok, {len(falhas)} falhas')
sys.exit(1 if falhas else 0)
