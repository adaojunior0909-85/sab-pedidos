# Testes da trava de exportações do Earth Engine (rotinas/conferencia/um_por_vez_ee/sitecustomize.py), sem rede: um "ee"
# falso com a lista de tarefas em memória. Rodar: python testes/teste_um_por_vez_ee.py
import importlib.util
import os
import sys
import tempfile
import types

AQUI = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(os.path.dirname(AQUI), 'rotinas', 'conferencia', 'um_por_vez_ee', 'sitecustomize.py')
falhas = 0
MARCA = os.path.join(tempfile.mkdtemp(prefix='teste_ee_'), 'ESTOUROU.txt')
os.environ['EE_ESTOUROU_ARQ'] = MARCA                  # a marca real (na pasta da fila) nunca é tocada


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


def carregar(max_abertas):
    os.environ.pop('UM_POR_VEZ', None)                  # não instala o gancho de import no processo de teste
    if max_abertas is None:
        os.environ.pop('EE_MAX_ABERTAS', None)
    else:
        os.environ['EE_MAX_ABERTAS'] = str(max_abertas)
    spec = importlib.util.spec_from_file_location('scz_teste', ARQ)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class Conta:
    """Lista de tarefas falsa: cada envio abre uma tarefa RUNNING; dormir 60 s termina a mais velha."""
    def __init__(self, recusa=None, falha_id=None):
        self.t, self.n, self.recusa, self.falha_id, self.max_visto, self.hist = [], 0, recusa, falha_id, 0, []

    def lista(self):
        return [dict(x) for x in self.t]

    def enviar(self, task):
        if self.recusa and self.recusa[0] > 0:
            self.recusa[0] -= 1
            raise RuntimeError(self.recusa[1])
        self.n += 1
        task.id = f'T{self.n}'
        self.t.append({'id': task.id, 'description': task.config['description'], 'state': 'RUNNING'})
        self.max_visto = max(self.max_visto, sum(x['state'] == 'RUNNING' for x in self.t))
        self.hist.append((task.id, sum(x['state'] == 'RUNNING' for x in self.t), any(x['state'] == 'FAILED' for x in self.t)))

    def passar_tempo(self, s):
        for x in self.t:
            if x['state'] == 'RUNNING':
                x['state'] = 'FAILED' if x['id'] == self.falha_id else 'COMPLETED'
                if x['state'] == 'FAILED':
                    x['error_message'] = 'Computation timed out.'
                return


def rodar(max_abertas, n_tarefas, abertas_antes=0, manter_marca=False, **kw):
    if not manter_marca and os.path.exists(MARCA):
        os.remove(MARCA)
    m = carregar(max_abertas)
    conta = Conta(**kw)
    conta.t += [{'id': f'M{i}', 'description': 'motor', 'state': 'RUNNING'} for i in range(abertas_antes)]
    ee = types.ModuleType('ee')
    ee.data = types.SimpleNamespace(getTaskList=conta.lista)
    sys.modules['ee'] = ee

    class Task:
        def __init__(self, d):
            self.config, self.id = {'description': d}, None

        def start(self):
            conta.enviar(self)
    batch = types.SimpleNamespace(Task=Task)
    m.time.sleep = conta.passar_tempo
    m._trocar(batch)
    for i in range(n_tarefas):
        batch.Task(f'SIM_V19R_{i}').start()
    return conta, m


print('[1 por vez, como antes]')
c, _ = rodar(None, 6)
confere(c.n == 6 and c.max_visto == 1, f'sem EE_MAX_ABERTAS: 6 enviadas, no máximo 1 aberta (visto {c.max_visto})')
c, _ = rodar(None, 2, abertas_antes=1)
confere(c.max_visto == 1, f'tarefa do motor aberta: espera ela acabar (máximo aberto {c.max_visto})')

print('[3 por vez]')
c, _ = rodar(3, 9)
confere(c.n == 9 and c.max_visto == 3, f'EE_MAX_ABERTAS=3: 9 enviadas, no máximo 3 abertas (visto {c.max_visto})')
c, _ = rodar(3, 4, abertas_antes=2)
confere(c.max_visto == 3, f'tarefas de outra cadeia contam no limite de 3 (máximo aberto, contando as 2: {c.max_visto})')

print('[estourou: volta a 1 por vez]')
c, m = rodar(3, 6, recusa=[1, 'Too many tasks already in the queue (3000). Please wait.'])
confere(c.n == 6, 'recusa de limite do Earth Engine: o dia é reenviado (6 de 6, nenhum perdido nem duplicado)')
descs = [x['description'] for x in c.t]
confere(len(descs) == len(set(descs)), 'nenhum dia enviado duas vezes')
confere(c.max_visto == 1, f'depois da recusa: no máximo 1 aberta (visto {c.max_visto})')
confere(os.path.exists(MARCA), 'estourou: grava a marca para as próximas rodadas')
c, _ = rodar(3, 5, manter_marca=True)
confere(c.max_visto == 1, f'rodada seguinte com a marca: 1 por vez (visto {c.max_visto})')
c, _ = rodar(3, 8, falha_id='T2')
confere(c.n == 8, 'tarefa enviada por este processo falhou: os outros dias seguem')
depois = [n for _, n, ja_falhou in c.hist if ja_falhou]
confere(depois and max(depois) == 1, f'depois da falha, no máximo 1 aberta (visto {depois})')
confere(c.max_visto == 3, 'antes da falha, até 3 abertas')
try:
    rodar(3, 2, recusa=[1, 'Asset already exists'])
    confere(False, 'erro que não é de limite: sobe (não engole)')
except RuntimeError as e:
    confere('already exists' in str(e), 'erro que não é de limite: sobe (não engole)')
confere(carregar('x') is not None, 'EE_MAX_ABERTAS inválido: carrega (vale 1)')

print()
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} TESTE(S) FALHARAM')
sys.exit(1 if falhas else 0)
