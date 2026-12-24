# [21/12/2026] Teste sintético das normais mensais por estação do D39 (NA-1 e MD-1), escrito ANTES do código (regra 5),
# pelo "pode" do responsável de 21/12/2026 21:46:23 UTC, item (1): "Normais da NA-1: média; na precipitação, média de
# todos os dias chuvosos dos anos válidos juntos, como a MD-1; registro e diário". Só dados sintéticos; sem Earth
# Engine, sem rede, sem gravar nada.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_normais_d39.py  (saída 0 só se todos passarem)
#
# O que se confere (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda dos limites):
#   - NA-1 (l.612): normal mensal, por estação, de 1991–2020, com pelo menos 24 dos 30 anos válidos em cada mês do
#     calendário; mês válido pela regra do D6 (≥ 25 dias nas variáveis do ar; precipitação com todos os dias), como na
#     homogeneidade (qc_d39.py, mensais());
#   - FA-1 (l.612) e D39 l.119: na precipitação, a normal é a da quantidade nos dias chuvosos (> 0,5 mm);
#   - MD-1 (l.613): a normal da quantidade de um mês do calendário exige ≥ 20 dias chuvosos no total dos anos válidos;
#     com menos, a estação fica fora deste concorrente naquele mês;
#   - escolha (C) do responsável (registro/SAB_V2_DECISOES.md, 21/12, commit 2c7504c): a normal é a média, não a
#     mediana; e a decisão de 21/12 (commit af078b4): na precipitação, a média de todos os dias chuvosos dos anos
#     válidos juntos (como a MD-1 conta), e não a média das médias de cada ano;
#   - cada número vem do `regras` (IT-1, l.547-550): regras['normais'] e regras['mês_válido_dias_mínimos_variáveis_do_ar'].
# Contrato (leitura declarada, ⚠): normais(diario, variavel, regras) -> {'normais': [{'estação', 'variável', 'mês',
#   'normal', 'anos_válidos', 'dias_chuvosos'}] em ordem de (estação em bytes UTF-8, mês), 'fora': [{'estação',
#   'variável', 'mês', 'motivo', 'anos_válidos', 'dias_chuvosos'}]}; 'dias_chuvosos' só na precipitação (None nas
#   outras). Valor None ou NaN = sem dado. A mesma (estação, variável, data) duas vezes: ValueError.
#   ⚠ nas variáveis do ar, a "média" é a média das médias mensais dos anos válidos (como as normais da OMM, WMO-No.
#   1203, precedente citado na escolha (C)), e não a média de todos os dias juntos (caso NOR-3).
import copy
import math
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

P = 'precipitação'
TX = 'temperatura máxima do ar'
REGRAS = {
    'normais': {'ano_inicial': 1991, 'ano_final': 2020, 'anos_válidos_mínimos': 24, 'dia_chuvoso_acima_de_mm': 0.5,
                'dias_chuvosos_mínimos': 20},
    'mês_válido_dias_mínimos_variáveis_do_ar': 25,
}
TOL = 1e-9


def dias_do_mes(ano, mes):
    d = date(ano, mes, 1)
    out = []
    while d.month == mes:
        out.append(d)
        d += timedelta(days=1)
    return out


def linhas(est, var, ano, mes, valores):
    """valores: lista com um valor por dia do mês (None = sem dado; menos itens = dias ausentes)."""
    return [{'estação': est, 'variável': var, 'data': d, 'valor': v} for d, v in zip(dias_do_mes(ano, mes), valores)]


CASOS = []


def caso(ident, pontos):
    def deco(fn):
        CASOS.append((ident, pontos, fn))
        return fn
    return deco


def ach(saida, est, mes, chave='normais'):
    xs = [x for x in saida[chave] if x['estação'] == est and x['mês'] == mes]
    return xs[0] if len(xs) == 1 else None


