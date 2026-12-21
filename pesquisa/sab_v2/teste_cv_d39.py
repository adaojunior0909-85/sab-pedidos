# Teste sintético do laço da validação cruzada do D39 (VA-1, DB-3, GD-1, RC-1, RB-1), escrito ANTES do código (regra 5).
#
# [21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit; só dados sintéticos.
#
# O que se confere (PROTOCOLO_D39_GRADE_PROPRIA.md):
#   - §3 passo 6 (l.117-121): deixa uma estação de fora, e também blocos de 1°; a rede guardada nunca entra (só as
#     estações que dobras() põe em 'grupo' entram, como treino ou como alvo);
#   - DB-3 (l.608): as dobras são os grupos de dobras()['grupo']; VA-1 (l.605): na de fora, cada grupo sai uma vez e é
#     previsto pelas outras; com mais de um candidato de parâmetro, uma validação de dentro, só com as estações das
#     outras dobras e também por grupos (os mesmos, menos o de fora), escolhe o candidato; o concorrente, com o candidato
#     da dobra, prevê o grupo de fora; o valor da grade é o que a mesma escolha dá com todas as estações da grade;
#   - RC-1 (l.606) e RB-1 (l.607): entre candidatos, ganha o de menor mediana dos RMSE das estações na validação de
#     dentro, sem significância; empate pela ordem da lista;
#   - GD-1 (l.610): ao prever uma estação, saem do treino as estações do mesmo sítio, na de fora, na de dentro e em
#     "uma estação de fora";
#   - erro = estimado − medido (como a PC-1 (L, (af)), l.590); saída no formato que decidir() lê
#     (teste_limites_d39.py l.63-64);
#   - a entrada não muda.
# Contrato (leitura declarada, ⚠): validacao_cruzada(diario, cadastro, dobras, variavel, nome, metodo, candidatos,
#   regras, modo, prever): diario [{'estação','variável','data','valor'}]; cadastro [{'estação','latitude',
#   'longitude','altitude','região'}]; dobras = saída de limites_d39.dobras(); candidatos = lista de 'parametros' (um
#   só: sem validação de dentro); modo 'blocos' ou 'uma estação'; prever(valores, pontos, metodo, parametros, regras)
#   no formato de limites_d39.interpolar (None = interpolar). Saída {'erros': [...] em ordem de (estação, data),
#   'escolhas': [{'dobra', 'candidato'}], 'candidato_da_grade'} (candidato = posição na lista).
#   ⚠ "uma estação de fora" com mais de um candidato: o protocolo só fixa a escolha de dentro para os blocos (VA-1);
#   aqui é ValueError (depende de escolha do responsável). [Superado pela nota datada abaixo; sem apagar texto.]
#
# [21/12/2026, nota datada] Pela escolha (E) do responsável (registro/SAB_V2_DECISOES.md, entrada de 21/12, item (E);
# commit e6d085a) e pelo "pode" de 21/12/2026 21:26:23 UTC ("Ajustar o cv", em resposta ao bloco: "(1) sem commit,
# com teste antes: ajustar o pesquisa/sab_v2/cv_d39.py para a escolha (E) de 21/12 (uma estação de fora é prevista com
# o candidato da validação de dentro da dobra de blocos que a contém) [...]"), escrito ANTES do código: em "uma estação
# de fora" com mais de um candidato, cada estação é prevista (pelas outras da grade, sem o próprio sítio) com o
# candidato que a validação de dentro escolheu na dobra de fora de blocos que contém a estação, como no modo 'blocos'
# (escolhas e candidato_da_grade iguais aos do modo 'blocos'); a estação nunca entra na escolha do candidato com que é
# prevista. O CV10 (que esperava ValueError) passa a conferir isso (CV10 e CV11, contas à mão abaixo).
import copy
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

P = 'precipitação'
D1, D2 = date(2001, 1, 1), date(2001, 1, 2)
REGRAS = {'dobras': {'número_de_grupos': 10}}
TOL = 1e-9

