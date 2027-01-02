"""[02/01/2027] Os buracos das telemétricas baixadas são da ANA ou do nosso pedido?

Pedido do responsável em 02/01/2027 (12:42:52 UTC): "Você comentou tbm de alguns meses e dias faltantes dos que já estão
baixados, poderia tentar tbm forçar". Regra, escrita antes de ver as contagens:
1. Conta, em todas as estações com dados, entre o primeiro e o último mês com registro: meses vazios (nenhum dia) e parciais
   (algum dia sem registro). E os anos em que a ANA respondeu "sem dados".
2. Sorteia (semente fixa, um por estação): 150 meses vazios, 150 parciais, 50 cheios (controle) e 40 anos sem dados, e pede de
   novo, mês a mês, uma consulta por vez.
3. Se vier algum dia novo nos buracos, pede-se de novo tudo o que for do mesmo tipo. Se não vier nenhum, o buraco é da ANA: com
   0 em 150, a fração que se recuperaria é de até 2% (95% de confiança), e não se repete a baixa.
No LOG só contagens. Nenhum valor é comparado com o SAB.

Uso: python3 -B lacunas.py <pasta com uma subpasta aberta por pacote>"""
import calendar
import datetime as dt
import glob
import gzip
import json
import multiprocessing
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import completar as K  # noqa: E402

QUANTOS = (('vazio', 150), ('parcial', 150), ('cheio', 50), ('ano sem dados', 40))


def _dias(caminho):
    with gzip.open(caminho, 'rb') as f:
        next(f)
        return {x[:10] for x in f}


def _estacao(x):
    cod, caminho = x
    por_mes = {}
    for d in _dias(caminho):
        a, m = int(d[:4]), int(d[5:7])
        por_mes[a, m] = por_mes.get((a, m), 0) + 1
    (a, m), fim, saida = min(por_mes), max(por_mes), []
    while (a, m) <= fim:
        n = por_mes.get((a, m), 0)
        tipo = 'vazio' if not n else 'cheio' if n == calendar.monthrange(a, m)[1] else 'parcial'
        saida.append((tipo, (cod, a, m, n)))
        a, m = (a, m + 1) if m < 12 else (a + 1, 1)
    return saida


def inventario(raiz, processos=4):
    """{tipo: [(estação, ano, mês, dias com registro)]}; em 'ano sem dados', mês 0."""
    melhor = {}
    for d in sorted(glob.glob(os.path.join(raiz, 'ana-tele-historico-p*')), key=lambda d: int(re.search(r'-t(\d+)$', d).group(1))):
        for arq in glob.glob(os.path.join(d, 'manifesto_p*_t*.jsonl')):
            with open(arq, encoding='utf-8') as f:
                for x in map(json.loads, f):
                    melhor[x['estação']] = (x, d)                     # a tentativa mais nova já traz as completas das anteriores
    out = {t: [] for t, _ in QUANTOS}
    fila = []
    for cod, (x, d) in sorted(melhor.items()):
        out['ano sem dados'] += [(cod, int(a), 0, 0) for a, v in x['anos'].items() if v['situação'] == 'sem dados']
        if x['arquivo']:
            fila.append((cod, os.path.join(d, x['arquivo'])))
    if processos > 1:
        with multiprocessing.Pool(processos) as p:
            partes = list(p.imap(_estacao, fila, 8))
    else:
        partes = [_estacao(x) for x in fila]
    for parte in partes:
        for tipo, item in parte:
            out[tipo].append(item)
    return out


def amostra(itens, n):
    """Até n itens, um por estação, sempre os mesmos."""
    sorteio = random.Random(20270102)
    por = {}
    for x in itens:
        por.setdefault(x[0], []).append(x)
    return [sorteio.choice(por[c]) for c in sorteio.sample(sorted(por), min(n, len(por)))]


def compara(itens, pede=K.pede_ana):
    r = {'pedidos': 0, 'sem resposta': 0, 'com dia novo': 0, 'dias novos': 0, 'vieram menos dias': 0}
    for cod, ano, mes, tinha in itens:
        r['pedidos'] += 1
        dias, falhou = set(), False
        for m in [mes] if mes else range(1, 13):
            regs, _ = K.um_pedaco(cod, dt.date(ano, m, 1), dt.date(ano, m, calendar.monthrange(ano, m)[1]), pede)
            falhou |= regs is None
            dias |= {d[:10] for d, _ in regs or []}
        r['sem resposta'] += falhou
        r['com dia novo'] += len(dias) > tinha
        r['dias novos'] += max(0, len(dias) - tinha)
        r['vieram menos dias'] += not falhou and len(dias) < tinha
    return r


def main(raiz):
    inv = inventario(raiz)
    for tipo, _ in QUANTOS:
        print(f'{tipo}: {len(inv[tipo])} em {len({x[0] for x in inv[tipo]})} estações', flush=True)
    print('dias sem registro nos meses parciais:', sum(calendar.monthrange(a, m)[1] - n for _, a, m, n in inv['parcial']), flush=True)
    for tipo, n in QUANTOS:
        print(f'amostra, {tipo}:', compara(amostra(inv[tipo], n)), flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
