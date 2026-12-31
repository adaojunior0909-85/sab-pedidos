"""Dados inventados: a fila da validação cruzada (P7), um trabalho por vez, cada um numa pasta nova, só com os pedaços cifrados das ondas anteriores.
Rodar: python3 -B pesquisa/sab_v2/teste_fila_p7_d39.py"""
import contextlib, copy, io, json, os, shutil, subprocess, sys, tarfile, tempfile, types, importlib.util, zipfile
import multiprocessing, signal
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_c = importlib.util.find_spec('teste_programa_fase1_d39').origin             # os ajudantes e os dados inventados, sem rodar os testes dele
T = types.ModuleType('T'); T.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_p0,')[0], _c, 'exec'), T.__dict__)
import fila_p7_d39 as F
import plano_p7_d39 as PL
PG, TF, RG, AN, DE = T.PG, T.TF, T.RG, T.AN, T.DE
RG_REGRAS = F.RO.regras_da_rodada()

P = 'precipitação'
falhas = 0
pastas = []


def confere(c, t, extra=''):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + t + ('' if c else f'  {extra}'), flush=True)
    falhas += not c


def nova():
    pastas.append(tempfile.mkdtemp(prefix='fila_'))
    return pastas[-1]


def para_com(erro, f, t):
    try:
        f()
        confere(False, t, 'não parou')
    except erro:
        confere(True, t)


def t_cifra():
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'
    a = nova()
    os.makedirs(os.path.join(a, 'partes'))
    marca = b'ESTACAO-INVENTADA-A827' * 50
    with open(os.path.join(a, 'partes', 'p.pkl'), 'wb') as f:
        f.write(marca)
    arq = os.path.join(nova(), 'p7.tar.enc')
    F.cifra(a, arq)
    with open(arq, 'rb') as f:
        dentro = f.read()
    confere(dentro.startswith(b'Salted__') and b'ESTACAO-INVENTADA' not in dentro and b'p.pkl' not in dentro, 'o arquivo sai cifrado, sem texto à mostra')
    b = nova()
    F.abre(arq, b)
    with open(os.path.join(b, 'partes', 'p.pkl'), 'rb') as f:
        confere(f.read() == marca, 'com a mesma senha, os bytes voltam iguais')
    os.environ[F.SENHA] = 'outra-senha-inventada-para-o-teste-99'
    para_com(ValueError, lambda: F.abre(arq, nova()), 'com outra senha: para')
    os.environ[F.SENHA] = 'curta'
    para_com(ValueError, lambda: F.cifra(a, arq + '2'), 'senha curta: não cifra')
    del os.environ[F.SENHA]
    para_com(ValueError, lambda: F.cifra(a, arq + '3'), 'sem senha: não cifra')
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'


def t_o_que_sai():
    a = nova()
    os.makedirs(os.path.join(a, 'partes'))
    nomes = ['P0 leitura BDMEP 1', 'camadas', 'P1-P6', PG.MARCA_DOS_DADOS, 'covariáveis 2001', 'P7 precipitação krigagem escolha 1 de 10',
             'P7 precipitação krigagem escolha 2 de 10', 'P8 precipitação', 'P9 séries curtas precipitação']
    for i, n in enumerate(nomes):
        PG.parte(a, n, PG.chave('t', i), lambda i=i: {'conteúdo': i})
    with open(os.path.join(a, 'CONTAGEM_SERIES.csv'), 'w', encoding='utf-8') as f:
        f.write('x\n')
    trazida = {('P7 precipitação krigagem escolha 1 de 10', PG.chave('t', 5))}
    b = os.path.join(nova(), 'sai')
    F.empacota(a, b, trazida)
    saiu = [x['parte'] for x in F.RO._partes(b)]
    confere(saiu == [PG.MARCA_DOS_DADOS, 'P7 precipitação krigagem escolha 2 de 10'], 'saem só a marca e o pedaço que este trabalho fez', saiu)
    todos = sorted(os.path.relpath(os.path.join(d, n), b) for d, _s, ns in os.walk(b) for n in ns)
    confere(len(todos) == 3 and PG.MANIFESTO in todos and all(t == PG.MANIFESTO or t.startswith('partes' + os.sep) for t in todos),
            'nenhum outro arquivo vai junto', todos)


def cena():
    leitura, extras, _ev = T.leitura_e_extras()
    extras = dict(extras, camadas=T.aprova_tudo(leitura), camada_da_estação=T.camadas_de(leitura), covariaveis_estacao={P: {}})
    regras = copy.deepcopy(TF.REGRAS)
    regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    regras['normais'] = dict(RG.regras()['normais'], ano_inicial=1900, ano_final=2100, anos_válidos_mínimos=1, dias_chuvosos_mínimos=1)
    cands = [{'variável': P, 'modelo': m, 'vizinhas': v, 'covariáveis': ('altitude',)} for m, v in (('exponencial', 8), ('esférico', 4))]
    regras['concorrentes'] = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência'] + [
        {'variável': P, 'nome': 'anomalia', 'método': 'anomalia', 'candidatos': AN.candidatos(regras, P)[:1] * 2},
        {'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': cands},
        {'variável': P, 'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': DE.candidatos(regras, P)[:2]}]
    PG.OBRIGATÓRIOS = {P: ('krigagem', 'anomalia', 'duas etapas')}
    return leitura, extras, regras


