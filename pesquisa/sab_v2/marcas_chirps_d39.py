"""Marcas prontas da VZ-1: em que mês cada estação de precipitação coincide com uma estação usada pelo CHIRPS, sem levar as listas do CHC para a rodada.

[23/12/2026] Ponto j) da lista de decisões do responsável, LP-N, decidido pela recomendação (rever): notas no fim do PROTOCOLO_D39_GRADE_PROPRIA.md e no
pesquisa/resultados_d39/FONTES.md §10. Escrito depois do teste pesquisa/sab_v2/teste_marcas_chirps_d39.py.

O caminho:
  1. a rodada grava o CADASTRO_PRECIPITACAO.csv (grava_cadastro): rede, código, latitude e longitude, já corrigidas (LAT-4 e LON-1), de toda estação com
     precipitação, também as guardadas; o SHA-256 do arquivo é o do cadastro;
  2. o responsável roda no Colab a celula_marcas_vz1.py, que chama `fazer` com esse arquivo, as listas do Drive dele e a data final da PS-1;
  3. saem o MARCAS_CHIRPS.csv, só com rede, estação, ano e mês, e o MARCAS_CHIRPS.json, com os SHA-256 e a regra usada;
  4. a rodada lê os dois (`ler`) e para se o CSV, o cadastro ou a regra não forem os dela.
A regra é a do satelite_d39 (perto e unir_listas), sem nada novo: a ≤ 1 km ou na célula de arredondamento; mês sem lista legível marca todas.

Leituras declaradas (⚠):
  ⚠ a relação entre a estação e o lugar da lista não depende do mês; é feita uma vez por lugar diferente, só nos lugares ao alcance da estação;
  ⚠ estação sem coordenada fica no cadastro e na contagem, sem marca: ela não passa da conferência da coordenada, então não chega à grade;
  ⚠ os meses são os que tocam o período da PS-1, do início ao fim, inclusive.
"""
import csv
import hashlib
import io
import json
import math
import os
from datetime import date

import numpy as np

import leitor_covariaveis_d39 as LC
import satelite_d39 as SAT

ARQUIVO, FICHA = 'MARCAS_CHIRPS.csv', 'MARCAS_CHIRPS.json'
DA_REGRA = ('início', 'fim', 'distância_máxima_km', 'casas_do_arredondamento_da_lista', 'casas_sem_minuto', 'folga_do_minuto_grau')


def _oc(k):
    return tuple(str(x).encode('utf-8') for x in k)


def _texto(campos, linhas):
    t = io.StringIO(newline='')
    w = csv.writer(t, lineterminator='\n')
    w.writerow(campos)
    w.writerows(linhas)
    return t.getvalue().encode('utf-8')


def _do_cadastro(leitura, variavel):
    com = {(k[0], str(k[1])) for k in leitura['séries'] if k[2] == variavel}
    linhas, vistas = [], set()
    for c in leitura['cadastro']:
        k = (c['rede'], str(c['estação']))
        if k not in com:
            continue
        if k in vistas:
            raise ValueError(f'marcas do CHIRPS: estação repetida no cadastro: {k}')
        vistas.add(k)
        lugar = ('', '') if c.get('latitude') is None or c.get('longitude') is None else (repr(float(c['latitude'])), repr(float(c['longitude'])))
        linhas.append(k + lugar)
    return _texto(('rede', 'estação', 'latitude', 'longitude'), sorted(linhas, key=_oc))


def sha_do_cadastro(leitura, variavel):
    return hashlib.sha256(_do_cadastro(leitura, variavel)).hexdigest()


def grava_cadastro(leitura, destino, variavel):
    """Grava o cadastro da precipitação para a célula do Colab e devolve o SHA-256 dele."""
    dados = _do_cadastro(leitura, variavel)
    with open(destino, 'wb') as f:
        f.write(dados)
    return hashlib.sha256(dados).hexdigest()


def _regra(regras):
    """A regra da VZ-1 em texto, para a ficha e a conferência."""
    rs = regras['satélite']
    if rs.get('fim') is None:
        raise ValueError("marcas do CHIRPS: falta a data final da PS-1 (regras['satélite']['fim'])")
    r = {k: rs[k].isoformat() if isinstance(rs[k], date) else rs[k] for k in DA_REGRA}
    return dict(r, raio_da_terra_km=float(regras['raio_da_terra_km']))


