# [21/12/2026] Teste sintético do encadeamento das etapas da fase 1 do D39, escrito ANTES do código (regra 5), pelo
# "pode" do responsável de 21/12/2026 21:46:23 UTC, item (3): "Encadeamento das etapas do D39 (coordenada →
# duplicatas → janela → qc → tamanho → limites → validação), com a parada da OD-2 e a "guardada" como entrada, sem o
# sorteio; rodando só com dados sintéticos; registro e diário". Sem Earth Engine, sem rede, sem gravar nada.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_encadeamento_d39.py  (saída 0 só se todos passarem)
#
# O que se confere: a ordem das etapas e o que passa de uma para a outra, com cada etapa trocada por uma etapa de teste
# que registra a chamada (o que cada etapa faz já tem teste próprio: admissao, duplicatas, deslocamento, qc, limites,
# cv). Fontes: §2b.2 itens 1 a 5 (PROTOCOLO_D39 l.56-71) e OT-1 (ordem: coordenada, duplicatas, janela do dia com o
# deslocamento; RASCUNHO_EMENDA3_D39.md l.392); OD-2 (l.435: com par "A_DECIDIR", a rodada para antes de qc());
# SR-1 (l.611: as séries retiradas saem); DS-1 e notas de 21/12 (só a precipitação); itens 5 a 9 e 10 (qc e tamanho
# mínimo; tiram os dias com as ações de regras['tamanho_mínimo']['ações_que_tiram_o_dia']); RG-11 e DB-3 (a rede
# guardada nunca entra; dobras com a guardada dada); VA-1 e IN-2 (validação por concorrente e decidir()).
# [21/12/2026, nota datada] EN-5 reescrito depois da revisão do decisor-sab (1 ❌: com "rede|código" já nas duplicatas,
# os pares da escolha 3 do regras, com os códigos crus, deixariam de casar e parariam na OD-2), ANTES da correção.
# [21/12/2026, nota datada] EN-6 refeito e EN-7 e EN-8 novos pelo "pode" do responsável de 21/12/2026 23:18:49 UTC, item
# (6) (escolha (b), 9bfc88d: nas automáticas do INMET, o rótulo da hora marca o fim do intervalo), ANTES do código
# (regra 5): com a escolha fixada, a janela das automáticas deixa de ser dependência. As duplicatas seguem com o diário
# nominal (DE-1); depois delas, as linhas das automáticas são trocadas pelas de entradas['janela_das_automáticas']
# (leitura_d39.py); sem essa entrada, a rodada para (⚠ da revisão de 21/12: "tem de virar parada").
# [21/12/2026, nota datada] EN-9 acrescentado e EN-6 com a janela vazia depois da revisão do decisor-sab do item (6) (1
# ❌: a MH-1, D39 l.397-399, só era aplicada no qc, depois do deslocamento, e o dia com menos de 22 horas entrava na
# DS-1), ANTES da correção do código.
# [22/12/2026, nota datada] EN-10 a EN-16 novos pelo "pode" do responsável de 22/12/2026 10:13:33 UTC, item (23)
# ("Código, com teste antes: tirar da grade as gêmeas a até 1 km das guardadas (RG-6) e as 6 estações de teste"), ANTES
# do código (regra 5). RG-6 (l.632: "nenhuma gêmea a ≤ 1 km de estação guardada fica na grade") e escolha (e) de 21/12
# 23:41:05 UTC (5 estações de teste pela tabela das camadas, a 01547112 pelo código). O REGRAS e as entradas ganharam as
# chaves novas; os casos EN-1 a EN-9 não mudaram no que conferem.
# [22/12/2026, nota datada] EN-17 acrescentado depois da revisão do decisor-sab do item (23) (1 ❌: nenhum caso pegava a
# volta da gêmea pela janela das automáticas); o código já passava e não mudou por causa dele.
# [22/12/2026, nota datada] EN-18 a EN-21 novos pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item (27) ("a
# correção da decisão 16 (a estação guardada não serve de vizinha na DS-1; a rodada para se a rede guardada vier ausente ou
# vazia; aviso quando nenhuma estação de teste for achada)"), ANTES do código (regra 5). RG-11 (l.634) e GQ-1 (l.644). Os
# casos EN-1 a EN-17 não mudaram; o `deslocamento` das etapas de teste passou a guardar as estações com a marca.
#   Chaves novas: regras['estações_de_teste'] = {'códigos': [(rede, código)], 'operadoras': {rede: [nomes]}};
#   regras['rede_guardada']['distância_máxima_do_sítio_km'] e regras['raio_da_terra_km'] (as mesmas dos limites). Saída:
#   etapas['estações_de_teste'] e etapas['gêmeas_da_guardada'].
# Contrato (leitura declarada, ⚠): fase1(entradas, regras, etapas=None) com entradas = {'diario', 'cadastro',
#   'fichas', 'vento_medido', 'janela_das_automáticas' (leitura_d39.py; no formato do 'diario'), 'coordenadas' [{'estação', 'rede', 'dentro_do_brasil', 'distância_à_divisa_km'}],
#   'guardada' (no formato da saída de rede_guardada(): {'guardados': [{'estações': [...]}]})}; regras['concorrentes']
#   = [{'variável', 'nome', 'método', 'candidatos'}] (a referência com nome 'referência'); etapas = {nome: função} para
#   trocar 'coordenada', 'duplicatas', 'deslocamento', 'qc', 'tamanho_mínimo', 'dobras', 'validação' e 'decidir'.
#   Saída: {'estado': 'completo' ou 'parado', 'parada', 'etapas': {saída de cada etapa}, 'avisos', 'dependências'}.
import copy
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