CAD = [{'estação': f'S{i}', 'latitude': -10.0 - i, 'longitude': -50.0, 'altitude': 100.0 * i, 'região': 'Sudeste'}
       for i in range(1, 8)]
GRUPO = {'S1': 0, 'S2': 0, 'S3': 1, 'S4': 1, 'S5': 2, 'S6': 2}          # S7 fora de 'grupo' (rede guardada)
VAL = {'S1': 1.0, 'S2': 3.0, 'S3': 5.0, 'S4': 7.0, 'S5': 9.0, 'S6': 11.0, 'S7': 1000.0}


def diario(vals, dia=D1):
    return [{'estação': s, 'variável': P, 'data': dia, 'valor': v} for s, v in vals.items()]


CHAMADAS = []


def media(valores, pontos, metodo, parametros, regras):
    """Previsor de teste: média dos valores do treino + parametros['soma']; registra o treino."""
    vs = [v['valor'] for v in valores if v['valor'] is not None]
    CHAMADAS.append((tuple(sorted(v['estação'] for v in valores)), tuple(p['ponto'] for p in pontos)))
    return [{'ponto': p['ponto'], 'valor': (sum(vs) / len(vs) + parametros.get('soma', 0.0)) if vs else None}
            for p in pontos]


def nada(valores, pontos, metodo, parametros, regras):
    return [{'ponto': p['ponto'], 'valor': None} for p in pontos]


def e(st, dia, erro):
    c = next(x for x in CAD if x['estação'] == st)
    return {'variável': P, 'método': 'ref', 'estação': st, 'latitude': c['latitude'], 'longitude': c['longitude'],
            'região': c['região'], 'data': dia, 'erro': erro}


def confere(esp_erros, esp_escolhas=None, esp_grade=0, sem_no_treino=()):
    def f(s):
        probs = []
        er = list(s['erros'])
        if len(er) != len(esp_erros):
            return [f'{len(er)} erros; esperados {len(esp_erros)}: saiu {er}']
        for a, b in zip(er, esp_erros):
            for k in ('variável', 'método', 'estação', 'latitude', 'longitude', 'região', 'data'):
                if a.get(k) != b[k]:
                    probs.append(f'{b["estação"]} {b["data"]}: {k} saiu {a.get(k)!r}, esperado {b[k]!r}')
            if a.get('erro') is None or abs(a['erro'] - b['erro']) > TOL:
                probs.append(f'{b["estação"]} {b["data"]}: erro saiu {a.get("erro")!r}, esperado {b["erro"]!r}')
        if esp_escolhas is not None and list(s['escolhas']) != esp_escolhas:
            probs.append(f'escolhas: saiu {s["escolhas"]}, esperado {esp_escolhas}')
        if s.get('candidato_da_grade') != esp_grade:
            probs.append(f'candidato_da_grade: saiu {s.get("candidato_da_grade")!r}, esperado {esp_grade!r}')
        for treino, _p in CHAMADAS:
            for x in sem_no_treino:
                if x in treino:
                    probs.append(f'{x} apareceu num treino: {treino}')
        return probs
    return f


CASOS = []


def caso(ident, pontos, args, confere_fn, levanta=None):
    CASOS.append({'id': ident, 'pontos': pontos, 'args': args, 'confere': confere_fn, 'levanta': levanta})


def args(di, grupo=GRUPO, sitios=(), candidatos=({},), modo='blocos', prever=media, regras=REGRAS):
    return [di, CAD, {'grupo': dict(grupo), 'sítios': [list(x) for x in sitios]}, P, 'ref', 'IDW',
            [dict(c, **{'variável': P}) for c in candidatos], regras, modo, prever]


# CV1: blocos, referência (um candidato). Dobra 0: treino S3..S6 (média 8) → S1 +7, S2 +5; dobra 1: treino S1, S2,
# S5, S6 (média 6) → S3 +1, S4 −1; dobra 2: treino S1..S4 (média 4) → S5 −5, S6 −7. S7 (fora de 'grupo') nunca entra.
caso('CV1', '§3 passo 6, DB-3, VA-1: blocos, cada grupo previsto pelos outros; rede guardada (S7) fora',
     args(diario(VAL)),
     confere([e('S1', D1, 7.0), e('S2', D1, 5.0), e('S3', D1, 1.0), e('S4', D1, -1.0), e('S5', D1, -5.0),
              e('S6', D1, -7.0)], [], 0, sem_no_treino=('S7',)))

