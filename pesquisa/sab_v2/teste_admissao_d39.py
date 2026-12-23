# Teste sintético da admissão da estação no D39 (coordenada a ≤ 50 km, altitude AE-1/AV-1/AZ-1, ilhas e tamanho
# mínimo), escrito ANTES do código (regra 5).
#
# [21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit; só dados sintéticos.
# [22/12/2026] "Pode" do responsável de 22/12/2026 18:51:46 UTC (altitudes, código): casos AL3 e AL5 a AL8, das notas
# ALT-1A, ALT-2A e ALT-3A do fim do protocolo, escritos antes do código (regra 5).
#
# O que se confere (PROTOCOLO_D39_GRADE_PROPRIA.md):
#   - §2b.2 item 1 (l.56-58): coordenada dentro do Brasil ou a até 50 km da divisa (≤ 50 km entra; Emenda 3, item 2,
#     l.408: "fora do Brasil a mais de 50 km da divisa"); a função recebe pronto, por estação, se está dentro do Brasil e
#     a distância à divisa em km (⚠ a geometria da divisa do IBGE não é desta função: ver "fora deste teste");
#   - AE-1 (Emenda dos limites, item 11, l.667-668): altitude do cadastro conferida com o SRTM 30 m no ponto; mais de
#     100 m de diferença vai para verificação (l.58); AV-1 e AZ-1 (Emenda 3, item 10, l.528-533): a marcada leva
#     "altitude não verificada", sem troca nem reprovação automática, e segue com a altitude do cadastro; sem altitude no
#     cadastro, o SRTM no ponto, com o aviso "altitude do modelo"; a função recebe pronto o SRTM no ponto;
#   - escolha 15 (l.533-534): as ilhas A302, 332000, A422 e 1738001 ficam fora da grade continental, só para conferência;
#     NO-1 (nota de 23/12/2026): também a BR000082400 do GHCN-Daily, Fernando de Noronha;
#   - tamanho mínimo para a grade (l.534-536; §2b.2 item 5, l.69-71; DA4-1, l.417-420): ≥ 1 ano civil com ≥ 80% dos
#     dias (≥ 292 em 365 e ≥ 293 em 366), sem os dias reprovados pelos itens 5 a 9 e sem os status retirados no item 7,
#     denominador o ano civil inteiro, por variável; a função recebe o diário e as marcas de qc() (ação "reprovado" e
#     "sem dado" tiram o dia; "verificação" e "aviso" não);
#   - cada número vem do `regras` (IT-1, l.548-549); a entrada não muda.
# Leituras declaradas (⚠): "mais de 100 m" = diferença absoluta > 100 m (100 m exatos não vão); a saída da coordenada e
# do tamanho mínimo não tem código do REPROVADOS.csv (o texto não fixa a ação nem o código da estação que não atinge o
# mínimo; teste_qc_d39.py l.53), só o booleano. Estação sem SRTM no ponto: ALT-1A (segue com a altitude do cadastro e
# "altitude não verificada"; ⚠ a saída marca 'verificação' True, como na estação da AV-1); sem altitude também no
# cadastro: ValueError (a rodada para).
# Fora deste teste: a distância à divisa do IBGE e o "dentro do Brasil" (geometria e versão da divisa não fixadas; E3
# l.108-109 diz que foi aplicado contra a máscara de 0,1° do SAB e que a divisa do IBGE está pendente); a leitura do
# SRTM no Earth Engine.
import copy
import math
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

P, TX = 'precipitação', 'temperatura máxima do ar'
REGRAS = {
    'distância_máxima_fora_do_brasil_km': 50.0,                 # §2b.2 item 1 (l.57)
    'diferença_máxima_de_altitude_m': 100.0,                    # §2b.2 item 1 (l.58); AE-1
    'ilhas_fora_da_grade': ['A302', '332000', 'A422', '1738001', 'BR000082400'],   # escolha 15 (l.533) e NO-1 (23/12/2026)
    'altitude_zero_sem_altitude_se_srtm_acima_de_m': 100.0,     # ALT-2A (22/12/2026)
    'altitude_baixa_menor_que_m': 3.0,                          # ALT-3A (22/12/2026)
    'altitude_baixa_sem_altitude_se_srtm_acima_de_m': 100.0,    # ALT-3A (22/12/2026)
    'tamanho_mínimo': {
        'dias_mínimos_no_ano': {365: 292, 366: 293},            # DA4-1 (l.420): ≥ 80% do ano civil inteiro
        'anos_civis_mínimos': 1,                                # l.534-535
        'ações_que_tiram_o_dia': ['reprovado', 'sem dado'],     # itens 5 a 9 (reprovados) e status do item 7 (sem dado)
    },
}

