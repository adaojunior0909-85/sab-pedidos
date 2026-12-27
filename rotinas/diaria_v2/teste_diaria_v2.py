"""Teste sintético da rotina diária do SAB_V2 (nº 508). Escrito ANTES do código (regra 5). Só dados inventados: o Earth Engine
e o motor são de mentira e ficam na memória; nada sai desta máquina e nada é gravado no Earth Engine.
Uso: cd / && python3 -I -B <caminho completo>/teste_diaria_v2.py"""
import ast
import copy
import json
import math
import os
import sys
import tempfile
from datetime import date, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import numpy as np  # noqa: E402

import calibracao_v2 as C  # noqa: E402
import diaria_v2 as D  # noqa: E402
import imagem_v2 as I  # noqa: E402
import plano_v2 as P  # noqa: E402
import travas_v2 as T  # noqa: E402
import troca_v2 as X  # noqa: E402

ok = falhas = 0


def confere(nome, cond):
    global ok, falhas
    ok, falhas = ok + bool(cond), falhas + (not cond)
    print('✅' if cond else '❌', nome)


def recusa(f, *a, contem='', **k):
    try:
        f(*a, **k)
    except T.ErroRotina as e:
        return contem.lower() in str(e).lower()
    except Exception as e:  # noqa: BLE001
        print('   outra exceção:', type(e).__name__, e)
    return False


def um(d):
    return timedelta(days=d)


ERA5, GFS, DEF = 'provisoria_era5', 'provisoria_gfs', 'definitiva'
HISTORICO = {f'SAB_V2_{a}_{m:02d}' for a in range(1961, 2026) for m in range(1, 13)}
ESCOLHAS = {'versao_dos_dias': 'V2.teste', 'ramos': {c: 'B' for c in I.BANDAS_GRADE}, 'conteudo_de_2026': 'de mentira',
            'janela_da_precipitacao': 'de mentira', 'metodo_da_previsao': 'de mentira', 'solo_e_agua_na_previsao': 'de mentira',
            'pontos_pendentes': 'de mentira', 'oito_bandas_do_era5': 'de mentira', 'fator_da_precipitacao': 'tabela de 2026',
            'aviso_2026': 'aviso inventado de 2026', 'aviso_2027_outras': 'aviso inventado das outras', 'aviso_da_previsao': 'aviso inventado da previsão',
            'copia_dos_provisorios': 'SAB_BACKUP_{ano}_V2P'}


def escolhido(d, e=ESCOLHAS):
    """O texto esperado na propriedade `escolhas_provisorio`, escrito aqui à mão."""
    texto = (f'fator_da_precipitacao={e["fator_da_precipitacao"]}; oito_bandas_do_era5={e["oito_bandas_do_era5"]}; '
             f'pontos_pendentes={e["pontos_pendentes"]}; janela_da_precipitacao={e["janela_da_precipitacao"]}')
    return texto + (f'; conteudo_de_2026={e["conteudo_de_2026"]}' if d.year == 2026 else '')


# ---------------------------------------------------------------------------------------------------- 1. o plano do dia
hoje = date(2026, 12, 31)
rod = [hoje - um(k) for k in range(12, 0, -1)]                              # a 00Z de hoje ainda não está completa
fim = P.fim_da_previsao(hoje, rod[-1])
confere('previsão até a rodada de referência + 15 (hoje + 15 só com a 00Z de hoje)',
        fim == date(2027, 1, 14) and P.fim_da_previsao(hoje, hoje) == date(2027, 1, 15))
confere('prazo do motor: o dia da rodada é o prazo 1 e a rodada + 15 é o prazo 16',
        P.prazo(rod[-1], rod[-1]) == 1 and P.prazo(rod[-1] + um(15), rod[-1]) == 16)
confere('rodada do dia passado: a 00Z do próprio dia; sem ela, a anterior mais recente; sem nenhuma, None',
        P.rodada_do_dia(hoje - um(3), rod) == hoje - um(3)
        and P.rodada_do_dia(hoje - um(3), [r for r in rod if r != hoje - um(3)]) == hoje - um(4)
        and P.rodada_do_dia(hoje - um(20), rod) is None)
v, RB = 'V2.teste', ','.join(I.BANDAS_GRADE)
base = dict(hoje=hoje, ultimo_era5=hoje - um(6), rodadas=rod, escolhas=ESCOLHAS, definitivo_ate=date(2025, 12, 31), anotados={})
vazio = P.plano_do_dia(gravados={}, fotografados=set(), **base)
confere('banco vazio: grava 01/01/2026 a 14/01/2027, sem buraco, ERA5-Land até o último dia dele e previsão depois',
        [x[0] for x in vazio['gravar']] == [date(2026, 1, 1) + um(k) for k in range((fim - date(2026, 1, 1)).days + 1)]
        and all((f == ERA5) == (d <= hoje - um(6)) for d, f, _ in vazio['gravar'])
        and not vazio['trocar'] and not vazio['parar'])
confere('virada: 31/12/2026 e 01/01/2027 são previsão da mesma rodada, um depois do outro',
        [x for x in vazio['gravar'] if x[0] in (hoje, hoje + um(1))] == [(hoje, GFS, rod[-1]), (hoje + um(1), GFS, rod[-1])])
g = {d: {'fonte': f, 'versao': v, 'ramo_b': RB, 'escolhas_provisorio': escolhido(d)} for d, f, _ in vazio['gravar']}
fotos = {d for d in g if g[d]['fonte'] == GFS}
amanha = dict(base, hoje=hoje + um(1), ultimo_era5=hoje - um(5), rodadas=rod + [hoje])
p = P.plano_do_dia(gravados=g, fotografados=fotos, **amanha)
confere('01/01/2027: o dia de previsão que ganhou ERA5-Land troca; toda previsão é refeita; o dia novo entra; o resto fica',
        p['trocar'][0] == (hoje - um(5), ERA5, None) and [x[1] for x in p['trocar'][1:]] == [GFS] * (len(p['trocar']) - 1)
        and [x[0] for x in p['gravar']] == [date(2027, 1, 15)] and len(p['manter']) == sum(x['fonte'] == ERA5 for x in g.values()))
q = P.plano_do_dia(gravados=g, fotografados=fotos - {hoje - um(5)}, **amanha)
confere('previsão sem fotografia guardada não é sobrescrita (D37, emenda 3, item 2)',
        [d for d, _ in q['parar']] == [hoje - um(5)] and 'fotografia' in q['parar'][0][1])
ruim = copy.deepcopy(g)
ruim[date(2026, 3, 1)]['versao'], ruim[date(2026, 3, 2)]['fonte'] = 'V9', 'outra'
q = P.plano_do_dia(gravados=ruim, fotografados=fotos, **amanha)
confere('dia com outra versão ou outra fonte: para, com o motivo, e não é tocado',
        [d for d, _ in q['parar']] == [date(2026, 3, 1), date(2026, 3, 2)]
        and 'versão' in q['parar'][0][1] and 'fonte' in q['parar'][1][1]
        and not {date(2026, 3, 1), date(2026, 3, 2)} & {x[0] for x in q['trocar'] + q['gravar']})
melhor = {**g, hoje + um(2): {'fonte': ERA5, 'versao': v, 'ramo_b': RB, 'escolhas_provisorio': escolhido(hoje + um(2))},
          date(2026, 2, 1): {'fonte': DEF, 'versao': v, 'ramo_b': '', 'escolhas_provisorio': ''}}
q = P.plano_do_dia(gravados=melhor, fotografados=fotos, **amanha)
confere('nunca troca para uma fonte pior (definitiva > ERA5-Land > previsão)', {hoje + um(2), date(2026, 2, 1)} <= set(q['manter']))
confere('prazo 17 não existe: a rodada de 16 dias antes não cobre o dia; a de 15 dias antes cobre',
        P.rodada_do_dia(hoje, [hoje - um(16)]) is None and P.rodada_do_dia(hoje, [hoje - um(16), hoje - um(15)]) == hoje - um(15))
