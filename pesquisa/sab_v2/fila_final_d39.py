"""[27/12/2026] A rodada final da fase 1 do D39 na fila do GitHub, em cinco etapas, porque o BR-DWGD de 65 anos e a grade diária dos 780 meses não cabem num
trabalho só:
  decide: junta a validação cruzada, decide os métodos, prevê a rede guardada e diz em que pixels o BR-DWGD é lido;
  anos:   um pedaço dos 65 anos do BR-DWGD nesses pixels; vários ao mesmo tempo, sem os dados das estações;
  quadro: roda o quadro até o tratamento individual (§5); deixa a grade só preparada;
  bloco:  um pedaço dos meses da grade, com os métodos e as trocas que a etapa do quadro deixou; vários ao mesmo tempo;
  fecha:  junta os meses, roda o quadro inteiro com a grade pronta e separa o que sai.
Cada trabalho, menos os dos anos, refaz a leitura e o controle de qualidade: as séries das estações não saem da máquina (nº 389, 480 e 489, item 5).

O que sai (nº 489, decisão do responsável, fixada antes de qualquer erro da validação cruzada):
  (1) abertos, só se o quadro final terminar: ABERTOS e os QUADRO_*, menos QUADRO_PIXELS e QUADRO_AVISOS; deste, uma cópia sem código de estação;
  (2) a linha feita de uma só estação ou de um só pixel sai só cifrada;
  (3) todo o resto, só cifrado com a senha do segredo SENHA_CAMADAS: QUADRO_PIXELS, QUADRO_AVISOS, LISTA_*, a decisão das camadas e dos métodos, a grade
      diária e as partes entre máquinas;
  (4) se parar antes do quadro final, sai tudo só cifrado, e o LOG não mostra código de estação nem contagem: ele só mostra as etapas e a hora; o texto
      inteiro vai no pacote cifrado.
Leituras declaradas (⚠, para a revisão):
  ⚠ linha com QUALQUER contagem de estações ou de pixels igual a 1 sai só cifrada, também as contagens parciais, mais do que a letra do item (2);
  ⚠ as causas do tratamento individual não são passadas: saem como "a anotar" (F-1);
  ⚠ CSV aberto que não esteja em CONTAGENS sai só cifrado, para um arquivo novo nunca sair aberto por engano;
  ⚠ numa parada, o LOG mostra o tipo do erro e o lugar do programa (arquivo, linha e função), nunca a mensagem dele;
  ⚠ deduzir um valor por subtração (Brasil menos as regiões) não é testado (declarado no nº 489).
O Earth Engine entra só para ler (nº 490): altitude e covariáveis dos pixels e BR-DWGD. Nenhum módulo da conta importa este arquivo.
Uso, pelo arquivo da fila: `confere PEDIDO`; `malhas PASTA`; `decide|anos|quadro|bloco|fecha PEDIDO RAIZ PASTA PROCESSOS CAMADAS BANCO P7 FINAL SAÍDA [k]`."""
import contextlib
import csv
import json
import multiprocessing
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import brdwgd_d39 as BR                                                                # noqa: E402
import fila_p7_d39 as F                                                                # noqa: E402
import final_d39 as FD                                                                 # noqa: E402
import grade_meses_d39 as GM                                                           # noqa: E402
import programa_fase1_d39 as PG                                                        # noqa: E402
import regras_producao_d39 as RG                                                       # noqa: E402
import rodada_fase1_d39 as RO                                                          # noqa: E402

CAMPOS_A_MAIS = ('cv_da_rodada', 'blocos', 'blocos_de_anos')
MALHAS = {'BR_Pais_2024.zip': 'e84c4d4ab199e646b5a180e0f5b7a991fe4c3d424dff8ae3dcf4495992c128d5',                  # FONTES.md §7
          'BR_UF_2024.zip': 'be61a1e11bf86b265098b5a0b02eb836237421ad73354b1f0892fb6be4598866'}
