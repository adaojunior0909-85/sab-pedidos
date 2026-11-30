# Anomalia atual para o mapa da capa da página de pedido (pedido do responsável em 30/11/2026: "mostrar a anomalia
# atual, por exemplo Sul mais chuvoso e Norte mais quente"). Só leitura no Earth Engine.
#
# REGRAS FIXADAS ANTES DE RODAR (30/11/2026, 20h20, antes de olhar qualquer número):
#   Janelas: "últimos 30 dias" = os 30 dias mais recentes do SAB_V1 cuja fonte NÃO é o GFS (ERA5-Land calibrado ou
#            definitivo); "próximos dias" = os dias de fonte GFS a partir de hoje (Brasília), até 15.
#   Normal:  média 1961–2025 do SAB nos mesmos dias do ano (filtro por dia do ano; soma por década).
#   Precipitação: anomalia em % = (média diária da janela / média diária normal − 1) × 100. Onde a normal é
#            < 0,5 mm/dia o pixel fica cinza ("período seco": a % não faz sentido). Escala do mapa: −100 a +100 %.
#   Temperatura máxima e mínima do ar: anomalia em °C (janela − normal). Escala: −4 a +4 °C.
#   Regiões (IBGE, pelos estados do GAUL 2025): precipitação = soma da janela / soma normal − 1 (todos os pixels);
#            temperaturas = média das diferenças. Frase: precipitação "acima" se ≥ +20 %, "abaixo" se ≤ −20 %,
#            senão "perto do normal"; temperaturas "acima" se ≥ +0,5 °C, "abaixo" se ≤ −0,5 °C, senão "perto do
#            normal". Destaques: a região de maior |anomalia| da precipitação e a de maior |anomalia| da temperatura
#            máxima do ar, só se passarem do limite.
#   Emenda 1 (30/11/2026, 21h, pedido do responsável; só a apresentação, as regras acima não mudam): mapas também
#            com o VALOR da janela (precipitação total em mm; médias das temperaturas em °C) e destaques com o valor,
#            o normal e a diferença. Escalas: precipitação 0 a 500 mm × dias/30; temperatura máxima 18 a 38 °C;
#            temperatura mínima 6 a 26 °C.
#   Emenda 2 (30/11/2026, 21h40, antes de rodar; o responsável achou estranho o bloco cinza no litoral do CE/RN):
#            no mapa da precipitação em %, onde a normal é < 0,5 mm/dia a base passa a ser 0,5 mm/dia:
#            % = (média da janela − normal) / max(normal; 0,5) × 100. Sem cinza. As frases por região não mudam.
#   Emenda 3 (30/11/2026, 22h; o responsável leu 25–47 mm como "0 mm" na escala contínua): o mapa do VALOR da
#            precipitação passa a ser em faixas fixas, cada uma com sua cor: 0–10, 10–25, 25–50, 50–75, 75–100,
#            100–150, 150–200, 200–300 e > 300 mm, em três famílias de cor (marrom→amarelo: pouca; verde: média;
#            azul: muita; pedido do responsável). Só a apresentação; os números não mudam.
#   Aviso fixo: 2026 ainda sem a correção V1.8 da precipitação por região (D5/D6); previsão GFS tem erro maior.
#
# Saídas: pesquisa/dados/capa_anomalia/<ultimos30|proximos>_<precipitacao|tmax|tmin>.png e resumo.json
#     python pesquisa/capa_anomalia.py            (SAB_TESTE=1: só o teste sintético, sem Earth Engine)
import json
import os
import sys
import unicodedata
from datetime import datetime, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
SAIDA = os.path.join(AQUI, 'dados', 'capa_anomalia')
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
SECO = 0.5            # mm/dia
LIM_PR, LIM_T = 20.0, 0.5
PAL_PR = ['8c510a', 'bf812d', 'dfc27d', 'f6e8c3', 'f5f5f5', 'c7eae5', '80cdc1', '35978f', '01665e']
PAL_T = ['2166ac', '4393c3', '92c5de', 'd1e5f0', 'f7f7f7', 'fddbc7', 'f4a582', 'd6604d', 'b2182b']
CHUVA = ['e8d9a8', 'c9dcae', '9fd0c9', '6db3d1', '3f93c6', '1b6fac', '0b4f8a', '062d57']   # as do capa_mapa.py
TEMP = ['313695', '4575b4', '74add1', 'abd9e9', 'fee090', 'fdae61', 'f46d43', 'd73027', 'a50026']
FAIXAS_MM = [0, 10, 25, 50, 75, 100, 150, 200, 300]
CORES_FAIXAS = ['8c510a', 'd8a35d', 'f6e08b', 'c7e9a0', '7fc97f', '2e9e5b', '6baed6', '2171b5', '08306b']   # marrom→amarelo, verde, azul
NOMES = {'precipitacao': 'precipitação', 'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar'}


