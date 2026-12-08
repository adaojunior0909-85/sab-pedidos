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


def rodada(run_id):
    """Situação de uma rodada pelo id (None se o GitHub não responder)."""
    try:
        return api(f'actions/runs/{run_id}')
    except Exception:  # noqa: BLE001
        return None


def problemas(agora=None, ativas=None, rodadas=None, consultar=None):
    """[(tipo, so_ou_run, texto)]: cadeias paradas e rodadas travadas.
    [07/12/2026, conserto autorizado pelo responsável ("Sim, pode aplicar tudo")] Antes, a cadeia só era dada como
    parada quando NÃO havia nenhuma rodada em andamento; as rodadas presas de 04 a 06/12 (que o GitHub não deixa
    cancelar) ficavam sempre "em andamento" e o vigia ficou cego (a A0 morreu em 07/12 e ninguém viu). Agora cada cadeia
    é olhada pela própria rodada (o id que a fila grava em cadeias_ativas.json a cada redisparo): parada = a rodada dela
    não está em andamento e terminou há mais de 30 min sem outra rodada da cadeia ter começado. Rodadas com mais de
    6,5 h não contam como em andamento. Cadeias sem sinal há mais de 12 h são antigas (abandonadas em dias passados):
    só aparecem no LOG, nunca são religadas sozinhas."""
    agora = agora or datetime.now(timezone.utc)
    ativas = ler() if ativas is None else ativas
    rodadas = rodadas_ativas() if rodadas is None else rodadas
    consultar = consultar or rodada
    out, vivas = [], set()
    for r in rodadas:
        ini = datetime.fromisoformat(r['run_started_at'].replace('Z', '+00:00'))
        if agora - ini > timedelta(hours=6.5):
            out.append(('travada', str(r['id']), f"rodada {r['id']} da conferência está há {(agora - ini).total_seconds() / 3600:.1f} h"))
        else:
            vivas.add(str(r['id']))
    for so, e in ativas.items():
        t = datetime.fromisoformat(e['atualizado'])
        run = str(e.get('run', ''))
        if run in vivas or agora - t < timedelta(minutes=30):
            continue
        if agora - t > timedelta(hours=12):            # [08/12] era 36 h: religou a K16, parada de propósito em 04/12
            out.append(('antiga', so, f'a cadeia `{so[:120]}` não dá sinal desde {t:%d/%m %H:%M} UTC (só registro)'))
            continue
        r = consultar(run) if run else None
        if r is not None and r.get('status') != 'completed':
            continue                                   # ainda na fila do GitHub
        fim = datetime.fromisoformat((r or {}).get('updated_at', e['atualizado']).replace('Z', '+00:00'))
        if agora - fim > timedelta(minutes=30):
            out.append(('parada', so, f'a cadeia `{so[:120]}` está sem rodada em andamento (a última, {run}, acabou '
                                      f'{(r or {}).get("conclusion", "?")})'))
    return out


# [07/12/2026 ~03h30, pedido do responsável: "B12 desativa todos os vigias"; escolhida a opção recomendada no chat:
# desligar os AVISOS dos vigias e manter o religamento automático, sem e-mail. Os avisos de erro e de fim de cada
# tarefa continuam na issue #25 (aviso_issue.depois_da_tarefa, pela fila).] Desde então:
#   - rodada TRAVADA (> 6,5 h): só escreve no LOG; não comenta (o GitHub recusa cancelar as rodadas presas de 06/12);
#   - cadeia PARADA: religa e chama de novo em silêncio, até 3 vezes em 24 h (contadas em vigia_tentativas.json);
#     comenta na issue SÓ se o disparo falhar ou se as 3 tentativas acabarem (uma vez a cada 24 h por cadeia).
ARQ_TENT = os.path.join(AQUI, 'vigia_tentativas.json')


