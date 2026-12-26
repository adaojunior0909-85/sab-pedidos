"""Cópias a mais de 1 km no D39 (PROTOCOLO_D39, nota datada de 26/12/2026, nº 496: opção A, e AI-1 reaberta só nisto).

Roda no encadeamento (completa), depois das duplicatas, da RG-6 e das ilhas e antes da janela do dia, do deslocamento (DS-1) e do controle de
qualidade. Não é um dos 9 módulos da QV-4 e não muda nenhum deles.

Regra (texto da nota): (1) a mais de 1 km, cópia com 365 dias ou mais em comum e 99% ou mais de dias idênticos nas tolerâncias das
duplicatas; na precipitação, também 90% ou mais de idênticos nos dias em que uma das duas passa de 0,5 mm. (2) senão, o mesmo teste em cada
ano civil com 292 (293) dias ou mais em comum, e saem só os dias em comum desses anos. (3) até 10 km, fica a que as regras em vigor
preferem; sem regra para o par, a de mais dias e, no empate, a de menor código. (4) acima de 10 km, fica a de maior correlação média, nos
dias copiados, com as 5 estações da grade mais próximas fora do par com 365 dias ou mais em comum (variáveis do ar: desvios da média do mês);
sem como calcular, o item 3. (5) nenhuma coordenada muda; no teste das camadas vale a DC-1.

Leituras declaradas (⚠, para a revisão):
  ⚠ dia com dado como nas duplicatas (horas ≥ mínimo; ANA convencional sem precipitação negativa), um por data (a última linha); na
    velocidade do vento compara-se a medida (antes da eq. 47), e a retirada tira a série e a medida;
  ⚠ "tolerâncias já fixadas": as das duplicatas; na radiação solar, a da TR-1 (a estimada pela insolação entra depois e não passa aqui);
  ⚠ "mais dias com dado" no vento: os do diário (velocidade a 2 m), como na DF-1 das duplicatas;
  ⚠ precipitação sem nenhum dia com precipitação em comum (0 de 0) não é cópia;
  ⚠ ano civil é o da data nominal; "o mesmo teste" inclui os 90% da precipitação;
  ⚠ na cópia da série toda, sai a série inteira da que perde, também os dias que a outra não tem (como nas duplicatas);
  ⚠ nas automáticas, "dias em comum" são os do diário nominal; a janela do dia tira essas mesmas datas, e fica com as outras do ano;
  ⚠ os pares são tratados um a um, do mais perto para o mais longe (empate por rede e código), e cada um é testado de novo sobre o que
    sobrou; quem fica (dias com dado, correlação) é decidido com os dados de antes de qualquer cópia;
  ⚠ "desvios da média do mês": em cada estação, a média do mês de cada ano nos dias usados na correlação;
  ⚠ item (4) (nº 498): a vizinha serve com 365 dias ou mais em comum com a série toda; o r usa os dias copiados, com 365 ou mais em comum
    com ela na cópia da série toda e 292 (293 num único ano bissexto) na cópia por ano;
  ⚠ vizinhas: as da grade nesta rodada (fora as guardadas, as redes fora da grade e, no teste das camadas, as B e C), fora o par; com menos de 5 que sirvam, valem
    as que houver; vizinha sem variação (r sem valor) não conta; correlações iguais caem no item 3;
  ⚠ a guardada que fica sem nenhum dia é só listada (as gêmeas dela continuam fora da grade);
  ⚠ os meses copiados fora destes critérios (item 6) não são procurados aqui: ficam para o quadro final.
A triagem compara todos os pares, a qualquer distância, em décimos inteiros, com folga de um décimo a mais (e, na precipitação, teto de
12 mm), que nunca perde um par; só o teste exato, sobre os valores, decide. Só numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import math
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from datetime import date

import numpy as np

import compacto_d39 as K
import duplicatas_d39 as REF

KM_DA_CORRELACAO = 10.0                 # item (4)
VIZINHAS = 5
COM_PRECIPITACAO_MM = 0.5               # "passa de 0,5 mm"
FRACAO_COM_PRECIPITACAO = 0.90
_EPOCA = date(1970, 1, 1).toordinal()
_ANOS = None                            # {ano: (índices, matriz)}, herdado pelos processos (fork)


def _datas(dias):
    return (np.asarray(dias, np.int64) - _EPOCA).astype('datetime64[D]')


def _anos_e_dia(dias):
    d = _datas(dias)
    a = d.astype('datetime64[Y]')
    return a.astype(np.int64) + 1970, (d - a).astype(np.int64)


def _no_ano(minimos, ano):
    return minimos[366 if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0) else 365]


def _uma_por_data(dia, valor):
    if (dia[1:] > dia[:-1]).all():                                              # já em ordem e sem data repetida: sem copiar
        return dia, valor
    o = np.argsort(dia, kind='stable')
    d, v = dia[o], valor[o]
    ultima = np.append(d[1:] != d[:-1], True)
    return d[ultima], v[ultima]


def _com_dado(rede, var, s, regras):
    """Os dias com dado da série do diário, como nas duplicatas: horas ≥ mínimo; ANA convencional sem precipitação negativa."""
    fica = ~np.isnan(s.valor) & ((s.horas == K.AUSENTE) | (s.horas >= regras['horas_mínimas_do_dia']))
    if var == REF.PRECIPITACAO and rede == regras['duplicatas']['redes_da_ANA'][0]:
        fica &= ~(s.valor < 0)
    return fica


def preparar(series, vento, cadastro, regras, var):
    """{(rede, estação): (dias, valores)} de uma variável, uma de cada vez (memória): na velocidade do vento, a velocidade medida."""
    cad = {(str(e['rede']), str(e['estação'])) for e in REF._linhas(cadastro)}
    if var == REF.VENTO:
        todas = (((rede, est), w.dia, w.velocidade, ~np.isnan(w.velocidade)) for (rede, est), w in vento.items() if (rede, est) in cad)
    else:
        todas = (((rede, est), s.dia, s.valor, _com_dado(rede, var, s, regras)) for (rede, est, v), s in series.items()
                 if v == var and (rede, est) in cad)
    out = {}
    for k, dia, valor, fica in todas:
        if fica.any():
            inteira = fica.all()
            out[k] = _uma_por_data(np.asarray(dia if inteira else dia[fica]), np.asarray(valor if inteira else valor[fica], float))
    return out


# ------------------------------------------------------------------------------------------------ triagem
def _por_ano(dados, chaves, precipitacao):
    """{ano: (índices, matriz)} em décimos. Na precipitação, um byte por dia, com teto de 12 mm só na triagem: o teto não afasta dois
    valores, e nenhum par idêntico se perde."""
    tipo, baixo, alto = (np.int8, -100, 120) if precipitacao else (np.int16, -32000, 32000)
    sem = np.iinfo(tipo).min
    linhas = {}
    for i, k in enumerate(chaves):
        dias, v = dados[k]
        ano, doy = _anos_e_dia(dias)
        x = np.clip(np.rint(v * 10), baixo, alto).astype(tipo)
        cortes = np.flatnonzero(np.diff(ano)) + 1                                   # dias em ordem: um trecho por ano
        for ini, fim in zip(np.r_[0, cortes], np.r_[cortes, len(ano)]):
            linhas.setdefault(int(ano[ini]), []).append((i, doy[ini:fim], x[ini:fim]))
    out = {}
    for a, ls in linhas.items():
        mat = np.full((len(ls), 366), sem, tipo)
        for r, (_i, doy, x) in enumerate(ls):
            mat[r, doy] = x
        out[a] = (np.array([l[0] for l in ls], np.int64), mat)
    return out


def _triagem(tarefa):
    """Pares (i, j), i < j, das linhas desta tarefa que podem ser cópia: na série toda ou em algum ano."""
    linhas, n, folga, n_min, frac, minimos = tarefa
    comum, igual = np.zeros((len(linhas), n), np.int32), np.zeros((len(linhas), n), np.int32)
    pares = set()
    for ano, (idx, mat) in _ANOS.items():
        minimo = _no_ano(minimos, ano)
        for r, (i, p) in enumerate(zip(linhas.tolist(), np.searchsorted(idx, linhas).tolist())):
            if p + 1 >= len(idx) or idx[p] != i:
                continue
            a = mat[p]
            sem = np.iinfo(mat.dtype).min
            cols = np.flatnonzero(a != sem)
            resto = mat[p + 1:][:, cols]
            tem = resto != sem
            iguais = tem & (np.abs(resto - a[cols]) <= folga)                        # fora de `tem`, a conta não é usada
            c, e = np.count_nonzero(tem, axis=1), np.count_nonzero(iguais, axis=1)
            j = idx[p + 1:]
            comum[r, j] += c
            igual[r, j] += e
            pares.update((i, x) for x in j[(c >= minimo) & (e >= frac * c - 1e-9)].tolist())
    r, j = np.nonzero((comum >= n_min) & (igual >= frac * comum - 1e-9))
    pares.update(zip(linhas[r].tolist(), j.tolist()))
    return pares


def _candidatos(dados, chaves, folga, n_min, frac, minimos, processos, precipitacao):
    global _ANOS
    n = len(chaves)
    partes = min(n, max(processos * 8, math.ceil(n / 200)))
    tarefas = [(np.arange(p, n, partes, dtype=np.int64), n, folga, n_min, frac, minimos) for p in range(partes)]
    _ANOS = _por_ano(dados, chaves, precipitacao)
    try:
        if processos > 1:
            with ProcessPoolExecutor(processos, mp_context=multiprocessing.get_context('fork')) as p:
                saidas = list(p.map(_triagem, tarefas))
        else:
            saidas = [_triagem(t) for t in tarefas]
    finally:
        _ANOS = None
    return sorted(set().union(*saidas))


# ------------------------------------------------------------------------------------------------ o teste exato e quem fica
def _teste(a, b, tol, folga, precipitacao, n_min, frac, minimos):
    """a, b: (dias, valores). None, ou {'anos' ([] = a série toda), 'dias' copiados, 'frac', 'frac_com'}."""
    dias, ia, ib = np.intersect1d(a[0], b[0], assume_unique=True, return_indices=True)
    if not len(dias):
        return None
    x, y = a[1][ia], b[1][ib]
    igual = np.abs(x - y) <= tol + folga
    com = (x > COM_PRECIPITACAO_MM) | (y > COM_PRECIPITACAO_MM) if precipitacao else None

    def passa(m, minimo):
        n = int(m.sum())
        if n < minimo or igual[m].sum() < frac * n - 1e-9:
            return False
        if not precipitacao:
            return True
        nc = int((com & m).sum())
        return nc > 0 and igual[com & m].sum() >= FRACAO_COM_PRECIPITACAO * nc - 1e-9

    m, anos = np.ones(len(dias), bool), []
    if not passa(m, n_min):
        ano = _anos_e_dia(dias)[0]
        anos = [int(k) for k in np.unique(ano) if passa(ano == k, _no_ano(minimos, int(k)))]
        if not anos:
            return None
        m = np.isin(ano, anos)
    return {'anos': anos, 'dias': dias[m], 'frac': float(igual[m].mean()),
            'frac_com': float(igual[com & m].mean()) if precipitacao and (com & m).any() else None}


def preferida(a, b, var, n_dias, cad, regras):
    """Item (3): (a série que fica, a regra). As regras em vigor para o par; sem regra, mais dias com dado e, no empate, menor código."""
    rd = regras['duplicatas']
    inmet, ana = set(rd['redes_do_INMET']), set(rd['redes_da_ANA'])
    ghcn, copias_p = set(rd['redes_do_GHCN']), set(rd.get('redes_de_cópia_na_precipitação') or [])

    def mais_dias(regra):
        if n_dias[a] != n_dias[b]:
            return (a if n_dias[a] > n_dias[b] else b), regra
        return min((a, b), key=lambda k: (REF._ordem_codigo(k), REF._ordem_saida(k))), regra

    if a[0] == b[0]:
        return mais_dias('DF-1: mais dias; no empate, menor código')
    escolha3 = {frozenset([tuple(x), tuple(y)]): tuple(x) for x, y in rd['pares_da_escolha_3']}
    if frozenset([a, b]) in escolha3:
        return escolha3[frozenset([a, b])], 'escolha 3: fica o INMET'
    for x, y in ((a, b), (b, a)):
        if x[0] in inmet and y[0] in ana and rd['texto_da_operadora_INMET'] in str(cad[y].get('operadora') or ''):
            return x, '§2: ANA com operadora INMET, fica a do INMET'
    for x, y in ((a, b), (b, a)):
        if var != REF.PRECIPITACAO and x[0] in inmet and y[0] in ghcn:
            return x, 'DA5-1: fica a da rede que opera (INMET)'
        if var == REF.PRECIPITACAO and x[0] in inmet | ana and y[0] in copias_p:
            return x, '(1-1): fica a da rede de origem'
    return mais_dias('sem regra para o par: mais dias; no empate, menor código')


def _km(ponto, pontos, raio):
    la, lo = np.radians(ponto[0]), np.radians(ponto[1])
    las, los = np.radians(pontos[:, 0]), np.radians(pontos[:, 1])
    h = np.sin((las - la) / 2) ** 2 + np.cos(la) * np.cos(las) * np.sin((los - lo) / 2) ** 2
    return 2 * raio * np.arcsin(np.sqrt(np.clip(h, 0, 1)))


def _desvios(dias, v):
    mes = _datas(dias).astype('datetime64[M]').astype(np.int64)
    _u, qual = np.unique(mes, return_inverse=True)
    return v - (np.bincount(qual, weights=v) / np.bincount(qual))[qual]


def _correlacao(alvo, par, copiados, var, dados, vizinhaveis, onde, pos, n_min, n_copiados, raio):
    """Média do r de `alvo`, nos dias copiados, com as VIZINHAS estações da grade mais próximas dele, fora o par; None se nenhuma servir.
    Serve a vizinha com `n_min` dias ou mais em comum com a série toda de `alvo` e `n_copiados` ou mais nos dias copiados."""
    dias, ia, _ = np.intersect1d(dados[alvo][0], copiados, assume_unique=True, return_indices=True)
    meus = dados[alvo][1][ia]
    rs = []
    for i in np.argsort(_km(pos[alvo], onde, raio), kind='stable').tolist():
        k = vizinhaveis[i]
        if k in par:
            continue
        if len(np.intersect1d(dados[alvo][0], dados[k][0], assume_unique=True)) < n_min:
            continue
        com, x_, y_ = np.intersect1d(dias, dados[k][0], assume_unique=True, return_indices=True)
        if len(com) < n_copiados:
            continue
        x, y = meus[x_], dados[k][1][y_]
        if var != REF.PRECIPITACAO:
            x, y = _desvios(com, x), _desvios(com, y)
        if np.ptp(x) == 0 or np.ptp(y) == 0:
            continue
        rs.append(float(np.corrcoef(x, y)[0, 1]))
        if len(rs) == VIZINHAS:
            break
    return float(np.mean(rs)) if rs else None


# ------------------------------------------------------------------------------------------------ a etapa
def copias(series, vento, cadastro, fichas, regras, grade, camada=None, processos=1):
    """series e vento no formato do compacto_d39; grade: {(rede, estação)} que entram na grade nesta rodada (as vizinhas do item 4);
    camada: {(rede, estação): 'A', 'B' ou 'C'}, só no teste das camadas (DC-1). Devolve {'retirar': {(rede, estação, variável): None (a série
    toda) ou os dias}, 'pares', 'séries_retiradas', 'entre_camadas', 'graus_inteiros', 'triados'}."""
    rd, raio = regras['duplicatas'], regras['raio_da_terra_km']
    km_min, n_min, frac = rd['distância_máxima_km'], rd['dias_em_comum_mínimo'], rd['fração_de_idênticos_mínima']
    folga, minimos = rd['folga_de_arredondamento'], regras['tamanho_mínimo']['dias_mínimos_no_ano']
    cad = {(str(e['rede']), str(e['estação'])): e for e in REF._linhas(cadastro)}
    ficha = {(str(f['rede']), str(f['variável'])): (f.get('unidade'), f.get('passo')) for f in REF._linhas(fichas)}
    pos = {k: (float(e['latitude']), float(e['longitude'])) for k, e in cad.items()}
    camada = {(r, str(e)): m for (r, e), m in (camada or {}).items()}
    out = {'retirar': {}, 'pares': [], 'séries_retiradas': [], 'entre_camadas': {'pares': 0, 'mudados': 0, 'casos': []}, 'triados': 0,
           'graus_inteiros': sorted((k for k, (la, lo) in pos.items() if la.is_integer() and lo.is_integer()), key=REF._ordem_saida)}
    marcado = {}

    variaveis = {k[2] for k in series} - {REF.VENTO} | ({REF.VENTO} if vento else set())
    for var in sorted(variaveis):
        dados = preparar(series, vento, cadastro, regras, var)
        chaves = sorted(dados, key=REF._ordem_saida)
        if len(chaves) < 2:
            continue
        if var == REF.VENTO:                          # item (3), DF-1: os dias do diário (velocidade a 2 m), como nas duplicatas
            n_dias = {}
            for k in chaves:
                x = series.get((k[0], k[1], var))
                n_dias[k] = 0 if x is None else len(np.unique(x.dia[_com_dado(k[0], var, x, regras)]))
        else:
            n_dias = {k: len(dados[k][0]) for k in chaves}
        if var == REF.RADIACAO:                                                   # TR-1: metade do maior passo das duas
            passos = {}
            for k in chaves:
                unidade, passo = ficha.get((k[0], var), (None, None))
                if REF._vazio(passo):
                    passos[k] = REF._menor_intervalo(dados[k][1].tolist())
                else:
                    if unidade not in rd['fator_para_MJ_m2_d']:
                        raise ValueError(f'TR-1: unidade {unidade!r} da ficha de {k[0]} sem fator para MJ m-2 d-1 no regras')
                    passos[k] = float(passo) * rd['fator_para_MJ_m2_d'][unidade]

            def tolerancia(a, b):
                ps = [p for p in (passos[a], passos[b]) if p is not None]
                return 0.5 * max(ps) if ps else None
            maior = 0.5 * max((p for p in passos.values() if p is not None), default=0.0)
        else:
            maior = float(rd['tolerância_de_idêntico'][var])

            def tolerancia(a, b, _t=maior):
                return _t
        folga_int = int(math.floor(10 * (maior + folga))) + 1
        triados = _candidatos(dados, chaves, folga_int, n_min, frac, minimos, processos, var == REF.PRECIPITACAO)
        out['triados'] += len(triados)
        fila = sorted((d, i, j) for d, i, j in ((REF._haversine(*pos[chaves[i]], *pos[chaves[j]], raio), i, j) for i, j in triados)
                      if d > km_min)
        vizinhaveis = [k for k in chaves if k in grade]
        onde = np.array([pos[k] for k in vizinhaveis], float).reshape(-1, 2)
        atual = dict(dados)

        for d, i, j in fila:
            a, b = chaves[i], chaves[j]
            if a not in atual or b not in atual:
                continue
            tol = tolerancia(a, b)
            if tol is None:
                continue
            t = _teste(atual[a], atual[b], tol, folga, var == REF.PRECIPITACAO, n_min, frac, minimos)
            if t is None:
                continue
            fica, regra = preferida(a, b, var, n_dias, cad, regras)
            r = {a: None, b: None}
            if d > KM_DA_CORRELACAO and len(vizinhaveis):
                n_copiados = (n_min if not t['anos'] else
                              _no_ano(minimos, t['anos'][0]) if len(t['anos']) == 1 else minimos[365])
                r = {k: _correlacao(k, (a, b), t['dias'], var, dados, vizinhaveis, onde, pos, n_min, n_copiados, raio) for k in (a, b)}
                if r[a] is not None and r[b] is not None and r[a] != r[b]:
                    fica, regra = (a if r[a] > r[b] else b), 'correlação com as 5 vizinhas da grade'
            ca, cb = camada.get(a), camada.get(b)
            da_a = a if ca == 'A' and cb in ('B', 'C') else b if cb == 'A' and ca in ('B', 'C') else None
            if da_a is not None:                                                  # DC-1
                out['entre_camadas']['pares'] += 1
                out['entre_camadas']['mudados'] += da_a != fica
                out['entre_camadas']['casos'].append({'variável': var, 'fica': REF._rot(da_a), 'sai': REF._rot(b if da_a == a else a),
                                                      'mudou': da_a != fica})
                fica, regra = da_a, 'DC-1: no teste das camadas, fica a série da camada A'
            sai = b if fica == a else a
            chave = (sai[0], sai[1], var)
            marcado[chave] = REF._rot(fica)
            if not t['anos']:
                atual.pop(sai)
                out['retirar'][chave] = None
            else:
                dias, v = atual[sai]
                resta = ~np.isin(dias, t['dias'])
                antes = out['retirar'].get(chave)
                if resta.any():
                    atual[sai] = (dias[resta], v[resta])
                    out['retirar'][chave] = t['dias'] if antes is None else np.union1d(antes, t['dias'])
                else:
                    atual.pop(sai)
                    out['retirar'][chave] = None
            out['pares'].append({'variável': var, 'fonte_a': a[0], 'codigo_a': a[1], 'fonte_b': b[0], 'codigo_b': b[1], 'dist_km': d,
                                 'escopo': 'série' if not t['anos'] else 'anos: ' + ', '.join(map(str, t['anos'])),
                                 'dias_copiados': len(t['dias']), 'frac_identicos': t['frac'], 'frac_com_precipitação': t['frac_com'],
                                 'fica': REF._rot(fica), 'sai': REF._rot(sai), 'regra': regra,
                                 'r_fica': r[fica], 'r_sai': r[sai]})

        for k in chaves:                                                          # a tabela das retiradas, no formato da SR-1
            chave = (k[0], k[1], var)
            if chave not in out['retirar']:
                continue
            tirados = dados[k][0] if out['retirar'][chave] is None else out['retirar'][chave]
            out['séries_retiradas'].append({'estação': k[1], 'rede': k[0], 'variável': var,
                                            'data_inicial': date.fromordinal(int(tirados.min())),
                                            'data_final': date.fromordinal(int(tirados.max())), 'dias': len(tirados), 'teste': 'cópias',
                                            'ação': 'reprovado', 'código': 'cópia', 'marcado_por': marcado[chave]})
    return out


def retirar(series, vento, o_que):
    """(series, vento) sem o que as cópias tiram (o 'retirar' de copias()); a entrada não muda."""
    series, vento = dict(series), dict(vento)
    for (rede, est, var), dias in o_que.items():
        alvos = [(series, (rede, est, var))] + ([(vento, (rede, est))] if var == REF.VENTO else [])
        for tabela, k in alvos:
            s = tabela.get(k)
            if s is None:
                continue
            fica = np.zeros(len(s.dia), bool) if dias is None else ~np.isin(s.dia, dias)
            if fica.any():
                tabela[k] = type(s)(*(x[fica] for x in s))
            else:
                del tabela[k]
    return series, vento