# ---------------------------------------------------------------- contas (as mesmas no teste sintético e no real)
def anomalias(obs, nor):
    """obs/nor: dicionários com médias diárias por pixel (pr, tmax, tmin). Devolve as três anomalias por pixel."""
    pr = (obs['pr'] - nor['pr']) / np.maximum(nor['pr'], SECO) * 100          # emenda 2: base mínima de 0,5 mm/dia
    pr = np.where(np.isfinite(obs['pr']) & np.isfinite(nor['pr']), pr, np.nan)
    seco = np.isfinite(nor['pr']) & (nor['pr'] < SECO) & np.isfinite(obs['pr'])
    return {'precipitacao': pr, 'tmax': obs['tmax'] - nor['tmax'], 'tmin': obs['tmin'] - nor['tmin'], 'seco': seco}


def por_regiao(obs, nor, reg, dias=30):
    out = {}
    for k, nome in enumerate(REGIOES, 1):
        m = (reg == k) & np.isfinite(obs['pr']) & np.isfinite(nor['pr'])
        if m.sum() < 10:
            continue
        sp_, sn = obs['pr'][m].sum(), nor['pr'][m].sum()
        out[nome] = {'precipitacao_pct': round(float((sp_ / sn - 1) * 100), 1) if sn > 0 else None,
                     'tmax_C': round(float(np.nanmean(obs['tmax'][m] - nor['tmax'][m])), 2),
                     'tmin_C': round(float(np.nanmean(obs['tmin'][m] - nor['tmin'][m])), 2),
                     'precipitacao_mm': round(float(obs['pr'][m].mean() * dias), 1),
                     'precipitacao_normal_mm': round(float(nor['pr'][m].mean() * dias), 1),
                     'tmax_media_C': round(float(np.nanmean(obs['tmax'][m])), 2),
                     'tmax_normal_C': round(float(np.nanmean(nor['tmax'][m])), 2),
                     'tmin_media_C': round(float(np.nanmean(obs['tmin'][m])), 2),
                     'tmin_normal_C': round(float(np.nanmean(nor['tmin'][m])), 2)}
    return out


def _num(x, casas=0):
    return f'{x:+.{casas}f}'.replace('.', ',').replace('-', '−')


def frases(regs):
    linhas = []
    for nome, r in regs.items():
        p, t = r['precipitacao_pct'], r['tmax_C']
        sp_ = ('perto do normal' if p is None or abs(p) < LIM_PR else
               f'{abs(p):.0f}% {"acima" if p > 0 else "abaixo"} do normal')
        st = ('perto do normal' if abs(t) < LIM_T else
              f'{abs(t):.1f} °C {"acima" if t > 0 else "abaixo"} do normal'.replace('.', ','))
        linhas.append({'regiao': nome, 'texto': f'precipitação {sp_}; temperatura máxima do ar {st}'})
    dest = []
    cand = [(abs(r['precipitacao_pct']), n, r['precipitacao_pct']) for n, r in regs.items()
            if r['precipitacao_pct'] is not None and abs(r['precipitacao_pct']) >= LIM_PR]
    if cand:
        _, n, p = max(cand)
        r = regs[n]
        dest.append({'regiao': n, 'var': 'precipitacao', 'valor': p,
                     'texto': f'{n}: precipitação de {r["precipitacao_mm"]:.0f} mm (normal {r["precipitacao_normal_mm"]:.0f} mm, '
                              f'{_num(p)}%)'})
    cand = [(abs(r['tmax_C']), n, r['tmax_C']) for n, r in regs.items() if abs(r['tmax_C']) >= LIM_T]
    if cand:
        _, n, t = max(cand)
        r = regs[n]
        dest.append({'regiao': n, 'var': 'tmax', 'valor': t,
                     'texto': f'{n}: temperatura máxima do ar média de {r["tmax_media_C"]:.1f} °C (normal '
                              f'{r["tmax_normal_C"]:.1f} °C, {_num(t, 1)} °C)'.replace('.', ',')})
    return linhas, dest


