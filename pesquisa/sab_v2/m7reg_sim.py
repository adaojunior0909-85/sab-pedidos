# ESCOAMENTO POR REGIÃO (M7reg, emenda 7 do D35) NA GRADE INTEIRA, NO SAB_SIM (área de teste).
# Pedido do responsável (04/12/2026 21h26, Brasília): "pode usar o escoamento por regiao". O M7reg passou na emenda 7
# (922 pixels de 2026, `pesquisa/resultados_sab_v2/E7_LOCAL.md`): Norte e Sul com o M2g (M2 limitado à precipitação do
# mês, com recuo para o M0 no pixel que passa do limite ou é cortado em mais de 20% dos meses), Centro-Oeste e Sudeste
# com o M2s (metade do fator do M2, limitado à precipitação), Nordeste no M0 (sem mudança).
#
# O M2 é o modelo do D12 treinado com a vazão dos rios (CAMELS 1961–2018; `d12_treino.m2`, 300 árvores). Para rodar na
# grade inteira, as árvores vão para o Earth Engine como `ee.Classifier.decisionTreeEnsemble` (mesmos cortes e folhas)
# e as 26 entradas do núcleo do D12 são montadas por pixel no Earth Engine com a mesma conta de `m2_pixels.py`.
# Partes (uma por argumento; cada uma conferida antes da seguinte):
#   arvores  (local, sem Earth Engine) treina o M2, converte as árvores para texto e confere que o texto, lido de novo
#            por um avaliador próprio, dá a MESMA previsão do sklearn nos pixel-meses de 2025 dos 922 pixels
#            (|diferença| ≤ 1e-6). Saída: m7reg/arvores.json.
#   sonda    (Earth Engine, só leitura) o conjunto de árvores devolve a média ou a soma das árvores? Duas árvores de
#            folha 1 e 3 numa imagem constante: 2 = média, 4 = soma. Guarda em m7reg/sonda.json.
#   conferir (Earth Engine, só leitura) entradas e ln do fator montados no Earth Engine nos 922 pixels, 2025 (jan, abr,
#            jul e out; um pedido por pixel-mês)
#            (dias que a gravação da V1.8 não mudou), contra a conta local (`m2_pixels` + sklearn). Passa se a mediana
#            de |Δ ln fator| ≤ 0,02 e o p95 ≤ 0,10 (o Earth Engine lê em float32 e as entradas fixas do lugar são
#            médias em grade um pouco diferente). Saída: m7reg/CONFERENCIA_PIXELS.md.
#   asset    (Earth Engine, grava SÓ em SAB_SIM/M7REG_2026) [07/12: 5 pedaços por mês, um por região, M7REG_2026_MM_N|NE|
#            CO|SE|S, conferidos em m7reg/CONFERENCIA_PEDACOS.md] uma imagem por mês de 2026 (jan a nov) com as bandas
#            m0_total, m2_ln_fator, m7reg (mm/mês), fator (m7reg/m0_total) e regra (0 = M0, 1 = M2g, 2 = M2g recuado
#            para o M0, 3 = M2s). Nome novo: nada é sobrescrito; o SAB_V1 e o SAB_V2 não são tocados.
#   relatorio (Earth Engine, só leitura) médias por região do M0 e do M7reg em 2026 no asset; confere com a tabela da
#            emenda 7 (mesma direção da mudança por região). Saída: pesquisa/resultados_sab_v2/M7REG_SIM.md.
#     python pesquisa/sab_v2/m7reg_sim.py arvores|sonda|conferir|asset|relatorio
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento'), os.path.join(PESQ, 'cascata')):
    sys.path.insert(0, p)
SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
PASTA = os.path.join(SAIDA, 'm7reg')
PIX = os.path.join(SAIDA, 'm2_pixels')
BRT = timezone(timedelta(hours=-3))
PROJETO = 'clima-492922'
SIM = f'projects/{PROJETO}/assets/SAB_SIM'
DESTINO = f'{SIM}/M7REG_2026'
LIM = float(np.log(4))
REGRA = {'Norte': 'M2g', 'Sul': 'M2g', 'Centro-Oeste': 'M2s', 'Sudeste': 'M2s', 'Nordeste': 'M0'}
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
MESES_2026 = list(range(1, 12))
ANO_CONF = 2025
# [05/12] um pedido por pixel-mês: 4 meses (um por estação do ano) × 922 pixels = 3.688 pedidos, fixado antes de rodar
MESES_CONF = [1, 4, 7, 10]
TOL_MED, TOL_P95 = 0.02, 0.10


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


# ================================================================ árvores (partes puras, testadas em testes/)
def modelo():
    import d12_tabela as T
    import d12_treino as TR
    cam = T.montar()
    X = T.entradas(cam, 'nucleo')
    com = cam[cam.alvo.notna() & (cam.ano <= 2018)]
    return TR.m2().fit(com[X].to_numpy(float), com.alvo.to_numpy()), X


