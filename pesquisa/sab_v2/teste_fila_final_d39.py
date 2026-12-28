"""Dados inventados: a rodada final do D39 em cinco etapas (fila_final_d39.py): a decisão, os anos do BR-DWGD, o quadro, os blocos da
grade e o fecho; e o que sai de cada uma (nº 489).
Rodar: python3 -B pesquisa/sab_v2/teste_fila_final_d39.py"""
import copy, csv, io, json, os, shutil, sys, types
from datetime import date
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)


def modulo(nome, corte):
    """Os ajudantes de outro teste, sem rodar os testes dele."""
    m = types.ModuleType(nome); m.__file__ = os.path.join(AQUI, nome + '.py')
    exec(compile(open(m.__file__, encoding='utf-8').read().split(corte)[0], m.__file__, 'exec'), m.__dict__)
    return m


TF_ = modulo('teste_final_d39', '\nt_outra_conta()\n')
TG = modulo('teste_grade_meses_d39', '\nfor t in (t_tudo,')
TB = modulo('teste_brdwgd_d39', '\nfor t in (')
import fila_final_d39 as FF
F, FD, GM, PG, RO, T = FF.F, FF.FD, FF.GM, FF.PG, FF.RO, TF_.T
confere, nova, para_com, pastas = TF_.confere, TF_.nova, TF_.para_com, TF_.TF_.pastas
os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'


def grava(pasta, nome, linhas):
    with open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, tuple(linhas[0]))
        w.writeheader()
        w.writerows(linhas)


