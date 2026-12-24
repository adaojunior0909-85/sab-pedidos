# [22/12/2026] Teste sintético do teste das camadas B e C do D39 (item (30), item (D)), escrito ANTES do código
# (regra 5 do CLAUDE.md). Regras: PROTOCOLO_D39, l.77-78, emenda de 22/12 item 2 e notas datadas de 22/12/2026
# ((15-1) a (15-4); período 1961–2025; "melhor resultado"; família de Holm; E2-A; E1-A; E3-A) e PROTOCOLO_D38 §1.1.
# Autorização: "pode" do responsável de 22/12/2026, 14:17:25 UTC, item (D). SEM Earth Engine, sem rede, sem dado real.
#
# Desenho dos casos: 50 estações, 10 por região, cada uma num bloco de 2° só dela; climas em rodízio, 2 por região.
# Métricas plantadas iguais em todas as estações, salvo onde o caso diz. Com diferença constante, todo sorteio dá a
# mesma mediana: IC = a própria diferença e p = 2 × (0 + 1) / (10.000 + 1). Com as duas grades iguais, p = 1.
#
# Rodar: python3 pesquisa/sab_v2/teste_camadas_d39.py  (sai 0 só se todos passarem)
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']
PREC = 'precipitação'
TMAX = 'temperatura máxima do ar'
VALID = ['cruzada', 'guardada']
GRAUS = '|viés| (°C)'                                              # [24/12/2026] nas temperaturas, decide
BASE = {'|viés| %': 10.0, GRAUS: 1.0, 'r': 0.60, 'KGE': 0.50, 'NSE': 0.40, 'MAE': 3.0, 'RMSE': 8.0}
P_MIN = 2.0 / 10001.0

REGRAS = {
    'sorteios': 10000, 'semente': 20261217, 'bloco_graus': 2, 'casas_decimais_da_coordenada': 6,
    'nível_do_ic': 0.95, 'soma_no_numerador_e_no_denominador_do_p': 1,
    'regiões': REGIOES, 'climas': CLIMAS,
    'tamanho_da_família': {PREC: 128, TMAX: 32, 'temperatura mínima do ar': 32},
}


def estacoes(n_por_regiao=10, pequena=None):
    out = {}
    i = 0
    for ir, reg in enumerate(REGIOES):
        for k in range(n_por_regiao if reg != pequena else 5):
            out[f'E{i:03d}'] = {'latitude': -1.0 - 2.0 * k, 'longitude': -41.0 - 2.0 * ir, 'região': reg,
                                'clima': CLIMAS[k % 5]}
            i += 1
    return out


def metricas(est, fonte, mudancas, variavel=PREC, validacoes=VALID):
    """mudancas(validação, estação, info) → {métrica: diferença A+ − A}; métricas não citadas ficam iguais."""
    linhas = []
    for val in validacoes:
        for st, info in est.items():
            d = mudancas(val, st, info)
            linhas.append({'variável': variavel, 'validação': val, 'conjunto': fonte, 'estação': st, 'n_dias': 3000,
                           'A': dict(BASE), 'A+': {m: BASE[m] + d.get(m, 0.0) for m in BASE}})
    return linhas


def cte(**d):
    d = {({'vies': '|viés| %'}.get(k, k)): v for k, v in d.items()}
    return lambda val, st, info: d


GHCN = {'fonte': 'GHCN-Daily', 'camada': 'B', 'variáveis': [PREC, TMAX]}
HWB = {'fonte': 'Hidroweb B', 'camada': 'B', 'variáveis': [PREC]}
HWC = {'fonte': 'Hidroweb C', 'camada': 'C', 'variáveis': [PREC]}
FONTES = [GHCN, HWB, HWC]

FALHAS = []
N_OK = 0


def confere(nome, cond, extra=''):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FALHAS.append(f'{nome} {extra}')
        print('FALHOU:', nome, extra)


def fonte_de(res, fonte, variavel=PREC):
    return next(x for x in res['fontes'] if x['fonte'] == fonte and x['variável'] == variavel)


