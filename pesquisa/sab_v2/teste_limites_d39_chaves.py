"""Teste sintético das chaves "fora do sorteio" e "fora da grade" do limites_d39.py (item (E) do "pode" do responsável de
22/12/2026 14:17:25 UTC). Só dados inventados; escrito e rodado antes do código.

Regra conferida: a rede guardada se sorteia só na camada A (D39 l.80), e uma rede pode ficar fora do sorteio sem sair da
grade (GHCN-Daily, camada B: escolha (A1) de 21/12 22:59:19 UTC, D39 l.774). SONDA, LABREN e BSRN ficam fora dos dois
(RG-14, D39 l.647). A chave nova é regras['dobras']['redes_fora_da_grade']; sem ela, vale a lista do sorteio, como antes.

Uso: cd pesquisa/sab_v2 && python3 teste_limites_d39_chaves.py
"""
import copy

import limites_d39 as LIM
from teste_limites_d39 import REGRAS, estacao

RG14 = ['SONDA', 'LABREN', 'BSRN']


def cadastro():
    """20 sítios do INMET (camada A), 1 do GHCN-Daily e 1 da SONDA, todos a mais de 1 km uns dos outros."""
    cad = [estacao(f'A{i:02d}', 'INMET automática', -20.0 - 0.1 * i, -45.0 - 0.1 * i) for i in range(20)]
    cad.append(estacao('G01', 'GHCN-Daily', -23.5, -48.5))
    cad.append(estacao('S01', 'SONDA', -24.0, -49.0))
    return cad


def regras(sorteio, grade='ausente'):
    r = copy.deepcopy(REGRAS)
    r['rede_guardada']['redes_fora_do_sorteio'] = sorteio
    if grade != 'ausente':
        r['dobras']['redes_fora_da_grade'] = grade
    return r


def sorteados(saida):
    return {c for s in saida['guardados'] for c in s['estações']}


def chave_1():
    """Fora do sorteio e dentro da grade: o GHCN-Daily."""
    r = regras(RG14 + ['GHCN-Daily'], RG14)
    s = LIM.rede_guardada(cadastro(), r)
    d = LIM.dobras(cadastro(), s, r)
    assert sum(e['n'] for e in s['estratos']) == 20, s['estratos']     # G01 e S01 não entram no sorteio
    assert 'G01' not in sorteados(s)
    assert 'G01' in d['grupo'], 'o GHCN-Daily saiu da grade'
    assert any('G01' in x for x in d['sítios'])


def chave_2():
    """SONDA segue fora dos dois (RG-14)."""
    r = regras(RG14 + ['GHCN-Daily'], RG14)
    s = LIM.rede_guardada(cadastro(), r)
    d = LIM.dobras(cadastro(), s, r)
    assert 'S01' not in sorteados(s) and 'S01' not in d['grupo']


def chave_3():
    """A grade usa só a própria lista."""
    r = regras(RG14, ['GHCN-Daily'])
    d = LIM.dobras(cadastro(), {'guardados': []}, r)
    assert 'G01' not in d['grupo'] and 'S01' in d['grupo']


def chave_4():
    """Sem a chave nova, como antes: a lista do sorteio vale também para a grade."""
    r = regras(RG14 + ['GHCN-Daily'])
    d = LIM.dobras(cadastro(), {'guardados': []}, r)
    assert 'G01' not in d['grupo'] and 'S01' not in d['grupo'] and len(d['grupo']) == 20


def chave_5():
    """Lista vazia é uma lista, não é chave ausente."""
    r = regras(RG14, [])
    d = LIM.dobras(cadastro(), {'guardados': []}, r)
    assert len(d['grupo']) == 22


def chave_6():
    """A rede guardada segue fora da grade (RG-11)."""
    r = regras(RG14 + ['GHCN-Daily'], RG14)
    s = LIM.rede_guardada(cadastro(), r)
    d = LIM.dobras(cadastro(), s, r)
    g = sorteados(s)
    assert g and not (g & set(d['grupo']))
    assert len(d['grupo']) == 22 - 1 - len(g)                          # menos a SONDA e os guardados


if __name__ == '__main__':
    casos = [chave_1, chave_2, chave_3, chave_4, chave_5, chave_6]
    falhas = []
    for f in casos:
        try:
            f()
            print(f'[OK]    {f.__name__}: {f.__doc__}')
        except Exception as e:                                          # noqa: BLE001
            falhas.append(f.__name__)
            print(f'[FALHA] {f.__name__}: {type(e).__name__}: {e}')
    print(f'\nCasos: {len(casos)}; passaram: {len(casos) - len(falhas)}; falharam: {len(falhas)}')
    raise SystemExit(1 if falhas else 0)
