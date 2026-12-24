"""Teste da grade mês a mês ligada ao programa (grade_meses_d39.py), com dados sintéticos e o Earth Engine de mentira.
Rodar: python3 -I -B pesquisa/sab_v2/teste_grade_meses_d39.py"""
import copy
import csv
import hashlib
import json
import os
import shutil
import sys
import tempfile
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import compacto_d39 as CP  # noqa: E402
import gradiente_d39 as GD  # noqa: E402
import grade_d39 as GR  # noqa: E402
import grade_meses_d39 as GM  # noqa: E402
import krigagem_d39 as KR  # noqa: E402
import leitor_covariaveis_d39 as LC  # noqa: E402
import programa_fase1_d39 as PG  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402
import teste_leitor_covariaveis_d39 as TL  # noqa: E402
import teste_mascara_d39 as TM  # noqa: E402

P, TX, TN, UR, VT, RS = GR.P, GR.TX, GR.TN, GR.UR, GR.VT, GR.RS
VARS = (P, TX, TN, UR, VT, RS)
OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:500])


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


def regras():
    r = copy.deepcopy(RG.regras())
    p = r['pixel']                                                        # um recorte da grade de verdade, em volta de −52, −25
    r['pixel'] = dict(p, colunas=7, linhas=6, origem_oeste=p['origem_oeste'] + 220 * p['passo'], origem_norte=p['origem_norte'] - 303 * p['passo'])
    r['satélite'] = dict(r['satélite'], fim=date(1981, 2, 20))
    r['normais'] = dict(r['normais'], ano_inicial=1980, ano_final=1982, anos_válidos_mínimos=1, dias_chuvosos_mínimos=1)
    return r


def serie(dias, v):
    n = len(dias)
    return CP.Serie(np.array(dias, np.int32), np.array(v, float), np.zeros(n, np.int16), np.zeros(n, np.int16))


DIAS = np.arange(date(1980, 1, 1).toordinal(), date(1982, 12, 31).toordinal() + 1, dtype=np.int32)


def fase_e_covariaveis(rg, n=26):
    """Uma fase até as dobras (só o que a grade usa) e as covariáveis das estações, com o campo do Earth Engine de mentira."""
    rng = np.random.default_rng(5)
    cad, grade, era, sat = [], {}, {v: {} for v in VARS}, {}
    comum = rng.normal(0, 2, len(DIAS))
    for k in range(n):
        c = {'estação': f'E{k:02d}', 'latitude': float(rng.uniform(-25.9, -24.6)), 'longitude': float(rng.uniform(-52.3, -51.0)),
             'altitude': float(rng.uniform(300, 900)), 'UF': 'PR' if k % 2 else 'SP', 'região': 'Sul' if k % 2 else 'Sudeste',
             'guardada': k == n - 1}
        cad.append(c)
        sinal = comum + rng.normal(0, 1, len(DIAS))
        for v in VARS:
            era[v][c['estação']] = serie(DIAS, sinal + 5)
            val = {P: np.maximum(0, 3 * sinal), TX: 28 - 0.006 * c['altitude'] + sinal, TN: 15 + sinal,
                   UR: 70 + sinal + rng.normal(0, 1, len(DIAS))}.get(v, 10 + sinal)
            fica = rng.random(len(DIAS)) > (0.1 if v in (P, TX) else 0.01)
            if not c['guardada']:
                grade[('R', c['estação'], v)] = serie(DIAS[fica], val[fica])
        tem = (DIAS >= date(1981, 1, 2).toordinal()) & (DIAS <= date(1981, 2, 20).toordinal())
        sat[c['estação']] = serie(DIAS[tem], (np.maximum(0, 3 * sinal) + rng.normal(1, 0.5, len(DIAS)))[tem])
    cov = {v: {'ERA5-Land': era[v]} for v in VARS}
    cov[P]['CHIRPS'] = sat
    return {'séries_da_grade': grade, 'cadastro': cad}, cov


