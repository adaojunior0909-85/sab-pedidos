# [21/12/2026] Teste sintético do deslocamento por estação do D39 (escolha 2 e DS-1), escrito ANTES do código (regra 5),
# pelo "pode" do responsável de 21/12/2026 21:46:23 UTC, item (2): "DS-1: só na precipitação, com a tabela rede ×
# deslocamento; registro e diário". Só dados sintéticos; sem Earth Engine, sem rede, sem gravar nada.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_deslocamento_d39.py  (saída 0 só se todos passarem)
#
# O que se confere (PROTOCOLO_D39_GRADE_PROPRIA.md):
#   - escolha 2 e DS-1 (l.389-396): cada rede com o deslocamento da sua convenção (tabela do item 2 das "Notas datadas de
#     21/12/2026 sobre a DS-1", no fim do protocolo; rede sem documento: 0 e aviso); alternativas −1 e +1 dia; trecho =
#     cada parte da série entre trocas registradas no metadado (sem troca, a série inteira); por vizinha de outra rede
#     com ≥ 365 dias em comum no trecho, em ≥ 2 anos civis, IC 95% percentil de 2.000 sorteios dos anos civis com a
#     semente do `regras` (SE-1, 20261217); corrige para a alternativa com o IC inteiro acima de 0 em todas as vizinhas
#     válidas, com ≥ 2; com menos de 2, fica o deslocamento da rede; alternativas opostas tiram o trecho com o código
#     "defasagem";
#   - nota 1 (fim do protocolo): só na precipitação; as variáveis do ar não mudam.
# Contrato (leitura declarada, ⚠): deslocamento(diario, cadastro, regras) -> {'diario': o diário com a precipitação na
#   data corrigida (data + deslocamento, em dias) e sem os trechos "defasagem"; as outras variáveis iguais}, 'trechos':
#   [{'estação', 'rede', 'início', 'fim', 'deslocamento_da_rede', 'deslocamento', 'resultado' ('rede', 'corrigido' ou
#   'defasagem'), 'vizinhas_válidas'}], 'marcas': [{'estação', 'rede', 'início', 'fim', 'código': 'defasagem'}],
#   'avisos': [...]}. Estação = (rede, código). Vizinhas: de outra rede, a mais de 'distância_mínima_km' e até
#   'raio_km', da mais próxima à mais distante, até 'máximo_de_vizinhas' válidas. Os valores de raio, mínimo e máximo
#   abaixo são SÓ DE TESTE (a DS-1 não os fixa; os do teste são os da CV-1 na precipitação diária, l.494-496).
#   O padrão sintético [1, 1, 0, 0] de período 4 dá r = 1 com o deslocamento certo, r ≈ 0 a 1 dia e r ≈ −1 a 2 dias, de
#   modo que o resultado não depende dos sorteios.
#
# [21/12/2026, nota datada] Caso DS-10 acrescentado depois da revisão do decisor-sab (1 ❌: a tabela do protocolo põe
# aviso em linhas com deslocamento 0, e o código só avisava a rede fora da tabela), ANTES da correção do código: a
# linha da tabela aceita {'deslocamento', 'aviso'}; 'máximo_de_vizinhas' None = todas; 'distância_mínima_km' 0 deixa
# entrar a vizinha a 0 km (⚠ da mesma revisão).
#
# [21/12/2026, nota datada] Casos DS-11 e DS-12 acrescentados pelo "pode" do responsável de 21/12/2026 23:18:49 UTC, item
# (7): "Passar ao código a escolha (a) de 21/12: vizinhas da DS-1 = até 7, a até 75 km, sem as a até 1 km; teste antes,
# registro e diário" (escolha (a): registro/SAB_V2_DECISOES.md, commit 9bfc88d), ANTES do código (regra 5). Com a
# escolha, o raio, o mínimo e o máximo deixam de ser só de teste: saem de regras_deslocamento_registradas(), com os
# outros números da DS-1 e a tabela rede × deslocamento das notas de 21/12 (fim do protocolo).
#
# [22/12/2026, nota datada] Casos DS-13 e DS-14 acrescentados pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item
# (27): "Código, com teste antes: a correção da decisão 16 (a estação guardada não serve de vizinha na DS-1; a rodada para
# se a rede guardada vier ausente ou vazia; aviso quando nenhuma estação de teste for achada)", ANTES do código (regra 5).
# RG-11 (l.634): "a estação guardada não serve de vizinha de nenhuma estação da grade"; a marca vem do cadastro, na chave
# 'guardada' (GQ-1, l.644), como no qc_d39.py.
import copy
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

