"""Teste sintético do tempo_d39.py (hora de cada etapa no LOG) e do RESUMO_RODADA.json quando a rodada não termina. Escrito ANTES do código (regra 5).
Dados inventados; sem Earth Engine, sem rede, sem dado real; grava só em pastas temporárias.
Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_tempo_d39.py"""
import contextlib
import copy
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

FALHAS, OK = [], []
DO_ENCADEAMENTO = ['cadastro e altitude', 'duplicatas', 'gêmeas, ilhas e janela das automáticas', 'deslocamento', 'controle de qualidade',
                   'tamanho mínimo e dobras', 'vento, normais e meses marcados do satélite', 'gravar a parte no disco']


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:1500])


def com_log(f, *a, **k):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        r = f(*a, **k)
    return r, s.getvalue()


def t_tempo():
    import tempo_d39 as TE
    visto = []

    def tudo():
        TE.passo('fora de etapa')                                      # sem etapa aberta: não faz nada
        TE.comeca(lambda: visto.append(TE.onde()))
        with TE.etapa('A'):
            TE.passo('um')
            TE.passo('dois')
        with TE.etapa('B'):
            pass
    _r, log = com_log(tudo)
    linhas = log.splitlines()
    confere('LOG: uma linha no início e uma no fim de cada etapa, na ordem', [re.sub(r'^\d\d:\d\d:\d\d ', '', re.sub(r' \([\d.]+ min\)$', '', x)) for x in linhas] ==
            ['início: A', 'início: A > um', 'fim: A > um', 'início: A > dois', 'fim: A > dois', 'fim: A', 'início: B', 'fim: B'], log)
    confere('LOG: hora de Brasília em toda linha, e a duração no fim', all(re.match(r'\d\d:\d\d:\d\d ', x) for x in linhas) and all(('min)' in x) == ('fim' in x) for x in linhas), log)
    es = TE.etapas()
    confere('etapas: nome, início, fim e segundos, com o fuso', [e['etapa'] for e in es] == ['A', 'A > um', 'A > dois', 'B'] and
            all(e['início'].endswith('-03:00') and e['fim'].endswith('-03:00') and e['segundos'] >= 0 and e['terminou'] for e in es), es)
    confere('aviso a cada mudança, com o lugar', visto[:4] == ['A', 'A > um', 'depois de A > um', 'A > dois'] or
            (visto[0] == 'A' and 'A > um' in visto and 'A > dois' in visto and visto[-1] == 'depois de B'), visto)

    def cai():
        TE.comeca()
        with TE.etapa('A'):
            TE.passo('um')
            raise ZeroDivisionError
    try:
        com_log(cai)
        confere('erro dentro da etapa: sobe', False)
    except ZeroDivisionError:
        confere('erro dentro da etapa: não conta como terminada, e o lugar fica', TE.onde() == 'A > um' and not any(e['terminou'] for e in TE.etapas()), (TE.onde(), TE.etapas()))

    def para():
        TE.comeca()
        with TE.etapa('A'):
            TE.passo('um')
            TE.passo('dois')
            TE.parou()
        TE.parou()                                                      # fora de etapa: não faz nada
        with TE.etapa('B'):
            pass
    _r, log = com_log(para)
    confere('parada do protocolo: a etapa em que parou não conta como terminada', TE.terminadas() == ['A > um', 'B'] and 'interrompida: A > dois' in log and
            'interrompida: A (' in log, (TE.terminadas(), log))
    TE.comeca()
    confere('começar de novo zera', TE.etapas() == [] and TE.onde() == 'antes da primeira etapa')


