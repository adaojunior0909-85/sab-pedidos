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
#
# [22/12/2026, nota datada] Casos DS-16 a DS-28 acrescentados pelo "pode" do responsável de 22/12/2026 23:14:11 UTC ("Código da
# 18-A (duas leituras de precipitação na mesma data depois da DS-1)"), ANTES do código (regra 5). Nota datada de 22/12/2026 da
# decisão 18 no fim do PROTOCOLO_D39: "quando a DS-1 (só na precipitação) puser duas leituras na mesma data, a data fica sem
# valor, com aviso e contagem por estação". Linha sem valor não conta como leitura, e nunca sobram duas linhas na mesma data. A
# data fica no diário com uma linha só, sem valor, e não como dia ausente: na PC-1 (acumulados), "sem dado" é só a ausência no
# arquivo (l.448), e a data tinha leitura no arquivo (achado da revisão do decisor-sab; DS-26, escrito antes da correção). A
# saída ganha 'datas_repetidas': [{'estação', 'rede', 'datas_sem_valor', 'leituras_retiradas'}], só das estações com alguma.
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


# ---------------------------------------------------------------------------------------------- [22/12/2026] decisão 18, 18-A
def emendas(partes, fim, muda=None, n2=padrao):
    """X (ANA) com um trecho para cada (início, série): X_ADIANTADO vai +1, padrao fica e X_ATRASADO vai −1, pelas vizinhas N1 e N2.
    Devolve (diário, cadastro). `muda(xs)` mexe nas linhas de X."""
    xs = []
    for i, (ini, f) in enumerate(partes):
        xs += serie('X', A, ini, partes[i + 1][0] - UM if i + 1 < len(partes) else fim, f)
    if muda:
        muda({l['data']: l for l in xs})
    di = xs + serie('N1', B, partes[0][0], fim, padrao) + serie('N2', C, partes[0][0], fim, n2)
    return di, [cad('X', A, -10.0, trocas=[(p[0], 'local') for p in partes[1:]]), cad('N1', B, -10.1), cad('N2', C, -10.2)]


R18 = copy.deepcopy(REGRAS)
R18['deslocamento']['sorteios'] = 200                                                  # SÓ DE TESTE: o padrão não depende deles
T1, T2 = date(2003, 1, 1), date(2005, 1, 1)


def conta(datas, leituras):
    return [{'estação': 'X', 'rede': A, 'datas_sem_valor': datas, 'leituras_retiradas': leituras}] if datas else []


def confere_18a(M, partes, fim, sem_valor, leituras, deslocamentos, muda=None, n2=padrao):
    """Roda e confere: os deslocamentos dos trechos, as datas que ficam sem valor, a contagem, o aviso e o resto da série."""
    di, ca = emendas(partes, fim, muda, n2)
    s = M.deslocamento(di, ca, R18)
    desl = [t['deslocamento'] for t in s['trechos'] if t['estação'] == 'X']
    assert desl == deslocamentos, desl
    linhas = [l for l in s['diario'] if l['estação'] == 'X']
    datas = [l['data'] for l in linhas]
    assert len(set(datas)) == len(datas), f'data repetida: {sorted(d for d in datas if datas.count(d) > 1)[:4]}'
    ini = [p[0] for p in partes] + [fim + UM]
    esp = {}
    for i, k in enumerate(deslocamentos):
        for l in di:
            if l['estação'] == 'X' and ini[i] <= l['data'] < ini[i + 1] and k is not None and l['valor'] is not None:
                esp.setdefault(l['data'] + timedelta(days=k), []).append(l['valor'])
    assert sorted(d for d, v in esp.items() if len(v) > 1) == sorted(sem_valor), 'o caso não é o que diz'
    got = {l['data']: l['valor'] for l in linhas if l['valor'] is not None}
    vazias = {l['data'] for l in linhas if l['valor'] is None}
    assert got == {d: v[0] for d, v in esp.items() if len(v) == 1}, 'as outras datas mudaram'
    assert set(sem_valor) <= vazias, 'a data da emenda tem de ficar numa linha só, sem valor'
    assert s['datas_repetidas'] == conta(len(sem_valor), leituras), s['datas_repetidas']
    av = [a for a in s['avisos'] if '18-A' in a]
    assert len(av) == (1 if sem_valor else 0), av
    if av:
        assert av[0].startswith(f'{A}:X') and f' {len(sem_valor)} data' in av[0] and f' {leituras} leituras' in av[0], av
    return s


