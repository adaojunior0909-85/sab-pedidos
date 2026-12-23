"""Deslocamento por estação do D39 na precipitação (escolha 2, DS-1): da convenção de cada rede à correção por trecho.

[21/12/2026] Item (2) da autorização do responsável de 21/12/2026 21:46:23 UTC: "DS-1: só na precipitação, com a tabela
rede × deslocamento; registro e diário". Escrito depois do teste pesquisa/sab_v2/teste_deslocamento_d39.py (9 casos,
rodado antes contra a função vazia).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - escolha 2 (l.389-391): cada rede com o deslocamento da sua convenção documentada; uma estação só é corrigida com
    ≥ 2 vizinhas de outra rede, o deslocamento alternativo vencendo em todas e o IC 95% da diferença de r excluindo 0;
    por trecho;
  - DS-1 (l.392-396): alternativas −1 e +1 dia; trecho = cada parte da série entre trocas registradas no metadado (sem
    troca, a série inteira); por vizinha de outra rede com ≥ 365 dias em comum no trecho, em ≥ 2 anos civis, IC 95%
    percentil de 2.000 sorteios dos anos civis com a semente 20261217 (SE-1); corrige para a alternativa com o IC
    inteiro acima de 0 em todas as vizinhas válidas, com ≥ 2; com menos de 2, fica o deslocamento da rede; alternativas
    opostas tiram o trecho com o código "defasagem";
  - "Notas datadas de 21/12/2026 sobre a DS-1" (fim do protocolo): item 1, só na precipitação (as variáveis do ar
    seguem a escolha 1, sem deslocamento); item 2, a tabela rede × deslocamento (rede sem documento: 0 e aviso);
    item 3, as telemétricas da ANA com 0 e aviso, corrigidas pela própria DS-1.
[21/12/2026, nota datada] Pelo "pode" do responsável de 21/12/2026 23:18:49 UTC, item (7): "Passar ao código a escolha
(a) de 21/12: vizinhas da DS-1 = até 7, a até 75 km, sem as a até 1 km; teste antes, registro e diário" (escolha (a):
registro/SAB_V2_DECISOES.md, commit 9bfc88d). regras_deslocamento_registradas() devolve o regras['deslocamento'] com os
três números da escolha, os outros da DS-1 e a tabela das notas de 21/12, com os avisos dela
(o da INMET automática já pela escolha (b) de 21/12, 9bfc88d); deslocamento() continua sem
nada embutido. Casos DS-11 e DS-12 do teste, escritos antes.
[22/12/2026, nota datada] Pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item (27) ("a estação guardada não serve
de vizinha na DS-1"): RG-11 (D39 l.634), "a estação guardada não serve de vizinha de nenhuma estação da grade". A marca é
a chave 'guardada' do cadastro (GQ-1, l.644), que o encadeamento_d39.py preenche antes desta etapa. Casos DS-13 e DS-14.
[23/12/2026, nota datada] E4-A: a estação com 'não_é_vizinha' no cadastro também não serve de vizinha; ela é corrigida como as
outras e não vira guardada. Caso DS-29.
[22/12/2026, nota datada] Pelo "pode" do responsável de 22/12/2026 23:14:11 UTC ("Código da 18-A (duas leituras de precipitação
na mesma data depois da DS-1)"): decisão 18, 18-A (nota datada de 22/12/2026 no fim do protocolo): "quando a DS-1 (só na
precipitação) puser duas leituras na mesma data, a data fica sem valor, com aviso e contagem por estação". Acontece na emenda de
dois trechos com deslocamentos diferentes. Casos DS-16 a DS-28 do teste, escritos antes. A saída ganha 'datas_repetidas': uma linha
por estação com alguma data assim ('estação', 'rede', 'datas_sem_valor', 'leituras_retiradas').
Cada número vem do `regras` (IT-1, l.547-550): regras['deslocamento'] ('tabela' {rede: deslocamento} ou {rede:
{'deslocamento', 'aviso'}}, [21/12/2026, depois da 1ª revisão] para as linhas com aviso do item 2 das notas, 'alternativas',
'dias_em_comum_mínimos', 'anos_civis_mínimos', 'vizinhas_mínimas', 'sorteios', 'nível_do_ic', 'semente', 'raio_km',
'distância_mínima_km', 'máximo_de_vizinhas') e regras['raio_da_terra_km']; nada embutido.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ quais vizinhas: a DS-1 não diz o raio nem quantas; fixados pela escolha (a) de 21/12 (9bfc88d): até 7, a até 75
    km, sem as a até 1 km (os números da CV-1 na precipitação diária, l.494-496, sem a ordem "mesma rede primeiro");
    vêm do `regras` ('raio_km', 'distância_mínima_km', 'máximo_de_vizinhas'): de outra rede, a mais de
    'distância_mínima_km' e até 'raio_km' (haversine com o raio do `regras`), da mais próxima à mais distante
    (empate pela OC-1), até 'máximo_de_vizinhas' válidas.
  ⚠ "deslocamento k": o valor lançado na data L vai para a data L + k; as alternativas são as da rede ± 1 dia; a
    vizinha entra com o deslocamento da rede dela e com a série inteira (sem os trechos dela).
  ⚠ dias em comum: os ≥ 365 dias e os ≥ 2 anos civis contam as datas em que a estação (com o deslocamento da rede) e
    a vizinha têm valor no trecho; a diferença de r de cada alternativa usa as datas em que a vizinha, a estação com o
    deslocamento da rede e a estação com a alternativa têm valor; os anos civis sorteados são os dessas datas.
  ⚠ [21/12/2026, depois da 1ª revisão] 'máximo_de_vizinhas' None = todas as vizinhas válidas (a DS-1 diz "todas");
    'distância_mínima_km' 0 deixa entrar a vizinha a 0 km.
  ⚠ decisão do trecho: com ≥ 2 vizinhas válidas, corrige quando uma só alternativa tem o IC inteiro acima de 0 em
    todas; sai como "defasagem" quando as vizinhas apontam alternativas diferentes, cada uma com o IC inteiro acima de 0
    (o "alternativas opostas" da DS-1, como no rascunho, RASCUNHO_EMENDA3_D39.md (P10)); se só algumas vizinhas apontam
    a mesma alternativa, fica o deslocamento da rede; o caso que o texto não cobre, todas as vizinhas com as duas
    alternativas acima de 0, sai como "defasagem".
  ⚠ nos sorteios, o r sai das somas por ano civil (n, Σx, Σy, Σx², Σy², Σxy), que dão o mesmo r dos pares
    sorteados a menos do arredondamento; variância ≤ 10⁻¹² da soma dos quadrados conta como 0 (r indefinido).
  ⚠ r de Pearson; vizinha com r indefinido (variância 0) na amostra inteira não vale; sorteio com r indefinido não
    entra no percentil (contado no aviso); IC percentil linear entre os sorteios ordenados, como limites_d39._percentil.
  ⚠ trecho pelas trocas de metadado da própria estação, nas datas lançadas (antes do deslocamento); troca = data do
    primeiro dia com o metadado novo.
  ⚠ sorteios: random.Random(semente) novo por estação × trecho × vizinha × alternativa, na ordem (rede, código) pela
    OC-1, para que o resultado não dependa da ordem da entrada.
  ⚠ só a precipitação muda; as linhas das outras variáveis saem iguais e na mesma ordem.
  ⚠ [22/12/2026] a guardada também não é vizinha de outra guardada, como no qc_d39.py (l.42); a própria guardada é corrigida
    pelas vizinhas da grade. 'guardada' None, NaN, '' ou 'nan', ou sem a chave = não guardada, sem aviso: quem confere que a
    rede guardada veio é o encadeamento.
  ⚠ [22/12/2026] 18-A: a data com duas ou mais leituras fica numa linha só (a primeira), com o valor vazio, e não como dia ausente:
    na PC-1 (acumulados), "sem dado" é só a ausência no arquivo (l.448), e a data tinha leitura no arquivo. Linha sem valor não é
    leitura: se só uma das linhas da data tem valor, ela fica e as outras saem; se nenhuma tem, fica a primeira. Nunca sobram duas
    linhas de precipitação da estação na mesma data. Conta como leitura o valor com qualquer status da ANA: o status só é julgado
    no QC, depois. As vizinhas entram na DS-1 com a série de antes disso, e nenhuma decisão de trecho muda.
Só a biblioteca padrão. Sem Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.
"""
import math
import random
from datetime import timedelta

