"""Teste da SB-1 lado a lado (comparacao_sb1_d39.py), escrito ANTES do código (regra 5). Dados inventados; sem Earth Engine, sem rede, sem dado real; grava
só em pastas temporárias. Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_comparacao_sb1_d39.py"""
import contextlib
import copy
import csv
import io
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np                                                                    # noqa: E402

import comparacao_sb1_d39 as CS                                                       # noqa: E402
import programa_fase1_d39 as PG                                                       # noqa: E402
import regras_producao_d39 as RG                                                      # noqa: E402
import teste_etapas_fase1_d39 as TF                                                   # noqa: E402

P = 'precipitação'
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:900])


def erro(f, *a, **k):
    try:
        f(*a, **k)
    except ValueError as e:
        return str(e)
    return ''


def ler(pasta, nome):
    with open(os.path.join(pasta, nome), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def rodar(leitura, extras, regras, pasta):
    with contextlib.redirect_stdout(io.StringIO()):
        return PG.depois_da_leitura(leitura, extras, regras, pasta)


def preparar():
    ev = TF.volume(TF.base())
    leitura = {'cadastro': ev['cadastro'], 'séries': ev['séries'], 'vento': ev.get('vento'), 'janela_das_automáticas': ev.get('janela_das_automáticas')}
    for c in leitura['cadastro']:
        c['região'] = c.get('região') or 'Sul'
    b = sorted({k[:2] for k in leitura['séries'] if k[0] == 'GHCN-Daily'})
    entra = [{'fonte': 'GHCN-Daily · B', 'situação': 'entra', 'regiões_fora': [], 'climas_fora': []}]
    camadas = {'decisão': [{'variável': v, 'situação': 'uma só aprovada', 'entram': entra} for v in sorted({k[2] for k in leitura['séries'] if k[0] == 'GHCN-Daily'})],
               'climas': {x: 'Cfa' for x in b}}
    extras = dict({k: v for k, v in ev.items() if k not in leitura}, camadas=camadas, covariaveis_estacao={},
                  camada_da_estação={(c['rede'], c['estação']): 'B' if c['rede'] == 'GHCN-Daily' else 'A' for c in leitura['cadastro']})
    k = next(k for k in leitura['séries'] if k[0] == 'ANA convencional' and k[2] == P and k[1] == 'E06')
    s = leitura['séries'][k]
    st, com = s.status.copy(), np.flatnonzero(~np.isnan(s.valor))
    st[com[:9]], st[com[9:14]] = 0, 2
    leitura = dict(leitura, séries={**leitura['séries'], k: s._replace(status=st)})
    regras = copy.deepcopy(TF.REGRAS)
    regras.update(status_ana_aceitos_no_principal=[0, 1], status_ana_sem_status=0, krigagem=copy.deepcopy(RG.regras()['krigagem']))
    ref = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência']
    cand = [{'variável': P, 'modelo': m, 'vizinhas': 8, 'covariáveis': ('altitude',)} for m in ('exponencial', 'esférico')]
    regras['normais'] = dict(RG.regras()['normais'], ano_inicial=1900, ano_final=2100, anos_válidos_mínimos=1, dias_chuvosos_mínimos=1)
    regras['concorrentes'] = ref + [{'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': cand},
                                    {'variável': P, 'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': PG.DE.candidatos(regras, P)},
                                    {'variável': P, 'nome': 'anomalia', 'método': 'anomalia', 'candidatos': PG.AN.candidatos(regras, P)[:1]}]
    return leitura, extras, regras


def t_programa():
    """Do começo ao fim: as contas novas só depois da escolha, só com o método escolhido e os parâmetros da conta principal."""
    leitura, extras, regras = preparar()
    guarda = PG.OBRIGATÓRIOS, PG.DEC.decidir, PG._p7
    chamadas = []
    decisoes = []

    def p7(fase, c, *a, **k):
        chamadas.append((c['nome'], len(c['candidatos'])))
        return guarda[2](fase, c, *a, **k)
    try:
        PG.OBRIGATÓRIOS, PG._p7 = {P: ('krigagem', 'duas etapas', 'anomalia')}, p7
        for ganha in ('referência', 'krigagem', 'duas etapas', 'anomalia'):
            def decide(erros, rg, marcados=None, ganha=ganha):
                decisoes.append(ganha)
                return [{'variável': P, 'concorrente': n, 'veredito': 'troca' if n == ganha else 'fica'} for n in ('krigagem', 'duas etapas', 'anomalia')]
            PG.DEC.decidir = decide
            pasta = tempfile.mkdtemp(prefix='sb1_')
            r0 = rodar(leitura, extras, regras, pasta)
            confere(f'{ganha}: a rodada principal chegou à decisão', r0['escolhidos'].get(P), r0['paradas'])
            antes = [x['parte'] for x in ler(pasta, PG.MANIFESTO)]
            confere(f'{ganha}: sem pedir, nada da comparação', not os.path.exists(os.path.join(pasta, 'SB1_ERROS.csv')) and 'comparação_SB1' not in r0)
            principal = {m: PG.carrega(pasta, f'P7 {P} {ganha} {m}') for m in PG.MODOS}
            chamadas.clear()
            decisoes.clear()
            r = rodar(leitura, dict(extras, comparação_SB1=True), regras, pasta)
            confere(f'{ganha}: a decisão e as partes da conta principal não mudam', [x['parte'] for x in ler(pasta, PG.MANIFESTO)] == antes and not decisoes and
                    repr(r['quadros']) == repr(r0['quadros']) and repr(r['escolhidos']) == repr(r0['escolhidos']), r['paradas'])
            confere(f'{ganha}: só o método escolhido, um candidato de cada vez', chamadas and {c[0] for c in chamadas} == {ganha} and {c[1] for c in chamadas} == {1}, chamadas)
            erros = ler(pasta, 'SB1_ERROS.csv')
            confere(f'{ganha}: os erros nos dois modos, no Brasil e nas regiões', {(x['método'], x['modo']) for x in erros} == {(ganha, m) for m in PG.MODOS} and
                    'Brasil' in {x['região'] for x in erros} and {x['unidade'] for x in erros} == {'mm/dia'} and len({x['região'] for x in erros}) > 1, erros[:2])
            confere(f'{ganha}: o programa devolve o mesmo que grava', len(r['comparação_SB1']['erros']) == len(erros) and not r['paradas'], r['paradas'])
            # a mesma conta, com as regras da principal, dá os mesmos erros: não se refaz nem se troca escolha nenhuma
            fase, c = PG.carrega(pasta, 'P1-P6'), next(x for x in regras['concorrentes'] if x['nome'] == ganha)
            params = None
            if ganha == 'anomalia':                                                   # ES-1: as escolhas gravadas dos outros
                meus = regras['concorrentes']
                saidas = {n: PG.carrega(pasta, f'P7 {P} {n} blocos') for n in ('krigagem', 'duas etapas')}
                params = PG.AN.parametros(fase['etapas']['dobras'], P, **PG._escolhas_para_a_anomalia(P, meus, saidas))
            for m in PG.MODOS:
                e = CS.validacao(fase, c, principal[m], PG.NA.com_a_normal(regras), {}, params, m, 1).por_estacao
                g = principal[m]['erros'].por_estacao
                confere(f'{ganha}, {m}: com as regras da principal, os mesmos erros', set(e) == set(g) and
                        all(np.array_equal(e[s][0], g[s][0]) and np.array_equal(e[s][1], g[s][1]) for s in g))
            if ganha == 'krigagem':
                x = {s['dobra']: s['candidato'] for s in principal['blocos']['escolhas']}
                troca = dict(principal['blocos'], escolhas=[dict(s, candidato=1 - s['candidato']) for s in principal['blocos']['escolhas']])
                e = CS.validacao(fase, c, troca, regras, {}, None, 'blocos', 1).por_estacao
                confere('krigagem: o candidato de cada dobra é o que foi escolhido na principal', x and
                        any(not np.array_equal(e[s][1], principal['blocos']['erros'].por_estacao[s][1]) for s in e))
            contas = {'principal': pasta, 'status 1': os.path.join(pasta, 'SB1', 'status 1'), 'status 0, 1 e 2': os.path.join(pasta, 'SB1', 'status 0, 1 e 2')}
            if ganha == 'referência':
                contagens(pasta, contas)
            shutil.rmtree(pasta)
    finally:
        PG.OBRIGATÓRIOS, PG.DEC.decidir, PG._p7 = guarda


def contagens(pasta, contas):
    q = {(x['rede'], x['região']): x for x in ler(pasta, 'SB1_SERIES.csv') if x['variável'] == P}
    x = q[('todas', 'Brasil')]
    for c, onde in contas.items():
        f = PG.carrega(onde, 'P1-P6')
        certo = sum(int((~np.isnan(s.valor)).sum()) for k, s in f['limpo'].items() if k[2] == P and k[1] in f['etapas']['dobras']['grupo'])
        confere(f'contagem, {c}: os dias das séries limpas da grade', int(x[f'dias, {c}']) == certo, (x, certo))
        soma = sum(int(v[f'dias, {c}']) for (r, g), v in q.items() if r == 'todas' and g != 'Brasil')
        confere(f'contagem, {c}: a soma das regiões é o Brasil', soma == certo, soma)
    n = {c: int(x[f'dias, {c}']) for c in contas}
    confere('contagem: tirar os dias sem status diminui', n['status 1'] < n['principal'], n)
    confere('contagem: valor e diferença lado a lado', int(x['diferença de dias, status 1']) == n['status 1'] - n['principal'] and
            abs(float(x['diferença de dias %, status 1']) - 100 * (n['status 1'] - n['principal']) / n['principal']) < 0.051, x)
    nn = ler(pasta, 'SB1_NORMAIS.csv')
    confere('normais: 12 meses por região e no Brasil, com as três contas', nn and {int(y['mês']) for y in nn} == set(range(1, 13)) and
            all(f'com_normal, {c}' in nn[0] for c in contas) and 'Brasil' in {y['região'] for y in nn}, nn[:1])


def t_lados():
    confere('falta da conta principal é erro', 'principal' in erro(CS.lado_a_lado, {'status 1': 'x'}))
    e = {'principal': {'a': (np.array([1, 2, 3]), np.array([1.0, -1.0, 9.0]))},
         'status 1': {'a': (np.array([1, 2]), np.array([2.0, -2.0])), 'b': (np.array([1]), np.array([5.0]))}}
    r = CS.erros_lado_a_lado(e, {'a': 'Sul', 'b': 'Norte'})
    b = next(y for y in r if y['região'] == 'Brasil')
    confere('erros só nos dias em comum', b['dias em comum'] == 2 and b['estações'] == 1 and abs(b['RMSE, principal'] - 1) < 1e-9 and
            abs(b['RMSE, status 1'] - 2) < 1e-9 and abs(b['diferença de RMSE, status 1'] - 1) < 1e-9 and b['diferença de RMSE %, status 1'] == 100.0, r)
    confere('erros: as duas regras da SB-1', CS.CONTAS == {'principal': [0, 1], 'status 1': [1], 'status 0, 1 e 2': [0, 1, 2]})
    confere('erros sem nenhum dia em comum: nenhuma linha', CS.erros_lado_a_lado({'principal': {}, 'status 1': {}}, {}) == [])


def t_paradas():
    leitura, extras, regras = preparar()
    r = {'escolhidos': {}, 'quadros': {}}
    confere('sem o método da precipitação escolhido, para e diz', 'escolhido' in erro(CS.comparar, r, leitura, extras, regras, '/nada', 1))
    ruins = dict(regras, status_ana_aceitos_no_principal=[1])
    confere('conta principal com outro status é erro', 'principal' in erro(CS.comparar, dict(r, escolhidos={P: {}}), leitura, extras, ruins, '/nada', 1))


if __name__ == '__main__':
    for t in (t_lados, t_paradas, t_programa):
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                t()
        except Exception as e:  # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('FALHOU (exceção) em', t.__name__, repr(e))
            traceback.print_exc(file=sys.stdout)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
