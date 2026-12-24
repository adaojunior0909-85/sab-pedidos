"""Métricas do teste das camadas B e C do D39: a grade só da camada A contra a mesma grade mais a fonte (peça 4).

[23/12/2026] "Pode" do responsável de 23/12/2026 09:26 ("comando único de 23/12", item 4). Alimenta o camadas_d39.py.
Regras: D39 l.77-78 e notas de 22/12/2026 (E1-A: método de referência da IN-2; E4-A: só a camada A serve de vizinha no
controle; período 1961–2025; 17-A: a validação sem a correção da data sai ao lado, só como leitura). Teste
teste_camadas_metricas_d39.py, escrito antes. Decidido pela recomendação (nota datada de 23/12/2026, para o responsável
rever): na validação cruzada, as estações que se preveem são só as da camada A que estão na grade, as mesmas nas duas
grades; na rede guardada, todas as guardadas. As duas grades são comparadas nos mesmos dias. O erro e as métricas saem
por estação, na série inteira de 1961–2025. [24/12/2026] Item 11 do código único do responsável: a conta fica como está, e a mesma
conta só com as estações de 365 dias ou mais sai ao lado, só como leitura ('leitura_365_dias'). Sem Earth Engine, sem rede, sem gravar.
"""
import csv
import math
import os
import sys
from datetime import date

import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _AQUI)
sys.path.insert(0, os.path.join(_AQUI, '..', 'cascata'))
import camadas_d39 as CAM                                           # noqa: E402
import compacto_d39 as K                                            # noqa: E402
import cv_volume_d39 as CV                                          # noqa: E402
import tempo_d39 as TE                                              # noqa: E402
from metricas import metricas                                       # noqa: E402

INICIO, FIM = date(1961, 1, 1).toordinal(), date(2025, 12, 31).toordinal()
# as variáveis que cada rede das camadas B e C traz (D39 l.737): a fonte sem série depois do controle continua na família de
# Holm, com p = 1 (E2-A)
VARIAVEIS_DA_REDE = {'GHCN-Daily': ('precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'),
                     'ANA convencional': ('precipitação',)}


def falta(cadastro, clima, regras):
    """O que falta para o teste, conferido antes da rodada longa (texto da parada) ou None."""
    ruins = sorted(str(c['estação']) for c in cadastro
                   if clima.get(_chave(c['rede'], c['estação'])) not in regras['climas'] or c.get('região') not in regras['regiões'])
    if ruins:
        return f'camadas: {len(ruins)} estação(ões) sem clima ou região válidos: {ruins[:5]}'
    tem = {c['variável'] for c in regras.get('concorrentes') or [] if c['nome'] == 'referência'}
    sem = sorted(set(regras['tamanho_da_família']) - tem)
    return f'camadas: falta o método de referência da IN-2 de: {", ".join(sem)}' if sem else None


def estacoes(cadastro, clima):
    """O `estacoes` do camadas_d39: {estação: latitude, longitude, região, clima}."""
    return {c['estação']: {'latitude': c['latitude'], 'longitude': c['longitude'], 'região': c.get('região'),
                           'clima': clima.get(_chave(c['rede'], c['estação']))} for c in cadastro}


def _chave(rede, estacao):
    """(rede, código cru): o encadeamento chama de "rede|código" o código repetido entre redes."""
    return rede, str(estacao).split('|', 1)[-1]


def _periodo(series, variavel):
    out = {}
    for k, s in series.items():
        if k[2] == variavel:
            fica = (s.dia >= INICIO) & (s.dia <= FIM) & ~np.isnan(s.valor)
            if fica.any():
                out[k[1]] = K.Serie(*(x[fica] for x in s))
    return out


