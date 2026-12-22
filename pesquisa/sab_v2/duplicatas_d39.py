"""Etapa das duplicatas das estações da grade própria do SAB (D39 §2b.2 item 2, emenda 3).

[20/12/2026] Código escrito pelo "pode" do responsável de 20/12/2026 11:14:12 UTC ("Escrever e rodar", em resposta ao
texto pronto recomendado do passo 3): escrever este módulo a partir da função vazia do HEAD (SHA-256 0c234d57…cd6e7),
sem usar o código sem commit de 19/12 (72090054…), pelos itens 2 e 3 da Emenda 3 do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md
(l.400-442), pela IT-1 e pela TD-1 (l.547-553), e rodar só o teste pesquisa/sab_v2/teste_duplicatas_d39.py de SHA-256
890a238b…732a (nota datada, l.691-697), sem fila e sem Earth Engine. O commit pede "pode" próprio.

[17/12/2026] Interface (MF-1 em (Q20) do pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md, l.581; escolha do
responsável na l.585, "As 11 recomendadas": MF-1, DE-1, CE-1, FI-1, VM-1, SR-1, PM-1, OD-2, CN-1, TD-1 e RT-1), depois
da LD-1 em (Q19) (l.568 e l.573: as duplicatas, dentro da mesma fonte e entre fontes, em todas as variáveis, numa etapa
própria do §2b.2, antes de qc()). O teste foi escrito ANTES deste código e é o oráculo (TD-1, l.634).

Regras seguidas (PROTOCOLO_D39, Emenda 3, item 2 e item 3; linhas do protocolo):
  - LD-1 (l.401): etapa própria, antes de qc(); devolve as séries a retirar, quem chama as tira do diário.
  - §1 (l.404-409): dias em comum na mesma data nominal, defasagem 0; ≥ 365 dias em comum (abaixo, INCONCLUSIVO);
    r de Pearson; idênticos = |diferença| ≤ tolerância em ≥ 99% dos dias em comum; a ≤ 1 km: inconclusivo, duplicata
    por idênticos, duplicata por r ≥ 0,99, ou não duplicata ("co-localizado, instrumentos diferentes"); haversine,
    raio de 6.371,0 km; r em ±1 dia só como informação.
  - 2B e tolerâncias (l.410-416): o r ≥ 0,99 decide só na precipitação; tolerância por variável (`regras`); pares
    co-localizados numa coluna própria; faixas de 5 e 10 km só informativas (1A); 3A: código OMM e ICAO só acham
    candidatos, e o par ligado só pelo código a mais de 1 km vira VERIFICAR_COORDENADA; 4A: dia horário só com ≥ 22 h.
  - DA2-1, DA3-1, DA6-1 (l.417-421): par por variável; dia com dado por variável (≥ 22 horas nas horárias); na
    velocidade do vento, "idêntico" compara a velocidade medida (`vento_medido`, VM-1), antes da conversão para 2 m.
    DA4-1 (tamanho mínimo) é de outra etapa e não muda o par.
  - TR-1 (l.422): radiação solar em MJ m⁻² d⁻¹; tolerância = metade do maior dos dois passos da ficha (levados a MJ
    pelo fator do `regras`); sem passo, o menor intervalo positivo entre valores distintos da estação.
  - DF-1 e OC-1 (l.424-426): as mesmas regras dentro da mesma fonte; fica a série com mais dias com dado (no diário da
    etapa, sem QC); no empate, o menor código, comparado como texto, byte a byte, em UTF-8.
  - MF-1 a CN-1 (l.428-437): interface, colunas das três tabelas, "idêntico" = |diferença| ≤ tolerância + 10⁻⁶;
    o `regras` é o mesmo da IT-1; a etapa não sorteia. OD-2: par duplicado sem regra de fonte original sai com
    fonte_original "A_DECIDIR" e nenhuma série sai; a função devolve as tabelas (quem a chama para a rodada).
  - Item 3, fonte original (l.438-442): INMET × ANA com operadora INMET na ANA, fica a do INMET; ANA convencional ×
    telemétrica, duplicata = "a decidir"; escolha 3 (3 pares do `regras`, fica o INMET); DA5-1: nas variáveis do ar,
    INMET × GHCN-Daily ou GHCNh, fica a do INMET; qualquer outro caso, "A_DECIDIR" (OD-2).
  - [22/12/2026, item (24) do "pode" de 10:13:33 UTC] regra (1-1) (emenda de 22/12/2026, item 1): na precipitação, INMET
    ou ANA (convencional ou não) × GHCN-Daily, fica a da rede de origem (INMET ou ANA) e sai a do GHCN-Daily. A rede da
    cópia vem de regras['duplicatas']['redes_de_cópia_na_precipitação']; sem a chave, o par sai "A_DECIDIR", como antes.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ "mesma fonte" (DF-1) = mesma rede, como no cabeçalho do teste (l.71); por isso INMET convencional × INMET automática
    é entre fontes e, duplicado, sai "A_DECIDIR" (o ⚠ da (Q20), l.624; em 11/12 foi assim, 03_pares.py l.9).
  ⚠ "participantes" de uma variável: as séries dela no diário; na velocidade do vento, também as estações que só têm
    linha no `vento_medido` (VM-1: "a estação sem altura ... ainda tem o par decidido"). A série que sai é sempre a do
    diário; sem série no diário, nada sai daquele lado (VT-2 e VT-3 do teste).
  ⚠ contagens (CN-1): uma linha por (rede, variável) de cada participante; duplicatas, inconclusivas e co-localizadas
    contam pares em que a rede está (o par na mesma rede conta 1); novas = séries do diário da rede sem par na
    variável; faixas = séries do diário da rede com outro participante da mesma variável, do INMET ou da ANA, a
    ≤ 5 km e a ≤ 10 km (acumuladas: a ≤ 10 km inclui a ≤ 5 km); pares_A_DECIDIR = pares "A_DECIDIR" em que a rede está.
  ⚠ ANA convencional na precipitação: dia com dado = valor ≥ 0 com qualquer status (§1 item 6); nas outras redes, a
    linha presente com valor (e ≥ 22 horas nas horárias).
  ⚠ altura do anemômetro (VM-1): o último valor não vazio do `vento_medido` da estação, por data; vazio se não houver.
  ⚠ "fora do Brasil" (§1 item 9) não é desta função (o cadastro não traz a máscara); fica com quem monta o cadastro.
  ⚠ uma série retirada por dois pares aparece uma vez só nas séries retiradas (a primeira série que fica, na ordem
    dos pares); não está na lista da TD-1.
  ⚠ estação sem linha no cadastro não entra em par (sem coordenada, sem distância).
  ⚠ TR-1 com um passo só (o outro lado sem passo na ficha e sem dois valores distintos) usa esse; sem passo nas
    duas, o par sai INCONCLUSIVO.
  ⚠ ANA convencional × telemétrica duplicada por idênticos com r < 0,99 também sai "A_DECIDIR" (o §2 só fala de
    r ≥ 0,99; a leitura mais conservadora).
  ⚠ a série que fica num par pode sair noutro; a outra série do primeiro par continua saindo marcada por ela.
  ⚠ o par VERIFICAR_COORDENADA (3A) não entra nas contagens nem tira a estação das novas.
  ⚠ na velocidade do vento, a DF-1 conta os dias do diário (velocidade do vento a 2 m), e o par sem velocidade
    medida sai com 0 dias em comum (INCONCLUSIVO).
  ⚠ a "metade" da TR-1 e o ±1 dia do §1 item 10 ficam no código como definição da regra, porque o `regras` do
    teste não tem chave para eles.

SEM Earth Engine, sem rede, sem gravar nada. Só a biblioteca padrão do Python. A função não muda a entrada.
"""
import math
from datetime import timedelta