estragado = {**amanha, 'anotados': {date(2026, 3, 1): ERA5, hoje + um(2): GFS}}
q = P.plano_do_dia(gravados={**g, date(2026, 3, 1): {'fonte': 'lixo', 'versao': '?', 'ramo_b': ''}}, fotografados=fotos - {hoje + um(2)}, **estragado)
confere('dia anotado como não conferido é gravado de novo, seja qual for a fonte, a versão ou a fotografia do que está lá',
        [x[:2] for x in q['gravar']] == [(date(2026, 3, 1), ERA5), (hoje + um(2), GFS), (date(2027, 1, 15), GFS)] and not q['parar'])
q = P.plano_do_dia(gravados=g, fotografados=fotos, **{**amanha, 'anotados': {date(2026, 3, 1): DEF, date(2025, 5, 5): ERA5}})
confere('dia anotado que a noite não pode refazer (definitivo, ou fora do período dela) vai para parar, nunca fica calado',
        {d for d, _ in q['parar']} == {date(2026, 3, 1), date(2025, 5, 5)} and date(2026, 3, 1) not in q['manter'])
so_pr = {**ESCOLHAS, 'ramos': {**{c: 'A' for c in I.BANDAS_GRADE}, 'pr': 'B'}}
q = P.plano_do_dia(gravados=g, fotografados=fotos, **{**amanha, 'escolhas': so_pr})
confere('ERA5-Land gravado em outro ramo: para, com o motivo; a previsão é refeita no ramo novo',
        {d for d, _ in q['parar']} == {d for d in g if g[d]['fonte'] == ERA5} and 'ramo' in q['parar'][0][1] and not q['manter']
        and {x[0] for x in q['trocar']} == fotos)
confere('fonte desconhecida no registro das gravações não conferidas: para, dentro ou fora do período da noite',
        all(recusa(P.plano_do_dia, gravados=g, fotografados=fotos, contem='registro', **{**amanha, 'anotados': {d: 'lixo'}}) for d in (date(2026, 3, 1), date(2025, 5, 5))))
fev = dict(hoje=date(2027, 2, 9), ultimo_era5=date(2027, 2, 3), rodadas=[date(2027, 2, k) for k in range(4, 9)], definitivo_ate=date(2026, 11, 30), anotados={}, fotografados=set())
de26, de27 = [date(2026, 12, 1) + um(k) for k in range(31)], [date(2027, 1, 1) + um(k) for k in range(34)]
gf = {d: {'fonte': ERA5, 'versao': v, 'ramo_b': RB, 'escolhas_provisorio': escolhido(d)} for d in de26 + de27}
q = P.plano_do_dia(gravados=gf, escolhas={**ESCOLHAS, 'aviso_2026': 'outro aviso', 'metodo_da_previsao': 'outro método'}, **fev)
confere('mesmas escolhas de valor: os 65 dias ERA5-Land ficam; trocar um aviso ou o método da previsão não os para', q['manter'] == de26 + de27 and not q['parar'])
for c, novo, param in (('fator_da_precipitacao', 'refeito', de26 + de27), ('oito_bandas_do_era5', 'outra', de26 + de27), ('pontos_pendentes', 'outra', de26 + de27),
                       ('janela_da_precipitacao', 'outra', de26 + de27), ('conteudo_de_2026', 'outro', de26)):
    q = P.plano_do_dia(gravados=gf, escolhas={**ESCOLHAS, c: novo}, **fev)
    confere(f'trocar {c}: {len(param)} dias ERA5-Land já gravados param, com o motivo' + (' (só os de 2026)' if param is de26 else ''),
            [d for d, _ in q['parar']] == param and all('escolhas' in m and c in m for _, m in q['parar']) and q['manter'] == [d for d in de26 + de27 if d not in param])
q = P.plano_do_dia(gravados={**gf, de27[0]: {**gf[de27[0]], 'escolhas_provisorio': ''}}, escolhas=ESCOLHAS, **fev)
confere('dia ERA5-Land que não diz com que escolhas foi gravado: para', [d for d, _ in q['parar']] == [de27[0]])
natal = date(2027, 12, 20)
v28 = dict(hoje=natal, ultimo_era5=natal - um(6), rodadas=[natal - um(k) for k in range(12)], definitivo_ate=date(2027, 11, 30), anotados={}, gravados={}, fotografados=set())
tudo_a = {**ESCOLHAS, 'ramos': {c: 'A' for c in I.BANDAS_GRADE}, 'fator_da_precipitacao': 'refeito'}
q, qa, qt = (P.plano_do_dia(escolhas=e, **v28) for e in (ESCOLHAS, tudo_a, {**tudo_a, 'fator_da_precipitacao': 'tabela de 2026'}))
confere('virada 2027/2028 no ramo B, ou com a tabela de 2026: os 4 dias de 2028 vão para parar; no ramo A com o fator refeito, entram',
        [d for d, _ in q['parar']] == [d for d, _ in qt['parar']] == [date(2028, 1, k) for k in range(1, 5)] and q['gravar'][-1][0] == date(2027, 12, 31)
        and not qa['parar'] and qa['gravar'][-1][0] == date(2028, 1, 4))
q = P.plano_do_dia(gravados={}, fotografados=set(), **dict(base, rodadas=[]))
confere('sem rodada completa: grava só o ERA5-Land e diz por quê',
        {x[1] for x in q['gravar']} == {ERA5} and 'rodada' in q['parar'][0][1])
confere('ERA5-Land ou rodada depois de hoje é recusado',
        recusa(P.plano_do_dia, gravados={}, fotografados=set(), **dict(base, ultimo_era5=hoje + um(1)))
        and recusa(P.plano_do_dia, gravados={}, fotografados=set(), **dict(base, rodadas=[hoje + um(1)])))
confere('definitivo até: o fim da sequência de meses mensais', P.definitivo_ate(HISTORICO) == date(2025, 12, 31)
        and P.definitivo_ate(HISTORICO | {'SAB_V2_2026_01', 'SAB_V2_2026_02'}) == date(2026, 2, 28))
confere('mês mensal com um buraco antes dele (janeiro e março de 2026): para e diz qual, para a noite não gravar ERA5-Land em março',
        recusa(P.definitivo_ate, HISTORICO | {'SAB_V2_2026_01', 'SAB_V2_2026_03'}, contem='SAB_V2_2026_03 já é mensal'))

# ---------------------------------------------------------------------------------------------------- 2. as travas
TMP = tempfile.mkdtemp()
T.AUTORIZACAO = os.path.join(TMP, 'AUTORIZACAO_DIARIA_SAB_V2.json')


def autoriza(**muda):
    a = {'palavras': 'pode gravar a diária (inventado)', 'de': '2026-01-01', 'ate': '2027-12-31',
         'quando_utc': '2027-01-01T00:00:00Z', **muda}
    with open(T.AUTORIZACAO, 'w', encoding='utf-8') as f:
        json.dump(a, f)


confere('a trava vem ligada', T.TRAVA_LIGADA is True and recusa(T.exigir_pode_gravar, [hoje], contem='trava ligada'))
fonte_do_arquivo = open(os.path.join(AQUI, 'travas_v2.py'), encoding='utf-8').read()
confere('o repositório não tem o arquivo do "pode gravar"',
        not os.path.exists(os.path.join(AQUI, 'AUTORIZACAO_DIARIA_SAB_V2.json')) and 'TRAVA_LIGADA = True' in fonte_do_arquivo)
