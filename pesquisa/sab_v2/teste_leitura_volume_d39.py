# [22/12/2026] Teste da leitura por partes, em arranjos, da lista congelada do D39 (leitura_volume_d39.py), escrito ANTES do
# código (regra 5), pelo "pode" do responsável de 22/12/2026 11:16:35 UTC, item (29): "ligar as quatro versões de volume no
# encadeamento, com a leitura por partes, aceito só com a mesma saída do encadeamento de hoje em dados sintéticos". O
# leitura_d39.montar de hoje é o gabarito: as mesmas linhas (diário, janela das automáticas, vento medido e insolação), na mesma
# ordem e com os mesmos números, o mesmo cadastro, as mesmas fichas e o mesmo rastro (lidos, recusados, não lidos, pontos que
# dependem de escolha e avisos; estes sem olhar a ordem, porque cada parte dá os seus).
#
# Contrato (leitura declarada, ⚠): ler(lista, raiz, regras_leitura, regras=None, ao_divergir='parar', arquivos_por_parte=300,
#   processos=1) → 'séries' e 'janela_das_automáticas' no formato do compacto_d39.compactar, 'vento' no do compactar_vento,
#   'insolação' {(rede, estação): Insolacao(dia, valor)} e as outras chaves do montar(). dividir(lista, arquivos_por_parte) → as
#   partes; juntar(partes, regras) → a saída única. Tabela(colunas) faz o papel dos dicionários do leitor.
# Sementes SÓ DE TESTE. Sem Earth Engine, sem rede, sem dado real; grava só em pasta temporária, que apaga.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_leitura_volume_d39.py  (saída 0 só se tudo passar)
#
# [22/12/2026, nota datada] Casos R1 a R5 acrescentados pelo "pode" do responsável de 22/12/2026 23:14:11 UTC ("Código da OM-1
# e da COD-1 (estações repetidas do GHCN-Daily)"), ANTES do código (regra 5). As regras novas entram nas regras de teste pelo
# T.regras_leitura_com() (REGRAS_LEITURA do teste_leitura_d39.py). O gabarito continua o montar(): a estação do GHCN-Daily e a
# que fica (INMET ou ANA) caem em partes diferentes, e a tabela 'repetidas_do_ghcnd' tem de sair igual.
#
# [23/12/2026, nota datada] Casos K1 a K4 acrescentados pelo "pode" do responsável de 23/12/2026 04:25:30 UTC ("Código das
# coordenadas corrigidas (Água Clara, 83615, LAT-4, e Itambacuri, 83490, LON-1)"), ANTES do código (regra 5). A chave nova
# 'coordenadas_corrigidas' entra nas regras de teste pelo T.regras_leitura_com() (REGRAS_LEITURA do teste_leitura_d39.py). O
# gabarito continua o montar(): a 83615, o posto 2052001 e a BR002052002 caem em partes diferentes.
import copy
import gzip
import json
import os
import random
import shutil
import sys
import zipfile
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import leitura_d39 as REF                                                             # noqa: E402
import teste_leitura_d39 as T                                                         # noqa: E402

SEMENTE = 161803398                                   # só de teste
RUINS = []


def diz(ident, p):
    print(f'{"FALHOU" if p else "PASSOU"}  [{ident}]' + (f'\n        {str(p)[:600]}' if p else ''), flush=True)
    if p:
        RUINS.append(ident)


def tenta(ident, f):
    try:
        p = f()
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    diz(ident, p)


def em_linhas(s):
    """A saída por partes no formato do montar()."""
    out = {k: v for k, v in s.items() if k not in ('séries', 'janela_das_automáticas', 'vento', 'insolação')}
    out['diario'] = [l for k, x in s['séries'].items() for l in K.linhas_da_serie(k, x)]
    out['janela_das_automáticas'] = [l for k, x in s['janela_das_automáticas'].items() for l in K.linhas_da_serie(k, x)]
    out['vento_medido'] = [l for k, x in s['vento'].items() for l in K.linhas_do_vento(k, x)]
    out['insolação'] = [{'estação': e, 'rede': r, 'data': date.fromordinal(d), 'insolação_h': v}
                        for (r, e), x in s['insolação'].items() for d, v in zip(x.dia.tolist(), x.valor.tolist())]
    return out


