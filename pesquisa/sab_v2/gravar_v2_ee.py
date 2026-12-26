"""Adaptador do Earth Engine para gravar o SAB_V2 de 1961–2025 e fazer a cópia de segurança BK-2. COM A TRAVA LIGADA.

[21/12/2026] Item (14) do "pode" do responsável de 21/12/2026 23:25:54 UTC: "Adaptador do Earth Engine para a gravação de
1961–2025 e a cópia BK-2, com uma trava que impeça de gravar sem o meu "pode gravar"." E o item (16) de 23:41:05 UTC: "O
adaptador do Earth Engine entra com a trava ligada." Escrito depois do teste pesquisa/sab_v2/teste_gravar_v2_ee.py.
NADA AQUI FOI RODADO NO EARTH ENGINE, e este arquivo não é o "pode gravar".

A TRAVA. Toda função que escreve começa por exigir_pode_gravar(), antes de qualquer chamada ao Earth Engine ou ao bucket.
Ela recusa enquanto UMA das duas estiver faltando:
  1. TRAVA_LIGADA = True neste arquivo. Desligar é mudar o código: "pode" próprio, revisão do decisor-sab e commit;
  2. o arquivo AUTORIZACAO_GRAVAR_SAB_V2.json, nesta pasta, que não existe no repositório. Só vale esse caminho. Ele é criado
     com as palavras do responsável, que têm de começar por "pode gravar", e diz o destino (ENSAIO ou SAB_V2) e os anos. A cópia
     BK-2 pede as palavras próprias dela (palavras_copia; vazio = sem autorização para copiar).
  ⚠ A trava protege contra engano. Um programa que mude TRAVA_LIGADA na memória a desliga, como faz o teste, e isso também
  pede o "pode gravar".
O "pode gravar" do ensaio no SAB_SIM não vale para o SAB_V2. O código não apaga, não renomeia e não sobrescreve nada, e só
aceita três destinos: SAB_V2/SAB_V2_AAAA_MM, SAB_BACKUP_AAAA_V2/SAB_V2_AAAA_MM e SAB_SIM/SAB_V2_ENSAIO/SAB_V2_AAAA_MM.

O caminho de um mês (gravar_mes): a imagem mensal da montagem_v2.montar_mes (inteiros de 16 bits, já na forma decidida) →
dois GeoTIFF, um por tipo (uint16 e int16) → bucket → ingestão no Earth Engine (startIngestion, sem sobrescrever) → leitura
de volta e comparação com a entrada: bandas, ordem, tipos, grade, propriedades, datas e todos os pixels de todos os dias.
Depois, copiar_bk2: confere de novo a mensal, copyAsset e comparação da cópia com a original, no servidor. preparar_mes faz só os GeoTIFF e o
manifesto, na máquina, e funciona com a trava ligada.

Fontes (registro/SAB_V2_DECISOES.md): histórico até 2025 em imagem mensal (16/12 ~05h06), então a primeira gravação não tem
diárias; nomes e coleção (CL-1), cópia (BK-2) e datas (TS-1) de 16/12 ~16h25, com os caminhos do juntar_mes_ee.py; inteiros
copiados sem recodificar (CI-1); só 1961–2025 (21/12, 1065e27); grade 452 × 391 (TESTE_B9.md); 496 bandas couberam
(TESTE_BANDAS_496.md). Manifesto: página "Image manifest" do Earth Engine, lida em 22/12/2026 numa cópia de 17/11/2026 ("Only
Google Cloud Storage URIs are supported"). Bucket e faturamento: ESCALA_INTEIRO.md l.262-263 (lá, para COG).

DEPENDE DE ESCOLHA DO RESPONSÁVEL (o código não escolhe):
  (E-1) por onde os arquivos entram. A ingestão só aceita arquivo num bucket do Google Cloud Storage (gs://), que pede conta de
        faturamento ativa no projeto. enviar_gcs() está pronta, sem bucket definido; quem chama passa o nome.
  (E-2) a BK-2 fala da cópia das DIÁRIAS antes de juntar o mês, e o histórico não tem diárias. Aqui a cópia é a da imagem
        mensal, com o mesmo nome, na coleção SAB_BACKUP_AAAA_V2 do ano. Ela dobra o espaço da gravação: cerca de 44 GB viram
        cerca de 87 GB, com 151 GB livres (estimativa com a imagem de teste do SAB_V1, TESTE_BANDAS_496.md e COTA_EE.md).
Leituras declaradas (⚠):
  ⚠ a linha 0 da matriz é a do norte e a coluna 0 é a do oeste, como na grade do SAB_V1;
  ⚠ o ausente reservado (65535 ou −32768) vai como missingData e volta como máscara; valor reservado sem máscara é recusado; na
    leitura de volta, a máscara vira −99999, fora das duas faixas de 16 bits, para não se confundir com o reservado;
  ⚠ pirâmide MEAN, como no teste B9;
  ⚠ a coleção do ensaio (SAB_SIM/SAB_V2_ENSAIO) não tem nome decidido;
  ⚠ a folga de cota pedida antes de cada mês (10 assets e duas vezes o tamanho cru do mês) é só uma proteção do código;
  ⚠ nenhum tempo foi medido: nem a ingestão, nem a leitura de volta (cerca de 11,3 MB por dia, 28 a 31 pedidos por mês);
  ⚠ origin, crs e crs_transform de uma imagem INGERIDA não foram vistos (o B9 e o teste de 496 bandas exportaram): fica para o
    ensaio; se vierem de outro jeito, o código recusa;
  ⚠ o ensaio no SAB_SIM não exercita a cópia: copiar_bk2 só aceita o SAB_V2;
  ⚠ depois de uma falha, os arquivos do bucket têm de ser apagados pelo responsável antes de repetir o mês (nada é sobrescrito).
Precisa de numpy e rasterio. O módulo não inicializa o Earth Engine: recebe o ee de quem chama.
"""
import calendar
import datetime
import json
import os
import re
import time
import uuid

