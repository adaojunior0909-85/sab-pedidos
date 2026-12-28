# [21/12/2026] Teste sintético da montagem do SAB_V2 de 1961–2025 (16 bandas, inteiro de 16 bits com escala, imagem
# diária e mensal), escrito ANTES do código (regra 5), pelo "pode" do responsável de 21/12/2026 21:46:23 UTC, item (5):
# "Script que monta o SAB_V2 de 1961–2025 com as 16 bandas e os nomes já decididos, rodando só com dados sintéticos;
# registro e diário". Sem Earth Engine, sem rede, sem gravar nada fora de um diretório temporário.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_montagem_v2.py  (saída 0 só se todos passarem)
#
# O que se confere (registro/SAB_V2_DECISOES.md e os módulos já commitados):
#   - 16 bandas, nomes curtos, tipos, escalas, deslocamentos, unidades e ausentes da TABELA de decodificacao_v2.py
#     (registro/PADRAO_NOMES_SAB_V2.md, "Nomes das bandas do ativo"; ESCALA_INTEIRO.md §3 com as reaberturas de 14/12);
#   - imagem diária SAB_V2_AAAA_MM_DD com bandas <curto>_AAAAMMDD e as propriedades codificacao, escala_, desloc_,
#     units_, fonte e versao (FD-1, 16/12); a mensal SAB_V2_AAAA_MM sai de juntar_mes_v2.juntar_mes (CI-1, PP-2);
#   - a codificação: inteiro = arredondado((valor − deslocamento) ÷ escala); NaN vira o ausente reservado; valor que não
#     cabe na faixa do tipo para a montagem (VB-1, 15/12: "se algum pixel passar do máximo da banda, a gravação para");
#   - as 8 bandas da grade do D39 (pr, tasmax, tasmin, hurs, u2, rsds, vpd, eto) e as 8 do ERA5-Land calibrado
#     (mrros, mrrob, tsl, ts, evspsbl, tran, sm05, sm100) vêm de duas fontes separadas (FD-1; R1 de 21/12, c34a0fd);
#   - só 1961–2025 (decisão de 21/12, 1065e27); a forma da grade vem de quem chama (452 × 391 na gravação; aqui, 2 × 3).
# Contrato (leitura declarada, ⚠): codificar_dia(campos, data, fonte, versao, forma) -> Imagem; montar_mes(ano, mes,
#   campos_grade, campos_era5, fonte_do_dia, versao, caminho_pendentes, forma) -> Imagem mensal; ErroMontagem.
#   ⚠ arredondamento: metade para longe do zero; o ESCALA_INTEIRO.md l.23 diz só round(), e o desempate no Earth
#   Engine não foi conferido (ESCALA l.311).
# [21/12/2026, nota datada] +inf e −inf acrescentados ao MO-2 depois da revisão do decisor-sab (1 ❌: o infinito virava
# ausente sem parar a montagem), ANTES da correção do código; e a frase do arredondamento acima corrigida.
import copy
import csv
import functools
import math
import os
import shutil
import sys
import tempfile
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FORMA = (2, 3)
TODA = np.ones(FORMA, bool)                     # máscara com todos os pixels dentro
GRADE = ('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')
ERA5 = ('mrros', 'mrrob', 'tsl', 'ts', 'evspsbl', 'tran', 'sm05', 'sm100')
BASE = {'pr': 12.34, 'tasmax': 31.2, 'tasmin': 18.7, 'hurs': 77.7, 'u2': 2.31, 'rsds': 21.5, 'vpd': 1.234, 'eto': 4.56,
        'mrros': 0.8, 'mrrob': 0.5, 'tsl': 24.3, 'ts': 27.9, 'evspsbl': 3.21, 'tran': 1.23, 'sm05': 0.3123,
        'sm100': 0.2789}


def es(t):
    return 0.6108 * np.exp(17.27 * t / (t + 237.3))


