# [17/12/2026] Conferências antes de apagar as diárias do SAB_V2 e o apagar, pela AD-1.
# Escrito DEPOIS do teste (regra 5): pesquisa/sab_v2/teste_apagar_diarias_ee.py.
# As conferências só leem (getInfo e reduceRegion). O apagar só remove as diárias SAB_V2_AAAA_MM_DD do mês juntado,
# depois de refazer as duas conferências na hora, e só se quem chama repetir a frase de confirmação do mês.
# Este módulo não grava, não exporta, não copia e não renomeia. Rodar qualquer função no Earth Engine, e cada execução
# do apagar, pede "pode" próprio do responsável (regra 3).
#
# Fontes (registro/SAB_V2_DECISOES.md, topo):
#  - 16/12 ~17h39 (commit 0c716ea6), AD-1: as diárias de um mês saem da coleção SAB_V2 logo depois de a mensal
#    SAB_V2_AAAA_MM ser gravada e conferida, e só depois de
#    (i) a cópia BK-2 em SAB_BACKUP_AAAA_V2 conferida (mesmos nomes, bandas, propriedades e inteiros) e
#    (ii) a mensal decodificada e comparada pixel a pixel com as diárias (inteiros e máscara iguais nas 16 bandas de
#         todos os dias);
#    o código só apaga as SAB_V2_AAAA_MM_DD do mês juntado e recusa o SAB_V1 e os SAB_BACKUP_*; as diárias seguem no
#    SAB_BACKUP_AAAA_V2 até o responsável liberar.
#  - 16/12 ~16h25 (commit 2350d8cb): CL-1, BK-2, TS-1 e SX-1; os caminhos vêm de pesquisa/sab_v2/juntar_mes_ee.py
#    (commit c2f09d6d), e cada diária passa pelas mesmas conferências de leitura de lá (datas da TS-1, tipo int16 ou
#    uint16, grade igual em todas as bandas e dias).
#
# Leitura do código, sem decisão:
#  - "mensal decodificada": a decodificação é valor = inteiro × escala + deslocamento, com escala e deslocamento de cada
#    variável uma vez por imagem (decodificacao_v2.py l.154 e l.165). Com os inteiros e a máscara iguais pixel a pixel
#    e as propriedades codificacao, escala_, desloc_ e units_ iguais às da TABELA tanto na mensal quanto em cada diária
#    (cada diária passa pela mesma conferência da juntar_mes_v2.py, que também recusa propriedade não decidida), os
#    valores decodificados são iguais; por isso a comparação é feita nos inteiros, sem perda de precisão.
#  - "propriedades iguais" no backup: todas as que não são system:*, mais system:time_start e system:time_end; as
#    outras system:* (versão, tamanho, índice) são do Earth Engine e mudam na cópia.
#  - A comparação pixel a pixel é feita no servidor: para cada dia, 1 onde o inteiro ou a máscara diferem, 0 onde são
#    iguais; o máximo da grade inteira (sem amostrar) tem de ser 0.
import calendar
import datetime
import re

from decodificacao_v2 import TABELA, CODIFICACAO
from juntar_mes_v2 import ErroJuntar, _confere_diaria
from juntar_mes_ee import COLECAO, caminho_diaria, caminho_mensal, caminho_backup, _le_diaria, _ms

__all__ = ['ErroApagar', 'conferir_backup_ee', 'conferir_mensal_ee', 'lista_para_apagar', 'frase_de_confirmacao',
           'apagar_diarias_ee']

_PIXELS_MAX = 10 ** 9          # a grade tem 452 × 391 = 176.732 pixels; nada é amostrado
_SHA = re.compile(r'^[0-9a-f]{64}$')


class ErroApagar(Exception):
    """Toda recusa das conferências ou do apagar."""


