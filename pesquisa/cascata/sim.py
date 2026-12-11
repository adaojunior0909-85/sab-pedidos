# D34 (pesquisa/PROTOCOLO_D34_CASCATA.md): monta o asset de SIMULAÇÃO da cascata, uma etapa por vez, em
# projects/clima-492922/assets/SAB_SIM/E<k> (os dias de 2026 do SAB_V1, congelados). Grava SÓ dentro do SAB_SIM
# (autorizado pelo responsável em 01/12/2026); o SAB_V1 nunca é escrito. Retomável (código 3 enquanto há tarefas).
#     python pesquisa/cascata/sim.py E1          (CASCATA_SINTETICO=1: só o teste sintético)
import json
import math
import os
import re
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (AQUI, PESQ, RAIZ, os.path.join(PESQ, 'escoamento')):
    sys.path.insert(0, p)
SIM = 'projects/clima-492922/assets/SAB_SIM'
SAIDA = os.path.join(PESQ, 'resultados_cascata')
ETAPAS = ['E0', 'E1', 'E2', 'E3', 'E4', 'E5']
NOMES = {'E0': 'base (SAB_V1 de 2026, sem correção)', 'E1': 'precipitação', 'E2': 'radiação solar',
         'E3': 'velocidade do vento a 2 m', 'E4': 'escoamento', 'E5': 'umidade volumétrica do solo',
         'V18E': 'V1.8 estratificada (passo 3: todas as correções com o λ de cada estrato, a partir da E0)',
         'V18S': 'V1.8 estratificada com transição suave nas divisas (D26: fator médio num disco de 1°)',
         'V19S': 'V1.9: a V18S com a precipitação do Sul sem fator (S7) e o fator pela metade no Nordeste e Centro-Oeste (P8)',
         'V19T': 'V1.9 com os tratamentos individuais aprovados onde ainda piorava (D35, emenda 10)',
         'V19R': 'V1.9 revista: V1.8 com os tratamentos por célula região × clima de todas as variáveis (D35, emenda 12)'}
ANTES = {'V18E': 'E0', 'V18S': 'E0',   # [03/12, passo 3] as rodadas estratificadas saem da E0 e são comparadas com ela
         'V19S': 'V18S', 'V19T': 'V18S', 'V19R': 'V18S'}   # [08/12, D35 emendas 9 e 10] a V1.9 é comparada com a V1.8 (V18S)...
FONTE_IMG = {'V18E': 'E0', 'V18S': 'E0', 'V19S': 'E0', 'V19T': 'E0', 'V19R': 'E0'}   # ...mas é calculada a partir da E0, como a V18S
V18 = ('V18E', 'V18S', 'V19S', 'V19T', 'V19R')
# [08/12, D35 emenda 9] expoente do fator diário da precipitação por região na V1.9 (f → f^e antes da transição suave);
# região de fora = 1. 'V19_EXP_PR' (json) troca só para o ajuste pontual fixado na emenda 9 (região volta a e = 1).
EXP_PR_V19 = json.loads(os.environ.get('V19_EXP_PR') or '{"Sul": 0.0, "Nordeste": 0.5, "Centro-Oeste": 0.5}')
SUAVE = ('V18S', 'V19S', 'V19T', 'V19R')
RAIO_SUAVE = 10                 # [03/12, decisão 2 do responsável, D26] pixels de 0,1° (≈ 1°), como pesquisa/d26_bordas.py


def anterior(etapa):
    if etapa in ANTES:
        return ANTES[etapa]
    k = ETAPAS.index(etapa)
    return ETAPAS[k - 1] if k >= 1 else None
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
CODIGO_REG = {r: k + 2 for k, r in enumerate(REG)}     # [08/12, emenda 10] célula = código da região × 10 + clima (fora = 1)
UFS = {'Norte': ['Acre', 'Amapa', 'Amazonas', 'Para', 'Rondonia', 'Roraima', 'Tocantins'],
       'Nordeste': ['Alagoas', 'Bahia', 'Ceara', 'Maranhao', 'Paraiba', 'Pernambuco', 'Piaui', 'Rio Grande Do Norte', 'Sergipe'],
       'Centro-Oeste': ['Distrito Federal', 'Goias', 'Mato Grosso', 'Mato Grosso Do Sul'],
       'Sudeste': ['Espirito Santo', 'Minas Gerais', 'Rio De Janeiro', 'Sao Paulo'],
       'Sul': ['Parana', 'Rio Grande Do Sul', 'Santa Catarina']}
FATOR_RS = {'Norte': 0.941}
FATOR_U2 = {'Nordeste': 0.825}
ORDEM = ['pr_mm', 'tmax_C', 'tmin_C', 'RH', 'et_potencial', 'et_real', 'vpd', 'rs', 'u2', 'tsolo_C', 'tfolha_C',
         'transpiracao_mm', 'runoff_sup_mm', 'runoff_sub_mm', 'soil_moisture_0_5cm_m3_m3', 'soil_moisture_0_100cm_m3_m3']
TRANSFORM = [0.09999847412109375, 0, -73.9000015258789, 0, -0.09999847412109375, 5.400000095367432]


def fatores_pr_diarios():
    """Fator da precipitação de cada dia de 2026 por região (E1): razão C3 (Norte e Sudeste = 1) com a interpolação
    que preserva a média do mês (D28, emenda 1)."""
    import d26_bordas as B
    import d28_tempo as T
    out = {}
    for k, reg in enumerate(REG):
        f_mes = {m: (1.0 if reg in ('Norte', 'Sudeste') else B.RAZAO_C3[m][k]) for m in range(1, 13)}
        s = T.diario_preserva(f_mes, 2026)
        out[reg] = {d.strftime('%Y%m%d'): float(v) for d, v in s.items()}
    return out


def ymd(x):
    """[02/12] Data AAAAMMDD de um dia congelado. O id é o fim do system:index do SAB ('SAB_2026_01_01' → '26_01_01'),
    não AAAAMMDD: a 1ª versão lia d[:4] como ano, então a E1 não achava o fator do dia (ficava 1,0) e a E2 montava uma
    data inválida (todas as exportações falhavam)."""
    i = x['id'] if isinstance(x, dict) else x
    dig = re.sub(r'\D', '', i)
    if len(dig) == 6:
        dig = '20' + dig
    if len(dig) != 8:
        raise ValueError(f'id de dia inesperado: {i}')
    return dig


def destino_ok(asset_id):
    if not asset_id.startswith(SIM + '/') or 'SAB_V1' in asset_id:
        raise RuntimeError(f'destino recusado (fora do SAB_SIM): {asset_id}')
    return asset_id


# ---------------------------------------------------------------- Earth Engine
def _ee():
    import ee
    import escoamento_camels  # noqa: F401  (inicializa o Earth Engine)
    return ee