def num(x):
    # repr: o double inteiro (cortes iguais a valores dos dados precisam do mesmo lado do <=); sem notação 1e-05
    s = repr(float(x))
    return s if 'e' not in s else f'{float(x):.20f}'.rstrip('0').rstrip('.')


def arvore_texto(nodes, X, escala=1.0):
    """Uma árvore do HistGradientBoosting no formato do ee.Classifier.decisionTree (nós 1, 2k, 2k+1).
    'escala' multiplica as folhas (o conjunto do Earth Engine tira a média das árvores; ver a parte 'sonda')."""
    L = []

    def anda(i, k, nivel, cond):
        nd = nodes[i]
        pre = '  ' * nivel + f'{k}) ' + cond
        if nd['is_leaf']:
            L.append(f'{pre} 0 0 {num(nd["value"] * escala)} *')
            return
        L.append(f'{pre} 0 0 0')
        f, t = X[int(nd['feature_idx'])], nd['num_threshold']
        anda(int(nd['left']), 2 * k, nivel + 1, f'{f}<={num(t)}')
        anda(int(nd['right']), 2 * k + 1, nivel + 1, f'{f}>{num(t)}')

    anda(0, 1, 0, 'root')
    return '\n'.join(L)


def ler_texto(txt):
    """Avaliador próprio do texto (para conferir a conversão sem o Earth Engine): devolve f(linha_dict) -> folha."""
    nos = {}
    for ln in txt.splitlines():
        s = ln.strip()
        k, resto = s.split(') ', 1)
        partes = resto.split(' ')
        cond, folha = partes[0], s.endswith('*')
        val = float(partes[3])
        nos[int(k)] = (cond, val, folha)

    def f(x):
        k = 1
        while not nos[k][2]:
            esq = nos[2 * k][0]
            nome, t = esq.split('<=')
            k = 2 * k if x[nome] <= float(t) else 2 * k + 1
        return nos[k][1]
    return f


def arvores(mod, X, escala=1.0):
    return [arvore_texto(p[0].nodes, X, escala) for p in mod._predictors]


def base(mod):
    return float(np.ravel(mod._baseline_prediction)[0])


def entradas_locais(ano):
    """As 26 entradas do núcleo nos 922 pixels (conta do m2_pixels.py) para os meses de 'ano'."""
    import glob
    import m2_pixels as MP
    d = pd.concat([pd.read_csv(x) for x in sorted(glob.glob(os.path.join(PIX, 'mensal', '*.csv.gz')))], ignore_index=True)
    est = pd.read_csv(os.path.join(PIX, 'estaticos.csv'))
    arq_u = os.path.join(PIX, 'uso_terra.csv.gz')
    uso = pd.read_csv(arq_u) if os.path.exists(arq_u) else None
    d = MP.montar_pixels(d, est, uso)
    return d[(d.ano == ano) & (d.m0_total > 0)].copy()


def parte_arvores():
    os.makedirs(PASTA, exist_ok=True)
    mod, X = modelo()
    txt = arvores(mod, X)
    te = entradas_locais(ANO_CONF)
    for c in X:
        if c not in te.columns:
            te[c] = np.nan
    te = te.dropna(subset=X)
    sk = mod.predict(te[X].to_numpy(float))
    fs = [ler_texto(t) for t in txt]
    linhas = te[X].to_dict('records')
    meu = np.array([base(mod) + sum(f(x) for f in fs) for x in linhas])
    dif = float(np.max(np.abs(meu - sk)))
    ok = dif <= 1e-6
    json.dump({'X': X, 'base': base(mod), 'n': len(txt), 'arvores': txt, 'conferencia_max_dif': dif,
               'pixel_meses': len(te), 'quando': agora()}, open(os.path.join(PASTA, 'arvores.json'), 'w'))
    te.assign(ln_local=np.clip(sk, -LIM, LIM))[['id', 'ano', 'mes', 'ln_local'] + X].round(6) \
        .to_csv(os.path.join(PASTA, f'local_{ANO_CONF}.csv'), index=False)
    print(f'{len(txt)} árvores; base {base(mod):.6f}; {len(te)} pixel-meses de {ANO_CONF}; '
          f'maior |texto − sklearn| = {dif:.2e} -> {"ok" if ok else "NÃO BATE"}', flush=True)
    return 0 if ok else 1


# ================================================================ Earth Engine
def iniciar(so_leitura=True):
    import ee
    import sab_pedido as sp
    try:
        ee.Initialize(project=sp.PROJETO)
    except Exception:  # noqa: BLE001
        pass
    if so_leitura:                                  # trava: sonda, conferir e relatorio não gravam nada

        def _bloqueado(*a, **k):
            raise RuntimeError('parte de somente leitura: gravação bloqueada')
        ee.batch.Task.start = _bloqueado
        ee.data.createAsset = _bloqueado
        ee.data.deleteAsset = _bloqueado
    return ee, sp