def t_trabalhos(regras, nd):
    n = {(P, 'krigagem'): (nd, 1), (P, 'anomalia'): (nd, nd)}
    ondas = F.trabalhos(regras, n)
    confere(len(ondas) == 4, 'quatro ondas: escolha e modos; depois o mesmo para a anomalia', [len(o) for o in ondas])
    confere([len(o) for o in ondas] == [nd, 6, nd, 2 * nd], 'um trabalho por pedaço; a junta vai dentro do trabalho que precisa dela',
            [len(o) for o in ondas])
    krig = [t['parcelas'] for t in ondas[1] if t['parcelas'][-1]['parte'].startswith(f'P7 {P} krigagem')]
    confere(len(krig) == 2 and all([p['parte'] for p in x][0] == f'P7 {P} krigagem escolha' and x[0]['n'] == 1 and len(x) == 2 for x in krig),
            'o modo da krigagem junta a escolha antes', krig)
    confere(all(len(t['parcelas']) == 1 for t in ondas[0] + ondas[2]) and all(len(t['parcelas']) == 2 for t in ondas[3]),
            'as escolhas vão sozinhas; os modos da anomalia juntam a escolha dela antes')
    nomes = [t['nome'] for o in ondas for t in o]
    confere(len(set(nomes)) == len(nomes), 'cada trabalho tem nome próprio')
    todos = F.trabalhos(RG_REGRAS, {})
    vs = {c['variável']: {t['v'] for o in todos for t in o if t['nome'].startswith(c['variável'] + ' ')} for c in RG_REGRAS['concorrentes']}
    confere(all(len(x) == 1 for x in vs.values()) and len(set().union(*vs.values())) == len(vs),
            'cada trabalho leva o código da sua variável, um por variável (para baixar só os pedaços dela)', vs)
    return ondas


def t_fila():
    leitura, extras, regras = cena()
    inteira = nova()
    certo, _ = T.rodar(leitura, extras, regras, inteira)
    nd = len(set(PG.carrega(inteira, 'P1-P6')['etapas']['dobras']['grupo'].values()))
    ondas = t_trabalhos(regras, nd)
    rodar = lambda e, pasta: T.rodar(leitura, e, regras, pasta)[0]
    pacotes = []
    for onda in ondas:                                   # cada trabalho vê só os pacotes das ondas anteriores, como no GitHub
        novos = []
        for trab in onda:
            trazidas = []
            for arq in pacotes:
                d = nova()
                F.abre(arq, d)
                trazidas.append(d)
            pasta = nova()
            ja = F.um_trabalho(rodar, extras, pasta, trazidas, trab['parcelas'])
            sai = os.path.join(nova(), 'sai')
            F.empacota(pasta, sai, ja)
            fora = [x['parte'] for x in F.RO._partes(sai) if not PL.so_da_validacao(x['parte'])]
            if fora:
                confere(False, f'{trab["nome"]}: só a marca e os pedaços saem', fora)
            arq = os.path.join(nova(), 'p7.tar.enc')
            F.cifra(sai, arq)
            novos.append(arq)
        pacotes += novos
    fim = nova()
    abertos = []
    for arq in pacotes:
        d = nova()
        F.abre(arq, d)
        abertos.append(d)
    PG.junta_manifestos(fim, abertos, so=PL.so_da_validacao)
    feitas = {x['parte'] for x in F.RO._partes(fim)}
    r, _ = T.rodar(leitura, extras, regras, fim)
    novas = {x['parte'] for x in F.RO._partes(fim) if x['parte'].startswith('P7 ')} - feitas
    confere(not r['paradas'] and repr(r['quadros']) == repr(certo['quadros']) and r['escolhidos'] == certo['escolhidos'],
            'a rodada final dá o mesmo quadro e a mesma escolha da rodada inteira', r['paradas'])
    confere(all(f'{n} 1 de {nd}' in feitas for n in novas), 'o que a rodada final grava de novo é só junta de pedaços, nenhuma conta grande',
            sorted(novas))
    krig = next(t for t in ondas[1] if len(t['parcelas']) == 2)
    para_com(ValueError, lambda: F.um_trabalho(rodar, extras, nova(), [], krig['parcelas']),
             'modo da krigagem sem os pedaços da escolha: para, sem fazer a escolha inteira')
    para_com(ValueError, lambda: F.um_trabalho(rodar, extras, nova(), [], ondas[2][0]['parcelas']),
             'escolha da anomalia sem as ondas anteriores: para')


def t_pedido():
    base = {'pode': 'inventado', 'codigo_sha256': PG.codigo_sha(), 'camadas_da_rodada': '11', 'banco_da_rodada': '22',
            'srtm': {'arquivo': 'x.csv', 'sha256': '0' * 64}, 'marcas': {'arquivo': 'a', 'ficha': 'b'},
            'pedaços': {f'{P}|krigagem': [30, 1], f'{P}|anomalia': [20, 10]}}
    n = F.confere_pedido(base)
    confere(n == {(P, 'krigagem'): (30, 1), (P, 'anomalia'): (20, 10)}, 'o pedido dá os pedaços de cada concorrente', n)
    for t, muda in (('pedaços que não são múltiplos das dobras', {'pedaços': {f'{P}|krigagem': [15, 1]}}),
                    ('concorrente que não se divide', {'pedaços': {f'{P}|referência': [10, 1]}}),
                    ('sem o número da rodada do banco', {'banco_da_rodada': None}),
                    ('sem o número da rodada das camadas', {'camadas_da_rodada': ''}),
                    ('sem o "pode"', {'pode': ' '}), ('com outro código', {'codigo_sha256': '1' * 64})):
        para_com(ValueError, lambda: F.confere_pedido(dict(base, **muda)), f'pedido {t}: para')
    para_com(ValueError, lambda: F.confere_pedido({c: v for c, v in base.items() if c != 'pedaços'}), 'pedido sem um campo: para')