def checar_ufs(ee):
    """[02/12, auditoria item 16] Os 27 nomes de UFS têm de existir no FAO/GAUL 2015; nome que não casasse ficaria
    com fator 1 em silêncio."""
    est = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    nomes = set(est.aggregate_array('ADM1_NAME').getInfo())
    falta = sorted({u for ufs in UFS.values() for u in ufs} - nomes)
    if falta:
        raise RuntimeError(f'estados sem par no FAO/GAUL 2015: {falta} (no GAUL: {sorted(nomes)})')


def terra_img(ee):
    """[03/12, D26] 1 nos estados do Brasil (FAO/GAUL 2015, os mesmos do regiao_fator), 0 fora, na grade do SAB."""
    est = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    return ee.Image.constant(0).paint(est, 1).reproject(crs='EPSG:4326', crsTransform=TRANSFORM)


def suavizar(ee, f, terra):
    """[03/12, decisão 2 do responsável, D26] Transição suave: o fator de cada pixel vira a média dos fatores num
    disco de 1° (10 pixels de 0,1°), só sobre a terra do Brasil — a mesma conta de pesquisa/d26_bordas.suavizar.
    Longe das divisas (> 1°) o fator não muda."""
    k = ee.Kernel.circle(radius=RAIO_SUAVE, units='pixels', normalize=False)
    f = ee.Image(f).reproject(crs='EPSG:4326', crsTransform=TRANSFORM)
    num = f.multiply(terra).unmask(0).convolve(k)
    den = terra.unmask(0).convolve(k)
    return num.divide(den.max(1e-9)).where(terra.eq(0), f)


def regiao_fator(ee, valores):
    """Imagem com o valor de cada região (estados do FAO/GAUL 2015, como o motor); fora delas, 1."""
    est = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    img = ee.Image.constant(1.0).toFloat()
    for reg, ufs in UFS.items():
        if reg in valores:
            img = img.paint(est.filter(ee.Filter.inList('ADM1_NAME', ufs)), valores[reg])
    return img


def eto_pm(ee, tmax, tmin, rh, u2, rs, data_str, elev):
    """ETo FAO-56 Penman-Monteith, a mesma conta do motor (eto_penman_monteith, V1.8)."""
    d = ee.Date(data_str)
    lat = ee.Image.pixelLonLat().select('latitude').multiply(math.pi / 180.0)
    pa = elev.multiply(-0.0065).add(293.0).divide(293.0).pow(5.26).multiply(101.3)
    gam = pa.multiply(0.000665)
    tm = tmax.add(tmin).divide(2)
    es_ = lambda T: T.expression('0.6108 * exp(17.625 * T / (T + 243.04))', {'T': T})  # noqa: E731
    es = es_(tmax).add(es_(tmin)).divide(2)
    ea = es.multiply(rh).divide(100)
    vpd = es.subtract(ea).max(0)
    J = ee.Number(d.getRelative('day', 'year')).add(1)
    dr = J.multiply(2.0 * math.pi / 365.0).cos().multiply(0.033).add(1.0)
    ds = J.multiply(2.0 * math.pi / 365.0).subtract(1.39).sin().multiply(0.409)
    ws = lat.tan().multiply(ds.tan()).multiply(-1.0).clamp(-1.0, 1.0).acos()
    Ra = ws.multiply(lat.sin()).multiply(ds.sin()).add(lat.cos().multiply(ds.cos()).multiply(ws.sin())) \
        .multiply(dr).multiply((24.0 * 60.0 / math.pi) * 0.0820)
    Rso = elev.multiply(0.00002).add(0.75).multiply(Ra)
    Rn = rs.multiply(0.77).subtract(
        tmax.add(273.16).pow(4).add(tmin.add(273.16).pow(4)).divide(2.0).multiply(4.903e-9)
        .multiply(ea.sqrt().multiply(-0.14).add(0.34)).multiply(rs.divide(Rso).clamp(0.0, 1.0).multiply(1.35).subtract(0.35)).max(0))
    dp = tm.expression('4283.58 * (0.6108 * exp(17.625 * T / (T + 243.04))) / ((T + 243.04) ** 2)', {'T': tm})
    num = dp.multiply(Rn).multiply(0.408).add(gam.multiply(ee.Image(900).divide(tm.add(273))).multiply(u2).multiply(vpd))
    den = dp.add(gam.multiply(ee.Image(1).add(u2.multiply(0.34))))
    return num.divide(den).max(0).rename('et_potencial')


def porosidade(ee):
    """Saxton e Rawls (2006), matéria orgânica 2,5% (como o D13), areia e argila de 0 cm do OpenLandMap."""
    S = ee.Image('OpenLandMap/SOL/SOL_SAND-WFRACTION_USDA-3A1A1A_M/v02').select('b0').divide(100)
    C = ee.Image('OpenLandMap/SOL/SOL_CLAY-WFRACTION_USDA-3A1A1A_M/v02').select('b0').divide(100)
    om = 2.5
    t33 = S.multiply(-0.251).add(C.multiply(0.195)).add(0.011 * om).add(S.multiply(0.006 * om)) \
        .subtract(C.multiply(0.027 * om)).add(S.multiply(C).multiply(0.452)).add(0.299)
    th33 = t33.add(t33.pow(2).multiply(1.283).subtract(t33.multiply(0.374)).subtract(0.015))
    ts = S.multiply(0.278).add(C.multiply(0.034)).add(0.022 * om).subtract(S.multiply(0.018 * om)) \
        .subtract(C.multiply(0.027 * om)).subtract(S.multiply(C).multiply(0.584)).add(0.078)
    ths33 = ts.add(ts.multiply(0.636).subtract(0.107))
    return th33.add(ths33).subtract(S.multiply(0.097)).add(0.043).rename('porosidade')


def k3_do_mes(ee, base, mes, ultimo):
    """E3 do D9: Σ escoamento superficial do SAB ÷ Σ precipitação do ERA5-Land nos dias ERA5 do mês (limitado a [0, 1]).
    [02/12, auditoria item 7] Os dois lados só até 'ultimo' (último dia ERA5 do SAB congelado, AAAAMMDD): antes o
    ERA5-Land entrava com o mês todo disponível e o k3 de novembro saía baixo."""
    ini = ee.Date.fromYMD(2026, mes, 1)
    fim_u = ee.Date.fromYMD(int(ultimo[:4]), int(ultimo[4:6]), int(ultimo[6:])).advance(1, 'day')
    fim = ee.Date(ee.Algorithms.If(ini.advance(1, 'month').millis().lt(fim_u.millis()), ini.advance(1, 'month'), fim_u))
    era = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').filterDate(ini, fim)
    tp = era.select('total_precipitation_sum').sum().multiply(1000).max(1)
    s0 = base.filterDate(ini, fim).filter(ee.Filter.eq('versao', 'provisoria_era5')).select('runoff_sup_mm').sum()
    return s0.divide(tp).clamp(0, 1)


