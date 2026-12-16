# D39, medida do relevo (pendências 6 e 7 da auditoria de 16/12/2026): SÓ LEITURA no Earth Engine.
# Pedido do responsável (16/12/2026, ~08h25 de Brasília, 11:25:50 UTC): "Pode escrever o código" (cartão "Posso escrever o
# código que mede o relevo do pixel e da estação, sem rodar?"; texto pronto: "Pode escrever, sem rodar, o código só de
# leitura que mede no Earth Engine o relevo do pixel e o relevo da estação, com revisão do decisor-sab antes do commit no
# validacoes-2 e conferência no GitHub. Nada roda, grava no protocolo ou grava no Earth Engine.").
# Este código só MEDE; não escolhe opção nenhuma. As opções e a escolha ficam com o responsável (pendências 6 e 7).
#
# Parte A, relevo do pixel de 0,1° (opções (a) a (d) da pendência 6): a média, em cada pixel de 0,1° do SAB (máscara do
#   SAB_V1), de quatro modelos: GMTED2010_FULL banda mea (média, 7,5″), GMTED2010_FULL banda be75 (7,5″), SRTM 90 m
#   (CGIAR/SRTM90_V4, como o D37 A0) e SRTM 30 m (USGS/SRTMGL1_003, em dois passos: 0,01° e depois 0,1°). Mede a
#   diferença de cada um para a mea (be75 − mea, SRTM90 − mea, SRTM30 − mea), no Brasil inteiro e por classe de altitude
#   da mea (< 500 m, 500 a 1.000 m, ≥ 1.000 m). Base: Xavier et al. 2022, p.10-11 ("average of GMTED2010 height" na célula
#   de 0,1°; o produto de 30″ do autor não está no catálogo do Earth Engine).
# Parte B, relevo da estação (opções (a) a (c) da pendência 7): nas estações do INMET (convencionais do "BDMEP conv.zip",
#   Drive do responsável, só leitura; automáticas de pesquisa/dados/d24/estacoes.csv), a diferença entre a altitude do
#   cadastro e: (a) SRTM 30 m no ponto; (b) SRTM 30 m, média num raio de 500 m; (c) o modelo do pixel de 0,1° (as quatro
#   médias da parte A). Conta as estações com mais de 100 m de diferença (D39 l.58: "mais de 100 m de diferença vai para
#   verificação") e separa por precisão da coordenada (≤ 2 casas decimais, erro de posição de cerca de ±550 m, ou mais).
#
# Saídas (só no repositório): pesquisa/resultados_d39/RELEVO.md, RELEVO_pixel.json e RELEVO_estacoes.csv.
#     python pesquisa/sab_v2/d39_relevo.py              (roda no Earth Engine, só leitura; pela fila, com "pode")
#     python pesquisa/sab_v2/d39_relevo.py sintetico    (teste sintético, sem o Earth Engine)
import glob
import json
import os
import subprocess
import sys
import time
import zipfile
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
sys.path.insert(0, RAIZ)
import sab_pedido as sp  # noqa: E402

SAIDA = os.path.join(PESQ, 'resultados_d39')
CACHE = os.path.join(RAIZ, 'cache_d39_relevo')                 # fora do repositório (o ZIP do Drive não sobe)
ID_ZIP = '1s9GR4uZLngqSViX4yg9kDUHmtrsTIqkA'                   # "BDMEP conv.zip" (pasta SAB INMET do responsável)
DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
LIN_TOTAL = int(round((Y0 - (-34.0)) / DX))                    # 394 linhas de 0,1° (mesmo limite sul do D37 A0)
COL_TOTAL = int(round((-28.5 - X0) / DX))                      # 454 colunas (mesmo limite leste do D37 A0)
FAIXA = 50                                                     # linhas de pixel por consulta da parte A
H0, H1 = -1000, 1000                                           # histograma de 1 m, de −1.000 m a +1.000 m
DIFS = ('be75', 's90', 's30')                                  # cada um menos a mea
CLASSES = {'todas': None, 'abaixo_500m': (-1e9, 500), '500_a_1000m': (500, 1000), 'acima_1000m': (1000, 1e9)}
LIMITE_VERIFICACAO = 100.0                                     # D39 l.58
RAIO = 500                                                     # metros, opção (b) da pendência 7
BRT = timezone(timedelta(hours=-3))
ERROS_DE_TAMANHO = ('memory', 'timed out', 'timeout', 'too many', 'computation time', 'aborted', 'capacity')
LOTE, LOTE_MIN = 250, 10


