"""P7 em pedaços por dobra: que estações vão em cada pedaço, o que cada um grava e como se juntam, com a mesma saída da conta inteira.

[23/12/2026] Decidido pela recomendação (rever): nota datada no fim do pesquisa/resultados_d39/ROTEIRO_FASE1_D39.md. Escrito depois do teste
pesquisa/sab_v2/teste_p7_pedacos_d39.py. Só a execução muda: um trabalho do GitHub para em 6 h, e a escolha dos candidatos da krigagem, do satélite e da
anomalia da precipitação passa disso.
  - o corte é por dobra, e dentro dela por estação, em ordem de código: a estação da dobra h só usa os treinos sem {h} e sem {h, g}, e cada pedaço prepara
    só esses. A rede, os dias e as séries vão inteiros a todo pedaço;
  - a escolha (mediana dos RMSE das estações) é feita ao juntar, com todos os pedaços;
  - ao juntar: todos os pedaços da mesma divisão, uma vez cada, toda estação das dobras uma vez só, o mesmo Python e o mesmo numpy. Outro processador, ou
    outras opções numéricas, é aviso: as últimas casas podem mudar.
"""
import hashlib
import os
import platform
from array import array
from datetime import date

import numpy as np

import cv_volume_d39 as CV

OPÇÕES = ('OPENBLAS_NUM_THREADS', 'OPENBLAS_CORETYPE', 'NPY_DISABLE_CPU_FEATURES')