def corrigir(ee, img, etapa, info, aux):
    """img: imagem da etapa anterior (todas as bandas de ORDEM); devolve a da etapa."""
    b = {n: img.select(n) for n in ORDEM}
    d = ymd(info)
    data_str = f'{d[:4]}-{d[4:6]}-{d[6:]}'
    if etapa == 'E1':
        b['pr_mm'] = b['pr_mm'].multiply(regiao_fator(ee, {r: aux['fpr'][r][d] for r in REG}))  # [02/12] sem o dia: erro (antes fator 1)
    elif etapa in ('E2', 'E3'):
        if etapa == 'E2':
            b['rs'] = b['rs'].multiply(aux['f_rs'])
        else:
            b['u2'] = b['u2'].multiply(aux['f_u2'])
        b['et_potencial'] = eto_pm(ee, b['tmax_C'], b['tmin_C'], b['RH'], b['u2'], b['rs'], data_str, aux['elev'])
    elif etapa == 'E4':
        mes = int(d[4:6])
        k3 = aux['k3'].get(mes) or aux['k3'].get(mes - 1)
        b['runoff_sup_mm'] = k3.multiply(b['pr_mm']).min(b['pr_mm'])
        if info['versao'] == 'provisoria_era5':
            era = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').filterDate(data_str, ee.Date(data_str).advance(1, 'day'))
            ssro = ee.Image(era.first()).select('sub_surface_runoff_sum').multiply(1000).max(0)
            b['runoff_sub_mm'] = ssro.multiply(aux['f_rsub'][mes].clamp(0.5, 2)).unmask(b['runoff_sub_mm'])
    elif etapa == 'E5':
        sm = b['soil_moisture_0_5cm_m3_m3']
        b['soil_moisture_0_5cm_m3_m3'] = sm.min(aux['poro'])
    out = ee.Image.cat([b[n].rename(n) for n in ORDEM]).toFloat()
    return out.updateMask(img.select('pr_mm').mask()).copyProperties(img).set('system:time_start', img.get('system:time_start'))


def clima_img(ee):
    """[03/12, passo 3] Classe de clima por aridez (0 semiárido … 4 muito úmido; -1 sem classe) de cada pixel da grade
    do SAB, a mesma de pesquisa/cascata/estratos.py, levada ao Earth Engine como uma matriz constante."""
    import estratos as X
    cl = X.classe_aridez(X.grade()['ai'])
    cod = np.full(cl.shape, -1, int)
    for k, nome in enumerate(X.CLIMAS):
        cod[cl == nome] = k
    n = cod.shape[0]
    ll = ee.Image.pixelLonLat()
    lin = ll.select('latitude').multiply(-1).add(TRANSFORM[5]).divide(-TRANSFORM[4]).floor().clamp(0, n - 1).toInt()
    col = ll.select('longitude').subtract(TRANSFORM[2]).divide(TRANSFORM[0]).floor().clamp(0, n - 1).toInt()
    return ee.Image(ee.Array(cod.tolist())).arrayGet(ee.Image.cat(lin, col)).rename('clima')


def lam_img(ee, d, cli):
    """λ do pixel = menor entre o da região e o do clima (pesquisa/cascata/decidir.py)."""
    import estratos as X
    reg = regiao_fator(ee, d['regiao'])
    lc = cli.remap(list(range(len(X.CLIMAS))), [float(d['clima'].get(c, 1.0)) for c in X.CLIMAS], 1.0)
    return reg.min(lc).toFloat()


def decisao_v18():
    arq = os.path.join(SAIDA, 'V18E_DECISAO.json')
    if not os.path.exists(arq):
        raise RuntimeError('falta resultados_cascata/V18E_DECISAO.json (rode pesquisa/cascata/decidir.py antes)')
    return json.load(open(arq))


def corrigir_v18e(ee, img, info, aux):
    """[03/12, passo 3] Da E0, todas as correções da cascata com o λ de cada estrato: multiplicativas encolhidas
    (fator 1 + λ·(f − 1)) na precipitação, radiação e vento; ETo refeita; escoamento e umidade do solo (limites
    físicos) entram onde λ = 1."""
    L = aux['lam']
    b = {n: img.select(n) for n in ORDEM}
    d = ymd(info)
    data_str = f'{d[:4]}-{d[4:6]}-{d[6:]}'
    f_pr = regiao_fator(ee, fatores_dia(aux['fpr'], d, aux.get('exp_pr')))
    if aux.get('terra') is not None:                     # V18S: transição suave nas divisas (D26)
        f_pr = suavizar(ee, f_pr, aux['terra'])
    f_u2 = aux['f_u2']
    if 'mu_pr' in aux:                                   # [08/12, emenda 10] V19T: tratamentos por célula
        f18 = regiao_fator(ee, fatores_dia(aux['fpr'], d))
        if aux.get('terra') is not None:
            f18 = suavizar(ee, f18, aux['terra'])
        f_pr = f_pr.pow(aux['mu_pr']).where(aux['v18_pr'].eq(1), f18)
        f_u2 = f_u2.pow(aux['mu_u2'])
    b['pr_mm'] = b['pr_mm'].multiply(f_pr.subtract(1).multiply(L['pr']).add(1))
    R = aux.get('rev')
    if R is not None:                                    # [09/12, D35 emenda 12] V19R: sobre a V1.8 da célula
        f_eff = f_pr.subtract(1).multiply(L['pr']).add(1)          # o fator que a V18S aplicou neste pixel e dia
        razao = f_eff.pow(R['mu_pr'].subtract(1)).where(R['c_pr'].gt(0), R['c_pr'].divide(f_eff))
        b['pr_mm'] = b['pr_mm'].multiply(suavizar(ee, razao, aux['terra']))     # transição suave nas divisas (D26)
    if 'garoa_t' in aux:                                 # LOCI (Schmidli et al., 2006): limiar e fator por célula
        gt, pr0 = aux['garoa_t'], b['pr_mm']
        b['pr_mm'] = pr0.where(gt.gt(0).And(pr0.lt(gt)), 0).where(gt.gt(0).And(pr0.gte(gt)), pr0.multiply(aux['garoa_k']))
    b['rs'] = b['rs'].multiply(aux['f_rs'].subtract(1).multiply(L['rs']).add(1))
    b['u2'] = b['u2'].multiply(f_u2.subtract(1).multiply(L['u2']).add(1))
    if R is not None:                                    # [09/12, emenda 12] outras variáveis (correções já suavizadas)
        t0, n0, u0 = b['tmax_C'], b['tmin_C'], b['RH']
        b['tmax_C'] = t0.add(R['add_tmax'])
        b['tmin_C'] = n0.add(R['add_tmin']).min(b['tmax_C'])
        b['RH'] = u0.add(R['add_ur']).clamp(1, 100)
        b['rs'] = b['rs'].multiply(R['mul_rs'])
        b['u2'] = b['u2'].multiply(R['mul_u2'])
        if R['muda_vpd']:                                # o vpd muda pela diferença da conta FAO-56 (o resto fica)
            b['vpd'] = b['vpd'].add(vpd_fao(b['tmax_C'], b['tmin_C'], b['RH']).subtract(vpd_fao(t0, n0, u0))).max(0)
    b['et_potencial'] = eto_pm(ee, b['tmax_C'], b['tmin_C'], b['RH'], b['u2'], b['rs'], data_str, aux['elev'])
    # [03/12 05h40] copyProperties devolve ee.Element (sem .select): sem o ee.Image(...) o corrigir(..., 'E4') quebrava
    meio = ee.Image(ee.Image.cat([b[n].rename(n) for n in ORDEM]).toFloat().copyProperties(img)
                    .set('system:time_start', img.get('system:time_start')))
    e4 = ee.Image(corrigir(ee, meio, 'E4', info, aux))       # [03/12 05h50] corrigir devolve ee.Element (copyProperties)
    l_esc = L['esc'].multiply(aux['mu_esc']) if 'mu_esc' in aux else L['esc']   # [08/12, emenda 10]
    for n in ('runoff_sup_mm', 'runoff_sub_mm'):
        b[n] = b[n].multiply(ee.Image(1).subtract(l_esc)).add(e4.select(n).multiply(l_esc))
    sm = 'soil_moisture_0_5cm_m3_m3'
    b[sm] = b[sm].multiply(ee.Image(1).subtract(L['solo'])).add(b[sm].min(aux['poro']).multiply(L['solo']))
    if R is not None and R['u0b']:                       # [09/12, emenda 12] U0b por região e mês
        b[sm] = solo_u0b(b[sm], R['u0b'][int(d[4:6])], R['u0b_onde'], aux['poro'])
    out = ee.Image.cat([b[n].rename(n) for n in ORDEM]).toFloat()
    return ee.Image(out.updateMask(img.select('pr_mm').mask()).copyProperties(img)
                    .set('system:time_start', img.get('system:time_start')))


