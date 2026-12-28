"""Teste das leituras do nº 513, só com dados inventados."""
import os
import tempfile

import numpy as np

import leituras_513 as L
import rodada_fase1_d39 as RO

FALHAS = []


def confere(nome, cond):
    print(('ok    ' if cond else 'FALHA ') + nome)
    if not cond:
        FALHAS.append(nome)


regras = RO.regras_da_rodada()
rng = np.random.default_rng(1)
n = L.Q.D1 - L.Q.D0 + 1
dias = np.arange(L.Q.D0, L.Q.D0 + 800)
guardada, br, propria, pixel_de, onde = {'pr': {}, 'tasmax': {}}, {'pr': {}, 'tasmax': {}}, {'pr': {}, 'tasmax': {}}, {}, {}
for i in range(14):
    st, p = f'E{i}', (i, i)
    pixel_de[st] = p
    onde[p] = {'latitude': -10.0 - 3 * i, 'longitude': -50.0 + 3 * i, 'região': 'Sul' if i < 12 else 'Norte', 'clima': 'A'}
    for c in guardada:
        o = rng.gamma(2.0, 3.0, len(dias))
        guardada[c][st] = (dias, o, o + 100.0)                            # o previsto no ponto não pode entrar
        for alvo, erro in ((br, 1.0), (propria, 0.2)):
            v = np.full(n, np.nan)
            v[:len(dias)] = o + rng.normal(0, erro, len(dias))
            alvo[c][p] = v
propria['pr'][(0, 0)][:5] = np.nan
so = L.no_pixel(guardada['pr'], propria['pr'], pixel_de)
confere('dias sem valor na grade saem', len(so['E0'][0]) == 795 and len(so['E1'][0]) == 800)
linhas = L.rodar(guardada, br, propria, pixel_de, onde, regras)
rmse = {(x['variável'], x['estrato']): x for x in linhas if x['métrica'] == 'RMSE' and x['período'] == '1961–1990'}
r = rmse['precipitação', 'Brasil']
confere('usa a grade no pixel, não o previsto no ponto', r['pixels'] == 14 and r['grade_própria'] < 0.5 < r['BR-DWGD'])
confere('Norte, com 2 pixels, só leva o número', rmse['precipitação', 'Norte']['pixels'] == 2 and 'grade_própria' not in rmse['precipitação', 'Norte'])
confere('só Brasil e regiões', {x['tipo_de_estrato'] for x in linhas} == {'Brasil', 'região'})
confere('sem marcação, a leitura 2 não roda', {x['leitura'] for x in linhas} == {1})
confere('na temperatura máxima, o |viés| em °C decide e a % vai ao lado, sem classe',
        any(x['métrica'] == L.Q.GRAUS and x['variável'] != 'precipitação' for x in linhas)
        and all(x.get('classe_só_leitura', '') == '' for x in linhas if x['variável'] != 'precipitação' and x['métrica'] == L.Q.PRINCIPAL))
com = L.rodar(guardada, br, propria, pixel_de, onde, regras, {'1 km': {f'E{i}' for i in range(11)}, '10 km': {'E0'}})
dois = {x['conjunto']: x['pixels'] for x in com if x['leitura'] == 2 and x['estrato'] == 'Brasil' and x['métrica'] == 'r' and x['período'] == '1961–1990'}
confere('leitura 2: os três conjuntos, só na precipitação', dois == {L.SEM_1KM: 11, L.DEMAIS: 3, L.SEM_10KM: 1}
        and {x['variável'] for x in com if x['leitura'] == 2} == {'precipitação'})
with tempfile.TemporaryDirectory() as d:
    L.grava(com, d)
    confere('o arquivo não começa por QUADRO_', os.listdir(d) == ['LEITURAS_513.csv'])
with tempfile.TemporaryDirectory() as d:
    real = L.Q.GM.series_nos_pixels
    L.Q.GM.series_nos_pixels = lambda pasta, meses, pix, curtos, d0, d1, conferidos=None: {c: {p: propria[c][p] for p in pix} for c in curtos}
    texto = L.Q._leituras_513(d, [], guardada, br, pixel_de, onde, regras)
    confere('o quadro chama as leituras e grava os arquivos', 'leitura 1 feita' in texto and sorted(os.listdir(d)) == ['LEITURAS_513.csv', 'LEITURAS_513_SITUACAO.csv'])
    L.Q.GM.series_nos_pixels = lambda *a, **k: 1 / 0
    confere('falha da leitura fica anotada e não para o quadro', 'ZeroDivisionError' in L.Q._leituras_513(d, [], guardada, br, pixel_de, onde, regras))
    L.Q.GM.series_nos_pixels = real

# os três pontos da revisão
fontes = {'pr': {'1961–1990': {(0, 0): 'BR-DWGD', (1, 1): 'própria', (12, 12): 'BR-DWGD'}}}
com = L.rodar(guardada, br, propria, pixel_de, onde, regras, fontes=fontes)
um = {(x['variável'], x['estrato'], x['métrica']): x for x in com if x['período'] == '1961–1990'}
confere('os pixels pendentes são contados', um['precipitação', 'Brasil', 'r']['pixels_pendentes'] == 2 and um['precipitação', 'Norte', 'r']['pixels_pendentes'] == 1)
v = um['precipitação', 'Brasil', L.VIES_NA_UNIDADE]
confere('o |viés| sai também na unidade, sem classe', v['unidade'] == 'mm' and v['grade_própria'] is not None and v['classe_só_leitura'] == ''
        and um['precipitação', 'Brasil', 'MAE']['unidade'] == 'mm' and um['precipitação', 'Brasil', L.Q.PRINCIPAL]['unidade'] == '%')
for i in range(5):                                                  # medido todo zero: o |viés| em % não existe nesses pixels
    d_, _o, s_ = guardada['pr'][f'E{i}']
    guardada['pr'][f'E{i}'] = (d_, np.zeros(len(d_)), s_)
x = [x for x in L.rodar(guardada, br, propria, pixel_de, onde, regras) if x['variável'] == 'precipitação' and x['estrato'] == 'Brasil'
     and x['métrica'] == L.Q.PRINCIPAL and x['período'] == '1961–1990'][0]
confere('menos de 10 pixels com a métrica: só o número, fora da família', x['pixels'] == 9 and 'grade_própria' not in x and 'p_holm' not in x)
with tempfile.TemporaryDirectory() as d:
    import fila_final_d39 as FF
    confere('o arquivo não está entre os que saem abertos', not {'LEITURAS_513.csv', 'LEITURAS_513_SITUACAO.csv'} & set(FF.CONTAGENS))
print('TODOS OS TESTES PASSARAM' if not FALHAS else f'{len(FALHAS)} FALHA(S)')
raise SystemExit(1 if FALHAS else 0)
