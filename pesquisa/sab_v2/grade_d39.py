"""Grade diária do D39: as 8 bandas de um mês, a 0,1° (452 × 391, regras['pixel']), a partir das séries limpas das estações
da grade e do método escolhido para cada variável.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Grade diária"): "escrever o código que gera a grade diária de
452 × 391 das 8 bandas a partir das séries limpas e do método escolhido (IDW, ADW, com ou sem altitude, krigagem e os outros
concorrentes do §3, passo 5, quando tiverem código), com o déficit de pressão de vapor e a evapotranspiração de referência
calculados na grade pela FAO-56, um arquivo por mês." Escrito depois do teste pesquisa/sab_v2/teste_grade_d39.py (rodado
antes contra o módulo vazio).

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - precipitação, temperaturas máxima e mínima do ar, umidade relativa do ar, velocidade do vento a 2 m e radiação solar
    interpoladas; déficit de pressão de vapor e evapotranspiração de referência calculados na grade pela FAO-56 (l.28-29;
    emenda 2, item 1); a mesma função serve à ET-1 (nota de 23/12/2026) nos pixels que ficam com o BR-DWGD;
  - IDW e ADW, com ou sem altitude, com as contas do limites_d39.interpolar (CH-1, EV-1, ZD-1, MN-1, IN-7); krigagem com as
    do krigagem_d39 (LC-1 (v) e VG-1), o variograma de cada mês do calendário com as estações da grade em todos os anos;
  - a rede guardada nunca entra na grade (§3, passo 6): estação marcada como guardada é erro;
  - FAO-56: es (eq. 11 e 12), ea pela umidade relativa média do ar (eq. 19), Ra (eq. 21), Rso (eq. 37), Rnl (eq. 39, com
    Rs/Rso limitado a 1,0), G = 0 no passo diário (eq. 42), ETo (eq. 6), pressão pela altitude (eq. 7) e γ (eq. 8).

Entrada: `series` {(rede, estação, variável): compacto_d39.Serie} das estações da grade; `metodos` {variável: {'método',
'candidato'}} para as seis; `altitude_pixel` (linhas × colunas, do altitude_pixel_d39) e `mascara` (True = pixel do Brasil).
Na krigagem: `variogramas` {variável: variogramas_da_grade(...)}, `covariaveis_estacao` {variável: {nome: {estação: Serie}}} e
`covariaveis_pixel` {variável: {nome: (dias do mês × linhas × colunas)}}, na data do dia D (JD-1 e LP-1 são do leitor).
[23/12/2026] Por variável: a covariável ERA5-Land é o ERA5-Land da mesma variável (LC-1 (v), D39; LP-1).
`variogramas_da_grade` recebe só as covariáveis da sua variável ({nome: {estação: Serie}}).
Saída: {'ano', 'mês', 'dias', 'bandas': {nome curto: (dias × linhas × colunas), float32, NaN = sem valor}, 'contagens',
'métodos', 'estações'}; salvar_mes grava um arquivo grade_d39_AAAA_MM.npz e devolve o SHA-256.

Leituras declaradas (⚠; onde for escolha, "decidido pela recomendação" pela exceção de 23/12; para a revisão):
  ⚠ o valor interpolado não é ajustado: mínima maior que a máxima, radiação solar acima da de céu claro e umidade relativa
    do ar fora de 0 a 100 ficam como saíram e são contadas; na krigagem valem os limites físicos do krigagem_d39 (nº 342), sem
    contagem [decidido pela recomendação]; [24/12/2026] a mínima maior que a máxima deixa de ficar como saiu: por decisão do
    responsável (item 9 do código único), as duas trocam de lugar, com contagem, depois do satélite e do tratamento individual
    e antes das derivadas, que não mudam com a troca (a FAO-56 usa as duas de forma simétrica); [25/12/2026] a radiação solar
    também deixa de ficar como saiu (item 6 do bloco do responsável; reabre a leitura do nº 343): antes das derivadas, o que passa
    da radiação de céu claro (FAO-56, eq. 37) é cortado nela, e o que fica abaixo de 3% da radiação no topo da atmosfera (eq. 21)
    sobe para 3%, contados no total e por região (quando há `regiao_pixel`); o mês é o do arquivo;
  ⚠ os 3% sobem até o primeiro múltiplo de 0,01 MJ m⁻² d⁻¹ (o passo da banda do V2) igual ou acima deles, para o valor gravado não
    arredondar para baixo do limite; no pixel sem altitude não há céu claro, e o teto não se aplica [decidido pela recomendação];
  ⚠ evapotranspiração de referência negativa vai a 0 e é contada, como no motor do SAB; a banda do V2 não guarda negativo
    [decidido pela recomendação]; os outros cortes do motor (Rnl ≥ 0) não são usados, porque não estão na FAO-56;
  ⚠ o valor no pixel é o do centro dele; o pixel fora da máscara, sem vizinha com dado, sem altitude (onde ela entra) ou sem
    covariável no dia fica NaN e é contado;
  ⚠ na anomalia, a normal do pixel (e o variograma dela) usa todas as estações com normal no mês do calendário, com ou sem
    valor no mês; o parâmetro `normais` (normais_da_grade) traz isso pronto, para quem roda vários meses;
  ⚠ no valor do dia, só entram na busca as estações com algum valor no mês; a busca começa pelas 64 mais próximas de cada pixel e passa a
    todas quando elas não bastam (mesma saída);
  ⚠ [23/12/2026, item (7) da fila] com o satélite (`satelite`), vale o valor dele no pixel e dia em que ele prevê, desde 01/01/1981;
    nos outros (antes de 02/01/1981, depois da última imagem, dia ou pixel sem o produto), o do método sem satélite, com as duas
    contagens, como no ponto_d39 e no satelite_1981_d39 (nº 365);
  ⚠ as séries entram como estão (unidades e altura do vento do pipeline: mm, °C, %, m s⁻¹ a 2 m e MJ m⁻² d⁻¹);
  ⚠ a interpolação da anomalia é a do anomalia_d39 ([23/12/2026]; candidato com o interpolador, o estrato, a krigagem e o
    limiar da grade). As duas etapas são as do duas_etapas_d39 (PO-1). O ajuste pela altitude é o do
    gradiente_d39 (GR-1), com os coeficientes e a região de cada pixel vindos de quem chama.
Só numpy, scipy (cKDTree, para as vizinhas) e os módulos do D39. Sem Earth Engine, sem rede. Só salvar_mes grava.
"""
import copy
import hashlib
import json
import math
import os
from datetime import date

