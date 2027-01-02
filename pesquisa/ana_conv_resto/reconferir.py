"""Consulta de novo os postos que vieram vazios na baixa dos 4.195 (nº 580), SEM datas na consulta.

Usa as travas e a guarda de baixar.py (1 consulta por vez). O LOG mostra só contagens.
"""
import glob
import gzip
import json
import os
import re
import sys

import baixar as B

PERIODO = f'dataInicio=01/01/{B.BLOCOS[0][0]}&dataFim=31/12/{B.BLOCOS[-1][1]}'


def vazios(pastas):
    com = {}
    for p in pastas:
        with open(os.path.join(p, 'manifesto.jsonl'), encoding='utf-8') as f:
            for x in f:
                try:
                    linha = json.loads(x)
                    com[linha['posto']] = com.get(linha['posto'], False) or linha['com_dados']
                except (ValueError, KeyError):
                    continue
    return sorted(c for c, tem in com.items() if not tem)


def da_lista(arquivo):
    with open(arquivo, encoding='utf-8') as f:
        return sorted({int(x) for x in f.read().split()})


def escolhe(origem):
    """(códigos vazios, quantos devem ser): um sem_dados.txt da baixa principal (nº 581) ou a pasta da ida dos 4.195."""
    if os.path.isfile(origem):
        return da_lista(origem), 6244
    return vazios(sorted(glob.glob(os.path.join(origem, '*')))), 2816


def parte(codigos, p, n):
    return codigos[p::n]


def sem_datas(pede):
    return lambda url: pede(url.replace(PERIODO, 'dataInicio=&dataFim='))


def reconfere(codigos, pasta, pede=B.pede, anteriores=None):
    feitos, falta = B.baixa(codigos, pasta, sem_datas(pede), anteriores=anteriores, guardadas=B.guardadas())
    c = {'consultados': len(codigos), 'com dados de 1961 em diante': 0, 'só antes de 1961': 0,
         'continuam sem dados': 0, 'sem resposta': len(falta)}
    for linha in feitos.values():
        with gzip.open(os.path.join(pasta, linha['arquivo']), 'rt', encoding='utf-8') as f:
            s = f.read()
        if not linha['com_dados']:
            c['continuam sem dados'] += 1
        elif any(int(a) >= 1961 for a in re.findall(r'<DataHora>\s*(\d{4})', s)):
            c['com dados de 1961 em diante'] += 1
        else:
            c['só antes de 1961'] += 1
    return c


def main(pasta, pasta_conv, pasta_anteriores, p, n):
    todos, esperados = escolhe(pasta_conv)
    if len(todos) != esperados:
        raise SystemExit(f'vazios diferentes do conferido: {len(todos)} (esperava {esperados})')
    if not B.confere(B.mais_longos(), sem_datas(B.pede)):
        raise SystemExit('a consulta sem datas não veio no formato esperado; nada foi consultado')
    antes = sorted(glob.glob(os.path.join(pasta_anteriores, '*')))
    c = reconfere(parte(todos, int(p), int(n)), pasta, anteriores=antes)
    print(f'parte {int(p) + 1} de {n}: ' + '; '.join(f'{k}: {v}' for k, v in c.items()), flush=True)
    if c['sem resposta']:
        raise SystemExit('ficaram postos sem resposta; rodar de novo esta parte')


if __name__ == '__main__':
    main(*sys.argv[1:6])
