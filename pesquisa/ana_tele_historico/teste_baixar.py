"""Teste sintético do baixar.py, sem rede e só com dados inventados: python3 -B pesquisa/ana_tele_historico/teste_baixar.py"""
import gzip
import hashlib
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar as B

falhas = []


def confere(nome, obtido, esperado):
    if obtido != esperado:
        falhas.append(f'{nome}: obtido {obtido!r}, esperado {esperado!r}')


def reg(data_hora, valor):
    return (f'<DadosHidrometereologicos d="1"><DataHora>{data_hora}</DataHora><Chuva>{valor}</Chuva>'
            f'</DadosHidrometereologicos>')


def tabela(corpo):
    return f'<?xml version="1.0" encoding="utf-8"?><DataTable>{corpo}</DataTable>'


VAZIA = tabela('<Error>Sem dados para esta estação no período</Error>')

# lista: camada A primeiro; a só-telemétrica guardada fica fora; a telemétrica de local guardado misto entra marcada
adm = [{'rede': r, 'estação': e, 'camada': c} for r, e, c in (
    ('ANA telemétrica', '00000003', 'B'), ('ANA telemétrica', '00000001', 'A'), ('ANA telemétrica', '00000002', 'A'),
    ('ANA telemétrica', '00000004', 'C'), ('ANA telemétrica', '00000005', 'FORA'), ('ANA telemétrica', '00000006', 'B'),
    ('INMET convencional', '90000', 'A'))]
rede = {'rede_guardada': {'guardados': [{'estações': ['00000002']}, {'estações': ['00000006', '90000']}]}}
lista, fora = B.estacoes(rede, adm)
confere('fora', fora, {'00000002'})
confere('lista', lista, [('00000001', 'A', False), ('00000003', 'B', False), ('00000006', 'B', True), ('00000004', 'C', False)])

# as partes juntas dão a lista inteira, uma vez cada
grande = [(str(i), 'A', False) for i in range(5125)]
confere('partes', sum((B.da_parte(grande, p, 8) for p in range(8)), []), grande)

# resposta: inteira com registros ou 'Sem dados'; cortada, página de erro ou nada = sem resposta
boa = tabela(reg('2014-03-02 10:15:00', '1.20') + reg('2014-03-02 10:00:00', '') + reg('2014-03-02 09:45:00', '0.00'))
confere('boa', B.resposta_valida(boa), True)
confere('vazia', B.resposta_valida(VAZIA), True)
confere('cortada', B.resposta_valida(boa[:-30]), False)
confere('outra página', B.resposta_valida('<html><body>erro</body></html>'), False)
confere('nada', B.resposta_valida(None), False)
confere('registros', B.registros(boa), [('2014-03-02 10:15:00', '1.20'), ('2014-03-02 09:45:00', '0.00')])


def pede_falso(url):
    cod = url.split('codEstacao=')[1].split('&')[0]
    ano = int(url[-4:])
    if cod == '3':                       # estação sem nenhum dado
        return VAZIA
    if cod == '4' and ano == 2001:       # um ano sem resposta
        return None
    return boa if ano == 2000 else VAZIA


anos = range(2000, 2003)
with tempfile.TemporaryDirectory() as d:
    linhas, falta = B.baixa_parte(lista, d, 'manifesto_p0_t1.jsonl', pede_falso, B.Estado(60), anos)
    confere('falta', falta, [])
    um = linhas['00000001']
    confere('registros da estação', um['registros'], 2)
    with open(os.path.join(d, um['arquivo']), 'rb') as f:
        bruto = f.read()
    confere('sha do arquivo', um['sha256_arquivo'], hashlib.sha256(bruto).hexdigest())
    confere('conteúdo', gzip.decompress(bruto).decode(),
            'DataHora,precipitacao_mm\n2014-03-02 10:15:00,1.20\n2014-03-02 09:45:00,0.00\n')
    confere('sha da resposta', um['anos']['2000']['sha256_resposta'], hashlib.sha256(boa.encode()).hexdigest())
    confere('sem dados não gera arquivo', (linhas['00000003']['arquivo'], sorted(os.listdir(os.path.join(d, 'estacoes')))),
            (None, ['00000001.csv.gz', '00000004.csv.gz', '00000006.csv.gz']))
    confere('ano sem resposta', linhas['00000004']['anos']['2001'], {'situação': 'sem resposta'})

    confere('pendência do ano sem resposta', B.pendencia(linhas, falta, False),
            'ficaram 1 estações com algum ano sem resposta; rodar de novo esta parte')

    # outra tentativa: a anterior vem numa pasta à parte; só a incompleta é pedida de novo
    with tempfile.TemporaryDirectory() as ant, tempfile.TemporaryDirectory() as novo:
        shutil.copytree(d, os.path.join(ant, 't1'))
        pedidos = []
        l2, f2 = B.baixa_parte(lista, novo, 'manifesto_p0_t2.jsonl', lambda u: pedidos.append(u) or boa, B.Estado(60), anos, ant)
        confere('só a incompleta', sorted({u.split('codEstacao=')[1].split('&')[0] for u in pedidos}), ['4'])
        confere('a anterior veio junto', sorted(os.listdir(os.path.join(novo, 'estacoes'))),
                ['00000001.csv.gz', '00000004.csv.gz', '00000006.csv.gz'])
        confere('agora completo', B.pendencia(l2, f2, False), None)

        # arquivo que não bate com o SHA-256 do manifesto não é aceito: a estação é pedida de novo
        with open(os.path.join(ant, 't1', 'estacoes', '00000001.csv.gz'), 'wb') as f:
            f.write(b'outro')
        with tempfile.TemporaryDirectory() as outro:
            pedidos = []
            B.baixa_parte(lista, outro, 'manifesto_p0_t3.jsonl', lambda u: pedidos.append(u) or boa, B.Estado(60), anos, ant)
            confere('SHA diferente pede de novo', '1' in {u.split('codEstacao=')[1].split('&')[0] for u in pedidos}, True)
            with open(os.path.join(outro, 'estacoes', '00000001.csv.gz'), 'rb') as f:
                confere('arquivo novo é o certo', gzip.decompress(f.read()).decode().count('\n'), 7)

# serviço fora: para depois de 40 sem resposta e nada fica pela metade
with tempfile.TemporaryDirectory() as d:
    estado = B.Estado(3600)
    n = []
    linhas, falta = B.baixa_parte([(f'{i:08d}', 'A', False) for i in range(1, 30)], d, 'manifesto_p0_t1.jsonl',
                                  lambda u: n.append(u), estado, range(2000, 2026))
    confere('parou', estado.servico_fora, True)
    confere('pediu pouco', len(n) <= B.MAXIMO_SEGUIDAS + B.SIMULTANEAS, True)
    confere('ficaram por fazer', len(falta) >= 29 - B.SIMULTANEAS, True)
    confere('sem pedaços', [x for x in os.listdir(os.path.join(d, 'estacoes')) if x.endswith('.parte')], [])

# prazo vencido: não pede nada
with tempfile.TemporaryDirectory() as d:
    n = []
    linhas, falta = B.baixa_parte(lista, d, 'manifesto_p0_t1.jsonl', lambda u: n.append(u) or VAZIA, B.Estado(-1), anos)
    confere('prazo', (len(n), len(linhas), len(falta)), (0, 0, 4))

if falhas:
    print('\n'.join(falhas))
    raise SystemExit(f'{len(falhas)} falha(s)')
print('teste do baixar.py: tudo certo')