import numpy as np
from scipy.spatial import cKDTree

import anomalia_d39 as AN
import duas_etapas_d39 as DE
import gradiente_d39 as GD
import krigagem_d39 as KR
from satelite_1981_d39 import INICIO_DO_SATELITE
import limites_d39 as LIM

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
CURTOS = {P: 'pr', TX: 'tasmax', TN: 'tasmin', UR: 'hurs', VT: 'u2', RS: 'rsds'}
METODOS = ('IDW', 'IDW com altitude', 'ADW', 'ADW com altitude', 'krigagem', 'gradiente', 'duas etapas', 'anomalia')
CANDIDATAS = 64


# ------------------------------------------------------------------------------------------------ FAO-56
def es(t):
    """Pressão de vapor de saturação (kPa), FAO-56, eq. 11."""
    return 0.6108 * np.exp(17.27 * t / (t + 237.3))


def ra(latitude, dia_do_ano):
    """Radiação extraterrestre (MJ m⁻² d⁻¹), FAO-56, eq. 21 a 25."""
    fi = np.radians(latitude)
    dr = 1 + 0.033 * math.cos(2 * math.pi * dia_do_ano / 365)
    delta = 0.409 * math.sin(2 * math.pi * dia_do_ano / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(fi) * math.tan(delta), -1.0, 1.0))
    return 24 * 60 / math.pi * 0.0820 * dr * (ws * np.sin(fi) * math.sin(delta) + np.cos(fi) * math.cos(delta) * np.sin(ws))


def rso(latitude, altitude, dia_do_ano):
    """Radiação de céu claro, FAO-56, eq. 37."""
    return (0.75 + 2e-5 * altitude) * ra(latitude, dia_do_ano)


def eto_com_ea(tmax, tmin, ea, u2, rs, latitude, altitude, dia_do_ano):
    """ETo FAO-56 Penman-Monteith diária (eq. 6), sem corte do resultado."""
    tm = (tmax + tmin) / 2
    esm = (es(tmax) + es(tmin)) / 2
    delta = 4098 * es(tm) / (tm + 237.3) ** 2
    gama = 0.000665 * 101.3 * ((293 - 0.0065 * altitude) / 293) ** 5.26
    claro = rso(latitude, altitude, dia_do_ano)
    razao = np.minimum(rs / claro, 1.0)
    rnl = 4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * np.sqrt(ea)) * (1.35 * razao - 0.35)
    rn = 0.77 * rs - rnl
    return (0.408 * delta * rn + gama * 900 / (tm + 273) * u2 * (esm - ea)) / (delta + gama * (1 + 0.34 * u2))


def derivadas(tmax, tmin, ur, u2, rs, latitude, altitude, dia_do_ano):
    """(déficit de pressão de vapor, ETo sem corte), com ea pela umidade relativa média do ar (FAO-56, eq. 12 e 19)."""
    esm = (es(tmax) + es(tmin)) / 2
    ea = ur / 100 * esm
    return esm - ea, eto_com_ea(tmax, tmin, ea, u2, rs, latitude, altitude, dia_do_ano)


# ------------------------------------------------------------------------------------------------ geometria
def _haversine(la1, lo1, la2, lo2, raio):
    """Como o limites_d39._haversine, em arranjos (graus)."""
    la1, lo1, la2, lo2 = (np.radians(x) for x in (la1, lo1, la2, lo2))
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * raio * np.arcsin(np.minimum(1.0, np.sqrt(h)))


def centros(pix, regras):
    """(latitudes, longitudes) dos centros dos pixels `pix` (n × 2, linha e coluna): o ponto da grade (PQ-1, BP-1)."""
    rp = regras['pixel']
    passo = float(rp['passo'])
    return float(rp['origem_norte']) - (pix[:, 0] + 0.5) * passo, float(rp['origem_oeste']) + (pix[:, 1] + 0.5) * passo


def _azimute(la1, lo1, la2, lo2):
    """Como o limites_d39._azimute, em arranjos (graus)."""
    la1, lo1, la2, lo2 = (np.radians(x) for x in (la1, lo1, la2, lo2))
    d = lo2 - lo1
    return np.arctan2(np.sin(d) * np.cos(la2), np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(d))


def _oc1(c):
    return str(c).encode('utf-8')


class _Estacoes:
    """As estações com valor de uma variável no mês, em ordem de código, com o quadro (estação × dia)."""

    def __init__(self, series, cad, variavel, dias, valido_extra=None):
        minhas = {}
        for (_r, st, var), s in series.items():
            if var != variavel:
                continue
            if st in minhas:
                raise ValueError(f'a estação {st} tem {var} em duas redes')
            minhas[st] = s
        d0, nd = dias[0], len(dias)
        nomes, linhas = [], []
        for st in sorted(minhas, key=_oc1):
            s = minhas[st]
            dentro = (s.dia >= d0) & (s.dia < d0 + nd)
            v = np.full(nd, np.nan)
            v[s.dia[dentro] - d0] = s.valor[dentro]
            if np.isnan(v).all():
                continue
            if st not in cad:
                raise ValueError(f'estação sem cadastro: {st}')
            if cad[st].get('guardada'):
                raise ValueError(f'a estação {st} é da rede guardada e não entra na grade')
            nomes.append(st)
            linhas.append(v)
        self.nomes, self.v = nomes, np.array(linhas).reshape(len(nomes), nd)
        self.lat = np.array([float(cad[st]['latitude']) for st in nomes])
        self.lon = np.array([float(cad[st]['longitude']) for st in nomes])
        self.alt = np.array([np.nan if cad[st].get('altitude') is None else float(cad[st]['altitude']) for st in nomes])
        self.valido = ~np.isnan(self.v)

    def arvore(self):
        self.tree = cKDTree(_xyz(self.lat, self.lon))