P, TX = 'precipitação', 'temperatura máxima do ar'
D = date(2001, 1, 1)
ORDEM = []
REGRAS = {'horas_mínimas_do_dia': 22, 'tamanho_mínimo': {'ações_que_tiram_o_dia': ['reprovado', 'retirado']},
          'estações_de_teste': {'códigos': [('ANA telemétrica', '01547112')],
                                'operadoras': {'ANA telemétrica': ['Entidade_Teste']}},
          'rede_guardada': {'distância_máxima_do_sítio_km': 1.0}, 'raio_da_terra_km': 6371.0,
          'concorrentes': [{'variável': P, 'nome': 'referência', 'método': 'IDW', 'candidatos': [{}]},
                           {'variável': P, 'nome': 'ADW', 'método': 'ADW', 'candidatos': [{}]}]}


def lin(est, rede, var, d, v):
    return {'estação': est, 'rede': rede, 'data': d, 'variável': var, 'valor': v, 'status_ana': None,
            'horas_com_dado': None}


def entradas(codigos_repetidos=False, sem_coord=False):
    b = 'S1' if codigos_repetidos else 'S2'
    di = [lin('S1', 'ANA convencional', P, D, 1.0), lin(b, 'INMET convencional', P, D, 2.0),
          lin(b, 'INMET convencional', TX, D, 30.0), lin('S3', 'GHCN-Daily', P, D, 3.0),
          lin('S4', 'ANA convencional', P, D, 4.0)]
    ca = [{'estação': e, 'rede': r, 'latitude': -10.0 - i, 'longitude': -50.0, 'trocas_de_metadado': []}
          for i, (e, r) in enumerate([('S1', 'ANA convencional'), (b, 'INMET convencional'), ('S3', 'GHCN-Daily'),
                                      ('S4', 'ANA convencional')])]
    co = [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': c['estação'] != 'S4',
           'distância_à_divisa_km': 80.0 if c['estação'] == 'S4' else 0.0} for c in ca]
    if sem_coord:
        co = co[:-1]
    return {'diario': di, 'cadastro': ca, 'fichas': [], 'vento_medido': [], 'coordenadas': co,
            'guardada': {'guardados': [{'estações': ['S3']}]}}


def etapas(a_decidir=False, retirar=None, reprovar=None, fora_do_tamanho=None):
    def coordenada(estacoes, regras):
        ORDEM.append(('coordenada', sorted(e['estação'] for e in estacoes)))
        return [{'estação': e['estação'], 'admitida': e['dentro_do_brasil'] or e['distância_à_divisa_km'] <= 50}
                for e in estacoes]

    def duplicatas(diario, cadastro, fichas, vento, regras):
        ORDEM.append(('duplicatas', sorted({l['estação'] for l in diario})))
        par = [{'fonte_original': 'A_DECIDIR' if a_decidir else 'INMET convencional'}]
        ret = [{'estação': e, 'rede': r, 'variável': v, 'data_inicial': D, 'data_final': D, 'teste': 'duplicatas',
                'ação': 'reprovado', 'código': 'duplicata', 'marcado_por': 'x'} for e, r, v in (retirar or [])]
        return {'séries_retiradas': ret, 'pareamento': par, 'contagens': []}

    def deslocamento(diario, cadastro, regras):
        ORDEM.append(('deslocamento', sorted({l['estação'] for l in diario}),
                      sorted((c['rede'], c['estação']) for c in cadastro if c.get('guardada'))))
        return {'diario': [dict(l) for l in diario], 'trechos': [], 'marcas': [], 'avisos': ['aviso do deslocamento']}

    def qc(diario, cadastro, regras):
        ORDEM.append(('qc', sorted({l['estação'] for l in diario}), sorted(c['estação'] for c in cadastro),
                      sorted(c['estação'] for c in cadastro if c.get('guardada'))))
        return [{'estação': e, 'variável': v, 'data_inicial': D, 'data_final': D, 'teste': 'faixa', 'ação': 'reprovado',
                 'código': 'faixa', 'marcado_por': ''} for e, v in (reprovar or [])]

    def tamanho_minimo(diario, marcas, regras):
        ORDEM.append(('tamanho_mínimo', len(marcas)))
        return [{'estação': l['estação'], 'variável': l['variável'], 'anos_civis_válidos': 1,
                 'entra_na_grade': (l['estação'], l['variável']) not in (fora_do_tamanho or [])} for l in diario]

    def dobras(cadastro, guardada, regras):
        ORDEM.append(('dobras', sorted(c['estação'] for c in cadastro), guardada))
        fora = {x for g in guardada['guardados'] for x in g['estações']}
        return {'grupo': {c['estação']: 0 for c in cadastro if c['estação'] not in fora}, 'sítios': []}

    def validacao(diario, cadastro, dob, var, nome, metodo, candidatos, regras, modo='blocos', prever=None):
        ORDEM.append(('validação', nome, var, sorted({l['estação'] for l in diario}), sorted(dob['grupo'])))
        return {'erros': [{'variável': var, 'método': nome, 'estação': e, 'latitude': 0, 'longitude': 0,
                           'região': None, 'data': D, 'erro': 1.0} for e in sorted(dob['grupo'])],
                'escolhas': [], 'candidato_da_grade': 0}

    def decidir(erros, regras):
        ORDEM.append(('decidir', sorted({e['método'] for e in erros})))
        return [{'variável': P, 'concorrente': 'ADW', 'veredito': 'referência'}]

    return {'coordenada': coordenada, 'duplicatas': duplicatas, 'deslocamento': deslocamento, 'qc': qc,
            'tamanho_mínimo': tamanho_minimo, 'dobras': dobras, 'validação': validacao, 'decidir': decidir}


