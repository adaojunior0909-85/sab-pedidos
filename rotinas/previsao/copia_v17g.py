# Autorização de 12/12 (guarda da V17G; a emenda ao D42 ainda não foi escrita), para o futuro teste de equivalência do K1*: TODO DIA guarda a cópia V1.7 da rodada do dia, a SAB_BACKUP_2026_V17G
# (rotinas/gravacao/v18_diario.py: dias de previsão GFS V1.7 do SAB_V1, copiados na rodada da noite e SOBRESCRITOS na
# rodada seguinte), lida nos MESMOS pontos da fotografia (ANA, INMET, SMAP e média das bacias do CAMELS-BR), SEM arredondar,
# com 'rodada_gfs_ms', 'versao', 'versao_algoritmo' e 'teto_razao_temp_gfs' de cada dia. Valor = pixel de 0,1° que contém o ponto.
# SÓ LEITURA no Earth Engine. Sai em grandes/previsao_v2/AAAA-MM-DD_v17g.csv.gz (sobe, para sempre, na release
# 'previsao-v2-AAAA-MM' do sab-previsoes pelo mesmo fluxo rotina_previsao_v2.yml) e uma linha em
# rotinas/resultados/previsao_v2/COLETA_V17G.md. Chamado ao fim da fotografia_v2.py (o fluxo da main não muda).
#     python rotinas/previsao/copia_v17g.py          (COPIA_V17G_SINTETICO=1: só o teste sintético)
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import sab_pedido as sp  # noqa: E402
import fotografia_v2 as F  # noqa: E402

BACKUP_G = f'projects/{sp.PROJETO}/assets/SAB_BACKUP_2026_V17G'
PROPS = ['rodada_gfs_ms', 'versao', 'versao_algoritmo', 'teto_razao_temp_gfs']
ID_DIA = re.compile(r'^SAB_(\d{4})_(\d{2})_(\d{2})$')
BRT = timezone(timedelta(hours=-3))


def dias_da_copia(indices):
    """['SAB_2026_12_13', ...] → {índice: date}; ignora o que não é dia do SAB."""
    out = {}
    for i in indices:
        m = ID_DIA.match(i or '')
        if m:
            out[i] = date(int(m[1]), int(m[2]), int(m[3]))
    return out


def meta_por_dia(indices, propriedades):
    """{data 'AAAA-MM-DD': {propriedade: valor}}; propriedade que falta fica None (nunca inventada)."""
    dd = dias_da_copia(indices)
    return {str(dd[i]): {k: p.get(k) for k in PROPS} for i, p in zip(indices, propriedades) if i in dd}


def empilhar_copia(ee, ids_dias):
    imgs = []
    for i, d in ids_dias.items():
        im = ee.Image(f'{BACKUP_G}/{i}').select(sp.BANDAS_SAB)
        imgs.append(im.rename([f'{b}__{d:%Y%m%d}' for b in sp.BANDAS_SAB]))
    return ee.Image.cat(imgs)


