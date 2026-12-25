"""Teste do leitor das covariáveis (leitor_covariaveis_d39.py), escrito ANTES do código (regra 5). Listas, estações e um Earth
Engine inventados; nada é lido do Earth Engine nem de dados reais.
Rodar: python3 -B pesquisa/sab_v2/teste_leitor_covariaveis_d39.py"""
import math
import os
import shutil
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leitor_covariaveis_d39 as L    # noqa: E402
import pontos_d39 as PT               # noqa: E402

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
RAIO = 6371.0
OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:400])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    except Exception as e:  # noqa: BLE001
        confere(nome, False, repr(e))
        return
    confere(nome, False, 'sem erro')


def t_listas():
    pasta = tempfile.mkdtemp()
    try:
        def grava(nome, texto):
            with open(os.path.join(pasta, nome), 'w', encoding='utf-8') as f:
                f.write(texto)
        grava('global.stationsUsed.1981.01.csv', 'latitude,longitude,nome\n-10.5,-50.25,a\n-11,-51,b\n')
        grava('extra.stationsUsed.1981.01.csv', 'lon,lat\n-52,-12\n')
        grava('global.stationsUsed.1981.02.csv', 'lat,lon\n-10,310\n')
        grava('extra.stationsUsed.1981.03.csv', 'lat,lon\n-12,-52\n')            # mês sem a global
        grava('global.stationsUsed.1981.04.csv', 'coluna1,coluna2\n1,2\n')       # global ilegível
        grava('global.stationsUsed.1981.05.csv', 'lat,lon\n-10,-50\n')
        grava('extra.stationsUsed.1981.05.csv', 'x1\n')                          # extra ilegível: fica só a global
        grava('outro.csv', 'a\n')
        listas, rel = L.listas_do_chirps(pasta)
        xy = lambda m: [(p['latitude'], p['longitude']) for p in listas[m]]     # noqa: E731
        confere('união global + extra', xy('1981-01') == [(-10.5, -50.25), (-11.0, -51.0), (-12.0, -52.0)], listas)
        confere('longitude de 0 a 360 volta para −180 a 180', xy('1981-02') == [(-10.0, -50.0)], listas)
        confere('mês sem global legível: sem lista', listas['1981-03'] is None and listas['1981-04'] is None, listas)
        confere('extra ilegível: só a global', xy('1981-05') == [(-10.0, -50.0)])
        confere('os ilegíveis são relatados', rel['ilegíveis'] == ['extra.stationsUsed.1981.05.csv',
                                                                   'global.stationsUsed.1981.04.csv'], rel)
        grava('global.stationsUsed.1981.06.csv', 'lat,lon\n-10,-50\nruim,-3\n')
        erro('linha sem coordenada numa lista legível: para (não fixado)', lambda: L.listas_do_chirps(pasta), 'não fixado')
    finally:
        shutil.rmtree(pasta)
    erro('pasta sem nenhuma lista', lambda: L.listas_do_chirps(tempfile.mkdtemp()), 'nenhuma lista')


# ------------------------------------------------------------------------------------------------ Earth Engine de mentira
def campo(banda, dia_ord, hora, lat, lon):
    """O valor inventado de cada banda em cada ponto."""
    base = lat * 0.1 + lon * 0.01 + (dia_ord % 7)
    return {'temperature_2m_max': 300 + base, 'temperature_2m_min': 290 + base, 'temperature_2m': 295 + base,
            'dewpoint_temperature_2m': 290 + base, 'surface_solar_radiation_downwards_sum': 1e7 + base * 1e5,
            'u_component_of_wind_10m': 3 + 0 * base, 'v_component_of_wind_10m': 4 + 0 * base,
            'total_precipitation_hourly': 0.0005 + 0 * base, 'precipitation': 5 + base}[banda]


