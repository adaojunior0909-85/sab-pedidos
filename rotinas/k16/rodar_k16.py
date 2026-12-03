# Roda a K16 (entrega/base_07/validacoes/K16_validacao_identidade_email.py, sem mudar o arquivo) no GitHub Actions,
# sem Colab. Escrito em 03/12/2026 (autorizado pelo responsável: "Atualizar só a K16 e levar", 03/12 05h27).
#     python rotinas/k16/rodar_k16.py            (precisa da credencial EE_CREDENCIAL em ~/.config/earthengine)
#
# O que o Colab dava e aqui é substituído, sem tocar no código da K16:
#   - google.colab.drive.mount: o "Meu Drive" vira uma pasta local. As exportações continuam as MESMAS da rotina do
#     e-mail (Export.table.toDrive, para o Drive de verdade); um vigia copia do Drive para a pasta local, pela API do
#     Drive com a mesma credencial (ela tem o escopo do Drive: automacao_email/colab_credencial.py), só os CSV com
#     prefixo K16_ criados nesta execução. Nada é apagado nem alterado no Drive.
#   - google.colab.files.download: não faz nada (o resultado vai para o repositório).
#   - a constante DRIVE = '/content/drive/MyDrive' é trocada, na memória, pela pasta local (uma linha, conferida).
# A K16 não grava asset nenhum: só exporta CSV de teste para o Drive (pastas K16_teste_<rotina> e K16_painel_<painel>).
# Resultado: rotinas/resultados/k16/<data>/ (LOG_K16.txt, K16_resultados.csv e o que mais a K16 escrever, sem o zip).
# Saída: 0 se a K16 terminou (aprovada ou não: o veredito está no LOG); 1 se quebrou antes do fim.
import glob
import json
import os
import shutil
import sys
import tempfile
import threading
import time
import types
import urllib.parse
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
K16 = os.path.join(RAIZ, 'entrega', 'base_07', 'validacoes', 'K16_validacao_identidade_email.py')
LINHA_DRIVE = "DRIVE = '/content/drive/MyDrive'\n"
LIMITE_MB = 90                      # o GitHub recusa arquivo acima de 100 MB
BRT = timezone(timedelta(hours=-3))
API = 'https://www.googleapis.com/drive/v3/files'


def fonte_k16(drive_local):
    """O código da K16 com a pasta do Drive trocada pela local (exatamente uma linha)."""
    src = open(K16, encoding='utf-8').read()
    if src.count(LINHA_DRIVE) != 1:
        raise RuntimeError('a K16 mudou: a linha DRIVE = ... não está lá exatamente uma vez; conferir o embrulho')
    return src.replace(LINHA_DRIVE, f'DRIVE = {drive_local!r}\n')


def colab_falso(drive_local):
    """Módulos google.colab.drive e google.colab.files que não dependem do Colab."""
    colab = types.ModuleType('google.colab')
    drive = types.ModuleType('google.colab.drive')
    files = types.ModuleType('google.colab.files')
    drive.mount = lambda *a, **k: os.makedirs(drive_local, exist_ok=True)
    files.download = lambda *a, **k: None
    colab.drive, colab.files = drive, files
    return {'google.colab': colab, 'google.colab.drive': drive, 'google.colab.files': files}


def consulta_k16(desde):
    """A busca na API do Drive: CSV com prefixo K16_, criados a partir de 'desde' (UTC), fora da lixeira."""
    return (f"name contains 'K16_' and mimeType = 'text/csv' and trashed = false and "
            f"createdTime > '{desde.strftime('%Y-%m-%dT%H:%M:%S')}'")


def espelhar(get_json, get_bytes, desde, drive_local, pastas_cache):
    """Uma passada do vigia: copia para drive_local/<nome da pasta do Drive>/<arquivo> o que ainda não está lá.
    get_json(url) -> dict; get_bytes(url) -> bytes. Devolve quantos arquivos novos copiou."""
    novos, token = 0, None
    while True:
        q = {'q': consulta_k16(desde), 'fields': 'nextPageToken,files(id,name,parents)', 'pageSize': 1000}
        if token:
            q['pageToken'] = token
        r = get_json(API + '?' + urllib.parse.urlencode(q))
        for f in r.get('files', []):
            pai = (f.get('parents') or ['?'])[0]
            if pai not in pastas_cache:
                pastas_cache[pai] = get_json(f'{API}/{pai}?fields=name').get('name', pai)
            nome_pasta = os.path.basename(pastas_cache[pai]) or pai
            destino = os.path.join(drive_local, nome_pasta, os.path.basename(f['name']))
            if os.path.exists(destino):
                continue
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            tmp = destino + '.parcial'
            with open(tmp, 'wb') as h:
                h.write(get_bytes(f"{API}/{f['id']}?alt=media"))
            os.replace(tmp, destino)              # a K16 só vê o arquivo inteiro
            novos += 1
        token = r.get('nextPageToken')
        if not token:
            return novos


