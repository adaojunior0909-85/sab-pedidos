"""Teste sintético da contagem GHCN-Daily (sem rede)."""
import gzip
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghcn as G  # noqa: E402

INV = ['BR000000001  -1.0000  -50.0000 PRCP 1950 1963',
       'BR000000001  -1.0000  -50.0000 TMAX 1961 1962',
       'BR000000002  -1.0000  -50.0000 PRCP 1970 1970',      # falta no pacote
       'BR000000003  -1.0000  -50.0000 PRCP 1900 1950',      # antes de 1961: não conta
       'AR000000001  -1.0000  -50.0000 PRCP 1970 1980']      # outro país

with tempfile.TemporaryDirectory() as d:
    with gzip.open(os.path.join(d, 'BR000000001.csv.gz'), 'wt') as f:
        for linha in ('19551201,PRCP,0', '19610101,PRCP,1', '19630101,PRCP,1', '19610101,TMAX,300'):
            f.write('BR000000001,' + linha + ',,,I,\n')
    c = G.compara(INV, d)
    assert c == {'estações no inventário (1961 em diante)': 2, 'estações que faltam no pacote': 1,
                 'estações no pacote': 1, 'anos prometidos pelo inventário (estação x variável)': 6,
                 'anos desses sem nenhum registro no arquivo': 2}, c   # PRCP 1962 e TMAX 1962
print('ok teste_ghcn')
