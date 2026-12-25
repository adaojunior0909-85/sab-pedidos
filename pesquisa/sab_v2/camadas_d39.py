"""Teste das camadas B e C do D39: cada fonte entra na grade ou não (item (30), item (D)).

[22/12/2026] "pode" do responsável de 22/12/2026, 14:17:25 UTC: "(D) Código, só depois de (B): item (30), o teste das
camadas B e C pelas regras (2-1) e (15-1) a (15-4), com o teste sintético escrito e rodado antes."
Regras (PROTOCOLO_D39_GRADE_PROPRIA.md, l.77-78, l.125-131, emenda de 22/12 item 2 e notas datadas de 22/12/2026;
PROTOCOLO_D38_TRATAMENTOS.md §1.1):
  - fonte = rede × camada; cada uma sozinha: grade da camada A mais a fonte contra a grade só da camada A, na
    validação cruzada e na rede guardada; |viés| % é a métrica principal ([24/12/2026] nas temperaturas máxima e
    mínima do ar, |viés| em °C, com margem de 0,2 °C, e a % só como leitura: nota datada no fim do protocolo);
  - classes e margens do D38 (d38.classificar e d38.margem, sem número novo); mediana por estação de cada grade,
    mudança = mediana(A + fonte) − mediana(A), bootstrap por blocos de 2° (D37, emenda 4, como nos quadros do D38);
  - camada B entra se não piorar (melhora ou não inferior); camada C, só se melhorar com significância;
  - (15-3) estimativa do lado ruim não entra; (15-4) precisa passar nas duas validações;
  - (E1-A) as duas grades usam o método de referência da IN-2 (quem chama monta as grades, no período 1961–2025);
  - região ou clima com menos de 10 estações fica sob aviso, com o n e a validação (D38, emenda 3, itens a a c);
  - veto do Brasil em outra métrica: não entra (D38 §1.1, itens 3 e 6);
  - (15-1) veto numa região: a fonte entra no país, menos nela;
  - (E5-A, 22/12/2026, 17:03:41 UTC) veto num clima, em qualquer das duas validações: a fonte não entra nas estações
    daquele clima, em nenhuma região; região com menos de 10 estações não decide e segue o clima; clima com menos de 10
    não decide e segue o Brasil; vale igual para as juntas;
  - (E2-A) uma família de Holm por variável, de tamanho fixo (|viés| nos 11 estratos e as outras cinco métricas no
    Brasil, por fonte e validação, mais as juntas); comparação não feita entra com p = 1; as outras métricas por
    região e clima são só leitura;
  - (15-2) e (E3-A) as fontes aprovadas sozinhas são conferidas juntas; com fonte da camada C, o conjunto precisa
    melhorar no |viés| do Brasil nas duas validações; se não passar, entra só a de maior queda do |viés| no Brasil
    na validação cruzada.
  - (NS-1, 23/12/2026, decidido pela recomendação, rever) fonte sem nenhuma estação com dado na grade numa variável sai "sem estação": não
    entra, não conta como aprovada nem chama as juntas, e segue na família de Holm com p = 1.

Entrada (lista de dicionários):
  metricas: {'variável', 'validação' ('cruzada' ou 'guardada'), 'conjunto' (nome da fonte, ou 'juntas'), 'estação',
             'n_dias', 'A': {métricas}, 'A+': {métricas}} — uma linha por estação, com as duas grades nos mesmos dias
             (quem calcula as métricas garante; 'n_dias' é só registro). cascata/metricas.py dá r, KGE, NSE, MAE, RMSE
             e 'vies_pct' COM sinal: quem chama manda o módulo em '|viés| %' e, nas
             temperaturas, também em '|viés| (°C)' (negativo aqui é erro);
  estacoes: {estação: {'latitude', 'longitude', 'região', 'clima'}};
  fontes:   [{'fonte', 'camada' ('B' ou 'C'), 'variáveis': [...]}], na ordem que desempata;
  regras:   sorteios, semente, bloco_graus, casas_decimais_da_coordenada, nível_do_ic,
            soma_no_numerador_e_no_denominador_do_p, regiões, climas e tamanho_da_família {variável: n}.
Nada embutido além das métricas, das validações e da regra de classe do D38. SEM Earth Engine, sem rede, sem gravar.

Leituras declaradas (⚠, para a revisão; nenhuma muda número, margem ou classe):
  ⚠ mudança da mediana (D37/D38), e não a mediana das diferenças por estação da IH-1;
  ⚠ a variável entra no teste quando há linha dela em `metricas` (quem chama manda todas as variáveis testadas);
  ⚠ o estrato pequeno é contado por validação: não veta nela; o veto da outra validação, se ela o decide, vale;
  ⚠ um veto de região ou clima nas juntas tira dali todas as fontes do conjunto ("os vetos valem como nas fontes
    sozinhas");
  ⚠ 'entra com aviso' vem da classe do |viés| no Brasil (não inferior); aviso de outra métrica ou de outro estrato vai
    na lista 'avisos' e não muda a situação (como o d38.decisao_grupo);
  ⚠ empate na "maior queda": vale a ordem da lista `fontes`;
  ⚠ as juntas são montadas por quem chama, cada fonte só onde ela entrou sozinha (entra_na_grade);
  ⚠ veto de região ou clima em UMA das validações já vale (coerente com a (15-4));
  ⚠ as juntas exigem as duas validações e o mesmo `regras` da primeira parte (senão é erro).
"""
import copy
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d38 import N_MIN, classificar                                   # noqa: E402
from limites_d39 import _piso                                        # noqa: E402

