# [15/12/2026] Função única de decodificação dos 16 bits do SAB_V2 (só leitura; sem Earth Engine, sem rede, sem gravar).
# Escrita DEPOIS do teste (regra 5): pesquisa/sab_v2/teste_decodificacao_v2.py (commit f428977).
#
# Fontes (registro/SAB_V2_DECISOES.md):
#  - Contrato de 14/12 ("contrato da função única de decodificação dos 16 bits do SAB_V2"), itens (1) a (6).
#  - Interface de 15/12 ("interface da função única de decodificação do SAB_V2"), itens (1) a (6) e (9).
#    Os adaptadores do Earth Engine e por dia (itens 7 e 8) NÃO estão aqui: cada um tem "pode" e teste próprios.
#  - Escolhas do "pode" de 15/12 (~07h03 de Brasília): saída em precisão dupla; a saída leva todas as propriedades da
#    entrada e decodificada = true; propriedade de codificação por dia (escala_, desloc_ ou units_ seguida de
#    _AAAAMMDD) é recusada com ErroDecodificacao.
#  - TABELA: pesquisa/resultados_d39/ESCALA_INTEIRO.md §3.1 e §3.2 com as reaberturas de 14/12 (mrros uint16, 0,02, −10;
#    mrrob int16, 0,02, 0); nomes curtos e unidades UDUNITS do registro/PADRAO_NOMES_SAB_V2.md; ausente reservado
#    −32768 (int16) ou 65535 (uint16) (ESCALA l.121-122).
#
# Formato da imagem (o mesmo do teste, sem EE): objeto com .id (texto), .props (dict) e .bandas
# (dict nome -> (tipo, matriz)), tipo 'int16' ou 'uint16' na entrada e 'float64' na saída.
import copy
import datetime
import json
import re
from dataclasses import dataclass, field

import numpy as np

__all__ = ['TABELA', 'ErroDecodificacao', 'decodificar', 'bloco_js']

CODIFICACAO = 'int16/uint16 escalado'                      # contrato, item 3
AUSENTE = {'int16': -32768, 'uint16': 65535}               # ESCALA l.121-122


def _linha(tipo, escala, desloc, units):
    return {'tipo': tipo, 'escala': escala, 'desloc': desloc, 'ausente': AUSENTE[tipo], 'units': units}


# Tabela canônica única (contrato, item 4; interface, item 2): as 16 bandas guardadas.
# Ficam de fora pmqs, mrro e dtr (só na exportação) e def (não se grava; ESCALA §3.2).
TABELA = {
    'pr':      _linha('uint16', 0.02,   0.0,  'mm d-1'),
    'mrros':   _linha('uint16', 0.02,   -10.0, 'mm d-1'),
    'mrrob':   _linha('int16',  0.02,   0.0,  'mm d-1'),
    'tasmax':  _linha('int16',  0.01,   0.0,  'degC'),
    'tasmin':  _linha('int16',  0.01,   0.0,  'degC'),
    'tsl':     _linha('int16',  0.01,   0.0,  'degC'),
    'ts':      _linha('int16',  0.01,   0.0,  'degC'),
    'hurs':    _linha('uint16', 0.01,   0.0,  '%'),
    'u2':      _linha('uint16', 0.01,   0.0,  'm s-1'),
    'rsds':    _linha('uint16', 0.01,   0.0,  'MJ m-2 d-1'),
    'vpd':     _linha('uint16', 0.001,  0.0,  'kPa'),
    'eto':     _linha('uint16', 0.01,   0.0,  'mm d-1'),
    'evspsbl': _linha('int16',  0.001,  0.0,  'mm d-1'),
    'tran':    _linha('int16',  0.001,  0.0,  'mm d-1'),
    'sm05':    _linha('uint16', 0.0001, 0.0,  'm3 m-3'),
    'sm100':   _linha('uint16', 0.0001, 0.0,  'm3 m-3'),
}

_BANDA = re.compile(r'^([a-z][a-z0-9]*)_(\d{8})$')                      # <curto>_AAAAMMDD (contrato, item 2)
_PROP_COD = re.compile(r'^(escala|desloc|units)_(.+)$')                # propriedades da codificação (contrato, item 3)
_PROP_COD_DIA = re.compile(r'^(escala|desloc|units)_.+_\d{8}$')       # a mesma, por dia: recusada (interface, item 9)


class ErroDecodificacao(Exception):
    """Toda recusa da decodificação (contrato, itens 2 e 5; interface, item 5)."""


@dataclass
class Imagem:
    """Imagem decodificada: mesmo formato da entrada, bandas 'float64'."""
    id: str
    props: dict = field(default_factory=dict)
    bandas: dict = field(default_factory=dict)


def _data_valida(aaaammdd):
    try:
        datetime.date(int(aaaammdd[:4]), int(aaaammdd[4:6]), int(aaaammdd[6:]))
        return True
    except ValueError:
        return False


