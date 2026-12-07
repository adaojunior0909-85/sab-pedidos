# Tarefas de rastreabilidade da fila (pedido do responsável, 06/12/2026: "Pode release e rastreabilidade"). Só leitura
# das fontes; grava só no próprio repositório (manifestos) e nas Releases do GitHub (não vencem).
#   drive:   os ZIPs do INMET que os testes leem do Drive do responsável (automáticas por ano e "BDMEP conv.zip"):
#            baixa (só leitura), SHA-256 no manifesto e cópia na Release 'bruto-inmet' (partes de 1,9 GB se precisar)
#   pacotes: junta todos os artefatos 'grandes-*' ainda válidos (o mais novo vence quando o mesmo caminho se repete),
#            lista cada arquivo com SHA-256 e guarda numa Release 'pacotes-AAAA-MM-DD' só o que é novo ou mudou desde o
#            último retrato (um .tar.gz por pasta de primeiro nível, partido em 1,9 GB se precisar)
#     python pesquisa/rastro_tarefas.py drive|pacotes
import datetime as dt
import glob
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
for p in (AQUI, os.path.join(AQUI, 'chuva'), RAIZ):
    sys.path.insert(0, p)
import rastro  # noqa: E402

PARTE = 1900 * 1024 ** 2
BDMEP_CONV = '1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA'


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


def partir(caminho):
    """Arquivo > 1,9 GB → partes .part01, .part02... (juntar com cat). Devolve a lista de arquivos a subir."""
    if os.path.getsize(caminho) <= PARTE:
        return [caminho]
    partes = []
    with open(caminho, 'rb') as f:
        k = 1
        while True:
            b = f.read(PARTE)
            if not b:
                break
            p = f'{caminho}.part{k:02d}'
            open(p, 'wb').write(b)
            partes.append(p)
            k += 1
    return partes


def guardar(fonte, versao, origem, caminho, nome, tag, **extra):
    """Manifesto do arquivo inteiro e, na Release, o arquivo (ou as partes, cada uma com o seu SHA-256)."""
    partes = partir(caminho)
    if len(partes) == 1:
        return rastro.registrar(fonte, versao, origem, caminho, guardar_como=nome, tag=tag, **extra)
    inteiro = rastro.registrar(fonte, versao, origem, caminho, partes=len(partes), **extra)
    for k, p in enumerate(partes, 1):
        rastro.registrar(fonte, versao, f'parte {k} de {len(partes)} de {nome}', p, guardar_como=f'{nome}.part{k:02d}',
                         tag=tag, tipo='parte', sha256_inteiro=inteiro['sha256'])
        os.remove(p)
    return inteiro


# ---------------------------------------------------------------- drive
def drive():
    import decisiva_d6h_dados as D6H
    import d24_automaticas as A24
    lista = [(f'INMET_automaticas_{a}.zip', i, a) for a, i in sorted({**D6H.IDS, **A24.IDS}.items())]
    lista.append(('INMET_BDMEP_convencionais.zip', BDMEP_CONV, None))
    fim, tmp = limite(), os.path.join(RAIZ, 'grandes', 'tmp_rastro')
    os.makedirs(tmp, exist_ok=True)
    for nome, i, ano in lista:
        if rastro.ja_tem('inmet', drive_id=i, tipo='zip'):
            continue
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            raise SystemExit(3)
        z = os.path.join(tmp, nome)
        subprocess.run(['curl', '-sL', '--retry', '4', '--max-time', '1800', '-o', z,
                        f'https://drive.usercontent.google.com/download?id={i}&export=download&confirm=t'], check=True)
        if not zipfile.is_zipfile(z):
            print(f'   ❌ {nome}: o Drive não devolveu um ZIP ({os.path.getsize(z)} bytes)', flush=True)
            os.remove(z)
            continue
        with zipfile.ZipFile(z) as f:
            n = len(f.namelist())
        lin = guardar('inmet', 'Drive do responsável, pasta "SAB INMET" (cópia do portal do INMET)', f'drive:{i}', z,
                      nome, 'bruto-inmet', tipo='zip', drive_id=i, ano=ano, arquivos_no_zip=n)
        print(f'   {nome}: {lin["bytes"] / 1e6:.0f} MB, {n} arquivos, sha256 {lin["sha256"][:12]}…', flush=True)
        os.remove(z)
    shutil.rmtree(tmp, ignore_errors=True)
    print('✅ ZIPs do INMET no manifesto e na Release bruto-inmet', flush=True)


# ---------------------------------------------------------------- pacotes
def liberar_disco():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        for d in ('/usr/share/dotnet', '/usr/local/lib/android', '/opt/ghc', '/opt/hostedtoolcache/CodeQL'):
            subprocess.run(['sudo', 'rm', '-rf', d], capture_output=True)
    print(f'   disco livre: {shutil.disk_usage(RAIZ).free / 1e9:.1f} GB', flush=True)


def ja_guardados():
    """(caminho, sha256) de todos os retratos anteriores."""
    import pandas as pd
    arqs = glob.glob(os.path.join(rastro.PASTA, 'pacotes_*_arquivos.csv.gz'))
    if not arqs:
        return set()
    t = pd.concat([pd.read_csv(a) for a in arqs])
    return set(zip(t.caminho, t.sha256))