def t_arquivos():
    import hashlib
    repo = nova()
    def poe(n, b):
        with open(os.path.join(repo, n), 'wb') as f:
            f.write(b)
        return hashlib.sha256(b).hexdigest()
    srtm, marcas = poe('s.csv', b'altitudes'), poe('m.csv', b'marcas')
    poe('f.json', ('{"sha256": "%s"}' % marcas).encode())
    p = {'srtm': {'arquivo': 's.csv', 'sha256': srtm}, 'marcas': {'arquivo': 'm.csv', 'ficha': 'f.json'}}
    F.confere_arquivos(p, repo)
    confere(True, 'altitudes e marcas certas: passa')
    para_com(ValueError, lambda: F.confere_arquivos(dict(p, srtm={'arquivo': 's.csv', 'sha256': '0' * 64}), repo), 'altitudes com outro SHA: para')
    para_com(ValueError, lambda: F.confere_arquivos(dict(p, srtm={'arquivo': 'não há.csv', 'sha256': srtm}), repo), 'altitudes que faltam: para')
    poe('m.csv', b'outras marcas')
    para_com(ValueError, lambda: F.confere_arquivos(p, repo), 'marcas que não são as da ficha: para')


def t_processos_da_onda():
    """[28/12/2026] Os trabalhos da onda rodam com 2 processos, por memória."""
    with open(os.path.join(os.path.dirname(_c), '..', '..', '.github', 'workflows', 'fila_p7_onda.yml'), encoding='utf-8') as f:
        onda = f.read()
    confere("PROCESSOS: '2'" in onda and '"$RUNNER_TEMP/fase1" "$PROCESSOS" ' in onda, 'os trabalhos da onda com 2 processos')


def t_reaproveita():
    """[29/12/2026] Uma ida nova só com o que falta: os trabalhos prontos de outra rodada saem das ondas e os pacotes deles são copiados."""
    regras = F.RO.regras_da_rodada()
    n = {('precipitação', 'krigagem'): (60, 1), ('precipitação', 'satélite'): (60, 1)}
    ondas = F.trabalhos(regras, n)
    a, b, c = ondas[0][0], ondas[0][1], ondas[1][0]
    linhas = [f"success\tonda1 / {a['nome']}", f"failure\tonda1 / {b['nome']}", f"success\tonda2 / {c['nome']}", 'success\tconfere',
              "skipped\tonda3", '']
    novas, reuso = F.faltam(ondas, linhas)
    nomes = [t['nome'] for o in novas for t in o]
    confere(a['nome'] not in nomes and c['nome'] not in nomes and b['nome'] in nomes, 'os prontos saem, o que caiu fica')
    confere(len(nomes) == sum(map(len, ondas)) - 2 and len(novas) == len(ondas), 'nada além deles sai, e as ondas continuam quatro')
    confere(reuso == [{'onda': 1, 'v': a['v'], 'n': 1}, {'onda': 2, 'v': c['v'], 'n': 1}], 'a cópia: por onda e variável, com a contagem', reuso)
    para_com(ValueError, lambda: F.faltam(ondas, ['success\tonda1 / trabalho inventado 1 de 2']), 'pronto que não é deste pedido: para')
    para_com(ValueError, lambda: F.faltam(ondas, [f"success\tonda2 / {a['nome']}"]), 'pronto numa onda que não é a dele: para')
    para_com(ValueError, lambda: F.faltam(ondas, ['failure\tonda1 / x']), 'nenhum pronto: não há o que reaproveitar, para')
    para_com(ValueError, lambda: F.faltam(ondas, linhas + ['success\treaproveita (1, v0, 3)']), 'reaproveitar uma rodada que já reaproveitou: para')
    confere(F.faltam(ondas, linhas + ['skipped\treaproveita'])[1] == reuso, 'o trabalho de cópia pulado, de uma ida comum, não conta')

    base = {'pode': 'inventado', 'codigo_sha256': PG.codigo_sha(), 'camadas_da_rodada': '11', 'banco_da_rodada': '22',
            'srtm': {'arquivo': 'x.csv', 'sha256': '0' * 64}, 'marcas': {'arquivo': 'a', 'ficha': 'b'}, 'pedaços': {f'{P}|krigagem': [30, 1]}}
    confere(F.confere_pedido(dict(base, reaproveita_da_rodada='33', conta_sha256=PG.conta_sha())), 'pedido que reaproveita')
    for t, muda in (('sem a chave da conta', {'reaproveita_da_rodada': '33'}),
                    ('com a chave de outra conta', {'reaproveita_da_rodada': '33', 'conta_sha256': '1' * 64}),
                    ('com a rodada que não é número', {'reaproveita_da_rodada': 'x', 'conta_sha256': PG.conta_sha()}),
                    ('com a chave da conta sem a rodada', {'conta_sha256': PG.conta_sha()})):
        para_com(ValueError, lambda: F.confere_pedido(dict(base, **muda)), f'pedido {t}: para')

    pasta, velhos = nova(), (F.confere_pedido, F.confere_arquivos, F.RO.regras_da_rodada)
    ped, fei = os.path.join(pasta, 'p.json'), os.path.join(pasta, 'f.tsv')
    with open(fei, 'w', encoding='utf-8') as f:
        f.write('\n'.join(linhas))
    real = F.confere_pedido
    F.confere_pedido, F.confere_arquivos, F.RO.regras_da_rodada = lambda p: n, lambda p, r: None, lambda: regras
    try:
        def roda(p, *mais):
            with open(ped, 'w', encoding='utf-8') as f:
                json.dump(p, f)
            sai = io.StringIO()
            with contextlib.redirect_stdout(sai):
                F.principal(['confere', ped, *mais])
            return dict(x.split('=', 1) for x in sai.getvalue().strip().splitlines())
        p = {'camadas_da_rodada': '11', 'banco_da_rodada': '22'}
        x = roda(p)
        confere(x['reuso'] == '[]' and x['de'] == '' and len(json.loads(x['onda1'])) == len(ondas[0]), 'sem reaproveitar: tudo, como antes')
        x = roda(dict(p, reaproveita_da_rodada='33'), fei)
        confere(x['de'] == '33' and len(json.loads(x['reuso'])) == 2 and len(json.loads(x['onda1'])) == len(ondas[0]) - 1, 'reaproveitando: só o que falta')
        para_com(ValueError, lambda: roda(dict(p, reaproveita_da_rodada='33')), 'reaproveita sem a lista dos prontos: para')
        para_com(ValueError, lambda: roda(p, fei), 'lista dos prontos sem pedir: para')
    finally:
        F.confere_pedido, F.confere_arquivos, F.RO.regras_da_rodada = velhos

    with open(os.path.join(os.path.dirname(_c), '..', '..', '.github', 'workflows', 'fila_p7_d39.yml'), encoding='utf-8') as f:
        y = f.read()
    confere(y.count('needs: [confere, reaproveita') == 4 and y.count('!failure() && !cancelled()') == 4, 'as quatro ondas esperam a cópia')
    confere('baixa_pecas_p7.sh "$DE"' in y and 'DE: ${{ needs.confere.outputs.de }}' in y and 'name: p7-${{ matrix.item.onda }}-${{ matrix.item.v }}-reuso' in y
            and '-eq "${{ matrix.item.n }}"' in y and '.status' in y, 'a cópia confere a contagem e só parte de rodada terminada')


