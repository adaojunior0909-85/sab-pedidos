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
  ⚠ [25/12/2026] com mais de um processo, o QC (itens 5 a 9) roda um grupo de variáveis em cada processo: precipitação; temperatura máxima
    e mínima do ar juntas (item 6); umidade relativa do ar; velocidade do vento a 2 m; radiação solar. Só o item 6 cruza variáveis (conferido
    no qc_d39._nucleo). As marcas são as mesmas; a lista sai na ordem dos grupos, e dentro de cada um na de antes. Quem a lê (_dias_fora,
    saidas_d39, quadro_d39) não depende da ordem.
  ⚠ gravar cada etapa em disco e retomar (ROTEIRO_FASE1_D39.md, §4) é do programa da rodada, que ainda não existe.
[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Etapas do encadeamento da fase 1"): com completa=True, a
rodada liga também a altitude (SRTM), as ilhas, a conferência da conversão do vento, as normais, os meses marcados do
satélite (VZ-1) e a validação "uma estação de fora", com as funções e as regras já gravadas; teste
pesquisa/sab_v2/teste_etapas_fase1_d39.py, escrito antes. Sem completa (padrão), a saída é a do encadeamento_d39.fase1, como
antes. O programa da fase 1 tem de chamar com completa=True. Entradas a mais: 'srtm' {(rede, estação crua): altitude do SRTM
no ponto, ou None} e, com o satélite nas regras, 'listas_chirps' (formato do satelite_d39) ou 'marcas_chirps' (LP-N); sem elas, a rodada para. Ficam de
fora, até a escolha no código: o Angström, o controle da radiação solar das convencionais e a validação das séries curtas (5-1).
[23/12/2026] Item (5) da fila de código: com completa=True e entradas['insolação'] {(rede, estação): Insolacao} (a que a leitura
entrega), a radiação solar das convencionais entra depois do QC e antes do tamanho mínimo (OQ-1, radiacao_d39.py); se a conferência
do dia da insolação não der a data nominal, a rodada para (BI-1), com a tabela em etapas['radiação_estimada'].
Leituras declaradas desta parte (⚠):
  ⚠ altitude: decidida (admissao_d39.altitude) depois das estações de teste e da coordenada, antes das duplicatas; o QC e a
    validação usam a altitude decidida. O srtm tem de ter linha de toda estação que fica (valor None = sem SRTM no ponto);
    sem linha, a rodada para. Nas coordenadas corrigidas (LAT-4, LON-1) o programa passa o SRTM do ponto corrigido.
  ⚠ ilhas: saem depois das duplicatas e da RG-6, como as gêmeas (o pareamento e a OD-2 contam com elas); não entram na
    grade nem são vizinhas; as séries ficam em etapas['ilhas']['séries'], só para conferência (D39 l.533-534). A ilha que já
    sai na coordenada (a A302, a mais de 50 km da divisa na admissão de 22/12) não chega a esta etapa: a série dela não fica
    em etapas['ilhas'].
  ⚠ vento: par = estação a 2 m (altura do cadastro ou da ficha da rede, VC-4, igual à conta do limites_d39.vento) e outra em
    altura diferente a até regras['vento']['distância_máxima_do_par_km'], nos dias em que as duas têm a velocidade medida e a
    série da velocidade do vento a 2 m com valor depois do QC (ROTEIRO, P6: séries limpas). A mesma estação não tem duas
    alturas no mesmo dia. A conversão não muda (escolha 7-1).
  ⚠ normais: das séries limpas das estações da grade (dobras), sem a guardada; uma variável de cada vez.
  ⚠ VZ-1: estação × mês da precipitação das séries limpas da grade; o passo (b), tirar os marcados da rede guardada se o
    satélite entrar, é da avaliação na rede guardada e não é desta função.
  ⚠ [23/12/2026] para as saídas do §2b: etapas['horas_do_dia'] (os dias das automáticas que a MH-1 tira antes da DS-1) e
    out['séries_da_grade'] (as séries limpas das estações da grade), só com completa=True.
  ⚠ "uma estação de fora" (D39 l.118) sai como leitura em etapas['validação_uma_estação']; a decisão da IN-2 é por blocos.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import copy
import math
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from datetime import date

import numpy as np

import admissao_d39 as ADM
import compacto_d39 as K
import cv_volume_d39 as CV
import decidir_volume_d39 as DEC
import deslocamento_d39 as DS
import copias_d39 as CP
import duplicatas_camadas_d39 as DC
import duplicatas_volume_d39 as DUP
import encadeamento_d39 as REF
import limites_d39 as LIM
import normais_d39 as NA
import qc_volume_d39 as QC
import radiacao_d39 as RA
import satelite_d39 as SAT
import tempo_d39 as TE

P = REF.PRECIPITACAO
VT = 'velocidade do vento a 2 m'
EPOCA = date(1970, 1, 1).toordinal()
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


# ------------------------------------------------------------------------------------------------ QC (itens 5 a 9)
# [25/12/2026] só a consistência interna (item 6) junta duas variáveis, a temperatura máxima e a mínima do ar; o resto do QC olha uma de cada vez
JUNTAS_NO_QC = (QC.REF.TMAX, QC.REF.TMIN)
_GUARDA = None


def _qc_do_grupo(tarefa):
    """As marcas do QC das séries das variáveis pedidas; com `sem_correção`, o mesmo QC com as séries das guardadas sem a correção da
    data (17-A), e só as marcas das estações que a DS-1 mudou. Só lê `_GUARDA`."""
    variaveis, sem_correcao = tarefa
    series, mudadas, cadastro, regras = _GUARDA
    usa = {**series, **mudadas} if sem_correcao else series
    marcas = QC.qc({k: _ultima_linha(s) for k, s in usa.items() if k[2] in variaveis}, cadastro, regras)
    if not sem_correcao:
        return marcas
    delas, nomes = QC.Marcas(), {k[1] for k in mudadas}
    for m in marcas.linhas():
        if m['estação'] in nomes:
            delas.append(m)
    return delas


def _grupos_do_qc(series):
    """As variáveis das séries em grupos que não se cruzam no QC, os maiores primeiro (para nenhum processo esperar no fim)."""
    dias = {}
    for k, s in series.items():
        g = JUNTAS_NO_QC if k[2] in JUNTAS_NO_QC else (k[2],)
        dias[g] = dias.get(g, 0) + len(s.dia)
    return sorted(dias, key=lambda g: (-dias[g], g))


def _juntar_marcas(partes):
    out = QC.Marcas()
    for m in partes:
        de = np.array([out.indice.setdefault(t, len(out.indice)) for t in m.textos], np.intc)
        for c, col in out.cols.items():
            col.frombytes(de[np.frombuffer(m.cols[c], np.intc)].tobytes() if len(m) else b'')
        out.ini.extend(m.ini)
        out.fim.extend(m.fim)
    out.textos = list(out.indice)
    return out


def _controle_de_qualidade(series, mudadas, cadastro, regras, processos):
    """(marcas do QC, marcas do QC sem a correção da data ou None). Com um processo, o QC inteiro de uma vez, como antes. Com mais, um
    trabalho por grupo de variáveis, ao mesmo tempo: as mesmas marcas, na ordem dos grupos, e dentro do grupo na ordem de antes."""
    global _GUARDA
    todas = {k[2] for k in series} | {k[2] for k in mudadas}
    _GUARDA = (series, mudadas, cadastro, regras)
    try:
        if processos <= 1:
            return _qc_do_grupo((todas, False)), _qc_do_grupo((todas, True)) if mudadas else None
        with ProcessPoolExecutor(processos, mp_context=multiprocessing.get_context('fork')) as p:
            # sem a correção, só os grupos das séries mudadas: quem chama só usa as marcas delas
            sem = [p.submit(_qc_do_grupo, (g, True)) for g in _grupos_do_qc(mudadas)]
            com = [p.submit(_qc_do_grupo, (g, False)) for g in _grupos_do_qc(series)]
            return _juntar_marcas([f.result() for f in com]), _juntar_marcas([f.result() for f in sem]) if mudadas else None
    finally:
        _GUARDA = None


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
            # ProcessPoolExecutor: se um processo morrer (falta de memória), sai erro na hora; o Pool esperava para sempre
            with ProcessPoolExecutor(processos, mp_context=multiprocessing.get_context('fork')) as p:
                res = list(p.map(_julga_grupo, tarefas, chunksize=1))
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


def _ate_a_data_final(series, data_final):
    """(as séries sem os dias depois da data final, quantos dias saíram). A série que fica sem nenhum dia sai."""
    fim, out, fora = date.fromisoformat(str(data_final)).toordinal(), {}, 0
    for k, s in series.items():
        fica = s.dia <= fim
        fora += int((~fica).sum())
        if fica.any():
            out[k] = s if fica.all() else _filtra(s, fica)
    return out, fora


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


# ------------------------------------------------------------------------------------------------ etapas da fase 1 (completa)
def _para(out, motivo):
    out['parada'] = motivo
    return out


def _altitude(ab, srtm, regras, out):
    """admissao_d39.altitude em cada estação que fica, por (rede, estação crua). Devolve False quando a rodada para."""
    chaves = [(c['rede'], str(c['estação'])) for c in ab['cadastro']]
    faltam = sorted(k for k in chaves if k not in srtm)
    if faltam:
        _para(out, f"altitude: {len(faltam)} estação(ões) sem linha em entradas['srtm']; a primeira é {':'.join(faltam[0])}")
        return False
    try:
        linhas = ADM.altitude([{'estação': k, 'altitude': c.get('altitude')} for k, c in zip(chaves, ab['cadastro'])],
                              srtm, regras)
    except ValueError as e:
        _para(out, f'altitude: {e}')
        return False
    tab = []
    for c, x in zip(ab['cadastro'], linhas):
        tab.append({'rede': c['rede'], 'estação': ab['ident'](c['rede'], c['estação']), 'altitude_cadastro': c.get('altitude'),
                    'altitude': x['altitude'], 'verificação': x['verificação'], 'aviso': x['aviso']})
        c['altitude'] = x['altitude']
    out['etapas']['altitude'] = tab
    for aviso in ('altitude não verificada', 'altitude do modelo'):
        n = sum(1 for x in tab if x['aviso'] == aviso)
        if n:
            out['avisos'].append(f'altitude: {n} estação(ões) com "{aviso}"')
    return True


def _tira_ilhas(ab, series, vento, regras, out):
    """Escolha 15: as ilhas saem da grade; as séries ficam na etapa, só para conferência."""
    ilhas = set(ADM.ilhas(ab['cadastro'], regras))
    saem = {(c['rede'], str(c['estação'])) for c in ab['cadastro'] if str(c['estação']) in ilhas}
    out['etapas']['ilhas'] = {'estações': sorted(ilhas, key=lambda c: c.encode('utf-8')),
                              'séries': {k: s for k, s in series.items() if k[:2] in saem}}
    if saem:
        ab['ficam'] = {k for k in ab['ficam'] if k not in saem}
        ab['cadastro'] = [c for c in ab['cadastro'] if (c['rede'], str(c['estação'])) not in saem]
        out['avisos'].append(f'{len(saem)} estação(ões) de ilha fora da grade, só para conferência (escolha 15)')
    return ({k: s for k, s in series.items() if k[:2] not in saem},
            {k: w for k, w in vento.items() if k not in saem})


def _pares_de_vento(vento, series, cadastro, regras):
    """Pares da VC-1: estação a 2 m com outra em outra altura a até a distância máxima, nos dias em que as duas têm velocidade
    medida e valor na série do vento a 2 m depois do QC. `vento` e `series` já com o nome único."""
    rv, raio = regras['vento'], regras['raio_da_terra_km']
    alvo, lim = float(rv['altura_alvo_m']), float(rv['distância_máxima_do_par_km'])
    cad = {(c['rede'], c['estação']): c for c in cadastro}

    def altura(k):                                                                                   # VC-4
        z = cad[k].get('altura_do_vento_m')
        if z is None or (isinstance(z, float) and math.isnan(z)) or (isinstance(z, str) and z.strip() == ''):
            z = rv['altura_da_ficha_da_rede_m'].get(k[0])
        return None if z is None else float(z)

    medido = {}
    for k, w in vento.items():
        s = series.get((k[0], k[1], VT))
        if k not in cad or altura(k) is None or s is None:
            continue
        fica = np.isin(w.dia, s.dia[~np.isnan(s.valor)]) & ~np.isnan(w.velocidade)
        if fica.any():
            medido[k] = (w.dia[fica], w.velocidade[fica])
    ordem = sorted(medido, key=lambda k: (str(k[0]).encode("utf-8"), str(k[1]).encode("utf-8")))
    pos = {k: (float(cad[k]['latitude']), float(cad[k]['longitude'])) for k in ordem}
    pares = []
    for a in (k for k in ordem if altura(k) == alvo):
        for b in (k for k in ordem if altura(k) != alvo):
            d = LIM._haversine(pos[a], pos[b], raio)
            if d > lim:
                continue
            comuns, ia, ib = np.intersect1d(medido[a][0], medido[b][0], return_indices=True)
            pares += [{'estação_2m': a[1], 'estação_z': b[1], 'distância_km': d, 'data': date.fromordinal(x),
                       'velocidade_2m': u, 'velocidade_z': v}
                      for x, u, v in zip(comuns.tolist(), medido[a][1][ia].tolist(), medido[b][1][ib].tolist())]
    return pares


def _normais(limpo, grade, regras):
    """normais_d39.normais nas estações da grade, uma série de cada vez (a saída é a mesma de uma vez só por variável)."""
    out = {'normais': [], 'fora': []}
    for (_r, est, var), s in sorted(limpo.items(), key=lambda x: (x[0][2], str(x[0][1]).encode('utf-8'))):
        if est not in grade:
            continue
        r = NA.normais([{'estação': est, 'variável': var, 'data': date.fromordinal(d), 'valor': v}
                        for d, v in zip(s.dia.tolist(), s.valor.tolist())], var, regras)
        out['normais'] += r['normais']
        out['fora'] += r['fora']
    return out


def _marcados(limpo, grade, cadastro, listas, prontas, sat, regras):
    """VZ-1: estação × mês do satélite nas séries limpas da grade, pelo satelite_d39.marcados_chirps, ou pelas marcas prontas
    (LP-N, [23/12/2026]: marcas_chirps_d39, {(estação, (ano, mês))}, já com o nome único)."""
    estacoes_meses = []
    for (_r, est, var), s in sorted(limpo.items(), key=lambda x: str(x[0][1]).encode('utf-8')):
        if var != sat['variável'] or est not in grade:
            continue
        for m in np.unique((s.dia.astype(np.int64) - EPOCA).astype('datetime64[D]').astype('datetime64[M]').astype(int)).tolist():
            estacoes_meses.append({'estação': est, 'mês': (1970 + m // 12, m % 12 + 1)})
    if prontas is not None:
        return sorted({(x['estação'], x['mês']) for x in estacoes_meses} & prontas, key=lambda t: (str(t[0]).encode('utf-8'), t[1]))
    return SAT.marcados_chirps(estacoes_meses, cadastro, listas, regras)


# ------------------------------------------------------------------------------------------------ encadeamento
def fase1(entradas, regras, processos=1, estações_por_grupo=50, completa=False, até_dobras=False):
    """A saída do encadeamento_d39.fase1 (etapas de hoje), com as séries, as marcas e os erros em arranjos; com completa=True,
    também as etapas do "pode" de 23/12/2026 (cabeçalho). Com até_dobras=True (programa_fase1_d39.py), para antes da etapa 7,
    com estado 'dobras' e, a mais, out['limpo'], out['cadastro'] e out['marcados']."""
    out = {'estado': 'parado', 'parada': None, 'etapas': {}, 'avisos': [], 'dependências': []}
    TE.passo('cadastro e altitude')
    ab = REF.abertura(copy.deepcopy(entradas['cadastro']), entradas.get('coordenadas'), entradas.get('guardada'), regras,
                      ADM.coordenada, out, entradas.get('postos_da_ANA_do_INMET'))
    if ab is None:
        return out
    series = {k: s for k, s in entradas['séries'].items() if k[:2] in ab['ficam'] and len(s.dia)}
    vento = {k: w for k, w in (entradas.get('vento') or {}).items() if k in ab['ficam']}
    sat = regras['decisão'].get('satélite') if completa else None
    if completa:
        srtm = entradas.get('srtm')
        if srtm is None:
            return _para(out, "altitude: falta entradas['srtm'] ({(rede, estação): altitude do SRTM no ponto, ou None}); a "
                              'rodada completa para')
        if sat is not None and entradas.get('listas_chirps') is None and entradas.get('marcas_chirps') is None:
            return _para(out, "satélite (VZ-1): falta entradas['marcas_chirps'] (LP-N) ou entradas['listas_chirps'], as listas mensais do "
                              'CHIRPS; a rodada para')
        if sat is not None and (regras.get('satélite') or {}).get('fim') is None:
            return _para(out, "satélite (VZ-1): falta regras['satélite']['fim'] (PS-1, D39 l.614); a rodada para")
        if not _altitude(ab, srtm, regras, out):
            return out

    # ---- 2. duplicatas e OD-2
    TE.passo('duplicatas')
    dup = DUP.duplicatas(series, ab['cadastro'], entradas.get('fichas') or [], vento, regras)
    if entradas.get('camada_no_teste') is not None:          # [23/12/2026] DC-1: só na rodada do teste das camadas
        dup = DC.preferir_camada_a(dup, series, entradas['camada_no_teste'])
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
    TE.passo('gêmeas, ilhas e janela das automáticas')
    REF.tira_gemeas(ab, regras, out)
    series = {k: s for k, s in series.items() if k[:2] in ab['ficam']}
    if completa:
        series, vento = _tira_ilhas(ab, series, vento, regras, out)
    ficam, cadastro = ab['ficam'], ab['cadastro']

    # ---- 2b. [26/12/2026, nº 496] cópias a mais de 1 km (copias_d39.py), só na rodada completa
    copiados = {}                                             # {(rede, estação, variável): dias tirados}: vale também na janela
    if completa:
        TE.passo('cópias a mais de 1 km')
        camada = entradas.get('camada_no_teste') or {}
        redes_fora = regras['dobras'].get('redes_fora_da_grade')                          # RG-14, como no limites_d39
        if redes_fora is None:
            redes_fora = regras['rede_guardada']['redes_fora_do_sorteio']
        fora_da_grade = (ab['guard_chaves'] | {k for k, m in camada.items() if m in ('B', 'C')} | {k for k in ficam if k[0] in redes_fora})
        cop = CP.copias(series, vento, cadastro, entradas.get('fichas') or [], regras, ficam - fora_da_grade,
                        camada=entradas.get('camada_no_teste'), processos=processos)
        antes_das_copias = {k[:2] for k in series} & ab['guard_chaves']
        series, vento = CP.retirar(series, vento, cop['retirar'])
        cop['guardadas_sem_dia'] = sorted(antes_das_copias - {k[:2] for k in series})
        copiados = cop.pop('retirar')
        saem |= {k for k, dias in copiados.items() if dias is None}
        out['etapas']['cópias'] = cop
        if cop['pares']:
            out['avisos'].append('cópias a mais de 1 km (nº 496): há série ou ano repetido que saiu; a lista está na etapa das cópias')

    # ---- 3. janela do dia: as automáticas pela janela da escolha 1, com a MH-1, e o deslocamento
    if any(k[0] == REF.AUTOMATICAS for k in series):
        jan = entradas.get('janela_das_automáticas')
        if not jan:
            out['parada'] = ("janela das automáticas: falta entradas['janela_das_automáticas'] (leitura_d39.py), ou está vazia; o "
                             'diário nominal não está na janela da escolha 1')
            return out
        series = {k: s for k, s in series.items() if k[0] != REF.AUTOMATICAS}
        minimo, tirados = regras['horas_mínimas_do_dia'], 0
        curtos = []                                                  # [23/12/2026] para o REPROVADOS.csv (completa)
        for k, s in jan.items():
            if k[:2] not in ficam or k in saem:
                continue
            if copiados.get(k) is not None:                      # os dias que as cópias tiraram também não voltam pela janela
                s = _filtra(s, ~np.isin(s.dia, copiados[k]))
            cheias = (s.horas == K.AUSENTE) | (s.horas >= minimo)
            tirados += int((~cheias).sum())
            com_valor = ~cheias & ~np.isnan(s.valor)
            if com_valor.any():
                curtos.append({'rede': k[0], 'estação': k[1], 'variável': k[2], 'dias': s.dia[com_valor].copy()})
            if cheias.any():
                series[k] = _filtra(s, cheias)
        if tirados:
            out['avisos'].append(f'janela das automáticas: {tirados} valor(es) diário(s) com menos de '
                                 f'{minimo} horas com dado saem antes do deslocamento (MH-1)')
        if completa:
            out['etapas']['horas_do_dia'] = curtos
    for c in cadastro:                                                                                # GQ-1 e RG-11
        c['guardada'] = (c['rede'], str(c['estação'])) in ab['guard_chaves']
    antes = {k: s for k, s in series.items() if (k[0], str(k[1])) in ab['guard_chaves']}   # [23/12/2026] 17-A
    TE.passo('deslocamento')
    des = deslocamento(series, cadastro, regras, processos, estações_por_grupo)
    if entradas.get('data_final') is not None:               # [27/12/2026] a data corrigida para depois da data final sai: a leitura já parou nela
        des['séries'], fora = _ate_a_data_final(des['séries'], entradas['data_final'])
        if fora:
            out['avisos'].append(f'deslocamento: {fora} dia(s) corrigido(s) para depois da data final saem')
    out['etapas']['deslocamento'] = des
    out['avisos'].extend(des['avisos'])

    # ---- do qc em diante, a estação tem nome único
    des['séries'] = series = {(k[0], ab['ident'](k[0], k[1]), k[2]): s for k, s in des['séries'].items()}
    for c in cadastro:
        c['estação'] = ab['ident'](c['rede'], c['estação'])

    # [23/12/2026] 17-A: as guardadas que a DS-1 mudou, para a validação sem a correção sair ao lado (só leitura)
    mudadas = {}
    for k, s in antes.items():
        novo = (k[0], ab['ident'](k[0], k[1]), k[2])
        d = series.get(novo)
        if d is None or not (np.array_equal(s.dia, d.dia) and np.array_equal(s.valor, d.valor, equal_nan=True)):
            mudadas[novo] = s

    # ---- 4. qc e 5. tamanho mínimo
    TE.passo('controle de qualidade')                        # inclui o das guardadas sem a correção da data (17-A), só na completa
    marcas, delas = _controle_de_qualidade(series, mudadas if completa else {}, cadastro, regras, processos)
    out['etapas']['qc'] = marcas
    if completa and 'status_ana_sem_status' in regras:                   # [23/12/2026] SB-1: o aviso, contado fora das marcas
        n = QC.dias_sem_status({k: _ultima_linha(s) for k, s in series.items()}, regras)
        cru = {(c['rede'], ab['ident'](c['rede'], c['estação'])): str(c['estação']) for c in entradas['cadastro']}
        n = [dict(x, estação=cru[(x['rede'], x['estação'])]) for x in n]                    # com o código da rede
        out['etapas']['dias_sem_status'] = n
        if n:
            out['avisos'].append(f"{sum(x['dias'] for x in n)} dias sem status da ANA entram no controle de qualidade, em "
                                 f"{len({(x['rede'], x['estação']) for x in n})} estações (SB-1)")
    elif completa:
        out['avisos'].append("regras sem 'status_ana_sem_status': os dias sem status da ANA não foram contados (SB-1)")
    tiram = set(regras['tamanho_mínimo']['ações_que_tiram_o_dia'])
    if completa and antes:
        out['etapas']['guardadas_na_data'] = {'guardadas': len({k[:2] for k in antes}),
                                              'corrigidas_ou_com_trecho_perdido': sorted({k[1] for k in mudadas})}
    if completa and mudadas:                     # o mesmo QC sobre as séries sem a correção; só as marcas delas valem
        so = _dias_fora(delas, tiram)
        sem = {k: _filtra(s, ~np.isin(s.dia, so[k[1:]])) if k[1:] in so else s for k, s in mudadas.items()}
        out['guardadas_sem_correção'] = {k: _ultima_linha(_filtra(s, ~np.isnan(s.valor))) for k, s in sem.items()}
    fora = _dias_fora(marcas, tiram)
    series = {k: _filtra(s, ~np.isin(s.dia, fora[k[1:]])) if k[1:] in fora else s for k, s in series.items()}
    if completa and entradas.get('insolação') is not None:                                  # [23/12/2026] OQ-1, passos (2) a (4)
        TE.passo('radiação solar estimada')
        fica = {(r, str(e)) for r, e in ficam}
        insol = {(k[0], ab['ident'](k[0], k[1])): s for k, s in entradas['insolação'].items() if (k[0], str(k[1])) in fica}
        est = RA.liga(insol, series, cadastro, regras)
        cru = {(c['rede'], ab['ident'](c['rede'], c['estação'])): str(c['estação']) for c in entradas['cadastro']}
        for x in est['reprovados']:                                                        # o REPROVADOS.csv usa o código cru
            x['estação'] = cru[(x['rede'], x['estação'])]
        out['etapas']['radiação_estimada'] = {k: v for k, v in est.items() if k != 'marcas'}
        if est['parada']:
            return _para(out, est['parada'])
        for m in est['marcas']:
            marcas.append(m)
        for nome in ('sem_latitude', 'sem_região'):
            if est['resumo'].get(nome):
                out['avisos'].append(f'radiação solar estimada: {len(est["resumo"][nome])} convencional(is) {nome.replace("_", " ")}, '
                                     'sem estimativa')
        genericas = sum(1 for c in est['células'] if c['aviso'])
        if genericas:
            out['avisos'].append(f'Angström genérico em {genericas} de {len(est["células"])} células de região × mês (AN-8)')
        series.update(est['séries'])
    TE.passo('tamanho mínimo e dobras')
    tam = _tamanho_minimo(series, regras)
    out['etapas']['tamanho_mínimo'] = tam
    entra = {(t['estação'], t['variável']) for t in tam if t['entra_na_grade']}
    # [23/12/2026] CT-1 (l.71, 5-1): a guardada vai para a validação com qualquer tamanho; a grade segue com o mínimo
    guard = {c['estação'] for c in cadastro if c.get('guardada')} if completa else set()
    limpo = {k: _ultima_linha(_filtra(s, ~np.isnan(s.valor))) for k, s in series.items()
             if k[1:] in entra or (k[1] in guard and (~np.isnan(s.valor)).any())}

    # [23/12/2026] CT-1: as séries curtas fora da rede guardada, só para a leitura à parte (series_curtas_d39)
    curtas = {} if not completa else {k: s for k, s in ((k, _ultima_linha(_filtra(s, ~np.isnan(s.valor)))) for k, s in
                                                        series.items() if k[1:] not in entra and k[1] not in guard) if len(s.dia)}

    # ---- 6. dobras com a guardada dada
    dob = LIM.dobras(cadastro, ab['guardada'], regras)
    out['etapas']['dobras'] = dob
    marcados = None
    if completa:
        TE.passo('vento, normais e meses marcados do satélite')
        grade = set(dob['grupo'])
        out['séries_curtas'] = curtas
        out['séries_da_grade'] = {k: s for k, s in limpo.items() if k[1] in grade}       # limpas; para as saídas e a grade
        vento_unico = {(r, ab['ident'](r, e)): w for (r, e), w in vento.items() if (r, e) in ficam}
        out['etapas']['vento'] = LIM.vento(_pares_de_vento(vento_unico, series, cadastro, regras), cadastro, ab['guardada'], regras)
        out['etapas']['normais'] = _normais(limpo, grade, regras)
        if sat is not None:
            prontas = entradas.get('marcas_chirps')
            if prontas is not None:                                       # [23/12/2026] LP-N; o quadro (P12) usa as mesmas, também nas guardadas
                prontas = out['marcas_chirps'] = {(ab['ident'](*k), tuple(am)) for k, am in prontas if k in ab['por_chave']}
            marcados = _marcados(limpo, grade, cadastro, entradas.get('listas_chirps'), prontas, sat, regras)
            out['etapas']['satélite'] = {'marcados': marcados}

    if até_dobras:                                                       # [23/12/2026] a P7 e a P8 são do programa da rodada
        out.update({'estado': 'dobras', 'limpo': limpo, 'cadastro': cadastro, 'marcados': marcados})
        return out

    # ---- 7. validação por concorrente e decisão
    erros, val, uma = [], [], []
    for c in regras['concorrentes']:
        s = CV.validacao_cruzada(limpo, cadastro, dob, c['variável'], c['nome'], c['método'], c['candidatos'], regras, 'blocos',
                                 processos)
        val.append({'variável': c['variável'], 'nome': c['nome'], 'saída': s})
        erros.append(s['erros'])
        if completa:                                                                                  # D39 l.118, leitura
            uma.append({'variável': c['variável'], 'nome': c['nome'],
                        'saída': CV.validacao_cruzada(limpo, cadastro, dob, c['variável'], c['nome'], c['método'],
                                                      c['candidatos'], regras, 'uma estação', processos)})
    out['etapas']['validação'] = val
    if completa:
        out['etapas']['validação_uma_estação'] = uma
    out['etapas']['decidir'] = DEC.decidir(erros, regras, marcados=marcados)
    out['estado'] = 'completo'
    return out