def diferenca(esp, obt):
    if set(esp) != set(obt):
        return f'chaves: {sorted(set(esp) ^ set(obt))}'
    for k in esp:
        a, b = esp[k], obt[k]
        if k in ('avisos', 'dependem_de_escolha'):
            a, b = sorted(map(str, a)), sorted(map(str, b))
        if a != b:
            i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            return f'{k}: {len(b)} em vez de {len(a)}; o {i}: {a[i:i + 1]} x {b[i:i + 1]}'
    return None


def confere(ident, lista, raiz, rl, regras=T.REGRAS, exige=None, **kw):
    def f():
        import leitura_volume_d39 as V
        ent = copy.deepcopy((lista, rl, regras))
        esp = REF.montar(lista, raiz, rl, regras=regras, **kw)
        for por, proc in ((1, 1), (3, 1), (300, 1), (2, 3)):
            obt = V.ler(lista, raiz, rl, regras=regras, arquivos_por_parte=por, processos=proc, **kw)
            p = diferenca(esp, em_linhas(obt))
            if p:
                return f'{por} arquivo(s) por parte, {proc} processo(s): {p}'
        if (lista, rl, regras) != ent:
            return 'a entrada mudou'
        return exige(esp) if exige else None
    tenta(ident, f)


def grande(raiz, lista, inv):
    """Mais arquivos de cada rede, com repetição, conflito, arquivo ruim e troca de metadado."""
    rng = random.Random(SEMENTE)
    dia0 = date(1961, 1, 1).toordinal()
    n = date(2026, 12, 31).toordinal() - dia0 + 1
    with open(inv, 'a', encoding='utf-8') as f:
        for i in range(9):
            val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
            q = np.random.default_rng(SEMENTE + i).choice(n, 300, replace=False)
            val[q], st[q] = np.arange(300), q % 4
            arq = f'd17/postos/20{i:05d}.npz'
            np.savez_compressed(os.path.join(raiz, arq), val=val, st=st)
            with open(os.path.join(raiz, arq), 'rb') as g:
                T.acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', arq, g.read())
            if i != 4:                                                                # um sem linha no inventário
                f.write(f'20{i:05d},{"BAHIA" if i % 2 else ""},Nordeste,{-11 - i / 7},{-41.5 - i / 3},ANA,ANA,1970,,True,1,1\n')
    T.acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', 'd17/postos/ruim.npz', open(os.path.join(raiz, lista[0]['arquivo']),
                                                                                       'rb').read()[:0] + _npz_curto())
    os.makedirs(os.path.join(raiz, 'outra', 'postos'))                               # o mesmo posto noutra pasta, com um dia a mais
    val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
    val[:5], st[:5] = [123, 0, 11, 7, 8], [1, 2, 0, 1, 1]                             # 03/01/1961: 1,1 em vez de 1,0
    np.savez_compressed(os.path.join(raiz, 'outra', 'postos', '1036003.npz'), val=val, st=st)
    T.acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', 'outra/postos/1036003.npz',
                 open(os.path.join(raiz, 'outra', 'postos', '1036003.npz'), 'rb').read())
    for i in range(7):
        T.acrescenta(raiz, lista, 'ANA telemétricas 2026', f'v19r/ana_t/7{i}.json',
                     json.dumps({f'2026-02-{d:02d}': round(rng.uniform(0, 9), 1) for d in range(1, 9)}).encode()
                     if i != 3 else b'[1, 2]')
    for i in range(8):
        linhas = ''.join(f'BR0000{i:05d},{(date(1990, 1, 1) + timedelta(days=d)):%Y%m%d},{e},{rng.randrange(400)},'
                         f'{rng.choice(["", "", "", "P"])},{rng.choice(["", "", "", "G"])},X,\n'
                         for d in range(20) for e in ('PRCP', 'TMAX', 'TMIN') if rng.random() > 0.2)
        T.acrescenta(raiz, lista, 'GHCN-Daily', f'ghcnd/BR0000{i:05d}.csv.gz', gzip.compress(linhas.encode()))
    cab = T.conv_csv().decode('latin1').split('\n')
    k = next(i for i, l in enumerate(cab) if l.startswith('Data Medicao'))

    def bd(cod, ini, quantos, muda=None):
        c = [l.replace('83997', cod) for l in cab[:k + 1]]
        if muda:
            c = [l.replace('Latitude: -30.5', f'Latitude: {muda}') for l in c]
        for d in range(quantos):
            v = [str(round(rng.uniform(0, 30), 1)) if rng.random() > 0.2 else 'null' for _ in range(9)]
            c.append(';'.join([(ini + timedelta(days=d)).isoformat()] + v) + ';')
        return '\n'.join(c).encode('latin1')
    a = bd('83001', date(1970, 1, 1), 40)
    membros = [('dados_83001_D_a.csv', a), ('dados_83001_D_b.csv', a),                 # a mesma série duas vezes
               ('dados_83002_D_a.csv', bd('83002', date(1970, 1, 1), 40)),
               ('dados_83002_D_b.csv', bd('83002', date(1970, 1, 20), 40, '-29.0')),   # valores e metadado diferentes
               ('dados_83003_M_a.csv', b'mensal')]
    T.regrava(raiz, lista, T.BDMEP, T.zip_bytes([('dados_83997_D_x.csv', T.conv_csv())] + membros))
    _, b, *_ = T.horas_auto()
    for ano, troca in ((2002, None), (2003, b'ALTITUDE:;1200,00'), (2004, b'ALTITUDE:;1204,00')):
        m = []
        for e in ('A001', 'A002', 'A003'):
            hs = [(date(ano, 1, 1) + timedelta(days=q),) + x[1:2] + (round(rng.uniform(0, 5), 1),) + x[3:]
                  for q in range(3) for x in b if rng.random() > 0.03]
            c = T.auto_csv(True, hs).replace(b'CODIGO (WMO):;A001', b'CODIGO (WMO):;' + e.encode())
            m.append((T.NOME01.replace('A001', e).replace('2001', str(ano)), c.replace(b'ALTITUDE:;1160,96', troca) if troca else c))
        rede = 'INMET automáticas 2026 até 30/11' if ano == 2004 else 'INMET automáticas 2000-2025'
        T.acrescenta(raiz, lista, rede, f'INMET_automaticas_{ano}.zip', T.zip_bytes(m))
        if ano == 2002:                                                               # o mesmo ano outra vez, com horas diferentes
            m[0] = (m[0][0], m[0][1].replace(b';28,5;', b';29,5;', 3))
            T.acrescenta(raiz, lista, rede, 'INMET_automaticas_2002_b.zip', T.zip_bytes(m))


