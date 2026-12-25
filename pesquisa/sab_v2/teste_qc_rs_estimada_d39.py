"""Teste do controle da radiação solar estimada (qc_rs_estimada_d39.py; OQ-1, passo 4), escrito ANTES do código (regra 5).
Dados sintéticos. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_qc_rs_estimada_d39.py"""
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grade_d39 as GR                 # noqa: E402
import leitura_volume_d39 as LV        # noqa: E402
import qc_d39 as QC                    # noqa: E402
import qc_rs_estimada_d39 as Q4        # noqa: E402
import regras_producao_d39 as REG      # noqa: E402

OK, FALHAS = [0], [0]
C, A = 'INMET convencional', 'INMET automática'
RS = 'radiação solar'


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:600])


RG = REG.regras()
D0 = date(1990, 1, 1).toordinal()
ND = date(2006, 1, 1).toordinal() - D0                                       # 16 anos
DIAS = np.arange(D0, D0 + ND, dtype=np.int32)


def monta(nc, na):
    rng = np.random.default_rng(11)
    ra = np.array([GR.ra(-20.0, date.fromordinal(int(d)).timetuple().tm_yday) for d in DIAS])
    base = 0.5 + rng.normal(0, 0.04, ND)                                      # fração de Ra, como nas medidas
    cad, c_rs, a_rs = [], {}, {}
    i = 0
    for rede, quantos, destino, letra in ((C, nc, c_rs, '8'), (A, na, a_rs, 'A')):
        for k in range(quantos):
            est = f'{letra}{k:03d}'
            cad.append({'estação': est, 'rede': rede, 'latitude': -20.0 + 0.1 * i, 'longitude': -50.0 + 0.05 * i,
                        'altitude': 500.0, 'região': RG['regiões'][0], 'UF': None, 'guardada': False,
                        'trocas_de_metadado': []})
            mensal = np.array([date.fromordinal(int(d)).year * 12 + date.fromordinal(int(d)).month for d in DIAS])
            fator = np.exp(rng.normal(0, 0.12, mensal.max() - mensal.min() + 1))[mensal - mensal.min()]
            destino[(rede, est)] = ra * (base + rng.normal(0, 0.02, ND)) * fator
            i += 1
    return cad, c_rs, a_rs


def series(d):
    return {k: LV.Insolacao(DIAS, v.copy()) for k, v in d.items()}


def diario(*grupos):
    return [{'estação': est, 'rede': rede, 'data': date.fromordinal(int(d)), 'variável': RS, 'valor': float(v),
             'status_ana': '', 'horas_com_dado': None}
            for g in grupos for (rede, est), vals in g.items() for d, v in zip(DIAS, vals) if not math.isnan(v)]


def chaves(marcas, ests=None):
    return sorted((m['estação'], str(m['data_inicial']), m['teste'], m['ação']) for m in marcas
                  if ests is None or m['estação'] in ests)


def t_igual_ao_qc():
    cad, c_rs, a_rs = monta(9, 0)
    k = (C, '8000')
    c_rs[k][DIAS < date(1998, 1, 1).toordinal()] *= 0.75                       # quebra
    c_rs[k][5000] = 60.0                                                      # acima de Ra
    c_rs[(C, '8001')][100:125] = 17.0                                         # linha reta
    c_rs[(C, '8002')][3000] = 0.5                                             # vizinhas
    esp = QC.qc(diario(c_rs), cad, RG)
    out = Q4.controla(series(c_rs), {}, cad, RG)
    confere('a quebra é achada pelo qc_d39 neste caso', any(m['teste'] == 'homogeneidade' for m in esp))
    confere('sem piranômetro, o mesmo que o qc_d39', chaves(out['marcas']) == chaves(esp),
            (len(out['marcas']), len(esp), set(chaves(out['marcas'])) ^ set(chaves(esp))))
    fora = {(m['estação'], m['data_inicial']) for m in esp if m['ação'] in RG['tamanho_mínimo']['ações_que_tiram_o_dia']}
    s = out['aprovada'][k]
    confere('a aprovada sem os dias tirados', len(s.dia) == ND - sum(1 for e, _d in fora if e == '8000'),
            (len(s.dia), ND))


