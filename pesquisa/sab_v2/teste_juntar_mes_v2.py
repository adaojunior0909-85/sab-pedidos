# [16/12/2026] Teste sintético da função pura de juntar um mês do SAB_V2 (imagens diárias -> imagem mensal).
# Escrito ANTES da função (regra 5). SEM Earth Engine, sem rede, sem dado real; só grava arquivos numa pasta temporária
# do próprio teste (a lista de pontos pendentes de mentira), apagada no fim.
# Rodar: python3 pesquisa/sab_v2/teste_juntar_mes_v2.py
#
# Fontes do que o teste exige (registro/SAB_V2_DECISOES.md, topo):
#  - 16/12 ~05h06: histórico e meses com todos os dias na fonte definitiva numa imagem mensal SAB_V2_AAAA_MM de 16
#    bandas <curto>_AAAAMMDD; dias sem a fonte definitiva em imagens diárias SAB_V2_AAAA_MM_DD; juntados na mensal só
#    quando o mês inteiro tiver a fonte definitiva.
#  - 16/12 ~07h53: o mês é juntado quando todos os pixels fora dos pontos pendentes do D39 §5 têm a fonte definitiva
#    em todos os dias; os pendentes entram provisórios, com aviso; o SHA-256 da lista vai numa propriedade.
#  - 16/12 ~07h26: bandas das imagens diárias <curto>_AAAAMMDD, com a data do próprio dia.
#  - 16/12 ~16h05 (commit 0f2e8b36): (FD-1) fonte e versao uma vez na diária; fonte_AAAAMMDD e versao_AAAAMMDD na
#    mensal; valores 'definitiva', 'provisoria_era5', 'provisoria_gfs' (D37 l.176); (PP-2) um arquivo por ano,
#    PONTOS_PENDENTES_AAAA.csv, com o SHA-256 na propriedade sha256_pendentes da mensal; (CI-1) os inteiros das diárias
#    são copiados como estão, depois de conferidos contra a TABELA da decodificacao_v2.py, com recusa se divergirem,
#    sem recodificar.
#  - Interface de 15/12, item 9: escala_, desloc_, units_ e codificacao uma vez por imagem, nunca por dia; metadados
#    por dia como <prop>_AAAAMMDD.
#  - Ordem das bandas: dia a dia e, em cada dia, as variáveis na ordem da TABELA (a mesma do teste de 496 bandas,
#    pesquisa/sab_v2/d39_teste_bandas_496.py, nomes_da_variante; resultado COUBE em TESTE_BANDAS_496.md).
#
# INTERFACE esperada (pesquisa/sab_v2/juntar_mes_v2.py):
#    juntar_mes(diarias, ano, mes, caminho_pendentes) -> Imagem   (imagem mensal nova; a entrada não muda)
#    ErroJuntar                                                   (exceção levantada em toda recusa)
# O formato da imagem é o mesmo da decodificacao_v2.py: .id (texto), .props (dict) e .bandas
# (dict nome -> (tipo 'int16'|'uint16', numpy.ma.MaskedArray)).
#
# Fora deste teste (cada um com "pode" próprio): o adaptador do Earth Engine, a gravação, a cópia de segurança, apagar
# as imagens diárias, o system:time_start e o formato das colunas do PONTOS_PENDENTES_AAAA.csv (o teste só exige o
# nome do arquivo e o SHA-256 dos bytes como estão).
import calendar
import copy
import hashlib
import os
import random
import shutil
import sys
import tempfile
import traceback

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from decodificacao_v2 import TABELA, AUSENTE, CODIFICACAO, decodificar  # noqa: E402

CURTOS = list(TABELA)
FORMA = (3, 4)
VALORES_FONTE = ('definitiva', 'provisoria_era5', 'provisoria_gfs')

ok = falhas = 0


def confere(cond, msg):
    global ok, falhas
    if cond:
        ok += 1
    else:
        falhas += 1
        print('FALHA:', msg)


class ImagemFalsa:
    def __init__(self, id, props, bandas):
        self.id, self.props, self.bandas = id, props, bandas


def aaaammdd(ano, mes, dia):
    return f'{ano:04d}{mes:02d}{dia:02d}'