IBGE = 'https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/municipio_2024/Brasil/'
TENTATIVAS, ESPERA_S = 4, 120                                                          # do bloco, quando a leitura do Earth Engine cai
PACOTE_FINAL = 'final.tar.enc'                                                        # os outros: decide, anos, quadro e bloco .tar.enc
GRADE_GB = 48                                                                          # medido com valores inventados: 780 meses de 61 MB
LOG = 'LOG_COMPLETO.txt'
CURTAS = 'RODADA FINAL: séries curtas incompletas; ver o pacote cifrado'
NO_LOG = re.compile(r'^(\d\d:\d\d:\d\d (início: \D+[^:]*(: [\w ]+)?|(fim|interrompida): \D+.* \(\d+\.\d min\))|'
                    r'RODADA FINAL: (processo \d+: (pronto|tentativa \d+ caiu; de novo em \d+ s)|séries curtas incompletas; ver o pacote cifrado|\w+: (terminou|parou; o motivo está no pacote cifrado))|'
                    r'  File "[^"]*/pesquisa/sab_v2/[^"/]*\.py", line \d+, in \w+)$')
DO_QUADRO = ('P8 ', 'P9 ', 'P10 ', 'P11 ', 'P12 ')

# (1) e (2): {arquivo: as colunas que contam estações ou pixels}
_DO_QUADRO = ('unidades',)
CONTAGENS = {
    'CONTAGENS_P7.csv': (), 'GRADE_CONTAGENS.csv': ('valor',),
    'NORMAIS_CONTAGEM.csv': ('estações', 'com_normal', 'fora_NA-1', 'fora_MD-1', 'sem_dado_no_período'),
    'SERIES_CURTAS.csv': ('estações',),
    'QUADRO_FINAL.csv': _DO_QUADRO, 'QUADRO_CELULAS.csv': ('unidades', 'pixels_com_menos_de_365_dias'), 'QUADRO_ANTES_DO_TRATAMENTO.csv': _DO_QUADRO,
    'QUADRO_CONTRA_A_REFERENCIA.csv': _DO_QUADRO,
    'QUADRO_CONTAGENS.csv': ('pixels', 'ficam_no_BR-DWGD', 'avaliados', 'sem_verificação_própria', 'com_estação_e_menos_de_10_anos', 'sem_estação_em_célula_com_veto'),
    'QUADRO_TRATAMENTO.csv': ('pixels_na_escolha', 'pixels_da_grade_com_outro_método'), 'QUADRO_DEGRAU_ENTRE_METODOS.csv': ('pares_na_divisa',),
    'QUADRO_ESTACOES_DO_AUTOR.csv': ('estações_de_teste', 'usadas_pelo_autor'),
    'QUADRO_HOMOGENEIDADE.csv': ('estações', 'homogeneidade_não_concluída', 'estações_da_grade', 'da_grade_não_concluída'),
    'QUADRO_METRICAS_AUTOR.csv': ('estações',), 'QUADRO_DEGRAU_1990.csv': ('pixels',)}
AVISOS, SEM_CÓDIGO = 'QUADRO_AVISOS.csv', 'QUADRO_AVISOS_SEM_CODIGO.csv'


# ------------------------------------------------------------------------------------------------ o que sai
def _uma(x):
    try:
        return float(x) == 1.0
    except (TypeError, ValueError):
        return False


def _filtra(de, para, colunas):
    """Copia o CSV sem as linhas de uma só estação ou pixel; devolve quantas ficaram de fora. ValueError se faltar uma coluna de contagem."""
    with open(de, encoding='utf-8', newline='') as f:
        r = csv.DictReader(f)
        linhas, nomes = list(r), r.fieldnames or []
    falta = [c for c in colunas if c not in nomes]
    if falta:
        raise ValueError(f'{os.path.basename(de)}: sem a(s) coluna(s) de contagem {falta}')
    saem = [x for x in linhas if not any(_uma(x[c]) for c in colunas)]
    with open(para, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, nomes, lineterminator='\n')
        w.writeheader()
        w.writerows(saem)
    return len(linhas) - len(saem)


