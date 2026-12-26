"""Teste do programa da fase 1 do D39 (programa_fase1_d39.py), escrito ANTES do código (regra 5). Dados sintéticos: os arquivos
do teste_leitura_d39.py / teste_leitura_volume_d39.py (P0) e a rede do teste_etapas_fase1_d39.py (P1 a P8).
Sem Earth Engine, sem rede, sem dado real; grava só em pastas temporárias, apagadas ao fim.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_programa_fase1_d39.py"""
import contextlib
import copy
from datetime import date
import csv
import hashlib
import io
import os
import pickle
import shutil
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import anomalia_d39 as AN                                                             # noqa: E402
import duas_etapas_d39 as DE                                                          # noqa: E402
import compacto_d39 as K                                                              # noqa: E402
import decidir_volume_d39 as DEC                                                      # noqa: E402
import encadeamento_volume_d39 as V                                                   # noqa: E402
import leitura_d39 as REF                                                             # noqa: E402
import leitura_volume_d39 as LV                                                       # noqa: E402
import programa_fase1_d39 as PG                                                       # noqa: E402
import teste_etapas_fase1_d39 as TF                                                   # noqa: E402
import teste_leitura_d39 as T                                                         # noqa: E402
import teste_leitura_volume_d39 as TV                                                 # noqa: E402
import regras_producao_d39 as RG                                                      # noqa: E402
import numpy as np                                                                    # noqa: E402
CP = K

FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:700])


def sem_avisos(d):
    return {k: v for k, v in d.items() if k != 'avisos'}


def arquivos_grandes():
    raiz, lista, inv = T.preparar()
    TV.grande(raiz, lista, inv)
    return raiz, lista, TV.com_ghcnd(raiz, inv)