def destino_ok(asset_id):
    if not asset_id.startswith(DESTINO):
        raise RuntimeError(f'destino recusado (fora de {DESTINO}): {asset_id}')
    return asset_id


def classificador(ee, arv, escala):
    txt = arvores_escaladas(arv, escala)
    return ee.Classifier.decisionTreeEnsemble(txt).setOutputMode('REGRESSION')


def arvores_escaladas(arv, escala):
    if escala == 1.0:
        return arv['arvores']
    out = []
    for t in arv['arvores']:
        L = []
        for ln in t.splitlines():
            if ln.rstrip().endswith('*'):
                partes = ln.rstrip()[:-1].rstrip().split(' ')
                partes[-1] = num(float(partes[-1]) * escala)
                ln = ' '.join(partes) + ' *'
            L.append(ln)
        out.append('\n'.join(L))
    return out


def parte_sonda():
    """[05/12] 1ª sonda: o conjunto [folha 1, folha 3] devolveu 1 (nem média nem soma: votação?). Agora três provas:
    uma árvore só com folha fracionária (0,37), o conjunto [1; 3; 3,5] e o conjunto [0,37; 0,5]. Modo escolhido:
    'media' ou 'soma' se o conjunto fizer a conta; senão 'individual' (soma de uma classificação por árvore), se a
    árvore só devolver a folha exata."""
    ee, _ = iniciar()

    def arv(v):
        return f'1) root 0 0 0\n  2) x<=0.5 0 0 {v} *\n  3) x>0.5 0 0 {v} *'

    def valor(c):
        img = ee.Image.constant(0).rename('x').toFloat().classify(c)
        v = img.reduceRegion(ee.Reducer.first(), ee.Geometry.Point([-50, -15]), 1000).getInfo()
        return list(v.values())[0]
    um = valor(ee.Classifier.decisionTree(arv(0.37)).setOutputMode('REGRESSION'))
    tres = valor(ee.Classifier.decisionTreeEnsemble([arv(1), arv(3), arv(3.5)]).setOutputMode('REGRESSION'))
    frac = valor(ee.Classifier.decisionTreeEnsemble([arv(0.37), arv(0.5)]).setOutputMode('REGRESSION'))
    perto = lambda a, b: a is not None and abs(a - b) < 1e-5  # noqa: E731
    if perto(tres, 2.5) and perto(frac, 0.435):
        modo = 'media'
    elif perto(tres, 7.5) and perto(frac, 0.87):
        modo = 'soma'
    elif perto(um, 0.37):
        modo = 'individual'
    else:
        modo = f'outro (árvore {um}, conjunto {tres}, {frac})'
    os.makedirs(PASTA, exist_ok=True)
    json.dump({'arvore_0_37': um, 'conjunto_1_3_3_5': tres, 'conjunto_0_37_0_5': frac, 'modo': modo, 'quando': agora()},
              open(os.path.join(PASTA, 'sonda.json'), 'w'))
    print(f'sonda: árvore 0,37 -> {um}; conjunto [1; 3; 3,5] -> {tres}; [0,37; 0,5] -> {frac}: modo {modo}', flush=True)
    return 0 if modo in ('media', 'soma', 'individual') else 1


def modo_da_sonda():
    return json.load(open(os.path.join(PASTA, 'sonda.json')))['modo']


def escala_da_sonda(n):
    return float(n) if modo_da_sonda() == 'media' else 1.0


def grade(ee, sp, img, red=None, passo=None):
    """Leva uma imagem fina para a grade do SAB (média), passando por 'passo' metros (como o reduceRegions das bacias)."""
    red = red or ee.Reducer.mean()
    if passo:
        img = img.reproject(crs='EPSG:4326', scale=passo)
    return img.reduceResolution(red, maxPixels=4096).reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM)


def estaticos(ee, sp):
    import d12_estaticos as S
    img = ee.Image.cat([f() for _, f in S.fontes()]).select(['altitude_m', 'declividade_graus', 'areia_0cm', 'argila_0cm'])
    return grade(ee, sp, img, passo=1000)


def uso(ee, sp, ano):
    import d12_estaticos as S
    for aid in S.MAPBIOMAS:
        try:
            mb = ee.Image(aid)
            nomes = mb.bandNames().getInfo()
            break
        except Exception:  # noqa: BLE001
            continue
    anos = sorted(int(b.split('_')[-1]) for b in nomes)
    a = min(max(ano, anos[0]), anos[-1])
    cls = mb.select(f'classification_{a}')
    img = ee.Image.cat([cls.remap(S.CLASSES[k], [1] * len(S.CLASSES[k]), 0).rename(k)
                        for k in ('floresta', 'lavoura', 'pasto', 'urbano_solo')]).toFloat()
    return grade(ee, sp, img, passo=300)


