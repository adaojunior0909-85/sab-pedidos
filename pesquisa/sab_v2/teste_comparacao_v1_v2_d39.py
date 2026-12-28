"""Teste da comparação SAB_V1 × SAB_V2 (comparacao_v1_v2_d39.py), só com dados inventados: diferença plantada, diferença zero
e buraco de dados (PROTOCOLO_COMPARACAO_V1_V2.md, §8). Rodar: python3 -I -B pesquisa/sab_v2/teste_comparacao_v1_v2_d39.py"""
import csv
import os
import sys
import tempfile
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import comparacao_v1_v2_d39 as C  # noqa: E402

OK, FALHAS = [0], [0]


def confere(nome, cond, extra=''):
    if cond:
        OK[0] += 1
    else:
        FALHAS[0] += 1
        print('FALHOU:', nome, str(extra)[:300])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    except Exception as e:  # noqa: BLE001
        confere(nome, False, repr(e))
        return
    confere(nome, False, 'sem erro')


RNG = np.random.default_rng(1)
N = 40                                                  # pixels: 20 no Sul (úmido), 20 no Norte (muito úmido)
REG = np.array(['Sul'] * 20 + ['Norte'] * 20)
CLI = np.array(['úmido'] * 20 + ['muito úmido'] * 20)


def mes(ano, m, nd=28):
    datas = np.arange(date(ano, m, 1).toordinal(), date(ano, m, 1).toordinal() + nd)
    v1 = {}
    for b in C.BANDAS:
        base = {'hurs': 70.0, 'sm05': 0.3, 'sm100': 0.3, 'tasmax': 30.0, 'tasmin': 18.0}.get(b, 5.0)
        v1[b] = np.round(base + RNG.random((nd, N)) * (0.1 if b.startswith('sm') else 2.0), 2)
    v2 = {b: x.copy() for b, x in v1.items()}
    return datas, v1, v2


def linha(L, banda, recorte, medida):
    q = [x for x in L if x['banda'] == banda and x['recorte'] == recorte and x['medida'] == medida]
    assert len(q) == 1, (banda, recorte, medida, len(q))
    return q[0]