def _xyz(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], axis=1)


def _escolhe(est, plat, plon, n, k, raio):
    """Para cada pixel, as k estações mais próximas em ordem de (distância, código) e, em cada dia, as n primeiras com valor:
    (cand p×k, dist p×k, sel p×n×dias (posições em cand), cnt p×dias, incompleto p)."""
    total = len(est.nomes)
    if k >= total:
        cand = np.broadcast_to(np.arange(total), (len(plat), total))
    else:
        cand = est.tree.query(_xyz(plat, plon), k=k)[1].reshape(len(plat), k)
    dist = _haversine(plat[:, None], plon[:, None], est.lat[cand], est.lon[cand], raio)
    ordem = np.lexsort((cand, dist))
    cand, dist = np.take_along_axis(cand, ordem, 1), np.take_along_axis(dist, ordem, 1)
    tem = est.valido[cand]                                                   # p × k × dias
    sel = np.argsort(~tem, axis=1, kind='stable')[:, :n]                     # p × n × dias
    soma = tem.sum(axis=1)
    cnt = np.minimum(soma, sel.shape[1])
    if cand.shape[1] >= total:
        incompleto = np.zeros(len(plat), bool)
    else:
        usada = np.arange(sel.shape[1])[None, :, None] < cnt[:, None, :]
        d_sel = dist[np.arange(len(plat))[:, None, None], sel]
        incompleto = (soma < n).any(axis=1) | (usada & (d_sel >= dist[:, -1][:, None, None] * (1 - 1e-12))).any(axis=(1, 2))
    return cand, dist, sel, cnt, incompleto