PRINCIPAL = '|viés| %'
GRAUS = '|viés| (°C)'                                                        # [24/12/2026] código único, item 5
EM_GRAUS = ('temperatura máxima do ar', 'temperatura mínima do ar')
SO_LEITURA = 'só leitura'
OUTRAS = ['r', 'KGE', 'NSE', 'MAE', 'RMSE']
VALIDACOES = ['cruzada', 'guardada']
JUNTAS = 'juntas'
LOTE = 250


SEM_ESTACAO = 'sem estação'                                                  # [23/12/2026] NS-1
NÃO_ENTRAM = ('não entra', SEM_ESTACAO)


def principal(variavel):
    return GRAUS if variavel in EM_GRAUS else PRINCIPAL


def _estratos(regras):
    return ([('Brasil', 'Brasil')] + [('região', r) for r in regras['regiões']]
            + [('clima', c) for c in regras['climas']])


def _tamanho(n_fontes, regras):
    conjuntos = n_fontes + (1 if n_fontes >= 2 else 0)
    return conjuntos * len(VALIDACOES) * (len(_estratos(regras)) + len(OUTRAS))


def _conferir_familia(variavel, fontes, regras):
    n = len([f for f in fontes if variavel in f['variáveis']])
    esperado = _tamanho(n, regras)
    if regras['tamanho_da_família'][variavel] != esperado:
        raise ValueError(f'família de {variavel}: declarada {regras["tamanho_da_família"][variavel]}, pela conta {esperado}')


def _indexar(metricas, estacoes, conjuntos, regras):
    """{(variável, validação, conjunto): {estação: linha}}, conferindo nomes, repetição e cadastro."""
    out, vistos = {}, set()
    for x in metricas:
        var, val, conj, st = x['variável'], x['validação'], x['conjunto'], x['estação']
        if val not in VALIDACOES:
            raise ValueError(f'validação desconhecida: {val}')
        if conj not in conjuntos or var not in conjuntos[conj]:
            raise ValueError(f'conjunto ou variável fora das fontes: {conj} · {var}')
        e = estacoes[st]
        for k in ('latitude', 'longitude'):
            if e[k] is None or not math.isfinite(float(e[k])):
                raise ValueError(f'estação {st} sem {k}')
        if e['região'] not in regras['regiões'] or e['clima'] not in regras['climas']:
            raise ValueError(f'estação {st}: região ou clima desconhecido ({e["região"]}, {e["clima"]})')
        chave = (var, val, conj, st)
        if chave in vistos:
            raise ValueError(f'linha repetida: {chave}')
        vistos.add(chave)
        for grade in ('A', 'A+'):
            if var in EM_GRAUS and GRAUS not in x[grade]:
                raise ValueError(f'{chave}: falta o {GRAUS}')
            for m in {PRINCIPAL, principal(var)}:
                v = x[grade].get(m)
                if v is not None and v < 0:
                    raise ValueError(f'{chave}: {m} negativo (veio com sinal)')
        out.setdefault((var, val, conj), {})[st] = x
    return out


def _mediana_pesos(v, W):
    """Mediana de v com pesos inteiros W (sorteios × estações); como o d37_aprovacao.mediana_ponderada."""
    o = np.argsort(v, kind='stable')
    vs, c = v[o], np.cumsum(W[:, o], axis=1, dtype=np.float64)
    tot = c[:, -1:]
    lo = (c >= tot / 2).argmax(axis=1)
    hi = (c > tot / 2).argmax(axis=1)
    return 0.5 * (vs[lo] + vs[hi])


