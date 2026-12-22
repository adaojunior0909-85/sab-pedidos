# [22/12/2026] Teste sintético da comparação do satélite na precipitação (MS-1), escrito ANTES do código (regra 5).
# Autorização: "pode" do responsável de 22/12/2026 14:17:25 UTC, item (E) ("comparar o satélite com o melhor concorrente
# sem satélite (HF-1 e IN-8, D39 l.601-602) no limites_d39.py e no que herda dele"), e a decisão MS-1 (15:30:17 UTC,
# nota datada no fim do PROTOCOLO_D39). SEM Earth Engine, sem rede, sem dado real. O teste_limites_d39.py fica intacto.
#
# Casos à mão: 10 estações, uma por bloco de 2°; o erro de cada método é constante em cada estação (salvo onde o caso
# diz), logo o RMSE é o módulo do erro, a diferença é igual em todas e todo sorteio dá a mesma mediana:
# IC = a diferença; p = 2 × (0 + 1) / (200 + 1) = P; família de 3 → p_holm = 3 × P.
#
# Rodar: python3 pesquisa/sab_v2/teste_satelite_ms1_d39.py  (sai 0 só se todos passarem)
import copy
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402,F401
import cv_volume_d39 as CV                                                            # noqa: E402
import decidir_volume_d39 as V                                                        # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import numpy as np                                                                    # noqa: E402
import teste_limites_d39 as TL                                                        # noqa: E402

PREC, TN = 'precipitação', 'temperatura mínima do ar'
P = 2.0 / 201.0
ESTACOES = [f'E{i:03d}' for i in range(10)]
JAN = [date(2001, 1, d) for d in range(1, 6)]
FEV = [date(2001, 2, d) for d in range(1, 6)]
REGRAS = copy.deepcopy(TL.REGRAS)
REGRAS['decisão']['sorteios'] = 200
REGRAS['decisão']['satélite'] = {'variável': PREC, 'método': 'CHIRPS'}
REGRAS['concorrentes'] = [{'variável': PREC, 'nome': 'IDW2'}, {'variável': PREC, 'nome': 'ADW'},
                          {'variável': PREC, 'nome': 'CHIRPS'}]
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:600])


def linhas(erros, var=PREC, dias=JAN + FEV):
    """erros = {método: valor ou função(data) → valor ou None (sem o dia)}."""
    out = []
    for i, st in enumerate(ESTACOES):
        for m, e in erros.items():
            for d in dias:
                v = e(d) if callable(e) else e
                if v is None:
                    continue
                out.append({'variável': var, 'método': m, 'estação': st, 'latitude': -1.0 - 2 * i, 'longitude': -50.0,
                            'região': None, 'data': d, 'erro': float(v)})
    return out


def objetos(ls):
    por, cad = {}, {}
    for l in ls:
        por.setdefault((l['variável'], l['método']), {}).setdefault(l['estação'], []).append((l['data'].toordinal(), l['erro']))
        cad.setdefault(l['variável'], {})[l['estação']] = {'latitude': l['latitude'], 'longitude': l['longitude'],
                                                           'região': None}
    return [CV.Erros(v, m, cad[v], {st: tuple(np.array(c, t) for c, t in zip(zip(*sorted(x)), (np.int32, float)))
                                    for st, x in ests.items()}) for (v, m), ests in por.items()]


def por_nome(saida, var=PREC, leitura=False):
    return {x['concorrente']: x for x in saida if x['variável'] == var and bool(x.get('leitura')) == leitura}


def igual_nas_duas(nome, ls, marcados, regras=REGRAS):
    """A versão de volume tem de dar a mesma saída (repr) da versão em listas."""
    a = LIM.decidir(ls, regras, marcados=marcados)
    l0, m0, r0 = copy.deepcopy(ls), copy.deepcopy(marcados), copy.deepcopy(regras)
    b = V.decidir(objetos(ls), regras, marcados=marcados)
    confere(nome + ': volume = listas', repr(a) == repr(b), f'{a}\n x {b}')
    confere(nome + ': entrada intacta', ls == l0 and marcados == m0 and regras == r0)
    return a


def quase(x, y):
    return x is not None and abs(x - y) < 1e-9


def caso(nome, f):
    try:
        f()
    except Exception as e:                                                            # noqa: BLE001
        FALHAS.append(nome)
        print('ERRO:', nome, type(e).__name__, e)


