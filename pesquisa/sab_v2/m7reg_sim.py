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
#   asset    (Earth Engine, grava SÓ em SAB_SIM/M7REG_2026_ETAPAS e SAB_SIM/M7REG_2026_MESES) [10/12: em etapas gravadas,
#            ver parte_asset(); conferidas em m7reg/CONFERENCIA_ETAPAS.md] uma imagem por mês de 2026 (jan a nov) com as bandas
#            m0_total, m2_ln_fator, m7reg (mm/mês), fator (m7reg/m0_total) e regra (0 = M0, 1 = M2g, 2 = M2g recuado
#            para o M0, 3 = M2s). Nome novo: nada é sobrescrito; o SAB_V1 e o SAB_V2 não são tocados.
#   relatorio (Earth Engine, só leitura) médias por região do M0 e do M7reg em 2026 no asset (M7REG_2026_MESES); confere com a tabela da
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
    ser = [mes(ee, a, m) for a in anos_serie]
    # o p_antecedente (rank da chuva_m3) não entra no núcleo; o p_chuva e o p_solo sim
    p_chuva = pct(ee, cur.select('chuva'), [s.select('chuva') for s in ser])
    p_solo = pct(ee, cur.select('solo_0_100'), [s.select('solo_0_100') for s in ser])
    return montar_entradas(ee, sp, ano, m, fixos, p_chuva, p_solo, uso(ee, sp, ano))