def avisos_sem_codigo(linhas, codigos):
    """As linhas do QUADRO_AVISOS que podem sair abertas: sem a de contagem ou valor 1, e com um aviso no lugar do valor que traga algum código de estação, mesmo
    que o código seja só um número (uma contagem igual a um código também é trocada)."""
    out = []
    for x in linhas:
        if x['assunto'] != 'aviso' and (_uma(x['contagem']) or _uma(x['valor'])):
            continue
        tem = set(re.split(r'[\s|,;:()]+', x['valor'])) & codigos
        out.append(dict(x, valor='códigos de estação: só na cópia cifrada' if tem else x['valor']))
    return out


def codigos_de_estacao(cadastro, extras):
    """Todo código que pode aparecer: o do cadastro final, o de todas as estações da admissão e o dos locais do sorteio, com e sem a rede na frente."""
    cods = {str(c['estação']) for c in cadastro} | {str(c['estação']) for c in extras['coordenadas']}
    cods |= {str(e) for g in extras['guardada']['guardados'] for e in g['estações']}
    return cods | {c.split('|', 1)[1] for c in cods if '|' in c}


def separa(pasta, abertos, codigos, menos=()):
    """Põe em `abertos` só o que os itens (1) e (2) deixam. Quem chama garante que o quadro final terminou; `menos`: os que desta vez
    ficam só no pacote cifrado. Devolve {arquivo: linhas que ficaram de fora}."""
    os.makedirs(abertos, exist_ok=True)
    fora = {}
    for nome, colunas in CONTAGENS.items():
        if nome not in menos and os.path.exists(os.path.join(pasta, nome)):
            fora[nome] = _filtra(os.path.join(pasta, nome), os.path.join(abertos, nome), colunas)
    with open(os.path.join(pasta, AVISOS), encoding='utf-8', newline='') as f:
        r = csv.DictReader(f)
        linhas, nomes = list(r), r.fieldnames
    saem = avisos_sem_codigo(linhas, codigos)
    fora[AVISOS] = len(linhas) - len(saem)
    with open(os.path.join(abertos, SEM_CÓDIGO), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, nomes, lineterminator='\n')
        w.writeheader()
        w.writerows(saem)
    return fora


def do_quadro(nome):
    """As partes que a etapa do quadro leva às outras: da decisão em diante, sem mês da grade. As séries (P0 a P6) e as camadas ficam na máquina."""
    return nome.startswith(DO_QUADRO) and not nome.startswith('P10 grade ')


def empacota(origens, destino, quais, com_a_grade=False):
    """As partes de `origens` com o nome aceito por `quais`, mais a marca dos dados, num só manifesto; com a grade, também os arquivos dos meses."""
    PG.junta_manifestos(destino, origens, so=lambda n: quais(n) or n == PG.MARCA_DOS_DADOS)
    if com_a_grade:
        for o in origens:
            if os.path.isdir(os.path.join(o, 'grade')):
                shutil.copytree(os.path.join(o, 'grade'), os.path.join(destino, 'grade'), dirs_exist_ok=True, copy_function=os.replace)


def decisoes(r):
    """O que foi decidido na rodada: as camadas e o método de cada variável. Vai no pacote cifrado (nº 439: só com o quadro final)."""
    t = r['quadros'].get('camadas') or {}
    return {'paradas': r['paradas'], 'camadas': t.get('decisão'), 'métodos': r['escolhidos'], 'satélite, quebra de 1981': r['quadros'].get('satélite, quebra de 1981')}


# ------------------------------------------------------------------------------------------------ as etapas
SÓ_LEITURA = 'os erros das séries curtas não saíram'                                     # CT-1: no programa, esta falha é só registrada, e o resto segue
QUADRO_PAROU = 'o quadro final parou: '
SEM_QUADRO = 'a grade diária não rodou: o método de cada pixel sai do quadro final'          # a que o programa junta à parada do quadro


def _paradas(r, esperada=None):
    ruins = [x for x in r['paradas'] if SÓ_LEITURA not in x and (esperada is None or not (esperada in x or SEM_QUADRO in x))]
    if ruins or (esperada is not None and not any(esperada in x for x in r['paradas'])):
        raise ValueError(f'a rodada final parou: {ruins or "sem a parada esperada"}')


