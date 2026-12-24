"""Teste sintético da P7 em pedaços por dobra (pedacos_d39.py, 23/12/2026, decidido pela recomendação (rever)): os pedaços juntos dão a mesma saída da
conta inteira, bit a bit, na mesma máquina. A rede é a do teste_krigagem_volume_d39.py (com sítio em duas dobras, estação sem série e sem altitude).
Rodar: python3 -I -B pesquisa/sab_v2/teste_p7_pedacos_d39.py [parte do nome do caso]"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import anomalia_d39 as AN  # noqa: E402
import krigagem_d39 as KR  # noqa: E402
import pedacos_d39 as PD  # noqa: E402
from teste_krigagem_volume_d39 import P, iguais  # noqa: E402
from teste_p7_escolha_d39 import MODOS, casos  # noqa: E402

OK, FALHAS = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:500])


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
        return
    confere(nome, False, 'sem erro')


def t_pedaco():
    grupo = {f'E{i:02d}': (i * 7) % 4 for i in range(23)}
    for n in (1, 4, 8, 12):
        ps = [PD.pedaco(grupo, k, n) for k in range(1, n + 1)]
        confere(f'{n} pedaços: toda estação uma vez só', sorted(x for p in ps for x in p) == sorted(grupo))
        confere(f'{n} pedaços: cada um de uma dobra só', n == 1 or all(len({grupo[x] for x in p}) == 1 for p in ps))
        confere(f'{n} pedaços: tamanhos parecidos na dobra', n == 1 or all(abs(len(a) - len(b)) <= 1 for a in ps for b in ps if grupo[a[0]] == grupo[b[0]]))
    for k, n in ((1, 3), (1, 6), (0, 4), (5, 4), (1, 0)):
        erro(f'pedaço {k} de {n}: para', lambda k=k, n=n: PD.pedaco(grupo, k, n), 'pedaço')


def t_caso(nome, f, dob, n_cand):
    grupo = dob['grupo']
    dobras = sorted(set(grupo.values()))
    modulo = AN if nome.startswith('anomalia') else KR
    pronta = f('blocos', so_dentro=True)
    feitos, rede = [], modulo._Rede
    vistos = []

    def espia(*a, **k):
        r = rede(*a, **k)
        vistos.append(r)
        return r
    modulo._Rede = espia
    n = 2 * len(dobras)
    try:
        for k in range(1, n + 1):
            es = PD.pedaco(grupo, k, n)
            feitos.append(PD.feito(k, n, es, f('blocos', so_dentro=True, alvos=es)))
            if k == 1:                                                                # só o preparo da dobra dele: {h} e {h, g}
                kr = vistos[-1] if modulo is KR else vistos[-1].kr
                h = grupo[es[0]]
                confere(f'{nome}: o pedaço só prepara os treinos da dobra dele', {x[0] for x in kr._vg} ==
                        {frozenset({h})} | {frozenset({h, g}) for g in dobras if g != h}, set(kr._vg))
    finally:
        modulo._Rede = rede
    inteira, _avisos = PD.junta_escolha(feitos, grupo, n_cand)
    confere(f'{nome}: a escolha em pedaços é a inteira', inteira == pronta, (inteira, pronta))
    confere(f'{nome}: a ordem dos pedaços não importa', PD.junta_escolha(feitos[::-1], grupo, n_cand)[0] == pronta)
    n = len(dobras)
    for modo in MODOS:
        fora = [PD.feito(k, n, PD.pedaco(grupo, k, n), f(modo, escolha=pronta, alvos=PD.pedaco(grupo, k, n))) for k in range(1, n + 1)]
        junto, _avisos = PD.junta_de_fora(fora[::-1], grupo)
        antes = f(modo)
        confere(f'{nome}, {modo}: os erros em pedaços são os inteiros, bit a bit', iguais(antes, junto) and len(junto['erros']) > 1000 and
                junto['erros'].cad == antes['erros'].cad and (junto['erros'].variavel, junto['erros'].nome) == (antes['erros'].variavel, antes['erros'].nome))
    # ---- as conferências ao juntar
    troca = lambda lista, i, **m: [dict(x, **m) if j == i else x for j, x in enumerate(lista)]                                                   # noqa: E731
    erro(f'{nome}: faltando um pedaço, para', lambda: PD.junta_escolha(feitos[1:], grupo, n_cand), 'falta')
    erro(f'{nome}: pedaço repetido, para', lambda: PD.junta_de_fora(fora + fora[:1], grupo), 'repetido')
    erro(f'{nome}: divisões diferentes, para', lambda: PD.junta_de_fora(troca(fora, 0, n=8), grupo), 'divis')
    erro(f'{nome}: estação em dois pedaços, para', lambda: PD.junta_de_fora(troca(fora, 0, estações=fora[1]['estações']), grupo), 'estaç')
    erro(f'{nome}: estação a menos, para', lambda: PD.junta_de_fora(troca(fora, 0, estações=fora[0]['estações'][1:]), grupo), 'estaç')
    maq = dict(fora[0]['máquina'], numpy='1.0')
    erro(f'{nome}: outro numpy, para', lambda: PD.junta_de_fora(troca(fora, 0, máquina=maq), grupo), 'numpy')
    maq = dict(fora[0]['máquina'], processador='outro')
    r, avisos = PD.junta_de_fora(troca(fora, 0, máquina=maq), grupo)
    confere(f'{nome}: outro processador, junta com aviso', len(avisos) == 1 and 'processador' in avisos[0] and iguais(r, junto) and not PD.junta_de_fora(fora, grupo)[1], avisos)
    outra = copy.deepcopy(fora[0]['resultado'])
    outra['candidato_da_grade'] = 1 - min(1, outra['candidato_da_grade'])
    erro(f'{nome}: pedaços com escolhas diferentes, para', lambda: PD.junta_de_fora(troca(fora, 0, resultado=outra), grupo), 'escolha')
    outra = dict(pronta, candidato_da_grade=n_cand + 5)
    erro(f'{nome}: a escolha dos pedaços não é a da rodada, para', lambda: PD.junta_de_fora(fora, grupo, outra), 'desta rodada')
    confere(f'{nome}: com a escolha da rodada, junta', iguais(PD.junta_de_fora(fora, grupo, pronta)[0], junto))
    alheia = copy.deepcopy(fora[0]['resultado'])
    alheia['erros'].por_estacao.update(list(fora[1]['resultado']['erros'].por_estacao.items())[:1])
    erro(f'{nome}: erros de estação de outro pedaço, para', lambda: PD.junta_de_fora(troca(fora, 0, resultado=alheia), grupo), 'não é dele')
    todos = [dict(x, máquina=dict(x['máquina'], python='3.0')) for x in fora]
    erro(f'{nome}: pedaços de outro Python que o de quem junta, para', lambda: PD.junta_de_fora(todos, grupo), 'python')
    d = copy.deepcopy(feitos[0])
    d['resultado']['dentro'][d['estações'][0]].pop(None)
    erro(f'{nome}: validação de dentro incompleta, para', lambda: PD.junta_escolha([d] + feitos[1:], grupo, n_cand), 'incompleta')


def t_processos():
    nome, f, dob, n_cand = next(casos())
    es = PD.pedaco(dob['grupo'], 2, 8)
    a, b = (f('blocos', so_dentro=True, alvos=es, processos=p) for p in (1, 2))
    confere(f'{nome}: o pedaço com 2 processos, igual', a == b and set(a['dentro']) == set(es))


if __name__ == '__main__':
    quais = sys.argv[1:]
    if not quais:
        t_pedaco()
        t_processos()
    for c in casos():
        if not quais or any(q in c[0] for q in quais):
            t_caso(*c)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