PRECIPITACAO = 'precipitação'


def regras_deslocamento_registradas():
    """Cópia nova do regras['deslocamento'] registrado: os números da DS-1 (D39 l.392-396), as vizinhas da escolha (a) de
    21/12/2026 (9bfc88d) e a tabela rede × deslocamento das notas de 21/12 (fim do protocolo, itens 2 e 3)."""
    def linha(aviso):
        return {'deslocamento': 0, 'aviso': aviso}
    return {
        'tabela': {
            'ANA convencional': linha('a Cartilha da ANA documenta os observadores da ANA; as estaduais e os 133 postos '
                                      'do CEMADEN hospedados na Hidroweb entram com 0 e aviso'),
            'INMET convencional': linha('leitura às 12 UTC, com as 2 h de diferença declaradas; sem documento de '
                                        'metadado do INMET no repositório'),
            'INMET automática': linha('rótulo da hora no fim do intervalo pela escolha (b) de 21/12/2026 (9bfc88d), sem '
                                      'documento do INMET que confirme'),
            'ANA telemétrica': linha('o fuso do DataHora não está documentado no repositório, e a janela é de 0 a 24 h do '
                                     'relógio do serviço, não de 10 a 10 UTC'),
            'GHCN-Daily': linha('sem documento no repositório'),
        },
        'alternativas': [-1, 1], 'dias_em_comum_mínimos': 365, 'anos_civis_mínimos': 2, 'vizinhas_mínimas': 2,
        'sorteios': 2000, 'nível_do_ic': 0.95, 'semente': 20261217,                       # DS-1; SE-1
        'raio_km': 75.0, 'distância_mínima_km': 1.0, 'máximo_de_vizinhas': 7,             # escolha (a), 9bfc88d
    }