CASOS = []


def caso(ident, pontos):
    def deco(fn):
        CASOS.append((ident, pontos, fn))
        return fn
    return deco


def nomes():
    return [o[0] for o in ORDEM]


@caso('EN-1', 'ordem das etapas; S4 (fora do Brasil a 80 km) sai na coordenada; a guardada (S3) vai ao qc e às dobras e '
              'não é validada; decidir recebe referência e concorrente')
def en1(M):
    s = M.fase1(entradas(), REGRAS, etapas())
    assert s['estado'] == 'completo' and s['parada'] is None, s
    assert nomes() == ['coordenada', 'duplicatas', 'deslocamento', 'qc', 'tamanho_mínimo', 'dobras', 'validação',
                       'validação', 'decidir'], nomes()
    assert ORDEM[1][1] == ['S1', 'S2', 'S3'], ORDEM[1]                       # S4 fora antes das duplicatas
    assert ORDEM[3][3] == ['S3'], ORDEM[3]                                   # guardada marcada no cadastro do qc
    assert ORDEM[5][2] == {'guardados': [{'estações': ['S3']}]}, ORDEM[5]
    assert ORDEM[6][1:3] == ('referência', P) and ORDEM[6][4] == ['S1', 'S2'], ORDEM[6]
    assert ORDEM[8][1] == ['ADW', 'referência'], ORDEM[8]
    assert 'aviso do deslocamento' in s['avisos'], s['avisos']
    assert set(s['etapas']) >= {'coordenada', 'duplicatas', 'deslocamento', 'qc', 'tamanho_mínimo', 'dobras',
                                'validação', 'decidir'}, sorted(s['etapas'])


@caso('EN-2', 'OD-2: par "A_DECIDIR" para a rodada antes do qc')
def en2(M):
    s = M.fase1(entradas(), REGRAS, etapas(a_decidir=True))
    assert s['estado'] == 'parado' and 'OD-2' in s['parada'], s
    assert nomes() == ['coordenada', 'duplicatas'], nomes()


@caso('EN-3', 'estação sem coordenada conferida (dentro do Brasil e distância à divisa): para antes das duplicatas')
def en3(M):
    s = M.fase1(entradas(sem_coord=True), REGRAS, etapas())
    assert s['estado'] == 'parado' and 'coordenada' in s['parada'] and 'S4' in s['parada'], s
    assert nomes() == [], nomes()


@caso('EN-4', 'séries retiradas pelas duplicatas (SR-1) saem antes do deslocamento; dias reprovados pelo qc saem antes do '
              'tamanho e da validação; o que não atinge o tamanho mínimo não é validado')
def en4(M):
    e = etapas(retirar=[('S2', 'INMET convencional', P)], reprovar=[('S1', P)], fora_do_tamanho=[])
    s = M.fase1(entradas(), REGRAS, e)
    assert ORDEM[2][1] == ['S1', 'S2', 'S3'], ORDEM[2]                        # S2 segue pela temperatura
    val = [o for o in ORDEM if o[0] == 'validação']
    assert val[0][3] == ['S3'], val                                           # S1 reprovada, S2 retirada, S3 guardada
    ORDEM.clear()
    s = M.fase1(entradas(), REGRAS, etapas(fora_do_tamanho=[('S1', P)]))
    val = [o for o in ORDEM if o[0] == 'validação']
    assert val[0][3] == ['S2', 'S3'], val


