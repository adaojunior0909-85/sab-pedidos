# Teste sintético das estações do CHIRPS no D39 (VZ-1, com o período da PS-1), escrito ANTES do código (regra 5).
#
# [21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit; só dados sintéticos.
#
# O que se confere (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda dos limites, item 3):
#   - PS-1 (l.614): CHIRPS v2 diário de 01/01/1981 até a última imagem lida antes do primeiro disparo (data na ficha);
#   - VZ-1 (l.615): cada estação × mês da precipitação a ≤ 1 km de uma localização da lista daquele mês fica marcado;
#     mês sem lista legível conta como marcado; (a) os marcados saem da comparação do concorrente com satélite contra o
#     melhor sem satélite, e, se não sobrar estação × mês, o satélite não entra; (b) se o satélite entrar, os marcados
#     saem da precipitação da rede guardada (o mesmo filtro);
#   - distância haversine, raio 6.371,0 km (GE-1, l.619; E3 l.107);
#   - cada número vem do `regras` (IT-1); a entrada não muda.
# Leituras declaradas (⚠): mês ausente do dicionário de listas = sem lista legível (marcado); só os meses que tocam o
# período da PS-1 (de 'início' a 'fim', inclusive) são considerados, e os de fora não são marcados (o satélite não é
# usado neles); ≤ 1 km inclusive.
# Fora deste teste: a leitura das listas do CHC e o SHA-256 delas (download, fora da função); o uso do satélite na
# interpolação (IN-8, LC-1 (v)).
import copy
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REGRAS = {
    'raio_da_terra_km': 6371.0,                                         # GE-1; E3 l.107
    'satélite': {'início': date(1981, 1, 1), 'fim': date(2026, 10, 31),  # PS-1 (fim: só de teste)
                 'distância_máxima_km': 1.0,                            # VZ-1
                 # nº 352 (nota de 23/12, listas do CHIRPS), itens 3 (a) e (b)
                 'casas_do_arredondamento_da_lista': 4, 'casas_sem_minuto': 1, 'folga_do_minuto_grau': 0.0001},
}
# [23/12/2026, nº 352] base com 4 casas e fora do minuto inteiro: a lista não é "arredondada" e os casos de antes cobram
# o mesmo que antes (só o 1 km).
LAT0, LON0 = -20.0037, -45.0041
CAD = [
    {'estação': 'P1', 'latitude': LAT0 + 0.004, 'longitude': LON0},      # 0,445 km da localização
    {'estação': 'P2', 'latitude': LAT0 + 0.008993, 'longitude': LON0},   # 0,99998 km: marcado
    {'estação': 'P3', 'latitude': LAT0 + 0.008994, 'longitude': LON0},   # 1,00009 km: não
    {'estação': 'P4', 'latitude': LAT0 + 0.02, 'longitude': LON0},       # 2,22 km: não
]
LOC = [{'latitude': LAT0, 'longitude': LON0}]


def em(st, ano, mes):
    return {'estação': st, 'mês': (ano, mes)}


EM = [em(s, 2001, 1) for s in ('P1', 'P2', 'P3', 'P4')] + [
    em('P1', 2001, 2),          # fevereiro: lista sem P1 → não
    em('P4', 2001, 3),          # março: lista ilegível (None) → marcado
    em('P4', 2001, 4),          # abril: sem lista no dicionário → marcado
    em('P4', 1980, 12),         # fora da PS-1 (antes) → não
    em('P4', 2026, 11),         # fora da PS-1 (depois) → não
]
LISTAS = {'2001-01': LOC, '2001-02': [{'latitude': 0.0, 'longitude': 0.0}], '2001-03': None}

CASOS = []


def caso(ident, pontos, funcao, args, esperado):
    CASOS.append({'id': ident, 'pontos': pontos, 'função': funcao, 'args': args, 'esperado': esperado})


caso('SA1', 'VZ-1: ≤ 1 km marcado (0,445 e 0,99998 km), > 1 km não; mês sem lista ou ilegível marcado; fora da PS-1 '
     'não; ordem (estação, mês)', 'marcados_chirps', [EM, CAD, LISTAS, REGRAS],
     [('P1', (2001, 1)), ('P2', (2001, 1)), ('P4', (2001, 3)), ('P4', (2001, 4))])
caso('SA2', 'IT-1: a distância vem do regras (2,5 km → P3 e P4 marcados em 2001-01)', 'marcados_chirps',
     [EM[:4], CAD, LISTAS, dict(REGRAS, **{'satélite': dict(REGRAS['satélite'], **{'distância_máxima_km': 2.5})})],
     [('P1', (2001, 1)), ('P2', (2001, 1)), ('P3', (2001, 1)), ('P4', (2001, 1))])
caso('SA3', 'PS-1: o fim vem do regras (fim 2026-11-05 → 2026-11 entra e, sem lista, marcado)', 'marcados_chirps',
     [[em('P4', 2026, 11)], CAD, {}, dict(REGRAS, **{'satélite': dict(REGRAS['satélite'], fim=date(2026, 11, 5))})],
     [('P4', (2026, 11))])

