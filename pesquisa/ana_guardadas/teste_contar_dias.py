"""Teste sintético do contar_dias.py, sem rede: python3 -B pesquisa/ana_guardadas/teste_contar_dias.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contar_dias as C

falhas = []


def confere(nome, obtido, esperado):
    if obtido != esperado:
        falhas.append(f'{nome}: obtido {obtido!r}, esperado {esperado!r}')


def reg(data_hora, precip):
    return (f'<DadosHidrometereologicos d1="x"><CodEstacao>1</CodEstacao><DataHora>{data_hora}</DataHora>'
            f'<Chuva>{precip}</Chuva></DadosHidrometereologicos>')


# um dia com 22 horas (conta como completo), um com 21 (só "com algum valor"), um sem precipitação (não conta), um de 2026 (fora)
xml = ''.join(reg(f'2014-03-01 {h:02d}:00:00 ', '0.0') for h in range(22))
xml += ''.join(reg(f'2014-03-02 {h:02d}:15:00', '1.2') for h in range(21))
xml += reg('2014-03-02 05:30:00', '0.4')                                  # mesma hora, não aumenta a contagem de horas
xml += reg('2015-07-09 01:00:00', '')                                     # sem valor de precipitação
xml += reg('2026-01-01 00:00:00', '3.0')                                  # depois do corte
dias = C.dias_com_horas(xml)
confere('horas do dia completo', len(dias['2014-03-01']), 22)
confere('horas do dia incompleto', len(dias['2014-03-02']), 21)
confere('dia sem valor não entra', '2015-07-09' in dias, False)
confere('resumo', C.resume(dias), {'dias_com_valor': 2, 'dias_22h': 1})
confere('resumo vazio', C.resume({}), {'dias_com_valor': 0, 'dias_22h': 0})

# a lista: só os sítios guardados em que todas as estações são da ANA telemétrica
rede = {'rede_guardada': {'guardados': [{'estações': ['00000123']}, {'estações': ['A1', '00000456']}, {'estações': ['00000789', '00000790']}]}}
adm = [{'rede': 'ANA telemétrica', 'estação': '00000123'}, {'rede': 'INMET automática', 'estação': 'A1'},
       {'rede': 'ANA telemétrica', 'estação': '00000456'}, {'rede': 'ANA telemétrica', 'estação': '00000789'},
       {'rede': 'ANA telemétrica', 'estação': '00000790'}]
confere('lista', C.so_telemetricas(rede, adm), ['00000123', '00000789', '00000790'])

# a estação é pedida ano a ano, sem os zeros à esquerda, e 2026 vai junto só de controle (não entra na contagem)
SEM = '<ErrorTable><Error>Sem dados</Error></ErrorTable>'
pedidos = []


def falso(url):
    pedidos.append(url)
    ano = url[-4:]
    if ano == '2001':
        return None                                                        # sem resposta
    if ano == '2002':
        return ''                                                          # resposta vazia: não é "sem dados"
    if ano == '2003':
        return '<html>erro interno</html>'
    if ano == '2004':
        return '<ErrorTable><Error>Tempo esgotado</Error></ErrorTable>'
    if ano == '2014':
        return xml
    if ano == '2026':
        return reg('2026-02-01 00:00:00', '0.0')
    return SEM


r = C.uma_estacao('00000123', falso, anos=range(2000, 2016))
confere('código sem zeros', all('codEstacao=123&' in u for u in pedidos), True)
confere('um pedido por ano, mais o controle', len(pedidos), 17)
confere('anos sem resposta válida', r['anos_sem_resposta'], [2001, 2002, 2003, 2004])
confere('dias', r['dias_22h'], 1)
confere('controle 2026', r['dias_2026_controle'], 1)
confere('2026 não entra na contagem', r['dias_com_valor'], 2)
confere('nenhuma data sai', sorted(r), ['anos_sem_resposta', 'dias_2026_controle', 'dias_22h', 'dias_com_valor', 'estação'])

# data noutro formato para a contagem, em vez de entrar errada
try:
    C.dias_com_horas(reg('25/03/2014 10:00:00', '1.0'))
    confere('data noutro formato', 'aceitou', 'erro')
except ValueError:
    pass

# serviço fora do ar: a rodada para depois de 20 anos seguidos sem resposta
feitos = []
try:
    C.conta(['00000001', '00000002'], lambda u: feitos.append(u), lambda r: None, anos=range(2000, 2026))
    confere('serviço fora do ar', 'seguiu', 'parou')
except SystemExit:
    confere('pedidos até parar', len(feitos), C.MAXIMO_SEGUIDAS)

if falhas:
    print('\n'.join(falhas))
    sys.exit(1)
print('ok: contar_dias')
