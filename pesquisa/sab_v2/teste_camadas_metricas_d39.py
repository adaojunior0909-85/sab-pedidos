"""Teste sintético do camadas_metricas_d39.py (peça 4), escrito antes do código. Sem dado real."""
import math
from datetime import date

import numpy as np

import camadas_metricas_d39 as CM
import compacto_d39 as K
import regras_producao_d39 as R

P, TX = R.P, "temperatura máxima do ar"
falhas = n = 0


def confere(nome, ok, extra=''):
    global falhas, n
    n += 1
    falhas += not ok
    print(('ok   ' if ok else 'FALHA'), nome, '' if ok else extra)


REGRAS = R.regras()
REF = {'variável': P, 'nome': 'referência', 'método': 'IDW', 'candidatos': [{'variável': P}]}
d0 = date(2000, 1, 1).toordinal()
dias = np.arange(d0, d0 + 40)
antes = date(1960, 1, 1).toordinal()


def serie(v, extra_antigo=False):
    d = np.concatenate([[antes], dias]) if extra_antigo else dias
    z = np.zeros(len(d), np.int16)
    return K.Serie(np.asarray(d, np.int32), np.full(len(d), float(v)), z, z)


def cad(st, rede, lat, lon):
    return {'estação': st, 'rede': rede, 'latitude': lat, 'longitude': lon, 'altitude': 100.0, 'região': 'Sul'}


cadastro = [cad('A1', 'I', -25.0, -50.0), cad('A2', 'I', -25.0, -52.0), cad('B1', 'GHCN-Daily', -25.0, -50.1),
            cad('G1', 'I', -25.0, -50.05), cad('G2', 'I', -25.0, -50.06)]
limpo = {('I', 'A1', P): serie(10, True), ('I', 'A2', P): serie(2), ('GHCN-Daily', 'B1', P): serie(12),
         ('I', 'G1', P): serie(12), ('I', 'G2', P): serie(100)}
dob = {'grupo': {'A1': 0, 'A2': 1, 'B1': 2}, 'sítios': []}
camada = {('I', 'A1'): 'A', ('I', 'A2'): 'A', ('GHCN-Daily', 'B1'): 'B', ('I', 'G1'): 'A', ('I', 'G2'): 'A'}
clima = {(c['rede'], c['estação']): 'Cfa' for c in cadastro}
L = CM.linhas(limpo, cadastro, dob, {'G1', 'G2'}, camada, clima, {'GHCN-Daily · B': {('GHCN-Daily', 'B1')}}, REF, REGRAS)
m = {(x['validação'], x['estação']): x for x in L}
confere('CM1 alvos da cruzada: só a camada A (B1 não é alvo)', sorted(s for v, s in m if v == 'cruzada') == ['A1', 'A2'], sorted(m))
confere('CM2 alvos da guardada: as guardadas', sorted(s for v, s in m if v == 'guardada') == ['G1', 'G2'], sorted(m))
x = m[('cruzada', 'A1')]
confere('CM3 A: A1 vem só de A2 (|viés| 80%)', math.isclose(x['A']['|viés| %'], 80.0), x['A'])
confere('CM4 A+: a fonte passa a ser vizinha', x['A+']['|viés| %'] < 30.0, x['A+'])
confere('CM5 período: o dia de 1960 fica de fora', x['n_dias'] == 40, x['n_dias'])
g = m[('guardada', 'G1')]
confere('CM6 guardada nunca é prevista por guardada (G2 = 100 não entra)', g['A+']['MAE'] < 2.5, g['A+'])
confere('CM7 |viés| % sem sinal', all(v['|viés| %'] >= 0 for y in L for v in (y['A'], y['A+'])))
confere('CM8 estações trazem região e clima', CM.estacoes(cadastro, clima)['A1'] == {'latitude': -25.0, 'longitude': -50.0, 'região': 'Sul', 'clima': 'Cfa'})
confere('CM7b |viés| em °C só nas temperaturas, sem sinal', '|viés| (°C)' not in x['A'], x['A'])                     # [24/12/2026]
LT = CM.linhas({(a, b, TX): s for (a, b, _p), s in limpo.items()}, cadastro, dob, {'G1', 'G2'}, camada, clima,
               {'GHCN-Daily · B': {('GHCN-Daily', 'B1')}}, dict(REF, variável=TX, candidatos=[{'variável': TX}]), REGRAS)