def t_piranometro_so_vizinha():
    cad, c_rs, a_rs = monta(2, 4)
    a_rs[(A, 'A000')][2000] = 60.0                                            # ruim no piranômetro: fica
    a_rs[(A, 'A001')][DIAS < date(1998, 1, 1).toordinal()] *= 0.75            # quebra no piranômetro: não julgada
    c_rs[(C, '8000')][4000] = 55.0                                            # acima de Ra na estimada
    antes = {k: v.copy() for k, v in a_rs.items()}
    out = Q4.controla(series(c_rs), series(a_rs), cad, RG)
    confere('só marcas das estimadas', {m['estação'] for m in out['marcas']} <= {'8000', '8001'},
            {m['estação'] for m in out['marcas']})
    confere('a estimada acima de Ra sai', (('8000', str(date.fromordinal(D0 + 4000)))
                                          in {(e, d) for e, d, _t, _a in chaves(out['marcas'])}), chaves(out['marcas'])[:5])
    confere('só devolve as estimadas', sorted(out['aprovada']) == [(C, '8000'), (C, '8001')])
    confere('a entrada não muda', all(np.array_equal(a_rs[k], antes[k]) for k in a_rs))
    # o piranômetro com um valor ruim continua vizinha com o valor dele
    esp = QC.qc(diario(c_rs, a_rs), cad, RG)
    confere('o qc_d39 julgaria os piranômetros (o teste prova que aqui não)', any(m['estação'].startswith('A') for m in esp))


def t_com_piranometros():
    cad, c_rs, a_rs = monta(2, 6)
    c_rs[(C, '8000')][DIAS < date(1998, 1, 1).toordinal()] *= 0.75             # quebra numa estimada
    esp = QC.qc(diario(c_rs, a_rs), cad, RG)
    out = Q4.controla(series(c_rs), series(a_rs), cad, RG)
    confere('o caso tem homogeneidade na estimada', any(m['teste'] == 'homogeneidade' and m['estação'] == '8000' for m in esp))
    confere('com piranômetros, as marcas das estimadas iguais às do qc_d39 (nada tirado dos piranômetros no qc)',
            chaves(out['marcas']) == chaves(esp, {'8000', '8001'}),
            (len(out['marcas']), len(chaves(esp, {'8000', '8001'}))))


def t_marca_nao_e_vizinha():
    # [23/12/2026] peça 4: na homogeneidade, a estação com 'não_é_vizinha' (E4-A) não serve de vizinha
    cad = [{'estação': 'A', 'latitude': -25.0, 'longitude': -50.0, 'não_é_vizinha': True},
           {'estação': 'B', 'latitude': -25.2, 'longitude': -50.0}]
    visto, real = [], Q4.QC._indice_vizinhas
    Q4.QC._indice_vizinhas = lambda es, co, fora, *a: (visto.append(dict(zip([e[1] for e in es], fora))), real(es, co, fora, *a))[1]
    try:
        linhas = {('R', e, Q4.RS): [] for e in 'AB'}
        Q4._homogeneidade({('R', c['estação']): c for c in cad}, linhas, {}, [], RG)
    finally:
        Q4.QC._indice_vizinhas = real
    confere('marca não_é_vizinha tira da lista de vizinhas', visto == [{'A': True, 'B': False}], visto)


def t_codigo_repetido():
    cad, c_rs, a_rs = monta(1, 1)
    a_rs = {(A, '8000'): a_rs[(A, 'A000')]}
    cad[1]['estação'] = '8000'
    try:
        Q4.controla(series(c_rs), series(a_rs), cad, RG)
    except ValueError as e:
        confere('código igual nas duas redes é erro', '8000' in str(e), e)
        return
    confere('código igual nas duas redes é erro', False, 'sem erro')


