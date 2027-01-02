"""GHCN-Daily: o que o inventário da NOAA promete para o Brasil (PRCP, TMAX, TMIN desde 1961) x o pacote guardado.

Só contagens no LOG (nº 582). Uso: python3 ghcn.py <ghcnd-inventory.txt> <pasta com os .csv.gz>
"""
import gzip
import os
import sys

ELEMENTOS = ('PRCP', 'TMAX', 'TMIN')


def compara(inventario, pasta):
    prometido = {}
    for linha in inventario:
        p = linha.split()
        if len(p) == 6 and p[0].startswith('BR') and p[3] in ELEMENTOS and int(p[5]) >= 1961:
            prometido.setdefault(p[0], []).append((p[3], max(int(p[4]), 1961), int(p[5])))
    no_pacote = {a.split('.')[0] for a in os.listdir(pasta) if a.startswith('BR')}
    total = vazios = 0
    for est, itens in prometido.items():
        if est not in no_pacote:
            continue
        tem = set()
        with gzip.open(os.path.join(pasta, est + '.csv.gz'), 'rt') as f:
            for x in f:
                c = x.split(',', 3)
                tem.add((c[2], int(c[1][:4])))
        for el, a0, a1 in itens:
            for ano in range(a0, a1 + 1):
                total += 1
                vazios += (el, ano) not in tem
    return {'estações no inventário (1961 em diante)': len(prometido),
            'estações que faltam no pacote': len(set(prometido) - no_pacote),
            'estações no pacote': len(no_pacote),
            'anos prometidos pelo inventário (estação x variável)': total,
            'anos desses sem nenhum registro no arquivo': vazios}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        for k, v in compara(f, sys.argv[2]).items():
            print(f'{k}: {v}')