def c_a():     # satélite melhor que o melhor sem satélite (ADW)
    s = igual_nas_duas('A', linhas({'referência': 3, 'ADW': 2, 'IDW2': 2.5, 'CHIRPS': 1}), [])
    f, l = por_nome(s), por_nome(s, leitura=True)
    confere('A família: os dois sem satélite e o satélite', sorted(f) == ['ADW', 'CHIRPS', 'IDW2'], f)
    x = f['CHIRPS']
    confere('A adversário ADW, diferença −1', x.get('adversário') == 'ADW' and quase(x['diferença'], -1), x)
    confere('A p e Holm na família de 3', quase(x['p'], P) and quase(x['p_holm'], 3 * P), x)
    confere('A satélite entra', x['veredito'] == 'troca', x)
    confere('A ADW contra a referência como hoje', quase(f['ADW']['diferença'], -1) and f['ADW']['veredito'] == 'troca', f)
    y = l.get('CHIRPS')
    confere('A leitura contra a referência', y is not None and y['adversário'] == 'referência' and quase(y['diferença'], -2)
            and y['p_holm'] is None and y['veredito'] == 'só leitura', y)


def c_b():     # satélite pior que o melhor sem satélite, mas melhor que a referência: não entra
    s = igual_nas_duas('B', linhas({'referência': 3, 'ADW': 2, 'IDW2': 2.5, 'CHIRPS': 2.5}), [])
    x = por_nome(s)['CHIRPS']
    confere('B não entra', x['veredito'] == 'sem troca' and quase(x['diferença'], 0.5), x)
    confere('B leitura melhor que a referência', quase(por_nome(s, leitura=True)['CHIRPS']['diferença'], -0.5))


def c_c():     # a referência é o melhor sem satélite (diferença 0 vence os que pioram)
    s = igual_nas_duas('C', linhas({'referência': 3, 'ADW': 3.5, 'IDW2': 4, 'CHIRPS': 1}), [])
    x = por_nome(s)['CHIRPS']
    confere('C adversário = referência', x['adversário'] == 'referência' and quase(x['diferença'], -2)
            and x['veredito'] == 'troca', x)


def c_d():     # empates: entre concorrentes, a ordem da lista (IDW2 antes de ADW); com a referência, a referência
    s = igual_nas_duas('D', linhas({'referência': 3, 'ADW': 2, 'IDW2': 2, 'CHIRPS': 1}), [])
    confere('D empate entre concorrentes: ordem da lista', por_nome(s)['CHIRPS']['adversário'] == 'IDW2', por_nome(s))
    s = igual_nas_duas("D'", linhas({'referência': 3, 'ADW': 3, 'IDW2': 3, 'CHIRPS': 1}), [])
    confere('D empate com a referência: a referência', por_nome(s)['CHIRPS']['adversário'] == 'referência')


def c_e():     # satélite sem nenhuma linha: entra na família com p = 1 e não entra
    s = igual_nas_duas('E', linhas({'referência': 3, 'ADW': 2, 'IDW2': 2.5}), [])
    f = por_nome(s)
    x = f.get('CHIRPS')
    confere('E linha do satélite com p = 1', x is not None and x['p'] == 1.0 and x['diferença'] is None
            and 'aviso' in x and x['veredito'] == 'sem troca', x)
    confere('E família de 3 (ADW × 3)', quase(f['ADW']['p_holm'], 3 * P), f['ADW'])
    confere('E sem linha de leitura com número', all(y['diferença'] is None for y in por_nome(s, leitura=True).values()))


def c_f():     # VZ-1: estação × mês marcados saem só da comparação do satélite; a escolha do adversário usa a série toda
    mes = lambda jan, fev: (lambda d: jan if d.month == 1 else fev)                    # noqa: E731
    ls = linhas({'referência': 3, 'ADW': mes(2, 5), 'IDW2': 2.5, 'CHIRPS': mes(1, 9)})
    marcados = [(st, (2001, 2)) for st in ESTACOES]
    s = igual_nas_duas('F', ls, marcados)
    f = por_nome(s)
    x = f['CHIRPS']
    confere('F adversário IDW2 (série inteira: ADW tem RMSE √14,5 > 3)', x['adversário'] == 'IDW2', f)
    confere('F sem os meses marcados: 1 − 2,5', quase(x['diferença'], -1.5) and x['veredito'] == 'troca', x)
    confere('F concorrentes sem satélite não perdem os meses', quase(f['ADW']['diferença'], (14.5) ** 0.5 - 3), f['ADW'])


def c_g():     # todos os estação × mês do satélite marcados: p = 1 e não entra
    ls = linhas({'referência': 3, 'ADW': 2, 'CHIRPS': 1})
    s = igual_nas_duas('G', ls, [(st, (2001, m)) for st in ESTACOES for m in (1, 2)])
    x = por_nome(s)['CHIRPS']
    confere('G sem dia: p = 1', x['p'] == 1.0 and x['diferença'] is None and x['veredito'] == 'sem troca', x)