def _npz_curto():
    import io
    b = io.BytesIO()
    np.savez_compressed(b, val=np.zeros(5, np.int16), st=np.zeros(5, np.int8))
    return b.getvalue()


def com_ghcnd(raiz, inv, linhas=(), **mais):
    cam = T.ghcnd_stations(raiz, [T.linha_ghcnd('BR000047002', -25.4, -52.0, 812.5)]
                           + [T.linha_ghcnd(f'BR0000{i:05d}', -5.0 - i, -45.0 - i / 9, -999.9 if i == 2 else 30.0 * i)
                              for i in range(7)] + list(linhas))
    rl = T.regras_leitura_com(inv, **mais)
    rl['cadastros_fora_da_lista'][T.GHCN_D] = {'caminho': cam, 'sha256': T.sha(cam)}
    return rl


def parte_iguais():
    raiz, lista, inv = T.preparar()
    try:
        confere('L1 os arquivos do teste de hoje', lista, raiz, com_ghcnd(raiz, inv))
        confere('L2 sem o ghcnd-stations.txt, sem as escolhas da q_flag e da altura do anemômetro', lista, raiz,
                T.regras_leitura_com(inv, ghcnd_q_flag=None, **{'altura_do_anemômetro_da_ficha_m': {}}))
        confere('L3 sem `regras`: a região e a contagem dos dias', lista, raiz, com_ghcnd(raiz, inv), regras=None)
        confere('L4 sem nomes de rede: nada lido', lista, raiz, {'nome_da_rede': {}})
        confere('L5 lista vazia', [], raiz, com_ghcnd(raiz, inv))
        grande(raiz, lista, inv)

        def tem(s):
            av = ' '.join(s['avisos'])
            faltam = [x for x in ('linha repetida com valores diferentes', 'hora repetida', 'horas repetidas', 'troca registrada',
                                  'metadado diferente entre arquivos da mesma estação INMET convencional', 'sem linha no inventário',
                                  'velocidade medida repetida', 'sem UF') if x not in av]
            return f'o caso não exerce: {faltam}' if faltam or len(s['não_lidos']) < 3 or len(s['diario']) < 3000 else None
        rl = com_ghcnd(raiz, inv, **{'tolerância_da_troca_de_metadado': {'distância_km': 1.0, 'altitude_m': 10.0}})
        confere('L6 muitos arquivos, com repetição, conflito, arquivo ruim e troca de metadado', lista, raiz, rl, exige=tem)
        confere('L7 valores com q_flag e m_flag mantidos, passo na ficha, sem tolerância', lista, raiz,
                com_ghcnd(raiz, inv, ghcnd_q_flag='manter', ghcnd_m_flag='manter', passo_da_ficha={(T.INMET_A, T.RS): 1.0}))
        emb = copy.deepcopy(lista)
        random.Random(SEMENTE).shuffle(emb)
        confere('L8 a lista noutra ordem', emb, raiz, rl)
        ruim = copy.deepcopy(lista)
        for i in (0, 4, 9, 15, 30):
            ruim[i]['sha256'] = '0' * 64
        ruim.append(dict(ruim[-1], arquivo='nao_existe.csv.gz', rede='GHCN-Daily'))
        rl2 = copy.deepcopy(rl)
        rl2['cadastros_fora_da_lista'][T.GHCN_D]['sha256'] = '1' * 64
        confere('L9 SHA-256 errado, com "registrar": os mesmos recusados', ruim, raiz, rl2, ao_divergir='registrar')

        def para():
            import leitura_volume_d39 as V
            for proc in (1, 3):
                try:
                    V.ler(ruim, raiz, rl, regras=T.REGRAS, arquivos_por_parte=2, processos=proc)
                    return 'não parou'
                except REF.ErroSHA256:
                    pass
        tenta('L10 SHA-256 errado, com "parar": ErroSHA256, com um ou mais processos', para)

        def divide():
            import leitura_volume_d39 as V
            ps = V.dividir(lista, 2)
            if sorted(l['arquivo'] for p in ps for l in p) != sorted(l['arquivo'] for l in lista):
                return 'as partes não têm os arquivos da lista, uma vez cada'
            onde = {l['arquivo']: i for i, p in enumerate(ps) for l in p}
            if len({i for a, i in onde.items() if 'automaticas' in a}) != 1 or onde['outra/postos/1036003.npz'] != \
                    onde['d17/postos/1036003.npz'] or len({i for a, i in onde.items() if a.startswith('v19r')}) != 1:
                return f'estação em mais de uma parte: {onde}'
            return None if len(ps) >= 12 else f'{len(ps)} partes'
        tenta('L11 divisão: cada arquivo uma vez; as automáticas, as telemétricas e o mesmo posto na mesma parte', divide)

        def junta():
            import leitura_volume_d39 as V
            p = V.ler([l for l in lista if l['rede'] == 'GHCN-Daily'], raiz, rl, regras=T.REGRAS)
            try:
                V.juntar([p, p], T.REGRAS)
            except ValueError:
                return None
            return 'a mesma estação em duas partes passou'
        tenta('L12 a mesma estação em duas partes: ValueError, sem escolher', junta)
    finally:
        shutil.rmtree(raiz)


