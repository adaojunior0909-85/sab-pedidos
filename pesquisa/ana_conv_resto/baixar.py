"""[01/01/2027] Baixa a precipitação diária dos postos convencionais da ANA que o filtro de 10 anos do D17 deixou fora.

Pedido do responsável (registro/SAB_V2_DECISOES.md, nº 570): "vamos baixar tbm tudo que não tivermos". A lista sai só do
inventário público (pesquisa/dados/d17/inventario.csv, candidato = False); não usa a lista do autor do BR-DWGD.
Só baixa e guarda a resposta como o serviço entrega (comprimida, com SHA-256). Não lê o SAB, não muda a validação
cruzada, não grava no repositório nem no Earth Engine. No GitHub a saída só sobe cifrada.

Uso: python3 -B baixar.py <pasta de saída> [pasta com uma subpasta por tentativa anterior]
Termina com código 1 se algum posto ficou sem resposta: rodar de novo (só o que falta é pedido)."""
import concurrent.futures
import csv
import glob
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
import threading
import time
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
INVENTARIO = os.path.join(AQUI, '..', 'dados', 'd17', 'inventario.csv')
REDE = os.path.join(AQUI, '..', 'resultados_d39', 'rede_guardada_20261222T105857Z.json')
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
BLOCOS = [(a, min(a + 9, 2026)) for a in range(1961, 2027, 10)]   # 1961 a 2026 (nº 570)
SIMULTANEAS = 1                      # nº 576: roda junto das telemétricas (4), 5 no total
MAXIMO_SEGUIDAS = 10                 # em paralelo, para bem antes dos 40 do §3
TETO_FALHAS = 0.05                   # nº 576: mais de 5% de consultas sem resposta ou com erro (mínimo de 5): parar
PRAZO_MIN = 300


def lista(arquivo=INVENTARIO):
    with open(arquivo, encoding='utf-8') as f:
        return sorted(int(x['codigo']) for x in csv.DictReader(f) if x['candidato'] == 'False')


def mais_longos(arquivo=INVENTARIO, n=2):
    """Os n postos da ANA na lista, não guardados, com mais anos a partir de 1961 ("1800" no inventário é preenchimento)."""
    fora = guardadas()
    with open(arquivo, encoding='utf-8') as f:
        anos = [(int(x['fim']) - int(x['inicio']), int(x['codigo'])) for x in csv.DictReader(f)
                if x['candidato'] == 'False' and x['responsavel'] == 'ANA' and x['inicio'].isdigit() and x['fim'].isdigit()
                and int(x['inicio']) >= 1961 and int(x['codigo']) not in fora]
    return [c for _, c in sorted(anos, reverse=True)[:n]]


def valida(s):
    """XML inteiro do serviço com registros, com "Sem dados" ou sem nenhum erro. Resposta cortada ou outro erro não passa."""
    if s is None:
        return False
    try:
        raiz = ET.fromstring(s.lstrip('\ufeff').encode('utf-8'))
    except ET.ParseError:
        return False
    if raiz.tag.split('}')[-1] != 'DataTable':
        return False
    return '<SerieHistorica' in s or 'Sem dados' in s or '<Error>' not in s


def guardadas(arquivo=REDE):
    """Códigos numéricos das estações dos locais guardados: baixadas, marcadas e não abertas."""
    with open(arquivo, encoding='utf-8') as f:
        rede = json.load(f)
    return {int(e) for local in rede['rede_guardada']['guardados'] for e in local['estações'] if re.fullmatch(r'\d+', e)}


