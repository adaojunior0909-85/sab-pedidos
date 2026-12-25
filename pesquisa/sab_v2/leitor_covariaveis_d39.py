"""Leitor das covariáveis da fase 1 do D39: ERA5-Land e CHIRPS nas estações (Earth Engine, só leitura) e as listas mensais de
estações do CHIRPS (VZ-1).

[23/12/2026] Autorização do responsável de 23/12/2026 19:02 UTC. Escrito depois do teste
pesquisa/sab_v2/teste_leitor_covariaveis_d39.py (rodado antes contra o módulo vazio). Nunca rodou no Earth Engine.

Regras: JD-1 (janela do dia; CHIRPS do dia D−1, de 02/01/1981 à última imagem) e LP-1 (bilinear na coordenada da estação,
ERA5-Land bruto, contas e posição dos pontos conferida), pelas funções do pontos_d39; PS-1; LG-1 (união global + extra, pelo
satelite_d39.unir_listas). A soma das 24 horas é feita no Earth Engine e a hora que falta deixa o dia sem ERA5-Land.

Leituras declaradas (⚠, para a revisão; nenhuma muda número de regra):
  ⚠ lida uma área: a caixa das estações com FOLGA_GRAUS de cada lado; enquanto puder haver, fora dela, um ponto com valor
    mais próximo que o achado (LP-1, sem distância máxima), a folga dobra e o dia é lido de novo;
  ⚠ imagem sem valor em ponto nenhum da área conta como dia sem o produto (e a área não cresce);
  ⚠ a posição dos pontos é conferida na primeira imagem lida de cada coleção;
  ⚠ listas: colunas pelo cabeçalho, como a célula que as baixou (lat/latitude/y; lon/long/longitude/x); longitude acima de
    180 volta para −180 a 180; lista legível com alguma linha sem coordenada não está fixada (ValueError);
  ⚠ [25/12/2026] o computePixels recusa pedido acima de 50.331.648 bytes (rodada 51803397529): a área é pedida em faixas de linhas de até
    LIMITE_BYTES (9 bytes por ponto e banda: a conta do erro), emendadas na ordem. A área e os valores não mudam;
  ⚠ um ano por parte guardada; a chave leva o código, o pedido (estações e dias), a data do CHIRPS e o raio; ano com dia sem
    produto é lido de novo.
Só numpy, a biblioteca padrão e os módulos do D39. O `ee` vem de quem chama; nada é gravado no Earth Engine.
"""
import csv
import hashlib
import os
import re
from datetime import date, timedelta

import numpy as np

import compacto_d39 as CP
import pontos_d39 as PT
import satelite_d39 as SAT

P = PT.P
ERA5_DIARIO = 'ECMWF/ERA5_LAND/DAILY_AGGR'
ERA5_HORARIO = 'ECMWF/ERA5_LAND/HOURLY'
CHIRPS = 'UCSB-CHG/CHIRPS/DAILY'
BANDA_HORARIA = 'total_precipitation_hourly'
BANDAS = {'t2m_max': 'temperature_2m_max', 't2m_min': 'temperature_2m_min', 't2m': 'temperature_2m',
          'td2m': 'dewpoint_temperature_2m', 'rs': 'surface_solar_radiation_downwards_sum',
          'u10': 'u_component_of_wind_10m', 'v10': 'v_component_of_wind_10m'}
DA_VARIÁVEL = {PT.TX: ('t2m_max',), PT.TN: ('t2m_min',), PT.UR: ('t2m', 'td2m'), PT.VT: ('u10', 'v10'), PT.RS: ('rs',)}
SEM_VALOR = -9999.0
FOLGA_GRAUS = 1.0                                            # só o tamanho inicial da área lida; ela cresce se preciso
LIMITE_BYTES = 32 * 1024 * 1024                              # [25/12/2026] teto de cada pedido (o do Earth Engine é 50.331.648)
BYTES_POR_PONTO = 9                                          # por banda: 8 do valor e 1 da máscara
NOME_DE_LISTA = re.compile(r'^(global|extra)\.stationsUsed\.(\d{4})\.(\d{2})\.csv$')


