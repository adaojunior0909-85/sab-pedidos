"""Teste da gravação sem bucket: números INVENTADOS vão a uma tabela temporária do BigQuery e voltam pelo Earth Engine.

[26/12/2026] "Pode testar o BigQuery" do responsável (cartão no chat do projeto, 22:25:57 UTC). O que ele autorizou: criar e
apagar só tabelas temporárias, com a credencial do projeto; se houver conta de cobrança, parar e avisar; nada é gravado no
Earth Engine. Não é o "pode gravar" do V2. Fica fora de pesquisa/sab_v2 para não mudar o SHA do código da fase 1.

  python3 teste_bigquery.py conferir   só lê: acessos da credencial, conta de cobrança, APIs do BigQuery
  python3 teste_bigquery.py testar     confere de novo e só então roda a tabela pequena e a de um mês

Códigos de saída: 0 passou; 1 falhou; 4 parou por uma condição (cobrança, sem como saber, API desligada). Em qualquer saída o
LOG é público: não mostra credencial, conta de cobrança nem e-mail. Leituras no Earth Engine: uma por vez, com computePixels.
O programa só apaga as tabelas, e o conjunto temporário que as contém, criados por ele nesta execução, também quando é
interrompido. Se ainda assim cair antes, as tabelas expiram em 24 horas; o conjunto vazio não expira, e o LOG mostra o nome.
"""
import datetime
import gzip
import json
import os
import re
import signal
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sab_v2'))
from decodificacao_v2 import TABELA  # noqa: E402

PROJETO = 'clima-492922'
LARGURA, ALTURA = 452, 391                                                       # as mesmas de gravar_v2_ee.py
TRANSFORM = (0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338)
CREDENCIAL = os.path.expanduser('~/.config/earthengine/credentials')
APIS = ('bigquery.googleapis.com', 'bigquerystorage.googleapis.com')
FORA = -99999
HORAS = 24
FAIXA = {'uint16': (0, 65535), 'int16': (-32768, 32767)}


class Parou(Exception):
    """Condição em que o responsável mandou parar, ou que depende dele."""


class Falhou(Exception):
    """O teste rodou e não passou."""


# ---------------------------------------------------------------------------------------------- números inventados
def dias_do_mes(n):
    return [f'202001{d:02d}' for d in range(1, n + 1)]


def inventa(n_dias, passo=1, semente=20261226):
    """(linhas, colunas, {banda: inteiros com o ausente reservado}). Um 'país' oval com cerca de 70 mil pixels; cada banda tem
    os seus próprios ausentes e leva os dois extremos da faixa do seu tipo, sem o valor reservado."""
    r = np.random.default_rng(semente)
    y, x = np.mgrid[0:ALTURA, 0:LARGURA]
    pais = ((x - 226) / 199) ** 2 + ((y - 195) / 113) ** 2 <= 1
    pais[0, 0] = pais[0, -1] = pais[-1, 0] = pais[-1, -1] = True                  # os quatro cantos pegam grade trocada
    lin, col = (v[::passo] for v in np.nonzero(pais))
    bandas = {}
    for d in dias_do_mes(n_dias):
        for c, t in TABELA.items():
            lo, hi = FAIXA[t['tipo']]
            v = r.integers(lo, hi + 1, lin.size)
            v[v == t['ausente']] = 0
            livres = [k for k in (lo, lo + 1, hi - 1, hi) if k != t['ausente']]
            v[r.random(lin.size) < r.uniform(0.0, 0.02)] = t['ausente']
            v[r.choice(lin.size, len(livres), replace=False)] = livres
            bandas[f'{c}_{d}'] = v.astype('i8')
    return lin, col, bandas


def centro(lin, col):
    return TRANSFORM[2] + (col + 0.5) * TRANSFORM[0], TRANSFORM[5] + (lin + 0.5) * TRANSFORM[4]


def matriz(lin, col, valores, ausente):
    """A grade inteira como tem de voltar: FORA onde não há pixel ou onde o valor é o ausente reservado."""
    m = np.full((ALTURA, LARGURA), FORA, 'i8')
    m[lin, col] = np.where(valores == ausente, FORA, valores)
    return m


def escreve_csv(caminho, lin, col, bandas):
    import pyarrow as pa
    from pyarrow import csv
    lon, lat = centro(lin, col)
    geo = [f'POINT({a:.12f} {b:.12f})' for a, b in zip(lon, lat)]
    with gzip.open(caminho, 'wb', compresslevel=1) as f:
        csv.write_csv(pa.table({'geo': geo, **bandas}), f)


def compara(nomes, certas, lidas):
    """Número de pixels diferentes por banda (só as que têm algum)."""
    ruins = {}
    for n in nomes:
        a = np.asarray(lidas[n])
        k = ALTURA * LARGURA if a.shape != (ALTURA, LARGURA) else int((a.astype('i8') != certas[n]).sum())
        if k:
            ruins[n] = k
    return ruins