def _meses(ini, fim):
    a, b = ini.year * 12 + ini.month - 1, fim.year * 12 + fim.month - 1
    return [(m // 12, m % 12 + 1) for m in range(a, b + 1)]


def _perto(cad, lugares, regras):
    """{índice do lugar: [índices das estações do cad a ≤ 1 km ou na célula]}, pelo satelite_d39.perto, só com os lugares ao alcance."""
    rs, raio = regras['satélite'], float(regras['raio_da_terra_km'])
    if not lugares:
        return {}
    la = np.array([x[0] for x in lugares])
    lo = np.array([x[1] for x in lugares])
    celula = np.array([SAT._celula(a, b, rs) or 0.0 for a, b in lugares])
    grau = math.degrees(float(rs['distância_máxima_km']) / raio) * 1.01
    casa = 10.0 ** -rs['casas_do_arredondamento_da_lista']
    ordem = np.argsort(la, kind='stable')
    las, maior = la[ordem], max(grau, float(celula.max()) + 2 * casa)
    out = {}
    for i, c in enumerate(cad):
        p = (float(c['latitude']), float(c['longitude']))
        js = ordem[np.searchsorted(las, p[0] - maior):np.searchsorted(las, p[0] + maior, 'right')]
        em_lat = np.maximum(grau, celula[js] + 2 * casa)
        em_lon = np.maximum(grau / max(math.cos(math.radians(p[0])), 0.01) * 1.01, celula[js] + 2 * casa)
        for j in js[(np.abs(la[js] - p[0]) <= em_lat) & (np.abs(lo[js] - p[1]) <= em_lon)].tolist():
            if SAT.perto(p, {'latitude': la[j], 'longitude': lo[j]}, rs, raio):
                out.setdefault(j, []).append(i)
    return out


def marcas(cadastro, listas, regras):
    """[((rede, estação), (ano, mês))] marcados, em todos os meses da PS-1, com a regra do satelite_d39.marcados_chirps."""
    cad = [c for c in cadastro if c['latitude'] is not None]
    meses = _meses(regras['satélite']['início'], regras['satélite']['fim'])
    do_mes = {}
    for a, m in meses:
        x = listas.get(f'{a:04d}-{m:02d}')
        do_mes[(a, m)] = None if x is None else {(float(y['latitude']), float(y['longitude'])) for y in x}
    lugares = sorted(set().union(*[x for x in do_mes.values() if x is not None]))
    perto = _perto(cad, lugares, regras)
    quem = {lugares[j]: es for j, es in perto.items()}
    out = []
    for am, x in do_mes.items():
        es = range(len(cad)) if x is None else {e for y in x & quem.keys() for e in quem[y]}
        out += [((cad[e]['rede'], str(cad[e]['estação'])), am) for e in es]
    return sorted(out, key=lambda t: (_oc(t[0]), t[1]))


def sha_das_listas(pasta):
    """SHA-256 do conjunto: o do texto "nome,SHA-256 do arquivo", um por linha, em ordem de nome."""
    h = hashlib.sha256()
    for nome in sorted(n for n in os.listdir(pasta) if LC.NOME_DE_LISTA.match(n)):
        with open(os.path.join(pasta, nome), 'rb') as f:
            h.update(f'{nome},{hashlib.sha256(f.read()).hexdigest()}\n'.encode('utf-8'))
    return h.hexdigest()


def fazer(cam_cadastro, pasta_listas, regras, fim, destino):
    """O que a célula do Colab chama: grava MARCAS_CHIRPS.csv e MARCAS_CHIRPS.json em `destino` e devolve a ficha. `fim`: 'AAAA-MM-DD' (PS-1)."""
    try:
        fim = date.fromisoformat(str(fim or ''))
    except ValueError:
        raise ValueError(f'PS-1: falta a data da última imagem do CHIRPS, no formato AAAA-MM-DD (veio {fim!r})') from None
    if fim < regras['satélite']['início']:
        raise ValueError(f"PS-1: a data final {fim} vem antes do início {regras['satélite']['início']}")
    regras = dict(regras, satélite=dict(regras['satélite'], fim=fim))
    if any(os.path.exists(os.path.join(destino, n)) for n in (ARQUIVO, FICHA)):
        raise ValueError(f'{destino}: já existe {ARQUIVO} ou {FICHA}: não regravo')
    with open(cam_cadastro, 'rb') as f:
        dados = f.read()
    cad = [dict(x, latitude=float(x['latitude']) if x['latitude'] else None, longitude=float(x['longitude']) if x['longitude'] else None)
           for x in csv.DictReader(io.StringIO(dados.decode('utf-8'), newline=''))]
    listas, rel = LC.listas_do_chirps(pasta_listas)
    m = marcas(cad, listas, regras)
    texto = _texto(('rede', 'estação', 'ano', 'mês'), [(*k, a, mm) for k, (a, mm) in m])
    meses = [f'{a:04d}-{mm:02d}' for a, mm in _meses(regras['satélite']['início'], fim)]
    ficha = {'arquivo': ARQUIVO, 'sha256': hashlib.sha256(texto).hexdigest(), 'cadastro_sha256': hashlib.sha256(dados).hexdigest(),
             'listas_sha256': sha_das_listas(pasta_listas), 'regra': _regra(regras), 'linhas': len(m), 'estações': len(cad),
             'sem_coordenada': sum(c['latitude'] is None for c in cad), 'meses': len(meses),
             'meses_sem_lista': [x for x in meses if listas.get(x) is None], 'arquivos_de_lista': rel['arquivos'], 'ilegíveis': rel['ilegíveis']}
    os.makedirs(destino, exist_ok=True)
    with open(os.path.join(destino, ARQUIVO), 'xb') as f:
        f.write(texto)
    with open(os.path.join(destino, FICHA), 'x', encoding='utf-8') as f:
        json.dump(ficha, f, ensure_ascii=False, indent=1)
    return ficha


def ler(entrada, leitura, regras, variavel):
    """As marcas para a rodada: `entrada` é a ficha (MARCAS_CHIRPS.json) com o 'caminho' do CSV. ValueError se o CSV, o cadastro ou a regra forem outros."""
    with open(entrada['caminho'], 'rb') as f:
        dados = f.read()
    if hashlib.sha256(dados).hexdigest() != entrada['sha256']:
        raise ValueError('marcas do CHIRPS: SHA-256 do CSV diferente do da ficha')
    daqui = _regra(regras)
    outra = {k: (entrada['regra'].get(k), v) for k, v in daqui.items() if entrada['regra'].get(k) != v}
    if outra:
        raise ValueError(f'marcas do CHIRPS: feitas com outra regra (na ficha, na rodada): {outra}')
    if sha_do_cadastro(leitura, variavel) != entrada['cadastro_sha256']:
        raise ValueError('marcas do CHIRPS: o cadastro da rodada não é o das marcas (SHA-256 diferente); rode a célula de novo com o CADASTRO_PRECIPITACAO.csv '
                         'desta rodada')
    return [((x['rede'], x['estação']), (int(x['ano']), int(x['mês']))) for x in csv.DictReader(io.StringIO(dados.decode('utf-8'), newline=''))]