CASOS = []


def caso(ident, pontos, funcao, args, confere, levanta=None):
    CASOS.append({'id': ident, 'pontos': pontos, 'função': funcao, 'args': args, 'confere': confere,
                  'levanta': levanta})


def igual(esp):
    def f(s):
        return [] if s == esp else [f'saiu {s!r}; esperado {esp!r}']
    return f


def erro(s):
    return [f'esperado ValueError; saiu {s!r}']


# ------------------------------------------------------------------------------------------------ coordenada
COORD = [
    {'estação': 'C1', 'dentro_do_brasil': True, 'distância_à_divisa_km': 300.0},
    {'estação': 'C2', 'dentro_do_brasil': False, 'distância_à_divisa_km': 50.0},
    {'estação': 'C3', 'dentro_do_brasil': False, 'distância_à_divisa_km': 50.0001},
    {'estação': 'C4', 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0},
]
caso('CO1', '§2b.2 item 1: dentro entra; fora a 50 km exatos entra; fora a 50,0001 km sai', 'coordenada',
     [COORD, REGRAS], igual([{'estação': 'C1', 'admitida': True}, {'estação': 'C2', 'admitida': True},
                             {'estação': 'C3', 'admitida': False}, {'estação': 'C4', 'admitida': True}]))
caso('CO2', 'IT-1: o limite vem do regras (49 km → C2 sai)', 'coordenada',
     [COORD[:2], dict(REGRAS, **{'distância_máxima_fora_do_brasil_km': 49.0})],
     igual([{'estação': 'C1', 'admitida': True}, {'estação': 'C2', 'admitida': False}]))

# ------------------------------------------------------------------------------------------------ altitude
CAD = [
    {'estação': 'H1', 'altitude': 500.0},     # SRTM 650: diferença 150 → verificação, "altitude não verificada"
    {'estação': 'H2', 'altitude': 500.0},     # SRTM 600: diferença 100 exata → não vai
    {'estação': 'H3', 'altitude': 400.0},     # SRTM 500,5: diferença 100,5 → vai
    {'estação': 'H4', 'altitude': None},      # sem altitude: SRTM 812,4, "altitude do modelo"
    {'estação': 'H5', 'altitude': 900.0},     # SRTM 850: diferença 50 → não vai
]
SRTM = {'H1': 650.0, 'H2': 600.0, 'H3': 500.5, 'H4': 812.4, 'H5': 850.0}
caso('AL1', 'AE-1, AV-1 e AZ-1: >100 m vai para verificação e fica a do cadastro; sem altitude, o SRTM com aviso',
     'altitude', [CAD, SRTM, REGRAS],
     igual([{'estação': 'H1', 'altitude': 500.0, 'verificação': True, 'aviso': 'altitude não verificada'},
            {'estação': 'H2', 'altitude': 500.0, 'verificação': False, 'aviso': ''},
            {'estação': 'H3', 'altitude': 400.0, 'verificação': True, 'aviso': 'altitude não verificada'},
            {'estação': 'H4', 'altitude': 812.4, 'verificação': False, 'aviso': 'altitude do modelo'},
            {'estação': 'H5', 'altitude': 900.0, 'verificação': False, 'aviso': ''}]))
caso('AL2', 'AZ-1: altitude NaN no cadastro conta como sem altitude', 'altitude',
     [[{'estação': 'H6', 'altitude': float('nan')}], {'H6': 15.0}, REGRAS],
     igual([{'estação': 'H6', 'altitude': 15.0, 'verificação': False, 'aviso': 'altitude do modelo'}]))
def al(st, z, verif, aviso):
    return {'estação': st, 'altitude': z, 'verificação': verif, 'aviso': aviso}