def manifesto(pasta):
    with open(os.path.join(pasta, PG.MANIFESTO), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------------------------------------- P0
def t_p0():
    raiz, lista, rl = arquivos_grandes()
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        ent = copy.deepcopy((lista, rl))
        esp = LV.ler(lista, raiz, rl, regras=T.REGRAS)
        obt = PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
        p = TV.diferenca(sem_avisos(TV.em_linhas(esp)), sem_avisos(TV.em_linhas(obt)))
        confere('P0 dividida por estação = leitura inteira', not p, p)
        confere('P0: a entrada não muda', (lista, rl) == ent)
        deriv = [x for x in manifesto(pasta) if x['parte'].startswith('P0 leitura')]
        confere('P0: várias partes, cada uma no manifesto com o SHA-256', len(deriv) >= 5
                and all(len(x['sha256']) == 64 for x in deriv), [x['parte'] for x in deriv])
        zips = [os.path.join(a, n) for a, _d, ns in os.walk(os.path.join(pasta, 'derivados')) for n in ns]
        bd = [z for z in zips if 'BDMEP' in z]
        confere('P0: o ZIP do BDMEP foi dividido em 3', len(bd) == 3, zips)
        estacoes = []
        for z in bd:
            with zipfile.ZipFile(z) as f:
                estacoes.append({n.split('_')[1] for n in f.namelist() if n.startswith('dados_') and '_D_' in n})
        confere('P0: cada estação do BDMEP numa parte só', not (estacoes[0] & estacoes[1] or estacoes[0] & estacoes[2]
                                                                or estacoes[1] & estacoes[2]), estacoes)
        # retomada: roda de novo e nada é refeito
        n = len(manifesto(pasta))
        chamadas = []
        real = REF.montar
        REF.montar = lambda *a, **k: (chamadas.append(1), real(*a, **k))[1]
        try:
            de_novo = PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
        finally:
            REF.montar = real
        confere('P0 retomada: nenhuma parte relida e nada novo no manifesto', not chamadas and len(manifesto(pasta)) == n,
                (len(chamadas), len(manifesto(pasta)) - n))
        confere('P0 retomada: a mesma saída', not TV.diferenca(sem_avisos(TV.em_linhas(obt)), sem_avisos(TV.em_linhas(de_novo))))
        # uma saída estragada é refeita
        alvo = next(x for x in manifesto(pasta) if x['parte'].startswith('P0 leitura'))
        with open(os.path.join(pasta, alvo['arquivo']), 'ab') as f:
            f.write(b'x')
        PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
        confere('P0: saída com SHA-256 errado é refeita', len(manifesto(pasta)) == n + 1
                and manifesto(pasta)[-1]['parte'] == alvo['parte'], manifesto(pasta)[n:])
        # mudou o código: tudo refeito
        real_cod = PG.conta_sha
        PG.conta_sha = lambda: 'outro código'
        try:
            PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
        finally:
            PG.conta_sha = real_cod
        confere('P0: código diferente refaz as partes', len(manifesto(pasta)) >= n + 1 + len(deriv), len(manifesto(pasta)) - n)
        # arquivo original mudado: para
        with open(os.path.join(raiz, lista[0]['arquivo']), 'ab') as f:
            f.write(b'x')
        try:
            PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
            confere('P0: arquivo original com SHA-256 errado para', False, 'sem erro')
        except REF.ErroSHA256:
            confere('P0: arquivo original com SHA-256 errado para', True)
    finally:
        shutil.rmtree(raiz)
        shutil.rmtree(pasta)


# ---------------------------------------------------------------------------------------------- P1 a P8
def leitura_e_extras():
    ent = TF.base()
    ev = TF.volume(ent)
    leitura = {'cadastro': ev['cadastro'], 'séries': ev['séries'], 'vento': ev.get('vento'),
               'janela_das_automáticas': ev.get('janela_das_automáticas')}
    extras = {k: v for k, v in ev.items() if k not in leitura}
    return leitura, extras, ev


def camadas_de(leitura):
    """{(rede, estação): camada}: GHCN-Daily 'B' e o resto 'A' (como a tabela, nos casos do teste)."""
    return {(c['rede'], c['estação']): 'B' if c['rede'] == 'GHCN-Daily' else 'A' for c in leitura['cadastro']}


def entrada(fonte):
    return {'fonte': fonte, 'situação': 'entra', 'regiões_fora': [], 'climas_fora': []}


def aprova_tudo(leitura):
    """A decisão das camadas que aprova toda fonte de camada B em toda parte (as séries ficam as mesmas)."""
    b = sorted({k[:2] for k in leitura['séries'] if k[0] == 'GHCN-Daily'})
    variáveis = sorted({k[2] for k in leitura['séries'] if k[0] == 'GHCN-Daily'})
    for c in leitura['cadastro']:
        c['região'] = c.get('região') or 'Sul'
    return {'decisão': [{'variável': v, 'situação': 'uma só aprovada', 'entram': [entrada('GHCN-Daily · B')]}
                        for v in variáveis], 'climas': {x: 'Cfa' for x in b}}


def rodar(leitura, extras, regras, pasta, **kw):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        r = PG.depois_da_leitura(leitura, extras, regras, pasta, **kw)
    return r, saida.getvalue()


def t_p1_a_p8():
    leitura, extras, ev = leitura_e_extras()
    inteira = V.fase1(copy.deepcopy(ev), TF.REGRAS, completa=True)
    confere('gabarito: o encadeamento completa', inteira['estado'] == 'completo', inteira['parada'])
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    pasta = tempfile.mkdtemp(prefix='fase1_')
    nomes = sorted({c['nome'] for c in TF.REGRAS['concorrentes']} - {'referência'})
    obrig = {v: tuple(c['nome'] for c in TF.REGRAS['concorrentes'] if c['variável'] == v and c['nome'] != 'referência')
             for v in {c['variável'] for c in TF.REGRAS['concorrentes']}}
    real, sem_cod = PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO
    try:
        # com a lista do protocolo, a P8 para e diz o que falta; a P7c roda
        r, texto = rodar(leitura, extras, TF.REGRAS, pasta)
        confere('P8: para quando falta concorrente do protocolo', r['quadros'] == {} and
                any('falta' in p and 'krigagem' in p for p in r['paradas']), r['paradas'])
        confere('P7: variável com concorrente faltando não é calculada nem gravada (antes de qualquer resultado)',
                not any(x['parte'].startswith('P7') for x in manifesto(pasta)), [x['parte'] for x in manifesto(pasta)])
        confere('P7: a parada diz o que falta', any('falta' in p for p in r['paradas']))
        confere('nada de RMSE nem de erros na tela', 'RMSE' not in texto and 'erro' not in texto.lower().replace('erros de fora', ''),
                texto)
        # com a lista trocada só no teste, a P8 dá o mesmo quadro do encadeamento inteiro
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = obrig, {}
        n = len(manifesto(pasta))
        r, _t = rodar(leitura, extras, TF.REGRAS, pasta)
        esperado = inteira['etapas']['decidir']
        obtido = [x for q in r['quadros'].values() for x in q]
        chave = lambda x: (x['variável'], x.get('concorrente', ''))                    # noqa: E731
        confere('P8 = DEC.decidir do encadeamento inteiro', sorted(obtido, key=chave) == sorted(esperado, key=chave),
                (obtido[:2], esperado[:2], r['paradas']))
        novas = manifesto(pasta)[n:]
        confere('com todos os concorrentes, a P7 roda e a P1-P6 não é refeita',
                any(x['parte'].startswith('P7') for x in novas) and not any(x['parte'] == 'P1-P6' for x in novas),
                [x['parte'] for x in novas])
        n2 = len(manifesto(pasta))
        rodar(leitura, extras, TF.REGRAS, pasta)
        confere('retomada: nada é refeito', len(manifesto(pasta)) == n2, manifesto(pasta)[n2:])
        confere('sem paradas', not r['paradas'], r['paradas'])
        curtas = {k[1:] for k in PG.carrega(pasta, 'P1-P6')['séries_curtas']}
        with open(os.path.join(pasta, 'SERIES_CURTAS.csv'), encoding='utf-8') as f:
            n_csv = len(f.read().splitlines()) - 1
        confere('CT-1: os erros das séries curtas saem à parte, como leitura e num CSV', curtas and r['leituras'].get('séries curtas')
                and n_csv == len(r['leituras']['séries curtas']) and all(x['dias'] > 0 for x in r['leituras']['séries curtas']),
                (curtas, r['leituras']))
        confere('sem sobra de nome de concorrente', all(q for q in r['quadros'].values()), nomes)
        PG.SEM_CÓDIGO = sem_cod
        # sem 'concorrentes' nas regras: para na P7
        rg = {k: v for k, v in TF.REGRAS.items() if k != 'concorrentes'}
        r, _t = rodar(leitura, extras, rg, pasta)
        confere('sem as listas de concorrentes, para antes da P7', r['parou_em'] == 'P7' and 'concorrentes' in r['paradas'][0],
                r)
    finally:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = real, sem_cod
        shutil.rmtree(pasta)


def t_paradas():
    leitura, extras, ev = leitura_e_extras()
    aprovadas = aprova_tudo(leitura)
    camadas = camadas_de(leitura)
    extras = dict(extras, camada_da_estação=camadas)
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        # camada B presente e sem o teste das camadas: para antes da P1
        g = next(k for k in leitura['séries'] if k[2] == 'precipitação')
        cad_g = next(c for c in leitura['cadastro'] if c['estação'] == g[1])
        l2 = dict(leitura)
        l2['cadastro'] = leitura['cadastro'] + [dict(cad_g, rede='GHCN-Daily', estação='Z9', latitude=cad_g['latitude'] + 0.3)]
        l2['séries'] = dict(leitura['séries'])
        l2['séries'][('GHCN-Daily', 'Z9', 'precipitação')] = leitura['séries'][g]
        e2 = dict(extras)
        e2['srtm'] = dict(extras['srtm'], **{})
        e2['srtm'][('GHCN-Daily', 'Z9')] = 100.0
        e2['camada_da_estação'] = camadas | {('GHCN-Daily', 'Z9'): 'B'}
        e2['coordenadas'] = list(extras['coordenadas']) + [{'estação': 'Z9', 'rede': 'GHCN-Daily', 'dentro_do_brasil': True,
                                                            'distância_à_divisa_km': 0.0}]
        r, _t = rodar(l2, e2, TF.REGRAS, pasta)
        confere('camada B sem o teste: para antes da P1 (E1-A, E4-A)', r['parou_em'] == 'camadas' and 'E1-A' in r['paradas'][0],
                r)
        # [23/12/2026] peça 4: sem a decisão mas com os climas, o programa faz o teste das camadas e segue
        import regras_producao_d39 as RP
        real_r = RP.regras()
        rg = dict({k: real_r[k] for k in ('sorteios', 'semente', 'bloco_graus', 'casas_decimais_da_coordenada', 'nível_do_ic',
                                          'soma_no_numerador_e_no_denominador_do_p', 'regiões', 'climas')}, **TF.REGRAS)
        rg['sorteios'] = 200
        rg['tamanho_da_família'] = real_r['tamanho_da_família']
        rg['concorrentes'] = TF.REGRAS['concorrentes'] + [dict(next(c for c in TF.REGRAS['concorrentes'] if c['nome'] == 'referência'),
                                                               variável=v) for v in real_r['tamanho_da_família']
                                                          if v != 'precipitação' and not any(c['variável'] == v and c['nome'] == 'referência' for c in TF.REGRAS['concorrentes'])]
        confere('camadas: o código das métricas entra no SHA do código', 'metricas.py' in PG.arquivos_do_codigo())
        for c in l2['cadastro']:
            c['região'] = c.get('região') or 'Sul'
        e4 = dict(e2, climas={(c['rede'], c['estação']): real_r['climas'][0] for c in l2['cadastro']})
        r, _t = rodar(l2, e4, rg, pasta)
        t = r['quadros'].get('camadas')
        confere('camadas: o programa faz o teste com os climas', t is not None and
                [d['variável'] for d in t['decisão']] == ['precipitação'] and r['parou_em'] != 'camadas',
                (r['parou_em'], r['paradas']))
        confere('camadas: o quadro traz o número de casos da DC-1',
                t is not None and t['duplicatas_entre_camadas']['pares'] == 1 and t['duplicatas_entre_camadas']['mudados'] == 0,
                t and t.get('duplicatas_entre_camadas'))
        confere('camadas: só as estações da camada A são alvos da cruzada, e a fonte é comparada',
                t is not None and any(x['fonte'] == 'GHCN-Daily · B' and x['n'] > 0 for x in t['tabela']), t and t['tabela'][:2])
        # [25/12/2026] a ida "normais" em duas partes: a de uma vez e a dividida dão o mesmo, e o teste que não serve não é refeito
        import rodada_fase1_d39 as RO
        uma, p1, p2, p3, pac = (tempfile.mkdtemp(prefix='fase1_') for _ in range(5))
        try:
            ru, _t = rodar(l2, dict(e4, até='normais'), rg, uma)
            r1, _t = rodar(l2, dict(e4, até='camadas'), rg, p1)
            confere('dividida, parte 1: para depois do teste, sem aplicar nem mostrar a decisão', r1['parou_em'] == 'camadas prontas' and
                    len(r1['paradas']) == 1 and 'camadas' not in r1['quadros'] and not os.path.exists(os.path.join(p1, 'NORMAIS_CONTAGEM.csv')), r1)
            RO.guarda_camadas(p1, pac)
            RO.confere_camadas(pac)
            PG.junta_manifestos(p2, [pac])
            real_v, feitos = PG.V.fase1, []
            PG.V.fase1 = lambda *a, **k: (feitos.append(1), real_v(*a, **k))[1]
            try:
                r2, _t = rodar(l2, dict(e4, até='normais', camadas_prontas=True), rg, p2)
                confere('dividida, parte 2: não refaz o teste (só a P1-P6 roda)', len(feitos) == 1, len(feitos))
                PG.junta_manifestos(p3, [pac])
                l3 = dict(l2, séries=dict(l2['séries']))
                l3['séries'][g] = l3['séries'][g]._replace(valor=l3['séries'][g].valor + 0.1)
                feitos.clear()
                r3, _t = rodar(l3, dict(e4, até='normais', camadas_prontas=True), rg, p3)
            finally:
                PG.V.fase1 = real_v
            confere('dividida = de uma vez: a mesma parada, a mesma decisão e as mesmas contagens', r2['parou_em'] == ru['parou_em'] == 'normais'
                    and r2['quadros']['camadas'] == ru['quadros']['camadas'] and
                    all(open(os.path.join(uma, n), 'rb').read() == open(os.path.join(p2, n), 'rb').read()
                        for n in ('NORMAIS_CONTAGEM.csv', 'CONTAGEM_SERIES.csv')), (ru['parou_em'], r2['parou_em'], r2['paradas']))
            confere('dividida: com outra entrada, para e avisa, sem refazer nada', r3['parou_em'] == 'camadas' and
                    r3['paradas'] == [PG.CAMADAS_QUE_NAO_SERVEM] and not feitos, r3)
            r4, _t = rodar(leitura, dict(extras, até='camadas'), rg, p3)
            confere('ida "camadas" sem teste para fazer: não dá por certa', r4['parou_em'] == 'camadas', r4)
        finally:
            for x in (uma, p1, p2, p3, pac):
                shutil.rmtree(x)
        # variável da fonte que perde a série no tamanho mínimo: sai "nenhuma", sem parar as camadas (E2-A)
        l5 = dict(l2, séries=dict(l2['séries']))
        curta = l2['séries'][g]
        l5['séries'][('GHCN-Daily', 'Z9', 'temperatura máxima do ar')] = type(curta)(*(x[:100] for x in curta))
        r, _t = rodar(l5, e4, rg, pasta)
        t = r['quadros'].get('camadas') or {}
        tx = [d for d in t.get('decisão', []) if d['variável'] == 'temperatura máxima do ar']
        confere('camadas: variável sem série depois do controle não trava', r['parou_em'] != 'camadas' and len(tx) == 1
                and tx[0]['entram'] == [], (r['parou_em'], r['paradas'], tx))

        e3 = dict(e2, camadas={'decisão': [{'variável': 'precipitação', 'situação': 'nenhuma', 'entram': []}], 'climas': {}})
        r, _t = rodar(l2, e3, {k: v for k, v in TF.REGRAS.items() if k != 'concorrentes'}, pasta)
        confere('com a decisão das camadas, roda a P1-P6 e para nas listas', r['parou_em'] == 'P7', r)
        fase = PG.carrega(pasta, 'P1-P6')
        confere('a fonte recusada não entra', not any(k[0] == 'GHCN-Daily' for k in fase['limpo']), sorted(fase['limpo'])[:3])
        confere('e fica listada para o REPROVADOS', fase['pelas_camadas'] == [{'rede': 'GHCN-Daily', 'estação': k[1],
                'variável': k[2], 'fonte': 'GHCN-Daily · B'} for k in sorted(l2['séries']) if k[0] == 'GHCN-Daily'],
                fase['pelas_camadas'])
        for c in l2['cadastro']:
            c['região'] = c.get('região') or 'Sul'
        entra = {'variável': 'precipitação', 'situação': 'uma só aprovada',
                 'entram': [{'fonte': 'GHCN-Daily', 'situação': 'entra', 'regiões_fora': [], 'climas_fora': []}]}
        climas = {k[:2]: 'Cfa' for k in l2['séries'] if k[0] == 'GHCN-Daily'}
        entra = dict(entra, entram=[entrada('GHCN-Daily · B')])
        e4 = dict(e2, camadas={'decisão': [entra], 'climas': climas})
        r, _t = rodar(l2, e4, {k: v for k, v in TF.REGRAS.items() if k != 'concorrentes'}, pasta)
        fase = PG.carrega(pasta, 'P1-P6')
        confere('a fonte aprovada entra', any(k[0] == 'Z9' or k[1] == 'Z9' for k in fase['limpo']) or
                any(k[1] == 'Z9' for k in fase['etapas']['deslocamento']['séries']), r['paradas'])
        e5 = dict(e2, camadas={'decisão': [entra], 'climas': {}})
        r, _t = rodar(l2, e5, TF.REGRAS, pasta)
        confere('fonte aprovada sem o clima da estação: para', r['parou_em'] == 'camadas' and 'clima' in r['paradas'][0], r)
        # sem o srtm: a parada do encadeamento vem na saída e nada é gravado para a P1-P6
        pasta2 = tempfile.mkdtemp(prefix='fase1_')
        try:
            r, _t = rodar(leitura, {k: v for k, v in dict(extras, camadas=aprovadas).items() if k != 'srtm'}, TF.REGRAS,
                          pasta2)
            confere('parada do encadeamento sai na resposta', r['parou_em'] == 'P1-P6' and 'srtm' in r['paradas'][0], r)
            confere('parada não é gravada como parte feita', not os.path.exists(os.path.join(pasta2, PG.MANIFESTO))
                    or not any(x['parte'] == 'P1-P6' for x in manifesto(pasta2)))
        finally:
            shutil.rmtree(pasta2)
    finally:
        shutil.rmtree(pasta)


def t_fontes():
    """As fontes do teste das camadas são rede × camada (D39 l.737): GHCN-Daily B, Hidroweb B e Hidroweb C; as telemétricas
    B e C ficam para a gravação de 2026."""
    leitura, extras, ev = leitura_e_extras()
    aprova_tudo(leitura)                                                            # só para preencher as regiões
    g = next(k for k in leitura['séries'] if k[2] == 'precipitação' and k[0] != 'GHCN-Daily')
    cad_g = next(c for c in leitura['cadastro'] if c['estação'] == g[1])
    novas = [('ANA convencional', 'Z8', 'B'), ('ANA convencional', 'Z7', 'C'), ('ANA telemétrica', 'Z6', 'B'),
             ('ANA convencional', 'Z5', 'A')]
    l2 = dict(leitura, cadastro=list(leitura['cadastro']), séries=dict(leitura['séries']))
    for rede, cod, _cam in novas:
        l2['cadastro'].append(dict(cad_g, rede=rede, estação=cod))
        l2['séries'][(rede, cod, 'precipitação')] = leitura['séries'][g]
    camada = camadas_de(l2) | {(r, c): m for r, c, m in novas}

    def resultado(decisão, mapa=None):
        x = PG._camadas(copy.deepcopy(l2), dict({'camada_da_estação': camada if mapa is None else mapa},
                                                 **({'camadas': decisão} if decisão else {})))
        return x.motivo if isinstance(x, PG._Parada) else x
    b_de_ghcn = aprova_tudo(copy.deepcopy(leitura))
    r = resultado(None)
    confere('Hidroweb B e C sem decisão: para', isinstance(r, str) and 'E1-A' in r, r)
    climas = b_de_ghcn['climas'] | {('ANA convencional', 'Z8'): 'Cfa', ('ANA convencional', 'Z7'): 'Cfa'}
    decisão = {'decisão': [{'variável': 'precipitação', 'situação': 'entram juntas',
                            'entram': [entrada('GHCN-Daily · B'), entrada('ANA convencional · B')]}], 'climas': climas}
    r = resultado(decisão)
    confere('com a decisão, devolve a leitura', not isinstance(r, str), r)
    lei, fora = r
    ficam = {k[1] for k in lei['séries']}
    confere('Hidroweb A e B aprovada ficam; C recusada e telemétrica B saem',
            {'Z5', 'Z8'} <= ficam and not {'Z7', 'Z6'} & ficam, sorted(ficam)[-8:])
    confere('e as que saem ficam listadas com a fonte', sorted((x['estação'], x['fonte']) for x in fora)
            == [('Z6', 'ANA telemétrica · B'), ('Z7', 'ANA convencional · C')], fora)
    confere('e saem do cadastro', not {'Z7', 'Z6'} & {c['estação'] for c in lei['cadastro']})
    r = resultado(decisão, {k: v for k, v in camada.items() if k != ('ANA convencional', 'Z5')})
    confere('estação sem camada: para', isinstance(r, str) and 'camada' in r and 'Z5' in r, r)
    r = resultado(decisão, camada | {('ANA convencional', 'Z5'): 'FORA'})
    confere('camada FORA em estação que não é de teste: para', isinstance(r, str) and 'FORA' in r, r)
    r = resultado({'decisão': [], 'climas': climas})
    confere('variável de fonte B sem decisão: para', isinstance(r, str) and 'precipitação' in r, r)
    r = resultado({'decisão': [{'variável': 'precipitação', 'situação': 'uma só aprovada', 'entram': [entrada('GHCN-Daily · B')]}],
                   'sozinhas': [{'variável': 'precipitação', 'fonte': 'ANA convencional · B', 'camada': 'B', 'situação': 'sem estação', 'motivos': []}],
                   'climas': climas})
    confere('NS-1 (ix): a série da fonte sem estação não vai à rodada principal', not isinstance(r, str) and not any(k[1] == 'Z8' for k in r[0]['séries'])
            and 'Z8' in {x['estação'] for x in r[1]} and any(k[0] == 'GHCN-Daily' for k in r[0]['séries']), r if isinstance(r, str) else r[1])
    r = resultado({'decisão': [{'variável': 'precipitação', 'situação': 'uma só aprovada',
                                'entram': [entrada('Hidroweb')]}], 'climas': climas})
    confere('nome de fonte desconhecido na decisão: para', isinstance(r, str) and 'Hidroweb' in r, r)
    r = PG._camadas(copy.deepcopy(leitura), {})
    confere('sem a camada de cada estação: para', isinstance(r, PG._Parada) and 'camada_da_estação' in r.motivo)


def t_lista_e_chaves():
    """A lista de obrigatórios (GR-1), a MS-1 e a retomada quando muda uma covariável."""
    esperada = {'precipitação': ('krigagem', 'anomalia', 'duas etapas', 'satélite'),
                'temperatura máxima do ar': ('krigagem', 'anomalia', 'gradiente'),
                'temperatura mínima do ar': ('krigagem', 'anomalia', 'gradiente', 'ADW com altitude'),
                'umidade relativa do ar': ('krigagem', 'anomalia', 'gradiente'),
                'velocidade do vento a 2 m': ('krigagem', 'anomalia', 'gradiente'),
                'radiação solar': ('krigagem', 'anomalia', 'gradiente')}
    confere('concorrentes obrigatórios por variável (GR-1 nas cinco variáveis do ar)', PG.OBRIGATÓRIOS == esperada,
            PG.OBRIGATÓRIOS)
    leitura, extras, ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    P = 'precipitação'
    cand = {'variável': P, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude', 'ERA5-Land')}
    regras = copy.deepcopy(TF.REGRAS)
    regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    base = [c for c in regras['concorrentes'] if c['variável'] == P]
    regras['concorrentes'] = base + [{'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': [cand]}]
    dias = sorted({int(d) for s in leitura['séries'].values() for d in s.dia.tolist()})
    cov = {'ERA5-Land': {c['estação']: CP.Serie(np.array(dias, np.int32), np.random.default_rng(i).normal(3, 1, len(dias)),
                                                np.zeros(len(dias), np.int16), np.zeros(len(dias), np.int16))
                         for i, c in enumerate(leitura['cadastro'])}}
    real, sem = PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        PG.OBRIGATÓRIOS = {P: tuple(c['nome'] for c in regras['concorrentes'] if c['nome'] != 'referência')}
        r, _t = rodar(leitura, extras, regras, pasta)
        confere('krigagem sem as covariáveis: para antes da P7 da precipitação', any('covariaveis' in p for p in r['paradas'])
                and not any(x['parte'].startswith('P7 precipitação') for x in manifesto(pasta)), r['paradas'])
        r, _t = rodar(leitura, dict(extras, covariaveis_estacao={'temperatura máxima do ar': cov}), regras, pasta)
        confere('covariável de outra variável não serve à precipitação', P not in r['quadros']
                and not any(x['parte'].startswith('P7 precipitação') for x in manifesto(pasta)), r['paradas'])
        for vazia in ({}, {P: {'CHIRPS': {}}}, {P: {'ERA5-Land': {}}}):
            r, _t = rodar(leitura, dict(extras, covariaveis_estacao=vazia), regras, pasta)
            confere(f'covariável sem dado {vazia}: para antes da P7 da precipitação', P not in r['quadros']
                    and any(P in p and 'covariável' in p for p in r['paradas'])
                    and not any(x['parte'].startswith('P7 precipitação') for x in manifesto(pasta)), r['paradas'])
        r, _t = rodar(leitura, dict(extras, covariaveis_estacao={P: cov}), regras, pasta)
        confere('com as covariáveis, P7 e P8 da precipitação', P in r['quadros'], r['paradas'])
        so_p = PG.OBRIGATÓRIOS
        PG.OBRIGATÓRIOS = dict(so_p, **{'temperatura máxima do ar': ('krigagem',)})
        r, _t = rodar(leitura, dict(extras, covariaveis_estacao={P: cov}), regras, pasta)
        PG.OBRIGATÓRIOS = so_p
        confere('variável obrigatória sem nenhum concorrente nas regras também é avisada',
                any(p.startswith('temperatura máxima do ar') and 'falta' in p for p in r['paradas']), r['paradas'])
        n = len(manifesto(pasta))
        cov2 = {'ERA5-Land': {st: s._replace(valor=s.valor * 1.5 + np.arange(len(s.valor)) % 3)
                              for st, s in cov['ERA5-Land'].items()}}
        rodar(leitura, dict(extras, covariaveis_estacao={P: cov2}), regras, pasta)
        novas = [x['parte'] for x in manifesto(pasta)[n:]]
        confere('mudou a covariável: a P7 da krigagem e a P8 são refeitas', any('krigagem' in x for x in novas)
                and any(x.startswith('P8 precipitação') for x in novas), novas)
        sat = regras['concorrentes'] + [dict(base[-1], nome='satélite')]
        PG.OBRIGATÓRIOS = {P: tuple(c['nome'] for c in sat if c['nome'] != 'referência')}
        r, _t = rodar(leitura, dict(extras, covariaveis_estacao={P: cov}), dict(regras, concorrentes=sat), pasta)
        confere("satélite sem regras['decisão']['satélite'] (MS-1): a precipitação para", P not in r['quadros']
                and any('MS-1' in p for p in r['paradas']), r['paradas'])
    finally:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = real, sem
        shutil.rmtree(pasta)


def t_escolha_uma_vez():
    """[23/12/2026] A escolha dos candidatos da krigagem é feita uma vez só, numa parte própria, e os dois modos saem iguais aos de quando cada um
    a fazia."""
    P = 'precipitação'
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura), covariaveis_estacao={P: {}})
    regras = copy.deepcopy(TF.REGRAS)
    regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    cands = [{'variável': P, 'modelo': m, 'vizinhas': v, 'covariáveis': ('altitude',)} for m, v in (('exponencial', 8), ('esférico', 4))]
    regras['concorrentes'] = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência'] + [
        {'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': cands}]
    real, vc = PG.OBRIGATÓRIOS, PG.KR.validacao_cruzada
    pasta, chamadas = tempfile.mkdtemp(prefix='fase1_'), []
    try:
        PG.OBRIGATÓRIOS = {P: ('krigagem',)}
        PG.KR.validacao_cruzada = lambda *a, **k: (chamadas.append((a[8], k.get('so_dentro', False), k.get('escolha'))), vc(*a, **k))[1]
        r, _t = rodar(leitura, extras, regras, pasta)
        PG.KR.validacao_cruzada = vc
        partes = [x['parte'] for x in manifesto(pasta) if x['parte'].startswith(f'P7 {P} krigagem')]
        e = PG.carrega(pasta, f'P7 {P} krigagem escolha') if partes else None
        confere('uma parte "escolha", antes dos dois modos', partes == [f'P7 {P} krigagem {x}' for x in ('escolha',) + PG.MODOS] and P in r['quadros'],
                (partes, r['paradas']))
        confere('a validação de dentro uma vez só, e a escolha vai para os dois modos', chamadas == [('blocos', True, None)] + [(m, False, e) for m in PG.MODOS], chamadas)
        fase = PG.carrega(pasta, 'P1-P6')
        for modo in PG.MODOS:
            sai = PG.carrega(pasta, f'P7 {P} krigagem {modo}')
            antes = vc(fase['limpo'], fase['cadastro'], fase['etapas']['dobras'], P, 'krigagem', cands, regras, {}, modo)
            a, b = sai['erros'].por_estacao, antes['erros'].por_estacao
            confere(f'{modo}: a mesma saída de quando o modo fazia a escolha dele', list(a) == list(b) and len(a) > 3 and
                    all(np.array_equal(a[x][1], b[x][1]) for x in a) and {k: v for k, v in sai.items() if k != 'erros'} ==
                    {k: v for k, v in antes.items() if k != 'erros'}, (sai['escolhas'], antes['escolhas']))
    finally:
        PG.OBRIGATÓRIOS, PG.KR.validacao_cruzada = real, vc
        shutil.rmtree(pasta)


