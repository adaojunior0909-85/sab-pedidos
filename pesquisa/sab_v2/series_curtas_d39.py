"""Erros das séries curtas (CT-1), só como leitura (D39).

[23/12/2026] Item (6) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Erros das séries curtas, só como leitura."
Escrito depois do teste pesquisa/sab_v2/teste_series_curtas_d39.py (rodado antes contra o módulo vazio).

Regra (PROTOCOLO_D39_GRADE_PROPRIA.md, nota da CT-1): série curta é a estação × variável, fora da rede guardada, com dias aprovados
no controle de qualidade, mas sem nenhum ano civil com pelo menos 80% dos dias. Não entra na grade; depois da escolha do método, a
grade final prevê o valor no ponto dela (ponto_d39), e as métricas do §3, passo 6, saem por variável, região e período, com todos
os dias juntos e o número de estações e de dias. Não pesam em nenhuma decisão.

A lista das curtas vem do encadeamento_volume_d39 (out['séries_curtas']), depois das ilhas, das gêmeas da guardada e do teste das
camadas: a fonte que o teste das camadas não aprovou não está nela.
Leitura declarada (⚠): 'estações' e 'dias' são os previstos; o dia aprovado que a grade não prevê sai em 'dias_sem_previsão', e o dia
desde 1981 em que valeu o método sem satélite, em 'dias_sem_satélite' (PS-1).
"""
from datetime import date

import numpy as np

import individual_d39 as ID
import metricas_autor_d39 as MA
import pixel_d39 as PX
import ponto_d39 as PO

PERIODOS = (('1961–1990', date(1961, 1, 1), date(1990, 12, 31)), ('1991–2025', date(1991, 1, 1), date(2025, 12, 31)))   # PER-A
COLUNAS = ('variável', 'região', 'período', 'estações', 'dias', 'dias_sem_previsão', 'dias_sem_satélite') + MA.NOMES + ('aviso',)


def tabela(curtas, erros, cadastro, variavel, sem_satelite=None):
    """Uma linha (COLUNAS) por região e período com algum dia aprovado de série curta. `sem_satelite` {estação: dias} em que valeu o
    método sem satélite desde 1981 (ponto_d39)."""
    regiao = {c['estação']: c.get('região') for c in cadastro}
    grupos = {}
    for (_r, st, var), s in curtas.items():
        if var != variavel:
            continue
        ha = ~np.isnan(s.valor)
        dias, medido = s.dia[ha].astype(np.int64), s.valor[ha]
        d, e = erros.get(st, (np.zeros(0, np.int64), np.zeros(0)))
        _x, i, j = np.intersect1d(dias, np.asarray(d, np.int64), assume_unique=True, return_indices=True)
        for nome, a, b in PERIODOS:
            no = (dias >= a.toordinal()) & (dias <= b.toordinal())
            if not no.any():
                continue
            g = grupos.setdefault((regiao[st], nome), {'o': [], 's': [], 'n': 0, 'sem': 0, 'ps1': 0})
            vale = no[i]
            g['o'].append(medido[i[vale]])
            g['s'].append(medido[i[vale]] + e[j[vale]])
            g['n'] += bool(vale.any())
            g['sem'] += int(no.sum() - vale.sum())
            g['ps1'] += int(np.isin((sem_satelite or {}).get(st, ()), dias[no]).sum())
    out = []
    for (reg, per), g in sorted(grupos.items(), key=lambda x: (str(x[0][0]), x[0][1])):
        o, s = np.concatenate(g['o']), np.concatenate(g['s'])
        out.append({'variável': variavel, 'região': reg, 'período': per, 'estações': g['n'], 'dias': len(o),
                    'dias_sem_previsão': g['sem'], 'dias_sem_satélite': g['ps1'], **MA.metricas(o, s, variavel), 'aviso': MA.AVISO_CSIL})
    return out


def calcular(fase, escolhidos, variavel, regras, covariaveis=None, processos=1, trocas=()):
    """A tabela de uma variável, com a saída do encadeamento até as dobras e o método que vai para a grade. `trocas`: as do tratamento individual
    (individual_d39.trocas): a estação em pixel trocado é prevista pelo método dele, naquele período, como na rede guardada (CT-1)."""
    r = PO.prever(fase['séries_da_grade'], fase['séries_curtas'], fase['cadastro'], escolhidos, variavel, regras, covariaveis,
                  processos)
    erros, sem = r['erros'], dict(r['dias_sem_satélite'])
    pixel = {c['estação']: PX.pixel(c['latitude'], c['longitude'], regras) for c in fase['cadastro']} if trocas else {}
    delas = {k: s for k, s in fase['séries_curtas'].items() if k[2] == variavel}
    for t in trocas:
        if t['variável'] != variavel:
            continue
        alvos = {k: s for k, s in delas.items() if pixel[k[1]] is not None and t['máscara'][pixel[k[1]][1], pixel[k[1]][0]]}
        if not alvos:
            continue
        novo = PO.prever(fase['séries_da_grade'], alvos, fase['cadastro'], {'sem_satélite': t, 'satélite': None}, variavel, regras, covariaveis, processos)['erros']
        sts, (a, b) = {k[1] for k in alvos}, t['anos']
        erros = ID.trocar(erros, {t['nome']: novo}, {'': dict.fromkeys(sts, t['nome'])}, None, (('', a, b),))
        for st in sts & set(sem):                                                                 # o satélite não vale mais ali
            d = np.asarray(sem[st])
            sem[st] = d[(d < date(a, 1, 1).toordinal()) | (d > date(b, 12, 31).toordinal())]
    return tabela(fase['séries_curtas'], erros, fase['cadastro'], variavel, sem)