class Imagem:
    def __init__(self, ee, col, bandas, tempos):
        self.ee, self.col, self.bandas, self.tempos = ee, col, bandas, tempos
        self.fill, self.quer = None, None

    def eq(self, n):
        self.quer = n
        return self

    def updateMask(self, m):
        self.mascara = m
        return self

    def select(self, b):
        return Imagem(self.ee, self.col, [b] if isinstance(b, str) else list(b), self.tempos)

    def unmask(self, v):
        self.fill = v
        return self

    def projection(self):
        passo = 0.05 if 'CHIRPS' in self.col else 0.1
        meio = 0.0 if 'CHIRPS' in self.col else passo / 2
        t = [passo, 0, -180 - meio, 0, -passo, (50 if 'CHIRPS' in self.col else 90) + meio]
        return Info({'transform': self.ee.transform.get(self.col, t), 'crs': 'EPSG:4326'})


class Info:
    def __init__(self, v):
        self.v = v

    def getInfo(self):
        return self.v


class Colecao:
    def __init__(self, ee, col, tempos=None, bandas=None):
        self.ee, self.col, self.tempos, self.bandas = ee, col, tempos, bandas

    def filterDate(self, a, b):
        a, b = (datetime.fromisoformat(x).replace(tzinfo=timezone.utc) for x in (a, b))
        passo = timedelta(hours=1 if self.col.endswith('HOURLY') else 24)
        t, tempos = a.replace(minute=0, second=0), []
        while t < b:
            if t not in self.ee.faltam.get(self.col, ()):
                tempos.append(t)
            t += passo
        return Colecao(self.ee, self.col, tempos, self.bandas)

    def select(self, b):
        return Colecao(self.ee, self.col, self.tempos, [b] if isinstance(b, str) else list(b))

    def size(self):
        return Info(len(self.tempos))

    def first(self):
        return Imagem(self.ee, self.col, self.bandas, (self.tempos or [datetime(2000, 1, 1, tzinfo=timezone.utc)])[:1])

    def sum(self):
        return Imagem(self.ee, self.col, self.bandas, self.tempos)

    def count(self):
        return Imagem(self.ee, self.col, self.bandas, self.tempos)


class Dados:
    def __init__(self, ee):
        self.ee = ee

    def computePixels(self, pedido):
        img, g = pedido['expression'], pedido['grid']
        self.ee.pedidos.append((img.col, len(img.tempos)))
        w, h, a = g['dimensions']['width'], g['dimensions']['height'], g['affineTransform']
        lon = a['translateX'] + (np.arange(w) + 0.5) * a['scaleX']
        lat = a['translateY'] + (np.arange(h) + 0.5) * a['scaleY']
        lon, lat = np.meshgrid(lon, lat)
        out = np.zeros((h, w), dtype=[(b, 'f8') for b in img.bandas])
        for b in img.bandas:
            soma = 0
            for t in img.tempos:
                soma = soma + campo(b, t.date().toordinal(), t.hour, lat, lon)
            out[b] = soma
            mar = self.ee.mar(lat, lon)
            if getattr(img, 'mascara', None) is not None:                       # contagem de horas com valor == 24
                horas = len(img.tempos) - self.ee.buraco(lat, lon)
                mar = mar | (horas != img.mascara.quer)
            elif img.col.endswith('HOURLY'):                                    # sem máscara, a soma daria o total parcial
                out[b] = out[b] - 0.0005 * self.ee.buraco(lat, lon)
            out[b][mar] = img.fill
        return out


class EE:
    def __init__(self, faltam=None, mar=None, transform=None, buraco=None):
        self.buraco = buraco or (lambda la, lo: np.zeros(la.shape, int))
        self.pedidos, self.faltam, self.transform = [], faltam or {}, transform or {}
        self.mar = mar or (lambda la, lo: np.zeros(la.shape, bool))
        self.data = Dados(self)

    def ImageCollection(self, col):
        return Colecao(self, col)


EST = [('A', -10.02, -50.03), ('B', -12.37, -48.81), ('C', -15.0, -47.0)]


def dias_de(*d):
    return np.array([x.toordinal() for x in d], np.int32)


def esperado(banda, d, lat, lon, passo):
    """Bilinear de um campo linear em lat e lon é o próprio campo no ponto."""
    return float(campo(banda, d.toordinal(), 0, np.float64(lat), np.float64(lon)))