@caso('DS-16', '18-A: 1º trecho com +1 e 2º com 0: a data da emenda fica sem valor, as outras ficam iguais, e saem o aviso e a contagem '
               '1  [22/12/2026]')
def ds16(M):
    confere_18a(M, [(D0, X_ADIANTADO), (T1, padrao)], D1 + 365 * UM, [T1], 2, [1, 0])


@caso('DS-17', '18-A: 1º trecho com 0 e 2º com −1: o mesmo, na véspera  [22/12/2026]')
def ds17(M):
    confere_18a(M, [(D0, padrao), (T1, X_ATRASADO)], D1 + 365 * UM, [T1 - UM], 2, [0, -1])


@caso('DS-18', '18-A: 1º trecho com +1 e 2º com −1: duas datas sem valor  [22/12/2026]')
def ds18(M):
    confere_18a(M, [(D0, X_ADIANTADO), (T1, X_ATRASADO)], D1 + 365 * UM, [T1 - UM, T1], 4, [1, -1])


@caso('DS-19', '18-A: −1 e +1 (sobra um buraco) e os dois trechos com o mesmo deslocamento: nada sai, sem aviso e sem contagem  '
               '[22/12/2026]')
def ds19(M):
    confere_18a(M, [(D0, X_ATRASADO), (T1, X_ADIANTADO)], D1 + 365 * UM, [], 0, [-1, 1])
    confere_18a(M, [(D0, X_ADIANTADO), (T1, X_ADIANTADO)], D1 + 365 * UM, [], 0, [1, 1])


@caso('DS-20', '18-A: três trechos (+1, 0 e −1): a contagem soma as duas emendas  [22/12/2026]')
def ds20(M):
    confere_18a(M, [(D0, X_ADIANTADO), (T1, padrao), (T2, X_ATRASADO)], T2 + 730 * UM, [T1, T2 - UM], 4, [1, 0, -1])


@caso('DS-21', '18-A: linha sem valor não é leitura: com uma das duas sem valor, fica a que tem, numa linha só; com as duas sem valor, '
               'fica no máximo uma linha; nos três, sem aviso nem contagem  [22/12/2026]')
def ds21(M):
    for vazias in ([T1], [T1 - UM], [T1 - UM, T1]):
        def tira(xs, vazias=vazias):
            for d in vazias:
                xs[d]['valor'] = None
        s = confere_18a(M, [(D0, X_ADIANTADO), (T1, padrao)], D1 + 365 * UM, [], 0, [1, 0], muda=tira)
        em = [l for l in s['diario'] if l['estação'] == 'X' and l['data'] == T1]
        assert len(em) <= 1 and (len(vazias) == 2 or (len(em) == 1 and em[0]['valor'] is not None)), (vazias, em)


@caso('DS-22', '18-A: trecho de um dia só entre um +1 e um −1: as três leituras da mesma data saem, e a data conta uma vez  '
               '[22/12/2026]')
def ds22(M):
    confere_18a(M, [(D0, X_ADIANTADO), (T1, padrao), (T1 + UM, X_ATRASADO)], D1 + 365 * UM, [T1], 3, [1, 0, -1])


@caso('DS-23', '18-A: o trecho que sai como "defasagem" não põe leitura em data nenhuma: a emenda com ele não tira nada  [22/12/2026]')
def ds23(M):
    confere_18a(M, [(D0, X_ADIANTADO), (T1, X_ADIANTADO)], D1 + 365 * UM, [], 0, [1, None],
                n2=lambda d: padrao(d) if d < T1 else padrao(d + 2 * UM))