def aridez(ee, sp):
    """Precipitação média anual / ETo média anual, 1991–2020 (como o m2_pixels: médias mensais × 12, ETo ≥ 1)."""
    import escoamento_camels as ec
    col = ee.ImageCollection(sp.SAB).filterDate('1991-01-01', '2021-01-01').map(
        lambda i: ec.padronizar(i).select(['pr_mm', 'et_potencial']))
    s = col.sum().divide(30)
    return s.select('pr_mm').divide(s.select('et_potencial').max(1)).rename('aridez')


def mes(ee, ano, m):
    import d12_extrair as E
    return E.imagem_do_mes(ano, m).select(['chuva', 'eto', 'et_real', 'tmax', 'tmin', 'solo_0_5', 'solo_0_100',
                                            'era5_esc_sup', 'era5_esc_sub', 'm0_sup', 'm0_total'])


def anterior(ano, m, k):
    t = ano * 12 + (m - 1) - k
    return t // 12, t % 12 + 1


def pct(ee, alvo, serie):
    """rank(pct=True) do pandas (empates pela média) do valor do pixel entre os valores do mesmo mês nos anos."""
    menor = ee.ImageCollection(serie).map(lambda i: ee.Image(i).lt(alvo)).sum()
    igual = ee.ImageCollection(serie).map(lambda i: ee.Image(i).eq(alvo)).sum()
    n = ee.ImageCollection(serie).map(lambda i: ee.Image(i).mask().gt(0)).sum()
    return menor.add(igual.add(1).divide(2)).divide(n)


def entradas_ee(ee, sp, ano, m, fixos, anos_serie):
    cur = mes(ee, ano, m)
    prev = [mes(ee, *anterior(ano, m, k)).select('chuva') for k in range(1, 7)]
    chuva_m1 = prev[0]
    chuva_m3 = prev[0].add(prev[1]).add(prev[2])
    chuva_m6 = chuva_m3.add(prev[3]).add(prev[4]).add(prev[5])
    ser = [mes(ee, a, m) for a in anos_serie]
    # o p_antecedente (rank da chuva_m3) não entra no núcleo; o p_chuva e o p_solo sim
    p_chuva = pct(ee, cur.select('chuva'), [s.select('chuva') for s in ser])
    p_solo = pct(ee, cur.select('solo_0_100'), [s.select('solo_0_100') for s in ser])
    k3 = cur.select('m0_sup').divide(cur.select('chuva').max(0.1))
    sen, cos = np.sin(2 * np.pi * m / 12), np.cos(2 * np.pi * m / 12)
    return ee.Image.cat([
        cur.select(['chuva']), chuva_m1.rename('chuva_m1'), chuva_m3.rename('chuva_m3'), chuva_m6.rename('chuva_m6'),
        p_chuva.rename('p_chuva'), cur.select(['solo_0_5', 'solo_0_100']), p_solo.rename('p_solo'),
        cur.select(['eto', 'et_real', 'tmax', 'tmin', 'era5_esc_sup', 'era5_esc_sub']), k3.rename('k3'),
        fixos.select(['altitude_m', 'declividade_graus', 'areia_0cm', 'argila_0cm']),
        uso(ee, sp, ano), fixos.select('aridez'),
        ee.Image.constant(sen).rename('mes_sen'), ee.Image.constant(cos).rename('mes_cos'),
        cur.select('m0_total')]).reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM).toFloat()


def ln_fator(ee, img, arv, escala, X):
    if modo_da_sonda() == 'individual':     # uma classificação por árvore, somadas
        ent = img.select(X)
        soma = ee.ImageCollection([ent.classify(ee.Classifier.decisionTree(t).setOutputMode('REGRESSION')).rename('v')
                                   for t in arv['arvores']]).sum()
        return soma.add(arv['base']).clamp(-LIM, LIM).rename('ln')
    return img.select(X).classify(classificador(ee, arv, escala)).add(arv['base']).clamp(-LIM, LIM).rename('ln')


