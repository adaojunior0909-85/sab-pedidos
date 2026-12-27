"""Programa da fase 1 do D39: roda as partes P0 a P8 do pesquisa/resultados_d39/ROTEIRO_FASE1_D39.md com as peças já gravadas,
grava cada parte com o SHA-256 no MANIFESTO_FASE1.csv, retoma de onde parou e para nas paradas do protocolo.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:46:11 UTC ("Programa da fase 1"): "escrever o programa que roda as partes
P0 a P8 do ROTEIRO_FASE1_D39.md, com o manifesto com SHA-256 e a retomada, a divisão do ZIP do BDMEP e o passo final das
automáticas (31/12 e 01/01), usando as peças já gravadas e parando nas paradas do protocolo; as camadas B e C vêm antes da
escolha do método (E1-A), e o controle, a DS-1 e a homogeneidade são refeitos com as fontes aprovadas (E4-A). O programa só
mostra os erros de fora (P7c) e só roda a decisão (P8) de uma variável com todos os concorrentes que o protocolo manda para
ela; se faltar algum, para. Tirar um concorrente pede emenda minha, antes de qualquer resultado. Criar a tarefa na fila e rodar
pedem outro "pode" meu." Escrito depois do teste pesquisa/sab_v2/teste_programa_fase1_d39.py (rodado antes contra o módulo vazio).

Partes (nomes no manifesto):
  P0 leitura ...: a lista congelada dividida por estação (BDMEP e automáticas em ZIPs derivados, uma estação inteira em cada
                  parte, o que já fecha os dias 31/12 e 01/01 dentro da própria leitura) e pelo leitura_volume_d39.dividir;
  P1-P6:          encadeamento_volume_d39.fase1(completa=True, até_dobras=True), numa parte só;
  P7 ...:         validação cruzada por variável, concorrente e modo ('blocos' e 'uma estação'), com o cv_volume_d39 ou o
                  krigagem_d39; só numa variável com todos os concorrentes; grava o erro de fora (P7c) e a escolha dos
                  candidatos; o erro de dentro não é gravado;
  P8 ...:         decidir_volume_d39.decidir, por variável, só com todos os concorrentes do protocolo;
  P8 quebra de 1981: [23/12/2026, item (3) da fila de código] se o satélite passar pela MS-1, o teste da SH-1
                  (satelite_1981_d39) antes de ele entrar na grade; o quadro sai em r['quadros']['satélite, quebra de 1981'].
  r['escolhidos'] = {variável: {'sem_satélite': {'nome', 'método', 'candidato'}, 'satélite': o mesmo, ou None}}: o método que
                  vai para a grade (4-A, MS-1 e SH-1). Com o satélite, o sem_satélite vale fora da cobertura dele (PS-1). Na
                  anomalia, o candidato leva junto os parâmetros da grade (ES-1), como o grade_d39 pede;
  P9 séries curtas ...: [23/12/2026, item (6)] os erros das séries curtas (CT-1), só como leitura, em r['leituras'] e em SERIES_CURTAS.csv;
  P10 ...:        [23/12/2026, item (7)] a grade diária mês a mês (grade_meses_d39), só quando extras['grade'] a pede: a máscara do
                  Brasil, a região e a altitude de cada pixel, e um arquivo por mês; em r['grade'] e em GRADE_CONTAGENS.csv.

Paradas: estação sem camada; fonte de camada B ou C sem a decisão do teste das camadas (E1-A; o programa o faz com extras['climas']);
parada do encadeamento (OD-2, altitude, guardada e outras); regras sem 'concorrentes'; variável sem um passo do
protocolo com código (SEM_CÓDIGO); concorrente do protocolo ou covariável faltando, antes de qualquer erro da variável
(OBRIGATÓRIOS); satélite sem a MS-1 nas regras; arquivo da lista com SHA-256 diferente ou ZIP derivado que o leitor não leu.

Leituras declaradas (⚠; onde for escolha, "decidido pela recomendação" pela exceção de 23/12; para a revisão):
  ⚠ a divisão é por estação, e não por ano: a saída é a da leitura inteira, e o passo final das automáticas não é preciso
    [decidido pela recomendação];
  ⚠ fontes do teste das camadas (D39 l.737): rede × camada: GHCN-Daily B, ANA convencional (Hidroweb) B e C, com os nomes
    'GHCN-Daily · B', 'ANA convencional · B' e 'ANA convencional · C'; as telemétricas B e C ficam para a gravação de 2026 e
    saem. A camada de cada estação vem de extras['camada_da_estação'] = {(rede, estação): 'A', 'B', 'C' ou 'FORA' (só nas
    estações de teste)}, montada pela tabela CAMADAS_D39 (no rodar(), a da lista do sorteio, pelo climas_d39); a decisão, de extras['camadas'] = {'decisão': a saída 'juntas' do
    camadas_d39.decidir_juntas, 'climas': {(rede, estação): clima}};
  ⚠ concorrentes obrigatórios (D39 §3, passo 5; LC-1; DT-1; IN-8/PS-1; GR-1): krigagem e anomalia nas seis; gradiente nas
    cinco variáveis do ar; ADW com altitude na mínima; duas etapas e satélite na precipitação. Os nomes em
    regras['concorrentes'] têm de ser estes [os nomes, decidido pela recomendação];
  ⚠ um CSV ruim num ZIP do BDMEP ou das automáticas para a rodada (a leitura inteira poria o ZIP em 'não_lidos' e seguiria);
  ⚠ [23/12/2026] as covariáveis são lidas depois das dobras, só nas estações e dias observados e só se algum candidato as
    pede; a data da última imagem do CHIRPS é a regras['satélite']['fim'] (PS-1), sem ela a rodada para; o relatório do leitor
    sai em r['covariaveis'] (dias sem produto e distâncias), e a fonte do Earth Engine é dada por quem chama;
  ⚠ [23/12/2026, item (5) da fila] radiação solar: a das convencionais é estimada no encadeamento (OQ-1, radiacao_d39); sem
    nenhuma série estimada (falta leitura['insolação'], ou nada nela passou), a radiação solar para na P7, e não segue só com os
    piranômetros;
  ⚠ [23/12/2026, item (6) da fila] séries curtas (CT-1): se a conta de uma variável não sair, a parada é registrada, e as outras
    seguem;
  ⚠ [23/12/2026, notas no roteiro] P7: a escolha dos candidatos da krigagem, do satélite e da anomalia é uma parte própria, usada pelos dois modos; com
    extras['parcela'], um trabalho faz só uma parte da P7, ou um pedaço dela por dobra (pedacos_d39), e a rodada junta os pedaços; com
    extras['até'] = 'normais', a rodada para depois do NORMAIS_CONTAGEM.csv [decidido pela recomendação (rever)];
  ⚠ [24/12/2026] as idas do nº 389 (três; quatro com a divisão de 25/12/2026): extras['até'] = 'cadastro' para depois do CADASTRO_PRECIPITACAO.csv e já diz o que faltaria na ida
    seguinte (camada, coordenada e altitude); 'covariáveis' para depois de ler o ERA5-Land e o CHIRPS, antes da P7;
  ⚠ [25/12/2026] a ida "normais" dividida em duas: extras['até'] = 'camadas' para depois do teste das camadas, antes de aplicar a decisão; a
    seguinte traz a parte 'camadas' na pasta e extras['camadas_prontas'] = True: com a mesma chave (código e entradas) ela é usada; com outra,
    a rodada para e avisa, sem refazer o teste;
  ⚠ [24/12/2026, nota no protocolo] a primeira rodada usa só dados de estação até a DATA_FINAL (31/12/2025): o rodar() tira os dias depois dela logo
    depois da leitura (recorta), antes do controle de qualidade; as repetidas do GHCN-Daily, a AI-1 e o cadastro já saíram da leitura, com todos os dias;
    [27/12/2026, nº 518] e corta de novo depois do deslocamento da data (DS-1), que pode levar o 31/12/2025 para 01/01/2026;
  ⚠ o "código" do manifesto é o SHA-256 dos módulos .py do D39 (sem os testes), no lugar do commit;
  ⚠ a P1-P6 é uma parte só: se cair no meio dela, é refeita inteira.
Só a biblioteca padrão, numpy e os módulos do D39. Sem rede por si; o Earth Engine só entra pela fonte dada (só leitura). Grava só na pasta dada.
"""
import ast
import csv
import fnmatch
import hashlib
import os
import pickle
import re
import resource
import shutil
import time
import traceback
import zipfile
from datetime import date, datetime, timezone

import numpy as np

import altitude_srtm_d39 as AS
import anomalia_d39 as AN
import banco_covariaveis_d39 as BC
import camadas_d39 as CAM
import camadas_metricas_d39 as CM
import climas_d39 as CL
import cv_volume_d39 as CV
import decidir_volume_d39 as DEC
import duas_etapas_d39 as DE
import encadeamento_volume_d39 as V
import grade_meses_d39 as GM
import gradiente_d39 as GD
import krigagem_d39 as KR
import leitor_covariaveis_d39 as LC
import marcas_chirps_d39 as MC
import normais_d39 as NA
import leitura_d39 as REF
import leitura_volume_d39 as LV
import pedacos_d39 as PD
import quadro_d39 as QF
import radiacao_d39 as RA
import satelite_1981_d39 as S8
import series_curtas_d39 as SC
import tempo_d39 as TE

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
MANIFESTO = 'MANIFESTO_FASE1.csv'
COLUNAS = ('parte', 'chave', 'arquivo', 'sha256', 'segundos', 'pico_MB', 'quando')
FONTES_DAS_CAMADAS = {('GHCN-Daily', 'B'): 'GHCN-Daily · B', ('ANA convencional', 'B'): 'ANA convencional · B',
                      ('ANA convencional', 'C'): 'ANA convencional · C'}                  # D39 l.737
