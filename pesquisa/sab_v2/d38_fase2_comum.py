# D38, fase 2: módulo comum (13/12/2026). Protocolo: pesquisa/PROTOCOLO_D38_TRATAMENTOS.md.
# Autorização do responsável (13/12/2026): "Pode escrever, só código e teste sintético, o módulo comum da fase 2 do D38".
# Cumpre: emenda 4, item 10 (IC 95% por blocos de 2° com 2.000 sorteios e semente 20261211; Holm por família teste ×
# período × métrica sobre os estratos; valor e diferença com unidade e nome da variável do dicionário; com e sem as
# estações suspeitas do §3) e emenda 5, itens 1.3
# (estações do ano viram aviso), 1.5 (veto novo por estação do ano vira aviso), 7.1 (quantas unidades saíram e por quê)
# e 7.2 (Holm fixo em Brasil + 5 regiões + 5 climas = 11 estratos; estrato sem dado entra com p = 1 e aparece como
# "sem dado").
# NÃO lê dados reais, NÃO usa rede, fila nem Earth Engine e não grava arquivo de resultado (só o cache __pycache__ do
# Python, ignorado pelo git). Só funções que as etapas da fase 2
# (evapotranspiração real, precipitação, solo, escoamento) vão chamar. Nenhuma margem, métrica ou regra de veto muda: a
# classe de cada linha vem de d38.classificar (a do §1), sem alteração.
#     python3 pesquisa/sab_v2/d38_fase2_comum.py     (roda o teste sintético)
# Exige e registra o D1, D26 e D28; o cálculo é de cada etapa (D1 pelo D37 emenda 6, item 4; D26 e D28 pelos seus
# códigos). Pelo D26, item 3, degrau que não passa vai ao quadro de evidências (D35) para decidir com o responsável:
# aprovada() só diz se falta ou se há conferência reprovada a levar ao quadro; não é régua automática de aprovação.
import importlib.util
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('d38_base', os.path.join(AQUI, 'd38.py'))
D38 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(D38)                      # só carrega as funções do §1 (o d38.py não roda nada ao ser importado)

# ---------------------------------------------------------------- constantes fixadas (emenda 4, item 10; emenda 5, 7.2)
N_BOOT = 2000                                       # sorteios
SEMENTE = 20261211                                  # semente da fase 2
BLOCO_GRAUS = 2.0                                   # blocos de 2° × 2°
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']   # mapa de aridez do D35
# família do Holm: Brasil, 5 regiões e 5 climas (11 estratos), nesta ordem
ESTRATOS = [('Brasil', 'Brasil')] + [('região', r) for r in REGIOES] + [('clima', c) for c in CLIMAS]
N_FAMILIA = len(ESTRATOS)                           # 11
SEM_DADO = 'sem dado'


# ---------------------------------------------------------------- blocos, bootstrap e Holm
def _um_numero(nome, x):
    """Um valor de série como decimal. Só entram inteiro e decimal (np.integer e np.floating incluídos). Dão ValueError:
    booleano, texto, bytes, complexo, datetime64, timedelta64 (que é np.integer por herança), Decimal, Fraction, objeto,
    inteiro grande demais. Vazio (None) e valor mascarado viram NaN = 'sem número' (item 7.1); NaN e infinito passam como
    estão e quem conta é o ic_blocos."""
    if isinstance(x, np.ndarray) and x.ndim == 0:
        x = x[()]
    if x is np.ma.masked or x is None:
        return float('nan')
    if (isinstance(x, (bool, np.bool_, np.timedelta64, np.datetime64))
            or not isinstance(x, (int, float, np.integer, np.floating))):
        raise ValueError(f"'{nome}' precisa ter só números reais (inteiro ou decimal): sem booleano, texto, bytes, complexo, "
                         f"data, hora, Decimal, Fraction ou objeto (achei {x!r})")
    try:
        return float(x)
    except OverflowError:
        raise ValueError(f"'{nome}' tem número grande demais para decimal: {x!r}")


def _confere_dtype(nome, d, aceitos):
    """Confere o dtype do vetor ANTES de qualquer conversão para objeto (nessa conversão, datetime64 e timedelta64 em
    ns, ps, fs, as, Y, M ou sem unidade viram int comum e passariam). 'O' (objeto) sempre passa: cada elemento é conferido
    depois. Vale com ou sem máscara, porque o tipo do vetor não depende do que está escondido."""
    k = getattr(d, 'dtype', None)
    if k is not None and k.kind != 'O' and k.kind not in aceitos:
        raise ValueError(f"'{nome}' tem tipo {k} que não serve aqui: aceito só {'/'.join(sorted(aceitos))} "
                         '(booleano, texto, bytes, complexo, data e hora não valem em número)')


def _numeros(x, nome='a'):
    """Vetor de decimais com o tipo conferido elemento a elemento (mesma regra da _campo). Valor mascarado (np.ma, como o
    netCDF4 devolve) e vazio viram NaN, isto é, 'sem número' (item 7.1)."""
    if np.ma.isMaskedArray(x):
        m, d = np.ma.getmaskarray(x), np.ma.getdata(x)
    else:
        m, d = None, np.asarray(x) if not isinstance(x, (list, tuple)) else np.asarray(x, dtype=object)
    _confere_dtype(nome, d, 'iuf')
    if d.dtype.kind in 'iuf':                                  # caminho rápido: vetor numérico puro (sem booleano nem data)
        out = d.astype(float)
    else:
        obj = np.asarray(d, dtype=object)
        out = np.empty(obj.shape, float)
        for k, v in enumerate(obj.ravel()):
            out.flat[k] = float('nan') if (m is not None and m.flat[k]) else _um_numero(nome, v)
    if m is not None:
        out = np.where(m, np.nan, out)
    return out


def blocos_de(lat, lon, graus=BLOCO_GRAUS):
    """Bloco de graus × graus de cada unidade (emenda 4, item 10: 2° × 2°)."""
    lat, lon = np.asarray(lat, float), np.asarray(lon, float)
    return (np.floor(lat / graus) * 1000 + np.floor(lon / graus)).astype(int)


def mediana_ponderada(v, W):
    """Mediana de v com pesos inteiros W (sorteios × unidades)."""
    o = np.argsort(v)
    vs, Ws = v[o], W[:, o].astype(np.float64)
    c = np.cumsum(Ws, axis=1)
    tot = c[:, -1:]
    lo = (c >= tot / 2).argmax(axis=1)
    hi = (c > tot / 2).argmax(axis=1)
    return 0.5 * (vs[lo] + vs[hi])