def pede(url):
    for t in range(3):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode('utf-8', errors='replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return None


def _url(cod, a0, a1):
    return (f'{API}/HidroSerieHistorica?codEstacao={cod}&dataInicio=01/01/{a0}&dataFim=31/12/{a1}'
            '&tipoDados=2&nivelConsistencia=')


def um_posto(cod, pede=pede):
    """[respostas] do período inteiro; se falhar, em blocos; None se algum bloco não veio."""
    s = pede(_url(cod, BLOCOS[0][0], BLOCOS[-1][1]))
    if valida(s):
        return [s]
    out = []
    for a0, a1 in BLOCOS:
        s = pede(_url(cod, a0, a1))
        if not valida(s):
            return None
        out.append(s)
    return out


def confere(codigos, pede=pede):
    """2 consultas reais antes da baixa (nº 576): pelo menos um posto tem de vir com registros no formato esperado."""
    return any('<SerieHistorica' in s for c in codigos for s in (um_posto(c, pede) or []))


def _sha(caminho):
    with open(caminho, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def ja_feitos(anteriores, pasta):
    """Postos prontos de TODAS as tentativas anteriores, com o SHA-256 conferido; linha cortada é pulada."""
    feitos = {}
    for origem in anteriores or []:
        arq = os.path.join(origem, 'manifesto.jsonl')
        if not os.path.exists(arq):
            continue
        with open(arq, encoding='utf-8') as f:
            for x in f:
                try:
                    linha = json.loads(x)
                    de = os.path.join(origem, linha['arquivo'])
                except (ValueError, KeyError):
                    continue
                if os.path.exists(de) and _sha(de) == linha['sha256']:
                    shutil.copyfile(de, os.path.join(pasta, linha['arquivo']))
                    feitos[linha['posto']] = linha
    return feitos


def baixa(codigos, pasta, pede=pede, anteriores=None, guardadas=frozenset(), contas=None):
    """({código: linha do manifesto}, códigos por fazer)."""
    os.makedirs(os.path.join(pasta, 'postos'), exist_ok=True)
    feitos = ja_feitos(anteriores, pasta)
    trava, seguidas, fim = threading.Lock(), [0], time.monotonic() + PRAZO_MIN * 60
    total, ruins = [0], [0]

    def parar():
        muitas = ruins[0] >= 5 and ruins[0] > TETO_FALHAS * total[0]
        return seguidas[0] >= MAXIMO_SEGUIDAS or muitas or time.monotonic() > fim

    with open(os.path.join(pasta, 'manifesto.jsonl'), 'w', encoding='utf-8') as manifesto, \
            open(os.path.join(pasta, 'erros.txt'), 'w', encoding='utf-8') as erros:
        def anota(linha):
            manifesto.write(json.dumps(linha) + '\n')
            manifesto.flush()
        for linha in feitos.values():
            anota(linha)

        def consulta(url):
            """Conta por consulta (parar(), nº 576) e guarda o texto do que não valeu."""
            if parar():
                return None
            s = pede(url)
            with trava:
                boa = valida(s)
                if contas is not None and not boa:                   # para o LOG: nada veio x veio com erro ou cortada
                    chave = 'sem_resposta' if s is None else 'com_erro'
                    contas[chave] = contas.get(chave, 0) + 1
                seguidas[0] = 0 if boa else seguidas[0] + 1
                total[0] += 1
                ruins[0] += not boa
                if not boa and s is not None:
                    erros.write(f'{url}\n{s[:400]}\n')          # vai só dentro do pacote cifrado
            return s

        def faz(cod):
            if parar():
                return
            r = um_posto(cod, consulta)
            if r is None:
                return
            nome = f'postos/{cod}.xml.gz'
            destino = os.path.join(pasta, nome)
            with open(destino, 'wb') as cru, gzip.GzipFile(filename='', mode='wb', fileobj=cru, mtime=0) as z:
                z.write('\n'.join(r).encode('utf-8'))
            linha = {'posto': cod, 'arquivo': nome, 'sha256': _sha(destino), 'respostas': len(r),
                     'com_dados': any('<SerieHistorica' in s for s in r), 'local_guardado': cod in guardadas,
                     'baixado_em': datetime.now(timezone.utc).isoformat(timespec='seconds')}
            with trava:
                feitos[cod] = linha
                anota(linha)
                if len(feitos) % 100 == 0:                                  # o LOG mostra só contagens
                    print(f'{len(feitos)} de {len(codigos)} postos | com dados: {sum(v["com_dados"] for v in feitos.values())}',
                          flush=True)
        with concurrent.futures.ThreadPoolExecutor(SIMULTANEAS) as pool:
            ultimo = max(feitos, default=0)          # retomada: primeiro o que vem depois; as lacunas por último
            list(pool.map(faz, sorted((c for c in codigos if c not in feitos), key=lambda c: (c < ultimo, c))))
    return feitos, [c for c in codigos if c not in feitos]


def main(pasta, pasta_anteriores=None):
    codigos = lista()
    if len(codigos) != 4195:
        raise SystemExit(f'lista diferente da conferida: {len(codigos)} (esperava 4195)')
    antes = sorted(glob.glob(os.path.join(pasta_anteriores, '*'))) if pasta_anteriores else []
    contas = {}
    if not confere(mais_longos()):
        raise SystemExit('as 2 consultas de conferência não vieram no formato esperado; nada foi baixado')
    print('formato conferido antes da baixa', flush=True)
    feitos, falta = baixa(codigos, pasta, anteriores=antes, guardadas=guardadas(), contas=contas)
    print(f'postos feitos: {len(feitos)} de {len(codigos)}; com dados: {sum(v["com_dados"] for v in feitos.values())}; '
          f'por fazer: {len(falta)}')
    print(f'consultas sem resposta: {contas.get("sem_resposta", 0)}; respostas com erro ou cortadas: {contas.get("com_erro", 0)}')
    if falta:
        raise SystemExit('ficaram postos sem resposta; rodar de novo')


if __name__ == '__main__':
    main(*sys.argv[1:3])
