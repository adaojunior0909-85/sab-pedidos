"""Teste sintético do completar.py, sem rede e só com dados inventados."""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import completar as K


def xml(regs):
    return '<?xml version="1.0"?><DataTable>' + ''.join(
        f'<DadosHidrometereologicos><DataHora>{d} </DataHora><Chuva>{v}</Chuva></DadosHidrometereologicos>' for d, v in regs) + '</DataTable>'


VAZIA = '<DataTable><Error>Sem dados para esta estação</Error></DataTable>'


def servico(defeito=(), vazio=()):
    """Um registro por dia, ao meio-dia e às 23h45; falha em todo pedido que toca um dia com defeito."""
    def pede(codigo, ini, fim):
        dias = [ini + dt.timedelta(i) for i in range((fim - ini).days + 1)]
        if any(d in defeito for d in dias):
            return None, 'HTTP 500'
        r = [(f'{d} {h}', '1.0') for d in dias if d not in vazio for h in ('12:00:00', '23:45:00')]
        return (xml(r) if r else VAZIA), ''
    return pede


def t_ano_inteiro_por_mes():
    regs, falhas = K.completa_ano('123', 2024, servico())
    assert len(regs) == 2 * 366 and not falhas
    assert regs[0][0].startswith('2024-01-01') and regs[-1][0].startswith('2024-12-31 23:45')
    assert len({d for d, _ in regs}) == len(regs), 'registro repetido na emenda dos meses'


def t_defeito_em_um_dia_perde_so_o_dia():
    ruim = dt.date(2023, 5, 10)
    regs, falhas = K.completa_ano('123', 2023, servico({ruim}))
    assert [f[0] for f in falhas] == ['2023-05-10'], falhas
    assert falhas[0][1] == 'HTTP 500'
    assert len(regs) == 2 * 364


def t_ano_sem_dados():
    todos = {dt.date(2023, 1, 1) + dt.timedelta(i) for i in range(366)}
    assert K.completa_ano('123', 2023, servico(vazio=todos)) == ([], [])


def t_resposta_cortada_conta_como_falha():
    bom = servico()
    cortado = lambda c, i, f: ('<DataTable><DadosHidro', '') if i.month == 5 else bom(c, i, f)
    regs, falhas = K.completa_ano('123', 2023, cortado)
    assert len(falhas) == 31 and 'XML' in falhas[0][1], falhas[:2]
    assert len(regs) == 2 * (365 - 31)


def t_servico_fora_para():
    n = []
    regs, falhas = K.completa_ano('123', 2023, lambda c, i, f: n.append(1) or (None, 'tempo'))
    assert len(n) <= 12 + 2 * K.MAXIMO_SEGUIDAS and falhas, len(n)


for nome, f in list(globals().items()):
    if nome.startswith('t_'):
        f()
        print('ok', nome)
print('RESULTADO: PASSOU')
