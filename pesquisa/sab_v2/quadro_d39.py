"""Quadro final do D39: a grade própria contra o BR-DWGD, nos mesmos pontos e dias, com a rede guardada e as contagens.

[23/12/2026] Item (9) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Quadro final contra o BR-DWGD, com a rede guardada
e as contagens." Teste pesquisa/sab_v2/teste_quadro_d39.py. Só com dados sintéticos; rodar de verdade pede outro "pode" dele.

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - §3, passo 7, e §4: por variável, região e período, com IC 95% por reamostragem em blocos e Holm; classes e margens do D38
    (d38.classificar, sem número novo): |viés| % é a métrica principal ([24/12/2026] nas temperaturas máxima e mínima do ar, |viés| em °C, com margem
    de 0,2 °C, também no teste do pixel, e a % ao lado, só como leitura), e r, KGE,
    NSE, MAE e RMSE também vetam. Melhora entra; não piorar além da margem entra com aviso; veto vai ao §5;
  - períodos: PER-A (1961–1990 e 1991–2025); família de Holm: HOLM-1 (por período, variável e métrica, com os 11 estratos);
  - unidade: o pixel de 0,1°, pelas estações de teste dentro dele, juntas, nos mesmos dias (Emenda da unidade do ponto, itens 1 e 2); blocos de
    2° pela coordenada do pixel, 2.000 sorteios, semente 20261217; blocos de 1° e 4° só como sensibilidade (Emenda 3, item 11, B3);
  - teste do pixel (PP1, PP-10), só nas células que vão ao tratamento individual (veto ou QF-4): reamostragem por ano civil, 2.000 sorteios, a mesma semente, família de um pixel só (H2),
    e o p de Benjamini e Hochberg ao lado, só como leitura; menos de 10 anos civis com 80% dos dias: "sem verificação própria";
  - contagens (Emenda do §5 e Emenda da unidade do ponto, item 5): pixels que ficam no BR-DWGD, avaliados e sem verificação própria, cada uma
    com a porcentagem do total de pixels da grade naquela variável × região × período; sem régua;
  - o degrau de 1990/1991 (DG-2), com o BR-DWGD como seria entregue (VD-1 e ET-1);
  - VZ-1(b): se o satélite entrar na grade, os estação × mês marcados saem da precipitação, nas duas grades, com a contagem;
  - §3, passo 6: as métricas do autor das duas grades, por região, variável e período, só como leitura; LA-3: as estações com o aviso
    "homogeneidade não concluída", por variável e região;
  - 17-A: quantas guardadas foram corrigidas na data e, ao lado, a validação sem a correção, só como leitura.

Leituras declaradas (⚠, para a revisão; onde for escolha, "decidido pela recomendação"):
  ⚠ estações de teste: as da validação cruzada por blocos e as da rede guardada, juntas ("São as da validação cruzada e da rede guardada", l.292); a
    cruzada, a guardada e a de uma estação de fora saem também separadas, só como leitura; não há verdade independente ligada: aviso "sem
    verdade independente" (D38, emenda 5, item 3.3), e o BR-DWGD usa muitas dessas estações, o que o favorece;
  ⚠ no pixel com mais de uma estação, juntam-se os pares estação × dia; o pixel entra na célula com pelo menos 365 dias distintos no período (QF-2);
    [24/12/2026] item 11 do código único: a mesma conta só com os pixels de 10 anos ou mais (o mínimo da PP-10) sai ao lado, com a classe que muda
    marcada; não decide nada;
  ⚠ no ponto da estação, a grade própria é a prevista sem ela; o BR-DWGD é o do pixel que a contém;
  ⚠ déficit de pressão de vapor e evapotranspiração de referência: medidos e previstos pela mesma conta da grade (grade_d39.derivadas), das variáveis
    da própria estação, só nos dias em que todas existem;
  ⚠ um pixel é testado se o Brasil, a região dele ou o clima dele for ao tratamento individual (veto em alguma das seis métricas, ou QF-4); região com menos de 10
    unidades segue o clima, e clima com menos de 10, o Brasil (D38 §1.1, item 5);
  ⚠ piora estimada do |viés| acima da margem com o IC cruzando o zero ('aviso' do D38) leva a célula ao tratamento individual (QF-4); nas outras
    cinco métricas, é só aviso; [24/12/2026] item 12: os avisos dizem qual é o caso (acima da margem sem significância; piora certa dentro da margem; não
    inferioridade não provada), os dois últimos só na métrica principal; a regra não muda;
  ⚠ [24/12/2026] com os `candidatos` da fase 1, os passos 1 a 4 do §5 rodam aqui (individual_d39; F-1, item 6 do código único): o método é trocado nas
    células com veto e o quadro sai de novo, uma vez; "ficam no BR-DWGD" é, então, o passo 5, e a situação da célula diz isso. O quadro de antes sai em QUADRO_ANTES_DO_TRATAMENTO.csv.
    Sem os `candidatos`, "ficam no BR-DWGD" é provisório;
  ⚠ o déficit de pressão de vapor e a evapotranspiração de referência não têm método próprio: na célula com veto só deles, nada é trocado, e eles
    seguem as variáveis de que são calculados;
  ⚠ a célula sem veto que passe a ter veto depois da troca (uma região trocada pesa no clima e no Brasil) vai ao passo 5, sem segunda volta;
  ⚠ [24/12/2026] item 7 do código único, só leitura, sem mudar quem decide: a referência prevista sem a estação contra a grade própria (depois do tratamento
    individual), por célula, com as mesmas classes; o aviso na célula em que a rede guardada sozinha dá veto e a validação cruzada por blocos, não; e a
    porcentagem das estações de teste que o autor do BR-DWGD usou, quando a lista dele for dada, por coordenada a até 1 km (a distância do mesmo sítio);
  ⚠ P-0: o pixel sem estação de teste em célula com veto fica com a grade própria (1a), contado nas células que terminam com veto;
  ⚠ VZ-1(b) vale aqui para toda estação de teste, também as da validação cruzada;
  ⚠ no teste do pixel entram todos os anos com par; os 80% dos dias só contam para o mínimo de 10 anos;
  ⚠ DG-2: a porcentagem é sobre a média da fonte de 1961–1990 no mesmo pixel e dias.
Só a biblioteca padrão, numpy e módulos do D39. Sem Earth Engine por si. `rodar` grava só na pasta dada.
"""
import copy
import csv
import math
import os
import sys
from datetime import date

import numpy as np

import brdwgd_d39 as BR
import camadas_d39 as CAM
import avisos_525_d39 as AV
import climas_d39 as CL
import grade_d39 as GR
import grade_meses_d39 as GM
import individual_d39 as ID
import listas_copias_d39 as LCP
import pixel_d39 as PX
import metricas_autor_d39 as MA
import ponto_d39 as PO
import qc_d39 as QC
import satelite_1981_d39 as S8
import satelite_d39 as SAT
from d38 import MENOR_MELHOR, N_MIN, classificar, margem

P = GR.P
VARIAVEIS = ('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')
NOME = {**{c: v for v, c in GR.CURTOS.items()}, 'vpd': 'déficit de pressão de vapor do ar', 'eto': 'evapotranspiração de referência'}
UNIDADE = {'pr': 'mm', 'tasmax': '°C', 'tasmin': '°C', 'hurs': '%', 'u2': 'm/s', 'rsds': 'MJ/m²', 'vpd': 'kPa', 'eto': 'mm'}
METRICAS = ('|viés| %', 'r', 'KGE', 'NSE', 'MAE', 'RMSE')
PRINCIPAL = METRICAS[0]
GRAUS = CAM.GRAUS                                                       # [24/12/2026] código único, item 5
PERIODOS = (('1961–1990', 1961, 1990), ('1991–2025', 1991, 2025))                       # PER-A
MIN_DIAS = 365                                                           # QF-2: o mínimo por unidade do código do D37
REFERENCIA = S8.REFERENCIA
TRATAR = 'tratamento individual (§5)'
MIN_ANOS, FRACAO_DO_ANO = 10, 0.8                                                      # PP-10
DECIDE, GUARDADA = 'cruzada por blocos e guardada', 'rede guardada'
SEM_CORR = 'sem a correção da data, '                                                   # 17-A
CRUZADA = 'cruzada por blocos'
COM_AJUSTES = f'{DECIDE}, BR-DWGD com os ajustes do vento no Sul (só leitura)'                # [24/12/2026] item 8
DEZ_ANOS = f'{DECIDE}, só pixels de 10 anos ou mais (só leitura)'                          # [24/12/2026] item 11
POSTOS_DO_INMET = 'postos da ANA operados pelo INMET, pela distância à convencional mais próxima (AI-1)'                     # [24/12/2026] item 12
QUE_HOUVE_COM_O_POSTO = {'até 1 km': 'seguem as regras já escritas das duplicatas, mesmo os que não deram duplicata',
                         'de 1 a 10 km': 'saíram do posto os dias em que a convencional tem valor', 'mais de 10 km': 'ficam como estão, salvo o que for cópia pela regra das cópias (nº 496)',
                         'empate': 'duas convencionais à mesma distância: nenhum dia retirado'}