@caso('NOR-1', 'ar: 30 anos válidos; normal = média das médias mensais')
def nor1(N):
    di = []
    for a in range(1991, 2021):
        di += linhas('A', TX, a, 1, [20.0 + 0.1 * (a - 1991)] * 31)
    s = N.normais(di, TX, REGRAS)
    x = ach(s, 'A', 1)
    assert x and abs(x['normal'] - (20.0 + 0.1 * 14.5)) < TOL and x['anos_válidos'] == 30, s
    assert x['dias_chuvosos'] is None and x['variável'] == TX, x
    assert s['fora'] == [], s['fora']


@caso('NOR-2', 'ar: mês com 24 dias não vale (D6); com 7 anos assim fica fora (23 anos); com 6, entra (24 anos)')
def nor2(N):
    for ruins, entra in ((7, False), (6, True)):
        di = []
        for a in range(1991, 2021):
            v = 30.0 if a - 1991 < ruins else 20.0
            di += linhas('A', TX, a, 1, [v] * (24 if a - 1991 < ruins else 31))
        s = N.normais(di, TX, REGRAS)
        if entra:
            x = ach(s, 'A', 1)
            assert x and abs(x['normal'] - 20.0) < TOL and x['anos_válidos'] == 24, s
        else:
            assert ach(s, 'A', 1) is None, s
            f = ach(s, 'A', 1, 'fora')
            assert f and f['anos_válidos'] == 23 and 'anos' in f['motivo'], s['fora']


@caso('NOR-3', 'ar: média das médias mensais, não de todos os dias juntos (ano com 25 dias pesa como os outros)')
def nor3(N):
    di = []
    for a in range(1991, 2021):
        di += linhas('A', TX, a, 1, [30.0] * 25 if a == 1991 else [20.0] * 31)
    x = ach(N.normais(di, TX, REGRAS), 'A', 1)
    assert x and abs(x['normal'] - (29 * 20.0 + 30.0) / 30) < TOL, x


@caso('NOR-4', 'período 1991–2020: anos fora dele não entram')
def nor4(N):
    di = []
    for a in range(1985, 2026):
        di += linhas('A', TX, a, 1, [100.0 if (a < 1991 or a > 2020) else 20.0] * 31)
    x = ach(N.normais(di, TX, REGRAS), 'A', 1)
    assert x and abs(x['normal'] - 20.0) < TOL and x['anos_válidos'] == 30, x


@caso('NOR-5', 'precipitação: dias chuvosos (> 0,5 mm) de todos os anos válidos juntos; 0,5 mm não é chuvoso')
def nor5(N):
    di = []
    for a in range(1991, 2021):
        n = len(dias_do_mes(a, 1))
        v = [0.0] * n
        v[0], v[1] = 10.0, 0.5
        if a == 1991:
            v[2] = 30.0
        di += linhas('A', P, a, 1, v)
    x = ach(N.normais(di, P, REGRAS), 'A', 1)
    assert x and abs(x['normal'] - (29 * 10.0 + 10.0 + 30.0) / 31) < TOL, x     # 330/31, e não (29·10 + 20)/30
    assert x['dias_chuvosos'] == 31 and x['anos_válidos'] == 30, x


@caso('NOR-6', 'precipitação: mês válido só com todos os dias (fevereiro de ano bissexto com 29); 7 anos sem um dia: fora')
def nor6(N):
    di = []
    for a in range(1991, 2021):
        n = len(dias_do_mes(a, 2))                       # 29 em 1992, 1996, ..., 2020
        v = [5.0] + [0.0] * (n - 1)
        if a - 1991 < 7:
            v = v[:-1]                                   # falta o último dia
        di += linhas('A', P, a, 2, v)
    s = N.normais(di, P, REGRAS)
    assert ach(s, 'A', 2) is None, s
    f = ach(s, 'A', 2, 'fora')
    assert f and f['anos_válidos'] == 23, s['fora']
    di2 = []
    for a in range(1991, 2021):
        n = len(dias_do_mes(a, 2))
        di2 += linhas('A', P, a, 2, [5.0] + [0.0] * (n - 1))
    x = ach(N.normais(di2, P, REGRAS), 'A', 2)
    assert x and x['anos_válidos'] == 30 and abs(x['normal'] - 5.0) < TOL and x['dias_chuvosos'] == 30, x