import numpy as np

from apagar_diarias_ee import ErroApagar, _diferenca, _maximo_zero
from brdwgd_d39 import AVISO_DE_FONTES, AVISO_DO_SUL
from decodificacao_v2 import CODIFICACAO, TABELA, ErroDecodificacao, _confere
from juntar_mes_ee import COLECAO, PROJETO, _ms, _tipo_ee, caminho_backup, caminho_mensal
from juntar_mes_v2 import ErroJuntar

__all__ = ['TRAVA_LIGADA', 'AUTORIZACAO', 'ErroGravar', 'exigir_pode_gravar', 'caminho_destino', 'caminho_copia',
           'preparar_mes', 'gravar_mes', 'conferir_gravada', 'copiar_bk2', 'conferir_copia', 'enviar_gcs']

TRAVA_LIGADA = True
AUTORIZACAO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AUTORIZACAO_GRAVAR_SAB_V2.json')
CAMPOS_AUTORIZACAO = {'destino', 'anos', 'palavras', 'palavras_copia', 'quando_utc'}
SEM_DADO = -99999                      # fora das faixas de int16 e uint16: o reservado gravado como dado não passa por máscara
ANO_INICIAL, ANO_FINAL = 1961, 2025
ENSAIO = f'{PROJETO}/SAB_SIM/SAB_V2_ENSAIO'
LARGURA, ALTURA = 452, 391                                                               # TESTE_B9.md
TRANSFORM = (0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338)
FIM = {'COMPLETED', 'SUCCEEDED'}
RUIM = {'FAILED', 'CANCELLED', 'CANCELLING', 'CANCEL_REQUESTED'}
_SHA = re.compile(r'^[0-9a-f]{64}$')
_UTC = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$')


class ErroGravar(Exception):
    """Toda recusa ou divergência do adaptador."""


