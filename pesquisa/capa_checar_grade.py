# A anomalia da precipitação da capa (25/10–23/11/2026: −75% no Norte, −57% a −82% no sul do RS) é real ou vem da
# troca de fonte (normal = BR-DWGD 1961–2025; 2026 = ERA5-Land calibrado)? Pedido do responsável em 30/11/2026, com
# o RONI de setembro em +2,0 (super El Niño). Só leitura no Earth Engine.
# REGRA FIXADA ANTES DE RODAR (30/11/2026, 18h40):
#   Em cada caixa, anomalia do SAB (2026 ÷ normal SAB 1961–2025 − 1) × anomalia de cada base contra o PRÓPRIO
#   histórico (ERA5-Land bruto 2026 ÷ ERA5-Land 1961–2025; IMERG 2026 ÷ IMERG 2001–2025), mesma janela do ano.
#   - Se as duas bases ficarem a até 20 pontos percentuais do SAB → anomalia do SAB confirmada.
#   - Se o ERA5-Land contra o próprio histórico ficar a mais de 20 pontos do SAB → a troca de fonte distorce a anomalia
#     (relatar a razão ERA5 ÷ BR-DWGD do normal; aviso na página).
#   - Senão → parcial.
#   Referência: a mesma janela nos El Niño fortes do passado (1982, 1997, 2015, 2023), só com o SAB.
#     python pesquisa/capa_checar_grade.py
import json
import os
import sys
from datetime import date, datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(AQUI, 'escoamento'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402

CAIXAS = {'Norte: Pará e Amapá': [-56, -4, -48, 3], 'Amazonas central': [-66, -6, -58, -1],
          'Campanha do RS': [-57.5, -31.5, -54, -29.5], 'Sul do RS': [-54.5, -33.5, -52, -31.5],
          'Oeste de SC e PR': [-54, -27.5, -50, -25]}
NINOS = [1982, 1997, 2015, 2023]
FC = ee.FeatureCollection([ee.Feature(ee.Geometry.Rectangle(b), {'c': k}) for k, b in CAIXAS.items()])


def somas(img):
    """Média na caixa do total da janela (mm) → {caixa: valor}."""
    for t in range(4):
        try:
            fs = img.rename('v').reduceRegions(FC, ee.Reducer.mean(), 11132).getInfo()['features']
            return {f['properties']['c']: f['properties'].get('mean') for f in fs}
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {str(e)[:120]}', flush=True)
    raise RuntimeError('reduceRegions não deu')


def janela(ano, d0, d1):
    a = date(ano, d0.month, d0.day)
    b = date(ano + (1 if d1 < d0 else 0), d1.month, d1.day) + timedelta(days=1)
    return str(a), str(b)


def main():
    r = json.load(open(os.path.join(AQUI, 'dados', 'capa_anomalia', 'resumo.json'), encoding='utf-8'))
    d0 = datetime.strptime(r['janelas']['ultimos30']['inicio'], '%Y-%m-%d').date()
    d1 = datetime.strptime(r['janelas']['ultimos30']['fim'], '%Y-%m-%d').date()
    sab = ee.ImageCollection(sp.SAB)
    era = ee.ImageCollection('ECMWF/ERA5_LAND/DAILY_AGGR').select('total_precipitation_sum')
    imerg = ee.ImageCollection('NASA/GPM_L3/IMERG_V07').select('precipitation')
    S, E, I = {}, {}, {}
    for ano in list(range(1961, 2026)) + [2026]:
        a, b = janela(ano, d0, d1)
        S[ano] = somas(sab.filterDate(a, b).map(lambda i: ee.Image(ec.padronizar(i)).select('pr_mm')).sum())
        E[ano] = somas(era.filterDate(a, b).sum().multiply(1000))
        if ano >= 2001:
            I[ano] = somas(imerg.filterDate(a, b).sum().multiply(0.5))
        print(f'   {ano}: ok', flush=True)
    linhas = ['| Caixa | SAB 2026 | normal SAB | anomalia SAB | ERA5-Land × próprio normal | IMERG × próprio normal | '
              'ERA5 ÷ BR-DWGD (normal) | Veredito |', '|---|---|---|---|---|---|---|---|']
    ninos = ['| Caixa | ' + ' | '.join(str(n) for n in NINOS) + ' | 2026 |', '|---|' + '---|' * (len(NINOS) + 1)]
    media = lambda D, anos, c: sum(D[y][c] for y in anos) / len(anos)  # noqa: E731
    for c in CAIXAS:
        ns, ne = media(S, range(1961, 2026), c), media(E, range(1961, 2026), c)
        ni = media(I, range(2001, 2026), c)
        an_s, an_e, an_i = (S[2026][c] / ns - 1) * 100, (E[2026][c] / ne - 1) * 100, (I[2026][c] / ni - 1) * 100
        if abs(an_e - an_s) <= 20 and abs(an_i - an_s) <= 20:
            ver = '✅ confirmada'
        elif abs(an_e - an_s) > 20:
            ver = '⚠️ troca de fonte distorce'
        else:
            ver = '🟡 parcial'
        linhas.append(f'| {c} | {S[2026][c]:.0f} mm | {ns:.0f} mm | {an_s:+.0f}% | {an_e:+.0f}% | {an_i:+.0f}% | '
                      f'{ne / ns:.2f} | {ver} |')
        ninos.append(f'| {c} | ' + ' | '.join(f'{(S[n][c] / ns - 1) * 100:+.0f}%' for n in NINOS) + f' | {an_s:+.0f}% |')
        print(linhas[-1], flush=True)
    os.makedirs(os.path.join(AQUI, 'resultados_capa'), exist_ok=True)
    txt = (f'# Precipitação de {d0:%d/%m} a {d1:%d/%m/%Y}: a anomalia do SAB é real?\n\n'
           'Cada base comparada com o PRÓPRIO histórico na mesma janela do ano (regra no cabeçalho do script).\n\n'
           + '\n'.join(linhas) + '\n\n## A mesma janela nos El Niño fortes do passado (SAB, × normal 1961–2025)\n\n'
           + '\n'.join(ninos) + '\n')
    open(os.path.join(AQUI, 'resultados_capa', 'CHECAGEM_GRADE.md'), 'w', encoding='utf-8').write(txt)
    print(txt)


if __name__ == '__main__':
    main()