def t_valores():
    d1, d2 = date(2001, 3, 10), date(2001, 3, 11)
    pedidos = {TX: {'A': dias_de(d1, d2), 'B': dias_de(d2)}, P: {'A': dias_de(d1), 'C': dias_de(d1, d2)},
               VT: {'B': dias_de(d1)}, RS: {'B': dias_de(d1)}, UR: {'B': dias_de(d1)}, TN: {'C': dias_de(d2)}}
    ee = EE()
    cov, rel = L.ler(EST, pedidos, L.FonteEE(ee), date(2026, 10, 31), RAIO)
    pos = {e: (a, b) for e, a, b in EST}
    s = cov[TX]['ERA5-Land']['A']
    confere('temperatura máxima: os dias pedidos', s.dia.tolist() == dias_de(d1, d2).tolist())
    confere('temperatura máxima = K − 273,15, na coordenada da estação',
            all(abs(s.valor[k] - (esperado('temperature_2m_max', d, *pos['A'], 0.1) - 273.15)) < 1e-4
                for k, d in enumerate((d1, d2))), s.valor)
    confere('mínima', abs(cov[TN]['ERA5-Land']['C'].valor[0]
                          - (esperado('temperature_2m_min', d2, *pos['C'], 0.1) - 273.15)) < 1e-4)
    confere('precipitação = 24 horas em mm', np.allclose(cov[P]['ERA5-Land']['A'].valor, [12.0]))
    confere('vento a 2 m = 5 × 0,748', np.allclose(cov[VT]['ERA5-Land']['B'].valor, [3.74]))
    confere('radiação solar em MJ', abs(cov[RS]['ERA5-Land']['B'].valor[0]
            - esperado('surface_solar_radiation_downwards_sum', d1, *pos['B'], 0.1) / 1e6) < 1e-4)
    es = lambda t: 0.6108 * math.exp(17.27 * t / (t + 237.3))                                   # noqa: E731
    ur = 100 * es(esperado('dewpoint_temperature_2m', d1, *pos['B'], 0.1) - 273.15) / es(
        esperado('temperature_2m', d1, *pos['B'], 0.1) - 273.15)
    confere('umidade pela e° da FAO-56', abs(cov[UR]['ERA5-Land']['B'].valor[0] - ur) < 1e-4)
    c = cov[P]['CHIRPS']['C']
    confere('CHIRPS do dia D−1', all(abs(c.valor[k] - esperado('precipitation', d - timedelta(days=1), *pos['C'], 0.05))
                                     < 1e-4 for k, d in enumerate((d1, d2))), c.valor)
    confere('CHIRPS só na precipitação', all('CHIRPS' not in cov[v] for v in cov if v != P))
    horas = [n for col, n in ee.pedidos if col.endswith('HOURLY')]
    confere('a soma horária é de 24 imagens, num pedido por dia', horas == [24, 24], horas)


def t_faltas():
    d = date(2001, 3, 10)
    hora = datetime(2001, 3, 9, 15, tzinfo=timezone.utc)
    ee = EE(faltam={'ECMWF/ERA5_LAND/HOURLY': {hora}})
    cov, rel = L.ler(EST, {P: {'A': dias_de(d, date(1981, 1, 1), date(2026, 11, 2))}}, L.FonteEE(ee), date(2026, 10, 31),
                     RAIO)
    s = cov[P]['ERA5-Land']['A']
    k = s.dia.tolist().index(d.toordinal())
    confere('hora faltando: o dia fica sem ERA5-Land e é contado', math.isnan(s.valor[k])
            and rel['dias_sem_produto'][('ERA5-Land', P)] == 1, (s.valor, rel))
    c = cov[P]['CHIRPS']['A']
    fora = [c.valor[c.dia.tolist().index(x.toordinal())] for x in (date(1981, 1, 1), date(2026, 11, 2))]
    confere('CHIRPS só de 02/01/1981 até a última imagem', all(math.isnan(v) for v in fora)
            and not math.isnan(c.valor[k]) and rel['dias_sem_produto'].get(('CHIRPS', P), 0) == 0, (c.valor, rel))
    cov, _r = L.ler(EST, {P: {'A': dias_de(d)}}, L.FonteEE(EE()), None, RAIO)
    confere('sem a data da última imagem, o CHIRPS não é lido', 'CHIRPS' not in cov[P])