P = 'precipitação'
TX = 'temperatura máxima do ar'
REGRAS = {
    'raio_da_terra_km': 6371.0,
    'deslocamento': {
        'tabela': {'ANA convencional': 0, 'INMET convencional': 0, 'INMET automática': 0, 'ANA telemétrica': 0,
                   'GHCN-Daily': 0},
        'alternativas': [-1, 1], 'dias_em_comum_mínimos': 365, 'anos_civis_mínimos': 2, 'vizinhas_mínimas': 2,
        'sorteios': 2000, 'nível_do_ic': 0.95, 'semente': 20261217,
        'raio_km': 75.0, 'distância_mínima_km': 1.0, 'máximo_de_vizinhas': 7,          # SÓ DE TESTE
    },
}
A, B, C = 'ANA convencional', 'INMET convencional', 'GHCN-Daily'


def padrao(d):
    return 1.0 if d.toordinal() % 4 in (0, 1) else 0.0


def serie(est, rede, d0, d1, f, var=P):
    out, d = [], d0
    while d <= d1:
        out.append({'estação': est, 'rede': rede, 'data': d, 'variável': var, 'valor': f(d)})
        d += timedelta(days=1)
    return out


def cad(est, rede, lat, lon=-50.0, trocas=()):
    return {'estação': est, 'rede': rede, 'latitude': lat, 'longitude': lon, 'trocas_de_metadado': list(trocas)}


D0, D1 = date(2001, 1, 1), date(2003, 12, 31)
UM = timedelta(days=1)
# X (ANA) lançado 1 dia antes: o valor da data L é o da vizinha em L + 1; o certo é +1
X_ADIANTADO = lambda d: padrao(d + UM)          # noqa: E731
X_ATRASADO = lambda d: padrao(d - UM)           # noqa: E731

CASOS = []


def caso(ident, pontos):
    def deco(fn):
        CASOS.append((ident, pontos, fn))
        return fn
    return deco


def trecho(s, est, i=0):
    ts = [t for t in s['trechos'] if t['estação'] == est]
    return ts[i]


def precip(s, est):
    return {l['data']: l['valor'] for l in s['diario'] if l['estação'] == est and l['variável'] == P}


@caso('DS-1', 'duas vizinhas de outra rede, as duas com o +1 acima de 0: corrigido para +1; a data muda +1 dia')
def ds1(M):
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    s = M.deslocamento(di, ca, REGRAS)
    t = trecho(s, 'X')
    assert t['resultado'] == 'corrigido' and t['deslocamento'] == 1 and t['deslocamento_da_rede'] == 0, t
    assert t['vizinhas_válidas'] == 2 and t['início'] == D0 and t['fim'] == D1, t
    px = precip(s, 'X')
    assert min(px) == D0 + UM and max(px) == D1 + UM and px[D0 + UM] == X_ADIANTADO(D0), (min(px), max(px))
    assert trecho(s, 'N1')['resultado'] == 'rede', trecho(s, 'N1')
    assert s['marcas'] == [], s['marcas']


@caso('DS-2', 'uma só vizinha válida (a outra é da mesma rede): fica o deslocamento da rede')
def ds2(M):
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', A, D0, D1, padrao)
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', A, -10.2)]
    t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
    assert t['resultado'] == 'rede' and t['deslocamento'] == 0 and t['vizinhas_válidas'] == 1, t


@caso('DS-3', 'vizinhas apontam alternativas opostas: o trecho sai com o código "defasagem"')
def ds3(M):
    # N2 = valor de X no dia seguinte: com X em −1, r = 1 com N2; com X em +1, r = 1 com N1
    di = (serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao)
          + serie('N2', C, D0, D1, lambda d: padrao(d + 2 * UM)))
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    s = M.deslocamento(di, ca, REGRAS)
    t = trecho(s, 'X')
    assert t['resultado'] == 'defasagem', t
    assert precip(s, 'X') == {}, 'o trecho "defasagem" ficou no diário'
    assert s['marcas'] == [{'estação': 'X', 'rede': A, 'início': D0, 'fim': D1, 'código': 'defasagem'}], s['marcas']


@caso('DS-4', 'vizinha com menos de 365 dias em comum, ou com 365 dias num só ano civil, não vale')
def ds4(M):
    for d0n, d1n in ((D0, D0 + timedelta(days=299)), (D0, date(2001, 12, 31))):
        di = (serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao)
              + serie('N2', C, d0n, d1n, padrao))
        ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
        t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
        assert t['resultado'] == 'rede' and t['vizinhas_válidas'] == 1, (d1n, t)


