# D26 (pesquisa/PROTOCOLO_D26_DEGRAUS_NAS_DIVISAS.md; regras fixadas antes): degraus nas divisas entre regiões criados
# pelas correções por região da V1.8, e a transição suave como remédio. Só leitura no Earth Engine.
# Fatores copiados do PR #4 do sab-motor (motor V1.8 revista; branch claude/tender-maxwell-6ka6dt).
#     python pesquisa/d26_bordas.py          (D26_SINTETICO=1: só o teste sintético)
import os
import sys
import unicodedata

import numpy as np
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
RAZAO_C3 = {   # [V1.8 C3] mês → região; na revisão (D5), Norte e Sudeste = 1
    1: [1.0830, 1.1414, 1.0964, 0.9915, 1.0527], 2: [1.0379, 1.1541, 1.0973, 1.0551, 1.0432],
    3: [1.0273, 1.1159, 1.0943, 1.1463, 1.0625], 4: [1.0517, 1.1638, 1.1666, 1.0868, 1.0134],
    5: [1.0895, 1.2155, 1.4366, 1.1504, 1.1449], 6: [1.1486, 1.1012, 1.1543, 1.1742, 1.1795],
    7: [1.1855, 1.0291, 1.5000, 1.2187, 1.1388], 8: [1.2861, 1.0548, 1.4241, 1.0798, 1.1314],
    9: [1.5000, 1.0708, 1.5000, 1.2620, 1.1278], 10: [1.2901, 1.1368, 1.2988, 1.1057, 1.0502],
    11: [1.1310, 1.1470, 1.1340, 1.1229, 1.0535], 12: [1.0597, 1.1635, 1.0477, 1.0443, 1.0212]}