def t_litoral_e_posicao():
    d = date(2001, 3, 10)
    # sem valor a leste de -50,05: a estação A fica sem os 4 vizinhos e usa o mais próximo, com a distância registrada
    mar = lambda la, lo: (lo > -50.25) & (lo < -49.0)                                         # noqa: E731
    cov, rel = L.ler(EST, {TX: {'A': dias_de(d)}}, L.FonteEE(EE(mar=mar)), date(2026, 10, 31), RAIO)
    dist = rel['mais_próximo'][('ERA5-Land', TX, 'A')]
    confere('sem os quatro pontos, o mais próximo, com a distância', not math.isnan(cov[TX]['ERA5-Land']['A'].valor[0])
            and 10 < dist < 40, (cov[TX]['ERA5-Land']['A'].valor, rel))
    # o ponto com valor mais próximo está fora da primeira área lida: a área cresce até garantir que é o mais próximo
    # (ilha como Noronha: sem valor em volta, a costa a centenas de km; e há um ponto mais longe dentro da primeira área)
    ilha = [('N', -3.85, -32.42), ('C', -15.0, -47.0)]
    so_longe = lambda la, lo: ~(((np.abs(la + 3.9) < 0.01) & (np.abs(lo + 35.0) < 0.01)) | (la < -14.0))   # noqa: E731
    ee = EE(mar=so_longe)
    cov, rel = L.ler(ilha, {TX: {'N': dias_de(d)}}, L.FonteEE(ee), date(2026, 10, 31), RAIO)
    dist = rel['mais_próximo'][('ERA5-Land', TX, 'N')]
    confere('sem distância máxima: o ponto mais próximo, mesmo longe', 270 < dist < 300 and abs(
        cov[TX]['ERA5-Land']['N'].valor[0] - (esperado('temperature_2m_max', d, -3.9, -35.0, 0.1) - 273.15)) < 1e-4,
        (dist, cov[TX]['ERA5-Land']['N'].valor, len(ee.pedidos)))
    confere('a área cresceu e o dia foi lido de novo', len(ee.pedidos) > 1, ee.pedidos)
    # mais perto fora da área do que o que está dentro: vale o de fora
    ee = EE(mar=lambda la, lo: ~(((np.abs(la + 3.9) < 0.01) & (np.abs(lo + 31.0) < 0.01))        # 158 km, fora da área
                                  | ((np.abs(la + 14.0) < 0.01) & (np.abs(lo + 35.0) < 0.01))))    # 1162 km, dentro
    cov, rel = L.ler(ilha, {TX: {'N': dias_de(d)}}, L.FonteEE(ee), date(2026, 10, 31), RAIO)
    confere('o mais próximo de verdade, ainda que fora da primeira área',
            150 < rel['mais_próximo'][('ERA5-Land', TX, 'N')] < 165, rel)
    ee = EE(mar=lambda la, lo: np.ones(la.shape, bool))
    cov, rel = L.ler(EST, {TX: {'A': dias_de(d)}}, L.FonteEE(ee), date(2026, 10, 31), RAIO)
    confere('imagem sem valor em ponto nenhum: dia sem o produto, contado, sem crescer a área sem fim',
            math.isnan(cov[TX]['ERA5-Land']['A'].valor[0]) and rel['dias_sem_produto'][('ERA5-Land', TX)] == 1
            and len(ee.pedidos) == 1, (rel, len(ee.pedidos)))
    # uma hora sem valor num só lugar: aquele ponto fica sem ERA5-Land (e nunca com o total parcial)
    buraco = lambda la, lo: ((np.abs(la + 10.0) < 0.01) & (np.abs(lo + 50.0) < 0.01)).astype(int)      # noqa: E731
    cov, rel = L.ler(EST, {P: {'A': dias_de(d)}}, L.FonteEE(EE(buraco=buraco)), date(2026, 10, 31), RAIO)
    confere('hora sem valor em um ponto: os outros três dão 12 mm', np.allclose(cov[P]['ERA5-Land']['A'].valor, [12.0]),
            cov[P]['ERA5-Land']['A'].valor)
    errado = {'ECMWF/ERA5_LAND/DAILY_AGGR': [0.1, 0, -180, 0, -0.1, 90]}
    erro('posição dos pontos diferente: para', lambda: L.ler(EST, {TX: {'A': dias_de(d)}}, L.FonteEE(EE(transform=errado)),
         date(2026, 10, 31), RAIO), 'posição')