T.TRAVA_LIGADA = False
confere('trava desligada e sem arquivo: recusa', recusa(T.exigir_pode_gravar, [hoje], contem='autorização'))
autoriza(palavras='pode')
confere('palavras que não começam por "pode gravar": recusa', recusa(T.exigir_pode_gravar, [hoje], contem='pode gravar'))
autoriza(ate='2026-12-31')
confere('dia fora do período autorizado: recusa', recusa(T.exigir_pode_gravar, [hoje, hoje + um(1)], contem='2027-01-01'))
autoriza()
confere('com a trava desligada e o arquivo certo, passa', T.exigir_pode_gravar([hoje, hoje + um(1)]) is not None)
T.TRAVA_LIGADA = True
confere('V2 só depois de 1961 a 2025 inteiro',
        T.exigir_historico(HISTORICO) is None and recusa(T.exigir_historico, HISTORICO - {'SAB_V2_1999_07'}, contem='1999_07'))
CAM = 'projects/clima-492922/assets/'
confere('destinos: só a diária do SAB_V2 de 2026 em diante e a cópia dela; o SAB_V1 nunca, em 2026 ou 2027',
        T.confere_destino(CAM + 'SAB_V2/SAB_V2_2027_01_01') is None and T.confere_destino(CAM + 'SAB_BACKUP_2026_V2P/SAB_V2_2026_12_31') is None
        and all(recusa(T.confere_destino, CAM + c) for c in (
            'SAB_V1/SAB_2026_12_31', 'SAB_V1/SAB_2027_01_01', 'SAB_V1/SAB_V2_2027_01_01', 'SAB_V2/SAB_V2_2025_12_31', 'SAB_V2/SAB_V2_2026_12',
            'SAB_V2/SAB_V2_2026_02_30', 'SAB_BACKUP_2025_V2P/SAB_V2_2026_12_31', 'SAB_BACKUP_2026_V17/SAB_V2_2026_12_31')))
confere('escolha dele que falta: para e diz qual', recusa(T.exigir_escolhas, {k: x for k, x in ESCOLHAS.items() if k != 'versao_dos_dias'},
                                                          T.ESCOLHAS_DIARIA, contem='versao_dos_dias'))
confere('escolha desconhecida ou vazia: para', recusa(T.exigir_escolhas, {**ESCOLHAS, 'nova': 1}, T.ESCOLHAS_DIARIA)
        and recusa(T.exigir_escolhas, {**ESCOLHAS, 'aviso_2026': ''}, T.ESCOLHAS_DIARIA))
confere('fator da precipitação: só "tabela de 2026" ou "refeito"', recusa(T.exigir_escolhas, {**ESCOLHAS, 'fator_da_precipitacao': 'outro'}, T.ESCOLHAS_DIARIA, contem='refeito'))
confere('pontos pendentes do D39 e as 8 bandas do ERA5-Land são escolha dele: sem elas, para',
        all(recusa(T.exigir_escolhas, {k: x for k, x in ESCOLHAS.items() if k != c}, T.ESCOLHAS_DIARIA, contem=c) for c in ('pontos_pendentes', 'oito_bandas_do_era5')))
confere('versão que não começa por "V2": para (o sab_pedido.py a leria como SAB_V1)', recusa(T.exigir_escolhas, {**ESCOLHAS, 'versao_dos_dias': '2.1'}, T.ESCOLHAS_DIARIA, contem='V2'))
confere('a cópia dos provisórios não usa a coleção da BK-2, que guarda as definitivas com o mesmo nome',
        recusa(T.exigir_escolhas, {**ESCOLHAS, 'copia_dos_provisorios': 'SAB_BACKUP_{ano}_V2'}, T.ESCOLHAS_DIARIA, contem='BK-2'))

# ---------------------------------------------------------------------------------------------------- 3. a imagem do dia
FORMA = (2, 3)
GRADE = {'latitude': np.array([[-5.] * 3, [-25.] * 3]), 'altitude': np.full(FORMA, 300.),
         'mascara': np.array([[True, True, True], [True, True, False]])}


PEDIDAS, ESCOLHAS_PEDIDAS = [], []


def campos_de_mentira(dia, fonte, rodada=None, escolhas=None, correcoes=None):
    PEDIDAS.append((fonte, correcoes))
    ESCOLHAS_PEDIDAS.append(escolhas)
    r = np.random.default_rng([dia.toordinal(), len(fonte), rodada.toordinal() if rodada else 0])
    x = {'pr': r.uniform(0, 30, FORMA), 'tasmax': r.uniform(26, 35, FORMA), 'tasmin': r.uniform(12, 22, FORMA), 'hurs': r.uniform(40, 90, FORMA),
         'u2': r.uniform(.5, 4, FORMA), 'rsds': r.uniform(12, 24, FORMA), 'vpd': np.full(FORMA, 9.), 'eto': np.full(FORMA, .1),
         'tsl': r.uniform(15, 35, FORMA), 'ts': r.uniform(15, 40, FORMA), 'mrros': np.zeros(FORMA), 'mrrob': r.uniform(0, 1, FORMA),
         'evspsbl': np.full(FORMA, 50.), 'tran': np.full(FORMA, 10.), 'sm05': r.uniform(.1, .4, FORMA), 'sm100': r.uniform(.1, .4, FORMA)}
    return x


dia = date(2027, 1, 1)
bruto = campos_de_mentira(dia, ERA5)
antes = copy.deepcopy(bruto)
img = I.montar_dia(bruto, dia, ERA5, None, ESCOLHAS, **GRADE)
valor = {c: img.bandas[f'{c}_20270101'][1].astype(float) * I.TABELA[c]['escala'] + I.TABELA[c]['desloc'] for c in I.TABELA}
es = lambda t: .6108 * np.exp(17.27 * t / (t + 237.3))  # noqa: E731
vpd = (es(bruto['tasmax']) + es(bruto['tasmin'])) / 2 * (1 - bruto['hurs'] / 100)
confere('16 bandas <curto>_AAAAMMDD na ordem da TABELA, id do dia, entrada sem mudança',
        list(img.bandas) == [f'{c}_20270101' for c in I.TABELA] and img.id == 'SAB_V2_2027_01_01'
        and all(np.array_equal(bruto[c], antes[c]) for c in bruto))
confere('déficit de pressão de vapor refeito pela FAO-56 (decisão de 21/12, item (b))', np.ma.allclose(valor['vpd'], vpd, atol=6e-4))
confere('evapotranspiração real cortada na de referência refeita, e a transpiração na real',
        np.ma.allclose(valor['evspsbl'], valor['eto'], atol=1e-9) and (valor['tran'] <= valor['evspsbl'] + 1e-9).all() and (valor['eto'] > 1).all())
confere('fora da máscara do Brasil as 16 bandas saem vazias', all(np.ma.getmaskarray(m)[1, 2] and np.ma.getmaskarray(m).sum() == 1 for _, m in img.bandas.values()))
confere('propriedades do dia: fonte, versão, ramo B e o aviso de 2027 com as palavras da Emenda 10 do D38',
        img.props['fonte'] == ERA5 and img.props['versao'] == v and img.props['ramo_b'] == ','.join(I.BANDAS_GRADE)
        and img.props['aviso_provisorio'] == 'Dias de 2027: provisório do SAB_V2, calibrado com a tabela de 2026 (BR-DWGD 2021–2025); será trocado pelo definitivo.'
        ' aviso inventado das outras')
