# Normal anual 1961–2025 por região (Norte, Nordeste, Centro-Oeste, Sudeste, Sul) para a tabela da aba "Normal" da capa
# da página de pedido (auditoria da capa, item 2, pedido do responsável em 03/12/2026). Sem Earth Engine: lê as médias
# por pixel de 0,1° já gravadas por capa_mapa.py (pesquisa/dados/capa_mapa_medias.npz), as mesmas do mapa.
# Região de cada pixel: a do município (GAUL 2025, rotinas/dados/municipios_gaul_novo.csv) de centro mais próximo.
# É uma aproximação das divisas (só os pixels de borda podem cair na região vizinha); a rotina diária da capa
# (capa_anomalia.py) grava no resumo.json a mesma tabela com a máscara exata dos estados do GAUL, e a página usa
# essa quando existir. Precipitação = média dos totais anuais dos pixels (mm/ano); temperaturas = média dos pixels.
#     python3 pesquisa/capa_normal_regioes.py   → pesquisa/dados/capa_normal_regioes.json
import csv
import json
import os
import sys
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
REGIOES = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
ESTADOS = {'Norte': ['Acre', 'Amapá', 'Amazonas', 'Pará', 'Rondônia', 'Roraima', 'Tocantins'],
           'Nordeste': ['Alagoas', 'Bahia', 'Ceará', 'Maranhão', 'Paraíba', 'Pernambuco', 'Piauí',
                        'Rio Grande do Norte', 'Sergipe'],
           'Centro-Oeste': ['Distrito Federal', 'Goiás', 'Mato Grosso', 'Mato Grosso do Sul'],
           'Sudeste': ['Espírito Santo', 'Minas Gerais', 'Rio de Janeiro', 'São Paulo'],
           'Sul': ['Paraná', 'Rio Grande do Sul', 'Santa Catarina']}       # = sab_pedido.ESTADOS
DX = 0.09999847412109375                                                 # = sab_pedido.TRANSFORM
X0, Y0 = -73.9000015258789, 5.400000095367432


def normal_por_regiao(medias, reg):
    """medias: {'pr','tmax','tmin'} por pixel; reg: código 1..5 por pixel (0 = fora). A mesma conta da rotina diária."""
    out = {}
    for k, nome in enumerate(REGIOES, 1):
        m = (reg == k) & np.isfinite(medias['pr'])
        if m.sum() < 10:
            continue
        out[nome] = {'precipitacao_mm_ano': round(float(np.nanmean(medias['pr'][m])), 1),
                     'tmax_C': round(float(np.nanmean(medias['tmax'][m])), 2),
                     'tmin_C': round(float(np.nanmean(medias['tmin'][m])), 2)}
    return out


def main():
    d = np.load(os.path.join(AQUI, 'dados', 'capa_mapa_medias.npz'))
    med = {k: d[k].astype(float) for k in ('pr', 'tmax', 'tmin')}
    chave = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn').lower()  # noqa: E731
    cod = {chave(e): REGIOES.index(r) + 1 for r, lista in ESTADOS.items() for e in lista}
    pts, regs = [], []
    for r in csv.DictReader(open(os.path.join(os.path.dirname(AQUI), 'rotinas', 'dados', 'municipios_gaul_novo.csv'),
                                 encoding='utf-8')):
        pts.append((float(r['lon']), float(r['lat'])))
        regs.append(cod[chave(r['Estado'])])
    pts, regs = np.array(pts), np.array(regs)
    ii, jj = np.where(np.isfinite(med['pr']))
    lon, lat = X0 + (jj + 0.5) * DX, Y0 - (ii + 0.5) * DX
    reg = np.zeros(med['pr'].shape, int)
    for a in range(0, len(ii), 2000):                                    # município de centro mais próximo
        dl = (lon[a:a + 2000, None] - pts[None, :, 0]) * np.cos(np.radians(lat[a:a + 2000, None]))
        dd = dl ** 2 + (lat[a:a + 2000, None] - pts[None, :, 1]) ** 2
        reg[ii[a:a + 2000], jj[a:a + 2000]] = regs[dd.argmin(1)]
    out = {'normal': '1961–2025', 'metodo': 'região do pixel pelo município de centro mais próximo (aproximação)',
           'regioes': normal_por_regiao(med, reg),
           # 03/12 (2026.12.03h): número de pixels de 0,1° com dado em cada região, peso da média do Brasil na página
           # (a média nacional de pixels = média das regiões ponderada pelo número de pixels)
           'pixels': {n: int(((reg == k) & np.isfinite(med['pr'])).sum()) for k, n in enumerate(REGIOES, 1)}}
    arq = os.path.join(AQUI, 'dados', 'capa_normal_regioes.json')
    json.dump(out, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for n, g in out['regioes'].items():
        km2 = (reg == REGIOES.index(n) + 1).sum() * (DX * 111.2) ** 2
        print(f'{n}: {g} (~{km2 / 1e6:.2f} milhão de km² sem a correção da latitude)')


if __name__ == '__main__':
    main()