xt = {(y['validação'], y['estação']): y for y in LT}[('cruzada', 'A1')]
confere('CM7c na temperatura, |2 − 10| = 8 °C, e a % ao lado', math.isclose(xt['A']['|viés| (°C)'], 8.0) and math.isclose(xt['A']['|viés| %'], 80.0), xt['A'])
S = CM.linhas(limpo, cadastro, dob, {'G1', 'G2'}, camada, clima, {'GHCN-Daily · B': {('GHCN-Daily', 'B1')}}, REF, REGRAS,
              trocas={('I', 'G1', P): serie(50)}, só_guardada=True)
s = {x['estação']: x for x in S}
confere('CM9 leitura sem a correção: só guardadas, com a série trocada', sorted(s) == ['G1', 'G2'] and s['G1']['A+']['MAE'] > 30, S)
vistos = {}
reais = CM.CAM.decidir_fontes, CM.CAM.decidir_juntas
CM.CAM.decidir_fontes = lambda m, i, fontes, r, vazias: (vistos.update(fontes=fontes, vazias=vazias), {'fontes': [], 'tabela': []})[1]
CM.CAM.decidir_juntas = lambda m, i, s, r: {'tabela': [], 'juntas': []}
fase = {'cadastro': cadastro, 'limpo': limpo, 'etapas': {'dobras': dob, 'guardadas_na_data': {'guardadas': 2}}}
TAB = {('GHCN-Daily', 'B'): 'GHCN-Daily · B', ('ANA convencional', 'C'): 'ANA convencional · C'}
t = CM.testar(fase, camada, clima, TAB, dict(REGRAS, concorrentes=[REF]))
confere('CM10 a contagem da 17-A chega ao quadro', t['guardadas'] == {'guardadas': 2}, t['guardadas'])
confere('CM11 fonte sem série continua na família (E2-A)', [f['fonte'] for f in vistos['fontes']] == list(TAB.values()), vistos)
confere('CM11b NS-1: a fonte sem estação com dado na grade é dita; a que tem uma, não', vistos['vazias'] == {(P, 'ANA convencional · C')}, vistos['vazias'])
fora = dict(fase, etapas=dict(fase['etapas'], dobras={'grupo': {'A1': 0, 'A2': 1}, 'sítios': []}))
CM.testar(fora, camada, clima, TAB, dict(REGRAS, concorrentes=[REF]))
confere('CM11c NS-1: com série, mas fora da grade, é sem estação', vistos['vazias'] == {(P, f) for f in TAB.values()}, vistos['vazias'])
d26 = date(2026, 3, 1).toordinal()
so_2026 = dict(limpo)
so_2026[('GHCN-Daily', 'B1', P)] = limpo[('GHCN-Daily', 'B1', P)]._replace(dia=np.arange(d26, d26 + len(limpo[('GHCN-Daily', 'B1', P)].dia), dtype=np.int32))
CM.testar(dict(fase, limpo=so_2026), camada, clima, TAB, dict(REGRAS, concorrentes=[REF]))
confere('CM11e NS-1: a fonte que só tem dias de 2026 é sem estação', vistos['vazias'] == {(P, f) for f in TAB.values()}, vistos['vazias'])
CM.testar(fase, camada, clima, TAB, dict(REGRAS, concorrentes=[REF, dict(REF, variável=TX)]), lidas={TX})
confere('CM11f NS-1: com estação na precipitação e nenhuma na temperatura máxima, é sem estação só nesta', vistos['vazias'] ==
        {(P, 'ANA convencional · C'), (TX, 'GHCN-Daily · B')}, vistos['vazias'])
CM.CAM.decidir_fontes, CM.CAM.decidir_juntas = reais
TRES = {**TAB, ('ANA convencional', 'B'): 'ANA convencional · B'}                                    # as três fontes do protocolo (família de 128)
t = CM.testar(fora, camada, {k: REGRAS['climas'][0] for k in clima}, TRES, dict(REGRAS, concorrentes=[REF]))
confere('CM11d NS-1: a situação de cada fonte sai do teste, e nada entra', {(x['fonte'], x['situação']) for x in t['sozinhas']} == {(f, 'sem estação') for f in TRES.values()}
        and all(not x['entram'] for x in t['decisão']), (t['sozinhas'], t['decisão']))
# [24/12/2026] item 11 do código único: a leitura só com as estações de 365 dias ou mais, ao lado
longa = np.arange(d0, d0 + 400)
def _serie(v, k):                                                                                      # noqa: E302
    z = np.zeros(k, np.int16)
    return K.Serie(np.asarray(longa[:k], np.int32), np.full(k, float(v)) + np.arange(k) % 3, z, z)
