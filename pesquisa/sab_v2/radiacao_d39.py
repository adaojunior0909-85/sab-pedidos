"""Radiação solar das convencionais no D39: a conferência do dia da insolação (AN-6) e a ligação dos passos da OQ-1.

[23/12/2026] Item (5) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Radiação solar: conferência do dia da
insolação (AN-6) e as ligações já escritas." Escrito depois do teste pesquisa/sab_v2/teste_radiacao_d39.py (rodado antes contra o
módulo vazio).

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md; nenhuma nova):
  - OQ-1: (1) o controle de qualidade roda antes, sem a estimada; (2) calibração com os dias aprovados dos piranômetros e da
    insolação (BI-1); (3) a estimada, pela AN-1 e AN-8; (4) os testes da Emenda 3 na estimada (qc_rs_estimada_d39). O tamanho
    mínimo do item 10 é contado depois, no encadeamento;
  - BI-1: "Se a conferência do dia da insolação (AN-6) mostrar que ela não é da data nominal, a rodada para e me mostra."

A conferência do dia. A insolação lançada na data D só é da data nominal se ela acompanhar a radiação solar do piranômetro
ao lado no próprio dia D. Em cada par da AN-4 (a ≤ 1 km, ≥ 365 dias em comum, sem a guardada), é calculado o r de Pearson entre n/N
da data D (as variáveis do ajuste da AN-6) e Rs/Ra da data D − 1, D e D + 1.

Leituras declaradas (⚠; o protocolo manda conferir e parar, mas não diz como conferir; o responsável revê):
  ⚠ é data nominal quando o r do próprio dia é o maior dos três em TODOS os pares e com os dias de todos juntos; um par só com
    outro dia melhor já para a rodada e mostra a tabela. Não há margem nem número novo;
  ⚠ os três r usam os mesmos dias: os que têm a insolação de D e a radiação solar de D − 1, D e D + 1;
  ⚠ sem nenhum par da AN-4 não há como conferir: a rodada também para;
  ⚠ par com r indefinido (sem variação) não mostra a data nominal: para também;
  ⚠ convencional que já tenha radiação solar medida é erro (o leitor do BDMEP não lê essa variável), e não uma parada;
  ⚠ piranômetros como vizinhas da estimada: todas as séries de radiação solar já aprovadas no passo (1); no par da calibração, só
    as automáticas do INMET (angstrom_d39).
⚠ Memória: o qc_rs_estimada_d39 e os pares usam dicionários por dia, e não arranjos; com as cerca de 400 convencionais de 1961 a
2025 a conta não foi medida.
Só numpy e módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import math
from datetime import date

import numpy as np

import angstrom_d39 as AG
import compacto_d39 as K
import grade_d39 as GR
import insolacao_d39 as IN
import qc_rs_estimada_d39 as QR

RS = 'radiação solar'
NOMINAL = 'data nominal'
LAGS = (-1, 0, 1)
COLUNAS = ('convencional', 'automática', 'dias', 'r_-1', 'r_0', 'r_+1', 'melhor')


def _r(x, y):
    if len(x) < 2 or np.ptp(x) == 0 or np.ptp(y) == 0:
        return math.nan
    return float(np.corrcoef(x, y)[0, 1])


def _linha(par, x, ys):
    r = {k: _r(x, y) for k, y in zip(LAGS, ys)}
    melhor = None if any(math.isnan(v) for v in r.values()) else max(LAGS, key=lambda k: (r[k], k != 0))
    return {'convencional': par[0], 'automática': par[1], 'dias': len(x), 'r_-1': r[-1], 'r_0': r[0], 'r_+1': r[1],
            'melhor': melhor}


def confere_dia(insolacao, rs_piranometro, cadastro, regras):
    """{'dia': 'data nominal' ou o motivo, 'tabela': [uma linha por par, e a de 'todos' juntos]}; 'melhor' é o deslocamento da
    radiação solar (−1, 0 ou +1 dia) que mais acompanha a insolação."""
    lat = {f"{c['rede']}|{c['estação']}": c.get('latitude') for c in cadastro}
    rs = {f'{r}|{e}': s for (r, e), s in rs_piranometro.items()}
    por_par = {}
    for x in AG.pares(insolacao, rs_piranometro, cadastro, regras):
        por_par.setdefault((x['convencional'], x['automática']), []).append((x['data'].toordinal(),
                                                                            x['insolação_h'] / x['N_h']))
    tabela, todos = [], ([], [[] for _ in LAGS])
    for par, linhas in sorted(por_par.items()):
        if len(linhas) < regras['angstrom']['dias_em_comum_mínimos']:                                       # AN-4
            continue
        s = rs[par[1]]
        ha = ~np.isnan(np.asarray(s.valor, float))
        dia = np.asarray(s.dia, np.int64)[ha]
        j = (dia - date(1970, 1, 1).toordinal()).astype('datetime64[D]')
        j = (j - j.astype('datetime64[Y]').astype('datetime64[D]')).astype(int) + 1
        ra = {d: float(GR.ra(float(lat[par[0]]), int(d))) for d in np.unique(j).tolist()}
        razao = dict(zip(dia.tolist(), (np.asarray(s.valor, float)[ha] / np.array([ra[d] for d in j.tolist()])).tolist()))
        com = [(n, [razao[d + k] for k in LAGS]) for d, n in linhas if all(d + k in razao for k in LAGS)]
        x, ys = np.array([n for n, _y in com]), [np.array([y[i] for _n, y in com]) for i in range(len(LAGS))]
        tabela.append(_linha(par, x, ys))
        todos[0].append(x)
        for a, y in zip(todos[1], ys):
            a.append(y)
    if not tabela:
        return {'dia': 'sem par da AN-4: não há como conferir', 'tabela': []}
    tabela.append(_linha(('todos', 'todos'), np.concatenate(todos[0]), [np.concatenate(y) for y in todos[1]]))
    fora = [f"{x['convencional']} ({'r indefinido' if x['melhor'] is None else 'melhor em %+d dia' % x['melhor']})"
            for x in tabela if x['melhor'] != 0]
    return {'dia': NOMINAL if not fora else f"{len(fora)} de {len(tabela)} linha(s) fora da data nominal: {', '.join(fora)}",
            'tabela': tabela}


def liga(insolacao, series, cadastro, regras):
    """Os passos (2) a (4) da OQ-1. `insolacao` {(rede, estação): Insolacao}, crua; `series` {(rede, estação, variável): Serie} já
    aprovadas no passo (1); os códigos e o cadastro com o nome único. Devolve {'parada', 'dia_da_insolação', 'séries' (a estimada
    aprovada, {(rede, estação, 'radiação solar'): Serie}), 'marcas', 'reprovados' (linhas do REPROVADOS.csv da insolação),
    'células', 'conferência', 'resumo'}."""
    ja = sorted(k[1] for k in series if k[2] == RS and (k[0], k[1]) in insolacao)
    if ja:
        raise ValueError(f'estação com insolação e com radiação solar medida: {", ".join(map(str, ja))}')
    aprovada, linhas, resumo = IN.controla(insolacao, cadastro, regras)
    out = {'parada': None, 'dia_da_insolação': [], 'séries': {}, 'marcas': [], 'reprovados': linhas, 'células': [],
           'conferência': [], 'resumo': resumo}
    if not any((~np.isnan(np.asarray(s.valor, float))).any() for s in aprovada.values()):
        return out
    piranometros = {(k[0], k[1]): s for k, s in series.items() if k[2] == RS}
    dia = confere_dia(aprovada, piranometros, cadastro, regras)
    out['dia_da_insolação'] = dia['tabela']
    if dia['dia'] != NOMINAL:
        out['parada'] = f"conferência do dia da insolação (AN-6): {dia['dia']}; a rodada para (BI-1)"
        return out
    est = AG.calibra_e_estima(aprovada, piranometros, cadastro, regras, dia['dia'])
    qc = QR.controla(est['estimada'], piranometros, cadastro, regras)
    for (rede, st), s in qc['aprovada'].items():
        n = len(s.dia)
        if n:
            nada = np.full(n, K.AUSENTE, np.int16)
            out['séries'][(rede, st, RS)] = K.Serie(np.asarray(s.dia, np.int32), np.asarray(s.valor, float), nada, nada.copy())
    out.update({'marcas': qc['marcas'], 'células': est['células'], 'conferência': est['conferência'],
                'resumo': dict(resumo, **est['resumo'])})
    return out
