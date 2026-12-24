"""Teste do regras_producao_d39.py: os números da rodada da fase 1 do D39, com a fonte de cada um.

[23/12/2026] "pode" do responsável de 23/12/2026 (arquivo das regras da rodada): "escrever o
pesquisa/sab_v2/regras_producao_d39.py, com cada número das regras da fase 1 do D39 e a linha do protocolo ou do
registro de onde ele saiu, usando as que já estão no código (leitura e deslocamento) e as mesmas do sorteio gravado da
rede guardada; e o teste que confere que nenhum módulo pede uma chave que falte e que esses números são iguais aos do
código e aos do sorteio. Número sem fonte escrita fica marcado e vem para eu decidir, sem valor inventado."

Escrito antes do regras_producao_d39.py. Só lê arquivos do repositório; nenhum dado real, fila ou Earth Engine.
Uso: cd pesquisa/sab_v2 && python3 teste_regras_producao_d39.py
"""
import ast
import collections
import csv
import hashlib
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)

import deslocamento_d39 as DS          # noqa: E402
import leitura_d39 as LE               # noqa: E402
import normais_d39 as NA  # noqa: E402
import regras_producao_d39 as RP       # noqa: E402

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
ETO = 'evapotranspiração de referência'
MODULOS = ('admissao camadas compacto cv cv_volume decidir_volume deslocamento duplicatas duplicatas_volume '
           'encadeamento encadeamento_volume janela leitura leitura_volume limites normais pixel qc qc_volume '
           'satelite').split()
SORTEIO = os.path.join(RAIZ, 'pesquisa/resultados_d39/rede_guardada_20261222T105857Z.json')
CAMADAS = os.path.join(RAIZ, 'pesquisa/resultados_d39/CAMADAS_D39_recomendada_2026-12-21.csv')

FALHAS, N_OK = [], 0


def confere(nome, cond, extra=''):
    global N_OK
    if cond:
        N_OK += 1
    else:
        FALHAS.append(f'{nome}: {str(extra)[:900]}')


# ------------------------------------------------------------------------------------------------ 1. o que os módulos pedem
def chaves_lidas():
    """{caminho de chaves: [módulo:linha]} que os módulos da fase 1 leem de `regras` ('§L' = regras_leitura).

    Leitura do código por análise sintática: segue as variáveis que recebem uma parte das regras, também quando
    passam como argumento para outra função. '*' é uma chave que só se sabe em tempo de rodar (a variável, a rede).
    """
    arvores = {m: ast.parse(open(os.path.join(AQUI, f'{m}_d39.py'), encoding='utf-8').read()) for m in MODULOS}
    funcoes = collections.defaultdict(list)
    for m, t in arvores.items():
        for n in ast.walk(t):
            if isinstance(n, ast.FunctionDef):
                funcoes[n.name].append((m, n))
    sementes = {'regras': (), 'regras_leitura': ('§L',)}
    env = collections.defaultdict(set)
    for nome, lista in funcoes.items():
        for m, f in lista:
            for a in f.args.args + f.args.kwonlyargs:
                if a.arg in sementes:
                    env[(m, nome, a.arg)].add(sementes[a.arg])

    def literal(x):
        return x.value if isinstance(x, ast.Constant) else None

    def caminhos(e, m, f):
        if isinstance(e, ast.Name):
            return ({sementes[e.id]} if e.id in sementes else set()) | env[(m, f, e.id)]
        if isinstance(e, ast.Attribute):
            return {'regras': {()}, 'rl': {('§L',)}, 'ri': {('interpolação',)}}.get(e.attr, set())
        if isinstance(e, ast.Subscript):
            k = literal(e.slice)
            return {p + ('*' if k is None else str(k),) for p in caminhos(e.value, m, f)}
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Attribute) and e.func.attr in ('get', 'items', 'values'):
            base = caminhos(e.func.value, m, f)
            if e.func.attr == 'get' and e.args:
                k = literal(e.args[0])
                return {p + ('*' if k is None else str(k),) for p in base}
            return base
        if isinstance(e, ast.BoolOp):
            return set().union(*[caminhos(v, m, f) for v in e.values])
        if isinstance(e, ast.IfExp):
            return caminhos(e.body, m, f) | caminhos(e.orelse, m, f)
        if (isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.args
                and e.func.id in ('dict', 'list', 'float', 'int', 'set', 'tuple')):
            return caminhos(e.args[0], m, f)
        return set()

    lidas = collections.defaultdict(set)
    for _volta in range(8):
        for nome, lista in funcoes.items():
            for m, fn in lista:
                for n in ast.walk(fn):
                    if isinstance(n, ast.Assign) and len(n.targets) == 1:
                        alvo, v = n.targets[0], n.value
                        if isinstance(alvo, ast.Name):
                            env[(m, nome, alvo.id)] |= caminhos(v, m, nome)
                        elif isinstance(alvo, ast.Tuple) and isinstance(v, ast.Tuple):
                            for t, x in zip(alvo.elts, v.elts):
                                if isinstance(t, ast.Name):
                                    env[(m, nome, t.id)] |= caminhos(x, m, nome)
                    if isinstance(n, (ast.Subscript, ast.Call)):
                        for p in caminhos(n, m, nome):
                            if p and p != ('§L',):
                                lidas[p].add(f'{m}:{n.lineno}')
                    if isinstance(n, ast.Call):
                        cn = (n.func.id if isinstance(n.func, ast.Name)
                              else n.func.attr if isinstance(n.func, ast.Attribute) else None)
                        for tm, tf in funcoes.get(cn, []):
                            params = [a.arg for a in tf.args.args]
                            if params and params[0] == 'self':
                                params = params[1:]
                            for i, a in enumerate(n.args):
                                if i < len(params):
                                    env[(tm, cn, params[i])] |= caminhos(a, m, nome)
                            for kw in n.keywords:
                                if kw.arg:
                                    env[(tm, cn, kw.arg)] |= caminhos(kw.value, m, nome)
    return lidas


