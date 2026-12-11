"""Contas do estudo ESCALA_INTEIRO (D39/D40, B9). Só contas locais: nada de Earth Engine.

Roda com:  python3 -I /home/user/escala_d39/contas_escala.py
Saída: tabelas em texto (copiadas para ESCALA_INTEIRO.md).
"""
import math
import zlib

import numpy as np

DIAS = 24106            # 1961-01-01 a 2026-12-31 (conferido abaixo)
GRADES = {'0,1°': (394, 394), '0,05°': (788, 788)}
GB = 1e9
GIB = 2 ** 30

# ---------------------------------------------------------------- 0. dias
from datetime import date
assert (date(2026, 12, 31) - date(1961, 1, 1)).days + 1 == DIAS, 'contagem de dias'
print('dias 1961-2026 =', DIAS)

# ---------------------------------------------------------------- 1. tamanhos crus
print('\n== 1. Bytes crus (sem compressão, retângulo inteiro da grade) ==')
for nome, (nx, ny) in GRADES.items():
    px = nx * ny
    for tipo, b in (('float32', 4), ('int16/uint16', 2)):
        banda = px * DIAS * b
        print(f'{nome:6} {tipo:13} por banda {banda / GB:7.2f} GB ({banda / GIB:6.2f} GiB) | '
              f'8 bandas {8 * banda / GB:7.1f} GB | 16 bandas {16 * banda / GB:7.1f} GB')

# cenários de mistura de resoluções (fase 1 = 8 bandas)
def tam(n01, n005, bytes_px):
    a = 394 * 394 * DIAS * bytes_px * n01
    b = 788 * 788 * DIAS * bytes_px * n005
    return (a + b) / GB

print('\nCenários (GB, sem compressão):')
for rot, n01, n005 in (('fase 1, 8 bandas a 0,1°', 8, 0), ('fase 1, 8 bandas a 0,05°', 0, 8),
                       ('fase 1, Tmax/Tmin/DPV/ETo a 0,05° e 4 a 0,1°', 4, 4),
                       ('fase 1 (8 a 0,1°) + fase 2 (8 a 0,1°)', 16, 0),
                       ('fase 1 (8 a 0,05°) + fase 2 (8 a 0,1°)', 8, 8)):
    print(f'  {rot:48} float32 {tam(n01, n005, 4):7.1f} | int16 {tam(n01, n005, 2):7.1f}')

# fração da grade com dado (SAB_V1: 70.982 células com valor, K26 linha H)
frac = 70982 / (394 * 394)
print(f'\nfração de células com valor na grade de 0,1°: 70982/155236 = {frac:.3f}')

# ---------------------------------------------------------------- 2. codificação por variável
print('\n== 2. Codificação proposta ==')
# nome, tipo, escala, deslocamento, faixa plausível (mín, máx), incerteza de referência (texto), unidade
VARS = [
    ('Precipitação P', 'uint16', 0.02, 0.0, (0, 700), 'mm d-1'),
    ('Temperatura máxima do ar', 'int16', 0.01, 0.0, (-15, 50), '°C'),
    ('Temperatura mínima do ar', 'int16', 0.01, 0.0, (-15, 40), '°C'),
    ('Umidade relativa do ar', 'uint16', 0.01, 0.0, (0, 100), '%'),
    ('Velocidade do vento a 2 m', 'uint16', 0.01, 0.0, (0, 25), 'm s-1'),
    ('Radiação solar global', 'uint16', 0.01, 0.0, (0, 45), 'MJ m-2 d-1'),
    ('DPV', 'uint16', 0.001, 0.0, (0, 8), 'kPa'),
    ('ETo', 'uint16', 0.01, 0.0, (0, 15), 'mm d-1'),
    # fase 2 / ERA5-Land calibrado
    ('Escoamento superficial Qs', 'uint16', 0.02, 0.0, (0, 700), 'mm d-1'),
    ('Escoamento subsuperficial Qsb', 'uint16', 0.02, 0.0, (0, 300), 'mm d-1'),
    ('Temperatura do solo 0-7 cm', 'int16', 0.01, 0.0, (-10, 60), '°C'),
    ('Temperatura da superfície', 'int16', 0.01, 0.0, (-20, 75), '°C'),
    ('Evapotranspiração real ETr', 'int16', 0.001, 0.0, (-2, 15), 'mm d-1'),
    ('Transpiração da vegetação', 'int16', 0.001, 0.0, (-1, 12), 'mm d-1'),
    ('Umidade volumétrica 0-5 cm', 'uint16', 0.0001, 0.0, (0, 0.8), 'm3 m-3'),
    ('Umidade volumétrica 0-100 cm', 'uint16', 0.0001, 0.0, (0, 0.8), 'm3 m-3'),
]
LIM = {'int16': (-32767, 32767, -32768), 'uint16': (0, 65534, 65535)}
for nome, tipo, e, a, (lo, hi), u in VARS:
    kmin, kmax, aus = LIM[tipo]
    vmin, vmax = kmin * e + a, kmax * e + a
    ok = vmin <= lo and vmax >= hi
    print(f'{nome:32} {tipo:6} esc {e:<7g} desl {a:<4g} faixa {vmin:9.4f} a {vmax:9.4f} {u:11} '
          f'ausente {aus:6} erro máx {e / 2:.5g} | plausível {lo}..{hi} -> {"cobre" if ok else "NÃO COBRE"}'
          f' (margem no topo {vmax / hi:.1f}x)')