@caso('DS-24', '18-A: as variáveis do ar e a entrada não mudam; com `alvos`, a mesma contagem e os mesmos avisos da rodada inteira  '
               '[22/12/2026]')
def ds24(M):
    di, ca = emendas([(D0, X_ADIANTADO), (T1, padrao)], D1 + 365 * UM)
    di += serie('X', A, T1 - 3 * UM, T1 + 3 * UM, padrao, var=TX)
    antes = copy.deepcopy((di, ca, R18))
    s = M.deslocamento(di, ca, R18)
    assert (di, ca, R18) == antes, 'a entrada mudou'
    assert [l for l in s['diario'] if l['variável'] == TX] == [l for l in di if l['variável'] == TX], 'as variáveis do ar mudaram'
    so, outras = M.deslocamento(di, ca, R18, alvos={(A, 'X')}), M.deslocamento(di, ca, R18, alvos={(B, 'N1')})
    assert so['datas_repetidas'] == s['datas_repetidas'] == conta(1, 2) and so['avisos'] == s['avisos'], (so['avisos'], s['avisos'])
    assert precip(so, 'X') == precip(s, 'X') and outras['datas_repetidas'] == [], outras['datas_repetidas']


@caso('DS-25', '18-A: de ponta a ponta, o normais_d39.py não para mais com "linha repetida", e o mês da emenda não vale (custo declarado)  '
               '[22/12/2026]')
def ds25(M):
    import normais_d39 as N
    di, ca = emendas([(D0, X_ADIANTADO), (T1, padrao)], date(2004, 12, 31))
    s = M.deslocamento(di, ca, R18)
    rn = {'normais': {'ano_inicial': 2002, 'ano_final': 2004, 'anos_válidos_mínimos': 1, 'dia_chuvoso_acima_de_mm': 0.1,
                      'dias_chuvosos_mínimos': 1}, 'mês_válido_dias_mínimos_variáveis_do_ar': 25}             # SÓ DE TESTE
    n = {x['mês']: x['anos_válidos'] for x in N.normais([l for l in s['diario'] if l['estação'] == 'X'], P, rn)['normais']}
    assert n == {m: 2 if m == 1 else 3 for m in range(1, 13)}, n


@caso('DS-26', '18-A e PC-1 (l.448): a data que ficou sem valor não é dia ausente do arquivo: depois de uma emenda de +1 com −1, o valor '
               'alto do dia seguinte não vira "acumulado" no QC; com os dois dias ausentes no arquivo, vira  [22/12/2026]')
def ds26(M):
    import random
    import qc_d39 as Q
    import teste_qc_d39 as TQ
    g, fim = random.Random(3), D1 + 365 * UM
    v = {D0 + i * UM: 0.0 if g.random() < 0.5 else round(0.6 + g.expovariate(0.1), 1) for i in range(-3, (fim - D0).days + 4)}
    v.update({T1 + i * UM: 0.0 for i in range(-3, 4)})
    v[T1 + UM] = 120.0                                                                 # o dia seguinte às duas datas da emenda
    di = (serie('X', A, D0, T1 - UM, lambda d: v[d + UM]) + serie('X', A, T1, fim, lambda d: v[d - UM])
          + serie('N1', B, D0, fim, v.get) + serie('N2', C, D0, fim, v.get) + serie('N3', C, D0, fim, v.get))
    ca = [dict(cad(e, r, la, trocas=[(T1, 'local')] if e == 'X' else ()), altitude=100.0, guardada=False)
          for e, r, la in (('X', A, -10.0), ('N1', B, -10.1), ('N2', C, -10.2), ('N3', C, -10.15))]
    s = M.deslocamento(di, ca, R18)
    assert s['datas_repetidas'] == conta(2, 4), s['datas_repetidas']

    def acumulados(diario):
        ls = [dict(l, status_ana=None, horas_com_dado=None) for l in diario]
        return [m['data_inicial'] for m in Q.qc(ls, copy.deepcopy(ca), TQ.REGRAS) if m['estação'] == 'X' and m['teste'] == 'acumulado']
    assert acumulados(s['diario']) == [], acumulados(s['diario'])
    ausentes = [l for l in s['diario'] if l['estação'] != 'X' or l['data'] not in (T1 - UM, T1)]
    assert acumulados(ausentes) == [T1 + UM], 'o caso não exerce a PC-1'