LIN = [{'estação': 'P1', 'data': date(2001, 1, 5), 'erro': 1.0},
       {'estação': 'P1', 'data': date(2001, 2, 5), 'erro': 2.0},
       {'estação': 'P4', 'data': date(2001, 3, 9), 'erro': 3.0},
       {'estação': 'P3', 'data': date(2001, 1, 9), 'erro': 4.0}]
MARC = [('P1', (2001, 1)), ('P4', (2001, 3))]
caso('SA4', 'VZ-1 (a) e (b): os marcados saem; sobrou estação × mês → o satélite pode entrar', 'tira_marcados',
     [LIN, MARC], {'linhas': [LIN[1], LIN[3]], 'sobrou': True})
caso('SA5', 'VZ-1 (a): nada sobra → o satélite não entra', 'tira_marcados',
     [LIN[:1] + LIN[2:3], MARC], {'linhas': [], 'sobrou': False})


# ---- [23/12/2026, nº 352] VP-2 (célula de arredondamento além do 1 km) e LG-1 (união global + extra)
def arred(ident, pontos, loc, casos_dlat_dlon):
    """casos: [(nome, Δlat, Δlon, marcado?)] em relação à localização `loc` (lat, lon) da lista."""
    cad = [{'estação': n, 'latitude': loc[0] + a, 'longitude': loc[1] + o} for n, a, o, _ in casos_dlat_dlon]
    esperado = sorted((n, (2001, 1)) for n, _, _, m in casos_dlat_dlon if m)
    caso(ident, pontos, 'marcados_chirps',
         [[em(n, 2001, 1) for n, _, _, _ in casos_dlat_dlon], cad,
          {'2001-01': [{'latitude': loc[0], 'longitude': loc[1]}]}, REGRAS], esperado)


arred('SA6', '(a) 1 casa: h = 0,05° em cada eixo (≤ inclusive)', (-20.3, -45.7),
      [('C', 0.05, -0.05, True), ('F1', 0.0501, 0.0, False), ('F2', 0.0, 0.0501, False)])
arred('SA7', '(a) 0 casa (zeros à direita não contam): h = 0,5°', (-20.0, -45.0),
      [('C', 0.49, 0.49, True), ('F', 0.51, 0.0, False)])
arred('SA8', 'd = a coordenada com MAIS casas (lat 1, lon 3): d = 3, fora do minuto → só 1 km', (-20.3, -45.137),
      [('F', 0.02, 0.0, False), ('C', 0.004, 0.0, True)])
# minuto inteiro escrito com 4 casas: -20°31' = -20,5167 e -45°13' = -45,2167; h = 1/120 + 0,00005 = 0,008383°
arred('SA9', '(b) minuto inteiro, d = 4: h = 1/120 + 0,00005 grau (além do 1 km na diagonal)', (-20.5167, -45.2167),
      [('C', 0.0083, 0.0083, True), ('F', 0.0100, 0.0, False), ('G', 0.0100, 0.0100, False)])
# 2 casas, compatível pela meia unidade (0,005): h = 1/120 + 0,005 = 0,013333°
arred('SA10', '(b) minuto inteiro, d = 2: h = 1/120 + 0,005 grau', (-20.52, -45.22),
      [('C', 0.0133, 0.0133, True), ('F', 0.0134, 0.0134, False)])
arred('SA11', 'antes de contar casas, a 4 casas: 6 casas perto de 1 casa vira (a)', (-20.300004, -45.699996),
      [('C', 0.049, 0.049, True)])
arred('SA13', '(b) exige AS DUAS em minuto inteiro (lon fora): só 1 km', (-20.5167, -45.1370), [('F', 0.0083, 0.0083, False)])
arred('SA14', '(b) folga de 0,0001° (maior que a meia unidade de 4 casas)', (-20.5166, -45.2167), [('C', 0.0083, 0.0083, True)])
G = {'2001-01': LOC, '2001-02': None, '2001-03': LOC}
X = {'2001-01': [{'latitude': 1.0, 'longitude': 2.0}], '2001-02': LOC, '2001-04': LOC}
caso('SA12', 'LG-1: união global + extra por mês; sem extra, só a global; sem global legível, sem lista (None)',
     'unir_listas', [G, X],
     {'2001-01': LOC + X['2001-01'], '2001-02': None, '2001-03': LOC, '2001-04': None})


def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        import satelite_d39                        # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import satelite_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético das estações do CHIRPS (VZ-1) do D39: {len(CASOS)} casos\n')
    for c in CASOS:
        args = copy.deepcopy(c['args'])
        rot = f'[{c["id"]}] {c["função"]}(): {c["pontos"]}'
        try:
            saida = getattr(satelite_d39, c['função'])(*args)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        NotImplementedError ({e}): função vazia')
            continue
        except (Exception, SystemExit) as e:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        levantou {type(e).__name__}: {e}')
            continue
        probs = [] if saida == c['esperado'] else [f'saiu {saida!r}; esperado {c["esperado"]!r}']
        if args != c['args']:
            probs.append('a função alterou a entrada')
        if probs:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}')
            for p in probs:
                print(f'        {p}')
        else:
            passou += 1
            print(f'PASSOU  {rot}')
    print()
    print(f'Casos: {len(CASOS)}; passaram: {passou}; falharam: {len(falhas)}'
          + (f' (NotImplementedError em {nao_impl}: rodada contra as funções vazias)' if nao_impl else ''))
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
