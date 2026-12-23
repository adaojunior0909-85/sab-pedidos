"""Encadeamento das etapas da fase 1 do D39: coordenada → duplicatas → janela (deslocamento) → qc → tamanho mínimo →
limites (dobras com a rede guardada dada) → validação cruzada e decisão.

[21/12/2026] Item (3) da autorização do responsável de 21/12/2026 21:46:23 UTC: "Encadeamento das etapas do D39
(coordenada → duplicatas → janela → qc → tamanho → limites → validação), com a parada da OD-2 e a "guardada" como
entrada, sem o sorteio; rodando só com dados sintéticos; registro e diário". Escrito depois do teste
pesquisa/sab_v2/teste_encadeamento_d39.py (6 casos, rodado antes contra a função vazia).

Ordem e regras (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - §2b.2 item 1 (l.56-58): a estação entra se está dentro do Brasil ou a até 50 km da divisa (admissao_d39.coordenada);
    estação sem essa conferência faz a rodada parar (a geometria da divisa do IBGE não é desta função);
  - [22/12/2026, item (23) do "pode" de 10:13:33 UTC] as estações de teste (escolha (e) de 21/12 23:41:05 UTC: 5 pela
    tabela das camadas, a 01547112 pelo código; regras['estações_de_teste']) saem antes de tudo; sem essa chave, a
    rodada para; a guardada tem de ter linha no cadastro e não pode ser de teste, senão a rodada para;
  - [22/12/2026, item (27) do "pode" de 11:16:35 UTC] sem a rede guardada na entrada, ou com ela vazia, a rodada para antes
    de tudo; e o aviso das estações de teste sai também quando nenhuma é achada;
  - itens 2 e 3 da Emenda 3 (l.400-442) e OD-2 (l.435): duplicatas (duplicatas_d39.duplicatas); com par "A_DECIDIR",
    a rodada para antes de qc(); as séries retiradas (SR-1, l.611) saem do diário, nas datas da linha;
  - [22/12/2026, item (23)] RG-6 (l.632: "nenhuma gêmea a ≤ 1 km de estação guardada fica na grade"): depois das
    duplicatas, a estação de qualquer rede a até regras['rede_guardada']['distância_máxima_do_sítio_km'] de uma guardada
    sai do diário e do cadastro, em todas as variáveis;
  - [21/12/2026, item (6) do "pode" de 23:18:49 UTC] janela das automáticas do INMET (escolha 1, l.386-388, com a escolha
    (b) de 21/12, 9bfc88d: o rótulo da hora marca o fim do intervalo): depois das duplicatas, que usam o diário nominal
    (DE-1), as linhas das automáticas são trocadas pelas de entradas['janela_das_automáticas'] (leitura_d39.py); a série
    retirada pelas duplicatas sai inteira (SR-1); com automáticas no diário e sem essa entrada, a rodada para; o valor
    com menos de regras['horas_mínimas_do_dia'] horas na janela sai aqui, antes do deslocamento (MH-1, l.397-399);
  - janela do dia e deslocamento (escolha 1, escolha 2, DS-1 e as notas de 21/12; deslocamento_d39.deslocamento): só a
    precipitação muda; os trechos "defasagem" saem; [22/12/2026, item (27)] a guardada chega marcada no cadastro
    ('guardada', GQ-1), porque não é vizinha na DS-1 (RG-11, l.634);
  - itens 4 a 9 (qc_d39.qc), com a rede guardada marcada no cadastro ('guardada'), e item 10 (tamanho mínimo,
    admissao_d39.tamanho_minimo): os dias com as ações de regras['tamanho_mínimo']['ações_que_tiram_o_dia'] saem, e
    a (estação, variável) que não atinge o tamanho mínimo fica fora da grade;
  - RG-11 e DB-3 (limites_d39.dobras) com a rede guardada dada na entrada (no formato da saída de rede_guardada();
    o sorteio, RG-4 com a semente 20261219, não é desta função);
  - VA-1 e IN-2: validação cruzada por concorrente de regras['concorrentes'] (cv_d39.validacao_cruzada, blocos) e
    decisão (limites_d39.decidir), com a referência de nome 'referência'.

[22/12/2026, item (29) do "pode" de 11:16:35 UTC] abertura() e tira_gemeas() saíram do corpo do fase1() para o
encadeamento_volume_d39.py usar as mesmas linhas de código; nenhuma conta mudou.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ estação: coordenada, duplicatas e deslocamento usam (rede, código), com os códigos crus (os pares da escolha 3
    do `regras` seguem casando); do qc em diante, quando o mesmo código aparece em mais de uma rede, a estação passa a
    "rede|código" (o qc devolve as marcas só com a estação), com aviso; sem código repetido, fica o código. ⚠ [revisão
    de 21/12] o "rede|código" muda o desempate pelo código das vizinhas à mesma distância (limites_d39.py l.414).
  ⚠ [revisão de 21/12] §2b.2 item 5 (l.71: "para a validação, qualquer tamanho com o QC aprovado"): aqui a (estação,
    variável) que não atinge o tamanho mínimo sai também da validação, porque o cv só usa as estações da grade
    (dobras['grupo']); a validação com as séries curtas, se for o caso, fica para passo próprio.
  ⚠ guardada: com código repetido entre redes, a estação guardada vem como "rede|código"; o código sozinho dá
    ValueError (entrada ambígua).
  ⚠ [22/12/2026, item (23)] gêmea = a menos ou igual a 1 km (haversine) de uma estação guardada, sem cadeia: a cadeia da
    RG-6 só liga estações da camada A, e essas já estão no sítio guardado. Vale para qualquer rede e camada.
  ⚠ [22/12/2026, item (23)] a gêmea sai depois das duplicatas (o pareamento e a parada da OD-2 seguem contando com ela) e
    antes do deslocamento: não está na grade e também não é vizinha no QC nem na DS-1 (a RG-11, l.634, só fala da
    guardada; "o QC da própria estação guardada usa as vizinhas da grade", e a gêmea não é da grade).
  ⚠ [22/12/2026, item (23)] a operadora da estação de teste é comparada como texto, sem os espaços das pontas; a de teste
    da lista que não está no cadastro não para a rodada (as achadas saem no aviso, com a contagem).
  ⚠ [22/12/2026, item (23)] "rede|código" na guardada vale também sem código repetido no cadastro.
  ⚠ [21/12/2026, item (6)] janela das automáticas: a dependência que ficava aqui (rótulo da hora, escolha 9) está
    fechada pela escolha (b); 'dependências' segue na saída, vazia por esta causa. O dia D da janela da precipitação
    termina às 10 UTC de D, e o dia D do diário nominal começa no rótulo das 12 UTC de D (11 UTC, com o rótulo no fim
    do intervalo): as datas das duas não se comparam. Os valores que saem pela MH-1 aqui ficam no aviso, com a
    contagem, e não nas marcas "sem dado" do qc().
  ⚠ séries retiradas e marcas: tiram os dias de data_inicial a data_final, inclusive, da (estação, variável) da linha.
  ⚠ cada etapa pode ser trocada por `etapas` (o teste usa etapas de teste); sem a troca, usa os módulos do D39.
  ⚠ outras etapas do D39 que ainda dependem de escolha ou do Earth Engine (altitude SRTM, ilhas, satélite, normais na
    grade, Angström e vento) e a validação "uma estação de fora" (§3 passo 6, l.118; a decisão da IN-2 é por blocos)
    não estão no encadeamento; entram com passo próprio.
Só a biblioteca padrão (e os módulos do D39). Sem Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.
"""
import copy
import math
from datetime import timedelta