# ---------------------------------------------------------------- partes sem o Earth Engine (testadas no sintético)
def casas(s):
    """Casas decimais de uma coordenada escrita no cadastro (zeros à direita não contam)."""
    s = str(s).strip().replace(',', '.')
    return len(s.split('.', 1)[1].rstrip('0')) if '.' in s else 0


def resumo_hist(hist, n, soma):
    """Resumo de uma diferença a partir do histograma de 1 m (bordas H0..H1), da contagem e da soma exatas.
    Média exata (soma/n); mediana, percentis e média do módulo pelo centro da classe (erro ≤ 0,5 m)."""
    h = np.asarray(hist, float)
    fora = n - h.sum()                                          # valores fora de −1.000..+1.000 m (ignorados pelo histograma)
    if fora < -0.5:
        raise RuntimeError(f'histograma com mais valores ({h.sum():.0f}) que a contagem ({n})')
    centro = np.arange(H0, H1) + 0.5
    acum = np.cumsum(h)

    def pct(p):
        if h.sum() == 0:
            return float('nan')
        return float(centro[np.searchsorted(acum, p / 100 * h.sum(), side='left')])

    absol = np.abs(centro)
    return {'n': int(n), 'fora_da_faixa': int(round(fora)), 'media_m': float(soma / n) if n else float('nan'),
            'mediana_m': pct(50), 'p5_m': pct(5), 'p95_m': pct(95),
            'media_modulo_m': float((h * absol).sum() / h.sum()) if h.sum() else float('nan'),
            'frac_modulo_acima_50m': float((h[absol > 50].sum() + fora) / n) if n else float('nan'),
            'frac_modulo_acima_100m': float((h[absol > 100].sum() + fora) / n) if n else float('nan')}


def juntar(partes):
    """Soma as faixas (histograma, contagem e soma) de cada classe × diferença."""
    tot = {}
    for p in partes:
        for chave, v in p.items():
            t = tot.setdefault(chave, {'hist': np.zeros(H1 - H0), 'n': 0, 'soma': 0.0})
            t['hist'] += np.asarray(v['hist'], float)
            t['n'] += v['n']
            t['soma'] += v['soma']
    return tot


def resumo_estacoes(d):
    """Diferença (modelo − cadastro) por conjunto, opção do modelo e precisão da coordenada."""
    modelos = {'(a) SRTM 30 m no ponto': 's30_ponto', f'(b) SRTM 30 m, média em {RAIO} m': 's30_raio',
               '(c) pixel 0,1°, GMTED mea': 'mea01', '(c) pixel 0,1°, GMTED be75': 'be7501',
               '(c) pixel 0,1°, SRTM 90 m': 's9001', '(c) pixel 0,1°, SRTM 30 m': 's3001'}
    linhas = []
    for (conj, prec), g in d.assign(prec=np.where(d.casas <= 2, '≤ 2 casas', '> 2 casas')).groupby(['conjunto', 'prec']):
        for nome, col in modelos.items():
            dif = (g[col] - g.alt_cad).dropna()
            linhas.append({'conjunto': conj, 'precisao': prec, 'modelo': nome, 'n': len(dif),
                           'mediana_alt_cad_m': g.loc[dif.index, 'alt_cad'].median(), 'mediana_m': dif.median(), 'mediana_modulo_m': dif.abs().median(),
                           'p95_modulo_m': dif.abs().quantile(0.95) if len(dif) else np.nan,
                           'acima_100m': int((dif.abs() > LIMITE_VERIFICACAO).sum())})
    return pd.DataFrame(linhas)


