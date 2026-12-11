"""Teste da virada do ano nas marcas 'dd/mm HH:MM' (sem ano) da fila, do encadeamento e do estado da sessão.
Rodar: python3 rotinas/conferencia/teste_virada_ano.py (sai com erro se alguma conferência falhar)."""
import importlib.util
import os
import sys
from datetime import datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def carregar(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(RAIZ, caminho))
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.join(RAIZ, caminho)))
    spec.loader.exec_module(m)
    return m


def conferir(nome, quando, agora, pendente_mais_nova=True):
    dez = {'situacao': 'ok', 'fim': '30/12 23:10'}
    jan = {'situacao': 'ok', 'fim': '02/01 08:00'}
    mesmo = {'situacao': 'ok', 'fim': '10/12 08:00'}
    depois = {'situacao': 'ok', 'fim': '11/12 09:00'}
    falhas = []
    if not quando(jan, agora) > quando(dez, agora):
        falhas.append('em janeiro, 02/01 deveria ser mais novo que 30/12')
    if not quando(depois, datetime(2026, 12, 11, 12)) > quando(mesmo, datetime(2026, 12, 11, 12)):
        falhas.append('no mesmo ano, 11/12 deveria ser mais novo que 10/12')
    if pendente_mais_nova and not quando({'situacao': 'pendente', 'tentativas': 0}, agora) > quando(jan, agora):
        falhas.append('liberada à mão (pendente sem hora) deveria contar como a mais nova')
    if not quando({'situacao': 'ok'}, agora) < quando(dez, agora):
        falhas.append('marca sem hora deveria contar como a mais velha')
    bis = {'situacao': 'ok', 'fim': '29/02 10:00'}
    if not quando(bis, datetime(2028, 3, 2)) > quando(dez, datetime(2028, 3, 2)):
        falhas.append('em 02/03/2028, 29/02 (de 2028) deveria ficar depois de 30/12 (de 2027)')
    if not quando(bis, datetime(2029, 3, 2)) < quando({'situacao': 'ok', 'fim': '01/03 10:00'}, datetime(2029, 3, 2)):
        falhas.append('em 2029 (ano sem 29/02), 29/02 deveria ser lida como de 2028, antes de 01/03/2029')
    for f in falhas:
        print(f'❌ {nome}: {f}')
    return not falhas


if __name__ == '__main__':
    agora = datetime(2027, 1, 3, 10, 0)
    os.environ.setdefault('FILA_SO', 'teste_virada_ano_nenhuma')
    fila = carregar('fila', 'rotinas/conferencia/fila.py')
    enc = carregar('encadear', 'rotinas/conferencia/encadear.py')
    est = carregar('estado_sab', '.claude/hooks/estado_sab.py')
    ok = all([conferir('fila.py', fila._quando, agora), conferir('encadear.py', enc._quando, agora, pendente_mais_nova=False),
              conferir('estado_sab.py', est.quando, agora)])
    print('✅ virada do ano: ok' if ok else '❌ virada do ano: falhou')
    sys.exit(0 if ok else 1)
