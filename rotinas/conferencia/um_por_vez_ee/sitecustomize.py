# UMA EXPORTAÇÃO POR VEZ NO EARTH ENGINE, PARA TODO SCRIPT QUE A FILA RODA (regra do responsável, 04/12/2026 ~23h,
# Brasília: "tudo esta sendo pedido em forma cascata e ao mesmo tempo, atualize tudo para que faça 1 busca por vez").
# A fila (rotinas/conferencia/fila.py) põe esta pasta no PYTHONPATH com UM_POR_VEZ=1; o Python carrega este arquivo ao
# começar e troca ee.batch.Task.start por uma versão que, antes de enviar, espera não haver NENHUMA tarefa da conta
# (desta fila, de outra cadeia ou do motor) em READY ou RUNNING. Nenhum script é mudado; o que cada um calcula não muda.
# [12/12/2026 ~01h, Brasília; mudança do responsável na regra de 1 por vez, só para a montagem da V19R: "Teste mandar 3
# por vez se estourar o limite voltamos a 1 por vez"] a tarefa da fila pode pôr EE_MAX_ABERTAS (hoje só v19r_asset, = 5; era 3 até 12/12 01h10):
# envia enquanto houver MENOS que esse número de tarefas abertas na conta. "Estourar o limite" = o Earth Engine recusar o
# envio (cota, muitas tarefas, recurso esgotado) ou qualquer tarefa enviada por este processo terminar FAILED: aí volta
# sozinho para 1 por vez (e avisa no LOG) e grava ESTOUROU.txt nesta pasta: as rodadas seguintes também ficam em 1 até
# alguém apagar o arquivo. Sem a variável: 1 por vez, como antes.
import os
import sys
import time


def _instalar():
    if os.environ.get('UM_POR_VEZ') != '1':
        return
    import importlib.abc
    import importlib.machinery

    class _Gancho(importlib.abc.MetaPathFinder):
        def find_spec(self, nome, caminho, alvo=None):
            if nome != 'ee.batch':
                return None
            sys.meta_path.remove(self)
            spec = importlib.machinery.PathFinder.find_spec(nome, caminho)
            if spec is None:
                return None
            carregar = spec.loader.exec_module

            def exec_module(mod):
                carregar(mod)
                _trocar(mod)
            spec.loader.exec_module = exec_module
            return spec
    sys.meta_path.insert(0, _Gancho())


def abertas(lista):
    return [t for t in lista if t.get('state') in ('READY', 'RUNNING', 'PENDING', 'SUBMITTED', 'CANCEL_REQUESTED')]


ESTOUROU = os.environ.get('EE_ESTOUROU_ARQ') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ESTOUROU.txt')


def voltar_a_um(estado, motivo):
    estado['max'] = 1
    print(f'   [uma por vez] {motivo}; volta a 1 por vez (e fica em 1 nas próximas rodadas: {os.path.basename(ESTOUROU)})',
          flush=True)
    try:
        with open(ESTOUROU, 'a', encoding='utf-8') as f:
            f.write(f"{time.strftime('%d/%m/%Y %H:%M')} UTC: {motivo}\n")
    except OSError:
        pass


LIMITE_EE = ('quota', 'too many', 'resource_exhausted', 'resource exhausted', 'rate limit', 'concurrent', 'limit exceeded')


def estourou(msg):
    """O erro do Earth Engine é de limite (cota, tarefas simultâneas, recurso esgotado)?"""
    m = str(msg).lower()
    return any(k in m for k in LIMITE_EE)


def max_abertas(estado, lista, meus):
    """Quantas tarefas abertas a conta pode ter para este processo enviar mais uma (1 se não pediu mais, ou se já
    estourou: falha de alguma tarefa que ESTE processo enviou)."""
    if estado['max'] > 1:
        falhas = [t for t in lista if t.get('id') in meus and t.get('state') == 'FAILED']
        if falhas:
            voltar_a_um(estado, f"{falhas[0].get('description', '')} falhou "
                                f"({str(falhas[0].get('error_message', '?'))[:120]})")
    return estado['max']


