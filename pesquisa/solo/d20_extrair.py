# D20 (pesquisa/PROTOCOLO_D20_JANELA_DO_DIA.md, emenda 1): as variáveis do ERA5-Land na janela da chuva do BR-DWGD
# (12h UTC de D−1 às 12h UTC de D) × no dia 0–24h UTC, nos 2.000 pixels do D9-B, em dias sorteados de 1961 a 2026
# (12 por estação do ano e por ano, semente 20261130; e o dia anterior de cada um, para a mudança da umidade).
# Só LÊ o Earth Engine. Fontes: j1 (ERA5-Land horário na janela 12–12), j0 (ERA5-Land diário 0–24), sab (gravado).
# Dados grandes em grandes/d20 (artefato), como o D15; retomável (código 3). Nomes de variável sem '_' (o nome da
# banda é <variável>_<AAAAMMDD>).
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d15_extrair as X  # noqa: E402  (pontos, lotes, restauração; inicializa o Earth Engine)

ee, sp, ec = X.ee, X.sp, X.ec
SEMENTE = 20261130
ACUM = {'chuva': 'total_precipitation', 'escsup': 'surface_runoff', 'escsub': 'sub_surface_runoff',
        'evap': 'total_evaporation', 'transp': 'evaporation_from_vegetation_transpiration'}
ESTADO = {'sm1': 'volumetric_soil_water_layer_1', 'tsolo': 'soil_temperature_level_1', 'tpele': 'skin_temperature'}
SAB = {'pr_mm': 'chuva', 'soil_moisture_0_5cm_m3_m3': 'sm5', 'et_real': 'etreal', 'transpiracao_mm': 'transp',
       'runoff_sup_mm': 'escsup', 'runoff_sub_mm': 'escsub', 'tsolo_C': 'tsolo', 'tfolha_C': 'tfolha'}


def dias_sorteados():
    rng = np.random.default_rng(SEMENTE)
    out = []
    for a in range(1961, 2027):
        fim = pd.Timestamp('2026-10-31') if a == 2026 else pd.Timestamp(f'{a}-12-31')
        dd = pd.date_range(f'{a}-01-02', fim)
        est = dd.month.map({12: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2, 9: 3, 10: 3, 11: 3})
        for e in range(4):
            c = dd[est == e]
            if len(c):
                for d in rng.choice(c, min(12, len(c)), replace=False):
                    out += [pd.Timestamp(d), pd.Timestamp(d) - pd.Timedelta(days=1)]
    return sorted(set(out))


DIAS = dias_sorteados()


def colecao(fonte, ano):
    dias = [d for d in DIAS if d.year == ano]
    imgs = []
    for d in dias:
        t = ee.Date(d.strftime('%Y-%m-%d'))
        if fonte == 'j1':
            h = ee.ImageCollection('ECMWF/ERA5_LAND/HOURLY').filterDate(t.advance(-12, 'hour'), t.advance(12, 'hour'))
            acc = h.select([v + '_hourly' for v in ACUM.values()], list(ACUM)).sum().multiply(1000)
            est = h.select(list(ESTADO.values()), list(ESTADO)).mean()
            img = ee.Image.cat([acc, est])
        elif fonte == 'j1f':      # [emenda 2] estado no fim da janela (12h UTC do dia D)
            h = ee.ImageCollection('ECMWF/ERA5_LAND/HOURLY').filterDate(t.advance(12, 'hour'), t.advance(13, 'hour'))
            img = ee.Image(h.first()).select(list(ESTADO.values()), list(ESTADO))
        elif fonte == 'j0':
            e = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').filterDate(t, t.advance(1, 'day')).first()
            img = ee.Image.cat([ee.Image(e).select([v + '_sum' for v in ACUM.values()], list(ACUM)).multiply(1000),
                                ee.Image(e).select(list(ESTADO.values()), list(ESTADO))])
        else:
            s = ee.ImageCollection(sp.SAB).filterDate(t, t.advance(1, 'day')).first()
            img = ec.padronizar(ee.Image(s)).select(list(SAB), list(SAB.values()))
        imgs.append(img.toFloat().set('system:time_start', t.millis()))
    return ee.ImageCollection(imgs)


def main():
    X.GRANDES = os.path.join(X.RAIZ, 'grandes', 'd20')
    X.colecao = colecao
    X.P17.GRANDES = X.GRANDES
    X.P17.restaurar()
    p = X.pontos()
    import time
    from concurrent.futures import ThreadPoolExecutor
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for f in ('j1', 'j0', 'sab', 'j1f'):
        os.makedirs(os.path.join(X.GRANDES, f), exist_ok=True)
    anos_sab = range(1961, 2027)
    tarefas = [(f, a, k) for f in ('j1', 'j0', 'sab', 'j1f') for a in anos_sab for k in range(0, len(p), X.LOTE)]
    falta = [t for t in tarefas if not os.path.exists(os.path.join(X.GRANDES, t[0], f'{t[1]}_{t[2] // X.LOTE:02d}.npz'))]
    print(f'   {len(DIAS)} dias sorteados; {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos', flush=True)
    feitos, t0 = 0, time.time()
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, len(falta), 12):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
                raise SystemExit(3)
            feitos += sum(ex.map(lambda t: X.um_lote(t[0], t[1], t[2] // X.LOTE, p[t[2]:t[2] + X.LOTE]), falta[i:i + 12]))
            print(f'   lotes: {feitos} de {len(falta)} ({(time.time() - t0) / 60:.0f} min)', flush=True)
    print('✅ D20: extração pronta', flush=True)


if __name__ == '__main__':
    main()
