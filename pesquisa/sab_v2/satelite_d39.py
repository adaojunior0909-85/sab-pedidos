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

[23/12/2026, nº 352] Nota datada "listas do CHIRPS na VZ-1", itens 2 e 3 (decidido pela recomendação):
  - LG-1: a lista do mês é a união global + extra (sem extra, só a global; sem global legível, sem lista): unir_listas;
  - VP-2: marcado a ≤ 1 km OU dentro da célula de arredondamento da localização da lista (|Δlat| e |Δlon| ≤ h). As
    coordenadas da lista vão a 4 casas, zeros à direita não contam, d = casas da que tiver mais. d ≤ 1: h = 0,5 × 10^-d;
    d ≥ 2 e as duas em minuto inteiro (a até max(0,0001°; 0,5 × 10^-d) de um múltiplo de 1/60°): h = 1/120 + 0,5 × 10^-d;
    senão só o 1 km.
  ⚠ a extra ausente ou ilegível é a mesma coisa (None): o mês fica só com a global.
  ⚠ folga de 1e-9 grau na borda da célula (arredondamento do ponto flutuante).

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


def _celula(lat, lon, rs):
    """h (grau) da célula de arredondamento de uma localização da lista, ou None (vale só o 1 km)."""
    casas = rs['casas_do_arredondamento_da_lista']
    xs = [round(float(x), casas) for x in (lat, lon)]
    d = max(len(f'{x:.{casas}f}'.rstrip('0').split('.')[1]) for x in xs)
    meia = 0.5 * 10.0 ** -d
    if d <= rs['casas_sem_minuto']:
        return meia
    folga = max(rs['folga_do_minuto_grau'], meia)
    if all(abs(x - round(x * 60) / 60) <= folga + 1e-9 for x in xs):
        return 1 / 120 + meia
    return None


def _na_celula(p, x, rs):
    la, lo = float(x['latitude']), float(x['longitude'])
    h = _celula(la, lo, rs)
    casas = rs['casas_do_arredondamento_da_lista']
    return h is not None and all(abs(a - round(b, casas)) <= h + 1e-9 for a, b in zip(p, (la, lo)))


def perto(p, x, rs, raio):
    """VZ-1 e VP-2: a estação p (lat, lon) está a ≤ 1 km da localização x da lista, ou na célula de arredondamento dela?"""
    return (_haversine(p, (float(x['latitude']), float(x['longitude'])), raio) <= float(rs['distância_máxima_km'])
            or _na_celula(p, x, rs))


def unir_listas(globais, extras):
    """LG-1: {'AAAA-MM': lista ou None} global e extra → a lista de cada mês."""
    out = {}
    for mes in sorted(set(globais) | set(extras)):
        g = globais.get(mes)
        out[mes] = None if g is None else list(g) + list(extras.get(mes) or [])
    return out


def marcados_chirps(estacoes_meses, cadastro, listas, regras):
    """[{'estação', 'mês': (ano, mês)}] → [(estação, (ano, mês))] marcados, em ordem de (estação, mês)."""
    rs = regras['satélite']
    ini, fim = rs['início'], rs['fim']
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
        if any(perto(p, x, rs, raio) for x in lista):
            out.add((st, (ano, mes)))
    return sorted(out, key=lambda t: (str(t[0]).encode('utf-8'), t[1]))


def tira_marcados(linhas, marcados):
    """Tira as linhas ({'estação', 'data', ...}) dos estação × mês marcados (VZ-1 (a) e (b))."""
    m = {(st, tuple(am)) for st, am in marcados}
    fica = [dict(x) for x in linhas if (x['estação'], (x['data'].year, x['data'].month)) not in m]
    return {'linhas': fica, 'sobrou': bool(fica)}
