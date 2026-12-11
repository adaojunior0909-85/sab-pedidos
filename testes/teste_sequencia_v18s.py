# Testes da sequência automática pós-V18E (03/12/2026): ordem e dependências da cadeia SEQ_V18S, janela do motor da K17
# e da K19, gancho do encadeamento (só a linha que espera a tarefa, sem disparar de verdade), embrulho da K17/K19 e o
# resumo final (sem comentar). Sem rede, sem Earth Engine e sem Git. Rodar: python testes/teste_sequencia_v18s.py
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CONF = os.path.join(RAIZ, 'rotinas', 'conferencia')
BRT = timezone(timedelta(hours=-3))
falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


def carregar(nome, arq, so=''):
    os.environ.pop('GITHUB_ACTIONS', None)
    os.environ['FILA_SO'] = so
    sys.path.insert(0, CONF)
    spec = importlib.util.spec_from_file_location(nome, arq)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


f0 = carregar('fila_tudo', os.path.join(CONF, 'fila.py'))
SEQ = f0.SEQ_V18S
print('[cadeia SEQ_V18S]')
ids = {t['id'] for t in f0.TAREFAS}
confere(all(x in ids for x in SEQ), 'todas as tarefas da sequência existem na fila')
confere(all(t.get('so_disparo') for t in f0.TAREFAS if t['id'] in SEQ), 'todas só rodam por disparo')
f = carregar('fila_seq', os.path.join(CONF, 'fila.py'), ','.join(SEQ))
confere([t['id'] for t in f.TAREFAS] == SEQ, 'na cadeia, a ordem é a da lista')
confere(f.TAREFAS[0].get('depois_de') == 'v18e_testes' and f.TAREFAS[0].get('depois_de_ok'),
        'o 1º passo espera a v18e_testes ok')
confere(all(t['depois_de'] == SEQ[i] and t['depois_de_ok'] for i, t in enumerate(f.TAREFAS[1:])),
        'cada passo depende do anterior ter ficado ok')
confere(all(t['min'] * 1.5 <= f.ORCAMENTO_MIN for t in f.TAREFAS), 'todo passo cabe num job inteiro (1,5 x min)')
confere(SEQ.index('metricas_completas') == SEQ.index('v18s_testes') + 1, 'métricas completas logo depois dos testes da V18S')
k1k7 = next(t for t in f0.TAREFAS if t['id'] == 'k1k7_k4')
confere('depois_de' not in k1k7, 'fora da cadeia, as K1–K7 continuam sem dependência (nada muda para elas)')
t9 = datetime(2026, 12, 3, 9, 0, tzinfo=BRT)
T_ = {t['id']: t for t in f.TAREFAS}
ik17 = SEQ.index('k17')
st = {x: {'situacao': 'ok'} for x in SEQ[:ik17]}
st['v18e_testes'] = {'situacao': 'ok'}
confere(f.pode(T_['k17'], st, t9, 320)[0], 'k17 começa depois do passo anterior ok (9h, fora da janela)')
st[SEQ[ik17 - 1]] = {'situacao': 'falhou'}
confere(f.pode(T_['k17'], st, t9, 320)[1].endswith('corrigir e liberar antes'), 'falha no passo anterior para a cadeia')

print('[janela do motor (K17 e K19)]')
# [2026.12.11] janela única 00h50-03h30 (motor disparado pelo Apps Script entre 01h e 02h)
confere(f.minutos_ate_motor(t9) == 950, '9h: faltam 950 min para as 00h50')
confere(f.minutos_ate_motor(t9.replace(hour=1)) == 0, '1h: dentro da janela')
confere(f.minutos_ate_motor(t9.replace(hour=3, minute=29)) == 0, '3h29: dentro da janela')
confere(f.minutos_ate_motor(t9.replace(hour=3, minute=30)) == 1280, '3h30: janela fechada; faltam 1280 min para as 00h50')
confere(f.minutos_ate_motor(t9.replace(hour=23, minute=30)) == 80, '23h30: faltam 80 min para as 00h50')
k17, k19 = T_['k17'], T_['k19']
st = {x: {'situacao': 'ok'} for x in SEQ[:ik17 + 1]}
st['v18e_testes'] = {'situacao': 'ok'}
meio = t9.replace(hour=23, minute=0)                 # [2026.12.11] 110 min até as 00h50
confere(f.pode(k19, st, meio, 320)[1] == 'fora do horário (janela do motor)', 'K19 não começa às 23h00 (precisa de 180)')
confere(f.pode(k19, st, t9.replace(hour=3, minute=40), 320)[0], 'K19 começa às 03h40')
st.pop('k17')
confere(f.pode(k17, st, meio, 320)[0], 'K17 começa às 23h00 (precisa de 90)')
confere(not f.pode(k17, st, t9.replace(hour=0, minute=0), 320)[0],
        'K17 não começa à 00h00 (50 min até as 00h50; precisa de 90)')

