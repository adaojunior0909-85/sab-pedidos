"""Camada e clima de cada estação para o teste das camadas B e C do D39.

[23/12/2026] "Pode" do responsável de 23/12/2026, 12:45, e nota datada no fim do PROTOCOLO_D39:
  clima    o do pixel do mapa de aridez do D35 (pesquisa/cascata/estratos.py) que contém a coordenada da estação; se esse
           pixel não tem valor ou a estação cai fora do mapa, o do pixel com valor mais próximo (haversine até o centro,
           raio de 6.371,0 km), sem limite de distância; a estação sai numa lista com a distância em km;
  camada   a gravada na lista do sorteio (admissao_20261222T105857Z.csv), com o SHA-256 conferido. Estação sem camada para a
           rodada (a parada é a do programa_fase1_d39._camadas).
Leituras declaradas (⚠, para a revisão): a coordenada é a do cadastro da leitura; estação sem coordenada fica sem clima (o
programa para nela, CM.falta); no empate de distância, vale o primeiro pixel na ordem de linha e coluna.
Teste teste_climas_d39.py, escrito antes. Sem Earth Engine, sem rede.
"""
import csv
import hashlib
import io
import math
import os
import sys

import numpy as np

_AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_AQUI, '..', 'cascata'))
import estratos as ES                                               # noqa: E402

ADMISSAO = os.path.join(_AQUI, '..', 'resultados_d39', 'admissao_20261222T105857Z.csv')
SHA_ADMISSAO = 'b8be5a238fb09855e822aaecf959ba809c3071f0ea63b575da17e56a844d6cbe'
LISTA_FORA = 'CLIMA_FORA_DO_PIXEL.csv'
RAIO_KM = 6371.0
CAMADAS = ('A', 'B', 'C', 'FORA')


def camadas(caminho=None, sha=None):
    """{(rede, estação): camada} da lista gravada; SHA-256 diferente, camada estranha ou estação repetida: ValueError."""
    caminho, sha = caminho or ADMISSAO, sha or SHA_ADMISSAO
    with open(caminho, 'rb') as f:
        dados = f.read()
    if hashlib.sha256(dados).hexdigest() != sha:
        raise ValueError(f'camadas: {os.path.basename(caminho)} com SHA-256 diferente do fixado')
    out = {}
    for x in csv.DictReader(io.StringIO(dados.decode('utf-8'))):
        k = (x['rede'], x['estação'])
        if k in out or x['camada'] not in CAMADAS:
            raise ValueError(f'camadas: estação repetida ou camada estranha: {k} {x["camada"]!r}')
        out[k] = x['camada']
    return out


def mapa_de_aridez():
    """Classe de aridez do D35 em cada pixel; None onde o mapa não tem valor."""
    return ES.classe_aridez(ES.grade()['ai'])


def climas(cadastro, mapa=None, transform=None):
    """({(rede, estação): clima}, [fora do próprio pixel: rede, estação, latitude, longitude, clima, distância_km])."""
    mapa = mapa_de_aridez() if mapa is None else mapa
    dx, _a, x0, _b, dy, y0 = ES.TRANSFORM if transform is None else transform
    ii, jj = np.nonzero(mapa != None)                                # noqa: E711  (ordem de linha e coluna)
    if not len(ii):
        raise ValueError('climas: o mapa não tem nenhum pixel com valor')
    lat_p, lon_p = np.radians(y0 + (ii + 0.5) * dy), np.radians(x0 + (jj + 0.5) * dx)
    out, fora = {}, []
    for c in cadastro:
        k, lat, lon = (c['rede'], c['estação']), c.get('latitude'), c.get('longitude')
        x = {'rede': k[0], 'estação': k[1], 'latitude': lat, 'longitude': lon, 'clima': None, 'distância_km': None}
        if lat is None or lon is None or not (math.isfinite(lat) and math.isfinite(lon)):
            fora.append(x)
            continue
        i, j = math.floor((lat - y0) / dy), math.floor((lon - x0) / dx)
        if 0 <= i < mapa.shape[0] and 0 <= j < mapa.shape[1] and mapa[i, j] is not None:
            out[k] = mapa[i, j]
            continue
        p = math.radians(lat)
        h = (np.sin((lat_p - p) / 2) ** 2
             + math.cos(p) * np.cos(lat_p) * np.sin((lon_p - math.radians(lon)) / 2) ** 2)
        d = 2 * RAIO_KM * np.arcsin(np.sqrt(h))
        n = int(np.argmin(d))
        out[k] = x['clima'] = mapa[ii[n], jj[n]]
        x['distância_km'] = float(d[n])
        fora.append(x)
    return out, fora


def completar(cadastro, extras, pasta):
    """(extras com 'camada_da_estação' e 'climas', lista das estações fora do próprio pixel, também gravada na pasta)."""
    ja = sorted(set(extras) & {'camada_da_estação', 'climas'})
    if ja:
        raise ValueError(f'a camada e o clima vêm dos arquivos fixados, e não de quem chama: {ja}')
    cl, fora = climas(cadastro)
    with open(os.path.join(pasta, LISTA_FORA), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, ('rede', 'estação', 'latitude', 'longitude', 'clima', 'distância_km'))
        w.writeheader()
        w.writerows(fora)
    if fora:
        print(f'climas: {len(fora)} estação(ões) sem valor no próprio pixel (lista em {LISTA_FORA})', flush=True)
    return dict(extras, camada_da_estação=camadas(), climas=cl), fora