@caso('DS-5', 'trechos pelas trocas de metadado: até a troca, +1; depois, o da rede')
def ds5(M):
    T = date(2004, 1, 1)
    E = date(2006, 12, 31)
    xs = serie('X', A, D0, T - UM, X_ADIANTADO) + serie('X', A, T, E, padrao)
    di = xs + serie('N1', B, D0, E, padrao) + serie('N2', C, D0, E, padrao)
    ca = [cad('X', A, -10.0, trocas=[(T, 'local')]), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    s = M.deslocamento(di, ca, REGRAS)
    t1, t2 = trecho(s, 'X', 0), trecho(s, 'X', 1)
    assert (t1['início'], t1['fim'], t1['resultado'], t1['deslocamento']) == (D0, T - UM, 'corrigido', 1), t1
    assert (t2['início'], t2['fim'], t2['resultado'], t2['deslocamento']) == (T, E, 'rede', 0), t2
    px = precip(s, 'X')
    assert px[D0 + UM] == X_ADIANTADO(D0) and px[T + timedelta(days=5)] == padrao(T + timedelta(days=5)), 'datas'


@caso('DS-6', 'rede fora da tabela: deslocamento 0 e aviso; deslocamento da tabela aplicado à série e à vizinha')
def ds6(M):
    r = copy.deepcopy(REGRAS)
    r['deslocamento']['tabela'][B] = 1                 # SÓ DE TESTE: B lança 1 dia antes
    di = (serie('X', 'Rede Z', D0, D1, padrao) + serie('N1', B, D0, D1, X_ADIANTADO)
          + serie('N2', C, D0, D1, padrao))
    ca = [cad('X', 'Rede Z', -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    s = M.deslocamento(di, ca, r)
    t = trecho(s, 'X')
    assert t['deslocamento_da_rede'] == 0 and t['resultado'] == 'rede' and t['vizinhas_válidas'] == 2, t
    assert any('Rede Z' in a for a in s['avisos']), s['avisos']
    n1 = trecho(s, 'N1')
    assert n1['deslocamento_da_rede'] == 1 and n1['deslocamento'] == 1, n1
    assert precip(s, 'N1')[D0 + UM] == X_ADIANTADO(D0), 'a tabela não foi aplicada a N1'


@caso('DS-7', 'só a precipitação: as variáveis do ar ficam como estão; a entrada não muda; mesma saída nas duas rodadas')
def ds7(M):
    di = (serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
          + serie('X', A, D0, D1, lambda d: 25.0, TX))
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    ent = copy.deepcopy(di)
    s1 = M.deslocamento(di, ca, REGRAS)
    assert di == ent, 'a entrada mudou'
    tx = [l for l in s1['diario'] if l['variável'] == TX]
    assert tx == [l for l in ent if l['variável'] == TX], 'as variáveis do ar mudaram'
    s2 = M.deslocamento(di, ca, REGRAS)
    assert s1 == s2, 'duas rodadas com a mesma semente deram saídas diferentes'


@caso('DS-8', 'vizinha além do raio ou a até 1 km não entra')
def ds8(M):
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    for lat2 in (-10.0 - 0.8, -10.0 - 0.005):         # ~89 km e ~0,6 km
        ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, lat2)]
        t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
        assert t['resultado'] == 'rede' and t['vizinhas_válidas'] == 1, (lat2, t)


@caso('DS-9', 'atrasado: as duas vizinhas com o −1 acima de 0: corrigido para −1')
def ds9(M):
    di = serie('X', A, D0, D1, X_ATRASADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    s = M.deslocamento(di, ca, REGRAS)
    t = trecho(s, 'X')
    assert t['resultado'] == 'corrigido' and t['deslocamento'] == -1, t
    assert precip(s, 'X')[D1 - UM] == X_ATRASADO(D1), 'data'


@caso('DS-10', 'linha da tabela com aviso ({deslocamento, aviso}): o aviso sai com o nome da rede; máximo de vizinhas '
               'None = todas; distância mínima 0 deixa entrar a vizinha a 0 km')
def ds10(M):
    r = copy.deepcopy(REGRAS)
    r['deslocamento']['tabela'][C] = {'deslocamento': 0, 'aviso': 'sem documento no repositório'}
    r['deslocamento']['máximo_de_vizinhas'] = None
    r['deslocamento']['distância_mínima_km'] = 0.0
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.0)]          # N2 a 0 km de X
    s = M.deslocamento(di, ca, r)
    assert any(C in a and 'sem documento no repositório' in a for a in s['avisos']), s['avisos']
    assert not any(A in a for a in s['avisos']), s['avisos']
    t = trecho(s, 'X')
    assert t['resultado'] == 'corrigido' and t['deslocamento'] == 1 and t['vizinhas_válidas'] == 2, t
    assert trecho(s, 'N2')['deslocamento_da_rede'] == 0, trecho(s, 'N2')


