# GAUL 2015 (o mapa de municípios que o SAB usa hoje) × a versão mais nova do GAUL no Earth Engine (30/11/2026).
# Só LÊ o Earth Engine; não exporta, não grava asset, não muda nada do SAB. Responde: se o SAB trocar o mapa, o que
# muda? (quantos municípios, nomes, municípios que só existem num dos dois, fronteiras/área).
#     python rotinas/municipios/comparar_gaul.py [pasta de saída]     (padrão: rotinas/dados)
# Saídas: municipios_gaul2015.csv e municipios_gaul_novo.csv (Estado, Municipio, area_km2, lon, lat),
#         COMPARACAO_GAUL.md e comparacao_gaul.csv (um município por linha, com o par do outro mapa).
import csv
import os
import re
import sys
import unicodedata

import ee

PROJETO = 'clima-492922'
ANTIGO = 'FAO/GAUL/2015/level2'
CANDIDATOS_NOVO = ['FAO/GAUL/2025/level2', 'FAO/GAUL/2025/L2', 'FAO/GAUL/2024/L2', 'FAO/GAUL/2024/level2']
LOTE = 800
RAIO_RENOMEADO_KM = 10        # sem par pelo nome: o centro mais perto no outro mapa, até este raio = "renomeado?"


def norm(t):
    t = unicodedata.normalize('NFD', str(t or ''))
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn').lower()
    t = re.sub(r"[`´'’\-\.]", ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def chaves(fc):
    """Os nomes das propriedades de país, estado e município (ADMx_NAME no 2015; gaulx_name nas novas)."""
    nomes = ee.Feature(fc.first()).propertyNames().getInfo()
    def achar(n):
        for p in nomes:
            if re.fullmatch(rf'(adm|gaul){n}_?name', p, re.I):
                return p
        raise RuntimeError(f'Não achei a propriedade do nível {n} entre {nomes}')
    return achar(0), achar(1), achar(2)


def abrir_novo():
    for a in CANDIDATOS_NOVO:
        try:
            fc = ee.FeatureCollection(a)
            fc.limit(1).size().getInfo()
            return a, fc
        except Exception:  # noqa: BLE001
            continue
    raise RuntimeError(f'Nenhum destes GAUL abriu no Earth Engine: {CANDIDATOS_NOVO}')


def baixar(asset, fc):
    k0, k1, k2 = chaves(fc)
    br = fc.filter(ee.Filter.eq(k0, 'Brazil'))
    n = br.size().getInfo()
    print(f'{asset}: {n} feições do Brasil (propriedades {k1}, {k2})', flush=True)
    br = br.map(lambda f: ee.Feature(f.geometry().centroid(100), {
        'Estado': f.get(k1), 'Municipio': f.get(k2), 'area_km2': f.geometry().area(100).divide(1e6)}))
    lista = br.toList(n)
    linhas = []
    for i in range(0, n, LOTE):
        for f in ee.List(lista.slice(i, min(i + LOTE, n))).getInfo():
            p, c = f['properties'], f['geometry']['coordinates']
            linhas.append({'Estado': p['Estado'], 'Municipio': p['Municipio'], 'area_km2': p['area_km2'],
                           'lon': c[0], 'lat': c[1]})
    # um município com várias feições (ilhas): soma a área, centro da maior
    junt = {}
    for l in linhas:
        k = (l['Estado'], l['Municipio'])
        if k not in junt:
            junt[k] = dict(l, _maior=l['area_km2'])
        else:
            j = junt[k]
            j['area_km2'] += l['area_km2']
            if l['area_km2'] > j['_maior']:
                j.update(lon=l['lon'], lat=l['lat'], _maior=l['area_km2'])
    out = [{k: v for k, v in j.items() if k != '_maior'} for j in junt.values()]
    return sorted(out, key=lambda x: (x['Estado'], x['Municipio']))


def gravar(caminho, linhas):
    with open(caminho, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['Estado', 'Municipio', 'area_km2', 'lon', 'lat'])
        w.writeheader()
        for l in linhas:
            w.writerow({**l, 'area_km2': f"{l['area_km2']:.2f}", 'lon': f"{l['lon']:.5f}", 'lat': f"{l['lat']:.5f}"})


def distancia_km(a, b):
    import math
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def comparar(antigo, novo, nome_novo):
    est_a, est_n = {norm(x['Estado']) for x in antigo}, {norm(x['Estado']) for x in novo}
    idx_n = {}
    for x in novo:
        idx_n.setdefault((norm(x['Estado']), norm(x['Municipio'])), []).append(x)
    pares, usados = [], set()
    for a in antigo:
        k = (norm(a['Estado']), norm(a['Municipio']))
        cand = idx_n.get(k)
        if cand:
            n = cand[0]
            usados.add(id(n))
            tipo = 'igual' if (a['Municipio'] == n['Municipio'] and a['Estado'] == n['Estado']) else 'grafia (acento/maiúscula/hífen)'
            pares.append((a, n, tipo, distancia_km(a, n)))
        else:
            pares.append((a, None, None, None))
    sobra_n = [x for x in novo if id(x) not in usados]
    # sem par pelo nome: o centro mais perto no outro mapa, no mesmo estado
    final = []
    for a, n, tipo, d in pares:
        if n is None:
            cands = [x for x in sobra_n if norm(x['Estado']) == norm(a['Estado'])]
            perto = min(cands, key=lambda x: distancia_km(a, x), default=None)
            if perto is not None and distancia_km(a, perto) <= RAIO_RENOMEADO_KM:
                sobra_n.remove(perto)
                final.append((a, perto, 'nome diferente (mesmo lugar)', distancia_km(a, perto)))
            else:
                final.append((a, None, 'só no 2015', None))
        else:
            final.append((a, n, tipo, d))
    final += [(None, x, f'só no {nome_novo}', None) for x in sobra_n]
    return final, est_a, est_n


def main():
    pasta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dados')
    os.makedirs(pasta, exist_ok=True)
    ee.Initialize(project=PROJETO)
    antigo = baixar(ANTIGO, ee.FeatureCollection(ANTIGO))
    asset_novo, fc_novo = abrir_novo()
    novo = baixar(asset_novo, fc_novo)
    ano_novo = re.search(r'20\d\d', asset_novo).group(0)
    gravar(os.path.join(pasta, 'municipios_gaul2015.csv'), antigo)
    gravar(os.path.join(pasta, 'municipios_gaul_novo.csv'), novo)
    final, est_a, est_n = comparar(antigo, novo, f'GAUL {ano_novo}')
    with open(os.path.join(pasta, 'comparacao_gaul.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['situacao', 'Estado_2015', 'Municipio_2015', f'Estado_{ano_novo}', f'Municipio_{ano_novo}',
                    'area_2015_km2', f'area_{ano_novo}_km2', 'dif_area_pct', 'distancia_centros_km'])
        for a, n, tipo, d in final:
            da = (100 * (n['area_km2'] / a['area_km2'] - 1)) if a and n and a['area_km2'] else ''
            w.writerow([tipo, a and a['Estado'], a and a['Municipio'], n and n['Estado'], n and n['Municipio'],
                        a and f"{a['area_km2']:.2f}", n and f"{n['area_km2']:.2f}",
                        da if da == '' else f'{da:.2f}', '' if d is None else f'{d:.2f}'])
    cont = {}
    for x in final:
        cont[x[2]] = cont.get(x[2], 0) + 1
    difs = sorted(abs(100 * (n['area_km2'] / a['area_km2'] - 1)) for a, n, _, _ in final if a and n and a['area_km2'])
    pct = (lambda q: difs[min(len(difs) - 1, int(q * len(difs)))]) if difs else (lambda q: float('nan'))
    L = [f'# GAUL 2015 (atual) × GAUL {ano_novo} ({asset_novo}): o que muda nos municípios do Brasil', '',
         'Só leitura no Earth Engine; nada do SAB mudou. Pares pelo nome (sem acento, maiúscula, hífen ou apóstrofo) dentro '
         f'do estado; sem par pelo nome, o centro mais perto no mesmo estado até {RAIO_RENOMEADO_KM} km conta como '
         '"nome diferente (mesmo lugar)".', '',
         f'- Municípios: **{len(antigo)}** no GAUL 2015 × **{len(novo)}** no GAUL {ano_novo} (o IBGE tem ~5.570).',
         f'- Estados: {len(est_a)} × {len(est_n)}' + ('' if est_a == est_n else
             f" (nomes diferentes: só 2015 {sorted(est_a - est_n)}; só {ano_novo} {sorted(est_n - est_a)})"), '',
         '| Situação | Municípios |', '|---|---|']
    L += [f'| {k} | {v} |' for k, v in sorted(cont.items(), key=lambda x: -x[1])]
    if difs:
        L += ['', f'**Fronteiras (área dos {len(difs)} pares):** diferença mediana {pct(0.5):.1f}%; 90% até {pct(0.9):.1f}%; '
              f'{sum(d > 5 for d in difs)} com mais de 5%; {sum(d > 20 for d in difs)} com mais de 20%.']
    for titulo, filtro in (('Nomes que mudam', lambda t: t and t.startswith(('grafia', 'nome dif'))),
                           ('Só no GAUL 2015', lambda t: t == 'só no 2015'),
                           (f'Só no GAUL {ano_novo}', lambda t: t and t.startswith('só no GAUL'))):
        sel = [x for x in final if filtro(x[2])]
        L += ['', f'## {titulo} ({len(sel)})', '', '| Estado | GAUL 2015 | GAUL ' + ano_novo + ' |', '|---|---|---|']
        L += [f"| {(a or n)['Estado']} | {a['Municipio'] if a else '—'} | {n['Municipio'] if n else '—'} |"
              for a, n, _, _ in sel[:400]]
        if len(sel) > 400:
            L.append(f'| … | +{len(sel) - 400} (lista completa em comparacao_gaul.csv) | |')
    with open(os.path.join(pasta, 'COMPARACAO_GAUL.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L[:14]))


if __name__ == '__main__':
    main()