@caso('NOR-7', 'MD-1: 19 dias chuvosos no total dos anos válidos: fora ("MD-1"); 20: entra')
def nor7(N):
    for chuvosos, entra in ((19, False), (20, True)):
        di = []
        for i, a in enumerate(range(1991, 2021)):
            n = len(dias_do_mes(a, 7))
            v = [0.0] * n
            if i < chuvosos:
                v[0] = 2.0
            di += linhas('A', P, a, 7, v)
        s = N.normais(di, P, REGRAS)
        if entra:
            x = ach(s, 'A', 7)
            assert x and x['dias_chuvosos'] == 20 and abs(x['normal'] - 2.0) < TOL, s
        else:
            assert ach(s, 'A', 7) is None, s
            f = ach(s, 'A', 7, 'fora')
            assert f and 'MD-1' in f['motivo'] and f['dias_chuvosos'] == 19 and f['anos_válidos'] == 30, s['fora']


@caso('NOR-8', 'None e NaN contam como sem dado (o mês da precipitação deixa de valer); outra variável não entra')
def nor8(N):
    di = []
    for i, a in enumerate(range(1991, 2021)):
        n = len(dias_do_mes(a, 1))
        v = [3.0] + [0.0] * (n - 1)
        if i < 4:
            v[5] = None
        elif i < 7:
            v[5] = float('nan')
        di += linhas('A', P, a, 1, v)
        di += linhas('A', TX, a, 1, [99.0] * n)
    s = N.normais(di, P, REGRAS)
    assert ach(s, 'A', 1) is None and ach(s, 'A', 1, 'fora')['anos_válidos'] == 23, s
    assert all(x['variável'] == P for x in s['normais'] + s['fora']), s


@caso('NOR-9', 'ordem por (estação em UTF-8, mês); a entrada não muda; linha repetida: ValueError; sem regras: KeyError')
def nor9(N):
    di = []
    for a in range(1991, 2021):
        for est in ('Ã1', 'B2', 'A3'):
            for m in (3, 1):
                di += linhas(est, TX, a, m, [15.0] * len(dias_do_mes(a, m)))
    ent = copy.deepcopy(di)
    s = N.normais(di, TX, REGRAS)
    assert di == ent, 'a entrada mudou'
    ordem = [(x['estação'], x['mês']) for x in s['normais']]
    assert ordem == [('A3', 1), ('A3', 3), ('B2', 1), ('B2', 3), ('Ã1', 1), ('Ã1', 3)], ordem
    try:
        N.normais(di + di[:1], TX, REGRAS)
        raise AssertionError('linha repetida não levantou ValueError')
    except ValueError:
        pass
    r = copy.deepcopy(REGRAS)
    del r['normais']['dias_chuvosos_mínimos']
    try:
        N.normais(di, P, r)
        raise AssertionError('regras sem dias_chuvosos_mínimos não levantou KeyError')
    except KeyError:
        pass


def com_faltas(faltas_por_ano, mes=1, valor=5.0):
    """30 anos; faltas_por_ano(ano) = os dias do mês (1, 2, ...) sem dado; o dia 1 chove `valor` e os outros, 0 mm."""
    di = []
    for a in range(1991, 2021):
        n = len(dias_do_mes(a, mes))
        v = [valor] + [0.0] * (n - 1)
        for d in faltas_por_ano(a, n):
            v[d - 1] = None
        di += linhas('A', P, a, mes, v)
    return di


def anos_validos(N, di, regras, mes=1):
    s = N.normais(di, P, regras)
    x = ach(s, 'A', mes) or ach(s, 'A', mes, 'fora')
    return x['anos_válidos']


