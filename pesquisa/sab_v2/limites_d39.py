"""Limites do §3 do D39 (Angström, conversão do vento, interpolação, rede guardada e regra de decisão).

[20/12/2026] Código escrito a partir das seis funções vazias de 16/12/2026 (SHA-256 7a283c9a…, PROTOCOLO_D39 l.675),
pelo "pode" do responsável de 20/12/2026 12:10:56 UTC ("Escrever e rodar"), pela IF-1 (PROTOCOLO_D39 l.662) e pelas
escolhas da Emenda dos limites (l.577-686), que copiam as escolhas do §7 e do §8 do
pesquisa/resultados_d39/RASCUNHO_LIMITES_S3_D39.md:
  - rede guardada: RG-1, RG-4, RG-6, RG-9, RG-11, RG-14, AR-3, OS-2, SD-1, RE-1, TS-1, EG-1 e TX-1;
  - dobras da validação cruzada: DB-3, BB-1 e GD-1;
  - Angström das convencionais: AN-1, AN-4, AN-6, AN-8, AN-10, RA-1 e PC-1;
  - conferência da conversão do vento para 2 m: VC-1, VC-4 e VS-1 (a conversão é a da escolha 7-1, eq. 47 da FAO-56);
  - interpolação: IDW e ADW como o autor, com GE-1, CH-1, MN-1, EV-1, ZD-1, MP-1, DN-1, CD-1, ME-1, PQ-1, DT-1 e o IDW
    com altitude nas temperaturas máxima e mínima do ar;
  - regra de decisão: IN-2, IN-4, HF-1 e IH-1;
  - [22/12/2026] satélite na precipitação: MS-1 (nota datada no fim do PROTOCOLO_D39; IN-8, HF-1) com a VZ-1 (a), pelo
    "pode" de 22/12/2026 14:17:25 UTC, item (E); teste pesquisa/sab_v2/teste_satelite_ms1_d39.py. Chave
    regras['decisão']['satélite'] = {'variável', 'método'} (não é a regras['satélite'] da PS-1/VZ-1 do satelite_d39); sem
    ela, o satélite é comparado como concorrente comum. A ordem do empate é a de regras['concorrentes'] (§3, passo 5).
    O encadeamento ainda não passa os marcados nem essa chave: é passo próprio.
  - [24/12/2026] as leituras da IH-1 (l.611: "blocos de 1° e 4° e o p de Benjamini e Hochberg só como leitura, com a decisão
    que muda marcada"), pelo "pode" de 24/12/2026 07:41:11 UTC, passo 3; teste pesquisa/sab_v2/teste_ih1_leituras_d39.py,
    escrito antes. Só acrescentam colunas à saída do decidir(); regra, margens e sementes não mudam.
Mesmo `cadastro` e mesmo `regras` da IT-1; cada número e cada semente vêm do `regras`, nada embutido. O teste
pesquisa/sab_v2/teste_limites_d39.py (SHA-256 3349bc18…, 31 casos, l.673) é o oráculo e o formato das entradas e das
saídas segue o cabeçalho dele. Só a biblioteca padrão do Python. SEM Earth Engine, sem rede, sem gravar nada. Nenhuma
função muda a entrada.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ ordem OC-1 dos códigos = ordem dos bytes em UTF-8 (dígitos antes das maiúsculas, maiúsculas antes das minúsculas).
  ⚠ região (RE-1): sempre pela UF do cadastro (normalizada; sigla → nome; nome → região); sem UF reconhecida, a região
    da estação com UF mais próxima pela haversine; a coluna 'região' do cadastro só vale se nenhuma estação tiver UF.
  ⚠ sítio (RG-6 e GD-1): ligação em cadeia com distância haversine ≤ 1 km, entre as estações que entram (no sorteio,
    sem SONDA, LABREN e BSRN; nas dobras, só as da grade).
  ⚠ TS-1: um ano civil conta quando os dias com valor de uma variável do ar chegam ao mínimo do `regras` para 365 ou
    366 dias; a estação atende quando uma variável do ar tem pelo menos o número de anos civis do `regras` assim
    contados; o sítio é "com alguma variável do ar" se uma estação dele atende.
  ⚠ AR-3: a conta ⌊fração × n + meia unidade⌋ é feita em decimal exato (sem erro de ponto flutuante).
  ⚠ RE-1: no empate de distância à estação com UF mais próxima, vale a primeira na ordem OC-1.
  ⚠ Angström: a região do par vem da entrada (coluna 'região' dos pares), não da RE-1. O par vale (AN-4) com distância ≤ 1 km e o mínimo de dias em comum aprovados no QC nas duas séries,
    contado no par inteiro; os pares da célula são os pares válidos da região com dia aprovado naquele mês; 'dias' são
    os dias aprovados desses pares no mês, também na célula genérica. Se todos os n/N da célula forem iguais (a reta
    não se ajusta), a célula fica com os genéricos e o aviso, mesmo com 3 ou mais pares.
  ⚠ AN-10: só sai linha de conferência nas células com par válido; a linha 'calibrado' só nas células calibradas. No
    "deixando um par de fora", o par é previsto pela reta dos outros pares da célula; se os outros ficarem abaixo do
    mínimo de pares, a previsão usa os genéricos (como a célula ficaria sem o par).
  ⚠ vento: a razão medida da região é Σ velocidade a 2 m ÷ Σ velocidade na outra altura, em todos os dias dos pares
    da região; o fator da eq. 47 da região é a média dos fatores dos pares pesada pela Σ velocidade na outra altura (com
    um par, é o fator dele); a região do par é a da estação a 2 m; o IC é percentil (linear entre os sorteios ordenados)
    de sorteios de anos civis com reposição, o mesmo número de anos que a região tem.
  ⚠ interpolar: a vizinha a distância zero é a de mesmas coordenadas arredondadas às casas do `regras`; no IDW e no ADW
    com altitude, o ajuste vale também para ela; com uma só vizinha, o ADW usa a = 0.
  ⚠ decidir: o RMSE de cada estação, no concorrente e na referência, só nos pares (estação, data) que os dois têm
    (D39 l.186, "nos mesmos pontos e dias para os concorrentes"); estação sem dia em comum fica fora; [21/12/2026] concorrente sem nenhum dia em comum com a referência (escolha do responsável de 21/12/2026 17:03:32 UTC): entra na família de Holm com p = 1, diferença e IC vazios (None), veredito 'referência' e a chave 'aviso'; o p usa (sorteios ≥ 0 + 1) e (sorteios ≤ 0 + 1)
    sobre (sorteios + 1), o menor dos dois vezes 2, no máximo 1; o veredito 'troca' pede o IC superior < 0 e o p de
    Holm < alfa; o bloco de 2° é (⌊latitude ÷ 2⌋, ⌊longitude ÷ 2⌋) em decimal exato com as casas da BB-1.
  ⚠ [24/12/2026] leituras da IH-1: em cada uma, a decisão inteira é refeita trocando uma coisa só (o bloco de 1° ou de 4°, com
    o Holm refeito na mesma família; ou o p de Benjamini e Hochberg no lugar do Holm, com o bloco de 2°), a IN-4 inclusive; os
    blocos usam a mesma semente e o mesmo número de sorteios; o adversário do satélite é o mesmo, porque a diferença não
    depende do bloco; 'muda_com' traz as leituras em que o veredito seria outro.
"""
import hashlib
import math
import random
import statistics
import unicodedata
from datetime import date
from decimal import Decimal, ROUND_FLOOR
from fractions import Fraction