def _cruzada(series, cadastro, dobras, ests, ref, regras, processos):
    """{estação: (dias, erros)} da validação cruzada por blocos com só as estações de `ests` na grade."""
    grupo = {e: g for e, g in dobras['grupo'].items() if e in ests}
    if not grupo:
        return {}
    d = {'grupo': grupo, 'sítios': dobras.get('sítios', [])}
    so = {('', e, ref['variável']): s for e, s in series.items() if e in grupo}
    saida = CV.validacao_cruzada(so, cadastro, d, ref['variável'], ref['nome'], ref['método'], ref['candidatos'], regras,
                                 'blocos', processos)
    return saida['erros'].por_estacao


def _guardada(series, cadastro, alvos, ests, ref, regras):
    """{estação: (dias, erros)} de cada guardada de `alvos`, prevista só pelas estações de `ests` (RG-11)."""
    todas = sorted({e for e in set(ests) | set(alvos) if e in series}, key=CV._oc1)
    if not todas:
        return {}
    cad = {c['estação']: c for c in cadastro}
    grupo = {e: int(e in alvos) for e in todas}
    r = CV._Rede(todas, cad, {e: series[e] for e in todas}, grupo, {}, ref['método'], ref['candidatos'], regras)
    out = {}
    for i, e in enumerate(todas):
        if e in alvos:
            dias, (erro,) = r.erros(i, r._corda2(i), [1], [ref['candidatos'][0]])
            ha = ~np.isnan(erro)
            out[e] = (dias[ha] + r.d0, erro[ha])
    return out


def _resumo(obs, erro, variavel):
    m = metricas(obs, obs + erro)
    sai = {'|viés| %': abs(m['vies_pct']), 'r': m['r'], 'KGE': m['kge'], 'NSE': m['nse'], 'MAE': m['mae'], 'RMSE': m['rmse']}
    if variavel in CAM.EM_GRAUS:                                    # [24/12/2026] código único, item 5
        sai[CAM.GRAUS] = abs(float(np.mean(erro)))
    return {k: (float(v) if math.isfinite(v) else None) for k, v in sai.items()}


def linhas(limpo, cadastro, dobras, guardadas, camada, clima, conjuntos, ref, regras, processos=1, trocas=None,
           só_guardada=False):
    """As linhas do camadas_d39 de uma variável. `conjuntos`: {nome: {(rede, código), ...}} ou {nome: função(estação do
    cadastro) → bool}; `ref`: o concorrente 'referência' da variável; `camada`, `clima`: {(rede, código): ...};
    `guardadas`: nomes no cadastro; `trocas`: séries que substituem as de `limpo` (a leitura sem a correção, 17-A)."""
    if ref.get('candidatos') is None or len(ref['candidatos']) != 1:
        raise ValueError('o método de referência da IN-2 tem um candidato só (IN-7)')
    var = ref['variável']
    series = _periodo(limpo if trocas is None else {**limpo, **trocas}, var)
    cad = {c['estação']: c for c in cadastro}
    info = estacoes(cadastro, clima)
    grade = {e for e in dobras['grupo'] if e in series}
    grade_a = {e for e in grade if camada.get(_chave(cad[e]['rede'], e)) == 'A'}
    guard = {e for e in guardadas if e in series}
    validacoes = {'guardada': lambda ests: _guardada(series, cadastro, guard, ests, ref, regras)}
    if not só_guardada:
        validacoes['cruzada'] = lambda ests: _cruzada(series, cadastro, dobras, ests, ref, regras, processos)
    out = []
    for val, roda in validacoes.items():
        base = roda(grade_a)
        for nome, quem in conjuntos.items():
            entra = quem if callable(quem) else (lambda c, q=quem: _chave(c['rede'], c['estação']) in q)
            mais = roda(grade_a | {e for e in grade if entra(cad[e])})
            alvos = guard if val == 'guardada' else grade_a
            for e in sorted(alvos, key=CV._oc1):
                if e not in base or e not in mais:
                    continue
                dias, i, j = np.intersect1d(base[e][0], mais[e][0], assume_unique=True, return_indices=True)
                if not len(dias):
                    continue
                if info[e]['clima'] is None:
                    raise ValueError(f'falta o clima da estação {e}')
                s = series[e]
                obs = s.valor[np.searchsorted(s.dia, dias)]
                out.append({'variável': var, 'validação': val, 'conjunto': nome, 'estação': e, 'n_dias': len(dias),
                            'A': _resumo(obs, base[e][1][i], var), 'A+': _resumo(obs, mais[e][1][j], var)})
    return out