PASSO_5 = 'BR-DWGD nos pixels com veto próprio (§5, passo 5)'
D0, D1 = date(1961, 1, 1).toordinal(), date(2025, 12, 31).toordinal()
ANO = np.array([date.fromordinal(d).year for d in range(D0, D1 + 1)], np.int16)
COLUNAS = ('variável', 'unidade', 'período', 'conjunto', 'bloco_graus', 'tipo_de_estrato', 'estrato', 'métrica', 'unidades', 'BR-DWGD', 'grade_própria',
           'diferença', 'ic_inferior', 'ic_superior', 'p', 'p_holm', 'classe', 'classe_com_metade_da_margem', 'classe_com_o_dobro_da_margem',
           'muda_com_a_margem', 'papel', 'muda_com_o_bloco', 'muda_com_10_anos')
COLUNAS_CELULA = ('variável', 'período', 'tipo_de_estrato', 'estrato', 'unidades', 'pixels_com_menos_de_365_dias', 'situação', 'métricas_com_veto', 'avisos')
COLUNAS_PIXEL = ('variável', 'unidade', 'período', 'linha', 'coluna', 'região', 'clima', 'estações', 'pares', 'anos_válidos', 'veredito', 'métrica', 'BR-DWGD',
                 'grade_própria', 'diferença', 'ic_inferior', 'ic_superior', 'p', 'p_bh', 'classe')
COLUNAS_CONTA = ('variável', 'período', 'tipo_de_estrato', 'estrato', 'pixels', 'ficam_no_BR-DWGD', 'ficam_no_BR-DWGD_%', 'avaliados', 'avaliados_%',
                 'sem_verificação_própria', 'sem_verificação_própria_%', 'com_estação_e_menos_de_10_anos',
                 'sem_estação_em_célula_com_veto', 'sem_estação_em_célula_com_veto_%')
COLUNAS_TRATAMENTO = ('variável', 'período', 'tipo_de_estrato', 'estrato', 'causa', 'situação_antes', 'métricas_com_veto_antes', 'método_nacional', 'método_da_célula',
                      'métodos_por_dobra', 'pixels_na_escolha', 'unidade_do_|viés|', '|viés|_por_método', 'situação_depois', 'métricas_com_veto_depois',
                      'pixels_da_grade_com_outro_método', 'altitude_mediana_dos_pixels_com_estação_m', 'altitude_mediana_da_célula_m')

COLUNAS_REFERENCIA = tuple('referência' if x == 'BR-DWGD' else x for x in COLUNAS if x not in ('conjunto', 'muda_com_o_bloco'))
COLUNAS_DO_AUTOR = ('variável', 'região', 'conjunto', 'estações_de_teste', 'usadas_pelo_autor', 'usadas_pelo_autor_%')
KM_MESMO_SITIO = 1.0
COLUNAS_AUTOR = ('variável', 'período', 'região', 'conjunto', 'grade', 'estações', 'dias') + MA.NOMES + ('aviso',)


# ------------------------------------------------------------------------------------------------ métricas por somas
def somas(anos, o, s, centro):
    """(anos, anos × 8: n, Σo', Σs', Σo'², Σs'², Σo's', Σ|s−o|, Σ(s−o)²), com o' = o − centro."""
    a, i = np.unique(anos, return_inverse=True)
    x, y, d = o - centro, s - centro, s - o
    cols = (np.ones(len(o)), x, y, x * x, y * y, x * y, np.abs(d), d * d)
    return a, np.stack([np.bincount(np.asarray(i).reshape(-1), c, minlength=len(a)) for c in cols], axis=1)


def das_somas(S, centro):
    """{métrica: valores} de somas (... × 8), com as contas do cascata/metricas.metricas."""
    n, so, ss, soo, sss, sos, sad, sdd = np.moveaxis(np.asarray(S, float), -1, 0)
    with np.errstate(divide='ignore', invalid='ignore'):
        mo, ms = so / n, ss / n
        vo, vs = (np.where(q / n - m ** 2 > 1e-12 * q / n, q / n - m ** 2, 0.0) for q, m in ((soo, mo), (sss, ms)))   # série constante: 0
        r = (sos / n - mo * ms) / np.sqrt(vo * vs)
        m_o, m_s = mo + centro, ms + centro
        beta, gama = m_s / m_o, (np.sqrt(vs) / m_s) / (np.sqrt(vo) / m_o)
        out = {PRINCIPAL: np.abs(100 * (beta - 1)), GRAUS: np.abs(ms - mo), 'r': r, 'KGE': 1 - np.sqrt((r - 1) ** 2 + (beta - 1) ** 2 + (gama - 1) ** 2),
               'NSE': 1 - sdd / (vo * n), 'MAE': sad / n, 'RMSE': np.sqrt(sdd / n)}
    return {k: np.where(np.isfinite(v), v, np.nan) for k, v in out.items()}


def metricas_de(curto):
    """As seis métricas que decidem, com a principal primeiro."""
    return ((GRAUS,) + METRICAS[1:]) if NOME[curto] in CAM.EM_GRAUS else METRICAS


def das_temperaturas(curto):
    """(métricas que decidem, métricas só de leitura) da variável."""
    return metricas_de(curto), (PRINCIPAL,) if NOME[curto] in CAM.EM_GRAUS else ()


# ------------------------------------------------------------------------------------------------ medido e previsto nas estações
def pares(medidas, erros, cadastro):
    """{curto: {estação: (dias, medido, previsto)}} das 8 variáveis. `medidas`: {(rede, estação, variável): Serie}; `erros`: {variável:
    {estação: (dias, previsto − medido)}}."""
    series = {}
    for (_r, st, var), s in medidas.items():
        if (st, var) in series:
            raise ValueError(f'a estação {st} tem {var} em duas redes')
        series[(st, var)] = s
    out = {c: {} for c in VARIAVEIS}
    for var, por_est in erros.items():
        for st, (dias, e) in por_est.items():
            s = series[(st, var)]
            dias = np.asarray(dias, np.int32)
            fica = (dias >= D0) & (dias <= D1)
            dias, e = dias[fica], np.asarray(e, float)[fica]
            i = np.searchsorted(s.dia, dias)
            if len(dias) and ((i >= len(s.dia)).any() or (s.dia[np.minimum(i, len(s.dia) - 1)] != dias).any()):
                raise ValueError(f'{var}, {st}: erro num dia sem medida')
            v = np.asarray(s.valor, float)[i]
            ha = ~np.isnan(v) & ~np.isnan(e)
            if ha.any():
                out[GR.CURTOS[var]][st] = (dias[ha], v[ha], v[ha] + e[ha])
    cad = {c['estação']: c for c in cadastro}
    doy = np.array([date.fromordinal(d).timetuple().tm_yday for d in range(D0, D1 + 1)])
    for curto, usa in (('vpd', ('tasmax', 'tasmin', 'hurs')), ('eto', ('tasmax', 'tasmin', 'hurs', 'u2', 'rsds'))):
        juntos = []
        for st in out['tasmax']:
            if any(st not in out[c] for c in usa) or (curto == 'eto' and cad[st].get('altitude') is None):
                continue
            dias = out[usa[0]][st][0]
            for c in usa[1:]:
                dias = np.intersect1d(dias, out[c][st][0], assume_unique=True)
            if len(dias):
                q = [np.searchsorted(out[c][st][0], dias) for c in usa]
                juntos.append((st, dias, *[np.stack([out[c][st][k][i] for c, i in zip(usa, q)]) for k in (1, 2)]))
        if not juntos:
            continue
        lat = np.concatenate([np.full(len(d), float(cad[st]['latitude'])) for st, d, _o, _s in juntos])
        alt = np.concatenate([np.full(len(d), float(cad[st].get('altitude') or 0.0)) for st, d, _o, _s in juntos])
        j = doy[np.concatenate([d for _st, d, _o, _s in juntos]) - D0]
        contas = []
        for k in (2, 3):
            x = np.concatenate([t[k] for t in juntos], axis=1)
            v = np.empty(len(j))
            for dia in np.unique(j).tolist():
                q = j == dia
                u2, rs = (x[3, q], x[4, q]) if curto == 'eto' else (np.nan, np.nan)
                vpd, eto = GR.derivadas(x[0, q], x[1, q], x[2, q], u2, rs, lat[q], alt[q], dia)
                v[q] = np.where(eto < 0, 0.0, eto) if curto == 'eto' else vpd
            contas.append(v)
        ini = 0
        for st, dias, _o, _s in juntos:
            fim = ini + len(dias)
            o, s = contas[0][ini:fim], contas[1][ini:fim]
            ha = np.isfinite(o) & np.isfinite(s)
            out[curto][st] = (dias[ha], o[ha], s[ha])
            ini = fim
    return out


def sem_marcados(das_estacoes, marcados):
    """(os pares da precipitação sem os estação × mês marcados, {'estação_mês', 'pares'} retirados) — VZ-1(b)."""
    tira = {}
    for st, (ano, mes) in marcados:
        tira.setdefault(st, set()).add(ano * 12 + mes - 1)
    out, meses, n = {}, set(), 0
    for st, (dias, o, s) in das_estacoes.items():
        if st in tira:
            m = S8._meses(dias)
            fora = np.isin(m, list(tira[st]))
            meses |= {(st, x) for x in np.unique(m[fora]).tolist()}
            n += int(fora.sum())
            dias, o, s = dias[~fora], o[~fora], s[~fora]
        if len(dias):
            out[st] = (dias, o, s)
    return out, {'estação_mês': len(meses), 'pares': n}