def _inteiro(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _confere_mes(ano, mes):
    if not _inteiro(ano) or not _inteiro(mes) or not 1 <= mes <= 12 or not 1 <= ano <= 9998:
        raise ErroApagar(f'ano {ano!r} ou mês {mes!r} inválido')
    return calendar.monthrange(ano, mes)[1]


def _nomes_dia(ano, mes, dia):
    return [f'{c}_{ano:04d}{mes:02d}{dia:02d}' for c in TABELA]


def _info(ee, caminho):
    nome = caminho.rsplit('/', 1)[1]
    try:
        info = ee.Image(caminho).getInfo()
    except Exception as e:  # noqa: BLE001
        raise ErroApagar(f'{caminho}: não foi possível ler ({e})') from None
    if not isinstance(info, dict) or info.get('id') != caminho:
        raise ErroApagar(f'{nome}: o Earth Engine devolveu {info.get("id") if isinstance(info, dict) else info!r}')
    if not isinstance(info.get('properties'), dict) or not isinstance(info.get('bands'), list):
        raise ErroApagar(f'{nome}: getInfo sem properties ou bands')
    return info


def _le_diarias(ee, ano, mes):
    """Cada diária pelas conferências da juntar_mes_ee.py e da juntar_mes_v2.py (TABELA, codificacao, propriedades
    decididas, fonte e versao); devolve [(ee.Image, info)] e a grade."""
    grade, saida = [None], []
    for dia in range(1, calendar.monthrange(ano, mes)[1] + 1):
        try:
            img, espelho = _le_diaria(ee, ano, mes, dia, grade)
            if _confere_diaria(espelho, ano, mes) != dia:
                raise ErroJuntar(f'{caminho_diaria(ano, mes, dia)}: dia diferente do caminho')
        except ErroJuntar as e:
            raise ErroApagar(str(e)) from None
        saida.append((img, _info(ee, caminho_diaria(ano, mes, dia))))
    return saida, grade[0]


def _diferenca(ee, a, b, nomes):
    """1 onde o inteiro ou a máscara diferem em alguma das bandas, 0 onde tudo é igual."""
    a, b = a.select(nomes), b.select(nomes)
    return a.neq(b).unmask(0).Or(a.mask().neq(b.mask())).reduce(ee.Reducer.max())


def _maximo_zero(ee, difs, grade, geometria, o_que):
    dims, crs, transform, _origem = grade
    try:
        r = ee.ImageCollection.fromImages(difs).max().reduceRegion(
            reducer=ee.Reducer.max(), geometry=geometria, crs=crs, crsTransform=transform,
            maxPixels=_PIXELS_MAX, bestEffort=False).getInfo()
    except Exception as e:  # noqa: BLE001
        raise ErroApagar(f'{o_que}: a comparação pixel a pixel não rodou ({e})') from None
    if not isinstance(r, dict) or len(r) != 1:
        raise ErroApagar(f'{o_que}: resultado da comparação ilegível: {r!r}')
    v = next(iter(r.values()))
    if not _inteiro(v):
        raise ErroApagar(f'{o_que}: a comparação pixel a pixel não deu número ({v!r})')
    if v != 0:
        raise ErroApagar(f'{o_que}: há pixel com inteiro ou máscara diferente')
    return v


def _sem_system(props):
    return {k: v for k, v in props.items() if not (isinstance(k, str) and k.startswith('system:'))}


def conferir_backup_ee(ee, ano, mes):
    """(i) da AD-1: cada diária tem a sua cópia em SAB_BACKUP_AAAA_V2 com os mesmos nomes, bandas, propriedades e
    inteiros (e máscara). Só lê. Devolve um resumo ou levanta ErroApagar."""
    n = _confere_mes(ano, mes)
    diarias, grade = _le_diarias(ee, ano, mes)
    difs = []
    for dia, (img, info) in enumerate(diarias, start=1):
        pb = caminho_backup(ano, mes, dia)
        info_b = _info(ee, pb)
        nome = pb.rsplit('/', 1)[1]
        if info_b['bands'] != info['bands']:
            raise ErroApagar(f'{nome}: bandas do backup diferentes das da diária (nomes, ordem, tipo ou grade)')
        po, pc = info['properties'], info_b['properties']
        if _sem_system(pc) != _sem_system(po):
            raise ErroApagar(f'{nome}: propriedades do backup diferentes das da diária')
        for k in ('system:time_start', 'system:time_end'):
            if pc.get(k) != po.get(k):
                raise ErroApagar(f'{nome}: {k} do backup {pc.get(k)!r}, a diária tem {po.get(k)!r}')
        difs.append(_diferenca(ee, img, ee.Image(pb), _nomes_dia(ano, mes, dia)))
    _maximo_zero(ee, difs, grade, ee.Image(caminho_diaria(ano, mes, 1)).geometry(),
                 f'backup de {ano:04d}-{mes:02d}')
    return {'mes': f'{ano:04d}-{mes:02d}', 'dias': n, 'backup': 'conferido'}


def conferir_mensal_ee(ee, ano, mes):
    """(ii) da AD-1: a mensal SAB_V2_AAAA_MM tem as bandas, os tipos, a grade, as propriedades e as datas decididas, e
    os inteiros e a máscara iguais aos das diárias nas 16 bandas de todos os dias. Só lê. Devolve um resumo ou levanta
    ErroApagar."""
    n = _confere_mes(ano, mes)
    diarias, grade = _le_diarias(ee, ano, mes)
    pm = caminho_mensal(ano, mes)
    info_m = _info(ee, pm)
    nome = pm.rsplit('/', 1)[1]

    esperadas = [b for _, info in diarias for b in info['bands']]       # dia a dia, na ordem da TABELA
    if [b.get('id') for b in info_m['bands']] != [b['id'] for b in esperadas]:
        raise ErroApagar(f'{nome}: bandas diferentes de dia a dia e, em cada dia, a ordem da TABELA')
    for bm, bd in zip(info_m['bands'], esperadas):
        if bm != bd:
            raise ErroApagar(f'{nome}: banda {bm["id"]!r} com tipo ou grade diferente da diária')

    props = info_m['properties']
    esperado = {'codificacao': CODIFICACAO}
    for c, t in TABELA.items():
        esperado[f'escala_{c}'], esperado[f'desloc_{c}'], esperado[f'units_{c}'] = t['escala'], t['desloc'], t['units']
    for dia, (_, info) in enumerate(diarias, start=1):
        data = f'{ano:04d}{mes:02d}{dia:02d}'
        if info['properties'].get('fonte') != 'definitiva':
            raise ErroApagar(f'diária de {data}: fonte {info["properties"].get("fonte")!r}, o mês não podia ter sido '
                             f'juntado')
        esperado[f'fonte_{data}'] = info['properties']['fonte']
        esperado[f'versao_{data}'] = info['properties'].get('versao')
    sha = props.get('sha256_pendentes')
    if not isinstance(sha, str) or not _SHA.match(sha):
        raise ErroApagar(f'{nome}: sha256_pendentes ausente ou fora do formato ({sha!r})')
    sem = _sem_system(props)
    sem.pop('sha256_pendentes')
    if sem != esperado:
        dif = sorted(set(sem) ^ set(esperado)) + sorted(k for k in set(sem) & set(esperado) if sem[k] != esperado[k])
        raise ErroApagar(f'{nome}: propriedades diferentes das decididas: {dif[:5]}')
    inicio = _ms(datetime.date(ano, mes, 1))                                                       # TS-1
    fim = _ms(datetime.date(ano + (mes == 12), mes % 12 + 1, 1))
    if props.get('system:time_start') != inicio or props.get('system:time_end') != fim:
        raise ErroApagar(f'{nome}: datas {props.get("system:time_start")!r} a {props.get("system:time_end")!r}, '
                         f'esperado {inicio} a {fim} (TS-1)')

    mensal = ee.Image(pm)
    difs = [_diferenca(ee, mensal, img, _nomes_dia(ano, mes, dia)) for dia, (img, _) in enumerate(diarias, start=1)]
    _maximo_zero(ee, difs, grade, mensal.geometry(), f'mensal {nome} contra as diárias')
    return {'mes': f'{ano:04d}-{mes:02d}', 'dias': n, 'mensal': 'conferida'}


def lista_para_apagar(ano, mes):
    """Só as diárias SAB_V2_AAAA_MM_DD do mês, na coleção SAB_V2; nunca a mensal, o backup ou o SAB_V1."""
    n = _confere_mes(ano, mes)
    padrao = re.compile(rf'^{re.escape(COLECAO)}/SAB_V2_{ano:04d}_{mes:02d}_(\d\d)$')
    lista = [caminho_diaria(ano, mes, d) for d in range(1, n + 1)]
    for c in lista:
        if not padrao.match(c) or 'SAB_V1' in c or 'SAB_BACKUP' in c or c == caminho_mensal(ano, mes):
            raise ErroApagar(f'caminho fora das diárias do SAB_V2: {c!r}')
    return lista


def frase_de_confirmacao(ano, mes):
    _confere_mes(ano, mes)
    return f'APAGAR AS DIÁRIAS DE {caminho_mensal(ano, mes)}'


def apagar_diarias_ee(ee, ano, mes, confirmacao):
    """Refaz (i) e (ii) da AD-1 na hora e só então apaga, uma a uma, as diárias do mês. Recusa sem a frase exata do
    mês. Para na primeira falha e diz o que já foi apagado. Devolve a lista apagada."""
    _confere_mes(ano, mes)
    if not isinstance(confirmacao, str) or confirmacao != frase_de_confirmacao(ano, mes):
        raise ErroApagar('sem a frase de confirmação exata deste mês: nada apagado')
    conferir_backup_ee(ee, ano, mes)
    conferir_mensal_ee(ee, ano, mes)
    lista = lista_para_apagar(ano, mes)
    apagados = []
    for c in lista:
        try:
            ee.data.deleteAsset(c)
        except Exception as e:  # noqa: BLE001
            ultimo = apagados[-1].rsplit('/', 1)[1] if apagados else 'nenhum'
            raise ErroApagar(f'apagadas {len(apagados)} de {len(lista)} (última: {ultimo}); falhou em '
                             f'{c.rsplit("/", 1)[1]}: {e}') from None
        apagados.append(c)
    return apagados