def solo_u0b(sm, u, onde, poro):
    """[11/12, conserto da emenda 12 do D35] U0b só onde ele entra (onde = 1: estados das regiões aceitas, fora do muito
    úmido), limitado a 0,02 e à porosidade; no resto, a umidade volumétrica do solo 0–5 cm fica igual à V18S. Antes o
    limite 0,02–porosidade valia no Brasil inteiro e mudava pixels não tratados (V19R_TECNICA.md de 10/12: NÃO PASSOU)."""
    return sm.where(onde, sm.subtract(u).max(0.02).min(poro))


def celula_img(ee, cli):
    """[08/12, emenda 10] Código da célula região × clima de cada pixel: (2..6) × 10 + clima (0..4); fora: 1×10 + clima."""
    return regiao_fator(ee, CODIGO_REG).multiply(10).add(cli).round().toInt()


def tratamentos_tab(aceitos):
    """Da lista de tratamentos aceitos (V19_TRATAMENTOS.json) às tabelas célula → parâmetro (puro; testado)."""
    import estratos as X
    t = {'mu_pr': {}, 'v18_pr': {}, 'garoa_t': {}, 'garoa_k': {}, 'mu_u2': {}, 'mu_esc': {}}
    for a in aceitos:
        cel = CODIGO_REG[a['regiao']] * 10 + X.CLIMAS.index(a['clima'])
        tipo, p = a['param']
        if a['var'] == 'pr' and tipo == 'mu':
            t['mu_pr'][cel] = float(p)
        elif a['var'] == 'pr' and tipo == 'v18':
            t['v18_pr'][cel] = 1.0
        elif a['var'] == 'pr' and tipo == 'garoa':
            t['garoa_t'][cel], t['garoa_k'][cel] = float(p[0]), float(p[1])
        elif a['var'] in ('u2', 'esc') and tipo == 'mu':
            t[f'mu_{a["var"]}'][cel] = float(p)
    return t


def tratamentos_img(ee, cli):
    arq = os.path.join(SAIDA, 'V19_TRATAMENTOS.json')
    aceitos = json.load(open(arq))['aceitos'] if os.path.exists(arq) else []
    t = tratamentos_tab(aceitos)
    cel = celula_img(ee, cli)
    padrao = {'mu_pr': 1.0, 'v18_pr': 0.0, 'garoa_t': -1.0, 'garoa_k': 1.0, 'mu_u2': 1.0, 'mu_esc': 1.0}
    out = {}
    for k, tab in t.items():
        if tab:
            out[k] = cel.remap(list(tab), list(tab.values()), padrao[k]).toFloat()
        else:
            out[k] = ee.Image.constant(padrao[k]).toFloat()
    out['tratamentos'] = aceitos
    return out


def vpd_fao(tmax, tmin, rh):
    es_ = lambda T: T.expression('0.6108 * exp(17.625 * T / (T + 243.04))', {'T': T})  # noqa: E731
    es = es_(tmax).add(es_(tmin)).divide(2)
    return es.subtract(es.multiply(rh).divide(100)).max(0)


def revisao_tab(aceitos, u0b):
    """[09/12, emenda 12] Da V19R_TRATAMENTOS.json às tabelas célula → parâmetro e mês → região → U0b (puro; testado)."""
    import estratos as X
    t = {k: {} for k in PADRAO_REV}
    solo = set()
    for a in aceitos:
        if a['var'] == 'solo':
            solo.add(a['regiao'])
            continue
        cel = CODIGO_REG[a['regiao']] * 10 + X.CLIMAS.index(a['clima'])
        tipo, p = a['param']
        if a['var'] == 'pr':
            if tipo == 'mu':
                t['mu_pr'][cel] = float(p)
            elif tipo == 'c':
                t['c_pr'][cel] = float(p)
            elif tipo == 'garoa':
                t['garoa_t'][cel], t['garoa_k'][cel] = float(p[0]), float(p[1])
        elif tipo == 'add' and float(p) != 0:
            t[f"add_{a['var']}"][cel] = float(p)
        elif tipo == 'mult' and float(p) != 1:
            t[f"mul_{a['var']}"][cel] = float(p)
    u = {m: {r: float(u0b.get(f'{r}|{m}', 0.0)) for r in sorted(solo)} for m in range(1, 13)} if solo else {}
    return t, u


PADRAO_REV = {'mu_pr': 1.0, 'c_pr': 0.0, 'garoa_t': -1.0, 'garoa_k': 1.0, 'add_tmax': 0.0, 'add_tmin': 0.0,
              'add_ur': 0.0, 'mul_rs': 1.0, 'mul_u2': 1.0}


