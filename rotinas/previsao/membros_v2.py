# D42 (pesquisa/PROTOCOLO_D42_PREVISAO_PROPRIA.md), §8 e §10 4d: GUARDA DIÁRIA DOS MEMBROS do GEFS e do conjunto do ECMWF IFS
# (sem o AIFS, escolha 4a), nos pontos de verdade (estações, escolha 4b), sem prazo de validade. As 90 emissões do 4c só
# começam a contar quando esta rotina estiver ligada. Gravado em 12/12/2026 com o "pode gravar" do responsável (14h08).
#
# O que guarda, por emissão 00Z e por modelo (um arquivo .npz):
#   - GEFS v12: controle + 30 perturbados, grade 0,5° (pgrb2ap5 do AWS noaa-gefs-pds), janelas de 6 h até 384 h (16 dias).
#     A grade 0,5° vale para o horizonte inteiro; a 0,25° (pgrb2sp25) para em 240 h e criaria um degrau no dia 10.
#   - ECMWF IFS ENS: 50 perturbados + controle, grade 0,25° (cópia oficial dos dados abertos no Google Cloud ecmwf-open-data;
#     se um passo falhar lá, tenta a cópia do AWS ecmwf-forecasts; ver CORREÇÃO DE 16/12 abaixo),
#     janelas de 6 h até 360 h (15 dias). Controle = 'cf' do próprio conjunto se o índice trouxer; senão o IFS determinístico
#     ('oper'), igual ao controle desde o ciclo 50r1 (D42 §10).
#   - Variáveis por janela (fim da janela = passo): P precipitação (mm), TX e TN máx./mín. do ar a 2 m (°C), U e V vento a 10 m
#     (m/s, instantâneo), RS radiação solar descendente (W/m², média da janela), T2 temperatura do ar a 2 m (°C, inst.);
#     GEFS: UR umidade relativa a 2 m (%, inst.); ECMWF: D2 ponto de orvalho a 2 m (°C, inst.; a UR sai de T2 e D2).
#   - Valores nas CÉLULAS DA GRADE NATIVA que cercam cada estação (as 4 do quadrado 2×2), sem interpolar: a interpolação
#     (bilinear, PROPOSTA no §5) e a janela do dia (00–24 UTC, PROPOSTA) ficam para depois, sem perder dado.
#   - Precipitação nas estações telemétricas da ANA e nas automáticas do INMET; as outras variáveis só nas automáticas do
#     INMET (as que medem temperatura, umidade, vento e radiação).
# LIMITAÇÕES (aceitas pelo responsável em 12/12/2026, 14h08, "como está"; revisão Opus de 12/12, itens 2 e 3):
#   - janelas de 6 h terminando em 06, 12, 18 e 24 UTC: servem aos dias 00–24 e 12–12 UTC, não ao 10–10 UTC (pendente na
#     REGRA_ANO_CORRENTE_SAB_V2.md); nenhum modelo dá o 10–10 exato;
#   - redes: ficam de fora as convencionais do INMET, os pluviômetros convencionais da ANA, o CEMADEN e os METAR (PROPOSTA
#     do D42 §7); o que não for guardado na hora se perde (o portal do ECMWF guarda de 2 a 4 dias).
# CORREÇÃO DE 16/12/2026 (gravada em 16/12/2026 com o 'pode' do responsável): de 14 a 16/12 o AWS ecmwf-forecasts recusou pedidos com 503 SlowDown (até um
# pedido só, feito à mão, recebia 503) e as três rodadas do ECMWF pararam no limite de 330 min do job sem gravar nada. Agora:
#   - fonte principal do ECMWF = Google Cloud ecmwf-open-data (mesmos arquivos e índices); o AWS fica de reserva, passo a passo;
#   - prazo (--prazo-min, padrão 270): depois dele não começa passo novo e fecha a emissão; se faltou passo por tempo, ela não é guardada, com as faltas contadas, antes do
#     limite do job; nenhuma espera do pegar() passa do prazo + 20 min; emissão cortada pelo prazo NÃO é gravada (job
#     vermelho) e as datas padrão passam a ser hoje, ontem e anteontem, para a rodada seguinte tentar de novo;
#   - meta: 'fontes_ecmwf' (passos por fonte) e 'sem_tempo' (passos não tentados por falta de tempo).
# Conferido no AWS em 12/12: mx2t6/mn2t6 a partir de 150 h, mx2t3/mn2t3 até 144 h, 'oper' até 360 h, 'enfo' sem 'cf'.
# Gravação atômica (.tmp → .npz). Inteiros de 16 bits com escala fixa (ESCALA); -32768 = faltando.
#     python rotinas/previsao/membros_v2.py --datas 2026-12-12 [--modelos gefs,ecmwf] [--membros N] [--passo-max H]
#     MEMBROS_V2_SINTETICO=1: só o teste sintético (sem rede).
import argparse
import json
import os
import random
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
PASTA = os.path.join(RAIZ, 'rotinas', 'resultados', 'previsao_v2')
GRANDES = os.path.join(RAIZ, 'grandes', 'membros_v2')
INV_ANA = os.path.join(PASTA, 'ana_telemetricas.csv')
INMET = os.path.join(RAIZ, 'pesquisa', 'dados', 'd24', 'estacoes.csv')