def t_series_ralas():
    """[25/12/2026] Séries em arranjos: a vazia, a só com NaN, a com buraco e a com data repetida dão o mesmo que o qc_d39 (dicionários)."""
    cad, c_rs, a_rs = monta(8, 2)
    ins = series(c_rs)
    k0, k1, k2, k3 = ((C, f'800{i}') for i in range(4))
    ins[k0] = LV.Insolacao(DIAS[:0], np.array([]))
    ins[k1] = LV.Insolacao(DIAS, np.full(ND, np.nan))
    fica = (DIAS % 1000) > 90
    ins[k2] = LV.Insolacao(DIAS[fica], c_rs[k2][fica])
    ins[k3] = LV.Insolacao(np.insert(DIAS, 501, DIAS[500]), np.insert(c_rs[k3], 500, 60.0))              # a repetida: vale a última
    out = Q4.controla(ins, {}, cad, RG)
    so = {k: v for k, v in c_rs.items() if k not in (k0, k1)}
    so[k2] = np.where(fica, c_rs[k2], np.nan)
    esp = QC.qc(diario(so), cad, RG)
    confere('séries ralas: as mesmas marcas do qc_d39', chaves(out['marcas']) == chaves(esp), (len(out['marcas']), len(esp)))
    confere('sem valor nenhum, sai vazia', all(len(out['aprovada'][k].dia) == 0 for k in (k0, k1)))
    confere('a data repetida fica uma vez, com a última', (out['aprovada'][k3].dia == DIAS[500]).sum() == 1
            and out['aprovada'][k3].valor[out['aprovada'][k3].dia == DIAS[500]][0] == c_rs[k3][500])
    um = LV.Insolacao(np.repeat(DIAS[:3], 2), np.array([900.0] * 6))                                       # todas repetidas e fora da faixa
    _l, val, _t = Q4._monta({(C, '8000'): um}, {})
    confere('data repetida conta uma vez', len(val[(C, '8000', RS)]) == 3, len(val[(C, '8000', RS)]))
    out = Q4.controla({**ins, k0: um}, {}, cad, RG)
    confere('a série que perde todos os valores não para a rodada', len(out['aprovada'][k0].dia) == 0)


def t_alterna():
    """[23/12/2026] LA-3 (nota datada de 23/12/2026): a lista das estimadas com quebra alterna entre {8000, 8001, 8004} e
    vazia: ninguém perde dia pela homogeneidade e as três levam o aviso "homogeneidade não concluída", como no qc_d39."""
    cad, c_rs, _ = monta(6, 0)
    for i, ano, f in ((0, 1999, 0.85), (2, 2000, 0.85), (3, 2002, 0.8)):
        c_rs[(C, f'8{i:03d}')][DIAS < date(ano, 1, 1).toordinal()] *= f
    out = Q4.controla(series(c_rs), {}, cad, RG)
    hom = [m for m in out['marcas'] if m['teste'] == 'homogeneidade']
    confere('nenhum dia tirado pela homogeneidade', not [m for m in hom if m['ação'] != 'aviso'], hom[:3])
    confere('aviso "homogeneidade não concluída" nas três, sobre a série',
            sorted((m['estação'], m['código'], m['ação']) for m in hom)
            == [(e, 'homogeneidade não concluída', 'aviso') for e in ('8000', '8001', '8004')]
            and all(m['data_inicial'] == date.fromordinal(D0) and m['data_final'] == date.fromordinal(D0 + ND - 1) for m in hom), hom[:3])
    confere('a aprovada fica com os dias', len(out['aprovada'][(C, '8000')].dia) == ND)
    esp = QC.qc(diario(c_rs), cad, RG)
    confere('o mesmo que o qc_d39 quando alterna', chaves(out['marcas']) == chaves(esp),
            (len(out['marcas']), len(esp)))


for t in (t_igual_ao_qc, t_piranometro_so_vizinha, t_com_piranometros, t_codigo_repetido, t_marca_nao_e_vizinha, t_series_ralas, t_alterna):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
