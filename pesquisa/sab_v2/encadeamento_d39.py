"""Encadeamento das etapas da fase 1 do D39: coordenada → duplicatas → janela (deslocamento) → qc → tamanho mínimo →
limites (dobras com a rede guardada dada) → validação cruzada e decisão.

[21/12/2026] Item (3) da autorização do responsável de 21/12/2026 21:46:23 UTC: "Encadeamento das etapas do D39
(coordenada → duplicatas → janela → qc → tamanho → limites → validação), com a parada da OD-2 e a "guardada" como
entrada, sem o sorteio; rodando só com dados sintéticos; registro e diário". Escrito depois do teste
pesquisa/sab_v2/teste_encadeamento_d39.py (6 casos, rodado antes contra a função vazia).

Ordem e regras (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - §2b.2 item 1 (l.56-58): a estação entra se está dentro do Brasil ou a até 50 km da divisa (admissao_d39.coordenada);
    estação sem essa conferência faz a rodada parar (a geometria da divisa do IBGE não é desta função);
  - itens 2 e 3 da Emenda 3 (l.400-442) e OD-2 (l.435): duplicatas (duplicatas_d39.duplicatas); com par "A_DECIDIR",
    a rodada para antes de qc(); as séries retiradas (SR-1, l.611) saem do diário, nas datas da linha;
  - janela do dia e deslocamento (escolha 1, escolha 2, DS-1 e as notas de 21/12; deslocamento_d39.deslocamento): só a
    precipitação muda; os trechos "defasagem" saem;
  - itens 4 a 9 (qc_d39.qc), com a rede guardada marcada no cadastro ('guardada'), e item 10 (tamanho mínimo,
    admissao_d39.tamanho_minimo): os dias com as ações de regras['tamanho_mínimo']['ações_que_tiram_o_dia'] saem, e
    a (estação, variável) que não atinge o tamanho mínimo fica fora da grade;
  - RG-11 e DB-3 (limites_d39.dobras) com a rede guardada dada na entrada (no formato da saída de rede_guardada();
    o sorteio, RG-4 com a semente 20261219, não é desta função);
  - VA-1 e IN-2: validação cruzada por concorrente de regras['concorrentes'] (cv_d39.validacao_cruzada, blocos) e
    decisão (limites_d39.decidir), com a referência de nome 'referência'.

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
  ⚠ janela das automáticas: a leitura (leitura_d39.py) entrega a precipitação das automáticas de 12 a 12 UTC (cache
    do M1) e não as horas; a janela de 10 a 10 UTC da escolha 1 depende do rótulo da hora (escolha 9, não fixada) e
    fica em 'dependências'; o encadeamento não para por ela.
  ⚠ séries retiradas e marcas: tiram os dias de data_inicial a data_final, inclusive, da (estação, variável) da linha.
  ⚠ cada etapa pode ser trocada por `etapas` (o teste usa etapas de teste); sem a troca, usa os módulos do D39.
  ⚠ outras etapas do D39 que ainda dependem de escolha ou do Earth Engine (altitude SRTM, ilhas, satélite, normais na
    grade, Angström e vento) e a validação "uma estação de fora" (§3 passo 6, l.118; a decisão da IN-2 é por blocos)
    não estão no encadeamento; entram com passo próprio.
  ⚠ [revisão de 21/12] antes de uma rodada real, a escolha 9 (rótulo da hora das automáticas) tem de estar fixada,
    ou a dependência da janela das automáticas tem de virar parada.
Só a biblioteca padrão (e os módulos do D39). Sem Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.
"""
import copy
from datetime import timedelta

PRECIPITACAO = 'precipitação'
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

    # ---- estação única: "rede|código" quando o código se repete entre redes
    redes_por_cod = {}
    for c in ent['cadastro']:
        redes_por_cod.setdefault(str(c['estação']), set()).add(c['rede'])
    repetidos = {k for k, v in redes_por_cod.items() if len(v) > 1}
    if repetidos:
        out['avisos'].append(f'códigos repetidos entre redes ({len(repetidos)}): a estação passa a "rede|código" em '
                             'todas as etapas (⚠)')

    def ident(rede, est):
        return f'{rede}|{est}' if repetidos else est

    rede_de = {str(c['estação']): c['rede'] for c in ent['cadastro']}
    guard = set()
    for g in (ent.get('guardada') or {}).get('guardados', []):
        for x in g['estações']:
            if '|' in str(x):
                guard.add(x)
            elif str(x) in repetidos:
                raise ValueError(f'guardada: o código {x} se repete entre redes; dê a estação como "rede|código"')
            else:
                guard.add(ident(rede_de.get(str(x), ''), x) if str(x) in rede_de else x)
    guardada = {'guardados': [{'estações': sorted(guard)}]} if guard else {'guardados': []}

    # ---- 1. coordenada (§2b.2 item 1), pela chave (rede, código)
    coords = {(c['rede'], c['estação']): c for c in ent.get('coordenadas') or []}
    sem = sorted({(c['rede'], c['estação']) for c in ent['cadastro']} - set(coords))
    if sem:
        out['parada'] = (f'coordenada: {len(sem)} estação(ões) sem a conferência de "dentro do Brasil" e da distância '
                         f'à divisa: {", ".join(f"{r}:{e}" for r, e in sem[:20])}')
        return out
    chaves = [(c['rede'], c['estação']) for c in ent['cadastro']]
    adm = E['coordenada']([coords[k] for k in chaves], regras)
    out['etapas']['coordenada'] = adm
    ficam = {k for k, a in zip(chaves, adm) if a['admitida']}
    diario = [l for l in ent['diario'] if (l['rede'], l['estação']) in ficam]
    cadastro = [c for c in ent['cadastro'] if (c['rede'], c['estação']) in ficam]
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

    # ---- 3. janela do dia: deslocamento na precipitação
    if any(l['rede'] == 'INMET automática' and l['variável'] == PRECIPITACAO for l in diario):
        out['dependências'].append('janela das automáticas: a precipitação vem de 12 a 12 UTC da leitura; a janela de 10 '
                                   'a 10 UTC da escolha 1 depende do rótulo da hora (escolha 9)')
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

    # ---- 4. qc, com a guardada marcada, e 5. tamanho mínimo
    for c in cadastro:
        c['guardada'] = c['estação'] in guard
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