GEFS = 'https://noaa-gefs-pds.s3.amazonaws.com/gefs.{d:%Y%m%d}/00/atmos/pgrb2ap5/ge{m}.t00z.pgrb2a.0p50.f{f:03d}'
ECMWF_FONTES = {                                                     # mesma árvore de arquivos nas duas cópias oficiais
    'gcs': 'https://storage.googleapis.com/ecmwf-open-data/{d:%Y%m%d}/00z/ifs/0p25/{s}/{d:%Y%m%d}000000-{h}h-{s}-{t}',
    'aws': 'https://ecmwf-forecasts.s3.eu-central-1.amazonaws.com/{d:%Y%m%d}/00z/ifs/0p25/{s}/{d:%Y%m%d}000000-{h}h-{s}-{t}',
}
ECMWF = ECMWF_FONTES['gcs']
PRAZO_DURO = [None]                                                  # hora (epoch) em que nenhuma espera continua


class GradeMudou(Exception):
    pass
ESCALA = {'P': 0.1, 'TX': 0.01, 'TN': 0.01, 'UR': 0.1, 'T2': 0.01, 'D2': 0.01, 'U': 0.01, 'V': 0.01, 'RS': 0.1}
FALTA = -32768
MODELOS = {
    'gefs': {'membros': ['c00'] + [f'p{i:02d}' for i in range(1, 31)], 'passos': list(range(6, 385, 6)),
             'vars': ['P', 'TX', 'TN', 'T2', 'UR', 'U', 'V', 'RS'], 'fios': 16},
    'ecmwf': {'membros': list(range(0, 51)), 'passos': list(range(6, 361, 6)),
              'vars': ['P', 'TX', 'TN', 'T2', 'D2', 'U', 'V', 'RS'], 'fios': 4},
}


# ---------------------------------------------------------------- rede (com espera crescente; o AWS do ECMWF limita a taxa)
def pegar(url, faixa=None, tent=8):
    """Bytes da URL (ou da faixa [ini, fim]). None se não existe (404). Repete em 429/5xx/SlowDown/tempo esgotado."""
    for k in range(tent):
        fim = '' if faixa and faixa[1] is None else (faixa[1] if faixa else '')
        req = urllib.request.Request(url, headers={'Range': f'bytes={faixa[0]}-{fim}'} if faixa else {})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                b = r.read()
            if faixa and faixa[1] is not None and len(b) != faixa[1] - faixa[0] + 1:
                raise IOError(f'faixa incompleta ({len(b)} de {faixa[1] - faixa[0] + 1} bytes)')
            return b
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):                                  # o S3 responde 403 para chave que não existe
                return None
            erro = e
        except Exception as e:  # noqa: BLE001
            erro = e
        espera = min(300, 5 * 2 ** k) * (0.5 + random.random())
        if k == tent - 1 or (PRAZO_DURO[0] and time.time() + espera > PRAZO_DURO[0]):
            raise IOError(f'{url} {faixa or ""}: {erro}')
        time.sleep(espera)


def juntar(faixas):
    """Junta faixas contíguas [(ini, fim, chave)] em pedidos maiores: [(ini, fim, [(ini, fim, chave), ...])]."""
    out = []
    for f in sorted(faixas):
        if out and out[-1][1] is not None and f[0] == out[-1][1] + 1:
            out[-1] = (out[-1][0], f[1], out[-1][2] + [f])
        else:
            out.append((f[0], f[1], [f]))
    return out


def baixar_campos(url, faixas, pegar_=None):
    """{chave: bytes da mensagem GRIB} para as faixas pedidas, com o mínimo de pedidos."""
    pegar_ = pegar_ or pegar
    out = {}
    for ini, fim, partes in juntar(faixas):
        b = pegar_(url, (ini, fim))
        if b is None:
            continue
        for a, z, chave in partes:
            out[chave] = b[a - ini:None if z is None else z - ini + 1]
    return out


# ---------------------------------------------------------------- estações e células da grade nativa
def estacoes():
    a = pd.read_csv(INV_ANA, dtype={'codigo': str})
    e = pd.read_csv(INMET, dtype={'codigo': str})
    e = e[e.lat >= -34]                                              # tira a C891 (Antártida), como a fotografia_v2
    p = pd.concat([pd.DataFrame({'id': 'ana:' + a.codigo + ':' + a.tipo.str[0], 'lat': a.lat, 'lon': a.lon}),
                   pd.DataFrame({'id': 'inmet:' + e.codigo, 'lat': e.lat, 'lon': e.lon})], ignore_index=True)
    return p.drop_duplicates('id').reset_index(drop=True)


