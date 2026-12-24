"""SB-1 lado a lado (D39): a precipitação com os dias da ANA convencional de status 0 e 1 (principal), só 1 (comparação) e 0, 1 e 2 (sensibilidade).
Só relata: não decide nada (nota da SB-1 no PROTOCOLO_D39, itens 1 a 3, e item 14 do código único de 24/12/2026: as outras duas contas "repetem o
controle de qualidade, as contagens e a validação cruzada só do método já escolhido, sem refazer a escolha do método"). Escrito depois do teste
teste_comparacao_sb1_d39.py. Roda depois da decisão, com extras['comparação_SB1'] = True no programa_fase1_d39.

  comparar          cada conta refaz a P1-P6 na pasta dela (SB1/<conta>), com as camadas já decididas; depois a validação cruzada, nos dois modos;
  lado_a_lado       estações e dias limpos por variável, rede e região (SB1_SERIES.csv), com a diferença em valor e em % da principal;
  normais_lado_a_lado  estações com normal por variável, região e mês (SB1_NORMAIS.csv);
  erros_lado_a_lado os erros de fora, nas estações e nos dias em comum das três contas (SB1_ERROS.csv).
Leituras declaradas (⚠):
  ⚠ "método já escolhido" é o que iria para a grade na conta principal: o método sem satélite e, se o satélite entrou, também ele, cada um à parte;
  ⚠ os parâmetros também não são escolhidos de novo: cada dobra usa o candidato que a conta principal escolheu para ela, e a anomalia, os da ES-1;
  ⚠ a decisão das camadas não é refeita; o que o controle de qualidade marca é refeito em cada conta;
  ⚠ o tratamento individual das células (F-1) não entra: a comparação é do método nacional;
  ⚠ todos os dias em comum de todas as estações entram juntos, com o mesmo peso; '%' é da conta principal (no viés, do valor absoluto dele);
  ⚠ com covariáveis, cada conta lê as suas no Earth Engine (só leitura): as estações e os dias dela podem ser outros.
"""
import csv
import os

import numpy as np

import cv_volume_d39 as CV
import programa_fase1_d39 as PG

P = PG.P
CONTAS = {'principal': [0, 1], 'status 1': [1], 'status 0, 1 e 2': [0, 1, 2]}                  # SB-1, itens 1 e 3


def _confere(contas):
    if 'principal' not in contas or len(contas) < 2 or set(contas) - set(CONTAS):
        raise ValueError(f'SB-1: preciso da conta principal e de pelo menos outra, entre {list(CONTAS)} (vieram {sorted(contas)})')
    return [c for c in CONTAS if c in contas]


def _pct(d, base):
    return round(100 * d / base, 1) if base else ''


def _diferencas(linha, nome, artigo, ordem):
    for c in ordem[1:]:
        d = linha[f'{nome}, {c}'] - linha[f'{nome}, principal']
        linha[f'diferença {artigo}, {c}'], linha[f'diferença {artigo} %, {c}'] = d, _pct(d, abs(linha[f'{nome}, principal']))


def lado_a_lado(caminhos):
    """[linha] por variável, rede (e 'todas') e região (e 'Brasil')."""
    ordem = _confere(caminhos)
    conta = {}
    for c in ordem:
        with open(caminhos[c], encoding='utf-8', newline='') as f:
            for x in csv.DictReader(f):
                for rede in (x['rede'], 'todas'):
                    for reg in (x['região'], 'Brasil'):
                        k = conta.setdefault((x['variável'], rede, reg), {})
                        a = k.setdefault(c, [0, 0])
                        a[0] += int(x['estações'])
                        a[1] += int(x['dias'])
    out = []
    for (var, rede, reg), k in sorted(conta.items()):
        linha = {'variável': var, 'rede': rede, 'região': reg}
        for c in ordem:
            linha[f'estações, {c}'], linha[f'dias, {c}'] = k.get(c, [0, 0])
        for nome, artigo in (('estações', 'de estações'), ('dias', 'de dias')):
            _diferencas(linha, nome, artigo, ordem)
        out.append(linha)
    return out


