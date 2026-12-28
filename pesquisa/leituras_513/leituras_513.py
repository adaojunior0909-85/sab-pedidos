"""As duas leituras do nº 513 (PROTOCOLO_D39, nota datada de 27/12/2026): grade própria × BR-DWGD no pixel de 0,1° de cada local da rede guardada.
Só leitura: não decide nada. Fora de pesquisa/sab_v2, como manda o item 10. As saídas não começam por QUADRO_: só saem cifradas (item 8).

Leitura 1: todas as estações guardadas do quadro, nas oito variáveis. Leitura 2: só a precipitação e só as estações que a marcação dos locais disser
que não têm pluviômetro da lista do autor a até 1 km nem estação do INMET; ao lado, os demais locais e os sem pluviômetro a até 10 km. Sem a
marcação (item 9), a leitura 2 não roda.
⚠ Escolha desta leitura: sai uma linha por estrato também abaixo de 10 pixels, só com o número de pixels; a família de Holm é a dos estratos com 10 ou
mais (Brasil e regiões). O |viés| sai também na unidade da variável, só como leitura. Em cada linha, os pixels pendentes (os que o §5 deixou no
BR-DWGD) são contados; aqui eles entram com a grade própria, como manda o item 2.
⚠ `pixels_pendentes` conta todos os pixels com 365 dias ou mais, e `pixels` só os que têm a métrica: em caso raro, os pendentes passam dos pixels."""
import csv
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sab_v2'))
import camadas_d39 as CAM                                                      # noqa: E402
import quadro_d39 as Q                                                         # noqa: E402

SEMENTE, GRAUS_DO_BLOCO, SORTEIOS, MIN_PIXELS = 20261217, 2, 2000, 10
TODAS, SEM_1KM, DEMAIS, SEM_10KM = ('rede guardada', 'sem pluviômetro da lista a até 1 km e sem INMET', 'demais locais guardados',
                                    'sem pluviômetro da lista a até 10 km e sem INMET')
COLUNAS = ('leitura', 'conjunto', 'variável', 'período', 'tipo_de_estrato', 'estrato', 'métrica', 'unidade', 'pixels', 'pixels_pendentes', 'BR-DWGD', 'grade_própria', 'diferença',
           'ic_inferior', 'ic_superior', 'p', 'p_holm', 'classe_só_leitura')


def no_pixel(das_estacoes, propria, pixel_de):
    """{estação: (dias, medido, grade própria no pixel)}: os mesmos dias da estação, menos os sem valor na grade."""
    out = {}
    for st, (dias, o, _s) in das_estacoes.items():
        p = pixel_de.get(st)
        if p is None or p not in propria:
            continue
        v = np.asarray(propria[p], float)[dias - Q.D0]
        ha = np.isfinite(v)
        if ha.any():
            out[st] = (dias[ha], o[ha], v[ha])
    return out


VIES_NA_UNIDADE = '|viés| na unidade'


def _unidade(curto, metrica):
    if metrica == Q.PRINCIPAL:
        return '%'
    return Q.UNIDADE[curto] if metrica in (Q.GRAUS, 'MAE', 'RMSE') else ''


def _linhas_do(leitura, conjunto, curto, das, br, pixel_de, onde, regras, fontes):
    d = regras['decisão']
    rg = {**regras, 'bloco_graus': GRAUS_DO_BLOCO, 'sorteios': SORTEIOS, 'semente': SEMENTE, 'nível_do_ic': d['nível_do_ic'],
          'soma_no_numerador_e_no_denominador_do_p': d['soma_no_numerador_e_no_denominador_do_p']}
    por_pixel = Q.unidades(das, br, pixel_de)
    met, so_leitura = Q.das_temperaturas(curto)
    if Q.GRAUS not in met:
        so_leitura = tuple(so_leitura) + (Q.GRAUS,)                              # item 6: o valor na unidade ao lado
    out, cache = [], {}
    for per, a, b in Q.PERIODOS:
        valem = {p: x for p, x in ((p, Q.do_periodo(u, a, b)) for p, u in por_pixel.items()) if x is not None and x['dias'] >= Q.MIN_DIAS}
        linhas = {p: {'A': {k: float(v) for k, v in Q.das_somas(x['BR'].sum(axis=0), x['centro']).items()},
                      'A+': {k: float(v) for k, v in Q.das_somas(x['própria'].sum(axis=0), x['centro']).items()}} for p, x in valem.items()}
        estratos = [(t, e) for t, e in CAM._estratos(regras) if t in ('Brasil', 'região')]
        for m in tuple(met) + tuple(so_leitura):
            grupo = []
            for tipo, estrato in estratos:
                quais = sorted(p for p in linhas if tipo == 'Brasil' or onde[p][tipo] == estrato)
                r = CAM._comparar(linhas, onde, quais, m, rg, cache)
                nome = VIES_NA_UNIDADE if m == Q.GRAUS and Q.GRAUS not in met else m
                fonte = fontes.get(curto, {}).get(per, {})
                x = {'leitura': leitura, 'conjunto': conjunto, 'variável': Q.NOME[curto], 'período': per, 'tipo_de_estrato': tipo, 'estrato': estrato,
                     'métrica': nome, 'unidade': _unidade(curto, m), 'pixels': r['n'],                  # os pixels em que a métrica existe
                     'pixels_pendentes': sum(fonte.get(p) == 'BR-DWGD' for p in quais)}
                if r['n'] >= MIN_PIXELS:
                    x.update({'BR-DWGD': r['atual'], 'grade_própria': r['novo'], **{k: r[k] for k in ('diferença', 'ic_inferior', 'ic_superior', 'p')}})
                grupo.append(x)
            com = [x for x in grupo if x.get('p') is not None]
            for x, ph in zip(com, Q._holm([x['p'] for x in com])):
                x['p_holm'] = ph
                x['classe_só_leitura'] = '' if m in so_leitura or x['diferença'] is None else Q.classificar(
                    m, x['BR-DWGD'], x['diferença'], x['ic_inferior'], x['ic_superior'], x['pixels'], 1.0, ph)
            out += grupo
    return out


def rodar(guardada, br, propria, pixel_de, onde, regras, marcacao=None, fontes=None):
    """`guardada`: {curto: {estação: (dias, medido, previsto)}} do quadro (QC, data corrigida, VZ-1); `br` e `propria`: {curto: {pixel: série de D0 a D1}};
    `marcacao`: {'1 km': {estações}, '10 km': {estações}} sem pluviômetro da lista e sem INMET, ou None."""
    out, fontes = [], fontes or {}
    for curto, das in guardada.items():
        if curto in br and curto in propria:
            out += _linhas_do(1, TODAS, curto, no_pixel(das, propria[curto], pixel_de), br[curto], pixel_de, onde, regras, fontes)
    if marcacao is not None and 'pr' in guardada:
        das = no_pixel(guardada['pr'], propria['pr'], pixel_de)
        for conjunto, quais in ((SEM_1KM, marcacao['1 km']), (DEMAIS, set(das) - set(marcacao['1 km'])), (SEM_10KM, marcacao['10 km'])):
            out += _linhas_do(2, conjunto, 'pr', {st: x for st, x in das.items() if st in quais}, br['pr'], pixel_de, onde, regras, fontes)
    return out


def grava(linhas, pasta):
    with open(os.path.join(pasta, 'LEITURAS_513.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas)