@caso('DS-11', 'regras_deslocamento_registradas(): os números registrados da DS-1 (l.392-396, notas de 21/12 e escolha '
               '(a), 9bfc88d) e a tabela das 5 redes, com aviso em cada linha que o protocolo põe com aviso; cópia nova a '
               'cada chamada  [21/12/2026, 23:18:49 UTC, item (7)]')
def ds11(M):
    r = M.regras_deslocamento_registradas()
    nums = {k: v for k, v in r.items() if k != 'tabela'}
    assert nums == {'alternativas': [-1, 1], 'dias_em_comum_mínimos': 365, 'anos_civis_mínimos': 2,
                    'vizinhas_mínimas': 2, 'sorteios': 2000, 'nível_do_ic': 0.95, 'semente': 20261217,
                    'raio_km': 75.0, 'distância_mínima_km': 1.0, 'máximo_de_vizinhas': 7}, nums
    assert set(r['tabela']) == {'ANA convencional', 'INMET convencional', 'INMET automática', 'ANA telemétrica',
                                'GHCN-Daily'}, sorted(r['tabela'])
    for rede, x in r['tabela'].items():                          # as 5 linhas têm deslocamento 0 e um ⚠ ou aviso
        assert x['deslocamento'] == 0 and x['aviso'].strip(), (rede, x)
    r['tabela'].clear()
    r['alternativas'].append(9)
    assert len(M.regras_deslocamento_registradas()['tabela']) == 5, 'a cópia não é nova'
    assert M.regras_deslocamento_registradas()['alternativas'] == [-1, 1], 'a cópia não é nova'


@caso('DS-12', 'com as regras registradas: 9 vizinhas de outra rede a até 75 km dão 7 válidas (as mais próximas); a que '
               'está a até 1 km e a que passa de 75 km não contam  [21/12/2026, 23:18:49 UTC, item (7)]')
def ds12(M):
    r = {'raio_da_terra_km': 6371.0, 'deslocamento': dict(M.regras_deslocamento_registradas(), sorteios=50)}
    fim = date(2002, 12, 31)
    di, ca = serie('X', A, D0, fim, padrao), [cad('X', A, -10.0)]
    # a 0,005° (~0,6 km) e a 0,70° (~77,8 km), fora; de 0,05° a 0,45°, 9 dentro: só as 7 mais próximas são adiantadas; se
    # qualquer outra entrar no lugar de uma delas, o trecho deixa de ser corrigido
    for i, dlat in enumerate([0.005, 0.70] + [0.05 * k for k in range(1, 10)]):
        f = padrao if dlat in (0.005, 0.70) or i >= 9 else X_ADIANTADO
        di += serie(f'N{i:02d}', B, D0, fim, f)
        ca.append(cad(f'N{i:02d}', B, -10.0 - dlat))
    di += serie('N99', B, D0, D0 + 99 * UM, padrao)              # a 0,02°, com 100 dias: não vale e não conta nas 7
    ca.append(cad('N99', B, -10.02))
    t = trecho(M.deslocamento(di, ca, r), 'X')
    assert t['vizinhas_válidas'] == 7 and t['resultado'] == 'corrigido' and t['deslocamento'] == -1, t
    # com só duas vizinhas válidas dentro do raio, as duas adiantadas em relação a X: corrige
    di = serie('X', A, D0, fim, X_ADIANTADO) + serie('N1', B, D0, fim, padrao) + serie('N2', C, D0, fim, padrao)
    for lat2, res, n in ((-10.67, 'corrigido', 2), (-10.68, 'rede', 1), (-10.009, 'corrigido', 2), (-10.0089, 'rede', 1)):
        ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, lat2)]
        t = trecho(M.deslocamento(di, ca, r), 'X')
        assert (t['resultado'], t['vizinhas_válidas']) == (res, n), (lat2, t)
    # borda exata: a vizinha à distância igual ao raio entra; à distância igual ao mínimo, não
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    d1, d2 = (M._haversine((-10.0, -50.0), (la, -50.0), r['raio_da_terra_km']) for la in (-10.1, -10.2))
    for chave, valor, n in (('raio_km', d2, 2), ('distância_mínima_km', d1, 1)):
        rb = {'raio_da_terra_km': 6371.0, 'deslocamento': dict(r['deslocamento'], **{chave: valor})}
        t = trecho(M.deslocamento(di, ca, rb), 'X')
        assert t['vizinhas_válidas'] == n, (chave, t)