def t_parada_e_contagens():
    """[23/12/2026] Um concorrente que não pode ser calculado para a variável dele, sem decisão, e as outras seguem; as normais são contadas antes
    da P7, e os dias previstos e sem previsão saem num CSV."""
    P = 'precipitação'
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    obrig = {v: tuple(c['nome'] for c in TF.REGRAS['concorrentes'] if c['variável'] == v and c['nome'] != 'referência')
             for v in {c['variável'] for c in TF.REGRAS['concorrentes']}}
    real, vc = PG.OBRIGATÓRIOS, PG.CV.validacao_cruzada
    pasta, outra, so_normais = (tempfile.mkdtemp(prefix='fase1_') for _ in range(3))

    def le(pasta, nome):
        with open(os.path.join(pasta, nome), encoding='utf-8') as f:
            return list(csv.DictReader(f))
    try:
        PG.OBRIGATÓRIOS = obrig
        certo, _t = rodar(leitura, extras, TF.REGRAS, pasta)
        fase = PG.carrega(pasta, 'P1-P6')
        grupo = fase['etapas']['dobras']['grupo']
        n = le(pasta, 'NORMAIS_CONTAGEM.csv')
        tem = {}
        for x in fase['etapas']['normais']['normais']:
            tem[(x['variável'], x['mês'])] = tem.get((x['variável'], x['mês']), 0) + 1
        com_serie = {v: len({k[1] for k in fase['limpo'] if k[2] == v and k[1] in grupo}) for v in {k[2] for k in fase['limpo']}}
        soma = lambda v, m, c: sum(int(x[c]) for x in n if x['variável'] == v and int(x['mês']) == m)                                            # noqa: E731
        confere('normais: por variável, região e mês, e cada estação da grade numa coluna só', len(n) > 12 and all(
            soma(v, m, 'estações') == com_serie[v] == sum(soma(v, m, c) for c in ('com_normal', 'fora_NA-1', 'fora_MD-1', 'sem_dado_no_período')) and
            soma(v, m, 'com_normal') == tem.get((v, m), 0) for v in com_serie for m in range(1, 13)), n[:3])
        n1 = PG.NA.com_a_normal(TF.REGRAS)                                   # [24/12/2026] N-1: posta pelo programa, sem mudar as regras de quem chama
        precip = {k: s for k, s in fase['limpo'].items() if k[2] == P and k[1] in grupo}
        conta = {}
        for rg, onde in ((n1, 'N-1'), (TF.REGRAS, 'completo')):
            conta[onde] = PG.V._normais(precip, grupo, rg)
        do_prog = [x for x in fase['etapas']['normais']['normais'] if x['variável'] == P]
        confere('normais da precipitação: o programa usa a N-1, e ela aceita meses que o mês completo não aceita', do_prog == conta['N-1']['normais']
                and conta['N-1'] != conta['completo'] and 'normal_da_precipitação' not in TF.REGRAS, (len(do_prog), len(conta['completo']['normais'])))
        mini = tempfile.mkdtemp(prefix='fase1_')                             # região e motivo, em que a rede acima não varia
        PG._conta_normais({'etapas': {'dobras': {'grupo': {'a': 0, 'b': 1, 'c': 2}}, 'normais': {
            'normais': [{'variável': P, 'estação': 'a', 'mês': 1}],
            'fora': [{'variável': P, 'estação': 'b', 'mês': 1, 'motivo': 'NA-1: x'}, {'variável': P, 'estação': 'c', 'mês': 1, 'motivo': 'MD-1: x'}]}},
            'cadastro': [{'estação': e, 'região': r} for e, r in (('a', 'Sul'), ('b', 'Sul'), ('c', 'Norte'))],
            'limpo': {('R', e, P): None for e in 'abcd'}}, mini)
        m = [tuple(x.values()) for x in le(mini, 'NORMAIS_CONTAGEM.csv') if x['mês'] in ('1', '2')]
        shutil.rmtree(mini)
        confere('normais: a região e o motivo de cada estação, e só as das dobras', m == [
            (P, 'Norte', '1', '1', '0', '0', '1', '0'), (P, 'Norte', '2', '1', '0', '0', '0', '1'),
            (P, 'Sul', '1', '2', '1', '1', '0', '0'), (P, 'Sul', '2', '2', '0', '0', '0', '2')], m)
        c = le(pasta, 'CONTAGENS_P7.csv')
        ok = len(c) == len(TF.REGRAS['concorrentes']) * 2
        for x in c:
            sai = PG.carrega(pasta, f"P7 {x['variável']} {x['concorrente']} {x['modo']}")
            dias = sum(int((~np.isnan(s.valor)).sum()) for k, s in fase['limpo'].items() if k[2] == x['variável'] and k[1] in grupo)
            ok &= int(x['previstos']) == len(sai['erros']) and int(x['dias_com_medida']) == dias == int(x['previstos']) + int(x['sem_previsão'])
            ok &= x['da_referência'] == str((sai.get('contagens') or {}).get('da_referência', ''))                              # S-1
        confere('P7: dias previstos e sem previsão, por concorrente e modo', ok, c[:2])

        def falha(series, cad, dob, var, nome, *a, **k):
            if var == P and nome != 'referência':
                raise ValueError('sem normal nas vizinhas')
            return vc(series, cad, dob, var, nome, *a, **k)
        PG.CV.validacao_cruzada = falha
        r, _t = rodar(leitura, extras, TF.REGRAS, outra)
        PG.CV.validacao_cruzada = vc
        quem = [x['nome'] for x in TF.REGRAS['concorrentes'] if x['variável'] == P and x['nome'] != 'referência'][0]
        confere('a variável do concorrente que parou fica sem decisão, com o motivo', P not in r['quadros'] and P not in r['escolhidos'] and r['parou_em'] == 'P7' and
                r['paradas'] == [f'{P}: {quem}: sem normal nas vizinhas; sem decisão dela'], r['paradas'])
        confere('e as outras seguem, iguais', len(r['quadros']) > 0 and {k: repr(v) for k, v in r['quadros'].items()} ==
                {k: repr(v) for k, v in certo['quadros'].items() if k != P}, set(r['quadros']) ^ set(certo['quadros']))
        r, _t = rodar(leitura, dict(extras, até='normais'), TF.REGRAS, so_normais)
        confere('até as normais: para antes da P7, com a contagem gravada', r['parou_em'] == 'normais' and not any(x['parte'].startswith('P7') for x in manifesto(so_normais))
                and le(so_normais, 'NORMAIS_CONTAGEM.csv') == n, r['paradas'])
        antes = len(manifesto(so_normais))
        rodar(leitura, extras, TF.REGRAS, so_normais)
        confere('e a rodada seguinte aproveita a P1-P6', 'P1-P6' not in [x['parte'] for x in manifesto(so_normais)[antes:]])
        r, _t = rodar(leitura, dict(extras, até='P7'), TF.REGRAS, so_normais)
        confere('outro lugar de parada: erro', r['parou_em'] == 'entradas' and "'normais'" in r['paradas'][0], r['paradas'])
    finally:
        PG.OBRIGATÓRIOS, PG.CV.validacao_cruzada = real, vc
        for x in (pasta, outra, so_normais):
            shutil.rmtree(x)