# [22/12/2026] OM-1 e COD-1: (estação do GHCN-Daily, latitude, longitude, número da OMM). 83001 e 83002 são convencionais do
# INMET do grande() (a 83003 só tem o arquivo mensal); 2000001, 2000005 e 2000004 são postos dele (o 2000004, sem inventário).
REPETIDAS = [('BRM00083001', -30.6, -53.25, '83001'), ('BR0D5-0001A', -29.0, -53.25, '83002'), ('BR0D5-0002A', -29.0, -53.0, '83003'),
             ('BR002000001', -11.2, -41.8, ''), ('BR002000004', -12.0, -43.0, ''), ('BR002000005', -11.7, -43.2, '83997'),
             ('BR002000009', -12.0, -44.0, '')]
PARES = [('BR002000001', 'COD-1', '2000001'), ('BR002000004', 'COD-1', '2000004'), ('BR002000005', 'OM-1', '83997'),
         ('BR002000005', 'COD-1', '2000005'), ('BR0D5-0001A', 'OM-1', '83002'), ('BRM00083001', 'OM-1', '83001')]


def repetidas(raiz, lista, inv, **mais):
    for ident, *_ in REPETIDAS:
        T.acrescenta(raiz, lista, 'GHCN-Daily', f'ghcnd/{ident}.csv.gz', T.ghcnd_csv(ident, T.SERIE_REP))
    return com_ghcnd(raiz, inv, [T.linha_ghcnd(i, la, lo, 100.0, wmo=w) for i, la, lo, w in REPETIDAS],
                     **{'tolerância_da_troca_de_metadado': {'distância_km': 1.0, 'altitude_m': 10.0}, **mais})


