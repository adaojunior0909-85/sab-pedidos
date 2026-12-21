"""Pixel da estação no D39 (BP-1) e estações agrupadas por pixel.

[21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit. Escrito depois do teste
pesquisa/sab_v2/teste_pixel_d39.py (13 casos, rodado antes contra as funções vazias).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - BP-1 (Emenda 3, item 11, l.544-547): coluna = ⌊(longitude + 74,0) ÷ passo⌋, linha = ⌊(5,300001621246338 −
    latitude) ÷ passo⌋, passo 0,09999847412109375°, coordenada com 6 casas e conta decimal exata; na linha entre dois
    pixels, o pixel a leste ou ao sul (é o que o piso dá);
  - grade de 452 × 391 pixels (Emenda da resolução da etapa 2 da R1, item 1, l.327-328);
  - Emenda da unidade do ponto, item 2 (l.292-294): as estações do mesmo pixel são avaliadas juntas.
Cada número vem do `regras` (IT-1, l.547-550).

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ coordenada levada a 6 casas como em limites_d39._piso: Decimal(repr(float)) e quantize (arredondamento do Decimal,
    metade para o par), só relevante para coordenada com mais de 6 casas; os números do `regras` entram por repr.
  ⚠ fora das colunas 0..451 ou das linhas 0..390: None (sem pixel), e a estação fica fora do agrupamento.
  ⚠ ordem dos códigos no pixel: OC-1 (l.426), bytes em UTF-8.
Só a biblioteca padrão. Sem Earth Engine, sem rede, sem gravar nada. Nenhuma função muda a entrada.
"""
from decimal import Decimal, ROUND_FLOOR


def _dec(x):
    return Decimal(repr(float(x)))


def pixel(latitude, longitude, regras):
    """(coluna, linha) do pixel de 0,1° da estação (BP-1), ou None fora da grade."""
    rp = regras['pixel']
    q = Decimal(1).scaleb(-int(rp['casas_decimais_da_coordenada']))
    lat = _dec(latitude).quantize(q)
    lon = _dec(longitude).quantize(q)
    passo = _dec(rp['passo'])
    col = int(((lon - _dec(rp['origem_oeste'])) / passo).to_integral_value(rounding=ROUND_FLOOR))
    lin = int(((_dec(rp['origem_norte']) - lat) / passo).to_integral_value(rounding=ROUND_FLOOR))
    if not (0 <= col < int(rp['colunas']) and 0 <= lin < int(rp['linhas'])):
        return None
    return (col, lin)


def estacoes_por_pixel(cadastro, regras):
    """{(coluna, linha): [códigos na ordem OC-1]} das estações do cadastro que caem na grade."""
    out = {}
    for e in cadastro:
        p = pixel(e['latitude'], e['longitude'], regras)
        if p is not None:
            out.setdefault(p, []).append(str(e['estação']))
    return {p: sorted(v, key=lambda c: c.encode('utf-8')) for p, v in out.items()}
