"""Teste sintético da auditoria da baixa das telemétricas (nº 567 e 573). Sem rede."""
import gzip
import hashlib
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auditar as A  # noqa: E402


def tentativa(raiz, nome, estacoes):
    """estacoes: {código: (linhas de dados, anos sem resposta)}"""
    d = os.path.join(raiz, nome)
    os.makedirs(os.path.join(d, 'estacoes'), exist_ok=True)
    p, t = nome.split('-p')[1].split('-t')
    with open(os.path.join(d, f'manifesto_p{p}_t{t}.jsonl'), 'w') as m:
        for cod, (n, sem) in estacoes.items():
            linha = {'estação': cod, 'registros': n, 'arquivo': None, 'sha256_arquivo': None,
                     'anos': {'2000': {'situação': 'dados' if n else 'sem dados'},
                              **{a: {'situação': 'sem resposta'} for a in sem}}}
            if n:
                nomearq = f'estacoes/{cod}.csv.gz'
                with gzip.open(os.path.join(d, nomearq), 'wt') as f:
                    f.write('DataHora,precipitacao_mm\n' + 'x,1\n' * n)
                linha['arquivo'] = nomearq
                linha['sha256_arquivo'] = hashlib.sha256(open(os.path.join(d, nomearq), 'rb').read()).hexdigest()
            m.write(json.dumps(linha) + '\n')


def t_tudo_certo_e_a_tentativa_nova_completa_a_velha():
    with tempfile.TemporaryDirectory() as r:
        tentativa(r, 'ana-tele-historico-p0-t1', {'A': (2, []), 'B': (1, ['2001'])})
        tentativa(r, 'ana-tele-historico-p0-t2', {'A': (2, []), 'B': (3, [])})
        tentativa(r, 'ana-tele-historico-p1-t1', {'C': (0, [])})
        x = A.audita(r, ['A', 'B', 'C'], fora={'Z'})
        assert x['completas'] == 3 and x['com_dados'] == 2 and x['registros'] == 5
        assert x['incompletas'] == {} and x['nunca_feitas'] == [] and x['problemas'] == []


def t_faltas_com_codigo_e_motivo():
    with tempfile.TemporaryDirectory() as r:
        tentativa(r, 'ana-tele-historico-p0-t1', {'A': (2, ['2001', '2002'])})
        x = A.audita(r, ['A', 'B'], fora=set())
        assert x['incompletas'] == {'A': ['2001', '2002']} and x['nunca_feitas'] == ['B'] and x['problemas'] == []


def t_problemas_de_integridade():
    with tempfile.TemporaryDirectory() as r:
        tentativa(r, 'ana-tele-historico-p0-t1', {'A': (2, []), 'Z': (1, []), 'W': (1, [])})
        with open(os.path.join(r, 'ana-tele-historico-p0-t1', 'estacoes', 'A.csv.gz'), 'ab') as f:
            f.write(b'x')
        x = A.audita(r, ['A'], fora={'Z'})
        texto = ' | '.join(x['problemas'])
        assert 'SHA-256' in texto and 'guardadas' in texto and 'fora da lista' in texto
        assert x['nunca_feitas'] == ['A']                 # arquivo estragado não conta como feito
    with tempfile.TemporaryDirectory() as r:
        tentativa(r, 'ana-tele-historico-p0-t1', {'A': (2, [])})
        m = os.path.join(r, 'ana-tele-historico-p0-t1', 'manifesto_p0_t1.jsonl')
        t = open(m).read().replace('"registros": 2', '"registros": 9')
        open(m, 'w').write(t)
        assert any('contagem' in p for p in A.audita(r, ['A'], fora=set())['problemas'])


if __name__ == '__main__':
    for t in (t_tudo_certo_e_a_tentativa_nova_completa_a_velha, t_faltas_com_codigo_e_motivo, t_problemas_de_integridade):
        t()
        print('ok', t.__name__)