PRECIPITACAO = 'precipitação'
RADIACAO = 'radiação solar'
VENTO = 'velocidade do vento a 2 m'
COLOCALIZADO = 'co-localizado, instrumentos diferentes'
A_DECIDIR = 'A_DECIDIR'
DUPLICATAS = ('DUPLICATA_IDENTICOS', 'DUPLICATA_R')

# PM-1 (l.434; (Q20) l.617): as 16 colunas do PAREAMENTOS.csv de 11/12 e mais sete (as duas da fração de idênticos em
# ±1 dia não têm nome na PM-1; ⚠ nome escolhido aqui, no molde das colunas r_info).
COLUNAS_PM = ['fonte_a', 'codigo_a', 'fonte_b', 'codigo_b', 'operadora_b', 'dist_km', 'dias_comuns', 'r',
              'frac_identicos', 'r_info_A(t+1)xB(t)', 'r_info_A(t)xB(t+1)', 'decisao', 'fonte_original', 'observacao',
              'reprovada_por_este_par', 'regra_original',
              'variavel', 'tolerancia', 'mesma_fonte', 'frac_identicos_A(t+1)xB(t)', 'frac_identicos_A(t)xB(t+1)',
              'altura_a', 'altura_b']


def _rot(chave):
    """'<rede>:<código>' de uma chave (rede, código) (SR-1 e PM-1)."""
    return f'{chave[0]}:{chave[1]}'