class Grade:
    """Grade regular lat/lon lida da própria mensagem GRIB (confere que não muda entre mensagens)."""
    CHAVES = ('Ni', 'Nj', 'latitudeOfFirstGridPointInDegrees', 'longitudeOfFirstGridPointInDegrees',
              'iDirectionIncrementInDegrees', 'jDirectionIncrementInDegrees', 'jScansPositively')

    def __init__(self, g):
        import eccodes as ec
        self.k = tuple(ec.codes_get(g, c) for c in self.CHAVES)
        self.ni, self.nj, self.la0, self.lo0, self.di, self.dj, self.jpos = self.k
        if ec.codes_get(g, 'gridType') != 'regular_ll':
            raise ValueError('grade não é regular_ll')

    def vizinhos(self, lat, lon):
        """Índices (no vetor 'values') das 4 células do quadrado 2×2 que cerca cada ponto: [n, 4]."""
        x = ((np.asarray(lon) - self.lo0) % 360) / self.di
        y = (np.asarray(lat) - self.la0) / self.dj * (1 if self.jpos else -1)
        i0, j0 = np.floor(x).astype(int), np.floor(y).astype(int)
        out = []
        for dj in (0, 1):
            for di in (0, 1):
                out.append(np.clip(j0 + dj, 0, self.nj - 1) * self.ni + (i0 + di) % self.ni)
        return np.stack(out, 1)

    def ordem(self):
        return ['NO', 'NE', 'SO', 'SE'] if not self.jpos else ['SO', 'SE', 'NO', 'NE']

    def latlon(self, idx):
        j, i = np.divmod(np.asarray(idx), self.ni)
        return (self.la0 + j * self.dj * (1 if self.jpos else -1)), ((self.lo0 + i * self.di + 180) % 360 - 180)


class Celulas:
    def __init__(self, grade, est):
        self.grade = grade
        self.viz = grade.vizinhos(est.lat.values, est.lon.values)              # [estações, 4]
        inmet = est.id.str.startswith('inmet:').values
        self.cp = np.unique(self.viz)                                          # células da precipitação (todas)
        self.ci = np.unique(self.viz[inmet])                                   # células das outras variáveis (INMET)


def decodificar(msg):
    import eccodes as ec
    g = ec.codes_new_from_message(msg)
    try:
        v = ec.codes_get_values(g).astype(np.float64)
        if ec.codes_get(g, 'bitmapPresent'):                         # o eccodes devolve missingValue (9999), não NaN
            v[v == ec.codes_get(g, 'missingValue')] = np.nan
        return Grade(g), v
    finally:
        ec.codes_release(g)


# ---------------------------------------------------------------- GEFS (.idx de texto; janelas de 6 h prontas no arquivo)
CAMPOS_GEFS = {'P': ('APCP', 'surface', 'acc'), 'TX': ('TMAX', '2 m above ground', 'max'),
               'TN': ('TMIN', '2 m above ground', 'min'), 'T2': ('TMP', '2 m above ground', None),
               'UR': ('RH', '2 m above ground', None),
               'U': ('UGRD', '10 m above ground', None), 'V': ('VGRD', '10 m above ground', None),
               'RS': ('DSWRF', 'surface', 'ave')}


def faixas_gefs(idx, f):
    ln = [x.split(':') for x in idx.strip().splitlines()]
    out = []
    for k, x in enumerate(ln):
        for v, (var, nivel, tipo) in CAMPOS_GEFS.items():
            tempo = f'{f - 6}-{f} hour {tipo} fcst' if tipo else f'{f} hour fcst'
            if x[3] == var and x[4] == nivel and x[5] == tempo:
                fim = int(ln[k + 1][1]) - 1 if k + 1 < len(ln) else None      # último campo: faixa aberta
                out.append((int(x[1]), fim, v))
    return out


def tarefa_gefs(d, m, f, pegar_, recortar):
    url = GEFS.format(d=d, m=m, f=f)
    idx = pegar_(url + '.idx')
    if idx is None:
        return {}
    return {(m, f, v): recortar(b, v) for v, b in baixar_campos(url, faixas_gefs(idx.decode(), f), pegar_).items()}


# ---------------------------------------------------------------- ECMWF (índice JSON; acumulados desde o passo 0)
PARAM_EC = {'tp': 'P', 'ssrd': 'RS', '2t': 'T2', '2d': 'D2', '10u': 'U', '10v': 'V',
            'mx2t3': 'TX3', 'mn2t3': 'TN3', 'mx2t6': 'TX6', 'mn2t6': 'TN6'}


def faixas_ecmwf(indice, so=None):
    """[(ini, fim, (membro, nome))] dos campos de superfície pedidos. 'pf' → número; 'cf' e 'fc' (oper) → membro 0."""
    out = []
    for ln in indice.splitlines():
        if not ln.strip().startswith('{'):
            continue
        x = json.loads(ln)
        if x.get('levtype') != 'sfc' or x.get('param') not in PARAM_EC or (so and x['param'] not in so):
            continue
        m = int(x.get('number', 0)) if x.get('type') == 'pf' else 0 if x.get('type') in ('cf', 'fc') else None
        if m is not None:
            out.append((int(x['_offset']), int(x['_offset']) + int(x['_length']) - 1, (m, PARAM_EC[x['param']])))
    return out


