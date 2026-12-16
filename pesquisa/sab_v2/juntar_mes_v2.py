# [16/12/2026] Função pura de juntar um mês do SAB_V2: imagens diárias SAB_V2_AAAA_MM_DD -> imagem mensal SAB_V2_AAAA_MM.
# Só confere e copia, em memória: sem Earth Engine, sem rede, sem gravar, sem cópia de segurança, sem apagar nada.
# Escrita DEPOIS do teste (regra 5): pesquisa/sab_v2/teste_juntar_mes_v2.py.
#
# Fontes (registro/SAB_V2_DECISOES.md, topo):
#  - 16/12 ~05h06 e ~07h53: o mês é juntado só quando todos os dias têm a fonte definitiva (fora dos pontos pendentes do
#    D39 §5, que entram provisórios, com aviso); o SHA-256 da lista dos pendentes vai numa propriedade.
#  - 16/12 ~07h26: bandas das diárias <curto>_AAAAMMDD, com a data do próprio dia.
#  - 16/12 ~16h05 (commit 0f2e8b36): (FD-1) fonte e versao uma vez na diária; fonte_AAAAMMDD e versao_AAAAMMDD na
#    mensal; valores do D37 l.176; (PP-2) PONTOS_PENDENTES_AAAA.csv, SHA-256 em sha256_pendentes; (CI-1) os inteiros
#    são copiados como estão, depois de conferidos contra a TABELA da decodificacao_v2.py, sem recodificar.
#  - Interface de 15/12, item 9: escala_, desloc_, units_ e codificacao uma vez por imagem, nunca por dia.
#  - Ordem das bandas: dia a dia e, em cada dia, as variáveis na ordem da TABELA (teste de 496 bandas, COUBE).
#
# NÃO decide nem faz (cada um com "pode" próprio): o adaptador do Earth Engine, a gravação, a cópia de segurança, apagar
# as diárias e o system:time_start.
# A pasta (pesquisa/resultados_d39/) e as colunas (nome curto, latitude e longitude do centro do pixel de 0,1°) do
# PONTOS_PENDENTES_AAAA.csv estão fixadas pela PP-2; esta função confere só o nome do arquivo e o SHA-256 dos bytes como
# estão, e a pasta e as colunas ficam com quem chama (cabeçalho e separador não estão decididos).
# Leitura do código, sem decisão (FD-1 + 07h53): a fonte é uma por imagem diária, e 'definitiva' vale para os pixels
# fora dos pontos pendentes, que entram provisórios, com aviso; o aviso não tem forma decidida; a lista fica registrada
# pelo sha256_pendentes.
import calendar
import hashlib
import os
import re

import numpy as np

from decodificacao_v2 import TABELA, CODIFICACAO, ErroDecodificacao, Imagem, _confere

__all__ = ['juntar_mes', 'ErroJuntar', 'VALORES_FONTE']

VALORES_FONTE = ('definitiva', 'provisoria_era5', 'provisoria_gfs')        # D37 l.176
_ID_DIARIA = re.compile(r'^SAB_V2_(\d{4})_(\d{2})_(\d{2})$')
_PROPS_COD = {f'{q}_{c}' for q in ('escala', 'desloc', 'units') for c in TABELA}
_PROPS_DIARIA = _PROPS_COD | {'codificacao', 'fonte', 'versao'}            # o que a diária pode ter (FD-1)


class ErroJuntar(Exception):
    """Toda recusa de juntar o mês."""


def _confere_diaria(img, ano, mes):
    """Devolve o dia da diária, ou levanta ErroJuntar."""
    for atributo in ('id', 'props', 'bandas'):
        if not hasattr(img, atributo):
            raise ErroJuntar(f'entrada sem .{atributo}: não é uma imagem')
    m = _ID_DIARIA.match(img.id) if isinstance(img.id, str) else None
    if not m:
        raise ErroJuntar(f'id {img.id!r} fora de SAB_V2_AAAA_MM_DD')
    a, me, d = (int(x) for x in m.groups())
    if (a, me) != (ano, mes) or not 1 <= d <= calendar.monthrange(ano, mes)[1]:
        raise ErroJuntar(f'{img.id}: não é um dia de {ano:04d}-{mes:02d}')
    if not isinstance(img.props, dict):
        raise ErroJuntar(f'{img.id}: propriedades ilegíveis')
    a_mais = sorted(set(img.props) - _PROPS_DIARIA, key=str)
    if a_mais:
        raise ErroJuntar(f'{img.id}: propriedade não decidida para a diária: {a_mais[:5]}')
    try:
        _confere(img)                                   # CI-1: a mesma conferência da decodificacao_v2.py
    except ErroDecodificacao as e:
        raise ErroJuntar(f'{img.id}: {e}') from None
    data = f'{ano:04d}{mes:02d}{d:02d}'
    esperadas = {f'{c}_{data}' for c in TABELA}
    if set(img.bandas) != esperadas:
        raise ErroJuntar(f'{img.id}: bandas diferentes das 16 <curto>_{data}: '
                         f'{sorted(set(img.bandas) ^ esperadas)[:5]}')
    if img.props.get('codificacao') != CODIFICACAO:
        raise ErroJuntar(f'{img.id}: codificacao diferente de {CODIFICACAO!r}')
    fonte, versao = img.props.get('fonte'), img.props.get('versao')
    if fonte not in VALORES_FONTE:
        raise ErroJuntar(f'{img.id}: fonte {fonte!r} fora de {VALORES_FONTE}')
    if not isinstance(versao, str) or not versao.strip():
        raise ErroJuntar(f'{img.id}: versao vazia ou não é texto')
    return d