def diaria(ano, mes, dia, semente, fonte='definitiva', versao='v_teste_1'):
    rng = np.random.default_rng(semente)
    d = aaaammdd(ano, mes, dia)
    bandas = {}
    for c in CURTOS:
        t = TABELA[c]
        lim = np.iinfo(t['tipo'])
        dados = rng.integers(lim.min, lim.max, size=FORMA, endpoint=True).astype(t['tipo'])
        dados[0, 0] = t['ausente']                         # o ausente reservado tem de passar como está
        mascara = np.zeros(FORMA, dtype=bool)
        mascara[1, 2] = True                               # a máscara tem de passar como está
        bandas[f'{c}_{d}'] = (t['tipo'], np.ma.MaskedArray(dados, mask=mascara))
    props = {'codificacao': CODIFICACAO, 'fonte': fonte, 'versao': versao}
    for c in CURTOS:
        props[f'escala_{c}'] = TABELA[c]['escala']
        props[f'desloc_{c}'] = TABELA[c]['desloc']
        props[f'units_{c}'] = TABELA[c]['units']
    return ImagemFalsa(f'SAB_V2_{ano:04d}_{mes:02d}_{dia:02d}', props, bandas)


def mes_inteiro(ano, mes, semente=0):
    n = calendar.monthrange(ano, mes)[1]
    return [diaria(ano, mes, d, semente * 100 + d, versao=f'v_teste_{d % 3}') for d in range(1, n + 1)]


def retrato(imgs):
    """Cópia profunda para conferir que a entrada não muda."""
    return [(i.id, copy.deepcopy(i.props),
             {k: (t, np.ma.getdata(m).copy(), np.ma.getmaskarray(m).copy()) for k, (t, m) in i.bandas.items()})
            for i in imgs]


def igual_retrato(a, b):
    if len(a) != len(b):
        return False
    for (ia, pa, ba), (ib, pb, bb) in zip(a, b):
        if ia != ib or pa != pb or set(ba) != set(bb):
            return False
        for k in ba:
            if ba[k][0] != bb[k][0] or not np.array_equal(ba[k][1], bb[k][1]) or not np.array_equal(ba[k][2], bb[k][2]):
                return False
    return True


TMP = tempfile.mkdtemp(prefix='teste_juntar_mes_')


def pendentes(ano, conteudo=b'curto,lat,lon\nP001,-30.05,-51.15\n', nome=None):
    caminho = os.path.join(TMP, nome or f'PONTOS_PENDENTES_{ano:04d}.csv')
    with open(caminho, 'wb') as f:
        f.write(conteudo)
    return caminho


def chama(*args):
    """Chama a função; devolve (saida, None) ou (None, exceção)."""
    try:
        return jm.juntar_mes(*args), None
    except Exception as e:  # noqa: BLE001
        return None, e


def recusa(nome, diarias, ano, mes, caminho):
    _, e = chama(diarias, ano, mes, caminho)
    confere(isinstance(e, jm.ErroJuntar), f'{nome}: esperado ErroJuntar, veio {type(e).__name__ if e else "sem erro"}: {e}')


try:
    import juntar_mes_v2 as jm
except Exception:  # noqa: BLE001
    traceback.print_exc()
    print('FALHA: não foi possível importar juntar_mes_v2')
    print('RESULTADO: FALHOU (0 OK, 1 FALHA)')
    shutil.rmtree(TMP, ignore_errors=True)
    sys.exit(1)


def bloco(nome, fn):
    try:
        fn()
    except Exception:  # noqa: BLE001
        global falhas
        falhas += 1
        print(f'FALHA: bloco {nome} interrompido por erro')
        traceback.print_exc()