NV, MOD = 'altitude não verificada', 'altitude do modelo'
caso('AL3', 'ALT-1A: sem SRTM no ponto, segue com a do cadastro e "não verificada" (inclusive 0 e 1,5 m)', 'altitude',
     [[{'estação': 'H7', 'altitude': 100.0}, {'estação': 'H8', 'altitude': 0.0}, {'estação': 'H9', 'altitude': 1.5}],
      {'H8': float('nan')}, REGRAS],
     igual([al('H7', 100.0, True, NV), al('H8', 0.0, True, NV), al('H9', 1.5, True, NV)]))
caso('AL4', 'IT-1: o limite vem do regras (40 m → H5, com 50 m, vai)', 'altitude',
     [[CAD[4]], SRTM, dict(REGRAS, **{'diferença_máxima_de_altitude_m': 40.0})],
     igual([{'estação': 'H5', 'altitude': 900.0, 'verificação': True, 'aviso': 'altitude não verificada'}]))

caso('AL5', 'ALT-1A: sem SRTM e sem altitude no cadastro → ValueError (a rodada para)', 'altitude',
     [[{'estação': 'H10', 'altitude': None}], {}, REGRAS], erro, levanta=ValueError)
caso('AL6', 'ALT-2A: 0 com SRTM > 100 m usa o SRTM ("do modelo"); até 100 m o 0 fica', 'altitude',
     [[{'estação': c, 'altitude': 0.0} for c in ('Z1', 'Z2', 'Z3', 'Z4')],
      {'Z1': 100.0, 'Z2': 100.5, 'Z3': 5.0, 'Z4': 1100.0}, REGRAS],
     igual([al('Z1', 0.0, False, ''), al('Z2', 100.5, False, MOD), al('Z3', 0.0, False, ''),
            al('Z4', 1100.0, False, MOD)]))
caso('AL7', 'ALT-3A: 0 < cadastro < 3 m com SRTM > 100 m usa o SRTM; 3 m e negativo seguem a AV-1', 'altitude',
     [[{'estação': 'B1', 'altitude': 1.15}, {'estação': 'B2', 'altitude': 2.99}, {'estação': 'B3', 'altitude': 3.0},
       {'estação': 'B4', 'altitude': 2.0}, {'estação': 'B5', 'altitude': -5.0}],
      {'B1': 1136.0, 'B2': 100.5, 'B3': 265.0, 'B4': 100.0, 'B5': 200.0}, REGRAS],
     igual([al('B1', 1136.0, False, MOD), al('B2', 100.5, False, MOD), al('B3', 3.0, True, NV),
            al('B4', 2.0, False, ''), al('B5', -5.0, True, NV)]))
caso('AL8', 'IT-1: os limites da ALT-2A e da ALT-3A vêm do regras', 'altitude',
     [[{'estação': 'B1', 'altitude': 1.15}, {'estação': 'Z2', 'altitude': 0.0}, {'estação': 'B7', 'altitude': 0.5}],
      {'B1': 1136.0, 'Z2': 100.5, 'B7': 300.0},
      dict(REGRAS, **{'altitude_baixa_menor_que_m': 1.0, 'altitude_zero_sem_altitude_se_srtm_acima_de_m': 200.0,
                      'altitude_baixa_sem_altitude_se_srtm_acima_de_m': 500.0})],
     igual([al('B1', 1.15, True, NV), al('Z2', 0.0, True, NV), al('B7', 0.5, True, NV)]))

# ------------------------------------------------------------------------------------------------ ilhas
caso('IL1', 'escolha 15: as ilhas do cadastro ficam fora da grade continental (ordem OC-1); "A3020" não é ilha',
     'ilhas', [[{'estação': c} for c in ('X1', 'A302', '332000', 'A3020', '1738001')], REGRAS],
     igual(['1738001', '332000', 'A302']))
caso('IL2', 'NO-1: a BR000082400 do GHCN-Daily, Fernando de Noronha, também fica fora; a BR000082401 não',
     'ilhas', [[{'estação': c} for c in ('BR000082400', 'A302', 'BR000082401')], REGRAS],
     igual(['A302', 'BR000082400']))