# BR-DWGD, para comparar (coeficientes do sab_pedido.py, _brdwgd_do_dia)
print('\nBR-DWGD (escala, deslocamento; tipo deduzido do valor ausente e da faixa):')
BR = [('pr', 0.00686666, 225.0, 'int16'), ('Tmax/Tmin', 0.00106815, 15.0, 'int16'),
      ('RH', 0.39370079, -0.393701, '8 bits'), ('ET', 0.05118110, -0.0511811, '8 bits'),
      ('Rs', 0.15708661, -0.057087, '8 bits'), ('u2', 0.05905512, -0.059055, '8 bits')]
for n, e, a, t in BR:
    if t == 'int16':
        lo, hi = -32767 * e + a, 32767 * e + a
    else:
        lo, hi = 1 * e + a, 255 * e + a
    print(f'  {n:10} {t:7} esc {e:<11g} desl {a:<10g} faixa {lo:8.4f} a {hi:8.4f} erro máx {e / 2:.5g}')

# ---------------------------------------------------------------- 3. erro acumulado em somas
print('\n== 3. Erro de arredondamento acumulado (arredondar ao mais próximo) ==')
print('Teórico: por dia, erro uniforme em [-q/2, q/2], média 0, desvio q/sqrt(12).')
for nome, q in (('P (q = 0,02 mm)', 0.02), ('P (q = 0,01 mm)', 0.01), ('P (q = 0,1 mm)', 0.1),
                ('ETo (q = 0,01 mm)', 0.01), ('ETr (q = 0,001 mm)', 0.001)):
    sd = q / math.sqrt(12)
    print(f'  {nome:22} desvio mês(31 d) {sd * math.sqrt(31):.4f} mm | ano(365 d) {sd * math.sqrt(365):.4f} mm'
          f' | pior caso (todos no mesmo sentido) mês {q / 2 * 31:.3f} mm, ano {q / 2 * 365:.2f} mm')

rng = np.random.default_rng(20261211)


def quant(x, q, modo='round'):
    k = np.round(x / q) if modo == 'round' else np.trunc(x / q)
    return k * q


# 3a. ETo e DPV: distribuição contínua, sem viés
n_pix, n_dias = 20000, 365
eto = np.clip(rng.normal(4.5, 1.3, (n_pix, n_dias)), 0.3, None)
for q in (0.01, 0.001):
    err = quant(eto, q) - eto
    s = err.sum(axis=1)
    print(f'  ETo simulada, q={q}: viés médio por dia {err.mean():+.2e} mm; soma anual: média {s.mean():+.4f}, '
          f'desvio {s.std():.4f}, máx |.| {np.abs(s).max():.4f} mm (ETo anual ~{eto.sum(1).mean():.0f} mm)')
    errt = quant(eto, q, 'trunc') - eto
    print(f'      se o cast TRUNCAR sem round(): viés anual {errt.sum(1).mean():+.3f} mm '
          f'(= -q/2 x 365 = {-q / 2 * 365:.3f})')