def main():
    import ee
    ee.Initialize(project=sp.PROJETO)
    hoje = datetime.now(BRT).date()
    arq = os.path.join(F.GRANDES, f'{hoje}_v17g.csv.gz')
    if os.path.exists(arq):
        print(f'cópia V1.7G de {hoje} já existe', flush=True)
        return 0
    try:
        idx, props, tok = [], [], None
        while True:                           # um a um (aggregate_array descarta ausentes e desalinharia as propriedades)
            r = ee.data.listAssets({'parent': BACKUP_G, **({'pageToken': tok} if tok else {})})
            for a in r.get('assets', []):
                idx.append(a['name'].split('/')[-1])
                props.append(ee.data.getAsset(a['name']).get('properties') or {})
            tok = r.get('nextPageToken')
            if not tok:
                break
    except Exception as e:  # noqa: BLE001
        print(f'::warning::SAB_BACKUP_2026_V17G ilegível hoje ({e}); nada a guardar', flush=True)
        return 0
    ids_dias = dias_da_copia(idx)
    if not ids_dias:
        print('SAB_BACKUP_2026_V17G sem dias: nada a guardar', flush=True)
        return 0
    meta = meta_por_dia(idx, props)
    gj = json.load(open(os.path.join(RAIZ, 'pesquisa', 'dados', 'camels_d12', 'bacias.geojson'), encoding='utf-8'))
    bacias = [ee.Feature(ee.Geometry(f['geometry']), {'gauge_id': str(f['properties'].get('id'))}) for f in gj['features']]
    t0 = time.time()
    d = F.coletar(ee, empilhar_copia(ee, dict(sorted(ids_dias.items(), key=lambda kv: kv[1]))), F.pontos(), bacias, casas=None)
    d.insert(0, 'emissao', str(hoje))
    d['tipo'] = 'previsao_v17g'
    for k in PROPS:
        d[k] = d.data.map({dia: m[k] for dia, m in meta.items()})
    os.makedirs(F.GRANDES, exist_ok=True)
    d.to_csv(arq + '.tmp', index=False, compression='gzip')
    os.replace(arq + '.tmp', arq)
    os.makedirs(F.PASTA, exist_ok=True)
    reg = os.path.join(F.PASTA, 'COLETA_V17G.md')
    if not os.path.exists(reg):
        open(reg, 'w', encoding='utf-8').write(
            '# Cópia V1.7 da rodada do dia (SAB_BACKUP_2026_V17G), autorização de 12/12 (emenda ao D42 ainda não escrita)\n\nUma linha por emissão. Valores sem '
            "arredondar; arquivo na release 'previsao-v2-AAAA-MM' do sab-previsoes (privado).\n\n"
            '| Emissão | Dias | Primeiro a último | Rodadas do GFS (ms, distintas) | Pontos e bacias | Valores | Tempo |\n'
            '|---|---|---|---|---|---|---|\n')
    dias = sorted(meta)
    rod = sorted({str(m['rodada_gfs_ms']) for m in meta.values()})
    open(reg, 'a', encoding='utf-8').write(
        f'| {hoje} | {len(dias)} | {dias[0]} a {dias[-1]} | {", ".join(rod)} | {d.id.nunique()} | {len(d)} | '
        f'{time.time() - t0:.0f} s |\n')
    print(f'✅ cópia V1.7G de {hoje}: {len(dias)} dias, {d.id.nunique()} pontos e bacias, {len(d)} valores', flush=True)
    return 0


def sintetico():
    idx = ['SAB_2026_12_13', 'SAB_2026_12_14', 'lixo']
    assert dias_da_copia(idx) == {'SAB_2026_12_13': date(2026, 12, 13), 'SAB_2026_12_14': date(2026, 12, 14)}
    m = meta_por_dia(idx, [{'rodada_gfs_ms': 5, 'versao': 'provisoria_gfs', 'versao_algoritmo': 'x', 'teto_razao_temp_gfs': 1.5},
                           {'rodada_gfs_ms': 6}, {}])
    assert m['2026-12-13']['rodada_gfs_ms'] == 5 and m['2026-12-14']['versao'] is None and 'lixo' not in m and len(m) == 2
    props = [{'id': 'x', 'pr_mm__20261213': 0.1234567891, 'tmax_C__20261213': 30.123456789}]
    d = F.longo(props, 'id', None)
    assert d.valor.tolist() == [0.1234567891, 30.123456789]            # sem arredondar
    d['rodada'] = d.data.map({k: v['rodada_gfs_ms'] for k, v in m.items()})
    assert (d.rodada == 5).all()
    imgs = {f'{b}__20261213' for b in sp.BANDAS_SAB}
    assert len(imgs) == len(sp.BANDAS_SAB)
    print('copia_v17g sintético: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('COPIA_V17G_SINTETICO') != '1':
        sys.exit(main())
