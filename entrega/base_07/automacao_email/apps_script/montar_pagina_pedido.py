# Gera o Formulario.html (a página de pedido do App da Web) a partir do Formulario_modelo.html, com a lista de municípios
# do GAUL 2025 (rotinas/dados/municipios_gaul_novo.csv, a mesma do painel 2026.12.1 e do sab_pedido.py 2026.12.01) no
# lugar de __MUNICIPIOS__. Os estados levam o nome do CONFIG.UF do Codigo.gs (com acento). Rodar de novo quando a lista mudar:
#     python3 montar_pagina_pedido.py [caminho do municipios_gaul_novo.csv]
import csv
import json
import os
import re
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
CANDIDATOS = [os.path.join(AQUI, '..', '..', '..', '..', 'rotinas', 'dados', 'municipios_gaul_novo.csv'),   # no repositório
              os.path.join(AQUI, '..', 'sab_pedidos', 'rotinas', 'dados', 'municipios_gaul_novo.csv')]   # na entrega


def norm(t):
    t = unicodedata.normalize('NFD', str(t))
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn').lower().strip()


AREA_LOGO = 13000         # px² na tela do computador: a mesma área visual para todas as logos
ALTURA_MAX = 116          # px: nenhuma passa disso (as quase quadradas)


def com_logos(html):
    """Troca __LOGO_<nome>__ pela logo de logos/<nome>.png embutida e __ALT_<nome>__ pela altura de exibição. A altura
    de cada uma sai da mesma área visual (altura = raiz(área ÷ proporção), até ALTURA_MAX): a larga fica mais baixa, as
    quadradas mais altas. A imagem embutida tem 2× a altura exibida (nítida em tela de alta densidade), paleta de 128 cores.
    A página não depende de arquivo de fora."""
    import base64
    import io
    from PIL import Image
    for nome in re.findall(r'__LOGO_(\w+?)__', html):
        i = Image.open(os.path.join(AQUI, 'logos', f'{nome}.png')).convert('RGBA')
        prop = i.width / i.height
        # as quase quadradas (PPGAG, LabSpec, NUBRAVA) ficam todas com a mesma altura (pedido do responsável, 30/11)
        h = ALTURA_MAX if prop < 1.5 else min(ALTURA_MAX, round((AREA_LOGO / prop) ** 0.5))
        i = i.resize((round(i.width * 2 * h / i.height), 2 * h), Image.LANCZOS)
        b = io.BytesIO()
        i.quantize(colors=128, method=Image.FASTOCTREE, dither=Image.Dither.NONE).save(b, 'PNG', optimize=True)
        html = html.replace(f'__LOGO_{nome}__', 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode())
        html = html.replace(f'__ALT_{nome}__', f'{h}px')
    assert '__LOGO_' not in html and '__ALT_' not in html
    return html


def com_mapa(html):
    """Troca __MAPA__ (se houver) pelas células de 0,5° do mapa da capa: [lon, lat, precipitação mm/ano], média 1991–2020
    do SAB (pesquisa/dados/capa_mapa.csv, gerado por pesquisa/capa_mapa.py)."""
    import base64                                 # mapas na resolução nativa (0,1°), PNG do Earth Engine
    for nome in re.findall(r'__MAPA_(precipitacao|tmax|tmin)__', html):
        png = os.path.join(AQUI, '..', '..', '..', '..', 'pesquisa', 'dados', f'capa_mapa_{nome}.png')
        html = html.replace(f'__MAPA_{nome}__', 'data:image/png;base64,' + base64.b64encode(open(png, 'rb').read()).decode())
    if '__FAIXAS_NORMAL__' in html:               # faixas de cor dos mapas do normal (pesquisa/capa_faixas.py)
        fx = os.path.join(AQUI, '..', '..', '..', '..', 'pesquisa', 'dados', 'capa_mapa_faixas.json')
        html = html.replace('__FAIXAS_NORMAL__', json.dumps(json.load(open(fx, encoding='utf-8')), ensure_ascii=False,
                                                             separators=(',', ':')))
    if '__NORMAL_REGIOES__' in html:              # normal anual por região, tabela da aba Normal (pesquisa/capa_normal_regioes.py)
        nr = os.path.join(AQUI, '..', '..', '..', '..', 'pesquisa', 'dados', 'capa_normal_regioes.json')
        html = html.replace('__NORMAL_REGIOES__', json.dumps(json.load(open(nr, encoding='utf-8')), ensure_ascii=False,
                                                              separators=(',', ':')))
    if '__MAPA__' not in html:
        return html
    arq = next(c for c in [os.path.join(AQUI, '..', '..', '..', '..', 'pesquisa', 'dados', 'capa_mapa.csv'),
                           os.path.join(AQUI, 'capa_mapa.csv')] if os.path.exists(c))
    with open(arq, encoding='utf-8') as f:
        cel = [[round(float(l['lon']), 2), round(float(l['lat']), 2), int(round(float(l['precipitacao_mm_ano'])))]
               for l in csv.DictReader(f)]
    return html.replace('__MAPA__', json.dumps(cel, separators=(',', ':')))


def main():
    arq = sys.argv[1] if len(sys.argv) > 1 else next((c for c in CANDIDATOS if os.path.exists(c)), CANDIDATOS[0])
    uf = dict(re.findall(r"([A-Z]{2}): '([^']+)'", open(os.path.join(AQUI, 'Codigo.gs'), encoding='utf-8').read()
                         .split('UF: {', 1)[1].split('}', 1)[0]))
    canon = {norm(v): v for v in uf.values()}
    por = {}
    with open(arq, encoding='utf-8') as f:
        for l in csv.DictReader(f):
            e, m = l['Estado'].strip(), l['Municipio'].strip()
            if re.search('unknown|waterbody', e + ' ' + m, re.I):
                continue
            por.setdefault(canon[norm(e)], set()).add(m)
    assert len(por) == 27, sorted(por)
    dados = {e: sorted(v, key=norm) for e, v in sorted(por.items())}
    modelo = open(os.path.join(AQUI, os.environ.get('SAB_MODELO') or 'Formulario_modelo.html'), encoding='utf-8').read()
    alvo = 'var MUNICIPIOS = __MUNICIPIOS__;'
    assert modelo.count(alvo) == 1
    saida = modelo.replace(alvo, 'var MUNICIPIOS = ' + json.dumps(dados, ensure_ascii=False, separators=(',', ':')) + ';')
    saida = com_mapa(com_logos(saida))
    open(os.path.join(AQUI, os.environ.get('SAB_SAIDA') or 'Formulario.html'), 'w', encoding='utf-8').write(saida)
    print(f'Formulario.html: {sum(len(v) for v in dados.values())} municípios em {len(dados)} estados ({len(saida) // 1024} KB)')


if __name__ == '__main__':
    main()