def parte_repetidas():
    raiz, lista, inv = T.preparar()
    try:
        grande(raiz, lista, inv)
        rl = repetidas(raiz, lista, inv)

        def tabela(s):
            got = [(x['estação'], x['regra'], x['estação_do_par']) for x in s['repetidas_do_ghcnd']]
            sem = [x['estação'] for x in s['repetidas_do_ghcnd'] if x['distância_km'] is None]
            if got != PARES or sem != ['BR002000004']:
                return f'{got}; sem distância: {sem}'
            dias = {e: {v for (d, v) in T.linhas_de(s, e)} for e, *_ in REPETIDAS}
            esp = {e: set() if e in ('BRM00083001', 'BR002000005') else {T.TX, T.TN} for e, *_ in REPETIDAS}
            esp['BR0D5-0001A'], esp['BR0D5-0002A'], esp['BR002000009'] = {T.P}, {T.P, T.TX, T.TN}, {T.P, T.TX, T.TN}
            return None if dias == esp else f'{dias}'
        confere('R1 OM-1 e COD-1: a estação e o par em partes diferentes; a mesma tabela e as mesmas linhas', lista, raiz, rl, exige=tabela)
        emb = copy.deepcopy(lista)
        random.Random(SEMENTE).shuffle(emb)
        confere('R2 o mesmo com a lista noutra ordem', emb, raiz, rl, exige=tabela)
        rl2 = copy.deepcopy(rl)
        rl2['cadastros_fora_da_lista'][T.GHCN_D]['sha256'] = '1' * 64
        confere('R3 ghcnd-stations.txt recusado, com "registrar": só a COD-1, sem distância', lista, raiz, rl2, ao_divergir='registrar',
                exige=lambda s: None if [(x['estação'], x['regra'], x['distância_km']) for x in s['repetidas_do_ghcnd']]
                == [(e, r, None) for e, r, _ in PARES if r == 'COD-1'] else str(s['repetidas_do_ghcnd']))

        def junta():
            import leitura_volume_d39 as V
            so = [l for l in lista if l['arquivo'] in ('ghcnd/BRM00083001.csv.gz', T.BDMEP)]
            ps = [V._le_parte((q, raiz, rl, T.REGRAS, 'parar', REF.repetidas_do_ghcnd(so, raiz, rl))) for q in V.dividir(so)]
            g = next(q for q in ps if q['repetidas_do_ghcnd'])
            if g['séries'] or g['cadastro']:
                return 'a estação que perdeu tudo ficou nas séries ou no cadastro'
            try:
                V.juntar([g, g], T.REGRAS)
            except ValueError:
                return None
            return 'a mesma estação repetida em duas partes passou'
        tenta('R4 a mesma estação repetida em duas partes, sem nenhuma série: ValueError, sem escolher', junta)

        def rodada():
            import encadeamento_d39 as E
            import encadeamento_volume_d39 as EV
            import leitura_volume_d39 as V
            import teste_encadeamento_volume_d39 as TE
            r = copy.deepcopy(TE.REGRAS)
            r['tamanho_mínimo']['dias_mínimos_no_ano'] = {365: 3, 366: 3}
            r['concorrentes'][2]['método'], r['concorrentes'][3]['método'] = 'IDW', 'ADW'
            a, b = REF.montar(lista, raiz, rl, regras=r), V.ler(lista, raiz, rl, regras=r, arquivos_por_parte=3, processos=2)
            for x in (a, b):
                x['coordenadas'] = [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0}
                                    for c in x['cadastro']]
                x['guardada'] = {'guardados': [{'estações': ['2000002']}]}
            esp, obt = E.fase1(a, r), EV.fase1(b, r, processos=2)
            p = TE.diferenca(esp, TE.em_linhas(obt), 2)
            if p or esp['estado'] != 'completo':
                return p or esp['parada']
            usadas = {(c['rede'], c['estação'], v) for c in b['cadastro'] for v in c['dias_com_valor_por_ano']}
            for e, v in (('BRM00083001', None), ('BR002000005', None), ('BR002000001', T.P)):
                if any(k[1] == e and v in (None, k[2]) for k in list(b['séries']) + list(usadas)):
                    return f'{e} ainda entra'
            fora = ('BRM00083001', 'BR002000005')
            return next((f'{e} aparece na etapa {n}' for n, et in obt['etapas'].items() for e in fora if e in repr(et)), None)
        tenta('R5 da leitura por partes até a decisão: a estação que saiu não é vizinha nem par, e a rodada não para', rodada)
    finally:
        shutil.rmtree(raiz)