# CV2: GD-1: sítio {S1, S3}. S1: treino S4, S5, S6 (média 9) → +8; S2: S3..S6 → +5; S3: treino S2, S5, S6 (23/3) →
# 23/3 − 5 = 8/3; S4: S1, S2, S5, S6 (6) → −1; S5 e S6 como no CV1.
caso('CV2', 'GD-1: estações do mesmo sítio saem do treino', args(diario(VAL), sitios=[['S1', 'S3']]),
     confere([e('S1', D1, 8.0), e('S2', D1, 5.0), e('S3', D1, 8.0 / 3.0), e('S4', D1, -1.0), e('S5', D1, -5.0),
              e('S6', D1, -7.0)], [], 0))

# CV3: dois dias; no D2, S2 sem dado (None) e S6 ausente: S2 não é alvo nem treino no D2.
d2 = {'S1': 2.0, 'S2': None, 'S3': 4.0, 'S4': 6.0, 'S5': 8.0}
# D2: dobra 0: treino S3, S4, S5 (6) → S1 +4; dobra 1: treino S1, S5 (5) → S3 +1, S4 −1; dobra 2: treino S1, S3, S4
# (4) → S5 −4.
caso('CV3', 'dia a dia: alvo e treino só com valor no dia (None e ausência não entram)',
     args(diario(VAL) + diario(d2, D2)),
     confere([e('S1', D1, 7.0), e('S1', D2, 4.0), e('S2', D1, 5.0), e('S3', D1, 1.0), e('S3', D2, 1.0),
              e('S4', D1, -1.0), e('S4', D2, -1.0), e('S5', D1, -5.0), e('S5', D2, -4.0), e('S6', D1, -7.0)], [], 0))

# CV4: uma estação de fora (D39 l.118), referência: cada estação pelas outras 5 da grade.
caso('CV4', '§3 passo 6: uma estação de fora (S7 fora)', args(diario(VAL), modo='uma estação'),
     confere([e('S1', D1, 6.0), e('S2', D1, 3.6), e('S3', D1, 1.2), e('S4', D1, -1.2), e('S5', D1, -3.6),
              e('S6', D1, -6.0)], [], 0, sem_no_treino=('S7',)))

# CV5: GD-1 em "uma estação de fora": sítio {S1, S2}: S1 pelas S3..S6 (8) → +7; S2 → +5; os outros pelas outras 5
# menos nada (o sítio só tira do treino da própria estação).
caso('CV5', 'GD-1 em "uma estação de fora"', args(diario(VAL), sitios=[['S1', 'S2']], modo='uma estação'),
     confere([e('S1', D1, 7.0), e('S2', D1, 5.0), e('S3', D1, 1.2), e('S4', D1, -1.2), e('S5', D1, -3.6),
              e('S6', D1, -6.0)], [], 0))

# CV6: VA-1 + RC-1 + RB-1: todas as estações com 10,0; candidatos soma 5, 0 e −1: na de dentro, o RMSE de cada
# estação é |soma|; ganha soma 0 (posição 1) em toda dobra e na grade; erros de fora = 0.
plano = {s: 10.0 for s in GRUPO}
caso('CV6', 'VA-1, RC-1, RB-1: candidato de menor mediana dos RMSE na de dentro, por dobra e na grade',
     args(diario(plano), candidatos=({'soma': 5.0}, {'soma': 0.0}, {'soma': -1.0})),
     confere([e(s, D1, 0.0) for s in sorted(GRUPO)],
             [{'dobra': 0, 'candidato': 1}, {'dobra': 1, 'candidato': 1}, {'dobra': 2, 'candidato': 1}], 1))