# 1. Caminho feliz: janeiro de 2001 (31 dias), 496 bandas.
def b1():
    ano, mes = 2001, 1
    ds = mes_inteiro(ano, mes, 1)
    antes = retrato(ds)
    cam = pendentes(ano)
    conteudo = open(cam, 'rb').read()
    out, e = chama(ds, ano, mes, cam)
    confere(e is None, f'caminho feliz deu erro: {e!r}')
    if out is None:
        return
    confere(igual_retrato(antes, retrato(ds)), 'a entrada mudou')
    confere(out.id == 'SAB_V2_2001_01', f'id da mensal {out.id!r}')
    nomes = [f'{c}_{aaaammdd(ano, mes, d)}' for d in range(1, 32) for c in CURTOS]
    confere(len(nomes) == 496, 'conta das bandas esperadas')
    confere(list(out.bandas) == nomes, 'nomes e ordem das bandas (dia a dia, variáveis na ordem da TABELA)')
    por_nome = {n: i.bandas[n] for i in ds for n in i.bandas}
    for n in nomes:
        t_o, m_o = out.bandas[n]
        t_i, m_i = por_nome[n]
        confere(t_o == t_i == TABELA[n.split('_')[0]]['tipo'], f'{n}: tipo {t_o}')
        confere(np.ma.getdata(m_o).dtype == np.dtype(t_i), f'{n}: dtype {np.ma.getdata(m_o).dtype}')
        confere(np.array_equal(np.ma.getdata(m_o), np.ma.getdata(m_i)), f'{n}: inteiros copiados como estão')
        confere(np.array_equal(np.ma.getmaskarray(m_o), np.ma.getmaskarray(m_i)), f'{n}: máscara copiada')
        confere(not np.shares_memory(np.ma.getdata(m_o), np.ma.getdata(m_i)), f'{n}: a saída divide memória com a entrada')
    p = out.props
    confere(p.get('codificacao') == CODIFICACAO, 'codificacao')
    for c in CURTOS:
        confere(p.get(f'escala_{c}') == TABELA[c]['escala'], f'escala_{c}')
        confere(p.get(f'desloc_{c}') == TABELA[c]['desloc'], f'desloc_{c}')
        confere(p.get(f'units_{c}') == TABELA[c]['units'], f'units_{c}')
    for i in ds:
        d = i.id[-10:].replace('_', '')
        confere(p.get(f'fonte_{d}') == 'definitiva', f'fonte_{d}')
        confere(p.get(f'versao_{d}') == i.props['versao'], f'versao_{d}')
    confere(p.get('sha256_pendentes') == hashlib.sha256(conteudo).hexdigest(), 'sha256_pendentes = SHA-256 dos bytes')
    esperadas = {'codificacao', 'sha256_pendentes'} | {f'{q}_{c}' for q in ('escala', 'desloc', 'units') for c in CURTOS} \
        | {f'{q}_{aaaammdd(ano, mes, d)}' for q in ('fonte', 'versao') for d in range(1, 32)}
    confere(set(p) == esperadas, f'propriedades a mais ou a menos: {sorted(set(p) ^ esperadas)[:6]}')
    confere('decodificada' not in p and 'fonte' not in p and 'versao' not in p, 'sem decodificada, fonte ou versao sem data')
    # A mensal decodifica igual às diárias (a decodificação aceita fonte_/versao_AAAAMMDD e sha256_pendentes).
    dm = decodificar(out)
    for i in ds:
        di = decodificar(i)
        for n, (_, v) in di.bandas.items():
            a, b = dm.bandas[n][1], v
            confere(np.array_equal(np.ma.getmaskarray(a), np.ma.getmaskarray(b))
                    and np.allclose(np.ma.filled(a, 0.0), np.ma.filled(b, 0.0), rtol=0, atol=1e-12),
                    f'{n}: decodificação da mensal igual à da diária')
    # A ordem das diárias na entrada não muda a saída.
    ds2 = list(ds)
    random.Random(7).shuffle(ds2)
    out2, e2 = chama(ds2, ano, mes, cam)
    confere(e2 is None and out2 is not None and list(out2.bandas) == nomes and out2.props == out.props,
            'entrada embaralhada dá a mesma mensal')


bloco('1 caminho feliz', b1)


# 2. Meses de 28, 29 e 30 dias.
def b2():
    for ano, mes, n in ((2001, 2, 28), (2004, 2, 29), (2001, 4, 30), (2025, 12, 31)):
        out, e = chama(mes_inteiro(ano, mes, 2), ano, mes, pendentes(ano))
        confere(e is None and out is not None and len(out.bandas) == 16 * n and out.id == f'SAB_V2_{ano:04d}_{mes:02d}',
                f'{ano}-{mes:02d}: {16 * n} bandas ({e!r})')


bloco('2 meses de 28 a 31 dias', b2)


# 3. Recusas: dias do mês.
def b3():
    ano, mes = 2001, 1
    cam = pendentes(ano)
    ds = mes_inteiro(ano, mes, 3)
    recusa('falta um dia', ds[:-1], ano, mes, cam)
    recusa('dia repetido', ds + [diaria(ano, mes, 5, 999)], ano, mes, cam)
    recusa('dia de outro mês', ds + [diaria(ano, 2, 1, 998)], ano, mes, cam)
    recusa('sem diárias', [], ano, mes, cam)
    recusa('mês 13', ds, ano, 13, cam)
    recusa('mês 0', ds, ano, 0, cam)
    recusa('ano em texto', ds, '2001', mes, cam)
    recusa('mês de outro ano (2002 pedido)', ds, 2002, mes, pendentes(2002))
    # fevereiro de 2001 não tem dia 29
    fev = mes_inteiro(2001, 2, 3) + [ImagemFalsa('SAB_V2_2001_02_29', {}, {})]
    recusa('29 de fevereiro em ano não bissexto', fev, 2001, 2, pendentes(2001))


bloco('3 recusas: dias do mês', b3)


