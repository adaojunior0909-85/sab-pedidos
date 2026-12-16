# [16/12/2026] Adaptador do Earth Engine da função de juntar o mês do SAB_V2: lê as diárias SAB_V2_AAAA_MM_DD da coleção
# do SAB_V2, confere tudo e MONTA (sem exportar) a imagem mensal SAB_V2_AAAA_MM.
# Só leitura (getInfo das diárias). Não grava, não faz cópia de segurança, não apaga, não renomeia; quem chama decide o
# que fazer com a imagem montada, e cada passo desses pede "pode" próprio (regra 3).
# Escrito DEPOIS do teste (regra 5): pesquisa/sab_v2/teste_juntar_mes_ee.py.
#
# Fontes (registro/SAB_V2_DECISOES.md, topo):
#  - 16/12 ~16h25 (commit 2350d8cb):
#    (CL-1) uma ImageCollection projects/clima-492922/assets/SAB_V2 com as mensais SAB_V2_AAAA_MM e as diárias
#           SAB_V2_AAAA_MM_DD;
#    (BK-2) cópia de segurança das diárias numa ImageCollection por ano na raiz, SAB_BACKUP_AAAA_V2, mesmos nomes, por
#           cópia de ativo, guardada até o responsável liberar (aqui só o nome; a cópia não é feita por este módulo);
#    (TS-1) diária: system:time_start no dia 00:00 UTC e system:time_end no dia seguinte 00:00 UTC; mensal:
#           system:time_start no dia 1 00:00 UTC e system:time_end no dia 1 do mês seguinte 00:00 UTC;
#    (SX-1) o adaptador tira as system:* só de leitura antes da função pura, confere o time_start da diária contra a
#           data do nome e põe ele mesmo as datas da mensal; a juntar_mes_v2.py não muda.
#  - A função pura pesquisa/sab_v2/juntar_mes_v2.py (commit 7625ca41) faz as mesmas conferências de sempre (dias do mês
#    civil, 16 bandas <curto>_AAAAMMDD, tipo e propriedades da TABELA, fonte 'definitiva', sha256_pendentes) sobre
#    imagens-espelho com o tipo de cada banda lido do Earth Engine; as propriedades da mensal saem dela.
#  - Teste de 496 bandas (pesquisa/sab_v2/d39_teste_bandas_496.py, COUBE): a imagem é montada com
#    ImageCollection.fromImages(...).toBands().rename(nomes), sem cadeia longa de junção de bandas (erro de recursão).
#  - Regra 3: a coleção é fixa (CL-1); este módulo não aceita outra e nunca lê o SAB_V1.
#
# Leitura do código, sem decisão: o Earth Engine não guarda int16/uint16 pelo nome; o tipo de cada banda é lido do
# data_type do getInfo (PixelType 'int' com min e max exatos de int16 ou de uint16); qualquer outro tipo é recusado.
# A grade (dimensions, crs, crs_transform e origin) tem de ser a mesma em todas as bandas de todos os dias; esta função não
# a compara com a do SAB_V1 (não lê o SAB_V1).
# NÃO decide nem faz: apagar as diárias depois de juntar (pendente, com "pode" próprio), a gravação, a cópia de
# segurança e onde ficam os avisos dos pontos pendentes.
import calendar
import datetime

import numpy as np

from decodificacao_v2 import TABELA, Imagem
from juntar_mes_v2 import juntar_mes, ErroJuntar

__all__ = ['COLECAO', 'caminho_diaria', 'caminho_mensal', 'caminho_backup', 'montar_mes_ee', 'ErroJuntar']

PROJETO = 'projects/clima-492922/assets'
COLECAO = f'{PROJETO}/SAB_V2'                                       # CL-1

_FAIXA = {'uint16': (0, 65535), 'int16': (-32768, 32767)}


def caminho_diaria(ano, mes, dia):
    return f'{COLECAO}/SAB_V2_{ano:04d}_{mes:02d}_{dia:02d}'          # CL-1


def caminho_mensal(ano, mes):
    return f'{COLECAO}/SAB_V2_{ano:04d}_{mes:02d}'                    # CL-1


def caminho_backup(ano, mes, dia):
    return f'{PROJETO}/SAB_BACKUP_{ano:04d}_V2/SAB_V2_{ano:04d}_{mes:02d}_{dia:02d}'   # BK-2 (só o nome)


def _ms(data):
    return int(datetime.datetime(data.year, data.month, data.day, tzinfo=datetime.timezone.utc).timestamp() * 1000)


