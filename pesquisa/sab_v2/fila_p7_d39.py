"""[26/12/2026] A fila da validação cruzada (P7): um trabalho por parte, cada um numa máquina. Cada trabalho refaz a leitura e o controle de
qualidade (as séries das estações não saem da máquina), abre os pedaços das ondas anteriores, roda as suas parcelas e leva só a marca dos dados e
os pedaços que fez, cifrados com a senha do segredo SENHA_CAMADAS (nº 469 e 480). Não decide nada: a ordem é a do plano_p7_d39.
Falta, e não está aqui: a rodada final que junta tudo e faz a P8 (o que sai dela ainda não está decidido).
Uso, pelo arquivo da fila: `confere PEDIDO`; `trabalho PEDIDO RAIZ PASTA PROCESSOS CAMADAS BANCO PEÇAS SAÍDA`, com o trabalho em $TRABALHO.
[28/12/2026] Piloto de tempo e memória: `piloto-confere PEDIDO` monta só os trabalhos de PILOTO; `piloto PEDIDO RAIZ PASTA PROCESSOS CAMADAS
BANCO PEÇAS` roda um deles e não guarda nem envia nada: sai só o LOG."""
import csv
import hashlib
import json
import multiprocessing
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import plano_p7_d39 as PL                                                              # noqa: E402
import programa_fase1_d39 as PG                                                        # noqa: E402
import regras_producao_d39 as RG                                                       # noqa: E402
import rodada_fase1_d39 as RO                                                          # noqa: E402

SENHA = 'SENHA_CAMADAS'
PACOTE = 'p7.tar.enc'
CAMPOS = ('pode', 'codigo_sha256', 'srtm', 'marcas', 'camadas_da_rodada', 'banco_da_rodada', 'pedaços')
OPCIONAIS = ('reaproveita_da_rodada', 'conta_sha256')                                # [29/12/2026] a ida que só faz o que falta
ONDAS = 4                                    # escolha; modos; escolha da anomalia; modos da anomalia
MÁXIMO_DE_TRABALHOS = 256                    # o limite de uma matriz no GitHub
# [31/12/2026] 5º piloto (o "pode" dele de 31/12): trabalhos da 2ª etapa que devem ser dos mais pesados e já têm a escolha completa
PILOTO = ('precipitação referência uma estação 1 de 1', 'precipitação duas etapas uma estação 1 de 1', 'precipitação satélite blocos 1 de 1',
          'precipitação satélite uma estação 1 de 1', 'temperatura máxima do ar krigagem uma estação 1 de 1')
PROCESSOS_NA_ESCOLHA = {}                                                       # nenhum trabalho do piloto com outro número de processos