lim = {('I', 'A1', P): _serie(10, 400), ('I', 'A2', P): _serie(2, 400), ('GHCN-Daily', 'B1', P): _serie(12, 400), ('I', 'G1', P): _serie(12, 364), ('I', 'G2', P): _serie(100, 365)}
comg = [dict(c, guardada=c['estação'] in ('G1', 'G2')) for c in cadastro]
t = CM.testar(dict(fase, limpo=lim, cadastro=comg), camada, {k: REGRAS['climas'][0] for k in clima}, TRES, dict(REGRAS, concorrentes=[REF]))
pega = lambda val, chave: next(x for x in t['leitura_365_dias'] if (x['fonte'], x['validação'], x['métrica'], x['estrato']) == ('GHCN-Daily · B', val, 'MAE', 'Brasil'))[chave]  # noqa: E731
confere('CM15 na guardada, a de 364 dias sai e a de 365 fica', (pega('guardada', 'n'), pega('guardada', 'n_365')) == (2, 1) and (pega('cruzada', 'n'), pega('cruzada', 'n_365')) == (2, 2),
        [x for x in t['leitura_365_dias'] if x['métrica'] == 'MAE' and x['estrato'] == 'Brasil'])
confere('CM16 a leitura tem as mesmas linhas da tabela, e a tabela não muda', [(x['fonte'], x['validação'], x['métrica'], x['estrato'], x['classe']) for x in t['leitura_365_dias']] ==
        [(x['fonte'], x['validação'], x['métrica'], x['estrato'], x['classe']) for x in t['tabela']] and {x['muda_com_365'] for x in t['leitura_365_dias']} <= {'sim', 'não', ''})
so = {k: s for k, s in lim.items()}
so[('I', 'G2', P)] = _serie(100, 100)
t = CM.testar(dict(fase, limpo=so, cadastro=comg), camada, {k: REGRAS['climas'][0] for k in clima}, TRES, dict(REGRAS, concorrentes=[REF]))
confere('CM17 sem nenhuma guardada de 365 dias: "sem dados" na leitura', (pega('guardada', 'n'), pega('guardada', 'n_365'), pega('guardada', 'classe_365')) == (2, 0, 'sem dados'))
JM = [{'variável': P, 'validação': val, 'conjunto': CM.CAM.JUNTAS, 'estação': e, 'n_dias': nd, 'A': {k: 5.0 for k in ('|viés| %', 'r', 'KGE', 'NSE', 'MAE', 'RMSE')},
       'A+': {k: 4.0 for k in ('|viés| %', 'r', 'KGE', 'NSE', 'MAE', 'RMSE')}} for val, e, nd in (('cruzada', 'A1', 400), ('cruzada', 'A2', 100), ('guardada', 'G1', 500))]
info = CM.estacoes(cadastro, {k: REGRAS['climas'][0] for k in clima})
juntas = CM.CAM._linhas_do_conjunto(CM.CAM._indexar(JM, info, {CM.CAM.JUNTAS: [P]}, REGRAS), P, CM.CAM.JUNTAS, info, REGRAS, {})
r = CM.leitura_de_365_dias([], JM, info, [], REGRAS, set(), [dict(x, classe='') for x in juntas])
confere('CM18 as juntas também', [(x['n'], x['n_365']) for x in r if x['métrica'] == 'MAE' and x['estrato'] == 'Brasil'] == [(2, 1), (1, 1)], r[:1])
confere('CM12 falta de clima é apontada antes', 'clima' in (CM.falta(cadastro, {}, dict(REGRAS, concorrentes=[REF])) or ''))
confere('CM13 falta de referência é apontada antes', 'referência' in (CM.falta(cadastro, {k: REGRAS['climas'][0] for k in clima},
                                                                          dict(REGRAS, concorrentes=[])) or ''))
confere('CM14 com tudo, nada falta', CM.falta(cadastro, {k: REGRAS['climas'][0] for k in clima},
                                               dict(REGRAS, concorrentes=[dict(REF, variável=v) for v in REGRAS['tamanho_da_família']])) is None)
print(f'Casos: {n}; falharam: {falhas}')
print('RESULTADO:', 'PASSOU' if not falhas else 'FALHOU')
raise SystemExit(1 if falhas else 0)