protocolo = ' '.join(open(os.path.join(AQUI, '..', '..', 'pesquisa', 'PROTOCOLO_D38_TRATAMENTOS.md'), encoding='utf-8').read().split())
confere('o aviso de 2027 é o texto do protocolo', I.AVISO_2027 in protocolo)
prev = I.montar_dia(campos_de_mentira(dia, GFS, hoje), dia, GFS, hoje, ESCOLHAS, **GRADE)
confere('previsão: rodada na imagem e aviso da previsão junto', prev.props['rodada_gfs'] == '2026-12-31' and 'aviso inventado da previsão' in prev.props['aviso_provisorio'])
d26 = I.montar_dia(campos_de_mentira(hoje, ERA5), hoje, ERA5, None, ESCOLHAS, **GRADE)
confere('dia de 2026 leva o aviso escolhido para 2026', d26.props['aviso_provisorio'] == 'aviso inventado de 2026')


def aviso(ramos_b, fator, d=dia):
    e = {**ESCOLHAS, 'ramos': {c: 'B' if c in ramos_b else 'A' for c in I.BANDAS_GRADE}, 'fator_da_precipitacao': fator}
    return I.montar_dia(bruto, d, ERA5, None, e, **GRADE).props.get('aviso_provisorio')


confere('aviso de 2027 por variável: a tabela de 2026 só é citada com a precipitação no ramo B ou o fator não refeito',
        aviso(['pr'], 'refeito') == aviso([], 'tabela de 2026') == I.AVISO_2027 and aviso(['u2'], 'refeito') == 'aviso inventado das outras'
        and aviso(['u2'], 'tabela de 2026') == I.AVISO_2027 + ' aviso inventado das outras' and aviso([], 'refeito') is None)
confere('o dia provisório e o de previsão dizem com que escolhas foram feitos; a de 2026 só nos dias de 2026',
        img.props.get('escolhas_provisorio') == prev.props.get('escolhas_provisorio') == escolhido(dia) and d26.props.get('escolhas_provisorio') == escolhido(hoje)
        and 'conteudo_de_2026' in escolhido(hoje) and 'conteudo_de_2026' not in escolhido(dia))
confere('variável no ramo A sai da lista do ramo B', 'ramo_b' not in I.montar_dia(bruto, dia, ERA5, None, tudo_a, **GRADE).props)
defin = I.montar_dia(bruto, dia, DEF, None, ESCOLHAS, **GRADE)
confere('dia definitivo só com as propriedades da FD-1 (a junção do mês recusa outras)', not {'ramo_b', 'aviso_provisorio', 'rodada_gfs', 'escolhas_provisorio'} & set(defin.props))
confere('29/02/2028 codifica com a data certa, no ramo A; no ramo B, 2028 para (a Emenda 10 pede reavaliação)',
        'pr_20280229' in I.montar_dia(bruto, date(2028, 2, 29), ERA5, None, tudo_a, **GRADE).bandas
        and recusa(I.montar_dia, bruto, date(2028, 2, 29), ERA5, None, ESCOLHAS, **GRADE, contem='2028'))
confere('valor impossível (precipitação negativa) para o dia', recusa(I.montar_dia, {**bruto, 'pr': bruto['pr'] - 50}, dia, ERA5, None, ESCOLHAS, **GRADE, contem='precipitação'))
confere('banda que falta para o dia', recusa(I.montar_dia, {c: x for c, x in bruto.items() if c != 'ts'}, dia, ERA5, None, ESCOLHAS, **GRADE, contem='ts'))


def fao56(tx, tn, ur, u2, rs, lat, z, j):
    """FAO-56, equação 6, escrita de novo aqui, um número por vez, para não usar a conta que está sendo conferida."""
    m, e0 = math, lambda t: .6108 * math.exp(17.27 * t / (t + 237.3))
    t, fi, es_, dec = (tx + tn) / 2, m.radians(lat), (e0(tx) + e0(tn)) / 2, .409 * m.sin(2 * m.pi * j / 365 - 1.39)
    ea, ws = es_ * ur / 100, m.acos(-m.tan(fi) * m.tan(dec))
    ra = 37.586 * (1 + .033 * m.cos(2 * m.pi * j / 365)) * (ws * m.sin(fi) * m.sin(dec) + m.cos(fi) * m.cos(dec) * m.sin(ws))
    rnl = 4.903e-9 * ((tx + 273.16) ** 4 + (tn + 273.16) ** 4) / 2 * (.34 - .14 * m.sqrt(ea)) * (1.35 * min(rs / ((.75 + 2e-5 * z) * ra), 1) - .35)
    d, g = 4098 * e0(t) / (t + 237.3) ** 2, .665e-3 * 101.3 * ((293 - .0065 * z) / 293) ** 5.26
    return (.408 * d * (.77 * rs - rnl) + g * 900 / (t + 273) * u2 * (es_ - ea)) / (d + g * (1 + .34 * u2))


def um_dia(d=date(2027, 7, 6), altitude=300., latitude=-25., **muda):
    """O dia montado com os mesmos números em todo pixel: {curto: valor do primeiro pixel, já decodificado}."""
    c = {**{k: np.full(FORMA, 0.) for k in I.TABELA}, 'sm05': np.full(FORMA, .2), 'sm100': np.full(FORMA, .2), **{k: np.full(FORMA, float(x)) for k, x in muda.items()}}
    i_ = I.montar_dia(c, d, ERA5, None, ESCOLHAS, latitude=np.full(FORMA, latitude), altitude=np.full(FORMA, altitude), mascara=GRADE['mascara'])
    return {k: float(i_.bandas[f'{k}_{d:%Y%m%d}'][1][0, 0]) * I.TABELA[k]['escala'] + I.TABELA[k]['desloc'] for k in I.TABELA}


inverno = dict(tasmax=24., tasmin=11., hurs=30., u2=5., rsds=14.)
eto = [um_dia(altitude=z, **inverno)['eto'] for z in (0., 1200.)]
confere('a conta de conferência dá os 3,88 mm/dia do exemplo 18 da FAO-56 (Bruxelas, 6 de julho, 100 m)', round(fao56(21.5, 12.3, 70.56, 2.078, 22.07, 50.8, 100, 187), 2) == 3.88)
confere(f'evapotranspiração de referência com a altitude do pixel: {eto[0]:.2f} mm/dia a 0 m e {eto[1]:.2f} a 1200 m',
        all(abs(x - fao56(24, 11, 30, 5, 14, -25, z, 187)) <= .0051 for x, z in zip(eto, (0, 1200))) and abs(eto[0] - eto[1]) > .05)
verao = um_dia(d=date(2027, 1, 1), altitude=1200., **inverno)['eto']
confere(f'evapotranspiração de referência com o dia do ano certo: {eto[1]:.2f} mm/dia em 06/07 e {verao:.2f} em 01/01, com os mesmos dados',
        abs(verao - fao56(24, 11, 30, 5, 14, -25, 1200, 1)) <= .0051 and abs(verao - eto[1]) > .05)
polar = dict(tasmax=8., tasmin=-2., hurs=100., u2=.5, rsds=3.)                # latitude −60, fora do Brasil: só para a conta dar negativa
confere(f'evapotranspiração de referência negativa ({fao56(8, -2, 100, .5, 3, -60, 900, 187):.2f} mm/dia na conta) sai 0, e a real não passa dela',
        fao56(8, -2, 100, .5, 3, -60, 900, 187) < -.01 and (lambda x: x['eto'] == x['vpd'] == x['evspsbl'] == 0)(um_dia(altitude=900., latitude=-60., evspsbl=.4, **polar)))
try:
    um_dia(**{**inverno, 'hurs': 101.})
    texto = ''
except T.ErroRotina as e:
    texto = str(e)
confere('umidade relativa do ar de 101%: o erro aponta ela, e não um déficit de pressão de vapor negativo', 'umidade relativa' in texto and 'déficit' not in texto)
real = um_dia(evspsbl=-.5, tran=.3, **inverno)
confere('evapotranspiração real negativa (−0,5 mm/dia) fica como está, e a transpiração vai a 0, não a −0,5', abs(real['evspsbl'] + .5) < 1e-9 and real['tran'] == 0)