@caso('EN-5', 'códigos repetidos entre redes: coordenada, duplicatas e deslocamento com o código cru (eles usam (rede, '
              'código), e os pares da escolha 3 do regras seguem casando); do qc em diante, "rede|código", com aviso')
def en5(M):
    s = M.fase1(entradas(codigos_repetidos=True), REGRAS, etapas())
    assert ORDEM[1][1] == ['S1', 'S3'] and ORDEM[2][1] == ['S1', 'S3'], ORDEM[:3]
    assert ORDEM[3][1] == ['ANA convencional|S1', 'GHCN-Daily|S3', 'INMET convencional|S1'], ORDEM[3]
    assert ORDEM[3][3] == ['GHCN-Daily|S3'], ORDEM[3]
    assert any('repetidos' in a for a in s['avisos']), s['avisos']


def com_automatica(janela=True):
    ent = entradas()
    ent['diario'] += [lin('A001', 'INMET automática', P, D, 5.0), lin('A001', 'INMET automática', TX, D, 31.0)]
    ent['cadastro'].append({'estação': 'A001', 'rede': 'INMET automática', 'latitude': -9.0, 'longitude': -50.0,
                            'trocas_de_metadado': []})
    ent['coordenadas'].append({'estação': 'A001', 'rede': 'INMET automática', 'dentro_do_brasil': True,
                               'distância_à_divisa_km': 0.0})
    if janela:
        ent['janela_das_automáticas'] = [lin('A001', 'INMET automática', P, D + timedelta(days=1), 7.0),
                                         lin('A001', 'INMET automática', TX, D, 32.0)]
    return ent


def guarda_linhas(e):
    """Etapas de teste que guardam as linhas das automáticas que duplicatas e deslocamento recebem."""
    visto = {}
    for nome in ('duplicatas', 'deslocamento'):
        def f(diario, *a, _nome=nome, _f=e[nome]):
            visto[_nome] = sorted((l['variável'], l['data'], l['valor']) for l in diario
                                  if l['rede'] == 'INMET automática')
            return _f(diario, *a)
        e[nome] = f
    return visto


@caso('EN-6', 'automáticas no diário sem a janela da escolha 1 na entrada: a rodada para depois das duplicatas e antes '
              'do deslocamento  [21/12/2026, 23:18:49 UTC, item (6)]')
def en6(M):
    for j in ('ausente', None, []):
        ORDEM.clear()
        ent = com_automatica(janela=False)
        if j != 'ausente':
            ent['janela_das_automáticas'] = j
        s = M.fase1(ent, REGRAS, etapas())
        assert s['estado'] == 'parado' and 'automáticas' in s['parada'], s
        assert nomes() == ['coordenada', 'duplicatas'], nomes()


@caso('EN-7', 'a janela entra depois das duplicatas: elas veem o diário nominal, e o deslocamento, a janela da escolha 1; '
              'sem dependência da janela; a entrada não muda  [21/12/2026, 23:18:49 UTC, item (6)]')
def en7(M):
    ent = com_automatica()
    copia = copy.deepcopy(ent)
    e = etapas()
    visto = guarda_linhas(e)
    s = M.fase1(ent, REGRAS, e)
    assert ent == copia, 'a entrada mudou'
    assert s['estado'] == 'completo', s
    assert visto['duplicatas'] == [(P, D, 5.0), (TX, D, 31.0)], visto
    assert visto['deslocamento'] == [(P, D + timedelta(days=1), 7.0), (TX, D, 32.0)], visto
    assert ORDEM[2][1] == ['A001', 'S1', 'S2', 'S3'], ORDEM[2]              # as outras redes seguem
    assert not any('automáticas' in d for d in s['dependências']), s['dependências']


@caso('EN-8', 'a série das automáticas retirada pelas duplicatas sai inteira também da janela (SR-1: a série inteira '
              'daquela variável); automática fora do Brasil não volta pela janela  [21/12/2026, 23:18:49 UTC, item (6)]')
def en8(M):
    e = etapas(retirar=[('A001', 'INMET automática', P)])
    visto = guarda_linhas(e)
    s = M.fase1(com_automatica(), REGRAS, e)
    assert s['estado'] == 'completo' and visto['deslocamento'] == [(TX, D, 32.0)], visto
    ent = com_automatica()
    ent['coordenadas'][-1].update({'dentro_do_brasil': False, 'distância_à_divisa_km': 90.0})
    e = etapas()
    visto = guarda_linhas(e)
    s = M.fase1(ent, REGRAS, e)
    assert s['estado'] == 'completo' and visto['deslocamento'] == [], visto


