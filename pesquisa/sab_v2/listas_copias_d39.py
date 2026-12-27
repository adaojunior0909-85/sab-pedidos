"""As três listas do item (6) das cópias a mais de 1 km (PROTOCOLO_D39, notas dos nº 496 e 498), para o quadro final do D39: meses copiados,
coordenadas em graus inteiros e postos da AI-1 a mais de 10 km. Só aviso e lista: nada sai da grade, nenhuma conta do quadro muda.

[27/12/2026] A definição de "mês copiado" é a da nota datada de 27/12/2026 do PROTOCOLO_D39, fixada antes de o quadro rodar: duas séries da mesma
variável, de estações diferentes, a qualquer distância, num mês civil de 1961 a 2025, com 80% ou mais dos dias em comum (23 de 28; 24 de 29 ou 30;
25 de 31) e 99% ou mais idênticos (num mês, todos), nas tolerâncias das duplicatas. Na precipitação, 5 dias ou mais em comum em que uma das duas
passa de 0,5 mm (com 1 a 4, só contado à parte; sem nenhum, não é cópia); nas outras variáveis, 5 valores diferentes ou mais.

Leituras declaradas (⚠, para a revisão):
  ⚠ testam-se os pares em que as duas séries ficaram na grade ou na rede guardada (fase['limpo']), com as datas e os valores da leitura, antes do
    deslocamento (DS-1) e do controle de qualidade; dia com dado como nas cópias (copias_d39);
  ⚠ o que a regra das cópias tirou sai antes da procura, par a par, na ordem em que ela tirou; no vento, pelos dias da velocidade a 2 m;
  ⚠ a velocidade do vento é comparada a 2 m, e não a medida; na radiação solar, a tolerância é metade do maior dos menores intervalos das duas
    séries (TR-1 sem o passo da ficha); a radiação estimada pela insolação não passa aqui;
  ⚠ "5 valores diferentes": os da primeira estação do par nos dias em comum; os mínimos de 5 dias e de 5 valores não têm fonte no projeto;
  ⚠ o mês é o da data da leitura.
As listas têm código de estação: só saem da máquina cifradas (nº 489, item 3), e por isso o nome não começa por QUADRO_.
A triagem trabalha em décimos inteiros, com folga de um décimo a mais, e nunca perde um par; só o teste exato, sobre os valores, decide.
Só numpy e módulos do D39. Sem Earth Engine, sem rede. Só `grava` escreve, na pasta dada.
"""
import csv
import math
import multiprocessing
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import copias_d39 as CP
import duplicatas_d39 as REF

ANOS = (1961, 2025)
FRACAO_DO_MES = 0.80
DIAS_COM_PRECIPITACAO = 5
VALORES_DIFERENTES = 5
FAIXAS = ('até 1 km', 'de 1 a 10 km', 'mais de 10 km')
COLUNAS_MESES = ('variável', 'ano', 'mês', 'rede_a', 'estação_a', 'rede_b', 'estação_b', 'distância_km', 'faixa', 'dias_em_comum', 'dias_com_precipitação',
                 'da_rede_guardada')
COLUNAS_GRAUS = ('rede', 'estação', 'latitude', 'longitude', 'da_rede_guardada', 'variáveis')
COLUNAS_POSTOS = ('posto', 'rede_do_par', 'convencional', 'distância_km', 'dias_que_ficam', 'situação')
_MES = None                                 # {(ano, mês): (índices, matriz)}, herdado pelos processos (fork)


def _codigo(rede, nome):
    """O código da rede a partir do nome único da estação ('rede|código' nos códigos repetidos entre redes)."""
    return nome[len(rede) + 1:] if nome.startswith(f'{rede}|') else nome


def _sem_as_copias(dados, pares, var):
    """`dados` sem o que a regra das cópias tirou, pelos 'pares' da etapa, na ordem dela."""
    dados = dict(dados)
    for p in pares:
        if p['variável'] != var:
            continue
        a, b = (p['fonte_a'], str(p['codigo_a'])), (p['fonte_b'], str(p['codigo_b']))
        sai, fica = (a, b) if p['sai'] == REF._rot(a) else (b, a)
        if sai not in dados:
            continue
        if p['escopo'] == 'série':
            del dados[sai]
        elif fica in dados:
            anos = [int(x) for x in p['escopo'].split(':')[1].split(',')]
            dias, v = dados[sai]
            resta = ~(np.isin(dias, dados[fica][0]) & np.isin(CP._anos_e_dia(dias)[0], anos))
            if resta.any():
                dados[sai] = (dias[resta], v[resta])
            else:
                del dados[sai]
    return dados