@caso('DS-13', 'RG-11: a estação com guardada = True no cadastro não é vizinha (sobra 1, fica o da rede); sem a marca (None, '
               'False, NaN, texto vazio, "nan" ou sem a chave) é vizinha como antes  [22/12/2026, item (27)]')
def ds13(M):
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    for marca, res, n in ((True, 'rede', 1), (False, 'corrigido', 2), (None, 'corrigido', 2), (float('nan'), 'corrigido', 2),
                          ('', 'corrigido', 2), ('nan', 'corrigido', 2), ('sem a chave', 'corrigido', 2)):
        ca = [cad('X', A, -10.0), cad('N1', B, -10.1), dict(cad('N2', C, -10.2), guardada=marca)]
        if marca == 'sem a chave':
            ca[2].pop('guardada')
        t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
        assert (t['resultado'], t['vizinhas_válidas']) == (res, n), (marca, t)


@caso('DS-14', 'RG-11: a guardada não ocupa lugar entre as vizinhas (máximo de 2, só de teste); a própria guardada é corrigida pelas vizinhas da grade, e '
               'não por outra guardada  [22/12/2026, item (27)]')
def ds14(M):
    r = copy.deepcopy(REGRAS)
    r['deslocamento'].update({'máximo_de_vizinhas': 2, 'sorteios': 200})
    # G, a mais próxima, é guardada: sem ela, as 2 vizinhas são N1 e N2, e X é corrigida
    di = (serie('X', A, D0, D1, X_ADIANTADO) + serie('G', B, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao)
          + serie('N2', C, D0, D1, padrao))
    ca = [cad('X', A, -10.0), dict(cad('G', B, -10.05), guardada=True), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    t = trecho(M.deslocamento(di, ca, r), 'X')
    assert (t['resultado'], t['deslocamento'], t['vizinhas_válidas']) == ('corrigido', 1, 2), t
    # X guardada, com duas vizinhas da grade: corrigida; com uma das duas também guardada: fica o da rede
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    for g2, res, n in ((False, 'corrigido', 2), (True, 'rede', 1)):
        ca = [dict(cad('X', A, -10.0), guardada=True), cad('N1', B, -10.1), dict(cad('N2', C, -10.2), guardada=g2)]
        t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
        assert (t['resultado'], t['vizinhas_válidas']) == (res, n), (g2, t)


@caso('DS-15', 'com `alvos`: só as pedidas são julgadas e saem no diário, com a mesma saída da rodada inteira  [22/12/2026, item (29)]')
def ds15(M):
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    di += serie('X', A, D0, D0, padrao, var='temperatura máxima do ar')
    ca = [cad('X', A, -10.0), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    toda, so = M.deslocamento(di, ca, REGRAS), M.deslocamento(di, ca, REGRAS, alvos={(A, 'X')})
    assert so['trechos'] == [t for t in toda['trechos'] if t['estação'] == 'X'] and so['trechos'][0]['resultado'] == 'corrigido', so
    assert so['diario'] == [l for l in toda['diario'] if l['variável'] != P or l['estação'] == 'X'], len(so['diario'])
    nada = M.deslocamento(di, ca, REGRAS, alvos=set())
    assert nada['trechos'] == [] and nada['avisos'] == toda['avisos'], nada['trechos']


def main():
    try:
        import deslocamento_d39 as M             # noqa: E402
    except (Exception, SystemExit) as ex:
        print(f'FALHOU  import deslocamento_d39: {type(ex).__name__}: {ex}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético do deslocamento do D39 (escolha 2, DS-1): {len(CASOS)} casos\n')
    falhas = []
    for ident, pontos, fn in CASOS:
        try:
            fn(M)
            print(f'PASSOU  [{ident}] {pontos}')
        except Exception as ex:                  # noqa: BLE001
            falhas.append(ident)
            print(f'FALHOU  [{ident}] {pontos}\n        {type(ex).__name__}: {str(ex)[:300]}')
    print(f'\nCasos: {len(CASOS)}; passaram: {len(CASOS) - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
