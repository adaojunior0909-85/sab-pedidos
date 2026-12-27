"""Teste sintético do rodada_fase1_d39.py e das paradas novas do programa ('cadastro' e 'covariáveis'). Escrito ANTES do código (regra 5). Dados inventados; sem Earth Engine, sem rede, sem dado real; grava só em pastas temporárias.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_rodada_fase1_d39.py"""
import contextlib
import copy
import csv
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import numpy as np                                                                    # noqa: E402

import admissao_d39 as ADM                                                            # noqa: E402
import leitor_covariaveis_d39 as LC                                                   # noqa: E402
import programa_fase1_d39 as PG                                                       # noqa: E402
import regras_producao_d39 as RG                                                      # noqa: E402
import rodada_fase1_d39 as RO                                                         # noqa: E402
import teste_etapas_fase1_d39 as TF                                                   # noqa: E402
import teste_leitor_covariaveis_d39 as TL                                             # noqa: E402

P, TN = 'precipitação', 'temperatura mínima do ar'
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:700])


def erro(f, *a, **k):
    try:
        f(*a, **k)
    except (ValueError, SystemExit) as e:
        return str(e)
    return ''


def calado(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return f(*a, **k)


def leitura_e_extras():
    ev = TF.volume(TF.base())
    leitura = {'cadastro': ev['cadastro'], 'séries': ev['séries'], 'vento': ev.get('vento'), 'janela_das_automáticas': ev.get('janela_das_automáticas')}
    for c in leitura['cadastro']:
        c['região'] = c.get('região') or 'Sul'
    extras = {k: v for k, v in ev.items() if k not in leitura}
    b = sorted({k[:2] for k in leitura['séries'] if k[0] == 'GHCN-Daily'})
    vs = sorted({k[2] for k in leitura['séries'] if k[0] == 'GHCN-Daily'})
    extras['camada_da_estação'] = {(c['rede'], c['estação']): 'B' if c['rede'] == 'GHCN-Daily' else 'A' for c in leitura['cadastro']}
    extras['camadas'] = {'decisão': [{'variável': v, 'situação': 'uma só aprovada', 'entram': [{'fonte': 'GHCN-Daily · B', 'situação': 'entra',
                         'regiões_fora': [], 'climas_fora': []}]} for v in vs], 'climas': {x: 'Cfa' for x in b}}
    return leitura, extras


def nova():
    return tempfile.mkdtemp(prefix='rodada_')


def t_regras():
    antes = copy.deepcopy(RG.regras())
    r = RO.regras_da_rodada()
    confere('regras: só entram as três chaves pendentes', {k: v for k, v in r.items() if k not in ('concorrentes', 'decisão', 'satélite')} ==
            {k: v for k, v in antes.items() if k not in ('decisão', 'satélite')}
            and {k: v for k, v in r['decisão'].items() if k != 'satélite'} == antes['decisão']
            and {k: v for k, v in r['satélite'].items() if k != 'fim'} == antes['satélite'])
    confere('regras: o CHIRPS até 31/12/2025, e as regras de produção não mudam', r['satélite']['fim'] == PG.DATA_FINAL == date(2025, 12, 31) and RG.regras() == antes)
    confere('regras: MS-1', r['decisão']['satélite'] == {'variável': P, 'método': 'satélite'})
    por = {}
    for c in r['concorrentes']:
        por.setdefault(c['variável'], []).append(c)
    confere('concorrentes: a referência e todos os obrigatórios do programa, nas seis variáveis',
            {v: {c['nome'] for c in x} for v, x in por.items()} == {v: {'referência', *n} for v, n in PG.OBRIGATÓRIOS.items()}, {v: [c['nome'] for c in x] for v, x in por.items()})
    confere('concorrentes: ordem do §3, passo 5', [c['nome'] for c in por[P]] == ['referência', 'krigagem', 'anomalia', 'duas etapas', 'satélite'] and
            [c['nome'] for c in por[TN]] == ['referência', 'krigagem', 'anomalia', 'gradiente', 'ADW com altitude'])
    n = {c['nome']: len(c['candidatos']) for c in por[P] + por[TN]}
    confere('candidatos: LC-1 (8 na krigagem, 8 no satélite, 2 na anomalia, 3 no gradiente, 3 limiares, 1 no resto)', n ==
            {'referência': 1, 'krigagem': 8, 'anomalia': 2, 'duas etapas': 3, 'satélite': 8, 'gradiente': 3, 'ADW com altitude': 1}, n)
    confere('candidatos: o CHIRPS só no satélite', all(('CHIRPS' in x.get('covariáveis', ())) == (c['nome'] == 'satélite') for v in por.values() for c in v for x in c['candidatos']))
    confere('método do autor na referência', all(c['método'] == antes['interpolação']['método_da_referência'][v] for v, x in por.items() for c in x if c['nome'] == 'referência'))


def regras_pequenas():
    r = copy.deepcopy(TF.REGRAS)
    r['satélite'] = dict(RG.regras()['satélite'], fim=date(2010, 12, 31))
    r['decisão'] = dict(r['decisão'], satélite={'variável': P, 'método': 'satélite'})
    r['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    base = [c for c in r['concorrentes'] if c['variável'] == P and c['nome'] == 'referência']
    cand = {'variável': P, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude', 'ERA5-Land')}
    r['concorrentes'] = base + [{'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': [cand]}]
    return r


def partes(pasta):
    if not os.path.exists(os.path.join(pasta, PG.MANIFESTO)):
        return []
    with open(os.path.join(pasta, PG.MANIFESTO), encoding='utf-8', newline='') as f:
        return [x['parte'] for x in csv.DictReader(f)]


def t_paradas():
    leitura, extras = leitura_e_extras()
    regras, pasta = regras_pequenas(), nova()
    try:
        r = calado(PG.depois_da_leitura, leitura, dict(extras, até='cadastro'), regras, pasta)
        confere('1ª ida: para no cadastro, sem as marcas e sem nenhuma parte', r['parou_em'] == 'cadastro' and len(r['paradas']) == 1 and not partes(pasta) and
                os.path.exists(os.path.join(pasta, 'CADASTRO_PRECIPITACAO.csv')) and len(r['cadastro_das_marcas']) == 64, r['paradas'])
        sem = dict(regras, decisão={k: v for k, v in regras['decisão'].items() if k != 'satélite'})
        r = calado(PG.depois_da_leitura, leitura, dict(extras, até='cadastro'), sem, pasta)
        confere('1ª ida sem o satélite nas regras: erro, e não uma parada vazia', r['parou_em'] == 'marcas do CHIRPS', r['paradas'])
        x = dict(extras, até='cadastro', camada_da_estação={})
        r = calado(PG.depois_da_leitura, leitura, x, regras, pasta)
        confere('1ª ida: estação sem camada já aparece nela', len(r['paradas']) == 2 and 'sem camada' in r['paradas'][1], r['paradas'])
        # 3ª ida: só as covariáveis
        ex = dict(extras, listas_chirps={'2003-01': []})
        ee = TL.EE()
        r = calado(PG.depois_da_leitura, leitura, dict(ex, até='covariáveis', fonte_covariaveis=LC.FonteEE(ee)), regras, pasta)
        ps = partes(pasta)
        confere('3ª ida: lê as covariáveis e para antes da P7', r['parou_em'] == 'covariáveis lidas' and any(p.startswith('covariáveis ') for p in ps) and
                not any(p.startswith('P7') for p in ps) and len(ee.pedidos) > 0 and os.path.exists(os.path.join(pasta, 'COVARIAVEIS_RELATORIO.csv')), (r['paradas'], ps))
        ee2 = TL.EE()
        calado(PG.depois_da_leitura, leitura, dict(ex, até='covariáveis', fonte_covariaveis=LC.FonteEE(ee2)), regras, pasta)
        confere('3ª ida de novo: nada é relido', not ee2.pedidos and partes(pasta) == ps)
        r = calado(PG.depois_da_leitura, leitura, dict(ex, até='covariáveis'), regras, pasta)
        confere('3ª ida sem o Earth Engine: para e diz', r['parou_em'] == 'covariáveis' and 'fonte' in r['paradas'][0], r['paradas'])
        r = calado(PG.depois_da_leitura, leitura, dict(ex, até='normais'), regras, pasta)
        confere('2ª ida: a parada das normais segue', r['parou_em'] == 'normais', r['paradas'])
        r = calado(PG.depois_da_leitura, leitura, dict(ex, até='P7'), regras, pasta)
        confere('outro lugar: erro', r['parou_em'] == 'entradas', r['paradas'])
    finally:
        shutil.rmtree(pasta)


def pedido(**mais):
    p = {'ida': 'cadastro', 'pode': 'inventado para o teste', 'codigo_sha256': PG.codigo_sha(), 'srtm': {'arquivo': 'x.csv', 'sha256': 'a' * 64}, 'marcas': None, 'continua_da_rodada': None}
    return dict(p, **mais)


def t_pedido():
    confere('pedido certo passa', not erro(RO.confere_pedido, pedido()), erro(RO.confere_pedido, pedido()))
    ficha = {'arquivo': 'pesquisa/x/MARCAS_CHIRPS.csv', 'ficha': 'pesquisa/x/MARCAS_CHIRPS.json'}
    confere('2ª ida com as marcas passa', not erro(RO.confere_pedido, pedido(ida='normais', marcas=ficha)))
    confere('ida das camadas, e a normais com o resultado dela, passam', not erro(RO.confere_pedido, pedido(ida='camadas', marcas=ficha)) and
            not erro(RO.confere_pedido, pedido(ida='normais', marcas=ficha, camadas_da_rodada='123')) and
            not erro(RO.confere_pedido, pedido(ida='covariáveis', marcas=ficha, camadas_da_rodada='123', continua_da_rodada='45')))
    ruins = {'camadas sem ser número': pedido(ida='normais', marcas=ficha, camadas_da_rodada='x'), 'camadas na ida camadas': pedido(ida='camadas', marcas=ficha, camadas_da_rodada='1'),
             'ida': pedido(ida='tudo'), 'pode': pedido(pode=' '), 'codigo': pedido(codigo_sha256='b' * 64),
             'srtm': pedido(srtm={'arquivo': 'x'}),
             'marcas': pedido(ida='normais'), 'continua': pedido(continua_da_rodada='abc'), 'a mais': dict(pedido(), outra=1)}
    for nome, p in ruins.items():
        confere(f'pedido ruim para: {nome}', erro(RO.confere_pedido, p))
    falta = pedido()
    del falta['pode']
    confere('pedido sem um dos campos para, com o nome dele', 'pode' in erro(RO.confere_pedido, falta))


def t_insumos():
    raiz, orig = nova(), nova()
    try:
        cont = {'d17/postos/1.npz': b'um', 'd17/sab/lixo.npz': b'fora', 'v19r/ana_lista.csv': b'dois'}
        cam = os.path.join(orig, 'p.tar.gz')
        with tarfile.open(cam, 'w:gz') as t:
            for n, b in cont.items():
                i = tarfile.TarInfo(n)
                i.size = len(b)
                t.addfile(i, io.BytesIO(b))
        sha = hashlib.sha256(open(cam, 'rb').read()).hexdigest()
        quer = {'d17/postos/1.npz', 'v19r/ana_lista.csv'}
        RO.extrai(cam, sha, quer, raiz)
        tem = {os.path.relpath(os.path.join(a, f), raiz) for a, _d, fs in os.walk(raiz) for f in fs}
        confere('insumos: só saem do pacote os arquivos da lista', tem == quer, tem)
        confere('insumos: pacote com outro SHA-256 para', 'SHA-256' in erro(RO.extrai, cam, 'b' * 64, quer, raiz))
        confere('insumos: arquivo da lista que falta no pacote para', 'falta' in erro(RO.extrai, cam, sha, quer | {'d17/postos/2.npz'}, raiz))
    finally:
        shutil.rmtree(raiz)
        shutil.rmtree(orig)
    lista = RO.lista()
    onde = RO.de_onde(lista)
    lidas = [l for l in lista if l['rede'] in RO.REF.LEITORES]
    nomes = {n for _u, _s, ns in onde for n in ns}
    confere('insumos: todo arquivo que o leitor lê tem de onde vir, e o cadastro do GHCN-Daily também', {l['arquivo'] for l in lidas} | {'ghcnd/ghcnd-stations.txt'} == nomes,
            (len(lidas), len(nomes)))
    confere('insumos: nada das redes sem leitor é baixado', not any('ghcnh' in n or 'brdwgd' in n for n in nomes))
    confere('insumos: cada pacote com endereço e SHA-256', all(u.startswith('https://github.com/adaojunior0909-85/sab-pedidos/releases/download/') and len(s) == 64 for u, s, _n in onde))


def t_entradas():
    ex = RO.entradas_fixas()
    confere('coordenadas: as 22.922 da admissão gravada, com a distância de quem está fora', len(ex['coordenadas']) == 22922 and
            sum(not c['dentro_do_brasil'] for c in ex['coordenadas']) == 60 and all(c['distância_à_divisa_km'] >= 0 for c in ex['coordenadas']))
    adm = ADM.coordenada(ex['coordenadas'], RG.regras())
    confere('coordenadas: a mesma admissão do sorteio (2 fora)', sum(not a['admitida'] for a in adm) == 2)
    confere('rede guardada: a do sorteio gravado', len(ex['guardada']['guardados']) == 986, len(ex['guardada']['guardados']))


def t_publica():
    pasta, saida = nova(), nova()
    try:
        for n in ('CADASTRO_PRECIPITACAO.csv', 'NORMAIS_CONTAGEM.csv', 'CONTAGEM_SERIES.csv', 'segredo.txt'):
            open(os.path.join(pasta, n), 'w').write('x')
        os.makedirs(os.path.join(pasta, 'partes'))
        linhas = []
        for nome in ('P0 leitura BDMEP 1', 'P1-P6', 'camadas', 'covariáveis 1981'):
            arq = 'partes/' + nome.replace(' ', '_') + '.pkl'
            open(os.path.join(pasta, arq), 'wb').write(nome.encode())
            linhas.append({'parte': nome, 'chave': 'c', 'arquivo': arq, 'sha256': hashlib.sha256(nome.encode()).hexdigest(), 'segundos': 1, 'pico_MB': 1, 'quando': 'x'})
        with open(os.path.join(pasta, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, PG.COLUNAS)
            w.writeheader()
            w.writerows(linhas)
        RO.separa(pasta, saida)
        tem = {os.path.relpath(os.path.join(a, f), saida) for a, _d, fs in os.walk(saida) for f in fs}
        confere('publica: só os resumos e as partes das covariáveis; nenhuma série de estação', tem == {'resumos/CADASTRO_PRECIPITACAO.csv', 'resumos/NORMAIS_CONTAGEM.csv',
                'covariaveis/partes/covariáveis_1981.pkl', 'covariaveis/' + PG.MANIFESTO}, tem)
        outra = nova()
        PG.junta_manifestos(outra, [os.path.join(saida, 'covariaveis')])
        confere('publica: as covariáveis guardadas voltam numa rodada seguinte', partes(outra) == ['covariáveis 1981'])
        shutil.rmtree(outra)
    finally:
        shutil.rmtree(pasta)
        shutil.rmtree(saida)


def t_camadas():
    """[25/12/2026] O que passa da ida 'camadas' para a 'normais': só a parte 'camadas', cifrada como no workflow, e nada mais."""
    pasta, solto, volta = nova(), nova(), nova()
    try:
        os.makedirs(os.path.join(pasta, 'partes'))
        linhas = []
        for nome in ('P0 leitura BDMEP 1', 'camadas', 'P1-P6'):
            arq = 'partes/' + nome.replace(' ', '_') + '.pkl'
            open(os.path.join(pasta, arq), 'wb').write(nome.encode())
            linhas.append({'parte': nome, 'chave': 'c', 'arquivo': arq, 'sha256': hashlib.sha256(nome.encode()).hexdigest(), 'segundos': 1, 'pico_MB': 1, 'quando': 'x'})

        def manifesto(onde, ls):
            with open(os.path.join(onde, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, PG.COLUNAS)
                w.writeheader()
                w.writerows(ls)
        manifesto(pasta, linhas)
        confere('guarda_camadas pela linha de comando', RO.principal(['guarda_camadas', pasta, solto]) == 0)
        tem = {os.path.relpath(os.path.join(a, f), solto) for a, _d, fs in os.walk(solto) for f in fs}
        confere('camadas: só a parte dela, o manifesto e o código; nenhuma leitura nem série', tem == {'partes/camadas.pkl', PG.MANIFESTO, RO.CAMADAS}, tem)
        yml = open(os.path.join(AQUI, '..', '..', '.github', 'workflows', 'fase1_d39.yml'), encoding='utf-8').read()
        cifra, abre = (next(l.strip() for l in yml.split('\n') if t in l) for t in ('openssl enc -aes', 'openssl enc -d'))
        amb = dict(os.environ, RUNNER_TEMP=volta, SENHA_CAMADAS='inventada-para-o-teste-0123456789')
        os.makedirs(os.path.join(volta, 'camadas_cifrado'))
        shutil.copytree(solto, os.path.join(volta, 'camadas_aberto'))
        roda = lambda c, a: subprocess.run(['bash', '-eo', 'pipefail', '-c', c], env=a, capture_output=True).returncode          # noqa: E731
        confere('camadas: a linha do workflow cifra', roda(cifra, amb) == 0)
        cru = open(os.path.join(volta, 'camadas_cifrado', 'camadas.tar.enc'), 'rb').read()
        confere('camadas: cifrado, nada se lê', cru.startswith(b'Salted__') and b'camadas' not in cru and b'MANIFESTO' not in cru)
        confere('camadas: com outra senha não abre', roda(abre + ' && tar -tf "$RUNNER_TEMP/camadas.tar"', dict(amb, SENHA_CAMADAS='outra-senha-inventada-0123456')) != 0)
        aberto = os.path.join(volta, 'camadas')
        os.makedirs(aberto)
        confere('camadas: com a senha certa volta', roda(abre + ' && tar -xf "$RUNNER_TEMP/camadas.tar" -C "$RUNNER_TEMP/camadas"', amb) == 0)
        confere('camadas: o pacote certo passa', not erro(RO.confere_camadas, aberto), erro(RO.confere_camadas, aberto))
        confere('camadas: sem o pacote, para', 'não chegou' in erro(RO.confere_camadas, None) and 'não chegou' in erro(RO.confere_camadas, pasta))
        with open(os.path.join(aberto, RO.CAMADAS), 'w', encoding='utf-8') as f:
            json.dump({'conta_sha256': 'b' * 64}, f)
        confere('camadas: feito com outro código, para antes da leitura', 'outro código' in erro(RO.confere_camadas, aberto))
        with open(os.path.join(aberto, RO.CAMADAS), 'w', encoding='utf-8') as f:            # pacote do formato antigo
            json.dump({'codigo_sha256': PG.conta_sha()}, f)
        confere('camadas: pacote sem o campo conta_sha256 não serve', 'outro código' in erro(RO.confere_camadas, aberto))
        with open(os.path.join(solto, RO.CAMADAS), encoding='utf-8') as f:
            confere('camadas: o pacote leva o SHA do código que faz a conta, no campo conta_sha256', json.load(f) == {'conta_sha256': PG.conta_sha()})
        shutil.copyfile(os.path.join(solto, RO.CAMADAS), os.path.join(aberto, RO.CAMADAS))
        open(os.path.join(aberto, 'partes', 'camadas.pkl'), 'wb').write(b'mexido')
        confere('camadas: arquivo mexido, para', 'SHA-256' in erro(RO.confere_camadas, aberto))
        manifesto(aberto, linhas)
        confere('camadas: com outra parte junto, para', 'outras partes' in erro(RO.confere_camadas, aberto))
    finally:
        for x in (pasta, solto, volta):
            shutil.rmtree(x)


def t_roda():
    """O caminho inteiro da rodada, com a leitura trocada por dados inventados e sem nada baixado."""
    leitura, extras = leitura_e_extras()
    repo, pasta = nova(), nova()
    visto = {}

    def rodar(lista, raiz, rl, regras, ex, p, processos):
        visto.update(ex=ex, regras=regras)
        r = calado(PG.depois_da_leitura, leitura, dict(extras, até=ex['até']), regras_pequenas(), p)
        return dict(r, clima_fora_do_pixel=[])
    real = PG.rodar
    try:
        srtm = os.path.join(repo, 'srtm.csv')
        open(srtm, 'w').write('x')
        ped = pedido(srtm={'arquivo': 'srtm.csv', 'sha256': hashlib.sha256(b'x').hexdigest()})
        cam = os.path.join(repo, 'pedido.json')
        json.dump(ped, open(cam, 'w', encoding='utf-8'), ensure_ascii=False)
        PG.rodar = rodar
        cod = calado(RO.roda, cam, repo, '/nada', pasta, 1)
        res = json.load(open(os.path.join(pasta, 'RESUMO_RODADA.json'), encoding='utf-8'))
        confere('rodada: a parada pedida é o fim certo (código 0)', cod == 0 and res['parou_em'] == 'cadastro' and res['terminou_onde_devia'] is True, res)
        confere('rodada: as opções chegam ao programa', visto['regras'] == RO.regras_da_rodada() and visto['ex']['até'] == 'cadastro' and visto['ex']['arquivo_srtm']['caminho'] == srtm and visto['ex']['guardada']['guardados'], visto['ex'].keys())
        confere('rodada: o resumo diz a data final, o código e o pedido', res['pedido'] == ped and res['data_final'] == '2025-12-31' and res['numpy'] == np.__version__)

        json.dump(dict(pedido(ida='normais', marcas={'arquivo': 'srtm.csv', 'ficha': 'f.json'}, camadas_da_rodada='9'), srtm=ped['srtm']), open(cam, 'w', encoding='utf-8'))
        json.dump({}, open(os.path.join(repo, 'f.json'), 'w'))
        visto.clear()
        confere('rodada: pediu as camadas de antes e elas não vieram: para antes da leitura', 'não chegou' in erro(RO.roda, cam, repo, '/nada', pasta, 1) and not visto)
        json.dump(ped, open(cam, 'w', encoding='utf-8'), ensure_ascii=False)

        def outra(*a, **k):
            return {'parou_em': 'P1-P6', 'paradas': ['OD-2: 3 pares'], 'quadros': {}}
        PG.rodar = outra
        confere('rodada: parada do protocolo dá código 1, com o motivo no resumo', calado(RO.roda, cam, repo, '/nada', pasta, 1) == 1 and
                'OD-2' in json.load(open(os.path.join(pasta, 'RESUMO_RODADA.json'), encoding='utf-8'))['paradas'][0])
    finally:
        PG.rodar = real
        shutil.rmtree(repo)
        shutil.rmtree(pasta)


def t_workflow():
    cam = os.path.join(AQUI, '..', '..', '.github', 'workflows', 'fase1_d39.yml')
    t = open(cam, encoding='utf-8').read()
    confere('fila: só dispara quando muda o arquivo do pedido; sem horário nem disparo por outro', "paths: ['pesquisa/fase1_d39/PEDIDO.json']" in t and
            'schedule' not in t and 'pull_request' not in t and 'branches: [validacoes-2]' in t)
    confere('fila: o robô só lê o repositório', 'contents: read' in t and 'write' not in t)
    confere('fila: a credencial só na 3ª ida, e apagada', t.count('secrets.EE_CREDENCIAL') == 1 and "ida == 'covariáveis'" in t and 'rm -f ~/.config/earthengine/credentials' in t)
    confere('fila: a senha das camadas é conferida antes de baixar os dados, e o que sobe é só o arquivo cifrado', t.index('Conferir a senha das camadas') < t.index('Baixar os dados')
            and 'path: ${{ runner.temp }}/camadas_cifrado/camadas.tar.enc' in t and 'path: ${{ runner.temp }}/camadas_aberto' not in t and t.count('secrets.SENHA_CAMADAS') == 3)
    confere('fila: na ida "covariáveis", dos resumos só sai o RESUMO_RODADA.json; nas outras, a pasta inteira',
            [l.strip() for l in t.split('\n') if 'saida/resumos' in l] == ["path: ${{ runner.temp }}/saida/resumos${{ steps.pedido.outputs.ida == 'covariáveis' && '/" + RO.RESUMO + "' || '' }}"])
    confere('fila: opções numéricas fixas', all(x in t for x in ('OPENBLAS_NUM_THREADS', 'OPENBLAS_CORETYPE', 'NPY_DISABLE_CPU_FEATURES', 'numpy==', 'pandas==')))
    confere('fila: pedido ruim para antes de baixar', 'shell: bash' in t[t.index('id: pedido'):t.index('Baixar os dados')])
    cam = os.path.join(AQUI, '..', 'fase1_d39', 'PEDIDO.json')
    if os.path.exists(cam):
        with open(cam, encoding='utf-8') as f:
            p = json.load(f)
        confere('o pedido que está no repositório tem todos os campos e o "pode"', set(p) - set(RO.CAMPOS_A_MAIS) == set(RO.CAMPOS) and p['pode'].strip(), p)
    else:
        confere('sem pedido no repositório: nada dispara', True)


if __name__ == '__main__':
    for t in (t_regras, t_paradas, t_pedido, t_insumos, t_entradas, t_publica, t_camadas, t_roda, t_workflow):
        try:
            t()
        except Exception as e:  # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('FALHOU (exceção) em', t.__name__, repr(e))
            traceback.print_exc()
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
