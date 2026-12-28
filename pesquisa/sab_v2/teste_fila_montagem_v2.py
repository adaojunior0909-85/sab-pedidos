"""Dados inventados (grade 2 × 3, três meses): a montagem do SAB_V2 e a comparação SAB_V1 × SAB_V2 em blocos de anos (fila_montagem_v2.py). Nenhum Earth Engine: a
fonte é de mentira. Escrito antes do código. Rodar: python3 -B pesquisa/sab_v2/teste_fila_montagem_v2.py"""
import ast
import copy
import csv
import hashlib
import json
import os
import shutil
import sys
import tempfile
import types
from datetime import date

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import comparacao_v1_v2_d39 as C  # noqa: E402
import fila_montagem_v2 as FM  # noqa: E402
import grade_d39 as GR  # noqa: E402
import juntar_tudo_v2 as J  # noqa: E402
import regras_producao_d39 as RG  # noqa: E402

PG, GV, AS = FM.PG, FM.GV, FM.AS
FORMA = GV.ALTURA, GV.LARGURA = (2, 3)
SERIE = [(1990, 11), (1990, 12), (1991, 1)]
MASCARA = np.array([[True, True, True], [True, True, False]])
REGIAO = np.array([['Norte'] * 3, ['Sul', 'Sul', None]], object)
CLIMA = np.array([['muito úmido'] * 3, ['úmido', 'úmido', None]], object)
REGRAS = copy.deepcopy(RG.regras())
REGRAS['pixel'] = dict(REGRAS['pixel'], linhas=2, colunas=3)
ANTES, DEPOIS = (p for p, _a, _b in J.Q.PERIODOS)
OK, FALHAS, PASTAS = [0], [0], []


def confere(nome, cond, extra=''):
    OK[0] += bool(cond)
    if not cond:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:600])


def erro(nome, f, *trechos):
    try:
        f()
    except ValueError as e:
        return confere(nome, all(t in str(e) for t in trechos), e)
    except Exception as e:  # noqa: BLE001
        return confere(nome, False, repr(e))
    confere(nome, False, 'sem erro')


def nova():
    PASTAS.append(tempfile.mkdtemp(prefix='montagem_'))
    return PASTAS[-1]