# ------------------------------------------------------------------------------------------------ listas do CHIRPS
def _le_lista(caminho):
    """[{'latitude', 'longitude'}], ou None se não dá para ler."""
    with open(caminho, encoding='utf-8-sig', errors='replace', newline='') as f:
        linhas = [x for x in csv.reader(f) if any(c.strip() for c in x)]
    if len(linhas) < 2:
        return None
    cab = [c.strip().lower() for c in linhas[0]]
    la = [i for i, c in enumerate(cab) if c in ('lat', 'latitude', 'y')]
    lo = [i for i, c in enumerate(cab) if c in ('lon', 'long', 'longitude', 'x')]
    if len(la) != 1 or len(lo) != 1:
        return None
    out, ruins = [], 0
    for x in linhas[1:]:
        try:
            a, b = float(x[la[0]]), float(x[lo[0]])
            if not (-90 <= a <= 90 and -360 <= b <= 360):
                raise ValueError
        except (ValueError, IndexError):
            ruins += 1
            continue
        out.append({'latitude': a, 'longitude': b - 360.0 if b > 180 else b})
    if not out:
        return None
    if ruins:
        raise ValueError(f'não fixado: a lista {os.path.basename(caminho)} tem {ruins} linha(s) sem coordenada')
    return out


def listas_do_chirps(pasta):
    """({'AAAA-MM': lista ou None}, {'arquivos', 'ilegíveis'}) das listas global e extra da pasta."""
    por_tipo, arquivos, ilegiveis = {'global': {}, 'extra': {}}, 0, []
    for nome in sorted(os.listdir(pasta)):
        m = NOME_DE_LISTA.match(nome)
        if not m:
            continue
        arquivos += 1
        lista = _le_lista(os.path.join(pasta, nome))
        if lista is None:
            ilegiveis.append(nome)
        por_tipo[m[1]][f'{m[2]}-{m[3]}'] = lista
    if not arquivos:
        raise ValueError(f'nenhuma lista do CHIRPS em {pasta}')
    globais = dict({mes: None for mes in por_tipo['extra']}, **por_tipo['global'])
    return SAT.unir_listas(globais, por_tipo['extra']), {'arquivos': arquivos, 'ilegíveis': ilegiveis}