def ic_blocos(a, b, blocos, semente=SEMENTE, n_boot=N_BOOT):
    """Mudança da mediana (b − a), IC 95% e p bicaudal do bootstrap por blocos (sorteia blocos inteiros; cada unidade
    pesa quantas vezes o bloco dela saiu). Devolve dict: atual, v2, mud, lo, hi, n, p, blocos e descartadas (pares sem
    número em a ou em b, que saem da conta e são contados, emenda 5, item 7.1). Sem nenhum par válido: n = 0 e os números
    vazios (NaN)."""
    a, b, bl = _numeros(a, 'a'), _numeros(b, 'b'), np.asarray(blocos)
    ok = np.isfinite(a) & np.isfinite(b)
    descartadas = int((~ok).sum())
    a, b, bl = a[ok], b[ok], bl[ok]
    if len(a) == 0:
        nan = float('nan')
        return dict(atual=nan, v2=nan, mud=nan, lo=nan, hi=nan, n=0, p=nan, blocos=0, descartadas=descartadas)
    rng = np.random.default_rng(semente)
    ub, inv = np.unique(bl, return_inverse=True)
    nb = len(ub)
    bs = []
    for i in range(0, n_boot, 250):
        k = min(250, n_boot - i)
        cont = np.zeros((k, nb), np.int32)
        sorteio = rng.integers(0, nb, (k, nb))
        np.add.at(cont, (np.repeat(np.arange(k), nb), sorteio.ravel()), 1)
        W = cont[:, inv]
        bs.append(mediana_ponderada(b, W) - mediana_ponderada(a, W))
    bs = np.concatenate(bs)
    p = min(1.0, 2 * (min((bs <= 0).sum(), (bs >= 0).sum()) + 1) / (n_boot + 1))
    return dict(atual=float(np.median(a)), v2=float(np.median(b)), mud=float(np.median(b) - np.median(a)),
                lo=float(np.quantile(bs, 0.025)), hi=float(np.quantile(bs, 0.975)), n=int(len(a)), p=p, blocos=nb,
                descartadas=descartadas)


def holm(p):
    """p ajustado por Holm (1979). Valor vazio (NaN) continua vazio; quem chama troca o 'sem dado' por p = 1 antes."""
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    if not len(ok):
        return out
    o = ok[np.argsort(p[ok])]
    m = len(o)
    adj = np.maximum.accumulate([(m - i) * p[j] for i, j in enumerate(o)])
    out[o] = np.minimum(adj, 1.0)
    return out


# ---------------------------------------------------------------- um teste × período × métrica nos 11 estratos
def _mascara(estrato, valor, regiao, clima, n):
    if estrato == 'Brasil':
        return np.ones(n, bool)
    return np.asarray(regiao if estrato == 'região' else clima) == valor


# Nomes do dicionário do SAB (registro/PADRAO_NOMES_SAB_V2.md) e testes que o d38.py não conhece pela primeira letra.
# (nome, regra de unidade): regra 'B' = a unidade do B no d38.py (M7reg é o escoamento total, como o B3; sem unidade em
# KGE, NSE e r); None = a do d38.py. A unidade do M7reg fica a confirmar quando a etapa do escoamento for escrita (ela
# pode passar unidade= explícita).
VARIAVEL_LOCAL = {'M7reg': ('escoamento total', 'B'),
                  'U': ('umidade volumétrica do solo 0–5 cm', None)}


# Lista fixa dos nomes aceitos (registro/PADRAO_NOMES_SAB_V2.md, tabela das 20 variáveis, em minúsculas, mais os nomes do
# d38.py para a evapotranspiração real e os testes que a comparam; 'umidade do solo 0–5 cm' do d38.py NÃO vale: o dicionário
# diz umidade volumétrica do solo). Nome fora daqui (ex.: 'chuva') dá erro.
NOMES_DICIONARIO = frozenset(
    ['precipitação', 'precipitação não escoada', 'escoamento superficial', 'escoamento subsuperficial', 'escoamento total',
     'temperatura máxima do ar', 'temperatura mínima do ar', 'amplitude térmica diária do ar', 'temperatura do solo',
     'temperatura da superfície', 'umidade relativa do ar', 'velocidade do vento', 'radiação solar global',
     'déficit de pressão de vapor do ar', 'evapotranspiração de referência', 'evapotranspiração real',
     'transpiração da vegetação', 'déficit de evapotranspiração', 'umidade volumétrica do solo 0–5 cm',
     'umidade volumétrica do solo 0–100 cm'] +
    [v for k, v in D38.VARIAVEL.items() if k != 'U'])

METRICAS_COM_UNIDADE = ('MAE', 'RMSE', 'ubRMSE', '|viés| (unidade)')


def nome_e_unidade(teste, metrica, variavel=None, unidade=None):
    """Nome da variável do dicionário do SAB e unidade do valor. Quem chama pode dar os dois; sem isso, vale o
    VARIAVEL_LOCAL e, depois, o do d38.py. Dá erro (regras 6 e 6b) se o nome não estiver na lista fixa NOMES_DICIONARIO (o código do
    teste não vale como nome, nem 'chuva') ou se MAE, RMSE, ubRMSE ou |viés| (unidade) ficarem sem unidade: nesse caso quem chama passa
    variavel= e unidade=. Métrica em % tem '%'; KGE, NSE, r e as demais não têm unidade, mesmo que se passe unidade=."""
    nome, regra = variavel, None
    for k in sorted(VARIAVEL_LOCAL, key=len, reverse=True):
        if teste.startswith(k):
            n0, regra = VARIAVEL_LOCAL[k]
            nome = nome or n0
            break
    nome = nome or D38.variavel(teste)
    if nome not in NOMES_DICIONARIO:
        raise ValueError(f"o nome '{nome}' do teste '{teste}' não está no dicionário do SAB (registro/PADRAO_NOMES_SAB_V2.md): "
                         f"passe variavel= com um nome da lista NOMES_DICIONARIO")
    if metrica.endswith('%'):
        un = '%'
    elif metrica in METRICAS_COM_UNIDADE:
        un = unidade or (D38.unidade(regra, metrica) if regra else D38.unidade(teste, metrica))
        if not un:
            raise ValueError(f"o teste '{teste}' ({metrica}) não tem unidade: passe unidade=")
    else:
        un = ''
    return nome, un