@caso('EN-9', 'MH-1 na janela das automáticas antes do deslocamento: o valor com 21 horas sai, com aviso; o com 22 fica '
              ' [21/12/2026, 23:18:49 UTC, item (6), depois da revisão]')
def en9(M):
    ent = com_automatica()
    ent['janela_das_automáticas'][0]['horas_com_dado'] = 21
    ent['janela_das_automáticas'][1]['horas_com_dado'] = 22
    e = etapas()
    visto = guarda_linhas(e)
    s = M.fase1(ent, REGRAS, e)
    assert s['estado'] == 'completo' and visto['deslocamento'] == [(TX, D, 32.0)], visto
    assert any('menos de 22 horas' in a and a.startswith('janela das automáticas: 1 ') for a in s['avisos']), s['avisos']


def acrescenta(ent, est, rede, lat, lon, operadora='', coord=True, var=P):
    ent['diario'].append(lin(est, rede, var, D, 9.0))
    ent['cadastro'].append({'estação': est, 'rede': rede, 'latitude': lat, 'longitude': lon, 'operadora': operadora,
                            'trocas_de_metadado': []})
    if coord:
        ent['coordenadas'].append({'estação': est, 'rede': rede, 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0})


@caso('EN-10', 'as estações de teste (pelo código e pela operadora) saem antes de tudo, mesmo sem coordenada conferida; o '
               'mesmo código noutra rede fica  [22/12/2026, item (23)]')
def en10(M):
    ent = entradas()
    acrescenta(ent, '01547112', 'ANA telemétrica', -15.0, -47.0, 'ADASA-DF', coord=False)
    acrescenta(ent, 'T1', 'ANA telemétrica', -16.0, -47.0, ' Entidade_Teste ', coord=False)
    acrescenta(ent, 'T2', 'ANA telemétrica', -17.0, -47.0, 'ADASA-DF')
    acrescenta(ent, 'T1', 'ANA convencional', -18.0, -47.0, 'Entidade_Teste')
    copia = copy.deepcopy(ent)
    s = M.fase1(ent, REGRAS, etapas())
    assert ent == copia, 'a entrada mudou'
    assert s['estado'] == 'completo', s
    assert ORDEM[0][1] == ['S1', 'S2', 'S3', 'S4', 'T1', 'T2'], ORDEM[0]
    assert ORDEM[1][1] == ['S1', 'S2', 'S3', 'T1', 'T2'], ORDEM[1]
    assert s['etapas']['estações_de_teste'] == [('ANA telemétrica', '01547112'), ('ANA telemétrica', 'T1')], s['etapas']
    assert any('estações de teste' in a and ' 2 ' in a for a in s['avisos']), s['avisos']


@caso('EN-11', "sem regras['estações_de_teste'], a rodada para antes de tudo  [22/12/2026, item (23)]")
def en11(M):
    s = M.fase1(entradas(), {k: v for k, v in REGRAS.items() if k != 'estações_de_teste'}, etapas())
    assert s['estado'] == 'parado' and 'estações de teste' in s['parada'], s
    assert nomes() == [], nomes()


@caso('EN-12', 'RG-6: a gêmea a até 1 km da guardada (S3, −12; −50), de qualquer rede, sai da grade; as duplicatas ainda a '
               'veem; a de 1,2 km fica; a guardada segue no qc e nas dobras  [22/12/2026, item (23)]')
def en12(M):
    # 1° de latitude = 111,195 km (raio de 6.371,0 km): 0,0089° = 0,990 km; 0,0108° = 1,201 km.
    # 1° de longitude a −12° = 111,195 × cos(12°) = 108,765 km: 0,0091° = 0,990 km.
    ent = entradas()
    acrescenta(ent, 'G1', 'ANA convencional', -12.0089, -50.0)
    acrescenta(ent, 'G2', 'ANA telemétrica', -12.0, -50.0091)
    acrescenta(ent, 'G3', 'INMET convencional', -12.0108, -50.0, var=TX)
    acrescenta(ent, 'G4', 'ANA convencional', -12.0178, -50.0)               # a 0,990 km da G1, a 1,979 km da S3
    s = M.fase1(ent, REGRAS, etapas())
    assert s['estado'] == 'completo', s
    assert ORDEM[1][1] == ['G1', 'G2', 'G3', 'G4', 'S1', 'S2', 'S3'], ORDEM[1]
    assert ORDEM[2][1] == ['G3', 'G4', 'S1', 'S2', 'S3'], ORDEM[2]
    assert ORDEM[3][1] == ['G3', 'G4', 'S1', 'S2', 'S3'] and ORDEM[3][3] == ['S3'], ORDEM[3]
    assert ORDEM[3][2] == ['G3', 'G4', 'S1', 'S2', 'S3'], ORDEM[3]           # fora também do cadastro do qc
    assert ORDEM[5][1] == ['G3', 'G4', 'S1', 'S2', 'S3'], ORDEM[5]
    assert ORDEM[6][4] == ['G3', 'G4', 'S1', 'S2'], ORDEM[6]
    g = s['etapas']['gêmeas_da_guardada']
    assert [(x['rede'], x['estação'], x['guardada']) for x in g] == [
        ('ANA convencional', 'G1', 'GHCN-Daily|S3'), ('ANA telemétrica', 'G2', 'GHCN-Daily|S3')], g
    assert abs(g[0]['dist_km'] - 0.9896) < 0.001 and abs(g[1]['dist_km'] - 0.9898) < 0.001, g
    assert any('gêmeas' in a and ' 2 ' in a for a in s['avisos']), s['avisos']


