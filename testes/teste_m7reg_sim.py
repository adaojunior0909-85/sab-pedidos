# Teste sintético da conversão das árvores do M2 para o texto do ee.Classifier.decisionTree (sem Earth Engine).
import os
import sys

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'sab_v2'))
import m7reg_sim as M  # noqa: E402

falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


rng = np.random.default_rng(1)
X = ['a', 'b_m1', 'c']
x = np.round(rng.normal(size=(3000, 3)), 2)              # valores repetidos: cortes iguais a valores dos dados
y = x[:, 0] * 2 + np.sin(x[:, 1]) + 0.1 * rng.normal(size=3000)
mod = HistGradientBoostingRegressor(max_iter=40, max_depth=6, learning_rate=0.1, random_state=1).fit(x, y)
txt = M.arvores(mod, X)
fs = [M.ler_texto(t) for t in txt]
meu = np.array([M.base(mod) + sum(f(dict(zip(X, r))) for f in fs) for r in x[:500]])
confere(np.abs(meu - mod.predict(x[:500])).max() < 1e-9, 'texto das árvores dá a mesma previsão do sklearn')
confere(all(t.startswith('1) root') for t in txt) and all('e-' not in t for t in txt), 'formato do Earth Engine, sem notação 1e-05')
esc = M.arvores_escaladas({'arvores': txt}, len(txt))
fs2 = [M.ler_texto(t) for t in esc]
r = dict(zip(X, x[0]))
confere(abs(np.mean([f(r) for f in fs2]) - sum(f(r) for f in fs)) < 1e-9, 'folhas × n: a média das árvores vira a soma')
confere(M.anterior(2026, 1, 1) == (2025, 12) and M.anterior(2026, 3, 6) == (2025, 9), 'mês anterior atravessa o ano')
confere(M.destino_ok(M.DESTINO + '/M7REG_2026_01').endswith('_01'), 'destino dentro do SAB_SIM/M7REG_2026')
try:
    M.destino_ok('projects/clima-492922/assets/SAB_V1/x')
    confere(False, 'destino fora do SAB_SIM é recusado')
except RuntimeError:
    confere(True, 'destino fora do SAB_SIM é recusado')
# [10/12] etapas gravadas e retentativa (parte pura proximo_passo, sem Earth Engine)
O = M.ORDEM
confere(len(O) == 1 + 11 * 4 + 1 and len(set(O)) == len(O), '46 etapas, sem nome repetido')
confere(O.index('FIXOS') < O.index('PCT_2026_01') < O.index('PCT_2026_11') < O.index('ENT_2026_01')
        < O.index('LN_2026_01') < O.index('LN_2026_11') < O.index('RECUO') < O.index('M7REG_2026_01'),
        'ordem: FIXOS, PCT, ENT, LN, RECUO, M7REG (cada etapa só lê o que já foi gravado)')
confere(all(M.destino_ok(f'{M.pasta_da_etapa(n)}/{n}') for n in O), 'todas as etapas vão para o SAB_SIM/M7REG_2026*')
confere(M.pasta_da_etapa('M7REG_2026_03') == M.FINAL and M.pasta_da_etapa('LN_2026_03') == M.ETAPAS,
        'meses finais na coleção final, etapas na coleção das etapas')
T0 = 1_000_000
pp = M.proximo_passo
confere(pp(O, set(), {}, T0, {})[:2] == ('enviar', 'FIXOS'), 'nada gravado: envia FIXOS')
confere(pp(O, set(O), {}, T0, {})[0] == 'fim', 'tudo gravado: fim')
velha = {'FIXOS': {'state': 'FAILED', 'creation_timestamp_ms': T0 - 1, 'error_message': 'Execution failed; out of memory.'}}
r = pp(O, set(), velha, T0, {})
confere(r[:2] == ('enviar', 'FIXOS') and 'antiga' in r[2], 'falha de rodada anterior: reenvia (antes: parava sem reenviar)')
nova = {'FIXOS': {'state': 'FAILED', 'creation_timestamp_ms': T0 + 1, 'error_message': 'x'}}
confere(pp(O, set(), nova, T0, {'FIXOS': 1})[:2] == ('enviar', 'FIXOS'), 'falhou nesta rodada 1 vez: reenvia')
confere(pp(O, set(), nova, T0, {'FIXOS': 2})[:2] == ('falhou', 'FIXOS'), 'falhou nesta rodada 2 vezes: rodada falha')
aberta = {'PCT_2026_01': {'state': 'RUNNING', 'creation_timestamp_ms': T0 - 5}}
confere(pp(O, {'FIXOS'}, aberta, T0, {})[:2] == ('esperar', 'PCT_2026_01'), 'tarefa em andamento (mesmo de outra rodada): espera, não duplica')
fim_sem_lista = {'FIXOS': {'state': 'COMPLETED', 'creation_timestamp_ms': T0 + 1}}
confere(pp(O, set(), fim_sem_lista, T0, {'FIXOS': 1})[0] == 'esperar', 'terminou mas ainda não listado: espera, não reenvia')
canc = {'FIXOS': {'state': 'CANCELLED', 'creation_timestamp_ms': T0 + 1}}
confere(pp(O, set(), canc, T0, {'FIXOS': 2})[0] == 'falhou', 'cancelada nesta rodada conta no limite de envios')
confere(pp(O, {'FIXOS', 'PCT_2026_02'}, {}, T0, {})[1] == 'PCT_2026_01', 'sempre a primeira que falta, na ordem')
# [10/12] trava contra envio duplicado (conferência a cada 20 s)
es = M.enviada_sem_lista
confere(es(('FIXOS', 'T1', 100.0), set(), 120.0), 'enviada e ainda não listada: espera, não reenvia')
confere(not es(('FIXOS', 'T1', 100.0), {'T1'}, 120.0), 'enviada e já listada: segue o passo normal')
confere(not es(('FIXOS', 'T1', 100.0), set(), 100.0 + 601), 'não listada depois de 10 min: para de esperar')
confere(not es(None, set(), 0.0) and not es(('FIXOS', None, 100.0), set(), 120.0), 'sem envio (ou sem id): não espera')
# [11/12] mês da etapa: RECUO e FIXOS não têm mês (10/12 19h21 quebrou com int('UO') na etapa RECUO)
md = M.mes_da_etapa
confere(md('RECUO') is None and md('FIXOS') is None, 'RECUO e FIXOS: sem mês, sem erro')
confere(all(md(n) == int(n[-2:]) and 1 <= md(n) <= 12 for n in O if n not in ('FIXOS', 'RECUO')),
        'todas as outras etapas da ordem: mês 1 a 12 tirado do nome')
fonte = open(M.__file__, encoding='utf-8').read()
confere('int(nome[-2:])' not in fonte.split('def parte_asset')[1], 'parte_asset não converte mais o fim do nome direto em número')
print(f'\n{"TUDO OK" if not falhas else f"{falhas} FALHA(S)"}')
sys.exit(1 if falhas else 0)