def t_baixa_pecas():
    """[30/12/2026] A ida nova falhou porque a ação de baixar artefatos de outra rodada leu só os primeiros 100 (eram 132). A cópia passa a ler
    todas as páginas da lista; aqui um gh de mentira serve 132 pacotes em duas páginas."""
    pasta = nova()
    nomes = [f'p7-1-v1-{k}' for k in range(1, 8)] + [f'p7-1-v0-{k}' for k in range(1, 94)] + [f'p7-1-v0-{k}' for k in range(94, 126)]
    for i, nome in enumerate(nomes, 1):
        with zipfile.ZipFile(os.path.join(pasta, f'{i}.zip'), 'w') as z:
            z.writestr('p7.tar.enc', nome)
    gh = os.path.join(pasta, 'gh')
    with open(gh, 'w', encoding='utf-8') as f:
        f.write(f'''#!{sys.executable}
import json, re, sys
nomes = json.load(open({os.path.join(pasta, 'nomes.json')!r}))
u = sys.argv[2]
if u.endswith('/zip'):
    i = int(u.split('/')[-2]); marca = {pasta!r} + '/falhou'
    if i == 3 and not __import__('os').path.exists(marca):     # o GitHub responde 503 uma vez
        open(marca, 'w').close(); sys.exit(1)
    sys.stdout.buffer.write(open({pasta!r} + f'/{{i}}.zip', 'rb').read()); sys.exit()
assert re.search(r'repos/dono/repo/actions/runs/77/artifacts\\?per_page=100&page=', u), u
pg = int(u.split('page=')[-1]); q = sys.argv[4]
if 'total_count' in q and 'artifacts' not in q:
    print(len(nomes)); sys.exit()
for i, n in list(enumerate(nomes, 1))[(pg - 1) * 100:pg * 100]:
    print(f'{{i}}\\t{{n}}')
''')
    os.chmod(gh, 0o755)
    with open(os.path.join(pasta, 'nomes.json'), 'w', encoding='utf-8') as f:
        json.dump(nomes, f)
    script = os.path.join(os.path.dirname(_c), 'baixa_pecas_p7.sh')
    env = dict(os.environ, PATH=pasta + os.pathsep + os.environ['PATH'], GITHUB_REPOSITORY='dono/repo', ESPERA='0')
    def baixa(prefixo, destino):
        return subprocess.run(['bash', script, '77', prefixo, destino], env=env, capture_output=True, text=True)
    def vieram(destino):
        return sorted(open(os.path.join(r, 'p7.tar.enc')).read() for r, _, fs in os.walk(destino) if 'p7.tar.enc' in fs)
    d = os.path.join(pasta, 'a'); r = baixa('p7-1-v0-', d)
    confere(r.returncode == 0 and vieram(d) == sorted(n for n in nomes if n.startswith('p7-1-v0-')), 'os 125 do grupo, das duas páginas', r.stderr[-300:])
    confere(os.path.isfile(os.path.join(d, 'p7-1-v0-125', 'p7.tar.enc')), 'cada pacote na sua pasta, como a ação fazia')
    d = os.path.join(pasta, 'b'); r = baixa('p7-', d)
    confere(r.returncode == 0 and len(vieram(d)) == len(nomes), 'a rodada final: todos os pedaços', r.stderr[-300:])
    confere(baixa('p7-4-', os.path.join(pasta, 'c')).returncode != 0, 'nenhum pacote com o prefixo: para')
    confere(os.path.exists(os.path.join(pasta, 'falhou')), 'houve uma falha passageira de um download, e a cópia seguiu')
    i = len(nomes) + 1                                        # o mesmo nome duas vezes: vale o mais novo, como na ação
    with zipfile.ZipFile(os.path.join(pasta, f'{i}.zip'), 'w') as z:
        z.writestr('p7.tar.enc', 'novo')
    with open(os.path.join(pasta, 'nomes.json'), 'w', encoding='utf-8') as f:
        json.dump(nomes + ['p7-1-v1-1'], f)
    with open(gh, encoding='utf-8') as f:
        g = f.read()
    with open(gh, 'w', encoding='utf-8') as f:
        f.write(g.replace('list(enumerate(nomes, 1))', 'list(enumerate(nomes, 1))[::-1]'))     # o GitHub lista do mais novo ao mais velho
    d = os.path.join(pasta, 'e'); r = baixa('p7-1-v1-', d)
    confere(r.returncode == 0 and open(os.path.join(d, 'p7-1-v1-1', 'p7.tar.enc')).read() == 'novo', 'nome repetido: fica o mais novo', r.stderr[-300:])
    for arquivo in ('fila_p7_d39.yml', 'fila_final_etapa.yml'):
        with open(os.path.join(os.path.dirname(_c), '..', '..', '.github', 'workflows', arquivo), encoding='utf-8') as f:
            y = f.read()
        confere('bash pesquisa/sab_v2/baixa_pecas_p7.sh' in y and 'pattern: p7-${{ matrix.item' not in y and 'pattern: p7-*' not in y,
                f'{arquivo} usa a cópia que lê todas as páginas')


