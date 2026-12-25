# [24/12/2026] Teste da conferência da OP-6A (QV-4), escrito ANTES do código, pelo "pode" do responsável de 24/12/2026 18:12:21 UTC, item (3).
# Sem rede, sem Earth Engine, sem dado real: copia os módulos para um diretório temporário.
# Rodar: python3 -B pesquisa/sab_v2/teste_conferencia_qv4.py
import json
import os
import re
import shutil
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
OK = FALHA = 0


def confere(nome, cond, extra=''):
    global OK, FALHA
    if cond:
        OK += 1
    else:
        FALHA += 1
        print(f'FALHOU  {nome} {extra}')


def recusa(fn, *a, contem='', **kw):
    try:
        fn(*a, **kw)
    except C.ErroConferencia as e:
        return contem in str(e)
    return False


import conferencia_qv4 as C  # noqa: E402

# os valores fixados no código são os do protocolo, um por um (a nota que vale é a de 25/12/2026)
texto = open(os.path.join(AQUI, '..', 'PROTOCOLO_D44_REGRA_DE_ACEITE.md'), encoding='utf-8').read()
bloco = texto[texto.index('- **Hash da QV-4, 25/12/2026'):]
modulos, deps = bloco[:bloco.index('Só como registro')], bloco[bloco.index('Só como registro'):bloco.index('Leituras declaradas')]
par = lambda t: dict(re.findall(r'`pesquisa/sab_v2/(\w+\.py)`: `([0-9a-f]{64})`', t))  # noqa: E731
confere('os 9 módulos e os SHA-256 do código são os do protocolo', C.MODULOS == par(modulos) and len(C.MODULOS) == 9)
confere('os 3 módulos só de registro também', C.DEPENDENCIAS == par(deps) and len(C.DEPENDENCIAS) == 3)
confere('o commit é o do protocolo', C.COMMIT == re.search(r'é o `([0-9a-f]{40})`', bloco).group(1))

TMP = tempfile.mkdtemp()
try:
    pasta = os.path.join(TMP, 'm')
    os.makedirs(pasta)
    for n in list(C.MODULOS) + list(C.DEPENDENCIAS):
        shutil.copy(os.path.join(AQUI, n), pasta)
    reg = os.path.join(TMP, 'CONFERENCIAS_QV4.jsonl')
    r = C.conferir(reg, 'conferência de teste', pasta=pasta, quando='2027-03-01T12:00:00Z')
    confere('com os módulos iguais, passa e devolve o hash usado', r['commit'] == C.COMMIT and r['módulos'] == C.MODULOS and r['dependências_diferentes'] == [], r)
    linhas = open(reg, encoding='utf-8').read().splitlines()
    confere('guarda o hash usado em cada conferência', len(linhas) == 1 and json.loads(linhas[0]) == r)
    C.conferir(reg, 'segunda', pasta=pasta, quando='2027-04-01T12:00:00Z')
    confere('a segunda conferência acrescenta, sem apagar a primeira', len(open(reg, encoding='utf-8').read().splitlines()) == 2
            and open(reg, encoding='utf-8').readline() == linhas[0] + '\n')
    dep = next(iter(C.DEPENDENCIAS))
    with open(os.path.join(pasta, dep), 'a') as f:
        f.write('# mudou\n')
    r = C.conferir(reg, 'dependência mudou', pasta=pasta, quando='2027-05-01T12:00:00Z')
    confere('dependência diferente não para, mas fica anotada', r['dependências_diferentes'] == [dep], r)
    antes = open(reg, encoding='utf-8').read()
    mod = 'qc_d39.py'
    with open(os.path.join(pasta, mod), 'a') as f:
        f.write('# mudou\n')
    confere('módulo da QV-4 diferente: recusa, com o nome', recusa(C.conferir, reg, 'x', pasta=pasta, contem=mod))
    confere('recusada, não grava nada', open(reg, encoding='utf-8').read() == antes)
    os.remove(os.path.join(pasta, mod))
    confere('módulo que falta: recusa', recusa(C.conferir, reg, 'x', pasta=pasta, contem=mod))
    confere('sem dizer qual conferência: recusa', recusa(C.conferir, reg, ' ', pasta=AQUI, contem='conferência'))
    r = C.conferir(os.path.join(TMP, 'de_verdade.jsonl'), 'os módulos do repositório')
    confere('os módulos do repositório estão como no hash', r['dependências_diferentes'] == [], r)
finally:
    shutil.rmtree(TMP)
print(f'{OK} conferências ok, {FALHA} falhas')
sys.exit(1 if FALHA else 0)