def t_caminho():
    """A 2ª ida inventada, com o teste das camadas de verdade: as etapas das duas passagens, e nenhuma pista da decisão das camadas."""
    import programa_fase1_d39 as PG
    import regras_producao_d39 as RG
    import tempo_d39 as TE
    import teste_etapas_fase1_d39 as TF
    pasta = tempfile.mkdtemp(prefix='tempo_')
    try:
        ev = TF.volume(TF.base())                                        # o caso da peça 4 do teste_programa_fase1_d39
        leitura = {k: ev.get(k) for k in ('cadastro', 'séries', 'vento', 'janela_das_automáticas')}
        extras = {k: v for k, v in ev.items() if k not in leitura}
        for c in leitura['cadastro']:
            c['região'] = c.get('região') or 'Sul'
        camadas = {(c['rede'], c['estação']): 'B' if c['rede'] == 'GHCN-Daily' else 'A' for c in leitura['cadastro']}
        g = next(k for k in leitura['séries'] if k[2] == 'precipitação')
        cad = next(c for c in leitura['cadastro'] if c['estação'] == g[1])
        leitura = dict(leitura, cadastro=leitura['cadastro'] + [dict(cad, rede='GHCN-Daily', estação='Z9', latitude=cad['latitude'] + 0.3)],
                       séries=dict(leitura['séries']))
        leitura['séries'][('GHCN-Daily', 'Z9', 'precipitação')] = leitura['séries'][g]
        real, TFR = RG.regras(), TF.REGRAS
        regras = dict({k: real[k] for k in ('sorteios', 'semente', 'bloco_graus', 'casas_decimais_da_coordenada', 'nível_do_ic',
                                            'soma_no_numerador_e_no_denominador_do_p', 'regiões', 'climas')}, **copy.deepcopy(TFR))
        ref = next(c for c in TFR['concorrentes'] if c['nome'] == 'referência')
        regras.update(sorteios=200, tamanho_da_família=real['tamanho_da_família'], concorrentes=TFR['concorrentes'] + [
            dict(ref, variável=v) for v in real['tamanho_da_família'] if not any(c['variável'] == v and c['nome'] == 'referência' for c in TFR['concorrentes'])])
        extras = dict(extras, srtm=dict(extras['srtm'], **{}), camada_da_estação=camadas | {('GHCN-Daily', 'Z9'): 'B'},
                      coordenadas=list(extras['coordenadas']) + [{'estação': 'Z9', 'rede': 'GHCN-Daily', 'dentro_do_brasil': True, 'distância_à_divisa_km': 0.0}],
                      climas={(c['rede'], c['estação']): real['climas'][0] for c in leitura['cadastro']})
        extras['srtm'][('GHCN-Daily', 'Z9')] = 100.0
        TE.comeca()
        r, log = com_log(PG.depois_da_leitura, leitura, dict(extras, até='normais'), regras, pasta)
        nomes = [e['etapa'] for e in TE.etapas()]
        confere('2ª ida inventada: para nas normais', r['parou_em'] == 'normais', r['paradas'])
        for raiz in ('teste das camadas', 'P1-P6'):
            delas = [n.split(' > ')[1] for n in nomes if n.startswith(raiz + ' > ')]
            confere(f'{raiz}: todas as etapas do encadeamento, na ordem', [n for n in delas if n in DO_ENCADEAMENTO] == DO_ENCADEAMENTO, delas)
            confere(f'{raiz}: início e fim no LOG', f'início: {raiz}\n' in log and f'fim: {raiz} (' in log)
        so = [n for n in nomes if n.startswith('teste das camadas > ') and 'fontes' in n]
        confere('camadas: as métricas de cada variável e, numa etapa só, o que depende da decisão', so[-1] == 'teste das camadas > fontes juntas, decisão e leituras ao lado' and
                len(so) >= 2 and all(n.startswith('teste das camadas > métricas das fontes, uma a uma: ') for n in so[:-1]), so)
        confere('todas terminaram', all(e['terminou'] for e in TE.etapas()), TE.etapas())
        sem_srtm = {k: v for k, v in extras.items() if k != 'srtm'}      # uma parada dentro da P1-P6 e outra dentro do teste das camadas
        for raiz, ex in (('teste das camadas', sem_srtm),
                         ('P1-P6', dict(sem_srtm, camadas={'decisão': [{'variável': 'precipitação', 'situação': 'nenhuma', 'entram': []}], 'climas': {}}))):
            TE.comeca()
            r, _log = com_log(PG.depois_da_leitura, leitura, dict(ex, até='normais'), regras, os.path.join(pasta, 'outra' + raiz[:1]))
            es = {e['etapa']: e['terminou'] for e in TE.etapas()}
            confere(f'parada do protocolo em {raiz}: não sai como terminada', r['parou_em'] == ('camadas' if raiz[0] == 't' else raiz) and es.get(raiz) is False and
                    es.get(raiz + ' > conferência das entradas') is True and es.get(raiz + ' > cadastro e altitude') is False, (r['parou_em'], r['paradas'], es))
    finally:
        shutil.rmtree(pasta)