# CV7: empate (soma +1 e −1 dão RMSE 1): fica o primeiro da lista (RB-1); erros de fora = +1.
caso('CV7', 'RB-1: empate pela ordem da lista', args(diario(plano), candidatos=({'soma': 1.0}, {'soma': -1.0})),
     confere([e(s, D1, 1.0) for s in sorted(GRUPO)],
             [{'dobra': 0, 'candidato': 0}, {'dobra': 1, 'candidato': 0}, {'dobra': 2, 'candidato': 0}], 0))

# CV8: a de dentro não usa o grupo de fora: com a dobra 0 de fora, os treinos da de dentro não têm S1 nem S2.
# Valores do CV1; candidatos soma 0 e soma −2. Dobra 0, de dentro: h=1, treino S5, S6 (10): erro de S3 = 5 + s, S4 =
# 3 + s; h=2, treino S3, S4 (6): S5 = −3 + s, S6 = −5 + s. s=0: RMSE {5, 3, 3, 5}, mediana 4; s=−2: {3, 1, 5, 7},
# mediana 4: empate → posição 0. Dobra 1, de dentro: h=0, treino S5, S6 (10): S1 9 + s, S2 7 + s; h=2, treino S1, S2
# (2): S5 −7 + s, S6 −9 + s. s=0: {9, 7, 7, 9} → 8; s=−2: {7, 5, 9, 11} → 8: empate → 0. Dobra 2, de dentro: h=0,
# treino S3, S4 (6): S1 5 + s, S2 3 + s; h=1, treino S1, S2 (2): S3 −3 + s, S4 −5 + s. s=0: {5, 3, 3, 5} → 4; s=−2:
# {3, 1, 5, 7} → 4: empate → 0. Grade (4 grupos? não: 3), h=0: treino S3..S6 (8): S1 7 + s, S2 5 + s; h=1: treino S1,
# S2, S5, S6 (6): S3 1 + s, S4 −1 + s; h=2: treino S1..S4 (4): S5 −5 + s, S6 −7 + s. s=0: {7, 5, 1, 1, 5, 7} → 5;
# s=−2: {5, 3, 1, 3, 7, 9} → 4 → posição 1. Erros de fora como no CV1 (candidato 0 em todas as dobras).
caso('CV8', 'VA-1: a de dentro não usa o grupo de fora; a da grade usa todos',
     args(diario(VAL), candidatos=({'soma': 0.0}, {'soma': -2.0})),
     confere([e('S1', D1, 7.0), e('S2', D1, 5.0), e('S3', D1, 1.0), e('S4', D1, -1.0), e('S5', D1, -5.0),
              e('S6', D1, -7.0)],
             [{'dobra': 0, 'candidato': 0}, {'dobra': 1, 'candidato': 0}, {'dobra': 2, 'candidato': 0}], 1))

# CV9: previsão None (sem vizinha, MN-1) → sem linha de erro.
caso('CV9', 'previsão None não vira erro', args(diario(VAL), prever=nada), confere([], [], 0))

# CV10: [21/12/2026, escolha (E)] "uma estação de fora" com os candidatos do CV8 (soma 0 e −2): as dobras escolhem o
# candidato 0 (contas do CV8) e a grade o 1; cada estação é prevista com o candidato da sua dobra (0), e não com o da
# grade: erros como no CV4; escolhas e candidato_da_grade como no CV8.
caso('CV10', '"uma estação de fora" com candidatos: cada estação com o candidato da sua dobra de blocos (escolha (E))',
     args(diario(VAL), candidatos=({'soma': 0.0}, {'soma': -2.0}), modo='uma estação'),
     confere([e('S1', D1, 6.0), e('S2', D1, 3.6), e('S3', D1, 1.2), e('S4', D1, -1.2), e('S5', D1, -3.6),
              e('S6', D1, -6.0)],
             [{'dobra': 0, 'candidato': 0}, {'dobra': 1, 'candidato': 0}, {'dobra': 2, 'candidato': 0}], 1,
             sem_no_treino=('S7',)))