@caso('NOR-10', '[24/12/2026] N-1: na precipitação, com 90% dos dias o mês vale: até 3 faltando em 31 e 30 dias, 2 em fevereiro')
def nor10(N):
    r = N.com_a_normal(REGRAS)
    assert 'normal_da_precipitação' not in REGRAS, 'as regras de quem chama mudaram'
    for mes, cabe in ((1, 3), (4, 3), (2, 2)):
        ok = com_faltas(lambda a, n: range(5, 5 + cabe), mes)
        demais = com_faltas(lambda a, n: range(5, 5 + cabe + 1), mes)
        assert anos_validos(N, ok, r, mes) == 30, (mes, cabe)
        assert anos_validos(N, demais, r, mes) == 0, (mes, cabe + 1)
    espalhadas = com_faltas(lambda a, n: (2, 11, n))                 # soltas, com a última no fim do mês
    assert anos_validos(N, espalhadas, r) == 30
    x = ach(N.normais(espalhadas, P, r), 'A', 1)
    assert abs(x['normal'] - 5.0) < TOL and x['dias_chuvosos'] == 30, x


@caso('NOR-11', '[24/12/2026] N-1: a falha de mais de 3 dias seguidos também barra, no começo, no meio e no fim do mês (percentual '
                'mais baixo, SÓ DE TESTE, para as duas condições se separarem)')
def nor11(N):
    r = N.com_a_normal(REGRAS)
    r['normal_da_precipitação'] = dict(r['normal_da_precipitação'], percentual_mínimo_dos_dias=80)
    for ini in (2, 14, 28):                                           # 28 a 31: a falha encosta no fim
        assert anos_validos(N, com_faltas(lambda a, n: range(ini, ini + 4)), r) == 0, ini
        assert anos_validos(N, com_faltas(lambda a, n: range(ini, ini + 3)), r) == 30, ini
    assert anos_validos(N, com_faltas(lambda a, n: (1, 2, 3, 4)), r) == 0, 'começo do mês'
    assert anos_validos(N, com_faltas(lambda a, n: (2, 3, 4, 6, 7, 8)), r) == 30, 'duas falhas de 3 dias, 25 de 31'


@caso('NOR-12', '[24/12/2026] N-1: dia ausente do arquivo conta como faltando, como o None; o ar não muda; sem o número da N-1, o mês '
                'da precipitação segue completo, como na homogeneidade')
def nor12(N):
    r = N.com_a_normal(REGRAS)
    di = [l for l in com_faltas(lambda a, n: (3, 4, 5, 9)) if l['valor'] is not None]
    assert anos_validos(N, di, r) == 0
    di = [l for l in com_faltas(lambda a, n: (3, 4, 5)) if l['valor'] is not None]
    assert anos_validos(N, di, r) == 30 and anos_validos(N, di, REGRAS) == 0
    ar = []
    for a in range(1991, 2021):
        ar += linhas('A', TX, a, 1, [20.0 + (a % 7)] * 25)
    assert N.normais(ar, TX, r) == N.normais(ar, TX, REGRAS) and ach(N.normais(ar, TX, r), 'A', 1), 'o ar mudou'


def main():
    try:
        import normais_d39 as N                  # noqa: E402
    except (Exception, SystemExit) as ex:
        print(f'FALHOU  import normais_d39: {type(ex).__name__}: {ex}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético das normais do D39 (NA-1, MD-1): {len(CASOS)} casos\n')
    falhas = []
    for ident, pontos, fn in CASOS:
        try:
            fn(N)
            print(f'PASSOU  [{ident}] {pontos}')
        except Exception as ex:                  # noqa: BLE001
            falhas.append(ident)
            print(f'FALHOU  [{ident}] {pontos}\n        {type(ex).__name__}: {str(ex)[:300]}')
    print(f'\nCasos: {len(CASOS)}; passaram: {len(CASOS) - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