def deficit(c):
    """[27/12/2026] O déficit de pressão de vapor da FAO-56 com as bandas de `c` (escrito à parte do módulo)."""
    media = (es(c['tasmax']) + es(c['tasmin'])) / 2
    return media * (1 - c['hurs'] / 100)


QUATRO = ('tasmax', 'tasmin', 'hurs', 'vpd')


def toda_propria(_d):
    return {c: TODA for c in QUATRO}


def campos(nomes, d, mexe=None):
    out = {}
    for i, c in enumerate(nomes):
        a = np.full(FORMA, BASE[c] + 0.001 * (d.day % 7), dtype=np.float64)
        a[0, 0] = np.nan                                   # um pixel sem dado
        out[c] = a
    if set(QUATRO) <= set(out):
        out['vpd'] = deficit(out)
    if mexe:
        mexe(out, d)
    return out


CASOS = []


def caso(ident, pontos):
    def deco(fn):
        CASOS.append((ident, pontos, fn))
        return fn
    return deco


def levanta(fn, *a, contem='', **kw):
    import montagem_v2 as M
    try:
        fn(*a, **kw)
    except M.ErroMontagem as e:
        assert contem in str(e), f'mensagem sem {contem!r}: {e}'
        return
    raise AssertionError('não levantou ErroMontagem')


@caso('MO-1', 'diária: id, 16 bandas <curto>_AAAAMMDD, propriedades; decodificada volta a menos de meia escala; NaN = ausente')
def mo1(M, D):
    d = date(2001, 1, 5)
    c = {**campos(GRADE, d), **campos(ERA5, d)}
    img = M.codificar_dia(c, d, 'definitiva', 'v2.0', FORMA)
    assert img.id == 'SAB_V2_2001_01_05', img.id
    assert set(img.bandas) == {f'{x}_20010105' for x in D.TABELA}, sorted(img.bandas)
    assert img.props['fonte'] == 'definitiva' and img.props['versao'] == 'v2.0', img.props
    assert img.props['codificacao'] == D.CODIFICACAO, img.props
    for x, t in D.TABELA.items():
        assert img.props[f'escala_{x}'] == t['escala'] and img.props[f'units_{x}'] == t['units'], x
        tipo, m = img.bandas[f'{x}_20010105']
        assert tipo == t['tipo'] and np.ma.getdata(m).dtype == np.dtype(t['tipo']), (x, tipo)
        assert int(np.ma.getdata(m)[0, 0]) == t['ausente'] and np.ma.getmaskarray(m)[0, 0], x
    dec = D.decodificar(img)
    for x, t in D.TABELA.items():
        v = np.ma.getdata(dec.bandas[f'{x}_20010105'][1])
        assert np.isnan(v[0, 0]), x
        assert np.nanmax(np.abs(v - c[x])) <= t['escala'] / 2 + 1e-12, (x, np.nanmax(np.abs(v - c[x])))


@caso('MO-2', 'VB-1: valor que não cabe na faixa da banda para a montagem (pr 1.311 mm; pr −1; tasmax 400 °C; '
              '+inf e −inf, que não são ausência)')
def mo2(M, D):
    d = date(2001, 1, 5)
    for banda, valor in (('pr', 1311.0), ('pr', -1.0), ('tasmax', 400.0), ('pr', math.inf), ('tasmax', -math.inf)):
        c = {**campos(GRADE, d), **campos(ERA5, d)}
        c[banda][1, 2] = valor
        levanta(M.codificar_dia, c, d, 'definitiva', 'v2.0', FORMA, contem=banda)
    c = {**campos(GRADE, d), **campos(ERA5, d)}
    c['pr'][1, 2] = 1310.68                                # o máximo da banda entra
    img = M.codificar_dia(c, d, 'definitiva', 'v2.0', FORMA)
    assert int(np.ma.getdata(img.bandas['pr_20010105'][1])[1, 2]) == 65534, 'máximo da banda'