def escolhas(rg):
    kr = {v: KR.candidatos(rg, v)[0] for v in VARS}
    com = {v: next(c for c in KR.candidatos(rg, v) if 'ERA5-Land' in c['covariáveis']) for v in VARS}
    um = lambda n, m, c: {'nome': n, 'método': m, 'candidato': c}                                         # noqa: E731
    return {P: {'sem_satélite': um('krigagem', 'krigagem', com[P]),
                'satélite': um('satélite', 'krigagem', KR.candidatos(rg, P, satélite=True)[0])},
            TX: {'sem_satélite': um('gradiente', 'gradiente', {'variável': TX, 'estrato': 'região'}), 'satélite': None},
            TN: {'sem_satélite': um('referência', 'IDW com altitude', {'variável': TN}), 'satélite': None},
            UR: {'sem_satélite': um('anomalia', 'anomalia', {'variável': UR, 'interpolador': 'krigagem', 'krigagem': com[UR],
                                                            'estrato': 'Brasil'}), 'satélite': None},
            VT: {'sem_satélite': um('anomalia', 'anomalia', {'variável': VT, 'interpolador': 'autor', 'krigagem': kr[VT],
                                                            'estrato': 'Brasil'}), 'satélite': None},
            RS: {'sem_satélite': um('referência', 'ADW', {'variável': RS}), 'satélite': None}}


def silencio(f):
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        return f()