def _sorteios_dos_blocos(blocos, regras, cache):
    """Pesos das estações em cada sorteio (blocos inteiros), mesma semente em cada comparação (como o D37)."""
    ub, inv = np.unique(np.asarray(blocos, dtype=np.int64), axis=0, return_inverse=True)
    nb = len(ub)
    if nb not in cache:
        rng = np.random.default_rng(regras['semente'])
        cont = []
        for i in range(0, regras['sorteios'], LOTE):
            k = min(LOTE, regras['sorteios'] - i)
            s = rng.integers(0, nb, (k, nb))
            m = np.zeros((k, nb), np.int16)
            np.add.at(m, (np.repeat(np.arange(k), nb), s.ravel()), 1)
            cont.append(m)
        cache[nb] = np.concatenate(cont)
    return cache[nb], inv.ravel()


def _comparar(linhas, estacoes, sts, metrica, regras, cache):
    a, b, blocos = [], [], []
    casas, graus = regras['casas_decimais_da_coordenada'], regras['bloco_graus']
    for st in sts:
        x = linhas[st]
        va, vb = x['A'].get(metrica), x['A+'].get(metrica)
        if va is None or vb is None or not (math.isfinite(va) and math.isfinite(vb)):
            continue
        a.append(float(va))
        b.append(float(vb))
        e = estacoes[st]
        blocos.append((_piso(e['latitude'], casas, graus), _piso(e['longitude'], casas, graus)))
    if not a:
        return {'n': 0, 'atual': None, 'novo': None, 'diferença': None, 'ic_inferior': None, 'ic_superior': None,
                'p': 1.0}
    a, b = np.array(a), np.array(b)
    cont, inv = _sorteios_dos_blocos(blocos, regras, cache)
    bs = np.concatenate([_mediana_pesos(b, W) - _mediana_pesos(a, W)
                         for W in (cont[i:i + LOTE][:, inv] for i in range(0, len(cont), LOTE))])
    n, um = len(bs), regras['soma_no_numerador_e_no_denominador_do_p']
    p = min(1.0, 2.0 * (min(int((bs <= 0).sum()), int((bs >= 0).sum())) + um) / (n + um))
    alfa = 1.0 - regras['nível_do_ic']
    return {'n': len(a), 'atual': float(np.median(a)), 'novo': float(np.median(b)),
            'diferença': float(np.median(b) - np.median(a)), 'ic_inferior': float(np.quantile(bs, alfa / 2)),
            'ic_superior': float(np.quantile(bs, 1 - alfa / 2)), 'p': p}


def _linhas_do_conjunto(idx, var, conj, estacoes, regras, cache):
    """As 16 comparações que decidem e as 50 de leitura (61 nas temperaturas, com a %), por validação (ordem fixa)."""
    out = []
    for val in VALIDACOES:
        linhas = idx.get((var, val, conj), {})
        for tipo, estrato in _estratos(regras):
            chave = {'região': 'região', 'clima': 'clima'}.get(tipo)
            sts = sorted(st for st in linhas if chave is None or estacoes[st][chave] == estrato)
            for m in [principal(var)] + OUTRAS + ([PRINCIPAL] if var in EM_GRAUS else []):
                papel = 'decide' if (m == principal(var) or tipo == 'Brasil' and m != PRINCIPAL) else 'leitura'
                r = _comparar(linhas, estacoes, sts, m, regras, cache)
                out.append({'variável': var, 'fonte': conj, 'validação': val, 'métrica': m, 'tipo_de_estrato': tipo,
                            'estrato': estrato, **r, 'p_holm': None, 'classe': None, 'papel': papel})
    return out


def _holm_e_classes(novas, ps_das_outras, tamanho):
    """Holm na família de tamanho fixo (o que falta entra com p = 1) e a classe de cada linha nova."""
    decidem = [x for x in novas if x['papel'] == 'decide']
    ps = [x['p'] for x in decidem] + list(ps_das_outras)
    if len(ps) > tamanho:
        raise ValueError(f'mais comparações ({len(ps)}) que o tamanho da família ({tamanho})')
    ps += [1.0] * (tamanho - len(ps))
    ordem = sorted(range(len(ps)), key=lambda i: ps[i])
    ajust, mx = [0.0] * len(ps), 0.0
    for j, i in enumerate(ordem):
        mx = max(mx, min(1.0, (len(ps) - j) * ps[i]))
        ajust[i] = mx
    for x, ph in zip(decidem, ajust):
        x['p_holm'] = ph
    for x in novas:
        if x['diferença'] is None:
            x['classe'] = 'sem dados'
            continue
        if x['métrica'] == PRINCIPAL and x['variável'] in EM_GRAUS:
            x['classe'] = SO_LEITURA
            continue
        x['classe'] = classificar(x['métrica'], x['atual'], x['diferença'], x['ic_inferior'], x['ic_superior'],
                                  x['n'], 1.0, x['p_holm'] if x['papel'] == 'decide' else 1.0)


