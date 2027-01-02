"""[02/01/2027] Quantos locais de 1 km as baixas novas da ANA acrescentam à rede de precipitação do SAB.

Pedido do responsável (02/01/2027, 12:51:13 UTC): "Já que temos uma contagem atualizada, comparada agora com brd como estamos?".
Local = estações a até 1 km, ligadas em cadeia, como na contagem de 01/01. Base: ANA convencional, INMET e GHCN-Daily da lista
congelada. Novas: telemétricas com dados (2000 a 2025), os 4.195 com dados e os recuperados dos 6.244. No LOG só contagens.
Nada do BR-DWGD entra aqui, e a admissão por camada não é lida nem contada.

Uso: python3 -B contar.py <pasta com uma subpasta aberta por pacote: tele-*, conv-*, reconf-*>"""
import collections
import csv
import glob
import gzip
import json
import math
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ADMISSAO = os.path.join(AQUI, '..', 'resultados_d39', 'admissao_20261222T105857Z.csv')
INVENTARIO = os.path.join(AQUI, '..', 'dados', 'd17', 'inventario.csv')


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


def grupos(pontos):
    pai = list(range(len(pontos)))

    def raiz(i):
        while pai[i] != i:
            pai[i] = pai[pai[i]]
            i = pai[i]
        return i
    celulas = collections.defaultdict(list)
    for i, (la, lo) in enumerate(pontos):
        ci, cj = int(la // 0.02), int(lo // 0.02)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                for j in celulas[(ci + di, cj + dj)]:
                    if km((la, lo), pontos[j]) <= 1.0:
                        pai[raiz(i)] = raiz(j)
        celulas[(ci, cj)].append(i)
    return [raiz(i) for i in range(len(pontos))]


def locais(pontos):
    return len(set(grupos(pontos)))


def acrescimo(base, novas, perto):
    chaves = sorted(novas)
    g = grupos(list(base) + [novas[k] for k in chaves])
    da_base = set(g[:len(base)])
    fora = [k for k, x in zip(chaves, g[len(base):]) if x not in da_base]
    return {'estações': len(chaves), 'a até 1 km da base': len(chaves) - len(fora),
            'locais a mais': locais([novas[k] for k in fora]),
            'locais a mais, fora também do Cemaden': locais([novas[k] for k in fora if k not in perto])}


def manifestos(raiz, pacote):
    for arq in sorted(glob.glob(os.path.join(raiz, pacote, '**', 'manifesto*.jsonl'), recursive=True)):
        with open(arq, encoding='utf-8') as f:
            for x in f:
                try:
                    yield os.path.dirname(arq), json.loads(x)
                except ValueError:
                    continue


def main(raiz):
    with open(ADMISSAO, encoding='utf-8') as f:
        adm = [r for r in csv.DictReader(f) if r['dentro_do_brasil'] == 'True' and r['motivo_de_ficar_fora'] != 'ilha (escolha 15)']
    ponto = lambda r: (float(r['latitude']), float(r['longitude']))
    base = [ponto(r) for r in adm if r['rede'] != 'ANA telemétrica' and r['motivo_de_ficar_fora'] != 'sem nenhum dia com valor']
    tele = {r['estação']: ponto(r) for r in adm if r['rede'] == 'ANA telemétrica'}
    with open(INVENTARIO, encoding='utf-8') as f:
        conv = {int(r['codigo']): (float(r['lat']), float(r['lon'])) for r in csv.DictReader(f)}
    with open(os.path.join(AQUI, 'perto_cemaden.txt'), encoding='utf-8') as f:
        perto = {tuple(x.split()) for x in f}
    t = {x['estação'] for _, x in manifestos(raiz, 'tele-*') if x['registros']}
    c = {int(x['posto']) for _, x in manifestos(raiz, 'conv-*') if x['com_dados']}
    r = set()
    for d, x in manifestos(raiz, 'reconf-*'):
        if x['com_dados']:
            with gzip.open(os.path.join(d, x['arquivo']), 'rt', encoding='utf-8') as f:
                if any(int(a) >= 1961 for a in re.findall(r'<DataHora>\s*(\d{4})', f.read())):
                    r.add(int(x['posto']))
    print(f'com dados: telemétricas {len(t)}, dos 4.195 {len(c)}, dos 6.244 {len(r)}; sem coordenada no Brasil: '
          f'{len(t - set(tele))} e {len((c | r) - set(conv))}')
    novas_c = {('C', str(k)): conv[k] for k in c | r if k in conv}
    novas_t = {('T', k): tele[k] for k in t if k in tele}
    print('base:', len(base), 'estações,', locais(base), 'locais')
    print('convencionais novas:', acrescimo(base, novas_c, perto))
    print('telemétricas:', acrescimo(base, novas_t, perto))
    print('as duas:', acrescimo(base, {**novas_c, **novas_t}, perto))


if __name__ == '__main__':
    main(sys.argv[1])