def etapa_decide(rodar, extras, pasta, trazidas, nomes, antes=None):
    """Da validação cruzada até os pixels do BR-DWGD; nada dele é lido. Para se houver qualquer outra parada."""
    r = FD.rodar_final(rodar, dict(extras, quadro=dict(extras['quadro'], fonte=BR.SóOsAnos(preparar=True))), pasta, trazidas, nomes, antes)
    _paradas(r, BR.SÓ_PREPARADO)
    PG.carrega(pasta, BR.ENTRADA_DOS_ANOS)
    return r


def etapa_anos(de_antes, quais, nova_fonte, pasta, processos):
    """Os anos `quais` do BR-DWGD, com a entrada da etapa `decide`, em `processos` processos, cada um na sua pasta. Devolve as pastas."""
    e = PG.carrega(de_antes, BR.ENTRADA_DOS_ANOS)
    pedacos = GM.partes_dos_meses(quais, processos)
    pastas = [os.path.join(pasta, f'anos_{i}') for i in range(len(pedacos))]
    for p in pastas:
        os.makedirs(p, exist_ok=True)
    _em_processos(lambda i: BR.le_anos(e, pedacos[i], nova_fonte(), pastas[i], PG.parte, PG.chave), len(pedacos))
    return pastas


def etapa_quadro(rodar, extras, pasta, trazidas, nomes, antes):
    """O quadro até as trocas do §5, com o BR-DWGD já lido (`antes`(pasta) traz as partes); a grade fica só preparada. Para se houver qualquer outra parada."""
    r = FD.rodar_final(rodar, dict(extras, quadro=dict(extras['quadro'], fonte=BR.SóOsAnos()), grade=dict(extras['grade'], só_preparar=True)), pasta, trazidas, nomes, antes)
    _paradas(r, GM.SÓ_PREPARADA)
    PG.carrega(pasta, GM.ENTRADA_DOS_BLOCOS)
    return r


def _insiste(faz, k):
    """Roda faz(k). A leitura do Earth Engine que cai é tentada de novo; o ano ou o mês pronto não é refeito."""
    for t in range(1, TENTATIVAS + 1):
        try:
            faz(k)
            print(f'RODADA FINAL: processo {k}: pronto', flush=True)
            return
        except Exception as e:                                                         # noqa: BLE001
            traceback.print_exc()
            regra = isinstance(e, ValueError) and not isinstance(e, json.JSONDecodeError)            # regra ou dado: não adianta repetir
            if regra or t == TENTATIVAS:
                raise
            print(f'RODADA FINAL: processo {k}: tentativa {t} caiu; de novo em {ESPERA_S * t} s', flush=True)
            time.sleep(ESPERA_S * t)


def _em_processos(faz, n):
    """faz(0) … faz(n − 1), cada um num processo (fork: a memória de antes é a mesma). ValueError se algum falhar."""
    ps = [multiprocessing.get_context('fork').Process(target=_insiste, args=(faz, i)) for i in range(n)]
    for p in ps:
        p.start()
    for p in ps:
        p.join()
    if any(p.exitcode for p in ps):
        raise ValueError(f'processo(s) que falharam: {[i for i, p in enumerate(ps) if p.exitcode]} de {n}')


def meses_do_bloco(fase, e, entrada, cov, nova_fonte, pasta, meses, processos):
    """Roda os meses em `processos` processos, cada um na sua pasta (o manifesto não é escrito por dois). Devolve as pastas."""
    pedacos = GM.partes_dos_meses(meses, processos)
    pastas = [os.path.join(pasta, f'bloco_{i}') for i in range(len(pedacos))]
    for p in pastas:
        os.makedirs(p, exist_ok=True)
        PG.junta_manifestos(p, [pasta], so=lambda n: n.startswith('P10 ') and not n.startswith('P10 grade '))
    _em_processos(lambda i: GM.rodar(fase, e['escolhidos'], dict(entrada, meses=pedacos[i], chave_dos_meses=e['chave_dos_meses']), e['regras'], cov, nova_fonte(),
                                     pastas[i], PG.parte, PG.chave, e['chave_da_fase'], e['trocas']), len(pedacos))
    return pastas


