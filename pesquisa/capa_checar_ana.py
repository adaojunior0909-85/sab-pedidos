# Checagem da precipitação do Sul na capa com as estações TELEMÉTRICAS da ANA (dados quase em tempo real), janela dos
# "últimos 30 dias" do resumo da capa. Só leitura (serviço público da ANA, o mesmo do D5/D17; sem Earth Engine).
# REGRA FIXADA ANTES DE BAIXAR (30/11/2026, 18h10): entram as estações com dado em ≥ 90% das horas da janela; em cada
# caixa, mediana das estações × SAB (média da caixa e pixel de cada estação, lidos do mapa da capa). ANA a ±35% do SAB
# → o SAB está certo ali; ANA ≥ 2 × SAB → o SAB subestima ali (vai para o D5/D6 e a V1.8); entre os dois → parcial.
#     python pesquisa/capa_checar_ana.py
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
CAIXAS = {'Campanha RS (Bagé/Uruguaiana)': (-57.5, -31.5, -54, -29.5), 'Sul do RS (Pelotas/Jaguarão)': (-54.5, -33.5, -52, -31.5),
          'Norte RS (Passo Fundo)': (-54, -29, -51.5, -27.5)}
SAB_CAIXA = {'Campanha RS (Bagé/Uruguaiana)': (27, 79), 'Sul do RS (Pelotas/Jaguarão)': (47, 29), 'Norte RS (Passo Fundo)': (247, 188)}
CACHE = os.environ.get('ANA_CACHE') or '/tmp/ana_capa'


def campo(x, k):
    m = re.search(f'<{k}>(.*?)</{k}>', x, re.S)
    return m.group(1).strip() if m else ''


def baixar(url, tent=4):
    for t in range(tent):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return ''


def estacoes():
    s = baixar(f'{API}/HidroInventario?codEstDE=&codEstATE=&tpEst=2&nmEst=&nmRio=&codSubBacia=&codBacia=&nmMunicipio='
               '&nmEstado=RIO%20GRANDE%20DO%20SUL&sgResp=&sgOper=&telemetrica=1')
    out = []
    for x in re.findall(r'<Table[^>]*>(.*?)</Table>', s, re.S):
        if campo(x, 'TipoEstacaoTelemetrica') != '1':
            continue
        la, lo = float(campo(x, 'Latitude')), float(campo(x, 'Longitude'))
        for k, (x0, y0, x1, y1) in CAIXAS.items():
            if x0 <= lo <= x1 and y0 <= la <= y1:
                out.append({'caixa': k, 'codigo': campo(x, 'Codigo'), 'nome': campo(x, 'Nome'), 'lat': la, 'lon': lo})
    return out


def serie(cod, d0, d1):
    arq = os.path.join(CACHE, f'{cod}.xml')
    if not os.path.exists(arq):
        s = baixar(f'{API}/DadosHidrometeorologicos?codEstacao={cod}&dataInicio={d0:%d/%m/%Y}&dataFim={d1:%d/%m/%Y}')
        open(arq, 'w', encoding='utf-8').write(s)
    s = open(arq, encoding='utf-8').read()
    reg = {}
    for x in re.findall(r'<DadosHidrometereologicos[^>]*>(.*?)</DadosHidrometereologicos>', s, re.S):
        dh, ch = campo(x, 'DataHora'), campo(x, 'Chuva')
        if not dh or ch == '':
            continue
        reg[dh[:19]] = float(ch)
    return reg