# ---------------------------------------------------------------- estações
def estacoes():
    """INMET convencionais (cabeçalho dos arquivos do BDMEP) e automáticas (D24), com a coordenada como escrita."""
    out = []
    pasta = os.path.join(CACHE, 'conv')
    if not glob.glob(os.path.join(pasta, '**', 'dados_*_D_*.csv'), recursive=True):
        os.makedirs(pasta, exist_ok=True)
        z = os.path.join(CACHE, 'conv.zip')
        subprocess.run(['curl', '-s', '-L', '-o', z,
                        f'https://drive.usercontent.google.com/download?id={ID_ZIP}&export=download&confirm=t'], check=True)
        with zipfile.ZipFile(z) as zz:
            zz.extractall(pasta)
        os.remove(z)
    for f in sorted(glob.glob(os.path.join(pasta, '**', 'dados_*_D_*.csv'), recursive=True)):
        with open(f, encoding='latin1') as fh:
            cab = [next(fh, '') for _ in range(9)]
        m = {l.split(':', 1)[0].strip(): l.split(':', 1)[1].strip() for l in cab if ':' in l}
        try:
            lat, lon = float(m['Latitude']), float(m['Longitude'])
        except (KeyError, ValueError):
            continue
        alt = pd.to_numeric(m.get('Altitude', ''), errors='coerce')
        out.append({'conjunto': 'INMET convencional', 'codigo': m.get('Codigo Estacao', ''), 'lat': lat, 'lon': lon,
                    'alt_cad': alt, 'casas': min(casas(m['Latitude']), casas(m['Longitude']))})
    a = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype=str)
    for r in a.itertuples():
        out.append({'conjunto': 'INMET automática', 'codigo': r.codigo, 'lat': float(r.lat), 'lon': float(r.lon),
                    'alt_cad': pd.to_numeric(r.alt, errors='coerce'), 'casas': min(casas(r.lat), casas(r.lon))})
    d = pd.DataFrame(out).drop_duplicates(['conjunto', 'codigo'])
    # fora da grade do SAB (mesmo corte do D37 A0): sai da medida
    d['fora_grade'] = (d.lat > Y0) | (d.lat < -34.0) | (d.lon < X0) | (d.lon > -28.5)
    return d.reset_index(drop=True)


# ---------------------------------------------------------------- Earth Engine (só leitura)
def modelos(ee):
    mascara = ee.Image(ee.ImageCollection(sp.SAB).filterDate('2025-06-01', '2025-06-02').first()).select('pr_mm').mask()
    g = ee.Image('USGS/GMTED2010_FULL')
    s90 = ee.Image('CGIAR/SRTM90_V4').select('elevation')
    s30 = ee.Image('USGS/SRTMGL1_003').select('elevation')
    fino = [DX / 10, 0, X0, 0, -DX / 10, Y0]                   # 0,01°, alinhado à grade do SAB

    def media01(img, dois_passos=False):
        if dois_passos:                                         # 1″ → 0,01° (36 × 36) → 0,1° (10 × 10)
            img = img.reduceResolution(ee.Reducer.mean(), maxPixels=65535).reproject(crs=sp.CRS, crsTransform=fino)
        return img.reduceResolution(ee.Reducer.mean(), maxPixels=65535).reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM)

    m01 = ee.Image.cat([media01(g.select('mea')).rename('mea01'), media01(g.select('be75')).rename('be7501'),
                        media01(s90).rename('s9001'), media01(s30, True).rename('s3001')]).updateMask(mascara)
    return s30, m01, mascara


def faixa_retangulo(ee, l0, l1):
    return ee.Geometry.Rectangle([X0, Y0 - l1 * DX, X0 + COL_TOTAL * DX, Y0 - l0 * DX], 'EPSG:4326', False)