def _inteiro(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _tipo_ee(nome_banda, data_type, onde):
    """PixelType do getInfo -> 'int16' ou 'uint16', ou ErroJuntar."""
    if not isinstance(data_type, dict) or data_type.get('type') != 'PixelType' or data_type.get('precision') != 'int':
        raise ErroJuntar(f'{onde}: banda {nome_banda!r} com tipo {data_type!r}, só inteiro de 16 bits')
    faixa = (data_type.get('min'), data_type.get('max'))
    for tipo, f in _FAIXA.items():
        if faixa == f and all(_inteiro(x) for x in faixa):
            return tipo
    raise ErroJuntar(f'{onde}: banda {nome_banda!r} com faixa {faixa}, só int16 ou uint16')


def _le_diaria(ee, ano, mes, dia, grade):
    """getInfo da diária; confere datas (TS-1), grade e tipos; devolve (ee.Image, imagem-espelho para a função pura)."""
    caminho = caminho_diaria(ano, mes, dia)
    nome = caminho.rsplit('/', 1)[1]
    img = ee.Image(caminho)
    try:
        info = img.getInfo()
    except Exception as e:  # noqa: BLE001  (o Earth Engine levanta EEException; ativo ausente, sem acesso...)
        raise ErroJuntar(f'{nome}: não foi possível ler ({e})') from None
    if not isinstance(info, dict) or info.get('id') != caminho:
        raise ErroJuntar(f'{nome}: o Earth Engine devolveu {info.get("id") if isinstance(info, dict) else info!r}')
    props = info.get('properties')
    bandas = info.get('bands')
    if not isinstance(props, dict) or not isinstance(bandas, list):
        raise ErroJuntar(f'{nome}: getInfo sem properties ou bands')

    data = datetime.date(ano, mes, dia)                                               # TS-1 e SX-1
    inicio, fim = props.get('system:time_start'), props.get('system:time_end')
    if not _inteiro(inicio) or inicio != _ms(data):
        raise ErroJuntar(f'{nome}: system:time_start {inicio!r}, esperado {_ms(data)} ({data} 00:00 UTC)')
    seguinte = data + datetime.timedelta(days=1)
    if not _inteiro(fim) or fim != _ms(seguinte):
        raise ErroJuntar(f'{nome}: system:time_end {fim!r}, esperado {_ms(seguinte)} ({seguinte} 00:00 UTC)')
    sem_system = {k: v for k, v in props.items() if not (isinstance(k, str) and k.startswith('system:'))}   # SX-1

    espelho = {}
    for b in bandas:
        if not isinstance(b, dict) or not isinstance(b.get('id'), str):
            raise ErroJuntar(f'{nome}: banda ilegível no getInfo')
        if b['id'] in espelho:
            raise ErroJuntar(f'{nome}: banda {b["id"]!r} repetida')
        forma = (b.get('dimensions'), b.get('crs'), b.get('crs_transform'), b.get('origin'))
        if grade[0] is None:
            grade[0] = forma
        elif forma != grade[0]:
            raise ErroJuntar(f'{nome}: banda {b["id"]!r} com grade {forma}, as outras têm {grade[0]}')
        tipo = _tipo_ee(b['id'], b.get('data_type'), nome)
        # Espelho de um pixel no tipo lido do Earth Engine: a função pura confere tipo, nomes e propriedades.
        espelho[b['id']] = (tipo, np.ma.MaskedArray(np.zeros(1, dtype=tipo), mask=[False]))
    return img, Imagem(id=nome, props=sem_system, bandas=espelho)


def montar_mes_ee(ee, ano, mes, caminho_pendentes):
    """Lê e confere as diárias do mês civil inteiro e devolve (imagem_ee, props, nomes): a mensal montada (não
    exportada), as propriedades que ela leva e as bandas em ordem. Recusa (ErroJuntar) o mesmo que a juntar_mes_v2.py
    e ainda: diária ausente ou ilegível, datas fora da TS-1, banda que não é int16/uint16, grade diferente."""
    if not _inteiro(ano) or not _inteiro(mes) or not 1 <= mes <= 12 or not 1 <= ano <= 9999:
        raise ErroJuntar(f'ano {ano!r} ou mês {mes!r} inválido')
    n = calendar.monthrange(ano, mes)[1]
    grade = [None]
    lidas, espelhos = [], []
    for dia in range(1, n + 1):
        img, esp = _le_diaria(ee, ano, mes, dia, grade)
        lidas.append(img)
        espelhos.append(esp)

    junta = juntar_mes(espelhos, ano, mes, caminho_pendentes)       # as mesmas conferências; props da mensal
    nomes = list(junta.bandas)
    por_dia = [[f'{c}_{ano:04d}{mes:02d}{d:02d}' for c in TABELA] for d in range(1, n + 1)]
    if nomes != [x for dia in por_dia for x in dia]:
        raise ErroJuntar('ordem das bandas diferente de dia a dia e, em cada dia, a ordem da TABELA')

    props = dict(junta.props)
    props['system:time_start'] = _ms(datetime.date(ano, mes, 1))                       # TS-1 e SX-1
    seguinte = datetime.date(ano + (mes == 12), mes % 12 + 1, 1)
    props['system:time_end'] = _ms(seguinte)

    # Sem cadeia longa de junção de bandas: uma coleção com as 31 (ou menos) diárias, cada uma com as 16 bandas na ordem
    # da TABELA; toBands() concatena na ordem da coleção e põe prefixos, que o rename troca pelos nomes decididos.
    selecionadas = [img.select(sel) for img, sel in zip(lidas, por_dia)]
    mensal = ee.ImageCollection.fromImages(selecionadas).toBands().rename(nomes).set(props)
    return mensal, props, nomes