@caso('MO-3', 'faltou ou sobrou banda, forma errada, fonte fora do D37, ou banda na fonte errada: ErroMontagem')
def mo3(M, D):
    d = date(2001, 1, 5)
    c = {**campos(GRADE, d), **campos(ERA5, d)}
    del c['sm100']
    levanta(M.codificar_dia, c, d, 'definitiva', 'v2.0', FORMA, contem='sm100')
    c = {**campos(GRADE, d), **campos(ERA5, d), 'pmqs': np.zeros(FORMA)}
    levanta(M.codificar_dia, c, d, 'definitiva', 'v2.0', FORMA, contem='pmqs')
    c = {**campos(GRADE, d), **campos(ERA5, d)}
    c['eto'] = np.zeros((3, 3))
    levanta(M.codificar_dia, c, d, 'definitiva', 'v2.0', FORMA, contem='eto')
    c = {**campos(GRADE, d), **campos(ERA5, d)}
    levanta(M.codificar_dia, c, d, 'oficial', 'v2.0', FORMA, contem='fonte')
    raiz = tempfile.mkdtemp()
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        open(pend, 'w').close()
        troca = lambda nomes: (lambda d_: campos(nomes, d_))        # noqa: E731
        levanta(M.montar_mes, 2001, 2, troca(GRADE[:-1] + ('sm05',)), troca(ERA5), lambda d_: 'definitiva', 'v2.0',
                pend, FORMA, contem='grade', u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=TODA,
                caminho_contagens=os.path.join(raiz, 'c.csv'))
    finally:
        shutil.rmtree(raiz)


@caso('MO-4', 'mensal de fevereiro de 2001: 28 × 16 = 448 bandas, fonte_ de cada dia, decodificada volta a menos de meia escala')
def mo4(M, D):
    raiz = tempfile.mkdtemp()
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        with open(pend, 'w') as f:
            f.write('pr,-10.05,-50.05\n')
        img = M.montar_mes(2001, 2, lambda d_: campos(GRADE, d_), lambda d_: campos(ERA5, d_),
                           lambda d_: 'definitiva', 'v2.0', pend, FORMA, u2_do_brdwgd_no_sul=False, fontes_misturadas=False,
                           caminho_contagens=os.path.join(raiz, 'c.csv'), mascara=TODA, propria=toda_propria)
        assert 'aviso_u2' not in img.props, img.props
        assert img.id == 'SAB_V2_2001_02' and len(img.bandas) == 28 * 16, (img.id, len(img.bandas))
        assert img.props['fonte_20010214'] == 'definitiva' and img.props['versao_20010228'] == 'v2.0', img.props
        dec = D.decodificar(img)
        for x, t in D.TABELA.items():
            v = np.ma.getdata(dec.bandas[f'{x}_20010214'][1])
            esp = BASE[x] + 0.001 * (14 % 7) if x != 'vpd' else campos(GRADE, date(2001, 2, 14))['vpd'][1, 1]
            assert abs(v[1, 1] - esp) <= t['escala'] / 2 + 1e-12, (x, v[1, 1], esp)
    finally:
        shutil.rmtree(raiz)


@caso('MO-5', 'só 1961–2025: 2026 e 1960 são recusados')
def mo5(M, D):
    for ano in (2026, 1960):
        levanta(M.montar_mes, ano, 1, lambda d_: campos(GRADE, d_), lambda d_: campos(ERA5, d_),
                lambda d_: 'definitiva', 'v2.0', 'PONTOS_PENDENTES_%d.csv' % ano, FORMA, contem='1961', u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=TODA,
                caminho_contagens='c.csv')
    levanta(M.codificar_dia, {**campos(GRADE, date(2026, 1, 1)), **campos(ERA5, date(2026, 1, 1))}, date(2026, 1, 1),
            'definitiva', 'v2.0', FORMA, contem='1961')