@caso('DS-27', '18-A: duas estações com data repetida: a tabela e os avisos na ordem (rede, código), seja qual for a ordem da entrada  '
               '[22/12/2026]')
def ds27(M):
    di, ca = emendas([(D0, X_ADIANTADO), (T1, padrao)], D1 + 365 * UM)
    di = [dict(l, **{'estação': 'Z'}) for l in di if l['estação'] == 'X'] + di          # Z vem antes na entrada e, na de volume, no grupo
    ca = ca + [dict(ca[0], **{'estação': 'Z', 'latitude': -10.05})]
    s = M.deslocamento(di, ca, R18)
    assert [(x['estação'], x['datas_sem_valor']) for x in s['datas_repetidas']] == [('X', 1), ('Z', 1)], s['datas_repetidas']
    assert [a.split(': ')[0] for a in s['avisos'] if '18-A' in a] == [f'{A}:X', f'{A}:Z'], s['avisos']


@caso('DS-28', '18-A: datas fora de ordem depois do deslocamento, sem nenhuma repetida: nada sai  [22/12/2026]')
def ds28(M):
    di, ca = emendas([(D0, X_ADIANTADO), (T1, X_ATRASADO)], D1 + 365 * UM)
    di = [l for l in di if l['estação'] != 'X' or l['data'] not in (T1 - 2 * UM, T1 + UM)]          # ficam só T1 → T1 − 1 e T1 − 1 → T1
    s = M.deslocamento(di, ca, R18)
    assert [t['deslocamento'] for t in s['trechos'] if t['estação'] == 'X'] == [1, -1], s['trechos']
    x = [l['data'] for l in s['diario'] if l['estação'] == 'X']
    assert len(set(x)) == len(x) == len([l for l in di if l['estação'] == 'X']) and x != sorted(x), 'o caso não é o que diz'
    assert s['datas_repetidas'] == [] and not any('18-A' in a for a in s['avisos']), s['datas_repetidas']


# [23/12/2026] marca 'não_é_vizinha' (E4-A), pelo comando do responsável de 23/12/2026 10:33:19 UTC
@caso('DS-29', 'E4-A: a marcada não é vizinha na DS-1 (mesmos dados do DS-13; marca vazia = sem marca); ela própria é '
               'corrigida pelas vizinhas, e não é guardada  [23/12/2026]')
def ds29(M):
    di = serie('X', A, D0, D1, X_ADIANTADO) + serie('N1', B, D0, D1, padrao) + serie('N2', C, D0, D1, padrao)
    for marca, res, n in ((True, 'rede', 1), (False, 'corrigido', 2), (None, 'corrigido', 2), (float('nan'), 'corrigido', 2),
                          ('', 'corrigido', 2), ('nan', 'corrigido', 2)):
        ca = [cad('X', A, -10.0), cad('N1', B, -10.1), dict(cad('N2', C, -10.2), **{'não_é_vizinha': marca})]
        t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
        assert (t['resultado'], t['vizinhas_válidas']) == (res, n), (marca, t)
    ca = [dict(cad('X', A, -10.0), **{'não_é_vizinha': True}), cad('N1', B, -10.1), cad('N2', C, -10.2)]
    t = trecho(M.deslocamento(di, ca, REGRAS), 'X')
    assert (t['resultado'], t['vizinhas_válidas']) == ('corrigido', 2), t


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