SÓ_DEPOIS = ('ANA telemétrica',)                                  # camadas B e C: ficam para a gravação de 2026 (D39 l.737)
OBRIGATÓRIOS = {P: ('krigagem', 'anomalia', 'duas etapas', 'satélite'),
                TX: ('krigagem', 'anomalia', 'gradiente'),
                TN: ('krigagem', 'anomalia', 'gradiente', 'ADW com altitude'),
                UR: ('krigagem', 'anomalia', 'gradiente'), VT: ('krigagem', 'anomalia', 'gradiente'),
                RS: ('krigagem', 'anomalia', 'gradiente')}
SEM_CÓDIGO = {}                                                   # [23/12/2026] a radiação solar das convencionais tem código (OQ-1)
MODOS = ('blocos', 'uma estação')
DATA_FINAL = date(2025, 12, 31)                     # [24/12/2026] a primeira rodada: dados de estação e CHIRPS até aqui; 2026 fica para a gravação de 2026
SEM_DADO = 'SEM_DADO_PELA_DATA_FINAL.csv'
ESCOLHA_À_PARTE = ('krigagem', 'anomalia')          # [23/12/2026] onde está o tempo; os outros escolhem em cada modo, com o mesmo resultado


class _Parada:
    def __init__(self, motivo, testar=False):
        self.motivo, self.testar = motivo, testar


# ------------------------------------------------------------------------------------------------ manifesto
def arquivos_do_codigo():
    """{nome: caminho} dos módulos que a rodada usa: os do D39 (sem os testes) e o das métricas e o do mapa de clima, de
    pesquisa/cascata."""
    aqui = os.path.dirname(os.path.abspath(__file__))
    out = {n: os.path.join(aqui, n) for n in os.listdir(aqui) if n.endswith('.py') and not n.startswith('teste_')}
    out['metricas.py'] = os.path.join(aqui, '..', 'cascata', 'metricas.py')
    out['estratos.py'] = os.path.join(aqui, '..', 'cascata', 'estratos.py')
    return out


# [26/12/2026] o que o programa só usa depois de terminar a P7: não entra na chave das partes até a P7
DEPOIS_DA_P7 = ('quadro_d39.py', 'grade_meses_d39.py', 'brdwgd_d39.py', 'individual_d39.py', 'series_curtas_d39.py', 'comparacao_sb1_d39.py',
                'mascara_d39.py', 'metricas_autor_d39.py')


def arquivos_da_conta():
    """{nome: caminho} do que faz a conta até a P7: este programa e tudo o que ele importa, menos o que só serve depois (DEPOIS_DA_P7)."""
    todos, visto, fila = arquivos_do_codigo(), {}, ['programa_fase1_d39.py']
    while fila:
        n = fila.pop()
        if n in visto or n in DEPOIS_DA_P7 or n not in todos:
            continue
        visto[n] = todos[n]
        with open(todos[n], encoding='utf-8') as f:
            arvore = ast.parse(f.read())
        for x in ast.walk(arvore):
            if isinstance(x, ast.Import):
                fila += [a.name + '.py' for a in x.names]
            elif isinstance(x, ast.ImportFrom) and x.module:
                fila.append(x.module + '.py')
    return visto


def _sha_de(arquivos):
    h = hashlib.sha256()
    for n, caminho in sorted(arquivos.items()):
        with open(caminho, 'rb') as f:
            h.update(n.encode() + b'\0' + f.read() + b'\0')
    return h.hexdigest()


def codigo_sha():
    """SHA-256 dos módulos do D39 (sem os testes): o que o pedido de uma ida tem de trazer."""
    return _sha_de(arquivos_do_codigo())


def conta_sha():
    """SHA-256 só do que faz a conta até a P7: o que decide se uma parte já gravada até ali continua valendo."""
    return _sha_de(arquivos_da_conta())


MARCA_DOS_DADOS = 'P1-P6 impressão'     # [26/12/2026] a marca dos dados depois do controle de qualidade, que viaja com as partes


def _canon(x, h):
    """Alimenta o hash com `x` numa forma que não depende da ordem de dicionários e conjuntos."""
    if isinstance(x, dict):
        h.update(b'{')
        for k in sorted(x, key=repr):
            _canon(k, h)
            _canon(x[k], h)
        h.update(b'}')
    elif isinstance(x, (set, frozenset)):
        h.update(b'<')
        for v in sorted(x, key=repr):
            _canon(v, h)
        h.update(b'>')
    elif isinstance(x, (list, tuple)):
        h.update(b'[')
        for v in x:
            _canon(v, h)
        h.update(b']')
    elif isinstance(x, np.ndarray):
        h.update(f'a{x.dtype.str}{x.shape}'.encode())
        h.update(np.ascontiguousarray(x).tobytes() if x.dtype != object else repr(x.tolist()).encode())
    else:
        h.update(f'{type(x).__name__}:{x!r};'.encode())


def _chave(sha, partes):
    h = hashlib.sha256(sha.encode())
    for x in partes:
        _canon(x, h)
    return h.hexdigest()


def chave(*partes):
    """A chave de uma parte: muda com qualquer código do D39."""
    return _chave(codigo_sha(), partes)


def chave_da_conta(*partes):
    """A chave de uma parte até a P7: só muda com o código que faz a conta dela (conta_sha)."""
    return _chave(conta_sha(), partes)


def _sha(caminho):
    return REF.sha256_arquivo(caminho)


def _ultima(pasta, nome):
    cam = os.path.join(pasta, MANIFESTO)
    if not os.path.exists(cam):
        return None
    with open(cam, encoding='utf-8', newline='') as f:
        linhas = [x for x in csv.DictReader(f) if x['parte'] == nome]
    return linhas[-1] if linhas else None


def _conferido(pasta, linha):
    cam = os.path.join(pasta, linha['arquivo'])
    return os.path.exists(cam) and _sha(cam) == linha['sha256']


def carrega(pasta, nome):
    """A saída gravada de uma parte, depois de conferida pelo SHA-256."""
    linha = _ultima(pasta, nome)
    if linha is None or not _conferido(pasta, linha):
        raise ValueError(f'parte {nome}: não está gravada ou o SHA-256 não bate')
    with open(os.path.join(pasta, linha['arquivo']), 'rb') as f:
        return pickle.load(f)


class _Falta(Exception):
    """Com uma parcela pedida: falta uma parte anterior, que este trabalho não calcula."""


class _Feita(Exception):
    """A parcela pedida ficou pronta; a rodada não segue."""


_PARCELA = None                                # [23/12/2026] {'parte', 'k', 'n'}, enquanto roda uma parcela (P7 em pedaços)


def _nome_da_parcela(p):
    return p['parte'] if p['n'] == 1 else f"{p['parte']} {p['k']} de {p['n']}"


