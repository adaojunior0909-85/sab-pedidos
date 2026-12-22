"""Séries diárias do D39 em arranjos numéricos, para as versões de volume da fase 1 (R-1 (a), ROTEIRO_FASE1_D39.md §1 e §6).

[22/12/2026] Item (25) do "pode" do responsável de 22/12/2026 10:13:33 UTC: "Código, com teste antes: as quatro versões de
volume, um commit para cada, a das duplicatas depois do (24)." Aqui só muda a forma de guardar os dados; nenhuma regra,
número, margem ou classe do protocolo está neste arquivo.

O diário em lista (uma linha por estação, variável e dia) custa 315 bytes por linha (medida do roteiro, §2). Aqui cada
série é uma Serie com quatro arranjos do mesmo tamanho, em ordem de data: dia (int32, date.toordinal()), valor (float64, NaN
= sem valor), status (int16) e horas (int16): 16 bytes por linha.

Leituras declaradas (⚠): a mesma (rede, estação, variável, data) em duas linhas é ValueError (o leitura_d39.py nunca devolve
isso); status_ana e horas_com_dado têm de ser inteiros ou ausentes; ausente = None, NaN, '' ou 'nan', como nos módulos do D39;
horas com fração (22,5) são ValueError; a data volta sempre como datetime.date. compactar() ainda recebe a lista inteira do
trecho que se quer guardar: para a fase 1 caber, a leitura tem de entregar por partes (P0 do roteiro), e juntar depois.
Só numpy. Sem Earth Engine, sem rede, sem gravar nada. Nenhuma função muda a entrada.
"""
import math
from collections import namedtuple
from datetime import date, datetime

import numpy as np

Serie = namedtuple('Serie', 'dia valor status horas')
Vento = namedtuple('Vento', 'dia velocidade altura')
AUSENTE = -32768                     # status ou horas ausentes


def _vazio(v):
    return v is None or (isinstance(v, float) and math.isnan(v)) or (isinstance(v, str) and v.strip().lower() in ('', 'nan'))


def _ordinal(d):
    if isinstance(d, datetime):
        d = d.date()
    return (d if isinstance(d, date) else date.fromisoformat(str(d)[:10])).toordinal()


def _inteiro(v, nome):
    if _vazio(v):
        return AUSENTE
    if float(v) != int(v) or not AUSENTE < int(v) < 32768:
        raise ValueError(f'{nome} não é inteiro pequeno: {v!r}')
    return int(v)


def _arranjos(brutos, tipos, onde):
    """Listas de tuplas (dia, ...) → arranjos em ordem de dia; dia repetido é ValueError."""
    cols = [np.array(c, t) for c, t in zip(zip(*brutos), tipos)]
    if len(cols[0]) > 1 and not (np.diff(cols[0]) > 0).all():
        o = np.argsort(cols[0], kind='stable')
        cols = [c[o] for c in cols]
        if not (np.diff(cols[0]) > 0).all():
            i = int(np.flatnonzero(np.diff(cols[0]) == 0)[0])
            raise ValueError(f'data repetida em {onde}: {date.fromordinal(int(cols[0][i]))}')
    return cols


def compactar(diario):
    """Diário em lista (linhas do leitura_d39.py) → {(rede, estação, variável): Serie}."""
    brutos = {}
    for l in (diario.to_dict('records') if hasattr(diario, 'to_dict') else diario):
        v = l['valor']
        brutos.setdefault((str(l['rede']), str(l['estação']), str(l['variável'])), []).append(
            (_ordinal(l['data']), math.nan if _vazio(v) else float(v), _inteiro(l.get('status_ana'), 'status_ana'),
             _inteiro(l.get('horas_com_dado'), 'horas_com_dado')))
    return {k: Serie(*_arranjos(b, (np.int32, np.float64, np.int16, np.int16), ':'.join(k))) for k, b in brutos.items()}


def compactar_vento(vento_medido):
    """vento_medido (VM-1) → {(rede, estação): Vento}."""
    brutos = {}
    for l in (vento_medido.to_dict('records') if hasattr(vento_medido, 'to_dict') else vento_medido):
        v, z = l.get('velocidade_medida'), l.get('altura_m')
        brutos.setdefault((str(l['rede']), str(l['estação'])), []).append(
            (_ordinal(l['data']), math.nan if _vazio(v) else float(v), math.nan if _vazio(z) else float(z)))
    return {k: Vento(*_arranjos(b, (np.int32, np.float64, np.float64), ':'.join(k))) for k, b in brutos.items()}


def linhas_da_serie(chave, s):
    """Uma Serie de volta em linhas, no formato do diário."""
    rede, est, var = chave
    return [{'estação': est, 'rede': rede, 'data': date.fromordinal(d), 'variável': var, 'valor': None if v != v else v,
             'status_ana': None if st == AUSENTE else st, 'horas_com_dado': None if h == AUSENTE else h}
            for d, v, st, h in zip(s.dia.tolist(), s.valor.tolist(), s.status.tolist(), s.horas.tolist())]


def linhas_do_vento(chave, s):
    rede, est = chave
    return [{'estação': est, 'rede': rede, 'data': date.fromordinal(d), 'velocidade_medida': None if v != v else v,
             'altura_m': None if z != z else z}
            for d, v, z in zip(s.dia.tolist(), s.velocidade.tolist(), s.altura.tolist())]
