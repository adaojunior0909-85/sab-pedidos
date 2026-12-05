# CANCELA TAREFAS DO EARTH ENGINE PELO PREFIXO DO NOME (pedido do responsável, 04/12/2026 23h04, Brasília: "cancele
# todos esses", lista de tarefas K16_* e RES_modis_*). Só cancela tarefas em READY/RUNNING/PENDING com esses prefixos;
# nada é apagado (nem assets nem arquivos do Drive). No fim confere que nenhuma ficou ativa e escreve o resultado em
# rotinas/conferencia/CANCELAMENTO_EE.md.
#     python rotinas/conferencia/cancelar_ee.py K16_ RES_modis_
import os
import sys
import time
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
ATIVAS = ('READY', 'RUNNING', 'PENDING', 'SUBMITTED')


def main(prefixos):
    import ee
    import sab_pedido as sp
    ee.Initialize(project=sp.PROJETO)
    alvo = [t for t in ee.data.getTaskList() if t.get('state') in ATIVAS
            and str(t.get('description', '')).startswith(tuple(prefixos))]
    falhas = []
    for t in alvo:
        try:
            ee.data.cancelTask(t['id'])
        except Exception as e:  # noqa: BLE001
            falhas.append((t.get('description'), str(e)[:120]))
    time.sleep(30)
    restam = [t for t in ee.data.getTaskList() if t.get('state') in ATIVAS
              and str(t.get('description', '')).startswith(tuple(prefixos))]
    outras = [t.get('description') for t in ee.data.getTaskList() if t.get('state') in ATIVAS
              and not str(t.get('description', '')).startswith(tuple(prefixos))]
    agora = datetime.now(timezone(timedelta(hours=-3))).strftime('%d/%m/%Y %H:%M')
    L = [f'# Cancelamento de tarefas do Earth Engine ({agora}, Brasília)', '',
         f'Prefixos: {", ".join(prefixos)}. Pedido do responsável (04/12 23h04: "cancele todos esses").', '',
         f'- Canceladas: {len(alvo) - len(falhas)} de {len(alvo)} ativas.',
         f'- Ainda ativas com esses prefixos depois de 30 s: {len(restam)}'
         + (f' ({", ".join(t.get("description", "") + " " + t.get("state", "") for t in restam[:20])})' if restam else ''),
         f'- Outras tarefas ativas na conta (não mexidas): {len(outras)}' + (f' ({", ".join(outras[:10])})' if outras else ''),
         *[f'- Não consegui cancelar {d}: {e}' for d, e in falhas], '']
    open(os.path.join(AQUI, 'CANCELAMENTO_EE.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0 if not restam or all(t.get('state') == 'CANCEL_REQUESTED' for t in restam) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:] or ['K16_', 'RES_modis_']))
