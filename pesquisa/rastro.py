# Rastreabilidade dos dados (pedido do responsável, 06/12/2026: "Pode release e rastreabilidade").
# Cada arquivo de fora usado nos testes ganha uma linha no manifesto (fonte, versão, origem exata, data UTC, tamanho,
# SHA-256, commit do código e rodada do GitHub) em pesquisa/rastro/manifesto_<fonte>.jsonl (fica no repositório para
# sempre). Quando pedido, o próprio arquivo (ou o recorte do Brasil, sem nenhuma conta) vai para uma Release do GitHub,
# que não vence. Uma Release por fonte (limite do GitHub: 1.000 arquivos por Release e 2 GiB por arquivo).
#     import rastro; rastro.registrar('gleam', '4.3a', 'sftp://...', caminho, guardar_como='nome.nc', tag='bruto-gleam-v4.3a')
import datetime as dt
import hashlib
import json
import os
import subprocess
import urllib.parse

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
PASTA = os.path.join(AQUI, 'rastro')
LIMITE_ASSET = 2 * 1024 ** 3 - 1024 ** 2
_assets = {}


def sha256(caminho, bloco=1 << 22):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for b in iter(lambda: f.read(bloco), b''):
            h.update(b)
    return h.hexdigest()


def _repo():
    return os.environ.get('GITHUB_REPOSITORY', 'adaojunior0909-85/sab-pedidos')


def _gh(*a, entrada=None):
    r = subprocess.run(['gh', 'api', *a], capture_output=True, text=True, input=entrada)
    if r.returncode:
        raise RuntimeError(f'gh api {a[:2]}: {r.stderr.strip()[:300]}')
    return json.loads(r.stdout) if r.stdout.strip() else {}


def release(tag, titulo=None, corpo=''):
    """Release com essa tag (cria se não existir; não é rascunho nem pré-lançamento). → (id, {nome: asset})."""
    if tag in _assets:
        return _assets[tag]
    try:
        rel = _gh(f'repos/{_repo()}/releases/tags/{tag}')
    except RuntimeError:
        rel = _gh('-X', 'POST', f'repos/{_repo()}/releases', '-f', f'tag_name={tag}', '-f', 'target_commitish=validacoes-2',
                  '-f', f'name={titulo or tag}', '-f', f'body={corpo or "Dados de rastreabilidade do SAB (só leitura das fontes). Ver pesquisa/rastro/."}')
    assets = {}
    pg = 1
    while True:
        lote = _gh(f'repos/{_repo()}/releases/{rel["id"]}/assets?per_page=100&page={pg}')
        assets.update({a['name']: a for a in lote})
        if len(lote) < 100:
            break
        pg += 1
    _assets[tag] = (rel['id'], assets)
    return _assets[tag]


def subir(tag, caminho, nome):
    """Anexa o arquivo à Release (se já houver um asset com esse nome e o mesmo tamanho, não sobe de novo). → URL."""
    rid, assets = release(tag)
    tam = os.path.getsize(caminho)
    if tam > LIMITE_ASSET:
        raise RuntimeError(f'{nome}: {tam / 1e9:.2f} GB passa do limite de 2 GiB por arquivo da Release')
    if nome in assets and assets[nome]['size'] == tam:
        return assets[nome]['browser_download_url']
    if nome in assets:
        _gh('-X', 'DELETE', f'repos/{_repo()}/releases/assets/{assets[nome]["id"]}')
    url = f'https://uploads.github.com/repos/{_repo()}/releases/{rid}/assets?name={urllib.parse.quote(nome)}'
    for k in range(4):
        try:
            a = _gh('-X', 'POST', url, '-H', 'Content-Type: application/octet-stream', '--input', caminho)
            assets[nome] = a
            return a['browser_download_url']
        except RuntimeError as e:
            print(f'   ⚠️ subir {nome}: {str(e)[:150]}; de novo', flush=True)
    raise RuntimeError(f'{nome} não subiu para a Release {tag}')


def manifesto(fonte):
    return os.path.join(PASTA, f'manifesto_{fonte}.jsonl')


def lidos(fonte):
    arq = manifesto(fonte)
    if not os.path.exists(arq):
        return []
    return [json.loads(l) for l in open(arq, encoding='utf-8') if l.strip()]


def ja_tem(fonte, **filtro):
    return any(all(r.get(k) == v for k, v in filtro.items()) for r in lidos(fonte))


def registrar(fonte, versao, origem, caminho, guardar_como=None, tag=None, **extra):
    """Uma linha no manifesto; com guardar_como e tag, o arquivo vai para a Release. → a linha (dict)."""
    lin = {'fonte': fonte, 'versao': versao, 'origem': origem, 'arquivo': os.path.basename(caminho),
           'bytes': os.path.getsize(caminho), 'sha256': sha256(caminho),
           'quando_utc': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
           'commit': os.environ.get('GITHUB_SHA', ''), 'rodada': os.environ.get('GITHUB_RUN_ID', ''), **extra}
    if guardar_como and tag and os.environ.get('GITHUB_ACTIONS') == 'true':
        lin['release'] = tag
        lin['nome_na_release'] = guardar_como
        lin['url_release'] = subir(tag, caminho, guardar_como)
    os.makedirs(PASTA, exist_ok=True)
    with open(manifesto(fonte), 'a', encoding='utf-8') as f:
        f.write(json.dumps(lin, ensure_ascii=False) + '\n')
    return lin
