"""Estações do CHIRPS no D39: marcação dos estação × mês a ≤ 1 km das listas mensais (VZ-1), no período da PS-1, e o
filtro que tira os marcados da comparação e da rede guardada.

[21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit. Escrito depois do teste
pesquisa/sab_v2/teste_satelite_d39.py (5 casos, rodado antes contra as funções vazias).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda dos limites, item 3):
  - PS-1 (l.614): CHIRPS v2 diário de 01/01/1981 até a última imagem lida antes do primeiro disparo;
  - VZ-1 (l.615): estação × mês da precipitação a ≤ 1 km de uma localização da lista daquele mês: marcado; mês sem
    lista legível: marcado; (a) sai da comparação e, sem sobra, o satélite não entra; (b) sai da rede guardada se o
    satélite entrar;
  - haversine, raio do `regras` (6.371,0 km; GE-1, l.619).
Cada número vem do `regras` (IT-1, l.547-550); nada embutido.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ listas = {'AAAA-MM': [{'latitude', 'longitude'}] ou None}; mês ausente do dicionário = sem lista legível.
  ⚠ só os meses que tocam o período da PS-1 ('início' a 'fim', inclusive) são considerados; os de fora não são marcados.
  ⚠ ≤ 1 km inclusive; estação sem cadastro: KeyError.
  ⚠ [21/12/2026] distância: a VZ-1 (l.615) não diz a fórmula; vale a do projeto, haversine com o raio do `regras`
    (6.371,0 km), como na GE-1 (l.619) e na Emenda 3 (l.408).
  ⚠ tira_marcados: a linha sai quando (estação, (ano, mês) da 'data') está nos marcados; 'sobrou' = ficou alguma linha.
Só a biblioteca padrão. Sem Earth Engine, sem rede, sem gravar nada. Nenhuma função muda a entrada.
"""
import math
from datetime import date


def _haversine(a, b, raio):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * raio * math.asin(min(1.0, math.sqrt(h)))


def marcados_chirps(estacoes_meses, cadastro, listas, regras):
    """[{'estação', 'mês': (ano, mês)}] → [(estação, (ano, mês))] marcados, em ordem de (estação, mês)."""
    rs = regras['satélite']
    ini, fim = rs['início'], rs['fim']
    lim = float(rs['distância_máxima_km'])
    raio = float(regras['raio_da_terra_km'])
    pos = {c['estação']: (float(c['latitude']), float(c['longitude'])) for c in cadastro}
    out = set()
    for r in estacoes_meses:
        st, (ano, mes) = r['estação'], tuple(r['mês'])
        primeiro = date(ano, mes, 1)
        ultimo = date(ano + (mes == 12), mes % 12 + 1, 1)                  # 1º dia do mês seguinte
        if not (primeiro <= fim and ultimo > ini):                         # fora do período da PS-1
            continue
        lista = listas.get(f'{ano:04d}-{mes:02d}')
        if lista is None:                                                  # mês sem lista legível
            out.add((st, (ano, mes)))
            continue
        p = pos[st]
        if any(_haversine(p, (float(x['latitude']), float(x['longitude'])), raio) <= lim for x in lista):
            out.add((st, (ano, mes)))
    return sorted(out, key=lambda t: (str(t[0]).encode('utf-8'), t[1]))


def tira_marcados(linhas, marcados):
    """Tira as linhas ({'estação', 'data', ...}) dos estação × mês marcados (VZ-1 (a) e (b))."""
    m = {(st, tuple(am)) for st, am in marcados}
    fica = [dict(x) for x in linhas if (x['estação'], (x['data'].year, x['data'].month)) not in m]
    return {'linhas': fica, 'sobrou': bool(fica)}