def png_faixas(v, arq, escala=2):
    from PIL import Image
    cores = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in CORES_FAIXAS], float)
    k = np.clip(np.searchsorted(FAIXAS_MM, np.nan_to_num(v), side='right') - 1, 0, len(cores) - 1)
    alfa = np.where(np.isfinite(v), 255, 0)
    img = Image.fromarray(np.dstack([cores[k], alfa]).astype(np.uint8), 'RGBA')
    img.resize((img.width * escala, img.height * escala), Image.NEAREST).save(arq, optimize=True)


def png(v, seco, vmin, vmax, paleta, arq, escala=2):
    from PIL import Image
    cores = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in paleta], float)
    x = np.clip((v - vmin) / (vmax - vmin), 0, 1) * (len(cores) - 1)
    k = np.clip(np.floor(np.nan_to_num(x)).astype(int), 0, len(cores) - 2)
    f = (np.nan_to_num(x) - k)[..., None]
    rgb = cores[k] * (1 - f) + cores[k + 1] * f
    rgb[seco] = [176, 176, 176]
    alfa = np.where(np.isfinite(v) | seco, 255, 0)
    img = Image.fromarray(np.dstack([rgb, alfa]).astype(np.uint8), 'RGBA')
    img.resize((img.width * escala, img.height * escala), Image.NEAREST).save(arq, optimize=True)


# ---------------------------------------------------------------- teste sintético (regras conferidas antes do real)
def teste():
    n = 40
    nor = {'pr': np.full((n, n), 4.0), 'tmax': np.full((n, n), 30.0), 'tmin': np.full((n, n), 20.0)}
    obs = {'pr': np.full((n, n), 4.0), 'tmax': np.full((n, n), 30.0), 'tmin': np.full((n, n), 20.0)}
    reg = np.zeros((n, n), int)
    reg[:20, :20], reg[:20, 20:], reg[20:, :20], reg[20:, 20:] = 1, 2, 4, 5   # Norte, Nordeste, Sudeste, Sul
    obs['pr'][20:, 20:] = 6.0                 # Sul +50 %
    obs['tmax'][:20, :20] = 31.2              # Norte +1,2 °C
    nor['pr'][:20, 20:30] = 0.2               # parte do Nordeste em período seco
    obs['pr'][:20, 20:30] = 1.0
    obs['pr'][0, 0] = np.nan                  # pixel sem dado
    a = anomalias(obs, nor)
    assert abs(a['precipitacao'][30, 30] - 50) < 1e-9 and abs(a['tmax'][5, 5] - 1.2) < 1e-9
    assert a['seco'][5, 25] and abs(a['precipitacao'][5, 25] - 160) < 1e-9 and not a['seco'][0, 0]
    assert np.isnan(a['precipitacao'][0, 0])
    r = por_regiao(obs, nor, reg)
    assert abs(r['Sul']['precipitacao_mm'] - 180) < 0.1 and abs(r['Sul']['precipitacao_normal_mm'] - 120) < 0.1
    assert abs(r['Norte']['tmax_media_C'] - 31.2) < 0.01 and abs(r['Norte']['tmax_normal_C'] - 30) < 0.01
    assert abs(r['Sul']['precipitacao_pct'] - 50) < 0.1 and abs(r['Norte']['tmax_C'] - 1.2) < 0.01
    assert 'Centro-Oeste' not in r
    linhas, dest = frases(r)
    # o Nordeste tem metade seca com 5× a normal: soma/soma = (10×1 + 10×4)/(10×0,2 + 10×4) − 1 = +19 % → não passa
    assert abs(r['Nordeste']['precipitacao_pct'] - 19.05) < 0.1 and dest[0]['regiao'] == 'Sul', (r, dest)
    assert dest[1]['regiao'] == 'Norte' and '+1,2 °C' in dest[1]['texto'] and '31,2 °C (normal 30,0 °C' in dest[1]['texto']
    assert dest[0]['texto'] == 'Sul: precipitação de 180 mm (normal 120 mm, +50%)', dest[0]['texto']
    assert any('Sul' == l['regiao'] and '50% acima' in l['texto'] for l in linhas)
    assert any('Sudeste' == l['regiao'] and 'precipitação perto do normal' in l['texto'] for l in linhas)
    v = np.array([[0, 9.9, 10, 30], [47, 299, 300, np.nan]])
    k = np.clip(np.searchsorted(FAIXAS_MM, np.nan_to_num(v), side='right') - 1, 0, 8)
    assert k.tolist() == [[0, 0, 1, 2], [2, 7, 8, 0]], k
    print('✅ teste sintético da anomalia: ok (Sul +50 %, Norte +1,2 °C, Nordeste +19 % fica "perto do normal")')


