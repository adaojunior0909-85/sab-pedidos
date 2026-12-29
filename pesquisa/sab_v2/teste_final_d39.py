"""Dados inventados: a rodada final num arquivo novo (final_d39.py), que nenhum módulo da conta importa.
Rodar: python3 -B pesquisa/sab_v2/teste_final_d39.py"""
import copy, importlib.util, os, shutil, sys, types
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_c = os.path.join(AQUI, 'teste_fila_p7_d39.py')                         # os ajudantes e a cena inventada, sem rodar os testes dele
TF_ = types.ModuleType('TF_'); TF_.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_cifra,')[0], _c, 'exec'), TF_.__dict__)
T, F, PL, PG, confere, nova, para_com = TF_.T, TF_.F, TF_.PL, TF_.PG, TF_.confere, TF_.nova, TF_.para_com
import final_d39 as FD


def fila(leitura, extras, regras, ondas):
    """As ondas como no GitHub: cada trabalho numa pasta nova, só com os pacotes cifrados das ondas anteriores. Devolve os pacotes."""
    rodar = lambda e, pasta: T.rodar(leitura, e, regras, pasta)[0]
    pacotes = []
    for onda in ondas:
        novos = []
        for trab in onda:
            trazidas = [nova() for _ in pacotes]
            for arq, d in zip(pacotes, trazidas):
                F.abre(arq, d)
            pasta = nova()
            ja = F.um_trabalho(rodar, extras, pasta, trazidas, trab['parcelas'])
            sai = os.path.join(nova(), 'sai')
            F.empacota(pasta, sai, ja)
            arq = os.path.join(nova(), 'p7.tar.enc')
            F.cifra(sai, arq)
            novos.append(arq)
        pacotes += novos
    return pacotes


def abertos(pacotes):
    out = [nova() for _ in pacotes]
    for arq, d in zip(pacotes, out):
        F.abre(arq, d)
    return out


def p7(pasta):
    return {x['parte']: (x['chave'], x['sha256']) for x in F.RO._partes(pasta) if x['parte'].startswith('P7 ')}


def t_final():
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'
    leitura, extras, regras = TF_.cena()
    visto = []
    PG.GM.base = lambda *x: ('m', {}, 'r', 'a')                        # o quadro de mentira: guarda os erros que a P12 recebe
    PG.QF.rodar = lambda *x: (visto.append(x[2]), {'linhas': []})[1]
    com_quadro = dict(extras, quadro={'fonte': 'f', 'malha': 'x.zip'})
    certo, _ = T.rodar(leitura, com_quadro, regras, nova())
    nd = len(set(PG.carrega(TF_.pastas[-1], 'P1-P6')['etapas']['dobras']['grupo'].values()))
    ondas = TF_.t_trabalhos(regras, nd)
    pacotes = fila(leitura, extras, regras, ondas)
    nomes = FD.esperadas(ondas)
    rodar = lambda e, pasta: T.rodar(leitura, e, regras, pasta)[0]

    fim = nova()
    r = FD.rodar_final(rodar, com_quadro, fim, abertos(pacotes), nomes)
    confere(not r['paradas'] and repr(r['quadros']) == repr(certo['quadros']) and r['escolhidos'] == certo['escolhidos'],
            'o arquivo novo dá o mesmo quadro e a mesma escolha da rodada inteira', r['paradas'])
    a, b = visto[0], visto[-1]
    confere(len(visto) == 2 and set(a) == set(b) and all(set(a[m][v][n]) == set(b[m][v][n]) and len(a[m][v][n]) > 0
            and all(np.array_equal(a[m][v][n][s][1], b[m][v][n][s][1]) for s in a[m][v][n]) for m in a for v in a[m] for n in a[m][v]),
            'o quadro final recebe os mesmos erros, tirados dos pedaços da fila')
    da_fila = {}
    for d in abertos(pacotes):
        da_fila.update(p7(d))
    depois = p7(fim)
    confere(set(nomes) <= set(da_fila) and all(depois[n] == da_fila[n] for n in da_fila), 'nenhum pedaço da fila é refeito nem trocado')
    novas = sorted(set(depois) - set(da_fila))
    confere(all(f'{n} 1 de {nd}' in da_fila for n in novas), 'na P7, a rodada final só grava juntas de pedaços', novas)

    falta = nova()                                                      # sem o pacote do último trabalho: para antes de qualquer conta
    cortados = abertos(pacotes[:-1])
    para_com(ValueError, lambda: FD.rodar_final(rodar, com_quadro, falta, cortados, nomes), 'com um pacote faltando, para com ValueError')
    tinha = {}
    for d in cortados:
        tinha.update(p7(d))
    confere(p7(falta) == tinha and len(visto) == 2, 'e nada da P7 em diante é calculado', sorted(set(p7(falta)) - set(tinha)))


def t_outra_conta():
    """Pedaços de outra conta (a marca dos dados com outra chave): para, em vez de refazer a P7 calado."""
    de_fora = nova()
    PG.parte(de_fora, PG.MARCA_DOS_DADOS, PG.chave('conta antiga'), lambda: 'marca')
    PG.parte(de_fora, 'P7 x', PG.chave('p', 1), lambda: 1)
    anota = os.path.join(nova(), 'chamadas')                       # [29/12/2026] em arquivo: a 1ª passada roda noutro processo

    def rodar(extras, pasta):
        with open(anota, 'a', encoding='utf-8') as f:
            f.write(f"{extras.get('até')}\n")
        PG.parte(pasta, PG.MARCA_DOS_DADOS, PG.chave('conta de hoje'), lambda: 'marca')
        return {'parou_em': 'normais', 'paradas': ['até as normais']}
    para_com(ValueError, lambda: FD.rodar_final(rodar, {}, nova(), [de_fora], ['P7 x']), 'pedaços feitos com outra conta: para com ValueError')
    with open(anota, encoding='utf-8') as f:
        chamadas = f.read().split()
    confere(chamadas == ['normais'], 'e nada da P7 em diante é calculado', chamadas)


def t_conta():
    conta = PG.arquivos_da_conta()
    confere('final_d39.py' not in conta and 'final_d39.py' in PG.arquivos_do_codigo(),
            'nenhum módulo da conta importa o arquivo novo: camadas, pedaços e banco continuam valendo; o pedido da rodada final leva o SHA novo')


t_outra_conta()
t_final()
t_conta()
for x in TF_.pastas:
    shutil.rmtree(x, ignore_errors=True)
print('TODOS OS TESTES PASSARAM' if not TF_.falhas else f'{TF_.falhas} FALHA(S)')
sys.exit(1 if TF_.falhas else 0)