def normais_lado_a_lado(caminhos):
    """[linha] por variável, região (e 'Brasil') e mês: as estações com normal em cada conta (NORMAIS_CONTAGEM.csv)."""
    ordem, conta = _confere(caminhos), {}
    for c in ordem:
        with open(caminhos[c], encoding='utf-8', newline='') as f:
            for x in csv.DictReader(f):
                for reg in (x['região'], 'Brasil'):
                    k = conta.setdefault((x['variável'], reg, int(x['mês'])), dict.fromkeys(ordem, 0))
                    k[c] += int(x['com_normal'])
    out = []
    for (var, reg, mes), k in sorted(conta.items()):
        linha = {'variável': var, 'região': reg, 'mês': mes, **{f'com_normal, {c}': k[c] for c in ordem}}
        _diferencas(linha, 'com_normal', 'de com_normal', ordem)
        out.append(linha)
    return out


def erros_lado_a_lado(erros, regiao):
    """`erros` {conta: {estação: (dias, previsto − medido)}}; `regiao` {estação: região}. Viés, MAE e RMSE por região e Brasil."""
    ordem = _confere(erros)
    por = {}
    for est in sorted(set.intersection(*[set(erros[c]) for c in ordem]), key=str):
        dias = [np.asarray(erros[c][est][0]) for c in ordem]
        comuns = dias[0]
        for d in dias[1:]:
            comuns = np.intersect1d(comuns, d)
        if not len(comuns):
            continue
        for reg in (regiao[est], 'Brasil'):
            x = por.setdefault(reg, [0, {c: [] for c in ordem}])
            x[0] += 1
            for c, d in zip(ordem, dias):
                q = np.argsort(d)
                x[1][c].append(np.asarray(erros[c][est][1], float)[q[np.searchsorted(d, comuns, sorter=q)]])
    out = []
    for reg, (n, es) in sorted(por.items()):
        es = {c: np.concatenate(v) for c, v in es.items()}
        linha = {'região': reg, 'estações': n, 'dias em comum': len(es['principal'])}
        for nome, f in (('viés', np.mean), ('MAE', lambda e: np.mean(np.abs(e))), ('RMSE', lambda e: np.sqrt(np.mean(e ** 2)))):
            for c in ordem:
                linha[f'{nome}, {c}'] = float(f(es[c]))
            _diferencas(linha, nome, f'de {nome}', ordem)
        out.append(linha)
    return out


def validacao(fase, c, saida, regras, cov, params, modo, processos=1):
    """Os erros de fora do concorrente `c` com o candidato que a conta principal (`saida`) escolheu em cada dobra: nada é escolhido aqui."""
    grupo = fase['etapas']['dobras']['grupo']
    da_dobra = {x['dobra']: x['candidato'] for x in saida['escolhas']}
    de = {st: da_dobra.get(g, saida['candidato_da_grade']) for st, g in grupo.items()}
    por = {}
    for k in sorted(set(de.values())):
        alvos = {st for st, x in de.items() if x == k}
        mais = {} if len(alvos) == len(grupo) else {'alvos': alvos}
        por.update(PG._p7(fase, dict(c, candidatos=[c['candidatos'][k]]), regras, cov, params, modo, processos, **mais)['erros'].por_estacao)
    return CV.Erros(c['variável'], c['nome'], {x['estação']: x for x in fase['cadastro'] if x['estação'] in grupo}, por)


def _grava(linhas, caminho):
    with open(caminho, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, list(linhas[0]) if linhas else ['aviso'], lineterminator='\n')
        w.writeheader()
        w.writerows(linhas or [{'aviso': 'nenhuma linha'}])