@caso('EN-13', 'RG-6 com código repetido entre redes: sai só a gêmea, e não a estação de mesmo código longe; duas '
               'guardadas a até 1 km uma da outra (mesmo sítio) não saem  [22/12/2026, item (23)]')
def en13(M):
    ent = entradas(codigos_repetidos=True)                                   # S1 na ANA (−10) e no INMET (−11)
    acrescenta(ent, 'S3', 'ANA convencional', -12.005, -50.0)                # gêmea da GHCN-Daily|S3
    acrescenta(ent, 'V1', 'INMET convencional', -12.003, -50.0)              # do mesmo sítio, também guardada
    ent['guardada'] = {'guardados': [{'estações': ['GHCN-Daily|S3', 'V1']}]}
    s = M.fase1(ent, REGRAS, etapas())
    assert s['estado'] == 'completo', s
    assert ORDEM[3][1] == ['ANA convencional|S1', 'GHCN-Daily|S3', 'INMET convencional|S1',
                           'INMET convencional|V1'], ORDEM[3]
    assert ORDEM[3][3] == ['GHCN-Daily|S3', 'INMET convencional|V1'], ORDEM[3]
    assert [(x['rede'], x['estação']) for x in s['etapas']['gêmeas_da_guardada']] == [('ANA convencional', 'S3')], s


@caso('EN-14', 'guardada sem linha no cadastro (ou "rede|código" que não existe): a rodada para antes de tudo; sem isso, a '
               'guardada ou a gêmea dela poderia entrar na grade em silêncio  [22/12/2026, item (23)]')
def en14(M):
    for x in ('S9', 'INMET convencional|S9', 'GHCN-Daily|S1'):
        ORDEM.clear()
        ent = entradas()
        ent['guardada'] = {'guardados': [{'estações': ['S3', x]}]}
        s = M.fase1(ent, REGRAS, etapas())
        assert s['estado'] == 'parado' and 'guardada' in s['parada'] and x in s['parada'], (x, s)
        assert nomes() == [], nomes()


@caso('EN-15', 'guardada que é estação de teste: a rodada para antes de tudo (a escolha (e) a tira do sorteio)  '
               '[22/12/2026, item (23)]')
def en15(M):
    ent = entradas()
    acrescenta(ent, '01547112', 'ANA telemétrica', -15.0, -47.0)
    ent['guardada'] = {'guardados': [{'estações': ['01547112']}]}
    s = M.fase1(ent, REGRAS, etapas())
    assert s['estado'] == 'parado' and 'teste' in s['parada'] and '01547112' in s['parada'], s
    assert nomes() == [], nomes()


@caso('EN-16', '"rede|código" na guardada sem código repetido no cadastro: vale como a estação, vai marcada ao qc e não é '
               'validada; a janela das automáticas da gêmea também sai  [22/12/2026, item (23)]')
def en16(M):
    ent = com_automatica()
    ent['cadastro'][-1].update({'latitude': -12.001, 'longitude': -50.0})    # A001, gêmea da S3
    ent['guardada'] = {'guardados': [{'estações': ['GHCN-Daily|S3']}]}
    e = etapas()
    visto = guarda_linhas(e)
    s = M.fase1(ent, REGRAS, e)
    assert s['estado'] == 'completo', s
    assert visto['duplicatas'] == [(P, D, 5.0), (TX, D, 31.0)] and visto['deslocamento'] == [], visto
    assert ORDEM[3][3] == ['S3'] and ORDEM[6][4] == ['S1', 'S2'], ORDEM


@caso('EN-17', 'a automática gêmea da guardada não volta à grade pela janela quando há outra automática longe; gêmea do outro '
               'lado da faixa de latitude também sai  [22/12/2026, item (23), depois da revisão]')