# ------------------------------------------------------------------------------------------------ unidades (pixels)
def unidades(das_estacoes, br, pixel_de):
    """{pixel: {'estações', 'dias' (de cada par), 'anos', 'medido', 'própria', 'BR'}} de uma variável, só nos dias com os três valores. `br`: {pixel: série
    de D0 a D1}; `pixel_de`: {estação: pixel}."""
    junta = {}
    for st, (dias, o, s) in das_estacoes.items():
        p = pixel_de.get(st)
        if p is None or p not in br:
            continue
        b = np.asarray(br[p], float)[dias - D0]
        ha = np.isfinite(b)
        if ha.any():
            junta.setdefault(p, []).append((st, dias[ha], o[ha], s[ha], b[ha]))
    out = {}
    for p, xs in junta.items():
        dias = np.concatenate([x[1] for x in xs])
        out[p] = {'estações': sorted((x[0] for x in xs), key=GR._oc1), 'dias': dias, 'anos': ANO[dias - D0],
                  'medido': np.concatenate([x[2] for x in xs]), 'própria': np.concatenate([x[3] for x in xs]),
                  'BR': np.concatenate([x[4] for x in xs])}
    return out


def do_periodo(u, a, b):
    """As somas por ano das duas grades na unidade, no período de `a` a `b`; None sem nenhum par."""
    q = (u['anos'] >= a) & (u['anos'] <= b)
    if not q.any():
        return None
    o = u['medido'][q]
    centro = float(o.mean())
    anos, S = somas(u['anos'][q], o, u['própria'][q], centro)
    _a, B = somas(u['anos'][q], o, u['BR'][q], centro)
    dias = np.unique(u['dias'][q])
    conta = dict(zip(*[x.tolist() for x in np.unique(ANO[dias - D0], return_counts=True)]))
    validos = sum(n >= FRACAO_DO_ANO * (366 if ano % 4 == 0 and (ano % 100 or ano % 400 == 0) else 365) - 1e-9 for ano, n in conta.items())
    return {'anos': anos, 'própria': S, 'BR': B, 'centro': centro, 'pares': int(q.sum()), 'dias': len(dias), 'anos_válidos': validos}


# ------------------------------------------------------------------------------------------------ célula (§4)
def _regras_do_sorteio(regras, graus):
    d = regras['decisão']
    return {**regras, 'bloco_graus': graus, 'sorteios': d['sorteios'], 'semente': d['semente'], 'nível_do_ic': d['nível_do_ic'],
            'soma_no_numerador_e_no_denominador_do_p': d['soma_no_numerador_e_no_denominador_do_p']}


def _holm(ps):
    ordem = sorted(range(len(ps)), key=lambda i: ps[i])
    out, mx = [0.0] * len(ps), 0.0
    for j, i in enumerate(ordem):
        mx = max(mx, min(1.0, (len(ps) - j) * ps[i]))
        out[i] = mx
    return out


def celulas(por_pixel, onde, regras, graus, cache, metricas=METRICAS, leitura=()):
    """As linhas de uma variável × período × conjunto: 6 métricas nos 11 estratos, com a família de Holm da HOLM-1. `por_pixel`: {pixel:
    saída do do_periodo}; `onde`: {pixel: {'latitude', 'longitude', 'região', 'clima'}}. As métricas de `leitura` saem com os números e sem classe."""
    rg = _regras_do_sorteio(regras, graus)
    valem = {p: x for p, x in por_pixel.items() if x is not None and x['dias'] >= MIN_DIAS}
    linhas = {p: {'A': {k: float(v) for k, v in das_somas(x['BR'].sum(axis=0), x['centro']).items()},
                  'A+': {k: float(v) for k, v in das_somas(x['própria'].sum(axis=0), x['centro']).items()}} for p, x in valem.items()}
    out = []
    for m in tuple(metricas) + tuple(leitura):
        grupo = []
        for tipo, estrato in CAM._estratos(regras):
            quais = sorted(p for p in linhas if tipo == 'Brasil' or onde[p][tipo] == estrato)
            r = CAM._comparar(linhas, onde, quais, m, rg, cache.setdefault(graus, {}))
            grupo.append({'bloco_graus': graus, 'tipo_de_estrato': tipo, 'estrato': estrato, 'métrica': m, 'unidades': r['n'], 'BR-DWGD': r['atual'],
                          'grade_própria': r['novo'], **{k: r[k] for k in ('diferença', 'ic_inferior', 'ic_superior', 'p')}})
        for x, ph in zip(grupo, _holm([x['p'] for x in grupo])):                          # estrato sem dado entra com p = 1
            x['p_holm'] = ph
            x['classe'], meia, dupla = ('sem dado' if x['diferença'] is None else classificar(
                m, x['BR-DWGD'], x['diferença'], x['ic_inferior'], x['ic_superior'], x['unidades'], f, ph) for f in (1.0, 0.5, 2.0))
            x.update({'classe_com_metade_da_margem': meia, 'classe_com_o_dobro_da_margem': dupla,                   # D38 §1.2: só informação
                      'muda_com_a_margem': 'sim' if {meia, dupla} != {x['classe']} else 'não'})
            if m in leitura:
                x.update({'p_holm': None, 'classe': CAM.SO_LEITURA, 'classe_com_metade_da_margem': '', 'classe_com_o_dobro_da_margem': '', 'muda_com_a_margem': ''})
        out += grupo
    return out


def com_dez_anos(por_pixel, onde, regras, cache, principais, metricas=METRICAS, leitura=()):
    """[24/12/2026] Item 11, só leitura: as linhas do celulas() só com os pixels de 10 anos ou mais (o mínimo da PP-10), e se a classe de cada uma muda contra
    as `principais`, as do mínimo de 365 dias."""
    so = {p: x for p, x in por_pixel.items() if x is not None and x['anos_válidos'] >= MIN_ANOS}
    return [{**x, 'muda_com_10_anos': '' if x['métrica'] in leitura else 'sim' if x['classe'] != y['classe'] else 'não'}
            for x, y in zip(celulas(so, onde, regras, regras['decisão']['bloco_graus'], cache, metricas, leitura), principais)]


def _aviso(x, principal):
    """[24/12/2026] Item 12 (QF-4): os avisos de uma linha, dizendo qual é o caso; a regra não muda. Os dois da margem, só na métrica principal."""
    m, sinal = x['métrica'], 1 if x['métrica'] in MENOR_MELHOR else -1
    dif, lo = sinal * (x.get('diferença') or 0.0), min((sinal * x[k] for k in ('ic_inferior', 'ic_superior') if x.get(k) is not None), default=0.0)
    if x['classe'] == 'aviso':
        por_que = 'o p de Holm não é menor que 0,05' if lo > 0 else 'o IC cruza o zero'
        return [f'{m}: piora estimada acima da margem, sem significância ({por_que})']
    if x['classe'] != 'neutro_pior' or not principal or x.get('ic_superior') is None:
        return []
    hi = max(sinal * x['ic_inferior'], sinal * x['ic_superior'])
    return ([f'{m}: piora certa (o IC não cruza o zero), dentro da margem'] if dif > 0 and lo > 0 else []) + (
        [f'{m}: não inferioridade não provada: o IC passa da margem'] if hi >= margem(m, x['BR-DWGD']) else [])


def julgar(linhas, regras, metricas=METRICAS):
    """[{estrato, 'situação', 'métricas_com_veto', 'avisos'}] dos 11 estratos de uma variável × período (§4)."""
    out = []
    for tipo, estrato in CAM._estratos(regras):
        dele = {x['métrica']: x for x in linhas if x['estrato'] == estrato and x['tipo_de_estrato'] == tipo}
        vetos = [m for m in metricas if dele[m]['classe'] == 'veto']
        avisos = [a for m in metricas for a in _aviso(dele[m], m == metricas[0])]
        n = dele[metricas[0]]['unidades']
        if n < N_MIN:
            segue = {'Brasil': 'sem veredito', 'região': 'segue o clima', 'clima': 'segue o Brasil'}[tipo]
            situacao = f'menos de {N_MIN} unidades: {segue}'
        elif vetos:
            situacao = f'veto: {TRATAR}'
        elif dele[metricas[0]]['classe'] == 'aviso':                                     # QF-4
            situacao = f'piora do |viés| acima da margem: {TRATAR}'
        else:
            situacao = 'entra' if dele[metricas[0]]['classe'] == 'melhora' else 'entra com aviso'
        out.append({'tipo_de_estrato': tipo, 'estrato': estrato, 'unidades': n, 'situação': situacao, 'métricas_com_veto': vetos, 'avisos': avisos})
    return out


def com_veto(situacoes):
    """{'Brasil': bool, 'região': {…}, 'clima': {…}} dos estratos que vão ao tratamento individual."""
    v = {(x['tipo_de_estrato'], x['estrato']) for x in situacoes if x['situação'].endswith(TRATAR)}
    return {'Brasil': ('Brasil', 'Brasil') in v, 'região': {e for t, e in v if t == 'região'}, 'clima': {e for t, e in v if t == 'clima'}}