def _uma_conta(r, leitura, extras, regras, conta, pasta, meus, principais, processos):
    """P1-P6, contagens e validação cruzada de uma conta, na pasta dela: {(método, modo): por_estacao}."""
    onde = os.path.join(pasta, 'SB1', conta)
    os.makedirs(onde, exist_ok=True)
    regras = dict(regras, status_ana_aceitos_no_principal=list(CONTAS[conta]))
    ex = {k: v for k, v in extras.items() if k not in ('comparação_SB1', 'grade', 'quadro', 'parcela')}
    s = PG.depois_da_leitura(leitura, dict(ex, até='normais', camadas=r['quadros'].get('camadas', extras.get('camadas'))), regras, onde, processos)
    if s['parou_em'] != 'normais':
        raise ValueError(f'SB-1, conta {conta}: {s["paradas"]}')
    fase, nomes = PG.carrega(onde, 'P1-P6'), list(principais)
    escolhidos = [c for c in meus if c['nome'] in nomes]
    usam = [c for c in meus if c in escolhidos or (c['nome'] == 'krigagem' and any(x['método'] == 'anomalia' for x in escolhidos))]
    cov = extras.get('covariaveis_estacao')
    if cov is None and extras.get('fonte_covariaveis') is not None:
        lido = PG._covariaveis(fase, usam, regras, extras['fonte_covariaveis'], onde)
        if isinstance(lido, PG._Parada):
            raise ValueError(f'SB-1, conta {conta}: {lido.motivo}')
        cov = lido[0]
    cov, erros = (cov or {}).get(P, {}), {}
    for c in escolhidos:
        params = None
        if c['método'] == 'anomalia':                                                  # ES-1, com as escolhas da conta principal
            saidas = {x['nome']: PG.carrega(pasta, f'P7 {P} {x["nome"]} blocos') for x in meus if x['nome'] in PG.DA_ANOMALIA}
            params = PG.AN.parametros(fase['etapas']['dobras'], P, **PG._escolhas_para_a_anomalia(P, meus, saidas))
        for modo in PG.MODOS:
            usa = cov if c['método'] in ('krigagem', 'anomalia') else None
            chave = PG.chave('SB-1', PG._ultima(onde, 'P1-P6')['chave'], PG._ultima(pasta, f'P7 {P} {c["nome"]} {modo}')['chave'], c, usa, *([params] if params else []))
            erros[(c['nome'], modo)] = PG.parte(onde, f'SB-1 {P} {c["nome"]} {modo}', chave,
                                               lambda c=c, modo=modo, usa=usa, params=params:
                                               validacao(fase, c, principais[c['nome']][modo], regras, usa, params, modo, processos).por_estacao)
    return erros


def comparar(r, leitura, extras, regras, pasta, processos=1):
    """As contas da SB-1 lado a lado, com a rodada principal `r` já decidida na `pasta`: {'séries', 'normais', 'erros'}, também nos SB1_*.csv.
    ValueError se a principal não é a da SB-1 ou se o método da precipitação não foi escolhido."""
    if list(regras.get('status_ana_aceitos_no_principal') or []) != CONTAS['principal']:
        raise ValueError(f"SB-1: a conta principal tem de aceitar os status {CONTAS['principal']}")
    e = r['escolhidos'].get(P)
    if not e:
        raise ValueError('SB-1: o método da precipitação ainda não foi escolhido')
    meus = [c for c in regras['concorrentes'] if c['variável'] == P]
    nomes = [x['nome'] for x in (e['sem_satélite'], e['satélite']) if x is not None]
    principais = {n: {m: PG.carrega(pasta, f'P7 {P} {n} {m}') for m in PG.MODOS} for n in nomes}
    outras = {c: _uma_conta(r, leitura, extras, regras, c, pasta, meus, principais, processos) for c in CONTAS if c != 'principal'}
    onde = {c: pasta if c == 'principal' else os.path.join(pasta, 'SB1', c) for c in CONTAS}
    regiao, linhas = {}, []
    for c in CONTAS:
        regiao.update({x['estação']: x.get('região') or '' for x in PG.carrega(onde[c], 'P1-P6')['cadastro']})
    for n in nomes:
        for m in PG.MODOS:
            es = {'principal': principais[n][m]['erros'].por_estacao, **{c: x[(n, m)] for c, x in outras.items()}}
            linhas += [{'variável': P, 'método': n, 'modo': m, 'unidade': 'mm/dia', **x} for x in erros_lado_a_lado(es, regiao)]
    out = {'séries': lado_a_lado({c: os.path.join(p, 'CONTAGEM_SERIES.csv') for c, p in onde.items()}),
           'normais': normais_lado_a_lado({c: os.path.join(p, 'NORMAIS_CONTAGEM.csv') for c, p in onde.items()}), 'erros': linhas}
    for k, arq in (('séries', 'SB1_SERIES.csv'), ('normais', 'SB1_NORMAIS.csv'), ('erros', 'SB1_ERROS.csv')):
        _grava(out[k], os.path.join(pasta, arq))
    return out