FILHO = '''
import json, os, sys, time
sys.path.insert(0, {aqui!r})
from multiprocessing import get_context
import programa_fase1_d39 as PG
import rodada_fase1_d39 as RO
import tempo_d39 as TE
def dorme(_):
    time.sleep(120)
def rodar(lista, raiz, rl, regras, extras, pasta, processos):
    with TE.etapa('leitura (P0)'):
        pass
    with TE.etapa('teste das camadas'):
        TE.passo('duplicatas')
        TE.passo('deslocamento')
        open(os.path.join(pasta, 'pronto'), 'w').close()
        if {modo!r} == 'erro':
            raise RuntimeError('texto que só vai para o LOG')
        with get_context('fork').Pool(2) as p:
            p.map(dorme, range(4))
PG.rodar = rodar
sys.exit(RO.roda(sys.argv[1], sys.argv[2], '/nada', sys.argv[3], 2))
'''


def _filho(modo):
    import hashlib
    import programa_fase1_d39 as PG
    repo, pasta = tempfile.mkdtemp(prefix='tempo_r'), tempfile.mkdtemp(prefix='tempo_p')
    open(os.path.join(repo, 'srtm.csv'), 'w').write('x')
    ped = {'ida': 'cadastro', 'pode': 'inventado', 'codigo_sha256': PG.codigo_sha(), 'srtm': {'arquivo': 'srtm.csv', 'sha256': hashlib.sha256(b'x').hexdigest()},
           'marcas': None, 'continua_da_rodada': None}
    cam = os.path.join(repo, 'pedido.json')
    json.dump(ped, open(cam, 'w', encoding='utf-8'), ensure_ascii=False)
    prog = os.path.join(repo, 'filho.py')
    open(prog, 'w', encoding='utf-8').write(FILHO.format(aqui=AQUI, modo=modo))
    cmd = [sys.executable, '-B', prog, cam, repo, pasta]
    if modo == 'tempo':
        cmd = ['timeout', '-k', '20', '20'] + cmd                          # o mesmo comando do workflow, com 20 segundos
    f = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    try:
        if modo == 'morto':
            fim = time.time() + 60
            while not os.path.exists(os.path.join(pasta, 'pronto')) and time.time() < fim:
                time.sleep(0.1)
            time.sleep(0.5)
            f.send_signal(signal.SIGKILL)
        t = time.time()
        if modo == 'morto':
            f.wait(timeout=30)
            with contextlib.suppress(ProcessLookupError):
                os.killpg(f.pid, signal.SIGKILL)                              # os filhos do que morreu
        log = f.communicate(timeout=60)[0].decode()
        cam = os.path.join(pasta, 'RESUMO_RODADA.json')
        res = json.load(open(cam, encoding='utf-8')) if os.path.exists(cam) else None
        return f.returncode, log, res, time.time() - t, ped
    finally:
        with contextlib.suppress(ProcessLookupError):
            os.killpg(f.pid, signal.SIGKILL)
        shutil.rmtree(repo)
        shutil.rmtree(pasta)