def _campo(nome, v, n, tipo, lista=None):
    """Única porta de entrada dos campos auxiliares (lat, lon, regiao, clima, suspeitas). Devolve ndarray limpo ou dá
    ValueError. Regras: uma posição por unidade (tamanho n); nenhum valor mascarado (np.ma, None, np.ma.masked), pois o
    dado escondido sob a máscara não vale; o tipo é conferido ELEMENTO A ELEMENTO (ndarray 0-d desembrulhado), nunca só pelo
    dtype do vetor. 'numero': só inteiro ou decimal finito (nem booleano, texto, complexo, NaN, infinito); 'texto': só
    texto, e dentro de 'lista' se dada; 'booleano': só True ou False (nem 0/1, NaN ou texto)."""
    if np.ma.isMaskedArray(v):
        if np.ma.getmaskarray(v).any():
            raise ValueError(f"'{nome}' tem valor mascarado: toda unidade precisa de valor")
        v = np.ma.getdata(v)
    _confere_dtype(nome, v, {'numero': 'iuf', 'texto': 'U', 'booleano': 'b'}[tipo])
    try:
        arr = np.asarray(v, dtype=object)
    except Exception as e:
        raise ValueError(f"'{nome}' não pôde ser lida como vetor: {e}")
    if arr.shape != (n,):
        raise ValueError(f"'{nome}' tem tamanho {arr.shape} e 'a' tem ({n},): todos precisam ter o mesmo tamanho (uma posição por unidade)")
    nums = []
    for x in arr:
        if isinstance(x, np.ndarray) and x.ndim == 0:
            x = x[()]
        if x is np.ma.masked or x is None:
            raise ValueError(f"'{nome}' tem valor mascarado ou vazio: toda unidade precisa de valor")
        e_bool = isinstance(x, (bool, np.bool_))
        if tipo == 'numero':
            f = _um_numero(nome, x)                             # mesma conferência de tipo de a e b
            if not np.isfinite(f):
                raise ValueError(f"'{nome}' precisa ser número real finito em todas as unidades: sem NaN, infinito, vazio "
                                 f"ou mascarado (achei {x!r})")
            nums.append(f)
        elif tipo == 'texto':
            if not isinstance(x, (str, np.str_)):
                raise ValueError(f"'{nome}' precisa ser texto em todas as unidades (achei {x!r})")
        elif tipo == 'booleano':
            if not e_bool:
                raise ValueError(f"'{nome}' precisa ser só True ou False em todas as unidades (achei {x!r})")
    if tipo == 'texto':
        fora = sorted({str(x) for x in arr} - set(lista or ()))
        if lista is not None and fora:
            raise ValueError(f"{nome} fora da lista fixada ({', '.join(lista)}): {', '.join(fora)}")
        return np.array([str(x) for x in arr])
    if tipo == 'booleano':
        return np.array([bool(x) for x in arr], bool)
    return np.array(nums, float)


def analisar(teste, periodo, metrica, a, b, lat, lon, regiao, clima, suspeitas=None, fonte='fase2', variavel=None,
             unidade=None):
    """Emenda 4, item 10 e emenda 5, item 7.2. a = valor da métrica por unidade com o tratamento atual; b = com o candidato
    (mesma ordem). Devolve {'todas': linhas, 'sem_suspeitas': linhas}: uma análise com todas as unidades e outra sem as
    estações suspeitas do §3 (suspeitas = máscara booleana; None = nenhuma suspeita, as duas saem iguais). Cada análise
    tem a sua família do Holm: sempre os 11 estratos; estrato sem dado entra com p = 1 e sai como 'sem dado'.
    Linha: dict no formato do d38.py (fonte, teste, periodo, estrato, valor, n, metrica, atual, v2, mud, lo, hi, ph) mais
    'blocos', 'p' (bootstrap), 'descartadas' (pares sem número que saíram do estrato, item 7.1), 'suspeitas_fora' (estações suspeitas do §3 que saíram
    da análise 'sem_suspeitas', por estrato; 0 na análise 'todas'), 'analise', 'variavel' e 'unid'
    (nome do dicionário e unidade), 'classe' (d38.classificar, sem mudança) e 'situacao' ('sem dado' ou a classe)."""
    nome, un = nome_e_unidade(teste, metrica, variavel, unidade)
    a, b = _numeros(a, 'a'), _numeros(b, 'b')
    if a.ndim != 1:
        raise ValueError(f"'a' tem tamanho {a.shape}: precisa ser um vetor, uma posição por unidade")
    n = len(a)
    if a.ndim != 1 or b.shape != (n,):
        raise ValueError(f"'b' tem tamanho {b.shape} e 'a' tem {a.shape}: todos precisam ter o mesmo tamanho (uma posição por unidade)")
    lat = _campo('lat', lat, n, 'numero')
    lon = _campo('lon', lon, n, 'numero')
    regiao = _campo('regiao', regiao, n, 'texto', REGIOES)
    clima = _campo('clima', clima, n, 'texto', CLIMAS)
    bl = blocos_de(lat, lon)
    susp = np.zeros(n, bool) if suspeitas is None else _campo('suspeitas', suspeitas, n, 'booleano')
    saida = {}
    for rotulo, uso in (('todas', np.ones(n, bool)), ('sem_suspeitas', ~susp)):
        L = []
        for estrato, valor in ESTRATOS:
            em = _mascara(estrato, valor, regiao, clima, n)
            m = uso & em
            r = ic_blocos(a[m], b[m], bl[m])
            fora = int((susp & em).sum()) if rotulo == 'sem_suspeitas' else 0      # suspeitas do §3 que saíram (item 7.1)
            L.append(dict(fonte=fonte, teste=teste, periodo=periodo, estrato=estrato, valor=valor, metrica=metrica,
                          variavel=nome, unid=un, analise=rotulo, suspeitas_fora=fora, **r))
        p = np.array([x['p'] if x['n'] > 0 else 1.0 for x in L])          # estrato sem dado entra com p = 1 (7.2)
        ph = holm(p)
        for x, v in zip(L, ph):
            x['ph'] = float(v)
            if x['n'] == 0:
                x['classe'] = x['situacao'] = SEM_DADO
            else:
                x['classe'] = D38.classificar(metrica, x['atual'], x['mud'], x['lo'], x['hi'], x['n'], p_holm=x['ph'])
                x['situacao'] = x['classe']
        saida[rotulo] = L
    return saida


def vetos(linhas):
    """Estratos vetados (região ou clima) e métricas vetadas no Brasil de uma análise."""
    return sorted(f"{x['valor']} ({x['metrica']})" for x in linhas if x['classe'] == 'veto')


# ---------------------------------------------------------------- estações do ano como aviso (emenda 5, itens 1.3 e 1.5)
def avisos_estacoes(anual, estacoes):
    """Item 1.3: a estação do ano não abre tratamento por si; o veto de cada uma vira aviso no caso anual do mesmo teste e
    período. anual: linhas do caso anual; estacoes: {'DJF': linhas ou None, 'MAM': ..., 'JJA': ..., 'SON': ...}; None ou lista
    vazia = estação sem nenhuma linha → 'sem dado' (não some). Item 1.5: o veto que NÃO aparece no caso anual é 'veto novo'.
    Devolve lista de textos (só aviso; nunca muda a decisão do caso anual)."""
    base = set(vetos(anual))
    av = []
    for est, L in estacoes.items():
        if not L or all(x['classe'] == SEM_DADO for x in L):
            av.append(f'{est}: {SEM_DADO}')
            continue
        v = vetos(L)
        if v:
            novos = [x for x in v if x not in base]
            av.append(f"{est}: veto em {', '.join(v)}" + (f'; veto novo (não há no caso anual): {", ".join(novos)}' if novos else ''))
    return av