# ---------------------------------------------------------------------------------------------------- 4. a noite inteira, com o Earth Engine de mentira
class EarthEngineDeMentira:
    def __init__(self, mensais=HISTORICO):
        self.mensais, self.ativos, self.escritas, self.estraga = set(mensais), {}, [], None

    def inventario(self):
        d = {date(*map(int, k.rsplit('/', 1)[1][7:].split('_'))): {**{q: i.props[q] for q in ('fonte', 'versao')}, 'ramo_b': i.props.get('ramo_b', ''),
                                                                       'escolhas_provisorio': i.props.get('escolhas_provisorio', '')}
             for k, (i, _, _) in self.ativos.items() if '/SAB_V2/' in k}
        return {'mensais': set(self.mensais), 'diarias': d}

    def ler(self, caminho):
        return copy.deepcopy(self.ativos.get(caminho))

    def copiar(self, de, para):
        self.escritas.append(('copiar', para))
        self.ativos[para] = copy.deepcopy(self.ativos[de])

    def gravar(self, caminho, img, inicio_ms, fim_ms):
        self.escritas.append(('gravar', caminho))
        img = copy.deepcopy(img)
        if self.estraga:
            self.estraga(img)
        self.ativos[caminho] = (img, inicio_ms, fim_ms)


class RegistroDeMentira:
    """O que quem chama guarda fora da memória: {dia: fonte} das gravações ainda não conferidas."""
    def __init__(self):
        self.d = {}

    def anotados(self):
        return dict(self.d)

    def anotar(self, dia, fonte):
        self.d[dia] = fonte

    def tirar(self, dia):
        del self.d[dia]


def degraus_de(ultimo, acusa=()):
    return [{'região': r_, 'variável': n_, 'emenda': ultimo, 'diferença': 9. if (r_, n_) in acusa else 0., 'p95_natural': 1., 'acusa': (r_, n_) in acusa}
            for r_ in X.REGIOES for n_ in X.VARIAVEIS]


class FonteDeMentira:
    def __init__(self, ultimo_era5, rodadas, fotos=()):
        self._e, self._r, self._f = ultimo_era5, rodadas, set(fotos)

    def ultimo_era5(self):
        return self._e

    def rodadas_completas(self):
        return self._r

    def fotografados(self):
        return self._f

    campos = staticmethod(campos_de_mentira)


inicio = date(2026, 12, 20)
MESES26 = {f'SAB_V2_2026_{m:02d}' for m in range(1, 12)}                     # para o teste ser curto: 2026 mensal até novembro
ee, reg = EarthEngineDeMentira(HISTORICO | MESES26), RegistroDeMentira()
D25 = degraus_de(date(2025, 12, 31))


def rodar(ee_, fonte_, hoje_, escolhas=ESCOLHAS, registro=None, degraus=D25, **k):
    return D.rodar(ee_, fonte_, hoje_, escolhas, GRADE, registro=registro or reg, degraus_2025=degraus, **k)


fonte = FonteDeMentira(hoje - um(6), rod)
r = rodar(ee, fonte, hoje)
confere('ensaio (padrão): só mostra o plano, com a trava ligada, e não escreve nada',
        r['modo'] == 'ensaio' and len(r['plano']['gravar']) == 45 and not ee.escritas)
confere('gravar com a trava ligada: recusa antes de escrever', recusa(rodar, ee, fonte, hoje, modo='gravar', contem='trava') and not ee.escritas)
T.TRAVA_LIGADA = False
confere('sem o histórico inteiro: recusa antes de escrever',
        recusa(rodar, EarthEngineDeMentira(HISTORICO - {'SAB_V2_2025_12'}), fonte, hoje, modo='gravar', contem='2025_12'))
confere('mês mensal com um buraco antes dele: a noite recusa antes de escrever',
        (lambda e: recusa(rodar, e, fonte, hoje, registro=RegistroDeMentira(), modo='gravar', contem='já é mensal') and not e.escritas)(
            EarthEngineDeMentira(HISTORICO | MESES26 - {'SAB_V2_2026_06'})))
salto25 = degraus_de(date(2025, 12, 31), {('Sul', 'precipitação')})
confere('2026 só é gravado com o teste do degrau da emenda 2025/2026: sem ele, com um caso faltando ou com degrau sem a palavra dele, para antes de escrever',
        all(recusa(rodar, ee, fonte, hoje, degraus=x, modo='gravar', contem=c) for x, c in ((None, '40 de 40'), (D25[1:], '1 de 40'), (salto25, 'precipitação no Sul')))
        and not ee.escritas)
curta = rodar(copy.deepcopy(ee), fonte, hoje, registro=RegistroDeMentira(), degraus=salto25, degrau_aceito='palavras dele (inventado)', modo='gravar')
confere('degrau de 2025 aceito por ele: segue', len(curta['feitos']) == 45)
autoriza(ate='2027-01-10')
e4, r4 = copy.deepcopy(ee), RegistroDeMentira()
r4.d = {date(2027, 1, 9): GFS, date(2027, 1, 12): GFS}
curta = rodar(e4, fonte, hoje, registro=r4, modo='gravar')
confere('autorização que acaba em 10/01/2027: grava até lá e avisa dos 4 dias de fora',
        max(e4.inventario()['diarias']) == date(2027, 1, 10) and len(curta['feitos']) == 41 and any('4 dia(s)' in x and '2027-01-11' in x for x in curta['problemas']))
confere('e cita, entre os de fora, o dia anotado que ficou sem conferir (12/01); o que foi refeito (09/01) não',
        any('fora da autorização' in x and '2027-01-12' in x and '2027-01-09' not in x for x in curta['problemas']) and r4.d == {date(2027, 1, 12): GFS})
autoriza()
r = rodar(ee, fonte, hoje, modo='gravar')
confere('31/12/2026: grava dezembro e a previsão até 14/01/2027, tudo no SAB_V2, e confere sem problema',
        len(r['feitos']) == 45 and not r['problemas'] and all('/SAB_V2/SAB_V2_' in c for _, c in ee.escritas))
x31, x01 = (ee.ativos[f'{CAM}SAB_V2/SAB_V2_{n}'] for n in ('2026_12_31', '2027_01_01'))
confere('as escolhas dos pontos pendentes e das 8 bandas chegam ao motor', all(e_['pontos_pendentes'] == e_['oito_bandas_do_era5'] == 'de mentira' for e_ in ESCOLHAS_PEDIDAS if e_))
confere('noite boa não deixa dia anotado', reg.d == {})
confere('datas TS-1: 31/12 termina onde 01/01 começa', x31[2] == x01[1] == 1798761600000)
n = len(ee.escritas)
antiga = copy.deepcopy(ee.ativos[f'{CAM}SAB_V2/SAB_V2_2026_12_26'])
fotos = {d for d, x in ee.inventario()['diarias'].items() if x['fonte'] == GFS}
r = rodar(ee, FonteDeMentira(hoje - um(5), rod + [hoje], fotos), hoje + um(1), modo='gravar')
nova = ee.ativos[f'{CAM}SAB_V2/SAB_V2_2026_12_26']
copia = ee.ativos[f'{CAM}SAB_BACKUP_2026_V2P/SAB_V2_2026_12_26']
confere('01/01/2027: 26/12 passa de previsão a ERA5-Land, com a previsão guardada na cópia antes',
        antiga[0].props['fonte'] == copia[0].props['fonte'] == GFS and nova[0].props['fonte'] == ERA5
        and ee.escritas[n:n + 2] == [('copiar', f'{CAM}SAB_BACKUP_2026_V2P/SAB_V2_2026_12_26'), ('gravar', f'{CAM}SAB_V2/SAB_V2_2026_12_26')])