# ------------------------------------------------------------------------------------------------ trava e destinos
def _comeca_por_pode_gravar(x):
    return isinstance(x, str) and x.strip().lower().startswith('pode gravar')


def exigir_pode_gravar(destino, ano, copia):
    """A trava. Levanta ErroGravar antes de qualquer escrita se faltar uma das duas condições do cabeçalho."""
    if TRAVA_LIGADA is not False:
        raise ErroGravar('trava ligada: nada grava sem o "pode gravar" do responsável')
    try:
        with open(AUTORIZACAO, encoding='utf-8') as f:
            a = json.load(f)
    except (OSError, ValueError, TypeError) as e:
        raise ErroGravar(f'sem arquivo de autorização legível ({type(e).__name__})') from None
    if not isinstance(a, dict) or set(a) != CAMPOS_AUTORIZACAO:
        raise ErroGravar(f'autorização com campos diferentes de {sorted(CAMPOS_AUTORIZACAO)}')
    if not _comeca_por_pode_gravar(a['palavras']):
        raise ErroGravar('as palavras da autorização não começam por "pode gravar"')
    if a['destino'] != destino or destino not in ('SAB_V2', 'ENSAIO'):
        raise ErroGravar(f'autorização para {a["destino"]!r}, pedido {destino!r}')
    anos = a['anos']
    if not isinstance(anos, list) or len(anos) != 2 or not all(type(x) is int for x in anos) \
            or not ANO_INICIAL <= anos[0] <= anos[1] <= ANO_FINAL or type(ano) is not int \
            or not anos[0] <= ano <= anos[1]:
        raise ErroGravar(f'ano {ano!r} fora da autorização {anos!r} (só {ANO_INICIAL} a {ANO_FINAL})')
    if not _UTC.match(str(a['quando_utc'])):
        raise ErroGravar('quando_utc fora de AAAA-MM-DDTHH:MM:SSZ')
    if copia and not _comeca_por_pode_gravar(a['palavras_copia']):
        raise ErroGravar('a autorização não vale para a cópia BK-2')
    return a


def _confere_mes(ano, mes):
    if type(ano) is not int or type(mes) is not int or not ANO_INICIAL <= ano <= ANO_FINAL or not 1 <= mes <= 12:
        raise ErroGravar(f'ano {ano!r} ou mês {mes!r} fora de {ANO_INICIAL}–{ANO_FINAL}')
    return calendar.monthrange(ano, mes)[1]


def caminho_destino(destino, ano, mes):
    _confere_mes(ano, mes)
    if destino == 'SAB_V2':
        return caminho_mensal(ano, mes)                                                  # CL-1
    if destino == 'ENSAIO':
        return f'{ENSAIO}/SAB_V2_{ano:04d}_{mes:02d}'
    raise ErroGravar(f'destino {destino!r}: só SAB_V2 ou ENSAIO')


def caminho_copia(ano, mes):
    _confere_mes(ano, mes)
    return f'{caminho_backup(ano, mes, 1).rsplit("/", 1)[0]}/SAB_V2_{ano:04d}_{mes:02d}'    # BK-2, na mensal (E-2)


def _iso(d):
    return f'{d.isoformat()}T00:00:00Z'


def _periodo(ano, mes):
    return datetime.date(ano, mes, 1), datetime.date(ano + (mes == 12), mes % 12 + 1, 1)    # TS-1


# ------------------------------------------------------------------------------------------------ na máquina, sem gravar
VERSAO = 'V2.0'                                          # [25/12/2026] VR-1 (D39): a primeira gravação, 1961 a 2025