def revisao_img(ee, cli, terra):
    arq = os.path.join(SAIDA, 'V19R_TRATAMENTOS.json')
    j = json.load(open(arq)) if os.path.exists(arq) else {'aceitos': [], 'u0b': {}}
    t, u = revisao_tab(aceitos_v19r(j), j.get('u0b', {}))
    cel = celula_img(ee, cli)
    R = {}
    for k, tab in t.items():
        img = cel.remap(list(tab), list(tab.values()), PADRAO_REV[k]).toFloat() if tab else ee.Image.constant(PADRAO_REV[k]).toFloat()
        if tab and k.startswith(('add_', 'mul_')):       # correções constantes: transição suave uma vez só (D26)
            img = suavizar(ee, img, terra)
        R[k] = img
    R['muda_vpd'] = any(t[k] for k in ('add_tmax', 'add_tmin', 'add_ur'))
    umido = cli.eq(4)                                    # muito úmido: veto do D38 (o U0b não entra)
    est = ee.FeatureCollection('FAO/GAUL/2015/level1').filter(ee.Filter.eq('ADM0_NAME', 'Brazil'))
    R['u0b'] = {}
    for m, por_reg in u.items():
        img = ee.Image.constant(0).toFloat()
        for r, v in por_reg.items():
            img = img.paint(est.filter(ee.Filter.inList('ADM1_NAME', UFS[r])), v)
        R['u0b'][m] = img.where(umido, 0).toFloat()
    onde = ee.Image.constant(0)                          # [11/12] onde o U0b entra: os mesmos estados, fora do muito úmido
    for r in sorted({r for por_reg in u.values() for r in por_reg}):
        onde = onde.paint(est.filter(ee.Filter.inList('ADM1_NAME', UFS[r])), 1)
    R['u0b_onde'] = onde.where(umido, 0)
    R['aceitos'] = aceitos_v19r(j)
    return R


def fatores_dia(fpr, d, expo=None):
    """[08/12, D35 emenda 9] Fator da precipitação de cada região no dia d, elevado ao expoente da região (V1.9)."""
    expo = expo or {}
    return {r: float(fpr[r][d]) ** float(expo.get(r, 1.0)) for r in REG}


def aplicar(ee, img, etapa, info, aux):
    return corrigir_v18e(ee, img, info, aux) if etapa in V18 else corrigir(ee, img, etapa, info, aux)


def dias_congelados(ee):
    arq = os.path.join(SAIDA, 'dias.json')
    if os.path.exists(arq):
        return json.load(open(arq))
    import sab_pedido as sp
    col = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-01-01')
    ids = col.aggregate_array('system:index').getInfo()
    ver = col.aggregate_array('versao').getInfo()
    dias = [{'id': i[-8:], 'origem': i, 'versao': v} for i, v in zip(ids, ver)]
    os.makedirs(SAIDA, exist_ok=True)
    json.dump(dias, open(arq, 'w'), indent=0)
    print(f'   {len(dias)} dias de 2026 congelados ({sum(x["versao"] == "provisoria_era5" for x in dias)} ERA5)', flush=True)
    return dias


def existentes(ee, col):
    out, tok = set(), None
    while True:
        r = ee.data.listAssets({'parent': col, 'pageSize': 1000, **({'pageToken': tok} if tok else {})})
        out |= {a['name'].split('/')[-1] for a in r.get('assets', [])}
        tok = r.get('nextPageToken')
        if not tok:
            return out


FALHAS_DESDE_MS = 1796223600000   # 02/12/2026 15h UTC: falhas de antes (id do dia errado) não contam
IDS_OK = 'v2'   # [02/12] imagens feitas depois da correção do id do dia (a E1 antiga ficou sem o fator da precipitação)


# [11/12, autorizado pelo responsável] a V19R foi refeita com o U0b só onde entra (solo_u0b): as imagens antigas (ids = v2)
# deixam de valer e são apagadas por apagar_antigos (só no SAB_SIM/V19R); as novas levam ids = v3_u0b
# [11/12 ~19h50, "Pode corrigir os dois" do responsável] o Sul volta à V1.8 (FORA_V19R): as imagens v3_u0b deixam de
# valer e a V19R é refeita com ids = v4_sem_sul.
IDS_OK_ETAPA = {'V19R': 'v4_sem_sul'}

# [11/12 ~19h50] Desvio declarado da emenda 12 do D35, pedido pelo responsável ("Pode corrigir os dois", 11/12 19h50,
# caminho conservador): o U0b do solo NÃO entra no Sul. Na conferência (V19R_DECISAO.md, SMAP L3, 124 pontos) o Sul só
# melhorou em 1 de 8 métricas (MAE de jan–jun, p de Holm 0,036), sem veto. A V19R_TRATAMENTOS.json fica como a análise
# saiu; o filtro vale em todo lugar que lê a lista (sim.revisao_img, sem_tratamentos e v19r.tecnica).
FORA_V19R = (('solo', 'Sul'),)


def aceitos_v19r(j):
    """Os tratamentos da V19R_TRATAMENTOS.json que entram, sem os de FORA_V19R (puro; testado)."""
    return [a for a in j.get('aceitos', []) if (a['var'], a['regiao']) not in FORA_V19R]


def ids_ok(col):
    return IDS_OK_ETAPA.get(col.rstrip('/').split('/')[-1], IDS_OK)


def validos(ee, col):
    return set(ee.ImageCollection(col).filter(ee.Filter.eq('ids', ids_ok(col))).aggregate_array('system:index').getInfo())


def apagar_antigos(ee, col):
    """[02/12, autorizado pelo responsável] Apaga, só dentro do SAB_SIM e só a partir da E1, as imagens feitas antes da
    correção do id do dia (sem a propriedade ids = v2). Com a correção, a etapa é refeita sozinha."""
    if col.endswith('/E0'):
        return
    velhos = sorted(existentes(ee, col) - validos(ee, col))
    for i in velhos:
        ee.data.deleteAsset(destino_ok(f'{col}/{i}'))
    if velhos:
        print(f'   {col}: {len(velhos)} imagens antigas apagadas (feitas antes da correção do id do dia)', flush=True)


def garantir(ee, path, tipo):
    try:
        ee.data.getAsset(path)
    except Exception:  # noqa: BLE001
        ee.data.createAsset({'type': tipo}, destino_ok(path) if path != SIM else path)
        print(f'   criado {tipo}: {path}', flush=True)