MIN_DIAS = 365                                                      # o da QF-2, aqui só na leitura ao lado
COLUNAS_365 = ('variável', 'fonte', 'validação', 'métrica', 'tipo_de_estrato', 'estrato', 'papel', 'n', 'atual', 'novo', 'diferença', 'ic_inferior', 'ic_superior',
               'p_holm', 'classe', 'n_365', 'atual_365', 'novo_365', 'diferença_365', 'ic_inferior_365', 'ic_superior_365', 'p_holm_365', 'classe_365', 'muda_com_365')


def leitura_de_365_dias(metr, juntas_m, info, fontes, regras, vazias, tabela):
    """As linhas da `tabela` (as que decidem, com os números delas) com os da mesma conta só com as estações de 365 dias ou mais ao lado (sufixo _365)."""
    so = lambda xs: [x for x in xs if x['n_dias'] >= MIN_DIAS]                                             # noqa: E731
    novas = CAM.decidir_fontes(so(metr), info, fontes, regras, vazias)['tabela']
    cache = {}
    for var in dict.fromkeys(x['variável'] for x in juntas_m):
        delas = CAM._linhas_do_conjunto(CAM._indexar(so([x for x in juntas_m if x['variável'] == var]), info, {CAM.JUNTAS: [var]}, regras), var, CAM.JUNTAS,
                                        info, regras, cache)
        CAM._holm_e_classes(delas, [x['p'] for x in novas if x['variável'] == var and x['papel'] == 'decide'], regras['tamanho_da_família'][var])
        novas += delas
    qual = {tuple(x[k] for k in COLUNAS_365[:6]): x for x in novas}
    out = []
    for x in tabela:
        y = qual.get(tuple(x[k] for k in COLUNAS_365[:6]), {'n': 0, 'classe': 'sem dados'})                # nenhuma estação de 365 dias na variável
        z = {**{k: x[k] for k in COLUNAS_365[:15]}, **{k: y.get(k[:-4]) for k in COLUNAS_365[15:-1]}}
        out.append({**z, 'muda_com_365': '' if CAM.SO_LEITURA in (z['classe'], z['classe_365']) else 'sim' if z['classe'] != z['classe_365'] else 'não'})
    return out