def tarefa_ecmwf(d, h, pegar_, membros, recortar, base=ECMWF):
    so = ('mx2t3', 'mn2t3') if h % 6 else None                  # passos de 3 h: só as máx./mín. de 3 h
    url = base.format(d=d, h=h, s='enfo', t='ef')
    ind = pegar_(url + '.index')
    if ind is None:
        return {}, None
    fx = [f for f in faixas_ecmwf(ind.decode(), so) if f[2][0] in membros]
    fonte0 = 'cf'
    if 0 not in membros:
        fonte0 = None
    elif not any(f[2][0] == 0 for f in fx):     # controle do 'oper' (igual ao cf desde o 50r1)
        fonte0 = 'oper'
        uo = base.format(d=d, h=h, s='oper', t='fc')
        io_ = pegar_(uo + '.index')
        cam = baixar_campos(uo + '.grib2', faixas_ecmwf(io_.decode(), so), pegar_) if io_ else {}
    else:
        cam = {}
    cam.update(baixar_campos(url + '.grib2', fx, pegar_))
    return {(m, h, v): recortar(b, v) for (m, v), b in cam.items()}, fonte0


def tarefa_ecmwf_fontes(d, h, pegar_, membros, recortar, fontes=('gcs', 'aws')):
    """O passo inteiro (índice e GRIB) de uma fonte só; se ela falhar ou não tiver o passo, tenta a seguinte."""
    erro = None
    for nome in fontes:
        try:
            r, f0 = tarefa_ecmwf(d, h, pegar_, membros, recortar, ECMWF_FONTES[nome])
        except Exception as e:  # noqa: BLE001
            if isinstance(e, GradeMudou):
                raise
            erro = e
            print(f'::warning::ecmwf {d} {h} h: {nome} falhou ({e}); tentando a próxima fonte', flush=True)
            continue
        if r:
            return r, f0, nome
    if erro:
        raise erro
    return {}, None, None


# ---------------------------------------------------------------- montagem do arquivo de uma emissão
def emissao(d, modelo, est, pegar_=None, membros=None, passo_max=None, pasta=GRANDES, prazo=None):
    pegar_ = pegar_ or pegar
    cfg = MODELOS[modelo]
    mem = (membros or cfg['membros'])
    passos = [p for p in cfg['passos'] if not passo_max or p <= passo_max]
    nm, nw = len(mem), len(passos)
    t0, fonte0, faltas, erros, fontes, sem_tempo = time.time(), set(), [], [], {}, []
    est_ = {'grade': None, 'cel': None}
    trava = threading.Lock()

    def recortar(msg, v):                                            # dentro do fio: guarda só as células
        g, val = decodificar(msg)
        with trava:
            if est_['grade'] is None:
                est_['grade'], est_['cel'] = g, Celulas(g, est)
        if g.k != est_['grade'].k:
            raise GradeMudou(f'a grade mudou no meio da emissão ({modelo}, {v}): troca de versão?')
        c = est_['cel']
        return val[c.cp if v == 'P' else c.ci].astype(np.float32)

    def protegido(fn, *a):
        if prazo and time.time() > prazo:                            # passou do prazo: fecha a emissão; se faltou passo por tempo, ela não é guardada
            sem_tempo.append(a[:3])
            return {} if fn is tarefa_gefs else ({}, None, None)
        try:
            return fn(*a)
        except GradeMudou:
            raise
        except Exception as e:  # noqa: BLE001
            erros.append(f'{a[:2]}: {e}')
            print(f'::warning::{modelo} {a[:2]}: {e} (conta como faltando)', flush=True)
            return {} if fn is tarefa_gefs else ({}, None, None)

    bruto = {}                                                       # (membro, passo, var) → valores nas células
    if modelo == 'gefs':
        with ThreadPoolExecutor(cfg['fios']) as ex:
            fut = [ex.submit(protegido, tarefa_gefs, d, m, f, pegar_, recortar) for m in mem for f in passos]
            for fu in as_completed(fut):
                bruto.update(fu.result())
    else:
        horas = sorted(set(passos) | {h for h in range(3, 142, 6) if h <= max(passos)})
        with ThreadPoolExecutor(cfg['fios']) as ex:
            fut = [ex.submit(protegido, tarefa_ecmwf_fontes, d, h, pegar_, set(mem), recortar) for h in horas]
            for fu in as_completed(fut):
                r, f0, fo = fu.result()
                if f0:
                    fonte0.add(f0)
                if fo:
                    fontes[fo] = fontes.get(fo, 0) + 1
                bruto.update(r)
    grade, cel = est_['grade'], est_['cel']
    if grade is None:
        return None
    vars_ = cfg['vars']
    out = {v: np.full((nm, nw, len(cel.cp if v == 'P' else cel.ci)), FALTA, np.int16) for v in vars_}
    for a, m in enumerate(mem):
        for b, p in enumerate(passos):
            for v in vars_:
                x = janela(bruto, modelo, m, p, v)
                if x is None:
                    faltas.append(f'{m}:{p}:{v}')
                    continue
                q = np.round(x / ESCALA[v])
                out[v][a, b] = np.where(np.isfinite(q), np.clip(q, -32767, 32767), FALTA).astype(np.int16)
    meta = {'modelo': modelo, 'emissao': f'{d}T00Z', 'membros': [str(m) for m in mem], 'fim_janela_h': passos,
            'janela_h': 6, 'escala': {v: ESCALA[v] for v in vars_}, 'falta': FALTA,
            'grade': dict(zip(Grade.CHAVES, map(float, grade.k))), 'controle_ecmwf': sorted(fonte0),
            'fontes_ecmwf': fontes, 'sem_tempo': len(sem_tempo), 'faltando': len(faltas), 'faltando_lista': faltas[:200], 'erros': erros[:50],
            'ordem_vizinhos': grade.ordem(), 'tempo_s': round(time.time() - t0),
            'protocolo': 'D42 §8 e §10 4d', 'fonte': GEFS if modelo == 'gefs' else ECMWF_FONTES}
    lp, op = grade.latlon(cel.cp)
    li, oi = grade.latlon(cel.ci)
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, f'{d}_{modelo}.npz')
    with open(arq + '.tmp', 'wb') as fh:                             # gravação atômica
        np.savez_compressed(fh, meta=np.array(json.dumps(meta, ensure_ascii=False)), **out,
                            celulas_p=np.stack([lp, op], 1).astype(np.float32),
                            celulas_i=np.stack([li, oi], 1).astype(np.float32),
                            estacao_id=np.array(est.id.tolist(), dtype='U'),
                            estacao_latlon=np.array(est[['lat', 'lon']].to_numpy(float), dtype=np.float32),
                            estacao_viz_p=np.searchsorted(cel.cp, cel.viz).astype(np.int32),
                            estacao_viz_i=np.where(np.isin(cel.viz, cel.ci), np.searchsorted(cel.ci, cel.viz), -1)
                            .astype(np.int32))
    os.replace(arq + '.tmp', arq)
    return arq, meta