def t_tempo_acaba():
    cod, log, res, seg, ped = _filho('tempo')
    confere('tempo esgotado: o resumo é gravado mesmo assim', res is not None and res['terminou_onde_devia'] is False and res['pedido'] == ped, (cod, log, res))
    if res:
        confere('tempo esgotado: diz onde parou', res['parou_em'] == 'teste das camadas > deslocamento', res['parou_em'])
        confere('tempo esgotado: diz o que terminou', res['terminou'] == ['leitura (P0)', 'teste das camadas > duplicatas'], res['terminou'])
        confere('tempo esgotado: o motivo', len(res['paradas']) == 1 and 'tempo acabou' in res['paradas'][0], res['paradas'])
        confere('tempo esgotado: as horas das etapas', len(res['etapas']) == 4 and res['etapas'][-1]['fim'] is None, res['etapas'])
    confere('tempo esgotado: a rodada sai com erro (124), logo depois, e o LOG diz', cod == 124 and seg < 35 and 'o tempo acabou' in log, (cod, seg, log))
    cod, log, res, _s, _p = _filho('morto')
    confere('morta sem aviso (memória, por exemplo): fica o último resumo, com o lugar', res is not None and res['parou_em'] == 'teste das camadas > deslocamento' and
            res['terminou_onde_devia'] is False and 'sem terminar' in res['paradas'][0], (cod, res))
    cod, log, res, _s, _p = _filho('erro')
    confere('erro do programa: o resumo diz o lugar, e o texto do erro só vai para o LOG', cod == 1 and res['parou_em'] == 'teste das camadas > deslocamento' and
            'texto que só' in log and 'texto que só' not in json.dumps(res, ensure_ascii=False) and 'RuntimeError' in res['paradas'][0], (cod, res))


def t_fim_normal():
    """Quem termina: o resumo de sempre, mais as etapas; e o sinal volta ao que era."""
    import rodada_fase1_d39 as RO
    import programa_fase1_d39 as PG
    import tempo_d39 as TE
    import hashlib
    repo, pasta, real = tempfile.mkdtemp(prefix='tempo_r'), tempfile.mkdtemp(prefix='tempo_p'), PG.rodar

    def rodar(*a, **k):
        with TE.etapa('leitura (P0)'):
            pass
        return {'parou_em': 'cadastro', 'paradas': ['x'], 'quadros': {}}
    try:
        open(os.path.join(repo, 's.csv'), 'w').write('x')
        ped = {'ida': 'cadastro', 'pode': 'inventado', 'codigo_sha256': PG.codigo_sha(), 'srtm': {'arquivo': 's.csv', 'sha256': hashlib.sha256(b'x').hexdigest()}, 'marcas': None,
               'continua_da_rodada': None}
        cam = os.path.join(repo, 'p.json')
        json.dump(ped, open(cam, 'w', encoding='utf-8'), ensure_ascii=False)
        PG.rodar, antes = rodar, signal.getsignal(signal.SIGTERM)
        cod, _log = com_log(RO.roda, cam, repo, '/nada', pasta, 1)
        res = json.load(open(os.path.join(pasta, 'RESUMO_RODADA.json'), encoding='utf-8'))
        confere('fim normal: código 0, parada certa e as etapas', cod == 0 and res['parou_em'] == 'cadastro' and res['terminou_onde_devia'] is True and
                [e['etapa'] for e in res['etapas']] == res['terminou'] == ['leitura (P0)'], res)
        confere('fim normal: o sinal volta ao que era, e não sobra arquivo parcial', signal.getsignal(signal.SIGTERM) == antes and os.listdir(pasta) == ['RESUMO_RODADA.json'], os.listdir(pasta))
    finally:
        PG.rodar = real
        shutil.rmtree(repo)
        shutil.rmtree(pasta)


def t_workflow():
    t = open(os.path.join(AQUI, '..', '..', '.github', 'workflows', 'fase1_d39.yml'), encoding='utf-8').read()
    confere('fila: 340 minutos na rodada, dentro dos 350 do trabalho', t.count('timeout -k 2m 340m python3') == 1 and '300m' not in t and 'timeout-minutes: 350' in t)


def t_qv4():
    import conferencia_qv4 as Q
    confere('os 9 módulos da QV-4 e as 3 dependências não mudaram', all(Q._sha(os.path.join(AQUI, n)) == s for n, s in {**Q.MODULOS, **Q.DEPENDENCIAS}.items()))


if __name__ == '__main__':
    for t in (t_tempo, t_caminho, t_tempo_acaba, t_fim_normal, t_workflow, t_qv4):
        try:
            t()
        except Exception as e:  # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('FALHOU (exceção) em', t.__name__, repr(e))
            traceback.print_exc()
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