def parte_conferir():
    ee, sp = iniciar()
    arv = json.load(open(os.path.join(PASTA, 'arvores.json')))
    X, esc = arv['X'], escala_da_sonda(arv['n'])
    loc = pd.read_csv(os.path.join(PASTA, f'local_{ANO_CONF}.csv'))
    a = pd.read_csv(os.path.join(PIX, 'amostra.csv'))
    dx = sp.TRANSFORM[0]
    fixos = estaticos(ee, sp).addBands(aridez(ee, sp))
    anos = list(range(1991, 2027))
    # [05/12, "1 busca por vez"] um pedido por pixel-mês (pede, baixa, guarda, só então o próximo)
    from um_por_vez import baixar
    arq = os.path.join(PASTA, f'ee_{ANO_CONF}.csv')
    cache = {}

    def img_mes(m):
        if m not in cache:
            img = entradas_ee(ee, sp, ANO_CONF, m, fixos, anos)
            cache[m] = img.addBands(ln_fator(ee, img, arv, esc, X))
        return cache[m]
    pts_d = {int(r.id): (r.x0 + dx / 2, r.y1 - dx / 2) for r in a.itertuples()}
    itens = [{'id': i, 'mes': m} for m in MESES_CONF for i in sorted(pts_d)]
    baixar(itens, lambda it: img_mes(it['mes']).reduceRegion(
        ee.Reducer.first(), ee.Geometry.Point(list(pts_d[it['id']])), crs=sp.CRS, crsTransform=sp.TRANSFORM,
        tileScale=4).getInfo(), arq, chave=lambda it: {'id': it['id'], 'mes': it['mes']})
    e = pd.read_csv(arq)
    j = loc.merge(e, on=['id', 'mes'], suffixes=('_loc', '_ee')).dropna(subset=['ln'])
    j['dif'] = (j.ln - j.ln_local).abs()
    med, p95 = float(j.dif.median()), float(j.dif.quantile(0.95))
    ok = med <= TOL_MED and p95 <= TOL_P95
    L = [f'# M7reg no SAB_SIM: conferência nos 922 pixels ({agora()}, Brasília)', '',
         f'{len(j)} pixel-meses de {ANO_CONF} (meses {MESES_CONF}, um pedido por pixel-mês; dias que a gravação da V1.8 não mudou): ln do fator do M2 montado no '
         f'Earth Engine × conta local (`m2_pixels` + sklearn). Regra fixada antes: mediana de |Δ| ≤ {TOL_MED} e '
         f'p95 ≤ {TOL_P95}.', '',
         f'- Mediana de |Δ ln fator|: {med:.4f}; p95: {p95:.4f}; máximo: {float(j.dif.max()):.4f}.', '',
         '| Entrada | Mediana |Δ| | Mediana local |', '|---|---|---|']
    for c in X:
        if f'{c}_ee' in j.columns:
            L.append(f'| {c} | {float((j[c + "_ee"] - j[c + "_loc"]).abs().median()):.4g} | {float(j[c + "_loc"].median()):.4g} |')
        elif c in j.columns:
            L.append(f'| {c} | (só uma coluna) | {float(j[c].median()):.4g} |')
    L += ['', '## Decisão', '', '**Passa: pode gravar o asset no SAB_SIM.**' if ok else
          '**Não passa: o asset não é gravado; ver as entradas com maior diferença.**', '']
    open(os.path.join(PASTA, 'CONFERENCIA_PIXELS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0 if ok else 1


def m7reg_mes(ee, sp, img, ln, recuo, regiao):
    """regiao: imagem 1..5 (REG). Devolve m7reg, fator, regra."""
    p = img.select('chuva').max(0)
    m0 = img.select('m0_total')
    m2u = m0.multiply(ln.exp())
    m2g = m0.where(recuo.Not(), m2u.min(p))
    m2s = m0.multiply(ln.multiply(0.5).exp()).min(p)
    norte_sul = regiao.eq(1).Or(regiao.eq(5))
    co_se = regiao.eq(3).Or(regiao.eq(4))
    m7 = m0.where(norte_sul, m2g).where(co_se, m2s)
    regra = ee.Image(0).where(norte_sul, ee.Image(1).where(recuo, 2)).where(co_se, 3)
    return m7.rename('m7reg'), m7.divide(m0.max(1e-6)).rename('fator'), regra.rename('regra').toByte()


SIGLA = ['N', 'NE', 'CO', 'SE', 'S']
# [08/12, "Pode fazer"] o pedaço Norte × janeiro estourou a memória do Earth Engine ("out of memory"): cada região é
# dividida em faixas de longitude alinhadas à grade (Norte 4, Nordeste e Centro-Oeste 2, Sudeste e Sul 1). O cálculo de
# cada pixel é o mesmo; a conferência dos pedaços continua (região inteira, sem sobreposição nem buraco).
PARTES = {1: 4, 2: 2, 3: 2, 4: 1, 5: 1}
MES_REG = {f'M7REG_2026_{m:02d}_{SIGLA[k - 1]}{j}': (m, k, j) for m in MESES_2026 for k in range(1, 6)
           for j in range(1, PARTES[k] + 1)}
PEDACOS = list(MES_REG)
N_MES = sum(PARTES.values())


LIMITES = {}


def faixas(sp, k):
    """Bordas (oeste, leste) das faixas da região k, nas bordas dos pixels da grade; a primeira e a última vão ao infinito
    na máscara (nenhum pixel da região fica de fora)."""
    x0, x1 = LIMITES[k][:2]
    dx, ox = abs(sp.TRANSFORM[0]), sp.TRANSFORM[2]
    p = PARTES[k]
    b = [ox + round((x0 + j * (x1 - x0) / p - ox) / dx) * dx for j in range(p + 1)]
    return [(-1e9 if j == 0 else b[j], 1e9 if j == p - 1 else b[j + 1]) for j in range(p)]


def caixas_regioes(ee, sp, reg):
    """Caixa dos estados de cada região (GAUL) + 0,3°; trava se algum pixel da região ficar fora da caixa."""
    todo = ee.Geometry.Rectangle([-74, -34, -34, 5.4], 'EPSG:4326', False)
    caixas = {}
    for k in range(1, 6):
        # [08/12] antes: reduceToVectors(geometryType='bb').geometry().bounds() devolveu geometria vazia (coordinates None,
        # TypeError). Agora: mínimo e máximo da longitude e da latitude dos centros dos pixels da região (+ meio pixel).
        mm = ee.Image.pixelLonLat().updateMask(reg.eq(k)).reduceRegion(
            ee.Reducer.minMax(), todo, crs=sp.CRS, crsTransform=sp.TRANSFORM, maxPixels=1e10).getInfo()
        if mm.get('longitude_min') is None:
            raise SystemExit(f'Trava: a região {REG[k - 1]} ficou sem pixel na imagem das regiões; nada é gravado.')
        meio = abs(sp.TRANSFORM[0]) / 2
        xs = [mm['longitude_min'] - meio, mm['longitude_max'] + meio]
        ys = [mm['latitude_min'] - meio, mm['latitude_max'] + meio]
        caixas[k] = ee.Geometry.Rectangle([min(xs) - 0.3, min(ys) - 0.3, max(xs) + 0.3, max(ys) + 0.3], 'EPSG:4326', False)
        LIMITES[k] = (min(xs), max(xs), min(ys) - 0.3, max(ys) + 0.3)
        n = {nome: reg.eq(k).selfMask().reduceRegion(ee.Reducer.count(), g, crs=sp.CRS, crsTransform=sp.TRANSFORM,
                                                     maxPixels=1e10).getInfo()['regiao']
             for nome, g in (('caixa', caixas[k]), ('Brasil', todo))}
        print(f'   {REG[k - 1]}: caixa {min(xs) - 0.3:.1f} a {max(xs) + 0.3:.1f} °E, {min(ys) - 0.3:.1f} a {max(ys) + 0.3:.1f} °N; '
              f'pixels da região na caixa {n["caixa"]} de {n["Brasil"]}', flush=True)
        if n['caixa'] != n['Brasil'] or not n['Brasil']:
            raise RuntimeError(f'caixa de {REG[k - 1]} não contém todos os pixels da região; nada é gravado')
    return caixas


def conferir_pedacos(ee, sp, reg):
    """Por mês: pixels de cada pedaço = pixels da região; soma dos 5 = pixels do mosaico (sem sobreposição) = pixels do
    Brasil com região. Grava m7reg/CONFERENCIA_PEDACOS.md; devolve 0 só se tudo bater."""
    todo = ee.Geometry.Rectangle([-74, -34, -34, 5.4], 'EPSG:4326', False)
    col = ee.ImageCollection(DESTINO)

    def conta(img):
        return img.reduceRegion(ee.Reducer.count(), todo, crs=sp.CRS, crsTransform=sp.TRANSFORM, maxPixels=1e10).getInfo()
    alvo = {k: conta(reg.eq(k).selfMask().rename('regra'))['regra'] for k in range(1, 6)}
    L = ['# M7reg em pedaços: conferência (' + agora() + ', Brasília)', '',
         f'Cada mês tem {N_MES} pedaços (faixas de longitude de cada região: {PARTES}). Passa se, em todos os meses, a soma '
         'dos pedaços de cada região tem exatamente os pixels da região e o mosaico tem a soma de todos (nenhum pixel em '
         'dois pedaços, nenhum faltando).', '',
         '| Mês | ' + ' | '.join(REG) + ' | Soma | Mosaico | Brasil | Confere |', '|---' * 10 + '|']
    ok_tudo = True
    for m in MESES_2026:
        c = col.filter(ee.Filter.eq('mes', m))
        npc = c.size().getInfo()
        n = [sum(conta(c.filter(ee.Filter.eq('cod_regiao', k)).filter(ee.Filter.eq('parte', j)).first().select('regra'))['regra']
                 for j in range(1, PARTES[k] + 1)) for k in range(1, 6)]
        mos = conta(c.select('regra').mosaic())['regra']
        ok = npc == N_MES and all(n[k - 1] == alvo[k] for k in range(1, 6)) and sum(n) == mos == sum(alvo.values())
        ok_tudo &= ok
        L.append(f'| {m:02d} | ' + ' | '.join(str(x) for x in n) + f' | {sum(n)} | {mos} | {sum(alvo.values())} | '
                 f'{"✅" if ok else "❌ (" + str(npc) + " pedaços)"} |')
        print(L[-1], flush=True)
    L += ['', f'**{"Passa: os pedaços formam o mês inteiro, sem sobra e sem buraco." if ok_tudo else "Não passa: ver ❌."}**']
    open(os.path.join(PASTA, 'CONFERENCIA_PEDACOS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return 0 if ok_tudo else 1


def regioes_img(ee):
    # [08/12] as chaves do UF_REGIAO são minúsculas (hindcast.sem_acento); antes o nome ia com maiúsculas, nenhum estado
    # casava e a imagem saía toda 0 (região Norte "sem pixel"). Agora usa a mesma função e trava se faltar estado.
    from hindcast import UF_REGIAO, sem_acento
    gaul = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    nomes = gaul.aggregate_array('ADM1_NAME').getInfo()
    cod = {n: REG.index(UF_REGIAO[sem_acento(n)]) + 1 for n in nomes if UF_REGIAO.get(sem_acento(n)) in REG}
    if len(set(cod)) < 27:
        raise SystemExit(f'Trava: só {len(set(cod))} de 27 estados casaram com uma região ({sorted(set(nomes) - set(cod))}); '
                         'nada é gravado.')
    fc = gaul.map(lambda f: f.set('cod', ee.Dictionary(cod).get(f.get('ADM1_NAME'), 0)))
    return fc.reduceToImage(['cod'], ee.Reducer.first()).rename('regiao')


def parte_asset():
    ee, sp = iniciar(so_leitura=False)
    if not os.path.exists(os.path.join(PASTA, 'CONFERENCIA_PIXELS.md')) or \
            'Passa: pode gravar' not in open(os.path.join(PASTA, 'CONFERENCIA_PIXELS.md'), encoding='utf-8').read():
        print('Trava: a conferência nos 922 pixels não passou (ou não rodou); nada é gravado.', flush=True)
        return 1
    arv = json.load(open(os.path.join(PASTA, 'arvores.json')))
    X, esc = arv['X'], escala_da_sonda(arv['n'])
    try:
        ee.data.getAsset(destino_ok(DESTINO))  # [07/12] a coleção já existe (vazia) desde a 1ª tentativa: usar a mesma
    except Exception:  # noqa: BLE001
        ee.data.createAsset({'type': 'IMAGE_COLLECTION'}, destino_ok(DESTINO))
    fixos = estaticos(ee, sp).addBands(aridez(ee, sp))
    anos = list(range(1991, 2027))
    reg = regioes_img(ee).reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM)
    imgs = {m: entradas_ee(ee, sp, 2026, m, fixos, anos) for m in MESES_2026}
    lns = {m: ln_fator(ee, imgs[m], arv, esc, X) for m in MESES_2026}
    # recuo do pixel no M2g: mais de 20% dos meses de 2026 cortados pela física ou no limite do modelo
    marcas = [imgs[m].select('m0_total').multiply(lns[m].exp()).gt(imgs[m].select('chuva').max(0))
              .Or(lns[m].abs().gte(LIM - 1e-6)) for m in MESES_2026]
    recuo = ee.ImageCollection(marcas).mean().gt(0.20).rename('recuo')
    # [07/12, "Em partes mas seguindo todo rigor"] o mês inteiro estourou a memória do Earth Engine (janeiro, 06/12): cada
    # mês vai em 5 pedaços, um por região, cada um só com os pixels da sua região (máscara regiao == k) e recortado na
    # caixa dos estados da região (+0,3°). O cálculo de cada pixel é o mesmo. Antes de gravar, confere que a caixa de cada
    # região contém todos os pixels dela; no fim, que os pedaços não se sobrepõem nem deixam buraco (conferir_pedacos).
    caixas = caixas_regioes(ee, sp, reg)

    def enviar(nome):
        m, k, j = MES_REG[nome]
        w, e = faixas(sp, k)[j - 1]
        lon = ee.Image.pixelLonLat().select('longitude')
        m7, fator, regra = m7reg_mes(ee, sp, imgs[m], lns[m], recuo, reg)
        img = ee.Image.cat([imgs[m].select('m0_total'), lns[m].rename('m2_ln_fator'), m7, fator, regra]).updateMask(
            reg.eq(k).And(lon.gte(w)).And(lon.lt(e))).set({'ano': 2026, 'mes': m, 'regiao': REG[k - 1], 'cod_regiao': k,
                                                          'parte': j, 'partes': PARTES[k],
                            'system:time_start': ee.Date.fromYMD(2026, m, 1).millis(),
                            'regra': json.dumps(REGRA), 'origem': 'D35 emenda 7 (M7reg)', 'teste': 'SAB_SIM'})
        ee.batch.Export.image.toAsset(image=img, description=nome, assetId=destino_ok(f'{DESTINO}/{nome}'),
                                      region=ee.Geometry.Rectangle([max(w, LIMITES[k][0]) - 0.3, LIMITES[k][2],
                                                                    min(e, LIMITES[k][1]) + 0.3, LIMITES[k][3]],
                                                                   'EPSG:4326', False).intersection(caixas[k], 1),
                                      crs=sp.CRS, crsTransform=sp.TRANSFORM, maxPixels=1e13).start()
        print(f'   enviado {nome}', flush=True)

    # [05/12, "1 busca por vez"] um pedaço por vez: o próximo só sai quando o anterior terminou
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    while True:
        prontos = {a['id'].split('/')[-1] for a in ee.data.listAssets({'parent': DESTINO}).get('assets', [])}
        falta = [n for n in PEDACOS if n not in prontos]
        tarefas = {t.get('description'): t for t in sorted(ee.data.getTaskList(), key=lambda t: t.get('creation_timestamp_ms', 0))
                   if t.get('description') in PEDACOS}
        abertas = [d for d, t in tarefas.items() if t.get('state') in ('READY', 'RUNNING', 'PENDING', 'SUBMITTED')]
        falhou = [d for d, t in tarefas.items() if t.get('state') == 'FAILED' and d in falta]
        print(f'{agora()}: {len(PEDACOS) - len(falta)} de {len(PEDACOS)} pedaços prontos (11 meses × {N_MES} faixas das 5 regiões)', flush=True)
        if not falta:
            return conferir_pedacos(ee, sp, reg)
        if falhou and not abertas:
            print('Falhou:', {d: tarefas[d].get('error_message', '')[:150] for d in falhou}, flush=True)
            return 1
        if not abertas:
            enviar(falta[0])
        if time.time() > limite - 5 * 60:
            raise SystemExit(3)
        time.sleep(120)


def parte_relatorio():
    ee, sp = iniciar()
    if 'Passa:' not in open(os.path.join(PASTA, 'CONFERENCIA_PEDACOS.md'), encoding='utf-8').read():
        print('Trava: a conferência dos pedaços não passou; relatório não sai.', flush=True)
        return 1
    col = ee.ImageCollection(DESTINO)
    reg = regioes_img(ee).reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM)
    linhas = []
    for m in MESES_2026:
        img = col.filter(ee.Filter.eq('mes', m)).mosaic()  # [07/12] 5 pedaços por mês, um por região
        r = img.select(['m0_total', 'm7reg']).addBands(img.select('regra').eq(2).rename('recuado')).addBands(reg) \
            .reduceRegion(ee.Reducer.mean().repeat(3).group(groupField=3, groupName='regiao'), ee.Geometry.Rectangle(
                [-74, -34, -34, 5.4], 'EPSG:4326', False), crs=sp.CRS, crsTransform=sp.TRANSFORM, maxPixels=1e10,
                tileScale=8).getInfo()
        for g in r['groups']:
            linhas.append({'mes': m, 'regiao': REG[int(g['regiao']) - 1], 'm0': g['mean'][0], 'm7reg': g['mean'][1],
                           'recuado': g['mean'][2]})
    d = pd.DataFrame(linhas)
    d.to_csv(os.path.join(PASTA, 'regioes_2026.csv'), index=False)
    L = [f'# Escoamento por região (M7reg) no SAB_SIM: 2026 ({agora()}, Brasília)', '',
         f'Asset `{DESTINO}` (jan a nov de 2026, uma imagem por mês; só no SAB_SIM). Média dos pixels de cada região, '
         'mm/mês. Regra: ' + ', '.join(f'{r}: {REGRA[r]}' for r in REG) + '.', '',
         '| Região | Regra | M0 (mm/mês) | M7reg (mm/mês) | Mudança | Pixels-mês recuados para o M0 |', '|---|---|---|---|---|---|']
    for r in REG:
        g = d[d.regiao == r]
        if len(g):
            L.append(f'| {r} | {REGRA[r]} | {g.m0.mean():.1f} | {g.m7reg.mean():.1f} | '
                     f'{100 * (g.m7reg.mean() / g.m0.mean() - 1):+.1f}% | {100 * g.recuado.mean():.0f}% |')
    open(os.path.join(SAIDA, 'M7REG_SIM.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


if __name__ == '__main__':
    parte = sys.argv[1] if len(sys.argv) > 1 else 'arvores'
    sys.exit({'arvores': parte_arvores, 'sonda': parte_sonda, 'conferir': parte_conferir, 'asset': parte_asset,
              'relatorio': parte_relatorio}[parte]())