def etapa_bloco(rodar, extras, pasta, do_quadro_, meses, nova_fonte, processos):
    """Refaz até as normais, confere que os dados são os da etapa do quadro e faz os meses. Devolve as pastas com os meses."""
    F.um_trabalho(rodar, extras, pasta, [], [])
    PG.junta_manifestos(pasta, [do_quadro_], so=lambda n: do_quadro(n) or n == PG.MARCA_DOS_DADOS)          # recusa a marca de outros dados
    linhas = RO._partes(pasta)
    e = PG.carrega(pasta, GM.ENTRADA_DOS_BLOCOS)
    k1 = [x['chave'] for x in linhas if x['parte'] == 'P1-P6'][-1]
    if len({x['chave'] for x in linhas if x['parte'] == PG.MARCA_DOS_DADOS}) != 1 or e['chave_da_fase'] != k1:
        raise ValueError('bloco da grade: a etapa do quadro foi feita com outro código ou outras entradas')
    fase = PG.carrega(pasta, 'P1-P6')
    cov = extras.get('covariaveis_estacao')
    if cov is None:
        lido = PG._covariaveis(fase, e['regras']['concorrentes'], e['regras'], extras['fonte_covariaveis'], pasta)
        if isinstance(lido, PG._Parada):
            raise ValueError(lido.motivo)
        cov = lido[0]
    return meses_do_bloco(fase, e, extras['grade'], cov, nova_fonte, pasta, meses, processos)


def etapa_fecha(rodar, extras, pasta, trazidas, nomes, antes, blocos):
    """`blocos`: função que dá, uma de cada vez, as pastas dos blocos abertos (quem chama apaga cada uma depois). O quadro inteiro, com os 780 meses."""
    def tudo(p):
        antes(p)
        for d in blocos():
            GM.junta_grade(p, [d])
    r = FD.rodar_final(rodar, dict(extras, quadro=dict(extras['quadro'], fonte=BR.SóOsAnos()), grade=dict(extras['grade'], só_juntar=True)), pasta, trazidas, nomes, tudo)
    # com o quadro e a grade prontos, essa parada do programa só vem das séries curtas refeitas com o método de cada pixel (CT-1, só leitura)
    curtas = bool(r['quadro_final'] and r['grade'])
    _paradas(dict(r, paradas=[x for x in r['paradas'] if not (curtas and x.startswith(QUADRO_PAROU))]))
    if not curtas:
        raise ValueError('a rodada final terminou sem o quadro ou sem a grade')
    return r


def curtas_incompletas(r):
    return any(SÓ_LEITURA in x or x.startswith(QUADRO_PAROU) for x in r['paradas'])


# ------------------------------------------------------------------------------------------------ pedido e cola
def confere_pedido(p):
    """ValueError no primeiro problema. O pedido é o da validação cruzada mais 'cv_da_rodada' (a rodada dela) 'blocos' (em quantos trabalhos vai a grade) e
    'blocos_de_anos' (em quantos vai o BR-DWGD)."""
    if set(p) != set(F.CAMPOS) | set(CAMPOS_A_MAIS):
        raise ValueError(f'pedido: falta(m) {sorted((set(F.CAMPOS) | set(CAMPOS_A_MAIS)) - set(p))} ou sobra(m) {sorted(set(p) - set(F.CAMPOS) - set(CAMPOS_A_MAIS))}')
    if not re.fullmatch(r'\d+', str(p['cv_da_rodada'] or '')):
        raise ValueError('pedido: cv_da_rodada é o número da rodada da validação cruzada')
    for c, mais in (('blocos', 60), ('blocos_de_anos', 65)):
        if not (isinstance(p[c], int) and 1 <= p[c] <= mais):
            raise ValueError(f'pedido: {c} é um número de 1 a {mais}')
    return F.confere_pedido({c: p[c] for c in F.CAMPOS})