# ------------------------------------------------------------------------------------------------ ajudas
def _registros(x):
    if hasattr(x, 'to_dict'):
        x = x.to_dict('records')
    return [dict(r) for r in x]


def _vazio(v):
    """[21/12/2026] Ausente: None, float NaN (o vazio de uma tabela do pandas) e o texto '' ou 'nan' (de um CSV lido como
    texto ou de um .astype(str)), sem diferença de maiúsculas e de espaços nas pontas. Só a grafia do ausente; nenhuma
    regra muda (risco do "nan", etapa 5 da varredura de 21/12/2026)."""
    if v is None:
        return True
    if isinstance(v, float):
        return math.isnan(v)
    return isinstance(v, str) and v.strip().lower() in ('', 'nan')


def _oc1(codigos):
    return sorted(codigos, key=lambda c: str(c).encode('utf-8'))


def _haversine(a, b, raio):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * raio * math.asin(min(1.0, math.sqrt(h)))


def _azimute(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    d = lo2 - lo1
    return math.atan2(math.sin(d) * math.cos(la2), math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(d))


def _piso(x, casas, divisor=1):
    q = Decimal(1).scaleb(-casas)
    v = Decimal(repr(float(x))).quantize(q) / Decimal(repr(divisor))
    return int(v.to_integral_value(rounding=ROUND_FLOOR))


def _percentil(xs, q):
    s = sorted(xs)
    if len(s) == 1:
        return s[0]
    h = (len(s) - 1) * q
    i = int(math.floor(h))
    if i + 1 >= len(s):
        return s[-1]
    return s[i] + (h - i) * (s[i + 1] - s[i])


def _normaliza(txt):
    t = unicodedata.normalize('NFKD', str(txt))
    return ''.join(c for c in t if not unicodedata.combining(c)).upper().strip()


def _regioes(cadastro, regras):
    """RE-1: região de cada estação pela UF (normalizada, sigla → nome, nome → região); sem UF, a da mais próxima."""
    uf = regras['uf']
    raio = regras['raio_da_terra_km']
    pela_uf = {}
    for e in cadastro:
        if e.get('UF') is None:
            continue
        n = _normaliza(e['UF'])
        n = uf['siglas'].get(n, n)
        if n in uf['UF_REG']:
            pela_uf[e['estação']] = uf['UF_REG'][n]
    out = {}
    com_uf = [e for e in cadastro if e['estação'] in pela_uf]
    for e in cadastro:
        c = e['estação']
        if c in pela_uf:
            out[c] = pela_uf[c]
        elif com_uf:
            p = (float(e['latitude']), float(e['longitude']))
            o = min(com_uf, key=lambda x: (_haversine(p, (float(x['latitude']), float(x['longitude'])), raio),
                                           str(x['estação']).encode('utf-8')))
            out[c] = pela_uf[o['estação']]
        else:
            out[c] = e.get('região')
    return out


def _sitios(estacoes, limite_km, raio):
    """RG-6 / GD-1: estações a ≤ limite ligadas em cadeia; cada sítio em ordem OC-1, os sítios em ordem do 1º código."""
    cods = [e['estação'] for e in estacoes]
    pos = {e['estação']: (float(e['latitude']), float(e['longitude'])) for e in estacoes}
    pai = {c: c for c in cods}

    def raiz(c):
        while pai[c] != c:
            pai[c] = pai[pai[c]]
            c = pai[c]
        return c
    for i, a in enumerate(cods):
        for b in cods[i + 1:]:
            if _haversine(pos[a], pos[b], raio) <= limite_km:
                ra, rb = raiz(a), raiz(b)
                if ra != rb:
                    pai[rb] = ra
    grupos = {}
    for c in cods:
        grupos.setdefault(raiz(c), []).append(c)
    return sorted((_oc1(g) for g in grupos.values()), key=lambda g: str(g[0]).encode('utf-8'))


def _guardadas(guardada):
    out = set()
    for s in _registros((guardada or {}).get('guardados', [])):
        out.update(s['estações'])
    return out


# ================================================================================================ rede_guardada
def rede_guardada(cadastro, regras):
    """Sorteio da rede guardada (D39 l.80 e l.121; RG-1, RG-4, RG-6, RG-9, RG-14, AR-3, OS-2, SD-1, RE-1, TS-1, EG-1, TX-1).

    Saída: {'estratos': os 10 (região × tipo) com n e g, 'guardados': [{'região', 'tipo', 'estações', 'texto',
    'sha256'}]}.
    """
    rg = regras['rede_guardada']
    raio = regras['raio_da_terra_km']
    cad = [dict(e) for e in cadastro if e.get('rede') not in rg['redes_fora_do_sorteio']]     # RG-14
    regiao = _regioes(cad, regras)                                                              # RE-1
    por_cod = {e['estação']: e for e in cad}
    so_p, com_ar = rg['tipos']
    tm = rg['tamanho_mínimo_do_ar']

    def tem_ar(e):                                                                              # TS-1 (DA4-1)
        for var in rg['variáveis_do_ar']:
            anos_ok = 0
            dv = e.get('dias_com_valor_por_ano')                                    # [21/12/2026] _vazio
            for ano, dias in (({} if _vazio(dv) else dv or {}).get(var) or {}).items():
                ano = int(ano)
                n_ano = (date(ano + 1, 1, 1) - date(ano, 1, 1)).days
                minimo = tm['dias_em_ano_de_366'] if n_ano == 366 else tm['dias_em_ano_de_365']
                if dias is not None and dias >= minimo:
                    anos_ok += 1
            if anos_ok >= tm['anos_civis']:
                return True
        return False

    sitios = _sitios(cad, rg['distância_máxima_do_sítio_km'], raio)                           # RG-6
    est = {(r, t): [] for r in regras['regiões'] for t in rg['tipos']}
    for s in sitios:
        tipo = com_ar if any(tem_ar(por_cod[c]) for c in s) else so_p                           # TS-1
        cont = {}
        for c in s:
            cont[regiao[c]] = cont.get(regiao[c], 0) + 1
        mx = max(cont.values())
        r = next(regiao[c] for c in s if cont[regiao[c]] == mx)                                # SD-1 (s em OC-1)
        texto = rg['separador_da_chave'].join(s) + rg['separador_da_chave'] + str(rg['semente'])  # OS-2 e TX-1
        sha = hashlib.sha256(texto.encode('utf-8')).hexdigest()
        est.setdefault((r, tipo), []).append({'estações': list(s), 'texto': texto, 'sha256': sha})
    estratos, guardados = [], []
    for r in regras['regiões']:
        for t in rg['tipos']:
            ss = sorted(est[(r, t)], key=lambda x: (x['sha256'], x['texto'].encode('utf-8')))
            n = len(ss)
            if n < rg['n_mínimo_para_guardar']:                                                 # AR-3 e EG-1
                g = 0
            else:
                g = max(rg['mínimo_de_guardados_se_n_ao_menos_2'],
                        math.floor(Fraction(str(rg['fração'])) * n + Fraction(str(rg['meia_unidade_do_arredondamento']))))
            estratos.append({'região': r, 'tipo': t, 'n': n, 'g': g})
            for x in ss[:g]:
                guardados.append({'região': r, 'tipo': t, 'estações': x['estações'], 'texto': x['texto'],
                                  'sha256': x['sha256']})
    return {'estratos': estratos, 'guardados': guardados}


# ================================================================================================ dobras
def dobras(cadastro, guardada, regras):
    """Dobras da validação cruzada por blocos de 1° (D39 l.118; DB-3, BB-1 e GD-1).

    Saída: {'grupo': {estação: 0..9}, 'sítios': [[códigos], ...]} (só estações da grade).
    """
    rd = regras['dobras']
    fora = _guardadas(guardada)
    # [22/12/2026] item (E): "fora da grade" é chave própria (uma rede pode sair só do sorteio, como o GHCN-Daily, escolha
    # (A1), D39 l.774); sem ela, vale a lista do sorteio, como antes (RG-14: SONDA, LABREN e BSRN fora dos dois)
    # ⚠ estar na grade não é ter passado: a camada B só entra se passar no teste dela (D39 l.77 e l.741); na grade só da
    # camada A, a rede da camada B vai em 'redes_fora_da_grade'. A chave é por rede, não por camada
    redes_fora = rd.get('redes_fora_da_grade')
    if redes_fora is None:
        redes_fora = regras['rede_guardada']['redes_fora_do_sorteio']
    grade = [dict(e) for e in cadastro if e['estação'] not in fora and e.get('rede') not in redes_fora]   # RG-11, RG-14
    casas = rd['casas_decimais_da_coordenada']
    grupo = {}
    for e in grade:                                                                             # DB-3 com o bloco da BB-1
        b = _piso(e['latitude'], casas) + rd['peso_da_longitude'] * _piso(e['longitude'], casas)
        grupo[e['estação']] = b % rd['número_de_grupos']
    sitios = _sitios(grade, rd['distância_máxima_do_sítio_km'], regras['raio_da_terra_km'])    # GD-1
    return {'grupo': grupo, 'sítios': sitios}


# ================================================================================================ angstrom
def _reta(xs, ys):
    """RA-1: mínimos quadrados ordinários com intercepto, sem pesos."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0:
        return None
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    return my - b * mx, b


def angstrom(pares, guardada, regras):
    """Calibração de Angström das convencionais (D39 l.106-107; AN-1, AN-4, AN-6, AN-8, AN-10, RA-1, PC-1).

    Saída: {'células': as 60 (região × mês) com a, b, pares, dias e aviso; 'conferência': viés e RMSE (MJ m⁻² d⁻¹ e %)
    do calibrado e do genérico, um par de fora}.
    """
    ra = regras['angstrom']
    fora = _guardadas(guardada)
    a_g, b_g = ra['a_genérico'], ra['b_genérico']
    por_par = {}
    for p in _registros(pares):
        if p['convencional'] in fora or p['automática'] in fora:                                # RG-11
            continue
        por_par.setdefault((p['convencional'], p['automática']), []).append(p)
    validos = {}
    for k, linhas in por_par.items():
        if any(float(l['distância_km']) > ra['distância_máxima_do_par_km'] for l in linhas):   # AN-4
            continue
        ok = [l for l in linhas if l['qc_convencional'] and l['qc_automática']]                 # AN-6
        if len(ok) >= ra['dias_em_comum_mínimos']:
            validos[k] = ok
    celulas, conferencia = [], []
    for r in regras['regiões']:
        for m in range(1, ra['meses'] + 1):
            dias = {k: [(float(l['insolação_h']) / float(l['N_h']), float(l['Rs_MJ_m2_d']), float(l['Ra_MJ_m2_d']))
                        for l in ls if l['região'] == r and l['data'].month == m]
                    for k, ls in validos.items()}
            dias = {k: v for k, v in dias.items() if v}
            n_dias = sum(len(v) for v in dias.values())

            def ajusta(ks):
                if len(ks) < ra['pares_mínimos_por_célula']:                                    # AN-8
                    return None
                xs = [x for k in ks for x, _rs, _ra in dias[k]]
                ys = [rs / rr for k in ks for _x, rs, rr in dias[k]]
                return _reta(xs, ys)
            coef = ajusta(sorted(dias))
            if coef is None:
                celulas.append({'região': r, 'mês': m, 'a': a_g, 'b': b_g, 'pares': len(dias), 'dias': n_dias,
                                'aviso': 'Angström genérico'})
            else:
                celulas.append({'região': r, 'mês': m, 'a': coef[0], 'b': coef[1], 'pares': len(dias),
                                'dias': n_dias, 'aviso': ''})
            if not dias:
                continue

            def linha(nome, erros, medidos):                                                     # AN-10 e PC-1
                vies = sum(erros) / len(erros)
                rmse = math.sqrt(sum(e * e for e in erros) / len(erros))
                base = sum(medidos) / len(medidos)
                conferencia.append({'região': r, 'mês': m, 'coeficiente': nome, 'viés_MJ_m2_d': vies,
                                    'viés_pct': vies / base * 100.0, 'rmse_MJ_m2_d': rmse,
                                    'rmse_pct': rmse / base * 100.0})
            medidos = [rs for k in sorted(dias) for _x, rs, _ra in dias[k]]
            if coef is not None:
                erros = []
                for k in sorted(dias):
                    c = ajusta([o for o in sorted(dias) if o != k]) or (a_g, b_g)
                    erros += [(c[0] + c[1] * x) * rr - rs for x, rs, rr in dias[k]]
                linha('calibrado', erros, medidos)
            linha('genérico', [(a_g + b_g * x) * rr - rs for k in sorted(dias) for x, rs, rr in dias[k]], medidos)
    return {'células': celulas, 'conferência': conferencia}


# ================================================================================================ vento
def vento(pares, cadastro, guardada, regras):
    """Conferência da conversão da velocidade do vento para 2 m (D39 l.108-109; VC-1, VC-4, VS-1; escolha 7-1).

    Saída: {'regiões': as 5 com razão medida, fator da eq. 47, IC 95% e aviso; 'fora_do_vento': [códigos]}.
    """
    rv = regras['vento']
    cad = {e['estação']: dict(e) for e in cadastro}
    regiao = _regioes(list(cad.values()), regras)
    fora = _guardadas(guardada)

    def altura(c):                                                                              # VC-4
        e = cad.get(c, {})
        if not _vazio(e.get('altura_do_vento_m')):                                  # [21/12/2026] _vazio
            return float(e['altura_do_vento_m'])
        return rv['altura_da_ficha_da_rede_m'].get(e.get('rede'))
    fora_do_vento = _oc1([c for c in cad if altura(c) is None])

    def fator(z):                                                                               # eq. 47 (escolha 7-1)
        return rv['eq47_numerador'] / math.log(rv['eq47_coeficiente_da_altura'] * z - rv['eq47_subtraendo'])
    por_reg = {}
    for p in _registros(pares):
        e2, ez = p['estação_2m'], p['estação_z']
        if e2 in fora or ez in fora:                                                            # RG-11
            continue
        if float(p['distância_km']) > rv['distância_máxima_do_par_km']:                         # VC-1
            continue
        z = altura(ez)
        if z is None:
            continue
        por_reg.setdefault(regiao.get(e2), []).append((p['data'].year, float(p['velocidade_2m']),
                                                       float(p['velocidade_z']), fator(z)))
    rng = random.Random(rv['semente'])
    alfa = 1.0 - rv['nível_do_ic']
    out = []
    for r in regras['regiões']:
        ds = por_reg.get(r)
        if not ds:
            out.append({'região': r, 'razão_medida': None, 'fator_eq47': None, 'ic_inferior': None,
                        'ic_superior': None, 'aviso': 'conversão para 2 m não conferida com estações'})
            continue
        s2, sz = sum(d[1] for d in ds), sum(d[2] for d in ds)
        f = sum(d[3] * d[2] for d in ds) / sz
        anos = sorted({d[0] for d in ds})
        soma = {a: [0.0, 0.0] for a in anos}
        for a, u2, uz, _f in ds:
            soma[a][0] += u2
            soma[a][1] += uz
        razoes = []
        for _ in range(rv['sorteios']):                                                         # VS-1
            ss = [rng.choice(anos) for _a in anos]
            razoes.append(sum(soma[a][0] for a in ss) / sum(soma[a][1] for a in ss))
        out.append({'região': r, 'razão_medida': s2 / sz, 'fator_eq47': f,
                    'ic_inferior': _percentil(razoes, alfa / 2), 'ic_superior': _percentil(razoes, 1 - alfa / 2),
                    'aviso': ''})
    return {'regiões': out, 'fora_do_vento': fora_do_vento}


# ================================================================================================ interpolar
def interpolar(valores, pontos, metodo, parametros, regras):
    """Interpolação de um dia e uma variável (D39 l.110-116; IDW, ADW, IDW com altitude e ADW com altitude).

    Saída: [{'ponto', 'valor'}], valor None quando não há vizinha com dado (MN-1).
    """
    ri = regras['interpolação']
    raio = regras['raio_da_terra_km']
    var = parametros['variável']
    casas = ri['casas_decimais_da_coordenada']
    com_altitude = metodo.endswith('com altitude')
    adw = metodo.startswith('ADW')
    vs = [dict(v) for v in _registros(valores) if not _vazio(v.get('valor'))]          # [21/12/2026] _vazio
    out = []
    for p in _registros(pontos):
        pp = (float(p['latitude']), float(p['longitude']))

        def z(v):
            x = float(v['valor'])
            if com_altitude:                                                                    # IN-7 (i)
                x += (float(v['altitude']) - float(p['altitude'])) * ri['gradiente_C_por_m']
            return x
        if not vs:
            out.append({'ponto': p['ponto'], 'valor': None})                                    # MN-1
            continue
        zero = [v for v in vs if round(float(v['latitude']), casas) == round(pp[0], casas)
                and round(float(v['longitude']), casas) == round(pp[1], casas)]
        if zero:                                                                                # ZD-1
            out.append({'ponto': p['ponto'], 'valor': sum(z(v) for v in zero) / len(zero)})
            continue
        dist = [(_haversine(pp, (float(v['latitude']), float(v['longitude'])), raio), v) for v in vs]
        viz = sorted(dist, key=lambda t: (t[0], str(t[1]['estação']).encode('utf-8')))[:ri['vizinhas']]  # CH-1, EV-1
        if not adw:
            w = [1.0 / d ** ri['potência_do_idw'] for d, _v in viz]
        else:                                                                                   # ADW, GE-1, MP-1, DN-1
            dec, m = ri['decaimento_km'][var], ri['expoente_m'][var]                            # CD-1, ME-1, DT-1
            w0 = [math.exp(-m * d / dec) for d, _v in viz]
            az = [_azimute(pp, (float(v['latitude']), float(v['longitude']))) for _d, v in viz]
            w = []
            for k in range(len(viz)):
                num = sum(w0[l] * (1 - math.cos(az[k] - az[l])) for l in range(len(viz)) if l != k)
                den = sum(w0[l] for l in range(len(viz)) if l != k)
                w.append(w0[k] * (1 + (num / den if den > 0 else 0.0)))
        out.append({'ponto': p['ponto'], 'valor': sum(wk * z(v) for wk, (_d, v) in zip(w, viz)) / sum(w)})
    return out


# ================================================================================================ decidir
def _ih1(dif, pos, casas, rd, graus=None):
    """IH-1: diferença mediana por estação, IC 95% e p por blocos de 2° (mesma semente em cada comparação); `graus`: outro
    tamanho de bloco, só para as leituras."""
    graus = rd['bloco_graus'] if graus is None else graus
    rng = random.Random(rd['semente'])
    alfa = 1.0 - rd['nível_do_ic']
    um = rd['soma_no_numerador_e_no_denominador_do_p']
    blocos = {}
    for st in sorted(dif):                                                              # IH-1: blocos de 2°
        la, lo = pos(st)
        b = (_piso(la, casas, graus), _piso(lo, casas, graus))
        blocos.setdefault(b, []).append(dif[st])
    chaves = sorted(blocos)
    obs = statistics.median([x for b in chaves for x in blocos[b]])
    meds = []
    for _ in range(rd['sorteios']):
        ss = [rng.choice(chaves) for _b in chaves]
        meds.append(statistics.median([x for b in ss for x in blocos[b]]))
    n = len(meds)
    acima = (sum(1 for x in meds if x >= 0) + um) / (n + um)
    abaixo = (sum(1 for x in meds if x <= 0) + um) / (n + um)
    p = min(1.0, 2.0 * min(acima, abaixo))
    return {'diferença': obs, 'ic_inferior': _percentil(meds, alfa / 2), 'ic_superior': _percentil(meds, 1 - alfa / 2), 'p': p}


def _holm(ps):
    """p de Holm de cada comparação da família (HF-1)."""
    out, mx = [None] * len(ps), 0.0
    for j, i in enumerate(sorted(range(len(ps)), key=lambda i: ps[i])):
        mx = max(mx, min(1.0, (len(ps) - j) * ps[i]))
        out[i] = mx
    return out


def _bh(ps):
    """p de Benjamini e Hochberg (1995) de cada comparação da família (só leitura; o mesmo do d37_aprovacao.bh)."""
    out, mn = [None] * len(ps), 1.0
    ordem = sorted(range(len(ps)), key=lambda i: ps[i])
    for j in range(len(ps) - 1, -1, -1):
        mn = min(mn, ps[ordem[j]] * len(ps) / (j + 1))
        out[ordem[j]] = mn
    return out


def _vereditos(linhas, var, regras):
    """IN-2 (IC inteiro do lado bom e p de Holm < alfa) e IN-4 (4-A) nas linhas da família, no lugar."""
    for x in linhas:
        troca = x['ic_superior'] is not None and x['ic_superior'] < 0 and x['p_holm'] < regras['decisão']['alfa_do_holm']
        x['veredito'] = 'troca' if troca else ('sem troca' if 'adversário' in x else 'referência')
    _uma_so_troca(linhas, var, regras)                                                           # IN-4 (4-A)


def _leituras_ih1(linhas, dos_blocos, var, regras):
    """[24/12/2026] Leituras da IH-1: a mesma decisão com blocos de 1° e de 4° e com o p de Benjamini e Hochberg no lugar do
    Holm. `dos_blocos`: {graus: [conta de cada linha]}. Só acrescenta colunas; o veredito não muda. 'muda_com' marca a
    mudança do veredito da linha; nem sempre muda o que entra na grade."""
    def refeita(contas, ajusta):
        copia = [{**{k: v for k, v in x.items() if k in ('variável', 'concorrente', 'adversário')}, **c}
                 for x, c in zip(linhas, contas)]
        for x, p in zip(copia, ajusta([x['p'] for x in copia])):
            x['p_holm'] = p
        _vereditos(copia, var, regras)
        return copia

    muda = [[] for _x in linhas]
    for g, contas in dos_blocos.items():
        for i, y in enumerate(refeita(contas, _holm)):
            linhas[i].update({f'{k}_bloco_{g:g}': y[k] for k in ('ic_inferior', 'ic_superior', 'p', 'p_holm', 'veredito')})
            if y['veredito'] != linhas[i]['veredito']:
                muda[i].append(f'bloco de {g:g}°')
    for i, y in enumerate(refeita([{k: x[k] for k in ('diferença', 'ic_inferior', 'ic_superior', 'p')} for x in linhas], _bh)):
        linhas[i].update({'p_bh': y['p_holm'], 'veredito_bh': y['veredito']})
        if y['veredito'] != linhas[i]['veredito']:
            muda[i].append('Benjamini e Hochberg')
    for x, m in zip(linhas, muda):
        x['muda_com'] = m


def _satelite(regras, conc_por_var, marcados):
    """(variável, método) do satélite (MS-1), ou (None, None) sem a chave; confere o uso."""
    sat = regras['decisão'].get('satélite')
    if sat is None:
        if marcados is not None:
            raise ValueError("marcados da VZ-1 sem a chave 'satélite' nas regras")
        return None, None
    var, met = sat['variável'], sat['método']
    if marcados is None:
        raise ValueError('satélite sem os estação × mês marcados da VZ-1 (lista vazia, se não houver)')
    if not any(x['variável'] == var and x['nome'] == met for x in regras['concorrentes']):
        raise ValueError(f'satélite {met} fora de regras["concorrentes"] da {var}')
    for v, conc in conc_por_var.items():
        if v != var and met in conc:
            raise ValueError(f'{met} é o satélite e só vale na {var}: apareceu em {v}')
    return var, met


def _nucleo(conc_por_var, dif, pos, regras, marcados):
    """A decisão, com a conta por estação vinda de fora: dif(var, a, b) = {estação: RMSE(a) − RMSE(b)} nos dias em comum
    (sem os marcados da VZ-1 quando `a` é o satélite); pos(var, estação) = (latitude, longitude).

    [22/12/2026] MS-1 (nota datada no fim do PROTOCOLO_D39): o satélite é comparado uma vez, com o método sem satélite de
    menor diferença de RMSE no Brasil pela conta da IH-1 (a referência conta, com 0; vale mesmo sem ter passado; empate:
    a referência e depois a ordem de regras['concorrentes']); entra só com o IC inteiro do lado bom e p de Holm < alfa;
    a família da precipitação tem os concorrentes sem satélite contra a referência mais essa comparação; satélite sem
    dia para comparar entra com p = 1; a comparação dele com a referência sai só como leitura.

    [24/12/2026] Ao lado de cada comparação saem as leituras da IH-1 (_leituras_ih1): blocos de 1° e 4° e o p de Benjamini e
    Hochberg, com 'muda_com' dizendo em quais delas o veredito seria outro. Elas não mudam o veredito.
    """
    rd = regras['decisão']
    casas = regras['dobras']['casas_decimais_da_coordenada']
    var_sat, met_sat = _satelite(regras, conc_por_var, marcados)
    vazio = {'diferença': None, 'ic_inferior': None, 'ic_superior': None, 'p': 1.0}
    out = []
    for var in sorted(conc_por_var):
        dos_blocos = {g: [] for g in rd['blocos_de_leitura_graus']}

        def conta(a, b, var=var, na_familia=True):
            d = dif(var, a, b)
            if na_familia:                                                                       # leituras da IH-1
                for g, xs in dos_blocos.items():
                    xs.append(_ih1(d, lambda st: pos(var, st), casas, rd, g) if d else vazio)
            return _ih1(d, lambda st: pos(var, st), casas, rd) if d else None
        satelite = var == var_sat
        linhas, medianas = [], {}
        for c in sorted(conc_por_var[var]):
            if satelite and c == met_sat:
                continue
            r = conta(c, 'referência')
            if r is None:  # [21/12/2026] escolha do responsável (17:03:32 UTC, item (2)): sem nenhum dia em comum
                linhas.append({'variável': var, 'concorrente': c, **vazio,
                               'aviso': 'sem nenhum dia em comum com a referência: entra na família de Holm com p = 1'})
                continue
            medianas[c] = r['diferença']
            linhas.append({'variável': var, 'concorrente': c, **r})
        leitura = None
        if satelite:
            ordem = [x['nome'] for x in regras['concorrentes'] if x['variável'] == var]
            fora = [c for c in conc_por_var[var] if c != met_sat and c not in ordem]
            if fora:
                raise ValueError(f'concorrente fora de regras["concorrentes"]: {fora}')
            adv, melhor = 'referência', 0.0
            for c in ordem:
                if c in medianas and medianas[c] < melhor:
                    adv, melhor = c, medianas[c]
            r = conta(met_sat, adv)
            linha = {'variável': var, 'concorrente': met_sat, 'adversário': adv, **(r or vazio)}
            if r is None:
                linha['aviso'] = 'satélite sem nenhum dia para comparar: entra na família de Holm com p = 1'
            linhas.append(linha)
            leitura = {'variável': var, 'concorrente': met_sat, 'adversário': 'referência',
                       **(conta(met_sat, 'referência', na_familia=False) or vazio), 'p_holm': None, 'veredito': 'só leitura',
                       'leitura': True}
        for x, p in zip(linhas, _holm([x['p'] for x in linhas])):                                 # Holm na família HF-1
            x['p_holm'] = p
        _vereditos(linhas, var, regras)                                                          # IN-2 e IN-4 (4-A)
        _leituras_ih1(linhas, dos_blocos, var, regras)                                           # IH-1, só leitura
        out += linhas
        if leitura:
            out.append(leitura)
    return out


def _uma_so_troca(linhas, var, regras):
    """[23/12/2026] IN-4, opção 4-A (nota datada de 22/12/2026 no fim do PROTOCOLO_D39): se mais de um concorrente sem
    satélite passar pela IN-2, entra o de maior queda do RMSE no Brasil pela conta da IH-1 (a menor diferença); no empate, a
    ordem do §3, passo 5, que é a de regras['concorrentes']. Os outros ficam com 'sem troca' e um aviso; a família da HF-1
    não muda. A linha do satélite (MS-1) segue a regra própria dela.

    Pelo "pode" de 23/12/2026 04:44:35 UTC ("Código da IN-4"); teste pesquisa/sab_v2/teste_in4_d39.py, escrito antes. A
    lista regras['concorrentes'] tem de ser escrita na ordem do §3, passo 5 (o código não confere): krigagem com
    covariáveis, anomalia sobre a normal, ajuste pela altitude (onde ficam os "com altitude"; leitura declarada, o
    protocolo não diz), ocorrência e quantidade em duas etapas."""
    passam = [x for x in linhas if 'adversário' not in x and x['veredito'] == 'troca']
    if len(passam) < 2:
        return
    menor = min(x['diferença'] for x in passam)
    melhores = [x for x in passam if x['diferença'] == menor]
    if len(melhores) > 1:
        ordem = [c['nome'] for c in regras['concorrentes'] if c['variável'] == var]
        fora = sorted(x['concorrente'] for x in melhores if x['concorrente'] not in ordem)
        if fora:
            raise ValueError(f'empate na IN-4: concorrente fora de regras["concorrentes"] da {var}: {fora}')
        melhores.sort(key=lambda x: ordem.index(x['concorrente']))
    fica = melhores[0]
    for x in passam:
        if x is not fica:
            x['veredito'] = 'sem troca'
            x['aviso'] = (f'IN-4: passou pela IN-2, mas entra o de maior queda do RMSE no Brasil (no empate, a ordem do '
                          f'§3, passo 5): {fica["concorrente"]}')


def decidir(erros, regras, marcados=None):
    """Regra de decisão da troca da referência (IN-2, IN-4, HF-1, IH-1 e MS-1; D37 l.200-208).

    Saída: [{'variável', 'concorrente', 'diferença', 'ic_inferior', 'ic_superior', 'p', 'p_holm', 'veredito'}], e as leituras
    da IH-1: as mesmas colunas com '_bloco_1' e '_bloco_4', 'p_bh', 'veredito_bh' e 'muda_com' (lista; vazia = não muda).
    Com regras['decisão']['satélite'] = {'variável', 'método'}: `marcados` = [(estação, (ano, mês))] da VZ-1, que saem das
    linhas do satélite; a linha dele leva 'adversário' e veredito 'troca' ou 'sem troca', e a comparação com a referência
    vem numa linha a mais com 'leitura': True (fora da família).
    """
    registros = [e for e in _registros(erros) if not _vazio(e['erro'])]                 # [21/12/2026] par ausente
    conc_por_var = {}
    for e in registros:
        conc = conc_por_var.setdefault(e['variável'], set())
        if e['método'] != 'referência':
            conc.add(e['método'])
    var_sat, met_sat = _satelite(regras, conc_por_var, marcados)
    if met_sat is not None:
        from satelite_d39 import tira_marcados  # VZ-1; importado aqui para o módulo carregar pelo caminho (teste_nan, -I)
        do_sat = [e for e in registros if e['variável'] == var_sat and e['método'] == met_sat]
        registros = [e for e in registros if not (e['variável'] == var_sat and e['método'] == met_sat)]
        registros += tira_marcados(do_sat, marcados)['linhas']
    serie, pos = {}, {}
    for e in registros:
        k = (e['variável'], e['método'], e['estação'])
        serie.setdefault(k, {})[e['data']] = float(e['erro'])
        pos[(e['variável'], e['estação'])] = (e['latitude'], e['longitude'])

    def rmse(xs):                                                                               # IN-2: RMSE
        return math.sqrt(sum(x * x for x in xs) / len(xs))

    def dif(var, a, b):
        out = {}
        for (v, mt, st), sa in serie.items():
            sb = serie.get((var, b, st))
            if v != var or mt != a or not sb:
                continue
            dias = [d for d in sa if d in sb]                                                  # D39 l.186: mesmos dias
            if dias:
                out[st] = rmse([sa[d] for d in dias]) - rmse([sb[d] for d in dias])
        return out

    return _nucleo(conc_por_var, dif, lambda var, st: pos[(var, st)], regras, marcados)