@caso('MO-6', 'arredondamento metade para longe do zero (pr 0,01 mm = 0,5 passo → 1); a entrada não muda')
def mo6(M, D):
    d = date(2001, 1, 5)
    c = {**campos(GRADE, d), **campos(ERA5, d)}
    c['pr'][1, 0] = 0.01
    c['mrrob'][1, 0] = -0.01                               # int16, escala 0,02: −0,5 passo → −1
    ent = copy.deepcopy(c)
    img = M.codificar_dia(c, d, 'definitiva', 'v2.0', FORMA)
    assert int(np.ma.getdata(img.bandas['pr_20010105'][1])[1, 0]) == 1, 'pr'
    assert int(np.ma.getdata(img.bandas['mrrob_20010105'][1])[1, 0]) == -1, 'mrrob'
    assert all(np.array_equal(c[k], ent[k], equal_nan=True) for k in c), 'a entrada mudou'


@caso('MO-7', '[24/12/2026] item 9 do código único: mínima > máxima troca se uma das duas é da grade própria; as duas do '
              'BR-DWGD ficam, só contadas; sem dizer a fonte, a montagem para')
def mo7(M, D):
    def grade(d_):
        c = campos(GRADE, d_)
        if d_.day == 14:
            c['tasmax'][0, 1:], c['tasmin'][0, 1:] = 10.0, 15.0             # (0,1) só a máxima é própria; (0,2) nenhuma
            c['tasmax'][1, :2], c['tasmin'][1, :2] = 10.0, 15.0             # (1,0) só a mínima; (1,1) as duas
            c['vpd'] = deficit(c)
        return c

    def propria(d_):
        x, n = np.zeros(FORMA, bool), np.zeros(FORMA, bool)
        x[0, 1] = n[1, 0] = x[1, 1] = n[1, 1] = True
        return {'tasmax': x, 'tasmin': n, 'hurs': x, 'vpd': x}
    raiz = tempfile.mkdtemp()
    montar = M.montar_mes
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        open(pend, 'w').close()
        resto = (lambda d_: campos(ERA5, d_), lambda d_: 'definitiva', 'v2.0', pend, FORMA)
        M.montar_mes = functools.partial(montar, mascara=TODA, u2_do_brdwgd_no_sul=False, fontes_misturadas=False, caminho_contagens=os.path.join(raiz, 'c.csv'))
        conta = {}
        img = D.decodificar(M.montar_mes(2001, 2, grade, *resto, propria=propria, contagens=conta))
        x, n = (np.ma.getdata(img.bandas[f'{v}_20010214'][1]) for v in ('tasmax', 'tasmin'))
        for i, j in ((0, 1), (1, 0), (1, 1)):
            assert abs(x[i, j] - 15) < 0.01 and abs(n[i, j] - 10) < 0.01, (i, j, x[i, j], n[i, j])
        assert abs(x[0, 2] - 10) < 0.01 and abs(n[0, 2] - 15) < 0.01, 'as duas do BR-DWGD mudaram'
        assert conta == {'mínima_maior_que_a_máxima_trocadas': 3, 'mínima_maior_que_a_máxima_do_BR_DWGD': 1}, conta
        levanta(M.montar_mes, 2001, 2, lambda d_: grade(date(2001, 2, 14)), *resto, contem='mínima')
    finally:
        M.montar_mes = montar
        shutil.rmtree(raiz)


@caso('MO-8', '[24/12/2026] item 8 do código único: com o vento do BR-DWGD no Sul, a mensal leva o aviso dos degraus; '
              'sem ele, não leva; sem dizer, a montagem para')