# ---------------------------------------------------------------------------------------------- conferência, só leitura
def le_credencial():
    from ee import oauth
    from google.oauth2.credentials import Credentials
    with open(CREDENCIAL, encoding='utf-8') as f:
        c = json.load(f)
    return Credentials(None, refresh_token=c['refresh_token'], token_uri='https://oauth2.googleapis.com/token',
                       client_id=c.get('client_id') or oauth.CLIENT_ID,
                       client_secret=c.get('client_secret') or oauth.CLIENT_SECRET, quota_project_id=PROJETO)


def _motivo(r):
    """Só o código e o motivo curto do Google: a mensagem inteira pode trazer dado da conta."""
    try:
        e = r.json()['error']
        razoes = [d.get('reason') for d in e.get('details', []) if d.get('reason')]
        return f'HTTP {r.status_code} {e.get("status", "")} {" ".join(razoes)}'.strip()
    except (ValueError, KeyError, TypeError, AttributeError):
        return f'HTTP {r.status_code}'


def limpo(e):
    """A mensagem de erro sem e-mail, sem número longo (projeto, conta) e sem chave."""
    m = re.sub(r'[\w.+-]+@[\w.-]+', '<e-mail>', str(e))
    m = re.sub(r'[0-9A-F]{6}(-[0-9A-F]{6}){2}', '<conta>', m)
    m = re.sub(r'(ya29|1//|GOCSPX)[\w./-]+', '<chave>', m)
    return re.sub(r'\d{8,}', '<número>', m)[:500]


def confere(sessao):
    """Para (Parou) se houver conta de cobrança, se não der para saber ou se uma API estiver desligada. Não muda nada.
    Olha as três coisas antes de parar, para o responsável receber tudo de uma vez."""
    faltas = []
    r = sessao.get(f'https://cloudbilling.googleapis.com/v1/projects/{PROJETO}/billingInfo')
    if r.status_code != 200:
        faltas.append(f'não deu para saber se há conta de cobrança ({_motivo(r)})')
    else:
        info = r.json()
        if info.get('billingEnabled') or info.get('billingAccountName'):
            faltas.append('o projeto tem conta de cobrança ligada')
        elif info.get('projectId') != PROJETO:
            faltas.append('a resposta sobre a cobrança não é deste projeto')
        else:
            print('conta de cobrança: não há', flush=True)
    for api in APIS:
        r = sessao.get(f'https://serviceusage.googleapis.com/v1/projects/{PROJETO}/services/{api}')
        if r.status_code != 200:
            faltas.append(f'não deu para saber se {api} está ligada ({_motivo(r)})')
        elif r.json().get('state') != 'ENABLED':
            faltas.append(f'{api} está desligada')
        else:
            print(f'{api}: ligada', flush=True)
    if faltas:
        raise Parou('; '.join(faltas))


# ---------------------------------------------------------------------------------------------- BigQuery e Earth Engine
def carrega(cliente, bq, conjunto, nome, caminho, bandas, n, criadas):
    ref = f'{PROJETO}.{conjunto}.{nome}'
    cfg = bq.LoadJobConfig(source_format='CSV', skip_leading_rows=1, write_disposition='WRITE_EMPTY',
                           schema=[bq.SchemaField('geo', 'GEOGRAPHY')] + [bq.SchemaField(b, 'INT64') for b in bandas])
    criadas.append(ref)                                                  # antes de criar: uma falha no meio também é limpa
    with open(caminho, 'rb') as f:
        cliente.load_table_from_file(f, ref, job_config=cfg).result(timeout=1800)
    t = cliente.get_table(ref)
    if t.num_rows != n or t.expires is None:
        raise Falhou(f'tabela com {t.num_rows} linhas (certo: {n}) ou sem data para expirar')
    return ref, t.num_bytes


def imagem(ee, ref, nomes):
    """A tabela volta a ser imagem: cada ponto cai no seu pixel, e o ausente reservado vira máscara."""
    fc = ee.FeatureCollection.loadBigQueryTable(ref, 'geo').select(nomes)
    img = fc.reduceToImage(nomes, ee.Reducer.first().forEach(nomes)).select(nomes)
    aus = ee.Image.constant([TABELA[n.split('_')[0]]['ausente'] for n in nomes]).rename(nomes)
    return img.updateMask(img.neq(aus)).toInt32().unmask(FORA, False)


