# D27, cascata ordenada pela influência (pedido do responsável em 01/12/2026; regras fixadas ANTES de rodar). Só leitura.
# Nas 626 estações convencionais do INMET, em 2026 (extração do D23, grandes/d23), aplica as correções da V1.8 uma a uma,
# da que mais mexe nas outras variáveis para a que menos mexe, e em cada passo confere TODAS as variáveis medidas:
#   passo 0 atual | passo 1 + precipitação (C3 por região, Norte e Sudeste = 1) | passo 2 + radiação solar (Norte × 0,941)
#   | passo 3 + velocidade do vento a 2 m (Nordeste × 0,825). A evapotranspiração de referência é recalculada (FAO-56, a
#   mesma conta das estações) com as entradas de cada passo; as outras variáveis medidas (temperaturas, umidade relativa,
#   déficit de pressão de vapor) não mudam com estas correções e servem de controle.
# Influência: em cada correção, quanto cada variável muda (média do |Δ| em %, só onde a correção vale) e quantas mudam ≥ 1%.
# REGRAS: um passo é mantido se, no mensal de 2026, nenhuma variável medida piorar o |viés| mais de 3 pontos em nenhuma
# região e a correlação diária do Brasil de nenhuma variável cair mais de 0,01. A cascata para no primeiro passo que falhar.
# Ressalva: estas estações entraram na calibração da V1.8 (D6); o teste mostra a interação entre as correções.
#     python pesquisa/d27_cascata.py        (D27_SINTETICO=1: só o teste sintético)
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d25_integrado as I  # noqa: E402   (métricas)
import d26_bordas as B  # noqa: E402     (fatores por região)

MEDIDAS = {'chuva': 'precipitação', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
           'eto': 'evapotranspiração de referência', 'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar',
           'ur': 'umidade relativa do ar', 'vpd': 'déficit de pressão de vapor'}
PASSOS = [('0', 'atual', []), ('1', '+ precipitação', ['pr']), ('2', '+ radiação solar', ['pr', 'rs']),
          ('3', '+ velocidade do vento', ['pr', 'rs', 'u2'])]


def aplicar(x, corr, fatores, eto_fn):
    """x: SAB diário no pixel (colunas *_s); devolve as colunas corrigidas do passo."""
    y = x.copy()
    for c, col in (('pr', 'chuva_s'), ('rs', 'rs_s'), ('u2', 'u2_s')):
        if c in corr:
            y[col] = y[col] * fatores[c]
    y['eto_s'] = eto_fn(y)
    return y


def julgar(M0, M1):
    """M: variável → métricas (|viés| mensal % por região, r_diario). Falha se piorar além da tolerância."""
    mot = []
    for v, a in M0.items():
        b = M1[v]
        for r in a:
            if r == 'r_diario':
                if b[r] < a[r] - 0.01:
                    mot.append(f'{MEDIDAS[v]}: r diário {a[r]:.2f} → {b[r]:.2f}')
            elif b.get(r, 0) > a[r] + 3:
                mot.append(f'{MEDIDAS[v]}, {r}: |viés| {a[r]:.1f}% → {b[r]:.1f}%')
    return mot


def sintetico():
    rng = np.random.default_rng(9)
    datas = pd.date_range('2026-01-01', '2026-04-30')
    L = []
    for k, reg in enumerate(['Norte', 'Sul'] * 4):
        e = rng.gamma(0.6, 10, len(datas))
        L.append(pd.DataFrame({'codigo': str(k), 'data': datas, 'regiao': reg, 'chuva_e': e,
                               'chuva_s': e * (0.8 if reg == 'Norte' else 1.0)}))
    x = pd.concat(L)
    m0 = {'chuva': I.metricas(x, 'chuva', 'chuva_s')}
    bom = x.assign(chuva_s=x.chuva_s * np.where(x.regiao == 'Norte', 1.25, 1.0))
    assert not julgar(m0, {'chuva': I.metricas(bom, 'chuva', 'chuva_s')})
    ruim = x.assign(chuva_s=x.chuva_s * np.where(x.regiao == 'Sul', 1.3, 1.0))
    assert julgar(m0, {'chuva': I.metricas(ruim, 'chuva', 'chuva_s')})
    print('✅ teste sintético do D27: ok (passo bom mantido; passo que piora outra região é barrado)', flush=True)