def _confere_mensal(img):
    """A mensal que sai da montagem_v2.montar_mes: id, bandas na ordem, tipos, forma, ausente e propriedades."""
    m = re.match(r'^SAB_V2_(\d{4})_(\d{2})$', getattr(img, 'id', '') or '')
    if not m:
        raise ErroGravar(f'id {getattr(img, "id", None)!r} fora de SAB_V2_AAAA_MM')
    ano, mes = int(m.group(1)), int(m.group(2))
    n = _confere_mes(ano, mes)
    try:
        _confere(img)                                                                       # tipos, faixas e TABELA
    except ErroDecodificacao as e:
        raise ErroGravar(f'{img.id}: {e}') from None
    dias = [f'{ano:04d}{mes:02d}{d:02d}' for d in range(1, n + 1)]
    if list(img.bandas) != [f'{c}_{d}' for d in dias for c in TABELA]:
        raise ErroGravar(f'{img.id}: bandas diferentes de dia a dia e, em cada dia, a ordem da TABELA')
    esperadas = {'codificacao', 'sha256_pendentes'} | {f'{q}_{c}' for q in ('escala', 'desloc', 'units') for c in TABELA} \
        | {f'{q}_{d}' for q in ('fonte', 'versao') for d in dias}
    if img.props.get('aviso_u2') == AVISO_DO_SUL:                       # nº 407: opcional, e só com este texto
        esperadas |= {'aviso_u2'}
    if img.props.get('aviso_fontes') == AVISO_DE_FONTES:                # ET-1: opcional, e só com este texto
        esperadas |= {'aviso_fontes'}
    if set(img.props) != esperadas or img.props['codificacao'] != CODIFICACAO:
        raise ErroGravar(f'{img.id}: propriedades diferentes das decididas: {sorted(set(img.props) ^ esperadas)[:5]}')
    outras = sorted({repr(img.props[f'versao_{d}']) for d in dias if img.props[f'versao_{d}'] != VERSAO})
    if outras:
        raise ErroGravar(f'{img.id}: versao tem de ser escrita exatamente "{VERSAO}" (VR-1); veio {", ".join(outras[:3])}')
    if any(img.props[f'fonte_{d}'] != 'definitiva' for d in dias) or not _SHA.match(str(img.props['sha256_pendentes'])):
        raise ErroGravar(f'{img.id}: dia sem a fonte definitiva ou sha256_pendentes fora do formato')
    for nome, (_tipo, mat) in img.bandas.items():
        q, aus = np.ma.asarray(mat), TABELA[nome.split('_')[0]]['ausente']
        if q.shape != (ALTURA, LARGURA):
            raise ErroGravar(f'{nome}: forma {q.shape}, a grade é {(ALTURA, LARGURA)}')
        if (q.compressed() == aus).any():
            raise ErroGravar(f'{nome}: valor reservado de ausente ({aus}) num pixel com dado')
    return ano, mes


def _cheia(img, nome):
    """A banda no tipo da TABELA, com o ausente reservado onde não há dado."""
    t = TABELA[nome.split('_')[0]]
    return np.ma.asarray(img.bandas[nome][1]).filled(t['ausente']).astype(t['tipo'])


def _tiff(img, nomes, tipo, caminho):
    """Um GeoTIFF com as bandas de um tipo, relido e comparado com a entrada."""
    import rasterio
    from rasterio.transform import Affine
    aus = {TABELA[n.split('_')[0]]['ausente'] for n in nomes}.pop()
    with rasterio.open(caminho, 'w', driver='GTiff', width=LARGURA, height=ALTURA, count=len(nomes), dtype=tipo,
                       crs='EPSG:4326', transform=Affine(*TRANSFORM), nodata=aus, compress='deflate', predictor=2,
                       tiled=True, blockxsize=256, blockysize=256, interleave='band') as s:
        for k, n in enumerate(nomes, 1):
            s.write(_cheia(img, n), k)
    with rasterio.open(caminho) as s:
        if tuple(s.transform)[:6] != TRANSFORM or s.count != len(nomes):
            raise ErroGravar(f'{os.path.basename(caminho)}: grade ou número de bandas diferente depois de gravar')
        for k, n in enumerate(nomes, 1):
            if not np.array_equal(s.read(k), _cheia(img, n)):
                raise ErroGravar(f'{os.path.basename(caminho)}: {n} diferente depois de gravar')