def existe(d, p):
    """O caminho p existe em d? '*' = algum dos filhos; texto e lista vazia aceitam o resto do caminho."""
    if not p:
        return True
    k, resto = p[0], p[1:]
    if isinstance(d, str):
        return True
    if isinstance(d, dict):
        if k == '*':
            return not d or any(existe(v, resto) for v in d.values())
        if k in d:
            return existe(d[k], resto)
        return any(str(q) == k and existe(v, resto) for q, v in d.items())
    if isinstance(d, (list, tuple)):
        if k == '*':
            return not d or any(existe(v, resto) for v in d)
        return k.isdigit() and int(k) < len(d) and existe(d[int(k)], resto)
    return False


def sob(p, chaves):
    s = '.'.join(p)
    return any(s == c or s.startswith(c + '.') for c in chaves)


lidas = chaves_lidas()
R = RP.regras()
RL = RP.regras_leitura('/dados')
confere('1.0 a análise achou as chaves', len(lidas) > 150, len(lidas))
for p in (('qc_nada',),):
    confere('1.0b o existe() acusa chave que falta', not existe(R, p), p)
# leituras que a análise confunde: em qc_d39.qc() o nome `f` é a faixa da variável e, noutra função de dentro, um par
ARTEFATOS = {('faixa', '*', '0'), ('faixa', '*', '1')}
DO_PROGRAMA = {'normal_da_precipitação': NA.com_a_normal({})['normal_da_precipitação']}       # [24/12/2026] N-1: o programa põe, por fora do módulo da QV-4
faltam = []
for p, onde in sorted(lidas.items()):
    if p in ARTEFATOS:
        continue
    base, q = (RL, p[1:]) if p[0] == '§L' else (R, p)
    nome = ('§L.' if p[0] == '§L' else '') + '.'.join(q)
    if not existe(base, q) and not existe(DO_PROGRAMA, q) and not sob(q, RP.PENDENTES) and not sob(p, RP.OPCIONAIS) and not sob(q, RP.OPCIONAIS):
        faltam.append(f'{nome} ({sorted(onde)[0]})')
confere('1.1 nenhum módulo pede chave que falte', not faltam, '; '.join(faltam))

# chaves por variável, que só aparecem ao rodar
for chave, variaveis in (('faixa', (P, TX, TN, UR, VT, RS)), ('janela_do_dia', (P, TX, TN, UR, VT, RS)),
                         ('agregação_do_dia', (P, TX, TN, UR, VT, RS)),
                         ('interpolação.decaimento_km', (P, TX, TN, UR, VT, RS, ETO)),
                         ('interpolação.expoente_m', (P, TX, TN, UR, VT, RS, ETO)),
                         ('duplicatas.tolerância_de_idêntico', (P, TX, TN, UR, VT)),
                         ('tamanho_da_família', (P, TX, TN))):
    d = R
    for k in chave.split('.'):
        d = d.get(k, {})
    confere(f'1.2 {chave} com todas as variáveis', set(variaveis) <= set(d), sorted(set(variaveis) - set(d)))