def t_pixels():
    """[23/12/2026, item (7)] O mês nos centros dos pixels dá o mesmo que o ler() numa estação no mesmo lugar (LP-1)."""
    dias = [date(1981, 1, 1), date(1981, 1, 2), date(1981, 1, 3), date(1981, 1, 4)]
    nomes = {TX: {'ERA5-Land'}, UR: {'ERA5-Land'}, P: {'ERA5-Land', 'CHIRPS'}}
    lat, lon = np.array([p[1] for p in EST]), np.array([p[2] for p in EST])
    ultima = date(1981, 1, 3)
    falta = {'ECMWF/ERA5_LAND/DAILY_AGGR': {datetime(1981, 1, 2, tzinfo=timezone.utc)},
             'UCSB-CHG/CHIRPS/DAILY': {datetime(1981, 1, 1, tzinfo=timezone.utc)}}
    mar = lambda la, lo: (lo > -50.25) & (lo < -49.0)                                         # noqa: E731
    pedidos = {v: {e: dias_de(*dias) for e, _a, _b in EST} for v in nomes}
    cov, rel = L.ler(EST, pedidos, L.FonteEE(EE(faltam=falta, mar=mar)), ultima, RAIO)
    ee = EE(faltam=falta, mar=mar)
    px, rp = L.ler_pixels(dias, nomes, lat, lon, L.FonteEE(ee), ultima, RAIO)
    confere('as variáveis e os produtos pedidos', {v: set(x) for v, x in px.items()} == nomes, px.keys())
    confere('os mesmos valores do ler()', all(np.allclose(px[v][n][:, k], cov[v][n][e].valor, equal_nan=True, atol=1e-6)
                                              for v in nomes for n in nomes[v] for k, (e, _a, _b) in enumerate(EST)), px)
    confere('dia sem o produto fica vazio e é contado', rp['dias_sem_produto'] == rel['dias_sem_produto'] ==
            {('ERA5-Land', TX): 1, ('ERA5-Land', UR): 1, ('CHIRPS', P): 1}, (rp, rel))
    confere('o CHIRPS só de 02/01/1981 à última imagem', np.isnan(px[P]['CHIRPS'][[0, 1, 3]]).all()
            and not np.isnan(px[P]['CHIRPS'][2]).any(), px[P]['CHIRPS'])
    d = {k: max(km for (p, v, _e), km in rel['mais_próximo'].items() if (p, v) == k) for k in rp['mais_próximo']}
    confere('a maior distância ao ponto com valor', d and all(abs(d[k] - km) < 1e-9 for k, km in rp['mais_próximo'].items()), rp)
    confere('uma leitura do ERA5-Land diário por dia, para todas as variáveis',
            sum('DAILY_AGGR' in c for c, _n in ee.pedidos) == 3, ee.pedidos)
    ee = EE()
    L.ler_pixels(dias, {TX: {'ERA5-Land'}}, lat, lon, L.FonteEE(ee), None, RAIO)
    confere('só o que foi pedido é lido', {c for c, _n in ee.pedidos} == {'ECMWF/ERA5_LAND/DAILY_AGGR'}, ee.pedidos)
    erro('CHIRPS sem a data da última imagem', lambda: L.ler_pixels(dias, {P: {'CHIRPS'}}, lat, lon, L.FonteEE(EE()), None, RAIO),
         'última imagem')
    erro('covariável desconhecida', lambda: L.ler_pixels(dias, {TX: {'CHIRPS'}}, lat, lon, L.FonteEE(EE()), ultima, RAIO), 'CHIRPS')