# CV11: [21/12/2026, escolha (E)] dobras com candidatos diferentes. Valores S1 = S2 = 0 (grupo 0), S3 = S4 = 10
# (grupo 1), S5 = 10 e S6 = 30 (grupo 2); candidatos soma 0 e soma −5.
# Dobra 0 de fora, de dentro (grupos 1 e 2): h=1, treino S5, S6 (20): S3, S4 = 10 + s; h=2, treino S3, S4 (10): S5 =
# s, S6 = −20 + s. s=0: {10, 10, 0, 20} → mediana 10; s=−5: {5, 5, 5, 25} → 5: candidato 1.
# Dobra 1 de fora (grupos 0 e 2): h=0, treino S5, S6 (20): S1, S2 = 20 + s; h=2, treino S1, S2 (0): S5 = −10 + s, S6 =
# −30 + s. s=0: {20, 20, 10, 30} → 20; s=−5: {15, 15, 15, 35} → 15: candidato 1.
# Dobra 2 de fora (grupos 0 e 1): h=0, treino S3, S4 (10): S1, S2 = 10 + s; h=1, treino S1, S2 (0): S3, S4 = −10 + s.
# s=0: {10, 10, 10, 10} → 10; s=−5: {5, 5, 15, 15} → 10: empate, candidato 0 (RB-1).
# Grade (grupos 0, 1, 2): h=0, treino S3..S6 (15): S1, S2 = 15 + s; h=1, treino S1, S2, S5, S6 (10): S3, S4 = s;
# h=2, treino S1..S4 (5): S5 = −5 + s, S6 = −25 + s. s=0: {15, 15, 0, 0, 5, 25} → 10; s=−5: {10, 10, 5, 5, 10, 30}
# → 10: empate, candidato 0.
# Uma estação de fora, cada uma pelas outras 5 com o candidato da sua dobra: S1 e S2 (dobra 0, s = −5): média 12 →
# 7 − 0 = 7; S3 e S4 (dobra 1, s = −5): média 10 → 5 − 10 = −5; S5 (dobra 2, s = 0): média 10 → 10 − 10 = 0; S6
# (dobra 2, s = 0): média 6 → 6 − 30 = −24.
VAL11 = {'S1': 0.0, 'S2': 0.0, 'S3': 10.0, 'S4': 10.0, 'S5': 10.0, 'S6': 30.0, 'S7': 1000.0}
caso('CV11', '"uma estação de fora": dobras com candidatos diferentes; cada estação com o da sua dobra (escolha (E))',
     args(diario(VAL11), candidatos=({'soma': 0.0}, {'soma': -5.0}), modo='uma estação'),
     confere([e('S1', D1, 7.0), e('S2', D1, 7.0), e('S3', D1, -5.0), e('S4', D1, -5.0), e('S5', D1, 0.0),
              e('S6', D1, -24.0)],
             [{'dobra': 0, 'candidato': 1}, {'dobra': 1, 'candidato': 1}, {'dobra': 2, 'candidato': 0}], 0,
             sem_no_treino=('S7',)))

def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        import cv_d39                              # noqa: E402
    except (Exception, SystemExit) as ex:
        print(f'FALHOU  import cv_d39: {type(ex).__name__}: {ex}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético do laço da validação cruzada do D39: {len(CASOS)} casos\n')
    for c in CASOS:
        a = copy.deepcopy(c['args'][:-1]) + [c['args'][-1]]
        rot = f'[{c["id"]}] validacao_cruzada(): {c["pontos"]}'
        CHAMADAS.clear()
        try:
            saida = cv_d39.validacao_cruzada(*a)
        except NotImplementedError as ex:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        NotImplementedError ({ex}): função vazia')
            continue
        except (Exception, SystemExit) as ex:
            if c['levanta'] is not None and isinstance(ex, c['levanta']):
                passou += 1
                print(f'PASSOU  {rot}')
                continue
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        levantou {type(ex).__name__}: {ex}')
            continue
        try:
            probs = c['confere'](saida)
        except (Exception, SystemExit) as ex:
            probs = [f'saída fora do formato: {type(ex).__name__}: {ex}']
        if a[:-1] != c['args'][:-1]:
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
