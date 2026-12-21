# Teste sintético da janela do dia e do mínimo de horas do D39 (MH-1), escrito ANTES do código (regra 5).
#
# [21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC ("escrever e rodar as partes do D39 que
# ainda não têm módulo (etapa 6), uma por vez, até onde der", sem commit, com teste antes). Só dados sintéticos.
#
# O que se confere (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda 3, item 1, l.385-399; RASCUNHO_EMENDA3_D39.md l.459-464):
#   - escolha 1 (l.387-389): precipitação de 10 UTC de D−1 a 10 UTC de D; variáveis do ar de 0 a 24 UTC;
#   - radiação solar: soma de 0–24 UTC (AN-6, Emenda dos limites, item 1; BRDWGD_COMO_FOI_FEITO l.25);
#   - MH-1 (l.397-399): nas séries horárias, o dia só tem valor com ≥ 22 horas com dado na janela da variável; o valor
#     é a soma (precipitação, radiação solar), a máxima das máximas (temperatura máxima do ar), a mínima das mínimas
#     (temperatura mínima do ar) e a média (demais: umidade relativa do ar, velocidade do vento);
#   - com menos de 22 horas, o dia fica sem dado (RASCUNHO_EMENDA3_D39.md l.460): o dia NÃO sai na tabela (como no QC,
#     "sem dado" é a ausência no arquivo, D39 l.395);
#   - cada número e cada janela vêm do `regras`, nada embutido (IT-1, D39 l.548-549);
#   - a entrada não muda.
#
# Contrato da entrada (leitura declarada, ⚠ para a revisão do decisor-sab):
#   horarias = lista de {'estação', 'variável', 'início', 'valor'}; 'início' = datetime UTC do começo do intervalo de
#   1 hora que o valor cobre, na hora cheia; a hora entra na janela [início_da_janela, fim_da_janela) do dia quando o
#   intervalo inteiro cabe nela. ⚠ Qual rótulo cada fonte usa (começo ou fim do intervalo) é fato da ficha da fonte
#   (§2b.4) e não está no protocolo nem conferido: a conversão do rótulo para 'início' fica fora da função.
#   'valor' None ou NaN = hora sem dado. Hora fora da hora cheia ou repetida (mesma estação, variável e início): erro.
#   Saída = lista de {'estação', 'variável', 'data', 'valor', 'horas'}, em ordem de (estação, variável, data).
#
# Fora deste teste: DS-1 (deslocamento por estação, outro módulo); o deslocamento de 2 h declarado das convencionais do
# INMET (só declaração, não muda dado; l.388); a troca de janela em 2026 e a mistura em P − Qs (só declaração).
import copy
import math
import os
import sys
from datetime import date, datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

P, TX, TN, UR, VV, RS = ('precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar',
                         'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar')

REGRAS = {
    'janela_do_dia': {                      # horas a partir das 00 UTC do dia D: [início, fim)
        P: (-14, 10),                       # 10 UTC de D−1 a 10 UTC de D (escolha 1)
        TX: (0, 24), TN: (0, 24), UR: (0, 24), VV: (0, 24),   # variáveis do ar, 0 a 24 UTC (escolha 1)
        RS: (0, 24),                        # soma de 0–24 UTC (AN-6)
    },
    'horas_mínimas_do_dia': 22,             # MH-1
    'agregação_do_dia': {P: 'soma', RS: 'soma', TX: 'máxima', TN: 'mínima', UR: 'média', VV: 'média'},   # MH-1
}

TOL = 1e-9
D = date(2001, 3, 15)


def h(st, var, dia, hora, valor):
    return {'estação': st, 'variável': var, 'início': datetime(dia.year, dia.month, dia.day) + timedelta(hours=hora),
            'valor': valor}


def janela(st, var, dia, ini, fim, valores):
    """Uma hora por valor, de ini a fim (horas a partir das 00 UTC de 'dia')."""
    assert len(valores) == fim - ini
    return [h(st, var, dia, ini + i, v) for i, v in enumerate(valores)]


def linha(st, var, dia, valor, horas):
    return {'estação': st, 'variável': var, 'data': dia, 'valor': valor, 'horas': horas}


