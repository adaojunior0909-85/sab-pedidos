"""Teste das fontes separadas: o banco das covariáveis serve às estações; a grade precisa da fonte dos pixels (Earth Engine).
Rodar: python3 -I -B pesquisa/sab_v2/teste_fontes_separadas_d39.py"""
import copy
import os
import shutil
import sys
import tempfile
import types

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_c = os.path.join(AQUI, 'teste_programa_fase1_d39.py')                   # os ajudantes e os dados inventados, sem rodar os testes dele
T = types.ModuleType('T')
T.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_p0,')[0], _c, 'exec'), T.__dict__)
PG, TF = T.PG, T.TF
falhas = 0


def confere(nome, cond, extra=''):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + nome + ('' if cond else f'  {str(extra)[:300]}'))
    falhas += not cond


def tudo(pasta):
    leitura, extras, _ev = T.leitura_e_extras()
    extras = dict(extras, camadas=T.aprova_tudo(leitura), camada_da_estação=T.camadas_de(leitura), covariaveis_estacao={'c': 1})
    obrig = {v: tuple(c['nome'] for c in TF.REGRAS['concorrentes'] if c['variável'] == v and c['nome'] != 'referência')
             for v in {c['variável'] for c in TF.REGRAS['concorrentes']}}
    PG.OBRIGATÓRIOS, PG.SEM_CÓDIGO = obrig, {}
    chamadas = []
    PG.GM.rodar = lambda *x: (chamadas.append(x), {'máscara': {}, 'meses': []})[1]
    banco = PG.BC.Banco(os.path.join(pasta, 'nao-existe'))
    ent = {'malha': 'x.zip'}
    r, _t = T.rodar(leitura, dict(extras, grade=ent, fonte_covariaveis=banco), TF.REGRAS, pasta)
    confere('grade com só o banco: para no começo e diz o que falta', r['parou_em'] == 'entradas' and 'fonte_pixels' in r['paradas'][0] and not chamadas,
            (r['parou_em'], r['paradas']))
    confere('antes de qualquer conta', not T.manifesto(pasta) if os.path.exists(os.path.join(pasta, PG.MANIFESTO)) else True)
    r, _t = T.rodar(leitura, dict(extras, grade=ent, fonte_covariaveis=banco, fonte_pixels='pixels'), TF.REGRAS, pasta)
    confere('com as duas fontes, a grade recebe a dos pixels', len(chamadas) == 1 and chamadas[0][5] == 'pixels' and not r['paradas'],
            (r['paradas'], [x[5] for x in chamadas]))
    del chamadas[:]
    r, _t = T.rodar(leitura, dict(extras, grade=ent, fonte_covariaveis='do-ee'), TF.REGRAS, pasta)
    confere('com uma fonte só, que não é o banco, tudo como antes', len(chamadas) == 1 and chamadas[0][5] == 'do-ee', r['paradas'])
    del chamadas[:]
    sem = copy.deepcopy(TF.REGRAS)
    sem['concorrentes'] = [c for c in sem['concorrentes'] if not PG.pede_covariavel_no_pixel([c])]
    PG.OBRIGATÓRIOS = {}
    r, _t = T.rodar(leitura, dict(extras, grade=dict(ent, altitude_pixel=1), fonte_covariaveis=banco), sem, pasta)
    confere('sem covariável no pixel e com a altitude dada, o banco basta', r['parou_em'] != 'entradas' and chamadas and chamadas[0][5] is None,
            (r['parou_em'], r['paradas']))
    k = [c for c in TF.REGRAS['concorrentes'] if c['método'] in ('krigagem', 'anomalia')]
    confere('krigagem e anomalia com ERA5-Land ou CHIRPS pedem o pixel', PG.pede_covariavel_no_pixel(
        [{'candidatos': [{'covariáveis': ('altitude', 'ERA5-Land')}]}]) and PG.pede_covariavel_no_pixel(
        [{'candidatos': [{'krigagem': {'covariáveis': ('CHIRPS',)}}]}]) and not PG.pede_covariavel_no_pixel(
        [{'candidatos': [{'covariáveis': ('altitude',)}, {'estrato': 'Brasil'}]}]), len(k))


pasta = tempfile.mkdtemp(prefix='fontes_')
try:
    tudo(pasta)
except Exception as e:  # noqa: BLE001
    import traceback
    confere('exceção', False, repr(e))
    traceback.print_exc()
finally:
    shutil.rmtree(pasta)
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
