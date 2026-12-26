"""As idas da fase 1 do D39 à fila (nota do nº 389 no ROTEIRO_FASE1_D39.md): lê o pedido, baixa os dados das Releases, monta as entradas que o
programa pede e roda o programa_fase1_d39 até a parada certa. Escrito depois do teste teste_rodada_fase1_d39.py.

  1ª ida, 'cadastro':     lê e confere os dados e grava o CADASTRO_PRECIPITACAO.csv; depois o responsável roda a celula_marcas_vz1.py no Colab;
  2ª ida, 'normais':      com as marcas, o controle de qualidade até as dobras, o NORMAIS_CONTAGEM.csv e o CONTAGEM_SERIES.csv;
     [25/12/2026] em duas partes, para caber no tempo: 'camadas' (leitura e teste das camadas B e C) e 'normais' (leitura e o resto), com o
     resultado do teste trazido da primeira;
  3ª ida, 'covariáveis':  só a leitura do ERA5-Land e do CHIRPS (Earth Engine, só leitura), antes da P7.
Nenhuma delas calcula erro da validação cruzada.

O pedido é o pesquisa/fase1_d39/PEDIDO.json, que só entra no repositório com um "pode" do responsável; sem ele nada dispara:
  {"ida", "pode" (as palavras dele, com a hora), "codigo_sha256" (o do código revisado: comando "sha"), "srtm": {"arquivo", "sha256"},
   "marcas": null ou {"arquivo", "ficha"}, "continua_da_rodada": null ou o número da rodada que parou no meio,
   "camadas_da_rodada": null (ou sem o campo) ou o número da rodada 'camadas', nas idas 'normais' e 'covariáveis'}
A data final dos dados e a do CHIRPS (PS-1) são a DATA_FINAL do programa, 31/12/2025; as listas dos concorrentes e o método do satélite (MS-1) entram
aqui, por fora do regras_producao_d39.py, que não muda (QV-4).

[24/12/2026] nº 429, "pode" do responsável de 24/12/2026, 21:50:37 UTC: o LOG mostra a hora de início e fim de cada etapa (tempo_d39.py), e o
RESUMO_RODADA.json é regravado a cada etapa. Se o tempo acabar, o aviso do sistema (SIGTERM, do `timeout` do workflow) grava o resumo com o que terminou e
onde parou; se a rodada morrer sem aviso (memória, por exemplo), fica o último resumo. ⚠ Nada se retoma: as séries não saem da máquina.

O que sai para fora da máquina (separa): só os CSV de resumo da lista RESUMOS e as partes 'covariáveis' (ERA5-Land e CHIRPS nas estações). As séries das
estações nunca saem: o repositório é público. Por isso cada ida refaz a leitura; só as covariáveis voltam da rodada anterior.
[25/12/2026] Sai também, na ida 'camadas', a parte 'camadas' (decisão, tabelas do teste e resumos por estação, sem nenhuma série), só cifrada pelo
workflow com a senha do segredo SENHA_CAMADAS, que o responsável cria (guarda_camadas). A decisão não aparece no LOG nem nos resumos.
Leituras declaradas (⚠):
  ⚠ ordem dos concorrentes, que desempata (D39 §3, passo 5): referência, krigagem, anomalia, duas etapas, gradiente, ADW com altitude; satélite por fora;
  ⚠ as coordenadas e a rede guardada são as do sorteio gravado em 22/12/2026, com o SHA-256 conferido; na admissão, "acima de 1,5 grau" é a estação
    longe demais da divisa para medir, e entra como distância infinita;
  ⚠ a SB-1 lado a lado não está nestas idas: ela vem depois da decisão (nº 413).
Uso: rodada_fase1_d39.py confere|baixa|roda|separa (ver principal).
"""
import copy
import csv
import hashlib
import io
import json
import multiprocessing
import os
import platform
import re
import shutil
import signal
import sys
import tarfile
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
if AQUI not in sys.path:
    sys.path.insert(0, AQUI)

import numpy as np                                                                    # noqa: E402

import anomalia_d39 as AN                                                             # noqa: E402
import climas_d39 as CL                                                               # noqa: E402
import duas_etapas_d39 as DE                                                          # noqa: E402
import gradiente_d39 as GD                                                            # noqa: E402
import krigagem_d39 as KR                                                             # noqa: E402
import leitura_d39 as REF                                                             # noqa: E402
import programa_fase1_d39 as PG                                                       # noqa: E402
import regras_producao_d39 as RG                                                      # noqa: E402
import tempo_d39 as TE                                                                # noqa: E402

