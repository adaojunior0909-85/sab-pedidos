"""Dados inventados: estações com dias de antes de 1961 e de 1950 (nº 505: a validação cruzada parou porque o banco das covariáveis começava em
1961). O banco passa a começar em 1950, como o ERA5-Land; antes de 1950 fica sem covariável, como no leitor_covariaveis_d39.ler.
Rodar: python3 -B pesquisa/sab_v2/teste_banco_anos_antigos_d39.py"""
import contextlib
import copy
import io
import os
import shutil
import sys
import tempfile
import types
from datetime import date, datetime, timedelta, timezone

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_c = os.path.join(AQUI, 'teste_fila_p7_d39.py')                         # os ajudantes e a cena inventada, sem rodar os testes dele
TF_ = types.ModuleType('TF_')
TF_.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_cifra,')[0], _c, 'exec'), TF_.__dict__)
T, F, PL, PG, confere, nova = TF_.T, TF_.F, TF_.PL, TF_.PG, TF_.confere, TF_.nova
import banco_covariaveis_d39 as B                                        # noqa: E402
import final_d39 as FD                                                   # noqa: E402
import leitor_covariaveis_d39 as LC                                      # noqa: E402
import teste_leitor_covariaveis_d39 as TL                                # noqa: E402

P = 'precipitação'
RAIO = 6371.0
mudo = lambda: contextlib.redirect_stdout(io.StringIO())                 # noqa: E731


def antes_de_1950(desde):
    """O Earth Engine de mentira sem nenhuma imagem antes de 1950, como o ERA5-Land de verdade."""
    dias = [desde + timedelta(days=i) for i in range((date(1950, 1, 1) - desde).days)]
    meia = {datetime(d.year, d.month, d.day, tzinfo=timezone.utc) for d in dias}
    horas = {m + timedelta(hours=h) for m in meia for h in range(24)}
    return TL.EE(faltam={LC.ERA5_DIARIO: meia, LC.ERA5_HORARIO: horas, LC.CHIRPS: meia})


def banco(quais, anos, ultima, desde=date(1944, 12, 1)):
    pasta = nova()
    with mudo():
        B.le_anos(quais, anos, LC.FonteEE(antes_de_1950(desde)), ultima, RAIO, pasta)
    return pasta


def t_igual_ao_ler():
    est = [('A', -10.02, -50.03), ('B', -12.37, -48.81), ('C', -15.0, -47.0)]
    quais = {P: [(B.nome(a, b), a, b) for _e, a, b in est], 'temperatura máxima do ar': [(B.nome(a, b), a, b) for _e, a, b in est]}
    dias = np.array([date(*d).toordinal() for d in ((1945, 3, 1), (1949, 12, 31), (1950, 1, 1), (1950, 1, 2), (1960, 7, 9), (1981, 5, 5))], np.int32)
    pedidos = {v: {'A': dias, 'B': dias[:2], 'C': dias[2:]} for v in quais}
    ultima = date(2010, 12, 31)
    pasta = banco(quais, [1950, 1960, 1981], ultima)
    with mudo():
        certo, rc = LC.ler(est, pedidos, LC.FonteEE(antes_de_1950(date(1944, 12, 1))), ultima, RAIO)
    try:
        with mudo():
            veio, rv = B.Banco(pasta).ler(est, pedidos, ultima, RAIO)
    except ValueError as e:
        confere(False, 'o banco atende os dias de antes de 1961', e)
        return
    confere({v: {p: list(s) for p, s in x.items()} for v, x in certo.items()} == {v: {p: list(s) for p, s in x.items()} for v, x in veio.items()},
            'as mesmas variáveis, produtos e estações')
    pares = [(certo[v][p][e], veio[v][p][e]) for v in certo for p in certo[v] for e in certo[v][p]]
    confere(all(np.array_equal(a.dia, b.dia) and np.allclose(a.valor, b.valor, rtol=0, atol=1e-9, equal_nan=True) for a, b in pares),
            'os mesmos dias, valores e vazios que o ler', [(a.valor, b.valor) for a, b in pares][:2])
    confere(rc['dias_sem_produto'] == rv['dias_sem_produto'] and rc['dias_sem_produto'], 'os mesmos dias sem produto',
            (rc['dias_sem_produto'], rv['dias_sem_produto']))
    s = veio['temperatura máxima do ar']['ERA5-Land']['A']
    confere(np.isnan(s.valor[:2]).all() and (~np.isnan(s.valor[3:])).all(), 'antes de 1950, sem covariável; de 02/01/1950 em diante, com', s.valor)


def t_pedido_e_conferencia():
    base = {'pode': 't', 'codigo_sha256': PG.codigo_sha(), 'continua_da_rodada': '7'}
    try:
        veio = B.confere_pedido(dict(base, blocos=[[1950, 1955], [1956, 1960]]))
    except ValueError as e:
        veio = str(e)
    confere(veio == [[1950, 1955], [1956, 1960]], 'o pedido aceita 1950 a 1960', veio)
    TF_.para_com(ValueError, lambda: B.confere_pedido(dict(base, blocos=[[1949, 1960]])), 'antes de 1950, o pedido é recusado')
    quais = {P: [(B.nome(-10.0, -50.0), -10.0, -50.0)]}
    ultima = date(1952, 12, 31)
    sem_1950 = banco(quais, [1951, 1952], ultima)
    TF_.para_com(ValueError, lambda: B.confere_banco(sem_1950, quais, None, ultima, RAIO), 'banco sem 1950: para antes das horas de leitura')
    inteiro = banco(quais, [1950, 1951, 1952], ultima)
    try:
        r = B.confere_banco(inteiro, quais, None, ultima, RAIO)
    except ValueError as e:
        r = str(e)
    confere(r is None, 'com 1950 em diante, passa', r)