def grava_leitura(linhas_365, pasta):
    """CAMADAS_LEITURA_365_DIAS.csv, na pasta da rodada."""
    with open(os.path.join(pasta, 'CAMADAS_LEITURA_365_DIAS.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS_365, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas_365)


def testar(fase, camada, clima, fontes_das_camadas, regras, processos=1, lidas=None):
    """O teste das camadas com a saída do encadeamento (até as dobras, B e C marcadas 'não_é_vizinha'):
    {'decisão', 'climas', 'tabela', 'sozinhas' (a situação de cada fonte por variável), 'leitura_sem_correção', 'guardadas'}. `fontes_das_camadas`: {(rede, camada): nome};
    `lidas`: as variáveis lidas das estações B e C (a que perder todas as séries no controle continua no teste, E2-A)."""
    cadastro, limpo, dobras = fase['cadastro'], fase['limpo'], fase['etapas']['dobras']
    guardadas = {c['estação'] for c in cadastro if c.get('guardada')}
    cad = {c['estação']: c for c in cadastro}
    membros = {}
    for c in cadastro:
        k = _chave(c['rede'], c['estação'])
        nome = fontes_das_camadas.get((c['rede'], camada.get(k)))
        if nome is not None:
            membros.setdefault(nome, set()).add(k)
    refs = {c['variável']: c for c in regras['concorrentes'] if c['nome'] == 'referência'}
    tem_dado = {k[2] for k in limpo if any(_chave(cad[k[1]]['rede'], k[1]) in m for m in membros.values())}
    testadas = [v for v in regras['tamanho_da_família'] if v in tem_dado or v in (lidas or ())]
    fontes, por_var = [], {}
    for (rede, camada_da_fonte), nome in fontes_das_camadas.items():              # a ordem que desempata
        tem = [v for v in testadas if v in VARIAVEIS_DA_REDE[rede]]
        if tem:
            fontes.append({'fonte': nome, 'camada': camada_da_fonte, 'variáveis': tem})
        for v in tem:
            por_var.setdefault(v, []).append(nome)
    for nome in [f['fonte'] for f in fontes]:
        membros.setdefault(nome, set())
    sem = sorted(set(por_var) - set(refs))
    if sem:
        raise ValueError(f'sem o método de referência de: {sem}')
    info = estacoes(cadastro, clima)

    def roda(var, conjuntos, **kw):
        return linhas(limpo, cadastro, dobras, guardadas, camada, clima, conjuntos, refs[var], regras, processos, **kw)

    metr = []
    for v, nomes in por_var.items():
        TE.passo(f'métricas das fontes, uma a uma: {v}')
        metr += roda(v, {f: membros[f] for f in nomes})
    TE.passo('fontes juntas, decisão e leituras ao lado')          # uma etapa só: o LOG é público e não pode dizer o que foi aprovado
    na_grade = {(v, _chave(cad[e]['rede'], e)) for v in por_var for e in _periodo(limpo, v) if e in dobras['grupo']}      # em 1961–2025
    vazias = {(v, f) for v, nomes in por_var.items() for f in nomes if not any((v, k) in na_grade for k in membros[f])}      # NS-1
    sozinhas = CAM.decidir_fontes(metr, info, fontes, regras, vazias)
    juntas_m = []
    for v in por_var:
        aprov = [d for d in sozinhas['fontes'] if d['variável'] == v and d['situação'] not in CAM.NÃO_ENTRAM]
        if len(aprov) >= 2:                                       # cada fonte só onde ela entrou sozinha
            def entra(c, aprov=aprov):
                k = _chave(c['rede'], c['estação'])
                return any(k in membros[d['fonte']] and CAM.entra_na_grade(d, c.get('região'), clima.get(k))
                           for d in aprov)
            juntas_m += roda(v, {CAM.JUNTAS: entra})
    juntas = CAM.decidir_juntas(juntas_m, info, sozinhas, regras)
    com_decisao = {d['variável'] for d in juntas['juntas']}                # sem comparação nenhuma: nada entra
    juntas['juntas'] += [{'variável': v, 'situação': 'nenhuma', 'entram': [], 'motivos': ['sem comparação']}
                         for v in por_var if v not in com_decisao]
    sem_correcao = fase.get('guardadas_sem_correção') or {}
    leitura = []
    for v, nomes in por_var.items():
        trocas = {k: s for k, s in sem_correcao.items() if k[2] == v}
        if trocas:                                                # 17-A: ao lado, só leitura
            leitura += roda(v, {f: membros[f] for f in nomes}, trocas=trocas, só_guardada=True)
    tabela = sozinhas['tabela'] + juntas['tabela']
    return {'decisão': juntas['juntas'], 'climas': dict(clima), 'tabela': tabela,
            'leitura_365_dias': leitura_de_365_dias(metr, juntas_m, info, fontes, regras, vazias, tabela),
            'sozinhas': [{x: d[x] for x in ('variável', 'fonte', 'camada', 'situação', 'motivos')} for d in sozinhas['fontes']],
            'leitura_sem_correção': leitura, 'guardadas': fase['etapas'].get('guardadas_na_data')}