def t_cada_ponto_com_a_sua_borda():
    """[23/12/2026] Um ponto no meio, com o valor a ~40 km, e outro perto da borda, com o valor do lado, não fazem a área crescer."""
    d, ilhas = date(2001, 3, 10), [('M', -10.02, -50.03), ('B', -13.0, -50.0), ('C', -7.0, -53.0), ('D', -11.0, -47.0)]
    mar = lambda la, lo: (np.abs(la + 10.0) < 0.35) & (np.abs(lo + 50.0) < 0.35)               # noqa: E731
    fonte = L.FonteEE(EE(mar=mar))
    fonte.folga = 0.15
    cov, rel = L.ler(ilhas, {TX: {e: dias_de(d) for e, _a, _b in ilhas}}, fonte, date(2026, 10, 31), RAIO)
    dist = rel['mais_próximo'].get(('ERA5-Land', TX, 'M'), 0)
    menor = fonte.borda_km('ERA5-Land', np.array([-13.0]), np.array([-50.0]), RAIO)[0]
    confere('o caso separa as duas contas', menor < dist < 60, (menor, dist))
    confere('cada ponto é comparado com a sua borda: a área não cresce', fonte.folga == 0.15, (fonte.folga, dist, menor))


def t_pedidos_divididos():
    """[25/12/2026] O computePixels recusa pedido acima de 50.331.648 bytes (rodada 51803397529): a leitura sai em faixas de linhas, com os mesmos valores."""
    d1, d2 = date(2001, 3, 10), date(2001, 3, 11)
    pedidos = {TX: {'A': dias_de(d1, d2), 'B': dias_de(d2)}, P: {'A': dias_de(d1), 'C': dias_de(d1, d2)}, VT: {'B': dias_de(d1)}}
    mar = lambda la, lo: (np.abs(la + 10.0) < 0.35) & (np.abs(lo + 50.0) < 0.35)               # noqa: E731

    class Conta(EE):
        def __init__(self):
            super().__init__(mar=mar)
            self.tamanhos = []
            dados = self.data

            def pede(pedido):
                dim = pedido['grid']['dimensions']
                self.tamanhos.append(dim['width'] * dim['height'] * len(pedido['expression'].bandas) * 9)
                return Dados.computePixels(dados, pedido)
            dados.computePixels = pede

    def le():
        ee = Conta()
        cov, rel = L.ler(EST, pedidos, L.FonteEE(ee), date(2026, 10, 31), RAIO)
        return ee, cov, rel
    ee1, inteiro, rel1 = le()
    real = L.LIMITE_BYTES
    confere('o teto do código fica abaixo do teto do Earth Engine', real < 50331648, real)
    L.LIMITE_BYTES = max(ee1.tamanhos) // 7                     # o maior pedido passa a ter de sair em várias faixas
    try:
        ee2, dividido, rel2 = le()
        limite = L.LIMITE_BYTES
    finally:
        L.LIMITE_BYTES = real
    confere('cada pedido fica dentro do teto', max(ee2.tamanhos) <= limite, (max(ee2.tamanhos), limite))
    confere('houve mais pedidos que antes', len(ee2.tamanhos) > len(ee1.tamanhos), (len(ee1.tamanhos), len(ee2.tamanhos)))
    iguais = all(np.allclose(inteiro[v][q][e].valor, dividido[v][q][e].valor, rtol=0, atol=1e-9, equal_nan=True)
                 and np.array_equal(np.isnan(inteiro[v][q][e].valor), np.isnan(dividido[v][q][e].valor))
                 for v in inteiro for q in inteiro[v] for e in inteiro[v][q])
    confere('os valores lidos são os mesmos', iguais and set(inteiro) == set(dividido), '')
    confere('as distâncias são as mesmas', rel1['mais_próximo'].keys() == rel2['mais_próximo'].keys()
            and all(abs(rel1['mais_próximo'][k] - rel2['mais_próximo'][k]) < 1e-6 for k in rel1['mais_próximo']), (rel1, rel2))
    # o tamanho que falhou em 25/12: 1.208 linhas × 768 colunas × 7 bandas
    class Grande:
        def __init__(self):
            self.pedidos = []

        def computePixels(self, pedido):
            dim, a = pedido['grid']['dimensions'], pedido['grid']['affineTransform']
            self.pedidos.append((dim['height'], dim['width'], a['translateY']))
            h, w = dim['height'], dim['width']
            lat = a['translateY'] + (np.arange(h) + 0.5) * a['scaleY']
            out = np.zeros((h, w), dtype=[(b, 'f8') for b in 'abcdefg'])
            for b in 'abcdefg':
                out[b] = lat[:, None]
            return out

    class SoDados:
        data = Grande()

    class Nada:
        def unmask(self, _v):
            return self
    fonte = L.FonteEE(SoDados())
    fonte.grades['ERA5-Land'] = {'lat0': 20.7, 'lon0': -95.5, 'passo': 0.1, 'linhas': 1208, 'colunas': 768}
    a = fonte._pixels(Nada(), list('abcdefg'), 'ERA5-Land')
    confere('o pedido de 25/12 sai dentro do teto', all(h * w * 7 * 9 <= 50331648 for h, w, _y in SoDados.data.pedidos)
            and sum(h for h, _w, _y in SoDados.data.pedidos) == 1208, SoDados.data.pedidos[:3])
    confere('as faixas emendam na ordem certa', a['a'].shape == (1208, 768)
            and np.allclose(a['a'][:, 0], 20.7 - np.arange(1208) * 0.1, rtol=0, atol=1e-9), a['a'][:3, 0])