def baixa_malhas(pasta, tentativas=3, espera=60):
    """As duas malhas do IBGE, do endereço do FONTES.md §7, com o SHA-256 conferido."""
    os.makedirs(pasta, exist_ok=True)
    for nome in MALHAS:
        for t in range(1, tentativas + 1):
            try:
                with urllib.request.urlopen(IBGE + nome, timeout=120) as r, open(os.path.join(pasta, nome), 'wb') as f:
                    shutil.copyfileobj(r, f)
                break
            except OSError:
                if t == tentativas:
                    raise
                time.sleep(espera * t)
    confere_malhas(pasta)


def confere_malhas(pasta):
    for nome, sha in MALHAS.items():
        cam = os.path.join(pasta, nome)
        if not os.path.exists(cam) or PG._sha(cam) != sha:
            raise ValueError(f'{nome}: falta ou o SHA-256 não é o do FONTES.md §7')


@contextlib.contextmanager
def _aberto(arquivo, tmp):
    d = tempfile.mkdtemp(dir=tmp)
    F.abre(arquivo, d)
    os.remove(arquivo)                                                 # para sobrar disco
    try:
        yield d
    finally:
        shutil.rmtree(d)


def _acha(pasta, nome):
    return [os.path.join(d, nome) for d, _s, ns in sorted(os.walk(pasta)) if nome in ns] if os.path.isdir(pasta) else []


def _nova_fonte():
    """O Earth Engine num processo novo, sem a conexão herdada do processo pai."""
    import ee
    ee.Reset()
    return RO._fonte_do_ee()


def _baixa_bloco(k, pasta):
    """O pacote de um bloco da grade, da própria rodada (gh, com o GH_TOKEN do passo): um de cada vez, porque os blocos juntos não cabem duas vezes no disco."""
    for t in range(1, TENTATIVAS + 1):
        d = tempfile.mkdtemp(dir=pasta)
        r = subprocess.run(['gh', 'run', 'download', os.environ['GITHUB_RUN_ID'], '-R', os.environ['GITHUB_REPOSITORY'], '-n', f'final-bloco-{k}', '-D', d])
        if r.returncode == 0 and os.path.exists(os.path.join(d, 'bloco.tar.enc')):
            return os.path.join(d, 'bloco.tar.enc')
        shutil.rmtree(d)
        if t < TENTATIVAS:
            time.sleep(ESPERA_S * t)
    raise ValueError(f'o bloco {k} da grade não foi baixado')


def _extras(p, repo, camadas, banco, malhas):
    with open(os.path.join(repo, p['marcas']['ficha']), encoding='utf-8') as f:
        marcas = dict(json.load(f), caminho=os.path.join(repo, p['marcas']['arquivo']))
    fonte = RO._fonte_do_ee()
    malha = {'malha': os.path.join(malhas, 'BR_Pais_2024.zip'),
             'malha_de_estados': {'arquivo': os.path.join(malhas, 'BR_UF_2024.zip'), 'sha256': MALHAS['BR_UF_2024.zip'], 'antes_da_primeira_ida': True}}   # nº 420
    return dict(RO.entradas_fixas(), camadas_prontas=True, arquivo_marcas_chirps=marcas, fonte_covariaveis=PG.BC.Banco(banco), fonte_pixels=fonte,
                arquivo_srtm={'caminho': os.path.join(repo, p['srtm']['arquivo']), 'sha256': p['srtm']['sha256']}, grade=malha, quadro={})


