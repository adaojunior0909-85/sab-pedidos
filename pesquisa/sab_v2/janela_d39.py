"""Janela do dia e mínimo de horas do D39 (escolha 1 e MH-1): das séries horárias ao valor diário.

[21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit. Escrito depois do teste
pesquisa/sab_v2/teste_janela_d39.py (13 casos, rodado antes contra a função vazia).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda 3, item 1, l.385-399):
  - escolha 1 (l.387-389): precipitação de 10 UTC de D−1 a 10 UTC de D; variáveis do ar de 0 a 24 UTC;
  - radiação solar: soma de 0–24 UTC (AN-6, Emenda dos limites, item 1);
  - MH-1 (l.397-399): o dia só tem valor com ≥ 22 horas com dado na janela da variável; soma (precipitação, radiação
    solar), máxima das máximas (temperatura máxima do ar), mínima das mínimas (temperatura mínima do ar), média (demais);
    com menos, o dia fica sem dado (RASCUNHO_EMENDA3_D39.md l.460).
Cada janela, o mínimo de horas e a agregação de cada variável vêm do `regras` (IT-1, l.547-550); nada embutido.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ 'início' de cada hora = começo do intervalo de 1 hora que o valor cobre; a hora entra no dia D quando o intervalo
    inteiro cabe em [00 UTC de D + início da janela, 00 UTC de D + fim da janela). Qual rótulo cada fonte usa (começo
    ou fim do intervalo) não está no protocolo nem conferido; a conversão fica fora desta função (ficha da fonte, §2b.4).
  ⚠ "sem dado": valor None ou NaN conta como hora sem dado; o dia sem dado não sai na tabela (ausência, como no QC).
  ⚠ hora fora da hora cheia, janela que não é de horas inteiras ou hora repetida (mesma estação, variável e início):
    ValueError (entrada fora do contrato), sem escolher qual das repetidas fica.
  ⚠ variável sem janela ou sem agregação no `regras`: KeyError (nada embutido).
Só a biblioteca padrão. Sem Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.
"""
import math
from datetime import datetime, timedelta


def _sem_dado(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def diario_de_horarias(horarias, regras):
    """horarias: [{'estação', 'variável', 'início' (datetime UTC), 'valor'}] → [{'estação', 'variável', 'data',
    'valor', 'horas'}], só os dias com valor, em ordem de (estação, variável, data)."""
    janelas = regras['janela_do_dia']
    minimo = regras['horas_mínimas_do_dia']
    agreg = regras['agregação_do_dia']
    hora = timedelta(hours=1)
    vistos = set()
    por_dia = {}
    for r in horarias:
        st, var, ini, val = r['estação'], r['variável'], r['início'], r['valor']
        if not isinstance(ini, datetime) or ini.minute or ini.second or ini.microsecond:
            raise ValueError(f'hora fora da hora cheia: {st} {var} {ini!r}')
        chave = (st, var, ini)
        if chave in vistos:
            raise ValueError(f'hora repetida: {st} {var} {ini}')
        vistos.add(chave)
        a, b = janelas[var]
        if int(a) != a or int(b) != b or b - a <= 0:
            raise ValueError(f'janela que não é de horas inteiras: {var} {(a, b)}')
        if _sem_dado(val):
            continue
        dia0 = (ini - timedelta(hours=a)).date()           # o último D com 00 UTC de D + a ≤ início
        for k in range(0, (int(b - a) + 23) // 24 + 1):     # janelas de mais de 24 h cobririam mais de um dia
            d = dia0 - timedelta(days=k)
            zero = datetime(d.year, d.month, d.day, tzinfo=ini.tzinfo)
            if zero + timedelta(hours=a) <= ini and ini + hora <= zero + timedelta(hours=b):
                por_dia.setdefault((st, var, d), []).append(float(val))
    out = []
    for (st, var, d) in sorted(por_dia):
        vs = por_dia[(st, var, d)]
        if len(vs) < minimo:                                 # MH-1: com menos, o dia fica sem dado
            continue
        modo = agreg[var]
        if modo == 'soma':
            valor = math.fsum(vs)
        elif modo == 'máxima':
            valor = max(vs)
        elif modo == 'mínima':
            valor = min(vs)
        elif modo == 'média':
            valor = math.fsum(vs) / len(vs)
        else:
            raise ValueError(f'agregação desconhecida no regras: {var} {modo!r}')
        out.append({'estação': st, 'variável': var, 'data': d, 'valor': valor, 'horas': len(vs)})
    return out