def t_tudo():
    rg = regras()
    fase, cov = fase_e_covariaveis(rg)
    esc = escolhas(rg)
    pasta = tempfile.mkdtemp(prefix='grade_')
    malha, sha = TM.malha(pasta, [[TM.quadrado(-51.97, -25.5, -51.42, -25.01)]], 'BR.zip')
    alt = np.random.default_rng(2).uniform(300, 900, (6, 7))
    entrada = {'malha': malha, 'sha256_da_malha': sha, 'altitude_pixel': alt, 'meses': [(1980, 12), (1981, 2)]}
    try:
        ee = TL.EE()
        faz = lambda ent=entrada, e=esc, f=None, onde=pasta, c=cov, x=fase: silencio(lambda: GM.rodar(             # noqa: E731
            x, e, ent, rg, c, LC.FonteEE(f or ee), onde, PG.parte, PG.chave, 'k1'))
        r = faz()
        arq = [os.path.join(pasta, x['arquivo']) for x in r['meses']]
        confere('um arquivo por mês pedido, com o SHA-256', [os.path.basename(a) for a in arq] ==
                ['grade_d39_1980_12.npz', 'grade_d39_1981_02.npz'] and
                all(hashlib.sha256(open(a, 'rb').read()).hexdigest() == x['sha256'] for a, x in zip(arq, r['meses'])), r)
        confere('o relatório da máscara', r['máscara']['pixels'] == 6 * 5 and r['máscara']['fora_da_grade_continental'] == 0, r['máscara'])
        # contra o grade_do_mes, com cada peça montada aqui
        import mascara_d39 as M
        masc, _rel = M.mascara_do_brasil(malha, rg, sha)
        reg = M.regiao_dos_pixels(masc, fase['cadastro'], rg)
        g, cad = fase['séries_da_grade'], fase['cadastro']
        met = {v: {'método': e['sem_satélite']['método'], 'candidato': e['sem_satélite']['candidato']} for v, e in esc.items()}
        vg = {P: GR.variogramas_da_grade(g, cad, P, met[P]['candidato'], rg, cov[P]),
              UR: GR.variogramas_da_anomalia(g, cad, UR, met[UR]['candidato']['krigagem'], rg, cov[UR])}
        coef = {TX: GD.coeficientes_da_grade(g, cad, TX, {'estrato': 'região'}, rg),
                UR: GD.coeficientes_da_grade(g, cad, UR, {'estrato': 'Brasil'}, rg),
                VT: GD.coeficientes_da_grade(g, cad, VT, {'estrato': 'Brasil'}, rg)}
        sat = {'método': 'krigagem', 'candidato': esc[P]['satélite']['candidato'],
               'variogramas': GR.variogramas_da_grade(g, cad, P, esc[P]['satélite']['candidato'], rg, cov[P])}
        pix = np.argwhere(masc)
        la, lo = GR.centros(pix, rg)
        for (ano, mes), a in zip(entrada['meses'], arq):
            dias = [date.fromordinal(d) for d in range(date(ano, mes, 1).toordinal(), date(ano + mes // 12, mes % 12 + 1, 1).toordinal())]
            px, _r = LC.ler_pixels(dias, {P: {'ERA5-Land', 'CHIRPS'}, UR: {'ERA5-Land'}}, la, lo, LC.FonteEE(TL.EE()),
                                   rg['satélite']['fim'], rg['raio_da_terra_km'])
            cheio = {}
            for v in px:
                cheio[v] = {}
                for nome, x in px[v].items():
                    cheio[v][nome] = np.full((len(dias), 6, 7), np.nan)
                    cheio[v][nome][:, pix[:, 0], pix[:, 1]] = x
            quer = GR.grade_do_mes(ano, mes, g, cad, met, alt, masc, rg, variogramas=vg, covariaveis_estacao=cov,
                                   covariaveis_pixel=cheio, coeficientes=coef, regiao_pixel=reg, satelite=sat)
            with np.load(a) as z:
                dif = {k: np.array_equal(z[k], quer['bandas'][k], equal_nan=True) for k in quer['bandas']}
                meta = json.loads(str(z['metadados']))
            confere(f'{ano}-{mes:02d}: as 8 bandas iguais às do grade_do_mes', all(dif.values()), dif)
            confere(f'{ano}-{mes:02d}: há valor em toda a máscara', all(not np.isnan(quer['bandas'][k][:, masc]).any()
                                                                       for k in quer['bandas']), quer['contagens'])
            confere(f'{ano}-{mes:02d}: contagem do satélite nos metadados', meta['contagens']['satélite']['pixel_dia_com'] ==
                    (0 if ano == 1980 else 20 * 30), meta['contagens'])
        with open(os.path.join(pasta, 'GRADE_CONTAGENS.csv'), encoding='utf-8') as f:
            linhas = list(csv.DictReader(f))
        confere('as contagens saem num CSV', {x['mês'] for x in linhas} == {'', '1980-12', '1981-02'} and
                any(x['contagem'] == 'máscara · pixels' and x['valor'] == '30' for x in linhas) and
                any(x['contagem'] == 'satélite · pixel_dia_com' and x['valor'] == '600' for x in linhas), linhas[:3])
        # retomada
        man = lambda: list(csv.DictReader(open(os.path.join(pasta, PG.MANIFESTO), encoding='utf-8')))              # noqa: E731
        n, ee2 = len(man()), TL.EE()
        r2 = faz(f=ee2)
        confere('na retomada nada é refeito nem lido de novo', len(man()) == n and not ee2.pedidos and r2['meses'] == r['meses'],
                [x['parte'] for x in man()[n:]])
        r3 = faz(dict(entrada, meses=[(1981, 2), (1981, 1)]), f=TL.EE())
        confere('outro mês: só ele é feito', [x['parte'] for x in man()[n:]] == ['P10 grade 1981-01'] and len(r3['meses']) == 2,
                [x['parte'] for x in man()[n:]])
        antes = open(arq[0], 'rb').read()
        os.remove(arq[0])
        r4 = faz()
        confere('arquivo do mês que sumiu: o mês é refeito, igual', open(arq[0], 'rb').read() == antes and r4['meses'] == r['meses'])
        # [23/12/2026, item (9)] a grade gravada, de volta, nos pixels do quadro
        d0, d1 = date(1980, 12, 30).toordinal(), date(1981, 3, 1).toordinal()
        p1, p2 = [tuple(x) for x in pix[[3, 17]].tolist()]
        volta = lambda: GM.series_nos_pixels(pasta, r['meses'], [p2, p1], ('pr', 'eto'), d0, d1)               # noqa: E731
        v = volta()
        with np.load(arq[0]) as z0, np.load(arq[1]) as z1:
            quer = np.concatenate([z0['eto'][29:, p1[0], p1[1]], np.full(31, np.nan), z1['eto'][:, p1[0], p1[1]], [np.nan]])
        confere('a série gravada, por pixel e dia, com vazio nos dias sem mês', set(v) == {'pr', 'eto'} and set(v['pr']) == {p1, p2} and
                np.array_equal(v['eto'][p1], quer, equal_nan=True) and np.isfinite(quer).sum() == 30, (v['eto'][p1], quer))
        b = GM.base(fase, entrada, rg, None, pasta, PG.parte, PG.chave)
        confere('a base dos pixels é a da grade', np.array_equal(b[0], masc) and np.array_equal(b[2], reg) and np.array_equal(b[3], alt) and
                b[1] == r['máscara'])
        # [24/12/2026] item 13 do código único: a malha de estados decide se chegou antes da primeira ida; senão, só conta
        ufs = sorted(rg['uf']['siglas'])
        caixas = [[TM.quadrado(-60 - k, -20, -59.5 - k, -19.5)] for k in range(27)]
        caixas[ufs.index('BA')] = [TM.quadrado(-52, -26, -51, -25)]                                            # a caixa toda na Bahia
        cam, sha_uf = TM.malha_uf(pasta, ufs, caixas)
        com = lambda antes: GM.base(fase, dict(entrada, malha_de_estados={'arquivo': cam, 'sha256': sha_uf, 'antes_da_primeira_ida': antes}), rg, None, pasta,     # noqa: E731
                                    PG.parte, PG.chave)[2]
        conta = lambda: dict(csv.reader(open(os.path.join(pasta, 'REGIAO_DOS_PIXELS.csv'), encoding='utf-8')))                                                     # noqa: E731
        x, cx = com(True), conta()
        confere('malha de estados antes da primeira ida: a região é a dela', set(x[masc]) == {'Nordeste'} and 'malha' in cx['região que vale'], (set(x[masc]), cx))
        y, cy = com(False), conta()
        confere('depois da primeira ida: vale a regra de antes, e só se conta', np.array_equal(y, reg) and 'só conta' in cy['região que vale'] and
                int(cy['pixels_com_outra_região']) == int((x[masc] != reg[masc]).sum()), cy)
        erro('sem dizer se chegou antes: para', lambda: com(None), 'antes da primeira ida')
        with open(arq[1], 'ab') as f:
            f.write(b'x')
        erro('arquivo do mês mudado: para', faz, 'SHA-256')
        erro('também na série do pixel', volta, 'SHA-256')
        # parou entre o arquivo e o manifesto
        outra = tempfile.mkdtemp(prefix='grade_')
        ent1 = dict(entrada, meses=[(1980, 12)])
        faz(ent1, onde=outra)
        with open(os.path.join(outra, PG.MANIFESTO), encoding='utf-8') as f:
            linhas = f.readlines()
        with open(os.path.join(outra, PG.MANIFESTO), 'w', encoding='utf-8') as f:
            f.writelines(x for x in linhas if 'P10 grade' not in x)
        ee3 = TL.EE()
        r5 = faz(ent1, f=ee3, onde=outra)
        confere('arquivo pronto sem linha no manifesto: aproveitado, sem ler de novo', r5['meses'][0]['sha256'] == r['meses'][0]['sha256']
                and not ee3.pedidos, r5)
        shutil.rmtree(outra)
        # recusas
        falta = {k: v for k, v in esc.items() if k != RS}
        erro('variável sem método escolhido: a grade não sai', lambda: faz(e=falta), RS)
        erro('mês fora de 1961–2025', lambda: faz(dict(entrada, meses=[(2026, 1)])), '1961')
        erro('sem a malha', lambda: faz({k: v for k, v in entrada.items() if k != 'malha'}), 'malha')
        erro('covariável no pixel sem a fonte', lambda: silencio(lambda: GM.rodar(fase, esc, dict(entrada, meses=[(1981, 3)]), rg, cov, None,
             pasta, PG.parte, PG.chave, 'k1')), 'fonte_covariaveis')
        confere('sem dizer os meses, os 780 de 1961 a 2025', len(GM.MESES) == 780 and GM.MESES[0] == (1961, 1) and GM.MESES[-1] == (2025, 12))
        # altitude: sem ela, é lida uma vez pela RP-1
        lido = []
        orig = GM.AP.altitude_dos_pixels
        GM.AP.altitude_dos_pixels = lambda ee_, regras_: (lido.append(1), alt)[1]
        try:
            sem = {k: v for k, v in ent1.items() if k != 'altitude_pixel'}
            outra = tempfile.mkdtemp(prefix='grade_')
            r6 = faz(sem, onde=outra)
            faz(sem, onde=outra)
        finally:
            GM.AP.altitude_dos_pixels = orig
            shutil.rmtree(outra)
        confere('altitude do pixel lida uma vez pela RP-1, e a mesma grade', len(lido) == 1 and
                r6['meses'][0]['sha256'] == r['meses'][0]['sha256'], (lido, r6))
        buraco = alt.copy()
        buraco[1, 1] = np.nan
        erro('pixel da máscara sem altitude: para e mostra', lambda: faz(dict(entrada, altitude_pixel=buraco)), 'sem altitude')
    finally:
        shutil.rmtree(pasta)


def t_trocas():
    """[24/12/2026] F-1: o método da célula só nos pixels e no período dela; o resto da grade fica igual, e o degrau na divisa é medido."""
    rg = regras()
    fase, cov = fase_e_covariaveis(rg)
    esc = escolhas(rg)
    pasta = tempfile.mkdtemp(prefix='grade_')
    malha, sha = TM.malha(pasta, [[TM.quadrado(-51.97, -25.5, -51.42, -25.01)]], 'BR.zip')
    alt = np.random.default_rng(2).uniform(300, 900, (6, 7))
    entrada = {'malha': malha, 'sha256_da_malha': sha, 'altitude_pixel': alt, 'meses': [(1980, 12), (1981, 2)]}
    try:
        faz = lambda e=esc, t=(), x=entrada: silencio(lambda: GM.rodar(fase, e, x, rg, cov, LC.FonteEE(TL.EE()), pasta, PG.parte, PG.chave, 'k1', t))      # noqa: E731
        abre = lambda r, i: dict(np.load(os.path.join(pasta, r['meses'][i]['arquivo'])))                                                               # noqa: E731
        import mascara_d39 as M
        masc, _rel = M.mascara_do_brasil(malha, rg, sha)
        metade = masc & (np.arange(7)[None, :] >= 4)
        ano = {'nome': 'anomalia', 'método': 'anomalia', 'candidato': dict(esc[UR]['sem_satélite']['candidato'], variável=TX)}
        com_era = next(c for c in KR.candidatos(rg, TX) if 'ERA5-Land' in c['covariáveis'])
        ano['candidato']['krigagem'] = com_era
        ref = {'nome': 'referência', 'método': 'IDW', 'candidato': {'variável': P}}
        ref['método'] = GD.método_do_autor(rg, P)
        t = [{'variável': TX, **ano, 'anos': (1981, 1990), 'máscara': metade}, {'variável': P, **ref, 'anos': (1961, 2025), 'máscara': metade}]
        a, b = faz(), faz(t=t)
        so_ano = faz({**esc, TX: {'sem_satélite': ano, 'satélite': None}})
        so_ref = faz({**esc, P: {'sem_satélite': ref, 'satélite': None}})
        x0, y0, x1, y1 = abre(a, 0), abre(b, 0), abre(a, 1), abre(b, 1)
        z1, w0, w1 = abre(so_ano, 1), abre(so_ref, 0), abre(so_ref, 1)
        igual = lambda u, v, m: np.array_equal(u[:, m], v[:, m], equal_nan=True)                                                                        # noqa: E731
        confere('F-1: fora da célula, a grade é a de antes', all(igual(x1[k], y1[k], masc & ~metade) and igual(x0[k], y0[k], masc & ~metade) for k in GR.CURTOS.values()))
        confere('F-1: na célula, o valor do outro método, com todas as estações', igual(y1['tasmax'], z1['tasmax'], metade) and not igual(y1['tasmax'], x1['tasmax'], metade))
        confere('F-1: na precipitação, também no lugar do satélite', igual(y1['pr'], w1['pr'], metade) and igual(y0['pr'], w0['pr'], metade) and not igual(y1['pr'], x1['pr'], metade))
        confere('F-1: fora do período da célula, o método nacional', igual(y0['tasmax'], x0['tasmax'], masc))
        confere('as derivadas saem das variáveis trocadas (aqui a umidade do teste é 100%, e o déficit de pressão de vapor, 0)', np.allclose(y1['eto'][:, metade], z1['eto'][:, metade], rtol=1e-6)
                and not np.allclose(y1['eto'][:, metade], x1['eto'][:, metade], rtol=1e-3) and igual(y1['eto'], x1['eto'], masc & ~metade), y1['eto'][0])
        meta = json.loads(str(y1['metadados']))
        confere('as trocas nos metadados e nas contagens', [v['nome'] for v in meta['trocas']] == ['anomalia', 'referência'] and
                meta['contagens']['tratamento_individual']['tasmax · anomalia']['pixels'] == int(metade.sum()), meta['contagens'])
        confere('sem troca, nada a mais no arquivo', set(x1) == set(GR.CURTOS.values()) | {'vpd', 'eto', 'dias', 'metadados'} and 'trocas' not in json.loads(str(x1['metadados'])), set(x1))
        d = GM.degraus(pasta, b['meses'], t, masc)
        m = {q: v['tasmax'].mean(axis=0) for q, v in (('antes', x1), ('final', y1))}
        div = {q: np.median(np.abs(v[:, 3] - v[:, 4])[masc[:, 3] & masc[:, 4]]) for q, v in m.items()}
        q = next(v for v in d if v['variável'] == TX)
        confere('o degrau na divisa: por variável, período e mês, antes e depois', [(v['variável'], v['período'], v['mês']) for v in d] == [(TX, '1981–1990', 2), (P, '1961–2025', 2),
                (P, '1961–2025', 12)] and q['pares_na_divisa'] == int((masc[:, 3] & masc[:, 4]).sum()) and abs(q['divisa_antes'] - div['antes']) < 1e-4 and
                abs(q['divisa_depois'] - div['final']) < 1e-4 and q['unidade_da_diferença'] == '°C', (d, div))
        erro('troca fora da máscara: para', lambda: faz(t=[{**t[0], 'máscara': np.ones((6, 7), bool)}]), 'fora da máscara')
        erro('dois métodos no mesmo pixel: para', lambda: faz(t=[t[0], {**t[0], 'nome': 'outra'}]), 'mesmo pixel')
    finally:
        shutil.rmtree(pasta)


def t_pares():
    """A conta do degrau contra a do D26, num campo inventado."""
    rng = np.random.default_rng(1)
    v = np.exp(rng.normal(0, 0.05, (30, 30))) * 100
    rot = np.where(np.arange(30)[None, :] < 15, 0, 1) * np.ones((30, 1), int)
    nat, c0 = GM._pares(v, rot, False)
    _n, c1 = GM._pares(np.where(rot == 1, 1.5 * v, v), rot, False)
    confere('fator de 1,5 na divisa: salto de cerca de ln(1,5)', len(c0) == 30 and abs(np.median(c1) - np.log(1.5)) < 0.04 and np.median(c0) < 0.12 < np.median(c1), np.median(c1))
    confere('em °C nas temperaturas, sem depender do zero da escala', np.allclose(GM._pares(v, rot, True)[1], GM._pares(v - 150, rot, True)[1]))


for t in (t_tudo, t_trocas, t_pares):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
