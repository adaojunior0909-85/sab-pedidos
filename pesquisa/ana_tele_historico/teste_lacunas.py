"""Teste sintético do lacunas.py, sem rede e só com dados inventados."""
import calendar
import datetime as dt
import gzip
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lacunas as L


def grava(raiz, tent, cod, dias, anos):
    d = os.path.join(raiz, f'ana-tele-historico-p0-t{tent}')
    os.makedirs(os.path.join(d, 'estacoes'), exist_ok=True)
    arq = f'estacoes/{cod}.csv.gz' if dias else None
    if arq:
        with gzip.open(os.path.join(d, arq), 'wt') as f:
            f.write('DataHora,precipitacao_mm\n' + ''.join(f'{x} 12:00:00,1.0\n' for x in dias))
    with open(os.path.join(d, f'manifesto_p0_t{tent}.jsonl'), 'a') as f:
        f.write(json.dumps({'estação': cod, 'arquivo': arq, 'registros': len(dias), 'anos': anos}) + '\n')


def mes(a, m, ate=31):
    return [dt.date(a, m, i) for i in range(1, min(ate, calendar.monthrange(a, m)[1]) + 1)]


def t_inventario():
    with tempfile.TemporaryDirectory() as r:
        ok = {'2020': {'situação': 'dados'}, '2021': {'situação': 'sem dados'}}
        grava(r, 1, '1', mes(2020, 1), {'2020': {'situação': 'sem resposta'}})
        # janeiro cheio, fevereiro vazio, março com 10 dias, abril cheio: antes de janeiro e depois de abril não é buraco
        grava(r, 2, '1', mes(2020, 1) + mes(2020, 3, 10) + mes(2020, 4), ok)
        grava(r, 2, '2', [], {'2020': {'situação': 'sem dados'}})
        x = L.inventario(r, 1)
        assert x['vazio'] == [('1', 2020, 2, 0)], x
        assert x['parcial'] == [('1', 2020, 3, 10)], x
        assert x['cheio'] == [('1', 2020, 1, 31), ('1', 2020, 4, 30)], x
        assert sorted(x['ano sem dados']) == [('1', 2021, 0, 0), ('2', 2020, 0, 0)], x


def t_amostra_uma_por_estacao_e_repetivel():
    itens = [(str(e), 2020, m, 0) for e in range(50) for m in range(1, 13)]
    a = L.amostra(itens, 20)
    assert a == L.amostra(itens, 20) and len({x[0] for x in a}) == len(a) == 20


def t_compara():
    novo = [(f'{d} 12:00:00', '1.0') for d in mes(2020, 2, 7)]
    pede = lambda c, i, f: (('<DataTable>' + ''.join(f'<DadosHidrometereologicos><DataHora>{d}</DataHora><Chuva>{v}</Chuva>'
                                                     '</DadosHidrometereologicos>' for d, v in novo) + '</DataTable>'), '')
    nada = lambda c, i, f: ('<DataTable><Error>Sem dados</Error></DataTable>', '')
    r = L.compara([('1', 2020, 2, 0)], pede)
    assert r == {'pedidos': 1, 'sem resposta': 0, 'com dia novo': 1, 'dias novos': 7, 'vieram menos dias': 0}, r
    assert L.compara([('1', 2020, 2, 7)], pede)['com dia novo'] == 0
    assert L.compara([('1', 2020, 2, 7)], nada)['vieram menos dias'] == 1
    assert L.compara([('1', 2020, 0, 0)], pede)['dias novos'] == 7                   # mês 0 = ano inteiro, mês a mês
    assert L.compara([('1', 2020, 2, 0)], lambda c, i, f: (None, 'x'))['sem resposta'] == 1


if __name__ == '__main__':
    for nome, f in list(globals().items()):
        if nome.startswith('t_'):
            f()
            print('ok', nome)
    print('RESULTADO: PASSOU')