def parte_a(ee, m01, mascara):
    """Uma consulta por faixa, com as 4 classes e as 3 diferenças juntas (12 bandas), mais a altitude média (mea) de cada
    classe e a máscara do SAB. Conferência: a contagem da máscara, somada faixa a faixa, tem de dar a contagem do
    retângulo inteiro (consulta barata, sem os modelos de relevo)."""
    mea = m01.select('mea01')
    bandas = []
    for cl, lim in CLASSES.items():
        sel = None if lim is None else mea.gte(lim[0]).And(mea.lt(lim[1]))
        for b, col in (('be75', 'be7501'), ('s90', 's9001'), ('s30', 's3001')):
            x = m01.select(col).subtract(mea)
            bandas.append((x if sel is None else x.updateMask(sel)).rename(f'{cl}__{b}'))
        bandas.append((mea if sel is None else mea.updateMask(sel)).rename(f'{cl}__alt'))
    msk = ee.Image(1).updateMask(mascara).rename('msk')
    img = ee.Image.cat(bandas + [msk])
    # sem peso pela fração do pixel (a máscara da média de 0,1° pode ser fracionária no litoral): histograma, contagem e
    # soma contam cada pixel uma vez, iguais entre si
    red = ee.Reducer.fixedHistogram(H0, H1, H1 - H0).combine(ee.Reducer.count(), sharedInputs=True) \
        .combine(ee.Reducer.sum(), sharedInputs=True).unweighted()

    def consulta(l0, l1):
        r = img.reduceRegion(reducer=red, geometry=faixa_retangulo(ee, l0, l1), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                             maxPixels=1e9, tileScale=16).getInfo()
        res = {'msk': {'hist': np.zeros(H1 - H0), 'n': int(r.get('msk_count') or 0), 'soma': 0.0}}
        for cl in CLASSES:
            for b in DIFS + ('alt',):
                h = r.get(f'{cl}__{b}_histogram') or []
                res[f'{cl}|{b}'] = {'hist': np.array([x[1] for x in h]) if (h and b != 'alt') else np.zeros(H1 - H0),
                                    'n': int(r.get(f'{cl}__{b}_count') or 0),
                                    'soma': float(r.get(f'{cl}__{b}_sum') or 0.0)}
        return res

    partes = em_faixas(consulta, 0, LIN_TOTAL)
    tot = juntar(partes)
    inteiro = msk.reduceRegion(reducer=ee.Reducer.count().unweighted(), geometry=faixa_retangulo(ee, 0, LIN_TOTAL),
                               crs=sp.CRS, crsTransform=sp.TRANSFORM, maxPixels=1e9, tileScale=16).getInfo()
    conferir_faixas(tot, int(inteiro['msk']))
    return tot


def conferir_faixas(tot, n_inteiro):
    """Nenhum pixel a menos ou repetido entre as faixas; nenhuma diferença com mais pixels que a máscara do SAB."""
    if tot['msk']['n'] != n_inteiro:
        raise RuntimeError(f'faixas não conferem: {tot["msk"]["n"]} pixels pela soma das faixas, {n_inteiro} no retângulo')
    for b in DIFS:
        if tot[f'todas|{b}']['n'] > n_inteiro or tot[f'todas|{b}']['n'] == 0:
            raise RuntimeError(f'{b}: {tot[f"todas|{b}"]["n"]} pixels para {n_inteiro} da máscara')
        if sum(tot[f'{cl}|{b}']['n'] for cl in CLASSES if cl != 'todas') != tot[f'todas|{b}']['n']:
            raise RuntimeError(f'{b}: as classes de altitude não somam o total')
    print(f'   conferência das faixas: {n_inteiro} pixels da máscara do SAB, iguais à soma das faixas', flush=True)