# 4. Recusas: nome da imagem diária.
def b4():
    ano, mes = 2001, 1
    cam = pendentes(ano)
    for novo, nome in (('SAB_V1_2001_01_05', 'id do SAB_V1'), ('SAB_20010105', 'id do SAB_V1 antigo'),
                       ('SAB_V2_2001_01_5', 'dia sem zero'), ('SAB_V2_2001_01', 'id de mensal'),
                       ('SAB_V2_2001_01_05_x', 'id com sufixo'), ('sab_v2_2001_01_05', 'id em minúsculas')):
        ds = mes_inteiro(ano, mes, 4)
        ds[4].id = novo
        recusa(nome, ds, ano, mes, cam)
    # id do dia 06 com bandas do dia 05 (e falta o dia 05)
    ds = mes_inteiro(ano, mes, 4)
    ds[4].id = 'SAB_V2_2001_01_06'
    recusa('id de outro dia que as bandas', ds, ano, mes, cam)


bloco('4 recusas: nome da diária', b4)


# 5. Recusas: bandas da diária.
def b5():
    ano, mes = 2001, 1
    cam = pendentes(ano)

    def com(f, nome):
        ds = mes_inteiro(ano, mes, 5)
        f(ds[9])
        recusa(nome, ds, ano, mes, cam)

    d10 = aaaammdd(ano, mes, 10)
    com(lambda i: i.bandas.pop(f'pr_{d10}'), 'falta uma variável')
    com(lambda i: i.bandas.__setitem__(f'pr_{aaaammdd(ano, mes, 11)}', i.bandas.pop(f'pr_{d10}')),
        'banda com a data de outro dia')
    com(lambda i: i.bandas.__setitem__('pr', i.bandas.pop(f'pr_{d10}')), 'banda sem data (plano B antigo)')
    com(lambda i: i.bandas.__setitem__(f'xyz_{d10}', ('int16', np.ma.zeros(FORMA, dtype='int16'))), 'banda fora da TABELA')
    com(lambda i: i.bandas.__setitem__(f'pr_cod_{d10}', ('uint16', np.ma.zeros(FORMA, dtype='uint16'))), 'banda com _cod')
    com(lambda i: i.bandas.__setitem__(f'tasmax_{d10}', ('uint16', np.ma.zeros(FORMA, dtype='uint16'))),
        'tipo diferente da TABELA')
    com(lambda i: i.bandas.__setitem__(f'tasmax_{d10}', ('int16', np.ma.zeros(FORMA, dtype='float32'))),
        'matriz que não é de inteiros')
    com(lambda i: i.bandas.__setitem__(f'pr_{d10}', ('uint16', np.ma.array(np.full(FORMA, -1, dtype='int32')))),
        'valor fora da faixa do tipo')
    com(lambda i: i.bandas.__setitem__(f'pr_{d10}', ('uint16', np.ma.zeros((3, 5), dtype='uint16'))),
        'forma diferente das outras bandas do dia')
    # forma igual dentro do dia, diferente dos outros dias
    ds = mes_inteiro(ano, mes, 5)
    for c in CURTOS:
        t = TABELA[c]['tipo']
        ds[9].bandas[f'{c}_{d10}'] = (t, np.ma.zeros((4, 4), dtype=t))
    recusa('forma diferente dos outros dias', ds, ano, mes, cam)
    com(lambda i: setattr(i, 'bandas', {}), 'diária sem bandas')


bloco('5 recusas: bandas', b5)


# 6. Recusas: propriedades da codificação (conferência contra a TABELA da decodificacao_v2.py, CI-1).
def b6():
    ano, mes = 2001, 1
    cam = pendentes(ano)

    def com(f, nome):
        ds = mes_inteiro(ano, mes, 6)
        f(ds[14].props)
        recusa(nome, ds, ano, mes, cam)

    d15 = aaaammdd(ano, mes, 15)
    com(lambda p: p.__setitem__('escala_pr', 0.01), 'escala diferente da TABELA')
    com(lambda p: p.__setitem__('desloc_mrros', 0.0), 'deslocamento diferente da TABELA')
    com(lambda p: p.__setitem__('units_pr', 'mm'), 'unidade diferente da TABELA')
    com(lambda p: p.pop('escala_tasmax'), 'falta escala de uma variável')
    com(lambda p: p.pop('codificacao'), 'falta codificacao')
    com(lambda p: p.__setitem__('codificacao', 'float'), 'codificacao errada')
    com(lambda p: p.__setitem__('decodificada', True), 'diária já decodificada')
    com(lambda p: p.__setitem__('decodificada', 'true'), 'diária já decodificada (texto)')
    com(lambda p: p.__setitem__(f'escala_pr_{d15}', 0.02), 'propriedade de codificação por dia')