def mo8(M, D):
    from brdwgd_d39 import AVISO_DO_SUL
    raiz = tempfile.mkdtemp()
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        open(pend, 'w').close()
        resto = (lambda d_: campos(GRADE, d_), lambda d_: campos(ERA5, d_), lambda d_: 'definitiva', 'v2.0', pend, FORMA)
        monta = functools.partial(M.montar_mes, caminho_contagens=os.path.join(raiz, 'c.csv'), mascara=TODA, propria=toda_propria)
        sim = monta(2001, 2, *resto, u2_do_brdwgd_no_sul=True, fontes_misturadas=False)
        nao = monta(2001, 2, *resto, u2_do_brdwgd_no_sul=False, fontes_misturadas=False)
        assert sim.props['aviso_u2'] == AVISO_DO_SUL and 'aviso_u2' not in nao.props
        assert D.decodificar(sim).props['aviso_u2'] == AVISO_DO_SUL, 'o aviso se perde na decodificação'
        assert {k: v for k, v in sim.props.items() if k != 'aviso_u2'} == nao.props
        for x in (None, 1, 'sim'):
            levanta(monta, 2001, 2, *resto, u2_do_brdwgd_no_sul=x, fontes_misturadas=False, contem='u2_do_brdwgd_no_sul')
        levanta(monta, 2001, 2, *resto, contem='u2_do_brdwgd_no_sul')
        from brdwgd_d39 import AVISO_DE_FONTES
        com = monta(2001, 2, *resto, u2_do_brdwgd_no_sul=False, fontes_misturadas=True)
        assert com.props['aviso_fontes'] == AVISO_DE_FONTES and 'aviso_fontes' not in nao.props, 'ET-1: o aviso das fontes misturadas'
        assert D.decodificar(com).props['aviso_fontes'] == AVISO_DE_FONTES, 'o aviso se perde na decodificação'
        for x in (None, 1, 'sim'):
            levanta(monta, 2001, 2, *resto, u2_do_brdwgd_no_sul=False, fontes_misturadas=x, contem='fontes_misturadas')
        levanta(monta, 2001, 2, *resto, u2_do_brdwgd_no_sul=False, contem='fontes_misturadas')
    finally:
        shutil.rmtree(raiz)


@caso('MO-9', '[24/12/2026] a contagem da mínima maior que a máxima fica num arquivo, uma linha por mês, com valor e %')
def mo9(M, D):
    def grade(d_):
        c = campos(GRADE, d_)
        if d_.day == 14:
            c['tasmax'][1, :2], c['tasmin'][1, :2] = 10.0, 15.0             # 2 trocados (próprios)
            c['tasmax'][0, 1], c['tasmin'][0, 1] = 10.0, 15.0               # 1 do BR-DWGD
            c['vpd'] = deficit(c)
        return c

    def propria(d_):
        x = np.zeros(FORMA, bool)
        x[1, :2] = True
        return {c: x for c in QUATRO}
    raiz = tempfile.mkdtemp()
    try:
        cam = os.path.join(raiz, 'CONTAGEM_MINIMA_MAIOR.csv')
        def monta(ano, mes, g, **kw):
            pend = os.path.join(raiz, f'PONTOS_PENDENTES_{ano}.csv')
            open(pend, 'w').close()
            kw.setdefault('propria', toda_propria)
            return M.montar_mes(ano, mes, g, lambda d_: campos(ERA5, d_), lambda d_: 'definitiva', 'v2.0', pend, FORMA,
                                u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=TODA, **kw)

        def linhas():
            with open(cam, encoding='utf-8', newline='') as f:
                return list(csv.DictReader(f))
        monta(2001, 3, lambda d_: campos(GRADE, d_), caminho_contagens=cam)
        monta(2001, 2, grade, propria=propria, contagens={}, caminho_contagens=cam)
        L = linhas()
        assert [(x['ano'], x['mês']) for x in L] == [('2001', '2'), ('2001', '3')], L
        x = L[0]
        assert x['pixels_dia'] == str(28 * 5) and x['trocados'] == '2' and x['do_BR_DWGD'] == '1', x        # (0,0) sem dado
        assert x['trocados_%'] == f'{200 / 140:.4f}' and x['do_BR_DWGD_%'] == f'{100 / 140:.4f}', x
        assert L[1]['trocados'] == '0' and L[1]['do_BR_DWGD'] == '0', L[1]
        monta(2001, 2, grade, propria=propria, contagens={}, caminho_contagens=cam)     # o mesmo mês de novo não soma nem repete
        assert linhas() == L, linhas()
        conta = {}
        monta(2001, 2, grade, propria=propria, contagens=conta, caminho_contagens=cam)   # o dicionário de quem chama segue somando
        assert linhas() == L and conta['mínima_maior_que_a_máxima_trocadas'] == 2, conta
        levanta(monta, 2001, 3, lambda d_: campos(GRADE, d_), contem='caminho_contagens')
        monta(2001, 4, grade, propria=propria, caminho_contagens=cam)                    # com o arquivo, não precisa de dicionário
        assert linhas()[2]['trocados'] == '2', linhas()
        open(cam, 'w').write('outra coisa\n1\n')
        levanta(monta, 2001, 3, lambda d_: campos(GRADE, d_), caminho_contagens=cam, contem='contagens')
        assert open(cam).read() == 'outra coisa\n1\n', 'estragou um arquivo que não é dele'
    finally:
        shutil.rmtree(raiz)