def en17(M):
    ent = com_automatica()
    ent['cadastro'][-1].update({'latitude': -12.001, 'longitude': -50.0})    # A001, gêmea da S3
    ent['guardada'] = {'guardados': [{'estações': ['GHCN-Daily|S3']}]}
    acrescenta(ent, 'A002', 'INMET automática', -20.0, -50.0)
    ent['janela_das_automáticas'].append(dict(ent['janela_das_automáticas'][0], **{'estação': 'A002'}))
    acrescenta(ent, 'G5', 'ANA convencional', -11.9911, -50.0)               # 0,990 km ao norte da S3
    s = M.fase1(ent, REGRAS, etapas())
    assert s['estado'] == 'completo', s
    assert ORDEM[2][1] == ['A002', 'S1', 'S2', 'S3'] and ORDEM[3][1] == ['A002', 'S1', 'S2', 'S3'], ORDEM
    assert [x['estação'] for x in s['etapas']['gêmeas_da_guardada']] == ['G5', 'A001'], s['etapas']


@caso('EN-18', 'a rede guardada ausente ou vazia para a rodada antes de tudo  [22/12/2026, item (27)]')
def en18(M):
    for g in ('ausente', None, {}, {'guardados': []}, {'guardados': None}, {'guardados': [{'estações': []}]}):
        ORDEM.clear()
        ent = entradas()
        ent.pop('guardada')
        if g != 'ausente':
            ent['guardada'] = g
        s = M.fase1(ent, REGRAS, etapas())
        assert s['estado'] == 'parado' and 'rede guardada' in s['parada'], (g, s)
        assert nomes() == [], (g, nomes())


@caso('EN-19', 'nenhuma estação de teste no cadastro: a rodada segue, com aviso; com alguma, sai só o aviso das achadas  '
               '[22/12/2026, item (27)]')
def en19(M):
    s = M.fase1(entradas(), REGRAS, etapas())
    av = [a for a in s['avisos'] if 'estações de teste' in a]
    assert s['estado'] == 'completo' and len(av) == 1 and 'nenhuma' in av[0], s['avisos']
    assert s['etapas']['estações_de_teste'] == [], s['etapas']
    ent = entradas()
    acrescenta(ent, '01547112', 'ANA telemétrica', -15.0, -47.0)
    av = [a for a in M.fase1(ent, REGRAS, etapas())['avisos'] if 'estações de teste' in a]
    assert len(av) == 1 and 'nenhuma' not in av[0], av


@caso('EN-20', 'RG-11: a guardada chega marcada ao deslocamento, também com código repetido entre redes (só a da rede certa)  '
               '[22/12/2026, item (27)]')
def en20(M):
    M.fase1(entradas(), REGRAS, etapas())
    assert ORDEM[2][0] == 'deslocamento' and ORDEM[2][2] == [('GHCN-Daily', 'S3')], ORDEM[2]
    ORDEM.clear()
    ent = entradas(codigos_repetidos=True)
    ent['guardada'] = {'guardados': [{'estações': ['INMET convencional|S1']}]}
    M.fase1(ent, REGRAS, etapas())
    assert ORDEM[2][2] == [('INMET convencional', 'S1')], ORDEM[2]
    assert ORDEM[3][3] == ['INMET convencional|S1'], ORDEM[3]


@caso('EN-21', 'RG-11 com o deslocamento de verdade (deslocamento_d39.py): X tem duas vizinhas de outra rede; com uma delas '
               'guardada, X fica com o deslocamento da rede; com outra estação guardada, é corrigida  [22/12/2026, item (27)]')
def en21(M):
    import deslocamento_d39 as DS
    import teste_deslocamento_d39 as TD
    regras = dict(REGRAS, deslocamento=dict(TD.REGRAS['deslocamento'], sorteios=200))
    cads = [TD.cad('X', TD.A, -10.0), TD.cad('N1', TD.B, -10.1), TD.cad('N2', TD.C, -10.2), TD.cad('Z', TD.A, -20.0)]
    di = [dict(l, status_ana=None, horas_com_dado=None)
          for l in (TD.serie('X', TD.A, TD.D0, TD.D1, TD.X_ADIANTADO) + TD.serie('N1', TD.B, TD.D0, TD.D1, TD.padrao)
                    + TD.serie('N2', TD.C, TD.D0, TD.D1, TD.padrao) + TD.serie('Z', TD.A, TD.D0, TD.D1, TD.padrao))]
    for g, res, n in (('N2', 'rede', 1), ('Z', 'corrigido', 2)):
        ORDEM.clear()
        ent = {'diario': di, 'cadastro': cads, 'fichas': [], 'vento_medido': [],
               'coordenadas': [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True,
                                'distância_à_divisa_km': 0.0} for c in cads],
               'guardada': {'guardados': [{'estações': [g]}]}}
        s = M.fase1(ent, regras, dict(etapas(), deslocamento=DS.deslocamento))
        t = [x for x in s['etapas']['deslocamento']['trechos'] if x['estação'] == 'X'][0]
        assert (t['resultado'], t['vizinhas_válidas']) == (res, n), (g, t)