def confere(esperado):
    def f(saida):
        probs = []
        s = list(saida)
        if len(s) != len(esperado):
            probs.append(f'{len(s)} linhas; esperadas {len(esperado)}: {esperado}; saiu {s}')
            return probs
        for a, b in zip(s, esperado):
            for k in ('estação', 'variável', 'data', 'horas'):
                if a.get(k) != b[k]:
                    probs.append(f'{k}: saiu {a.get(k)!r}, esperado {b[k]!r}')
            if a.get('valor') is None or abs(float(a['valor']) - b['valor']) > TOL:
                probs.append(f'valor ({b["estação"]}, {b["variável"]}, {b["data"]}): saiu {a.get("valor")!r}, '
                             f'esperado {b["valor"]!r}')
        return probs
    return f


def erro_esperado(saida):
    return [f'esperado ValueError; saiu {saida!r}']


CASOS = []


def caso(ident, pontos, horarias, confere_fn, levanta=None):
    CASOS.append({'id': ident, 'pontos': pontos, 'args': [horarias, REGRAS], 'confere': confere_fn,
                  'levanta': levanta})


# J1: 24 horas de precipitação na janela de 10 UTC de D−1 a 10 UTC de D → soma das 24.
caso('J1', 'escolha 1 + MH-1: precipitação, 24 horas na janela 10–10 UTC, soma',
     janela('A001', P, D, -14, 10, [1.0] * 24), confere([linha('A001', P, D, 24.0, 24)]))

# J2: 22 horas com dado (2 None) → soma das 22.
v = [0.5] * 24
v[3] = None
v[20] = None
caso('J2', 'MH-1: 22 horas com dado basta; soma das 22', janela('A001', P, D, -14, 10, v),
     confere([linha('A001', P, D, 11.0, 22)]))

# J3: 21 horas com dado (3 faltando: None, NaN e hora ausente) → dia sem dado (não sai).
v = [2.0] * 24
v[0] = None
v[1] = float('nan')
hs = janela('A001', P, D, -14, 10, v)
del hs[10]
caso('J3', 'MH-1: 21 horas (None, NaN e hora ausente) → dia sem dado', hs, confere([]))

# J4: bordas da janela da precipitação: a hora que começa às 10 UTC de D é do dia D+1; a que começa às 09 UTC de D−1
# é do dia D−1. Com 24 horas no D e só essas duas fora, os dias D−1 e D+1 ficam sem dado (1 hora cada).
hs = janela('A001', P, D, -14, 10, [1.0] * 24)
hs.append(h('A001', P, D, 10, 50.0))          # 10 UTC de D: janela de D+1
hs.append(h('A001', P, D, -15, 70.0))         # 09 UTC de D−1: janela de D−1
caso('J4', 'escolha 1: bordas [10 UTC de D−1, 10 UTC de D); hora das 10 UTC de D vai para D+1', hs,
     confere([linha('A001', P, D, 24.0, 24)]))

# J5: J4 com os dias vizinhos completos, para ver a hora de borda somada no dia certo.
hs = (janela('A001', P, D - timedelta(days=1), -14, 10, [0.0] * 23 + [70.0])   # última hora de D−1: 09 UTC de D−1
      + janela('A001', P, D, -14, 10, [1.0] * 24)
      + janela('A001', P, D + timedelta(days=1), -14, 10, [50.0] + [0.0] * 23))  # primeira de D+1: 10 UTC de D
caso('J5', 'escolha 1: a hora das 09 UTC de D−1 soma em D−1 e a das 10 UTC de D em D+1', hs,
     confere([linha('A001', P, D - timedelta(days=1), 70.0, 24), linha('A001', P, D, 24.0, 24),
              linha('A001', P, D + timedelta(days=1), 50.0, 24)]))

# J6: temperatura máxima do ar: máxima das máximas na janela 0–24 UTC; a hora das 00 UTC de D+1 (40 °C) não entra.
v = [20.0 + i * 0.1 for i in range(24)]
v[15] = 33.3
hs = janela('A002', TX, D, 0, 24, v) + [h('A002', TX, D + timedelta(days=1), 0, 40.0)]
caso('J6', 'escolha 1 + MH-1: temperatura máxima do ar, máxima das máximas em 0–24 UTC', hs,
     confere([linha('A002', TX, D, 33.3, 24)]))

