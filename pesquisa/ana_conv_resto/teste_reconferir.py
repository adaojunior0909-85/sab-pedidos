"""Teste sintético da reconferência dos postos vazios (sem rede)."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar as B       # noqa: E402
import reconferir as R   # noqa: E402

VAZIO = '<DataTable xmlns="x"><diffgram/></DataTable>'


def serie(ano):
    return f'<DataTable xmlns="x"><SerieHistorica><DataHora>{ano}-03-01 00:00:00</DataHora></SerieHistorica></DataTable>'


def posto(u):
    return int(u.split('codEstacao=')[1].split('&')[0])


def t_vazios_e_partes():
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        B.baixa([1, 2, 3, 4], a, lambda u: serie(1990) if posto(u) == 1 else VAZIO)
        B.baixa([2], b, lambda u: serie(1990))
        assert R.vazios([a]) == [2, 3, 4]
        assert R.vazios([a, b]) == [3, 4]                 # veio com dados em qualquer tentativa: não é vazio
    partes = [R.parte(list(range(10)), p, 4) for p in range(4)]
    assert sorted(sum(partes, [])) == list(range(10)) and len(partes) == 4


def t_sem_datas_e_contagem():
    urls = []

    def falso(u):
        urls.append(u)
        return {1: serie(1990), 2: serie(1940), 3: VAZIO}[posto(u)]
    with tempfile.TemporaryDirectory() as d:
        c = R.reconfere([1, 2, 3], d, falso)
        assert all('dataInicio=&dataFim=&' in u for u in urls)        # consulta diferente da primeira
        assert c == {'consultados': 3, 'com dados de 1961 em diante': 1, 'só antes de 1961': 1,
                     'continuam sem dados': 1, 'sem resposta': 0}
        assert os.path.exists(os.path.join(d, 'postos', '1.xml.gz'))


def t_sem_resposta_conta_a_parte():
    with tempfile.TemporaryDirectory() as d:
        c = R.reconfere([1, 2], d, lambda u: None if posto(u) == 2 else VAZIO)
        assert c['sem resposta'] == 1 and c['continuam sem dados'] == 1


def t_lista_da_baixa_principal():
    with tempfile.TemporaryDirectory() as d:
        arq = os.path.join(d, 'sem_dados.txt')
        open(arq, 'w').write('30\n10 20\n10\n')
        assert R.da_lista(arq) == [10, 20, 30]
        assert R.escolhe(arq) == ([10, 20, 30], 6244)
        os.mkdir(os.path.join(d, 'conv'))
        B.baixa([7], os.path.join(d, 'conv', 'a'), lambda u: VAZIO)
        assert R.escolhe(os.path.join(d, 'conv')) == ([7], 2816)


for t in (t_lista_da_baixa_principal, t_vazios_e_partes, t_sem_datas_e_contagem, t_sem_resposta_conta_a_parte):
    t()
    print('ok', t.__name__)