def preparar_mes(img, destino, pasta):
    """Só na máquina, com a trava ligada ou não: confere a mensal, faz os dois GeoTIFF e o manifesto (com o nome local no
    lugar do endereço). Devolve (manifesto, [{'tipo', 'local', 'objeto', 'nomes'}])."""
    ano, mes = _confere_mensal(img)
    nome = caminho_destino(destino, ano, mes)
    arqs, onde = [], {}
    for tipo in ('uint16', 'int16'):
        nomes = [n for n in img.bandas if TABELA[n.split('_')[0]]['tipo'] == tipo]
        local = os.path.join(pasta, f'{img.id}_{tipo}.tif')
        _tiff(img, nomes, tipo, local)
        arqs.append({'tipo': tipo, 'local': local, 'objeto': f'{destino}/{img.id}_{tipo}.tif', 'nomes': nomes})
        onde.update({n: (tipo, k) for k, n in enumerate(nomes)})
    ini, fim = _periodo(ano, mes)
    manifesto = {
        'name': nome,
        'tilesets': [{'id': a['tipo'], 'sources': [{'uris': [a['local']]}]} for a in arqs],
        'bands': [{'id': n, 'tilesetId': onde[n][0], 'tilesetBandIndex': onde[n][1], 'pyramidingPolicy': 'MEAN',
                   'missingData': {'values': [TABELA[n.split('_')[0]]['ausente']]}} for n in img.bandas],
        'startTime': _iso(ini), 'endTime': _iso(fim), 'properties': dict(img.props)}
    return manifesto, arqs


# ------------------------------------------------------------------------------------------------ leitura do Earth Engine
def _existe(ee, caminho):
    try:
        return ee.data.getAsset(caminho)
    except Exception as e:  # noqa: BLE001
        if any(t in str(e).lower() for t in ('not found', 'does not exist')):    # as duas frases já vistas nos registros
            return None
        raise ErroGravar(f'{caminho}: não foi possível saber se existe ({e})') from None


def _confere_cota(ee, bytes_do_mes):
    try:
        q = ee.data.getAssetRootQuota(PROJETO)
        livres = [int(q[k]['limit']) - int(q[k]['usage']) for k in ('asset_count', 'asset_size')]
    except Exception as e:  # noqa: BLE001
        raise ErroGravar(f'cota não lida ({e})') from None
    if livres[0] < 10 or livres[1] < 2 * bytes_do_mes:
        raise ErroGravar(f'cota curta: {livres[0]} assets e {livres[1] / 1e9:.2f} GB livres')


def _info(ee, caminho):
    try:
        info = ee.Image(caminho).getInfo()
    except Exception as e:  # noqa: BLE001
        raise ErroGravar(f'{caminho}: não foi possível ler ({e})') from None
    if not isinstance(info, dict) or info.get('id') != caminho or not isinstance(info.get('bands'), list) \
            or not isinstance(info.get('properties'), dict):
        raise ErroGravar(f'{caminho}: resposta ilegível do Earth Engine')
    return info