def _por_mes(dados, chaves, minimos):
    """{(ano, mês): (índices, matriz estação × dia, em décimos)} dos meses com os dias mínimos."""
    sem, linhas = np.iinfo(np.int16).min, {}
    for i, k in enumerate(chaves):
        dias, v = dados[k]
        d = CP._datas(dias)
        mes = d.astype('datetime64[M]')
        m = mes.astype(np.int64)
        dia = (d - mes).astype(np.int64)
        x = np.clip(np.rint(v * 10), -32000, 32000).astype(np.int16)
        cortes = np.flatnonzero(np.diff(m)) + 1
        for ini, fim in zip(np.r_[0, cortes], np.r_[cortes, len(m)]):
            ano, me = int(m[ini]) // 12 + 1970, int(m[ini]) % 12 + 1
            if ANOS[0] <= ano <= ANOS[1] and fim - ini >= minimos(ano, me):
                linhas.setdefault((ano, me), []).append((i, dia[ini:fim], x[ini:fim]))
    out = {}
    for k, ls in linhas.items():
        mat = np.full((31, len(ls)), sem, np.int16)
        for r, (_i, dia, x) in enumerate(ls):
            mat[dia, r] = x
        out[k] = (np.array([l[0] for l in ls], np.int64), mat)
    return out


def _triagem(tarefa):
    """[(ano, mês, i, j)], i < j, dos pares que podem ser cópia no mês: nenhum dia em comum difere mais que a folga."""
    meses, folga, precipitacao, maior_que, minimos = tarefa
    sem, out = np.iinfo(np.int16).min, []
    for am in meses:
        idx, mat = _MES[am]
        minimo = minimos[am]
        for r in range(len(idx) - 1):
            a = mat[:, r]
            dias = np.flatnonzero(a > maior_que if precipitacao else a != sem)
            if not len(dias):
                continue
            dias = dias[np.argsort(-a[dias], kind='stable')]                            # os maiores primeiro: na precipitação afastam quase todas
            quem = np.arange(r + 1, len(idx))
            for d in dias[:3]:
                x = mat[d, quem]
                quem = quem[(x == sem) | (np.abs(x.astype(np.int32) - int(a[d])) <= folga)]
                if not len(quem):
                    break
            if not len(quem):
                continue
            tem = np.flatnonzero(a != sem)
            x = mat[np.ix_(tem, quem)].astype(np.int32)
            comum = x != sem
            difere = comum & (np.abs(x - a[tem].astype(np.int32)[:, None]) > folga)
            quem = quem[(comum.sum(axis=0) >= minimo) & ~difere.any(axis=0)]
            out += [(am[0], am[1], int(idx[r]), int(idx[j])) for j in quem.tolist()]
    return out


def _dias_do_mes(ano, mes):
    return int((np.datetime64(f'{ano:04d}-{mes:02d}', 'M') + 1).astype('datetime64[D]').astype(int) - np.datetime64(f'{ano:04d}-{mes:02d}', 'D').astype(int))


def dias_minimos(ano, mes):
    return math.ceil(FRACAO_DO_MES * _dias_do_mes(ano, mes) - 1e-9)


