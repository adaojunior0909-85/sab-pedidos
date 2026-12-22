"""Medida da leitura dos postos da Hidroweb (item (13), roteiro da fase 1 do D39): tempo, memória e número de linhas.
SÓ LEITURA: não compara estações, não faz QC, não sorteia e não grava nada. Precisa do d17_2026-12-07.tar.gz (Release
pacotes-2026-12-07) já extraído numa pasta.
Uso: python3 -B medir_leitura.py <raiz do repositório> <pasta com d17/postos/> [processos]"""
import collections
import multiprocessing as mp
import os
import resource
import sys
import time

REPO, RAIZ = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(REPO, 'pesquisa', 'sab_v2'))
import leitura_d39 as L  # noqa: E402

INV = os.path.join(REPO, 'pesquisa', 'dados', 'd17', 'inventario.csv')
RL = L.regras_leitura_registradas()
RL['altura_do_anemômetro_da_ficha_m'], RL['passo_da_ficha'] = {}, {}
RL['cadastros_fora_da_lista'] = {'ANA convencional': {'caminho': INV, 'sha256': L.sha256_arquivo(INV)}}
LISTA = [x for x in L.ler_lista(os.path.join(REPO, 'pesquisa', 'resultados_d39', 'LISTA_CONGELADA_FASE1_D39.csv.gz'))
         if x['rede'] == 'ANA Hidroweb (pluviômetros)']


def parte(i):
    t = time.time()
    s = L.montar(LISTA[i:i + 300], RAIZ, RL, regras={'horas_mínimas_do_dia': 22}, ao_divergir='registrar')
    anos = collections.Counter(x['data'].year for x in s['diario'])
    return (time.time() - t, len(s['diario']), len(s['cadastro']), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024,
            len(s['recusados']) + len(s['não_lidos']), anos)


if __name__ == '__main__':
    t0 = time.time()
    with mp.get_context('fork').Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 4, maxtasksperchild=1) as p:
        r = p.map(parte, range(0, len(LISTA), 300), chunksize=1)
    anos = sum((x[5] for x in r), collections.Counter())
    print(f'{len(LISTA)} arquivos em {len(r)} partes: {time.time() - t0:.0f} s de relógio, {sum(x[0] for x in r):.0f} s de '
          f'processador; {sum(x[1] for x in r)} linhas (até 2025: {sum(n for a, n in anos.items() if a <= 2025)}); '
          f'{sum(x[2] for x in r)} estações; recusados ou não lidos {sum(x[4] for x in r)}')
    m = max(r, key=lambda x: x[3])
    print(f'maior pico de uma parte: {m[3]:.0f} MB, com {m[1]} linhas; ano com mais linhas: {max(anos.items(), key=lambda x: x[1])}')