def _roda(etapa, p, repo, raiz, pasta, processos, camadas, banco, p7, final, saida, k=None):
    confere_pedido(p)
    F.confere_arquivos(p, repo)
    F._openssl()                                                       # a senha, antes das horas de leitura
    if etapa == 'anos':
        return _roda_anos(p, pasta, max(1, processos - 1), final, saida, k)
    malhas = os.path.join(raiz, 'malhas')
    confere_malhas(malhas)
    RO.confere_camadas(camadas)
    PG.BC.confere_banco(banco)
    os.makedirs(pasta, exist_ok=True)
    PG.junta_manifestos(pasta, [camadas])
    extras = _extras(p, repo, camadas, banco, malhas)
    leitura, regras = RG.regras_leitura(raiz), RO.regras_da_rodada()
    ondas = F.trabalhos(regras, F.confere_pedido({c: p[c] for c in F.CAMPOS}))

    def rodar(e, x):
        return PG.rodar(RO.lista(), raiz, leitura, regras, e, x, processos)
    os.makedirs(saida, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(pasta))) as tmp:
        def traz(p_, *etapas, so=do_quadro):
            """As partes das etapas de antes, um pacote de cada vez, com a marca dos dados conferida."""
            for e in etapas:
                arquivos = _acha(final, f'{e}.tar.enc')
                certo = p['blocos_de_anos'] if e == 'anos' else 1
                if len(arquivos) != certo:
                    raise ValueError(f'vieram {len(arquivos)} pacotes da etapa {e}; eram {certo}')
                for arq in arquivos:
                    with _aberto(arq, tmp) as d:
                        PG.junta_manifestos(p_, [d], so=lambda n: so(n) or n == PG.MARCA_DOS_DADOS)

        def leva(origens, quais, com_a_grade=False):
            empacota(origens, os.path.join(tmp, 'sai'), quais, com_a_grade)
        if etapa == 'bloco':
            quadro = os.path.join(tmp, 'quadro')
            traz(quadro, 'quadro', so=lambda n: n.startswith('P10 '))              # o BR-DWGD (P11) não é preciso aqui
            pastas = etapa_bloco(rodar, extras, pasta, quadro, GM.partes_dos_meses(GM.MESES, p['blocos'])[k], _nova_fonte, max(1, processos - 1))
            leva([pasta], lambda n: False)
            leva(pastas, lambda n: n.startswith('P10 grade '), com_a_grade=True)
            F.cifra(os.path.join(tmp, 'sai'), os.path.join(saida, 'bloco.tar.enc'))
            return
        trazidas = []
        for arq in _acha(p7, F.PACOTE):
            trazidas.append(os.path.join(tmp, f'p7_{len(trazidas)}'))
            F.abre(arq, trazidas[-1])
            os.remove(arq)
        nomes = FD.esperadas(ondas)

        def antes(*etapas):
            """Depois de a validação cruzada estar na pasta: apaga os pacotes abertos dela, para sobrar disco, e traz as etapas de antes."""
            def faz(x):
                for d in trazidas:
                    shutil.rmtree(d)
                traz(x, *etapas)
            return faz
        if etapa in ('decide', 'quadro'):
            if etapa == 'decide':
                etapa_decide(rodar, extras, pasta, trazidas, nomes, antes())
            else:
                etapa_quadro(rodar, extras, pasta, trazidas, nomes, antes('decide', 'anos'))
            leva([pasta], do_quadro)
            F.cifra(os.path.join(tmp, 'sai'), os.path.join(saida, f'{etapa}.tar.enc'))
            return
        livre = shutil.disk_usage(tmp).free / 1e9
        pede = GRADE_GB * (1 + 2 / p['blocos']) + 10                  # um bloco fica, por um momento, cifrado e aberto
        if livre < pede:                                              # antes das horas de quadro, e não no meio delas
            raise ValueError(f'disco livre de {livre:.0f} GB; o fecho pede {pede:.0f}')

        def blocos():
            for i in range(p['blocos']):
                with _aberto(_baixa_bloco(i, tmp), tmp) as d:
                    yield d
        r = etapa_fecha(rodar, extras, pasta, trazidas, nomes, antes('quadro'), blocos)
        with open(os.path.join(pasta, 'DECISOES.json'), 'w', encoding='utf-8') as f:
            json.dump(decisoes(r), f, ensure_ascii=False, indent=1, default=str)
        if curtas_incompletas(r):
            print(CURTAS, flush=True)
        separa(pasta, os.path.join(saida, 'abertos'), codigos_de_estacao(PG.carrega(pasta, 'P1-P6')['cadastro'], extras),
               ('SERIES_CURTAS.csv',) if curtas_incompletas(r) else ())