def t_parcelas():
    """[23/12/2026] A P7 em pedaços: cada trabalho faz só o pedaço pedido, em pasta própria; juntos, dão a mesma P7 e a mesma P8."""
    P = 'precipitação'
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura), covariaveis_estacao={P: {}})
    regras = copy.deepcopy(TF.REGRAS)
    regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    regras['normais'] = dict(RG.regras()['normais'], ano_inicial=1900, ano_final=2100, anos_válidos_mínimos=1, dias_chuvosos_mínimos=1)
    cands = [{'variável': P, 'modelo': m, 'vizinhas': v, 'covariáveis': ('altitude',)} for m, v in (('exponencial', 8), ('esférico', 4))]
    regras['concorrentes'] = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência'] + [
        {'variável': P, 'nome': 'anomalia', 'método': 'anomalia', 'candidatos': AN.candidatos(regras, P)[:1] * 2},     # rede pequena para o variograma da normal
        {'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': cands},
        {'variável': P, 'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': DE.candidatos(regras, P)[:2]}]
    real = PG.OBRIGATÓRIOS
    inteira, base, junta = (tempfile.mkdtemp(prefix='fase1_') for _ in range(3))
    pastas = [inteira, base, junta]

    def nomes(pasta):
        return [x['parte'] for x in manifesto(pasta)] if os.path.exists(os.path.join(pasta, PG.MANIFESTO)) else []

    def trabalho(parte, k=1, n=1, de=junta):
        """Um trabalho da fila: pasta nova, com o que já está pronto, e só a parcela dele."""
        pasta = tempfile.mkdtemp(prefix='fase1_')
        pastas.append(pasta)
        if os.path.exists(os.path.join(de, PG.MANIFESTO)):
            PG.junta_manifestos(pasta, [de])
        antes = len(nomes(pasta))
        r, _t = rodar(leitura, dict(extras, parcela={'parte': parte, 'k': k, 'n': n}), regras, pasta)
        return r, nomes(pasta)[antes:], pasta
    try:
        PG.OBRIGATÓRIOS = {P: ('krigagem', 'anomalia', 'duas etapas')}
        certo, _t = rodar(leitura, extras, regras, inteira)
        confere('a rodada inteira decide', P in certo['quadros'] and not certo['paradas'], certo['paradas'])
        esc, blo, uma = (f'P7 {P} krigagem {x}' for x in ('escolha',) + PG.MODOS)
        r, novas, _p = trabalho(esc, 1, 4)
        confere('sem a P1-P6 pronta: a parcela para e diz o que falta', r['parou_em'] == 'parcela' and not novas and '"P1-P6"' in r['paradas'][0], (r, novas))
        rodar(leitura, dict(extras, até='normais'), regras, base)
        PG.junta_manifestos(junta, [base])
        k16 = {x['parte']: x['chave'] for x in manifesto(junta)}['P1-P6']
        dobras = sorted(set(PG.carrega(junta, 'P1-P6')['etapas']['dobras']['grupo'].values()))
        n = len(dobras)
        feitos = [trabalho(esc, k, n) for k in range(1, n + 1)]
        confere('cada trabalho faz só o pedaço dele, sem refazer a P1-P6', [f[1] for f in feitos] == [[f'{esc} {k} de {n}'] for k in range(1, n + 1)] and
                all(f[0]['parcela'] == f'{esc} {k} de {n}' and f[0]['parou_em'] is None and not f[0]['paradas'] for k, f in enumerate(feitos, 1)), [f[:2] for f in feitos])
        PG.junta_manifestos(junta, [f[2] for f in feitos[1:]])
        r, novas, _p = trabalho(blo)
        confere('o modo pede a escolha pronta', r['parou_em'] == 'parcela' and not novas and 'pedaço(s) [1]' in r['paradas'][0], r)
        falta, _t = rodar(leitura, extras, regras, _p)
        confere('faltando um pedaço, a rodada não faz a conta inteira calada: para com a lista', P not in falta['quadros'] and esc not in nomes(_p) and
                any('falta(m) o(s) pedaço(s) [1]' in p for p in falta['paradas']), falta['paradas'])
        PG.junta_manifestos(junta, [feitos[0][2]])
        r, novas, p = trabalho(esc)
        confere('com todos, a parcela "1 de 1" só junta', novas == [esc] and r['parcela'] == esc, (r, novas))
        PG.junta_manifestos(junta, [p])
        confere('a escolha juntada é a da rodada inteira', PG.carrega(junta, esc) == PG.carrega(inteira, esc))
        for nome in (blo, uma):
            PG.junta_manifestos(junta, [trabalho(nome, k, n)[2] for k in range(1, n + 1)])
        an = f'P7 {P} anomalia escolha'
        r, novas, _p = trabalho(an)
        confere('a escolha da anomalia espera as duas etapas, e da krigagem só a escolha', not novas and f'"P7 {P} duas etapas blocos"' in r['paradas'][0], r)
        PG.junta_manifestos(junta, [trabalho(f'P7 {P} duas etapas blocos')[2]])
        r, novas, p = trabalho(an, 2, n)
        confere('com elas, faz só o pedaço dela', novas == [f'{an} 2 de {n}'], (r, novas))
        r, novas, _p = trabalho(f'P7 {P} duas etapas blocos', 1, n)
        confere('as duas etapas não se dividem', not novas and any('não se divide' in x for x in r['paradas']), r)
        ultimo = tempfile.mkdtemp(prefix='fase1_')
        pastas.append(ultimo)
        PG.junta_manifestos(ultimo, [junta])
        antes = nomes(ultimo)
        r, _t = rodar(leitura, extras, regras, ultimo)
        novas = nomes(ultimo)[len(antes):]
        confere('a rodada final junta os pedaços e não refaz a escolha', blo in novas and uma in novas and esc not in novas and 'P1-P6' not in novas, novas)
        confere('a P7 e a P8 são as da rodada inteira', repr(r['quadros']) == repr(certo['quadros']) and r['escolhidos'] == certo['escolhidos'] and all(
            np.array_equal(a[1], b[1]) for nome in (blo, uma) for a, b in zip(PG.carrega(ultimo, nome)['erros'].por_estacao.values(),
                                                                            PG.carrega(inteira, nome)['erros'].por_estacao.values())), r['paradas'])
        confere('a chave da P1-P6 não muda com a parcela', {x['parte']: x['chave'] for x in manifesto(ultimo)}['P1-P6'] == k16 ==
                {x['parte']: x['chave'] for x in manifesto(inteira)}['P1-P6'])
        # ---- o que não pode passar
        r, novas, _p = trabalho(f'P7 {P} não existe')
        confere('parte que não existe: para', not novas and 'não é uma parte da P7' in r['paradas'][0], r)
        for ruim in ({'parte': 'P8 precipitação'}, {'parte': esc, 'k': 3, 'n': 2}, {'k': 1}):
            r, _t = rodar(leitura, dict(extras, parcela=ruim), regras, junta)
            confere(f'parcela {ruim}: para', r['parou_em'] == 'parcela' and 'parcela' in r['paradas'][0], r)
        r, novas, _p = trabalho(esc, 1, n + 1)
        confere('número de pedaços que não casa com as dobras: para', not novas and any('múltiplo' in x for x in r['paradas']), r)
        outras = copy.deepcopy(regras)
        outras['krigagem']['classes'] += 1
        so = tempfile.mkdtemp(prefix='fase1_')
        pastas.append(so)
        PG.junta_manifestos(so, [f[2] for f in feitos])
        r, _t = rodar(leitura, extras, outras, so)
        confere('pedaços de outra rodada: para, em vez de fazer a conta inteira calada', any('de outra rodada' in x for x in r['paradas']) and esc not in nomes(so), r['paradas'])
        man = manifesto(feitos[0][2])[-1]
        cam = os.path.join(feitos[0][2], man['arquivo'])
        with open(cam, 'ab') as f:
            f.write(b'x')
        for destino, trecho in ((so, None), (tempfile.mkdtemp(prefix='fase1_'), 'SHA-256')):
            pastas.append(destino)
            try:
                PG.junta_manifestos(destino, [feitos[0][2]])
                confere('o que já está no destino não é copiado de novo', trecho is None)
            except ValueError as e:
                confere('arquivo estragado não é juntado', trecho is not None and trecho in str(e), e)
        dois = tempfile.mkdtemp(prefix='fase1_')
        pastas.append(dois)
        PG.junta_manifestos(dois, [feitos[1][2]])
        linhas = manifesto(dois)
        linhas[-1]['sha256'] = '0' * 64
        with open(os.path.join(dois, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, PG.COLUNAS)
            w.writeheader()
            w.writerows(linhas)
        try:
            PG.junta_manifestos(dois, [feitos[1][2]])
            confere('duas saídas diferentes com a mesma chave: para', False)
        except ValueError as e:
            confere('duas saídas diferentes com a mesma chave: para', 'duas saídas' in str(e), e)
        confere('a parcela não fica ligada depois', PG._PARCELA is None)
    finally:
        PG.OBRIGATÓRIOS = real
        for x in set(pastas):
            shutil.rmtree(x, ignore_errors=True)


def t_leitor_ligado():
    """[23/12/2026] O leitor do ERA5-Land e do CHIRPS e as listas do CHIRPS ligados no programa (Earth Engine de mentira)."""
    import leitor_covariaveis_d39 as LC
    import teste_leitor_covariaveis_d39 as TL
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    P = 'precipitação'
    cand = {'variável': P, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude', 'ERA5-Land')}
    regras = copy.deepcopy(TF.REGRAS)
    regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    base = [c for c in regras['concorrentes'] if c['variável'] == P]
    kr = lambda c: base + [{'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': [c]}]     # noqa: E731
    regras['concorrentes'] = kr(cand)
    real = PG.OBRIGATÓRIOS
    pasta, listas = tempfile.mkdtemp(prefix='fase1_'), tempfile.mkdtemp(prefix='listas_')
    try:
        PG.OBRIGATÓRIOS = {P: tuple(c['nome'] for c in regras['concorrentes'] if c['nome'] != 'referência')}
        ee = TL.EE()
        r, _t = rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(ee)), regras, pasta)
        rel = os.path.join(pasta, 'COVARIAVEIS_RELATORIO.csv')
        texto = open(rel, encoding='utf-8').read() if os.path.exists(rel) else ''
        fase = PG.carrega(pasta, 'P1-P6')
        quer = {k[1] for k in fase['séries_curtas'] if k[2] == P} | {k[1] for k in fase['limpo'] if k[2] == P}
        ped, ler, calc = [], PG.LC.ler, PG.SC.calcular
        PG.LC.ler = lambda est, pedidos, *x, **k: (ped.append(set(pedidos[P])), ler(est, pedidos, *x, **k))[1]

        def quebra(*x, **k):
            raise ValueError('sem par')
        PG.SC.calcular = quebra
        p9 = tempfile.mkdtemp(prefix='fase1_')
        try:
            r9, _t = rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(TL.EE())), regras, p9)
        finally:
            PG.LC.ler, PG.SC.calcular = ler, calc
            shutil.rmtree(p9)
        confere('as covariáveis são lidas também na guardada (G1) e nas séries curtas', ped == [quer] and 'G1' in quer
                and any(k[1] in quer and k[1] not in fase['etapas']['dobras']['grupo'] or k[2] == P for k in fase['séries_curtas']),
                (ped, quer))
        confere('erro na conta das séries curtas: registrado, e a decisão sai igual', P in r9['quadros'] and r9['parou_em'] == 'P9'
                and r9['escolhidos'] == r['escolhidos'], r9['paradas'])
        confere('com a fonte, o programa lê as covariáveis e sai a P8', P in r['quadros'] and len(ee.pedidos) > 0, r['paradas'])
        confere('o relatório do leitor sai em CSV na pasta', texto.startswith('tipo,produto,variável,estação,valor'), texto)
        d0 = min(int(x.dia[0]) for (_r2, _e, v), x in leitura['séries'].items() if v == P)
        falta = {'ECMWF/ERA5_LAND/HOURLY': {TL.datetime.combine(date.fromordinal(d0), TL.datetime.min.time(),
                                                                  TL.timezone.utc)}}
        p2 = tempfile.mkdtemp(prefix='fase1_')
        rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(TL.EE(faltam=falta))), regras, p2)
        texto = open(os.path.join(p2, 'COVARIAVEIS_RELATORIO.csv'), encoding='utf-8').read()
        # uma parcela da P7 não lê a fonte (None: sem Earth Engine), nem o ano com dia sem produto, que a rodada normal leria de novo
        dobras = sorted(set(PG.carrega(p2, 'P1-P6')['etapas']['dobras']['grupo'].values()))
        parcela = {'parte': f'P7 {P} krigagem blocos', 'k': 1, 'n': len(dobras)}
        x, _t = rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(None), parcela=parcela), regras, p2)
        confere('a parcela usa as covariáveis gravadas, sem ler a fonte', x['parcela'] == f'P7 {P} krigagem blocos 1 de {len(dobras)}' and
                manifesto(p2)[-1]['parte'] == x['parcela'], x)
        p3 = tempfile.mkdtemp(prefix='fase1_')
        PG.junta_manifestos(p3, [p2])
        linhas = [y for y in manifesto(p3) if not y['parte'].startswith('covariáveis')]
        with open(os.path.join(p3, PG.MANIFESTO), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, PG.COLUNAS)
            w.writeheader()
            w.writerows(linhas)
        x, _t = rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(None), parcela=dict(parcela, k=2)), regras, p3)
        confere('sem as covariáveis gravadas, para e diz qual falta', x['parcela'] is None and 'falta a parte "covariáveis ' in x['paradas'][0], x)
        shutil.rmtree(p3)
        confere('o CSV conta o dia sem produto, por produto e variável', f'dias sem produto,ERA5-Land,{P},,1' in texto, texto)
        confere('sem candidato com CHIRPS, o CHIRPS não é pedido', not any('CHIRPS' in c for c, _n in ee.pedidos))
        n, ee2 = len(manifesto(pasta)), TL.EE()
        rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(ee2)), regras, pasta)
        confere('na retomada nada é lido de novo', not ee2.pedidos and len(manifesto(pasta)) == n,
                (len(ee2.pedidos), [x['parte'] for x in manifesto(pasta)[n:]]))
        torto = {'ECMWF/ERA5_LAND/HOURLY': [0.1, 0, -180, 0, -0.1, 90]}
        r, _t = rodar(leitura, dict(extras, fonte_covariaveis=LC.FonteEE(TL.EE(transform=torto))), regras,
                      tempfile.mkdtemp(prefix='fase1_'))
        confere('posição errada: para e mostra', P not in r['quadros'] and any('posição' in p for p in r['paradas']),
                r['paradas'])
        com = dict(cand, covariáveis=('altitude', 'CHIRPS'))
        r_chirps = dict(regras, concorrentes=kr(com), satélite=dict(RG.regras()['satélite']))
        r_chirps['satélite'].pop('fim', None)
        ex = dict(extras, fonte_covariaveis=LC.FonteEE(TL.EE()), listas_chirps={})
        r, _t = rodar(leitura, ex, r_chirps, tempfile.mkdtemp(prefix='fase1_'))
        confere('CHIRPS sem a data da última imagem: para (PS-1)', P not in r['quadros']
                and any('PS-1' in p for p in r['paradas']), r['paradas'])
        r_chirps['satélite']['fim'] = date(2100, 1, 1)
        ee3 = TL.EE()
        r, _t = rodar(leitura, dict(ex, fonte_covariaveis=LC.FonteEE(ee3)), r_chirps, tempfile.mkdtemp(prefix='fase1_'))
        confere('com a data, o CHIRPS é lido e sai a P8', P in r['quadros']
                and any('CHIRPS' in c for c, _n in ee3.pedidos), r['paradas'])
        with open(os.path.join(listas, 'global.stationsUsed.1981.01.csv'), 'w') as f:
            f.write('latitude,longitude\n-10,-50\n')
        with open(os.path.join(listas, 'extra.stationsUsed.1981.01.csv'), 'w') as f:
            f.write('latitude,longitude\n-11,-51\n')
        visto, fase1 = [], PG.V.fase1
        PG.V.fase1 = lambda entradas, *a, **k: (visto.append(entradas), fase1(entradas, *a, **k))[1]
        try:
            r, _t = rodar(leitura, dict(extras, pasta_listas_chirps=listas), regras, tempfile.mkdtemp(prefix='fase1_'))
        finally:
            PG.V.fase1 = fase1
        confere('as listas global e extra chegam juntas nas entradas', len(visto[-1]['listas_chirps']['1981-01']) == 2
                and 'pasta_listas_chirps' not in visto[-1] and r['listas_chirps']['arquivos'] == 2, r['paradas'])
        r, _t = rodar(leitura, dict(extras, pasta_listas_chirps=tempfile.mkdtemp()), regras,
                      tempfile.mkdtemp(prefix='fase1_'))
        confere('pasta sem listas: para', any('nenhuma lista' in p for p in r['paradas']), r['paradas'])
    finally:
        PG.OBRIGATÓRIOS = real
        shutil.rmtree(pasta)
        shutil.rmtree(listas)