# ------------------------------------------------------------------------------------------------ 2. iguais ao código
confere('2.1 deslocamento igual ao do código', R['deslocamento'] == DS.regras_deslocamento_registradas(),
        R['deslocamento'])
registradas = LE.regras_leitura_registradas()
confere('2.2 leitura igual à do código', {k: RL.get(k) for k in registradas} == registradas,
        {k: RL.get(k) for k in registradas})
confere('2.3 leitura: caminho e SHA-256 dos dois cadastros de fora',
        sorted(RL['cadastros_fora_da_lista']) == ['ANA convencional', 'GHCN-Daily'], RL['cadastros_fora_da_lista'])
inv = RL['cadastros_fora_da_lista']['ANA convencional']
with open(os.path.join(RAIZ, 'pesquisa/dados/d17/inventario.csv'), 'rb') as f:
    confere('2.4 SHA-256 do inventário da ANA', hashlib.sha256(f.read()).hexdigest() == inv['sha256'], inv)
confere('2.5 o ghcnd-stations.txt sai da pasta de dados passada',
        RL['cadastros_fora_da_lista']['GHCN-Daily']['caminho'] == os.path.join('/dados', 'ghcnd/ghcnd-stations.txt'),
        RL['cadastros_fora_da_lista']['GHCN-Daily'])

# [23/12/2026] coordenadas corrigidas, pelo "pode" do responsável de 23/12/2026 04:25:30 UTC: valores das notas da LAT-4 e LON-1
confere('2.6 coordenadas corrigidas: 83615 (LAT-4) e 83490 (LON-1), e nenhuma a mais',
        [(x['rede'], x['código'], x['arquivo'], x['vale']) for x in RL.get('coordenadas_corrigidas', [])]
        == [('INMET convencionais', '83615', {'latitude': -22.45, 'longitude': -52.97},
             {'latitude': -20.45, 'longitude': -52.8833}),
            ('INMET convencionais', '83490', {'latitude': -18.02, 'longitude': -41.02},
             {'latitude': -18.0167, 'longitude': -41.70})], RL.get('coordenadas_corrigidas'))
# [23/12/2026] AI-1 (nº 323), pelo comando do responsável de 23/12/2026 10:33:19 UTC
confere('2.7 AI-1: mais de 1 km e até 10 km, operadora "INMET"', RL.get('postos_da_ANA_operados_pelo_INMET')
        == {'distância_acima_de_km': 1.0, 'distância_até_km': 10.0, 'operadora': 'INMET'},
        RL.get('postos_da_ANA_operados_pelo_INMET'))

# ------------------------------------------------------------------------------------------------ 3. iguais ao sorteio
with open(SORTEIO, encoding='utf-8') as f:
    sorteio = json.load(f)
confere('3.1 rede guardada igual à do sorteio gravado', R['rede_guardada'] == sorteio['regras'],
        (R['rede_guardada'], sorteio['regras']))
confere('3.2 semente do sorteio', R['rede_guardada']['semente'] == sorteio['semente'] == 20261219)
confere('3.3 camadas do sorteio', sorteio['sha256_camadas'].startswith('9354cd72'))
with open(CAMADAS, encoding='utf-8') as f:
    ops = sorted(r['nome'] for r in csv.DictReader(f) if 'entidade de teste' in r['motivo'])
et = R['estações_de_teste']
confere('3.4 operadoras de teste iguais às da tabela das camadas', sorted(et['operadoras']['ANA telemétrica']) == ops,
        (et['operadoras'], ops))
confere('3.5 a 01547112 pelo código', et['códigos'] == [('ANA telemétrica', '01547112')], et['códigos'])
confere('3.6 01547112 também está entre as de teste do sorteio', '01547112' in sorteio['de_teste'])

# ------------------------------------------------------------------------------------------------ 4. fonte de cada número
linhas = {}


def linha(arq, n):
    if arq not in linhas:
        with open(os.path.join(RAIZ, arq), encoding='utf-8') as f:
            linhas[arq] = f.read().split('\n')
    return linhas[arq][n - 1]