def meses_copiados(series_lidas, cadastro, limpo, pares, regras, processos=1):
    """(linhas de COLUNAS_MESES, {variável: meses-par idênticos com 1 a 4 dias de precipitação}). `series_lidas`: {(rede, código, variável): Serie}
    da leitura; `cadastro` e `limpo`: os da fase 1, com o nome único; `pares`: os da etapa das cópias."""
    global _MES
    rd, raio = regras['duplicatas'], regras['raio_da_terra_km']
    folga, frac = rd['folga_de_arredondamento'], rd['fração_de_idênticos_mínima']
    cad = {(str(c['rede']), _codigo(str(c['rede']), str(c['estação']))): c for c in cadastro}
    ficaram = {(str(r), _codigo(str(r), str(e)), v) for r, e, v in limpo}
    out, poucos = [], {}
    for var in sorted({k[2] for k in ficaram}):
        dados = {}
        for (rede, est, v), s in series_lidas.items():
            k = (str(rede), str(est))
            if v != var or (*k, v) not in ficaram or k not in cad:
                continue
            fica = CP._com_dado(rede, v, s, regras)
            if fica.any():
                inteira = fica.all()                                                     # sem copiar a série que serve inteira
                dados[k] = CP._uma_por_data(np.asarray(s.dia if inteira else s.dia[fica]), np.asarray(s.valor if inteira else s.valor[fica], float))
        dados = _sem_as_copias(dados, pares, var)
        chaves = sorted(dados, key=REF._ordem_saida)
        chuva = var == REF.PRECIPITACAO
        if var == REF.RADIACAO:
            passos = {k: REF._menor_intervalo(dados[k][1].tolist()) for k in chaves}
            maior = 0.5 * max((p for p in passos.values() if p is not None), default=0.0)

            def tolerancia(a, b, passos=passos):
                ps = [p for p in (passos[a], passos[b]) if p is not None]
                return 0.5 * max(ps) if ps else None
        else:
            maior = float(rd['tolerância_de_idêntico'][var])

            def tolerancia(_a, _b, t=maior):
                return t
        _MES = _por_mes(dados, chaves, dias_minimos)
        ordem = sorted(_MES)
        folga_int = int(math.floor(10 * (maior + folga))) + 1
        maior_que = int(math.floor(10 * CP.COM_PRECIPITACAO_MM)) - folga_int - 1               # "passa de 0,5 mm" em uma das duas: com a folga, nas duas
        n = max(1, min(len(ordem), processos * 8))
        tarefas = [(ordem[p::n], folga_int, chuva, maior_que, {am: dias_minimos(*am) for am in ordem[p::n]}) for p in range(n)]
        try:
            if processos > 1:
                with ProcessPoolExecutor(processos, mp_context=multiprocessing.get_context('fork')) as p:
                    triados = [x for saida in p.map(_triagem, tarefas) for x in saida]
            else:
                triados = [x for t in tarefas for x in _triagem(t)]
        finally:
            _MES = None
        for ano, mes, i, j in sorted(triados):
            a, b = chaves[i], chaves[j]
            tol = tolerancia(a, b)
            if tol is None:
                continue
            d0 = np.datetime64(f'{ano:04d}-{mes:02d}-01', 'D').astype(int) + CP._EPOCA
            partes = []
            for k in (a, b):
                dias, v = dados[k]
                p, q = np.searchsorted(dias, (d0, d0 + _dias_do_mes(ano, mes)))
                partes.append((dias[p:q], v[p:q]))
            comum, ia, ib = np.intersect1d(partes[0][0], partes[1][0], assume_unique=True, return_indices=True)
            x, y = partes[0][1][ia], partes[1][1][ib]
            if len(comum) < dias_minimos(ano, mes) or (np.abs(x - y) <= tol + folga).sum() < frac * len(comum) - 1e-9:
                continue
            com = int(((x > CP.COM_PRECIPITACAO_MM) | (y > CP.COM_PRECIPITACAO_MM)).sum()) if chuva else None
            if chuva and com < DIAS_COM_PRECIPITACAO:
                if com:
                    poucos[var] = poucos.get(var, 0) + 1
                continue
            if not chuva and len(np.unique(x)) < VALORES_DIFERENTES:
                continue
            km = float(REF._haversine(float(cad[a]['latitude']), float(cad[a]['longitude']), float(cad[b]['latitude']), float(cad[b]['longitude']), raio))
            guardadas = sum(bool(cad[k].get('guardada')) for k in (a, b))
            out.append(dict(zip(COLUNAS_MESES, (var, ano, mes, *a, *b, round(km, 3), _faixa(km), len(comum), '' if com is None else com,
                                                ('nenhuma', 'uma', 'as duas')[guardadas]))))
    return out, poucos


def _faixa(km):
    return FAIXAS[0] if km <= 1.0 else FAIXAS[1] if km <= 10.0 else FAIXAS[2]