# [23/12/2026] coordenadas corrigidas: LAT-4 (83615) e LON-1 (83490), com os postos 2052001 e 1841014 e a BR002052002
def corrigidas(raiz, lista, inv, **mais):
    d0 = date(1961, 1, 1).toordinal()
    n = date(2026, 12, 31).toordinal() - d0 + 1
    with zipfile.ZipFile(os.path.join(raiz, T.BDMEP)) as z:
        membros = [(m, z.read(m)) for m in z.namelist()]
    T.regrava(raiz, lista, T.BDMEP, T.zip_bytes(membros + [(f'dados_{c}_D_x.csv', T.bdmep_est(c, la, lo, al, T.CHUVA_COR))
                                                           for c, la, lo, al in (T.AGUA, T.ITAM)]))
    for cod, lat, lon, uf, op in T.POSTOS_COR:
        val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
        for d, v in T.CHUVA_COR:
            val[d.toordinal() - d0], st[d.toordinal() - d0] = round(v * 10), 1
        np.savez_compressed(os.path.join(raiz, 'd17', 'postos', f'{cod}.npz'), val=val, st=st)
        with open(os.path.join(raiz, 'd17', 'postos', f'{cod}.npz'), 'rb') as g:
            T.acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', f'd17/postos/{cod}.npz', g.read())
        with open(inv, 'a', encoding='utf-8') as f:
            f.write(f'{cod},{uf},X,{lat},{lon},{op},{op},1970,,True,1,1\n')
    T.acrescenta(raiz, lista, 'GHCN-Daily', 'ghcnd/BR002052002.csv.gz', T.ghcnd_csv('BR002052002', T.SERIE_REP))
    return com_ghcnd(raiz, inv, [T.linha_ghcnd('BR002052002', -20.45, -52.883, 100.0, wmo='83615')], **mais)


def parte_coordenadas():
    raiz, lista, inv = T.preparar()
    try:
        grande(raiz, lista, inv)
        rl = corrigidas(raiz, lista, inv, **{'tolerância_da_troca_de_metadado': {'distância_km': 1.0, 'altitude_m': 10.0}})

        def tabela(s):
            got = [(x['estação'], x['latitude'], x['longitude'], round(x['distância_km'], 1)) for x in s['coordenadas_corrigidas']]
            if got != [('83490', -18.0167, -41.70, 71.9), ('83615', -20.45, -52.8833, 222.6)]:
                return f'{got}'
            par = next(x for x in s['repetidas_do_ghcnd'] if x['estação'] == 'BR002052002')
            return None if round(par['distância_km'], 2) == 0.03 else f'{par}'
        confere('K1 coordenadas corrigidas: a estação e o par em partes diferentes; a mesma tabela e as mesmas linhas',
                lista, raiz, rl, exige=tabela)
        emb = copy.deepcopy(lista)
        random.Random(SEMENTE).shuffle(emb)
        confere('K2 o mesmo com a lista noutra ordem', emb, raiz, rl, exige=tabela)
        rl2 = copy.deepcopy(rl)
        rl2.pop('coordenadas_corrigidas')
        confere('K3 sem a chave: nada corrigido e o mesmo rastro', lista, raiz, rl2,
                exige=lambda s: None if s['coordenadas_corrigidas'] == [] and
                any('coordenadas_corrigidas' in d['item'] for d in s['dependem_de_escolha']) else 'corrigiu ou sem o depende')

        def rodada():
            import encadeamento_d39 as E
            import encadeamento_volume_d39 as EV
            import leitura_volume_d39 as V
            import teste_encadeamento_volume_d39 as TE
            r = copy.deepcopy(TE.REGRAS)
            r['tamanho_mínimo']['dias_mínimos_no_ano'] = {365: 3, 366: 3}
            r['concorrentes'][2]['método'], r['concorrentes'][3]['método'] = 'IDW', 'ADW'
            a, b = REF.montar(lista, raiz, rl, regras=r), V.ler(lista, raiz, rl, regras=r, arquivos_por_parte=3, processos=2)
            for x in (a, b):
                x['coordenadas'] = [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True,
                                     'distância_à_divisa_km': 0.0} for c in x['cadastro']]
                x['guardada'] = {'guardados': [{'estações': ['2000002']}]}
            esp, obt = E.fase1(a, r), EV.fase1(b, r, processos=2)
            p = TE.diferenca(esp, TE.em_linhas(obt), 2)
            if p or esp['estado'] != 'completo':
                return p or esp['parada']
            ret = {(x['rede'], x['estação']) for x in esp['etapas']['duplicatas']['séries_retiradas']}
            faltam = [(T.ANA_C, c) for c in ('2052001', '1841014') if (T.ANA_C, c) not in ret]
            return f'o posto repetido não saiu: {faltam}; {ret}' if faltam else None
        tenta('K4 da leitura por partes até a decisão: os postos 2052001 e 1841014 saem como duplicata (não são vizinhas) e a '
              'rodada não para', rodada)
    finally:
        shutil.rmtree(raiz)