def t_piloto():
    """[31/12/2026] 5º piloto (pedido dele: "Teste já mesmo que atrase um pouco a etapa 2"): os trabalhos mais pesados da 2ª etapa que já têm
    os pedaços da escolha completos, com dado real. Nada é guardado nem enviado."""
    regras = F.RO.regras_da_rodada()
    n = {('precipitação', 'krigagem'): (60, 1), ('precipitação', 'satélite'): (60, 1), ('temperatura máxima do ar', 'krigagem'): (10, 1)}
    trabs = F.trabalhos_do_piloto(regras, n)
    confere([t['nome'] for t in trabs] == ['precipitação referência uma estação 1 de 1', 'precipitação duas etapas uma estação 1 de 1',
                                           'precipitação satélite blocos 1 de 1', 'precipitação satélite uma estação 1 de 1',
                                           'temperatura máxima do ar krigagem uma estação 1 de 1'], 'os cinco da 2ª etapa', [t['nome'] for t in trabs])
    inteira = {t['nome']: t for t in F.trabalhos(regras, n)[1]}
    confere(all(t == inteira.get(t['nome']) for t in trabs), 'os mesmos trabalhos da 2ª etapa da ida inteira')
    confere(not any(x['parte'].startswith('P7 precipitação krigagem') for t in trabs for x in t['parcelas']),
            'nenhum precisa da escolha da krigagem da precipitação, que tem um pedaço faltando')
    velho, F.PILOTO = F.PILOTO, ('trabalho inventado 1 de 1',)
    try:
        para_com(ValueError, lambda: F.trabalhos_do_piloto(regras, n), 'trabalho que o pedido não tem: para')
    finally:
        F.PILOTO = velho
    pasta_yml = os.path.join(os.path.dirname(_c), '..', '..', '.github', 'workflows')
    with open(os.path.join(pasta_yml, 'fila_p7_onda.yml'), encoding='utf-8') as f:
        onda = f.read()
    with open(os.path.join(pasta_yml, 'fila_p7_piloto_d39.yml'), encoding='utf-8') as f:
        piloto = f.read()
    confere('if: ${{ !inputs.piloto }}' in onda and 'fail-fast: false' in onda and 'saida=()' in onda,
            'no piloto nada é enviado e uma queda não cancela os outros')
    confere("D39_POR_MES: '1'" in onda and onda.count('D39_POR_MES') == 1, 'o plano B liga no piloto e na ida inteira')
    confere("D39_PROCESSOS_ESCOLHA: ${{ matrix.trabalho.processos_escolha }}" in onda, 'o número de processos da escolha vem do trabalho')
    confere('intervalo=60' in onda and "[ \"$PILOTO\" = 'true' ] && intervalo=5" in onda and 'sleep "$intervalo"' in onda
            and '/smaps_rollup' in onda and 'Private_Dirty' in onda and '/proc/pressure/memory' in onda and '/proc/vmstat' in onda,
            'no piloto a memória própria de cada processo, a pressão e a troca são anotadas a cada 5 s')
    confere("if: steps.codigo.outcome == 'failure'" in onda and onda.count('timeout-minutes: 10') == 2 and onda.count('actions/checkout@v5') == 2,
            'baixar o código travado tem 10 min e uma nova tentativa')
    confere("paths: ['pesquisa/fase1_d39/PEDIDO_PILOTO.json']" in piloto and 'piloto: true' in piloto and 'PEDIDO_CV' not in piloto
            and 'upload-artifact' not in piloto, 'o piloto só dispara pelo pedido dele')
    confere("de_rodada: '52876696786'" in piloto and "if: inputs.de_rodada != ''" in onda
            and 'bash pesquisa/sab_v2/baixa_pecas_p7.sh "$DE" "p7-1-${V}-" "$RUNNER_TEMP/pecas"' in onda and 'V: ${{ matrix.trabalho.v }}' in onda,
            'o piloto traz os pedaços da escolha da rodada em andamento, só da variável dele')


