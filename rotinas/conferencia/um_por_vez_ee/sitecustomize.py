# UMA EXPORTAÇÃO POR VEZ NO EARTH ENGINE, PARA TODO SCRIPT QUE A FILA RODA (regra do responsável, 04/12/2026 ~23h,
# Brasília: "tudo esta sendo pedido em forma cascata e ao mesmo tempo, atualize tudo para que faça 1 busca por vez").
# A fila (rotinas/conferencia/fila.py) põe esta pasta no PYTHONPATH com UM_POR_VEZ=1; o Python carrega este arquivo ao
# começar e troca ee.batch.Task.start por uma versão que, antes de enviar, espera não haver NENHUMA tarefa da conta
# (desta fila, de outra cadeia ou do motor) em READY ou RUNNING. Nenhum script é mudado; o que cada um calcula não muda.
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


def _trocar(batch):
    original = batch.Task.start
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 330)

    def start(self, *a, **k):
        import ee
        avisou = False
        while True:
            try:
                ab = abertas(ee.data.getTaskList())
            except Exception as e:  # noqa: BLE001
                print(f'   [uma por vez] lista de tarefas: {str(e)[:100]}', flush=True)
                ab = []
            if not ab:
                break
            if not avisou:
                print(f'   [uma por vez] {len(ab)} tarefa(s) do Earth Engine abertas; esperando para enviar '
                      f'{getattr(self, "config", {}).get("description", "")}', flush=True)
                avisou = True
            if time.time() > limite - 10 * 60:
                print('   [uma por vez] o tempo deste job acabou esperando a vez; a fila retoma.', flush=True)
                raise SystemExit(3)
            time.sleep(60)
        return original(self, *a, **k)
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