# ------------------------------------------------------------------------------------------------ tamanho mínimo
def dias(ano, n, inicio=1):
    d0 = date(ano, 1, 1) + timedelta(days=inicio - 1)
    return [d0 + timedelta(days=i) for i in range(n)]


def diario(st, var, ds, valor=1.0):
    return [{'estação': st, 'variável': var, 'data': d, 'valor': valor} for d in ds]


def marca(st, var, d0, d1, acao):
    return {'estação': st, 'variável': var, 'data_inicial': d0, 'data_final': d1, 'teste': 'x', 'ação': acao,
            'código': 'x', 'marcado_por': ''}


def t(st, var, anos, entra):
    return {'estação': st, 'variável': var, 'anos_civis_válidos': anos, 'entra_na_grade': entra}


DI = (diario('T1', P, dias(2001, 292))                # 365 dias: 292 basta
      + diario('T2', P, dias(2001, 291))              # 291 não
      + diario('T3', P, dias(2004, 292))              # 366 dias: 292 não
      + diario('T4', P, dias(2004, 293))              # 293 basta
      + diario('T5', P, dias(2001, 291) + dias(2002, 291)))   # dois anos com 291: não
caso('TM1', 'DA4-1 e l.534-536: ≥ 292 em 365, ≥ 293 em 366, por ano civil inteiro', 'tamanho_minimo',
     [DI, [], REGRAS], igual([t('T1', P, 1, True), t('T2', P, 0, False), t('T3', P, 0, False),
                              t('T4', P, 1, True), t('T5', P, 0, False)]))

DI2 = diario('T6', P, dias(2001, 300)) + diario('T6', TX, dias(2001, 300))
MA2 = ([marca('T6', P, date(2001, 1, 1), date(2001, 1, 1), 'reprovado') for _ in range(1)]
       + [marca('T6', P, date(2001, 1, 2), date(2001, 1, 8), 'sem dado')]          # 7 dias no intervalo
       + [marca('T6', P, date(2001, 1, 9), date(2001, 1, 9), 'reprovado')]
       + [marca('T6', TX, date(2001, 1, 1), date(2001, 1, 30), 'verificação')]    # não tira
       + [marca('T6', TX, date(2001, 2, 1), date(2001, 2, 5), 'aviso')])           # não tira
caso('TM2', 'l.534-535: sem os reprovados e os "sem dado" (intervalo da marca inteiro); verificação e aviso não '
     'tiram; por variável', 'tamanho_minimo', [DI2, MA2, REGRAS],
     igual([t('T6', P, 0, False), t('T6', TX, 1, True)]))

v = diario('T7', P, dias(2001, 294))
v[0]['valor'] = None
v[1]['valor'] = float('nan')
v[2]['valor'] = None
caso('TM3', 'dia com valor None ou NaN não conta (294 − 3 = 291 → não)', 'tamanho_minimo', [v, [], REGRAS],
     igual([t('T7', P, 0, False)]))
caso('TM4', 'IT-1: os mínimos vêm do regras (2 anos civis → T1 com 1 ano não entra)', 'tamanho_minimo',
     [diario('T1', P, dias(2001, 292)), [],
      dict(REGRAS, **{'tamanho_mínimo': dict(REGRAS['tamanho_mínimo'], **{'anos_civis_mínimos': 2})})],
     igual([t('T1', P, 1, False)]))


def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        import admissao_d39                        # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import admissao_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético da admissão da estação do D39: {len(CASOS)} casos\n')
    for c in CASOS:
        args = copy.deepcopy(c['args'])
        rot = f'[{c["id"]}] {c["função"]}(): {c["pontos"]}'
        try:
            saida = getattr(admissao_d39, c['função'])(*args)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        NotImplementedError ({e}): função vazia')
            continue
        except (Exception, SystemExit) as e:
            if c['levanta'] is not None and isinstance(e, c['levanta']) and args == c['args']:
                passou += 1
                print(f'PASSOU  {rot}')
                continue
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        levantou {type(e).__name__}: {e}')
            continue
        try:
            probs = c['confere'](saida)
        except (Exception, SystemExit) as e:
            probs = [f'saída fora do formato: {type(e).__name__}: {e}']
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