def _por_lotes(est, plat, plon, n, candidatas, lote, raio, conta):
    """Aplica conta(indices, cand, dist, sel, cnt) por lotes de pixels, refazendo com todas as estações os que precisarem."""
    total = len(est.nomes)
    for a in range(0, len(plat), lote):
        ids = np.arange(a, min(a + lote, len(plat)))
        cand, dist, sel, cnt, incompleto = _escolhe(est, plat[ids], plon[ids], n, min(candidatas, total), raio)
        ok = ~incompleto
        if ok.any():
            conta(ids[ok], cand[ok], dist[ok], sel[ok], cnt[ok])
        ruins = ids[incompleto]
        passo = max(1, 2_000_000 // max(total * est.v.shape[1], 1))
        for b in range(0, len(ruins), passo):
            r = ruins[b:b + passo]
            conta(r, *_escolhe(est, plat[r], plon[r], n, total, raio)[:4])


def _vizinhas(cand, dist, sel, cnt):
    """(estação p×n×dias, distância p×n×dias, usada p×n×dias)."""
    p = np.arange(len(cand))[:, None, None]
    return cand[p, sel], dist[p, sel], np.arange(sel.shape[1])[None, :, None] < cnt[:, None, :]


# ------------------------------------------------------------------------------------------------ IDW e ADW
def _interpola(est, plat, plon, palt, variavel, metodo, regras, candidatas, lote, beta=None):
    ri, raio = regras['interpolação'], regras['raio_da_terra_km']
    com_alt, adw = metodo.endswith('com altitude'), metodo.startswith('ADW')
    if com_alt and np.isnan(est.alt).any():
        raise ValueError(f'{variavel}: estação sem altitude no método com altitude: '
                         f'{[s for s, a in zip(est.nomes, est.alt) if math.isnan(a)][:5]}')
    nd = est.v.shape[1]
    out = np.full((len(plat), nd), np.nan)
    g = ri['gradiente_C_por_m']

    def conta(ids, cand, dist, sel, cnt):
        quem, d, usada = _vizinhas(cand, dist, sel, cnt)
        z = est.v[quem, np.arange(nd)[None, None, :]]
        if com_alt:
            z = z + (est.alt[quem] - palt[ids][:, None, None]) * g
        if beta is not None:                                                    # GR-1
            z = z + beta[ids][:, None, :] * (palt[ids][:, None, None] - est.alt[quem])
        z = np.where(usada, z, 0.0)
        with np.errstate(divide='ignore', invalid='ignore'):
            if not adw:
                w = np.where(usada & (d > 0), 1.0 / d ** ri['potência_do_idw'], 0.0)
            else:
                dec, m = ri['decaimento_km'][variavel], ri['expoente_m'][variavel]
                w0 = np.where(usada, np.exp(-m * d / dec), 0.0)
                az = _azimute(plat[ids][:, None], plon[ids][:, None], est.lat[cand], est.lon[cand])
                az = az[np.arange(len(ids))[:, None, None], sel]
                num = np.zeros_like(w0)
                for k in range(w0.shape[1]):
                    num[:, k] = (w0 * (1 - np.cos(az[:, k:k + 1] - az))).sum(axis=1)
                den = w0.sum(axis=1, keepdims=True) - w0
                w = w0 * (1 + np.where(den > 0, num / np.where(den > 0, den, 1.0), 0.0))
            tot = w.sum(axis=1)
            out[ids] = np.where(tot > 0, (w * z).sum(axis=1) / np.where(tot > 0, tot, 1.0), np.nan)

    _por_lotes(est, plat, plon, ri['vizinhas'], candidatas, lote, raio, conta)
    casas = ri['casas_decimais_da_coordenada']                                          # ZD-1: estação no ponto
    onde = {}
    for j in range(len(est.nomes)):
        onde.setdefault((round(float(est.lat[j]), casas), round(float(est.lon[j]), casas)), []).append(j)
    for i in range(len(plat)):
        iguais = onde.get((round(float(plat[i]), casas), round(float(plon[i]), casas)))
        if not iguais:
            continue
        z = est.v[iguais]
        if com_alt:
            z = z + ((est.alt[iguais] - palt[i]) * g)[:, None]
        if beta is not None:
            z = z + beta[i][None, :] * (palt[i] - est.alt[iguais])[:, None]
        ha = est.valido[iguais]
        n = ha.sum(axis=0)
        media = np.where(ha, z, 0.0).sum(axis=0) / np.where(n > 0, n, 1)
        out[i] = np.where(n > 0, media, out[i])
    return out


# ------------------------------------------------------------------------------------------------ krigagem
def variogramas_da_grade(series, cadastro, variavel, candidato, regras, covariaveis_estacao):
    """{mês do calendário: (modelo, pepita, patamar, alcance)} com as estações da grade em todos os anos (VG-1)."""
    cad = {c['estação']: c for c in cadastro}
    ests = sorted({st for (_r, st, v) in series if v == variavel}, key=_oc1)
    for st in ests:
        if cad[st].get('guardada'):
            raise ValueError(f'a estação {st} é da rede guardada e não entra na grade')
    rede = KR._Rede(series, cad, {'grupo': {st: 0 for st in ests}}, variavel, [candidato], covariaveis_estacao, regras)
    covs, modelo = tuple(candidato['covariáveis']), candidato['modelo']
    fora = frozenset()
    rede.variograma(fora, covs, modelo, int(rede.mes[0]))
    return {m: rede.variograma(fora, covs, modelo, m) for m in sorted(rede._vg[(fora, covs)])}


def _quadro_cov(serie, d0, nd):
    v = np.full(nd, np.nan)
    if serie is not None:
        dentro = (serie.dia >= d0) & (serie.dia < d0 + nd)
        v[serie.dia[dentro] - d0] = serie.valor[dentro]
    return v


def _krigagem(est, plat, plon, palt, pix, variavel, cand, variograma, cov_est, cov_pix, dias, regras, candidatas, lote,
              limitar=True):
    raio = regras['raio_da_terra_km']
    covs, nd = tuple(cand['covariáveis']), len(dias)
    nst = len(est.nomes)
    modelo, c0, c, a = variograma
    cov_q = {}
    for n in covs:
        if n == 'altitude':
            continue
        if n not in (cov_est or {}) or n not in (cov_pix or {}):
            raise ValueError(f'{variavel}: falta a covariável {n} nas estações ou nos pixels')
        cov_q[n] = {st: _quadro_cov(cov_est[n].get(st), dias[0], nd) for st in est.nomes}
    alt = {st: (None if math.isnan(v) else v) for st, v in zip(est.nomes, est.alt)}
    x = KR._monta(est.nomes, alt, cov_q, covs, nd)                                      # estação × dia × p
    est.valido = est.valido & ~np.isnan(x).any(axis=2)
    x = np.where(est.valido[..., None], x, 0.0)
    y = np.where(est.valido, est.v, 0.0)
    beta = KR._resolve(np.einsum('jdp,jdq->dpq', x, x), np.einsum('jdp,jd->dp', x, y), est.valido.sum(axis=0), x.shape[2])
    x0 = np.ones((len(plat), nd, len(covs) + 1))
    for k, n in enumerate(covs):
        if n == 'altitude':
            x0[:, :, k + 1] = palt[:, None]
        else:
            g = np.asarray(cov_pix[n], float)
            x0[:, :, k + 1] = g[:, pix[:, 0], pix[:, 1]].T
    out = np.full((len(plat), nd), np.nan)
    if not nst:
        return out
    nv = cand['vizinhas']

    def pesos(chaves, ids):
        """Pesos (soma 1) de cada linha (pixel local, n vizinhas com -1 onde falta)."""
        w = np.zeros((len(chaves), chaves.shape[1] - 1))
        k_de = (chaves[:, 1:] >= 0).sum(axis=1)
        for k in np.unique(k_de).tolist():
            if not k:
                continue
            quem = np.flatnonzero(k_de == k)
            viz = chaves[quem, 1:k + 1]
            px = ids[chaves[quem, 0]]
            la = np.column_stack([est.lat[viz], plat[px]])
            lo = np.column_stack([est.lon[viz], plon[px]])
            d = _haversine(la[:, :, None], lo[:, :, None], la[:, None, :], lo[:, None, :], raio)
            gm = np.where(d > 0, c0 + c * KR._forma(d, a, modelo), 0.0)
            m = np.ones((len(quem), k + 1, k + 1))
            m[:, :k, :k] = gm[:, :k, :k]
            m[:, k, k] = 0.0
            b = np.ones((len(quem), k + 1))
            b[:, :k] = gm[:, :k, k]
            repetida = ((d[:, :k, :k] == 0) & ~np.eye(k, dtype=bool)).any(axis=(1, 2))
            sol = np.empty((len(quem), k + 1))
            faz = np.flatnonzero(~repetida)
            try:
                if len(faz):
                    sol[faz] = np.linalg.solve(m[faz], b[faz][..., None])[..., 0]
            except np.linalg.LinAlgError:
                repetida = np.ones(len(quem), bool)
            for i in np.flatnonzero(repetida):
                sol[i] = np.linalg.lstsq(m[i], b[i], rcond=None)[0]
            w[quem, :k] = sol[:, :k]
        return w

    def conta(ids, cd, dist, sel, cnt):
        viz = np.where(np.arange(sel.shape[1])[None, :, None] < cnt[:, None, :],
                       cd[np.arange(len(ids))[:, None, None], sel], -1)                  # p × n × dias
        qp, qd = np.nonzero(cnt > 0)
        if not len(qp):
            return
        chave = np.column_stack([qp, viz[qp, :, qd]])
        unicas, inv = np.unique(chave, axis=0, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        wq = pesos(unicas, ids)[inv]
        nq = chave[:, 1:]
        usa = nq >= 0
        j = np.where(usa, nq, 0)
        yv = (wq * np.where(usa, y[j, qd[:, None]], 0.0)).sum(axis=1)
        xv = np.einsum('qn,qnp->qp', wq, np.where(usa[..., None], x[j, qd[:, None]], 0.0))
        out[ids[qp], qd] = yv + np.einsum('qp,qp->q', x0[ids[qp], qd] - xv, beta[qd])

    _por_lotes(est, plat, plon, nv, candidatas, lote, raio, conta)
    if not limitar:                                                     # anomalia, razão e normal: sem limite (LF-1)
        return out
    if variavel in KR.NAO_NEGATIVAS:
        out = np.where(out < 0, 0.0, out)
    elif variavel == UR:
        out = np.clip(out, 0.0, 100.0)
    return out


# ------------------------------------------------------------------------------------------------ ajuste pela altitude
def _ajuste_pela_altitude(est, plat, plon, palt, pix, variavel, cand, coef, regiao_pixel, dias, regras, candidatas, lote):
    """GR-1 (gradiente_d39): a vizinha é levada à altitude do pixel com o coeficiente do estrato do pixel."""
    if coef is None:
        raise ValueError(f'{variavel}: faltam os coeficientes da altitude (GR-1)')
    estrato = cand['estrato']
    if estrato != 'Brasil' and regiao_pixel is None:
        raise ValueError(f'{variavel}: falta regiao_pixel para o estrato {estrato}')
    if np.isnan(est.alt).any():
        raise ValueError(f'{variavel}: estação sem altitude no ajuste pela altitude')
    reg = None if estrato == 'Brasil' else np.asarray(regiao_pixel)[pix[:, 0], pix[:, 1]]
    beta = np.empty((len(plat), len(dias)))
    for t, d in enumerate(dias.tolist()):
        data = date.fromordinal(d)
        if estrato == 'Brasil':
            beta[:, t] = coef[GD.BRASIL]
            continue
        for r in np.unique(reg).tolist():
            beta[reg == r, t] = coef[GD.chave_do_estrato(estrato, r, data)]
    out = _interpola(est, plat, plon, palt, variavel, GD.método_do_autor(regras, variavel), regras, candidatas, lote, beta)
    return GD.limita(variavel, out)


# ------------------------------------------------------------------------------------------------ duas etapas
def _duas_etapas(est, plat, plon, palt, cand, regras, candidatas, lote):
    """PO-1 (duas_etapas_d39): a probabilidade é o ADW de 0 e 1; a quantidade, o ADW só das que passaram de 0,5 mm."""
    chuvoso = est.valido & (est.v > DE.CHUVOSO_ACIMA_MM)
    v, valido = est.v, est.valido
    try:
        est.v = np.where(chuvoso, 1.0, np.where(valido, 0.0, np.nan))
        prob = _interpola(est, plat, plon, palt, DE.P, DE.MÉTODO, regras, candidatas, lote)
        est.v, est.valido = v, chuvoso
        quanto = _interpola(est, plat, plon, palt, DE.P, DE.MÉTODO, regras, candidatas, lote)
    finally:
        est.v, est.valido = v, valido
    return DE.combina(prob, quanto, cand['limiar'])


# ------------------------------------------------------------------------------------------------ anomalia sobre a normal
def _parte_das_estacoes(est, quais, v):
    """As estações `quais` (máscara) do mês, com o quadro `v` (estação × coluna) no lugar dos valores."""
    out = copy.copy(est)
    out.nomes = [n for n, q in zip(est.nomes, quais) if q]
    out.lat, out.lon, out.alt = est.lat[quais], est.lon[quais], est.alt[quais]
    out.v = v[quais]
    out.valido = ~np.isnan(out.v)
    if out.nomes:
        out.arvore()
    return out


def variogramas_da_anomalia(series, cadastro, variavel, candidato, regras, covariaveis_estacao):
    """Os variogramas_da_grade sobre a anomalia (ou a razão) das estações da grade."""
    minhas = {}
    for (_r, st, var), s in series.items():
        if var == variavel:
            if st in minhas:
                raise ValueError(f'a estação {st} tem {var} em duas redes')
            minhas[st] = s
    ests = sorted(minhas, key=_oc1)
    normal = AN.normais_das_estacoes(ests, minhas, variavel, regras)
    desvio = {('anomalia', st, variavel): AN.anomalia_das_series(variavel, minhas[st], normal[i]) for i, st in enumerate(ests)}
    return variogramas_da_grade(desvio, cadastro, variavel, candidato, regras, covariaveis_estacao)


def normais_da_grade(series, cadastro, metodos, regras):
    """O que a anomalia precisa e não muda de mês a mês, calculado uma vez: {variável: {'estações', 'normal' (estação × 12),
    'brasil'}}, com todas as estações da grade. 'brasil' é o coeficiente do variograma da normal (VN-1), só na krigagem."""
    cad = {c['estação']: c for c in cadastro}
    out = {}
    for var, m in metodos.items():
        if m['método'] != 'anomalia':
            continue
        minhas = {}
        for (_r, st, v), s in series.items():
            if v == var:
                if st in minhas:
                    raise ValueError(f'a estação {st} tem {var} em duas redes')
                if st not in cad:
                    raise ValueError(f'estação sem cadastro: {st}')
                if cad[st].get('guardada'):
                    raise ValueError(f'a estação {st} é da rede guardada e não entra na grade')
                minhas[st] = s
        ests = sorted(minhas, key=_oc1)
        brasil = None
        if var != P and m['candidato']['interpolador'] == 'krigagem':
            brasil = GD.coeficientes_da_grade(series, cadastro, var, {'estrato': 'Brasil'}, regras)[GD.BRASIL]
        out[var] = {'estações': ests, 'normal': AN.normais_das_estacoes(ests, minhas, var, regras), 'brasil': brasil}
    return out


def _com_normal(tabela, cad, mes):
    """(as estações com normal no mês do calendário, com a normal como única coluna; {estação: normal})."""
    normal = tabela['normal'][:, mes - 1]
    quais = ~np.isnan(normal)
    e = _Estacoes.__new__(_Estacoes)
    e.nomes = [st for st, q in zip(tabela['estações'], quais) if q]
    e.lat = np.array([float(cad[st]['latitude']) for st in e.nomes])
    e.lon = np.array([float(cad[st]['longitude']) for st in e.nomes])
    e.alt = np.array([np.nan if cad[st].get('altitude') is None else float(cad[st]['altitude']) for st in e.nomes])
    e.v = normal[quais][:, None]
    e.valido = np.ones_like(e.v, bool)
    if e.nomes:
        e.arvore()
    return e, dict(zip(e.nomes, normal[quais].tolist()))


def _anomalia(est, tabela, cad, plat, plon, palt, pix, variavel, cand, variograma, cov_est, cov_pix, coef, regiao_pixel,
              dias, mes, regras, candidatas, lote):
    """(campo pixel × dia, quantos o LF-1 limitou, quantos são da referência) da normal do pixel com a anomalia do dia."""
    interpolador = cand['interpolador']
    if interpolador not in AN.INTERPOLADORES:
        raise ValueError(f'{variavel}: interpolador desconhecido: {interpolador!r}')
    metodo = GD.método_do_autor(regras, variavel)
    en, normal_de = _com_normal(tabela, cad, mes)                  # NG-1: todas as que têm normal no mês do calendário
    beta = np.zeros(len(plat))
    if variavel != P:
        if coef is None:
            raise ValueError(f'{variavel}: faltam os coeficientes da altitude (GR-1)')
        estrato = cand['estrato']
        if np.isnan(en.alt).any():
            raise ValueError(f'{variavel}: estação sem altitude na normal (GR-1)')
        if estrato == 'Brasil':
            beta[:] = coef[GD.BRASIL]
        else:
            if regiao_pixel is None:
                raise ValueError(f'{variavel}: falta regiao_pixel para o estrato {estrato}')
            reg = np.asarray(regiao_pixel)[pix[:, 0], pix[:, 1]]
            data = date.fromordinal(int(dias[0]))
            for r in np.unique(reg).tolist():
                beta[reg == r] = coef[GD.chave_do_estrato(estrato, r, data)]

    nada = np.full((len(plat), len(dias)), np.nan)
    kc = None
    if interpolador == 'krigagem':
        kc = cand['krigagem']
        if variograma is None:
            raise ValueError(f'{variavel}: falta o variograma do mês {mes} da anomalia')
    # a normal do pixel (NG-1; KN-1 e VN-1 na krigagem)
    if not en.nomes:
        pn = nada[:, :1]
    elif interpolador == 'autor':
        pn = _interpola(en, plat, plon, palt, variavel, metodo, regras, candidatas, lote,
                        None if variavel == P else beta[:, None])
    else:
        brasil = 0.0 if variavel == P else tabela['brasil']
        alt = np.zeros(len(en.nomes)) if variavel == P else en.alt
        vn = AN.variograma_da_normal(list(zip(en.lat.tolist(), en.lon.tolist())), en.v[:, 0] - brasil * alt, variavel,
                                     kc['modelo'], regras)
        pn = np.full((len(plat), 1), np.nan)
        todas = np.ones(len(en.nomes), bool)
        for b in np.unique(beta).tolist():                         # as vizinhas na altitude, com o coeficiente do pixel
            ids = np.flatnonzero(beta == b)
            e1 = _parte_das_estacoes(en, todas, en.v - b * alt[:, None])
            pn[ids] = _krigagem(e1, plat[ids], plon[ids], palt[ids], pix[ids], variavel, dict(kc, covariáveis=()), vn, None,
                                None, dias[:1], regras, candidatas, lote, limitar=False) + (b * palt[ids])[:, None]
    # a anomalia (ou a razão) do dia: só quem tem valor no mês e normal (AL-1)
    normal = np.array([normal_de.get(st, np.nan) for st in est.nomes])
    if variavel == P:
        with np.errstate(invalid='ignore', divide='ignore'):
            v = np.where((est.v > AN.CHUVOSO_ACIMA_MM) & (normal[:, None] > 0), est.v / normal[:, None], np.nan)
    else:
        v = est.v - normal[:, None]
    e2 = _parte_das_estacoes(est, ~np.isnan(normal), v)
    if not e2.nomes:
        desvio = nada
    elif interpolador == 'autor':
        desvio = _interpola(e2, plat, plon, palt, variavel, metodo, regras, candidatas, lote)
    else:
        desvio = _krigagem(e2, plat, plon, palt, pix, variavel, kc, variograma, cov_est, cov_pix, dias, regras, candidatas,
                           lote, limitar=False)
    if variavel == P:                                              # OA-1: a ocorrência, com todas as que têm valor
        ocorre = np.where(est.valido, np.where(est.v > AN.CHUVOSO_ACIMA_MM, 1.0, 0.0), np.nan)
        prob = _interpola(_parte_das_estacoes(est, np.ones(len(est.nomes), bool), ocorre), plat, plon, palt, variavel, metodo,
                          regras, candidatas, lote)
        out = DE.combina(prob, pn * desvio, cand['limiar'])
    else:
        out = pn + desvio
    falta = np.isnan(out)                                          # [24/12/2026] S-1: onde falta normal, anomalia ou razão, a referência
    da_ref = 0
    if falta.any():
        ids = np.flatnonzero(falta.any(axis=1))
        ref = _interpola(est, plat[ids], plon[ids], palt[ids], variavel, regras['interpolação']['método_da_referência'][variavel],
                         regras, candidatas, lote)
        out[ids] = np.where(falta[ids], ref, out[ids])
        da_ref = int((falta & ~np.isnan(out)).sum())
    return AN.limita(variavel, out) + (da_ref,)


# ------------------------------------------------------------------------------------------------ o mês
def _media_do_mes(v):
    """A média dos dias com valor, por pixel (NaN sem nenhum)."""
    n = np.isfinite(v).sum(axis=1)
    return np.where(n > 0, np.nansum(v, axis=1) / np.maximum(n, 1), np.nan)


def grade_do_mes(ano, mes, series, cadastro, metodos, altitude_pixel, mascara, regras, variogramas=None,
                 covariaveis_estacao=None, covariaveis_pixel=None, candidatas=CANDIDATAS, lote=4000, coeficientes=None,
                 regiao_pixel=None, normais=None, satelite=None, trocas=()):
    """As 8 bandas do mês `ano`-`mes` (ver o texto do módulo). [23/12/2026] `satelite` = {'método', 'candidato', 'variogramas'} da
    precipitação, quando ele passou (MS-1 e SH-1); `metodos` traz, então, o método sem satélite. [24/12/2026] `trocas`: [{'variável', 'nome', 'método',
    'candidato', 'máscara', 'variogramas', 'coeficientes', 'normais'}], os pixels em que o tratamento individual (§5) pôs outro método; as derivadas
    saem depois delas, e a média do mês do método nacional sai em 'antes', para medir o degrau na divisa."""
    rp = regras['pixel']
    forma = (int(rp['linhas']), int(rp['colunas']))
    altitude_pixel, mascara = np.asarray(altitude_pixel, float), np.asarray(mascara, bool)
    for nome, x in (('altitude_pixel', altitude_pixel), ('mascara', mascara)):
        if x.shape != forma:
            raise ValueError(f'{nome}: forma {x.shape}, esperada {forma}')
    for var in CURTOS:
        if var not in metodos:
            raise ValueError(f'falta o método da {var}')
        if metodos[var]['método'] not in METODOS:
            raise ValueError(f'{var}: método {metodos[var]["método"]!r} sem código na grade')
    d0 = date(ano, mes, 1).toordinal()
    nd = date(ano + mes // 12, mes % 12 + 1, 1).toordinal() - d0
    dias = np.arange(d0, d0 + nd)
    cad = {c['estação']: c for c in cadastro}
    pix = np.argwhere(mascara)
    plat, plon = centros(pix, regras)
    palt = altitude_pixel[pix[:, 0], pix[:, 1]]

    campo, contagens, estacoes = {}, {}, {}
    limitados, da_referencia = {}, {}
    if normais is None:                                     # quem roda vários meses passa o normais_da_grade já pronto
        normais = normais_da_grade(series, cadastro, {v: metodos[v] for v in CURTOS}, regras)

    def campo_de(var, m, vgs, coef, normal, onde):
        """(valores pixel × dia, limitados, da referência, estações) do método `m` nos pixels da posição `onde`."""
        met, cand, est = m['método'], m.get('candidato'), _Estacoes(series, cad, var, dias)
        la, lo, al, px = plat[onde], plon[onde], palt[onde], pix[onde]
        if met == 'krigagem' and (vgs or {}).get(mes) is None:
            raise ValueError(f'{var}: falta o variograma do mês {mes}')
        if not est.nomes:
            return np.full((len(px), nd), np.nan), None, None, 0
        est.arvore()
        lim = ref = None
        if met == 'gradiente':
            v = _ajuste_pela_altitude(est, la, lo, al, px, var, cand, coef, regiao_pixel, dias, regras, candidatas, lote)
        elif met == 'duas etapas':
            if var != DE.P:
                raise ValueError(f'{var}: as duas etapas são só da precipitação (PO-1)')
            v = _duas_etapas(est, la, lo, al, cand, regras, candidatas, lote)
        elif met == 'anomalia':
            v, lim, ref = _anomalia(est, normal, cad, la, lo, al, px, var, cand, (vgs or {}).get(mes) if cand['interpolador'] == 'krigagem' else None,
                                    (covariaveis_estacao or {}).get(var), (covariaveis_pixel or {}).get(var), coef, regiao_pixel, dias, mes, regras,
                                    candidatas, lote)
        elif met == 'krigagem':
            v = _krigagem(est, la, lo, al, px, var, cand, vgs[mes], (covariaveis_estacao or {}).get(var), (covariaveis_pixel or {}).get(var), dias,
                          regras, candidatas, lote)
        else:
            v = _interpola(est, la, lo, al, var, met, regras, candidatas, lote)
        return v, lim, ref, len(est.nomes)

    todos = np.ones(len(pix), bool)
    for var, curto in CURTOS.items():
        campo[curto], lim, ref, estacoes[curto] = campo_de(var, metodos[var], (variogramas or {}).get(var), (coeficientes or {}).get(var), normais.get(var), todos)
        if lim is not None:
            limitados[curto], da_referencia[curto] = lim, ref

    com_satelite = None
    if satelite is not None:                                # PS-1: onde o satélite não prevê, vale o método sem satélite
        if satelite['método'] != 'krigagem':
            raise ValueError(f'satélite: método {satelite["método"]!r}, esperada a krigagem com o CHIRPS (IN-8)')
        campo_sat = np.full((len(pix), nd), np.nan)
        depois = dias >= INICIO_DO_SATELITE
        est = _Estacoes(series, cad, P, dias)
        if depois.any() and est.nomes:
            vg = (satelite['variogramas'] or {}).get(mes)
            if vg is None:
                raise ValueError(f'satélite: falta o variograma do mês {mes}')
            est.arvore()
            campo_sat = _krigagem(est, plat, plon, palt, pix, P, satelite['candidato'], vg, (covariaveis_estacao or {}).get(P),
                                  (covariaveis_pixel or {}).get(P), dias, regras, candidatas, lote)
            campo_sat[:, ~depois] = np.nan
        ha = ~np.isnan(campo_sat)
        campo['pr'] = np.where(ha, campo_sat, campo['pr'])
        com_satelite = {'pixel_dia_com': int(ha.sum()), 'pixel_dia_sem': int((~ha).sum())}

    antes, feito, individual = {}, {}, {}                    # [24/12/2026] o tratamento individual, depois do satélite e antes das derivadas
    for x in trocas:
        var, curto = x['variável'], CURTOS[x['variável']]
        if x['método'] not in METODOS:
            raise ValueError(f'{var}: método {x["método"]!r} sem código na grade')
        onde = np.asarray(x['máscara'], bool)[pix[:, 0], pix[:, 1]]
        if (feito.setdefault(curto, np.zeros(len(pix), bool)) & onde).any():
            raise ValueError(f'{var}: duas trocas de método no mesmo pixel')
        feito[curto] |= onde
        if curto not in antes:
            antes[curto] = _media_do_mes(campo[curto])
        campo[curto][onde], lim, ref, _n = campo_de(var, x, x.get('variogramas'), x.get('coeficientes'), x.get('normais'), onde)
        individual[f'{curto} · {x["nome"]}'] = {'pixels': int(onde.sum()), **({} if lim is None else {'limitados': lim, 'da_referência': ref})}
    final = {k: _media_do_mes(campo[k]) for k in antes}      # o degrau (D26) mede a troca de método, não a troca abaixo

    with np.errstate(invalid='ignore'):                      # [24/12/2026] mínima maior que a máxima: as duas trocam de lugar
        invertida = campo['tasmin'] > campo['tasmax']
    campo['tasmax'], campo['tasmin'] = (np.where(invertida, campo[b], campo[a]) for a, b in (('tasmax', 'tasmin'), ('tasmin', 'tasmax')))

    jano = [date.fromordinal(int(d)).timetuple().tm_yday for d in dias]
    # [25/12/2026] radiação solar entre 3% do topo da atmosfera e o céu claro, antes das derivadas
    topo = np.stack([ra(plat, j) for j in jano], axis=1)                                # pixel × dia
    claro = np.stack([rso(plat, palt, j) for j in jano], axis=1)                        # NaN no pixel sem altitude
    piso = np.ceil(3.0 * topo) / 100                                                    # 3% de Ra no passo de 0,01 da banda
    rs = campo['rsds']
    with np.errstate(invalid='ignore'):
        cortada, subida = rs > claro, rs < 0.03 * topo
        campo['rsds'] = np.where(cortada, claro, np.where(rs < piso, piso, rs))
    vpd = np.full((len(pix), nd), np.nan)
    eto = np.full((len(pix), nd), np.nan)
    for t, j in enumerate(jano):
        vpd[:, t], eto[:, t] = derivadas(campo['tasmax'][:, t], campo['tasmin'][:, t], campo['hurs'][:, t], campo['u2'][:, t],
                                         campo['rsds'][:, t], plat, palt, j)
    with np.errstate(invalid='ignore'):
        negativa = eto < 0
        contagens['mínima_maior_que_a_máxima_trocadas'] = int(invertida.sum())
        contagens['radiação_cortada_no_céu_claro'] = int(cortada.sum())
        contagens['radiação_subida_a_3_porcento'] = int(subida.sum())
        contagens['umidade_fora_de_0_a_100'] = int(((campo['hurs'] < -1e-9) | (campo['hurs'] > 100 + 1e-9)).sum())     # folga da conta em float
        contagens['eto_negativa_levada_a_zero'] = int(negativa.sum())
    if regiao_pixel is not None:
        reg = np.asarray(regiao_pixel, object)[pix[:, 0], pix[:, 1]].astype(str)
        contagens['radiação_por_região'] = {r: {'cortada_no_céu_claro': int(cortada[reg == r].sum()),
                                                'subida_a_3_porcento': int(subida[reg == r].sum())} for r in sorted(set(reg.tolist()))}
    if com_satelite is not None:
        contagens['satélite'] = com_satelite
    if limitados:
        contagens['anomalia_limitados'] = limitados
        contagens['anomalia_da_referência'] = da_referencia                    # S-1
    if individual:
        contagens['tratamento_individual'] = individual
    campo['vpd'], campo['eto'] = vpd, np.where(negativa, 0.0, eto)
    contagens['pixel_dia_sem_valor'] = {k: int(np.isnan(v).sum()) for k, v in campo.items()}

    medias = {}
    for k, v in antes.items():
        for nome, m in (('antes', v), ('final', final[k])):
            medias[f'média_{nome}_{k}'] = np.full(forma, np.nan, np.float32)
            medias[f'média_{nome}_{k}'][pix[:, 0], pix[:, 1]] = m
    bandas = {}
    for k, v in campo.items():
        b = np.full((nd,) + forma, np.nan, np.float32)
        b[:, pix[:, 0], pix[:, 1]] = v.T
        bandas[k] = b
    return {'ano': ano, 'mês': mes, 'dias': dias.astype(np.int32), 'bandas': bandas, 'contagens': contagens,
            'métodos': {v: metodos[v] for v in CURTOS}, 'estações': estacoes, 'médias': medias,
            'trocas': [{k: x[k] for k in ('variável', 'nome', 'método', 'candidato')} for x in trocas],
            'satélite': None if satelite is None else {k: satelite[k] for k in ('método', 'candidato')}}


def salvar_mes(saida, pasta):
    """Grava grade_d39_AAAA_MM.npz (as 8 bandas, os dias e os metadados em JSON); devolve (caminho, SHA-256). Não regrava."""
    caminho = os.path.join(pasta, f"grade_d39_{saida['ano']:04d}_{saida['mês']:02d}.npz")
    if os.path.exists(caminho):
        raise ValueError(f'{caminho} já existe: não regravo')
    meta = {k: saida[k] for k in ('ano', 'mês', 'contagens', 'métodos', 'estações', 'satélite')}
    if saida['trocas']:                                      # sem troca, o arquivo é o mesmo de antes
        meta['trocas'] = saida['trocas']
    parcial = caminho + '.parcial'
    with open(parcial, 'wb') as f:
        np.savez_compressed(f, dias=saida['dias'], metadados=json.dumps(meta, ensure_ascii=False, sort_keys=True),
                            **saida['bandas'], **saida['médias'])
    os.replace(parcial, caminho)
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for pedaco in iter(lambda: f.read(1 << 20), b''):
            h.update(pedaco)
    return caminho, h.hexdigest()
