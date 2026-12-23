"""Encadeamento da fase 1 do D39 com as versões de volume: a mesma saída do encadeamento_d39.fase1, com as séries em arranjos.

[22/12/2026] Item (29) do "pode" do responsável de 22/12/2026 11:16:35 UTC: "ligar as quatro versões de volume no encadeamento,
com a leitura por partes, aceito só com a mesma saída do encadeamento de hoje em dados sintéticos". Escrito depois do teste
pesquisa/sab_v2/teste_encadeamento_volume_d39.py (rodado antes contra a função vazia).

Nenhuma regra, número ou margem é novo. Cada etapa é a de hoje, ou a versão de volume já aceita com a mesma saída:
  - cadastro (nome único, rede guardada, estações de teste, coordenada, gêmeas da RG-6): as mesmas linhas de código do
    encadeamento_d39.py (abertura() e tira_gemeas());
  - duplicatas, QC, validação cruzada e decisão: as quatro versões de volume (nº 245 a 248);
  - deslocamento (DS-1): o deslocamento_d39.deslocamento de hoje, chamado por grupo de estações, com as vizinhas de outra rede a
    até o raio; o resultado de uma estação só depende dela, da série original das vizinhas e da semente própria (cabeçalho do
    deslocamento_d39.py), e o grupo só muda a memória e o tempo: com até 500 vizinhas de 65 anos, cerca de 2,5 GB por processo
    (conta: 550 séries × 23.700 dias × 218 bytes por linha, a medida da revisão), e menos nas séries reais, que são mais curtas;
  - tamanho mínimo: o admissao_d39.tamanho_minimo de hoje, uma série de cada vez, já sem os dias que as marcas tiram;
  - ordem das etapas, OD-2, SR-1, MH-1 na janela das automáticas e a marca da guardada antes do deslocamento (GQ-1 e RG-11): como no
    encadeamento_d39.py.

Entrada: a do encadeamento_d39.fase1, com 'séries', 'vento' e 'janela_das_automáticas' no formato do compacto_d39.py (o que a
leitura_volume_d39.ler devolve), mais 'coordenadas' e 'guardada'. Saída: a mesma, com etapas['deslocamento']['séries'] no lugar de
['diario'], etapas['qc'] num qc_volume_d39.Marcas e os 'erros' da validação em cv_volume_d39.Erros.

Leituras declaradas (⚠):
  ⚠ datas que colidem: quando a DS-1 move um trecho e não move o seguinte (ou move os dois de forma diferente), dois dias lançados
    podem cair na mesma data. O protocolo não diz qual fica. Aqui, como no encadeamento de hoje: as duas linhas seguem na série; o
    QC usa a última na ordem lançada; o tamanho mínimo conta a data uma vez; a validação usa a última com valor. O encadeamento
    de hoje usa a ordem do diário, e esta versão, a das datas lançadas: são a mesma no que a leitura entrega.
    [22/12/2026, nota datada: não vale mais. Pelo "pode" do responsável de 22/12/2026 23:14:11 UTC ("Código da 18-A (duas leituras
    de precipitação na mesma data depois da DS-1)"), a data com duas ou mais leituras fica sem valor, com aviso e contagem por
    estação em 'datas_repetidas', como no deslocamento_d39.py (nota da decisão 18 no fim do PROTOCOLO_D39): uma linha só, vazia.
    Linha sem valor não é leitura, e nunca sobram duas linhas na mesma data. Casos D1 e D2 do teste, mudado antes do código.]
  ⚠ o encadeamento de hoje junta os erros de dois concorrentes de mesmo nome e variável; a versão de volume da decisão para com
    ValueError.
  ⚠ gravar cada etapa em disco e retomar (ROTEIRO_FASE1_D39.md, §4) é do programa da rodada, que ainda não existe.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import copy
import math
import multiprocessing
from datetime import date

import numpy as np

import admissao_d39 as ADM
import compacto_d39 as K
import cv_volume_d39 as CV
import decidir_volume_d39 as DEC
import deslocamento_d39 as DS
import duplicatas_volume_d39 as DUP
import encadeamento_d39 as REF
import limites_d39 as LIM
import qc_volume_d39 as QC

P = REF.PRECIPITACAO
VIZINHAS_POR_GRUPO = 500                    # teto de memória, e não regra: nenhuma vizinha deixa de ser usada


def _filtra(s, fica):
    return s if fica.all() else type(s)(*(x[fica] for x in s))


def _sem_repetidas(s):
    """[22/12/2026] 18-A na série de uma estação, como o deslocamento_d39._sem_repetidas: a data com duas ou mais leituras fica
    numa linha só, sem valor; com uma, saem as linhas sem valor; sem nenhuma, fica a primeira linha."""
    _, primeira, qual, linhas = np.unique(s.dia, return_index=True, return_inverse=True, return_counts=True)
    if len(linhas) == len(s.dia):
        return s
    com = ~np.isnan(s.valor)
    lidas = np.bincount(qual[com], minlength=len(linhas))[qual]
    e_a_primeira = np.zeros(len(s.dia), bool)
    e_a_primeira[primeira] = True
    return _filtra(s._replace(valor=np.where(lidas >= 2, np.nan, s.valor)), ((lidas == 1) & com) | ((lidas != 1) & e_a_primeira))


def _ultima_linha(s):
    """A série em ordem de data, com uma linha por data: a última, na ordem em que as linhas estão."""
    if len(s.dia) < 2 or (np.diff(s.dia) > 0).all():
        return s
    o = np.argsort(s.dia, kind='stable')
    d = s.dia[o]
    return type(s)(*(x[o][np.append(d[1:] != d[:-1], True)] for x in s))


# ------------------------------------------------------------------------------------------------ deslocamento (DS-1)
_DADOS = None


def _julga_grupo(tarefa):
    """(trechos, marcas, avisos, datas repetidas) das estações do grupo, pela função de hoje."""
    grupo, vizinhas = tarefa
    series, cad, regras = _DADOS
    linhas = []
    for k in grupo + vizinhas:
        s = _filtra(series[k + (P,)], ~np.isnan(series[k + (P,)].valor))
        linhas += [{'rede': k[0], 'estação': k[1], 'variável': P, 'data': date.fromordinal(d), 'valor': v}
                   for d, v in zip(s.dia.tolist(), s.valor.tolist())]
    r = DS.deslocamento(linhas, [cad[k] for k in grupo + vizinhas], regras, alvos=set(grupo))
    return r['trechos'], r['marcas'], r['avisos'], r['datas_repetidas']


def _grupos(alvos, cad, regras, tamanho):
    """[(estações do grupo, vizinhas possíveis)]: cada grupo é de uma rede só, na ordem das células de 1°, e fecha com `tamanho`
    estações ou quando a próxima faria as vizinhas passarem de VIZINHAS_POR_GRUPO. A estação que sozinha passa disso fica num
    grupo só dela, com todas."""
    rd, raio = regras['deslocamento'], float(regras['raio_da_terra_km'])
    la, lo = (np.radians([float(cad[k][c]) for k in alvos]) for c in ('latitude', 'longitude'))
    xyz = np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], axis=1)
    pode = np.array([not DS._guardada(cad[k]) for k in alvos])                                    # RG-11
    rede = np.array([k[0] for k in alvos])
    # corda do raio da DS-1, com folga: só escolhe quem vai para a função de hoje, que mede a distância certa
    corda2 = (2 * math.sin(min(float(rd['raio_km']) / raio, math.pi) / 2) * (1 + 1e-6) + 1e-9) ** 2
    ordem = sorted(range(len(alvos)), key=lambda i: (DS._oc1(alvos[i])[0], math.floor(math.degrees(la[i])),
                                                     math.floor(math.degrees(lo[i])), DS._oc1(alvos[i])))
    grupos = []
    for i in ordem:
        perto = (((xyz - xyz[i]) ** 2).sum(axis=1) <= corda2) & pode & (rede != rede[i])
        if grupos and len(grupos[-1][0]) < tamanho and rede[grupos[-1][0][0]] == rede[i]:
            junto = grupos[-1][1] | perto
            if junto.sum() <= VIZINHAS_POR_GRUPO:
                grupos[-1] = (grupos[-1][0] + [i], junto)
                continue
        grupos.append(([i], perto))
    return [([alvos[i] for i in g], [alvos[j] for j in np.flatnonzero(v)]) for g, v in grupos]


def deslocamento(series, cadastro, regras, processos=1, estações_por_grupo=50):
    """A saída do deslocamento_d39.deslocamento, com 'séries' no lugar de 'diario'. As linhas ficam na ordem das datas lançadas, sem
    data repetida ([22/12/2026] 18-A)."""
    global _DADOS
    tabela = regras['deslocamento']['tabela']
    cad = {(c['rede'], c['estação']): c for c in cadastro}
    alvos = sorted((k[:2] for k, s in series.items() if k[2] == P and not np.isnan(s.valor).all()), key=DS._oc1)
    # os avisos da tabela rede × deslocamento, pela função de hoje: uma linha para cada rede com precipitação
    uma = {k[0]: k for k in reversed(alvos)}
    avisos = DS.deslocamento([{'rede': r, 'estação': k[1], 'variável': P, 'data': date(2000, 1, 1), 'valor': 0.0}
                              for r, k in uma.items()], [cad[k] for k in uma.values()], regras, alvos=set())['avisos']
    _DADOS = (series, cad, regras)
    try:
        tarefas = _grupos(alvos, cad, regras, estações_por_grupo) if alvos else []
        if processos <= 1:
            res = [_julga_grupo(t) for t in tarefas]
        else:
            with multiprocessing.get_context('fork').Pool(processos) as p:
                res = p.map(_julga_grupo, tarefas, chunksize=1)
    finally:
        _DADOS = None
    tr, ma, av, rp = {}, {}, {}, {}
    for (grupo, _v), (trechos, marcas, avs, repetidas) in zip(tarefas, res):
        rp.update({(x['rede'], x['estação']): x for x in repetidas})                                  # 18-A ([22/12/2026])
        for t in trechos:
            tr.setdefault((t['rede'], t['estação']), []).append(t)
        for m in marcas:
            ma.setdefault((m['rede'], m['estação']), []).append(m)
        for k in grupo:                                                        # os da tabela já saíram acima
            av[k] = [a for a in avs if a.startswith(f'{k[0]}:{k[1]} trecho ')]
    out = {}
    for k, s in series.items():
        if k[2] == P:
            desl = np.full(len(s.dia), DS.deslocamento_da_rede(k[0], tabela), np.int32)
            fica = np.ones(len(s.dia), bool)
            for t in tr.get(k[:2], ()):
                dentro = (s.dia >= t['início'].toordinal()) & (s.dia <= t['fim'].toordinal())
                if t['deslocamento'] is None:
                    fica &= ~dentro
                else:
                    desl[dentro] = t['deslocamento']
            s = _sem_repetidas(_filtra(s._replace(dia=(s.dia + desl).astype(np.int32)), fica))         # 18-A ([22/12/2026])
        if len(s.dia):
            out[k] = s
    return {'séries': out, 'trechos': [t for k in alvos for t in tr.get(k, ())], 'marcas': [m for k in alvos for m in ma.get(k, ())],
            'avisos': avisos + [a for k in alvos for a in av.get(k, ())] + [DS.aviso_das_repetidas(rp[k]) for k in alvos if k in rp],
            'datas_repetidas': [rp[k] for k in alvos if k in rp]}


# ------------------------------------------------------------------------------------------------ dias que as marcas tiram
def _dias_fora(marcas, tiram):
    """{(estação, variável): dias} das marcas com as ações de `tiram`."""
    if not len(marcas):
        return {}
    c = {n: np.frombuffer(x, np.intc) for n, x in marcas.cols.items()}
    ini, fim = np.frombuffer(marcas.ini, np.intc), np.frombuffer(marcas.fim, np.intc)
    q = np.flatnonzero(np.isin(c['ação'], [i for i, t in enumerate(marcas.textos) if t in tiram]))
    q = q[np.lexsort((c['variável'][q], c['estação'][q]))]
    e, v = c['estação'][q], c['variável'][q]
    cortes = np.flatnonzero((np.diff(e) != 0) | (np.diff(v) != 0)) + 1
    out = {}
    for g in np.split(np.arange(len(q)), cortes) if len(q) else []:
        a, b = ini[q[g]], fim[q[g]]
        dias = a if (a == b).all() else np.concatenate([np.arange(x, y + 1) for x, y in zip(a, b)])
        out[(marcas.textos[e[g[0]]], marcas.textos[v[g[0]]])] = np.unique(dias)
    return out


def _tamanho_minimo(series, regras):
    """O admissao_d39.tamanho_minimo, uma série de cada vez; `series` já sem os dias que as marcas tiram."""
    out = []
    for (_r, est, var), s in sorted(series.items(), key=lambda x: (str(x[0][1]).encode('utf-8'), str(x[0][2]))):
        s = _filtra(s, ~np.isnan(s.valor))
        linhas = [{'estação': est, 'variável': var, 'data': date.fromordinal(d), 'valor': 0.0} for d in s.dia.tolist()]
        out += ADM.tamanho_minimo(linhas or [{'estação': est, 'variável': var, 'data': date(2000, 1, 1), 'valor': None}], [], regras)
    return out


# ------------------------------------------------------------------------------------------------ encadeamento
def fase1(entradas, regras, processos=1, estações_por_grupo=50):
    """A saída do encadeamento_d39.fase1 (etapas de hoje), com as séries, as marcas e os erros em arranjos."""
    out = {'estado': 'parado', 'parada': None, 'etapas': {}, 'avisos': [], 'dependências': []}
    ab = REF.abertura(copy.deepcopy(entradas['cadastro']), entradas.get('coordenadas'), entradas.get('guardada'), regras,
                      ADM.coordenada, out)
    if ab is None:
        return out
    series = {k: s for k, s in entradas['séries'].items() if k[:2] in ab['ficam'] and len(s.dia)}
    vento = {k: w for k, w in (entradas.get('vento') or {}).items() if k in ab['ficam']}

    # ---- 2. duplicatas e OD-2
    dup = DUP.duplicatas(series, ab['cadastro'], entradas.get('fichas') or [], vento, regras)
    out['etapas']['duplicatas'] = dup
    n_dec = sum(1 for p in dup['pareamento'] if p.get('fonte_original') == REF.A_DECIDIR)
    if n_dec:
        out['parada'] = f'OD-2: {n_dec} par(es) "A_DECIDIR" nas duplicatas; a rodada para antes de qc() até a decisão'
        return out
    saem = set()
    for r in dup['séries_retiradas']:                                                                 # SR-1
        k = (r['rede'], r['estação'], r['variável'])
        saem.add(k)
        if k in series:
            s = series.pop(k)
            s = _filtra(s, (s.dia < r['data_inicial'].toordinal()) | (s.dia > r['data_final'].toordinal()))
            if len(s.dia):
                series[k] = s

    # ---- RG-6: as gêmeas a até 1 km das guardadas saem da grade
    REF.tira_gemeas(ab, regras, out)
    ficam, cadastro = ab['ficam'], ab['cadastro']
    series = {k: s for k, s in series.items() if k[:2] in ficam}

    # ---- 3. janela do dia: as automáticas pela janela da escolha 1, com a MH-1, e o deslocamento
    if any(k[0] == REF.AUTOMATICAS for k in series):
        jan = entradas.get('janela_das_automáticas')
        if not jan:
            out['parada'] = ("janela das automáticas: falta entradas['janela_das_automáticas'] (leitura_d39.py), ou está vazia; o "
                             'diário nominal não está na janela da escolha 1')
            return out
        series = {k: s for k, s in series.items() if k[0] != REF.AUTOMATICAS}
        minimo, tirados = regras['horas_mínimas_do_dia'], 0
        for k, s in jan.items():
            if k[:2] not in ficam or k in saem:
                continue
            cheias = (s.horas == K.AUSENTE) | (s.horas >= minimo)
            tirados += int((~cheias).sum())
            if cheias.any():
                series[k] = _filtra(s, cheias)
        if tirados:
            out['avisos'].append(f'janela das automáticas: {tirados} valor(es) diário(s) com menos de '
                                 f'{minimo} horas com dado saem antes do deslocamento (MH-1)')
    for c in cadastro:                                                                                # GQ-1 e RG-11
        c['guardada'] = (c['rede'], str(c['estação'])) in ab['guard_chaves']
    des = deslocamento(series, cadastro, regras, processos, estações_por_grupo)
    out['etapas']['deslocamento'] = des
    out['avisos'].extend(des['avisos'])

    # ---- do qc em diante, a estação tem nome único
    des['séries'] = series = {(k[0], ab['ident'](k[0], k[1]), k[2]): s for k, s in des['séries'].items()}
    for c in cadastro:
        c['estação'] = ab['ident'](c['rede'], c['estação'])

    # ---- 4. qc e 5. tamanho mínimo
    marcas = QC.qc({k: _ultima_linha(s) for k, s in series.items()}, cadastro, regras)
    out['etapas']['qc'] = marcas
    fora = _dias_fora(marcas, set(regras['tamanho_mínimo']['ações_que_tiram_o_dia']))
    series = {k: _filtra(s, ~np.isin(s.dia, fora[k[1:]])) if k[1:] in fora else s for k, s in series.items()}
    tam = _tamanho_minimo(series, regras)
    out['etapas']['tamanho_mínimo'] = tam
    entra = {(t['estação'], t['variável']) for t in tam if t['entra_na_grade']}
    limpo = {k: _ultima_linha(_filtra(s, ~np.isnan(s.valor))) for k, s in series.items() if k[1:] in entra}

    # ---- 6. dobras com a guardada dada
    dob = LIM.dobras(cadastro, ab['guardada'], regras)
    out['etapas']['dobras'] = dob

    # ---- 7. validação por concorrente e decisão
    erros, val = [], []
    for c in regras['concorrentes']:
        s = CV.validacao_cruzada(limpo, cadastro, dob, c['variável'], c['nome'], c['método'], c['candidatos'], regras, 'blocos',
                                 processos)
        val.append({'variável': c['variável'], 'nome': c['nome'], 'saída': s})
        erros.append(s['erros'])
    out['etapas']['validação'] = val
    out['etapas']['decidir'] = DEC.decidir(erros, regras)
    out['estado'] = 'completo'
    return out