def t_liga_por_mes():
    """Só com D39_POR_MES=1 o programa troca a validação cruzada da krigagem pela de um mês do ano por vez."""
    import krigagem_d39 as KR
    import krigagem_por_mes_d39 as KM
    antes, ambiente = KR.validacao_cruzada, os.environ.pop('D39_POR_MES', None)
    try:
        for valor, troca in (('', False), ('0', False), ('1', True)):
            os.environ['D39_POR_MES'] = valor
            confere(F.principal([]) == 2, f'sem argumentos o programa só mostra a ajuda (D39_POR_MES={valor!r})')
            confere((KR.validacao_cruzada is KM.validacao_cruzada) == troca, f'D39_POR_MES={valor!r}: plano B {"ligado" if troca else "desligado"}')
            KR.validacao_cruzada = antes
    finally:
        KR.validacao_cruzada = antes
        os.environ.pop('D39_POR_MES', None)
        if ambiente is not None:
            os.environ['D39_POR_MES'] = ambiente


def t_roda():
    """A cola do trabalho: confere antes das horas, abre os pacotes das ondas anteriores e sai só com o pacote cifrado."""
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'
    repo, peças, pasta, saída = nova(), nova(), nova(), nova()
    with open(os.path.join(repo, 'ficha.json'), 'w', encoding='utf-8') as f:
        f.write('{}')
    antes = nova()
    PG.parte(antes, 'P7 precipitação krigagem escolha 1 de 10', PG.chave('r', 1), lambda: 1)
    os.makedirs(os.path.join(peças, 'p7-1-0'))
    F.cifra(antes, os.path.join(peças, 'p7-1-0', F.PACOTE))
    visto, ordem = {}, []
    velhos = (F.confere_pedido, F.RO.confere_camadas, F.PG.BC.confere_banco, F.RO.entradas_fixas, F.PG.junta_manifestos, F.um_trabalho,
              F.RG.regras_leitura, F.RO.regras_da_rodada)

    def de_mentira(rodar, extras, pasta_, trazidas, parcelas, variáveis):
        visto.update(extras=extras, trazidas=[[x['parte'] for x in F.RO._partes(d)] for d in trazidas], parcelas=parcelas)
        PG.parte(pasta_, PG.MARCA_DOS_DADOS, PG.chave('m'), lambda: 'marca')
        PG.parte(pasta_, 'P7 precipitação krigagem escolha 2 de 10', PG.chave('r', 2), lambda: 2)
        PG.parte(pasta_, 'P1-P6', PG.chave('s'), lambda: 'séries')
        return set()
    F.confere_pedido = lambda p: ordem.append('pedido')
    F.RO.confere_camadas = lambda d: ordem.append('camadas')
    F.PG.BC.confere_banco = lambda d: ordem.append('banco')
    F.RO.entradas_fixas = lambda: {}
    F.PG.junta_manifestos = lambda *a, **k: None
    F.um_trabalho, F.RG.regras_leitura, F.RO.regras_da_rodada = de_mentira, lambda r: {}, lambda: {'concorrentes': []}
    os.environ['TRABALHO'] = '{"nome": "x", "parcelas": [{"parte": "P7 x", "k": 1, "n": 1}]}'
    p = {'marcas': {'ficha': 'ficha.json', 'arquivo': 'm.csv'}, 'srtm': {'arquivo': 's.csv', 'sha256': '0' * 64}}
    confere_arquivos, F.confere_arquivos = F.confere_arquivos, lambda p, r: ordem.append('arquivos')
    try:
        F._roda(p, repo, 'raiz', pasta, 1, 'camadas', 'banco', peças, saída)
    finally:
        F.confere_arquivos = confere_arquivos
        (F.confere_pedido, F.RO.confere_camadas, F.PG.BC.confere_banco, F.RO.entradas_fixas, F.PG.junta_manifestos, F.um_trabalho,
         F.RG.regras_leitura, F.RO.regras_da_rodada) = velhos
    confere(ordem == ['pedido', 'arquivos', 'camadas', 'banco'], 'pedido, arquivos, camadas e banco conferidos antes do trabalho', ordem)
    confere(not os.path.exists(os.path.join(peças, 'p7-1-0', F.PACOTE)), 'o pacote cifrado já aberto é apagado, para sobrar disco')
    confere(visto['trazidas'] == [['P7 precipitação krigagem escolha 1 de 10']] and visto['parcelas'][0]['parte'] == 'P7 x',
            'o pacote da onda anterior chega aberto, com as parcelas do trabalho', visto.get('trazidas'))
    confere(visto['extras'].get('camadas_prontas') is True and isinstance(visto['extras'].get('fonte_covariaveis'), PG.BC.Banco),
            'as camadas prontas e o banco entram; o Earth Engine, não')
    b = nova()
    F.abre(os.path.join(saída, F.PACOTE), b)
    confere([x['parte'] for x in F.RO._partes(b)] == [PG.MARCA_DOS_DADOS, 'P7 precipitação krigagem escolha 2 de 10']
            and os.listdir(saída) == [F.PACOTE], 'da máquina sai só o pacote cifrado, com a marca e o pedaço feito')