# J7: temperatura mínima do ar: mínima das mínimas; a hora das 23 UTC de D−1 (−5 °C) não entra; 22 horas.
v = [15.0 - (i % 7) * 0.5 for i in range(24)]
v[4] = 9.1
v[22] = None
v[23] = None
hs = janela('A002', TN, D, 0, 24, v) + [h('A002', TN, D, -1, -5.0)]
caso('J7', 'escolha 1 + MH-1: temperatura mínima do ar, mínima das mínimas, 22 horas', hs,
     confere([linha('A002', TN, D, 9.1, 22)]))

# J8: umidade relativa do ar e velocidade do vento: média das horas com dado.
v_ur = [60.0] * 12 + [80.0] * 12
v_vv = [2.0] * 23 + [None]
caso('J8', 'MH-1: média na umidade relativa do ar e na velocidade do vento',
     janela('A003', UR, D, 0, 24, v_ur) + janela('A003', VV, D, 0, 24, v_vv),
     confere([linha('A003', UR, D, 70.0, 24), linha('A003', VV, D, 2.0, 23)]))

# J9: radiação solar: soma em 0–24 UTC (não na janela da precipitação).
v = [0.0] * 9 + [1.5] * 12 + [0.0] * 3
caso('J9', 'AN-6 + MH-1: radiação solar, soma de 0–24 UTC',
     janela('A003', RS, D, 0, 24, v) + [h('A003', RS, D, -2, 9.0)],
     confere([linha('A003', RS, D, 18.0, 24)]))

# J10: duas estações e duas variáveis embaralhadas: saída na ordem (estação, variável, data).
hs = (janela('B002', P, D, -14, 10, [1.0] * 24) + janela('A009', TX, D, 0, 24, [10.0] * 24)
      + janela('A009', P, D, -14, 10, [2.0] * 24))
hs = hs[::-1]
caso('J10', 'saída em ordem de (estação, variável, data), entrada embaralhada', hs,
     confere([linha('A009', P, D, 48.0, 24), linha('A009', TX, D, 10.0, 24), linha('B002', P, D, 24.0, 24)]))

# J11: o mínimo de horas vem do `regras` (IT-1): com 23 no regras, 22 horas não bastam.
caso('J11', 'IT-1: horas mínimas lidas do regras (23 → 22 horas não bastam)', None, confere([]))
v = [1.0] * 24
v[0] = None
v[1] = None
CASOS[-1]['args'] = [janela('A001', P, D, -14, 10, v), dict(REGRAS, **{'horas_mínimas_do_dia': 23})]

# J12: hora fora da hora cheia → ValueError.
hs = janela('A001', P, D, -14, 10, [1.0] * 24)
hs[5] = dict(hs[5], **{'início': hs[5]['início'] + timedelta(minutes=30)})
caso('J12', 'entrada: hora fora da hora cheia → ValueError', hs, erro_esperado, levanta=ValueError)

# J13: hora repetida (mesma estação, variável e início) → ValueError.
hs = janela('A001', P, D, -14, 10, [1.0] * 24)
hs.append(dict(hs[3]))
caso('J13', 'entrada: hora repetida → ValueError', hs, erro_esperado, levanta=ValueError)


def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        import janela_d39                          # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import janela_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético da janela do dia e da MH-1 do D39: {len(CASOS)} casos\n')
    for c in CASOS:
        args = copy.deepcopy(c['args'])
        rot = f'[{c["id"]}] diario_de_horarias(): {c["pontos"]}'
        try:
            saida = janela_d39.diario_de_horarias(*args)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        NotImplementedError ({e}): função vazia')
            continue
        except (Exception, SystemExit) as e:
            if c['levanta'] is not None and isinstance(e, c['levanta']):
                if args != c['args']:
                    falhas.append(c['id'])
                    print(f'FALHOU  {rot}\n        a função alterou a entrada')
                else:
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
          + (f' (NotImplementedError em {nao_impl}: rodada contra a função vazia)' if nao_impl else ''))
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