# ---------------------------------------------------------------- o que saiu e por quê (emenda 5, item 7.1)
MOTIVOS_7_1 = ('meses com M0 = 0', 'bacias com menos de 36 meses', 'estações com menos de 365 pares',
               'anos com P − Q ≤ 0', 'meses sem imagem', 'estratos com n = 0')


class Saidas:
    """Livro das unidades que saíram de cada tabela e o motivo. Toda tabela da fase 2 imprime tabela_md()."""

    def __init__(self, entrou):
        self.entrou = self._inteiro(entrou)
        if self.entrou < 0:
            raise ValueError(f'entrou = {self.entrou} é negativo')
        self.motivos = []                           # (motivo, quantas)
        self.ficam = np.ones(self.entrou, bool)     # quem ainda está; cada unidade sai uma vez só

    @staticmethod
    def _inteiro(q):
        if isinstance(q, (bool, np.bool_)) or not isinstance(q, (int, np.integer)):
            raise ValueError(f'a contagem precisa ser um número inteiro, veio {q!r}')
        return int(q)

    def retirar(self, motivo, mascara_sai):
        """Registra e devolve a máscara das que ficam. mascara_sai (tamanho de 'entrou'): True = sai por esse motivo; só
        conta as que ainda estavam (as já retiradas por outro motivo não contam de novo)."""
        m = np.asarray(mascara_sai, bool)
        if m.shape != (self.entrou,):
            raise ValueError(f'a máscara precisa ter {self.entrou} posições')
        c = int((m & self.ficam).sum())
        if c > self.restam():
            raise ValueError(f'{c} unidades a retirar, mas só restam {self.restam()} depois das contagens já registradas '
                             f'(unidades contadas por registrar e por retirar não podem se sobrepor)')
        self.motivos.append((motivo, c))
        self.ficam &= ~m
        return self.ficam.copy()

    def registrar(self, motivo, quantas):
        """Para o que só se conhece a contagem (sem máscara): quem chama garante que são unidades que ainda estavam."""
        q = self._inteiro(quantas)
        if q < 0 or q > self.restam():
            raise ValueError(f'contagem {q} inválida: restam {self.restam()} unidades')
        self.motivos.append((motivo, q))

    def restam(self):
        return self.entrou - sum(q for _, q in self.motivos)

    def tabela_md(self):
        L = ['| Motivo da saída | Unidades que saíram |', '|---|---|']
        L += [f'| {str(m).replace(chr(124), chr(92) + chr(124))} | {q} |' for m, q in self.motivos]
        L += [f'| **Entraram** | {self.entrou} |', f'| **Ficaram na conta** | {self.restam()} |',
              f'| **Ficaram na máscara** | {int(self.ficam.sum())} |']
        if self.restam() != int(self.ficam.sum()):
            L += ['', f'**Aviso:** a conta ({self.restam()}) e a máscara ({int(self.ficam.sum())}) discordam: parte das saídas '
                      'entrou só pela contagem (registrar), sem máscara. Quem analisa pela máscara usa mais unidades que a conta.']
        return '\n'.join(L)


# ---------------------------------------------------------------- conferências D1, D26 e D28 (emenda 4, item 10)
CONFERENCIAS = ('D1 regras físicas e balanço', 'D26 degraus nas divisas entre regiões', 'D28 degraus no tempo')


class Conferencias:
    """D1 vale sempre; D26 e D28 valem em tudo o que muda a grade (muda_grade=True). O módulo não as calcula: cada etapa
    registra o resultado. Enquanto alguma exigida estiver pendente ou reprovada, aprovada() é False."""

    def __init__(self, muda_grade):
        self.muda_grade = bool(muda_grade)
        self.res = {c: None for c in CONFERENCIAS}
        if not self.muda_grade:
            self.res[CONFERENCIAS[1]] = self.res[CONFERENCIAS[2]] = 'não se aplica (não muda a grade)'

    def registrar(self, nome, passou, detalhe=''):
        if nome not in CONFERENCIAS:
            raise KeyError(nome)
        self.res[nome] = (bool(passou), detalhe)

    def situacao(self, nome):
        r = self.res[nome]
        if r is None:
            return 'pendente'
        if isinstance(r, str):
            return r
        return ('ok' if r[0] else 'reprovada') + (f': {r[1]}' if r[1] else '')

    def aprovada(self):
        return all(isinstance(r, str) or (r is not None and r[0]) for r in self.res.values())

    def tabela_md(self):
        return '\n'.join(['| Conferência | Situação |', '|---|---|'] + [f'| {c} | {self.situacao(c).replace(chr(124), chr(92) + chr(124))} |' for c in CONFERENCIAS])