confere('01/01/2027: o 15/01/2027 entra e a conferência passa', date(2027, 1, 15) in ee.inventario()['diarias'] and not r['problemas'])
r = rodar(ee, FonteDeMentira(hoje + um(1), rod + [hoje], fotos | {date(2027, 1, 15)}), hoje + um(1), modo='gravar')

# uma noite que falha e a seguinte: 27/12 passa de previsão a ERA5-Land, volta estragado, e é refeito
e5, r5, d27 = EarthEngineDeMentira(HISTORICO | MESES26), RegistroDeMentira(), date(2026, 12, 27)
rodar(e5, fonte, hoje, registro=r5, modo='gravar')
fotos5 = {d for d, x in e5.inventario()['diarias'].items() if x['fonte'] == GFS}
c27, k27 = f'{CAM}SAB_V2/SAB_V2_2026_12_27', f'{CAM}SAB_BACKUP_2026_V2P/SAB_V2_2026_12_27'
previsao27 = copy.deepcopy(e5.ativos[c27])
e5.estraga = lambda i: 'pr_20261227' in i.bandas and i.bandas['pr_20261227'][1].__setitem__((0, 0), 7)
noite = FonteDeMentira(d27, rod + [hoje], fotos5)
confere('noite que falha: para no dia, que fica anotado com a fonte que ia receber', recusa(rodar, e5, noite, hoje + um(1), registro=r5, modo='gravar', contem='2026_12_27')
        and r5.d == {d27: ERA5} and e5.ativos[c27][0].bandas['pr_20261227'][1][0, 0] == 7 and e5.inventario()['diarias'][d27]['fonte'] == ERA5)
e5.estraga = None
r = rodar(e5, noite, hoje + um(1), registro=r5, modo='gravar')
certo = I.montar_dia(campos_de_mentira(d27, ERA5), d27, ERA5, None, ESCOLHAS, **GRADE)
confere('noite seguinte: o dia estragado é gravado de novo com o pixel certo, a cópia continua sendo a previsão boa e a anotação sai',
        e5.ativos[c27][0].bandas['pr_20261227'][1][0, 0] == certo.bandas['pr_20261227'][1][0, 0] != 7 and not D._diferencas(previsao27, e5.ativos[k27])
        and r5.d == {} and not r['problemas'] and e5.escritas.count(('copiar', k27)) == 1)
q = rodar(e5, noite, hoje + um(1), {**ESCOLHAS, 'janela_da_precipitacao': 'outra'}, registro=r5)['plano']
confere('do dia gravado ao plano: com outra janela da precipitação, os 27 dias ERA5-Land do banco param', sum('escolhas' in m for _, m in q['parar']) == 27)
a_ = {**tudo_a, 'ramos': {**tudo_a['ramos'], 'pr': 'B'}}
fotos5 = {d for d, x in e5.inventario()['diarias'].items() if x['fonte'] == GFS}
r = rodar(e5, FonteDeMentira(d27, rod + [hoje], fotos5), hoje + um(1), a_, registro=r5, modo='gravar')
confere('o que o plano parou aparece em problemas: os 27 dias ERA5-Land do ramo antigo', len(r['plano']['parar']) == 27 and sum('ramo' in x for x in r['problemas']) == 27)
e6 = EarthEngineDeMentira(HISTORICO | {f'SAB_V2_{a}_{m:02d}' for a in (2026, 2027) for m in range(1, 13)} - {'SAB_V2_2027_12'})
r = rodar(e6, FonteDeMentira(natal - um(6), v28['rodadas']), natal, registro=RegistroDeMentira(), degraus=None, modo='gravar')
confere('noite de 20/12/2027 no ramo B: grava até 31/12/2027 e diz que 2028 parou, sem derrubar a noite; o degrau de 2025 só é pedido para 2026',
        len(r['feitos']) == 31 and sum('2028-01-0' in x for x in r['problemas']) == 4)
p26 = f'{CAM}SAB_BACKUP_2026_V2P/SAB_V2_2026_12_26'
ee.ativos[p26][0].props['fonte'] = ERA5
confere('cópia de um dia ERA5-Land nunca é sobrescrita', recusa(D.guardar_copia, ee, date(2026, 12, 26), ESCOLHAS, HISTORICO, contem='cópia'))
n, curto = len(ee.escritas), HISTORICO - {'SAB_V2_1999_07'}
confere('sem o histórico inteiro, nem a cópia nem a gravação de um dia escrevem',
        recusa(D.guardar_copia, ee, date(2026, 12, 27), ESCOLHAS, curto, contem='1999_07')
        and recusa(D.gravar_um, ee, fonte, date(2027, 2, 1), ERA5, None, ESCOLHAS, GRADE, curto, reg, contem='1999_07')     # dia novo, sem cópia
        and len(ee.escritas) == n and not reg.d)
n, nov = len(ee.escritas), HISTORICO | MESES26
confere('dia de um mês que já está na imagem mensal definitiva: gravar_um recusa, com qualquer fonte, sem anotar nem escrever',
        all(recusa(D.gravar_um, ee, fonte, date(2026, 11, 10), f, None, ESCOLHAS, GRADE, nov, reg, contem='mensal definitiva') for f in (ERA5, DEF))
        and len(ee.escritas) == n and not reg.d)
d26_, def_, lixo_ = date(2026, 12, 26), RegistroDeMentira(), copy.deepcopy(ee)
def_.d = {d26_: DEF}
lixo_.ativos[f'{CAM}SAB_V2/SAB_V2_2026_12_26'][0].props['fonte'] = 'lixo'
confere('gravar_um não põe fonte pior sobre melhor (previsão sobre ERA5-Land gravado, nem ERA5-Land sobre definitivo anotado), nem mexe em fonte desconhecida',
        recusa(D.gravar_um, ee, fonte, d26_, GFS, hoje - um(6), ESCOLHAS, GRADE, HISTORICO, reg, contem='pior')
        and recusa(D.gravar_um, ee, fonte, d26_, ERA5, None, ESCOLHAS, GRADE, HISTORICO, def_, contem='pior')
        and recusa(D.gravar_um, lixo_, fonte, d26_, ERA5, None, ESCOLHAS, GRADE, HISTORICO, reg, contem='desconhecida')
        and len(ee.escritas) == len(lixo_.escritas) == n and not reg.d)
def_.d = {d26_: 'lixo'}
confere('gravar_um com fonte desconhecida no registro: para', recusa(D.gravar_um, ee, fonte, d26_, ERA5, None, ESCOLHAS, GRADE, HISTORICO, def_, contem='registro') and len(ee.escritas) == n)


class RegistroQueEsquece(RegistroDeMentira):
    def anotar(self, dia, fonte):
        pass


confere('registro que não guardou a anotação: para antes de gravar o dia',
        recusa(D.gravar_um, ee, fonte, date(2027, 2, 1), ERA5, None, ESCOLHAS, GRADE, HISTORICO, RegistroQueEsquece(), contem='anotação') and len(ee.escritas) == n)
for nome, estraga in (('um pixel', lambda i: i.bandas['pr_20270116'][1].__setitem__((0, 0), 7)),
                      ('a máscara', lambda i: i.bandas['pr_20270116'][1].__setitem__((0, 0), np.ma.masked)),
                      ('a fonte', lambda i: i.props.__setitem__('fonte', ERA5))):
    e2 = copy.deepcopy(ee)
    e2.estraga = estraga
    e2.ativos = {k: x for k, x in e2.ativos.items() if not k.endswith('2027_01_16')}
    f2 = FonteDeMentira(hoje + um(1), [hoje + um(1)], ())
    confere(f'gravação que voltou com {nome} diferente: para e diz o dia', recusa(D.gravar_um, e2, f2, date(2027, 1, 16), GFS, hoje + um(1), ESCOLHAS, GRADE, HISTORICO, RegistroDeMentira(), contem='SAB_V2_2027_01_16'))
