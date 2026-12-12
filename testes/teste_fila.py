# Testes de comportamento da fila da conferência (rotinas/conferencia/fila.py), sem rede, sem Earth Engine e sem Git.
# Roda uma CÓPIA da fila numa pasta temporária, com tarefas falsas (python -c "exit(N)"): os arquivos de estado e os
# LOGs de verdade nunca são lidos nem gravados. Rodar: python testes/teste_fila.py
import importlib.util
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REAL = os.path.dirname(AQUI)
BRT = timezone(timedelta(hours=-3))
falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


def sai(codigo):
    return [sys.executable, '-c', f'raise SystemExit({codigo})']


def fila_isolada(so=''):
    """Cópia da fila e do estado.py numa raiz temporária; devolve o módulo carregado."""
    raiz = tempfile.mkdtemp(prefix='teste_fila_')
    os.makedirs(os.path.join(raiz, 'rotinas', 'conferencia'))
    shutil.copy(os.path.join(RAIZ_REAL, 'rotinas', 'estado.py'), os.path.join(raiz, 'rotinas', 'estado.py'))
    shutil.copy(os.path.join(RAIZ_REAL, 'rotinas', 'conferencia', 'fila.py'),
                os.path.join(raiz, 'rotinas', 'conferencia', 'fila.py'))
    os.environ.pop('GITHUB_ACTIONS', None)              # subir() e o vigia só agem no GitHub
    os.environ['FILA_SO'] = so
    sys.modules.pop('estado', None)
    spec = importlib.util.spec_from_file_location(f'fila_{len(_RAIZES)}', os.path.join(raiz, 'rotinas', 'conferencia', 'fila.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    _RAIZES.append(raiz)
    return m


_RAIZES = []
MEIO_DIA = datetime(2026, 12, 3, 12, 0, tzinfo=BRT)

try:
    print('[dependências e condições de pode()]')
    f = fila_isolada()
    a = {'id': 'a', 'nome': 'a', 'cmd': sai(0), 'min': 1}
    b = {'id': 'b', 'nome': 'b', 'cmd': sai(0), 'min': 1, 'depois_de': 'a'}
    c = {'id': 'c', 'nome': 'c', 'cmd': sai(0), 'min': 1, 'depois_de': ['a'], 'depois_de_ok': True}
    confere(f.pode(a, {}, MEIO_DIA, 300)[0], 'tarefa sem dependência pode rodar')
    confere(f.pode(b, {}, MEIO_DIA, 300) == (False, 'espera a'), 'depois_de: espera a anterior terminar')
    for s in ('pendente', 'rodando'):
        confere(not f.pode(b, {'a': {'situacao': s}}, MEIO_DIA, 300)[0], f'depois_de: anterior {s} segura')
    confere(f.pode(b, {'a': {'situacao': 'ok'}}, MEIO_DIA, 300)[0], 'depois_de: anterior ok libera')
    # [12/12, "pode corrigir a trava"] anterior falhou SEGURA por padrão; só 'depois_de_ok': False solta
    confere(f.pode(b, {'a': {'situacao': 'falhou'}}, MEIO_DIA, 300) == (False, 'a falhou: corrigir e liberar antes'),
            'depois_de: anterior falhou segura (padrão)')
    confere(f.pode(dict(b, depois_de_ok=False), {'a': {'situacao': 'falhou'}}, MEIO_DIA, 300)[0],
            "depois_de_ok False: anterior falhou solta (só de propósito)")
    confere(not f.pode(c, {'a': {'situacao': 'falhou'}}, MEIO_DIA, 300)[0], 'depois_de_ok: anterior falhou segura')
    confere(f.pode(a, {'a': {'situacao': 'ok'}}, MEIO_DIA, 300) == (False, 'já feita'), 'ok não roda de novo')
    confere(f.pode(a, {'a': {'situacao': 'falhou'}}, MEIO_DIA, 300) == (False, 'já feita'), 'falhou não roda de novo')
    confere(f.pode(a, {'a': {'situacao': 'pendente', 'tentativas': 0}}, MEIO_DIA, 300)[0],
            'liberada à mão (pendente, 0 tentativas) roda de novo')
    grande = dict(a, so_disparo=True)
    confere(not f.pode(grande, {}, MEIO_DIA, 300)[0], 'so_disparo: fora de uma cadeia não roda')
    confere(not f.pode(dict(a, min=100), {}, MEIO_DIA, 140)[0], 'não começa se 1,5 x min não cabe no tempo que sobra')
    confere(f.pode(dict(a, min=100), {}, MEIO_DIA, 151)[0], 'começa se 1,5 x min cabe')
    confere(not f.pode(dict(a, nao_antes='2026-12-04'), {}, MEIO_DIA, 300)[0], 'nao_antes: antes da data não roda')
    confere(f.pode(dict(a, nao_antes='2026-12-03'), {}, MEIO_DIA, 300)[0], 'nao_antes: no dia roda')

    print('[depois_de_mais_novo_que: prova mais nova que o último asset]')
    g = {'id': 'g', 'nome': 'g', 'cmd': sai(0), 'min': 1, 'depois_de': ['p1', 'p2'], 'depois_de_mais_novo_que': 'r'}
    ok_ = lambda q: {'situacao': 'ok', 'fim': q}  # noqa: E731
    confere(f.pode(g, {'r': ok_('11/12 10:00'), 'p1': ok_('11/12 11:00'), 'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'provas ok e mais novas que o asset: libera')
    confere(not f.pode(g, {'r': ok_('11/12 11:30'), 'p1': ok_('11/12 11:00'), 'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'uma prova mais velha que o último asset: segura')
    confere(not f.pode(g, {'r': ok_('11/12 11:00'), 'p1': ok_('11/12 11:00'), 'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'prova do mesmo minuto do asset: segura')
    confere(not f.pode(g, {'p1': ok_('11/12 11:00'), 'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'asset sem registro: segura')
    for s_ in ({'situacao': 'rodando', 'inicio': '11/12 09:00'}, {'situacao': 'falhou', 'fim': '11/12 09:00'},
               {'situacao': 'pendente', 'tentativas': 0}):
        confere(not f.pode(g, {'r': s_, 'p1': ok_('11/12 11:00'), 'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
                f"asset {s_['situacao']}: segura")
    confere(not f.pode(g, {'r': {'situacao': 'ok'}, 'p1': ok_('11/12 11:00'), 'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'asset ok sem horário (editado à mão): segura')
    confere(not f.pode(g, {'r': ok_('11/12 10:00'), 'p1': dict(ok_('11/12 11:00'), inicio='11/12 09:50'),
                           'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'prova que começou antes de o asset terminar: segura')
    confere(f.pode(g, {'r': ok_('11/12 10:00'), 'p1': dict(ok_('11/12 11:00'), inicio='11/12 10:05'),
                       'p2': ok_('11/12 12:00')}, MEIO_DIA, 300)[0],
            'prova que começou depois do asset: libera')

    print('[tarefas de verdade: anterior falhou segura todas; gravação da V1.9 exige as provas da V19R]')
    real = fila_isolada()
    os.environ['FILA_SO'] = 'teste'                     # so_disparo só passa dentro de uma cadeia
    com_dep = [t for t in real.TAREFAS if t.get('depois_de')]
    soltas = [t['id'] for t in com_dep if t.get('depois_de_ok') is False]
    confere(not soltas, f"nenhuma tarefa solta com a anterior falhada ({', '.join(soltas) or 'nenhuma'})")
    soltas_ = []
    for t in com_dep:
        d = [t['depois_de']] if isinstance(t['depois_de'], str) else t['depois_de']
        r_ = real.pode(t, {x: {'situacao': 'falhou', 'fim': '11/12 10:00'} for x in d}, MEIO_DIA, 10000)
        soltas_ += [] if r_[0] is False and 'falhou' in r_[1] else [t['id']]
    confere(not soltas_, f"{len(com_dep)} tarefas com depois_de: anterior falhou segura todas "
                        f"({', '.join(soltas_) or 'nenhuma solta'})")
    por_id = {t['id']: t for t in real.TAREFAS}
    for tid in ('gravar_v19_backup', 'gravar_v19', 'v19d_rodar'):
        t = por_id[tid]
        d = [t['depois_de']] if isinstance(t['depois_de'], str) else t['depois_de']
        confere(set(real.PROVAS_V19R) <= set(d) and t.get('depois_de_mais_novo_que') == 'v19r_asset',
                f'{tid}: exige v19r_conferir, v19r_tecnica e v19d_prova mais novas que o v19r_asset')
        novas = {x: ok_('11/12 12:00') for x in d}
        confere(real.pode(t, dict(novas, v19r_asset=ok_('11/12 10:00')), MEIO_DIA, 10000)[0],
                f'{tid}: provas ok depois do asset: libera')
        confere(not real.pode(t, dict(novas, v19r_asset=ok_('11/12 13:00')), MEIO_DIA, 10000)[0],
                f'{tid}: asset refeito depois das provas: segura')
    os.environ['FILA_SO'] = ''

    print('[janela da K26]')
    k = {'id': 'k', 'nome': 'k', 'cmd': sai(0), 'min': 60, 'k26': True, 'ano2026': False}
    confere(not f.pode(k, {}, MEIO_DIA.replace(hour=6), 300)[0], 'K26 histórica não começa antes das 7h')
    confere(f.pode(k, {}, MEIO_DIA.replace(hour=8), 300)[0], 'K26 histórica começa às 8h')
    confere(not f.pode(k, {}, MEIO_DIA.replace(hour=22), 300)[0], 'K26 não começa se não acaba antes das 22h50')
    confere(f.minutos_ate_janela_k26(MEIO_DIA.replace(hour=6), False) == 60, 'faltam 60 min às 6h (histórico)')
    confere(f.minutos_ate_janela_k26(MEIO_DIA, True) == 0, 'ao meio-dia a janela de 2026 está aberta')

    print('[motor de hoje: só leitura de uma lista de rodadas]')
    agora = datetime(2026, 12, 3, 9, 0)
    ok_noite = {'status': 'completed', 'conclusion': 'success', 'created_at': '2026-12-03T02:10:00Z'}
    confere(f.motor_de_hoje_terminou(agora, [ok_noite]), 'rodada da noite com sucesso: terminou')
    confere(not f.motor_de_hoje_terminou(agora, [ok_noite, {'status': 'in_progress', 'conclusion': None,
                                                           'created_at': '2026-12-03T08:00:00Z'}]),
            'outra rodada em andamento: ainda não')
    confere(not f.motor_de_hoje_terminou(agora, [dict(ok_noite, created_at='2026-12-02T01:00:00Z')]),
            'só a rodada de anteontem: ainda não')

    print('[rodar(): código de saída -> situação]')
    st = {}
    f.rodar(dict(a, cmd=sai(0)), st, 300)
    confere(st['a']['situacao'] == 'ok' and st['a']['codigo'] == 0, 'código 0 -> ok')
    st = {}
    p = dict(a, id='p', cmd=sai(3), parcial=True)
    f.rodar(p, st, 300)
    confere(st['p']['situacao'] == 'pendente' and st['p']['tentativas'] == 0 and st['p']['parciais'] == 1,
            'código 3 -> pendente, não conta tentativa, conta 1 parcial')
    for _ in range(f.MAX_PARCIAIS - 1):
        f.rodar(p, st, 300)
    confere(st['p']['situacao'] == 'falhou', f'{f.MAX_PARCIAIS} parciais seguidas -> falhou')
    st = {}
    q = dict(a, id='q', cmd=sai(1))
    for i in range(f.MAX_TENTATIVAS):
        f.rodar(q, st, 300)
        esperado = 'falhou' if i + 1 == f.MAX_TENTATIVAS else 'pendente'
        confere(st['q']['situacao'] == esperado, f'erro na tentativa {i + 1} -> {esperado}')
    st = {'a': {'tentativas': 0, 'fim': 'velho', 'codigo': 9}}
    f.rodar(dict(a, cmd=[sys.executable, '-c', 'import time; time.sleep(0.01)']), st, 300)
    confere(st['a']['codigo'] == 0 and st['a']['fim'] != 'velho', 'campos da tentativa anterior não ficam')
    confere(os.path.exists(os.path.join(f.LOGS, 'a.txt')), 'LOG da tarefa gravado em logs/<id>.txt')

    print('[cadeias: estado separado por cadeia]')
    f2 = fila_isolada(so='x,y')
    confere(os.path.basename(f2.ARQ_ESTADO) == 'fila_estado_x_y.json', 'cadeia x,y grava em fila_estado_x_y.json')
    f2.TAREFAS = [dict(a, id='x'), dict(a, id='y')]
    f2.gravar({'x': {'situacao': 'ok'}, 'outra': {'situacao': 'rodando'}})
    gravado = json.load(open(f2.ARQ_ESTADO))
    confere(set(gravado) == {'x'}, 'a cadeia guarda só as tarefas dela')
    outro = os.path.join(os.path.dirname(f2.ARQ_ESTADO), 'fila_estado_x_z.json')
    json.dump({'x': {'situacao': 'falhou', 'fim': '02/12 10:00'}}, open(outro, 'w'))
    json.dump({'x': {'situacao': 'ok', 'fim': '03/12 10:00'}}, open(f2.ARQ_ESTADO, 'w'))
    confere(f2.situacao_dep('x', {'x': {'situacao': 'ok', 'fim': '03/12 10:00'}}) == 'ok',
            'dependência: vale a entrada mais nova entre as cadeias (ok de hoje > falhou de ontem)')
    json.dump({'x': {'situacao': 'pendente', 'tentativas': 0}}, open(outro, 'w'))
    confere(f2.situacao_dep('x', {'x': {'situacao': 'falhou', 'fim': '03/12 10:00'}}) == 'pendente',
            'dependência: liberada à mão em outra cadeia conta como a mais nova')
    confere(f2.ler().get('x', {}).get('situacao') == 'ok', 'ler(): o arquivo da própria cadeia tem prioridade')
finally:
    for r in _RAIZES:
        shutil.rmtree(r, ignore_errors=True)

print()
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} TESTE(S) FALHARAM')
sys.exit(1 if falhas else 0)