def t_anomalia_ligada():
    """[23/12/2026] A anomalia roda depois da krigagem e das duas etapas, com as escolhas delas (ES-1)."""
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    P = 'precipitação'
    cand = {'variável': P, 'modelo': 'exponencial', 'vizinhas': 8, 'covariáveis': ('altitude',)}
    regras = copy.deepcopy(TF.REGRAS)
    regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
    regras['normais'] = dict(RG.regras()['normais'], ano_inicial=1900, ano_final=2100, anos_válidos_mínimos=1,
                             dias_chuvosos_mínimos=1)
    ref = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência']
    regras['concorrentes'] = ref + [
        {'variável': P, 'nome': 'anomalia', 'método': 'anomalia', 'candidatos': AN.candidatos(regras, P)[:1]},          # rede pequena demais para o variograma
        {'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': [cand]},
        {'variável': P, 'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': DE.candidatos(regras, P)}]
    real, sem = PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        PG.OBRIGATÓRIOS = {P: ('krigagem', 'anomalia', 'duas etapas')}
        r, _t = rodar(leitura, dict(extras, covariaveis_estacao={}), regras, pasta)
        partes = [x['parte'] for x in manifesto(pasta)]
        a = next((k for k, x in enumerate(partes) if x == f'P7 {P} anomalia blocos'), -1)
        d = next((k for k, x in enumerate(partes) if x == f'P7 {P} duas etapas blocos'), 10 ** 6)
        confere('a anomalia roda depois das outras e a P8 sai', a > d and P in r['quadros'], (partes, r['paradas']))
        # [23/12/2026] o que vai para a grade: o candidato escolhido, com os parâmetros da ES-1 na anomalia
        dec, de = PG.DEC.decidir, PG.DE.validacao_cruzada
        try:
            PG.DE.validacao_cruzada = lambda *x, **k: dict(de(*x, **k), candidato_da_grade=2)
            for ganha in ('duas etapas', 'anomalia'):
                PG.DEC.decidir = lambda e, rg, marcados=None, ganha=ganha: [{'variável': P, 'concorrente': ganha, 'veredito': 'troca'}]
                outra = tempfile.mkdtemp(prefix='fase1_')
                r, _t = rodar(leitura, dict(extras, covariaveis_estacao={}), regras, outra)
                shutil.rmtree(outra)
                e = r['escolhidos'][P]['sem_satélite']
                espera = (DE.candidatos(regras, P)[2] if ganha == 'duas etapas' else
                          dict(AN.candidatos(regras, P)[0], krigagem=cand, limiar=DE.candidatos(regras, P)[2]['limiar']))
                confere(f'{ganha}: o candidato da grade em escolhidos', e['candidato'] == espera and e['nome'] == ganha, (e, espera))
                confere(f'{ganha}: as séries curtas são previstas com ele', r['leituras'].get('séries curtas'), r['paradas'])
        finally:
            PG.DEC.decidir, PG.DE.validacao_cruzada = dec, de
    finally:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = real, sem
        shutil.rmtree(pasta)


def t_anomalia_usa_a_krigagem():
    """ES-1: a combinação é a do concorrente de nome "krigagem", nunca a do satélite (que também usa o método krigagem)."""
    meus = [{'nome': 'krigagem', 'método': 'krigagem', 'candidatos': ['da krigagem']},
            {'nome': 'satélite', 'método': 'krigagem', 'candidatos': ['do satélite']},
            {'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': ['das etapas']}]
    saídas = {c['nome']: c['nome'] for c in meus}
    r = PG._escolhas_para_a_anomalia('precipitação', meus, saídas)
    confere('a krigagem, e não o satélite', r['krigagem'] == (['da krigagem'], 'krigagem')
            and r['etapas'] == (['das etapas'], 'duas etapas') and r['gradiente'] is None, r)