def _julgar(linhas, classes_que_passam, regras):
    """Passa ou não no Brasil (duas validações), vetos de região e clima, estratos pequenos e avisos."""
    motivos, avisos = [], []
    da_var = principal(linhas[0]['variável'])

    def achar(val, metrica, estrato):
        return next(x for x in linhas if x['validação'] == val and x['métrica'] == metrica and x['estrato'] == estrato)
    melhora_nas_duas = True
    for val in VALIDACOES:
        x = achar(val, da_var, 'Brasil')
        if x['diferença'] is None:
            motivos.append(f'{val}: |viés| do Brasil sem comparação')
            melhora_nas_duas = False
            continue
        if x['diferença'] > 0:
            motivos.append(f'{val}: |viés| do Brasil com a estimativa do lado ruim (15-3)')
        elif x['classe'] not in classes_que_passam:
            motivos.append(f"{val}: |viés| do Brasil = {x['classe']}")
        melhora_nas_duas = melhora_nas_duas and x['classe'] == 'melhora'
        for m in OUTRAS:
            y = achar(val, m, 'Brasil')
            if y['classe'] == 'veto':
                motivos.append(f'{val}: veto no Brasil em {m}')
            elif y['classe'] in ('aviso', 'sem dados'):
                avisos.append(f"{val}: {m} no Brasil: {y['classe']}")

    def vetados(tipo, nomes):
        return [n for n in nomes if any(achar(v, da_var, n)['classe'] == 'veto' for v in VALIDACOES)]
    reg_fora = vetados('região', regras['regiões'])
    clima_veto = vetados('clima', regras['climas'])
    for x in linhas:
        if x['tipo_de_estrato'] == 'Brasil' or x['classe'] != 'aviso':
            continue
        papel = '' if x['papel'] == 'decide' else ' (só leitura)'
        avisos.append(f"{x['validação']}: {x['métrica']} em {x['estrato']}: aviso{papel}")
    for val in VALIDACOES:                                              # D38, emenda 3, itens a a c: n à vista
        for tipo, nomes, segue in (('região', regras['regiões'], 'o clima'), ('clima', regras['climas'], 'o Brasil')):
            for nome in nomes:
                n = achar(val, da_var, nome)['n']
                if n < N_MIN:
                    avisos.append(f'{val}: {tipo} {nome} com {n} estações (menos de {N_MIN}): não decide, segue {segue}')
    passa = not motivos
    if not passa:
        situacao = 'não entra'
    elif melhora_nas_duas:
        situacao = 'entra'
    else:
        situacao = 'entra com aviso'
    return {'situação': situacao, 'motivos': motivos, 'regiões_fora': reg_fora, 'climas_fora': clima_veto,
            'avisos': avisos}


def decidir_fontes(metricas, estacoes, fontes, regras, sem_estação=()):
    """Cada fonte sozinha. `sem_estação`: {(variável, fonte)} sem nenhuma estação com dado na grade (NS-1). Saída: {'tabela': [...], 'fontes': [{'variável', 'fonte', 'camada', 'situação', ...}]}."""
    conjuntos = {f['fonte']: list(f['variáveis']) for f in fontes}
    for f in fontes:
        if f['camada'] not in ('B', 'C'):
            raise ValueError(f"camada da fonte {f['fonte']}: {f['camada']}")
    idx = _indexar(metricas, estacoes, conjuntos, regras)
    variaveis = list(dict.fromkeys(x['variável'] for x in metricas))
    tabela, saida, cache = [], [], {}
    for var in variaveis:
        _conferir_familia(var, fontes, regras)
        da_var = [f for f in fontes if var in f['variáveis']]
        novas = []
        for f in da_var:
            novas += _linhas_do_conjunto(idx, var, f['fonte'], estacoes, regras, cache)
        for x in novas:                                                 # NS-1: segue na família de Holm, com p = 1
            if (var, x['fonte']) in sem_estação:
                x['p'] = 1.0
        _holm_e_classes(novas, [], regras['tamanho_da_família'][var])
        tabela += novas
        for f in da_var:
            if (var, f['fonte']) in sem_estação:
                saida.append({'variável': var, 'fonte': f['fonte'], 'camada': f['camada'], 'situação': SEM_ESTACAO,
                              'motivos': ['nenhuma estação com dado na grade depois do controle de qualidade'], 'regiões_fora': [],
                              'climas_fora': [], 'avisos': []})
                continue
            passam = ('melhora', 'nao_inferior') if f['camada'] == 'B' else ('melhora',)
            d = _julgar([x for x in novas if x['fonte'] == f['fonte']], passam, regras)
            saida.append({'variável': var, 'fonte': f['fonte'], 'camada': f['camada'], **d})
    return {'tabela': tabela, 'fontes': saida, 'regras': copy.deepcopy(regras)}