def ler_tentativas():
    try:
        return json.load(open(ARQ_TENT, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def _recentes(lista, agora, horas=24):
    return [t for t in lista if agora - datetime.fromisoformat(t) < timedelta(hours=horas)]


def decidir(tipo, chave, tent, agora):
    """Sem efeito colateral: ('nada'|'religar'|'avisar_fim', tent atualizado). Usada pelo teste sintético."""
    e = tent.setdefault(chave, {'tentativas': [], 'avisado': []})
    e['tentativas'] = _recentes(e.get('tentativas', []), agora)
    e['avisado'] = _recentes(e.get('avisado', []), agora)
    if tipo != 'parada':
        return 'nada', tent
    if len(e['tentativas']) < 3:
        e['tentativas'].append(agora.isoformat(timespec='seconds'))
        return 'religar', tent
    if not e['avisado']:
        e['avisado'].append(agora.isoformat(timespec='seconds'))
        return 'avisar_fim', tent
    return 'nada', tent


def _subir_tentativas():
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        return
    g = lambda *a: subprocess.run(['git', *a], cwd=RAIZ).returncode == 0  # noqa: E731
    g('add', os.path.relpath(ARQ_TENT, RAIZ))
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=RAIZ).returncode == 0:
        return
    g('commit', '-q', '-m', 'Vigia: tentativas de religar cadeias paradas [skip ci]')
    ramo = os.environ.get('GITHUB_REF_NAME', 'validacoes-2')
    for _ in range(5):
        g('pull', '-q', '--rebase', '-X', 'theirs', 'origin', ramo)
        if g('push', '-q', 'origin', f'HEAD:{ramo}'):
            return


def agir():
    sys.path.insert(0, AQUI)
    import aviso_issue
    achados = problemas()
    if not achados:
        print('vigia: nada parado nem travado', flush=True)
        return 0
    agora = datetime.now(timezone.utc)
    tent = ler_tentativas()
    for tipo, chave, texto in achados:
        acao, tent = decidir(tipo, chave, tent, agora)
        print(f'vigia: {texto} → {acao}', flush=True)
        if acao == 'religar':
            subprocess.run(['gh', 'workflow', 'enable', 'rotina_conferencia.yml'], cwd=RAIZ)
            r = subprocess.run(['gh', 'workflow', 'run', 'rotina_conferencia.yml', '--ref', 'validacoes-2', '-f',
                                f'so={chave}'], cwd=RAIZ)
            if r.returncode != 0:
                aviso_issue.comentar(f'❌ {MARCA} {texto} ({agora.astimezone(BRT):%d/%m %H:%M}, Brasília). Tentei '
                                     f'chamar a cadeia de novo e o GitHub recusou (código {r.returncode}): precisa de '
                                     f'disparo à mão.\n\nCadeia: `{chave[:120]}`')
        elif acao == 'avisar_fim':
            aviso_issue.comentar(f'❌ {MARCA} {texto} ({agora.astimezone(BRT):%d/%m %H:%M}, Brasília). Já religuei 3 '
                                 f'vezes em 24 h sem sucesso; não chamo de novo sozinho. Precisa olhar o LOG.\n\n'
                                 f'Cadeia: `{chave[:120]}`')
    json.dump(tent, open(ARQ_TENT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    _subir_tentativas()
    return 0


def _teste_sintetico():
    t0 = datetime(2026, 12, 7, 6, tzinfo=timezone.utc)
    tent = {}
    seq = [decidir('parada', 'x', tent, t0 + timedelta(hours=h))[0] for h in range(6)]
    assert seq == ['religar', 'religar', 'religar', 'avisar_fim', 'nada', 'nada'], seq
    assert decidir('travada', '123', tent, t0)[0] == 'nada'
    assert decidir('parada', 'x', tent, t0 + timedelta(hours=30))[0] == 'religar'   # 24 h depois recomeça
    # 07/12: rodada presa de outro dia não pode esconder uma cadeia morta; cadeia antiga não é religada
    agora = datetime(2026, 12, 7, 18, tzinfo=timezone.utc)
    iso = lambda h: (agora - timedelta(hours=h)).isoformat(timespec='seconds')  # noqa: E731
    presa = {'id': 1, 'run_started_at': iso(40)}
    viva = {'id': 2, 'run_started_at': iso(1)}
    ativas = {'a0': {'atualizado': iso(12), 'run': '9'}, 'm1': {'atualizado': iso(5), 'run': '2'},
              'velha': {'atualizado': iso(80), 'run': '7'}, 'nova': {'atualizado': iso(0.2), 'run': '8'},
              'fila_gh': {'atualizado': iso(2), 'run': '5'}}
    cons = {'9': {'status': 'completed', 'conclusion': 'failure', 'updated_at': iso(11)},
            '5': {'status': 'queued', 'updated_at': iso(2)}}
    p = problemas(agora, ativas, [presa, viva], lambda r: cons.get(r))
    tipos = {(t, k) for t, k, _ in p}
    assert tipos == {('travada', '1'), ('parada', 'a0'), ('antiga', 'velha')}, p
    # 08/12: cadeia sem sinal há 30 h (a K16 de 06/12) não é religada
    p2 = problemas(agora, {'k16': {'atualizado': iso(30), 'run': '6'}}, [],
                   lambda r: {'status': 'completed', 'updated_at': iso(29)})
    assert [t for t, _, _ in p2] == ['antiga'], p2
    print('vigia: teste sintético ok', flush=True)


if __name__ == '__main__':
    if os.environ.get('VIGIA_SINTETICO') == '1':
        _teste_sintetico()
        sys.exit(0)
    sys.exit(agir())