def publicada(d, modelo, pegar_=None, passo_max=None):
    """A rodada já saiu inteira? Confere o índice do último passo (GEFS: f384 do último membro; ECMWF: 360 h do enfo e do oper)."""
    pegar_ = pegar_ or pegar
    h = max(p for p in MODELOS[modelo]['passos'] if not passo_max or p <= passo_max)
    if modelo == 'gefs':
        return pegar_(GEFS.format(d=d, m=MODELOS['gefs']['membros'][-1], f=h) + '.idx') is not None
    return any(all(pegar_(b.format(d=d, h=h, s=s_, t=t) + '.index') is not None for s_, t in (('enfo', 'ef'), ('oper', 'fc')))
               for b in ECMWF_FONTES.values())


def janela(bruto, modelo, m, p, v):
    """Valor da janela (p−6, p] na unidade final; None se falta algum pedaço."""
    g = bruto.get
    if modelo == 'gefs':
        x = g((m, p, v))
        if x is None:
            return None
        return x - 273.15 if v in ('TX', 'TN', 'T2') else x
    if v in ('P', 'RS'):                                             # acumulados desde o passo 0 (m e J/m²)
        a, z = (g((m, p - 6, v)) if p > 6 else 0.0), g((m, p, v))
        if z is None or a is None:
            return None
        return np.maximum(z - a, 0) * 1000 if v == 'P' else (z - a) / 21600.0
    if v in ('TX', 'TN'):
        x6 = g((m, p, v + '6'))
        if x6 is not None:
            return x6 - 273.15
        a, z = g((m, p - 3, v + '3')), g((m, p, v + '3'))
        if a is None or z is None:
            return None
        return (np.maximum(a, z) if v == 'TX' else np.minimum(a, z)) - 273.15
    x = g((m, p, v))
    if x is None:
        return None
    return x - 273.15 if v in ('T2', 'D2') else x


# ---------------------------------------------------------------- teste sintético (regra 5): sem rede, GRIBs inventados
def _grib(campo_val, shortName=None, discipline=0, cat=0, num=0, ni=36, nj=19, la0=90.0, lo0=0.0, inc=10.0):
    import eccodes as ec
    g = ec.codes_grib_new_from_samples('regular_ll_sfc_grib2')
    for k, v in (('Ni', ni), ('Nj', nj), ('latitudeOfFirstGridPointInDegrees', la0),
                 ('longitudeOfFirstGridPointInDegrees', lo0), ('latitudeOfLastGridPointInDegrees', la0 - inc * (nj - 1)),
                 ('longitudeOfLastGridPointInDegrees', lo0 + inc * (ni - 1)), ('iDirectionIncrementInDegrees', inc),
                 ('jDirectionIncrementInDegrees', inc), ('jScansPositively', 0), ('bitsPerValue', 24)):
        ec.codes_set(g, k, v)
    ec.codes_set_values(g, np.asarray(campo_val, float))
    b = ec.codes_get_message(g)
    ec.codes_release(g)
    return b