PRECIPITACAO = 'precipitação'
AUTOMATICAS = 'INMET automática'
A_DECIDIR = 'A_DECIDIR'


def _padrao():
    import admissao_d39
    import cv_d39
    import deslocamento_d39
    import duplicatas_d39
    import limites_d39
    import qc_d39
    return {'coordenada': admissao_d39.coordenada, 'duplicatas': duplicatas_d39.duplicatas,
            'deslocamento': deslocamento_d39.deslocamento, 'qc': qc_d39.qc,
            'tamanho_mínimo': admissao_d39.tamanho_minimo, 'dobras': limites_d39.dobras,
            'validação': cv_d39.validacao_cruzada, 'decidir': limites_d39.decidir}


def _dias(ini, fim):
    d = ini
    while d <= fim:
        yield d
        d += timedelta(days=1)


def _haversine(a, b, raio):
    """Distância haversine em km (a mesma do §1 item 8, l.408, e da RG-6)."""
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1])
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * raio * math.asin(min(1.0, math.sqrt(h)))


def _gemeas(cadastro, guardadas, limite_km, raio):
    """RG-6 (l.632): as estações, fora as guardadas, a ≤ limite de uma guardada, com a guardada mais próxima. Por faixas
    de latitude da largura do limite, para não medir todos os pares."""
    pos = {k: (float(c['latitude']), float(c['longitude'])) for k, c in guardadas.items()}
    larg = math.degrees(limite_km / raio) * 1.001                              # a folga só aumenta a faixa de busca
    faixas = {}
    for k, (la, _) in pos.items():
        faixas.setdefault(math.floor(la / larg), []).append(k)
    out = []
    for c in cadastro:
        k = (c['rede'], str(c['estação']))
        if k in pos:
            continue
        p = (float(c['latitude']), float(c['longitude']))
        f = math.floor(p[0] / larg)
        ds = [(_haversine(p, pos[g], raio), g) for i in (f - 1, f, f + 1) for g in faixas.get(i, [])]
        ds = [x for x in ds if x[0] <= limite_km]
        if ds:
            d, g = min(ds)
            out.append({'rede': k[0], 'estação': k[1], 'guardada': f'{g[0]}|{g[1]}', 'dist_km': d})
    return sorted(out, key=lambda x: (x['rede'], x['estação']))


