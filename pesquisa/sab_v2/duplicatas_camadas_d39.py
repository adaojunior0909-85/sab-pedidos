"""DC-1 (decisão do responsável de 23/12/2026, item (1) da fila de código): só no teste das camadas B e C do D39, quando uma
estação da camada A e outra da camada B ou C forem duplicatas, fica a da camada A, mesmo com menos dias; o número de casos sai
no quadro. Fora desse teste a DF-1 e as outras regras da fonte original ficam como estão. Os pares e a decisão de duplicata são os
da etapa das duplicatas (duplicatas_d39.py, sem mudança): aqui só muda quem fica. Só a biblioteca padrão do Python.
"""
from datetime import date

import duplicatas_d39 as REF

TEXTO = 'DC-1: no teste das camadas B e C, fica a série da camada A'


def preferir_camada_a(dup, series, camada):
    """dup: a saída de duplicatas(); series: {(rede, estação, variável): série com .dia (ordinais)}, antes da retirada;
    camada: {(rede, estação): 'A', 'B' ou 'C'}. Devolve outra saída, com 'entre_camadas': pares A × (B ou C) duplicados,
    quantos a DC-1 mudou e a lista deles. A entrada não muda."""
    pareamento = [dict(p) for p in dup['pareamento']]
    contagens = [dict(c) for c in dup['contagens']]
    casos = []
    for p in pareamento:
        if p['decisao'] not in REF.DUPLICATAS:
            continue
        a, b = (p['fonte_a'], p['codigo_a']), (p['fonte_b'], p['codigo_b'])
        ca, cb = camada.get((a[0], str(a[1]))), camada.get((b[0], str(b[1])))
        if ca == 'A' and cb in ('B', 'C'):
            fica, sai = a, b
        elif cb == 'A' and ca in ('B', 'C'):
            fica, sai = b, a
        else:
            continue
        var = p['variavel']
        antes = p['fonte_original']
        mudou = antes != REF._rot(fica)
        casos.append({'variável': var, 'fica': REF._rot(fica), 'sai': REF._rot(sai), 'antes': antes, 'mudou': mudou})
        if not mudou:
            continue
        if antes == REF.A_DECIDIR:
            for c in contagens:
                if c['variável'] == var and c['rede'] in (a[0], b[0]):
                    c['pares_A_DECIDIR'] -= 1
        p.update({'fonte_original': REF._rot(fica), 'regra_original': TEXTO,
                  'reprovada_por_este_par': REF._rot(sai) if (sai[0], sai[1], var) in series else ''})

    retiradas, vistas = [], set()                       # as mesmas colunas da SR-1, na ordem dos pares
    for p in pareamento:
        if not p['reprovada_por_este_par']:
            continue
        for e in ((p['fonte_a'], p['codigo_a']), (p['fonte_b'], p['codigo_b'])):
            k = (e[0], e[1], p['variavel'])
            if REF._rot(e) == p['reprovada_por_este_par'] and k not in vistas:
                vistas.add(k)
                dias = series[k].dia
                retiradas.append({'estação': e[1], 'rede': e[0], 'variável': k[2],
                                  'data_inicial': date.fromordinal(int(min(dias))),
                                  'data_final': date.fromordinal(int(max(dias))), 'teste': 'duplicatas',
                                  'ação': 'reprovado', 'código': 'duplicata', 'marcado_por': p['fonte_original']})
    return {'séries_retiradas': retiradas, 'pareamento': pareamento, 'contagens': contagens,
            'entre_camadas': {'pares': len(casos), 'mudados': sum(c['mudou'] for c in casos), 'casos': casos}}