def t_satelite_no_programa():
    """[23/12/2026] Item (3) da fila de código: o satélite como concorrente, do CHIRPS lido até a P8, e o teste da quebra de 1981
    (SH-1) só quando ele passa pela MS-1. A decisão da P8 é trocada no teste, porque a rede é pequena para passar de verdade."""
    import krigagem_d39 as KR
    import leitor_covariaveis_d39 as LC
    import teste_leitor_covariaveis_d39 as TL
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura), listas_chirps={'2003-01': []})
    P = 'precipitação'
    regras = copy.deepcopy(TF.REGRAS)
    real_r = RG.regras()
    regras['krigagem'] = copy.deepcopy(real_r['krigagem'])
    regras['homogeneidade'] = copy.deepcopy(real_r['homogeneidade'])
    regras['saídas'] = dict(real_r['saídas'])
    regras['satélite'] = dict(real_r['satélite'], fim=date(2100, 1, 1))
    regras['decisão'] = dict(regras['decisão'], satélite={'variável': P, 'método': 'satélite'})
    ref = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência']
    com, sem = (KR.candidatos(regras, P, satélite=x)[:1] for x in (True, False))
    confere('candidatos do satélite: os da krigagem com o CHIRPS (IN-8)', com[0]['covariáveis'] == sem[0]['covariáveis'] + ('CHIRPS',)
            and len(KR.candidatos(regras, P, satélite=True)) == len(KR.candidatos(regras, P)), (com, sem))
    regras['concorrentes'] = ref + [{'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': sem},
                                    {'variável': P, 'nome': 'satélite', 'método': 'krigagem', 'candidatos': com}]
    real, dec, testar = PG.OBRIGATÓRIOS, PG.DEC.decidir, PG.S8.testar
    pasta = tempfile.mkdtemp(prefix='fase1_')
    visto = {}

    def linha(c, veredito, **mais):
        return dict({'variável': P, 'concorrente': c, 'veredito': veredito}, **mais)

    def com_vereditos(krigagem, satélite):
        def f(erros, rg, marcados=None):
            visto['marcados'] = marcados
            visto['nomes'] = [e.nome for e in erros]
            return [linha('krigagem', krigagem), linha('satélite', satélite, adversário='krigagem'),
                    linha('satélite', 'só leitura', adversário='referência', leitura=True)]
        return f
    try:
        PG.OBRIGATÓRIOS = {P: ('krigagem', 'satélite')}
        ex = dict(extras, fonte_covariaveis=LC.FonteEE(TL.EE()))
        # a decisão de verdade, com os marcados da VZ-1 (só 2003-01 tem lista; os outros meses saem marcados)
        r, _t = rodar(leitura, ex, regras, pasta)
        linhas = [x for x in r['quadros'].get(P, []) if 'adversário' in x]
        confere('satélite: do CHIRPS lido à linha da MS-1 na P8', len(linhas) == 2 and any(x.get('leitura') for x in linhas),
                (r['paradas'], r['quadros'].get(P)))
        fase = PG.carrega(pasta, 'P1-P6')
        confere('satélite: os marcados da VZ-1 vão até a decisão', fase['marcados'] and
                not any(m == (2003, 1) for _e, m in fase['marcados']), (fase['marcados'] or [])[:3])
        # [23/12/2026] LP-N: as marcas prontas, feitas do cadastro que a própria rodada grava
        cam = os.path.join(pasta, 'CADASTRO_PRECIPITACAO.csv')
        confere('LP-N: a rodada grava o cadastro da precipitação, com o SHA-256 na resposta', hashlib.sha256(open(cam, 'rb').read()).hexdigest() ==
                r['cadastro_das_marcas'])
        listas = os.path.join(pasta, 'listas')
        os.makedirs(listas)
        with open(os.path.join(listas, 'global.stationsUsed.2003.01.csv'), 'w') as f:
            f.write('latitude,longitude\n-33.0,-60.0\n')
        rg2 = dict(regras, satélite=dict(regras['satélite'], fim=date(2010, 12, 31)))
        ficha = dict(PG.MC.fazer(cam, listas, rg2, '2010-12-31', listas), caminho=os.path.join(listas, PG.MC.ARQUIVO))
        ex2 = {k: v for k, v in dict(ex, arquivo_marcas_chirps=ficha).items() if k != 'listas_chirps'}
        a, _t = rodar(leitura, dict(ex, listas_chirps={'2003-01': [{'latitude': -33.0, 'longitude': -60.0}]}), rg2, tempfile.mkdtemp(prefix='fase1_'))
        pb = tempfile.mkdtemp(prefix='fase1_')
        b, _t = rodar(leitura, ex2, rg2, pb)
        fb = PG.carrega(pb, 'P1-P6')
        confere('LP-N: as marcas prontas dão a mesma decisão das listas', repr(a['quadros'].get(P)) == repr(b['quadros'].get(P)) and b['quadros'].get(P) and
                a['paradas'] == b['paradas'] and b['marcas_chirps'] == ficha['linhas'] and fb['marcados'] and fb['marcas_chirps'], (a['paradas'], b['paradas']))
        c, _t = rodar(leitura, ex2, dict(rg2, satélite=dict(rg2['satélite'], fim=date(2010, 11, 30))), tempfile.mkdtemp(prefix='fase1_'))
        confere('LP-N: marcas de outra data final param', c['parou_em'] == 'marcas do CHIRPS' and 'fim' in c['paradas'][0], c['paradas'])
        outra = dict(leitura, cadastro=[dict(x, latitude=x['latitude'] + 0.01) for x in leitura['cadastro']])
        c, _t = rodar(outra, ex2, rg2, tempfile.mkdtemp(prefix='fase1_'))
        confere('LP-N: cadastro diferente do das marcas para', c['parou_em'] == 'marcas do CHIRPS' and 'cadastro' in c['paradas'][0], c['paradas'])
        c, _t = rodar(leitura, dict(ex2, listas_chirps={}), rg2, tempfile.mkdtemp(prefix='fase1_'))
        confere('LP-N: marcas e listas juntas param', c['parou_em'] == 'marcas do CHIRPS' and 'só uma' in c['paradas'][0], c['paradas'])
        confere('satélite que não passou: sem teste da quebra de 1981',
                'satélite, quebra de 1981' not in r['quadros'] and r['escolhidos'][P]['satélite'] is None, r['escolhidos'])

        def refaz():
            return tempfile.mkdtemp(prefix='fase1_')
        PG.DEC.decidir = com_vereditos('troca', 'troca')
        r, _t = rodar(leitura, ex, regras, refaz())
        q = r['quadros'].get('satélite, quebra de 1981')
        confere('satélite que passou: a SH-1 roda; série curta demais, sem estação testável, não entra', q is not None
                and q['entra'] is False and q['testadas'] == 0 and q['sem_satélite'] == 'krigagem', q)
        confere('sem o satélite: fica o método sem satélite', r['escolhidos'][P] == {'sem_satélite': {'nome': 'krigagem',
                'método': 'krigagem', 'candidato': sem[0]}, 'satélite': None}, r['escolhidos'])
        PG.S8.testar = lambda *a, **k: dict(testar(*a, **k), entra=True)
        r, _t = rodar(leitura, ex, regras, refaz())
        confere('passou nas duas: satélite na grade, com o método sem satélite ao lado (PS-1)',
                r['escolhidos'][P]['satélite'] == {'nome': 'satélite', 'método': 'krigagem', 'candidato': com[0]}
                and r['escolhidos'][P]['sem_satélite']['nome'] == 'krigagem', r['escolhidos'])
        PG.DEC.decidir = com_vereditos('referência', 'troca')
        r, _t = rodar(leitura, ex, regras, refaz())
        confere('nenhum sem satélite passou: a referência é o método sem satélite',
                r['escolhidos'][P]['sem_satélite']['nome'] == 'referência' and
                r['quadros']['satélite, quebra de 1981']['sem_satélite'] == 'referência', r['escolhidos'])
    finally:
        PG.OBRIGATÓRIOS, PG.DEC.decidir, PG.S8.testar = real, dec, testar
        shutil.rmtree(pasta)


def t_nao_lido_derivado():
    raiz, lista, rl = arquivos_grandes()
    pasta = tempfile.mkdtemp(prefix='fase1_')
    real = LV.juntar
    try:
        def juntar(partes, regras=None, regras_leitura=None):     # [23/12/2026] juntar() ganhou o regras_leitura (AI-1)
            out = real(partes, regras, regras_leitura)
            out['não_lidos'] = out['não_lidos'] + [{'arquivo': os.path.join(pasta, 'derivados/x/g0.zip'),
                                                    'rede': 'INMET convencionais', 'motivo': 'teste'}]
            return out
        LV.juntar = juntar
        try:
            PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
            confere('ZIP derivado não lido para a rodada', False, 'sem erro')
        except ValueError as e:
            confere('ZIP derivado não lido para a rodada', 'derivado' in str(e), e)
    finally:
        LV.juntar = real
        shutil.rmtree(raiz)
        shutil.rmtree(pasta)


def t_fase1_ate_dobras():
    ent = TF.base()
    a = V.fase1(TF.volume(ent), TF.REGRAS, completa=True)
    b = V.fase1(TF.volume(ent), TF.REGRAS, completa=True, até_dobras=True)
    confere('até_dobras: para depois das dobras', b['estado'] == 'dobras' and 'validação' not in b['etapas'], b['estado'])
    confere('até_dobras: as mesmas dobras e séries', a['etapas']['dobras'] == b['etapas']['dobras']
            and set(b['limpo']) == set(a['séries_da_grade']) | {k for k in b['limpo'] if k[1] not in a['etapas']['dobras']['grupo']})
    confere('até_dobras: devolve o cadastro e os marcados', b.get('cadastro') and 'marcados' in b)


def t_radiacao_no_programa():
    """[23/12/2026] Item (5) da fila de código: a radiação solar das convencionais no programa (OQ-1) e a parada da BI-1."""
    import teste_radiacao_d39 as TR
    RS = 'radiação solar'
    ev, regras = TR.entrada()
    leitura = {k: ev.get(k) for k in ('cadastro', 'séries', 'vento', 'janela_das_automáticas', 'insolação')}
    extras = {k: v for k, v in ev.items() if k not in leitura}
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    regras['interpolação'] = copy.deepcopy(RG.regras()['interpolação'])
    regras['concorrentes'] = [{'variável': RS, 'nome': n, 'método': m, 'candidatos': [{'variável': RS}]}
                              for n, m in (('referência', 'ADW'), ('outro', 'IDW'))]
    real, pasta = PG.OBRIGATÓRIOS, tempfile.mkdtemp(prefix='fase1_')
    try:
        PG.OBRIGATÓRIOS = {RS: ()}
        confere('nenhuma variável sem código', PG.SEM_CÓDIGO == {}, PG.SEM_CÓDIGO)
        r, _t = rodar(leitura, extras, regras, pasta)
        ests = {st for st in PG.carrega(pasta, f'P7 {RS} referência blocos')['erros'].por_estacao}
        confere('radiação solar: validada com as convencionais estimadas e com os piranômetros', {s[-2:] for s in ests}
                == {f'{x}{i}' for x in 'CA' for i in range(4)} and RS in r['quadros'], (ests, r['paradas']))
        with open(os.path.join(pasta, 'CONFERENCIA_DIA_INSOLACAO.csv'), encoding='utf-8') as f:
            confere('a tabela da conferência do dia sai num CSV', len(f.read().splitlines()) == 6)
        r, _t = rodar({k: v for k, v in leitura.items() if k != 'insolação'}, extras, regras, pasta)
        confere('sem a insolação da leitura: a radiação solar para', r['parou_em'] == 'P7' and 'insolação' in r['paradas'][0]
                and RS not in r['quadros'], r['paradas'])
        vazia = {k: s._replace(valor=np.full(len(s.valor), np.nan)) for k, s in leitura['insolação'].items()}
        r, _t = rodar(dict(leitura, insolação=vazia), extras, regras, pasta)
        with open(os.path.join(pasta, 'CONFERENCIA_DIA_INSOLACAO.csv'), encoding='utf-8') as f:
            confere('insolação sem nenhum valor: a radiação solar para na P7, e a tabela sai vazia', r['parou_em'] == 'P7'
                    and RS not in r['quadros'] and len(f.read().splitlines()) == 1, r['paradas'])
        um = {k: s._replace(dia=s.dia + 1) for k, s in leitura['insolação'].items()}
        r, _t = rodar(dict(leitura, insolação=um), extras, regras, pasta)
        with open(os.path.join(pasta, 'CONFERENCIA_DIA_INSOLACAO.csv'), encoding='utf-8') as f:
            confere('insolação fora da data nominal: a rodada inteira para e mostra (BI-1)', r['parou_em'] == 'P1-P6'
                    and 'AN-6' in r['paradas'][0] and f.read().splitlines()[1].endswith(',-1'), r['paradas'])
    finally:
        PG.OBRIGATÓRIOS = real
        shutil.rmtree(pasta)