def graus_inteiros(chaves, cadastro, limpo):
    """As estações da etapa das cópias com coordenada em graus inteiros que têm série na grade ou na rede guardada."""
    tem = {}
    for r, e, v in limpo:
        tem.setdefault((str(r), _codigo(str(r), str(e))), []).append(v)
    cad = {(str(c['rede']), _codigo(str(c['rede']), str(c['estação']))): c for c in cadastro}
    out = []
    for k in chaves:
        k = (str(k[0]), str(k[1]))
        if k in tem and k in cad:
            c = cad[k]
            out.append(dict(zip(COLUNAS_GRAUS, (*k, c['latitude'], c['longitude'], 'sim' if c.get('guardada') else 'não', '; '.join(sorted(tem[k]))))))
    return out


def postos_longe(postos, limpo, pares):
    """Os postos da ANA operados pelo INMET a mais de 10 km da convencional (AI-1), com o que houve com cada um."""
    ficaram = {(str(r), _codigo(str(r), str(e))) for r, e, v in limpo if v == REF.PRECIPITACAO}
    copia = {p['sai']: p['escopo'] for p in pares if p['variável'] == REF.PRECIPITACAO}
    out = []
    for x in postos or ():
        if x['faixa'] != 'mais de 10 km':
            continue
        k = (str(x['rede']), str(x['posto']))
        escopo = copia.get(REF._rot(k))
        situacao = ('saiu a série, pela regra das cópias' if escopo == 'série' else
                    'saiu por outro motivo' if k not in ficaram else
                    f'saíram {escopo}, pela regra das cópias' if escopo else 'fica')
        out.append(dict(zip(COLUNAS_POSTOS, (x['posto'], x['rede_do_par'], x['convencional'], round(float(x['distância_km']), 3), x['dias_que_ficam'], situacao))))
    return out


def listas(fase, series_lidas, postos, regras, processos=1):
    """{'meses', 'graus', 'postos', 'poucos'}, da fase 1 pronta e do que veio da leitura."""
    etapa = fase['etapas'].get('cópias') or {'pares': [], 'graus_inteiros': []}
    meses, poucos = meses_copiados(series_lidas, fase['cadastro'], fase['limpo'], etapa['pares'], regras, processos)
    return {'meses': meses, 'poucos': poucos, 'graus': graus_inteiros(etapa['graus_inteiros'], fase['cadastro'], fase['limpo']),
            'postos': postos_longe(postos, fase['limpo'], etapa['pares'])}


def avisos(l):
    """Só contagens, para o QUADRO_AVISOS: nenhum código de estação."""
    out = []

    def conta(assunto, conjunto, n, valor=''):
        out.append({'assunto': assunto, 'conjunto': conjunto, 'contagem': n, 'valor': valor})
    por = {}
    for x in l['meses']:
        for grupo in (x['faixa'], 'com uma da rede guardada' if x['da_rede_guardada'] == 'uma' else None):
            if grupo:
                por.setdefault((x['variável'], grupo), []).append(frozenset([(x['rede_a'], x['estação_a']), (x['rede_b'], x['estação_b'])]))
    for var in dict.fromkeys(x['variável'] for x in l['meses']):
        for grupo in (*FAIXAS, 'com uma da rede guardada'):
            if (var, grupo) in por:
                conta('meses copiados que ficam (nº 496, item 6), par × mês', f'{var}, {grupo}', len(por[var, grupo]), f'{len(set(por[var, grupo]))} pares de estações')
    for var, n in l['poucos'].items():
        conta('meses idênticos com 1 a 4 dias de precipitação, só contados', var, n)
    if l['graus']:
        conta('estações com a coordenada em graus inteiros', '', len(l['graus']))
    for s in dict.fromkeys(x['situação'].split(' anos')[0] for x in l['postos']):
        conta('postos da ANA operados pelo INMET a mais de 10 km (AI-1)', s, sum(x['situação'].split(' anos')[0] == s for x in l['postos']))
    return out


def grava(l, pasta):
    for nome, colunas, linhas in (('LISTA_MESES_COPIADOS', COLUNAS_MESES, l['meses']), ('LISTA_GRAUS_INTEIROS', COLUNAS_GRAUS, l['graus']),
                                  ('LISTA_POSTOS_AI1_LONGE', COLUNAS_POSTOS, l['postos'])):
        with open(os.path.join(pasta, nome + '.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, colunas, lineterminator='\n')
            w.writeheader()
            w.writerows(linhas)