def em_faixas(consulta, l0, l1):
    """Faixas de FAIXA linhas; se uma estourar memória ou tempo, é partida ao meio (até 2 linhas)."""
    def pedir(a, b):
        for k in range(3):
            try:
                return [consulta(a, b)]
            except Exception as x:  # noqa: BLE001
                msg = str(x).lower()
                if any(t in msg for t in ERROS_DE_TAMANHO) and b - a > 2:
                    meio = (a + b) // 2
                    print(f'   faixa {a}-{b} grande demais ({str(x)[:60]}): partida em 2', flush=True)
                    return pedir(a, meio) + pedir(meio, b)
                if any(t in msg for t in ERROS_DE_TAMANHO + ('503', '500', 'unavailable', 'quota')) and k < 2:
                    time.sleep(30 * (k + 1))
                    continue
                raise
        raise RuntimeError('faixa sem resposta')

    partes = []
    for a in range(l0, l1, FAIXA):
        partes += pedir(a, min(a + FAIXA, l1))
        print(f'   Earth Engine, parte A: linhas {a} a {min(a + FAIXA, l1)} de {l1}', flush=True)
    return partes


def parte_b(ee, d, s30, m01):
    d = d[~d.fora_grade].reset_index(drop=True)

    def fc(lote, raio=0):
        fs = [ee.Feature(ee.Geometry.Point([r.lon, r.lat]), {'k': int(i)}) for i, r in lote.iterrows()]
        col = ee.FeatureCollection(fs)
        return col.map(lambda f: f.buffer(raio)) if raio else col

    def ler(img, col, red, **kw):
        # imagem de uma banda só: o reduceRegions grava com o nome do redutor (sab_pedido.py l.40-43); setOutputs fixa 'v'
        return {f['properties']['k']: f['properties'].get('v')
                for f in img.reduceRegions(collection=col, reducer=red.setOutputs(['v']), tileScale=16,
                                           **kw).getInfo()['features']}

    out = []
    for k in range(0, len(d), LOTE):
        lote = d.iloc[k:k + LOTE]
        p30 = ler(s30, fc(lote), ee.Reducer.first())             # sem crs nem scale: a projeção nativa do SRTM (1″)
        r30 = ler(s30, fc(lote, RAIO), ee.Reducer.mean())
        px = {f['properties']['k']: f['properties'] for f in
              m01.reduceRegions(collection=fc(lote), reducer=ee.Reducer.first(), crs=sp.CRS, crsTransform=sp.TRANSFORM,
                                tileScale=16).getInfo()['features']}
        for i in lote.index:
            out.append({'i': i, 's30_ponto': p30.get(i), 's30_raio': r30.get(i),
                        **{c: px.get(i, {}).get(c) for c in ('mea01', 'be7501', 's9001', 's3001')}})
        print(f'   Earth Engine, parte B: {min(k + LOTE, len(d))} de {len(d)} estações', flush=True)
    e = pd.DataFrame(out).set_index('i')
    if len(e) != len(d) or e.index.duplicated().any():
        raise RuntimeError(f'estações não conferem: {len(e)} de volta para {len(d)} pedidas')
    print(f'   conferência das estações: {len(e)} estações, cada uma exatamente uma vez', flush=True)
    e = e.astype(float)
    conferir_vazios(e)
    return d.join(e)


def conferir_vazios(e, limite=0.05):
    """Para o programa se uma coluna de modelo voltar vazia em mais de 5% das estações (erro de leitura, não do relevo;
    o mar no litoral explica poucas). Os vazios de cada coluna vão para o relatório."""
    for c in ('s30_ponto', 's30_raio', 'mea01', 'be7501', 's9001', 's3001'):
        vaz = int(e[c].isna().sum())
        if vaz > limite * len(e):
            raise RuntimeError(f'{c}: {vaz} de {len(e)} estações sem valor (mais de {100 * limite:.0f}%)')


# ---------------------------------------------------------------- relatório
def br(x, f='.1f'):
    """Número no formato brasileiro (vírgula decimal, ponto de milhar)."""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return '—'
    return format(x, f.replace('d', ',d') if f.endswith('d') else f.replace('.', ',.')).replace(',', '_') \
        .replace('.', ',').replace('_', '.')