def t_srtm_no_programa():
    """[23/12/2026] AL-F: o programa lê o arquivo das altitudes do SRTM; com ele, a rodada é a mesma de quando as altitudes vêm prontas."""
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    AS = PG.AS
    sem = {k: v for k, v in extras.items() if k != 'srtm'}
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        cam = os.path.join(pasta, 'srtm.csv')
        with open(cam, 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            w.writerow(AS.CAMPOS)
            for (rede, est), v in extras['srtm'].items():
                w.writerow((AS.DO_CADASTRO, rede, est, '', '', '', '' if v is None else repr(float(v)), '', 'sem SRTM' if v is None else 'confere'))
            w.writerow((AS.DO_BRDWGD, 'BR-DWGD chuva', '0', '', '', '', '1', '', 'altitude do modelo'))
        sha = hashlib.sha256(open(cam, 'rb').read()).hexdigest()
        a, _t = rodar(leitura, extras, dict(TF.REGRAS, concorrentes=[]), pasta)
        n = len(manifesto(pasta))
        b, _t = rodar(leitura, dict(sem, arquivo_srtm={'caminho': cam, 'sha256': sha}), dict(TF.REGRAS, concorrentes=[]), pasta)
        confere('AL-F: com o arquivo, a mesma rodada (nenhuma parte refeita), e a contagem das linhas', len(manifesto(pasta)) == n and
                a['paradas'] == b['paradas'] and b['srtm']['ignoradas_BR-DWGD'] == 1 and b['srtm']['lidas'] == len(extras['srtm']), (b['paradas'], b.get('srtm')))
        c, _t = rodar(leitura, dict(sem, arquivo_srtm={'caminho': cam}), dict(TF.REGRAS, concorrentes=[]), pasta)
        d, _t = rodar(leitura, dict(extras, arquivo_srtm={'caminho': cam, 'sha256': sha}), dict(TF.REGRAS, concorrentes=[]), pasta)
        confere('AL-F: o arquivo e as altitudes prontas juntos: para', d['parou_em'] == 'altitudes do SRTM' and 'só um' in d['paradas'][0], d['paradas'])
        confere('AL-F: SHA-256 diferente do fixado: para', c['parou_em'] == 'altitudes do SRTM' and 'SHA-256' in c['paradas'][0], c['paradas'])
    finally:
        shutil.rmtree(pasta)


def t_sem_status_no_programa():
    """[23/12/2026] SB-1: a contagem dos dias sem status da ANA sai num CSV da pasta."""
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    k = next(k for k in leitura['séries'] if k[:2] == ('ANA convencional', 'E06'))
    st = leitura['séries'][k].status.copy()
    com = np.flatnonzero(~np.isnan(leitura['séries'][k].valor))[:9]
    st[com] = 0
    leitura = dict(leitura, séries={**leitura['séries'], k: leitura['séries'][k]._replace(status=st)})
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        rodar(leitura, extras, dict(TF.REGRAS, status_ana_aceitos_no_principal=[0, 1], status_ana_sem_status=0, concorrentes=[]), pasta)
        with open(os.path.join(pasta, 'DIAS_SEM_STATUS_ANA.csv'), encoding='utf-8') as f:
            linhas = list(csv.DictReader(f))
        confere('SB-1: DIAS_SEM_STATUS_ANA.csv por estação e ano', sum(int(x['dias']) for x in linhas) == 9 and {(x['rede'], x['estação']) for x in linhas} ==
                {(k[0], str(k[1]))} and linhas[0]['aviso'] == 'sem status da ANA', linhas)
    finally:
        shutil.rmtree(pasta)


def t_quadro_no_programa():
    """[23/12/2026, item (9)] A P12 só roda com extras['quadro'], recebe os erros dos métodos escolhidos nos dois modos, e não derruba o resto
    quando para."""
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    obrig = {v: tuple(c['nome'] for c in TF.REGRAS['concorrentes'] if c['variável'] == v and c['nome'] != 'referência')
             for v in {c['variável'] for c in TF.REGRAS['concorrentes']}}
    real, sem_cod, orig, base = PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO, PG.QF.rodar, PG.GM.base
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = obrig, {}
        sem, _t = rodar(leitura, extras, TF.REGRAS, pasta)
        n = len(manifesto(pasta))
        confere('sem extras["quadro"], o quadro não roda', sem['quadro_final'] is None and not sem['paradas'], sem['paradas'])
        r, _t = rodar(leitura, dict(extras, quadro={'fonte': 'f'}), TF.REGRAS, pasta)
        confere('sem a malha, a P12 para e o resto fica igual', r['parou_em'] == 'P12' and r['quadro_final'] is None and 'malha' in r['paradas'][0]
                and r['escolhidos'] == sem['escolhidos'], r['paradas'])
        confere('pedir o quadro não refaz nenhuma parte', len(manifesto(pasta)) == n, manifesto(pasta)[n:])
        chamadas, bases = [], []
        PG.QF.rodar = lambda *x: (chamadas.append(x), {'linhas': []})[1]
        PG.GM.base = lambda *x: (bases.append(x), ('m', {}, 'r', 'a'))[1]
        q = {'fonte': 'f', 'malha': 'x.zip'}
        r, _t = rodar(dict(leitura, sem_dado_pela_data_final={'veio': 1}), dict(extras, quadro=q, listas_chirps={'2003-01': []}, covariaveis_estacao={'c': 1}, fonte_covariaveis='cov'), TF.REGRAS, pasta)
        x = chamadas[0]
        confere('a P12 recebe a fase, os escolhidos, a base, a fonte, as listas e as regras', len(chamadas) == 1 and x[1] == r['escolhidos'] and x[3] == ('m', 'r', 'a')
                and x[4] == 'f' and x[5] == {'2003-01': []} and x[6] == PG.NA.com_a_normal(TF.REGRAS) and x[7] == {'c': 1} and x[8] == pasta and x[12] is None and x[14] == {'veio': 1}
                and bases[0][1] is q and bases[0][3] == 'cov', x[3:])
        bons = True
        for modo in PG.MODOS:
            for var, e in r['escolhidos'].items():
                nome = e['sem_satélite']['nome']
                guardado = PG.carrega(pasta, f'P7 {var} {nome} {modo}')['erros'].por_estacao
                veio = x[2][modo][var][nome]
                bons &= set(guardado) == set(veio) and len(veio) > 0 and all(np.array_equal(veio[s][1], guardado[s][1]) for s in veio)
        confere('os erros dos escolhidos, dos blocos e de uma estação de fora', bons and set(x[2]) == set(PG.MODOS))
        confere('a P12 recebe as séries como foram lidas, para as listas das cópias (nº 496, item 6)', len(x) == 21 and
                set(x[20]) == set(leitura['séries']), len(x))
        confere('a saída em r["quadro_final"]', r['quadro_final'] == {'linhas': []} and not r['paradas'], r['paradas'])
        # [24/12/2026] F-1: os métodos calculados, os erros de cada um e a grade depois do quadro
        cand, erros_de, causas = x[15:18]
        nomes = {v: [c['nome'] for c in TF.REGRAS['concorrentes'] if c['variável'] == v and c['nome'] != 'satélite'] for v in r['escolhidos']}
        confere('F-1: os métodos sem satélite da fase 1, na ordem da lista', {v: list(c) for v, c in cand.items()} == nomes and causas is None and
                all(cand[v][e['sem_satélite']['nome']] == e['sem_satélite'] for v, e in r['escolhidos'].items()), cand)
        var, nome = next((v, n) for v, ns in nomes.items() for n in ns if n != r['escolhidos'][v]['sem_satélite']['nome'])
        guardado, veio = PG.carrega(pasta, f'P7 {var} {nome} blocos')['erros'].por_estacao, erros_de('blocos', var, nome)
        confere('F-1: os erros de um método não escolhido, já calculados', len(veio) > 0 and all(np.array_equal(veio[s][1], guardado[s][1]) for s in guardado))
        grades, da_grade = [], PG.GM.rodar
        PG.GM.rodar = lambda *x: (grades.append(x), {'meses': ['m']})[1]
        PG.QF.rodar = lambda *x: {'meses': x[12](['uma troca'])}
        try:
            r, _t = rodar(leitura, dict(extras, quadro=q, grade={'malha': 'x.zip'}), TF.REGRAS, pasta)
            confere('F-1: a grade roda uma vez, depois do quadro, com as trocas dele', len(grades) == 1 and grades[0][-1] == ['uma troca'] and r['quadro_final'] == {'meses': ['m']}
                    and r['grade'] == {'meses': ['m']}, grades)

            calc, vistas = PG.SC.calcular, []
            PG.SC.calcular = lambda *x: (vistas.append(x), [{'variável': x[2], 'região': 'nova'}])[1]
            PG.QF.rodar = lambda *x: {'trocas': [{'variável': var, 'nome': nome}]}
            try:
                r, _t = rodar(leitura, dict(extras, quadro=q), TF.REGRAS, pasta)
                with open(os.path.join(pasta, 'SERIES_CURTAS.csv'), encoding='utf-8') as f:
                    curtas = list(csv.DictReader(f))
                confere('F-1: as séries curtas da variável trocada saem de novo, com as trocas; as outras ficam', len(vistas) == 1 and vistas[0][2] == var and
                        vistas[0][6] == [{'variável': var, 'nome': nome}] and [x['região'] for x in curtas if x['variável'] == var] == ['nova'] and
                        len(curtas) == len(r['leituras']['séries curtas']), (vistas and vistas[0][2:], curtas[:2]))
            finally:
                PG.SC.calcular = calc

            def quebra(*x):
                raise ValueError('quebrou')
            PG.QF.rodar = quebra
            r, _t = rodar(leitura, dict(extras, quadro=q, grade={'malha': 'x.zip'}), TF.REGRAS, pasta)
            confere('se o quadro para, a grade não sai com o método errado', len(grades) == 1 and r['grade'] is None and any('método de cada pixel' in p for p in r['paradas']), r['paradas'])
            r, _t = rodar(leitura, dict(extras, grade={'malha': 'x.zip'}), TF.REGRAS, pasta)
            confere('sem pedir o quadro, a grade nacional', len(grades) == 2 and grades[1][-1] == () and not r['paradas'], r['paradas'])
        finally:
            PG.GM.rodar = da_grade
    finally:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO, PG.QF.rodar, PG.GM.base = real, sem_cod, orig, base
        shutil.rmtree(pasta)


# [23/12/2026] AI-1 (nº 323): a P0 aplica a regra com tudo junto, e a tabela segue para o encadeamento
def t_data_final():
    """[24/12/2026] Item 3 do código único: a primeira rodada usa só dados de estação até 31/12/2025, também no controle de qualidade."""
    P, fim = PG.P, date(2025, 12, 31)
    confere('data final: 31/12/2025, fixa no programa', PG.DATA_FINAL == fim, PG.DATA_FINAL)
    d0 = fim.toordinal()

    def serie(ini, n, nada=False):
        d = np.arange(ini, ini + n, dtype=np.int32)
        v = np.full(n, np.nan) if nada else np.arange(n, dtype=float)
        return K.Serie(*[{'dia': d, 'valor': v}.get(c, np.zeros(n, np.int8)) for c in K.Serie._fields])

    def vento(ini, n):
        d = np.arange(ini, ini + n, dtype=np.int32)
        return K.Vento(*[d if c == 'dia' else np.ones(n) for c in K.Vento._fields])
    sol = LV.Insolacao(np.arange(d0 - 1, d0 + 3, dtype=np.int32), np.array([1.0, 2.0, 3.0, 4.0]))
    T1, T2, T3, A, B = ('ANA telemétrica', 'T1'), ('ANA telemétrica', 'T2'), ('ANA telemétrica', 'T3'), ('INMET automática', 'A'), ('INMET convencional', 'B')
    leitura = {'cadastro': [{'rede': r, 'estação': e} for r, e in (T1, T2, T3, A, B)] + [{'rede': 'ANA convencional', 'estação': 'V'}],
               'séries': {(*T1, P): serie(d0 + 1, 5), (*T2, P): serie(d0 + 1, 5), (*A, P): serie(d0 - 2, 6), (*B, P): serie(d0 - 9, 10),
                          (*T3, P): K.Serie(*[np.concatenate([a, b]) for a, b in zip(serie(d0 - 3, 4, True), serie(d0 + 1, 3))])},
               'janela_das_automáticas': {(*A, P): serie(d0 - 2, 6)}, 'vento': {A: vento(d0 - 1, 4)}, 'insolação': {B: sol}, 'outra': 1}
    copia = copy.deepcopy(leitura)
    guardada = {'guardados': [{'estações': ['T1']}, {'estações': ['ANA telemétrica|T2', 'INMET automática|A']}, {'estações': ['B']}, {'estações': ['T3', 'V']},
                              {'estações': ['V']}]}
    r = PG.recorta(leitura, fim, guardada)
    todos = [x for n in ('séries', 'janela_das_automáticas', 'vento', 'insolação') for x in r[n].values()]
    confere('data final: nenhum dia depois dela, e o próprio dia fica', max(int(x.dia.max()) for x in todos) == d0 and
            [int(x.dia[-1]) for x in (r['séries'][(*A, P)], r['vento'][A], r['insolação'][B])] == [d0] * 3)
    a = r['séries'][(*A, P)]
    confere('os dias até ela não mudam, em todos os campos', all(np.array_equal(x[:3], y, equal_nan=x.dtype.kind == 'f') for x, y in zip(leitura['séries'][(*A, P)], a))
            and r['insolação'][B].valor.tolist() == [1.0, 2.0] and len(r['séries'][(*B, P)].dia) == 10, a)
    confere('a série que fica sem nenhum dia sai; o cadastro e o resto não mudam', set(r['séries']) == {(*A, P), (*B, P), (*T3, P)} and
            r['cadastro'] == copia['cadastro'] and r['outra'] == 1 and set(leitura['séries']) == set(copia['séries']))
    sem = r['sem_dado_pela_data_final']
    confere('sem dado por isso: quem só tinha valor depois da data; a que nunca teve valor não conta', sem['estações'] == [T1, T2, T3], sem)
    confere('locais guardados sem dado por isso: os que ficaram sem nenhuma estação com valor', sem['locais_guardados'] == [('T1',), ('T3', 'V')]
            and sem['locais_guardados_no_total'] == 5 and sem['data_final'] == '2025-12-31', sem)
    vazia = PG.recorta({'cadastro': []}, fim, None)
    confere('leitura sem séries: nada quebra', vazia['sem_dado_pela_data_final']['estações'] == [] and vazia['cadastro'] == [])
    # no rodar(): o corte vem antes de tudo, a data do CHIRPS é a mesma, e a lista sai na pasta
    real = PG.p0, PG.CL.completar, PG.depois_da_leitura
    visto, pasta = [], tempfile.mkdtemp(prefix='fase1_')
    regras = {'satélite': {'início': date(1981, 1, 1)}, 'x': 1}
    try:
        PG.p0 = lambda lista, raiz, rl, rg, *a: (visto.append(rg), copy.deepcopy(leitura))[1]
        PG.CL.completar = lambda cad, ex, pasta: (ex, [])
        PG.depois_da_leitura = lambda l, ex, rg, *a: (visto.append((l, rg)), {'parou_em': None, 'paradas': []})[1]
        x = PG.rodar([], '', {}, regras, {'guardada': guardada}, pasta)
        l, rg = visto[1]
        confere('no programa: a leitura chega cortada ao controle de qualidade', set(l['séries']) == set(r['séries']) and l['sem_dado_pela_data_final'] == sem)
        confere('no programa: a data final do CHIRPS é a mesma, e as regras de quem chama não mudam', rg['satélite'] == {'início': date(1981, 1, 1), 'fim': fim}
                and visto[0] == rg and 'fim' not in regras['satélite'], rg)
        confere('no programa: a contagem na saída', x['sem_dado_pela_data_final'] == sem)
        with open(os.path.join(pasta, 'SEM_DADO_PELA_DATA_FINAL.csv'), encoding='utf-8', newline='') as f:
            g = list(csv.DictReader(f))
        confere('no programa: o CSV, com o local guardado', [(y['rede'], y['estação'], y['guardada']) for y in g] ==
                [('ANA telemétrica', e, 'sim') for e in ('T1', 'T2', 'T3')] and g[0]['data_final'] == '2025-12-31', g)
        for outra in (date(2026, 11, 30), date(2024, 12, 31)):
            try:
                PG.rodar([], '', {}, {'satélite': {'fim': outra}}, {}, pasta)
                confere('outra data final do CHIRPS: para', False, outra)
            except ValueError as e:
                confere('outra data final do CHIRPS: para', '2025-12-31' in str(e), e)
    finally:
        PG.p0, PG.CL.completar, PG.depois_da_leitura = real
        shutil.rmtree(pasta)
    # de ponta a ponta: as séries cortadas passam pelo controle de qualidade, com guardada sem dado
    leitura, extras, _ev = leitura_e_extras()
    ks = sorted(leitura['séries'], key=str)
    guard = {str(e).split('|')[-1] for g in extras['guardada']['guardados'] for e in g['estações']}
    alvo = next(k for k in ks if str(k[1]) in guard and k[2] == P)
    corte = max(int(s.dia.max()) for s in leitura['séries'].values())
    depois = leitura['séries'][alvo]
    so = dict(leitura, séries={k: (depois._replace(dia=depois.dia + (corte - int(depois.dia.min()) + 1)) if k[:2] == alvo[:2] and k == alvo else s)
                               for k, s in leitura['séries'].items() if k == alvo or k[:2] != alvo[:2]})
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        x = PG.recorta(so, date.fromordinal(corte), extras['guardada'])
        confere('guardada só com dado depois da data: contada', alvo[:2] in x['sem_dado_pela_data_final']['estações'] and
                len(x['sem_dado_pela_data_final']['locais_guardados']) == 1, x['sem_dado_pela_data_final'])
        r, _t = rodar(x, dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura), até='normais'), TF.REGRAS, pasta)
        fase = PG.carrega(pasta, 'P1-P6')
        confere('e a rodada segue sem ela, que não entra na grade', r['parou_em'] == 'normais' and not any(k[:2] == alvo[:2] for k in fase['séries_da_grade']) and
                not any(k[:2] == alvo[:2] for k in fase['limpo']), r['paradas'])
    finally:
        shutil.rmtree(pasta)