def _trocar(batch):
    original = batch.Task.start
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 330)
    try:
        pedido = max(1, int(os.environ.get('EE_MAX_ABERTAS') or 1))
    except ValueError:
        pedido = 1
    if pedido > 1 and os.path.exists(ESTOUROU):
        print(f'   [uma por vez] {os.path.basename(ESTOUROU)} existe (limite já estourou antes): 1 por vez', flush=True)
        pedido = 1
    estado = {'max': pedido}
    # [12/12 01h15, "Esse delay que me mata" do responsável] intervalo entre consultas da lista de tarefas: 60 s por
    # padrão; a tarefa pode pôr EE_ESPERA_S (v19r_asset: 5 s, pedido do responsável em 12/12 01h20) para mandar o próximo dia logo que uma vaga abre
    try:
        espera = max(5.0, float(os.environ.get('EE_ESPERA_S') or 60))
    except ValueError:
        espera = 60.0
    meus = set()
    if pedido > 1:
        print(f'   [uma por vez] até {pedido} exportações abertas (EE_MAX_ABERTAS); volta a 1 se estourar', flush=True)
    # [12/12 01h31, "Está com muito delay ainda o que consegue fazer?" do responsável] a lista completa de tarefas da
    # conta (ee.data.getTaskList) vem em páginas de 500 e leva dezenas de segundos com o histórico grande; pedida antes
    # de CADA envio, ela era a maior parte do tempo entre um dia e outro. Com EE_LISTA_S (v19r_asset: 60 s), a lista
    # completa vem no máximo uma vez nesse intervalo (para contar as tarefas de outras cadeias e do motor e ver falhas);
    # entre uma e outra, só as tarefas que ESTE processo abriu são consultadas, uma a uma por id (rápido). Quando a
    # conta está cheia e há tarefas de fora abertas, espera a próxima lista completa para ver se elas acabaram.
    # Sem a variável (ou 0): lista completa antes de cada envio, como antes.
    try:
        lista_s = max(0.0, float(os.environ.get('EE_LISTA_S') or 0))
    except ValueError:
        lista_s = 0.0
    cache = {'t': None, 'outros': 0, 'meus_ab': set()}

    def contar():
        import ee
        agora = time.time()
        if lista_s <= 0 or cache['t'] is None or agora - cache['t'] >= lista_s:
            lista = ee.data.getTaskList()
            cache['t'] = agora
            ab = abertas(lista)
            vistos = {t.get('id') for t in lista}
            # as que este processo acabou de abrir e ainda não aparecem na lista continuam contando como abertas
            cache['meus_ab'] = {t.get('id') for t in ab if t.get('id') in meus} | (cache['meus_ab'] - vistos)
            cache['outros'] = sum(1 for t in ab if t.get('id') not in meus)
            return cache['outros'] + len(cache['meus_ab']), max_abertas(estado, lista, meus)
        if cache['meus_ab']:
            for t in ee.data.getTaskStatus(sorted(cache['meus_ab'])):
                if t.get('state') == 'FAILED':
                    max_abertas(estado, [t], meus)
                if t.get('state') in ('COMPLETED', 'FAILED', 'CANCELLED'):      # UNKNOWN (ainda não visível): segue aberta
                    cache['meus_ab'].discard(t.get('id'))
        return cache['outros'] + len(cache['meus_ab']), estado['max']

    def start(self, *a, **k):
        avisou = False
        while True:
            try:
                n_ab, mx = contar()
            except Exception as e:  # noqa: BLE001
                print(f'   [uma por vez] lista de tarefas: {str(e)[:100]}', flush=True)
                cache['t'] = None
                n_ab, mx = 0, 1                                  # como antes: sem a lista, envia 1
            if n_ab < mx:
                try:
                    r = original(self, *a, **k)
                except Exception as e:  # noqa: BLE001
                    if estado['max'] > 1 and estourou(e):
                        voltar_a_um(estado, f'o Earth Engine recusou o envio ({str(e)[:120]})')
                        continue
                    raise
                if getattr(self, 'id', None):
                    meus.add(self.id)
                    cache['meus_ab'].add(self.id)
                return r
            if not avisou:
                print(f'   [uma por vez] {n_ab} tarefa(s) do Earth Engine abertas (máximo {mx}); esperando para enviar '
                      f'{getattr(self, "config", {}).get("description", "")}', flush=True)
                avisou = True
            if time.time() > limite - 10 * 60:
                print('   [uma por vez] o tempo deste job acabou esperando a vez; a fila retoma.', flush=True)
                raise SystemExit(3)
            time.sleep(espera)
    if getattr(original, '__name__', '') != '_bloqueado':      # trava de somente leitura de cada script continua
        batch.Task.start = start


def _um_fio():
    """Os scripts que pediam ao Earth Engine em paralelo (ThreadPoolExecutor com 3 a 6 fios) passam a pedir um de
    cada vez: o número de fios vira 1 (a ordem e as contas não mudam)."""
    if os.environ.get('UM_POR_VEZ') != '1':
        return
    import concurrent.futures as cf
    import concurrent.futures.thread as cft
    orig = cft.ThreadPoolExecutor.__init__

    def init(self, max_workers=None, *a, **k):
        orig(self, 1, *a, **k)
    cft.ThreadPoolExecutor.__init__ = init
    cf.ThreadPoolExecutor = cft.ThreadPoolExecutor


_instalar()
_um_fio()