def relatorio(tot, est):
    os.makedirs(SAIDA, exist_ok=True)
    res = {ch: resumo_hist(v['hist'], v['n'], v['soma']) for ch, v in tot.items() if not ch.endswith(('|alt', 'msk'))}
    json.dump(res, open(os.path.join(SAIDA, 'RELEVO_pixel.json'), 'w'), ensure_ascii=False, indent=1)
    est.to_csv(os.path.join(SAIDA, 'RELEVO_estacoes.csv'), index=False)
    re_ = resumo_estacoes(est)
    nomes = {'be75': 'GMTED be75 − mea', 's90': 'SRTM 90 m − mea', 's30': 'SRTM 30 m − mea'}
    L = [f'# D39: medida do relevo do pixel e da estação (só leitura; {datetime.now(BRT):%d/%m/%Y %H:%M} de Brasília)', '',
         'Só medida: nenhuma opção é escolhida aqui (pendências 6 e 7 da auditoria de 16/12/2026; a escolha é do responsável). '
         'As classes de altitude e o corte de 50 m são só descritivos, não estão no protocolo e não são régua; o único corte '
         'do protocolo é o de 100 m da altitude da estação (D39 l.58).', '',
         '## Parte A: relevo do pixel de 0,1° (diferença para a média da banda mea do GMTED2010_FULL)', '',
         f'Pixels da máscara do SAB: {br(tot["msk"]["n"], "d")}.', '',
         '| Classe de altitude (mea) | Altitude média (mea, m) | Diferença | Pixels | Média (m) | Mediana (m) | P5 (m) | P95 (m) '
         '| Média do módulo (m) | Módulo > 50 m | Módulo > 100 m | Fora de ±1.000 m |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for cl in CLASSES:
        alt = tot[f'{cl}|alt']
        alt_m = alt['soma'] / alt['n'] if alt['n'] else float('nan')
        for b in DIFS:
            r = res[f'{cl}|{b}']
            n50 = int(round(r['frac_modulo_acima_50m'] * r['n'])) if r['n'] else 0
            n100 = int(round(r['frac_modulo_acima_100m'] * r['n'])) if r['n'] else 0
            L.append(f'| {cl} | {br(alt_m, ".0f")} | {nomes[b]} | {br(r["n"], "d")} | {br(r["media_m"], "+.1f")} | '
                     f'{br(r["mediana_m"], "+.1f")} | {br(r["p5_m"], "+.1f")} | {br(r["p95_m"], "+.1f")} | '
                     f'{br(r["media_modulo_m"])} | {br(n50, "d")} ({br(100 * r["frac_modulo_acima_50m"])}%) | '
                     f'{br(n100, "d")} ({br(100 * r["frac_modulo_acima_100m"])}%) | {br(r["fora_da_faixa"], "d")} |')
    L += ['', 'A média é exata (pela soma); mediana, percentis e média do módulo saem do histograma de 1 m (erro ≤ 0,5 m) e '
          'não incluem os valores fora de −1.000 a +1.000 m (coluna própria); esses contam no "módulo > 50 m" e no "> 100 m".',
          'No litoral, o SRTM tem o mar mascarado e o GMTED pode não ter: a diferença nos pixels da costa mistura relevo e '
          'máscara do mar (não conferido).', '',
          '## Parte B: relevo da estação (modelo − altitude do cadastro)', '',
          f'Estações fora da grade do SAB: {int(est.fora_grade.sum())} (fora da medida). '
          f'Sem altitude no cadastro: {int(est.alt_cad.isna().sum())}. Sem valor do modelo, por coluna: '
          + ', '.join(f'{c} {int(est.loc[~est.fora_grade, c].isna().sum())}'
                      for c in ('s30_ponto', 's30_raio', 'mea01', 'be7501', 's9001', 's3001')) + '.', '',
          '| Conjunto | Coordenada | Modelo | Estações | Altitude do cadastro (mediana, m) | Diferença (mediana, m) '
          '| Módulo (mediana, m) | Módulo (P95, m) | Módulo > 100 m (D39 l.58) |', '|---|---|---|---|---|---|---|---|---|']
    for r in re_.itertuples():
        L.append(f'| {r.conjunto} | {r.precisao} | {r.modelo} | {r.n} | {br(r.mediana_alt_cad_m, ".0f")} | '
                 f'{br(r.mediana_m, "+.1f")} | {br(r.mediana_modulo_m)} | {br(r.p95_modulo_m)} | '
                 f'{r.acima_100m} ({br(100 * r.acima_100m / max(r.n, 1))}%) |')
    open(os.path.join(SAIDA, 'RELEVO.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


# ---------------------------------------------------------------- teste sintético (sem o Earth Engine)
def sintetico():
    ok = True

    def conf(nome, cond):
        nonlocal ok
        ok &= bool(cond)
        print(f'   {"✅" if cond else "❌"} {nome}', flush=True)

    conf('casas: "-15.78944444" tem 8', casas('-15.78944444') == 8)
    conf('casas: "-15.50" tem 1 (zero à direita não conta)', casas('-15.50') == 1)
    conf('casas: "-47" tem 0', casas('-47') == 0)
    # histograma: 3 valores, −2,5 m, +0,5 m e +150,2 m, e um fora da faixa (+1.500 m)
    vals = np.array([-2.5, 0.5, 150.2])
    h = np.histogram(vals, bins=np.arange(H0, H1 + 1))[0]
    r = resumo_hist(h, 4, vals.sum() + 1500)
    conf('média exata pela soma: (−2,5 + 0,5 + 150,2 + 1.500)/4 = 412,05 m', abs(r['media_m'] - 412.05) < 1e-9)
    conf('fora da faixa: 1', r['fora_da_faixa'] == 1)
    conf('mediana (dos 3 da faixa) pelo centro da classe: +0,5 m', r['mediana_m'] == 0.5)
    conf('módulo > 100 m: 2 de 4 (150,2 e o de fora)', abs(r['frac_modulo_acima_100m'] - 0.5) < 1e-12)
    # juntar faixas: a soma de duas faixas é igual à conta de uma só
    a = {'todas|s30': {'hist': h, 'n': 4, 'soma': 1648.2}}
    t = juntar([a, a])['todas|s30']
    conf('juntar: n e soma dobram, histograma soma', t['n'] == 8 and abs(t['soma'] - 3296.4) < 1e-9 and t['hist'].sum() == 6)
    # em_faixas: uma consulta que estoura memória acima de 20 linhas é partida até caber, sem perder nem repetir linhas
    vistas = []

    def falsa(l0, l1):
        if l1 - l0 > 20:
            raise RuntimeError('User memory limit exceeded')
        vistas.extend(range(l0, l1))
        return {'todas|s30': {'hist': np.zeros(H1 - H0), 'n': l1 - l0, 'soma': 0.0}}
    p = em_faixas(falsa, 0, LIN_TOTAL)
    conf(f'em_faixas: {LIN_TOTAL} linhas, cada uma exatamente uma vez', sorted(vistas) == list(range(LIN_TOTAL)))
    conf('em_faixas: soma das contagens = linhas', juntar(p)['todas|s30']['n'] == LIN_TOTAL)
    # resumo das estações: 2 estações, uma com 120 m de diferença no SRTM 30 m
    d = pd.DataFrame({'conjunto': ['X', 'X'], 'casas': [2, 2], 'alt_cad': [100.0, 200.0], 's30_ponto': [220.0, 190.0],
                      's30_raio': [100.0, 200.0], 'mea01': [np.nan, 200.0], 'be7501': [100.0, 200.0],
                      's9001': [100.0, 200.0], 's3001': [100.0, 200.0]})
    rs = resumo_estacoes(d).set_index('modelo')
    conf('estações: SRTM 30 m no ponto, 1 acima de 100 m', rs.loc['(a) SRTM 30 m no ponto', 'acima_100m'] == 1)
    conf('estações: mediana do módulo (120 e 10) = 65 m', rs.loc['(a) SRTM 30 m no ponto', 'mediana_modulo_m'] == 65)
    conf('estações: valor ausente no modelo não entra (n = 1)', rs.loc['(c) pixel 0,1°, GMTED mea', 'n'] == 1)
    conf(f'grade: {LIN_TOTAL} linhas e {COL_TOTAL} colunas', (LIN_TOTAL, COL_TOTAL) == (394, 454))

    def falha(f, *a):
        try:
            f(*a)
            return False
        except RuntimeError:
            return True
    conf('histograma com mais valores que a contagem: para', falha(resumo_hist, h, 2, 0.0))
    # conferência das faixas: máscara 10 pixels; diferenças com 9; classes somando o total
    z = np.zeros(H1 - H0)
    tt = {'msk': {'hist': z, 'n': 10, 'soma': 0.0}}
    for b in DIFS:
        tt[f'todas|{b}'] = {'hist': z, 'n': 9, 'soma': 0.0}
        for cl, n in (('abaixo_500m', 5), ('500_a_1000m', 3), ('acima_1000m', 1)):
            tt[f'{cl}|{b}'] = {'hist': z, 'n': n, 'soma': 0.0}
    conf('conferir_faixas: soma certa passa', not falha(conferir_faixas, tt, 10))
    conf('conferir_faixas: pixel faltando ou repetido para', falha(conferir_faixas, tt, 11))
    tt['todas|s30']['n'] = 0
    conf('conferir_faixas: diferença vazia para', falha(conferir_faixas, tt, 10))
    # conferência de vazios: a coluna que volta toda vazia (erro do nome da propriedade) para o programa
    e = pd.DataFrame({c: [1.0] * 40 for c in ('s30_ponto', 's30_raio', 'mea01', 'be7501', 's9001', 's3001')})
    conf('conferir_vazios: sem vazio passa', not falha(conferir_vazios, e))
    e.loc[0, 's30_ponto'] = np.nan
    conf('conferir_vazios: 1 de 40 vazia (mar no litoral) passa', not falha(conferir_vazios, e))
    e['s30_raio'] = np.nan
    conf('conferir_vazios: coluna toda vazia para', falha(conferir_vazios, e))
    # relatório de ponta a ponta numa pasta temporária (não grava no repositório)
    import tempfile
    global SAIDA
    guarda, SAIDA = SAIDA, tempfile.mkdtemp()
    try:
        for b in DIFS:
            for cl in CLASSES:
                tt[f'{cl}|{b}'] = {'hist': h, 'n': 4, 'soma': vals.sum() + 1500}
        for cl in CLASSES:
            tt[f'{cl}|alt'] = {'hist': z, 'n': 4, 'soma': 2000.0}
        d2 = d.assign(fora_grade=False, codigo=['1', '2'])
        relatorio(tt, d2)
        md = open(os.path.join(SAIDA, 'RELEVO.md')).read()
        conf('relatório: tabela da parte A com altitude média 500 m e 1 fora da faixa', '| todas | 500 | GMTED be75 − mea | 4 |' in md
             and md.count('| 1 |') >= 9)
        conf('relatório: parte B com a altitude do cadastro (mediana 150 m)', '| X | ≤ 2 casas | (a) SRTM 30 m no ponto | 2 | 150 |' in md)
    finally:
        SAIDA = guarda
    print('TESTE SINTÉTICO:', 'passou' if ok else 'FALHOU', flush=True)
    return ok


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'sintetico':
        sys.exit(0 if sintetico() else 1)
    if not sintetico():
        sys.exit(1)
    import ee
    ee.Initialize(project=sp.PROJETO)
    s30, m01, mascara = modelos(ee)
    est = estacoes()
    print(f'   estações: {len(est)} ({est.conjunto.value_counts().to_dict()})', flush=True)
    tot = parte_a(ee, m01, mascara)
    os.makedirs(SAIDA, exist_ok=True)                           # guarda a parte A antes da B (não se perde se a B falhar)
    json.dump({ch: resumo_hist(v['hist'], v['n'], v['soma']) for ch, v in tot.items() if not ch.endswith(('|alt', 'msk'))},
              open(os.path.join(SAIDA, 'RELEVO_pixel.json'), 'w'), ensure_ascii=False, indent=1)
    est = pd.concat([parte_b(ee, est, s30, m01), est[est.fora_grade]], ignore_index=True)
    relatorio(tot, est)


if __name__ == '__main__':
    main()