print('[gancho do encadeamento: só a linha que espera a tarefa]')
enc = carregar('encadear_t', os.path.join(CONF, 'encadear.py'))
regras = json.load(open(os.path.join(CONF, 'encadeamento.json'), encoding='utf-8'))
linha = [r for r in regras if r['disparar'] == ','.join(SEQ)]
confere(len(linha) == 1 and linha[0]['quando'] == ['v18e_testes'] and linha[0]['autorizado'].strip(),
        'encadeamento.json tem a linha autorizada da sequência, esperando a v18e_testes')
confere(linha and linha[0]['cadeia'] == 'v18e_ensaio_v18e_asset_v18e_testes', 'na cadeia que roda a v18e_testes')
tmp = tempfile.mkdtemp(prefix='enc_')
shutil.copy(os.path.join(CONF, 'encadeamento.json'), os.path.join(tmp, 'encadeamento.json'))
open(os.path.join(tmp, 'encadeado.json'), 'w').write('{}')        # como antes do disparo de verdade
enc.AQUI, enc.RAIZ = tmp, tmp
os.makedirs(os.path.join(tmp, 'registro'))
chamadas = []
enc.disparar = lambda so: chamadas.append(so)
cad = {'v18e_ensaio_v18e_asset_v18e_testes': {'v18e_testes': {'situacao': 'pendente'}}}
confere(enc.encadear(cad, so_quando='v18e_testes') == [] and not chamadas, 'v18e_testes pendente: não dispara')
confere(enc.encadear(cad, so_quando='v18e_asset') == [], 'outra tarefa ok não mexe nesta linha')
cad['v18e_ensaio_v18e_asset_v18e_testes']['v18e_testes']['situacao'] = 'ok'
confere(enc.encadear(cad, so_quando='v18e_asset') == [] and not chamadas, 'gancho de outra tarefa não dispara')
confere(enc.encadear(cad, so_quando='v18e_testes') == [','.join(SEQ)] and chamadas == [','.join(SEQ)],
        'v18e_testes ok: dispara a sequência uma vez')
confere(enc.encadear(cad, so_quando='v18e_testes') == [] and len(chamadas) == 1, 'não dispara de novo')
confere(not os.path.exists(os.path.join(tmp, 'registro', 'PAINEL_FILA.md')), 'o gancho não mexe no painel')

print('[embrulho da K17/K19]')
rk = carregar('rodar_k', os.path.join(RAIZ, 'rotinas', 'k17_k19', 'rodar.py'))
for q, v in rk.K.items():
    src = open(os.path.join(rk.VAL, v['arq']), encoding='utf-8').read()
    compile(src, v['arq'], 'exec')
    confere("BASE = '/content' if os.path.isdir('/content') else '.'" in src, f'{q}: grava na pasta atual fora do Colab')
    confere('_bloqueado' in src and 'ee.batch.Task.start = _bloqueado' in src, f'{q}: tem a trava de somente leitura')
    confere(v['fim'] in src, f'{q}: a marca do quadro final existe no código')
trab, dest = tempfile.mkdtemp(), tempfile.mkdtemp()
p = os.path.join(trab, 'validacao_K17_20261203_100000')
os.makedirs(os.path.join(p, 'sub'))
open(os.path.join(p, 'LOG_K17.txt'), 'w').write('...\nRESULTADO FINAL K17\n   P1 ✅\n')
open(os.path.join(p, 'sub', 'x.csv'), 'w').write('a;b\n')
open(p + '.zip', 'w').write('z')
open(os.path.join(p, 'y.zip'), 'w').write('z')
cop = rk.guardar(trab, 'K17', dest)
confere(sorted(cop) == ['LOG_K17.txt', os.path.join('sub', 'x.csv')], 'copia a pasta (com subpastas), sem zip')
confere(rk.terminou(dest, 'K17') and not rk.terminou(dest, 'K19'), 'reconhece o quadro final no LOG')
confere('google.colab.files' in rk.colab_falso(), 'google.colab.files falso')

print('[resumo final, sem comentar]')
arq = os.path.join(RAIZ, 'registro', 'FIM_SEQUENCIA_V18S.md')
antes = open(arq, encoding='utf-8').read() if os.path.exists(arq) else None
r = subprocess.run([sys.executable, os.path.join(CONF, 'fim_sequencia.py')], env=dict(os.environ, FIM_SECO='1', FILA_SO=''),
                   capture_output=True, text=True)
confere(r.returncode == 0 and os.path.exists(arq), 'fim_sequencia.py escreve o resumo (FIM_SECO=1)')
txt = open(arq, encoding='utf-8').read() if os.path.exists(arq) else ''
confere(all(s in txt for s in ('V18E', 'V18S', 'D36', 'K17', 'K19', 'K1–K7', 'pode')), 'o resumo tem todos os passos')
if antes is None:
    os.remove(arq)
else:
    open(arq, 'w', encoding='utf-8').write(antes)
if r.returncode:
    print(r.stderr[-2000:])

print(f'\n{"TUDO OK" if not falhas else f"{falhas} FALHA(S)"}')
sys.exit(1 if falhas else 0)