def montar_aux(ee, etapa, dias):
    if etapa in V18:                                     # [03/12, passo 3] tudo o que E1–E5 usam + o λ de cada correção
        aux = {}
        for e in ETAPAS[1:]:
            aux.update(montar_aux(ee, e, dias))
        dec, cli = decisao_v18(), clima_img(ee)
        aux['lam'] = {v: lam_img(ee, dec[v], cli) for v in ('pr', 'rs', 'u2', 'esc', 'solo')}
        if etapa in ('V19S', 'V19T'):                    # [08/12, D35 emenda 9]
            aux['exp_pr'] = dict(EXP_PR_V19)
        if etapa == 'V19T':                              # [08/12, D35 emenda 10] tratamentos aprovados por célula
            aux.update(tratamentos_img(ee, cli))
        if etapa in SUAVE:                               # [03/12, D26] fatores por região com transição suave
            aux['terra'] = terra_img(ee)
            aux['f_rs'] = suavizar(ee, aux['f_rs'], aux['terra'])
            aux['f_u2'] = suavizar(ee, aux['f_u2'], aux['terra'])
        if etapa == 'V19R':                              # [09/12, D35 emenda 12] tratamentos aceitos por célula
            aux['rev'] = revisao_img(ee, cli, aux['terra'])
            if any(a['var'] == 'pr' and a['param'][0] == 'garoa' for a in aux['rev']['aceitos']):
                aux['garoa_t'], aux['garoa_k'] = aux['rev']['garoa_t'], aux['rev']['garoa_k']
        return aux
    aux = {}
    if etapa in ('E1', 'E2', 'E3'):
        checar_ufs(ee)
    if etapa == 'E1':
        aux['fpr'] = fatores_pr_diarios()
    if etapa in ('E2', 'E3'):
        aux['elev'] = ee.Image('USGS/SRTMGL1_003').unmask(0)
        aux['f_rs'] = regiao_fator(ee, FATOR_RS)
        aux['f_u2'] = regiao_fator(ee, FATOR_U2)
    if etapa == 'E4':
        import d11_extrair as d11
        base = ee.ImageCollection(f'{SIM}/E0')
        ultimo = max(ymd(x) for x in dias if x['versao'] == 'provisoria_era5')
        aux['k3'] = {m: k3_do_mes(ee, base, m, ultimo) for m in range(1, 13)
                     if any(ymd(x)[4:6] == f'{m:02d}' and x['versao'] == 'provisoria_era5' for x in dias)}
        aux['f_rsub'] = {m: d11.fator_rsub(m) for m in range(1, 13)}
    if etapa == 'E5':
        aux['poro'] = porosidade(ee)
    return aux


def ensaio(etapas=None):
    if etapas in (['V19T'], ['V19R']) and sem_tratamentos(etapas[0]):
        print(f'{etapas[0]}: nenhum tratamento aceito; sem ensaio.', flush=True)
        return
    """[02/12, pedido do responsável] Ensaio curto com dados reais antes de soltar a cadeia: cada etapa E1–E5 aplicada
    a 2 dias da E0 (1 de janeiro e um dia ERA5 de novembro), exportada em SAB_SIM/ENSAIO, esperando o fim das
    exportações. Pega em minutos o erro que antes só aparecia depois de horas de fila."""
    ee = _ee()
    garantir(ee, SIM, 'FOLDER')
    col = f'{SIM}/ENSAIO'
    garantir(ee, col, 'IMAGE_COLLECTION')
    dias = dias_congelados(ee)
    era = [x for x in dias if x['versao'] == 'provisoria_era5']
    teste = [era[0], [x for x in era if ymd(x)[4:6] == '11'][-1]]
    regiao = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil')).geometry().bounds()
    # [02/12] retomável: a fila de exportações do Earth Engine é a mesma da E1 (centenas de dias); imagem já pronta e
    # exportação ainda na fila não são refeitas, e o tempo esgotado sai com código 3 (a fila chama de novo)
    prontos = existentes(ee, col)
    tarefas = ee.data.getTaskList()
    ativos = {t['description'].rsplit('_', 1)[0] for t in tarefas
              if t.get('state') in ('READY', 'RUNNING') and t.get('description', '').startswith('ENSAIO_')}
    pedidos = []
    etapas = etapas or ETAPAS[1:]
    for etapa in etapas:
        aux = None
        for x in teste:
            nome = f'{etapa}_{x["id"]}'
            pedidos.append(nome)
            if nome in prontos or f'ENSAIO_{nome}' in ativos:
                continue
            aux = aux or montar_aux(ee, etapa, dias)
            img = aplicar(ee, ee.Image(f'{SIM}/E0/{x["id"]}'), etapa, x, aux)
            ee.batch.Export.image.toAsset(image=ee.Image(img).set({'ensaio': 1}), description=f'ENSAIO_{nome}_{int(time.time())}',
                                          assetId=destino_ok(f'{col}/{nome}'), region=regiao, crs='EPSG:4326',
                                          crsTransform=TRANSFORM, maxPixels=1e13).start()
            print(f'   ensaio: enviada {nome}', flush=True)
    limite = time.time() + 60 * min(float(os.environ.get('TEMPO_MAX_MIN') or 40), 40)
    while True:
        prontos = existentes(ee, col)
        falta = [n for n in pedidos if n not in prontos]
        if not falta:
            break
        tarefas = ee.data.getTaskList()
        ativos = {t['description'].rsplit('_', 1)[0] for t in tarefas if t.get('state') in ('READY', 'RUNNING')}
        ruins = {}
        for t in tarefas:
            d_ = t.get('description', '')
            if t.get('state') == 'FAILED' and d_.startswith('ENSAIO_') and d_.rsplit('_', 1)[0][7:] in falta \
                    and d_.rsplit('_', 1)[0] not in ativos:
                ruins[d_] = t.get('error_message', '?')
        if ruins:
            for d_, m_ in ruins.items():
                print(f'   ❌ {d_}: {m_[:300]}', flush=True)
            raise RuntimeError(f'ensaio: {len(ruins)} exportações falharam')
        print(f'   ensaio: {len(pedidos) - len(falta)} de {len(pedidos)} prontas; '
              f'{sum(t.get("state") in ("READY", "RUNNING") for t in tarefas)} exportações na fila do projeto', flush=True)
        if time.time() > limite:
            print('Exportações ainda na fila do Earth Engine; a próxima rodada retoma daqui.', flush=True)
            raise SystemExit(3)
        time.sleep(60)
    alvo = {'E1': 'pr_mm', 'E2': 'rs', 'E3': 'u2', 'E4': 'runoff_sup_mm'}
    for e_ in V18:
        if e_ in etapas and decisao_v18()['pr']['A']:
            alvo[e_] = 'pr_mm'
    for etapa in etapas:
        mudou = False
        for x in teste:
            img = ee.Image(f'{col}/{etapa}_{x["id"]}')
            b = img.bandNames().getInfo()
            if b != ORDEM:
                raise RuntimeError(f'ensaio {etapa} {x["id"]}: bandas {b}')
            m = img.reduceRegion(ee.Reducer.mean(), regiao, 50000, maxPixels=1e9).getInfo()
            base = ee.Image(f'{SIM}/E0/{x["id"]}').reduceRegion(ee.Reducer.mean(), regiao, 50000, maxPixels=1e9).getInfo()
            mud = {k_: f'{base[k_]:.3g} → {m[k_]:.3g}' for k_ in ORDEM
                   if m.get(k_) is not None and base.get(k_) is not None and abs(m[k_] - base[k_]) > 1e-6 * max(1, abs(base[k_]))}
            if any(m.get(k_) is None for k_ in ORDEM):
                raise RuntimeError(f'ensaio {etapa} {x["id"]}: banda vazia {[k_ for k_ in ORDEM if m.get(k_) is None]}')
            print(f'   {etapa} {x["id"]}: muda {mud or "nada"}', flush=True)
            mudou |= alvo.get(etapa) in mud
        if etapa in alvo and not mudou:
            raise RuntimeError(f'ensaio {etapa}: a banda corrigida ({alvo[etapa]}) não mudou em nenhum dos 2 dias')
    print(f'✅ ensaio da cascata: {", ".join(etapas)} exportam com dados reais', flush=True)