def cliente_drive():
    """get_json e get_bytes com o token da credencial do Earth Engine (renovado quando vence)."""
    import ee
    import google.auth.transport.requests
    import requests
    cred = ee.data.get_persistent_credentials()
    req = google.auth.transport.requests.Request()

    def cab():
        if not cred.valid:
            cred.refresh(req)
        return {'Authorization': f'Bearer {cred.token}'}

    def get_json(url):
        r = requests.get(url, headers=cab(), timeout=120)
        r.raise_for_status()
        return r.json()

    def get_bytes(url):
        r = requests.get(url, headers=cab(), timeout=600)
        r.raise_for_status()
        return r.content
    return get_json, get_bytes


def vigia(drive_local, desde, parar, intervalo_s=30):
    get_json, get_bytes = cliente_drive()
    cache = {}
    while not parar.is_set():
        try:
            n = espelhar(get_json, get_bytes, desde, drive_local, cache)
            if n:
                print(f'   [embrulho] {n} CSV copiado(s) do Drive para a pasta local', flush=True)
        except Exception as e:          # noqa: BLE001
            print(f'   [embrulho] vigia do Drive: {str(e)[:200]} (tento de novo)', flush=True)
        parar.wait(intervalo_s)


def guardar(trabalho, destino):
    """Copia a pasta validacao_K16_* (sem zip e sem arquivo grande demais) para o repositório."""
    pastas = sorted(p for p in glob.glob(os.path.join(trabalho, 'validacao_K16_*')) if os.path.isdir(p))
    os.makedirs(destino, exist_ok=True)
    copiados = []
    for p in pastas[-1:]:
        for f in sorted(os.listdir(p)):
            o = os.path.join(p, f)
            if os.path.isfile(o) and not f.endswith('.zip') and os.path.getsize(o) <= LIMITE_MB * 1024 * 1024:
                shutil.copy2(o, destino)
                copiados.append(f)
    return copiados


def main():
    import ee
    ee.Initialize(project='clima-492922')          # a K16 chama de novo; aqui só para o vigia ter a credencial
    trabalho = tempfile.mkdtemp(prefix='k16_')
    drive_local = os.path.join(trabalho, 'drive', 'MyDrive')
    os.makedirs(drive_local, exist_ok=True)
    src = fonte_k16(drive_local)
    sys.modules.update(colab_falso(drive_local))
    desde = datetime.now(timezone.utc) - timedelta(minutes=5)
    parar = threading.Event()
    t = threading.Thread(target=vigia, args=(drive_local, desde, parar), daemon=True)
    t.start()
    dia = datetime.now(BRT).strftime('%Y-%m-%d')
    destino = os.path.join(RAIZ, 'rotinas', 'resultados', 'k16', dia)
    erro = None
    cwd = os.getcwd()
    os.chdir(trabalho)                              # BASE = '.' fora do Colab: a pasta validacao_K16_* nasce aqui
    try:
        exec(compile(src, K16, 'exec'), {'__name__': '__main__', '__file__': K16})
    except SystemExit as e:
        erro = None if e.code in (None, 0) else e
    except BaseException as e:          # noqa: BLE001
        erro = e
    finally:
        os.chdir(cwd)
        parar.set()
        t.join(timeout=60)
    copiados = guardar(trabalho, destino)
    print(json.dumps({'resultado': os.path.relpath(destino, RAIZ), 'arquivos': copiados,
                      'erro': str(erro)[:300] if erro else None}, ensure_ascii=False, indent=1))
    log = os.path.join(destino, 'LOG_K16.txt')
    terminou = os.path.exists(log) and 'RESULTADO FINAL K16' in open(log, encoding='utf-8').read()
    raise SystemExit(0 if terminou and erro is None else 1)


if __name__ == '__main__':
    main()