def t_roda_piloto():
    """No piloto (saída None) o trabalho roda e nada é empacotado nem cifrado."""
    os.environ[F.SENHA] = 'senha-inventada-so-para-o-teste-1234'
    os.environ['TRABALHO'] = '{"nome": "x", "parcelas": []}'
    feito = []
    nomes = ('confere_pedido', 'confere_arquivos', 'um_trabalho', 'empacota', 'cifra')
    velhos = [getattr(F, x) for x in nomes]
    outros = (F.RO.confere_camadas, F.PG.BC.confere_banco, F.RO.entradas_fixas, F.PG.junta_manifestos, F.RG.regras_leitura, F.RO.regras_da_rodada)
    F.confere_pedido, F.confere_arquivos = lambda p: None, lambda p, r: None
    F.um_trabalho = lambda *a: feito.append('rodou') or set()
    F.empacota = lambda *a: feito.append('empacotou')
    F.cifra = lambda *a: feito.append('cifrou')
    F.RO.confere_camadas, F.PG.BC.confere_banco, F.RO.entradas_fixas = lambda d: None, lambda d: None, lambda: {}
    F.PG.junta_manifestos, F.RG.regras_leitura, F.RO.regras_da_rodada = lambda *a, **k: None, lambda r: {}, lambda: {'concorrentes': []}
    repo = nova()
    with open(os.path.join(repo, 'ficha.json'), 'w', encoding='utf-8') as f:
        f.write('{}')
    p = {'marcas': {'ficha': 'ficha.json', 'arquivo': 'm.csv'}, 'srtm': {'arquivo': 's.csv', 'sha256': '0' * 64}}
    try:
        F._roda(p, repo, 'raiz', nova(), 2, 'camadas', 'banco', nova(), None)
    finally:
        for x, v in zip(nomes, velhos):
            setattr(F, x, v)
        (F.RO.confere_camadas, F.PG.BC.confere_banco, F.RO.entradas_fixas, F.PG.junta_manifestos, F.RG.regras_leitura,
         F.RO.regras_da_rodada) = outros
    confere(feito == ['rodou'], 'no piloto o trabalho roda e nada é empacotado nem cifrado', feito)


def t_processo_à_parte():
    """[29/12/2026] A 1ª passada (até as normais) num processo próprio: a memória dela volta toda para a máquina."""
    pids = []
    def rodar(e, pasta):
        if e.get('até') == 'normais':
            with open(os.path.join(pasta, 'pid'), 'w') as f:
                f.write(str(os.getpid()))
            return {'parou_em': 'normais', 'paradas': ['x'], 'pesado': lambda: 0}      # só os dois campos voltam: o resto nem passa pelo pickle
        pids.append(os.getpid())
        return {'parou_em': None, 'paradas': []}
    pasta = nova()
    F.um_trabalho(rodar, {}, pasta, [], [{'parte': 'P7 x', 'k': 1, 'n': 1}])
    with open(os.path.join(pasta, 'pid')) as f:
        confere(int(f.read()) != os.getpid() and pids == [os.getpid()], 'a 1ª passada noutro processo; a parcela, neste')

    def erro(e, pasta):
        raise KeyError('inventado')

    def morto(e, pasta):
        os.kill(os.getpid(), 9)
    para_com(RuntimeError, lambda: F.um_trabalho(erro, {}, nova(), [], []), 'erro na 1ª passada: para')
    para_com(RuntimeError, lambda: F.um_trabalho(morto, {}, nova(), [], []), '1ª passada morta: para')

    def morto_com_netos(e, pasta):                                     # como a P1-P6: os processos dela herdam o cano e continuam vivos
        p = ProcessPoolExecutor(2, mp_context=multiprocessing.get_context('fork'))
        quem = [x.result() for x in [p.submit(os.getpid) for _ in range(8)]]
        with open(os.path.join(pasta, 'netos'), 'w') as f:
            f.write(' '.join(map(str, set(quem))))
        os.kill(os.getpid(), 9)

    def alarme(*_a):
        raise TimeoutError('o trabalho ficou preso')
    velho, pasta = signal.signal(signal.SIGALRM, alarme), nova()
    signal.alarm(20)
    try:
        para_com(RuntimeError, lambda: F.um_trabalho(morto_com_netos, {}, pasta, [], []), '1ª passada morta com os processos dela vivos: para, sem ficar presa')
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, velho)
        with open(os.path.join(pasta, 'netos')) as f:
            for x in f.read().split():
                try:
                    os.kill(int(x), 9)
                except ProcessLookupError:
                    pass
    para_com(ValueError, lambda: F.um_trabalho(lambda e, x: {'parou_em': 'P7', 'paradas': ['a', 'b']}, {}, nova(), [], []),
             'não chegou às normais: para, como antes')