def sem_tratamentos(etapa='V19T'):
    """[08/12, emenda 10] Sem tratamento aceito, a V19T seria igual à V19S: não roda (as tarefas seguintes também não).
    [09/12, emenda 12] O mesmo para a V19R (V19R_TRATAMENTOS.json)."""
    arq = os.path.join(SAIDA, 'V19R_TRATAMENTOS.json' if etapa == 'V19R' else 'V19_TRATAMENTOS.json')
    if not os.path.exists(arq):
        return False
    j = json.load(open(arq))
    return not (aceitos_v19r(j) if etapa == 'V19R' else j['aceitos'])


def exportar(etapa):
    if etapa in ('V19T', 'V19R') and sem_tratamentos(etapa):
        print(f'{etapa}: nenhum tratamento aceito; a V1.9 fica como está (nada a simular).', flush=True)
        return
    ee = _ee()
    import sab_pedido as sp
    garantir(ee, SIM, 'FOLDER')
    col = f'{SIM}/{etapa}'
    garantir(ee, col, 'IMAGE_COLLECTION')
    dias = dias_congelados(ee)
    ant = anterior(etapa)
    ant = FONTE_IMG.get(etapa, ant)                      # [08/12] a V19S sai da E0 (compara com a V18S nos testes)
    if etapa != 'E0':
        apagar_antigos(ee, col)
        prontos_ant = existentes(ee, f'{SIM}/{ant}')
        if ant != 'E0':
            prontos_ant &= validos(ee, f'{SIM}/{ant}')
        if len(prontos_ant) < len(dias):
            raise RuntimeError(f'a etapa anterior ({ant}) não está completa: {len(prontos_ant)} de {len(dias)}')
    aux = montar_aux(ee, etapa, dias)
    regiao = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil')).geometry().bounds()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    while True:
        prontos = existentes(ee, col)
        tarefas = ee.data.getTaskList()
        ativos = {t['description'] for t in tarefas if t.get('state') in ('READY', 'RUNNING')}
        # [02/12, auditoria item 2] exportação que falha não é reenviada para sempre: 2 falhas do mesmo dia (desde a
        # correção do id do dia, nas últimas 24 h) param a etapa com o erro do Earth Engine
        desde = max(FALHAS_DESDE_MS, (time.time() - 86400) * 1000)
        falhas = {}
        for t in tarefas:
            if t.get('state') == 'FAILED' and t.get('description', '').startswith(f'SIM_{etapa}_') \
                    and float(t.get('creation_timestamp_ms', 0)) >= desde \
                    and t['description'].split(f'SIM_{etapa}_')[1] not in prontos:
                falhas.setdefault(t['description'], []).append(t.get('error_message', '?'))
        ruins = {d_: m_ for d_, m_ in falhas.items() if len(m_) >= 2}
        if ruins:
            for d_, m_ in list(ruins.items())[:5]:
                print(f'   {d_}: falhou {len(m_)}× — {m_[-1][:300]}', flush=True)
            raise RuntimeError(f'{etapa}: {len(ruins)} dias com exportação falhando 2× ou mais; parado (sem reenvio)')
        falta = [x for x in dias if x['id'] not in prontos]
        print(f'   {etapa}: {len(prontos)} de {len(dias)} dias prontos; {len(ativos)} tarefas ativas', flush=True)
        if not falta:
            break
        enviados = 0
        for x in falta:
            desc = f'SIM_{etapa}_{x["id"]}'
            if desc in ativos or enviados >= 300:
                continue
            if etapa == 'E0':
                img = ee.Image(f'{sp.SAB}/{x["origem"]}')
                img = ee.Image(img).select(ORDEM).toFloat().copyProperties(img) \
                    .set('system:time_start', img.get('system:time_start'))
            else:
                img = aplicar(ee, ee.Image(f'{SIM}/{ant}/{x["id"]}'), etapa, x, aux)
            img = ee.Image(img).set({'etapa': etapa, 'etapa_nome': NOMES[etapa], 'simulacao': 'D34', 'ids': ids_ok(col),
                                     **({'exp_pr': json.dumps(aux['exp_pr'], sort_keys=True)} if 'exp_pr' in aux else {})})
            ee.batch.Export.image.toAsset(image=img, description=desc, assetId=destino_ok(f'{col}/{x["id"]}'),
                                          region=regiao, crs='EPSG:4326', crsTransform=TRANSFORM, maxPixels=1e13).start()
            enviados += 1
        print(f'   {etapa}: {enviados} exportações enviadas', flush=True)
        if time.time() > limite:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            raise SystemExit(3)
        time.sleep(120)
    print(f'✅ {etapa} ({NOMES[etapa]}): {len(dias)} dias no {col}', flush=True)