bloco('6 recusas: codificação', b6)


# 7. Recusas: fonte e versão (FD-1) e propriedades desconhecidas.
def b7():
    ano, mes = 2001, 1
    cam = pendentes(ano)

    def com(f, nome, dia=20):
        ds = mes_inteiro(ano, mes, 7)
        f(ds[dia - 1].props)
        recusa(nome, ds, ano, mes, cam)

    for v in VALORES_FONTE[1:]:
        com(lambda p, v=v: p.__setitem__('fonte', v), f'um dia com fonte {v}')
        com(lambda p, v=v: p.__setitem__('fonte', v), f'último dia com fonte {v}', dia=31)
    com(lambda p: p.__setitem__('fonte', 'BR-DWGD'), 'fonte fora dos valores do D37')
    com(lambda p: p.__setitem__('fonte', 'Definitiva'), 'fonte com maiúscula')
    com(lambda p: p.pop('fonte'), 'falta fonte')
    com(lambda p: p.pop('versao'), 'falta versao')
    com(lambda p: p.__setitem__('versao', ''), 'versao vazia')
    com(lambda p: p.__setitem__('versao', 3), 'versao que não é texto')
    com(lambda p: p.__setitem__(f'fonte_{aaaammdd(ano, mes, 20)}', 'definitiva'), 'fonte com data na diária')
    com(lambda p: p.__setitem__('sha256_pendentes', 'x'), 'sha256_pendentes na diária')
    com(lambda p: p.__setitem__('system:time_start', 0), 'propriedade não decidida')
    # todos os dias provisórios também é recusado
    ds = [diaria(ano, mes, d, d, fonte='provisoria_gfs') for d in range(1, 32)]
    recusa('mês todo provisório', ds, ano, mes, cam)


bloco('7 recusas: fonte, versão e propriedades', b7)


# 8. Lista dos pontos pendentes (PP-2).
def b8():
    ano, mes = 2001, 1
    ds = mes_inteiro(ano, mes, 8)
    recusa('arquivo de outro ano', ds, ano, mes, pendentes(2002))
    recusa('nome fora do padrão', ds, ano, mes, pendentes(ano, nome='PONTOS_PENDENTES.csv'))
    recusa('nome por mês', ds, ano, mes, pendentes(ano, nome='PONTOS_PENDENTES_2001_01.csv'))
    recusa('arquivo que não existe', ds, ano, mes, os.path.join(TMP, 'nao_existe', 'PONTOS_PENDENTES_2001.csv'))
    recusa('caminho None', ds, ano, mes, None)
    # SHA muda com o conteúdo; arquivo vazio de pontos (só cabeçalho) é aceito
    a, _ = chama(ds, ano, mes, pendentes(ano, b'curto,lat,lon\n'))
    b, _ = chama(ds, ano, mes, pendentes(ano, b'curto,lat,lon\nP002,-10.05,-40.15\n'))
    confere(a is not None and b is not None and a.props['sha256_pendentes'] != b.props['sha256_pendentes']
            and a.props['sha256_pendentes'] == hashlib.sha256(b'curto,lat,lon\n').hexdigest(),
            'SHA-256 acompanha o conteúdo do arquivo')


bloco('8 pontos pendentes', b8)


# 9. Recusa: a função não aceita o que não é imagem e não sai do módulo (sem EE, sem rede, sem gravar).
def b9():
    ano, mes = 2001, 1
    cam = pendentes(ano)
    recusa('diárias não é lista de imagens', [object()] * 31, ano, mes, cam)
    recusa('diárias None', None, ano, mes, cam)
    fonte = open(os.path.join(AQUI, 'juntar_mes_v2.py'), encoding='utf-8').read()
    for proibido in ('import ee', 'from ee', 'Export', 'requests', 'urllib', 'subprocess', 'socket', "'w'", '"w"',
                     "'wb'", '"wb"', "'a'", 'os.remove', 'unlink', 'rmtree', 'SAB_V1/'):
        confere(proibido not in fonte, f'o módulo contém {proibido!r}')


bloco('9 sem Earth Engine e sem gravar', b9)

shutil.rmtree(TMP, ignore_errors=True)
confere(not os.path.exists(TMP), 'pasta temporária apagada')
print(f'RESULTADO: {"TUDO OK" if falhas == 0 else "FALHOU"} ({ok} OK, {falhas} FALHA)')
sys.exit(0 if falhas == 0 else 1)