def t_banco_no_programa():
    """[29/12/2026] A mesma parcela com o banco inteiro e com o da parcela, em duas variáveis: a mesma chave e os mesmos bytes no manifesto."""
    leitura, extras, regras = cena()
    outra = next(k[2] for k in sorted(leitura['séries'], key=str) if k[2] == 'temperatura máxima do ar')
    regras['concorrentes'] = [c for c in regras['concorrentes'] if c['nome'] in ('referência', 'krigagem') and c['variável'] == P]
    regras['concorrentes'][-1] = dict(regras['concorrentes'][-1], candidatos=[
        {'variável': P, 'modelo': 'exponencial', 'vizinhas': v, 'covariáveis': ('altitude', 'ERA5-Land')} for v in (8, 4)])
    regras['concorrentes'] += [dict(c, variável=outra, candidatos=[dict(x, variável=outra) for x in c['candidatos']]) for c in regras['concorrentes']]
    PG.OBRIGATÓRIOS = {P: ('krigagem',), outra: ('krigagem',)}
    lidas = []

    class Falso(PG.BC.Banco):
        def ler(self, estacoes, pedidos, ultima, raio):
            lidas.append({v: len(p) for v, p in pedidos.items()})
            z = lambda d: np.zeros(len(d), np.int16)
            return {v: {'ERA5-Land': {st: PG.BC.CP.Serie(np.asarray(d, np.int32), (np.asarray(d) % 17 + len(str(st))).astype(np.float32), z(d), z(d))
                                      for st, d in p.items()}} for v, p in pedidos.items()}, {'dias_sem_produto': {}, 'mais_próximo': {}}
    extras = {k: v for k, v in extras.items() if k != 'covariaveis_estacao'}
    rodar = lambda e, x: T.rodar(leitura, e, regras, x)[0]
    parcela = {'parte': f'P7 {P} krigagem escolha', 'k': 1, 'n': 6}       # a cena tem 6 dobras
    saem, inteiro = [], F.banco_da_parcela
    for troca in (lambda b, _p, _v: b, inteiro):
        F.banco_da_parcela, pasta = troca, nova()
        try:
            F.um_trabalho(rodar, dict(extras, fonte_covariaveis=Falso('x')), pasta, [], [parcela], [P, outra])
        finally:
            F.banco_da_parcela = inteiro
        nome = f"{parcela['parte']} 1 de {parcela['n']}"
        dentro = PG.carrega(pasta, nome)
        saem.append((PG._ultima(pasta, nome)['chave'], PG._ultima(pasta, PG.MARCA_DOS_DADOS)['chave'], repr(dentro['resultado']) + PG._ultima(pasta, nome)['sha256']))
    confere(lidas[0][outra] > 1 and lidas[1][outra] == 1 and lidas[0][P] == lidas[1][P] > 1, 'o segundo leu uma estação só da outra variável', lidas)
    confere(saem[0][:2] == saem[1][:2], 'banco inteiro e banco da parcela: as mesmas chaves', [x[:2] for x in saem])
    confere(saem[0][2] == saem[1][2] and len(saem[0][2]) > 50, 'e o mesmo resultado', [x[2][:300] for x in saem])


def t_banco_da_parcela():
    """[29/12/2026] Na parcela, só as covariáveis da variável dela; das outras, uma estação (o programa confere que não estão vazias)."""
    visto = []

    class Falso(PG.BC.Banco):
        def ler(self, estacoes, pedidos, ultima, raio):
            visto.append(pedidos)
            return pedidos, {}
    dias = np.arange(3)
    pedidos = {P: {'a': dias, 'b': dias}, 'vento': {'c': dias[:0], 'd': dias, 'e': dias}, 'vazia': {'f': dias[:0]}}
    f = F.banco_da_parcela(Falso('pasta'), {'parte': f'P7 {P} krigagem escolha', 'k': 1, 'n': 60}, [P, 'vento', 'vazia'])
    f.ler([], pedidos, 'u', 1.0)
    confere(visto[0][P] is pedidos[P], 'a variável da parcela vai inteira')
    confere(sorted(visto[0]) == sorted(pedidos) and list(visto[0]['vento']) == ['d'] and visto[0]['vazia'] == {}, 'das outras, só uma estação com dia', visto[0])
    confere(isinstance(f, PG.BC.Banco) and f.SÓ_ESTAÇÕES and f.pasta == 'pasta', 'continua sendo o banco das estações')
    para_com(ValueError, lambda: F.banco_da_parcela(Falso('x'), {'parte': 'P7 inventada krigagem escolha'}, [P]), 'parcela de variável desconhecida: para')
    recebidas = []
    def rodar(e, pasta):
        if e.get('até') == 'normais':
            return {'parou_em': 'normais', 'paradas': ['x']}
        recebidas.append(e['fonte_covariaveis'])
        return {'parou_em': None, 'paradas': []}
    b = Falso('pasta')
    F.um_trabalho(rodar, {'fonte_covariaveis': b}, nova(), [], [{'parte': f'P7 {P} referência blocos', 'k': 1, 'n': 1}], [P])
    recebidas[0].ler([], pedidos, 'u', 1.0)
    confere(len(recebidas) == 1 and recebidas[0] is not b and list(visto[-1]['vento']) == ['d'], 'o trabalho entrega ao programa o banco da parcela')
    F.um_trabalho(rodar, {'fonte_covariaveis': b}, nova(), [], [{'parte': f'P7 {P} referência blocos', 'k': 1, 'n': 1}])
    confere(recebidas[-1] is b, 'sem a lista das variáveis, o banco vai inteiro, como antes')


for t in (t_cifra, t_processo_à_parte, t_reaproveita, t_baixa_pecas, t_banco_da_parcela, t_banco_no_programa, t_o_que_sai, t_pedido, t_arquivos, t_processos_da_onda, t_piloto, t_liga_por_mes, t_roda, t_roda_piloto, t_fila):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        confere(False, f'exceção em {t.__name__}', repr(e))
        traceback.print_exc()
for x in pastas:
    shutil.rmtree(x, ignore_errors=True)
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