# ---------------------------------------------------------------- tabela com valor e diferença (regra 6b)
def tabela_md(linhas, saidas):
    """Cada linha mostra o nome da variável do dicionário, o valor (atual → candidato) junto com a diferença e o IC, com a
    unidade; '%' vira 'pontos' na diferença. Estrato sem dado aparece escrito, nunca some. Depois da tabela sai sempre a
    linha de saídas da emenda 5, item 7.1: os pares sem número descartados por estrato e o livro 'saidas' (obrigatório)."""
    if not isinstance(saidas, Saidas):
        raise TypeError('a tabela da fase 2 precisa do livro de saídas (emenda 5, item 7.1)')
    c = lambda t: str(t).replace('|', '\\|')                 # o "|" de |viés| não pode abrir célula nova
    L = ['| Variável | Estrato | Valor | n (blocos de 2°) | Sem número (saíram) | Suspeitas do §3 (saíram) | Métrica | Atual | Candidato | '
         'Diferença (IC 95% por blocos) | p (Holm) | Situação |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for x in linhas:
        if 'unid' not in x:
            raise ValueError('linha sem unid: use as linhas do analisar (o vazio de KGE, NSE e r também é definido)')
        if x['n'] == 0:
            L.append(f"| {c(x['variavel'])} | {c(x['estrato'])} | {c(x['valor'])} | 0 | {x['descartadas']} | {x['suspeitas_fora']} | {c(x['metrica'])} | — | — | — | "
                     f"1.000 | {SEM_DADO} |")
            continue
        u = x['unid']
        f = lambda v: D38.com_unidade(v, u)
        d = lambda v: D38.com_unidade(v, u, sinal=True, dif=True)
        L.append(f"| {c(x['variavel'])} | {c(x['estrato'])} | {c(x['valor'])} | {x['n']} ({x['blocos']}) | {x['descartadas']} | {x['suspeitas_fora']} | "
                 f"{c(x['metrica'])} | {c(f(x['atual']))} | {c(f(x['v2']))} | "
                 f"{c(d(x['mud']))} ({c(d(x['lo']))} a {c(d(x['hi']))}) | {x['ph']:.3f} | {c(x['situacao'])} |")
    L += ['', 'Saídas (emenda 5, item 7.1): ' + '; '.join(f"{x['valor']} {x['descartadas']}" for x in linhas) +
          ' pares sem número no atual ou no candidato (saem da conta de cada estrato).']
    if any(x.get('analise') == 'sem_suspeitas' for x in linhas):
        L.append('Estações suspeitas do §3 fora desta análise, por estrato: ' +
                 '; '.join(f"{x['valor']} {x['suspeitas_fora']}" for x in linhas) + '.')
    L += ['', saidas.tabela_md()]
    return '\n'.join(L)


# ================================================================ teste sintético (sem dados reais, sem rede, sem arquivo)
def _unidades(rng, n=1100):
    lat = rng.uniform(-33, 5, n)
    lon = rng.uniform(-74, -34, n)
    regiao = np.array(REGIOES)[np.arange(n) % 5]
    clima = np.array(CLIMAS)[(np.arange(n) // 5) % 5]
    return lat, lon, regiao, clima


def sintetico():
    rng = np.random.default_rng(1)
    lat, lon, regiao, clima = _unidades(rng)
    n = len(lat)

    # 1. blocos de 2°: mesma célula de 2° = mesmo bloco, célula vizinha = outro
    bl = blocos_de([-10.1, -10.9, -12.1], [-50.1, -50.9, -50.1])
    assert bl[0] == bl[1] and bl[0] != bl[2], bl
    assert N_BOOT == 2000 and SEMENTE == 20261211 and BLOCO_GRAUS == 2.0 and N_FAMILIA == 11

    # 2. Holm: exemplo de livro e família de 11 com estrato sem dado (p = 1)
    assert np.allclose(holm([0.01, 0.04, 0.03]), [0.03, 0.06, 0.06]), holm([0.01, 0.04, 0.03])
    p11 = np.array([0.001] + [1.0] * 10)
    assert abs(holm(p11)[0] - 0.011) < 1e-12 and holm(p11)[1] == 1.0

    # 3. bootstrap: mesma semente = mesmo número; efeito claro tem IC fora do zero; efeito nulo inclui o zero
    a = rng.normal(5, 1, n)
    b_igual = a + rng.normal(0, 0.05, n)
    b_pior = a + 10
    bl_all = blocos_de(lat, lon)
    r1 = ic_blocos(a, b_pior, bl_all)
    r2 = ic_blocos(a, b_pior, bl_all)
    assert r1 == r2 and r1['n'] == n and abs(r1['mud'] - 10) < 1e-9 and r1['lo'] > 9 and r1['blocos'] > 100, r1
    r0 = ic_blocos(a, b_igual, bl_all)
    assert r0['lo'] < 0 < r0['hi'] or abs(r0['mud']) < 0.05, r0
    assert ic_blocos([], [], [])['n'] == 0 and ic_blocos([np.nan], [1.0], [0])['n'] == 0

    # 4. análise nos 11 estratos: piora clara em tudo → veto no Brasil e em todos os estratos; n e Holm dentro da família
    out = analisar('P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, regiao, clima)
    L = out['todas']
    assert len(L) == 11 and [x['valor'] for x in L][0] == 'Brasil' and L[0]['n'] == n
    assert all(x['classe'] == 'veto' for x in L), [x['classe'] for x in L]
    assert all(x['ph'] < 0.05 and x['ph'] >= x['p'] for x in L)
    assert out['sem_suspeitas'][0]['n'] == n                 # sem suspeitas informadas: as duas análises saem iguais

    # 5. com e sem as estações suspeitas (§3): a análise "sem" tem menos unidades
    susp = np.zeros(n, bool)
    susp[:100] = True
    out2 = analisar('P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, regiao, clima, suspeitas=susp)
    assert out2['todas'][0]['n'] == n and out2['sem_suspeitas'][0]['n'] == n - 100
    assert out2['sem_suspeitas'][0]['suspeitas_fora'] == 100 and out2['todas'][0]['suspeitas_fora'] == 0
    assert sum(x['suspeitas_fora'] for x in out2['sem_suspeitas'] if x['estrato'] == 'região') == 100
    ts = tabela_md(out2['sem_suspeitas'], Saidas(n))
    assert 'Suspeitas do §3 (saíram)' in ts and 'Brasil 100' in ts.split('Estações suspeitas do §3 fora')[1], ts
    assert 'Estações suspeitas do §3 fora' not in tabela_md(out2['todas'], Saidas(n))

    # 6. estrato sem dado: entra com p = 1, aparece escrito como "sem dado" e conta na família de 11
    reg2 = regiao.copy()
    reg2[reg2 == 'Norte'] = 'Sul'                            # ninguém no Norte
    out3 = analisar('P2A sintético', '2026 · DJF', '|viés| %', a, b_pior, lat, lon, reg2, clima)['todas']
    norte = next(x for x in out3 if x['valor'] == 'Norte')
    assert norte['n'] == 0 and norte['situacao'] == SEM_DADO and norte['ph'] == 1.0 and len(out3) == 11, norte
    assert 'sem dado' in tabela_md(out3, Saidas(n)).split('| Norte |')[1].split('\n')[0]
    # a família de 11 não encolhe: o menor p ajustado é 11 × o menor p (o Norte vazio ocupa a vaga com p = 1)
    com = [x for x in out3 if x['n'] > 0]
    pmin = min(x['p'] for x in com)
    assert pmin < 0.01 and abs(min(x['ph'] for x in com) - N_FAMILIA * pmin) < 1e-12, (pmin, [x['ph'] for x in com])
    assert all(x['ph'] <= 1.0 for x in out3)

    # 7. estrato pequeno (< 10 unidades) → classe 'pequeno' (emenda 3), nunca veto
    reg3 = regiao.copy()
    reg3[:] = 'Sul'
    reg3[:5] = 'Norte'
    out4 = analisar('P2 sintético', '1981–2000', '|viés| %', a, b_pior, lat, lon, reg3, clima)['todas']
    assert next(x for x in out4 if x['valor'] == 'Norte')['classe'] == 'pequeno'

    # 8. estações do ano como aviso (1.3) e veto novo (1.5)
    anual = analisar('P2', '2001–2025', '|viés| %', a, b_igual, lat, lon, regiao, clima)['todas']
    assert not vetos(anual)
    est = {'DJF': out['todas'], 'MAM': analisar('P2', '2001–2025 · MAM', '|viés| %', a, b_igual, lat, lon, regiao, clima)['todas'],
           'JJA': None, 'SON': []}
    av = avisos_estacoes(anual, est)
    assert any(x.startswith('DJF: veto em') and 'veto novo' in x for x in av), av        # veto na estação, não no anual
    assert not any(x.startswith('MAM') for x in av), av                                  # sem veto: nada a avisar
    assert 'JJA: sem dado' in av and 'SON: sem dado' in av, av                            # estação sem linha não some
    av2 = avisos_estacoes(out['todas'], {'DJF': out['todas']})
    assert av2 and 'veto novo' not in av2[0], av2                                        # veto que já existe no anual não é novo

    # 9. o que saiu e por quê (7.1)
    s = Saidas(100)
    ficam = s.retirar('estações com menos de 365 pares', np.arange(100) < 7)
    s.registrar('estratos com n = 0', 0)
    assert ficam.sum() == 93 and s.restam() == 93
    s2 = Saidas(100)                                         # a mesma unidade em dois motivos conta uma vez só
    s2.retirar('meses sem imagem', np.arange(100) < 10)
    s2.retirar('bacias com menos de 36 meses', np.arange(100) < 20)
    assert s2.restam() == 80 and s2.motivos[1][1] == 10, (s2.restam(), s2.motivos)
    try:
        s2.retirar('meses sem imagem', np.arange(50) < 5)
        raise AssertionError('máscara de tamanho errado deveria falhar')
    except ValueError:
        pass
    md = s.tabela_md()
    assert '| estações com menos de 365 pares | 7 |' in md and '| **Ficaram na conta** | 93 |' in md and '| estratos com n = 0 | 0 |' in md, md
    assert MOTIVOS_7_1[0] == 'meses com M0 = 0' and len(MOTIVOS_7_1) == 6

    # 10. conferências D1, D26 e D28: pendente barra; reprovada barra; D26/D28 não se aplicam sem mudar a grade
    c = Conferencias(muda_grade=True)
    assert not c.aprovada() and c.situacao(CONFERENCIAS[0]) == 'pendente'
    for nome in CONFERENCIAS:
        c.registrar(nome, True)
    assert c.aprovada()
    c.registrar(CONFERENCIAS[2], False, 'salto de 26% na virada do mês')
    assert not c.aprovada() and 'reprovada' in c.situacao(CONFERENCIAS[2])
    c2 = Conferencias(muda_grade=False)
    assert not c2.aprovada()                                 # D1 ainda pendente
    c2.registrar(CONFERENCIAS[0], True)
    assert c2.aprovada() and 'não se aplica' in c2.situacao(CONFERENCIAS[1])
    try:
        c.registrar('outra', True)
        raise AssertionError('nome inválido deveria falhar')
    except KeyError:
        pass

    # 11. valor e diferença juntos, com unidade ('%' vira 'pontos' na diferença)
    t = tabela_md(out['todas'][:1], s)
    assert '10.000 pontos' in t or '+10.000 pontos' in t, t
    assert '%' in t.split('\n')[2], t

    # 12. nome da variável do dicionário e unidade do escoamento (M7reg) na tabela; item 7.1 sempre impresso
    ao = rng.normal(30, 5, n)
    outm = analisar('M7reg', '2019–2025', 'MAE', ao, ao + 3, lat, lon, regiao, clima)['todas']
    tm = tabela_md(outm[:1], s)
    assert outm[0]['variavel'] == 'escoamento total' and 'escoamento total' in tm.split('\n')[2] and 'mm/mês' in tm, tm
    assert 'Saídas (emenda 5, item 7.1)' in tm and '| **Ficaram na conta** |' in tm
    # unidade só onde existe: MAE em mm/mês; KGE, NSE e r sem unidade (regra do B do d38.py)
    for met, esperado in (('MAE', 'mm/mês'), ('RMSE', 'mm/mês'), ('KGE', ''), ('NSE', ''), ('r', '')):
        assert nome_e_unidade('M7reg', met)[1] == esperado, (met, nome_e_unidade('M7reg', met))
    ok = analisar('M7reg', '2019–2025', 'KGE', ao / 50, ao / 50 + 0.1, lat, lon, regiao, clima)['todas'][0]
    assert ok['unid'] == '' and 'mm/mês' not in tabela_md([ok], s), tabela_md([ok], s)
    # nome do dicionário da umidade do solo (não o do d38.py) e unidade do d38.py
    assert nome_e_unidade('U0bc', 'MAE') == ('umidade volumétrica do solo 0–5 cm', 'm³/m³'), nome_e_unidade('U0bc', 'MAE')
    assert D38.variavel('U0bc') != nome_e_unidade('U0bc', 'MAE')[0]
    assert analisar('M7reg', '2019–2025', 'MAE', ao, ao + 3, lat, lon, regiao, clima, variavel='escoamento total',
                    unidade='mm/dia')['todas'][0]['unid'] == 'mm/dia'
    try:
        tabela_md(outm[:1], None)
        raise AssertionError('tabela sem o livro de saídas deveria falhar')
    except TypeError:
        pass

    # 13. pares sem número são contados e aparecem (item 7.1), nunca somem calados
    ac, bc = a.copy(), b_pior.copy()
    ac[:50] = np.nan
    bc[50:60] = np.nan
    outn = analisar('P2 sintético', '2001–2025', '|viés| %', ac, bc, lat, lon, regiao, clima)['todas']
    assert outn[0]['descartadas'] == 60 and outn[0]['n'] == n - 60, outn[0]
    assert sum(x['descartadas'] for x in outn if x['estrato'] == 'região') == 60
    assert 'Brasil 60' in tabela_md(outn, Saidas(n))
    # 14. erros: nome e unidade (A), lista de regiões e climas (B), tamanhos (C), contagem do livro (D), KGE sem unidade (1)
    def erra(f, *args, **kw):
        try:
            f(*args, **kw)
        except ValueError:
            return True
        return False
    assert erra(analisar, 'C1', '2001–2025', 'MAE', a, a, lat, lon, regiao, clima, unidade='mm/dia')   # sem nome do dicionário
    assert erra(analisar, 'M2g', '2019–2025', 'KGE', a, a, lat, lon, regiao, clima)
    assert erra(analisar, 'C1', '2001–2025', 'MAE', a, a, lat, lon, regiao, clima, variavel='precipitação')   # sem unidade no MAE
    for met in METRICAS_COM_UNIDADE:
        assert erra(nome_e_unidade, 'M2g', met, variavel='escoamento total')
    c1 = analisar('C1', '2001–2025', 'MAE', a, a + 1, lat, lon, regiao, clima, variavel='precipitação', unidade='mm/dia')['todas'][0]
    assert c1['variavel'] == 'precipitação' and c1['unid'] == 'mm/dia'
    assert nome_e_unidade('M2g', 'KGE', variavel='escoamento total') == ('escoamento total', '')
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, np.where(regiao == 'Sul', 'Centro Oeste', regiao), clima)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, regiao, np.where(clima == 'úmido', 'umido', clima))
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, regiao, clima, suspeitas=[True])
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior[:-1], lat, lon, regiao, clima)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat[:-1], lon, regiao, clima)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon[:-1], regiao, clima)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, regiao[:-1], clima)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, lon, regiao, clima[:-1])
    sd = Saidas(10)
    sd.registrar('meses sem imagem', 4)
    assert erra(sd.registrar, 'bacias com menos de 36 meses', 7) and erra(sd.registrar, 'bacias com menos de 36 meses', -1)
    sd.registrar('bacias com menos de 36 meses', 6)
    assert sd.restam() == 0 and len(sd.motivos) == 2
    kg = analisar('M7reg', '2019–2025', 'KGE', ao / 50, ao / 50 + 0.1, lat, lon, regiao, clima, unidade='mm/mês')['todas']
    assert kg[0]['unid'] == '' and 'mm/mês' not in tabela_md(kg, s)
    linha = dict(kg[0]); linha.pop('unid')
    assert erra(tabela_md, [linha], s)                      # linha sem unid dá erro (1)
    try:
        tabela_md(kg, s, 'mm/mês')
        raise AssertionError('a tabela não tem mais o parâmetro unidade')
    except TypeError:
        pass
    # (A) lista fixa: 'chuva' e nome antigo da umidade do solo dão erro; nomes do dicionário passam
    assert erra(nome_e_unidade, 'C1', 'MAE', variavel='chuva', unidade='mm/dia')
    assert erra(nome_e_unidade, 'C1', 'KGE', variavel='umidade do solo 0–5 cm')
    assert nome_e_unidade('C1', 'KGE', variavel='precipitação') == ('precipitação', '')
    for k, v in D38.VARIAVEL.items():
        assert k == 'U' or v in NOMES_DICIONARIO, (k, v)
    # (7.1) registrar e retirar contam no mesmo livro; nunca 'Ficaram' negativo; contagem só inteira
    s71 = Saidas(10)
    s71.registrar('meses sem imagem', 8)
    assert erra(s71.retirar, 'bacias com menos de 36 meses', np.arange(10) < 5) and s71.restam() == 2
    s71.retirar('bacias com menos de 36 meses', np.arange(10) < 2)
    assert s71.restam() == 0 and '| **Ficaram na conta** | 0 |' in s71.tabela_md()
    for ruim in (2.7, 2.0, True, '3', None):
        assert erra(Saidas(10).registrar, 'meses sem imagem', ruim), ruim
    assert Saidas(10).registrar('meses sem imagem', np.int64(3)) is None
    # 15. (1) o "|" de |viés| escapado: 12 células por linha; (2) conta e máscara; (3) entrou inteiro ≥ 0; (4) lat e lon com número
    import re
    for met in ('|viés| %', '|viés| (unidade)'):
        o15 = analisar('P2 sintético', '2001–2025', met, a, b_pior, lat, lon, regiao, clima, unidade='mm/dia')['todas']
        o15[5] = dict(o15[5], n=0)                           # uma linha 'sem dado' também
        for ln in tabela_md(o15, Saidas(n)).split('\n')[:2 + 11]:
            assert len(re.split(r'(?<!\\)\|', ln.strip())) - 2 == 12, ln
    s2c = Saidas(100)
    s2c.registrar('meses sem imagem', 10)
    s2c.retirar('bacias com menos de 36 meses', np.arange(100) < 5)
    t2c = s2c.tabela_md()
    assert '| **Ficaram na conta** | 85 |' in t2c and '| **Ficaram na máscara** | 95 |' in t2c and 'Aviso' in t2c, t2c
    assert 'Aviso' not in s.tabela_md()                      # sem sobreposição de critérios: sem aviso
    for ruim in (10.7, True, '5', -1, None):
        assert erra(Saidas, ruim), ruim
    assert Saidas(np.int64(5)).entrou == 5
    for ruim in (np.where(np.arange(n) == 3, np.nan, lat), np.array(['x'] * n)):
        assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, ruim, lon, regiao, clima)
        assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, ruim, regiao, clima)
    # 16. "|" no motivo e no detalhe: 2 células por linha; lat e lon complexos, booleanos, texto e infinitos dão erro
    sq = Saidas(5)
    sq.retirar('a | b', np.arange(5) < 2)
    for ln in sq.tabela_md().split('\n')[2:3]:
        assert len(re.split(r'(?<!\\)\|', ln.strip())) - 2 == 2, ln
    cq = Conferencias(True)
    cq.registrar(CONFERENCIAS[0], True, 'cita |viés| aqui')
    for ln in cq.tabela_md().split('\n')[2:]:
        assert len(re.split(r'(?<!\\)\|', ln.strip())) - 2 == 2, ln
    for ruim in (lat + 5j, np.ones(n, bool), np.array([str(x) for x in lat]), np.where(np.arange(n) == 0, np.inf, lat)):
        assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, ruim, lon, regiao, clima)
        assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, ruim, regiao, clima)
    # 17. (A) booleano solto em lat ou lon dá erro; (B) np.ma: mascarado em a e b vira 'sem número' e é contado; em lat e lon dá erro
    for ruim in ([True] + list(lat[1:]), [np.True_] + list(lat[1:])):
        assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, ruim, lon, regiao, clima)
        assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, ruim, regiao, clima)
    msk = np.arange(n) < 20
    am = np.ma.array(np.where(msk, 9.969e36, a), mask=msk)
    anan = np.where(msk, np.nan, a)
    r_ma = analisar('P2 sintético', '2001–2025', '|viés| %', am, b_pior, lat, lon, regiao, clima)['todas']
    r_nan = analisar('P2 sintético', '2001–2025', '|viés| %', anan, b_pior, lat, lon, regiao, clima)['todas']
    assert [(x['n'], x['descartadas'], x['atual']) for x in r_ma] == [(x['n'], x['descartadas'], x['atual']) for x in r_nan]
    assert r_ma[0]['descartadas'] == 20, r_ma[0]['descartadas']
    bm = np.ma.array(np.where(msk, 9.969e36, b_pior), mask=msk)
    r_bm = analisar('P2 sintético', '2001–2025', '|viés| %', a, bm, lat, lon, regiao, clima)['todas']
    assert r_bm[0]['descartadas'] == 20
    latm = np.ma.array(lat, mask=msk)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, latm, lon, regiao, clima)
    assert erra(analisar, 'P2 sintético', '2001–2025', '|viés| %', a, b_pior, lat, np.ma.array(lon, mask=msk), regiao, clima)
    assert analisar('P2 sintético', '2001–2025', '|viés| %', a, b_pior, np.ma.array(lat), lon, regiao, clima)   # máscara vazia é aceita
    # 18. rotina única (8ª revisão): booleano 0-d em lista; suspeitas só booleanas e sem máscara; regiao/clima sem máscara
    def _err(**kw):
        args = dict(a=a, b=b_pior, lat=lat, lon=lon, regiao=regiao, clima=clima)
        args.update(kw)
        return erra(lambda: analisar('P2 sintético', '2001–2025', '|viés| %', args['a'], args['b'], args['lat'], args['lon'],
                                     args['regiao'], args['clima'], suspeitas=args.get('suspeitas')))
    m20 = np.arange(n) < 20
    assert _err(lat=[np.array(True)] + list(lat[1:])) and _err(lon=[np.array(False)] + list(lon[1:]))
    assert _err(suspeitas=np.ma.array(np.zeros(n, np.int32) - 2147483647, mask=m20))
    assert _err(suspeitas=np.ma.array(np.zeros(n, bool), mask=m20))
    assert _err(suspeitas=np.where(m20, np.nan, 0.0)) and _err(suspeitas=['False'] * n) and _err(suspeitas=np.zeros(n, int))
    assert _err(suspeitas=[None] + [False] * (n - 1)) and _err(suspeitas=np.zeros(n - 1, bool))
    assert not _err(suspeitas=np.zeros(n, bool)) and not _err(suspeitas=list(np.zeros(n, bool))) and not _err(suspeitas=np.ma.array(np.zeros(n, bool)))
    assert _err(regiao=np.ma.array(regiao, mask=m20)) and _err(clima=np.ma.array(clima, mask=m20))
    assert _err(regiao=[None] + list(regiao[1:])) and _err(clima=[1] + list(clima[1:]))
    assert not _err(regiao=np.ma.array(regiao)) and not _err(regiao=list(regiao))
    assert _err(lat=[np.ma.masked] + list(lat[1:])) and _err(lat=[complex(1, 1)] + list(lat[1:]))
    assert not _err(lat=[np.array(1.5)] + list(lat[1:])) and not _err(lat=lat.astype(np.float32))
    # 19. (9ª revisão) a e b com o tipo conferido; vazio, NaN, infinito e mascarado seguem 'sem número' e contados
    import decimal, fractions, datetime as _dt
    ruins_ab = [np.ones(n, bool), np.full(n, np.datetime64('2020-01-01')), np.full(n, np.timedelta64(3, 'D')),
                np.full(n, 1 + 2j), np.array(['1.5'] * n), np.array([b'1.5'] * n), [decimal.Decimal('1.5')] * n,
                [fractions.Fraction(3, 2)] * n, [object()] * n, [10 ** 400] * n, [_dt.date(2020, 1, 1)] * n,
                [True] + list(a[1:]), [np.array(True)] + list(a[1:]), [np.timedelta64(1, 'D')] + list(a[1:]),
                [np.str_('1.5')] + list(a[1:]), np.ma.array(np.ones(n, bool), mask=np.zeros(n, bool)),
                np.ma.array(np.array(['x'] * n), mask=np.arange(n) < 5)]
    for ruim in ruins_ab:
        assert _err(a=ruim) and _err(b=ruim), repr(ruim)[:60]
    for bom in ([None] + list(a[1:]), [np.nan] + list(a[1:]), [np.inf] + list(a[1:]), [-np.inf] + list(a[1:]),
                [np.ma.masked] + list(a[1:]), [np.array(1.5)] + list(a[1:]), a.astype(np.float32), np.arange(n),
                np.ma.array(a, mask=m20), list(a), [int(1)] + list(a[1:]), [np.int8(1)] + list(a[1:])):
        assert not _err(a=bom), repr(bom)[:60]
    r19 = analisar('P2 sintético', '2001–2025', '|viés| %', [None] * 7 + list(a[7:]), b_pior, lat, lon, regiao, clima)['todas']
    assert r19[0]['descartadas'] == 7
    # _campo: timedelta64 e inteiro grande dão ValueError (não TypeError nem OverflowError)
    assert _err(lat=[np.timedelta64(1, 'D')] + list(lat[1:])) and _err(lon=[10 ** 400] + list(lon[1:]))
    # 20. (10ª revisão) datetime64 e timedelta64 de TODA unidade, em vetor e em np.ma (com e sem máscara), nos 4 campos
    for fam in ('M8', 'm8'):
        for un in ('Y', 'M', 'W', 'D', 'h', 'm', 's', 'ms', 'us', 'ns', 'ps', 'fs', 'as', ''):
            dt = f'{fam}[{un}]' if un else fam
            v1 = np.ones(n, dtype=dt)
            vs = [v1, np.ma.array(v1), np.ma.array(v1, mask=np.zeros(n, bool)), np.ma.array(v1, mask=m20)]
            for vv in vs:
                for campo in ('a', 'b', 'lat', 'lon'):
                    assert _err(**{campo: vv}), (dt, campo, type(vv).__name__)
    for tipo_ruim in (bool, complex, 'S3', 'U3'):                      # outros tipos de vetor também, mascarados ou não
        v1 = np.ones(n, dtype=tipo_ruim)
        for vv in (v1, np.ma.array(v1), np.ma.array(v1, mask=m20)):
            for campo in ('a', 'b', 'lat', 'lon'):
                assert _err(**{campo: vv}), (tipo_ruim, campo)
    for bom in (np.float16, np.float32, np.float64, np.int8, np.uint8, np.int64, np.uint64):    # vetores numéricos seguem valendo
        v1 = np.ones(n, dtype=bom)
        for campo in ('a', 'b', 'lat', 'lon'):
            assert not _err(**{campo: v1}) and not _err(**{campo: np.ma.array(v1)}), (bom, campo)
    print('D38 fase 2, módulo comum: teste sintético ok (blocos de 2°, IC 2.000 sorteios, Holm de 11 estratos com p = 1 no '
          'sem dado, com e sem suspeitas, estações como aviso e veto novo, unidades que saíram, conferências D1/D26/D28)',
          flush=True)


if __name__ == '__main__':
    sintetico()