def _juntar_listas(a, b, ordem):
    return [x for x in ordem if x in a or x in b]


def decidir_juntas(metricas, estacoes, sozinhas, regras):
    """As fontes aprovadas sozinhas, conferidas juntas (15-2 e E3-A). `sozinhas` é a saída de decidir_fontes, sem
    refazer. Saída: {'tabela': [...linhas das juntas], 'juntas': [{'variável', 'situação', 'entram', ...}]}."""
    if regras != sozinhas['regras']:
        raise ValueError('as juntas precisam do mesmo `regras` das fontes sozinhas')
    variaveis = list(dict.fromkeys(d['variável'] for d in sozinhas['fontes']))
    aprov = {v: [d for d in sozinhas['fontes'] if d['variável'] == v and d['situação'] not in NÃO_ENTRAM]
             for v in variaveis}
    conjuntos = {JUNTAS: [v for v in variaveis if len(aprov[v]) >= 2]}
    idx = _indexar([x for x in metricas if x['variável'] in conjuntos[JUNTAS]], estacoes, conjuntos, regras)
    tabela, saida, cache = [], [], {}
    for var in variaveis:
        ap = aprov[var]
        if len(ap) < 2:
            saida.append({'variável': var, 'situação': 'uma só aprovada' if ap else 'nenhuma', 'entram': ap,
                          'motivos': []})
            continue
        if not all((var, v, JUNTAS) in idx for v in VALIDACOES):
            raise ValueError(f'{var}: falta métrica das fontes juntas numa validação')   # sem o número de aprovadas: o LOG é público
        novas = _linhas_do_conjunto(idx, var, JUNTAS, estacoes, regras, cache)
        antes = [x['p'] for x in sozinhas['tabela'] if x['variável'] == var and x['papel'] == 'decide']
        _holm_e_classes(novas, antes, regras['tamanho_da_família'][var])
        tabela += novas
        com_c = any(d['camada'] == 'C' for d in ap)
        j = _julgar(novas, ('melhora',) if com_c else ('melhora', 'nao_inferior'), regras)
        if j['situação'] != 'não entra':
            entram = []
            for d in ap:
                sit = 'entra' if d['situação'] == 'entra' and j['situação'] == 'entra' else 'entra com aviso'
                entram.append({**d, 'situação': sit,
                               'regiões_fora': _juntar_listas(d['regiões_fora'], j['regiões_fora'], regras['regiões']),
                               'climas_fora': _juntar_listas(d['climas_fora'], j['climas_fora'], regras['climas']),
                               'avisos': d['avisos'] + [f'juntas: {a}' for a in j['avisos']]})
            saida.append({'variável': var, 'situação': 'entram juntas', 'entram': entram, 'motivos': []})
            continue

        def queda(d):
            x = next(x for x in sozinhas['tabela'] if x['variável'] == var and x['fonte'] == d['fonte']
                     and x['validação'] == 'cruzada' and x['métrica'] == principal(var) and x['estrato'] == 'Brasil')
            return -x['diferença']
        melhor = max(ap, key=queda)                                   # empate: a primeira na ordem das fontes
        saida.append({'variável': var, 'situação': 'entra só uma', 'entram': [melhor], 'motivos': j['motivos']})
    return {'tabela': tabela, 'juntas': saida}


def entra_na_grade(decisao, regiao, clima):
    """A estação (região, clima) da fonte vai para a grade? `decisao` = item de 'fontes' ou de 'entram'."""
    if decisao['situação'] in NÃO_ENTRAM:
        return False
    return not (regiao in decisao['regiões_fora'] or clima in decisao['climas_fora'])