def confere_tabela(ee, ref, lin, col, bandas, n_dias):
    grade = {'dimensions': {'width': LARGURA, 'height': ALTURA}, 'crsCode': 'EPSG:4326',
             'affineTransform': dict(zip(('scaleX', 'shearX', 'translateX', 'shearY', 'scaleY', 'translateY'), TRANSFORM))}
    ruins = {}
    for d in dias_do_mes(n_dias):
        nomes = [f'{c}_{d}' for c in TABELA]
        t0 = time.time()
        px = ee.data.computePixels({'expression': imagem(ee, ref, nomes), 'fileFormat': 'NUMPY_NDARRAY', 'grid': grade})
        certas = {n: matriz(lin, col, bandas[n], TABELA[n.split('_')[0]]['ausente']) for n in nomes}
        novas = compara(nomes, certas, px)
        ruins.update(novas)
        print(f'  dia {d[-2:]}: {len(nomes) - len(novas)} de {len(nomes)} bandas iguais, {time.time() - t0:.0f} s', flush=True)
        if novas and len(ruins) == len(novas):                           # o primeiro erro, com exemplo (números inventados)
            n = next(iter(novas))
            dif = np.argwhere(np.asarray(px[n]).astype('i8') != certas[n])[:3]
            print('  exemplo', n, [(int(i), int(j), int(px[n][i, j]), int(certas[n][i, j])) for i, j in dif], flush=True)
    if ruins:
        raise Falhou(f'{len(ruins)} bandas com pixel diferente')


def limpa(cliente, conjunto_criado, criadas):
    """Apaga só o que esta execução criou, e confere. Uma falha não impede as outras limpezas. Devolve o que sobrou."""
    from google.api_core.exceptions import NotFound
    sobrou = []
    for ref in criadas:
        try:
            cliente.delete_table(ref, not_found_ok=True)
            cliente.get_table(ref)
            sobrou.append(ref)
        except NotFound:
            pass
        except Exception as e:  # noqa: BLE001
            print(f'limpeza de {ref}: {type(e).__name__}: {limpo(e)}', flush=True)
            sobrou.append(ref)
    if conjunto_criado:
        try:
            cliente.delete_dataset(conjunto_criado, delete_contents=False, not_found_ok=True)  # só se estiver vazio
        except Exception as e:  # noqa: BLE001
            print(f'limpeza do conjunto: {type(e).__name__}: {limpo(e)}', flush=True)
            sobrou.append(conjunto_criado)
    print(f'limpeza: {len(criadas)} tabela(s) e {int(bool(conjunto_criado))} conjunto temporário; sobrou: '
          f'{", ".join(sobrou) or "nada"}', flush=True)
    return sobrou


def testa(cred, pasta):
    import ee
    from google.cloud import bigquery as bq
    ee.Initialize(cred, project=PROJETO)
    cliente = bq.Client(project=PROJETO, credentials=cred, location='US')
    conjunto = 'sab_teste_' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d_%H%M%S')
    ds = bq.Dataset(f'{PROJETO}.{conjunto}')
    ds.location, ds.default_table_expiration_ms = 'US', HORAS * 3600 * 1000
    criado, criadas, sobrou = f'{PROJETO}.{conjunto}', [], []            # o nome é novo: ainda não existe
    print(f'conjunto temporário: {conjunto}', flush=True)
    try:
        cliente.create_dataset(ds, exists_ok=False)
        for nome, n_dias, passo in (('pequena', 1, 50), ('mes', 31, 1)):
            t0 = time.time()
            lin, col, bandas = inventa(n_dias, passo)
            caminho = os.path.join(pasta, f'{nome}.csv.gz')
            escreve_csv(caminho, lin, col, bandas)
            print(f'{nome}: {lin.size} pixels, {len(bandas)} bandas, arquivo de {os.path.getsize(caminho) / 1e6:.1f} MB, '
                  f'{time.time() - t0:.0f} s', flush=True)
            t0 = time.time()
            ref, tam = carrega(cliente, bq, conjunto, nome, caminho, bandas, lin.size, criadas)
            print(f'{nome}: carregada em {time.time() - t0:.0f} s, {tam / 1e6:.1f} MB na tabela', flush=True)
            confere_tabela(ee, ref, lin, col, bandas, n_dias)
            print(f'{nome}: PASSOU', flush=True)
    finally:
        sobrou = limpa(cliente, criado, criadas)
    if sobrou:
        raise Falhou('o teste passou, mas a limpeza deixou sobras (nomes acima)')


def main(modo, pasta):
    if modo not in ('conferir', 'testar'):
        raise SystemExit('modo: conferir ou testar')
    from google.auth.transport.requests import AuthorizedSession
    signal.signal(signal.SIGTERM, signal.default_int_handler)            # o fim do tempo também passa pela limpeza
    try:
        cred = le_credencial()
        confere(AuthorizedSession(cred))
        if modo == 'testar':
            testa(cred, pasta)
    except Parou as e:
        print(f'PAROU: {e}', flush=True)
        return 4
    except Falhou as e:
        print(f'FALHOU: {e}', flush=True)
        return 1
    except KeyboardInterrupt:
        print('FALHOU: interrompido (tempo esgotado ou cancelado)', flush=True)
        return 1
    except Exception as e:  # noqa: BLE001  (erro dos serviços: sem o rastro inteiro, porque o LOG é público)
        print(f'FALHOU: {type(e).__name__}: {limpo(e)}', flush=True)
        return 1
    print('PASSOU' if modo == 'testar' else 'CONFERIDO: pode testar', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '', sys.argv[2] if len(sys.argv) > 2 else '.'))