def t_parte_a():
    A = C.Acumulador(REG, CLI, u2_do_brdwgd_no_sul=True)
    for ano in range(1961, 1991):
        datas, v1, v2 = mes(ano, 1)
        v2['tasmax'] = v1['tasmax'] + 1.0                                   # diferença plantada em todo lugar
        v2['pr'][:, REG == 'Sul'] += 2.0                                    # só no Sul
        v2['u2'] = v1['u2'] + 0.05 * (ano - 1961) / 10                      # tendência plantada
        v2['hurs'][0, 0] = 101.0                                            # fora dos limites no V2
        v2['rsds'][:, 0] = np.nan                                           # buraco: sai dos dois
        v1['eto'][:, 1] = np.nan
        A.junta(datas, v1, v2)
    L = A.linhas()
    x = linha(L, 'tasmax', 'Brasil', 'média')
    confere('diferença plantada: média', abs(x['diferença'] - 1.0) < 1e-9 and abs(x['valor_v2'] - x['valor_v1'] - 1.0) < 1e-9, x)
    confere('em % do valor do V1', abs(x['diferença_%'] - 100 / x['valor_v1']) < 1e-9, x)
    confere('com nome e unidade do dicionário', x['variável'] == 'temperatura máxima do ar' and x['unidade'] == '°C', x)
    confere('percentis deslocados de 1', abs(linha(L, 'tasmax', 'Brasil', 'percentil 5')['diferença'] - 1.0) < 0.011
            and abs(linha(L, 'tasmax', 'Sul', 'percentil 95')['diferença'] - 1.0) < 0.011)
    confere('correlação diária 1', abs(linha(L, 'tasmax', 'Norte', 'correlação diária')['diferença'] - 1.0) < 1e-6)
    confere('diferença zero: tudo zero', all(abs(linha(L, 'mrros', r, m)['diferença']) < 1e-12 for r in ('Brasil', 'Sul', 'muito úmido')
                                               for m in ('média', 'diferença média', 'diferença absoluta média', 'percentil 95')))
    confere('só no Sul: o Norte fica igual', abs(linha(L, 'pr', 'Sul', 'diferença média')['diferença'] - 2.0) < 1e-9
            and abs(linha(L, 'pr', 'Norte', 'diferença média')['diferença']) < 1e-12
            and abs(linha(L, 'pr', 'Brasil', 'diferença média')['diferença'] - 1.0) < 1e-9)
    x = linha(L, 'u2', 'Norte', 'tendência por década')
    confere('tendência plantada', abs(x['diferença'] - 0.05) < 0.02 and x['aviso'] == '', x)
    confere('no Sul, com o vento do BR-DWGD, a tendência do vento e a da ETo saem com aviso (nº 445)',
            'degraus' in linha(L, 'u2', 'Sul', 'tendência por década')['aviso']
            and 'degraus' in linha(L, 'eto', 'Sul', 'tendência por década')['aviso']
            and linha(L, 'tasmax', 'Sul', 'tendência por década')['aviso'] == '')
    confere('fora dos limites físicos, por versão', linha(L, 'hurs', 'Brasil', 'valores fora dos limites físicos')['valor_v2'] == 30
            and linha(L, 'hurs', 'Brasil', 'valores fora dos limites físicos')['valor_v1'] == 0)
    x = linha(L, 'rsds', 'Sul', 'pares')
    confere('buraco: sai dos dois, com a contagem', x['n'] == 30 * 28 * 19
            and linha(L, 'rsds', 'Sul', 'excluídos por falta em um dos dois')['n'] == 30 * 28, x)
    confere('e a média é a dos pares', abs(linha(L, 'rsds', 'Sul', 'média')['diferença']) < 1e-12)
    confere('décadas', linha(L, 'tasmax', '1961–1970', 'média')['n'] == 10 * 28 * N
            and linha(L, 'tasmax', '1981–1990', 'média')['n'] == 10 * 28 * N
            and not [x for x in L if x['recorte'] == '1961–1970' and x['medida'] == 'tendência por década'])
    confere('clima', linha(L, 'pr', 'muito úmido', 'média')['n'] == 30 * 28 * 20)
    seis = ('mrros', 'mrrob', 'tran', 'sm100', 'tsl', 'ts')
    confere('§4: aviso "sem verdade independente" nas seis bandas sem medida, e só nelas',
            all((x['aviso'] == 'sem verdade independente') == (x['banda'] in seis) for x in L))
    confere('§2: cada medida na sua unidade', linha(L, 'mrros', 'Brasil', 'correlação diária')['unidade'] == ''
            and linha(L, 'tasmax', 'Brasil', 'tendência por década')['unidade'] == '°C por década'
            and all(linha(L, 'pr', 'Brasil', m)['unidade'] == 'pixels-dia'
                    for m in ('pares', 'excluídos por falta em um dos dois', 'valores fora dos limites físicos'))
            and linha(L, 'tasmax', 'Brasil', 'média')['unidade'] == '°C' and linha(L, 'pr', 'Brasil', 'percentil 95')['unidade'] == 'mm/dia')
    blocos = [C.Acumulador(REG, CLI, u2_do_brdwgd_no_sul=True) for _ in range(3)]
    for i, m in enumerate((1, 2)):
        x = mes(1970, m)
        x[2]['pr'][0, 0] = np.nan
        blocos[i].junta(*x)
        blocos[2].junta(*x)
    junto = C.Acumulador(REG, CLI, u2_do_brdwgd_no_sul=True)
    for x in blocos[:2]:
        junto.soma_estado(x.estado())
    perto = lambda p, q: p == q or isinstance(p, float) and abs(p - q) < 1e-9                               # noqa: E731
    confere('blocos somados = a conta de uma vez só', all(perto(p[k], q[k]) for p, q in zip(junto.linhas(), blocos[2].linhas()) for k in p if k != 'diferença_%')
            and all((junto.hist[b] == blocos[2].hist[b]).all() for b in C.BANDAS))
    erro('somar o mesmo bloco duas vezes', lambda: junto.soma_estado(blocos[0].estado()), 'repetid')
    erro('somar um bloco de outros pixels', lambda: C.Acumulador(REG, CLI, u2_do_brdwgd_no_sul=False).soma_estado(blocos[0].estado()), 'outros pixels')
    erro('falta uma banda', lambda: A.junta(datas, {b: v1[b] for b in C.BANDAS[1:]}, v2), 'banda')
    erro('o mesmo mês duas vezes', lambda: A.junta(datas, v1, v2), 'repetid')
    d = tempfile.mkdtemp()
    cam = os.path.join(d, 'A.csv')
    C.grava(L, cam)
    with open(cam, encoding='utf-8', newline='') as f:
        confere('CSV', len(list(csv.DictReader(f))) == len(L))