FATOR_RS = [0.941, 1.0, 1.0, 1.0, 1.0]
FATOR_U2 = [1.0, 0.825, 1.0, 1.0, 1.0]
RAIO = 10          # pixels de 0,1° (≈ 1°)
NOME = {'pr': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m'}


def fator_mapa(reg, var, mes):
    if var == 'pr':
        f = list(RAZAO_C3[mes])
        f[0] = f[3] = 1.0                           # revisão: Norte e Sudeste = 1
    else:
        f = FATOR_RS if var == 'rs' else FATOR_U2
    m = np.full(reg.shape, np.nan)
    for k in range(5):
        m[reg == k + 1] = f[k]
    return m


def suavizar(f, terra):
    y, x = np.ogrid[-RAIO:RAIO + 1, -RAIO:RAIO + 1]
    disco = (x * x + y * y <= RAIO * RAIO).astype(float)
    num = ndimage.convolve(np.where(terra, np.nan_to_num(f), 0), disco, mode='constant')
    den = ndimage.convolve(terra.astype(float), disco, mode='constant')
    return np.where(terra, num / np.maximum(den, 1e-9), np.nan)


def pares(campo, reg):
    """Diferenças |ln| entre vizinhos (leste e sul): dentro da região e cruzando a divisa (com o nome da divisa)."""
    v = np.log(np.where(campo > 0, campo, np.nan) + 0.1)
    dentro, cruz = [], {}
    for a, b, ra, rb in ((v[:, :-1], v[:, 1:], reg[:, :-1], reg[:, 1:]), (v[:-1, :], v[1:, :], reg[:-1, :], reg[1:, :])):
        ok = np.isfinite(a) & np.isfinite(b) & (ra > 0) & (rb > 0)
        d = np.abs(a - b)
        dentro.append(d[ok & (ra == rb)])
        for i, j in {(int(x), int(y)) for x, y in zip(ra[ok & (ra != rb)], rb[ok & (ra != rb)])}:
            k = '/'.join(sorted([REG[i - 1], REG[j - 1]]))
            cruz.setdefault(k, []).append(d[ok & (ra == i) & (rb == j)])
    return np.concatenate(dentro), {k: np.concatenate(v) for k, v in cruz.items()}


def avaliar(antes, reg, f, terra):
    fs = suavizar(f, terra)
    nat, c0 = pares(antes, reg)
    _, c1 = pares(antes * f, reg)
    _, c2 = pares(antes * fs, reg)
    p90 = float(np.percentile(nat, 90))
    todos = lambda c: np.concatenate(list(c.values())) if c else np.array([])  # noqa: E731
    m0, m1, m2 = (float(np.median(todos(c))) for c in (c0, c1, c2))
    degrau = m1 > p90 and m1 >= 1.25 * m0
    resolve = m2 <= p90 or m2 < 1.25 * m0
    muda = max(abs(np.nanmean(fs[reg == k]) / np.nanmean(f[reg == k]) - 1) for k in range(1, 6) if (reg == k).any())
    por = {k: (float(np.median(c0[k])), float(np.median(c1[k])), float(np.median(c2[k]))) for k in c1}
    return {'p90': p90, 'antes': m0, 'depois': m1, 'suave': m2, 'degrau': degrau, 'resolve': resolve,
            'muda_media': float(muda), 'por_divisa': por}


def sintetico():
    rng = np.random.default_rng(5)
    n = 400        # regiões de 200 pixels (as reais são maiores); variação natural de ~5% entre vizinhos
    campo = np.exp(ndimage.gaussian_filter(rng.normal(0, 1, (n, n)), 8) * 2 + rng.normal(0, 0.05, (n, n))) * 100
    reg = np.where(np.arange(n)[None, :] < n // 2, 3, 4) * np.ones((n, 1), int)
    terra = np.ones((n, n), bool)
    f = np.where(reg == 3, 1.5, 1.0)
    r = avaliar(campo, reg, f, terra)
    assert r['degrau'] and r['resolve'], r
    r0 = avaliar(campo, reg, np.ones((n, n)), terra)
    assert not r0['degrau'], r0
    print(f'✅ teste sintético do D26: ok (degrau de 50% achado; transição suave resolve; média da região muda '
          f'{100 * r["muda_media"]:.1f}%)', flush=True)


def main():
    import ee
    import sab_pedido as sp
    sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
    import escoamento_camels as ec  # noqa: F401  (inicializa o Earth Engine)
    DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
    W = H = 394
    G = {'dimensions': {'width': W, 'height': H}, 'crsCode': 'EPSG:4326',
         'affineTransform': {'scaleX': DX, 'shearX': 0, 'translateX': X0, 'shearY': 0, 'scaleY': -DX, 'translateY': Y0}}

    def px(img):
        for t in range(4):
            try:
                a = ee.data.computePixels({'expression': img, 'fileFormat': 'NUMPY_NDARRAY', 'grid': G})
                return {k: np.array(a[k], float) for k in a.dtype.names}
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {str(e)[:120]}', flush=True)
        raise RuntimeError('computePixels não deu')
    sem = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()  # noqa: E731
    reg_de = {sem(e): REG.index(r) + 1 for r, l in sp.ESTADOS.items() for e in l}
    uf = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    nomes = uf.aggregate_array(sp.GAUL_UF).getInfo()
    cod = ee.Dictionary({n: reg_de.get(sem(n), 0) for n in nomes})
    reg = px(ee.Image(0).paint(uf.map(lambda f: f.set('r', cod.get(f.get(sp.GAUL_UF)))), 'r').rename('r').toFloat())['r'].astype(int)
    linhas, casos = [], []
    for mes in range(1, 12):
        col = ee.ImageCollection(sp.SAB).filterDate(f'2026-{mes:02d}-01', f'2026-{mes + 1:02d}-01') \
            .filter(ee.Filter.neq('fonte', 'NOAA/GFS0P25 (rodada 00Z)')).map(lambda i: ec.padronizar(i).select(['pr_mm', 'rs', 'u2']))
        m = px(col.mean().toFloat())
        terra = np.isfinite(m['pr_mm']) & (reg > 0)
        for var, banda in (('pr', 'pr_mm'), ('rs', 'rs'), ('u2', 'u2')):
            f = fator_mapa(reg, var, mes)
            if np.nanmax(f) == np.nanmin(f):
                continue
            r = avaliar(np.where(terra, m[banda], np.nan), np.where(terra, reg, 0), f, terra)
            linhas.append((var, mes, r))
            if r['degrau']:
                casos.append((var, mes, r))
            print(f'   {var} mês {mes}: p90 natural {r["p90"]:.3f}; divisas antes {r["antes"]:.3f} → depois '
                  f'{r["depois"]:.3f} → suave {r["suave"]:.3f}; degrau={r["degrau"]}', flush=True)
    adota = all(r['resolve'] for _, _, r in casos) and all(r['muda_media'] <= 0.01 for _, _, r in casos)
    L = ['# D26: degraus nas divisas entre regiões (correções por região da V1.8, 2026)', '',
         'Diferença entre pixels vizinhos em |ln|: 0,05 ≈ 5%. "Natural" = p90 dentro das regiões, antes da correção.', '',
         '| Variável | Mês | Natural (p90) | Divisas antes | Divisas depois | Com transição suave | Degrau? | Média da região muda |',
         '|---|---|---|---|---|---|---|---|']
    for var, mes, r in linhas:
        L.append(f'| {NOME[var]} | {mes} | {r["p90"]:.3f} | {r["antes"]:.3f} | {r["depois"]:.3f} | {r["suave"]:.3f} | '
                 f'{"⚠️ sim" if r["degrau"] else "não"} | {100 * r["muda_media"]:.1f}% |')
    if casos:
        L += ['', '## Divisas com degrau (mediana antes → depois → suave)', '']
        for var, mes, r in casos:
            L.append(f'- {NOME[var]}, mês {mes}: ' + '; '.join(f'{k} {a:.3f} → {b:.3f} → {c:.3f}' for k, (a, b, c) in sorted(r['por_divisa'].items())))
    L += ['', '## Decisão (regras fixadas antes)', '',
          ('**Nenhum degrau artificial**: as correções por região ficam como estão.' if not casos else
           (f'**Degrau em {len(casos)} variável-mês; a transição suave (1°) resolve e entra na V1.8 e no SAB_V2.**' if adota else
            f'**Degrau em {len(casos)} variável-mês, e a transição suave não resolve tudo** (ou muda a média da região mais de 1%): vai ao responsável.')), '']
    s = os.path.join(AQUI, 'resultados_d26')
    os.makedirs(s, exist_ok=True)
    open(os.path.join(s, 'BORDAS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D26_SINTETICO') != '1':
        main()
