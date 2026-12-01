# VIGIA DOS AGENDAMENTOS (pedido do responsável em 01/12/2026): o GitHub atrasa ou pula horários agendados. Toda vez que
# a fila ou o encadear rodam, este script confere as rotinas abaixo: se o último horário marcado já passou da folga e
# não houve nenhuma rodada desde então, dispara a rotina à mão (workflow_dispatch). Só as rotinas que só leem o Earth
# Engine e podem rodar duas vezes sem problema (o painel e a capa). O motor e a previsão ficam de fora.
#     python rotinas/conferencia/vigia_agendamentos.py          (VIGIA_SINTETICO=1: só o teste sintético)
import datetime as dt
import json
import os
import urllib.request

ROTINAS = [  # arquivo, cron (UTC, igual ao do .yml), folga em minutos
    ('rotina_encadear.yml', '27 1,4,7,10,13,16,19,22 * * *', 60),
    ('rotina_capa.yml', '37 20 * * *', 90),
]


def _campo(txt, lo, hi):
    vals = set()
    for parte in txt.split(','):
        passo = 1
        if '/' in parte:
            parte, p = parte.split('/')
            passo = int(p)
        if parte == '*':
            a, b = lo, hi
        elif '-' in parte:
            a, b = map(int, parte.split('-'))
        else:
            a = b = int(parte)
        vals.update(range(a, b + 1, passo))
    return vals


def ultimo_horario(cron, agora):
    """Último horário do cron (minuto hora dia mês dia-da-semana) até 'agora' (UTC)."""
    mi, ho, di, me, ds = cron.split()
    M, H, D, MM = _campo(mi, 0, 59), _campo(ho, 0, 23), _campo(di, 1, 31), _campo(me, 1, 12)
    DS = {d % 7 for d in _campo(ds, 0, 7)}
    t = agora.replace(second=0, microsecond=0)
    for _ in range(60 * 24 * 40):
        if (t.minute in M and t.hour in H and t.day in D and t.month in MM and (t.isoweekday() % 7) in DS):
            return t
        t -= dt.timedelta(minutes=1)
    return None


def atrasada(cron, folga, rodadas, agora):
    """rodadas: horários (UTC) de criação das últimas rodadas, de qualquer tipo. Devolve o horário perdido ou None."""
    h = ultimo_horario(cron, agora - dt.timedelta(minutes=folga))
    if h is None:
        return None
    return None if any(r >= h - dt.timedelta(minutes=5) for r in rodadas) else h


def _api(caminho, dados=None):
    tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    repo = os.environ.get('GITHUB_REPOSITORY', 'adaojunior0909-85/sab-pedidos')
    req = urllib.request.Request(f'https://api.github.com/repos/{repo}/{caminho}',
                                 data=json.dumps(dados).encode() if dados is not None else None,
                                 method='POST' if dados is not None else 'GET',
                                 headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json'})
    r = urllib.request.urlopen(req, timeout=60).read()
    return json.loads(r) if r else None


def vigiar():
    agora = dt.datetime.now(dt.timezone.utc)
    for arq, cron, folga in ROTINAS:
        try:
            runs = _api(f'actions/workflows/{arq}/runs?per_page=20')['workflow_runs']
            rodadas = [dt.datetime.fromisoformat(r['created_at'].replace('Z', '+00:00')) for r in runs]
            h = atrasada(cron, folga, rodadas, agora)
            if h is None:
                print(f'vigia: {arq} em dia', flush=True)
                continue
            _api(f'actions/workflows/{arq}/dispatches', {'ref': 'main'})
            print(f'vigia: {arq} não rodou no horário de {h:%d/%m %H:%M} UTC; disparada à mão agora', flush=True)
        except Exception as e:                         # a vigia nunca pode derrubar a fila
            print(f'vigia: {arq} não conferida ({e})', flush=True)


def sintetico():
    u = lambda *a: dt.datetime(*a, tzinfo=dt.timezone.utc)  # noqa: E731
    c = '27 1,4,7,10,13,16,19,22 * * *'
    assert ultimo_horario(c, u(2026, 12, 1, 7, 0)) == u(2026, 12, 1, 4, 27)
    assert ultimo_horario('37 20 * * *', u(2026, 12, 1, 7, 0)) == u(2026, 11, 30, 20, 37)
    assert ultimo_horario('17 11 3,17 * *', u(2026, 12, 1, 7, 0)) == u(2026, 11, 17, 11, 17)
    assert ultimo_horario('29 17 * * 1', u(2026, 12, 1, 7, 0)) == u(2026, 11, 30, 17, 29)       # segunda-feira
    # pulou 01:27 e 04:27 → atrasada; rodou às 04:50 → em dia; dentro da folga → em dia
    assert atrasada(c, 60, [u(2026, 11, 30, 22, 54)], u(2026, 12, 1, 7, 0)) == u(2026, 12, 1, 4, 27)
    assert atrasada(c, 60, [u(2026, 12, 1, 4, 50)], u(2026, 12, 1, 7, 0)) is None
    assert atrasada(c, 60, [u(2026, 12, 1, 4, 50)], u(2026, 12, 1, 8, 0)) is None
    assert atrasada(c, 60, [], u(2026, 12, 1, 8, 30)) == u(2026, 12, 1, 7, 27)
    print('✅ teste sintético da vigia: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('VIGIA_SINTETICO') != '1':
        vigiar()