def c_h():     # outra variável: como hoje; satélite só na precipitação
    ls = linhas({'referência': 3, 'ADW': 2, 'CHIRPS': 1}) + linhas({'referência': 3, 'ADW': 2}, var=TN)
    s = igual_nas_duas('H', ls, [])
    t = por_nome(s, var=TN)
    confere('H temperatura sem satélite', list(t) == ['ADW'] and 'adversário' not in t['ADW'], t)


def c_i():     # sem a chave do satélite, a saída é a de hoje
    r = copy.deepcopy(REGRAS)
    del r['decisão']['satélite']
    s = LIM.decidir(linhas({'referência': 3, 'ADW': 2, 'CHIRPS': 1}), r)
    f = por_nome(s)
    confere('I CHIRPS como concorrente comum', quase(f['CHIRPS']['diferença'], -2) and 'adversário' not in f['CHIRPS']
            and f['CHIRPS']['veredito'] == 'troca' and not por_nome(s, leitura=True), s)


def c_j():     # erros de uso
    def falha(nome, fun):
        try:
            fun()
        except ValueError:
            confere(nome, True)
            return
        except Exception as e:                                                        # noqa: BLE001
            confere(nome, False, f'{type(e).__name__}: {e}')
            return
        confere(nome, False, 'não deu erro')
    ls = linhas({'referência': 3, 'ADW': 2, 'CHIRPS': 1})
    falha('J satélite sem os marcados da VZ-1', lambda: LIM.decidir(ls, REGRAS))
    falha('J idem no volume', lambda: V.decidir(objetos(ls), REGRAS))
    falha('J satélite noutra variável', lambda: LIM.decidir(ls + linhas({'referência': 3, 'CHIRPS': 1}, var=TN), REGRAS,
                                                             marcados=[]))
    falha('J concorrente fora da lista', lambda: LIM.decidir(ls + linhas({'XX': 1}), REGRAS, marcados=[]))

# ------------------------------------------------------------------------------ K a O: vieram DEPOIS do código, na
# revisão de 22/12 (decisor-sab), e foram provados com defeitos plantados.
def c_k():     # o método sem satélite vale mesmo sem ter passado
    ls = [l for l in linhas({'referência': 3, 'ADW': 2.5, 'IDW2': 3.5, 'CHIRPS': 1})]
    for l in ls:
        if l['método'] == 'ADW' and l['estação'] >= 'E006':
            l['erro'] = 4.0
    s = igual_nas_duas('K', ls, [])
    f = por_nome(s)
    confere('K ADW não passa e mesmo assim é o adversário', f['ADW']['veredito'] == 'referência'
            and f['CHIRPS']['adversário'] == 'ADW' and quase(f['CHIRPS']['diferença'], -1.5), f)


def c_l():     # IC inteiro do lado bom sem p de Holm < 0,05 não entra
    r = copy.deepcopy(REGRAS)
    r['decisão']['sorteios'] = 60
    s = igual_nas_duas('L', linhas({'referência': 3, 'ADW': 2, 'IDW2': 2.5, 'CHIRPS': 1}), [], regras=r)
    x = por_nome(s)['CHIRPS']
    confere('L p_holm 3 × 2/61 > 0,05: sem troca', x['ic_superior'] < 0 and quase(x['p_holm'], 6 / 61)
            and x['veredito'] == 'sem troca', x)


def c_m():     # dias em comum do satélite com o adversário, sem exigir a referência
    mes = lambda jan, fev: (lambda d: jan if d.month == 1 else fev)                    # noqa: E731
    s = igual_nas_duas('M', linhas({'referência': mes(3, None), 'ADW': 2, 'CHIRPS': mes(1, 7)}), [])
    x = por_nome(s)['CHIRPS']
    confere('M dias dos dois: √25 − 2 = 3', x['adversário'] == 'ADW' and quase(x['diferença'], 3.0), x)


def c_n():     # guardas
    r = copy.deepcopy(REGRAS)
    del r['decisão']['satélite']
    for nome, fun in (('N marcados sem a chave', lambda: LIM.decidir(linhas({'referência': 3, 'ADW': 2}), r, marcados=[])),
                      ('N nome do satélite fora da lista', lambda: LIM.decidir(
                          linhas({'referência': 3, 'ADW': 2, 'CHIRPS': 1}),
                          dict(REGRAS, decisão=dict(REGRAS['decisão'], satélite={'variável': PREC, 'método': 'Chirps'})),
                          marcados=[]))):
        try:
            fun()
        except ValueError:
            confere(nome, True)
            continue
        confere(nome, False, 'não deu erro')


if __name__ == '__main__':
    for n, f in (('A', c_a), ('B', c_b), ('C', c_c), ('D', c_d), ('E', c_e), ('F', c_f), ('G', c_g), ('H', c_h),
                 ('I', c_i), ('J', c_j), ('K', c_k), ('L', c_l), ('M', c_m), ('N', c_n)):
        caso(n, f)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS or not OK else 0)