def pixel_sab(lat, lon):
    from PIL import Image
    pal = ['e8d9a8', 'c9dcae', '9fd0c9', '6db3d1', '3f93c6', '1b6fac', '0b4f8a', '062d57']
    c = np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in pal], float)
    x = np.linspace(0, 1, 401) * (len(c) - 1)
    k = np.clip(np.floor(x).astype(int), 0, len(c) - 2)
    L = c[k] * (1 - (x - k)[:, None]) + c[k + 1] * (x - k)[:, None]
    a = np.array(Image.open(os.path.join(AQUI, 'dados', 'capa_anomalia', 'ultimos30_valor_precipitacao.png')).convert('RGBA'), float)
    i, j = int((5.400000095367432 - lat) / 0.09999847412109375), int((lon + 73.9000015258789) / 0.09999847412109375)
    p = a[2 * i, 2 * j]
    return float(np.linspace(0, 500, 401)[((L - p[:3]) ** 2).sum(1).argmin()]) if p[3] > 0 else float('nan')


def main():
    os.makedirs(CACHE, exist_ok=True)
    r = json.load(open(os.path.join(AQUI, 'dados', 'capa_anomalia', 'resumo.json'), encoding='utf-8'))
    d0 = datetime.strptime(r['janelas']['ultimos30']['inicio'], '%Y-%m-%d')
    d1 = datetime.strptime(r['janelas']['ultimos30']['fim'], '%Y-%m-%d')
    est = estacoes()
    print(f'{len(est)} estações telemétricas nas caixas; janela {d0:%d/%m} a {d1:%d/%m}', flush=True)
    with ThreadPoolExecutor(3) as ex:
        regs = list(ex.map(lambda e: serie(e['codigo'], d0, d1 + timedelta(days=1)), est))
    horas = int(((d1 + timedelta(days=1)) - d0).total_seconds() // 3600)
    linhas = ['| Caixa | Estações válidas | ANA (mediana) | ANA (p25–p75) | SAB na caixa | SAB nos pixels das estações | IMERG | Veredito |',
              '|---|---|---|---|---|---|---|---|']
    det = []
    for k in CAIXAS:
        tot, pix = [], []
        for e, rg in zip(est, regs):
            if e['caixa'] != k or not rg:
                continue
            dentro = {t: v for t, v in rg.items() if d0 <= datetime.strptime(t, '%Y-%m-%d %H:%M:%S') < d1 + timedelta(days=1)}
            cob = len({t[:13] for t in dentro}) / horas
            soma = sum(dentro.values())
            ok = cob >= 0.9 and 0 <= soma < 1500
            det.append(f'| {k} | {e["codigo"]} {e["nome"]} | {cob:.0%} | {soma:.0f} mm | {"✅" if ok else "—"} |')
            if ok:
                tot.append(soma)
                pix.append(pixel_sab(e['lat'], e['lon']))
        sab, imerg = SAB_CAIXA[k]
        if not tot:
            linhas.append(f'| {k} | 0 | — | — | {sab} mm | — | {imerg} mm | sem estações válidas |')
            continue
        med = float(np.median(tot))
        rz = med / max(sab, 1e-9)
        ver = ('SAB certo (±35%)' if abs(rz - 1) <= 0.35 else 'SAB subestima (ANA ≥ 2×)' if rz >= 2
               else 'SAB superestima (ANA ≤ 0,5×)' if rz <= 0.5 else 'parcial')
        linhas.append(f'| {k} | {len(tot)} | {med:.0f} mm | {np.percentile(tot, 25):.0f}–{np.percentile(tot, 75):.0f} mm | '
                      f'{sab} mm | {np.nanmedian(pix):.0f} mm | {imerg} mm | {ver} (ANA/SAB = {rz:.2f}) |')
        print(linhas[-1], flush=True)
    os.makedirs(os.path.join(AQUI, 'resultados_capa'), exist_ok=True)
    open(os.path.join(AQUI, 'resultados_capa', 'CHECAGEM_ANA.md'), 'w', encoding='utf-8').write(
        f'# Precipitação de {d0:%d/%m} a {d1:%d/%m/%Y}: estações telemétricas da ANA × SAB × IMERG\n\n'
        + '\n'.join(linhas) + '\n\n## Estações\n\n| Caixa | Estação | Horas com dado | Total | Entra |\n|---|---|---|---|---|\n'
        + '\n'.join(det) + '\n')


if __name__ == '__main__':
    main()
