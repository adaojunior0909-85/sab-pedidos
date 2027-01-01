"""[01/01/2027] Auditoria final da baixa das telemétricas da ANA (registro/SAB_V2_DECISOES.md, nº 567 e 573).

Abre os pacotes cifrados dentro da máquina do GitHub e confere: as 5.125 estações da lista, o SHA-256 e a contagem de
cada arquivo, e que nenhuma das 64 guardadas foi pedida. No LOG saem só contagens e, das que ficaram sem resposta, o
código público da estação e o motivo. Nenhum dado, nenhum erro. A lista vem do baixar.py do ramo claude/telemetricas-ana.

Uso: python3 -B auditar.py <pasta com uma subpasta aberta por pacote> <pasta com o baixar.py>
Termina com código 1 se houver problema de integridade ou estação faltando."""
import csv
import glob
import gzip
import hashlib
import json
import os
import re
import sys


def _sha(caminho):
    with open(caminho, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def _sem_resposta(linha):
    return sorted(a for a, v in linha['anos'].items() if v['situação'] == 'sem resposta')


def audita(raiz, lista, fora):
    """lista: códigos que deviam ser pedidos; fora: os que não podiam ser pedidos."""
    problemas, melhor = [], {}
    pastas = sorted(glob.glob(os.path.join(raiz, 'ana-tele-historico-p*')),
                    key=lambda d: int(re.search(r'-t(\d+)$', d).group(1)))
    for d in pastas:
        for arq in sorted(glob.glob(os.path.join(d, 'manifesto_p*_t*.jsonl'))):
            with open(arq, encoding='utf-8') as f:
                for x in f:
                    try:
                        linha = json.loads(x)
                        cod = linha['estação']
                    except (ValueError, KeyError):
                        problemas.append(f'linha ilegível em {os.path.basename(arq)}')
                        continue
                    if linha['arquivo']:
                        f_ = os.path.join(d, linha['arquivo'])
                        if not os.path.exists(f_) or _sha(f_) != linha['sha256_arquivo']:
                            problemas.append(f'SHA-256 não bate: {cod} em {os.path.basename(d)}')
                            continue
                        with gzip.open(f_, 'rt', encoding='utf-8') as g:
                            n = sum(1 for _ in g) - 1
                        if n != linha['registros']:
                            problemas.append(f'contagem não bate: {cod} em {os.path.basename(d)}')
                            continue
                    # a tentativa completa vale; entre iguais, a mais nova
                    if cod not in melhor or not _sem_resposta(linha) or _sem_resposta(melhor[cod]):
                        melhor[cod] = linha
    pedidas_guardadas = sorted(set(melhor) & set(fora))
    if pedidas_guardadas:
        problemas.append(f'{len(pedidas_guardadas)} estações guardadas foram pedidas')
    estranhas = set(melhor) - set(lista)
    if estranhas:
        problemas.append(f'{len(estranhas)} estações fora da lista')
    feitas = {c: melhor[c] for c in lista if c in melhor}
    incompletas = {c: _sem_resposta(v) for c, v in feitas.items() if _sem_resposta(v)}
    return {'pedidas': len(lista), 'completas': len(feitas) - len(incompletas),
            'com_dados': sum(bool(v['registros']) for v in feitas.values()),
            'registros': sum(v['registros'] for v in feitas.values()),
            'incompletas': incompletas, 'nunca_feitas': [c for c in lista if c not in melhor], 'problemas': problemas}


def main(raiz, pasta_do_baixar):
    sys.path.insert(0, pasta_do_baixar)
    import baixar as B
    with open(os.path.join(B.C.REPO, B.C.REDE), encoding='utf-8') as f:
        rede = json.load(f)
    with open(os.path.join(B.C.REPO, B.C.ADMISSAO), encoding='utf-8') as f:
        lista, fora = B.estacoes(rede, list(csv.DictReader(f)))
    if (len(lista), len(fora)) != (5125, 64):
        raise SystemExit(f'lista diferente da conferida: {len(lista)} e {len(fora)}')
    x = audita(raiz, [c for c, _, _ in lista], fora)
    print(f"pedidas: {x['pedidas']}; completas: {x['completas']}; com dados: {x['com_dados']}; registros: {x['registros']}")
    print(f"com algum ano sem resposta: {len(x['incompletas'])}; nunca feitas: {len(x['nunca_feitas'])}; "
          f"problemas de integridade: {len(x['problemas'])}")
    for c, anos in sorted(x['incompletas'].items()):
        print(f'  {c}: sem resposta da ANA em {", ".join(anos)}')
    for c in x['nunca_feitas']:
        print(f'  {c}: não foi feita')
    for p in x['problemas']:
        print('PROBLEMA:', p)
    if x['problemas'] or x['incompletas'] or x['nunca_feitas']:
        raise SystemExit(1)
    print('AUDITORIA SEM PROBLEMA')


if __name__ == '__main__':
    main(*sys.argv[1:3])