@caso('MO-10', '[25/12/2026] item 7 do bloco: fora da máscara do Brasil do D39 as 16 bandas saem vazias; sem máscara, a montagem para')
def mo10(M, D):
    fora = TODA.copy()
    fora[0, 1] = fora[1, 2] = False

    def grade(d_):
        c = campos(GRADE, d_)
        c['tasmax'][0, 1], c['tasmin'][0, 1] = 10.0, 15.0                # mínima maior fora da máscara: não se conta
        return c
    raiz = tempfile.mkdtemp()
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        open(pend, 'w').close()
        guardado = {}

        def era5(d_):
            guardado[d_] = campos(ERA5, d_)
            return guardado[d_]
        monta = functools.partial(M.montar_mes, 2001, 2, grade, era5, lambda d_: 'definitiva', 'v2.0', pend, FORMA,
                                  u2_do_brdwgd_no_sul=False, fontes_misturadas=False, caminho_contagens=os.path.join(raiz, 'c.csv'))
        conta = {}
        com_dado = ~np.isnan(campos(GRADE, date(2001, 2, 1))['pr'])      # o (0,0) já vem sem dado
        img = D.decodificar(monta(mascara=fora, contagens=conta, propria=toda_propria))
        assert len(img.bandas) == 28 * 16
        for nome, (_t, v) in img.bandas.items():
            vazio = np.ma.getmaskarray(v)
            assert (vazio == ~(fora & com_dado)).all(), (nome, vazio)
        assert conta.get('mínima_maior_que_a_máxima_trocadas', 0) == 0, conta
        assert not np.isnan(next(iter(guardado.values()))['sm05'][0, 1]), 'a entrada mudou'
        with open(os.path.join(raiz, 'c.csv'), encoding='utf-8', newline='') as f:
            assert next(csv.DictReader(f))['pixels_dia'] == str(28 * int((fora & com_dado).sum()))
        levanta(monta, contem='mascara')
        levanta(monta, mascara=fora[:1], contem='mascara')
        levanta(monta, mascara=fora.astype(int), contem='mascara')
    finally:
        shutil.rmtree(raiz)