# 3b. Precipitação: muitos zeros e valores pequenos de interpolação (valores pequenos positivos)
def precip_sim(n_pix, n_dias):
    u = rng.random((n_pix, n_dias))
    p = np.zeros((n_pix, n_dias))
    pequenos = (u >= 0.45) & (u < 0.70)          # 25% dos dias: valores pequenos (0-1 mm), típicos de IDW/ADW
    intensos = u >= 0.70                              # 30%: gama
    p[pequenos] = rng.exponential(0.15, pequenos.sum())
    p[intensos] = rng.gamma(0.8, 14.0, intensos.sum())
    return p

p = precip_sim(20000, 365)
anual = p.sum(1).mean()
for q in (0.1, 0.02, 0.01):
    err = quant(p, q) - p
    s = err.sum(1)
    lim = 0.5
    troca = ((p > lim) != (quant(p, q) > lim)).mean()
    print(f'  P simulada, q={q}: soma anual média {anual:.0f} mm; erro anual médio {s.mean():+.4f} mm '
          f'({100 * s.mean() / anual:+.4f}%), desvio {s.std():.4f}, máx |.| {np.abs(s).max():.3f}; '
          f'dias que trocam de classe no limiar 0,5 mm: {100 * troca:.4f}%')
# pior caso de valores pequenos: todos os valores positivos logo abaixo de q/2
for q in (0.1, 0.02, 0.01):
    print(f'    pior caso de valores pequenos (365 dias com P logo abaixo de q/2 = {q / 2} mm): -{q / 2 * 365:.2f} mm/ano')

# ---------------------------------------------------------------- 4. compressão (hipótese, campos sintéticos)
print('\n== 4. Compressão DEFLATE de campos sintéticos (hipótese; não é como o EE conta) ==')


def campo_suave(n, escala_px, rng):
    f = rng.normal(size=(n, n))
    k = np.fft.fftfreq(n)
    kx, ky = np.meshgrid(k, k)
    filtro = np.exp(-(kx ** 2 + ky ** 2) * (escala_px ** 2) * 20)
    g = np.real(np.fft.ifft2(np.fft.fft2(f) * filtro))
    return (g - g.mean()) / g.std()


def mascara_brasil(n, frac):
    y, x = np.mgrid[0:n, 0:n] / n - 0.5
    r = np.sqrt((x / 0.9) ** 2 + (y / 0.8) ** 2)
    lim = np.quantile(r, frac)
    return r <= lim


def deflate(arr_bytes):
    return len(zlib.compress(arr_bytes, 6))


def preditor_h(a):  # diferença horizontal, como o preditor 2 do GeoTIFF
    d = a.copy()
    d[:, 1:] = a[:, 1:] - a[:, :-1]
    return d


for n in (394, 788):
    m = mascara_brasil(n, frac)
    res = {}
    dias = 30
    for var in ('Tmax', 'P'):
        f32, i16, i16p = 0, 0, 0
        for d in range(dias):
            if var == 'Tmax':
                v = 30 + 4 * campo_suave(n, n / 8, rng) + 0.3 * campo_suave(n, n / 80, rng)
                e = 0.01
                cod = np.where(m, np.round(v / e), -32768).astype(np.int16)
            else:
                base = campo_suave(n, n / 10, rng)
                v = np.where(base > 0.3, np.exp(1.5 * campo_suave(n, n / 30, rng)) * (base - 0.3) * 10, 0.0)
                e = 0.02
                cod = np.where(m, np.round(v / e), 65535).astype(np.uint16)
            fv = np.where(m, v, np.nan).astype(np.float32)
            f32 += deflate(fv.tobytes())
            i16 += deflate(cod.tobytes())
            i16p += deflate(preditor_h(cod).tobytes())
        cru32 = n * n * 4 * dias
        res[var] = (f32 / cru32, i16 / cru32, i16p / cru32)
        print(f'  {n}x{n} {var:4}: comprimido/float32 cru = float32 {f32 / cru32:.2f} | int16 {i16 / cru32:.2f}'
              f' | int16 + preditor {i16p / cru32:.2f}')