# ------------------------------------------------------------------------------------------------ Earth Engine
class FonteEE:
    """As grades do dia, lidas pelo computePixels numa área. Só leitura."""

    def __init__(self, ee):
        self.ee, self.grades, self.conferidas = ee, {}, set()
        self.folga, self.pontos = FOLGA_GRAUS, None

    def cresce(self):
        """Dobra a folga da área (e ela fica assim para os dias seguintes)."""
        self.folga *= 2
        self.area(*self.pontos)

    def borda_km(self, produto, lat, lon, raio):
        """Para cada ponto, uma distância abaixo da qual não há ponto do produto fora da área lida."""
        g = self.grades[produto]
        p = g['passo']
        norte = np.radians(g['lat0'] + p - lat)
        sul = np.radians(lat - (g['lat0'] - g['linhas'] * p))
        oeste = np.radians(np.minimum(lon - (g['lon0'] - p), 90.0))
        leste = np.radians(np.minimum(g['lon0'] + g['colunas'] * p - lon, 90.0))
        lados = np.arcsin(np.cos(np.radians(lat)) * np.sin(np.minimum(oeste, leste)))
        return raio * np.minimum(np.minimum(norte, sul), lados)

    def area(self, lat, lon):
        """Fixa a área lida de cada produto: a caixa dos pontos com a folga, alinhada aos pontos do produto."""
        self.pontos = (list(lat), list(lon))
        for produto, (passo, onde) in PT.POSIÇÃO.items():
            meio = 0.0 if onde == 'centro' else passo / 2
            def alinha(v, f):                                                              # noqa: E306
                return f((v - meio) / passo) * passo + meio
            lat0 = alinha(max(lat) + self.folga, np.ceil)
            lon0 = alinha(min(lon) - self.folga, np.floor)
            nl = int(np.ceil((lat0 - (min(lat) - self.folga)) / passo)) + 1
            nc = int(np.ceil((max(lon) + self.folga - lon0) / passo)) + 1
            self.grades[produto] = {'lat0': float(lat0), 'lon0': float(lon0), 'passo': passo, 'linhas': nl, 'colunas': nc}

    def _confere(self, colecao, imagens, produto):
        if colecao not in self.conferidas:
            PT.confere_posicao(imagens.first().projection().getInfo()['transform'], produto)
            self.conferidas.add(colecao)

    def _pixels(self, imagem, bandas, produto):
        g = self.grades[produto]
        p = g['passo']
        expressao = imagem.unmask(SEM_VALOR)
        faixa = max(1, LIMITE_BYTES // (g['colunas'] * len(bandas) * BYTES_POR_PONTO))         # linhas por pedido
        partes = {b: [] for b in bandas}
        for i in range(0, g['linhas'], faixa):
            a = self.ee.data.computePixels({
                'expression': expressao, 'fileFormat': 'NUMPY_NDARRAY',
                'grid': {'dimensions': {'width': g['colunas'], 'height': min(faixa, g['linhas'] - i)},
                         'affineTransform': {'scaleX': p, 'shearX': 0, 'translateX': g['lon0'] - p / 2,
                                             'shearY': 0, 'scaleY': -p, 'translateY': g['lat0'] + p / 2 - i * p},
                         'crsCode': 'EPSG:4326'}})
            for b in bandas:
                partes[b].append(np.asarray(a[b], float))
        out = {}
        for b in bandas:
            v = np.concatenate(partes[b])
            out[b] = np.where(v == SEM_VALOR, np.nan, v)
        return out

    def _do_dia(self, colecao, dia):
        return self.ee.ImageCollection(colecao).filterDate(dia.isoformat(), (dia + timedelta(days=1)).isoformat())

    def era5_diario(self, dia, chaves):
        """{chave: grade} das bandas pedidas do dia (0 a 24 UTC), ou None sem a imagem."""
        col = self._do_dia(ERA5_DIARIO, dia).select([BANDAS[k] for k in chaves])
        if col.size().getInfo() != 1:
            return None
        self._confere(ERA5_DIARIO, col, 'ERA5-Land')
        a = self._pixels(col.first(), [BANDAS[k] for k in chaves], 'ERA5-Land')
        return {k: a[BANDAS[k]] for k in chaves}

    def era5_precipitacao(self, dia):
        """A soma das 24 horas da janela (m), ou None se falta alguma (JD-1)."""
        horas = PT.horas_da_janela(dia)
        col = self.ee.ImageCollection(ERA5_HORARIO).filterDate(
            horas[0].isoformat(), (horas[-1] + timedelta(hours=1)).isoformat()).select(BANDA_HORARIA)
        if col.size().getInfo() != 24:
            return None
        self._confere(ERA5_HORARIO, col, 'ERA5-Land')
        soma = col.sum().updateMask(col.count().eq(24))                  # ponto com alguma hora sem valor fica sem dado
        return self._pixels(soma, [BANDA_HORARIA], 'ERA5-Land')[BANDA_HORARIA]

    def chirps(self, dia):
        col = self._do_dia(CHIRPS, dia).select('precipitation')
        if col.size().getInfo() != 1:
            return None
        self._confere(CHIRPS, col, 'CHIRPS')
        return self._pixels(col.first(), ['precipitation'], 'CHIRPS')['precipitation']


# ------------------------------------------------------------------------------------------------ nas estações
def sha_do_codigo():
    """SHA-256 dos módulos que fazem a conta (entra na chave do que fica guardado)."""
    h = hashlib.sha256()
    for m in (__file__, PT.__file__, CP.__file__):
        with open(m, 'rb') as f:
            h.update(f.read())
    return h.hexdigest()


def _no_ponto(fonte, produto, ler_campo, calcular, la, lo, raio):
    """(valores, distâncias) nos pontos, ou None sem o produto no dia (sem imagem, ou imagem sem valor em ponto nenhum).
    LP-1 não tem distância máxima: enquanto o ponto com valor mais próximo achado puder não ser o mais próximo de todos, a
    área cresce e o dia é lido de novo."""
    while True:
        campo = ler_campo()
        if campo is None:
            return None
        campos = campo.values() if isinstance(campo, dict) else [campo]
        if any(np.isnan(c).all() for c in campos):
            return None
        v, dist = calcular(campo, fonte.grades[produto])
        if not (dist > fonte.borda_km(produto, la, lo, raio)).any():        # [23/12/2026] cada ponto com a sua borda
            return v, dist
        fonte.cresce()


def _ano(lista, lat, lon, fonte, ultima, raio):
    """Os valores de um ano: lista = {variável: {estação: dias}}. Devolve (valores, distâncias, {(produto, variável):
    dias sem o produto})."""
    valores, distancias, sem = {}, {}, {}
    quem = {}
    for var, por_est in lista.items():
        for st, dias in por_est.items():
            for k, d in enumerate(dias.tolist()):
                quem.setdefault(d, {}).setdefault(var, []).append((st, k))
        valores[(var, 'ERA5-Land')] = {st: np.full(len(d), np.nan) for st, d in por_est.items()}
        if var == P and ultima is not None:
            valores[(var, 'CHIRPS')] = {st: np.full(len(d), np.nan) for st, d in por_est.items()}

    def guarda(var, produto, v, dist, pedidos):
        for n, (st, k) in enumerate(pedidos):
            valores[(var, produto)][st][k] = v[n]
            if dist[n] > 0:
                chave = (produto, var, st)
                distancias[chave] = max(float(dist[n]), distancias.get(chave, 0.0))

    def falta(produto, var, dia):
        sem.setdefault((produto, var), set()).add(dia.toordinal())

    def pontos(pedidos):
        return np.array([lat[s] for s, _k in pedidos]), np.array([lon[s] for s, _k in pedidos])

    for d in sorted(quem):
        dia, hoje = date.fromordinal(d), quem[d]
        outras = [var for var in hoje if var != P]
        lidos = {}

        def diario():
            if fonte.folga not in lidos:                              # uma leitura por dia e por tamanho de área
                lidos[fonte.folga] = fonte.era5_diario(dia, [c for v in outras for c in DA_VARIÁVEL[v]])
            return lidos[fonte.folga]

        for var in outras:
            la, lo = pontos(hoje[var])

            def ler_campo(var=var):
                brutos = diario()
                return None if brutos is None else {c: brutos[c] for c in DA_VARIÁVEL[var]}

            def calcular(campo, grade, var=var, la=la, lo=lo):
                v, dist = PT.era5_no_ponto(campo, grade, la, lo, raio)
                return v[var], dist[var]
            achado = _no_ponto(fonte, 'ERA5-Land', ler_campo, calcular, la, lo, raio)
            if achado is None:
                falta('ERA5-Land', var, dia)
            else:
                guarda(var, 'ERA5-Land', *achado, hoje[var])
        if P in hoje:
            la, lo = pontos(hoje[P])

            def chuva(campo, grade, la=la, lo=lo):
                v, dist = PT.era5_no_ponto({'pr': campo}, grade, la, lo, raio)
                return v[P], dist[P]
            achado = _no_ponto(fonte, 'ERA5-Land', lambda: fonte.era5_precipitacao(dia), chuva, la, lo, raio)
            if achado is None:
                falta('ERA5-Land', P, dia)
            else:
                guarda(P, 'ERA5-Land', *achado, hoje[P])
            do_chirps = None if ultima is None else PT.dia_do_chirps(dia, ultima)
            if do_chirps is not None:
                achado = _no_ponto(fonte, 'CHIRPS', lambda: fonte.chirps(do_chirps),
                                   lambda c, g, la=la, lo=lo: PT.bilinear(c, g, la, lo, raio), la, lo, raio)
                if achado is None:
                    falta('CHIRPS', P, dia)
                else:
                    guarda(P, 'CHIRPS', *achado, hoje[P])
    return valores, distancias, {k: len(v) for k, v in sem.items()}


def ler(estacoes, pedidos, fonte, ultima_imagem, raio, guardar=None):
    """({variável: {'ERA5-Land': {estação: Serie}, e na precipitação 'CHIRPS'}}, relatório).
    estacoes: [(estação, latitude, longitude)]; pedidos: {variável: {estação: dias (ordinais)}}; ultima_imagem: a data da
    última imagem do CHIRPS (PS-1), ou None (CHIRPS não é lido); guardar: a `parte` do programa (nome, chave, fazer,
    refazer), que grava cada ano com o SHA-256 no manifesto e o lê de novo se tiver dia sem produto."""
    lat = {st: float(a) for st, a, _b in estacoes}
    lon = {st: float(b) for st, _a, b in estacoes}
    for var, por_est in pedidos.items():
        if var != P and var not in DA_VARIÁVEL:
            raise ValueError(f'variável sem covariável do ERA5-Land: {var}')
        if set(por_est) - set(lat):
            raise ValueError(f'estações sem coordenada: {sorted(set(por_est) - set(lat))[:5]}')
    fonte.area(list(lat.values()), list(lon.values()))
    pedidos = {v: {st: np.unique(np.asarray(d, np.int32)) for st, d in sorted(p.items())} for v, p in sorted(pedidos.items())}
    anos = {}
    for var, por_est in pedidos.items():
        for st, dias in por_est.items():
            if not len(dias):
                continue
            a = np.array([date.fromordinal(d).year for d in dias.tolist()])
            for ano in np.unique(a).tolist():
                anos.setdefault(ano, {}).setdefault(var, {})[st] = dias[a == ano]
    partes, distancias, sem = {}, {}, {}
    codigo = None if guardar is None else sha_do_codigo()
    for ano in sorted(anos):
        def fazer(ano=ano):
            return _ano(anos[ano], lat, lon, fonte, ultima_imagem, raio)
        if guardar is None:
            feito = fazer()
        else:
            h = hashlib.sha256()
            h.update(repr((codigo, sorted(lat.items()), sorted(lon.items()), str(ultima_imagem), raio)).encode())
            for var, por_est in anos[ano].items():
                for st, d in por_est.items():
                    h.update(f'{var}\0{st}\0'.encode() + d.tobytes())
            feito = guardar(f'covariáveis {ano}', h.hexdigest(), fazer, lambda saida: bool(saida[2]))
        valores, dist, s = feito
        for chave, por_est in valores.items():
            for st, v in por_est.items():
                partes.setdefault(chave, {}).setdefault(st, []).append((anos[ano][chave[0]][st], v))
        for k, v in dist.items():
            distancias[k] = max(v, distancias.get(k, 0.0))
        for k, v in s.items():
            sem[k] = sem.get(k, 0) + v
    out = {var: {} for var in pedidos}
    for (var, produto), por_est in partes.items():
        series = out[var].setdefault(produto, {})
        for st, pedacos in por_est.items():
            d = np.concatenate([x for x, _v in pedacos])
            v = np.concatenate([x for _d, x in pedacos])
            series[st] = CP.Serie(d.astype(np.int32), v, np.zeros(len(d), np.int16), np.zeros(len(d), np.int16))
    return out, {'mais_próximo': distancias, 'dias_sem_produto': sem}


def ler_pixels(dias, pedidos, lat, lon, fonte, ultima_imagem, raio):
    """[23/12/2026, item (7) da fila] As covariáveis nos centros dos pixels (LP-1: "vale igual na estação e no ponto da grade"), para os
    dias pedidos: ({variável: {nome: (dias × pontos)}}, relatório). pedidos: {variável: {'ERA5-Land' e, na precipitação, 'CHIRPS'}}.
    As mesmas contas do ler(); a distância do relatório é a maior por produto e variável. Dia sem o produto fica NaN e é contado."""
    lat, lon = np.asarray(lat, float), np.asarray(lon, float)
    for var, nomes in pedidos.items():
        ruins = sorted(set(nomes) - ({'ERA5-Land', 'CHIRPS'} if var == P else {'ERA5-Land'} if var in DA_VARIÁVEL else set()))
        if ruins:
            raise ValueError(f'{var}: covariável sem leitura nos pixels: {ruins}')
        if 'CHIRPS' in nomes and ultima_imagem is None:
            raise ValueError('CHIRPS sem a data da última imagem (PS-1)')
    out = {var: {n: np.full((len(dias), len(lat)), np.nan) for n in sorted(nomes)} for var, nomes in pedidos.items() if nomes}
    if not out:
        return {}, {'mais_próximo': {}, 'dias_sem_produto': {}}
    fonte.area(lat, lon)
    distancias, sem = {}, {}
    outras = [v for v in sorted(out) if v != P]

    def guarda(t, var, produto, achado):
        chave = (produto, var)
        if achado is None:
            sem[chave] = sem.get(chave, 0) + 1
            return
        v, dist = achado
        out[var][produto][t] = v
        if dist.max() > 0:
            distancias[chave] = max(float(dist.max()), distancias.get(chave, 0.0))

    for t, dia in enumerate(dias):
        lidos = {}

        def diario():
            if fonte.folga not in lidos:                              # uma leitura por dia e por tamanho de área
                lidos[fonte.folga] = fonte.era5_diario(dia, [c for v in outras for c in DA_VARIÁVEL[v]])
            return lidos[fonte.folga]

        for var in outras:
            def ler_campo(var=var):
                brutos = diario()
                return None if brutos is None else {c: brutos[c] for c in DA_VARIÁVEL[var]}

            def calcular(campo, grade, var=var):
                v, dist = PT.era5_no_ponto(campo, grade, lat, lon, raio)
                return v[var], dist[var]
            guarda(t, var, 'ERA5-Land', _no_ponto(fonte, 'ERA5-Land', ler_campo, calcular, lat, lon, raio))
        if 'ERA5-Land' in out.get(P, {}):
            def da_precipitacao(campo, grade):
                v, dist = PT.era5_no_ponto({'pr': campo}, grade, lat, lon, raio)
                return v[P], dist[P]
            guarda(t, P, 'ERA5-Land', _no_ponto(fonte, 'ERA5-Land', lambda: fonte.era5_precipitacao(dia), da_precipitacao, lat, lon,
                                                raio))
        if 'CHIRPS' in out.get(P, {}):
            do_chirps = PT.dia_do_chirps(dia, ultima_imagem)
            if do_chirps is not None:
                guarda(t, P, 'CHIRPS', _no_ponto(fonte, 'CHIRPS', lambda: fonte.chirps(do_chirps),
                                                 lambda c, g: PT.bilinear(c, g, lat, lon, raio), lat, lon, raio))
    return out, {'mais_próximo': distancias, 'dias_sem_produto': sem}