@caso('MO-11', '[25/12/2026] conferência final: valor fisicamente impossível para a montagem, aparece na mensagem e nada é corrigido')
def mo11(M, D):
    raiz = tempfile.mkdtemp()
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        open(pend, 'w').close()
        cam = os.path.join(raiz, 'c.csv')

        def monta(mexe, mascara=TODA, propria=toda_propria):
            usados = []

            def fonte(nomes):
                def f(d_):
                    c = campos(nomes, d_)
                    if d_.day == 14:
                        for k, v in mexe.items():
                            if k in c:
                                c[k][1, 1] = v
                        if 'vpd' in c and 'vpd' not in mexe:
                            c['vpd'] = deficit(c)
                    usados.append((c, copy.deepcopy(c)))
                    return c
                return f
            try:
                return M.montar_mes(2001, 2, fonte(GRADE), fonte(ERA5), lambda d_: 'definitiva', 'v2.0', pend, FORMA,
                                    u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=mascara, propria=propria, caminho_contagens=cam), usados
            except M.ErroMontagem:
                assert all(np.array_equal(c[k], e[k], equal_nan=True) for c, e in usados for k in c), 'a entrada mudou'
                raise
        ruins = [('pr', {'pr': -1.0}), ('mrros', {'mrros': -0.5}), ('mrros', {'mrros': 13.0}), ('mrrob', {'mrrob': -0.5}),
                 ('tasmax', {'tasmax': 150.0}), ('tasmax', {'tasmax': -25.0, 'tasmin': -30.0}), ('tasmin', {'tasmin': 45.0, 'tasmax': 47.0}),
                 ('tsl', {'tsl': 61.0}), ('ts', {'ts': 76.0}), ('hurs', {'hurs': 300.0}), ('u2', {'u2': 41.0}), ('u2', {'u2': -0.1}),
                 ('rsds', {'rsds': 46.0}), ('vpd', {'vpd': 5.0}), ('eto', {'eto': -0.1}),
                 ('evspsbl', {'evspsbl': 4.8}), ('evspsbl', {'evspsbl': -2.5, 'tran': 0.0}), ('tran', {'tran': 3.5}), ('tran', {'eto': 17.6, 'evspsbl': 13.0, 'tran': 13.1}),
                 ('tran', {'tran': -0.1}), ('sm05', {'sm05': 0.91}), ('sm100', {'sm100': -0.01}), ('sm100', {'sm100': 0.91}),
                 # a real é comparada com a de referência no passo gravado (0,01 mm), como no corte E-1
                 ('evspsbl', {'eto': 4.5649, 'evspsbl': 4.563})]
        for banda, mexe in ruins:
            levanta(monta, mexe, contem=f'{banda}: 1 pixel-dia')
            assert not os.path.exists(cam), (banda, 'gravou a contagem de um mês recusado')
        try:
            monta({'hurs': 300.0, 'tasmax': 150.0})
        except M.ErroMontagem as e:
            t = str(e)
            assert 'hurs: 1 pixel-dia' in t and 'tasmax: 1 pixel-dia' in t and '300' in t and '150' in t \
                and '2001-02-14' in t and 'nada foi corrigido' in t, t
        else:
            raise AssertionError('não parou')
        # os limites passam, e o ruído menor que meio passo também
        for mexe in ({'hurs': 100.0}, {'hurs': 0.0}, {'mrros': 12.341}, {'mrrob': -0.001}, {'evspsbl': -1.0, 'tran': 0.0},
                     {'evspsbl': 4.5604, 'tran': 4.5604}, {'rsds': 45.0}, {'sm05': 0.9, 'sm100': 0.9}, {'hurs': 100.0, 'vpd': 0.0}, {'tasmax': 50.0},
                     {'eto': 0.0, 'evspsbl': 0.0, 'tran': 0.0}, {'eto': 4.5551, 'evspsbl': 4.56, 'tran': 4.56},
                     {'eto': 17.6}, {'eto': 18.0, 'evspsbl': 16.0},          # sem máximo na referência nem na real
                     {'eto': 17.6, 'evspsbl': 14.0, 'tran': 13.0}):        # nem na transpiração, que vai até a real
            monta(mexe)
        # fora da máscara não se confere
        fora = TODA.copy()
        fora[1, 1] = False
        monta({'hurs': 300.0}, mascara=fora)
    finally:
        shutil.rmtree(raiz)


@caso('MO-12', '[27/12/2026] déficit de pressão de vapor: teto com a mínima ou a máxima faltando; com as quatro bandas da mesma fonte, é o da FAO-56; '
               'com as fontes misturadas, só o teto; sem a fonte de cada pixel, a montagem para')