inv = ee.inventario()['diarias']
confere('a conferência acusa buraco, previsão curta, ERA5-Land atrasado e outra versão',
        len(D.conferir_periodo({**{d: x for d, x in inv.items() if d != date(2026, 12, 24)}, date(2026, 12, 23): {'fonte': ERA5, 'versao': 'V9'}},
                               date(2027, 1, 12), date(2026, 11, 30), v)) == 4)

# ---------------------------------------------------------------------------------------------------- 5. T-troca (sintético 1 do §4)
rng = np.random.default_rng(20261227)
dias = [date(1991, 1, 1) + um(k) for k in range((date(2027, 2, 10) - date(1991, 1, 1)).days)]


def serie(degrau, depois=date(2025, 12, 31)):
    ruido = np.zeros(len(dias))
    for k, z in enumerate(rng.normal(0, 1.5, len(dias))):
        ruido[k] = .7 * ruido[k - 1] + z
    return {d: 25 + 4 * np.cos(2 * np.pi * d.timetuple().tm_yday / 365.25) + ruido[k] + (degrau if d > depois else 0) for k, d in enumerate(dias)}


tab = X.degrau_na_emenda({('Sul', 'temperatura máxima do ar'): serie(4.), ('Norte', 'temperatura máxima do ar'): serie(0.)}, date(2025, 12, 31))
sul, norte = tab
confere(f'Sintético 1: o degrau de 4 °C na emenda é acusado (diferença {sul["diferença"]:.2f} °C, p95 natural {sul["p95_natural"]:.2f} °C)', sul['acusa'] and sul['anos'] == 30)
confere(f'Sintético 1: sem degrau, não acusa (diferença {norte["diferença"]:.2f} °C, p95 natural {norte["p95_natural"]:.2f} °C)', not norte['acusa'])
# a mão: os 30 dias depois da emenda valem k no k-ésimo ano de 1991–2020 e 0 antes; as diferenças naturais são 1, 2, ..., 30, e o p95 é 1 + 0,95 × 29 = 28,55
escada = {d: (float(d.year - 1991) if 1992 <= d.year <= 2021 else 28. if d.year == 2026 else 0.) if d.month == 1 else 0. for d in dias}
x95, = X.degrau_na_emenda({('Sul', 'x'): escada}, date(2025, 12, 31))
confere('p95 natural calculado à mão (28,55): a diferença de 28 não acusa', np.isclose(x95['p95_natural'], 28.55) and x95['diferença'] == 28 and not x95['acusa'])
falta = serie(0.)
del falta[date(2026, 1, 15)]
confere('dia sem valor na janela dos 30 dias: para', recusa(X.degrau_na_emenda, {('Sul', 'x'): falta}, date(2025, 12, 31), contem='2026-01-15'))
confere('(a) só fica a correção que melhora na base definitiva; a que não foi medida para a troca',
        X.correcoes_que_ficam(['c1', 'c2'], {'c1': True, 'c2': False}) == ['c1'] and recusa(X.correcoes_que_ficam, ['c1', 'c2'], {'c1': True}, contem='c2'))
ano = [date(2026, 1, 1) + um(k) for k in range(365)]
todos = {d: {'fonte': ERA5, 'versao': v, 'ramo_b': RB} for d in ano}
B = {c: 'B' for c in I.BANDAS_GRADE}
calma = serie(0.)
livre = X.degrau_na_emenda({(r_, n_): calma for r_ in X.REGIOES for n_ in X.VARIAVEIS}, date(2026, 12, 31))
salto = ('Sul', X.VARIAVEIS[1])
acusado = X.degrau_na_emenda({(r_, n_): serie(4., date(2026, 12, 31)) if (r_, n_) == salto else calma for r_ in X.REGIOES for n_ in X.VARIAVEIS}, date(2026, 12, 31))
confere('T-troca liberado: o plano troca os 365 dias ERA5-Land para a fonte definitiva',
        [x[0] for x in X.plano_da_troca(2026, todos, {}, B, ['c1'], {'c1': True}, livre, {})] == ano)
meio = {d: {**x, 'fonte': DEF} for d, x in todos.items()}
confere('troca interrompida: só refaz o dia definitivo anotado; e com um ERA5-Land anotado, não troca (a cópia dele ainda não presta)',
        X.plano_da_troca(2026, meio, {}, B, ['c1'], {'c1': True}, livre, {ano[4]: DEF}) == [(ano[4], DEF, None)]
        and recusa(X.plano_da_troca, 2026, todos, {}, B, ['c1'], {'c1': True}, livre, {ano[4]: ERA5}, contem='2026-01-05'))
confere('degrau acusado em outra emenda não segura a troca deste ano',
        len(X.plano_da_troca(2026, todos, {}, B, ['c1'], {'c1': True}, livre + salto25, {})) == 365)
confere('degrau acusado vai ao responsável: sem a palavra dele, para; com ela, segue',
        recusa(X.plano_da_troca, 2026, todos, {}, B, ['c1'], {'c1': True}, acusado, {}, contem='temperatura máxima do ar no Sul')
        and len(X.plano_da_troca(2026, todos, {}, B, ['c1'], {'c1': True}, acusado, {}, degrau_aceito='palavras dele (inventado)')) == 365)
confere('sem o teste do degrau, ou com dia faltando ou ainda em previsão: não troca',
        recusa(X.plano_da_troca, 2026, todos, {}, B, ['c1'], {'c1': True}, livre[:-1], {}, contem='1 de 40')
        and recusa(X.plano_da_troca, 2026, {d: x for d, x in todos.items() if d != ano[9]}, {}, B, ['c1'], {'c1': True}, livre, {}, contem='2026-01-10')
        and recusa(X.plano_da_troca, 2026, {**todos, ano[-1]: {'fonte': GFS, 'versao': v}}, {}, B, ['c1'], {'c1': True}, livre, {}, contem='2026-12-31'))
confere('ramo A: sem a régua da troca e a regra do ano completo decididas por ele, para e diz quais',
        recusa(X.plano_da_troca, 2026, todos, {}, {**B, 'pr': 'A'}, ['c1'], {'c1': True}, livre, {}, contem='regua_da_troca'))

# ---------------------------------------------------------------------------------------------------- 6. recalibração (sintético 2 do §4)
dd = [date(1986, 1, 1) + um(k) for k in range((date(2025, 12, 31) - date(1986, 1, 1)).days + 1)]
nd, estacao = len(dd), np.array([np.cos(2 * np.pi * d.timetuple().tm_yday / 365.25) for d in dd])[:, None]
ref = {'tasmax': 28 + 4 * estacao + rng.normal(0, 2, (nd, 2)), 'u2': rng.gamma(4, .5, (nd, 2)), 'rsds': np.clip(18 + 5 * estacao + rng.normal(0, 3, (nd, 2)), 1, 30),
       'pr': np.where(rng.random((nd, 2)) < .4, rng.gamma(.8, 12, (nd, 2)), 0), 'hurs': np.clip(70 + 10 * estacao + rng.normal(0, 9, (nd, 2)), 5, 100)}