def desloca(leitura, delta):
    """A mesma leitura inventada com todos os dias `delta` dias antes."""
    out = dict(leitura)
    for nome in ('séries', 'vento', 'janela_das_automáticas'):
        x = leitura.get(nome)
        if x:
            out[nome] = {k: type(s)(s.dia - delta, *list(s)[1:]) for k, s in x.items()}
    return out


def t_programa_inteiro():
    """A cena da fila levada para 1949-1951: a rodada inteira, e a mesma conta nos trabalhos da fila e na rodada final."""
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'
    leitura, extras, regras = TF_.cena()
    d0 = min(int(s.dia[0]) for s in leitura['séries'].values())
    leitura = desloca(leitura, d0 - date(1949, 11, 1).toordinal())      # 1950 inteiro: sem um ano cheio, a série é curta (CT-1)
    dias = [int(x) for s in leitura['séries'].values() for x in (s.dia[0], s.dia[-1])]
    primeiro, ultimo = date.fromordinal(min(dias)), date.fromordinal(max(dias))
    confere(primeiro.year == 1949 and ultimo.year >= 1950, 'a cena vai de antes a depois de 1950', (primeiro, ultimo))
    kr = next(c for c in regras['concorrentes'] if c['nome'] == 'krigagem')
    kr['candidatos'] = [dict(kr['candidatos'][0], covariáveis=('altitude', 'ERA5-Land')), kr['candidatos'][0]]
    an = next(c for c in regras['concorrentes'] if c['nome'] == 'anomalia')
    an['candidatos'] = TF_.AN.candidatos(regras, P)[:1] * 2 if hasattr(TF_, 'AN') else an['candidatos']
    extras = {k: v for k, v in extras.items() if k != 'covariaveis_estacao'}
    pontos = sorted({(float(c['latitude']), float(c['longitude'])) for c in leitura['cadastro']})
    quais = {P: [(B.nome(a, b), a, b) for a, b in pontos]}
    pasta_banco = banco(quais, list(range(1950, ultimo.year + 1)), date(2025, 12, 31), primeiro - timedelta(days=2))
    PG.GM.base = lambda *x: ('m', {}, 'r', 'a')                          # o quadro de mentira: guarda os erros que a P12 recebe
    visto = []
    PG.QF.rodar = lambda *x: (visto.append(x[2]), {'linhas': []})[1]
    com_quadro = dict(extras, quadro={'fonte': 'f', 'malha': 'x.zip'})

    pelo_ler = dict(com_quadro, fonte_covariaveis=LC.FonteEE(antes_de_1950(primeiro - timedelta(days=2))))
    pelo_banco = dict(com_quadro, fonte_covariaveis=B.Banco(pasta_banco),   # o banco só serve às estações; os pixels vêm à parte
                      fonte_pixels=LC.FonteEE(antes_de_1950(primeiro - timedelta(days=2))))
    pasta_ler, pasta_bco = nova(), nova()
    certo, _ = T.rodar(leitura, pelo_ler, regras, pasta_ler)
    veio, _ = T.rodar(leitura, pelo_banco, regras, pasta_bco)
    confere(not certo['paradas'] and P in certo['quadros'], 'pelo ler, a rodada inteira termina', certo['paradas'])
    confere(not veio['paradas'] and repr(veio['quadros']) == repr(certo['quadros']) and veio['escolhidos'] == certo['escolhidos'],
            'pelo banco, o mesmo quadro e a mesma escolha, com dias de antes de 1950', veio['paradas'])
    if veio['paradas'] or certo['paradas']:
        return
    a, b = visto[-2], visto[-1]
    confere(set(a) == set(b) and all(np.array_equal(a[m][v][n][s][0], b[m][v][n][s][0])
            and np.allclose(a[m][v][n][s][1], b[m][v][n][s][1], rtol=0, atol=1e-9) for m in a for v in a[m] for n in a[m][v]
            for s in a[m][v][n]), 'os mesmos erros por estação e dia')

    nd = len(set(PG.carrega(pasta_bco, 'P1-P6')['etapas']['dobras']['grupo'].values()))
    ondas = TF_.t_trabalhos(regras, nd)
    rodar = lambda e, pasta: T.rodar(leitura, e, regras, pasta)[0]       # noqa: E731
    pacotes = []
    for onda in ondas:                                                   # como no GitHub: cada trabalho numa pasta nova
        novos = []
        for trab in onda:
            trazidas = [nova() for _ in pacotes]
            for arq, d in zip(pacotes, trazidas):
                F.abre(arq, d)
            pasta = nova()
            ja = F.um_trabalho(rodar, pelo_banco, pasta, trazidas, trab['parcelas'])
            sai = os.path.join(nova(), 'sai')
            F.empacota(pasta, sai, ja)
            arq = os.path.join(nova(), 'p7.tar.enc')
            F.cifra(sai, arq)
            novos.append(arq)
        pacotes += novos
    abertos = [nova() for _ in pacotes]
    for arq, d in zip(pacotes, abertos):
        F.abre(arq, d)
    r = FD.rodar_final(rodar, pelo_banco, nova(), abertos, FD.esperadas(ondas))
    confere(not r['paradas'] and repr(r['quadros']) == repr(certo['quadros']) and r['escolhidos'] == certo['escolhidos'],
            'nos pedaços da fila e na rodada final, o mesmo quadro e a mesma escolha', r['paradas'])


for t in (t_igual_ao_ler, t_pedido_e_conferencia, t_programa_inteiro):
    t()
for x in TF_.pastas:
    shutil.rmtree(x, ignore_errors=True)
print('TODOS OS TESTES PASSARAM' if not TF_.falhas else f'{TF_.falhas} FALHA(S)')
sys.exit(1 if TF_.falhas else 0)