def t_retomada():
    import programa_fase1_d39 as PG
    d1, d2 = date(2001, 3, 10), date(2002, 3, 10)
    pedidos = {TX: {'A': dias_de(d1, d2)}}
    pasta = tempfile.mkdtemp()
    guarda = lambda nome, chave, fazer, refazer: PG.parte(pasta, nome, chave, fazer, refazer)       # noqa: E731

    def le(ee, ped=pedidos):
        return L.ler(EST, ped, L.FonteEE(ee), date(2026, 10, 31), RAIO, guardar=guarda)
    try:
        ee = EE()
        cov, _r = le(ee)
        n = len(ee.pedidos)
        ee2 = EE()
        cov2, _r = le(ee2)
        confere('o ano já lido não é pedido de novo', n > 0 and not ee2.pedidos
                and np.array_equal(cov[TX]['ERA5-Land']['A'].valor, cov2[TX]['ERA5-Land']['A'].valor))
        man = open(os.path.join(pasta, PG.MANIFESTO), encoding='utf-8').read()
        confere('cada ano tem linha no manifesto', man.count('covariáveis 2001') == 1 and man.count('covariáveis 2002') == 1, man)
        arq = [os.path.join(pasta, 'partes', x) for x in sorted(os.listdir(os.path.join(pasta, 'partes')))]
        with open(arq[0], 'ab') as f:
            f.write(b'x')
        ee3 = EE()
        le(ee3)
        confere('arquivo guardado com outro SHA-256: o ano é lido de novo', len(ee3.pedidos) == 1, ee3.pedidos)
        real = L.sha_do_codigo
        L.sha_do_codigo = lambda: 'outro código'
        try:
            ee4 = EE()
            le(ee4)
        finally:
            L.sha_do_codigo = real
        confere('código mudado: tudo é lido de novo', len(ee4.pedidos) == n, ee4.pedidos)
        ee5 = EE()
        le(ee5, {TX: {'B': dias_de(d1)}})
        confere('outro pedido não aproveita o guardado', len(ee5.pedidos) == 1, ee5.pedidos)
        falta = {'ECMWF/ERA5_LAND/DAILY_AGGR': {datetime(2003, 3, 10, tzinfo=timezone.utc)}}
        p3 = {TX: {'A': dias_de(date(2003, 3, 10))}}
        cov, _r = le(EE(faltam=falta), p3)
        cov2, rel = le(EE(), p3)
        confere('ano com dia sem produto é lido de novo (o dia publicado depois entra)',
                math.isnan(cov[TX]['ERA5-Land']['A'].valor[0]) and not math.isnan(cov2[TX]['ERA5-Land']['A'].valor[0])
                and not rel['dias_sem_produto'], (cov2[TX]['ERA5-Land']['A'].valor, rel))
    finally:
        shutil.rmtree(pasta)


if __name__ == '__main__':
    for t in (t_listas, t_valores, t_faltas, t_litoral_e_posicao, t_pixels, t_cada_ponto_com_a_sua_borda, t_pedidos_divididos,
              t_retomada):
        t()
    print(f'leitor_covariaveis_d39: {OK[0]} conferências ok, {FALHAS[0]} falhas')
    sys.exit(1 if FALHAS[0] else 0)