def _roda_anos(p, pasta, processos, final, saida, k):
    """Sem os dados das estações: só a entrada que a etapa `decide` deixou e o Earth Engine, só leitura."""
    fonte = lambda: BR.FonteBR(_nova_fonte().ee, RO.regras_da_rodada())                                    # noqa: E731
    os.makedirs(saida, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(pasta))) as tmp:
        with _aberto(_acha(final, 'decide.tar.enc')[0], tmp) as d:
            pastas = etapa_anos(d, GM.partes_dos_meses([a.year for a, _b in BR.anos()], p['blocos_de_anos'])[k], fonte, pasta, processos)
            empacota([d], os.path.join(tmp, 'sai'), lambda n: False)
        empacota(pastas, os.path.join(tmp, 'sai'), lambda n: n.startswith('P11 BR-DWGD '))
        F.cifra(os.path.join(tmp, 'sai'), os.path.join(saida, 'anos.tar.enc'))


def fecha_o_pacote(pasta, saida, log):
    """Os CSV e JSON da pasta (nenhuma parte nem série) e o LOG completo, cifrados. Vale também para a rodada que parou."""
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(saida))) as tmp:
        for n in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else ():
            if n.endswith(('.csv', '.json')):
                shutil.copyfile(os.path.join(pasta, n), os.path.join(tmp, n))
        shutil.copyfile(log, os.path.join(tmp, LOG))
        os.makedirs(saida, exist_ok=True)
        F.cifra(tmp, os.path.join(saida, PACOTE_FINAL))


def com_log_fechado(comando, log):
    """Roda o comando guardando tudo em `log`; na tela, só as linhas do NO_LOG e o tipo de um erro. Devolve o código de saída."""
    with open(log, 'w', encoding='utf-8') as f:
        # sem PYTHONUNBUFFERED, o print sai numa escrita só, e duas mensagens de processos diferentes não se colam numa linha
        p = subprocess.Popen(comando, env={k: v for k, v in os.environ.items() if k != 'PYTHONUNBUFFERED'}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
        for linha in p.stdout:
            f.write(linha)
            tipo = re.match(r'^([A-Za-z_.]*(Error|Exception|Interrupt|Exit))\b', linha)
            if NO_LOG.match(linha.rstrip('\n')):
                print(linha, end='', flush=True)
            elif tipo:
                print(f'{tipo.group(1)} (a mensagem está no pacote cifrado)', flush=True)
        return p.wait()


def principal(args):
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    if args[:1] == ['confere'] and len(args) == 2:                     # imprime as linhas que o arquivo da fila lê
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        confere_pedido(p)
        F.confere_arquivos(p, repo)
        print(f"camadas={p['camadas_da_rodada']}\nbanco={p['banco_da_rodada']}\ncv={p['cv_da_rodada']}")
        for c in ('blocos', 'blocos_de_anos'):
            print(f'{c}=' + json.dumps(list(range(p[c])), separators=(',', ':')))
        return 0
    if args[:1] == ['malhas'] and len(args) == 2:
        baixa_malhas(args[1])
        return 0
    dentro = args[:1] == ['dentro']
    args = args[1:] if dentro else args
    if args[:1] and args[0] in ('decide', 'anos', 'quadro', 'bloco', 'fecha') and len(args) == (11 if args[0] in ('anos', 'bloco') else 10):
        etapa, pedido, raiz, pasta, processos, camadas, banco, p7, final, saida = args[:10]
        if not dentro:
            log = os.path.join(os.path.dirname(os.path.abspath(pasta)), LOG)
            rc = com_log_fechado([sys.executable, '-B', os.path.abspath(__file__), 'dentro', *args], log)
            fecha_o_pacote(pasta, saida, log)
            print(f"RODADA FINAL: {etapa}: {'terminou' if rc == 0 else 'parou; o motivo está no pacote cifrado'}", flush=True)
            return rc
        with open(pedido, encoding='utf-8') as f:
            p = json.load(f)
        _roda(etapa, p, repo, raiz, pasta, int(processos), camadas, banco, p7, final, saida, *map(int, args[10:]))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(principal(sys.argv[1:]))