def _sha_pendentes(caminho, ano):
    if not isinstance(caminho, (str, os.PathLike)):
        raise ErroJuntar('caminho da lista dos pontos pendentes ausente')
    esperado = f'PONTOS_PENDENTES_{ano:04d}.csv'
    if os.path.basename(os.fspath(caminho)) != esperado:
        raise ErroJuntar(f'lista dos pontos pendentes {os.path.basename(os.fspath(caminho))!r}, esperado {esperado!r}')
    try:
        with open(caminho, 'rb') as f:
            conteudo = f.read()
    except OSError as e:
        raise ErroJuntar(f'lista dos pontos pendentes ilegível: {e}') from None
    return hashlib.sha256(conteudo).hexdigest()


def juntar_mes(diarias, ano, mes, caminho_pendentes):
    """Junta as diárias de um mês civil inteiro numa imagem mensal nova. Recusa (ErroJuntar) se faltar ou sobrar dia,
    se alguma diária divergir da TABELA ou dos nomes decididos, ou se algum dia não tiver a fonte 'definitiva'.
    Copia os inteiros e a máscara como estão; a entrada não muda."""
    if isinstance(ano, bool) or not isinstance(ano, int) or isinstance(mes, bool) or not isinstance(mes, int) \
            or not 1 <= mes <= 12 or not 1 <= ano <= 9999:
        raise ErroJuntar(f'ano {ano!r} ou mês {mes!r} inválido')
    if diarias is None:
        raise ErroJuntar('nenhuma diária')
    try:
        lista = list(diarias)
    except TypeError:
        raise ErroJuntar('diárias não é uma lista') from None
    n = calendar.monthrange(ano, mes)[1]

    por_dia = {}
    for img in lista:
        d = _confere_diaria(img, ano, mes)
        if d in por_dia:
            raise ErroJuntar(f'dia {d:02d} repetido')
        por_dia[d] = img
    faltam = [d for d in range(1, n + 1) if d not in por_dia]
    if faltam:
        raise ErroJuntar(f'faltam os dias {faltam} de {ano:04d}-{mes:02d}')

    provisorios = [d for d in range(1, n + 1) if por_dia[d].props['fonte'] != 'definitiva']
    if provisorios:
        raise ErroJuntar(f'dias sem a fonte definitiva: {provisorios}')

    forma = None
    bandas, props = {}, {'codificacao': CODIFICACAO}
    for c, t in TABELA.items():
        props[f'escala_{c}'], props[f'desloc_{c}'], props[f'units_{c}'] = t['escala'], t['desloc'], t['units']
    for d in range(1, n + 1):
        img, data = por_dia[d], f'{ano:04d}{mes:02d}{d:02d}'
        for c, t in TABELA.items():
            nome = f'{c}_{data}'
            tipo, matriz = img.bandas[nome]
            q = np.ma.asarray(matriz)
            dados = np.ma.getdata(q)
            if forma is None:
                forma = dados.shape
            if dados.shape != forma:
                raise ErroJuntar(f'{nome}: forma {dados.shape}, as outras bandas têm {forma}')
            # CI-1: copia os inteiros como estão, no tipo da TABELA (a faixa já foi conferida), e a máscara.
            bandas[nome] = (tipo, np.ma.MaskedArray(np.array(dados, dtype=t['tipo'], copy=True),
                                                    mask=np.ma.getmaskarray(q).copy()))
        props[f'fonte_{data}'] = img.props['fonte']                            # FD-1
        props[f'versao_{data}'] = img.props['versao']
    props['sha256_pendentes'] = _sha_pendentes(caminho_pendentes, ano)        # PP-2
    return Imagem(id=f'SAB_V2_{ano:04d}_{mes:02d}', props=props, bandas=bandas)