def _ordem_codigo(chave):
    """OC-1 (l.426): código como no arquivo, comparado como texto, byte a byte, em UTF-8."""
    return str(chave[1]).encode('utf-8')


def _ordem_saida(chave):
    """Só a ordem das linhas na saída: rede e código em UTF-8."""
    return (str(chave[0]).encode('utf-8'), str(chave[1]).encode('utf-8'))


def _vazio(v):
    """Ausente: None, float NaN e [21/12/2026] o texto '' ou 'nan' (CSV lido como texto ou .astype(str)), sem diferença
    de maiúsculas e de espaços nas pontas (risco do \"nan\", etapa 5 da varredura de 21/12/2026)."""
    if v is None:
        return True
    if isinstance(v, float):
        return math.isnan(v)
    return isinstance(v, str) and v.strip().lower() in ('', 'nan')


def _haversine(lat1, lon1, lat2, lon2, raio):
    """§1 item 8 (l.408): distância haversine, raio do `regras`."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * raio * math.asin(min(1.0, math.sqrt(h)))


def _pearson(xs, ys):
    """§1 item 3: r de Pearson (None se n < 2 ou variância nula)."""
    n = len(xs)
    if n < 2:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0:
        return None
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sxx * syy)


def _comuns(sa, sb, desloc=0):
    """§1 item 1: valores nos dias em comum. desloc 0 = mesma data nominal; desloc ±1 = A no dia t + desloc e B no
    dia t (só informação, §1 item 10 e DA3-1)."""
    if desloc == 0:
        ds = sorted(set(sa) & set(sb))
        return [sa[d] for d in ds], [sb[d] for d in ds]
    xs, ys = [], []
    for d in sorted(sb):
        da = d + timedelta(days=desloc)
        if da in sa:
            xs.append(sa[da])
            ys.append(sb[d])
    return xs, ys


def _frac_identicos(xs, ys, tol, folga):
    """§1 item 4 e (Q20) l.578: fração de dias com |diferença| ≤ tolerância + folga."""
    if not xs or tol is None:
        return None
    return sum(1 for x, y in zip(xs, ys) if abs(x - y) <= tol + folga) / len(xs)


def _menor_intervalo(valores):
    """TR-1 (l.422): o menor intervalo positivo entre valores distintos da estação (None se não houver dois)."""
    vs = sorted(set(valores))
    difs = [b - a for a, b in zip(vs, vs[1:]) if b - a > 0]
    return min(difs) if difs else None


def _linhas(tab):
    if hasattr(tab, 'to_dict'):
        return tab.to_dict('records')
    return list(tab)


def duplicatas(diario, cadastro, fichas, vento_medido, regras):
    """Etapa das duplicatas da emenda 3 do D39 ((Q20), RASCUNHO_EMENDA3_D39.md l.577-650; PROTOCOLO_D39 l.400-442).

    Entrada ((Q20) (b) e "Comum às opções", l.578):
      diario       -- DE-1: tabela longa (estação, rede, data, variável, valor, status_ana, horas_com_dado), na data
                      nominal do arquivo, antes da janela do dia e sem o deslocamento do (P10).
      cadastro     -- CE-1: o cadastro da IT-1 mais operadora, código_OMM e código_ICAO.
      fichas       -- FI-1: (rede, variável, unidade, passo); o passo só se usa na radiação solar (TR-1).
      vento_medido -- VM-1: (estação, rede, data, velocidade_medida em m/s antes da eq. 47, altura_m).
      regras       -- o `regras` da IT-1: chaves 'duplicatas', 'raio_da_terra_km' e 'horas_mínimas_do_dia'.

    Saída ((Q20) (c)): {'séries_retiradas': [...], 'pareamento': [...], 'contagens': [...]}, cada tabela uma lista de
    dicionários (colunas: ver o cabeçalho do pesquisa/sab_v2/teste_duplicatas_d39.py).
    """
    rd = regras['duplicatas']
    raio = regras['raio_da_terra_km']
    horas_min = regras['horas_mínimas_do_dia']
    dist_max = rd['distância_máxima_km']
    n_min = rd['dias_em_comum_mínimo']
    frac_min = rd['fração_de_idênticos_mínima']
    r_min = rd['r_mínimo_só_precipitação']
    tol_var = rd['tolerância_de_idêntico']
    folga = rd['folga_de_arredondamento']
    txt_inmet = rd['texto_da_operadora_INMET']
    redes_inmet = set(rd['redes_do_INMET'])
    redes_ana = list(rd['redes_da_ANA'])            # [convencional, telemétrica], nessa ordem (⚠ leitura do `regras`)
    redes_ghcn = set(rd['redes_do_GHCN'])
    copias_p = set(rd.get('redes_de_cópia_na_precipitação') or [])                    # [22/12/2026] regra (1-1)
    faixas = sorted(rd['faixas_informativas_km'])
    fator_mj = rd['fator_para_MJ_m2_d']
    escolha3 = {frozenset([tuple(a), tuple(b)]): tuple(a) for a, b in rd['pares_da_escolha_3']}

    # ---- cadastro por (rede, estação)
    cad = {}
    for e in _linhas(cadastro):
        cad[(str(e['rede']), str(e['estação']))] = e

    # ---- diário: datas de cada série (para a SR-1) e os dias com dado (§1 item 6; DA3-1; MH-1)
    datas_serie, series = {}, {}
    for lin in _linhas(diario):
        k = (str(lin['rede']), str(lin['estação']), str(lin['variável']))
        datas_serie.setdefault(k, []).append(lin['data'])
        v = lin['valor']
        if _vazio(v):
            continue
        h = lin.get('horas_com_dado')
        if not _vazio(h) and h < horas_min:                                       # [21/12/2026] _vazio
            continue
        if k[2] == PRECIPITACAO and k[0] == redes_ana[0] and float(v) < 0:
            continue                                  # ANA convencional: valor ≥ 0 com qualquer status (§1 item 6)
        series.setdefault(k, {})[lin['data']] = float(v)

    # ---- velocidade medida (VM-1, DA6-1) e altura do anemômetro por (rede, estação)
    medida, alturas = {}, {}
    for lin in sorted(_linhas(vento_medido), key=lambda x: x['data']):
        k = (str(lin['rede']), str(lin['estação']))
        v = lin.get('velocidade_medida')
        if not _vazio(v):
            medida.setdefault(k, {})[lin['data']] = float(v)
        if not _vazio(lin.get('altura_m')):
            alturas[k] = float(lin['altura_m'])

    # ---- fichas (FI-1, TR-1)
    ficha = {(str(f['rede']), str(f['variável'])): (f.get('unidade'), f.get('passo')) for f in _linhas(fichas)}

    def tem_serie(e, var):
        return (e[0], e[1], var) in datas_serie

    def dias_com_dado(e, var):
        return len(series.get((e[0], e[1], var), {}))

    def valores(e, var):
        return medida.get(e, {}) if var == VENTO else series.get((e[0], e[1], var), {})

    def passo_mj(e, var):
        unidade, passo = ficha.get((e[0], var), (None, None))
        if not _vazio(passo):                                                       # [21/12/2026] _vazio
            if unidade not in fator_mj:
                raise ValueError(f'TR-1: unidade {unidade!r} da ficha de {e[0]} sem fator para MJ m-2 d-1 no regras')
            return float(passo) * fator_mj[unidade]
        return _menor_intervalo(series.get((e[0], e[1], var), {}).values())

    def tolerancia(a, b, var):
        if var == RADIACAO:                           # TR-1
            ps = [p for p in (passo_mj(a, var), passo_mj(b, var)) if p is not None]
            return 0.5 * max(ps) if ps else None
        return float(tol_var[var])                    # ESP l.37 (provisórias)

    def fonte_original(a, b, var):
        """Item 3 (l.438-442) e DF-1/OC-1 (l.424-426): (série que fica, ou None para A_DECIDIR; regra aplicada)."""
        if a[0] == b[0]:                                                   # DF-1 (mesma fonte = mesma rede ⚠)
            da, db = dias_com_dado(a, var), dias_com_dado(b, var)
            if da != db:
                return (a if da > db else b), 'DF-1: fica a série com mais dias com dado'
            return min((a, b), key=_ordem_codigo), 'DF-1 e OC-1: empate de dias, fica o menor código'
        par = frozenset([a, b])
        if par in escolha3:
            return escolha3[par], 'escolha 3 (E3 l.45): fica o INMET'
        for x, y in ((a, b), (b, a)):
            if x[0] in redes_inmet and y[0] in redes_ana and txt_inmet in str(cad[y].get('operadora') or ''):
                return x, '§2: ANA com operadora INMET, fica a do INMET'
        if {a[0], b[0]} == set(redes_ana):
            return None, '§2: ANA convencional × telemétrica duplicada, original a decidir'
        if var != PRECIPITACAO:
            for x, y in ((a, b), (b, a)):
                if x[0] in redes_inmet and y[0] in redes_ghcn:
                    return x, 'DA5-1: nas variáveis do ar, fica a da rede que opera (INMET)'
        else:                                                              # [22/12/2026] regra (1-1)
            for x, y in ((a, b), (b, a)):
                if (x[0] in redes_inmet or x[0] in redes_ana) and y[0] in copias_p:
                    return x, '(1-1), emenda de 22/12/2026: na precipitação, fica a da rede de origem'
        return None, 'qualquer outro caso: a decidir pelo responsável (OD-2)'

    # ---- participantes por variável (⚠ leitura: no vento, também quem só está no vento_medido)
    variaveis = sorted({k[2] for k in datas_serie} | ({VENTO} if medida else set()))
    participantes = {}
    for var in variaveis:
        ps = {(k[0], k[1]) for k in datas_serie if k[2] == var}
        if var == VENTO:
            ps |= set(medida)
        participantes[var] = sorted((p for p in ps if p in cad), key=_ordem_saida)

    def dist(a, b):
        ca, cb = cad[a], cad[b]
        return _haversine(float(ca['latitude']), float(ca['longitude']),
                          float(cb['latitude']), float(cb['longitude']), raio)

    def mesmo_codigo(a, b):
        """3A (ESP l.35): código OMM ou ICAO igual e não vazio nas duas."""
        for c in ('código_OMM', 'código_ICAO'):
            x, y = cad[a].get(c), cad[b].get(c)                                     # [21/12/2026] _vazio
            if not _vazio(x) and not _vazio(y) and str(x).strip() == str(y).strip():
                return True
        return False

    pareamento, retiradas, ja_retiradas, em_par = [], [], set(), {}
    for var in variaveis:
        ps = participantes[var]
        em_par[var] = set()
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                a, b = ps[i], ps[j]
                d = dist(a, b)
                perto = d <= dist_max
                if not perto and not mesmo_codigo(a, b):
                    continue
                tol = tolerancia(a, b, var)
                lin = {c: None for c in COLUNAS_PM}
                lin.update({'fonte_a': a[0], 'codigo_a': a[1], 'fonte_b': b[0], 'codigo_b': b[1],
                            'operadora_b': cad[b].get('operadora', ''), 'dist_km': d, 'variavel': var,
                            'tolerancia': tol, 'mesma_fonte': a[0] == b[0], 'observacao': '', 'fonte_original': '',
                            'reprovada_por_este_par': '', 'regra_original': ''})
                if var == VENTO:                                           # VM-1: altura só como informação
                    lin['altura_a'], lin['altura_b'] = alturas.get(a), alturas.get(b)
                if not perto:                                              # 3A: ligado só pelo código
                    lin['decisao'] = 'VERIFICAR_COORDENADA'
                    lin['observacao'] = '3A: ligado só pelo código OMM ou ICAO, a mais de 1 km'
                    pareamento.append(lin)
                    continue
                em_par[var] |= {a, b}
                sa, sb = valores(a, var), valores(b, var)
                xs, ys = _comuns(sa, sb)
                n, r, frac = len(xs), _pearson(xs, ys), _frac_identicos(xs, ys, tol, folga)
                lin.update({'dias_comuns': n, 'r': r, 'frac_identicos': frac})
                for desloc, suf in ((1, 'A(t+1)xB(t)'), (-1, 'A(t)xB(t+1)')):    # só informação
                    x1, y1 = _comuns(sa, sb, desloc)
                    lin[f'r_info_{suf}'] = _pearson(x1, y1)
                    lin[f'frac_identicos_{suf}'] = _frac_identicos(x1, y1, tol, folga)
                if n < n_min:                                              # §1 itens 2 e 5
                    lin['decisao'] = 'INCONCLUSIVO'
                elif frac is None:                                         # TR-1 sem passo nas duas
                    lin['decisao'] = 'INCONCLUSIVO'
                    lin['observacao'] = 'TR-1: sem passo para a tolerância'
                elif frac >= frac_min:
                    lin['decisao'] = 'DUPLICATA_IDENTICOS'
                elif var == PRECIPITACAO and r is not None and r >= r_min:  # 2B: r só na precipitação
                    lin['decisao'] = 'DUPLICATA_R'
                else:
                    lin['decisao'] = 'NAO_DUPLICATA'
                    lin['observacao'] = COLOCALIZADO
                if lin['decisao'] in DUPLICATAS:
                    fica, regra = fonte_original(a, b, var)
                    lin['regra_original'] = regra
                    if fica is None:
                        lin['fonte_original'] = A_DECIDIR                  # OD-2: nenhuma sai
                    else:
                        sai = b if fica == a else a
                        lin['fonte_original'] = _rot(fica)
                        if tem_serie(sai, var):                            # sem série no diário, nada a retirar
                            lin['reprovada_por_este_par'] = _rot(sai)
                            ks = (sai[0], sai[1], var)
                            if ks not in ja_retiradas:
                                ja_retiradas.add(ks)
                                ds = datas_serie[ks]
                                retiradas.append({'estação': sai[1], 'rede': sai[0], 'variável': var,
                                                  'data_inicial': min(ds), 'data_final': max(ds),
                                                  'teste': 'duplicatas', 'ação': 'reprovado',
                                                  'código': 'duplicata', 'marcado_por': _rot(fica)})
                pareamento.append(lin)

    # ---- contagens (CN-1, ESP l.38; 1A, ESP l.33)
    contagens = []
    redes_faixa = redes_inmet | set(redes_ana)
    for var in variaveis:
        for rede in sorted({e[0] for e in participantes[var]}, key=lambda x: x.encode('utf-8')):
            lin = {'rede': rede, 'variável': var, 'duplicatas': 0, 'inconclusivas': 0, 'co_localizadas': 0,
                   'novas': 0}
            for km in faixas:
                lin[f'faixa_{km:g}_km'] = 0
            lin['pares_A_DECIDIR'] = 0
            for p in pareamento:
                if p['variavel'] != var or rede not in (p['fonte_a'], p['fonte_b']):
                    continue
                if p['decisao'] in DUPLICATAS:
                    lin['duplicatas'] += 1
                    if p['fonte_original'] == A_DECIDIR:
                        lin['pares_A_DECIDIR'] += 1
                elif p['decisao'] == 'INCONCLUSIVO':
                    lin['inconclusivas'] += 1
                elif p['decisao'] == 'NAO_DUPLICATA':
                    lin['co_localizadas'] += 1
            for e in participantes[var]:
                if e[0] != rede or not tem_serie(e, var):
                    continue
                if e not in em_par[var]:
                    lin['novas'] += 1
                ds = [dist(e, o) for o in participantes[var] if o != e and o[0] in redes_faixa]
                for km in faixas:
                    if any(x <= km for x in ds):
                        lin[f'faixa_{km:g}_km'] += 1
            contagens.append(lin)

    return {'séries_retiradas': retiradas, 'pareamento': pareamento, 'contagens': contagens}