def le(*cam):
    with open(os.path.join(*cam), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def cheio(v):
    return np.full(FORMA, v, float)


def do_dia(d):                                                   # um valor que muda de dia para dia
    return 0.1 * (d.toordinal() % 7)


class Fonte:
    """As três fontes do programa, inventadas. `muda`: {(quem, dia): função que mexe no campo}; `cai`: o dia em que a leitura cai."""

    def __init__(self, muda=None, cai=None):
        self.muda, self.cai, self.lidos, self.solo = muda or {}, cai, [], lambda d: None
        self.br = types.SimpleNamespace(classe=lambda: np.ones(FORMA, int), sab_v1=lambda d: self._br(d, 'SAB_V1'), autor=lambda d: self._br(d, 'autor'))
        self.agua = types.SimpleNamespace(v1=lambda d: self._mexe('água', d, {k: cheio(v) for k, v in dict(
            evspsbl=2.0, tran=1.0, mrros=3.0, mrrob=0.5, tsl=25.0, ts=27.0, sm05=0.3, sm100=0.3).items()}),
            era5=lambda d: {'pr': cheio(3.0), 'mrrob': cheio(0.4)}, fator=lambda m: cheio(1.0))

    def _mexe(self, quem, d, x):
        if (quem, d) in self.muda:
            self.muda[quem, d](x)
        return x

    def _br(self, d, quem):
        self.lidos.append((quem, d))
        if d == self.cai:
            raise OSError('a leitura caiu')
        return self._mexe(quem, d, {k: cheio(v) for k, v in dict(pr=5.0, Tmax=31.0, Tmin=21.0, RH=60.0, ET=4.0, Rs=20.0, u2=2.0).items()})

    def v1(self, d):
        """As 16 bandas do SAB_V1 na comparação: a precipitação, 1 mm menor que a da grade; a temperatura do solo, igual."""
        x = dict(tsl=25.0, ts=27.0, pr=3.0 + do_dia(d), tasmax=30.0, tasmin=20.0, hurs=70.0, u2=2.0, rsds=18.0, vpd=1.0, eto=4.0, evspsbl=2.0, tran=1.0,
                 mrros=3.0, mrrob=0.4, sm05=0.3, sm100=0.3)
        x = {k: cheio(v) for k, v in x.items()}
        if d == date(1990, 12, 5):
            x['rsds'][0, 2] = np.nan                                                     # o buraco
        return x


def grava_grade(pasta, so=SERIE, muda=None, chave='k'):
    """Os meses da grade própria, com as partes e o manifesto que os blocos da rodada final deixam. `chave`: a da grade."""
    for ano, mes in so:
        n = J.calendar.monthrange(ano, mes)[1]
        dias = [date(ano, mes, k + 1) for k in range(n)]
        x = {'tasmax': 30.0, 'tasmin': 20.0, 'hurs': 70.0, 'u2': 2.0, 'rsds': 18.0, 'eto': 4.0}
        x['vpd'] = float((GR.es(30.0) + GR.es(20.0)) / 2 * 0.3)
        b = {c: np.full((n, *FORMA), v, np.float32) for c, v in x.items()}
        b['pr'] = np.stack([cheio(4.0 + do_dia(d)) for d in dias]).astype(np.float32)
        for v in b.values():
            v[:, ~MASCARA] = np.nan
        b['u2'][:, 0, 2] = np.nan                                                        # um pixel sem a grade própria do vento
        if muda and (ano, mes) in muda:
            muda[ano, mes](b)
        arquivo = os.path.join('grade', f'grade_d39_{ano:04d}_{mes:02d}.npz')
        os.makedirs(os.path.join(pasta, 'grade'), exist_ok=True)
        np.savez_compressed(os.path.join(pasta, arquivo), dias=np.array([d.toordinal() for d in dias], np.int32), **b)
        calado(PG.parte, pasta, f'P10 grade {ano}-{mes:02d}', chave, lambda: {'mês': f'{ano}-{mes:02d}', 'arquivo': arquivo, 'sha256': J._sha(os.path.join(pasta, arquivo)),
                                                                   'contagens': {}})
    return pasta


FONTES = {c: {ANTES: {}, DEPOIS: {}} for c in J.BANDAS}
FONTES['pr'][ANTES] = {(0, 1): 'BR-DWGD'}
FONTES['u2'][DEPOIS] = {(1, 0): 'BR-DWGD'}
ENTRADA = {'máscara': MASCARA, 'região': REGIAO, 'altitude': cheio(500.0), 'clima': CLIMA, 'fontes': FONTES, 'regras': REGRAS, 'série': SERIE, 'final_da_rodada': '123',
           'SAB_V1': (np.array([[True, True, True], [True, False, True]]), 1)}           # um pixel do SAB_V1 fora da máscara e um fora da grade
MAPAS = {'porosidade': cheio(0.5), 'aridez': None, 'r2a': None, 'bacias_de_ajuste': []}
ANOS = [1990, 1991]


def calado(f, *a, **k):
    velho, sys.stdout = sys.stdout, open(os.devnull, 'w')
    try:
        return f(*a, **k)
    finally:
        sys.stdout.close()
        sys.stdout = velho


def brd1(anos, fonte=None, e=ENTRADA, pasta=None):
    pasta = pasta or nova()
    calado(FM.anos_brd1, anos, e, fonte or Fonte(), pasta)
    return pasta


def monta(anos, conf, grade, fonte=None, e=ENTRADA, mapas=MAPAS, pasta=None):
    pasta = pasta or nova()
    calado(FM.anos_montagem, anos, e, mapas, conf, [grade], fonte or Fonte(), pasta)
    return pasta


def bytes_de(pasta):
    return {os.path.relpath(os.path.join(d, n), pasta): open(os.path.join(d, n), 'rb').read() for d, _s, ns in os.walk(pasta) for n in ns}


def um(L, banda, recorte, medida):
    q = [x for x in L if (x['banda'], x['recorte'], x['medida']) == (banda, recorte, medida)]
    assert len(q) == 1, (banda, recorte, medida, len(q))
    return q[0]


# ------------------------------------------------------------------------------------------------ entradas
def grava_quadro(p, ficam, veto=True):
    """O pacote do quadro final. `ficam`: {(curto, período): a contagem do BR-DWGD}; veto=False: o QUADRO_PIXELS só com o cabeçalho."""
    nome = J.Q.NOME
    with open(os.path.join(p, 'QUADRO_PIXELS.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, J.Q.COLUNAS_PIXEL)
        w.writeheader()
        for m in ('|viés|', 'r') if veto else ():                                           # uma linha por métrica, o mesmo veredito
            w.writerow({'variável': nome['pr'], 'período': ANTES, 'linha': 0, 'coluna': 1, 'métrica': m, 'veredito': 'veto: BR-DWGD, com aviso e pendente'})
            w.writerow({'variável': nome['pr'], 'período': ANTES, 'linha': 0, 'coluna': 2, 'métrica': m, 'veredito': 'sem veto: grade própria'})
            w.writerow({'variável': nome['u2'], 'período': DEPOIS, 'linha': 1, 'coluna': 0, 'métrica': m, 'veredito': 'veto: BR-DWGD, com aviso e pendente'})
    with open(os.path.join(p, 'QUADRO_CONTAGENS.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, J.Q.COLUNAS_CONTA)
        w.writeheader()
        for c in J.BANDAS if ficam is not None else ():
            for per in (ANTES, DEPOIS):
                w.writerow({'variável': nome[c], 'período': per, 'tipo_de_estrato': 'Brasil', 'estrato': 'Brasil', 'ficam_no_BR-DWGD': ficam.get((c, per), 0)})
                w.writerow({'variável': nome[c], 'período': per, 'tipo_de_estrato': 'região', 'estrato': 'Sul', 'ficam_no_BR-DWGD': 99})
    with open(os.path.join(p, 'DECISOES.json'), 'w', encoding='utf-8') as f:
        f.write('{}')
    return p


BRD1 = 'CONFERENCIA_BRDWGD_montagem.csv', 'DIFERENCAS_BRDWGD_montagem.csv'
CONTAS = {('pr', ANTES): 1, ('u2', DEPOIS): 1}


def t_quadro():
    p = nova()
    confere('a fonte de cada pixel sai do QUADRO_PIXELS', FM.fontes_do_quadro(grava_quadro(p, CONTAS)) == FONTES, FM.fontes_do_quadro(p))
    grava_quadro(p, {('pr', ANTES): 2, ('u2', DEPOIS): 1})
    erro('o QUADRO_PIXELS não bate com o QUADRO_CONTAGENS: para', lambda: FM.fontes_do_quadro(p), 'precipitação', '1961–1990')
    confere('nenhum veto (QUADRO_PIXELS só com o cabeçalho) e contagem 0: tudo da grade própria',
            FM.fontes_do_quadro(grava_quadro(nova(), {}, veto=False)) == {c: {ANTES: {}, DEPOIS: {}} for c in J.BANDAS})
    erro('QUADRO_PIXELS só com o cabeçalho e contagem 1: para', lambda: FM.fontes_do_quadro(grava_quadro(nova(), {('pr', ANTES): 1}, veto=False)), '0 pixels', 'precipitação')
    erro('QUADRO_CONTAGENS sem linhas: para', lambda: FM.fontes_do_quadro(grava_quadro(nova(), None)), 'QUADRO_CONTAGENS.csv')
    grava_quadro(p, CONTAS)
    os.remove(os.path.join(p, 'DECISOES.json'))
    erro('o pacote de um fecha que parou (sem o DECISOES.json): para', lambda: FM.fontes_do_quadro(p), 'DECISOES.json')
    grava_quadro(p, CONTAS)
    os.remove(os.path.join(p, 'QUADRO_PIXELS.csv'))
    erro('sem o quadro final: para', lambda: FM.fontes_do_quadro(p), 'QUADRO_PIXELS.csv')


def t_pedido():
    p = {'pode': 'inventado', 'fase_1_aprovada': 'inventado', 'codigo_sha256': PG.codigo_sha(), 'final_da_rodada': '123', 'blocos_da_grade': 20, 'trabalhos': 13,
         'sab_v1_da_comparação': 'banco'}
    FM.confere_pedido(p)
    erro('sem dizer qual SAB_V1 entra na comparação: para', lambda: FM.confere_pedido(dict(p, **{'sab_v1_da_comparação': None})), 'decisão do responsável')
    for c, v in (('pode', ''), ('fase_1_aprovada', ''), ('codigo_sha256', 'x'), ('final_da_rodada', 'x'), ('trabalhos', 66), ('blocos_da_grade', 0)):
        erro(f'pedido com {c} errado: para', lambda c=c, v=v: FM.confere_pedido(dict(p, **{c: v})), 'pedido')
    erro('pedido sem um campo: para', lambda: FM.confere_pedido({k: v for k, v in p.items() if k != 'pode'}), 'pedido')
    n = FM.EXEMPLO['trabalhos']
    confere('o exemplo do pedido: os campos certos, 22 trabalhos de até 3 anos, e não serve como está', set(FM.EXEMPLO) == set(FM.CAMPOS) and n == 22
            and max(len(FM.anos_do_trabalho(n, k)) for k in range(n)) == 3, FM.EXEMPLO)
    erro('o exemplo, sem ser preenchido, para', lambda: FM.confere_pedido(FM.EXEMPLO), 'pedido')
    tudo = [a for k in range(13) for a in FM.anos_do_trabalho(13, k)]
    confere('os 65 anos nos trabalhos, sem repetir', tudo == list(range(1961, 2026)))
    meses = FM.GM.partes_dos_meses(FM.GM.MESES, 20)
    for anos in ([1961], [1964, 1965], [2025]):
        k = FM.blocos_da_grade(anos, 20)
        confere('os blocos da grade que o trabalho baixa têm todos os meses dele, e nenhum sobra',
                {(a, m) for a in anos for m in range(1, 13)} <= {x for i in k for x in meses[i]} and all(any(a in anos for a, _m in meses[i]) for i in k), k)


# ------------------------------------------------------------------------------------------------ BRD-1
def t_brd1():
    inteira, a, b = brd1(ANOS), brd1([1990]), brd1([1991])
    x, y = nova(), nova()
    r = FM.junta_brd1([inteira], x, ENTRADA)
    s = FM.junta_brd1([b, a], y, ENTRADA)
    confere('BRD-1 em dois blocos = um só, byte a byte', bytes_de(x) == bytes_de(y) and r == s, sorted(set(bytes_de(x)) ^ set(bytes_de(y))))
    d = nova()
    direto = J.confere_br(Fonte().br, FONTES, ENTRADA['altitude'], REGIAO, REGRAS, MASCARA, d, serie=SERIE)
    confere('e igual à do confere_br na série inteira', json.loads(json.dumps(direto)) == json.loads(json.dumps(r)) and bytes_de(d) == bytes_de(x), (direto, r))
    erro('falta um bloco da BRD-1: para', lambda: FM.junta_brd1([a], nova(), ENTRADA), 'BRD-1', '1991')

    def mais_um(g):
        g['pr'][0, 1] += 1.0
    ruim, z = brd1(ANOS, Fonte({('autor', date(1991, 1, 7)): mais_um, ('autor', date(1990, 11, 3)): mais_um})), nova()
    erro('SAB_V1 diferente do autor: só para depois de ler todos os anos, com a lista', lambda: FM.junta_brd1([ruim], z, ENTRADA), 'BRD-1: 2 valores')
    confere('a lista das diferenças tem os dois anos', [v['dia'] for v in le(z, 'DIFERENCAS_BRDWGD_montagem.csv')] == ['1990-11-03', '1991-01-07'])


# ------------------------------------------------------------------------------------------------ montagem e comparação
def t_montagem():
    conf, grade = nova(), grava_grade(nova())
    FM.junta_brd1([brd1(ANOS)], conf, ENTRADA)
    inteira, a, b = monta(ANOS, conf, grade), monta([1990], conf, grade), monta([1991], conf, grade)
    x, y = nova(), nova()
    calado(FM.fecha, [inteira], ENTRADA, MAPAS, x)
    calado(FM.fecha, [b, a], ENTRADA, MAPAS, y)
    confere('dois blocos = um só, byte a byte', bytes_de(x) == bytes_de(y), sorted(k for k in set(bytes_de(x)) | set(bytes_de(y)) if bytes_de(x).get(k) != bytes_de(y).get(k)))
    # a conta inteira, sem este programa: a montagem direto no juntar_tudo_v2 e um Acumulador só, com cada mês de uma vez
    f, pasta, meses, acc = Fonte(), nova(), {}, C.Acumulador(REGIAO[MASCARA].astype(str), CLIMA[MASCARA].astype(str), True)
    li, co = np.indices(FORMA)
    lat, lon = (v.reshape(FORMA) for v in GR.centros(np.stack([li.ravel(), co.ravel()], 1), REGRAS))
    listas = [PG.carrega(grade, f'P10 grade {p}-{m:02d}') for p, m in SERIE]
    with open(os.path.join(conf, 'CONFERENCIA_BRDWGD_montagem.json'), encoding='utf-8') as g:
        conferido = json.load(g)
    J.montar(SERIE, FONTES, J.ler_grade(grade, listas), J.ler_br(f.br, MASCARA, ENTRADA['altitude'], REGIAO, REGRAS, conferido, conf),
             lambda g: AS.Campos(g, f.agua, MAPAS['porosidade'], np.where(np.equal(REGIAO, None), '', REGIAO)), 'V2.0', pasta, FORMA, MASCARA, lat, lon,
             REGIAO == 'Sul', lambda m: meses.__setitem__(m.id, m), conferido=conferido, serie=SERIE)
    for m in meses.values():
        dec = FM.D.decodificar(m).bandas
        dias = [date(int(n[-8:-4]), int(n[-4:-2]), int(n[-2:])) for n in dec if n.startswith('pr_')]
        acc.junta([d.toordinal() for d in dias], {c: np.stack([f.v1(d)[c][MASCARA] for d in dias]) for c in C.BANDAS},
                  {c: np.stack([dec[f'{c}_{d:%Y%m%d}'][1].data[MASCARA] for d in dias]) for c in C.BANDAS})
    L, certo = le(x, 'COMPARACAO_A.csv'), acc.linhas()

    def iguais(p, q):
        quase_zero = isinstance(q['valor_v1'], float) and abs(q['valor_v1']) < 1e-9          # a % de um valor que é só arredondamento não diz nada
        return all(str(q[k]) == p[k] or k == 'diferença_%' and quase_zero or abs(float(p[k]) - float(q[k])) <= 1e-9 * max(1, abs(float(q[k]))) for k in C.COLUNAS_A)
    confere('a comparação em blocos = a conta inteira, linha por linha', len(L) == len(certo) and all(iguais(p, q) for p, q in zip(L, certo)),
            [(p, q) for p, q in zip(L, certo) if not iguais(p, q)][:1])
    confere('diferença plantada: +1 mm na precipitação onde é da grade própria', abs(float(um(L, 'pr', '1991–2000', 'média')['diferença']) - 1) < 1e-6
            and abs(float(um(L, 'pr', 'Sul', 'média')['diferença']) - 1) < 1e-6, um(L, 'pr', '1991–2000', 'média'))
    confere('diferença zero: tudo zero', all(float(um(L, 'tsl', r, m)['diferença']) == 0 for r in ('Brasil', 'Sul', 'úmido', '1981–1990') for m in ('média', 'diferença absoluta média', 'percentil 95')))
    confere('buraco: o pixel-dia que falta no SAB_V1 sai dos dois e é contado', um(L, 'rsds', 'Brasil', 'excluídos por falta em um dos dois')['n'] == '1'
            and um(L, 'rsds', 'Brasil', 'pares')['n'] == str(92 * 5 - 1))
    confere('buraco da grade própria do vento: idem, todos os dias', um(L, 'u2', 'Brasil', 'excluídos por falta em um dos dois')['n'] == '92')
    confere('aviso do vento no Sul (nº 445)', 'degraus' in um(L, 'u2', 'Sul', 'tendência por década')['aviso'])
    im = {i['imagem']: i['sha256'] for i in le(x, 'IMAGENS_SHA256.csv')}
    tam = {i['imagem']: int(i['bytes_geotiff']) for i in le(x, 'IMAGENS_SHA256.csv')}
    confere('o tamanho dos GeoTIFF que subiriam ao bucket', tam == {k: sum(os.path.getsize(a['local']) for a in GV.preparar_mes(m, 'SAB_V2', nova())[1]) for k, m in meses.items()}, tam)
    confere('o SHA-256 de cada imagem mensal, o mesmo da imagem montada direto', im == {k: FM.sha_da_imagem(m) for k, m in meses.items()} and len(im) == 3, im)
    confere('muda com um só pixel e com uma propriedade', _muda_o_sha(meses['SAB_V2_1990_12']))
    v = {(k['banda'], k['contagem']): k for k in le(x, 'CONTAGEM_V1.csv')}
    confere('nº 453: pixels do SAB_V1 sem a grade própria e vazios pela máscara', v['todas', 'pixels do SAB_V1']['pixels'] == '6' and v['todas', 'meses lidos']['pixels'] == '3'
            and v['todas', 'vazios pela máscara']['pixels'] == '2' and v['u2', 'sem a grade própria em dia nenhum']['pixels'] == '1' and v['u2', 'pixels-dia sem valor']['pixels_dia'] == '92', v)
    for nome in ('MINIMA_MAIOR_CONTAGENS.csv', 'PIXELS_VAZIOS.csv', 'PONTOS_PENDENTES_1990.csv', 'PONTOS_PENDENTES_1991.csv'):
        confere(f'{nome}: o mesmo do juntar_tudo_v2', open(os.path.join(x, nome), 'rb').read() == open(os.path.join(pasta, nome), 'rb').read())
    confere('a tabela da água e do solo soma os meses', [i['pixels_dia'] for i in le(x, 'AGUA_SOLO.csv') if (i['banda'], i['região']) == ('evspsbl', 'Brasil')] == [str(92 * 5)])
    with np.load(os.path.join(x, 'MENSAIS_PARTE_B.npz')) as z:
        confere('totais do mês por pixel, para a parte B, com o número de dias', z['meses'].tolist() == [list(s) for s in SERIE] and z['v2_pr'].shape == (3, 5)
                and abs(z['v2_pr'][2, 0] - sum(4 + do_dia(date(1991, 1, k)) for k in range(1, 32))) < 0.2 and z['v1_mrros'][0].tolist() == [90] * 5 and (z['n_v2_pr'][1] == 31).all(), {k: z[k][:1] for k in z.files})
    erro('falta um bloco: para, dizendo os anos', lambda: calado(FM.fecha, [a], ENTRADA, MAPAS, nova()), 'falta', '1991')
    erro('bloco de outras entradas: para', lambda: calado(FM.fecha, [a, b], dict(ENTRADA, altitude=cheio(501.0)), MAPAS, nova()), 'outra')
    erro('sem um mês da grade: para antes de ler', lambda: monta([1990], conf, grava_grade(nova(), SERIE[:1])), '1990-12')
    so_um = nova()
    brd1([1990], pasta=so_um)
    erro('a BRD-1 incompleta: nenhum mês é montado', lambda: monta([1990], nova(), grade), 'BRD-1')

    # a mesma parte em dois pacotes
    z = nova()
    calado(FM.fecha, [a, inteira], ENTRADA, MAPAS, z)
    confere('ano repetido em dois pacotes, com o mesmo conteúdo: segue', bytes_de(z) == bytes_de(x))

    def mais_quente(g):
        g['ts'][0, 0] += 1.0
    outro = monta([1990], conf, grade, Fonte({('água', date(1990, 11, 2)): mais_quente}))
    for ordem in ([outro, inteira], [inteira, outro]):
        erro('ano repetido em dois pacotes, com a mesma chave e outro conteúdo: para', lambda ordem=ordem: calado(FM.fecha, ordem, ENTRADA, MAPAS, nova()), 'M3 ano 1990', 'dois pacotes')

    # nenhum veto: nenhum pixel do BR-DWGD
    e, c, z = dict(ENTRADA, fontes=FM.fontes_do_quadro(grava_quadro(nova(), {}, veto=False))), nova(), nova()
    FM.junta_brd1([brd1(ANOS, e=e)], c, e)
    calado(FM.fecha, [monta(ANOS, c, grade, e=e)], e, MAPAS, z)
    confere('nenhum veto: a BRD-1, a montagem e o fecha vão até o fim', len(le(z, 'IMAGENS_SHA256.csv')) == 3)

    # outra grade
    grade2 = grava_grade(nova(), muda={s: lambda b: b['pr'].__iadd__(np.float32(1.0)) for s in SERIE}, chave='k2')
    for nome, g, e in (('de outra rodada final', grade, dict(ENTRADA, final_da_rodada='124')), ('com outra chave, da mesma rodada', grade2, ENTRADA)):
        f, pasta = Fonte(), monta([1990], conf, grade)
        monta([1990], conf, g, f, e, pasta=pasta)
        certo, tem = (PG.carrega(q, 'M3 ano 1990')['imagens'] for q in (monta([1990], conf, g, e=e), pasta))
        confere(f'mesma pasta, com a grade {nome}: o ano é refeito com ela', f.lidos and tem == certo, (len(f.lidos), tem, certo))
    erro('anos de grades diferentes: o fecha para', lambda: calado(FM.fecha, [a, monta([1991], conf, grade2)], ENTRADA, MAPAS, nova()), 'grade', '1990', '1991')
    mista = grava_grade(grava_grade(nova(), SERIE[:1]), SERIE[1:], chave='k2')
    erro('meses de grades diferentes no mesmo trabalho: para antes de ler', lambda: monta([1990], conf, mista), 'grade')

    # retomada
    f, pasta = Fonte(cai=date(1991, 1, 9)), nova()
    try:
        monta(ANOS, conf, grade, f, pasta=pasta)
        confere('a leitura que cai sobe como erro que se repete', False)
    except OSError:
        pass
    f.cai, f.lidos = None, []
    monta(ANOS, conf, grade, f, pasta=pasta)
    z = nova()
    calado(FM.fecha, [pasta], ENTRADA, MAPAS, z)
    confere('retomada: o ano pronto não é lido de novo, e a saída é a mesma', {d.year for _q, d in f.lidos} == {1991} and bytes_de(z) == bytes_de(x), {d.year for _q, d in f.lidos})

    # valor impossível em dois meses: os dois aparecem, e o ano não fica pronto
    def quente(g):
        g['ts'][0, 0] = 90.0
    f, pasta = Fonte({('água', date(1990, 11, 2)): quente, ('água', date(1990, 12, 4)): quente}), nova()
    erro('valor impossível: todos os meses do ano são conferidos antes de parar', lambda: monta([1990], conf, grade, f, pasta=pasta), '1990-11', '1990-12', 'temperatura da superfície')
    confere('e o ano não fica pronto', PG._ultima(pasta, 'M3 ano 1990') is None)


def _muda_o_sha(img):
    s, outra = FM.sha_da_imagem(img), copy.deepcopy(img)
    nome = next(iter(outra.bandas))
    outra.bandas[nome][1].data[0, 0] += 1
    prop = copy.deepcopy(img)
    prop.props['aviso_u2'] = 'x'
    return len({s, FM.sha_da_imagem(outra), FM.sha_da_imagem(prop)}) == 3 and FM.sha_da_imagem(copy.deepcopy(img)) == s


# ------------------------------------------------------------------------------------------------ mapas e R2A
def t_mapas():
    chamadas = []

    def leitor(sem_aridez=()):
        def pr_eto(ano):
            chamadas.append(ano)
            p, e = cheio(1200.0), cheio(1000.0)
            for q in sem_aridez:
                p[q] = e[q] = np.nan
            return p, e
        return types.SimpleNamespace(textura=lambda la, lo: (np.full(len(la), 40.0), np.full(len(la), 30.0)), pr_eto_do_ano=pr_eto, fator=lambda m: cheio(1.0),
                                     ssro_mes=lambda a, m: cheio(10.0 + m))
    rp = REGRAS['pixel']
    n, o, p = float(rp['origem_norte']), float(rp['origem_oeste']), float(rp['passo'])
    bacias = [('A', {'type': 'Polygon', 'coordinates': [[[o, n], [o + p, n], [o + p, n - p], [o, n - p], [o, n]]]})]
    das_bacias = {'bacias': bacias, 'região': {'A': 'amazon'}, 'd11': {}, 'vazão': {}}
    velho = AS.testar_r2a
    try:
        AS.testar_r2a = lambda series: {'entra': False, 'a': 0.4, 'b': 0.1, 'na_borda_da_busca': False, 'linhas': [{'região': series[0]['região'], 'passa': False}]}
        pasta = nova()
        m = calado(FM.mapas, ENTRADA, leitor(), das_bacias, pasta)
        confere('a metade de ajuste do R2A vai para a parte B', m['bacias_de_ajuste'] == ['A'], m['bacias_de_ajuste'])
        confere('R2A que não passa: fica o R2', m['r2a'] is None and m['porosidade'].shape == FORMA and np.isnan(m['porosidade'][~MASCARA]).all())
        confere('o teste do R2A sai em tabela', le(pasta, 'R2A.csv')[0]['região'] == 'amazon' and le(pasta, 'R2A.csv')[0]['entra'] == 'False', le(pasta, 'R2A.csv'))
        k = len(chamadas)
        calado(FM.mapas, ENTRADA, leitor(), das_bacias, pasta)
        confere('retomada: a aridez não é lida de novo', k == 30 == len(chamadas), (k, len(chamadas)))
        AS.testar_r2a = lambda series: {'entra': True, 'a': 0.4, 'b': 0.1, 'na_borda_da_busca': False, 'linhas': [{'região': 'amazon', 'passa': True}]}
        m = calado(FM.mapas, ENTRADA, leitor([(1, 2)]), das_bacias, nova())
        confere('R2A que passa: entra; a falta fora da máscara não importa', m['r2a'] == (0.4, 0.1) and m['aridez'][0, 0] == 1.2, m)
        erro('R2A que passa, com pixel da máscara sem aridez: para e pede a decisão', lambda: calado(FM.mapas, ENTRADA, leitor([(0, 1)]), das_bacias, nova()), '1 pixel', 'decisão do responsável')
        conf, grade = nova(), grava_grade(nova())
        FM.junta_brd1([brd1(ANOS)], conf, ENTRADA)
        confere('a montagem roda com o R2A, mesmo com o pixel sem aridez fora da máscara', PG._ultima(monta([1991], conf, grade, mapas=m), 'M3 ano 1991') is not None)
    finally:
        AS.testar_r2a = velho


# ------------------------------------------------------------------------------------------------ as etapas na fila, com os pacotes cifrados
def t_etapas():
    FF, F = FM.FF, FM.F
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'
    velhos = FM.ANOS, FM.GM.MESES, FM.MA.mascara_do_brasil, FM.das_bacias, FM.mapas, FM._fonte, FF.confere_malhas, FF._baixa_bloco, os.environ.get('GITHUB_RUN_ID'), J.meses, FM.bacias_da_parte_b
    pecas, pedidas = nova(), []
    p = {'pode': 'x', 'fase_1_aprovada': 'x', 'codigo_sha256': PG.codigo_sha(), 'final_da_rodada': '123', 'blocos_da_grade': 2, 'trabalhos': 2, 'sab_v1_da_comparação': 'banco'}

    def guarda(origem, *nome):
        os.makedirs(os.path.dirname(os.path.join(pecas, *nome)), exist_ok=True)
        F.cifra(origem, os.path.join(pecas, *nome))

    def baixa(i, pasta):
        pedidas.append((os.environ['GITHUB_RUN_ID'], i))
        cam = os.path.join(tempfile.mkdtemp(dir=pasta), 'bloco.tar.enc')
        F.cifra(grava_grade(nova(), FM.GM.partes_dos_meses(SERIE, 2)[i]), cam)
        return cam
    try:
        FM.ANOS, FM.GM.MESES, J.meses = (1990, 1991), tuple(SERIE), lambda: SERIE
        FM.MA.mascara_do_brasil = lambda malha, regras: (MASCARA, {})
        FM.das_bacias, FM.mapas, FM._fonte = (lambda: None), (lambda *a: MAPAS), (lambda regras, como: Fonte())
        FF.confere_malhas, FF._baixa_bloco, FM.bacias_da_parte_b = (lambda m: None), baixa, uma_bacia
        decide, quadro = nova(), grava_quadro(nova(), CONTAS)
        calado(PG.parte, decide, FM.BR.ENTRADA_DOS_ANOS, 'k', lambda: {'chave': 'k', 'pixels': [], 'altitude': cheio(500.0), 'região': REGIAO, 'regras': REGRAS})
        guarda(decide, 'final-decide-0', 'decide.tar.enc')
        guarda(quadro, 'final-cifrado-fecha-0', FF.PACOTE_FINAL)
        nomes, pastas = {}, {}

        def roda(etapa, ks, p=p, pasta=None):
            aqui = nova()                                                      # cada trabalho recebe a sua cópia das peças
            for k in ks:
                minhas, saida, pastas[etapa] = nova(), nova(), pasta or os.path.join(nova(), 'pasta')
                shutil.copytree(pecas, minhas, dirs_exist_ok=True)
                calado(FM._roda, etapa, p, pastas[etapa], 2, 'malhas', minhas, saida, k)
                nomes[etapa] = sorted(os.listdir(saida))
                shutil.copytree(saida, os.path.join(aqui, f'{etapa}-{k or 0}'))
            shutil.copytree(aqui, pecas, dirs_exist_ok=True)

        def no_pacote(pasta):
            """O que o pacote cifrado do LOG e das tabelas (v2-cifrado-…) leva, aberto."""
            saida, d = nova(), nova()
            FF.fecha_o_pacote(pasta, saida, os.path.join(quadro, 'DECISOES.json'))
            F.abre(os.path.join(saida, FF.PACOTE_FINAL), d)
            return d
        roda('preparo', (None,), dict(p, final_da_rodada='122'))
        roda('preparo', (None,), pasta=pastas['preparo'])
        confere('a rodada final entra na entrada dos anos, e a entrada de outra não é aproveitada', PG.carrega(pastas['preparo'], 'M0 entrada')[0]['final_da_rodada'] == '123')
        for etapa, ks in (('brd1', (0, 1)), ('montagem', (1, 0)), ('fecha', (None,))):
            roda(etapa, ks)
        fim = pastas['fecha']
        confere('as quatro etapas, da rodada final à tabela da comparação', len(le(fim, 'COMPARACAO_A.csv')) > 100 and len(le(fim, 'IMAGENS_SHA256.csv')) == 3, os.listdir(fim))
        confere('a parte B sai junto: 2 variáveis × 3 períodos, sem unidade com o mínimo em 3 meses', [k['com o mínimo, decidem'] for k in le(fim, 'UNIDADES_B.csv')] == ['0'] * 6
                and {k['classe'] for k in le(fim, 'COMPARACAO_B.csv')} <= {'sem dado', ''}, le(fim, 'UNIDADES_B.csv'))
        confere('de cada etapa sai um pacote cifrado, nada solto', nomes == {'preparo': ['preparo.tar.enc'], 'brd1': ['brd1.tar.enc'], 'montagem': ['montagem.tar.enc'], 'fecha': ['fecha.tar.enc']}, nomes)
        confere('os blocos da grade vêm da rodada final do pedido', sorted(pedidas) == [('123', 0), ('123', 1)], pedidas)
        erro('falta o pacote de um trabalho: para', lambda: calado(FM._roda, 'fecha', p, nova(), 1, 'm', decide_so(pecas), nova()), 'montagem.tar.enc')
        d = no_pacote(fim)
        confere('a conferência da BRD-1 e a lista das diferenças vão no pacote cifrado do fecha', len(le(d, BRD1[0])) > 0 and le(d, BRD1[1]) == [], os.listdir(d))

        def mais_um(g):
            g['pr'][0, 1] += 1.0
        FM._fonte = lambda regras, como: Fonte({('autor', date(1990, 11, 3)): mais_um})
        roda('brd1', (0, 1))
        erro('BRD-1 com diferença: a montagem para', lambda: roda('montagem', (1,)), 'BRD-1: 1 valores')
        confere('e a lista das diferenças vai no pacote cifrado', [v['dia'] for v in le(no_pacote(pastas['montagem']), BRD1[1])] == ['1990-11-03'])
    finally:
        (FM.ANOS, FM.GM.MESES, FM.MA.mascara_do_brasil, FM.das_bacias, FM.mapas, FM._fonte, FF.confere_malhas, FF._baixa_bloco, run, J.meses, FM.bacias_da_parte_b) = velhos
        os.environ.pop('GITHUB_RUN_ID', None)
        if run is not None:
            os.environ['GITHUB_RUN_ID'] = run


def uma_bacia():
    n, o, p = (float(REGRAS['pixel'][k]) for k in ('origem_norte', 'origem_oeste', 'passo'))
    cam = os.path.join(nova(), 'bacias.csv')
    with open(cam, 'w', encoding='utf-8') as f:
        f.write(f'gauge_id,gauge_lat,gauge_lon\nA,{n - p / 2},{o + p / 2}\n')
    return [('A', {'type': 'Polygon', 'coordinates': [[[o, n], [o + p, n], [o + p, n - p], [o, n - p], [o, n]]]})], cam


def t_solo():
    """Um mês de 2015: a umidade do solo de cada dia nas células, com a fonte do SMAP de mentira."""
    class Acc:
        def junta(self, *a):
            pass
    bandas = {f'{b}_201503{d:02d}': None for b in C.BANDAS for d in (30, 31)}
    velho, img = FM.D.decodificar, types.SimpleNamespace(id='x', props={}, bandas=bandas)
    try:
        FM.D.decodificar = lambda i: types.SimpleNamespace(bandas={n: (None, types.SimpleNamespace(data=cheio(0.25))) for n in i.bandas})
        idx = np.array([[0, 1, 2, 3, 4, -1, -1, -1, -1]])
        _t, solo = FM._compara(img, Fonte().v1, ENTRADA, Acc(), lambda d: {k: cheio(0.2) for k in ('smap3', 'smap4', 'era5')} if d >= date(2015, 3, 31) else None, idx)
    finally:
        FM.D.decodificar = velho
    e, dest = dict(ENTRADA, série=SERIE), nova()
    dias = range(date(1990, 11, 1).toordinal(), date(1991, 1, 31).toordinal() + 1)
    cel = [{'id': i, 'lat': 5.0 - i, 'lon': -60.0, 'região': 'Norte', 'clima': 'úmido'} for i in range(12)]
    velhos = FM.MB.celulas, FM.MB.INICIO_SMAP, FM.MB.FIM_SMAP, FM.bacias_da_parte_b, FM.MB.MINIMO, C.MEDIDAS_B, J.meses
    conf, grade = nova(), grava_grade(nova())
    FM.junta_brd1([brd1(ANOS)], conf, ENTRADA)
    try:
        FM.MB.celulas = lambda mascara, regras, caminho='': (cel, np.tile(np.arange(5), (12, 1)))
        FM.MB.INICIO_SMAP, FM.MB.FIM_SMAP, FM.bacias_da_parte_b = date.fromordinal(dias[0]), date.fromordinal(dias[-1]), uma_bacia
        FM.MB.MINIMO = {**FM.MB.MINIMO, 'umidade volumétrica do solo 0–5 cm': 90}
        C.MEDIDAS_B = {**C.MEDIDAS_B, 'umidade volumétrica do solo 0–5 cm': ('|viés| (unidade)', ('1990–1991',), 'm³/m³')}
        f = Fonte()
        f.solo = lambda d: {k: cheio(0.25) for k in ('smap3', 'smap4', 'era5')}
        calado(FM.fecha, [monta(ANOS, conf, grade, fonte=f)], e, MAPAS, dest)
        FM.parte_b(e, MAPAS, dest)
        with np.load(os.path.join(dest, FM.SOLO_B)) as z:
            confere('solo no fecha: todos os dias, na ordem, com as 12 células', z['dias'].tolist() == list(dias) and z['umidade'].shape == (92, 12, 5) and (z['umidade'][:, :, 2] == 2500).all())
        x = next(k for k in le(dest, 'COMPARACAO_B.csv') if (k['variável'][:8], k['análise'], k['recorte']) == ('umidade ', 'decide', 'Brasil'))
        confere('e na COMPARACAO_B, com o viés do V1', abs(float(x['valor_v1']) - 0.05) < 1e-6 and x['n'] == '12', x)
        with np.load(os.path.join(dest, FM.SOLO_B)) as z:
            u = {k: z[k] for k in z.files}
        erro('falta um dia do solo: para', lambda: FM.confere_dias_do_solo(u['dias'][1:]), 'faltam dias')
        FM.confere_dias_do_solo(u['dias'])
    finally:
        FM.MB.celulas, FM.MB.INICIO_SMAP, FM.MB.FIM_SMAP, FM.bacias_da_parte_b, FM.MB.MINIMO, C.MEDIDAS_B, J.meses = velhos
    confere('solo: só desde 31/03/2015, V1, V2 e as três medidas, em 0,0001', {k: v.tolist() for k, v in solo.items()} == {date(2015, 3, 31).toordinal(): [[3000, 2500, 2000, 2000, 2000]]}, solo)


def decide_so(pecas):
    d = nova()
    for n in ('preparo-0', 'brd1-0', 'brd1-1', 'montagem-0'):
        shutil.copytree(os.path.join(pecas, n), os.path.join(d, n))
    return d


# ------------------------------------------------------------------------------------------------ leitura do SAB_V1 e a trava
def t_leitor():
    with open(os.path.join(AQUI, '..', '..', 'sab_pedido.py'), encoding='utf-8') as f:
        nomes = {x.targets[0].id: ast.literal_eval(x.value) for x in ast.parse(f.read()).body
                 if isinstance(x, ast.Assign) and getattr(x.targets[0], 'id', '') in ('BANDAS_SAB', 'BANDAS_ANTIGAS')}
    confere('as 16 bandas do SAB_V1, cada uma com o nome curto dela', sorted(FM.NO_SAB_V1.values()) == sorted(nomes['BANDAS_SAB']) and tuple(FM.NO_SAB_V1) == C.BANDAS)
    with open(FM.__file__, encoding='utf-8') as f:
        texto = f.read()
    confere('o programa não chama nada que grave no Earth Engine', not any(t in texto for t in ('gravar_mes', 'copiar_bk2', 'enviar_gcs', 'startIngestion', 'Export.', 'copyAsset', 'createAsset', 'TRAVA_LIGADA')))
    confere('a trava do gravador continua ligada', GV.TRAVA_LIGADA is True)


def t_arquivos_da_fila():
    raiz, textos = os.path.join(AQUI, '..', '..'), []
    for n in ('fila_montagem_v2.yml', 'fila_montagem_etapa.yml'):                         # o rascunho ou, depois de ligado, o da fila
        cams = [os.path.join(raiz, *d, n) for d in (('.github', 'workflows'), ('registro', 'rascunhos_rodada_final'))]
        with open(next(c for c in cams if os.path.exists(c)), encoding='utf-8') as f:
            textos.append(f.read())
    fluxo, etapa = textos
    bloco = '    secrets:\n      SENHA_CAMADAS: ${{ secrets.SENHA_CAMADAS }}\n      EE_CREDENCIAL: ${{ secrets.EE_CREDENCIAL }}\n'
    confere('os segredos escritos em cada etapa, sem âncora', fluxo.count(bloco) == 4 == fluxo.count('uses: ./.github') and ': &' not in fluxo and ': *' not in fluxo)
    antes = etapa[:etapa.index('pattern: v2-brd1-*')].rsplit('if: ', 1)[1].split('\n')[0]
    confere('a montagem e o fecha recebem a BRD-1', antes == "inputs.etapa == 'montagem' || inputs.etapa == 'fecha'", antes)


for t in (t_quadro, t_pedido, t_brd1, t_montagem, t_mapas, t_etapas, t_solo, t_leitor, t_arquivos_da_fila):
    try:
        t()
    except Exception as ex:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        confere(t.__name__, False, repr(ex))
for d in PASTAS:
    shutil.rmtree(d, ignore_errors=True)
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