def abertura(cadastro, coordenadas, guardada, regras, coordenada, out, do_inmet=None):
    """O que o encadeamento decide só com o cadastro, antes das duplicatas: o nome único das estações, a rede guardada, as estações
    de teste e a coordenada. [22/12/2026, item (29)] Separado do fase1() para o encadeamento_volume_d39.py usar as mesmas linhas de
    código; nenhuma conta mudou. Devolve None quando a rodada para (o motivo em out['parada']); senão, {'cadastro' (só as que
    ficam), 'ficam' {(rede, estação)}, 'guardada' (com o nome único), 'guard_chaves', 'por_chave', 'ident' (nome único)}.
    [23/12/2026] do_inmet: a tabela 'postos_da_ANA_do_INMET' da leitura (AI-1)."""
    # ---- estação única: "rede|código" quando o código se repete entre redes
    redes_por_cod = {}
    for c in cadastro:
        redes_por_cod.setdefault(str(c['estação']), set()).add(c['rede'])
    repetidos = {k for k, v in redes_por_cod.items() if len(v) > 1}
    if repetidos:
        out['avisos'].append(f'códigos repetidos entre redes ({len(repetidos)}): a estação passa a "rede|código" em '
                             'todas as etapas (⚠)')

    def ident(rede, est):
        return f'{rede}|{est}' if repetidos else est

    rede_de = {str(c['estação']): c['rede'] for c in cadastro}
    por_chave = {(c['rede'], str(c['estação'])): c for c in cadastro}
    guard, guard_chaves, sem_linha = set(), set(), []                          # [22/12/2026, item (23)]
    for g in (guardada or {}).get('guardados') or []:
        for x in g['estações']:
            if '|' in str(x):
                rede_x, est_x = str(x).split('|', 1)
                k = (rede_x, est_x)
                guard.add(ident(rede_x, est_x))
            elif str(x) in repetidos:
                raise ValueError(f'guardada: o código {x} se repete entre redes; dê a estação como "rede|código"')
            else:
                k = (rede_de.get(str(x)), str(x))
                guard.add(ident(k[0], str(x)))
            if k in por_chave:
                guard_chaves.add(k)
            else:
                sem_linha.append(str(x))
    if not guard and not sem_linha:                                            # [22/12/2026, item (27)]
        out['parada'] = ("rede guardada ausente ou vazia em entradas['guardada']: sem ela, estações do sorteio (RG-4) "
                         'entrariam na grade')
        return None
    if sem_linha:                                                              # [22/12/2026, item (23)]
        out['parada'] = (f'guardada: {len(sem_linha)} estação(ões) sem linha no cadastro; ela ou uma gêmea poderia entrar '
                         f'na grade: {", ".join(sorted(sem_linha)[:20])}')
        return None
    # [23/12/2026] AI-1 (nº 323): o posto guardado que ficou sem nenhum dia sai da rede guardada, sem sortear outro
    vazios = sorted(guard_chaves & {(x['rede'], str(x['posto'])) for x in do_inmet or []
                                    if x['dias_retirados'] and not x['dias_que_ficam']})
    if vazios:
        guard -= {ident(*k) for k in vazios}
        guard_chaves -= set(vazios)
        out['etapas']['guardadas_sem_dia_pela_AI-1'] = vazios
        out['avisos'].append(f'AI-1: {len(vazios)} posto(s) guardado(s) sem nenhum dia saem da rede guardada, sem sortear '
                             'outro (o arquivo do sorteio não muda): ' + ', '.join(f'{r}:{e}' for r, e in vazios))
    guardada = {'guardados': [{'estações': sorted(guard)}]}

    # ---- [22/12/2026, item (23)] estações de teste (escolha (e) de 21/12): fora de tudo
    rt = regras.get('estações_de_teste')
    if not rt:
        out['parada'] = ("estações de teste: falta regras['estações_de_teste'] (escolha (e) de 21/12: 5 pela tabela das "
                         'camadas, a 01547112 pelo código)')
        return None
    cods_teste = {(r, str(e)) for r, e in rt['códigos']}
    ops_teste = {(r, str(o).strip()) for r, os_ in rt['operadoras'].items() for o in os_}
    teste = {k for k, c in por_chave.items()
             if k in cods_teste or (k[0], str(c.get('operadora') or '').strip()) in ops_teste}
    if teste & guard_chaves:
        out['parada'] = ('estação de teste na rede guardada (a escolha (e) a tira do sorteio): '
                         + ', '.join(f'{r}:{e}' for r, e in sorted(teste & guard_chaves)))
        return None
    out['etapas']['estações_de_teste'] = sorted(teste)
    if teste:
        out['avisos'].append(f'estações de teste: {len(teste)} no cadastro, fora de tudo ('
                             + ', '.join(f'{r}:{e}' for r, e in sorted(teste)) + ')')
        cadastro = [c for c in cadastro if (c['rede'], str(c['estação'])) not in teste]
    else:                                                                      # [22/12/2026, item (27)]
        out['avisos'].append("estações de teste: nenhuma das de regras['estações_de_teste'] está no cadastro; confira os "
                             'códigos e as operadoras')

    # ---- 1. coordenada (§2b.2 item 1), pela chave (rede, código)
    coords = {(c['rede'], c['estação']): c for c in coordenadas or []}
    sem = sorted({(c['rede'], c['estação']) for c in cadastro} - set(coords))
    if sem:
        out['parada'] = (f'coordenada: {len(sem)} estação(ões) sem a conferência de "dentro do Brasil" e da distância '
                         f'à divisa: {", ".join(f"{r}:{e}" for r, e in sem[:20])}')
        return None
    chaves = [(c['rede'], c['estação']) for c in cadastro]
    adm = coordenada([coords[k] for k in chaves], regras)
    out['etapas']['coordenada'] = adm
    ficam = {k for k, a in zip(chaves, adm) if a['admitida']}
    cadastro = [c for c in cadastro if (c['rede'], c['estação']) in ficam]
    return {'cadastro': cadastro, 'ficam': ficam, 'guardada': guardada, 'guard_chaves': guard_chaves, 'por_chave': por_chave,
            'ident': ident}