def linha(res, fonte, val, metrica, estrato, variavel=PREC):
    return next(x for x in res['tabela'] if x['fonte'] == fonte and x['validação'] == val and x['métrica'] == metrica
                and x['estrato'] == estrato and x['variável'] == variavel)


def espera_erro(nome, f):
    try:
        f()
    except (KeyError, ValueError):
        confere(nome, True)
        return
    except Exception as e:                                              # noqa: BLE001
        confere(nome, False, f'erro errado {type(e).__name__}: {e}')
        return
    confere(nome, False, 'não deu erro')


def caso(nome, f):
    try:
        f()
    except Exception as e:                                              # noqa: BLE001
        FALHAS.append(f'{nome}: {type(e).__name__}: {e}')
        print('ERRO:', nome, type(e).__name__, e)


def principal():
    import camadas_d39 as C
    est = estacoes()

    def tres(g, h, c, regras=REGRAS, e=None):
        e = e or est
        m = metricas(e, 'GHCN-Daily', g) + metricas(e, 'Hidroweb B', h) + metricas(e, 'Hidroweb C', c)
        return C.decidir_fontes(m, e, FONTES, regras)

    zero = cte()

    def c1():   # as duas grades iguais: B não inferior entra com aviso; C igual não entra
        r = tres(zero, zero, zero)
        g, c = fonte_de(r, 'GHCN-Daily'), fonte_de(r, 'Hidroweb C')
        confere('1 B não inferior entra com aviso', g['situação'] == 'entra com aviso', g)
        confere('1 C igual não entra', c['situação'] == 'não entra', c)
        x = linha(r, 'GHCN-Daily', 'cruzada', '|viés| %', 'Brasil')
        confere('1 classe nao_inferior', x['classe'] == 'nao_inferior' and x['p'] == 1.0 and x['n'] == 50, x)
    caso('1', c1)

    def ns1():   # NS-1: fonte sem nenhuma estação na variável
        m = (metricas(est, 'GHCN-Daily', zero) + metricas(est, 'Hidroweb B', cte(vies=-1.0)) + metricas(est, 'Hidroweb C', zero))
        sem = {(PREC, 'GHCN-Daily'), (PREC, 'Hidroweb C')}
        a, r = C.decidir_fontes(m, est, FONTES, REGRAS), C.decidir_fontes(m, est, FONTES, REGRAS, sem)
        confere('NS-1 (i) fonte B sem estação: "sem estação", e não "entra com aviso"', fonte_de(a, 'GHCN-Daily')['situação'] == 'entra com aviso'
                and fonte_de(r, 'GHCN-Daily')['situação'] == 'sem estação')
        confere('NS-1 (iv) fonte C também', fonte_de(r, 'Hidroweb C')['situação'] == 'sem estação')
        ph = lambda x: [y['p_holm'] for y in x['tabela'] if y['fonte'] == 'Hidroweb B' and y['papel'] == 'decide']     # noqa: E731
        confere('NS-1 (iii) o p de Holm das outras é o de antes, e o dela é 1', ph(a) == ph(r) and all(
            y['p'] == 1.0 for y in r['tabela'] if y['fonte'] == 'GHCN-Daily') and len(r['tabela']) == len(a['tabela']))
        j = C.decidir_juntas([], est, r, REGRAS)['juntas']
        confere('NS-1 (ii) as juntas não são chamadas, e entra a aprovada sozinha', [(x['situação'], [e['fonte'] for e in x['entram']]) for x in j] ==
                [('uma só aprovada', ['Hidroweb B'])], j)
        confere('NS-1 (vi) não vai para a grade', not any(C.entra_na_grade(fonte_de(r, f), reg, c) for f in ('GHCN-Daily', 'Hidroweb C')
                                                              for reg in REGIOES for c in CLIMAS) and C.entra_na_grade(fonte_de(r, 'Hidroweb B'), 'Sul', CLIMAS[0]))
        confere('NS-1 (v) sem dizer nada, tudo como antes', C.decidir_fontes(m, est, FONTES, REGRAS, ()) == a)
        mexe = C.decidir_fontes(metricas(est, 'GHCN-Daily', cte(vies=-1.0)) + metricas(est, 'Hidroweb B', cte(vies=-1.0)) + metricas(est, 'Hidroweb C', zero), est,
                                FONTES, REGRAS, {(PREC, 'GHCN-Daily')})
        confere('NS-1: p = 1 mesmo se a linha dela trouxer diferença', all(y['p'] == 1.0 for y in mexe['tabela'] if y['fonte'] == 'GHCN-Daily')
                and fonte_de(mexe, 'GHCN-Daily')['situação'] == 'sem estação')
    caso('NS-1', ns1)

    def c2():   # melhora de 1 ponto em toda estação: B e C entram sem aviso
        r = tres(cte(vies=-1.0), zero, cte(vies=-1.0))
        confere('2 B melhora entra', fonte_de(r, 'GHCN-Daily')['situação'] == 'entra')
        confere('2 C melhora entra', fonte_de(r, 'Hidroweb C')['situação'] == 'entra')
        x = linha(r, 'Hidroweb C', 'guardada', '|viés| %', 'Brasil')
        confere('2 diferença e IC', abs(x['diferença'] + 1) < 1e-9 and abs(x['ic_superior'] + 1) < 1e-9, x)
        confere('2 p mínimo', abs(x['p'] - P_MIN) < 1e-12, x['p'])
        confere('2 Holm com família fixa de 128', abs(x['p_holm'] - 128 * P_MIN) < 1e-12, x['p_holm'])
        confere('2 melhora', x['classe'] == 'melhora', x['classe'])
        confere('2 |viés| nos 11 estratos decide', sum(1 for y in r['tabela'] if y['fonte'] == 'GHCN-Daily'
                and y['validação'] == 'cruzada' and y['papel'] == 'decide' and y['métrica'] == '|viés| %') == 11)
        confere('2 16 comparações por fonte e validação', sum(1 for y in r['tabela'] if y['fonte'] == 'GHCN-Daily'
                and y['validação'] == 'cruzada' and y['papel'] == 'decide') == 16)
    caso('2', c2)

    def c3():   # estimativa do lado ruim, dentro da margem: não entra (15-3)
        r = tres(cte(vies=1.0), zero, zero)
        g = fonte_de(r, 'GHCN-Daily')
        confere('3 lado ruim não entra', g['situação'] == 'não entra', g)
    caso('3', c3)

    def c4():   # validações discordam: não entra (15-4)
        r = tres(lambda v, s, i: {'|viés| %': -1.0 if v == 'cruzada' else 1.0}, zero, zero)
        confere('4 discordam não entra', fonte_de(r, 'GHCN-Daily')['situação'] == 'não entra')
    caso('4', c4)

    def c5():   # veto do Brasil em outra métrica: não entra, mesmo melhorando o |viés|
        r = tres(cte(vies=-1.0, KGE=-0.2), cte(vies=-1.0, RMSE=1.0), zero)
        confere('5 veto Brasil KGE', fonte_de(r, 'GHCN-Daily')['situação'] == 'não entra')
        confere('5 veto Brasil RMSE (margem relativa 5%)', fonte_de(r, 'Hidroweb B')['situação'] == 'não entra')
        x = linha(r, 'Hidroweb B', 'cruzada', 'RMSE', 'Brasil')
        confere('5 classe veto', x['classe'] == 'veto', x)
    caso('5', c5)

    def c6():   # veto numa região: entra, menos nela (15-1)
        r = tres(lambda v, s, i: {'|viés| %': 10.0 if i['região'] == 'Norte' else -1.0}, zero, zero)
        g = fonte_de(r, 'GHCN-Daily')
        confere('6 entra', g['situação'] == 'entra', g)
        confere('6 sem o Norte', g['regiões_fora'] == ['Norte'] and g['climas_fora'] == [], g)
        confere('6 entra_na_grade Norte', C.entra_na_grade(g, 'Norte', 'úmido') is False)
        confere('6 entra_na_grade Sul', C.entra_na_grade(g, 'Sul', 'úmido') is True)
    caso('6', c6)

    def semi(v, s, i):
        return {'|viés| %': 10.0 if i['clima'] == 'semiárido' else -1.0}

    def c7():   # veto num clima tira a fonte daquele clima, em todas as regiões (E5-A, 22/12, 17:03:41 UTC)
        r = tres(semi, zero, zero)
        g = fonte_de(r, 'GHCN-Daily')
        confere('7 clima fora', g['climas_fora'] == ['semiárido'] and g['regiões_fora'] == [], g)
        confere('7 entra', g['situação'] == 'entra', g)
        confere('7 entra_na_grade', C.entra_na_grade(g, 'Sul', 'semiárido') is False
                and C.entra_na_grade(g, 'Sul', 'úmido') is True)
    caso('7', c7)

    def c8():   # o veto no clima numa validação só também tira (E5-A: "em qualquer uma das duas")
        r = tres(lambda v, s, i: {'|viés| %': 10.0 if v == 'guardada' and i['clima'] == 'semiárido' else -1.0}, zero, zero)
        g = fonte_de(r, 'GHCN-Daily')
        confere('8 veto de clima só na guardada', g['climas_fora'] == ['semiárido'], g)
    caso('8', c8)

    def c9():   # região com menos de 10 estações não decide e segue o clima (E5-A e D38 §1.1, item 5)
        e = estacoes(15, pequena='Norte')                   # 15 por região: o semiárido fica com 13 (≥ 10)

        def m(v, s, i):
            if i['região'] == 'Norte':
                return {'|viés| %': 10.0}
            return {'|viés| %': 10.0 if i['clima'] == 'semiárido' else -1.0}
        r = tres(m, zero, zero, e=e)
        g = fonte_de(r, 'GHCN-Daily')
        x = linha(r, 'GHCN-Daily', 'cruzada', '|viés| %', 'Norte')
        confere('9 região pequena não veta', x['classe'] == 'pequeno' and 'Norte' not in g['regiões_fora'], g)
        confere('9 a pequena segue o clima', C.entra_na_grade(g, 'Norte', 'semiárido') is False
                and C.entra_na_grade(g, 'Norte', 'úmido') is True, g)
    caso('9', c9)

    def c10():   # comparação não feita entra com p = 1; família errada dá erro
        m = (metricas(est, 'GHCN-Daily', cte(vies=-1.0), validacoes=['cruzada']) + metricas(est, 'Hidroweb B', zero)
             + metricas(est, 'Hidroweb C', zero))
        r = C.decidir_fontes(m, est, FONTES, REGRAS)
        g = fonte_de(r, 'GHCN-Daily')
        x = linha(r, 'GHCN-Daily', 'guardada', '|viés| %', 'Brasil')
        confere('10 faltando: p = 1', x['p'] == 1.0 and x['diferença'] is None and x['n'] == 0, x)
        confere('10 faltando: não entra', g['situação'] == 'não entra', g)
        ruim = dict(REGRAS, tamanho_da_família={PREC: 96, TMAX: 32, 'temperatura mínima do ar': 32})
        espera_erro('10 família declarada errada', lambda: tres(zero, zero, zero, regras=ruim))
    caso('10', c10)

    def c11():   # outras métricas por região e clima: só leitura, fora da família, sem veto
        r = tres(lambda v, s, i: {'|viés| %': -1.0, 'KGE': -0.3 if i['região'] == 'Norte' else 0.0}, zero, zero)
        g = fonte_de(r, 'GHCN-Daily')
        x = linha(r, 'GHCN-Daily', 'cruzada', 'KGE', 'Norte')
        confere('11 leitura', x['papel'] == 'leitura' and x['p_holm'] is None, x)
        confere('11 não veta', g['situação'] == 'entra' and g['regiões_fora'] == [], g)
        confere('11 aviso de leitura', any('Norte' in a and 'KGE' in a for a in g['avisos']), g['avisos'])
    caso('11', c11)

    def c12():   # temperatura: uma fonte só, família 32
        m = metricas(est, 'GHCN-Daily', cte(**{GRAUS: -0.1}), variavel=TMAX)
        r = C.decidir_fontes(m, est, [GHCN], REGRAS)
        x = linha(r, 'GHCN-Daily', 'cruzada', GRAUS, 'Brasil', variavel=TMAX)
        confere('12 família 32', abs(x['p_holm'] - 32 * P_MIN) < 1e-12, x['p_holm'])
        confere('12 entra', fonte_de(r, 'GHCN-Daily', TMAX)['situação'] == 'entra')
        confere('12 sem precipitação na saída', all(y['variável'] == TMAX for y in r['fontes']))
    caso('12', c12)

    def c12b():   # [24/12/2026] temperaturas: decide o |viés| em °C, com margem de 0,2 °C; a % só como leitura
        def so(d, camada='B'):
            r = C.decidir_fontes(metricas(est, 'GHCN-Daily', d, variavel=TMAX), est, [dict(GHCN, camada=camada)], REGRAS)
            return r, fonte_de(r, 'GHCN-Daily', TMAX)
        r, f = so(cte(**{'|viés| %': 10.0}))
        x = linha(r, 'GHCN-Daily', 'cruzada', '|viés| %', 'Brasil', variavel=TMAX)
        confere('12b a % piora muito e não decide', f['situação'] == 'entra com aviso' and not f['motivos'] and not f['avisos']
                and x['papel'] == 'leitura' and x['classe'] == 'só leitura' and x['p_holm'] is None and abs(x['diferença'] - 10) < 1e-9, (f, x))
        confere('12b 16 comparações decidem por validação, sem mudar a família', sum(y['papel'] == 'decide' for y in r['tabela']) == 32)
        ruim = lambda v, s, i: {GRAUS: 0.25 if i['região'] == 'Norte' else -0.1}           # noqa: E731
        r, f = so(ruim)
        confere('12b 0,25 °C pior numa região: veto ali', f['regiões_fora'] == ['Norte'] and f['situação'] == 'entra', f)
        r, f = so(lambda v, s, i: {GRAUS: 0.15 if i['região'] == 'Norte' else -0.1})
        x = linha(r, 'GHCN-Daily', 'cruzada', GRAUS, 'Norte', variavel=TMAX)
        confere('12b 0,15 °C pior: dentro da margem', f['regiões_fora'] == [] and x['classe'] == 'neutro_pior', (f, x['classe']))
        r = C.decidir_fontes(metricas(est, 'GHCN-Daily', cte(**{GRAUS: 5.0})), est, [GHCN], dict(REGRAS, tamanho_da_família={PREC: 32}))
        confere('12b na precipitação o °C não entra', all(y['métrica'] != GRAUS for y in r['tabela']), '')
        m = metricas(est, 'GHCN-Daily', cte(), variavel=TMAX)
        for y in m:
            del y['A'][GRAUS]
        espera_erro('12b temperatura sem o |viés| em °C: erro', lambda: C.decidir_fontes(m, est, [GHCN], REGRAS))
    caso('12b', c12b)

    def c13():   # bloco de 2°: dois blocos, um melhora (30) e um piora (20) → IC passa do zero → C não entra
        e = {}
        for k in range(50):
            e[f'E{k:03d}'] = {'latitude': -10.5 if k < 30 else -20.5, 'longitude': -50.5, 'região': REGIOES[k % 5],
                              'clima': CLIMAS[k % 5]}
        m = metricas(e, 'Hidroweb C', lambda v, s, i: {'|viés| %': -1.0 if i['latitude'] > -15 else 10.0})
        r = C.decidir_fontes(m, e, FONTES, REGRAS)
        x = linha(r, 'Hidroweb C', 'cruzada', '|viés| %', 'Brasil')
        confere('13 IC superior 10', abs(x['ic_superior'] - 10) < 1e-9 and abs(x['diferença'] + 1) < 1e-9, x)
        confere('13 C não entra', fonte_de(r, 'Hidroweb C')['situação'] == 'não entra')
    caso('13', c13)

    def juntas(sozinhas, jm, e=None):
        e = e or est
        return C.decidir_juntas(metricas(e, 'juntas', jm), e, sozinhas, REGRAS)

    def c14():   # duas fontes B aprovadas; juntas iguais (não inferior) → entram juntas
        s = tres(zero, zero, zero)
        r = juntas(s, zero)
        j = r['juntas'][0]
        confere('14 entram juntas', j['situação'] == 'entram juntas'
                and [x['fonte'] for x in j['entram']] == ['GHCN-Daily', 'Hidroweb B'], j)
    caso('14', c14)

    def c15():   # com camada C aprovada, juntas precisam melhorar; iguais → só a de maior queda na cruzada
        s = tres(cte(vies=-1.0), lambda v, s_, i: {'|viés| %': -2.0 if v == 'cruzada' else -0.5}, cte(vies=-1.5))
        r = juntas(s, zero)
        j = r['juntas'][0]
        confere('15 só a melhor', j['situação'] == 'entra só uma' and [x['fonte'] for x in j['entram']] == ['Hidroweb B'], j)
        r = juntas(s, cte(vies=-0.5))
        j = r['juntas'][0]
        confere('15 juntas melhoram → entram as três', j['situação'] == 'entram juntas' and len(j['entram']) == 3, j)
        x = linha(r, 'juntas', 'cruzada', '|viés| %', 'Brasil')
        confere('15 Holm das juntas na família de 128', abs(x['p_holm'] - 128 * P_MIN) < 1e-12, x['p_holm'])
    caso('15', c15)

    def c16():   # juntas falham por veto do Brasil; região vetada nas juntas sai para todas
        s = tres(zero, zero, zero)
        j = juntas(s, cte(KGE=-0.2))['juntas'][0]
        confere('16 veto Brasil nas juntas; empate na queda → a primeira da lista', j['situação'] == 'entra só uma'
                and [x['fonte'] for x in j['entram']] == ['GHCN-Daily'], j)
        j = juntas(s, lambda v, s_, i: {'|viés| %': 10.0 if i['região'] == 'Sul' else 0.0})['juntas'][0]
        confere('16 veto de região nas juntas', j['situação'] == 'entram juntas'
                and all('Sul' in x['regiões_fora'] for x in j['entram']), j)
    caso('16', c16)

    def c17():   # uma só aprovada: sem teste das juntas; nenhuma: nada
        s = tres(zero, cte(vies=1.0), zero)
        j = C.decidir_juntas([], est, s, REGRAS)['juntas'][0]
        confere('17 uma só', j['situação'] == 'uma só aprovada' and [x['fonte'] for x in j['entram']] == ['GHCN-Daily'], j)
        s = tres(cte(vies=1.0), cte(vies=1.0), zero)
        j = C.decidir_juntas([], est, s, REGRAS)['juntas'][0]
        confere('17 nenhuma', j['situação'] == 'nenhuma' and j['entram'] == [], j)
        s = tres(zero, zero, zero)
        espera_erro('17 duas aprovadas sem métricas das juntas', lambda: C.decidir_juntas([], est, s, REGRAS))
    caso('17', c17)

    def c18():   # entrada não muda; mesma saída nas duas rodadas; estação sem coordenada dá erro
        m = metricas(est, 'GHCN-Daily', cte(vies=-1.0)) + metricas(est, 'Hidroweb B', zero) + metricas(est, 'Hidroweb C', zero)
        m0, e0, f0, r0 = copy.deepcopy(m), copy.deepcopy(est), copy.deepcopy(FONTES), copy.deepcopy(REGRAS)
        a = C.decidir_fontes(m, est, FONTES, REGRAS)
        b = C.decidir_fontes(m, est, FONTES, REGRAS)
        confere('18 determinístico', a == b)
        confere('18 entrada intacta', m == m0 and est == e0 and FONTES == f0 and REGRAS == r0)
        ruim = copy.deepcopy(est)
        ruim['E000']['latitude'] = None
        espera_erro('18 sem coordenada', lambda: C.decidir_fontes(m, ruim, FONTES, REGRAS))
        dup = m + [copy.deepcopy(m[0])]
        espera_erro('18 linha repetida', lambda: C.decidir_fontes(dup, est, FONTES, REGRAS))
    caso('18', c18)

    # ------------------------------------------------------------ casos pedidos pela revisão de 22/12 (decisor-sab);
    # c19 a c26 vieram depois da 1ª versão do código
    def c19():   # estrato pequeno ou sem dado fica sob aviso, com o n e a validação (D38, emenda 3, itens b e c)
        e = estacoes(pequena='Norte')                        # 45 estações: semiárido com 9, subúmido seco com 9...
        m = (metricas(e, 'GHCN-Daily', zero, validacoes=['cruzada'])
             + metricas({k: v for k, v in e.items() if v['região'] != 'Sul'}, 'GHCN-Daily', zero, validacoes=['guardada']))
        r = C.decidir_fontes(m, e, [GHCN], dict(REGRAS, tamanho_da_família=dict(REGRAS['tamanho_da_família'], **{PREC: 32})))
        av = fonte_de(r, 'GHCN-Daily')['avisos']
        confere('19 região pequena com n', 'cruzada: região Norte com 5 estações (menos de 10): não decide, segue o clima' in av, av)
        confere('19 região sem dado numa validação', 'guardada: região Sul com 0 estações (menos de 10): não decide, segue o clima' in av, av)
        confere('19 clima pequeno com n', 'cruzada: clima semiárido com 9 estações (menos de 10): não decide, segue o Brasil' in av, av)
    caso('19', c19)

    def c20():   # veto de região numa validação só já tira a região (leitura declarada; 15-4)
        r = tres(lambda v, s, i: {'|viés| %': 10.0 if v == 'guardada' and i['região'] == 'Norte' else -1.0}, zero, zero)
        g = fonte_de(r, 'GHCN-Daily')
        confere('20 veto só na guardada', g['regiões_fora'] == ['Norte'] and g['situação'] == 'entra', g)
    caso('20', c20)

    def c21():   # veto do Brasil em outra métrica só na guardada: não entra
        r = tres(lambda v, s, i: {'|viés| %': -1.0, 'KGE': -0.2 if v == 'guardada' else 0.0}, zero, zero)
        confere('21 veto só na guardada', fonte_de(r, 'GHCN-Daily')['situação'] == 'não entra')
    caso('21', c21)

    def c22():   # mediana com pesos iguais dos dois lados: média das duas do meio (dois blocos de 5 estações)
        e = {f'E{k:03d}': {'latitude': -10.5 if k < 5 else -20.5, 'longitude': -50.5, 'região': 'Sul',
                           'clima': 'úmido'} for k in range(10)}
        m = metricas(e, 'Hidroweb C', lambda v, s, i: {'|viés| %': -1.0 if i['latitude'] > -15 else 1.0})
        r = C.decidir_fontes(m, e, [HWC], dict(REGRAS, tamanho_da_família=dict(REGRAS['tamanho_da_família'], **{PREC: 32})))
        x = linha(r, 'Hidroweb C', 'cruzada', '|viés| %', 'Brasil')
        confere('22 p = 1 (metade dos sorteios com mediana no meio)', x['p'] == 1.0 and abs(x['ic_inferior'] + 1) < 1e-9
                and abs(x['ic_superior'] - 1) < 1e-9, x)
    caso('22', c22)

    def c23():   # p pequeno sem passar pelo Holm não é melhora (16 de 50 estações pioram 1 ponto)
        r = tres(zero, zero, lambda v, s, i: {'|viés| %': 1.0 if int(s[1:]) < 16 else -1.0})
        x = linha(r, 'Hidroweb C', 'cruzada', '|viés| %', 'Brasil')
        confere('23 montagem: p < 0,05 e IC do lado bom', x['p'] < 0.05 and x['ic_superior'] < 0 and x['p_holm'] > 0.05, x)
        confere('23 classe não é melhora', x['classe'] == 'nao_inferior', x)
        confere('23 C não entra', fonte_de(r, 'Hidroweb C')['situação'] == 'não entra')
    caso('23', c23)

    def c24():   # o Holm das juntas conta as comparações das sozinhas: 66 + 22 menores que o KGE, logo 128 − 88 = 40
        s = tres(cte(vies=-1.0), cte(vies=-1.0), cte(vies=-1.0))
        j = juntas(s, lambda v, st, i: {'|viés| %': -1.0, 'KGE': (0.1 if int(st[1:]) >= 16 else -0.1) if v == 'cruzada' else 0.0})
        x = linha(j, 'juntas', 'cruzada', 'KGE', 'Brasil')
        confere('24 montagem: p intermediário', 0.001 < x['p'] < 0.025, x['p'])
        confere('24 p_holm = 40 × p', abs(x['p_holm'] - max(128 * P_MIN, 40 * x['p'])) < 1e-12, (x['p'], x['p_holm']))
    caso('24', c24)

    def c25():   # juntas: região já fora na sozinha continua fora dela
        s = tres(lambda v, s_, i: {'|viés| %': 10.0 if i['região'] == 'Norte' else -1.0}, zero, zero)
        j = juntas(s, zero)['juntas'][0]
        fora = {x['fonte']: x['regiões_fora'] for x in j['entram']}
        confere('25 Norte fora só na GHCN-Daily', fora == {'GHCN-Daily': ['Norte'], 'Hidroweb B': []}, fora)
    caso('25', c25)

    def c26():   # juntas com uma validação só, regras diferentes das sozinhas e |viés| negativo: erro
        s = tres(zero, zero, zero)
        espera_erro('26 juntas com uma validação só', lambda: C.decidir_juntas(
            metricas(est, 'juntas', zero, validacoes=['cruzada']), est, s, REGRAS))
        espera_erro('26 regras diferentes das sozinhas', lambda: C.decidir_juntas(
            metricas(est, 'juntas', zero), est, s, dict(REGRAS, semente=1)))
        espera_erro('26 |viés| negativo (veio com sinal)', lambda: tres(cte(vies=-11.0), zero, zero))
    caso('26', c26)

    def c27():   # E5-A nas juntas (caso pedido na 2ª revisão; veio depois do código)
        s = tres(zero, zero, zero)
        so_g = lambda v, st, i: {'|viés| %': 10.0 if v == 'guardada' and i['clima'] == 'semiárido' else 0.0}
        j = juntas(s, so_g)['juntas'][0]
        confere('27 veto de clima nas juntas, numa validação só, tira de todas', j['situação'] == 'entram juntas'
                and all(x['climas_fora'] == ['semiárido'] for x in j['entram'])
                and all(C.entra_na_grade(x, r_, 'semiárido') is False for x in j['entram'] for r_ in REGIOES), j)
        s = tres(semi, zero, zero)
        j = juntas(s, zero)['juntas'][0]
        fora = {x['fonte']: x['climas_fora'] for x in j['entram']}
        confere('27 clima já fora na sozinha continua fora', fora == {'GHCN-Daily': ['semiárido'], 'Hidroweb B': []}, fora)
        e = {('E%03d' % k): {'latitude': -1.0 - 2*(k % 20), 'longitude': -41.0 - 2*(k//20), 'região': REGIOES[k % 5], 'clima': CLIMAS[k // 5 % 5]} for k in range(75)}
        sm = lambda v, st, i: {'|viés| %': -1.0}
        s = tres(sm, sm, zero, e=e)
        e2 = {k: v for k, v in e.items() if not (v['região'] == 'Norte' and int(k[1:]) > 40)}
        ruim = lambda v, st, i: {'|viés| %': 10.0 if i['região'] == 'Norte' else 0.0}
        j = C.decidir_juntas(metricas(e2, 'juntas', ruim), e, s, REGRAS)['juntas'][0]
        confere('27 juntas não inferiores: aviso', all(x['situação'] == 'entra com aviso' for x in j['entram']), j)
        confere('27 juntas: região pequena não veta e leva aviso com n', all(x['regiões_fora'] == [] and
                any(a.startswith('juntas: cruzada: região Norte com 9 est') for a in x['avisos']) for x in j['entram']), j)
    caso('27', c27)

if __name__ == '__main__':
    caso('importar', principal)
    print(f'{N_OK} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS or not N_OK else 0)
