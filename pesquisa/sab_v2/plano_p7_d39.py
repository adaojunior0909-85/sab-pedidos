"""[26/12/2026] A lista das partes da validação cruzada (P7), em ondas, para rodar um trabalho por parte.
Não decide nada: repete a ordem que o programa_fase1_d39 já exige (cada trabalho: extras['parcela']). Dentro de uma onda os trabalhos
são independentes; uma onda só começa com as anteriores prontas. A rodada final (sem parcela) junta tudo e faz a P8."""
import programa_fase1_d39 as PG


def plano(regras, n):
    """n: {(variável, nome do concorrente): pedaços} para os de ESCOLHA_À_PARTE (krigagem e anomalia), um número ou (da escolha, dos modos);
    o que faltar vai inteiro."""
    ondas = [[], [], [], [], [], []]           # escolha, junta da escolha, modos, e o mesmo para a anomalia
    for c in regras['concorrentes']:
        var, nome = c['variável'], c['nome']
        anomalia, divide = c['método'] == 'anomalia', c['método'] in PG.ESCOLHA_À_PARTE
        pedacos = n.get((var, nome), 1) if divide else 1
        da_escolha, dos_modos = pedacos if isinstance(pedacos, (tuple, list)) else (pedacos, pedacos)
        def partes(sufixo, pedacos):
            return [{'parte': f'P7 {var} {nome} {sufixo}', 'k': k, 'n': pedacos} for k in range(1, pedacos + 1)]
        base = 3 if anomalia else 0
        if divide and len(c['candidatos']) > 1:
            ondas[base] += partes('escolha', da_escolha)
            if da_escolha > 1:                                   # os pedaços da escolha são juntados num trabalho à parte
                ondas[base + 1].append({'parte': f'P7 {var} {nome} escolha', 'k': 1, 'n': 1})
        for modo in PG.MODOS:
            ondas[base + 2] += partes(modo, dos_modos)
    return [o for o in ondas if o]


def so_da_validacao(nome):
    """O filtro da junta_manifestos ao trazer os trabalhos da P7: só os pedaços e a marca dos dados; a P1-P6, com as séries das estações, fica na
    máquina de cada trabalho."""
    return nome.startswith('P7 ') or nome == PG.MARCA_DOS_DADOS