def le(cam):
    with open(cam, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------ o que sai
def t_separa():
    pasta, ab = nova(), nova()
    zero = {c: 5 for cs in FF.CONTAGENS.values() for c in cs}
    for nome, cs in FF.CONTAGENS.items():
        cs = cs or ('x',)
        grava(pasta, nome, [{'quem': 'fica', **{c: zero.get(c, 1) for c in cs}}] + [{'quem': f'uma {c}', **{k: 1 if k == c else 5 for k in cs}} for c in cs])
    grava(pasta, 'QUADRO_PIXELS.csv', [{'estações': 'EST83842'}])
    grava(pasta, 'QUADRO_NOVO.csv', [{'estações': 'EST83842'}])
    grava(pasta, 'LISTA_MESES_COPIADOS.csv', [{'estação_a': 'EST83842'}])
    grava(pasta, 'CONTAGEM_SERIES.csv', [{'rede': 'B'}])
    grava(pasta, 'QUADRO_AVISOS.csv', [dict(zip(('assunto', 'conjunto', 'contagem', 'valor'), x)) for x in (
        ('aviso', '', '', 'texto do aviso'), ('estações fora da grade', '', 2, 'EST83842 A9'), ('17-A', '', 'corrigidas', 'EST83842'), ('17-A', '', 'só uma', '83842'), ('sem dado', 'locais guardados, de 9', 3, 'V77|L88 L99'), ('17-A', '', 'guardadas', 7),
        ('sem dado', 'locais guardados, de 986', 2, 'EST83842|Z T2'), ('sem dado', 'estações, B', 1, ''), ('S-1', 'x', 'pr', 1), ('postos', 'até 1 km', 3, 'saíram (20 dias)'))])
    cods = FF.codigos_de_estacao([{'estação': 'EST83842'}, {'estação': 'R|A9'}], {'coordenadas': [{'estação': 'T2'}, {'estação': 83842}],
                                                                               'guardada': {'guardados': [{'estações': ['V77', 'L88']}, {'estações': ['L99']}]}})
    fora = FF.separa(pasta, ab, cods)
    confere(sorted(os.listdir(ab)) == sorted([*FF.CONTAGENS, FF.SEM_CÓDIGO]), 'aberto só o que está na lista: nem pixels, nem listas, nem arquivo novo', sorted(os.listdir(ab)))
    confere(all([x['quem'] for x in le(os.path.join(ab, n))] == ['fica'] and fora[n] == len(cs) for n, cs in FF.CONTAGENS.items() if cs),
            'a linha com uma só estação ou um só pixel, em qualquer das contagens, fica de fora', fora)
    tudo = ''.join(open(os.path.join(ab, n), encoding='utf-8').read() for n in os.listdir(ab))
    confere(not any(c in tudo for c in ('EST83842', 'A9', 'T2', '83842', 'V77', 'L99')), 'nenhum código de estação nos abertos')
    av = le(os.path.join(ab, FF.SEM_CÓDIGO))
    confere([(x['assunto'], x['contagem'], x['valor']) for x in av] == [
        ('aviso', '', 'texto do aviso'), ('estações fora da grade', '2', 'códigos de estação: só na cópia cifrada'),
        ('17-A', 'corrigidas', 'códigos de estação: só na cópia cifrada'), ('17-A', 'só uma', 'códigos de estação: só na cópia cifrada'),
        ('sem dado', '3', 'códigos de estação: só na cópia cifrada'), ('17-A', 'guardadas', '7'),
        ('sem dado', '2', 'códigos de estação: só na cópia cifrada'), ('postos', '3', 'saíram (20 dias)')], 'os avisos, sem código e sem a contagem de uma só', av)
    menos = nova()
    FF.separa(pasta, menos, cods, ('SERIES_CURTAS.csv',))
    confere('SERIES_CURTAS.csv' not in os.listdir(menos) and 'QUADRO_FINAL.csv' in os.listdir(menos), 'séries curtas incompletas: o arquivo fica só no pacote cifrado')
    grava(pasta, 'QUADRO_FINAL.csv', [{'variável': 'x'}])
    para_com(ValueError, lambda: FF.separa(pasta, nova(), set()), 'CSV sem a coluna de contagem esperada: para')
    import quadro_d39 as Q, series_curtas_d39 as SC
    de = {'QUADRO_FINAL.csv': Q.COLUNAS, 'QUADRO_CELULAS.csv': Q.COLUNAS_CELULA, 'QUADRO_ANTES_DO_TRATAMENTO.csv': Q.COLUNAS, 'QUADRO_CONTRA_A_REFERENCIA.csv': Q.COLUNAS_REFERENCIA,
          'QUADRO_CONTAGENS.csv': Q.COLUNAS_CONTA, 'QUADRO_TRATAMENTO.csv': Q.COLUNAS_TRATAMENTO, 'QUADRO_DEGRAU_ENTRE_METODOS.csv': GM.COLUNAS_DEGRAU,
          'QUADRO_ESTACOES_DO_AUTOR.csv': Q.COLUNAS_DO_AUTOR, 'QUADRO_METRICAS_AUTOR.csv': Q.COLUNAS_AUTOR, 'SERIES_CURTAS.csv': SC.COLUNAS}
    ruins = {n: set(FF.CONTAGENS[n]) - set(c) for n, c in de.items() if set(FF.CONTAGENS[n]) - set(c)}
    confere(not ruins, 'as colunas de contagem são as que o programa grava', ruins)


def t_log():
    d = nova()
    prog = os.path.join(d, 'pesquisa', 'sab_v2', 'x.py')
    os.makedirs(os.path.dirname(prog))
    with open(prog, 'w', encoding='utf-8') as f:
        f.write("def conta():\n    raise ValueError('estação EST83842: 12 dias')\nprint('10:00:00 início: P0')\nprint('PARADA em P7: EST83842, 31 séries')\n"
                "print('P7 x: feita')\nprint('RODADA FINAL: processo 1: pronto')\nprint('RODADA FINAL: processo 2: prontoAVISO estação EST83842')\nprint('10:00:01 fim: P0 (0.1 min)PARADA EST83842')\nprint('10:00:02 início: teste das camadas > métricas das fontes, uma a uma: precipitação')\nconta()\n")
    log, tela = os.path.join(d, 'log.txt'), io.StringIO()
    velho, sys.stdout = sys.stdout, tela
    try:
        rc = FF.com_log_fechado([sys.executable, '-B', prog], log)
    finally:
        sys.stdout = velho
    t = tela.getvalue()
    confere(rc == 1 and '10:00:00 início: P0' in t and 'processo 1: pronto' in t and 'uma a uma: precipitação' in t and 'line 2, in conta' in t and 'ValueError (a mensagem' in t, 'no LOG: etapas, lugar e tipo do erro', t)
    confere('EST83842' not in t and 'processo 2' not in t and '31' not in t and 'feita' not in t, 'no LOG: nenhum código de estação nem contagem', t)
    confere('EST83842: 12 dias' in open(log, encoding='utf-8').read(), 'o texto inteiro vai para o arquivo que é cifrado')
    pasta, saida, dentro = nova(), nova(), nova()
    grava(pasta, 'QUADRO_AVISOS.csv', [{'a': 1}])
    os.makedirs(os.path.join(pasta, 'partes'))
    open(os.path.join(pasta, 'partes', 'P1_P6.pkl'), 'wb').write(b'series')
    FF.fecha_o_pacote(pasta, saida, log)
    confere(os.listdir(saida) == [FF.PACOTE_FINAL], 'parou: só o pacote cifrado', os.listdir(saida))
    F.abre(os.path.join(saida, FF.PACOTE_FINAL), dentro)
    confere(sorted(os.listdir(dentro)) == [FF.LOG, 'QUADRO_AVISOS.csv'], 'dentro dele, os CSV e o LOG; nenhuma parte com séries', os.listdir(dentro))


# ------------------------------------------------------------------------------------------------ a grade em blocos
def t_blocos():
    rg = TG.regras()
    fase, cov = TG.fase_e_covariaveis(rg)
    esc = TG.escolhas(rg)
    d = nova()
    malha, sha = TG.TM.malha(d, [[TG.TM.quadrado(-51.97, -25.5, -51.42, -25.01)]], 'BR.zip')
    alt = np.random.default_rng(2).uniform(300, 900, (6, 7))
    meses = [(1980, 12), (1981, 1), (1981, 2)]
    entrada = {'malha': malha, 'sha256_da_malha': sha, 'altitude_pixel': alt, 'meses': meses}
    fonte = lambda: TG.LC.FonteEE(TG.TL.EE())                                                               # noqa: E731
    troca = [{'variável': TG.TX, 'nome': 'referência', 'método': 'IDW com altitude', 'candidato': {'variável': TG.TX}, 'anos': (1961, 1990),
              'máscara': GM.M.mascara_do_brasil(malha, rg, sha)[0] & (np.arange(7)[None, :] < 3)}]
    faz = lambda ent, onde: TG.silencio(lambda: GM.rodar(fase, esc, ent, rg, cov, fonte(), onde, PG.parte, PG.chave, 'k1', troca))   # noqa: E731
    inteira = faz(entrada, nova())
    preparo = nova()
    try:
        faz(dict(entrada, só_preparar=True), preparo)
        confere(False, 'a grade só preparada para antes do primeiro mês')
    except ValueError as e:
        confere(str(e) == GM.SÓ_PREPARADA and not os.path.exists(os.path.join(preparo, 'grade')), 'a grade só preparada para antes do primeiro mês', e)
    e = PG.carrega(preparo, GM.ENTRADA_DOS_BLOCOS)
    pacotes = []
    for bloco in GM.partes_dos_meses(meses, 2):
        pasta = nova()
        PG.junta_manifestos(pasta, [preparo], so=FF.do_quadro)
        PG.parte(pasta, PG.MARCA_DOS_DADOS, PG.chave('m'), lambda: 'marca')
        ps = TG.silencio(lambda: FF.meses_do_bloco(fase, e, {k: v for k, v in entrada.items() if k != 'meses'}, cov, fonte, pasta, bloco, 2))
        sai = nova()
        FF.empacota([pasta], sai, lambda n: False)
        FF.empacota(ps, sai, lambda n: n.startswith('P10 grade '), com_a_grade=True)
        nomes = [x['parte'] for x in RO._partes(sai)]
        confere(sorted(nomes) == sorted([PG.MARCA_DOS_DADOS] + [f'P10 grade {a}-{m:02d}' for a, m in bloco]), 'do bloco saem só a marca e os meses dele', nomes)
        pacotes.append(sai)
    fim = nova()
    PG.junta_manifestos(fim, [preparo], so=FF.do_quadro)
    for x in pacotes:
        GM.junta_grade(fim, [x])
    r = faz(dict(entrada, só_juntar=True), fim)
    confere([(x['mês'], x['sha256']) for x in r['meses']] == [(x['mês'], x['sha256']) for x in inteira['meses']], 'a grade em blocos é a da rodada inteira, byte a byte')
    para_com(ValueError, lambda: faz(dict(entrada, chave_dos_meses='outra'), nova()), 'bloco com outra chave dos meses: para antes de fazer mês')
    ruim = nova()
    PG.junta_manifestos(ruim, [preparo], so=FF.do_quadro)
    FF.TENTATIVAS, FF.ESPERA_S = 2, 0

    class Cai:
        def __getattr__(self, _n):
            raise ConnectionError('inventada')
    para_com(ValueError, lambda: TG.silencio(lambda: FF.meses_do_bloco(fase, e, {k: v for k, v in entrada.items() if k != 'meses'}, cov, Cai, ruim, meses, 2)),
             'a leitura do Earth Engine que não volta: o bloco para')
    vezes = []

    def capenga():
        vezes.append(1)
        if len(vezes) == 1:
            raise json.JSONDecodeError('resposta cortada', '', 0)
        return fonte()
    so = nova()
    PG.junta_manifestos(so, [preparo], so=FF.do_quadro)
    TG.silencio(lambda: FF._insiste(lambda _k: GM.rodar(fase, e['escolhidos'], dict(entrada, meses=meses[:1]), e['regras'], cov, capenga(), so, PG.parte, PG.chave,
                                                        e['chave_da_fase'], e['trocas']), 0))
    confere(len(vezes) == 2 and any(x['parte'] == 'P10 grade 1980-12' for x in RO._partes(so)), 'a leitura que cai uma vez é tentada de novo')


# ------------------------------------------------------------------------------------------------ as três etapas
def t_etapas():
    """Só com a precipitação, e com o quadro e a grade de mentira: a ordem das etapas, o que viaja e as paradas."""
    leitura, extras, regras = TF_.TF_.cena()
    regras['concorrentes'] = [c for c in regras['concorrentes'] if c['nome'] != 'anomalia']                  # a fila inteira está no teste_final_d39
    PG.OBRIGATÓRIOS = {TF_.TF_.P: ('krigagem', 'duas etapas')}
    visto = []

    rg, pix = TB.regras(), [(0, 0), (0, 2), (1, 3)]
    alt, reg = np.full((4, 5), 500.0), np.full((4, 5), 'Sul', object)
    lidos, trocas_do_quadro = [], [[]]

    def fonte_br():
        ee = TB.EE(rg, TB.campos, TB.CLASSE)
        return FF.BR.FonteBR(ee, rg)

    def quadro(*x):
        lidos.append(FF.BR.rodar(pix, x[4], alt, reg, rg, x[8], x[9], x[10], FF.BR.anos())['valores'])
        meses = x[12]([{'variável': 'v', 'nome': 'n'}]) if callable(x[12]) else x[12]
        return {'linhas': [], 'trocas': trocas_do_quadro[0], 'meses': meses}

    def grade(fase, escolhidos, entrada, regras_, cov, fonte, pasta, parte, chave, k1, trocas=()):
        km = chave('meses', k1, escolhidos)
        if entrada.get('chave_dos_meses') not in (None, km):
            raise ValueError('outra chave')
        visto.append(({k for k in entrada}, [t['nome'] for t in trocas]))
        if entrada.get('só_preparar'):
            parte(pasta, GM.ENTRADA_DOS_BLOCOS, chave('e', km), lambda: {'escolhidos': escolhidos, 'trocas': trocas, 'regras': regras_, 'chave_da_fase': k1, 'chave_dos_meses': km})
            raise ValueError(GM.SÓ_PREPARADA)
        feitos = []
        for a, m in entrada.get('meses') or [(1961, 1), (1961, 2), (1961, 3)]:
            arq = os.path.join('grade', km[:12], f'{a}_{m}.npz')

            def um(arq=arq, a=a, m=m):
                if entrada.get('só_juntar'):
                    raise ValueError(f'falta {a}-{m}')
                os.makedirs(os.path.dirname(os.path.join(pasta, arq)), exist_ok=True)
                with open(os.path.join(pasta, arq), 'wb') as f:
                    f.write(b'%d %d' % (a, m))
                return {'mês': f'{a}-{m:02d}', 'arquivo': arq, 'sha256': PG._sha(os.path.join(pasta, arq)), 'contagens': {}}
            feitos.append(parte(pasta, f'P10 grade {a}-{m:02d}', chave('m', km), um))
        return {'meses': feitos}
    guarda = PG.GM.base, PG.QF.rodar, PG.GM.rodar, FF.BR.anos
    FF.BR.anos = lambda: [(date(a, 7, 5), date(a, 7, 6)) for a in (2009, 2010, 2011)]
    PG.GM.base, PG.QF.rodar, PG.GM.rodar = (lambda *x: ('m', {}, 'r', 'a')), quadro, grade
    try:
        extras = dict(extras, quadro={}, grade={'malha': 'x.zip'})
        rodar = lambda e, pasta: T.rodar(leitura, e, regras, pasta)[0]                                       # noqa: E731
        simples = {k: v for k, v in extras.items() if k not in ('quadro', 'grade')}
        antes = nova()
        T.rodar(leitura, dict(simples, até='normais'), regras, antes)
        nd = len(set(PG.carrega(antes, 'P1-P6')['etapas']['dobras']['grupo'].values()))
        ondas = F.trabalhos(regras, {(TF_.TF_.P, 'krigagem'): (nd, 1)})
        pacotes, nomes = TF_.fila(leitura, simples, regras, ondas), FD.esperadas(ondas)
        d0, e0 = nova(), nova()
        FF.etapa_decide(rodar, extras, d0, TF_.abertos(pacotes), nomes)
        FF.empacota([d0], e0, FF.do_quadro)
        confere(not visto and not lidos and FF.BR.ENTRADA_DOS_ANOS in [x['parte'] for x in RO._partes(e0)], 'a primeira etapa para antes de ler o BR-DWGD e da grade')
        dos_anos = []
        for quais in ([2009, 2010], [2011]):
            ps = TG.silencio(lambda: FF.etapa_anos(e0, quais, fonte_br, nova(), 2))
            dos_anos.append(nova())
            FF.empacota(ps, dos_anos[-1], lambda n: n.startswith('P11 BR-DWGD '))

        def antes_do_quadro(quais):
            return lambda p_: PG.junta_manifestos(p_, [e0, *quais], so=FF.do_quadro)
        para_com(ValueError, lambda: FF.etapa_quadro(rodar, extras, nova(), TF_.abertos(pacotes), nomes, antes_do_quadro(dos_anos[:1])), 'com um ano do BR-DWGD faltando, o quadro para')
        d1 = nova()
        FF.etapa_quadro(rodar, extras, d1, TF_.abertos(pacotes), nomes, antes_do_quadro(dos_anos))
        direto = TG.silencio(lambda: FF.BR.rodar(pix, fonte_br(), alt, reg, rg, nova(), PG.parte, PG.chave, FF.BR.anos()))['valores']
        confere(len(lidos) == 1 and all(np.array_equal(lidos[0][c], direto[c], equal_nan=True) for c in direto), 'o BR-DWGD em pedaços é o da leitura de uma vez')
        q = nova()
        FF.empacota([d1], q, FF.do_quadro)
        saiu = [x['parte'] for x in RO._partes(q)]
        confere(GM.ENTRADA_DOS_BLOCOS in saiu and PG.MARCA_DOS_DADOS in saiu and any(n.startswith('P8 ') for n in saiu) and
                not [n for n in saiu if not n.startswith(FF.DO_QUADRO) and n != PG.MARCA_DOS_DADOS], 'da etapa do quadro saem a decisão em diante e a marca; nenhuma série', saiu)
        blocos = []
        for meses in ([(1961, 1), (1961, 2)], [(1961, 3)]):
            pasta = nova()
            ps = TG.silencio(lambda: FF.etapa_bloco(rodar, dict(extras), pasta, q, meses, lambda: 'fonte', 2))
            confere(not any(x['parte'].startswith('P7 ') for x in RO._partes(pasta)), 'o bloco não faz nem traz a validação cruzada')
            blocos.append(nova())
            FF.empacota([pasta], blocos[-1], lambda n: False)
            FF.empacota(ps, blocos[-1], lambda n: n.startswith('P10 grade '), com_a_grade=True)
        fim, abertos = nova(), []

        def um_por_vez(quais):
            for b in quais:
                abertos.append(b)
                yield b
        r = FF.etapa_fecha(rodar, extras, fim, TF_.abertos(pacotes), nomes, lambda p_: PG.junta_manifestos(p_, [q], so=FF.do_quadro), lambda: um_por_vez(blocos))
        confere([x['mês'] for x in r['grade']['meses']] == ['1961-01', '1961-02', '1961-03'] and r['quadro_final']['meses'] == r['grade']['meses'] and len(abertos) == 2,
                'o fecho junta os blocos e o quadro recebe todos os meses', r['paradas'])
        confere(all(t == ['n'] for _e, t in visto) and visto[-1][0] >= {'só_juntar'}, 'as trocas do quadro chegam a todos os blocos', visto)
        confere(json.loads(json.dumps(FF.decisoes(r), default=str))['métodos'].keys() == r['escolhidos'].keys(), 'as decisões da rodada, para o pacote cifrado')
        para_com(ValueError, lambda: FF.etapa_fecha(rodar, extras, nova(), TF_.abertos(pacotes), nomes, lambda p_: PG.junta_manifestos(p_, [q], so=FF.do_quadro), lambda: iter(blocos[:1])), 'com um bloco faltando, o fecho para')
        confere(not FF.curtas_incompletas(r), 'sem falha nas séries curtas, nada a avisar')
        trocas_do_quadro[0] = [{'variável': TF_.TF_.P, 'nome': 'n'}]
        velho = PG.SC.calcular
        PG.SC.calcular = lambda *x: (_ for _ in ()).throw(ValueError('sem série')) if len(x) > 6 else velho(*x)
        try:
            r = FF.etapa_fecha(rodar, extras, nova(), TF_.abertos(pacotes), nomes, lambda p_: PG.junta_manifestos(p_, [q], so=FF.do_quadro), lambda: iter(blocos))
        finally:
            PG.SC.calcular, trocas_do_quadro[0] = velho, []
        confere(r['paradas'] and FF.curtas_incompletas(r) and FF.decisoes(r)['paradas'], 'séries curtas que falham no fim: a rodada fecha, com o aviso', r['paradas'])
        outra = copy.deepcopy(leitura)
        k = next(k for k in sorted(outra['séries'], key=str) if k[2] == TF_.TF_.P)
        s = outra['séries'][k]
        outra['séries'][k] = s._replace(valor=np.where(np.isnan(s.valor), s.valor, s.valor + 1.0))
        para_com(ValueError, lambda: FF.etapa_bloco(lambda e, pasta: T.rodar(outra, e, regras, pasta)[0], dict(extras), nova(), q, [(1961, 1)], lambda: 'fonte', 1),
                 'bloco com outros dados: para')
        PG.QF.rodar = lambda *x: (_ for _ in ()).throw(ValueError('o quadro caiu'))
        para_com(ValueError, lambda: FF.etapa_quadro(rodar, extras, nova(), TF_.abertos(pacotes), nomes, antes_do_quadro(dos_anos)), 'quadro que para: a etapa para, e nada segue')
    finally:
        PG.GM.base, PG.QF.rodar, PG.GM.rodar, FF.BR.anos = guarda


def t_pedido():
    base = {'pode': 'inventado', 'codigo_sha256': PG.codigo_sha(), 'camadas_da_rodada': '11', 'banco_da_rodada': '22', 'cv_da_rodada': '33', 'blocos': 20, 'blocos_de_anos': 13,
            'srtm': {'arquivo': 'x.csv', 'sha256': '0' * 64}, 'marcas': {'arquivo': 'a', 'ficha': 'b'}, 'pedaços': {f'{TF_.TF_.P}|krigagem': [30, 1]}}
    FF.confere_pedido(base)
    confere(True, 'o pedido certo passa')
    for t, muda in (('sem a rodada da validação cruzada', {'cv_da_rodada': ''}), ('com zero blocos', {'blocos': 0}), ('com outro código', {'codigo_sha256': '1' * 64})):
        para_com(ValueError, lambda: FF.confere_pedido(dict(base, **muda)), f'pedido {t}: para')
    para_com(ValueError, lambda: FF.confere_pedido({k: v for k, v in base.items() if k != 'blocos'}), 'pedido sem um campo: para')
    para_com(ValueError, lambda: FF.confere_malhas(nova()), 'sem as malhas do IBGE: para')
    vindo = []
    velho, FF.urllib.request.urlopen = FF.urllib.request.urlopen, lambda u, timeout: (vindo.append(u), io.BytesIO(b'outro arquivo'))[1]
    try:
        para_com(ValueError, lambda: FF.baixa_malhas(nova()), 'malha do IBGE com outro SHA-256: para')
    finally:
        FF.urllib.request.urlopen = velho
    confere([u.rsplit('/', 1)[1] for u in vindo] == list(FF.MALHAS) and all(u.startswith('https://geoftp.ibge.gov.br/') for u in vindo), 'as malhas vêm do IBGE', vindo)
    fluxo = [open(os.path.join(AQUI, '..', '..', '.github', 'workflows', n), encoding='utf-8').read() for n in ('fila_final_d39.yml', 'fila_final_etapa.yml')]
    confere("paths: ['pesquisa/fase1_d39/PEDIDO_FINAL.json']" in fluxo[0] and all('contents: read' in t and 'contents: write' not in t for t in fluxo),
            'fila: só o pedido dispara, e o robô só lê o repositório')
    saem = [x.strip() for x in fluxo[1].split('\n') if 'temp }}/saida' in x]
    confere(saem == ['path: ${{ runner.temp }}/saida/${{ inputs.etapa }}.tar.enc', 'path: ${{ runner.temp }}/saida/final.tar.enc', 'path: ${{ runner.temp }}/saida/abertos'] and
            "if: success() && inputs.etapa == 'fecha'" in fluxo[1], 'fila: sai só o cifrado; os abertos, só com o fecho bem', saem)
    confere('rm -f ~/.config/earthengine/credentials' in fluxo[1], 'fila: a credencial do Earth Engine é apagada')
    confere('fila_final_d39.py' not in PG.arquivos_da_conta() and 'fila_final_d39.py' in PG.arquivos_do_codigo(), 'nenhum módulo da conta importa este arquivo')


for t in (t_separa, t_log, t_pedido, t_blocos, t_etapas):
    print(t.__name__, flush=True)
    t()
for x in pastas:
    shutil.rmtree(x, ignore_errors=True)
falhas = TF_.TF_.falhas
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