# ------------------------------------------------------------------------------------------------ pixel (§5)
def testar_pixel(x, regras, sorteios, metricas=METRICAS, leitura=()):
    """As 6 métricas de um pixel (BR-DWGD, grade própria, diferença, IC e p por reamostragem dos anos civis) e a classe do §4. `sorteios`: {anos: contagens
    sorteios × anos}, guardadas entre pixels."""
    n = len(x['anos'])
    d = regras['decisão']
    if n not in sorteios:
        rng = np.random.default_rng(d['semente'])
        s = rng.integers(0, n, (d['sorteios'], n))
        c = np.zeros((d['sorteios'], n))
        np.add.at(c, (np.repeat(np.arange(d['sorteios']), n), s.ravel()), 1)
        sorteios[n] = c
    a, b = das_somas(x['BR'].sum(axis=0), x['centro']), das_somas(x['própria'].sum(axis=0), x['centro'])
    ra, rb = das_somas(sorteios[n] @ x['BR'], x['centro']), das_somas(sorteios[n] @ x['própria'], x['centro'])
    um, alfa, out = d['soma_no_numerador_e_no_denominador_do_p'], 1 - d['nível_do_ic'], []
    for m in tuple(metricas) + tuple(leitura):
        va, vb = float(a[m]), float(b[m])
        dif = rb[m] - ra[m]
        dif = dif[np.isfinite(dif)]
        if not (math.isfinite(va) and math.isfinite(vb)) or not len(dif):
            out.append({'métrica': m, 'BR-DWGD': None, 'grade_própria': None, 'diferença': None, 'ic_inferior': None, 'ic_superior': None, 'p': None,
                        'classe': 'sem dado'})
            continue
        p = min(1.0, 2.0 * (min(int((dif <= 0).sum()), int((dif >= 0).sum())) + um) / (len(dif) + um))
        lo, hi = float(np.quantile(dif, alfa / 2)), float(np.quantile(dif, 1 - alfa / 2))
        out.append({'métrica': m, 'BR-DWGD': va, 'grade_própria': vb, 'diferença': vb - va, 'ic_inferior': lo, 'ic_superior': hi, 'p': p,
                    'classe': CAM.SO_LEITURA if m in leitura else classificar(m, va, vb - va, lo, hi, None, 1.0, p)})
    return out


def _bh(ps):
    """p ajustado por Benjamini e Hochberg (só leitura)."""
    ordem = np.argsort(ps, kind='stable')
    n, out, mn = len(ps), np.empty(len(ps)), 1.0
    for k in range(n - 1, -1, -1):
        mn = min(mn, ps[ordem[k]] * n / (k + 1))
        out[ordem[k]] = mn
    return out


def pixels(por_pixel, onde, veto, estacoes, regras, metricas=METRICAS, leitura=()):
    """(linhas do teste do pixel, {pixel: 'BR-DWGD' ou 'própria'}, {pixel: 'avaliado' ou 'menos de 10 anos'}) de uma variável × período."""
    linhas, fonte, estado, sorteios = [], {}, {}, {}
    for p in sorted(por_pixel):
        x = por_pixel[p]
        if x is None:
            continue
        fonte[p] = 'própria'
        estado[p] = 'avaliado' if x['anos_válidos'] >= MIN_ANOS else 'menos de 10 anos'
        nela = veto['Brasil'] or onde[p]['região'] in veto['região'] or onde[p]['clima'] in veto['clima']
        if not nela or estado[p] != 'avaliado':
            continue
        teste = testar_pixel(x, regras, sorteios, metricas, leitura)
        if any(t['classe'] == 'veto' for t in teste):
            fonte[p] = 'BR-DWGD'
        base = {'linha': p[0], 'coluna': p[1], 'região': onde[p]['região'], 'clima': onde[p]['clima'], 'estações': ' '.join(estacoes[p]), 'pares': x['pares'],
                'anos_válidos': x['anos_válidos'],
                'veredito': 'veto: BR-DWGD, com aviso e pendente' if fonte[p] == 'BR-DWGD' else 'sem veto: grade própria'}
        linhas += [{**base, **t} for t in teste]
    for m in tuple(metricas) + tuple(leitura):
        quais = [x for x in linhas if x['métrica'] == m and x['p'] is not None]
        for x, q in zip(quais, _bh([x['p'] for x in quais]) if quais else ()):
            x['p_bh'] = float(q)
    return linhas, fonte, estado


def contar(estado, fonte, regiao, clima, regras):
    """As contagens de uma variável × período, nos 11 estratos, com a porcentagem do total de pixels da grade."""
    grade = np.array([r is not None for r in np.asarray(regiao, object).ravel()]).reshape(np.shape(regiao))
    out = []
    for tipo, estrato in CAM._estratos(regras):
        nele = grade if tipo == 'Brasil' else grade & (np.asarray(regiao if tipo == 'região' else clima, object) == estrato)
        total = int(nele.sum())
        dentro = [p for p in estado if nele[p]]
        ava = sum(estado[p] == 'avaliado' for p in dentro)
        x = {'tipo_de_estrato': tipo, 'estrato': estrato, 'pixels': total, 'ficam_no_BR-DWGD': sum(fonte[p] == 'BR-DWGD' for p in dentro), 'avaliados': ava,
             'sem_verificação_própria': total - ava, 'com_estação_e_menos_de_10_anos': len(dentro) - ava}
        for k in ('ficam_no_BR-DWGD', 'avaliados', 'sem_verificação_própria'):
            x[k + '_%'] = round(100 * x[k] / total, 2) if total else None
        out.append(x)
    return out


# ------------------------------------------------------------------------------------------------ degrau de 1990/1991 (DG-2)
def degrau_1990(fontes, propria, br, regiao, curto, regras):
    """Por região e sentido da troca: pixels, % do total e a diferença média (fonte de 1991–2025 − a de 1961–1990) nos dias comuns de 1961–2025, com a
    mediana e a faixa de 5% a 95% entre os pixels. `fontes`: {período: {pixel: fonte}}; `propria` e `br`: {pixel: série de D0 a D1}."""
    antes, depois = (fontes[nome] for nome, _a, _b in PERIODOS)
    regiao = np.asarray(regiao, object)
    out = []
    for reg in ['Brasil'] + list(regras['regiões']):
        nela = np.array([r is not None and reg in ('Brasil', r) for r in regiao.ravel()]).reshape(regiao.shape)
        for de, para in (('BR-DWGD', 'própria'), ('própria', 'BR-DWGD')):
            quais = [p for p in sorted(set(antes) | set(depois))
                     if nela[p] and antes.get(p, 'própria') == de and depois.get(p, 'própria') == para]
            dif, pct = [], []
            for p in quais:
                x, y = np.asarray(propria[p], float), np.asarray(br[p], float)
                ha = np.isfinite(x) & np.isfinite(y)
                if not ha.any():
                    continue
                velha, nova = (y, x) if de == 'BR-DWGD' else (x, y)
                d = float((nova[ha] - velha[ha]).mean())
                dif.append(d)
                base = float(velha[ha].mean())
                pct.append(100 * d / base if base else math.nan)
            faixa = lambda v: [float(np.nanquantile(v, q)) for q in (0.5, 0.05, 0.95)] if len(v) else [None] * 3        # noqa: E731
            temp = curto in ('tasmax', 'tasmin')
            out.append({'variável': NOME[curto], 'unidade': UNIDADE[curto], 'região': reg, 'de': de, 'para': para, 'pixels': len(quais),
                        'pixels_%': round(100 * len(quais) / nela.sum(), 3) if nela.any() else None,
                        **dict(zip(('mediana', 'p5', 'p95'), faixa(dif))),
                        **dict(zip(('mediana_%', 'p5_%', 'p95_%'), [None] * 3 if temp else faixa(pct))),
                        'aviso': 'a fonte muda entre 1990 e 1991 nestes pixels' if quais else ''})
    return out


# ------------------------------------------------------------------------------------------------ tudo
def _unidade(curto, metrica):
    """A unidade do número da linha: a da variável só em MAE e RMSE, e °C no |viés| das temperaturas (CLAUDE.md, regra 6b)."""
    return UNIDADE[curto] if metrica in ('MAE', 'RMSE') else '%' if metrica == PRINCIPAL else '°C' if metrica == GRAUS else ''