def pedaco(grupo, k, n):
    """As estações do pedaço k (de 1 a n). n = 1 é tudo; senão, n é múltiplo do número de dobras, e o pedaço é de uma dobra só."""
    dobras = sorted(set(grupo.values()))
    if n != 1 and (n < 1 or n % len(dobras)) or not 1 <= k <= n:
        raise ValueError(f'pedaço {k} de {n}: n tem de ser 1 ou múltiplo de {len(dobras)} dobras, e k de 1 a n')
    if n == 1:
        return sorted(grupo, key=CV._oc1)
    m = n // len(dobras)
    da_dobra = sorted((st for st, g in grupo.items() if g == dobras[(k - 1) // m]), key=CV._oc1)
    return da_dobra[(k - 1) % m::m]


def maquina():
    processador = platform.processor()
    try:
        with open('/proc/cpuinfo', encoding='utf-8') as f:
            processador = next((x.split(':', 1)[1].strip() for x in f if x.startswith('model name')), processador)
    except OSError:
        pass
    return dict({'python': platform.python_version(), 'numpy': np.__version__, 'processador': processador}, **{k: os.environ.get(k, '') for k in OPÇÕES})


def feito(k, n, estacoes, resultado):
    """O que o pedaço grava."""
    return {'k': k, 'n': n, 'estações': list(estacoes), 'máquina': maquina(), 'resultado': resultado}


def impressao(dados):
    """SHA-256 do conteúdo depois do controle de qualidade (séries, marcas, dobras, cadastro), sem as mensagens de aviso, para não juntar partes
    feitas de dados diferentes. Número com vírgula entra como float32: a última casa pode mudar de um processador para outro (já é aviso nos
    pedaços); inteiro, data e texto entram exatos; a ordem de dicionários, de conjuntos e das marcas não conta. Tipo que não se sabe ler: TypeError."""
    h = hashlib.sha256()

    def anda(x):
        if isinstance(x, dict):
            h.update(b'{')
            for k in sorted(x, key=repr):
                anda(k)
                anda(x[k])
            h.update(b'}')
        elif isinstance(x, (set, frozenset)):
            h.update(b'<')
            for v in sorted(x, key=repr):
                anda(v)
            h.update(b'>')
        elif isinstance(x, (list, tuple)):
            h.update(b'[')
            for v in x:
                anda(v)
            h.update(b']')
        elif isinstance(x, np.ndarray) and x.dtype == object:
            h.update(f'o{x.shape}'.encode())
            anda(x.tolist())
        elif isinstance(x, np.ndarray) and x.dtype.kind == 'f':
            a = x.astype(np.float32) + np.float32(0)                      # sem o zero negativo
            a[np.isnan(a)] = np.nan
            h.update(f'f{x.shape}'.encode())
            h.update(np.ascontiguousarray(a).tobytes())
        elif isinstance(x, np.ndarray):
            h.update(f'{x.dtype.str}{x.shape}'.encode())
            h.update(np.ascontiguousarray(x).tobytes())
        elif isinstance(x, array):
            h.update(x.typecode.encode() + x.tobytes())
        elif isinstance(x, (float, np.floating)):
            h.update(f'f:{float(np.float32(x) + np.float32(0))!r};'.encode())
        elif x is None or isinstance(x, (str, bytes, int, np.integer, np.bool_, date)):
            h.update(f'{type(x).__name__}:{x!r};'.encode())
        elif hasattr(x, 'linhas') and hasattr(x, 'cols'):                  # qc_volume_d39.Marcas: as marcas, em qualquer ordem
            posto = {t: i for i, t in enumerate(sorted(x.textos, key=repr))}
            anda(sorted(x.textos, key=repr))
            de = np.array([posto[t] for t in x.textos], np.int64)
            colunas = [de[np.asarray(x.cols[c], np.int64)] for c in x.CAMPOS] + [np.asarray(x.ini, np.int64), np.asarray(x.fim, np.int64)]
            tabela = np.stack(colunas, axis=1) if len(x) else np.empty((0, len(colunas)), np.int64)
            anda(tabela[np.lexsort(tabela.T[::-1])] if len(x) else tabela)
        elif type(x).__module__.endswith('_d39') and hasattr(x, '__dict__') and not callable(x):
            h.update(type(x).__name__.encode())
            anda(vars(x))
        else:
            raise TypeError(f'marca dos dados: não sei ler {type(x).__name__}')

    anda({k: v for k, v in dados.items() if k != 'avisos'})
    return h.hexdigest()


def _confere(pedacos, grupo):
    ns, ks = {p['n'] for p in pedacos}, [p['k'] for p in pedacos]
    if len(ns) != 1:
        raise ValueError(f'pedaços de divisões diferentes: {sorted(ns)}')
    if len(set(ks)) != len(ks):
        raise ValueError(f'pedaço repetido: {sorted(k for k in set(ks) if ks.count(k) > 1)}')
    falta = sorted(set(range(1, ns.pop() + 1)) - set(ks))
    if falta:
        raise ValueError(f'falta(m) o(s) pedaço(s) {falta}')
    ests = [st for p in pedacos for st in p['estações']]
    if len(set(ests)) != len(ests) or set(ests) != set(grupo):
        raise ValueError(f'as estações dos pedaços não são as das dobras, uma vez cada ({len(ests)}, {len(set(ests))} diferentes, de {len(grupo)})')
    avisos, daqui = [], maquina()
    for c in ('python', 'numpy'):
        x = {p['máquina'][c] for p in pedacos} | {daqui[c]}
        if len(x) > 1:
            raise ValueError(f'pedaços com {c} diferente: {sorted(x)}')
    for c in ('processador',) + OPÇÕES:
        x = {p['máquina'][c] for p in pedacos}
        if len(x) > 1:
            avisos.append(f'pedaços com {c} diferente: {sorted(x)}; as últimas casas podem não ser as de uma máquina só')
    return sorted(pedacos, key=lambda p: p['k']), avisos


def junta_escolha(pedacos, grupo, n_cand):
    """(a escolha dos candidatos, como a do cv_volume_d39.escolhe na conta inteira, avisos)."""
    pedacos, avisos = _confere(pedacos, grupo)
    dobras = sorted(set(grupo.values()))
    dentro = {}
    for p in pedacos:
        x = p['resultado']['dentro']
        for st in p['estações']:
            if set(x.get(st, ())) != {None} | (set(dobras) - {grupo[st]}) or any(len(r) != n_cand for r in x[st].values()):
                raise ValueError(f'validação de dentro incompleta no pedaço {p["k"]}: estação {st}')
            dentro[st] = x[st]
    return CV.escolhe([dentro[st] for st in sorted(dentro, key=CV._oc1)], n_cand, dobras), avisos


def junta_de_fora(pedacos, grupo, escolha=None):
    """(a saída da validação cruzada, avisos): os erros de todas as estações, a mesma escolha em todos os pedaços (e, dada `escolha`,
    a desta rodada) e as contagens somadas."""
    pedacos, avisos = _confere(pedacos, grupo)
    um = pedacos[0]['resultado']
    if escolha is not None and any(um[c] != escolha[c] for c in ('escolhas', 'candidato_da_grade')):
        raise ValueError('os pedaços usaram outra escolha dos candidatos, e não a desta rodada')
    erros = {}
    for p in pedacos:
        r = p['resultado']
        if (r['escolhas'], r['candidato_da_grade']) != (um['escolhas'], um['candidato_da_grade']):
            raise ValueError(f'o pedaço {p["k"]} usou outra escolha dos candidatos')
        if not set(r['erros'].por_estacao) <= set(p['estações']):
            raise ValueError(f'o pedaço {p["k"]} tem erros de estação que não é dele')
        erros.update(r['erros'].por_estacao)
    out = {'erros': CV.Erros(um['erros'].variavel, um['erros'].nome, um['erros'].cad, erros), 'escolhas': um['escolhas'],
           'candidato_da_grade': um['candidato_da_grade']}
    if 'contagens' in um:
        out['contagens'] = {k: sum(p['resultado']['contagens'][k] for p in pedacos) for k in um['contagens']}
    return out, avisos