def _sem_dado(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def _guardada(c):
    """A marca do cadastro (GQ-1), com o ausente do qc_d39.py: None, NaN, '' e 'nan' = não guardada."""
    return _marca(c, 'guardada')


def _marca(c, chave):
    g = c.get(chave)
    return not (_sem_dado(g) or (isinstance(g, str) and g.strip().lower() in ('', 'nan'))) and bool(g)


def _oc1(c):
    return tuple(str(x).encode('utf-8') for x in c)


def _haversine(a, b, raio):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * raio * math.asin(min(1.0, math.sqrt(h)))


def _percentil(xs, q):
    s = sorted(xs)
    if len(s) == 1:
        return s[0]
    h = (len(s) - 1) * q
    i = int(math.floor(h))
    if i + 1 >= len(s):
        return s[-1]
    return s[i] + (h - i) * (s[i + 1] - s[i])


def _r(pares):
    n = len(pares)
    if n < 2:
        return None
    mx = math.fsum(p[0] for p in pares) / n
    my = math.fsum(p[1] for p in pares) / n
    sxx = math.fsum((p[0] - mx) ** 2 for p in pares)
    syy = math.fsum((p[1] - my) ** 2 for p in pares)
    if sxx == 0 or syy == 0:
        return None
    return math.fsum((p[0] - mx) * (p[1] - my) for p in pares) / math.sqrt(sxx * syy)


def _somas(pares):
    """Somas de um conjunto de pares (x, y): n, Σx, Σy, Σx², Σy², Σxy."""
    n = len(pares)
    return [n, math.fsum(p[0] for p in pares), math.fsum(p[1] for p in pares), math.fsum(p[0] * p[0] for p in pares),
            math.fsum(p[1] * p[1] for p in pares), math.fsum(p[0] * p[1] for p in pares)]


def _r_somas(sm):
    """r de Pearson a partir das somas (mesmo valor que o r dos pares, a menos do arredondamento)."""
    n, sx, sy, sxx, syy, sxy = sm
    if n < 2:
        return None
    vx, vy = sxx - sx * sx / n, syy - sy * sy / n
    if vx <= 1e-12 * max(1.0, sxx) or vy <= 1e-12 * max(1.0, syy):
        return None
    return (sxy - sx * sy / n) / math.sqrt(vx * vy)


def deslocamento_da_rede(rede, tabela):
    """O deslocamento da tabela rede × deslocamento; rede sem linha, 0."""
    x = tabela.get(rede, 0)
    return int(x['deslocamento']) if isinstance(x, dict) else int(x)


def aviso_das_repetidas(x):
    """O aviso da 18-A de uma linha de 'datas_repetidas' (a versão de volume usa o mesmo)."""
    n = x['datas_sem_valor']
    return (f'{x["rede"]}:{x["estação"]}: {n} data{"" if n == 1 else "s"} com duas ou mais leituras de precipitação depois do '
            f'deslocamento; saem {x["leituras_retiradas"]} leituras, e a data fica sem valor (18-A)')


def _sem_repetidas(diario):
    """(o diário com no máximo uma linha de precipitação por estação e data, 'datas_repetidas'), pela 18-A."""
    lidas = {}                                       # (rede, estação, data) -> leituras (linhas com valor)
    for l in diario:
        if l['variável'] == PRECIPITACAO:
            c = (l['rede'], l['estação'], l['data'])
            lidas[c] = lidas.get(c, 0) + (not _sem_dado(l['valor']))
    fica, vistas = [], set()
    for l in diario:
        if l['variável'] == PRECIPITACAO:
            c = (l['rede'], l['estação'], l['data'])
            if c in vistas or (lidas[c] == 1 and _sem_dado(l['valor'])):
                continue
            vistas.add(c)
            if lidas[c] >= 2:
                l = dict(l, valor=None)
        fica.append(l)
    por_estacao = {}
    for (rede, est, _d), n in lidas.items():
        if n >= 2:
            por_estacao.setdefault((rede, est), []).append(n)
    return fica, [{'estação': k[1], 'rede': k[0], 'datas_sem_valor': len(ns), 'leituras_retiradas': sum(ns)}
                  for k, ns in sorted(por_estacao.items(), key=lambda x: _oc1(x[0]))]


def deslocamento(diario, cadastro, regras, alvos=None):
    """Saída: {'diario', 'trechos', 'marcas', 'avisos', 'datas_repetidas'} (ver o teste para o formato).
    [22/12/2026, item (29)] `alvos`: conjunto de (rede, estação); com ele, só essas são julgadas e saem no 'diario', e as outras
    só servem de vizinhas (a versão de volume chama por grupo). Sem ele, todas, como antes."""
    rd = regras['deslocamento']
    tabela = rd['tabela']
    alternativas = list(rd['alternativas'])
    dias_min, anos_min = int(rd['dias_em_comum_mínimos']), int(rd['anos_civis_mínimos'])
    viz_min, n_sort = int(rd['vizinhas_mínimas']), int(rd['sorteios'])
    alfa = 1.0 - float(rd['nível_do_ic'])
    semente = rd['semente']
    raio, dmin = float(rd['raio_km']), float(rd['distância_mínima_km'])
    maximo = None if rd['máximo_de_vizinhas'] is None else int(rd['máximo_de_vizinhas'])
    raio_terra = float(regras['raio_da_terra_km'])
    avisos = []

    serie = {}                                       # (rede, estação) -> {data lançada: valor}
    for l in diario:
        if l['variável'] != PRECIPITACAO or _sem_dado(l['valor']):
            continue
        k = (l['rede'], l['estação'])
        if l['data'] in serie.setdefault(k, {}):
            raise ValueError(f'linha repetida: {k} {l["data"]}')
        serie[k][l['data']] = float(l['valor'])
    cad = {(c['rede'], c['estação']): c for c in cadastro}
    faltam = sorted(set(serie) - set(cad), key=_oc1)
    if faltam:
        raise ValueError(f'estações sem cadastro: {faltam}')

    def k_rede(rede):
        return deslocamento_da_rede(rede, tabela)

    for rede in sorted({k[0] for k in serie}, key=lambda r: str(r).encode('utf-8')):
        if rede not in tabela:
            avisos.append(f'rede {rede} sem linha na tabela rede × deslocamento: deslocamento 0 (aviso)')
        elif isinstance(tabela[rede], dict) and tabela[rede].get('aviso'):
            avisos.append(f'rede {rede}: deslocamento {k_rede(rede)} da tabela, com aviso: {tabela[rede]["aviso"]}')

    def movida(k, desl, datas=None):
        s = serie[k]
        ds = s if datas is None else datas
        return {d + timedelta(days=desl): s[d] for d in ds}

    viz_base = {k: movida(k, k_rede(k[0])) for k in serie}
    trechos, marcas = [], []
    corr = {}                                        # (rede, estação) -> [(início, fim, deslocamento ou None)]
    for k in sorted(serie if alvos is None else set(serie) & set(alvos), key=_oc1):
        c = cad[k]
        datas = sorted(serie[k])
        trocas = sorted({t[0] for t in (c.get('trocas_de_metadado') or []) if datas[0] < t[0] <= datas[-1]})
        cortes = [datas[0]] + trocas
        kr = k_rede(k[0])
        cand = []
        for o in serie:
            # RG-11 ([22/12/2026], item (27)); [23/12/2026] a marca 'não_é_vizinha' (E4-A)
            if o[0] == k[0] or _guardada(cad[o]) or _marca(cad[o], 'não_é_vizinha'):
                continue
            dist = _haversine((c['latitude'], c['longitude']), (cad[o]['latitude'], cad[o]['longitude']), raio_terra)
            if (dist > dmin if dmin > 0 else True) and dist <= raio:
                cand.append((dist, _oc1(o), o))
        cand.sort()
        for i, ini in enumerate(cortes):
            fim = (cortes[i + 1] - timedelta(days=1)) if i + 1 < len(cortes) else datas[-1]
            dt = [d for d in datas if ini <= d <= fim]
            if not dt:
                continue
            base = movida(k, kr, dt)
            alts = {a: movida(k, kr + a, dt) for a in alternativas}
            validas = []
            for _dist, _o1, o in cand:
                if maximo is not None and len(validas) >= maximo:
                    break
                n = viz_base[o]
                comum = [d for d in base if d in n]
                if len(comum) < dias_min or len({d.year for d in comum}) < anos_min:
                    continue
                if _r([(base[d], n[d]) for d in comum]) is None:
                    continue
                validas.append(o)
            aponta = []                              # por vizinha válida: alternativas com o IC inteiro acima de 0
            for o in validas:
                n = viz_base[o]
                ok = set()
                for a in alternativas:
                    al = alts[a]
                    ds = [d for d in base if d in n and d in al]
                    por_ano = {}
                    for d in ds:
                        por_ano.setdefault(d.year, []).append(d)
                    anos = sorted(por_ano)
                    r_b = _r([(base[d], n[d]) for d in ds])
                    r_a = _r([(al[d], n[d]) for d in ds])
                    if r_b is None or r_a is None:
                        continue
                    rng = random.Random(f'{semente}|{k[0]}|{k[1]}|{ini.isoformat()}|{o[0]}|{o[1]}|{a}')
                    sb = {ano: _somas([(base[d], n[d]) for d in por_ano[ano]]) for ano in anos}
                    sa = {ano: _somas([(al[d], n[d]) for d in por_ano[ano]]) for ano in anos}
                    difs, sem_r = [], 0
                    for _ in range(n_sort):
                        ss = [rng.choice(anos) for _x in anos]
                        rb = _r_somas([sum(sb[ano][j] for ano in ss) for j in range(6)])
                        ra = _r_somas([sum(sa[ano][j] for ano in ss) for j in range(6)])
                        if rb is None or ra is None:
                            sem_r += 1
                            continue
                        difs.append(ra - rb)
                    if sem_r:
                        avisos.append(f'{k[0]}:{k[1]} trecho {ini}: {sem_r} sorteios com r indefinido (vizinha '
                                      f'{o[0]}:{o[1]}, alternativa {a:+d})')
                    if difs and _percentil(difs, alfa / 2) > 0:
                        ok.add(a)
                aponta.append(ok)
            todas = set(alternativas).intersection(*aponta) if aponta else set()
            alguma = set().union(*aponta) if aponta else set()
            if len(validas) < viz_min or not alguma:
                res, desl = 'rede', kr
            elif len(todas) == 1:
                res, desl = 'corrigido', kr + next(iter(todas))
            elif len(alguma) == 1:
                res, desl = 'rede', kr
            else:
                res, desl = 'defasagem', None
                marcas.append({'estação': k[1], 'rede': k[0], 'início': ini, 'fim': fim, 'código': 'defasagem'})
            trechos.append({'estação': k[1], 'rede': k[0], 'início': ini, 'fim': fim, 'deslocamento_da_rede': kr,
                            'deslocamento': desl, 'resultado': res, 'vizinhas_válidas': len(validas)})
            corr.setdefault(k, []).append((ini, fim, desl))

    def desl_de(k, d):
        for ini, fim, desl in corr.get(k, ()):
            if ini <= d <= fim:
                return desl
        return k_rede(k[0])

    saida = []
    for l in diario:
        if l['variável'] != PRECIPITACAO:
            saida.append(dict(l))
            continue
        k = (l['rede'], l['estação'])
        if alvos is not None and k not in alvos:
            continue
        desl = desl_de(k, l['data']) if k in serie else k_rede(k[0])
        if desl is None:
            continue
        saida.append(dict(l, data=l['data'] + timedelta(days=desl)))
    saida, repetidas = _sem_repetidas(saida)                          # 18-A ([22/12/2026])
    avisos += [aviso_das_repetidas(x) for x in repetidas]
    return {'diario': saida, 'trechos': trechos, 'marcas': marcas, 'avisos': avisos, 'datas_repetidas': repetidas}