era = {'tasmax': ref['tasmax'] - 1.5, 'u2': ref['u2'] * .8, 'rsds': ref['rsds'] / .94, 'pr': ref['pr'] * .7, 'hurs': 100 * (ref['hurs'] / 100) ** 1.3}
teste = np.array([d.year >= 2016 for d in dd])
for c, tol in (('tasmax', 1e-6), ('u2', 1e-6), ('rsds', 1e-6), ('pr', .05), ('hurs', .3)):
    par = C.ajustar(c, era[c], ref[c], dd, periodo=(1986, 2015))
    fim_ = C.aplicar(c, era[c][teste], [d for d, t in zip(dd, teste) if t], par, claro=np.full((teste.sum(), 2), 99.) if c == 'rsds' else None)
    a, b = np.mean(era[c][teste] - ref[c][teste]), np.mean(fim_ - ref[c][teste])
    confere(f'Sintético 2, {c}: viés de {a:+.3f} para {b:+.4f} {I.TABELA[c]["units"]} (ajuste 1986–2015, teste 2016–2025)', abs(b) < tol < abs(a))
par = C.ajustar('pr', era['pr'], ref['pr'], dd, periodo=(1986, 2015))
jan = [date(2026, 1, 1)]
alto = C.aplicar('pr', np.array([[1000., 0.]]), jan, par)
confere('teto da precipitação: 1,5 × o maior dia da referência, sem cortar o valor bruto', alto[0, 0] == 1000. and alto[0, 1] == 0
        and np.isclose(C.aplicar('pr', np.array([[par[1]['maior'][0] * 1.4, 0]]), jan, par)[0, 0], min(par[1]['maior'][0] * 1.4 * par[1]['fator'][0], par[1]['maior'][0] * 1.5)))
confere('radiação solar nunca acima da de céu claro, e sem o céu claro para',
        C.aplicar('rsds', np.array([[40., 40.]]), jan, C.ajustar('rsds', era['rsds'], ref['rsds'], dd, periodo=(1986, 2015)), claro=np.array([[25., 25.]])).max() == 25
        and recusa(C.aplicar, 'rsds', np.array([[40., 40.]]), jan, C.ajustar('rsds', era['rsds'], ref['rsds'], dd, periodo=(1986, 2015))))
# a mão: 101 dias de janeiro com ERA5-Land = 0, 1, ..., 100 e referência = x²/100; os quantis de 20% e 25% dão (20, 4) e (25, 6,25), e 22,5 vira 5,125
j101 = [date(2000 + k // 31, 1, 1 + k % 31) for k in range(101)]
cem = np.arange(101.)[:, None]


def ajustar_janeiro(c, e_, r_):
    outros = [date(2000, m, 1) for m in range(2, 13)]                       # um dia nos outros meses, só para o ajuste aceitar
    return C.ajustar(c, np.vstack([e_, np.ones((11, 1))]), np.vstack([r_, np.ones((11, 1))]), j101 + outros, periodo=(2000, 2003))


confere('quantis de 5 em 5, à mão: umidade relativa do ar de 22,5% vira 5,125%',
        np.isclose(C.aplicar('hurs', np.array([[22.5]]), jan, ajustar_janeiro('hurs', cem, cem ** 2 / 100))[0, 0], 5.125))
confere('fator da média limitado a 5: vento a 2 m de 0,1 no ERA5-Land e 1,0 m/s na referência dá 5, não 10',
        ajustar_janeiro('u2', np.full((101, 1), .1), np.ones((101, 1)))[1]['fator'][0] == 5)
confere('mês sem dado no período do ajuste: para', recusa(C.ajustar, 'pr', era['pr'], ref['pr'], dd, periodo=(2030, 2031)))
confere('janela do fator C3: os últimos 5 anos completos da referência (Emenda 10 do D38, item 2)',
        C.janela_c3(range(1961, 2026), 2027) == (2021, 2025) and C.janela_c3(range(1961, 2027), 2027) == (2022, 2026) and recusa(C.janela_c3, [2024, 2025], 2027))
confere('fator C3 limitado a 0,8 e 1,5', C.fator_c3(120, 100) == 1.2 and C.fator_c3(300, 100) == 1.5 and C.fator_c3(10, 100) == .8 and C.fator_c3(5, 0) == 1)

# ---------------------------------------------------------------------------------------------------- 7. a troca do ano, de ponta a ponta, e o código
ee3 = EarthEngineDeMentira()
ee3.ativos = {}
for d in ano:
    i = I.montar_dia(campos_de_mentira(d, ERA5), d, ERA5, None, ESCOLHAS, **GRADE)
    ee3.ativos[f'{CAM}SAB_V2/{i.id}'] = (i, *D.datas_ms(d))
r3 = RegistroDeMentira()
troca = dict(registro=r3, correcoes=['c1', 'c2'], medidas={'c1': True, 'c2': False})
falho = copy.deepcopy(ee3)
falho.mensais.remove('SAB_V2_1999_07')
confere('troca do ano sem o histórico inteiro: para por isso, antes de olhar o T-troca, e nada escreve',
        recusa(D.trocar_ano, falho, fonte, 2026, ESCOLHAS, GRADE, degraus=[], contem='1999_07', **troca) and not falho.escritas)
c05 = f'{CAM}SAB_V2/SAB_V2_2026_01_05'
ee3.estraga = lambda i: 'pr_20260105' in i.bandas and i.bandas['pr_20260105'][1].__setitem__((0, 0), 7)
parou = recusa(D.trocar_ano, ee3, FonteDeMentira(ano[-1], []), 2026, ESCOLHAS, GRADE, degraus=livre, contem='2026_01_05', **troca)
ee3.estraga = None
feitos = D.trocar_ano(ee3, FonteDeMentira(ano[-1], []), 2026, ESCOLHAS, GRADE, degraus=livre, **troca)
confere('troca do ano que falhou em 05/01: a segunda chamada refaz esse dia e segue, com a cópia ERA5-Land intacta',
        parou and len(feitos) == 361 and feitos[0][0] == date(2026, 1, 5) and ee3.ativos[c05][0].bandas['pr_20260105'][1][0, 0] != 7 and not r3.d)
confere('a base definitiva recebe só a correção que melhorou nela', PEDIDAS[-1] == (DEF, ['c1']) and PEDIDAS[0] == (ERA5, None))
confere('troca de 2026: 365 dias definitivos, cada um com a cópia ERA5-Land antes',
        {x['fonte'] for x in ee3.inventario()['diarias'].values()} == {DEF}
        and sum(k.startswith(CAM + 'SAB_BACKUP_2026_V2P/') and i[0].props['fonte'] == ERA5 for k, i in ee3.ativos.items()) == 365)
import juntar_mes_v2 as J  # noqa: E402
pend = os.path.join(TMP, 'PONTOS_PENDENTES_2026.csv')
open(pend, 'w').close()
jan26 = [ee3.ativos[f'{CAM}SAB_V2/SAB_V2_2026_01_{k:02d}'][0] for k in range(1, 32)]
confere('os 31 dias definitivos de janeiro são aceitos pela junção do mês que já existe', J.juntar_mes(jan26, 2026, 1, pend).id == 'SAB_V2_2026_01')
T.TRAVA_LIGADA = True
confere('troca do ano com a trava ligada: recusa', recusa(D.trocar_ano, ee3, fonte, 2026, ESCOLHAS, GRADE, degraus=livre, contem='trava', **troca))
modulos = [m for m in sorted(os.listdir(AQUI)) if m.endswith('.py') and not m.startswith('teste_')]
importados = {(a.name if isinstance(no, ast.Import) else no.module).split('.')[0] for m in modulos for no in ast.walk(ast.parse(open(os.path.join(AQUI, m), encoding='utf-8').read()))
              if isinstance(no, (ast.Import, ast.ImportFrom)) for a in no.names}
confere('nenhum módulo da rotina importa o Earth Engine, a rede ou subprocess', not importados & {'ee', 'google', 'requests', 'urllib', 'subprocess', 'socket'})

print(f'\n{ok} ok, {falhas} falha(s)')
sys.exit(1 if falhas else 0)