def unidades(erro_v1, erro_v2, n=60, ajuste=False):
    out = []
    datas = np.array([date(a, m, 1).toordinal() for a in range(1981, 2019) for m in range(1, 13)])
    for i in range(n):
        obs = 50 + 20 * RNG.random(len(datas))
        out.append({'id': f'B{i}', 'lat': -30 + (i % 12) * 2.3, 'lon': -55 + (i // 12) * 2.3,
                    'região': C.REGIOES[i % 5], 'clima': C.CLIMAS[i % 5], 'ajuste_r2a': ajuste and i % 2 == 0,
                    'datas': datas, 'obs': obs, 'v1': obs * (1 + erro_v1) + RNG.random(len(datas)) * 0.1,
                    'v2': obs * (1 + erro_v2) + RNG.random(len(datas)) * 0.1})
    return out


def um(L, **k):
    q = [x for x in L if all(x[a] == b for a, b in k.items())]
    assert len(q) == 1, (k, len(q))
    return q[0]


def t_limites_da_montagem():
    """[26/12/2026, decisão 3 dele, nº 491] A comparação conta como fora dos limites o mesmo que a conferência da montagem do V2."""
    import montagem_v2 as M
    datas, v1, v2 = mes(1961, 1)
    v1 = {b: x.copy() for b, x in v1.items()}
    v2['tasmax'][0, 0] = 55.0                                           # passava pelos limites antigos (−90 a 60)
    v2['tasmin'][1, 1] = 45.0                                           # idem (a montagem aceita até 40)
    v2['ts'][2, 2] = -25.0
    v2['mrros'][3, 3] = v2['pr'][3, 3] + 1.0                            # relação: escoamento superficial acima da precipitação
    v1['tran'][4, 4] = v1['evspsbl'][4, 4] + 1.0                        # relação, no V1
    v2['hurs'][5, 5] = 100.0 + M.TABELA['hurs']['escala'] / 4           # ruído que arredonda para dentro: passa
    A = C.Acumulador(REG, CLI, u2_do_brdwgd_no_sul=False)
    A.junta(datas, v1, v2)
    L = A.linhas()
    for rótulo, v, coluna in (('V1', v1, 'valor_v1'), ('V2', v2, 'valor_v2')):
        achados = {}
        for i, d in enumerate(datas.tolist()):
            M._impossiveis({b: x[i] for b, x in v.items()}, date.fromordinal(d), achados)
        difere = {b: (linha(L, b, 'Brasil', 'valores fora dos limites físicos')[coluna], achados.get(b, [0])[0]) for b in C.BANDAS
                  if linha(L, b, 'Brasil', 'valores fora dos limites físicos')[coluna] != achados.get(b, [0])[0]}
        confere(f'o mesmo que a montagem, banda a banda, no {rótulo}', not difere, difere)
    for b in ('tasmax', 'tasmin', 'ts'):
        confere(f'{b}: o valor plantado conta', linha(L, b, 'Brasil', 'valores fora dos limites físicos')['valor_v2'] == 1)
    confere('o ruído de um quarto de passo não conta', linha(L, 'hurs', 'Brasil', 'valores fora dos limites físicos')['valor_v2'] == 0)


def t_parte_b():
    L = C.parte_b('escoamento total', unidades(0.20, 0.05))
    x = um(L, período='1981–2018', métrica='|viés| %', recorte='Brasil', análise='decide')
    confere('melhora plantada', x['classe'] == 'melhora' and x['valor_v1'] > 19 and x['valor_v2'] < 6 and x['n'] == 60, x)
    confere('diferença e %', abs(x['diferença'] - (x['valor_v2'] - x['valor_v1'])) < 1e-9 and x['diferença_%'] < 0, x)
    confere('KGE ao lado, só leitura', um(L, período='1981–2018', métrica='KGE', recorte='Brasil', análise='só leitura')['n'] == 60)
    x = um(L, período='1961–1979', métrica='|viés| %', recorte='Brasil', análise='decide')
    confere('período sem dado', x['classe'] == 'sem dado' and x['n'] == 0, x)
    x = um(L, período='1981–2018', métrica='|viés| %', recorte='Sul', análise='decide')
    confere('estrato com menos de 10 bacias é pequeno', x['classe'] == 'melhora' if x['n'] >= 10 else x['classe'] == 'pequeno', x)
    L = C.parte_b('escoamento total', unidades(0.05, 0.30))
    confere('piora plantada: veto', um(L, período='1981–2018', métrica='|viés| %', recorte='Brasil', análise='decide')['classe'] == 'veto')
    x = um(L, período='1981–2018', métrica='|viés| (unidade)', recorte='Brasil', análise='só leitura')
    confere('o |viés| em mm, só leitura, não leva classe: não há margem em mm', x['classe'] == '' and x['n'] == 60, x)
    P = C.parte_b('evapotranspiração real', unidades(0.05, 0.06, n=12))
    x = um(P, período='1981–2018', métrica='|viés| %', recorte='Sul', análise='decide')
    confere('§5: região com menos de 10 unidades diz o que segue',
            x['classe'] == 'pequeno' and x['aviso'] == 'menos de 10 unidades: segue a classe de clima de cada pixel', x)
    x = um(P, período='1981–2018', métrica='|viés| %', recorte=C.CLIMAS[0], análise='decide')
    confere('§5: clima com menos de 10 unidades segue o Brasil', x['aviso'] == 'menos de 10 unidades: segue o Brasil', x)
    confere('o Brasil com 10 ou mais não leva esse aviso',
            um(P, período='1981–2018', métrica='|viés| %', recorte='Brasil', análise='decide')['aviso'] == '')
    iguais = unidades(0.10, 0.10)
    for u in iguais:
        u['v2'] = u['v1'].copy()
    L = C.parte_b('escoamento total', iguais)
    confere('sem mudança: não inferior', um(L, período='1981–2018', métrica='|viés| %', recorte='Brasil', análise='decide')['classe'] == 'nao_inferior')
    L = C.parte_b('escoamento total', unidades(0.20, 0.05, ajuste=True))
    confere('bacias de ajuste do R2A ficam fora da decisão e saem só como leitura',
            um(L, período='1981–2018', métrica='|viés| %', recorte='Brasil', análise='decide')['n'] == 30
            and um(L, período='1981–2018', métrica='|viés| %', recorte='Brasil', análise='só leitura (bacias de ajuste do R2A)')['n'] == 30)
    sm = unidades(0.0, 0.0, n=20)
    for u in sm:
        u['datas'] = np.arange(date(2015, 4, 1).toordinal(), date(2015, 4, 1).toordinal() + 400)
        u['obs'] = 0.2 + 0.1 * RNG.random(400)
        u['v1'], u['v2'] = u['obs'] + 0.04, u['obs'] + 0.01
    L = C.parte_b('umidade volumétrica do solo 0–5 cm', sm)
    x = um(L, período='2015–2025', métrica='|viés| (unidade)', recorte='Brasil', análise='decide')
    confere('umidade do solo em m³/m³', x['unidade'] == 'm³/m³' and abs(x['diferença'] + 0.03) < 1e-9 and x['classe'] == 'melhora', x)
    s = unidades(0.2, 0.05, n=12)
    for u in s:
        u['lat'] = None
    confere('sem coordenada, o bloco é a própria bacia e a linha diz', um(C.parte_b('evapotranspiração real', s), período='1981–2018',
            métrica='|viés| %', recorte='Brasil', análise='decide')['sem_coordenada'] == 12)
    erro('variável sem medida', lambda: C.parte_b('transpiração', s), 'sem medida')


for t in (t_parte_a, t_limites_da_montagem, t_parte_b):
    try:
        t()
    except Exception as e:  # noqa: BLE001
        FALHAS[0] += 1
        print('FALHOU (exceção) em', t.__name__, repr(e))
        import traceback
        traceback.print_exc()
print(f'{OK[0]} conferências ok, {FALHAS[0]} falhas')
sys.exit(1 if FALHAS[0] else 0)
