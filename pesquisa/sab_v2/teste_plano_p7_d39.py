"""Dados inventados: roda o plano trabalho por trabalho, cada um numa pasta nova, e compara com a rodada inteira."""
import copy, os, shutil, sys, tempfile
import numpy as np
import types, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# os ajudantes e os dados inventados do teste do programa, sem rodar os testes dele
_c = importlib.util.find_spec('teste_programa_fase1_d39').origin
T = types.ModuleType('T'); T.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_p0,')[0], _c, 'exec'), T.__dict__)
import plano_p7_d39 as PL
PG, TF, RG, AN, DE = T.PG, T.TF, T.RG, T.AN, T.DE

P = 'precipitação'
leitura, extras, _ev = T.leitura_e_extras()
extras = dict(extras, camadas=T.aprova_tudo(leitura), camada_da_estação=T.camadas_de(leitura), covariaveis_estacao={P: {}})
regras = copy.deepcopy(TF.REGRAS)
regras['krigagem'] = copy.deepcopy(RG.regras()['krigagem'])
regras['normais'] = dict(RG.regras()['normais'], ano_inicial=1900, ano_final=2100, anos_válidos_mínimos=1, dias_chuvosos_mínimos=1)
cands = [{'variável': P, 'modelo': m, 'vizinhas': v, 'covariáveis': ('altitude',)} for m, v in (('exponencial', 8), ('esférico', 4))]
regras['concorrentes'] = [c for c in regras['concorrentes'] if c['variável'] == P and c['nome'] == 'referência'] + [
    {'variável': P, 'nome': 'anomalia', 'método': 'anomalia', 'candidatos': AN.candidatos(regras, P)[:1] * 2},
    {'variável': P, 'nome': 'krigagem', 'método': 'krigagem', 'candidatos': cands},
    {'variável': P, 'nome': 'duas etapas', 'método': 'duas etapas', 'candidatos': DE.candidatos(regras, P)[:2]}]
PG.OBRIGATÓRIOS = {P: ('krigagem', 'anomalia', 'duas etapas')}
pastas = [tempfile.mkdtemp(prefix='plano_') for _ in range(2)]
inteira, junta = pastas
falhas = 0
def confere(c, t):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + t, flush=True); falhas += not c
try:
    certo, _ = T.rodar(leitura, extras, regras, inteira)
    T.rodar(leitura, dict(extras, até='normais'), regras, junta)
    ndob = len(set(PG.carrega(junta, 'P1-P6')['etapas']['dobras']['grupo'].values()))
    ondas = PL.plano(regras, {(P, 'krigagem'): ndob, (P, 'anomalia'): ndob})
    print('ondas:', [len(o) for o in ondas], 'dobras:', ndob)
    ruins = []
    for i, onda in enumerate(ondas):
        prontas = []
        for job in onda:                       # independentes: cada um parte só do que as ondas anteriores deixaram
            pasta = tempfile.mkdtemp(prefix='plano_'); pastas.append(pasta)
            PG.junta_manifestos(pasta, [junta])
            r, _ = T.rodar(leitura, dict(extras, parcela=job), regras, pasta)
            if r['paradas'] or r['parou_em']:
                ruins.append((i + 1, job, r['paradas']))
            else:
                prontas.append(pasta)
        if prontas:
            PG.junta_manifestos(junta, prontas, so=PL.so_da_validacao)
    confere(not ruins, f'todos os {sum(map(len, ondas))} trabalhos terminam, onda por onda {ruins[:2]}')
    r, _ = T.rodar(leitura, extras, regras, junta)
    confere(not r['paradas'] and repr(r['quadros']) == repr(certo['quadros']) and r['escolhidos'] == certo['escolhidos'],
            'a rodada final dá o mesmo quadro e a mesma escolha da rodada inteira')
    confere(len(ondas) == 6, 'seis ondas: escolha, junta, modos; o mesmo para a anomalia')
    confere(PL.so_da_validacao('P7 precipitação krigagem blocos 2 de 5') and PL.so_da_validacao(PG.MARCA_DOS_DADOS) and
            not PL.so_da_validacao('P1-P6') and not PL.so_da_validacao('P0 leitura BDMEP 1'), 'da máquina de cada trabalho só saem os pedaços e a marca')
finally:
    for x in pastas:
        shutil.rmtree(x, ignore_errors=True)
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