def conferir_gravada(ee, img, caminho):
    """Só lê: a imagem gravada contra a mensal da montagem, com todos os pixels de todos os dias."""
    ano, mes = _confere_mensal(img)
    info = _info(ee, caminho)
    if [b.get('id') for b in info['bands']] != list(img.bandas):
        raise ErroGravar(f'{caminho}: bandas ou ordem diferentes')
    for b in info['bands']:
        try:
            tipo = _tipo_ee(b['id'], b.get('data_type'), caminho)
        except ErroJuntar as e:
            raise ErroGravar(str(e)) from None
        if tipo != TABELA[b['id'].split('_')[0]]['tipo']:
            raise ErroGravar(f'{caminho}: {b["id"]} gravada como {tipo}')
        t = b.get('crs_transform') or []
        if b.get('crs') != 'EPSG:4326' or list(b.get('dimensions') or []) != [LARGURA, ALTURA] or len(t) != 6 \
                or b.get('origin') not in (None, [0, 0]) or max(abs(x - y) for x, y in zip(t, TRANSFORM)) > 1e-9:
            raise ErroGravar(f'{caminho}: {b["id"]} com grade diferente ({b.get("dimensions")}, {t})')
    props = info['properties']
    if {k: v for k, v in props.items() if not k.startswith('system:')} != dict(img.props):
        raise ErroGravar(f'{caminho}: propriedades diferentes das da montagem')
    ini, fim = _periodo(ano, mes)
    if (props.get('system:time_start'), props.get('system:time_end')) != (_ms(ini), _ms(fim)):
        raise ErroGravar(f'{caminho}: datas diferentes da TS-1')
    grade = {'dimensions': {'width': LARGURA, 'height': ALTURA}, 'crsCode': 'EPSG:4326',
             'affineTransform': dict(zip(('scaleX', 'shearX', 'translateX', 'shearY', 'scaleY', 'translateY'), TRANSFORM))}
    n = calendar.monthrange(ano, mes)[1]
    lida = ee.Image(caminho)
    for d in range(1, n + 1):
        nomes = [f'{c}_{ano:04d}{mes:02d}{d:02d}' for c in TABELA]
        dia = lida.select(nomes).toInt32().unmask(SEM_DADO, False)          # False: também fora da pegada da imagem
        try:
            px = ee.data.computePixels({'expression': dia, 'fileFormat': 'NUMPY_NDARRAY', 'grid': grade})
        except Exception as e:  # noqa: BLE001
            raise ErroGravar(f'{caminho}: dia {d:02d} não foi lido de volta ({e})') from None
        for nome in nomes:
            certo = np.ma.asarray(img.bandas[nome][1]).astype('i8').filled(SEM_DADO)
            if not np.array_equal(np.asarray(px[nome]).astype('i8'), certo):
                raise ErroGravar(f'{caminho}: {nome} com pixel ou máscara diferente da montagem')
    return {'imagem': caminho, 'dias': n, 'conferida': True}


def conferir_copia(ee, ano, mes):
    """Só lê: a cópia BK-2 da mensal contra a original (bandas, tipos, grade, propriedades, datas e pixels)."""
    n = _confere_mes(ano, mes)
    a, b = caminho_mensal(ano, mes), caminho_copia(ano, mes)
    ia, ib = _info(ee, a), _info(ee, b)

    def limpas(p):
        return {k: v for k, v in p.items() if not k.startswith('system:') or k in ('system:time_start', 'system:time_end')}
    if ia['bands'] != ib['bands'] or limpas(ia['properties']) != limpas(ib['properties']):
        raise ErroGravar(f'{b}: bandas, grade, propriedades ou datas diferentes das da original')
    x, y = ee.Image(a), ee.Image(b)
    p = ia['bands'][0]
    try:
        for d in range(1, n + 1):                                   # um pedido por dia: 16 bandas, a grade inteira
            nomes = [f'{c}_{ano:04d}{mes:02d}{d:02d}' for c in TABELA]
            _maximo_zero(ee, [_diferenca(ee, x, y, nomes)], (p['dimensions'], p['crs'], p['crs_transform'], None),
                         x.geometry(), f'cópia de {ano:04d}-{mes:02d}, dia {d:02d}')
    except ErroApagar as e:
        raise ErroGravar(str(e)) from None
    return {'imagem': b, 'dias': n, 'conferida': True}


# ------------------------------------------------------------------------------------------------ o que escreve
def _criar_colecao(ee, colecao, destino, ano, copia):
    exigir_pode_gravar(destino, ano, copia)
    if colecao not in (COLECAO, ENSAIO, caminho_copia(ano, 1).rsplit('/', 1)[0]):
        raise ErroGravar(f'coleção {colecao!r} fora das três permitidas')
    if _existe(ee, colecao) is None:
        ee.data.createAsset({'type': 'IMAGE_COLLECTION'}, colecao)