for c, arq, n, trecho in RP.FONTES:
    try:
        texto = linha(arq, n)
    except (OSError, IndexError) as e:
        texto = f'<{e}>'
    confere(f'4.1 fonte de {c} em {arq} l.{n} tem "{trecho}"', trecho in texto, texto[:200])
    confere(f'4.2 fonte de {c} aponta para chave que existe', existe(R, tuple(c.split('.'))), c)


def folhas(d, p=()):
    if isinstance(d, dict) and d:
        for k, v in d.items():
            yield from folhas(v, p + (str(k),))
    else:
        yield p


citadas = sorted({c for c, *_ in RP.FONTES})
sem = sorted({'.'.join(p) for p in folhas(R) if not sob(p, citadas)})
confere('4.3 todo número tem fonte', not sem, sem)

# ------------------------------------------------------------------------------------------------ 5. pendentes sem valor
for c, motivo in RP.PENDENTES.items():
    confere(f'5.1 pendente {c} sem valor inventado', not existe(R, tuple(c.split('.'))), motivo)
    confere(f'5.2 pendente {c} com motivo', len(motivo) > 30, motivo)
for c, motivo in RP.OPCIONAIS.items():
    confere(f'5.3 opcional {c} com motivo', len(motivo) > 30, motivo)
confere('5.4 cópia nova a cada chamada', RP.regras() == R and RP.regras() is not RP.regras()
        and RP.regras()['faixa'] is not R['faixa'])
confere('5.5 cópia nova da leitura', RP.regras_leitura('/dados') == RL)

# ------------------------------------------------------------------------------------------------ 6. valores
# os testes sintéticos de cada módulo repetem os números do protocolo, escritos à parte; só as sementes (fictícias) e os
# valores reduzidos para o teste rodar rápido ou montados para os casos são diferentes, e ficam listados aqui
import importlib                                                                                    # noqa: E402

SO_DO_TESTE = ('semente', 'bootstrap_sorteios', 'status_ana_aceitos_no_principal')


def comparar(a, b, p, n, dif):
    if isinstance(b, dict):
        for k, v in b.items():
            if isinstance(a, dict) and k in a:
                n = comparar(a[k], v, p + (str(k),), n, dif)
        return n
    if p[-1] in SO_DO_TESTE:
        return n
    if a != b:
        dif.append(f'{".".join(p)}: {str(a)[:80]} × {str(b)[:80]}')
    return n + 1


# a SB-1 (emenda de 23/12/2026) mudou a escolha 7; o teste_qc_d39.py, com SHA-256 fixado, segue com o status 1
confere('6.0 SB-1: status aceitos no principal 0 e 1, e o código do dia sem status é 0', R['status_ana_aceitos_no_principal'] == [0, 1]
        and R['status_ana_sem_status'] == 0 and importlib.import_module('teste_qc_d39').REGRAS['status_ana_aceitos_no_principal'] == [1])
confere('6.0 NO-1: as quatro ilhas da escolha 15 e a BR000082400', R['ilhas_fora_da_grade'] == ['A302', '332000', 'A422', '1738001', 'BR000082400'])
for nome, minimo in (('qc', 74), ('limites', 110), ('duplicatas', 18), ('janela', 12), ('admissao', 9),
                     ('camadas', 10), ('normais', 5), ('pixel', 6)):
    T = importlib.import_module(f'teste_{nome}_d39')
    dif = []
    n = comparar(R, T.REGRAS, (), 0, dif)
    confere(f'6.1 valores iguais aos do teste_{nome}_d39.py ({n} comparados)', not dif and n >= minimo, (n, dif))
    if nome == 'qc':
        for v, faixa in T.REGRAS['faixa'].items():                       # sem a chave, o teste da faixa não roda
            confere(f'6.2 faixa de {v} com os mesmos limites', set(R['faixa'][v]) == set(faixa), R['faixa'][v])
vt = R['vento']
confere('6.3 eq. 47 igual à da leitura', abs(LE._u2(3.0, 10.0) - 3.0 * vt['eq47_numerador'] / math.log(
    vt['eq47_coeficiente_da_altura'] * 10.0 - vt['eq47_subtraendo'])) < 1e-12)

# ------------------------------------------------------------------------------------------------ fim
if FALHAS:
    print('\n'.join('FALHOU  ' + x for x in FALHAS))
print(f'{N_OK} conferências passaram, {len(FALHAS)} falharam')
print('PENDENTES (sem valor no arquivo):', ', '.join(sorted(RP.PENDENTES)))
sys.exit(1 if FALHAS else 0)