def _confere(img):
    """Confere tudo antes de decodificar; devolve [(nome, curto)] ou levanta ErroDecodificacao. Não altera a entrada."""
    props = getattr(img, 'props', None)
    bandas = getattr(img, 'bandas', None)
    if not isinstance(props, dict) or not isinstance(bandas, dict):
        raise ErroDecodificacao('entrada não é uma imagem (.props e .bandas)')
    if props.get('decodificada') is True or str(props.get('decodificada')).lower() == 'true':
        raise ErroDecodificacao('imagem já marcada decodificada = true')                       # contrato, item 2
    if not bandas:
        raise ErroDecodificacao('imagem sem bandas')
    if props.get('codificacao') != CODIFICACAO:                                                 # contrato, item 3
        raise ErroDecodificacao(f"codificacao = {props.get('codificacao')!r}, esperado {CODIFICACAO!r}")

    lista, presentes = [], set()
    for nome, par in bandas.items():
        m = _BANDA.match(nome) if isinstance(nome, str) else None
        if not m or not _data_valida(m.group(2)):
            raise ErroDecodificacao(f'banda {nome!r} fora de <curto>_AAAAMMDD')                # contrato, item 2
        curto = m.group(1)
        if curto not in TABELA:
            raise ErroDecodificacao(f'banda {nome!r}: variável {curto!r} não está na TABELA')
        try:
            tipo, _matriz = par
        except (TypeError, ValueError):
            raise ErroDecodificacao(f'banda {nome!r}: esperado (tipo, matriz)')
        if tipo not in AUSENTE:
            raise ErroDecodificacao(f'banda {nome!r}: tipo {tipo!r}, só int16 ou uint16')      # contrato, item 2
        if tipo != TABELA[curto]['tipo']:
            raise ErroDecodificacao(f"banda {nome!r}: tipo {tipo}, a TABELA diz {TABELA[curto]['tipo']}")
        # Contrato, itens 2 e 6: a matriz tem de ser de inteiros, com pelo menos uma dimensão, e todos os valores na
        # faixa do tipo declarado; senão o ausente reservado poderia virar dado (por exemplo, −1 numa banda uint16).
        try:
            dados = np.ma.getdata(np.ma.asarray(_matriz))
        except Exception:
            raise ErroDecodificacao(f'banda {nome!r}: matriz ilegível')
        if dados.ndim < 1 or dados.dtype.kind not in 'iu':
            raise ErroDecodificacao(f'banda {nome!r}: a matriz não é de inteiros com pelo menos uma dimensão '
                                    f'({dados.dtype}, {dados.ndim} dimensão(ões))')
        lim = np.iinfo(tipo)
        if dados.size and (int(dados.min()) < lim.min or int(dados.max()) > lim.max):
            raise ErroDecodificacao(f'banda {nome!r}: valor fora da faixa de {tipo} ({lim.min} a {lim.max})')
        lista.append((nome, curto))
        presentes.add(curto)

    for chave in props:                                                    # contrato, item 5; interface, item 9
        if not isinstance(chave, str):
            continue
        if _PROP_COD_DIA.match(chave):
            raise ErroDecodificacao(f'propriedade de codificação por dia {chave!r} (só uma vez por imagem)')
        m = _PROP_COD.match(chave)
        if m and m.group(2) not in TABELA:
            raise ErroDecodificacao(f'propriedade {chave!r} de variável fora da TABELA')
        if m:
            _confere_prop(props, m.group(1), m.group(2))
    for curto in sorted(presentes):                                        # interface, item 6: cada variável presente
        for qual in ('escala', 'desloc', 'units'):
            if f'{qual}_{curto}' not in props:
                raise ErroDecodificacao(f'falta a propriedade {qual}_{curto}')
    return lista


def _confere_prop(props, qual, curto):
    valor, t = props[f'{qual}_{curto}'], TABELA[curto]
    if qual == 'units':
        if valor != t['units']:
            raise ErroDecodificacao(f"units_{curto} = {valor!r}, a TABELA diz {t['units']!r}")
        return
    if isinstance(valor, bool) or not isinstance(valor, (int, float, np.integer, np.floating)) \
            or float(valor) != t[qual]:
        raise ErroDecodificacao(f'{qual}_{curto} = {valor!r}, a TABELA diz {t[qual]!r}')


def decodificar(img):
    """valor = inteiro × escala + deslocamento (contrato, item 1), em precisão dupla.
    Não corta, não grampeia, não preenche: a máscara é mantida e o valor reservado de ausente sai mascarado (item 6).
    Devolve uma imagem nova, com as propriedades da entrada e decodificada = true; a entrada não muda."""
    lista = _confere(img)
    saida = {}
    for nome, curto in lista:
        tipo, matriz = img.bandas[nome]
        t = TABELA[curto]
        q = np.ma.asarray(matriz)
        bruto = np.array(q.data, dtype=np.int64, copy=True)
        mascara = np.ma.getmaskarray(q) | (bruto == t['ausente'])
        valor = bruto.astype(np.float64) * t['escala'] + t['desloc']
        valor[mascara] = np.nan                                          # o ausente nunca vira dado
        saida[nome] = ('float64', np.ma.MaskedArray(valor, mask=mascara))
    props = copy.deepcopy(dict(img.props))
    props['decodificada'] = True
    return Imagem(id=getattr(img, 'id', ''), props=props, bandas=saida)


def bloco_js(nome='SAB_V2_TABELA'):
    """Bloco JS do painel, gerado da TABELA (contrato, item 4; interface, item 4)."""
    return f'var {nome} = ' + json.dumps(TABELA, ensure_ascii=False, sort_keys=True) + ';'