# [23/12/2026] AI-1 (nº 323): o posto da ANA guardado que ficou sem nenhum dia sai da rede guardada, sem sortear outro.
def posto_ai(cod, faixa, tirados, ficam):
    return {'rede': 'ANA convencional', 'posto': cod, 'convencional': 'C1', 'distância_km': 5.0, 'faixa': faixa,
            'dias_retirados_por_ano': {1981: tirados} if tirados else {}, 'dias_retirados': tirados, 'dias_que_ficam': ficam}


def ent_ai():
    """G e H, dois postos guardados no mesmo sítio; G perdeu todos os dias, H ficou com 1. W é gêmea (≤ 1 km) só de G; V, só
    de H. K (guardado, sem dado desde sempre) e L (a até 1 km da convencional) continuam guardados."""
    ent = entradas()
    acrescenta(ent, 'G', 'ANA convencional', -13.0, -50.0, var=TX)
    ent['diario'] = [l for l in ent['diario'] if l['estação'] != 'G']                     # perdeu tudo na leitura
    acrescenta(ent, 'H', 'ANA convencional', -13.0150, -50.0)
    acrescenta(ent, 'W', 'GHCN-Daily', -12.9925, -50.0)                                  # 0,83 km de G, 2,5 km de H
    acrescenta(ent, 'V', 'GHCN-Daily', -13.0225, -50.0)                                  # 0,83 km de H, 2,5 km de G
    acrescenta(ent, 'K', 'ANA convencional', -14.0, -50.0, var=TX)
    ent['diario'] = [l for l in ent['diario'] if l['estação'] != 'K']
    acrescenta(ent, 'L', 'ANA convencional', -15.0, -50.0)
    ent['guardada'] = {'guardados': [{'estações': ['S3', 'G', 'H']}, {'estações': ['K']}, {'estações': ['L']}]}
    ent['postos_da_ANA_do_INMET'] = [posto_ai('G', 'de 1 a 10 km', 3, 0), posto_ai('H', 'de 1 a 10 km', 2, 1),
                                     posto_ai('K', 'de 1 a 10 km', 0, 0), posto_ai('L', 'até 1 km', 0, 1),
                                     posto_ai('S1', 'de 1 a 10 km', 1, 0)]               # não guardado: nada muda
    return ent


@caso('EN-22', 'AI-1: o posto guardado sem nenhum dia sai da rede guardada, com aviso e lista, e a rodada não para; o com algum '
               'dia, o sem dado desde sempre e o a até 1 km continuam guardados; a gêmea do que saiu segue na grade e a do que '
               'ficou segue fora  [23/12/2026]')
def en22(M):
    s = M.fase1(ent_ai(), REGRAS, etapas())
    assert s['estado'] == 'completo', s
    assert s['etapas']['guardadas_sem_dia_pela_AI-1'] == [('ANA convencional', 'G')], s['etapas']
    assert ORDEM[3][3] == ['H', 'K', 'L', 'S3'], ORDEM[3]
    assert ORDEM[5][2] == {'guardados': [{'estações': ['H', 'K', 'L', 'S3']}]}, ORDEM[5]
    assert [x['estação'] for x in s['etapas']['gêmeas_da_guardada']] == ['V'], s['etapas']['gêmeas_da_guardada']
    assert 'W' in ORDEM[3][2] and 'G' in ORDEM[3][2], ORDEM[3]                # o posto segue no cadastro, sem série
    assert any('AI-1' in a and 'ANA convencional:G' in a for a in s['avisos']), s['avisos']


@caso('EN-23', 'AI-1 com código repetido entre redes e guardada em "rede|código"; e sem a tabela, ou sem posto guardado vazio, '
               'a saída é a de hoje  [23/12/2026]')
def en23(M):
    ent = ent_ai()
    acrescenta(ent, 'G', 'INMET convencional', -22.0, -50.0)
    ent['guardada'] = {'guardados': [{'estações': ['S3', 'ANA convencional|G', 'H']}]}
    s = M.fase1(ent, REGRAS, etapas())
    assert s['etapas']['guardadas_sem_dia_pela_AI-1'] == [('ANA convencional', 'G')], s
    assert ORDEM[3][3] == ['ANA convencional|H', 'GHCN-Daily|S3'], ORDEM[3]
    ORDEM.clear()
    a = M.fase1(entradas(), REGRAS, etapas())
    ent = entradas()
    ent['postos_da_ANA_do_INMET'] = [posto_ai('S1', 'de 1 a 10 km', 1, 0)]
    b = M.fase1(ent, REGRAS, etapas())
    assert a == b and 'guardadas_sem_dia_pela_AI-1' not in a['etapas'], (a, b)


def main():
    try:
        import encadeamento_d39 as M             # noqa: E402
    except (Exception, SystemExit) as ex:
        print(f'FALHOU  import encadeamento_d39: {type(ex).__name__}: {ex}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético do encadeamento da fase 1 do D39: {len(CASOS)} casos\n')
    falhas = []
    for ident, pontos, fn in CASOS:
        ORDEM.clear()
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
