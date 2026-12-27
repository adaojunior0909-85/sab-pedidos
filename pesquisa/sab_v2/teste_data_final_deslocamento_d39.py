"""Dados inventados: a data corrigida em mais um dia (DS-1) não pode passar da data final da rodada (27/12/2026: a ida "covariáveis" do nº 516
parou em "parte banco 2026", porque uma medida de 31/12/2025 foi para 01/01/2026 depois do corte da leitura).
Rodar: python3 -B pesquisa/sab_v2/teste_data_final_deslocamento_d39.py"""
import os
import shutil
import sys
import types
from datetime import date

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_c = os.path.join(AQUI, 'teste_banco_anos_antigos_d39.py')               # os ajudantes, sem rodar os testes dele
TA = types.ModuleType('TA')
TA.__file__ = _c
exec(compile(open(_c, encoding='utf-8').read().split('\nfor t in (t_igual_ao_ler,')[0], _c, 'exec'), TA.__dict__)
TF_, T, PG, confere, nova, P = TA.TF_, TA.T, TA.PG, TA.confere, TA.nova, TA.P
import compacto_d39 as K                                                 # noqa: E402
import encadeamento_volume_d39 as V                                      # noqa: E402

FIM = date(1990, 12, 31)


def t_corta():
    d = np.arange(FIM.toordinal() - 3, FIM.toordinal() + 2, dtype=np.int32)
    z = np.zeros(5, np.int16)
    s = K.Serie(d, np.arange(5.0), z, z)
    so_depois = K.Serie(d[4:], np.ones(1), z[:1], z[:1])
    dentro = K.Serie(d[:4], np.ones(4), z[:4], z[:4])
    veio, fora = V._ate_a_data_final({('R', 'a', P): s, ('R', 'b', P): so_depois, ('R', 'c', P): dentro}, FIM.isoformat())
    confere(sorted(veio) == [('R', 'a', P), ('R', 'c', P)] and fora == 2, 'a série que só tinha dias depois sai, e a contagem é a dos dias', (sorted(veio), fora))
    confere(veio[('R', 'a', P)].dia.tolist() == d[:4].tolist() and veio[('R', 'a', P)].valor.tolist() == [0.0, 1.0, 2.0, 3.0], 'os outros dias e valores ficam')
    confere(veio[('R', 'c', P)] is dentro, 'a série dentro do prazo não muda')


def t_programa():
    leitura, extras, regras = TF_.cena()
    ultimo = max(int(s.dia[-1]) for s in leitura['séries'].values())
    leitura = TA.desloca(leitura, ultimo - FIM.toordinal())
    primeiro = date.fromordinal(min(int(s.dia[0]) for s in leitura['séries'].values()))
    leitura = PG.recorta(leitura, FIM)
    kr = next(c for c in regras['concorrentes'] if c['nome'] == 'krigagem')
    kr['candidatos'] = [dict(kr['candidatos'][0], covariáveis=('altitude', 'ERA5-Land')), kr['candidatos'][0]]
    pontos = sorted({(float(c['latitude']), float(c['longitude'])) for c in leitura['cadastro']})
    quais = {P: [(TA.B.nome(a, b), a, b) for a, b in pontos]}
    pasta_banco = TA.banco(quais, list(range(1950, 1951)) + list(range(primeiro.year, FIM.year + 1)), FIM, date(primeiro.year - 1, 12, 1))
    extras = {k: v for k, v in extras.items() if k != 'covariaveis_estacao'}
    extras = dict(extras, fonte_covariaveis=TA.B.Banco(pasta_banco), até='covariáveis')
    regras['satélite'] = dict(regras.get('satélite') or {}, fim=FIM)

    antes = V.deslocamento

    def mais_um(series, *a, **k):
        out = antes(series, *a, **k)
        for c, s in out['séries'].items():
            if c[2] == P and int(s.dia[-1]) == FIM.toordinal():          # todas as que chegam ao último dia, com a data um dia adiante
                out['séries'][c] = s._replace(dia=(s.dia + 1).astype(np.int32))
        return out
    V.deslocamento = mais_um
    try:
        sem = {k: v for k, v in leitura.items() if k != 'sem_dado_pela_data_final'}
        r, _ = T.rodar(sem, extras, regras, nova())
        confere(r['parou_em'] == 'covariáveis' and f'banco {FIM.year + 1}' in str(r['paradas']), 'sem a data final, a queda do nº 516 se repete', r['paradas'])
        pasta = nova()
        r, _ = T.rodar(leitura, extras, regras, pasta)
        confere(r['parou_em'] == 'covariáveis lidas', 'com a data final, a rodada chega às covariáveis lidas', r['paradas'])
        fase = PG.carrega(pasta, 'P1-P6')
        chegam = [s for k, s in fase['limpo'].items() if k[2] == P]
        confere(chegam and max(int(s.dia[-1]) for s in chegam) == FIM.toordinal(), 'nenhum dia limpo passa da data final')
        confere(any('para depois da data final saem' in a for a in fase['avisos']), 'os dias que saem são avisados', fase['avisos'][-3:])
    finally:
        V.deslocamento = antes


for t in (t_corta, t_programa):
    t()
for x in TF_.pastas:
    shutil.rmtree(x, ignore_errors=True)
print('TODOS OS TESTES PASSARAM' if not TF_.falhas else f'{TF_.falhas} FALHA(S)')
sys.exit(1 if TF_.falhas else 0)