# [23/12/2026] AI-1 (nº 323): o posto e a convencional caem em partes diferentes; a retirada é no juntar()
def do_inmet(raiz, lista, inv):
    """Ao lado das coordenadas corrigidas: 2052003 (a 5 km do ponto novo da 83615, mesmas datas: perde tudo), 2052004 (idem,
    com 30 dias a mais: sobram) e 1841099 (a 5 km do ponto novo da 83490, 2 das 9 datas em comum)."""
    d0 = date(1961, 1, 1).toordinal()
    n = date(2026, 12, 31).toordinal() - d0 + 1
    mais = [(date(1990, 1, 1) + timedelta(days=i), 1.0) for i in range(30)]
    for cod, lat, lon, dias in (('2052003', -20.495, -52.8833, T.CHUVA_COR), ('2052004', -20.405, -52.8833, T.CHUVA_COR + mais),
                                ('1841099', -18.0617, -41.70, T.CHUVA_COR[:2] + mais[:7])):
        val, st = np.full(n, -1, np.int16), np.zeros(n, np.int8)
        for d, v in dias:
            val[d.toordinal() - d0], st[d.toordinal() - d0] = round(v * 10), 1
        np.savez_compressed(os.path.join(raiz, 'd17', 'postos', f'{cod}.npz'), val=val, st=st)
        with open(os.path.join(raiz, 'd17', 'postos', f'{cod}.npz'), 'rb') as g:
            T.acrescenta(raiz, lista, 'ANA Hidroweb (pluviômetros)', f'd17/postos/{cod}.npz', g.read())
        with open(inv, 'a', encoding='utf-8') as f:
            f.write(f'{cod},MATO GROSSO DO SUL,X,{lat},{lon},INMET,INMET,1970,,True,1,1\n')


def parte_do_inmet():
    raiz, lista, inv = T.preparar()
    try:
        grande(raiz, lista, inv)
        do_inmet(raiz, lista, inv)
        rl = corrigidas(raiz, lista, inv, **{'tolerância_da_troca_de_metadado': {'distância_km': 1.0, 'altitude_m': 10.0}})

        def tabela(s):
            x = {r['posto']: (r['faixa'], r['dias_retirados'], r['dias_que_ficam']) for r in s['postos_da_ANA_do_INMET']}
            esp = {'2052003': ('de 1 a 10 km', 400, 0), '2052004': ('de 1 a 10 km', 400, 30), '1841099': ('de 1 a 10 km', 2, 7),
                   '2052001': ('até 1 km', 0, 400), '1841014': ('até 1 km', 0, 400)}
            falta = {k: (v, x.get(k)) for k, v in esp.items() if x.get(k) != v}
            if falta:
                return f'{falta}'
            tem = [l for l in s['diario'] if l['rede'] == T.ANA_C and l['estação'] == '2052003']
            return None if not tem else f'{len(tem)} linhas do 2052003'
        confere('M1 AI-1: a mesma tabela, as mesmas linhas e os mesmos dias por ano, com o posto e a convencional em partes '
                'diferentes', lista, raiz, rl, exige=tabela)
        emb = copy.deepcopy(lista)
        random.Random(SEMENTE).shuffle(emb)
        confere('M2 o mesmo com a lista noutra ordem', emb, raiz, rl, exige=tabela)
        rl2 = copy.deepcopy(rl)
        rl2.pop('postos_da_ANA_operados_pelo_INMET')
        confere('M3 sem a chave: nada retirado e o mesmo rastro', lista, raiz, rl2,
                exige=lambda s: None if s['postos_da_ANA_do_INMET'] == [] and
                any('AI-1' in d['item'] for d in s['dependem_de_escolha']) else 'retirou ou sem o depende')
        confere('M4 sem o raio da Terra no `regras`: o mesmo rastro', lista, raiz, rl, regras=None,
                exige=lambda s: None if s['postos_da_ANA_do_INMET'] == [] and
                any('AI-1' in d['item'] for d in s['dependem_de_escolha']) else 'retirou ou sem o depende')

        def rodada():
            import encadeamento_d39 as E
            import encadeamento_volume_d39 as EV
            import leitura_volume_d39 as V
            import teste_encadeamento_volume_d39 as TE
            r = copy.deepcopy(TE.REGRAS)
            r['tamanho_mínimo']['dias_mínimos_no_ano'] = {365: 3, 366: 3}
            r['concorrentes'][2]['método'], r['concorrentes'][3]['método'] = 'IDW', 'ADW'
            a, b = REF.montar(lista, raiz, rl, regras=r), V.ler(lista, raiz, rl, regras=r, arquivos_por_parte=3, processos=2)
            for x in (a, b):
                x['coordenadas'] = [{'estação': c['estação'], 'rede': c['rede'], 'dentro_do_brasil': True,
                                     'distância_à_divisa_km': 0.0} for c in x['cadastro']]
                x['guardada'] = {'guardados': [{'estações': ['2000002', '2052003', '2052004']}]}
            esp, obt = E.fase1(a, r), EV.fase1(b, r, processos=2)
            p = TE.diferenca(esp, TE.em_linhas(obt), 2)
            if p or esp['estado'] != 'completo':
                return p or esp['parada']
            got = esp['etapas'].get('guardadas_sem_dia_pela_AI-1')
            return None if got == [(T.ANA_C, '2052003')] else f'{got}'
        tenta('M5 da leitura por partes até a decisão: o guardado que perdeu tudo sai da rede guardada e a rodada não para', rodada)
    finally:
        shutil.rmtree(raiz)