# ---------------------------------------------------------------- Earth Engine (só leitura)
def _sem_acento(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().strip()


def main():
    import ee
    sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
    import sab_pedido as sp
    import escoamento_camels as ec  # noqa: F401  (inicializa o Earth Engine)
    DX = sp.TRANSFORM[0]
    X0, Y0 = sp.TRANSFORM[2], sp.TRANSFORM[5]
    W = H = 394
    GRADE = {'dimensions': {'width': W, 'height': H}, 'crsCode': 'EPSG:4326',
             'affineTransform': {'scaleX': DX, 'shearX': 0, 'translateX': X0, 'shearY': 0, 'scaleY': -DX,
                                 'translateY': Y0}}
    BANDAS = ['pr_mm', 'tmax_C', 'tmin_C']
    FONTE_GFS = 'NOAA/GFS0P25 (rodada 00Z)'

    def pixels(img):
        for t in range(4):
            try:
                a = ee.data.computePixels({'expression': img, 'fileFormat': 'NUMPY_NDARRAY', 'grid': GRADE})
                return {k: np.array(a[k], float) for k in a.dtype.names}
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {str(e)[:160]}', flush=True)
        raise RuntimeError('computePixels não deu')

    def soma(col):
        col = col.map(lambda i: ec.padronizar(i).select(BANDAS))
        return pixels(col.sum().addBands(col.select('pr_mm').count().rename('n')).toFloat())

    def media(s):
        n = np.where(s['n'] > 0, s['n'], np.nan)
        return {'pr': s['pr_mm'] / n, 'tmax': s['tmax_C'] / n, 'tmin': s['tmin_C'] / n}

    def normal(d0, d1):
        j0, j1 = d0.timetuple().tm_yday, d1.timetuple().tm_yday   # calendarRange dá a volta no fim do ano
        tot = None
        for a0 in range(1961, 2026, 10):
            col = ee.ImageCollection(sp.SAB).filterDate(f'{a0}-01-01', f'{min(a0 + 9, 2025) + 1}-01-01').filter(
                ee.Filter.calendarRange(j0, j1, 'day_of_year'))
            s = soma(col)
            tot = s if tot is None else {k: tot[k] + s[k] for k in s}
        return media(tot)

    col26 = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-06-01')
    hoje = datetime.now(sp.BRT).date()
    ult = ee.Date(col26.filter(ee.Filter.neq('fonte', FONTE_GFS)).aggregate_max('system:time_start')).format(
        'YYYY-MM-dd').getInfo()
    fim_obs = datetime.strptime(ult, '%Y-%m-%d').date()
    ini_obs = fim_obs - timedelta(days=29)
    gfs = col26.filter(ee.Filter.eq('fonte', FONTE_GFS)).filterDate(str(hoje), str(hoje + timedelta(days=15)))
    datas_gfs = sorted(set(ee.List(gfs.aggregate_array('system:time_start')).map(
        lambda t: ee.Date(t).format('YYYY-MM-dd')).getInfo()))
    print(f'   últimos 30 dias: {ini_obs} a {fim_obs}; previsão: {len(datas_gfs)} dias '
          f'({datas_gfs[0] if datas_gfs else "-"} a {datas_gfs[-1] if datas_gfs else "-"})', flush=True)

    # regiões pelos estados do GAUL 2025
    reg_de = {_sem_acento(e): REGIOES.index(r) + 1 for r, lista in sp.ESTADOS.items() for e in lista}
    uf = ee.FeatureCollection(sp.GAUL_ESTADOS).filter(ee.Filter.eq(sp.GAUL_PAIS, 'Brazil'))
    nomes = uf.aggregate_array(sp.GAUL_UF).getInfo()
    falta = [n for n in nomes if _sem_acento(n) not in reg_de]
    if falta:
        print(f'   ⚠️ estados do GAUL sem região: {falta}', flush=True)
    cod = ee.Dictionary({n: reg_de.get(_sem_acento(n), 0) for n in nomes})
    uf = uf.map(lambda f: f.set('reg', cod.get(f.get(sp.GAUL_UF))))
    reg = pixels(ee.Image(0).paint(uf, 'reg').rename('reg').toFloat())['reg'].astype(int)

    os.makedirs(SAIDA, exist_ok=True)
    resumo = {'gerado_em': datetime.now(sp.BRT).strftime('%Y-%m-%d %H:%M'), 'normal': '1961–2025',
              'faixas_mm': FAIXAS_MM, 'cores_faixas': ['#' + c for c in CORES_FAIXAS],
              'aviso': 'Os dias de 2026 vêm do ERA5-Land calibrado e ainda não têm as correções V1.8; a previsão '
                       '(GFS) erra mais que o histórico.', 'janelas': {}}
    janelas = [('ultimos30', ini_obs, fim_obs, col26.filter(ee.Filter.neq('fonte', FONTE_GFS)))]
    if datas_gfs:
        d0 = datetime.strptime(datas_gfs[0], '%Y-%m-%d').date()
        d1 = datetime.strptime(datas_gfs[-1], '%Y-%m-%d').date()
        janelas.append(('proximos', d0, d1, gfs))
    for nome, d0, d1, col in janelas:
        obs = media(soma(col.filterDate(str(d0), str(d1 + timedelta(days=1)))))
        nor = normal(d0, d1)
        a = anomalias(obs, nor)
        for var, vmin, vmax, pal in (('precipitacao', -100, 100, PAL_PR), ('tmax', -4, 4, PAL_T),
                                     ('tmin', -4, 4, PAL_T)):
            png(a[var], np.zeros_like(a['seco']), vmin, vmax, pal,
                os.path.join(SAIDA, f'{nome}_{var}.png'))
        dias = (d1 - d0).days + 1
        teto = int(round(500 * dias / 30 / 10.0)) * 10
        nada = np.zeros_like(a['seco'])
        for var, v, vmin, vmax, pal in (('precipitacao', obs['pr'] * dias, 0, teto, CHUVA), ('tmax', obs['tmax'], 18, 38, TEMP),
                                        ('tmin', obs['tmin'], 6, 26, TEMP)):
            if var == 'precipitacao':                        # emenda 3: faixas fixas
                png_faixas(v, os.path.join(SAIDA, f'{nome}_valor_{var}.png'))
            else:
                png(v, nada, vmin, vmax, pal, os.path.join(SAIDA, f'{nome}_valor_{var}.png'))
        regs = por_regiao(obs, nor, reg, dias)
        linhas, dest = frases(regs)
        resumo['janelas'][nome] = {'inicio': str(d0), 'fim': str(d1), 'dias': dias, 'escala_mm': teto,
                                   'regioes': regs, 'frases': linhas, 'destaques': dest}
        print(f'✅ {nome} ({d0} a {d1}): ' + ' | '.join(x['texto'] for x in dest), flush=True)
        for l in linhas:
            print(f'      {l["regiao"]}: {l["texto"]}', flush=True)
    json.dump(resumo, open(os.path.join(SAIDA, 'resumo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'✅ {SAIDA}', flush=True)


if __name__ == '__main__':
    teste()
    if os.environ.get('SAB_TESTE') != '1':
        main()