def mo12(M, D):
    vazio = math.nan
    um = {c: np.array([[v]]) for c, v in {**{b: BASE[b] for b in GRADE + ERA5}}.items()}

    def teto(**mexe):
        return bool(M.fora_dos_limites({**um, **{c: np.array([[v]]) for c, v in mexe.items()}})['vpd'][0][0, 0])
    assert not teto(tasmax=30.0, tasmin=vazio, vpd=4.24) and teto(tasmax=30.0, tasmin=vazio, vpd=4.26), 'sem a mínima, vale a máxima (4,243 kPa)'
    assert not teto(tasmax=vazio, tasmin=20.0, vpd=12.0) and teto(tasmax=vazio, tasmin=20.0, vpd=12.4), 'sem a máxima, só o fixo'
    assert teto(tasmax=60.0, tasmin=20.0, vpd=12.4), 'o fixo vale sempre'
    raiz = tempfile.mkdtemp()
    try:
        pend = os.path.join(raiz, 'PONTOS_PENDENTES_2001.csv')
        open(pend, 'w').close()

        def monta(mexe=None, propria=toda_propria):
            def grade(d_):
                c = campos(GRADE, d_)
                if d_.day == 14 and mexe:
                    mexe(c)
                return {k: v.astype(np.float32) for k, v in c.items()}              # como sai do arquivo do mês
            return M.montar_mes(2001, 2, grade, lambda d_: campos(ERA5, d_), lambda d_: 'definitiva', 'v2.0', pend, FORMA, propria=propria,
                                u2_do_brdwgd_no_sul=False, fontes_misturadas=False, mascara=TODA, caminho_contagens=os.path.join(raiz, 'c.csv'))

        def soma(x):
            return lambda c: c['vpd'].__setitem__((1, 1), c['vpd'][1, 1] + x)
        monta()
        monta(soma(0.0004))                                                          # dentro da folga
        for x in (0.001, -0.001):
            levanta(monta, soma(x), contem='vpd (conta): 1 pixel-dia')
        levanta(monta, lambda c: c['vpd'].__setitem__((1, 1), vazio), contem='1 com valor só de um lado')
        levanta(monta, lambda c: c['hurs'].__setitem__((1, 1), vazio), contem='1 com valor só de um lado')

        def outra(banda, valor):
            def f(_d):
                de = {c: np.full(FORMA, not valor) for c in QUATRO}
                if banda:
                    de[banda][1, 1] = valor
                return de
            return f
        levanta(monta, soma(0.3), outra(None, True), contem='vpd (conta)')           # as quatro do BR-DWGD: também é a conta da FAO-56 (BRD-1)
        for banda in QUATRO:                                                         # a mistura (ET-1): só o teto
            monta(soma(0.3), outra(banda, True))
            monta(soma(0.3), outra(banda, False))
        levanta(monta, None, None, contem='propria')
        levanta(monta, None, lambda _d: {'tasmax': TODA, 'tasmin': TODA}, contem='propria')
        # os dois tipos de problema aparecem juntos na mensagem
        levanta(monta, lambda c: (c['hurs'].__setitem__((1, 1), 300.0)), contem='hurs: 1 pixel-dia')
        levanta(monta, lambda c: (c['hurs'].__setitem__((1, 1), 300.0)), contem='vpd (conta): 1 pixel-dia')
    finally:
        shutil.rmtree(raiz)


def main():
    try:
        import montagem_v2 as M                  # noqa: E402
        import decodificacao_v2 as D             # noqa: E402
    except (Exception, SystemExit) as ex:
        print(f'FALHOU  import montagem_v2: {type(ex).__name__}: {ex}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético da montagem do SAB_V2: {len(CASOS)} casos\n')
    falhas = []
    for ident, pontos, fn in CASOS:
        try:
            fn(M, D)
            print(f'PASSOU  [{ident}] {pontos}')
        except Exception as ex:                  # noqa: BLE001
            falhas.append(ident)
            print(f'FALHOU  [{ident}] {pontos}\n        {type(ex).__name__}: {str(ex)[:300]}')
    print(f'\nCasos: {len(CASOS)}; passaram: {len(CASOS) - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
