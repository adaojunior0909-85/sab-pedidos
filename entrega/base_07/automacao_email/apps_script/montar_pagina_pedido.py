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


def com_logos(html):
    """Troca __LOGO_<nome>__ pela logo de logos/<nome>.png embutida (128 px de altura, 2× a exibida; paleta de 128
    cores), para a página do Apps Script não depender de arquivo de fora."""
    import base64
    import io
    from PIL import Image
    for nome in re.findall(r'__LOGO_(\w+?)__', html):
        i = Image.open(os.path.join(AQUI, 'logos', f'{nome}.png')).convert('RGBA')
        i = i.resize((round(i.width * 128 / i.height), 128), Image.LANCZOS)
        b = io.BytesIO()
        i.quantize(colors=128, method=Image.FASTOCTREE, dither=Image.Dither.NONE).save(b, 'PNG', optimize=True)
        html = html.replace(f'__LOGO_{nome}__', 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode())
    assert '__LOGO_' not in html
    return html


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
    modelo = open(os.path.join(AQUI, 'Formulario_modelo.html'), encoding='utf-8').read()
    alvo = 'var MUNICIPIOS = __MUNICIPIOS__;'
    assert modelo.count(alvo) == 1
    saida = modelo.replace(alvo, 'var MUNICIPIOS = ' + json.dumps(dados, ensure_ascii=False, separators=(',', ':')) + ';')
    saida = com_logos(saida)
    open(os.path.join(AQUI, 'Formulario.html'), 'w', encoding='utf-8').write(saida)
    print(f'Formulario.html: {sum(len(v) for v in dados.values())} municípios em {len(dados)} estados ({len(saida) // 1024} KB)')


if __name__ == '__main__':
    main()