def main():
    import d23_validacao_diaria as D
    import decisiva_d6 as D6
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = D.GRANDES
        d17_pixels.restaurar()
    import ee
    import unicodedata
    import sab_pedido as sp
    sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
    import escoamento_camels  # noqa: F401   (inicializa o Earth Engine)
    DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
    G = {'dimensions': {'width': 394, 'height': 394}, 'crsCode': 'EPSG:4326',
         'affineTransform': {'scaleX': DX, 'shearX': 0, 'translateX': X0, 'shearY': 0, 'scaleY': -DX, 'translateY': Y0}}
    sem = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()  # noqa: E731
    reg_de = {sem(e): B.REG.index(r) + 1 for r, l in sp.ESTADOS.items() for e in l}
    uf = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    cod = ee.Dictionary({n: reg_de.get(sem(n), 0) for n in uf.aggregate_array(sp.GAUL_UF).getInfo()})
    a = ee.data.computePixels({'expression': ee.Image(0).paint(uf.map(lambda f: f.set('r', cod.get(f.get(sp.GAUL_UF)))), 'r')
                               .rename('r').toFloat(), 'fileFormat': 'NUMPY_NDARRAY', 'grid': G})
    reg = np.array(a['r'], float).astype(int)
    meta, est = D.estacoes_diario()
    sab = D.sab_diario()
    meta = meta.assign(codigo=meta.codigo.astype(str), i=((Y0 - meta.lat) / DX).astype(int).clip(0, 393),
                       j=((meta.lon - X0) / DX).astype(int).clip(0, 393))
    est['codigo'] = est.codigo.astype(str)
    x = est[est.data.dt.year == 2026].merge(sab[sab.data.dt.year == 2026], on=['codigo', 'data'], suffixes=('_e', '_s')) \
        .merge(meta[['codigo', 'regiao', 'i', 'j', 'lat', 'alt']], on='codigo')
    fat = {}
    for c in ('pr', 'rs', 'u2'):
        f = np.ones(len(x))
        for mes in range(1, 13):
            sel = (x.data.dt.month == mes).to_numpy()
            if sel.any():
                fm = B.fator_mapa(reg, c, mes)
                f[sel] = np.nan_to_num(fm[x.i.to_numpy()[sel], x.j.to_numpy()[sel]], nan=1.0)
        fat[c] = f

    def eto_fn(y):
        return D6.eto_fao56(y.tmax_s, y.tmin_s, y.ur_s, y.u2_s, y.rs_s, y.lat, y.alt, y.data.dt.dayofyear)
    # influência: quanto cada variável muda com cada correção (onde ela vale)
    base = aplicar(x, [], fat, eto_fn)
    infl = []
    for c, nome in (('pr', 'precipitação'), ('rs', 'radiação solar'), ('u2', 'velocidade do vento a 2 m')):
        y = aplicar(x, [c], fat, eto_fn)
        onde = fat[c] != 1
        mud = {}
        for v in ('chuva', 'rs', 'u2', 'eto'):
            b0, b1 = base[f'{v}_s'][onde], y[f'{v}_s'][onde]
            mud[v] = float(100 * (np.abs(b1 - b0).sum() / max(np.abs(b0).sum(), 1e-9)))
        derivadas = {'pr': ['precipitação efetiva', 'escoamento superficial', 'escoamento subsuperficial',
                            'evapotranspiração real (T2)', 'déficit hídrico', 'transpiração', 'balanço hídrico'],
                     'rs': ['evapotranspiração de referência', 'déficit hídrico', 'teto da evapotranspiração real', 'transpiração'],
                     'u2': ['evapotranspiração de referência', 'déficit hídrico', 'teto da evapotranspiração real']}[c]
        infl.append((nome, mud, derivadas, int(onde.sum())))
    # cascata
    L = ['# D27: cascata das correções da V1.8, da mais influente para a menos (estações do INMET, 2026)', '',
         'Ressalva: estas estações entraram na calibração da V1.8 (D6); o teste mostra a interação entre as correções.', '',
         '## Influência de cada correção (onde ela vale)', '',
         '| Correção | Dias-estação afetados | Precipitação | Radiação solar | Vento a 2 m | Evapotranspiração de referência | Variáveis derivadas que mudam junto |',
         '|---|---|---|---|---|---|---|']
    for nome, mud, der, n in infl:
        L.append(f'| {nome} | {n} | {mud["chuva"]:.1f}% | {mud["rs"]:.1f}% | {mud["u2"]:.1f}% | {mud["eto"]:.1f}% | {len(der)}: {", ".join(der)} |')
    L += ['', '## Cascata (|viés| mensal no Brasil e r diário; tolerância: +3 pontos por região, −0,01 no r)', '',
          '| Passo | O que entra | ' + ' | '.join(MEDIDAS[v] for v in MEDIDAS) + ' | Mantido? |', '|---' * (len(MEDIDAS) + 3) + '|']
    anterior, parou = None, None
    for k, nome, corr in PASSOS:
        y = aplicar(x, corr, fat, eto_fn)
        M = {v: I.metricas(y.assign(**{f'{v}_e': y[f'{v}_e']}), v, f'{v}_s') for v in MEDIDAS if f'{v}_s' in y and f'{v}_e' in y}
        mot = julgar(anterior, M) if anterior else []
        ok = not mot and parou is None
        L.append(f'| {k} | {nome} | ' + ' | '.join(f'{M[v]["Brasil"]:.1f}% / {M[v]["r_diario"]:.2f}' if v in M else '—' for v in MEDIDAS)
                 + f' | {"✅" if ok else "❌ " + "; ".join(mot[:3])} |')
        if mot and parou is None:
            parou = k
        if ok:
            anterior = M
    L += ['', '## Decisão (regras fixadas antes)', '',
          ('**A cascata inteira se mantém**: cada correção, aplicada sobre as anteriores, não piora nenhuma variável medida.'
           if parou is None else f'**A cascata para no passo {parou}**: a correção desse passo piora outra variável além da tolerância (ver a tabela).'), '']
    s = os.path.join(AQUI, 'resultados_d27')
    os.makedirs(s, exist_ok=True)
    open(os.path.join(s, 'CASCATA.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D27_SINTETICO') != '1':
        main()