# ------------------------------------------------------------------------------------------------ cifra
def _openssl(*mais):
    if len(os.environ.get(SENHA, '')) < 24:
        raise ValueError(f'o segredo {SENHA} falta ou tem menos de 24 letras')
    return ['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '600000', '-pass', f'env:{SENHA}', *mais]     # como a das camadas


def cifra(pasta, arquivo):
    """Os arquivos de `pasta` num tar, direto para o openssl: o tar aberto não toca o disco."""
    comando = _openssl('-salt', '-out', arquivo + '.parcial')
    p = subprocess.Popen(comando, stdin=subprocess.PIPE)
    with p.stdin, tarfile.open(fileobj=p.stdin, mode='w|') as t:
        for raiz, _d, nomes in sorted(os.walk(pasta)):
            for n in sorted(nomes):
                t.add(os.path.join(raiz, n), arcname=os.path.relpath(os.path.join(raiz, n), pasta))
    if p.wait() != 0:
        raise ValueError('a cifra falhou')
    os.replace(arquivo + '.parcial', arquivo)


def abre(arquivo, destino):
    """O contrário da cifra. ValueError com a senha errada ou o arquivo estragado."""
    p = subprocess.Popen(_openssl('-d', '-in', arquivo), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    erro = None
    with p.stdout:
        try:
            with tarfile.open(fileobj=p.stdout, mode='r|') as t:
                t.extractall(destino, filter='data')
            while p.stdout.read(1 << 20):
                pass
        except tarfile.TarError as e:
            erro = e
    if p.wait() != 0 or erro is not None:
        raise ValueError(f'não abri {os.path.basename(arquivo)}: senha errada ou arquivo estragado')


# ------------------------------------------------------------------------------------------------ o que sai
def empacota(pasta, destino, ja):
    """Copia para `destino` só a marca dos dados e os pedaços da P7 que este trabalho fez (os de `ja`, trazidos de outros, não)."""
    linhas = {(x['parte'], x['chave']): x for x in RO._partes(pasta)}
    saem = [x for k, x in linhas.items() if PL.so_da_validacao(x['parte']) and (x['parte'] == PG.MARCA_DOS_DADOS or k not in ja)]
    os.makedirs(os.path.join(destino, 'partes'), exist_ok=True)
    for x in saem:
        if not PG._conferido(pasta, x):
            raise ValueError(f"{x['parte']}: o SHA-256 não bate")
        shutil.copyfile(os.path.join(pasta, x['arquivo']), os.path.join(destino, x['arquivo']))
    with open(os.path.join(destino, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, PG.COLUNAS)
        w.writeheader()
        w.writerows(saem)


# ------------------------------------------------------------------------------------------------ os trabalhos
def trabalhos(regras, n):
    """As ondas do plano_p7_d39 como trabalhos: {'nome', 'parcelas'}. A junta de uma escolha dividida não é um trabalho à parte: vai, antes, dentro
    de cada trabalho que precisa dela (a mesma conta, com a mesma saída), e leva o número de pedaços que tem de estar presente."""
    juntas, divididas, ondas = {}, {}, []
    códigos = {v: f'v{i}' for i, v in enumerate(dict.fromkeys(c['variável'] for c in regras['concorrentes']))}    # no nome do artefato
    for onda in PL.plano(regras, n):
        trabs = []
        for p in onda:
            if p['n'] == 1 and p['parte'] in divididas:
                juntas[p['parte'][:-len('escolha')]] = dict(p, pedaços=divididas[p['parte']])
                continue
            if p['parte'].endswith(' escolha') and p['n'] > 1:
                divididas[p['parte']] = p['n']
            antes = [] if p['parte'].endswith(' escolha') else [j for começo, j in juntas.items() if p['parte'].startswith(começo)]
            var = next(c['variável'] for c in regras['concorrentes'] if p['parte'].startswith(f"P7 {c['variável']} {c['nome']} "))
            trabs.append({'nome': f"{p['parte'][3:]} {p['k']} de {p['n']}", 'v': códigos[var], 'parcelas': antes + [p]})
        if len(trabs) > MÁXIMO_DE_TRABALHOS:
            raise ValueError(f'uma onda com {len(trabs)} trabalhos; o GitHub aceita {MÁXIMO_DE_TRABALHOS}')
        if trabs:
            ondas.append(trabs)
    return ondas


def faltam(ondas, linhas):
    """[29/12/2026] Tira das ondas os trabalhos que já terminaram certos noutra rodada. `linhas`: 'conclusão<tab>nome do trabalho' de cada trabalho
    dela, como a API do GitHub dá ('ondaN / nome'). Devolve (ondas sem eles, [{'onda', 'v', 'n'}] para copiar os pacotes)."""
    onde = {t['nome']: (i + 1, t['v']) for i, o in enumerate(ondas) for t in o}
    feitos = set()
    for linha in linhas:
        conclusão, _, nome = linha.partition('\t')
        if conclusão == 'success' and nome.startswith('reaproveita'):   # [29/12/2026] os copiados não aparecem como trabalhos prontos: seriam refeitos calados
            raise ValueError('a rodada a reaproveitar já reaproveitou outra; use o "Re-run failed jobs" nela')
        onda, barra, nome = nome.partition(' / ')
        if conclusão != 'success' or not barra or not onda.startswith('onda'):
            continue
        if nome not in onde or f'onda{onde[nome][0]}' != onda:
            raise ValueError(f'o trabalho pronto "{onda} / {nome}" não é deste pedido (a divisão mudou?)')
        feitos.add(nome)
    if not feitos:
        raise ValueError('a rodada a reaproveitar não tem nenhum trabalho pronto')
    conta = {}
    for nome in feitos:
        conta[onde[nome]] = conta.get(onde[nome], 0) + 1
    reuso = [{'onda': o, 'v': v, 'n': n} for (o, v), n in sorted(conta.items())]
    return [[t for t in o if t['nome'] not in feitos] for o in ondas], reuso


def trabalhos_do_piloto(regras, n):
    """Os trabalhos de PILOTO, tirados das ondas do pedido, na mesma forma dos da fila inteira."""
    por_nome = {t['nome']: t for o in trabalhos(regras, n) for t in o}
    falta = [x for x in PILOTO if x not in por_nome]
    if falta:
        raise ValueError(f'piloto: o pedido não tem {falta}')
    return [dict(por_nome[x], processos_escolha=PROCESSOS_NA_ESCOLHA[x]) if x in PROCESSOS_NA_ESCOLHA else por_nome[x] for x in PILOTO]


def _filho(cano, rodar, *args):
    r = rodar(*args)
    cano.send({'parou_em': r['parou_em'], 'paradas': list(r['paradas'])})          # o resto fica no disco, na pasta
    cano.close()


def noutro_processo(rodar, *args):
    """[29/12/2026] rodar(*args) num processo próprio, para a memória dele voltar toda para a máquina (o 3º piloto mediu 7,3 GB que não voltavam
    antes da parcela). Só muda a execução: as partes vão para o disco, como antes, e só voltam 'parou_em' e 'paradas'."""
    ctx = multiprocessing.get_context('fork')
    recebe, manda = ctx.Pipe(duplex=False)
    p = ctx.Process(target=_filho, args=(manda, rodar, *args))
    sys.stdout.flush()
    p.start()
    manda.close()
    while not recebe.poll(1) and p.is_alive():                                    # morto, os processos dele ainda seguram o cano: sem isto ficaria preso
        pass
    try:
        r = recebe.recv() if recebe.poll(0) else None
    except EOFError:
        r = None
    p.join()
    if r is None or p.exitcode != 0:
        raise RuntimeError(f'a passada até as normais parou com erro (saída {p.exitcode}); o motivo está no LOG')
    return r


class _BancoDaParcela(PG.BC.Banco):
    def __init__(self, banco, variável):
        super().__init__(banco.pasta)
        self.banco, self.variável = banco, variável

    def ler(self, estacoes, pedidos, ultima, raio):
        poucos = {v: p if v == self.variável else dict([x for x in p.items() if len(x[1])][:1]) for v, p in pedidos.items()}
        return self.banco.ler(estacoes, poucos, ultima, raio)


def banco_da_parcela(banco, parcela, variáveis):
    """[29/12/2026] O banco que só lê as covariáveis da variável da parcela: o programa lia as de todas, e usa só estas. Das outras vai uma estação,
    porque o programa confere que nenhuma covariável está vazia. O que a parcela recebe, e a chave dela, são os mesmos."""
    da = [v for v in set(variáveis) if parcela['parte'].startswith(f'P7 {v} ')]
    if len(da) != 1:
        raise ValueError(f"{parcela['parte']}: não é de uma das variáveis {sorted(set(variáveis))}")
    return _BancoDaParcela(banco, da[0])


def um_trabalho(rodar, extras, pasta, trazidas, parcelas, variáveis=()):
    """rodar(extras, pasta): o PG.rodar. Refaz até as normais, traz os pedaços das pastas `trazidas` e roda as parcelas. Devolve as partes da P7 que
    vieram de fora, para não voltarem a sair. `variáveis`: as das regras, para ler só as covariáveis da parcela."""
    r = noutro_processo(rodar, dict(extras, até='normais'), pasta)
    if r['parou_em'] != 'normais' or len(r['paradas']) != 1:
        raise ValueError(f"a rodada não chegou à parada das normais (parou em {r['parou_em']}); o motivo está no LOG")
    if trazidas:
        PG.junta_manifestos(pasta, trazidas, so=PL.so_da_validacao)          # recusa a marca de outros dados
    ja = {(x['parte'], x['chave']) for x in RO._partes(pasta) if x['parte'].startswith('P7 ')}
    for parcela in parcelas:
        n = parcela.get('pedaços')
        if n:                                                                # sem os pedaços, o programa faria a escolha inteira, de muitas horas
            tem = {x['parte'] for x in RO._partes(pasta)}
            falta = [k for k in range(1, n + 1) if f"{parcela['parte']} {k} de {n}" not in tem]
            if falta:
                raise ValueError(f"{parcela['parte']}: falta(m) o(s) pedaço(s) {falta} de {n}")
        banco = extras.get('fonte_covariaveis')
        mais = {} if banco is None or not variáveis else {'fonte_covariaveis': banco_da_parcela(banco, parcela, variáveis)}
        r = rodar(dict(extras, parcela=parcela, **mais), pasta)
        if r['parou_em'] or r['paradas']:
            raise ValueError(f"{parcela['parte']}: {r['paradas']}")
    return ja


# ------------------------------------------------------------------------------------------------ pedido
def confere_pedido(p):
    """ValueError no primeiro problema do pedido. Devolve {(variável, concorrente): (pedaços da escolha, pedaços dos modos)}."""
    if set(p) - set(OPCIONAIS) != set(CAMPOS):
        raise ValueError(f'pedido: falta(m) {sorted(set(CAMPOS) - set(p))} ou sobra(m) {sorted(set(p) - set(CAMPOS) - set(OPCIONAIS))}')
    antes, conta = p.get('reaproveita_da_rodada'), p.get('conta_sha256')
    if antes is None and conta is not None or antes is not None and not re.fullmatch(r'\d+', str(antes)):
        raise ValueError('pedido: reaproveita_da_rodada é o número de uma rodada, e conta_sha256 só vem com ela')
    if antes is not None and conta != PG.conta_sha():                     # [29/12/2026] os pedaços prontos só juntam com a mesma conta
        raise ValueError('pedido: conta_sha256 não é a da conta deste código: os pedaços prontos não serviriam')
    for c in ('camadas_da_rodada', 'banco_da_rodada'):
        if not re.fullmatch(r'\d+', str(p[c] or '')):
            raise ValueError(f'pedido: {c} é o número de uma rodada')
    RO.confere_pedido({'ida': 'normais', 'continua_da_rodada': None, **{c: p[c] for c in ('pode', 'codigo_sha256', 'srtm', 'marcas',
                                                                                             'camadas_da_rodada')}})
    regras = RO.regras_da_rodada()
    grupos = regras['dobras']['número_de_grupos']
    nomes = {(c['variável'], c['nome']): c for c in regras['concorrentes']}
    out = {}
    for chave_, par in p['pedaços'].items():
        k = tuple(chave_.split('|'))
        if k not in nomes or nomes[k]['método'] not in PG.ESCOLHA_À_PARTE:
            raise ValueError(f'pedido: pedaços: {chave_!r} não é um concorrente que se divide')
        if not (isinstance(par, list) and len(par) == 2 and all(isinstance(x, int) and x >= 1 and (x == 1 or x % grupos == 0) for x in par)):
            raise ValueError(f'pedido: pedaços de {chave_}: dois números, 1 ou múltiplos de {grupos} (veio {par!r})')
        out[k] = tuple(par)
    return out


def confere_arquivos(p, repo):
    """As altitudes e as marcas do pedido, pelo SHA-256, antes das horas de leitura."""
    try:
        with open(os.path.join(repo, p['marcas']['ficha']), encoding='utf-8') as f:
            marcas = json.load(f)['sha256']
        for rótulo, arquivo, sha in (('altitudes', p['srtm']['arquivo'], p['srtm']['sha256']), ('marcas', p['marcas']['arquivo'], marcas)):
            with open(os.path.join(repo, arquivo), 'rb') as f:
                if hashlib.sha256(f.read()).hexdigest() != sha:
                    raise ValueError(f'{rótulo}: o SHA-256 de {arquivo} não é o esperado')
    except (OSError, KeyError) as e:
        raise ValueError(f'altitudes ou marcas: falta {e}') from e


def _roda(p, repo, raiz, pasta, processos, camadas, banco, peças, saída):
    trabalho = json.loads(os.environ['TRABALHO'])
    confere_pedido(p)
    confere_arquivos(p, repo)
    _openssl()                                                     # a senha, antes das horas de leitura
    RO.confere_camadas(camadas)
    PG.BC.confere_banco(banco)
    os.makedirs(pasta, exist_ok=True)
    PG.junta_manifestos(pasta, [camadas])
    with open(os.path.join(repo, p['marcas']['ficha']), encoding='utf-8') as f:
        marcas = dict(json.load(f), caminho=os.path.join(repo, p['marcas']['arquivo']))
    extras = dict(RO.entradas_fixas(), camadas_prontas=True, arquivo_marcas_chirps=marcas, fonte_covariaveis=PG.BC.Banco(banco),
                  arquivo_srtm={'caminho': os.path.join(repo, p['srtm']['arquivo']), 'sha256': p['srtm']['sha256']})
    leitura, regras = RG.regras_leitura(raiz), RO.regras_da_rodada()
    with tempfile.TemporaryDirectory() as tmp:
        trazidas = []
        for d, _s, nomes in sorted(os.walk(peças)) if os.path.isdir(peças) else ():
            if PACOTE in nomes:
                trazidas.append(os.path.join(tmp, str(len(trazidas))))
                abre(os.path.join(d, PACOTE), trazidas[-1])
                os.remove(os.path.join(d, PACOTE))                   # para sobrar disco
        print(f'pacotes de ondas anteriores: {len(trazidas)}', flush=True)
        ja = um_trabalho(lambda e, x: PG.rodar(RO.lista(), raiz, leitura, regras, e, x, processos), extras, pasta, trazidas, trabalho['parcelas'],
                         [c['variável'] for c in regras['concorrentes']])
        if saída is None:                                            # piloto: nenhum pedaço é guardado nem enviado
            print('piloto: o trabalho terminou; nada é guardado', flush=True)
            return
        empacota(pasta, os.path.join(tmp, 'sai'), ja)
        os.makedirs(saída, exist_ok=True)
        cifra(os.path.join(tmp, 'sai'), os.path.join(saída, PACOTE))


def principal(args):
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    if os.environ.get('D39_POR_MES') == '1':                           # [28/12/2026] plano B, ligado nos trabalhos da onda (nº 543): a escolha da krigagem por mês do ano
        import krigagem_d39 as KR
        import krigagem_por_mes_d39 as KM
        KR.validacao_cruzada = KM.validacao_cruzada
        print('plano B ligado (D39_POR_MES=1): a escolha da krigagem um mês do ano por vez', flush=True)
    if args[:1] == ['confere'] and len(args) in (2, 3):                     # imprime as linhas que o arquivo da fila lê
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        ondas = trabalhos(RO.regras_da_rodada(), confere_pedido(p))
        confere_arquivos(p, repo)
        antes, reuso = p.get('reaproveita_da_rodada'), []
        if (antes is None) != (len(args) == 2):
            raise ValueError('a lista dos trabalhos prontos vai junto, e só, com reaproveita_da_rodada no pedido')
        if antes is not None:
            with open(args[2], encoding='utf-8') as f:
                ondas, reuso = faltam(ondas, f.read().splitlines())
        print(f"camadas={p['camadas_da_rodada']}\nbanco={p['banco_da_rodada']}\nde={antes or ''}")
        print('reuso=' + json.dumps(reuso, separators=(',', ':')))
        for i in range(ONDAS):
            print(f'onda{i + 1}=' + json.dumps(ondas[i] if i < len(ondas) else [], ensure_ascii=False, separators=(',', ':')))
        return 0
    if args[:1] == ['trabalho'] and len(args) == 9:
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        _roda(p, repo, args[2], args[3], int(args[4]), *args[5:])
        return 0
    if args[:1] == ['piloto-confere'] and len(args) == 2:
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        trabs = trabalhos_do_piloto(RO.regras_da_rodada(), confere_pedido(p))
        confere_arquivos(p, repo)
        print(f"camadas={p['camadas_da_rodada']}\nbanco={p['banco_da_rodada']}")
        print('onda1=' + json.dumps(trabs, ensure_ascii=False, separators=(',', ':')))
        return 0
    if args[:1] == ['piloto'] and len(args) == 8:
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        _roda(p, repo, args[2], args[3], int(args[4]), *args[5:], None)
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(principal(sys.argv[1:]))