def quadro(conjuntos, br, pixel_de, onde, regiao, clima, regras):
    """{'linhas', 'células', 'pixels', 'contagens', 'fontes'}. `conjuntos`: {nome: {curto: {estação: (dias, medido, previsto)}}}, com o DECIDE primeiro; `br`: {curto:
    {pixel: série}}."""
    out = {'linhas': [], 'células': [], 'pixels': [], 'contagens': [], 'fontes': {}}
    d, cache = regras['decisão'], {}
    for curto in VARIAVEIS:
        out['fontes'][curto] = {}
        met, lei = das_temperaturas(curto)
        por_conjunto = {}                                       # só as somas por ano ficam na memória, um conjunto de cada vez
        for nome, x in conjuntos.items():
            grupos, ests, dos = {}, {}, {per: {} for per, _a, _b in PERIODOS}
            for st in x.get(curto, {}):
                grupos.setdefault(pixel_de.get(st), []).append(st)
            for p, sts in grupos.items():
                u = unidades({st: x[curto][st] for st in sts}, br[curto], pixel_de).get(p)
                if u is not None:
                    ests[p] = u['estações']
                    for per, a, b in PERIODOS:
                        dos[per][p] = do_periodo(u, a, b)
            por_conjunto[nome] = (ests, dos)
        for per, _a, _b in PERIODOS:
            base = {'variável': NOME[curto], 'período': per}
            por_nome = {}
            com_guardada = [p for p, v in por_conjunto.get(GUARDADA, ({}, {per: {}}))[1][per].items() if v is not None]
            for nome, (ests, dos) in por_conjunto.items():
                do = dos[per]
                if not any(do.values()) and nome != DECIDE:
                    continue
                L = por_nome[nome] = celulas(do, onde, regras, d['bloco_graus'], cache, met, lei)
                papel = 'decide' if nome == DECIDE else 'leitura'
                if nome == DECIDE:
                    situacoes = julgar(L, regras, met)
                    outros = [celulas(do, onde, regras, g, cache, met, lei) for g in d['blocos_de_leitura_graus']]
                    for M in outros:
                        for x, y in zip(L, M):
                            y['muda_com_o_bloco'] = '' if x['métrica'] in lei else 'sim' if x['classe'] != y['classe'] else 'não'
                        out['linhas'] += [{**base, 'conjunto': nome, 'papel': 'sensibilidade', 'unidade': _unidade(curto, y['métrica']), **y} for y in M]
                    out['linhas'] += [{**base, 'conjunto': DEZ_ANOS, 'papel': 'leitura', 'muda_com_o_bloco': '', 'unidade': _unidade(curto, x['métrica']), **x}
                                      for x in com_dez_anos(do, onde, regras, cache, L, met, lei)]
                    linhas, fonte, estado = pixels(do, onde, com_veto(situacoes), ests, regras, met, lei)
                    for s in situacoes:
                        nele = lambda p, s=s: s['tipo_de_estrato'] == 'Brasil' or onde[p][s['tipo_de_estrato']] == s['estrato']   # noqa: E731
                        s['pixels_com_menos_de_365_dias'] = sum(v is not None and v['dias'] < MIN_DIAS and nele(p) for p, v in do.items())
                        if not any(map(nele, com_guardada)):
                            s['avisos'].append('sem rede guardada')                                                  # EG-1
                    out['células'] += [{**{k: base[k] for k in ('variável', 'período')}, **s, 'métricas_com_veto': '; '.join(s['métricas_com_veto']),
                                        'avisos': '; '.join(s['avisos'])} for s in situacoes]
                    out['pixels'] += [{**base, 'unidade': _unidade(curto, x['métrica']), **x} for x in linhas]
                    tratada = {(s['tipo_de_estrato'], s['estrato']) for s in situacoes if s['situação'].endswith(TRATAR)}                         # P-0
                    for x in contar(estado, fonte, regiao, clima, regras):
                        n = x['pixels'] - x['avaliados'] - x['com_estação_e_menos_de_10_anos'] if (x['tipo_de_estrato'], x['estrato']) in tratada else None
                        out['contagens'].append({**{k: base[k] for k in ('variável', 'período')}, **x, 'sem_estação_em_célula_com_veto': n,
                                                 'sem_estação_em_célula_com_veto_%': round(100 * n / x['pixels'], 2) if n is not None and x['pixels'] else None})
                    out['fontes'][curto][per] = fonte
                out['linhas'] += [{**base, 'conjunto': nome, 'papel': papel, 'muda_com_o_bloco': '', 'unidade': _unidade(curto, x['métrica']), **x,
                                  **({'papel': 'leitura'} if x['métrica'] in lei else {})} for x in L]
            vetos = {n: {(x['tipo_de_estrato'], x['estrato'], x['métrica']) for x in por_nome.get(n, ()) if x['classe'] == 'veto'} for n in (GUARDADA, CRUZADA)}
            for s in out['células'] if GUARDADA in por_nome else ():                               # item 7: só leitura
                if (s['variável'], s['período']) == (NOME[curto], per):
                    cel = s['tipo_de_estrato'], s['estrato']
                    da_g = [m for m in met if (*cel, m) in vetos[GUARDADA]]
                    if da_g and not any(x[:2] == cel for x in vetos[CRUZADA]):
                        s['avisos'] = '; '.join(x for x in (s['avisos'], f'só a rede guardada dá veto: {", ".join(da_g)}') if x)
    return out


def contra_a_referencia(propria, referencia, pixel_de, onde, regras):
    """Item 7: as linhas do §4 com a referência prevista sem a estação no lugar do BR-DWGD, nos mesmos pontos e dias; só leitura."""
    out, cache = [], {}
    for curto in VARIAVEIS:
        grupos = {}
        for st, (d, o, s) in propria.get(curto, {}).items():
            p, r = pixel_de.get(st), referencia.get(curto, {}).get(st)
            if p is None or r is None:
                continue
            dias, i, j = np.intersect1d(d, r[0], assume_unique=True, return_indices=True)
            if len(dias):
                grupos.setdefault(p, []).append((dias, o[i], s[i], r[2][j]))
        if not grupos:
            continue
        met, lei = das_temperaturas(curto)
        for per, a, b in PERIODOS:
            do = {}
            for p, xs in grupos.items():
                dias, o, s, r = (np.concatenate([x[k] for x in xs]) for k in range(4))
                do[p] = do_periodo({'dias': dias, 'anos': ANO[dias - D0], 'medido': o, 'própria': s, 'BR': r}, a, b)
            for x in celulas(do, onde, regras, regras['decisão']['bloco_graus'], cache, met, lei) if any(do.values()) else ():
                out.append({'variável': NOME[curto], 'unidade': _unidade(curto, x['métrica']), 'período': per, 'papel': 'leitura', 'referência': x.pop('BR-DWGD'), **x})
    return out


def estacoes_do_autor(conjuntos, cadastro, do_autor, regras):
    """Item 7: por variável, região e conjunto, quantas estações de teste têm uma do autor do BR-DWGD a até 1 km. `do_autor`: {nome curto: [(latitude, longitude)]}."""
    cad, out, perto = {c['estação']: c for c in cadastro}, [], {}
    for conj, x in conjuntos.items():
        for curto in GR.CURTOS.values():
            sts = list(x.get(curto, {}))
            if not sts or curto not in do_autor:
                continue
            la, lo = (np.array([c[i] for c in do_autor[curto]], float) for i in (0, 1))
            for st in sts:
                if (curto, st) not in perto:
                    d = GR._haversine(float(cad[st]['latitude']), float(cad[st]['longitude']), la, lo, regras['raio_da_terra_km']) if len(la) else np.array([np.inf])
                    perto[(curto, st)] = bool((d <= KM_MESMO_SITIO).any())
            for reg in ['Brasil', *sorted({cad[st].get('região') for st in sts} - {None})]:
                delas = [st for st in sts if reg in ('Brasil', cad[st].get('região'))]
                n = sum(perto[(curto, st)] for st in delas)
                out.append({'variável': NOME[curto], 'região': reg, 'conjunto': conj, 'estações_de_teste': len(delas), 'usadas_pelo_autor': n,
                            'usadas_pelo_autor_%': round(100 * n / len(delas), 2)})
    return out


def homogeneidade(fase):
    """Por variável e região: estações com dia aprovado no controle de qualidade (na grade, guardadas ou de série curta), e quantas levam o aviso
    "homogeneidade não concluída" (LA-3: "o quadro conta essas estações por variável e região"). [24/12/2026] A porcentagem é só sobre as estações da
    grade (item 12): as guardadas não são julgadas (HG-1), e contá-las no total baixava a porcentagem."""
    regiao = {c['estação']: c.get('região') for c in fase['cadastro']}
    marcas = fase['etapas'].get('qc') or ()
    avisadas = {(m['variável'], m['estação']) for m in (marcas.linhas() if hasattr(marcas, 'linhas') else marcas)
                if m['código'] == QC.AVISO_HOMOGENEIDADE}
    da_grade = {(k[2], k[1]) for k, s in fase['séries_da_grade'].items() if len(s.dia)}
    tem = {(k[2], k[1]) for d in (fase['limpo'], fase.get('séries_curtas') or {}) for k, s in d.items() if len(s.dia)} | avisadas
    out = []
    for var in GR.CURTOS:
        for reg in ['Brasil', *sorted({regiao[st] for _v, st in tem if regiao.get(st)})]:
            delas = [x for x in tem if x[0] == var and reg in ('Brasil', regiao.get(x[1]))]
            nela = [x for x in delas if x in da_grade]
            n = sum(x in avisadas for x in nela)
            out.append({'variável': var, 'região': reg, 'estações': len(delas), 'homogeneidade_não_concluída': sum(x in avisadas for x in delas),
                        'estações_da_grade': len(nela), 'da_grade_não_concluída': n, 'da_grade_não_concluída_%': round(100 * n / len(nela), 2) if nela else None})
    return out


def metricas_do_autor(conjuntos, br, pixel_de, regiao):
    """As métricas do autor (§3, passo 6), das duas grades nos mesmos pontos e dias, por variável, período e região: só leitura."""
    out = []
    for curto in VARIAVEIS:
        for conj, x in conjuntos.items():
            partes = {}
            for st, (dias, o, s) in x.get(curto, {}).items():
                p = pixel_de.get(st)
                if p is None:
                    continue
                b = np.asarray(br[curto][p], float)[dias - D0]
                for per, a, z in PERIODOS:
                    q = (ANO[dias - D0] >= a) & (ANO[dias - D0] <= z) & np.isfinite(b)
                    if q.any():
                        t = (o[q], s[q], b[q])
                        for reg in ('Brasil', regiao[p]):
                            partes.setdefault((per, reg), []).append(t)
            for per, _a, _z in PERIODOS:
                for reg in ['Brasil', *sorted({r for _p, r in partes} - {'Brasil'})]:
                    xs = partes.get((per, reg))
                    if not xs:
                        continue
                    o, s, b = (np.concatenate([y[i] for y in xs]) for i in range(3))
                    for grade, v in (('BR-DWGD', b), ('grade própria', s)):
                        out.append({'variável': NOME[curto], 'período': per, 'região': reg, 'conjunto': conj, 'grade': grade, 'estações': len(xs), 'dias': len(o),
                                    **MA.metricas(o, v, NOME[curto]), 'aviso': ''})
    return out