def tira_gemeas(ab, regras, out):
    """[22/12/2026, item (23)] RG-6: as gêmeas a até 1 km das guardadas saem da grade (de ab['ficam'] e ab['cadastro'])."""
    gem = _gemeas(ab['cadastro'], {k: ab['por_chave'][k] for k in ab['guard_chaves']},
                  regras['rede_guardada']['distância_máxima_do_sítio_km'], regras['raio_da_terra_km'])
    out['etapas']['gêmeas_da_guardada'] = gem
    if gem:
        fora_g = {(g['rede'], g['estação']) for g in gem}
        out['avisos'].append(f'gêmeas da rede guardada (RG-6): {len(gem)} estação(ões) a até '
                             f'{regras["rede_guardada"]["distância_máxima_do_sítio_km"]:g} km de uma guardada saem da grade')
        ab['ficam'] -= {k for k in ab['ficam'] if (k[0], str(k[1])) in fora_g}
        ab['cadastro'] = [c for c in ab['cadastro'] if (c['rede'], c['estação']) in ab['ficam']]


def fase1(entradas, regras, etapas=None):
    """Saída: {'estado': 'completo' ou 'parado', 'parada': motivo ou None, 'etapas': {nome: saída}, 'avisos': [...],
    'dependências': [...]}."""
    E = dict(etapas) if etapas else _padrao()
    if etapas:
        faltam = [k for k in ('coordenada', 'duplicatas', 'deslocamento', 'qc', 'tamanho_mínimo', 'dobras',
                              'validação', 'decidir') if k not in E]
        if faltam:
            E.update({k: v for k, v in _padrao().items() if k in faltam})
    ent = copy.deepcopy(entradas)
    out = {'estado': 'parado', 'parada': None, 'etapas': {}, 'avisos': [], 'dependências': []}

    ab = abertura(ent['cadastro'], ent.get('coordenadas'), ent.get('guardada'), regras, E['coordenada'], out,
                  ent.get('postos_da_ANA_do_INMET'))
    if ab is None:
        return out
    ficam, cadastro, guardada, guard_chaves, ident = (ab[k] for k in ('ficam', 'cadastro', 'guardada', 'guard_chaves', 'ident'))
    diario = [l for l in ent['diario'] if (l['rede'], l['estação']) in ficam]
    vento = [v for v in (ent.get('vento_medido') or []) if (v['rede'], v['estação']) in ficam]

    # ---- 2. duplicatas e OD-2
    dup = E['duplicatas'](diario, cadastro, ent.get('fichas') or [], vento, regras)
    out['etapas']['duplicatas'] = dup
    n_dec = sum(1 for p in dup['pareamento'] if p.get('fonte_original') == A_DECIDIR)
    if n_dec:
        out['parada'] = f'OD-2: {n_dec} par(es) "A_DECIDIR" nas duplicatas; a rodada para antes de qc() até a decisão'
        return out
    tira = set()
    for r in dup['séries_retiradas']:
        for d in _dias(r['data_inicial'], r['data_final']):
            tira.add((r['estação'], r['rede'], r['variável'], d))
    diario = [l for l in diario if (l['estação'], l['rede'], l['variável'], l['data']) not in tira]

    # ---- [22/12/2026, item (23)] RG-6: as gêmeas a até 1 km das guardadas saem da grade
    tira_gemeas(ab, regras, out)
    if out['etapas']['gêmeas_da_guardada']:
        ficam, cadastro = ab['ficam'], ab['cadastro']
        diario = [l for l in diario if (l['rede'], l['estação']) in ficam]

    # ---- 3. janela do dia: as automáticas pela janela da escolha 1 ([21/12/2026, item (6)]) e o deslocamento
    if any(l['rede'] == AUTOMATICAS for l in diario):
        jan = ent.get('janela_das_automáticas')
        if not jan:
            out['parada'] = ("janela das automáticas: falta entradas['janela_das_automáticas'] (leitura_d39.py), ou está vazia; o "
                             'diário nominal não está na janela da escolha 1')
            return out
        saem = {(r['estação'], r['rede'], r['variável']) for r in dup['séries_retiradas']}
        diario = [l for l in diario if l['rede'] != AUTOMATICAS]
        novas = [l for l in jan if (l['rede'], l['estação']) in ficam
                 and (l['estação'], l['rede'], l['variável']) not in saem]
        minimo = regras['horas_mínimas_do_dia']                      # MH-1 (l.397-399), antes do deslocamento
        cheias = [l for l in novas if l['horas_com_dado'] is None or l['horas_com_dado'] >= minimo]
        if len(cheias) < len(novas):
            out['avisos'].append(f'janela das automáticas: {len(novas) - len(cheias)} valor(es) diário(s) com menos de '
                                 f'{minimo} horas com dado saem antes do deslocamento (MH-1)')
        diario += cheias
    for c in cadastro:                                                         # GQ-1 e RG-11 ([22/12/2026], item (27))
        c['guardada'] = (c['rede'], str(c['estação'])) in guard_chaves
    des = E['deslocamento'](diario, cadastro, regras)
    out['etapas']['deslocamento'] = des
    out['avisos'].extend(des.get('avisos') or [])
    diario = des['diario']

    # ---- do qc em diante, a estação é única: "rede|código" quando o código se repete entre redes (o qc devolve as
    # marcas só com a estação); coordenada, duplicatas e deslocamento usaram (rede, código) e os códigos do regras
    for l in diario:
        l['estação'] = ident(l['rede'], l['estação'])
    for c in cadastro:
        c['estação'] = ident(c['rede'], c['estação'])

    # ---- 4. qc, com a guardada marcada (acima, antes do deslocamento), e 5. tamanho mínimo
    marcas = E['qc'](diario, cadastro, regras)
    out['etapas']['qc'] = marcas
    tiram = set(regras['tamanho_mínimo']['ações_que_tiram_o_dia'])
    fora = set()
    for m in marcas:
        if m['ação'] in tiram:
            for d in _dias(m['data_inicial'], m['data_final']):
                fora.add((m['estação'], m['variável'], d))
    tam = E['tamanho_mínimo'](diario, marcas, regras)
    out['etapas']['tamanho_mínimo'] = tam
    entra = {(t['estação'], t['variável']) for t in tam if t['entra_na_grade']}
    limpo = [l for l in diario if (l['estação'], l['variável'], l['data']) not in fora
             and (l['estação'], l['variável']) in entra]

    # ---- 6. dobras com a guardada dada
    dob = E['dobras'](cadastro, guardada, regras)
    out['etapas']['dobras'] = dob

    # ---- 7. validação por concorrente e decisão
    erros, val = [], []
    for c in regras['concorrentes']:
        dv = [l for l in limpo if l['variável'] == c['variável']]
        s = E['validação'](dv, cadastro, dob, c['variável'], c['nome'], c['método'], c['candidatos'], regras,
                           'blocos')
        val.append({'variável': c['variável'], 'nome': c['nome'], 'saída': s})
        erros.extend(s['erros'])
    out['etapas']['validação'] = val
    out['etapas']['decidir'] = E['decidir'](erros, regras)
    out['estado'] = 'completo'
    return out