def parte(pasta, nome, chave_, fazer, refazer=None, sempre=False):
    """Pula a parte que está no manifesto com a mesma chave e o SHA-256 certo; senão, faz, grava num nome temporário, depois no
    final, e acrescenta a linha. Uma parada não é gravada. Com uma parcela pedida, só ela é feita: outra que falte é _Falta."""
    linha = _ultima(pasta, nome)
    if linha is not None and linha['chave'] == chave_ and _conferido(pasta, linha):
        guardada = carrega(pasta, nome)
        if refazer is None or _PARCELA is not None or not refazer(guardada):                  # [23/12/2026] refazer: o que o leitor quer ler de novo
            print(f'{nome}: já feita', flush=True)
            return guardada
    if _PARCELA is not None and not sempre and nome != _nome_da_parcela(_PARCELA):
        raise _Falta(nome)
    t = time.time()
    saida = fazer()
    if isinstance(saida, _Parada):
        return saida
    arquivo = 'partes/' + ''.join(c if c.isalnum() else '_' for c in nome) + '_' + chave_[:12] + '.pkl'
    cam = os.path.join(pasta, arquivo)
    os.makedirs(os.path.dirname(cam), exist_ok=True)
    with open(cam + '.parcial', 'wb') as f:
        pickle.dump(saida, f, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(cam + '.parcial', cam)
    man = os.path.join(pasta, MANIFESTO)
    novo = not os.path.exists(man)
    with open(man, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS)
        if novo:
            w.writeheader()
        w.writerow({'parte': nome, 'chave': chave_, 'arquivo': arquivo, 'sha256': _sha(cam),
                    'segundos': round(time.time() - t, 1),
                    'pico_MB': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024,
                    'quando': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')})
    print(f'{nome}: feita', flush=True)
    return saida


# ------------------------------------------------------------------------------------------------ P0
def _estacao_bdmep(nome, dados):
    if not fnmatch.fnmatch(os.path.basename(nome).lower(), REF._PADRAO_BDMEP.lower()):
        return None
    return REF._bdmep_csv(nome, dados.decode('latin1'))[0]


def _estacao_automática(nome, dados):
    return REF._auto_csv(nome, dados.decode('latin1'))[0]


def _divide_por_estação(linhas, raiz, pasta, n, estação_de, rótulo):
    """Os ZIPs de `linhas` viram, para cada um de até n grupos de estações, um ZIP derivado por ZIP original, com os mesmos
    membros e bytes, na mesma ordem. Todo CSV é lido antes: um arquivo ruim para a rodada."""
    índice = []                                                                       # (linha, membro, estação ou None)
    for i, l in enumerate(linhas):
        with zipfile.ZipFile(os.path.join(raiz, l['arquivo'])) as z:
            nomes = [x for x in sorted(z.namelist()) if x.lower().endswith('.csv')]
            if not nomes:
                raise REF.FormatoInesperado(f'{l["arquivo"]}: ZIP sem CSV')
            índice += [(i, x, estação_de(x, z.read(x))) for x in nomes]
    estações = sorted({e for _i, _x, e in índice if e is not None})
    n = max(1, min(n, len(estações)))
    tam = -(-len(estações) // n) or 1
    grupo = {e: k // tam for k, e in enumerate(estações)}
    grupos = [[] for _ in range(max(grupo.values(), default=0) + 1)]
    for i, l in enumerate(linhas):
        for g in range(len(grupos)):
            membros = [x for j, x, e in índice if j == i and grupo.get(e, 0) == g]
            if not membros:
                continue
            destino = os.path.abspath(os.path.join(pasta, 'derivados', f'{rótulo}_{l["sha256"][:16]}_{i}', f'g{g}.zip'))
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with zipfile.ZipFile(os.path.join(raiz, l['arquivo'])) as z, zipfile.ZipFile(destino, 'w') as s:
                for x in membros:
                    info = zipfile.ZipInfo(x, date_time=(1980, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    s.writestr(info, z.read(x))
            grupos[g].append(dict(l, arquivo=destino, sha256=_sha(destino), bytes=str(os.path.getsize(destino))))
    return [x for x in grupos if x]


def p0(lista, raiz, regras_leitura, regras, pasta, partes_bdmep=26, partes_automáticas=27):
    """A saída do leitura_volume_d39.ler, parte por parte gravada e retomável, com o BDMEP e as automáticas divididos por
    estação. Todo arquivo da lista é conferido pelo SHA-256 a cada rodada; arquivo que diverge para (ErroSHA256)."""
    nomes = (regras_leitura or {}).get('nome_da_rede') or {}
    conferir = [(l['arquivo'], os.path.join(raiz, l['arquivo']), l['sha256']) for l in lista
                if l['rede'] in REF.LEITORES and l['rede'] in nomes]
    conferir += [(x['caminho'], x['caminho'], x['sha256'])
                 for x in ((regras_leitura or {}).get('cadastros_fora_da_lista') or {}).values()]
    for arquivo, cam, esperado in conferir:
        if not os.path.isfile(cam) or _sha(cam) != str(esperado).strip().lower():
            raise REF.ErroSHA256(f'{arquivo}: ausente ou com SHA-256 diferente do da lista')
    repetidas = REF.repetidas_do_ghcnd(lista, raiz, regras_leitura)

    def leitor(l):
        return REF.LEITORES.get(l['rede']) if l['rede'] in nomes else None
    bd = [l for l in lista if leitor(l) == 'inmet_convencional']
    auto = [l for l in lista if leitor(l) == 'inmet_automatica']
    resto = [l for l in lista if leitor(l) not in ('inmet_convencional', 'inmet_automatica')]
    trabalhos = []
    if bd:
        g = _divide_por_estação(bd, raiz, pasta, partes_bdmep, _estacao_bdmep, 'BDMEP')
        trabalhos += [(f'P0 leitura BDMEP {k + 1}', x) for k, x in enumerate(g)]
    if auto:
        g = _divide_por_estação(auto, raiz, pasta, partes_automáticas, _estacao_automática, 'automaticas')
        trabalhos += [(f'P0 leitura automaticas {k + 1}', x) for k, x in enumerate(g)]
    trabalhos += [(f'P0 leitura outras {k + 1}', x) for k, x in enumerate(LV.dividir(resto) if resto else [])]

    partes = []
    for nome, linhas in trabalhos or [('P0 leitura outras 1', [])]:
        sem_pasta = [dict(l, arquivo=os.path.basename(os.path.dirname(l['arquivo'])) + '/' + os.path.basename(l['arquivo']))
                     if os.path.isabs(l['arquivo']) else l for l in linhas]
        k = chave_da_conta('P0', sem_pasta, regras_leitura, regras, repetidas)
        partes.append(parte(pasta, nome, k, lambda linhas=linhas: LV._le_parte(
            (linhas, raiz, regras_leitura, regras, 'parar', repetidas))))
    out = LV.juntar(partes, regras, regras_leitura)
    soltos = [x for x in out['não_lidos'] if os.path.isabs(x['arquivo'])]
    if soltos:
        raise ValueError(f'ZIP derivado não lido pelo leitor (a estação sairia calada): {soltos[:3]}')
    out['lidos'] = [{'arquivo': l['arquivo'], 'rede': l['rede'], 'sha256': l['sha256']}            # os originais, e não os derivados
                    for l in bd + auto] + [x for x in out['lidos'] if not os.path.isabs(x['arquivo'])]
    lugar = {}
    for i, l in enumerate(lista):
        lugar.setdefault((l['rede'], l['arquivo']), i)
    for c in ('lidos', 'recusados', 'não_lidos'):                                           # a ordem do leitura_volume_d39.ler
        out[c].sort(key=lambda x: (c == 'não_lidos' and x['rede'] in REF.LEITORES and x['rede'] in nomes,
                                   lugar.get((x['rede'], x['arquivo']), len(lista))))
    return out


# ------------------------------------------------------------------------------------------------ P1 a P8
# o que é do programa e não vai para o encadeamento (a fonte do Earth Engine nem se guarda em arquivo)
FORA_DAS_ENTRADAS = ('camadas', 'camada_da_estação', 'covariaveis_estacao', 'climas', 'fonte_covariaveis', 'fonte_pixels',
                     'pasta_listas_chirps', 'camada_no_teste', 'grade', 'quadro', 'arquivo_srtm', 'arquivo_marcas_chirps', 'até', 'parcela', 'comparação_SB1',
                     'camadas_prontas')


def _marca_dos_dados(pasta, k1, fase):
    """Guarda a marca dos dados (pedacos_d39.impressao) numa parte pequena, que viaja com os pedaços: junta_manifestos recusa duas diferentes com a
    mesma chave. None se confere; senão, o motivo de parar."""
    valor, k = PD.impressao(fase), chave_da_conta(MARCA_DOS_DADOS, k1)
    linha = _ultima(pasta, MARCA_DOS_DADOS)
    if linha is not None and linha['chave'] == k and _conferido(pasta, linha):
        if carrega(pasta, MARCA_DOS_DADOS) != valor:
            return 'os dados depois do controle de qualidade não são os das partes trazidas para esta pasta (marca dos dados diferente)'
        return None
    parte(pasta, MARCA_DOS_DADOS, k, lambda: valor, sempre=True)
    return None


def pede_covariavel_no_pixel(concorrentes):
    """True se algum candidato usa ERA5-Land ou CHIRPS: na grade, isso é lido nos pixels, no Earth Engine."""
    def usa(x):
        return bool(set(x.get('covariáveis') or ()) - {'altitude'}) or isinstance(x.get('krigagem'), dict) and usa(x['krigagem'])
    return any(usa(x) for c in concorrentes for x in c.get('candidatos') or ())


def _fonte_dos_pixels(extras):
    """A fonte dos pixels da grade: extras['fonte_pixels']; sem ela, a das covariáveis, se não for o banco, que só tem as estações."""
    if extras.get('fonte_pixels') is not None:
        return extras['fonte_pixels']
    x = extras.get('fonte_covariaveis')
    return None if getattr(x, 'SÓ_ESTAÇÕES', False) else x


def _covariaveis(fase, conc, regras, fonte, pasta):
    """[23/12/2026] ERA5-Land e CHIRPS (JD-1, LP-1) nas estações das dobras e nos dias observados de cada variável, só para
    os candidatos que os pedem. ({variável: {nome: {estação: Serie}}}, relatório), ou _Parada."""
    nomes = {}
    for c in conc:
        if c['variável'] not in SEM_CÓDIGO and c['método'] in ('krigagem', 'anomalia'):
            nomes.setdefault(c['variável'], set()).update(n for cand in c['candidatos'] for n in cand.get('covariáveis', ())
                                                          if n != 'altitude')
    nomes = {v: n for v, n in nomes.items() if n}
    if not nomes:
        return {}, None
    ultima = None
    if any('CHIRPS' in n for n in nomes.values()):
        ultima = (regras.get('satélite') or {}).get('fim')
        if ultima is None:
            return _Parada("covariáveis: PS-1: falta regras['satélite']['fim'], a data da última imagem do CHIRPS")
    grupo = fase['etapas']['dobras']['grupo']
    cad = {c['estação']: c for c in fase['cadastro']}
    # as das dobras; [23/12/2026] e, no fim, as guardadas (§3, passo 6) e as séries curtas (CT-1), que a grade final prevê no ponto
    lidas = [(k, s) for k, s in fase['limpo'].items()] + list((fase.get('séries_curtas') or {}).items())
    guard = {c['estação'] for c in fase['cadastro'] if c.get('guardada')}
    pedidos = {var: {st: s.dia for (r, st, v), s in lidas if v == var and (st in grupo or st in guard or
                                                                           (r, st, v) in (fase.get('séries_curtas') or {}))}
               for var in nomes}
    estacoes = [(st, cad[st]['latitude'], cad[st]['longitude'])
                for st in sorted({st for p in pedidos.values() for st in p}, key=str)]
    try:
        if isinstance(fonte, BC.Banco):                                      # [25/12/2026] já lidas, em trabalhos separados
            cov, rel = fonte.ler(estacoes, pedidos, ultima, regras['raio_da_terra_km'])
        else:
            cov, rel = LC.ler(estacoes, pedidos, fonte, ultima, regras['raio_da_terra_km'],
                              guardar=lambda nome, ch, fazer, refazer: parte(pasta, nome, ch, fazer, refazer))
    except ValueError as e:
        return _Parada(f'covariáveis: {e}')
    with open(os.path.join(pasta, 'COVARIAVEIS_RELATORIO.csv'), 'w', encoding='utf-8', newline='') as f:     # JD-1 e LP-1
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('tipo', 'produto', 'variável', 'estação', 'valor'))
        for (produto, var), n in sorted(rel['dias_sem_produto'].items()):
            w.writerow(('dias sem produto', produto, var, '', n))
        for (produto, var, st), km in sorted(rel['mais_próximo'].items(), key=str):
            w.writerow(('maior distância em km ao ponto com valor', produto, var, st, f'{km:.1f}'))
    return cov, rel


CAMADAS_QUE_NAO_SERVEM = ('camadas: o teste das camadas da ida anterior não serve nesta (o código ou alguma entrada mudou); ele não foi refeito, '
                         'para a ida não estourar o tempo')


def _teste_das_camadas(leitura, extras, regras, pasta, processos, estações_por_grupo):
    """[23/12/2026] O teste das camadas B e C antes da escolha do método: uma rodada até as dobras com as estações B e C
    marcadas 'não_é_vizinha' (E4-A) e as métricas do camadas_metricas_d39 com o método de referência (E1-A)."""
    TE.passo('conferência das entradas')
    camada = {(r, str(e)): m for (r, e), m in extras['camada_da_estação'].items()}
    cadastro = [dict(c, **({'não_é_vizinha': True} if camada.get((c['rede'], str(c['estação']))) in ('B', 'C') else {}))
                for c in leitura['cadastro']]
    entradas = {k: leitura.get(k) for k in ('séries', 'vento', 'janela_das_automáticas', 'postos_da_ANA_do_INMET')}
    entradas.update({k: v for k, v in extras.items()
                     if k not in FORA_DAS_ENTRADAS}, cadastro=cadastro, data_final=_data_final(leitura))
    entradas['camada_no_teste'] = camada                                            # DC-1: só nesta rodada
    clima = {(r, str(e)): c for (r, e), c in extras['climas'].items()}

    de_teste = set(map(tuple, ((r, str(e)) for r, e in (regras.get('estações_de_teste') or {}).get('códigos', []))))
    operadoras = {(r, str(o).strip()) for r, os_ in (regras.get('estações_de_teste') or {}).get('operadoras', {}).items()
                  for o in os_}
    falta = CM.falta([c for c in cadastro if (c['rede'], str(c['estação'])) not in de_teste
                      and (c['rede'], str(c.get('operadora') or '').strip()) not in operadoras], clima, regras)
    if falta:                                                                       # antes da rodada longa
        return _Parada(falta)

    def roda():
        fase = V.fase1(entradas, regras, processos, estações_por_grupo, completa=True, até_dobras=True)
        if fase['estado'] != 'dobras':
            return _Parada(fase['parada'])
        fontes = {k: f for k, f in FONTES_DAS_CAMADAS.items()}
        lidas = {k[2] for k in leitura['séries'] if camada.get((k[0], str(k[1]))) in ('B', 'C') and k[0] not in SÓ_DEPOIS}
        t = dict(CM.testar(fase, camada, clima, fontes, regras, processos, lidas),
                 duplicatas_entre_camadas=fase['etapas']['duplicatas']['entre_camadas'],      # DC-1
                 cópias_entre_camadas=fase['etapas']['cópias']['entre_camadas'])              # nº 496: a DC-1 nas cópias
        TE.passo('gravar a parte no disco')
        return t
    if extras.get('camadas_prontas'):                               # [25/12/2026] veio de uma ida anterior: não refaz calado
        def roda():                                                                 # noqa: F811
            return _Parada(CAMADAS_QUE_NAO_SERVEM)
    return parte(pasta, 'camadas', chave_da_conta('camadas', entradas, regras, camada, clima), roda)


def _camadas(leitura, extras, regras_teste=None):
    """Tira as fontes das camadas B e C que o teste das camadas não aprovou (E1-A, E4-A): (leitura, pelas_camadas) ou _Parada."""
    mapa = extras.get('camada_da_estação')
    if mapa is None:
        return _Parada("camadas: falta extras['camada_da_estação'] {(rede, estação): 'A', 'B', 'C'}, pela tabela das camadas")
    rt = regras_teste or {}
    códigos = {(r, str(e)) for r, e in rt.get('códigos', [])}
    operadoras = {(r, str(o).strip()) for r, os_ in rt.get('operadoras', {}).items() for o in os_}
    camada, teste = {}, set()
    for c in leitura['cadastro']:
        k = (c['rede'], str(c['estação']))
        camada[k] = mapa.get((c['rede'], c['estação']), mapa.get(k))
        if k in códigos or (c['rede'], str(c.get('operadora') or '').strip()) in operadoras:
            teste.add(k)                                                     # o encadeamento tira antes de tudo
    erradas = sorted(f'{r} {e}: {camada[(r, e)]}' for r, e in camada
                     if (r, e) not in teste and camada[(r, e)] not in ('A', 'B', 'C'))
    if erradas:
        return _Parada(f'camadas: {len(erradas)} estação(ões) sem camada A, B ou C (FORA só nas de teste): {erradas[:5]}')
    de_fora = {k for k, m in camada.items() if m in ('B', 'C') and k not in teste}
    séries = {k: s for k, s in leitura['séries'].items() if (k[0], str(k[1])) not in de_fora}
    região = {(c['rede'], str(c['estação'])): c.get('região') for c in leitura['cadastro']}
    decisão = extras.get('camadas')
    por_var = {x['variável']: {e['fonte']: e for e in x['entram']} for x in (decisão or {}).get('decisão', [])}
    estranhas = sorted({f for x in por_var.values() for f in x} - set(FONTES_DAS_CAMADAS.values()))
    if estranhas:
        return _Parada(f'camadas: fonte desconhecida na decisão: {estranhas}')
    fica, fora, precisa = {}, [], []
    for k in sorted(k for k in leitura['séries'] if (k[0], str(k[1])) in de_fora):
        rede, est, var = k
        m = camada[(rede, str(est))]
        if rede not in SÓ_DEPOIS:
            fonte = FONTES_DAS_CAMADAS.get((rede, m))
            if fonte is None:
                return _Parada(f'camadas: a rede {rede} na camada {m} não é fonte do teste (D39 l.737)')
            if decisão is None:
                precisa.append((rede, est))
                continue
            if var not in por_var:
                return _Parada(f'camadas: a decisão não traz a variável {var}, da fonte {fonte}')
            entrada = por_var[var].get(fonte)
            if entrada is not None:
                clima = decisão['climas'].get((rede, est))
                if clima is None or região.get((rede, str(est))) is None:
                    return _Parada(f'camadas: falta o clima ou a região da estação {rede} {est}')
                if CAM.entra_na_grade(entrada, região[(rede, str(est))], clima):
                    fica[k] = leitura['séries'][k]
                    continue
        fora.append({'rede': rede, 'estação': est, 'variável': var, 'fonte': f'{rede} · {m}'})
    if precisa:
        return _Parada(f'camadas B e C: há {len(set(precisa))} estação(ões) de camada B ou C e falta a decisão do teste das '
                       'camadas, que vem antes da escolha do método (E1-A, E4-A); o programa o calcula com extras[\'climas\'] e '
                       'regras[\'concorrentes\']', testar=True)
    séries.update(fica)
    com_série = {(k[0], str(k[1])) for k in séries}
    cad = [c for c in leitura['cadastro']
           if (c['rede'], str(c['estação'])) not in de_fora or (c['rede'], str(c['estação'])) in com_série]
    return dict(leitura, séries=séries, cadastro=cad), fora


def recorta(leitura, data_final, guardada=None):
    """[24/12/2026] A leitura sem os dias depois da data final: séries, janela das automáticas, vento e insolação. A série que fica sem nenhum dia sai; o
    cadastro não muda. Em 'sem_dado_pela_data_final', as estações que só tinham valor depois dela e os locais do sorteio (`guardada`) que ficaram sem
    nenhuma estação com valor por isso."""
    fim, out, antes, depois = data_final.toordinal(), dict(leitura), set(), set()
    for nome in ('séries', 'janela_das_automáticas', 'vento', 'insolação'):
        x = leitura.get(nome)
        if not x:
            continue
        out[nome] = {}
        for k, s in x.items():
            fica = np.asarray(s.dia) <= fim
            if nome != 'janela_das_automáticas':                            # a contagem usa a série nominal, da mesma estação
                tem = np.isfinite(s.velocidade if nome == 'vento' else s.valor)
                antes |= {(k[0], str(k[1]))} if tem.any() else set()
                depois |= {(k[0], str(k[1]))} if (tem & fica).any() else set()
            if fica.all():
                out[nome][k] = s
            elif fica.any():
                out[nome][k] = type(s)(*[c[fica] for c in s])
    sem, locais = antes - depois, []
    rede = {}
    for c in leitura.get('cadastro') or []:
        rede.setdefault(str(c['estação']), (c['rede'], str(c['estação'])))
    guardados = (guardada or {}).get('guardados') or []
    for g in guardados:
        dele = {tuple(str(e).split('|', 1)) if '|' in str(e) else rede.get(str(e)) for e in g['estações']}
        if dele & sem and not dele & depois:
            locais.append(tuple(str(e) for e in g['estações']))
    out['sem_dado_pela_data_final'] = {'data_final': data_final.isoformat(), 'estações': sorted(sem), 'locais_guardados': locais,
                                       'locais_guardados_no_total': len(guardados)}
    return out


def _data_final(leitura):
    """[27/12/2026] A data final com que a leitura foi recortada (AAAA-MM-DD), ou None. O deslocamento da data corta de novo por ela."""
    return (leitura.get('sem_dado_pela_data_final') or {}).get('data_final')


def _grava_sem_dado(sem, guardada, pasta):
    """[24/12/2026] SEM_DADO_PELA_DATA_FINAL.csv: uma linha por estação, dizendo se é da rede guardada."""
    guardadas = {str(e).split('|')[-1] for g in (guardada or {}).get('guardados') or [] for e in g['estações']}
    with open(os.path.join(pasta, SEM_DADO), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('rede', 'estação', 'guardada', 'data_final'))
        w.writerows((r, e, 'sim' if e in guardadas else '', sem['data_final']) for r, e in sem['estações'])


def _falta_no_cadastro(leitura, extras, regras):
    """[24/12/2026] O que pararia a ida seguinte e já se vê no cadastro: estação sem camada, sem coordenada conferida ou sem altitude nenhuma."""
    out = []
    x = _camadas(leitura, extras, regras.get('estações_de_teste'))
    if isinstance(x, _Parada) and not x.testar:
        out.append(x.motivo)
    rt = regras.get('estações_de_teste') or {}
    teste = {(r, str(e)) for r, e in rt.get('códigos', [])}
    operadoras = {(r, str(o).strip()) for r, os_ in rt.get('operadoras', {}).items() for o in os_}
    cad = [c for c in leitura['cadastro'] if (c['rede'], str(c['estação'])) not in teste and (c['rede'], str(c.get('operadora') or '').strip()) not in operadoras]
    coords = {(c['rede'], c['estação']) for c in extras.get('coordenadas') or []}
    srtm = extras.get('srtm') or {}

    def sem(z):
        return z is None or (isinstance(z, float) and np.isnan(z))
    for nome, quem in (('coordenada: sem a conferência de "dentro do Brasil"', [c for c in cad if (c['rede'], c['estação']) not in coords]),
                       ('altitude: sem valor no cadastro e no SRTM', [c for c in cad if sem(c.get('altitude')) and
                                                                      sem(srtm.get((c['rede'], c['estação']), srtm.get(c['estação'])))])):
        if quem:
            out.append(f'{nome}: {len(quem)} estação(ões): ' + ', '.join(sorted(f"{c['rede']}:{c['estação']}" for c in quem)[:5]))
    return out


def _ja_feita():
    raise ValueError('uma parte da P7 que devia estar pronta não está')


def _conta_normais(fase, pasta):
    """[23/12/2026] NORMAIS_CONTAGEM.csv, antes de qualquer erro da P7: em cada variável, região e mês, as estações das dobras com normal e as que
    ficam fora pela NA-1, pela MD-1 ou por não ter dado no período da normal."""
    grupo = fase['etapas']['dobras']['grupo']
    regiao = {c['estação']: c.get('região') or '' for c in fase['cadastro']}
    caso = {(x['variável'], x['estação'], x['mês']): 'com_normal' for x in fase['etapas']['normais']['normais']}
    caso.update({(x['variável'], x['estação'], x['mês']): 'fora_' + x['motivo'][:4] for x in fase['etapas']['normais']['fora']})
    conta = {}
    for est, var in sorted({(k[1], k[2]) for k in fase['limpo'] if k[1] in grupo}, key=str):
        for mes in range(1, 13):
            x = conta.setdefault((var, regiao[est], mes), {'com_normal': 0, 'fora_NA-1': 0, 'fora_MD-1': 0, 'sem_dado_no_período': 0})
            x[caso.get((var, est, mes), 'sem_dado_no_período')] += 1
    with open(os.path.join(pasta, 'NORMAIS_CONTAGEM.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('variável', 'região', 'mês', 'estações', 'com_normal', 'fora_NA-1', 'fora_MD-1', 'sem_dado_no_período'))
        for k, x in sorted(conta.items()):
            w.writerow((*k, sum(x.values()), *x.values()))


def _conta_series(fase, pasta):
    """[24/12/2026] CONTAGEM_SERIES.csv: estações e dias com valor, já limpos, nas dobras, por variável, rede e região. É a base da SB-1 lado a lado."""
    grupo = fase['etapas']['dobras']['grupo']
    regiao = {c['estação']: c.get('região') or '' for c in fase['cadastro']}
    conta = {}
    for (rede, est, var), s in fase['limpo'].items():
        n = int((~np.isnan(s.valor)).sum())
        if est in grupo and n:
            x = conta.setdefault((var, rede, regiao[est]), [0, 0])
            x[0] += 1
            x[1] += n
    with open(os.path.join(pasta, 'CONTAGEM_SERIES.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('variável', 'rede', 'região', 'estações', 'dias'))
        for k, x in sorted(conta.items()):
            w.writerow((*k, *x))


COLUNAS_P7 = ('variável', 'concorrente', 'modo', 'dias_com_medida', 'previstos', 'sem_previsão', 'limitados', 'da_referência')


def _conta_p7(fase, var, nome, modo, saida):
    """[23/12/2026] Dias com medida nas estações das dobras, previstos e sem previsão, de um concorrente num modo."""
    grupo = fase['etapas']['dobras']['grupo']
    dias = sum(int((~np.isnan(s.valor)).sum()) for (_r, est, v), s in fase['limpo'].items() if v == var and est in grupo)
    n = len(saida['erros'])
    return {'variável': var, 'concorrente': nome, 'modo': modo, 'dias_com_medida': dias, 'previstos': n, 'sem_previsão': dias - n,
            **{k: (saida.get('contagens') or {}).get(k, '') for k in ('limitados', 'da_referência')}}


def _pedacos(pasta, nome, chave_):
    """Os pedaços gravados da parte `nome`, com a chave dela: a lista completa, ou None se não há nenhum. ValueError se faltar algum ou se forem de
    outra rodada: a conta inteira, de muitas horas, não é refeita calada."""
    man = os.path.join(pasta, MANIFESTO)
    if not os.path.exists(man):
        return None
    molde, por_n, outros = re.compile(re.escape(nome) + r' (\d+) de (\d+)'), {}, 0
    with open(man, encoding='utf-8', newline='') as f:
        ultimas = {x['parte']: x for x in csv.DictReader(f)}
    for x in ultimas.values():
        m = molde.fullmatch(x['parte'])
        if m:
            k, n = int(m[1]), int(m[2])
            if x['chave'] == chave_da_conta(chave_, k, n):
                por_n.setdefault(n, set()).add(k)
            else:
                outros += 1
    if not por_n and not outros:
        return None
    for n in sorted(por_n):
        if por_n[n] == set(range(1, n + 1)):
            return [carrega(pasta, f'{nome} {k} de {n}') for k in range(1, n + 1)]
    if not por_n:
        raise ValueError(f'{nome}: há {outros} pedaço(s) de outra rodada (chave diferente) e nenhum desta')
    n = max(por_n, key=lambda n: len(por_n[n]) / n)
    raise ValueError(f'{nome}: falta(m) o(s) pedaço(s) {sorted(set(range(1, n + 1)) - por_n[n])} de {n}')


def _em_pedacos(pasta, nome, chave_, grupo, inteira, pedaco=None, junta=None):
    """A parte `nome` da P7: já feita, juntada dos pedaços, ou inteira. Com uma parcela dela pedida, só o pedaço."""
    pedida = _PARCELA is not None and _PARCELA['parte'] == nome
    if pedida and _PARCELA['n'] > 1:
        if pedaco is None:
            raise ValueError(f'{nome}: esta parte não se divide em pedaços')
        k, n = _PARCELA['k'], _PARCELA['n']
        ests = PD.pedaco(grupo, k, n)
        parte(pasta, _nome_da_parcela(_PARCELA), chave_da_conta(chave_, k, n), lambda: PD.feito(k, n, ests, pedaco(set(ests))))
        raise _Feita(_nome_da_parcela(_PARCELA))
    linha = _ultima(pasta, nome)
    pronta = linha is not None and linha['chave'] == chave_ and _conferido(pasta, linha)
    pedacos = None if junta is None or pronta else _pedacos(pasta, nome, chave_)

    def junta_e_avisa():
        saida, avisos = junta(pedacos)
        for a in avisos:
            print(f'AVISO, {nome}: {a}', flush=True)
        return saida
    saida = parte(pasta, nome, chave_, inteira if pedacos is None else junta_e_avisa)
    if pedida:
        raise _Feita(nome)
    return saida


def junta_manifestos(destino, origens, so=None):
    """[23/12/2026] Traz para a pasta `destino` as partes de outras pastas (os trabalhos da fila), com o SHA-256 conferido. A mesma parte, com a mesma
    chave e outro SHA-256, é ValueError: não se escolhe uma calado. O que já está no destino não é copiado de novo. so: se dado, só entram as partes
    cujo nome ele aceita (os meses do banco, 26/12/2026)."""
    man = os.path.join(destino, MANIFESTO)
    vistas = {}
    if os.path.exists(man):
        with open(man, encoding='utf-8', newline='') as f:
            vistas = {(x['parte'], x['chave']): x['sha256'] for x in csv.DictReader(f)}
    novas = []
    for origem in origens:
        if not os.path.exists(os.path.join(origem, MANIFESTO)):
            raise ValueError(f'{origem}: sem {MANIFESTO}, nenhuma parte para juntar')
        with open(os.path.join(origem, MANIFESTO), encoding='utf-8', newline='') as f:
            linhas = {(x['parte'], x['chave']): x for x in csv.DictReader(f) if so is None or so(x['parte'])}
        for k, x in linhas.items():
            if vistas.get(k) == x['sha256']:
                continue
            if k in vistas:
                raise ValueError(f"{x['parte']}: duas saídas diferentes com a mesma chave ({origem})")
            if not _conferido(origem, x):
                raise ValueError(f"{x['parte']}: não está em {origem} ou o SHA-256 não bate")
            vistas[k] = x['sha256']
            novas.append((origem, x))
    os.makedirs(os.path.join(destino, 'partes'), exist_ok=True)
    for origem, x in novas:
        shutil.copyfile(os.path.join(origem, x['arquivo']), os.path.join(destino, x['arquivo']))
    novo = not os.path.exists(man)
    with open(man, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS)
        if novo:
            w.writeheader()
        w.writerows(x for _o, x in novas)
    return [x['parte'] for _o, x in novas]


def _uma_parcela(parcela, roda):
    """Roda até a parcela pedida ficar pronta. {'parou_em', 'paradas', 'parcela': o nome dela, se ficou pronta}."""
    global _PARCELA
    r = {'parou_em': 'parcela', 'paradas': [], 'parcela': None}
    try:
        p = {'parte': str(parcela['parte']), 'k': int(parcela.get('k', 1)), 'n': int(parcela.get('n', 1))}
        if not p['parte'].startswith('P7 ') or not 1 <= p['k'] <= p['n']:
            raise ValueError
    except (KeyError, TypeError, ValueError):
        return dict(r, paradas=[f"extras['parcela'] tem de ser {{'parte': 'P7 …', 'k', 'n'}}, com k de 1 a n (veio {parcela!r})"])
    _PARCELA = p
    try:
        sai = roda()
    except _Feita as e:
        return dict(r, parou_em=None, parcela=str(e))
    except _Falta as e:
        return dict(r, paradas=[f'{_nome_da_parcela(p)}: falta a parte "{e}", que tem de estar pronta antes'])
    finally:
        _PARCELA = None
    return dict(r, paradas=sai['paradas'] or [f"{p['parte']}: não é uma parte da P7 nestas regras"])


def _p7(fase, c, regras, cov, params, modo, processos, **mais):
    """A validação cruzada do concorrente `c` num modo; so_dentro e escolha, só na krigagem e na anomalia."""
    a = (fase['limpo'], fase['cadastro'], fase['etapas']['dobras'], c['variável'], c['nome'])
    m = c['método']
    if m == 'anomalia':
        return AN.validacao_cruzada(*a, c['candidatos'], regras, params, cov, modo, processos, **mais)
    if m == 'krigagem':
        return KR.validacao_cruzada(*a, c['candidatos'], regras, cov, modo, processos, **mais)
    if m == 'duas etapas':
        return DE.validacao_cruzada(*a, c['candidatos'], regras, modo, processos, **mais)
    if m == 'gradiente':
        return GD.validacao_cruzada(*a, c['candidatos'], regras, modo, processos)
    return CV.validacao_cruzada(*a, m, c['candidatos'], regras, modo, processos)


def depois_da_leitura(leitura, extras, regras, pasta, processos=1, estações_por_grupo=50):
    """O _depois_da_leitura; com extras['parcela'] ([23/12/2026], {'parte': 'P7 …', 'k', 'n'}), só aquela parte da P7, ou o pedaço k de n dela.
    [24/12/2026] Os números da N-1 (normal da precipitação) entram aqui, por fora do regras_producao_d39.py. Com extras['comparação_SB1'] = True, depois
    de tudo, a SB-1 lado a lado (comparacao_sb1_d39), que só relata."""
    regras = NA.com_a_normal(regras)
    def roda():
        return _depois_da_leitura(leitura, extras, regras, pasta, processos, estações_por_grupo)
    if extras.get('parcela') is None or _PARCELA is not None:
        r = roda()
        if extras.get('comparação_SB1') and _PARCELA is None:
            import comparacao_sb1_d39 as CS
            try:
                r['comparação_SB1'] = CS.comparar(r, leitura, extras, regras, pasta, processos)
            except ValueError as e:                                  # é só leitura: não muda nada do que já saiu
                r['paradas'].append(str(e))
                print(f'PARADA na SB-1 lado a lado: {e}', flush=True)
        return r
    return _uma_parcela(extras['parcela'], roda)


def _depois_da_leitura(leitura, extras, regras, pasta, processos, estações_por_grupo):
    """P1 a P8 a partir da leitura (cadastro, séries, vento, janela_das_automáticas) e das entradas a mais (srtm ou arquivo_srtm {'caminho', 'sha256'}, coordenadas,
    guardada, fichas, arquivo_marcas_chirps (LP-N) ou, só fora da fila, listas_chirps ou pasta_listas_chirps, camadas, covariaveis_estacao ou fonte_covariaveis, 'grade', para a P10, e
    'quadro', para a P12). Devolve {'parou_em', 'paradas', 'quadros', 'escolhidos', 'leituras', 'grade', 'quadro_final'}."""
    r = {'parou_em': None, 'paradas': [], 'quadros': {}, 'escolhidos': {}, 'leituras': {}, 'grade': None,
         'quadro_final': None}

    def para(onde, motivo):
        r['parou_em'] = r['parou_em'] or onde
        r['paradas'].append(motivo)
        print(f'PARADA em {onde}: {motivo}', flush=True)
        return r

    if extras.get('até') not in (None, 'cadastro', 'camadas', 'normais', 'covariáveis'):
        return para('entradas', f"extras['até'] só aceita 'cadastro', 'camadas', 'normais' ou 'covariáveis' (veio {extras['até']!r})")
    com_grade = [x for x in (extras.get('grade'), extras.get('quadro')) if x is not None]            # [26/12/2026] antes das horas de conta
    if com_grade and extras.get('até') is None and _fonte_dos_pixels(extras) is None \
            and getattr(extras.get('fonte_covariaveis'), 'SÓ_ESTAÇÕES', False) \
            and (com_grade[0].get('altitude_pixel') is None or pede_covariavel_no_pixel(regras.get('concorrentes') or ())):
        return para('entradas', "o banco das covariáveis só serve às estações: a grade precisa da fonte dos pixels "
                                "(extras['fonte_pixels'], Earth Engine, só leitura)")
    if extras.get('pasta_listas_chirps') is not None and extras.get('listas_chirps') is None:          # LG-1
        try:
            listas, r['listas_chirps'] = LC.listas_do_chirps(extras['pasta_listas_chirps'])
        except (ValueError, OSError) as e:
            return para('listas do CHIRPS', str(e))
        extras = dict(extras, listas_chirps=listas)
    sat = (regras.get('decisão') or {}).get('satélite')
    if sat is not None:                                                                                # LP-N: o cadastro para a célula do Colab
        try:
            r['cadastro_das_marcas'] = MC.grava_cadastro(leitura, os.path.join(pasta, 'CADASTRO_PRECIPITACAO.csv'), sat['variável'])
        except ValueError as e:
            return para('marcas do CHIRPS', str(e))
    if extras.get('arquivo_marcas_chirps') is not None:                                                # LP-N: a ficha, com o 'caminho' do CSV
        try:
            if extras.get('listas_chirps') is not None:
                raise ValueError('marcas do CHIRPS: vieram as marcas prontas e as listas; use só uma das duas')
            if sat is None:
                raise ValueError("marcas do CHIRPS: vieram marcas, mas falta regras['decisão']['satélite'] (MS-1)")
            extras = dict(extras, marcas_chirps=MC.ler(extras['arquivo_marcas_chirps'], leitura, regras, sat['variável']))
        except (ValueError, OSError, KeyError) as e:
            return para('marcas do CHIRPS', str(e))
        r['marcas_chirps'] = len(extras['marcas_chirps'])
    if extras.get('arquivo_srtm') is not None:                                                         # AL-F: {'caminho', 'sha256'}
        try:
            if extras.get('srtm') is not None:
                raise ValueError('altitudes do SRTM: vieram o arquivo_srtm e o srtm; use só um dos dois')
            srtm, r['srtm'] = AS.ler(extras['arquivo_srtm']['caminho'], extras['arquivo_srtm'].get('sha256'))
        except (ValueError, OSError) as e:
            return para('altitudes do SRTM', str(e))
        extras = dict(extras, srtm=srtm)
    if extras.get('até') == 'cadastro':                             # [24/12/2026] a 1ª ida: antes de qualquer conta
        if sat is None:
            return para('marcas do CHIRPS', "falta regras['decisão']['satélite'] (MS-1): sem ela o cadastro das marcas não é gravado")
        para('cadastro', "a rodada para depois do CADASTRO_PRECIPITACAO.csv (extras['até'] = 'cadastro'); nada da P1 em diante foi calculado")
        for motivo in _falta_no_cadastro(leitura, extras, regras):
            para('cadastro', motivo)
        return r
    x = _camadas(leitura, extras, regras.get('estações_de_teste'))
    if isinstance(x, _Parada) and x.testar and extras.get('climas') is not None and regras.get('concorrentes'):
        with TE.etapa('teste das camadas'):                         # [24/12/2026] nº 429: a hora de cada etapa no LOG
            t = _teste_das_camadas(leitura, extras, regras, pasta, processos, estações_por_grupo)     # E1-A, E4-A
            if isinstance(t, _Parada):
                TE.parou()
        if isinstance(t, _Parada):
            return para('camadas', t.motivo)
        if extras.get('até') == 'camadas':                          # [25/12/2026] a ida "camadas": antes de aplicar a decisão, que não sai no LOG nem no resumo
            return para('camadas prontas', "a rodada para depois do teste das camadas (extras['até'] = 'camadas'); nada da P1-P6 foi calculado")
        extras = dict(extras, camadas=t)
        r['quadros']['camadas'] = t
        CM.grava_leitura(t['leitura_365_dias'], pasta)                  # [24/12/2026] item 11
        x = _camadas(leitura, extras, regras.get('estações_de_teste'))
    if isinstance(x, _Parada):
        return para('camadas', x.motivo)
    if extras.get('até') == 'camadas':
        return para('camadas', "extras['até'] = 'camadas' sem teste das camadas para fazer")
    leitura, pelas_camadas = x
    entradas = {k: leitura.get(k) for k in ('cadastro', 'séries', 'vento', 'janela_das_automáticas',
                                            'postos_da_ANA_do_INMET', 'insolação')}            # [23/12/2026] AI-1 e OQ-1
    entradas.update({k: v for k, v in extras.items() if k not in FORA_DAS_ENTRADAS}, data_final=_data_final(leitura))

    def p1_p6():
        out = V.fase1(entradas, regras, processos, estações_por_grupo, completa=True, até_dobras=True)
        dia = out.get('etapas', {}).get('radiação_estimada', {}).get('dia_da_insolação')
        if dia is not None:                                          # BI-1: "a rodada para e me mostra"; sai também quando não para
            with open(os.path.join(pasta, 'CONFERENCIA_DIA_INSOLACAO.csv'), 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, RA.COLUNAS, lineterminator='\n')
                w.writeheader()
                w.writerows(dia)
        sem = out.get('etapas', {}).get('dias_sem_status')
        if sem is not None:                                          # SB-1: por estação (com o código da rede) e ano
            with open(os.path.join(pasta, 'DIAS_SEM_STATUS_ANA.csv'), 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, ('rede', 'estação', 'variável', 'ano', 'dias', 'aviso'), lineterminator='\n')
                w.writeheader()
                w.writerows(sem)
        if out['estado'] != 'dobras':
            return _Parada(out['parada'])
        out['pelas_camadas'] = pelas_camadas
        TE.passo('gravar a parte no disco')
        return out
    with TE.etapa('P1-P6'):
        TE.passo('conferência das entradas')
        k1 = chave_da_conta('P1-P6', entradas, regras, pelas_camadas)
        fase = parte(pasta, 'P1-P6', k1, p1_p6)
        if isinstance(fase, _Parada):
            TE.parou()
    if isinstance(fase, _Parada):
        return para('P1-P6', fase.motivo)
    motivo = _marca_dos_dados(pasta, k1, fase)                       # [26/12/2026] antes de qualquer pedaço
    if motivo:
        return para('P1-P6', motivo)

    _conta_normais(fase, pasta)
    _conta_series(fase, pasta)
    if extras.get('até') == 'normais':                              # [23/12/2026] a primeira ida à fila: a contagem antes de qualquer erro
        return para('normais', "a rodada para depois do NORMAIS_CONTAGEM.csv (extras['até'] = 'normais'); nada da P7 foi calculado")
    conc = regras.get('concorrentes')
    if not conc:
        return para('P7', "faltam as listas de concorrentes (regras['concorrentes'])")
    variáveis = sorted({c['variável'] for c in conc} | set(OBRIGATÓRIOS))     # a que falta inteira também é avisada
    erros, na_grade, partes_p7, contagens = {}, {}, {}, []
    cov = extras.get('covariaveis_estacao')
    if cov is None and extras.get('fonte_covariaveis') is not None:
        lido = _covariaveis(fase, conc, regras, extras['fonte_covariaveis'], pasta)
        if isinstance(lido, _Parada):
            return para('covariáveis', lido.motivo)
        cov, r['covariaveis'] = lido
    if extras.get('até') == 'covariáveis':                          # [24/12/2026] a 3ª ida: os trabalhos da P7 não leem o Earth Engine
        if cov is None:
            return para('covariáveis', "extras['até'] = 'covariáveis' sem a fonte_covariaveis: nada para ler")
        return para('covariáveis lidas', "a rodada para depois das covariáveis (extras['até'] = 'covariáveis'); nada da P7 foi calculado")
    for var in variáveis:
        if var in SEM_CÓDIGO:
            para('P7', f'{var}: {SEM_CÓDIGO[var]}; sem validação nem decisão dela')
            continue
        if var == RS and not fase['etapas'].get('radiação_estimada', {}).get('séries'):
            para('P7', f"{var}: nenhuma série estimada das convencionais (OQ-1): falta leitura['insolação'], ou nada nela passou; "
                       'nem validação nem decisão dela')
            continue
        meus = [c for c in conc if c['variável'] == var]
        falta = [n for n in ('referência',) + OBRIGATÓRIOS.get(var, ()) if n not in {c['nome'] for c in meus}]
        if falta:                                                              # antes de qualquer erro da variável
            para('P7', f'{var}: falta(m) concorrente(s) do protocolo: {", ".join(falta)}; nem validação nem decisão dela')
            continue
        kr = [c for c in meus if c['método'] == 'krigagem']
        cv = None if cov is None else cov.get(var, {})                   # o ERA5-Land é o da mesma variável (LC-1 (v))
        if kr and cov is None:
            para('P7', f'{var}: a krigagem precisa de covariaveis_estacao (ou de fonte_covariaveis nos extras)')
            continue
        vazias = sorted({n for c in kr for cand in c['candidatos'] for n in cand['covariáveis']
                         if n != 'altitude' and not any(len(s.dia) for s in cv.get(n, {}).values())})
        if vazias:
            para('P7', f'{var}: covariável sem dado em covariaveis_estacao: {", ".join(vazias)}; nem validação nem decisão dela')
            continue
        ms1 = {'variável': P, 'método': 'satélite'}
        if any(c['nome'] == 'satélite' for c in meus) and (var != P or regras['decisão'].get('satélite') != ms1):
            para('P7', f"{var}: o satélite precisa de regras['decisão']['satélite'] = {ms1} (MS-1)")
            continue
        pedida = None
        if _PARCELA is not None:                                               # só o concorrente da parcela e, para a anomalia, as escolhas dos outros
            pedida = next((c['nome'] for c in meus if _PARCELA['parte'] in [f'P7 {var} {c["nome"]} {x}' for x in ('escolha',) + MODOS]), None)
            if pedida is None:
                continue
        saídas_blocos, feitos = {}, []
        grupo = fase['etapas']['dobras']['grupo']
        try:
            for c in sorted(meus, key=lambda c: c['método'] == 'anomalia'):        # a anomalia usa as escolhas dos outros (ES-1)
                params = None
                if pedida not in (None, c['nome']) and (c['nome'] not in DA_ANOMALIA or 'anomalia' not in {x['método'] for x in meus if x['nome'] == pedida}):
                    continue
                if c['método'] == 'anomalia':
                    usados = _escolhas_para_a_anomalia(var, meus, saídas_blocos)
                    params = AN.parametros(fase['etapas']['dobras'], var, **usados)
                usa_cov = cv if c['método'] in ('krigagem', 'anomalia') else None
                k7 = chave_da_conta('P7', k1, c, MODOS, usa_cov, *([params] if params else []))
                escolha = None
                if c['método'] in ESCOLHA_À_PARTE and len(c['candidatos']) > 1:              # [23/12/2026] a escolha não usa o modo: uma vez só
                    escolha = _em_pedacos(pasta, f'P7 {var} {c["nome"]} escolha', chave_da_conta(k7, 'escolha'), grupo,
                                          lambda: _p7(fase, c, regras, usa_cov, params, 'blocos', processos, so_dentro=True),
                                          lambda ests: _p7(fase, c, regras, usa_cov, params, 'blocos', processos, so_dentro=True, alvos=ests),
                                          lambda ps: PD.junta_escolha(ps, grupo, len(c['candidatos'])))
                    if pedida not in (None, c['nome']):
                        saídas_blocos[c['nome']] = escolha                      # à anomalia basta a escolha (ES-1)
                        continue
                for modo in MODOS:
                    nome = f'P7 {var} {c["nome"]} {modo}'
                    if pedida is not None and _PARCELA['parte'] != nome and (pedida == c['nome'] or modo != 'blocos'):
                        continue                                                # dos outros, a anomalia usa só a escolha dos blocos
                    def p7(ests=None, modo=modo):
                        mais = {k: v for k, v in (('escolha', escolha), ('alvos', ests)) if v is not None}
                        return _p7(fase, c, regras, usa_cov, params, modo, processos, **mais)
                    partes_p7[(var, c['nome'], modo)] = (nome, chave_da_conta(k7, modo))
                    saida = _em_pedacos(pasta, nome, chave_da_conta(k7, modo), grupo, p7, *((p7, lambda ps: PD.junta_de_fora(ps, grupo, escolha))
                                                                                    if c['método'] in ESCOLHA_À_PARTE else ()))
                    contagens.append(_conta_p7(fase, var, c['nome'], modo, saida))
                    if modo == 'blocos':
                        saídas_blocos[c['nome']] = saida
                        na_grade[(var, c['nome'])] = {'nome': c['nome'], 'método': c['método'],
                                                      'candidato': dict(c['candidatos'][saida['candidato_da_grade']],
                                                                        **(params or {}).get(None, {}))}      # ES-1: a da grade
                        feitos.append((c['nome'], saida['erros'], k7))
        except ValueError as e:                                      # [23/12/2026] a variável para, sem decisão; as outras seguem
            traceback.print_exc()                                    # no registro da rodada: diz se é parada legítima ou erro do programa
            para('P7', f'{var}: {c["nome"]}: {e}; sem decisão dela')
            continue
        if feitos:                                                   # na ordem das regras, como a anomalia não mudasse
            ordem = [c['nome'] for c in meus]
            erros[var] = sorted(feitos, key=lambda x: ordem.index(x[0]))

    if _PARCELA is not None:
        return r
    with open(os.path.join(pasta, 'CONTAGENS_P7.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS_P7, lineterminator='\n')
        w.writeheader()
        w.writerows(contagens)

    for var in variáveis:
        if var not in erros:                                                   # parou antes da P7
            continue
        k = chave('P8', [ke for _n, _e, ke in erros[var]], regras, fase['marcados'])
        r['quadros'][var] = parte(pasta, f'P8 {var}', k,
                                  lambda var=var: DEC.decidir([e for _n, e, _k in erros[var]], regras, marcados=fase['marcados']))
        quadro, sat = r['quadros'][var], None
        if S8.satelite_que_passou(quadro, var) is not None:                    # MS-1; falta a quebra de 1981 (SH-1)
            quebra = parte(pasta, 'P8 quebra de 1981', chave('P8 quebra de 1981', k, k1),
                           lambda var=var, quadro=quadro: S8.testar(fase, {n: e for n, e, _k in erros[var]}, quadro, regras, var))
            r['quadros']['satélite, quebra de 1981'] = quebra
            sat = na_grade[(var, quebra['satélite'])] if quebra['entra'] else None
        r['escolhidos'][var] = {'sem_satélite': na_grade[(var, S8.sem_satelite(quadro, var))], 'satélite': sat}
        cv = None if cov is None else cov.get(var, {})
        try:
            linhas = parte(pasta, f'P9 séries curtas {var}', chave('P9', k, k1, r['escolhidos'][var], cv),       # CT-1, só leitura
                           lambda var=var, cv=cv: SC.calcular(fase, r['escolhidos'][var], var, regras, cv, processos))
        except ValueError as e:                                      # é só leitura: não derruba as outras variáveis
            para('P9', f'{var}: os erros das séries curtas não saíram: {e}')
            continue
        r['leituras'].setdefault('séries curtas', []).extend(linhas)
    def grava_curtas():
        with open(os.path.join(pasta, 'SERIES_CURTAS.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, SC.COLUNAS, lineterminator='\n')
            w.writeheader()
            w.writerows(r['leituras']['séries curtas'])
    if r['leituras'].get('séries curtas'):
        grava_curtas()
    def a_grade(trocas=()):
        try:
            r['grade'] = GM.rodar(fase, r['escolhidos'], extras['grade'], regras, cov, _fonte_dos_pixels(extras), pasta, parte,
                                  chave, k1, trocas)
        except ValueError as e:
            para('P10', f'a grade diária parou: {e}')
        return r['grade'] and r['grade']['meses']
    if extras.get('grade') is not None and extras.get('quadro') is None:      # [23/12/2026, item (7)] só quando pedida
        a_grade()
        print('AVISO: grade sem o quadro final: o método é o nacional em todos os pixels, sem o tratamento individual (§5)', flush=True)
    if extras.get('quadro') is not None:                             # [23/12/2026, item (9)] só quando pedido
        def erros_de(modo, var, nome):
            return parte(pasta, *partes_p7[(var, nome, modo)], _ja_feita)['erros'].por_estacao

        def dos_escolhidos(modo):
            out = {}
            for var, e in r['escolhidos'].items():
                for x in (e['sem_satélite'], e['satélite']):
                    if x is not None:
                        out.setdefault(var, {})[x['nome']] = erros_de(modo, var, x['nome'])
            return out
        candidatos = {}                                              # [24/12/2026] F-1: os métodos sem satélite, na ordem da lista
        for c in conc:
            if (c['variável'], c['nome']) in na_grade and c['nome'] != 'satélite':
                candidatos.setdefault(c['variável'], {})[c['nome']] = na_grade[(c['variável'], c['nome'])]
        try:
            q = extras['quadro']
            if q.get('malha_de_estados') is not None and extras.get('grade') is not None and extras['grade'].get('malha_de_estados') is None:
                raise ValueError("a malha de estados está só no quadro; com a grade, ela vai em extras['grade']")                      # item 13
            onde = GM.base(fase, extras.get('grade') or q, regras, _fonte_dos_pixels(extras), pasta, parte, chave)
            r['quadro_final'] = QF.rodar(fase, r['escolhidos'], {m: dos_escolhidos(m) for m in MODOS}, (onde[0], onde[2], onde[3]),
                                         q.get('fonte'), extras.get('listas_chirps'), regras, cov, pasta, parte, chave, k1,
                                         a_grade if extras.get('grade') is not None else None, processos, leitura.get('sem_dado_pela_data_final'),
                                         candidatos, erros_de, q.get('causas'), q.get('estações_do_autor'), leitura.get('postos_da_ANA_do_INMET'),
                                         leitura['séries'])                                                  # nº 496, item (6)
            for var in dict.fromkeys(t['variável'] for t in r['quadro_final'].get('trocas') or ()):       # CT-1: com o método de cada pixel da grade final
                minhas = [t for t in r['quadro_final']['trocas'] if t['variável'] == var]
                cv = None if cov is None else cov.get(var, {})
                linhas = parte(pasta, f'P12 séries curtas {var}', chave('P12 séries curtas', k1, r['escolhidos'][var], cv, minhas),
                               lambda var=var, cv=cv, minhas=minhas: SC.calcular(fase, r['escolhidos'][var], var, regras, cv, processos, minhas))
                r['leituras']['séries curtas'] = [x for x in r['leituras'].get('séries curtas', []) if x['variável'] != var] + linhas
                grava_curtas()
        except ValueError as e:
            para('P12', f'o quadro final parou: {e}')
            if extras.get('grade') is not None and r['grade'] is None:
                para('P10', 'a grade diária não rodou: o método de cada pixel sai do quadro final (§5), que parou')
    return r


DA_ANOMALIA = ('krigagem', 'gradiente', 'duas etapas')              # ES-1, pelo nome


def _escolhas_para_a_anomalia(var, meus, saídas):
    """ES-1: (candidatos, saída) da krigagem, do gradiente e das duas etapas, para o AN.parametros. Pelo nome: o satélite
    também usa o método krigagem e nunca é ele."""
    por_nome = {c['nome']: c for c in meus}

    def par(nome):
        c = por_nome.get(nome)
        return None if c is None else (c['candidatos'], saídas[c['nome']])
    return {'krigagem': par('krigagem'), 'gradiente': par('gradiente'), 'etapas': par('duas etapas')}


def rodar(lista, raiz, regras_leitura, regras, extras, pasta, processos=1, partes_bdmep=26, partes_automáticas=27):
    """P0 a P12. `extras`: srtm, coordenadas, guardada (e, quando houver, fichas, listas_chirps, camadas, covariaveis_estacao
    {variável: {nome: {estação: Serie}}}). [23/12/2026] Sem covariaveis_estacao, 'fonte_covariaveis' (leitor_covariaveis_d39.
    FonteEE, só leitura) as lê depois das dobras; 'pasta_listas_chirps' dá as listas global e extra, juntas. A camada e o clima de cada estação vêm do climas_d39 (arquivos fixados), e não de
    quem chama; as estações sem valor no próprio pixel saem em r['clima_fora_do_pixel'] e num CSV na pasta. [24/12/2026] Só entram dados de estação até a
    DATA_FINAL, já no controle de qualidade, e a data final do CHIRPS (PS-1) é a mesma."""
    os.makedirs(pasta, exist_ok=True)
    if regras.get('satélite') is not None:                          # [24/12/2026] a data final da PS-1, por fora do regras_producao_d39.py
        if regras['satélite'].get('fim', DATA_FINAL) != DATA_FINAL:
            raise ValueError(f"PS-1: a data final do CHIRPS nesta rodada é {DATA_FINAL} (veio {regras['satélite']['fim']})")
        regras = dict(regras, satélite=dict(regras['satélite'], fim=DATA_FINAL))

    def roda():
        with TE.etapa('leitura (P0)'):
            leitura = recorta(p0(lista, raiz, regras_leitura, regras, pasta, partes_bdmep, partes_automáticas), DATA_FINAL, extras.get('guardada'))
        _grava_sem_dado(leitura['sem_dado_pela_data_final'], extras.get('guardada'), pasta)
        completos, fora = CL.completar(leitura['cadastro'], extras, pasta)
        r = depois_da_leitura(leitura, completos, regras, pasta, processos)
        r['clima_fora_do_pixel'], r['sem_dado_pela_data_final'] = fora, leitura['sem_dado_pela_data_final']
        return r
    return roda() if extras.get('parcela') is None else _uma_parcela(extras['parcela'], roda)