def _com_satelite(sem, sat):
    """Os erros do método sem satélite, trocados pelos do satélite nos dias desde 1981 em que ele prevê (PS-1)."""
    out, nada = {}, (np.zeros(0, np.int64), np.zeros(0))
    for st in set(sem) | set(sat):
        d0, e0 = sem.get(st, nada)
        d1, e1 = sat.get(st, nada)
        vale = np.asarray(d1) >= S8.INICIO_DO_SATELITE
        d1, e1 = np.asarray(d1)[vale], np.asarray(e1)[vale]
        fica = ~np.isin(d0, d1)
        d, e = np.concatenate([np.asarray(d0)[fica], d1]), np.concatenate([np.asarray(e0)[fica], e1])
        o = np.argsort(d, kind='stable')
        out[st] = (d[o], e[o])
    return out


def _tratar(q, fase, escolhidos, candidatos, erros_de, pixel_de, onde, regiao, clima, altitude, marcados, causas, conjunto):
    """Os passos 1 a 3 do §5: ({variável: {'veto', 'escolha', 'erros', 'nacional'}}, linhas da tabela sem o 'depois', trocas da grade). `marcados`: função
    dos {(estação, mês)} da VZ-1(b), ou None sem o satélite na grade."""
    ID.confere_causas(causas)
    grupo = fase['etapas']['dobras']['grupo']
    variavel_de = {n: c for c, n in NOME.items()}
    veto = {}
    for x in q['células']:
        veto.setdefault((variavel_de[x['variável']], x['período']), []).append(x)
    veto = {k: com_veto(v) for k, v in veto.items()}
    por_var, trocas = {}, []
    for var, curto in GR.CURTOS.items():
        v = {per: veto[(curto, per)] for per, _a, _b in PERIODOS}
        if not any(ID.celulas(x) for x in v.values()):
            continue
        e = escolhidos[var]
        sat, nome_sem = e.get('satélite'), e['sem_satélite']['nome']
        nacional = nome_sem if sat is None else sat['nome']
        na_celula = {st for st, p in pixel_de.items() if any(ID.celula(onde[p]['região'], onde[p]['clima'], x) for x in v.values())}
        so = lambda x: {st: y for st, y in x.items() if st in na_celula}                                         # noqa: E731
        erros = {n: so(erros_de('blocos', var, n)) for n in candidatos[var]}
        if sat is not None:                                                                                       # PS-1: com o sem satélite antes de 1981
            erros[nacional] = _com_satelite(erros[nome_sem], so(erros_de('blocos', var, nacional)))
            tira = {}
            for st, m in marcados({(st, m) for x in erros.values() for st, (d, _e) in x.items() for m in np.unique(S8._meses(d)).tolist()}):
                tira.setdefault(st, set()).add(m[0] * 12 + m[1] - 1)
            limpos = {n: {st: (d, y) if st not in tira else (d[~np.isin(S8._meses(d), list(tira[st]))], y[~np.isin(S8._meses(d), list(tira[st]))])
                          for st, (d, y) in x.items()} for n, x in erros.items()}
        else:
            limpos = erros
        medidas = {k[1]: s for k, s in fase['séries_da_grade'].items() if k[2] == var}
        esc = ID.escolher(var, medidas, limpos, {st: p for st, p in pixel_de.items() if st in medidas}, onde, grupo, v, nacional, PERIODOS)
        por_var[var] = {'veto': v, 'escolha': esc, 'erros': erros, 'nacional': nacional}
        trocas += ID.trocas(var, esc, v, regiao, clima, nacional, candidatos[var], PERIODOS)
    linhas = []
    das_estacoes = {NOME[c]: set(x) for c, x in conjunto.items()}                                       # as da variável, com par no quadro
    grade = np.array([r is not None for r in regiao.ravel()]).reshape(regiao.shape)
    for x in q['células']:
        if not x['situação'].endswith(TRATAR):
            continue
        var, cel, per = x['variável'], (x['tipo_de_estrato'], x['estrato']), x['período']
        nela = grade if cel[0] == 'Brasil' else grade & (np.asarray(regiao if cel[0] == 'região' else clima, object) == cel[1])
        com = sorted({p for st, p in pixel_de.items() if nela[p] and st in das_estacoes[var]})
        base = {'variável': var, 'período': per, 'tipo_de_estrato': cel[0], 'estrato': cel[1], 'causa': (causas or {}).get((var, per, *cel), 'a anotar'),
                'situação_antes': x['situação'], 'métricas_com_veto_antes': x['métricas_com_veto'],
                'altitude_mediana_dos_pixels_com_estação_m': float(np.median([altitude[p] for p in com])) if com else None,
                'altitude_mediana_da_célula_m': float(np.median(altitude[nela])) if nela.any() else None}
        if var in por_var:
            y, d = por_var[var], por_var[var]['escolha'][per][cel]
            anos = next((a, b) for n, a, b in PERIODOS if n == per)
            base.update({'método_nacional': y['nacional'], 'método_da_célula': d['dez'], 'pixels_na_escolha': d['unidades'],
                         'métodos_por_dobra': '; '.join(f'{g}: {m}' for g, m in d['dobras'].items()), 'unidade_do_|viés|': '°C' if var in CAM.EM_GRAUS else '%',
                         '|viés|_por_método': '; '.join(f'{m}: {n:.4g}' for m, n in d['viés'].items()),
                         'pixels_da_grade_com_outro_método': sum(int((t['máscara'] & nela).sum()) for t in trocas if t['variável'] == var and t['anos'] == anos)})
        else:
            base['método_da_célula'] = 'o das variáveis de que é calculada'
        linhas.append(base)
    return por_var, linhas, trocas