P, TN = PG.P, PG.TN
IDAS = {'cadastro': 'cadastro', 'camadas': 'camadas prontas', 'normais': 'normais', 'covariáveis': 'covariáveis lidas'}                       # {ida: onde o programa para}
CAMPOS = ('ida', 'pode', 'codigo_sha256', 'srtm', 'marcas', 'continua_da_rodada')
CAMPOS_A_MAIS = ('camadas_da_rodada',)                                     # [25/12/2026] o pedido antigo, sem ele, continua valendo
RESUMO = 'RESUMO_RODADA.json'
CAMADAS = 'CAMADAS.json'                                                   # dentro do pacote cifrado: o SHA-256 do código que faz a conta
SEM_TERMINAR = 'a rodada parou sem terminar esta etapa; o motivo, se houver, está no LOG'
SEM_TEMPO = 'o tempo acabou (ou a máquina mandou parar) antes do fim da rodada'
RESUMOS = ('CADASTRO_PRECIPITACAO.csv', CL.LISTA_FORA, 'NORMAIS_CONTAGEM.csv', 'DIAS_SEM_STATUS_ANA.csv', PG.SEM_DADO,
           'CONFERENCIA_DIA_INSOLACAO.csv', 'COVARIAVEIS_RELATORIO.csv', PG.MANIFESTO, RESUMO)
# [26/12/2026] o CONTAGEM_SERIES.csv não sai: por rede e região, ele deixa deduzir a decisão das camadas (nº 439). A rodada que precisar dele o refaz.
LISTA = os.path.join(AQUI, '..', 'resultados_d39', 'LISTA_CONGELADA_FASE1_D39.csv.gz')
SHA_LISTA = '6421dae441353a3b90e1219dfa440027bff0f07a4e080ed09cd2ede6529a0728'
GUARDADA = os.path.join(AQUI, '..', 'resultados_d39', 'rede_guardada_20261222T105857Z.json')
SHA_GUARDADA = 'f4db9598edb499a1c19f65c127423234ab67518de3ffa32bfe334eac1914570f'
_BASE = 'https://github.com/adaojunior0909-85/sab-pedidos/releases/download/'
PACOTES = {'d17_2026-12-07.tar.gz': ('pacotes-2026-12-07', '05c55ebdcaa0e43a245d982d8c4df3938a00c6bc72e1b4c3895810a618e73d36'),
           'v19r_2026-12-11.tar.gz': ('pacotes-2026-12-11', 'f35dc410c2bca24c1b095db3efac9d3c0b44b58ce8e6e4c11ae62cae695cbe9e'),
           'redes_drive_2026-12-22.tar.gz': ('pacotes-2026-12-22', '18f2f93b26f5b964a99e79d252cb670926fa6ce49c162c258945fca3db1485b6')}
DRIVE = 'redes_drive_2026-12-22.tar.gz'                                    # a cópia, em Release, do que a lista diz estar no Drive (nº 341 em diante)
LONGE = 'acima de 1,5 grau'                                                # como a admissão gravada escreve
CADASTRO_GHCND = 'ghcnd/ghcnd-stations.txt'


def _bytes_conferidos(caminho, sha):
    with open(caminho, 'rb') as f:
        dados = f.read()
    if hashlib.sha256(dados).hexdigest() != sha:
        raise ValueError(f'{os.path.basename(caminho)}: SHA-256 diferente do fixado')
    return dados


