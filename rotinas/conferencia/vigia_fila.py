# VIGIA DAS CADEIAS DA FILA (03/12/2026, pedido do responsável: "qualquer falha ou termino quero que me avise,
# automatize tudo dai nao fico refem do notebook e muitos menos da IA"). Sem IA, só GitHub Actions.
#   - A fila grava em cadeias_ativas.json cada cadeia (so=) em andamento e tira quando ela acaba (ok ou falhou).
#   - A rotina_encadear.yml (a cada 3 h, branch main, código deste branch) chama problemas(): cadeia ativa sem
#     nenhuma rodada da conferência em andamento ou na fila há mais de 20 min = PARADA; rodada há mais de 6,5 h = TRAVADA.
#   - Achando problema, ela dispara a conferência com so=vigia; essa rodada (que pode comentar na issue) chama agir():
#     comenta na issue #25 mencionando o responsável (o GitHub manda e-mail e notificação no celular), religa o
#     workflow e redispara a cadeia parada (até 3 vezes por cadeia em 24 h; depois só avisa).
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
ARQ = os.path.join(AQUI, 'cadeias_ativas.json')
REPO = os.environ.get('GITHUB_REPOSITORY') or 'adaojunior0909-85/sab-pedidos'
BRT = timezone(timedelta(hours=-3))
MARCA = '[vigia-fila]'


def ler():
    try:
        return json.load(open(ARQ, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def marcar(so, ativa):
    """Chamado pela fila: começa (ativa=True) ou acaba (False) a cadeia so=."""
    d = ler()
    if ativa:
        d[so] = {'atualizado': datetime.now(timezone.utc).isoformat(timespec='seconds'),
                 'run': os.environ.get('GITHUB_RUN_ID', '')}
    else:
        d.pop(so, None)
    json.dump(d, open(ARQ, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def api(caminho, metodo='GET', dados=None):
    tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/{caminho}', method=metodo,
                                 data=json.dumps(dados).encode() if dados is not None else None,
                                 headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        b = r.read()
        return json.loads(b) if b else {}


def rodadas_ativas():
    eu = os.environ.get('GITHUB_RUN_ID', '')
    out = []
    for s in ('in_progress', 'queued', 'waiting', 'pending'):
        for r in api(f'actions/workflows/rotina_conferencia.yml/runs?status={s}&per_page=50').get('workflow_runs', []):
            if str(r['id']) != eu:
                out.append(r)
    return out


def problemas(agora=None, ativas=None, rodadas=None):
    """[(tipo, so_ou_run, texto)]: cadeias paradas e rodadas travadas."""
    agora = agora or datetime.now(timezone.utc)
    ativas = ler() if ativas is None else ativas
    rodadas = rodadas_ativas() if rodadas is None else rodadas
    out = []
    for r in rodadas:
        ini = datetime.fromisoformat(r['run_started_at'].replace('Z', '+00:00'))
        if agora - ini > timedelta(hours=6.5):
            out.append(('travada', str(r['id']), f"rodada {r['id']} da conferência está há {(agora - ini).total_seconds() / 3600:.1f} h"))
    if not rodadas:
        for so, e in ativas.items():
            t = datetime.fromisoformat(e['atualizado'])
            if agora - t > timedelta(minutes=20):
                out.append(('parada', so, f'a cadeia `{so[:120]}` está sem nenhuma rodada da conferência em andamento'))
    return out


def ja_avisou(chave, horas=24):
    """Quantas vezes o vigia já avisou desta chave nas últimas 'horas' (pelos comentários da issue #25)."""
    desde = (datetime.now(timezone.utc) - timedelta(hours=horas)).strftime('%Y-%m-%dT%H:%M:%SZ')
    cs = api(f'issues/25/comments?since={desde}&per_page=100')
    return sum(1 for c in cs if MARCA in c.get('body', '') and f'`{chave[:120]}`' in c.get('body', ''))


def agir():
    sys.path.insert(0, AQUI)
    import aviso_issue
    achados = problemas()
    if not achados:
        print('vigia: nada parado nem travado', flush=True)
        return 0
    for tipo, chave, texto in achados:
        n = ja_avisou(chave)
        if tipo == 'parada' and n < 3:
            subprocess.run(['gh', 'workflow', 'enable', 'rotina_conferencia.yml'], cwd=RAIZ)
            r = subprocess.run(['gh', 'workflow', 'run', 'rotina_conferencia.yml', '--ref', 'validacoes-2', '-f',
                                f'so={chave}'], cwd=RAIZ)
            acao = ('Religuei o workflow e chamei a cadeia de novo (as tarefas já ok não rodam outra vez).'
                    if r.returncode == 0 else f'Tentei chamar de novo e falhou (código {r.returncode}): precisa de disparo à mão.')
        elif tipo == 'parada':
            acao = 'Já tentei 3 vezes em 24 h; não chamo de novo sozinho. Precisa de olhar o LOG.'
        else:
            acao = 'Confira em Actions; se não andar, cancele a rodada e a cadeia é chamada de novo na próxima volta do vigia.'
        aviso_issue.comentar(f'⚠️ {MARCA} {texto} ({datetime.now(BRT):%d/%m %H:%M}, Brasília). {acao}\n\n'
                             f'Cadeia: `{chave[:120]}`')
    return 0


if __name__ == '__main__':
    sys.exit(agir())