def sintetico():
    ni, nj, inc = 36, 19, 10.0                                       # grade de 10° (lat 90..−90, lon 0..350)
    la = np.repeat(90 - inc * np.arange(nj), ni)
    lo = np.tile(inc * np.arange(ni), nj)
    est = pd.DataFrame({'id': ['ana:1:p', 'inmet:A001', 'inmet:A002'], 'lat': [-15.0, -23.0, -3.0],
                        'lon': [-47.0, -46.0, -60.0]})

    def campo(m, p, v):                                              # valor conhecido em cada célula
        return la * 0.01 + ((lo + 180) % 360 - 180) * 0.001 + p * 0.1 + m + {'P': 1, 'TX': 300, 'TN': 280, 'T2': 295,
                                                                             'UR': 50, 'U': 2, 'V': -3, 'RS': 200}[v]

    # --- GEFS: monta arquivo + .idx no formato do NOAA para 2 membros e 2 passos; o p01 falta no passo 12 (404)
    d = date(2026, 12, 12)
    srv = {}
    for mi, m in enumerate(['c00', 'p01']):
        for f in (6, 12):
            if m == 'p01' and f == 12:
                continue
            arq, idx = b'', []
            ordem = [('VIS', 'surface', f'{f} hour fcst', None)] + [
                (var, niv, (f'{f - 6}-{f} hour {tp} fcst' if tp else f'{f} hour fcst'), v)
                for v, (var, niv, tp) in CAMPOS_GEFS.items()]
            for n, (var, niv, tempo, v) in enumerate(ordem, 1):
                idx.append(f'{n}:{len(arq)}:d=2026121200:{var}:{niv}:{tempo}:ENS=+{mi}')
                arq += _grib(campo(mi, f, v) if v else np.zeros(ni * nj))
            url = GEFS.format(d=d, m=m, f=f)
            srv[url], srv[url + '.idx'] = arq + _grib(np.zeros(ni * nj)), ('\n'.join(idx) + f'\n{len(idx) + 1}:{len(arq)}:x:END:x:x\n').encode()
    pedidos = []

    def falso(url, faixa=None):
        pedidos.append((url, faixa))
        b = srv.get(url)
        return None if b is None else (b[faixa[0]:None if faixa[1] is None else faixa[1] + 1] if faixa else b)

    tmp = os.path.join('/tmp', 'membros_v2_sintetico')
    arq, meta = emissao(d, 'gefs', est, falso, membros=['c00', 'p01'], passo_max=12, pasta=tmp)
    z = np.load(arq, allow_pickle=False)
    g = Grade.__new__(Grade)
    g.ni, g.nj, g.la0, g.lo0, g.di, g.dj, g.jpos = ni, nj, 90.0, 0.0, inc, inc, 0
    viz = g.vizinhos(est.lat.values, est.lon.values)
    cp = np.unique(viz)
    ci = np.unique(viz[1:])
    assert (z['celulas_p'][:, 0] == la[cp]).all() and np.allclose(z['celulas_p'][:, 1], (lo[cp] + 180) % 360 - 180)
    assert z['P'].shape == (2, 2, len(cp)) and z['TX'].shape == (2, 2, len(ci)), (z['P'].shape, z['TX'].shape)
    assert np.allclose(z['P'][0, 1] * 0.1, campo(0, 12, 'P')[cp], atol=0.051)
    assert np.allclose(z['TX'][1, 0] * 0.01, campo(1, 6, 'TX')[ci] - 273.15, atol=0.006)
    assert np.allclose(z['RS'][0, 0] * 0.1, campo(0, 6, 'RS')[ci], atol=0.051)
    assert np.allclose(z['T2'][0, 0] * 0.01, campo(0, 6, 'T2')[ci] - 273.15, atol=0.006)
    assert (z['P'][1, 1] == FALTA).all() and meta['faltando'] == 8, meta['faltando']   # p01 sem o passo 12
    assert meta['ordem_vizinhos'] == ['NO', 'NE', 'SO', 'SE']
    # cada estação acha suas 4 células: o canto superior esquerdo da estação 1 (−15, −47) é (−10, −50)
    k = z['estacao_viz_p'][0, 0]
    assert tuple(z['celulas_p'][k]) == (-10.0, -50.0), tuple(z['celulas_p'][k])
    assert all(p[1] is None or p[1][1] - p[1][0] > 0 for p in pedidos)
    nped = sum(1 for p in pedidos if p[1])
    assert nped == 3, nped                                           # 3 arquivos existentes → 1 pedido de faixa cada (juntou)

    # um pedaço que dá erro de rede conta como faltando e não derruba a emissão
    def com_erro(url, faixa=None):
        if 'gep01' in url and faixa:
            raise IOError('erro de teste')
        return falso(url, faixa)
    _, meta_e = emissao(d, 'gefs', est, com_erro, membros=['c00', 'p01'], passo_max=12, pasta=tmp + '_erro')
    assert meta_e['faltando'] == 16 and len(meta_e['erros']) == 1, (meta_e['faltando'], meta_e['erros'])

    # último campo do .idx sem linha seguinte → faixa aberta, e o pedido traz o resto do arquivo
    u = GEFS.format(d=d, m='c00', f=6)
    idx_sem_fim = srv[u + '.idx'].decode().strip().splitlines()[:-1]
    fx = faixas_gefs('\n'.join(idx_sem_fim), 6)
    assert fx[-1][1] is None and len(baixar_campos(u, fx, falso)) == 8

    # grade que começa em −180° (como a do ECMWF): as 4 células certas em volta de (−15,1; −47,1)
    g2 = Grade.__new__(Grade)
    g2.ni, g2.nj, g2.la0, g2.lo0, g2.di, g2.dj, g2.jpos = 1440, 721, 90.0, -180.0, 0.25, 0.25, 0
    la2, lo2 = g2.latlon(g2.vizinhos([-15.1], [-47.1])[0])
    assert np.allclose(la2, [-15.0, -15.0, -15.25, -15.25]) and np.allclose(lo2, [-47.25, -47.0, -47.25, -47.0]), (la2, lo2)
    # depois de 144 h o ECMWF traz a máx./mín. de 6 h prontas
    assert np.allclose(janela({(1, 150, 'TX6'): np.array([300.0])}, 'ecmwf', 1, 150, 'TX'), 26.85)

    # --- ECMWF: acumulados, 3 h → 6 h; controle do 'oper' (sem 'cf') e do 'cf' (quando o conjunto traz)
    for com_cf in (False, True):
        ecmwf_sintetico(d, est, srv, falso, viz, la, ni, nj, tmp, com_cf)
    # Google Cloud recusa (503) → o mesmo passo vem do AWS, sem falta
    def gcs_fora(url, faixa=None):
        if 'storage.googleapis.com' in url:
            raise IOError('503 de teste')
        return falso(url.replace(ECMWF_FONTES['aws'].split('{')[0], ECMWF_FONTES['gcs'].split('{')[0]), faixa)
    _, meta_f = emissao(d, 'ecmwf', est, gcs_fora, membros=[0, 1, 2], passo_max=12, pasta=tmp + '_aws')
    assert meta_f['faltando'] == 0 and meta_f['fontes_ecmwf'] == {'aws': 4}, (meta_f['faltando'], meta_f['fontes_ecmwf'])
    assert meta_f['controle_ecmwf'] == ['cf']
    # prazo já vencido: nenhum passo começa e nada é gravado (a próxima rodada tenta de novo)
    assert emissao(d, 'ecmwf', est, falso, membros=[0, 1, 2], passo_max=12, pasta=tmp + '_prazo', prazo=time.time() - 1) is None
    # janela sem um pedaço → faltando, nunca inventa
    assert janela({(1, 12, 'P'): np.zeros(2)}, 'ecmwf', 1, 12, 'P') is None
    print('membros_v2 sintético: ok', flush=True)