def montar_entradas(ee, sp, ano, m, fixos, p_chuva, p_solo, uso_img):
    """[10/12] a montagem das 26 entradas, separada de entradas_ee() para a etapa ENT usar p_chuva, p_solo e o uso da
    terra já gravados (PCT e FIXOS). Mesma conta, mesma ordem das bandas."""
    cur = mes(ee, ano, m)
    prev = [mes(ee, *anterior(ano, m, k)).select('chuva') for k in range(1, 7)]
    chuva_m1 = prev[0]
    chuva_m3 = prev[0].add(prev[1]).add(prev[2])
    chuva_m6 = chuva_m3.add(prev[3]).add(prev[4]).add(prev[5])
    k3 = cur.select('m0_sup').divide(cur.select('chuva').max(0.1))
    sen, cos = np.sin(2 * np.pi * m / 12), np.cos(2 * np.pi * m / 12)
    return ee.Image.cat([
        cur.select(['chuva']), chuva_m1.rename('chuva_m1'), chuva_m3.rename('chuva_m3'), chuva_m6.rename('chuva_m6'),
        p_chuva.rename('p_chuva'), cur.select(['solo_0_5', 'solo_0_100']), p_solo.rename('p_solo'),
        cur.select(['eto', 'et_real', 'tmax', 'tmin', 'era5_esc_sup', 'era5_esc_sub']), k3.rename('k3'),
        fixos.select(['altitude_m', 'declividade_graus', 'areia_0cm', 'argila_0cm']),
        uso_img, fixos.select('aridez'),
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


# [08/12 a 10/12] os pedaços por região e por faixa de longitude (07/12 e 08/12) saíram: estouraram a memória mesmo
# assim (10/12, Norte 1/4 de janeiro). Ver as etapas gravadas em parte_asset(); o histórico fica no git.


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


# [10/12, "Pode refazer o m7reg_asset em etapas gravadas no SAB_SIM, corrigir a retentativa e disparar a cadeia
# m7reg_asset,m7reg_relatorio"] mesmo em 1/4 do Norte o pedaço estourou a memória, porque cada pedaço carregava a conta
# toda (26 entradas de 11 meses para o recuo, 300 árvores, percentis de 36 anos, MapBiomas). Agora a conta vai em etapas,
# cada uma gravada no SAB_SIM e lida da gravação pela seguinte, uma exportação por vez, na ordem:
#   FIXOS            altitude, declividade, areia, argila, aridez, uso da terra (MapBiomas de 2026 ou o último ano) e
#                    o código da região (1..5): o que não muda de mês para mês;
#   PCT_2026_MM      p_chuva e p_solo do mês (posição entre os mesmos meses de 1991–2026; mesma conta de pct());
#   ENT_2026_MM      as 26 entradas do núcleo do D12 + m0_total, lendo FIXOS e PCT gravados (mesma conta de
#                    entradas_ee(), que segue igual para a parte conferir);
#   LN_2026_MM       ln do fator do M2 (300 árvores) sobre o ENT gravado;
#   RECUO            pixel do M2g que volta ao M0 (mais de 20% dos 11 meses cortados pela física ou no limite), lendo os
#                    ENT e LN gravados;
#   M7REG_2026_MM    (coleção final) m0_total, m2_ln_fator, m7reg, fator e regra, conta leve sobre ENT, LN, RECUO e FIXOS.
# O cálculo de cada pixel é o mesmo de antes; só muda onde ele é guardado no meio do caminho.
# Retentativa: antes, uma tarefa que falhou numa rodada anterior fazia a rodada seguinte parar na hora ("Falhou"), sem
# reenviar nada (as tentativas 2 e 3 de 10/12 só releram a falha das 08h34, Brasília). Agora a falha antiga é avisada e a etapa é
# reenviada; dentro da mesma rodada cada etapa sai no máximo MAX_ENVIOS vezes; passando disso, a rodada falha.
ETAPAS = f'{SIM}/M7REG_2026_ETAPAS'
FINAL = f'{SIM}/M7REG_2026_MESES'
MAX_ENVIOS = 2
ABERTA = ('READY', 'RUNNING', 'PENDING', 'SUBMITTED', 'CANCEL_REQUESTED')
ORDEM = (['FIXOS'] + [f'PCT_2026_{m:02d}' for m in MESES_2026] + [f'ENT_2026_{m:02d}' for m in MESES_2026]
         + [f'LN_2026_{m:02d}' for m in MESES_2026] + ['RECUO'] + [f'M7REG_2026_{m:02d}' for m in MESES_2026])


def pasta_da_etapa(nome):
    return FINAL if nome.startswith('M7REG_') else ETAPAS


def proximo_passo(ordem, prontos, tarefas, inicio_ms, envios, max_envios=MAX_ENVIOS):
    """Parte pura (testada em testes/): o que fazer agora. 'tarefas' = a tarefa MAIS NOVA de cada nome (dict com state,
    creation_timestamp_ms, error_message). Devolve (acao, nome, texto), acao em fim | esperar | enviar | falhou.
    Uma etapa por vez, na ordem; a falha de uma rodada anterior não para a rodada: a etapa é reenviada."""
    falta = [n for n in ordem if n not in prontos]
    if not falta:
        return 'fim', None, 'todas as etapas gravadas'
    abertas = [n for n in ordem if (tarefas.get(n) or {}).get('state') in ABERTA]
    if abertas:
        return 'esperar', abertas[0], f'{abertas[0]} em andamento no Earth Engine'
    n = falta[0]
    t = tarefas.get(n) or {}
    desta_rodada = t.get('creation_timestamp_ms', 0) >= inicio_ms
    erro = (t.get('error_message') or '')[:150]
    if t.get('state') == 'COMPLETED' and desta_rodada:
        return 'esperar', n, f'{n} terminou e ainda não aparece na lista de assets'
    if t.get('state') in ('FAILED', 'CANCELLED') and desta_rodada:
        if envios.get(n, 0) >= max_envios:
            return 'falhou', n, f'{n} falhou {envios.get(n, 0)} vez(es) nesta rodada: {erro}'
        return 'enviar', n, f'reenviando {n} (falhou nesta rodada: {erro})'
    if t.get('state') in ('FAILED', 'CANCELLED'):
        return 'enviar', n, f'reenviando {n} (tarefa antiga {t.get("state")}: {erro})'
    return 'enviar', n, f'enviando {n}'


def enviada_sem_lista(ultimo, ids_listados, agora_s, prazo_s=600):
    """[10/12, trava contra envio duplicado, junto com a conferência a cada 20 s] Parte pura (testada em testes/).
    ultimo = (nome, id da tarefa, hora do envio em s) do último envio desta rodada, ou None. Verdadeiro enquanto essa
    tarefa ainda não aparece na lista de tarefas do Earth Engine (até prazo_s): nesse intervalo o laço espera e não
    decide nada, para não mandar a mesma etapa de novo."""
    if not ultimo:
        return False
    _, tid, quando = ultimo
    return bool(tid) and tid not in ids_listados and agora_s - quando < prazo_s


def mes_da_etapa(nome):
    """[11/12] Mês (1 a 12) das etapas PCT_/ENT_/LN_/M7REG_2026_MM; None para FIXOS e RECUO (sem mês). Parte pura
    (testada em testes/)."""
    fim = nome[-2:]
    return int(fim) if fim.isdigit() else None


def parte_asset():
    ee, sp = iniciar(so_leitura=False)
    if not os.path.exists(os.path.join(PASTA, 'CONFERENCIA_PIXELS.md')) or \
            'Passa: pode gravar' not in open(os.path.join(PASTA, 'CONFERENCIA_PIXELS.md'), encoding='utf-8').read():
        print('Trava: a conferência nos 922 pixels não passou (ou não rodou); nada é gravado.', flush=True)
        return 1
    arv = json.load(open(os.path.join(PASTA, 'arvores.json')))
    X, esc = arv['X'], escala_da_sonda(arv['n'])
    for pasta in (ETAPAS, FINAL):
        try:
            ee.data.getAsset(destino_ok(pasta))
        except Exception:  # noqa: BLE001
            ee.data.createAsset({'type': 'IMAGE_COLLECTION'}, destino_ok(pasta))
    todo = ee.Geometry.Rectangle([-74, -34, -34, 5.4], 'EPSG:4326', False)
    anos = list(range(1991, 2027))

    def gravada(nome):
        return ee.Image(f'{pasta_da_etapa(nome)}/{nome}')

    def construir(nome):
        if nome == 'FIXOS':
            reg = regioes_img(ee).reproject(crs=sp.CRS, crsTransform=sp.TRANSFORM)
            return ee.Image.cat([estaticos(ee, sp).addBands(aridez(ee, sp)), uso(ee, sp, 2026), reg.toFloat()]), {}
        # [11/12, "Pode"] o mês só existe nas etapas que terminam em _MM; antes esta linha vinha antes do RECUO e
        # quebrava com int('UO') (10/12 19h21, 34 de 46 etapas gravadas). Ver mes_da_etapa().
        m = mes_da_etapa(nome)
        if nome.startswith('PCT_'):
            cur = mes(ee, 2026, m)
            ser = [mes(ee, a, m) for a in anos]
            return ee.Image.cat([pct(ee, cur.select('chuva'), [s.select('chuva') for s in ser]).rename('p_chuva'),
                                 pct(ee, cur.select('solo_0_100'), [s.select('solo_0_100') for s in ser]).rename('p_solo')
                                 ]), {'mes': m}
        if nome.startswith('ENT_'):
            fixos = gravada('FIXOS')
            p = gravada(f'PCT_2026_{m:02d}')
            return montar_entradas(ee, sp, 2026, m, fixos, p.select('p_chuva'), p.select('p_solo'),
                                   fixos.select(['floresta', 'lavoura', 'pasto', 'urbano_solo'])), {'mes': m}
        if nome.startswith('LN_'):
            return ln_fator(ee, gravada(f'ENT_2026_{m:02d}'), arv, esc, X), {'mes': m}
        if nome == 'RECUO':
            # recuo do pixel no M2g: mais de 20% dos meses de 2026 cortados pela física ou no limite do modelo
            marcas = []
            for k in MESES_2026:
                ent, ln = gravada(f'ENT_2026_{k:02d}'), gravada(f'LN_2026_{k:02d}').select('ln')
                marcas.append(ent.select('m0_total').multiply(ln.exp()).gt(ent.select('chuva').max(0))
                              .Or(ln.abs().gte(LIM - 1e-6)).toFloat())
            frac = ee.ImageCollection(marcas).mean()
            return ee.Image.cat([frac.gt(0.20).rename('recuo').toByte(), frac.rename('fracao_meses').toFloat()]), {}
        # M7REG_2026_MM: conta leve sobre o que já está gravado
        ent, ln = gravada(f'ENT_2026_{m:02d}'), gravada(f'LN_2026_{m:02d}').select('ln')
        reg = gravada('FIXOS').select('regiao').round().toInt()
        m7, fator, regra = m7reg_mes(ee, sp, ent, ln, gravada('RECUO').select('recuo').eq(1), reg)
        img = ee.Image.cat([ent.select('m0_total'), ln.rename('m2_ln_fator'), m7, fator, regra]).updateMask(reg.gt(0))
        return img, {'mes': m, 'regra': json.dumps(REGRA), 'origem': 'D35 emenda 7 (M7reg)'}

    def enviar(nome):
        img, props = construir(nome)
        props = dict(props, ano=2026, etapa=nome, teste='SAB_SIM')
        if 'mes' in props:
            props['system:time_start'] = ee.Date.fromYMD(2026, props['mes'], 1).millis()
        tarefa = ee.batch.Export.image.toAsset(image=img.set(props), description=nome,
                                               assetId=destino_ok(f'{pasta_da_etapa(nome)}/{nome}'), region=todo,
                                               crs=sp.CRS, crsTransform=sp.TRANSFORM, maxPixels=1e13,
                                               pyramidingPolicy={'.default': 'sample'})
        tarefa.start()
        print(f'   enviado {nome}', flush=True)
        return getattr(tarefa, 'id', None)

    # [05/12, "1 busca por vez"] uma exportação por vez: a próxima só sai quando a anterior terminou
    inicio_ms = time.time() * 1000
    envios = {}
    ultimo = None      # (nome, id da tarefa, hora do envio): trava contra envio duplicado
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    while True:
        prontos = {a['id'].split('/')[-1] for p in (ETAPAS, FINAL)
                   for a in ee.data.listAssets({'parent': p}).get('assets', [])}
        lista = ee.data.getTaskList()
        if enviada_sem_lista(ultimo, {t.get('id') for t in lista}, time.time()):
            print(f'{agora()}: {ultimo[0]} enviada e ainda não aparece na lista de tarefas; esperando', flush=True)
            if time.time() > limite - 5 * 60:
                raise SystemExit(3)
            time.sleep(20)
            continue
        tarefas = {t.get('description'): t for t in sorted(lista, key=lambda t: t.get('creation_timestamp_ms', 0))
                   if t.get('description') in ORDEM}
        acao, nome, texto = proximo_passo(ORDEM, prontos, tarefas, inicio_ms, envios)
        print(f'{agora()}: {len([n for n in ORDEM if n in prontos])} de {len(ORDEM)} etapas gravadas; {texto}', flush=True)
        if acao == 'fim':
            return conferir_meses(ee, sp)
        if acao == 'falhou':
            print('Falhou:', texto, flush=True)
            return 1
        if acao == 'enviar':
            envios[nome] = envios.get(nome, 0) + 1
            ultimo = (nome, enviar(nome), time.time())
        if time.time() > limite - 5 * 60:
            raise SystemExit(3)
        # [10/12 18h32, "Pode mudar o intervalo de conferência do m7reg_asset de 120 s para 20 s"] antes 120 s: perdia
        # ~1 a 2 min por etapa entre o fim de uma e o envio da seguinte. Continua uma exportação por vez; só a espera encurta.
        time.sleep(20)


def conferir_meses(ee, sp):
    """Por mês: pixels de cada região na imagem final = pixels da região no FIXOS, e o total = pixels do Brasil com
    região. Grava m7reg/CONFERENCIA_ETAPAS.md; devolve 0 só se tudo bater."""
    todo = ee.Geometry.Rectangle([-74, -34, -34, 5.4], 'EPSG:4326', False)
    reg = ee.Image(f'{ETAPAS}/FIXOS').select('regiao').round().toInt()
    col = ee.ImageCollection(FINAL)

    def conta(img, banda):
        return img.reduceRegion(ee.Reducer.count(), todo, crs=sp.CRS, crsTransform=sp.TRANSFORM,
                                maxPixels=1e10).getInfo()[banda]
    alvo = {k: conta(reg.eq(k).selfMask().rename('regra'), 'regra') for k in range(1, 6)}
    L = ['# M7reg em etapas: conferência (' + agora() + ', Brasília)', '',
         f'Coleção `{FINAL}` (uma imagem por mês) feita das etapas gravadas em `{ETAPAS}`. Passa se, em todos os meses, '
         'cada região tem exatamente os pixels da região do FIXOS e o total bate com o Brasil. A coluna "com M7reg" conta '
         'os pixels com valor de escoamento (precisa ser maior que zero).', '',
         '| Mês | ' + ' | '.join(REG) + ' | Soma | Brasil | Com M7reg | Confere |', '|---' * 10 + '|']
    ok_tudo = True
    for m in MESES_2026:
        c = col.filter(ee.Filter.eq('mes', m))
        nimg = c.size().getInfo()
        img = c.first()
        n = [conta(img.select('regra').updateMask(reg.eq(k)), 'regra') for k in range(1, 6)] if nimg else [0] * 5
        com = conta(img.select('m7reg'), 'm7reg') if nimg else 0
        ok = nimg == 1 and com > 0 and all(n[k - 1] == alvo[k] for k in range(1, 6)) and sum(n) == sum(alvo.values())
        ok_tudo &= ok
        L.append(f'| {m:02d} | ' + ' | '.join(str(x) for x in n) + f' | {sum(n)} | {sum(alvo.values())} | {com} | '
                 f'{"✅" if ok else "❌ (" + str(nimg) + " imagens)"} |')
        print(L[-1], flush=True)
    L += ['', f'**{"Passa: os 11 meses cobrem o Brasil inteiro, região por região." if ok_tudo else "Não passa: ver ❌."}**']
    open(os.path.join(PASTA, 'CONFERENCIA_ETAPAS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return 0 if ok_tudo else 1


def parte_relatorio():
    ee, sp = iniciar()
    arq = os.path.join(PASTA, 'CONFERENCIA_ETAPAS.md')    # [10/12] etapas gravadas (antes: CONFERENCIA_PEDACOS.md)
    if not os.path.exists(arq) or 'Passa:' not in open(arq, encoding='utf-8').read():
        print('Trava: a conferência das etapas não passou; relatório não sai.', flush=True)
        return 1
    col = ee.ImageCollection(FINAL)
    reg = ee.Image(f'{ETAPAS}/FIXOS').select('regiao').round().toInt().rename('regiao')
    linhas = []
    for m in MESES_2026:
        img = col.filter(ee.Filter.eq('mes', m)).mosaic()  # [10/12] uma imagem por mês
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
         f'Asset `{FINAL}` (jan a nov de 2026, uma imagem por mês, feita em etapas gravadas; só no SAB_SIM). Média dos pixels de cada região, '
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