# ------------------------------------------------------------------------------------------------ regras
def concorrentes(regras):
    """A lista do protocolo (D39 §3, passo 5; LC-1; DT-1; IN-8 e PS-1; GR-1), na ordem que desempata."""
    out = []
    for v in (P, PG.TX, TN, PG.UR, PG.VT, PG.RS):
        out.append({'variável': v, 'nome': 'referência', 'método': regras['interpolação']['método_da_referência'][v], 'candidatos': [{'variável': v}]})
        out.append({'variável': v, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': KR.candidatos(regras, v)})
        out.append({'variável': v, 'nome': 'anomalia', 'método': 'anomalia', 'candidatos': AN.candidatos(regras, v)})
        if v == P:
            out.append({'variável': v, 'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': DE.candidatos(regras, v)})
            out.append({'variável': v, 'nome': 'satélite', 'método': 'krigagem', 'candidatos': KR.candidatos(regras, v, satélite=True)})
        else:
            out.append({'variável': v, 'nome': 'gradiente', 'método': 'gradiente', 'candidatos': GD.candidatos(regras, v)})
        if v == TN:
            out.append({'variável': v, 'nome': 'ADW com altitude', 'método': 'ADW com altitude', 'candidatos': [{'variável': v}]})
    return out


def regras_da_rodada():
    """As regras de produção (QV-4, sem mudar nada nelas) com os três campos que faltavam."""
    r = copy.deepcopy(RG.regras())
    r['satélite'] = dict(r['satélite'], fim=PG.DATA_FINAL)                                                     # PS-1
    r['decisão'] = dict(r['decisão'], satélite={'variável': P, 'método': 'satélite'})                         # MS-1
    r['concorrentes'] = concorrentes(r)
    return r


# ------------------------------------------------------------------------------------------------ pedido
def confere_pedido(p):
    """ValueError no primeiro problema do pedido."""
    if set(p) - set(CAMPOS_A_MAIS) != set(CAMPOS):
        raise ValueError(f'pedido: falta(m) {sorted(set(CAMPOS) - set(p))} ou sobra(m) {sorted(set(p) - set(CAMPOS) - set(CAMPOS_A_MAIS))}')
    if p['ida'] not in IDAS:
        raise ValueError(f'pedido: ida desconhecida: {p["ida"]!r} (uma de {list(IDAS)})')
    if not str(p['pode'] or '').strip():
        raise ValueError('pedido: falta o "pode" do responsável')
    if p['codigo_sha256'] != PG.codigo_sha():
        raise ValueError(f'pedido: o código não é o revisado (no pedido {p["codigo_sha256"]}, aqui {PG.codigo_sha()})')
    s = p['srtm']
    if not isinstance(s, dict) or set(s) != {'arquivo', 'sha256'} or not re.fullmatch('[0-9a-f]{64}', str(s['sha256'])):
        raise ValueError('pedido: srtm tem de trazer {"arquivo", "sha256"} (AL-F)')
    m = p['marcas']
    if p['ida'] == 'cadastro' and m is not None:
        raise ValueError('pedido: na 1ª ida ainda não há marcas do CHIRPS')
    if p['ida'] != 'cadastro' and (not isinstance(m, dict) or set(m) != {'arquivo', 'ficha'}):
        raise ValueError('pedido: faltam as marcas do CHIRPS {"arquivo", "ficha"} (LP-N)')
    c = p['continua_da_rodada']
    if c is not None and (p['ida'] != 'covariáveis' or not re.fullmatch(r'\d+', str(c))):
        raise ValueError('pedido: continua_da_rodada é o número de uma rodada anterior, só na ida "covariáveis"')
    c = p.get('camadas_da_rodada')
    if c is not None and (p['ida'] not in ('normais', 'covariáveis') or not re.fullmatch(r'\d+', str(c))):
        raise ValueError('pedido: camadas_da_rodada é o número da rodada "camadas", só nas idas "normais" e "covariáveis"')


# ------------------------------------------------------------------------------------------------ dados
def lista():
    _bytes_conferidos(LISTA, SHA_LISTA)
    return REF.ler_lista(LISTA)


def de_onde(linhas):
    """[(endereço, SHA-256, nomes a tirar dele)] do que o leitor lê, mais o cadastro do GHCN-Daily. ZIP solto: o próprio arquivo."""
    out, dos_pacotes = [], {n: set() for n in PACOTES}
    dos_pacotes[DRIVE].add(CADASTRO_GHCND)
    for l in linhas:
        if l['rede'] not in REF.LEITORES:
            continue
        if l['pacote']:
            dos_pacotes[l['pacote']].add(l['arquivo'])
        elif l['guardado_em'].startswith('Drive'):
            dos_pacotes[DRIVE].add(l['arquivo'])
        elif l['guardado_em'] == 'Release bruto-inmet':
            out.append((_BASE + 'bruto-inmet/' + l['arquivo'], l['sha256'], {l['arquivo']}))
        else:
            raise ValueError(f'não sei de onde baixar {l["arquivo"]} ({l["guardado_em"]})')
    return out + [(f'{_BASE}{PACOTES[n][0]}/{n}', PACOTES[n][1], ns) for n, ns in dos_pacotes.items()]


def extrai(pacote, sha, nomes, raiz):
    """Confere o SHA-256 do .tar.gz e tira só `nomes`, por nome exato, para dentro de `raiz`."""
    if REF.sha256_arquivo(pacote) != sha:
        raise ValueError(f'{os.path.basename(pacote)}: SHA-256 diferente do fixado')
    faltam = set(nomes)
    with tarfile.open(pacote, 'r:gz') as t:
        for m in t:
            n = m.name[2:] if m.name.startswith('./') else m.name
            if n not in faltam or not m.isfile():
                continue
            destino = os.path.join(raiz, n)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with t.extractfile(m) as e, open(destino, 'wb') as s:
                shutil.copyfileobj(e, s)
            faltam.discard(n)
    if faltam:
        raise ValueError(f'{os.path.basename(pacote)}: falta(m) {len(faltam)} arquivo(s) da lista: {sorted(faltam)[:3]}')


def baixa(raiz):
    """Baixa das Releases públicas tudo o que o leitor lê. O SHA-256 de cada arquivo da lista é conferido de novo na P0."""
    os.makedirs(raiz, exist_ok=True)
    for url, sha, nomes in de_onde(lista()):
        nome = url.rsplit('/', 1)[1]
        cam = os.path.join(raiz, nome)
        print(f'baixando {nome}', flush=True)
        with urllib.request.urlopen(url, timeout=300) as r, open(cam, 'wb') as f:
            shutil.copyfileobj(r, f, 1 << 20)
        if nome in PACOTES:
            extrai(cam, sha, nomes, raiz)
            os.remove(cam)                                                             # o disco da máquina é de 14 GB
        elif REF.sha256_arquivo(cam) != sha:
            raise ValueError(f'{nome}: SHA-256 diferente do da lista')


def entradas_fixas():
    """As entradas do programa que vêm de arquivos fixados: coordenadas (dentro do Brasil e km à divisa) e a rede guardada do sorteio."""
    coords = []
    for x in csv.DictReader(io.StringIO(_bytes_conferidos(CL.ADMISSAO, CL.SHA_ADMISSAO).decode('utf-8'))):
        if x['dentro_do_brasil'] not in ('True', 'False'):
            raise ValueError(f'admissão: dentro_do_brasil estranho: {x["dentro_do_brasil"]!r}')
        dentro = x['dentro_do_brasil'] == 'True'
        longe = x['distância_à_divisa_km'] == LONGE
        if not dentro and not longe and not re.fullmatch(r'\d+(\.\d+)?', x['distância_à_divisa_km']):
            raise ValueError(f'admissão: estação fora do Brasil sem a distância à divisa: {x["rede"]} {x["estação"]} ({x["distância_à_divisa_km"]!r})')
        coords.append({'rede': x['rede'], 'estação': x['estação'], 'dentro_do_brasil': dentro,
                       'distância_à_divisa_km': 0.0 if dentro else float('inf') if longe else float(x['distância_à_divisa_km'])})
    return {'coordenadas': coords, 'guardada': json.loads(_bytes_conferidos(GUARDADA, SHA_GUARDADA).decode('utf-8'))['rede_guardada']}


# ------------------------------------------------------------------------------------------------ rodada
def _fonte_do_ee():
    import ee
    import leitor_covariaveis_d39 as LC
    ee.Initialize(project='clima-492922')
    return LC.FonteEE(ee)


def _partes(pasta):
    cam = os.path.join(pasta, PG.MANIFESTO)
    if not os.path.exists(cam):
        return []
    with open(cam, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def _grava_resumo(pasta, resumo, parcial='.parcial'):
    cam = os.path.join(pasta, RESUMO)
    with open(cam + parcial, 'w', encoding='utf-8') as f:
        json.dump(resumo, f, ensure_ascii=False, indent=1)
    os.replace(cam + parcial, cam)


def _comum(pasta):
    return {'data_final': PG.DATA_FINAL.isoformat(), 'python': platform.python_version(), 'numpy': np.__version__, 'processador': platform.machine(),
            'terminou': TE.terminadas(), 'etapas': TE.etapas(), 'partes': [{k: x[k] for k in ('parte', 'segundos', 'pico_MB')} for x in _partes(pasta)]}


def _resumo_sem_fim(p, pasta, motivo):
    return {'pedido': p, 'parou_em': TE.onde(), 'paradas': [motivo], 'terminou_onde_devia': False, **_comum(pasta)}


def _se_o_tempo_acabar(p, pasta):
    """Liga o aviso do sistema (SIGTERM) ao resumo; devolve como estava. Os processos filhos voltam ao padrão: neles o mesmo sinal só termina o trabalho."""
    dono = os.getpid()

    def acabou(_sinal, _quadro):
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        try:
            _grava_resumo(pasta, _resumo_sem_fim(p, pasta, SEM_TEMPO), '.parcial_fim')
            os.write(1, f'o tempo acabou em: {TE.onde()}; resumo gravado\n'.encode())
            for c in multiprocessing.active_children():
                c.terminate()
        finally:
            os._exit(124)                                             # sem esperar os processos filhos nem gravar a parte pela metade

    def no_filho():
        if os.getppid() == dono and signal.getsignal(signal.SIGTERM) is acabou:
            signal.signal(signal.SIGTERM, signal.SIG_DFL)
    os.register_at_fork(after_in_child=no_filho)
    return signal.signal(signal.SIGTERM, acabou)


def roda(caminho_pedido, repo, raiz, pasta, processos, anterior=None, camadas=None):
    """Roda uma ida. 0 se parou onde devia e sem mais nenhum aviso de parada; 1 em qualquer outra parada, com o motivo no RESUMO_RODADA.json."""
    with open(caminho_pedido, encoding='utf-8') as f:
        p = json.load(f)
    confere_pedido(p)
    os.makedirs(pasta, exist_ok=True)
    extras = dict(entradas_fixas(), até=p['ida'],
                  arquivo_srtm={'caminho': os.path.join(repo, p['srtm']['arquivo']), 'sha256': p['srtm']['sha256']})
    if p['marcas'] is not None:
        with open(os.path.join(repo, p['marcas']['ficha']), encoding='utf-8') as f:
            extras['arquivo_marcas_chirps'] = dict(json.load(f), caminho=os.path.join(repo, p['marcas']['arquivo']))
    banco = anterior is not None and any(x['parte'].startswith(('banco ', PG.BC.MES)) for x in _partes(anterior))     # [25/12/2026] já lidas à parte
    if banco:
        PG.BC.confere_banco(anterior)                                # antes das horas de leitura e de controle: anos, pontos, leitor, data e raio
    elif anterior is not None:
        PG.junta_manifestos(pasta, [anterior])
    if p.get('camadas_da_rodada') is not None:                       # [25/12/2026] também antes da leitura: o pacote certo e o mesmo código
        confere_camadas(camadas)
        PG.junta_manifestos(pasta, [camadas])
        extras['camadas_prontas'] = True
    if p['ida'] == 'covariáveis':
        extras['fonte_covariaveis'] = PG.BC.Banco(anterior) if banco else _fonte_do_ee()
    TE.comeca(lambda: _grava_resumo(pasta, _resumo_sem_fim(p, pasta, SEM_TERMINAR)))
    antes = _se_o_tempo_acabar(p, pasta)
    try:
        r = PG.rodar(lista(), raiz, RG.regras_leitura(raiz), regras_da_rodada(), extras, pasta, processos)
        signal.signal(signal.SIGTERM, signal.SIG_IGN)                 # terminou: o resumo inteiro não é trocado pelo de tempo esgotado
        certo = _resumo_do_fim(p, r, pasta)
    except BaseException as e:                                        # o texto do erro só vai para o LOG
        _grava_resumo(pasta, _resumo_sem_fim(p, pasta, f'erro do programa ({type(e).__name__}); o texto está no LOG'))
        raise
    finally:
        signal.signal(signal.SIGTERM, antes)
        TE.comeca()
    print(f"parou em {r['parou_em']}; {'como devia' if certo else 'NÃO era a parada esperada'}", flush=True)
    return 0 if certo else 1


def _resumo_do_fim(p, r, pasta):
    certo = r['parou_em'] == IDAS[p['ida']] and len(r['paradas']) == 1
    resumo = {'pedido': p, 'parou_em': r['parou_em'], 'paradas': r['paradas'], 'terminou_onde_devia': certo,
              'cadastro_das_marcas': r.get('cadastro_das_marcas'), 'marcas_chirps': r.get('marcas_chirps'),
              'só_com_dado_depois_da_data_final': len((r.get('sem_dado_pela_data_final') or {}).get('estações', ())),
              'clima_fora_do_pixel': len(r.get('clima_fora_do_pixel') or []), **_comum(pasta)}
    _grava_resumo(pasta, resumo)
    return certo


def separa(pasta, saida):
    """Copia para `saida` só o que pode ser publicado: saida/resumos (RESUMOS) e saida/covariaveis (as partes 'covariáveis' e o manifesto delas)."""
    os.makedirs(os.path.join(saida, 'resumos'), exist_ok=True)
    linhas = _partes(pasta)
    for n in RESUMOS:
        if os.path.exists(os.path.join(pasta, n)) and n != PG.MANIFESTO:
            shutil.copyfile(os.path.join(pasta, n), os.path.join(saida, 'resumos', n))
    cov = [x for x in linhas if re.fullmatch(r'covariáveis \d{4}', x['parte'])]
    if not cov:
        return
    destino = os.path.join(saida, 'covariaveis')
    os.makedirs(os.path.join(destino, 'partes'), exist_ok=True)
    for x in cov:
        shutil.copyfile(os.path.join(pasta, x['arquivo']), os.path.join(destino, x['arquivo']))
    with open(os.path.join(destino, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, PG.COLUNAS)
        w.writeheader()
        w.writerows(cov)


def _linha_das_camadas(pasta):
    linhas = [x for x in _partes(pasta) if x['parte'] == 'camadas']
    if not linhas or REF.sha256_arquivo(os.path.join(pasta, linhas[-1]['arquivo'])) != linhas[-1]['sha256']:
        raise ValueError(f"não há a parte 'camadas' em {pasta}, ou o SHA-256 não bate")
    return linhas[-1]


def guarda_camadas(pasta, destino):
    """[25/12/2026] Copia para `destino` só a parte 'camadas', com o manifesto dela e o SHA-256 do código que faz a conta. Quem chama (o workflow) cifra antes de sair
    da máquina: a decisão das camadas só é mostrada ao responsável com o quadro final."""
    x = _linha_das_camadas(pasta)
    os.makedirs(os.path.join(destino, 'partes'), exist_ok=True)
    shutil.copyfile(os.path.join(pasta, x['arquivo']), os.path.join(destino, x['arquivo']))
    with open(os.path.join(destino, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, PG.COLUNAS)
        w.writeheader()
        w.writerow(x)
    with open(os.path.join(destino, CAMADAS), 'w', encoding='utf-8') as f:
        json.dump({'conta_sha256': PG.conta_sha()}, f)


def confere_camadas(pasta):
    """ValueError se o pacote da ida 'camadas' falta, tem outra coisa dentro ou foi feito com outro código."""
    if pasta is None or not os.path.exists(os.path.join(pasta, CAMADAS)):
        raise ValueError('o pedido traz camadas_da_rodada, mas o pacote das camadas não chegou')
    if [x['parte'] for x in _partes(pasta)] != ['camadas']:
        raise ValueError('o pacote das camadas tem outras partes além da decisão')
    _linha_das_camadas(pasta)
    with open(os.path.join(pasta, CAMADAS), encoding='utf-8') as f:
        fez = json.load(f).get('conta_sha256')
    if fez != PG.conta_sha():
        raise ValueError(f'o teste das camadas foi feito com outro código ({fez}; aqui {PG.conta_sha()})')


def principal(args):
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    if args[:1] == ['confere'] and len(args) == 2:                        # imprime "ida=…" e "continua=…" para o workflow
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        confere_pedido(p)
        REF.sha256_arquivo(os.path.join(repo, p['srtm']['arquivo']))      # falta de arquivo aparece antes de baixar os dados
        print(f"ida={p['ida']}\ncontinua={p['continua_da_rodada'] or ''}\ncamadas={p.get('camadas_da_rodada') or ''}")
        return 0
    if args[:1] == ['baixa'] and len(args) == 2:
        baixa(args[1])
        return 0
    if args[:1] == ['roda'] and len(args) in (5, 6, 7):
        anterior = args[5] if len(args) > 5 and os.path.exists(os.path.join(args[5], PG.MANIFESTO)) else None
        return roda(args[1], repo, args[2], args[3], int(args[4]), anterior, args[6] if len(args) == 7 else None)
    if args[:1] == ['guarda_camadas'] and len(args) == 3:
        guarda_camadas(args[1], args[2])
        return 0
    if args[:1] == ['separa'] and len(args) == 3:
        separa(args[1], args[2])
        return 0
    if args == ['sha']:
        print(PG.codigo_sha())
        return 0
    print('uso: confere PEDIDO | baixa RAIZ | roda PEDIDO RAIZ PASTA PROCESSOS [ANTERIOR [CAMADAS]] | separa PASTA SAIDA | guarda_camadas PASTA DESTINO | sha')
    return 2


if __name__ == '__main__':
    sys.exit(principal(sys.argv[1:]))