def _leituras_513(pasta, meses, guardada, br, pixel_de, onde, regras, conferidos=None, fontes=None):
    """[28/12/2026] nº 513: as duas leituras na rede guardada, no pixel (pesquisa/leituras_513, fora deste pacote). Grava LEITURAS_513.csv e a situação,
    que só saem cifrados. Roda depois de o quadro estar gravado, uma variável por vez: nem a falha dela nem a falta de memória levam o quadro junto."""
    try:
        fora_daqui = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'leituras_513')
        if fora_daqui not in sys.path:
            sys.path.append(fora_daqui)
        import leituras_513 as LE
        linhas = []
        for c, das in guardada.items():
            quais = sorted({pixel_de[st] for st in das if st in pixel_de})
            propria = GM.series_nos_pixels(pasta, meses, quais, (c,), D0, D1, conferidos)
            linhas += LE.rodar({c: das}, br, propria, pixel_de, onde, regras, fontes=fontes)
        LE.grava(linhas, pasta)
        texto = 'leitura 1 feita; a leitura 2 não rodou, porque falta a marcação dos locais (item 9)'
    except Exception as e:                                                      # noqa: BLE001
        texto = f'falha do programa ({type(e).__name__}); corrigir e refazer sem mudar a regra'
    with open(os.path.join(pasta, 'LEITURAS_513_SITUACAO.csv'), 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows((('situação',), (texto,)))
    return texto


def rodar(fase, escolhidos, erros_da_cv, base, fonte, listas_chirps, regras, covariaveis, pasta, parte, chave, chave_da_fase, meses_da_grade=None,
          processos=1, sem_dado=None, candidatos=None, erros_de=None, causas=None, do_autor=None, postos_do_inmet=None, séries_lidas=None):
    """O quadro com a saída da fase 1. `escolhidos`: r['escolhidos']; `erros_da_cv`: {modo: {variável: {concorrente: {estação: (dias, erros)}}}}, dos modos
    'blocos' e 'uma estação'; `base`: (máscara, região, altitude) dos pixels; `meses_da_grade`: a lista 'meses' da P10, ou a função que a faz com as
    trocas do tratamento individual, para a diferença da DG-2 (sem os 780 meses, a DG-2 só conta os pixels, com aviso); `candidatos`: {variável: {nome: {'nome',
    'método', 'candidato'}}} dos métodos sem satélite calculados na fase 1, na ordem da lista, `erros_de(modo, variável, nome)`: os erros deles, e `causas`:
    {(variável, período, tipo, estrato): causa}, para o tratamento individual (F-1; sem os dois primeiros, ele não roda); `do_autor`: as estações do BR-DWGD (item 7), ou None; `postos_do_inmet`: a tabela da AI-1 que sai da leitura; `séries_lidas`: as séries da leitura, antes das duplicatas e das cópias, para as listas
    do item (6) da nota das cópias (nº 496), pelo listas_copias_d39 ([27/12/2026]; LISTA_*.csv, com código de estação, e só contagens nos avisos); `sem_dado`: a leitura['sem_dado_pela_data_final'] do programa. Grava QUADRO_*.csv na pasta."""
    falta = sorted(set(GR.CURTOS) - set(escolhidos))
    if falta:
        raise ValueError(f'o quadro precisa das seis variáveis com método escolhido; falta(m): {", ".join(falta)}')
    if fonte is None:
        raise ValueError("falta a fonte do BR-DWGD (extras['quadro']['fonte'], um brdwgd_d39.FonteBR)")
    mascara, regiao, altitude = base
    cad = {c['estação']: c for c in fase['cadastro']}
    guard = {c['estação'] for c in fase['cadastro'] if c.get('guardada')}
    guardada = {k: s for k, s in fase['limpo'].items() if k[1] in guard}
    k0 = chave('P12', chave_da_fase, escolhidos, regras, covariaveis)

    da_ref = {}                                                      # [24/12/2026] S-1: contada também na rede guardada

    def prevista(alvos, nome, com=escolhidos):
        r = {var: parte(pasta, f'P12 guardada {nome}{var}', chave(k0, nome, var, *([com[var], sorted(k[1] for k in alvos)] if com is not escolhidos else [])),
                           lambda var=var: PO.prever(fase['séries_da_grade'], alvos, fase['cadastro'], com[var], var, regras,
                                                     (covariaveis or {}).get(var), processos))
             for var in GR.CURTOS if var in com and any(k[2] == var for k in alvos)}
        da_ref[nome] = {var: x['da_referência'] for var, x in r.items()}
        return {var: x['erros'] for var, x in r.items()}
    cruzada = {}
    for modo, por_var in erros_da_cv.items():
        cruzada[modo] = {}
        for var, e in escolhidos.items():
            sem = por_var[var][e['sem_satélite']['nome']]
            cruzada[modo][var] = sem if e.get('satélite') is None else _com_satelite(sem, por_var[var][e['satélite']['nome']])
    sem_corr = {k: s for k, s in (fase.get('guardadas_sem_correção') or {}).items() if k[1] in guard}
    da_guarda = {'': prevista(guardada, '')}
    if sem_corr:
        da_guarda[SEM_CORR] = prevista(sem_corr, SEM_CORR)
    rel = {'guardadas_na_data': fase['etapas'].get('guardadas_na_data'), 'VZ-1(b)': None,
           'avisos': ['sem verdade independente: decide a validação cruzada com a rede guardada (D38, emenda 5, item 3.3)',
                      'o BR-DWGD foi feito com muitas destas estações; a comparação o favorece']}

    def marcados(quem):
        """Os (estação, (ano, mês)) marcados do CHIRPS entre os de `quem`, {(estação, ano × 12 + mês − 1)}."""
        pedidos = [{'estação': st, 'mês': (m // 12, m % 12 + 1)} for st, m in sorted(quem, key=str)]
        if fase.get('marcas_chirps') is not None:                                              # [23/12/2026] LP-N: as marcas prontas
            return [(x['estação'], x['mês']) for x in pedidos if (x['estação'], x['mês']) in fase['marcas_chirps']]
        return SAT.marcados_chirps(pedidos, fase['cadastro'], listas_chirps or {}, regras)

    def monta(cruzada, da_guarda):
        """Os conjuntos do quadro, a partir dos erros da validação cruzada e da rede guardada; a VZ-1(b) sai no relatório."""
        da_guardada = pares(guardada, da_guarda[''], fase['cadastro'])
        da_cruzada = {m: pares(fase['séries_da_grade'], x, fase['cadastro']) for m, x in cruzada.items()}
        conjuntos = {DECIDE: {c: {**da_cruzada['blocos'][c], **da_guardada[c]} for c in VARIAVEIS}, 'cruzada por blocos': da_cruzada['blocos'],
                     GUARDADA: da_guardada}
        if 'uma estação' in da_cruzada:
            conjuntos['cruzada, uma estação de fora'] = da_cruzada['uma estação']
        if sem_corr:
            conjuntos['rede guardada, sem a correção da data (17-A)'] = {'pr': {**da_guardada['pr'], **pares(sem_corr, da_guarda[SEM_CORR], fase['cadastro'])['pr']}}
        if escolhidos[P].get('satélite') is not None:                                              # VZ-1(b)
            quem = set()
            for x in conjuntos.values():
                for st, (dias, _o, _s) in x.get('pr', {}).items():
                    quem |= {(st, m) for m in np.unique(S8._meses(dias)).tolist()}
            fora, rel['VZ-1(b)'] = marcados(quem), {}
            for nome, x in conjuntos.items():
                if x.get('pr'):
                    x = conjuntos[nome] = dict(x)
                    x['pr'], rel['VZ-1(b)'][nome] = sem_marcados(x['pr'], fora)
        return conjuntos
    conjuntos = monta(cruzada, da_guarda)

    pixel_de, fora = {}, []
    for st in sorted({st for x in conjuntos.values() for y in x.values() for st in y}, key=GR._oc1):
        p = PX.pixel(cad[st]['latitude'], cad[st]['longitude'], regras)
        p = None if p is None else (p[1], p[0])                                                    # (linha, coluna)
        if p is None or not mascara[p]:
            fora.append(st)
        else:
            pixel_de[st] = p
    rel['estações_fora_da_grade'] = fora
    pix = sorted(set(pixel_de.values()))
    if not pix:
        raise ValueError('nenhuma estação de teste dentro da grade')
    lido = BR.rodar(pix, fonte, altitude, regiao, regras, pasta, parte, chave)
    br = {c: {p: lido['valores'][c][:, i] for i, p in enumerate(pix)} for c in VARIAVEIS}
    rel['BR-DWGD'] = {'conferência': lido['conferência'], 'dias_sem_imagem': lido['dias_sem_imagem'],
                      'pixels_sem_BR-DWGD': sum(bool(np.isnan(lido['valores']['pr'][:, i]).all()) for i in range(len(pix)))}
    todos = np.argwhere(mascara)
    lat, lon = GR.centros(todos, regras)
    mapa, _f = CL.climas([{'rede': 'pixel', 'estação': i, 'latitude': float(a), 'longitude': float(b)} for i, (a, b) in enumerate(zip(lat, lon))])
    clima = np.full(mascara.shape, None, object)
    clima[todos[:, 0], todos[:, 1]] = np.array([mapa[('pixel', i)] for i in range(len(todos))], object)
    la, lo = GR.centros(np.array(pix), regras)
    onde = {p: {'latitude': float(a), 'longitude': float(b), 'região': regiao[p], 'clima': clima[p]} for p, a, b in zip(pix, la, lo)}
    q = quadro(conjuntos, br, pixel_de, onde, regiao, clima, regras)
    trocas, q_antes, tratamento = [], None, []
    if candidatos is not None:                                       # [24/12/2026] §5, passos 1 a 4 (F-1), uma volta só
        regiao = np.asarray(regiao, object)
        por_var, tratamento, trocas = _tratar(q, fase, escolhidos, candidatos, erros_de, pixel_de, onde, regiao, clima, altitude, marcados, causas, conjuntos[DECIDE])
        nova, nova_guarda = {m: dict(x) for m, x in cruzada.items()}, {k: dict(x) for k, x in da_guarda.items()}
        for var, y in por_var.items():
            qual = ID.metodo_por_estacao(y['escolha'], y['veto'], pixel_de, onde, fase['etapas']['dobras']['grupo'])
            nomes = {n for x in qual.values() for n in x.values()} - {y['nacional']}
            for modo in nova:
                erros = y['erros'] if modo == 'blocos' else {n: erros_de(modo, var, n) for n in nomes}
                nova[modo][var] = ID.trocar(cruzada[modo][var], erros, qual, y['nacional'], PERIODOS)
            qual = ID.metodo_por_estacao(y['escolha'], y['veto'], {st: p for st, p in pixel_de.items() if st in guard}, onde)
            nomes = {n for x in qual.values() for n in x.values()} - {y['nacional']}
            for qualquer, alvos in (('', guardada), (SEM_CORR, sem_corr)):
                erros = {}
                for n in sorted(nomes):
                    dela = {st for x in qual.values() for st, m in x.items() if m == n}
                    alvo = {k: s for k, s in alvos.items() if k[2] == var and k[1] in dela}
                    erros[n] = prevista(alvo, f'{qualquer}{n}, ', {var: {'sem_satélite': candidatos[var][n], 'satélite': None}}).get(var, {}) if alvo else {}
                if erros and qualquer in nova_guarda:                                             # sem previsão do método, o dia sai, como na cruzada
                    nova_guarda[qualquer][var] = ID.trocar(da_guarda[qualquer].get(var, {}), erros, qual, y['nacional'], PERIODOS)
        q_antes = q
        if any(n != y['nacional'] for y in por_var.values() for x in y['escolha'].values() for d in x.values() for n in (d['dez'], *d['dobras'].values())):
            conjuntos = monta(nova, nova_guarda)
            q = quadro(conjuntos, br, pixel_de, onde, regiao, clima, regras)
        depois = {(x['variável'], x['período'], x['tipo_de_estrato'], x['estrato']): x for x in q['células']}
        for x in tratamento:
            y = depois[tuple(x[k] for k in ('variável', 'período', 'tipo_de_estrato', 'estrato'))]
            x.update({'situação_depois': y['situação'].replace(TRATAR, PASSO_5), 'métricas_com_veto_depois': y['métricas_com_veto']})
        q['células'] = [dict(x, situação=x['situação'].replace(TRATAR, PASSO_5)) for x in q['células']]
        sobra = set(causas or {}) - {tuple(x[k] for k in ('variável', 'período', 'tipo_de_estrato', 'estrato')) for x in tratamento}
        rel['avisos'] += [f'causa anotada para célula que não foi ao tratamento individual: {" · ".join(x)}' for x in sorted(sobra)]
    if callable(meses_da_grade):                                     # a grade, com o método de cada pixel
        meses_da_grade = meses_da_grade(trocas)
    q.update({'tratamento': tratamento, 'trocas': trocas, 'degrau_entre_métodos': []})
    rel['avisos'].append(BR.AVISO_DO_SUL)                            # [24/12/2026] item 8: a versão com os ajustes de 1969 e 2006, ao lado
    ajustado = {}
    for c, v in lido['leitura'].items():
        v = {p: v[:, i] for i, p in enumerate(pix)}
        for st, (dias, o, _s) in conjuntos[DECIDE][c].items():
            if st in pixel_de:
                b = np.asarray(v[pixel_de[st]], float)[dias - D0]
                ajustado.setdefault(c, {})[st] = tuple(x[np.isfinite(b)] for x in (dias, o, b))
    q['linhas'] += [{**{('BR-DWGD' if k == 'referência' else k): y for k, y in x.items()}, 'conjunto': COM_AJUSTES, 'muda_com_o_bloco': ''}
                    for x in contra_a_referencia({c: conjuntos[DECIDE][c] for c in ajustado}, ajustado, pixel_de, onde, regras)]
    q['contra_a_referência'], q['estações_do_autor'] = [], []
    if candidatos is not None:                                       # [24/12/2026] item 7: só leitura
        so_ref = {var: {'sem_satélite': candidatos[var][REFERENCIA], 'satélite': None} for var in GR.CURTOS}
        falta = [var for var, e in escolhidos.items() if e.get('satélite') is not None or e['sem_satélite']['nome'] != REFERENCIA]
        da_ref_guardada = {**da_guarda[''], **prevista({k: s for k, s in guardada.items() if k[2] in falta}, f'{REFERENCIA}, só leitura, ', so_ref)}
        da_ref_cruzada = {var: erros_de('blocos', var, REFERENCIA) for var in GR.CURTOS}
        nas_duas = [pares(m, x, fase['cadastro']) for m, x in ((fase['séries_da_grade'], da_ref_cruzada), (guardada, da_ref_guardada))]
        q['contra_a_referência'] = contra_a_referencia(conjuntos[DECIDE], {c: {**nas_duas[0][c], **nas_duas[1][c]} for c in VARIAVEIS}, pixel_de, onde, regras)
        if do_autor is None:
            rel['avisos'].append('sem a lista de estações do autor do BR-DWGD: a porcentagem das estações de teste que ele usou não foi calculada')
        else:
            q['estações_do_autor'] = estacoes_do_autor(conjuntos, fase['cadastro'], do_autor, regras)
    q['homogeneidade'] = homogeneidade(fase)
    q['métricas_do_autor'] = metricas_do_autor(conjuntos, br, pixel_de, regiao)
    q['degrau_1990'] = []
    completa = len({x['mês'] for x in meses_da_grade or ()}) == len(GM.MESES)
    if not completa:
        rel['avisos'].append('sem os 780 meses da grade: o degrau de 1990/1991 (DG-2) sai só com a contagem')
    if trocas and meses_da_grade:
        q['degrau_entre_métodos'] = GM.degraus(pasta, meses_da_grade, trocas, mascara)
    elif trocas:
        rel['avisos'].append('sem a grade gravada: o degrau na divisa entre métodos não foi medido')
    conferidos = set()
    for c in VARIAVEIS:
        mudam = [p for p in sorted(set().union(*q['fontes'][c].values()))
                 if len({f.get(p, 'própria') for f in q['fontes'][c].values()}) > 1]
        minha = (GM.series_nos_pixels(pasta, meses_da_grade, mudam, (c,), D0, D1, conferidos)[c] if completa and mudam
                 else {p: np.full(D1 - D0 + 1, np.nan) for p in mudam})
        q['degrau_1990'] += degrau_1990(q['fontes'][c], minha, br[c], regiao, c, regras)
    q['avisos'] = [{'assunto': 'aviso', 'conjunto': '', 'contagem': '', 'valor': x} for x in rel['avisos']]
    for assunto, por in (('17-A', {'': rel['guardadas_na_data']}), ('VZ-1(b)', rel['VZ-1(b)'] or {})):
        for conj, x in por.items():
            for k, v in (x or {}).items():
                q['avisos'].append({'assunto': assunto, 'conjunto': conj, 'contagem': k, 'valor': ' '.join(map(str, v)) if isinstance(v, (list, tuple)) else v})
    q['avisos'] += [{'assunto': 'S-1: estação × dia com o valor da referência', 'conjunto': GUARDADA + (f', {nome}'.rstrip(', ') if nome else ''), 'contagem': var, 'valor': n}
                    for nome, por in da_ref.items() for var, n in por.items() if n]
    for var in dict.fromkeys(x['variável'] for x in trocas):             # o método muda no tempo nestes pixels
        por = [{n: m for x in trocas if x['variável'] == var and x['anos'] == (a, b) for n, m in ((x['nome'], x['máscara']),)} for _p, a, b in PERIODOS]
        muda = np.zeros(mascara.shape, bool)
        for n in {*por[0], *por[1]}:
            muda |= por[0].get(n, np.zeros(mascara.shape, bool)) ^ por[1].get(n, np.zeros(mascara.shape, bool))
        q['avisos'].append({'assunto': 'pixels em que o método da grade própria muda entre 1990 e 1991', 'conjunto': '', 'contagem': int(muda.sum()), 'valor': var})
    q['avisos'].append({'assunto': 'estações fora da grade', 'conjunto': '', 'contagem': len(fora), 'valor': ' '.join(map(str, fora))})
    if sem_dado:                                             # [24/12/2026] a data final da primeira rodada
        redes = [r for r, _e in sem_dado['estações']]
        conta = [(f'estações, {r}', redes.count(r), '') for r in sorted(set(redes))]
        locais = sem_dado['locais_guardados']
        conta.append((f"locais guardados, de {sem_dado['locais_guardados_no_total']}", len(locais), ' '.join('|'.join(x) for x in locais)))
        q['avisos'] += [{'assunto': f"sem dado de estação até {sem_dado['data_final']}", 'conjunto': a, 'contagem': n, 'valor': v} for a, n, v in conta]
    faixas = [x['faixa'] for x in postos_do_inmet or ()]
    for f in dict.fromkeys((*QUE_HOUVE_COM_O_POSTO, *faixas)):          # [24/12/2026] item 12: "os dois casos levam aviso e contagem no quadro" (AI-1)
        if f in faixas:
            dias = sum(x['dias_retirados'] for x in postos_do_inmet if x['faixa'] == f)
            q['avisos'].append({'assunto': POSTOS_DO_INMET, 'conjunto': f, 'contagem': faixas.count(f), 'valor': QUE_HOUVE_COM_O_POSTO.get(f, '') + (f' ({dias} dias)' if dias else '')})
    if séries_lidas is not None:                             # [27/12/2026] nº 496, item (6): só aviso e lista
        listas = LCP.listas(fase, séries_lidas, postos_do_inmet, regras, processos)
        LCP.grava(listas, pasta)
        q['avisos'] += LCP.avisos(listas)
    q['avisos'] += AV.avisos_e_listas(fase, regras['duplicatas']['redes_da_ANA'], pasta)     # [28/12/2026] nº 525, itens 1 e 3: só aviso e lista
    q['avisos'].append({'assunto': 'pixels sem BR-DWGD', 'conjunto': '', 'contagem': rel['BR-DWGD']['pixels_sem_BR-DWGD'], 'valor': ''})
    do_tratamento = () if candidatos is None else (
        ('QUADRO_TRATAMENTO', COLUNAS_TRATAMENTO, tratamento), ('QUADRO_DEGRAU_ENTRE_METODOS', GM.COLUNAS_DEGRAU, q['degrau_entre_métodos']),
        ('QUADRO_CONTRA_A_REFERENCIA', COLUNAS_REFERENCIA, q['contra_a_referência']), ('QUADRO_ESTACOES_DO_AUTOR', COLUNAS_DO_AUTOR, q['estações_do_autor']),
        ('QUADRO_ANTES_DO_TRATAMENTO', COLUNAS, [x for x in q_antes['linhas'] if x['papel'] == 'decide'] if tratamento else []))
    for nome, colunas, linhas in (*do_tratamento, ('QUADRO_AVISOS', ('assunto', 'conjunto', 'contagem', 'valor'), q['avisos']), ('QUADRO_FINAL', COLUNAS, q['linhas']), ('QUADRO_CELULAS', COLUNAS_CELULA, q['células']),
                                  ('QUADRO_PIXELS', COLUNAS_PIXEL, q['pixels']), ('QUADRO_CONTAGENS', COLUNAS_CONTA, q['contagens']),
                                  ('QUADRO_HOMOGENEIDADE', tuple(q['homogeneidade'][0]), q['homogeneidade']),
                                  ('QUADRO_METRICAS_AUTOR', COLUNAS_AUTOR, q['métricas_do_autor']),
                                  ('QUADRO_DEGRAU_1990', tuple(q['degrau_1990'][0]), q['degrau_1990'])):
        with open(os.path.join(pasta, nome + '.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, colunas, lineterminator='\n')
            w.writeheader()
            w.writerows(linhas)
    if completa:                                             # nº 513: precisa da grade dos 780 meses; depois de o quadro estar gravado
        _leituras_513(pasta, meses_da_grade, conjuntos[GUARDADA], br, pixel_de, onde, regras, conferidos, q['fontes'])
    return dict(q, relatório=copy.deepcopy(rel))