def t_grade_no_programa():
    """[23/12/2026, item (7)] A P10 só roda com extras['grade'], recebe a fase, os escolhidos, as covariáveis e a fonte, e não derruba
    o resto quando para."""
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    obrig = {v: tuple(c['nome'] for c in TF.REGRAS['concorrentes'] if c['variável'] == v and c['nome'] != 'referência')
             for v in {c['variável'] for c in TF.REGRAS['concorrentes']}}
    real, sem_cod, orig = PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO, PG.GM.rodar
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = obrig, {}
        sem, _t = rodar(leitura, dict(extras, fonte_covariaveis='fonte'), TF.REGRAS, pasta)
        n = len(manifesto(pasta))
        confere('sem extras["grade"], a grade não roda', sem['grade'] is None and not sem['paradas'], sem['paradas'])
        r, _t = rodar(leitura, dict(extras, grade={'malha': 'x.zip'}, fonte_covariaveis='fonte'), TF.REGRAS, pasta)
        confere('faltando variável escolhida, a P10 para e o resto fica igual', r['parou_em'] == 'P10' and r['grade'] is None and
                'seis variáveis' in r['paradas'][0] and r['quadros'] == sem['quadros'] and r['escolhidos'] == sem['escolhidos'],
                r['paradas'])
        confere('pedir a grade não refaz nenhuma parte da P1 à P9', len(manifesto(pasta)) == n, manifesto(pasta)[n:])
        chamadas = []
        PG.GM.rodar = lambda *x: (chamadas.append(x), {'máscara': {}, 'meses': []})[1]
        ent = {'malha': 'x.zip'}
        r, _t = rodar(leitura, dict(extras, grade=ent, covariaveis_estacao={'c': 1}, fonte_covariaveis='fonte'), TF.REGRAS, pasta)
        fase = PG.carrega(pasta, 'P1-P6')
        x = chamadas[0]
        confere('a P10 recebe o que a fase 1 escolheu', len(chamadas) == 1 and set(x[0]['séries_da_grade']) == set(fase['séries_da_grade'])
                and x[1] == r['escolhidos'] and x[2] is ent and x[3] == PG.NA.com_a_normal(TF.REGRAS) and x[4] == {'c': 1} and x[5] == 'fonte'
                and x[6] == pasta and x[7] is PG.parte and x[8] is PG.chave, x[1:])
        confere('a saída da P10 em r["grade"]', r['grade'] == {'máscara': {}, 'meses': []} and not r['paradas'], r['paradas'])
        confere('a chave da fase é a da P1-P6 no manifesto', x[9] == [m['chave'] for m in manifesto(pasta) if m['parte'] == 'P1-P6'][-1])
    finally:
        PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO, PG.GM.rodar = real, sem_cod, orig
        shutil.rmtree(pasta)


def t_ai1():
    raiz, lista, inv = T.preparar()
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        TV.grande(raiz, lista, inv)
        TV.do_inmet(raiz, lista, inv)
        rl = TV.corrigidas(raiz, lista, inv)
        esp = LV.ler(lista, raiz, rl, regras=T.REGRAS)
        obt = PG.p0(lista, raiz, rl, T.REGRAS, pasta, partes_bdmep=3, partes_automáticas=2)
        x = {r['posto']: r['dias_retirados'] for r in obt['postos_da_ANA_do_INMET']}
        confere('AI-1: a P0 retira os dias e traz a tabela', x.get('2052003') == 400 and x.get('2052004') == 400, x)
        p = TV.diferenca(sem_avisos(TV.em_linhas(esp)), sem_avisos(TV.em_linhas(obt)))
        confere('AI-1: P0 dividida por estação = leitura inteira, com postos retirados', not p, p)
    finally:
        shutil.rmtree(raiz)
        shutil.rmtree(pasta)
    leitura, extras, _ev = leitura_e_extras()
    extras = dict(extras, camadas=aprova_tudo(leitura), camada_da_estação=camadas_de(leitura))
    tabela = [{'rede': 'ANA convencional', 'posto': 'X', 'dias_retirados': 1, 'dias_que_ficam': 0}]
    visto, real = [], PG.V.fase1
    PG.V.fase1 = lambda entradas, *a, **k: (visto.append(entradas.get('postos_da_ANA_do_INMET')),
                                            {'estado': 'parado', 'parada': 'só a conferência'})[1]
    pasta = tempfile.mkdtemp(prefix='fase1_')
    try:
        rodar(dict(leitura, postos_da_ANA_do_INMET=tabela), extras, TF.REGRAS, pasta)
    finally:
        PG.V.fase1 = real
        shutil.rmtree(pasta)
    confere('AI-1: a tabela da leitura chega ao encadeamento', visto == [tabela], visto)


for t in (t_p0, t_ai1, t_fase1_ate_dobras, t_p1_a_p8, t_paradas, t_fontes, t_lista_e_chaves, t_escolha_uma_vez, t_parada_e_contagens, t_parcelas, t_leitor_ligado, t_anomalia_ligada, t_anomalia_usa_a_krigagem, t_satelite_no_programa, t_grade_no_programa, t_quadro_no_programa, t_data_final, t_sem_status_no_programa, t_srtm_no_programa, t_radiacao_no_programa, t_nao_lido_derivado):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        import traceback
        FALHAS.append(t.__name__)
        print('FALHOU (exceção) em', t.__name__, repr(e))
        traceback.print_exc()
print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
sys.exit(1 if FALHAS else 0)