def ecmwf_sintetico(d, est, srv, falso, viz, la, ni, nj, tmp, com_cf):
    srv.clear()
    for h in (3, 6, 9, 12):
        for s, t in (('enfo', 'ef'), ('oper', 'fc')):
            arq, ind = b'', []
            ms = ([0, 1, 2] if com_cf else [1, 2]) if s == 'enfo' else [0]
            prm = ['mx2t3', 'mn2t3'] + ([] if h % 6 else ['tp', 'ssrd', '2t', '2d', '10u', '10v'])
            for pa in prm:
                for m in ms:
                    base = {'tp': 0.001 * h * (m + 1), 'ssrd': 21600.0 * 100 * h / 6, '2t': 290 + m, '2d': 280 + m,
                            '10u': 1.0 + m, '10v': -1.0, 'mx2t3': 300 + h + m, 'mn2t3': 280 - h + m}[pa]
                    b = _grib(np.full(ni * nj, base) + la * 0.0001)
                    tp_ = 'fc' if s == 'oper' else ('cf' if m == 0 else 'pf')
                    x = {'param': pa, 'levtype': 'sfc', 'type': tp_, '_offset': len(arq), '_length': len(b), 'step': h}
                    if tp_ == 'pf':
                        x['number'] = m
                    ind.append(json.dumps(x))
                    arq += b
            u = ECMWF.format(d=d, h=h, s=s, t=t)
            srv[u + '.grib2'], srv[u + '.index'] = arq, '\n'.join(ind).encode()
    arq, meta = emissao(d, 'ecmwf', est, falso, membros=[0, 1, 2], passo_max=12, pasta=tmp)
    z = np.load(arq, allow_pickle=False)
    c = la[np.unique(viz)] * 0.0001
    assert meta['controle_ecmwf'] == (['cf'] if com_cf else ['oper']), meta['controle_ecmwf']
    assert np.allclose(z['P'][1, 1] * 0.1, np.maximum(0.001 * 6 * 2, 0) * 1000, atol=0.051)          # 12h − 6h, membro 1
    assert np.allclose(z['P'][0, 0] * 0.1, (0.006 + c) * 1000, atol=0.12)                             # 0–6 h, controle
    assert np.allclose(z['RS'][2, 1] * 0.1, 100.0, atol=0.06)                                         # J/m² → W/m²
    ci_ = la[np.unique(viz[1:])] * 0.0001
    assert np.allclose(z['TX'][1, 1] * 0.01, 300 + 12 + 1 + ci_ - 273.15, atol=0.011)                 # máx(9 h, 12 h)
    assert np.allclose(z['TN'][2, 0] * 0.01, 280 - 6 + 2 + ci_ - 273.15, atol=0.011)                  # mín(3 h, 6 h)
    assert meta['faltando'] == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--datas', default='')
    ap.add_argument('--modelos', default='gefs,ecmwf')
    ap.add_argument('--membros', type=int, default=0)
    ap.add_argument('--passo-max', type=int, default=0)
    ap.add_argument('--pular', default='', help='arquivo com nomes de arquivos já guardados (um por linha)')
    ap.add_argument('--prazo-min', type=float, default=float(os.environ.get('PRAZO_MIN', 270)),
                    help='minutos a partir do início; depois disso não começa passo novo e fecha a emissão; se faltou passo por tempo, ela não é guardada')
    a = ap.parse_args()
    prazo = time.time() + 60 * a.prazo_min
    PRAZO_DURO[0] = prazo + 20 * 60
    hoje = datetime.now(timezone.utc).date()
    datas = [date.fromisoformat(x) for x in a.datas.split(',') if x] or [hoje, hoje - timedelta(days=1), hoje - timedelta(days=2)]
    pular = set(open(a.pular).read().split()) if a.pular and os.path.exists(a.pular) else set()
    est = estacoes()
    erro = 0
    for d in datas:
        for mod in a.modelos.split(','):
            nome = f'{d}_{mod}.npz'
            if nome in pular or os.path.exists(os.path.join(GRANDES, nome)):
                print(f'{nome} já guardado', flush=True)
                continue
            mem = MODELOS[mod]['membros'][:a.membros] if a.membros else None
            if time.time() > prazo:
                print(f'::warning::{nome}: passou do prazo de {a.prazo_min:.0f} min; fica para a próxima rodada', flush=True)
                continue
            try:
                if d == hoje and not publicada(d, mod, passo_max=a.passo_max or None):
                    print(f'{nome}: a rodada de hoje ainda não saiu inteira; fica para amanhã', flush=True)
                    continue
                r = emissao(d, mod, est, membros=mem, passo_max=a.passo_max or None, prazo=prazo)
            except Exception as e:  # noqa: BLE001
                print(f'::error::{nome}: {e}', flush=True)
                erro = 1
                continue
            if r is None:
                print(f'{nome}: emissão ainda não publicada', flush=True)
                continue
            arq, meta = r
            if meta['sem_tempo']:                                    # cortada pelo prazo: não guarda; tenta de novo depois
                os.remove(arq)
                print(f'::error::{nome}: {meta["sem_tempo"]} passos sem tempo; não guardada, fica para a próxima rodada', flush=True)
                erro = 1
                continue
            if meta['faltando'] and d == hoje:                       # hoje ainda pode estar saindo: tenta de novo amanhã
                os.remove(arq)
                print(f'{nome}: incompleta hoje ({meta["faltando"]} pedaços); fica para a rodada de amanhã', flush=True)
                continue
            mb = os.path.getsize(arq) / 2 ** 20
            os.makedirs(PASTA, exist_ok=True)
            reg = os.path.join(PASTA, f'MEMBROS_{mod}.md')  # um arquivo por modelo: os dois jobs não se atropelam
            if not os.path.exists(reg):
                open(reg, 'w', encoding='utf-8').write(
                    '# Guarda diária dos membros do GEFS e do ECMWF IFS ENS (D42 §8 e §10 4d)\n\nUma linha por emissão e '
                    "modelo. O arquivo fica, para sempre, na release 'membros-v2-AAAA-MM' do sab-previsoes (privado). D42 §7: "
                    '"As 90 emissões só começam a contar quando existir a rotina de download e guarda dos membros do GEFS e do '
                    'ECMWF". O que conta como emissão válida (completa ou com falta) é PROPOSTA, sem decisão.\n\n'
                    '| Emissão | Modelo | Membros | Janelas de 6 h | Células (precipitação / outras) | Faltando | MB | Tempo |\n'
                    '|---|---|---|---|---|---|---|---|\n')
            z = np.load(arq)
            open(reg, 'a', encoding='utf-8').write(
                f'| {d} | {mod} | {len(meta["membros"])} | {len(meta["fim_janela_h"])} | {z["P"].shape[2]} / '
                f'{z["TX"].shape[2]} | {meta["faltando"]} | {mb:.1f} | {meta["tempo_s"]} s |\n')
            print(f'✅ {nome}: {len(meta["membros"])} membros, faltando {meta["faltando"]}, {mb:.1f} MB', flush=True)
    return erro


if __name__ == '__main__':
    sintetico()
    if os.environ.get('MEMBROS_V2_SINTETICO') != '1':
        sys.exit(main())