def pacotes():
    import pandas as pd
    import artefatos_grandes as AG
    liberar_disco()
    hoje = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')
    tag = f'pacotes-{hoje}'
    base = os.path.join(RAIZ, 'grandes_retrato')
    os.makedirs(base, exist_ok=True)
    repo = os.environ['GITHUB_REPOSITORY']
    arts = []
    pg = 1
    while True:
        r = json.loads(subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts?per_page=100&page={pg}'],
                                      capture_output=True, text=True).stdout or '{}').get('artifacts', [])
        arts += [a for a in r if a['name'].startswith('grandes-') and not a['expired']]
        if len(r) < 100:
            break
        pg += 1
    origem = {}
    z = os.path.join(base, '_art.zip')
    for a in sorted(arts, key=lambda a: a['created_at'], reverse=True):
        if not AG.baixar_artefato(repo, a['id'], z):
            print(f'   ⚠️ {a["name"]} não baixou; segue sem ele', flush=True)
            continue
        n = 0
        with zipfile.ZipFile(z) as zz:
            for nome in zz.namelist():
                top = nome.split('/')[0]
                if nome.endswith('/') or top.startswith('tmp') or nome.endswith(('.restaurado', 'art.zip')):
                    continue
                if nome not in origem:
                    zz.extract(nome, base)
                    origem[nome] = (a['name'], a['created_at'])
                    n += 1
        os.remove(z)
        print(f'   {a["name"]}: {n} arquivos novos; livre {shutil.disk_usage(base).free / 1e9:.1f} GB', flush=True)
        if shutil.disk_usage(base).free < 3e9:
            raise RuntimeError('disco quase cheio: dividir o retrato por pasta')
    vistos = ja_guardados()
    linhas = []
    for nome, (art, quando) in sorted(origem.items()):
        c = os.path.join(base, nome)
        linhas.append({'caminho': nome, 'pasta': nome.split('/')[0], 'bytes': os.path.getsize(c), 'sha256': rastro.sha256(c),
                       'artefato': art, 'artefato_criado': quando})
    t = pd.DataFrame(linhas)
    t['novo'] = [(c, s) not in vistos for c, s in zip(t.caminho, t.sha256)]
    os.makedirs(rastro.PASTA, exist_ok=True)
    t.assign(release=tag).to_csv(os.path.join(rastro.PASTA, f'pacotes_{hoje}_arquivos.csv.gz'), index=False)
    L = [f'# Retrato dos dados grandes ({hoje}, UTC)', '',
         f'Artefatos lidos: {len(arts)}; arquivos únicos: {len(t)} ({t.bytes.sum() / 1e9:.2f} GB); novos ou mudados desde o '
         f'último retrato: {int(t.novo.sum())} ({t[t.novo].bytes.sum() / 1e9:.2f} GB), guardados na Release `{tag}`. '
         f'Lista completa (caminho, tamanho, SHA-256, artefato de origem): `pacotes_{hoje}_arquivos.csv.gz`.', '',
         '| Pasta | Arquivos | GB | Novos | Pacote na Release | SHA-256 do pacote |', '|---|---|---|---|---|---|']
    for pasta, g in t.groupby('pasta'):
        novos = g[g.novo]
        pac, sha = '—', '—'
        if len(novos):
            pac = f'{pasta}_{hoje}.tar.gz'
            arq = os.path.join(RAIZ, pac)
            with tarfile.open(arq, 'w:gz', compresslevel=6) as tf:
                for c in novos.caminho:
                    tf.add(os.path.join(base, c), arcname=c)
            lin = guardar('pacotes', hoje, f'artefatos grandes-* do GitHub Actions, pasta {pasta}', arq, pac, tag,
                          tipo='tar.gz', pasta=pasta, arquivos=len(novos))
            sha = lin['sha256'][:16] + '…'
            os.remove(arq)
        shutil.rmtree(os.path.join(base, pasta), ignore_errors=True)
        L.append(f'| {pasta} | {len(g)} | {g.bytes.sum() / 1e9:.2f} | {len(novos)} | {pac} | {sha} |')
        print(L[-1], flush=True)
    open(os.path.join(rastro.PASTA, f'PACOTES_{hoje}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    shutil.rmtree(base, ignore_errors=True)
    print('✅ retrato guardado', flush=True)


def sintetico():
    import tempfile
    d = tempfile.mkdtemp()
    f = os.path.join(d, 'x.bin')
    open(f, 'wb').write(os.urandom(1000))
    global PARTE
    antes, PARTE = PARTE, 300
    ps = partir(f)
    assert len(ps) == 4 and b''.join(open(p, 'rb').read() for p in ps) == open(f, 'rb').read()
    PARTE = antes
    rastro.PASTA = d
    lin = rastro.registrar('teste', 'v', 'origem', f)
    assert rastro.ja_tem('teste', sha256=lin['sha256']) and lin['bytes'] == 1000
    print('✅ teste sintético da rastreabilidade ok', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else ''
    if modo == 'sintetico':
        sintetico()
    elif modo == 'drive':
        drive()
    elif modo == 'pacotes':
        pacotes()
    else:
        sys.exit('modo: drive | pacotes | sintetico')