def enviar_gcs(cliente, balde, destino, ano):
    """Função de envio para um bucket do Google Cloud Storage (cliente = google.cloud.storage.Client). Não cria nem apaga
    bucket, e não sobrescreve objeto. Apagar os arquivos do bucket depois da conferência fica com o responsável (E-1)."""
    exigir_pode_gravar(destino, ano, False)

    def enviar(local, objeto):
        exigir_pode_gravar(destino, ano, False)
        cliente.bucket(balde).blob(objeto).upload_from_filename(local, if_generation_match=0)
        return f'gs://{balde}/{objeto}'
    return enviar


def _esperar(ee, tarefa, espera, limite):
    t0 = time.time()
    while True:
        try:
            s = ee.data.getTaskStatus(tarefa)[0]
        except Exception as e:  # noqa: BLE001  (falha de rede não derruba a espera; o limite de tempo encerra)
            s = {'state': f'não lido ({e})'}
        if s.get('state') in FIM:
            return
        if s.get('state') in RUIM:
            raise ErroGravar(f'a ingestão terminou em {s["state"]}: {s.get("error_message", "sem mensagem")}')
        if time.time() - t0 > limite:
            raise ErroGravar(f'a ingestão {tarefa} não terminou em {limite} s; ela continua no Earth Engine: confira antes '
                             f'de repetir o mês (último estado: {s.get("state")})')
        time.sleep(espera)


def gravar_mes(ee, img, destino, enviar, pasta, espera=30, limite=4 * 3600):
    """Grava uma mensal nova e a confere inteira. Recusa mês que já existe. Se a conferência falhar, levanta ErroGravar e
    deixa a imagem onde está, sem apagar: quem decide o que fazer com ela é o responsável."""
    exigir_pode_gravar(destino, int(img.id[7:11]) if str(getattr(img, 'id', ''))[7:11].isdigit() else None, False)
    ano, mes = _confere_mensal(img)
    caminho = caminho_destino(destino, ano, mes)
    if _existe(ee, caminho) is not None:
        raise ErroGravar(f'{caminho} já existe: nada foi gravado')
    _confere_cota(ee, 2 * ALTURA * LARGURA * len(img.bandas))
    try:
        manifesto, arqs = preparar_mes(img, destino, pasta)
        for ts, a in zip(manifesto['tilesets'], arqs):
            uri = enviar(a['local'], a['objeto'])
            if not isinstance(uri, str) or not uri.startswith('gs://'):
                raise ErroGravar(f'endereço {uri!r}: a ingestão só aceita gs://')
            ts['sources'][0]['uris'] = [uri]
        _criar_colecao(ee, caminho.rsplit('/', 1)[0], destino, ano, False)
        r = ee.data.startIngestion(str(uuid.uuid4()), manifesto, allow_overwrite=False)
        _esperar(ee, r['id'], espera, limite)
    finally:
        for tipo in ('uint16', 'int16'):
            local = os.path.join(pasta, f'{img.id}_{tipo}.tif')
            if os.path.isfile(local):
                os.remove(local)
    return conferir_gravada(ee, img, caminho)


def copiar_bk2(ee, img):
    """Cópia de segurança da mensal gravada no SAB_V2: confere a gravada contra a montagem (img), copia por copyAsset, sem
    sobrescrever, e confere a cópia."""
    exigir_pode_gravar('SAB_V2', int(img.id[7:11]) if str(getattr(img, 'id', ''))[7:11].isdigit() else None, True)
    ano, mes = _confere_mensal(img)
    a, b = caminho_mensal(ano, mes), caminho_copia(ano, mes)
    if _existe(ee, b) is not None:
        raise ErroGravar(f'{b} já existe: nada foi copiado')
    conferir_gravada(ee, img, a)
    _confere_cota(ee, 2 * ALTURA * LARGURA * len(img.bandas))
    _criar_colecao(ee, b.rsplit('/', 1)[0], 'SAB_V2', ano, True)
    ee.data.copyAsset(a, b, False)
    return conferir_copia(ee, ano, mes)
