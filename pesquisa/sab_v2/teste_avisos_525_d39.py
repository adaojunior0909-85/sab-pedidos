"""Teste dos dois avisos do nº 525 (PROTOCOLO_D39, nota de 27/12/2026), com dados inventados."""
import csv
import os
import tempfile

import avisos_525_d39 as A

FALHAS = []


def confere(nome, cond):
    print(('ok    ' if cond else 'FALHA ') + nome)
    if not cond:
        FALHAS.append(nome)


def par(a, b, var='precipitação', km=0.2, dias=400, decisao='NAO_DUPLICATA', f1=0.1, f2=0.1, r1=0.1, r2=0.1):
    return {'fonte_a': a[0], 'codigo_a': a[1], 'fonte_b': b[0], 'codigo_b': b[1], 'variavel': var, 'dist_km': km, 'dias_comuns': dias, 'decisao': decisao,
            'frac_identicos_A(t+1)xB(t)': f1, 'frac_identicos_A(t)xB(t+1)': f2, 'r_info_A(t+1)xB(t)': r1, 'r_info_A(t)xB(t+1)': r2}


ANA, INM = 'ANA', 'INMET'
a, b, g = (ANA, '1556007'), (INM, 'A1'), (ANA, '1063001')
cad = [{'rede': ANA, 'estação': '1556007'}, {'rede': INM, 'estação': 'A1'}, {'rede': ANA, 'estação': '1063001', 'guardada': True}]
limpo = [(ANA, '1556007', 'precipitação'), (INM, 'A1', 'precipitação'), (ANA, '1063001', 'precipitação')]

pares = [par(a, b, f1=0.995),                                   # conta: idênticos em +1
         par(a, g, r2=0.99),                                    # conta: r em -1 na precipitação, com uma guardada
         par(a, b, var='temperatura máxima do ar', r1=0.999),   # não conta: r só vale na precipitação
         par(a, b, var='temperatura máxima do ar', f2=0.99),    # conta
         par(a, b, dias=364, f1=1.0),                           # fora: menos de 365 dias
         par(a, b, km=1.001, f1=1.0),                           # fora: mais de 1 km
         par(a, b, decisao='DUPLICATA_R', f1=1.0),              # fora: já é duplicata na mesma data
         par(a, b, f1=None, f2=None, r1=None, r2=None)]         # comparado, não conta
linhas, comparados = A.copias_um_dia(cad, pares)
confere('três pares contados', len(linhas) == 3)
confere('comparados por variável', comparados == {'precipitação': 3, 'temperatura máxima do ar': 2})
confere('a guardada é marcada', [x['da_rede_guardada'] for x in linhas].count('uma') == 1)

postos = A.coordenada_em_duvida(cad, limpo, [ANA, 'ANA telemétrica'])
confere('nove postos, sempre', len(postos) == 9)
por = {x['posto']: x for x in postos}
confere('distâncias do protocolo', (por['1556007']['km_até_o_quadrado_do_código'], por['1556007']['km_até_o_GHCN-Daily']) == (92, 106)
        and (por['969001']['km_até_o_quadrado_do_código'], por['969001']['km_até_o_GHCN-Daily']) == (0.7, 54))
confere('situação', (por['1556007']['situação'], por['1063001']['situação'], por['2152000']['situação']) == ('na grade', 'na rede guardada', 'fora da rodada'))

with tempfile.TemporaryDirectory() as d:
    av = A.avisos_e_listas({'cadastro': cad, 'limpo': limpo, 'etapas': {'duplicatas': {'pareamento': pares}}}, [ANA, 'ANA telemétrica'], d)
    confere('duas listas cifradas, sem começar por QUADRO_',
            sorted(os.listdir(d)) == sorted(['LISTA_COORDENADA_EM_DUVIDA.csv', 'LISTA_COPIA_UM_DIA.csv']))
    with open(os.path.join(d, 'LISTA_COPIA_UM_DIA.csv'), encoding='utf-8') as f:
        confere('lista com os códigos', len(list(csv.DictReader(f))) == 3)
    texto = repr(av)
    confere('avisos sem código de estação', not any(c in texto for c in ('1556007', '1063001', 'A1')))
    n = {(x['assunto'], x['conjunto']): x['contagem'] for x in av}
    confere('contagens dos avisos', n[A.ASSUNTO_POSTOS, 'na grade'] == 1 and n[A.ASSUNTO_POSTOS, 'na rede guardada'] == 1
            and n[A.ASSUNTO_COPIA, 'precipitação'] == 2 and n[A.ASSUNTO_COMPARADOS, 'precipitação'] == 3 and n[A.ASSUNTO_GUARDADA, 'precipitação'] == 1)
with tempfile.TemporaryDirectory() as d:
    confere('sem a etapa das duplicatas, não quebra', A.avisos_e_listas({'cadastro': cad, 'limpo': limpo, 'etapas': {}}, [ANA], d) is not None)

print('TODOS OS TESTES PASSARAM' if not FALHAS else f'{len(FALHAS)} FALHA(S)')
raise SystemExit(1 if FALHAS else 0)
