"""Teste sintético da baixa dos postos da ANA que ficaram fora do filtro de 10 anos (nº 570). Sem rede."""
import gzip
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar as B  # noqa: E402

COM = '<?xml version="1.0"?><DataTable><SerieHistorica><DataHora>2001-01-01</DataHora><Chuva01>3.0</Chuva01></SerieHistorica></DataTable>'
SEM = '<?xml version="1.0"?><DataTable></DataTable>'
SEMD = '<?xml version="1.0"?><DataTable><ErrorTable><Error>Sem dados para esta estação</Error></ErrorTable></DataTable>'
ERRO = '<?xml version="1.0"?><DataTable><ErrorTable><Error>Tempo esgotado</Error></ErrorTable></DataTable>'


def t_lista():
    with tempfile.TemporaryDirectory() as d:
        arq = os.path.join(d, 'inv.csv')
        open(arq, 'w').write('codigo,uf,candidato\n30,PR,False\n10,SP,True\n20,BA,False\n')
        assert B.lista(arq) == [20, 30]


def t_valida():
    assert B.valida(COM) and B.valida(SEM) and B.valida(SEMD) and not B.valida(ERRO)
    assert not B.valida(None) and not B.valida(COM[:60]) and not B.valida('<html>erro</html>')


def t_um_posto_inteiro_e_em_blocos():
    assert B.um_posto(7, lambda u: COM) == [COM]
    pedidos = []

    def falha_no_inteiro(u):
        pedidos.append(u)
        return None if 'dataInicio=01/01/1961&dataFim=31/12/2026' in u else SEM
    r = B.um_posto(7, falha_no_inteiro)
    assert r == [SEM] * len(B.BLOCOS) and len(pedidos) == 1 + len(B.BLOCOS)
    assert B.um_posto(7, lambda u: None) is None                      # algum bloco sem resposta: fica por fazer
    assert B.BLOCOS[0][0] == 1961 and B.BLOCOS[-1][1] == 2026
    assert all(b + 1 == c for (_, b), (c, _) in zip(B.BLOCOS, B.BLOCOS[1:]))


def t_baixa_retoma_e_para():
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, 'a'), os.path.join(d, 'b')
        feitos, falta = B.baixa([1, 2, 3], a, lambda u: None if 'codEstacao=2&' in u else (COM if 'codEstacao=1&' in u else SEM))
        assert falta == [2] and feitos[1]['com_dados'] and not feitos[3]['com_dados']
        with gzip.open(os.path.join(a, 'postos', '1.xml.gz'), 'rt') as f:
            assert f.read() == COM
        pedidos = []

        def tudo(u):
            pedidos.append(u)
            return COM
        feitos, falta = B.baixa([1, 2, 3], b, tudo, anteriores=[a])    # só o que faltou é pedido de novo
        assert falta == [] and len(pedidos) == 1 and 'codEstacao=2&' in pedidos[0]
        assert os.path.exists(os.path.join(b, 'postos', '1.xml.gz'))
        vistos = []
        feitos, falta = B.baixa(list(range(100, 400)), os.path.join(d, 'c'), lambda u: vistos.append(u))
        assert len(falta) == 300 and len(vistos) < 500                  # serviço fora: para, não insiste nos 300


def t_erros_guardados_linha_cortada_sha_e_marca():
    with tempfile.TemporaryDirectory() as d:
        a, b, c = (os.path.join(d, x) for x in 'abc')
        feitos, falta = B.baixa([1, 2, 3], a, lambda u: ERRO if 'codEstacao=3&' in u else COM, guardadas={2})
        assert falta == [3] and feitos[2]['local_guardado'] and not feitos[1]['local_guardado'] and feitos[1]['baixado_em']
        with open(os.path.join(a, 'erros.txt'), encoding='utf-8') as f:
            assert 'Tempo esgotado' in f.read()
        with open(os.path.join(a, 'manifesto.jsonl'), 'a') as f:
            f.write('{"posto": 9, "arqu')                              # linha cortada por uma parada
        with open(os.path.join(a, 'postos', '1.xml.gz'), 'ab') as f:
            f.write(b'x')                                              # arquivo estragado: pede de novo
        pedidos = []
        B.baixa([1, 2, 3], b, lambda u: pedidos.append(u) or COM, anteriores=[a])
        assert sorted(u.split('codEstacao=')[1].split('&')[0] for u in pedidos) == ['1', '3']
        pedidos = []                                                   # lê todas as tentativas, não só a última
        B.baixa([1, 2, 3], c, lambda u: pedidos.append(u) or COM, anteriores=[a, b])
        assert pedidos == []


def t_parada_por_consulta():
    with tempfile.TemporaryDirectory() as d:
        vistos = []
        B.baixa(list(range(100, 400)), d, lambda u: vistos.append(u))
        assert len(vistos) <= B.MAXIMO_SEGUIDAS + B.SIMULTANEAS


def t_contas_para_o_log():
    with tempfile.TemporaryDirectory() as d:
        contas = {}
        B.baixa([1, 2], d, lambda u: None if 'codEstacao=1&' in u else ERRO, contas=contas)
        assert contas == {'sem_resposta': 2, 'com_erro': 2}      # período inteiro e o 1º bloco de cada


def t_marca_por_codigo():
    assert 3154011 in B.guardadas()


if __name__ == '__main__':
    for t in (t_lista, t_valida, t_um_posto_inteiro_e_em_blocos, t_baixa_retoma_e_para,
              t_erros_guardados_linha_cortada_sha_e_marca, t_parada_por_consulta, t_contas_para_o_log,
              t_marca_por_codigo):
        t()
        print('ok', t.__name__)