def parte_tabela():
    def f():
        import leitura_volume_d39 as V
        rng = random.Random(SEMENTE)
        t, d = V.Tabela(), {}
        for _ in range(30000):
            k = (rng.choice('ABC'), 'R', date(rng.choice([1899, 1960, 2000, 2001]), 1, 1) + timedelta(days=rng.randrange(366)),
                 rng.choice('xy'))
            q = rng.random()
            if q < 0.6:
                v = (rng.uniform(-9, 9), rng.choice([None, 0, 1, 7]), rng.choice([None, 0, 24]))
                t[k] = v
                d[k] = v
            elif k in d and q < 0.8:
                del d[k]
                del t[k]
            if (k in t) != (k in d) or t.get(k) != d.get(k):
                return f'{k}: {t.get(k)} x {d.get(k)}'
        if len(t) != len(d) or dict(t.items()) != d:
            return 'items() ou len() diferente'
        try:
            del t[('Z', 'R', date(2000, 1, 1), 'x')]
            return 'apagou o que não existe'
        except KeyError:
            pass
        s = t.series(K.Serie)
        esp = K.compactar([{'estação': k[0], 'rede': k[1], 'data': k[2], 'variável': k[3], 'valor': v[0], 'status_ana': v[1],
                            'horas_com_dado': v[2]} for k, v in d.items()])
        if set(s) != set(esp) or any(a.tobytes() != b.tobytes() or a.dtype != b.dtype for k in s for a, b in zip(s[k], esp[k])):
            return 'series() diferente do compactar()'
        return None if list(s) == sorted(s, key=lambda k: tuple(x.encode() for x in k)) else 'ordem das séries'
    tenta('T1 a Tabela se comporta como o dicionário e dá as mesmas séries do compactar()', f)

    def g():
        import tracemalloc
        import leitura_volume_d39 as V
        dias = [date(1981, 1, 1) + timedelta(days=i) for i in range(20 * 365)]
        tracemalloc.start()
        t = V.Tabela()
        for d in dias:
            t[('A', 'R', d, 'x')] = (1.5, 1, None)
        porlinha = tracemalloc.get_traced_memory()[0] / len(dias)
        tracemalloc.stop()
        print(f'        {porlinha:.1f} bytes por linha')
        return None if porlinha < 20 else f'{porlinha:.1f} bytes por linha'
    tenta('T2 memória: menos de 20 bytes por linha', g)


def main():
    parte_tabela()
    parte_iguais()
    parte_repetidas()
    parte_coordenadas()
    parte_do_inmet()
    print(f'RESULTADO: {"PASSOU" if not RUINS else f"NÃO PASSOU: {len(RUINS)} caso(s)"}')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