def sintetico():
    assert destino_ok(f'{SIM}/E1/20260101')
    for ruim in ('projects/clima-492922/assets/SAB_V1/20260101', f'{SIM}x/E1', 'projects/x/SAB_SIM/E1'):
        try:
            destino_ok(ruim)
            raise AssertionError(ruim)
        except RuntimeError:
            pass
    f = fatores_pr_diarios()
    import d26_bordas as B
    import pandas as pd
    for k, reg in enumerate(REG):
        s = pd.Series(f[reg])
        s.index = pd.to_datetime(s.index)
        for m in range(1, 13):
            alvo = 1.0 if reg in ('Norte', 'Sudeste') else B.RAZAO_C3[m][k]
            assert abs(s[s.index.month == m].mean() / alvo - 1) < 0.01, (reg, m)
        assert np.abs(np.diff(np.log(s.to_numpy()))).max() < 0.02, reg       # sem salto > 2% de um dia para o outro
    assert ymd({'id': '26_01_01'}) == '20260101' and ymd('20261231') == '20261231'
    # [08/12, D35 emenda 9] V1.9: Sul sem fator, Nordeste e Centro-Oeste com a raiz do fator, o resto igual à V1.8
    d0 = '20260115'
    fv = fatores_dia(f, d0, EXP_PR_V19)
    assert fv['Sul'] == 1.0 and fv['Norte'] == f['Norte'][d0] == 1.0 and fv['Sudeste'] == 1.0, fv
    for r in ('Nordeste', 'Centro-Oeste'):
        assert abs(fv[r] - f[r][d0] ** 0.5) < 1e-12 and abs(fv[r] ** 2 - f[r][d0]) < 1e-9, (r, fv[r], f[r][d0])
    assert fatores_dia(f, d0) == {r: f[r][d0] for r in REG}                  # sem expoente = V1.8
    assert anterior('V19S') == 'V18S' and FONTE_IMG['V19S'] == 'E0' and 'V19S' in V18 and 'V19S' in SUAVE
    # [08/12, emenda 10] tabela de tratamentos por célula
    tt = tratamentos_tab([{'regiao': 'Sul', 'clima': 'úmido', 'var': 'pr', 'param': ['mu', 0.5]},
                          {'regiao': 'Nordeste', 'clima': 'semiárido', 'var': 'pr', 'param': ['garoa', [0.3, 1.04]]},
                          {'regiao': 'Centro-Oeste', 'clima': 'úmido', 'var': 'pr', 'param': ['v18', None]},
                          {'regiao': 'Nordeste', 'clima': 'semiárido', 'var': 'u2', 'param': ['mu', 0.25]},
                          {'regiao': 'Norte', 'clima': 'muito úmido', 'var': 'esc', 'param': ['mu', 0.0]}])
    assert tt['mu_pr'] == {63: 0.5} and tt['garoa_t'] == {30: 0.3} and tt['garoa_k'] == {30: 1.04}
    assert tt['v18_pr'] == {43: 1.0} and tt['mu_u2'] == {30: 0.25} and tt['mu_esc'] == {24: 0.0}
    assert len({CODIGO_REG[r] * 10 + c for r in REG for c in range(5)}) == 25 and min(CODIGO_REG.values()) == 2
    # [09/12, emenda 12] V19R: tabelas por célula e U0b por região e mês
    rt, ru = revisao_tab([{'var': 'pr', 'regiao': 'Sul', 'clima': 'úmido', 'param': ['mu', 0.5]},
                          {'var': 'pr', 'regiao': 'Norte', 'clima': 'muito úmido', 'param': ['c', 0.9]},
                          {'var': 'tmax', 'regiao': 'Sudeste', 'clima': 'úmido', 'param': ['add', -0.4]},
                          {'var': 'u2', 'regiao': 'Nordeste', 'clima': 'semiárido', 'param': ['mult', 1.0]},
                          {'var': 'solo', 'regiao': 'Sul', 'clima': 'menos o muito úmido', 'param': ['u0b', 'Sul']}],
                         {'Sul|1': 0.05, 'Norte|1': 0.1})
    import estratos as X_
    cu = X_.CLIMAS.index('úmido')
    assert rt['mu_pr'] == {60 + cu: 0.5} and rt['c_pr'] == {20 + X_.CLIMAS.index('muito úmido'): 0.9}
    assert rt['add_tmax'] == {50 + cu: -0.4} and rt['mul_u2'] == {} and ru[1] == {'Sul': 0.05} and ru[2] == {'Sul': 0.0}
    assert 'V19R' in V18 and 'V19R' in SUAVE and FONTE_IMG['V19R'] == 'E0' and anterior('V19R') == 'V18S'
    j_ = {'aceitos': [{'var': 'solo', 'regiao': 'Sudeste', 'clima': 'menos o muito úmido', 'param': ['u0b', 'Sudeste']},
                      {'var': 'solo', 'regiao': 'Sul', 'clima': 'menos o muito úmido', 'param': ['u0b', 'Sul']}]}
    assert [a['regiao'] for a in aceitos_v19r(j_)] == ['Sudeste'], 'o Sul não entra na V19R'
    _, u_ = revisao_tab(aceitos_v19r(j_), {'Sudeste|1': 0.01, 'Sul|1': 0.02})
    assert set(u_[1]) == {'Sudeste'}, u_
    assert ids_ok(f'{SIM}/V19R') == 'v4_sem_sul' and ids_ok(f'{SIM}/V18S') == IDS_OK == ids_ok(f'{SIM}/E1')
    # [11/12] U0b só onde entra: fora dele (Norte, muito úmido, regiões sem U0b) a umidade do solo fica igual à V18S,
    # mesmo abaixo de 0,02 ou acima da porosidade; onde entra, subtrai e limita a 0,02–porosidade
    class _Img:                                                              # imagem de mentira (numpy), mesmos métodos do ee.Image
        def __init__(s, a):
            s.a = np.asarray(a, dtype=float)

        def _v(s, o):
            return o.a if isinstance(o, _Img) else o

        def subtract(s, o):
            return _Img(s.a - s._v(o))

        def max(s, o):
            return _Img(np.maximum(s.a, s._v(o)))

        def min(s, o):
            return _Img(np.minimum(s.a, s._v(o)))

        def where(s, t, v):                                                  # ee.Image.where: troca onde t ≠ 0
            return _Img(np.where(s._v(t) != 0, s._v(v), s.a))
    v18 = _Img([0.50, 0.01, 0.30, 0.25, 0.47, 0.035, 0.40])
    poro = _Img([0.45, 0.45, 0.45, 0.45, 0.46, 0.45, 0.45])
    u_ = _Img([0.0, 0.0, 0.0, 0.03, -0.02, 0.03, 0.0])
    onde_ = _Img([0, 0, 0, 1, 1, 1, 0])                                      # 3 primeiros e o último: não tratados
    got = solo_u0b(v18, u_, onde_, poro).a
    assert np.allclose(got, [0.50, 0.01, 0.30, 0.22, 0.46, 0.02, 0.40]), list(got)
    arq = os.path.join(SAIDA, 'dias.json')
    if os.path.exists(arq):                                                  # cada dia congelado acha o seu fator
        dias = json.load(open(arq))
        assert all(ymd(x) in f['Sul'] for x in dias), 'dia congelado sem fator da precipitação'
    print('✅ teste sintético da simulação: ok (só grava no SAB_SIM; fator da precipitação com a média do mês e sem salto)',
          flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('CASCATA_SINTETICO') != '1':
        if sys.argv[1] == 'ensaio':
            ensaio()
        elif sys.argv[1] == 'ensaio_v18e':
            ensaio(['V18E'])
        elif sys.argv[1] == 'ensaio_v18s':
            ensaio(['V18S'])
        elif sys.argv[1] == 'ensaio_v19s':
            ensaio(['V19S'])
        elif sys.argv[1] == 'ensaio_v19t':
            ensaio(['V19T'])
        elif sys.argv[1] == 'ensaio_v19r':
            ensaio(['V19R'])
        else:
            exportar(sys.argv[1])
