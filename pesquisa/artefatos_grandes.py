# Dados grandes da fila: cada rodada sobe a pasta grandes/ como artefato 'grandes-<run>' do GitHub, e a rodada seguinte
# junta os artefatos de volta. Uma só rotina para todos os scripts (antes havia uma cópia em cada um).
#     restaurar({'d17', 'd23'}, exigidos=['d23/*.npz'])
import glob
import json
import os
import subprocess
import time
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRANDES = os.path.join(RAIZ, 'grandes')


def baixar_artefato(repo, art_id, z, tentativas=4):
    """Baixa o zip de um artefato; o GitHub às vezes responde 503, então tenta de novo com espera."""
    for k in range(tentativas):
        with open(z, 'wb') as f:
            r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts/{art_id}/zip'], stdout=f)
        if r.returncode == 0 and zipfile.is_zipfile(z):
            return True
        time.sleep(15 * (k + 1))
    if os.path.exists(z):
        os.remove(z)
    return False


def restaurar(pastas, exigidos=(), marca=None):
    """Junta, dos artefatos 'grandes-*' ainda válidos (do mais novo ao mais velho), os arquivos das pastas pedidas
    (primeiro nível de grandes/) que ainda não existem. Só age no GitHub Actions. marca: arquivo que diz que esta pasta
    já foi restaurada neste job (a segunda chamada não baixa de novo). exigidos: padrões (glob, relativos a grandes/)
    que precisam existir no fim; se faltar algum, para com a lista do que falta e dos artefatos que não baixaram.
    Devolve os nomes dos artefatos que não baixaram."""
    pastas = {pastas} if isinstance(pastas, str) else set(pastas)
    pulados = []
    if os.environ.get('GITHUB_ACTIONS') == 'true' and not (marca and os.path.exists(marca)):
        _do_github(pastas, pulados)
        if marca:
            os.makedirs(os.path.dirname(marca), exist_ok=True)
            open(marca, 'w').close()
    falta = [e for e in exigidos if not glob.glob(os.path.join(GRANDES, e))]
    if falta:
        raise RuntimeError(f'faltam arquivos grandes: {falta}; artefatos que não baixaram: {pulados or "nenhum"}')
    return pulados


def _do_github(pastas, pulados):
    repo = os.environ['GITHUB_REPOSITORY']
    r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/artifacts?per_page=100'], capture_output=True, text=True)
    arts = [a for a in json.loads(r.stdout or '{}').get('artifacts', [])
            if a['name'].startswith('grandes-') and not a['expired']]
    os.makedirs(GRANDES, exist_ok=True)
    z = os.path.join(GRANDES, 'art.zip')
    for a in sorted(arts, key=lambda a: a['created_at'], reverse=True):
        if not baixar_artefato(repo, a['id'], z):
            print(f'artefato {a["name"]} não baixou depois de 4 tentativas; segue sem ele', flush=True)
            pulados.append(a['name'])
            continue
        n = 0
        with zipfile.ZipFile(z) as zz:
            for nome in zz.namelist():
                if nome.split('/')[0] in pastas and not os.path.exists(os.path.join(GRANDES, nome)):
                    zz.extract(nome, GRANDES)
                    n += 1
        os.remove(z)
        print(f'   artefato {a["name"]}: {n} arquivos novos de {", ".join(sorted(pastas))}', flush=True)
